# SHA-256 R = 42 `s7f_v3_m255` (`E0_p48` `F=148` + `4x` Dynamic `d13/w18` + `B0..B3 x d14_0 x k26a` Zero-Trie + Winner-1 `dfs_L` + `nomB+alt` 7-Stage `F_6` [`89/85/101/73/142/95/156`] + `2x Dadda255` + `M_max=255` [`ab=8`], `lam=250.0`) — `119.685390922786` @ `mem=20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r42-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_42 = 64853`, `N_42 = 72913`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 69314290347071712904433305655228297238307` gates (`B_PRE + B_ONL + 4655 + 256`), **`time_log2 = 119.685390922786`**, `preprocessing_log2 = 117.337971977355`, `online_log2 = 119.318169129555`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39` (`-0.076816 b` vs base `119.720896`, `-0.492235 b` vs `b454f3de` `120.136315`, `-0.566009 b` vs `s7f` `120.210088`, `-1.349063 b` vs `120.993143`, `-7.880131 b` vs generic `127.524211`).
- **Core Architecture (fresh matched `1Q+0Q` `E0_p48` 288-core `DEN=2^37` panel; zero inherited `PANEL_B64` constants!):**
  1. **`4x` Dynamic `d13/w18` (`236,904,448/80,048,128 = 2.959525x` `P1` yield!):** Zero-ordinal `preprocess_derive_attack_params()` derives all 4 `d13={0xffe05000,0xffe03000,0xffdfd000,0xffdfb000}`, matching `w18={0x65928c99,0x5b8d1be9,0x54cdb55d,0x22f6dd74}` (`ds0(w18,dk)==-d17`, `ds1(w18,dk)==-d13`), and 6 `w14` coset seeds (`128/128` distinct `w14`s, `32/32` per `d13`, 0 overlap!). Each `eq17_leaf_v13()` invokes `dfs_f13_b0` 6 times with `g_p1_d13_id in {0..3}` (stored in `g_c_D13_ID[256]`, `w256 ab3` + `pack` lane gates, Table 2.3C). `d14,d15,d6,d16,d17,dfs_L` and `Phase 2` `F_6/F_7/SG` remain 100% unchanged!
  2. **`E0_p48` Free-Bit Headroom (`F = 148` bits `>> log2(N_out) = 115.27` bits, `+32.73 b` headroom!):** Preserves exact `E0_p48` (`E_top=0xa547d53a, wm=0x888c82c3, VE4_1Q=0x20040000, ME4_1Q=0x201c2000, ME4_2Q=0x200c2000`, `148` free bits across `S_18 -> r=18` core vs `2^115.27` total outers — zero saturation risk!).
  3. **Zero-Trie 4-Branch `B0..B3 x d14_0 x k26a` (`Y_REL=3.36x`, meas. `3.3818x`):** `db=(b1<<21)|(b0<<25)`, `d15'=0x80cc4280-db`, `t7=0x0087ff00`, `d6=0x7eabbe80+db` (`F_6=18,112`, `F_7=286,343,168` exact on ALL 4/4 branches). `eq17_leaf_v13` adds exact `_db_l` to `g_p1_o.EL11_cR` (`+1 add32, +1 or32` billed in `D3a_eq17_leaf`), ensuring zero-bypass `e2e` pass across all `4/4` `B0..B3` and `16/16` `(B0..B3 x d13[0..3])`!
  4. **Winner-1 Algebraic `dfs_L` (`L744-L1061`):** Replaces legacy bit-packed helpers with 2-bit carry `c'=c-1`, hoisted `g_p1_{el,rh}_b*` (`bool_add_b21/b25` inside `bool_eval_outer_r42 = 16388` g), inlined `ex1`, `bool_w1_gm12` (`13 g`), zero RAM, and zero local stack arrays. Deterministic zero-assumption call-site split bills `ADV_EX_EV=5875725309000121571837214720` at `54 g` (`bool_w1_adv_ex1`) and `ADV_MAX_EV=5310859426696852705476870144` at `66 g` (`max(38,42,66,66,54)`).
  5. **Compact `nomB+alt` 7-Stage `F_6` + `2x Dadda255` + `n3_loc` + `r=16..41` Exact + Lazy `W7/W7P/F67/W16` (`M_max=255`, `ab=8`):** Absorbs `(a5&a4)` directly into `g_c_C6B[ci] = (c6_base+2u)-_fv_k+(a5&a4)` (`S0..S4c = 89/85/101/73/142/95/156 g`, incl. `lv&~w4` AND in `S0=89 g`!). Uses `2x` optimal `Dadda255` (`247 FA x 5 = 1235 g`) + local 8-bit `n3_loc` (`15 g` on `M_S3`), exact `r=16..41` (`6127 g` direct + `184+/0-/103^/54&/3|/1==/1<` + `3|/1==` u64), 4x `u64` bitmasks (`g_p2_{live,b0,b1,dw7s}`, `ab=2`), lazy `W7(95,000,000)/W7P(27,000,000)/F67(17,000,000)/W16(512)`, and 32B-aligned `union g_arena.p12`.
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 4588882391` (`N_SUB = 17179869184` x `SUB_BLKS = 70368744177664` -> `WIN_OUT = 10880332376531662572355584` outers/win, `B_WIN_P1 = 2968088423300723610486615650296` g/win; Phase-0 `offline_preprocessing_path_const_gen = 495098488355942` g + 23 addressed-memory rows `150132347766415684` g + register-file component (Table 2.3D) `470865678256128` g -> `B_PRE = 13620208700615644673720124597140261365490` g); `R42_G_MACRO = 31485242403394886186303489` (`K_MACRO = 4` x `2^32` draws, `B_MACRO_P2_TOT = 1768894802615554` g/macro, `B_ONLINE = 55694081646456068230713181058088035867906` g, `target_compressions = 6 * 31485242403394886186303489` @ `N_42 = 72913`); `top_level_dispatcher = 4655` g; `top_turboshake_init = 256` g. Total `TurboSHAKE128` calls = `5191785299492944459082494056674009` (`2^112.00 << 2^256`).
- **Exhibited C99 Binary & Memory Envelope (`size -A`):** `r42_s7f_v3_m255.c` (`166144` B, `1466` lines, SHA-256 `25f58d13d2fe86c233422a8d0c29d62b67a7982527380125246a52670f10ef9e`), `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-tree-loop-vectorize -fno-tree-slp-vectorize -Wall -Wextra -Werror -fstack-usage`, `nm -u` EMPTY. `PEAK_RAM = .text (558026) + .data (0) + .bss (360256, align 32) + .rodata (0) + .rodata.cst16 (144) + .note.gnu.property (32) + .eh_frame (0) + deepest_stack (11072) + regs (512) = 930042 B <= 1,048,576 B` (`118534 B` spare).
- **Probability Space & Campbell Composition (`M_max=255`, `lam=250.0`, `P(N>=255)=3.8428e-01`):** Strictly over 256-bit uniform seed `coins0..coins7` under declared PRF heuristic `H1` (`H11`), 99.0% LCBs after `-8e-5` cap deduction on fresh `E0_p48` `1Q+0Q` 288-core `DEN=2^37` panel (CSV SHA `e788d2f6c78db865c7b828836104af62557ed67f7c2ac7345cd6abc3b7922d74`, raw16 SHA `592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69`): `p_os99_288 = 0.40875`, `p_os99_strat = 0.395001`, `p_eb99_bg1 = 0.423961`, `coh_min_p_os99 = 0.395883`, cohorts `[0.398559, 0.404202, 0.395883]` (all `>= 0.395001 >= 0.39`).

## 2. Exact Direct Gate Components, `readelf -sW` Alignment Proof & Boolean Circuit Lowering
- `offline_preprocessing_path_const_gen` = `495098488355942` ALU/ctrl/frame/packed-lane gates + `150132347766415684` addressed-memory gates (Tables 2.3A, 2.3, 2.3B & 2.3B-Local) + `470865678256128` register-file gates (Table 2.3D, `piv/rhs[32]` and `t_*[16]` locals).
- `p1_ctrl_wb_frame_direct` = `4588882391` * `721560972898378092252227738160` = `3 * 43962221855608492979905917712 (dc) + 3 * 188670564105047711941050816512 (wb) + 23662615016409477489357535488 (frames)` g/win (Section 2.1, C95-p1a, C95-p1b).
- `p1_bool_turboshake128` = `4588882391` * `90215813038081839789531676672` = `1208938317941705614675328 * 74624` g/win (`blk_loop` `1208925819614629174706176` + `f13_leaf_v13` `534875639244191104` [`CAP_F14`] + `11963451437195778048` reserve).
- `p1_bool_eval_outer` = `4588882391` * `178306886986600886235763310592` = `10880332376531662572355584 * 16388` g/win (Table 2.6, `L1072-L1080`).
- `p1_bool_v6_quad` = `4588882391` * `98507325958403880313260343296` = `1492535241793998186564550656 * 66` g/win (Table 2.7: `47+19=66 g/ev`).
- `p1_bool_v6_pair17` = `4588882391` * `253354513722007563561414426624` = `2262093872517924674655485952 * 112` g/win (Table 2.7: `47+5+47+13=112 g/ev`, incl. `bool_w1_gm12=13 g`).
- `p1_bool_v6_pair18` = `4588882391` * `432700110452570638507768283136` = `3829204517279386181484675072 * 113` g/win (Table 2.7: `47+19+47=113 g/ev`).
- `p1_bool_v6_ex1` = `4588882391` * `195136097570038632447813353472` = `3613631436482196897181728768 * 54` g/win (Table 2.7: `47+7=54 g/ev`).
- `p1_bool_w1_adv` = `4588882391` * `667805888847998843440683024384` = `5875725309000121571837214720 * 54 + 5310859426696852705476870144 * 66` g/win (Table 2.7: exact deterministic `p15+ex1` -> `bool_w1_adv_ex1=54 g`; `quad+p16` -> `max(38,42,66,66,54)=66 g`).
- `p1_bool_v6_inc_hi` = `4588882391` * `49916301721891198422428418048` = `99502349452933219309584384 * 53 + (391715020600008121969016832 + 255280301151959092509540352) * 69` g/win (Table 2.7: `bool_inc28=53`, `bool_inc36=69`).
- `p1_bool_v6_eq17_leaf` = `4588882391` * `3404403161579507281997856768` = `13298449849919950320304128 * 256` g/win (Table 2.7: `2*S0_64+2*S1_64=256 g/ev`).
- `p1_bool_f13_pair` = `4588882391` * `13092710017795990295343529984` = `122361775867252245750874112 * 107` g/win (Table 2.7: `2*52=104<=107 g/ev`).
- `p1_bool_f13_ex1` = `4588882391` * `8487848894564618425671352320` = `163227863357011892801372160 * 52` g/win (Table 2.7: `52==52 g/ev`).
- `p2_ctrl_wb_frame_direct` = `31485242403394886186303489` * `249021200839332` = `3 * 8428467417333 (dc) + 3 * 74574903503604 (wb) + 11088076521 (frames)` g/macro (Section 2.1, C95-p2a, C95-p2b, Table 2.4).
  - **Table 2.4 (Recovery-Output Store, `A4c2_full_confirm`, `L1269-L1319`):** `g_r42_out_m0/m1[128]` written ONLY under `(diff==0u && neq_m!=0u)` (`dc=1`) at fixed byte offsets `0..127` (`ab=0`): `2048*3+3 = 6147 g/call` (`3147264` g/mac, strictly inside `A4c2_full_confirm` `wb=9920, dc=40`).
- `p2_bool_turboshake128` = `31485242403394886186303489` * `74624` = `1 * 74624` g/macro (called once at `phase2_online_r42()` entry; billed 1/macro conservatively!).
- `p2_bool_a3_sweep` = `31485242403394886186303489` * `926065391890664` = `105261058490368 [r=16..41 Mode B: 17179869184 * 6127 = 26*S0_64(1664)+26*S1_64(1664)+22*s1_54(1188)+23*K42[19..41](1367)+4*61(244)] + 720853220826983 [Table 2.5: S0_v2..S4c_v2] + 45668080328695 [2x Dadda255 @ 1235g + M_S3*15g n3_loc] + 54283032244618 [u42..u34 caps; s4a/b/c comparators at their maximum call counts]` g/macro.
- `top_level_dispatcher` = `4655` gates (Table 2.2). **256-Bit Counter Non-Wrap:** `5191785299492944459082494056674009` = `2^112.00 << 2^256`.

### Section 2.1: Exhibited 2-Input Boolean Circuit Basis (`dc`, `wb`, Call Frames, Packed Lanes, `bool_add_b21/b25`)
Under `collision-gates-v3`, `AND`/`XOR`/`OR` cost `1` gate; `NOT`, constants, fixed shifts/rotates, wiring, and fanout cost `0` gates:
- **`MUX2(s,t,f)` (`3` g/bit):** `f ^ (s & (t ^ f))`; **1-bit `dc` (`3` g/bit)**; **1-bit `wb` (`3` g/bit):** `32b=96 g`, `64b=192 g`, `256b=768 g`.
- **Primitives:** `add32=sub32=154 g`, `s0/s1/S0/S1=64 g`, `bool_s1_54=54 g`, `eq32=63 g`, `ucomp32=125 g`, `sel32=wb32=96 g`, `HA=2 g`, `FA=5 g`, `bool_add_b21=21 g`, `bool_add_b25=13 g`, `bool_lfsr4=1 g`, `bool_eq4_1=3 g`.
- **Call-Frame Multiplexing:** `3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`. Single CTZ call site: `check_w7_hit_r42` `K_f=1, W_r=32 -> 99 g/call`; `pp_s0inv_ch` `K_f=2, W_a=32, W_r=32 -> 294 g/call`.

### Table 2.2: Exact Lowering of `top_level_dispatcher` (`4,655` Gates) & One-Time `turboshake128_init_coins`
|Lowered Operation|Circuit Basis|Gates|
|---|---|---:|
|`turboshake128_init_coins(coins0..7)`|`K_f=1,W_a=256,W_r=0` (`3`) + `dc=0` + `wb=512`|`1539`|
|`preprocess_derive_attack_params()` + `g_ncores=0u; g_r42_found=0u;` + Phase-1/2 dispatch|`96+96+99+162+198`|`651`|
|`phase1_collect_routeB_cores` (128b) & `phase2_online_r42` (128b) loop init/exit/return|`384+639+320+384+639+99`|`2565`|
|**Total `top_level_dispatcher`**|`1539 + 651 + 2565 = 4655`|**`4655`**|
- `top_turboshake_init_int64_or`: `1 * 4` @ `64` g = `256` g.


### Table 2.3A: Exact C-Body 2-Input Lowering of Phase-0 Helpers (`L574-L612`)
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
|`pp_f14_exact_sat` / `pp_find_w14_wit` it|`row=14624`; `piv`/`rhs` billed in `p0_mem_{r,w}{32,8}_ab5` (T2.3B-Local)|`477301`|
|`p02ab_draw` / `ht_add_draw` / `qchk` / `c3i1` / `c3i2`|literal C statement sums|`52154`/`27202`/`848`/`1610`/`1226`|
|`pack_{rd,wr}_{u32,u16}`|8/16-lane binary `MUX2` tree (`672/720`+`32`[+`512`])|`704`/`1216`/`752`/`1264`|

### Table 2.3: Zero-Ordinal Target-Independent Preprocessing (`offline_preprocessing_path_const_gen` = `495098488355942` g + 23 Addressed-Memory Rows + Register-File Component (Table 2.3D))
*(All `g_pp_*` and `g_p2_*` banks are 32B-aligned; `preprocess_derive_attack_params()` derives ALL `g_pp_*` constants incl. all 4 `B0..B3` `k26a` `wf` witnesses, all 4 `d13/w18` pairs, and all 6 `w14` coset seeds at runtime with zero ordinals and zero hardcoded path hexes.)*
|Row|Exact Expression|Gates|
|---|---|---:|
|`P0_1a`|`L613-L621: 392*signed(28384)+384*x3_get(24884)+5000`|`20686984`|
|`P0_1b`|`L618-L718: table zero-inits * init(378)`|`3307493952`|
|`P0_2a`|`L622-L631: 8*(signed+4096*wit+naf+4194304*p02ab(52154))`|`1750034685928`|
|`P0_2b`|`L632-L652: 16777216*p02ab+32768*init+256*(128*init+1048576*ht_add(27202)+popcnt)+128*init`|`8177012589824`|
|`P0_2c1`|`L653-L656: 16777216*ht_add(27202)`|`456373829632`|
|`P0_2c2`|`L659-L671: s0_mat+enum_dg+32768*2048*f14_it(477301)`|`32031728424192`|
|`P0_2c3`|`L672-L696: 248*(2*4096*wit+524288*(xs32+ds0+sub32+init+128*qchk)+128*(4M*c3i1+4M*c3i2+popcnt+umul))+2*4096*wit`|`391850877935616`|
|`P0_3a`|`L697-L698: 4096*(xs32+ds0+ds1+2*eq32+2*dc+wb32+init)`|`6447104`|
|`P0_3b`|`L699-L712: 65536*(xs32+and32+ds0+eq32+20+ds1+sub32+2*ucmp+262144*wit)+32*1500+4096`|`18966673083264`|
|`P0_3c1`|`L713-L715: 128*(262144*wit+init)+128*init`|`37044189696`|
|`P0_3c2`|`L716: 524288*(xs32+ds0+ds1+2*eq32+3*dc+wb32+init)`|`826802176`|
|`P0_3d`|`L717-L718: 4194304*wit+11*add32+4*s0`|`4630513566`|
|`P0_4`|`L574-L718 frames+B0..B3 k26a deriv (+3372220416 g: 3*4M extra wf_wit)`|`25422652632`|
|`P0_pack_u32r`|`49217728425*704 (T2.3A bank; the pl7 `piv[32]` lane selects are removed: piv is a register file, Table 2.3D)`|`34649280811200`|
|`P0_pack_u32w`|`700578760*1216 (T2.3A bank; the pl7 `piv[32]` lane selects are removed: piv is a register file, Table 2.3D)`|`851903772160`|
|`P0_pack_u16r`|`8254896128*752 (T2.3A)`|`6207681888256`|
|`P0_pack_u16w`|`67437824*1264 (T2.3A)`|`85241409536`|
|`P0_5_4xd13_w18`|`L612,L718: 4*65536*1500 (w18) + 6*(2048*25000+32*32*6000)+32*32*500 (pp_find_w14_wit + s0_mat)`|`737792000`|
|**Total `offline_preprocessing_path_const_gen`**|**Sum of 18 homogeneous rows**|**`495098488355942`**|

### Table 2.3B: Phase-0 Dedicated Fixed-Bank Memory Rows (`B_P0_MEM = 150132347766415684` g) & `readelf -sW` 32B Alignment Proof (`union g_arena` at `L237`)
*(ELF `.bss` alignment = `32`; `g_arena` addr `0x00006480` [`% 32 == 0`], `_Static_assert(sizeof(g_arena.p12) <= sizeof(g_arena.p0)=327680)`, strictly disjoint Phase-0 vs Phase-1/2 lifetimes! Every `g_pp_*`, `g_p2_{live,b0,b1,dw7s}`, `g_c_*[256]` incl. `g_c_B01`/`g_c_D13_ID`, and `g_r13_buf[4096]` satisfies `addr % 32 == 0`. Packed-array element -> aligned-word mappings of every `g_c_*[256]` (u32, u64 `g_c_KEY`, u8 `g_c_B01`/`g_c_D13_ID`) and of the `u64[4]` masks `g_p2_{live,b0,b1,dw7s}` are in Table 2.3C (appendix, after the C source).)*
|Symbol|ELF `.bss` Offset|Size (B)|`addr % 32`|Read Count (`id`)|Write Count (`id`)|
|---|---:|---:|---:|---:|---:|
|`g_pp_ht_k`|`0x00006480`|`131072`|`0`|`9420472320` (`p0_mem_r_ht_k`; region `131072` B = `32768` 32-bit words = `2^15` addresses, matching its `ab=15` read cap)|`293634048` (`p0_mem_w_ht_k`; same `2^15`-word region, `ab=15` write cap)|
|`g_pp_ht_c`|`0x00026480`|`65536`|`0`|`1812431744` (`p0_mem_r_ht_c`; region `65536` B = `32768` 16-bit words = `2^15` addresses, matching its `ab=15` read cap)|`67436672` (`p0_mem_w_ht_c`; same `2^15`-word region, `ab=15` write cap)|
|`g_pp_ht_ab`|`0x00036480`|`131072`|`0`|`36574934432` (`p0_mem_r_ht_ab`; region `131072` B = `32768` 32-bit words = `2^15` addresses, matching its `ab=15` read cap)|`406943168` (`p0_mem_w_ht_ab`; same `2^15`-word region, `ab=15` write cap)|
|`g_pp_x3_k`|`0x00057740`|`2048`|`0`|`1610621696` (`p0_mem_r_x3_k`)|`768` (`p0_mem_w_x3_k`)|
|`g_pp_x3_v`|`0x00057340`|`1024`|`0`|`3221234432` (`p0_mem_r_x3_v`)|`768` (`p0_mem_w_x3_v`)|
|`g_pp_y3_k`|`0x00056f40`|`1024`|`0`|`1610617216` (`p0_mem_r_y3_k`)|`384` (`p0_mem_w_y3_k`)|
|`g_pp_y3_v`|`0x00056d40`|`512`|`0`|`3221229952` (`p0_mem_r_y3_v`)|`384` (`p0_mem_w_y3_v`)|
|`g_pp_x3`|`0x00056940`|`1024`|`0`|`512` (`p0_mem_r_x3`)|`256` (`p0_mem_w_x3`)|
|`g_pp_y3`|`0x00056740`|`512`|`0`|`640` (`p0_mem_r_y3`)|`128` (`p0_mem_w_y3`)|
|`g_pp_img`|`0x00056720`|`32`|`0`|`1081609` (`p0_mem_r_img`)|`8` (`p0_mem_w_img`)|

#### Table 2.3B-Extra: `4x d13/w18` & `P2` Bitmask 32B Alignment Proof (`readelf -sW`)
|Symbol|ELF `.bss` Offset|Size (B)|`addr % 32`|Ledger Memory Row|
|---|---:|---:|---:|---|
|`g_pp_d13`|`0x00056620`|`16`|`0`|`p0_mem_{r,w}32_ab2, p1/p2_mem_r32_ab2`|
|`g_pp_w18`|`0x00056600`|`16`|`0`|`p0_mem_{r,w}32_ab2, p1_mem_r32_ab2`|
|`g_pp_d13_imj0`|`0x000565e0`|`16`|`0`|`p0_mem_{r,w}32_ab2, p1_mem_r32_ab2`|
|`g_pp_d13_imj1`|`0x000565c0`|`16`|`0`|`p0_mem_{r,w}32_ab2, p1_mem_r32_ab2`|
|`g_pp_w14_t`|`0x000565a0`|`32`|`0`|`p0_mem_w32_ab3 (fixed const reads in eq17)`|
|`g_p2_live`|`0x00006440`|`32`|`0`|lane select/merge gates of Table 2.3C (one aligned word)|
|`g_p2_b0`|`0x00006420`|`32`|`0`|lane select/merge gates of Table 2.3C (one aligned word)|
|`g_p2_b1`|`0x00006400`|`32`|`0`|lane select/merge gates of Table 2.3C (one aligned word)|
|`g_p2_dw7s`|`0x000063e0`|`32`|`0`|lane select/merge gates of Table 2.3C (one aligned word)|

#### Table 2.3B-Local (pl7d): Phase-0 Stack-Local Arrays (All Non-`g_pp_*` Subscripts in `L574-L718`): Register-File Lowering, Table 2.3D
*(Full subscript audit confirms ONLY these local arrays exist alongside the `g_pp_*` banks (`find_rch_exact` local `dp/val/stk_s/stk_w/stk_a[33]` are lowered to register files in Table 2.3D, C `L871-L910`). `piv/rhs[32]` in both `pp_f14_exact_sat` (C `L1053-L1058`) and `pp_find_w14_wit` (C `L1060`; `<=6*2048` extra calls) and `t_vals/t_n0/t_n1/t_d5[16]` (C `L1107-L1116`) are ordinary stack arrays with NO alignment assumption: pl7d replaces the former aligned-word addressed-memory rows by a complete register-file lowering, Table 2.3D. `g_pp_d13/w18/imj0/imj1` (`ab2`) and `g_pp_w14_t` (`ab3`) are explicitly billed! **Mapping (pl7d):** each local array is `N` independent registers of `w` bits (`piv`: 32 x 32 b, `rhs`: 32 x 8 b, `t_*`: 16 x 32 b each), initial value constant 0 (`={0u}` is the constant-0 wire, no gate), NO packing and NO 32-byte alignment; every read is the `(N-1)`-MUX2-per-bit tree driven by the index bits, every write is an index decoder plus a per-register per-bit load/hold MUX2; therefore no lane select is charged and the pl7 `piv` lane selects are removed from `P0_pack_u32r` / `P0_pack_u32w` of Table 2.3. In-range: `piv[b]`, `rhs[b]` have `b<31u` (C `L1054`, `L1055`); `piv[pb]`, `rhs[pb]` are reached only inside `while(row)` where `pb` scans down from `31u` to the highest set bit of the non-zero `row` (C `L1057`), so `0<=pb<=31`; `t_*[z]` have `z<nt<=16u` (C `L1110`, `L1111`, `L1116`).)*
|Local / Small Array (C Lines)|Type / Shape|Read / Write Cost (g)|Worst-Case Reads|Worst-Case Writes|
|---|---|---|---|---|
|`piv[32]` (`L1053`, `L1057`)|`u32`, 32 registers x 32 b|`2976` / `3137`|`133156962304` (register-file read)|`6309019648` (register-file write)|
|`rhs[32]` (`L1053`, `L1057`)|`u8`, 32 registers x 8 b|`744` / `833`|`66584969216` (register-file read)|`6309019648` (register-file write)|
|`t_vals,t_n0,t_n1,t_d5[16]` (`L1107`)|`u32`, 4 arrays of 16 registers x 32 b|`1440` / `1568`|`3147456` (register-file read)|`640` (register-file write)|
|`g_pp_{d13,w18,d13_imj0,d13_imj1}[4]`|`u32`, `(32,2)`|`288` / `382`|`32` (`p0_mem_r32_ab2`)|`16` (`p0_mem_w32_ab2`)|
|`g_pp_w14_t[8]`|`u32`, `(32,3)`|`672` / `766`|`0` (const idx)|`6` (`p0_mem_w32_ab3`)|

### Table 2.5: Exact CSE 2-Input DAG Lowering of `nomB+alt` 7-Stage `bool_f6_s0_v2..s4c_v2` (`89/85/101/73/142/95/156`), Optimal `Dadda255`, and Narrow `u42..u34` Caps (`L1112-L1319`)
*(Identity: `g_c_C6B[ci] = (c6_base + 2u) - fv + (a5 & a4) (mod 2^32)` absorbs `mb` so `S0..S4c` drop `mb` completely! `S0` explicitly bills `lv & ~w4` (`88+1=89 g`), verified verbatim by `verify_r42_f9fe_kat.py` (`kat_bad=0`). Verified across `4*18,112=72,448` `F_6` words + `400k` random tuples (`cs_ovf=0`, `w6p_rtbad=0`), `100k`+ Dadda255 vectors (`bad=0`).)*
|Function (C Lines)|Width / Filter|Exact CSE 2-Input DAG|g/eval|Enforced `mult` / Macro|Gates / Macro|
|---|---|---|---:|---:|---:|
|`bool_f6_s0_v2` (`L1218-L1227`)|`[0..4]`, `fa_cout(b0)`, `lv&~w4`|`sg_lo+s4+mj+nc+ab+fc+co0/co1+w4+lv&~w4`|`89`|`4380866641920`|`389897131130880`|
|`bool_f6_s1_v2` (`L1228-L1235`)|`[4..7]`, deferred cout, `~w7`|`sg_hi+mj+nc+CSA+w5,w7`|`85`|`2233582693433`|`189854528941805`|
|`bool_f6_s2_v2` (`L1236-L1242`)|`[8..11]`, `w5,v=w8,q=w9,b1`|`k=4` + `(w5==w11)&(v|q)&(~w5|v)&(~v|~(w5^q^b1))`|`101`|`1122690493416`|`113391739835016`|
|`bool_f6_s3_v2` (`L1243-L1249`)|`[12..14]`, `~w14&(~v|(w13^q^b0))`|`k=3` + tight clause (`p_S4a=1/64`)|`73`|`215586896281`|`15737843428513`|
|`bool_f6_s4a_v2` (`L1250-L1256`)|`[15..20]`, `~w18&~w19&~w20&~(w5&~w15)`|`k=6` + tight clause|`142`|`75954807115`|`10785582610330`|
|`bool_f6_s4b_v2` (`L1257-L1262`)|`[21..24]`, `~w22&~w24&(w12^w23==0)`|`k=4` (`p_S4c<=7/32768`)|`95`|`9728273861`|`924186016795`|
|`bool_f6_s4c_v2` (`L1263-L1268`)|`[25..31]`, rem. 5 lin + `w15|(w31^b1)`|`k=7` no cout|`156`|`1680826049`|`262208863644`|
|`bool_popcnt255_dadda` (`L1112-L1209`)|`255b -> 8b` (`S1,S2`, bit63 w3=0)|`247 FA x 5 = 1235` (0 HA, 0 XOR)|`1235`|`34359738368`|`42434276884480`|
|`n3_loc` local counter (`L1409`)|`8b` inside `if(_p3)`|`7 HA + 1 XOR = 15 g`|`15`|`215586896281`|`3233803444215`|
|`bool_add_u8_cmp_s1/s2/s3` (`L1210-L1217`)|`u42/u41/u38` `+u8 < CAP`|exact add+const-cmp DAGs|`192/188/176`|`17179869184` ea|`9552007266304`|
|`bool_inc_cmp_s4a/b/c` (`L1213-L1217`, masks `L1661-L1663`)|`u38/u37/u34` `+1 < CAP`; enforcement: the mask width is >= log2(max count) so the counter cannot wrap: s4a counts every `_p3` event, max `R42_CAP_S3_MACRO+254` = 215586896281 < 2^38; s4b counts s4a-accepted events <= `R42_CAP_S4A_MACRO` = 75954807115 < 2^37; s4c counts s4b-accepted events <= `R42_CAP_S4B_MACRO` = 9728273861 < 2^34|exact inc+const-cmp DAGs (`4w-2`)|`150/146/134`|`215586896281 / 75954807115 / 9728273861` calls|`44731024978314`|
|**Total `staged_f6 + dadda255 + n3_loc + caps`**|—|**Sum verified == ledger**|—|—|**`820804333400296`**|

### Table 2.6: Exact Primitive-Count Lowering of `bool_eval_outer_r42` (`L1072-L1080`, `16388` g/exec)
*(Programmatically checked against `r42_s7f_v3_m255.c`. Constant-mask `^`/`|` charged conservatively as full 32-bit `xor32`/`or32`; `CH(e,f,g)=96 g`; `~EL14,~ER14` NOT=`0 g`; hoisted `g_p1_{el,rh}_b*` adders `2*bool_add_b21(21)+4*bool_add_b25(13)=94 g` included inline here!)*
|Primitive / Helper|Basis (g)|Count|Gates|
|---|---:|---:|---:|
|`bool_S0_64` / `bool_S1_64` (`L345`)|`64`|`15` / `7`|`1408`|
|`add32` (`+`) / `sub32` (`-`)|`154`|`15` / `64`|`12166`|
|`xor32` (`^`, excl. `CH`) / `and32` (`&`, excl. `CH`) / `or32` (`|`)|`32`|`41` / `20` / `10`|`2272`|
|`CH(e,f,g)` (`2*xor32+and32`)|`96`|`4`|`384`|
|`bool_el15_from_er15` / `bool_s1_el15_from_er15` (`L356`)|`32`|`1` / `1`|`64`|
|`bool_add_b21` (`L741`) / `bool_add_b25` (`L742`)|`21` / `13`|`2` / `4`|`94`|
|**Total `bool_eval_outer_r42` (`p1_bool_eval_outer` / exec)**|—|—|**`16388`**|

### Table 2.7: Exact Python-`ast` Primitive-Count Lowering of Winner-1 Phase-1 DFS Helpers (`L744-L1061`)
*(Every single non-trivial helper below is programmatically asserted against `r42_s7f_v3_m255.c`. `^1` NOT, `&1u` mask, const shifts, and disjoint `|(x<<k)` bit-packing cost `0 g`. `bool_lfsr4=1`, `bool_eq4_1=3`, `bool_f13_step_k=52`, `bool_inc28/36=53/69`.)*
|Helper / Macro (C Line)|AND / OR / XOR (NOT=0)|g/call|
|---|---|---:|
|`_W1_EX_BASE` (`L806`)|`12 / 0 / 35` (`5 NOT`)|`47`|
|`bool_w1_adv_00_r` (`L744`)|`22 / 7 / 9` (`12 NOT`)|`38`|
|`bool_w1_adv_10_r` (`L753`)|`20 / 9 / 13` (`20 NOT`)|`42`|
|`bool_w1_adv_01_r` (`L764`)|`26 / 11 / 29` (`20 NOT`)|`66`|
|`bool_w1_adv_11_r` (`L778`)|`24 / 13 / 29` (`26 NOT`)|`66`|
|`bool_w1_adv_ex1` (`L796`)|`24 / 9 / 21` (`12 NOT`)|`54`|
|`bool_w1_gm12` (`L792`, 64/64 exact)|`5 / 1 / 7` (`5 NOT`)|`13`|
|`bool_f13_step_k` (`L358`, all wrappers)|`x/d+4*BOR3+m/c+4*FA+4`|`52`|
|`bool_inc28` / `bool_inc36` (`L357`)|`2w-3` (`w=28,36`)|`53` / `69`|

|Direct Component (Caller Lines)|Composite Lowering per Event|Actual (g)|Billed (g)|
|---|---|---:|---:|
|`p1_bool_v6_quad` (`dfs_L_b0..b13`, `L1060`)|`_W1_EX_BASE(47)+dbok(19)=66`|`66`|`66`|
|`p1_bool_v6_pair17` (`dfs_L_b16..b28`, `L872`)|`2*_W1_EX_BASE(94)+db(5)+gm12(13)=112`|`112`|`112`|
|`p1_bool_v6_pair18` (`dfs_L_b15..b30`, `L827`)|`2*_W1_EX_BASE(94)+db(19)=113`|`113`|`113`|
|`p1_bool_v6_ex1` (inlined `b4..b31`)|`_W1_EX_BASE(47)+b19/b26/cnt(<=7)=54`|`54`|`54`|
|`p1_bool_w1_adv` (`ADV_EX_EV` / `ADV_MAX_EV`)|`p15+ex1`: `adv_ex1=54`; `quad+p16`: `max=66`|`<=54`/`<=66`|`54` / `66`|
|`p1_bool_v6_inc_hi` (`q/p15/p16/ex1_hi`)|`bool_inc28` / `bool_inc36`|`53` / `69`|`53` / `69`|
|`p1_bool_v6_eq17_leaf` (`eq17_leaf_v13`, `L738`)|`2*S0_64+2*S1_64=256`; `_db_l` (`+1 add32,+1 or32`) in `C95-p1c`|`256`|`256`|
|`p1_bool_f13_pair` (`dfs_f13_b*`, `L733-L737`)|`2*bool_f13_step_k(52)`|`104`|`107`|
|`p1_bool_f13_ex1` (inlined `bool_f13_step_w`)|`1*bool_f13_step_k(52)`|`52`|`52`|

## 3. Exact Phase-1 (`B_WIN_P1 = 2968088423300723610486615650296`, `272,793.91 g/out`) & Phase-2 (`B_MACRO_P2_TOT = 1768894802615554`, `102,963.23 g/draw`)
### Table 3.3: Phase-1 Per-Window Category Totals (`P1_G_WIN = 4588882391`, `4x d13/w18 = 2.959525x`, `Y_REL=3.36x`)
|Category|Count / Win|Cap (g)|Gates / Win|
|---|---:|---:|---:|
|`p1_int32_add`|`48602870568934495367556112`|`154`|`7484842067615912286603641248`|
|`p1_int32_and`|`322594226152549317861093888`|`32`|`10323015236881578171555004416`|
|`p1_int32_equal`|`36176429823877336845487120`|`63`|`2279115078904272221265688560`|
|`p1_int32_or`|`99287245241162655182079744`|`32`|`3177191847717204965826551808`|
|`p1_int32_select`|`16322239917496175824241664`|`96`|`1566935032079632879127199744`|
|`p1_int32_subtract`|`470369463348837962363528448`|`154`|`72436897355721046203983380992`|
|`p1_int32_ucompare`|`15806101972433970849681936`|`125`|`1975762746554246356210242000`|
|`p1_int32_xor`|`107947422519711534585594624`|`32`|`3454317520630769106739027968`|
|`p1_int64_add`|`310980022465015210459859044`|`314`|`97647727054014776084395739816`|
|`p1_int64_and`|`2979204436890148553731328`|`64`|`190669083960969507438804992`|
|`p1_int64_equal`|`6199777532179734498954068`|`127`|`787371746586826281367166636`|
|`p1_int64_or`|`771904199574335382097408`|`64`|`49401868772757464454234112`|
|`p1_int64_select`|`561308206033385919651840`|`192`|`107771175558410096573153280`|
|`p1_int64_ucompare`|`10885237953470373610482564`|`253`|`2753965202228004523452088692`|
|`p1_mem_r1_ab5`|`85821305078337847296000`|`93`|`7981381372285419798528000`|
|`p1_mem_r1_ab7`|`85821305078337847296000`|`381`|`32697917234846719819776000`|
|`p1_mem_r32_ab13`|`2193329571239797375488`|`786336`|`1724694001730417309051731968`|
|`p1_mem_r32_ab2`|`2212840820253035414912`|`288`|`637298156232874199494656`|
|`p1_mem_r32_ab4`|`21455326269584461824000`|`1440`|`30895669828201625026560000`|
|`p1_mem_r32_ab6`|`21455326269584461824000`|`6048`|`129761813278446825111552000`|
|`p1_mem_r256_ab5`|`107276631347922309120000`|`23808`|`2554042039131334335528960000`|
[RE-KEYED] p1_mem_r64_ab2 removed: g_p2_{live,b0,b1,dw7s} are u64[4] (32 B, one aligned 256-bit word, L731), so there is no addressed word memory; lane select / read-modify-write merge is counted in the lane-gate components of Table 2.3C.
|`p1_mem_r64_ab6`|`2568392761747857889721120`|`12096`|`31067278846102089034066667520`|
|`p1_mem_r256_ab6`|`2740917930939414998016`|`48384`|`132616573170572655264006144`|
|`p1_mem_r8_ab4`|`85821305078337847296000`|`360`|`30895669828201625026560000`|
|`p1_mem_r8_ab6`|`2568352347115320617467904`|`1512`|`3883348748838364773611470848`|
|`p1_mem_w1_ab5`|`21455326269584461824000`|`158`|`3389941550594344968192000`|
|`p1_mem_w1_ab7`|`85821305078337847296000`|`638`|`54753992639979546574848000`|
|`p1_mem_w32_ab13`|`2193329571239797375488`|`802814`|`1760835686405306690205023232`|
|`p1_mem_w32_ab4`|`21455326269584461824000`|`1566`|`33599040938169267216384000`|
|`p1_mem_w32_ab6`|`21455326269584461824000`|`6270`|`134524895710294575636480000`|
|`p1_mem_w256_ab5`|`42867741886629754724352`|`24638`|`1056175424602783896898584576`|
[RE-KEYED] p1_mem_w64_ab2 removed: g_p2_{live,b0,b1,dw7s} are u64[4] (32 B, one aligned 256-bit word, L731), so there is no addressed word memory; lane select / read-modify-write merge is counted in the lane-gate components of Table 2.3C.
|`p1_mem_w64_ab6`|`40414632537272253216`|`12414`|`501707248317697751423424`|
|`p1_mem_w256_ab6`|`691934272194098893824`|`49278`|`34097137065180805289859072`|
|`p1_mem_w8_ab4`|`42910652539168923648000`|`414`|`17765010151215934390272000`|
|`p1_mem_w8_ab6`|`5136705306573558466333584`|`1662`|`8537204219525254171046416608`|
|`p1_mem_w256_ab3`|`10727663134792230912`|`6158`|`66060949584050557956096`|

#### C95-p1a: `p1_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`, Section 2.1 `MUX2` = `3 g/bit`)
|Source Region|C Lines|`dc`/`wb` Per-Bit Breakdown|Enforced `mult`|`dc`/it|`wb`/it|`mult*dc`|`mult*wb`|
|---|---|---|---:|---:|---:|---:|---:|
|`D0_p1_win_ctrl`|`L1091-L1098`|win loop/sub break/done; 10 ctr resets|`1`|`16`|`2048`|`16`|`2048`|
|`D0_p1_sub_loop`|`L1085-L1090`|sub<N_SUB, 2 breaks, blk loop; resets incl. hoisted|`17179869184`|`7`|`1152`|`120259084288`|`19791209299968`|
|`D0a_p1_turboshake128`|`L324-L329;L1088,L730`|blk_loop+f13_leaf(CAP_F14)+rsv; 256b ctr; 25x64b|`1208938317941705614675328`|`2`|`1600`|`2417876635883411229350656`|`1934301308706728983480524800`|
|`D1_blk_loop`|`L1085-L1090`|P1_SUB_STOP() 9-way OR; 4x64b+hi updates|`1208925819614629174706176`|`12`|`1088`|`14507109835375550096474112`|`1315311291740716542080319488`|
|`D1_eval_outer`|`L1072-L1080`|SSA + 12 hoisted g_p1_{el,rh}_b* stores (+384b)|`10880332376531662572355584`|`0`|`1184`|`0`|`12882313533813488485669011456`|
|`D2_v6_quad`|`L1030-L1062`|8 Winner-1 quad nodes|`1492535241793998186564550656`|`5`|`16`|`7462676208969990932822753280`|`23880563868703970985032810496`|
|`D2_v6_pair17`|`L872-L882`|5 Winner-1 p15 nodes incl. gm12/b0|`2262093872517924674655485952`|`4`|`10`|`9048375490071698698621943808`|`22620938725179246746554859520`|
|`D2_v6_pair18`|`L827-L894`|11 Winner-1 p16 nodes incl. b20 4-way|`3829204517279386181484675072`|`5`|`12`|`19146022586396930907423375360`|`45950454207352634177816100864`|
|`D2_v6_ex1`|`L827-L1060`|inlined ex1 nodes incl. b19e/b26e|`3613631436482196897181728768`|`2`|`6`|`7227262872964393794363457536`|`21681788618893181383090372608`|
|`D2_v6_inc_hi19`|`L1030-L1062`|g_p1_q_hi bool_inc28|`99502349452933219309584384`|`0`|`28`|`0`|`2786065784682130140668362752`|
|`D2_v6_inc_hi29`|`L872-L1060`|p15_hi+ex1_hi bool_inc36|`391715020600008121969016832`|`0`|`36`|`0`|`14101740741600292390884605952`|
|`D2_v6_inc_hi28`|`L827-L894`|p16_hi bool_inc36|`255280301151959092509540352`|`0`|`36`|`0`|`9190090841470527330343452672`|
|`D3a_eq17_leaf`|`L738-L742`|27x32b g_f14_* + 6x d13_id/rhs14 stores|`13298449849919950320304128`|`9`|`1056`|`119686048649279552882737152`|`14043163041515467538241159168`|
|`D3c_f13_pair`|`L733-L737`|5 dfs_f13_b* nodes (6x/eq17)|`122361775867252245750874112`|`5`|`64`|`611808879336261228754370560`|`7831153655504143728055943168`|
|`D3d_f13_ex1`|`L733-L737`|inlined bool_f13_step_w|`163227863357011892801372160`|`2`|`64`|`326455726714023785602744320`|`10446583254848761139287818240`|
|`D3b_f13_leaf`|`L728-L732`|n_f14<CAP && !done; g_surv_f14(+d13_id)|`534875639244191104`|`8`|`1056`|`4279005113953528832`|`564828675041865805824`|
|`D5_close_eq13`|`L529-L539`|eq13 bitwave+extract+i13 loop (+d13_id)|`534875639244191104`|`4194368`|`8389696`|`2243465265225379352502272`|`4487444011064433128464384`|
|`D6_ext12_r12`|`L537-L545`|eq12 bitwave+extract+i12 loop|`77467277987206672`|`4194368`|`8388608`|`324926271836644074423296`|`649842627861705786392576`|
|`D7a_rch_dp`|`L422-L461`|8-state backward DP|`167619736481128608`|`3200`|`65536`|`536383156739611545600`|`10985127050027244453888`|
|`D7b_rch_dfs`|`L422-L461`|DFS step incl. post-cap return (HI=28)|`172145469366119080416`|`64`|`512`|`11017310039431621146624`|`88138480315452969172992`|
|`D8_s3_r8_f7_ver`|`L462-L573`|scan_ch+count_f7+verify+c6_base+2u-fv+(a5&a4)+B01+D13_ID|`5363831567396115456`|`80000`|`160008`|`429106525391689236480000`|`858255961435917641883648`|
|**SUM**|—|—|—|`dc=43962221855608492979905917712`|`wb=188670564105047711941050816512`|`3*(dc+wb)=697898357881968614762870202672`|`+fr=23662615016409477489357535488=721560972898378092252227738160`|

#### C95-p1b: `p1` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`, Section 2.1)
|Function|`K_f`|`W_a`|`W_r`|Calls|g/call|Total|
|---|---:|---:|---:|---:|---:|---:|
|`dfs_L_b*` (24 Winner-1 `K_f=1` nodes)|`1`|`128`|`0`|`7583833631591309042704711680`|`3`|`22751500894773927128114135040`|
|`dfs_f13_b*` (5 `K_f=1` nodes, 6x/eq17)|`1`|`64`|`0`|`122361775867252245750874112`|`3`|`367085327601756737252622336`|
|`eq17_leaf_v13` (6 calls to `dfs_f13_b0`)|`6`|`0`|`0`|`13298449849919950320304128`|`18`|`239372097298559105765474304`|
|`f13_leaf_v13`|`1`|`0`|`0`|`534875639244191104`|`3`|`1604626917732573312`|
|`phase1_eval_outer` (9/blk)|`9`|`0`|`0`|`10880332376531662572355584`|`27`|`293768974166354889453600768`|
|`phase1_run_subwindow` / `window`|`1`/`1`|`0`|`0`/`32`|`17179869184`|`3`/`96`|`1700807049216`|
|`bitwave_lsb_exists_full` / `extract_lsbeq_fiber`|`2`/`2`|`416`/`576`|`32`/`32`|`612342917231397776`|`1446`/`1926`|`2064820316904273300672`|
|`find_rch_exact`|`2`|`288`|`96`|`167619736481128608`|`3030`|`507887801537819682240`|
|`verify_phase1_core_r42`|`1`|`128`|`288`|`5363831567396115456`|`867`|`4650441968932432100352`|
|`phase1_close_f14_survivor`|`1`|`0`|`32`|`534875639244191104`|`99`|`52952688285174919296`|
|`turboshake128_block_1344` (`L1088,L730,P2`)|`3`|`0`|`0`|`1208938317941705614675328`|`9`|`10880444861475350532077952`|
|**SUM_FRAMES**|—|—|—|—|—|**`23662615016409477489357535488`**|
*(Completeness: every Phase-1 function in `r42_s7f_v3_m255.c` is partitioned across `D0..D8`, `p1_bool_*`, and `C95-p1b`; zero uncharged branches, loops, calls, or global writes. Packed-lane accesses of `g_c_*` / `g_p2_*` (online generation `L1013-L1021`, duplicate scan `L1015-L1017`, bank construction `L1904-L1905`) are charged as aligned `w256` word accesses (`p1_mem_{r,w}256_ab5/6/3`) plus the lane select / mask-merge gates of the Phase-1 lane-gate component of Table 2.3C.)*

