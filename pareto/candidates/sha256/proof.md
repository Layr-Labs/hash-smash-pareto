# SHA-256 `R=42` (`0x05fe0000`, Route-B `v9-fixed`: `rk8 K=48 + h987 CE*=0x0bf64000 + S32_L12 + Kreyvium-128b + dc7_k5_clean.h + HONEST_5STG M=16`, fixed-split, zero `AS-KBW`/`H8`)

- **Exact claim (`collision-gates-v3`, `mem=20`, `adv=0`, `p_succ=0.39`):** `B_TOT=55206787330266379090917943502023707580396527` | `D_42=64853` | `N_42=72913` | **`time_log2=129.322868036001`** (`-0.285295` b vs `v8c` `129.608162647341`, `-0.900720` b vs `v7c` `130.223588459372`) | `preprocessing_log2=128.077487581457` (`P0`=`2211288145999937748`=`44.954707046005` b + `P1_G_WIN=8904626153083` windows) | `online_log2=128.532516906201` (`R42_G_MACRO=42574374192378130166972416` macros, `lg_cnt=97.138<98`).
- **C99 (`r42_v9_fixed_rk8_k48.c`):** `280233` B, `3413` lines, SHA-256 `73c6ccf04e592299403042af96dbc9185b71a0af0b524f348bd573f7e497caf0`, `-Os`: `dec=650729`, `tot_ram_chain=690305` B (`P1-s32-rch`=39064 B, spare `358271` B); `-O2`: `dec=706663`, `tot_ram_chain=747383` B (spare `301193` B), `nm -u` empty, `clang -std=c11 -pedantic-errors -Werror` pass, PASS [1]..[6] GCC -O2 ASan+UBSan.
- **Fixed-split & zero-rt-idx:** exact `v8c` fixed loop `(P1_G_WIN, R42_G_MACRO)` + `1-exp(-lam_1)` (NO `AS-KBW`, NO `H8`); zero runtime-indexed arrays across `S32_L12` (`switch(h)`), `DC-6` (48-case `switch` + billed `CETRY*(2*read_gates(48,32)+32)`), `DC-7` (`dc7_k5_clean.h`, `noinline`, 0 `[`, 0 `__builtin_*`), `DC-8` (`g_h0..15`, 24 scalar `g_p2_*`), `DC-9` (`switch(idx)`), `DC-10` (24 scalar resets); 80 enforced hard caps.

## 1. Fixed-Split `p_core`, `rk8 K=48` + `h987 CE*=0x0bf64000` & `H3` Panel
- **Zero-double-count `p_core`:** `1.4472*(128/2^32)*2^-11.179348*2^-31.460*(2^-30.533808*0.993)*0.86315*(0.6290*2^-32)*37.746262 = 2^-125.292949` (`1.918952e-38`).
- **Bridge from `p_core`/`lambda_1` to C window completion (exact `v8c` model):** `phase1_collect_routeB_cores` executes up to `P1_G_WIN=8904626153083` independent windows (`WIN_OUT=10880332376531661498613760` outers/win), setting `g_ncores=1u` on the first surviving core (`lambda_1=P1_G_WIN*WIN_OUT*p_core=1.859182`, `p_1_exact=1-exp(-lambda_1)=0.844200>=0.844`). `g_v9_win_ci` locks all siblings within the window to the first surviving `ci`; `phase1_close_f14_survivor` returns `0u` while collecting siblings up to the `M=16` cap (`0..M-2` keep first `M-1`; slot `M-1` preserves `d7==0`), returning `1u` (`g_p1_win_done=1u`) early only once `g_v7_nsib>=16 && g_v7_has_d7_0`. At window end `phase1_collect_routeB_cores` proceeds to Phase 2 whenever `g_ncores>0u` (`1<=g_v7_nsib<=16`), matching `H3`'s exact `Cut#3 M=16`-capped sibling-count PMF (`P0`, `PN` in `verify_r42v9fx_h6_panel.py`).
- **`h987 Track A1` (`G=1, CA=0xfd249417, CE*=0x0bf64000`, `48/48 x 4,608c x 16,384 reps/core = 3.62e9` trials, `0` fails):** `mean=5.16354e-08` (`+0.1161 b` vs `h986`), `-3*SE_core` LCB on every coset `ci=0..47` in `H3`. Single `4,608c` `M#5` panel (`coh_sha256=e9deb0b9b1d93f18d8fd5c3d7d5e0a87cbe1453585bd56cdd06a2078780a5d57`, `tsh_sha256=3a6a66afc19b81f9464e28b761850fca3f71b42e01a5dcbdfdd902bfcf1d8ce1`) + `160`-entry `K=5` `T_{7,sh}` (`min_ret=0.977186`, `wmean=0.998272`).

## 2. Circuit Basis (`collision-gates-v3`), RAM/Stack & Addressed Memory
- `AND2=XOR2=OR2=1`, `NOT=const=rot=shift=wire=0`, `MUX2=wb=3`/bit, `read(M,w)=3w(M-1)`, `write(M,w)=2(M-1)+3wM`, `lsel(8/16/32/64)=744/720/672/576`, `mmrg(8/16/32/64)=24/48/96/192`; `target_compressions` disjoint from `DC-0..DC-11` and `categories`.
|Build|`.text`|`.data`|`.bss`|`dec`|Top-5 `.su`|Peak Chain (`+512 B`)|Total RAM|Spare|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|`-Os`|265189|4|385536|650729|7584|39064 (`P1-s32-rch`)|690305|358271|
|`-O2`|321123|4|385536|706663|7736|40208 (`P1-s32-rch`)|747383|301193|
|Call Chain|`-Os` B|`-O2` B|Frames (`-O2`)|
|---|---:|---:|---|
|`P0-tsh`|3640|3720|`r42_dw7z_32br_attack(96)+preprocess_derive_05fe_constants(544)+pp_derive_tsh_table(1216)+pp_solve_fv6_cube(1864)`|
|`P0-f6aff`|1384|1480|`r42_dw7z_32br_attack(96)+preprocess_derive_05fe_constants(544)+pp_derive_f6_aff_table(840)`|
|`P1-s32-rch`|39064|40208|`r42_dw7z_32br_attack(96)+phase1_collect_routeB_cores(16)+phase1_run_window(32)+phase1_run_subwindow(264)+phase1_eval_outer(56)+dfs_dw7z_05fe_1f38115e_flat(128)+5xs32_run_b0_4(208)+7xs32_exp(208)+20xs32_tail_12(1088)+13xs32_rec_b0_11(1040)+s32_step_base(80)+phase1_close_f14_survivor(1304)+find_rch_all(456)`|
|`P1-s32-s3f7`|38696|39808|`r42_dw7z_32br_attack(96)+phase1_collect_routeB_cores(16)+phase1_run_window(32)+phase1_run_subwindow(264)+phase1_eval_outer(56)+dfs_dw7z_05fe_1f38115e_flat(128)+5xs32_run_b0_4(208)+7xs32_exp(208)+20xs32_tail_12(1088)+13xs32_rec_b0_11(1040)+s32_step_base(80)+phase1_close_f14_survivor(1304)+scan_ch_s0_all(56)`|
|`P1-s32-ver`|38808|39912|`r42_dw7z_32br_attack(96)+phase1_collect_routeB_cores(16)+phase1_run_window(32)+phase1_run_subwindow(264)+phase1_eval_outer(56)+dfs_dw7z_05fe_1f38115e_flat(128)+5xs32_run_b0_4(208)+7xs32_exp(208)+20xs32_tail_12(1088)+13xs32_rec_b0_11(1040)+s32_step_base(80)+phase1_close_f14_survivor(1304)+verify_phase1_core_r42(160)`|
|`P2-conf`|3040|3248|`r42_dw7z_32br_attack(96)+phase2_online_r42(48)+run_window_r42(1520)+dc7_k5_eval_lane_from_r16(56)+r42_v8b_eval_lane_dc8(624)+confirm_candidate_r42(288)+confirm_full_r42(560)+compress42_reg(56)`|
|`P2-ts`|2024|2104|`r42_dw7z_32br_attack(96)+phase2_online_r42(48)+run_window_r42(1520)+confirm_candidate_r42(288)+turboshake128_block_1344(152)`|

### Table AB-1: Addressed-Memory Domains (45 P0 + 3 P2)
|ID|Ph|`(op,w,ab)`|Unit|Count|Gates|Mapping|
|---|---|---|---:|---:|---:|---|
|`p0_mem_r_ht_k`|P0|`(read,32,15)`|3145632|9126854656|28709726065262592|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_ht_k`|P0|`(write,32,15)`|3211262|293634560|942937504414720|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r_ht_c`|P0|`(read,16,15)`|1572816|1174503808|1847278381283328|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_ht_c`|P0|`(write,16,15)`|1638398|67436672|110488108531456|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r_ht_ab`|P0|`(read,32,15)`|3145632|682807040514|2147859676466134848|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_ht_ab`|P0|`(write,32,15)`|3211262|545337948|1751223029570376|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r_x3_k`|P0|`(read,32,9)`|49056|1610613504|79010256052224|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_x3_k`|P0|`(write,32,9)`|50174|768|38533632|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r_x3_v`|P0|`(read,16,9)`|24528|1610620928|39505310121984|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_x3_v`|P0|`(write,16,9)`|25598|768|19659264|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r_y3_k`|P0|`(read,32,8)`|24480|1610613120|39427809177600|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_y3_k`|P0|`(write,32,8)`|25086|384|9633024|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r_y3_v`|P0|`(read,16,8)`|12240|1610616832|19713950023680|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_y3_v`|P0|`(write,16,8)`|12798|384|4914432|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r_x3`|P0|`(read,32,8)`|24480|768|18800640|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_x3`|P0|`(write,32,8)`|25086|256|6422016|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r_y3`|P0|`(read,32,7)`|12192|384|4681728|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_y3`|P0|`(write,32,7)`|12542|128|1605376|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r_img`|P0|`(read,32,3)`|672|269|180768|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w_img`|P0|`(write,32,3)`|782|8|6256|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r32_ab5`|P0|`(read,32,5)`|2976|8833151932|26287460149632|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w32_ab5`|P0|`(write,32,5)`|3134|4335209576|13586546811184|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r8_ab5`|P0|`(read,8,5)`|744|295617076|219939104544|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w8_ab5`|P0|`(write,8,5)`|830|17066744|14165397520|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r32_ab6`|P0|`(read,32,6)`|6048|1181160606|7143659345088|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w32_ab6`|P0|`(write,32,6)`|6270|2351543134|14744175450180|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r32_ab4`|P0|`(read,32,4)`|1440|6224|8962560|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w32_ab4`|P0|`(write,32,4)`|1566|1776|2781216|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r32_ab2`|P0|`(read,32,2)`|288|2918740|840597120|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w32_ab2`|P0|`(write,32,2)`|390|16|6240|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w32_ab3`|P0|`(write,32,3)`|782|6|4692|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r64_ab5`|P0|`(read,64,5)`|5952|35971399680|214101770895360|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w64_ab5`|P0|`(write,64,5)`|6206|23256367104|144329014247424|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r64_ab4`|P0|`(read,64,4)`|2880|8960|25804800|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w64_ab4`|P0|`(write,64,4)`|3102|576|1786752|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r64_ab3`|P0|`(read,64,3)`|1344|96|129024|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w64_ab3`|P0|`(write,64,3)`|1550|22|34100|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r64_ab2`|P0|`(read,64,2)`|576|388|223488|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w64_ab2`|P0|`(write,64,2)`|774|3|2322|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r64_ab1`|P0|`(read,64,1)`|192|32768|6291456|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w64_ab1`|P0|`(write,64,1)`|386|32768|12648448|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_r32_ab7_tsh`|P0|`(read,32,7)`|12192|224|2731008|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w32_ab7_tsh`|P0|`(write,32,7)`|12542|576|7224192|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w8_ab9_f6`|P0|`(write,8,9)`|13310|768|10222080|base-32B;lane_sel+mask_merge DC-11|
|`p0_mem_w32_ab10_f6`|P0|`(write,32,10)`|100350|768|77068800|base-32B;lane_sel+mask_merge DC-11|
|`p2_mem_w8_ab7`|P2|`(write,8,7)`|3326|87192318345990410581959507968|290001650818764105595597323501568|base-32B;lane_sel+mask_merge DC-11|
|`p2_mem_r32_ab4`|P2|`(read,32,4)`|1440|47923077970914979416109494566912|69009232278117570359197672176353280|base-32B;lane_sel+mask_merge DC-11|
|`p2_mem_r8_ab4`|P2|`(read,8,4)`|360|30691696057788624524849746804736|11049010580803904828945908849704960|base-32B;lane_sel+mask_merge DC-11|
- `Exact_array_to_row_map` (`MUX2`/1-hot, zero rt-idx P2): P0 `g_pp_ht_k/c/ab` (`ab=15`, `base-32B`), `g_pp_f6_am[768]` (`ab=10`), `g_pp_f6_na/ar[384]` (`ab=9`); P1 `g_r13_buf`, `g_r12_buf`, `g_r11_buf`, `g_r10_buf`, `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su`, `dp`, `val`, `stk_s`, `stk_w`, `stk_a`, `g_s3_dp`, `g_s3_valid`, `g_s3_dw_hi`, `g_s3_k_lo`, `g_s3_chd`, `g_s3_s0L_b`, `g_s3_s0R_b`, `g_s3_stk_st`, `g_s3_stk_u`, `g_s3_stk_acc`, `g_s3_w9`, `g_s3_w8`, `g_s3_union`, `g_pp_d13`, `g_pp_w18`, `g_pp_d13_imj0`, `g_pp_d13_imj1`, `g_pp_w14_t`, `g_pp_wf_wit`, `g_pp_tsh_sh`, `g_pp_tsh_d7_0`, `g_pp_tsh_d7_1`, `g_pp_tsh_w7_0`, `g_pp_tsh_w7_1`, `g_pp_tsh_w6`, `g_pp_f6_na`, `g_pp_f6_ar`, `g_pp_f6_am`, `F6_NA`, `F6_AR`, `F6_AM`, `g_v7_sib`, `K`, `b0`, `out` billed in `DC-5`/`DC-6`/`S32`/`DC-11` (`find_rch_all` `dp/val/stk_s/stk_w` `w=8,ab=6`, `stk_a` `w=32,ab=6`; `g_pp_d13/w18/imj0/imj1` `w=32,ab=2`; `g_pp_f6_am` `w=32,ab=10`; `g_pp_f6_na/ar` `w=8,ab=9`; `g_pp_tsh_*` `w=32,ab=7`; `g_pp_wf_wit` `w=32,ab=5`; `g_s3_stk_acc` `w=32,ab=6`; `p2_mem_*` `w=8/32,ab=7/4`).

### Table P0-MEM: `loop*access` Hard Loop-Cap Derivations
|ID|Count|Derivation|Unit|Gates|
|---|---:|---|---:|---:|
|`deriv:p0_mem_r_ht_k`|9126854656|`b_j:256*1048576*32+s14:16777216*32+nd4:1*32768+tsh:16384`|3145632|28709726065262592|
|`deriv:p0_mem_w_ht_k`|293634560|`b_j:256*(32768+1048576)+s14:1*(32768+16777216)+tsh:512`|3211262|942937504414720|
|`deriv:p0_mem_r_ht_c`|1174503808|`d2:8*4194304*2+s15:16777216*2+gm/bj:2*32768+pk:256*1+s14:16777216*64+nd4:1*32768+th11:128*1`|1572816|1847278381283328|
|`deriv:p0_mem_w_ht_c`|67436672|`d2:8*(32768+4194304)+s15/s14:2*(32768+16777216)+c11:128*1`|1638398|110488108531456|
|`deriv:p0_mem_r_ht_ab`|682807040514|`bj:256*1048576*96+sat:128*2048*33+prop0:8454402*2048+gadd:258*16384*32+w14:6*2048*34+pp_prop0:639554473602+f6:23812992`|3145632|2147859676466134848|
|`deriv:p0_mem_w_ht_ab`|545337948|`bj:256*(32768+2*1048576)+s14:1*32768+2*1024+1*384+enum:2*2048+w14:6*4096+tsh:512*5+1024+f6:10972`|3211262|1751223029570376|
|`deriv:p0_mem_r_x3_k`|1610613504|`(d2:8*4194304+s15:16777216)*32+pad:24*32`|49056|79010256052224|
|`deriv:p0_mem_w_x3_k`|768|`init:512*1+ins:256*1`|50174|38533632|
|`deriv:p0_mem_r_x3_v`|1610620928|`(d2:8*4194304+s15:16777216)*32+ins:256*32`|24528|39505310121984|
|`deriv:p0_mem_w_x3_v`|768|`init:512*1+ins:256*1`|25598|19659264|
|`deriv:p0_mem_r_y3_k`|1610613120|`(d2:8*4194304+s15:16777216)*32+pad:12*32`|24480|39427809177600|
|`deriv:p0_mem_w_y3_k`|384|`init:256*1+ins:128*1`|25086|9633024|
|`deriv:p0_mem_r_y3_v`|1610616832|`(d2:8*4194304+s15:16777216)*32+ins:128*32`|12240|19713950023680|
|`deriv:p0_mem_w_y3_v`|384|`init:256*1+ins:128*1`|12798|4914432|
|`deriv:p0_mem_r_x3`|768|`lo19:256*1+d_opt:256*1+b_j:256*1`|24480|18800640|
|`deriv:p0_mem_w_x3`|256|`init_loop:256*1`|25086|6422016|
|`deriv:p0_mem_r_y3`|384|`is_pk:128*1+thr11:128*2`|12192|4681728|
|`deriv:p0_mem_w_y3`|128|`init_loop:128*1`|12542|1605376|
|`deriv:p0_mem_r_img`|269|`t_vals:8*8*4+d13/imj:4*3+d5:1*1`|672|180768|
|`deriv:p0_mem_w_img`|8|`init_loop:8*1`|782|6256|
|`deriv:p0_mem_r32_ab5`|8833151932|`dp:4153728*4096+fv6:258*16384*2112+sat:128*2048*1024+gj/wf:32*32*64+piv:6*2048*1024-B_R64(17449353216)+f6:60175292`|2976|26287460149632|
|`deriv:p0_mem_w32_ab5`|4335209576|`dp:4153728*2112+fv6:258*16384*64+sat:128*2048*64+gj/wf:32*8+1*32-B_W64(4734320640)+f6:9546568`|3134|13586546811184|
|`deriv:p0_mem_r8_ab5`|295617076|`sat:128*2048*992+w14:6*2048*992+f6:23380532`|744|219939104544|
|`deriv:p0_mem_w8_ab5`|17066744|`sat:128*2048*62+w14:6*2048*62+f6:51960`|830|14165397520|
|`deriv:p0_mem_r32_ab6`|1181160606|`fv6_stk:258*16384*4+k6w:4153728*1+tsh:17664*16384*4+f6:2470686`|6048|7143659345088|
|`deriv:p0_mem_w32_ab6`|2351543134|`fv6_stk:258*16384*8+k6w:1*64+tsh:17664*16384*8+f6:2470686`|6270|14744175450180|
|`deriv:p0_mem_r32_ab4`|6224|u32 only (top/fin w=64)|1440|8962560|
|`deriv:p0_mem_w32_ab4`|1776|u32 only (top/fin w=64)|1566|2781216|
|`deriv:p0_mem_r32_ab2`|2918740|`d13_w18:4*1+d13_w14:2*3+imj:2*3+w18_ring:17*4+f6:2918656`|288|840597120|
|`deriv:p0_mem_w32_ab2`|16|`d13/imj0/imj1/w18:4*4`|390|6240|
|`deriv:p0_mem_w32_ab3`|6|`w14_t_loop:6*1`|782|4692|
|`deriv:p0_mem_r64_ab5`|35971399680|B[32] u64:17449353216+18522046464|5952|214101770895360|
|`deriv:p0_mem_w64_ab5`|23256367104|B[32] u64:4734320640+18522046464|6206|144329014247424|
|`deriv:p0_mem_r64_ab4`|8960|top_sc[16]:8960|2880|25804800|
|`deriv:p0_mem_w64_ab4`|576|top_sc[16]:576|3102|1786752|
|`deriv:p0_mem_r64_ab3`|96|fin_sc[6]:96|1344|129024|
|`deriv:p0_mem_w64_ab3`|22|fin_sc[6]:22|1550|34100|
|`deriv:p0_mem_r64_ab2`|388|coh_salt[3]:388|576|223488|
|`deriv:p0_mem_w64_ab2`|3|coh_salt[3]:3|774|2322|
|`deriv:p0_mem_r64_ab1`|32768|sc_sel[2]:32768|192|6291456|
|`deriv:p0_mem_w64_ab1`|32768|sc_sel[2]:32768|386|12648448|
|`deriv:p0_mem_r32_ab7_tsh`|224|tsh:128+f6:96|12192|2731008|
|`deriv:p0_mem_w32_ab7_tsh`|576|tsh:576|12542|7224192|
|`deriv:p0_mem_w8_ab9_f6`|768|f6:768|13310|10222080|
|`deriv:p0_mem_w32_ab10_f6`|768|f6:768|100350|77068800|
|`deriv:p2_mem_w8_ab7`|87192318345990410581959507968|GM*8*256|3326|290001650818764105595597323501568|
|`deriv:p2_mem_r32_ab4`|47923077970914979416109494566912|GM*(256*44+4096*16*17)|1440|69009232278117570359197672176353280|
|`deriv:p2_mem_r8_ab4`|30691696057788624524849746804736|GM*4096*16*11|360|11049010580803904828945908849704960|

## 3. Direct Gate Component Decompositions (`DC-0..DC-11`, Fixed-Split `v8c` Schema)
- **Primitive Gate Glossary:** `xor32=and32=or32=32`, `S0=S1=s0=s1=64`, `CH=96`, `MAJ=128`, `csp_maj_x=96`, `dc7_csa32=157`, `dc7_csa32_c0z=154`, `dc7_csa_k32=63`, `dc7_add32_lsb0=149`, `add32=sub32=154`, `eq32=63`, `ucmp32=125`, `ds0=ds1=436`, `mux32=96`, `vsh32=489`, `popcnt_swar=930`, `wb32=96`, `wb64=192`, `krey32_step=512`, `krey32_init_val=19168`, `ring64x64(c)=c*17021`, `ring64x64_u64(c)=c*17405`.

### DC-0: `offline_preprocessing_path_const_gen` (Uniform, `adv=0`; legacy ring upper bound retained)
|Row|Formula|Gates|
|---|---|---:|
| `P0_init_s0inv` | `32*32*(2*and32+2*xor32+or32+eq32+mux32)+16*16*(add32+xor32+ucmp32)+32*frame_1` | 406368 |
| `P0_d15_x3y3` | `8*4096*(4*xor32+2*add32+2*eq32)+512*32*(2*xor32+add32+eq32)+256*32*(2*xor32+add32+eq32)` | 25321472 |
| `P0_best_d2` | `8*4194304*(18*xor32+12*and32+4*or32+8*add32+6*sub32+2*eq32+2*ucmp32+32*2*(xor32+eq32+dc))` | 331920441344 |
| `P0_s15_scan` | `16777216*(18*xor32+12*and32+4*or32+8*add32+6*sub32+2*eq32+2*ucmp32+32*2*(xor32+eq32+dc))` | 165960220672 |
| `P0_bj_scan` | `256*1048576*(12*xor32+8*and32+3*add32+2*sub32+2*eq32+2*ucmp32+32*(eq32+dc+mux32))` | 1870995128320 |
| `P0_s14_ht` | `16777216*(12*xor32+8*and32+3*add32+2*sub32+2*eq32+2*ucmp32+32*(eq32+dc+mux32))` | 116937195520 |
| `P0_tvals_sat` | `128*2048*(62*(xor32+and32+or32+eq32+dc)+32*(xor32+and32+eq32+dc))+256*2700` | 3724184576 |
| `P0_fv6_cube` | `258*16384*(64*(32*(xor32+and32+or32+eq32+dc)+3*add32)+32*32*(xor32+and32+eq64+add64))` | 3713330577408 |
| `P0_fv6_varshift` | `258*16384*64*32*vsh32(489)+258*512*64*32*vsh64(1163)` | 4547923673088 |
| `P0_ring_dp` | `4153728*(2*32*32*2*(4*add32+6*xor32+4*and32+2*eq32+2*dc+mux32))` | 19803911749632 |
| `P0_ring_dp_vsh` | `4153728*64*5*vsh32(489)` | 649975357440 |
| `P0_ring_cmp64_sel` | `143360*(cmp64+2*mux32+mux64)+8400*(cmp64+mux32)+560*(cmp64+mux64+2*mux32)+9216*(cmp64+3*mux32+mux64)+80*(cmp64+mux32)+16*(cmp64+mux64+2*mux32)+4608*(cmp64+3*mux32+mux64)+6*(cmp64+mux64+2*mux32)+143360*(8*eq32+2*add32+2*sub32+4*xor32+7*mux32)+2304*(2*xor32+3*add32+sub32)+(4153728*5+384)*add64+200000*ucmp32+4153728*2*mul64(24256)` | 208433727758 |
| `P0_ring_varshift` | `(32+1+384+143360+286720+1536+768)*vsh32(489)` | 211639689 |
| `P0_popcnt32_vsh` | `(22*2048*32+6*2048*32+768+256*1048577+16777216+128)*popcnt_swar(930)+22*2048*32*vsh32(489)` | 267660450048 |
| `P0_d7_w2_w18` | `(128*262144+524288+4*65536)*(10*xor32+6*and32+4*add32+2*sub32+2*eq32+2*dc)` | 53846474752 |
| `P0_wf_wit_32` | `32*4194304*(10*xor32+6*and32+4*add32+2*sub32+2*eq32+2*dc)` | 210453397504 |
| `P0_w14_wit_6` | `6*2048*(62*(xor32+and32+or32+eq32+dc)+32*(xor32+and32+eq32+dc))` | 174538752 |
| `P0_x3y3_enum_frames` | `2*50331648*294+22*67584*2994+22*2048*99+400*972+2048*99+256*99+6*1554` | 34051718700 |
| `P0_frames_misc` | `258*2700+3+4*294+32*294+16*1024+(388+560)*mul64(24256)+388*u32_urem(12064)` | 28399091 |
| `P0_pp_sm64` | `146808*(3*add64(314)+3*xor64(64)+2*mul64(24256))` | 7288429968 |
|`P0_ring_score_alu`|2076864*55018|114264903552|
|`P0_ring_unpack0_hash`|2*2677+36*6000|221354|
|`P0_best_w17_loop`|65536*(262144*(96+436+63+154+3)+2048)|12919395844096|
|`P0_w_ref_loop`|4096*(96+2*436+3*63+96+9)|5169152|
|`P0_f14_vsh32`|134*2048*31*32*(2*489+96+63+96+154)|377592086528|
|`P0_pp_prop0_fv6_ds0`|17922*((1+32768)*48915636+16384*560896)|28892167247364456|
|`P0_tsh_derive_loop1_hdr`|31*4096*(532+64*162+12)|1385562112|
|`P0_tsh_derive_loop2_sel`|32*512*(628+24256)+160*541|407786016|
|`P0_tsh_derive_loop3_hdr`|64*(436+uframe(1,64,32))+3|34243|
|`P0_f6_aff_init`|192*96+7680*96+96*1054|857280|
|`P0_f6_aff_dfs_pop`|411781*1401|577728743|
|`P0_f6_aff_leaf_dx`|119197*(32*1483+32)|5660427136|
|`P0_f6_aff_leaf_bi`|119197*96*287|3284115744|
|`P0_f6_aff_gauss_p1`|648*62*655+15216*(32*524+163)|283937376|
|`P0_f6_aff_sols`|729664*(32*524+32*997+531)|35901657792|
|`P0_f6_aff_df_basis`|729568*2732+36461760*620|24599470976|
|`P0_f6_aff_rref_emit`|384*20*159+13472*492+2812*928+540*32+1456*1483+12710*524+16068*652+664*524|30119720|
|**DC-0 Total**|sum|28937637490318378|

### Phase-1 `DC-1..DC-6` (`P1_G_WIN=8904626153083`, `WIN_OUT=P1_N_SUB*SB*10=10880332376531661498613760`, `240,346.47 g/o`)
- **DC-1 (`19174 g/o`):** `4*krey32_step(512)+64+bool_eval_outer_r42(16340<=16486)+bool_unpack_0(576)=19174 g/o`; `ts128(84142)+krey32_init(19168)=103310`/sub in `DC-10`.
- **DC-6 (`5305d8fc` fix):** `m1_cid_p0/p1` eliminated -> explicit 48-case `switch`, billed `+CETRY*(2*read_gates(48,32)+32)`.
|ID|Formula / Caps|Gates / Win|Total (`*P1_G_WIN`)|
|---|---|---:|---:|
|`p1_d01_ts128_eval_outer`|`WIN_OUT*19174`|208619492987618077574420234240|1857678593300459456662737522064566958161920|
|`p1_bool_dfsl_flat_2cell`|`dc2a(1060031087995222945535082446976) + s32_mbf(221704319062223457011704086830) + s32_rec(618982066043401334820340743298)`|1900717473100847737367127277104|16925178520595642318897567276381428064911632|
|`p1_d2_elrh_alg_sub`|`N_SUB*4096*(b4*2+b4f1*96+b19*52+b20*44+b23*36+b24*28)`|49413976968134398639560540160|440012991638290573833113561422626329313280|
|`p1_d2_ctrl_wb_direct`|`N_SUB*4096*(q*51+p15*30+p16*39+ex1*18)`|266655229995737063469672456192|2374465134876402717973112452019012803239936|
|`p1_bool_d3_flat`|`N_SUB*(4096*(s1*901+s2*580+s3*675+s4*2625+d3s*56)+5rings+766)`|171772707593892548891414996672|1529571744426454428660618218099886607539776|
|`p1_d5_to_d8_close_ver`|`F14=3105299356914347008,E13T=1475785832988997058560,E13=6548799633888671744,F13I=21801537654512341221376,F13V=1557224122610828705792,E12=636362027686821632,F12I=9400869962558791680,F12V=671478393460663552,R11=19978664269017,R10=244206332,S3=256,R8=2048,F7=16384` (`20.0x`)+`48-sw`|1624052255842486367657937726|14461578191348447495227772001500556909258|
- `DC-2a` caps4: `q=96708062,p15=49401557,p16=189160275,ex1=126119830,ahi=192889031,aexg=109353886,alo=189757602,b4=2129019,b4f1=1064768,b16=27681872,b19=6955996,b20=13960292,b23=31976531,b24=26527821`; `s32_mbf mc4={'mh0': 9987772, 'mi0': 9879377, 'mo0': 1402715, 'moc0': 68128591, 'mh1': 5151247, 'mi1': 14628577, 'mo1': 2789287, 'moc1': 67255181, 'mh2': 16011085, 'mi2': 15303874, 'mo2': 3642871, 'moc2': 66835008, 'mh3': 8763312, 'mi3': 9137987, 'mo3': 1123769, 'moc3': 64998283, 'mh4': 8199461, 'mi4': 10782336, 'mo4': 1582040, 'moc4': 63386876}`; `s32_rec rc4={'rq': 35486643, 'rp15': 27038347, 'rp16': 74555736, 'rex1': 87562999, 'ralo': 78385718, 'rahi': 78528820, 'raex': 79015737, 'rec_cmp14': 14642870}`, `eqr=3295665`; `DC-5`: `s1=6415146,s2=2812375,s3=597439,s4=43129,d3s=39526673`.

### Phase-2 `DC-7..DC-9` (`R42_G_MACRO=42574374192378130166972416`, `DR=17592186044416`, `42,619.17 g/dr`)
- **DC-7 (`dc7_k5_clean.h`, `mm=0` on `1,048,576` lanes, `min==max`):** `batch_32=1,163,580` (`36,361.875 g/l`), billed `36382+68 g/dr` + `20940 g/kw`, `noinline`, 0 `[`, 0 `__builtin_*`.
- **DC-8 (`HONEST_5STG M=16`, hard-cap AST):** `s0_ctl=2919`, `a3_u=[171, 216, 219, 213, 513]`, `w6_u=[119, 161, 181, 201, 769]`, `8` `u64` rings `1230666175913110`, `CAP_F67=1213244208*753` -> `6,146.82 g/dr`.
|ID|Formula|Gates / Macro|Total (`*R42_G_MACRO`)|
|---|---|---:|---:|
|`p2_bool_r15_41_v2_m1`|`4096*20940+DR*(36382+68)`|641235181404733440|27300186558442592040788539799013816312791040|
|`p2_m1_w7p_w6p_eval`|`DR*2919+sum_s(P2_CAP_*4096*unit)+1230666175913110+1213244208*753`|108135952361548998|4603820499489762579316853360882481698439168|
|`p2_m1_confirm_caps`|`CAP_F67*18296+CAP_W16*30158+CAP_G1*30130+4096*(99+2683624)`|22208516520464|945513692599845871525180711517787521024|

### `DC-10` (`top_level_dispatcher`) & `DC-11` (`packed_word_lane_merge_overhead`)
|ID|Formula|Total Gates|
|---|---|---:|
|`dc10_startup`|`ts128_init(1539)+dispatch(753)`|2292|
|`dc10_p1`|`P1_G_WIN*(1525+8*192+N_SUB*127211+N_SUB*SB*14932)`|144669122955629772454813497998765845240717|
|`dc10_p2`|`R42_G_MACRO*(13307+4096*1621+4096*134217728*514+84142)`|12030432290566520509378467823345836490752|
|**DC-10 Total**|sum|156699555246196292964191965822111681733761|
|`p0_lane_merge_45`|sum(cnt*(lsel+[mmrg]))|521685826343232|
|`p0_fv6_zq_uq_u32_ab6`|`541065216*(6048+672)+541065216*(6270+672+96)`|7443975241728|
|`p0_ring_k6_u32_ab3`|`384*(672+672)+6*(782+672+96)`|525396|
|`p0_ring_vlo_pm_u32_ab3`|`24*(672+672)+24*(782+672+96)`|69456|
|`p0_ring_tA0_twh_u32_ab2`|`116304384*(288+672)+28*(390+672+96)`|111652241064|
|`p0_ring_cA_cE_u32_ab3`|`27648*(672+672)+165888*(782+672+96)`|294285312|
|`p0_ring_top_u32_ab4`|`32*(1440+672)+1120*(1566+672+96)`|2681664|
|`p0_ring_fin_u32_ab3`|`800*(672+672)+44*(782+672+96)`|1143400|
|`p0_s0inv_rows_u32_ab5`|`1474560*(2976+672)+1056*(3134+672+96)`|5383315392|
|`p0_ring_k6w_u32_ab6`|`261684864*(6048+672)+64*(6270+672+96)`|1758522736512|
|`p0_w32_ab2_write_deficit`|`16*(390-12)`|6048|
|`p0_v35_extra_mem_def`|`28*378+8416*2880+86*1344+44*1566+258*64*13758`|251605248|
|`p0_tsh_local_vs_wp_wn_cp_cn_r`|`31*4096*64*((6048+672)+(3024+720))`|85035319296|
|`p0_tsh_local_vs_wp_wn_cp_cn_w`|`31*4096*2*((6270+672+96)+(3198+720+48))`|2794487808|
|`p0_tsh_local_sel_u32_r`|`32*512*2*(96+672)`|25165824|
|`p0_tsh_local_sel_u32_w`|`32*512*2*(194+672+96)`|31522816|
|`p1_dc11`|`P1_G_WIN*36098324355999953928832`|321442083142910233143020524119389056|
|`p2_dc11`|`R42_G_MACRO*1294344192`|55105893963939323449440736873807872|
|**DC-11 Total**|sum|376547977106849556592992354789887124|
- **Target compressions (`target_compressions`):** `(1213244208+2*8)*42574374192378130166972416=51653113579317431248999439279325184` calls at `N_42=72913` (`3766183470408771864658296116173437140992` gates).
- **Top startup OR (`top_turboshake_init_int64_or`):** `4*64=256` gates.

## 4. Explicit Heuristic Analysis (`H1`, `H3`, `H4`, `H7` — ZERO `H8`)
### H1-kreyvium-b0-uniform (`role: score-critical`, `holdout_nonce: null`)
- RFC 9861 TurboSHAKE128 seeds `Kreyvium-128b` per subwindow (`36` init, `4` step/outer); Block-0 `CV_1` acts as pseudorandom. Verified: `experiments/verify_r42v9fx_kat_wit_prg.py`.
### H3-state-tail-lcb-4608 (`role: score-critical`, `holdout_nonce: null`)
- Fixed `R42_G_MACRO=42574374192378130166972416`, single `4,608c` `M#5` panel + `h987 Track A1` (`CE*=0x0bf64000`, `-3*SE_core`) + `160`-entry `K=5` `T_{7,sh}` (`0.055,0.143,0.144`) + `Cut#3 M=16` on exact `floor_1/64b` grid (`experiments/verify_r42v9fx_h6_panel.py`): `p_1=0.844`, `p_os99=0.468992`, `p_ps=0.468525`, `p_cn=0.468055`, `p_b10=0.468757`, `p_b10b=0.486494`, `p_b99=0.486859`, `EmpBern=0.486676`, `CS=0.484240`, `DKW=0.475764`, `Hoeff=0.462265`, `p_min_raw=0.469461`, `p2_mean=0.489722`, **`p2_min11=0.462265`**, **`p_1*p2_min11=0.390151>=0.39`**.
### H4-phase1-s32-v9 (`role: score-critical`, `holdout_nonce: null`)
- Zero-double-count `S32_L12_5681012` (`fn=0,fp=0` on `N=20,000` outers): `p_core=1.918952e-38` (`2^-125.292949`)/o -> `lambda_1=1.859182`, `p_1_exact=0.844200>=0.844`. Verified: `experiments/verify_r42v9fx_f7_jensen.py`, `experiments/verify_r42v9fx_consistency.py`.
### H7-p2-caps-v9 (`role: score-critical`, `holdout_nonce: null`)
- Poisson/Bernstein union bound across all 80 caps under `1%` stress: `ln_gm_p_g1=-137.4`, `worst_p1w_ln=-1616.17`, `worst_p1s_ln=-15.78` (`<<8e-5`). Verified: `experiments/verify_r42v9fx_h7_caps.py`.

## Auto-Generated Source-Level Operation Census (`gcc -E -P`)
- **Source:** `r42_v9_fixed_rk8_k48.c` (SHA-256 `73c6ccf04e592299403042af96dbc9185b71a0af0b524f348bd573f7e497caf0`), preprocessed `gcc -E -P -std=c99 -ffreestanding` (SHA-256 `eff3e28a02d759093ddd1079a884bda269434c8913342b0bc1fbef3c9e78fbaa`, `ptr_bits=64`). **Static syntactic upper-bound census per function body** (all macros expanded; `and` includes `&&`, `or` includes `||`, `eq` includes `==`/`!=`, `cmp` includes `<`/`<=`/`>`/`>=`, `sel` counts `?:`, `r`/`w` show `dyn/all` array subscripts where `dyn` excludes compile-time constant indices). `uframe = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` (`0` for `always_inline` or `K_f=0`). **Exact anchor lines** map straight into `proof.md`.

### Table SC-1: Per-Function, Per-Op-Kind Source Census
|Function|Kind|C Lines|Proof Anchor|`add`|`sub`|`xor`|`and`|`or`|`eq`|`cmp`|`sel`|`r` (dyn/all)|`w` (dyn/all)|`uframe` (`K_f,W_a,W_r`)|
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|`r42_v7_ring64x64_u64_tick`|`inline`|`L272-L275`|`proof:959-962`|1|0|0|3|2|0|1|0|0/0|0/0|`51660` (`68,256,0`)|
|`r42_v2_opt_adv_ex1_gen`|`always_inline`|`L293-L315`|`proof:980-1002`|0|0|28|38|22|0|0|0|0/0|0/0|`0` (`1,1024,32`)|
|`r42_v2_opt_adv_ex1_u15_0_gen16`|`always_inline`|`L316-L337`|`proof:1003-1024`|0|0|28|36|20|0|0|0|0/0|0/0|`0` (`0,928,32`)|
|`r42_v2_opt_adv_ex1_u15_1_gen16`|`always_inline`|`L338-L359`|`proof:1025-1046`|0|0|28|34|22|0|0|0|0/0|0/0|`0` (`0,928,32`)|
|`r42_v5c_ring64x64_tick`|`always_inline`|`L361-L375`|`proof:1048-1062`|1|0|0|2|2|0|1|0|0/0|0/0|`0` (`338,224,0`)|
|`dc7_rr`|`always_inline`|`L414-L414`|`proof:1101-1101`|0|1|0|0|1|0|0|0|0/0|0/0|`0` (`16,64,32`)|
|`dc7_S0`|`always_inline`|`L415-L415`|`proof:1102-1102`|0|0|2|0|0|0|0|0|0/0|0/0|`0` (`41,32,32`)|
|`dc7_S1`|`always_inline`|`L416-L416`|`proof:1103-1103`|0|0|2|0|0|0|0|0|0/0|0/0|`0` (`41,32,32`)|
|`dc7_s0`|`always_inline`|`L417-L417`|`proof:1104-1104`|0|0|2|0|0|0|0|0|0/0|0/0|`0` (`19,32,32`)|
|`dc7_s1`|`always_inline`|`L418-L418`|`proof:1105-1105`|0|0|2|0|0|0|0|0|0/0|0/0|`0` (`20,32,32`)|
|`dc7_ch`|`always_inline`|`L419-L422`|`proof:1106-1109`|0|0|2|1|0|0|0|0|0/0|0/0|`0` (`39,96,32`)|
|`dc7_chx`|`always_inline`|`L423-L426`|`proof:1110-1113`|0|0|1|1|0|0|0|0|0/0|0/0|`0` (`1,96,32`)|
|`dc7_maj_x`|`always_inline`|`L427-L432`|`proof:1114-1119`|0|0|2|1|0|0|0|0|0/0|0/0|`0` (`24,160,32`)|
|`dc7_fa1`|`always_inline`|`L433-L438`|`proof:1120-1125`|0|0|4|1|0|0|0|0|0/0|0/0|`0` (`12,224,0`)|
|`dc7_ha1`|`always_inline`|`L439-L443`|`proof:1126-1130`|0|0|1|1|0|0|0|0|0/0|0/0|`0` (`7,192,0`)|
|`dc7_csa32`|`always_inline`|`L444-L449`|`proof:1131-1136`|0|0|4|1|0|0|0|0|0/0|0/0|`0` (`2,224,0`)|
|`dc7_csa32_c0z`|`always_inline`|`L450-L455`|`proof:1137-1142`|0|0|4|1|0|0|0|0|0/0|0/0|`0` (`12,224,0`)|
|`dc7_csa_k32`|`always_inline`|`L456-L461`|`proof:1143-1148`|0|0|2|2|1|0|0|0|0/0|0/0|`0` (`3,224,0`)|
|`dc7_csa_k32_a0z`|`always_inline`|`L462-L467`|`proof:1149-1154`|0|0|2|2|1|0|0|0|0/0|0/0|`0` (`1,224,0`)|
|`dc7_sub32`|`always_inline`|`L468-L471`|`proof:1155-1158`|0|1|0|0|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`dc7_add32`|`always_inline`|`L472-L475`|`proof:1159-1162`|1|0|0|0|0|0|0|0|0/0|0/0|`0` (`31,64,32`)|
|`dc7_add32_lsb0`|`always_inline`|`L476-L479`|`proof:1163-1166`|1|0|0|0|0|0|0|0|0/0|0/0|`0` (`8,64,32`)|
|`dc7_add3v`|`always_inline`|`L480-L484`|`proof:1167-1171`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`32,96,32`)|
|`dc7_add3v_c0z`|`always_inline`|`L485-L489`|`proof:1172-1176`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,96,32`)|
|`dc7_add4v`|`always_inline`|`L490-L495`|`proof:1177-1182`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`4,128,32`)|
|`dc7_add3_k`|`always_inline`|`L496-L501`|`proof:1183-1188`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`1,128,32`)|
|`dc7_add4_k`|`always_inline`|`L502-L508`|`proof:1189-1195`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`17,160,32`)|
|`dc7_add4_k_a0z`|`always_inline`|`L509-L515`|`proof:1196-1202`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`1,160,32`)|
|`dc7_add2_bm`|`always_inline`|`L516-L539`|`proof:1203-1226`|1|0|4|4|1|3|1|1|0/0|0/0|`0` (`5,96,32`)|
|`dc7_add3_bmcm`|`always_inline`|`L540-L571`|`proof:1227-1258`|6|1|7|5|5|12|4|0|0/0|0/0|`0` (`5,160,32`)|
|`dc7_add4_bmcmdm`|`always_inline`|`L572-L615`|`proof:1259-1302`|11|0|11|7|5|27|4|0|0/0|0/0|`0` (`1,224,32`)|
|`dc7_add_top5_c`|`always_inline`|`L616-L640`|`proof:1303-1327`|1|0|5|3|6|2|1|0|0/0|0/0|`0` (`3,64,32`)|
|`dc7_add4_h_wm_s1_ch`|`always_inline`|`L641-L676`|`proof:1328-1363`|5|0|7|9|13|6|3|0|0/0|0/0|`0` (`2,160,32`)|
|`dc7_k5_init_b0`|`always_inline`|`L707-L723`|`proof:1394-1410`|4|9|0|1|0|0|0|0|0/0|0/0|`0` (`1,1152,0`)|
|`dc7_k5_lin_from_w15lo`|`always_inline`|`L724-L731`|`proof:1411-1418`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`1,96,0`)|
|`dc7_k5_hoist_sh`|`always_inline`|`L732-L750`|`proof:1419-1437`|0|0|2|3|0|0|0|0|0/0|0/0|`0` (`1,224,0`)|
|`dc7_k5_flip_b27`|`always_inline`|`L751-L766`|`proof:1438-1453`|0|0|14|0|0|0|0|0|0/0|0/0|`0` (`16,64,0`)|
|`dc7_k5_flip_b28`|`always_inline`|`L767-L782`|`proof:1454-1469`|0|0|14|0|0|0|0|0|0/0|0/0|`0` (`8,64,0`)|
|`dc7_k5_flip_b29`|`always_inline`|`L783-L798`|`proof:1470-1485`|0|0|14|0|0|0|0|0|0/0|0/0|`0` (`4,64,0`)|
|`dc7_k5_flip_b30`|`always_inline`|`L799-L814`|`proof:1486-1501`|0|0|14|0|0|0|0|0|0/0|0/0|`0` (`2,64,0`)|
|`dc7_k5_flip_b31`|`always_inline`|`L815-L830`|`proof:1502-1517`|0|0|14|0|0|0|0|0|0/0|0/0|`0` (`1,64,0`)|
|`dc7_sflip_gap`|`always_inline`|`L831-L840`|`proof:1518-1527`|1|0|2|2|1|0|1|0|0/0|0/0|`0` (`9,256,0`)|
|`dc7_sflip_hit`|`always_inline`|`L841-L848`|`proof:1528-1535`|0|0|7|2|1|0|0|0|0/0|0/0|`0` (`7,288,0`)|
|`dc7_sone_d`|`always_inline`|`L849-L865`|`proof:1536-1552`|0|0|10|4|0|0|0|0|0/0|0/0|`0` (`10,384,0`)|
|`dc7_k5_r16_b31`|`always_inline`|`L866-L892`|`proof:1553-1579`|0|0|9|12|4|0|0|0|0/0|0/0|`0` (`17,256,0`)|
|`dc7_k5_r16_bit`|`always_inline`|`L893-L1007`|`proof:1580-1694`|24|0|29|99|19|8|12|0|0/0|0/0|`0` (`15,384,0`)|
|`dc7_k5_w25_c25b2`|`always_inline`|`L1008-L1019`|`proof:1695-1706`|0|0|7|4|0|0|0|4|0/0|0/0|`0` (`1,288,0`)|
|`dc7_k5_eval_lane_from_r16`|`noinline`|`L1056-L1127`|`proof:1743-1814`|0|0|2|3|6|0|0|0|0/0|0/0|`41760` (`32,448,0`)|
|`dc7_k5_hoist_bh_s`|`inline`|`L1281-L1297`|`proof:1968-1984`|117|0|2|32|32|0|0|0|0/0|0/0|`3` (`1,544,0`)|
|`S0`|`always_inline`|`L1299-L1299`|`proof:1986-1986`|0|0|2|0|3|0|0|0|0/0|0/0|`0` (`41,32,32`)|
|`S1`|`always_inline`|`L1299-L1299`|`proof:1986-1986`|0|0|2|0|3|0|0|0|0/0|0/0|`0` (`56,32,32`)|
|`rl32_1`|`always_inline`|`L1299-L1299`|`proof:1986-1986`|0|0|0|0|1|0|0|0|0/0|0/0|`0` (`39,32,32`)|
|`rr32_1`|`always_inline`|`L1299-L1299`|`proof:1986-1986`|0|0|0|0|1|0|0|0|0/0|0/0|`0` (`26,32,32`)|
|`s0`|`always_inline`|`L1299-L1299`|`proof:1986-1986`|0|0|2|0|2|0|0|0|0/0|0/0|`0` (`110,32,32`)|
|`s1`|`always_inline`|`L1299-L1299`|`proof:1986-1986`|0|0|2|0|2|0|0|0|0/0|0/0|`0` (`65,32,32`)|
|`CH`|`always_inline`|`L1300-L1300`|`proof:1987-1987`|0|0|2|1|0|0|0|0|0/0|0/0|`0` (`41,96,32`)|
|`MAJ`|`always_inline`|`L1300-L1300`|`proof:1987-1987`|0|0|0|2|2|0|0|0|0/0|0/0|`0` (`33,96,32`)|
|`bit_u64_const`|`always_inline`|`L1300-L1301`|`proof:1987-1988`|0|0|0|7|0|0|0|6|0/0|0/0|`0` (`1,96,32`)|
|`ds0_add`|`always_inline`|`L1300-L1300`|`proof:1987-1987`|1|1|0|0|0|0|0|0|0/0|0/0|`0` (`35,64,32`)|
|`ds1_add`|`always_inline`|`L1300-L1300`|`proof:1987-1987`|1|1|0|0|0|0|0|0|0/0|0/0|`0` (`20,64,32`)|
|`sha256_round`|`always_inline`|`L1301-L1301`|`proof:1988-1988`|7|0|0|0|0|0|0|0|0/0|0/0|`0` (`80,576,0`)|
|`bool_turboshake128_1344`|`always_inline`|`L1325-L1328`|`proof:2012-2015`|0|0|882|300|348|0|0|0|0/0|0/0|`0` (`1,512,0`)|
|`turboshake128_init_coins`|`noinline`|`L1328-L1329`|`proof:2015-2016`|0|0|0|0|4|0|0|0|0/0|0/0|`3` (`1,256,0`)|
|`turboshake128_block_1344`|`noinline`|`L1329-L1330`|`proof:2016-2017`|4|0|0|2|0|3|0|0|0/0|0/0|`6` (`2,0,0`)|
|`compress42_reg`|`noinline`|`L1335-L1346`|`proof:2022-2033`|86|0|0|0|0|0|0|0|0/0|0/0|`6921` (`3,768,256`)|
|`store_u32_be`|`always_inline`|`L1346-L1346`|`proof:2033-2033`|0|0|0|0|0|0|0|0|0/0|0/4|`0` (`64,96,0`)|
|`bool_S0_64`|`always_inline`|`L1348-L1348`|`proof:2035-2035`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`15,32,32`)|
|`bool_bit_flip1`|`always_inline`|`L1348-L1348`|`proof:2035-2035`|0|0|1|0|0|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_eq4_1`|`always_inline`|`L1348-L1348`|`proof:2035-2035`|0|0|0|2|2|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_inc14`|`always_inline`|`L1348-L1348`|`proof:2035-2035`|1|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_inc15`|`always_inline`|`L1348-L1348`|`proof:2035-2035`|1|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_inc16`|`always_inline`|`L1348-L1348`|`proof:2035-2035`|1|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_lfsr4`|`always_inline`|`L1348-L1348`|`proof:2035-2035`|0|0|1|2|1|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_S1_64`|`always_inline`|`L1349-L1349`|`proof:2036-2036`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`7,32,32`)|
|`bool_el15_from_er15`|`always_inline`|`L1355-L1355`|`proof:2042-2042`|0|0|1|0|0|0|0|0|0/0|0/0|`0` (`1,32,32`)|
|`bool_inc19`|`always_inline`|`L1355-L1355`|`proof:2042-2042`|1|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_inc28`|`always_inline`|`L1355-L1355`|`proof:2042-2042`|1|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_inc29`|`always_inline`|`L1355-L1355`|`proof:2042-2042`|1|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_inc36`|`always_inline`|`L1355-L1355`|`proof:2042-2042`|1|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,64,64`)|
|`bool_s1_el15_from_er15`|`always_inline`|`L1355-L1355`|`proof:2042-2042`|0|0|1|0|0|0|0|0|0/0|0/0|`0` (`1,32,32`)|
|`bool_f13_step_k`|`always_inline`|`L1356-L1358`|`proof:2043-2045`|0|0|38|38|11|0|0|0|0/0|0/0|`0` (`65,96,32`)|
|`bool_f13_step_0`|`always_inline`|`L1358-L1358`|`proof:2045-2045`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_1`|`always_inline`|`L1359-L1359`|`proof:2046-2046`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_2`|`always_inline`|`L1359-L1359`|`proof:2046-2046`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_0`|`always_inline`|`L1359-L1359`|`proof:2046-2046`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_1`|`always_inline`|`L1359-L1359`|`proof:2046-2046`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_2`|`always_inline`|`L1359-L1359`|`proof:2046-2046`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_3`|`always_inline`|`L1360-L1360`|`proof:2047-2047`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_4`|`always_inline`|`L1360-L1360`|`proof:2047-2047`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_5`|`always_inline`|`L1360-L1360`|`proof:2047-2047`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_3`|`always_inline`|`L1360-L1360`|`proof:2047-2047`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_4`|`always_inline`|`L1360-L1360`|`proof:2047-2047`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_6`|`always_inline`|`L1361-L1361`|`proof:2048-2048`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_7`|`always_inline`|`L1361-L1361`|`proof:2048-2048`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_5`|`always_inline`|`L1361-L1361`|`proof:2048-2048`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_6`|`always_inline`|`L1361-L1361`|`proof:2048-2048`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_7`|`always_inline`|`L1361-L1361`|`proof:2048-2048`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_10`|`always_inline`|`L1362-L1362`|`proof:2049-2049`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_8`|`always_inline`|`L1362-L1362`|`proof:2049-2049`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_9`|`always_inline`|`L1362-L1362`|`proof:2049-2049`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_8`|`always_inline`|`L1362-L1362`|`proof:2049-2049`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_9`|`always_inline`|`L1362-L1362`|`proof:2049-2049`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_11`|`always_inline`|`L1363-L1363`|`proof:2050-2050`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_12`|`always_inline`|`L1363-L1363`|`proof:2050-2050`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_10`|`always_inline`|`L1363-L1363`|`proof:2050-2050`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_11`|`always_inline`|`L1363-L1363`|`proof:2050-2050`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_12`|`always_inline`|`L1363-L1363`|`proof:2050-2050`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_13`|`always_inline`|`L1364-L1364`|`proof:2051-2051`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_14`|`always_inline`|`L1364-L1364`|`proof:2051-2051`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_15`|`always_inline`|`L1364-L1364`|`proof:2051-2051`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_13`|`always_inline`|`L1364-L1364`|`proof:2051-2051`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_14`|`always_inline`|`L1364-L1364`|`proof:2051-2051`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_16`|`always_inline`|`L1365-L1365`|`proof:2052-2052`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_17`|`always_inline`|`L1365-L1365`|`proof:2052-2052`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_w_15`|`always_inline`|`L1365-L1365`|`proof:2052-2052`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_16`|`always_inline`|`L1365-L1365`|`proof:2052-2052`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_17`|`always_inline`|`L1365-L1365`|`proof:2052-2052`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_18`|`always_inline`|`L1366-L1366`|`proof:2053-2053`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`2,64,32`)|
|`bool_f13_step_19`|`always_inline`|`L1366-L1366`|`proof:2053-2053`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_20`|`always_inline`|`L1366-L1366`|`proof:2053-2053`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_18`|`always_inline`|`L1366-L1366`|`proof:2053-2053`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_19`|`always_inline`|`L1366-L1366`|`proof:2053-2053`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_21`|`always_inline`|`L1367-L1367`|`proof:2054-2054`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_22`|`always_inline`|`L1367-L1367`|`proof:2054-2054`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_20`|`always_inline`|`L1367-L1367`|`proof:2054-2054`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_21`|`always_inline`|`L1367-L1367`|`proof:2054-2054`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_22`|`always_inline`|`L1367-L1367`|`proof:2054-2054`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_23`|`always_inline`|`L1368-L1368`|`proof:2055-2055`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_24`|`always_inline`|`L1368-L1368`|`proof:2055-2055`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_25`|`always_inline`|`L1368-L1368`|`proof:2055-2055`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_23`|`always_inline`|`L1368-L1368`|`proof:2055-2055`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_24`|`always_inline`|`L1368-L1368`|`proof:2055-2055`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_26`|`always_inline`|`L1369-L1369`|`proof:2056-2056`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_27`|`always_inline`|`L1369-L1369`|`proof:2056-2056`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_25`|`always_inline`|`L1369-L1369`|`proof:2056-2056`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_26`|`always_inline`|`L1369-L1369`|`proof:2056-2056`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_27`|`always_inline`|`L1369-L1369`|`proof:2056-2056`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_28`|`always_inline`|`L1370-L1370`|`proof:2057-2057`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_29`|`always_inline`|`L1370-L1370`|`proof:2057-2057`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_30`|`always_inline`|`L1370-L1370`|`proof:2057-2057`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_28`|`always_inline`|`L1370-L1370`|`proof:2057-2057`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_29`|`always_inline`|`L1370-L1370`|`proof:2057-2057`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_31`|`always_inline`|`L1371-L1371`|`proof:2058-2058`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_f13_step_w_30`|`always_inline`|`L1371-L1371`|`proof:2058-2058`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bool_f13_step_w_31`|`always_inline`|`L1371-L1371`|`proof:2058-2058`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`1,64,32`)|
|`bw_lsb_step_u32`|`always_inline`|`L1376-L1379`|`proof:2063-2066`|0|0|10|32|20|1|0|8|0/0|0/0|`0` (`4,384,64`)|
|`bw_lsb_rev_step_u32`|`always_inline`|`L1380-L1384`|`proof:2067-2071`|0|0|8|49|21|1|0|8|0/0|0/0|`0` (`2,384,64`)|
|`bw_step1_free_u32`|`always_inline`|`L1384-L1386`|`proof:2071-2073`|0|0|4|23|3|0|0|13|0/0|0/0|`0` (`1,480,480`)|
|`bw_stream_init`|`always_inline`|`L1386-L1387`|`proof:2073-2074`|0|0|2|4|0|0|0|0|0/0|0/0|`0` (`1,416,480`)|
|`bitwave_lsb_exists_full`|`noinline`|`L1387-L1389`|`proof:2074-2076`|1|0|0|0|0|1|1|1|0/0|0/0|`1446` (`2,416,32`)|
|`extract_lsbeq_fiber`|`noinline`|`L1389-L1424`|`proof:2076-2111`|28|9|14|83|14|11|18|29|4/5|5/7|`2022` (`2,608,32`)|
|`find_rch_all`|`noinline`|`L1425-L1468`|`proof:2112-2155`|17|22|6|61|10|14|10|0|7/10|7/12|`1350` (`2,384,32`)|
|`scan_ch_s0_all`|`noinline`|`L1468-L1513`|`proof:2155-2200`|40|21|12|43|17|5|22|0|24/25|16/19|`1350` (`2,384,32`)|
|`count_f7_v16`|`noinline`|`L1513-L1517`|`proof:2200-2204`|1|0|0|8|4|14|0|0|9/9|0/0|`483` (`1,96,160`)|
|`verify_phase1_core_r42`|`noinline`|`L1518-L1537`|`proof:2205-2224`|96|36|30|38|47|8|0|2|4/170|0/74|`867` (`1,256,288`)|
|`phase1_close_f14_survivor`|`noinline`|`L1538-L1697`|`proof:2225-2384`|67|155|6|33|2|17|25|3|19/74|0/0|`99` (`1,0,32`)|
|`pp_popcnt32`|`always_inline`|`L1698-L1698`|`proof:2385-2385`|4|1|0|5|0|0|0|0|0/0|0/0|`0` (`14,32,32`)|
|`pp_xs32`|`always_inline`|`L1698-L1698`|`proof:2385-2385`|0|0|3|0|0|0|0|0|0/0|0/0|`0` (`14,32,32`)|
|`pp_naf_wt32`|`noinline`|`L1699-L1703`|`proof:2386-2390`|5|3|0|4|0|0|2|1|0/0|0/0|`99` (`1,32,32`)|
|`pp_signed_from_mask`|`noinline`|`L1703-L1706`|`proof:2390-2393`|2|1|0|2|0|0|1|0|0/0|0/0|`972` (`4,64,32`)|
|`pp_hash`|`always_inline`|`L1706-L1706`|`proof:2393-2393`|2|0|3|0|0|0|0|0|0/0|0/0|`0` (`6,32,32`)|
|`pp_s0inv_ch`|`noinline`|`L1706-L1706`|`proof:2393-2393`|1|0|0|2|1|0|1|0|0/0|0/0|`99` (`1,32,32`)|
|`pp_x3_get`|`noinline`|`L1706-L1708`|`proof:2393-2395`|2|0|0|2|0|1|1|0|3/3|0/0|`294` (`2,32,32`)|
|`pp_y3_get`|`noinline`|`L1708-L1710`|`proof:2395-2397`|2|0|0|2|0|1|1|0|3/3|0/0|`294` (`2,32,32`)|
|`pp_enum_dg`|`noinline/rec`|`L1711-L1717`|`proof:2398-2404`|6|0|1|3|1|5|1|0|0/0|0/0|`2994` (`6,160,32`)|
|`pp_f14_exact_sat`|`noinline`|`L1718-L1731`|`proof:2405-2418`|7|1|4|21|3|4|3|0|3/3|4/4|`99` (`1,128,32`)|
|`pp_find_w14_wit`|`noinline`|`L1732-L1732`|`proof:2419-2419`|8|1|5|24|4|6|4|0|6/6|4/4|`1554` (`6,64,32`)|
|`pp_sm64`|`always_inline`|`L1750-L1754`|`proof:2437-2441`|1|0|3|0|0|0|0|0|0/0|0/0|`0` (`15,64,64`)|
|`pp_add_c`|`always_inline`|`L1755-L1761`|`proof:2442-2448`|2|0|1|4|2|2|1|0|0/0|0/0|`0` (`4,192,32`)|
|`pp_gadd64`|`always_inline`|`L1762-L1766`|`proof:2449-2453`|1|1|1|2|0|1|1|1|0/0|0/0|`0` (`4,64,32`)|
|`pp_prop0`|`always_inline`|`L1767-L1787`|`proof:2454-2474`|16|4|3|27|15|6|18|0|0/0|0/0|`0` (`4,384,32`)|
|`pp_solve_fv6_cube`|`noinline`|`L1788-L1828`|`proof:2475-2515`|16|1|3|18|11|3|13|5|12/12|6/13|`5301` (`7,256,32`)|
|`pp_build_dp`|`always_inline`|`L1829-L1856`|`proof:2516-2543`|11|1|6|16|12|21|7|4|1/2|2/2|`0` (`2,128,64`)|
|`pp_ring_score_n`|`always_inline`|`L1858-L1872`|`proof:2545-2559`|18|7|0|0|0|0|2|0|7/7|0/0|`0` (`7,736,64`)|
|`pp_optimize_ring`|`noinline`|`L1873-L1971`|`proof:2560-2658`|40|6|19|26|26|9|33|0|29/61|26/32|`0` (`0,128,0`)|
|`pp_find_ds0_wit_exact`|`noinline`|`L1972-L2005`|`proof:2659-2692`|12|1|3|14|6|4|10|1|10/10|6/13|`99` (`1,64,32`)|
|`pp_derive_tsh_table`|`noinline`|`L2007-L2054`|`proof:2694-2741`|57|9|1|28|4|13|37|2|29/35|34/36|`3` (`1,0,0`)|
|`pp_derive_f6_aff_table`|`noinline`|`L2055-L2110`|`proof:2742-2797`|61|10|11|40|7|13|27|2|26/26|32/32|`3` (`1,0,0`)|
|`preprocess_derive_05fe_constants`|`noinline`|`L2111-L2251`|`proof:2798-2938`|107|57|24|107|46|59|110|10|30/55|26/44|`3` (`1,0,0`)|
|`bool_unpack_r42_outer_0`|`always_inline`|`L2252-L2252`|`proof:2939-2939`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`3,0,0`)|
|`bool_unpack_r42_outer_1`|`always_inline`|`L2253-L2253`|`proof:2940-2940`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`0,0,0`)|
|`bool_unpack_r42_outer_2`|`always_inline`|`L2254-L2254`|`proof:2941-2941`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`0,0,0`)|
|`bool_unpack_r42_outer_3`|`always_inline`|`L2255-L2255`|`proof:2942-2942`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`0,0,0`)|
|`bool_unpack_r42_outer_4`|`always_inline`|`L2256-L2256`|`proof:2943-2943`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`0,0,0`)|
|`bool_unpack_r42_outer_5`|`always_inline`|`L2257-L2257`|`proof:2944-2944`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`0,0,0`)|
|`bool_unpack_r42_outer_6`|`always_inline`|`L2258-L2258`|`proof:2945-2945`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`0,0,0`)|
|`bool_unpack_r42_outer_7`|`always_inline`|`L2259-L2259`|`proof:2946-2946`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`0,0,0`)|
|`bool_unpack_r42_outer_8`|`always_inline`|`L2260-L2260`|`proof:2947-2947`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`0,0,0`)|
|`bool_unpack_r42_outer_9`|`always_inline`|`L2261-L2261`|`proof:2948-2948`|0|0|0|42|40|0|0|0|0/0|0/0|`0` (`0,0,0`)|
|`f13_leaf_v13`|`noinline`|`L2262-L2268`|`proof:2949-2955`|1|2|1|0|2|0|1|0|0/0|0/0|`6` (`2,0,0`)|
|`_d3_f13_b0_init`|`always_inline`|`L2283-L2300`|`proof:2970-2987`|0|0|26|32|10|0|0|0|0/0|0/0|`0` (`2,32,32`)|
|`_d3_run_f13_flat`|`always_inline`|`L2302-L2428`|`proof:2989-3115`|5|0|10|5|0|0|5|5|0/0|0/0|`0` (`0,32,0`)|
|`r42_v8_sub_s`|`always_inline`|`L2433-L2436`|`proof:3120-3123`|3|0|1|3|1|0|1|0|0/0|0/0|`0` (`56,256,0`)|
|`r42_v8_add3_s`|`always_inline`|`L2437-L2440`|`proof:3124-3127`|4|0|0|4|1|0|1|0|0/0|0/0|`0` (`8,288,0`)|
|`r42_v8_add5_s`|`always_inline`|`L2441-L2444`|`proof:3128-3131`|6|0|0|6|1|0|1|0|0/0|0/0|`0` (`4,352,0`)|
|`r42_v8_S0_bit`|`always_inline`|`L2445-L2445`|`proof:3132-3132`|3|0|2|4|0|0|0|0|0/0|0/0|`0` (`8,64,32`)|
|`r42_v8_S1_bit`|`always_inline`|`L2446-L2446`|`proof:3133-3133`|3|0|2|4|0|0|0|0|0/0|0/0|`0` (`8,64,32`)|
|`r42_v8_f13_step_b`|`always_inline`|`L2447-L2447`|`proof:3134-3134`|0|0|0|1|0|0|0|0|0/0|0/0|`0` (`2,96,32`)|
|`eq17_leaf_v13`|`always_inline`|`L2449-L2641`|`proof:3136-3328`|15|7|65|92|52|2|14|24|0/11|0/0|`0` (`2,0,0`)|
|`bool_add_b21`|`always_inline`|`L2647-L2647`|`proof:3334-3334`|0|0|11|23|11|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_add_b25`|`always_inline`|`L2648-L2648`|`proof:3335-3335`|0|0|7|15|7|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`opt_adv_00_r`|`always_inline`|`L2664-L2672`|`proof:3351-3359`|0|0|20|36|20|0|0|0|0/0|0/0|`0` (`0,896,32`)|
|`opt_adv_10_r`|`always_inline`|`L2673-L2683`|`proof:3360-3370`|0|0|32|34|22|0|0|0|0/0|0/0|`0` (`0,1024,32`)|
|`opt_adv_01_r`|`always_inline`|`L2684-L2695`|`proof:3371-3382`|0|0|38|32|24|0|0|0|0/0|0/0|`0` (`0,1152,32`)|
|`opt_adv_11_r`|`always_inline`|`L2696-L2707`|`proof:3383-3394`|0|0|50|30|28|0|0|0|0/0|0/0|`0` (`0,1216,32`)|
|`opt_adv_ex1_gen`|`always_inline`|`L2712-L2721`|`proof:3399-3408`|0|0|32|38|22|0|0|0|0/0|0/0|`0` (`0,1024,32`)|
|`opt_adv_ex1_u16_0`|`always_inline`|`L2722-L2731`|`proof:3409-3418`|0|0|20|38|22|0|0|0|0/0|0/0|`0` (`0,992,32`)|
|`opt_adv_ex1_u16_1`|`always_inline`|`L2732-L2741`|`proof:3419-3428`|0|0|20|34|26|0|0|0|0/0|0/0|`0` (`0,992,32`)|
|`s32_reconstruct_cs`|`inline`|`L2879-L2882`|`proof:3566-3569`|0|0|2|1|1|0|0|0|0/0|0/0|`31056` (`160,48,16`)|
|`s32_clear`|`inline`|`L2883-L2883`|`proof:3570-3570`|0|0|0|0|0|0|0|0|0/0|0/0|`783` (`5,64,0`)|
|`s32_ins_raw`|`noinline`|`L2884-L2926`|`proof:3571-3613`|0|0|2|1|32|32|0|0|0/0|0/0|`9807` (`5,776,32`)|
|`s32_ins`|`inline`|`L2927-L2936`|`proof:3614-3623`|0|0|0|0|0|0|0|0|0/0|0/0|`606` (`2,136,32`)|
|`s32_mark_ne`|`inline`|`L2937-L2945`|`proof:3624-3632`|0|0|0|0|0|0|0|0|0/0|0/0|`3` (`1,32,0`)|
|`s32_step_base`|`noinline`|`L2946-L2961`|`proof:3633-3648`|0|0|40|43|0|0|0|0|0/0|0/0|`2892` (`4,320,0`)|
|`s32_rec_b0_11`|`noinline/rec`|`L2962-L2992`|`proof:3649-3679`|2|0|3|12|12|12|1|4|0/0|0/0|`1542` (`2,512,0`)|
|`s32_tail_12`|`noinline/rec`|`L2993-L3074`|`proof:3680-3761`|21|9|89|117|107|58|18|7|0/0|0/0|`43323` (`41,360,0`)|
|`s32_exp`|`noinline/rec`|`L3075-L3102`|`proof:3762-3789`|3|0|3|7|11|12|1|2|0/0|0/0|`84633` (`131,216,0`)|
|`s32_run_b0_4`|`noinline/rec`|`L3103-L3123`|`proof:3790-3810`|3|0|2|4|0|4|2|1|0/0|0/0|`246` (`2,80,0`)|
|`dfs_dw7z_05fe_1f38115e_flat`|`noinline`|`L3128-L3144`|`proof:3815-3831`|1|2|0|4|2|0|1|1|0/0|0/0|`3` (`1,32,0`)|
|`bool_eval_outer_r42`|`always_inline`|`L3149-L3168`|`proof:3836-3855`|15|67|41|23|11|0|0|0|0/0|0/0|`0` (`1,0,0`)|
|`bitrev32_c`|`always_inline`|`L3172-L3174`|`proof:3859-3861`|0|0|0|8|5|0|0|0|0/0|0/0|`0` (`7,32,32`)|
|`krey32_step`|`always_inline`|`L3175-L3182`|`proof:3862-3869`|0|0|13|3|15|0|0|0|0/0|0/0|`0` (`5,64,32`)|
|`krey32_init_val`|`noinline`|`L3183-L3186`|`proof:3870-3873`|1|0|0|2|2|0|1|0|0/0|0/0|`1731` (`1,256,576`)|
|`phase1_eval_outer`|`noinline`|`L3187-L3187`|`proof:3874-3874`|0|0|0|0|0|0|0|0|0/0|0/0|`3` (`1,0,0`)|
|`phase1_run_subwindow`|`noinline`|`L3189-L3190`|`proof:3876-3877`|1|0|0|0|6|0|4|0|0/0|0/0|`3` (`1,0,0`)|
|`phase1_run_window`|`noinline`|`L3192-L3195`|`proof:3879-3882`|1|0|0|0|1|0|2|0|0/0|0/0|`99` (`1,0,32`)|
|`phase1_collect_routeB_cores`|`noinline`|`L3196-L3201`|`proof:3883-3888`|2|0|0|1|2|2|4|1|0/0|0/0|`99` (`1,0,32`)|
|`bool_add_const32_k`|`always_inline`|`L3202-L3202`|`proof:3889-3889`|1|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,64,32`)|
|`bool_s0_61`|`always_inline`|`L3202-L3202`|`proof:3889-3889`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_s1_54`|`always_inline`|`L3202-L3202`|`proof:3889-3889`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,32,32`)|
|`bool_ctz64`|`always_inline`|`L3203-L3211`|`proof:3890-3898`|0|1|0|7|6|6|0|0|0/0|0/0|`0` (`0,64,32`)|
|`confirm_full_r42`|`noinline`|`L3212-L3284`|`proof:3899-3971`|49|41|28|19|25|23|2|4|0/4|0/0|`99` (`1,1312,32`)|
|`confirm_candidate_r42`|`noinline`|`L3285-L3295`|`proof:3972-3982`|13|32|0|0|0|1|0|0|0/0|0/0|`99` (`1,768,32`)|
|`r42_v7_load_sib`|`noinline`|`L3296-L3321`|`proof:3983-4008`|0|0|0|0|0|0|0|0|0/0|0/0|`102` (`2,32,0`)|
|`r42_v7_a3_step`|`always_inline`|`L3322-L3327`|`proof:4009-4014`|11|0|0|11|1|0|1|0|0/0|0/0|`0` (`5,480,0`)|
|`r42_v7_w6_step`|`always_inline`|`L3328-L3335`|`proof:4015-4022`|7|0|3|11|1|0|1|0|0/0|0/0|`0` (`80,480,0`)|
|`r42_v7_check_aff_inc_s`|`always_inline`|`L3336-L3339`|`proof:4023-4026`|0|0|0|8|0|2|2|0|0/0|0/0|`0` (`64,112,32`)|
|`r42_v7_t8_post_f6`|`always_inline`|`L3340-L3348`|`proof:4027-4035`|1|1|2|4|2|5|2|0|0/0|0/0|`0` (`16,696,32`)|
|`r42_v8b_eval_lane_dc8`|`noinline`|`L3355-L3365`|`proof:4042-4052`|32|16|2|65|64|16|84|0|0/0|0/0|`56736` (`32,576,32`)|
|`run_window_r42`|`noinline`|`L3370-L3389`|`proof:4057-4076`|5|0|33|8|0|3|17|16|0/0|0/0|`99` (`1,0,32`)|
|`phase2_online_r42`|`noinline`|`L3390-L3404`|`proof:4077-4091`|3|0|0|2|1|2|5|0|0/0|0/0|`99` (`1,0,32`)|
|`r42_dw7z_32br_attack`|`extern`|`L3405-L3411`|`proof:4092-4098`|0|0|0|0|0|0|0|0|0/0|0/0|`0` (`0,256,32`)|
|**TOTAL (242 fns)**|—|—|—|1123|539|2005|2640|1776|461|548|166|226/531|168/296|353853|

### Table SC-2: 64-Bit Integer Operation Split (Subset of Table SC-1)
|Function|Proof Anchor|`add64`|`sub64`|`xor64`|`and64`|`or64`|`eq64`|`cmp64`|`sel64`|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|`r42_v7_ring64x64_u64_tick`|`proof:959-962`|1|0|0|2|2|0|1|0|
|`r42_v5c_ring64x64_tick`|`proof:1048-1062`|1|0|0|2|2|0|0|0|
|`dc7_fa1`|`proof:1120-1125`|0|0|2|0|0|0|0|0|
|`dc7_ha1`|`proof:1126-1130`|0|0|1|1|0|0|0|0|
|`dc7_csa32`|`proof:1131-1136`|0|0|1|0|0|0|0|0|
|`dc7_csa32_c0z`|`proof:1137-1142`|0|0|1|0|0|0|0|0|
|`dc7_csa_k32`|`proof:1143-1148`|0|0|1|0|0|0|0|0|
|`dc7_csa_k32_a0z`|`proof:1149-1154`|0|0|1|0|0|0|0|0|
|`dc7_k5_init_b0`|`proof:1394-1410`|4|9|0|0|0|0|0|0|
|`dc7_k5_hoist_sh`|`proof:1419-1437`|0|0|2|1|0|0|0|0|
|`dc7_k5_flip_b27`|`proof:1438-1453`|0|0|14|0|0|0|0|0|
|`dc7_k5_flip_b28`|`proof:1454-1469`|0|0|14|0|0|0|0|0|
|`dc7_k5_flip_b29`|`proof:1470-1485`|0|0|14|0|0|0|0|0|
|`dc7_k5_flip_b30`|`proof:1486-1501`|0|0|14|0|0|0|0|0|
|`dc7_k5_flip_b31`|`proof:1502-1517`|0|0|14|0|0|0|0|0|
|`dc7_sflip_hit`|`proof:1528-1535`|0|0|1|0|1|0|0|0|
|`dc7_sone_d`|`proof:1536-1552`|0|0|4|1|0|0|0|0|
|`dc7_k5_r16_bit`|`proof:1580-1694`|0|0|6|2|0|0|0|0|
|`dc7_k5_w25_c25b2`|`proof:1695-1706`|0|0|3|0|0|0|0|0|
|`dc7_k5_eval_lane_from_r16`|`proof:1743-1814`|0|0|2|0|4|0|0|0|
|`sha256_round`|`proof:1988-1988`|6|0|0|0|0|0|0|0|
|`bool_turboshake128_1344`|`proof:2012-2015`|0|0|882|300|348|0|0|0|
|`turboshake128_block_1344`|`proof:2016-2017`|4|0|0|2|0|3|0|0|
|`bool_inc36`|`proof:2042-2042`|1|0|0|1|0|0|0|0|
|`bw_lsb_step_u32`|`proof:2063-2066`|0|0|0|8|8|0|0|8|
|`bw_lsb_rev_step_u32`|`proof:2067-2071`|0|0|0|12|8|0|0|8|
|`bw_step1_free_u32`|`proof:2071-2073`|0|0|0|4|2|0|0|0|
|`bitwave_lsb_exists_full`|`proof:2074-2076`|0|0|0|0|0|1|0|1|
|`extract_lsbeq_fiber`|`proof:2076-2111`|1|0|1|6|3|3|6|0|
|`find_rch_all`|`proof:2112-2155`|2|0|0|0|0|1|2|0|
|`scan_ch_s0_all`|`proof:2155-2200`|1|0|0|0|0|0|0|0|
|`phase1_close_f14_survivor`|`proof:2225-2384`|0|0|0|0|0|1|12|0|
|`pp_sm64`|`proof:2437-2441`|1|0|3|0|0|0|0|0|
|`pp_add_c`|`proof:2442-2448`|0|0|0|0|2|0|0|0|
|`pp_gadd64`|`proof:2449-2453`|0|0|1|2|0|1|0|1|
|`pp_solve_fv6_cube`|`proof:2475-2515`|0|0|1|3|1|0|0|2|
|`pp_build_dp`|`proof:2516-2543`|2|0|0|0|0|0|0|0|
|`pp_ring_score_n`|`proof:2545-2559`|5|0|0|0|0|0|0|0|
|`pp_optimize_ring`|`proof:2560-2658`|1|0|3|12|0|0|8|0|
|`pp_find_ds0_wit_exact`|`proof:2659-2692`|0|0|1|2|0|0|0|0|
|`pp_derive_tsh_table`|`proof:2694-2741`|0|1|0|0|0|0|2|0|
|`bool_unpack_r42_outer_0`|`proof:2939-2939`|0|0|0|42|5|0|0|0|
|`bool_unpack_r42_outer_1`|`proof:2940-2940`|0|0|0|42|5|0|0|0|
|`bool_unpack_r42_outer_2`|`proof:2941-2941`|0|0|0|42|5|0|0|0|
|`bool_unpack_r42_outer_3`|`proof:2942-2942`|0|0|0|42|5|0|0|0|
|`bool_unpack_r42_outer_4`|`proof:2943-2943`|0|0|0|42|5|0|0|0|
|`bool_unpack_r42_outer_5`|`proof:2944-2944`|0|0|0|42|5|0|0|0|
|`bool_unpack_r42_outer_6`|`proof:2945-2945`|0|0|0|42|5|0|0|0|
|`bool_unpack_r42_outer_7`|`proof:2946-2946`|0|0|0|42|5|0|0|0|
|`bool_unpack_r42_outer_8`|`proof:2947-2947`|0|0|0|42|5|0|0|0|
|`bool_unpack_r42_outer_9`|`proof:2948-2948`|0|0|0|42|5|0|0|0|
|`f13_leaf_v13`|`proof:2949-2955`|0|0|0|0|0|0|1|0|
|`s32_exp`|`proof:3762-3789`|0|0|0|0|0|1|0|0|
|`krey32_step`|`proof:3862-3869`|0|0|0|0|15|0|0|0|
|`phase1_run_subwindow`|`proof:3876-3877`|1|0|0|0|0|0|2|0|
|`phase1_run_window`|`proof:3879-3882`|1|0|0|0|0|0|2|0|
|`phase1_collect_routeB_cores`|`proof:3883-3888`|2|0|0|0|0|2|2|0|
|`bool_ctz64`|`proof:3890-3898`|0|1|0|7|6|6|0|0|
|`r42_v7_t8_post_f6`|`proof:4027-4035`|0|0|0|0|0|0|1|0|
|`r42_v8b_eval_lane_dc8`|`proof:4042-4052`|0|0|2|1|0|0|68|0|
|`run_window_r42`|`proof:4057-4076`|0|0|1|3|0|0|0|0|
|`phase2_online_r42`|`proof:4077-4091`|3|0|0|0|0|2|3|0|

### Table SC-3: Addressed-Memory Array & Dynamic Subscript Domain Map
> *Fill index-to-256b-word mapping and lane-selection/write-mask circuit justification for every row with `ab >= 10` or packed sub-words before submitting.*
|Array|Scope|Type|Len|`ab`|`r` (dyn/const)|`w` (dyn/const)|Decl Anchor|Accessing Functions|Sample Dynamic Indices|
|---|---|---|---:|---:|---:|---:|---:|---|---|
|`g_pp_f6_am[768]`|`global`|`u32` (32b)|768|10|8/0|2/0|`proof:951-951`|`phase1_close_f14_survivor`, `pp_derive_f6_aff_table`|`_tbi*8u+0u`, `_tbi*8u+1u`, `_tbi*8u+2u`|
|`g_pp_f6_ar[384]`|`global`|`u8` (8b)|384|9|4/0|1/0|`proof:950-950`|`phase1_close_f14_survivor`, `pp_derive_f6_aff_table`|`_tbi*4u+0u`, `_tbi*4u+1u`, `_tbi*4u+2u`|
|`g_pp_f6_na[384]`|`global`|`u8` (8b)|384|9|4/0|1/0|`proof:949-949`|`phase1_close_f14_survivor`, `pp_derive_f6_aff_table`|`_tbi*4u+0u`, `_tbi*4u+1u`, `_tbi*4u+2u`|
|`g_pp_x3_k[512]`|`global`|`u32` (32b)|512|9|1/0|2/0|`proof:720-720`|`pp_x3_get`, `preprocess_derive_05fe_constants`|`sl`, `i`|
|`g_pp_x3_v[512]`|`global`|`u16` (16b)|512|9|3/0|2/0|`proof:720-720`|`pp_x3_get`, `preprocess_derive_05fe_constants`|`sl`, `i`|
|`g_pp_x3[256]`|`global`|`u32` (32b)|256|8|3/0|1/0|`proof:720-720`|`preprocess_derive_05fe_constants`|`j`|
|`g_pp_y3_k[256]`|`global`|`u32` (32b)|256|8|1/0|2/0|`proof:720-720`|`pp_y3_get`, `preprocess_derive_05fe_constants`|`sl`, `i`|
|`g_pp_y3_v[256]`|`global`|`u16` (16b)|256|8|3/0|2/0|`proof:720-720`|`pp_y3_get`, `preprocess_derive_05fe_constants`|`sl`, `i`|
|`g_r12_buf[256]`|`global`|`w256_u32_t` (256b)|256|8|1/0|0/0|`proof:968-968`|`phase1_close_f14_survivor`|`i12`|
|`g_pp_tsh_d7_0[96]`|`global`|`u32` (32b)|96|7|2/0|3/0|`proof:755-755`|`count_f7_v16`, `pp_derive_tsh_table`|`idx`, `base`, `base+si`|
|`g_pp_tsh_d7_1[96]`|`global`|`u32` (32b)|96|7|1/0|3/0|`proof:755-755`|`count_f7_v16`, `pp_derive_tsh_table`|`idx`, `base`, `base+si`|
|`g_pp_tsh_sh[96]`|`global`|`u32` (32b)|96|7|5/0|3/0|`proof:755-755`|`count_f7_v16`, `phase1_close_f14_survivor`, `pp_derive_f6_aff_table`, `pp_derive_tsh_table`|`idx`, `sv.b01*3u+si`, `base`|
|`g_pp_tsh_w6[96]`|`global`|`u32` (32b)|96|7|2/0|3/0|`proof:755-755`|`count_f7_v16`, `pp_derive_tsh_table`|`idx`, `base`, `base+si`|
|`g_pp_tsh_w7_0[96]`|`global`|`u32` (32b)|96|7|1/0|3/0|`proof:755-755`|`count_f7_v16`, `pp_derive_tsh_table`|`idx`, `base`, `base+si`|
|`g_pp_tsh_w7_1[96]`|`global`|`u32` (32b)|96|7|1/0|3/0|`proof:755-755`|`count_f7_v16`, `pp_derive_tsh_table`|`idx`, `base`, `base+si`|
|`g_pp_y3[128]`|`global`|`u32` (32b)|128|7|4/0|1/0|`proof:720-720`|`preprocess_derive_05fe_constants`|`k`|
|`g_s3_dp[128]`|`global`|`w256_u1_t` (256b)|128|7|3/0|3/0|`proof:972-972`|`scan_ch_s0_all`|`idx`, `init_s`, `(b<<3u)|s`|
|`g_s3_valid[128]`|`global`|`w256_u1_t` (256b)|128|7|3/0|3/0|`proof:972-972`|`scan_ch_s0_all`|`idx`, `(11u<<3u)|s`, `((b+1u)<<3u)|ns`|
|`dp[33]`|`find_rch_all`|`u8` (8b)|33|6|2/1|1/1|`proof:2112-2112`|`find_rch_all`|`i`, `i+1u`|
|`stk_a[33]`|`find_rch_all`|`u32` (32b)|33|6|1/1|1/1|`proof:2112-2112`|`find_rch_all`|`sp+1u`, `sp`|
|`stk_s[33]`|`find_rch_all`|`u8` (8b)|33|6|1/0|1/1|`proof:2112-2112`|`find_rch_all`|`sp`, `sp+1u`|
|`stk_w[33]`|`find_rch_all`|`u8` (8b)|33|6|1/0|2/1|`proof:2112-2112`|`find_rch_all`|`sp`, `sp+1u`|
|`val[33]`|`find_rch_all`|`u8` (8b)|33|6|2/1|1/1|`proof:2112-2112`|`find_rch_all`|`i+1u`, `i`, `sp+1u`|
|`g_s3_stk_acc[64]`|`global`|`w256_u32_t` (256b)|64|6|1/1|1/1|`proof:972-972`|`scan_ch_s0_all`|`sp`|
|`g_s3_stk_st[64]`|`global`|`w256_u8_t` (256b)|64|6|1/0|1/1|`proof:972-972`|`scan_ch_s0_all`|`sp`|
|`g_s3_stk_u[64]`|`global`|`w256_u8_t` (256b)|64|6|1/0|2/1|`proof:972-972`|`scan_ch_s0_all`|`sp`|
|`st_b[33]`|`pp_derive_f6_aff_table`|`u32` (32b)|33|6|1/0|5/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`sp`|
|`st_c[33]`|`pp_derive_f6_aff_table`|`u32` (32b)|33|6|1/0|5/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`sp`|
|`st_g[33]`|`pp_derive_f6_aff_table`|`u32` (32b)|33|6|1/0|5/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`sp`|
|`cn[64]`|`pp_derive_tsh_table`|`u16` (16b)|64|6|4/0|2/0|`proof:2694-2694`|`pp_derive_tsh_table`|`nv`, `j`|
|`cp[64]`|`pp_derive_tsh_table`|`u16` (16b)|64|6|3/0|2/0|`proof:2694-2694`|`pp_derive_tsh_table`|`f`, `nv`, `j`|
|`vs[64]`|`pp_derive_tsh_table`|`u32` (32b)|64|6|7/0|1/0|`proof:2694-2694`|`pp_derive_tsh_table`|`j`, `nv`|
|`wn[64]`|`pp_derive_tsh_table`|`u32` (32b)|64|6|2/0|2/0|`proof:2694-2694`|`pp_derive_tsh_table`|`nv`, `j`|
|`wp[64]`|`pp_derive_tsh_table`|`u32` (32b)|64|6|2/0|1/0|`proof:2694-2694`|`pp_derive_tsh_table`|`nv`, `j`|
|`stk_um[64]`|`pp_find_ds0_wit_exact`|`u32` (32b)|64|6|1/0|1/1|`proof:2659-2659`|`pp_find_ds0_wit_exact`|`sp`|
|`stk_uv[64]`|`pp_find_ds0_wit_exact`|`u32` (32b)|64|6|1/0|1/1|`proof:2659-2659`|`pp_find_ds0_wit_exact`|`sp`|
|`stk_zm[64]`|`pp_find_ds0_wit_exact`|`u32` (32b)|64|6|1/0|1/1|`proof:2659-2659`|`pp_find_ds0_wit_exact`|`sp`|
|`stk_zv[64]`|`pp_find_ds0_wit_exact`|`u32` (32b)|64|6|1/0|1/1|`proof:2659-2659`|`pp_find_ds0_wit_exact`|`sp`|
|`k6w[64]`|`pp_optimize_ring`|`u32` (32b)|64|6|0/0|1/0|`proof:2560-2560`|`pp_optimize_ring`|`m`|
|`stk_um[64]`|`pp_solve_fv6_cube`|`u32` (32b)|64|6|1/0|1/1|`proof:2475-2475`|`pp_solve_fv6_cube`|`sp`|
|`stk_uv[64]`|`pp_solve_fv6_cube`|`u32` (32b)|64|6|1/0|1/1|`proof:2475-2475`|`pp_solve_fv6_cube`|`sp`|
|`stk_zm[64]`|`pp_solve_fv6_cube`|`u32` (32b)|64|6|1/0|1/1|`proof:2475-2475`|`pp_solve_fv6_cube`|`sp`|
|`stk_zv[64]`|`pp_solve_fv6_cube`|`u32` (32b)|64|6|1/0|1/1|`proof:2475-2475`|`pp_solve_fv6_cube`|`sp`|
|`g_ext_reach[32]`|`global`|`w256_u64_t` (256b)|32|5|1/0|1/1|`proof:971-971`|`extract_lsbeq_fiber`|`b+1u`, `b`|
|`g_ext_stk_su[32]`|`global`|`w256_u8_t` (256b)|32|5|1/0|2/1|`proof:971-971`|`extract_lsbeq_fiber`|`sp`|
|`g_ext_valid[32]`|`global`|`w256_u64_t` (256b)|32|5|1/1|1/0|`proof:971-971`|`extract_lsbeq_fiber`|`b`, `sp+1u`|
|`g_pp_s0inv_rows[32]`|`global`|`u32` (32b)|32|5|0/0|1/0|`proof:728-728`|`preprocess_derive_05fe_constants`|`r`|
|`g_pp_wf_wit[32]`|`global`|`u32` (32b)|32|5|3/0|1/0|`proof:721-721`|`count_f7_v16`, `pp_derive_tsh_table`, `preprocess_derive_05fe_constants`|`b01`, `bi`|
|`d0[32]`|`pp_build_dp`|`u32` (32b)|32|5|0/1|1/0|`proof:2516-2516`|`pp_build_dp`|`st`|
|`M[20]`|`pp_derive_f6_aff_table`|`u32` (32b)|20|5|7/0|4/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`nr++`, `r`, `cr`|
|`acc[20]`|`pp_derive_f6_aff_table`|`u32` (32b)|20|5|2/0|1/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`q`|
|`acc_r[20]`|`pp_derive_f6_aff_table`|`u8` (8b)|20|5|1/0|1/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`q`|
|`fb[32]`|`pp_derive_f6_aff_table`|`u32` (32b)|32|5|1/0|1/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`nf++`, `k`|
|`isp[20]`|`pp_derive_f6_aff_table`|`u32` (32b)|20|5|1/0|1/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`c`, `f`|
|`piv[32]`|`pp_derive_f6_aff_table`|`u32` (32b)|32|5|5/0|2/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`k`, `pb`|
|`pivc[20]`|`pp_derive_f6_aff_table`|`u32` (32b)|20|5|1/0|1/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`cr`, `r`|
|`rhs[32]`|`pp_derive_f6_aff_table`|`u8` (8b)|32|5|2/0|2/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`k`, `pb`|
|`piv[32]`|`pp_f14_exact_sat`|`u32` (32b)|32|5|2/0|2/0|`proof:2405-2405`|`pp_f14_exact_sat`|`b`, `pb`|
|`rhs[32]`|`pp_f14_exact_sat`|`u8` (8b)|32|5|1/0|2/0|`proof:2405-2405`|`pp_f14_exact_sat`|`b`, `pb`|
|`B[32]`|`pp_find_ds0_wit_exact`|`u64` (64b)|32|5|6/0|2/0|`proof:2659-2659`|`pp_find_ds0_wit_exact`|`i`, `x`, `r`|
|`piv[32]`|`pp_find_w14_wit`|`u32` (32b)|32|5|4/0|2/0|`proof:2419-2419`|`pp_find_w14_wit`|`b`, `pb`|
|`rhs[32]`|`pp_find_w14_wit`|`u8` (8b)|32|5|2/0|2/0|`proof:2419-2419`|`pp_find_w14_wit`|`b`, `pb`|
|`B[32]`|`pp_solve_fv6_cube`|`u64` (64b)|32|5|8/0|2/0|`proof:2475-2475`|`pp_solve_fv6_cube`|`i`, `x`, `r`|
|`aug_l[32]`|`preprocess_derive_05fe_constants`|`u32` (32b)|32|5|7/0|5/0|`proof:2798-2798`|`preprocess_derive_05fe_constants`|`r`, `pv`, `c`|
|`aug_r[32]`|`preprocess_derive_05fe_constants`|`u32` (32b)|32|5|5/0|4/0|`proof:2798-2798`|`preprocess_derive_05fe_constants`|`r`, `c`, `pv`|
|`g_s3_chd[16]`|`global`|`w256_u8_t` (256b)|16|4|3/0|1/0|`proof:971-971`|`scan_ch_s0_all`|`b`|
|`g_s3_dw_hi[16]`|`global`|`w256_u8_t` (256b)|16|4|3/0|1/0|`proof:971-971`|`scan_ch_s0_all`|`b`|
|`g_s3_k_lo[16]`|`global`|`w256_u8_t` (256b)|16|4|3/0|1/0|`proof:971-971`|`scan_ch_s0_all`|`b`|
|`g_s3_s0L_b[16]`|`global`|`w256_u8_t` (256b)|16|4|3/0|1/0|`proof:971-971`|`scan_ch_s0_all`|`b`|
|`g_s3_s0R_b[16]`|`global`|`w256_u8_t` (256b)|16|4|3/0|1/0|`proof:972-972`|`scan_ch_s0_all`|`b`|
|`top_ca[16]`|`pp_optimize_ring`|`u32` (32b)|16|4|1/0|2/0|`proof:2560-2560`|`pp_optimize_ring`|`i`, `wi`, `ti`|
|`top_ce[16]`|`pp_optimize_ring`|`u32` (32b)|16|4|1/0|2/0|`proof:2560-2560`|`pp_optimize_ring`|`i`, `wi`, `ti`|
|`top_sc[16]`|`pp_optimize_ring`|`u64` (64b)|16|4|3/0|2/0|`proof:2560-2560`|`pp_optimize_ring`|`i`, `wi`|
|`t_n0[16]`|`preprocess_derive_05fe_constants`|`u32` (32b)|16|4|1/0|1/0|`proof:2798-2798`|`preprocess_derive_05fe_constants`|`nt`, `z`|
|`t_n1[16]`|`preprocess_derive_05fe_constants`|`u32` (32b)|16|4|1/0|1/0|`proof:2798-2798`|`preprocess_derive_05fe_constants`|`nt`, `z`|
|`t_vals[16]`|`preprocess_derive_05fe_constants`|`u32` (32b)|16|4|2/0|1/0|`proof:2798-2798`|`preprocess_derive_05fe_constants`|`z`, `nt`|
|`g_pp_img[8]`|`global`|`u32` (32b)|8|3|4/13|1/0|`proof:720-720`|`preprocess_derive_05fe_constants`|`m`, `a`, `b`|
|`cA[6]`|`pp_optimize_ring`|`u32` (32b)|6|3|4/0|0/0|`proof:2560-2560`|`pp_optimize_ring`|`q`|
|`cE[6]`|`pp_optimize_ring`|`u32` (32b)|6|3|4/0|0/0|`proof:2560-2560`|`pp_optimize_ring`|`q`|
|`fin_ca[6]`|`pp_optimize_ring`|`u32` (32b)|6|3|3/1|3/0|`proof:2560-2560`|`pp_optimize_ring`|`i`, `wi`, `fi`|
|`fin_ce[6]`|`pp_optimize_ring`|`u32` (32b)|6|3|3/1|3/0|`proof:2560-2560`|`pp_optimize_ring`|`i`, `wi`, `fi`|
|`fin_sc[6]`|`pp_optimize_ring`|`u64` (64b)|6|3|3/0|2/0|`proof:2560-2560`|`pp_optimize_ring`|`i`, `wi`|
|`k6[6]`|`pp_optimize_ring`|`u32` (32b)|6|3|1/0|3/0|`proof:2560-2560`|`pp_optimize_ring`|`nk++`, `b`|
|`pm[6]`|`pp_optimize_ring`|`u32` (32b)|6|3|0/12|1/0|`proof:2560-2560`|`pp_optimize_ring`|`i`|
|`vhi[6]`|`pp_optimize_ring`|`u32` (32b)|6|3|1/0|0/0|`proof:2560-2560`|`pp_optimize_ring`|`i`|
|`vlo[6]`|`pp_optimize_ring`|`u32` (32b)|6|3|1/6|0/0|`proof:2560-2560`|`pp_optimize_ring`|`i`|
|`g_pp_d13[4]`|`global`|`u32` (32b)|4|2|4/15|0/4|`proof:752-752`|`confirm_full_r42`, `eq17_leaf_v13`, `extract_lsbeq_fiber`, `phase1_close_f14_survivor` (+2)|`g_p1_d13_id`, `d13_id`, `di`|
|`g_pp_d13_imj0[4]`|`global`|`u32` (32b)|4|2|1/2|0/4|`proof:752-752`|`preprocess_derive_05fe_constants`, `verify_phase1_core_r42`|`d13_id`|
|`g_pp_d13_imj1[4]`|`global`|`u32` (32b)|4|2|1/4|0/4|`proof:752-752`|`preprocess_derive_05fe_constants`, `verify_phase1_core_r42`|`d13_id`|
|`g_pp_w18[4]`|`global`|`u32` (32b)|4|2|3/0|1/0|`proof:752-752`|`pp_optimize_ring`, `preprocess_derive_05fe_constants`, `verify_phase1_core_r42`|`d13_id`, `ci&3u`, `di`|
|`ks[4]`|`pp_derive_f6_aff_table`|`u32` (32b)|4|2|2/0|0/0|`proof:2742-2742`|`pp_derive_f6_aff_table`|`s`|
|`coh_salt[3]`|`pp_optimize_ring`|`u64` (64b)|3|2|2/0|0/0|`proof:2560-2560`|`pp_optimize_ring`|`ci%3u`|
|`tA0[4]`|`pp_optimize_ring`|`u32` (32b)|4|2|0/0|1/0|`proof:2560-2560`|`pp_optimize_ring`|`ci`|
|`tAL14[4]`|`pp_optimize_ring`|`u32` (32b)|4|2|0/0|1/0|`proof:2560-2560`|`pp_optimize_ring`|`ci`|
|`tAL15[4]`|`pp_optimize_ring`|`u32` (32b)|4|2|0/0|1/0|`proof:2560-2560`|`pp_optimize_ring`|`ci`|
|`tE0[4]`|`pp_optimize_ring`|`u32` (32b)|4|2|0/0|1/0|`proof:2560-2560`|`pp_optimize_ring`|`ci`|
|`tEL14[4]`|`pp_optimize_ring`|`u32` (32b)|4|2|0/0|1/0|`proof:2560-2560`|`pp_optimize_ring`|`ci`|
|`tEL15[4]`|`pp_optimize_ring`|`u32` (32b)|4|2|0/0|1/0|`proof:2560-2560`|`pp_optimize_ring`|`ci`|
|`twh[4]`|`pp_optimize_ring`|`u32` (32b)|4|2|0/0|1/0|`proof:2560-2560`|`pp_optimize_ring`|`ci`|
|`sc_sel[2]`|`pp_derive_tsh_table`|`u64` (64b)|2|1|3/0|4/0|`proof:2694-2694`|`pp_derive_tsh_table`|`q`, `q-1u`, `pos`|
|`sel[2]`|`pp_derive_tsh_table`|`u32` (32b)|2|1|4/6|4/2|`proof:2694-2694`|`pp_derive_tsh_table`|`q`, `q-1u`, `pos`|
|`g_s3_union[256]`|`global`|`w256_u32_t` (256b)|256|8|0/0|0/0|`proof:968-968`|—|—|
|`g_r42_out_m0[128]`|`global`|`u8` (8b)|128|7|0/0|0/0|`proof:974-974`|—|—|
|`g_r42_out_m1[128]`|`global`|`u8` (8b)|128|7|0/0|0/0|`proof:974-974`|—|—|
|`uq[64]`|`pp_find_ds0_wit_exact`|`u32` (32b)|64|6|0/0|0/1|`proof:2659-2659`|`pp_find_ds0_wit_exact`|—|
|`zq[64]`|`pp_find_ds0_wit_exact`|`u32` (32b)|64|6|0/0|0/2|`proof:2659-2659`|`pp_find_ds0_wit_exact`|—|
|`uq[64]`|`pp_solve_fv6_cube`|`u32` (32b)|64|6|0/0|0/1|`proof:2475-2475`|`pp_solve_fv6_cube`|—|
|`zq[64]`|`pp_solve_fv6_cube`|`u32` (32b)|64|6|0/0|0/2|`proof:2475-2475`|`pp_solve_fv6_cube`|—|
|`ML[29]`|`verify_phase1_core_r42`|`u32` (32b)|29|5|0/65|0/29|`proof:2205-2205`|`verify_phase1_core_r42`|—|
|`MR[29]`|`verify_phase1_core_r42`|`u32` (32b)|29|5|0/65|0/29|`proof:2205-2205`|`verify_phase1_core_r42`|—|
|`g_v7_sib[16]`|`global`|`r42_v7_sib_t` (1760b)|16|4|0/0|0/0|`proof:946-946`|—|—|
|`WL[16]`|`phase1_close_f14_survivor`|`u32` (32b)|16|4|0/20|0/0|`proof:2225-2225`|`phase1_close_f14_survivor`|—|
|`WR[16]`|`phase1_close_f14_survivor`|`u32` (32b)|16|4|0/6|0/0|`proof:2225-2225`|`phase1_close_f14_survivor`|—|
|`g_pp_w14_t[8]`|`global`|`u32` (32b)|8|3|0/6|0/6|`proof:752-752`|`eq17_leaf_v13`, `preprocess_derive_05fe_constants`|—|
|`S6[8]`|`phase1_close_f14_survivor`|`u32` (32b)|8|3|0/29|0/0|`proof:2225-2225`|`phase1_close_f14_survivor`|—|
|`pv[6]`|`pp_optimize_ring`|`u32` (32b)|6|3|0/12|0/6|`proof:2560-2560`|`pp_optimize_ring`|—|
|`L[8]`|`verify_phase1_core_r42`|`u32` (32b)|8|3|0/25|0/8|`proof:2205-2205`|`verify_phase1_core_r42`|—|
|`R[8]`|`verify_phase1_core_r42`|`u32` (32b)|8|3|0/11|0/8|`proof:2205-2205`|`verify_phase1_core_r42`|—|

### Table SC-4: Target Compression Call-Site & Multiplicity Guard Audit
|Callee|Caller|In Loop?|Guard Before?|Return After?|Anchor|Snippet|
|---|---|---:|---:|---:|---:|---|
|`compress42_reg`|`confirm_full_r42`|`no`|`True`|`False`|`proof:3950-3950`|`state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);`|
|`compress42_reg`|`confirm_full_r42`|`no`|`True`|`False`|`proof:3950-3950`|`state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);`|
|`compress42_reg`|`r42_v7_t8_post_f6`|`no`|`False`|`True`|`proof:4034-4034`|`state8_t cv1=compress42_reg(iv,b0);`|

## 5. Verbatim Standalone C99 Source (`r42_v9_fixed_rk8_k48.c`, SHA-256 `73c6ccf04e592299403042af96dbc9185b71a0af0b524f348bd573f7e497caf0`)

```c
/*r42_v9_fixed_rk8_k48.c: SHA-256 R=42 0x05fe0000 M=1 K=5 Route-B v9-fixed (rk8 K=48 + h987 CE*=0x0bf64000 + S32_L12 + Kreyvium-128b + dc7_k5_clean.h + HONEST_5STG M=16 + zero-rt-index; fixed-split P1_G_WIN/R42_G_MACRO, zero adaptive stopping) TOT=129.322868036001 b mem=20 adv=0*/
#ifndef R42_V7_MODE1_K
#define R42_V7_MODE1_K 48u
#endif
#ifndef R42_V7_CFG
#define R42_V7_CFG 4u
#endif
#ifndef R42_V7_P19
#define R42_V7_P19 1u
#endif
#ifndef R42_V7_CUT3_M
#define R42_V7_CUT3_M 16u
#endif
#ifndef R42_V7_B10_K20
#define R42_V7_B10_K20 0u
#endif
#ifndef R42_V7_TICK8
#define R42_V7_TICK8 1u
#endif
#ifndef R42_V8_T8P1
#define R42_V8_T8P1 1u
#endif
#ifndef R42_V8_T9DC7
#define R42_V8_T9DC7 0u
#endif
#ifndef R42_V8_DROP11
#define R42_V8_DROP11 0u
#endif
#if (R42_V7_CUT3_M != 1u) && (R42_V7_CUT3_M != 2u) && (R42_V7_CUT3_M != 4u) && (R42_V7_CUT3_M != 8u) && (R42_V7_CUT3_M != 16u)
#error "R42_V7_CUT3_M must be 1, 2, 4, 8, or 16"
#endif
#include <stdint.h>
typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;typedef uint16_t u16;static u32 g_pp_x3_k[512] __attribute__((aligned(32)));static u16 g_pp_x3_v[512] __attribute__((aligned(32)));static u32 g_pp_y3_k[256] __attribute__((aligned(32)));static u16 g_pp_y3_v[256] __attribute__((aligned(32)));static u32 g_pp_x3[256] __attribute__((aligned(32)));static u32 g_pp_y3[128] __attribute__((aligned(32)));static u32 g_pp_img[8] __attribute__((aligned(32)));static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_t_wt1,g_pp_wf_wit[32] __attribute__((aligned(32)));static u32 g_p1_b01,g_pp_dw_next,g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit;static u32 g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
static u32 g_pp_A_top,g_pp_E_top,g_pp_KW_topL,g_pp_KW_topR,g_pp_KW_m1L,g_pp_KW_m1R,g_pp_K_m2R,g_pp_KW_m3R,g_pp_DW_FP;static u32 g_pp_S0_MA19,g_pp_S0_DK,g_pp_S1_ME20,g_pp_S1_ME19;static u32 g_pp_core_me4_2q,g_pp_core_ve4_2q;
#define B31_DK g_pp_dk
#define R42_DW17 g_pp_dw_m1
#define R42_DW16 g_pp_dw_m2
#define R42_DW14 g_pp_dw_m4
#define R42_DW12 g_pp_dw_m6
static u32 g_pp_s0inv_rows[32] __attribute__((aligned(32)));
static u32 g_pp_fv_base_0,g_pp_fv_base_1,g_pp_fm6_mask,g_pp_d15_b0,g_pp_d15_b1,g_pp_d15_diff,g_pp_de15_xor,g_pp_s1_de15_xor;
#define R42_W17_L g_pp_w_m1
#define RING_CA g_pp_ring_ca
#define RING_CE g_pp_ring_ce
#define RING_APM g_pp_ring_apm
#define CORE_XA g_pp_core_xa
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
static u32 g_pp_d13[4] __attribute__((aligned(32)));static u32 g_pp_w18[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj0[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj1[4] __attribute__((aligned(32)));static u32 g_pp_w14_t[8] __attribute__((aligned(32)));static u32 g_p1_d13_id=0u;
#define R42_NSH 3u
#define R42_TSH_LEN 96u
static u32 g_pp_tsh_sh[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w6[R42_TSH_LEN] __attribute__((aligned(32)));
#define R42_K6_SUP g_pp_k6_sup
#define R42_NEG_DW14 (0u - g_pp_dw_m4)
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#define P1_CS_INIT_V3 0x00002000u
#define P1_SUB_BLKS 268435456ULL
#define P1_N_SUB 4053239664633446ULL
#define P1_SUB_CAP_B16 27681872u
#define P1_SUB_CAP_Q 96708062u
#define P1_SUB_CAP_P15 49401557u
#define P1_SUB_CAP_P16 189160275u
#define P1_SUB_CAP_EX1 126119830u
#define P1_SUB_CAP_AHI 192889031u
#define P1_SUB_CAP_AEXG 109353886u
#define P1_SUB_CAP_ALO 189757602u
#define P1_SUB_CAP_B4 2129019u
#define P1_SUB_CAP_B19 6955996u
#define P1_SUB_CAP_B20 13960292u
#define P1_SUB_CAP_B23 31976531u
#define P1_SUB_CAP_B24 26527821u
#define P1_SUB_CAP_EQ17 6415146u
#define P1_SUB_CAP_D3_STEP 39526673u
#define P1_CAP_F14 3105299356914347008ULL
#define P1_CAP_EQ13 6548799633888671744ULL
#define P1_CAP_EQ13_TRY_HI 80ULL
#define P1_CAP_EQ13_TRY_LO 46307092232929280ULL
#define P1_CAP_F13_IT_HI 1181ULL
#define P1_CAP_F13_IT_LO 15932903461360762880ULL
#define P1_CAP_F13_VIS_HI 84ULL
#define P1_CAP_F13_VIS_LO 7697620419226370048ULL
#define P1_CAP_F12_IT 9400869962558791680ULL
#define P1_CAP_F12_VIS 671478393460663552ULL
#define P1_SUB_CAP_S2 2812375u
#define P1_SUB_CAP_S3 597439u
#define P1_SUB_CAP_S4 43129u
#define P2_CAP_A3S1 4389904987ULL
#define P2_CAP_A3S2 4345973059ULL
#define P2_CAP_A3S3 2826816520ULL
#define P2_CAP_A3S4 977799657ULL
#define P2_CAP_W6S1 35119775781ULL
#define P2_CAP_W6S2 17559887891ULL
#define P2_CAP_W6S3 4389971973ULL
#define P2_CAP_W6S4 1097492994ULL
#define P1_CAP_EQ12 636362027686821632ULL
#define P1_CAP_R11 19978664269017ULL
#define P1_OUT_CAP_R12 256u
#define P1_OUT_CAP_R11 64u
#define P1_OUT_CAP_R10 16u
#define P1_CAP_R10 244206332ULL
#define P1_CAP_S3 256ULL
#define P1_CAP_R8 2048ULL
#define P1_CAP_F7 16384ULL
#define P1_D_MAX_HOST 65536u
#define P1_OUT_CAP_HOST 4096u
#define P1_DFS_ITERS_HOST 4194304u
#define P1_FIBER_MASK 0xFFFFFFFFu
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 128u
#define R42_K_MACRO 4096u
#define R42_MAX_CORES 1u
#define R42_CAP_F67_MACRO 1213244208ULL
#define P1_SUB_CAP_RQ 35486643u
#define P1_SUB_CAP_RP15 27038347u
#define P1_SUB_CAP_RP16 74555736u
#define P1_SUB_CAP_REX1 87562999u
#define P1_SUB_CAP_RALO 78385718u
#define P1_SUB_CAP_RAHI 78528820u
#define P1_SUB_CAP_RAEX 79015737u
#define P1_SUB_CAP_RCMP14 14642870u
#define P1_SUB_CAP_B4F1 1064768u
#define P1_SUB_CAP_MH0 9987772u
#define P1_SUB_CAP_MI0 9879377u
#define P1_SUB_CAP_MO0 1402715u
#define P1_SUB_CAP_MOC0 68128591u
#define P1_SUB_CAP_MH1 5151247u
#define P1_SUB_CAP_MI1 14628577u
#define P1_SUB_CAP_MO1 2789287u
#define P1_SUB_CAP_MOC1 67255181u
#define P1_SUB_CAP_MH2 16011085u
#define P1_SUB_CAP_MI2 15303874u
#define P1_SUB_CAP_MO2 3642871u
#define P1_SUB_CAP_MOC2 66835008u
#define P1_SUB_CAP_MH3 8763312u
#define P1_SUB_CAP_MI3 9137987u
#define P1_SUB_CAP_MO3 1123769u
#define P1_SUB_CAP_MOC3 64998283u
#define P1_SUB_CAP_MH4 8199461u
#define P1_SUB_CAP_MI4 10782336u
#define P1_SUB_CAP_MO4 1582040u
#define P1_SUB_CAP_MOC4 63386876u
#define R42_CAP_W16_MACRO 256u
#define R42_CAP_G1_MACRO 8u
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 8904626153083ULL
#define R42_G_MACRO_HI 2307961ULL
#define R42_G_MACRO_LO 8293275359709757440ULL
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
typedef struct{u32 AL10,AR10,AL9,AR9,AL8,AR8;u32 EL13,ER13,EL12,ER12;u32 T1_14_L,T1_14_R,T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R;u32 T1_10_Lb,T1_10_Rb,CE10_Lb,CE10_Rb;u32 EL11_b,ER11_b;u32 w15,w16,w14;u32 t4,b01,d13_id,sh,shi;}f14_surv_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
typedef struct{u64 v;u64 _pad[3];}__attribute__((aligned(32)))w256_u64_t;_Static_assert(sizeof(w256_u1_t)== 32u,"w256_u1_t must be one 256-bit word");_Static_assert(sizeof(w256_u8_t)== 32u,"w256_u8_t must be one 256-bit word");_Static_assert(sizeof(w256_u32_t)== 32u,"w256_u32_t must be one 256-bit word");_Static_assert(sizeof(w256_u64_t)== 32u,"w256_u64_t must be one 256-bit word");static f14_surv_t g_surv_f14;
#define P1_CAP_RCH_HI 1ULL
static u64 g_win_rch_hi=0ULL,g_win_rch_lo=0ULL;static u64 g_win_n_eq13_try_hi=0ULL,g_win_n_eq13_try_lo=0ULL,g_win_n_eq13=0ULL,g_win_f13_it_hi=0ULL,g_win_f13_it_lo=0ULL,g_win_f13_vis_hi=0ULL,g_win_f13_vis_lo=0ULL,g_win_f12_it=0ULL,g_win_f12_vis=0ULL,g_win_n_eq12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_s3=0ULL,g_win_n_r8=0ULL,g_win_n_f7=0ULL;static u32 g_p1_win_done=0u;static u32 g_p1_dw11=0u;
static union{
struct{
u32 ht_k[32768] __attribute__((aligned(32)));
u16 ht_c[32768] __attribute__((aligned(32)));
u32 ht_ab[32768] __attribute__((aligned(32)));
}p0;
struct{

w256_u32_t r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32)));
w256_u32_t r11_buf[P1_OUT_CAP_R11] __attribute__((aligned(32)));
w256_u32_t r10_buf[P1_OUT_CAP_R10] __attribute__((aligned(32)));
}p12;
}g_arena __attribute__((aligned(32)));
_Static_assert(sizeof(g_arena.p12)<= sizeof(g_arena.p0),"g_r13_buf fits inside dead g_pp_ht_*");
_Static_assert((sizeof(g_arena.p0.ht_k)% 32u)== 0u &&(sizeof(g_arena.p0.ht_c)% 32u)== 0u,"g_pp_ht_* base-32B aligned (sizes % 32 == 0)");
#define g_pp_ht_k g_arena.p0.ht_k
#define g_pp_ht_c g_arena.p0.ht_c
#define g_pp_ht_ab g_arena.p0.ht_ab
static u32 g_c_C7B=0u,g_c_C6B=0u,g_c_CGIV=0u,g_c_M54X=0u,g_c_CH54B=0u,g_c_CH54X=0u;
static u32 g_c_S6_0=0u,g_c_S6_1=0u,g_c_S6_2=0u,g_c_S6_3=0u,g_c_S6_4=0u,g_c_S6_5=0u,g_c_S6_6=0u,g_c_S6_7=0u;
static u32 g_c_WL_6=0u,g_c_WL_7=0u,g_c_WL_8=0u,g_c_WL_9=0u,g_c_WL_10=0u,g_c_WL_11=0u,g_c_WL_12=0u,g_c_WL_13=0u,g_c_WL_14=0u,g_c_WL_15=0u,g_c_W16=0u;
static u32 g_c_WR_8=0u,g_c_WR_9=0u,g_c_WR_10=0u;
static u32 g_c_L17_0=0u,g_c_L17_1=0u,g_c_L17_2=0u,g_c_L17_3=0u,g_c_L17_4=0u,g_c_L17_5=0u,g_c_L17_6=0u,g_c_L17_7=0u;
static u32 g_c_B01=0u,g_c_D13_ID=0u,g_c_D7=0u,g_c_D6=0u,g_c_SH=0u;
static u32 g_p1_dw12=0u,g_p1_w17_ref=0u,g_p1_ci=0u;
static u32 g_c_D12=0u,g_c_W17_REF=0u,g_c_CI=0u;
#define R42_V7_NSIB_MAX R42_V7_CUT3_M
typedef struct {
    u32 C7B,C6B,CGIV,M54X,CH54B,CH54X;
    u32 S6_0,S6_1,S6_2,S6_3,S6_4,S6_5,S6_6,S6_7;
    u32 WL_6,WL_7,WL_8,WL_9,WL_10,WL_11,WL_12,WL_13,WL_14,WL_15,W16;
    u32 WR_8,WR_9,WR_10;
    u32 L17_0,L17_1,L17_2,L17_3,L17_4,L17_5,L17_6,L17_7;
    u32 B01,D13_ID,D7,D6,SH,D12,W17_REF,CI;
#if R42_V7_TICK8
    u32 F6_AM[8];
    u8 F6_NA[4],F6_AR[4],F7_B2,F7_T16,F7_T27,F6_PAD;
#endif
} r42_v7_sib_t;
static r42_v7_sib_t g_v7_sib[R42_V7_NSIB_MAX] __attribute__((aligned(32)));
static u32 g_v7_nsib=0u,g_v7_has_d7_0=0u,g_v7_cur_sib=0u;
#if R42_V7_TICK8
static u8 g_pp_f6_na[384] __attribute__((aligned(32)));
static u8 g_pp_f6_ar[384] __attribute__((aligned(32)));
static u32 g_pp_f6_am[768] __attribute__((aligned(32)));
static u64 g_p2_rlo_a3s_0,g_p2_rlo_a3s_1,g_p2_rlo_a3s_2,g_p2_rlo_a3s_3;
static u64 g_p2_rhi_a3s_0,g_p2_rhi_a3s_1,g_p2_rhi_a3s_2,g_p2_rhi_a3s_3;
static u64 g_p2_hc_a3s_0,g_p2_hc_a3s_1,g_p2_hc_a3s_2,g_p2_hc_a3s_3;
static u64 g_p2_rlo_w6s_0,g_p2_rlo_w6s_1,g_p2_rlo_w6s_2,g_p2_rlo_w6s_3;
static u64 g_p2_rhi_w6s_0,g_p2_rhi_w6s_1,g_p2_rhi_w6s_2,g_p2_rhi_w6s_3;
static u64 g_p2_hc_w6s_0,g_p2_hc_w6s_1,g_p2_hc_w6s_2,g_p2_hc_w6s_3;
static u32 g_v9_win_ci=0xFFFFFFFFu;
static inline void r42_v7_ring64x64_u64_tick(u64 *lo,u64 *hi,u64 *hc,u64 cap){
    u64 l=(*lo>>1u)|(*lo<<63u); *lo=l;
    if(l&1ULL){u64 h=(*hi>>1u)|(*hi<<63u); *hi=h; if((h&1ULL)&&(*hc<cap))(*hc)++;}
}
#endif

#define g_r13_buf g_arena.p12.r13_buf
#define g_r11_buf g_arena.p12.r11_buf
#define g_r10_buf g_arena.p12.r10_buf
static u32 g_ncores=0u;static w256_u32_t g_r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32)));static w256_u32_t g_s3_union[2u*P1_S3_ROOT_CAP] __attribute__((aligned(32)));
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[P1_S3_ROOT_CAP])
static w256_u64_t g_ext_reach[32] __attribute__((aligned(32)));static w256_u64_t g_ext_valid[32] __attribute__((aligned(32)));static w256_u8_t g_ext_stk_su[32] __attribute__((aligned(32)));static w256_u8_t g_s3_dw_hi[16] __attribute__((aligned(32)));static w256_u8_t g_s3_k_lo[16] __attribute__((aligned(32)));static w256_u8_t g_s3_chd[16] __attribute__((aligned(32)));static w256_u8_t g_s3_s0L_b[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_s0R_b[16] __attribute__((aligned(32)));static w256_u1_t g_s3_dp[128] __attribute__((aligned(32)));static w256_u1_t g_s3_valid[128] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_st[64] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_u[64] __attribute__((aligned(32)));static w256_u32_t g_s3_stk_acc[64] __attribute__((aligned(32)));static u32 g_macro_n_f67=0u,g_macro_n_w16=0u,g_macro_n_g1=0u;
static u32 g_p2_b0_c0=0u,g_p2_b0_c1=0u,g_p2_b0_c2=0u,g_p2_b0_c3=0u;
u8 g_r42_out_m0[128] __attribute__((aligned(32)));u8 g_r42_out_m1[128] __attribute__((aligned(32)));u32 g_r42_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
#ifndef R42_V2_P1_CUTS_C_INC
#define R42_V2_P1_CUTS_C_INC
#define R42_V2_P1_AI static inline __attribute__((always_inline))
R42_V2_P1_AI u32 r42_v2_opt_adv_ex1_gen(
    u32 cs, u32 x0, u32 x1, u32 x2, u32 x3,
    u32 bA7L, u32 bA7R, u32 x4, u32 x5,
    u32 aeL, u32 aeR, u32 ebL, u32 ebR, u32 xaL, u32 xaR,
    u32 el11, u32 er11, u32 k6, u32 k7, u32 k8L, u32 k8R,
    u32 tL, u32 tR, u32 x9, u32 x11,
    u32 majR, u32 majL, u32 chR, u32 chL, u32 rh,
    u32 u15, u32 u16) {
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u;
    u32 b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u;
    u32 b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u;
    u32 c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
    u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
    u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
    u32 nb0=b0^((x0^1u)&(u16^b0)),nb1=b1^((x1^1u)&(u16^b1));
    u32 nb2=b2^((x2^1u)&(u16^b2)),nb3=b3^((x3^1u)&(u16^b3));
    u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
    u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
    u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9);
    u32 nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)
          |(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
R42_V2_P1_AI u32 r42_v2_opt_adv_ex1_u15_0_gen16(
    u32 cs, u32 x0, u32 x1, u32 x2, u32 x3,
    u32 bA7L, u32 bA7R, u32 x4, u32 x5,
    u32 aeL, u32 aeR, u32 ebL, u32 ebR, u32 xaL, u32 xaR,
    u32 el11, u32 er11, u32 k8L, u32 k8R,
    u32 tL, u32 tR, u32 x9, u32 x11,
    u32 majR, u32 majL, u32 chR, u32 chL, u32 rh, u32 u16) {
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u;
    u32 b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u;
    u32 b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u;
    u32 c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
    u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
    u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
    u32 nb0=b0^((x0^1u)&(u16^b0)),nb1=b1^((x1^1u)&(u16^b1));
    u32 nb2=b2^((x2^1u)&(u16^b2)),nb3=b3^((x3^1u)&(u16^b3));
    u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
    u32 nb6=b6&(ebL^1u),nb7=b7&(ebR^1u);
    u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9);
    u32 nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)
          |(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
R42_V2_P1_AI u32 r42_v2_opt_adv_ex1_u15_1_gen16(
    u32 cs, u32 x0, u32 x1, u32 x2, u32 x3,
    u32 bA7L, u32 bA7R, u32 x4, u32 x5,
    u32 aeL, u32 aeR, u32 ebL, u32 ebR, u32 xaL, u32 xaR,
    u32 el11, u32 er11, u32 k8L, u32 k8R,
    u32 tL, u32 tR, u32 x9, u32 x11,
    u32 majR, u32 majL, u32 chR, u32 chL, u32 rh, u32 u16) {
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u;
    u32 b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u;
    u32 b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u;
    u32 c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
    u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
    u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
    u32 nb0=b0^((x0^1u)&(u16^b0)),nb1=b1^((x1^1u)&(u16^b1));
    u32 nb2=b2^((x2^1u)&(u16^b2)),nb3=b3^((x3^1u)&(u16^b3));
    u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
    u32 nb6=b6|(ebL^1u),nb7=b7|(ebR^1u);
    u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9);
    u32 nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)
          |(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
static u32 g_p1_dfs_go;
R42_V2_P1_AI void r42_v5c_ring64x64_tick(u64 *lo, u64 *hi, u32 *cnt, u32 cap4096) {
    u64 x = *lo;
    x = (x >> 1u) | (x << 63u);
    *lo = x;
    if (x & 1ULL) {
        u64 y = *hi;
        y = (y >> 1u) | (y << 63u);
        *hi = y;
        if (y & 1ULL) {
            u32 h = (*cnt) + 1u;
            *cnt = h;
            if (h >= cap4096) { *cnt = cap4096; g_p1_dfs_go = 0u; }
        }
    }
}
#endif 

#ifndef DC7_K5_CLEAN_H
#define DC7_K5_CLEAN_H

/*
 * Clean freestanding C99 R=42 P2 DC-7 k=5 (32-lane) evaluator for Block-0 B_0.
 *
 * Firewall compliance:
 *   - ZERO runtime-indexed local/global arrays (all 32 lanes, r16 tree states, lin0, outputs scalarized)
 *   - ZERO reset loops
 *   - ZERO compiler builtins (no ctz/clz intrinsics)
 *   - ZERO external headers beyond <stdint.h>
 *   - b0[9] = (c3 & 3u) << 30, b0[10] = 0u, b0[11..13] = c0..c2, b0[14] = 0u (2^98 distinct prefixes)
 *   - Full binary r=16 sflip tree (b=27..31, fused b=30)
 *   - Exact bit-level compile-time-masked CSA/ADD helpers for sparse operands (c_r17/19, w26..w31, r=24)
 *   - Exact LSB-0 CSA chain (csa32_c0z) for all full rounds r=21..40
 *
 * Exact collision-gates-v3 basis:
 *   AND2 = OR2 = AND_nA = AND_nB = NOR2 = XOR2 = 1; NOT = const = shift = rotate = wire = fanout = 0.
 */
/* stdint.h already included */

typedef uint8_t  dc7_u8;
typedef uint32_t dc7_u32;

#ifndef DC7_K5_AI
#define DC7_K5_AI static inline __attribute__((always_inline))
#endif
#ifdef DC7_K5_COUNT_GATES
static uint64_t g_dc7_g_and = 0ULL;
static uint64_t g_dc7_g_xor = 0ULL;
#define DC7_GA(n) (g_dc7_g_and += (uint64_t)(n))
#define DC7_GX(n) (g_dc7_g_xor += (uint64_t)(n))
#else
#define DC7_GA(n) ((void)0)
#define DC7_GX(n) ((void)0)
#endif
DC7_K5_AI dc7_u32 dc7_rr(dc7_u32 x, dc7_u32 n) { return (x >> n) | (x << (32u - n)); }
DC7_K5_AI dc7_u32 dc7_S0(dc7_u32 x) { DC7_GX(64u); return dc7_rr(x, 2u) ^ dc7_rr(x, 13u) ^ dc7_rr(x, 22u); }
DC7_K5_AI dc7_u32 dc7_S1(dc7_u32 x) { DC7_GX(64u); return dc7_rr(x, 6u) ^ dc7_rr(x, 11u) ^ dc7_rr(x, 25u); }
DC7_K5_AI dc7_u32 dc7_s0(dc7_u32 x) { DC7_GX(61u); return dc7_rr(x, 7u) ^ dc7_rr(x, 18u) ^ (x >> 3u); }
DC7_K5_AI dc7_u32 dc7_s1(dc7_u32 x) { DC7_GX(54u); return dc7_rr(x, 17u) ^ dc7_rr(x, 19u) ^ (x >> 10u); }
DC7_K5_AI dc7_u32 dc7_ch(dc7_u32 e, dc7_u32 f, dc7_u32 g) {
DC7_GA(32u); DC7_GX(64u);
return g ^ (e & (f ^ g));
}
DC7_K5_AI dc7_u32 dc7_chx(dc7_u32 e, dc7_u32 g, dc7_u32 xef) {
DC7_GA(32u); DC7_GX(32u);
return g ^ (e & xef);
}
DC7_K5_AI dc7_u32 dc7_maj_x(dc7_u32 a, dc7_u32 b, dc7_u32 xbc, dc7_u32 *xn) {
DC7_GA(32u); DC7_GX(64u);
dc7_u32 t = a ^ b;
*xn = t;
return b ^ (t & xbc);
}
DC7_K5_AI void dc7_fa1(dc7_u32 a, dc7_u32 b, dc7_u32 c, dc7_u32 *s, dc7_u32 *co) {
DC7_GA(1u); DC7_GX(4u);
dc7_u32 t = a ^ b;
*s = t ^ c;
*co = a ^ (t & (a ^ c));
}
DC7_K5_AI void dc7_ha1(dc7_u32 a, dc7_u32 b, dc7_u32 *s, dc7_u32 *co) {
DC7_GA(1u); DC7_GX(1u);
*s = a ^ b;
*co = a & b;
}
DC7_K5_AI void dc7_csa32(dc7_u32 a, dc7_u32 b, dc7_u32 c, dc7_u32 *s, dc7_u32 *co) {
DC7_GA(31u); DC7_GX(126u);
dc7_u32 t = a ^ b;
*s = t ^ c;
*co = (a ^ (t & (a ^ c))) << 1u;
}
DC7_K5_AI void dc7_csa32_c0z(dc7_u32 a, dc7_u32 b, dc7_u32 c, dc7_u32 *s, dc7_u32 *co) {
DC7_GA(31u); DC7_GX(123u);
dc7_u32 t = a ^ b;
*s = t ^ c;
*co = (a ^ (t & (a ^ c))) << 1u;
}
DC7_K5_AI void dc7_csa_k32(dc7_u32 a, dc7_u32 b, dc7_u32 k, dc7_u32 *s, dc7_u32 *co) {
DC7_GA(31u); DC7_GX(32u);
dc7_u32 t = a ^ b;
*s = t ^ k;
*co = ((a & b) | (k & t)) << 1u;
}
DC7_K5_AI void dc7_csa_k32_a0z(dc7_u32 a, dc7_u32 b, dc7_u32 k, dc7_u32 *s, dc7_u32 *co) {
DC7_GA(30u); DC7_GX(31u);
dc7_u32 t = a ^ b;
*s = t ^ k;
*co = ((a & b) | (k & t)) << 1u;
}
DC7_K5_AI dc7_u32 dc7_sub32(dc7_u32 a, dc7_u32 b) {
DC7_GA(31u); DC7_GX(126u);
return a - b;
}
DC7_K5_AI dc7_u32 dc7_add32(dc7_u32 a, dc7_u32 b) {
DC7_GA(31u); DC7_GX(123u);
return a + b;
}
DC7_K5_AI dc7_u32 dc7_add32_lsb0(dc7_u32 a, dc7_u32 b) {
DC7_GA(30u); DC7_GX(119u);
return a + b;
}
DC7_K5_AI dc7_u32 dc7_add3v(dc7_u32 a, dc7_u32 b, dc7_u32 c) {
dc7_u32 s, co;
dc7_csa32(a, b, c, &s, &co);
return dc7_add32_lsb0(s, co);
}
DC7_K5_AI dc7_u32 dc7_add3v_c0z(dc7_u32 a, dc7_u32 b, dc7_u32 c) {
dc7_u32 s, co;
dc7_csa32_c0z(a, b, c, &s, &co);
return dc7_add32_lsb0(s, co);
}
DC7_K5_AI dc7_u32 dc7_add4v(dc7_u32 a, dc7_u32 b, dc7_u32 c, dc7_u32 d) {
dc7_u32 s0, c0, s1, c1;
dc7_csa32(a, b, c, &s0, &c0);
dc7_csa32_c0z(s0, d, c0, &s1, &c1);
return dc7_add32_lsb0(s1, c1);
}
DC7_K5_AI dc7_u32 dc7_add3_k(dc7_u32 a, dc7_u32 b, dc7_u32 c, dc7_u32 k) {
dc7_u32 s0, c0, s1, c1;
dc7_csa_k32(a, b, k, &s0, &c0);
dc7_csa32_c0z(s0, c, c0, &s1, &c1);
return dc7_add32_lsb0(s1, c1);
}
DC7_K5_AI dc7_u32 dc7_add4_k(dc7_u32 a, dc7_u32 b, dc7_u32 c, dc7_u32 d, dc7_u32 k) {
dc7_u32 s0, c0, s1, c1, s2, c2;
dc7_csa_k32(a, b, k, &s0, &c0);
dc7_csa32_c0z(s0, c, c0, &s1, &c1);
dc7_csa32_c0z(s1, d, c1, &s2, &c2);
return dc7_add32_lsb0(s2, c2);
}
DC7_K5_AI dc7_u32 dc7_add4_k_a0z(dc7_u32 a, dc7_u32 b, dc7_u32 c, dc7_u32 d, dc7_u32 k) {
dc7_u32 s0, c0, s1, c1, s2, c2;
dc7_csa_k32_a0z(a, b, k, &s0, &c0);
dc7_csa32_c0z(s0, c, c0, &s1, &c1);
dc7_csa32_c0z(s1, d, c1, &s2, &c2);
return dc7_add32_lsb0(s2, c2);
}
DC7_K5_AI dc7_u32 dc7_add2_bm(dc7_u32 a, dc7_u32 b, dc7_u32 bm) {
dc7_u32 out = 0u, c = 0u, c_nz = 0u;
for (dc7_u32 i = 0u; i < 32u; i++) {
dc7_u32 ai = (a >> i) & 1u;
dc7_u32 has_b = (bm >> i) & 1u;
dc7_u32 bi = has_b ? ((b >> i) & 1u) : 0u;
dc7_u32 si, co;
if (!has_b && !c_nz) {
si = ai; co = 0u;
} else if (!has_b) {
if (i == 31u) { DC7_GX(1u); si = ai ^ c; co = 0u; }
else { dc7_ha1(ai, c, &si, &co); }
} else if (!c_nz) {
if (i == 31u) { DC7_GX(1u); si = ai ^ bi; co = 0u; }
else { dc7_ha1(ai, bi, &si, &co); c_nz = 1u; }
} else {
if (i == 31u) { DC7_GX(2u); si = ai ^ bi ^ c; co = 0u; }
else { dc7_fa1(ai, bi, c, &si, &co); }
}
out |= si << i;
c = co;
}
return out;
}
DC7_K5_AI dc7_u32 dc7_add3_bmcm(dc7_u32 a, dc7_u32 b, dc7_u32 bm, dc7_u32 c, dc7_u32 cm) {
dc7_u32 out = 0u, c1 = 0u, c2 = 0u, p1 = 0u, p2 = 0u;
for (dc7_u32 i = 0u; i < 32u; i++) {
dc7_u32 s0 = (a >> i) & 1u, s1 = 0u, s2 = 0u, s3 = 0u, s4 = 0u, n = 1u;
if ((bm >> i) & 1u) { dc7_u32 v = (b >> i) & 1u; s1 = v; n = 2u; }
if ((cm >> i) & 1u) { dc7_u32 v = (c >> i) & 1u; if (n == 1u) s1 = v; else s2 = v; n++; }
if (p1) { if (n == 1u) s1 = c1; else if (n == 2u) s2 = c1; else s3 = c1; n++; }
if (p2) { if (n == 2u) s2 = c2; else if (n == 3u) s3 = c2; else s4 = c2; n++; }
dc7_u32 np = 0u, nc1 = 0u, nc2 = 0u, sm, co;
if (n >= 4u) {
if (n == 5u) {
if (i == 31u) { DC7_GX(2u); s2 ^= s3 ^ s4; }
else { dc7_fa1(s2, s3, s4, &sm, &co); s2 = sm; nc1 = co; np = 1u; }
} else {
if (i == 31u) { DC7_GX(2u); s1 ^= s2 ^ s3; }
else { dc7_fa1(s1, s2, s3, &sm, &co); s1 = sm; nc1 = co; np = 1u; }
}
n -= 2u;
}
if (n == 3u) {
if (i == 31u) { DC7_GX(2u); out |= (s0 ^ s1 ^ s2) << 31u; }
else { dc7_fa1(s0, s1, s2, &sm, &co); out |= sm << i; if (!np) nc1 = co; else nc2 = co; np++; }
} else if (n == 2u) {
if (i == 31u) { DC7_GX(1u); out |= (s0 ^ s1) << 31u; }
else { dc7_ha1(s0, s1, &sm, &co); out |= sm << i; if (!np) nc1 = co; else nc2 = co; np++; }
} else {
out |= s0 << i;
}
c1 = nc1; c2 = nc2; p1 = (np >= 1u); p2 = (np >= 2u);
}
return out;
}
DC7_K5_AI dc7_u32 dc7_add4_bmcmdm(dc7_u32 a, dc7_u32 b, dc7_u32 bm, dc7_u32 c, dc7_u32 cm, dc7_u32 d, dc7_u32 dm) {
dc7_u32 out = 0u, c1 = 0u, c2 = 0u, c3 = 0u, p1 = 0u, p2 = 0u, p3 = 0u;
for (dc7_u32 i = 0u; i < 32u; i++) {
dc7_u32 s0 = (a >> i) & 1u, s1 = 0u, s2 = 0u, s3 = 0u, s4 = 0u, s5 = 0u, s6 = 0u, n = 1u;
if ((bm >> i) & 1u) { dc7_u32 v = (b >> i) & 1u; s1 = v; n = 2u; }
if ((cm >> i) & 1u) { dc7_u32 v = (c >> i) & 1u; if (n == 1u) s1 = v; else s2 = v; n++; }
if ((dm >> i) & 1u) { dc7_u32 v = (d >> i) & 1u; if (n == 1u) s1 = v; else if (n == 2u) s2 = v; else s3 = v; n++; }
if (p1) { if (n == 1u) s1 = c1; else if (n == 2u) s2 = c1; else if (n == 3u) s3 = c1; else s4 = c1; n++; }
if (p2) { if (n == 2u) s2 = c2; else if (n == 3u) s3 = c2; else if (n == 4u) s4 = c2; else s5 = c2; n++; }
if (p3) { if (n == 3u) s3 = c3; else if (n == 4u) s4 = c3; else if (n == 5u) s5 = c3; else s6 = c3; n++; }
dc7_u32 np = 0u, nc1 = 0u, nc2 = 0u, nc3 = 0u, sm, co;
if (n == 7u) {
if (i == 31u) { DC7_GX(2u); s4 ^= s5 ^ s6; }
else { dc7_fa1(s4, s5, s6, &sm, &co); s4 = sm; nc1 = co; np = 1u; }
n = 5u;
}
if (n == 6u) {
if (i == 31u) { DC7_GX(2u); s3 ^= s4 ^ s5; }
else { dc7_fa1(s3, s4, s5, &sm, &co); s3 = sm; if (!np) nc1 = co; else nc2 = co; np++; }
n = 4u;
}
if (n == 5u) {
if (i == 31u) { DC7_GX(2u); s2 ^= s3 ^ s4; }
else { dc7_fa1(s2, s3, s4, &sm, &co); s2 = sm; if (!np) nc1 = co; else nc2 = co; np++; }
n = 3u;
}
if (n == 4u) {
if (i == 31u) { DC7_GX(2u); s1 ^= s2 ^ s3; }
else { dc7_fa1(s1, s2, s3, &sm, &co); s1 = sm; if (!np) nc1 = co; else if (np == 1u) nc2 = co; else nc3 = co; np++; }
n = 2u;
}
if (n == 3u) {
if (i == 31u) { DC7_GX(2u); out |= (s0 ^ s1 ^ s2) << 31u; }
else { dc7_fa1(s0, s1, s2, &sm, &co); out |= sm << i; if (!np) nc1 = co; else if (np == 1u) nc2 = co; else nc3 = co; np++; }
} else if (n == 2u) {
if (i == 31u) { DC7_GX(1u); out |= (s0 ^ s1) << 31u; }
else { dc7_ha1(s0, s1, &sm, &co); out |= sm << i; if (!np) nc1 = co; else if (np == 1u) nc2 = co; else nc3 = co; np++; }
} else {
out |= s0 << i;
}
c1 = nc1; c2 = nc2; c3 = nc3; p1 = (np >= 1u); p2 = (np >= 2u); p3 = (np >= 3u);
}
return out;
}
DC7_K5_AI dc7_u32 dc7_add_top5_c(dc7_u32 x, dc7_u32 q) {
if (q == 0u) return x;
dc7_u32 qs = q << 27u;
dc7_u32 out = x & 0x07FFFFFFu;
dc7_u32 c = 0u, started = 0u;
for (dc7_u32 i = 27u; i < 32u; i++) {
dc7_u32 xi = (x >> i) & 1u;
dc7_u32 qi = (qs >> i) & 1u;
if (!started) {
if (!qi) { out |= xi << i; }
else { out |= (xi ^ 1u) << i; c = xi; started = 1u; }
} else if (i == 31u) {
DC7_GX(1u);
out |= (xi ^ qi ^ c) << 31u;
} else if (!qi) {
dc7_u32 si, co; dc7_ha1(xi, c, &si, &co);
out |= si << i; c = co;
} else {
DC7_GA(1u); DC7_GX(1u);
out |= (xi ^ c ^ 1u) << i;
c = xi | c;
}
}
return out;
}
DC7_K5_AI dc7_u32 dc7_add4_h_wm_s1_ch(dc7_u32 h, dc7_u32 w, dc7_u32 wm, dc7_u32 s1e, dc7_u32 chv) {
dc7_u32 s0 = 0u, c0 = 0u, s1 = 0u, c1 = 0u; (void)s0;
for (dc7_u32 i = 0u; i < 32u; i++) {
dc7_u32 hi = (h >> i) & 1u, ei = (s1e >> i) & 1u, gi = (chv >> i) & 1u;
if ((wm >> i) & 1u) {
dc7_u32 wi = (w >> i) & 1u;
dc7_u32 sm, co;
if (i == 31u) { DC7_GX(2u); sm = hi ^ ei ^ gi; co = 0u; }
else { dc7_fa1(hi, ei, gi, &sm, &co); }
s0 |= sm << i; if (i < 31u) { c0 |= co << (i + 1u); }
if (i == 0u) {
dc7_u32 sm2, co2; dc7_ha1(sm, wi, &sm2, &co2);
s1 |= sm2 << i; c1 |= co2 << 1u;
} else if (i == 31u) {
DC7_GX(2u); s1 |= (sm ^ wi ^ ((c0 >> 31u) & 1u)) << 31u;
} else {
dc7_u32 sm2, co2; dc7_fa1(sm, wi, (c0 >> i) & 1u, &sm2, &co2);
s1 |= sm2 << i; c1 |= co2 << (i + 1u);
}
} else {
dc7_u32 sm, co;
if (i == 31u) { DC7_GX(2u); sm = hi ^ ei ^ gi; co = 0u; }
else { dc7_fa1(hi, ei, gi, &sm, &co); }
s0 |= sm << i; if (i < 31u) { c0 |= co << (i + 1u); }
if (i == 0u) {
s1 |= sm << i;
} else if (i == 31u) {
DC7_GX(1u); s1 |= (sm ^ ((c0 >> 31u) & 1u)) << 31u;
} else {
dc7_u32 sm2, co2; dc7_ha1(sm, (c0 >> i) & 1u, &sm2, &co2);
s1 |= sm2 << i; c1 |= co2 << (i + 1u);
}
}
}
return dc7_add32_lsb0(s1, c1);
}
#define DC7_M5_W17   0x003e7f00u
#define DC7_M5_W19   0xffe00f80u
#define DC7_M5_W21   0x07cfffffu
#define DC7_M5_W23   0xff8ff000u
#define DC7_M5_W24   0x007cfe00u
#define DC7_M5_S1W24 0xffc01f00u
#define DC7_M5_S0W15 0x1ff03e00u
typedef struct {
dc7_u32 w17, w19, w21, w23, w25;
dc7_u32 s1w24, s1w25, s0w15, s0w17, s0w19, s0w21, s0w23, s0w24, s0w25;
} dc7_k5_lin_t;
typedef struct {
dc7_u32 a15, b15, c15, e15, f15, g15;
dc7_u32 a16_b0, e16_b0, c26, c27, c28, c29;
dc7_u32 c_r16, c_r17, c_r18, ef15_x, ab15_x;
} dc7_k5_bh_t;
typedef struct {
dc7_u32 w15_0, a16_0, e16_0, xab16_lo, xef16_lo;
dc7_u32 c_r17_h, c_r18_h, c_r19_h, c_r22_h;
dc7_u32 c26_h, c27, c28_h, c29_h, c30_h, c31_h;
dc7_k5_lin_t lin0;
} dc7_k5_sh_t;
typedef struct {
dc7_u32 e16_top, a16_top, S1v, S0v, e17, a17;
} dc7_k5_r16_st_t;
typedef struct {
dc7_u32 a, b, c, e, f, g, h;
dc7_u32 w39, w34, w26, w25;
dc7_u32 w15, nb42, xp;
} dc7_k5_out_t;
DC7_K5_AI void dc7_k5_init_b0(
dc7_u32 c0, dc7_u32 c1, dc7_u32 c2, dc7_u32 c3,
dc7_u32 *w0, dc7_u32 *w1, dc7_u32 *w2, dc7_u32 *w3, dc7_u32 *w4, dc7_u32 *w5, dc7_u32 *w6, dc7_u32 *w7,
dc7_u32 *w8, dc7_u32 *w9, dc7_u32 *w10, dc7_u32 *w11, dc7_u32 *w12, dc7_u32 *w13, dc7_u32 *w14, dc7_u32 *w15) {
*w14 = 0u; *w15 = 0u;
*w13 = c2; *w12 = c1; *w11 = c0; *w10 = 0u;
*w9  = (c3 & 3u) << 30u;
*w8  = 0u - dc7_s0(*w9);
*w7  = 0u - dc7_s0(*w8);
*w6  = 0u - dc7_s0(*w7);
*w5  = 0u - dc7_s0(*w6);
*w4  = 0u - (*w13 + dc7_s0(*w5));
*w3  = 0u - (*w12 + dc7_s0(*w4));
*w2  = 0u - (*w11 + dc7_s0(*w3));
*w1  = 0u - dc7_s0(*w2);
*w0  = 0u - (*w9 + dc7_s0(*w1));
}
DC7_K5_AI void dc7_k5_lin_from_w15lo(dc7_u32 w15_lo, dc7_k5_lin_t *o) {
dc7_u32 w17 = dc7_s1(w15_lo), w19 = dc7_s1(w17), w21 = dc7_s1(w19), w23 = dc7_s1(w21);
dc7_u32 w24 = w17 << 1u, w25 = dc7_s1(w23);
o->w17 = w17; o->w19 = w19; o->w21 = w21; o->w23 = w23; o->w25 = w25;
o->s1w24 = dc7_s1(w24); o->s1w25 = dc7_s1(w25);
o->s0w15 = dc7_s0(w15_lo); o->s0w17 = dc7_s0(w17); o->s0w19 = dc7_s0(w19);
o->s0w21 = dc7_s0(w21); o->s0w23 = dc7_s0(w23); o->s0w24 = dc7_s0(w24); o->s0w25 = dc7_s0(w25);
}
DC7_K5_AI void dc7_k5_hoist_sh(const dc7_k5_bh_t *bh, dc7_u32 w15_lo, const dc7_k5_lin_t *l0, dc7_k5_sh_t *sh) {
sh->w15_0 = w15_lo;
sh->a16_0 = dc7_add32(bh->a16_b0, w15_lo);
sh->e16_0 = dc7_add32(bh->e16_b0, w15_lo);
DC7_GX(54u);
sh->xab16_lo = (sh->a16_0 ^ bh->a15) & 0x07FFFFFFu;
sh->xef16_lo = (sh->e16_0 ^ bh->e15) & 0x07FFFFFFu;
sh->c_r17_h = dc7_add2_bm(bh->c_r17, l0->w17, ~DC7_M5_W17);
sh->c_r18_h = bh->c_r18;
sh->c_r19_h = dc7_add3_bmcm(sh->e16_0, l0->w19, ~DC7_M5_W19, 0x240ca1ccu, 0x240ca1ccu);
sh->c_r22_h = dc7_add2_bm(w15_lo, 0x5cb0a9dcu, 0x5cb0a9dcu);
sh->c26_h   = dc7_add3_bmcm(bh->c26, l0->s1w24, ~DC7_M5_S1W24, l0->w19, ~DC7_M5_W19);
sh->c27     = bh->c27;
sh->c28_h   = dc7_add2_bm(bh->c28, l0->w21, ~DC7_M5_W21);
sh->c29_h   = dc7_add32(bh->c29, w15_lo);
sh->c30_h   = dc7_add2_bm(l0->w23 & ~DC7_M5_W23, l0->s0w15, ~DC7_M5_S0W15);
sh->c31_h   = dc7_add2_bm(w15_lo, l0->w17 << 1u, ~DC7_M5_W24);
sh->lin0    = *l0;
}
DC7_K5_AI void dc7_k5_flip_b27(dc7_k5_lin_t *o) {
o->w17 ^= 0x00020500u;
o->w19 ^= 0x42200080u;
o->w21 ^= 0x0040a154u;
o->w23 ^= 0x44809000u;
o->w25 ^= 0x5a110af4u;
o->s1w24 ^= 0x84400100u;
o->s1w25 ^= 0xa4322208u;
o->s0w15 ^= 0x01100200u;
o->s0w17 ^= 0x814044aau;
o->s0w19 ^= 0x08e05099u;
o->s0w21 ^= 0x805d9578u;
o->s0w23 ^= 0x2c190200u;
o->s0w24 ^= 0x02808955u;
o->s0w25 ^= 0xa14b15cfu;
}
DC7_K5_AI void dc7_k5_flip_b28(dc7_k5_lin_t *o) {
o->w17 ^= 0x00040a00u;
o->w19 ^= 0x84400100u;
o->w21 ^= 0x008142a8u;
o->w23 ^= 0x89012000u;
o->w25 ^= 0xb42215e8u;
o->s1w24 ^= 0x08800200u;
o->s1w25 ^= 0x48644410u;
o->s0w15 ^= 0x02200400u;
o->s0w17 ^= 0x02808955u;
o->s0w19 ^= 0x11c0a132u;
o->s0w21 ^= 0x00bb2af0u;
o->s0w23 ^= 0x58320400u;
o->s0w24 ^= 0x050112aau;
o->s0w25 ^= 0x42962b9eu;
}
DC7_K5_AI void dc7_k5_flip_b29(dc7_k5_lin_t *o) {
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
o->s0w24 ^= 0x0a022554u;
o->s0w25 ^= 0xced3c7edu;
}
DC7_K5_AI void dc7_k5_flip_b30(dc7_k5_lin_t *o) {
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
o->s0w24 ^= 0x14044aa8u;
o->s0w25 ^= 0xc5a59edfu;
}
DC7_K5_AI void dc7_k5_flip_b31(dc7_k5_lin_t *o) {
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
o->s0w24 ^= 0x28089550u;
o->s0w25 ^= 0x8343a8efu;
}
DC7_K5_AI void dc7_sflip_gap(dc7_u32 base, dc7_u32 *out, dc7_u32 *p, dc7_u32 s, dc7_u32 lo, dc7_u32 hi) {
dc7_u32 pv = *p, ov = *out;
for (dc7_u32 i = lo; i < hi; i++) {
DC7_GA(1u); DC7_GX(2u);
dc7_u32 bi = (base >> i) & 1u;
ov |= (bi ^ pv) << i;
pv = pv & (bi ^ s);
}
*out = ov; *p = pv;
}
DC7_K5_AI void dc7_sflip_hit(dc7_u32 base, dc7_u32 *out, dc7_u32 *p, dc7_u32 *s, dc7_u32 s2, dc7_u32 i) {
DC7_GA(1u); DC7_GX(4u);
dc7_u32 bi = (base >> i) & 1u, pv = *p, sv = *s;
dc7_u32 bp = bi ^ pv, bs2 = bi ^ s2, eq = (sv ^ s2) ^ 1u;
*out |= (bp ^ 1u) << i;
*p = bs2 ^ (pv & (eq ^ bs2));
*s = s2;
}
DC7_K5_AI void dc7_sone_d(dc7_u32 bi, dc7_u32 *out_b, dc7_u32 *p, dc7_u32 *s, dc7_u32 *pnz, dc7_u32 dp, dc7_u32 ds, dc7_u32 is_msb) {
if (!(*pnz)) {
DC7_GX(1u);
*out_b = bi ^ dp;
if (!is_msb) { DC7_GA(1u); DC7_GX(1u); *p = dp & (bi ^ ds); *s = ds; *pnz = 1u; }
} else {
dc7_u32 pv = *p, sv = *s;
DC7_GX(2u);
*out_b = bi ^ pv ^ dp;
if (!is_msb) {
DC7_GA(3u); DC7_GX(6u);
dc7_u32 ts = bi ^ sv, td = bi ^ ds, np0 = pv & ts;
*p = np0 ^ (dp & (pv ^ td));
*s = sv ^ (dp & (sv ^ ds));
}
}
}
DC7_K5_AI void dc7_k5_r16_b31(const dc7_k5_r16_st_t *st, dc7_u32 ef31, dc7_u32 ab31, dc7_u32 *e17_o, dc7_u32 *a17_o) {
dc7_u32 s1_6 = (st->S1v >> 6u) & 1u, s1_20 = (st->S1v >> 20u) & 1u, s1_25 = (st->S1v >> 25u) & 1u;
dc7_u32 s0_9 = (st->S0v >> 9u) & 1u, s0_18 = (st->S0v >> 18u) & 1u, s0_29 = (st->S0v >> 29u) & 1u;
dc7_u32 eb = st->e17, eo = eb & 0x3Fu, p, s;
{ dc7_u32 b6 = (eb >> 6u) & 1u; DC7_GX(1u); eo |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
dc7_sflip_gap(eb, &eo, &p, s, 7u, 20u);
dc7_sflip_hit(eb, &eo, &p, &s, s1_20, 20u);
dc7_sflip_gap(eb, &eo, &p, s, 21u, 25u);
dc7_sflip_hit(eb, &eo, &p, &s, s1_25, 25u);
dc7_sflip_gap(eb, &eo, &p, s, 26u, 31u);
DC7_GX(2u); eo |= (((eb >> 31u) & 1u) ^ p ^ ef31) << 31u;
dc7_u32 ab = st->a17, ao = ab & 0x3Fu;
{ dc7_u32 b6 = (ab >> 6u) & 1u; DC7_GX(1u); ao |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
dc7_sflip_gap(ab, &ao, &p, s, 7u, 9u);
dc7_sflip_hit(ab, &ao, &p, &s, s0_9, 9u);
dc7_sflip_gap(ab, &ao, &p, s, 10u, 18u);
dc7_sflip_hit(ab, &ao, &p, &s, s0_18, 18u);
dc7_sflip_gap(ab, &ao, &p, s, 19u, 20u);
dc7_sflip_hit(ab, &ao, &p, &s, s1_20, 20u);
dc7_sflip_gap(ab, &ao, &p, s, 21u, 25u);
dc7_sflip_hit(ab, &ao, &p, &s, s1_25, 25u);
dc7_sflip_gap(ab, &ao, &p, s, 26u, 29u);
dc7_sflip_hit(ab, &ao, &p, &s, s0_29, 29u);
dc7_sflip_gap(ab, &ao, &p, s, 30u, 31u);
DC7_GX(3u); ao |= (((ab >> 31u) & 1u) ^ p ^ ef31 ^ ab31) << 31u;
*e17_o = eo; *a17_o = ao;
}
DC7_K5_AI void dc7_k5_r16_bit(
const dc7_k5_r16_st_t *st, dc7_u32 f15, dc7_u32 ef15_x, dc7_u32 ab15_x,
dc7_u32 bit_idx, dc7_k5_r16_st_t *out, dc7_u32 *e17_o, dc7_u32 *a17_o) {
if (bit_idx == 31u) {
dc7_u32 ef31 = (ef15_x >> 31u) & 1u, ab31 = (ab15_x >> 31u) & 1u;
dc7_u32 eo, ao;
dc7_k5_r16_b31(st, ef31, ab31, &eo, &ao);
out->e16_top = st->e16_top ^ 0x80000000u; out->a16_top = st->a16_top ^ 0x80000000u;
out->S1v = st->S1v ^ ((1u<<6u)|(1u<<20u)|(1u<<25u));
out->S0v = st->S0v ^ ((1u<<9u)|(1u<<18u)|(1u<<29u));
out->e17 = eo; out->a17 = ao;
*e17_o = eo; *a17_o = ao;
return;
}
dc7_u32 de = 0u, da = 0u, e16_1 = st->e16_top, a16_1 = st->a16_top;
dc7_u32 ce = 1u, ca = 1u;
for (dc7_u32 i = bit_idx; i < 32u; i++) {
de |= ce << i; da |= ca << i;
if (i == bit_idx) { e16_1 ^= 1u << i; a16_1 ^= 1u << i; }
else { DC7_GX(2u); e16_1 ^= ce << i; a16_1 ^= ca << i; }
if (i < 31u) {
if (i == bit_idx) { ce = (st->e16_top >> i) & 1u; ca = (st->a16_top >> i) & 1u; }
else { DC7_GA(2u); ce &= (st->e16_top >> i) & 1u; ca &= (st->a16_top >> i) & 1u; }
}
}
dc7_u32 dS1 = dc7_rr(de, 6u) ^ dc7_rr(de, 11u) ^ dc7_rr(de, 25u);
dc7_u32 dS0 = dc7_rr(da, 2u) ^ dc7_rr(da, 13u) ^ dc7_rr(da, 22u);
dc7_u32 me = 0u, ma = 0u;
for (dc7_u32 i = bit_idx; i < 32u; i++) {
me |= (1u << ((i + 26u) & 31u)) | (1u << ((i + 21u) & 31u)) | (1u << ((i + 7u) & 31u));
ma |= (1u << ((i + 30u) & 31u)) | (1u << ((i + 19u) & 31u)) | (1u << ((i + 10u) & 31u));
}
for (dc7_u32 i = 0u; i < 32u; i++) {
dc7_u32 c1 = ((de >> ((i + 6u) & 31u)) & 1u) + ((de >> ((i + 11u) & 31u)) & 1u) + ((de >> ((i + 25u) & 31u)) & 1u);
if ((me >> i) & 1u) { DC7_GX(1u); }
dc7_u32 c0 = ((da >> ((i + 2u) & 31u)) & 1u) + ((da >> ((i + 13u) & 31u)) & 1u) + ((da >> ((i + 22u) & 31u)) & 1u);
if ((ma >> i) & 1u) { DC7_GX(1u); }
(void)c1; (void)c0;
}
DC7_GX(6u * (32u - bit_idx));
out->e16_top = e16_1; out->a16_top = a16_1;
out->S1v = st->S1v ^ dS1; out->S0v = st->S0v ^ dS0;
dc7_u32 eo = st->e17, pe = 0u, se = 0u, pze = 0u;
for (dc7_u32 i = 0u; i < 32u; i++) {
dc7_u32 bi = (st->e17 >> i) & 1u, ob = bi;
if (i >= bit_idx) {
DC7_GA(2u); DC7_GX(1u);
dc7_u32 dp = ((de >> i) & 1u) & ((ef15_x >> i) & 1u);
dc7_u32 ch0 = ((f15 >> i) & 1u) ^ (((st->e16_top >> i) & 1u) & ((ef15_x >> i) & 1u));
dc7_sone_d(bi, &ob, &pe, &se, &pze, dp, ch0, (i == 31u));
} else if ((me >> i) & 1u) {
dc7_sone_d(bi, &ob, &pe, &se, &pze, (dS1 >> i) & 1u, (st->S1v >> i) & 1u, 0u);
} else if (pze) {
DC7_GA(1u); DC7_GX(2u);
ob = bi ^ pe; pe &= (bi ^ se);
}
eo = (eo & ~(1u << i)) | (ob << i);
}
dc7_u32 ao = st->a17, pa = 0u, sa = 0u, pza = 0u;
if (bit_idx == 30u) {
for (dc7_u32 i = 0u; i < 30u; i++) {
dc7_u32 bi = (st->a17 >> i) & 1u, ob = bi;
if ((me >> i) & 1u)      dc7_sone_d(bi, &ob, &pa, &sa, &pza, (dS1 >> i) & 1u, (st->S1v >> i) & 1u, 0u);
else if ((ma >> i) & 1u) dc7_sone_d(bi, &ob, &pa, &sa, &pza, (dS0 >> i) & 1u, (st->S0v >> i) & 1u, 0u);
else if (pza) { DC7_GA(1u); DC7_GX(2u); ob = bi ^ pa; pa &= (bi ^ sa); }
ao = (ao & ~(1u << i)) | (ob << i);
}
DC7_GA(6u); DC7_GX(5u);
dc7_u32 dp1_30 = ((de >> 30u) & 1u) & ((ef15_x >> 30u) & 1u);
dc7_u32 ch0_30 = ((f15 >> 30u) & 1u) ^ (((st->e16_top >> 30u) & 1u) & ((ef15_x >> 30u) & 1u));
dc7_u32 dp1_31 = ((de >> 31u) & 1u) & ((ef15_x >> 31u) & 1u);
dc7_u32 dp2_30 = ((da >> 30u) & 1u) & ((ab15_x >> 30u) & 1u);
dc7_u32 mj0_30 = ((st->a16_top >> 30u) & 1u) & ((ab15_x >> 30u) & 1u);
dc7_u32 dp2_31 = ((da >> 31u) & 1u) & ((ab15_x >> 31u) & 1u);
dc7_u32 t30, t31, a30, p2 = 0u, s2 = 0u, pz2 = 0u;
dc7_sone_d((st->a17 >> 30u) & 1u, &t30, &pa, &sa, &pza, dp1_30, ch0_30, 0u);
t31 = ((st->a17 >> 31u) & 1u) ^ pa ^ dp1_31;
dc7_sone_d(t30, &a30, &p2, &s2, &pz2, dp2_30, mj0_30, 0u);
dc7_u32 a31 = t31 ^ p2 ^ dp2_31;
ao = (ao & 0x3FFFFFFFu) | (a30 << 30u) | (a31 << 31u);
} else {
for (dc7_u32 i = 0u; i < 32u; i++) {
dc7_u32 bi = (ao >> i) & 1u, ob = bi;
if (i >= bit_idx) {
DC7_GA(2u); DC7_GX(1u);
dc7_u32 dp = ((de >> i) & 1u) & ((ef15_x >> i) & 1u);
dc7_u32 ch0 = ((f15 >> i) & 1u) ^ (((st->e16_top >> i) & 1u) & ((ef15_x >> i) & 1u));
dc7_sone_d(bi, &ob, &pa, &sa, &pza, dp, ch0, (i == 31u));
} else if ((me >> i) & 1u) {
dc7_sone_d(bi, &ob, &pa, &sa, &pza, (dS1 >> i) & 1u, (st->S1v >> i) & 1u, 0u);
} else if (pza) {
DC7_GA(1u); DC7_GX(2u); ob = bi ^ pa; pa &= (bi ^ sa);
}
ao = (ao & ~(1u << i)) | (ob << i);
}
dc7_u32 p2 = 0u, s2 = 0u, pz2 = 0u;
for (dc7_u32 i = 0u; i < 32u; i++) {
dc7_u32 bi = (ao >> i) & 1u, ob = bi;
if ((ma >> i) & 1u) dc7_sone_d(bi, &ob, &p2, &s2, &pz2, (dS0 >> i) & 1u, (st->S0v >> i) & 1u, (i == 31u));
else if (pz2) { ob = bi ^ p2; DC7_GX(1u); if (i < 31u) { DC7_GA(1u); DC7_GX(1u); p2 &= (bi ^ s2); } }
ao = (ao & ~(1u << i)) | (ob << i);
}
dc7_u32 p3 = 0u, s3 = 0u, pz3 = 0u;
for (dc7_u32 i = bit_idx; i < 32u; i++) {
DC7_GA(2u);
dc7_u32 bi = (ao >> i) & 1u, ob = bi;
dc7_u32 dp = ((da >> i) & 1u) & ((ab15_x >> i) & 1u);
dc7_u32 mj0 = ((st->a16_top >> i) & 1u) & ((ab15_x >> i) & 1u);
dc7_sone_d(bi, &ob, &p3, &s3, &pz3, dp, mj0, (i == 31u));
ao = (ao & ~(1u << i)) | (ob << i);
}
}
out->e17 = eo; out->a17 = ao;
*e17_o = eo; *a17_o = ao;
}
DC7_K5_AI void dc7_k5_w25_c25b2(
const dc7_k5_lin_t *lq, dc7_u32 c3_2b, dc7_u32 *w25_o, dc7_u32 *s1w25_o, dc7_u32 *s0w25_o) {
dc7_u32 k0 = c3_2b & 1u, k1 = (c3_2b >> 1u) & 1u;
dc7_u32 d30 = k0;
dc7_u32 d31 = k1 ^ (((lq->w25 >> 30u) & 1u) & k0);
dc7_u32 m30_1 = 0x00102800u, m31_1 = 0x00205000u;
dc7_u32 m30_0 = 0x08801000u, m31_0 = 0x11002000u;
DC7_GA(1u); DC7_GX(15u);
*w25_o   = lq->w25 ^ (d30 << 30u) ^ (d31 << 31u);
*s1w25_o = lq->s1w25 ^ (d30 ? m30_1 : 0u) ^ (d31 ? m31_1 : 0u);
*s0w25_o = lq->s0w25 ^ (d30 ? m30_0 : 0u) ^ (d31 ? m31_0 : 0u);
}
#define DC7_RND_H_K(kv) do { \
dc7_u32 _t1 = dc7_add3_k(h, dc7_S1(e), dc7_ch(e, f, g), (kv)); \
dc7_u32 _xn, _mj = dc7_maj_x(a, b, xab, &_xn); xab = _xn; \
dc7_u32 _na = dc7_add3v(_t1, dc7_S0(a), _mj); \
h = g; g = f; f = e; e = dc7_add32(d, _t1); d = c; c = b; b = a; a = _na; \
} while (0)
#define DC7_RND_K(wk, kv) do { \
dc7_u32 _t1 = dc7_add4_k(h, (wk), dc7_S1(e), dc7_ch(e, f, g), (kv)); \
dc7_u32 _xn, _mj = dc7_maj_x(a, b, xab, &_xn); xab = _xn; \
dc7_u32 _na = dc7_add3v(_t1, dc7_S0(a), _mj); \
h = g; g = f; f = e; e = dc7_add32(d, _t1); d = c; c = b; b = a; a = _na; \
} while (0)
#define DC7_RND_K_A0Z(wk, kv) do { \
dc7_u32 _t1 = dc7_add4_k_a0z((wk), h, dc7_S1(e), dc7_ch(e, f, g), (kv)); \
dc7_u32 _xn, _mj = dc7_maj_x(a, b, xab, &_xn); xab = _xn; \
dc7_u32 _na = dc7_add3v(_t1, dc7_S0(a), _mj); \
h = g; g = f; f = e; e = dc7_add32(d, _t1); d = c; c = b; b = a; a = _na; \
} while (0)
#define DC7_RND_NOK(w_expr) do { \
dc7_u32 _t1 = dc7_add3v((w_expr), dc7_S1(e), dc7_ch(e, f, g)); \
dc7_u32 _xn, _mj = dc7_maj_x(a, b, xab, &_xn); xab = _xn; \
dc7_u32 _na = dc7_add3v(_t1, dc7_S0(a), _mj); \
h = g; g = f; f = e; e = dc7_add32(d, _t1); d = c; c = b; b = a; a = _na; \
} while (0)
#define DC7_RND_W_H(h_expr, w_expr) do { \
dc7_u32 _t1 = dc7_add4v((h_expr), (w_expr), dc7_S1(e), dc7_ch(e, f, g)); \
dc7_u32 _xn, _mj = dc7_maj_x(a, b, xab, &_xn); xab = _xn; \
dc7_u32 _na = dc7_add3v(_t1, dc7_S0(a), _mj); \
h = g; g = f; f = e; e = dc7_add32(d, _t1); d = c; c = b; b = a; a = _na; \
} while (0)
#define DC7_RND_W_HM(h_expr, w_expr, wm) do { \
dc7_u32 _t1 = dc7_add4_h_wm_s1_ch((h_expr), (w_expr), (wm), dc7_S1(e), dc7_ch(e, f, g)); \
dc7_u32 _xn, _mj = dc7_maj_x(a, b, xab, &_xn); xab = _xn; \
dc7_u32 _na = dc7_add3v(_t1, dc7_S0(a), _mj); \
h = g; g = f; f = e; e = dc7_add32(d, _t1); d = c; c = b; b = a; a = _na; \
} while (0)
static __attribute__((noinline)) void dc7_k5_eval_lane_from_r16(
const dc7_k5_bh_t *bh, const dc7_k5_sh_t *sh, const dc7_k5_lin_t *lq,
dc7_u32 q_const, dc7_u32 c3_2b, dc7_u32 a16, dc7_u32 e16, dc7_u32 a17, dc7_u32 e17,
dc7_k5_out_t *out) {
dc7_u32 q_sh = q_const << 27u;
DC7_GX(10u);
dc7_u32 xab   = sh->xab16_lo | ((a16 ^ bh->a15) & 0xF8000000u);
dc7_u32 xef16 = sh->xef16_lo | ((e16 ^ bh->e15) & 0xF8000000u);
dc7_u32 a = a17, b = a16, c = bh->a15, d = bh->b15;
dc7_u32 e = e17, f = e16, g = bh->e15, h = bh->f15;
dc7_u32 w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23;
dc7_u32 w24 = w17 << 1u, w25, s1w25, s0w25;
dc7_k5_w25_c25b2(lq, c3_2b, &w25, &s1w25, &s0w25);
{
dc7_u32 _t1 = dc7_add4_h_wm_s1_ch(sh->c_r17_h, w17, DC7_M5_W17, dc7_S1(e), dc7_chx(e, g, xef16));
dc7_u32 _xn, _mj = dc7_maj_x(a, b, xab, &_xn); xab = _xn;
dc7_u32 _na = dc7_add3v(_t1, dc7_S0(a), _mj);
h = g; g = f; f = e; e = dc7_add32(d, _t1); d = c; c = b; b = a; a = _na;
}
DC7_RND_NOK(sh->c_r18_h);
DC7_RND_W_HM(dc7_add_top5_c(sh->c_r19_h, q_const), w19, DC7_M5_W19);
DC7_RND_H_K(0x2de92c6fu);
DC7_RND_K(w21, 0x4a7484aau);
DC7_RND_W_H(h, dc7_add_top5_c(sh->c_r22_h, q_const));
DC7_RND_K(w23, 0x76f988dau);
DC7_RND_K_A0Z(w24, 0x983e5152u);
DC7_RND_K(w25, 0xa831c66du);
dc7_u32 w26 = dc7_add3_bmcm(sh->c26_h, lq->s1w24, DC7_M5_S1W24, w19, DC7_M5_W19);
DC7_RND_K(w26, 0xb00327c8u);
dc7_u32 w27 = dc7_add32(s1w25, sh->c27);
DC7_RND_K(w27, 0xbf597fc7u);
dc7_u32 w28 = dc7_add3_bmcm(dc7_s1(w26), sh->c28_h, 0xFFFFFFFFu, w21, DC7_M5_W21);
DC7_RND_K(w28, 0xc6e00bf3u);
dc7_u32 w29 = dc7_add32(dc7_s1(w27), dc7_add_top5_c(sh->c29_h, q_const));
DC7_RND_K(w29, 0xd5a79147u);
dc7_u32 w30 = dc7_add4_bmcmdm(dc7_s1(w28), sh->c30_h, 0xFFFFFFFFu, w23, DC7_M5_W23, lq->s0w15, DC7_M5_S0W15);
DC7_RND_K(w30, 0x06ca6351u);
dc7_u32 w31 = dc7_add3_bmcm(dc7_s1(w29), sh->c31_h, 0xFFFFFFFFu, (w24 & DC7_M5_W24) | q_sh, DC7_M5_W24 | (q_const << 27u));
DC7_RND_K(w31, 0x14292967u);
dc7_u32 w32 = dc7_add3v(dc7_s1(w30), w25, lq->s0w17);
DC7_RND_K(w32, 0x27b70a85u);
dc7_u32 w33 = dc7_add3v(dc7_s1(w31), w26, w17);
DC7_RND_K(w33, 0x2e1b2138u);
dc7_u32 w34 = dc7_add3v(dc7_s1(w32), w27, lq->s0w19);
DC7_RND_K(w34, 0x4d2c6dfcu);
dc7_u32 w35 = dc7_add3v(dc7_s1(w33), w28, w19);
DC7_RND_K(w35, 0x53380d13u);
dc7_u32 w36 = dc7_add3v(dc7_s1(w34), w29, lq->s0w21);
DC7_RND_K(w36, 0x650a7354u);
dc7_u32 w37 = dc7_add4v(dc7_s1(w35), w30, lq->s0w15, w21);
DC7_RND_K(w37, 0x766a0abbu);
dc7_u32 w38 = dc7_add4v(dc7_s1(w36), w31, lq->s0w23, sh->w15_0 | q_sh);
DC7_RND_K(w38, 0x81c2c92eu);
dc7_u32 w39 = dc7_add4v(dc7_s1(w37), w32, lq->s0w24, w23);
DC7_RND_K(w39, 0x92722c85u);
{
dc7_u32 s0, c0, s1, c1, s2, c2, s3, c3, s4, c4, s5, c5;
dc7_csa_k32(h, dc7_s1(w38), 0xa2bfe8a1u, &s0, &c0);
dc7_csa32_c0z(w33, s0w25, w24, &s1, &c1);
dc7_csa32_c0z(dc7_S1(e), dc7_ch(e, f, g), c0, &s2, &c2);
dc7_csa32_c0z(s0, s1, c1, &s3, &c3);
dc7_csa32_c0z(s2, c2, c3, &s4, &c4);
dc7_csa32_c0z(s3, s4, c4, &s5, &c5);
dc7_u32 _t1 = dc7_add32_lsb0(s5, c5);
dc7_u32 _xn, _mj = dc7_maj_x(a, b, xab, &_xn); xab = _xn;
dc7_u32 _na = dc7_add3v(_t1, dc7_S0(a), _mj);
h = g; g = f; f = e; e = dc7_add32(d, _t1); d = c; c = b; b = a; a = _na;
}
out->a = a; out->b = b; out->c = c; out->e = e; out->f = f; out->g = g; out->h = h;
out->w39 = w39; out->w34 = w34; out->w26 = w26; out->w25 = w25;
out->w15 = sh->w15_0 | q_sh; out->nb42 = ~a; out->xp = xab;
}
#define DC7_K5_DECL_ST0 dc7_k5_r16_st_t st0_0,st0_1,st0_2,st0_3,st0_4,st0_5,st0_6,st0_7,st0_8,st0_9,st0_10,st0_11,st0_12,st0_13,st0_14,st0_15
#define DC7_K5_EVAL_32LANES(bh_ptr, sh_ptr, c3_2b, out_var, cb_stmt) do { \
const dc7_k5_bh_t *_bh = (bh_ptr); \
const dc7_k5_sh_t *_sh = (sh_ptr); \
DC7_GA(32u); dc7_u32 _ab15 = _bh->a15 & _bh->b15; \
dc7_u32 _cr16p = dc7_add32(_bh->c_r16, _ab15), _dr16p = dc7_sub32(_bh->c15, _ab15); \
dc7_u32 _ef31 = (_bh->ef15_x >> 31u) & 1u, _ab31 = (_bh->ab15_x >> 31u) & 1u; \
dc7_k5_r16_st_t _st0, _st1, _st2, _st3, _st4, _st5, _st6, _st7; \
dc7_k5_r16_st_t _st8, _st9, _st10, _st11, _st12, _st13, _st14, _st15; \
dc7_u32 _e17_0,_e17_1,_e17_2,_e17_3,_e17_4,_e17_5,_e17_6,_e17_7,_e17_8,_e17_9,_e17_10,_e17_11,_e17_12,_e17_13,_e17_14,_e17_15; \
dc7_u32 _e17_16,_e17_17,_e17_18,_e17_19,_e17_20,_e17_21,_e17_22,_e17_23,_e17_24,_e17_25,_e17_26,_e17_27,_e17_28,_e17_29,_e17_30,_e17_31; \
dc7_u32 _a17_0,_a17_1,_a17_2,_a17_3,_a17_4,_a17_5,_a17_6,_a17_7,_a17_8,_a17_9,_a17_10,_a17_11,_a17_12,_a17_13,_a17_14,_a17_15; \
dc7_u32 _a17_16,_a17_17,_a17_18,_a17_19,_a17_20,_a17_21,_a17_22,_a17_23,_a17_24,_a17_25,_a17_26,_a17_27,_a17_28,_a17_29,_a17_30,_a17_31; \
dc7_u32 _a16_0,_a16_1,_a16_2,_a16_3,_a16_4,_a16_5,_a16_6,_a16_7,_a16_8,_a16_9,_a16_10,_a16_11,_a16_12,_a16_13,_a16_14,_a16_15; \
dc7_u32 _a16_16,_a16_17,_a16_18,_a16_19,_a16_20,_a16_21,_a16_22,_a16_23,_a16_24,_a16_25,_a16_26,_a16_27,_a16_28,_a16_29,_a16_30,_a16_31; \
dc7_u32 _e16_0,_e16_1,_e16_2,_e16_3,_e16_4,_e16_5,_e16_6,_e16_7,_e16_8,_e16_9,_e16_10,_e16_11,_e16_12,_e16_13,_e16_14,_e16_15; \
dc7_u32 _e16_16,_e16_17,_e16_18,_e16_19,_e16_20,_e16_21,_e16_22,_e16_23,_e16_24,_e16_25,_e16_26,_e16_27,_e16_28,_e16_29,_e16_30,_e16_31; \
_a16_0 = _sh->a16_0; _e16_0 = _sh->e16_0; \
{ dc7_u32 _s1 = dc7_S1(_e16_0), _s0 = dc7_S0(_a16_0); \
DC7_GA(64u); DC7_GX(32u); \
dc7_u32 _t1 = dc7_add3v(_cr16p, _s1, _bh->f15 ^ (_e16_0 & _bh->ef15_x)); \
_e17_0 = dc7_add32(_dr16p, _t1); _a17_0 = dc7_add3v(_t1, _s0, _a16_0 & _bh->ab15_x); \
_st0.e16_top = _e16_0; _st0.a16_top = _a16_0; _st0.S1v = _s1; _st0.S0v = _s0; _st0.e17 = _e17_0; _st0.a17 = _a17_0; } \
dc7_k5_r16_bit(&_st0, _bh->f15, _bh->ef15_x, _bh->ab15_x, 27u, &_st1, &_e17_1, &_a17_1); _e16_1 = _st1.e16_top; _a16_1 = _st1.a16_top; \
dc7_k5_r16_bit(&_st0, _bh->f15, _bh->ef15_x, _bh->ab15_x, 28u, &_st2, &_e17_2, &_a17_2); _e16_2 = _st2.e16_top; _a16_2 = _st2.a16_top; \
dc7_k5_r16_bit(&_st1, _bh->f15, _bh->ef15_x, _bh->ab15_x, 28u, &_st3, &_e17_3, &_a17_3); _e16_3 = _st3.e16_top; _a16_3 = _st3.a16_top; \
dc7_k5_r16_bit(&_st0, _bh->f15, _bh->ef15_x, _bh->ab15_x, 29u, &_st4, &_e17_4, &_a17_4); _e16_4 = _st4.e16_top; _a16_4 = _st4.a16_top; \
dc7_k5_r16_bit(&_st1, _bh->f15, _bh->ef15_x, _bh->ab15_x, 29u, &_st5, &_e17_5, &_a17_5); _e16_5 = _st5.e16_top; _a16_5 = _st5.a16_top; \
dc7_k5_r16_bit(&_st2, _bh->f15, _bh->ef15_x, _bh->ab15_x, 29u, &_st6, &_e17_6, &_a17_6); _e16_6 = _st6.e16_top; _a16_6 = _st6.a16_top; \
dc7_k5_r16_bit(&_st3, _bh->f15, _bh->ef15_x, _bh->ab15_x, 29u, &_st7, &_e17_7, &_a17_7); _e16_7 = _st7.e16_top; _a16_7 = _st7.a16_top; \
dc7_k5_r16_bit(&_st0, _bh->f15, _bh->ef15_x, _bh->ab15_x, 30u, &_st8, &_e17_8, &_a17_8); _e16_8 = _st8.e16_top; _a16_8 = _st8.a16_top; \
dc7_k5_r16_bit(&_st1, _bh->f15, _bh->ef15_x, _bh->ab15_x, 30u, &_st9, &_e17_9, &_a17_9); _e16_9 = _st9.e16_top; _a16_9 = _st9.a16_top; \
dc7_k5_r16_bit(&_st2, _bh->f15, _bh->ef15_x, _bh->ab15_x, 30u, &_st10, &_e17_10, &_a17_10); _e16_10 = _st10.e16_top; _a16_10 = _st10.a16_top; \
dc7_k5_r16_bit(&_st3, _bh->f15, _bh->ef15_x, _bh->ab15_x, 30u, &_st11, &_e17_11, &_a17_11); _e16_11 = _st11.e16_top; _a16_11 = _st11.a16_top; \
dc7_k5_r16_bit(&_st4, _bh->f15, _bh->ef15_x, _bh->ab15_x, 30u, &_st12, &_e17_12, &_a17_12); _e16_12 = _st12.e16_top; _a16_12 = _st12.a16_top; \
dc7_k5_r16_bit(&_st5, _bh->f15, _bh->ef15_x, _bh->ab15_x, 30u, &_st13, &_e17_13, &_a17_13); _e16_13 = _st13.e16_top; _a16_13 = _st13.a16_top; \
dc7_k5_r16_bit(&_st6, _bh->f15, _bh->ef15_x, _bh->ab15_x, 30u, &_st14, &_e17_14, &_a17_14); _e16_14 = _st14.e16_top; _a16_14 = _st14.a16_top; \
dc7_k5_r16_bit(&_st7, _bh->f15, _bh->ef15_x, _bh->ab15_x, 30u, &_st15, &_e17_15, &_a17_15); _e16_15 = _st15.e16_top; _a16_15 = _st15.a16_top; \
dc7_k5_r16_b31(&_st0, _ef31, _ab31, &_e17_16, &_a17_16); _e16_16 = _st0.e16_top ^ 0x80000000u; _a16_16 = _st0.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st1, _ef31, _ab31, &_e17_17, &_a17_17); _e16_17 = _st1.e16_top ^ 0x80000000u; _a16_17 = _st1.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st2, _ef31, _ab31, &_e17_18, &_a17_18); _e16_18 = _st2.e16_top ^ 0x80000000u; _a16_18 = _st2.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st3, _ef31, _ab31, &_e17_19, &_a17_19); _e16_19 = _st3.e16_top ^ 0x80000000u; _a16_19 = _st3.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st4, _ef31, _ab31, &_e17_20, &_a17_20); _e16_20 = _st4.e16_top ^ 0x80000000u; _a16_20 = _st4.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st5, _ef31, _ab31, &_e17_21, &_a17_21); _e16_21 = _st5.e16_top ^ 0x80000000u; _a16_21 = _st5.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st6, _ef31, _ab31, &_e17_22, &_a17_22); _e16_22 = _st6.e16_top ^ 0x80000000u; _a16_22 = _st6.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st7, _ef31, _ab31, &_e17_23, &_a17_23); _e16_23 = _st7.e16_top ^ 0x80000000u; _a16_23 = _st7.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st8, _ef31, _ab31, &_e17_24, &_a17_24); _e16_24 = _st8.e16_top ^ 0x80000000u; _a16_24 = _st8.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st9, _ef31, _ab31, &_e17_25, &_a17_25); _e16_25 = _st9.e16_top ^ 0x80000000u; _a16_25 = _st9.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st10, _ef31, _ab31, &_e17_26, &_a17_26); _e16_26 = _st10.e16_top ^ 0x80000000u; _a16_26 = _st10.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st11, _ef31, _ab31, &_e17_27, &_a17_27); _e16_27 = _st11.e16_top ^ 0x80000000u; _a16_27 = _st11.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st12, _ef31, _ab31, &_e17_28, &_a17_28); _e16_28 = _st12.e16_top ^ 0x80000000u; _a16_28 = _st12.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st13, _ef31, _ab31, &_e17_29, &_a17_29); _e16_29 = _st13.e16_top ^ 0x80000000u; _a16_29 = _st13.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st14, _ef31, _ab31, &_e17_30, &_a17_30); _e16_30 = _st14.e16_top ^ 0x80000000u; _a16_30 = _st14.a16_top ^ 0x80000000u; \
dc7_k5_r16_b31(&_st15, _ef31, _ab31, &_e17_31, &_a17_31); _e16_31 = _st15.e16_top ^ 0x80000000u; _a16_31 = _st15.a16_top ^ 0x80000000u; \
dc7_k5_lin_t _lq = _sh->lin0; \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 0u, (c3_2b), _a16_0, _e16_0, _a17_0, _e17_0, &(out_var)); \
{ const dc7_u32 _dc7_q = 0u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 1u, (c3_2b), _a16_1, _e16_1, _a17_1, _e17_1, &(out_var)); \
{ const dc7_u32 _dc7_q = 1u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b28(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 3u, (c3_2b), _a16_3, _e16_3, _a17_3, _e17_3, &(out_var)); \
{ const dc7_u32 _dc7_q = 3u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 2u, (c3_2b), _a16_2, _e16_2, _a17_2, _e17_2, &(out_var)); \
{ const dc7_u32 _dc7_q = 2u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b29(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 6u, (c3_2b), _a16_6, _e16_6, _a17_6, _e17_6, &(out_var)); \
{ const dc7_u32 _dc7_q = 6u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 7u, (c3_2b), _a16_7, _e16_7, _a17_7, _e17_7, &(out_var)); \
{ const dc7_u32 _dc7_q = 7u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b28(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 5u, (c3_2b), _a16_5, _e16_5, _a17_5, _e17_5, &(out_var)); \
{ const dc7_u32 _dc7_q = 5u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 4u, (c3_2b), _a16_4, _e16_4, _a17_4, _e17_4, &(out_var)); \
{ const dc7_u32 _dc7_q = 4u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b30(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 12u, (c3_2b), _a16_12, _e16_12, _a17_12, _e17_12, &(out_var)); \
{ const dc7_u32 _dc7_q = 12u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 13u, (c3_2b), _a16_13, _e16_13, _a17_13, _e17_13, &(out_var)); \
{ const dc7_u32 _dc7_q = 13u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b28(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 15u, (c3_2b), _a16_15, _e16_15, _a17_15, _e17_15, &(out_var)); \
{ const dc7_u32 _dc7_q = 15u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 14u, (c3_2b), _a16_14, _e16_14, _a17_14, _e17_14, &(out_var)); \
{ const dc7_u32 _dc7_q = 14u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b29(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 10u, (c3_2b), _a16_10, _e16_10, _a17_10, _e17_10, &(out_var)); \
{ const dc7_u32 _dc7_q = 10u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 11u, (c3_2b), _a16_11, _e16_11, _a17_11, _e17_11, &(out_var)); \
{ const dc7_u32 _dc7_q = 11u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b28(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 9u, (c3_2b), _a16_9, _e16_9, _a17_9, _e17_9, &(out_var)); \
{ const dc7_u32 _dc7_q = 9u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 8u, (c3_2b), _a16_8, _e16_8, _a17_8, _e17_8, &(out_var)); \
{ const dc7_u32 _dc7_q = 8u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b31(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 24u, (c3_2b), _a16_24, _e16_24, _a17_24, _e17_24, &(out_var)); \
{ const dc7_u32 _dc7_q = 24u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 25u, (c3_2b), _a16_25, _e16_25, _a17_25, _e17_25, &(out_var)); \
{ const dc7_u32 _dc7_q = 25u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b28(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 27u, (c3_2b), _a16_27, _e16_27, _a17_27, _e17_27, &(out_var)); \
{ const dc7_u32 _dc7_q = 27u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 26u, (c3_2b), _a16_26, _e16_26, _a17_26, _e17_26, &(out_var)); \
{ const dc7_u32 _dc7_q = 26u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b29(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 30u, (c3_2b), _a16_30, _e16_30, _a17_30, _e17_30, &(out_var)); \
{ const dc7_u32 _dc7_q = 30u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 31u, (c3_2b), _a16_31, _e16_31, _a17_31, _e17_31, &(out_var)); \
{ const dc7_u32 _dc7_q = 31u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b28(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 29u, (c3_2b), _a16_29, _e16_29, _a17_29, _e17_29, &(out_var)); \
{ const dc7_u32 _dc7_q = 29u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 28u, (c3_2b), _a16_28, _e16_28, _a17_28, _e17_28, &(out_var)); \
{ const dc7_u32 _dc7_q = 28u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b30(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 20u, (c3_2b), _a16_20, _e16_20, _a17_20, _e17_20, &(out_var)); \
{ const dc7_u32 _dc7_q = 20u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 21u, (c3_2b), _a16_21, _e16_21, _a17_21, _e17_21, &(out_var)); \
{ const dc7_u32 _dc7_q = 21u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b28(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 23u, (c3_2b), _a16_23, _e16_23, _a17_23, _e17_23, &(out_var)); \
{ const dc7_u32 _dc7_q = 23u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 22u, (c3_2b), _a16_22, _e16_22, _a17_22, _e17_22, &(out_var)); \
{ const dc7_u32 _dc7_q = 22u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b29(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 18u, (c3_2b), _a16_18, _e16_18, _a17_18, _e17_18, &(out_var)); \
{ const dc7_u32 _dc7_q = 18u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 19u, (c3_2b), _a16_19, _e16_19, _a17_19, _e17_19, &(out_var)); \
{ const dc7_u32 _dc7_q = 19u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b28(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 17u, (c3_2b), _a16_17, _e16_17, _a17_17, _e17_17, &(out_var)); \
{ const dc7_u32 _dc7_q = 17u; (void)_dc7_q; cb_stmt; } \
dc7_k5_flip_b27(&_lq); \
dc7_k5_eval_lane_from_r16(_bh, _sh, &_lq, 16u, (c3_2b), _a16_16, _e16_16, _a17_16, _e17_16, &(out_var)); \
{ const dc7_u32 _dc7_q = 16u; (void)_dc7_q; cb_stmt; } \
} while (0)
#endif

static inline void dc7_k5_hoist_bh_s(
    u32 w0,u32 w1,u32 w2,u32 w3,u32 w4,u32 w5,u32 w6,u32 w7,
    u32 w8,u32 w9,u32 w10,u32 w11,u32 w12,u32 w13,u32 w14, dc7_k5_bh_t *bh) {
    u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3;
    u32 e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
    #define _HB(wv,kv) do{u32 _t1=h+dc7_S1(e)+dc7_ch(e,f,g)+(kv)+(wv);u32 _t2=dc7_S0(a)+((a&(b|c))|(b&c));h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;}while(0)
    _HB(w0,SHA256_K_0);_HB(w1,SHA256_K_1);_HB(w2,SHA256_K_2);_HB(w3,SHA256_K_3);_HB(w4,SHA256_K_4);
    _HB(w5,SHA256_K_5);_HB(w6,SHA256_K_6);_HB(w7,SHA256_K_7);_HB(w8,SHA256_K_8);_HB(w9,SHA256_K_9);
    _HB(w10,SHA256_K_10);_HB(w11,SHA256_K_11);_HB(w12,SHA256_K_12);_HB(w13,SHA256_K_13);_HB(w14,SHA256_K_14);
    #undef _HB
    u32 t1_15=h+dc7_S1(e)+dc7_ch(e,f,g)+SHA256_K_15;
    bh->a16_b0=t1_15+dc7_S0(a)+((a&(b|c))|(b&c));bh->e16_b0=d+t1_15;
    bh->a15=a;bh->b15=b;bh->c15=c;bh->e15=e;bh->f15=f;bh->g15=g;
    bh->c_r16=g+SHA256_K_16;bh->c_r17=f+SHA256_K_17;bh->c_r18=e+SHA256_K_18;
    bh->ab15_x=a^b;bh->ef15_x=e^f;
    bh->c26=dc7_s0(w11)+w10;bh->c27=dc7_s0(w12)+w11;bh->c28=dc7_s0(w13)+w12;bh->c29=w13;
}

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
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;return out;}ALWAYS_INLINE void store_u32_be(u8*dst,u32 v){dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);}typedef struct{u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R;u32 bA7L,bA7R,a109xL,a109xR;u32 AL9,AR9,EL13,ER13,rhs15,rinv;}r42v5g_outer_t;typedef struct{u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;}lsbeq_t;typedef struct{u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;}bw_stream_t;typedef struct{u32 ok,w,cap_hit;}root1_t;typedef struct{u32 ok,card,wit,m_fix,v_fix;}f7_res_t;typedef struct{u32 ok;u32 L17[8];}v5_core_chk_t;typedef struct{u64 hm_lo,hm_hi;u32 any;}chk128_res_t;
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}ALWAYS_INLINE u32 bool_inc14(u32 x){return(x+1u)&0x3FFFu;}ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
static u32 g_f14_ca1,g_f14_ca2,g_f14_ce1,g_f14_ce2;static u32 g_f14_mar_b,g_f14_mar_x,g_f14_mal_b,g_f14_mal_x;static u32 g_f14_cer_b,g_f14_cer_e,g_f14_cel_b,g_f14_cel_e,g_f14_rhs14;static u32 g_f14_AL8,g_f14_AR8,g_f14_EL12,g_f14_ER12;static u32 g_f14_T1_11_L,g_f14_T1_11_R,g_f14_EL11_b,g_f14_ER11_b,g_f14_cw15,g_f14_cw16,g_f14_win_w14;
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el15_from_er15(u32 er15){return er15^g_pp_de15_xor;}ALWAYS_INLINE u32 bool_s1_el15_from_er15(u32 s1_er15){return s1_er15^g_pp_s1_de15_xor;}ALWAYS_INLINE u32 bool_inc19(u32 x){return(x+1u)&0x7FFFFu;}ALWAYS_INLINE u32 bool_inc28(u32 x){return(x+1u)&0xFFFFFFFu;}ALWAYS_INLINE u32 bool_inc29(u32 x){return(x+1u)&0x1FFFFFFFu;}ALWAYS_INLINE u64 bool_inc36(u64 x){return(x+1ULL)&0xFFFFFFFFFULL;}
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
return(st.cur!=0ULL)?1u:0u;}LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,w256_u32_t*out_w,u32 out_cap,u32 d_max,u32 max_iters){u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u,ext_reach_32=0ULL,ext_valid_32=0ULL;g_ext_reach[0].v=cur;
for(u32 b=0u;b<32u;b++){
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;
u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);if(b<31u){g_ext_reach[b+1u].v=cur;}else{ext_reach_32=cur;}
if(!cur)return 0u;
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}u64 vnext=ext_reach_32;ext_valid_32=vnext;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;
u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;u64 rev=bw_lsb_rev_step_u32(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_rev_step_u32(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);vnext=g_ext_reach[b].v&rev;g_ext_valid[b].v=vnext;}
if((g_ext_valid[0].v&(1ULL<<32u))==0ULL)return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0].v=2u;
for(u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(fmode==13u){if(g_win_f13_it_hi>P1_CAP_F13_IT_HI||(g_win_f13_it_hi==P1_CAP_F13_IT_HI&&g_win_f13_it_lo>=P1_CAP_F13_IT_LO)){high_deg=1u;break;}g_win_f13_it_lo++;if(!g_win_f13_it_lo)g_win_f13_it_hi++;}
else{if(g_win_f12_it>=P1_CAP_F12_IT){high_deg=1u;break;}g_win_f12_it++;}
if(sp==32u){
if(vis>=d_max){high_deg=1u;break;}
if(fmode==13u){if(g_win_f13_vis_hi>P1_CAP_F13_VIS_HI||(g_win_f13_vis_hi==P1_CAP_F13_VIS_HI&&g_win_f13_vis_lo>=P1_CAP_F13_VIS_LO)){high_deg=1u;break;}g_win_f13_vis_lo++;if(!g_win_f13_vis_lo)g_win_f13_vis_hi++;}
else{if(g_win_f12_vis>=P1_CAP_F12_VIS){high_deg=1u;break;}g_win_f12_vis++;}
vis++;u32 w=0u-acc;u32 ok=0u;
if(fmode==13u){
ok=(((ds0_add(w,g_pp_d13[g_p1_d13_id])+g_p1_dw12)&P1_FIBER_MASK)==0u)?1u:0u;}else if(fmode==12u){ok=(((ds0_add(w,g_p1_dw12)+g_p1_dw11-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;}
if(ok&&cnt<out_cap)out_w[cnt++].v=w;
sp--;acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);continue;}u32 packed=(u32)g_ext_stk_su[sp].v;u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);}continue;}u32 s=packed&63u;g_ext_stk_su[sp].v=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);u32 sw=(nceq<<4u)|lane;
u64 _ev_nxt=(sp<31u)?g_ext_valid[sp+1u].v:ext_valid_32;
if(bit_u64_const(_ev_nxt,sw)){
sp++;if(sp<32u){g_ext_stk_su[sp].v=(u8)((lane<<2u)|nceq);}acc=(acc>>1u)|(u<<31u);a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}}}
if(high_deg||sp<=32u)return 0u;
return cnt;}
LOCAL_NOINLINE u32 find_rch_all(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt,w256_u32_t *out_w,u32 out_cap){
u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a;
u8 dp[33] __attribute__((aligned(32))),val[33] __attribute__((aligned(32))),stk_s[33] __attribute__((aligned(32))),stk_w[33] __attribute__((aligned(32)));
u32 stk_a[33] __attribute__((aligned(32)));
u32 cnt=0u;
dp[0]=1u;
for(u32 i=0u;i<32u;i++){
u32 cur=(u32)dp[i],nxt=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){u32 nbr=(tS>>31u)&1u;nxt|=1u<<((nbR<<2u)|(nbL<<1u)|nbr);}}}
dp[i+1u]=(u8)nxt;if(nxt==0u)return 0u;}
val[32]=dp[32];
for(u32 bk=0u;bk<32u;bk++){
u32 i=31u-bk,cur=(u32)dp[i],vn=(u32)val[i+1u],v=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;if(((vn>>ns)&1u)!=0u){v|=1u<<s;break;}}}}
val[i]=(u8)v;}
if(val[0]==0u)return 0u;
u32 sp=0u;stk_s[0]=0u;stk_w[0]=0u;stk_a[0]=0u;
for(;;){
if(g_win_rch_hi>=P1_CAP_RCH_HI||cnt>=out_cap)return cnt;
g_win_rch_lo++;if(g_win_rch_lo==0ULL)g_win_rch_hi++;
if(sp==32u){
u32 w=stk_a[32];
if(((ds0_add(w,dW)-ytgt)&P1_FIBER_MASK)==0u){out_w[cnt++].v=w;if(cnt>=out_cap)return cnt;}
if(sp==0u)return cnt;
sp--;continue;}
u32 wb=(u32)stk_w[sp];
if(wb>=2u){if(sp==0u)return cnt;sp--;continue;}
stk_w[sp]=(u8)(wb+1u);u32 s=(u32)stk_s[sp];u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
u32 tR=((cer_md>>sp)&1u)-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;
u32 tL=((cel>>sp)&1u)-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;
u32 chR=((ec2>>sp)&1u)^(((ee2>>sp)&1u)&uR);u32 chL=((ec1>>sp)&1u)^(((ee1>>sp)&1u)&uL);u32 tS=chR-chL-br;
if((tS&1u)==((rhs>>sp)&1u)){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if((((u32)val[sp+1u]>>ns)&1u)!=0u){stk_s[sp+1u]=(u8)ns;stk_w[sp+1u]=0u;stk_a[sp+1u]=stk_a[sp]|(wb<<sp);sp++;}}}}LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,w256_u32_t*out_w,u32 out_cap){u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_sh=dW>>18u,k_sh=K_tgt;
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
u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7,u32 b01,u32 si){f7_res_t res={0u,0u,0u,0u,0u};u32 idx=b01*R42_NSH+si;
if(si==0u){if(d7!=0u)return res;res.ok=1u;res.wit=0u;res.card=g_pp_wf_wit[b01];res.m_fix=0u;return res;}
if(d7==g_pp_tsh_d7_0[idx]){u32 w7=g_pp_tsh_w7_0[idx],sh=g_pp_tsh_sh[idx];if((d7==4u&&(w7&4u)!=0u)||(d7==0xFFFFFFFCu&&(w7&4u)!=4u)||ds0_add(w7,d7)!=sh)return res;res.ok=1u;res.wit=w7;res.card=g_pp_tsh_w6[idx];res.m_fix=sh;return res;}
if(d7==g_pp_tsh_d7_1[idx]){u32 w7=g_pp_tsh_w7_1[idx],sh=g_pp_tsh_sh[idx];if((d7==4u&&(w7&4u)!=0u)||(d7==0xFFFFFFFCu&&(w7&4u)!=4u)||ds0_add(w7,d7)!=sh)return res;res.ok=1u;res.wit=w7;res.card=g_pp_tsh_w6[idx];res.m_fix=sh;return res;}
return res;}
LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id,u32 d7_v,u32 sh_v,u32 w17_ref,u32 dw12_c,u32 ci_c){(void)ci_c;u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id];u32 _fam=(b01>>4u)&1u,_u0=(b01>>3u)&1u,_u1=(b01>>2u)&1u,_u2=(b01>>1u)&1u,_u3=b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6_b=(0u-d15_b)-sh_v;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};u32 L[8] __attribute__((aligned(32))),R[8] __attribute__((aligned(32)));L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
#define V42_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
}while(0)
V42_STEP(SHA256_K_6,WL[6],WR[6]);V42_STEP(SHA256_K_7,WL[7],WR[7]);V42_STEP(SHA256_K_8,WL[8],WR[8]);V42_STEP(SHA256_K_9,WL[9],WR[9]);V42_STEP(SHA256_K_10,WL[10],WR[10]);V42_STEP(SHA256_K_11,WL[11],WR[11]);V42_STEP(SHA256_K_12,WL[12],WR[12]);V42_STEP(SHA256_K_13,WL[13],WR[13]);V42_STEP(SHA256_K_14,WL[14],WR[14]);V42_STEP(SHA256_K_15,WL[15],WR[15]);V42_STEP(SHA256_K_16,w16_core,w16_core+R42_DW16);V42_STEP(SHA256_K_17,0xc4920198u,0xc4920198u+R42_DW17);
u32 _dw17_sh=w17_ref-0xc4920198u;out_chk.L17[0]=L[0]+_dw17_sh;out_chk.L17[1]=L[1];out_chk.L17[2]=L[2];out_chk.L17[3]=L[3];out_chk.L17[4]=L[4]+_dw17_sh;out_chk.L17[5]=L[5];out_chk.L17[6]=L[6];out_chk.L17[7]=L[7];u32 cg_bad=((L[0]&CG25_C0M)^CG25_C0V)|((L[4]&CG25_C2M)^CG25_C2V)|(((L[6]-CORE_DE18)&CG25_C4V)^CG25_C4V);V42_STEP(SHA256_K_18,w18_v,w18_v+B31_DK);
#undef V42_STEP
u32 bad=0u;bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);bad|=((L[1]&CORE_XA)^RING_APM);bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);bad|=((L[3]^R[3])^B31_DK);bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);bad|=((L[7]-R[7])^CORE_DE18);
bad|=((L[0]-w18_v)^RING_CA)|((L[4]-w18_v)^RING_CE);bad|=cg_bad;
if(bad!=0u)return out_chk;
u32 w3=0x33333333u;u32 w2=w18_v-s1(w16_core)-WL[11]-s0(w3);u32 w1=w17_ref-s1(WL[15])-WL[10]-s0(w2);u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);u32 ML[29] __attribute__((aligned(32))),MR[29] __attribute__((aligned(32)));ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;ML[4]=0x44444444u;MR[4]=0x44444444u;ML[5]=0x55555555u;MR[5]=0x55555555u;ML[6]=WL[6];MR[6]=WR[6];ML[7]=WL[7];MR[7]=WR[7];ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];ML[11]=WL[11];MR[11]=WR[11];
ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];ML[16]=s1(ML[14])+ML[9]+s0(ML[1])+ML[0];MR[16]=s1(MR[14])+MR[9]+s0(MR[1])+MR[0];ML[17]=s1(ML[15])+ML[10]+s0(ML[2])+ML[1];MR[17]=s1(MR[15])+MR[10]+s0(MR[2])+MR[1];ML[18]=s1(ML[16])+ML[11]+s0(ML[3])+ML[2];MR[18]=s1(MR[16])+MR[11]+s0(MR[3])+MR[2];ML[19]=s1(ML[17])+ML[12]+s0(ML[4])+ML[3];MR[19]=s1(MR[17])+MR[12]+s0(MR[4])+MR[3];ML[20]=s1(ML[18])+ML[13]+s0(ML[5])+ML[4];
MR[20]=s1(MR[18])+MR[13]+s0(MR[5])+MR[4];ML[21]=s1(ML[19])+ML[14]+s0(ML[6])+ML[5];MR[21]=s1(MR[19])+MR[14]+s0(MR[6])+MR[5];ML[22]=s1(ML[20])+ML[15]+s0(ML[7])+ML[6];MR[22]=s1(MR[20])+MR[15]+s0(MR[7])+MR[6];ML[23]=s1(ML[21])+ML[16]+s0(ML[8])+ML[7];MR[23]=s1(MR[21])+MR[16]+s0(MR[8])+MR[7];ML[24]=s1(ML[22])+ML[17]+s0(ML[9])+ML[8];MR[24]=s1(MR[22])+MR[17]+s0(MR[9])+MR[8];ML[25]=s1(ML[23])+ML[18]+s0(ML[10])+ML[9];MR[25]=s1(MR[23])+MR[18]+s0(MR[10])+MR[9];
ML[26]=s1(ML[24])+ML[19]+s0(ML[11])+ML[10];MR[26]=s1(MR[24])+MR[19]+s0(MR[11])+MR[10];ML[27]=s1(ML[25])+ML[20]+s0(ML[12])+ML[11];MR[27]=s1(MR[25])+MR[20]+s0(MR[12])+MR[11];ML[28]=s1(ML[26])+ML[21]+s0(ML[13])+ML[12];MR[28]=s1(MR[26])+MR[21]+s0(MR[13])+MR[12];u32 sbad=0u;sbad|=((MR[16]-ML[16])^R42_DW16)&P1_FIBER_MASK;sbad|=((MR[17]-ML[17])^R42_DW17)&P1_FIBER_MASK;sbad|=((MR[18]-ML[18])^B31_DK)&P1_FIBER_MASK;sbad|=((MR[19]-ML[19])|(MR[20]-ML[20])|(MR[21]-ML[21]))&P1_FIBER_MASK;
sbad|=((MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24])|(MR[25]-ML[25])|(MR[26]-ML[26]))&P1_FIBER_MASK;sbad|=((MR[27]-ML[27])^B31_DK)&P1_FIBER_MASK;sbad|=(MR[28]-ML[28])&P1_FIBER_MASK;u32 y14=ds0_add(WL[14],R42_DW14)+d13_v;u32 f14_ok=((((y14+im0_v)&P1_FIBER_MASK)==0u)||(((y14+im1_v)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f14_ok)sbad|=1u;
sbad|=(ds0_add(WL[6],d6_b)-R42_NEG_DW14)&P1_FIBER_MASK;sbad|=((WR[6]-WL[6])^d6_b)&P1_FIBER_MASK;sbad|=(ds0_add(WL[7],d7_v)-sh_v)&P1_FIBER_MASK;sbad|=((WR[7]-WL[7])^d7_v)&P1_FIBER_MASK;if((d7_v==4u&&(WL[7]&4u)!=0u)||(d7_v==0xFFFFFFFCu&&(WL[7]&4u)!=4u))sbad|=1u;sbad|=(ds0_add(WL[15],d15_b)+R42_DW14)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+d15_b)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(w17_ref,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds1_add(w17_ref,R42_DW17)+dw12_c)&P1_FIBER_MASK;sbad|=(ds0_add(w18_v,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
out_chk.ok=1u;return out_chk;}
LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){
f14_surv_t sv=g_surv_f14;u32 d13_id=sv.d13_id,d13_v=g_pp_d13[d13_id];g_p1_d13_id=d13_id;
u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;
u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);
u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);
u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+R42_DW14);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
#if R42_V7_CFG == 4u
/* m1 cosets lowered as explicit 48-case switch below (zero pointer/ROM selection) */
#endif
#if R42_V7_CFG == 4u
u32 _is_p19 = ((sv.w16 >> 19u) ^ (sv.w16 >> 10u)) & 1u;
const u32 _m1_n = 24u;
#endif
for(u32 m1i=0u;m1i<_m1_n&&!g_p1_win_done;m1i++){
u32 ci_c=0u,_mx=0u;
switch(_is_p19?(24u+m1i):m1i){
case 0u: ci_c=0u; _mx=0xc0009014u; break;
case 1u: ci_c=1u; _mx=0xc0210014u; break;
case 2u: ci_c=2u; _mx=0xc0219014u; break;
case 3u: ci_c=3u; _mx=0xc0000014u; break;
case 4u: ci_c=8u; _mx=0xc8c79304u; break;
case 5u: ci_c=9u; _mx=0x00000000u; break;
case 6u: ci_c=11u; _mx=0x00009000u; break;
case 7u: ci_c=12u; _mx=0xc8c70304u; break;
case 8u: ci_c=14u; _mx=0x00219000u; break;
case 9u: ci_c=17u; _mx=0x00210000u; break;
case 10u: ci_c=18u; _mx=0xc8e69304u; break;
case 11u: ci_c=20u; _mx=0x00870030u; break;
case 12u: ci_c=21u; _mx=0xc8e60304u; break;
case 13u: ci_c=22u; _mx=0x08679300u; break;
case 14u: ci_c=25u; _mx=0x08469300u; break;
case 15u: ci_c=27u; _mx=0x00879030u; break;
case 16u: ci_c=31u; _mx=0x08460300u; break;
case 17u: ci_c=34u; _mx=0x00a60030u; break;
case 18u: ci_c=36u; _mx=0x08670300u; break;
case 19u: ci_c=37u; _mx=0x00a69030u; break;
case 20u: ci_c=41u; _mx=0x08e00330u; break;
case 21u: ci_c=42u; _mx=0x08e09330u; break;
case 22u: ci_c=44u; _mx=0x08c19330u; break;
case 23u: ci_c=46u; _mx=0x08c10330u; break;
case 24u: ci_c=4u; _mx=0xc0270014u; break;
case 25u: ci_c=5u; _mx=0xc0060014u; break;
case 26u: ci_c=6u; _mx=0xc0279014u; break;
case 27u: ci_c=7u; _mx=0xc0069014u; break;
case 28u: ci_c=10u; _mx=0x00810030u; break;
case 29u: ci_c=13u; _mx=0x00819030u; break;
case 30u: ci_c=15u; _mx=0x00a09030u; break;
case 31u: ci_c=16u; _mx=0x00a00030u; break;
case 32u: ci_c=19u; _mx=0x00060000u; break;
case 33u: ci_c=23u; _mx=0x08e69330u; break;
case 34u: ci_c=24u; _mx=0x00069000u; break;
case 35u: ci_c=26u; _mx=0x08c79330u; break;
case 36u: ci_c=28u; _mx=0xc8c19304u; break;
case 37u: ci_c=29u; _mx=0x08c70330u; break;
case 38u: ci_c=30u; _mx=0xc8c10304u; break;
case 39u: ci_c=32u; _mx=0x00270000u; break;
case 40u: ci_c=33u; _mx=0x08e60330u; break;
case 41u: ci_c=35u; _mx=0x00279000u; break;
case 42u: ci_c=38u; _mx=0x08610300u; break;
case 43u: ci_c=39u; _mx=0xc8e09304u; break;
case 44u: ci_c=40u; _mx=0x08619300u; break;
case 45u: ci_c=43u; _mx=0xc8e00304u; break;
case 46u: ci_c=45u; _mx=0x08409300u; break;
case 47u: ci_c=47u; _mx=0x08400300u; break;
default: break;}
if(g_v7_nsib>0u&&ci_c!=g_v9_win_ci)continue;
u32 w17_ref=0xc4920198u^_mx;
u32 d12_c=(ci_c==0u&&R42_V7_CFG!=4u)?R42_DW12:(0u-ds1_add(w17_ref,R42_DW17));
g_p1_dw12=d12_c;g_p1_w17_ref=w17_ref;g_p1_ci=ci_c;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-d12_c);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-d13_v,CE9_L-T1_9_L,CE9_R-d13_v,CE9_L,rhs13};
if(g_win_n_eq13_try_hi>P1_CAP_EQ13_TRY_HI||(g_win_n_eq13_try_hi==P1_CAP_EQ13_TRY_HI&&g_win_n_eq13_try_lo>=P1_CAP_EQ13_TRY_LO))continue;g_win_n_eq13_try_lo++;if(!g_win_n_eq13_try_lo)g_win_n_eq13_try_hi++;
if(!bitwave_lsb_exists_full(eq13))continue;
if(g_win_n_eq13>=P1_CAP_EQ13)continue;
g_win_n_eq13++;
u32 _fam=(sv.b01>>4u)&1u,_u0=(sv.b01>>3u)&1u,_u1=(sv.b01>>2u)&1u,_u2=(sv.b01>>1u)&1u,_u3=sv.b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,d15_b);u32 dW9=R42_DW16-ds1_add(sv.w14,R42_DW14);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
for(u32 i13=0u;i13<n13&&g_win_n_eq12<P1_CAP_EQ12&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i13++){
u32 w13=g_r13_buf[i13].v;u32 EL9=CE9_L-w13,ER9=CE9_R-(w13+d13_v);u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;
if(AL5!=AR5)continue;
u32 T1_8_L=sv.AL8-S0(AL7)-MAJ(AL7,AL6,AL5);u32 T1_8_R=sv.AR8-S0(AR7)-MAJ(AR7,AR6,AR5);u32 CE8_L=sv.T1_12_L-S1(EL11)-CH(EL11,EL10,EL9)-SHA256_K_12;u32 CE8_R=sv.T1_12_R-S1(ER11)-CH(ER11,ER10,ER9)-SHA256_K_12;u32 dW11=B31_DK-ds1_add(sv.w16,R42_DW16);g_p1_dw11=dW11;u32 rhs12=((AR7-AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-dW11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-d12_c,CE8_L-T1_8_L,CE8_R-d12_c,CE8_L,rhs12};
if(!bitwave_lsb_exists_full(eq12))continue;
g_win_n_eq12++;u32 n12=extract_lsbeq_fiber(eq12,12u,g_r12_buf,P1_OUT_CAP_R12,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for(u32 i12=0u;i12<n12&&g_win_n_r11<P1_CAP_R11&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i12++){
u32 w12=g_r12_buf[i12].v;u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+d12_c);u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
if(AL4!=AR4)continue;
u32 T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4);u32 T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AL4);u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K_11;u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K_11;
if((CE7_R-CE7_L-dW11)!=(T1_7_R-T1_7_L))continue;
{u32 si=sv.shi;if(si>=R42_NSH)continue;
u32 sh_b=sv.sh;if(g_pp_tsh_sh[sv.b01*R42_NSH+si]!=sh_b)continue;
u32 d6_b=(0u-d15_b)-sh_b;if((AR6-AL6)!=d6_b)continue;
g_win_n_r11++;u32 rhs11=(T1_10_R-T1_10_L)-(S1(ER9)-S1(EL9))-d6_b-dW10;
u32 n11=find_rch_all(ER9,ER8,EL9,EL8,CE7_R-dW11,CE7_L,rhs11,dW11,y11,g_r11_buf,P1_OUT_CAP_R11);
for(u32 i11=0u;i11<n11&&g_win_n_r10<P1_CAP_R10&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i11++){
u32 w11=g_r11_buf[i11].v;u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+dW11);u32 A3=EL7-T1_7_L;u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,A3);u32 CE6_L=T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K_10;u32 CE6_R=T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K_10;
if((CE6_R-CE6_L-dW10)!=d6_b)continue;
g_win_n_r10++;u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW9;
u32 n10=find_rch_all(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,dW10,y10,g_r10_buf,P1_OUT_CAP_R10);
for(u32 i10=0u;i10<n10&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i10++){
u32 w10=g_r10_buf[i10].v;u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);
if((ER6-EL6)!=d6_b)continue;
u32 rhs8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6));u32 A2=EL6-T1_6_L;u32 CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-SHA256_K_9;u32 CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-SHA256_K_9;
if((CE5_R-CE5_L)!=dW9)continue;
g_win_n_s3++;u32 K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))+R42_DW17;u32 nw9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,g_s3_w9,P1_S3_ROOT_CAP);
for(u32 j9=0u;j9<nw9&&g_win_n_r8<P1_CAP_R8&&!g_p1_win_done;j9++){
u32 w9=g_s3_w9[j9].v,w9_R=w9+dW9,dW8=0u-R42_DW17-ds0_add(w9,dW9);u32 E5=CE5_L-w9;u32 CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,E5)-SHA256_K_8;u32 CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,E5)-SHA256_K_8;
if((CE4_R-CE4_L)!=dW8)continue;
g_win_n_r8++;u32 K8=rhs8+R42_DW16;u32 nw8=scan_ch_s0_all(ER6,E5,EL6,E5,CE4_R,CE4_L,dW8,K8,sv.t4^0x9e3779b9u,g_s3_w8,P1_S3_ROOT_CAP);
for(u32 j8=0u;j8<nw8&&g_win_n_f7<P1_CAP_F7&&!g_p1_win_done;j8++){
g_win_n_f7++;u32 w8=g_s3_w8[j8].v,w8_R=w8+dW8;u32 E4=CE4_L-w8;u32 dW7=0u-R42_DW16-ds0_add(w8,dW8);f7_res_t f7=count_f7_v16(dW7,sv.b01,si);
if(!f7.ok)continue;
u32 w6=f7.card,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8] __attribute__((aligned(32)))={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+d12_c,w13+d13_v,sv.w14+R42_DW14,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id,dW7,sh_b,w17_ref,d12_c,ci_c);
if(!vc.ok)continue;
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));
g_c_C7B=c7_base;g_c_C6B=c6_base+(a5&a4);g_c_CGIV=cg_iv;g_c_M54X=a5^a4;g_c_CH54B=~(S6[4]&S6[5]);g_c_CH54X=~S6[4];
g_c_S6_0=S6[0];g_c_S6_1=S6[1];g_c_S6_2=S6[2];g_c_S6_3=S6[3];g_c_S6_4=S6[4];g_c_S6_5=S6[5];g_c_S6_6=S6[6];g_c_S6_7=S6[7];
g_c_WL_6=WL[6];g_c_WL_7=WL[7];g_c_WL_8=WL[8];g_c_WL_9=WL[9];g_c_WL_10=WL[10];g_c_WL_11=WL[11];g_c_WL_12=WL[12];g_c_WL_13=WL[13];g_c_WL_14=WL[14];g_c_WL_15=WL[15];g_c_W16=sv.w16;
g_c_WR_8=WR[8];g_c_WR_9=WR[9];g_c_WR_10=WR[10];
g_c_L17_0=vc.L17[0];g_c_L17_1=vc.L17[1];g_c_L17_2=vc.L17[2];g_c_L17_3=vc.L17[3];g_c_L17_4=vc.L17[4];g_c_L17_5=vc.L17[5];g_c_L17_6=vc.L17[6];g_c_L17_7=vc.L17[7];
g_c_B01=sv.b01;g_c_D13_ID=d13_id;g_c_D7=dW7;g_c_D6=d6_b;g_c_SH=sh_b;g_c_D12=d12_c;g_c_W17_REF=w17_ref;g_c_CI=ci_c;
u32 _slot=g_v7_nsib;
if(_slot<R42_V7_CUT3_M||(dW7==0u&&!g_v7_has_d7_0)){
if(_slot>=R42_V7_CUT3_M)_slot=R42_V7_CUT3_M-1u;
r42_v7_sib_t *sb=&g_v7_sib[0];
switch(_slot){
case 0u: sb=&g_v7_sib[0]; break;
case 1u: sb=&g_v7_sib[1]; break;
case 2u: sb=&g_v7_sib[2]; break;
case 3u: sb=&g_v7_sib[3]; break;
case 4u: sb=&g_v7_sib[4]; break;
case 5u: sb=&g_v7_sib[5]; break;
case 6u: sb=&g_v7_sib[6]; break;
case 7u: sb=&g_v7_sib[7]; break;
case 8u: sb=&g_v7_sib[8]; break;
case 9u: sb=&g_v7_sib[9]; break;
case 10u: sb=&g_v7_sib[10]; break;
case 11u: sb=&g_v7_sib[11]; break;
case 12u: sb=&g_v7_sib[12]; break;
case 13u: sb=&g_v7_sib[13]; break;
case 14u: sb=&g_v7_sib[14]; break;
case 15u: sb=&g_v7_sib[15]; break;
default: sb=&g_v7_sib[0]; break;}
sb->C7B=g_c_C7B;sb->C6B=g_c_C6B;sb->CGIV=g_c_CGIV;sb->M54X=g_c_M54X;sb->CH54B=g_c_CH54B;sb->CH54X=g_c_CH54X;
sb->S6_0=S6[0];sb->S6_1=S6[1];sb->S6_2=S6[2];sb->S6_3=S6[3];sb->S6_4=S6[4];sb->S6_5=S6[5];sb->S6_6=S6[6];sb->S6_7=S6[7];
sb->WL_6=WL[6];sb->WL_7=WL[7];sb->WL_8=WL[8];sb->WL_9=WL[9];sb->WL_10=WL[10];sb->WL_11=WL[11];sb->WL_12=WL[12];sb->WL_13=WL[13];sb->WL_14=WL[14];sb->WL_15=WL[15];sb->W16=sv.w16;
sb->WR_8=WR[8];sb->WR_9=WR[9];sb->WR_10=WR[10];
sb->L17_0=vc.L17[0];sb->L17_1=vc.L17[1];sb->L17_2=vc.L17[2];sb->L17_3=vc.L17[3];sb->L17_4=vc.L17[4];sb->L17_5=vc.L17[5];sb->L17_6=vc.L17[6];sb->L17_7=vc.L17[7];
sb->B01=sv.b01;sb->D13_ID=d13_id;sb->D7=dW7;sb->D6=d6_b;sb->SH=sh_b;sb->D12=d12_c;sb->W17_REF=w17_ref;sb->CI=ci_c;
#if R42_V7_TICK8
{u32 _tbi=sv.b01*R42_NSH+si;
sb->F6_NA[0]=g_pp_f6_na[_tbi*4u+0u];sb->F6_NA[1]=g_pp_f6_na[_tbi*4u+1u];sb->F6_NA[2]=g_pp_f6_na[_tbi*4u+2u];sb->F6_NA[3]=g_pp_f6_na[_tbi*4u+3u];
sb->F6_AR[0]=g_pp_f6_ar[_tbi*4u+0u];sb->F6_AR[1]=g_pp_f6_ar[_tbi*4u+1u];sb->F6_AR[2]=g_pp_f6_ar[_tbi*4u+2u];sb->F6_AR[3]=g_pp_f6_ar[_tbi*4u+3u];
sb->F6_AM[0]=g_pp_f6_am[_tbi*8u+0u];sb->F6_AM[1]=g_pp_f6_am[_tbi*8u+1u];sb->F6_AM[2]=g_pp_f6_am[_tbi*8u+2u];sb->F6_AM[3]=g_pp_f6_am[_tbi*8u+3u];
sb->F6_AM[4]=g_pp_f6_am[_tbi*8u+4u];sb->F6_AM[5]=g_pp_f6_am[_tbi*8u+5u];sb->F6_AM[6]=g_pp_f6_am[_tbi*8u+6u];sb->F6_AM[7]=g_pp_f6_am[_tbi*8u+7u];
u32 _b2=(dW7>>31u)&1u;sb->F7_B2=(u8)_b2;sb->F7_T16=(u8)(((sh_b>>17u)&1u)^_b2);sb->F7_T27=(u8)(((sh_b>>28u)&1u)^_b2);sb->F6_PAD=0u;}
#endif
if(_slot==g_v7_nsib&&g_v7_nsib<R42_V7_CUT3_M)g_v7_nsib++;
if(dW7==0u)g_v7_has_d7_0=1u;
}
if(g_ncores==0u){g_v9_win_ci=ci_c;}
g_ncores=1u;if(g_v7_nsib>=R42_V7_CUT3_M&&g_v7_has_d7_0){g_p1_win_done=1u;return 1u;}}}}}}}}}
return 0u;}static r42v5g_outer_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u64 g_p1_rlo_b16,g_p1_rhi_b16;static u32 g_p1_hc_b16;
static u32 g_p1_cur_sh=0u,g_p1_cur_shi=0u,g_p1_eq17_hit=0u;static u64 g_p1_rlo_q,g_p1_rlo_p15,g_p1_rlo_p16,g_p1_rlo_ex1,g_p1_rlo_ahi,g_p1_rlo_aexg,g_p1_rlo_alo,g_p1_rlo_b4,g_p1_rlo_b19,g_p1_rlo_b20,g_p1_rlo_b23,g_p1_rlo_b24,g_p1_rlo_eq17,g_p1_rlo_d3s;static u64 g_p1_rhi_q,g_p1_rhi_p15,g_p1_rhi_p16,g_p1_rhi_ex1,g_p1_rhi_ahi,g_p1_rhi_aexg,g_p1_rhi_alo,g_p1_rhi_b4,g_p1_rhi_b19,g_p1_rhi_b20,g_p1_rhi_b23,g_p1_rhi_b24,g_p1_rhi_eq17,g_p1_rhi_d3s;static u32 g_p1_hc_q,g_p1_hc_p15,g_p1_hc_p16,g_p1_hc_ex1,g_p1_hc_ahi,g_p1_hc_aexg,g_p1_hc_alo,g_p1_hc_b4,g_p1_hc_b19,g_p1_hc_b20,g_p1_hc_b23,g_p1_hc_b24,g_p1_hc_eq17,g_p1_hc_d3s;static u64 g_p1_rlo_s2,g_p1_rlo_s3,g_p1_rlo_s4,g_p1_rhi_s2,g_p1_rhi_s3,g_p1_rhi_s4;static u32 g_p1_hc_s2,g_p1_hc_s3,g_p1_hc_s4;static u32 g_leaf_w15,g_leaf_w16;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}ALWAYS_INLINE u32 pp_popcnt32(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
LOCAL_NOINLINE u32 pp_naf_wt32(u32 x){u32 a=x,b=0u-x,ca=0u,cb=0u;
for(u32 i=0u;i<32u;i++){
if(a&1u){ca++;if(a&2u)a++;else a--;}a>>=1u;
if(b&1u){cb++;if(b&2u)b++;else b--;}b>>=1u;
}return(ca<cb)?ca:cb;}LOCAL_NOINLINE u32 pp_signed_from_mask(u32 mask,u32 m){u32 v=0u,bit=1u,sh=m;
for(u32 i=0u;i<32u;i++){
if(mask&bit){if(sh&1u)v+=bit;else v-=bit;sh>>=1u;}
bit<<=1u;}return v;}LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y){u32 x=0u;for(u32 b=0u;b<32u;b++)x|=(pp_popcnt32(y&g_pp_s0inv_rows[b])&1u)<<b;return x;}ALWAYS_INLINE u32 pp_hash(u32 x){x^=x>>16u;x+=x<<7u;x^=x>>11u;x+=x<<3u;x^=x>>15u;return x;}LOCAL_NOINLINE u32 pp_x3_get(u32 key){u32 idx=pp_hash(key)&511u;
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
u32 piv[32] __attribute__((aligned(32)))={0u};u8 rhs[32] __attribute__((aligned(32)))={0u};u32 ok=1u;
for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}
for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){
u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;
while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}
if(!row&&v)ok=0u;}}
if(ok)return 1u;}return 0u;}
LOCAL_NOINLINE u32 pp_find_w14_wit(u32 d,u32 T){u32 ndx=pp_enum_dg(T,0u,0u,0u,0u);for(u32 i=0u;i<ndx;i++){u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;if(c&1u)continue;if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;u32 cs=g^T;if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;u32 piv[32] __attribute__((aligned(32)))={0u};u8 rhs[32] __attribute__((aligned(32)))={0u};u32 ok=1u;for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}if(!row&&v)ok=0u;}}if(ok){u32 w=0u;for(u32 b=0u;b<32u;b++)if(piv[b]){u32 pr=piv[b]&~(1u<<b);if(((pp_popcnt32(pr&w)&1u)^(u32)rhs[b])!=0u)w|=1u<<b;}if(ds0_add(w,d)==T)return w;}}return 0u;}
#define PP_DS0_MAX_NODES 16384u
#define PP_DS0_MAX_COSETS 512u
#define PP_DS0_CALL_CAP 258u
#define PP_RING_RESTARTS 560u
#define PP_RING_HC_STEPS 256u
#define PP_RING_HC_CORES 1u
#define PP_RING_HC_MSTEP 16u
#define PP_RING_TOP_K 16u
#define PP_RING_POL1_PASSES 3u
#define PP_RING_POL1_CORES 2u
#define PP_RING_POL1_MSTEP 4u
#define PP_RING_FINAL_K 6u
#define PP_RING_POL2_PASSES 4u
#define PP_RING_POL2_CORES 4u
#define PP_RING_POL2_MSTEP 1u
#define PP_RING_VAL_CORES 64u
#define PP_RING_K6_MAX 64u
ALWAYS_INLINE u64 pp_sm64(u64*st){
u64 z=(*st+=0x9e3779b97f4a7c15ULL);
z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;
z=(z^(z>>27u))*0x94d049bb133111ebULL;
return z^(z>>31u);}
ALWAYS_INLINE u32 pp_add_c(u32 d,u32 dx,u32*mw,u32*vw){
u32 c=d^dx;if(c&1u)return 0u;
*mw=0u;*vw=0u;
for(u32 b=0u;b<31u;b++){
u32 db=(d>>b)&1u,cb=(c>>b)&1u,nc=(c>>(b+1u))&1u;
if(db==cb){if(nc!=db)return 0u;}else{*mw|=1u<<b;if(nc)*vw|=1u<<b;}}
return 1u;}
ALWAYS_INLINE u32 pp_gadd64(u64 B[32],u64 row){
for(u32 s=0u;s<32u;s++){
u32 c=31u-s;
if((row>>c)&1ULL){if(B[c])row^=B[c];else{B[c]=row;return 1u;}}}
return((row>>32u)&1ULL)==0ULL?1u:0u;}
ALWAYS_INLINE u32 pp_prop0(u32 dd,u32 dt,u32*zv_p,u32*zm_p,u32*uv_p,u32*um_p,u32 zq[64],u32 zl,u32 uq[64],u32 ul){
u32 zv=*zv_p,zm=*zm_p,uv=*uv_p,um=*um_p;
while(zl>0u||ul>0u){
while(zl>0u){
u32 i=zq[--zl],vi=(zv>>i)&1u;
if(i<31u&&!vi){u32 j=i+1u,b=1u<<j,rq=(dd>>j)&1u;if(zm&b){if(((zv>>j)&1u)!=rq)return 0u;}else{zm|=b;if(rq)zv|=b;if(zl<64u)zq[zl++]=j;}}
if(i>0u&&vi!=((dd>>i)&1u)){u32 j=i-1u,b=1u<<j;if(zm&b){if(!(zv&b))return 0u;}else{zm|=b;zv|=b;if(zl<64u)zq[zl++]=j;}}
for(u32 ui=0u;ui<32u;ui++){
u32 row=g_pp_ht_ab[4096u+ui];if(!((row>>i)&1u))continue;
u32 ub=1u<<ui,a=0u,cnt=0u,uk=0u;
for(u32 zj=0u;zj<32u;zj++){if(!((row>>zj)&1u))continue;u32 zb=1u<<zj;if(zm&zb)a^=(zv>>zj)&1u;else{uk=zj;cnt++;}}
if(um&ub){a^=(uv>>ui)&1u;if(!cnt){if(a)return 0u;}else if(cnt==1u){u32 zb=1u<<uk;zm|=zb;if(a)zv|=zb;if(zl<64u)zq[zl++]=uk;}}
else if(!cnt){um|=ub;if(a)uv|=ub;if(ul<64u)uq[ul++]=ui;}}}
while(ul>0u){
u32 i=uq[--ul],vi=(uv>>i)&1u;
if(i<31u&&!vi){u32 j=i+1u,b=1u<<j,rq=(dt>>j)&1u;if(um&b){if(((uv>>j)&1u)!=rq)return 0u;}else{um|=b;if(rq)uv|=b;if(ul<64u)uq[ul++]=j;}}
if(i>0u&&vi!=((dt>>i)&1u)){u32 j=i-1u,b=1u<<j;if(um&b){if(!(uv&b))return 0u;}else{um|=b;uv|=b;if(ul<64u)uq[ul++]=j;}}
u32 row=g_pp_ht_ab[4096u+i],a=vi,cnt=0u,uk=0u;
for(u32 zj=0u;zj<32u;zj++){if(!((row>>zj)&1u))continue;u32 zb=1u<<zj;if(zm&zb)a^=(zv>>zj)&1u;else{uk=zj;cnt++;}}
if(!cnt){if(a)return 0u;}else if(cnt==1u){u32 zb=1u<<uk;zm|=zb;if(a)zv|=zb;if(zl<64u)zq[zl++]=uk;}}}
*zv_p=zv;*zm_p=zm;*uv_p=uv;*um_p=um;return 1u;}
LOCAL_NOINLINE u32 pp_solve_fv6_cube(u32 d,u32 T,u32*out_fm,u32*out_fv1,u32*out_tot){
u32 stk_zv[64] __attribute__((aligned(32)));u32 stk_zm[64] __attribute__((aligned(32)));
u32 stk_uv[64] __attribute__((aligned(32)));u32 stk_um[64] __attribute__((aligned(32)));
u32 zq[64] __attribute__((aligned(32))),uq[64] __attribute__((aligned(32)));
u32 dd=d^(d<<1u),dt=T^(T<<1u);
u32 iz=d&1u,im=1u,iu=T&1u,inm=1u;
zq[0]=0u;uq[0]=0u;
if(!pp_prop0(dd,dt,&iz,&im,&iu,&inm,zq,1u,uq,1u)){*out_fm=0u;*out_fv1=0u;*out_tot=0u;return 0u;}
stk_zv[0]=iz;stk_zm[0]=im;stk_uv[0]=iu;stk_um[0]=inm;
u32 sp=1u,nc=0u,tot=0u,s1_all=0xffffffffu,s0_all=0u;
for(u32 node=0u;node<PP_DS0_MAX_NODES&&sp>0u&&nc<PP_DS0_MAX_COSETS;node++){
sp--;u32 cz=stk_zv[sp],cm=stk_zm[sp],cu=stk_uv[sp],cum=stk_um[sp];
if(cm==0xffffffffu){
if(cum!=0xffffffffu)continue;
u32 mw=0u,vw=0u,mg=0u,vg=0u;
if(!pp_add_c(d,cz,&mw,&vw)||!pp_add_c(T,s0(cz),&mg,&vg))continue;
u64 B[32] __attribute__((aligned(32)));for(u32 i=0u;i<32u;i++)B[i]=0ULL;
u32 ok=1u;
for(u32 i=0u;i<32u&&ok;i++)if((mw>>i)&1u)ok=pp_gadd64(B,(1ULL<<i)|((u64)((vw>>i)&1u)<<32u));
for(u32 i=0u;i<32u&&ok;i++)if((mg>>i)&1u)ok=pp_gadd64(B,(u64)g_pp_ht_ab[4096u+i]|((u64)((vg>>i)&1u)<<32u));
if(!ok)continue;
for(u32 x=0u;x<32u;x++)if(B[x])for(u32 r=x+1u;r<32u;r++)if((B[r]>>x)&1ULL)B[r]^=B[x];
u32 base=0u,free_m=0u,dim=0u;
for(u32 x=0u;x<32u;x++){
if(B[x]){if((B[x]>>32u)&1ULL)base|=1u<<x;}
else{u32 v=1u<<x;for(u32 p=0u;p<32u;p++)if(B[p]&&((B[p]>>x)&1ULL))v|=1u<<p;free_m|=v;dim++;}}
u32 fm_i=~free_m;
tot+=(dim<32u)?(1u<<dim):0xffffffffu;nc++;
s1_all&=(base&fm_i);s0_all|=(base|(~fm_i));
continue;}
u32 pk=0u,rem=~cm;while((rem&1u)==0u){rem>>=1u;pk++;}
u32 bt=1u<<pk;
for(u32 br=0u;br<2u;br++){
u32 nz=br?(cz|bt):cz,nm=cm|bt,nu=cu,num=cum;
zq[0]=pk;
if(pp_prop0(dd,dt,&nz,&nm,&nu,&num,zq,1u,uq,0u)&&sp<64u){
stk_zv[sp]=nz;stk_zm[sp]=nm;stk_uv[sp]=nu;stk_um[sp]=num;sp++;}}}
*out_fm=nc?(s1_all|(~s0_all)):0u;
*out_fv1=nc?s1_all:0u;
*out_tot=tot;
return nc?1u:0u;}
ALWAYS_INLINE u64 pp_build_dp(u32 caL,u32 ceL,u32 me,u32 ve){
u32 d0[32] __attribute__((aligned(32)));u32 d1[32] __attribute__((aligned(32)));
u64 tot=0ULL;
for(u32 w31=0u;w31<2u;w31++){
for(u32 st=0u;st<32u;st++)d0[st]=1u;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;
u32*rp=(step&1u)?d1:d0;u32*wp=(step&1u)?d0:d1;
u32 cab=(caL>>b)&1u,ceb=(ceL>>b)&1u,cx=(g_pp_core_xa>>b)&1u,cm=(me>>b)&1u,rm=(ve>>b)&1u;
for(u32 st=0u;st<32u;st++){
u32 ca_c=st&1u,ce_c=(st>>1u)&1u,s0v=(st>>2u)&1u,s1v=(st>>3u)&1u,s2v=(st>>4u)&1u;
u32 f=2u;
if(b==31u)f=w31;else if(b==24u)f=s0v^w31;else if(b==14u||b==20u||b==29u)f=s1v^w31^1u;else if(b==8u)f=s2v^w31;else if(b==27u)f=s2v^w31^1u;
u32 acc=0u,lo=(f<2u)?f:0u,hi=(f<2u)?f:1u;
for(u32 wb=lo;wb<=hi;wb++){
u32 sa=cab+wb+ca_c;if(cx&&((sa&1u)!=1u))continue;
u32 se=ceb+wb+ce_c;if(cm&&((se&1u)!=rm))continue;
u32 ns0=s0v,ns1=s1v,ns2=s2v;
if(b==1u)ns0=wb;
if(b==24u)ns0=0u;
if(b==3u||b==16u||b==22u)ns1=wb;
if(b==14u||b==20u||b==29u)ns1=0u;
if(b==6u||b==10u)ns2=wb;
if(b==8u||b==27u)ns2=0u;
acc+=rp[(sa>>1u)|((se>>1u)<<1u)|(ns0<<2u)|(ns1<<3u)|(ns2<<4u)];}
wp[st]=acc;}}
tot+=(u64)d0[0];}
return tot;}
ALWAYS_INLINE void bool_unpack_r42_outer_0(void);
ALWAYS_INLINE u64 pp_ring_score_n(const u32*A0,const u32*AL15,const u32*E0,const u32*EL15,const u32*EL14,const u32*AL14,const u32*whi,u32 nc,u32 mstep,u32 rca,u32 rce,const u32 k6w[64],u32 nm,u32 me11,u32 ve11,u32 me12,u32 ve12){
u64 s1=0ULL,s2=0ULL;
for(u32 ci=0u;ci<nc;ci++){
u32 a16=A0[ci],al15=AL15[ci],e16=E0[ci],el15=EL15[ci],el14=EL14[ci],al14=AL14[ci],wr=whi[ci];
u32 A18=rca+wr,E18=rce+wr;
u32 T1L=A18-S0(a16)-MAJ(a16,al15,al14),AL13=E18-T1L,EL13=T1L-S1(e16)-CH(e16,el15,el14)-(SHA256_K_18+wr);
u64 g11=0ULL,g12=0ULL;
for(u32 m=0u;m<nm;m+=mstep){
u32 dd=k6w[m]-g_pp_w_m1,aL=a16+dd,eL=e16+dd;
u32 t1L=EL13+S1(eL)+CH(eL,el15,el14)+SHA256_K_18;
u32 caL=t1L+S0(aL)+MAJ(aL,al15,al14),ceL=AL13+t1L;
g11+=pp_build_dp(caL,ceL,me11,ve11);
g12+=pp_build_dp(caL,ceL,me12,ve12);}
s1+=g12*(u64)mstep;s2+=g11*(u64)mstep;}
return s1+s2;}
LOCAL_NOINLINE void pp_optimize_ring(u32*out_ca,u32*out_ce){
u32 r11_dk=((g_pp_dk>>11u)|(g_pp_dk<<21u));
u32 me11=g_pp_core_me4_2q,ve11=g_pp_core_ve4_2q;
u32 me12=g_pp_core_me4_2q|r11_dk,ve12=g_pp_core_ve4_2q|r11_dk;
u32 v4=(1u<<4u)|(1u<<23u),v2=(1u<<2u)|(1u<<21u)|(1u<<30u);
u32 single=g_pp_k6_sup&~(v4|v2),k6[6] __attribute__((aligned(32)));u32 nk=0u;
for(u32 b=0u;b<32u&&nk<4u;b++)if((single>>b)&1u)k6[nk++]=1u<<b;
if((g_pp_k6_sup&v4)==v4&&nk<6u)k6[nk++]=v4;
if((g_pp_k6_sup&v2)==v2&&nk<6u)k6[nk++]=v2;
u32 nm=(1u<<nk);if(nm>PP_RING_K6_MAX)nm=PP_RING_K6_MAX;
u32 k6w[64] __attribute__((aligned(32)));
for(u32 m=0u;m<nm;m++){u32 w=g_pp_w_m1;for(u32 b=0u;b<nk;b++)if((m>>b)&1u)w^=k6[b];k6w[m]=w;}
u64 sv0=g_ts_0,sv1=g_ts_1;
u32 sa=g_in_A17,sd=g_in_db,sg=g_in_gb,sh=g_in_hb,se=g_in_ER15,sl=g_in_AL15;
g_ts_0=0ULL;g_ts_1=0ULL;bool_unpack_r42_outer_0();
u32 vlo[6] __attribute__((aligned(32)))={g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15};
g_ts_0=~0ULL;g_ts_1=~0ULL;bool_unpack_r42_outer_0();
u32 vhi[6] __attribute__((aligned(32)))={g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15};
g_ts_0=sv0;g_ts_1=sv1;g_in_A17=sa;g_in_db=sd;g_in_gb=sg;g_in_hb=sh;g_in_ER15=se;g_in_AL15=sl;
u32 pm[6] __attribute__((aligned(32))),pv[6] __attribute__((aligned(32)));
for(u32 i=0u;i<6u;i++)pm[i]=~(vlo[i]^vhi[i]);
pv[0]=vlo[0]|g_pp_ring_apm|g_pp_cg25_val_u0;
pv[1]=vlo[1]|g_pp_core_a1_19;
pv[2]=vlo[2]|g_pp_core_e1_20|g_pp_cg25_val_u2;
pv[3]=vlo[3]|g_pp_core_e1_19;
pv[4]=vlo[4]|g_pp_cg25_mask_u4;
pv[5]=vlo[5];
u64 coh_salt[3] __attribute__((aligned(32)))={0xC0000001ULL,0xC0000102ULL,0xC0000203ULL};
u32 tA0[4] __attribute__((aligned(32))),tAL15[4] __attribute__((aligned(32))),tE0[4] __attribute__((aligned(32))),tEL15[4] __attribute__((aligned(32))),tEL14[4] __attribute__((aligned(32))),tAL14[4] __attribute__((aligned(32))),twh[4] __attribute__((aligned(32)));
for(u32 ci=0u;ci<4u;ci++){
u64 cr=0x42694269ULL^coh_salt[ci%3u]^((u64)(ci+1u)*0x94d049bb133111ebULL);
tA0[ci]=((u32)pp_sm64(&cr)&~pm[0])|pv[0];tAL15[ci]=((u32)pp_sm64(&cr)&~pm[1])|pv[1];
tE0[ci]=((u32)pp_sm64(&cr)&~pm[2])|pv[2];tEL15[ci]=((u32)pp_sm64(&cr)&~pm[3])|pv[3];
tEL14[ci]=(((u32)pp_sm64(&cr)&~pm[4])|pv[4])^g_pp_de15_xor;tAL14[ci]=((u32)pp_sm64(&cr)&~pm[5])|pv[5];
twh[ci]=g_pp_w18[ci&3u];}
u32 top_ca[PP_RING_TOP_K] __attribute__((aligned(32)));
u32 top_ce[PP_RING_TOP_K] __attribute__((aligned(32)));
u64 top_sc[PP_RING_TOP_K] __attribute__((aligned(32)));
for(u32 i=0u;i<PP_RING_TOP_K;i++){top_ca[i]=0u;top_ce[i]=0u;top_sc[i]=0ULL;}
for(u32 rs=0u;rs<PP_RING_RESTARTS;rs++){
u64 rng=0x69426901ULL^((u64)(rs+1u)*0x9e3779b97f4a7c15ULL);
u32 ca=(u32)pp_sm64(&rng),ce=(u32)pp_sm64(&rng);
u64 cur=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_HC_CORES,PP_RING_HC_MSTEP,ca,ce,k6w,nm,me11,ve11,me12,ve12);
for(u32 st=0u;st<PP_RING_HC_STEPS;st++){
u32 mv=(u32)pp_sm64(&rng),bt=1u<<((mv>>4u)&31u),nca=ca,nce=ce;
u32 kind=mv&7u;
if(kind==0u)nca^=bt;else if(kind==1u)nce^=bt;
else if(kind==2u){nca+=bt;nce+=bt;}else if(kind==3u){nca-=bt;nce-=bt;}
else if(kind==4u){nca^=bt;nce^=bt;}else if(kind==5u)nca+=bt;
else if(kind==6u)nce+=bt;else{nca^=1u<<((mv>>9u)&31u);nce^=1u<<((mv>>14u)&31u);}
u64 sc=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_HC_CORES,PP_RING_HC_MSTEP,nca,nce,k6w,nm,me11,ve11,me12,ve12);
if(sc>cur){ca=nca;ce=nce;cur=sc;}}
u32 wi=0u;for(u32 i=1u;i<PP_RING_TOP_K;i++)if(top_sc[i]<top_sc[wi])wi=i;
if(cur>top_sc[wi]){top_sc[wi]=cur;top_ca[wi]=ca;top_ce[wi]=ce;}}
u32 fin_ca[PP_RING_FINAL_K] __attribute__((aligned(32)));
u32 fin_ce[PP_RING_FINAL_K] __attribute__((aligned(32)));
u64 fin_sc[PP_RING_FINAL_K] __attribute__((aligned(32)));
for(u32 i=0u;i<PP_RING_FINAL_K;i++){fin_ca[i]=0u;fin_ce[i]=0u;fin_sc[i]=0ULL;}
for(u32 ti=0u;ti<PP_RING_TOP_K;ti++){
u32 ca=top_ca[ti],ce=top_ce[ti];
u64 cur=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_POL1_CORES,PP_RING_POL1_MSTEP,ca,ce,k6w,nm,me11,ve11,me12,ve12);
for(u32 p=0u;p<PP_RING_POL1_PASSES;p++){
u32 imp=0u;
for(u32 k=0u;k<32u;k++){
u32 bt=1u<<k;
u32 cA[6] __attribute__((aligned(32)))={ca^bt,ca,ca+bt,ca-bt,ca+bt,ca};
u32 cE[6] __attribute__((aligned(32)))={ce,ce^bt,ce+bt,ce-bt,ce,ce+bt};
for(u32 q=0u;q<6u;q++){
u64 sc=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_POL1_CORES,PP_RING_POL1_MSTEP,cA[q],cE[q],k6w,nm,me11,ve11,me12,ve12);
if(sc>cur){ca=cA[q];ce=cE[q];cur=sc;imp=1u;}}}
if(!imp)break;}
u32 wi=0u;for(u32 i=1u;i<PP_RING_FINAL_K;i++)if(fin_sc[i]<fin_sc[wi])wi=i;
if(cur>fin_sc[wi]){fin_sc[wi]=cur;fin_ca[wi]=ca;fin_ce[wi]=ce;}}
for(u32 fi=0u;fi<PP_RING_FINAL_K;fi++){
u32 ca=fin_ca[fi],ce=fin_ce[fi];
u64 cur=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_POL2_CORES,PP_RING_POL2_MSTEP,ca,ce,k6w,nm,me11,ve11,me12,ve12);
for(u32 p=0u;p<PP_RING_POL2_PASSES;p++){
u32 imp=0u;
for(u32 k=0u;k<32u;k++){
u32 bt=1u<<k;
u32 cA[6] __attribute__((aligned(32)))={ca^bt,ca,ca+bt,ca-bt,ca+bt,ca};
u32 cE[6] __attribute__((aligned(32)))={ce,ce^bt,ce+bt,ce-bt,ce,ce+bt};
for(u32 q=0u;q<6u;q++){
u64 sc=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_POL2_CORES,PP_RING_POL2_MSTEP,cA[q],cE[q],k6w,nm,me11,ve11,me12,ve12);
if(sc>cur){ca=cA[q];ce=cE[q];cur=sc;imp=1u;}}}
if(!imp)break;}
fin_ca[fi]=ca;fin_ce[fi]=ce;}
u32 best_ca=fin_ca[0],best_ce=fin_ce[0];u64 best_val=0ULL;
for(u32 fi=0u;fi<PP_RING_FINAL_K;fi++){
u64 acc=0ULL;
for(u32 ci=0u;ci<PP_RING_VAL_CORES;ci++){
u64 vr=0x69420001ULL^coh_salt[ci%3u]^((u64)(ci+1u)*0x94d049bb133111ebULL);
u32 vA0=((u32)pp_sm64(&vr)&~pm[0])|pv[0],vAL15=((u32)pp_sm64(&vr)&~pm[1])|pv[1];
u32 vE0=((u32)pp_sm64(&vr)&~pm[2])|pv[2],vEL15=((u32)pp_sm64(&vr)&~pm[3])|pv[3];
u32 vEL14=(((u32)pp_sm64(&vr)&~pm[4])|pv[4])^g_pp_de15_xor,vAL14=((u32)pp_sm64(&vr)&~pm[5])|pv[5];
u32 vwh=g_pp_w18[ci&3u];
acc+=pp_ring_score_n(&vA0,&vAL15,&vE0,&vEL15,&vEL14,&vAL14,&vwh,1u,1u,fin_ca[fi],fin_ce[fi],k6w,nm,me11,ve11,me12,ve12);}
if(acc>best_val){best_val=acc;best_ca=fin_ca[fi];best_ce=fin_ce[fi];}}
*out_ca=best_ca;*out_ce=best_ce;}
LOCAL_NOINLINE u32 pp_find_ds0_wit_exact(u32 d,u32 T){
u32 stk_zv[64] __attribute__((aligned(32)));u32 stk_zm[64] __attribute__((aligned(32)));
u32 stk_uv[64] __attribute__((aligned(32)));u32 stk_um[64] __attribute__((aligned(32)));
u32 zq[64] __attribute__((aligned(32))),uq[64] __attribute__((aligned(32)));
u32 dd=d^(d<<1u),dt=T^(T<<1u);
u32 iz=d&1u,im=1u,iu=T&1u,inm=1u;
zq[0]=0u;uq[0]=0u;
if(!pp_prop0(dd,dt,&iz,&im,&iu,&inm,zq,1u,uq,1u))return 0u;
stk_zv[0]=iz;stk_zm[0]=im;stk_uv[0]=iu;stk_um[0]=inm;
u32 sp=1u;
for(u32 node=0u;node<PP_DS0_MAX_NODES&&sp>0u;node++){
sp--;u32 cz=stk_zv[sp],cm=stk_zm[sp],cu=stk_uv[sp],cum=stk_um[sp];
if(cm==0xffffffffu){
if(cum!=0xffffffffu)continue;
u32 mw=0u,vw=0u,mg=0u,vg=0u;
if(!pp_add_c(d,cz,&mw,&vw)||!pp_add_c(T,s0(cz),&mg,&vg))continue;
u64 B[32] __attribute__((aligned(32)));for(u32 i=0u;i<32u;i++)B[i]=0ULL;
u32 ok=1u;
for(u32 i=0u;i<32u&&ok;i++)if((mw>>i)&1u)ok=pp_gadd64(B,(1ULL<<i)|((u64)((vw>>i)&1u)<<32u));
for(u32 i=0u;i<32u&&ok;i++)if((mg>>i)&1u)ok=pp_gadd64(B,(u64)g_pp_ht_ab[4096u+i]|((u64)((vg>>i)&1u)<<32u));
if(!ok)continue;
for(u32 x=0u;x<32u;x++)if(B[x])for(u32 r=x+1u;r<32u;r++)if((B[r]>>x)&1ULL)B[r]^=B[x];
u32 base=0u;
for(u32 x=0u;x<32u;x++)if(B[x]&&((B[x]>>32u)&1ULL))base|=1u<<x;
if(ds0_add(base,d)==T)return base;
continue;}
u32 pk=0u,rem=~cm;while((rem&1u)==0u){rem>>=1u;pk++;}
u32 bt=1u<<pk;
for(u32 br=0u;br<2u;br++){
u32 nz=br?(cz|bt):cz,nm=cm|bt,nu=cu,num=cum;
zq[0]=pk;
if(pp_prop0(dd,dt,&nz,&nm,&nu,&num,zq,1u,uq,0u)&&sp<64u){
stk_zv[sp]=nz;stk_zm[sp]=nm;stk_uv[sp]=nu;stk_um[sp]=num;sp++;}}}
return 0u;}

LOCAL_NOINLINE void pp_derive_tsh_table(void){
for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}
u32 np=0u,neg4=0u-g_pp_dw_m4;
for(u32 k=0u;k<31u&&np<512u;k++){
u32 dp=1u<<k,dn=0u-dp;u32 vs[64] __attribute__((aligned(32))),wp[64] __attribute__((aligned(32))),wn[64] __attribute__((aligned(32)));u16 cp[64] __attribute__((aligned(32))),cn[64] __attribute__((aligned(32)));u32 nv=0u;
u32 st=SHA256_IV_5^(k*0x9e3779b9u);
for(u32 i=0u;i<2048u;i++){st=pp_xs32(st);u32 sp=ds0_add(st,dp),f=64u;for(u32 j=0u;j<nv;j++)if(vs[j]==sp){f=j;break;}if(f<64u){if(cp[f]<65535u)cp[f]++;}else if(nv<64u){vs[nv]=sp;wp[nv]=st;wn[nv]=0u;cp[nv]=1u;cn[nv]=0u;nv++;}}
for(u32 i=0u;i<2048u;i++){st=pp_xs32(st);u32 sn=ds0_add(st,dn);for(u32 j=0u;j<nv;j++)if(vs[j]==sn){if(cn[j]==0u)wn[j]=st;if(cn[j]<65535u)cn[j]++;break;}}
for(u32 j=0u;j<nv&&np<512u;j++){
if(cp[j]>=64u&&cn[j]>=64u&&(vs[j]&0xFFFFu)==0u&&vs[j]!=0u){
if((dp==4u&&(wp[j]&4u)!=0u)||(dn==0xFFFFFFFCu&&(wn[j]&4u)!=4u))continue;
u32 fm0=0u,fv0=0u,c0=0u,fm1=0u,fv1=0u,c1=0u;
u32 ok0=pp_solve_fv6_cube(dp,vs[j],&fm0,&fv0,&c0);
u32 ok1=pp_solve_fv6_cube(dn,vs[j],&fm1,&fv1,&c1);
if(ok0&&ok1&&c0>0u&&c1>0u&&(c0>>24u)+(c1>>24u)>=1u){
g_pp_ht_k[np]=vs[j];g_pp_ht_ab[np]=dp;g_pp_ht_ab[512u+np]=dn;g_pp_ht_ab[1024u+np]=c0+c1;
g_pp_ht_ab[1536u+np]=wp[j];g_pp_ht_ab[2048u+np]=wn[j];np++;}}}}
for(u32 bi=0u;bi<32u;bi++){
u32 base=bi*R42_NSH;
g_pp_tsh_sh[base]=0u;g_pp_tsh_d7_0[base]=0u;g_pp_tsh_d7_1[base]=0u;g_pp_tsh_w7_0[base]=0u;g_pp_tsh_w7_1[base]=0u;g_pp_tsh_w6[base]=g_pp_wf_wit[bi];
u32 _fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;
u32 d15=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);
u32 sel[2] __attribute__((aligned(32)));u64 sc_sel[2] __attribute__((aligned(32)));
for(u32 q=0u;q<2u;q++){sel[q]=np;sc_sel[q]=0ULL;}
for(u32 i=0u;i<np;i++){
u32 shv=g_pp_ht_k[i],d6=(0u-d15)-shv,fm=0u,fv=0u,c6=0u;
if(!pp_solve_fv6_cube(d6,neg4,&fm,&fv,&c6)||c6==0u)continue;
u64 sc=(u64)c6*(u64)g_pp_ht_ab[1024u+i];
u32 dup=0u;
for(u32 q=0u;q<2u;q++){if(sel[q]<np&&g_pp_ht_k[sel[q]]==shv){dup=1u;if(sc>sc_sel[q]){sel[q]=i;sc_sel[q]=sc;}break;}}
if(dup)continue;
u32 pos=2u;for(u32 q=0u;q<2u;q++){if(sc>sc_sel[q]){pos=q;break;}}
if(pos<2u){for(u32 q=1u;q>pos;q--){sel[q]=sel[q-1u];sc_sel[q]=sc_sel[q-1u];}sel[pos]=i;sc_sel[pos]=sc;}}
if(sel[0]<np&&sel[1]<np&&g_pp_ht_k[sel[0]]>g_pp_ht_k[sel[1]]){u32 tmp=sel[0];sel[0]=sel[1];sel[1]=tmp;}
for(u32 q=0u;q<2u;q++){
u32 si=q+1u,idx=sel[q];
if(idx<np){g_pp_tsh_sh[base+si]=g_pp_ht_k[idx];g_pp_tsh_d7_0[base+si]=g_pp_ht_ab[idx];g_pp_tsh_d7_1[base+si]=g_pp_ht_ab[512u+idx];g_pp_tsh_w7_0[base+si]=g_pp_ht_ab[1536u+idx];g_pp_tsh_w7_1[base+si]=g_pp_ht_ab[2048u+idx];}
else{g_pp_tsh_sh[base+si]=0u;g_pp_tsh_d7_0[base+si]=0u;g_pp_tsh_d7_1[base+si]=0u;g_pp_tsh_w7_0[base+si]=0u;g_pp_tsh_w7_1[base+si]=0u;}}}
for(u32 bi=0u;bi<32u;bi++){
u32 base=bi*R42_NSH,_fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;
u32 d15=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);
for(u32 q=0u;q<2u;q++){
u32 si=q+1u,shv=g_pp_tsh_sh[base+si],dp=g_pp_tsh_d7_0[base+si];
if(shv!=0u||dp!=0u){
u32 d6=(0u-d15)-shv;
g_pp_tsh_w6[base+si]=pp_find_ds0_wit_exact(d6,neg4);
}else{g_pp_tsh_w6[base+si]=g_pp_wf_wit[bi];}}}}
LOCAL_NOINLINE void pp_derive_f6_aff_table(void){
static const u32 ks[4]={5u,10u,15u,20u};
u32 T=0u-g_pp_dw_m4;
for(u32 i=4224u;i<4416u;i++)g_pp_ht_ab[i]=0u;
for(u32 i=8192u;i<15872u;i++)g_pp_ht_ab[i]=0u;
for(u32 b01=0u;b01<32u;b01++){
u32 fam=(b01>>4u)&1u;
u32 d15=(fam?g_pp_d15_b1:g_pp_d15_b0)+(((b01>>3u)&1u)<<25u)+(((b01>>2u)&1u)<<23u)+(((b01>>1u)&1u)<<21u)+((b01&1u)<<19u);
for(u32 si=0u;si<3u;si++){u32 bi=b01*3u+si;g_pp_ht_ab[4128u+bi]=(0u-d15)-g_pp_tsh_sh[bi];}}
u32 st_b[33],st_c[33],st_g[33],sp=0u;
st_b[sp]=0u;st_c[sp]=0u;st_g[sp]=0u;sp++;
while(sp>0u){
sp--;u32 b=st_b[sp],c=st_c[sp],g=st_g[sp];
if(b==32u){
u32 dx=0u;for(u32 r=0u;r<32u;r++)dx|=(pp_popcnt32(g&g_pp_s0inv_rows[r])&1u)<<r;
u32 cs=g^T;
for(u32 bi=0u;bi<96u;bi++){
u32 d=g_pp_ht_ab[4128u+bi],cd=dx^d;
if(cd&1u)continue;
if((((~d&~cd&(cd>>1u))|(d&cd&~(cd>>1u)))&0x7fffffffu)!=0u)continue;
u32 piv[32]={0u};u8 rhs[32]={0u};u32 ok=1u;
for(u32 k=0u;k<31u;k++){u32 db=(d>>k)&1u,cb=(cd>>k)&1u,cn=(cd>>(k+1u))&1u;if(db!=cb){piv[k]=1u<<k;rhs[k]=(u8)cn;}}
for(u32 k=0u;k<31u&&ok;k++){u32 tb=(T>>k)&1u,cb=(cs>>k)&1u,cn=(cs>>(k+1u))&1u;if(tb!=cb){u32 row=g_pp_ht_ab[4096u+k];u8 v=(u8)cn;while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}if(!row&&v)ok=0u;}}
if(!ok)continue;
u32 fb[32],nf=0u;for(u32 k=0u;k<32u;k++)if(!piv[k])fb[nf++]=k;
for(u32 m=0u;m<(1u<<nf);m++){
u32 w=0u;for(u32 k=0u;k<nf;k++)if((m>>k)&1u)w|=1u<<fb[k];
for(u32 k=0u;k<32u;k++)if(piv[k]){u32 pr=piv[k]&~(1u<<k);if(((pp_popcnt32(pr&w)&1u)^(u32)rhs[k])!=0u)w|=1u<<k;}
if(ds0_add(w,d)==T){
if(!g_pp_ht_ab[4320u+bi]){g_pp_ht_ab[4224u+bi]=w;g_pp_ht_ab[4320u+bi]=1u;}
else{u32 df=w^g_pp_ht_ab[4224u+bi];for(u32 s=0u;s<4u;s++){u32 nb=ks[s],v=df&((1u<<nb)-1u),bo=8192u+bi*80u+s*20u;for(u32 q=nb;q-->0u;)if((v>>q)&1u){u32 bv=g_pp_ht_ab[bo+q];if(bv)v^=bv;else{g_pp_ht_ab[bo+q]=v;break;}}}}}}}
continue;}
u32 ti=(T>>b)&1u,ng=g|((ti^c)<<b);
if(ti==0u&&c==0u){st_b[sp]=b+1u;st_c[sp]=0u;st_g[sp]=ng;sp++;}
else if(ti==1u&&c==1u){st_b[sp]=b+1u;st_c[sp]=1u;st_g[sp]=ng;sp++;}
else{st_b[sp]=b+1u;st_c[sp]=0u;st_g[sp]=ng;sp++;st_b[sp]=b+1u;st_c[sp]=1u;st_g[sp]=ng;sp++;}}
for(u32 bi=0u;bi<96u;bi++){
u32 w0=g_pp_ht_ab[4224u+bi],acc[20]={0u};u8 acc_r[20]={0u};
for(u32 s=0u;s<4u;s++){
u32 nb=ks[s],bo=8192u+bi*80u+s*20u,M[20],pivc[20],isp[20]={0u},nr=0u;
for(u32 q=nb;q-->0u;){u32 bv=g_pp_ht_ab[bo+q];if(bv)M[nr++]=bv;}
u32 cr=0u;
for(u32 c=nb;c-->0u&&cr<nr;){
u32 p=nr;for(u32 r=cr;r<nr;r++)if((M[r]>>c)&1u){p=r;break;}
if(p==nr)continue;
u32 t=M[cr];M[cr]=M[p];M[p]=t;
for(u32 r=0u;r<nr;r++)if(r!=cr&&((M[r]>>c)&1u))M[r]^=M[cr];
pivc[cr]=c;isp[c]=1u;cr++;}
u32 mp=(s==0u)?1u:2u,cnt=0u,ar=0u;
for(u32 f=0u;f<nb&&cnt<mp;f++)if(!isp[f]){
u32 mk=1u<<f;for(u32 r=0u;r<cr;r++)if((M[r]>>f)&1u)mk|=1u<<pivc[r];
u32 rv=pp_popcnt32(mk&w0)&1u,tm=mk,tr=rv,ind=0u;
for(u32 q=nb;q-->0u;)if((tm>>q)&1u){if(acc[q]){tm^=acc[q];tr^=(u32)acc_r[q];}else{acc[q]=tm;acc_r[q]=(u8)tr;ind=1u;break;}}
if(ind){g_pp_f6_am[bi*8u+s*2u+cnt]=mk;ar|=rv<<cnt;cnt++;}}
for(u32 f=cnt;f<2u;f++)g_pp_f6_am[bi*8u+s*2u+f]=0u;
g_pp_f6_na[bi*4u+s]=(u8)cnt;g_pp_f6_ar[bi*4u+s]=(u8)ar;}}}
LOCAL_NOINLINE void preprocess_derive_05fe_constants(void){
u32 dk=1u<<31u;u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),x3=s0(x2),y3=s1(x2);
u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));
g_pp_dk=dk;g_pp_dw_m1=x1;g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u;
g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk;
g_pp_core_de18=dk-g_pp_core_e1_20;g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk;
g_pp_core_ve4=g_pp_core_m_e19&~g_pp_core_e1_20;g_pp_core_me4=(g_pp_core_ve4|g_pp_core_e2_20)|r11_dk;
g_pp_core_ve4_2q=g_pp_core_ve4&~r11_dk;g_pp_core_me4_2q=g_pp_core_me4&~r11_dk;
g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20;
g_pp_de15_xor=dk^g_pp_core_e1_20;g_pp_s1_de15_xor=S1(g_pp_de15_xor);
{u32 aug_l[32] __attribute__((aligned(32)));u32 aug_r[32] __attribute__((aligned(32)));
for(u32 r=0u;r<32u;r++){aug_l[r]=0u;aug_r[r]=1u<<r;}
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)aug_l[r]|=((col>>r)&1u)<<j;}
for(u32 c=0u;c<32u;c++){
u32 pv=c;while(pv<32u&&!((aug_l[pv]>>c)&1u))pv++;
if(pv!=c&&pv<32u){u32 tl=aug_l[c];aug_l[c]=aug_l[pv];aug_l[pv]=tl;u32 tr=aug_r[c];aug_r[c]=aug_r[pv];aug_r[pv]=tr;}
for(u32 r=0u;r<32u;r++)if(r!=c&&((aug_l[r]>>c)&1u)){aug_l[r]^=aug_l[c];aug_r[r]^=aug_r[c];}}
for(u32 r=0u;r<32u;r++)g_pp_s0inv_rows[r]=aug_r[r];}
for(u32 m=0u;m<8u;m++)g_pp_img[m]=pp_signed_from_mask(y1,m);
for(u32 i=0u;i<512u;i++){g_pp_x3_k[i]=0u;g_pp_x3_v[i]=0u;}
for(u32 i=0u;i<256u;i++){g_pp_y3_k[i]=0u;g_pp_y3_v[i]=0u;}
for(u32 j=0u;j<256u;j++){u32 d=pp_signed_from_mask(x3,j);g_pp_x3[j]=d;u32 idx=pp_hash(d)&511u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl]){g_pp_x3_k[sl]=d;g_pp_x3_v[sl]=(u16)(j+1u);break;}}}
for(u32 k=0u;k<128u;k++){u32 d=pp_signed_from_mask(y3,k)-dk;g_pp_y3[k]=d;u32 idx=pp_hash(d)&255u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl]){g_pp_y3_k[sl]=d;g_pp_y3_v[sl]=(u16)(k+1u);break;}}}
u32 best_d2=0u,best_ad2=~0u,best_neg2=1u,best_gm2=0u;
for(u32 m=0u;m<8u;m++){
u32 d2=pp_signed_from_mask(x2,m),t_0=0u-d2,sm=SHA256_IV_1,ok=0u;
for(u32 it=0u;it<4096u;it++){sm=pp_xs32(sm);if(ds0_add(sm&~x1,g_pp_dw_m1)==t_0){ok=1u;break;}}
if(!ok)continue;
u32 neg=(d2&dk)?1u:0u,ad=neg?(0u-d2):d2;
if(ad>best_ad2||(ad==best_ad2&&neg>best_neg2))continue;
for(u32 ii=0u;ii<32768u;ii++)g_pp_ht_c[ii]=0u;
u32 sp=SHA256_IV_4,gm=0u;
for(u32 it=0u;it<4194304u;it++){sp=pp_xs32(sp);u32 t3=0u-ds0_add(sp,d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(sp,d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u){g_pp_ht_c[sl]++;if((u32)g_pp_ht_c[sl]>gm)gm=(u32)g_pp_ht_c[sl];}}}}}
if(ad<best_ad2||neg<best_neg2||gm>best_gm2){best_ad2=ad;best_neg2=neg;best_gm2=gm;best_d2=d2;}}
g_pp_dw_m2=best_d2;
u32 b_s01=99u,b_naf=99u,b_pop=99u,lo19_opt=0u;
for(u32 j=0u;j<256u;j++){
u32 d=g_pp_x3[j];if(d&dk)continue;
u32 sp01=pp_popcnt32(s0(d))+pp_popcnt32(s1(d)),nw=pp_naf_wt32(d),pc=pp_popcnt32(d);
if(sp01<b_s01||(sp01==b_s01&&(nw<b_naf||(nw==b_naf&&pc<b_pop)))){b_s01=sp01;b_naf=nw;b_pop=pc;lo19_opt=d&0x7ffffu;}}
u32 lo19_mir=(0u-lo19_opt)&0x7ffffu;
u32 d_opt=~0u,d_mir=~0u;
for(u32 j=0u;j<256u;j++){
u32 d=g_pp_x3[j];if(d&dk)continue;
if((d&0x7ffffu)==lo19_opt&&d<d_opt)d_opt=d;
if((d&0x7ffffu)==lo19_mir&&d<d_mir)d_mir=d;}
u32 best_d3=(d_mir<=d_opt)?d_mir:d_opt,alt_d3=(d_mir<=d_opt)?d_opt:d_mir;
g_pp_d15_b0=best_d3;g_pp_d15_b1=alt_d3;g_pp_d15_diff=alt_d3-best_d3;g_pp_dw_m3=best_d3;
for(u32 i=0u;i<32768u;i++)g_pp_ht_c[i]=0u;
u32 s15=SHA256_IV_4;
for(u32 it=0u;it<16777216u;it++){s15=pp_xs32(s15);u32 t3=0u-ds0_add(s15,best_d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(s15,best_d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;}}}}
u32 gmax=0u;for(u32 i=0u;i<32768u;i++)if((u32)g_pp_ht_c[i]>gmax)gmax=(u32)g_pp_ht_c[i];
u32 thr=gmax-(gmax>>2u),b_j=0u,b_pc=33u,b_mc=0u;
for(u32 j=0u;j<256u;j++){
u32 bj=0u;for(u32 k=0u;k<128u;k++){u32 c=(u32)g_pp_ht_c[(j<<7u)|k];if(c>bj)bj=c;}
if(bj<thr)continue;
u32 cd3=g_pp_x3[j],pc=pp_popcnt32(cd3);if(pc>b_pc)continue;
for(u32 z=0u;z<32768u;z++){g_pp_ht_k[z]=0u;g_pp_ht_ab[z]=0u;}
u32 sq=SHA256_IV_6,mc=0u;
for(u32 it=0u;it<1048576u;it++){sq=pp_xs32(sq);u32 sa=s0(sq+cd3),sb=s0(sq);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(sq,cd3)&0xFu)==0u){u32 d4q=sb-sa;if(!d4q)continue;u32 ix=pp_hash(d4q)&32767u;for(u32 pr=0u;pr<32u;pr++){u32 sl=(ix+pr)&32767u;if(!g_pp_ht_ab[sl]){g_pp_ht_k[sl]=d4q;g_pp_ht_ab[sl]=1u;if(1u>mc)mc=1u;break;}if(g_pp_ht_k[sl]==d4q){g_pp_ht_ab[sl]++;if(g_pp_ht_ab[sl]>mc)mc=g_pp_ht_ab[sl];break;}}}}
if(mc>=100u&&(pc<b_pc||(pc==b_pc&&mc>b_mc))){b_pc=pc;b_mc=mc;b_j=j;}}
u32 y3_pk0=0u,y3_pk1=0u,y3_pk2=0u,y3_pk3=0u,kb=1u;
for(u32 k=0u;k<32u;k++){
if((u32)g_pp_ht_c[(b_j<<7u)|k]>=thr)y3_pk0|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+32u)]>=thr)y3_pk1|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+64u)]>=thr)y3_pk2|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+96u)]>=thr)y3_pk3|=kb;
kb<<=1u;}
for(u32 i=0u;i<32768u;i++){g_pp_ht_k[i]=0u;g_pp_ht_c[i]=0u;g_pp_ht_ab[i]=0u;}
{u32 s14=SHA256_IV_6;
for(u32 it=0u;it<16777216u;it++){s14=pp_xs32(s14);u32 sa=s0(s14+best_d3),sb=s0(s14);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(s14,best_d3)&0xFu)==0u){u32 d4=sb-sa;if(!d4)continue;u32 idx=pp_hash(d4)&32767u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&32767u;if(!g_pp_ht_c[sl]){g_pp_ht_k[sl]=d4;g_pp_ht_c[sl]=1u;break;}if(g_pp_ht_k[sl]==d4){if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;break;}}}}
for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}
u32 t_vals[16] __attribute__((aligned(32))),t_n0[16] __attribute__((aligned(32))),t_n1[16] __attribute__((aligned(32))),nt=0u,ndg=0u;
for(u32 a=0u;a<8u;a++)if((g_pp_img[a]&dk)==0u){for(u32 b=a;b<8u;b++)if((g_pp_img[b]&dk)==0u){
u32 T=0u-(g_pp_img[a]+g_pp_img[b]),dup=0u;
for(u32 z=0u;z<nt;z++)if(t_vals[z]==T){dup=1u;break;}
if(!dup&&nt<16u){u32 nx=pp_enum_dg(T,0u,0u,0u,ndg);if(nx<2048u){t_vals[nt]=T;t_n0[nt]=ndg;t_n1[nt]=nx;ndg=nx;nt++;}}}}
u32 nd4=0u;
for(u32 sl=0u;sl<32768u&&nd4<128u;sl++){
if(g_pp_ht_c[sl]<16u)continue;
u32 d4=g_pp_ht_k[sl],scnt=0u;
for(u32 z=0u;z<nt;z++)if(pp_f14_exact_sat(d4,t_vals[z],t_n0[z],t_n1[z]))scnt++;
if(scnt>0u){g_pp_ht_ab[4128u+nd4]=d4;g_pp_ht_ab[4256u+nd4]=scnt;g_pp_ht_ab[4384u+nd4]=(u32)g_pp_ht_c[sl];nd4++;}}
u32 best_d4=~0u,best_sat=0u,best_dist=~0u,fv6_calls=0u;
for(u32 q=0u;q<nd4&&fv6_calls+2u<=PP_DS0_CALL_CAP;q++){
u32 d4c=g_pp_ht_ab[4128u+q],neg4c=0u-d4c,scnt=g_pp_ht_ab[4256u+q];
u32 dist=(d4c>(dk>>2u))?(d4c-(dk>>2u)):((dk>>2u)-d4c);
if(scnt<best_sat||(scnt==best_sat&&(dist>best_dist||(dist==best_dist&&d4c>=best_d4))))continue;
u32 fm0=0u,fv0=0u,c0=0u,fm1=0u,fv1=0u,c1=0u;
u32 ok0=pp_solve_fv6_cube(0u-g_pp_d15_b0,neg4c,&fm0,&fv0,&c0);fv6_calls++;
u32 ok1=pp_solve_fv6_cube(0u-g_pp_d15_b1,neg4c,&fm1,&fv1,&c1);fv6_calls++;
if(ok0&&ok1&&fm0==fm1&&pp_popcnt32(fm0)==9u&&c0>=16384u&&c1>=16384u){
best_sat=scnt;best_dist=dist;best_d4=d4c;}}
u32 best_d5=0u-g_pp_img[6];
u32 fm0=0u,fv0=0u,c0=0u,fm1=0u,fv1=0u,c1=0u;
if(fv6_calls+2u<=PP_DS0_CALL_CAP){
(void)pp_solve_fv6_cube(0u-g_pp_d15_b0,0u-best_d4,&fm0,&fv0,&c0);
(void)pp_solve_fv6_cube(0u-g_pp_d15_b1,0u-best_d4,&fm1,&fv1,&c1);}
g_pp_fm6_mask=fm0;g_pp_fv_base_0=fv0;g_pp_fv_base_1=fv1;
g_pp_dw_m4=best_d4;g_pp_dw_m5=best_d5;g_pp_t_wt1=0u;g_pp_dw_front=0u-best_d3;
g_pp_dw_next=0u;}
{u32 sr=SHA256_IV_0,wr=0u,t1_0=0u-g_pp_dw_m1,t5=0u-g_pp_dw_m5;
for(u32 i=0u;i<4096u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t1_0&&ds1_add(sr,dk)==t5)wr=sr;}
g_pp_w_ref=wr;}
{u32 sm=SHA256_IV_1,wm=0u,t0_m1=0u-g_pp_dw_m2,best_w17=0u,best_abs12=~0u;g_pp_dw_m6=0u;
for(u32 i=0u;i<65536u;i++){sm=pp_xs32(sm);u32 w=sm&~x1;if(ds0_add(w,g_pp_dw_m1)==t0_m1){u32 p0=((w>>4u)^(w>>23u))&1u,p1=((w>>2u)^(w>>21u))&1u,p2b=((w>>2u)^(w>>30u))&1u;if(p0==1u&&p1==1u&&p2b==1u){u32 cd=0u-ds1_add(w,g_pp_dw_m1),ab=(cd&dk)?(0u-cd):cd;if(ab>best_abs12||(ab==best_abs12&&cd>=g_pp_dw_m6))continue;u32 c13=0u,s13=SHA256_IV_6;for(u32 it=0u;it<262144u;it++){s13=pp_xs32(s13);if(ds0_add(s13,g_pp_dw_m5)==(0u-cd))c13++;}if(c13>=140u){best_abs12=ab;best_w17=w;g_pp_dw_m6=cd;}}}}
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
if(((wm>>2u)&1u)==0u)wm^=v2;
g_pp_w_m1=wm;g_pp_k6_sup=ks;g_pp_cg25_mask_u2=ks|(r2_dk>>1u);g_pp_cg25_val_u2=wm&ks;
g_pp_cg25_mask_u0=g_pp_cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u));
g_pp_cg25_val_u0=g_pp_cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);}
g_pp_ring_ca=0xfd249417u;g_pp_ring_ce=0x0bf64000u;g_pp_A_top=g_pp_ring_ca+g_pp_w_ref;g_pp_E_top=g_pp_ring_ce+g_pp_w_ref;{u32 best_d7=~0u,max_c11=0u,kbit=1u;
for(u32 k=0u;k<128u;k++){u32 is_pk=(k<32u)?(y3_pk0&kbit):(k<64u)?(y3_pk1&kbit):(k<96u)?(y3_pk2&kbit):(y3_pk3&kbit);kbit=(kbit<<1u)|(kbit>>31u);u32 c11=0u;if(is_pk){u32 d7=g_pp_y3[k],t11=0u-d7,s11=SHA256_IV_4^k^(k<<13u);for(u32 it=0u;it<262144u;it++){s11=pp_xs32(s11);if(ds0_add(s11,g_pp_dw_m6)==t11)c11++;}}g_pp_ht_c[k]=(u16)c11;if(c11>max_c11)max_c11=c11;}
u32 thr11=max_c11>>1u;for(u32 k=0u;k<128u;k++)if((u32)g_pp_ht_c[k]>=thr11&&(g_pp_y3[k]&dk)!=0u&&g_pp_y3[k]<best_d7)best_d7=g_pp_y3[k];
g_pp_dw_m7=best_d7;u32 s2=SHA256_IV_4,w2=0u,t0_2=0u-g_pp_dw_m3,t1_2=0u-(g_pp_dw_m7+dk);for(u32 i=0u;i<524288u;i++){s2=pp_xs32(s2);if(w2==0u&&((s2>>25u)&1u)&&ds0_add(s2,g_pp_dw_m2)==t0_2&&ds1_add(s2,g_pp_dw_m2)==t1_2)w2=s2;}g_pp_w_m2_wit=w2;}
{u32 neg4=0u-g_pp_dw_m4;for(u32 bi=0u;bi<32u;bi++){u32 _fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;u32 d15=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6=0u-d15,sf=SHA256_IV_3^(bi*0x9e3779b9u),wff=0u;for(u32 i=0u;i<4194304u;i++){sf=pp_xs32(sf);if(wff==0u&&ds0_add(sf,d6)==neg4)wff=sf;}g_pp_wf_wit[bi]=wff;}}
g_pp_KW_topL=SHA256_K_18+g_pp_w_ref;g_pp_KW_topR=SHA256_K_18+(g_pp_w_ref+dk);g_pp_KW_m1L=SHA256_K_17+0xc4920198u;g_pp_KW_m1R=SHA256_K_17+(0xc4920198u+g_pp_dw_m1);g_pp_K_m2R=SHA256_K_16+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_15+g_pp_dw_m3;
g_pp_d13[0]=g_pp_img[7];g_pp_d13[1]=g_pp_img[6];g_pp_d13[2]=g_pp_img[5];g_pp_d13[3]=g_pp_img[4];
g_pp_d13_imj0[0]=g_pp_img[7];g_pp_d13_imj1[0]=g_pp_img[5];g_pp_d13_imj0[1]=g_pp_img[6];g_pp_d13_imj1[1]=g_pp_img[4];
g_pp_d13_imj0[2]=g_pp_img[7];g_pp_d13_imj1[2]=g_pp_img[5];g_pp_d13_imj0[3]=g_pp_img[6];g_pp_d13_imj1[3]=g_pp_img[4];
for(u32 di=0u;di<4u;di++){u32 t0=0u-g_pp_dw_m1,t5=0u-g_pp_d13[di],sr=SHA256_IV_0^(di*0x9e3779b9u),wr=0u;for(u32 i=0u;i<65536u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t0&&ds1_add(sr,dk)==t5)wr=sr;}g_pp_w18[di]=wr;}
for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}
g_pp_w14_t[0]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj0[0]);
g_pp_w14_t[1]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj1[0]);
g_pp_w14_t[2]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[1]-g_pp_d13_imj0[1]);
g_pp_w14_t[3]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[1]-g_pp_d13_imj1[1]);
g_pp_w14_t[4]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[2]-g_pp_d13_imj1[2]);
g_pp_w14_t[5]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[3]-g_pp_d13_imj1[3]);
g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);pp_derive_tsh_table();pp_derive_f6_aff_table();}
ALWAYS_INLINE void bool_unpack_r42_outer_0(void){g_in_A17=0x00000800u|(((u32)((g_ts_0)&0x1ULL))<<1u)|(((u32)(((g_ts_0>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_0>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_0>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_0>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_0>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_0>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_0>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_0>>11u))&0x3fULL))|(((u32)(((g_ts_0>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_0>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_0>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_0>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_0>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_0>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_0>>35u))&0x3ULL))|(((u32)(((g_ts_0>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_0>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_0>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_0>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_0>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_0>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_0>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_0>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_0>>46u))&0x1ffULL))|(((u32)(((g_ts_0>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_0>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_0>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>60u))&0xfULL))<<19u)|(((u32)((g_ts_1)&0x3fULL))<<23u)|(((u32)(((g_ts_1>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_1>>7u))&0x1ffULL))|(((u32)(((g_ts_1>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_1>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_1>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_1>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_1>>34u))&0xffffULL))|(((u32)(((g_ts_1>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_1>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_1(void){g_in_A17=0x00000800u|(((u32)((g_ts_2)&0x1ULL))<<1u)|(((u32)(((g_ts_2>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_2>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_2>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_2>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_2>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_2>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_2>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_2>>11u))&0x3fULL))|(((u32)(((g_ts_2>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_2>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_2>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_2>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_2>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_2>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_2>>35u))&0x3ULL))|(((u32)(((g_ts_2>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_2>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_2>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_2>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_2>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_2>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_2>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_2>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_2>>46u))&0x1ffULL))|(((u32)(((g_ts_2>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_2>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_2>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>60u))&0xfULL))<<19u)|(((u32)((g_ts_3)&0x3fULL))<<23u)|(((u32)(((g_ts_3>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_3>>7u))&0x1ffULL))|(((u32)(((g_ts_3>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_3>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_3>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_3>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_3>>34u))&0xffffULL))|(((u32)(((g_ts_3>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_3>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_2(void){g_in_A17=0x00000800u|(((u32)((g_ts_4)&0x1ULL))<<1u)|(((u32)(((g_ts_4>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_4>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_4>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_4>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_4>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_4>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_4>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_4>>11u))&0x3fULL))|(((u32)(((g_ts_4>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_4>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_4>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_4>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_4>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_4>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_4>>35u))&0x3ULL))|(((u32)(((g_ts_4>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_4>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_4>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_4>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_4>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_4>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_4>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_4>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_4>>46u))&0x1ffULL))|(((u32)(((g_ts_4>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_4>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_4>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>60u))&0xfULL))<<19u)|(((u32)((g_ts_5)&0x3fULL))<<23u)|(((u32)(((g_ts_5>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_5>>7u))&0x1ffULL))|(((u32)(((g_ts_5>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_5>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_5>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_5>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_5>>34u))&0xffffULL))|(((u32)(((g_ts_5>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_5>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_3(void){g_in_A17=0x00000800u|(((u32)((g_ts_6)&0x1ULL))<<1u)|(((u32)(((g_ts_6>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_6>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_6>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_6>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_6>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_6>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_6>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_6>>11u))&0x3fULL))|(((u32)(((g_ts_6>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_6>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_6>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_6>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_6>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_6>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_6>>35u))&0x3ULL))|(((u32)(((g_ts_6>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_6>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_6>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_6>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_6>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_6>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_6>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_6>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_6>>46u))&0x1ffULL))|(((u32)(((g_ts_6>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_6>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_6>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>60u))&0xfULL))<<19u)|(((u32)((g_ts_7)&0x3fULL))<<23u)|(((u32)(((g_ts_7>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_7>>7u))&0x1ffULL))|(((u32)(((g_ts_7>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_7>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_7>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_7>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_7>>34u))&0xffffULL))|(((u32)(((g_ts_7>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_7>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_4(void){g_in_A17=0x00000800u|(((u32)((g_ts_8)&0x1ULL))<<1u)|(((u32)(((g_ts_8>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_8>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_8>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_8>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_8>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_8>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_8>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_8>>11u))&0x3fULL))|(((u32)(((g_ts_8>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_8>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_8>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_8>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_8>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_8>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_8>>35u))&0x3ULL))|(((u32)(((g_ts_8>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_8>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_8>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_8>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_8>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_8>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_8>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_8>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_8>>46u))&0x1ffULL))|(((u32)(((g_ts_8>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_8>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_8>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>60u))&0xfULL))<<19u)|(((u32)((g_ts_9)&0x3fULL))<<23u)|(((u32)(((g_ts_9>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_9>>7u))&0x1ffULL))|(((u32)(((g_ts_9>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_9>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_9>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_9>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_9>>34u))&0xffffULL))|(((u32)(((g_ts_9>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_9>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_5(void){g_in_A17=0x00000800u|(((u32)((g_ts_10)&0x1ULL))<<1u)|(((u32)(((g_ts_10>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_10>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_10>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_10>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_10>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_10>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_10>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_10>>11u))&0x3fULL))|(((u32)(((g_ts_10>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_10>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_10>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_10>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_10>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_10>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_10>>35u))&0x3ULL))|(((u32)(((g_ts_10>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_10>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_10>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_10>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_10>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_10>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_10>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_10>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_10>>46u))&0x1ffULL))|(((u32)(((g_ts_10>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_10>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_10>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>60u))&0xfULL))<<19u)|(((u32)((g_ts_11)&0x3fULL))<<23u)|(((u32)(((g_ts_11>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_11>>7u))&0x1ffULL))|(((u32)(((g_ts_11>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_11>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_11>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_11>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_11>>34u))&0xffffULL))|(((u32)(((g_ts_11>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_11>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_6(void){g_in_A17=0x00000800u|(((u32)((g_ts_12)&0x1ULL))<<1u)|(((u32)(((g_ts_12>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_12>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_12>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_12>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_12>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_12>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_12>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_12>>11u))&0x3fULL))|(((u32)(((g_ts_12>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_12>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_12>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_12>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_12>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_12>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_12>>35u))&0x3ULL))|(((u32)(((g_ts_12>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_12>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_12>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_12>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_12>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_12>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_12>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_12>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_12>>46u))&0x1ffULL))|(((u32)(((g_ts_12>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_12>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_12>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>60u))&0xfULL))<<19u)|(((u32)((g_ts_13)&0x3fULL))<<23u)|(((u32)(((g_ts_13>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_13>>7u))&0x1ffULL))|(((u32)(((g_ts_13>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_13>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_13>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_13>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_13>>34u))&0xffffULL))|(((u32)(((g_ts_13>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_13>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_7(void){g_in_A17=0x00000800u|(((u32)((g_ts_14)&0x1ULL))<<1u)|(((u32)(((g_ts_14>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_14>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_14>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_14>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_14>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_14>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_14>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_14>>11u))&0x3fULL))|(((u32)(((g_ts_14>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_14>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_14>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_14>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_14>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_14>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_14>>35u))&0x3ULL))|(((u32)(((g_ts_14>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_14>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_14>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_14>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_14>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_14>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_14>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_14>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_14>>46u))&0x1ffULL))|(((u32)(((g_ts_14>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_14>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_14>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>60u))&0xfULL))<<19u)|(((u32)((g_ts_15)&0x3fULL))<<23u)|(((u32)(((g_ts_15>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_15>>7u))&0x1ffULL))|(((u32)(((g_ts_15>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_15>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_15>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_15>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_15>>34u))&0xffffULL))|(((u32)(((g_ts_15>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_15>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_8(void){g_in_A17=0x00000800u|(((u32)((g_ts_16)&0x1ULL))<<1u)|(((u32)(((g_ts_16>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_16>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_16>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_16>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_16>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_16>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_16>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_16>>11u))&0x3fULL))|(((u32)(((g_ts_16>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_16>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_16>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_16>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_16>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_16>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_16>>35u))&0x3ULL))|(((u32)(((g_ts_16>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_16>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_16>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_16>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_16>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_16>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_16>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_16>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_16>>46u))&0x1ffULL))|(((u32)(((g_ts_16>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_16>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_16>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>60u))&0xfULL))<<19u)|(((u32)((g_ts_17)&0x3fULL))<<23u)|(((u32)(((g_ts_17>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_17>>7u))&0x1ffULL))|(((u32)(((g_ts_17>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_17>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_17>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_17>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_17>>34u))&0xffffULL))|(((u32)(((g_ts_17>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_17>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_9(void){g_in_A17=0x00000800u|(((u32)((g_ts_18)&0x1ULL))<<1u)|(((u32)(((g_ts_18>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_18>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_18>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_18>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_18>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_18>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_18>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_18>>11u))&0x3fULL))|(((u32)(((g_ts_18>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_18>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_18>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_18>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_18>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_18>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_18>>35u))&0x3ULL))|(((u32)(((g_ts_18>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_18>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_18>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_18>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_18>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_18>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_18>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_18>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_18>>46u))&0x1ffULL))|(((u32)(((g_ts_18>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_18>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_18>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>60u))&0xfULL))<<19u)|(((u32)((g_ts_19)&0x3fULL))<<23u)|(((u32)(((g_ts_19>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_19>>7u))&0x1ffULL))|(((u32)(((g_ts_19>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_19>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_19>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_19>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_19>>34u))&0xffffULL))|(((u32)(((g_ts_19>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_19>>63u))&0x1ULL))<<31u);}
LOCAL_NOINLINE void f13_leaf_v13(void){
if(!g_p1_dfs_go||g_p1_n_f14>=P1_CAP_F14||g_p1_win_done){g_p1_dfs_go=0u;return;}
{
g_p1_n_f14++;g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=g_in_AL15^(u32)(g_p1_n_f14*0x9e3779b9u);g_surv_f14.b01=g_p1_b01;g_surv_f14.d13_id=g_p1_d13_id;g_surv_f14.sh=g_p1_cur_sh;g_surv_f14.shi=g_p1_cur_shi;
if(phase1_close_f14_survivor()){g_p1_win_done=1u;g_p1_dfs_go=0u;}
}}
#ifndef R42_D3_FLAT_C_INC
#define R42_D3_FLAT_C_INC
#ifndef R42_D3_STATS
#define R42_D3_STATS 0
#endif
#if R42_D3_STATS
#define _D3_SP()  do { g_d3_f13_p++; } while (0)
#define _D3_SE()  do { g_d3_f13_ex++; } while (0)
#define _D3_SL()  do { g_d3_f14_leaf++; } while (0)
#else
#define _D3_SP()  do { } while (0)
#define _D3_SE()  do { } while (0)
#define _D3_SL()  do { } while (0)
#endif
ALWAYS_INLINE u32 _d3_f13_b0_init(u32 u){
u32 d0 =(g_f14_ca1 & 1u)^ u,d1 =(g_f14_ca2 & 1u)^ u;
u32 d2 =(g_f14_ce1 & 1u)^ u,d3 =(g_f14_ce2 & 1u)^ u;
u32 nb0 =((g_f14_ca1 & 1u)^ 1u)& u,nb1 =((g_f14_ca2 & 1u)^ 1u)& u;
u32 nb2 =((g_f14_ce1 & 1u)^ 1u)& u,nb3 =((g_f14_ce2 & 1u)^ 1u)& u;
u32 mR =(g_f14_mar_b & 1u)^((g_f14_mar_x & 1u)& d0);
u32 mL =(g_f14_mal_b & 1u)^((g_f14_mal_x & 1u)& d1);
u32 cR =(g_f14_cer_b & 1u)^((g_f14_cer_e & 1u)& d2);
u32 cL =(g_f14_cel_b & 1u)^((g_f14_cel_e & 1u)& d3);
u32 rh =(g_f14_rhs14 & 1u)^ 1u,nmL = mL ^ 1u,ncR = cR ^ 1u;
u32 fa0 = mR ^ cL,s0_ = fa0 ^ nmL,k0 =(mR & cL)|(fa0 & nmL);
u32 s1_ =(ncR ^ rh)^ 1u,k1 =(ncR & rh)|(ncR ^ rh);
u32 ok =(s0_ ^ s1_)^ 1u,k2 = s0_ & s1_;
u32 fa2 = k0 ^ k1,s2_ = fa2 ^ k2,u1 =(k0 & k1)|(fa2 & k2);
u32 nc0 = s2_ ^ 1u,u2 = s2_;
u32 nc1 = u1 ^ u2,nc2 = u1 & u2;
return(ok << 7u)| nb0 |(nb1 << 1u)|(nb2 << 2u)|(nb3 << 3u)|(nc0 << 4u)|(nc1 << 5u)|(nc2 << 6u);
}
#define _D3_SG() do{if(!g_p1_dfs_go)return;r42_v5c_ring64x64_tick(&g_p1_rlo_d3s,&g_p1_rhi_d3s,&g_p1_hc_d3s,P1_SUB_CAP_D3_STEP);}while(0)
ALWAYS_INLINE void _d3_run_f13_flat(u32 w14_seed){
_D3_SP();
u32 cw0 =(w14_seed & 1u)?(w14_seed ^ 0x00020801u): w14_seed;
for(u32 br0 = 0u;br0 < 2u;br0++){
_D3_SG();u32 r0 = _d3_f13_b0_init(br0);
if(r0 >> 7u){
_D3_SE();
_D3_SG();u32 rx0 = bool_f13_step_w_1(r0,cw0);
if(rx0 >> 7u){
_D3_SP();
u32 cw2 =((cw0 >> 2u)& 1u)?(cw0 ^ 0x40060204u): cw0;
for(u32 br2 = 0u;br2 < 2u;br2++){
_D3_SG();u32 r2 = bool_f13_step_2(rx0,br2);
if(r2 >> 7u){
_D3_SE();_D3_SG();u32 r3 = bool_f13_step_w_3(r2,cw2);
if(r3 >> 7u){
_D3_SE();_D3_SG();u32 r4 = bool_f13_step_w_4(r3,cw2);
if(r4 >> 7u){
_D3_SE();_D3_SG();u32 r5 = bool_f13_step_w_5(r4,cw2);
if(r5 >> 7u){
_D3_SE();_D3_SG();u32 r6 = bool_f13_step_w_6(r5,cw2);
if(r6 >> 7u){
_D3_SP();
u32 cw7 =((cw2 >> 7u)& 1u)?(cw2 ^ 0x00000080u): cw2;
for(u32 br7 = 0u;br7 < 2u;br7++){
_D3_SG();u32 r7 = bool_f13_step_7(r6,br7);
if(r7 >> 7u){
_D3_SE();_D3_SG();u32 r8 = bool_f13_step_w_8(r7,cw7);
if(r8 >> 7u){
_D3_SE();_D3_SG();u32 r9 = bool_f13_step_w_9(r8,cw7);
if(r9 >> 7u){
_D3_SE();_D3_SG();u32 r10 = bool_f13_step_w_10(r9,cw7);
if(r10 >> 7u){
_D3_SE();_D3_SG();u32 r11 = bool_f13_step_w_11(r10,cw7);
if(r11 >> 7u){
_D3_SE();_D3_SG();u32 r12 = bool_f13_step_w_12(r11,cw7);
if(r12 >> 7u){
_D3_SE();_D3_SG();u32 r13 = bool_f13_step_w_13(r12,cw7);
if(r13 >> 7u){
_D3_SE();_D3_SG();u32 r14 = bool_f13_step_w_14(r13,cw7);
if(r14 >> 7u){
_D3_SE();_D3_SG();u32 r15 = bool_f13_step_w_15(r14,cw7);
if(r15 >> 7u){
_D3_SE();_D3_SG();u32 r16 = bool_f13_step_w_16(r15,cw7);
if(r16 >> 7u){
_D3_SP();
u32 cw17 =((cw7 >> 17u)& 1u)?(cw7 ^ 0x00860000u): cw7;
for(u32 br17 = 0u;br17 < 2u;br17++){
_D3_SG();u32 r17 = bool_f13_step_17(r16,br17);
if(r17 >> 7u){
_D3_SP();
u32 cw18 =((cw17 >> 18u)& 1u)?(cw17 ^ 0x00440000u): cw17;
for(u32 br18 = 0u;br18 < 2u;br18++){
_D3_SG();u32 r18 = bool_f13_step_18(r17,br18);
if(r18 >> 7u){
_D3_SE();_D3_SG();u32 r19 = bool_f13_step_w_19(r18,cw18);
if(r19 >> 7u){
_D3_SE();_D3_SG();u32 r20 = bool_f13_step_w_20(r19,cw18);
if(r20 >> 7u){
_D3_SE();_D3_SG();u32 r21 = bool_f13_step_w_21(r20,cw18);
if(r21 >> 7u){
_D3_SE();_D3_SG();u32 r22 = bool_f13_step_w_22(r21,cw18);
if(r22 >> 7u){
_D3_SE();_D3_SG();u32 r23 = bool_f13_step_w_23(r22,cw18);
if(r23 >> 7u){
_D3_SE();_D3_SG();u32 r24 = bool_f13_step_w_24(r23,cw18);
if(r24 >> 7u){
_D3_SE();_D3_SG();u32 r25 = bool_f13_step_w_25(r24,cw18);
if(r25 >> 7u){
_D3_SE();_D3_SG();u32 r26 = bool_f13_step_w_26(r25,cw18);
if(r26 >> 7u){
_D3_SE();_D3_SG();u32 r27 = bool_f13_step_w_27(r26,cw18);
if(r27 >> 7u){
_D3_SE();_D3_SG();u32 r28 = bool_f13_step_w_28(r27,cw18);
if(r28 >> 7u){
_D3_SE();_D3_SG();u32 r29 = bool_f13_step_w_29(r28,cw18);
if(r29 >> 7u){
_D3_SE();_D3_SG();u32 r30 = bool_f13_step_w_30(r29,cw18);
if(r30 >> 7u){
_D3_SE();_D3_SG();u32 r31 = bool_f13_step_w_31(r30,cw18);
if(r31 >> 7u){
_D3_SL();
g_f14_win_w14 = cw18;
f13_leaf_v13();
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
}
}
}
}
cw18 ^= 0x00440000u;
}
}
cw17 ^= 0x00860000u;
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
}
cw7 ^= 0x00000080u;
}
}
}
}
}
}
cw2 ^= 0x40060204u;
}
}
}
cw0 ^= 0x00020801u;
}
}
#undef _D3_SG
#ifndef R42_D3_EQ17_ATTR
#define R42_D3_EQ17_ATTR ALWAYS_INLINE
#endif
ALWAYS_INLINE void r42_v8_sub_s(u32 a,u32 b,u32 lo,u32 hi,u32 *cy,u32 *out){
u32 c=*cy,o=*out;
for(u32 i=lo;i<hi;i++){u32 s=((a>>i)&1u)+(((b>>i)&1u)^1u)+c;o|=(s&1u)<<i;c=s>>1u;}
*cy=c;*out=o;}
ALWAYS_INLINE void r42_v8_add3_s(u32 a,u32 b,u32 d,u32 lo,u32 hi,u32 *cy,u32 *out){
u32 c=*cy,o=*out;
for(u32 i=lo;i<hi;i++){u32 s=((a>>i)&1u)+((b>>i)&1u)+((d>>i)&1u)+c;o|=(s&1u)<<i;c=s>>1u;}
*cy=c;*out=o;}
ALWAYS_INLINE void r42_v8_add5_s(u32 a,u32 b,u32 d,u32 e,u32 f,u32 lo,u32 hi,u32 *cy,u32 *out){
u32 c=*cy,o=*out;
for(u32 i=lo;i<hi;i++){u32 s=((a>>i)&1u)+((b>>i)&1u)+((d>>i)&1u)+((e>>i)&1u)+((f>>i)&1u)+c;o|=(s&1u)<<i;c=s>>1u;}
*cy=c;*out=o;}
ALWAYS_INLINE u32 r42_v8_S0_bit(u32 x,u32 i){return((x>>((i+2u)&31u))^(x>>((i+13u)&31u))^(x>>((i+22u)&31u)))&1u;}
ALWAYS_INLINE u32 r42_v8_S1_bit(u32 x,u32 i){return((x>>((i+6u)&31u))^(x>>((i+11u)&31u))^(x>>((i+25u)&31u)))&1u;}
ALWAYS_INLINE u32 r42_v8_f13_step_b(u32 b,u32 r,u32 cw){return bool_f13_step_k(r,(cw>>b)&1u,b);}
#define _V8_D3_TICK() do{if(!g_p1_dfs_go)return;r42_v5c_ring64x64_tick(&g_p1_rlo_d3s,&g_p1_rhi_d3s,&g_p1_hc_d3s,P1_SUB_CAP_D3_STEP);}while(0)
R42_D3_EQ17_ATTR void eq17_leaf_v13(void){
g_p1_eq17_hit++;if(!g_p1_dfs_go){return;}
r42_v5c_ring64x64_tick(&g_p1_rlo_eq17,&g_p1_rhi_eq17,&g_p1_hc_eq17,P1_SUB_CAP_EQ17);
u32 cw15=g_leaf_w15,cw16=g_leaf_w16;
u32 _f_l=(g_p1_b01>>4u)&1u,_shi_l=g_p1_cur_shi;
g_p1_cur_sh=(_shi_l==0u)?0u:(((_shi_l==1u)?0x08010000u:0xf8010000u)^(_f_l?0x0ffe0000u:0u));
u32 _db_l=(_f_l?g_pp_d15_diff:0u)|(((g_p1_b01>>3u)&1u)<<25u)|(((g_p1_b01>>2u)&1u)<<23u)|(((g_p1_b01>>1u)&1u)<<21u)|((g_p1_b01&1u)<<19u);
u32 cER11_db=g_p1_o.EL11_cR-_db_l;
u32 EL12=0u,ER12=0u,AL8=0u,AR8=0u,EL11b=0u,ER11b=0u,EL11=0u,ER11=0u,AL7=0u,AR7=0u;
u32 tL=0u,tR=0u,ce2=0u,ceR=0u,ce1=0u,ca1=0u,ca2=0u,rhs_b=0u;
u32 cy_el12=1u,cy_er12=1u,cy_al8=1u,cy_ar8=1u,cy_e11bl=1u,cy_e11br=1u,cy_e11l=1u,cy_e11r=1u;
u32 cy_a7l=0u,cy_a7r=0u,cy_tl=1u,cy_tr=1u,cy_ce2=1u,cy_cer=1u,cy_ce1=1u,cy_ca1=1u,cy_ca2=1u,cy_rh=2u;
u32 mR_b=0u,mR_x=0u,mL_b=0u,mL_x=0u,cR_b=0u,cR_e=0u,cL_b=0u,cL_e=0u;
u32 w00=g_pp_w14_t[0],w01=g_pp_w14_t[1],w10=g_pp_w14_t[2],w11=g_pp_w14_t[3],w21=g_pp_w14_t[4],w31=g_pp_w14_t[5];
/* Stage 1: [0..2), AL8/AR8 [0..24), EL12/ER12 [0..27) */
r42_v8_sub_s(g_p1_o.cAL8,cw16,0u,24u,&cy_al8,&AL8);
r42_v8_sub_s(g_p1_o.cAR8,cw16,0u,24u,&cy_ar8,&AR8);
r42_v8_sub_s(g_p1_o.cEL12,cw16,0u,27u,&cy_el12,&EL12);
r42_v8_sub_s(g_p1_o.cER12,cw16,0u,27u,&cy_er12,&ER12);
r42_v8_sub_s(g_p1_o.EL11_cL,g_p1_o.ne14L&EL12,0u,2u,&cy_e11bl,&EL11b);
r42_v8_sub_s(cER11_db,g_p1_o.ne14R&ER12,0u,2u,&cy_e11br,&ER11b);
r42_v8_sub_s(EL11b,cw15,0u,2u,&cy_e11l,&EL11);
r42_v8_sub_s(ER11b,cw15,0u,2u,&cy_e11r,&ER11);
r42_v8_add3_s(EL11,g_p1_o.bA7L,g_p1_o.a109xL&AL8,0u,2u,&cy_a7l,&AL7);
r42_v8_add3_s(ER11,g_p1_o.bA7R,g_p1_o.a109xR&AR8,0u,2u,&cy_a7r,&AR7);
{u32 mjL=AL8^((g_p1_o.AL9^AL8)&(AL8^AL7)),mjR=AR8^((g_p1_o.AR9^AR8)&(AR8^AR7));
u32 chL=EL11^(g_p1_o.EL13&(EL12^EL11)),chR=ER11^(g_p1_o.ER13&(ER12^ER11));
r42_v8_sub_s(g_out_T1_10_Lb,mjL,0u,2u,&cy_tl,&tL);
r42_v8_sub_s(g_out_T1_10_Rb,mjR,0u,2u,&cy_tr,&tR);
r42_v8_sub_s(g_out_CE10_Lb,chL,0u,2u,&cy_ce2,&ce2);
r42_v8_sub_s(g_out_CE10_Rb,chR,0u,2u,&cy_cer,&ceR);
r42_v8_sub_s(ceR,R42_DW14,0u,2u,&cy_ce1,&ce1);
r42_v8_sub_s(ce1,tR,0u,2u,&cy_ca1,&ca1);
r42_v8_sub_s(ce2,tL,0u,2u,&cy_ca2,&ca2);
u32 s0al=0u,s0ar=0u,s1el=0u,s1er=0u;
for(u32 i=0u;i<2u;i++){s0al|=r42_v8_S0_bit(AL8,i)<<i;s0ar|=r42_v8_S0_bit(AR8,i)<<i;s1el|=r42_v8_S1_bit(EL12,i)<<i;s1er|=r42_v8_S1_bit(ER12,i)<<i;}
r42_v8_add5_s(g_p1_o.rinv,s0al,~s0ar,s1er,~s1el,0u,2u,&cy_rh,&rhs_b);}
mR_b|=(AR8&AR7)&3u;mR_x|=(AR8^AR7)&3u;mL_b|=(AL8&AL7)&3u;mL_x|=(AL8^AL7)&3u;
cR_b|=(ER12&ER11)&3u;cR_e|=(~ER12)&3u;cL_b|=(EL12&EL11)&3u;cL_e|=(~EL12)&3u;
g_f14_ca1=ca1;g_f14_ca2=ca2;g_f14_ce1=ce1;g_f14_ce2=ce2;g_f14_rhs14=rhs_b;
g_f14_mar_b=mR_b;g_f14_mar_x=mR_x;g_f14_mal_b=mL_b;g_f14_mal_x=mL_x;
g_f14_cer_b=cR_b;g_f14_cer_e=cR_e;g_f14_cel_b=cL_b;g_f14_cel_e=cL_e;
u32 s2_done=0u,s3_done=0u,s4_done=0u;
u32 cw0=(w00&1u)?(w00^0x00020801u):w00;
for(u32 br0=0u;br0<2u;br0++){
u32 _cw0_cur=cw0;cw0^=0x00020801u;
_V8_D3_TICK();u32 r0=_d3_f13_b0_init(br0);
if(!(r0>>7u))continue;
_V8_D3_TICK();u32 r1=bool_f13_step_w_1(r0,_cw0_cur);
if(!(r1>>7u))continue;
if(!s2_done){
/* Stage 2: [2..6), AL8/AR8 [24..28), EL12/ER12 [27..31) */
s2_done=1u;
r42_v5c_ring64x64_tick(&g_p1_rlo_s2,&g_p1_rhi_s2,&g_p1_hc_s2,P1_SUB_CAP_S2);
r42_v8_sub_s(g_p1_o.cAL8,cw16,24u,28u,&cy_al8,&AL8);
r42_v8_sub_s(g_p1_o.cAR8,cw16,24u,28u,&cy_ar8,&AR8);
r42_v8_sub_s(g_p1_o.cEL12,cw16,27u,31u,&cy_el12,&EL12);
r42_v8_sub_s(g_p1_o.cER12,cw16,27u,31u,&cy_er12,&ER12);
r42_v8_sub_s(g_p1_o.EL11_cL,g_p1_o.ne14L&EL12,2u,6u,&cy_e11bl,&EL11b);
r42_v8_sub_s(cER11_db,g_p1_o.ne14R&ER12,2u,6u,&cy_e11br,&ER11b);
r42_v8_sub_s(EL11b,cw15,2u,6u,&cy_e11l,&EL11);
r42_v8_sub_s(ER11b,cw15,2u,6u,&cy_e11r,&ER11);
r42_v8_add3_s(EL11,g_p1_o.bA7L,g_p1_o.a109xL&AL8,2u,6u,&cy_a7l,&AL7);
r42_v8_add3_s(ER11,g_p1_o.bA7R,g_p1_o.a109xR&AR8,2u,6u,&cy_a7r,&AR7);
{u32 mjL=AL8^((g_p1_o.AL9^AL8)&(AL8^AL7)),mjR=AR8^((g_p1_o.AR9^AR8)&(AR8^AR7));
u32 chL=EL11^(g_p1_o.EL13&(EL12^EL11)),chR=ER11^(g_p1_o.ER13&(ER12^ER11));
r42_v8_sub_s(g_out_T1_10_Lb,mjL,2u,6u,&cy_tl,&tL);
r42_v8_sub_s(g_out_T1_10_Rb,mjR,2u,6u,&cy_tr,&tR);
r42_v8_sub_s(g_out_CE10_Lb,chL,2u,6u,&cy_ce2,&ce2);
r42_v8_sub_s(g_out_CE10_Rb,chR,2u,6u,&cy_cer,&ceR);
r42_v8_sub_s(ceR,R42_DW14,2u,6u,&cy_ce1,&ce1);
r42_v8_sub_s(ce1,tR,2u,6u,&cy_ca1,&ca1);
r42_v8_sub_s(ce2,tL,2u,6u,&cy_ca2,&ca2);
u32 s0al=0u,s0ar=0u,s1el=0u,s1er=0u;
for(u32 i=2u;i<6u;i++){s0al|=r42_v8_S0_bit(AL8,i)<<i;s0ar|=r42_v8_S0_bit(AR8,i)<<i;s1el|=r42_v8_S1_bit(EL12,i)<<i;s1er|=r42_v8_S1_bit(ER12,i)<<i;}
r42_v8_add5_s(g_p1_o.rinv,s0al,~s0ar,s1er,~s1el,2u,6u,&cy_rh,&rhs_b);}
{u32 mk=0x3Cu;
mR_b|=(AR8&AR7)&mk;mR_x|=(AR8^AR7)&mk;mL_b|=(AL8&AL7)&mk;mL_x|=(AL8^AL7)&mk;
cR_b|=(ER12&ER11)&mk;cR_e|=(~ER12)&mk;cL_b|=(EL12&EL11)&mk;cL_e|=(~EL12)&mk;}
g_f14_ca1=ca1;g_f14_ca2=ca2;g_f14_ce1=ce1;g_f14_ce2=ce2;g_f14_rhs14=rhs_b;
g_f14_mar_b=mR_b;g_f14_mar_x=mR_x;g_f14_mal_b=mL_b;g_f14_mal_x=mL_x;
g_f14_cer_b=cR_b;g_f14_cer_e=cR_e;g_f14_cel_b=cL_b;g_f14_cel_e=cL_e;}
u32 cw2=((_cw0_cur>>2u)&1u)?(_cw0_cur^0x40060204u):_cw0_cur;
for(u32 br2=0u;br2<2u;br2++){
u32 _cw2_cur=cw2;cw2^=0x40060204u;
_V8_D3_TICK();u32 r2=bool_f13_step_2(r1,br2);
if(!(r2>>7u))continue;
u32 fd=_cw2_cur^w00;
for(u32 grp=0u;grp<2u;grp++){
u32 cg=grp?(w10^fd):_cw2_cur,rs2=r2;
_V8_D3_TICK();rs2=bool_f13_step_w_3(rs2,cg);if(!(rs2>>7u))continue;
_V8_D3_TICK();rs2=bool_f13_step_w_4(rs2,cg);if(!(rs2>>7u))continue;
_V8_D3_TICK();rs2=bool_f13_step_w_5(rs2,cg);if(!(rs2>>7u))continue;
if(!s3_done){
/* Stage 3: [6..11), AL8/AR8 [28..32), EL12/ER12 [31..32) */
s3_done=1u;
r42_v5c_ring64x64_tick(&g_p1_rlo_s3,&g_p1_rhi_s3,&g_p1_hc_s3,P1_SUB_CAP_S3);
r42_v8_sub_s(g_p1_o.cAL8,cw16,28u,32u,&cy_al8,&AL8);
r42_v8_sub_s(g_p1_o.cAR8,cw16,28u,32u,&cy_ar8,&AR8);
r42_v8_sub_s(g_p1_o.cEL12,cw16,31u,32u,&cy_el12,&EL12);
r42_v8_sub_s(g_p1_o.cER12,cw16,31u,32u,&cy_er12,&ER12);
r42_v8_sub_s(g_p1_o.EL11_cL,g_p1_o.ne14L&EL12,6u,11u,&cy_e11bl,&EL11b);
r42_v8_sub_s(cER11_db,g_p1_o.ne14R&ER12,6u,11u,&cy_e11br,&ER11b);
r42_v8_sub_s(EL11b,cw15,6u,11u,&cy_e11l,&EL11);
r42_v8_sub_s(ER11b,cw15,6u,11u,&cy_e11r,&ER11);
r42_v8_add3_s(EL11,g_p1_o.bA7L,g_p1_o.a109xL&AL8,6u,11u,&cy_a7l,&AL7);
r42_v8_add3_s(ER11,g_p1_o.bA7R,g_p1_o.a109xR&AR8,6u,11u,&cy_a7r,&AR7);
{u32 mjL=AL8^((g_p1_o.AL9^AL8)&(AL8^AL7)),mjR=AR8^((g_p1_o.AR9^AR8)&(AR8^AR7));
u32 chL=EL11^(g_p1_o.EL13&(EL12^EL11)),chR=ER11^(g_p1_o.ER13&(ER12^ER11));
r42_v8_sub_s(g_out_T1_10_Lb,mjL,6u,11u,&cy_tl,&tL);
r42_v8_sub_s(g_out_T1_10_Rb,mjR,6u,11u,&cy_tr,&tR);
r42_v8_sub_s(g_out_CE10_Lb,chL,6u,11u,&cy_ce2,&ce2);
r42_v8_sub_s(g_out_CE10_Rb,chR,6u,11u,&cy_cer,&ceR);
r42_v8_sub_s(ceR,R42_DW14,6u,11u,&cy_ce1,&ce1);
r42_v8_sub_s(ce1,tR,6u,11u,&cy_ca1,&ca1);
r42_v8_sub_s(ce2,tL,6u,11u,&cy_ca2,&ca2);
u32 s0al=0u,s0ar=0u,s1el=0u,s1er=0u;
for(u32 i=6u;i<11u;i++){s0al|=r42_v8_S0_bit(AL8,i)<<i;s0ar|=r42_v8_S0_bit(AR8,i)<<i;s1el|=r42_v8_S1_bit(EL12,i)<<i;s1er|=r42_v8_S1_bit(ER12,i)<<i;}
r42_v8_add5_s(g_p1_o.rinv,s0al,~s0ar,s1er,~s1el,6u,11u,&cy_rh,&rhs_b);}
{u32 mk=0x7C0u;
mR_b|=(AR8&AR7)&mk;mR_x|=(AR8^AR7)&mk;mL_b|=(AL8&AL7)&mk;mL_x|=(AL8^AL7)&mk;
cR_b|=(ER12&ER11)&mk;cR_e|=(~ER12)&mk;cL_b|=(EL12&EL11)&mk;cL_e|=(~EL12)&mk;}
g_f14_ca1=ca1;g_f14_ca2=ca2;g_f14_ce1=ce1;g_f14_ce2=ce2;g_f14_rhs14=rhs_b;
g_f14_mar_b=mR_b;g_f14_mar_x=mR_x;g_f14_mal_b=mL_b;g_f14_mal_x=mL_x;
g_f14_cer_b=cR_b;g_f14_cer_e=cR_e;g_f14_cel_b=cL_b;g_f14_cel_e=cL_e;}
_V8_D3_TICK();u32 r6=bool_f13_step_w_6(rs2,cg);if(!(r6>>7u))continue;
u32 cw7=((cg>>7u)&1u)?(cg^0x00000080u):cg;
for(u32 br7=0u;br7<2u;br7++){
u32 _cw7_cur=cw7;cw7^=0x00000080u;
_V8_D3_TICK();u32 r=bool_f13_step_7(r6,br7);if(!(r>>7u))continue;
_V8_D3_TICK();r=bool_f13_step_w_8(r,_cw7_cur);if(!(r>>7u))continue;
_V8_D3_TICK();r=bool_f13_step_w_9(r,_cw7_cur);if(!(r>>7u))continue;
_V8_D3_TICK();r=bool_f13_step_w_10(r,_cw7_cur);if(!(r>>7u))continue;
if(!s4_done){
/* Stage 4: [11..32) */
s4_done=1u;
r42_v5c_ring64x64_tick(&g_p1_rlo_s4,&g_p1_rhi_s4,&g_p1_hc_s4,P1_SUB_CAP_S4);
r42_v8_sub_s(g_p1_o.EL11_cL,g_p1_o.ne14L&EL12,11u,32u,&cy_e11bl,&EL11b);
r42_v8_sub_s(cER11_db,g_p1_o.ne14R&ER12,11u,32u,&cy_e11br,&ER11b);
r42_v8_sub_s(EL11b,cw15,11u,32u,&cy_e11l,&EL11);
r42_v8_sub_s(ER11b,cw15,11u,32u,&cy_e11r,&ER11);
r42_v8_add3_s(EL11,g_p1_o.bA7L,g_p1_o.a109xL&AL8,11u,32u,&cy_a7l,&AL7);
r42_v8_add3_s(ER11,g_p1_o.bA7R,g_p1_o.a109xR&AR8,11u,32u,&cy_a7r,&AR7);
{u32 mjL=AL8^((g_p1_o.AL9^AL8)&(AL8^AL7)),mjR=AR8^((g_p1_o.AR9^AR8)&(AR8^AR7));
u32 chL=EL11^(g_p1_o.EL13&(EL12^EL11)),chR=ER11^(g_p1_o.ER13&(ER12^ER11));
r42_v8_sub_s(g_out_T1_10_Lb,mjL,11u,32u,&cy_tl,&tL);
r42_v8_sub_s(g_out_T1_10_Rb,mjR,11u,32u,&cy_tr,&tR);
r42_v8_sub_s(g_out_CE10_Lb,chL,11u,32u,&cy_ce2,&ce2);
r42_v8_sub_s(g_out_CE10_Rb,chR,11u,32u,&cy_cer,&ceR);
r42_v8_sub_s(ceR,R42_DW14,11u,32u,&cy_ce1,&ce1);
r42_v8_sub_s(ce1,tR,11u,32u,&cy_ca1,&ca1);
r42_v8_sub_s(ce2,tL,11u,32u,&cy_ca2,&ca2);
u32 s0al=0u,s0ar=0u,s1el=0u,s1er=0u;
for(u32 i=11u;i<32u;i++){s0al|=r42_v8_S0_bit(AL8,i)<<i;s0ar|=r42_v8_S0_bit(AR8,i)<<i;s1el|=r42_v8_S1_bit(EL12,i)<<i;s1er|=r42_v8_S1_bit(ER12,i)<<i;}
r42_v8_add5_s(g_p1_o.rinv,s0al,~s0ar,s1er,~s1el,11u,32u,&cy_rh,&rhs_b);}
{u32 mk=0xFFFFF800u;
mR_b|=(AR8&AR7)&mk;mR_x|=(AR8^AR7)&mk;mL_b|=(AL8&AL7)&mk;mL_x|=(AL8^AL7)&mk;
cR_b|=(ER12&ER11)&mk;cR_e|=(~ER12)&mk;cL_b|=(EL12&EL11)&mk;cL_e|=(~EL12)&mk;}
g_f14_ca1=ca1;g_f14_ca2=ca2;g_f14_ce1=ce1;g_f14_ce2=ce2;
g_f14_mar_b=mR_b;g_f14_mar_x=mR_x;g_f14_mal_b=mL_b;g_f14_mal_x=mL_x;
g_f14_cer_b=cR_b;g_f14_cer_e=cR_e;g_f14_cel_b=cL_b;g_f14_cel_e=cL_e;
g_f14_AL8=AL8;g_f14_AR8=AR8;g_f14_EL12=EL12;g_f14_ER12=ER12;
g_f14_T1_11_L=(0u-g_p1_o.bA7L)-(g_p1_o.a109xL&AL8);g_f14_T1_11_R=(0u-g_p1_o.bA7R)-(g_p1_o.a109xR&AR8);
g_f14_EL11_b=EL11b;g_f14_ER11_b=ER11b;g_f14_cw15=cw15;g_f14_cw16=cw16;}
g_f14_rhs14=rhs_b-g_pp_d13[0];
_V8_D3_TICK();r=bool_f13_step_w_11(r,_cw7_cur);if(!(r>>7u))continue;
_V8_D3_TICK();r=bool_f13_step_w_12(r,_cw7_cur);if(!(r>>7u))continue;
u32 da=grp?1u:0u,db=grp?3u:2u;
u32 w_00=grp?w10:w00,w_01=grp?w11:w01,w_10=grp?w11:w01,w_11=grp?w31:w21;
u32 d_a=grp?g_pp_d13[1]:g_pp_d13[0],d_b=grp?g_pp_d13[3]:g_pp_d13[2];
u32 f027=_cw7_cur^w_00;
for(u32 dk=0u;dk<2u;dk++){
u32 di=dk?db:da,w_p0=dk?w_10:w_00,w_p1=dk?w_11:w_01,cp=dk?(w_10^f027):_cw7_cur,rp=r;
g_f14_rhs14=rhs_b-(dk?d_b:d_a);
u32 ok=1u;
for(u32 b=13u;b<17u;b++){_V8_D3_TICK();rp=r42_v8_f13_step_b(b,rp,cp);if(!(rp>>7u)){ok=0u;break;}}
if(!ok)continue;
u32 fd=cp^w_p0;
for(u32 pk=0u;pk<2u;pk++){
u32 cw17_b=pk?(w_p1^fd):cp;
u32 cw17=((cw17_b>>17u)&1u)?(cw17_b^0x00860000u):cw17_b;
for(u32 br17=0u;br17<2u;br17++){
_V8_D3_TICK();u32 r17=bool_f13_step_17(rp,br17);
if(r17>>7u){
u32 cw18=((cw17>>18u)&1u)?(cw17^0x00440000u):cw17;
for(u32 br18=0u;br18<2u;br18++){
_V8_D3_TICK();u32 r18=bool_f13_step_18(r17,br18);
if(r18>>7u){
u32 rt=r18,ok2=1u;
for(u32 b=19u;b<32u;b++){_V8_D3_TICK();rt=r42_v8_f13_step_b(b,rt,cw18);if(!(rt>>7u)){ok2=0u;break;}}
if(ok2){g_p1_d13_id=di;g_f14_win_w14=cw18;f13_leaf_v13();}}
cw18^=0x00440000u;}}
cw17^=0x00860000u;}}}}}}}}
#undef _V8_D3_TICK
#undef _D3_SL
#undef _D3_SE
#undef _D3_SP
#endif
ALWAYS_INLINE u32 bool_add_b21(u32 x,u32 b){u32 c=b&1u,r=x&0x1FFFFFu;u32 x0=(x>>21u)&1u,x1=(x>>22u)&1u,x2=(x>>23u)&1u,x3=(x>>24u)&1u,x4=(x>>25u)&1u,x5=(x>>26u)&1u,x6=(x>>27u)&1u,x7=(x>>28u)&1u,x8=(x>>29u)&1u,x9=(x>>30u)&1u,x10=(x>>31u)&1u;r|=(x0^c)<<21u;c&=x0;r|=(x1^c)<<22u;c&=x1;r|=(x2^c)<<23u;c&=x2;r|=(x3^c)<<24u;c&=x3;r|=(x4^c)<<25u;c&=x4;r|=(x5^c)<<26u;c&=x5;r|=(x6^c)<<27u;c&=x6;r|=(x7^c)<<28u;c&=x7;r|=(x8^c)<<29u;c&=x8;r|=(x9^c)<<30u;c&=x9;r|=(x10^c)<<31u;return r;}
ALWAYS_INLINE u32 bool_add_b25(u32 x,u32 b){u32 c=b&1u,r=x&0x1FFFFFFu;u32 x0=(x>>25u)&1u,x1=(x>>26u)&1u,x2=(x>>27u)&1u,x3=(x>>28u)&1u,x4=(x>>29u)&1u,x5=(x>>30u)&1u,x6=(x>>31u)&1u;r|=(x0^c)<<25u;c&=x0;r|=(x1^c)<<26u;c&=x1;r|=(x2^c)<<27u;c&=x2;r|=(x3^c)<<28u;c&=x3;r|=(x4^c)<<29u;c&=x4;r|=(x5^c)<<30u;c&=x5;r|=(x6^c)<<31u;return r;}
#define R42_P4_CNT_B16 1
#define R42_P4_B16_HOOK() do { if (g_p1_dfs_go) { r42_v5c_ring64x64_tick(&g_p1_rlo_b16,&g_p1_rhi_b16,&g_p1_hc_b16,P1_SUB_CAP_B16); } } while (0)
#ifndef R42_DW7Z_05FE_1F38115E_DFSL_FLAT_C_INC
#define R42_DW7Z_05FE_1F38115E_DFSL_FLAT_C_INC
#ifndef R42_P4_CNT_B16
#define R42_P4_CNT_B16 0
#endif
#ifdef R42_P4_STATS
#define _P4_SQ(x) do { (x)++; } while (0)
#else
#define _P4_SQ(x) do { } while (0)
#endif
#ifndef R42_W1_OPT_ADV_C_INC
#ifndef R42_W1_OPT_ADV_C_INC
#define R42_W1_OPT_ADV_C_INC
ALWAYS_INLINE u32 opt_adv_00_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6&(ebL^1u),nb7=b7&(ebR^1u);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 opt_adv_10_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 el1=el11^1u,er1=er11^1u,tL1=tL^1u,x91=x9^1u,tR1=tR^1u,x111=x11^1u;
u32 mR1=majR^mxR,mL1=majL^mxL,cR1=chR^(er13^1u),cL1=chL^(el13^1u);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6|(ebL^1u),nb7=b7|(ebR^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 opt_adv_01_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 dmR,u32 dmL,u32 dcR,u32 dcL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL,er1=er11^neR,tL1=tL^neL,tR1=tR^neR,dAL=neL^axL,dAR=neR^axR,x91=x9^dAL,x111=x11^dAR;
u32 mR1=majR^dmR,mL1=majL^dmL,cR1=chR^dcR,cL1=chL^dcL;
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6&(ebL1^1u),nb7=b7&(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 opt_adv_11_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 dmR,u32 dmL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL^1u,er1=er11^neR^1u,tL1=tL^neL^1u,tR1=tR^neR^1u,dAL=neL^axL^1u,dAR=neR^axR^1u,x91=x9^dAL,x111=x11^dAR;
u32 mR1=(majR^dmR)^(mxR^1u),mL1=(majL^dmL)^(mxL^1u),cR1=chR^(er13|(neR^1u)),cL1=chL^(el13|(neL^1u));
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6|(ebL1^1u),nb7=b7|(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
#endif
#endif
#ifndef R42_DW7Z_EX1_HELPERS
#define R42_DW7Z_EX1_HELPERS
ALWAYS_INLINE u32 opt_adv_ex1_gen(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15,u32 u16){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0^((cEL^b0^1u)&(u16^b0)),nb1=b1^((cER^b1^1u)&(u16^b1)),nb2=b2^((cAL^b2^1u)&(u16^b2)),nb3=b3^((cAR^b3^1u)&(u16^b3));
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
ALWAYS_INLINE u32 opt_adv_ex1_u16_0(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
ALWAYS_INLINE u32 opt_adv_ex1_u16_1(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
#endif
#define _P4_BASE(b, elr_w, rh_w, u15_e, u16_e) \
u32 _cEL=(g_p1_o.cEL12>>(b))&1u,_cER=(g_p1_o.cER12>>(b))&1u,_cAL=(g_p1_o.cAL8>>(b))&1u,_cAR=(g_p1_o.cAR8>>(b))&1u;\
u32 _e11L=(g_p1_o.EL11_cL>>(b))&1u,_e11R=((elr_w)>>(b))&1u,_neL=(g_p1_o.ne14L>>(b))&1u,_neR=(g_p1_o.ne14R>>(b))&1u;\
u32 _axL=(g_p1_o.a109xL>>(b))&1u,_axR=(g_p1_o.a109xR>>(b))&1u,_bA7L=(g_p1_o.bA7L>>(b))&1u,_bA7R=(g_p1_o.bA7R>>(b))&1u;\
u32 _ar9=(g_p1_o.AR9>>(b))&1u,_al9=(g_p1_o.AL9>>(b))&1u,_er13=(g_p1_o.ER13>>(b))&1u,_el13=(g_p1_o.EL13>>(b))&1u,_rh=((rh_w)>>(b))&1u;\
u32 _x0=_cEL^(cs&1u),_x1=_cER^((cs>>1u)&1u),_x2=_cAL^((cs>>2u)&1u),_x3=_cAR^((cs>>3u)&1u),_x4=_e11L^((cs>>4u)&1u),_x5=_e11R^((cs>>5u)&1u);\
u32 _eL=_x0^(u16_e),_eR=_x1^(u16_e),_aL=_x2^(u16_e),_aR=_x3^(u16_e);\
u32 _aeL=_neL&_eL,_aeR=_neR&_eR,_ebL=_x4^_aeL,_ebR=_x5^_aeR,_xaL=_axL&_aL,_xaR=_axR&_aR;\
u32 _k6=((cs>>6u)&1u)^(u15_e),_k7=((cs>>7u)&1u)^(u15_e),_el11=_ebL^_k6,_er11=_ebR^_k7;\
u32 _k8L=_bA7L^((cs>>8u)&1u),_tL=_el11^_k8L,_x9=_tL^_xaL,_a7L=_x9^((cs>>9u)&1u);\
u32 _k8R=_bA7R^((cs>>10u)&1u),_tR=_er11^_k8R,_x11=_tR^_xaR,_a7R=_x11^((cs>>11u)&1u);\
u32 _mxR=_ar9^_aR,_majR=(_ar9&_aR)^(_mxR&_a7R),_mxL=_al9^_aL,_majL=(_al9&_aL)^(_mxL&_a7L);\
u32 _chR=(_er13&_eR)^((_er13^1u)&_er11),_chL=(_el13&_eL)^((_el13^1u)&_el11);\
u32 _bok00=(((cs>>12u)&1u)^1u^_rh)^(_majR^_chL^(_majL^1u)^(_chR^1u))
#define _P4_ADV00() opt_adv_00_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh)
#define _P4_ADV10() opt_adv_10_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_mxR,_mxL,_er13,_el13,_rh)
#define _P4_ADV01(dmR,dmL,dcR,dcL) opt_adv_01_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,(dmR),(dmL),(dcR),(dcL),_rh)
#define _P4_ADV11(dmR,dmL) opt_adv_11_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,(dmR),(dmL),_mxR,_mxL,_er13,_el13,_rh)
#define _P4_ADVEX(u15_e, u16_e) r42_v2_opt_adv_ex1_gen(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e),(u16_e))
#define _P4_ADVEX_U15_0(u16_e) r42_v2_opt_adv_ex1_u15_0_gen16(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u16_e))
#define _P4_ADVEX_U15_1(u16_e) r42_v2_opt_adv_ex1_u15_1_gen16(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u16_e))
#define _P4_ADVEX_U0(u15_e) opt_adv_ex1_u16_0(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e))
#define _P4_ADVEX_U1(u15_e) opt_adv_ex1_u16_1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e))
#define _P4_SET(w, b, v) (((w) & ~(1u << (b))) | (((u32)(v)) << (b)))
#define _P4_Q_OPEN(tag, b, elr_w, rh_w, w15_in, w16_in) \
{u32 _m##tag = 0u;u64 _pk##tag = 0ULL;\
u32 _w15z##tag =(w15_in)& ~(1u <<(b)),_w16z##tag =(w16_in)& ~(1u <<(b));\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_q,&g_p1_rhi_q,&g_p1_hc_q,P1_SUB_CAP_Q);u32 cs = _cs_in;(void)cs;_P4_SQ(g_p4_q);_P4_BASE((b),(elr_w),(rh_w),0u,0u);\
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;\
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;\
u32 _dcR=_er13|_neR,_dcL=_el13|_neL,_db16=((_dmR^_dmL)^_dcR)^_dcL,_b10=_bok00^_db16,_b11=_b01^_db16;\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_a00);_m##tag|=1u;_pk##tag|=(u64)_P4_ADV00();}\
if(_b01){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_a10);_m##tag|=2u;_pk##tag|=((u64)_P4_ADV10())<<14u;}\
if(_b10){r42_v5c_ring64x64_tick(&g_p1_rlo_ahi,&g_p1_rhi_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a01);_m##tag|=4u;_pk##tag|=((u64)_P4_ADV01(_dmR,_dmL,_dcR,_dcL))<<28u;}\
if(_b11){r42_v5c_ring64x64_tick(&g_p1_rlo_ahi,&g_p1_rhi_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a11);_m##tag|=8u;_pk##tag|=((u64)_P4_ADV11(_dmR,_dmL))<<42u;}}\
for(u32 _k##tag=0u;_k##tag<4u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(u32)((_pk##tag>>(_k##tag*14u))&0x3FFFu);\
u32 _v15##tag=_k##tag&1u,_v16##tag=(_k##tag>>1u)&1u;\
u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b)),_nw16##tag=_w16z##tag|(_v16##tag<<(b));
#define _P4_Q_CLOSE() } } }
#define _P4_P16_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_v15f##tag=(v15_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_w16z##tag=(w16_in)&~(1u<<(b));\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_p16,&g_p1_rhi_p16,&g_p1_hc_p16,P1_SUB_CAP_P16);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_p16);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,0u);\
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;\
u32 _dcR=_er13|_neR,_dcL=_el13|_neL,_b10=_bok00^(((_dmR^_dmL)^_dcR)^_dcL);\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_m##tag|=1u;_pk##tag|=_P4_ADVEX_U0(_v15f##tag);}\
if(_b10){r42_v5c_ring64x64_tick(&g_p1_rlo_ahi,&g_p1_rhi_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a01);\
u32 _aeL1=_aeL^_neL,_aeR1=_aeR^_neR,_ebL1=_ebL^_neL,_ebR1=_ebR^_neR,_xaL1=_xaL^_axL,_xaR1=_xaR^_axR;\
u32 _el1=_el11^_neL,_er1=_er11^_neR,_tL1=_tL^_neL,_tR1=_tR^_neR,_x91=_x9^_dAL,_x111=_x11^_dAR;\
u32 _mR1=_majR^_dmR,_mL1=_majL^_dmL,_cR1=_chR^_dcR,_cL1=_chL^_dcL;\
_m##tag|=2u;_pk##tag|=opt_adv_ex1_u16_1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL1,_aeR1,_ebL1,_ebR1,_xaL1,_xaR1,_el1,_er1,_k6,_k7,_k8L,_k8R,_tL1,_tR1,_x91,_x111,_mR1,_mL1,_cR1,_cL1,_rh,_v15f##tag)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v16##tag=_k##tag;u32 _nw16##tag=_w16z##tag|(_v16##tag<<(b));
#define _P4_P16_CLOSE() } } }
#define _P4_P15_OPEN(tag, b, elr_w, rh_w, v16_e, allow_m, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_v16f##tag=(v16_e),_almv##tag=(allow_m);\
u32 _w15z##tag=(w15_in)&~(1u<<(b)),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){u32 cs=_cs_in;(void)cs;if(_almv##tag==3u){r42_v5c_ring64x64_tick(&g_p1_rlo_p15,&g_p1_rhi_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);_P4_SQ(g_p4_p15);}else{r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);_P4_SQ(g_p4_ex1);}_P4_BASE((b),(elr_w),(rh_w),0u,_v16f##tag);\
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));\
if((_almv##tag&1u)&&_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_aexg,&g_p1_rhi_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_m##tag|=1u;_pk##tag|=_P4_ADVEX(0u,_v16f##tag);}\
if((_almv##tag&2u)&&_b01){r42_v5c_ring64x64_tick(&g_p1_rlo_aexg,&g_p1_rhi_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);\
u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u);\
_m##tag|=2u;_pk##tag|=r42_v2_opt_adv_ex1_gen(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u,_v16f##tag)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v15##tag=_k##tag;u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b));
#define _P4_P15_CLOSE() } } }
#define _P4_P15_U0_OPEN(tag, b, elr_w, rh_w, allow_m, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_almv##tag=(allow_m);\
u32 _w15z##tag=(w15_in)&~(1u<<(b)),_nw16##tag=(w16_in)&~(1u<<(b));\
if(g_p1_dfs_go){u32 cs=_cs_in;(void)cs;if(_almv##tag==3u){r42_v5c_ring64x64_tick(&g_p1_rlo_p15,&g_p1_rhi_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);_P4_SQ(g_p4_p15);}else{r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);_P4_SQ(g_p4_ex1);}_P4_BASE((b),(elr_w),(rh_w),0u,0u);\
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));\
if((_almv##tag&1u)&&_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_m##tag|=1u;_pk##tag|=_P4_ADVEX_U0(0u);}\
if((_almv##tag&2u)&&_b01){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);\
u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u);\
_m##tag|=2u;_pk##tag|=opt_adv_ex1_u16_0(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v15##tag=_k##tag;u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b));
#define _P4_EX1_OPEN(tag, b, elr_w, rh_w, v15_e, v16_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v15f##tag=(v15_e),_v16f##tag=(v16_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,_v16f##tag);\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_aexg,&g_p1_rhi_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_ok##tag=1u;_ncs##tag=_P4_ADVEX(_v15f##tag,_v16f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_U15_OPEN(tag, b, elr_w, rh_w, u15c, v16_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v16f##tag=(v16_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),(u15c)),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),(u15c),_v16f##tag);\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_aexg,&g_p1_rhi_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_ok##tag=1u;_ncs##tag=_P4_ADVEX_U15_##u15c(_v16f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_U1_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v15f##tag=(v15_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_nw16##tag=(w16_in)|(1u<<(b));\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,1u);\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_ok##tag=1u;_ncs##tag=_P4_ADVEX_U1(_v15f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_CLOSE() } }

/* === Tick10-C1 S32_L12_5681012 pure-scalar MBFS (ZERO runtime-indexed arrays, 960 B .bss!) === */
typedef struct { u16 tag; u16 mask; u8 mrg; u8 valid; } s32_slot_t;
typedef struct {
    s32_slot_t s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15;
    s32_slot_t s16,s17,s18,s19,s20,s21,s22,s23,s24,s25,s26,s27,s28,s29,s30,s31;
} s32_lay_t;
static s32_lay_t g_s32_l5,g_s32_l6,g_s32_l8,g_s32_l10,g_s32_l12;
static u32 g_s32_fam,g_s32_u3,g_s32_elf,g_s32_rhf;
static u32 g_s32_ne0,g_s32_ne1,g_s32_ne2,g_s32_ne3,g_s32_ne4;
static u64 g_p1_rlo_mh0,g_p1_rhi_mh0;static u32 g_p1_hc_mh0;
static u64 g_p1_rlo_mi0,g_p1_rhi_mi0;static u32 g_p1_hc_mi0;
static u64 g_p1_rlo_mo0,g_p1_rhi_mo0;static u32 g_p1_hc_mo0;
static u64 g_p1_rlo_moc0,g_p1_rhi_moc0;static u32 g_p1_hc_moc0;
static u64 g_p1_rlo_mh1,g_p1_rhi_mh1;static u32 g_p1_hc_mh1;
static u64 g_p1_rlo_mi1,g_p1_rhi_mi1;static u32 g_p1_hc_mi1;
static u64 g_p1_rlo_mo1,g_p1_rhi_mo1;static u32 g_p1_hc_mo1;
static u64 g_p1_rlo_moc1,g_p1_rhi_moc1;static u32 g_p1_hc_moc1;
static u64 g_p1_rlo_mh2,g_p1_rhi_mh2;static u32 g_p1_hc_mh2;
static u64 g_p1_rlo_mi2,g_p1_rhi_mi2;static u32 g_p1_hc_mi2;
static u64 g_p1_rlo_mo2,g_p1_rhi_mo2;static u32 g_p1_hc_mo2;
static u64 g_p1_rlo_moc2,g_p1_rhi_moc2;static u32 g_p1_hc_moc2;
static u64 g_p1_rlo_mh3,g_p1_rhi_mh3;static u32 g_p1_hc_mh3;
static u64 g_p1_rlo_mi3,g_p1_rhi_mi3;static u32 g_p1_hc_mi3;
static u64 g_p1_rlo_mo3,g_p1_rhi_mo3;static u32 g_p1_hc_mo3;
static u64 g_p1_rlo_moc3,g_p1_rhi_moc3;static u32 g_p1_hc_moc3;
static u64 g_p1_rlo_mh4,g_p1_rhi_mh4;static u32 g_p1_hc_mh4;
static u64 g_p1_rlo_mi4,g_p1_rhi_mi4;static u32 g_p1_hc_mi4;
static u64 g_p1_rlo_mo4,g_p1_rhi_mo4;static u32 g_p1_hc_mo4;
static u64 g_p1_rlo_moc4,g_p1_rhi_moc4;static u32 g_p1_hc_moc4;
static u64 g_p1_rlo_rq,g_p1_rhi_rq;static u32 g_p1_hc_rq;
static u64 g_p1_rlo_rp15,g_p1_rhi_rp15;static u32 g_p1_hc_rp15;
static u64 g_p1_rlo_rp16,g_p1_rhi_rp16;static u32 g_p1_hc_rp16;
static u64 g_p1_rlo_rex1,g_p1_rhi_rex1;static u32 g_p1_hc_rex1;
static u64 g_p1_rlo_ralo,g_p1_rhi_ralo;static u32 g_p1_hc_ralo;
static u64 g_p1_rlo_rahi,g_p1_rhi_rahi;static u32 g_p1_hc_rahi;
static u64 g_p1_rlo_raex,g_p1_rhi_raex;static u32 g_p1_hc_raex;
static u64 g_p1_rlo_rcmp14,g_p1_rhi_rcmp14;static u32 g_p1_hc_rcmp14;
static u64 g_p1_rlo_b4f1,g_p1_rhi_b4f1;static u32 g_p1_hc_b4f1;
static inline u16 s32_reconstruct_cs(u32 h, u16 tag) {
    u32 lo = (h ^ (u32)tag ^ ((u32)tag >> 5u)) & 31u;
    return (u16)(((u32)tag << 5u) | lo);
}
static inline void s32_clear(s32_lay_t *L) { L->s0.valid=0u;L->s1.valid=0u;L->s2.valid=0u;L->s3.valid=0u;L->s4.valid=0u;L->s5.valid=0u;L->s6.valid=0u;L->s7.valid=0u;L->s8.valid=0u;L->s9.valid=0u;L->s10.valid=0u;L->s11.valid=0u;L->s12.valid=0u;L->s13.valid=0u;L->s14.valid=0u;L->s15.valid=0u;L->s16.valid=0u;L->s17.valid=0u;L->s18.valid=0u;L->s19.valid=0u;L->s20.valid=0u;L->s21.valid=0u;L->s22.valid=0u;L->s23.valid=0u;L->s24.valid=0u;L->s25.valid=0u;L->s26.valid=0u;L->s27.valid=0u;L->s28.valid=0u;L->s29.valid=0u;L->s30.valid=0u;L->s31.valid=0u; }
LOCAL_NOINLINE u32 s32_ins_raw(
    s32_lay_t *L, u16 cs, u16 mask, u8 mrg,
    u64 *rlo_h, u64 *rhi_h, u32 *hc_h, u32 cap_h,
    u64 *rlo_i, u64 *rhi_i, u32 *hc_i, u32 cap_i,
    u64 *rlo_o, u64 *rhi_o, u32 *hc_o, u32 cap_o) {
    u32 h = (u32)((cs ^ (cs >> 5u) ^ (cs >> 10u)) & 31u);
    u16 tag = (u16)(cs >> 5u);
    switch (h) {
case 0u: { if (!L->s0.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s0.tag = tag; L->s0.mask = mask; L->s0.mrg = mrg; L->s0.valid = 1u; return 1u; } if (L->s0.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s0.mask |= mask; L->s0.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 1u: { if (!L->s1.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s1.tag = tag; L->s1.mask = mask; L->s1.mrg = mrg; L->s1.valid = 1u; return 1u; } if (L->s1.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s1.mask |= mask; L->s1.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 2u: { if (!L->s2.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s2.tag = tag; L->s2.mask = mask; L->s2.mrg = mrg; L->s2.valid = 1u; return 1u; } if (L->s2.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s2.mask |= mask; L->s2.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 3u: { if (!L->s3.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s3.tag = tag; L->s3.mask = mask; L->s3.mrg = mrg; L->s3.valid = 1u; return 1u; } if (L->s3.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s3.mask |= mask; L->s3.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 4u: { if (!L->s4.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s4.tag = tag; L->s4.mask = mask; L->s4.mrg = mrg; L->s4.valid = 1u; return 1u; } if (L->s4.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s4.mask |= mask; L->s4.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 5u: { if (!L->s5.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s5.tag = tag; L->s5.mask = mask; L->s5.mrg = mrg; L->s5.valid = 1u; return 1u; } if (L->s5.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s5.mask |= mask; L->s5.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 6u: { if (!L->s6.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s6.tag = tag; L->s6.mask = mask; L->s6.mrg = mrg; L->s6.valid = 1u; return 1u; } if (L->s6.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s6.mask |= mask; L->s6.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 7u: { if (!L->s7.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s7.tag = tag; L->s7.mask = mask; L->s7.mrg = mrg; L->s7.valid = 1u; return 1u; } if (L->s7.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s7.mask |= mask; L->s7.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 8u: { if (!L->s8.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s8.tag = tag; L->s8.mask = mask; L->s8.mrg = mrg; L->s8.valid = 1u; return 1u; } if (L->s8.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s8.mask |= mask; L->s8.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 9u: { if (!L->s9.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s9.tag = tag; L->s9.mask = mask; L->s9.mrg = mrg; L->s9.valid = 1u; return 1u; } if (L->s9.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s9.mask |= mask; L->s9.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 10u: { if (!L->s10.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s10.tag = tag; L->s10.mask = mask; L->s10.mrg = mrg; L->s10.valid = 1u; return 1u; } if (L->s10.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s10.mask |= mask; L->s10.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 11u: { if (!L->s11.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s11.tag = tag; L->s11.mask = mask; L->s11.mrg = mrg; L->s11.valid = 1u; return 1u; } if (L->s11.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s11.mask |= mask; L->s11.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 12u: { if (!L->s12.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s12.tag = tag; L->s12.mask = mask; L->s12.mrg = mrg; L->s12.valid = 1u; return 1u; } if (L->s12.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s12.mask |= mask; L->s12.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 13u: { if (!L->s13.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s13.tag = tag; L->s13.mask = mask; L->s13.mrg = mrg; L->s13.valid = 1u; return 1u; } if (L->s13.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s13.mask |= mask; L->s13.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 14u: { if (!L->s14.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s14.tag = tag; L->s14.mask = mask; L->s14.mrg = mrg; L->s14.valid = 1u; return 1u; } if (L->s14.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s14.mask |= mask; L->s14.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 15u: { if (!L->s15.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s15.tag = tag; L->s15.mask = mask; L->s15.mrg = mrg; L->s15.valid = 1u; return 1u; } if (L->s15.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s15.mask |= mask; L->s15.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 16u: { if (!L->s16.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s16.tag = tag; L->s16.mask = mask; L->s16.mrg = mrg; L->s16.valid = 1u; return 1u; } if (L->s16.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s16.mask |= mask; L->s16.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 17u: { if (!L->s17.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s17.tag = tag; L->s17.mask = mask; L->s17.mrg = mrg; L->s17.valid = 1u; return 1u; } if (L->s17.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s17.mask |= mask; L->s17.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 18u: { if (!L->s18.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s18.tag = tag; L->s18.mask = mask; L->s18.mrg = mrg; L->s18.valid = 1u; return 1u; } if (L->s18.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s18.mask |= mask; L->s18.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 19u: { if (!L->s19.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s19.tag = tag; L->s19.mask = mask; L->s19.mrg = mrg; L->s19.valid = 1u; return 1u; } if (L->s19.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s19.mask |= mask; L->s19.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 20u: { if (!L->s20.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s20.tag = tag; L->s20.mask = mask; L->s20.mrg = mrg; L->s20.valid = 1u; return 1u; } if (L->s20.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s20.mask |= mask; L->s20.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 21u: { if (!L->s21.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s21.tag = tag; L->s21.mask = mask; L->s21.mrg = mrg; L->s21.valid = 1u; return 1u; } if (L->s21.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s21.mask |= mask; L->s21.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 22u: { if (!L->s22.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s22.tag = tag; L->s22.mask = mask; L->s22.mrg = mrg; L->s22.valid = 1u; return 1u; } if (L->s22.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s22.mask |= mask; L->s22.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 23u: { if (!L->s23.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s23.tag = tag; L->s23.mask = mask; L->s23.mrg = mrg; L->s23.valid = 1u; return 1u; } if (L->s23.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s23.mask |= mask; L->s23.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 24u: { if (!L->s24.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s24.tag = tag; L->s24.mask = mask; L->s24.mrg = mrg; L->s24.valid = 1u; return 1u; } if (L->s24.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s24.mask |= mask; L->s24.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 25u: { if (!L->s25.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s25.tag = tag; L->s25.mask = mask; L->s25.mrg = mrg; L->s25.valid = 1u; return 1u; } if (L->s25.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s25.mask |= mask; L->s25.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 26u: { if (!L->s26.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s26.tag = tag; L->s26.mask = mask; L->s26.mrg = mrg; L->s26.valid = 1u; return 1u; } if (L->s26.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s26.mask |= mask; L->s26.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 27u: { if (!L->s27.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s27.tag = tag; L->s27.mask = mask; L->s27.mrg = mrg; L->s27.valid = 1u; return 1u; } if (L->s27.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s27.mask |= mask; L->s27.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 28u: { if (!L->s28.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s28.tag = tag; L->s28.mask = mask; L->s28.mrg = mrg; L->s28.valid = 1u; return 1u; } if (L->s28.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s28.mask |= mask; L->s28.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 29u: { if (!L->s29.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s29.tag = tag; L->s29.mask = mask; L->s29.mrg = mrg; L->s29.valid = 1u; return 1u; } if (L->s29.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s29.mask |= mask; L->s29.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 30u: { if (!L->s30.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s30.tag = tag; L->s30.mask = mask; L->s30.mrg = mrg; L->s30.valid = 1u; return 1u; } if (L->s30.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s30.mask |= mask; L->s30.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
case 31u: { if (!L->s31.valid) { r42_v5c_ring64x64_tick(rlo_i,rhi_i,hc_i,cap_i); L->s31.tag = tag; L->s31.mask = mask; L->s31.mrg = mrg; L->s31.valid = 1u; return 1u; } if (L->s31.tag == tag) { r42_v5c_ring64x64_tick(rlo_h,rhi_h,hc_h,cap_h); L->s31.mask |= mask; L->s31.mrg = 1u; return 1u; } r42_v5c_ring64x64_tick(rlo_o,rhi_o,hc_o,cap_o); return 0u; }
    default: return 0u;
    }
}
static inline u32 s32_ins(s32_lay_t *L, u32 li, u16 cs, u16 mask, u8 mrg) {
    switch (li) {
case 0u: return s32_ins_raw(L,cs,mask,mrg,&g_p1_rlo_mh0,&g_p1_rhi_mh0,&g_p1_hc_mh0,P1_SUB_CAP_MH0,&g_p1_rlo_mi0,&g_p1_rhi_mi0,&g_p1_hc_mi0,P1_SUB_CAP_MI0,&g_p1_rlo_mo0,&g_p1_rhi_mo0,&g_p1_hc_mo0,P1_SUB_CAP_MO0);
case 1u: return s32_ins_raw(L,cs,mask,mrg,&g_p1_rlo_mh1,&g_p1_rhi_mh1,&g_p1_hc_mh1,P1_SUB_CAP_MH1,&g_p1_rlo_mi1,&g_p1_rhi_mi1,&g_p1_hc_mi1,P1_SUB_CAP_MI1,&g_p1_rlo_mo1,&g_p1_rhi_mo1,&g_p1_hc_mo1,P1_SUB_CAP_MO1);
case 2u: return s32_ins_raw(L,cs,mask,mrg,&g_p1_rlo_mh2,&g_p1_rhi_mh2,&g_p1_hc_mh2,P1_SUB_CAP_MH2,&g_p1_rlo_mi2,&g_p1_rhi_mi2,&g_p1_hc_mi2,P1_SUB_CAP_MI2,&g_p1_rlo_mo2,&g_p1_rhi_mo2,&g_p1_hc_mo2,P1_SUB_CAP_MO2);
case 3u: return s32_ins_raw(L,cs,mask,mrg,&g_p1_rlo_mh3,&g_p1_rhi_mh3,&g_p1_hc_mh3,P1_SUB_CAP_MH3,&g_p1_rlo_mi3,&g_p1_rhi_mi3,&g_p1_hc_mi3,P1_SUB_CAP_MI3,&g_p1_rlo_mo3,&g_p1_rhi_mo3,&g_p1_hc_mo3,P1_SUB_CAP_MO3);
case 4u: return s32_ins_raw(L,cs,mask,mrg,&g_p1_rlo_mh4,&g_p1_rhi_mh4,&g_p1_hc_mh4,P1_SUB_CAP_MH4,&g_p1_rlo_mi4,&g_p1_rhi_mi4,&g_p1_hc_mi4,P1_SUB_CAP_MI4,&g_p1_rlo_mo4,&g_p1_rhi_mo4,&g_p1_hc_mo4,P1_SUB_CAP_MO4);
    default: return 0u;
    }
}
static inline void s32_mark_ne(u32 li) {
    switch (li) {
    case 0u: g_s32_ne0 = 1u; break;
    case 1u: g_s32_ne1 = 1u; break;
    case 2u: g_s32_ne2 = 1u; break;
    case 3u: g_s32_ne3 = 1u; break;
    default: g_s32_ne4 = 1u; break;
    }
}
LOCAL_NOINLINE void s32_step_base(u32 b, u32 cs, u32 el, u32 rh, u32 v15, u32 v16, u32 *bok, u32 *ncs) {
    u32 _cEL=(g_p1_o.cEL12>>b)&1u,_cER=(g_p1_o.cER12>>b)&1u,_cAL=(g_p1_o.cAL8>>b)&1u,_cAR=(g_p1_o.cAR8>>b)&1u;
    u32 _e11L=(g_p1_o.EL11_cL>>b)&1u,_e11R=(el>>b)&1u,_neL=(g_p1_o.ne14L>>b)&1u,_neR=(g_p1_o.ne14R>>b)&1u;
    u32 _axL=(g_p1_o.a109xL>>b)&1u,_axR=(g_p1_o.a109xR>>b)&1u,_bA7L=(g_p1_o.bA7L>>b)&1u,_bA7R=(g_p1_o.bA7R>>b)&1u;
    u32 _ar9=(g_p1_o.AR9>>b)&1u,_al9=(g_p1_o.AL9>>b)&1u,_er13=(g_p1_o.ER13>>b)&1u,_el13=(g_p1_o.EL13>>b)&1u,_rh=(rh>>b)&1u;
    u32 _x0=_cEL^(cs&1u),_x1=_cER^((cs>>1u)&1u),_x2=_cAL^((cs>>2u)&1u),_x3=_cAR^((cs>>3u)&1u),_x4=_e11L^((cs>>4u)&1u),_x5=_e11R^((cs>>5u)&1u);
    u32 _eL=_x0^v16,_eR=_x1^v16,_aL=_x2^v16,_aR=_x3^v16;
    u32 _aeL=_neL&_eL,_aeR=_neR&_eR,_ebL=_x4^_aeL,_ebR=_x5^_aeR,_xaL=_axL&_aL,_xaR=_axR&_aR;
    u32 _k6=((cs>>6u)&1u)^v15,_k7=((cs>>7u)&1u)^v15,_el11=_ebL^_k6,_er11=_ebR^_k7;
    u32 _k8L=_bA7L^((cs>>8u)&1u),_tL=_el11^_k8L,_x9=_tL^_xaL,_a7L=_x9^((cs>>9u)&1u);
    u32 _k8R=_bA7R^((cs>>10u)&1u),_tR=_er11^_k8R,_x11=_tR^_xaR,_a7R=_x11^((cs>>11u)&1u);
    u32 _mxR=_ar9^_aR,_majR=(_ar9&_aR)^(_mxR&_a7R),_mxL=_al9^_aL,_majL=(_al9&_aL)^(_mxL&_a7L);
    u32 _chR=(_er13&_eR)^((_er13^1u)&_er11),_chL=(_el13&_eL)^((_el13^1u)&_el11);
    *bok=(((cs>>12u)&1u)^1u^_rh)^(_majR^_chL^(_majL^1u)^(_chR^1u));
    if(*bok&&ncs)*ncs=r42_v2_opt_adv_ex1_gen(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,v15,v16);
}
LOCAL_NOINLINE void s32_rec_b0_11(u32 b, u32 cs, u32 w15, u32 w16, u32 el, u32 rh,
    u32 f15m, u32 f15v, u32 f16m, u32 f16v, u32 tgt_cs, u32 hi15, u32 hi16, u32 shi, u32 fam, u32 u3) {
    if(!g_p1_dfs_go)return;
    if(b==12u){
        r42_v5c_ring64x64_tick(&g_p1_rlo_rcmp14,&g_p1_rhi_rcmp14,&g_p1_hc_rcmp14,P1_SUB_CAP_RCMP14);
        if(cs==tgt_cs){
            u32 fw15=hi15|w15, fw16=hi16|w16;
            u32 _u2=((fw15>>20u)&1u)^1u,_u1=((fw15>>22u)&1u)^1u,_u0=((fw15>>24u)&1u)^1u;
            g_p1_b01=(fam<<4u)|u3|(_u2<<1u)|(_u1<<2u)|(_u0<<3u);
            g_leaf_w15=fw15;g_leaf_w16=fw16;g_p1_cur_shi=shi;
            eq17_leaf_v13();
        }
        return;
    }
    u32 allow=0xFu;
    if((f15m>>b)&1u)allow&=((f15v>>b)&1u)?0xAu:0x5u;
    if((f16m>>b)&1u)allow&=((f16v>>b)&1u)?0xCu:0x3u;
    if(!allow)return;
    if(allow==0xFu)r42_v5c_ring64x64_tick(&g_p1_rlo_rq,&g_p1_rhi_rq,&g_p1_hc_rq,P1_SUB_CAP_RQ);
    else if(allow==0x5u||allow==0xAu)r42_v5c_ring64x64_tick(&g_p1_rlo_rp16,&g_p1_rhi_rp16,&g_p1_hc_rp16,P1_SUB_CAP_RP16);
    else if(allow==0x3u||allow==0xCu)r42_v5c_ring64x64_tick(&g_p1_rlo_rp15,&g_p1_rhi_rp15,&g_p1_hc_rp15,P1_SUB_CAP_RP15);
    else r42_v5c_ring64x64_tick(&g_p1_rlo_rex1,&g_p1_rhi_rex1,&g_p1_hc_rex1,P1_SUB_CAP_REX1);
    for(u32 k=0u;k<4u;k++)if((allow>>k)&1u){
        u32 v15=k&1u,v16=(k>>1u)&1u,bok=0u,ncs=0u;
        s32_step_base(b,cs,el,rh,v15,v16,&bok,&ncs);
        if(!bok)continue;
        if(allow==0xFu||allow==0x5u||allow==0xAu){if(v16)r42_v5c_ring64x64_tick(&g_p1_rlo_rahi,&g_p1_rhi_rahi,&g_p1_hc_rahi,P1_SUB_CAP_RAHI);else r42_v5c_ring64x64_tick(&g_p1_rlo_ralo,&g_p1_rhi_ralo,&g_p1_hc_ralo,P1_SUB_CAP_RALO);}
        else r42_v5c_ring64x64_tick(&g_p1_rlo_raex,&g_p1_rhi_raex,&g_p1_hc_raex,P1_SUB_CAP_RAEX);
        s32_rec_b0_11(b+1u,ncs,w15|(v15<<b),w16|(v16<<b),(b==4u)?g_s32_elf:el,(b==4u)?g_s32_rhf:rh,f15m,f15v,f16m,f16v,tgt_cs,hi15,hi16,shi,fam,u3);
    }
}
LOCAL_NOINLINE void s32_tail_12(u32 b, u32 cs, u16 mask, u16 mask2, u8 mrg, u32 w15, u32 w16,
    u32 el, u32 rh, u32 shi, u32 b13m, u32 mu0, u32 tgt_cs) {
    if(!g_p1_dfs_go)return;
    u32 fam=g_s32_fam,u3=g_s32_u3;
    if(b==16u){r42_v5c_ring64x64_tick(&g_p1_rlo_b16,&g_p1_rhi_b16,&g_p1_hc_b16,P1_SUB_CAP_B16);if(shi==1u){u32 hi16=((rh>>16u)+(fam?1u:0xFFFFu)-0x0800u)&0xFFFFu;rh=(rh&0xFFFFu)|(hi16<<16u);}}
    u32 mw0=(mask>>0u)&3u,mu1=(mask>>2u)&3u,mw6=(mask>>4u)&3u,mw8=(mask>>6u)&3u,mw10=(mask>>8u)&3u,m15_12=(mask>>10u)&3u,m16_12=(mask>>12u)&3u,m15_10=(mask>>14u)&3u;
    u32 m15_16=(mask2>>0u)&3u,m16_16=(mask2>>2u)&3u,m15_17=(mask2>>4u)&3u,m16_13=(mask2>>6u)&3u;
    u32 allow=0u;
    if(b==12u||b==20u)allow=0xFu;
    else if(b==15u||b==30u)allow=(1u<<(fam^1u))|(1u<<((fam^1u)|2u));
    else if(b==13u){if(m15_12&1u)allow|=5u;if(m15_12&2u)allow|=10u;}
    else if(b==14u){if(mw10&1u)allow|=1u<<(fam|((fam^1u)<<1u));if(mw10&2u)allow|=1u<<(fam|(fam<<1u));}
    else if(b==16u){if(m16_12&1u)allow|=1u<<(fam|(fam<<1u));if(m16_12&2u)allow|=1u<<(fam|((fam^1u)<<1u));}
    else if(b==17u){if(m15_16&1u)allow|=8u;if(m15_16&2u)allow|=4u;}
    else if(b==18u){u32 v15=u3^1u;allow=(1u<<v15)|(1u<<(v15|2u));}
    else if(b==19u)allow=10u;
    else if(b==21u){if(mw0&1u){u32 x=1u^fam;allow|=(1u<<(x<<1u))|(1u<<(1u|(x<<1u)));}if(mw0&2u){u32 x=fam;allow|=(1u<<(x<<1u))|(1u<<(1u|(x<<1u)));}}
    else if(b==22u){if(mu1&1u)allow|=10u;if(mu1&2u)allow|=5u;}
    else if(b==23u){u32 v15m=0u,p20=((w15>>20u)&1u)^1u,v16m=0u;if(m15_12&1u)v15m|=1u<<(1u^fam);if(m15_12&2u)v15m|=1u<<fam;if(mw6&1u)v16m|=1u<<p20;if(mw6&2u)v16m|=1u<<(p20^1u);for(u32 a=0u;a<2u;a++)for(u32 c=0u;c<2u;c++)if(((v15m>>a)&1u)&&((v16m>>c)&1u))allow|=1u<<(a|(c<<1u));}
    else if(b==24u){if(mu0&1u)allow|=10u;if(mu0&2u)allow|=5u;}
    else if(b==25u){if(m15_10&1u)allow|=1u<<((1u^fam)|2u);if(m15_10&2u)allow|=1u<<(fam|2u);}
    else if(b==26u){u32 p234=(((w16>>23u)^(w16>>24u))&1u)^1u,v16m=0u;if(m16_16&1u)v16m|=1u<<p234;if(m16_16&2u)v16m|=1u<<(p234^1u);if(v16m&1u)allow|=1u;if(v16m&2u)allow|=4u;}
    else if(b==27u){if(b13m&2u)allow|=3u;if(b13m&1u)for(u32 t=0u;t<2u;t++)if((m15_17>>t)&1u)for(u32 a=0u;a<2u;a++)if((m15_10>>a)&1u)for(u32 u=0u;u<2u;u++)if((mu0>>u)&1u)allow|=1u<<(t^a^u^u3^fam);}
    else if(b==28u){u32 v16m=0u;if(m16_13&1u)v16m|=1u<<fam;if(m16_13&2u)v16m|=1u<<(fam^1u);if(v16m&1u)allow|=3u;if(v16m&2u)allow|=12u;}
    else if(b==29u){u32 v16m=0u;for(u32 a=0u;a<2u;a++)if((mw8>>a)&1u)for(u32 c=0u;c<2u;c++)if((mu1>>c)&1u)v16m|=1u<<(a^c^1u);for(u32 a=0u;a<2u;a++)if((m15_10>>a)&1u)for(u32 c=0u;c<2u;c++)if((v16m>>c)&1u)allow|=1u<<(a|(c<<1u));}
    else if(b==31u){u32 w27=(w15>>27u)&1u,v15m=0u,v16m=0u;for(u32 a=0u;a<2u;a++)if((m15_10>>a)&1u)v15m|=1u<<(w27^a);for(u32 a=0u;a<2u;a++)if((mw10>>a)&1u)for(u32 u=0u;u<2u;u++)if((mu0>>u)&1u)v16m|=1u<<(a^u);for(u32 a=0u;a<2u;a++)if((v15m>>a)&1u)for(u32 c=0u;c<2u;c++)if((v16m>>c)&1u)allow|=1u<<(a|(c<<1u));}
    if(!allow)return;
    if(allow==0xFu)r42_v5c_ring64x64_tick(&g_p1_rlo_q,&g_p1_rhi_q,&g_p1_hc_q,P1_SUB_CAP_Q);
    else if(allow==0x5u||allow==0xAu)r42_v5c_ring64x64_tick(&g_p1_rlo_p16,&g_p1_rhi_p16,&g_p1_hc_p16,P1_SUB_CAP_P16);
    else if(allow==0x3u||allow==0xCu)r42_v5c_ring64x64_tick(&g_p1_rlo_p15,&g_p1_rhi_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);
    else r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);
    for(u32 k=0u;k<4u;k++)if((allow>>k)&1u){
        u32 v15=k&1u,v16=(k>>1u)&1u,bok=0u,ncs=0u;
        s32_step_base(b,cs,el,rh,v15,v16,&bok,&ncs);
        if(!bok)continue;
        u32 nw15=(w15&~(1u<<b))|(v15<<b),nw16=(w16&~(1u<<b))|(v16<<b);
        if(b==31u){
            if(!mrg){
                u32 _u2=((nw15>>20u)&1u)^1u,_u1=((nw15>>22u)&1u)^1u,_u0=((nw15>>24u)&1u)^1u;
                g_p1_b01=(fam<<4u)|u3|(_u2<<1u)|(_u1<<2u)|(_u0<<3u);
                g_leaf_w15=nw15;g_leaf_w16=nw16;g_p1_cur_shi=shi;
                eq17_leaf_v13();
                continue;
            }
            u32 w16_0=((nw16>>21u)&1u)^1u^fam,u1v=((nw15>>22u)&1u)^1u,w15_12=((nw15>>23u)&1u)^1u^fam;
            u32 u0v=((nw15>>24u)&1u)^1u,w15_10=((nw15>>25u)&1u)^1u^fam,w16_10=((nw16>>31u)&1u)^u0v;
            if(((nw15>>12u)&1u)!=w15_12||((nw15>>13u)&1u)!=w15_12)continue;
            if((w15_12^((nw15>>21u)&1u)^u1v^fam^1u)!=u0v)continue;
            if((((nw15>>27u)&1u)^w15_10)!=((nw15>>31u)&1u))continue;
            if(((nw16>>13u)&1u)!=(((nw16>>28u)&1u)^fam))continue;
            if(((nw16>>14u)&1u)!=(w16_10^fam^1u)||((nw16>>12u)&1u)!=(((nw16>>16u)&1u)^fam))continue;
            if((w15_12^fam)==0u&&((nw15>>27u)&1u)!=((((nw15>>17u)&1u)^w15_10)^u0v^u3^fam))continue;
            u32 f15m=(1u<<4u)|(1u<<5u)|(1u<<7u)|(1u<<8u)|(1u<<9u)|(1u<<10u)|(1u<<11u);
            u32 f15v=(fam<<4u)|((u1v^1u)<<5u)|(fam<<7u)|((fam^1u)<<8u)|(fam<<9u)|(w15_10<<10u)|(fam<<11u);
            u32 f16m=(1u<<0u)|(1u<<4u)|(1u<<6u)|(1u<<8u)|(1u<<10u);
            u32 f16v=(w16_0<<0u)|((w16_0^u3^fam)<<4u)|((((nw16>>23u)^((nw15>>20u)^1u))&1u)<<6u)|((((nw16>>29u)^u1v^1u)&1u)<<8u)|(w16_10<<10u);
            s32_rec_b0_11(0u,P1_CS_INIT_V3,0u,0u,g_p1_o.EL11_cR,g_p1_o.rhs15,f15m,f15v,f16m,f16v,tgt_cs,nw15&0xFFFFF000u,nw16&0xFFFFF000u,shi,fam,u3);
            continue;
        }
        if(allow==0xFu||allow==0x5u||allow==0xAu){if(v16)r42_v5c_ring64x64_tick(&g_p1_rlo_ahi,&g_p1_rhi_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);else r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);}
        else r42_v5c_ring64x64_tick(&g_p1_rlo_aexg,&g_p1_rhi_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);
        u16 nm=mask,nm2=mask2;u32 nb13=b13m,nmu0=mu0,nel=el,nrh=rh;
        if(b==12u){nm=(u16)((nm&~0x3C00u)|((1u<<v15)<<10u)|((1u<<v16)<<12u));nb13=(1u<<(v15^fam));}
        else if(b==13u){nm=(u16)((nm&~0xC00u)|((1u<<v15)<<10u));nm2=(u16)((nm2&~0xC0u)|((1u<<v16)<<6u));}
        else if(b==14u)nm=(u16)((nm&~0x300u)|((1u<<(v16^fam^1u))<<8u));
        else if(b==15u){s32_tail_12(16u,ncs,nm,nm2,mrg,nw15,nw16,nel,nrh,0u,nb13,nmu0,tgt_cs);s32_tail_12(16u,ncs,nm,nm2,mrg,nw15,nw16,nel,nrh,1u,nb13,nmu0,tgt_cs);continue;}
        else if(b==16u){nm=(u16)((nm&~0x3000u)|((1u<<(v16^fam))<<12u));nm2=(u16)((nm2&~0xFu)|((1u<<v15)<<0u)|((1u<<v16)<<2u));}
        else if(b==17u)nm2=(u16)((nm2&~0x30u)|((1u<<v15)<<4u));
        else if(b==18u){r42_v5c_ring64x64_tick(&g_p1_rlo_b19,&g_p1_rhi_b19,&g_p1_hc_b19,P1_SUB_CAP_B19);if(u3){nel-=(1u<<19u);nrh-=(1u<<19u);}}
        else if(b==20u){r42_v5c_ring64x64_tick(&g_p1_rlo_b20,&g_p1_rhi_b20,&g_p1_hc_b20,P1_SUB_CAP_B20);if(!v15){nel-=(1u<<21u);nrh-=(1u<<21u);}}
        else if(b==21u){nm=(u16)((nm&~3u)|(1u<<(v16^1u^fam)));u32 w21=v15;nmu0=0u;for(u32 a=0u;a<2u;a++)if((m15_12>>a)&1u)for(u32 c=0u;c<2u;c++)if((mu1>>c)&1u)nmu0|=1u<<(a^w21^c^fam^1u);}
        else if(b==22u){r42_v5c_ring64x64_tick(&g_p1_rlo_b23,&g_p1_rhi_b23,&g_p1_hc_b23,P1_SUB_CAP_B23);u32 u1v=v15^1u,w21=(nw15>>21u)&1u;nmu0=0u;for(u32 a=0u;a<2u;a++)if((m15_12>>a)&1u)nmu0|=1u<<(a^w21^u1v^fam^1u);s32_tail_12(23u,ncs,(u16)((nm&~0xCu)|((1u<<u1v)<<2u)),nm2,mrg,nw15,nw16,nel-(u1v?(1u<<23u):0u),nrh-(u1v?(1u<<23u):0u),shi,nb13,nmu0,tgt_cs);continue;}
        else if(b==23u){u32 w15_12=v15^1u^fam,u1v=(mu1&2u)?1u:0u,w21=(nw15>>21u)&1u,p20=((nw15>>20u)&1u)^1u;nm=(u16)((nm&~0x0C30u)|((1u<<w15_12)<<10u)|((1u<<(v16^p20))<<4u));nb13=1u<<(w15_12^fam);nmu0=1u<<(w15_12^w21^u1v^fam^1u);}
        else if(b==24u){r42_v5c_ring64x64_tick(&g_p1_rlo_b24,&g_p1_rhi_b24,&g_p1_hc_b24,P1_SUB_CAP_B24);u32 u0v=v15^1u;if(!((nmu0>>u0v)&1u))continue;nmu0=1u<<u0v;s32_tail_12(25u,ncs,nm,nm2,mrg,nw15,nw16,nel-(u0v?(1u<<25u):0u),nrh-(u0v?(1u<<25u):0u),shi,nb13,nmu0,tgt_cs);continue;}
        else if(b==25u)nm=(u16)((nm&~0xC000u)|((1u<<(v15^1u^fam))<<14u));
        else if(b==26u){u32 p234=(((nw16>>23u)^(nw16>>24u))&1u)^1u;nm2=(u16)((nm2&~0xCu)|((1u<<(v16^p234))<<2u));}
        else if(b==27u){s32_tail_12(28u,ncs,nm,nm2,mrg,nw15,nw16,nel,nrh,0u,nb13,nmu0,tgt_cs);if(shi==1u){s32_tail_12(28u,ncs,nm,nm2,mrg,nw15,nw16,nel,nrh+0x10000000u,2u,nb13,nmu0,tgt_cs);}continue;}
        else if(b==28u)nm2=(u16)((nm2&~0xC0u)|((1u<<(v16^fam))<<6u));
        else if(b==29u){u32 u1v=(mu1&2u)?1u:0u;nm=(u16)((nm&~0xC0u)|((1u<<(v16^u1v^1u))<<6u));}
        s32_tail_12(b+1u,ncs,nm,nm2,mrg,nw15,nw16,nel,nrh,shi,nb13,nmu0,tgt_cs);
    }
}
LOCAL_NOINLINE void s32_exp(u32 b, u32 cs, u16 mk, u8 mrg, s32_lay_t *outL, u32 next_b, u32 out_li) {
    if(!g_p1_dfs_go)return;
    u32 fam=g_s32_fam;
    u32 allow=(b==5u||b==6u||b==10u)?0xFu:((b==8u)?((1u<<(fam^1u))|(1u<<((fam^1u)|2u))):((1u<<fam)|(1u<<(fam|2u))));
    if(allow==0xFu)r42_v5c_ring64x64_tick(&g_p1_rlo_q,&g_p1_rhi_q,&g_p1_hc_q,P1_SUB_CAP_Q);
    else r42_v5c_ring64x64_tick(&g_p1_rlo_p16,&g_p1_rhi_p16,&g_p1_hc_p16,P1_SUB_CAP_P16);
    for(u32 k=0u;k<4u;k++)if((allow>>k)&1u){
        u32 v15=k&1u,v16=(k>>1u)&1u,bok=0u,ncs=0u;
        s32_step_base(b,cs,g_s32_elf,g_s32_rhf,v15,v16,&bok,&ncs);
        if(!bok)continue;
        if(v16)r42_v5c_ring64x64_tick(&g_p1_rlo_ahi,&g_p1_rhi_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);
        else r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);
        u16 nm=mk;
        if(b==5u)nm=(u16)((nm&~0xCu)|((1u<<(v15^1u))<<2u));
        else if(b==6u)nm=(u16)((nm&~0x30u)|((1u<<v16)<<4u));
        else if(b==8u)nm=(u16)((nm&~0xC0u)|((1u<<v16)<<6u));
        else if(b==10u)nm=(u16)((nm&~0xC300u)|((1u<<v16)<<8u)|((1u<<v15)<<14u));
        if(b+1u==next_b){
            if(outL!=((s32_lay_t*)0)){
                if(s32_ins(outL,out_li,(u16)ncs,nm,mrg))s32_mark_ne(out_li);
                else if(next_b==12u)s32_tail_12(12u,ncs,nm,0u,mrg,0u,0u,g_s32_elf,g_s32_rhf,0u,3u,3u,ncs);
                else s32_exp(next_b,ncs,nm,mrg,(s32_lay_t*)0,12u,0u);
            }else{
                s32_tail_12(12u,ncs,nm,0u,mrg,0u,0u,g_s32_elf,g_s32_rhf,0u,3u,3u,ncs);
            }
        }else s32_exp(b+1u,ncs,nm,mrg,outL,next_b,out_li);
    }
}
LOCAL_NOINLINE void s32_run_b0_4(u32 b, u32 cs, u16 mk) {
    if(!g_p1_dfs_go)return;
    r42_v5c_ring64x64_tick(&g_p1_rlo_q,&g_p1_rhi_q,&g_p1_hc_q,P1_SUB_CAP_Q);
    for(u32 k=0u;k<4u;k++){
        u32 v15=k&1u,v16=(k>>1u)&1u,bok=0u,ncs=0u;
        s32_step_base(b,cs,g_p1_o.EL11_cR,g_p1_o.rhs15,v15,v16,&bok,&ncs);
        if(!bok)continue;
        if(v16)r42_v5c_ring64x64_tick(&g_p1_rlo_ahi,&g_p1_rhi_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);
        else r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);
        if(b==4u){
            u32 fam=v15;
            if(fam==g_s32_fam){
                for(u32 w0=0u;w0<2u;w0++)if(((mk>>w0)&1u)&&((w0^v16^fam)==g_s32_u3)){
                    u16 nm=(u16)(1u<<w0);
                    g_s32_ne0=1u;
                    if(!s32_ins(&g_s32_l5,0u,(u16)ncs,nm,0u))s32_exp(5u,ncs,nm,0u,(s32_lay_t*)0,12u,0u);
                }
            }
        }else s32_run_b0_4(b+1u,ncs,(b==0u)?(u16)(1u<<v16):mk);
    }
}
#define _SE1(L,I,B,NB,OUT,OI) if((L).s##I.valid){u16 _cs=s32_reconstruct_cs(I##u,(L).s##I.tag);s32_exp((B),_cs,(L).s##I.mask,(L).s##I.mrg,(OUT),(NB),(OI));}
#define _S32_FE(L,B,NB,OUT,OI) do{_SE1(L,0,B,NB,OUT,OI)_SE1(L,1,B,NB,OUT,OI)_SE1(L,2,B,NB,OUT,OI)_SE1(L,3,B,NB,OUT,OI)_SE1(L,4,B,NB,OUT,OI)_SE1(L,5,B,NB,OUT,OI)_SE1(L,6,B,NB,OUT,OI)_SE1(L,7,B,NB,OUT,OI)_SE1(L,8,B,NB,OUT,OI)_SE1(L,9,B,NB,OUT,OI)_SE1(L,10,B,NB,OUT,OI)_SE1(L,11,B,NB,OUT,OI)_SE1(L,12,B,NB,OUT,OI)_SE1(L,13,B,NB,OUT,OI)_SE1(L,14,B,NB,OUT,OI)_SE1(L,15,B,NB,OUT,OI)_SE1(L,16,B,NB,OUT,OI)_SE1(L,17,B,NB,OUT,OI)_SE1(L,18,B,NB,OUT,OI)_SE1(L,19,B,NB,OUT,OI)_SE1(L,20,B,NB,OUT,OI)_SE1(L,21,B,NB,OUT,OI)_SE1(L,22,B,NB,OUT,OI)_SE1(L,23,B,NB,OUT,OI)_SE1(L,24,B,NB,OUT,OI)_SE1(L,25,B,NB,OUT,OI)_SE1(L,26,B,NB,OUT,OI)_SE1(L,27,B,NB,OUT,OI)_SE1(L,28,B,NB,OUT,OI)_SE1(L,29,B,NB,OUT,OI)_SE1(L,30,B,NB,OUT,OI)_SE1(L,31,B,NB,OUT,OI)}while(0)
#define _ST1(L,I) if((L).s##I.valid){u16 _cs=s32_reconstruct_cs(I##u,(L).s##I.tag);s32_tail_12(12u,_cs,(L).s##I.mask,0u,(L).s##I.mrg,0u,0u,g_s32_elf,g_s32_rhf,0u,3u,3u,_cs);}
#define _S32_FT(L) do{_ST1(L,0)_ST1(L,1)_ST1(L,2)_ST1(L,3)_ST1(L,4)_ST1(L,5)_ST1(L,6)_ST1(L,7)_ST1(L,8)_ST1(L,9)_ST1(L,10)_ST1(L,11)_ST1(L,12)_ST1(L,13)_ST1(L,14)_ST1(L,15)_ST1(L,16)_ST1(L,17)_ST1(L,18)_ST1(L,19)_ST1(L,20)_ST1(L,21)_ST1(L,22)_ST1(L,23)_ST1(L,24)_ST1(L,25)_ST1(L,26)_ST1(L,27)_ST1(L,28)_ST1(L,29)_ST1(L,30)_ST1(L,31)}while(0)
LOCAL_NOINLINE void dfs_dw7z_05fe_1f38115e_flat(u32 cs0) {
    g_p1_eq17_hit=0u;
    for(u32 aid=0u;aid<4u&&g_p1_dfs_go;aid++){
        g_s32_fam=aid>>1u;g_s32_u3=aid&1u;
        u32 dlf=g_s32_fam?(g_pp_d15_diff>>8u):0u;
        g_s32_elf=(g_p1_o.EL11_cR&0xFFu)|(((g_p1_o.EL11_cR>>8u)-dlf)<<8u);
        g_s32_rhf=(g_p1_o.rhs15&0xFFu)|(((g_p1_o.rhs15>>8u)-dlf)<<8u);
        g_s32_ne0=g_s32_ne1=g_s32_ne2=g_s32_ne3=g_s32_ne4=0u;
        s32_clear(&g_s32_l5);s32_clear(&g_s32_l6);s32_clear(&g_s32_l8);s32_clear(&g_s32_l10);s32_clear(&g_s32_l12);
        s32_run_b0_4(0u,cs0,0u);
        if(g_s32_ne0){r42_v5c_ring64x64_tick(&g_p1_rlo_b4,&g_p1_rhi_b4,&g_p1_hc_b4,P1_SUB_CAP_B4);if(g_s32_fam)r42_v5c_ring64x64_tick(&g_p1_rlo_b4f1,&g_p1_rhi_b4f1,&g_p1_hc_b4f1,P1_SUB_CAP_B4F1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);r42_v5c_ring64x64_tick(&g_p1_rlo_moc0,&g_p1_rhi_moc0,&g_p1_hc_moc0,P1_SUB_CAP_MOC0);_S32_FE(g_s32_l5,5u,6u,&g_s32_l6,1u);}
        if(g_s32_ne1){r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);r42_v5c_ring64x64_tick(&g_p1_rlo_moc1,&g_p1_rhi_moc1,&g_p1_hc_moc1,P1_SUB_CAP_MOC1);_S32_FE(g_s32_l6,6u,8u,&g_s32_l8,2u);}
        if(g_s32_ne2){r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);r42_v5c_ring64x64_tick(&g_p1_rlo_moc2,&g_p1_rhi_moc2,&g_p1_hc_moc2,P1_SUB_CAP_MOC2);_S32_FE(g_s32_l8,8u,10u,&g_s32_l10,3u);}
        if(g_s32_ne3){r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);r42_v5c_ring64x64_tick(&g_p1_rlo_moc3,&g_p1_rhi_moc3,&g_p1_hc_moc3,P1_SUB_CAP_MOC3);_S32_FE(g_s32_l10,10u,12u,&g_s32_l12,4u);}
        if(g_s32_ne4){r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);r42_v5c_ring64x64_tick(&g_p1_rlo_moc4,&g_p1_rhi_moc4,&g_p1_hc_moc4,P1_SUB_CAP_MOC4);_S32_FT(g_s32_l12);}
    }
}
#undef _S32_FE
#undef _S32_FT

#endif
ALWAYS_INLINE void bool_eval_outer_r42(void){u32 A18=g_pp_A_top,E18=g_pp_E_top;u32 KW18L=g_pp_KW_topL,KW18R=g_pp_KW_topR,KW17L=g_pp_KW_m1L,KW17R=g_pp_KW_m1R;u32 K16R=g_pp_K_m2R,K15R=g_pp_KW_m3R,DW6P14=g_pp_DW_FP;
u32 S0_MA19=g_pp_S0_MA19,S0_DK=g_pp_S0_DK,S1_ME20=g_pp_S1_ME20,S1_ME19=g_pp_S1_ME19;u32 _a17_r=g_in_A17|RING_APM|CG25_C0V;
u32 _el17_r=g_in_gb|(CORE_E1_20|CG25_C2V),_er17_r=g_in_gb|(CORE_E2_20|CG25_C2V);
#if R42_V7_CFG == 1u
_a17_r|=0x00020000u;_el17_r|=0x00020000u;_er17_r|=0x00020000u;
#elif R42_V7_CFG == 2u
_a17_r=(_a17_r&~0x00420100u)|0x00020100u;_el17_r=(_el17_r&~0x08420100u)|0x00020100u;_er17_r=(_er17_r&~0x08420100u)|0x00020100u;
#elif R42_V7_CFG == 3u
_a17_r=(_a17_r&~0x00428100u)|0x00020100u;_el17_r=(_el17_r&~0x08420100u)|0x00020100u;_er17_r=(_er17_r&~0x08420100u)|0x00020100u;
#elif R42_V7_CFG == 4u
_a17_r=(_a17_r&~0x00428120u)|0x00000020u;_el17_r=(_el17_r&~0x08420000u);_er17_r=(_er17_r&~0x08420000u);
#endif
u32 A17=_a17_r;u32 AL16=g_in_db|CORE_A1_19,AR16=g_in_db|CORE_A2_19;u32 EL17=_el17_r,ER17=_er17_r;u32 EL16=g_in_hb|CORE_E1_19,ER16=g_in_hb;u32 ER15=g_in_ER15|CG25_C4V,EL15=bool_el15_from_er15(ER15);u32 AL15=g_in_AL15,AR15=AL15^B31_DK;u32 a18s=A18-bool_S0_64(A17);u32 xL16_15=AL16^AL15,xR16_15=xL16_15^(CORE_M_A19^B31_DK);
u32 x17_16L=A17^AL16,x17_16R=x17_16L^CORE_M_A19;u32 T1_18_L=a18s-((x17_16L&xL16_15)^AL16);u32 T1_18_R=a18s-((x17_16R&xR16_15)^AR16);u32 AL14=E18-T1_18_L,AR14=E18-T1_18_R;u32 s1e17L=bool_S1_64(EL17),s1e17R=s1e17L^S1_ME20;u32 e16_15L=EL16^EL15,e16_15R=e16_15L^(CORE_M_E19^g_pp_de15_xor);u32 EL14=T1_18_L-s1e17L-(EL15^(EL17&e16_15L))-KW18L;u32 ER14=T1_18_R-s1e17R-(ER15^(ER17&e16_15R))-KW18R;u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;u32 s0a16L=bool_S0_64(AL16),s0a16R=s0a16L^S0_MA19;
u32 T1_17_L=A17-(s0a16L+((xL16_15&xL15_14)^AL15));u32 T1_17_R=A17-(s0a16R+((xR16_15&xR15_14)^AR15));u32 AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;u32 s1e16L=bool_S1_64(EL16),s1e16R=s1e16L^S1_ME19;u32 EL13=T1_17_L-s1e16L-CH(EL16,EL15,EL14)-KW17L;u32 ER13=T1_17_R-s1e16R-CH(ER16,ER15,ER14)-KW17R;u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;u32 s0a15L=bool_S0_64(AL15),s0a15R=s0a15L^S0_DK;u32 T1_16_L=AL16-(s0a15L+((xL15_14&xL14_13)^AL14));u32 T1_16_R=AR16-(s0a15R+((xR15_14&xR14_13)^AR14));
u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;u32 T1_15_L=AL15-(bool_S0_64(AL14)+((xL14_13&xL13_12)^AL13));u32 T1_15_R=AR15-(bool_S0_64(AR14)+((xR14_13&xR13_12)^AR13));u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12));u32 T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));u32 AL10=EL14-T1_14_L,AR10=ER14-T1_14_R;
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;u32 T1_13_L=AL13-(bool_S0_64(AL12)+((xL12_11&xL11_10)^AL11));u32 T1_13_R=AR13-(bool_S0_64(AR12)+((xR12_11&xR11_10)^AR11));u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;u32 xL10_9=AL10^AL9,xR10_9=AR10^AR9;u32 T1_12_L=AL12-(bool_S0_64(AL11)+((xL11_10&xL10_9)^AL10));u32 T1_12_R=AR12-(bool_S0_64(AR11)+((xR11_10&xR10_9)^AR10));u32 s1_er15=bool_S1_64(ER15);u32 cEL12=T1_16_L-SHA256_K_16-bool_s1_el15_from_er15(s1_er15)-CH(EL15,EL14,EL13);
u32 cER12=T1_16_R-K16R-s1_er15-CH(ER15,ER14,ER13);u32 T1_10_Lb=AL10-bool_S0_64(AL9),T1_10_Rb=AR10-bool_S0_64(AR9);u32 CE10_Lb_nk=T1_14_L-bool_S1_64(EL13);u32 CE10_Rb_nk=T1_14_R-bool_S1_64(ER13);g_out_AL10=AL10;g_out_AR10=AR10;g_out_T1_14_L=T1_14_L;g_out_T1_14_R=T1_14_R;g_out_T1_13_L=T1_13_L;g_out_T1_13_R=T1_13_R;g_out_T1_10_Lb=T1_10_Lb;g_out_T1_10_Rb=T1_10_Rb;g_out_CE10_Lb=CE10_Lb_nk-SHA256_K_14;g_out_CE10_Rb=CE10_Rb_nk-SHA256_K_14;
g_p1_o.cEL12=cEL12;g_p1_o.cER12=cER12;g_p1_o.cAL8=cEL12-T1_12_L;g_p1_o.cAR8=cER12-T1_12_R;g_p1_o.EL11_cL=T1_15_L-SHA256_K_15-bool_S1_64(EL14)-(EL14&EL13);g_p1_o.EL11_cR=T1_15_R-K15R-bool_S1_64(ER14)-(ER14&ER13);g_p1_o.ne14L=~EL14;g_p1_o.ne14R=~ER14;g_p1_o.bA7L=bool_S0_64(AL10)+(AL10&AL9)-AL11;g_p1_o.bA7R=bool_S0_64(AR10)+(AR10&AR9)-AR11;g_p1_o.a109xL=xL10_9;g_p1_o.a109xR=xR10_9;g_p1_o.AL9=AL9;g_p1_o.AR9=AR9;g_p1_o.EL13=EL13;g_p1_o.ER13=ER13;
u32 _rh0=DW6P14-(CE10_Rb_nk-CE10_Lb_nk)+(T1_10_Rb-T1_10_Lb);g_p1_o.rhs15=_rh0;g_p1_o.rinv=(AR9-AL9)-(T1_13_R-T1_13_L);}
#define R42_V9_HAS_KREY 1
/* === Kreyvium-128b outer PRG (verbatim R=40 v5.1 H1-kreyvium-b0-uniform, 2,048 g/o XAG!) === */
typedef struct{u32 a0,a1,a2,b0,b1,b2,c0,c1,c2,c3,k0,k1,k2,k3,v0,v1,v2,v3;}krey32_t;
ALWAYS_INLINE u32 bitrev32_c(u32 x){
x=((x&0x55555555u)<<1u)|((x>>1u)&0x55555555u);x=((x&0x33333333u)<<2u)|((x>>2u)&0x33333333u);x=((x&0x0F0F0F0Fu)<<4u)|((x>>4u)&0x0F0F0F0Fu);x=((x&0x00FF00FFu)<<8u)|((x>>8u)&0x00FF00FFu);
return(x<<16u)|(x>>16u);}
ALWAYS_INLINE u32 krey32_step(krey32_t *s){
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);
u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);
u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);
u32 kw=s->k0,vw=s->v0,t1=a65^a92,t2=b68^b83,t3=c65^c110^kw,z=t1^t2^t3;
u32 n1=t1^(a90&a91)^b77^vw,n2=t2^(b81&b82)^c86,n3=t3^(c108&c109)^a68;
s->a2=s->a1;s->a1=s->a0;s->a0=n3;s->b2=s->b1;s->b1=s->b0;s->b0=n1;s->c3=s->c2;s->c2=s->c1;s->c1=s->c0;s->c0=n2;
u32 tk=s->k0;s->k0=s->k1;s->k1=s->k2;s->k2=s->k3;s->k3=tk;u32 tv=s->v0;s->v0=s->v1;s->v1=s->v2;s->v2=s->v3;s->v3=tv;return z;}
LOCAL_NOINLINE krey32_t krey32_init_val(u32 kw0,u32 kw1,u32 kw2,u32 kw3,u32 vw0,u32 vw1,u32 vw2,u32 vw3){
krey32_t s;u32 rk0=bitrev32_c(kw0),rk1=bitrev32_c(kw1),rk2=bitrev32_c(kw2);u32 rv0=bitrev32_c(vw0),rv1=bitrev32_c(vw1),rv2=bitrev32_c(vw2),rv3=bitrev32_c(vw3);
s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;s.c0=(rv2<<20u)|(rv3>>12u);s.c1=(rv3<<20u)|0x000FFFFFu;s.c2=0xFFFFFFFFu;s.c3=0xFFFC0000u;
s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;for(u32 r=0u;r<36u;r++)(void)krey32_step(&s);return s;}
LOCAL_NOINLINE void phase1_eval_outer(void){g_p1_b01=0u;bool_eval_outer_r42();dfs_dw7z_05fe_1f38115e_flat(P1_CS_INIT_V3);}
#define P1_SUB_STOP() (!g_p1_dfs_go || g_p1_hc_b16 >= P1_SUB_CAP_B16 || g_p1_hc_eq17 >= P1_SUB_CAP_EQ17 || g_p1_n_f14 >= P1_CAP_F14 || g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){g_p1_dfs_go=1u;g_p1_rlo_b16=1ULL;g_p1_rhi_b16=1ULL;g_p1_hc_b16=0u;g_p1_rlo_q=g_p1_rlo_p15=g_p1_rlo_p16=g_p1_rlo_ex1=g_p1_rlo_ahi=g_p1_rlo_aexg=g_p1_rlo_alo=g_p1_rlo_b4=g_p1_rlo_b19=g_p1_rlo_b20=g_p1_rlo_b23=g_p1_rlo_b24=g_p1_rlo_eq17=g_p1_rlo_d3s=g_p1_rlo_s2=g_p1_rlo_s3=g_p1_rlo_s4=1ULL;g_p1_rhi_q=g_p1_rhi_p15=g_p1_rhi_p16=g_p1_rhi_ex1=g_p1_rhi_ahi=g_p1_rhi_aexg=g_p1_rhi_alo=g_p1_rhi_b4=g_p1_rhi_b19=g_p1_rhi_b20=g_p1_rhi_b23=g_p1_rhi_b24=g_p1_rhi_eq17=g_p1_rhi_d3s=g_p1_rhi_s2=g_p1_rhi_s3=g_p1_rhi_s4=1ULL;g_p1_hc_q=g_p1_hc_p15=g_p1_hc_p16=g_p1_hc_ex1=g_p1_hc_ahi=g_p1_hc_aexg=g_p1_hc_alo=g_p1_hc_b4=g_p1_hc_b19=g_p1_hc_b20=g_p1_hc_b23=g_p1_hc_b24=g_p1_hc_eq17=g_p1_hc_d3s=g_p1_hc_s2=g_p1_hc_s3=g_p1_hc_s4=0u;g_p1_rlo_mh0=g_p1_rlo_mi0=g_p1_rlo_mo0=g_p1_rlo_moc0=g_p1_rlo_mh1=g_p1_rlo_mi1=g_p1_rlo_mo1=g_p1_rlo_moc1=g_p1_rlo_mh2=g_p1_rlo_mi2=g_p1_rlo_mo2=g_p1_rlo_moc2=g_p1_rlo_mh3=g_p1_rlo_mi3=g_p1_rlo_mo3=g_p1_rlo_moc3=g_p1_rlo_mh4=g_p1_rlo_mi4=g_p1_rlo_mo4=g_p1_rlo_moc4=g_p1_rlo_rq=g_p1_rlo_rp15=g_p1_rlo_rp16=g_p1_rlo_rex1=g_p1_rlo_ralo=g_p1_rlo_rahi=g_p1_rlo_raex=g_p1_rlo_rcmp14=g_p1_rlo_b4f1=1ULL;g_p1_rhi_mh0=g_p1_rhi_mi0=g_p1_rhi_mo0=g_p1_rhi_moc0=g_p1_rhi_mh1=g_p1_rhi_mi1=g_p1_rhi_mo1=g_p1_rhi_moc1=g_p1_rhi_mh2=g_p1_rhi_mi2=g_p1_rhi_mo2=g_p1_rhi_moc2=g_p1_rhi_mh3=g_p1_rhi_mi3=g_p1_rhi_mo3=g_p1_rhi_moc3=g_p1_rhi_mh4=g_p1_rhi_mi4=g_p1_rhi_mo4=g_p1_rhi_moc4=g_p1_rhi_rq=g_p1_rhi_rp15=g_p1_rhi_rp16=g_p1_rhi_rex1=g_p1_rhi_ralo=g_p1_rhi_rahi=g_p1_rhi_raex=g_p1_rhi_rcmp14=g_p1_rhi_b4f1=1ULL;g_p1_hc_mh0=g_p1_hc_mi0=g_p1_hc_mo0=g_p1_hc_moc0=g_p1_hc_mh1=g_p1_hc_mi1=g_p1_hc_mo1=g_p1_hc_moc1=g_p1_hc_mh2=g_p1_hc_mi2=g_p1_hc_mo2=g_p1_hc_moc2=g_p1_hc_mh3=g_p1_hc_mi3=g_p1_hc_mo3=g_p1_hc_moc3=g_p1_hc_mh4=g_p1_hc_mi4=g_p1_hc_mo4=g_p1_hc_moc4=g_p1_hc_rq=g_p1_hc_rp15=g_p1_hc_rp16=g_p1_hc_rex1=g_p1_hc_ralo=g_p1_hc_rahi=g_p1_hc_raex=g_p1_hc_rcmp14=g_p1_hc_b4f1=0u;
turboshake128_block_1344();krey32_t _kr=krey32_init_val((u32)g_ts_0,(u32)(g_ts_0>>32u),(u32)g_ts_1,(u32)(g_ts_1>>32u),(u32)g_ts_2,(u32)(g_ts_2>>32u),(u32)g_ts_3,(u32)(g_ts_3>>32u));for(u64 _oi=0ULL;_oi<P1_SUB_BLKS*10ULL;_oi++){if(P1_SUB_STOP())break;u32 _z0=krey32_step(&_kr),_z1=krey32_step(&_kr),_z2=krey32_step(&_kr),_z3=krey32_step(&_kr);g_ts_0=(u64)_z0|((u64)_z1<<32u);g_ts_1=(u64)_z2|((u64)_z3<<32u);bool_unpack_r42_outer_0();phase1_eval_outer();}}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){g_p1_n_f14=0ULL;g_p1_win_done=0u;g_ncores=0u;g_v7_nsib=0u;g_v7_has_d7_0=0u;g_v9_win_ci=0xFFFFFFFFu;g_win_rch_hi=0ULL;g_win_rch_lo=0ULL;g_win_n_eq13_try_hi=0ULL;g_win_n_eq13_try_lo=0ULL;g_win_n_eq13=0ULL;g_win_f13_it_hi=0ULL;g_win_f13_it_lo=0ULL;g_win_f13_vis_hi=0ULL;g_win_f13_vis_lo=0ULL;g_win_f12_it=0ULL;g_win_f12_vis=0ULL;g_win_n_eq12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r8=0ULL;g_win_n_f7=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){
if(g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)break;
phase1_run_subwindow();}return g_p1_win_done;}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
if(phase1_run_window()||g_ncores>0u)break;
lo++;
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
LOCAL_NOINLINE u32 confirm_full_r42(blk16_t b0,state8_t cv1,blk16_t ml,u32 w16_core){
if(g_macro_n_w16>=R42_CAP_W16_MACRO)return 0u;
g_macro_n_w16++;
u32 s6_0=g_c_S6_0,s6_1=g_c_S6_1,s6_2=g_c_S6_2,s6_3=g_c_S6_3;
u32 s6_4=g_c_S6_4,s6_5=g_c_S6_5,s6_6=g_c_S6_6,s6_7=g_c_S6_7;
u32 a9=s6_0,a8=s6_1,a7=s6_2,a6=s6_3;
u32 a5=s6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=s6_5-a8+S0(a7)+MAJ(a7,a6,a5);
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
_RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
blk16_t mr;mr.w[0]=ml.w[0];mr.w[1]=ml.w[1];mr.w[2]=ml.w[2];mr.w[3]=ml.w[3];mr.w[4]=ml.w[4];mr.w[5]=ml.w[5];
u32 d_w6=s6_7+CH(s6_4,s6_5,s6_6)-sh-CH(s6_4,s6_5,sg),d_w7=s6_6-sg;
u32 w6p=g_c_WL_6+d_w6,w7p=g_c_WL_7+d_w7;
u32 _bi_c=g_c_B01,_fm_c=(_bi_c>>4u)&1u;
u32 d15_c=(_fm_c?g_pp_d15_b1:g_pp_d15_b0)+(((_bi_c>>3u)&1u)<<25u)+(((_bi_c>>2u)&1u)<<23u)+(((_bi_c>>1u)&1u)<<21u)+((_bi_c&1u)<<19u);
u32 d7_c=g_c_D7,sh_c=g_c_SH,d6_c=g_c_D6;
if((d7_c==4u&&(w7p&4u)!=0u)||(d7_c==0xFFFFFFFCu&&(w7p&4u)!=4u))return 0u;
if(ds0_add(w7p,d7_c)!=sh_c)return 0u;
if(ds0_add(w6p,d6_c)!=R42_NEG_DW14)return 0u;
ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p+d7_c;
ml.w[8]=g_c_WL_8;mr.w[8]=g_c_WR_8;ml.w[9]=g_c_WL_9;mr.w[9]=g_c_WR_9;
ml.w[10]=g_c_WL_10;mr.w[10]=g_c_WR_10;
u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);
ml.w[11]=g_c_WL_11;mr.w[11]=ml.w[11]+dw11_k;
ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12]+g_c_D12;
u32 d13_id=g_c_D13_ID,d13_v=(d13_id==0u)?g_pp_d13[0]:((d13_id==1u)?g_pp_d13[1]:((d13_id==2u)?g_pp_d13[2]:g_pp_d13[3]));
ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13]+d13_v;
ml.w[14]=g_c_WL_14;mr.w[14]=ml.w[14]+R42_DW14;
ml.w[15]=g_c_WL_15;mr.w[15]=ml.w[15]+d15_c;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];u32 dw17_k=w17^g_c_W17_REF;
if((dw17_k&~R42_K6_SUP)!=0u)return 0u;
u32 b23=(dw17_k>>23u)&1u,b4=(dw17_k>>4u)&1u,b30=(dw17_k>>30u)&1u,b21=(dw17_k>>21u)&1u,b2=(dw17_k>>2u)&1u;
if(((b23^b4)|(b30^b21)|(b30^b2))!=0u)return 0u;
u32 dw17_a=w17-g_c_W17_REF;
u32 a17_v=g_c_L17_0+dw17_a,e17_v=g_c_L17_4+dw17_a;
u32 t1_18v=g_c_L17_7+S1(e17_v)+CH(e17_v,g_c_L17_5,g_c_L17_6)+SHA256_K_18;
u32 t2_18v=S0(a17_v)+MAJ(a17_v,g_c_L17_1,g_c_L17_2);
u32 ca_v=t1_18v+t2_18v,ce_v=g_c_L17_3+t1_18v;
if(g_c_CI!=0u||R42_V7_CFG==4u){
if((a17_v&CORE_XA)!=RING_APM||(e17_v&CORE_M_E20)!=CORE_E1_20)return 0u;
u32 e17R_v=e17_v^CORE_M_E20,ar16_v=g_c_L17_1^CORE_M_A19,ar15_v=g_c_L17_2^B31_DK,er16_v=g_c_L17_5^CORE_M_E19,er15_v=g_c_L17_6^g_pp_de15_xor;
u32 t1_18R=(g_c_L17_7-CORE_DE18)+S1(e17R_v)+CH(e17R_v,er16_v,er15_v)+SHA256_K_18+B31_DK;
u32 t2_18R=S0(a17_v)+MAJ(a17_v,ar16_v,ar15_v);
u32 caR_v=t1_18R+t2_18R,ceR_v=(g_c_L17_3^B31_DK)+t1_18R;
if(caR_v!=ca_v||ceR_v!=ce_v)return 0u;}
u32 w18=s1(w16_core)+ml.w[11]+s0(ml.w[3])+ml.w[2];
if(ds0_add(w18,B31_DK)!=(0u-R42_DW17)||ds1_add(w18,B31_DK)!=(0u-d13_v))return 0u;
if(((ca_v+w18)&CORE_XA)!=RING_APM||((ce_v+w18)&CORE_ME4_2Q)!=CORE_VE4_2Q)return 0u;
if(g_macro_n_g1>=R42_CAP_G1_MACRO)return 0u;
g_macro_n_g1++;
state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);
u32 diff=0u,neq_m=0u;
diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
neq_m=(ml.w[6]^mr.w[6])|(ml.w[7]^mr.w[7])|(ml.w[8]^mr.w[8])|(ml.w[9]^mr.w[9])|(ml.w[10]^mr.w[10])|(ml.w[11]^mr.w[11])|(ml.w[12]^mr.w[12])|(ml.w[13]^mr.w[13])|(ml.w[14]^mr.w[14])|(ml.w[15]^mr.w[15]);
if(diff!=0u||neq_m==0u)return 0u;
store_u32_be(&g_r42_out_m0[0u],b0.w[0]);store_u32_be(&g_r42_out_m1[0u],b0.w[0]);store_u32_be(&g_r42_out_m0[64u],ml.w[0]);store_u32_be(&g_r42_out_m1[64u],mr.w[0]);
store_u32_be(&g_r42_out_m0[4u],b0.w[1]);store_u32_be(&g_r42_out_m1[4u],b0.w[1]);store_u32_be(&g_r42_out_m0[68u],ml.w[1]);store_u32_be(&g_r42_out_m1[68u],mr.w[1]);
store_u32_be(&g_r42_out_m0[8u],b0.w[2]);store_u32_be(&g_r42_out_m1[8u],b0.w[2]);store_u32_be(&g_r42_out_m0[72u],ml.w[2]);store_u32_be(&g_r42_out_m1[72u],mr.w[2]);
store_u32_be(&g_r42_out_m0[12u],b0.w[3]);store_u32_be(&g_r42_out_m1[12u],b0.w[3]);store_u32_be(&g_r42_out_m0[76u],ml.w[3]);store_u32_be(&g_r42_out_m1[76u],mr.w[3]);
store_u32_be(&g_r42_out_m0[16u],b0.w[4]);store_u32_be(&g_r42_out_m1[16u],b0.w[4]);store_u32_be(&g_r42_out_m0[80u],ml.w[4]);store_u32_be(&g_r42_out_m1[80u],mr.w[4]);
store_u32_be(&g_r42_out_m0[20u],b0.w[5]);store_u32_be(&g_r42_out_m1[20u],b0.w[5]);store_u32_be(&g_r42_out_m0[84u],ml.w[5]);store_u32_be(&g_r42_out_m1[84u],mr.w[5]);
store_u32_be(&g_r42_out_m0[24u],b0.w[6]);store_u32_be(&g_r42_out_m1[24u],b0.w[6]);store_u32_be(&g_r42_out_m0[88u],ml.w[6]);store_u32_be(&g_r42_out_m1[88u],mr.w[6]);
store_u32_be(&g_r42_out_m0[28u],b0.w[7]);store_u32_be(&g_r42_out_m1[28u],b0.w[7]);store_u32_be(&g_r42_out_m0[92u],ml.w[7]);store_u32_be(&g_r42_out_m1[92u],mr.w[7]);
store_u32_be(&g_r42_out_m0[32u],b0.w[8]);store_u32_be(&g_r42_out_m1[32u],b0.w[8]);store_u32_be(&g_r42_out_m0[96u],ml.w[8]);store_u32_be(&g_r42_out_m1[96u],mr.w[8]);
store_u32_be(&g_r42_out_m0[36u],b0.w[9]);store_u32_be(&g_r42_out_m1[36u],b0.w[9]);store_u32_be(&g_r42_out_m0[100u],ml.w[9]);store_u32_be(&g_r42_out_m1[100u],mr.w[9]);
store_u32_be(&g_r42_out_m0[40u],b0.w[10]);store_u32_be(&g_r42_out_m1[40u],b0.w[10]);store_u32_be(&g_r42_out_m0[104u],ml.w[10]);store_u32_be(&g_r42_out_m1[104u],mr.w[10]);
store_u32_be(&g_r42_out_m0[44u],b0.w[11]);store_u32_be(&g_r42_out_m1[44u],b0.w[11]);store_u32_be(&g_r42_out_m0[108u],ml.w[11]);store_u32_be(&g_r42_out_m1[108u],mr.w[11]);
store_u32_be(&g_r42_out_m0[48u],b0.w[12]);store_u32_be(&g_r42_out_m1[48u],b0.w[12]);store_u32_be(&g_r42_out_m0[112u],ml.w[12]);store_u32_be(&g_r42_out_m1[112u],mr.w[12]);
store_u32_be(&g_r42_out_m0[52u],b0.w[13]);store_u32_be(&g_r42_out_m1[52u],b0.w[13]);store_u32_be(&g_r42_out_m0[116u],ml.w[13]);store_u32_be(&g_r42_out_m1[116u],mr.w[13]);
store_u32_be(&g_r42_out_m0[56u],b0.w[14]);store_u32_be(&g_r42_out_m1[56u],b0.w[14]);store_u32_be(&g_r42_out_m0[120u],ml.w[14]);store_u32_be(&g_r42_out_m1[120u],mr.w[14]);
store_u32_be(&g_r42_out_m0[60u],b0.w[15]);store_u32_be(&g_r42_out_m1[60u],b0.w[15]);store_u32_be(&g_r42_out_m0[124u],ml.w[15]);store_u32_be(&g_r42_out_m1[124u],mr.w[15]);
g_r42_found=1u;return 1u;}
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0,state8_t cv1){
u32 a9=g_c_S6_0,a8=g_c_S6_1,a7=g_c_S6_2,a6=g_c_S6_3;
u32 a5=g_c_S6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_c_S6_5-a8+S0(a7)+MAJ(a7,a6,a5);
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
blk16_t ml;
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
_RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
u32 w16=s1(g_c_WL_14)+g_c_WL_9+s0(ml.w[1])+ml.w[0],w16_core=g_c_W16;
if(w16!=w16_core)return 0u;
return confirm_full_r42(b0,cv1,ml,w16_core);}
LOCAL_NOINLINE void r42_v7_load_sib(u32 idx){
const r42_v7_sib_t *sb=&g_v7_sib[0];
switch(idx){
case 0u: sb=&g_v7_sib[0]; break;
case 1u: sb=&g_v7_sib[1]; break;
case 2u: sb=&g_v7_sib[2]; break;
case 3u: sb=&g_v7_sib[3]; break;
case 4u: sb=&g_v7_sib[4]; break;
case 5u: sb=&g_v7_sib[5]; break;
case 6u: sb=&g_v7_sib[6]; break;
case 7u: sb=&g_v7_sib[7]; break;
case 8u: sb=&g_v7_sib[8]; break;
case 9u: sb=&g_v7_sib[9]; break;
case 10u: sb=&g_v7_sib[10]; break;
case 11u: sb=&g_v7_sib[11]; break;
case 12u: sb=&g_v7_sib[12]; break;
case 13u: sb=&g_v7_sib[13]; break;
case 14u: sb=&g_v7_sib[14]; break;
case 15u: sb=&g_v7_sib[15]; break;
default: sb=&g_v7_sib[0]; break;}
g_c_C7B=sb->C7B;g_c_C6B=sb->C6B;g_c_CGIV=sb->CGIV;g_c_M54X=sb->M54X;g_c_CH54B=sb->CH54B;g_c_CH54X=sb->CH54X;
g_c_S6_0=sb->S6_0;g_c_S6_1=sb->S6_1;g_c_S6_2=sb->S6_2;g_c_S6_3=sb->S6_3;g_c_S6_4=sb->S6_4;g_c_S6_5=sb->S6_5;g_c_S6_6=sb->S6_6;g_c_S6_7=sb->S6_7;
g_c_WL_6=sb->WL_6;g_c_WL_7=sb->WL_7;g_c_WL_8=sb->WL_8;g_c_WL_9=sb->WL_9;g_c_WL_10=sb->WL_10;g_c_WL_11=sb->WL_11;g_c_WL_12=sb->WL_12;g_c_WL_13=sb->WL_13;g_c_WL_14=sb->WL_14;g_c_WL_15=sb->WL_15;g_c_W16=sb->W16;
g_c_WR_8=sb->WR_8;g_c_WR_9=sb->WR_9;g_c_WR_10=sb->WR_10;
g_c_L17_0=sb->L17_0;g_c_L17_1=sb->L17_1;g_c_L17_2=sb->L17_2;g_c_L17_3=sb->L17_3;g_c_L17_4=sb->L17_4;g_c_L17_5=sb->L17_5;g_c_L17_6=sb->L17_6;g_c_L17_7=sb->L17_7;
g_c_B01=sb->B01;g_c_D13_ID=sb->D13_ID;g_c_D7=sb->D7;g_c_D6=sb->D6;g_c_SH=sb->SH;g_c_D12=sb->D12;g_c_W17_REF=sb->W17_REF;g_c_CI=sb->CI;}
ALWAYS_INLINE void r42_v7_a3_step(u32 s1w,u32 w34,u32 s0w,u32 w25,u32 h,u32 S1e,u32 ch,u32 S0a,u32 mj,u32 lo,u32 hi,u32 *c_io,u32 *a3_io){
u32 c=*c_io,out=*a3_io,kw=0x12244cb2u;
for(u32 i=lo;i<hi;i++){
u32 sm=c+((s1w>>i)&1u)+((w34>>i)&1u)+((kw>>i)&1u)+((s0w>>i)&1u)+((w25>>i)&1u)+((h>>i)&1u)+((S1e>>i)&1u)+((ch>>i)&1u)+((S0a>>i)&1u)+((mj>>i)&1u);
out|=(sm&1u)<<i;c=sm>>1u;}
*c_io=c;*a3_io=out;}
ALWAYS_INLINE void r42_v7_w6_step(u32 a3,u32 a,u32 cgiv,u32 m54x,u32 nchb,u32 chx,u32 c6b,u32 lo,u32 hi,u32 *csg_io,u32 *c_io,u32 *w6_io){
u32 csg=*csg_io,c=*c_io,out=*w6_io;
for(u32 i=lo;i<hi;i++){
u32 a3i=(a3>>i)&1u,sgs=a3i+((cgiv>>i)&1u)+csg,sgi=sgs&1u;csg=sgs>>1u;
u32 mjf=((m54x>>i)&1u)&a3i,chf=((nchb>>i)&1u)^(((chx>>i)&1u)&sgi);
u32 sm=c+((c6b>>i)&1u)+(((a>>i)&1u)^1u)+mjf+(chf^1u);
out|=(sm&1u)<<i;c=sm>>1u;}
*csg_io=csg;*c_io=c;*w6_io=out;}
ALWAYS_INLINE u32 r42_v7_check_aff_inc_s(u8 na,u8 ar,u32 am0,u32 am1,u32 w){
if(na>=1u&&(pp_popcnt32(w&am0)&1u)!=((u32)ar&1u))return 0u;
if(na>=2u&&(pp_popcnt32(w&am1)&1u)!=(((u32)ar>>1u)&1u))return 0u;
return 1u;}
ALWAYS_INLINE u32 r42_v7_t8_post_f6(blk16_t b0,u32 w15,u32 i,u32 a3,u32 h7_i,u32 hd7_i,u8 b2,u8 t16,u8 t27){
if(g_macro_n_f67>=R42_CAP_F67_MACRO)return 0u;
g_macro_n_f67++;
if(hd7_i!=0u){u32 w7=h7_i-a3;if((((w7>>2u)&1u)!=(u32)b2)||((((w7>>19u)^(w7>>23u))&1u)!=(u32)t16)||((((w7>>13u)^(w7>>30u))&1u)!=(u32)t27))return 0u;}
if(g_v7_nsib>1u&&i!=g_v7_cur_sib){r42_v7_load_sib(i);g_v7_cur_sib=i;}
b0.w[15]=w15;
state8_t iv={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
state8_t cv1=compress42_reg(iv,b0);
return confirm_candidate_r42(b0,cv1);}
typedef struct{u32 g,m,b,x,k,d,e,f,a0,a1,a2,a3,a4,a5,a6,a7;u8 n0,n1,n2,n3,r0,r1,r2,r3,q0,q1,q2,_p;}r42_v8b_hs_t;
static r42_v8b_hs_t g_h0,g_h1,g_h2,g_h3,g_h4,g_h5,g_h6,g_h7,g_h8,g_h9,g_h10,g_h11,g_h12,g_h13,g_h14,g_h15;
#define _TK(nm,cp) r42_v7_ring64x64_u64_tick(&g_p2_rlo_##nm,&g_p2_rhi_##nm,&g_p2_hc_##nm,(cp))
#define _S0(i) if((i##u)<g_v7_nsib){r42_v7_w6_step(a3,in->a,g_h##i.g,g_h##i.m,g_h##i.b,g_h##i.x,g_h##i.k,0u,5u,&c##i,&v##i,&w##i);if(r42_v7_check_aff_inc_s(g_h##i.n0,g_h##i.r0,g_h##i.a0,g_h##i.a1,w##i))act|=(1u<<(i##u));}
#define _SM(i,si,sr,lo,hi,cp,j0,j1) if((act>>(i##u))&1u){_TK(w6s_##sr,(cp));if(g_p2_hc_w6s_##sr>=(cp))return 0u;r42_v7_w6_step(a3,in->a,g_h##i.g,g_h##i.m,g_h##i.b,g_h##i.x,g_h##i.k,(lo),(hi),&c##i,&v##i,&w##i);if(r42_v7_check_aff_inc_s(g_h##i.n##si,g_h##i.r##si,g_h##i.a##j0,g_h##i.a##j1,w##i))nact|=(1u<<(i##u));}
#define _S4(i) if((act>>(i##u))&1u){_TK(w6s_3,P2_CAP_W6S4);if(g_p2_hc_w6s_3>=P2_CAP_W6S4)return 0u;r42_v7_w6_step(a3,in->a,g_h##i.g,g_h##i.m,g_h##i.b,g_h##i.x,g_h##i.k,20u,32u,&c##i,&v##i,&w##i);if(s0(w##i+g_h##i.d)==(s0(w##i)+R42_NEG_DW14)){if(r42_v7_t8_post_f6(b0,in->w15,i##u,a3,g_h##i.e,g_h##i.f,g_h##i.q0,g_h##i.q1,g_h##i.q2))return 1u;}}
LOCAL_NOINLINE u32 r42_v8b_eval_lane_dc8(blk16_t b0,const dc7_k5_out_t *in){
u32 s1w=s1(in->w39),s0w=s0(in->w26),S1e=S1(in->e),S0a=S0(in->a),ch=CH(in->e,in->f,in->g),mj=in->b^((in->a^in->b)&in->xp);
u32 ac=0u,a3=0u,act=0u;
u32 c0=0u,v0=2u,w0=0u;u32 c1=0u,v1=2u,w1=0u;u32 c2=0u,v2=2u,w2=0u;u32 c3=0u,v3=2u,w3=0u;u32 c4=0u,v4=2u,w4=0u;u32 c5=0u,v5=2u,w5=0u;u32 c6=0u,v6=2u,w6=0u;u32 c7=0u,v7=2u,w7=0u;u32 c8=0u,v8=2u,w8=0u;u32 c9=0u,v9=2u,w9=0u;u32 c10=0u,v10=2u,w10=0u;u32 c11=0u,v11=2u,w11=0u;u32 c12=0u,v12=2u,w12=0u;u32 c13=0u,v13=2u,w13=0u;u32 c14=0u,v14=2u,w14=0u;u32 c15=0u,v15=2u,w15=0u;
r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,0u,5u,&ac,&a3);
_S0(0);_S0(1);_S0(2);_S0(3);_S0(4);_S0(5);_S0(6);_S0(7);_S0(8);_S0(9);_S0(10);_S0(11);_S0(12);_S0(13);_S0(14);_S0(15);
if(act){_TK(a3s_0,P2_CAP_A3S1);if(g_p2_hc_a3s_0>=P2_CAP_A3S1)return 0u;r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,5u,10u,&ac,&a3);u32 nact=0u;_SM(0,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(1,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(2,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(3,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(4,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(5,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(6,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(7,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(8,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(9,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(10,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(11,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(12,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(13,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(14,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(15,1,0,5u,10u,P2_CAP_W6S1,2,3);act=nact;}
if(act){_TK(a3s_1,P2_CAP_A3S2);if(g_p2_hc_a3s_1>=P2_CAP_A3S2)return 0u;r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,10u,15u,&ac,&a3);u32 nact=0u;_SM(0,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(1,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(2,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(3,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(4,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(5,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(6,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(7,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(8,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(9,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(10,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(11,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(12,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(13,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(14,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(15,2,1,10u,15u,P2_CAP_W6S2,4,5);act=nact;}
if(act){_TK(a3s_2,P2_CAP_A3S3);if(g_p2_hc_a3s_2>=P2_CAP_A3S3)return 0u;r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,15u,20u,&ac,&a3);u32 nact=0u;_SM(0,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(1,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(2,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(3,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(4,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(5,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(6,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(7,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(8,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(9,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(10,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(11,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(12,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(13,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(14,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(15,3,2,15u,20u,P2_CAP_W6S3,6,7);act=nact;}
if(act){_TK(a3s_3,P2_CAP_A3S4);if(g_p2_hc_a3s_3>=P2_CAP_A3S4)return 0u;r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,20u,32u,&ac,&a3);_S4(0);_S4(1);_S4(2);_S4(3);_S4(4);_S4(5);_S4(6);_S4(7);_S4(8);_S4(9);_S4(10);_S4(11);_S4(12);_S4(13);_S4(14);_S4(15);}
return 0u;}
#undef _S4
#undef _SM
#undef _S0
#undef _TK
LOCAL_NOINLINE u32 run_window_r42(void){
u32 _c0=g_p2_b0_c0+1u,_cy0=(u32)(_c0==0u),_c1=g_p2_b0_c1+_cy0,_cy1=_cy0&(u32)(_c1==0u),_c2=g_p2_b0_c2+_cy1,_cy2=_cy1&(u32)(_c2==0u),_c3=g_p2_b0_c3+_cy2;
g_p2_b0_c0=_c0;g_p2_b0_c1=_c1;g_p2_b0_c2=_c2;g_p2_b0_c3=_c3;
#define _LD_H(I) {const r42_v7_sib_t *p=((I##u<g_v7_nsib)?&g_v7_sib[I]:&g_v7_sib[0]);g_h##I.g=p->CGIV;g_h##I.m=p->M54X;g_h##I.b=~p->CH54B;g_h##I.x=p->CH54X;g_h##I.k=p->C6B;g_h##I.d=p->D6;g_h##I.e=p->C7B;g_h##I.f=p->D7;g_h##I.a0=p->F6_AM[0];g_h##I.a1=p->F6_AM[1];g_h##I.a2=p->F6_AM[2];g_h##I.a3=p->F6_AM[3];g_h##I.a4=p->F6_AM[4];g_h##I.a5=p->F6_AM[5];g_h##I.a6=p->F6_AM[6];g_h##I.a7=p->F6_AM[7];g_h##I.n0=p->F6_NA[0];g_h##I.n1=p->F6_NA[1];g_h##I.n2=p->F6_NA[2];g_h##I.n3=p->F6_NA[3];g_h##I.r0=p->F6_AR[0];g_h##I.r1=p->F6_AR[1];g_h##I.r2=p->F6_AR[2];g_h##I.r3=p->F6_AR[3];g_h##I.q0=p->F7_B2;g_h##I.q1=p->F7_T16;g_h##I.q2=p->F7_T27;}
_LD_H(0)_LD_H(1)_LD_H(2)_LD_H(3)_LD_H(4)_LD_H(5)_LD_H(6)_LD_H(7)_LD_H(8)_LD_H(9)_LD_H(10)_LD_H(11)_LD_H(12)_LD_H(13)_LD_H(14)_LD_H(15)
#undef _LD_H
u32 c3_2b=_c3&3u;
u32 bw0,bw1,bw2,bw3,bw4,bw5,bw6,bw7,bw8,bw9,bw10,bw11,bw12,bw13,bw14,bw15;
dc7_k5_init_b0(_c0,_c1,_c2,_c3,&bw0,&bw1,&bw2,&bw3,&bw4,&bw5,&bw6,&bw7,&bw8,&bw9,&bw10,&bw11,&bw12,&bw13,&bw14,&bw15);
blk16_t b0;b0.w[0]=bw0;b0.w[1]=bw1;b0.w[2]=bw2;b0.w[3]=bw3;b0.w[4]=bw4;b0.w[5]=bw5;b0.w[6]=bw6;b0.w[7]=bw7;b0.w[8]=bw8;b0.w[9]=bw9;b0.w[10]=bw10;b0.w[11]=bw11;b0.w[12]=bw12;b0.w[13]=bw13;b0.w[14]=bw14;b0.w[15]=0u;
dc7_k5_bh_t bh;dc7_k5_hoist_bh_s(bw0,bw1,bw2,bw3,bw4,bw5,bw6,bw7,bw8,bw9,bw10,bw11,bw12,bw13,bw14,&bh);
u32 w15_lo=0u;
do{
dc7_k5_lin_t lin0;dc7_k5_lin_from_w15lo(w15_lo,&lin0);
dc7_k5_sh_t sh;dc7_k5_hoist_sh(&bh,w15_lo,&lin0,&sh);
dc7_k5_out_t _dc7_out;
DC7_K5_EVAL_32LANES(&bh,&sh,c3_2b,_dc7_out,{if(r42_v8b_eval_lane_dc8(b0,&_dc7_out))return 1u;});
w15_lo++;
}while(w15_lo<(1u<<27u));
return 0u;}
LOCAL_NOINLINE u32 phase2_online_r42(void){
if(g_v7_nsib>0u){r42_v7_load_sib(0u);g_v7_cur_sib=0u;}
turboshake128_block_1344();
g_p2_b0_c0=(u32)g_ts_0;g_p2_b0_c1=(u32)(g_ts_0>>32u);g_p2_b0_c2=(u32)g_ts_1;g_p2_b0_c3=(u32)(g_ts_1>>32u);
const u64 lim_hi=R42_G_MACRO_HI,lim_lo=R42_G_MACRO_LO;
u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
g_macro_n_f67=0u;g_macro_n_w16=0u;g_macro_n_g1=0u;
g_p2_rlo_a3s_0=1ULL;g_p2_rhi_a3s_0=1ULL;g_p2_hc_a3s_0=0ULL;g_p2_rlo_w6s_0=1ULL;g_p2_rhi_w6s_0=1ULL;g_p2_hc_w6s_0=0ULL;
g_p2_rlo_a3s_1=1ULL;g_p2_rhi_a3s_1=1ULL;g_p2_hc_a3s_1=0ULL;g_p2_rlo_w6s_1=1ULL;g_p2_rhi_w6s_1=1ULL;g_p2_hc_w6s_1=0ULL;
g_p2_rlo_a3s_2=1ULL;g_p2_rhi_a3s_2=1ULL;g_p2_hc_a3s_2=0ULL;g_p2_rlo_w6s_2=1ULL;g_p2_rhi_w6s_2=1ULL;g_p2_hc_w6s_2=0ULL;
g_p2_rlo_a3s_3=1ULL;g_p2_rhi_a3s_3=1ULL;g_p2_hc_a3s_3=0ULL;g_p2_rlo_w6s_3=1ULL;g_p2_rhi_w6s_3=1ULL;g_p2_hc_w6s_3=0ULL;
for(u32 kw=0u;kw<R42_K_MACRO&&g_macro_n_f67<R42_CAP_F67_MACRO;kw++){if(run_window_r42())return 1u;}
lo++;if(lo==0ULL)hi++;}
return 0u;}
u32 r42_dw7z_32br_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_05fe_constants();
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores = 0u;g_r42_found = 0u;g_v7_nsib = 0u;g_v7_has_d7_0 = 0u;g_v7_cur_sib = 0u;g_p1_dw12 = R42_DW12;g_p1_w17_ref = 0xc4920198u;g_p1_ci = 0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();
}

_Static_assert(R42_MAX_CORES == 1u && R42_NSH == 3u && R42_TSH_LEN == 96u && R42_V7_CUT3_M == 16u && R42_V7_CFG == 4u && R42_V7_MODE1_K == 48u, "locked v9-fixed rk8 K=48 M=16 zero-rt-idx");
```
