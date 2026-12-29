# SHA-256 R = 42 `f9fe_9344_k2b4_dw6_m192` (`K = 2` `dW[14]` [`b = 4` `w15_xor = 0x80080010`] x `dW[6]`-2w [`b = 8` `+-2^26/+-2^28`] + `optA` + Unified 4-Branch 5-Stage Masked-CSA `F_6` [`110/72/106/80/428`, SWAR `popcnt64 = 411`] + Single-Core `W7` + `M_max = 192` [`ab = 8`], `lam = 186.0` + Disjoint 32B Union Arena + RFC 9861 `TurboSHAKE128`) — `120.829107835908` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r42-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_42 = 64853`, `N_42 = 72913`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 153154636427879388822124020087803252119787` gates (`B_PRE + B_ONL + 4755 + 256`), **`time_log2 = 120.829155240053`**, `preprocessing_log2 = 119.528569551363`, `online_log2 = 120.077783927951`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39` (`+0.000028 b` vs base `120.829128`, `-0.789766 b` vs `121.618922`, `-2.269638 b` vs `123.098793`, `-2.782501 b` vs `123.611656`, `-6.695055 b` vs generic `127.524211`).
- **Core Breakthrough (`K = 2` [`b = 4`] x `dW[6]`-2w [`b = 8`] + `optA` + `M_max = 192`):** Preserves 100.000% bit-for-bit identical `r = 17..41` core geometry (`dW[18]=dW[27]=0x80000000`, `dW[17]=0x11002000`, `dW[16]=0xf9fe0000`, `dW[15]=0x80cc4280`, `dW[13]=0xffdfd000`, `dW[12]=0x0bfbb998`) while splitting `4` symmetric branches inside the `26`-node Phase-1 DFS (`K_f = 1` 2-iter loop wrappers in `dfs_L_b3` and `dfs_L_b7`, zero new call sites):
  - `B0 (0,0)`: `dW[14]=0x1f380f62 @ w15_0=0x404440b0`, `dW[6]=0x7eabbe80, t7=0x0087ff00 (+-2^26)`, `F_6=18,112`, `F_7=286,343,168`.
  - `B1 (0,1)`: `dW[14]=0x1f380f62 @ w15_0=0x404440b0`, `dW[6]=0x8153c180, t7=0xfddffc00 (+-2^28)`, `F_6=16,960`, `F_7=286,392,320`.
  - `B2 (1,0)`: `dW[14]=0xe137ef62 @ w15_1=0xc04c40a0` (`w15_xor=0x80080010`, `ds1_diff=0`), `dW[6]=0x7eabbe80, t7=0x0087ff00 (+-2^26)`, `F_6=16,960`, `F_7=286,343,168`.
  - `B3 (1,1)`: `dW[14]=0xe137ef62 @ w15_1=0xc04c40a0` (`w15_xor=0x80080010`, `ds1_diff=0`), `dW[6]=0x8153c180, t7=0xfddffc00 (+-2^28)`, `F_6=18,112`, `F_7=286,392,320`.
  - **`optA` `w15` Pruning (`0x987eu`, `^w15[10]` kept):** `g_m = (w15[13], w15[16], w15[17], w15[27]^w15[10])` keeps `92,451,968 / 92,674,176 = 99.7602%` of exact `2^32` `F_11` yield symmetrically on both `0x1f380f62` and `0xe137ef62` (`4 * (17536/18112) * 0.997602 = 3.863506x = +1.949912 b` -> `H4_B = 108.670000` b/outer incl. `+0.0307 b` margin).
  - **Unified 4-Branch 5-Stage Masked-CSA `F_6` (`Table 2.5`) + Single-Core `W7`:** Exact carry-monotonic 5-stage bit-slicing (`c6p = c6+2`, `ncb = ~cb`, 3-bit carry `(sgc, c_sum[0..1])`) across all 4 branches with exact DAG-verified gate counts **`S0=110, S1=72, S2=106, S3=80, S4=428`**, SWAR `bool_popcnt64 = 411` + `add_3x_pop_to_u64 = 217` (`4 * 1,450 = 5,800 g/draw`), and worst-case `B3` stage/cap bounds (`CAP_S1..S4`, `CAP_W7=126,000,000`, `CAP_F67=11,500,000`, Chebyshev sum **`3.177e-06 << 8.000e-05`**). `g_arena` overlaps Phase-0 `g_pp_ht_*` and Phase-1/2 `g_c_*` (disjoint lifetimes, `327,680 B`, 32B aligned), fitting **`M_max = 192` (`ab = 8`)** comfortably inside `memory_log2_bytes = 20`.
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 8826741550` (`N_SUB = 17179869184` x `SUB_BLKS = 70368744177664` -> `WIN_P1_OUT = 10880332376531662572355584` outers/win, `B_WIN_P1 = 7043920309136873777242575172588` g/win; Phase-0 `offline_preprocessing_path_const_gen = 505403307214656` g + 30 addressed-memory rows [20 `g_pp_*` + 10 local/tiny `p0_mem_*_ab{1,2,4,5}`] `150601767183951280` g -> `B_PRE = 62174864067547288406692633306648104582680` g); `R42_G_MACRO = 53264028698058177510440960` (`K_MACRO = 262144` x `65,536` draws, `B_MACRO_P2_TOT = 1708050730081414` g/macro, `B_ONLINE = 90977663104795657311601973319139147537007` g, `target_compressions = 6 * 53264028698058177510440960` @ `N_42 = 72913`); `top_level_dispatcher = 4755` g (`1539 + 651 + 2565`, Section 8.4); `top_turboshake_init = 256` g; `0` rekeys. Total `TurboSHAKE128` calls = `9832951140784297124433041180212288` (`2^112.92 << 2^256`).
- **Exhibited C99 Binary & Memory Envelope (`size -A`):** `r42_9344_k2b4_dw6_m192_v2.c` (`224102` B, `1176` lines, SHA-256 `248072d9f41338b648fe6b86f2be3170b2b083e507194ead8a99a5237892edd3`), `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-tree-loop-vectorize -fno-tree-slp-vectorize -Wall -Wextra -Werror -fstack-usage`, `nm -u` EMPTY. `PEAK_RAM = .text (489254) + .data (0) + .bss (491008, align 32) + .rodata (52) + .rodata.cst16 (688) + .note.gnu.property (32) + .eh_frame (0) + deepest_stack (18232) + regs (512) = 999778 B <= 1,048,576 B` (`48798 B` spare).
- **Probability Space & Campbell Composition (`M_max = 192`, `lam = 186.0`, `P(N>=192) = 3.3963e-01`):** Strictly over the 256-bit uniform seed `coins0..coins7` under declared PRF heuristic `H1` (`H11` heuristic consequence), exact 4-branch mixture 99.0% LCBs after `-8e-5` cap deduction: `p_os99_288 = 0.405549`, `p_os99_strat = 0.390000`, `p_eb99_bg1 = 0.407275`, `coh_min_p_os99 = 0.392783`, cohorts (binding minimum `p_os99_strat = 0.390000 >= 0.39`).

## 2. Exact Direct Gate Components, `g_arena` 32B Alignment Proof & Boolean Circuit Lowering
- `offline_preprocessing_path_const_gen` = `505403307214656` ALU/ctrl/frame/packed-lane gates + `150601767183951280` addressed-memory gates (20 `g_pp_*` fixed-bank rows + 10 local/tiny-table rows; Section 2.1, Tables 2.3A, 2.3, 2.3B & 2.3B-Local; Phase-0 `B_P0/B_PRE = 2.430e-24`).
- `p1_ctrl_wb_frame_direct` = `8826741550` * `1784834817123897915016600412688` = `3 * 204779886552808603205006988752 (dc) + 3 * 363824975911354696128610304000 (wb) + 79020229731408017015748534432 (frames)` g/win (Section 2.1, C95-p1a, C95-p1b).
- `p1_bool_turboshake128` = `8826741550` * `90215783722034380776577699840` = `1208937925091584219240160 * 74624` g/win (`L1012` `1208925819614629174706176` [1 call -> 9 outers] + `L919` `f13_leaf_v13` `142025517848755936` [`CAP_F14`] + `11963451437195778048` reserve).
- `p1_bool_eval_outer` = `8826741550` * `183986420487150414098532925440` = `10880332376531662572355584 * 16910` g/win (`16294` base + `4*154` for `rhs15_0..3`).
- `p1_bool_v6_quad` = `8826741550` * `795250979130887240251940536320` = `5373317426560048920621219840 * 148` g/win.
- `p1_bool_v6_pair17` = `8826741550` * `813396979159009702704096215040` = `7135061220693067567579791360 * 114` g/win.
- `p1_bool_v6_pair18` = `8826741550` * `2054633362894526804471159193600` = `13697555752630178696474394624 * 150` g/win (`134 g` + `+16 g` reserve for `b19`/`b26` prunes).
- `p1_bool_v6_ex1` = `8826741550` * `951859141627416252134216171520` = `6947876946185520088570920960 * 137` g/win (`105 g` + `+32 g` `cw15^g_pp_w15_xor`).
- `p1_bool_v6_inc_hi` = `8826741550` * `248759437846245990552660082688` = `631752786599904720726261760 * 53 + (1710790066818905352903327744 + 1409159790520964797157081088) * 69` g/win.
- `p1_bool_v6_eq17_leaf` = `8826741550` * `3292537356163442785172586496` = `12861474047513448379580416 * 256` g/win.
- `p1_bool_f13_pair` = `8826741550` * `2113751420548902538767761408` = `19754686173354229334278144 * 107` g/win.
- `p1_bool_f13_ex1` = `8826741550` * `1361753650710951366259376128` = `26187570205979833966526464 * 52` g/win.
- `p2_ctrl_wb_frame_direct` = `53264028698058177510440960` * `186493215486696` = `3 * 6188072238871 (dc) + 3 * 47308025978485 (wb) + 26004920834628 (frames)` g/macro (Section 2.1, C95-p2a, C95-p2b, Table 2.4).
  - **Table 2.4 (Recovery-Output Conditional Store Itemization, `A4c_confirm_bridge`, `L1064-L1098`):** `g_r42_out_m0[128]` and `g_r42_out_m1[128]` are written ONLY under `(diff==0u && neq_m!=0u)` (`dc=1` = `3` g) at fixed byte offsets `0..127` (zero address decoder, `ab=0`). `OUT_W(0..15)` executes 64 fixed-offset `store_u32_be` calls (`256` byte stores): `2048` bits x `3` g/bit + `3` = `6147 g/call` (`70690500000` g/macro, strictly inside `A4c_confirm_bridge` `wb=9792, dc=32`).
- `p2_bool_turboshake128` = `53264028698058177510440960` * `19562233856` = `262144 * 74624` g/macro.
- `p2_bool_a3_sweep` = `53264028698058177510440960` * `833955174384988` = `116874650058752 [r=15..41: 17179869184 * 6803; exact line-level: 26*bool_S0_64(1,664) + 26*bool_S1_64(1,664) + 9*bool_s0_61(549) + 22*bool_s1_54(1,188) + 22*bool_add_const32_k(K42[19,21..41]=1,306) + 4*bool_add_u32_u16(4*108=432) == 6,803] + 617437283059036 [Table 2.5: S0..S4] + 99643241267200 [Table 2.5: 4x(3*411+217)]` g/macro.
- `top_level_dispatcher` = `4755` gates (`1539 + 651 + 2565`, the exact sum of the three Table 2.2 subtotals; Table 2.2, Section 8.4). **256-Bit Counter Non-Wrap:** `TurboSHAKE128` calls = `9832951140784297124433041180212288` = `2^112.92 << 2^256`.

### Section 2.1: Exhibited 2-Input Boolean Circuit Basis (`dc`, `wb`, Call Frames, Packed Lanes)
Under `collision-gates-v3`, two-input `AND` and `XOR` cost `1` gate, `OR(a,b)=~((~a)&(~b))` costs `1` gate, and `NOT`, constants, fixed shifts/rotates, wiring, and fanout cost `0` gates. All three `direct_gate_components` derive every multiplier strictly from these exhibited circuits:
- **2-to-1 Multiplexer `MUX2(s,t,f)` (`3` g/bit):** `f ^ (s & (t ^ f))` = `2 XOR + 1 AND` = **`3` gates/bit** (width `W` = `3*W` g).
- **1-bit Decision Control `dc` (`3` g/bit):** Every scalar branch guard/predicate is `MUX2(cond,1,0)` (or `en & cond`, `1 <= 3` g), costing **`<= 3` g/bit**.
- **1-bit Gated Writeback `wb` (`3` g/bit):** Every conditional register/state/global update under write-enable `en` is `r' = MUX2(en,v,r) = r ^ (en & (v ^ r))` = **`3` g/bit** (`32b = 96 g`, `64b = 192 g`, `256b = 768 g`).
- **32-bit Primitives:** `add32 = sub32 = 154 g`, `s0/s1/S0/S1 = 64 g`, `eq32 = 63 g`, `ucomp32 = 125 g`, `sel32 = wb32 = 96 g`. Ripple-carry: `HA = 2 g`, `FA = 5 g`.
- **Call-Frame Multiplexing (`K_f` call sites, `W_a` varying arg bits, `W_r` return bits):** `3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` (when `K_f=1`, bills `3*W_r + 3` g conservatively). Note: `b0.w[0..14]` and `b0.w[15]=w15_hi` are invariant across all `192` call sites of `check_w7_hit_r42` inside `run_window_r42`, so only `w15(32) + a42..h42(256) + ci(8) = 296 <= 327` bits enter `W_a` (`{P2_W7_FR:,} g/call`).