#### C95-p1c: `p1_*` Category-Count Derivation (`mult * ops/iter` == Ledger; `g_c_*` u32 in `w256 ab5` (+ `pack` lane gates), `g_c_KEY` u64 in `w256 ab6`, `g_c_{B01,D13_ID}` u8 in `w256 ab3`, mapping in Table 2.3C)
|Category|Sum / Win|Terms (`region:mult*ops=prod`)|
|---|---:|---|
|`p1_int32_add`|`48602870568934495367556112`|D0_p1_win_ctrl:1*16=16+D0_p1_sub_loop:17179869184*1=17179869184+D1_blk_loop:1208925819614629174706176*1=1208925819614629174706176+D5_close_eq13:534875639244191104*75661428=40469454667628339633536512+D6_ext12_r12:77467277987206672*75497536=5848588608661143258760192+D8_s3_r8_f7_ver:5363831567396115456*200007=1072803860300194864008192+D7a_rch_dp:167619736481128608*2048=343285220313351389184+D7b_rch_dfs:172145469366119080416*16=2754327509857905286656|
|`p1_int32_and`|`322594226152549317861093888`|D3a_eq17_leaf:13298449849919950320304128*16=212775197598719205124866048+D5_close_eq13:534875639244191104*177787412=95094155643070372413582848+D6_ext12_r12:77467277987206672*171969664=13322021766454527682398208+D8_s3_r8_f7_ver:5363831567396115456*260000=1394596207522990018560000+D7a_rch_dp:167619736481128608*16384=2746281762506811113472+D7b_rch_dfs:172145469366119080416*32=5508655019715810573312|
|`p1_int32_equal`|`36176429823877336845487120`|D0_p1_win_ctrl:1*16=16+D3b_f13_leaf:534875639244191104*1=534875639244191104+D5_close_eq13:534875639244191104*58724352=31410225315200892346564608+D6_ext12_r12:77467277987206672*58720256=4548898395031940504748032+D8_s3_r8_f7_ver:5363831567396115456*40000=214553262695844618240000+D7a_rch_dp:167619736481128608*4096=686570440626702778368+D7b_rch_dfs:172145469366119080416*12=2065745632393428964992|
|`p1_int32_or`|`99287245241162655182079744`|D3a_eq17_leaf:13298449849919950320304128*5=66492249249599751601520640+D5_close_eq13:534875639244191104*53217344=28464660890878017983307776+D6_ext12_r12:77467277987206672*50333056=3899164841097640705349632+D8_s3_r8_f7_ver:5363831567396115456*80000=429106525391689236480000+D7a_rch_dp:167619736481128608*4096=686570440626702778368+D7b_rch_dfs:172145469366119080416*8=1377163754928952643328|
|`p1_int32_select`|`16322239917496175824241664`|D5_close_eq13:534875639244191104*26871008=14372647581135773109112832+D6_ext12_r12:77467277987206672*25166656=1949592336360402715128832|
|`p1_int32_subtract`|`470369463348837962363528448`|D3a_eq17_leaf:13298449849919950320304128*33=438848845047358360570036224+D3b_f13_leaf:534875639244191104*2=1069751278488382208+D5_close_eq13:534875639244191104*50429992=26973774208079443421191168+D6_ext12_r12:77467277987206672*50331648=3899055767170234718355456+D8_s3_r8_f7_ver:5363831567396115456*120000=643659788087533854720000+D7a_rch_dp:167619736481128608*8192=1373140881253405556736+D7b_rch_dfs:172145469366119080416*16=2754327509857905286656|
|`p1_int32_ucompare`|`15806101972433970849681936`|D0_p1_win_ctrl:1*16=16+D5_close_eq13:534875639244191104*25301154=13532970919365722727734016+D6_ext12_r12:77467277987206672*25165952=1949537799396699721631744+D8_s3_r8_f7_ver:5363831567396115456*60000=321829894043766927360000+D7a_rch_dp:167619736481128608*2304=386195872852520312832+D7b_rch_dfs:172145469366119080416*8=1377163754928952643328|
|`p1_int32_xor`|`107947422519711534585594624`|D3a_eq17_leaf:13298449849919950320304128*6=79790699099519701921824768+D5_close_eq13:534875639244191104*45156638=24153185616368531286148352+D6_ext12_r12:77467277987206672*41944576=3249332129047517281411072+D8_s3_r8_f7_ver:5363831567396115456*140000=750936419435456163840000+D7a_rch_dp:167619736481128608*3072=514927830470027083776+D7b_rch_dfs:172145469366119080416*16=2754327509857905286656|
|`p1_int64_add`|`310980022465015210459859044`|D0_p1_win_ctrl:1*4=4+D0a_p1_turboshake128:1208938317941705614675328*4=4835753271766822458701312+D1_blk_loop:1208925819614629174706176*4=4835703278458516698824704+D3a_eq17_leaf:13298449849919950320304128*1=13298449849919950320304128+D3c_f13_pair:122361775867252245750874112*1=122361775867252245750874112+D3d_f13_ex1:163227863357011892801372160*1=163227863357011892801372160+D3b_f13_leaf:534875639244191104*1=534875639244191104+D5_close_eq13:534875639244191104*4098=2191920369622695144192+D6_ext12_r12:77467277987206672*34=2633887451565026848+D8_s3_r8_f7_ver:5363831567396115456*16=85821305078337847296+D1_blk_loop_b2021:1208925819614629174706176*2=2417851639229258349412352+D7b_rch_dfs:172145469366119080416*2=344290938732238160832|
|`p1_int64_and`|`2979204436890148553731328`|D0a_p1_turboshake128:1208938317941705614675328*2=2417876635883411229350656+D5_close_eq13:534875639244191104*1049376=561285658807512283951104+D6_ext12_r12:77467277987206672*544=42142199225040429568|
|`p1_int64_equal`|`6199777532179734498954068`|D0_p1_win_ctrl:1*4=4+D0a_p1_turboshake128:1208938317941705614675328*3=3626814953825116844025984+D5_close_eq13:534875639244191104*4198434=2245640069574546233531136+D6_ext12_r12:77467277987206672*4194337=324923870351026471016464+D8_s3_r8_f7_ver:5363831567396115456*383=2054347490312712219648+D7b_rch_dfs:172145469366119080416*2=344290938732238160832|
|`p1_int64_or`|`771904199574335382097408`|D5_close_eq13:534875639244191104*1442880=771761362352658460139520+D6_ext12_r12:77467277987206672*736=57015916598584110592+D8_s3_r8_f7_ver:5363831567396115456*16=85821305078337847296|
|`p1_int64_select`|`561308206033385919651840`|D5_close_eq13:534875639244191104*1049344=561268542787056469835776+D6_ext12_r12:77467277987206672*512=39663246329449816064|
|`p1_int64_ucompare`|`10885237953470373610482564`|D0_p1_win_ctrl:1*4=4+D0_p1_sub_loop:17179869184*2=34359738368+D1_blk_loop:1208925819614629174706176*9=10880332376531662572355584+D3b_f13_leaf:534875639244191104*1=534875639244191104+D5_close_eq13:534875639244191104*8196=4383840739245390288384+D6_ext12_r12:77467277987206672*68=5267774903130053696+D8_s3_r8_f7_ver:5363831567396115456*32=171642610156675694592+D7b_rch_dfs:172145469366119080416*2=344290938732238160832|
|`p1_mem_r1_ab5`|`85821305078337847296000`|D8_s3_r8_f7_ver:5363831567396115456*16000=85821305078337847296000|
|`p1_mem_r1_ab7`|`85821305078337847296000`|D8_s3_r8_f7_ver:5363831567396115456*16000=85821305078337847296000|
|`p1_mem_r32_ab13`|`2193329571239797375488`|D5_close_eq13:534875639244191104*4096=2190850618344206761984+D6_ext12_r12:77467277987206672*32=2478952895590613504|
|`p1_mem_r32_ab2`|`2212840820253035414912`|D3b_f13_leaf_close:534875639244191104*1=534875639244191104+D5_ext13_d13:534875639244191104*4096=2190850618344206761984+D8_s3_r8_f7_ver:5363831567396115456*4=21455326269584461824|
|`p1_mem_r32_ab4`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_r32_ab6`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_r256_ab5`|`107276631347922309120000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000+D8_s3_r8_f7_ver:5363831567396115456*16000=85821305078337847296000|
[RE-KEYED] p1_mem_r64_ab2 removed: g_p2_{live,b0,b1,dw7s} are u64[4] (32 B, one aligned 256-bit word, L731), so there is no addressed word memory; lane select / read-modify-write merge is counted in the lane-gate components of Table 2.3C.
|`p1_mem_r64_ab6`|`2568392761747857889721120`|D5_close_eq13:534875639244191104*4194370=2243466334976657840884480+D6_ext12_r12:77467277987206672*4194370=324926426771200048836640|
|`p1_mem_r256_ab6`|`2740917930939414998016`|D8_s3_r8_f7_ver:5363831567396115456*256=1373140881253405556736+D8_s3_r8_f7_ver:5363831567396115456*255=1367777049686009441280|
|`p1_mem_r8_ab4`|`85821305078337847296000`|D8_s3_r8_f7_ver:5363831567396115456*16000=85821305078337847296000|
|`p1_mem_r8_ab6`|`2568352347115320617467904`|D5_close_eq13:534875639244191104*4194304=2243431033184467724271616+D6_ext12_r12:77467277987206672*4194304=324921313930852893196288|
|`p1_mem_w1_ab5`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_w1_ab7`|`85821305078337847296000`|D8_s3_r8_f7_ver:5363831567396115456*16000=85821305078337847296000|
|`p1_mem_w32_ab13`|`2193329571239797375488`|D5_close_eq13:534875639244191104*4096=2190850618344206761984+D6_ext12_r12:77467277987206672*32=2478952895590613504|
|`p1_mem_w32_ab4`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_w32_ab6`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_w256_ab5`|`42867741886629754724352`|D8_s3_r8_f7_ver:5363831567396115456*3996=21433870943314877362176+D8_s3_r8_f7_ver:5363831567396115456*3996=21433870943314877362176|
[RE-KEYED] p1_mem_w64_ab2 removed: g_p2_{live,b0,b1,dw7s} are u64[4] (32 B, one aligned 256-bit word, L731), so there is no addressed word memory; lane select / read-modify-write merge is counted in the lane-gate components of Table 2.3C.
|`p1_mem_w64_ab6`|`40414632537272253216`|D5_close_eq13:534875639244191104*66=35301792190116612864+D6_ext12_r12:77467277987206672*66=5112840347155640352|
|`p1_mem_w256_ab6`|`691934272194098893824`|D8_s3_r8_f7_ver:5363831567396115456*128=686570440626702778368+D8_s3_r8_f7_ver:5363831567396115456*1=5363831567396115456|
|`p1_mem_w8_ab4`|`42910652539168923648000`|D8_s3_r8_f7_ver:5363831567396115456*8000=42910652539168923648000|
|`p1_mem_w8_ab6`|`5136705306573558466333584`|D5_close_eq13:534875639244191104*8388609=4486862601244574692734336+D6_ext12_r12:77467277987206672*8388609=649842705328983773599248|
|`p1_mem_w256_ab3`|`10727663134792230912`|D8_s3_r8_f7_ver:5363831567396115456*2=10727663134792230912|

### Table 3.4: Phase-2 Per-Macro-Window (`M_max=255`, `ab=8`, `lam=250.0`, `K_MACRO=4` x `2^32`, `B_MACRO_P2_TOT=1768894802615554` g/macro)
|Category|Count / Macro|Cap (g)|Gates / Macro|
|---|---:|---:|---:|
|`p2_int32_add`|`3162974992886`|`154`|`487098148904444`|
|`p2_int32_and`|`928567960724`|`32`|`29714174743168`|
|`p2_int32_equal`|`17413869696`|`63`|`1097073790848`|
|`p2_int32_not_equal`|`5120`|`63`|`322560`|
|`p2_int32_or`|`52544634545`|`32`|`1681428305440`|
|`p2_int32_select`|`95000000`|`96`|`9120000000`|
|`p2_int32_subtract`|`774023552`|`154`|`119199627008`|
|`p2_int32_ucompare`|`17803870503`|`125`|`2225483812875`|
|`p2_int32_xor`|`1771346598592`|`32`|`56683091154944`|
|`p2_int64_add`|`6`|`314`|`1884`|
|`p2_int64_and`|`760002034`|`64`|`48640130176`|
|`p2_int64_equal`|`17844870967`|`127`|`2266298612809`|
|`p2_int64_or`|`51539608317`|`64`|`3298534932288`|
|`p2_int64_subtract`|`190000508`|`314`|`59660159512`|
|`p2_int64_ucompare`|`2`|`253`|`506`|
|`p2_mem_r32_ab2`|`512`|`288`|`147456`|
|`p2_mem_r256_ab5`|`383016448`|`23808`|`9118855593984`|
[RE-KEYED] p2_mem_r64_ab2 removed: g_p2_{live,b0,b1,dw7s} are u64[4] (32 B, one aligned 256-bit word, L731), so there is no addressed word memory; lane select / read-modify-write merge is counted in the lane-gate components of Table 2.3C.
|`p2_mem_r256_ab3`|`767`|`5376`|`4123392`|
[RE-KEYED] p2_mem_w64_ab2 removed: g_p2_{live,b0,b1,dw7s} are u64[4] (32 B, one aligned 256-bit word, L731), so there is no addressed word memory; lane select / read-modify-write merge is counted in the lane-gate components of Table 2.3C.
|`target_compressions` (`compress42_reg`, disjoint)|`6` (`6 * 31485242403394886186303489`)|`72913`|`437478`|

#### C95-p2a: `p2_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`, Section 2.1 `MUX2` = `3 g/bit`)
|Source Region|C Lines|`dc`/`wb` Per-Bit Breakdown|Enforced `mult`|`dc`/it|`wb`/it|`mult*dc`|`mult*wb`|
|---|---|---|---:|---:|---:|---:|---:|
|`A1_macro_win_ctrl`|`L1452-L1462`|`live/b0/b1[0..3]`+fill<=254+4 `kw`+resets|`1`|`512`|`16384`|`512`|`16384`|
|`A2_s15_hoist_preload`|`L1354-L1377`|96b ctr+Mode B 14w+`2x pp_s0inv_ch`+r0..14 hoist|`4`|`40`|`6144`|`160`|`24576`|
|`A2a_p2_turboshake128`|`L324-L329;L1453`|1 TS128 seed init (`g_p2_b0_c0..2`, cons. 1/mac)|`1`|`2`|`1600`|`2`|`1600`|
|`A3_sweep_r15_41`|`L1378-L1451`|loop(10)+255 `_p0`=`265`; `64+3*255+42+41+38+3+1=954b`|`17179869184`|`265`|`954`|`4552665333760`|`16389595201536`|
|`A3_s1_stage`|`L1409-L1439`|`if(_p1)`; `<=12b`|`2233582693433`|`1`|`12`|`2233582693433`|`26802992321196`|
|`A3_s2_stage`|`L1409-L1439`|`if(_p2)`; `<=12b`|`1122690493416`|`1`|`12`|`1122690493416`|`13472285920992`|
|`A3_s3_stage`|`L1409-L1439`|`if(_p3)`; `n3_loc` (`<=18b`)|`215586896281`|`1`|`18`|`215586896281`|`3880564133058`|
|`A3_s4a_stage`|`L1409-L1439`|`if(inc_cmp_s4a)`; `<=48b`|`215586896281`|`1`|`48`|`215586896281`|`10348171021488`|
|`A3_s4b_stage`|`L1409-L1439`|`if(s4a&&inc_cmp_s4b)`; `<=42b`|`75954807115`|`1`|`42`|`75954807115`|`3190101898830`|
|`A3_s4c_stage`|`L1409-L1439`|`if(s4b&&inc_cmp_s4c)`; `<=36b`|`9728273861`|`1`|`36`|`9728273861`|`350217858996`|
|`A4a_ctz_dispatch`|`L1444-L1449`|4x u64 6-step CTZ+off+while (`<=8`); `<=102b`|`95000254`|`8`|`102`|`760002032`|`9690025908`|
|`A4a_w7_check`|`L1331-L1335`|`ci<ncores && n_w7<CAP` + dw7 (`<=12`); `<=192b`|`95000000`|`12`|`192`|`1140000000`|`18240000000`|
|`A4b_w7p_verify`|`L1336-L1343`|`w6p` roundtrip+b01 (`<=16`); `<=1920b`|`27000000`|`16`|`1920`|`432000000`|`51840000000`|
|`A4c1_w16_match`|`L1320-L1330`|backward r=0..5 + `w16==w16_core` (`<=20`); `<=3600b`|`17000000`|`20`|`3600`|`340000000`|`61200000000`|
|`A4c2_full_confirm`|`L1269-L1319`|11 guards+b01/d13_id+`out_m0/m1` (`<=40`); `<=9920b`|`512`|`40`|`9920`|`20480`|`5079040`|
|**SUM**|—|—|—|`dc=8428467417333`|`wb=74574903503604`|`3*(dc+wb)=249010112762811`|`+fr=11088076521=249021200839332`|

#### C95-p2b: `p2` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`, Section 2.1)
|Function|`K_f`|`W_a`|`W_r`|Calls|g/call|Total|
|---|---:|---:|---:|---:|---:|---:|
|`compress42_reg` (`L330`)|`2`|`768`|`256`|`6`|`3846`|`23076`|
|`confirm_full_r42` (`L1269`)|`1`|`800`|`32`|`512`|`99`|`50688`|
|`confirm_candidate_r42` (`L1320`)|`1`|`800`|`32`|`17000000`|`99`|`1683000000`|
|`check_w7_hit_r42` (`L1331`, single CTZ site!)|`1`|`327`|`32`|`95000000`|`99`|`9405000000`|
|`run_window_r42` (`L1354`)|`1`|`0`|`32`|`4`|`99`|`396`|
|`turboshake128_block_1344` (`L324`)|`3`|`0`|`0`|`1`|`9`|`9`|
|`pp_s0inv_ch` (`L582`, P0+P2)|`2`|`32`|`32`|`8`|`294`|`2352`|
|**SUM_FRAMES**|—|—|—|—|—|**`11088076521`**|
*(Completeness: every Phase-2 line in `r42_s7f_v3_m255.c` is covered by `A1..A4c2`, `p2_bool_*`, `Table 2.4`, `Table 2.5`, and `C95-p2b`. `g_macro_n_s4a..s4c` enforce 0 slack; `g_macro_n_s1..s3 <= CAP_Si+254`; `g_macro_n_w7/w7p/f67/w16` strictly capped. Packed-lane reads of `g_c_*` and the `g_p2_*` mask accesses of filtering and verification (`L1720-L1724`, `L1731-L1732`, `L1769-L1777`, `L1782`, `L1787`) are charged as `p2_mem_r256_ab5/3` plus the lane gates of the Phase-2 lane-gate component of Table 2.3C.)*

#### C95-p2c: `p2_*` Category-Count Derivation (Explicit `mult * ops/iter` == Ledger; `g_c_*` u32 in `w256 ab5`, `g_c_D13_ID` u8 in `w256 ab3` (+ `pack` lane gates, Table 2.3C), `g_pp_d13` in `w32 ab2`)
|Category|Sum / Macro|Terms (`region:mult*ops=prod`)|
|---|---:|---|
|`p2_int32_add`|`3162974992886`|A2_s15_hoist_preload:4*268=1072+A3_sweep_r15_41:17179869184*184=3161095929856+A1_macro_win_ctrl:1*264=264+A4a_ctz_dispatch:95000254*1=95000254+A4a_w7_loop_scan:95000000*2=190000000+A4b_w7_check:95000000*5=475000000+A4b_w7p_verify:27000000*15=405000000+A4c1_w16_match:17000000*42=714000000+A4c2_full_confirm:512*120=61440|
|`p2_int32_and`|`928567960724`|A2_s15_hoist_preload:4*53=212+A3_sweep_r15_41:17179869184*54=927712935936+A4b_w7_check:95000000*3=285000000+A4b_w7p_verify:27000000*6=162000000+A4c1_w16_match:17000000*24=408000000+A4c2_full_confirm:512*48=24576|
|`p2_int32_equal`|`17413869696`|A3_sweep_r15_41:17179869184*1=17179869184+A4b_w7_check:95000000*2=190000000+A4b_w7p_verify:27000000*1=27000000+A4c1_w16_match:17000000*1=17000000+A4c2_full_confirm:512*1=512|
|`p2_int32_not_equal`|`5120`|A4c2_full_confirm:512*10=5120|
|`p2_int32_or`|`52544634545`|A2_s15_hoist_preload:4*32=128+A3_sweep_r15_41:17179869184*3=51539607552+A1_macro_win_ctrl:1*765=765+A4a_ctz_dispatch:95000254*6=570001524+A4b_w7p_verify:27000000*1=27000000+A4c1_w16_match:17000000*24=408000000+A4c2_full_confirm:512*48=24576|
|`p2_int32_select`|`95000000`|A4b_w7_check:95000000*1=95000000|
|`p2_int32_subtract`|`774023552`|A4b_w7_check:95000000*2=190000000+A4b_w7p_verify:27000000*4=108000000+A4c1_w16_match:17000000*28=476000000+A4c2_full_confirm:512*46=23552|
|`p2_int32_ucompare`|`17803870503`|A2_s15_hoist_preload:4*72=288+A3_sweep_r15_41:17179869184*1=17179869184+A1_macro_win_ctrl:1*519=519+A4a_w7_loop_scan:95000000*3=285000000+A4b_w7_check:95000000*3=285000000+A4b_w7p_verify:27000000*2=54000000+A4c2_full_confirm:512*1=512|
|`p2_int32_xor`|`1771346598592`|A2_s15_hoist_preload:4*240=960+A3_sweep_r15_41:17179869184*103=1769526525952+A4b_w7_check:95000000*4=380000000+A4b_w7p_verify:27000000*8=216000000+A4c1_w16_match:17000000*72=1224000000+A4c2_full_confirm:512*140=71680|
|`p2_int64_add`|`6`|A2a_p2_turboshake128:1*4=4+A1_macro_win_ctrl:1*2=2|
|`p2_int64_and`|`760002034`|A2a_p2_turboshake128:1*2=2+A4a_ctz_dispatch:95000254*8=760002032|
|`p2_int64_equal`|`17844870967`|A2a_p2_turboshake128:1*3=3+A3_sweep_r15_41:17179869184*1=17179869184+A1_macro_win_ctrl:1*2=2+A4a_ctz_dispatch:95000254*7=665001778|
|`p2_int64_or`|`51539608317`|A3_sweep_r15_41:17179869184*3=51539607552+A1_macro_win_ctrl:1*765=765|
|`p2_int64_subtract`|`190000508`|A4a_ctz_dispatch:95000254*2=190000508|
|`p2_int64_ucompare`|`2`|A1_macro_win_ctrl:1*2=2|
|`p2_mem_r32_ab2`|`512`|A4c2_full_confirm:512*1=512|
|`p2_mem_r256_ab5`|`383016448`|A2_s15_hoist_preload:4*144=576+A4b_w7_check:95000000*1=95000000+A4b_w7p_verify:27000000*5=135000000+A4c1_w16_match:17000000*9=153000000+A4c2_full_confirm:512*31=15872|
[RE-KEYED] p2_mem_r64_ab2 removed: g_p2_{live,b0,b1,dw7s} are u64[4] (32 B, one aligned 256-bit word, L731), so there is no addressed word memory; lane select / read-modify-write merge is counted in the lane-gate components of Table 2.3C.
|`p2_mem_r256_ab3`|`767`|A1_macro_win_ctrl:1*255=255+A4c2_full_confirm:512*1=512|
[RE-KEYED] p2_mem_w64_ab2 removed: g_p2_{live,b0,b1,dw7s} are u64[4] (32 B, one aligned 256-bit word, L731), so there is no addressed word memory; lane select / read-modify-write merge is counted in the lane-gate components of Table 2.3C.

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Live `2,097,153`-Outer Continuous-LFSR Census
- **Exact `size -A` Runtime Footprint:** `.text = 558026`, `.data = 0`, `.bss = 360256` (align `32`, `union g_arena.p12` packs `g_c_*[256]` + `g_r13_buf[4096]` inside `g_arena.p0`), `.rodata = 0`, `.rodata.cst16 = 144`, `.note.gnu.property = 32`, `.eh_frame = 0` (`elf_alloc = 918458 B`), `deepest_stack = 11072 B` (`p0=824`, `p1=11072`, `p2=6728`), `regs = 512 B` -> **`PEAK_RAM = 930042 B <= 1,048,576 B` (`118534 B` spare)**; `nm -u` EMPTY.

### Table 4.1: Level-1 Sub-Window (`SUB_P1_OUT = 9 * 2^46`) Live `2,097,153`-Outer Continuous-LFSR `E0_p48 + 4x d13/w18 + Winner-1` Census (`census_v3_e0p48.txt`)
|Counter|Macro|Stride|Scaled Mean (2.10M)|Reserve `MEAN_*`|`sd_blk_out`|`P1_SUB_CAP`|Block First-Hit Cheb|
|---|---|---:|---:|---:|---:|---:|---:|
|`q_hi`|`P1_SUB_CAP_Q_HI`|`15`|`134.880345`|`136.9036`|`194.303516`|`5791799016646271`|`7.156e-09`|
|`p15_hi`|`P1_SUB_CAP_P17_HI`|`15`|`204.425278`|`207.4917`|`469.250769`|`8778077518248048`|`1.817e-08`|
|`p16_hi`|`P1_SUB_CAP_P18_HI`|`15`|`346.044974`|`351.2356`|`691.325519`|`14859266115671522`|`1.376e-08`|
|`ex1_hi`|`P1_SUB_CAP_EX1_HI`|`15`|`326.563498`|`331.4620`|`715.681520`|`14022726191788484`|`1.656e-08`|
|`eq17`|`P1_SUB_CAP_EQ17`|`1`|`1.152214`|`1.2041`|`9.120503`|`773994350127564`|`3.624e-09`|
|`f13_p`|`P1_SUB_CAP_F13_P`|`1`|`10.581411`|`11.0576`|`84.561742`|`7108013207943710`|`3.694e-09`|
|`f13_ex`|`P1_SUB_CAP_F13_EX`|`1`|`13.794515`|`14.4153`|`116.984462`|`9266400749122932`|`4.160e-09`|
*(ALL 7 real compiled `2,097,153`-outer continuous-LFSR means sit strictly below reserve `MEAN_*`; sum Block First-Hit Chebyshev = `6.713e-08 << 8.000e-05`.)*

- **Exact Deterministic 9-Outer Cap-Tripping-Block Overshoot Closure (`phase1_run_subwindow`, `L1085-L1090`):** `P1_SUB_STOP()` runs before each 9-outer block; `bool_lfsr4` (period `15`) guarantees `<= 15*P1_SUB_CAP - 1` calls before the tripping block. `OVS_9` (incl. `6x dfs_f13_b0` calls per `eq17_leaf_v13`!): `q:+6051069` (`hi:+403405`), `p15:+30312235008` (`hi:+2020815668`), `p16:+46375043328` (`hi:+3091669556`), `ex1:+140444174592` (`hi:+9362944973`), `eq17:+77309411328`, `f13_p:+14379550507008`, `f13_ex:+234711372791808`.

### Table 4.2: Complete Cap-Loss Budget (`<< 8.000e-05`) & Analytic `Var(N_Si) <= M * mu_Si` Bound
- `P1_SUB_CAP_*` (7 counters, Table 4.1): `6.713e-08`
- `P1_CAP_F14`: `534875639244191104`, `P1_CAP_EQ12`: `77467277987206672`, `P1_CAP_R11/R10/S3`: `83809868240564304`, `P1_CAP_R8`: `670478945924514432`, `P1_CAP_F7`: `5363831567396115456` (`EQ_SCALE=4.25x`, single `k26a` lane).
- `D7a_rch_dp` + `D7b_rch_dfs` (`P1_CAP_RCH_HI=28`, `D7b_mult=172145469366119080416`): 80-state transfer-matrix Chebyshev `<= 8.24e-16` indep / `<= 6.4e-13` corr.
- **Stage-Pass Probabilities & Variance Proof (`H7`):** Exhaustively verified across `2^15=32,768` `w[0..14]` tuples and `2^8=256` conditional tuples across ALL 4 `(b1,b0)` `k26a` branches (`verify_r42_f9fe_h7_overflow.py`): `p_S1=1/2`, `p_S2=1/4`, `p_S3=3/64`, `p_S4a=1/64`, `p_S4b<=7/4096`, `p_S4c<=7/32768`. Writing `N_Si = sum_d X_d`, each `X_d in [0,M]` (`M=255`) satisfies `E[X_d^2] <= M*E[X_d]`, so under draw-level `H1` independence `Var(N_Si) <= M*mu_Si`, giving `Cheb <= M*mu_Si/(CAP_Si - mu_Si)^2`:
  - `S1`: `mu=2,190,433,320,960.0`, `CAP=2,233,582,693,179` -> `3.000e-07`; `S2`: `mu=1,095,216,660,480.0`, `CAP=1,122,690,493,162` -> `3.700e-07`; `S3`: `mu=205,353,123,840.0`, `CAP=215,586,896,027` -> `5.000e-07`.
  - `S4a`: `mu=68,451,041,280.0`, `CAP=75,954,807,115` -> `3.100e-07`; `S4b`: `mu=7,486,832,640.0`, `CAP=9,728,273,861` -> `3.800e-07`; `S4c`: `mu=935,854,080.0`, `CAP=1,680,826,049` -> `4.300e-07`.
  - `W7`: `mu=22,978,560.0`, `CAP=95,000,000` -> `1.130e-06`; `W7P`: `mu=1,531,968.3`, `CAP=27,000,000` -> `6.023e-07`; `F67`: `mu=1,231,667.7`, `CAP=17,000,000` -> `1.263e-06`; `W16`: `mu=0.00`, `CAP=512` -> `2.790e-07` (`0` dummy slots across `K=1..254`). **Phase-2 Sum = `5.564e-06 << 8.000e-05`.**

## 5. Fresh `E0_p48` 288-Core `DEN=2^37` Panel (`1Q+0Q` Matched, `F=148`), `4x d13/w18` Invariance & `W11` Super-Hub `H4`
- **Exact `r=17..41` Invariance (`E0_p48`, `F=148 >> 115.27`):** `r42_s7f_v3_m255.c` sets `E_top=0xa547d53a, wm=0x888c82c3, VE4_1Q=0x20040000, ME4_1Q=0x201c2000, C0V=0x10880080, C2V=0x00800080, C4V=0x40000200, ME4_2Q=0x200c2000, dW[18]=dW[27]=0x80000000, dW[17]=0x11002000, dW[16]=0xf9fe0000, dW[12]=0x0bfbb998` and derives all 4 `d13={0xffe05000,0xffe03000,0xffdfd000,0xffdfb000}` + `w18` (`0.15%` `2q-SG` invariance, `0` illegal flips!). Total `S_18 -> r=18` free bits = `148` (`+32.73 b` headroom over `log2(N_out)=115.27`). Fresh `E0_p48` 288-core `DEN=2^37` panel (CSV SHA `e788d2f6c78db865c7b828836104af62557ed67f7c2ac7345cd6abc3b7922d74`, raw16 SHA `592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69`, `anova_F=0.618764`, `tost90_b=0.033858`). Zero inherited `PANEL_B64` constants.
- **99.0% LCBs (`M_max=255`, `lam=250.0`, `P(N>=255)=3.8428e-01`, `F_6=18,112`, `F_7=286,343,168`, `-8e-5` cap deduction):** `p_os99_288=0.40875`, `p_os99_strat=0.395001`, `p_eb99_bg1=0.423961`, `coh_min_p_os99=0.395883`, cohorts `[0.41876, 0.424568, 0.395883]`.
- **Exact `4x d13/w18` x `B0..B3 x k26a` `W11` Super-Hub `H4` (`H4_B = 112.361925` b/outer):** `236,904,448 / 80,048,128 = 2.959525x` exact `w14` yield across 4 `d13`s (`128/128` distinct `w14`s, `32/32` per `d13`, 0 overlap!), `Y_REL = 3.36x` (conservative below `3.3818x`). End-to-end unmodified `dfs_L -> eq17 -> f13 -> close` passed `4/4` `B0..B3` and `16/16` `(B0..B3 x d13[0..3])` with `0` errors.

## 6. Organizer Public-Seed Trial-0 Verbatim Outputs (All 12 Deterministic Pure-Python Stdlib Scripts)
- `verify_r42_f9fe_binding_path.py` trial 0: `{"messages":16,"back_solve_s6_ok":16,"complete":1}`
- `verify_r42_f9fe_fips_s27_witness.py` trial 0: `{"s28_r27_cancel_eq":1,"r31_cal_wit_ok":1,"dw29_img_eq_d13":1,"complete":1}`
- `verify_r42_f9fe_h11_real.py` trial 0: `{"h11_wins":32,"h11_arr_sum":17,"h11_disp":0.7268,"h11_key_col":0,"h11_bank_uniq8":16,"h11_p2_draws":64,"h11_p2_hits":6,"h11_p2_ovl":0,"h11_ovl_rate":0.0,"h11_p_union_th":0.983925,"complete":1}`
- `verify_r42_f9fe_h1_h2_live.py` trial 0: `{"n_draws":64,"h1_par_err":0,"marg0_lo2":18,"marg1_lo2":14,"joint_lo2":4,"complete":1}`
- `verify_r42_f9fe_h4_bound.py` trial 0: `{"cube_2p39_tested":256,"cube_2p39_valid":256,"dw11_dyn_classes":64,"dw11_dyn_ok":1,"w7_2p_valid":1,"b21_dfs_outers":128,"b21_eq17_hits":66,"b21_eq17_mean":0.5156,"b21_eq17_se":0.2384,"b21_nodes":26,"h4_b_bound":112.3619,"h4_chain_check_ok":1,"complete":1}`
- `verify_r42_f9fe_h6_panel.py` trial 0: `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.40875,"p_os99_strat":0.395001,"p_eb99_bg1":0.423961,"coh_min_p_os99":0.395883,"anova_F":0.618764,"tost90_b":0.033858,"f27_given_42r":0.123432,"R_mean":15.255974,"a_g8":0,"r_g8":0,"fail_cnt":0,"complete":1}`
- `verify_r42_f9fe_h6_regen.py` trial 0: `{"regen_cores":256,"holdout_nonce_present":0,"archival_replay":0,"bonferroni_m":1,"total_r19_fails":0,"live_f27_draws":32768,"live_f27_hits":4128,"live_f27_rate":0.125977,"live_f27_lcb99":0.121712,"live_anova_F":1.204806,"live_tost90_rate":0.013888,"h6_live_regen_ok":1,"complete":1}`
- `verify_r42_f9fe_h7_overflow.py` trial 0: `{"p_s1":0.5,"p_s2":0.25,"p_s3":0.046875,"p_s4a":0.015625,"p_s4b":0.00170898,"p_s4c":0.00021362,"s04_mis":0,"ovf":0,"rtb":0,"cs_ovf":0,"pop_bad":0,"pooled_draws":35640,"model_le_ucb999":1,"dummy_slot_hits":0,"cheb_sum":5.564e-06,"h7_overflow_ok":1}`
- `verify_r42_f9fe_h8_h10_regen.py` trial 0: `{"outers":9,"quad_tot":734,"pair17_tot":1277,"pair18_tot":1936,"ex1_tot":1227,"eq17_tot":0,"f13_p_tot":0,"f13_ex_tot":0,"f14_tot":0,"bdet_viol":0,"trips_h10":0,"cond_eq13_lo4":1,"cond_eq12_lo4":1,"cond_r11_lo2":1,"rch_exact_ok":1,"rch_miss":0}`
- `verify_r42_f9fe_kat.py` trial 0: `{"kat_bad":0,"g_ts128":74624,"g_s0":89,"g_s1":85,"g_s2":101,"g_s3":73,"g_s4a":142,"g_s4b":95,"g_s4c":156,"g_dadda255":1235,"g_r15_41_mb":6127,"g_k42_23":1367,"modeb_ok":1,"gm12_ok":1,"ctz64_ok":1,"f7_s7f_ok":1}`
- `verify_r42_f9fe_liveslot_macro.py` trial 0: `{"k_retained":248,"unused_slots":7,"n_draws":128,"dummy_slot_hits":0,"planted_unused_blocked":1,"planted_live_hit":1,"old_bug_would_fire":460,"live_guard_ok":1}`
- `verify_r42_f9fe_p8.py` trial 0: `{"hoist42_ok":1,"complete":1,"f15_b21_ok":1,"f15_dw11_classes":64,"f14_8192_z_ok":1,"b0b3_cube_ok":1,"f13_32_ok":1,"f13_2rhs_16_16":1,"f13_ds0_16_16":1,"d13_4x_ok":1,"d13_4x_w14":128,"dim_joint":41,"b19_b26_ok":1,"w6_w7_2p_ok":1,"w18_w17_s1_ok":1,"all_kat_ok":1}`

## 7. Honest Heuristic Scope & Limitations (`H1..H12`)
- All 12 pure-Python stdlib scripts are deterministic (`PYTHONHASHSEED=0 == 1`), perform zero external file reads and zero compiler calls, stay `<= 16` scalar keys/trial, and total `64752 B <= 65,536 B`. Zero organizer scripts claim a full 42-round collision.
- `H6`: `verify_r42_f9fe_h6_panel.py` verifies the fresh `E0_p48` `1Q+0Q` 288-core `DEN=2^37` panel SHA-256 (`592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69`) and runs paired Arm A vs Arm R forward 42R FIPS-180-4 compression across all 256 trials; population transfer from the non-holdout panel remains a declared premise.
- `H7`: `verify_r42_f9fe_h7_overflow.py` exhaustively enumerates `2^15` `w[0..14]` tuples + `2^8` conditional `S4a_v2` tuples across all 4 `(b1,b0)` `k26a` branches (`p_S1..S4c = 1/2, 1/4, 3/64, 1/64, <=7/4096, <=7/32768`, `c6p/ncb` roundtrip, 3-bit carry `<=7`, `Dadda255`), runs live draws across all 256 trials (`model_le_ucb999 = 1`, `0` dummy slots across `K = 1..254`). Full-scale `255 * 2^34` Chebyshev via `Var(N_Si) <= M * mu_Si` (sum `5.564e-06 << 8e-5`) is a declared heuristic consequence of `H1`.
- `H8` & `H10`: `verify_r42_f9fe_h8_h10_regen.py` executes 72 complete outers across 256 trials (`bdet_viol=0, trips_h10=0`, computed dynamically, `rch_miss=0`). Every 9-outer `TurboSHAKE128` block runs uncapped; exact deterministic `9`-outer overshoot bounds (`OVS_9`, Table 4.1, incl. `6x dfs_f13_b0`) are charged in `C95-p1a/p1b/p1c` and all `p1_bool_*`/`p1_int*` categories; full-window moment transfer from the `2,097,153`-outer compiled C census remains a declared premise.
- `H11`: `verify_r42_f9fe_h11_real.py` executes live backward core-bank generation and unmodified 42R shared-draw matching across all 256 trials. Campbell Compound-Poisson composition (`N~Poisson(250.0)`, `M_max=255, P(N>=255)=3.8428e-01`) is a declared heuristic consequence of `H1/H2/H4/H6`.