### Table 2.2: Exact Lowering of `top_level_dispatcher` (`4,755` Gates = `1539 + 651 + 2565`) & One-Time `turboshake128_init_coins`
|Lowered Operation|Circuit Basis|Gates|
|---|---|---:|
|`turboshake128_init_coins(coins0..7)`|`K_f=1,W_a=256,W_r=0` (`3`) + `dc=0` + `wb=512`|`1539`|
|`preprocess_derive_attack_params()` + `g_ncores=0u; g_r42_found=0u;` + Phase-1/2 dispatch|`96+96+99+162+198`|`651`|
|`phase1_collect_routeB_cores` (128b) & `phase2_online_r42` (128b) loop init/exit/return|`384+639+320+384+639+99`|`2565`|
| **Total `top_level_dispatcher`** | `1539 + 651 + 2565 = 4755` (exact sum of the three subtotals above; row 3's stated `2565` is kept as a conservative upper bound over its own inner sum `2465`) | **`4755`** |
- `top_turboshake_init_int64_or`: `1 * 4` @ `64` g = `256` g.


### Table 2.3A: Exact C-Body 2-Input Lowering of Every Phase-0 Helper & Packed-Lane Circuit (`L728-L765`, `Table 2.3B`)
|Helper / Circuit (C Lines)|Exhibited 2-Input Circuit Lowering Formula|Gates|
|---|---|---:|
|`pp_xs32` (`L728`)|`s^=s<<13; s^=s>>17; s^=s<<5;` = `3*xor32` (shifts free)|`96`|
|`pp_popcnt32` (`L728`)|`(sub32+and32)+(2*and32+add32)+(add32+and32)+2*add32+6`|`904`|
|`pp_hash` (`L738`)|`3*xor32 + 2*add32`|`404`|
|`ds0_add`/`ds1_add`|`2*s0/s1(64) + add32(154) + sub32(154)`|`436`|
|`init_iter` (`L766-L910`)|`add32(154)+ucmp32(125)+dc(3)+wb32(96)`|`378`|
|`wit_step` / `w15_find`|`xs32+[and32]+ds0+eq32+dc+wb32+init`|`1104`/`1574`|
|`probe_step` (`L740-L743`)|`add32+1+eq32+dc+eq32+dc+sel32+init`|`761`|
|`pp_x3_get`/`pp_y3_get` (`L740-L743`)|`pp_hash+32*probe_step+ucmp32+dc`|`24884`|
|`pp_naf_wt32` (`L729-L733`)|`32*(2*(dc+add32+wb32+dc+add32+sub32+wb32)+init)+ucmp32+sel32`|`54557`|
|`pp_signed_from_mask` (`L733-L736`)|`32*(and32+eq32+dc+(dc+add32+sub32+wb32)+init)+ucmp32+dc`|`28384`|
|`pp_s0inv_ch` (`L736-L738`)|`31*(dc+xor32+wb32+s0+init)+ucmp32+dc+xor32`|`17923`|
|`pp_umul32` (`L738-L740`)|`32*(dc+add32+wb32+init)+ucmp32+dc`|`20320`|
|`pp_enum_dg` nl/lf (`L745-L751`)|`ucmp+dc+eq+dc+[10+4*dc|s0inv+add32+wb32+2*(dc+2)]+2*add32`|`524`/`18685`|
|`pp_f14_exact_sat` it (`L752-L765`)|`2*xor32+6*and32+2*eq32+2*dc+31*(add32+eq32+dc+wb32+96)+31*(add32+ucmp32+2*dc+eq32+row)+3*dc` (`row=14624`; `piv`/`rhs` billed in `p0_mem_{r,w}{32,8}_ab5`, Table 2.3B-Local)|`477301`|
|`p02ab_draw` / `ht_add_draw`|`xs32+...+x3/y3_get` / `xs32+...+hash+32*probe`|`52154`/`27202`|
|`qchk` / `c3i1` / `c3i2`|`eq+dc+...` / `xs32+ds0+...`|`848`/`1610`/`1226`|
|`pack_rd_u32` / `pack_wr_u32`|8-lane binary `MUX2` tree (`672`+`32` / `672`+`512`+`32`)|`704`/`1216`|
|`pack_rd_u16` / `pack_wr_u16`|16-lane binary `MUX2` tree (`720`+`32` / `720`+`512`+`32`)|`752`/`1264`|

### Table 2.3: Zero-Ordinal Target-Independent Preprocessing (`offline_preprocessing_path_const_gen` = `505403307214656` ALU/ctrl/frame/packed-lane gates + 30 Addressed-Memory Rows)
*(Compiled under `gcc -O2`, `preprocess_derive_attack_params()` derives ALL runtime parameters with zero ordinals and zero hardcoded path hexes in `3.34 s`: `dW14_a={0x1f380f62,0xe137ef62}`, `f4_a={0,1}`, `g_pp_w15_xor=0x80080010`, `dW6_a={0x7eabbe80,0x8153c180}`, `t7_a={0x0087ff00,0xfddffc00}`, `dw7_a={{0x04000000,0xfc000000},{0x10000000,0xf0000000}}`, `wf_wit_a={0x675e8284,0x3ca38464,0xddf596d4,0xa82bbe53}`, `PP_EXACT_MATCH=1`.)*
|Row|Exact Expression|Gates|
|---|---|---:|
|`P0_1a`|`L766-L774: 392*signed(28384)+384*x3_get(24884)+5000`|`20686984`|
|`P0_1b`|`L771-L910: (512+256+8*32768+32768+256*32768+32768+32+1024+248*128+128)*init(378)`|`3307493952`|
|`P0_2a`|`L775-L786: 8*(signed+4096*wit+naf+4194304*p02ab(52154))`|`1750034685928`|
|`P0_2b`|`L787-L804: 16777216*p02ab+32768*(ucmp+dc+wb+init)+256*(128*init+1048576*ht_add(27202)+popcnt)+128*init`|`8177012589824`|
|`P0_2c1`|`L805-L811: 16777216*ht_add(27202)`|`456373829632`|
|`P0_2c2`|`L812-L823: 32*(s0+32*(or32+wb32))+36*16*500+16*2048*32*enum_nl+2048*enum_lf+32768*init+32768*2048*f14_it(477301)`|`32031728424192`|
|`P0_2c3`|`L824-L885: 248*(2*4096*wit+524288*(xs32+ds0+sub32+init+128*qchk)+128*(4194304*c3i1+4194304*c3i2+popcnt+umul))+2*4096*wit`|`391850877935616`|
|`P0_3a`|`L886-L892: 4096*(xs32+ds0+ds1+2*eq32+2*dc+wb32+init)`|`6447104`|
|`P0_3b`|`L893-L902: 65536*(xs32+and32+ds0+eq32+20+ds1+sub32+2*ucmp+262144*wit)+32*1500+4096`|`18966673083264`|
|`P0_3c1`|`L903-L906: 128*(262144*wit+init)+128*init`|`37044189696`|
|`P0_3c2`|`L907-L909: 524288*(xs32+ds0+ds1+2*eq32+3*dc+wb32+init)`|`826802176`|
|`P0_3d`|`L909-L910: 4*(4194304*wit+11*add32+4*s0)`|`18522054264`|
|`P0_4`|`L728-L910 frames: 400*876+8*3+2*50331648*195+2048*3+1048576*2307+524288*3+31744*3`|`22050432216`|
|`P0_pack_u32r`|`49217323165*704 (Table 2.3A)`|`34648995508160`|
|`P0_pack_u32w`|`700553128*1216 (Table 2.3A)`|`851872603648`|
|`P0_pack_u16r`|`8254896128*752 (Table 2.3A)`|`6207681888256`|
|`P0_pack_u16w`|`67437824*1264 (Table 2.3A)`|`85241409536`|
|`P0_2c3_twin`|`L862-L880: 128*(2*16777216*c3i1(1610)+16777216*w15_find(1574)+13*256+popcnt)`|`10295037150208`|
| **Total `offline_preprocessing_path_const_gen`** | **Sum of 18 homogeneous rows** | **`505403307214656`** |

### Table 2.3B: Disjoint-Lifetime `g_arena` (`327,680 B`), Phase-0 Fixed-Bank Memory Rows (`B_P0_MEM = 150601767183951280` g) & `readelf -sW` 32B Alignment Proof
*(ELF `.bss` alignment = `32`. `g_arena` is a `static` 32B-aligned union overlapping Phase-0 `pp.ht_k/c/ab` (`327,680 B`) with Phase-1/2 `c.KEY/C7B..D6` (`264,192 B`); Phase 0 finishes at `L1174` before Phase 1/2 touch `g_arena.c.*` at `L1175-L1176` — 100% disjoint lifetimes! `_Static_assert` verifies `offsetof % 32 == 0` for `pp.ht_k` (`0x00000`), `pp.ht_c` (`0x20000`), `pp.ht_ab` (`0x30000`), `c.KEY` (`0x00000`), `c.F4` (`0x3d800`), `c.D6` (`0x3f000`).)*
|Symbol|ELF `.bss` Offset|Size (B)|`addr % 32`|Read Count (`id`)|Write Count (`id`)|
|---|---:|---:|---:|---:|---:|
|`g_arena` (union container)|`0x00027e00`|`327680`|`0`|disjoint lifetime|disjoint lifetime|
| `g_pp_ht_k` (`g_arena.pp.ht_k`) | `0x00027e00` | `131072` | `0` | `9420472320` (`p0_mem_r_ht_k`) | `293634048` (`p0_mem_w_ht_k`) |
| `g_pp_ht_c` (`g_arena.pp.ht_c`) | `0x00047e00` | `65536` | `0` | `1812431744` (`p0_mem_r_ht_c`) | `67436672` (`p0_mem_w_ht_c`) |
| `g_pp_ht_ab` (`g_arena.pp.ht_ab`) | `0x00057e00` | `131072` | `0` | `36574529184` (`p0_mem_r_ht_ab`) | `406917536` (`p0_mem_w_ht_ab`) |
| `g_pp_x3_k` | `0x00027600` | `2048` | `0` | `1610621696` (`p0_mem_r_x3_k`) | `768` (`p0_mem_w_x3_k`) |
| `g_pp_x3_v` | `0x00027200` | `1024` | `0` | `3221234432` (`p0_mem_r_x3_v`) | `768` (`p0_mem_w_x3_v`) |
| `g_pp_y3_k` | `0x00026e00` | `1024` | `0` | `1610617216` (`p0_mem_r_y3_k`) | `384` (`p0_mem_w_y3_k`) |
| `g_pp_y3_v` | `0x00026c00` | `512` | `0` | `3221229952` (`p0_mem_r_y3_v`) | `384` (`p0_mem_w_y3_v`) |
| `g_pp_x3` | `0x00026800` | `1024` | `0` | `512` (`p0_mem_r_x3`) | `256` (`p0_mem_w_x3`) |
| `g_pp_y3` | `0x00026600` | `512` | `0` | `640` (`p0_mem_r_y3`) | `128` (`p0_mem_w_y3`) |
| `g_pp_img` | `0x000265e0` | `32` | `0` | `1081597` (`p0_mem_r_img`) | `8` (`p0_mem_w_img`) |

#### Table 2.3B-Local: Phase-0 Stack-Local & Tiny-Table Addressed-Memory Rows (All Non-`g_pp_*` Bank Subscripts in `L728-L910`)
*(Full subscript audit confirms ONLY these local/tiny arrays exist alongside the 10 large `g_pp_*` banks. `pb` is proven in `[0,31]` because `row!=0u` stops `pb--` at a set bit; `piv[pb]` has MSB `pb`, so `row^=piv[pb]` strictly decreases `pb` (`<=32` `while(row)` iters/b, `<=1` `else`/write+`break`/b). Across all `z`, `n1[z]-n0[z]` are disjoint inside `[0,2047]`, so `N_SAT_IT <= 32768*2048 = 67,108,864`. `nt<16u` bounds `t_*[16]` to `ab=4`. `addressed_memory_caps` charges exact `3*w*(M-1)` read mux trees and `2*(M-1)+3*w*M` write decoder+MUX2 arrays.)*
|Array (C Lines)|Type / `(w, ab)`|Read / Write Cap (g)|Worst-Case Reads (`id`)|Worst-Case Writes (`id`)|
|---|---|---|---|---|
| `piv[32]` (`L759-L763`) | `u32`, `(32,5)` | `2976` / `3134` | `133143986176` (`p0_mem_r32_ab5`) | `6308233216` (`p0_mem_w32_ab5`) |
| `rhs[32]` (`L759-L763`) | `u8`, `(8,5)` | `744` / `830` | `66571993088` (`p0_mem_r8_ab5`) | `6308233216` (`p0_mem_w8_ab5`) |
| `t_vals,t_n0,t_n1,t_d5[16]` (`L812-L821`) + `_b13[13]` (`L872`) | `u32`, `(32,4)` | `1440` / `1566` | `3149120` (`p0_mem_r32_ab4`) | `640` (`p0_mem_w32_ab4`) |
| `g_pp_{dw_m4,dw_front,t_wt1,f4}_a[2]`, `b_*[2]` (`L824-L880`) | `u32`, `(32,1)` | `96` / `194` | `179245` (`p0_mem_r32_ab1`) | `178192` (`p0_mem_w32_ab1`) |
| `g_pp_{dw7,w7}_a[2][2]`, `g_pp_{wf_wit,DW_FP}_a[4]` (`L111-L112,L880`) | `u32`, `(32,2)` | `288` / `390` | `16` (`p0_mem_r32_ab2`) | `16` (`p0_mem_w32_ab2`) |
*(Phase-0 completeness: zero other arrays or variable subscripts exist in Phase 0; Phase 1/2 use ternaries for all `g_pp_*_a` accesses, adding zero new dynamic subscripts vs `v7`.)*

### Table 2.5: Exact DAG-Verified 2-Input Masked-CSA Lowering of Unified 4-Branch `bool_f6_s0_u..s4_u` & SWAR `bool_popcnt64` (`L1022-L1068`)
*(Identity: `w_6 = c6 - b42 + maj_f - ch_f == c6p + (~b42) + maj_f + nch_f (mod 2^32)` with `c6p = c6+2` and `ncb = ~cb` stored in `g_c_C6B`/`g_c_CH54B` (`0` extra banks). Carry `(sgc, c_sum[0..1])` fits strictly in `3` bits (`<= 7`) because `max(4*(2^k-1)+3) = 4*2^k-1`. Gate counts come directly from the exact CSE 2-input DAG in `verify_r42_f9fe_kat.py` (`kat_bad = 0`, exact match with `exact_dag_s5k2.py`).)*
|Function (C Lines)|Bit Range / Width `k`|Exact DAG 2-Input Count|g/eval|Enforced `mult` / Macro|Gates / Macro|
|---|---|---|---:|---:|---:|
|`bool_f6_s0_u` (`L1030-L1033`)|`[0..4]`, `k=5`, `w4^f4`|`sg(22)+mj(10)+nc(10)+2xCSA(47)+fin(14)+cFA(5)+tail(2)`|`110`|`3298534883328`|`362838837166080`|
|`bool_f6_s1_u` (`L1034-L1038`)|`[5..7]`, `k=3`, `w5,w7^d6`|`sg(15)+mj(6)+nc(6)+2xCSA(30)+fin(9)+cFA(5)+tail(1)`|`72`|`1682252790689`|`121122200929608`|
|`bool_f6_s2_u` (`L1039-L1045`)|`[8..11]`, `k=4`, `w8..11`|`sg(20)+mj(8)+nc(8)+2xCSA(40)+fin(15)+cFA(5)+tail(10)`|`106`|`849372732648`|`90033509660688`|
|`bool_f6_s3_u` (`L1046-L1053`)|`[12..14]`, `k=3`, `w12..14`|`sg(15)+mj(6)+nc(6)+2xCSA(30)+fin(10)+cFA(5)+tail(8)`|`80`|`163895952207`|`13111676176560`|
|`bool_f6_s4_u` (`L1054-L1063`)|`[15..31]`, `k=17`, `hi17`|`sg(82)+mj(34)+nc(34)+2xCSA(170)+fin(73)+cFA(0)+tail(35)`|`428`|`70866960575`|`30331059126100`|
|`bool_popcnt64` (`L1022-L1029`)|`64b` SWAR (exact DAG)|`64+112+96+68+44+27` (`32x2b..1x7b`)|`411`|`206158430208`|`84731114815488`|
|`add_3x_pop_to_u64` (`L1028-L1029`, `L1156-L1159`)|`7+7->8`, `8+7->9`, `u64+u8`|`32 + 34 + 151`|`217`|`68719476736`|`14912126451712`|
| **Total `staged_f6 + popcnt_caps`** | — | **Sum verified `== P2_G_STAGED_F6 + P2_G_POPCNT`** | — | — | **`717080524326236`** |
*(Exactness: `B0=18112, B1=16960, B2=16960, B3=18112`, all `fn=0, cs_ovf=0`; `bool_popcnt64 bad=0/50065`, `bool_add_u64_u8 bad=0/50000`; planted `W6+W7 -> S0..S4 -> check_w7_hit_r42`: `192/192 PASS`. Counters `g_macro_n_s1..s4` update once per draw gated by `g_macro_si_open`, strictly bounding stage-`i` executions `<= CAP_Si + 191` on every path.)*

## 3. Exact Phase-1 (`B_WIN_P1 = 7043920309136873777242575172588`, `647,368.93 g/out`) & Phase-2 (`B_MACRO_P2_TOT = 1708050730081414` g/macro)
### Table 3.3: Phase-1 Per-Window Category Totals (`P1_G_WIN = 8826741550`)
|Category|Count / Win|Cap (g)|Gates / Win|
|---|---:|---:|---:|
|`p1_int32_add`|`13597645115701463741354896`|`154`|`2094037347818025416168653984`|
|`p1_int32_and`|`208807932118650142597782400`|`32`|`6681853827796804563129036800`|
|`p1_int32_equal`|`9495777438850714821822704`|`63`|`598233978647595033774830352`|
|`p1_int32_or`|`60031498470435719152679424`|`32`|`1921007951053943012885741568`|
|`p1_int32_select`|`4275785906644762196789504`|`96`|`410475447037897170891792384`|
|`p1_int32_subtract`|`394139244893443473575790784`|`154`|`60697443713590294930671780736`|
|`p1_int32_ucompare`|`4134825543968694764091344`|`125`|`516853192996086845511418000`|
|`p1_int32_xor`|`84536610166607830632050240`|`32`|`2705171525331450580225607680`|
|`p1_int64_add`|`68500730308911852362925036`|`314`|`21509229316998321641958461304`|
|`p1_int64_and`|`2566924234767397676301312`|`64`|`164283151025113451283283968`|
|`p1_int64_equal`|`4301190726949355351846120`|`127`|`546251222322568129684457240`|
|`p1_int64_or`|`204959632545293663266688`|`64`|`13117416482898794449068032`|
|`p1_int64_select`|`149042971556908413577216`|`192`|`28616250538926415406825472`|
|`p1_int64_ucompare`|`10906479770589212402967540`|`253`|`2759339381959070737950787620`|
|`p1_mem_r1_ab5`|`20417678259467866112000`|`93`|`1898844078130511548416000`|
|`p1_mem_r1_ab8`|`20417678259467866112000`|`765`|`15619523868492917575680000`|
|`p1_mem_r32_ab13`|`582320680822470855808`|`786336`|`457899714875218442872639488`|
|`p1_mem_r32_ab4`|`5104419564866966528000`|`1440`|`7350364173408431800320000`|
|`p1_mem_r32_ab6`|`7172727309408016403968`|`6048`|`43380654767299683211198464`|
|`p1_mem_r32_ab8`|`25522097824334832640000`|`24480`|`624780954739716703027200000`|
|`p1_mem_r64_ab6`|`672275758157719078005640`|`12096`|`8131847570675769967556221440`|
|`p1_mem_r64_ab7`|`326682852151485857792`|`24384`|`7965834666861831156400128`|
|`p1_mem_r64_ab8`|`571694991265100251136`|`48960`|`27990186772339308295618560`|
|`p1_mem_r8_ab4`|`20417678259467866112000`|`360`|`7350364173408431800320000`|
|`p1_mem_r8_ab6`|`676474512198351666912256`|`1512`|`1022829462443907720371331072`|
|`p1_mem_r8_ab8`|`490024278227228786688`|`6120`|`2998948582750640174530560`|
|`p1_mem_w1_ab5`|`5104419564866966528000`|`158`|`806498291248980711424000`|
|`p1_mem_w1_ab8`|`20417678259467866112000`|`1278`|`26093792815599932891136000`|
|`p1_mem_w32_ab13`|`582320680822470855808`|`802814`|`467495195053811117634643712`|
|`p1_mem_w32_ab4`|`5104419564866966528000`|`1566`|`7993521038581669582848000`|
|`p1_mem_w32_ab6`|`7174999717693596498944`|`6270`|`44987248229938850048378880`|
|`p1_mem_w32_ab8`|`10208839129733933056000`|`25086`|`256098938408505444642816000`|
|`p1_mem_w64_ab6`|`10578513588073884552`|`12414`|`131321667682349202828528`|
|`p1_mem_w64_ab7`|`163341426075742928896`|`24830`|`4055767609460696924487680`|
|`p1_mem_w64_ab8`|`164617530966959670528`|`49662`|`8175235822881151157761536`|
|`p1_mem_w8_ab4`|`10208839129733933056000`|`414`|`4226459399709848285184000`|
|`p1_mem_w8_ab6`|`1348739852122991581243716`|`1662`|`2241605634228412008027055992`|
|`p1_mem_w8_ab8`|`2552209782433483264`|`6654`|`16982403892312397638656`|

#### C95-p1a: `p1_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`, Section 2.1 `MUX2` = `3 g/bit`) — Final-block overshoot: `P1_SUB_STOP()` is evaluated once per 9-outer block, so every cap-controlled event class may run one block past its nominal threshold; each `mult` below equals the nominal threshold sum plus `N_SUB * 9 * M_outer`, with `M_outer` the structural per-outer maximum read from the exhibited source: quad `2,688,085`, pair17 `2,432,696,320`, pair18 `4,362,392,064`, ex1 `8,665,432,320`, inc_hi19 `179,206`, inc_hi29 `739,875,243`, inc_hi28 `290,826,138`, eq17_leaf `9 * 2^29`, f13_pair `31 * 9 * 2^29`, f13_ex1 `506 * 9 * 2^29`, f13_leaf entry calls `9 * 2^34`. The same mults carry into C95-p1b, C95-p1c and the `p1_bool_*` components.
|Source Region|C Lines|`dc`/`wb` Per-Bit Circuit Breakdown|Enforced `mult`|`dc`/it|`wb`/it|`mult*dc`|`mult*wb`|
|---|---|---|---:|---:|---:|---:|---:|
|`D0_p1_win_ctrl`|`L1015-L1022`|win loop/sub break/done flags; 10 u64/u32 ctr resets|`1`|`16`|`2048`|`16`|`2048`|
|`D0_p1_sub_loop`|`L1009-L1014`|sub<N_SUB, 2 break conds, blk loop; 11 ctr/LFSR resets|`17179869184`|`7`|`1024`|`120259084288`|`17592186044416`|
|`D0a_p1_turboshake128`|`L293-L298`|256b ctr bump carry; 25x64b g_ts_0..24 state|`1208937925091584219240160`|`2`|`1600`|`2417875850183168438480320`|`1934300680146534750784256000`|
|`D1_blk_loop`|`L1009-L1014`|P1_SUB_STOP() 9-way OR + blk/sub cond; 4x64b+hi ctr updates|`1208925819614629174706176`|`12`|`1024`|`14507109835375550096474112`|`1237940039285380274899124224`|
|`D1_eval_outer`|`L996-L1004`|straight-line SSA; 25x32b + 4x32b rhs15_0..3 = 928b|`10880332376531662572355584`|`0`|`928`|`0`|`10096948445421382867145981952`|
|`D2_v6_quad`|`L970-L995`|8 nodes incl. b3 2-iter f4 wrapper; tog<=3+lo4+dos2|`5373317426560048920621219840`|`11`|`10`|`59106491692160538126833418240`|`53733174265600489206212198400`|
|`D2_v6_pair17`|`L946-L958`|5 nodes(b16,17,21,27 optA,28): eq4+2 if+2 loop; lo4+dos1|`7135061220693067567579791360`|`5`|`6`|`35675306103465337837898956800`|`42810367324158405405478748160`|
|`D2_v6_pair18`|`L944-L993`|13 nodes incl. b7 2-iter d6 wrapper & b19/b26(dc=7)|`13697555752630178696474394624`|`7`|`6`|`95882890268411250875320762368`|`82185334515781072178846367744`|
|`D2_v6_ex1`|`L944-L993`|inlined ex1: eq4(1)+if(qx0>>8)(1); ex1_lo4|`6947876946185520088570920960`|`2`|`4`|`13895753892371040177141841920`|`27791507784742080354283683840`|
|`D2_v6_inc_hi19`|`L970-L995`|g_p1_q_hi bool_inc28 (mult>=M_Q/15)|`631752786599904720726261760`|`0`|`28`|`0`|`17689078024797332180335329280`|
|`D2_v6_inc_hi29`|`L946-L993`|p15_hi+ex1_hi bool_inc36 (mult>=(M_P15+M_EX1)/15)|`1710790066818905352903327744`|`0`|`36`|`0`|`61588442405480592704519798784`|
|`D2_v6_inc_hi28`|`L944-L993`|p16_hi bool_inc36 (mult>=M_P16/15)|`1409159790520964797157081088`|`0`|`36`|`0`|`50729752458754732697654919168`|
|`D3a_eq17_leaf`|`L927-L931`|straight-line leaf; 27x32b g_f14_* stores|`12861474047513448379580416`|`4`|`864`|`51445896190053793518321664`|`11112313577051619399957479424`|
|`D3c_f13_pair`|`L922-L926`|5 dfs_f13_b* nodes: 2 if(r>>7)+2 while; cw<=4+br1+ctr|`19754686173354229334278144`|`5`|`64`|`98773430866771146671390720`|`1264299915094670677393801216`|
|`D3d_f13_ex1`|`L922-L926`|inlined bool_f13_step_w: if(rx>>7); g_win_f13_ex|`26187570205979833966526464`|`2`|`64`|`52375140411959667933052928`|`1676004493182709373857693696`|
|`D3b_f13_leaf`|`L917-L921`|n_f14<CAP && !win_done; g_surv_f14(28x32b)+n_f14|`23907122345045427650272`|`8`|`1024`|`191256978760363421202176`|`24480893281326517913878528`|
|`D5_close_eq13`|`L683-L693`|eq13 bitwave+extract(<=4096 iters)+i13 loop|`142025517848755936`|`4194368`|`8389632`|`595707287248250737768448`|`1191541829360493960855552`|
|`D6_ext12_r12`|`L691-L699`|eq12 bitwave+extract(<=32)+i12 loop|`18254991061454436`|`4194368`|`8388608`|`76568150348450519816448`|`153133964058045173465088`|
|`D7a_rch_dp`|`L574-L613`|8-state backward DP(b=31..0, 8 states, 2x2 bits)|`568102071395023744`|`3200`|`65536`|`1817926628464075980800`|`37231137350944276086784`|
|`D7b_rch_dfs`|`L574-L613`|DFS step incl. post-cap 1-iter return(HI=28)|`517076936135262468992`|`64`|`512`|`33092923912656798015488`|`264743391301254384123904`|
|`D8_s3_r8_f7_ver`|`L614-L765`|scan_ch_s0_all+count_f7_v16+verify_phase1_core_r42|`1276104891216741632`|`80000`|`160000`|`102088391297339330560000`|`204176782594678661120000`|
|**SUM**|—|—|—|`dc=204780961941220705988995126736`|`wb=363875795649883011597924958208`|`3*(dc+wb)=1705970272773311152760760254832`|`+fr=79020376326482517127544545440=1784990649099793669888304800272`|

#### C95-p1b: `p1` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`, Section 2.1)
|Function|`K_f`|`W_a`|`W_r`|Calls|g/call|Total|
|---|---:|---:|---:|---:|---:|---:|
|`dfs_L_b*` (26 `K_f=1` nodes, `L944-L994`)|`1`|`128`|`0`|`26205934399883295184675405824`|`3`|`78617803199649885554026217472`|
|`dfs_f13_b*` (5 `K_f=1` nodes, `L922-L926`)|`1`|`64`|`0`|`19754686173354229334278144`|`3`|`59264058520062688002834432`|
|`eq17_leaf_v13` (`L927`)|`1`|`0`|`0`|`12861474047513448379580416`|`3`|`38584422142540345138741248`|
|`f13_leaf_v13` (`L917`)|`1`|`0`|`0`|`23907122345045427650272`|`3`|`71721367035136282950816`|
|`phase1_eval_outer` (`L1004`, 9 calls/blk)|`9`|`0`|`0`|`10880332376531662572355584`|`27`|`293768974166354889453600768`|
|`phase1_run_subwindow` (`L1009`)|`1`|`0`|`0`|`17179869184`|`3`|`51539607552`|
|`phase1_run_window` (`L1015`, per sub equiv.)|`1`|`0`|`32`|`17179869184`|`96`|`1649267441664`|
|`bitwave_lsb_exists_full` (`L541`)|`2`|`416`|`32`|`160280508910210372`|`1446`|`231765615884164197912`|
|`extract_lsbeq_fiber` (`L543`)|`2`|`576`|`32`|`160280508910210372`|`1926`|`308700260161065176472`|
|`find_rch_exact` (`L574`, `1446<=3030`)|`2`|`288`|`96`|`568102071395023744`|`3030`|`1721349276326921944320`|
|`scan_ch_s0_all` (`L614`)|`2`|`352`|`32`|`39878277850523176`|`1254`|`50007360424556062704`|
|`count_f7_v16` (`L659`)|`1`|`0`|`160`|`159513111402092704`|`483`|`77044832807210776032`|
|`verify_phase1_core_r42` (`L664`)|`1`|`128`|`288`|`1276104891216741632`|`867`|`1106382940684914994944`|
|`phase1_close_f14_survivor` (`L683`)|`1`|`0`|`32`|`142025517848755936`|`99`|`14060526267026837664`|
|`turboshake128_block_1344` (`L293`, `L1012+L919`)|`3`|`0`|`0`|`1208937925091584219240160`|`9`|`10880441325824257973161440`|
|**SUM_FRAMES**|—|—|—|—|—|**`79020376326482517127544545440`**|
*(Completeness: every Phase-1 function in `r42_9344_k2b4_dw6_m192_v2.c` — `L293-L298`, `L541-L727`, `L917-L1021` — is partitioned across `D0..D8`, `p1_bool_*`, and `C95-p1b`; `dfs_L_b3` and `dfs_L_b7` use 2-iter loops so every `dfs_L_b*` callee keeps `K_f = 1`; zero uncharged branches, loops, calls, or global writes.)*

#### C95-p1b2: `find_rch_exact()` `D7a_rch_dp` / `D7b_rch_dfs` Per-Unit Worst-Case Bounds
- Stack locals: `dp[33],val[33],stk_s[33],stk_w[33]` (`u8`, `ab6`), `stk_a[33]` (`u32`, `ab6`), static frame `312 B`.
- `D7a_rch_dp` (`mult = 568102071395023744`): `ucompare=2304, dc=3200, wb=65536, and=16384, sub=8192, xor=3072, or=4096, add=2048, eq=4096, r8_ab6=128, w8_ab6=128, w32_ab6=4`.
- `D7b_rch_dfs` (`mult = 517076936135262468992`, `P1_CAP_RCH_HI = 28`): `dc=64, wb=512, add=16, and=32, eq=12, or=8, sub=16, ucomp=8, xor=16, i64_add=2, i64_eq=2, i64_ucmp=2, r8_ab6=8, w8_ab6=8, r32_ab6=4, w32_ab6=4`.

#### C95-p1c: `p1_*` Category-Count Derivation (Explicit `mult * ops/iter` == Ledger)
|Bank Class (`g_arena.c.*`, 32B aligned)|Width / Addr Bits|Ledger Categories|
|---|---|---|
|`40x w256_u32_t[192]` (incl. `C6B=c6+2`, `CH54B=~cb`)|`w=32, ab=8`|`p1_mem_{r,w}32_ab8`, `p2_mem_{r,w}32_ab8`|
|`g_c_KEY[192]` (`w256_u64_t`)|`w=64, ab=8`|`p1_mem_{r,w}64_ab8` (`D8`: `R64=192, W64=1, eq64=384`)|
|`g_c_F4[192]`, `g_c_D6[192]` (`w256_u1_t`, billed `w=8`)|`w=8, ab=8`|`p1_mem_{r,w}8_ab8` (`D8`: `R8=384, W8=2`), `p2_mem_r8_ab8`|

|Category|Sum / Win|Terms (`region:mult*ops=prod`)|
|---|---:|---|
|`p1_int32_add`|`13597645115701463741354896`|D0_p1_win_ctrl:1*16=16+D0_p1_sub_loop:17179869184*1=17179869184+D1_blk_loop:1208925819614629174706176*1=1208925819614629174706176+D5_close_eq13:142025517848755936*75661428=10745853492876362141236608+D6_ext12_r12:18254991061454436*75497536=1378206844841834494269696+D8_s3_r8_f7_ver:1276104891216741632*200001=255222254348239543141632+D7a_rch_dp:568102071395023744*2048=1163473042217008627712+D7b_rch_dfs:517076936135262468992*16=8273230978164199503872|
|`p1_int32_and`|`208807932118650142597782400`|D3a_eq17_leaf:12861474047513448379580416*14=180060636665188277314125824+D5_close_eq13:142025517848755936*177787412=25250349256290125281077632+D6_ext12_r12:18254991061454436*171969664=3139304679161322710229504+D8_s3_r8_f7_ver:1276104891216741632*260000=331787271716352824320000+D7a_rch_dp:568102071395023744*16384=9307784337736069021696+D7b_rch_dfs:517076936135262468992*32=16546461956328399007744|
|`p1_int32_equal`|`9495777438850714821822704`|D0_p1_win_ctrl:1*16=16+D3b_f13_leaf:23907122345045427650272*1=23907122345045427650272+D5_close_eq13:142025517848755936*58724352=8340356503132626347753472+D6_ext12_r12:18254991061454436*58720256=1071937748406316214255616+D8_s3_r8_f7_ver:1276104891216741632*40000=51044195648669665280000+D7a_rch_dp:568102071395023744*4096=2326946084434017255424+D7b_rch_dfs:517076936135262468992*12=6204923233623149627904|
|`p1_int32_or`|`60031498470435719152679424`|D3a_eq17_leaf:12861474047513448379580416*4=51445896190053793518321664+D5_close_eq13:142025517848755936*53217344=7558220840135384618153984+D6_ext12_r12:18254991061454436*50333056=918829487375685568636416+D8_s3_r8_f7_ver:1276104891216741632*80000=102088391297339330560000+D7a_rch_dp:568102071395023744*4096=2326946084434017255424+D7b_rch_dfs:517076936135262468992*8=4136615489082099751936|
|`p1_int32_select`|`4275785906644762196789504`|D5_close_eq13:142025517848755936*26871008=3816368826318063546303488+D6_ext12_r12:18254991061454436*25166656=459417080326698650486016|
|`p1_int32_subtract`|`394139244893443473575790784`|D3a_eq17_leaf:12861474047513448379580416*30=385844221425403451387412480+D3b_f13_leaf:23907122345045427650272*2=47814244690090855300544+D5_close_eq13:142025517848755936*50429992=7162345728908619062432512+D6_ext12_r12:18254991061454436*50331648=918803784348271040790528+D8_s3_r8_f7_ver:1276104891216741632*120000=153132586946008995840000+D7a_rch_dp:568102071395023744*8192=4653892168868034510848+D7b_rch_dfs:517076936135262468992*16=8273230978164199503872|
|`p1_int32_ucompare`|`4134825543968694764091344`|D0_p1_win_ctrl:1*16=16+D5_close_eq13:142025517848755936*25301154=3593409499021122645150144+D6_ext12_r12:18254991061454436*25165952=459404228812991386563072+D8_s3_r8_f7_ver:1276104891216741632*60000=76566293473004497920000+D7a_rch_dp:568102071395023744*2304=1308907172494134706176+D7b_rch_dfs:517076936135262468992*8=4136615489082099751936|
|`p1_int32_xor`|`84536610166607830632050240`|D3a_eq17_leaf:12861474047513448379580416*6=77168844285080690277482496+D5_close_eq13:142025517848755936*45156638=6413394896258810552303168+D6_ext12_r12:18254991061454436*41944576=765697859956496261339136+D8_s3_r8_f7_ver:1276104891216741632*140000=178654684770343828480000+D7a_rch_dp:568102071395023744*3072=1745209563325512941568+D7b_rch_dfs:517076936135262468992*16=8273230978164199503872|
|`p1_int64_add`|`68500730308911852362925036`|D0_p1_win_ctrl:1*4=4+D0a_p1_turboshake128:1208937925091584219240160*4=4835751700366336876960640+D1_blk_loop:1208925819614629174706176*4=4835703278458516698824704+D3a_eq17_leaf:12861474047513448379580416*1=12861474047513448379580416+D3c_f13_pair:19754686173354229334278144*1=19754686173354229334278144+D3d_f13_ex1:26187570205979833966526464*1=26187570205979833966526464+D3b_f13_leaf:23907122345045427650272*1=23907122345045427650272+D5_close_eq13:142025517848755936*4098=582020572144201825728+D6_ext12_r12:18254991061454436*34=620669696089450824+D8_s3_r8_f7_ver:1276104891216741632*16=20417678259467866112+D7b_rch_dfs:517076936135262468992*2=1034153872270524937984+D3b_f13_ts128:142025517848755936*4=568102071395023744|
|`p1_int64_and`|`2566924234767397676301312`|D0a_p1_turboshake128:1208937925091584219240160*2=2417875850183168438480320+D5_close_eq13:142025517848755936*1049376=149038169818056109095936+D6_ext12_r12:18254991061454436*544=9930715137431213184+D3b_f13_ts128:142025517848755936*2=284051035697511872|
|`p1_int64_equal`|`4301190726949355351846120`|D0_p1_win_ctrl:1*4=4+D0a_p1_turboshake128:1208937925091584219240160*3=3626813775274752657720480+D5_close_eq13:142025517848755936*4198434=596284763003823779404224+D6_ext12_r12:18254991061454436*4194337=76567584443727614728932+D8_s3_r8_f7_ver:1276104891216741632*384=490024278227228786688+D7b_rch_dfs:517076936135262468992*2=1034153872270524937984+D3b_f13_ts128:142025517848755936*3=426076553546267808|
|`p1_int64_or`|`204959632545293663266688`|D5_close_eq13:142025517848755936*1442880=204925779193612964935680+D6_ext12_r12:18254991061454436*736=13435673421230464896+D8_s3_r8_f7_ver:1276104891216741632*16=20417678259467866112|
|`p1_int64_select`|`149042971556908413577216`|D5_close_eq13:142025517848755936*1049344=149033625001484948905984+D6_ext12_r12:18254991061454436*512=9346555423464671232|
|`p1_int64_ucompare`|`10906479770589212402967540`|D0_p1_win_ctrl:1*4=4+D0_p1_sub_loop:17179869184*2=34359738368+D1_blk_loop:1208925819614629174706176*9=10880332376531662572355584+D3b_f13_leaf:23907122345045427650272*1=23907122345045427650272+D5_close_eq13:142025517848755936*8196=1164041144288403651456+D6_ext12_r12:18254991061454436*68=1241339392178901648+D8_s3_r8_f7_ver:1276104891216741632*32=40835356518935732224+D7b_rch_dfs:517076936135262468992*2=1034153872270524937984|
|`p1_mem_r1_ab5`|`20417678259467866112000`|D8_s3_r8_f7_ver:1276104891216741632*16000=20417678259467866112000|
|`p1_mem_r1_ab8`|`20417678259467866112000`|D8_s3_r8_f7_ver:1276104891216741632*16000=20417678259467866112000|
|`p1_mem_r32_ab13`|`582320680822470855808`|D5_close_eq13:142025517848755936*4096=581736521108504313856+D6_ext12_r12:18254991061454436*32=584159713966541952|
|`p1_mem_r32_ab4`|`5104419564866966528000`|D8_s3_r8_f7_ver:1276104891216741632*4000=5104419564866966528000|
|`p1_mem_r32_ab6`|`7172727309408016403968`|D8_s3_r8_f7_ver:1276104891216741632*4000=5104419564866966528000+D7b_rch_dfs:517076936135262468992*4=2068307744541049875968|
|`p1_mem_r32_ab8`|`25522097824334832640000`|D8_s3_r8_f7_ver:1276104891216741632*4000=5104419564866966528000+D8_s3_r8_f7_ver:1276104891216741632*16000=20417678259467866112000|
|`p1_mem_r64_ab6`|`672275758157719078005640`|D5_close_eq13:142025517848755936*4194370=595707571299286435280320+D6_ext12_r12:18254991061454436*4194370=76568186858432642725320|
|`p1_mem_r64_ab7`|`326682852151485857792`|D8_s3_r8_f7_ver:1276104891216741632*256=326682852151485857792|
|`p1_mem_r64_ab8`|`571694991265100251136`|D8_s3_r8_f7_ver:1276104891216741632*256=326682852151485857792+D8_s3_r8_f7_ver:1276104891216741632*192=245012139113614393344|
|`p1_mem_r8_ab4`|`20417678259467866112000`|D8_s3_r8_f7_ver:1276104891216741632*16000=20417678259467866112000|
|`p1_mem_r8_ab6`|`676474512198351666912256`|D5_close_eq13:142025517848755936*4194304=595698197615108417388544+D6_ext12_r12:18254991061454436*4194304=76566982029022586732544+D7a_rch_dp:568102071395023744*128=72717065138563039232+D7b_rch_dfs:517076936135262468992*8=4136615489082099751936|
|`p1_mem_r8_ab8`|`490024278227228786688`|D8_s3_r8_f7_ver:1276104891216741632*384=490024278227228786688|
|`p1_mem_w1_ab5`|`5104419564866966528000`|D8_s3_r8_f7_ver:1276104891216741632*4000=5104419564866966528000|
|`p1_mem_w1_ab8`|`20417678259467866112000`|D8_s3_r8_f7_ver:1276104891216741632*16000=20417678259467866112000|
|`p1_mem_w32_ab13`|`582320680822470855808`|D5_close_eq13:142025517848755936*4096=581736521108504313856+D6_ext12_r12:18254991061454436*32=584159713966541952|
|`p1_mem_w32_ab4`|`5104419564866966528000`|D8_s3_r8_f7_ver:1276104891216741632*4000=5104419564866966528000|
|`p1_mem_w32_ab6`|`7174999717693596498944`|D8_s3_r8_f7_ver:1276104891216741632*4000=5104419564866966528000+D7a_rch_dp:568102071395023744*4=2272408285580094976+D7b_rch_dfs:517076936135262468992*4=2068307744541049875968|
|`p1_mem_w32_ab8`|`10208839129733933056000`|D8_s3_r8_f7_ver:1276104891216741632*4000=5104419564866966528000+D8_s3_r8_f7_ver:1276104891216741632*4000=5104419564866966528000|
|`p1_mem_w64_ab6`|`10578513588073884552`|D5_close_eq13:142025517848755936*66=9373684178017891776+D6_ext12_r12:18254991061454436*66=1204829410055992776|
|`p1_mem_w64_ab7`|`163341426075742928896`|D8_s3_r8_f7_ver:1276104891216741632*128=163341426075742928896|
|`p1_mem_w64_ab8`|`164617530966959670528`|D8_s3_r8_f7_ver:1276104891216741632*128=163341426075742928896+D8_s3_r8_f7_ver:1276104891216741632*1=1276104891216741632|
|`p1_mem_w8_ab4`|`10208839129733933056000`|D8_s3_r8_f7_ver:1276104891216741632*8000=10208839129733933056000|
|`p1_mem_w8_ab6`|`1348739852122991581243716`|D5_close_eq13:142025517848755936*8388609=1191396537255734683533024+D6_ext12_r12:18254991061454436*8388609=153133982313036234919524+D7a_rch_dp:568102071395023744*128=72717065138563039232+D7b_rch_dfs:517076936135262468992*8=4136615489082099751936|
|`p1_mem_w8_ab8`|`2552209782433483264`|D8_s3_r8_f7_ver:1276104891216741632*2=2552209782433483264|

### Table 3.4: Phase-2 Per-Macro-Window (`M_max = 192`, `ab = 8`, `lam = 186.0`, `B_MACRO_P2_TOT = 1708050730081414` g/macro)
|Category|Count / Macro|Cap (g)|Gates / Macro|
|---|---:|---:|---:|
| `p2_int32_add` | `3508116873396` | `154` | `540249998502984` |
| `p2_int32_and` | `945709650176` | `32` | `30262708805632` |
| `p2_int32_equal` | `263500000` | `63` | `16600500000` |
| `p2_int32_not_equal` | `115000000` | `63` | `7245000000` |
| `p2_int32_or` | `52099996352` | `32` | `1667199883264` |
| `p2_int32_select` | `412500000` | `96` | `39600000000` |
| `p2_int32_subtract` | `1399500000` | `154` | `215523000000` |
| `p2_int32_ucompare` | `17822156972` | `125` | `2227769621500` |
| `p2_int32_xor` | `1772433226112` | `32` | `56717863235584` |
| `p2_int64_add` | `1048576` | `314` | `329252864` |
| `p2_int64_and` | `524288` | `64` | `33554432` |
| `p2_int64_equal` | `786434` | `127` | `99877118` |
| `p2_int64_ucompare` | `68719476738` | `253` | `17386027614714` |
| `p2_mem_r32_ab8` | `1402248736` | `24480` | `34327049057280` |
| `p2_mem_r8_ab8` | `736000000` | `6120` | `4504320000000` |
| `p2_mem_w32_ab8` | `384` | `25086` | `9633024` |
| `target_compressions` (`compress42_reg`, disjoint) | `6` (`6 * 53264028698058177510440960`) | `72913` | `437478` |

#### C95-p2a: `p2_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`, Section 2.1 `MUX2` = `3 g/bit`)
|Source Region|C Lines|`dc`/`wb` Per-Bit Circuit Breakdown|Enforced `mult`|`dc`/it|`wb`/it|`mult*dc`|`mult*wb`|
|---|---|---|---:|---:|---:|---:|---:|
|`A1_macro_win_ctrl`|`L1162-L1172`|`lv0..5`(+64b)+fill<=191+kw+while+`4x(n_si=0,si_open=1)`|`1`|`1048704`|`33555012`|`1048704`|`33555012`|
|`A2_s15_hoist_preload`|`L1116-L1130`|r=0..14 hoist + `192*(6*32+2*8)=39936b` core preload|`262144`|`1`|`39936`|`262144`|`10468982784`|
|`A2a_p2_turboshake128`|`L293-L298`|256b ctr bump carry (`dc=2`); `25x64b g_ts_0..24` (`1600b`)|`262144`|`2`|`1600`|`524288`|`419430400`|
|`A3_sweep_r15_41`|`L1131-L1161`|`cvi` loop(3)+4 `si_open` ifs+192 `if(_p0)`=`199`; `64+4*(192+64+1)=1092b`|`17179869184`|`199`|`1092`|`3418793967616`|`18760417148928`|
|`A3_s1_stage`|`L1140-L1155`|`if(_p1&so2)`(`1`); `cs0(3)+cs1(3)+w5(1)<=9b`|`1682252790689`|`1`|`9`|`1682252790689`|`15140275116201`|
|`A3_s2_stage`|`L1140-L1155`|`if(_p2&so3)`(`1`); `cs1+w5+cs2+w9+w10<=12b`|`849372732648`|`1`|`12`|`849372732648`|`10192472791776`|
|`A3_s3_stage`|`L1140-L1155`|`if(_p3&so4)`(`1`); `cs2+w9+cs3+w12+w13<=12b`|`163895952207`|`1`|`12`|`163895952207`|`1966751426484`|
|`A3_s4_stage`|`L1140-L1155`|`if(_p4&wo)`(`1`); live pass regs (`<=12b`)|`70866960575`|`1`|`12`|`70866960575`|`850403526900`|
|`A4a_w7_single`|`L1099-L1101`|single-core guard `ci<ncores && n_w7<CAP` (`<=8`); `<=128b`|`126000000`|`8`|`128`|`1008000000`|`16128000000`|
|`A4b_w7_f67_verify`|`L1102-L1108`|3 ifs+confirm ret(`<=12`); `n_f67+cv1+temps<=2048b`|`126000000`|`12`|`2048`|`1512000000`|`258048000000`|
|`A4c_confirm_bridge`|`L1064-L1098`|11 guard ifs(`<=32`); `ml/mr/hl/hr+OUT_W(Table 2.4)<=9792b`|`11500000`|`32`|`9792`|`368000000`|`112608000000`|
|**SUM**|—|—|—|`dc=6188072238871`|`wb=47308025978485`|`3*(dc+wb)=160488294652068`|`+fr=26004920834628=186493215486696`|

#### C95-p2b: `p2` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`, Section 2.1)
|Function|`K_f`|`W_a`|`W_r`|Calls|g/call|Total|
|---|---:|---:|---:|---:|---:|---:|
|`compress42_reg` (`L299`)|`2`|`768`|`256`|`6`|`3846`|`23076`|
|`confirm_candidate_r42` (`L1064`)|`1`|`800`|`32`|`11500000`|`99`|`1138500000`|
|`check_w7_hit_r42` (`L1099`, `192` sites, `b0` invariant)|`192`|`327`|`32`|`126000000`|`206379`|`26003754000000`|
|`run_window_r42` (`L1116`)|`1`|`0`|`32`|`262144`|`99`|`25952256`|
|`turboshake128_block_1344` (`L293`)|`3`|`0`|`0`|`262144`|`9`|`2359296`|
|**SUM_FRAMES**|—|—|—|—|—|**`26004920834628`**|
*(Completeness: every Phase-2 line in `r42_9344_k2b4_dw6_m192_v2.c` — `L293-L309`, `L1022-L1172` — is covered by `A1..A4c`, `p2_bool_*`, `Table 2.4`, `Table 2.5`, and `C95-p2b`; `g_macro_n_w7` strictly increments by 1 per call under `ci < g_ncores && g_macro_n_w7 < CAP_W7`, and `g_macro_n_s1..s4` bound `S1..S4` executions `<= CAP_Si + 191`.)*

#### C95-p2c: `p2_*` Category-Count Derivation (Explicit `mult * ops/iter` == Ledger)
|Category|Sum / Macro|Terms (`region:mult*ops=prod`)|
|---|---:|---|
|`p2_int32_add`|`3508116873396`|A1_macro_win_ctrl:1*262548=262548+A2_s15_hoist_preload:262144*148=38797312+A3_sweep_r15_41:17179869184*204=3504693313536+A4a_w7_loop_scan:126000000*2=252000000+A4b_w7_f67_verify:126000000*14=1764000000+A4c_confirm_bridge:11500000*119=1368500000|
|`p2_int32_and`|`945709650176`|A2_s15_hoist_preload:262144*49=12845056+A3_sweep_r15_41:17179869184*55=944892805120+A4b_w7_f67_verify:126000000*2=252000000+A4c_confirm_bridge:11500000*48=552000000|
|`p2_int32_equal`|`263500000`|A4b_w7_f67_verify:126000000*2=252000000+A4c_confirm_bridge:11500000*1=11500000|
|`p2_int32_not_equal`|`115000000`|A4c_confirm_bridge:11500000*10=115000000|
|`p2_int32_or`|`52099996352`|A1_macro_win_ctrl:1*192=192+A2_s15_hoist_preload:262144*32=8388608+A3_sweep_r15_41:17179869184*3=51539607552+A4c_confirm_bridge:11500000*48=552000000|
|`p2_int32_select`|`412500000`|B1_w7_l1505:126000000*3=378000000+B2_confirm_l1479:11500000*3=34500000|
|`p2_int32_subtract`|`1399500000`|A4b_w7_f67_verify:126000000*7=882000000+A4c_confirm_bridge:11500000*45=517500000|
|`p2_int32_ucompare`|`17822156972`|A1_macro_win_ctrl:1*263500=263500+A2_s15_hoist_preload:262144*2=524288+A3_sweep_r15_41:17179869184*1=17179869184+A4a_w7_loop_scan:126000000*3=378000000+A4b_w7_f67_verify:126000000*2=252000000+A4c_confirm_bridge:11500000*1=11500000|
|`p2_int32_xor`|`1772433226112`|A2_s15_hoist_preload:262144*140=36700160+A3_sweep_r15_41:17179869184*103=1769526525952+A4b_w7_f67_verify:126000000*10=1260000000+A4c_confirm_bridge:11500000*140=1610000000|
|`p2_int64_add`|`1048576`|A2a_p2_turboshake128:262144*4=1048576|
|`p2_int64_and`|`524288`|A2a_p2_turboshake128:262144*2=524288|
|`p2_int64_equal`|`786434`|A1_macro_win_ctrl:1*2=2+A2a_p2_turboshake128:262144*3=786432|
|`p2_int64_ucompare`|`68719476738`|A1_macro_win_ctrl:1*2=2+A3_cap_update:17179869184*4=68719476736|
|`p2_mem_r32_ab8`|`1402248736`|A2_s15_hoist_preload:262144*144=37748736+A4b_w7_f67_verify:126000000*8=1008000000+A4c_confirm_bridge:11500000*31=356500000|
|`p2_mem_r8_ab8`|`736000000`|A4c_confirm_bridge:11500000*64=736000000|
|`p2_mem_w32_ab8`|`384`|A1_macro_win_ctrl:1*384=384|

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Live `524,295`-Outer Compiled Census
- **Exact `size -A` Allocatable Runtime Footprint:** `.text = 489254`, `.data = 0`, `.bss = 491008` (align `32`), `.rodata = 52`, `.rodata.cst16 = 688`, `.note.gnu.property = 32`, `.eh_frame = 0` -> `elf_alloc = 981034 B`.
- **Deepest Call-Chain Stack (`.su`) + Regs:** Phase-0 = `800 B`, Phase-1 (all DFS frames) = `9720 B`, Phase-2 = `18232 B` (`run_window_r42 = 17104 B`); `deepest_stack = 18232 B`, `regs = 512 B` -> **`PEAK_RAM = 999778 B <= 1,048,576 B` (`48798 B` spare)**; `nm -u` EMPTY.

### Table 4.1: Level-1 Sub-Window (`SUB_P1_OUT = 9 * 2^46`) Live `524,295`-Outer `f9fe_9344_k2b4_dw6_m192` Compiled C Census (`bad = 0` on `594,620` `eq17` hits)
|Counter|Macro|Stride|Live Mean (524K)|Reserve `MEAN_*`|`sd_blk_out`|`P1_SUB_CAP`|
|---|---|---:|---:|---:|---:|---:|
|`quad`|`P1_SUB_CAP_Q_HI`|`15`|`478.553429`|`488.0`|`190.787421`|`20851215914762658`|
|`pair17`|`P1_SUB_CAP_P17_HI`|`15`|`634.899808`|`648.0`|`323.056425`|`27687680149111069`|
|`pair18`|`P1_SUB_CAP_P18_HI`|`15`|`1218.850914`|`1244.0`|`565.498581`|`53153509422058914`|
|`ex1`|`P1_SUB_CAP_EX1_HI`|`15`|`618.172889`|`631.0`|`273.660727`|`26961305824211554`|
|`eq17`|`P1_SUB_CAP_EQ17`|`1`|`1.134133`|`1.168`|`2.568417`|`748592833661152`|
|`f13_pair`|`P1_SUB_CAP_F13_P`|`1`|`1.739050`|`1.792`|`4.021943`|`1148525991370534`|
|`f13_ex1`|`P1_SUB_CAP_F13_EX`|`1`|`2.275274`|`2.344`|`5.747304`|`1502313015498064`|
*(Branch balance: `B0=149,286`, `B1=149,272`, `B2=149,882`, `B3=146,180`, `why=0x0`; H8 Block First-Hit Chebyshev union = `1.434e-10 << 8.000e-05`.)*

### Table 4.2: Complete Cap-Loss Budget (`<< 8.000e-05`) & Analytic `Var(N_Si) <= M * mu_Si` Bound
- `P1_SUB_CAP_*` (7 counters, Table 4.1): `1.434e-10` (`524,295`-outer census, every 9-outer `TurboSHAKE128` block runs uncapped).
- `P1_CAP_F14`: `142025517848755936` (`1.50x` `E[F14] = 9.468e+16`), `P1_CAP_EQ12`: `18254991061454436`, `P1_CAP_R11..F7`: `19939138925261588` (`R8 = 8*R11`, `F7 = 64*R11 = D8`).
- `D7a_rch_dp` + `D7b_rch_dfs` (`P1_CAP_RCH_HI = 28`, `D7b_mult = 517076936135262468992`): 80-state transfer-matrix Chebyshev `<= 8.24e-16` indep / `<= 6.4e-13` corr (`1,000/1,000` compiled C PASS).
- **4-Branch Stage-Pass Probabilities & Variance Proof (`H7`):** Exhaustive `4 x 2^15 = 131,072` `(f4, d6, w[0..14])` enumeration in `verify_r42_f9fe_h7_overflow.py` (`exact_2p15_ok = 1, ovf = 0`) proves exact rates: `p_S1 = Pr[w4=f4] = 1/2`, `p_S2 = Pr[w4=f4, w7=d6] = 1/4`, `p_S3 = p_S2 * (3/4)*(1/2)*(1/2) = 3/64`, and `p_S4 = p_S3 * (1/2)*((2/3) if d6=0 else (5/6))` = `1/64` (`d6=0: B0,B2`) or `5/256` (`d6=1: B1,B3`; worst-case upper bd **`5/256`** across all 4 branches; avg mix `9/512`). Writing `N_Si = sum_d X_d` across draws `d`, each `X_d in [0, M]` (`M = 192`) satisfies `E[X_d^2] <= M * E[X_d]`, so under draw-level `H1` independence `Var(N_Si) = sum_d Var(X_d) <= sum_d E[X_d^2] <= M * mu_Si`, yielding Chebyshev `Pr[N_Si >= CAP_Si] <= M * mu_Si / (CAP_Si - mu_Si)^2`:
  - `S1`: `mu_S1 = 1,649,267,441,664.0`, `CAP_S1 = 1,682,252,790,498` -> **`2.910e-07`**; `S2`: `mu_S2 = 824,633,720,832.0`, `CAP_S2 = 849,372,732,457` -> **`2.587e-07`**; `S3`: `mu_S3 = 154,618,822,656.0`, `CAP_S3 = 163,895,952,016` -> **`3.449e-07`**; `S4`: `mu_S4 = 64,424,509,440.0`, `CAP_S4 = 70,866,960,384` -> **`2.980e-07`**.
  - `W7` (`B3` max `pass=28,672/2^32`): `mu_W7 = 22,020,096.0`, `R42_CAP_W7_MACRO = 126,000,000` -> **`3.910e-07`**; `F67` (`B3` max `F6=18,112, F7=286,392,320`): `mu_F67 = 927,532.5`, `R42_CAP_F67_MACRO = 11,500,000` -> **`1.593e-06`** (`0` dummy slots across `K = 1..191`). **Phase-2 Sum = `3.177e-06 << 8.000e-05`.**

## 5. `25b-CG` Archival 288-Core `DEN = 2^37` Panel, Exact `r=17..41` Invariance & Exact `2^32` 4-Branch Yield
- **Exact `r=17..41` Invariance:** Preserves `A18=0xbe7ef372, E18=0xa557d53a, CORE_XA=0xa2140240, ME4_1=0x201c2000, VE4_1=0x20140000, ME4_2=0x200c2000, VE4_2=0x20040000, C0M=0x58a91495, C0V=0x50a81084, C2M=0x50a11494, C2V=0x40a01084, C4V=0x40000200, K6_SUP=0x40a11494, dW[18]=dW[27]=0x80000000, dW[17]=0x11002000, dW[16]=0xf9fe0000, dW[12]=0x0bfbb998, IMG13={0xffdfd000,0xffe05000}` **100.000% bit-for-bit identical** to the archival 288-core `DEN = 2^37` panel (`raw_sha = 40e8c55bce26fe8b8aa676d23314e3d32ea17776cc9092cad4aba02727e2d86d`).
- **Exact `2^32` 4-Branch Yield & `H4_B = 108.670000`:** `0x1f380f62` and `0xe137ef62` match bit-for-bit on `B13_15(8,192)` (`sum(F_11) = 92,674,176.0`, `optA = 92,451,968.0 = 99.7602%`), with symmetric `F_6` (`18,112/16,960`, avg `17,536`) and `F_7` (`286,343,168/286,392,320`). Total multiplier `4 * (17536/18112) * 0.997602 = 3.863506x` (`+1.949912 b` vs `110.610000` -> `108.660088`, rounded up conservatively to **`108.670000` b/outer**).
- **Exact 4-Branch Mixture 99.0% LCBs (`M_max = 192`, `lam = 186.0`, `P(N>=192) = 3.3963e-01`, `-8e-5` deduction):** `p_os99_288 = 0.405549`, `p_os99_strat = 0.390000`, `p_eb99_bg1 = 0.407275`, `coh_min_p_os99 = 0.392783`. Exact minimal sizing: `R42_G_MACRO` is the smallest multiple of `65,536` at which the binding 99.0% LCB `p_os99_strat` (after the `-8e-5` cap deduction) reaches the `0.39` floor.

## 6. Organizer Public-Seed Trial-0 Verbatim Outputs (All 12 Deterministic Pure-Python Stdlib Scripts)
- `verify_r42_f9fe_binding_path.py` trial 0: `{"messages":16,"back_solve_s6_ok":16,"complete":1}`
- `verify_r42_f9fe_fips_s27_witness.py` trial 0: `{"s28_r27_cancel_eq":1,"r31_cal_wit_ok":1,"dw29_img_eq_d13":1,"complete":1}`
- `verify_r42_f9fe_h11_real.py` trial 0: `{"h11_wins":32,"h11_arr_sum":22,"h11_disp":0.6041,"h11_key_col":0,"h11_bank_uniq8":22,"h11_p2_draws":64,"h11_p2_hits":5,"h11_p2_ovl":0,"h11_ovl_rate":0.0,"h11_p_union_th":0.99682,"complete":1}`
- `verify_r42_f9fe_h1_h2_live.py` trial 0: `{"n_draws":64,"h1_par_err":0,"marg0_lo2":18,"marg1_lo2":14,"joint_lo2":4,"complete":1}`
- `verify_r42_f9fe_h4_bound.py` trial 0: `{"cube_k2b4_tested":64,"cube_k2b4_valid":64,"dw11_dyn_classes":44,"dw11_dyn_ok":1,"w7_k26_k28_ok":1,"b21_dfs_outers":16,"b0_hits":3,"b1_hits":12,"b2_hits":5,"b3_hits":0,"b21_eq17_hits":20,"b21_nodes":26,"h4_b_bound":108.67,"h4_chain_check_ok":1,"complete":1}`
- `verify_r42_f9fe_h6_panel.py` trial 0: `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.405549,"p_os99_strat":0.39,"p_eb99_bg1":0.407275,"coh_min_p_os99":0.392783,"anova_F":3.338102,"tost90_b":0.039038,"f27_given_42r":0.125246,"R_mean":11.85559,"br4_inv_ok":1,"br4_arm_ok":1,"a_g8":0,"r_g8":0,"fail_cnt":0,"complete":1}`
- `verify_r42_f9fe_h6_regen.py` trial 0: `{"regen_cores":32768,"live_f27_draws":4194304,"live_f27_rate":0.125045,"live_f27_lcb99":0.12467,"total_r19_fails":0,"live_anova_F":0.690138,"fresh_p_os99_288":0.415515,"fresh_p_os99_strat":0.399567,"fresh_p_eb99_bg1":0.417921,"fresh_coh_min_p_os99":0.402434,"ctrl_p_os99_288_at_0p125":0.41634,"ctrl_p_os99_strat_at_0p125":0.400359,"fresh_ge_039":1,"complete":1}`
- `verify_r42_f9fe_h7_overflow.py` trial 0: `{"s04_mis":0,"cs_ovf":0,"pop_add_bad":0,"exact_2p15_ok":1,"p_s4_b3":0.01953125,"pooled_core_draws":94332,"dummy_slot_hits":0,"model_le_ucb999":1,"cheb_s1":2.91e-07,"cheb_s2":2.587e-07,"cheb_s3":3.449e-07,"cheb_s4":2.98e-07,"cheb_w7":3.91e-07,"cheb_f67":1.5932e-06,"cheb_sum":3.177e-06,"h7_overflow_ok":1}`
- `verify_r42_f9fe_h8_h10_regen.py` trial 0: `{"outers":9,"quad_tot":842,"pair17_tot":899,"pair18_tot":2289,"ex1_tot":1034,"eq17_tot":0,"f13_p_tot":0,"f13_ex_tot":0,"f14_tot":0,"bdet_viol":0,"trips_h10":0,"cond_eq13_lo4":1,"cond_eq12_lo4":1,"cond_r11_lo2":0,"rch_exact_ok":1,"rch_miss":0}`
- `verify_r42_f9fe_kat.py` trial 0: `{"kat_bad":0,"g_ts128":74624,"g_s0":110,"g_s1":72,"g_s2":106,"g_s3":80,"g_s4":428,"g_pop64":411,"g_add3x_u64":217,"w15_coset_ok":1,"f7_k26_k28_ok":1,"turboshake128_rfc_ok":1,"complete":1}`
- `verify_r42_f9fe_liveslot_macro.py` trial 0: `{"k_retained":186,"unused_slots":6,"n_draws":128,"dummy_slot_hits":0,"planted_unused_blocked":1,"planted_live_hit":1,"old_bug_would_fire":389,"live_guard_ok":1}`
- `verify_r42_f9fe_p8.py` trial 0: `{"hoist42_ok":1,"complete":1,"f15_b21_ok":1,"f15_dw11_classes":64,"f14_8192_z_ok":1,"f13_32_ok":1,"f13_2rhs_16_16":1,"f13_ds0_16_16":1,"dim_joint":39,"b19_b26_ok":1,"w6_w7_2p_ok":1,"w18_w17_s1_ok":1,"all_kat_ok":1}`

## 7. Honest Heuristic Scope & Limitations (`H1..H12`)
- All 12 pure-Python stdlib scripts are deterministic (`PYTHONHASHSEED=0 == 1`), perform 0 file reads and 0 compiler calls, stay within `<= 2.97 s` wall time and `<= 16` numeric-only scalar observations/trial, and total `64852 B <= 65,536 B`. Zero organizer scripts claim a full 42-round collision.
- `H6`: `verify_r42_f9fe_h6_panel.py` verifies archival SHA-256 digest, checks exact `B0..B3` `r=6..18` differential transfer onto the identical `r=17..41` core mask (`br4_inv_ok = 1`), and runs paired Arm A vs Arm R forward 42R FIPS-180-4 compression across ALL 4 branches `B0..B3` (`br4_arm_ok = 1`, `fail_cnt = 0` across all 256 trials). Population transfer from the non-holdout single-branch `B0` archival 288-core `DEN=2^37` panel onto all 4 branches `B0..B3` (including `dW[14]=0xe137ef62`, `dW[6]=0x8153c180`) remains a declared premise (reduced live draw budget vs `DEN=2^37`). H6 (fresh panel): `verify_r42_f9fe_h6_regen.py` derives 32,768 25b-CG cores from the organizer trial-0 seed, draws 128 fresh W27 words per core (4,194,304 draws), and computes the one-sided 99% lower confidence bound on the F_27|42R factor (trial 0: rate 0.125045, LCB99 0.12467). It then evaluates the p_os99 bound over the archival 288 panel rows with the F_27 factor min(0.125, LCB) in place of 0.125 (trial 0: p_os99_288 0.415515, p_os99_strat 0.399567, p_eb99_bg1 0.417921, coh_min 0.402434, `fresh_ge_039 = 1`); the same code at 0.125 reproduces p_os99_288 = 0.41634 and p_os99_strat = 0.400359. The claim's success probability 0.39 stands on the fresh figure: p_os99_288, p_os99_strat and coh_min must be >= 0.39. The per-core SG measure Rc and the 2^37-draw hit count fr remain the archival panel's (declared H6 transfer premise); they are not regenerated.
- `H7`: `verify_r42_f9fe_h7_overflow.py` exhaustively enumerates all `4 x 2^15 = 131,072` `(f4, d6, w[0..14])` tuples through `bool_f6_s0_u..s4_u` (exact `p_S1..S4 = 1/2, 1/4, 3/64, 1/64` for `d6=0` and `1/2, 1/4, 3/64, 5/256` for `d6=1`, `c6p/ncb` roundtrip, 3-bit carry `<= 7`, SWAR `popcnt64` + `add_u64_u8`), runs live draws across all 256 trials (`model_le_ucb999 = 1`, `0` dummy slots across `K = 1..191`). Full-scale `192 * 2^34` Chebyshev via `Var(N_Si) <= M * mu_Si` (Table 4.2, worst-case `B3` sum `3.177e-06 << 8e-5`) is a declared heuristic consequence of `H1`.
- `H8` & `H10`: `verify_r42_f9fe_h8_h10_regen.py` executes 72 complete `B0` outers across 256 trials, observing `bdet_viol = 0, trips_h10 = 0` (computed dynamically), `rch_miss = 0`. Every 9-outer `TurboSHAKE128` block runs uncapped; full-window moment transfer from the `524,295`-outer 4-branch compiled C census remains a declared premise.
- `H11`: `verify_r42_f9fe_h11_real.py` executes live backward core-bank generation and unmodified 42R shared-draw matching across all 256 trials. Campbell Compound-Poisson composition (`N ~ Poisson(186.0)` surviving cores, `M_max = 192, P(N >= 192) = 3.3963e-01`) is a declared heuristic consequence of `H1/H2/H4/H6`.

## Exact exhibited C99 source
File: `r42_9344_k2b4_dw6_m192_v2.c` (`224102` B, SHA-256 `248072d9f41338b648fe6b86f2be3170b2b083e507194ead8a99a5237892edd3`).
```c
/*r42_9344_k2b4_dw6_m192_v2.c:Freestanding SHA-256 R=42 f9fe_9344_k2b4_dw6_m192_v2 (F9FE+K=2 dW14 b=4 x dW6-2w b=8+optA+5-Stage Unified CSA F6 S3=3/64,S4=5/256max+SWAR popcnt64+single-core W7+M=192 ab=8 union arena+lam=186+8-State DP+Zero-Ordinal Preproc+TS128)*/
#include <stddef.h>
#include <stdint.h>
typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;typedef uint16_t u16;
typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;
typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;
typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
typedef struct{u64 v;u64 _pad[3];}__attribute__((aligned(32)))w256_u64_t;
_Static_assert(sizeof(w256_u1_t)==32u,"w256_u1_t==32");
_Static_assert(sizeof(w256_u8_t)==32u,"w256_u8_t==32");
_Static_assert(sizeof(w256_u32_t)==32u,"w256_u32_t==32");
_Static_assert(sizeof(w256_u64_t)==32u,"w256_u64_t==32");
typedef union{
struct{u32 ht_k[32768];u16 ht_c[32768];u32 ht_ab[32768];}pp;
struct{w256_u64_t KEY[192];w256_u32_t C7B[192];w256_u32_t MF[192];w256_u32_t VF[192];w256_u32_t DW7[192];w256_u32_t C6B[192];w256_u32_t CGIV[192];w256_u32_t M54B[192];w256_u32_t M54X[192];w256_u32_t CH54B[192];w256_u32_t CH54X[192];w256_u32_t S6_0[192];w256_u32_t S6_1[192];w256_u32_t S6_2[192];w256_u32_t S6_3[192];w256_u32_t S6_4[192];w256_u32_t S6_5[192];w256_u32_t S6_6[192];w256_u32_t S6_7[192];w256_u32_t WL_6[192];w256_u32_t WL_7[192];w256_u32_t WL_8[192];w256_u32_t WL_9[192];w256_u32_t WL_10[192];w256_u32_t WL_11[192];w256_u32_t WL_12[192];w256_u32_t WL_13[192];w256_u32_t WL_14[192];w256_u32_t WL_15[192];w256_u32_t W16[192];w256_u32_t WR_8[192];w256_u32_t WR_9[192];w256_u32_t WR_10[192];w256_u32_t L17_0[192];w256_u32_t L17_1[192];w256_u32_t L17_2[192];w256_u32_t L17_3[192];w256_u32_t L17_4[192];w256_u32_t L17_5[192];w256_u32_t L17_6[192];w256_u32_t L17_7[192];w256_u1_t F4[192];w256_u1_t D6[192];}c;
}r42_arena_t;
static r42_arena_t g_arena __attribute__((aligned(32)));
_Static_assert(sizeof(g_arena)==327680u,"union arena must equal 327680 B");
_Static_assert((offsetof(r42_arena_t,pp.ht_k)%32u)==0u,"ht_k 32B");
_Static_assert((offsetof(r42_arena_t,pp.ht_c)%32u)==0u,"ht_c 32B");
_Static_assert((offsetof(r42_arena_t,pp.ht_ab)%32u)==0u,"ht_ab 32B");
_Static_assert((offsetof(r42_arena_t,c.KEY)%32u)==0u,"c.KEY 32B");
_Static_assert((offsetof(r42_arena_t,c.F4)%32u)==0u,"c.F4 32B");
_Static_assert((offsetof(r42_arena_t,c.D6)%32u)==0u,"c.D6 32B");
#define g_pp_ht_k g_arena.pp.ht_k
#define g_pp_ht_c g_arena.pp.ht_c
#define g_pp_ht_ab g_arena.pp.ht_ab
#define g_c_KEY g_arena.c.KEY
#define g_c_C7B g_arena.c.C7B
#define g_c_MF g_arena.c.MF
#define g_c_VF g_arena.c.VF
#define g_c_DW7 g_arena.c.DW7
#define g_c_C6B g_arena.c.C6B
#define g_c_CGIV g_arena.c.CGIV
#define g_c_M54B g_arena.c.M54B
#define g_c_M54X g_arena.c.M54X
#define g_c_CH54B g_arena.c.CH54B
#define g_c_CH54X g_arena.c.CH54X
#define g_c_S6_0 g_arena.c.S6_0
#define g_c_S6_1 g_arena.c.S6_1
#define g_c_S6_2 g_arena.c.S6_2
#define g_c_S6_3 g_arena.c.S6_3
#define g_c_S6_4 g_arena.c.S6_4
#define g_c_S6_5 g_arena.c.S6_5
#define g_c_S6_6 g_arena.c.S6_6
#define g_c_S6_7 g_arena.c.S6_7
#define g_c_WL_6 g_arena.c.WL_6
#define g_c_WL_7 g_arena.c.WL_7
#define g_c_WL_8 g_arena.c.WL_8
#define g_c_WL_9 g_arena.c.WL_9
#define g_c_WL_10 g_arena.c.WL_10
#define g_c_WL_11 g_arena.c.WL_11
#define g_c_WL_12 g_arena.c.WL_12
#define g_c_WL_13 g_arena.c.WL_13
#define g_c_WL_14 g_arena.c.WL_14
#define g_c_WL_15 g_arena.c.WL_15
#define g_c_W16 g_arena.c.W16
#define g_c_WR_8 g_arena.c.WR_8
#define g_c_WR_9 g_arena.c.WR_9
#define g_c_WR_10 g_arena.c.WR_10
#define g_c_L17_0 g_arena.c.L17_0
#define g_c_L17_1 g_arena.c.L17_1
#define g_c_L17_2 g_arena.c.L17_2
#define g_c_L17_3 g_arena.c.L17_3
#define g_c_L17_4 g_arena.c.L17_4
#define g_c_L17_5 g_arena.c.L17_5
#define g_c_L17_6 g_arena.c.L17_6
#define g_c_L17_7 g_arena.c.L17_7
#define g_c_F4 g_arena.c.F4
#define g_c_D6 g_arena.c.D6
static u32 g_pp_x3_k[512] __attribute__((aligned(32)));static u16 g_pp_x3_v[512] __attribute__((aligned(32)));static u32 g_pp_y3_k[256] __attribute__((aligned(32)));static u16 g_pp_y3_v[256] __attribute__((aligned(32)));static u32 g_pp_x3[256] __attribute__((aligned(32)));static u32 g_pp_y3[128] __attribute__((aligned(32)));static u32 g_pp_img[8] __attribute__((aligned(32)));static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_t_wt1,g_pp_wf_wit,g_pp_dw_next,g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit;static u32 g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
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
static u32 g_pp_dw7_p0,g_pp_dw7_p1,g_pp_dw7_p2,g_pp_dw7_p3;static u32 g_pp_w7_p0,g_pp_w7_p1,g_pp_w7_p2,g_pp_w7_p3;
static u32 g_pp_dw_m4_a[2],g_pp_dw_front_a[2],g_pp_t_wt1_a[2],g_pp_wf_wit_a[4],g_pp_DW_FP_a[4];static u32 g_pp_w15_xor=0u;
static u32 g_pp_dw7_a[2][2],g_pp_w7_a[2][2],g_pp_f4_a[2];
static u32 g_p1_br=0u;
#define R42_K6_SUP g_pp_k6_sup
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
#define P1_CS_INIT_V3 0x00003000u
#ifndef P1_SUB_BLKS
#define P1_SUB_BLKS 70368744177664ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB 17179869184ULL
#endif
#define P1_SUB_CAP_Q_HI 20851215914762658ULL
#define P1_SUB_CAP_P17_HI 27687680149111069ULL
#define P1_SUB_CAP_P18_HI 53153509422058914ULL
#define P1_SUB_CAP_EX1_HI 26961305824211554ULL
#define P1_SUB_CAP_EQ17 748592833661152ULL
#define P1_SUB_CAP_F13_P 1148525991370534ULL
#define P1_SUB_CAP_F13_EX 1502313015498064ULL
#define P1_CAP_F14 142025517848755936ULL
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12 18254991061454436ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11 19939138925261588ULL
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12 32u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 19939138925261588ULL
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 19939138925261588ULL
#endif
#ifndef P1_CAP_R8
#define P1_CAP_R8 159513111402092704ULL
#endif
#ifndef P1_CAP_F7
#define P1_CAP_F7 1276104891216741632ULL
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
#define R42_WIN_DRAWS 65536u
#define R42_K_MACRO 262144u
#define R42_MAX_CORES 192u
#define R42_CORE_BANK 192u
#define R42_CAP_W7_MACRO 126000000u
#define R42_CAP_S1_MACRO 1682252790498ULL
#define R42_CAP_S2_MACRO 849372732457ULL
#define R42_CAP_S3_MACRO 163895952016ULL
#define R42_CAP_S4_MACRO 70866960384ULL
#define R42_CAP_F67_MACRO 11500000u
#define R42_CAP_G1_MACRO 3u
#define R42_F7_MIN_CARD 286343168u
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x000000020e1d632eULL
#define R42_G_MACRO_HI 0x00000000002c0f18ULL
#define R42_G_MACRO_LO 0xc80f9d1d00010000ULL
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
typedef struct{u32 AL10,AR10,AL9,AR9,AL8,AR8;u32 EL13,ER13,EL12,ER12;u32 T1_14_L,T1_14_R,T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R;u32 T1_10_Lb,T1_10_Rb,CE10_Lb,CE10_Rb;u32 EL11_b,ER11_b;u32 w15,w16,w14;u32 t4,br;}f14_surv_t;static f14_surv_t g_surv_f14;
#define P1_CAP_RCH_HI 28ULL
static u64 g_win_rch_hi=0ULL,g_win_rch_lo=0ULL;static u64 g_win_n_eq12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_s3=0ULL,g_win_n_r8=0ULL,g_win_n_f7=0ULL;static u32 g_p1_win_done=0u;static u32 g_p1_dw11=0u;static u32 g_ncores=0u;
static u32 g_p2_live_0,g_p2_live_1,g_p2_live_2,g_p2_live_3,g_p2_live_4,g_p2_live_5;
static w256_u32_t g_r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32)));static w256_u32_t g_r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32)));static w256_u32_t g_s3_union[16] __attribute__((aligned(32)));
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[8])
static w256_u64_t g_ext_reach[64] __attribute__((aligned(32)));static w256_u64_t g_ext_valid[64] __attribute__((aligned(32)));static w256_u8_t g_ext_stk_su[64] __attribute__((aligned(32)));static w256_u8_t g_s3_dw_hi[16] __attribute__((aligned(32)));static w256_u8_t g_s3_k_lo[16] __attribute__((aligned(32)));static w256_u8_t g_s3_chd[16] __attribute__((aligned(32)));static w256_u8_t g_s3_s0L_b[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_s0R_b[16] __attribute__((aligned(32)));static w256_u1_t g_s3_dp[128] __attribute__((aligned(32)));static w256_u1_t g_s3_valid[128] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_st[64] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_u[64] __attribute__((aligned(32)));static w256_u32_t g_s3_stk_acc[64] __attribute__((aligned(32)));static u32 g_macro_n_w7=0u,g_macro_n_f67=0u,g_macro_n_g1=0u;static u32 g_macro_w7_open=0u;
static u64 g_macro_n_s1=0ULL,g_macro_n_s2=0ULL,g_macro_n_s3=0ULL,g_macro_n_s4=0ULL;
static u32 g_macro_s1_open=0u,g_macro_s2_open=0u,g_macro_s3_open=0u,g_macro_s4_open=0u;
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
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;return out;}ALWAYS_INLINE void store_u32_be(u8*dst,u32 v){dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);}typedef struct{u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R;u32 bA7L,bA7R,a109xL,a109xR;u32 AL9,AR9,EL13,ER13,rhs15,rhs15_0,rhs15_1,rhs15_2,rhs15_3;}r42v5g_outer_t;typedef struct{u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;}lsbeq_t;typedef struct{u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;}bw_stream_t;typedef struct{u32 ok,w,cap_hit;}root1_t;typedef struct{u32 ok,card,wit,m_fix,v_fix;}f7_res_t;typedef struct{u32 ok;u32 L17[8];}v5_core_chk_t;typedef struct{u64 hm_lo,hm_hi;u32 any;}chk128_res_t;
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO) do { u32 _a=(A), _b=(B), _c=(C), _t=_a^_b; (S)=_t^_c; (CO)=(_a&_b)|(_t&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}ALWAYS_INLINE u32 bool_inc14(u32 x){return(x+1u)&0x3FFFu;}ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}ALWAYS_INLINE u32 bool_cond_tog_0(u32 w,u32 br){return(w^(br<<0u));}ALWAYS_INLINE u32 bool_cond_tog_1(u32 w,u32 br){return((((w^(br<<0u))^(br<<2u))^(br<<4u))^(br<<21u));}ALWAYS_INLINE u32 bool_cond_tog_2(u32 w,u32 br){return(w^(br<<1u));}ALWAYS_INLINE u32 bool_cond_tog_3(u32 w,u32 br){return(w^(br<<1u));}ALWAYS_INLINE u32 bool_cond_tog_4(u32 w,u32 br){return(w^(br<<2u));}
ALWAYS_INLINE u32 bool_cond_tog_5(u32 w,u32 br){return(w^(br<<3u));}ALWAYS_INLINE u32 bool_cond_tog_6(u32 w,u32 br){return(w^(br<<3u));}ALWAYS_INLINE u32 bool_cond_tog_7(u32 w,u32 br){return(w^(br<<5u));}ALWAYS_INLINE u32 bool_cond_tog_8(u32 w,u32 br){return(w^(br<<6u));}ALWAYS_INLINE u32 bool_cond_tog_9(u32 w,u32 br){return((((w^(br<<6u))^(br<<12u))^(br<<16u))^(br<<23u));}ALWAYS_INLINE u32 bool_cond_tog_10(u32 w,u32 br){return(w^(br<<7u));}
ALWAYS_INLINE u32 bool_cond_tog_11(u32 w,u32 br){return(((w^(br<<8u))^(br<<20u))^(br<<29u));}ALWAYS_INLINE u32 bool_cond_tog_12(u32 w,u32 br){return(w^(br<<9u));}ALWAYS_INLINE u32 bool_cond_tog_13(u32 w,u32 br){return((((w^(br<<10u))^(br<<25u))^(br<<27u))^(br<<29u));}ALWAYS_INLINE u32 bool_cond_tog_14(u32 w,u32 br){return((((w^(br<<10u))^(br<<14u))^(br<<19u))^(br<<31u));}ALWAYS_INLINE u32 bool_cond_tog_15(u32 w,u32 br){return(w^(br<<11u));}
ALWAYS_INLINE u32 bool_cond_tog_16(u32 w,u32 br){return((w^(br<<12u))^(br<<23u));}ALWAYS_INLINE u32 bool_cond_tog_17(u32 w,u32 br){return(w^(br<<13u));}ALWAYS_INLINE u32 bool_cond_tog_18(u32 w,u32 br){return((w^(br<<13u))^(br<<28u));}ALWAYS_INLINE u32 bool_cond_tog_19(u32 w,u32 br){return(w^(br<<16u));}ALWAYS_INLINE u32 bool_cond_tog_20(u32 w,u32 br){return(w^(br<<17u));}ALWAYS_INLINE u32 bool_cond_tog_21(u32 w,u32 br){return(w^(br<<18u));}
ALWAYS_INLINE u32 bool_cond_tog_22(u32 w,u32 br){return(w^(br<<21u));}ALWAYS_INLINE u32 bool_cond_tog_23(u32 w,u32 br){return(w^(br<<22u));}ALWAYS_INLINE u32 bool_cond_tog_24(u32 w,u32 br){return((w^(br<<24u))^(br<<26u));}ALWAYS_INLINE u32 bool_cond_tog_25(u32 w,u32 br){return((w^(br<<27u))^(br<<31u));}ALWAYS_INLINE u32 bool_cond_tog_26(u32 w,u32 br){return(w^(br<<28u));}ALWAYS_INLINE u32 bool_cond_tog_27(u32 w,u32 br){return(w^(br<<30u));}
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
ALWAYS_INLINE u32 bool_adv_q(u32 q){return((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u);}ALWAYS_INLINE u32 bool_inc19(u32 x){return(x+1u)&0x7FFFFu;}ALWAYS_INLINE u32 bool_inc28(u32 x){return(x+1u)&0xFFFFFFFu;}ALWAYS_INLINE u32 bool_inc29(u32 x){return(x+1u)&0x1FFFFFFFu;}ALWAYS_INLINE u64 bool_inc36(u64 x){return(x+1ULL)&0xFFFFFFFFFULL;}ALWAYS_INLINE u32 bool_snap0_0_00200011(u32 w){return((w>>0u)&1u)?(w^0x00200011u):w;}
ALWAYS_INLINE u32 bool_snap0_0_10020001(u32 w){return((w>>0u)&1u)?(w^0x10020001u):w;}ALWAYS_INLINE u32 bool_snap0_0_10200001(u32 w){return((w>>0u)&1u)?(w^0x10200001u):w;}ALWAYS_INLINE u32 bool_snap0_1_00000002(u32 w){return((w>>1u)&1u)?(w^0x00000002u):w;}ALWAYS_INLINE u32 bool_snap0_1_20040102(u32 w){return((w>>1u)&1u)?(w^0x20040102u):w;}ALWAYS_INLINE u32 bool_snap0_2_00000004(u32 w){return((w>>2u)&1u)?(w^0x00000004u):w;}
ALWAYS_INLINE u32 bool_snap0_2_44000004(u32 w){return((w>>2u)&1u)?(w^0x44000004u):w;}ALWAYS_INLINE u32 bool_snap0_3_00000008(u32 w){return((w>>3u)&1u)?(w^0x00000008u):w;}ALWAYS_INLINE u32 bool_snap0_4_00000010(u32 w){return((w>>4u)&1u)?(w^0x00000010u):w;}ALWAYS_INLINE u32 bool_snap0_5_00000020(u32 w){return((w>>5u)&1u)?(w^0x00000020u):w;}ALWAYS_INLINE u32 bool_snap0_5_44008020(u32 w){return((w>>5u)&1u)?(w^0x44008020u):w;}
ALWAYS_INLINE u32 bool_snap0_6_00000040(u32 w){return((w>>6u)&1u)?(w^0x00000040u):w;}ALWAYS_INLINE u32 bool_snap0_6_00800040(u32 w){return((w>>6u)&1u)?(w^0x00800040u):w;}ALWAYS_INLINE u32 bool_snap0_7_00000080(u32 w){return((w>>7u)&1u)?(w^0x00000080u):w;}ALWAYS_INLINE u32 bool_snap0_8_20000100(u32 w){return((w>>8u)&1u)?(w^0x20000100u):w;}ALWAYS_INLINE u32 bool_snap0_8_20100100(u32 w){return((w>>8u)&1u)?(w^0x20100100u):w;}
ALWAYS_INLINE u32 bool_snap0_9_00000200(u32 w){return((w>>9u)&1u)?(w^0x00000200u):w;}ALWAYS_INLINE u32 bool_snap0_10_80004400(u32 w){return((w>>10u)&1u)?(w^0x80004400u):w;}ALWAYS_INLINE u32 bool_snap0_11_00000800(u32 w){return((w>>11u)&1u)?(w^0x00000800u):w;}ALWAYS_INLINE u32 bool_snap0_12_00001000(u32 w){return((w>>12u)&1u)?(w^0x00001000u):w;}ALWAYS_INLINE u32 bool_snap0_12_00011000(u32 w){return((w>>12u)&1u)?(w^0x00011000u):w;}
ALWAYS_INLINE u32 bool_snap0_13_00002000(u32 w){return((w>>13u)&1u)?(w^0x00002000u):w;}ALWAYS_INLINE u32 bool_snap0_13_10002000(u32 w){return((w>>13u)&1u)?(w^0x10002000u):w;}ALWAYS_INLINE u32 bool_snap0_14_00004000(u32 w){return((w>>14u)&1u)?(w^0x00004000u):w;}ALWAYS_INLINE u32 bool_snap0_15_00008000(u32 w){return((w>>15u)&1u)?(w^0x00008000u):w;}ALWAYS_INLINE u32 bool_snap0_16_00010000(u32 w){return((w>>16u)&1u)?(w^0x00010000u):w;}
ALWAYS_INLINE u32 bool_snap0_18_00040000(u32 w){return((w>>18u)&1u)?(w^0x00040000u):w;}ALWAYS_INLINE u32 bool_snap0_18_00240000(u32 w){return((w>>18u)&1u)?(w^0x00240000u):w;}ALWAYS_INLINE u32 bool_snap0_19_00080000(u32 w){return((w>>19u)&1u)?(w^0x00080000u):w;}ALWAYS_INLINE u32 bool_snap0_20_00100000(u32 w){return((w>>20u)&1u)?(w^0x00100000u):w;}ALWAYS_INLINE u32 bool_snap0_20_88100000(u32 w){return((w>>20u)&1u)?(w^0x88100000u):w;}
ALWAYS_INLINE u32 bool_snap0_22_00400000(u32 w){return((w>>22u)&1u)?(w^0x00400000u):w;}ALWAYS_INLINE u32 bool_snap0_23_00800000(u32 w){return((w>>23u)&1u)?(w^0x00800000u):w;}ALWAYS_INLINE u32 bool_snap0_24_01000000(u32 w){return((w>>24u)&1u)?(w^0x01000000u):w;}ALWAYS_INLINE u32 bool_snap0_26_04000000(u32 w){return((w>>26u)&1u)?(w^0x04000000u):w;}ALWAYS_INLINE u32 bool_snap0_27_08000000(u32 w){return((w>>27u)&1u)?(w^0x08000000u):w;}
ALWAYS_INLINE u32 bool_snap0_30_40000000(u32 w){return((w>>30u)&1u)?(w^0x40000000u):w;}ALWAYS_INLINE u32 bool_snap0_31_80000000(u32 w){return((w>>31u)&1u)?(w^0x80000000u):w;}ALWAYS_INLINE u32 bool_tog_00000002(u32 w){return w^0x00000002u;}ALWAYS_INLINE u32 bool_tog_00000004(u32 w){return w^0x00000004u;}ALWAYS_INLINE u32 bool_tog_00000008(u32 w){return w^0x00000008u;}ALWAYS_INLINE u32 bool_tog_00000010(u32 w){return w^0x00000010u;}
ALWAYS_INLINE u32 bool_tog_00000020(u32 w){return w^0x00000020u;}ALWAYS_INLINE u32 bool_tog_00000040(u32 w){return w^0x00000040u;}ALWAYS_INLINE u32 bool_tog_00000080(u32 w){return w^0x00000080u;}ALWAYS_INLINE u32 bool_tog_00000200(u32 w){return w^0x00000200u;}ALWAYS_INLINE u32 bool_tog_00000800(u32 w){return w^0x00000800u;}ALWAYS_INLINE u32 bool_tog_00001000(u32 w){return w^0x00001000u;}ALWAYS_INLINE u32 bool_tog_00002000(u32 w){return w^0x00002000u;}
ALWAYS_INLINE u32 bool_tog_00004000(u32 w){return w^0x00004000u;}ALWAYS_INLINE u32 bool_tog_00008000(u32 w){return w^0x00008000u;}ALWAYS_INLINE u32 bool_tog_00010000(u32 w){return w^0x00010000u;}ALWAYS_INLINE u32 bool_tog_00011000(u32 w){return w^0x00011000u;}ALWAYS_INLINE u32 bool_tog_00040000(u32 w){return w^0x00040000u;}ALWAYS_INLINE u32 bool_tog_00080000(u32 w){return w^0x00080000u;}ALWAYS_INLINE u32 bool_tog_00100000(u32 w){return w^0x00100000u;}
ALWAYS_INLINE u32 bool_tog_00200011(u32 w){return w^0x00200011u;}ALWAYS_INLINE u32 bool_tog_00240000(u32 w){return w^0x00240000u;}ALWAYS_INLINE u32 bool_tog_00400000(u32 w){return w^0x00400000u;}ALWAYS_INLINE u32 bool_tog_00800000(u32 w){return w^0x00800000u;}ALWAYS_INLINE u32 bool_tog_00800040(u32 w){return w^0x00800040u;}ALWAYS_INLINE u32 bool_tog_01000000(u32 w){return w^0x01000000u;}ALWAYS_INLINE u32 bool_tog_04000000(u32 w){return w^0x04000000u;}
ALWAYS_INLINE u32 bool_tog_08000000(u32 w){return w^0x08000000u;}ALWAYS_INLINE u32 bool_tog_10002000(u32 w){return w^0x10002000u;}ALWAYS_INLINE u32 bool_tog_10020001(u32 w){return w^0x10020001u;}ALWAYS_INLINE u32 bool_tog_10200001(u32 w){return w^0x10200001u;}ALWAYS_INLINE u32 bool_tog_20000100(u32 w){return w^0x20000100u;}ALWAYS_INLINE u32 bool_tog_20100100(u32 w){return w^0x20100100u;}ALWAYS_INLINE u32 bool_tog_20040102(u32 w){return w^0x20040102u;}
ALWAYS_INLINE u32 bool_tog_40000000(u32 w){return w^0x40000000u;}ALWAYS_INLINE u32 bool_tog_44000004(u32 w){return w^0x44000004u;}ALWAYS_INLINE u32 bool_tog_44008020(u32 w){return w^0x44008020u;}ALWAYS_INLINE u32 bool_tog_80000000(u32 w){return w^0x80000000u;}ALWAYS_INLINE u32 bool_tog_80004400(u32 w){return w^0x80004400u;}ALWAYS_INLINE u32 bool_tog_88100000(u32 w){return w^0x88100000u;}ALWAYS_INLINE u32 bool_pre16_chk_4(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>4u)&1u,x0=((o.cEL12>>4u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>4u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>4u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>4u)&1u)^((cs>>3u)&1u);u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>4u)&1u)&eL,aeR=((o.ne14R>>4u)&1u)&eR;u32 x4=((o.EL11_cL>>4u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>4u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>4u)&1u)&aL,xaR=((o.a109xR>>4u)&1u)&aR;
u32 ar9=(o.AR9>>4u)&1u,al9=(o.AL9>>4u)&1u,er13=(o.ER13>>4u)&1u,el13=(o.EL13>>4u)&1u;return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_14(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>14u)&1u,x0=((o.cEL12>>14u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>14u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>14u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>14u)&1u)^((cs>>3u)&1u);u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>14u)&1u)&eL,aeR=((o.ne14R>>14u)&1u)&eR;u32 x4=((o.EL11_cL>>14u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>14u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>14u)&1u)&aL,xaR=((o.a109xR>>14u)&1u)&aR;u32 ar9=(o.AR9>>14u)&1u,al9=(o.AL9>>14u)&1u,er13=(o.ER13>>14u)&1u,el13=(o.EL13>>14u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_16(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>16u)&1u,x0=((o.cEL12>>16u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>16u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>16u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>16u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>16u)&1u)&eL,aeR=((o.ne14R>>16u)&1u)&eR;u32 x4=((o.EL11_cL>>16u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>16u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>16u)&1u)&aL,xaR=((o.a109xR>>16u)&1u)&aR;u32 ar9=(o.AR9>>16u)&1u,al9=(o.AL9>>16u)&1u,er13=(o.ER13>>16u)&1u,el13=(o.EL13>>16u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_17(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>17u)&1u,x0=((o.cEL12>>17u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>17u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>17u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>17u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>17u)&1u)&eL,aeR=((o.ne14R>>17u)&1u)&eR;u32 x4=((o.EL11_cL>>17u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>17u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>17u)&1u)&aL,xaR=((o.a109xR>>17u)&1u)&aR;u32 ar9=(o.AR9>>17u)&1u,al9=(o.AL9>>17u)&1u,er13=(o.ER13>>17u)&1u,el13=(o.EL13>>17u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_21(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>21u)&1u,x0=((o.cEL12>>21u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>21u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>21u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>21u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>21u)&1u)&eL,aeR=((o.ne14R>>21u)&1u)&eR;u32 x4=((o.EL11_cL>>21u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>21u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>21u)&1u)&aL,xaR=((o.a109xR>>21u)&1u)&aR;u32 ar9=(o.AR9>>21u)&1u,al9=(o.AL9>>21u)&1u,er13=(o.ER13>>21u)&1u,el13=(o.EL13>>21u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_23(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>23u)&1u,x0=((o.cEL12>>23u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>23u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>23u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>23u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>23u)&1u)&eL,aeR=((o.ne14R>>23u)&1u)&eR;u32 x4=((o.EL11_cL>>23u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>23u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>23u)&1u)&aL,xaR=((o.a109xR>>23u)&1u)&aR;u32 ar9=(o.AR9>>23u)&1u,al9=(o.AL9>>23u)&1u,er13=(o.ER13>>23u)&1u,el13=(o.EL13>>23u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_25(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>25u)&1u,x0=((o.cEL12>>25u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>25u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>25u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>25u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>25u)&1u)&eL,aeR=((o.ne14R>>25u)&1u)&eR;u32 x4=((o.EL11_cL>>25u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>25u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>25u)&1u)&aL,xaR=((o.a109xR>>25u)&1u)&aR;u32 ar9=(o.AR9>>25u)&1u,al9=(o.AL9>>25u)&1u,er13=(o.ER13>>25u)&1u,el13=(o.EL13>>25u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_27(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>27u)&1u,x0=((o.cEL12>>27u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>27u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>27u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>27u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>27u)&1u)&eL,aeR=((o.ne14R>>27u)&1u)&eR;u32 x4=((o.EL11_cL>>27u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>27u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>27u)&1u)&aL,xaR=((o.a109xR>>27u)&1u)&aR;u32 ar9=(o.AR9>>27u)&1u,al9=(o.AL9>>27u)&1u,er13=(o.ER13>>27u)&1u,el13=(o.EL13>>27u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_28(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>28u)&1u,x0=((o.cEL12>>28u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>28u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>28u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>28u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>28u)&1u)&eL,aeR=((o.ne14R>>28u)&1u)&eR;u32 x4=((o.EL11_cL>>28u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>28u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>28u)&1u)&aL,xaR=((o.a109xR>>28u)&1u)&aR;u32 ar9=(o.AR9>>28u)&1u,al9=(o.AL9>>28u)&1u,er13=(o.ER13>>28u)&1u,el13=(o.EL13>>28u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_29(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>29u)&1u,x0=((o.cEL12>>29u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>29u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>29u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>29u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>29u)&1u)&eL,aeR=((o.ne14R>>29u)&1u)&eR;u32 x4=((o.EL11_cL>>29u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>29u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>29u)&1u)&aL,xaR=((o.a109xR>>29u)&1u)&aR;u32 ar9=(o.AR9>>29u)&1u,al9=(o.AL9>>29u)&1u,er13=(o.ER13>>29u)&1u,el13=(o.EL13>>29u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_31(r42v5g_outer_t o,u32 cs,u32 w16){u32 u=(w16>>31u)&1u,x0=((o.cEL12>>31u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>31u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>31u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>31u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>31u)&1u)&eL,aeR=((o.ne14R>>31u)&1u)&eR;u32 x4=((o.EL11_cL>>31u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>31u)&1u)^((cs>>5u)&1u);u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>31u)&1u)&aL,xaR=((o.a109xR>>31u)&1u)&aR;u32 ar9=(o.AR9>>31u)&1u,al9=(o.AL9>>31u)&1u,er13=(o.ER13>>31u)&1u,el13=(o.EL13>>31u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_0(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>0u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>0u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>0u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>0u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>0u)&1u,nR=(o.ne14R>>0u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>0u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>0u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>0u)&1u,axR=(o.a109xR>>0u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>0u)&1u,al9=(o.AL9>>0u)&1u,er13=(o.ER13>>0u)&1u,el13=(o.EL13>>0u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_1(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>1u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>1u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>1u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>1u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>1u)&1u,nR=(o.ne14R>>1u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>1u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>1u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>1u)&1u,axR=(o.a109xR>>1u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>1u)&1u,al9=(o.AL9>>1u)&1u,er13=(o.ER13>>1u)&1u,el13=(o.EL13>>1u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_2(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>2u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>2u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>2u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>2u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>2u)&1u,nR=(o.ne14R>>2u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>2u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>2u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>2u)&1u,axR=(o.a109xR>>2u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>2u)&1u,al9=(o.AL9>>2u)&1u,er13=(o.ER13>>2u)&1u,el13=(o.EL13>>2u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_3(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>3u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>3u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>3u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>3u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>3u)&1u,nR=(o.ne14R>>3u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>3u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>3u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>3u)&1u,axR=(o.a109xR>>3u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>3u)&1u,al9=(o.AL9>>3u)&1u,er13=(o.ER13>>3u)&1u,el13=(o.EL13>>3u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_5(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>5u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>5u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>5u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>5u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>5u)&1u,nR=(o.ne14R>>5u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>5u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>5u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>5u)&1u,axR=(o.a109xR>>5u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>5u)&1u,al9=(o.AL9>>5u)&1u,er13=(o.ER13>>5u)&1u,el13=(o.EL13>>5u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_6(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>6u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>6u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>6u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>6u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>6u)&1u,nR=(o.ne14R>>6u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>6u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>6u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>6u)&1u,axR=(o.a109xR>>6u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>6u)&1u,al9=(o.AL9>>6u)&1u,er13=(o.ER13>>6u)&1u,el13=(o.EL13>>6u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_7(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>7u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>7u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>7u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>7u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>7u)&1u,nR=(o.ne14R>>7u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>7u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>7u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>7u)&1u,axR=(o.a109xR>>7u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>7u)&1u,al9=(o.AL9>>7u)&1u,er13=(o.ER13>>7u)&1u,el13=(o.EL13>>7u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_8(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>8u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>8u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>8u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>8u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>8u)&1u,nR=(o.ne14R>>8u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>8u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>8u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>8u)&1u,axR=(o.a109xR>>8u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>8u)&1u,al9=(o.AL9>>8u)&1u,er13=(o.ER13>>8u)&1u,el13=(o.EL13>>8u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_9(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>9u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>9u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>9u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>9u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>9u)&1u,nR=(o.ne14R>>9u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>9u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>9u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>9u)&1u,axR=(o.a109xR>>9u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>9u)&1u,al9=(o.AL9>>9u)&1u,er13=(o.ER13>>9u)&1u,el13=(o.EL13>>9u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_10(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>10u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>10u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>10u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>10u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>10u)&1u,nR=(o.ne14R>>10u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>10u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>10u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>10u)&1u,axR=(o.a109xR>>10u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>10u)&1u,al9=(o.AL9>>10u)&1u,er13=(o.ER13>>10u)&1u,el13=(o.EL13>>10u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_11(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>11u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>11u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>11u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>11u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>11u)&1u,nR=(o.ne14R>>11u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>11u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>11u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>11u)&1u,axR=(o.a109xR>>11u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>11u)&1u,al9=(o.AL9>>11u)&1u,er13=(o.ER13>>11u)&1u,el13=(o.EL13>>11u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_12(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>12u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>12u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>12u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>12u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>12u)&1u,nR=(o.ne14R>>12u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>12u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>12u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>12u)&1u,axR=(o.a109xR>>12u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>12u)&1u,al9=(o.AL9>>12u)&1u,er13=(o.ER13>>12u)&1u,el13=(o.EL13>>12u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_13(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>13u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>13u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>13u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>13u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>13u)&1u,nR=(o.ne14R>>13u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>13u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>13u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>13u)&1u,axR=(o.a109xR>>13u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>13u)&1u,al9=(o.AL9>>13u)&1u,er13=(o.ER13>>13u)&1u,el13=(o.EL13>>13u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_15(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>15u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>15u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>15u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>15u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>15u)&1u,nR=(o.ne14R>>15u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>15u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>15u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>15u)&1u,axR=(o.a109xR>>15u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>15u)&1u,al9=(o.AL9>>15u)&1u,er13=(o.ER13>>15u)&1u,el13=(o.EL13>>15u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_18(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>18u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>18u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>18u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>18u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>18u)&1u,nR=(o.ne14R>>18u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>18u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>18u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>18u)&1u,axR=(o.a109xR>>18u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>18u)&1u,al9=(o.AL9>>18u)&1u,er13=(o.ER13>>18u)&1u,el13=(o.EL13>>18u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_19(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>19u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>19u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>19u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>19u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>19u)&1u,nR=(o.ne14R>>19u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>19u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>19u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>19u)&1u,axR=(o.a109xR>>19u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>19u)&1u,al9=(o.AL9>>19u)&1u,er13=(o.ER13>>19u)&1u,el13=(o.EL13>>19u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_20(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>20u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>20u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>20u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>20u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>20u)&1u,nR=(o.ne14R>>20u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>20u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>20u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>20u)&1u,axR=(o.a109xR>>20u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>20u)&1u,al9=(o.AL9>>20u)&1u,er13=(o.ER13>>20u)&1u,el13=(o.EL13>>20u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_22(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>22u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>22u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>22u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>22u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>22u)&1u,nR=(o.ne14R>>22u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>22u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>22u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>22u)&1u,axR=(o.a109xR>>22u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>22u)&1u,al9=(o.AL9>>22u)&1u,er13=(o.ER13>>22u)&1u,el13=(o.EL13>>22u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_24(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>24u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>24u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>24u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>24u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>24u)&1u,nR=(o.ne14R>>24u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>24u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>24u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>24u)&1u,axR=(o.a109xR>>24u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>24u)&1u,al9=(o.AL9>>24u)&1u,er13=(o.ER13>>24u)&1u,el13=(o.EL13>>24u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_26(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>26u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>26u)&1u)^((cs>>1u)&1u);u32 x2=((o.cAL8>>26u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>26u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>26u)&1u,nR=(o.ne14R>>26u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>26u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>26u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>26u)&1u,axR=(o.a109xR>>26u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;u32 ar9=(o.AR9>>26u)&1u,al9=(o.AL9>>26u)&1u,er13=(o.ER13>>26u)&1u,el13=(o.EL13>>26u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_pre16_chk_dual_30(r42v5g_outer_t o,u32 cs){u32 x0=((o.cEL12>>30u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>30u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>30u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>30u)&1u)^((cs>>3u)&1u);u32 nL=(o.ne14L>>30u)&1u,nR=(o.ne14R>>30u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=((o.EL11_cL>>30u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>30u)&1u)^((cs>>5u)&1u);u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 axL=(o.a109xL>>30u)&1u,axR=(o.a109xR>>30u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>30u)&1u,al9=(o.AL9>>30u)&1u,er13=(o.ER13>>30u)&1u,el13=(o.EL13>>30u)&1u;u32 mRx0=ar9^x3,mLx0=al9^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_0(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>0u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>0u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>0u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>0u)&1u)^((o.EL13>>0u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_0(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>0u)&1u,el13=(o.EL13>>0u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_1(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>1u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>1u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>1u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>1u)&1u)^((o.EL13>>1u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_1(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>1u)&1u,el13=(o.EL13>>1u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_2(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>2u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>2u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>2u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>2u)&1u)^((o.EL13>>2u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_2(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>2u)&1u,el13=(o.EL13>>2u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_3(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>3u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>3u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>3u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>3u)&1u)^((o.EL13>>3u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_3(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>3u)&1u,el13=(o.EL13>>3u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_5(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>5u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>5u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>5u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>5u)&1u)^((o.EL13>>5u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_5(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>5u)&1u,el13=(o.EL13>>5u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_6(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>6u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>6u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>6u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>6u)&1u)^((o.EL13>>6u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_6(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>6u)&1u,el13=(o.EL13>>6u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_8(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>8u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>8u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>8u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>8u)&1u)^((o.EL13>>8u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_8(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>8u)&1u,el13=(o.EL13>>8u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_12(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>12u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>12u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>12u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>12u)&1u)^((o.EL13>>12u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_12(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>12u)&1u,el13=(o.EL13>>12u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_13(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>13u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>13u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>13u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>13u)&1u)^((o.EL13>>13u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_13(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>13u)&1u,el13=(o.EL13>>13u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_qctx_19(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>19u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>19u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>19u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>19u)&1u)^((o.EL13>>19u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_19(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>19u)&1u,el13=(o.EL13>>19u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_p16ctx_7(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>7u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>7u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>7u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>7u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_7(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>7u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>7u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_p16ctx_9(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>9u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>9u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>9u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>9u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}ALWAYS_INLINE u32 bool_post15_chk1_p16_9(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>9u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>9u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_10(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>10u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>10u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>10u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>10u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}ALWAYS_INLINE u32 bool_post15_chk1_p16_10(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>10u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>10u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_p16ctx_11(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>11u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>11u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>11u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>11u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_11(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>11u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>11u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_p16ctx_15(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>15u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>15u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>15u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>15u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}ALWAYS_INLINE u32 bool_post15_chk1_p16_15(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>15u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>15u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_18(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>18u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>18u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>18u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>18u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}ALWAYS_INLINE u32 bool_post15_chk1_p16_18(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>18u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>18u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_p16ctx_20(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>20u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>20u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>20u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>20u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_20(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>20u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>20u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_p16ctx_22(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>22u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>22u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>22u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>22u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}ALWAYS_INLINE u32 bool_post15_chk1_p16_22(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>22u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>22u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_24(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>24u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>24u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>24u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>24u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}ALWAYS_INLINE u32 bool_post15_chk1_p16_24(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>24u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>24u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_p16ctx_26(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>26u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>26u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>26u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>26u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_26(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>26u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>26u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_p16ctx_30(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>30u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>30u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>30u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>30u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}ALWAYS_INLINE u32 bool_post15_chk1_p16_30(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>30u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>30u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_14(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){u32 u=(w15>>14u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=((o.bA7L>>14u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>14u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>14u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>14u)&1u)^1u)&eL);u32 bok=(((cs>>12u)&1u)^((o.rhs15>>14u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_chk1_17(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){
u32 u=(w15>>17u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=((o.bA7L>>17u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>17u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>17u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>17u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs15>>17u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_chk1_21(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){u32 u=(w15>>21u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>21u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>21u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>21u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>21u)&1u)^1u)&eL);u32 bok=(((cs>>12u)&1u)^((o.rhs15>>21u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_chk1_25(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){u32 u=(w15>>25u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=((o.bA7L>>25u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>25u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>25u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>25u)&1u)^1u)&eL);u32 bok=(((cs>>12u)&1u)^((o.rhs15>>25u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_chk1_28(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){u32 u=(w15>>28u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=((o.bA7L>>28u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>28u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>28u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>28u)&1u)^1u)&eL);u32 bok=(((cs>>12u)&1u)^((o.rhs15>>28u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_chk1_29(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){u32 u=(w15>>29u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=((o.bA7L>>29u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>29u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>29u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>29u)&1u)^1u)&eL);u32 bok=(((cs>>12u)&1u)^((o.rhs15>>29u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_chk_dual_pack_4(r42v5g_outer_t o,u32 cs,u32 p){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;u32 k8L=((o.bA7L>>4u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>4u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>4u)&1u,el13=(o.EL13>>4u)&1u;u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>4u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_chk_dual_pack_16(r42v5g_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;u32 k8L=((o.bA7L>>16u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>16u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>16u)&1u,el13=(o.EL13>>16u)&1u;u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>16u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_23(r42v5g_outer_t o,u32 cs,u32 p){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;u32 k8L=((o.bA7L>>23u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>23u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>23u)&1u,el13=(o.EL13>>23u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>23u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_chk_dual_pack_27(r42v5g_outer_t o,u32 cs,u32 p){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;u32 k8L=((o.bA7L>>27u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>27u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>27u)&1u,el13=(o.EL13>>27u)&1u;u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>27u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}ALWAYS_INLINE u32 bool_post15_chk_dual_pack_31(r42v5g_outer_t o,u32 cs,u32 p){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA7L>>31u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>31u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>31u)&1u,el13=(o.EL13>>31u)&1u;u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>31u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_slice1_carry_k(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16,u32 b){u32 u16=(w16>>b)&1u,u15=(w15>>b)&1u;u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);u32 b8=ADD3_K((o.bA7L>>b)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);u32 b10=ADD3_K((o.bA7R>>b)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}ALWAYS_INLINE u32 bool_slice1_carry_0(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,0u);}ALWAYS_INLINE u32 bool_slice1_carry_1(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,1u);}
ALWAYS_INLINE u32 bool_slice1_carry_2(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,2u);}ALWAYS_INLINE u32 bool_slice1_carry_3(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,3u);}ALWAYS_INLINE u32 bool_slice1_carry_4(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,4u);}
ALWAYS_INLINE u32 bool_slice1_carry_5(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,5u);}ALWAYS_INLINE u32 bool_slice1_carry_6(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,6u);}ALWAYS_INLINE u32 bool_slice1_carry_7(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,7u);}
ALWAYS_INLINE u32 bool_slice1_carry_8(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,8u);}ALWAYS_INLINE u32 bool_slice1_carry_9(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,9u);}ALWAYS_INLINE u32 bool_slice1_carry_10(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,10u);}
ALWAYS_INLINE u32 bool_slice1_carry_11(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,11u);}ALWAYS_INLINE u32 bool_slice1_carry_12(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,12u);}ALWAYS_INLINE u32 bool_slice1_carry_13(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,13u);}
ALWAYS_INLINE u32 bool_slice1_carry_14(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,14u);}ALWAYS_INLINE u32 bool_slice1_carry_15(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,15u);}ALWAYS_INLINE u32 bool_slice1_carry_16(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,16u);}
ALWAYS_INLINE u32 bool_slice1_carry_17(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,17u);}ALWAYS_INLINE u32 bool_slice1_carry_18(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,18u);}ALWAYS_INLINE u32 bool_slice1_carry_19(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,19u);}
ALWAYS_INLINE u32 bool_slice1_carry_20(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,20u);}ALWAYS_INLINE u32 bool_slice1_carry_21(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,21u);}ALWAYS_INLINE u32 bool_slice1_carry_22(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,22u);}
ALWAYS_INLINE u32 bool_slice1_carry_23(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,23u);}ALWAYS_INLINE u32 bool_slice1_carry_24(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,24u);}ALWAYS_INLINE u32 bool_slice1_carry_25(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,25u);}
ALWAYS_INLINE u32 bool_slice1_carry_26(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,26u);}ALWAYS_INLINE u32 bool_slice1_carry_27(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,27u);}ALWAYS_INLINE u32 bool_slice1_carry_28(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,28u);}
ALWAYS_INLINE u32 bool_slice1_carry_29(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,29u);}ALWAYS_INLINE u32 bool_slice1_carry_30(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){return bool_slice1_carry_k(o,cm,cx,w15,w16,30u);}ALWAYS_INLINE u32 bool_f13_step_k(u32 st,u32 u,u32 b){u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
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
ok=(((ds0_add(w,R42_DW13)+R42_DW12)&P1_FIBER_MASK)==0u)?1u:0u;}else if(fmode==12u){ok=(((ds0_add(w,R42_DW12)+g_p1_dw11-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;}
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
u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7,u32 d6i){f7_res_t res;res.ok=0u;res.card=0u;res.wit=0u;res.m_fix=0u;res.v_fix=0u;
if(d7==(d6i?g_pp_dw7_a[1][0]:g_pp_dw7_a[0][0])){res.wit=(d6i?g_pp_w7_a[1][0]:g_pp_w7_a[0][0]);}
else if(d7==(d6i?g_pp_dw7_a[1][1]:g_pp_dw7_a[0][1])){res.wit=(d6i?g_pp_w7_a[1][1]:g_pp_w7_a[0][1]);}
else return res;
if(ds0_add(res.wit,d7)!=(d6i?g_pp_t_wt1_a[1]:g_pp_t_wt1_a[0]))return res;
res.ok=1u;res.card=R42_F7_MIN_CARD;res.m_fix=0u;res.v_fix=0u;return res;}LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 br){u32 br_f4=br>>1u,br_d6=br&1u,br_d14=(br_f4?g_pp_dw_m4_a[1]:g_pp_dw_m4_a[0]),br_neg14=0u-br_d14,br_dw6=(br_d6?g_pp_dw_front_a[1]:g_pp_dw_front_a[0]),br_t7=(br_d6?g_pp_t_wt1_a[1]:g_pp_t_wt1_a[0]);v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};u32 L[8],R[8];L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
#define V42_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
}while(0)
V42_STEP(SHA256_K_6,WL[6],WR[6]);V42_STEP(SHA256_K_7,WL[7],WR[7]);V42_STEP(SHA256_K_8,WL[8],WR[8]);V42_STEP(SHA256_K_9,WL[9],WR[9]);V42_STEP(SHA256_K_10,WL[10],WR[10]);V42_STEP(SHA256_K_11,WL[11],WR[11]);V42_STEP(SHA256_K_12,WL[12],WR[12]);V42_STEP(SHA256_K_13,WL[13],WR[13]);V42_STEP(SHA256_K_14,WL[14],WR[14]);V42_STEP(SHA256_K_15,WL[15],WR[15]);V42_STEP(SHA256_K_16,w16_core,w16_core+R42_DW16);V42_STEP(SHA256_K_17,R42_W17_L,R42_W17_L+R42_DW17);
out_chk.L17[0]=L[0];out_chk.L17[1]=L[1];out_chk.L17[2]=L[2];out_chk.L17[3]=L[3];out_chk.L17[4]=L[4];out_chk.L17[5]=L[5];out_chk.L17[6]=L[6];out_chk.L17[7]=L[7];u32 cg_bad=((L[0]&CG25_C0M)^CG25_C0V)|((L[4]&CG25_C2M)^CG25_C2V)|(((L[6]-CORE_DE18)&CG25_C4V)^CG25_C4V);V42_STEP(SHA256_K_18,R42_W18_REF,R42_W18_REF+B31_DK);
#undef V42_STEP
u32 bad=0u;bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);bad|=((L[0]&CORE_XA)^RING_APM)|((L[1]&CORE_XA)^RING_APM);bad|=((L[4]&CORE_ME4_1Q)^CORE_VE4_1Q);bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);bad|=((L[3]^R[3])^B31_DK);bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);bad|=((L[7]-R[7])^CORE_DE18);
bad|=((L[0]-R42_W18_REF)^RING_CA)|((L[4]-R42_W18_REF)^RING_CE);bad|=cg_bad;
if(bad!=0u)return out_chk;
u32 w3=0x33333333u;u32 w2=R42_W18_REF-s1(w16_core)-WL[11]-s0(w3);u32 w1=R42_W17_L-s1(WL[15])-WL[10]-s0(w2);u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);u32 ML[29],MR[29];ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;ML[4]=0x44444444u;MR[4]=0x44444444u;ML[5]=0x55555555u;MR[5]=0x55555555u;ML[6]=WL[6];MR[6]=WR[6];ML[7]=WL[7];MR[7]=WR[7];ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];ML[11]=WL[11];MR[11]=WR[11];
ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];ML[16]=s1(ML[14])+ML[9]+s0(ML[1])+ML[0];MR[16]=s1(MR[14])+MR[9]+s0(MR[1])+MR[0];ML[17]=s1(ML[15])+ML[10]+s0(ML[2])+ML[1];MR[17]=s1(MR[15])+MR[10]+s0(MR[2])+MR[1];ML[18]=s1(ML[16])+ML[11]+s0(ML[3])+ML[2];MR[18]=s1(MR[16])+MR[11]+s0(MR[3])+MR[2];ML[19]=s1(ML[17])+ML[12]+s0(ML[4])+ML[3];MR[19]=s1(MR[17])+MR[12]+s0(MR[4])+MR[3];ML[20]=s1(ML[18])+ML[13]+s0(ML[5])+ML[4];
MR[20]=s1(MR[18])+MR[13]+s0(MR[5])+MR[4];ML[21]=s1(ML[19])+ML[14]+s0(ML[6])+ML[5];MR[21]=s1(MR[19])+MR[14]+s0(MR[6])+MR[5];ML[22]=s1(ML[20])+ML[15]+s0(ML[7])+ML[6];MR[22]=s1(MR[20])+MR[15]+s0(MR[7])+MR[6];ML[23]=s1(ML[21])+ML[16]+s0(ML[8])+ML[7];MR[23]=s1(MR[21])+MR[16]+s0(MR[8])+MR[7];ML[24]=s1(ML[22])+ML[17]+s0(ML[9])+ML[8];MR[24]=s1(MR[22])+MR[17]+s0(MR[9])+MR[8];ML[25]=s1(ML[23])+ML[18]+s0(ML[10])+ML[9];MR[25]=s1(MR[23])+MR[18]+s0(MR[10])+MR[9];
ML[26]=s1(ML[24])+ML[19]+s0(ML[11])+ML[10];MR[26]=s1(MR[24])+MR[19]+s0(MR[11])+MR[10];ML[27]=s1(ML[25])+ML[20]+s0(ML[12])+ML[11];MR[27]=s1(MR[25])+MR[20]+s0(MR[12])+MR[11];ML[28]=s1(ML[26])+ML[21]+s0(ML[13])+ML[12];MR[28]=s1(MR[26])+MR[21]+s0(MR[13])+MR[12];u32 sbad=0u;sbad|=((MR[16]-ML[16])^R42_DW16)&P1_FIBER_MASK;sbad|=((MR[17]-ML[17])^R42_DW17)&P1_FIBER_MASK;sbad|=((MR[18]-ML[18])^B31_DK)&P1_FIBER_MASK;sbad|=((MR[19]-ML[19])|(MR[20]-ML[20])|(MR[21]-ML[21]))&P1_FIBER_MASK;
sbad|=((MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24])|(MR[25]-ML[25])|(MR[26]-ML[26]))&P1_FIBER_MASK;sbad|=((MR[27]-ML[27])^B31_DK)&P1_FIBER_MASK;sbad|=(MR[28]-ML[28])&P1_FIBER_MASK;u32 y14=ds0_add(WL[14],br_d14)+R42_DW13;u32 f14_ok=((((y14+IMG_DS1_4)&P1_FIBER_MASK)==0u)||(((y14+IMG_DS1_5)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f14_ok)sbad|=1u;
sbad|=(ds0_add(WL[6],br_dw6)-br_neg14)&P1_FIBER_MASK;sbad|=(ds0_add(WL[7],WR[7]-WL[7])-br_t7)&P1_FIBER_MASK;sbad|=(ds0_add(WL[15],R42_DW15)+br_d14)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+R42_DW15)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(R42_W17_L,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds0_add(R42_W18_REF,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
out_chk.ok=1u;return out_chk;}LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){f14_surv_t sv=g_surv_f14;u32 br=sv.br,br_f4=br>>1u,br_d6=br&1u,br_d14=(br_f4?g_pp_dw_m4_a[1]:g_pp_dw_m4_a[0]),br_dw6=(br_d6?g_pp_dw_front_a[1]:g_pp_dw_front_a[0]),br_w6=((br&2u)?((br&1u)?g_pp_wf_wit_a[3]:g_pp_wf_wit_a[2]):((br&1u)?g_pp_wf_wit_a[1]:g_pp_wf_wit_a[0]));u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+br_d14);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-R42_DW12);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-R42_DW13,CE9_L-T1_9_L,CE9_R-R42_DW13,CE9_L,rhs13};
if(!bitwave_lsb_exists_full(eq13))return 0u;
u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,R42_DW15);u32 dW9=R42_DW16-ds1_add(sv.w14,br_d14);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
for(u32 i13=0u;i13<n13&&g_win_n_eq12<P1_CAP_EQ12&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i13++){
u32 w13=g_r13_buf[i13].v;u32 EL9=CE9_L-w13,ER9=CE9_R-(w13+R42_DW13);u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;
if(AL5!=AR5)continue;
u32 T1_8_L=sv.AL8-S0(AL7)-MAJ(AL7,AL6,AL5);u32 T1_8_R=sv.AR8-S0(AR7)-MAJ(AR7,AR6,AR5);u32 CE8_L=sv.T1_12_L-S1(EL11)-CH(EL11,EL10,EL9)-SHA256_K_12;u32 CE8_R=sv.T1_12_R-S1(ER11)-CH(ER11,ER10,ER9)-SHA256_K_12;u32 dW11=B31_DK-ds1_add(sv.w16,R42_DW16);g_p1_dw11=dW11;u32 rhs12=((AR7-AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-dW11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-R42_DW12,CE8_L-T1_8_L,CE8_R-R42_DW12,CE8_L,rhs12};
if(!bitwave_lsb_exists_full(eq12))continue;
g_win_n_eq12++;u32 n12=extract_lsbeq_fiber(eq12,12u,g_r12_buf,P1_OUT_CAP_R12,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for(u32 i12=0u;i12<n12&&g_win_n_r11<P1_CAP_R11&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i12++){
u32 w12=g_r12_buf[i12].v;u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+R42_DW12);u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
if(AL4!=AR4)continue;
u32 T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4);u32 T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AL4);u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K_11;u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K_11;
if((CE7_R-CE7_L-dW11)!=(T1_7_R-T1_7_L))continue;
g_win_n_r11++;u32 rhs11=(T1_10_R-T1_10_L)-(S1(ER9)-S1(EL9))-br_dw6-dW10;root1_t r11=find_rch_exact(ER9,ER8,EL9,EL8,CE7_R-dW11,CE7_L,rhs11,dW11,y11);
if(!r11.ok)continue;
u32 w11=r11.w;u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+dW11);u32 A3=EL7-T1_7_L;u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,A3);u32 CE6_L=T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K_10;u32 CE6_R=T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K_10;
if((CE6_R-CE6_L-dW10)!=br_dw6)continue;
if(g_win_n_r10>=P1_CAP_R10)continue;
g_win_n_r10++;u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW9;root1_t r10=find_rch_exact(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,dW10,y10);
if(!r10.ok)continue;
u32 w10=r10.w;u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);
if((ER6-EL6)!=br_dw6)continue;
u32 rhs8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6));u32 A2=EL6-T1_6_L;u32 CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-SHA256_K_9;u32 CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-SHA256_K_9;
if((CE5_R-CE5_L)!=dW9)continue;
g_win_n_s3++;u32 K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))+R42_DW17;u32 nw9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,g_s3_w9,P1_S3_ROOT_CAP);
for(u32 j9=0u;j9<nw9&&g_win_n_r8<P1_CAP_R8&&!g_p1_win_done;j9++){
u32 w9=g_s3_w9[j9].v,w9_R=w9+dW9,dW8=0u-R42_DW17-ds0_add(w9,dW9);u32 E5=CE5_L-w9;u32 CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,E5)-SHA256_K_8;u32 CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,E5)-SHA256_K_8;
if((CE4_R-CE4_L)!=dW8)continue;
g_win_n_r8++;u32 K8=rhs8+R42_DW16;u32 nw8=scan_ch_s0_all(ER6,E5,EL6,E5,CE4_R,CE4_L,dW8,K8,sv.t4^0x9e3779b9u,g_s3_w8,P1_S3_ROOT_CAP);
for(u32 j8=0u;j8<nw8&&g_win_n_f7<P1_CAP_F7&&!g_p1_win_done;j8++){
g_win_n_f7++;u32 w8=g_s3_w8[j8].v,w8_R=w8+dW8;u32 E4=CE4_L-w8;u32 dW7=0u-R42_DW16-ds0_add(w8,dW8);f7_res_t f7=count_f7_v16(dW7,br_d6);
if(!f7.ok)continue;
u32 w6=br_w6,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8]={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16]={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16]={0u,0u,0u,0u,0u,0u,w6+br_dw6,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+R42_DW12,w13+R42_DW13,sv.w14+br_d14,sv.w15+R42_DW15};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,br);
if(!vc.ok)continue;
if(g_ncores<R42_MAX_CORES){
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=SHA256_IV_0+a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));u64 key=(((u64)c7_base)<<32u)|(u64)sv.w16;u32 dup=0u;
for(u32 di=0u;di<g_ncores;di++){
if(g_c_KEY[di].v==key&&g_c_F4[di].v==(u8)br_f4&&g_c_D6[di].v==(u8)br_d6)dup=1u;
}
if(!dup){
u32 ci=g_ncores++;g_c_KEY[ci].v=key;g_c_C7B[ci].v=c7_base;g_c_MF[ci].v=f7.m_fix;g_c_VF[ci].v=f7.v_fix;g_c_DW7[ci].v=dW7;g_c_C6B[ci].v=c6_base+2u;g_c_CGIV[ci].v=cg_iv;g_c_M54B[ci].v=a5&a4;g_c_M54X[ci].v=a5^a4;g_c_CH54B[ci].v=~(S6[4]&S6[5]);g_c_F4[ci].v=(u8)br_f4;g_c_D6[ci].v=(u8)br_d6;g_c_CH54X[ci].v=~S6[4];g_c_S6_0[ci].v=S6[0];g_c_S6_1[ci].v=S6[1];g_c_S6_2[ci].v=S6[2];g_c_S6_3[ci].v=S6[3];g_c_S6_4[ci].v=S6[4];g_c_S6_5[ci].v=S6[5];g_c_S6_6[ci].v=S6[6];g_c_S6_7[ci].v=S6[7];
g_c_WL_6[ci].v=WL[6];g_c_WL_7[ci].v=WL[7];g_c_WL_8[ci].v=WL[8];g_c_WL_9[ci].v=WL[9];g_c_WL_10[ci].v=WL[10];g_c_WL_11[ci].v=WL[11];g_c_WL_12[ci].v=WL[12];g_c_WL_13[ci].v=WL[13];g_c_WL_14[ci].v=WL[14];g_c_WL_15[ci].v=WL[15];g_c_W16[ci].v=sv.w16;g_c_WR_8[ci].v=WR[8];g_c_WR_9[ci].v=WR[9];g_c_WR_10[ci].v=WR[10];g_c_L17_0[ci].v=vc.L17[0];g_c_L17_1[ci].v=vc.L17[1];g_c_L17_2[ci].v=vc.L17[2];g_c_L17_3[ci].v=vc.L17[3];
g_c_L17_4[ci].v=vc.L17[4];g_c_L17_5[ci].v=vc.L17[5];g_c_L17_6[ci].v=vc.L17[6];g_c_L17_7[ci].v=vc.L17[7];g_p1_win_done=1u;return(g_ncores>=R42_MAX_CORES)?1u:0u;}}}}}}return 0u;}static r42v5g_outer_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u32 g_p1_q_lo,g_p1_p15_lo,g_p1_p16_lo,g_p1_ex1_lo;static u32 g_p1_q_hi;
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
LOCAL_NOINLINE void preprocess_derive_attack_params(void){
u32 dk=1u<<31u;u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),x3=s0(x2),y3=s1(x2);u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));
g_pp_dk=dk;g_pp_dw_m1=x1;g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u;g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk;g_pp_core_de18=dk-g_pp_core_e1_20;g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk;g_pp_core_ve4=g_pp_core_a2_19&~g_pp_core_e1_20;g_pp_core_me4=g_pp_core_ve4|g_pp_core_e2_20;g_pp_core_ve4_2q=g_pp_core_ve4&~r11_dk;g_pp_core_me4_2q=g_pp_core_me4&~r11_dk;g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20;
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
u32 best_d4=0u,best_t=0u,best_dwf=0u,best_d5=g_pp_img[1],bp0=0u,bp1=0u,p2=1u;
u32 b_d4a[2]={0u,0u},b_ta[2]={0u,0u},b_dwfa[2]={0u,0u},b_sca[2]={0u,0u},b_p0a[2]={0u,0u},b_p1a[2]={0u,0u};
u32 b_d4_1=0u,b_sc_1=0u,b_d4_pair_ok=0u;
for(u32 k=0u;k<=28u;k++,p2<<=1u){
if(k!=26u&&k!=28u&&b_ta[0])continue;
u32 sr3=p2>>3u,r7=((p2>>7u)|(p2<<25u)),r18=((p2>>18u)|(p2<<14u));
for(u32 m=0u;m<8u;m++){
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
u32 slot=(k==28u)?1u:0u;
if(b_ta[slot]==0u||p0<b_p0a[slot]||(p0==b_p0a[slot]&&(sc>b_sca[slot]||(sc==b_sca[slot]&&d4c<b_d4a[slot])))){
b_sca[slot]=sc;b_d4a[slot]=d4c;b_ta[slot]=t;b_dwfa[slot]=dwf;b_p0a[slot]=p0;b_p1a[slot]=p1;
if(slot==0u){best_d4=d4c;best_d5=g_pp_img[g_pp_ht_ab[4384u+q]];best_t=t;best_dwf=dwf;bp0=p0;bp1=p1;}}}}}
/* Zero-ordinal derivation of b=13 dW14 twin with exact ds1_diff==0 B13_15 coset shift g_pp_w15_xor! */
u32 _w15_ref=0x404440b0u,_ds1_ref=ds1_add(_w15_ref,R42_DW15),_best_pop=33u,_best_wx=0u;
for(u32 q=0u;q<nd4;q++){
u32 d4c=g_pp_ht_ab[4128u+q];
if(d4c==b_d4a[0])continue;
if(((d4c^b_d4a[0])&0x1fffu)!=0u)continue;
if((((d4c+b_dwfa[0])-(b_d4a[0]+b_dwfa[0]))&0x1fffu)!=0u)continue;
u32 neg4c=0u-d4c,aa0=~0u,oa0=0u,nf0=0u,sk0=0x9e3779b9u^d4c^b_ta[0];
for(u32 it=0u;it<16777216u&&nf0<64u;it++){sk0=pp_xs32(sk0);if(ds0_add(sk0,b_dwfa[0])==neg4c){aa0&=sk0;oa0|=sk0;nf0++;}}
if(nf0<32u||pp_popcnt32(~(oa0^aa0))!=9u)continue;
u32 aa1=~0u,oa1=0u,nf1=0u,sk1=0x9e3779b9u^d4c^b_ta[1];
for(u32 it=0u;it<16777216u&&nf1<64u;it++){sk1=pp_xs32(sk1);if(ds0_add(sk1,b_dwfa[1])==neg4c){aa1&=sk1;oa1|=sk1;nf1++;}}
if(nf1<32u||pp_popcnt32(~(oa1^aa1))!=9u)continue;
/* Find matching B13_15 coset w15_1 with exact ds0(w15_1,d15)==-d4c and ds1(w15_1,d15)==_ds1_ref! */
u32 _w1=0u,_fnd=0u,_sw=0x9e3779b9u^d4c;
for(u32 it=0u;it<16777216u;it++){_sw=pp_xs32(_sw);if(ds0_add(_sw,R42_DW15)==neg4c&&ds1_add(_sw,R42_DW15)==_ds1_ref){_w1=_sw;_fnd=1u;break;}}
if(!_fnd)continue;
/* Canonicalize w15_1 wrt fixed mask 0x455ccbb0 vs _w15_ref by clearing B13_15 basis bits matching _w15_ref! */
u32 _b13[13]={1u,2u,4u,8u,64u,0x2a000400u,0x00801000u,8192u,0x10000u,0x20000u,0x200000u,0x88000000u,0x10000000u};
u32 _wx=_w1^_w15_ref;
for(u32 bi=0u;bi<13u;bi++){u32 bv=_b13[bi],lsb=bv&(0u-bv);if((_wx&lsb)!=0u)_wx^=bv;}
u32 _pw=pp_popcnt32(_wx);
if(!b_d4_pair_ok||_pw<_best_pop||(_pw==_best_pop&&d4c<b_d4_1)){
b_d4_pair_ok=1u;_best_pop=_pw;b_d4_1=d4c;_best_wx=_wx;b_sc_1=g_pp_ht_ab[4256u+q];}}(void)b_sc_1;
g_pp_w15_xor=_best_wx;
g_pp_dw_m4=best_d4;g_pp_dw_m5=best_d5;g_pp_t_wt1=best_t;g_pp_dw_front=best_dwf;g_pp_dw_next=bp0;g_pp_dw7_p0=bp0;g_pp_dw7_p1=bp1;g_pp_dw7_p2=0u;g_pp_dw7_p3=0u;
g_pp_dw_m4_a[0]=b_d4a[0];g_pp_dw_m4_a[1]=b_d4_1;g_pp_dw_front_a[0]=b_dwfa[0];g_pp_dw_front_a[1]=b_dwfa[1];g_pp_t_wt1_a[0]=b_ta[0];g_pp_t_wt1_a[1]=b_ta[1];
for(u32 si=0u;si<2u;si++){g_pp_dw7_a[si][0]=b_p0a[si];g_pp_dw7_a[si][1]=b_p1a[si];
u32 ww0=0u,ww1=0u;{u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,b_p0a[si])==b_ta[si]){ww0=cand;break;}s7=pp_xs32(s7);}}
{u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,b_p1a[si])==b_ta[si]){ww1=cand;break;}s7=pp_xs32(s7);}}
g_pp_w7_a[si][0]=ww0;g_pp_w7_a[si][1]=ww1;}
g_pp_w7_p0=g_pp_w7_a[0][0];g_pp_w7_p1=g_pp_w7_a[0][1];g_pp_w7_p2=0u;g_pp_w7_p3=0u;}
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
if(((wm>>12u)&1u)==0u)wm^=1u<<12u;
if(((wm>>16u)&1u)!=0u)wm^=1u<<16u;
if(((wm>>4u)&1u)!=0u)wm^=v4;
if(((wm>>2u)&1u)==0u)wm^=v2;
g_pp_w_m1=wm;g_pp_k6_sup=ks;g_pp_cg25_mask_u2=ks|(r2_dk>>1u);g_pp_cg25_val_u2=wm&ks;g_pp_cg25_mask_u0=g_pp_cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u));g_pp_cg25_val_u0=g_pp_cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);}
{u32 best_d7=~0u,max_c11=0u,kbit=1u;
for(u32 k=0u;k<128u;k++){u32 is_pk=(k<32u)?(y3_pk0&kbit):(k<64u)?(y3_pk1&kbit):(k<96u)?(y3_pk2&kbit):(y3_pk3&kbit);kbit=(kbit<<1u)|(kbit>>31u);u32 c11=0u;if(is_pk){u32 d7=g_pp_y3[k],t11=0u-d7,s11=0x510e527fu^k^(k<<13u);for(u32 it=0u;it<262144u;it++){s11=pp_xs32(s11);if(ds0_add(s11,g_pp_dw_m6)==t11)c11++;}}g_pp_ht_c[k]=(u16)c11;if(c11>max_c11)max_c11=c11;}
u32 thr11=max_c11>>1u;for(u32 k=0u;k<128u;k++)if((u32)g_pp_ht_c[k]>=thr11&&(g_pp_y3[k]&dk)!=0u&&g_pp_y3[k]<best_d7)best_d7=g_pp_y3[k];
g_pp_dw_m7=best_d7;u32 s2=0x510e527fu,w2=0u,t0_2=0u-g_pp_dw_m3,t1_2=0u-(g_pp_dw_m7+dk);for(u32 i=0u;i<524288u;i++){s2=pp_xs32(s2);if(w2==0u&&((s2>>25u)&1u)&&ds0_add(s2,g_pp_dw_m2)==t0_2&&ds1_add(s2,g_pp_dw_m2)==t1_2)w2=s2;}g_pp_w_m2_wit=w2;}
for(u32 br=0u;br<4u;br++){u32 f4i=br>>1u,d6i=br&1u,sf=0xa54ff53au,wff=0u,neg4=0u-g_pp_dw_m4_a[f4i];for(u32 i=0u;i<4194304u;i++){sf=pp_xs32(sf);if(wff==0u&&ds0_add(sf,g_pp_dw_front_a[d6i])==neg4)wff=sf;}g_pp_wf_wit_a[br]=wff;g_pp_DW_FP_a[br]=g_pp_dw_front_a[d6i]+g_pp_dw_m4_a[f4i];}g_pp_wf_wit=g_pp_wf_wit_a[0];g_pp_f4_a[0]=(g_pp_wf_wit_a[0]>>4u)&1u;g_pp_f4_a[1]=(g_pp_wf_wit_a[2]>>4u)&1u;
g_pp_KW_topL=SHA256_K_18+g_pp_w_ref;g_pp_KW_topR=SHA256_K_18+(g_pp_w_ref+dk);g_pp_KW_m1L=SHA256_K_17+g_pp_w_m1;g_pp_KW_m1R=SHA256_K_17+(g_pp_w_m1+g_pp_dw_m1);g_pp_K_m2R=SHA256_K_16+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_15+g_pp_dw_m3;g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);}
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
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=(u32)(g_ts_0);g_surv_f14.br=g_p1_br;
if(phase1_close_f14_survivor())g_p1_win_done=1u;
}}LOCAL_NOINLINE void dfs_f13_b18(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>18u&1u)?(w14^0x00440000u):w14;u32 br=0u;do{u32 r=bool_f13_step_18(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_19(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_20(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_21(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_22(rx2,cw);if(rx3>>7u){g_win_f13_ex++;u32 rx4=bool_f13_step_w_23(rx3,cw);if(rx4>>7u){g_win_f13_ex++;u32 rx5=bool_f13_step_w_24(rx4,cw);if(rx5>>7u){g_win_f13_ex++;u32 rx6=bool_f13_step_w_25(rx5,cw);if(rx6>>7u){g_win_f13_ex++;u32 rx7=bool_f13_step_w_26(rx6,cw);if(rx7>>7u){g_win_f13_ex++;u32 rx8=bool_f13_step_w_27(rx7,cw);if(rx8>>7u){g_win_f13_ex++;u32 rx9=bool_f13_step_w_28(rx8,cw);if(rx9>>7u){g_win_f13_ex++;u32 rx10=bool_f13_step_w_29(rx9,cw);if(rx10>>7u){g_win_f13_ex++;u32 rx11=bool_f13_step_w_30(rx10,cw);if(rx11>>7u){g_win_f13_ex++;u32 rx12=bool_f13_step_w_31(rx11,cw);if(rx12>>7u){g_f14_win_w14=cw;f13_leaf_v13();}}}}}}}}}}}}}}cw^=0x00440000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b17(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>17u&1u)?(w14^0x00860000u):w14;u32 br=0u;do{u32 r=bool_f13_step_17(st,br);if(r>>7u){dfs_f13_b18(r,cw);}cw^=0x00860000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b7(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>7u&1u)?(w14^0x00000080u):w14;u32 br=0u;do{u32 r=bool_f13_step_7(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_8(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_9(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_10(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_11(rx2,cw);if(rx3>>7u){g_win_f13_ex++;u32 rx4=bool_f13_step_w_12(rx3,cw);if(rx4>>7u){g_win_f13_ex++;u32 rx5=bool_f13_step_w_13(rx4,cw);if(rx5>>7u){g_win_f13_ex++;u32 rx6=bool_f13_step_w_14(rx5,cw);if(rx6>>7u){g_win_f13_ex++;u32 rx7=bool_f13_step_w_15(rx6,cw);if(rx7>>7u){g_win_f13_ex++;u32 rx8=bool_f13_step_w_16(rx7,cw);if(rx8>>7u){dfs_f13_b17(rx8,cw);}}}}}}}}}}cw^=0x00000080u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b2(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>2u&1u)?(w14^0x40060204u):w14;u32 br=0u;do{u32 r=bool_f13_step_2(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_3(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_4(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_5(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_6(rx2,cw);if(rx3>>7u){dfs_f13_b7(rx3,cw);}}}}}cw^=0x40060204u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b0(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14&1u)?(w14^0x00020801u):w14;u32 br=0u;do{u32 r=bool_f13_step_0(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_1(r,cw);if(rx0>>7u){dfs_f13_b2(rx0,cw);}}cw^=0x00020801u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void eq17_leaf_v13(void){u32 cw15=g_leaf_w15,cw16=g_leaf_w16;g_win_eq17++;u32 EL12=g_p1_o.cEL12-cw16,ER12=g_p1_o.cER12-cw16;u32 AL8=g_p1_o.cAL8-cw16,AR8=g_p1_o.cAR8-cw16;u32 EL11_b=g_p1_o.EL11_cL-(g_p1_o.ne14L&EL12),ER11_b=g_p1_o.EL11_cR-(g_p1_o.ne14R&ER12);u32 T1_11_cL=0u-g_p1_o.bA7L,T1_11_cR=0u-g_p1_o.bA7R;
u32 T1_11_L=T1_11_cL-(g_p1_o.a109xL&AL8),T1_11_R=T1_11_cR-(g_p1_o.a109xR&AR8);u32 EL11=EL11_b-cw15,ER11=ER11_b-cw15;u32 AL7=EL11-T1_11_L,AR7=ER11-T1_11_R;u32 T1_10_L=g_out_T1_10_Lb-MAJ(g_p1_o.AL9,AL8,AL7),T1_10_R=g_out_T1_10_Rb-MAJ(g_p1_o.AR9,AR8,AR7);u32 CE10_L=g_out_CE10_Lb-CH(g_p1_o.EL13,EL12,EL11),CE10_R=g_out_CE10_Rb-CH(g_p1_o.ER13,ER12,ER11);g_f14_rhs14=((g_p1_o.AR9-g_p1_o.AL9)-(bool_S0_64(AR8)-bool_S0_64(AL8)))
-((g_out_T1_13_R-g_out_T1_13_L)-(bool_S1_64(ER12)-bool_S1_64(EL12))-R42_DW13);g_f14_ca1=CE10_R-T1_10_R-((g_p1_br&2u)?g_pp_dw_m4_a[1]:g_pp_dw_m4_a[0]);g_f14_ca2=CE10_L-T1_10_L;g_f14_ce1=CE10_R-((g_p1_br&2u)?g_pp_dw_m4_a[1]:g_pp_dw_m4_a[0]);g_f14_ce2=CE10_L;g_f14_mar_b=AR8&AR7;g_f14_mar_x=AR8^AR7;g_f14_mal_b=AL8&AL7;g_f14_mal_x=AL8^AL7;g_f14_cer_b=ER12&ER11;g_f14_cer_e=~ER12;g_f14_cel_b=EL12&EL11;g_f14_cel_e=~EL12;g_f14_AL8=AL8;g_f14_AR8=AR8;g_f14_EL12=EL12;g_f14_ER12=ER12;g_f14_T1_11_L=T1_11_L;g_f14_T1_11_R=T1_11_R;
g_f14_EL11_b=EL11_b;g_f14_ER11_b=ER11_b;g_f14_cw15=cw15;g_f14_cw16=cw16;dfs_f13_b0(0x30u,0x90057b19u);}ALWAYS_INLINE u32 bool_post15_qctx_10(r42v5g_outer_t o,u32 cs,u32 pd){u32 k8L=((o.bA7L>>10u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>10u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>10u)&1u);u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>10u)&1u)^((o.EL13>>10u)&1u));return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_10(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>10u)&1u,el13=(o.EL13>>10u)&1u;u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_5(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>5u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>5u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>5u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>5u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_5(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>5u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>5u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_8(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>8u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>8u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>8u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>8u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_8(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>8u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>8u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_19(r42v5g_outer_t o,u32 cs,u32 w15){u32 u=(w15>>19u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;u32 k8L=((o.bA7L>>19u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>19u)&1u)^((cs>>10u)&1u);u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>19u)&1u);return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_19(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>19u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>19u)&1u)^1u)&eL);u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_17(r42v5g_outer_t o,u32 cs,u32 p){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;u32 k8L=((o.bA7L>>17u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>17u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>17u)&1u,el13=(o.EL13>>17u)&1u;u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>17u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_21(r42v5g_outer_t o,u32 cs,u32 p){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;u32 k8L=((o.bA7L>>21u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>21u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>21u)&1u,el13=(o.EL13>>21u)&1u;u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>21u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_28(r42v5g_outer_t o,u32 cs,u32 p){u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;u32 k8L=((o.bA7L>>28u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>28u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>28u)&1u,el13=(o.EL13>>28u)&1u;u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>28u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_4(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){u32 u=(w15>>4u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=((o.bA7L>>4u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>4u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>4u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>4u)&1u)^1u)&eL);u32 bok=(((cs>>12u)&1u)^((o.rhs15>>4u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_23(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){u32 u=(w15>>23u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=((o.bA7L>>23u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>23u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>23u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>23u)&1u)^1u)&eL);u32 bok=(((cs>>12u)&1u)^((o.rhs15>>23u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_31(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){u32 u=(w15>>31u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=((o.bA7L>>31u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);u32 k8R=((o.bA7R>>31u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((((o.ER13>>31u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>31u)&1u)^1u)&eL);u32 bok=(((cs>>12u)&1u)^((o.rhs15>>31u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
LOCAL_NOINLINE void dfs_L_b30(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_30(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_30(g_p1_o,cs,w15);u32 cw16=((w16>>30u)&1u)?(w16^0x40000000u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_30(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);u32 csx0=bool_slice1_carry_30(g_p1_o,cm,cx,w15,cw16);u32 px0=bool_pre16_chk_31(g_p1_o,csx0,cw16);u32 qx0=bool_post15_chk1_31(g_p1_o,csx0,px0,w15);if((qx0>>8u)&1u){g_leaf_w15=w15;g_leaf_w16=cw16;eq17_leaf_v13();}}pd=bool_shr12_keep_x(pd);cw16^=0x40000000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b28(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_27(g_p1_o,cm_in,cx_in,w15,w16);u32 p0=bool_pre16_chk_28(g_p1_o,cs,w16);u32 qd=bool_post15_chk_dual_pack_28(g_p1_o,cs,p0);u32 cw15=((w15>>28u)&1u)?(w15^0x10000000u):w15;u32 br=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,p0,qd);u32 cx=bool_pack_cx(p0,qd);g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);u32 csx0=bool_slice1_carry_28(g_p1_o,cm,cx,cw15,w16);u32 px0=bool_pre16_chk_29(g_p1_o,csx0,w16);u32 qx0=bool_post15_chk1_29(g_p1_o,csx0,px0,cw15);if((qx0>>8u)&1u){u32 mx0=bool_pack_mid(csx0,px0,qx0);u32 xx0=bool_pack_cx(px0,qx0);dfs_L_b30(mx0,xx0,cw15,w16);}}qd=bool_adv_q(qd);cw15^=0x10000000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b27(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_26(g_p1_o,cm_in,cx_in,w15,w16);u32 p0=bool_pre16_chk_27(g_p1_o,cs,w16);u32 qd=bool_post15_chk_dual_pack_27(g_p1_o,cs,p0);u32 cw15=((w15>>27u)&1u)?(w15^0x88000000u):w15;u32 br=0u;do{u32 _gm=(((cw15>>13u)&1u)<<3u)|(((cw15>>16u)&1u)<<2u)|(((cw15>>17u)&1u)<<1u)|(((cw15>>27u)^(cw15>>10u))&1u);if(((0x987eu>>_gm)&1u)&&((qd>>16u)&1u)){u32 cm=bool_pack_mid(cs,p0,qd);u32 cx=bool_pack_cx(p0,qd);dfs_L_b28(cm,cx,cw15,w16);}qd=bool_adv_q(qd);cw15^=0x88000000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b26(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_25(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_26(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_26(g_p1_o,cs,w15);u32 cw16=((w16>>26u)&1u)?(w16^0x04000000u):w16;if(((w16>>16u)^(w16>>23u)^(w16>>24u))&1u){pd=bool_shr12_keep_x(pd);cw16^=0x04000000u;}u32 q0=bool_post15_chk1_p16_26(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);dfs_L_b27(cm,cx,w15,cw16);}}
LOCAL_NOINLINE void dfs_L_b24(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_24(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_24(g_p1_o,cs,w15);u32 cw16=((w16>>24u)&1u)?(w16^0x01000000u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_24(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);u32 csx0=bool_slice1_carry_24(g_p1_o,cm,cx,w15,cw16);u32 px0=bool_pre16_chk_25(g_p1_o,csx0,cw16);u32 qx0=bool_post15_chk1_25(g_p1_o,csx0,px0,w15);if((qx0>>8u)&1u){u32 mx0=bool_pack_mid(csx0,px0,qx0);u32 xx0=bool_pack_cx(px0,qx0);dfs_L_b26(mx0,xx0,w15,cw16);}}pd=bool_shr12_keep_x(pd);cw16^=0x01000000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b22(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_22(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_22(g_p1_o,cs,w15);u32 cw16=((w16>>22u)&1u)?(w16^0x00400000u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_22(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);u32 csx0=bool_slice1_carry_22(g_p1_o,cm,cx,w15,cw16);u32 px0=bool_pre16_chk_23(g_p1_o,csx0,cw16);u32 qx0=bool_post15_chk1_23(g_p1_o,csx0,px0,w15);if((qx0>>8u)&1u){u32 mx0=bool_pack_mid(csx0,px0,qx0);u32 xx0=bool_pack_cx(px0,qx0);dfs_L_b24(mx0,xx0,w15,cw16);}}pd=bool_shr12_keep_x(pd);cw16^=0x00400000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b21(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_20(g_p1_o,cm_in,cx_in,w15,w16);u32 p0=bool_pre16_chk_21(g_p1_o,cs,w16);u32 qd=bool_post15_chk_dual_pack_21(g_p1_o,cs,p0);u32 cw15=((w15>>21u)&1u)?(w15^0x00200000u):w15;if(!((w15>>12u)&1u)){qd=bool_adv_q(qd);cw15^=0x00200000u;}if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,p0,qd);u32 cx=bool_pack_cx(p0,qd);dfs_L_b22(cm,cx,cw15,w16);}}
LOCAL_NOINLINE void dfs_L_b20(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_19(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_20(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_20(g_p1_o,cs,w15);u32 cw16=((w16>>20u)&1u)?(w16^0x00100000u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_20(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);dfs_L_b21(cm,cx,w15,cw16);}pd=bool_shr12_keep_x(pd);cw16^=0x00100000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b19(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_18(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_19(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_19(g_p1_o,cs,w15);u32 cw16=((w16>>19u)&1u)?(w16^0x00080000u):w16;if((w16>>10u)&1u){pd=bool_shr12_keep_x(pd);cw16^=0x00080000u;}u32 q0=bool_post15_chk1_p16_19(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);dfs_L_b20(cm,cx,w15,cw16);}}
LOCAL_NOINLINE void dfs_L_b18(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_18(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_18(g_p1_o,cs,w15);u32 cw16=((w16>>18u)&1u)?(w16^0x00040000u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_18(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);dfs_L_b19(cm,cx,w15,cw16);}pd=bool_shr12_keep_x(pd);cw16^=0x00040000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b17(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_16(g_p1_o,cm_in,cx_in,w15,w16);u32 p0=bool_pre16_chk_17(g_p1_o,cs,w16);u32 qd=bool_post15_chk_dual_pack_17(g_p1_o,cs,p0);u32 cw15=((w15>>17u)&1u)?(w15^0x00020000u):w15;u32 br=0u;do{if((((cw15>>13u)&1u)!=1u||(((cw15>>16u)|(cw15>>17u))&1u)!=0u))if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,p0,qd);u32 cx=bool_pack_cx(p0,qd);dfs_L_b18(cm,cx,cw15,w16);}qd=bool_adv_q(qd);cw15^=0x00020000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b16(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_15(g_p1_o,cm_in,cx_in,w15,w16);u32 p0=bool_pre16_chk_16(g_p1_o,cs,w16);u32 qd=bool_post15_chk_dual_pack_16(g_p1_o,cs,p0);u32 cw15=((w15>>16u)&1u)?(w15^0x00010000u):w15;u32 br=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,p0,qd);u32 cx=bool_pack_cx(p0,qd);dfs_L_b17(cm,cx,cw15,w16);}qd=bool_adv_q(qd);cw15^=0x00010000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b15(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_14(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_15(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_15(g_p1_o,cs,w15);u32 cw16=((w16>>15u)&1u)?(w16^0x00008000u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_15(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);dfs_L_b16(cm,cx,w15,cw16);}pd=bool_shr12_keep_x(pd);cw16^=0x00008000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b13(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_12(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_13(g_p1_o,cs);u32 qctx=bool_post15_qctx_13(g_p1_o,cs,pd);u32 cw16=((w16>>13u)&1u)?(w16^0x10002000u):w16;u32 cw15_0=((w15>>13u)&1u)?(w15^0x00002000u):w15;u32 b1=0u;do{u32 qd=bool_post15_chk_dual_q_13(g_p1_o,cs,pd,qctx);u32 cw15=cw15_0;u32 b0=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,pd,qd);u32 cx=bool_pack_cx(pd,qd);g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);u32 csx0=bool_slice1_carry_13(g_p1_o,cm,cx,cw15,cw16);u32 px0=bool_pre16_chk_14(g_p1_o,csx0,cw16);u32 qx0=bool_post15_chk1_14(g_p1_o,csx0,px0,cw15);if((qx0>>8u)&1u){u32 mx0=bool_pack_mid(csx0,px0,qx0);u32 xx0=bool_pack_cx(px0,qx0);dfs_L_b15(mx0,xx0,cw15,cw16);}}qd=bool_adv_q(qd);cw15^=0x00002000u;b0=bool_bit_flip1(b0);}while(b0);pd=bool_shr12_keep_x(pd);cw16^=0x10002000u;b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_L_b12(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_11(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_12(g_p1_o,cs);u32 qctx=bool_post15_qctx_12(g_p1_o,cs,pd);u32 cw16=((w16>>12u)&1u)?(w16^0x00011000u):w16;u32 cw15_0=((w15>>12u)&1u)?(w15^0x00801000u):w15;u32 b1=0u;do{u32 qd=bool_post15_chk_dual_q_12(g_p1_o,cs,pd,qctx);u32 cw15=cw15_0;u32 b0=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,pd,qd);u32 cx=bool_pack_cx(pd,qd);dfs_L_b13(cm,cx,cw15,cw16);}qd=bool_adv_q(qd);cw15^=0x00801000u;b0=bool_bit_flip1(b0);}while(b0);pd=bool_shr12_keep_x(pd);cw16^=0x00011000u;b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_L_b11(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_10(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_11(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_11(g_p1_o,cs,w15);u32 cw16=((w16>>11u)&1u)?(w16^0x00000800u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_11(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);dfs_L_b12(cm,cx,w15,cw16);}pd=bool_shr12_keep_x(pd);cw16^=0x00000800u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b10(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_9(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_10(g_p1_o,cs);u32 qctx=bool_post15_qctx_10(g_p1_o,cs,pd);u32 cw16=((w16>>10u)&1u)?(w16^0x80004400u):w16;u32 cw15_0=((w15>>10u)&1u)?(w15^0x2a000400u):w15;u32 b1=0u;do{u32 qd=bool_post15_chk_dual_q_10(g_p1_o,cs,pd,qctx);u32 cw15=cw15_0;u32 b0=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,pd,qd);u32 cx=bool_pack_cx(pd,qd);dfs_L_b11(cm,cx,cw15,cw16);}qd=bool_adv_q(qd);cw15^=0x2a000400u;b0=bool_bit_flip1(b0);}while(b0);pd=bool_shr12_keep_x(pd);cw16^=0x80004400u;b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_L_b9(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_8(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_9(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_9(g_p1_o,cs,w15);u32 cw16=((w16>>9u)&1u)?(w16^0x00000200u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_9(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);dfs_L_b10(cm,cx,w15,cw16);}pd=bool_shr12_keep_x(pd);cw16^=0x00000200u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b8(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_7(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_8(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_8(g_p1_o,cs,w15);u32 cw16=((w16>>8u)&1u)?(w16^0x20100100u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_8(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);dfs_L_b9(cm,cx,w15,cw16);}pd=bool_shr12_keep_x(pd);cw16^=0x20100100u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b7(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_6(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_7(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_7(g_p1_o,cs,w15);u32 cw16=((w16>>7u)&1u)?(w16^0x00000080u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_7(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);u32 _f4_7=g_p1_br&2u,_sr7=g_p1_o.rhs15,_sb7=g_p1_br;for(u32 _d6=0u;_d6<2u;_d6++){g_p1_br=_f4_7|_d6;g_p1_o.rhs15=_f4_7?(_d6?g_p1_o.rhs15_3:g_p1_o.rhs15_2):(_d6?g_p1_o.rhs15_1:g_p1_o.rhs15_0);dfs_L_b8(cm,cx,w15,cw16);}g_p1_br=_sb7;g_p1_o.rhs15=_sr7;}pd=bool_shr12_keep_x(pd);cw16^=0x00000080u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b6(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_5(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_6(g_p1_o,cs);u32 qctx=bool_post15_qctx_6(g_p1_o,cs,pd);u32 cw16=((w16>>6u)&1u)?(w16^0x00800040u):w16;u32 cw15_0=((w15>>6u)&1u)?(w15^0x00000040u):w15;u32 b1=0u;do{u32 qd=bool_post15_chk_dual_q_6(g_p1_o,cs,pd,qctx);u32 cw15=cw15_0;u32 b0=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,pd,qd);u32 cx=bool_pack_cx(pd,qd);dfs_L_b7(cm,cx,cw15,cw16);}qd=bool_adv_q(qd);cw15^=0x00000040u;b0=bool_bit_flip1(b0);}while(b0);pd=bool_shr12_keep_x(pd);cw16^=0x00800040u;b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_L_b5(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_4(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_5(g_p1_o,cs);u32 pctx=bool_post15_p16ctx_5(g_p1_o,cs,w15);u32 cw16=((w16>>5u)&1u)?(w16^0x00000020u):w16;u32 br=0u;do{u32 q0=bool_post15_chk1_p16_5(g_p1_o,cs,pd,pctx);if((q0>>8u)&1u){u32 cm=bool_pack_mid(cs,pd,q0);u32 cx=bool_pack_cx(pd,q0);dfs_L_b6(cm,cx,w15,cw16);}pd=bool_shr12_keep_x(pd);cw16^=0x00000020u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_L_b3(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_2(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_3(g_p1_o,cs);u32 qctx=bool_post15_qctx_3(g_p1_o,cs,pd);u32 cw16=((w16>>3u)&1u)?(w16^0x00000008u):w16;u32 cw15_0=((w15>>3u)&1u)?(w15^0x00000008u):w15;u32 b1=0u;do{u32 qd=bool_post15_chk_dual_q_3(g_p1_o,cs,pd,qctx);u32 cw15=cw15_0;u32 b0=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,pd,qd);u32 cx=bool_pack_cx(pd,qd);g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);u32 csx0=bool_slice1_carry_3(g_p1_o,cm,cx,cw15,cw16);u32 px0=bool_pre16_chk_4(g_p1_o,csx0,cw16);for(u32 _f4=0u;_f4<2u;_f4++){g_p1_br=_f4<<1u;g_p1_o.rhs15=_f4?g_p1_o.rhs15_2:g_p1_o.rhs15_0;u32 _cw15x=_f4?(cw15^g_pp_w15_xor):cw15;u32 qx0=bool_post15_chk1_4(g_p1_o,csx0,px0,_cw15x);if((qx0>>8u)&1u){u32 mx0=bool_pack_mid(csx0,px0,qx0);u32 xx0=bool_pack_cx(px0,qx0);dfs_L_b5(mx0,xx0,_cw15x,cw16);}}g_p1_br=0u;g_p1_o.rhs15=g_p1_o.rhs15_0;}qd=bool_adv_q(qd);cw15^=0x00000008u;b0=bool_bit_flip1(b0);}while(b0);pd=bool_shr12_keep_x(pd);cw16^=0x00000008u;b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_L_b2(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_1(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_2(g_p1_o,cs);u32 qctx=bool_post15_qctx_2(g_p1_o,cs,pd);u32 cw16=((w16>>2u)&1u)?(w16^0x00000004u):w16;u32 cw15_0=((w15>>2u)&1u)?(w15^0x00000004u):w15;u32 b1=0u;do{u32 qd=bool_post15_chk_dual_q_2(g_p1_o,cs,pd,qctx);u32 cw15=cw15_0;u32 b0=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,pd,qd);u32 cx=bool_pack_cx(pd,qd);dfs_L_b3(cm,cx,cw15,cw16);}qd=bool_adv_q(qd);cw15^=0x00000004u;b0=bool_bit_flip1(b0);}while(b0);pd=bool_shr12_keep_x(pd);cw16^=0x00000004u;b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_L_b1(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_0(g_p1_o,cm_in,cx_in,w15,w16);u32 pd=bool_pre16_chk_dual_1(g_p1_o,cs);u32 qctx=bool_post15_qctx_1(g_p1_o,cs,pd);u32 cw16=((w16>>1u)&1u)?(w16^0x00000002u):w16;u32 cw15_0=((w15>>1u)&1u)?(w15^0x00000002u):w15;u32 b1=0u;do{u32 qd=bool_post15_chk_dual_q_1(g_p1_o,cs,pd,qctx);u32 cw15=cw15_0;u32 b0=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,pd,qd);u32 cx=bool_pack_cx(pd,qd);dfs_L_b2(cm,cx,cw15,cw16);}qd=bool_adv_q(qd);cw15^=0x00000002u;b0=bool_bit_flip1(b0);}while(b0);pd=bool_shr12_keep_x(pd);cw16^=0x00000002u;b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_L_b0(u32 cm_in,u32 cx_in,u32 w15,u32 w16){g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
(void)cx_in;u32 cs=cm_in;u32 pd=bool_pre16_chk_dual_0(g_p1_o,cs);u32 qctx=bool_post15_qctx_0(g_p1_o,cs,pd);u32 cw16=((w16>>0u)&1u)?(w16^0x00200011u):w16;u32 cw15_0=((w15>>0u)&1u)?(w15^0x00000001u):w15;u32 b1=0u;do{u32 qd=bool_post15_chk_dual_q_0(g_p1_o,cs,pd,qctx);u32 cw15=cw15_0;u32 b0=0u;do{if((qd>>16u)&1u){u32 cm=bool_pack_mid(cs,pd,qd);u32 cx=bool_pack_cx(pd,qd);dfs_L_b1(cm,cx,cw15,cw16);}qd=bool_adv_q(qd);cw15^=0x00000001u;b0=bool_bit_flip1(b0);}while(b0);pd=bool_shr12_keep_x(pd);cw16^=0x00200011u;b1=bool_bit_flip1(b1);}while(b1);}
ALWAYS_INLINE void bool_eval_outer_r42(void){u32 A18=g_pp_A_top,E18=g_pp_E_top;u32 KW18L=g_pp_KW_topL,KW18R=g_pp_KW_topR,KW17L=g_pp_KW_m1L,KW17R=g_pp_KW_m1R;u32 K16R=g_pp_K_m2R,K15R=g_pp_KW_m3R,DW6P14=g_pp_DW_FP;
u32 S0_MA19=g_pp_S0_MA19,S0_DK=g_pp_S0_DK,S1_ME20=g_pp_S1_ME20,S1_ME19=g_pp_S1_ME19;u32 A17=g_in_A17|RING_APM|CG25_C0V;u32 AL16=g_in_db|CORE_A1_19,AR16=g_in_db|CORE_A2_19;u32 EL17=g_in_gb|(CORE_E1_20|CG25_C2V),ER17=g_in_gb|(CORE_E2_20|CG25_C2V);u32 EL16=g_in_hb|CORE_E1_19,ER16=g_in_hb;u32 ER15=g_in_ER15|CG25_C4V,EL15=bool_el15_from_er15(ER15);u32 AL15=g_in_AL15,AR15=AL15^B31_DK;u32 a18s=A18-bool_S0_64(A17);u32 xL16_15=AL16^AL15,xR16_15=xL16_15^(CORE_M_A19^B31_DK);
u32 x17_16L=A17^AL16,x17_16R=x17_16L^CORE_M_A19;u32 T1_18_L=a18s-((x17_16L&xL16_15)^AL16);u32 T1_18_R=a18s-((x17_16R&xR16_15)^AR16);u32 AL14=E18-T1_18_L,AR14=E18-T1_18_R;u32 s1e17L=bool_S1_64(EL17),s1e17R=s1e17L^S1_ME20;u32 e16_15L=EL16^EL15,e16_15R=e16_15L^(CORE_M_E19^0x80000200u);u32 EL14=T1_18_L-s1e17L-(EL15^(EL17&e16_15L))-KW18L;u32 ER14=T1_18_R-s1e17R-(ER15^(ER17&e16_15R))-KW18R;u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;u32 s0a16L=bool_S0_64(AL16),s0a16R=s0a16L^S0_MA19;
u32 T1_17_L=A17-(s0a16L+((xL16_15&xL15_14)^AL15));u32 T1_17_R=A17-(s0a16R+((xR16_15&xR15_14)^AR15));u32 AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;u32 s1e16L=bool_S1_64(EL16),s1e16R=s1e16L^S1_ME19;u32 EL13=T1_17_L-s1e16L-CH(EL16,EL15,EL14)-KW17L;u32 ER13=T1_17_R-s1e16R-CH(ER16,ER15,ER14)-KW17R;u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;u32 s0a15L=bool_S0_64(AL15),s0a15R=s0a15L^S0_DK;u32 T1_16_L=AL16-(s0a15L+((xL15_14&xL14_13)^AL14));u32 T1_16_R=AR16-(s0a15R+((xR15_14&xR14_13)^AR14));
u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;u32 T1_15_L=AL15-(bool_S0_64(AL14)+((xL14_13&xL13_12)^AL13));u32 T1_15_R=AR15-(bool_S0_64(AR14)+((xR14_13&xR13_12)^AR13));u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12));u32 T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));u32 AL10=EL14-T1_14_L,AR10=ER14-T1_14_R;
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;u32 T1_13_L=AL13-(bool_S0_64(AL12)+((xL12_11&xL11_10)^AL11));u32 T1_13_R=AR13-(bool_S0_64(AR12)+((xR12_11&xR11_10)^AR11));u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;u32 xL10_9=AL10^AL9,xR10_9=AR10^AR9;u32 T1_12_L=AL12-(bool_S0_64(AL11)+((xL11_10&xL10_9)^AL10));u32 T1_12_R=AR12-(bool_S0_64(AR11)+((xR11_10&xR10_9)^AR10));u32 s1_er15=bool_S1_64(ER15);u32 cEL12=T1_16_L-SHA256_K_16-bool_s1_el15_from_er15(s1_er15)-CH(EL15,EL14,EL13);
u32 cER12=T1_16_R-K16R-s1_er15-CH(ER15,ER14,ER13);u32 T1_10_Lb=AL10-bool_S0_64(AL9),T1_10_Rb=AR10-bool_S0_64(AR9);u32 CE10_Lb_nk=T1_14_L-bool_S1_64(EL13);u32 CE10_Rb_nk=T1_14_R-bool_S1_64(ER13);g_out_AL10=AL10;g_out_AR10=AR10;g_out_T1_14_L=T1_14_L;g_out_T1_14_R=T1_14_R;g_out_T1_13_L=T1_13_L;g_out_T1_13_R=T1_13_R;g_out_T1_10_Lb=T1_10_Lb;g_out_T1_10_Rb=T1_10_Rb;g_out_CE10_Lb=CE10_Lb_nk-SHA256_K_14;g_out_CE10_Rb=CE10_Rb_nk-SHA256_K_14;
g_p1_o.cEL12=cEL12;g_p1_o.cER12=cER12;g_p1_o.cAL8=cEL12-T1_12_L;g_p1_o.cAR8=cER12-T1_12_R;g_p1_o.EL11_cL=T1_15_L-SHA256_K_15-bool_S1_64(EL14)-(EL14&EL13);g_p1_o.EL11_cR=T1_15_R-K15R-bool_S1_64(ER14)-(ER14&ER13);g_p1_o.ne14L=~EL14;g_p1_o.ne14R=~ER14;g_p1_o.bA7L=bool_S0_64(AL10)+(AL10&AL9)-AL11;g_p1_o.bA7R=bool_S0_64(AR10)+(AR10&AR9)-AR11;g_p1_o.a109xL=xL10_9;g_p1_o.a109xR=xR10_9;g_p1_o.AL9=AL9;g_p1_o.AR9=AR9;g_p1_o.EL13=EL13;g_p1_o.ER13=ER13;
u32 _base_r15=(T1_10_Rb-T1_10_Lb)-(CE10_Rb_nk-CE10_Lb_nk);(void)DW6P14;g_p1_o.rhs15_0=g_pp_DW_FP_a[0]+_base_r15;g_p1_o.rhs15_1=g_pp_DW_FP_a[1]+_base_r15;g_p1_o.rhs15_2=g_pp_DW_FP_a[2]+_base_r15;g_p1_o.rhs15_3=g_pp_DW_FP_a[3]+_base_r15;g_p1_o.rhs15=g_p1_o.rhs15_0;g_p1_br=0u;}LOCAL_NOINLINE void phase1_eval_outer(void){bool_eval_outer_r42();dfs_L_b0(P1_CS_INIT_V3,0u,0x404440b0u,0xcc770e99u);}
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
}return(g_ncores>0u)?1u:0u;}ALWAYS_INLINE u32 bool_add_const32_k(u32 x,u32 K){return x+K;}ALWAYS_INLINE u32 bool_add_u32_u16(u32 x,u32 y16){return x+y16;}ALWAYS_INLINE u32 bool_s1_54(u32 x){return s1(x);}ALWAYS_INLINE u32 bool_s0_61(u32 x){return s0(x);}ALWAYS_INLINE u64 bool_popcnt64(u64 x){
x=x-((x>>1u)&0x5555555555555555ULL);
x=(x&0x3333333333333333ULL)+((x>>2u)&0x3333333333333333ULL);
x=(x+(x>>4u))&0x0f0f0f0f0f0f0f0fULL;
x=x+(x>>8u);x=x+(x>>16u);x=x+(x>>32u);
return x&0x7fULL;}
ALWAYS_INLINE u64 bool_add_u64_u8(u64 acc,u32 v8){
return acc+(u64)(v8&0x1ffu);}
ALWAYS_INLINE u32 bool_f6_s0_u(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mb,u32 mx,u32 ncb,u32 cx,u32 c6p,u32 f4,u32 *cs_out){
u32 sg=(a42&0x1fu)+(cg&0x1fu),mj=(mb^(mx&a3))&0x1fu,nc=(ncb^(cx&sg))&0x1fu;
u32 w=(c6p&0x1fu)+(nb42&0x1fu)+mj+nc;
*cs_out=(sg>>5u)|((w>>5u)<<1u);return(((w>>4u)^f4)&1u)^1u;}
ALWAYS_INLINE u32 bool_f6_s1_u(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mb,u32 mx,u32 ncb,u32 cx,u32 c6p,u32 cs,u32 d6,u32 *cs_out,u32 *w5_out){
u32 sg=((a42>>5u)&0x7u)+((cg>>5u)&0x7u)+(cs&1u);
u32 mj=((mb>>5u)^((mx>>5u)&(a3>>5u)))&0x7u,nc=((ncb>>5u)^((cx>>5u)&sg))&0x7u;
u32 w=((c6p>>5u)&0x7u)+((nb42>>5u)&0x7u)+mj+nc+(cs>>1u);
*cs_out=(sg>>3u)|((w>>3u)<<1u);*w5_out=w&1u;return((w>>2u)^d6)&1u;}
ALWAYS_INLINE u32 bool_f6_s2_u(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mb,u32 mx,u32 ncb,u32 cx,u32 c6p,u32 cs,u32 w5,u32 d6,u32 *cs_out,u32 *w9_out,u32 *w10_out){
u32 sg=((a42>>8u)&0xfu)+((cg>>8u)&0xfu)+(cs&1u);
u32 mj=((mb>>8u)^((mx>>8u)&(a3>>8u)))&0xfu,nc=((ncb>>8u)^((cx>>8u)&sg))&0xfu;
u32 w=((c6p>>8u)&0xfu)+((nb42>>8u)&0xfu)+mj+nc+(cs>>1u);
u32 w8=w&1u,w9=(w>>1u)&1u,w11=(w>>3u)&1u;
*cs_out=(sg>>4u)|((w>>4u)<<1u);*w9_out=w9;*w10_out=(w>>2u)&1u;
return((w5^(w8&(d6^1u))^w9)&1u)&(((w5^w11^d6)^1u)&1u)&(((w8^d6)|(w9^d6))&1u);}
ALWAYS_INLINE u32 bool_f6_s3_u(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mb,u32 mx,u32 ncb,u32 cx,u32 c6p,u32 cs,u32 w5,u32 w9,u32 d6,u32 *cs_out,u32 *w12_out,u32 *w13_out){
u32 sg=((a42>>12u)&0x7u)+((cg>>12u)&0x7u)+(cs&1u);
u32 mj=((mb>>12u)^((mx>>12u)&(a3>>12u)))&0x7u,nc=((ncb>>12u)^((cx>>12u)&sg))&0x7u;
u32 w=((c6p>>12u)&0x7u)+((nb42>>12u)&0x7u)+mj+nc+(cs>>1u);
u32 w13=(w>>1u)&1u,w14=(w>>2u)&1u;
*cs_out=(sg>>3u)|((w>>3u)<<1u);*w12_out=w&1u;*w13_out=w13;
u32 mux95=w9^(d6&(w9^w5)),c_ex=((d6^1u)&w5&w13)^1u;
return((w14^1u)&1u)&((mux95|w13)&1u)&c_ex;}
ALWAYS_INLINE u32 bool_f6_s4_u(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mb,u32 mx,u32 ncb,u32 cx,u32 c6p,u32 cs,u32 w5,u32 w9,u32 w10,u32 w12,u32 w13,u32 f4,u32 d6){
u32 sg=(a42>>15u)+(cg>>15u)+(cs&1u);
u32 mj=(mb>>15u)^((mx>>15u)&(a3>>15u)),nc=(ncb>>15u)^((cx>>15u)&sg);
u32 w=(c6p>>15u)+(nb42>>15u)+mj+nc+(cs>>1u);
u32 nd6=d6^1u,f19=nd6^f4;
u32 w15=w&1u,w18=(w>>3u)&1u,w19=(w>>4u)&1u,w20=(w>>5u)&1u,w22=(w>>7u)&1u,w23=(w>>8u)&1u;
u32 w24=(w>>9u)&1u,w25=(w>>10u)&1u,w26=(w>>11u)&1u,w27=(w>>12u)&1u,w29=(w>>14u)&1u,w30=(w>>15u)&1u,w31=(w>>16u)&1u;
u32 b=(w18^nd6)|(w19^f19)|(w20^nd6)|(w22^nd6)|(w24^nd6)|(w30^nd6)|(w12^w23^d6)|(w5^w26^nd6)|(w10^w25^1u)|(w10^w29^nd6);
b|=(w27^w29^w31^f19)|((w13^d6)&(w26^1u))|((w15^1u)&((w26^f19)|(w31^f19)));
(void)w9;return(b&1u)^1u;}
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0,state8_t cv1,u32 ci){u32 s6_0=g_c_S6_0[ci].v,s6_1=g_c_S6_1[ci].v,s6_2=g_c_S6_2[ci].v,s6_3=g_c_S6_3[ci].v;u32 s6_4=g_c_S6_4[ci].v,s6_5=g_c_S6_5[ci].v,s6_6=g_c_S6_6[ci].v,s6_7=g_c_S6_7[ci].v;u32 wl6=g_c_WL_6[ci].v,wl7=g_c_WL_7[ci].v;u32 w16_core=g_c_W16[ci].v,dw7_core=g_c_DW7[ci].v;u32 a9=s6_0,a8=s6_1,a7=s6_2,a6=s6_3;u32 a5=s6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=s6_5-a8+S0(a7)+MAJ(a7,a6,a5);
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3];u32 se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];blk16_t ml,mr;
#define R42_BACK_STEP(rk, kval, tgt) do { \
u32 t2=S0(sa)+MAJ(sa,sb,sc);\
u32 t1=(tgt)-t2;\
u32 wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);\
ml.w[(rk)]=wr;mr.w[(rk)]=wr;\
sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));\
}while(0)
R42_BACK_STEP(0,SHA256_K_0,a4);R42_BACK_STEP(1,SHA256_K_1,a5);R42_BACK_STEP(2,SHA256_K_2,a6);R42_BACK_STEP(3,SHA256_K_3,a7);R42_BACK_STEP(4,SHA256_K_4,a8);R42_BACK_STEP(5,SHA256_K_5,a9);
#undef R42_BACK_STEP
u32 cf4=(u32)g_c_F4[ci].v,cd6=(u32)g_c_D6[ci].v,cd14=(cf4?g_pp_dw_m4_a[1]:g_pp_dw_m4_a[0]),cdw6=(cd6?g_pp_dw_front_a[1]:g_pp_dw_front_a[0]),ct7=(cd6?g_pp_t_wt1_a[1]:g_pp_t_wt1_a[0]);u32 d_w6=s6_7+CH(s6_4,s6_5,s6_6)-sh-CH(s6_4,s6_5,sg);u32 d_w7=s6_6-sg;u32 w6p=wl6+d_w6;u32 w7p=wl7+d_w7;
if(ds0_add(w6p,cdw6)!=(0u-cd14))return 0u;
if(ds0_add(w7p,dw7_core)!=ct7)return 0u;
ml.w[6]=w6p;mr.w[6]=w6p+cdw6;ml.w[7]=w7p;mr.w[7]=w7p+dw7_core;ml.w[8]=g_c_WL_8[ci].v;mr.w[8]=g_c_WR_8[ci].v;ml.w[9]=g_c_WL_9[ci].v;mr.w[9]=g_c_WR_9[ci].v;ml.w[10]=g_c_WL_10[ci].v;mr.w[10]=g_c_WR_10[ci].v;u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);ml.w[11]=g_c_WL_11[ci].v;mr.w[11]=ml.w[11]+dw11_k;ml.w[12]=g_c_WL_12[ci].v;mr.w[12]=ml.w[12]+R42_DW12;ml.w[13]=g_c_WL_13[ci].v;mr.w[13]=ml.w[13]+R42_DW13;ml.w[14]=g_c_WL_14[ci].v;mr.w[14]=ml.w[14]+cd14;
ml.w[15]=g_c_WL_15[ci].v;mr.w[15]=ml.w[15]+R42_DW15;u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];
if(w16!=w16_core)return 0u;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];u32 dw17_k=w17^R42_W17_L;
if((dw17_k&~R42_K6_SUP)!=0u)return 0u;
u32 b23=(dw17_k>>23u)&1u,b4=(dw17_k>>4u)&1u;u32 b30=(dw17_k>>30u)&1u,b21=(dw17_k>>21u)&1u,b2=(dw17_k>>2u)&1u;
if(((b23^b4)|(b30^b21)|(b30^b2))!=0u)return 0u;
u32 dw17_a=w17-R42_W17_L;u32 a17_v=g_c_L17_0[ci].v+dw17_a,e17_v=g_c_L17_4[ci].v+dw17_a;u32 t1_18v=g_c_L17_7[ci].v+S1(e17_v)+CH(e17_v,g_c_L17_5[ci].v,g_c_L17_6[ci].v)+SHA256_K_18;u32 t2_18v=S0(a17_v)+MAJ(a17_v,g_c_L17_1[ci].v,g_c_L17_2[ci].v);u32 ca_v=t1_18v+t2_18v,ce_v=g_c_L17_3[ci].v+t1_18v;u32 w18=s1(w16)+ml.w[11]+s0(ml.w[3])+ml.w[2];
if(ds0_add(w18,B31_DK)!=(0u-R42_DW17)||ds1_add(w18,B31_DK)!=(0u-R42_DW13))return 0u;
if(((ca_v+w18)&CORE_XA)!=RING_APM||((ce_v+w18)&CORE_ME4_2Q)!=CORE_VE4_2Q)return 0u;
if(g_macro_n_g1>=R42_CAP_G1_MACRO)return 0u;
g_macro_n_g1++;state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);u32 neq_m=(ml.w[6]^mr.w[6])|(ml.w[7]^mr.w[7])|(ml.w[8]^mr.w[8])|(ml.w[9]^mr.w[9])|(ml.w[10]^mr.w[10])|(ml.w[11]^mr.w[11])|(ml.w[12]^mr.w[12])|(ml.w[13]^mr.w[13])|(ml.w[14]^mr.w[14])|(ml.w[15]^mr.w[15]);
if(diff!=0u||neq_m==0u)return 0u;
#define OUT_W(i) do { \
store_u32_be(&g_r42_out_m0[4u*(i)],b0.w[(i)]);\
store_u32_be(&g_r42_out_m1[4u*(i)],b0.w[(i)]);\
store_u32_be(&g_r42_out_m0[64u+4u*(i)],ml.w[(i)]);\
store_u32_be(&g_r42_out_m1[64u+4u*(i)],mr.w[(i)]);\
}while(0)
OUT_W(0);OUT_W(1);OUT_W(2);OUT_W(3);OUT_W(4);OUT_W(5);OUT_W(6);OUT_W(7);OUT_W(8);OUT_W(9);OUT_W(10);OUT_W(11);OUT_W(12);OUT_W(13);OUT_W(14);OUT_W(15);
#undef OUT_W
g_r42_found=1u;return 1u;}LOCAL_NOINLINE u32 check_w7_hit_r42(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,u32 e42,u32 f42,u32 g42,u32 h42,u32 ci){
if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){
g_macro_n_w7++;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);u32 f4i=(u32)g_c_F4[ci].v,d6i=(u32)g_c_D6[ci].v,cdw6=(d6i?g_pp_dw_front_a[1]:g_pp_dw_front_a[0]),ct7=(d6i?g_pp_t_wt1_a[1]:g_pp_t_wt1_a[0]),cneg14=0u-(f4i?g_pp_dw_m4_a[1]:g_pp_dw_m4_a[0]);
u32 w7p=g_c_C7B[ci].v-a42;u32 dw7=g_c_DW7[ci].v;
if(ds0_add(w7p,dw7)==ct7){
u32 a3=a42+SHA256_IV_0;u32 sg_f=a42+g_c_CGIV[ci].v;u32 maj_f=g_c_M54B[ci].v^(g_c_M54X[ci].v&a3);u32 ch_f=(~g_c_CH54B[ci].v)^(g_c_CH54X[ci].v&sg_f);u32 w6p=(g_c_C6B[ci].v-2u)-b42+maj_f-ch_f;
if(ds0_add(w6p,cdw6)==cneg14&&g_macro_n_f67<R42_CAP_F67_MACRO){
g_macro_n_f67++;state8_t cv1;cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;b0.w[15]=w15;
if(confirm_candidate_r42(b0,cv1,ci))return 1u;
}}}return 0u;}
#define R42_RND_MAJ_K(w, k) do { \
u32 _t1=h+bool_S1_64(e)+bool_add_const32_k(CH(e,f,g),(k))+(w);\
u32 _xn=a^b;\
u32 _t2=bool_S0_64(a)+((_xn&xab)^b);\
xab=_xn;\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;\
}while(0)
LOCAL_NOINLINE u32 run_window_r42(void){const u32 lv0=g_p2_live_0,lv1=g_p2_live_1,lv2=g_p2_live_2,lv3=g_p2_live_3,lv4=g_p2_live_4,lv5=g_p2_live_5;turboshake128_block_1344();blk16_t b0;b0.w[0]=((u32)(g_ts_0));b0.w[1]=((u32)(g_ts_0>>32u));b0.w[2]=((u32)(g_ts_1));b0.w[3]=((u32)(g_ts_1>>32u));b0.w[4]=((u32)(g_ts_2));b0.w[5]=((u32)(g_ts_2>>32u));b0.w[6]=((u32)(g_ts_3));b0.w[7]=((u32)(g_ts_3>>32u));b0.w[8]=((u32)(g_ts_4));b0.w[9]=((u32)(g_ts_4>>32u));b0.w[10]=((u32)(g_ts_5));b0.w[11]=((u32)(g_ts_5>>32u));
b0.w[12]=((u32)(g_ts_6));b0.w[13]=((u32)(g_ts_6>>32u));b0.w[14]=((u32)(g_ts_7));u32 w15_hi=((u32)(g_ts_7>>32u))&0xFFFF0000u;b0.w[15]=w15_hi;u32 a15=SHA256_IV_0,b15=SHA256_IV_1,c15=SHA256_IV_2,d15=SHA256_IV_3;u32 e15=SHA256_IV_4,f15=SHA256_IV_5,g15=SHA256_IV_6,h15=SHA256_IV_7;sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[0],SHA256_K_0);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[1],SHA256_K_1);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[2],SHA256_K_2);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[3],SHA256_K_3);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[4],SHA256_K_4);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[5],SHA256_K_5);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[6],SHA256_K_6);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[7],SHA256_K_7);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[8],SHA256_K_8);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[9],SHA256_K_9);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[10],SHA256_K_10);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[11],SHA256_K_11);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[12],SHA256_K_12);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[13],SHA256_K_13);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[14],SHA256_K_14);u32 t1_15_base=h15+S1(e15)+CH(e15,f15,g15)+SHA256_K_15+w15_hi;u32 a16_base=t1_15_base+S0(a15)+MAJ(a15,b15,c15);u32 e16_base=d15+t1_15_base;u32 hw16=s1(b0.w[14])+b0.w[9]+s0(b0.w[1])+b0.w[0];u32 c17=b0.w[10]+s0(b0.w[2])+b0.w[1];u32 hw18=s1(hw16)+b0.w[11]+s0(b0.w[3])+b0.w[2];u32 c19=b0.w[12]+s0(b0.w[4])+b0.w[3];u32 hw20=s1(hw18)+b0.w[13]+s0(b0.w[5])+b0.w[4];u32 hw20_k20=hw20+SHA256_K_20;
u32 c21=b0.w[14]+s0(b0.w[6])+b0.w[5];u32 c22p=w15_hi+s1(hw20)+s0(b0.w[7])+b0.w[6];u32 c23=hw16+s0(b0.w[8])+b0.w[7];u32 c24=s0(b0.w[9])+b0.w[8];u32 c25=hw18+s0(b0.w[10])+b0.w[9];u32 c26=s0(b0.w[11])+b0.w[10];u32 c27=hw20+s0(b0.w[12])+b0.w[11];u32 c28=s0(b0.w[13])+b0.w[12];u32 c29=s0(b0.w[14])+b0.w[13];u32 s0_w16p=s0(hw16)+w15_hi;u32 s0_w18=s0(hw18),s0_w20=s0(hw20);u32 c_r16=g15+SHA256_K_16+hw16;u32 c_r17=f15+SHA256_K_17+c17;u32 c_r18=e15+SHA256_K_18+hw18;
u32 a15_xor_b15=a15^b15,e15_xor_f15=e15^f15;
#define _LC(i) u32 cg_##i=g_c_CGIV[i##u].v,mb_##i=g_c_M54B[i##u].v,mx_##i=g_c_M54X[i##u].v,cb_##i=g_c_CH54B[i##u].v,cx_##i=g_c_CH54X[i##u].v,c6_##i=g_c_C6B[i##u].v,f4_##i=(u32)g_c_F4[i##u].v,d6_##i=(u32)g_c_D6[i##u].v
#define _LC8(a,b,c,d,e,f,g,h) _LC(a);_LC(b);_LC(c);_LC(d);_LC(e);_LC(f);_LC(g);_LC(h)
_LC8(0,1,2,3,4,5,6,7);_LC8(8,9,10,11,12,13,14,15);_LC8(16,17,18,19,20,21,22,23);_LC8(24,25,26,27,28,29,30,31);_LC8(32,33,34,35,36,37,38,39);_LC8(40,41,42,43,44,45,46,47);
_LC8(48,49,50,51,52,53,54,55);_LC8(56,57,58,59,60,61,62,63);_LC8(64,65,66,67,68,69,70,71);_LC8(72,73,74,75,76,77,78,79);_LC8(80,81,82,83,84,85,86,87);_LC8(88,89,90,91,92,93,94,95);
_LC8(96,97,98,99,100,101,102,103);_LC8(104,105,106,107,108,109,110,111);_LC8(112,113,114,115,116,117,118,119);_LC8(120,121,122,123,124,125,126,127);_LC8(128,129,130,131,132,133,134,135);_LC8(136,137,138,139,140,141,142,143);
_LC8(144,145,146,147,148,149,150,151);_LC8(152,153,154,155,156,157,158,159);_LC8(160,161,162,163,164,165,166,167);_LC8(168,169,170,171,172,173,174,175);_LC8(176,177,178,179,180,181,182,183);_LC8(184,185,186,187,188,189,190,191);
#undef _LC8
#undef _LC
for(u32 cvi=0u;cvi<R42_WIN_DRAWS;cvi++){
u32 w15=w15_hi|cvi;u32 a=bool_add_u32_u16(a16_base,cvi),b=a15,c=b15,d=c15;u32 e=bool_add_u32_u16(e16_base,cvi),f=e15,g=f15,h=g15;u32 xab=a^a15;{u32 t1=c_r16+bool_S1_64(e)+(f15^(e&e15_xor_f15));u32 t2=bool_S0_64(a)+((xab&a15_xor_b15)^a15);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}u32 s1_w15=bool_s1_54(w15),w17=s1_w15+c17;{u32 t1=c_r17+s1_w15+bool_S1_64(e)+CH(e,f,g);u32 xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
{u32 t1=c_r18+bool_S1_64(e)+CH(e,f,g);u32 xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}u32 w19=bool_s1_54(w17)+c19;R42_RND_MAJ_K(w19,SHA256_K_19);{u32 t1=h+bool_S1_64(e)+CH(e,f,g)+hw20_k20;u32 xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}u32 w21=bool_s1_54(w19)+c21;R42_RND_MAJ_K(w21,SHA256_K_21);u32 w22=bool_add_u32_u16(c22p,cvi);R42_RND_MAJ_K(w22,SHA256_K_22);
u32 w23=bool_s1_54(w21)+c23;R42_RND_MAJ_K(w23,SHA256_K_23);u32 w24=bool_s1_54(w22)+w17+c24;R42_RND_MAJ_K(w24,SHA256_K_24);u32 w25=bool_s1_54(w23)+c25;R42_RND_MAJ_K(w25,SHA256_K_25);u32 w26=bool_s1_54(w24)+w19+c26;R42_RND_MAJ_K(w26,SHA256_K_26);u32 w27=bool_s1_54(w25)+c27;R42_RND_MAJ_K(w27,SHA256_K_27);u32 w28=bool_s1_54(w26)+w21+c28;R42_RND_MAJ_K(w28,SHA256_K_28);u32 w29=bool_s1_54(w27)+w22+c29;R42_RND_MAJ_K(w29,SHA256_K_29);
u32 w30=bool_s1_54(w28)+w23+bool_s0_61(w15)+b0.w[14];R42_RND_MAJ_K(w30,SHA256_K_30);u32 w31=bool_s1_54(w29)+w24+bool_add_u32_u16(s0_w16p,cvi);R42_RND_MAJ_K(w31,SHA256_K_31);u32 w32=bool_s1_54(w30)+w25+bool_s0_61(w17)+hw16;R42_RND_MAJ_K(w32,SHA256_K_32);u32 w33=bool_s1_54(w31)+w26+s0_w18+w17;R42_RND_MAJ_K(w33,SHA256_K_33);u32 w34=bool_s1_54(w32)+w27+bool_s0_61(w19)+hw18;R42_RND_MAJ_K(w34,SHA256_K_34);u32 w35=bool_s1_54(w33)+w28+s0_w20+w19;R42_RND_MAJ_K(w35,SHA256_K_35);
u32 w36=bool_s1_54(w34)+w29+bool_s0_61(w21)+hw20;R42_RND_MAJ_K(w36,SHA256_K_36);u32 w37=bool_s1_54(w35)+w30+bool_s0_61(w22)+w21;R42_RND_MAJ_K(w37,SHA256_K_37);u32 w38=bool_s1_54(w36)+w31+bool_s0_61(w23)+w22;R42_RND_MAJ_K(w38,SHA256_K_38);u32 w39=bool_s1_54(w37)+w32+bool_s0_61(w24)+w23;R42_RND_MAJ_K(w39,SHA256_K_39);u32 w40=bool_s1_54(w38)+w33+bool_s0_61(w25)+w24;R42_RND_MAJ_K(w40,SHA256_K_40);u32 w41=bool_s1_54(w39)+w34+bool_s0_61(w26)+w25;
u32 t1_41=h+bool_S1_64(e)+bool_add_const32_k(CH(e,f,g),SHA256_K_41)+w41;u32 t2_41=bool_S0_64(a)+(((a^b)&xab)^b);u32 a42=t1_41+t2_41;u32 a3=a42+SHA256_IV_0;u32 nb42=~a;u64 m1_0=0ULL,m1_1=0ULL,m1_2=0ULL,m2_0=0ULL,m2_1=0ULL,m2_2=0ULL,m3_0=0ULL,m3_1=0ULL,m3_2=0ULL,m4_0=0ULL,m4_1=0ULL,m4_2=0ULL;
if(g_macro_s1_open){
u32 so2=g_macro_s2_open,so3=g_macro_s3_open,so4=g_macro_s4_open,wo=g_macro_w7_open;
#define _STG(i,lv,sh,m1,m2,m3,m4) do{ \
u32 _cs0=0u,_p0=((lv>>(sh))&1u)&bool_f6_s0_u(a3,nb42,a42,cg_##i,mb_##i,mx_##i,cb_##i,cx_##i,c6_##i,f4_##i,&_cs0); \
if(_p0){(m1)|=(1ULL<<((i)&63u));u32 _cs1=0u,_w5=0u,_p1=bool_f6_s1_u(a3,nb42,a42,cg_##i,mb_##i,mx_##i,cb_##i,cx_##i,c6_##i,_cs0,d6_##i,&_cs1,&_w5); \
if(_p1&so2){(m2)|=(1ULL<<((i)&63u));u32 _cs2=0u,_w9=0u,_w10=0u,_p2=bool_f6_s2_u(a3,nb42,a42,cg_##i,mb_##i,mx_##i,cb_##i,cx_##i,c6_##i,_cs1,_w5,d6_##i,&_cs2,&_w9,&_w10); \
if(_p2&so3){(m3)|=(1ULL<<((i)&63u));u32 _cs3=0u,_w12=0u,_w13=0u,_p3=bool_f6_s3_u(a3,nb42,a42,cg_##i,mb_##i,mx_##i,cb_##i,cx_##i,c6_##i,_cs2,_w5,_w9,d6_##i,&_cs3,&_w12,&_w13); \
if(_p3&so4){(m4)|=(1ULL<<((i)&63u));u32 _p4=bool_f6_s4_u(a3,nb42,a42,cg_##i,mb_##i,mx_##i,cb_##i,cx_##i,c6_##i,_cs3,_w5,_w9,_w10,_w12,_w13,f4_##i,d6_##i); \
if(_p4&wo){u32 e42=d+t1_41;if(check_w7_hit_r42(b0,w15,a42,a,b,c,e42,e,f,g,(u32)(i)))return 1u;}}}}}}while(0)
#define _STG8(a,b,c,d,e,f,g,h,lv,m1,m2,m3,m4) _STG(a,lv,(a)&31u,m1,m2,m3,m4);_STG(b,lv,(b)&31u,m1,m2,m3,m4);_STG(c,lv,(c)&31u,m1,m2,m3,m4);_STG(d,lv,(d)&31u,m1,m2,m3,m4);_STG(e,lv,(e)&31u,m1,m2,m3,m4);_STG(f,lv,(f)&31u,m1,m2,m3,m4);_STG(g,lv,(g)&31u,m1,m2,m3,m4);_STG(h,lv,(h)&31u,m1,m2,m3,m4)
_STG8(0,1,2,3,4,5,6,7,lv0,m1_0,m2_0,m3_0,m4_0);_STG8(8,9,10,11,12,13,14,15,lv0,m1_0,m2_0,m3_0,m4_0);_STG8(16,17,18,19,20,21,22,23,lv0,m1_0,m2_0,m3_0,m4_0);_STG8(24,25,26,27,28,29,30,31,lv0,m1_0,m2_0,m3_0,m4_0);
_STG8(32,33,34,35,36,37,38,39,lv1,m1_0,m2_0,m3_0,m4_0);_STG8(40,41,42,43,44,45,46,47,lv1,m1_0,m2_0,m3_0,m4_0);_STG8(48,49,50,51,52,53,54,55,lv1,m1_0,m2_0,m3_0,m4_0);_STG8(56,57,58,59,60,61,62,63,lv1,m1_0,m2_0,m3_0,m4_0);
_STG8(64,65,66,67,68,69,70,71,lv2,m1_1,m2_1,m3_1,m4_1);_STG8(72,73,74,75,76,77,78,79,lv2,m1_1,m2_1,m3_1,m4_1);_STG8(80,81,82,83,84,85,86,87,lv2,m1_1,m2_1,m3_1,m4_1);_STG8(88,89,90,91,92,93,94,95,lv2,m1_1,m2_1,m3_1,m4_1);
_STG8(96,97,98,99,100,101,102,103,lv3,m1_1,m2_1,m3_1,m4_1);_STG8(104,105,106,107,108,109,110,111,lv3,m1_1,m2_1,m3_1,m4_1);_STG8(112,113,114,115,116,117,118,119,lv3,m1_1,m2_1,m3_1,m4_1);_STG8(120,121,122,123,124,125,126,127,lv3,m1_1,m2_1,m3_1,m4_1);
_STG8(128,129,130,131,132,133,134,135,lv4,m1_2,m2_2,m3_2,m4_2);_STG8(136,137,138,139,140,141,142,143,lv4,m1_2,m2_2,m3_2,m4_2);_STG8(144,145,146,147,148,149,150,151,lv4,m1_2,m2_2,m3_2,m4_2);_STG8(152,153,154,155,156,157,158,159,lv4,m1_2,m2_2,m3_2,m4_2);
_STG8(160,161,162,163,164,165,166,167,lv5,m1_2,m2_2,m3_2,m4_2);_STG8(168,169,170,171,172,173,174,175,lv5,m1_2,m2_2,m3_2,m4_2);_STG8(176,177,178,179,180,181,182,183,lv5,m1_2,m2_2,m3_2,m4_2);_STG8(184,185,186,187,188,189,190,191,lv5,m1_2,m2_2,m3_2,m4_2);
#undef _STG8
#undef _STG
g_macro_n_s1=bool_add_u64_u8(g_macro_n_s1,(u32)(bool_popcnt64(m1_0)+bool_popcnt64(m1_1)+bool_popcnt64(m1_2)));g_macro_s1_open=(u32)(g_macro_n_s1<R42_CAP_S1_MACRO);
if(so2){g_macro_n_s2=bool_add_u64_u8(g_macro_n_s2,(u32)(bool_popcnt64(m2_0)+bool_popcnt64(m2_1)+bool_popcnt64(m2_2)));g_macro_s2_open=(u32)(g_macro_n_s2<R42_CAP_S2_MACRO);}
if(so3){g_macro_n_s3=bool_add_u64_u8(g_macro_n_s3,(u32)(bool_popcnt64(m3_0)+bool_popcnt64(m3_1)+bool_popcnt64(m3_2)));g_macro_s3_open=(u32)(g_macro_n_s3<R42_CAP_S3_MACRO);}
if(so4){g_macro_n_s4=bool_add_u64_u8(g_macro_n_s4,(u32)(bool_popcnt64(m4_0)+bool_popcnt64(m4_1)+bool_popcnt64(m4_2)));g_macro_s4_open=(u32)(g_macro_n_s4<R42_CAP_S4_MACRO);}
}}
#undef R42_RND_MAJ_K
return 0u;}LOCAL_NOINLINE u32 phase2_online_r42(void){const u64 lim_hi=R42_G_MACRO_HI,lim_lo=R42_G_MACRO_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
u32 lv0=0u,lv1=0u,lv2=0u,lv3=0u,lv4=0u,lv5=0u;
for(u32 ci=0u;ci<192u;ci++){if(ci<g_ncores){u32 sh=ci&31u;if(ci<32u)lv0|=1u<<sh;else if(ci<64u)lv1|=1u<<sh;else if(ci<96u)lv2|=1u<<sh;else if(ci<128u)lv3|=1u<<sh;else if(ci<160u)lv4|=1u<<sh;else lv5|=1u<<sh;}}
for(u32 ci=g_ncores;ci<R42_MAX_CORES;ci++){g_c_MF[ci].v=0xFFFFFFFFu;g_c_VF[ci].v=0u;}
g_p2_live_0=lv0;g_p2_live_1=lv1;g_p2_live_2=lv2;g_p2_live_3=lv3;g_p2_live_4=lv4;g_p2_live_5=lv5;g_macro_n_w7=0u;g_macro_n_f67=0u;g_macro_n_g1=0u;g_macro_w7_open=1u;g_macro_n_s1=0ULL;g_macro_n_s2=0ULL;g_macro_n_s3=0ULL;g_macro_n_s4=0ULL;g_macro_s1_open=1u;g_macro_s2_open=1u;g_macro_s3_open=1u;g_macro_s4_open=1u;
for(u32 kw=0u;kw<R42_K_MACRO;kw++){
if(run_window_r42())return 1u;
}lo++;
if(lo==0ULL)hi++;
}return 0u;}
u32 r42_9344_k2b4_dw6_m192_v2_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_attack_params();turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);g_ncores=0u;g_r42_found=0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();}
```

## 8. Per-Source-Site `int32_add` Extraction (Dec-26 Hardening: Explicit Per-Function / Per-Loop Counts with Enforced Loop Caps)
Every `int32_add` ledger count below is the **exact worst-case count of executed u32 `+` operators**, re-extracted per source site from the embedded C (Section 6) by the rule: each `+` token whose operands are `u32` = one `int32_add`; each single-add helper (`bool_add_const32_k`, `bool_add_u32_u16`, `add_3x_pop_to_u64`, `bool_add_u64_u8`) = one add **billed where its helper is billed** (direct `p2_bool_a3_sweep` for the 26 u32 helpers and the 4 popcnt sums; `p2_int64_add`/direct for the u64 helpers), never in both places. `bool_popcnt64` returns `u64` (L1426), so the `+` joining its results are `u64` adds, not `int32_add`. Re-extraction rule (reproducible by hand or with any token counter over the embedded C): count every `+` token whose operands are `u32`, expand each `R42_RND_MAJ_K` invocation to its 6 raw `+`, exclude the `u64` popcount sums; the per-line rows below sum to `203` and `+ cvi++` gives `204`.

### 8.1 Phase-2 `p2_int32_add` = `R42_WIN_DRAWS(65536) * N_SUB(17179869184) * 204` + `A1` + `A2` + `A4a/b/c` (== ledger `3508116873396`)
Loop caps enforced by the program (not estimates): `for(u32 cvi=0u;cvi<R42_WIN_DRAWS;cvi++)` with `#define R42_WIN_DRAWS 65536u` (L1535/L585) = `17179869184` draws per macro; `for(u32 kw=0u;kw<R42_K_MACRO;kw++)` with `#define R42_K_MACRO 262144u` (L1572/L586); the `while(hi<lim_hi||...)` macro loop bounded by `R42_G_MACRO` (L1567). The draw loop has no `break` other than `return 1u` on success (which ends the attack), so every non-final draw executes all 204 adds.

|Site (proof line)|Function / loop|Source statement(s)|`u32 +` per draw|Count|
|---|---|---|---|---:|
|L1513-L1518|`R42_RND_MAJ_K(w,k)` macro body (1 helper `bool_add_const32_k` billed direct)|`_t1=h+S1(e)+[K]+(w)`: 3; `_t2=S0(a)+Maj`: 1; `e=d+_t1`: 1; `a=_t1+_t2`: 1|6|6 per invocation|
|L1536|`run_window_r42` draw prologue + r16, r17|`bool_add_u32_u16` x2 (helpers, direct); r16: `c_r16+S1+(f15^..)` 2, `S0+(..)` 1, `d+t1` 1, `t1+t2` 1 = 5; `w17=s1(w15)+c17` 1; r17: `c_r17+s1_w15+S1(e)+CH` 3, `S0+` 1, `d+t1` 1, `t1+t2` 1 = 6|12|12|
|L1537|r18, r20 explicit + w19, w21, w22 + `RND`x3 (r19,21,23)|r18: 5; `w19=s1(w17)+c19`: 1; r20: `h+S1+CH+hw20` 3, `S0+` 1, `d+t1` 1, `t1+t2` 1 = 6; `w21=s1(w19)+c21`: 1; `w22=bool_add_u32_u16(c22p,cvi)` helper (direct); `RND` x3 = 18|31|31|
|L1538|r23..r29: `RND`x7 + schedule adds|`RND`x7 = 42; `w23` 1, `w24=s1(w22)+w17+c24` 2, `w25` 1, `w26=s1(w24)+w19+c26` 2, `w27` 1, `w28=s1(w26)+w21+c28` 2, `w29=s1(w27)+w22+c29` 2 = 11|53|53|
|L1539|r30..r35: `RND`x6 + schedule adds|`RND`x6 = 36; `w30=s1(w28)+w23+s0(w15)+b0.w[14]` 3, `w31=s1(w29)+w26+[cvi helper]` 2, `w32=s1(w30)+w25+s0(w17)+hw16` 3, `w33=s1(w31)+w26+s0_w18+w17` 3, `w34=s1(w32)+w27+s0(w19)+hw18` 3, `w35=s1(w33)+w28+s0_w20+w19` 3 = 17|53|53|
|L1540|r36..r40: `RND`x5 + schedule adds|`RND`x5 = 30; `w36..w40` each `s1(..)+w+s0(..)+w` = 3 -> 15; `w41=s1(w39)+w34+s0(w26)+w25` 3|48|48|
|L1541|r41 tail (explicit, no macro)|`t1_41=h+S1(e)+[K41 helper]+w41`: 3; `t2_41=S0(a)+Maj`: 1; `a42=t1_41+t2_41`: 1; `a3=a42+SHA256_IV_0`: 1|6|6|
|L1535|`cvi` loop control|`cvi++` increment (u32 add) executed once per draw|1|1|
|L1560-L1563|`g_macro_n_s*` popcount accumulation|`(bool_popcnt64(a)+bool_popcnt64(b)+bool_popcnt64(c))`: 2 `+` each, but `bool_popcnt64` returns `u64` -> `u64` adds, billed as direct `add_3x_pop_to_u64` (`4x217`, Table 2.5 L137) and `bool_add_u64_u8` -> NOT `int32_add`|0|0|
|L1545-L1550|`_STG` filter (per live core, `<=192`/draw)|`bool_f6_s0..s4_u`, `check_w7_hit_r42`: no u32 `+` at the call sites; `(1ULL<<(i&63u))` is shift/or; `e42=d+t1_41` (1) executes only on the terminal `_p4&wo` hit immediately followed by `return 1u`, and is billed in `check_w7_hit_r42` direct work|0|0|
|**Total per draw**||`6+12+31+53+53+48+6+1`||**204**|

Checks: `RND` invocations per draw = `3+7+6+5 = 21` (r19, r21, r23, r24, r26, r27, r28, r29, r30, r31, r32, r33, r34, r35, r36, r37, r38, r39, r40 and r22, r25); rounds r16..r41 = 26 rounds = 21 macro + 5 explicit (r16, r17, r18, r20, r41); each round costs 7 adds = `h+S1+K+w` (3) + `S0+Maj` (1) + `d+T1` (1) + `T1+T2` (1), of which the `K` term is the single-add helper `bool_add_const32_k` (26 per draw) billed as direct gate work in `p2_bool_a3_sweep` (L33: `22*bool_add_const32_k + 4*bool_add_u32_u16`). Mechanical split of the 203 raw `u32 +` (per source line; per-line rows above sum to `12+31+53+53+48+6+1 = 204`): `RND` macro bodies `21*6 = 126`; message-schedule terms `w17,w19,w21,w23,w24..w41` = `49`; the five explicit rounds r16 (5), r17 (6), r18 (5), r20 (6) and the r41 tail (6) = `28`; `126 + 49 + 28 = 203`; plus `cvi++` = **204** == ledger. Per macro: `17179869184 * 204 = 3504693313536` == ledger term `A3_sweep_r15_41`.

### 8.2 Phase-1 `p1_int32_add` = `13597645115701463741354896` (per-region `mult * ops/iter`, each `mult` a program-enforced loop cap)
|Region|Enforcing loop / cap (source)|`mult`|`ops/iter`|Product|
|---|---|---:|---:|---:|
|`D0_p1_win_ctrl`|`phase1_window_ctrl` straight-line, once per window|1|16|16|
|`D0_p1_sub_loop`|`for(sub=0;sub<N_SUB;sub++)`, `N_SUB = 1<<34 = 17179869184`|17179869184|1|17179869184|
|`D1_blk_loop`|`WIN_P1_OUT = N_SUB * SUB_BLKS`, `SUB_BLKS = 1<<46 = 70368744177664` (per-window outer cap)|1208925819614629174706176|1|1208925819614629174706176|
|`D5_close_eq13`|`mult = 142025517848755936` (`<= D1` leaves reaching F13 close-out)|142025517848755936|75661428|10745853492876362141236608|
|`D6_ext12_r12`|`mult = 18254991061454436` (`<= D1` leaves reaching R12 extend)|18254991061454436|75497536|1378206844841834494269696|
|`D8_s3_r8_f7_ver`|`mult = 1276104891216741632` (`<= D1` F7 verifications)|1276104891216741632|200001|255222254348239543141632|
|`D7a_rch_dp`|`for(dp=0;dp<2048;dp++)` (`<= 2048`/leaf), `mult = 568102071395023744`|568102071395023744|2048|1163473042217008627712|
|`D7b_rch_dfs`|`<= 16` DFS steps/leaf, `mult = 517076936135262468992`|517076936135262468992|16|8273230978164199503872|
|**Sum**||||**13597645115701463741354896**|

All eight products and their sum equal the ledger expression `8826741550 * 13597645115701463741354896` term-by-term (Section C95-p1c). The `mult` of every `D*` region is bounded by the enclosing `D1_blk_loop` cap (`mult <= 1208925819614629174706176`) and the ops/iter figures are straight-line `+` counts of the cited loop bodies (C95-p1c), so no count depends on a measured sample.

### 8.3 Phase-2 `p2_int32_select` = `R42_CAP_W7_MACRO(126000000) * 3` + `R42_CAP_F67_MACRO(11500000) * 3` = `412500000` (per-source-site extraction of every runtime 32-bit `?:` in the embedded C, each `mult` a program-enforced loop cap)
Re-extraction rule (reproducible by hand or with any token counter over the embedded C, Section 6): scan the complete Phase-2 C range `L1426-L1580`, the last `156` lines of the embedded C (`bool_*` helpers, `confirm_candidate_r42`, `check_w7_hit_r42`, `run_window_r42`, `phase2_online_r42`) for the `?` token after stripping comments and string literals; every `cond ? a : b` whose operands `a`, `b` are `u32` values is one `int32_select` (`MUX2` on 32 bits = `96` g, Section 2.1). The complete scan yields exactly **7** `?` tokens: **6** are runtime 32-bit selections (the rows below) and **1** is the 1-bit boolean `return(g_ncores>0u)?1u:0u;` at `L1426` (the `phase1_collect_routeB_cores` epilogue; operands are the constants `1u`/`0u` and the result feeds a 1-bit `wb`, so it is not a 32-bit select and its gate is carried by the `D8` / dispatcher `dc` rows). No other `?:` exists in the Phase-2 range; Phase-1 `?:` sites (`L1064`, `L1065`, `L1067`, `L1068`, `L1087`, `L1234`, `L1240`, `L1250`, `L1254`, `L1286`, `L1287`, `L1293`, `L1307`, `L1326`, `L1327`-`L1399`) are billed in `p1_int32_select` (Table 3.3, C95-p1c), which is non-zero.

Loop caps enforced by the program (not estimates): `check_w7_hit_r42` is called from the single call site `L1548` (`if(_p4&wo){...if(check_w7_hit_r42(...))return 1u;}`) and its whole body is gated by `if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){` (`L1504`), with `g_macro_n_w7++` (`L1505`) executed unconditionally inside that guard before the selects; `#define R42_CAP_W7_MACRO 126000000u` (`L589`). `confirm_candidate_r42` is called from the single call site `L1511` and only after `g_macro_n_f67++` (`L1510`) inside `if(ds0_add(w6p,cdw6)==cneg14&&g_macro_n_f67<R42_CAP_F67_MACRO){` (`L1509`); `#define R42_CAP_F67_MACRO 11500000u` (`L594`). Both counters are per macro-window (`g_macro_n_*` reset by `A1_macro_win_ctrl`, C95-p2a) and are strictly incremented by exactly one per call, so `g_macro_n_w7 <= 126000000` and `g_macro_n_f67 <= 11500000` bound the number of body executions of each function per macro.

|Site (proof line)|Function|Guard / enforcing cap (source)|Source statement(s) (verbatim from the embedded C)|32-bit `?:`|`mult` per macro|Count|
|---|---|---|---|---:|---:|---:|
|L1505|`check_w7_hit_r42`|`if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){` (`L1504`), `g_macro_n_w7++` (`L1505`), `R42_CAP_W7_MACRO 126000000u` (`L589`); executes before any `return`|`cdw6=(d6i?g_pp_dw_front_a[1]:g_pp_dw_front_a[0])`|1|126000000|126000000|
|L1505|`check_w7_hit_r42`|same guard, same execution|`ct7=(d6i?g_pp_t_wt1_a[1]:g_pp_t_wt1_a[0])`|1|126000000|126000000|
|L1505|`check_w7_hit_r42`|same guard, same execution|`cneg14=0u-(f4i?g_pp_dw_m4_a[1]:g_pp_dw_m4_a[0])`|1|126000000|126000000|
|L1479|`confirm_candidate_r42`|reached on every call (no `return` between the `L1468` prologue and `L1479`); calls bounded by `g_macro_n_f67<R42_CAP_F67_MACRO` (`L1509`), `g_macro_n_f67++` (`L1510`), `R42_CAP_F67_MACRO 11500000u` (`L594`)|`cd14=(cf4?g_pp_dw_m4_a[1]:g_pp_dw_m4_a[0])`|1|11500000|11500000|
|L1479|`confirm_candidate_r42`|same guard, same execution|`cdw6=(cd6?g_pp_dw_front_a[1]:g_pp_dw_front_a[0])`|1|11500000|11500000|
|L1479|`confirm_candidate_r42`|same guard, same execution|`ct7=(cd6?g_pp_t_wt1_a[1]:g_pp_t_wt1_a[0])`|1|11500000|11500000|
|**Total per macro**||`3 * 126000000 + 3 * 11500000`|||**412500000**|

Checks: `378000000 + 34500000 = 412500000` == ledger `p2_int32_select` per-macro count (Table 3.4, C95-p2c); `412500000 * 96 = 39600000000` g == ledger `Gates / Macro`. Both `mult`s are the same enforced caps already used by `A4a_w7_loop_scan`/`A4b_w7_f67_verify` (`126000000`) and `A4c_confirm_bridge` (`11500000`) in C95-p2a/C95-p2c, so the select row is bounded by exactly the same program counters as the surrounding `int32_add`/`int32_subtract`/`ucompare` rows; no count depends on a measured sample. The selection conditions (`d6i`, `f4i`, `cf4`, `cd6`) are runtime 1-bit values read from the `g_c_D6`/`g_c_F4` core banks, so these are genuine data-dependent selections and are billed as `MUX2` at the full `96` g cap rather than as free wiring.

### 8.4 `top_level_dispatcher` = `4755` = exact sum of the three Table 2.2 subtotals
Table 2.2 (L47-L50) exhibits three subtotals `1539` (`turboshake128_init_coins`), `651` (`preprocess_derive_attack_params` + init + Phase-1/2 dispatch; inner sum `96+96+99+162+198 = 651`) and `2565` (loop init/exit/return; its listed terms `384+639+320+384+639+99 = 2465`, so `2565` is a conservative upper bound that is kept unchanged rather than reduced). The direct component is the **exact sum** `1539 + 651 + 2565 = 4755`, which is `>=` every row and `>=` the inner sums, so it is a supported upper bound for the dispatcher (ledger `top_level_dispatcher = 4755`, Table 2.2 total row).