## Exact exhibited C99 source
File: `r42_s7f_v3_m255.c` (`166145` B, SHA-256 `25f58d13d2fe86c233422a8d0c29d62b67a7982527380125246a52670f10ef9e`).
```c
/*r42_s7f_v3_m255.c:Freestanding SHA-256 R=42 s7f_v3 (E0_p48 F=148 9-outer/TS128+4x d13/w18+Winner1 dfs_L [2b c',dbok,adv_r,hoist b20/21,13g gm12,inlined ex1]+B0..B3 x d14_0 x k26a+optA+b19e/b26e+ModeB 2^32 b0+7-Stage nomB+alt F6 [88/85/101/73/142/95/156 g]+2x opt Dadda255 [1235 g]+8b n3_loc+r15 micro+lazy W7/W7P/W16+1b DW7_SGN+M_max=255 ab=8 lam=250+union g_arena+8-State DP+Zero-Ordinal Preproc+RFC 9861 TS128)*/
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
static u32 g_pp_dw7_p0,g_pp_dw7_p1,g_pp_dw7_p2,g_pp_dw7_p3;static u32 g_pp_w7_p0,g_pp_w7_p1,g_pp_w7_p2,g_pp_w7_p3;static u32 g_pp_d13[4] __attribute__((aligned(32)));static u32 g_pp_w18[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj0[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj1[4] __attribute__((aligned(32)));static u32 g_pp_w14_t[8] __attribute__((aligned(32)));static u32 g_p1_d13_id=0u;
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
#define P1_SUB_CAP_Q_HI 5791799016646271ULL
#define P1_SUB_CAP_P17_HI 8778077518248048ULL
#define P1_SUB_CAP_P18_HI 14859266115671522ULL
#define P1_SUB_CAP_EX1_HI 14022726191788484ULL
#define P1_SUB_CAP_EQ17 773994350127564ULL
#define P1_SUB_CAP_F13_P 7108013207943710ULL
#define P1_SUB_CAP_F13_EX 9266400749122932ULL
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
#define R42_WIN_DRAWS 4294967296ULL
#define R42_K_MACRO 4u
#define R42_MAX_CORES 255u
#define R42_CORE_BANK 256u
#define R42_CAP_W7_MACRO 95000000u
#define R42_CAP_W7P_MACRO 27000000u
#define R42_CAP_W16_MACRO 512u
#define R42_CAP_S1_MACRO 2233582693179ULL
#define R42_CAP_S2_MACRO 1122690493162ULL
#define R42_CAP_S3_MACRO 215586896027ULL
#define R42_CAP_S4A_MACRO 75954807115ULL
#define R42_CAP_S4B_MACRO 9728273861ULL
#define R42_CAP_S4C_MACRO 1680826049ULL
#define R42_CAP_F67_MACRO 17000000u
#define R42_CAP_G1_MACRO 3u
#define R42_F7_MIN_CARD 286343168u
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 4588882391ULL
#define R42_G_MACRO_HI 1706818ULL
#define R42_G_MACRO_LO 7576994096716185601ULL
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
typedef struct{u32 AL10,AR10,AL9,AR9,AL8,AR8;u32 EL13,ER13,EL12,ER12;u32 T1_14_L,T1_14_R,T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R;u32 T1_10_Lb,T1_10_Rb,CE10_Lb,CE10_Rb;u32 EL11_b,ER11_b;u32 w15,w16,w14;u32 t4,b01,d13_id;}f14_surv_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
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
      u64 KEY[256] __attribute__((aligned(32)));
      u32 C7B[256] __attribute__((aligned(32)));
      u32 C6B[256] __attribute__((aligned(32)));
      u32 CGIV[256] __attribute__((aligned(32)));
      u32 M54X[256] __attribute__((aligned(32)));
      u32 CH54B[256] __attribute__((aligned(32)));
      u32 CH54X[256] __attribute__((aligned(32)));
      u32 S6_0[256] __attribute__((aligned(32)));
      u32 S6_1[256] __attribute__((aligned(32)));
      u32 S6_2[256] __attribute__((aligned(32)));
      u32 S6_3[256] __attribute__((aligned(32)));
      u32 S6_4[256] __attribute__((aligned(32)));
      u32 S6_5[256] __attribute__((aligned(32)));
      u32 S6_6[256] __attribute__((aligned(32)));
      u32 S6_7[256] __attribute__((aligned(32)));
      u32 WL_6[256] __attribute__((aligned(32)));
      u32 WL_7[256] __attribute__((aligned(32)));
      u32 WL_8[256] __attribute__((aligned(32)));
      u32 WL_9[256] __attribute__((aligned(32)));
      u32 WL_10[256] __attribute__((aligned(32)));
      u32 WL_11[256] __attribute__((aligned(32)));
      u32 WL_12[256] __attribute__((aligned(32)));
      u32 WL_13[256] __attribute__((aligned(32)));
      u32 WL_14[256] __attribute__((aligned(32)));
      u32 WL_15[256] __attribute__((aligned(32)));
      u32 W16[256] __attribute__((aligned(32)));
      u32 WR_8[256] __attribute__((aligned(32)));
      u32 WR_9[256] __attribute__((aligned(32)));
      u32 WR_10[256] __attribute__((aligned(32)));
      u32 L17_0[256] __attribute__((aligned(32)));
      u32 L17_1[256] __attribute__((aligned(32)));
      u32 L17_2[256] __attribute__((aligned(32)));
      u32 L17_3[256] __attribute__((aligned(32)));
      u32 L17_4[256] __attribute__((aligned(32)));
      u32 L17_5[256] __attribute__((aligned(32)));
      u32 L17_6[256] __attribute__((aligned(32)));
      u32 L17_7[256] __attribute__((aligned(32)));
      u8 B01[256] __attribute__((aligned(32)));
      u8 D13_ID[256] __attribute__((aligned(32)));
    } c;
    w256_u32_t r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32)));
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
static u32 g_ncores=0u;static u64 g_p2_live[4] __attribute__((aligned(32)));static u64 g_p2_b0[4] __attribute__((aligned(32)));static u64 g_p2_b1[4] __attribute__((aligned(32)));static u64 g_p2_dw7s[4] __attribute__((aligned(32)));static w256_u32_t g_r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32)));static w256_u32_t g_s3_union[16] __attribute__((aligned(32)));
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[8])
static w256_u64_t g_ext_reach[64] __attribute__((aligned(32)));static w256_u64_t g_ext_valid[64] __attribute__((aligned(32)));static w256_u8_t g_ext_stk_su[64] __attribute__((aligned(32)));static w256_u8_t g_s3_dw_hi[16] __attribute__((aligned(32)));static w256_u8_t g_s3_k_lo[16] __attribute__((aligned(32)));static w256_u8_t g_s3_chd[16] __attribute__((aligned(32)));static w256_u8_t g_s3_s0L_b[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_s0R_b[16] __attribute__((aligned(32)));static w256_u1_t g_s3_dp[128] __attribute__((aligned(32)));static w256_u1_t g_s3_valid[128] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_st[64] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_u[64] __attribute__((aligned(32)));static w256_u32_t g_s3_stk_acc[64] __attribute__((aligned(32)));static u32 g_macro_n_w7=0u,g_macro_n_w7p=0u,g_macro_n_f67=0u,g_macro_n_w16=0u,g_macro_n_g1=0u;static u32 g_macro_w7_open=0u;
static u64 g_macro_n_s1=0ULL,g_macro_n_s2=0ULL,g_macro_n_s3=0ULL,g_macro_n_s4a=0ULL,g_macro_n_s4b=0ULL,g_macro_n_s4c=0ULL;

static u32 g_p2_b0_c0=0u,g_p2_b0_c1=0u,g_p2_b0_c2=0u;
u8 g_r42_out_m0[128];u8 g_r42_out_m1[128];u32 g_r42_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
ALWAYS_INLINE u32 rr32_1(u32 x){return(x>>1u)|(x<<31u);}ALWAYS_INLINE u32 rl32_1(u32 x){return(x<<1u)|(x>>31u);}ALWAYS_INLINE u32 S0(u32 x){return((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}ALWAYS_INLINE u32 S1(u32 x){return((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}ALWAYS_INLINE u32 s0(u32 x){return((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}ALWAYS_INLINE u32 s1(u32 x){return((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){return g^(e&(f^g));}ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){return(a&(b|c))|(b&c);}ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){return s0(w+d)-s0(w);}ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){return s1(w+d)-s1(w);}ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;
x32=(idx&1u)?(x32>>1u):x32;return x32&1u;}ALWAYS_INLINE void sha256_round(u32*a,u32*b,u32*c,u32*d,u32*e,u32*f,u32*g,u32*h,u32 w,u32 k){u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;}typedef struct{u32 w[8];}state8_t;typedef struct{u32 w[16];}blk16_t;static u64 g_rng_ctr_0,g_rng_ctr_1,g_rng_ctr_2,g_rng_ctr_3;static u64 g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3;
static u64 g_ts_0,g_ts_1,g_ts_2,g_ts_3,g_ts_4,g_ts_5,g_ts_6;static u64 g_ts_7,g_ts_8,g_ts_9,g_ts_10,g_ts_11,g_ts_12,g_ts_13;static u64 g_ts_14,g_ts_15,g_ts_16,g_ts_17,g_ts_18,g_ts_19,g_ts_20;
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
ALWAYS_INLINE void bool_turboshake128_1344(u64 _r0,u64 _r1,u64 _r2,u64 _r3,u64 _c0,u64 _c1,u64 _c2,u64 _c3){u64 _k0=_r0,_k1=_r1,_k2=_r2,_k3=_r3,_k4=_c0,_k5=_c1,_k6=_c2,_k7=_c3;u64 _k8,_k9,_k10,_k11,_k12,_k13,_k14,_k15,_k16,_k17,_k18,_k19,_k20,_k21,_k22,_k23,_k24;u64 _tc0,_tc1,_tc2,_tc3,_tc4,_td0,_td1,_td2,_td3,_td4;u64 _b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_b9,_b10,_b11,_b12;u64 _b13,_b14,_b15,_b16,_b17,_b18,_b19,_b20,_b21,_b22,_b23,_b24;
_tc0=(_k0^_k5)^0x8000000000000000ULL;_tc1=_k1^_k6;_tc2=_k2^_k7;_tc3=_k3^0x1FULL;_tc4=_k4;_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;_k8=_td3^0x1FULL;_k9=_td4;_k10=_td0;_k11=_td1;_k12=_td2;_k13=_td3;_k14=_td4;_k15=_td0;_k16=_td1;_k17=_td2;_k18=_td3;_k19=_td4;
_k20=_td0^0x8000000000000000ULL;_k21=_td1;_k22=_td2;_k23=_td3;_k24=_td4;TS_RHO_PI_CHI(0x000000008000808BULL);TS_RND(0x800000000000008BULL);TS_RND(0x8000000000008089ULL);TS_RND(0x8000000000008003ULL);TS_RND(0x8000000000008002ULL);TS_RND(0x8000000000000080ULL);TS_RND(0x000000000000800AULL);TS_RND(0x800000008000000AULL);TS_RND(0x8000000080008081ULL);TS_RND(0x8000000000008080ULL);TS_RND(0x0000000080000001ULL);TS_RND(0x8000000080008008ULL);
g_ts_0=_k0;g_ts_1=_k1;g_ts_2=_k2;g_ts_3=_k3;g_ts_4=_k4;g_ts_5=_k5;g_ts_6=_k6;g_ts_7=_k7;g_ts_8=_k8;g_ts_9=_k9;g_ts_10=_k10;g_ts_11=_k11;g_ts_12=_k12;g_ts_13=_k13;g_ts_14=_k14;g_ts_15=_k15;g_ts_16=_k16;g_ts_17=_k17;g_ts_18=_k18;g_ts_19=_k19;g_ts_20=_k20;}LOCAL_NOINLINE void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;g_rng_root_0=(u64)c0|((u64)c1<<32u);
g_rng_root_1=(u64)c2|((u64)c3<<32u);g_rng_root_2=(u64)c4|((u64)c5<<32u);g_rng_root_3=(u64)c6|((u64)c7<<32u);}LOCAL_NOINLINE void turboshake128_block_1344(void){u64 c0=g_rng_ctr_0,c1=g_rng_ctr_1,c2=g_rng_ctr_2,c3=g_rng_ctr_3;u64 n0=c0+1ULL;u64 z0=(u64)(n0==0ULL);u64 n1=c1+z0;u64 z1=z0&(u64)(n1==0ULL);u64 n2=c2+z1;u64 z2=z1&(u64)(n2==0ULL);u64 n3=c3+z2;g_rng_ctr_0=n0;g_rng_ctr_1=n1;g_rng_ctr_2=n2;g_rng_ctr_3=n3;
bool_turboshake128_1344(g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3,c0,c1,c2,c3);}
#undef TS_RND
#undef TS_RHO_PI_CHI
#undef TS_RL1
#undef SHA256_CTR_COMP64_BODY
LOCAL_NOINLINE state8_t compress42_reg(state8_t cv,blk16_t blk){u32 w0=blk.w[0],w1=blk.w[1],w2=blk.w[2],w3=blk.w[3];u32 w4=blk.w[4],w5=blk.w[5],w6=blk.w[6],w7=blk.w[7];u32 w8=blk.w[8],w9=blk.w[9],w10=blk.w[10],w11=blk.w[11];u32 w12=blk.w[12],w13=blk.w[13],w14=blk.w[14],w15=blk.w[15];u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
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
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;return out;}ALWAYS_INLINE void store_u32_be(u8*dst,u32 v){dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);}typedef struct{u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R;u32 bA7L,bA7R,a109xL,a109xR;u32 AL9,AR9,EL13,ER13,rhs15;}r42v5g_outer_t;typedef struct{u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;}lsbeq_t;typedef struct{u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;}bw_stream_t;typedef struct{u32 ok,w,cap_hit;}root1_t;typedef struct{u32 ok,card,wit,m_fix,v_fix;}f7_res_t;typedef struct{u32 ok;u32 L17[8];}v5_core_chk_t;typedef struct{u64 hm_lo,hm_hi;u32 any;}chk128_res_t;
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO) do { u32 _a=(A), _b=(B), _c=(C), _t=_a^_b; (S)=_t^_c; (CO)=(_a&_b)|(_t&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}ALWAYS_INLINE u32 bool_inc14(u32 x){return(x+1u)&0x3FFFu;}ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
static u32 g_f14_ca1,g_f14_ca2,g_f14_ce1,g_f14_ce2;static u32 g_f14_mar_b,g_f14_mar_x,g_f14_mal_b,g_f14_mal_x;static u32 g_f14_cer_b,g_f14_cer_e,g_f14_cel_b,g_f14_cel_e,g_f14_rhs14;static u32 g_f14_AL8,g_f14_AR8,g_f14_EL12,g_f14_ER12;static u32 g_f14_T1_11_L,g_f14_T1_11_R,g_f14_EL11_b,g_f14_ER11_b,g_f14_cw15,g_f14_cw16,g_f14_win_w14;
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el15_from_er15(u32 er15){return er15^0x80000200u;}ALWAYS_INLINE u32 bool_s1_el15_from_er15(u32 s1_er15){return s1_er15^0x42110048u;}ALWAYS_INLINE u32 bool_pack_mid(u32 cs,u32 p,u32 q){return(cs&0x7FFFu)|((p&0x3Fu)<<15u)|((q&0xFFu)<<21u);}ALWAYS_INLINE u32 bool_pack_cx(u32 p,u32 q){return((p>>24u)&0x3Fu)|(((q>>24u)&0x3Fu)<<6u);}ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd){return((pd>>12u)&0xFFFu)|(pd&0x3F000000u);}
ALWAYS_INLINE u32 bool_adv_q(u32 q){return((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u);}ALWAYS_INLINE u32 bool_inc19(u32 x){return(x+1u)&0x7FFFFu;}ALWAYS_INLINE u32 bool_inc28(u32 x){return(x+1u)&0xFFFFFFFu;}ALWAYS_INLINE u32 bool_inc29(u32 x){return(x+1u)&0x1FFFFFFFu;}ALWAYS_INLINE u64 bool_inc36(u64 x){return(x+1ULL)&0xFFFFFFFFFULL;}
ALWAYS_INLINE u32 bool_f13_step_k(u32 st,u32 u,u32 b){u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>b)&1u)^b0,x1=((g_f14_ca2>>b)&1u)^b1,x2=((g_f14_ce1>>b)&1u)^b2,x3=((g_f14_ce2>>b)&1u)^b3;u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);u32 mR=((g_f14_mar_b>>b)&1u)^(((g_f14_mar_x>>b)&1u)&d0),mL=((g_f14_mal_b>>b)&1u)^(((g_f14_mal_x>>b)&1u)&d1);u32 cR=((g_f14_cer_b>>b)&1u)^(((g_f14_cer_e>>b)&1u)&d2),cL=((g_f14_cel_b>>b)&1u)^(((g_f14_cel_e>>b)&1u)&d3);
u32 rh=((g_f14_rhs14>>b)&1u)^1u,nmL=mL^1u,ncR=cR^1u;u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);u32 nc0=s2_^c1,u2=s2_&c1;u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}ALWAYS_INLINE u32 bool_f13_step_0(u32 st,u32 u){return bool_f13_step_k(st,u,0u);}
ALWAYS_INLINE u32 bool_f13_step_w_0(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>0u)&1u,0u);}ALWAYS_INLINE u32 bool_f13_step_1(u32 st,u32 u){return bool_f13_step_k(st,u,1u);}ALWAYS_INLINE u32 bool_f13_step_w_1(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>1u)&1u,1u);}ALWAYS_INLINE u32 bool_f13_step_2(u32 st,u32 u){return bool_f13_step_k(st,u,2u);}ALWAYS_INLINE u32 bool_f13_step_w_2(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>2u)&1u,2u);}
ALWAYS_INLINE u32 bool_f13_step_3(u32 st,u32 u){return bool_f13_step_k(st,u,3u);}ALWAYS_INLINE u32 bool_f13_step_w_3(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>3u)&1u,3u);}ALWAYS_INLINE u32 bool_f13_step_4(u32 st,u32 u){return bool_f13_step_k(st,u,4u);}ALWAYS_INLINE u32 bool_f13_step_w_4(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>4u)&1u,4u);}ALWAYS_INLINE u32 bool_f13_step_5(u32 st,u32 u){return bool_f13_step_k(st,u,5u);}
ALWAYS_INLINE u32 bool_f13_step_w_5(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>5u)&1u,5u);}ALWAYS_INLINE u32 bool_f13_step_6(u32 st,u32 u){return bool_f13_step_k(st,u,6u);}ALWAYS_INLINE u32 bool_f13_step_w_6(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>6u)&1u,6u);}ALWAYS_INLINE u32 bool_f13_step_7(u32 st,u32 u){return bool_f13_step_k(st,u,7u);}ALWAYS_INLINE u32 bool_f13_step_w_7(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>7u)&1u,7u);}
ALWAYS_INLINE u32 bool_f13_step_8(u32 st,u32 u){return bool_f13_step_k(st,u,8u);}ALWAYS_INLINE u32 bool_f13_step_w_8(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>8u)&1u,8u);}ALWAYS_INLINE u32 bool_f13_step_9(u32 st,u32 u){return bool_f13_step_k(st,u,9u);}ALWAYS_INLINE u32 bool_f13_step_w_9(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>9u)&1u,9u);}ALWAYS_INLINE u32 bool_f13_step_10(u32 st,u32 u){return bool_f13_step_k(st,u,10u);}
ALWAYS_INLINE u32 bool_f13_step_w_10(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>10u)&1u,10u);}ALWAYS_INLINE u32 bool_f13_step_11(u32 st,u32 u){return bool_f13_step_k(st,u,11u);}ALWAYS_INLINE u32 bool_f13_step_w_11(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>11u)&1u,11u);}ALWAYS_INLINE u32 bool_f13_step_12(u32 st,u32 u){return bool_f13_step_k(st,u,12u);}ALWAYS_INLINE u32 bool_f13_step_w_12(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>12u)&1u,12u);}
ALWAYS_INLINE u32 bool_f13_step_13(u32 st,u32 u){return bool_f13_step_k(st,u,13u);}ALWAYS_INLINE u32 bool_f13_step_w_13(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>13u)&1u,13u);}ALWAYS_INLINE u32 bool_f13_step_14(u32 st,u32 u){return bool_f13_step_k(st,u,14u);}ALWAYS_INLINE u32 bool_f13_step_w_14(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>14u)&1u,14u);}ALWAYS_INLINE u32 bool_f13_step_15(u32 st,u32 u){return bool_f13_step_k(st,u,15u);}
ALWAYS_INLINE u32 bool_f13_step_w_15(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>15u)&1u,15u);}ALWAYS_INLINE u32 bool_f13_step_16(u32 st,u32 u){return bool_f13_step_k(st,u,16u);}ALWAYS_INLINE u32 bool_f13_step_w_16(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>16u)&1u,16u);}ALWAYS_INLINE u32 bool_f13_step_17(u32 st,u32 u){return bool_f13_step_k(st,u,17u);}ALWAYS_INLINE u32 bool_f13_step_w_17(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>17u)&1u,17u);}
ALWAYS_INLINE u32 bool_f13_step_18(u32 st,u32 u){return bool_f13_step_k(st,u,18u);}ALWAYS_INLINE u32 bool_f13_step_w_18(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>18u)&1u,18u);}ALWAYS_INLINE u32 bool_f13_step_19(u32 st,u32 u){return bool_f13_step_k(st,u,19u);}ALWAYS_INLINE u32 bool_f13_step_w_19(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>19u)&1u,19u);}ALWAYS_INLINE u32 bool_f13_step_20(u32 st,u32 u){return bool_f13_step_k(st,u,20u);}
ALWAYS_INLINE u32 bool_f13_step_w_20(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>20u)&1u,20u);}ALWAYS_INLINE u32 bool_f13_step_21(u32 st,u32 u){return bool_f13_step_k(st,u,21u);}ALWAYS_INLINE u32 bool_f13_step_w_21(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>21u)&1u,21u);}ALWAYS_INLINE u32 bool_f13_step_22(u32 st,u32 u){return bool_f13_step_k(st,u,22u);}ALWAYS_INLINE u32 bool_f13_step_w_22(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>22u)&1u,22u);}
ALWAYS_INLINE u32 bool_f13_step_23(u32 st,u32 u){return bool_f13_step_k(st,u,23u);}ALWAYS_INLINE u32 bool_f13_step_w_23(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>23u)&1u,23u);}ALWAYS_INLINE u32 bool_f13_step_24(u32 st,u32 u){return bool_f13_step_k(st,u,24u);}ALWAYS_INLINE u32 bool_f13_step_w_24(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>24u)&1u,24u);}ALWAYS_INLINE u32 bool_f13_step_25(u32 st,u32 u){return bool_f13_step_k(st,u,25u);}
ALWAYS_INLINE u32 bool_f13_step_w_25(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>25u)&1u,25u);}ALWAYS_INLINE u32 bool_f13_step_26(u32 st,u32 u){return bool_f13_step_k(st,u,26u);}ALWAYS_INLINE u32 bool_f13_step_w_26(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>26u)&1u,26u);}ALWAYS_INLINE u32 bool_f13_step_27(u32 st,u32 u){return bool_f13_step_k(st,u,27u);}ALWAYS_INLINE u32 bool_f13_step_w_27(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>27u)&1u,27u);}
ALWAYS_INLINE u32 bool_f13_step_28(u32 st,u32 u){return bool_f13_step_k(st,u,28u);}ALWAYS_INLINE u32 bool_f13_step_w_28(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>28u)&1u,28u);}ALWAYS_INLINE u32 bool_f13_step_29(u32 st,u32 u){return bool_f13_step_k(st,u,29u);}ALWAYS_INLINE u32 bool_f13_step_w_29(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>29u)&1u,29u);}ALWAYS_INLINE u32 bool_f13_step_30(u32 st,u32 u){return bool_f13_step_k(st,u,30u);}
ALWAYS_INLINE u32 bool_f13_step_w_30(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>30u)&1u,30u);}ALWAYS_INLINE u32 bool_f13_step_31(u32 st,u32 u){return bool_f13_step_k(st,u,31u);}ALWAYS_INLINE u32 bool_f13_step_w_31(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>31u)&1u,31u);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;u32 s0_=p1^p2,c_ab=p1&p2;u32 gx=g1^g2;u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);u32 p_odd=(s0_^br_m)&0xFFFFu;u32 g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu;u32 t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 p_odd32=p_odd|(p_odd<<16u);u32 t1_32=t1|(t1<<16u),t2_32=t2|(t2<<16u);u32 is_O=O_lanes&p_odd32;
u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u32 nxt_lo=(m00&0xFFFFu)|(m11>>16u)|((m01<<16u)|(m00&0xFFFF0000u));u32 nxt_hi=(m10&0xFFFFu)|(m01>>16u)|((m11<<16u)|(m10&0xFFFF0000u));u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if(u==0u){
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}else{nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}return nxt;}
ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){u64 v=v_nxt;
if(u==0u){
{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}}else{{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}}u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 v0=(u32)(v&0xFFFFULL),v1=(u32)((v>>16u)&0xFFFFULL);u32 v2=(u32)((v>>32u)&0xFFFFULL),v3=(u32)((v>>48u)&0xFFFFULL);u32 m00=((~t2)&(~t1))&0xFFFFu,m01=((~t2)&t1)&0xFFFFu;u32 m10=(t2&(~t1))&0xFFFFu,m11=(t2&t1)&0xFFFFu;u32 c0=((~p_odd)&0xFFFFu)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));
u32 mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);u32 c2=((~p_odd)&0xFFFFu)&mid;u32 c1=p_odd&mid;u32 c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));return(u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);}ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st){u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);
u32 ba1=st.ca1&1u,ba2=st.ca2&1u,be1=st.ce1&1u,be2=st.ce2&1u,br=st.rhs&1u;u32 br_m=br?0xFFFFu:0u;u32 a1_mx=(st.a1_mx&1u)?0xFFFFu:0u;u32 A0=(st.a1_mb&1u)?0xFFFFu:(a1_mx&(ba1?0x00FFu:0xFF00u));u32 e2_ce=(st.e2_ce&1u)?0xFFFFu:0u;u32 B0=(st.e2_cb&1u)?0xFFFFu:(e2_ce&(be2?0x5555u:0xAAAAu));u32 a2_mx=(st.a2_mx&1u)?0xFFFFu:0u;u32 C0=(~((st.a2_mb&1u)?0xFFFFu:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(st.e1_ce&1u)?0xFFFFu:0u;
u32 D0=(~((st.e1_cb&1u)?0xFFFFu:(e1_ce&(be1?0x3333u:0xCCCCu))))&0xFFFFu;st.cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;return st;}ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;return st;}LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){bw_stream_t st=bw_stream_init(eq);
for(u32 b=0u;b<32u;b++)st=bw_step1_free_u32(st);
return(st.cur!=0ULL)?1u:0u;}LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,w256_u32_t*out_w,u32 out_cap,u32 d_max,u32 max_iters){u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;g_ext_reach[0].v=cur;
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
u32 cur=(u32)dp[i],nxt=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){
u32 nbr=(tS>>31u)&1u;nxt|=1u<<((nbR<<2u)|(nbL<<1u)|nbr);}}}dp[i+1u]=(u8)nxt;
if(nxt==0u)return res;
}val[32]=dp[32];
for(u32 bk=0u;bk<32u;bk++){
u32 i=31u-bk,cur=(u32)dp[i],vn=(u32)val[i+1u],v=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if(((vn>>ns)&1u)!=0u){v|=1u<<s;break;}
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
stk_w[sp]=(u8)(wb+1u);u32 s=(u32)stk_s[sp];u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;u32 tR=((cer_md>>sp)&1u)-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=((cel>>sp)&1u)-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=((ec2>>sp)&1u)^(((ee2>>sp)&1u)&uR);u32 chL=((ec1>>sp)&1u)^(((ee1>>sp)&1u)&uL);u32 tS=chR-chL-br;
if((tS&1u)==((rhs>>sp)&1u)){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if((((u32)val[sp+1u]>>ns)&1u)!=0u){
stk_s[sp+1u]=(u8)ns;stk_w[sp+1u]=0u;stk_a[sp+1u]=stk_a[sp]|(wb<<sp);sp++;}}}}LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,w256_u32_t*out_w,u32 out_cap){u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_sh=dW>>18u,k_sh=K_tgt;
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
u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7){f7_res_t res={0u,0u,0u,0u,0u};
if(d7==g_pp_dw7_p0)res.wit=g_pp_w7_p0;else if(d7==g_pp_dw7_p1)res.wit=g_pp_w7_p1;else return res;
if(ds0_add(res.wit,d7)!=R42_T7_WT1)return res;
res.ok=1u;res.card=R42_F7_MIN_CARD;res.m_fix=0u;res.v_fix=0u;return res;}LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id){u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id];u32 db_b=((b01>>1u)<<21u)|((b01&1u)<<25u),d15_b=R42_DW15-db_b,d6_b=R42_DW6+db_b;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};u32 L[8],R[8];L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
#define V42_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
}while(0)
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
sbad|=((MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24])|(MR[25]-ML[25])|(MR[26]-ML[26]))&P1_FIBER_MASK;sbad|=((MR[27]-ML[27])^B31_DK)&P1_FIBER_MASK;sbad|=(MR[28]-ML[28])&P1_FIBER_MASK;u32 y14=ds0_add(WL[14],R42_DW14)+d13_v;u32 f14_ok=((((y14+im0_v)&P1_FIBER_MASK)==0u)||(((y14+im1_v)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f14_ok)sbad|=1u;
sbad|=(ds0_add(WL[6],d6_b)-R42_NEG_DW14)&P1_FIBER_MASK;sbad|=(ds0_add(WL[7],WR[7]-WL[7])-R42_T7_WT1)&P1_FIBER_MASK;sbad|=(ds0_add(WL[15],d15_b)+R42_DW14)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+d15_b)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(R42_W17_L,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds0_add(w18_v,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
out_chk.ok=1u;return out_chk;}LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){f14_surv_t sv=g_surv_f14;u32 d13_id=sv.d13_id,d13_v=g_pp_d13[d13_id];g_p1_d13_id=d13_id;u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+R42_DW14);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-R42_DW12);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-d13_v,CE9_L-T1_9_L,CE9_R-d13_v,CE9_L,rhs13};
if(!bitwave_lsb_exists_full(eq13))return 0u;
u32 db_b=((sv.b01>>1u)<<21u)|((sv.b01&1u)<<25u),d15_b=R42_DW15-db_b,d6_b=R42_DW6+db_b;u32 w6_b=(sv.b01==0u)?g_pp_wf_wit:(sv.b01==1u)?g_pp_wf_wit_b1:(sv.b01==2u)?g_pp_wf_wit_b2:g_pp_wf_wit_b3;u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,d15_b);u32 dW9=R42_DW16-ds1_add(sv.w14,R42_DW14);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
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
u32 w6=w6_b,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8]={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16]={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16]={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+R42_DW12,w13+d13_v,sv.w14+R42_DW14,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id);
if(!vc.ok)continue;
if(g_ncores<R42_MAX_CORES){
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=SHA256_IV_0+a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));u64 key=(((u64)c7_base)<<32u)|(u64)sv.w16;u32 dup=0u;
for(u32 di=0u;di<g_ncores;di++){
if(g_c_KEY[di]==key)dup=1u;
}
if(!dup){
u32 ci=g_ncores++;g_c_KEY[ci]=key;g_c_C7B[ci]=c7_base;if(dW7==g_pp_dw7_p1)g_p2_dw7s[ci>>6u]|=(1ULL<<(ci&63u));else g_p2_dw7s[ci>>6u]&=~(1ULL<<(ci&63u));u32 _fv_k=0x415c0080u^((sv.b01&1u)<<24u)^(((sv.b01>>1u)&1u)<<20u);g_c_C6B[ci]=(c6_base+2u)-_fv_k+(a5&a4);g_c_CGIV[ci]=cg_iv;g_c_M54X[ci]=a5^a4;g_c_CH54B[ci]=~(S6[4]&S6[5]);g_c_CH54X[ci]=~S6[4];g_c_S6_0[ci]=S6[0];g_c_S6_1[ci]=S6[1];g_c_S6_2[ci]=S6[2];g_c_S6_3[ci]=S6[3];g_c_S6_4[ci]=S6[4];g_c_S6_5[ci]=S6[5];g_c_S6_6[ci]=S6[6];g_c_S6_7[ci]=S6[7];
g_c_WL_6[ci]=WL[6];g_c_WL_7[ci]=WL[7];g_c_WL_8[ci]=WL[8];g_c_WL_9[ci]=WL[9];g_c_WL_10[ci]=WL[10];g_c_WL_11[ci]=WL[11];g_c_WL_12[ci]=WL[12];g_c_WL_13[ci]=WL[13];g_c_WL_14[ci]=WL[14];g_c_WL_15[ci]=WL[15];g_c_W16[ci]=sv.w16;g_c_WR_8[ci]=WR[8];g_c_WR_9[ci]=WR[9];g_c_WR_10[ci]=WR[10];g_c_L17_0[ci]=vc.L17[0];g_c_L17_1[ci]=vc.L17[1];g_c_L17_2[ci]=vc.L17[2];g_c_L17_3[ci]=vc.L17[3];
g_c_L17_4[ci]=vc.L17[4];g_c_L17_5[ci]=vc.L17[5];g_c_L17_6[ci]=vc.L17[6];g_c_L17_7[ci]=vc.L17[7];g_c_B01[ci]=(u8)sv.b01;g_c_D13_ID[ci]=(u8)d13_id;g_p1_win_done=1u;return(g_ncores>=R42_MAX_CORES)?1u:0u;}}}}}}return 0u;}static r42v5g_outer_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u32 g_p1_q_lo,g_p1_p15_lo,g_p1_p16_lo,g_p1_ex1_lo;static u32 g_p1_q_hi;
static u64 g_p1_p15_hi,g_p1_p16_hi,g_p1_ex1_hi;static u64 g_win_q_hi,g_win_p15_hi,g_win_p16_hi,g_win_ex1_hi,g_win_eq17,g_win_f13_p,g_win_f13_ex;static u32 g_leaf_w15,g_leaf_w16;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}ALWAYS_INLINE u32 pp_popcnt32(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
LOCAL_NOINLINE u32 pp_naf_wt32(u32 x){u32 a=x,b=0u-x,ca=0u,cb=0u;
for(u32 i=0u;i<32u;i++){
if(a&1u){ca++;if(a&2u)a++;else a--;}a>>=1u;
if(b&1u){cb++;if(b&2u)b++;else b--;}b>>=1u;
}return(ca<cb)?ca:cb;}LOCAL_NOINLINE u32 pp_signed_from_mask(u32 mask,u32 m){u32 v=0u,bit=1u,sh=m;
for(u32 i=0u;i<32u;i++){
if(mask&bit){if(sh&1u)v+=bit;else v-=bit;sh>>=1u;}
bit<<=1u;}return v;}LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y){u32 cur=y,acc=0u,pm=0x00105415u>>1u;
for(u32 k=0u;k<31u;k++){if(pm&1u)acc^=cur;pm>>=1u;cur=s0(cur);}
return acc^cur;}ALWAYS_INLINE u32 pp_hash(u32 x){x^=x>>16u;x+=x<<7u;x^=x>>11u;x+=x<<3u;x^=x>>15u;return x;}LOCAL_NOINLINE u32 pp_umul32(u32 a,u32 b){u32 r=0u,x=a,y=b;
for(u32 i=0u;i<32u;i++){if(y&1u)r+=x;x<<=1u;y>>=1u;}
return r;}LOCAL_NOINLINE u32 pp_x3_get(u32 key){u32 idx=pp_hash(key)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl])return 0u;if(g_pp_x3_k[sl]==key)return(u32)g_pp_x3_v[sl];}
return 0u;}LOCAL_NOINLINE u32 pp_y3_get(u32 key){u32 idx=pp_hash(key)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl])return 0u;if(g_pp_y3_k[sl]==key)return(u32)g_pp_y3_v[sl];}
return 0u;}
LOCAL_NOINLINE u32 pp_enum_dg(u32 T,u32 b,u32 c,u32 g,u32 ndx){
if(ndx>=2048u)return ndx;
if(b==32u){g_pp_ht_ab[ndx]=g;g_pp_ht_ab[2048u+ndx]=pp_s0inv_ch(g);return ndx+1u;}
u32 ti=(T>>b)&1u,ng=g|((ti^c)<<b);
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
for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}
for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){
u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;
while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}
if(!row&&v)ok=0u;}}
if(ok)return 1u;}return 0u;}
LOCAL_NOINLINE u32 pp_find_w14_wit(u32 d,u32 T){u32 ndx=pp_enum_dg(T,0u,0u,0u,0u);for(u32 i=0u;i<ndx;i++){u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;if(c&1u)continue;if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;u32 cs=g^T;if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;u32 piv[32]={0u};u8 rhs[32]={0u};u32 ok=1u;for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}if(!row&&v)ok=0u;}}if(ok){u32 w=0u;for(u32 b=0u;b<32u;b++)if(piv[b]){u32 pr=piv[b]&~(1u<<b);if(((pp_popcnt32(pr&w)&1u)^(u32)rhs[b])!=0u)w|=1u<<b;}if(ds0_add(w,d)==T)return w;}}return 0u;}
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
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}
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
{u32 neg4=0u-g_pp_dw_m4;for(u32 bi=0u;bi<4u;bi++){u32 db=((bi>>1u)<<21u)|((bi&1u)<<25u),d6=g_pp_dw_front+db,sf=0xa54ff53au^(bi*0x9e3779b9u),wff=0u;for(u32 i=0u;i<4194304u;i++){sf=pp_xs32(sf);if(wff==0u&&ds0_add(sf,d6)==neg4)wff=sf;}if(bi==0u)g_pp_wf_wit=wff;else if(bi==1u)g_pp_wf_wit_b1=wff;else if(bi==2u)g_pp_wf_wit_b2=wff;else g_pp_wf_wit_b3=wff;}}
g_pp_KW_topL=SHA256_K_18+g_pp_w_ref;g_pp_KW_topR=SHA256_K_18+(g_pp_w_ref+dk);g_pp_KW_m1L=SHA256_K_17+g_pp_w_m1;g_pp_KW_m1R=SHA256_K_17+(g_pp_w_m1+g_pp_dw_m1);g_pp_K_m2R=SHA256_K_16+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_15+g_pp_dw_m3;g_pp_d13[0]=g_pp_img[3];g_pp_d13[1]=g_pp_img[2];g_pp_d13[2]=g_pp_img[1];g_pp_d13[3]=g_pp_img[0];g_pp_d13_imj0[0]=g_pp_img[3];g_pp_d13_imj1[0]=g_pp_img[1];g_pp_d13_imj0[1]=g_pp_img[2];g_pp_d13_imj1[1]=g_pp_img[0];g_pp_d13_imj0[2]=g_pp_img[3];g_pp_d13_imj1[2]=g_pp_img[1];g_pp_d13_imj0[3]=g_pp_img[2];g_pp_d13_imj1[3]=g_pp_img[0];for(u32 di=0u;di<4u;di++){u32 t0=0u-g_pp_dw_m1,t5=0u-g_pp_d13[di],sr=0x6a09e667u^(di*0x9e3779b9u),wr=0u;for(u32 i=0u;i<65536u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t0&&ds1_add(sr,dk)==t5)wr=sr;}g_pp_w18[di]=wr;}for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}g_pp_w14_t[0]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj0[0]);g_pp_w14_t[1]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj1[0]);g_pp_w14_t[2]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[1]-g_pp_d13_imj0[1]);g_pp_w14_t[3]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[2]-g_pp_d13_imj0[2]);g_pp_w14_t[4]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[3]-g_pp_d13_imj0[3]);g_pp_w14_t[5]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[3]-g_pp_d13_imj1[3]);g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);}
ALWAYS_INLINE void bool_unpack_r42_outer_0(void){g_in_A17=(((u32)(g_ts_0&0x1ULL))<<1u)|(((u32)((g_ts_0>>1u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>2u)&0x1ULL))<<5u)|(((u32)((g_ts_0>>3u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>4u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>5u)&0x7ULL))<<13u)|(((u32)((g_ts_0>>8u)&0x1ULL))<<17u)|(((u32)((g_ts_0>>9u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>10u)&0x1ULL))<<24u)|(((u32)((g_ts_0>>11u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_0>>12u)&0x3fULL))|(((u32)((g_ts_0>>18u)&0x3ULL))<<7u)|(((u32)((g_ts_0>>20u)&0xffULL))<<10u)|(((u32)((g_ts_0>>28u)&0x1ULL))<<19u)|(((u32)((g_ts_0>>29u)&0xfULL))<<21u)|(((u32)((g_ts_0>>33u)&0x7ULL))<<26u)|(((u32)((g_ts_0>>36u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_0>>38u)&0x3ULL))|(((u32)((g_ts_0>>40u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>41u)&0x3ULL))<<5u)|(((u32)((g_ts_0>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>45u)&0x3ULL))<<14u)|(((u32)((g_ts_0>>47u)&0x3ULL))<<17u)|(((u32)((g_ts_0>>49u)&0x1ULL))<<20u)|(((u32)((g_ts_0>>50u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>51u)&0xfULL))<<24u)|(((u32)((g_ts_0>>55u)&0x1ULL))<<29u)|(((u32)((g_ts_0>>56u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_0>>57u)&0x7fULL))|(((u32)(g_ts_1&0x3ULL))<<7u)|(((u32)((g_ts_1>>2u)&0xffULL))<<10u)|(((u32)((g_ts_1>>10u)&0x3ffULL))<<19u)|(((u32)((g_ts_1>>20u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_1>>22u)&0x1ffULL))|(((u32)((g_ts_1>>31u)&0xfffffULL))<<10u)|(((u32)((g_ts_1>>51u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_1>>52u)&0xfffULL))|(((u32)(g_ts_2&0xfffffULL))<<12u);}
ALWAYS_INLINE void bool_unpack_r42_outer_1(void){g_in_A17=(((u32)((g_ts_2>>20u)&0x1ULL))<<1u)|(((u32)((g_ts_2>>21u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>22u)&0x1ULL))<<5u)|(((u32)((g_ts_2>>23u)&0x1ULL))<<8u)|(((u32)((g_ts_2>>24u)&0x1ULL))<<11u)|(((u32)((g_ts_2>>25u)&0x7ULL))<<13u)|(((u32)((g_ts_2>>28u)&0x1ULL))<<17u)|(((u32)((g_ts_2>>29u)&0x1ULL))<<22u)|(((u32)((g_ts_2>>30u)&0x1ULL))<<24u)|(((u32)((g_ts_2>>31u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_2>>32u)&0x3fULL))|(((u32)((g_ts_2>>38u)&0x3ULL))<<7u)|(((u32)((g_ts_2>>40u)&0xffULL))<<10u)|(((u32)((g_ts_2>>48u)&0x1ULL))<<19u)|(((u32)((g_ts_2>>49u)&0xfULL))<<21u)|(((u32)((g_ts_2>>53u)&0x7ULL))<<26u)|(((u32)((g_ts_2>>56u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_2>>58u)&0x3ULL))|(((u32)((g_ts_2>>60u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>61u)&0x3ULL))<<5u)|(((u32)((g_ts_2>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_3&0x1ULL))<<11u)|(((u32)((g_ts_3>>1u)&0x3ULL))<<14u)|(((u32)((g_ts_3>>3u)&0x3ULL))<<17u)|(((u32)((g_ts_3>>5u)&0x1ULL))<<20u)|(((u32)((g_ts_3>>6u)&0x1ULL))<<22u)|(((u32)((g_ts_3>>7u)&0xfULL))<<24u)|(((u32)((g_ts_3>>11u)&0x1ULL))<<29u)|(((u32)((g_ts_3>>12u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_3>>13u)&0x1ffULL))|(((u32)((g_ts_3>>22u)&0xffULL))<<10u)|(((u32)((g_ts_3>>30u)&0x3ffULL))<<19u)|(((u32)((g_ts_3>>40u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_3>>42u)&0x1ffULL))|(((u32)((g_ts_3>>51u)&0x1fffULL))<<10u)|(((u32)(g_ts_4&0x7fULL))<<23u)|(((u32)((g_ts_4>>7u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_4>>8u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_2(void){g_in_A17=(((u32)((g_ts_4>>40u)&0x1ULL))<<1u)|(((u32)((g_ts_4>>41u)&0x1ULL))<<3u)|(((u32)((g_ts_4>>42u)&0x1ULL))<<5u)|(((u32)((g_ts_4>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_4>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_4>>45u)&0x7ULL))<<13u)|(((u32)((g_ts_4>>48u)&0x1ULL))<<17u)|(((u32)((g_ts_4>>49u)&0x1ULL))<<22u)|(((u32)((g_ts_4>>50u)&0x1ULL))<<24u)|(((u32)((g_ts_4>>51u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_4>>52u)&0x3fULL))|(((u32)((g_ts_4>>58u)&0x3ULL))<<7u)|(((u32)((g_ts_4>>60u)&0xfULL))<<10u)|(((u32)(g_ts_5&0xfULL))<<14u)|(((u32)((g_ts_5>>4u)&0x1ULL))<<19u)|(((u32)((g_ts_5>>5u)&0xfULL))<<21u)|(((u32)((g_ts_5>>9u)&0x7ULL))<<26u)|(((u32)((g_ts_5>>12u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_5>>14u)&0x3ULL))|(((u32)((g_ts_5>>16u)&0x1ULL))<<3u)|(((u32)((g_ts_5>>17u)&0x3ULL))<<5u)|(((u32)((g_ts_5>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_5>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_5>>21u)&0x3ULL))<<14u)|(((u32)((g_ts_5>>23u)&0x3ULL))<<17u)|(((u32)((g_ts_5>>25u)&0x1ULL))<<20u)|(((u32)((g_ts_5>>26u)&0x1ULL))<<22u)|(((u32)((g_ts_5>>27u)&0xfULL))<<24u)|(((u32)((g_ts_5>>31u)&0x1ULL))<<29u)|(((u32)((g_ts_5>>32u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_5>>33u)&0x1ffULL))|(((u32)((g_ts_5>>42u)&0xffULL))<<10u)|(((u32)((g_ts_5>>50u)&0x3ffULL))<<19u)|(((u32)((g_ts_5>>60u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_5>>62u)&0x3ULL))|(((u32)(g_ts_6&0x7fULL))<<2u)|(((u32)((g_ts_6>>7u)&0xfffffULL))<<10u)|(((u32)((g_ts_6>>27u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_6>>28u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_3(void){g_in_A17=(((u32)((g_ts_6>>60u)&0x1ULL))<<1u)|(((u32)((g_ts_6>>61u)&0x1ULL))<<3u)|(((u32)((g_ts_6>>62u)&0x1ULL))<<5u)|(((u32)((g_ts_6>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_7&0x1ULL))<<11u)|(((u32)((g_ts_7>>1u)&0x7ULL))<<13u)|(((u32)((g_ts_7>>4u)&0x1ULL))<<17u)|(((u32)((g_ts_7>>5u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>6u)&0x1ULL))<<24u)|(((u32)((g_ts_7>>7u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_7>>8u)&0x3fULL))|(((u32)((g_ts_7>>14u)&0x3ULL))<<7u)|(((u32)((g_ts_7>>16u)&0xffULL))<<10u)|(((u32)((g_ts_7>>24u)&0x1ULL))<<19u)|(((u32)((g_ts_7>>25u)&0xfULL))<<21u)|(((u32)((g_ts_7>>29u)&0x7ULL))<<26u)|(((u32)((g_ts_7>>32u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_7>>34u)&0x3ULL))|(((u32)((g_ts_7>>36u)&0x1ULL))<<3u)|(((u32)((g_ts_7>>37u)&0x3ULL))<<5u)|(((u32)((g_ts_7>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_7>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_7>>41u)&0x3ULL))<<14u)|(((u32)((g_ts_7>>43u)&0x3ULL))<<17u)|(((u32)((g_ts_7>>45u)&0x1ULL))<<20u)|(((u32)((g_ts_7>>46u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>47u)&0xfULL))<<24u)|(((u32)((g_ts_7>>51u)&0x1ULL))<<29u)|(((u32)((g_ts_7>>52u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_7>>53u)&0x1ffULL))|(((u32)((g_ts_7>>62u)&0x3ULL))<<10u)|(((u32)(g_ts_8&0x3fULL))<<12u)|(((u32)((g_ts_8>>6u)&0x3ffULL))<<19u)|(((u32)((g_ts_8>>16u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_8>>18u)&0x1ffULL))|(((u32)((g_ts_8>>27u)&0xfffffULL))<<10u)|(((u32)((g_ts_8>>47u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_8>>48u)&0xffffULL))|(((u32)(g_ts_9&0xffffULL))<<16u);}
ALWAYS_INLINE void bool_unpack_r42_outer_4(void){g_in_A17=(((u32)((g_ts_9>>16u)&0x1ULL))<<1u)|(((u32)((g_ts_9>>17u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>18u)&0x1ULL))<<5u)|(((u32)((g_ts_9>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>21u)&0x7ULL))<<13u)|(((u32)((g_ts_9>>24u)&0x1ULL))<<17u)|(((u32)((g_ts_9>>25u)&0x1ULL))<<22u)|(((u32)((g_ts_9>>26u)&0x1ULL))<<24u)|(((u32)((g_ts_9>>27u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_9>>28u)&0x3fULL))|(((u32)((g_ts_9>>34u)&0x3ULL))<<7u)|(((u32)((g_ts_9>>36u)&0xffULL))<<10u)|(((u32)((g_ts_9>>44u)&0x1ULL))<<19u)|(((u32)((g_ts_9>>45u)&0xfULL))<<21u)|(((u32)((g_ts_9>>49u)&0x7ULL))<<26u)|(((u32)((g_ts_9>>52u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_9>>54u)&0x3ULL))|(((u32)((g_ts_9>>56u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>57u)&0x3ULL))<<5u)|(((u32)((g_ts_9>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>61u)&0x3ULL))<<14u)|(((u32)((g_ts_9>>63u)&0x1ULL))<<17u)|(((u32)(g_ts_10&0x1ULL))<<18u)|(((u32)((g_ts_10>>1u)&0x1ULL))<<20u)|(((u32)((g_ts_10>>2u)&0x1ULL))<<22u)|(((u32)((g_ts_10>>3u)&0xfULL))<<24u)|(((u32)((g_ts_10>>7u)&0x1ULL))<<29u)|(((u32)((g_ts_10>>8u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_10>>9u)&0x1ffULL))|(((u32)((g_ts_10>>18u)&0xffULL))<<10u)|(((u32)((g_ts_10>>26u)&0x3ffULL))<<19u)|(((u32)((g_ts_10>>36u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_10>>38u)&0x1ffULL))|(((u32)((g_ts_10>>47u)&0x1ffffULL))<<10u)|(((u32)(g_ts_11&0x7ULL))<<27u)|(((u32)((g_ts_11>>3u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_11>>4u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_5(void){g_in_A17=(((u32)((g_ts_11>>36u)&0x1ULL))<<1u)|(((u32)((g_ts_11>>37u)&0x1ULL))<<3u)|(((u32)((g_ts_11>>38u)&0x1ULL))<<5u)|(((u32)((g_ts_11>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_11>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_11>>41u)&0x7ULL))<<13u)|(((u32)((g_ts_11>>44u)&0x1ULL))<<17u)|(((u32)((g_ts_11>>45u)&0x1ULL))<<22u)|(((u32)((g_ts_11>>46u)&0x1ULL))<<24u)|(((u32)((g_ts_11>>47u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_11>>48u)&0x3fULL))|(((u32)((g_ts_11>>54u)&0x3ULL))<<7u)|(((u32)((g_ts_11>>56u)&0xffULL))<<10u)|(((u32)(g_ts_12&0x1ULL))<<19u)|(((u32)((g_ts_12>>1u)&0xfULL))<<21u)|(((u32)((g_ts_12>>5u)&0x7ULL))<<26u)|(((u32)((g_ts_12>>8u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_12>>10u)&0x3ULL))|(((u32)((g_ts_12>>12u)&0x1ULL))<<3u)|(((u32)((g_ts_12>>13u)&0x3ULL))<<5u)|(((u32)((g_ts_12>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_12>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_12>>17u)&0x3ULL))<<14u)|(((u32)((g_ts_12>>19u)&0x3ULL))<<17u)|(((u32)((g_ts_12>>21u)&0x1ULL))<<20u)|(((u32)((g_ts_12>>22u)&0x1ULL))<<22u)|(((u32)((g_ts_12>>23u)&0xfULL))<<24u)|(((u32)((g_ts_12>>27u)&0x1ULL))<<29u)|(((u32)((g_ts_12>>28u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_12>>29u)&0x1ffULL))|(((u32)((g_ts_12>>38u)&0xffULL))<<10u)|(((u32)((g_ts_12>>46u)&0x3ffULL))<<19u)|(((u32)((g_ts_12>>56u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_12>>58u)&0x3fULL))|(((u32)(g_ts_13&0x7ULL))<<6u)|(((u32)((g_ts_13>>3u)&0xfffffULL))<<10u)|(((u32)((g_ts_13>>23u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_13>>24u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_6(void){g_in_A17=(((u32)((g_ts_13>>56u)&0x1ULL))<<1u)|(((u32)((g_ts_13>>57u)&0x1ULL))<<3u)|(((u32)((g_ts_13>>58u)&0x1ULL))<<5u)|(((u32)((g_ts_13>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_13>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_13>>61u)&0x7ULL))<<13u)|(((u32)(g_ts_14&0x1ULL))<<17u)|(((u32)((g_ts_14>>1u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>2u)&0x1ULL))<<24u)|(((u32)((g_ts_14>>3u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_14>>4u)&0x3fULL))|(((u32)((g_ts_14>>10u)&0x3ULL))<<7u)|(((u32)((g_ts_14>>12u)&0xffULL))<<10u)|(((u32)((g_ts_14>>20u)&0x1ULL))<<19u)|(((u32)((g_ts_14>>21u)&0xfULL))<<21u)|(((u32)((g_ts_14>>25u)&0x7ULL))<<26u)|(((u32)((g_ts_14>>28u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_14>>30u)&0x3ULL))|(((u32)((g_ts_14>>32u)&0x1ULL))<<3u)|(((u32)((g_ts_14>>33u)&0x3ULL))<<5u)|(((u32)((g_ts_14>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_14>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_14>>37u)&0x3ULL))<<14u)|(((u32)((g_ts_14>>39u)&0x3ULL))<<17u)|(((u32)((g_ts_14>>41u)&0x1ULL))<<20u)|(((u32)((g_ts_14>>42u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>43u)&0xfULL))<<24u)|(((u32)((g_ts_14>>47u)&0x1ULL))<<29u)|(((u32)((g_ts_14>>48u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_14>>49u)&0x1ffULL))|(((u32)((g_ts_14>>58u)&0x3fULL))<<10u)|(((u32)(g_ts_15&0x3ULL))<<16u)|(((u32)((g_ts_15>>2u)&0x3ffULL))<<19u)|(((u32)((g_ts_15>>12u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_15>>14u)&0x1ffULL))|(((u32)((g_ts_15>>23u)&0xfffffULL))<<10u)|(((u32)((g_ts_15>>43u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_15>>44u)&0xfffffULL))|(((u32)(g_ts_16&0xfffULL))<<20u);}
ALWAYS_INLINE void bool_unpack_r42_outer_7(void){g_in_A17=(((u32)((g_ts_16>>12u)&0x1ULL))<<1u)|(((u32)((g_ts_16>>13u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>14u)&0x1ULL))<<5u)|(((u32)((g_ts_16>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>17u)&0x7ULL))<<13u)|(((u32)((g_ts_16>>20u)&0x1ULL))<<17u)|(((u32)((g_ts_16>>21u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>22u)&0x1ULL))<<24u)|(((u32)((g_ts_16>>23u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_16>>24u)&0x3fULL))|(((u32)((g_ts_16>>30u)&0x3ULL))<<7u)|(((u32)((g_ts_16>>32u)&0xffULL))<<10u)|(((u32)((g_ts_16>>40u)&0x1ULL))<<19u)|(((u32)((g_ts_16>>41u)&0xfULL))<<21u)|(((u32)((g_ts_16>>45u)&0x7ULL))<<26u)|(((u32)((g_ts_16>>48u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_16>>50u)&0x3ULL))|(((u32)((g_ts_16>>52u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>53u)&0x3ULL))<<5u)|(((u32)((g_ts_16>>55u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>56u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>57u)&0x3ULL))<<14u)|(((u32)((g_ts_16>>59u)&0x3ULL))<<17u)|(((u32)((g_ts_16>>61u)&0x1ULL))<<20u)|(((u32)((g_ts_16>>62u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>63u)&0x1ULL))<<24u)|(((u32)(g_ts_17&0x7ULL))<<25u)|(((u32)((g_ts_17>>3u)&0x1ULL))<<29u)|(((u32)((g_ts_17>>4u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_17>>5u)&0x1ffULL))|(((u32)((g_ts_17>>14u)&0xffULL))<<10u)|(((u32)((g_ts_17>>22u)&0x3ffULL))<<19u)|(((u32)((g_ts_17>>32u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_17>>34u)&0x1ffULL))|(((u32)((g_ts_17>>43u)&0xfffffULL))<<10u)|(((u32)((g_ts_17>>63u)&0x1ULL))<<31u);g_in_AL15=((u32)(g_ts_18&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_8(void){g_in_A17=(((u32)((g_ts_18>>32u)&0x1ULL))<<1u)|(((u32)((g_ts_18>>33u)&0x1ULL))<<3u)|(((u32)((g_ts_18>>34u)&0x1ULL))<<5u)|(((u32)((g_ts_18>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_18>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_18>>37u)&0x7ULL))<<13u)|(((u32)((g_ts_18>>40u)&0x1ULL))<<17u)|(((u32)((g_ts_18>>41u)&0x1ULL))<<22u)|(((u32)((g_ts_18>>42u)&0x1ULL))<<24u)|(((u32)((g_ts_18>>43u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_18>>44u)&0x3fULL))|(((u32)((g_ts_18>>50u)&0x3ULL))<<7u)|(((u32)((g_ts_18>>52u)&0xffULL))<<10u)|(((u32)((g_ts_18>>60u)&0x1ULL))<<19u)|(((u32)((g_ts_18>>61u)&0x7ULL))<<21u)|(((u32)(g_ts_19&0x1ULL))<<24u)|(((u32)((g_ts_19>>1u)&0x7ULL))<<26u)|(((u32)((g_ts_19>>4u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_19>>6u)&0x3ULL))|(((u32)((g_ts_19>>8u)&0x1ULL))<<3u)|(((u32)((g_ts_19>>9u)&0x3ULL))<<5u)|(((u32)((g_ts_19>>11u)&0x1ULL))<<8u)|(((u32)((g_ts_19>>12u)&0x1ULL))<<11u)|(((u32)((g_ts_19>>13u)&0x3ULL))<<14u)|(((u32)((g_ts_19>>15u)&0x3ULL))<<17u)|(((u32)((g_ts_19>>17u)&0x1ULL))<<20u)|(((u32)((g_ts_19>>18u)&0x1ULL))<<22u)|(((u32)((g_ts_19>>19u)&0xfULL))<<24u)|(((u32)((g_ts_19>>23u)&0x1ULL))<<29u)|(((u32)((g_ts_19>>24u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_19>>25u)&0x1ffULL))|(((u32)((g_ts_19>>34u)&0xffULL))<<10u)|(((u32)((g_ts_19>>42u)&0x3ffULL))<<19u)|(((u32)((g_ts_19>>52u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_19>>54u)&0x1ffULL))|(((u32)((g_ts_19>>63u)&0x1ULL))<<10u)|(((u32)(g_ts_20&0x7ffffULL))<<11u)|(((u32)((g_ts_20>>19u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_20>>20u)&0xffffffffULL));}
LOCAL_NOINLINE void f13_leaf_v13(void){
if(g_p1_n_f14<P1_CAP_F14&&!g_p1_win_done){
g_p1_n_f14++;turboshake128_block_1344();g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=(u32)(g_ts_0);g_surv_f14.b01=g_p1_b01;g_surv_f14.d13_id=g_p1_d13_id;
if(phase1_close_f14_survivor())g_p1_win_done=1u;
}}LOCAL_NOINLINE void dfs_f13_b18(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>18u&1u)?(w14^0x00440000u):w14;u32 br=0u;do{u32 r=bool_f13_step_18(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_19(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_20(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_21(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_22(rx2,cw);if(rx3>>7u){g_win_f13_ex++;u32 rx4=bool_f13_step_w_23(rx3,cw);if(rx4>>7u){g_win_f13_ex++;u32 rx5=bool_f13_step_w_24(rx4,cw);if(rx5>>7u){g_win_f13_ex++;u32 rx6=bool_f13_step_w_25(rx5,cw);if(rx6>>7u){g_win_f13_ex++;u32 rx7=bool_f13_step_w_26(rx6,cw);if(rx7>>7u){g_win_f13_ex++;u32 rx8=bool_f13_step_w_27(rx7,cw);if(rx8>>7u){g_win_f13_ex++;u32 rx9=bool_f13_step_w_28(rx8,cw);if(rx9>>7u){g_win_f13_ex++;u32 rx10=bool_f13_step_w_29(rx9,cw);if(rx10>>7u){g_win_f13_ex++;u32 rx11=bool_f13_step_w_30(rx10,cw);if(rx11>>7u){g_win_f13_ex++;u32 rx12=bool_f13_step_w_31(rx11,cw);if(rx12>>7u){g_f14_win_w14=cw;f13_leaf_v13();}}}}}}}}}}}}}}cw^=0x00440000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b17(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>17u&1u)?(w14^0x00860000u):w14;u32 br=0u;do{u32 r=bool_f13_step_17(st,br);if(r>>7u){dfs_f13_b18(r,cw);}cw^=0x00860000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b7(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>7u&1u)?(w14^0x00000080u):w14;u32 br=0u;do{u32 r=bool_f13_step_7(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_8(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_9(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_10(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_11(rx2,cw);if(rx3>>7u){g_win_f13_ex++;u32 rx4=bool_f13_step_w_12(rx3,cw);if(rx4>>7u){g_win_f13_ex++;u32 rx5=bool_f13_step_w_13(rx4,cw);if(rx5>>7u){g_win_f13_ex++;u32 rx6=bool_f13_step_w_14(rx5,cw);if(rx6>>7u){g_win_f13_ex++;u32 rx7=bool_f13_step_w_15(rx6,cw);if(rx7>>7u){g_win_f13_ex++;u32 rx8=bool_f13_step_w_16(rx7,cw);if(rx8>>7u){dfs_f13_b17(rx8,cw);}}}}}}}}}}cw^=0x00000080u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b2(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>2u&1u)?(w14^0x40060204u):w14;u32 br=0u;do{u32 r=bool_f13_step_2(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_3(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_4(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_5(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_6(rx2,cw);if(rx3>>7u){dfs_f13_b7(rx3,cw);}}}}}cw^=0x40060204u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b0(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14&1u)?(w14^0x00020801u):w14;u32 br=0u;do{u32 r=bool_f13_step_0(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_1(r,cw);if(rx0>>7u){dfs_f13_b2(rx0,cw);}}cw^=0x00020801u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void eq17_leaf_v13(void){u32 cw15=g_leaf_w15,cw16=g_leaf_w16;g_win_eq17++;u32 EL12=g_p1_o.cEL12-cw16,ER12=g_p1_o.cER12-cw16;u32 AL8=g_p1_o.cAL8-cw16,AR8=g_p1_o.cAR8-cw16;u32 _db_l=(((g_p1_b01>>1u)&1u)<<21u)|((g_p1_b01&1u)<<25u);u32 EL11_b=g_p1_o.EL11_cL-(g_p1_o.ne14L&EL12),ER11_b=(g_p1_o.EL11_cR+_db_l)-(g_p1_o.ne14R&ER12);u32 T1_11_cL=0u-g_p1_o.bA7L,T1_11_cR=0u-g_p1_o.bA7R;
u32 T1_11_L=T1_11_cL-(g_p1_o.a109xL&AL8),T1_11_R=T1_11_cR-(g_p1_o.a109xR&AR8);u32 EL11=EL11_b-cw15,ER11=ER11_b-cw15;u32 AL7=EL11-T1_11_L,AR7=ER11-T1_11_R;u32 T1_10_L=g_out_T1_10_Lb-MAJ(g_p1_o.AL9,AL8,AL7),T1_10_R=g_out_T1_10_Rb-MAJ(g_p1_o.AR9,AR8,AR7);u32 CE10_L=g_out_CE10_Lb-CH(g_p1_o.EL13,EL12,EL11),CE10_R=g_out_CE10_Rb-CH(g_p1_o.ER13,ER12,ER11);u32 _rhs14_base=((g_p1_o.AR9-g_p1_o.AL9)-(bool_S0_64(AR8)-bool_S0_64(AL8)))-((g_out_T1_13_R-g_out_T1_13_L)-(bool_S1_64(ER12)-bool_S1_64(EL12)));g_f14_ca1=CE10_R-T1_10_R-R42_DW14;g_f14_ca2=CE10_L-T1_10_L;g_f14_ce1=CE10_R-R42_DW14;g_f14_ce2=CE10_L;g_f14_mar_b=AR8&AR7;g_f14_mar_x=AR8^AR7;g_f14_mal_b=AL8&AL7;g_f14_mal_x=AL8^AL7;g_f14_cer_b=ER12&ER11;g_f14_cer_e=~ER12;g_f14_cel_b=EL12&EL11;g_f14_cel_e=~EL12;g_f14_AL8=AL8;g_f14_AR8=AR8;g_f14_EL12=EL12;g_f14_ER12=ER12;g_f14_T1_11_L=T1_11_L;g_f14_T1_11_R=T1_11_R;
g_f14_EL11_b=EL11_b;g_f14_ER11_b=ER11_b;g_f14_cw15=cw15;g_f14_cw16=cw16;g_p1_d13_id=0u;g_f14_rhs14=_rhs14_base-g_pp_d13[0];dfs_f13_b0(0x30u,g_pp_w14_t[0]);dfs_f13_b0(0x30u,g_pp_w14_t[1]);g_p1_d13_id=1u;g_f14_rhs14=_rhs14_base-g_pp_d13[1];dfs_f13_b0(0x30u,g_pp_w14_t[2]);g_p1_d13_id=2u;g_f14_rhs14=_rhs14_base-g_pp_d13[2];dfs_f13_b0(0x30u,g_pp_w14_t[3]);g_p1_d13_id=3u;g_f14_rhs14=_rhs14_base-g_pp_d13[3];dfs_f13_b0(0x30u,g_pp_w14_t[4]);dfs_f13_b0(0x30u,g_pp_w14_t[5]);}
ALWAYS_INLINE u32 bool_add_b21(u32 x,u32 b){u32 c=b&1u,r=x&0x1FFFFFu;u32 x0=(x>>21u)&1u,x1=(x>>22u)&1u,x2=(x>>23u)&1u,x3=(x>>24u)&1u,x4=(x>>25u)&1u,x5=(x>>26u)&1u,x6=(x>>27u)&1u,x7=(x>>28u)&1u,x8=(x>>29u)&1u,x9=(x>>30u)&1u,x10=(x>>31u)&1u;r|=(x0^c)<<21u;c&=x0;r|=(x1^c)<<22u;c&=x1;r|=(x2^c)<<23u;c&=x2;r|=(x3^c)<<24u;c&=x3;r|=(x4^c)<<25u;c&=x4;r|=(x5^c)<<26u;c&=x5;r|=(x6^c)<<27u;c&=x6;r|=(x7^c)<<28u;c&=x7;r|=(x8^c)<<29u;c&=x8;r|=(x9^c)<<30u;c&=x9;r|=(x10^c)<<31u;return r;}
ALWAYS_INLINE u32 bool_add_b25(u32 x,u32 b){u32 c=b&1u,r=x&0x1FFFFFFu;u32 x0=(x>>25u)&1u,x1=(x>>26u)&1u,x2=(x>>27u)&1u,x3=(x>>28u)&1u,x4=(x>>29u)&1u,x5=(x>>30u)&1u,x6=(x>>31u)&1u;r|=(x0^c)<<25u;c&=x0;r|=(x1^c)<<26u;c&=x1;r|=(x2^c)<<27u;c&=x2;r|=(x3^c)<<28u;c&=x3;r|=(x4^c)<<29u;c&=x4;r|=(x5^c)<<30u;c&=x5;r|=(x6^c)<<31u;return r;}
/* Exact Winner-1 algebraic dfs_L helpers (AST-counted, 0 RAM, 0 local stack arrays, 200k-vec verified). */
ALWAYS_INLINE u32 bool_w1_adv_00_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6&(ebL^1u),nb7=b7&(ebR^1u);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 bool_w1_adv_10_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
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
ALWAYS_INLINE u32 bool_w1_adv_01_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 aL,u32 aR,u32 eL,u32 eR,u32 a7L,u32 a7R,u32 ar9,u32 al9,u32 er13,u32 el13,u32 mxR,u32 mxL,u32 rh){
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
ALWAYS_INLINE u32 bool_w1_adv_11_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 aL,u32 aR,u32 eL,u32 eR,u32 a7L,u32 a7R,u32 ar9,u32 al9,u32 er13,u32 el13,u32 mxR,u32 mxL,u32 rh){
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
ALWAYS_INLINE u32 bool_w1_gm12(u32 cw15,u32 b01){
u32 b0=b01&1u,b1=(b01>>1u)&1u,g0=(cw15>>13u)&1u,g1=(cw15>>16u)&1u,g2=(cw15>>17u)&1u,g3=((cw15>>27u)^(cw15>>10u))&1u;
u32 sel=b0^g3,v5c=g1^(g2&(g1^(g0^1u))),f=b0&(b1^1u),valt=((g0^g2)^1u)|(g2&((g1&(f^1u))^1u));
return v5c^(sel&(v5c^valt));}
ALWAYS_INLINE u32 bool_w1_adv_ex1(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15,u32 u16){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0^((cEL^b0^1u)&(u16^b0)),nb1=b1^((cER^b1^1u)&(u16^b1)),nb2=b2^((cAL^b2^1u)&(u16^b2)),nb3=b3^((cAR^b3^1u)&(u16^b3));
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}

#define _W1_EX_BASE(b,elr_w,rh_w,u15_e,u16_e) \
  u32 _cEL=(g_p1_o.cEL12>>(b))&1u,_cER=(g_p1_o.cER12>>(b))&1u,_cAL=(g_p1_o.cAL8>>(b))&1u,_cAR=(g_p1_o.cAR8>>(b))&1u; \
  u32 _e11L=(g_p1_o.EL11_cL>>(b))&1u,_e11R=((elr_w)>>(b))&1u,_neL=(g_p1_o.ne14L>>(b))&1u,_neR=(g_p1_o.ne14R>>(b))&1u; \
  u32 _axL=(g_p1_o.a109xL>>(b))&1u,_axR=(g_p1_o.a109xR>>(b))&1u,_bA7L=(g_p1_o.bA7L>>(b))&1u,_bA7R=(g_p1_o.bA7R>>(b))&1u; \
  u32 _ar9=(g_p1_o.AR9>>(b))&1u,_al9=(g_p1_o.AL9>>(b))&1u,_er13=(g_p1_o.ER13>>(b))&1u,_el13=(g_p1_o.EL13>>(b))&1u,_rh=((rh_w)>>(b))&1u; \
  u32 _x0=_cEL^(cs&1u),_x1=_cER^((cs>>1u)&1u),_x2=_cAL^((cs>>2u)&1u),_x3=_cAR^((cs>>3u)&1u),_x4=_e11L^((cs>>4u)&1u),_x5=_e11R^((cs>>5u)&1u); \
  u32 _eL=_x0^(u16_e),_eR=_x1^(u16_e),_aL=_x2^(u16_e),_aR=_x3^(u16_e); \
  u32 _aeL=_neL&_eL,_aeR=_neR&_eR,_ebL=_x4^_aeL,_ebR=_x5^_aeR,_xaL=_axL&_aL,_xaR=_axR&_aR; \
  u32 _k6=((cs>>6u)&1u)^(u15_e),_k7=((cs>>7u)&1u)^(u15_e),_el11=_ebL^_k6,_er11=_ebR^_k7; \
  u32 _k8L=_bA7L^((cs>>8u)&1u),_tL=_el11^_k8L,_x9=_tL^_xaL,_a7L=_x9^((cs>>9u)&1u); \
  u32 _k8R=_bA7R^((cs>>10u)&1u),_tR=_er11^_k8R,_x11=_tR^_xaR,_a7R=_x11^((cs>>11u)&1u); \
  u32 _mxR=_ar9^_aR,_majR=(_ar9&_aR)^(_mxR&_a7R),_mxL=_al9^_aL,_majL=(_al9&_aL)^(_mxL&_a7L); \
  u32 _chR=(_er13&_eR)^((_er13^1u)&_er11),_chL=(_el13&_eL)^((_el13^1u)&_el11); \
  u32 _bok00=(((cs>>12u)&1u)^1u^_rh)^(_majR^_chL^(_majL^1u)^(_chR^1u))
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
_W1_CNT(p16);
_W1_EX_BASE(20u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,0u);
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
_W1_EX_BASE(18u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>18u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>18u)&1u)?(w16^0x00040000u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>18u)&1u,0u);{u32 cs=_n,_w15_19=w15,_w16_19=_w160;if(((_w16_19>>19u)^(_w16_19>>10u))&1u)_w16_19^=0x00080000u;_W1_CNT(ex1);u32 _u15_19=(_w15_19>>19u)&1u,_u16_19=(_w16_19>>19u)&1u;_W1_EX_BASE(19u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_19,_u16_19);if(_bok00){u32 _ncs_19=_W1_ADVEX(_u15_19,_u16_19);dfs_L_b20(_ncs_19,_w15_19,_w16_19);}}}
if(_b10){u32 _w161=_w160^0x00040000u;_W1_EX_BASE(18u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>18u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>18u)&1u,1u);{u32 cs=_n,_w15_19=w15,_w16_19=_w161;if(((_w16_19>>19u)^(_w16_19>>10u))&1u)_w16_19^=0x00080000u;_W1_CNT(ex1);u32 _u15_19=(_w15_19>>19u)&1u,_u16_19=(_w16_19>>19u)&1u;_W1_EX_BASE(19u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_19,_u16_19);if(_bok00){u32 _ncs_19=_W1_ADVEX(_u15_19,_u16_19);dfs_L_b20(_ncs_19,_w15_19,_w16_19);}}}
}
LOCAL_NOINLINE void dfs_L_b17(u32 cs,u32 w15,u32 w16){
_W1_CNT(p15);
_W1_EX_BASE(17u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,(w16>>17u)&1u);
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));
u32 _w150=((w15>>17u)&1u)?(w15^0x00020000u):w15;
if(_bok00){u32 _n=_W1_ADVEX(0u,(w16>>17u)&1u);dfs_L_b18(_n,_w150,w16);}
if(_b01){u32 _w151=_w150^0x00020000u;_W1_EX_BASE(17u,g_p1_o.EL11_cR,g_p1_o.rhs15,1u,(w16>>17u)&1u);(void)_bok00;u32 _n=_W1_ADVEX(1u,(w16>>17u)&1u);dfs_L_b18(_n,_w151,w16);}
}
LOCAL_NOINLINE void dfs_L_b16(u32 cs,u32 w15,u32 w16){
_W1_CNT(p15);
_W1_EX_BASE(16u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,(w16>>16u)&1u);
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));
u32 _w150=((w15>>16u)&1u)?(w15^0x00010000u):w15;
if(_bok00){u32 _n=_W1_ADVEX(0u,(w16>>16u)&1u);dfs_L_b17(_n,_w150,w16);}
if(_b01){u32 _w151=_w150^0x00010000u;_W1_EX_BASE(16u,g_p1_o.EL11_cR,g_p1_o.rhs15,1u,(w16>>16u)&1u);(void)_bok00;u32 _n=_W1_ADVEX(1u,(w16>>16u)&1u);dfs_L_b17(_n,_w151,w16);}
}
LOCAL_NOINLINE void dfs_L_b15(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE(15u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>15u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>15u)&1u)?(w16^0x00008000u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>15u)&1u,0u);dfs_L_b16(_n,w15,_w160);}
if(_b10){u32 _w161=_w160^0x00008000u;_W1_EX_BASE(15u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>15u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>15u)&1u,1u);dfs_L_b16(_n,w15,_w161);}
}
LOCAL_NOINLINE void dfs_L_b13(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE(13u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=((w15>>13u)&1u)?(w15^0x00002000u):w15,_w160=((w16>>13u)&1u)?(w16^0x10002000u):w16;
if(_bok00){u32 _n=_W1_ADV00();{u32 cs=_n,_w15_14=_w150,_w16_14=_w160;_W1_CNT(ex1);u32 _u15_14=(_w15_14>>14u)&1u,_u16_14=(_w16_14>>14u)&1u;_W1_EX_BASE(14u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_14,_u16_14);if(_bok00){u32 _ncs_14=_W1_ADVEX(_u15_14,_u16_14);dfs_L_b15(_ncs_14,_w15_14,_w16_14);}}}
if(_b01){u32 _n=_W1_ADV10();{u32 cs=_n,_w15_14=_w150^0x00002000u,_w16_14=_w160;_W1_CNT(ex1);u32 _u15_14=(_w15_14>>14u)&1u,_u16_14=(_w16_14>>14u)&1u;_W1_EX_BASE(14u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_14,_u16_14);if(_bok00){u32 _ncs_14=_W1_ADVEX(_u15_14,_u16_14);dfs_L_b15(_ncs_14,_w15_14,_w16_14);}}}
if(_b10){u32 _n=_W1_ADV01();{u32 cs=_n,_w15_14=_w150,_w16_14=_w160^0x10002000u;_W1_CNT(ex1);u32 _u15_14=(_w15_14>>14u)&1u,_u16_14=(_w16_14>>14u)&1u;_W1_EX_BASE(14u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_14,_u16_14);if(_bok00){u32 _ncs_14=_W1_ADVEX(_u15_14,_u16_14);dfs_L_b15(_ncs_14,_w15_14,_w16_14);}}}
if(_b11){u32 _n=_W1_ADV11();{u32 cs=_n,_w15_14=_w150^0x00002000u,_w16_14=_w160^0x10002000u;_W1_CNT(ex1);u32 _u15_14=(_w15_14>>14u)&1u,_u16_14=(_w16_14>>14u)&1u;_W1_EX_BASE(14u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_14,_u16_14);if(_bok00){u32 _ncs_14=_W1_ADVEX(_u15_14,_u16_14);dfs_L_b15(_ncs_14,_w15_14,_w16_14);}}}
}
LOCAL_NOINLINE void dfs_L_b12(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE(12u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,0u);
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
_W1_CNT(p16);
_W1_EX_BASE(11u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>11u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>11u)&1u)?(w16^0x00000800u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>11u)&1u,0u);dfs_L_b12(_n,w15,_w160);}
if(_b10){u32 _w161=_w160^0x00000800u;_W1_EX_BASE(11u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>11u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>11u)&1u,1u);dfs_L_b12(_n,w15,_w161);}
}
LOCAL_NOINLINE void dfs_L_b10(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE(10u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,0u);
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
_W1_CNT(p16);
_W1_EX_BASE(9u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>9u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>9u)&1u)?(w16^0x00000200u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>9u)&1u,0u);dfs_L_b10(_n,w15,_w160);}
if(_b10){u32 _w161=_w160^0x00000200u;_W1_EX_BASE(9u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>9u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>9u)&1u,1u);dfs_L_b10(_n,w15,_w161);}
}
LOCAL_NOINLINE void dfs_L_b8(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE(8u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>8u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>8u)&1u)?(w16^0x20100100u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>8u)&1u,0u);dfs_L_b9(_n,w15,_w160);}
if(_b10){u32 _w161=_w160^0x20100100u;_W1_EX_BASE(8u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>8u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>8u)&1u,1u);dfs_L_b9(_n,w15,_w161);}
}
LOCAL_NOINLINE void dfs_L_b7(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE(7u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>7u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>7u)&1u)?(w16^0x00000080u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>7u)&1u,0u);dfs_L_b8(_n,w15,_w160);}
if(_b10){u32 _w161=_w160^0x00000080u;_W1_EX_BASE(7u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>7u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>7u)&1u,1u);dfs_L_b8(_n,w15,_w161);}
}
LOCAL_NOINLINE void dfs_L_b6(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE(6u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=((w15>>6u)&1u)?(w15^0x00000040u):w15,_w160=((w16>>6u)&1u)?(w16^0x00800040u):w16;
if(_bok00){u32 _n=_W1_ADV00();dfs_L_b7(_n,_w150,_w160);}
if(_b01){u32 _n=_W1_ADV10();dfs_L_b7(_n,_w150^0x00000040u,_w160);}
if(_b10){u32 _n=_W1_ADV01();dfs_L_b7(_n,_w150,_w160^0x00800040u);}
if(_b11){u32 _n=_W1_ADV11();dfs_L_b7(_n,_w150^0x00000040u,_w160^0x00800040u);}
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
ALWAYS_INLINE void bool_eval_outer_r42(void){u32 A18=g_pp_A_top,E18=g_pp_E_top;u32 KW18L=g_pp_KW_topL,KW18R=g_pp_KW_topR,KW17L=g_pp_KW_m1L,KW17R=g_pp_KW_m1R;u32 K16R=g_pp_K_m2R,K15R=g_pp_KW_m3R,DW6P14=g_pp_DW_FP;
u32 S0_MA19=g_pp_S0_MA19,S0_DK=g_pp_S0_DK,S1_ME20=g_pp_S1_ME20,S1_ME19=g_pp_S1_ME19;u32 A17=g_in_A17|RING_APM|CG25_C0V;u32 AL16=g_in_db|CORE_A1_19,AR16=g_in_db|CORE_A2_19;u32 EL17=g_in_gb|(CORE_E1_20|CG25_C2V),ER17=g_in_gb|(CORE_E2_20|CG25_C2V);u32 EL16=g_in_hb|CORE_E1_19,ER16=g_in_hb;u32 ER15=g_in_ER15|CG25_C4V,EL15=bool_el15_from_er15(ER15);u32 AL15=g_in_AL15,AR15=AL15^B31_DK;u32 a18s=A18-bool_S0_64(A17);u32 xL16_15=AL16^AL15,xR16_15=xL16_15^(CORE_M_A19^B31_DK);
u32 x17_16L=A17^AL16,x17_16R=x17_16L^CORE_M_A19;u32 T1_18_L=a18s-((x17_16L&xL16_15)^AL16);u32 T1_18_R=a18s-((x17_16R&xR16_15)^AR16);u32 AL14=E18-T1_18_L,AR14=E18-T1_18_R;u32 s1e17L=bool_S1_64(EL17),s1e17R=s1e17L^S1_ME20;u32 e16_15L=EL16^EL15,e16_15R=e16_15L^(CORE_M_E19^0x80000200u);u32 EL14=T1_18_L-s1e17L-(EL15^(EL17&e16_15L))-KW18L;u32 ER14=T1_18_R-s1e17R-(ER15^(ER17&e16_15R))-KW18R;u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;u32 s0a16L=bool_S0_64(AL16),s0a16R=s0a16L^S0_MA19;
u32 T1_17_L=A17-(s0a16L+((xL16_15&xL15_14)^AL15));u32 T1_17_R=A17-(s0a16R+((xR16_15&xR15_14)^AR15));u32 AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;u32 s1e16L=bool_S1_64(EL16),s1e16R=s1e16L^S1_ME19;u32 EL13=T1_17_L-s1e16L-CH(EL16,EL15,EL14)-KW17L;u32 ER13=T1_17_R-s1e16R-CH(ER16,ER15,ER14)-KW17R;u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;u32 s0a15L=bool_S0_64(AL15),s0a15R=s0a15L^S0_DK;u32 T1_16_L=AL16-(s0a15L+((xL15_14&xL14_13)^AL14));u32 T1_16_R=AR16-(s0a15R+((xR15_14&xR14_13)^AR14));
u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;u32 T1_15_L=AL15-(bool_S0_64(AL14)+((xL14_13&xL13_12)^AL13));u32 T1_15_R=AR15-(bool_S0_64(AR14)+((xR14_13&xR13_12)^AR13));u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12));u32 T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));u32 AL10=EL14-T1_14_L,AR10=ER14-T1_14_R;
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;u32 T1_13_L=AL13-(bool_S0_64(AL12)+((xL12_11&xL11_10)^AL11));u32 T1_13_R=AR13-(bool_S0_64(AR12)+((xR12_11&xR11_10)^AR11));u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;u32 xL10_9=AL10^AL9,xR10_9=AR10^AR9;u32 T1_12_L=AL12-(bool_S0_64(AL11)+((xL11_10&xL10_9)^AL10));u32 T1_12_R=AR12-(bool_S0_64(AR11)+((xR11_10&xR10_9)^AR10));u32 s1_er15=bool_S1_64(ER15);u32 cEL12=T1_16_L-SHA256_K_16-bool_s1_el15_from_er15(s1_er15)-CH(EL15,EL14,EL13);
u32 cER12=T1_16_R-K16R-s1_er15-CH(ER15,ER14,ER13);u32 T1_10_Lb=AL10-bool_S0_64(AL9),T1_10_Rb=AR10-bool_S0_64(AR9);u32 CE10_Lb_nk=T1_14_L-bool_S1_64(EL13);u32 CE10_Rb_nk=T1_14_R-bool_S1_64(ER13);g_out_AL10=AL10;g_out_AR10=AR10;g_out_T1_14_L=T1_14_L;g_out_T1_14_R=T1_14_R;g_out_T1_13_L=T1_13_L;g_out_T1_13_R=T1_13_R;g_out_T1_10_Lb=T1_10_Lb;g_out_T1_10_Rb=T1_10_Rb;g_out_CE10_Lb=CE10_Lb_nk-SHA256_K_14;g_out_CE10_Rb=CE10_Rb_nk-SHA256_K_14;
g_p1_o.cEL12=cEL12;g_p1_o.cER12=cER12;g_p1_o.cAL8=cEL12-T1_12_L;g_p1_o.cAR8=cER12-T1_12_R;g_p1_o.EL11_cL=T1_15_L-SHA256_K_15-bool_S1_64(EL14)-(EL14&EL13);g_p1_o.EL11_cR=T1_15_R-K15R-bool_S1_64(ER14)-(ER14&ER13);g_p1_o.ne14L=~EL14;g_p1_o.ne14R=~ER14;g_p1_o.bA7L=bool_S0_64(AL10)+(AL10&AL9)-AL11;g_p1_o.bA7R=bool_S0_64(AR10)+(AR10&AR9)-AR11;g_p1_o.a109xL=xL10_9;g_p1_o.a109xR=xR10_9;g_p1_o.AL9=AL9;g_p1_o.AR9=AR9;g_p1_o.EL13=EL13;g_p1_o.ER13=ER13;
u32 _rh0=DW6P14-(CE10_Rb_nk-CE10_Lb_nk)+(T1_10_Rb-T1_10_Lb);g_p1_o.rhs15=_rh0;g_p1_el_b10=g_p1_o.EL11_cR;g_p1_el_b11=bool_add_b21(g_p1_o.EL11_cR,1u);g_p1_rh_b10=_rh0;g_p1_rh_b11=bool_add_b21(_rh0,1u);g_p1_el_b01_0=g_p1_el_b10;g_p1_el_b01_1=bool_add_b25(g_p1_el_b10,1u);g_p1_el_b01_2=g_p1_el_b11;g_p1_el_b01_3=bool_add_b25(g_p1_el_b11,1u);g_p1_rh_b01_0=g_p1_rh_b10;g_p1_rh_b01_1=bool_add_b25(g_p1_rh_b10,1u);g_p1_rh_b01_2=g_p1_rh_b11;g_p1_rh_b01_3=bool_add_b25(g_p1_rh_b11,1u);}LOCAL_NOINLINE void phase1_eval_outer(void){g_p1_b01=0u;bool_eval_outer_r42();dfs_L_b0(P1_CS_INIT_V3,0x404440b0u,0xcc770e99u);}
#define P1_SUB_STOP() (g_win_q_hi >= P1_SUB_CAP_Q_HI || g_win_p15_hi >= P1_SUB_CAP_P17_HI || \
g_win_p16_hi>=P1_SUB_CAP_P18_HI||g_win_ex1_hi>=P1_SUB_CAP_EX1_HI||\
g_win_eq17>=P1_SUB_CAP_EQ17||g_win_f13_p>=P1_SUB_CAP_F13_P||\
g_win_f13_ex>=P1_SUB_CAP_F13_EX||g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){g_p1_q_lo=1u;g_p1_p15_lo=1u;g_p1_p16_lo=1u;g_p1_ex1_lo=1u;g_win_q_hi=0ULL;g_win_p15_hi=0ULL;g_win_p16_hi=0ULL;g_win_ex1_hi=0ULL;g_win_eq17=0ULL;g_win_f13_p=0ULL;g_win_f13_ex=0ULL;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();g_p1_q_hi=0u;g_p1_p15_hi=0ULL;g_p1_p16_hi=0ULL;g_p1_ex1_hi=0ULL;bool_unpack_r42_outer_0();phase1_eval_outer();bool_unpack_r42_outer_1();phase1_eval_outer();bool_unpack_r42_outer_2();phase1_eval_outer();bool_unpack_r42_outer_3();phase1_eval_outer();bool_unpack_r42_outer_4();phase1_eval_outer();bool_unpack_r42_outer_5();phase1_eval_outer();bool_unpack_r42_outer_6();phase1_eval_outer();bool_unpack_r42_outer_7();phase1_eval_outer();
bool_unpack_r42_outer_8();phase1_eval_outer();g_win_q_hi+=(u64)g_p1_q_hi;g_win_p15_hi+=g_p1_p15_hi;g_win_p16_hi+=g_p1_p16_hi;g_win_ex1_hi+=g_p1_ex1_hi;}}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){g_p1_n_f14=0ULL;g_p1_win_done=0u;g_win_rch_hi=0ULL;g_win_rch_lo=0ULL;g_win_n_eq12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r8=0ULL;g_win_n_f7=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){
if(g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)break;
phase1_run_subwindow();}return g_p1_win_done;}LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
(void)phase1_run_window();lo++;
if(lo==0ULL)hi++;
}return(g_ncores>0u)?1u:0u;}LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y);
ALWAYS_INLINE u32 bool_add_const32_k(u32 x,u32 K){return x+K;}ALWAYS_INLINE u32 bool_s1_54(u32 x){return s1(x);}ALWAYS_INLINE u32 bool_s0_61(u32 x){return s0(x);}
ALWAYS_INLINE u32 bool_ctz64(u64 x){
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
/* Exact width-matched Dadda popcnt255: FA=247, HA=0, XOR=0, EXACT_GATES=1235 (info-theoretic min!). */
ALWAYS_INLINE u32 bool_popcnt255_dadda(u64 v0,u64 v1,u64 v2,u64 v3){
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
u32 s240,c240,s241,c241,s242,c242,s243,c243,s244,c244,s245,c245,s246,c246;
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
_D_FA(((v3>>60u)&1u),((v3>>61u)&1u),((v3>>62u)&1u),s84,c84);_D_FA(s0,s1,s2,s85,c85);_D_FA(s3,s4,s5,s86,c86);_D_FA(s6,s7,s8,s87,c87);
_D_FA(s9,s10,s11,s88,c88);_D_FA(s12,s13,s14,s89,c89);_D_FA(s15,s16,s17,s90,c90);_D_FA(s18,s19,s20,s91,c91);
_D_FA(s21,s22,s23,s92,c92);_D_FA(s24,s25,s26,s93,c93);_D_FA(s27,s28,s29,s94,c94);_D_FA(s30,s31,s32,s95,c95);
_D_FA(s33,s34,s35,s96,c96);_D_FA(s36,s37,s38,s97,c97);_D_FA(s39,s40,s41,s98,c98);_D_FA(s42,s43,s44,s99,c99);
_D_FA(s45,s46,s47,s100,c100);_D_FA(s48,s49,s50,s101,c101);_D_FA(s51,s52,s53,s102,c102);_D_FA(s54,s55,s56,s103,c103);
_D_FA(s57,s58,s59,s104,c104);_D_FA(s60,s61,s62,s105,c105);_D_FA(s63,s64,s65,s106,c106);_D_FA(s66,s67,s68,s107,c107);
_D_FA(s69,s70,s71,s108,c108);_D_FA(s72,s73,s74,s109,c109);_D_FA(s75,s76,s77,s110,c110);_D_FA(s78,s79,s80,s111,c111);
_D_FA(s81,s82,s83,s112,c112);_D_FA(s84,s85,s86,s113,c113);_D_FA(s87,s88,s89,s114,c114);_D_FA(s90,s91,s92,s115,c115);
_D_FA(s93,s94,s95,s116,c116);_D_FA(s96,s97,s98,s117,c117);_D_FA(s99,s100,s101,s118,c118);_D_FA(s102,s103,s104,s119,c119);
_D_FA(s105,s106,s107,s120,c120);_D_FA(s108,s109,s110,s121,c121);_D_FA(s111,s112,s113,s122,c122);_D_FA(s114,s115,s116,s123,c123);
_D_FA(s117,s118,s119,s124,c124);_D_FA(s120,s121,s122,s125,c125);_D_FA(s123,s124,s125,s126,c126);_D_FA(c0,c1,c2,s127,c127);
_D_FA(c3,c4,c5,s128,c128);_D_FA(c6,c7,c8,s129,c129);_D_FA(c9,c10,c11,s130,c130);_D_FA(c12,c13,c14,s131,c131);
_D_FA(c15,c16,c17,s132,c132);_D_FA(c18,c19,c20,s133,c133);_D_FA(c21,c22,c23,s134,c134);_D_FA(c24,c25,c26,s135,c135);
_D_FA(c27,c28,c29,s136,c136);_D_FA(c30,c31,c32,s137,c137);_D_FA(c33,c34,c35,s138,c138);_D_FA(c36,c37,c38,s139,c139);
_D_FA(c39,c40,c41,s140,c140);_D_FA(c42,c43,c44,s141,c141);_D_FA(c45,c46,c47,s142,c142);_D_FA(c48,c49,c50,s143,c143);
_D_FA(c51,c52,c53,s144,c144);_D_FA(c54,c55,c56,s145,c145);_D_FA(c57,c58,c59,s146,c146);_D_FA(c60,c61,c62,s147,c147);
_D_FA(c63,c64,c65,s148,c148);_D_FA(c66,c67,c68,s149,c149);_D_FA(c69,c70,c71,s150,c150);_D_FA(c72,c73,c74,s151,c151);
_D_FA(c75,c76,c77,s152,c152);_D_FA(c78,c79,c80,s153,c153);_D_FA(c81,c82,c83,s154,c154);_D_FA(c84,c85,c86,s155,c155);
_D_FA(c87,c88,c89,s156,c156);_D_FA(c90,c91,c92,s157,c157);_D_FA(c93,c94,c95,s158,c158);_D_FA(c96,c97,c98,s159,c159);
_D_FA(c99,c100,c101,s160,c160);_D_FA(c102,c103,c104,s161,c161);_D_FA(c105,c106,c107,s162,c162);_D_FA(c108,c109,c110,s163,c163);
_D_FA(c111,c112,c113,s164,c164);_D_FA(c114,c115,c116,s165,c165);_D_FA(c117,c118,c119,s166,c166);_D_FA(c120,c121,c122,s167,c167);
_D_FA(c123,c124,c125,s168,c168);_D_FA(c126,s127,s128,s169,c169);_D_FA(s129,s130,s131,s170,c170);_D_FA(s132,s133,s134,s171,c171);
_D_FA(s135,s136,s137,s172,c172);_D_FA(s138,s139,s140,s173,c173);_D_FA(s141,s142,s143,s174,c174);_D_FA(s144,s145,s146,s175,c175);
_D_FA(s147,s148,s149,s176,c176);_D_FA(s150,s151,s152,s177,c177);_D_FA(s153,s154,s155,s178,c178);_D_FA(s156,s157,s158,s179,c179);
_D_FA(s159,s160,s161,s180,c180);_D_FA(s162,s163,s164,s181,c181);_D_FA(s165,s166,s167,s182,c182);_D_FA(s168,s169,s170,s183,c183);
_D_FA(s171,s172,s173,s184,c184);_D_FA(s174,s175,s176,s185,c185);_D_FA(s177,s178,s179,s186,c186);_D_FA(s180,s181,s182,s187,c187);
_D_FA(s183,s184,s185,s188,c188);_D_FA(s186,s187,s188,s189,c189);_D_FA(c127,c128,c129,s190,c190);_D_FA(c130,c131,c132,s191,c191);
_D_FA(c133,c134,c135,s192,c192);_D_FA(c136,c137,c138,s193,c193);_D_FA(c139,c140,c141,s194,c194);_D_FA(c142,c143,c144,s195,c195);
_D_FA(c145,c146,c147,s196,c196);_D_FA(c148,c149,c150,s197,c197);_D_FA(c151,c152,c153,s198,c198);_D_FA(c154,c155,c156,s199,c199);
_D_FA(c157,c158,c159,s200,c200);_D_FA(c160,c161,c162,s201,c201);_D_FA(c163,c164,c165,s202,c202);_D_FA(c166,c167,c168,s203,c203);
_D_FA(c169,c170,c171,s204,c204);_D_FA(c172,c173,c174,s205,c205);_D_FA(c175,c176,c177,s206,c206);_D_FA(c178,c179,c180,s207,c207);
_D_FA(c181,c182,c183,s208,c208);_D_FA(c184,c185,c186,s209,c209);_D_FA(c187,c188,c189,s210,c210);_D_FA(s190,s191,s192,s211,c211);
_D_FA(s193,s194,s195,s212,c212);_D_FA(s196,s197,s198,s213,c213);_D_FA(s199,s200,s201,s214,c214);_D_FA(s202,s203,s204,s215,c215);
_D_FA(s205,s206,s207,s216,c216);_D_FA(s208,s209,s210,s217,c217);_D_FA(s211,s212,s213,s218,c218);_D_FA(s214,s215,s216,s219,c219);
_D_FA(s217,s218,s219,s220,c220);_D_FA(c190,c191,c192,s221,c221);_D_FA(c193,c194,c195,s222,c222);_D_FA(c196,c197,c198,s223,c223);
_D_FA(c199,c200,c201,s224,c224);_D_FA(c202,c203,c204,s225,c225);_D_FA(c205,c206,c207,s226,c226);_D_FA(c208,c209,c210,s227,c227);
_D_FA(c211,c212,c213,s228,c228);_D_FA(c214,c215,c216,s229,c229);_D_FA(c217,c218,c219,s230,c230);_D_FA(c220,s221,s222,s231,c231);
_D_FA(s223,s224,s225,s232,c232);_D_FA(s226,s227,s228,s233,c233);_D_FA(s229,s230,s231,s234,c234);_D_FA(s232,s233,s234,s235,c235);
_D_FA(c221,c222,c223,s236,c236);_D_FA(c224,c225,c226,s237,c237);_D_FA(c227,c228,c229,s238,c238);_D_FA(c230,c231,c232,s239,c239);
_D_FA(c233,c234,c235,s240,c240);_D_FA(s236,s237,s238,s241,c241);_D_FA(s239,s240,s241,s242,c242);_D_FA(c236,c237,c238,s243,c243);
_D_FA(c239,c240,c241,s244,c244);_D_FA(c242,s243,s244,s245,c245);_D_FA(c243,c244,c245,s246,c246);
return ((s126)<<0u)|((s189)<<1u)|((s220)<<2u)|((s235)<<3u)|((s242)<<4u)|((s245)<<5u)|((s246)<<6u)|((c246)<<7u);}
#undef _D_FA
#undef _D_HA

ALWAYS_INLINE u32 bool_add_u8_cmp_s1(u64*acc,u32 cnt){u64 v=(*acc+(u64)cnt)&0x3ffffffffffULL;*acc=v;return(u32)(v<R42_CAP_S1_MACRO);}
ALWAYS_INLINE u32 bool_add_u8_cmp_s2(u64*acc,u32 cnt){u64 v=(*acc+(u64)cnt)&0x1ffffffffffULL;*acc=v;return(u32)(v<R42_CAP_S2_MACRO);}
ALWAYS_INLINE u32 bool_add_u8_cmp_s3(u64*acc,u32 cnt){u64 v=(*acc+(u64)cnt)&0x3fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S3_MACRO);}
ALWAYS_INLINE u32 bool_inc_cmp_s4a(u64*acc){u64 v=(*acc+1ULL)&0x3fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4A_MACRO);}
ALWAYS_INLINE u32 bool_inc_cmp_s4b(u64*acc){u64 v=(*acc+1ULL)&0x1fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4B_MACRO);}
ALWAYS_INLINE u32 bool_inc_cmp_s4c(u64*acc){u64 v=(*acc+1ULL)&0x3ffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4C_MACRO);}

/* S0 nomB+alt: EXACT 88 gates (AND=36, OR=10, XOR=42; NOT free; mb dropped). */
ALWAYS_INLINE u32 bool_f6_s0_v2(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32*sg_c4,u32*co0,u32*co1,u32*sg4,u32*mj4,u32*nc4){
u32 sg_lo=(a42&0xfu)+(cg&0xfu),sc4=(sg_lo>>4u)&1u;
u32 s4b=((a42>>4u)&1u)^((cg>>4u)&1u)^sc4;
u32 mj=(mx&a3)&0x1fu,m4b=(mj>>4u)&1u;
u32 nc_lo=(ncb^(cx&sg_lo))&0xfu,n4b=((ncb>>4u)^((cx>>4u)&s4b))&1u;
u32 w_lo=(c6e&0xfu)+(nb42&0xfu)+(mj&0xfu)+nc_lo;
u32 w4b=((c6e>>4u)&1u)^((nb42>>4u)&1u)^m4b^n4b^((w_lo>>4u)&1u);
*sg_c4=sc4;*co0=(w_lo>>4u)&1u;*co1=(w_lo>>5u)&1u;*sg4=s4b;*mj4=m4b;*nc4=n4b;
return(w4b^1u)&1u;}
/* S1 nomB: EXACT 85 gates. */
ALWAYS_INLINE u32 bool_f6_s1_v2(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 sg_c4,u32 co0,u32 co1,u32 mj4,u32 nc4,u32*cs_out,u32*w5_out){
u32 sg=((a42>>4u)&0xfu)+((cg>>4u)&0xfu)+sg_c4;
u32 mj=mj4|((((mx>>5u)&(a3>>5u))&0x7u)<<1u);
u32 nc=nc4|((((ncb>>5u)^((cx>>5u)&(sg>>1u)))&0x7u)<<1u);
u32 w=((c6e>>4u)&0xfu)+((nb42>>4u)&0xfu)+mj+nc+co0+(co1<<1u);
*cs_out=(sg>>4u)|((w>>4u)<<1u);*w5_out=(w>>1u)&1u;
return(((w>>3u)&1u)^1u)&1u;}
/* S2=101g, S3=73g, S4a=142g, S4b=95g, S4c=156g (exact nomB CSE, zero arrays/loops). */
ALWAYS_INLINE u32 bool_f6_s2_v2(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w5,u32 b1,u32*cs_out,u32*v_out,u32*q_out,u32*w10_out){
u32 sg=((a42>>8u)&0xfu)+((cg>>8u)&0xfu)+(cs&1u);
u32 mj=((mx>>8u)&(a3>>8u))&0xfu,nc=((ncb>>8u)^((cx>>8u)&sg))&0xfu;
u32 w=((c6e>>8u)&0xfu)+((nb42>>8u)&0xfu)+mj+nc+(cs>>1u);
u32 v=w&1u,q=(w>>1u)&1u,w11=(w>>3u)&1u;
*cs_out=(sg>>4u)|((w>>4u)<<1u);*v_out=v;*q_out=q;*w10_out=(w>>2u)&1u;
return((w5^w11)^1u)&(v|q)&((w5^1u)|v)&((v^1u)|((w5^q^b1)^1u));}
ALWAYS_INLINE u32 bool_f6_s3_v2(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 v,u32 q,u32 b0,u32*cs_out,u32*w12_out){
u32 sg=((a42>>12u)&0x7u)+((cg>>12u)&0x7u)+(cs&1u);
u32 mj=((mx>>12u)&(a3>>12u))&0x7u,nc=((ncb>>12u)^((cx>>12u)&sg))&0x7u;
u32 w=((c6e>>12u)&0x7u)+((nb42>>12u)&0x7u)+mj+nc+(cs>>1u);
u32 w13=(w>>1u)&1u,w14=(w>>2u)&1u;
*cs_out=(sg>>3u)|((w>>3u)<<1u);*w12_out=w&1u;
return(w14^1u)&((v^1u)|(w13^q^b0));}
ALWAYS_INLINE u32 bool_f6_s4a_v2(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w5,u32*cs_out,u32*w15_out){
u32 sg=((a42>>15u)&0x3fu)+((cg>>15u)&0x3fu)+(cs&1u);
u32 mj=((mx>>15u)&(a3>>15u))&0x3fu,nc=((ncb>>15u)^((cx>>15u)&sg))&0x3fu;
u32 w=((c6e>>15u)&0x3fu)+((nb42>>15u)&0x3fu)+mj+nc+(cs>>1u);
u32 w15b=w&1u;
*cs_out=(sg>>6u)|((w>>6u)<<1u);*w15_out=w15b;
return(((w>>3u)&1u)^1u)&(((w>>4u)&1u)^1u)&(((w>>5u)&1u)^1u)&((w5&(w15b^1u))^1u);}
ALWAYS_INLINE u32 bool_f6_s4b_v2(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w12,u32*cs_out){
u32 sg=((a42>>21u)&0xfu)+((cg>>21u)&0xfu)+(cs&1u);
u32 mj=((mx>>21u)&(a3>>21u))&0xfu,nc=((ncb>>21u)^((cx>>21u)&sg))&0xfu;
u32 w=((c6e>>21u)&0xfu)+((nb42>>21u)&0xfu)+mj+nc+(cs>>1u);
*cs_out=(sg>>4u)|((w>>4u)<<1u);
return(((w>>1u)&1u)^1u)&(((w>>3u)&1u)^1u)&((w12^((w>>2u)&1u))^1u);}
ALWAYS_INLINE u32 bool_f6_s4c_v2(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w5,u32 w10,u32 w15b,u32 b1){
u32 sg=(a42>>25u)+(cg>>25u)+(cs&1u);
u32 mj=(mx>>25u)&(a3>>25u),nc=(ncb>>25u)^((cx>>25u)&sg);
u32 w=(c6e>>25u)+(nb42>>25u)+mj+nc+(cs>>1u);
u32 bad=((w>>5u)&1u)|(w5^((w>>1u)&1u)^1u)|(w10^((w&1u)^1u))|(w10^((w>>4u)&1u)^1u)|(((w>>2u)&1u)^((w>>4u)&1u)^((w>>6u)&1u)^1u)|((w15b^1u)&((((w>>6u)&1u)^b1)^1u));
return(bad&1u)^1u;}
LOCAL_NOINLINE u32 confirm_full_r42(blk16_t b0,state8_t cv1,blk16_t ml,u32 w16_core,u32 ci){
  if(g_macro_n_w16>=R42_CAP_W16_MACRO)return 0u;
  g_macro_n_w16++;
  u32 s6_0=g_c_S6_0[ci],s6_1=g_c_S6_1[ci],s6_2=g_c_S6_2[ci],s6_3=g_c_S6_3[ci];
  u32 s6_4=g_c_S6_4[ci],s6_5=g_c_S6_5[ci],s6_6=g_c_S6_6[ci],s6_7=g_c_S6_7[ci];
  u32 a9=s6_0,a8=s6_1,a7=s6_2,a6=s6_3;
  u32 a5=s6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=s6_5-a8+S0(a7)+MAJ(a7,a6,a5);
  u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  blk16_t mr;for(u32 i=0u;i<6u;i++)mr.w[i]=ml.w[i];
  u32 d_w6=s6_7+CH(s6_4,s6_5,s6_6)-sh-CH(s6_4,s6_5,sg),d_w7=s6_6-sg;
  u32 w6p=g_c_WL_6[ci]+d_w6,w7p=g_c_WL_7[ci]+d_w7;
  u32 b0_c=(u32)((g_p2_b0[ci>>6u]>>(ci&63u))&1ULL),b1_c=(u32)((g_p2_b1[ci>>6u]>>(ci&63u))&1ULL);
  u32 sgn_c=(u32)((g_p2_dw7s[ci>>6u]>>(ci&63u))&1ULL);
  u32 dw7_core=sgn_c?g_pp_dw7_p1:g_pp_dw7_p0;
  u32 db_c=(b1_c<<21u)|(b0_c<<25u),d15_c=R42_DW15-db_c,d6_c=R42_DW6+db_c;
  if(ds0_add(w6p,d6_c)!=R42_NEG_DW14)return 0u;
  if(ds0_add(w7p,dw7_core)!=R42_T7_WT1)return 0u;
  ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p+dw7_core;
  ml.w[8]=g_c_WL_8[ci];mr.w[8]=g_c_WR_8[ci];ml.w[9]=g_c_WL_9[ci];mr.w[9]=g_c_WR_9[ci];
  ml.w[10]=g_c_WL_10[ci];mr.w[10]=g_c_WR_10[ci];
  u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);
  ml.w[11]=g_c_WL_11[ci];mr.w[11]=ml.w[11]+dw11_k;
  ml.w[12]=g_c_WL_12[ci];mr.w[12]=ml.w[12]+R42_DW12;
  u32 d13_id=(u32)g_c_D13_ID[ci],d13_v=g_pp_d13[d13_id];
  ml.w[13]=g_c_WL_13[ci];mr.w[13]=ml.w[13]+d13_v;
  ml.w[14]=g_c_WL_14[ci];mr.w[14]=ml.w[14]+R42_DW14;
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
  u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
  blk16_t ml;
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 w16=s1(g_c_WL_14[ci])+g_c_WL_9[ci]+s0(ml.w[1])+ml.w[0],w16_core=g_c_W16[ci];
  if(w16!=w16_core)return 0u;
  return confirm_full_r42(b0,cv1,ml,w16_core,ci);}
LOCAL_NOINLINE u32 check_w7_hit_r42(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,u32 e42,u32 f42,u32 g42,u32 h42,u32 ci){
  if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){
    g_macro_n_w7++;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);
    u32 w7p=g_c_C7B[ci]-a42,sgn=(u32)((g_p2_dw7s[ci>>6u]>>(ci&63u))&1ULL),dw7=sgn?g_pp_dw7_p1:g_pp_dw7_p0;
    if(ds0_add(w7p,dw7)==R42_T7_WT1&&g_macro_n_w7p<R42_CAP_W7P_MACRO){
      g_macro_n_w7p++;
      u32 a3=bool_add_const32_k(a42,SHA256_IV_0),sg_f=a42+g_c_CGIV[ci],maj_f=g_c_M54X[ci]&a3;
      u32 ch_f=(~g_c_CH54B[ci])^(g_c_CH54X[ci]&sg_f);
      u32 b0_w=(u32)((g_p2_b0[ci>>6u]>>(ci&63u))&1ULL),b1_w=(u32)((g_p2_b1[ci>>6u]>>(ci&63u))&1ULL);
      u32 fv_w=0x415c0080u^(b0_w<<24u)^(b1_w<<20u);
      u32 w6p=(g_c_C6B[ci]-2u+fv_w)-b42+maj_f-ch_f,d6_w=R42_DW6+((b1_w<<21u)|(b0_w<<25u));
      if(ds0_add(w6p,d6_w)==R42_NEG_DW14&&g_macro_n_f67<R42_CAP_F67_MACRO){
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
  const u64 lv0=g_p2_live[0],lv1=g_p2_live[1],lv2=g_p2_live[2],lv3=g_p2_live[3];
  const u64 b0m0=g_p2_b0[0],b0m1=g_p2_b0[1],b0m2=g_p2_b0[2],b0m3=g_p2_b0[3];
  const u64 b1m0=g_p2_b1[0],b1m1=g_p2_b1[1],b1m2=g_p2_b1[2],b1m3=g_p2_b1[3];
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
    u32 w22=cvi;R42_RND_MAJ_K(w22,SHA256_K_22);
    u32 w23=bool_s1_54(w21);R42_RND_MAJ_K(w23,SHA256_K_23);
    u32 w24=bool_s1_54(w22)+w17;R42_RND_MAJ_K(w24,SHA256_K_24);
    u32 w25=bool_s1_54(w23);R42_RND_MAJ_K(w25,SHA256_K_25);
    u32 w26=bool_s1_54(w24)+w19;R42_RND_MAJ_K(w26,SHA256_K_26);
    u32 w27=bool_s1_54(w25)+c27;R42_RND_MAJ_K(w27,SHA256_K_27);
    u32 w28=bool_s1_54(w26)+w21;R42_RND_MAJ_K(w28,SHA256_K_28);
    u32 w29=bool_s1_54(w27)+w22+w14_b0;R42_RND_MAJ_K(w29,SHA256_K_29);
    u32 w30=bool_s1_54(w28)+w23+w15;R42_RND_MAJ_K(w30,SHA256_K_30);
    u32 w31=bool_s1_54(w29)+w24;R42_RND_MAJ_K(w31,SHA256_K_31);
    u32 w32=bool_s1_54(w30)+w25+w17;R42_RND_MAJ_K(w32,SHA256_K_32);
    u32 w33=bool_s1_54(w31)+w26;R42_RND_MAJ_K(w33,SHA256_K_33);
    u32 w34=bool_s1_54(w32)+w27+w19;R42_RND_MAJ_K(w34,SHA256_K_34);
    u32 w35=bool_s1_54(w33)+w28;R42_RND_MAJ_K(w35,SHA256_K_35);
    u32 w36=bool_s1_54(w34)+w29+w21;R42_RND_MAJ_K(w36,SHA256_K_36);
    u32 w37=bool_s1_54(w35)+w30+w22;R42_RND_MAJ_K(w37,SHA256_K_37);
    u32 w38=bool_s1_54(w36)+w31+w23;R42_RND_MAJ_K(w38,SHA256_K_38);
    u32 w39=bool_s1_54(w37)+w32+w24;R42_RND_MAJ_K(w39,SHA256_K_39);
    u32 w40=bool_s1_54(w38)+w33+w25;R42_RND_MAJ_K(w40,SHA256_K_40);
    u32 w41=bool_s1_54(w39)+w34+w26;R42_RND_MAJ_K(w41,SHA256_K_41);
    u32 a3=bool_add_const32_k(a,SHA256_IV_0),nb42=~b;
    u64 p0_0=0ULL,p0_1=0ULL,p0_2=0ULL,p0_3=0ULL,p1_0=0ULL,p1_1=0ULL,p1_2=0ULL,p1_3=0ULL;
    u64 hit_0=0ULL,hit_1=0ULL,hit_2=0ULL,hit_3=0ULL;
    u32 n3_loc=0u;
#define _STG(ch,i,sh,pm0,pm1,h0) do{ \
  u32 _sc4=0u,_co0=0u,_co1=0u,_sg4=0u,_mj4=0u,_nc4=0u,_c6e=g_c_C6B[i]; \
  u32 _p0=bool_f6_s0_v2(a3,nb42,a,g_c_CGIV[i],g_c_M54X[i],g_c_CH54B[i],g_c_CH54X[i],_c6e,&_sc4,&_co0,&_co1,&_sg4,&_mj4,&_nc4); \
  if(_p0&(u32)((lv##ch>>(sh))&1ULL)){ \
    (pm0)|=(1ULL<<(sh));u32 _cs1=0u,_w5=0u; \
    u32 _p1=bool_f6_s1_v2(a3,nb42,a,g_c_CGIV[i],g_c_M54X[i],g_c_CH54B[i],g_c_CH54X[i],_c6e,_sc4,_co0,_co1,_mj4,_nc4,&_cs1,&_w5); \
    if(_p1){ \
      (pm1)|=(1ULL<<(sh));u32 _cs2=0u,_v=0u,_q=0u,_w10=0u,_b1=(u32)((b1m##ch>>(sh))&1ULL); \
      u32 _p2=bool_f6_s2_v2(a3,nb42,a,g_c_CGIV[i],g_c_M54X[i],g_c_CH54B[i],g_c_CH54X[i],_c6e,_cs1,_w5,_b1,&_cs2,&_v,&_q,&_w10); \
      if(_p2){ \
        u32 _cs3=0u,_w12=0u,_b0=(u32)((b0m##ch>>(sh))&1ULL); \
        u32 _p3=bool_f6_s3_v2(a3,nb42,a,g_c_CGIV[i],g_c_M54X[i],g_c_CH54B[i],g_c_CH54X[i],_c6e,_cs2,_v,_q,_b0,&_cs3,&_w12); \
        if(_p3){n3_loc=(n3_loc+1u)&0xffu; \
          if(bool_inc_cmp_s4a(&g_macro_n_s4a)){ \
            u32 _cs4a=0u,_w15b=0u; \
            if(bool_f6_s4a_v2(a3,nb42,a,g_c_CGIV[i],g_c_M54X[i],g_c_CH54B[i],g_c_CH54X[i],_c6e,_cs3,_w5,&_cs4a,&_w15b)&&bool_inc_cmp_s4b(&g_macro_n_s4b)){ \
              u32 _cs4b=0u; \
              if(bool_f6_s4b_v2(a3,nb42,a,g_c_CGIV[i],g_c_M54X[i],g_c_CH54B[i],g_c_CH54X[i],_c6e,_cs4a,_w12,&_cs4b)&&bool_inc_cmp_s4c(&g_macro_n_s4c)){ \
                if(bool_f6_s4c_v2(a3,nb42,a,g_c_CGIV[i],g_c_M54X[i],g_c_CH54B[i],g_c_CH54X[i],_c6e,_cs4b,_w5,_w10,_w15b,_b1)){(h0)|=(1ULL<<(sh));}}}}}}}}}while(0)
#define _STG8(ch,base,s0,pm0,pm1,h0) _STG(ch,base,s0,pm0,pm1,h0);_STG(ch,(base)+1u,(s0)+1u,pm0,pm1,h0);_STG(ch,(base)+2u,(s0)+2u,pm0,pm1,h0);_STG(ch,(base)+3u,(s0)+3u,pm0,pm1,h0);_STG(ch,(base)+4u,(s0)+4u,pm0,pm1,h0);_STG(ch,(base)+5u,(s0)+5u,pm0,pm1,h0);_STG(ch,(base)+6u,(s0)+6u,pm0,pm1,h0);_STG(ch,(base)+7u,(s0)+7u,pm0,pm1,h0)
#define _STG32(ch,base,s0,pm0,pm1,h0) _STG8(ch,base,s0,pm0,pm1,h0);_STG8(ch,(base)+8u,(s0)+8u,pm0,pm1,h0);_STG8(ch,(base)+16u,(s0)+16u,pm0,pm1,h0);_STG8(ch,(base)+24u,(s0)+24u,pm0,pm1,h0)
    _STG32(0,0u,0u,p0_0,p1_0,hit_0);_STG32(0,32u,32u,p0_0,p1_0,hit_0);
    _STG32(1,64u,0u,p0_1,p1_1,hit_1);_STG32(1,96u,32u,p0_1,p1_1,hit_1);
    _STG32(2,128u,0u,p0_2,p1_2,hit_2);_STG32(2,160u,32u,p0_2,p1_2,hit_2);
    _STG32(3,192u,0u,p0_3,p1_3,hit_3);
    _STG8(3,224u,32u,p0_3,p1_3,hit_3);_STG8(3,232u,40u,p0_3,p1_3,hit_3);_STG8(3,240u,48u,p0_3,p1_3,hit_3);
    _STG(3,248u,56u,p0_3,p1_3,hit_3);_STG(3,249u,57u,p0_3,p1_3,hit_3);_STG(3,250u,58u,p0_3,p1_3,hit_3);
    _STG(3,251u,59u,p0_3,p1_3,hit_3);_STG(3,252u,60u,p0_3,p1_3,hit_3);_STG(3,253u,61u,p0_3,p1_3,hit_3);_STG(3,254u,62u,p0_3,p1_3,hit_3);
#undef _STG32
#undef _STG8
#undef _STG
    u32 _s1_ok=bool_add_u8_cmp_s1(&g_macro_n_s1,bool_popcnt255_dadda(p0_0,p0_1,p0_2,p0_3));
    u32 _s2_ok=bool_add_u8_cmp_s2(&g_macro_n_s2,bool_popcnt255_dadda(p1_0,p1_1,p1_2,p1_3));
    u32 _s3_ok=bool_add_u8_cmp_s3(&g_macro_n_s3,n3_loc);
    if(!(_s1_ok&_s2_ok&_s3_ok))return 0u;
    if((hit_0|hit_1|hit_2|hit_3)!=0ULL&&g_macro_w7_open){
      if(hit_0){u64 m=hit_0;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a,b,c,d,e,f,g,h,sh))return 1u;}while(m&&g_macro_w7_open);}
      if(hit_1&&g_macro_w7_open){u64 m=hit_1;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a,b,c,d,e,f,g,h,64u+sh))return 1u;}while(m&&g_macro_w7_open);}
      if(hit_2&&g_macro_w7_open){u64 m=hit_2;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a,b,c,d,e,f,g,h,128u+sh))return 1u;}while(m&&g_macro_w7_open);}
      if(hit_3&&g_macro_w7_open){u64 m=hit_3;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a,b,c,d,e,f,g,h,192u+sh))return 1u;}while(m&&g_macro_w7_open);}}
    w15_cur++;a16_cur++;e16_cur++;
  }while(++cvi!=0u);
  return 0u;}
LOCAL_NOINLINE u32 phase2_online_r42(void){
turboshake128_block_1344();g_p2_b0_c0=(u32)g_ts_0;g_p2_b0_c1=(u32)(g_ts_0>>32u);g_p2_b0_c2=(u32)g_ts_1;
const u64 lim_hi=R42_G_MACRO_HI,lim_lo=R42_G_MACRO_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
for(u32 wi=0u;wi<4u;wi++){g_p2_live[wi]=0ULL;g_p2_b0[wi]=0ULL;g_p2_b1[wi]=0ULL;}
for(u32 ci=0u;ci<g_ncores;ci++){u32 b01=(u32)g_c_B01[ci],kw=ci>>6u,sh=ci&63u;g_p2_live[kw]|=1ULL<<sh;if(b01&1u)g_p2_b0[kw]|=1ULL<<sh;if(b01&2u)g_p2_b1[kw]|=1ULL<<sh;}
g_macro_n_w7=0u;g_macro_n_w7p=0u;g_macro_n_f67=0u;g_macro_n_w16=0u;g_macro_n_g1=0u;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);
g_macro_n_s1=0ULL;g_macro_n_s2=0ULL;g_macro_n_s3=0ULL;g_macro_n_s4a=0ULL;g_macro_n_s4b=0ULL;g_macro_n_s4c=0ULL;

for(u32 kw=0u;kw<R42_K_MACRO;kw++){if(run_window_r42())return 1u;}
lo++;if(lo==0ULL)hi++;}return 0u;}
u32 r42_s7f_v3_m255_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_attack_params();turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);g_ncores=0u;g_r42_found=0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();}
```

#### Table 2.3C (pl7b): Packed `g_c_*` / `g_p2_*` Element -> Aligned 256-Bit-Word Mapping, Lane Select and Merge Rows
*(All arrays below are `__attribute__((aligned(32)))` (L643-L681, L731), so each starts on a 32 B aligned 256-bit word; the index `ci` satisfies `ci < g_ncores <= R42_MAX_CORES = 255` (L561, L1013, L1015, L1905), hence `ci <= 254` and every word index is in range. A packed element access is one aligned-word access at the `w256` cap of the array's word count PLUS one lane select (read) or lane select + mask-merge (write), costed with the proof's own `pack_{rd,wr}` MUX2 conventions of Table 2.3 (`pack_rd_u32` = 7 MUX2 x 32 b x 3 g + 32 = 704, `pack_wr_u32` = 704 + 512 = 1216); the 64-bit variant is 3 MUX2 x 64 b x 3 g + 32 = 608 / 1120 and the 8-bit variant 31 MUX2 x 8 b x 3 g + 32 = 776 / 1288.; **pl7e (ruling 518f62cf): a bit access `(g_p2_x[ci>>6]>>(ci&63))&1` is the lane select above PLUS a 64:1 bit multiplexer on `ci&63` (63 MUX2 x 1 b x 3 g = 189 g), and a bit update `g_p2_x[ci>>6] |= / &= ~ (1ULL<<(ci&63))` is the lane select / merge above PLUS the one-hot mask `1ULL<<(ci&63)` (6-bit decoder to 64 lines: 6 NOT + 4+8+16+32+64 AND2 = 130 g) PLUS the per-bit set/clear MUX2 on the selected lane (64 b x 3 g = 192 g) and, in Phase 1, the constant compare `dW7==g_pp_dw7_p1` (31 AND2 + 32 NOT = 63 g); the `sgn ? g_pp_dw7_p1 : g_pp_dw7_p0` select between two constants is 1 NOT (every bit is a constant, `sgn` or `NOT sgn`). Variable shifts with a loop-unrolled constant `sh` (the `_STG` macro of `run_window_r42`, L1857-L1884) are wiring and cost nothing; the whole-word loads at L1803-L1805 use constant lane indices.**)*
|Array(s)|Type / size|Aligned 256-bit words|Element -> (word, lane)|Index bound|Word-access rows|Lane gates per access (read / write)|
|---|---|---:|---|---|---|---|
|36 x `g_c_{C7B,C6B,CGIV,M54X,CH54B,CH54X,S6_0..7,WL_6..15,W16,WR_8..10,L17_0..7}`|`u32[256]`, 1,024 B|`32` (`ab=5`)|word `ci>>3`, lane `ci&7`|`ci<=254`|P1 `p1_mem_r256_ab5`, `p1_mem_w256_ab5`; P2 `p2_mem_r256_ab5`|`704` / `1216`|
|`g_c_KEY`|`u64[256]`, 2,048 B|`64` (`ab=6`)|word `ci>>2`, lane `ci&3` (duplicate scan `di<g_ncores`, L1015-L1017)|`di,ci<=254`|P1 `p1_mem_r256_ab6`, `p1_mem_w256_ab6`|`608` / `1120`|
|`g_c_B01`, `g_c_D13_ID`|`u8[256]`, 256 B|`8` (`ab=3`)|word `ci>>5`, lane `ci&31`|`ci<=254`|P1 `p1_mem_w256_ab3`; P2 `p2_mem_r256_ab3`|`776` / `1288`|
|`g_p2_{live,b0,b1,dw7s}`|`u64[4]`, 32 B|`1` (one fixed aligned word, no addressed-memory row)|lane `ci>>6` (0..3 for `ci<256`), bit `ci&63` (L1019, L1731, L1905)|`ci>>6<=3`|none|`608` / `1120` + bit read `189`, bit update `130+192`|

[LEDGER-CITE:p1_pack_lane_direct] p1_pack_lane_direct: gate-by-gate lowering below; per window total = 130116518096167162830541824 (rows) and P1_G_WIN * 130116518096167162830541824 = 4588882391 * 130116518096167162830541824 = 597089398669734338105503093142621184 gates (Phase-1 lane select / mask-merge / one-hot bit update (pl7e) for the packed `g_c_*` / `g_p2_*` accesses of the re-keyed and removed ab8/ab2 rows of C95-p1c, same per-region counts).
|Access (row of C95-p1c, region)|Count per window|Gate expression|Gates per access|Gates per window|
|---|---:|---|---:|---:|
|`p1_mem_r32_ab8` read @`D8_s3_r8_f7_ver` (`5363831567396115456*4000`)|`21455326269584461824000`|`7 MUX2 x 32 b x 3 g + 32` lane select|`704`|`15104549693787461124096000`|
|`p1_mem_r32_ab8` read @`D8_s3_r8_f7_ver` (`5363831567396115456*16000`)|`85821305078337847296000`|`7 MUX2 x 32 b x 3 g + 32` lane select|`704`|`60418198775149844496384000`|
|`p1_mem_w32_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*3996`): old-lane select|`21433870943314877362176`|`7 MUX2 x 32 b x 3 g + 32`|`704`|`15089445144093673662971904`|
|`p1_mem_w32_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*3996`): mask merge|`21433870943314877362176`|`256 b x 2 g` (AND/OR)|`512`|`10974141922977217209434112`|
|`p1_mem_w32_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*3996`): old-lane select|`21433870943314877362176`|`7 MUX2 x 32 b x 3 g + 32`|`704`|`15089445144093673662971904`|
|`p1_mem_w32_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*3996`): mask merge|`21433870943314877362176`|`256 b x 2 g` (AND/OR)|`512`|`10974141922977217209434112`|
|`p1_mem_r64_ab8` read @`D8_s3_r8_f7_ver` (`5363831567396115456*256`)|`1373140881253405556736`|`3 MUX2 x 64 b x 3 g + 32` lane select|`608`|`834869655802070578495488`|
|`p1_mem_r64_ab8` read @`D8_s3_r8_f7_ver` (`5363831567396115456*255`)|`1367777049686009441280`|`3 MUX2 x 64 b x 3 g + 32` lane select|`608`|`831608446209093740298240`|
|`p1_mem_w64_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*128`): old-lane select|`686570440626702778368`|`3 MUX2 x 64 b x 3 g + 32`|`608`|`417434827901035289247744`|
|`p1_mem_w64_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*128`): mask merge|`686570440626702778368`|`256 b x 2 g` (AND/OR)|`512`|`351524065600871822524416`|
|`p1_mem_w64_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*1`): old-lane select|`5363831567396115456`|`3 MUX2 x 64 b x 3 g + 32`|`608`|`3261209592976838197248`|
|`p1_mem_w64_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*1`): mask merge|`5363831567396115456`|`256 b x 2 g` (AND/OR)|`512`|`2746281762506811113472`|
|`p1_mem_w8_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*2`): old-lane select|`10727663134792230912`|`31 MUX2 x 8 b x 3 g + 32`|`776`|`8324666592598771187712`|
|`p1_mem_w8_ab8` write @`D8_s3_r8_f7_ver` (`5363831567396115456*2`): mask merge|`10727663134792230912`|`256 b x 2 g` (AND/OR)|`512`|`5492563525013622226944`|
|`p1_mem_r64_ab2` read @`D8_s3_r8_f7_ver` (`5363831567396115456*1`)|`5363831567396115456`|`3 MUX2 x 64 b x 3 g + 32` lane select|`608`|`3261209592976838197248`|
|`p1_mem_w64_ab2` write @`D8_s3_r8_f7_ver` (`5363831567396115456*1`): old-lane select|`5363831567396115456`|`3 MUX2 x 64 b x 3 g + 32`|`608`|`3261209592976838197248`|
|`p1_mem_w64_ab2` write @`D8_s3_r8_f7_ver` (`5363831567396115456*1`): mask merge|`5363831567396115456`|`256 b x 2 g` (AND/OR)|`512`|`2746281762506811113472`|
|`g_p2_dw7s` bit update @`D8_s3_r8_f7_ver` (L1019 `1ULL<<(ci&63u)`): one-hot mask, 6-bit decoder to 64 lines (`5363831567396115456*1`)|`5363831567396115456`|`6 NOT + (4+8+16+32+64) AND2`|`130`|`697298103761495009280`|
|`g_p2_dw7s` bit update @`D8_s3_r8_f7_ver` (L1019): set/clear of the selected lane bit `m_i ? v : w_i` (`5363831567396115456*1`)|`5363831567396115456`|`64 b x 3 g (MUX2)`|`192`|`1029855660940054167552`|
|`g_p2_dw7s` bit update @`D8_s3_r8_f7_ver` (L1019): `v=(dW7==g_pp_dw7_p1)` 32-bit constant compare (`5363831567396115456*1`)|`5363831567396115456`|`31 AND2 + 32 NOT (every literal inverted, conservative)`|`63`|`337921388745955273728`|
Arithmetic: total per window = 15104549693787461124096000 + 60418198775149844496384000 + 15089445144093673662971904 + 10974141922977217209434112 + 15089445144093673662971904 + 10974141922977217209434112 + 834869655802070578495488 + 831608446209093740298240 + 417434827901035289247744 + 351524065600871822524416 + 3261209592976838197248 + 2746281762506811113472 + 8324666592598771187712 + 5492563525013622226944 + 3261209592976838197248 + 3261209592976838197248 + 2746281762506811113472 + 697298103761495009280 + 1029855660940054167552 + 337921388745955273728 = `130116518096167162830541824`.

[LEDGER-CITE:p2_pack_lane_direct] p2_pack_lane_direct: gate-by-gate lowering below; per macro total = 388495010162 (rows) and R42_G_MACRO = 31485242403394886186303489 macros * 388495010162 = 12231859567459929612246807384271055218 gates (Phase-2 lane select / mask-merge / variable bit select / one-hot bit update (pl7e) for the packed `g_c_*` / `g_p2_*` accesses of the re-keyed and removed ab8/ab2 rows of C95-p2c, same per-region counts).
|Access (row of C95-p2c, region)|Count per macro|Gate expression|Gates per access|Gates per macro|
|---|---:|---|---:|---:|
|`p2_mem_r32_ab8` read @`A2_s15_hoist_preload` (`4*144`)|`576`|`7 MUX2 x 32 b x 3 g + 32` lane select|`704`|`405504`|
|`p2_mem_r32_ab8` read @`A4b_w7_check` (`95000000*1`)|`95000000`|`7 MUX2 x 32 b x 3 g + 32` lane select|`704`|`66880000000`|
|`p2_mem_r32_ab8` read @`A4b_w7p_verify` (`27000000*5`)|`135000000`|`7 MUX2 x 32 b x 3 g + 32` lane select|`704`|`95040000000`|
|`p2_mem_r32_ab8` read @`A4c1_w16_match` (`17000000*9`)|`153000000`|`7 MUX2 x 32 b x 3 g + 32` lane select|`704`|`107712000000`|
|`p2_mem_r32_ab8` read @`A4c2_full_confirm` (`512*31`)|`15872`|`7 MUX2 x 32 b x 3 g + 32` lane select|`704`|`11173888`|
|`p2_mem_r8_ab8` read @`A1_macro_win_ctrl` (`1*255`)|`255`|`31 MUX2 x 8 b x 3 g + 32` lane select|`776`|`197880`|
|`p2_mem_r8_ab8` read @`A4c2_full_confirm` (`512*1`)|`512`|`31 MUX2 x 8 b x 3 g + 32` lane select|`776`|`397312`|
|`p2_mem_r64_ab2` read @`A2_s15_hoist_preload` (`4*12`)|`48`|`3 MUX2 x 64 b x 3 g + 32` lane select|`608`|`29184`|
|`p2_mem_r64_ab2` read @`A1_macro_win_ctrl` (`3*255`: live, b0, b1 updates of every core `ci<=254`; was 510)|`765`|`3 MUX2 x 64 b x 3 g + 32` lane select|`608`|`465120`|
|`p2_mem_r64_ab2` read @`A4b_w7_check` (`95000000*1`)|`95000000`|`3 MUX2 x 64 b x 3 g + 32` lane select|`608`|`57760000000`|
|`p2_mem_r64_ab2` read @`A4b_w7p_verify` (`27000000*2`)|`54000000`|`3 MUX2 x 64 b x 3 g + 32` lane select|`608`|`32832000000`|
|`p2_mem_r64_ab2` read @`A4c2_full_confirm` (`512*3`)|`1536`|`3 MUX2 x 64 b x 3 g + 32` lane select|`608`|`933888`|
|`p2_mem_w64_ab2` write @`A1_macro_win_ctrl` (`3*255+12`; was 522): old-lane select|`777`|`3 MUX2 x 64 b x 3 g + 32`|`608`|`472416`|
|`p2_mem_w64_ab2` write @`A1_macro_win_ctrl` (`3*255+12`; was 522): mask merge|`777`|`256 b x 2 g` (AND/OR)|`512`|`397824`|
|`g_p2_dw7s` variable bit read @`A4b_w7_check` (L1782 `>>(ci&63u)&1`, `95000000*1`)|`95000000`|`63 MUX2 x 1 b x 3 g (64:1 bit tree on `ci&63`)`|`189`|`17955000000`|
|`g_p2_{b0,b1}` variable bit read @`A4b_w7p_verify` (L1787, `27000000*2`)|`54000000`|`63 MUX2 x 1 b x 3 g (64:1 bit tree on `ci&63`)`|`189`|`10206000000`|
|`g_p2_{b0,b1,dw7s}` variable bit read @`A4c2_full_confirm` (L1731-L1732, `512*3`)|`1536`|`63 MUX2 x 1 b x 3 g (64:1 bit tree on `ci&63`)`|`189`|`290304`|
|`dw7=sgn?g_pp_dw7_p1:g_pp_dw7_p0` constant-pair select @`A4b_w7_check` (L1782, `95000000*1`)|`95000000`|`1 NOT (each bit is a constant, `sgn` or `NOT sgn`)`|`1`|`95000000`|
|`dw7_core=sgn_c?g_pp_dw7_p1:g_pp_dw7_p0` constant-pair select @`A4c2_full_confirm` (L1733, `512*1`)|`512`|`1 NOT (each bit is a constant, `sgn` or `NOT sgn`)`|`1`|`512`|
|`g_p2_{live,b0,b1}` bit update @`A1_macro_win_ctrl` (L1905 `1ULL<<sh`, `3*255`): one-hot mask, 6-bit decoder to 64 lines|`765`|`6 NOT + (4+8+16+32+64) AND2`|`130`|`99450`|
|`g_p2_{live,b0,b1}` bit update @`A1_macro_win_ctrl` (L1905, `3*255`): set of the selected lane bit `m_i ? 1 : w_i`|`765`|`64 b x 3 g (MUX2)`|`192`|`146880`|
Arithmetic: total per macro = 405504 + 66880000000 + 95040000000 + 107712000000 + 11173888 + 197880 + 397312 + 29184 + 465120 + 57760000000 + 32832000000 + 933888 + 472416 + 397824 + 17955000000 + 10206000000 + 290304 + 95000000 + 512 + 99450 + 146880 = `388495010162`.

#### Table 2.3D (pl7d): Register-File Lowering of the Phase-0 and `find_rch_exact` Stack-Local Arrays (no alignment, no lane select)
*(Register file of `N` registers x `w` bits, index `x`: READ is the 2-input MUX2 tree selected by the index bits, `N-1` MUX2 per bit, each MUX2 = `3 g/bit` (Section 2.1); for `N=33` the tree is the 32-leaf tree on `x[4:0]` plus one final MUX2 per bit on `x[5]` choosing register 32, `32` MUX2 per bit (reachable only for `x=32`, where `x[4:0]=0`). WRITE is the index decoder (one NOT per index bit, then the AND2 tree `4+8+...` giving one enable per register; for `N=33` the last level has `33` AND2 on the 32 five-bit lines and `x[5]`/`NOT x[5]`) plus, per register and per bit, one load/hold MUX2 (`3 g`): `N x w x 3` g. Registers start as constant-0 wires; no initialisation gates exist. These rows replace the aligned-word addressed-memory rows (whose cap formulas `3w(2^ab-1)` and read + `3w` + `2^(ab+1)-2` they reproduce up to the decoder NOTs) because a stack array carries no 32 B alignment: the circuit here needs none. Index ranges: `piv/rhs` `0..31` (C `L1054-L1057`); `t_*` `0..15` (C `L1110-L1116`); `dp/val/stk_s/stk_w/stk_a` `0..32` (`dp[i+1]` with `i<32`, `val[sp+1]` only for `sp<32` because `sp==32` returns first, `stk_a[32]` at C `L901`; C `L871-L910`).)*

[LEDGER-CITE:p0_regfile_direct] p0_regfile_direct: gate-by-gate lowering below; Phase-0 total = 470865678256128 gates (rows; one Phase-0 pass, `zero-ordinal`) replacing the former `piv/rhs[32]` and `t_*[16]` addressed-memory rows (470827824136960 g, same counts) and the `piv` lane selects (101414269353984 g).
|Access (region, C lines)|Count|Gate expression|Gates per access|Gates|
|---|---:|---|---:|---:|
|`piv[32] read` @`pp_f14_exact_sat` + `pp_find_w14_wit` (C `L1053-L1060`)|`133156962304`|`31 MUX2 x 32 b x 3 g`|`2976`|`396275119816704`|
|`piv[32] write: per-register load/hold` @`pp_f14_exact_sat` + `pp_find_w14_wit` (C `L1053-L1060`)|`6309019648`|`32 reg x 32 b x 3 g`|`3072`|`19381308358656`|
|`piv[32] write: 5-bit index decoder` @`pp_f14_exact_sat` + `pp_find_w14_wit` (C `L1053-L1060`)|`6309019648`|`5 NOT + (4+8+16+32) AND2`|`65`|`410086277120`|
|`rhs[32] read` @`pp_f14_exact_sat` + `pp_find_w14_wit` (C `L1053-L1060`)|`66584969216`|`31 MUX2 x 8 b x 3 g`|`744`|`49539217096704`|
|`rhs[32] write: per-register load/hold` @`pp_f14_exact_sat` + `pp_find_w14_wit` (C `L1053-L1060`)|`6309019648`|`32 reg x 8 b x 3 g`|`768`|`4845327089664`|
|`rhs[32] write: 5-bit index decoder` @`pp_f14_exact_sat` + `pp_find_w14_wit` (C `L1053-L1060`)|`6309019648`|`5 NOT + (4+8+16+32) AND2`|`65`|`410086277120`|
|`t_vals/t_n0/t_n1/t_d5[16] read` @`preprocess_derive_attack_params` (C `L1107-L1116`)|`3147456`|`15 MUX2 x 32 b x 3 g`|`1440`|`4532336640`|
|`t_vals/t_n0/t_n1/t_d5[16] write: per-register load/hold` @`preprocess_derive_attack_params` (C `L1107-L1116`)|`640`|`16 reg x 32 b x 3 g`|`1536`|`983040`|
|`t_vals/t_n0/t_n1/t_d5[16] write: 4-bit index decoder` @`preprocess_derive_attack_params` (C `L1107-L1116`)|`640`|`4 NOT + (4+8+16) AND2`|`32`|`20480`|
Arithmetic: total = 396275119816704 + 19381308358656 + 410086277120 + 49539217096704 + 4845327089664 + 410086277120 + 4532336640 + 983040 + 20480 = `470865678256128`.

[LEDGER-CITE:p1_rch_regfile_direct] p1_rch_regfile_direct: gate-by-gate lowering below; per window total = 6687420031672023849124608 (rows) and P1_G_WIN * 6687420031672023849124608 = 4588882391 * 6687420031672023849124608 = 30687784024560412528579954415977728 gates (the `D7a_rch_dp` / `D7b_rch_dfs` terms of the former `p1_mem_{r,w}{8,32}_ab6` rows, same counts; the `D5/D6/D8` terms of those rows stay addressed rows on aligned global arrays).
|Access (C `L871-L910`)|Count per window|Gate expression|Gates per access|Gates per window|
|---|---:|---|---:|---:|
|dp/val/stk_s/stk_w[33] read @`D7a_rch_dp` (`167619736481128608*128`)|`21455326269584461824`|`32 MUX2 x 8 b x 3 g`|`768`|`16477690575040866680832`|
|dp/val/stk_s/stk_w[33] read @`D7b_rch_dfs` (`172145469366119080416*8`)|`1377163754928952643328`|`32 MUX2 x 8 b x 3 g`|`768`|`1057661763785435630075904`|
|dp/val/stk_s/stk_w[33] write: load/hold @`D7a_rch_dp` (`167619736481128608*128`)|`21455326269584461824`|`33 reg x 8 b x 3 g`|`792`|`16992618405510893764608`|
|dp/val/stk_s/stk_w[33] write: load/hold @`D7b_rch_dfs` (`172145469366119080416*8`)|`1377163754928952643328`|`33 reg x 8 b x 3 g`|`792`|`1090713693903730493515776`|
|dp/val/stk_s/stk_w[33] write: 6-bit decoder @`D7a_rch_dp`|`21455326269584461824`|`6 NOT + (4+8+16+32) AND2 + 33 AND2`|`99`|`2124077300688861720576`|
|dp/val/stk_s/stk_w[33] write: 6-bit decoder @`D7b_rch_dfs`|`1377163754928952643328`|`6 NOT + (4+8+16+32) AND2 + 33 AND2`|`99`|`136339211737966311689472`|
|stk_a[33] read @`D7b_rch_dfs` (`172145469366119080416*4`)|`688581877464476321664`|`32 MUX2 x 32 b x 3 g`|`3072`|`2115323527570871260151808`|
|stk_a[33] write: load/hold @`D7a_rch_dp` (`167619736481128608*4`)|`670478945924514432`|`33 reg x 32 b x 3 g`|`3168`|`2124077300688861720576`|
|stk_a[33] write: load/hold @`D7b_rch_dfs` (`172145469366119080416*4`)|`688581877464476321664`|`33 reg x 32 b x 3 g`|`3168`|`2181427387807460987031552`|
|stk_a[33] write: 6-bit decoder @`D7a_rch_dp`|`670478945924514432`|`6 NOT + (4+8+16+32) AND2 + 33 AND2`|`99`|`66377415646526928768`|
|stk_a[33] write: 6-bit decoder @`D7b_rch_dfs`|`688581877464476321664`|`6 NOT + (4+8+16+32) AND2 + 33 AND2`|`99`|`68169605868983155844736`|
Arithmetic: total per window = 16477690575040866680832 + 1057661763785435630075904 + 16992618405510893764608 + 1090713693903730493515776 + 2124077300688861720576 + 136339211737966311689472 + 2115323527570871260151808 + 2124077300688861720576 + 2181427387807460987031552 + 66377415646526928768 + 68169605868983155844736 = `6687420031672023849124608`.
