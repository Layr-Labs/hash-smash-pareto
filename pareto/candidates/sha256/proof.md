# SHA-256 `R=42` (`0x05fe0000`, `v10` `FX-KBW`: `C0+8w UNION + S32_ALL occ=1 + rk8 K=48 + h987 CE*=0x0bf64000 + c2_word + Kreyvium-120b + dc7_w14 2^144 + 5STG max96 M=24`, ZERO `H8`)

- **Exact claim (`collision-gates-v3`, `mem=20`, `adv=0`, `p_succ=0.39`):** `B_TOT=15557403587150657230469372177148486675674222` | `D_42=64853` | `N_42=72913` | **`time_log2=127.495623693270`** (`-0.025244` b vs generic birthday `127.520868`, `-1.827244` b vs `v9-fixed` `129.322868036001`, `-2.112539` b vs `v8c` `129.608162647341`) | `preprocessing_log2 = log2((one_time_preprocess + Phase-1 core-gen) / D_r) = 126.508117343876` (`P0`=`2211288145999937748`=`44.954707046005` b + `P1_G_WIN=5204140509698`) | `online_log2=126.483020902582` (`R42_G_MACRO=10618406573106283241537536`, `lg_cnt=95.135<98`, `l2_cv1=127.13<144`).
- **C11 (`r42_v10_fx_c0_8w.c`):** `290363` B, `4008` lines, SHA-256 `f379cfcb9cbd9bd443d4a6b94635fd181c9672a12a19f30b11affce9b55954f0`; `-Os`: `dec=762626`, `tot_ram_chain=420620` B (spare `627956` B); `-O2`: `dec=822059`, `tot_ram_chain=421220` B (spare `627356` B); `nm -u` empty (GCC `-Os/-O2`, Clang `-O2`), `clang -std=c11 -O2 -ffreestanding -pedantic-errors -Werror`, PASS [1]..[7] under GCC -O1 -fsanitize=address,undefined.
- **Fixed-split & zero-rt-idx:** `FX-KBW` executes ALL `P1_G_WIN=5204140509698` windows unconditionally, retains the max-`r42_v10_core_score()` core, and executes ALL `R42_G_MACRO=10618406573106283241537536` macros unconditionally (zero `AS-KBW`, zero `H8`). Strict `#undef USE_DM16`, `b==27u: nrh+0x10000000u`, 104 enforced hard caps.

## 1. `FX-KBW` `p_core`, `C0+8w UNION`, `h987 CE*` & `H3` Panel
- **`p_core` (`w8_UNION`, `N=200,000` conservative):** `hit_mult=3.313197` (`tot_p=1.780015 / ref=0.537250`), `p_core=6.357865e-38` (`2^-123.564725`)/o -> `lam=3.600000`, `p_1_exact=0.972676`. (Independent CUDA `N=2,000,000` cross-check `still_ovf=0` confirmed `w8_UNION` `M=24=9.72632±0.25035`, strictly above our conservative `N=200,000` `8.675675`.)
- **Bridge to C:** `phase1_collect_routeB_cores` loops `P1_G_WIN=5204140509698` independent windows (`WIN_OUT=10880332376531661498613760`), scores each surviving core with integer `r42_v10_core_score()` (`c6*c7>>13 * v10_ci_wt_q20(ci)`), keeps the max, and runs `R42_G_MACRO=10618406573106283241537536` macros. Exact `H3` order-statistic mixture `(p0=exp(-lam), q_k=exp(-lam*suf_k)*(1-exp(-lam*w_k)))` on `floor_1/64b` grid yields `p2_min11=0.390150>=0.39`.
- **`h987 Track A1` (`G=1, CA=0xfd249417, CE*=0x0bf64000`, `48/48 x 4,608c x 16,384`):** `-3*SE_core` LCB on every coset `ci=0..47` in `verify_r42v10fx_h6_panel.py` (`coh_sha256=e9deb0b9b1d93f18d8fd5c3d7d5e0a87cbe1453585bd56cdd06a2078780a5d57`).

## 2. Circuit Basis (`collision-gates-v3`), RAM/Stack & Addressed Memory
- `AND2=XOR2=OR2=1`, `NOT=const=rot=shift=wire=0`, `MUX2=wb=3`/bit, `read(M,w)=3w(M-1)`, `write(M,w)=2(M-1)+3wM`, `lsel(8/16/32/64)=744/720/672/576`, `mmrg(8/16/32/64)=24/48/96/192`.
|Build|`.text`|`.data`|`.bss`|`dec`|Top-5 `.su`|Peak Chain (`+512 B`)|Total RAM|Spare|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|`-Os`|365118|4|397504|762626|16168|23112 (`P1-u3m-rch`)|420620|627956|
|`-O2`|424551|4|397504|822059|14904|23712 (`P1-u3m-rch`)|421220|627356|

### Table AB-1: Addressed-Memory Domains (45 P0 + 3 P2)
- Every row maps array index `i -> (base+i*w)` (base-32B aligned) with itemized `lane_sel + mask_merge` circuits billed in `DC-11` (`lsel(8/16/32/64)=744/720/672/576`, `mmrg=24/48/96/192`).
|ID|Ph|`(op,w,ab)`|Unit|Count|Gates|Mapping|
|---|---|---|---:|---:|---:|---|
|`p0_mem_r_ht_k`|P0|`(read,32,15)`|3145632|9126854656|28709726065262592|base-32B;index-to-word,lane_sel+mask_merge DC-11|
|`p0_mem_w_ht_k`|P0|`(write,32,15)`|3211262|293634560|942937504414720|base-32B;index-to-word,lane_sel+mask_merge DC-11|
|`p0_mem_r_ht_c`|P0|`(read,16,15)`|1572816|1174503808|1847278381283328|base-32B;index-to-word,lane_sel+mask_merge DC-11|
|`p0_mem_w_ht_c`|P0|`(write,16,15)`|1638398|67436672|110488108531456|base-32B;index-to-word,lane_sel+mask_merge DC-11|
|`p0_mem_r_ht_ab`|P0|`(read,32,15)`|3145632|682807040514|2147859676466134848|base-32B;index-to-word,lane_sel+mask_merge DC-11|
|`p0_mem_w_ht_ab`|P0|`(write,32,15)`|3211262|545337948|1751223029570376|base-32B;index-to-word,lane_sel+mask_merge DC-11|
|`p0_mem_r_x3_k`|P0|`(read,32,9)`|49056|1610613504|79010256052224|32B;lane_sel+mask_merge|
|`p0_mem_w_x3_k`|P0|`(write,32,9)`|50174|768|38533632|32B;lane_sel+mask_merge|
|`p0_mem_r_x3_v`|P0|`(read,16,9)`|24528|1610620928|39505310121984|32B;lane_sel+mask_merge|
|`p0_mem_w_x3_v`|P0|`(write,16,9)`|25598|768|19659264|32B;lane_sel+mask_merge|
|`p0_mem_r_y3_k`|P0|`(read,32,8)`|24480|1610613120|39427809177600|32B;lane_sel+mask_merge|
|`p0_mem_w_y3_k`|P0|`(write,32,8)`|25086|384|9633024|32B;lane_sel+mask_merge|
|`p0_mem_r_y3_v`|P0|`(read,16,8)`|12240|1610616832|19713950023680|32B;lane_sel+mask_merge|
|`p0_mem_w_y3_v`|P0|`(write,16,8)`|12798|384|4914432|32B;lane_sel+mask_merge|
|`p0_mem_r_x3`|P0|`(read,32,8)`|24480|768|18800640|32B;lane_sel+mask_merge|
|`p0_mem_w_x3`|P0|`(write,32,8)`|25086|256|6422016|32B;lane_sel+mask_merge|
|`p0_mem_r_y3`|P0|`(read,32,7)`|12192|384|4681728|32B;lane_sel+mask_merge|
|`p0_mem_w_y3`|P0|`(write,32,7)`|12542|128|1605376|32B;lane_sel+mask_merge|
|`p0_mem_r_img`|P0|`(read,32,3)`|672|269|180768|32B;lane_sel+mask_merge|
|`p0_mem_w_img`|P0|`(write,32,3)`|782|8|6256|32B;lane_sel+mask_merge|
|`p0_mem_r32_ab5`|P0|`(read,32,5)`|2976|8833151932|26287460149632|32B;lane_sel+mask_merge|
|`p0_mem_w32_ab5`|P0|`(write,32,5)`|3134|4335209576|13586546811184|32B;lane_sel+mask_merge|
|`p0_mem_r8_ab5`|P0|`(read,8,5)`|744|295617076|219939104544|32B;lane_sel+mask_merge|
|`p0_mem_w8_ab5`|P0|`(write,8,5)`|830|17066744|14165397520|32B;lane_sel+mask_merge|
|`p0_mem_r32_ab6`|P0|`(read,32,6)`|6048|1181160606|7143659345088|32B;lane_sel+mask_merge|
|`p0_mem_w32_ab6`|P0|`(write,32,6)`|6270|2351543134|14744175450180|32B;lane_sel+mask_merge|
|`p0_mem_r32_ab4`|P0|`(read,32,4)`|1440|6224|8962560|32B;lane_sel+mask_merge|
|`p0_mem_w32_ab4`|P0|`(write,32,4)`|1566|1776|2781216|32B;lane_sel+mask_merge|
|`p0_mem_r32_ab2`|P0|`(read,32,2)`|288|2918740|840597120|32B;lane_sel+mask_merge|
|`p0_mem_w32_ab2`|P0|`(write,32,2)`|390|16|6240|32B;lane_sel+mask_merge|
|`p0_mem_w32_ab3`|P0|`(write,32,3)`|782|6|4692|32B;lane_sel+mask_merge|
|`p0_mem_r64_ab5`|P0|`(read,64,5)`|5952|35971399680|214101770895360|32B;lane_sel+mask_merge|
|`p0_mem_w64_ab5`|P0|`(write,64,5)`|6206|23256367104|144329014247424|32B;lane_sel+mask_merge|
|`p0_mem_r64_ab4`|P0|`(read,64,4)`|2880|8960|25804800|32B;lane_sel+mask_merge|
|`p0_mem_w64_ab4`|P0|`(write,64,4)`|3102|576|1786752|32B;lane_sel+mask_merge|
|`p0_mem_r64_ab3`|P0|`(read,64,3)`|1344|96|129024|32B;lane_sel+mask_merge|
|`p0_mem_w64_ab3`|P0|`(write,64,3)`|1550|22|34100|32B;lane_sel+mask_merge|
|`p0_mem_r64_ab2`|P0|`(read,64,2)`|576|388|223488|32B;lane_sel+mask_merge|
|`p0_mem_w64_ab2`|P0|`(write,64,2)`|774|3|2322|32B;lane_sel+mask_merge|
|`p0_mem_r64_ab1`|P0|`(read,64,1)`|192|32768|6291456|32B;lane_sel+mask_merge|
|`p0_mem_w64_ab1`|P0|`(write,64,1)`|386|32768|12648448|32B;lane_sel+mask_merge|
|`p0_mem_r32_ab7_tsh`|P0|`(read,32,7)`|12192|224|2731008|32B;lane_sel+mask_merge|
|`p0_mem_w32_ab7_tsh`|P0|`(write,32,7)`|12542|576|7224192|32B;lane_sel+mask_merge|
|`p0_mem_w8_ab9_f6`|P0|`(write,8,9)`|13310|768|10222080|32B;lane_sel+mask_merge|
|`p0_mem_w32_ab10_f6`|P0|`(write,32,10)`|100350|768|77068800|base-32B;index-to-word,lane_sel+mask_merge DC-11|
|`p2_mem_w8_ab7`|P2|`(write,8,7)`|3326|21746496661721668078668873728|72328847896886268029652674019328|32B;lane_sel+mask_merge|
|`p2_mem_r32_ab5`|P2|`(read,32,5)`|2976|17867465319687065535136313376768|53173576791388707032565668609261568|32B;lane_sel+mask_merge|
|`p2_mem_r8_ab5`|P2|`(read,8,5)`|744|11482150237389040745537165328384|8542719776617446314679651004317696|32B;lane_sel+mask_merge|
- `Exact_array_to_row_map` (`MUX2`/1-hot, zero rt-idx P2): P0 `g_pp_ht_k/c/ab` (`ab=15`), `g_pp_f6_am` (`ab=11`), `g_pp_f6_na/ar` (`ab=10`), `g_pp_f6_cnt` (`ab=8`); P0-only `pprev_init_s0lin` locals `A` (`w=32,ab=5`), `I` (`w=32,ab=5`), `s0T_out` (`w=64,ab=5`), `s0inv_out` (`w=64,ab=5`); P1 `g_arena.p12.{r13_buf,r11_buf,r10_buf,u3m}`, `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su`, `dp`, `val`, `stk_s`, `stk_w`, `stk_a`, `g_s3_stk_acc`, `g_pp_d13`, `g_pp_w18`, `g_pp_d13_imj0`, `g_pp_d13_imj1`, `g_pp_w14_t`, `g_pp_wf_wit`, `g_pp_tsh_sh`, `g_pp_tsh_d7_0`, `g_pp_tsh_d7_1`, `g_pp_tsh_w7_0`, `g_pp_tsh_w7_1`, `g_pp_tsh_w6`, `g_pp_f6_na`, `g_pp_f6_ar`, `g_pp_f6_am`, `g_v7_sib`, `g_best_sib`, `K`, `b0`, `bw`, `out` billed in `DC-0/DC-2/DC-5/DC-6/DC-11` (`A`, `I` `w=32,ab=5`; `s0T_out`, `s0inv_out` `w=64,ab=5`; `find_rch_all` `w=8/32,ab=6`; `g_pp_d13`, `g_pp_w18`, `g_pp_d13_imj0`, `g_pp_d13_imj1` `w=32,ab=2`; `g_pp_f6_am` `w=32,ab=11`; `g_pp_f6_na`, `g_pp_f6_ar` `w=8,ab=10`; `g_pp_f6_cnt` `w=32,ab=8`; `g_pp_tsh_sh`, `g_pp_tsh_d7_0`, `g_pp_tsh_d7_1`, `g_pp_tsh_w7_0`, `g_pp_tsh_w7_1`, `g_pp_tsh_w6` `w=32,ab=8`; `g_pp_wf_wit` `w=32,ab=5`; `g_s3_stk_acc` `w=32,ab=6`; `p2_mem_*` `w=8/32,ab=7/5`).

### Table P0-MEM: `loop*access` Derivations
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
|`deriv:p0_mem_r32_ab4`|6224|u32 only|1440|8962560|
|`deriv:p0_mem_w32_ab4`|1776|u32 only|1566|2781216|
|`deriv:p0_mem_r32_ab2`|2918740|`d13_w18:4*1+d13_w14:2*3+imj:2*3+w18_ring:17*4+f6:2918656`|288|840597120|
|`deriv:p0_mem_w32_ab2`|16|`d13/imj0/imj1/w18:4*4`|390|6240|
|`deriv:p0_mem_w32_ab3`|6|`w14_t_loop:6*1`|782|4692|
|`deriv:p0_mem_r64_ab5`|35971399680|B[32]:17449353216+18522046464|5952|214101770895360|
|`deriv:p0_mem_w64_ab5`|23256367104|B[32]:4734320640+18522046464|6206|144329014247424|
|`deriv:p0_mem_r64_ab4`|8960|top_sc:8960|2880|25804800|
|`deriv:p0_mem_w64_ab4`|576|top_sc:576|3102|1786752|
|`deriv:p0_mem_r64_ab3`|96|fin_sc:96|1344|129024|
|`deriv:p0_mem_w64_ab3`|22|fin_sc:22|1550|34100|
|`deriv:p0_mem_r64_ab2`|388|coh_salt:388|576|223488|
|`deriv:p0_mem_w64_ab2`|3|coh_salt:3|774|2322|
|`deriv:p0_mem_r64_ab1`|32768|sc_sel:32768|192|6291456|
|`deriv:p0_mem_w64_ab1`|32768|sc_sel:32768|386|12648448|
|`deriv:p0_mem_r32_ab7_tsh`|224|tsh:128+f6:96|12192|2731008|
|`deriv:p0_mem_w32_ab7_tsh`|576|tsh:576|12542|7224192|
|`deriv:p0_mem_w8_ab9_f6`|768|f6:768|13310|10222080|
|`deriv:p0_mem_w32_ab10_f6`|768|f6:768|100350|77068800|
|`deriv:p2_mem_w8_ab7`|21746496661721668078668873728|GM*8*256|3326|72328847896886268029652674019328|
|`deriv:p2_mem_r32_ab5`|17867465319687065535136313376768|GM*(256*44+4096*24*17)|2976|53173576791388707032565668609261568|
|`deriv:p2_mem_r8_ab5`|11482150237389040745537165328384|GM*4096*24*11|744|8542719776617446314679651004317696|

## 3. Direct Gate Component Decompositions (`DC-0..DC-11`)
- **Primitive Gate Glossary:** `xor32=and32=or32=32`, `S0=S1=s0=s1=64`, `CH=96`, `MAJ=128`, `add32=sub32=154`, `eq32=63`, `ucmp32=125`, `ds0=ds1=436`, `mux32=96`, `vsh32=489`, `popcnt_swar=930`, `wb32=96`, `wb64=192`, `krey64f_step=1024`, `ring64x64(c)=c*17021`, `ring64x64_u64(c)=c*17405`.

### DC-0: `offline_preprocessing_path_const_gen` (Uniform, `adv=0`)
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
|`P0_best_w17_loop`|65536*(262144*752+2048)|12919395844096|
|`P0_w_ref_loop`|4096*1262|5169152|
|`P0_f14_vsh32`|134*2048*31*32*1291|377592086528|
|`P0_pp_prop0_fv6_ds0`|17922*(32769*48915636+16384*560896)|28892167247364456|
|`P0_tsh_derive_loop1_hdr`|31*4096*(532+64*162+12)|1385562112|
|`P0_tsh_derive_loop2_sel`|32*512*24884+160*541|407786016|
|`P0_tsh_derive_loop3_hdr`|64*(436+uframe(1,64,32))+3|34243|
|`P0_f6_aff_init`|192*96+7680*96+96*1054|857280|
|`P0_f6_aff_dfs_pop`|411781*1401|577728743|
|`P0_f6_aff_leaf_dx`|119197*(32*1483+32)|5660427136|
|`P0_f6_aff_leaf_bi`|119197*96*287|3284115744|
|`P0_f6_aff_gauss_p1`|648*62*655+15216*16931|283937376|
|`P0_f6_aff_sols`|729664*49203|35901657792|
|`P0_f6_aff_df_basis`|729568*2732+36461760*620|24599470976|
|`P0_f6_aff_rref_emit`|rev-RREF k=31..0 (<=v9)|30119720|
|**DC-0 Total**|sum|28937637490318378|

### Phase-1 `DC-1..DC-6` (`P1_G_WIN=5204140509698`, `WIN_OUT=10880332376531661498613760`, `138,572.45 g/o`)
- **DC-1 (`8047 g/o`):** `r42_dc1_krey120.h` (`2048/4=512 g/o`) + gate-honest `r42_dc1_c2_word.h` (`(16268+3*3828)/4=6938 g/o`) + unconditional `eq17_tail` (`597 g/o`) = `8,047 g/o`; `ts128(84142)+krey64f_init(<=19168)=103310`/sub in `DC-10`.
|ID|Formula / Caps|Gates / Win|Total (`*P1_G_WIN`)|
|---|---|---:|---:|
|`p1_d01_ts128_eval_outer`|`WIN_OUT*8047`|87554034633950280079344926720|455643498426042355427311962822571259330560|
|`p1_bool_dfsl_flat_2cell`|`dc2a(861424012006007587927131932436)+s32_u3m_mbf(157997888560944732562237271254)+bw_jump(65656736561489968273345335726)`|1085078637128442288762714539416|5646901691688022839734370940934457551256368|
|`p1_d2_elrh_alg_sub`|`N_SUB*4096*(b4*2+b4f1*96+b19*46+b20*38+b23*30+b24*22+b15/16/28*29)`|72780690956701116889936293410|378760942131579169700238938553466278490180|
|`p1_d2_ctrl_wb_direct`|`N_SUB*(allow_raw+mupd_raw)`|51620980270792241203631479246|268642834577551136199730483411836148727708|
|`p1_bool_d3_flat`|`N_SUB*(cs1*556+4096*(s2*597+s3*686+s4*2568)+d3_b0/b2/cu/fu+766)`|191847063439285629974765089784|998399074510988459253881021226322492725232|
|`p1_d5_to_d8_close_ver`|`F14=4945977880429897728,E13T=2350563745154801860608,E13=10430626619124432896,E12=1013568146296869888,R11=31821096840493,R10=388960605,S3=256,R8=2048,F7=16384+48sw`|2586408182192517511997594876|13460031595562445732048954228136753107448|
- `DC-2a c4={'q': 95063057, 'q_b0': 661914, 'p15': 77232735, 'p16': 185354558, 'ex1': 134117386, 'adv_base': 237462405, 'adv_d15': 69596495, 'adv_d16': 154050590, 'adv_d1516': 47539423, 'adv0_base': 336695, 'adv0_d15': 336318, 'adv0_d16': 336500, 'adv0_d1516': 335348, 'b4': 1086243, 'b4_f1': 543110, 'b15_8w': 7601473, 'b16_d4a': 7613108, 'b16_w8_0': 7607834, 'b16_w8_1': 7607834, 'b19': 7512244, 'b20': 15048719, 'b23': 42258013, 'b24': 42490309, 'b28_d4b': 3024662}` | `mc4={'mh0': 12299994, 'mi0': 7267020, 'mo0': 1924155, 'moc0': 34759751, 'mh1': 3933329, 'mi1': 9991011, 'mo1': 2443467, 'moc1': 34627640, 'mh2': 11799880, 'mi2': 9399457, 'mo2': 2775659, 'moc2': 34545887, 'mh3': 5028109, 'mi3': 5298268, 'mo3': 695357, 'moc3': 34016475, 'mh4': 4567615, 'mi4': 6022494, 'mo4': 906821, 'moc4': 33415286, 'mh5': 3478902, 'mi5': 3915966, 'mo5': 234212, 'moc5': 53288310, 'mh6': 1743203, 'mi6': 1958444, 'mo6': 121505, 'moc6': 26647004, 'mh7': 1743525, 'mi7': 1958514, 'mo7': 119652, 'moc7': 26614429}` | `bc4={'bw_e': 127938524, 'bw_or': 99212088, 'eq17_raw': 11237301}` | `d3c4={'d3_b0_pair': 10381484, 'd3_b0_m0': 5220034, 'd3_b0_m1': 5197443, 'd3_b2_pair': 5876279, 'd3_b2_m0': 2941078, 'd3_b2_m1': 2939689, 'd3_cu': 20711679, 'd3_fu': 10596095}` | `allow_raw=7318587096917,mupd_raw=5417146425384,cs1_raw=42522558320,s2=4551569,s3=967403,s4=70317`.

### Phase-2 `DC-7..DC-9` (`R42_G_MACRO=10618406573106283241537536`, `DR=17592186044416`, `41,279.47 g/dr`)
- **DC-7 (`dc7_k6_prop_v3_z16_w14.h`, `2^144` unique `CV_1`s, `mm=0` on `1M` lanes):** `34812 g/dr` (incl. Gray5 `21.086 g/l`) + `28000 g/kw` (`0.43 g/dr`).
- **DC-8 (`5STG [5,10,15,20,32] mp={1,2,2,2} max96 M=24`):** `s0=2384`, `au=[212, 279, 280, 281, 696]`, `wu=[85, 135, 135, 135, 662]`, `rings=1755557920346575`, `CAP_F67=1819866311*1350` -> `6,449.58 g/dr`.
|ID|Formula|Gates / Macro|Total (`*R42_G_MACRO`)|
|---|---|---:|---:|
|`p2_bool_r15_41_v2_m1`|`4096*65536*28000+DR*34812`|612426696770977792|6502995662538719156746771967348268190400512|
|`p2_m1_w7p_w6p_eval`|`DR*2384+sum_s(P2_CAP_*4096*unit)+1755557920346575+1819866311*1350`|113462162246804281|1204787369400318152010387210722852906991616|
|`p2_m1_confirm_caps`|`CAP_F67*18296+CAP_W16*30158+CAP_G1*30130+4096*2683723`|33307274516952|353670182663058521827938227116176310272|

### `DC-10` & `DC-11`
|ID|Formula|Total Gates|
|---|---|---:|
|`dc10_startup`|`ts128_init(1539)+dispatch(753)`|2292|
|`dc10_p1`|`P1_G_WIN*(3701+N_SUB*144971+N_SUB*SB*14932)`|84549135883833277516663894753028439689902|
|`dc10_p2`|`R42_G_MACRO*(6737065+141304424038400)`|1500427896555239336077877781983385354240|
|**DC-10 Total**|sum|86049563780388516852741772535011825046434|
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
|`p1_dc11`|`P1_G_WIN*36370525755343863104768`|189277326442399448185303676294040064|
|`p2_dc11`|`R42_G_MACRO*1936859136`|20566357780883356595375671288528896|
|**DC-11 Total**|sum|209843684223282804781210441379259156|
- **Target compressions (`target_compressions`):** `(1819866311+2*8)*10618406573106283241537536=19324080568791588663398569472950272` at `N_42=72913` (`1408976686512301104214379895981223182336` g).
- **Top startup OR (`top_turboshake_init_int64_or`):** `4*64=256` g.

## 4. Explicit Heuristic Analysis (`H1`, `H3`, `H4`, `H7` — ZERO `H8`)
### H1-kreyvium-b0-uniform (`role: score-critical`, `holdout_nonce: null`)
- RFC 9861 TurboSHAKE128 seeds `Kreyvium-120b` per subwindow; Block-0 `CV_1` acts as pseudorandom (`2^144` unique `CV_1`s >> `2^127.13`). Verified: `experiments/verify_r42v10fx_kat_wit_prg.py`.
### H3-state-tail-lcb-4608 (`role: score-critical`, `holdout_nonce: null`)
- Fixed `R42_G_MACRO=10618406573106283241537536`, `FX-KBW` `lam=3.600000`, `4,608c` `M#5` panel + `h987 CE*=0x0bf64000 (-3*SE_core)` + `w8_UNION M=24` on `floor_1/64b` grid (`experiments/verify_r42v10fx_h6_panel.py`): `p_os99=0.396723`, `p_ps=0.396457`, `p_cn=0.395931`, `p_b10=0.396525`, `p_b10b=0.414615`, `p_b99=0.414936`, `EmpBern=0.414558`, `CS=0.412120`, `DKW=0.405632`, `Hoeff=0.390150`, `p_min_raw=0.397120`, `p2_mean=0.417608`, **`p2_min11=0.390150>=0.39`**.
### H4-phase1-u3m-v10 (`role: score-critical`, `holdout_nonce: null`)
- `C0+8w UNION` + `S32_ALL occ=1 NO-DM16` (`N=200,000 fn=0,fp=0,dup=0.0000`): `p_core=6.357865e-38` (`2^-123.564725`)/o -> `lam=3.600000`, `p_1_exact=0.972676`. Verified: `experiments/verify_r42v10fx_f7_jensen.py`, `experiments/verify_r42v10fx_consistency.py`.
### H7-p2-caps-v10 (`role: score-critical`, `holdout_nonce: null`)
- Closed-form Poisson/Bernstein union bound across all 104 caps under `1%` stress: `ln_gm_p_g1=-135.5`, `worst_p1w_ln=-1499.87`, `worst_p1s_ln=-15.92` (`<<8e-5`). Verified: `experiments/verify_r42v10fx_h7_caps.py`.

## Auto-Generated Source-Level Operation Census (`gcc -E -P`)
- **Source:** `r42_v10_fx_c0_8w.c` (SHA-256 `f379cfcb9cbd9bd443d4a6b94635fd181c9672a12a19f30b11affce9b55954f0`), preprocessed `gcc -E -P -std=c99 -ffreestanding` (SHA-256 `443a2c6f1326257684e9e78543ae3f91e3b2b79626d531839c5e4d26b9e97054`, `ptr_bits=64`). **Static syntactic upper-bound census per function body** (all macros expanded; `and` includes `&&`, `or` includes `||`, `eq` includes `==`/`!=`, `cmp` includes `<`/`<=`/`>`/`>=`, `sel` counts `?:`, `r`/`w` show `dyn/all` array subscripts where `dyn` excludes compile-time constant indices). `uframe = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` (`0` for `always_inline` or `K_f=0`). **Exact anchor lines** map straight into `proof.md`.

### Table SC-1: Per-Function, Per-Op-Kind Source Census
|Function|Kind|C Lines|Proof Anchor|add|sub|xor|and|or|eq|cmp|sel|r (dyn/all)|w (dyn/all)|uframe (K_f,W_a,W_r)|
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|r42_v7_ring64x64_u64_tick|inline|L350-L353|proof:1040-1043|1|0|0|3|2|0|1|0|0/0|0/0|76332 (100,256,0)|
|r42_v5c_ring64x64_tick|always_inline|L369-L371|proof:1059-1061|1|0|0|2|2|0|1|0|0/0|0/0|0 (71,224,0)|
|r42s_ctz4|always_inline|L396-L398|proof:1086-1088|0|0|0|3|0|0|0|3|0/0|0/0|0 (32,32,32)|
|r42s_step_bok_db16_bits|always_inline|L400-L466|proof:1090-1156|0|0|66|35|5|0|0|8|0/0|0/0|0 (32,704,32)|
|r42s_step_adv_db16|always_inline|L481-L525|proof:1171-1215|0|0|61|17|19|0|0|21|0/0|0/0|0 (3,96,32)|
|r42s_b16_shift_rh|always_inline|L527-L530|proof:1217-1220|1|0|0|2|1|0|0|1|0/0|0/0|0 (1,64,32)|
|r42s_bor3|always_inline|L532-L534|proof:1222-1224|0|0|3|1|0|0|0|0|0/0|0/0|0 (4,96,32)|
|r42s_f13_step_k2s0_bits|always_inline|L536-L560|proof:1226-1250|0|0|25|20|11|0|0|0|0/0|0/0|0 (1,480,32)|
|r42s_f13_b0_joint_30|always_inline|L562-L594|proof:1252-1284|0|0|39|14|17|0|0|0|0/0|0/0|0 (1,544,32)|
|r42s_f13_b2_joint|always_inline|L596-L633|proof:1286-1323|0|0|46|33|27|0|0|0|0/0|0/0|0 (1,576,32)|
|r42s_s32_slot_touch|always_inline|L642-L656|proof:1332-1346|0|0|0|0|1|1|0|0|0/0|0/0|0 (0,120,32)|
|r42_dc1_bitrev32|inline|L680-L686|proof:1370-1376|0|0|0|8|5|0|0|0|0/0|0/0|1269 (7,32,32)|
|r42_krey64f_init|inline|L688-L734|proof:1378-1424|1|0|11|7|27|0|1|0|0/0|0/0|3 (1,320,0)|
|r42_krey64f_step|inline|L736-L768|proof:1426-1458|0|0|13|5|17|0|0|0|0/0|0/0|582 (2,64,64)|
|r42_krey64f_draw_120|inline|L770-L773|proof:1460-1463|0|0|0|1|0|0|0|0|0/0|0/0|3 (1,192,0)|
|r42_unpack_120_cfg4_p0|inline|L775-L784|proof:1465-1474|0|0|0|34|34|0|0|0|0/0|0/0|3 (1,512,0)|
|c2w_rr|inline|L854-L854|proof:1544-1544|0|1|0|0|1|0|0|0|0/0|0/0|1554 (6,64,32)|
|c2w_S0|inline|L855-L855|proof:1545-1545|0|0|2|0|0|0|0|0|0/0|0/0|2829 (15,32,32)|
|c2w_S1|inline|L856-L856|proof:1546-1546|0|0|2|0|0|0|0|0|0/0|0/0|1269 (7,32,32)|
|c2w_S0_d3|inline|L858-L861|proof:1548-1551|0|0|0|0|2|0|0|0|0/0|0/0|1074 (6,32,32)|
|c2w_S1_d3|inline|L862-L865|proof:1552-1555|0|0|0|0|2|0|0|0|0/0|0/0|879 (5,32,32)|
|c2w_ch|inline|L866-L866|proof:1556-1556|0|0|2|1|0|0|0|0|0/0|0/0|1260 (4,96,32)|
|c2w_chx|inline|L867-L867|proof:1557-1557|0|0|1|1|0|0|0|0|0/0|0/0|486 (2,96,32)|
|c2w_mjx|inline|L868-L868|proof:1558-1558|0|0|1|1|0|0|0|0|0/0|0/0|5130 (14,96,32)|
|c2w_csa32|inline|L870-L875|proof:1560-1565|0|0|4|1|0|0|0|0|0/0|0/0|3 (1,224,0)|
|c2w_csa32_z|inline|L876-L881|proof:1566-1571|0|0|4|1|0|0|0|0|0/0|0/0|0 (0,224,0)|
|c2w_add2|inline|L882-L882|proof:1572-1572|1|0|0|0|0|0|0|0|0/0|0/0|1554 (6,64,32)|
|c2w_add2_z|inline|L883-L883|proof:1573-1573|1|0|0|0|0|0|0|0|0/0|0/0|99 (1,64,32)|
|c2w_sub2|inline|L884-L884|proof:1574-1574|0|1|0|0|0|0|0|0|0/0|0/0|19596 (68,64,32)|
|c2w_add3|inline|L885-L887|proof:1575-1577|0|0|0|0|0|0|0|0|0/0|0/0|486 (2,96,32)|
|c2w_sub_k|inline|L888-L888|proof:1578-1578|0|1|0|0|0|0|0|0|0/0|0/0|1554 (6,64,32)|
|c2w_cb_add|inline|L890-L898|proof:1580-1588|1|0|3|4|0|1|1|0|0/0|0/0|2034 (6,96,32)|
|c2w_cb_sub|inline|L899-L907|proof:1589-1597|1|0|5|3|1|1|1|0|0/0|0/0|7452 (20,96,32)|
|c2w_add_hi3|inline|L909-L912|proof:1599-1602|1|0|0|2|1|0|0|0|0/0|0/0|2808 (8,96,32)|
|c2w_sub_hi3|inline|L913-L916|proof:1603-1606|0|1|0|2|1|0|0|0|0/0|0/0|5130 (14,96,32)|
|c2w_add2_ci|inline|L918-L926|proof:1608-1616|1|1|5|5|2|1|1|0|0/0|0/0|2415 (5,160,32)|
|c2w_sub2_ci|inline|L928-L936|proof:1618-1626|1|1|7|5|2|1|1|0|0/0|0/0|10521 (19,160,32)|
|c2w_sub_sum2_ci|inline|L937-L941|proof:1627-1631|0|0|0|0|0|0|0|0|0/0|0/0|966 (2,256,32)|
|bool_eval_outer_r42_c2w_hoist|inline|L962-L1168|proof:1652-1858|0|2|27|32|38|0|0|0|0/0|0/0|3 (1,256,0)|
|bool_eval_outer_r42_c2w_step|inline|L1170-L1278|proof:1860-1968|0|0|56|74|11|0|0|0|0/0|0/0|1545 (3,256,0)|
|bool_eval_eq17_tail_r42_c2w|inline|L1280-L1285|proof:1970-1975|0|0|0|0|0|0|0|0|0/0|0/0|3 (1,128,0)|
|pprev_rr32|static|L1293-L1293|proof:1983-1983|0|1|0|0|1|0|0|0|0/0|0/0|390 (2,64,32)|
|pprev_s0|static|L1294-L1294|proof:1984-1984|0|0|2|0|0|0|0|0|0/0|0/0|489 (3,32,32)|
|pprev_s0T|static|L1295-L1295|proof:1985-1985|0|0|2|0|2|0|0|0|0/0|0/0|99 (1,32,32)|
|pprev_ds0_add|static|L1296-L1296|proof:1986-1986|1|1|0|0|0|0|0|0|0/0|0/0|99 (1,64,32)|
|pprev_pop32|static|L1298-L1303|proof:1988-1993|2|1|0|4|0|0|0|0|0/0|0/0|489 (3,32,32)|
|pprev_init_s0lin|static|L1311-L1331|proof:2001-2021|7|0|2|6|1|2|8|0|12/12|9/9|3 (1,128,0)|
|pprev_s0inv|static|L1333-L1337|proof:2023-2027|1|0|0|2|1|0|1|0|0/0|0/0|99 (1,32,32)|
|pprev_add_eq|static|L1339-L1356|proof:2029-2046|0|1|2|4|2|1|1|1|0/0|0/0|582 (2,128,32)|
|pprev_rref_cleanup|static|L1358-L1372|proof:2048-2062|2|1|2|5|0|0|2|0|0/0|0/0|3 (1,64,0)|
|pp_derive_f6_aff_table_rev|static|L1374-L1523|proof:2064-2213|32|7|9|39|10|11|29|1|25/25|35/35|99 (1,576,32)|
|dc7w14_rr|always_inline|L1558-L1558|proof:2248-2248|0|1|0|0|1|0|0|0|0/0|0/0|0 (52,64,32)|
|dc7w14_S0|always_inline|L1559-L1559|proof:2249-2249|0|0|2|0|0|0|0|0|0/0|0/0|0 (41,32,32)|
|dc7w14_S1|always_inline|L1560-L1560|proof:2250-2250|0|0|2|0|0|0|0|0|0/0|0/0|0 (41,32,32)|
|dc7w14_s0|always_inline|L1561-L1561|proof:2251-2251|0|0|2|0|0|0|0|0|0/0|0/0|0 (30,32,32)|
|dc7w14_s1|always_inline|L1562-L1562|proof:2252-2252|0|0|2|0|0|0|0|0|0/0|0/0|0 (30,32,32)|
|dc7w14_ch|always_inline|L1563-L1563|proof:2253-2253|0|0|2|1|0|0|0|0|0/0|0/0|0 (39,96,32)|
|dc7w14_chx|always_inline|L1564-L1564|proof:2254-2254|0|0|1|1|0|0|0|0|0/0|0/0|0 (1,96,32)|
|dc7w14_maj_x|always_inline|L1565-L1565|proof:2255-2255|0|0|2|1|0|0|0|0|0/0|0/0|0 (24,160,32)|
|dc7w14_fa1|always_inline|L1566-L1566|proof:2256-2256|0|0|4|1|0|0|0|0|0/0|0/0|0 (6,224,0)|
|dc7w14_ha1|always_inline|L1567-L1567|proof:2257-2257|0|0|1|1|0|0|0|0|0/0|0/0|0 (11,192,0)|
|dc7w14_csa32|always_inline|L1568-L1568|proof:2258-2258|0|0|4|1|0|0|0|0|0/0|0/0|0 (2,224,0)|
|dc7w14_csa32_c0z|always_inline|L1569-L1569|proof:2259-2259|0|0|4|1|0|0|0|0|0/0|0/0|0 (2,224,0)|
|dc7w14_sub32|always_inline|L1570-L1570|proof:2260-2260|0|1|0|0|0|0|0|0|0/0|0/0|0 (1,64,32)|
|dc7w14_add32|always_inline|L1571-L1571|proof:2261-2261|1|0|0|0|0|0|0|0|0/0|0/0|0 (33,64,32)|
|dc7w14_add32_lsb0|always_inline|L1572-L1572|proof:2262-2262|1|0|0|0|0|0|0|0|0/0|0/0|0 (3,64,32)|
|dc7w14_add3v|always_inline|L1573-L1573|proof:2263-2263|0|0|0|0|0|0|0|0|0/0|0/0|0 (32,96,32)|
|dc7w14_add4v|always_inline|L1574-L1574|proof:2264-2264|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,128,32)|
|dc7w14_add3_k_c|always_inline|L1575-L1575|proof:2265-2265|0|0|2|2|1|0|0|0|0/0|0/0|0 (1,128,32)|
|dc7w14_add4_k_sp|static|L1577-L1617|proof:2267-2307|13|2|8|6|3|42|7|2|0/0|0/0|12249 (19,192,32)|
|dc7w14_add3_sp|static|L1619-L1643|proof:2309-2333|7|1|3|4|2|16|5|0|0/0|0/0|1065 (3,128,32)|
|dc7w14_add7_k_r40|static|L1645-L1689|proof:2335-2379|18|67|8|26|3|191|10|67|0/0|0/0|99 (1,224,32)|
|dc7w14_add2_bm|static|L1691-L1702|proof:2381-2392|1|0|4|4|1|3|1|1|0/0|0/0|1260 (4,96,32)|
|dc7w14_add2_lo|static|L1704-L1715|proof:2394-2405|1|0|1|3|1|2|2|0|0/0|0/0|681 (3,64,32)|
|dc7w14_add_top_c|static|L1717-L1729|proof:2407-2419|1|0|5|3|6|2|1|0|0/0|0/0|390 (2,64,32)|
|dc7w14_add_const_lo|static|L1731-L1742|proof:2421-2432|1|0|4|2|7|0|3|1|0/0|0/0|99 (1,64,32)|
|dc7w14_prop_init0|static|L1767-L1775|proof:2457-2465|2|0|4|6|2|1|2|1|0/0|0/0|2325 (7,128,0)|
|dc7w14_prop_init0_bm|static|L1777-L1788|proof:2467-2478|4|0|5|5|10|3|1|1|0/0|0/0|1935 (5,160,0)|
|dc7w14_prop_init0_3k|static|L1790-L1801|proof:2480-2491|2|0|8|9|6|0|2|0|0/0|0/0|486 (2,160,0)|
|dc7w14_prop_step|static|L1803-L1837|proof:2493-2527|1|0|26|17|1|0|8|0|0/0|0/0|365352 (632,192,0)|
|dc7w14_prop3k_step|static|L1839-L1878|proof:2529-2568|2|0|37|29|1|0|7|2|0/0|0/0|72378 (126,192,0)|
|dc7v3_z16w14_init_b0|always_inline|L1880-L1888|proof:2570-2578|7|14|0|0|0|0|0|0|0/0|0/0|0 (1,1152,0)|
|dc7v3_z16w14_lin_from_w15lo|static|L1890-L1901|proof:2580-2591|0|0|4|0|0|0|0|0|0/0|0/0|3 (1,96,0)|
|dc7v3_z16w14_hoist_sh|static|L1903-L1919|proof:2593-2609|0|0|2|2|0|0|0|0|0/0|0/0|3 (1,224,0)|
|dc7w14_add_flip1|static|L1921-L1929|proof:2611-2619|1|0|5|2|0|1|3|2|0/0|0/0|1740 (4,192,0)|
|dc7w14_gray_step|static|L1931-L1950|proof:2621-2640|0|0|18|5|0|0|0|0|0/0|0/0|3087 (5,256,0)|
|dc7v3_z16w14_gray32_update|static|L1952-L1968|proof:2642-2658|0|0|1|16|9|5|0|0|0/0|0/0|3 (1,256,0)|
|dc7w14_flip_b|always_inline|L1970-L1990|proof:2660-2680|0|0|48|0|0|0|0|0|0/0|0/0|0 (120,96,0)|
|dc7w14_sflip_gap|always_inline|L1992-L1996|proof:2682-2686|1|0|2|2|1|0|1|0|0/0|0/0|0 (9,256,0)|
|dc7w14_sflip_hit|always_inline|L1997-L2000|proof:2687-2690|0|0|7|2|1|0|0|0|0/0|0/0|0 (7,288,0)|
|dc7w14_r16_b31|static|L2002-L2018|proof:2692-2708|0|0|9|12|4|0|0|0|0/0|0/0|23904 (32,256,0)|
|dc7w14_r16_step|static|L2020-L2142|proof:2710-2832|17|1|103|127|12|3|18|4|0/0|0/0|34653 (31,384,0)|
|dc7v3_z16w14_eval_lane_from_r16|static|L2149-L2188|proof:2839-2878|0|0|2|2|4|0|0|0|0/0|0/0|151392 (64,800,0)|
|dc7v3_z16w14_build_trees|static|L2216-L2246|proof:2906-2936|0|0|0|3|0|0|0|0|0/0|0/0|3 (1,128,0)|
|dc7v3_z16w14_make_bh|static|L2418-L2431|proof:3108-3121|117|0|2|32|32|0|0|0|0/0|0/0|3 (1,64,0)|
|S0|always_inline|L2433-L2433|proof:3123-3123|0|0|2|0|3|0|0|0|0/0|0/0|0 (40,32,32)|
|S1|always_inline|L2433-L2433|proof:3123-3123|0|0|2|0|3|0|0|0|0/0|0/0|0 (55,32,32)|
|rl32_1|always_inline|L2433-L2433|proof:3123-3123|0|0|0|0|1|0|0|0|0/0|0/0|0 (39,32,32)|
|rr32_1|always_inline|L2433-L2433|proof:3123-3123|0|0|0|0|1|0|0|0|0/0|0/0|0 (26,32,32)|
|s0|always_inline|L2433-L2433|proof:3123-3123|0|0|2|0|2|0|0|0|0/0|0/0|0 (126,32,32)|
|s1|always_inline|L2433-L2433|proof:3123-3123|0|0|2|0|2|0|0|0|0/0|0/0|0 (65,32,32)|
|CH|always_inline|L2434-L2434|proof:3124-3124|0|0|2|1|0|0|0|0|0/0|0/0|0 (34,96,32)|
|MAJ|always_inline|L2434-L2434|proof:3124-3124|0|0|0|2|2|0|0|0|0/0|0/0|0 (30,96,32)|
|bit_u64_const|always_inline|L2434-L2435|proof:3124-3125|0|0|0|7|0|0|0|6|0/0|0/0|0 (1,96,32)|
|ds0_add|always_inline|L2434-L2434|proof:3124-3124|1|1|0|0|0|0|0|0|0/0|0/0|0 (34,64,32)|
|ds1_add|always_inline|L2434-L2434|proof:3124-3124|1|1|0|0|0|0|0|0|0/0|0/0|0 (20,64,32)|
|sha256_round|always_inline|L2435-L2435|proof:3125-3125|7|0|0|0|0|0|0|0|0/0|0/0|0 (80,576,0)|
|bool_turboshake128_1344|always_inline|L2459-L2462|proof:3149-3152|0|0|882|300|348|0|0|0|0/0|0/0|0 (1,512,0)|
|turboshake128_init_coins|noinline|L2462-L2463|proof:3152-3153|0|0|0|0|4|0|0|0|0/0|0/0|3 (1,256,0)|
|turboshake128_block_1344|noinline|L2463-L2464|proof:3153-3154|4|0|0|2|0|3|0|0|0/0|0/0|6 (2,0,0)|
|compress42_reg|noinline|L2469-L2480|proof:3159-3170|86|0|0|0|0|0|0|0|0/0|0/0|6921 (3,768,256)|
|store_u32_be|always_inline|L2480-L2480|proof:3170-3170|0|0|0|0|0|0|0|0|0/0|0/4|0 (64,96,0)|
|bool_S0_64|always_inline|L2482-L2482|proof:3172-3172|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_bit_flip1|always_inline|L2482-L2482|proof:3172-3172|0|0|1|0|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_eq4_1|always_inline|L2482-L2482|proof:3172-3172|0|0|0|2|2|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_inc14|always_inline|L2482-L2482|proof:3172-3172|1|0|0|1|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_inc15|always_inline|L2482-L2482|proof:3172-3172|1|0|0|1|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_inc16|always_inline|L2482-L2482|proof:3172-3172|1|0|0|1|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_lfsr4|always_inline|L2482-L2482|proof:3172-3172|0|0|1|2|1|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_S1_64|always_inline|L2483-L2483|proof:3173-3173|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_el15_from_er15|always_inline|L2489-L2489|proof:3179-3179|0|0|1|0|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_inc19|always_inline|L2489-L2489|proof:3179-3179|1|0|0|1|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_inc28|always_inline|L2489-L2489|proof:3179-3179|1|0|0|1|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_inc29|always_inline|L2489-L2489|proof:3179-3179|1|0|0|1|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_inc36|always_inline|L2489-L2489|proof:3179-3179|1|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,64)|
|bool_s1_el15_from_er15|always_inline|L2489-L2489|proof:3179-3179|0|0|1|0|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_f13_step_k|always_inline|L2490-L2492|proof:3180-3182|0|0|38|38|11|0|0|0|0/0|0/0|0 (64,96,32)|
|bool_f13_step_0|always_inline|L2492-L2492|proof:3182-3182|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_1|always_inline|L2493-L2493|proof:3183-3183|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_2|always_inline|L2493-L2493|proof:3183-3183|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_0|always_inline|L2493-L2493|proof:3183-3183|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_1|always_inline|L2493-L2493|proof:3183-3183|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_2|always_inline|L2493-L2493|proof:3183-3183|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_3|always_inline|L2494-L2494|proof:3184-3184|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_4|always_inline|L2494-L2494|proof:3184-3184|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_5|always_inline|L2494-L2494|proof:3184-3184|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_3|always_inline|L2494-L2494|proof:3184-3184|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_4|always_inline|L2494-L2494|proof:3184-3184|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_6|always_inline|L2495-L2495|proof:3185-3185|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_7|always_inline|L2495-L2495|proof:3185-3185|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_5|always_inline|L2495-L2495|proof:3185-3185|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_6|always_inline|L2495-L2495|proof:3185-3185|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_7|always_inline|L2495-L2495|proof:3185-3185|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_10|always_inline|L2496-L2496|proof:3186-3186|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_8|always_inline|L2496-L2496|proof:3186-3186|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_9|always_inline|L2496-L2496|proof:3186-3186|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_8|always_inline|L2496-L2496|proof:3186-3186|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_9|always_inline|L2496-L2496|proof:3186-3186|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_11|always_inline|L2497-L2497|proof:3187-3187|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_12|always_inline|L2497-L2497|proof:3187-3187|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_10|always_inline|L2497-L2497|proof:3187-3187|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_11|always_inline|L2497-L2497|proof:3187-3187|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_12|always_inline|L2497-L2497|proof:3187-3187|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_13|always_inline|L2498-L2498|proof:3188-3188|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_14|always_inline|L2498-L2498|proof:3188-3188|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_15|always_inline|L2498-L2498|proof:3188-3188|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_13|always_inline|L2498-L2498|proof:3188-3188|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_14|always_inline|L2498-L2498|proof:3188-3188|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_16|always_inline|L2499-L2499|proof:3189-3189|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_17|always_inline|L2499-L2499|proof:3189-3189|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_15|always_inline|L2499-L2499|proof:3189-3189|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_16|always_inline|L2499-L2499|proof:3189-3189|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_17|always_inline|L2499-L2499|proof:3189-3189|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_18|always_inline|L2500-L2500|proof:3190-3190|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_19|always_inline|L2500-L2500|proof:3190-3190|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_20|always_inline|L2500-L2500|proof:3190-3190|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_18|always_inline|L2500-L2500|proof:3190-3190|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_19|always_inline|L2500-L2500|proof:3190-3190|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_21|always_inline|L2501-L2501|proof:3191-3191|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_22|always_inline|L2501-L2501|proof:3191-3191|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_20|always_inline|L2501-L2501|proof:3191-3191|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_21|always_inline|L2501-L2501|proof:3191-3191|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_22|always_inline|L2501-L2501|proof:3191-3191|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_23|always_inline|L2502-L2502|proof:3192-3192|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_24|always_inline|L2502-L2502|proof:3192-3192|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_25|always_inline|L2502-L2502|proof:3192-3192|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_23|always_inline|L2502-L2502|proof:3192-3192|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_24|always_inline|L2502-L2502|proof:3192-3192|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_26|always_inline|L2503-L2503|proof:3193-3193|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_27|always_inline|L2503-L2503|proof:3193-3193|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_25|always_inline|L2503-L2503|proof:3193-3193|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_26|always_inline|L2503-L2503|proof:3193-3193|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_27|always_inline|L2503-L2503|proof:3193-3193|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_28|always_inline|L2504-L2504|proof:3194-3194|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_29|always_inline|L2504-L2504|proof:3194-3194|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_30|always_inline|L2504-L2504|proof:3194-3194|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_28|always_inline|L2504-L2504|proof:3194-3194|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_29|always_inline|L2504-L2504|proof:3194-3194|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_31|always_inline|L2505-L2505|proof:3195-3195|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_30|always_inline|L2505-L2505|proof:3195-3195|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_f13_step_w_31|always_inline|L2505-L2505|proof:3195-3195|0|0|0|1|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bw_lsb_step_u32|always_inline|L2510-L2513|proof:3200-3203|0|0|10|32|20|1|0|8|0/0|0/0|0 (4,384,64)|
|bw_lsb_rev_step_u32|always_inline|L2514-L2518|proof:3204-3208|0|0|8|49|21|1|0|8|0/0|0/0|0 (2,384,64)|
|bw_step1_free_u32|always_inline|L2518-L2520|proof:3208-3210|0|0|4|23|3|0|0|13|0/0|0/0|0 (1,480,480)|
|bw_stream_init|always_inline|L2520-L2521|proof:3210-3211|0|0|2|4|0|0|0|0|0/0|0/0|0 (1,416,480)|
|bitwave_lsb_exists_full|noinline|L2521-L2523|proof:3211-3213|1|0|0|0|0|1|1|1|0/0|0/0|1446 (2,416,32)|
|extract_lsbeq_fiber|noinline|L2523-L2558|proof:3213-3248|28|9|14|83|14|11|18|29|4/5|5/7|2022 (2,608,32)|
|find_rch_all|noinline|L2559-L2602|proof:3249-3292|17|22|6|61|10|14|10|0|7/10|7/12|1350 (2,384,32)|
|scan_ch_s0_all|noinline|L2602-L2647|proof:3292-3337|40|21|12|43|17|5|22|0|24/25|16/19|1350 (2,384,32)|
|count_f7_v16|noinline|L2648-L2664|proof:3338-3354|4|3|0|11|5|18|2|3|9/9|0/0|483 (1,96,160)|
|verify_phase1_core_r42|noinline|L2665-L2684|proof:3355-3374|96|36|30|38|47|8|0|2|4/170|0/74|867 (1,256,288)|
|phase1_close_f14_survivor|noinline|L2685-L2854|proof:3375-3544|67|155|6|33|2|17|25|3|19/74|0/0|99 (1,0,32)|
|pp_popcnt32|always_inline|L2854-L2854|proof:3544-3544|4|1|0|5|0|0|0|0|0/0|0/0|0 (11,32,32)|
|pp_xs32|always_inline|L2854-L2854|proof:3544-3544|0|0|3|0|0|0|0|0|0/0|0/0|0 (12,32,32)|
|pp_naf_wt32|noinline|L2855-L2859|proof:3545-3549|5|3|0|4|0|0|2|1|0/0|0/0|99 (1,32,32)|
|pp_signed_from_mask|noinline|L2859-L2862|proof:3549-3552|2|1|0|2|0|0|1|0|0/0|0/0|972 (4,64,32)|
|pp_hash|always_inline|L2862-L2862|proof:3552-3552|2|0|3|0|0|0|0|0|0/0|0/0|0 (6,32,32)|
|pp_s0inv_ch|noinline|L2862-L2862|proof:3552-3552|1|0|0|2|1|0|1|0|0/0|0/0|99 (1,32,32)|
|pp_x3_get|noinline|L2862-L2864|proof:3552-3554|2|0|0|2|0|1|1|0|3/3|0/0|294 (2,32,32)|
|pp_y3_get|noinline|L2864-L2866|proof:3554-3556|2|0|0|2|0|1|1|0|3/3|0/0|294 (2,32,32)|
|pp_enum_dg|noinline/rec|L2867-L2873|proof:3557-3563|6|0|1|3|1|5|1|0|0/0|0/0|2994 (6,160,32)|
|pp_f14_exact_sat|noinline|L2874-L2887|proof:3564-3577|7|1|4|21|3|4|3|0|3/3|4/4|99 (1,128,32)|
|pp_find_w14_wit|noinline|L2888-L2888|proof:3578-3578|8|1|5|24|4|6|4|0|6/6|4/4|1554 (6,64,32)|
|pp_sm64|always_inline|L2906-L2910|proof:3596-3600|1|0|3|0|0|0|0|0|0/0|0/0|0 (0,64,64)|
|pp_add_c|always_inline|L2911-L2917|proof:3601-3607|2|0|1|4|2|2|1|0|0/0|0/0|0 (4,192,32)|
|pp_gadd64|always_inline|L2918-L2922|proof:3608-3612|1|1|1|2|0|1|1|1|0/0|0/0|0 (4,64,32)|
|pp_prop0|always_inline|L2923-L2943|proof:3613-3633|16|4|3|27|15|6|18|0|0/0|0/0|0 (4,384,32)|
|pp_solve_fv6_cube|noinline|L2944-L2984|proof:3634-3674|16|1|3|18|11|3|13|5|12/12|6/13|2700 (4,256,32)|
|pp_find_ds0_wit_exact|noinline|L2985-L3018|proof:3675-3708|12|1|3|14|6|4|10|1|10/10|6/13|2427 (9,64,32)|
|pp_derive_tsh_table|noinline|L3020-L3041|proof:3710-3731|42|12|0|6|1|0|4|5|1/1|30/30|3 (1,0,0)|
|pp_derive_f6_aff_table|noinline|L3042-L3053|proof:3732-3743|7|3|0|5|0|0|2|1|1/1|1/1|3 (1,0,0)|
|preprocess_derive_05fe_constants|noinline|L3054-L3194|proof:3744-3884|107|57|24|107|46|59|110|10|30/55|26/44|3 (1,0,0)|
|v10_nd_get|always_inline|L3231-L3231|proof:3921-3921|0|0|0|0|0|0|0|0|0/0|0/0|0 (4,96,192)|
|v10_nd_set|always_inline|L3232-L3232|proof:3922-3922|0|0|0|0|0|0|0|0|0/0|0/0|0 (1,288,0)|
|v10_nd64_get|always_inline|L3233-L3233|proof:3923-3923|0|0|0|0|0|0|0|0|0/0|0/0|0 (4,96,192)|
|v10_nd64_set|always_inline|L3234-L3234|proof:3924-3924|0|0|0|0|0|0|0|0|0/0|0/0|0 (3,288,0)|
|v10_ed_get|always_inline|L3235-L3252|proof:3925-3942|0|0|0|0|0|0|0|0|0/0|0/0|0 (1,96,96)|
|v10_ed_set|always_inline|L3253-L3270|proof:3943-3960|0|0|0|0|0|0|0|0|0/0|0/0|0 (1,192,0)|
|v10_sl_pick|always_inline|L3271-L3271|proof:3961-3961|0|0|0|33|0|0|0|0|0/0|0/0|0 (2,96,64)|
|v10_sl_zero|always_inline|L3272-L3272|proof:3962-3962|0|0|0|0|0|0|0|0|0/0|0/0|0 (1,64,0)|
|v10_slot_touch|always_inline|L3273-L3273|proof:3963-3963|0|0|0|0|1|1|0|0|0/0|0/0|0 (1,112,32)|
|v10_pick_arm|static|L3274-L3293|proof:3964-3983|0|0|0|19|0|0|0|0|0/0|0/0|1359 (5,32,64)|
|v10_ci_wt_q20|always_inline|L3294-L3294|proof:3984-3984|0|0|0|0|0|0|0|0|0/0|0/0|0 (1,32,32)|
|v10_exact_sh|always_inline|L3296-L3302|proof:3986-3992|3|5|0|0|0|0|0|6|0/0|0/0|0 (1,128,32)|
|v10_ck_bit|always_inline|L3303-L3303|proof:3993-3993|0|0|0|0|0|0|0|0|0/0|0/0|0 (4,32,32)|
|v10_arm_id|always_inline|L3304-L3308|proof:3994-3998|5|0|0|0|0|2|1|0|0/0|0/0|0 (1,96,32)|
|v10_bk32|always_inline|L3309-L3309|proof:3999-3999|0|0|2|1|0|0|0|0|0/0|0/0|0 (1,16,32)|
|v10_allow_g|always_inline|L3310-L3310|proof:4000-4000|0|0|0|0|0|0|0|0|0/0|0/0|0 (1,32,32)|
|v10_mupd_g|always_inline|L3311-L3311|proof:4001-4001|0|0|0|0|0|0|0|0|0/0|0/0|0 (1,32,32)|
|v10_bm|always_inline|L3312-L3312|proof:4002-4002|0|0|0|0|0|0|0|0|0/0|0/0|0 (3,32,32)|
|v10_w14_8|always_inline|L3313-L3313|proof:4003-4003|0|0|0|0|0|0|0|0|0/0|0/0|0 (7,32,32)|
|v10_is_const_u|always_inline|L3314-L3314|proof:4004-4004|0|0|0|0|9|11|0|0|0/0|0/0|0 (1,32,32)|
|v10_step_bok_disp|always_inline|L3315-L3332|proof:4005-4022|0|0|0|544|0|0|0|0|0/0|0/0|0 (3,224,32)|
|v10_tick_adv|always_inline|L3333-L3344|proof:4023-4034|0|0|2|2|1|0|0|0|0/0|0/0|0 (3,128,0)|
|v10_tick_mbf|always_inline|L3345-L3354|proof:4035-4044|0|0|0|0|0|16|0|0|0/0|0/0|0 (1,64,0)|
|v10_tick_moc|always_inline|L3355-L3366|proof:4045-4056|1|0|0|0|0|0|1|0|0/0|0/0|0 (1,32,0)|
|f13_leaf_v13|noinline|L3367-L3371|proof:4057-4061|1|2|1|0|2|0|1|0|0/0|0/0|3 (1,0,0)|
|v10_f13_step|always_inline|L3372-L3373|proof:4062-4063|0|0|0|13|0|0|0|0|0/0|0/0|0 (4,96,32)|
|v10_f13_b0|always_inline|L3374-L3375|proof:4064-4065|0|0|0|13|0|0|0|0|0/0|0/0|0 (1,128,32)|
|v10_f13_b2|always_inline|L3376-L3377|proof:4066-4067|0|0|0|13|0|0|0|0|0/0|0/0|0 (3,192,32)|
|v10_tick_d3u|always_inline|L3378-L3380|proof:4068-4070|0|0|0|0|0|0|0|0|0/0|0/0|0 (4,32,0)|
|v10_rec_d3|noinline/rec|L3381-L3391|proof:4071-4081|3|0|2|4|3|5|1|1|0/0|0/0|1551 (5,128,0)|
|v10_rec_b13_16|noinline/rec|L3392-L3396|proof:4082-4086|1|0|2|1|0|1|1|0|0/0|0/0|1161 (3,192,0)|
|v10_rec_grp|noinline/rec|L3397-L3412|proof:4087-4102|1|2|4|4|0|2|1|7|2/2|0/0|1551 (5,128,0)|
|v10_rec_all8|noinline/rec|L3413-L3430|proof:4103-4120|1|0|6|7|0|3|1|2|0/0|0/0|1458 (6,96,0)|
|v10_eval_dc5|noinline|L3431-L3464|proof:4121-4154|5|25|13|13|8|0|4|1|0/1|0/0|3 (1,224,0)|
|v10_check_partial|always_inline|L3465-L3485|proof:4155-4175|0|0|33|56|0|19|18|0|0/0|0/0|0 (2,160,32)|
|v10_bw_jump|static/rec|L3486-L3518|proof:4176-4208|0|2|8|54|7|6|10|3|0/0|0/0|1158 (2,384,0)|
|v10_dfs_step|static/rec|L3519-L3651|proof:4209-4341|38|13|87|136|143|98|36|24|0/0|0/0|18450 (14,472,0)|
|v10_run_outer_u3m|noinline|L3652-L3690|proof:4342-4380|17|2|3|25|11|9|13|9|0/0|0/0|300 (4,32,0)|
|r42_v10_core_score|always_inline|L3691-L3729|proof:4381-4419|3|0|0|2|1|5|1|3|1/1|0/0|0 (1,0,64)|
|phase1_run_subwindow|noinline|L3731-L3762|proof:4421-4452|1|0|0|0|12|0|9|0|0/0|0/0|3 (1,0,0)|
|phase1_run_window|noinline|L3764-L3768|proof:4454-4458|1|0|0|0|1|0|2|0|0/0|0/0|99 (1,0,32)|
|v10_copy_sib|noinline|L3769-L3780|proof:4459-4470|0|0|0|0|0|0|0|0|0/0|0/0|18192 (48,128,0)|
|phase1_collect_routeB_cores|noinline|L3781-L3791|proof:4471-4481|2|0|0|2|1|2|6|0|0/0|0/0|99 (1,0,32)|
|bool_add_const32_k|always_inline|L3793-L3793|proof:4483-4483|1|0|0|0|0|0|0|0|0/0|0/0|0 (0,64,32)|
|bool_s0_61|always_inline|L3793-L3793|proof:4483-4483|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_s1_54|always_inline|L3793-L3793|proof:4483-4483|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,32,32)|
|bool_ctz64|always_inline|L3794-L3802|proof:4484-4492|0|1|0|7|6|6|0|0|0/0|0/0|0 (0,64,32)|
|confirm_full_r42|noinline|L3803-L3871|proof:4493-4561|42|40|22|19|24|21|2|4|0/4|0/0|99 (1,1312,32)|
|confirm_candidate_r42|noinline|L3872-L3882|proof:4562-4572|13|32|0|0|0|1|0|0|0/0|0/0|99 (1,768,32)|
|r42_v7_load_sib|noinline|L3883-L3917|proof:4573-4607|0|0|0|0|0|0|0|0|0/0|0/0|102 (2,32,0)|
|r42_v7_a3_step|always_inline|L3918-L3923|proof:4608-4613|11|0|0|11|1|0|1|0|0/0|0/0|0 (5,480,0)|
|r42_v7_w6_step|always_inline|L3924-L3931|proof:4614-4621|7|0|3|11|1|0|1|0|0/0|0/0|0 (120,480,0)|
|r42_v7_check_aff_inc_s|always_inline|L3932-L3935|proof:4622-4625|0|0|0|8|0|2|2|0|0/0|0/0|0 (96,112,32)|
|r42_v7_t8_post_f6|always_inline|L3936-L3944|proof:4626-4634|1|1|0|5|2|7|2|0|0/0|0/0|0 (24,704,32)|
|r42_v8b_eval_lane_dc8|noinline|L3951-L3961|proof:4641-4651|48|24|2|97|96|24|124|0|0/0|0/0|115200 (64,576,32)|
|run_window_r42|noinline|L3966-L3983|proof:4656-4673|6|0|65|9|0|3|27|24|0/15|0/0|99 (1,0,32)|
|phase2_online_r42|noinline|L3984-L3998|proof:4674-4688|3|0|0|2|1|2|5|0|0/0|0/0|99 (1,0,32)|
|r42_dw7z_32br_attack|extern|L3999-L4005|proof:4689-4695|0|0|0|0|0|0|0|0|0/0|0/0|0 (0,256,32)|
|**TOTAL (280 fns)**|—|—|—|1071|590|2081|2834|1294|705|640|297|176/447|149/269|1011477|

### Table SC-2: 64-Bit Integer Operation Split (Subset of Table SC-1)
|Function|Proof Anchor|add64|sub64|xor64|and64|or64|eq64|cmp64|sel64|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|r42_v7_ring64x64_u64_tick|proof:1040-1043|1|0|0|2|2|0|1|0|
|r42_v5c_ring64x64_tick|proof:1059-1061|1|0|0|2|2|0|0|0|
|r42s_step_adv_db16|proof:1171-1215|0|0|40|11|6|0|0|21|
|r42s_f13_b0_joint_30|proof:1252-1284|0|0|0|0|2|0|0|0|
|r42s_f13_b2_joint|proof:1286-1323|0|0|0|0|2|0|0|0|
|r42s_s32_slot_touch|proof:1332-1346|0|0|0|0|1|1|0|0|
|r42_krey64f_init|proof:1378-1424|0|0|11|5|18|0|0|0|
|r42_krey64f_step|proof:1426-1458|0|0|13|5|17|0|0|0|
|r42_krey64f_draw_120|proof:1460-1463|0|0|0|1|0|0|0|0|
|r42_unpack_120_cfg4_p0|proof:1465-1474|0|0|0|34|9|0|0|0|
|c2w_csa32|proof:1560-1565|0|0|1|0|0|0|0|0|
|c2w_csa32_z|proof:1566-1571|0|0|1|0|0|0|0|0|
|bool_eval_outer_r42_c2w_hoist|proof:1652-1858|0|0|0|0|26|0|0|0|
|bool_eval_outer_r42_c2w_step|proof:1860-1968|0|0|40|8|8|0|0|0|
|pprev_add_eq|proof:2029-2046|0|0|2|1|2|0|0|0|
|pprev_rref_cleanup|proof:2048-2062|0|0|2|2|0|0|0|0|
|pp_derive_f6_aff_table_rev|proof:2064-2213|0|0|0|0|0|0|2|0|
|dc7w14_fa1|proof:2256-2256|0|0|2|0|0|0|0|0|
|dc7w14_ha1|proof:2257-2257|0|0|1|1|0|0|0|0|
|dc7w14_csa32|proof:2258-2258|0|0|1|0|0|0|0|0|
|dc7w14_csa32_c0z|proof:2259-2259|0|0|1|0|0|0|0|0|
|dc7w14_prop_step|proof:2493-2527|0|0|7|1|0|0|0|0|
|dc7w14_prop3k_step|proof:2529-2568|0|0|14|1|0|0|0|0|
|dc7v3_z16w14_init_b0|proof:2570-2578|6|14|0|0|0|0|0|0|
|dc7v3_z16w14_hoist_sh|proof:2593-2609|0|0|2|0|0|0|0|0|
|dc7w14_add_flip1|proof:2611-2619|0|0|1|0|0|0|0|0|
|dc7w14_gray_step|proof:2621-2640|0|0|2|0|0|0|0|0|
|dc7w14_flip_b|proof:2660-2680|0|0|16|0|0|0|0|0|
|dc7w14_sflip_hit|proof:2687-2690|0|0|1|0|1|0|0|0|
|dc7w14_r16_step|proof:2710-2832|0|0|2|2|0|0|0|1|
|dc7v3_z16w14_eval_lane_from_r16|proof:2839-2878|0|0|2|0|4|0|0|0|
|dc7v3_z16w14_build_trees|proof:2906-2936|0|0|0|3|0|0|0|0|
|sha256_round|proof:3125-3125|6|0|0|0|0|0|0|0|
|bool_turboshake128_1344|proof:3149-3152|0|0|882|300|348|0|0|0|
|turboshake128_block_1344|proof:3153-3154|4|0|0|2|0|3|0|0|
|bool_inc36|proof:3179-3179|1|0|0|1|0|0|0|0|
|bw_lsb_step_u32|proof:3200-3203|0|0|0|8|8|0|0|8|
|bw_lsb_rev_step_u32|proof:3204-3208|0|0|0|12|8|0|0|8|
|bw_step1_free_u32|proof:3208-3210|0|0|0|4|2|0|0|0|
|bitwave_lsb_exists_full|proof:3211-3213|0|0|0|0|0|1|0|1|
|extract_lsbeq_fiber|proof:3213-3248|1|0|1|6|3|3|6|0|
|find_rch_all|proof:3249-3292|2|0|0|0|0|1|2|0|
|scan_ch_s0_all|proof:3292-3337|1|0|0|0|0|0|0|0|
|phase1_close_f14_survivor|proof:3375-3544|0|0|0|0|0|1|12|0|
|pp_sm64|proof:3596-3600|1|0|3|0|0|0|0|0|
|pp_add_c|proof:3601-3607|0|0|0|0|2|0|0|0|
|pp_gadd64|proof:3608-3612|0|0|1|2|0|1|0|1|
|pp_solve_fv6_cube|proof:3634-3674|0|0|1|3|1|0|0|2|
|pp_find_ds0_wit_exact|proof:3675-3708|0|0|1|2|0|0|0|0|
|v10_sl_pick|proof:3961-3961|0|0|0|33|0|0|0|0|
|v10_slot_touch|proof:3963-3963|0|0|0|0|1|1|0|0|
|f13_leaf_v13|proof:4057-4061|0|0|0|0|0|0|1|0|
|v10_eval_dc5|proof:4121-4154|0|0|0|0|0|0|1|0|
|v10_dfs_step|proof:4209-4341|1|0|0|0|0|1|3|0|
|v10_run_outer_u3m|proof:4342-4380|1|0|0|0|0|1|0|0|
|r42_v10_core_score|proof:4381-4419|1|0|0|0|0|0|0|0|
|phase1_run_subwindow|proof:4421-4452|1|0|0|0|0|0|9|0|
|phase1_run_window|proof:4454-4458|1|0|0|0|0|0|2|0|
|phase1_collect_routeB_cores|proof:4471-4481|2|0|0|0|0|2|3|0|
|bool_ctz64|proof:4484-4492|0|1|0|7|6|6|0|0|
|r42_v7_t8_post_f6|proof:4626-4634|0|0|0|0|0|0|1|0|
|r42_v8b_eval_lane_dc8|proof:4641-4651|0|0|2|1|0|0|100|0|
|run_window_r42|proof:4656-4673|1|0|1|3|0|0|1|0|
|phase2_online_r42|proof:4674-4688|3|0|0|0|0|2|3|0|

### Table SC-3: Addressed-Memory Array & Dynamic Subscript Domain Map
> *Fill index-to-256b-word mapping and lane-selection/write-mask circuit justification for every row with `ab >= 10` or packed sub-words before submitting.*
|Array|Scope|Type|Len|ab|r (dyn/const)|w (dyn/const)|Decl Anchor|Accessing Functions|Sample Dynamic Indices|
|---|---|---|---:|---:|---:|---:|---:|---|---|
|g_pp_f6_am[1280]|global|u32 (32b)|1280|11|8/0|0/0|proof:1031-1031|phase1_close_f14_survivor|_tbi*8u+0u, _tbi*8u+1u, _tbi*8u+2u|
|g_pp_f6_ar[640]|global|u8 (8b)|640|10|4/0|0/0|proof:1030-1030|phase1_close_f14_survivor|_tbi*4u+0u, _tbi*4u+1u, _tbi*4u+2u|
|g_pp_f6_na[640]|global|u8 (8b)|640|10|4/0|0/0|proof:1029-1029|phase1_close_f14_survivor|_tbi*4u+0u, _tbi*4u+1u, _tbi*4u+2u|
|g_pp_x3_k[512]|global|u32 (32b)|512|9|1/0|2/0|proof:723-723|pp_x3_get, preprocess_derive_05fe_constants|sl, i|
|g_pp_x3_v[512]|global|u16 (16b)|512|9|3/0|2/0|proof:723-723|pp_x3_get, preprocess_derive_05fe_constants|sl, i|
|g_pp_f6_cnt[160]|global|u32 (32b)|160|8|1/0|1/0|proof:1032-1032|pp_derive_f6_aff_table, r42_v10_core_score|bi, b01*5u+si|
|g_pp_tsh_d7_0[160]|global|u32 (32b)|160|8|1/0|5/0|proof:758-758|count_f7_v16, pp_derive_tsh_table|idx, base+0u, base+1u|
|g_pp_tsh_d7_1[160]|global|u32 (32b)|160|8|1/0|5/0|proof:758-758|count_f7_v16, pp_derive_tsh_table|idx, base+0u, base+1u|
|g_pp_tsh_sh[160]|global|u32 (32b)|160|8|3/0|5/0|proof:758-758|count_f7_v16, phase1_close_f14_survivor, pp_derive_f6_aff_table, pp_derive_tsh_table|idx, sv.b01*5u+si, base+0u|
|g_pp_tsh_w6[160]|global|u32 (32b)|160|8|3/0|5/0|proof:758-758|count_f7_v16, pp_derive_tsh_table|idx, base+0u, base+1u|
|g_pp_tsh_w7_0[160]|global|u32 (32b)|160|8|1/0|5/0|proof:758-758|count_f7_v16, pp_derive_tsh_table|idx, base+0u, base+1u|
|g_pp_tsh_w7_1[160]|global|u32 (32b)|160|8|1/0|5/0|proof:758-758|count_f7_v16, pp_derive_tsh_table|idx, base+0u, base+1u|
|g_pp_x3[256]|global|u32 (32b)|256|8|3/0|1/0|proof:723-723|preprocess_derive_05fe_constants|j|
|g_pp_y3_k[256]|global|u32 (32b)|256|8|1/0|2/0|proof:723-723|pp_y3_get, preprocess_derive_05fe_constants|sl, i|
|g_pp_y3_v[256]|global|u16 (16b)|256|8|3/0|2/0|proof:723-723|pp_y3_get, preprocess_derive_05fe_constants|sl, i|
|g_r12_buf[256]|global|w256_u32_t (256b)|256|8|1/0|0/0|proof:1049-1049|phase1_close_f14_survivor|i12|
|basis[8x20]|pp_derive_f6_aff_table_rev|uint32_t (32b)|160|8|4/0|2/0|proof:2064-2064|pp_derive_f6_aff_table_rev|s|
|g_pp_y3[128]|global|u32 (32b)|128|7|4/0|1/0|proof:723-723|preprocess_derive_05fe_constants|k|
|g_s3_dp[128]|global|w256_u1_t (256b)|128|7|3/0|3/0|proof:1053-1053|scan_ch_s0_all|idx, init_s, (b<<3u)|s|
|g_s3_valid[128]|global|w256_u1_t (256b)|128|7|3/0|3/0|proof:1053-1053|scan_ch_s0_all|idx, (11u<<3u)|s, ((b+1u)<<3u)|ns|
|dp[33]|find_rch_all|u8 (8b)|33|6|2/1|1/1|proof:3249-3249|find_rch_all|i, i+1u|
|stk_a[33]|find_rch_all|u32 (32b)|33|6|1/1|1/1|proof:3249-3249|find_rch_all|sp+1u, sp|
|stk_s[33]|find_rch_all|u8 (8b)|33|6|1/0|1/1|proof:3249-3249|find_rch_all|sp, sp+1u|
|stk_w[33]|find_rch_all|u8 (8b)|33|6|1/0|2/1|proof:3249-3249|find_rch_all|sp, sp+1u|
|val[33]|find_rch_all|u8 (8b)|33|6|2/1|1/1|proof:3249-3249|find_rch_all|i+1u, i, sp+1u|
|g_s3_stk_acc[64]|global|w256_u32_t (256b)|64|6|1/1|1/1|proof:1053-1053|scan_ch_s0_all|sp|
|g_s3_stk_st[64]|global|w256_u8_t (256b)|64|6|1/0|1/1|proof:1053-1053|scan_ch_s0_all|sp|
|g_s3_stk_u[64]|global|w256_u8_t (256b)|64|6|1/0|2/1|proof:1053-1053|scan_ch_s0_all|sp|
|st_b[33]|pp_derive_f6_aff_table_rev|uint32_t (32b)|33|6|1/0|5/0|proof:2064-2064|pp_derive_f6_aff_table_rev|sp|
|st_c[33]|pp_derive_f6_aff_table_rev|uint32_t (32b)|33|6|1/0|5/0|proof:2064-2064|pp_derive_f6_aff_table_rev|sp|
|st_g[33]|pp_derive_f6_aff_table_rev|uint32_t (32b)|33|6|1/0|5/0|proof:2064-2064|pp_derive_f6_aff_table_rev|sp|
|stk_um[64]|pp_find_ds0_wit_exact|u32 (32b)|64|6|1/0|1/1|proof:3675-3675|pp_find_ds0_wit_exact|sp|
|stk_uv[64]|pp_find_ds0_wit_exact|u32 (32b)|64|6|1/0|1/1|proof:3675-3675|pp_find_ds0_wit_exact|sp|
|stk_zm[64]|pp_find_ds0_wit_exact|u32 (32b)|64|6|1/0|1/1|proof:3675-3675|pp_find_ds0_wit_exact|sp|
|stk_zv[64]|pp_find_ds0_wit_exact|u32 (32b)|64|6|1/0|1/1|proof:3675-3675|pp_find_ds0_wit_exact|sp|
|stk_um[64]|pp_solve_fv6_cube|u32 (32b)|64|6|1/0|1/1|proof:3634-3634|pp_solve_fv6_cube|sp|
|stk_uv[64]|pp_solve_fv6_cube|u32 (32b)|64|6|1/0|1/1|proof:3634-3634|pp_solve_fv6_cube|sp|
|stk_zm[64]|pp_solve_fv6_cube|u32 (32b)|64|6|1/0|1/1|proof:3634-3634|pp_solve_fv6_cube|sp|
|stk_zv[64]|pp_solve_fv6_cube|u32 (32b)|64|6|1/0|1/1|proof:3634-3634|pp_solve_fv6_cube|sp|
|g_ext_reach[32]|global|w256_u64_t (256b)|32|5|1/0|1/1|proof:1052-1052|extract_lsbeq_fiber|b+1u, b|
|g_ext_stk_su[32]|global|w256_u8_t (256b)|32|5|1/0|2/1|proof:1052-1052|extract_lsbeq_fiber|sp|
|g_ext_valid[32]|global|w256_u64_t (256b)|32|5|1/1|1/0|proof:1052-1052|extract_lsbeq_fiber|b, sp+1u|
|g_pp_s0inv_rows[32]|global|u32 (32b)|32|5|0/0|1/0|proof:731-731|preprocess_derive_05fe_constants|r|
|g_pp_wf_wit[32]|global|u32 (32b)|32|5|2/0|1/0|proof:724-724|count_f7_v16, pp_derive_tsh_table, preprocess_derive_05fe_constants|b01, bi|
|M[20]|pp_derive_f6_aff_table_rev|uint32_t (32b)|20|5|7/0|4/0|proof:2064-2064|pp_derive_f6_aff_table_rev|nr++, r, cr|
|acc[20]|pp_derive_f6_aff_table_rev|uint32_t (32b)|20|5|2/0|2/0|proof:2064-2064|pp_derive_f6_aff_table_rev|q|
|acc_r[20]|pp_derive_f6_aff_table_rev|uint8_t (8b)|20|5|1/0|2/0|proof:2064-2064|pp_derive_f6_aff_table_rev|q|
|fb[32]|pp_derive_f6_aff_table_rev|uint32_t (32b)|32|5|1/0|1/0|proof:2064-2064|pp_derive_f6_aff_table_rev|nf++, j|
|isp[20]|pp_derive_f6_aff_table_rev|uint32_t (32b)|20|5|1/0|2/0|proof:2064-2064|pp_derive_f6_aff_table_rev|q, cc, f|
|pivc[20]|pp_derive_f6_aff_table_rev|uint32_t (32b)|20|5|1/0|1/0|proof:2064-2064|pp_derive_f6_aff_table_rev|cr, r|
|piv[32]|pp_f14_exact_sat|u32 (32b)|32|5|2/0|2/0|proof:3564-3564|pp_f14_exact_sat|b, pb|
|rhs[32]|pp_f14_exact_sat|u8 (8b)|32|5|1/0|2/0|proof:3564-3564|pp_f14_exact_sat|b, pb|
|B[32]|pp_find_ds0_wit_exact|u64 (64b)|32|5|6/0|2/0|proof:3675-3675|pp_find_ds0_wit_exact|i, x, r|
|piv[32]|pp_find_w14_wit|u32 (32b)|32|5|4/0|2/0|proof:3578-3578|pp_find_w14_wit|b, pb|
|rhs[32]|pp_find_w14_wit|u8 (8b)|32|5|2/0|2/0|proof:3578-3578|pp_find_w14_wit|b, pb|
|B[32]|pp_solve_fv6_cube|u64 (64b)|32|5|8/0|2/0|proof:3634-3634|pp_solve_fv6_cube|i, x, r|
|A[32]|pprev_init_s0lin|uint32_t (32b)|32|5|7/0|5/0|proof:2001-2001|pprev_init_s0lin|r, p, c|
|I[32]|pprev_init_s0lin|uint32_t (32b)|32|5|5/0|4/0|proof:2001-2001|pprev_init_s0lin|r, c, p|
|aug_l[32]|preprocess_derive_05fe_constants|u32 (32b)|32|5|7/0|5/0|proof:3744-3744|preprocess_derive_05fe_constants|r, pv, c|
|aug_r[32]|preprocess_derive_05fe_constants|u32 (32b)|32|5|5/0|4/0|proof:3744-3744|preprocess_derive_05fe_constants|r, c, pv|
|g_s3_chd[16]|global|w256_u8_t (256b)|16|4|3/0|1/0|proof:1052-1052|scan_ch_s0_all|b|
|g_s3_dw_hi[16]|global|w256_u8_t (256b)|16|4|3/0|1/0|proof:1052-1052|scan_ch_s0_all|b|
|g_s3_k_lo[16]|global|w256_u8_t (256b)|16|4|3/0|1/0|proof:1052-1052|scan_ch_s0_all|b|
|g_s3_s0L_b[16]|global|w256_u8_t (256b)|16|4|3/0|1/0|proof:1052-1052|scan_ch_s0_all|b|
|g_s3_s0R_b[16]|global|w256_u8_t (256b)|16|4|3/0|1/0|proof:1053-1053|scan_ch_s0_all|b|
|t_n0[16]|preprocess_derive_05fe_constants|u32 (32b)|16|4|1/0|1/0|proof:3744-3744|preprocess_derive_05fe_constants|nt, z|
|t_n1[16]|preprocess_derive_05fe_constants|u32 (32b)|16|4|1/0|1/0|proof:3744-3744|preprocess_derive_05fe_constants|nt, z|
|t_vals[16]|preprocess_derive_05fe_constants|u32 (32b)|16|4|2/0|1/0|proof:3744-3744|preprocess_derive_05fe_constants|z, nt|
|g_pp_img[8]|global|u32 (32b)|8|3|4/13|1/0|proof:723-723|preprocess_derive_05fe_constants|m, a, b|
|g_pp_d13[4]|global|u32 (32b)|4|2|6/11|0/4|proof:755-755|confirm_full_r42, extract_lsbeq_fiber, phase1_close_f14_survivor, preprocess_derive_05fe_constants (+3)|g_p1_d13_id, d13_id, di|
|g_pp_d13_imj0[4]|global|u32 (32b)|4|2|1/2|0/4|proof:755-755|preprocess_derive_05fe_constants, verify_phase1_core_r42|d13_id|
|g_pp_d13_imj1[4]|global|u32 (32b)|4|2|1/4|0/4|proof:755-755|preprocess_derive_05fe_constants, verify_phase1_core_r42|d13_id|
|g_pp_w18[4]|global|u32 (32b)|4|2|1/0|1/0|proof:755-755|preprocess_derive_05fe_constants, verify_phase1_core_r42|d13_id, di|
|g_s3_union[256]|global|w256_u32_t (256b)|256|8|0/0|0/0|proof:1049-1049|—|—|
|g_r42_out_m0[128]|global|u8 (8b)|128|7|0/0|0/0|proof:1055-1055|—|—|
|g_r42_out_m1[128]|global|u8 (8b)|128|7|0/0|0/0|proof:1055-1055|—|—|
|uq[64]|pp_find_ds0_wit_exact|u32 (32b)|64|6|0/0|0/1|proof:3675-3675|pp_find_ds0_wit_exact|—|
|zq[64]|pp_find_ds0_wit_exact|u32 (32b)|64|6|0/0|0/2|proof:3675-3675|pp_find_ds0_wit_exact|—|
|uq[64]|pp_solve_fv6_cube|u32 (32b)|64|6|0/0|0/1|proof:3634-3634|pp_solve_fv6_cube|—|
|zq[64]|pp_solve_fv6_cube|u32 (32b)|64|6|0/0|0/2|proof:3634-3634|pp_solve_fv6_cube|—|
|g_v7_sib[24]|global|r42_v7_sib_t (1760b)|24|5|0/0|0/0|proof:1026-1026|—|—|
|ML[29]|verify_phase1_core_r42|u32 (32b)|29|5|0/65|0/29|proof:3355-3355|verify_phase1_core_r42|—|
|MR[29]|verify_phase1_core_r42|u32 (32b)|29|5|0/65|0/29|proof:3355-3355|verify_phase1_core_r42|—|
|WL[16]|phase1_close_f14_survivor|u32 (32b)|16|4|0/20|0/0|proof:3375-3375|phase1_close_f14_survivor|—|
|WR[16]|phase1_close_f14_survivor|u32 (32b)|16|4|0/6|0/0|proof:3375-3375|phase1_close_f14_survivor|—|
|bw[16]|run_window_r42|u32 (32b)|16|4|0/15|0/0|proof:4656-4656|run_window_r42|—|
|g_pp_w14_t[8]|global|u32 (32b)|8|3|0/0|0/6|proof:755-755|preprocess_derive_05fe_constants|—|
|S6[8]|phase1_close_f14_survivor|u32 (32b)|8|3|0/29|0/0|proof:3375-3375|phase1_close_f14_survivor|—|
|L[8]|verify_phase1_core_r42|u32 (32b)|8|3|0/25|0/8|proof:3355-3355|verify_phase1_core_r42|—|
|R[8]|verify_phase1_core_r42|u32 (32b)|8|3|0/11|0/8|proof:3355-3355|verify_phase1_core_r42|—|

### Table SC-4: Target Compression Call-Site & Multiplicity Guard Audit
|Callee|Caller|In Loop?|Guard Before?|Return After?|Anchor|Snippet|
|---|---|---:|---:|---:|---:|---|
|compress42_reg|confirm_full_r42|no|True|False|proof:4540-4540|state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);|
|compress42_reg|confirm_full_r42|no|True|False|proof:4540-4540|state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);|
|compress42_reg|r42_v7_t8_post_f6|no|False|True|proof:4633-4633|state8_t cv1=compress42_reg(iv,b0);|

## 5. Verbatim Standalone C11 Source (`r42_v10_fx_c0_8w.c`, SHA-256 `f379cfcb9cbd9bd443d4a6b94635fd181c9672a12a19f30b11affce9b55954f0`)

```c
/*r42_v10_fx_c0_8w.c: SHA-256 R=42 0x05fe0000 C0+8w UNION M=24 K=48 v10 FX-KBW (rk8+h987 CE*=0x0bf64000+c2_word+Krey120b+S32_ALL occ=1 NO-DM16+dc7_w14 2^144+revRREF 5STG max96; zero adaptive stopping, zero rt-idx) TOT=127.495623691793 b mem=20 adv=0*/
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
#define R42_V7_CUT3_M 24u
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
#if (R42_V7_CUT3_M != 24u)
#error "R42_V7_CUT3_M must be 24"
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
#define R42_NSH 5u
#define R42_TSH_LEN 160u
static u32 g_pp_tsh_sh[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w6[R42_TSH_LEN] __attribute__((aligned(32)));
#define R42_K6_SUP g_pp_k6_sup
#define R42_NEG_DW14 (0u - g_pp_dw_m4)
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#define P1_CS_INIT_V3 0x00002000u
#define P1_SUB_BLKS 268435456ULL
#define P1_N_SUB 4053239664633446ULL
#define P1_SUB_CAP_Q 95063057u
#define P1_SUB_CAP_Q_B0 661914u
#define P1_SUB_CAP_P15 77232735u
#define P1_SUB_CAP_P16 185354558u
#define P1_SUB_CAP_EX1 134117386u
#define P1_SUB_CAP_ADV_BASE 237462405u
#define P1_SUB_CAP_ADV_D15 69596495u
#define P1_SUB_CAP_ADV_D16 154050590u
#define P1_SUB_CAP_ADV_D1516 47539423u
#define P1_SUB_CAP_ADV0_BASE 336695u
#define P1_SUB_CAP_ADV0_D15 336318u
#define P1_SUB_CAP_ADV0_D16 336500u
#define P1_SUB_CAP_ADV0_D1516 335348u
#define P1_SUB_CAP_B4 1086243u
#define P1_SUB_CAP_B4_F1 543110u
#define P1_SUB_CAP_B15_8W 7601473u
#define P1_SUB_CAP_B16_D4A 7613108u
#define P1_SUB_CAP_B16_W8_0 7607834u
#define P1_SUB_CAP_B16_W8_1 7607834u
#define P1_SUB_CAP_B19 7512244u
#define P1_SUB_CAP_B20 15048719u
#define P1_SUB_CAP_B23 42258013u
#define P1_SUB_CAP_B24 42490309u
#define P1_SUB_CAP_B28_D4B 3024662u
#define P1_SUB_CAP_ALLOW_G 7318587096917ULL
#define P1_SUB_CAP_MUPD_G 5417146425384ULL
#define P1_SUB_CAP_MH0 12299994u
#define P1_SUB_CAP_MI0 7267020u
#define P1_SUB_CAP_MO0 1924155u
#define P1_SUB_CAP_MOC0 34759751u
#define P1_SUB_CAP_MH1 3933329u
#define P1_SUB_CAP_MI1 9991011u
#define P1_SUB_CAP_MO1 2443467u
#define P1_SUB_CAP_MOC1 34627640u
#define P1_SUB_CAP_MH2 11799880u
#define P1_SUB_CAP_MI2 9399457u
#define P1_SUB_CAP_MO2 2775659u
#define P1_SUB_CAP_MOC2 34545887u
#define P1_SUB_CAP_MH3 5028109u
#define P1_SUB_CAP_MI3 5298268u
#define P1_SUB_CAP_MO3 695357u
#define P1_SUB_CAP_MOC3 34016475u
#define P1_SUB_CAP_MH4 4567615u
#define P1_SUB_CAP_MI4 6022494u
#define P1_SUB_CAP_MO4 906821u
#define P1_SUB_CAP_MOC4 33415286u
#define P1_SUB_CAP_MH5 3478902u
#define P1_SUB_CAP_MI5 3915966u
#define P1_SUB_CAP_MO5 234212u
#define P1_SUB_CAP_MOC5 53288310u
#define P1_SUB_CAP_MH6 1743203u
#define P1_SUB_CAP_MI6 1958444u
#define P1_SUB_CAP_MO6 121505u
#define P1_SUB_CAP_MOC6 26647004u
#define P1_SUB_CAP_MH7 1743525u
#define P1_SUB_CAP_MI7 1958514u
#define P1_SUB_CAP_MO7 119652u
#define P1_SUB_CAP_MOC7 26614429u
#define P1_SUB_CAP_BW_E 127938524u
#define P1_SUB_CAP_BW_OR 99212088u
#define P1_SUB_CAP_EQ17_RAW 11237301u
#define P1_SUB_CAP_D3_B0_PAIR 10381484u
#define P1_SUB_CAP_D3_B0_M0 5220034u
#define P1_SUB_CAP_D3_B0_M1 5197443u
#define P1_SUB_CAP_D3_B2_PAIR 5876279u
#define P1_SUB_CAP_D3_B2_M0 2941078u
#define P1_SUB_CAP_D3_B2_M1 2939689u
#define P1_SUB_CAP_D3_CU 20711679u
#define P1_SUB_CAP_D3_FU 10596095u
#define P1_SUB_CAP_EQ17 42522558320ULL
#define P1_SUB_CAP_S2 4551569u
#define P1_SUB_CAP_S3 967403u
#define P1_SUB_CAP_S4 70317u
#define P1_CAP_F14 4945977880429897728ULL
#define P1_CAP_EQ13 10430626619124432896ULL
#define P1_CAP_EQ13_TRY_HI 127ULL
#define P1_CAP_EQ13_TRY_LO 7827247793688805376ULL
#define P1_CAP_F13_IT_HI 1882ULL
#define P1_CAP_F13_IT_LO 7713316305071243264ULL
#define P1_CAP_F13_VIS_HI 134ULL
#define P1_CAP_F13_VIS_LO 8411198426599915520ULL
#define P1_CAP_F12_IT 14973272959363223552ULL
#define P1_CAP_F12_VIS 1069499877313969920ULL
#define P1_CAP_EQ12 1013568146296869888ULL
#define P1_CAP_R11 31821096840493ULL
#define P1_OUT_CAP_R12 256u
#define P1_OUT_CAP_R11 64u
#define P1_OUT_CAP_R10 16u
#define P1_CAP_R10 388960605ULL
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
#define R42_W14_ITERS 65536u
#define R42_DC7_LOOP_ITERS 1024u
#define R42_MAX_CORES 1u
#define R42_CAP_F67_MACRO 1819866311ULL
#define R42_CAP_W16_MACRO 256u
#define R42_CAP_G1_MACRO 8u
#define P2_CAP_A3S1 4389971711ULL
#define P2_CAP_W6S1 52679663672ULL
#define P2_CAP_A3S2 4385567114ULL
#define P2_CAP_W6S2 26339831836ULL
#define P2_CAP_A3S3 3457206674ULL
#define P2_CAP_W6S3 6584957959ULL
#define P2_CAP_A3S4 1381710659ULL
#define P2_CAP_W6S4 1646239490ULL
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 5204140509698ULL
#define R42_G_MACRO_HI 575624ULL
#define R42_G_MACRO_LO 17962421296302129152ULL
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
typedef struct{u32 mask;u16 tag;u8 valid;u8 mrg;}v10_s32_slot_t;
typedef struct{u32 el,rh,m1,m2;u16 cs;int16_t eh;u8 shi,fk,p0,p1;}v10_nd_t;
typedef struct{int16_t pidx,nxt;u16 w15s,w16s;u8 pci,paid,p0,p1;}v10_ed_t;
typedef struct{
v10_s32_slot_t s0,s1,s2,s3,s4,s5,s6,s7;
v10_s32_slot_t s8,s9,s10,s11,s12,s13,s14,s15;
v10_s32_slot_t s16,s17,s18,s19,s20,s21,s22,s23;
v10_s32_slot_t s24,s25,s26,s27,s28,s29,s30,s31;
}v10_sl32_t;
typedef struct{
v10_nd_t n0,n1,n2,n3,n4,n5,n6,n7;
v10_nd_t n8,n9,n10,n11,n12,n13,n14,n15;
v10_nd_t n16,n17,n18,n19,n20,n21,n22,n23;
v10_nd_t n24,n25,n26,n27,n28,n29,n30,n31;
}v10_nd32_t;
typedef struct{
v10_nd_t n0,n1,n2,n3,n4,n5,n6,n7;
v10_nd_t n8,n9,n10,n11,n12,n13,n14,n15;
v10_nd_t n16,n17,n18,n19,n20,n21,n22,n23;
v10_nd_t n24,n25,n26,n27,n28,n29,n30,n31;
v10_nd_t n32,n33,n34,n35,n36,n37,n38,n39;
v10_nd_t n40,n41,n42,n43,n44,n45,n46,n47;
v10_nd_t n48,n49,n50,n51,n52,n53,n54,n55;
v10_nd_t n56,n57,n58,n59,n60,n61,n62,n63;
}v10_nd64_t;
typedef struct{
v10_ed_t e0,e1,e2,e3,e4,e5,e6,e7;
v10_ed_t e8,e9,e10,e11,e12,e13,e14,e15;
v10_ed_t e16,e17,e18,e19,e20,e21,e22,e23;
v10_ed_t e24,e25,e26,e27,e28,e29,e30,e31;
v10_ed_t e32,e33,e34,e35,e36,e37,e38,e39;
v10_ed_t e40,e41,e42,e43,e44,e45,e46,e47;
v10_ed_t e48,e49,e50,e51,e52,e53,e54,e55;
v10_ed_t e56,e57,e58,e59,e60,e61,e62,e63;
v10_ed_t e64,e65,e66,e67,e68,e69,e70,e71;
v10_ed_t e72,e73,e74,e75,e76,e77,e78,e79;
v10_ed_t e80,e81,e82,e83,e84,e85,e86,e87;
v10_ed_t e88,e89,e90,e91,e92,e93,e94,e95;
v10_ed_t e96,e97,e98,e99,e100,e101,e102,e103;
v10_ed_t e104,e105,e106,e107,e108,e109,e110,e111;
v10_ed_t e112,e113,e114,e115,e116,e117,e118,e119;
v10_ed_t e120,e121,e122,e123,e124,e125,e126,e127;
}v10_ed128_t;
typedef struct{v10_sl32_t sl;v10_nd32_t nd;v10_ed128_t ed;u16 n_ed,pad;}v10_arm_t;
typedef struct{v10_nd64_t l0_a,l0_b;
v10_arm_t a0,a1,a2,a3,a4,a5,a6,a7,a8;
v10_arm_t a9,a10,a11,a12,a13,a14,a15,a16,a17;
}v10_u3m_t;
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
v10_u3m_t u3m;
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
static u8 g_pp_f6_na[640] __attribute__((aligned(32)));
static u8 g_pp_f6_ar[640] __attribute__((aligned(32)));
static u32 g_pp_f6_am[1280] __attribute__((aligned(32)));
static u32 g_pp_f6_cnt[160] __attribute__((aligned(32)));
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
static u32 g_p1_dfs_go;
ALWAYS_INLINE void r42_v5c_ring64x64_tick(u64*lo,u64*hi,u32*cnt,u32 cap4096){
u64 l=*lo;l=(l>>1u)|(l<<63u);*lo=l;
if(l&1ULL){u64 h=*hi;h=(h>>1u)|(h<<63u);*hi=h;if(h&1ULL){u32 c=*cnt+1u;*cnt=c;if(c>=cap4096){*cnt=cap4096;g_p1_dfs_go=0u;}}}}
/* Strict NO-DM16 */
#undef USE_DM16
#ifndef R42_V10_P1_SLASH_CLEAN_H
#define R42_V10_P1_SLASH_CLEAN_H

#include <stdint.h>

#if defined(__GNUC__) || defined(__clang__)
#define R42S_INLINE static inline __attribute__((always_inline))
#else
#define R42S_INLINE static inline
#endif

typedef struct {
    uint32_t b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, c0p, c1p;
    uint32_t cEL, cER, cAL, cAR, neL, neR, axL, axR, er13, el13;
    uint32_t x4, x5, k8L, k8R, eq_cr;
    uint32_t aeL0, aeR0, xaL0, xaR0, ebL0, ebR0;
    uint32_t el11_0, er11_0, x9_0, x11_0;
    uint32_t mxR0, mxL0, majR0, majL0, chR0, chL0;
    uint32_t dmR, dmL, dcR, dcL, dAL, dAR;
    uint32_t b15, b16;
} r42s_step_ctx_t;

R42S_INLINE uint32_t r42s_ctz4(uint32_t allow) {
    return (allow & 1u) ? 0u : ((allow & 2u) ? 1u : ((allow & 4u) ? 2u : 3u));
}

R42S_INLINE uint32_t r42s_step_bok_db16_bits(
    uint32_t cs, uint32_t allow, uint32_t k0_idx,
    uint32_t cEL, uint32_t cER, uint32_t cAL, uint32_t cAR,
    uint32_t e11L, uint32_t e11R, uint32_t neL, uint32_t neR,
    uint32_t axL, uint32_t axR, uint32_t bA7L, uint32_t bA7R,
    uint32_t ar9, uint32_t al9, uint32_t er13, uint32_t el13, uint32_t rhb,
    r42s_step_ctx_t *sc) {
    uint32_t b15 = k0_idx & 1u, b16 = (k0_idx >> 1u) & 1u;
    uint32_t b0 = cs & 1u, b1 = (cs >> 1u) & 1u, b2 = (cs >> 2u) & 1u, b3 = (cs >> 3u) & 1u;
    uint32_t b4 = (cs >> 4u) & 1u, b5 = (cs >> 5u) & 1u, b6 = (cs >> 6u) & 1u, b7 = (cs >> 7u) & 1u;
    uint32_t b8 = (cs >> 8u) & 1u, b9 = (cs >> 9u) & 1u, b10 = (cs >> 10u) & 1u, b11 = (cs >> 11u) & 1u;
    uint32_t c0p = (cs >> 12u) & 1u, c1p = (cs >> 13u) & 1u;

    uint32_t x0 = cEL ^ b0, x1 = cER ^ b1, x2 = cAL ^ b2, x3 = cAR ^ b3;
    uint32_t x4 = e11L ^ b4, x5 = e11R ^ b5;
    uint32_t k8L = bA7L ^ b8, k8R = bA7R ^ b10;
    uint32_t eq_cr = c0p ^ rhb;

    uint32_t eL0 = x0 ^ b16, eR0 = x1 ^ b16, aL0 = x2 ^ b16, aR0 = x3 ^ b16;
    uint32_t aeL0 = neL & eL0, aeR0 = neR & eR0;
    uint32_t xaL0 = axL & aL0, xaR0 = axR & aR0;
    uint32_t ebL0 = x4 ^ aeL0, ebR0 = x5 ^ aeR0;
    uint32_t el11_0 = ebL0 ^ (b6 ^ b15), er11_0 = ebR0 ^ (b7 ^ b15);
    uint32_t tL_0 = el11_0 ^ k8L, x9_0 = tL_0 ^ xaL0, a7L_0 = x9_0 ^ b9;
    uint32_t tR_0 = er11_0 ^ k8R, x11_0 = tR_0 ^ xaR0, a7R_0 = x11_0 ^ b11;

    uint32_t mxR0 = ar9 ^ aR0, sR0 = ar9 ^ a7R_0, majR0 = aR0 ^ (mxR0 & (aR0 ^ a7R_0));
    uint32_t mxL0 = al9 ^ aL0, sL0 = al9 ^ a7L_0, majL0 = aL0 ^ (mxL0 & (aL0 ^ a7L_0));
    uint32_t chR0 = el11_0 & 0u;
    (void)chR0;
    {
        uint32_t chR = er11_0 ^ (er13 & (er11_0 ^ eR0));
        uint32_t chL = el11_0 ^ (el13 & (el11_0 ^ eL0));
        uint32_t bok0 = (eq_cr ^ majR0 ^ chL ^ majL0 ^ chR) ^ 1u;
        uint32_t db15 = mxR0 ^ mxL0 ^ er13 ^ el13;
        uint32_t dAR = neR ^ axR, dAL = neL ^ axL;
        uint32_t dmR = sR0 ^ (dAR & (mxR0 ^ 1u));
        uint32_t dmL = sL0 ^ (dAL & (mxL0 ^ 1u));
        uint32_t dcR = er13 | neR, dcL = el13 | neL;
        uint32_t db16 = dmR ^ dmL ^ dcR ^ dcL;

        sc->b0 = b0; sc->b1 = b1; sc->b2 = b2; sc->b3 = b3;
        sc->b4 = b4; sc->b5 = b5; sc->b6 = b6; sc->b7 = b7;
        sc->b8 = b8; sc->b9 = b9; sc->b10 = b10; sc->b11 = b11;
        sc->c0p = c0p; sc->c1p = c1p;
        sc->cEL = cEL; sc->cER = cER; sc->cAL = cAL; sc->cAR = cAR;
        sc->neL = neL; sc->neR = neR; sc->axL = axL; sc->axR = axR;
        sc->er13 = er13; sc->el13 = el13;
        sc->x4 = x4; sc->x5 = x5; sc->k8L = k8L; sc->k8R = k8R; sc->eq_cr = eq_cr;
        sc->aeL0 = aeL0; sc->aeR0 = aeR0; sc->xaL0 = xaL0; sc->xaR0 = xaR0;
        sc->ebL0 = ebL0; sc->ebR0 = ebR0;
        sc->el11_0 = el11_0; sc->er11_0 = er11_0;
        sc->x9_0 = x9_0; sc->x11_0 = x11_0;
        sc->mxR0 = mxR0; sc->mxL0 = mxL0;
        sc->majR0 = majR0; sc->majL0 = majL0;
        sc->chR0 = chR; sc->chL0 = chL;
        sc->dmR = dmR; sc->dmL = dmL; sc->dcR = dcR; sc->dcL = dcL;
        sc->dAL = dAL; sc->dAR = dAR;
        sc->b15 = b15; sc->b16 = b16;

        uint32_t bk0 = ((allow >> 0u) & 1u) & (bok0 ^ (b15 ? db15 : 0u) ^ (b16 ? db16 : 0u));
        uint32_t bk1 = ((allow >> 1u) & 1u) & (bok0 ^ ((1u ^ b15) ? db15 : 0u) ^ (b16 ? db16 : 0u));
        uint32_t bk2 = ((allow >> 2u) & 1u) & (bok0 ^ (b15 ? db15 : 0u) ^ ((1u ^ b16) ? db16 : 0u));
        uint32_t bk3 = ((allow >> 3u) & 1u) & (bok0 ^ ((1u ^ b15) ? db15 : 0u) ^ ((1u ^ b16) ? db16 : 0u));
        return bk0 | (bk1 << 1u) | (bk2 << 2u) | (bk3 << 3u);
    }
}

#define R42S_STEP_BOK_DB16_CONST(B, O, EL, RH, CS, ALLOW, SC_PTR) \
    r42s_step_bok_db16_bits( \
        (CS), (ALLOW), r42s_ctz4((ALLOW)), \
        ((O).cEL12 >> (B)) & 1u, ((O).cER12 >> (B)) & 1u, \
        ((O).cAL8 >> (B)) & 1u, ((O).cAR8 >> (B)) & 1u, \
        ((O).EL11_cL >> (B)) & 1u, ((EL) >> (B)) & 1u, \
        ((O).ne14L >> (B)) & 1u, ((O).ne14R >> (B)) & 1u, \
        ((O).a109xL >> (B)) & 1u, ((O).a109xR >> (B)) & 1u, \
        ((O).bA7L >> (B)) & 1u, ((O).bA7R >> (B)) & 1u, \
        ((O).AR9 >> (B)) & 1u, ((O).AL9 >> (B)) & 1u, \
        ((O).ER13 >> (B)) & 1u, ((O).EL13 >> (B)) & 1u, \
        ((RH) >> (B)) & 1u, (SC_PTR))

R42S_INLINE uint32_t r42s_step_adv_db16(const r42s_step_ctx_t *sc, uint32_t k) {
    uint32_t u15 = k & 1u, u16 = (k >> 1u) & 1u;
    uint32_t f15 = u15 ^ sc->b15, f16 = u16 ^ sc->b16;
    uint32_t mR = f16 ? (sc->majR0 ^ sc->dmR) : sc->majR0;
    uint32_t mL = f16 ? (sc->majL0 ^ sc->dmL) : sc->majL0;
    uint32_t cL = f16 ? (sc->chL0 ^ sc->dcL) : sc->chL0;
    if (f15) {
        mR ^= f16 ? (sc->mxR0 ^ 1u) : sc->mxR0;
        mL ^= f16 ? (sc->mxL0 ^ 1u) : sc->mxL0;
        cL ^= (sc->el13 ^ 1u);
    }
    uint32_t aeL = f16 ? (sc->aeL0 ^ sc->neL) : sc->aeL0;
    uint32_t aeR = f16 ? (sc->aeR0 ^ sc->neR) : sc->aeR0;
    uint32_t xaL = f16 ? (sc->xaL0 ^ sc->axL) : sc->xaL0;
    uint32_t xaR = f16 ? (sc->xaR0 ^ sc->axR) : sc->xaR0;
    uint32_t ebL = f16 ? (sc->ebL0 ^ sc->neL) : sc->ebL0;
    uint32_t ebR = f16 ? (sc->ebR0 ^ sc->neR) : sc->ebR0;
    uint32_t el11 = (f16 ? (sc->el11_0 ^ sc->neL) : sc->el11_0) ^ f15;
    uint32_t er11 = (f16 ? (sc->er11_0 ^ sc->neR) : sc->er11_0) ^ f15;
    uint32_t x9   = (f16 ? (sc->x9_0 ^ sc->dAL) : sc->x9_0) ^ f15;
    uint32_t x11  = (f16 ? (sc->x11_0 ^ sc->dAR) : sc->x11_0) ^ f15;

    uint32_t xx0 = mR ^ cL, s0_ = (xx0 ^ mL) ^ 1u;
    uint32_t k0 = mR ^ (xx0 & (mR ^ (mL ^ 1u)));
    uint32_t m = s0_ ^ (sc->eq_cr & (s0_ ^ sc->c0p));
    uint32_t tx = k0 ^ sc->c1p;
    uint32_t nc0p = tx ^ m;
    uint32_t nc1p = k0 ^ (tx & (k0 ^ m));

    uint32_t nb0 = u16 ? (sc->b0 | (sc->cEL ^ 1u)) : (sc->b0 & (sc->cEL ^ 1u));
    uint32_t nb1 = u16 ? (sc->b1 | (sc->cER ^ 1u)) : (sc->b1 & (sc->cER ^ 1u));
    uint32_t nb2 = u16 ? (sc->b2 | (sc->cAL ^ 1u)) : (sc->b2 & (sc->cAL ^ 1u));
    uint32_t nb3 = u16 ? (sc->b3 | (sc->cAR ^ 1u)) : (sc->b3 & (sc->cAR ^ 1u));
    uint32_t nb4 = aeL ^ (sc->x4 & (aeL ^ sc->b4));
    uint32_t nb5 = aeR ^ (sc->x5 & (aeR ^ sc->b5));
    uint32_t nb6 = u15 ? (sc->b6 | (ebL ^ 1u)) : (sc->b6 & (ebL ^ 1u));
    uint32_t nb7 = u15 ? (sc->b7 | (ebR ^ 1u)) : (sc->b7 & (ebR ^ 1u));
    uint32_t nb8 = sc->b8 ^ (sc->k8L & (sc->b8 ^ el11));
    uint32_t nb9 = xaL ^ (x9 & (xaL ^ sc->b9));
    uint32_t nb10 = sc->b10 ^ (sc->k8R & (sc->b10 ^ er11));
    uint32_t nb11 = xaR ^ (x11 & (xaR ^ sc->b11));
    return nb0 | (nb1 << 1u) | (nb2 << 2u) | (nb3 << 3u) | (nb4 << 4u) | (nb5 << 5u) |
           (nb6 << 6u) | (nb7 << 7u) | (nb8 << 8u) | (nb9 << 9u) | (nb10 << 10u) | (nb11 << 11u) |
           (nc0p << 12u) | (nc1p << 13u);
}

R42S_INLINE uint32_t r42s_b16_shift_rh(uint32_t rh, uint32_t fam) {
    uint32_t hi16 = ((rh >> 16u) + (fam ? 0xF801u : 0xF7FFu)) & 0xFFFFu;
    return (rh & 0xFFFFu) | (hi16 << 16u);
}

R42S_INLINE uint32_t r42s_bor3(uint32_t bi, uint32_t x, uint32_t u) {
    return bi ^ ((x ^ 1u) & (u ^ bi));
}

R42S_INLINE uint32_t r42s_f13_step_k2s0_bits(
    uint32_t st, uint32_t u,
    uint32_t ca1, uint32_t ca2, uint32_t ce1, uint32_t ce2,
    uint32_t mar_b, uint32_t mar_x, uint32_t mal_b, uint32_t mal_x,
    uint32_t cer_b, uint32_t cer_e, uint32_t cel_b, uint32_t cel_e, uint32_t rh_raw) {
    uint32_t b0 = st & 1u, b1 = (st >> 1u) & 1u, b2 = (st >> 2u) & 1u, b3 = (st >> 3u) & 1u;
    uint32_t c0 = (st >> 4u) & 1u, c1 = (st >> 5u) & 1u, c2 = (st >> 6u) & 1u;
    uint32_t x0 = ca1 ^ b0, x1 = ca2 ^ b1, x2 = ce1 ^ b2, x3 = ce2 ^ b3;
    uint32_t d0 = x0 ^ u, d1 = x1 ^ u, d2 = x2 ^ u, d3 = x3 ^ u;
    uint32_t nb0 = r42s_bor3(b0, x0, u), nb1 = r42s_bor3(b1, x1, u);
    uint32_t nb2 = r42s_bor3(b2, x2, u), nb3 = r42s_bor3(b3, x3, u);
    uint32_t mR = mar_b ^ (mar_x & d0), mL = mal_b ^ (mal_x & d1);
    uint32_t cR = cer_b ^ (cer_e & d2), cL = cel_b ^ (cel_e & d3);
    uint32_t rh = rh_raw ^ 1u, nmL = mL ^ 1u, ncR = cR ^ 1u;
    uint32_t fa0 = mR ^ cL, s0_ = fa0 ^ nmL, k0 = (mR & cL) | (fa0 & nmL);
    uint32_t fa1 = ncR ^ rh, s1_ = fa1 ^ c0, k1 = (ncR & rh) | (fa1 & c0);
    if (s0_ ^ s1_) return 0u;

    uint32_t k2 = s0_;
    uint32_t fa2 = k0 ^ k1, s2_ = fa2 ^ k2, u1 = (k0 & k1) | (fa2 & k2);
    uint32_t nc0 = s2_ ^ c1, u2 = s2_ & c1;
    uint32_t fa3 = u1 ^ u2, nc1 = fa3 ^ c2, nc2 = (u1 & u2) | (fa3 & c2);
    return 0x80u | nb0 | (nb1 << 1u) | (nb2 << 2u) | (nb3 << 3u) |
           (nc0 << 4u) | (nc1 << 5u) | (nc2 << 6u);
}

R42S_INLINE uint32_t r42s_f13_b0_joint_30(
    uint32_t ca1, uint32_t ca2, uint32_t ce1, uint32_t ce2,
    uint32_t mar_b, uint32_t mar_x, uint32_t mal_b, uint32_t mal_x,
    uint32_t cer_b, uint32_t cer_e, uint32_t cel_b, uint32_t cel_e, uint32_t rh_raw,
    uint32_t *r0_out, uint32_t *r1_out) {
    uint32_t mR0 = mar_b ^ (mar_x & ca1), mL0 = mal_b ^ (mal_x & ca2);
    uint32_t cR0 = cer_b ^ (cer_e & ce1), cL0 = cel_b ^ (cel_e & ce2);
    uint32_t nrh = rh_raw ^ 1u;
    uint32_t fa0_0 = mR0 ^ cL0, s0_0 = fa0_0 ^ (mL0 ^ 1u), k0_0 = (mR0 & cL0) | (fa0_0 & (mL0 ^ 1u));
    uint32_t ncR0 = cR0 ^ 1u, fa1_0 = ncR0 ^ nrh, s1_0 = fa1_0 ^ 1u;
    uint32_t ok0 = (s0_0 ^ s1_0) ^ 1u;
    uint32_t ok1 = ok0 ^ mar_x ^ mal_x ^ cer_e ^ cel_e;
    if (ok0) {
        uint32_t k1_0 = ncR0 | nrh;
        uint32_t fa2_0 = k0_0 ^ k1_0, s2_0 = fa2_0 ^ s0_0, u1_0 = (k0_0 & k1_0) | (fa2_0 & s0_0);
        uint32_t nc0 = s2_0 ^ 1u, nc1 = u1_0 ^ s2_0, nc2 = u1_0 & s2_0;
        *r0_out = 0x80u | (nc0 << 4u) | (nc1 << 5u) | (nc2 << 6u);
    } else {
        *r0_out = 0u;
    }
    if (ok1) {
        uint32_t mR1 = mR0 ^ mar_x, mL1 = mL0 ^ mal_x, cR1 = cR0 ^ cer_e, cL1 = cL0 ^ cel_e;
        uint32_t fa0_1 = mR1 ^ cL1, s0_1 = fa0_1 ^ (mL1 ^ 1u), k0_1 = (mR1 & cL1) | (fa0_1 & (mL1 ^ 1u));
        uint32_t ncR1 = cR1 ^ 1u, k1_1 = ncR1 | nrh;
        uint32_t fa2_1 = k0_1 ^ k1_1, s2_1 = fa2_1 ^ s0_1, u1_1 = (k0_1 & k1_1) | (fa2_1 & s0_1);
        uint32_t nc0 = s2_1 ^ 1u, nc1 = u1_1 ^ s2_1, nc2 = u1_1 & s2_1;
        *r1_out = 0x80u | (ca1 ^ 1u) | ((ca2 ^ 1u) << 1u) | ((ce1 ^ 1u) << 2u) | ((ce2 ^ 1u) << 3u) |
                  (nc0 << 4u) | (nc1 << 5u) | (nc2 << 6u);
    } else {
        *r1_out = 0u;
    }
    return ok0 | (ok1 << 1u);
}

R42S_INLINE uint32_t r42s_f13_b2_joint(
    uint32_t st,
    uint32_t ca1, uint32_t ca2, uint32_t ce1, uint32_t ce2,
    uint32_t mar_b, uint32_t mar_x, uint32_t mal_b, uint32_t mal_x,
    uint32_t cer_b, uint32_t cer_e, uint32_t cel_b, uint32_t cel_e, uint32_t rh_raw,
    uint32_t *r0_out, uint32_t *r1_out) {
    uint32_t b0 = st & 1u, b1 = (st >> 1u) & 1u, b2 = (st >> 2u) & 1u, b3 = (st >> 3u) & 1u;
    uint32_t c0 = (st >> 4u) & 1u, c1 = (st >> 5u) & 1u, c2 = (st >> 6u) & 1u;
    uint32_t x0 = ca1 ^ b0, x1 = ca2 ^ b1, x2 = ce1 ^ b2, x3 = ce2 ^ b3;
    uint32_t mR0 = mar_b ^ (mar_x & x0), mL0 = mal_b ^ (mal_x & x1);
    uint32_t cR0 = cer_b ^ (cer_e & x2), cL0 = cel_b ^ (cel_e & x3);
    uint32_t nrh = rh_raw ^ 1u;
    uint32_t fa0_0 = mR0 ^ cL0, s0_0 = fa0_0 ^ (mL0 ^ 1u), k0_0 = (mR0 & cL0) | (fa0_0 & (mL0 ^ 1u));
    uint32_t ncR0 = cR0 ^ 1u, fa1_0 = ncR0 ^ nrh, s1_0 = fa1_0 ^ c0;
    uint32_t ok0 = (s0_0 ^ s1_0) ^ 1u;
    uint32_t ok1 = ok0 ^ mar_x ^ mal_x ^ cer_e ^ cel_e;
    if (ok0) {
        uint32_t k1_0 = (ncR0 & nrh) | (fa1_0 & c0);
        uint32_t fa2_0 = k0_0 ^ k1_0, s2_0 = fa2_0 ^ s0_0, u1_0 = (k0_0 & k1_0) | (fa2_0 & s0_0);
        uint32_t nc0 = s2_0 ^ c1, u2 = s2_0 & c1, fa3 = u1_0 ^ u2, nc1 = fa3 ^ c2, nc2 = (u1_0 & u2) | (fa3 & c2);
        *r0_out = 0x80u | (x0 & b0) | ((x1 & b1) << 1u) | ((x2 & b2) << 2u) | ((x3 & b3) << 3u) |
                  (nc0 << 4u) | (nc1 << 5u) | (nc2 << 6u);
    } else {
        *r0_out = 0u;
    }
    if (ok1) {
        uint32_t mR1 = mR0 ^ mar_x, mL1 = mL0 ^ mal_x, cR1 = cR0 ^ cer_e, cL1 = cL0 ^ cel_e;
        uint32_t fa0_1 = mR1 ^ cL1, s0_1 = fa0_1 ^ (mL1 ^ 1u), k0_1 = (mR1 & cL1) | (fa0_1 & (mL1 ^ 1u));
        uint32_t ncR1 = cR1 ^ 1u, fa1_1 = ncR1 ^ nrh, k1_1 = (ncR1 & nrh) | (fa1_1 & c0);
        uint32_t fa2_1 = k0_1 ^ k1_1, s2_1 = fa2_1 ^ s0_1, u1_1 = (k0_1 & k1_1) | (fa2_1 & s0_1);
        uint32_t nc0 = s2_1 ^ c1, u2 = s2_1 & c1, fa3 = u1_1 ^ u2, nc1 = fa3 ^ c2, nc2 = (u1_1 & u2) | (fa3 & c2);
        *r1_out = 0x80u | ((x0 ^ 1u) | b0) | (((x1 ^ 1u) | b1) << 1u) | (((x2 ^ 1u) | b2) << 2u) |
                  (((x3 ^ 1u) | b3) << 3u) | (nc0 << 4u) | (nc1 << 5u) | (nc2 << 6u);
    } else {
        *r1_out = 0u;
    }
    return ok0 | (ok1 << 1u);
}

typedef struct {
    uint32_t mask;
    uint16_t tag;
    uint8_t valid;
    uint8_t mrg;
} r42s_s32_slot_t;

R42S_INLINE uint32_t r42s_s32_slot_touch(r42s_s32_slot_t *s, uint16_t tag, uint32_t mask, uint8_t mrg) {
    if (!s->valid) {
        s->tag = tag;
        s->mask = mask;
        s->mrg = mrg;
        s->valid = 1u;
        return 1u;
    }
    if (s->tag == tag) {
        s->mask |= mask;
        s->mrg = 1u;
        return 2u;
    }
    return 0u;
}



#endif
#ifndef R42_DC1_KREY120_H
#define R42_DC1_KREY120_H

#include <stdint.h>

#ifndef R42_DC1_U32_TYPEDEF
#define R42_DC1_U32_TYPEDEF
typedef uint32_t r42_u32;
typedef uint64_t r42_u64;
#endif

typedef struct {
    r42_u64 a0, a1;
    r42_u64 b0, b1;
    r42_u64 c0, c1;
    r42_u64 k0, k1;
    r42_u64 v0, v1;
} r42_krey64_fast_t;

static inline r42_u32 r42_dc1_bitrev32(r42_u32 x) {
    x = ((x & 0x55555555u) << 1u) | ((x >> 1u) & 0x55555555u);
    x = ((x & 0x33333333u) << 2u) | ((x >> 2u) & 0x33333333u);
    x = ((x & 0x0F0F0F0Fu) << 4u) | ((x >> 4u) & 0x0F0F0F0Fu);
    x = ((x & 0x00FF00FFu) << 8u) | ((x >> 8u) & 0x00FF00FFu);
    return (x << 16u) | (x >> 16u);
}

static inline void r42_krey64f_init(r42_krey64_fast_t *s,
                                    r42_u32 kw0, r42_u32 kw1, r42_u32 kw2, r42_u32 kw3,
                                    r42_u32 vw0, r42_u32 vw1, r42_u32 vw2, r42_u32 vw3) {
    r42_u32 rk0 = r42_dc1_bitrev32(kw0), rk1 = r42_dc1_bitrev32(kw1), rk2 = r42_dc1_bitrev32(kw2);
    r42_u32 rv0 = r42_dc1_bitrev32(vw0), rv1 = r42_dc1_bitrev32(vw1), rv2 = r42_dc1_bitrev32(vw2), rv3 = r42_dc1_bitrev32(vw3);
    s->a0 = (r42_u64)rk1 | ((r42_u64)rk0 << 32u);
    s->a1 = (r42_u64)(rk2 & 0xFFFFFFF8u);
    s->b0 = (r42_u64)rv1 | ((r42_u64)rv0 << 32u);
    s->b1 = (r42_u64)(rv2 & 0xFFFFF000u);
    s->c0 = ((r42_u64)((rv3 << 20u) | 0x000FFFFFu)) | ((r42_u64)((rv2 << 20u) | (rv3 >> 12u)) << 32u);
    s->c1 = 0xFFFC0000ULL | (0xFFFFFFFFULL << 32u);
    s->k0 = (r42_u64)kw0 | ((r42_u64)kw1 << 32u);
    s->k1 = (r42_u64)kw2 | ((r42_u64)kw3 << 32u);
    s->v0 = (r42_u64)vw0 | ((r42_u64)vw1 << 32u);
    s->v1 = (r42_u64)vw2 | ((r42_u64)vw3 << 32u);
    for (r42_u32 r = 0u; r < 18u; r++) {
        r42_u64 a0 = s->a0, a1 = s->a1, b0 = s->b0, b1 = s->b1, c0 = s->c0, c1 = s->c1;
        r42_u64 a_lo = a1 | ((a0 & 0xFFFFFFFFULL) << 32u), a_hi = a0 >> 32u;
        r42_u64 b_lo = b1 | ((b0 & 0xFFFFFFFFULL) << 32u), b_hi = b0 >> 32u;
        r42_u64 a65 = (a_lo >> 30u) | (a_hi << 34u);
        r42_u64 a92 = (a_lo >>  3u) | (a_hi << 61u);
        r42_u64 a90 = (a_lo >>  5u) | (a_hi << 59u);
        r42_u64 a91 = (a_lo >>  4u) | (a_hi << 60u);
        r42_u64 a68 = (a_lo >> 27u) | (a_hi << 37u);
        r42_u64 b68 = (b_lo >> 27u) | (b_hi << 37u);
        r42_u64 b83 = (b_lo >> 12u) | (b_hi << 52u);
        r42_u64 b81 = (b_lo >> 14u) | (b_hi << 50u);
        r42_u64 b82 = (b_lo >> 13u) | (b_hi << 51u);
        r42_u64 b77 = (b_lo >> 18u) | (b_hi << 46u);
        r42_u64 c65 = (c1 >> 62u) | (c0 <<  2u);
        r42_u64 c110 = (c1 >> 17u) | (c0 << 47u);
        r42_u64 c108 = (c1 >> 19u) | (c0 << 45u);
        r42_u64 c109 = (c1 >> 18u) | (c0 << 46u);
        r42_u64 c86  = (c1 >> 41u) | (c0 << 23u);
        r42_u64 t1 = a65 ^ a92;
        r42_u64 t2 = b68 ^ b83;
        r42_u64 t3 = c65 ^ c110 ^ s->k0;
        r42_u64 n1 = t1 ^ (a90 & a91) ^ b77 ^ s->v0;
        r42_u64 n2 = t2 ^ (b81 & b82) ^ c86;
        r42_u64 n3 = t3 ^ (c108 & c109) ^ a68;
        s->a1 = a_hi; s->a0 = n3;
        s->b1 = b_hi; s->b0 = n1;
        s->c1 = c0;   s->c0 = n2;
        r42_u64 tk = s->k0; s->k0 = s->k1; s->k1 = tk;
        r42_u64 tv = s->v0; s->v0 = s->v1; s->v1 = tv;
    }
}

static inline r42_u64 r42_krey64f_step(r42_krey64_fast_t *s) {
    r42_u64 a0 = s->a0, a1 = s->a1, b0 = s->b0, b1 = s->b1, c0 = s->c0, c1 = s->c1;
    r42_u64 a_lo = a1 | ((a0 & 0xFFFFFFFFULL) << 32u), a_hi = a0 >> 32u;
    r42_u64 b_lo = b1 | ((b0 & 0xFFFFFFFFULL) << 32u), b_hi = b0 >> 32u;
    r42_u64 a65 = (a_lo >> 30u) | (a_hi << 34u);
    r42_u64 a92 = (a_lo >>  3u) | (a_hi << 61u);
    r42_u64 a90 = (a_lo >>  5u) | (a_hi << 59u);
    r42_u64 a91 = (a_lo >>  4u) | (a_hi << 60u);
    r42_u64 a68 = (a_lo >> 27u) | (a_hi << 37u);
    r42_u64 b68 = (b_lo >> 27u) | (b_hi << 37u);
    r42_u64 b83 = (b_lo >> 12u) | (b_hi << 52u);
    r42_u64 b81 = (b_lo >> 14u) | (b_hi << 50u);
    r42_u64 b82 = (b_lo >> 13u) | (b_hi << 51u);
    r42_u64 b77 = (b_lo >> 18u) | (b_hi << 46u);
    r42_u64 c65 = (c1 >> 62u) | (c0 <<  2u);
    r42_u64 c110 = (c1 >> 17u) | (c0 << 47u);
    r42_u64 c108 = (c1 >> 19u) | (c0 << 45u);
    r42_u64 c109 = (c1 >> 18u) | (c0 << 46u);
    r42_u64 c86  = (c1 >> 41u) | (c0 << 23u);
    r42_u64 t1 = a65 ^ a92;
    r42_u64 t2 = b68 ^ b83;
    r42_u64 t3 = c65 ^ c110 ^ s->k0;
    r42_u64 z  = t1 ^ t2 ^ t3;
    r42_u64 n1 = t1 ^ (a90 & a91) ^ b77 ^ s->v0;
    r42_u64 n2 = t2 ^ (b81 & b82) ^ c86;
    r42_u64 n3 = t3 ^ (c108 & c109) ^ a68;
    s->a1 = a_hi; s->a0 = n3;
    s->b1 = b_hi; s->b0 = n1;
    s->c1 = c0;   s->c0 = n2;
    r42_u64 tk = s->k0; s->k0 = s->k1; s->k1 = tk;
    r42_u64 tv = s->v0; s->v0 = s->v1; s->v1 = tv;
    return z;
}

static inline void r42_krey64f_draw_120(r42_krey64_fast_t *s, r42_u64 *r0, r42_u64 *r1) {
    *r0 = r42_krey64f_step(s);
    *r1 = r42_krey64f_step(s) & 0x00FFFFFFFFFFFFFFULL;
}

static inline void r42_unpack_120_cfg4_p0(
    r42_u64 r0, r42_u64 r1,
    r42_u32 *o_A17, r42_u32 *o_db, r42_u32 *o_gb, r42_u32 *o_hb, r42_u32 *o_ER15, r42_u32 *o_AL15) {
    *o_A17 = 0xb29c0ae4u | (((r42_u32)(r0&0x1ULL))<<1u) | (((r42_u32)((r0>>1u)&0x1ULL))<<3u) | (((r42_u32)((r0>>2u)&0x3ULL))<<13u) | (((r42_u32)((r0>>4u)&0x1ULL))<<24u) | (((r42_u32)((r0>>5u)&0x1ULL))<<26u);
    *o_db = 0x40010000u | ((r42_u32)((r0>>6u)&0x3fULL)) | (((r42_u32)((r0>>12u)&0x3ULL))<<7u) | (((r42_u32)((r0>>14u)&0x3fULL))<<10u) | (((r42_u32)((r0>>20u)&0x1ULL))<<17u) | (((r42_u32)((r0>>21u)&0x1ULL))<<19u) | (((r42_u32)((r0>>22u)&0xfULL))<<21u) | (((r42_u32)((r0>>26u)&0x7ULL))<<26u) | (((r42_u32)((r0>>29u)&0x1ULL))<<31u);
    *o_gb = 0x00140028u | ((r42_u32)((r0>>30u)&0x3ULL)) | (((r42_u32)((r0>>32u)&0x1ULL))<<6u) | (((r42_u32)((r0>>33u)&0x1ULL))<<11u) | (((r42_u32)((r0>>34u)&0x1ULL))<<14u) | (((r42_u32)((r0>>35u)&0x1ULL))<<24u) | (((r42_u32)((r0>>36u)&0x1ULL))<<29u) | (((r42_u32)((r0>>37u)&0x1ULL))<<31u);
    *o_hb = 0x00001400u | ((r42_u32)((r0>>38u)&0x1ffULL)) | (((r42_u32)((r0>>47u)&0x1ULL))<<11u) | (((r42_u32)((r0>>48u)&0x7ULL))<<13u) | (((r42_u32)((r0>>51u)&0x1ULL))<<17u) | (((r42_u32)((r0>>52u)&0x3ffULL))<<19u) | (((r42_u32)((r0>>62u)&0x1ULL))<<31u);
    *o_ER15 = 0x40000200u | (((r42_u32)(r0>>63u))|(((r42_u32)(r1&0xffULL))<<1u)) | (((r42_u32)((r1>>8u)&0x1ULL))<<11u) | (((r42_u32)((r1>>9u)&0x7ULL))<<13u) | (((r42_u32)((r1>>12u)&0x1fffULL))<<17u) | (((r42_u32)((r1>>25u)&0x1ULL))<<31u);
    *o_AL15 = ((r42_u32)((r1>>26u)&0xffffULL)) | (((r42_u32)((r1>>42u)&0x1fffULL))<<17u) | (((r42_u32)((r1>>55u)&0x1ULL))<<31u);
}

#endif
#ifndef R42_DC1_C2_WORD_H
#define R42_DC1_C2_WORD_H

#include <stdint.h>

#ifndef R42_DC1_U32_TYPEDEF
#define R42_DC1_U32_TYPEDEF
typedef uint32_t r42_u32;
typedef uint64_t r42_u64;
#endif

#ifndef R42_DC1_O_T_DEF
#define R42_DC1_O_T_DEF
typedef struct {
    r42_u32 cEL12, cER12, cAL8, cAR8, EL11_cL, EL11_cR, ne14L, ne14R;
    r42_u32 bA7L, bA7R, a109xL, a109xR, AL9, AR9, EL13, ER13, rhs15, rinv;
} r42_dc1_o_t;

typedef struct {
    r42_u32 T1_10_Lb, T1_10_Rb, CE10_Lb_nk, CE10_Rb_nk;
    r42_u32 CE10_Lb, CE10_Rb;
    r42_u32 AL10, AR10, T1_14_L, T1_14_R, T1_13_L, T1_13_R;
    r42_u32 eq17_ready;
} r42_dc1_stash_t;
#endif

#ifdef C2W_COUNT_GATES
static uint64_t g_c2w_and = 0ULL;
static uint64_t g_c2w_xor = 0ULL;
#define C2W_GA(n) (g_c2w_and += (uint64_t)(n))
#define C2W_GX(n) (g_c2w_xor += (uint64_t)(n))
#else
#define C2W_GA(n) ((void)0)
#define C2W_GX(n) ((void)0)
#endif

#define C2W_K16         0xe49b69c1u
#define C2W_K15         0xc19bf174u
#define C2W_K14         0x9bdc06a7u
#define C2W_A18         0xcf46aefdu
#define C2W_E18         0xde185ae6u
#define C2W_KW18L       0xe1e3b8acu
#define C2W_KW18R       0x61e3b8acu
#define C2W_KW17L       0xb450491eu
#define C2W_KW17R       0xc550691eu
#define C2W_K16R        0xea9969c1u
#define C2W_K15R        0x4047b2f4u
#define C2W_DW6P14      0xa08c4fdeu
#define C2W_CA1_19      0x02000040u
#define C2W_CA2_19      0x20140200u
#define C2W_CE1_19      0x20040200u
#define C2W_CE2_19      0x00000000u
#define C2W_CE1_20      0x00000200u
#define C2W_CE2_20      0x00082000u
#define C2W_C0V         0x10880084u
#define C2W_C2V         0x00800084u
#define C2W_C4V         0x40000200u
#define C2W_APM         0xa2140240u
#define C2W_M_A19       0x22140240u
#define C2W_M_E19       0x20040200u
#define C2W_S0_DK       0x20040200u
#define C2W_S0_MA19     0x4a8d10b8u
#define C2W_S1_ME19     0x42851098u
#define C2W_S1_ME20     0x4411218cu
#define C2W_DE15        0x80000200u
#define C2W_S1_DE15     0x42110048u

static inline r42_u32 c2w_rr(r42_u32 x, r42_u32 n) { return (x >> n) | (x << (32u - n)); }
static inline r42_u32 c2w_S0(r42_u32 x) { C2W_GX(64u); return c2w_rr(x, 2u) ^ c2w_rr(x, 13u) ^ c2w_rr(x, 22u); }
static inline r42_u32 c2w_S1(r42_u32 x) { C2W_GX(64u); return c2w_rr(x, 6u) ^ c2w_rr(x, 11u) ^ c2w_rr(x, 25u); }

static inline r42_u32 c2w_S0_d3(r42_u32 d3) {
    C2W_GX(9u);
    return (d3 >> 2u) | (d3 >> 13u) | (d3 >> 22u);
}
static inline r42_u32 c2w_S1_d3(r42_u32 d3) {
    C2W_GX(9u);
    return (d3 >> 6u) | (d3 >> 11u) | (d3 >> 25u);
}
static inline r42_u32 c2w_ch(r42_u32 e, r42_u32 f, r42_u32 g) { C2W_GA(32u); C2W_GX(64u); return g ^ (e & (f ^ g)); }
static inline r42_u32 c2w_chx(r42_u32 e, r42_u32 g, r42_u32 xfg) { C2W_GA(32u); C2W_GX(32u); return g ^ (e & xfg); }
static inline r42_u32 c2w_mjx(r42_u32 a, r42_u32 xab, r42_u32 xac) { C2W_GA(32u); C2W_GX(32u); return a ^ (xab & xac); }

static inline void c2w_csa32(r42_u32 a, r42_u32 b, r42_u32 c, r42_u32 *s, r42_u32 *co) {
    r42_u32 t = a ^ b;
    C2W_GA(31u); C2W_GX(126u);
    *s = t ^ c;
    *co = (a ^ (t & (a ^ c))) << 1u;
}
static inline void c2w_csa32_z(r42_u32 a, r42_u32 b, r42_u32 c, r42_u32 *s, r42_u32 *co) {
    r42_u32 t = a ^ b;
    C2W_GA(31u); C2W_GX(123u);
    *s = t ^ c;
    *co = (a ^ (t & (a ^ c))) << 1u;
}
static inline r42_u32 c2w_add2(r42_u32 a, r42_u32 b) { C2W_GA(31u); C2W_GX(123u); return a + b; }
static inline r42_u32 c2w_add2_z(r42_u32 a, r42_u32 b) { C2W_GA(30u); C2W_GX(119u); return a + b; }
static inline r42_u32 c2w_sub2(r42_u32 a, r42_u32 b) { C2W_GA(31u); C2W_GX(126u); return a - b; }
static inline r42_u32 c2w_add3(r42_u32 a, r42_u32 b, r42_u32 c) {
    r42_u32 s, co; c2w_csa32(a, b, c, &s, &co); return c2w_add2_z(s, co);
}
static inline r42_u32 c2w_sub_k(r42_u32 a, r42_u32 k) { C2W_GA(31u); C2W_GX(32u); return a - k; }

static inline r42_u32 c2w_cb_add(r42_u32 a, r42_u32 b, r42_u32 lo) {
    r42_u32 c = 0u, i;
    for (i = 0u; i < lo; i++) {
        r42_u32 ai = (a >> i) & 1u, bi = (b >> i) & 1u;
        if (i == 0u) { C2W_GA(1u); c = ai & bi; }
        else { r42_u32 t = ai ^ bi; C2W_GA(1u); C2W_GX(3u); c = ai ^ (t & (ai ^ c)); }
    }
    return c;
}
static inline r42_u32 c2w_cb_sub(r42_u32 a, r42_u32 b, r42_u32 lo) {
    r42_u32 c = 1u, i;
    for (i = 0u; i < lo; i++) {
        r42_u32 ai = (a >> i) & 1u, nbi = ((b >> i) & 1u) ^ 1u;
        if (i == 0u) { C2W_GA(1u); C2W_GX(1u); c = ai | nbi; }
        else { r42_u32 t = ai ^ nbi; C2W_GA(1u); C2W_GX(3u); c = ai ^ (t & (ai ^ c)); }
    }
    return c ^ 1u;
}

static inline r42_u32 c2w_add_hi3(r42_u32 base_lo, r42_u32 a_hi, r42_u32 b_hi) {
    C2W_GA(2u); C2W_GX(7u);
    return (base_lo & 0x1fffffffu) | ((a_hi + b_hi) & 0xe0000000u);
}
static inline r42_u32 c2w_sub_hi3(r42_u32 base_lo, r42_u32 a_hi, r42_u32 b_hi) {
    C2W_GA(2u); C2W_GX(10u);
    return (base_lo & 0x1fffffffu) | ((a_hi - b_hi) & 0xe0000000u);
}

static inline r42_u32 c2w_add2_ci(r42_u32 base_lo, r42_u32 a, r42_u32 b, r42_u32 lo, r42_u32 ci) {
    r42_u32 mask_lo = (1u << lo) - 1u, out = base_lo & mask_lo, c = ci & 1u, i;
    for (i = lo; i < 32u; i++) {
        r42_u32 ai = (a >> i) & 1u, bi = (b >> i) & 1u, t = ai ^ bi;
        if (i == 31u) { C2W_GX(2u); out |= (t ^ c) << 31u; }
        else { C2W_GA(1u); C2W_GX(4u); out |= (t ^ c) << i; c = ai ^ (t & (ai ^ c)); }
    }
    return out;
}

static inline r42_u32 c2w_sub2_ci(r42_u32 base_lo, r42_u32 a, r42_u32 b, r42_u32 lo, r42_u32 bi) {
    r42_u32 mask_lo = (1u << lo) - 1u, out = base_lo & mask_lo, c = (bi ^ 1u) & 1u, i;
    for (i = lo; i < 32u; i++) {
        r42_u32 ai = (a >> i) & 1u, nbi = ((b >> i) & 1u) ^ 1u, t = ai ^ nbi;
        if (i == 31u) { C2W_GX(2u); out |= (t ^ c) << 31u; }
        else { C2W_GA(1u); C2W_GX(4u); out |= (t ^ c) << i; c = ai ^ (t & (ai ^ c)); }
    }
    return out;
}
static inline r42_u32 c2w_sub_sum2_ci(r42_u32 base_lo, r42_u32 bc_lo, r42_u32 u, r42_u32 b, r42_u32 c,
                                      r42_u32 lo, r42_u32 ci_bc, r42_u32 bi_sub) {
    r42_u32 bc = c2w_add2_ci(bc_lo, b, c, lo, ci_bc);
    return c2w_sub2_ci(base_lo, u, bc, lo, bi_sub);
}

typedef struct {
    r42_dc1_o_t o;
    r42_dc1_stash_t s;
    r42_u32 EL17, ER17, EL16, ER16, EL15_0, ER15_0;
    r42_u32 AL13, AR13, AL12, AR12, T1_15_L, T1_15_R;
    r42_u32 EL14_0, ER14_0, EL13_0, ER13_0, AL11_0, AR11_0;
    r42_u32 T1_14_L0, T1_14_R0, AL10_0, AR10_0, T1_13_L0, T1_13_R0, AL9_0, AR9_0, T1_12_L0, T1_12_R0;
    r42_u32 u_cEL12, u_cER12, u_EL11L, u_EL11R;
    r42_u32 u_t10L, u_t10R, u_ce10L, u_ce10R;
    r42_u32 c_el14_h3, c_er14_h3, c_el13_h3, c_er13_h3;
    r42_u32 c_t14_L_h3, c_t14_R_h3, c_t13_L_h3, c_t13_R_h3;
    r42_u32 s1_er15_0, s1_el15_0, s1_e14_L0, s1_e14_R0, s0_a10_L0, s0_a10_R0;
    r42_u32 s0_a11_L0, s0_a11_R0, tk16_L, tk16_R;
    r42_u32 ch16_L0, ch16_R0, m12_L0, m12_R0, e1413_L0, e1413_R0, a109_L0, a109_R0;
    r42_u32 a12_ms0a11_L0, a12_ms0a11_R0, s0a10_pa109_L0, s0a10_pa109_R0;
    r42_u32 e1413_ps1_L0, e1413_ps1_R0, ce_diff0, t10_diff0, dw_p_ced0;
    r42_u32 cb0;
} r42_dc1_c2w_hoist_t;

static inline void bool_eval_outer_r42_c2w_hoist(
    r42_u32 in_A17, r42_u32 in_db, r42_u32 in_gb, r42_u32 in_hb, r42_u32 in_ER15, r42_u32 in_AL15,
    r42_dc1_c2w_hoist_t *h) {
    r42_u32 A17 = (in_A17 & ~0x00428120u) | 0x00000020u | C2W_APM | C2W_C0V;
    r42_u32 AL16 = in_db | C2W_CA1_19, AR16 = in_db | C2W_CA2_19;
    r42_u32 gb = in_gb & ~0x08420000u;
    r42_u32 EL17 = gb | C2W_CE1_20 | C2W_C2V, ER17 = gb | C2W_CE2_20 | C2W_C2V;
    r42_u32 EL16 = in_hb | C2W_CE1_19, ER16 = in_hb | C2W_CE2_19;
    r42_u32 ER15 = (in_ER15 & ~0xa0000000u) | C2W_C4V;
    C2W_GX(32u); r42_u32 EL15 = ER15 ^ C2W_DE15;
    r42_u32 AL15 = in_AL15;
    C2W_GX(1u); r42_u32 AR15 = AL15 ^ 0x80000000u;

    C2W_GX(32u); r42_u32 xL16_15 = AL16 ^ AL15;
    C2W_GX(32u); r42_u32 xR16_15 = xL16_15 ^ (C2W_M_A19 ^ 0x80000000u);
    C2W_GX(32u); r42_u32 x17_16L = A17 ^ AL16;
    C2W_GX(32u); r42_u32 x17_16R = x17_16L ^ C2W_M_A19;
    r42_u32 maj18L = c2w_mjx(AL16, x17_16L, xL16_15);
    r42_u32 maj18R = c2w_mjx(AR16, x17_16R, xR16_15);
    r42_u32 s0a17 = c2w_S0(A17);
    r42_u32 a18s = c2w_sub2(C2W_A18, s0a17);
    r42_u32 T1_18_L = c2w_sub2(a18s, maj18L);
    r42_u32 T1_18_R = c2w_sub2(a18s, maj18R);
    r42_u32 AL14 = c2w_add3(C2W_E18 - C2W_A18, s0a17, maj18L);
    r42_u32 AR14 = c2w_add3(C2W_E18 - C2W_A18, s0a17, maj18R);
    r42_u32 s1e17L = c2w_S1(EL17);
    C2W_GX(32u); r42_u32 s1e17R = s1e17L ^ C2W_S1_ME20;
    C2W_GX(32u); r42_u32 e16_15L = EL16 ^ EL15;
    C2W_GX(32u); r42_u32 e16_15R = e16_15L ^ (C2W_M_E19 ^ C2W_DE15);
    r42_u32 ch18L = c2w_chx(EL17, EL15, e16_15L);
    r42_u32 ch18R = c2w_chx(ER17, ER15, e16_15R);
    r42_u32 EL14 = c2w_sub2(c2w_sub2(c2w_sub2(T1_18_L, s1e17L), C2W_KW18L), ch18L);
    r42_u32 ER14 = c2w_sub2(c2w_sub2(c2w_sub2(T1_18_R, s1e17R), C2W_KW18R), ch18R);
    h->c_el14_h3 = c2w_add_hi3(EL14, EL14, ch18L & 0xe0000000u);
    h->c_er14_h3 = c2w_add_hi3(ER14, ER14, ch18R & 0xe0000000u);

    C2W_GX(32u); r42_u32 xL15_14 = AL15 ^ AL14;
    C2W_GX(32u); r42_u32 xR15_14 = AR15 ^ AR14;
    r42_u32 s0a16L = c2w_S0(AL16);
    C2W_GX(32u); r42_u32 s0a16R = s0a16L ^ C2W_S0_MA19;
    r42_u32 T1_17_L = c2w_sub2(c2w_sub2(A17, s0a16L), c2w_mjx(AL15, xL16_15, xL15_14));
    r42_u32 T1_17_R = c2w_sub2(c2w_sub2(A17, s0a16R), c2w_mjx(AR15, xR16_15, xR15_14));
    r42_u32 AL13 = c2w_sub2(EL17, T1_17_L);
    r42_u32 AR13 = c2w_sub2(ER17, T1_17_R);
    r42_u32 s1e16L = c2w_S1(EL16);
    C2W_GX(32u); r42_u32 s1e16R = s1e16L ^ C2W_S1_ME19;
    r42_u32 ch17L = c2w_ch(EL16, EL15, EL14);
    r42_u32 ch17R = c2w_ch(ER16, ER15, ER14);
    r42_u32 EL13 = c2w_sub2(c2w_sub2(c2w_sub2(T1_17_L, s1e16L), C2W_KW17L), ch17L);
    r42_u32 ER13 = c2w_sub2(c2w_sub2(c2w_sub2(T1_17_R, s1e16R), C2W_KW17R), ch17R);
    h->c_el13_h3 = c2w_add_hi3(EL13, EL13, ch17L & 0xe0000000u);
    h->c_er13_h3 = c2w_add_hi3(ER13, ER13, ch17R & 0xe0000000u);

    C2W_GX(32u); r42_u32 xL14_13 = AL14 ^ AL13;
    C2W_GX(32u); r42_u32 xR14_13 = AR14 ^ AR13;
    r42_u32 s0a15L = c2w_S0(AL15);
    C2W_GX(32u); r42_u32 s0a15R = s0a15L ^ C2W_S0_DK;
    r42_u32 T1_16_L = c2w_sub2(c2w_sub2(AL16, s0a15L), c2w_mjx(AL14, xL15_14, xL14_13));
    r42_u32 T1_16_R = c2w_sub2(c2w_sub2(AR16, s0a15R), c2w_mjx(AR14, xR15_14, xR14_13));
    r42_u32 AL12 = c2w_sub2(EL16, T1_16_L);
    r42_u32 AR12 = c2w_sub2(ER16, T1_16_R);

    C2W_GX(32u); r42_u32 xL13_12 = AL13 ^ AL12;
    C2W_GX(32u); r42_u32 xR13_12 = AR13 ^ AR12;
    r42_u32 T1_15_L = c2w_sub2(c2w_sub2(AL15, c2w_S0(AL14)), c2w_mjx(AL13, xL14_13, xL13_12));
    r42_u32 T1_15_R = c2w_sub2(c2w_sub2(AR15, c2w_S0(AR14)), c2w_mjx(AR13, xR14_13, xR13_12));
    r42_u32 AL11 = c2w_sub2(EL15, T1_15_L);
    r42_u32 AR11 = c2w_sub2(ER15, T1_15_R);

    C2W_GX(32u); r42_u32 xL12_11 = AL12 ^ AL11;
    C2W_GX(32u); r42_u32 xR12_11 = AR12 ^ AR11;
    r42_u32 m14L0 = c2w_mjx(AL12, xL13_12, xL12_11);
    r42_u32 m14R0 = c2w_mjx(AR12, xR13_12, xR12_11);
    r42_u32 T1_14_L = c2w_sub2(c2w_sub2(AL14, c2w_S0(AL13)), m14L0);
    r42_u32 T1_14_R = c2w_sub2(c2w_sub2(AR14, c2w_S0(AR13)), m14R0);
    h->c_t14_L_h3 = c2w_add_hi3(T1_14_L, T1_14_L, m14L0 & 0xe0000000u);
    h->c_t14_R_h3 = c2w_add_hi3(T1_14_R, T1_14_R, m14R0 & 0xe0000000u);
    r42_u32 AL10 = c2w_sub2(EL14, T1_14_L);
    r42_u32 AR10 = c2w_sub2(ER14, T1_14_R);

    C2W_GX(32u); r42_u32 xL11_10 = AL11 ^ AL10;
    C2W_GX(32u); r42_u32 xR11_10 = AR11 ^ AR10;
    r42_u32 m13L0 = c2w_mjx(AL11, xL12_11, xL11_10);
    r42_u32 m13R0 = c2w_mjx(AR11, xR12_11, xR11_10);
    r42_u32 T1_13_L = c2w_sub2(c2w_sub2(AL13, c2w_S0(AL12)), m13L0);
    r42_u32 T1_13_R = c2w_sub2(c2w_sub2(AR13, c2w_S0(AR12)), m13R0);
    h->c_t13_L_h3 = c2w_add_hi3(T1_13_L, T1_13_L, m13L0 & 0xe0000000u);
    h->c_t13_R_h3 = c2w_add_hi3(T1_13_R, T1_13_R, m13R0 & 0xe0000000u);
    r42_u32 AL9 = c2w_sub2(EL13, T1_13_L);
    r42_u32 AR9 = c2w_sub2(ER13, T1_13_R);

    C2W_GX(32u); r42_u32 xL10_9 = AL10 ^ AL9;
    C2W_GX(32u); r42_u32 xR10_9 = AR10 ^ AR9;
    r42_u32 s0a11L = c2w_S0(AL11), s0a11R = c2w_S0(AR11);
    r42_u32 a12_ms0a11_L = c2w_sub2(AL12, s0a11L);
    r42_u32 a12_ms0a11_R = c2w_sub2(AR12, s0a11R);
    r42_u32 m12L0 = c2w_mjx(AL10, xL11_10, xL10_9);
    r42_u32 m12R0 = c2w_mjx(AR10, xR11_10, xR10_9);
    r42_u32 T1_12_L = c2w_sub2(a12_ms0a11_L, m12L0);
    r42_u32 T1_12_R = c2w_sub2(a12_ms0a11_R, m12R0);

    r42_u32 s1_er15 = c2w_S1(ER15);
    C2W_GX(32u); r42_u32 s1_el15 = s1_er15 ^ C2W_S1_DE15;
    r42_u32 tk16_L = c2w_sub_k(T1_16_L, C2W_K16);
    r42_u32 tk16_R = c2w_sub_k(T1_16_R, C2W_K16R);
    r42_u32 u_cEL12 = c2w_sub2(tk16_L, s1_el15);
    r42_u32 u_cER12 = c2w_sub2(tk16_R, s1_er15);
    r42_u32 ch16L = c2w_ch(EL15, EL14, EL13);
    r42_u32 ch16R = c2w_ch(ER15, ER14, ER13);
    r42_u32 u_EL11L = c2w_sub_k(T1_15_L, C2W_K15);
    r42_u32 u_EL11R = c2w_sub_k(T1_15_R, C2W_K15R);
    r42_u32 s0a10L = c2w_S0(AL10), s0a10R = c2w_S0(AR10);
    r42_u32 s0a9L = c2w_S0(AL9), s0a9R = c2w_S0(AR9);
    r42_u32 s1e13L = c2w_S1(EL13), s1e13R = c2w_S1(ER13);
    r42_u32 s1e14L = c2w_S1(EL14), s1e14R = c2w_S1(ER14);

    h->o.cEL12 = c2w_sub2(u_cEL12, ch16L);
    h->o.cER12 = c2w_sub2(u_cER12, ch16R);
    h->o.cAL8 = c2w_sub2(h->o.cEL12, T1_12_L);
    h->o.cAR8 = c2w_sub2(h->o.cER12, T1_12_R);
    C2W_GA(32u); r42_u32 e1413L = EL14 & EL13;
    C2W_GA(32u); r42_u32 e1413R = ER14 & ER13;
    r42_u32 e1413_ps1_L = c2w_add2(s1e14L, e1413L);
    r42_u32 e1413_ps1_R = c2w_add2(s1e14R, e1413R);
    h->o.EL11_cL = c2w_sub2(u_EL11L, e1413_ps1_L);
    h->o.EL11_cR = c2w_sub2(u_EL11R, e1413_ps1_R);
    h->o.ne14L = ~EL14; h->o.ne14R = ~ER14;
    C2W_GA(32u); r42_u32 a109L = AL10 & AL9;
    C2W_GA(32u); r42_u32 a109R = AR10 & AR9;
    r42_u32 s0a10_pa109_L = c2w_add2(s0a10L, a109L);
    r42_u32 s0a10_pa109_R = c2w_add2(s0a10R, a109R);
    h->o.bA7L = c2w_sub2(s0a10_pa109_L, AL11);
    h->o.bA7R = c2w_sub2(s0a10_pa109_R, AR11);
    h->o.a109xL = xL10_9; h->o.a109xR = xR10_9;
    h->o.AL9 = AL9; h->o.AR9 = AR9; h->o.EL13 = EL13; h->o.ER13 = ER13;
    h->s.T1_10_Lb = c2w_sub2(AL10, s0a9L);
    h->s.T1_10_Rb = c2w_sub2(AR10, s0a9R);
    h->s.CE10_Lb_nk = c2w_sub2(T1_14_L, s1e13L);
    h->s.CE10_Rb_nk = c2w_sub2(T1_14_R, s1e13R);
    h->s.CE10_Lb = 0u; h->s.CE10_Rb = 0u;
    h->s.AL10 = AL10; h->s.AR10 = AR10;
    h->s.T1_14_L = T1_14_L; h->s.T1_14_R = T1_14_R;
    h->s.T1_13_L = T1_13_L; h->s.T1_13_R = T1_13_R;
    h->s.eq17_ready = 0u;
    r42_u32 ce_diff0 = c2w_sub2(h->s.CE10_Lb_nk, h->s.CE10_Rb_nk);
    r42_u32 t10_diff0 = c2w_sub2(h->s.T1_10_Rb, h->s.T1_10_Lb);
    r42_u32 dw_p_ced0 = c2w_add2(C2W_DW6P14, ce_diff0);
    h->o.rhs15 = c2w_add2(dw_p_ced0, t10_diff0);
    h->o.rinv = 0u;

    h->EL17 = EL17; h->ER17 = ER17; h->EL16 = EL16; h->ER16 = ER16;
    h->EL15_0 = EL15; h->ER15_0 = ER15;
    h->AL13 = AL13; h->AR13 = AR13; h->AL12 = AL12; h->AR12 = AR12;
    h->T1_15_L = T1_15_L; h->T1_15_R = T1_15_R;
    h->EL14_0 = EL14; h->ER14_0 = ER14; h->EL13_0 = EL13; h->ER13_0 = ER13;
    h->AL11_0 = AL11; h->AR11_0 = AR11;
    h->T1_14_L0 = T1_14_L; h->T1_14_R0 = T1_14_R;
    h->AL10_0 = AL10; h->AR10_0 = AR10;
    h->T1_13_L0 = T1_13_L; h->T1_13_R0 = T1_13_R;
    h->AL9_0 = AL9; h->AR9_0 = AR9;
    h->T1_12_L0 = T1_12_L; h->T1_12_R0 = T1_12_R;
    h->u_cEL12 = u_cEL12; h->u_cER12 = u_cER12;
    h->u_EL11L = u_EL11L; h->u_EL11R = u_EL11R;
    h->u_t10L = s0a9L; h->u_t10R = s0a9R;
    h->u_ce10L = s1e13L; h->u_ce10R = s1e13R;
    h->s1_er15_0 = s1_er15; h->s1_el15_0 = s1_el15;
    h->s1_e14_L0 = s1e14L; h->s1_e14_R0 = s1e14R;
    h->s0_a10_L0 = s0a10L; h->s0_a10_R0 = s0a10R;
    h->s0_a11_L0 = s0a11L; h->s0_a11_R0 = s0a11R;
    h->tk16_L = tk16_L; h->tk16_R = tk16_R;
    h->ch16_L0 = ch16L & 0x1fffffffu; h->ch16_R0 = ch16R & 0x1fffffffu;
    h->m12_L0 = m12L0 & 0x1fffffffu; h->m12_R0 = m12R0 & 0x1fffffffu;
    h->e1413_L0 = e1413L & 0x1fffffffu; h->e1413_R0 = e1413R & 0x1fffffffu;
    h->a109_L0 = a109L & 0x1fffffffu; h->a109_R0 = a109R & 0x1fffffffu;
    h->a12_ms0a11_L0 = a12_ms0a11_L & 0x7fu; h->a12_ms0a11_R0 = a12_ms0a11_R & 0x7fu;
    h->s0a10_pa109_L0 = s0a10_pa109_L & 0x7fu; h->s0a10_pa109_R0 = s0a10_pa109_R & 0x7fu;
    h->e1413_ps1_L0 = e1413_ps1_L & 0xfu; h->e1413_ps1_R0 = e1413_ps1_R & 0xfu;
    h->ce_diff0 = ce_diff0 & 0xfu; h->t10_diff0 = t10_diff0 & 0x7fu; h->dw_p_ced0 = dw_p_ced0 & 0xfu;

    h->cb0 = 0u;
    h->cb0 |= c2w_cb_sub(AL12, s0a11L, 7u) << 0u;
    h->cb0 |= c2w_cb_sub(AR12, s0a11R, 7u) << 1u;
    h->cb0 |= c2w_cb_sub(a12_ms0a11_L, m12L0, 7u) << 2u;
    h->cb0 |= c2w_cb_sub(a12_ms0a11_R, m12R0, 7u) << 3u;
    h->cb0 |= c2w_cb_sub(tk16_L, s1_el15, 4u) << 4u;
    h->cb0 |= c2w_cb_sub(tk16_R, s1_er15, 4u) << 5u;
    h->cb0 |= c2w_cb_sub(u_cEL12, ch16L, 4u) << 6u;
    h->cb0 |= c2w_cb_sub(u_cER12, ch16R, 4u) << 7u;
    h->cb0 |= c2w_cb_sub(h->o.cEL12, T1_12_L, 4u) << 8u;
    h->cb0 |= c2w_cb_sub(h->o.cER12, T1_12_R, 4u) << 9u;
    h->cb0 |= c2w_cb_add(s1e14L, e1413L, 4u) << 10u;
    h->cb0 |= c2w_cb_add(s1e14R, e1413R, 4u) << 11u;
    h->cb0 |= c2w_cb_sub(u_EL11L, e1413_ps1_L, 4u) << 12u;
    h->cb0 |= c2w_cb_sub(u_EL11R, e1413_ps1_R, 4u) << 13u;
    h->cb0 |= c2w_cb_add(s0a10L, a109L, 7u) << 14u;
    h->cb0 |= c2w_cb_add(s0a10R, a109R, 7u) << 15u;
    h->cb0 |= c2w_cb_sub(s0a10_pa109_L, AL11, 7u) << 16u;
    h->cb0 |= c2w_cb_sub(s0a10_pa109_R, AR11, 7u) << 17u;
    h->cb0 |= c2w_cb_sub(AL10, s0a9L, 7u) << 18u;
    h->cb0 |= c2w_cb_sub(AR10, s0a9R, 7u) << 19u;
    h->cb0 |= c2w_cb_sub(T1_14_L, s1e13L, 4u) << 20u;
    h->cb0 |= c2w_cb_sub(T1_14_R, s1e13R, 4u) << 21u;
    h->cb0 |= c2w_cb_sub(h->s.CE10_Lb_nk, h->s.CE10_Rb_nk, 4u) << 22u;
    h->cb0 |= c2w_cb_sub(h->s.T1_10_Rb, h->s.T1_10_Lb, 7u) << 23u;
    h->cb0 |= c2w_cb_add(C2W_DW6P14, ce_diff0, 4u) << 24u;
    h->cb0 |= c2w_cb_add(dw_p_ced0, t10_diff0, 4u) << 25u;
}

static inline void bool_eval_outer_r42_c2w_step(
    const r42_dc1_c2w_hoist_t *h, r42_u32 er29, r42_u32 er31,
    r42_dc1_o_t *o, r42_dc1_stash_t *st) {
    r42_u32 dm = ((er29 & 1u) << 29u) | ((er31 & 1u) << 31u);
    r42_u32 EL15 = h->EL15_0 ^ dm, ER15 = h->ER15_0 ^ dm;
    C2W_GX(2u);

    C2W_GA(6u); C2W_GX(12u);
    r42_u32 ch18L_hi = (EL15 ^ (h->EL17 & (h->EL16 ^ EL15))) & 0xe0000000u;
    r42_u32 ch18R_hi = (ER15 ^ (h->ER17 & (h->ER16 ^ ER15))) & 0xe0000000u;
    r42_u32 EL14 = c2w_sub_hi3(h->EL14_0, h->c_el14_h3, ch18L_hi);
    r42_u32 ER14 = c2w_sub_hi3(h->ER14_0, h->c_er14_h3, ch18R_hi);

    C2W_GA(6u); C2W_GX(12u);
    r42_u32 ch17L_hi = (EL14 ^ (h->EL16 & (EL15 ^ EL14))) & 0xe0000000u;
    r42_u32 ch17R_hi = (ER14 ^ (h->ER16 & (ER15 ^ ER14))) & 0xe0000000u;
    r42_u32 EL13 = c2w_sub_hi3(h->EL13_0, h->c_el13_h3, ch17L_hi);
    r42_u32 ER13 = c2w_sub_hi3(h->ER13_0, h->c_er13_h3, ch17R_hi);

    r42_u32 AL11 = c2w_sub_hi3(h->AL11_0, EL15, h->T1_15_L);
    r42_u32 AR11 = c2w_sub_hi3(h->AR11_0, ER15, h->T1_15_R);

    C2W_GA(6u); C2W_GX(12u);
    r42_u32 m14L_hi = (h->AL12 ^ ((h->AL13 ^ h->AL12) & (h->AL12 ^ AL11))) & 0xe0000000u;
    r42_u32 m14R_hi = (h->AR12 ^ ((h->AR13 ^ h->AR12) & (h->AR12 ^ AR11))) & 0xe0000000u;
    r42_u32 T1_14_L = c2w_sub_hi3(h->T1_14_L0, h->c_t14_L_h3, m14L_hi);
    r42_u32 T1_14_R = c2w_sub_hi3(h->T1_14_R0, h->c_t14_R_h3, m14R_hi);
    r42_u32 AL10 = c2w_sub_hi3(h->AL10_0, EL14, T1_14_L);
    r42_u32 AR10 = c2w_sub_hi3(h->AR10_0, ER14, T1_14_R);

    C2W_GA(6u); C2W_GX(12u);
    r42_u32 m13L_hi = (AL11 ^ ((h->AL12 ^ AL11) & (AL11 ^ AL10))) & 0xe0000000u;
    r42_u32 m13R_hi = (AR11 ^ ((h->AR12 ^ AR11) & (AR11 ^ AR10))) & 0xe0000000u;
    r42_u32 T1_13_L = c2w_sub_hi3(h->T1_13_L0, h->c_t13_L_h3, m13L_hi);
    r42_u32 T1_13_R = c2w_sub_hi3(h->T1_13_R0, h->c_t13_R_h3, m13R_hi);
    r42_u32 AL9 = c2w_sub_hi3(h->AL9_0, EL13, T1_13_L);
    r42_u32 AR9 = c2w_sub_hi3(h->AR9_0, ER13, T1_13_R);

    r42_u32 s0a11L = h->s0_a11_L0 ^ c2w_S0_d3((AL11 ^ h->AL11_0) & 0xe0000000u);
    r42_u32 s0a11R = h->s0_a11_R0 ^ c2w_S0_d3((AR11 ^ h->AR11_0) & 0xe0000000u);
    C2W_GX(6u);
    C2W_GA(6u); C2W_GX(12u);
    r42_u32 m12L = h->m12_L0 | ((AL10 ^ ((AL11 ^ AL10) & (AL10 ^ AL9))) & 0xe0000000u);
    r42_u32 m12R = h->m12_R0 | ((AR10 ^ ((AR11 ^ AR10) & (AR10 ^ AR9))) & 0xe0000000u);
    r42_u32 t12_tmpL = c2w_sub2_ci(h->a12_ms0a11_L0, h->AL12, s0a11L, 7u, (h->cb0 >> 0u) & 1u);
    r42_u32 t12_tmpR = c2w_sub2_ci(h->a12_ms0a11_R0, h->AR12, s0a11R, 7u, (h->cb0 >> 1u) & 1u);
    r42_u32 T1_12_L = c2w_sub2_ci(h->T1_12_L0, t12_tmpL, m12L, 7u, (h->cb0 >> 2u) & 1u);
    r42_u32 T1_12_R = c2w_sub2_ci(h->T1_12_R0, t12_tmpR, m12R, 7u, (h->cb0 >> 3u) & 1u);

    r42_u32 ds1_15 = c2w_S1_d3(dm);
    C2W_GX(6u);
    r42_u32 u_cEL12 = c2w_sub2_ci(h->u_cEL12, h->tk16_L, h->s1_el15_0 ^ ds1_15, 4u, (h->cb0 >> 4u) & 1u);
    r42_u32 u_cER12 = c2w_sub2_ci(h->u_cER12, h->tk16_R, h->s1_er15_0 ^ ds1_15, 4u, (h->cb0 >> 5u) & 1u);
    C2W_GA(6u); C2W_GX(12u);
    r42_u32 ch16L = h->ch16_L0 | ((EL13 ^ (EL15 & (EL14 ^ EL13))) & 0xe0000000u);
    r42_u32 ch16R = h->ch16_R0 | ((ER13 ^ (ER15 & (ER14 ^ ER13))) & 0xe0000000u);
    o->cEL12 = c2w_sub2_ci(h->o.cEL12, u_cEL12, ch16L, 4u, (h->cb0 >> 6u) & 1u);
    o->cER12 = c2w_sub2_ci(h->o.cER12, u_cER12, ch16R, 4u, (h->cb0 >> 7u) & 1u);
    o->cAL8 = c2w_sub2_ci(h->o.cAL8, o->cEL12, T1_12_L, 4u, (h->cb0 >> 8u) & 1u);
    o->cAR8 = c2w_sub2_ci(h->o.cAR8, o->cER12, T1_12_R, 4u, (h->cb0 >> 9u) & 1u);

    r42_u32 s1e14L = h->s1_e14_L0 ^ c2w_S1_d3((EL14 ^ h->EL14_0) & 0xe0000000u);
    r42_u32 s1e14R = h->s1_e14_R0 ^ c2w_S1_d3((ER14 ^ h->ER14_0) & 0xe0000000u);
    C2W_GX(6u);
    C2W_GA(6u);
    r42_u32 e1413L = h->e1413_L0 | ((EL14 & EL13) & 0xe0000000u);
    r42_u32 e1413R = h->e1413_R0 | ((ER14 & ER13) & 0xe0000000u);
    o->EL11_cL = c2w_sub_sum2_ci(h->o.EL11_cL, h->e1413_ps1_L0, h->u_EL11L, s1e14L, e1413L, 4u, (h->cb0 >> 10u) & 1u, (h->cb0 >> 12u) & 1u);
    o->EL11_cR = c2w_sub_sum2_ci(h->o.EL11_cR, h->e1413_ps1_R0, h->u_EL11R, s1e14R, e1413R, 4u, (h->cb0 >> 11u) & 1u, (h->cb0 >> 13u) & 1u);

    o->ne14L = ~EL14; o->ne14R = ~ER14;
    r42_u32 s0a10L = h->s0_a10_L0 ^ c2w_S0_d3((AL10 ^ h->AL10_0) & 0xe0000000u);
    r42_u32 s0a10R = h->s0_a10_R0 ^ c2w_S0_d3((AR10 ^ h->AR10_0) & 0xe0000000u);
    C2W_GX(6u);
    C2W_GA(6u);
    r42_u32 a109L = h->a109_L0 | ((AL10 & AL9) & 0xe0000000u);
    r42_u32 a109R = h->a109_R0 | ((AR10 & AR9) & 0xe0000000u);
    r42_u32 pa_L = c2w_add2_ci(h->s0a10_pa109_L0, s0a10L, a109L, 7u, (h->cb0 >> 14u) & 1u);
    r42_u32 pa_R = c2w_add2_ci(h->s0a10_pa109_R0, s0a10R, a109R, 7u, (h->cb0 >> 15u) & 1u);
    o->bA7L = c2w_sub2_ci(h->o.bA7L, pa_L, AL11, 7u, (h->cb0 >> 16u) & 1u);
    o->bA7R = c2w_sub2_ci(h->o.bA7R, pa_R, AR11, 7u, (h->cb0 >> 17u) & 1u);

    C2W_GX(6u);
    o->a109xL = (h->o.a109xL & 0x1fffffffu) | ((AL10 ^ AL9) & 0xe0000000u);
    o->a109xR = (h->o.a109xR & 0x1fffffffu) | ((AR10 ^ AR9) & 0xe0000000u);
    o->AL9 = AL9; o->AR9 = AR9; o->EL13 = EL13; o->ER13 = ER13;

    r42_u32 s0a9L = h->u_t10L ^ c2w_S0_d3((AL9 ^ h->AL9_0) & 0xe0000000u);
    r42_u32 s0a9R = h->u_t10R ^ c2w_S0_d3((AR9 ^ h->AR9_0) & 0xe0000000u);
    r42_u32 s1e13L = h->u_ce10L ^ c2w_S1_d3((EL13 ^ h->EL13_0) & 0xe0000000u);
    r42_u32 s1e13R = h->u_ce10R ^ c2w_S1_d3((ER13 ^ h->ER13_0) & 0xe0000000u);
    C2W_GX(12u);
    st->T1_10_Lb = c2w_sub2_ci(h->s.T1_10_Lb, AL10, s0a9L, 7u, (h->cb0 >> 18u) & 1u);
    st->T1_10_Rb = c2w_sub2_ci(h->s.T1_10_Rb, AR10, s0a9R, 7u, (h->cb0 >> 19u) & 1u);
    st->CE10_Lb_nk = c2w_sub2_ci(h->s.CE10_Lb_nk, T1_14_L, s1e13L, 4u, (h->cb0 >> 20u) & 1u);
    st->CE10_Rb_nk = c2w_sub2_ci(h->s.CE10_Rb_nk, T1_14_R, s1e13R, 4u, (h->cb0 >> 21u) & 1u);
    st->CE10_Lb = 0u; st->CE10_Rb = 0u;
    st->AL10 = AL10; st->AR10 = AR10;
    st->T1_14_L = T1_14_L; st->T1_14_R = T1_14_R;
    st->T1_13_L = T1_13_L; st->T1_13_R = T1_13_R;
    st->eq17_ready = 0u;
    {
        r42_u32 ce_d = c2w_sub2_ci(h->ce_diff0, st->CE10_Lb_nk, st->CE10_Rb_nk, 4u, (h->cb0 >> 22u) & 1u);
        r42_u32 t10_d = c2w_sub2_ci(h->t10_diff0, st->T1_10_Rb, st->T1_10_Lb, 7u, (h->cb0 >> 23u) & 1u);
        r42_u32 dw_c = c2w_add2_ci(h->dw_p_ced0, C2W_DW6P14, ce_d, 4u, (h->cb0 >> 24u) & 1u);
        o->rhs15 = c2w_add2_ci(h->o.rhs15, dw_c, t10_d, 4u, (h->cb0 >> 25u) & 1u);
    }
    o->rinv = 0u;
}

static inline void bool_eval_eq17_tail_r42_c2w(r42_dc1_o_t *o, r42_dc1_stash_t *st) {
    st->CE10_Lb = c2w_sub_k(st->CE10_Lb_nk, C2W_K14);
    st->CE10_Rb = c2w_sub_k(st->CE10_Rb_nk, C2W_K14);
    o->rinv = c2w_sub2(c2w_sub2(o->AR9, o->AL9), c2w_sub2(st->T1_13_R, st->T1_13_L));
    st->eq17_ready = 1u;
}

#endif
#ifndef PP_DERIVE_F6_AFF_TABLE_REV_H
#define PP_DERIVE_F6_AFF_TABLE_REV_H

#include <stdint.h>

static uint32_t pprev_rr32(uint32_t x, uint32_t n) { return (x >> n) | (x << (32u - n)); }
static uint32_t pprev_s0(uint32_t x) { return pprev_rr32(x, 7u) ^ pprev_rr32(x, 18u) ^ (x >> 3u); }
static uint32_t pprev_s0T(uint32_t m) { return ((m << 7u) | (m >> 25u)) ^ ((m << 18u) | (m >> 14u)) ^ (m << 3u); }
static uint32_t pprev_ds0_add(uint32_t w, uint32_t d) { return pprev_s0(w + d) - pprev_s0(w); }

static uint32_t pprev_pop32(uint32_t x) {
    x -= (x >> 1u) & 0x55555555u;
    x = (x & 0x33333333u) + ((x >> 2u) & 0x33333333u);
    x = (x + (x >> 4u)) & 0x0f0f0f0fu;
    return (x * 0x01010101u) >> 24u;
}

typedef struct {
    uint32_t R[32];
    uint32_t pv;
    uint32_t rhs;
} pprev_eqsys_t;

static void pprev_init_s0lin(uint32_t s0inv_out[32], uint32_t s0T_out[32]) {
    uint32_t A[32], I[32], r, j, c;
    for (r = 0u; r < 32u; r++) { A[r] = 0u; I[r] = 1u << r; }
    for (j = 0u; j < 32u; j++) {
        uint32_t y = pprev_s0(1u << j);
        s0T_out[j] = pprev_s0T(1u << j);
        for (r = 0u; r < 32u; r++) if ((y >> r) & 1u) A[r] |= 1u << j;
    }
    for (c = 0u; c < 32u; c++) {
        uint32_t p = c, t;
        while (p < 32u && !((A[p] >> c) & 1u)) p++;
        if (p != c && p < 32u) {
            t = A[c]; A[c] = A[p]; A[p] = t;
            t = I[c]; I[c] = I[p]; I[p] = t;
        }
        for (r = 0u; r < 32u; r++) {
            if (r != c && ((A[r] >> c) & 1u)) { A[r] ^= A[c]; I[r] ^= I[c]; }
        }
    }
    for (r = 0u; r < 32u; r++) s0inv_out[r] = I[r];
}

static uint32_t pprev_s0inv(uint32_t y, const uint32_t s0inv_rows[32]) {
    uint32_t x = 0u, r;
    for (r = 0u; r < 32u; r++) x |= (pprev_pop32(y & s0inv_rows[r]) & 1u) << r;
    return x;
}

static uint32_t pprev_add_eq(pprev_eqsys_t *E, uint32_t mv, uint32_t vv) {
    uint32_t v = vv & 1u, i = 32u;
    while (i-- > 0u) {
        uint32_t bm = 1u << i;
        if (mv & bm) {
            if (E->pv & bm) {
                mv ^= E->R[i];
                v ^= (E->rhs >> i) & 1u;
            } else {
                E->R[i] = mv;
                E->pv |= bm;
                if (v) E->rhs |= bm;
                return 1u;
            }
        }
    }
    return (v == 0u) ? 1u : 0u;
}

static void pprev_rref_cleanup(pprev_eqsys_t *E) {
    uint32_t i = 32u;
    while (i-- > 0u) {
        uint32_t bm = 1u << i;
        if (E->pv & bm) {
            uint32_t r;
            for (r = i + 1u; r < 32u; r++) {
                if ((E->pv & (1u << r)) && (E->R[r] & bm)) {
                    E->R[r] ^= E->R[i];
                    if ((E->rhs >> i) & 1u) E->rhs ^= (1u << r);
                }
            }
        }
    }
}

static int pp_derive_f6_aff_table_rev(
    uint32_t d6,
    uint32_t T,
    const uint32_t *ks,
    uint32_t nstg,
    const uint32_t *mps,
    uint32_t max_mp,
    const uint32_t s0inv_rows[32],
    const uint32_t s0T_rows[32],
    uint32_t *am_out,
    uint8_t  *na_out,
    uint8_t  *ar_out,
    uint32_t *nsol_out,
    uint32_t *bad_w_out)
{
    uint32_t st_b[33], st_c[33], st_g[33], sp = 0u;
    uint32_t basis[8][20];
    uint32_t w0 = 0u, has_w0 = 0u, nsol = 0u, bad_w = 0u;
    uint32_t acc[20];
    uint8_t  acc_r[20];
    uint32_t s, q;

    if (nstg > 8u || max_mp > 8u) return 1;
    for (s = 0u; s < nstg; s++) {
        if (ks[s] > 20u || mps[s] > max_mp) return 2;
        for (q = 0u; q < 20u; q++) basis[s][q] = 0u;
        na_out[s] = 0u;
        ar_out[s] = 0u;
        for (q = 0u; q < max_mp; q++) am_out[s * max_mp + q] = 0u;
    }
    for (q = 0u; q < 20u; q++) { acc[q] = 0u; acc_r[q] = 0u; }

    st_b[sp] = 0u; st_c[sp] = 0u; st_g[sp] = 0u; sp++;
    while (sp > 0u) {
        uint32_t b, c, g, tb, xb, ng;
        sp--;
        b = st_b[sp]; c = st_c[sp]; g = st_g[sp];
        if (b == 32u) {
            uint32_t x = pprev_s0inv(g, s0inv_rows);
            uint32_t cd = d6 ^ x, cs = T ^ g;
            uint32_t cx, cy, i, ok = 1u, fb[32], nf = 0u, m;
            pprev_eqsys_t E;
            if ((cd & 1u) || (cs & 1u)) continue;
            if ((((~d6 & ~cd & (cd >> 1u)) | (d6 & cd & ~(cd >> 1u))) & 0x7fffffffu) != 0u) continue;
            if ((((~T  & ~cs & (cs >> 1u)) | (T  & cs & ~(cs >> 1u))) & 0x7fffffffu) != 0u) continue;
            for (i = 0u; i < 32u; i++) E.R[i] = 0u;
            E.pv = 0u; E.rhs = 0u;
            cx = cd >> 1u; cy = cs >> 1u;
            for (i = 0u; i < 31u && ok; i++) {
                uint32_t bm = 1u << i;
                if ((x & bm) && !pprev_add_eq(&E, bm, (cx >> i) & 1u)) ok = 0u;
                if (ok && (g & bm) && !pprev_add_eq(&E, s0T_rows[i], (cy >> i) & 1u)) ok = 0u;
            }
            if (!ok) continue;

            pprev_rref_cleanup(&E);
            for (i = 0u; i < 32u; i++) if (!((E.pv >> i) & 1u)) fb[nf++] = i;
            if (nf > 24u) return 3;
            for (m = 0u; m < (1u << nf); m++) {
                uint32_t w = 0u, j, k = 32u;
                for (j = 0u; j < nf; j++) if ((m >> j) & 1u) w |= 1u << fb[j];

                while (k-- > 0u) {
                    uint32_t bm = 1u << k;
                    if (E.pv & bm) {
                        uint32_t pr = E.R[k] & ~bm;
                        if (((pprev_pop32(pr & w) & 1u) ^ ((E.rhs >> k) & 1u)) != 0u) w |= bm;
                    }
                }
                if (pprev_ds0_add(w, d6) == T) {
                    nsol++;
                    if (!has_w0) {
                        w0 = w; has_w0 = 1u;
                    } else {
                        uint32_t df = w ^ w0;
                        for (s = 0u; s < nstg; s++) {
                            uint32_t nb = ks[s];
                            uint32_t mask = (nb == 32u) ? 0xffffffffu : ((1u << nb) - 1u);
                            uint32_t v = df & mask;
                            q = nb;
                            while (q-- > 0u) {
                                if ((v >> q) & 1u) {
                                    if (basis[s][q]) v ^= basis[s][q];
                                    else { basis[s][q] = v; break; }
                                }
                            }
                        }
                    }
                } else {
                    bad_w++;
                }
            }
            continue;
        }
        tb = (T >> b) & 1u;
        xb = tb ^ c;
        ng = g | (xb << b);
        if (b == 31u) {
            st_b[sp] = 32u; st_c[sp] = 0u; st_g[sp] = ng; sp++;
        } else if (xb == 0u) {
            st_b[sp] = b + 1u; st_c[sp] = tb; st_g[sp] = ng; sp++;
        } else {
            st_b[sp] = b + 1u; st_c[sp] = 0u; st_g[sp] = ng; sp++;
            st_b[sp] = b + 1u; st_c[sp] = 1u; st_g[sp] = ng; sp++;
        }
    }

    if (has_w0) {
        for (s = 0u; s < nstg; s++) {
            uint32_t nb = ks[s], M[20], pivc[20], isp[20], nr = 0u, cr = 0u, cc, r, f, cnt = 0u, ar = 0u;
            for (q = 0u; q < 20u; q++) isp[q] = 0u;
            q = nb;
            while (q-- > 0u) if (basis[s][q]) M[nr++] = basis[s][q];
            cc = nb;
            while (cc-- > 0u && cr < nr) {
                uint32_t p = nr;
                for (r = cr; r < nr; r++) if ((M[r] >> cc) & 1u) { p = r; break; }
                if (p == nr) continue;
                if (p != cr) { uint32_t t = M[cr]; M[cr] = M[p]; M[p] = t; }
                for (r = 0u; r < nr; r++) if (r != cr && ((M[r] >> cc) & 1u)) M[r] ^= M[cr];
                pivc[cr] = cc; isp[cc] = 1u; cr++;
            }
            for (f = 0u; f < nb && cnt < mps[s]; f++) {
                if (!isp[f]) {
                    uint32_t mk = 1u << f, rv, tm, tr, ind = 0u;
                    for (r = 0u; r < cr; r++) if ((M[r] >> f) & 1u) mk |= 1u << pivc[r];
                    rv = pprev_pop32(mk & w0) & 1u;
                    tm = mk; tr = rv;
                    q = nb;
                    while (q-- > 0u) {
                        if ((tm >> q) & 1u) {
                            if (acc[q]) { tm ^= acc[q]; tr ^= (uint32_t)acc_r[q]; }
                            else { acc[q] = tm; acc_r[q] = (uint8_t)tr; ind = 1u; break; }
                        }
                    }
                    if (ind) {
                        am_out[s * max_mp + cnt] = mk;
                        ar |= rv << cnt;
                        cnt++;
                    }
                }
            }
            na_out[s] = (uint8_t)cnt;
            ar_out[s] = (uint8_t)ar;
        }
    }
    if (nsol_out) *nsol_out = nsol;
    if (bad_w_out) *bad_w_out = bad_w;
    return 0;
}

#endif
#ifndef DC7V3_Z16W14_H
#define DC7V3_Z16W14_H

#include <stdint.h>

typedef uint8_t  dc7w14_u8;
typedef uint32_t dc7w14_u32;

#ifndef DC7W14_AI
#if defined(__GNUC__) || defined(__clang__)
#define DC7W14_AI static __inline__ __attribute__((always_inline))
#else
#define DC7W14_AI static __inline__
#endif
#endif

#ifdef DC7_PROP_COUNT_GATES
static uint64_t g_dc7p_and = 0ULL;
static uint64_t g_dc7p_xor = 0ULL;
#define DC7W14_GA(n) (g_dc7p_and += (uint64_t)(n))
#define DC7W14_GX(n) (g_dc7p_xor += (uint64_t)(n))
#else
#define DC7W14_GA(n) ((void)0)
#define DC7W14_GX(n) ((void)0)
#endif

#define DC7V3_Z16W14_W15_LO_FREE 0x020100ffu
#define DC7V3_Z16W14_W14_MASK    0xffffc000u
#define DC7W14_M_W17   0x003f7f80u
#define DC7W14_M_W19   0xfff00fc0u
#define DC7W14_M_W21   0x07cfffffu

DC7W14_AI dc7w14_u32 dc7w14_rr(dc7w14_u32 x,dc7w14_u32 n){return (x>>n)|(x<<(32u-n));}
DC7W14_AI dc7w14_u32 dc7w14_S0(dc7w14_u32 x){DC7W14_GX(64u);return dc7w14_rr(x,2u)^dc7w14_rr(x,13u)^dc7w14_rr(x,22u);}
DC7W14_AI dc7w14_u32 dc7w14_S1(dc7w14_u32 x){DC7W14_GX(64u);return dc7w14_rr(x,6u)^dc7w14_rr(x,11u)^dc7w14_rr(x,25u);}
DC7W14_AI dc7w14_u32 dc7w14_s0(dc7w14_u32 x){DC7W14_GX(61u);return dc7w14_rr(x,7u)^dc7w14_rr(x,18u)^(x>>3u);}
DC7W14_AI dc7w14_u32 dc7w14_s1(dc7w14_u32 x){DC7W14_GX(54u);return dc7w14_rr(x,17u)^dc7w14_rr(x,19u)^(x>>10u);}
DC7W14_AI dc7w14_u32 dc7w14_ch(dc7w14_u32 e,dc7w14_u32 f,dc7w14_u32 g){DC7W14_GA(32u);DC7W14_GX(64u);return g^(e&(f^g));}
DC7W14_AI dc7w14_u32 dc7w14_chx(dc7w14_u32 e,dc7w14_u32 g,dc7w14_u32 xef){DC7W14_GA(32u);DC7W14_GX(32u);return g^(e&xef);}
DC7W14_AI dc7w14_u32 dc7w14_maj_x(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 xbc,dc7w14_u32 *xn){DC7W14_GA(32u);DC7W14_GX(64u);dc7w14_u32 t=a^b;*xn=t;return b^(t&xbc);}
DC7W14_AI void dc7w14_fa1(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 c,dc7w14_u32 *s,dc7w14_u32 *co){DC7W14_GA(1u);DC7W14_GX(4u);dc7w14_u32 t=a^b;*s=t^c;*co=a^(t&(a^c));}
DC7W14_AI void dc7w14_ha1(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 *s,dc7w14_u32 *co){DC7W14_GA(1u);DC7W14_GX(1u);*s=a^b;*co=a&b;}
DC7W14_AI void dc7w14_csa32(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 c,dc7w14_u32 *s,dc7w14_u32 *co){DC7W14_GA(31u);DC7W14_GX(126u);dc7w14_u32 t=a^b;*s=t^c;*co=(a^(t&(a^c)))<<1u;}
DC7W14_AI void dc7w14_csa32_c0z(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 c,dc7w14_u32 *s,dc7w14_u32 *co){DC7W14_GA(31u);DC7W14_GX(123u);dc7w14_u32 t=a^b;*s=t^c;*co=(a^(t&(a^c)))<<1u;}
DC7W14_AI dc7w14_u32 dc7w14_sub32(dc7w14_u32 a,dc7w14_u32 b){DC7W14_GA(31u);DC7W14_GX(126u);return a-b;}
DC7W14_AI dc7w14_u32 dc7w14_add32(dc7w14_u32 a,dc7w14_u32 b){DC7W14_GA(31u);DC7W14_GX(123u);return a+b;}
DC7W14_AI dc7w14_u32 dc7w14_add32_lsb0(dc7w14_u32 a,dc7w14_u32 b){DC7W14_GA(30u);DC7W14_GX(119u);return a+b;}
DC7W14_AI dc7w14_u32 dc7w14_add3v(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 c){dc7w14_u32 s,co;dc7w14_csa32(a,b,c,&s,&co);return dc7w14_add32_lsb0(s,co);}
DC7W14_AI dc7w14_u32 dc7w14_add4v(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 c,dc7w14_u32 d){dc7w14_u32 s0,c0,s1,c1;dc7w14_csa32(a,b,c,&s0,&c0);dc7w14_csa32_c0z(s0,d,c0,&s1,&c1);return dc7w14_add32_lsb0(s1,c1);}
DC7W14_AI dc7w14_u32 dc7w14_add3_k_c(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 c,dc7w14_u32 kv){dc7w14_u32 s0,c0,s1,c1,t=a^b;DC7W14_GA(31u);DC7W14_GX(32u);s0=t^kv;c0=((a&b)|(kv&t))<<1u;dc7w14_csa32_c0z(s0,c,c0,&s1,&c1);return dc7w14_add32_lsb0(s1,c1);}

static dc7w14_u32 dc7w14_add4_k_sp(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 c,dc7w14_u32 wk,dc7w14_u32 kv,dc7w14_u32 wm){
    dc7w14_u32 out=0u,c0=0u,c1=0u,c2=0u,c3=0u,nc=0u,i;
    for(i=0u;i<32u;i++){
        dc7w14_u32 v0=(a>>i)&1u,v1=(b>>i)&1u,v2=(c>>i)&1u,v3=0u,v4=0u,v5=0u,v6=0u,v7=0u,nv=3u,hk=(kv>>i)&1u;
        dc7w14_u32 oc0=0u,oc1=0u,oc2=0u,oc3=0u,onc=0u,sm,co;
        if((wm>>i)&1u){v3=(wk>>i)&1u;nv=4u;}
        if(nc>=1u){if(nv==3u)v3=c0;else v4=c0;nv++;}
        if(nc>=2u){if(nv==4u)v4=c1;else v5=c1;nv++;}
        if(nc>=3u){if(nv==5u)v5=c2;else v6=c2;nv++;}
        if(nc>=4u){if(nv==6u)v6=c3;else v7=c3;nv++;}
#define _W14P(x) do{if(onc==0u)oc0=(x);else if(onc==1u)oc1=(x);else if(onc==2u)oc2=(x);else oc3=(x);onc++;}while(0)
        while(nv+(hk?1u:0u)>=3u){
            if(hk){
                dc7w14_u32 x,y;
                if(nv==8u){x=v7;y=v6;}else if(nv==7u){x=v6;y=v5;}else if(nv==6u){x=v5;y=v4;}
                else if(nv==5u){x=v4;y=v3;}else if(nv==4u){x=v3;y=v2;}else if(nv==3u){x=v2;y=v1;}else{x=v1;y=v0;}
                if(i==31u){DC7W14_GX(1u);sm=x^y^1u;}else{DC7W14_GA(1u);DC7W14_GX(1u);sm=x^y^1u;co=x|y;_W14P(co);}
                nv-=2u;hk=0u;
                if(nv==0u)v0=sm;else if(nv==1u)v1=sm;else if(nv==2u)v2=sm;else if(nv==3u)v3=sm;else if(nv==4u)v4=sm;else if(nv==5u)v5=sm;else v6=sm;
                nv++;
            }else{
                dc7w14_u32 x,y,z;
                if(nv==8u){x=v7;y=v6;z=v5;}else if(nv==7u){x=v6;y=v5;z=v4;}else if(nv==6u){x=v5;y=v4;z=v3;}
                else if(nv==5u){x=v4;y=v3;z=v2;}else if(nv==4u){x=v3;y=v2;z=v1;}else{x=v2;y=v1;z=v0;}
                if(i==31u){DC7W14_GX(2u);sm=x^y^z;}else{dc7w14_fa1(x,y,z,&sm,&co);_W14P(co);}
                nv-=3u;
                if(nv==0u)v0=sm;else if(nv==1u)v1=sm;else if(nv==2u)v2=sm;else if(nv==3u)v3=sm;else if(nv==4u)v4=sm;else v5=sm;
                nv++;
            }
        }
        if(nv+hk==2u){
            if(hk){sm=v0^1u;if(i<31u)_W14P(v0);}
            else if(i==31u){DC7W14_GX(1u);sm=v0^v1;}
            else{dc7w14_ha1(v0,v1,&sm,&co);_W14P(co);}
            out|=sm<<i;
        }else out|=(hk?1u:v0)<<i;
#undef _W14P
        c0=oc0;c1=oc1;c2=oc2;c3=oc3;nc=onc;
    }
    return out;
}

static dc7w14_u32 dc7w14_add3_sp(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 wk,dc7w14_u32 wm){
    dc7w14_u32 out=0u,c0=0u,c1=0u,c2=0u,nc=0u,i;
    for(i=0u;i<32u;i++){
        dc7w14_u32 v0=(a>>i)&1u,v1=(b>>i)&1u,v2=0u,v3=0u,v4=0u,v5=0u,nv=2u;
        dc7w14_u32 oc0=0u,oc1=0u,oc2=0u,onc=0u,sm,co;
        if((wm>>i)&1u){v2=(wk>>i)&1u;nv=3u;}
        if(nc>=1u){if(nv==2u)v2=c0;else v3=c0;nv++;}
        if(nc>=2u){if(nv==3u)v3=c1;else v4=c1;nv++;}
        if(nc>=3u){if(nv==4u)v4=c2;else v5=c2;nv++;}
#define _W14P(x) do{if(onc==0u)oc0=(x);else if(onc==1u)oc1=(x);else oc2=(x);onc++;}while(0)
        while(nv>=3u){
            dc7w14_u32 x,y,z;
            if(nv==6u){x=v5;y=v4;z=v3;}else if(nv==5u){x=v4;y=v3;z=v2;}else if(nv==4u){x=v3;y=v2;z=v1;}else{x=v2;y=v1;z=v0;}
            if(i==31u){DC7W14_GX(2u);sm=x^y^z;}else{dc7w14_fa1(x,y,z,&sm,&co);_W14P(co);}
            nv-=3u;if(nv==0u)v0=sm;else if(nv==1u)v1=sm;else if(nv==2u)v2=sm;else v3=sm;nv++;
        }
        if(nv==2u){
            if(i==31u){DC7W14_GX(1u);sm=v0^v1;}else{dc7w14_ha1(v0,v1,&sm,&co);_W14P(co);}
            out|=sm<<i;
        }else out|=v0<<i;
#undef _W14P
        c0=oc0;c1=oc1;c2=oc2;nc=onc;
    }
    return out;
}

static dc7w14_u32 dc7w14_add7_k_r40(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 c,dc7w14_u32 d,dc7w14_u32 e,dc7w14_u32 s0w25,dc7w14_u32 w24){
    const dc7w14_u32 kv=0xa2bfe8a1u,m1=0xffffffffu,m2=0x40ffff80u;
    dc7w14_u32 out=0u,c0=0u,c1=0u,c2=0u,c3=0u,c4=0u,c5=0u,c6=0u,nc=0u,i;
    for(i=0u;i<32u;i++){
        dc7w14_u32 v0=(a>>i)&1u,v1=(b>>i)&1u,v2=(c>>i)&1u,v3=(d>>i)&1u,v4=(e>>i)&1u;
        dc7w14_u32 v5=0u,v6=0u,v7=0u,v8=0u,v9=0u,v10=0u,v11=0u,v12=0u,v13=0u;
        dc7w14_u32 nv=5u,hk=(kv>>i)&1u,oc0=0u,oc1=0u,oc2=0u,oc3=0u,oc4=0u,oc5=0u,oc6=0u,onc=0u,sm,co;
#define _W14A(vl) do{if(nv==5u)v5=(vl);else if(nv==6u)v6=(vl);else if(nv==7u)v7=(vl);else if(nv==8u)v8=(vl);else if(nv==9u)v9=(vl);else if(nv==10u)v10=(vl);else if(nv==11u)v11=(vl);else if(nv==12u)v12=(vl);else v13=(vl);nv++;}while(0)
        if((m1>>i)&1u)_W14A((s0w25>>i)&1u);
        if((m2>>i)&1u)_W14A((w24>>i)&1u);
        if(nc>=1u)_W14A(c0);
        if(nc>=2u)_W14A(c1);
        if(nc>=3u)_W14A(c2);
        if(nc>=4u)_W14A(c3);
        if(nc>=5u)_W14A(c4);
        if(nc>=6u)_W14A(c5);
        if(nc>=7u)_W14A(c6);
#undef _W14A
#define _W14P(x) do{if(onc==0u)oc0=(x);else if(onc==1u)oc1=(x);else if(onc==2u)oc2=(x);else if(onc==3u)oc3=(x);else if(onc==4u)oc4=(x);else if(onc==5u)oc5=(x);else oc6=(x);onc++;}while(0)
#define _W14R(q) ((q)==0u?v0:(q)==1u?v1:(q)==2u?v2:(q)==3u?v3:(q)==4u?v4:(q)==5u?v5:(q)==6u?v6:(q)==7u?v7:(q)==8u?v8:(q)==9u?v9:(q)==10u?v10:(q)==11u?v11:(q)==12u?v12:v13)
#define _W14W(q,vl) do{dc7w14_u32 _ii=(q),_vv=(vl);if(_ii==0u)v0=_vv;else if(_ii==1u)v1=_vv;else if(_ii==2u)v2=_vv;else if(_ii==3u)v3=_vv;else if(_ii==4u)v4=_vv;else if(_ii==5u)v5=_vv;else if(_ii==6u)v6=_vv;else if(_ii==7u)v7=_vv;else if(_ii==8u)v8=_vv;else if(_ii==9u)v9=_vv;else if(_ii==10u)v10=_vv;else if(_ii==11u)v11=_vv;else if(_ii==12u)v12=_vv;else v13=_vv;}while(0)
        while(nv+(hk?1u:0u)>=3u){
            if(hk){
                dc7w14_u32 x=_W14R(nv-1u),y=_W14R(nv-2u);
                if(i==31u){DC7W14_GX(1u);sm=x^y^1u;}else{DC7W14_GA(1u);DC7W14_GX(1u);sm=x^y^1u;co=x|y;_W14P(co);}
                nv-=2u;hk=0u;_W14W(nv,sm);nv++;
            }else{
                dc7w14_u32 x=_W14R(nv-1u),y=_W14R(nv-2u),z=_W14R(nv-3u);
                if(i==31u){DC7W14_GX(2u);sm=x^y^z;}else{dc7w14_fa1(x,y,z,&sm,&co);_W14P(co);}
                nv-=3u;_W14W(nv,sm);nv++;
            }
        }
        if(nv+hk==2u){
            if(hk){sm=v0^1u;if(i<31u)_W14P(v0);}
            else if(i==31u){DC7W14_GX(1u);sm=v0^v1;}
            else{dc7w14_ha1(v0,v1,&sm,&co);_W14P(co);}
            out|=sm<<i;
        }else out|=(hk?1u:v0)<<i;
#undef _W14R
#undef _W14W
#undef _W14P
        c0=oc0;c1=oc1;c2=oc2;c3=oc3;c4=oc4;c5=oc5;c6=oc6;nc=onc;
    }
    return out;
}

static dc7w14_u32 dc7w14_add2_bm(dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 bm){
    dc7w14_u32 out=0u,c=0u,cnz=0u,i;
    for(i=0u;i<32u;i++){
        dc7w14_u32 ai=(a>>i)&1u,hb=(bm>>i)&1u,bi=hb?((b>>i)&1u):0u,si,co;
        if(!hb&&!cnz){si=ai;co=0u;}
        else if(!hb){if(i==31u){DC7W14_GX(1u);si=ai^c;co=0u;}else dc7w14_ha1(ai,c,&si,&co);}
        else if(!cnz){if(i==31u){DC7W14_GX(1u);si=ai^bi;co=0u;}else{dc7w14_ha1(ai,bi,&si,&co);cnz=1u;}}
        else{if(i==31u){DC7W14_GX(2u);si=ai^bi^c;co=0u;}else dc7w14_fa1(ai,bi,c,&si,&co);}
        out|=si<<i;c=co;
    }
    return out;
}

static dc7w14_u32 dc7w14_add2_lo(dc7w14_u32 a,dc7w14_u32 w_lo){
    dc7w14_u32 out=0u,c=0u,i;
    for(i=0u;i<32u;i++){
        dc7w14_u32 ai=(a>>i)&1u,si,co;
        if(i==0u)dc7w14_ha1(ai,w_lo&1u,&si,&co);
        else if(i<26u)dc7w14_fa1(ai,(w_lo>>i)&1u,c,&si,&co);
        else if(i==31u){DC7W14_GX(1u);si=ai^c;co=0u;}
        else dc7w14_ha1(ai,c,&si,&co);
        out|=si<<i;c=co;
    }
    return out;
}

static dc7w14_u32 dc7w14_add_top_c(dc7w14_u32 x,dc7w14_u32 q){
    dc7w14_u32 qs,out,c=0u,st=0u,i;
    if(q==0u)return x;
    qs=q<<26u;out=x&0x03ffffffu;
    for(i=26u;i<32u;i++){
        dc7w14_u32 xi=(x>>i)&1u,qi=(qs>>i)&1u;
        if(!st){if(!qi)out|=xi<<i;else{out|=(xi^1u)<<i;c=xi;st=1u;}}
        else if(i==31u){DC7W14_GX(1u);out|=(xi^qi^c)<<31u;}
        else if(!qi){dc7w14_u32 si,co;dc7w14_ha1(xi,c,&si,&co);out|=si<<i;c=co;}
        else{DC7W14_GA(1u);DC7W14_GX(1u);out|=(xi^c^1u)<<i;c=xi|c;}
    }
    return out;
}

static dc7w14_u32 dc7w14_add_const_lo(dc7w14_u32 w_lo,dc7w14_u32 kv){
    dc7w14_u32 out=0u,c=0u,st=0u,i;
    for(i=0u;i<32u;i++){
        dc7w14_u32 ki=(kv>>i)&1u,wi=(i<26u)?((w_lo>>i)&1u):0u;
        if(i<26u){
            if(!st){if(!ki)out|=wi<<i;else{out|=(wi^1u)<<i;c=wi;st=1u;}}
            else if(ki){DC7W14_GA(1u);DC7W14_GX(1u);out|=(wi^c^1u)<<i;c=wi|c;}
            else{dc7w14_u32 si,co;dc7w14_ha1(wi,c,&si,&co);out|=si<<i;c=co;}
        }else{if(ki)out|=(c^1u)<<i;else{out|=c<<i;c=0u;}}
    }
    return out;
}

typedef struct {dc7w14_u32 a,b,s,c,p;} dc7w14_prop_t;
typedef struct {dc7w14_u32 a,b,ak,bk,p,s0,c0,p0,s,c1;} dc7w14_prop3k_t;
typedef struct {dc7w14_u32 w17,w19,w21,w23,w25,w27,s1w24,s1w25,s1w27,s0w15,s0w17,s0w19,s0w21,s0w23,s0w24,s0w25;} dc7w14_lin_t;
typedef struct {dc7w14_u32 a15,b15,c15,e15,f15,g15,a16_b0,e16_b0,c26,c28,c29,c_r16,c_r17,c_r18,ef15_x,ab15_x,w14;} dc7w14_bh_t;
typedef struct {dc7w14_u32 w15_0,w14,a16_0,e16_0,xab16_lo,xef16_lo,c_r17_h,c_r18_h,c_r19_h,c_r22_h,c26_h,c28_h,c29_h,c30_h,c31_h;dc7w14_lin_t lin0;} dc7w14_sh_t;
typedef struct {dc7w14_u32 e16_top,a16_top,S1v,S0v,e17,a17;} dc7w14_r16_st_t;
typedef struct {dc7w14_u32 a,b,c,e,f,g,h,w39,w34,w26,w25,w15,nb42,xp;} dc7w14_out_t;
typedef struct {dc7w14_prop_t p17h,p28h;} dc7w14_gray_t;
typedef struct {
    dc7w14_u32
    v000000,v000001,v000010,v000011,v000100,v000101,v000110,v000111,
    v001000,v001001,v001010,v001011,v001100,v001101,v001110,v001111,
    v010000,v010001,v010010,v010011,v010100,v010101,v010110,v010111,
    v011000,v011001,v011010,v011011,v011100,v011101,v011110,v011111,
    v100000,v100001,v100010,v100011,v100100,v100101,v100110,v100111,
    v101000,v101001,v101010,v101011,v101100,v101101,v101110,v101111,
    v110000,v110001,v110010,v110011,v110100,v110101,v110110,v110111,
    v111000,v111001,v111010,v111011,v111100,v111101,v111110,v111111;
} dc7w14_t64_t;
typedef struct {
    dc7w14_t64_t p17,p19,p26,p28,p29,p30,p31,p32,p34,p37,p38,p39;
} dc7w14_trees_t;

static void dc7w14_prop_init0(dc7w14_prop_t *nd,dc7w14_u32 a,dc7w14_u32 b){
    dc7w14_u32 p=a^b,c=0u,s=0u,i;
    nd->a=a;nd->b=b;nd->p=p;
    for(i=0u;i<32u;i++){
        dc7w14_u32 pi=(p>>i)&1u,ai=(a>>i)&1u,ci=(c>>i)&1u;s|=(pi^ci)<<i;
        if(i<31u){dc7w14_u32 cn=(i==0u)?(ai&(b&1u)):(ai^(pi&(ai^ci)));c|=cn<<(i+1u);}
    }
    DC7W14_GA(31u);DC7W14_GX(123u);nd->s=s;nd->c=c;
}

static void dc7w14_prop_init0_bm(dc7w14_prop_t *nd,dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 bm){
    dc7w14_u32 c=0u,s=0u,cnz=0u,i;
    nd->a=a;nd->b=b;nd->p=a^b;
    for(i=0u;i<32u;i++){
        dc7w14_u32 ai=(a>>i)&1u,hb=(bm>>i)&1u,bi=hb?((b>>i)&1u):0u,ci=(c>>i)&1u;
        if(!hb&&!cnz)s|=ai<<i;
        else if(!hb){if(i==31u){DC7W14_GX(1u);s|=(ai^ci)<<31u;}else{dc7w14_u32 sm,co;dc7w14_ha1(ai,ci,&sm,&co);s|=sm<<i;c|=co<<(i+1u);}}
        else if(!cnz){if(i==31u){DC7W14_GX(1u);s|=(ai^bi)<<31u;}else{dc7w14_u32 sm,co;dc7w14_ha1(ai,bi,&sm,&co);s|=sm<<i;c|=co<<(i+1u);cnz=1u;}}
        else{if(i==31u){DC7W14_GX(2u);s|=(ai^bi^ci)<<31u;}else{dc7w14_u32 sm,co;dc7w14_fa1(ai,bi,ci,&sm,&co);s|=sm<<i;c|=co<<(i+1u);}}
    }
    nd->s=s;nd->c=c;
}

static void dc7w14_prop_init0_3k(dc7w14_prop3k_t *nd,dc7w14_u32 a,dc7w14_u32 b,dc7w14_u32 kv){
    dc7w14_u32 s0=a^b^kv,c0=((a&b)|(a&kv)|(b&kv))<<1u,s=0u,c1=0u,i;
    nd->a=a;nd->b=b;nd->ak=a^kv;nd->bk=b^kv;nd->p=a^b;
    nd->s0=s0;nd->c0=c0;nd->p0=s0^c0;
    for(i=0u;i<32u;i++){
        dc7w14_u32 x=(s0>>i)&1u,y=(c0>>i)&1u,ci=(c1>>i)&1u;
        s|=(x^y^ci)<<i;
        if(i<31u)c1|=((x&y)|(x&ci)|(y&ci))<<(i+1u);
    }
    DC7W14_GA(61u);DC7W14_GX(341u);
    nd->s=s;nd->c1=c1;
}

static void dc7w14_prop_step(const dc7w14_prop_t *par,dc7w14_prop_t *dst,dc7w14_u32 ma,dc7w14_u32 mb){
    dc7w14_u32 na=par->a^ma,nb=par->b^mb,p=par->p^(ma^mb),s=par->s,c=par->c,dc=0u,dcnz=0u,i;
    for(i=0u;i<32u;i++){
        dc7w14_u32 fa=(ma>>i)&1u,fb=(mb>>i)&1u;
        if(!fa&&!fb){
            if(!dcnz)continue;
            DC7W14_GX(1u);c^=dc<<i;s^=dc<<i;
            if(i<31u){DC7W14_GA(1u);dc&=(par->p>>i)&1u;}
        }else if(fa&&!fb){
            if(!dcnz){
                s^=1u<<i;
                if(i<31u){DC7W14_GX(1u);dc=((par->b>>i)^(par->c>>i))&1u;dcnz=1u;}
            }else{
                DC7W14_GX(1u);c^=dc<<i;s^=(1u^dc)<<i;
                if(i<31u){DC7W14_GA(1u);DC7W14_GX(2u);dc=(((par->b>>i)^(par->c>>i))&1u)^(dc&(((par->p>>i)&1u)^1u));}
            }
        }else if(!fa&&fb){
            if(!dcnz){
                s^=1u<<i;
                if(i<31u){DC7W14_GX(1u);dc=((par->a>>i)^(par->c>>i))&1u;dcnz=1u;}
            }else{
                DC7W14_GX(1u);c^=dc<<i;s^=(1u^dc)<<i;
                if(i<31u){DC7W14_GA(1u);DC7W14_GX(2u);dc=(((par->a>>i)^(par->c>>i))&1u)^(dc&(((par->p>>i)&1u)^1u));}
            }
        }else{
            if(!dcnz){
                if(i<31u){dc=((par->p>>i)&1u)^1u;dcnz=1u;}
            }else{
                DC7W14_GX(1u);c^=dc<<i;s^=dc<<i;
                if(i<31u){DC7W14_GA(1u);dc=dc|(((par->p>>i)&1u)^1u);}
            }
        }
    }
    dst->a=na;dst->b=nb;dst->s=s;dst->c=c;dst->p=p;
}

static void dc7w14_prop3k_step(const dc7w14_prop3k_t *par,dc7w14_prop3k_t *dst,dc7w14_u32 ma,dc7w14_u32 mb){
    dc7w14_u32 fs_w=ma^mb,s0=par->s0^fs_w,c0=par->c0,p0=par->p0^fs_w,s=par->s^fs_w,c1=par->c1;
    dc7w14_u32 dc=0u,fc=0u,nfc=0u,fc_live=0u,dc_live=0u,i;
    for(i=0u;i<32u;i++){
        dc7w14_u32 fa=(ma>>i)&1u,fb=(mb>>i)&1u,fs=fa^fb;
        if(i<31u){
            if(fa&&!fb)nfc=(par->bk>>i)&1u;
            else if(!fa&&fb)nfc=(par->ak>>i)&1u;
            else if(fa&&fb)nfc=((par->p>>i)&1u)^1u;
            else nfc=0u;
        }else nfc=0u;
        if(!fs&&!fc_live&&!dc_live){
        }else if(!fc_live&&!dc_live){
            if(i<31u){DC7W14_GX(1u);dc=((par->c0>>i)^(par->c1>>i))&1u;dc_live=1u;}
        }else if(fc_live&&!dc_live){
            DC7W14_GX(1u);c0^=fc<<i;p0^=fc<<i;s^=fc<<i;
            if(i<31u){
                if(!fs){DC7W14_GA(1u);DC7W14_GX(1u);dc=fc&(((par->s0>>i)^(par->c1>>i))&1u);}
                else{DC7W14_GA(1u);DC7W14_GX(3u);dc=(((par->c0>>i)^(par->c1>>i))&1u)^(fc&((((par->s0>>i)^(par->c1>>i))&1u)^1u));}
                dc_live=1u;
            }
        }else if(!fc_live&&dc_live){
            DC7W14_GX(1u);c1^=dc<<i;s^=dc<<i;
            if(i<31u){
                if(!fs){DC7W14_GA(1u);dc&=(par->p0>>i)&1u;}
                else{DC7W14_GA(1u);DC7W14_GX(2u);dc=(((par->c0>>i)^(par->c1>>i))&1u)^(dc&(((par->p0>>i)&1u)^1u));}
            }
        }else{
            DC7W14_GX(2u);c0^=fc<<i;p0^=fc<<i;c1^=dc<<i;s^=(fc^dc)<<i;
            if(i<31u){
                dc7w14_u32 _a=((par->s0>>i)&1u)^fs,_b=((par->c0>>i)&1u)^fc,_c=((par->c1>>i)&1u)^dc,_t=_a^_b,_co=_a^(_t&(_a^_c));
                DC7W14_GA(1u);DC7W14_GX(4u);
                dc=_co^((par->c1>>(i+1u))&1u);
            }
        }
        if(i<31u){fc_live=(fa||fb)?1u:0u;fc=fc_live?nfc:0u;}
    }
    dst->a=par->a^ma;dst->b=par->b^mb;dst->ak=par->ak^ma;dst->bk=par->bk^mb;
    dst->p=par->p^fs_w;dst->s0=s0;dst->c0=c0;dst->p0=p0;dst->s=s;dst->c1=c1;
}

DC7W14_AI void dc7v3_z16w14_init_b0(dc7w14_u32 c26,dc7w14_u32 c28,dc7w14_u32 c29,dc7w14_u32 f,
    dc7w14_u32 *w0,dc7w14_u32 *w1,dc7w14_u32 *w2,dc7w14_u32 *w3,dc7w14_u32 *w4,dc7w14_u32 *w5,dc7w14_u32 *w6,dc7w14_u32 *w7,
    dc7w14_u32 *w8,dc7w14_u32 *w9,dc7w14_u32 *w10,dc7w14_u32 *w11,dc7w14_u32 *w12,dc7w14_u32 *w13,dc7w14_u32 *w14,dc7w14_u32 *w15){
    *w15=0u;*w14=f;*w13=c29-dc7w14_s0(f);
    *w12=c28-dc7w14_s0(*w13);*w11=0u-dc7w14_s0(*w12);*w10=c26-dc7w14_s0(*w11);*w9=0u-dc7w14_s0(*w10);
    *w8=0u-dc7w14_s0(*w9);*w7=0u-dc7w14_s0(*w8);*w6=0u-dc7w14_s0(*w7);*w5=0u-(f+dc7w14_s0(*w6));
    *w4=0u-(*w13+dc7w14_s0(*w5));*w3=0u-(*w12+dc7w14_s0(*w4));*w2=0u-(*w11+dc7w14_s0(*w3));
    *w1=0u-(*w10+dc7w14_s0(*w2));*w0=0u-(dc7w14_s1(f)+*w9+dc7w14_s0(*w1));
}

static void dc7v3_z16w14_lin_from_w15lo(dc7w14_u32 x,dc7w14_lin_t *o){
    dc7w14_u32 w17,w19,w21,w23,w24,w25,w27,s0w15;
    DC7W14_GX(8u);
    w17=dc7w14_rr(x,17u)^dc7w14_rr(x,19u)^(x>>10u);
    w19=dc7w14_s1(w17);w21=dc7w14_s1(w19);w23=dc7w14_s1(w21);w24=w17<<1u;w25=dc7w14_s1(w23);w27=dc7w14_s1(w25);
    o->w17=w17;o->w19=w19;o->w21=w21;o->w23=w23;o->w25=w25;o->w27=w27;
    o->s1w24=dc7w14_s1(w24);o->s1w25=dc7w14_s1(w25);o->s1w27=dc7w14_s1(w27);
    DC7W14_GX(3u);
    s0w15=dc7w14_rr(x,7u)^dc7w14_rr(x,18u)^(x>>3u);
    o->s0w15=s0w15;o->s0w17=dc7w14_s0(w17);o->s0w19=dc7w14_s0(w19);
    o->s0w21=dc7w14_s0(w21);o->s0w23=dc7w14_s0(w23);o->s0w24=dc7w14_s0(w24);o->s0w25=dc7w14_s0(w25);
}

static void dc7v3_z16w14_hoist_sh(const dc7w14_bh_t *bh,dc7w14_u32 w15_lo,const dc7w14_lin_t *l0,dc7w14_sh_t *sh){
    sh->w15_0=w15_lo;sh->w14=bh->w14;
    sh->a16_0=dc7w14_add2_lo(bh->a16_b0,w15_lo);
    sh->e16_0=dc7w14_add2_lo(bh->e16_b0,w15_lo);
    DC7W14_GX(52u);
    sh->xab16_lo=(sh->a16_0^bh->a15)&0x03ffffffu;
    sh->xef16_lo=(sh->e16_0^bh->e15)&0x03ffffffu;
    sh->c_r17_h=dc7w14_add2_bm(bh->c_r17,l0->w17,~DC7W14_M_W17);
    sh->c_r18_h=bh->c_r18;
    sh->c_r19_h=dc7w14_add2_bm(dc7w14_add32(sh->e16_0,0x240ca1ccu),l0->w19,~DC7W14_M_W19);
    sh->c_r22_h=dc7w14_add_const_lo(w15_lo,0x5cb0a9dcu);
    sh->c26_h=bh->c26;
    sh->c28_h=dc7w14_add2_bm(bh->c28,l0->w21,~DC7W14_M_W21);
    sh->c29_h=dc7w14_add2_lo(bh->c29,w15_lo);
    sh->c30_h=0u;sh->c31_h=0u;
    sh->lin0=*l0;
}

static void dc7w14_add_flip1(dc7w14_u32 *s_io,dc7w14_u32 *a_io,dc7w14_u32 bit,dc7w14_u32 dir){
    dc7w14_u32 a=*a_io,s=*s_io,c=1u,i;
    for(i=bit;i<32u;i++){
        dc7w14_u32 si=(s>>i)&1u;
        if(i==bit){DC7W14_GX(1u);s^=1u<<i;if(i<31u)c=dir?si:(si^1u);}
        else{DC7W14_GX(1u);s^=c<<i;if(i<31u){DC7W14_GA(1u);c&=dir?si:(si^1u);}}
    }
    *a_io=a^(1u<<bit);*s_io=s;
}

static void dc7w14_gray_step(const dc7w14_bh_t *bh,dc7w14_sh_t *sh,dc7w14_gray_t *gs,dc7w14_u32 w15_new,dc7w14_u32 b){
    dc7w14_u32 dir=(w15_new>>b)&1u,fw=1u<<b,dw;
    dc7w14_u32 dw17=dc7w14_s1(fw),dw19=dc7w14_s1(dw17),dw21=dc7w14_s1(dw19),dw23=dc7w14_s1(dw21);
    dc7w14_u32 dw24=dw17<<1u,dw25=dc7w14_s1(dw23),dw27=dc7w14_s1(dw25);
    sh->lin0.w17^=dw17;sh->lin0.w19^=dw19;sh->lin0.w21^=dw21;sh->lin0.w23^=dw23;sh->lin0.w25^=dw25;sh->lin0.w27^=dw27;
    sh->lin0.s1w24^=dc7w14_s1(dw24);sh->lin0.s1w25^=dc7w14_s1(dw25);sh->lin0.s1w27^=dc7w14_s1(dw27);
    sh->lin0.s0w15^=dc7w14_s0(fw);sh->lin0.s0w17^=dc7w14_s0(dw17);sh->lin0.s0w19^=dc7w14_s0(dw19);
    sh->lin0.s0w21^=dc7w14_s0(dw21);sh->lin0.s0w23^=dc7w14_s0(dw23);sh->lin0.s0w24^=dc7w14_s0(dw24);sh->lin0.s0w25^=dc7w14_s0(dw25);
    dw=sh->w15_0;dc7w14_add_flip1(&sh->a16_0,&dw,b,dir);
    dw=sh->w15_0;dc7w14_add_flip1(&sh->e16_0,&dw,b,dir);
    dw=sh->w15_0;dc7w14_add_flip1(&sh->c_r22_h,&dw,b,dir);
    dw=sh->w15_0;dc7w14_add_flip1(&sh->c29_h,&dw,b,dir);
    DC7W14_GX(2u*(26u-b));
    sh->xab16_lo=(sh->a16_0^bh->a15)&0x03ffffffu;
    sh->xef16_lo=(sh->e16_0^bh->e15)&0x03ffffffu;
    sh->w15_0=w15_new;
    dc7w14_prop_step(&gs->p17h,&gs->p17h,0u,dw17&~DC7W14_M_W17);sh->c_r17_h=gs->p17h.s;
    dc7w14_prop_step(&gs->p28h,&gs->p28h,0u,dw21&~DC7W14_M_W21);sh->c28_h=gs->p28h.s;
    sh->c_r19_h=dc7w14_add2_bm(dc7w14_add32(sh->e16_0,0x240ca1ccu),sh->lin0.w19,~DC7W14_M_W19);
}

static void dc7v3_z16w14_gray32_update(const dc7w14_bh_t *bh,dc7w14_u32 base_hi,dc7w14_u32 idx,dc7w14_sh_t *sh,dc7w14_gray_t *gs){
    dc7w14_u32 g0=idx^(idx>>1u);
    dc7w14_u32 g=(((g0>>0u)&1u)<<4u)|(((g0>>1u)&1u)<<3u)|(((g0>>2u)&1u)<<2u)|(((g0>>3u)&1u)<<1u)|((g0>>4u)&1u);
    dc7w14_u32 w15_lo=base_hi|(((g>>0u)&1u)<<5u)|(((g>>1u)&1u)<<6u)|(((g>>2u)&1u)<<7u)|(((g>>3u)&1u)<<16u)|(((g>>4u)&1u)<<25u);
    if(idx==0u){
        dc7w14_lin_t l0;
        dc7v3_z16w14_lin_from_w15lo(w15_lo,&l0);
        dc7v3_z16w14_hoist_sh(bh,w15_lo,&l0,sh);
        dc7w14_prop_init0_bm(&gs->p17h,bh->c_r17,l0.w17&~DC7W14_M_W17,~DC7W14_M_W17);
        dc7w14_prop_init0_bm(&gs->p28h,bh->c28,l0.w21&~DC7W14_M_W21,~DC7W14_M_W21);
    }
    else if((idx&1u)!=0u)dc7w14_gray_step(bh,sh,gs,w15_lo,25u);
    else if((idx&3u)==2u)dc7w14_gray_step(bh,sh,gs,w15_lo,16u);
    else if((idx&7u)==4u)dc7w14_gray_step(bh,sh,gs,w15_lo,7u);
    else if((idx&15u)==8u)dc7w14_gray_step(bh,sh,gs,w15_lo,6u);
    else dc7w14_gray_step(bh,sh,gs,w15_lo,5u);
}

DC7W14_AI void dc7w14_flip_b(dc7w14_lin_t *o,dc7w14_u32 b){
    dc7w14_u32 fw=1u<<b;
    dc7w14_u32 dw17=dc7w14_rr(fw,17u)^dc7w14_rr(fw,19u)^(fw>>10u);
    dc7w14_u32 dw19=dc7w14_rr(dw17,17u)^dc7w14_rr(dw17,19u)^(dw17>>10u);
    dc7w14_u32 dw21=dc7w14_rr(dw19,17u)^dc7w14_rr(dw19,19u)^(dw19>>10u);
    dc7w14_u32 dw23=dc7w14_rr(dw21,17u)^dc7w14_rr(dw21,19u)^(dw21>>10u);
    dc7w14_u32 dw24=dw17<<1u;
    dc7w14_u32 dw25=dc7w14_rr(dw23,17u)^dc7w14_rr(dw23,19u)^(dw23>>10u);
    dc7w14_u32 dw27=dc7w14_rr(dw25,17u)^dc7w14_rr(dw25,19u)^(dw25>>10u);
    o->w17^=dw17;o->w19^=dw19;o->w21^=dw21;o->w23^=dw23;o->w25^=dw25;o->w27^=dw27;
    o->s1w24^=dc7w14_rr(dw24,17u)^dc7w14_rr(dw24,19u)^(dw24>>10u);
    o->s1w25^=dc7w14_rr(dw25,17u)^dc7w14_rr(dw25,19u)^(dw25>>10u);
    o->s1w27^=dc7w14_rr(dw27,17u)^dc7w14_rr(dw27,19u)^(dw27>>10u);
    o->s0w15^=dc7w14_rr(fw,7u)^dc7w14_rr(fw,18u)^(fw>>3u);
    o->s0w17^=dc7w14_rr(dw17,7u)^dc7w14_rr(dw17,18u)^(dw17>>3u);
    o->s0w19^=dc7w14_rr(dw19,7u)^dc7w14_rr(dw19,18u)^(dw19>>3u);
    o->s0w21^=dc7w14_rr(dw21,7u)^dc7w14_rr(dw21,18u)^(dw21>>3u);
    o->s0w23^=dc7w14_rr(dw23,7u)^dc7w14_rr(dw23,18u)^(dw23>>3u);
    o->s0w24^=dc7w14_rr(dw24,7u)^dc7w14_rr(dw24,18u)^(dw24>>3u);
    o->s0w25^=dc7w14_rr(dw25,7u)^dc7w14_rr(dw25,18u)^(dw25>>3u);
}

DC7W14_AI void dc7w14_sflip_gap(dc7w14_u32 base,dc7w14_u32 *out,dc7w14_u32 *p,dc7w14_u32 s,dc7w14_u32 lo,dc7w14_u32 hi){
    dc7w14_u32 pv=*p,ov=*out,i;
    for(i=lo;i<hi;i++){DC7W14_GA(1u);DC7W14_GX(2u);dc7w14_u32 bi=(base>>i)&1u;ov|=(bi^pv)<<i;pv&=(bi^s);}
    *out=ov;*p=pv;
}
DC7W14_AI void dc7w14_sflip_hit(dc7w14_u32 base,dc7w14_u32 *out,dc7w14_u32 *p,dc7w14_u32 *s,dc7w14_u32 s2,dc7w14_u32 i){
    dc7w14_u32 bi=(base>>i)&1u,pv=*p,sv=*s,bp=bi^pv,bs2=bi^s2,eq=(sv^s2)^1u;
    DC7W14_GA(1u);DC7W14_GX(4u);*out|=(bp^1u)<<i;*p=bs2^(pv&(eq^bs2));*s=s2;
}

static void dc7w14_r16_b31(const dc7w14_r16_st_t *st,dc7w14_u32 ef31,dc7w14_u32 ab31,dc7w14_u32 *e17_o,dc7w14_u32 *a17_o){
    dc7w14_u32 s1_6=(st->S1v>>6u)&1u,s1_20=(st->S1v>>20u)&1u,s1_25=(st->S1v>>25u)&1u;
    dc7w14_u32 s0_9=(st->S0v>>9u)&1u,s0_18=(st->S0v>>18u)&1u,s0_29=(st->S0v>>29u)&1u;
    dc7w14_u32 eb=st->e17,eo=eb&0x3fu,ab=st->a17,ao=ab&0x3fu,p,s,b6;
    b6=(eb>>6u)&1u;DC7W14_GX(1u);eo|=(b6^1u)<<6u;p=b6^s1_6;s=s1_6;
    dc7w14_sflip_gap(eb,&eo,&p,s,7u,20u);dc7w14_sflip_hit(eb,&eo,&p,&s,s1_20,20u);
    dc7w14_sflip_gap(eb,&eo,&p,s,21u,25u);dc7w14_sflip_hit(eb,&eo,&p,&s,s1_25,25u);
    dc7w14_sflip_gap(eb,&eo,&p,s,26u,31u);DC7W14_GX(2u);eo|=(((eb>>31u)&1u)^p^ef31)<<31u;
    b6=(ab>>6u)&1u;DC7W14_GX(1u);ao|=(b6^1u)<<6u;p=b6^s1_6;s=s1_6;
    dc7w14_sflip_gap(ab,&ao,&p,s,7u,9u);dc7w14_sflip_hit(ab,&ao,&p,&s,s0_9,9u);
    dc7w14_sflip_gap(ab,&ao,&p,s,10u,18u);dc7w14_sflip_hit(ab,&ao,&p,&s,s0_18,18u);
    dc7w14_sflip_gap(ab,&ao,&p,s,19u,20u);dc7w14_sflip_hit(ab,&ao,&p,&s,s1_20,20u);
    dc7w14_sflip_gap(ab,&ao,&p,s,21u,25u);dc7w14_sflip_hit(ab,&ao,&p,&s,s1_25,25u);
    dc7w14_sflip_gap(ab,&ao,&p,s,26u,29u);dc7w14_sflip_hit(ab,&ao,&p,&s,s0_29,29u);
    dc7w14_sflip_gap(ab,&ao,&p,s,30u,31u);DC7W14_GX(3u);ao|=(((ab>>31u)&1u)^p^ef31^ab31)<<31u;
    *e17_o=eo;*a17_o=ao;
}

static void dc7w14_r16_step(const dc7w14_r16_st_t *st,dc7w14_u32 f15,dc7w14_u32 ef15_x,dc7w14_u32 ab15_x,
    dc7w14_u32 bit_idx,dc7w14_r16_st_t *out,dc7w14_u32 *e17_o,dc7w14_u32 *a17_o){
    dc7w14_u32 de=0u,da=0u,e16_1=st->e16_top,a16_1=st->a16_top,ce=1u,ca=1u,bm=~((1u<<bit_idx)-1u);
    dc7w14_u32 me=0u,ma=0u,dS1,dS0,eo,ao,pe=0u,se=0u,pa=0u,sa=0u,pze=0u,pza=0u,i,bi,ob;
    for(i=bit_idx;i<32u;i++){
        de|=ce<<i;da|=ca<<i;
        if(i==bit_idx){e16_1^=1u<<i;a16_1^=1u<<i;}
        else{DC7W14_GX(2u);e16_1^=ce<<i;a16_1^=ca<<i;}
        if(i<31u){
            if(i==bit_idx){ce=(st->e16_top>>i)&1u;ca=(st->a16_top>>i)&1u;}
            else{DC7W14_GA(2u);ce&=(st->e16_top>>i)&1u;ca&=(st->a16_top>>i)&1u;}
        }
    }
    for(i=0u;i<32u;i++){
        dc7w14_u32 t1=((bm>>((i+6u)&31u))&1u)+((bm>>((i+11u)&31u))&1u)+((bm>>((i+25u)&31u))&1u);
        dc7w14_u32 t0=((bm>>((i+2u)&31u))&1u)+((bm>>((i+13u)&31u))&1u)+((bm>>((i+22u)&31u))&1u);
        if(t1){me|=1u<<i;DC7W14_GX(t1);}
        if(t0){ma|=1u<<i;DC7W14_GX(t0);}
    }
    dS1=dc7w14_rr(de,6u)^dc7w14_rr(de,11u)^dc7w14_rr(de,25u);
    dS0=dc7w14_rr(da,2u)^dc7w14_rr(da,13u)^dc7w14_rr(da,22u);
    out->e16_top=e16_1;out->a16_top=a16_1;out->S1v=st->S1v^dS1;out->S0v=st->S0v^dS0;
    eo=st->e17;
    for(i=0u;i<32u;i++){
        dc7w14_u32 it=(i>=bit_idx)?1u:0u,im=(me>>i)&1u;
        if(!it&&!im&&!pze)continue;
        bi=(st->e17>>i)&1u;
        if(it){
            dc7w14_u32 dp=((de>>i)&1u)&((ef15_x>>i)&1u),ch0=((f15>>i)&1u)^(((st->e16_top>>i)&1u)&((ef15_x>>i)&1u));
            DC7W14_GA(2u);DC7W14_GX(1u);
            if(!pze){
                DC7W14_GX(1u);ob=bi^dp;
                if(i<31u){DC7W14_GA(1u);DC7W14_GX(1u);pe=dp&(bi^ch0);se=ch0;}
                pze=1u;
            }else{
                DC7W14_GX(2u);ob=bi^pe^dp;
                if(i<31u){dc7w14_u32 ts=bi^se,td=bi^ch0;DC7W14_GA(3u);DC7W14_GX(6u);pe=(pe&ts)^(dp&(pe^td));se^=dp&(se^ch0);}
            }
        }else if(im){
            dc7w14_u32 dp=(dS1>>i)&1u,ds=(st->S1v>>i)&1u;
            if(!pze){DC7W14_GA(1u);DC7W14_GX(2u);ob=bi^dp;pe=dp&(bi^ds);se=ds;pze=1u;}
            else{dc7w14_u32 ts=bi^se,td=bi^ds;DC7W14_GA(3u);DC7W14_GX(8u);ob=bi^pe^dp;pe=(pe&ts)^(dp&(pe^td));se^=dp&(se^ds);}
        }else{DC7W14_GA(1u);DC7W14_GX(2u);ob=bi^pe;pe&=(bi^se);}
        eo=(eo&~(1u<<i))|(ob<<i);
    }
    ao=st->a17;
    if(bit_idx==30u){
        dc7w14_u32 dp1_30,ch0_30,dp1_31,dp2_30,mj0_30,dp2_31,b30,t30,ts,td,t31,a30,p2,a31;
        for(i=0u;i<30u;i++){
            dc7w14_u32 im_=(me>>i)&1u,ia_=(ma>>i)&1u;
            if(!im_&&!ia_&&!pza)continue;
            bi=(st->a17>>i)&1u;
            if(im_||ia_){
                dc7w14_u32 dv=im_?((dS1>>i)&1u):((dS0>>i)&1u),sv=im_?((st->S1v>>i)&1u):((st->S0v>>i)&1u);
                if(!pza){DC7W14_GA(1u);DC7W14_GX(2u);ob=bi^dv;pa=dv&(bi^sv);sa=sv;pza=1u;}
                else{dc7w14_u32 ts_=bi^sa,td_=bi^sv;DC7W14_GA(3u);DC7W14_GX(8u);ob=bi^pa^dv;pa=(pa&ts_)^(dv&(pa^td_));sa^=dv&(sa^sv);}
            }else{DC7W14_GA(1u);DC7W14_GX(2u);ob=bi^pa;pa&=(bi^sa);}
            ao=(ao&~(1u<<i))|(ob<<i);
        }
        DC7W14_GA(10u);DC7W14_GX(15u);
        dp1_30=((de>>30u)&1u)&((ef15_x>>30u)&1u);ch0_30=((f15>>30u)&1u)^(((st->e16_top>>30u)&1u)&((ef15_x>>30u)&1u));
        dp1_31=((de>>31u)&1u)&((ef15_x>>31u)&1u);dp2_30=((da>>30u)&1u)&((ab15_x>>30u)&1u);
        mj0_30=((st->a16_top>>30u)&1u)&((ab15_x>>30u)&1u);dp2_31=((da>>31u)&1u)&((ab15_x>>31u)&1u);
        b30=(st->a17>>30u)&1u;t30=b30^pa^dp1_30;ts=b30^sa;td=b30^ch0_30;pa=(pa&ts)^(dp1_30&(pa^td));
        t31=((st->a17>>31u)&1u)^pa^dp1_31;a30=t30^dp2_30;p2=dp2_30&(t30^mj0_30);a31=t31^p2^dp2_31;
        ao=(ao&0x3fffffffu)|(a30<<30u)|(a31<<31u);
    }else{
        dc7w14_u32 p2=0u,s2=0u,pz2=0u,p3=0u,s3=0u,pz3=0u;
        for(i=0u;i<32u;i++){
            dc7w14_u32 it=(i>=bit_idx)?1u:0u,im_=(me>>i)&1u;
            if(!it&&!im_&&!pza)continue;
            bi=(ao>>i)&1u;
            if(it){
                dc7w14_u32 dp=((de>>i)&1u)&((ef15_x>>i)&1u),ch0=((f15>>i)&1u)^(((st->e16_top>>i)&1u)&((ef15_x>>i)&1u));
                DC7W14_GA(2u);DC7W14_GX(1u);
                if(!pza){
                    DC7W14_GX(1u);ob=bi^dp;
                    if(i<31u){DC7W14_GA(1u);DC7W14_GX(1u);pa=dp&(bi^ch0);sa=ch0;}
                    pza=1u;
                }else{
                    DC7W14_GX(2u);ob=bi^pa^dp;
                    if(i<31u){dc7w14_u32 ts=bi^sa,td=bi^ch0;DC7W14_GA(3u);DC7W14_GX(6u);pa=(pa&ts)^(dp&(pa^td));sa^=dp&(sa^ch0);}
                }
            }else if(im_){
                dc7w14_u32 dp=(dS1>>i)&1u,ds=(st->S1v>>i)&1u;
                if(!pza){DC7W14_GA(1u);DC7W14_GX(2u);ob=bi^dp;pa=dp&(bi^ds);sa=ds;pza=1u;}
                else{dc7w14_u32 ts=bi^sa,td=bi^ds;DC7W14_GA(3u);DC7W14_GX(8u);ob=bi^pa^dp;pa=(pa&ts)^(dp&(pa^td));sa^=dp&(sa^ds);}
            }else{DC7W14_GA(1u);DC7W14_GX(2u);ob=bi^pa;pa&=(bi^sa);}
            ao=(ao&~(1u<<i))|(ob<<i);
        }
        for(i=0u;i<32u;i++){
            dc7w14_u32 ia_=(ma>>i)&1u;
            if(!ia_&&!pz2)continue;
            bi=(ao>>i)&1u;
            if(ia_){
                dc7w14_u32 dp=(dS0>>i)&1u,ds=(st->S0v>>i)&1u;
                if(!pz2){
                    DC7W14_GX(1u);ob=bi^dp;
                    if(i<31u){DC7W14_GA(1u);DC7W14_GX(1u);p2=dp&(bi^ds);s2=ds;}
                    pz2=1u;
                }else{
                    DC7W14_GX(2u);ob=bi^p2^dp;
                    if(i<31u){dc7w14_u32 ts=bi^s2,td=bi^ds;DC7W14_GA(3u);DC7W14_GX(6u);p2=(p2&ts)^(dp&(p2^td));s2^=dp&(s2^ds);}
                }
            }else{
                DC7W14_GX(1u);ob=bi^p2;
                if(i<31u){DC7W14_GA(1u);DC7W14_GX(1u);p2&=(bi^s2);}
            }
            ao=(ao&~(1u<<i))|(ob<<i);
        }
        for(i=bit_idx;i<32u;i++){
            dc7w14_u32 dp=((da>>i)&1u)&((ab15_x>>i)&1u),ds=((st->a16_top>>i)&1u)&((ab15_x>>i)&1u);
            DC7W14_GA(2u);bi=(ao>>i)&1u;
            if(!pz3){DC7W14_GA(1u);DC7W14_GX(2u);ob=bi^dp;p3=dp&(bi^ds);s3=ds;pz3=1u;}
            else{
                DC7W14_GX(2u);ob=bi^p3^dp;
                if(i<31u){dc7w14_u32 ts=bi^s3,td=bi^ds;DC7W14_GA(3u);DC7W14_GX(6u);p3=(p3&ts)^(dp&(p3^td));s3^=dp&(s3^ds);}
            }
            ao=(ao&~(1u<<i))|(ob<<i);
        }
    }
    out->e17=eo;out->a17=ao;*e17_o=eo;*a17_o=ao;
}

#define _W14_RND_HK(kv) do{dc7w14_u32 _t1=dc7w14_add3_k_c(h,dc7w14_S1(e),dc7w14_ch(e,f,g),(kv)),_xn,_mj=dc7w14_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=dc7w14_add3v(_t1,dc7w14_S0(a),_mj);h=g;g=f;f=e;e=dc7w14_add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
#define _W14_RND_K(wk,kv) do{dc7w14_u32 _t1=dc7w14_add4_k_sp(h,dc7w14_S1(e),dc7w14_ch(e,f,g),(wk),(kv),0xffffffffu),_xn,_mj=dc7w14_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=dc7w14_add3v(_t1,dc7w14_S0(a),_mj);h=g;g=f;f=e;e=dc7w14_add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
#define _W14_RND_KS(wk,kv,wm) do{dc7w14_u32 _t1=dc7w14_add4_k_sp(h,dc7w14_S1(e),dc7w14_ch(e,f,g),(wk),(kv),(wm)),_xn,_mj=dc7w14_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=dc7w14_add3v(_t1,dc7w14_S0(a),_mj);h=g;g=f;f=e;e=dc7w14_add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
#define _W14_RND_NK(wx) do{dc7w14_u32 _t1=dc7w14_add3v((wx),dc7w14_S1(e),dc7w14_ch(e,f,g)),_xn,_mj=dc7w14_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=dc7w14_add3v(_t1,dc7w14_S0(a),_mj);h=g;g=f;f=e;e=dc7w14_add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)

static void dc7v3_z16w14_eval_lane_from_r16(
    const dc7w14_bh_t *bh,const dc7w14_sh_t *sh,const dc7w14_lin_t *lq,
    dc7w14_u32 q_const,dc7w14_u32 a16,dc7w14_u32 e16,dc7w14_u32 a17,dc7w14_u32 e17,
    dc7w14_u32 s17,dc7w14_u32 s19,dc7w14_u32 w26,dc7w14_u32 s28,dc7w14_u32 s29,dc7w14_u32 s30,
    dc7w14_u32 s31,dc7w14_u32 s32,dc7w14_u32 s34,dc7w14_u32 s37,dc7w14_u32 s38,dc7w14_u32 s39,
    dc7w14_out_t *out){
    dc7w14_u32 q_sh=q_const<<26u,xab,xef16,a=a17,b=a16,c=bh->a15,d=bh->b15,e=e17,f=e16,g=bh->e15,h=bh->f15;
    dc7w14_u32 w17=lq->w17,w19=lq->w19,w21=lq->w21,w23=lq->w23,w24=w17<<1u,w25=lq->w25,w27=lq->w27,s0w25=lq->s0w25;
    dc7w14_u32 w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39;
    DC7W14_GX(12u);
    xab=sh->xab16_lo|((a16^bh->a15)&0xfc000000u);
    xef16=sh->xef16_lo|((e16^bh->e15)&0xfc000000u);
    {dc7w14_u32 _t1=dc7w14_add3v(s17,dc7w14_S1(e),dc7w14_chx(e,g,xef16)),_xn,_mj=dc7w14_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=dc7w14_add3v(_t1,dc7w14_S0(a),_mj);h=g;g=f;f=e;e=dc7w14_add32(d,_t1);d=c;c=b;b=a;a=_na;}
    _W14_RND_NK(sh->c_r18_h);
    _W14_RND_NK(dc7w14_add_top_c(s19,q_const));
    _W14_RND_HK(0x2de92c6fu);
    _W14_RND_KS(w21,0x4a7484aau,0x2fdfffffu);
    _W14_RND_KS(sh->w15_0|q_sh,0x5cb0a9dcu,0xfe0100ffu);
    _W14_RND_KS(w23,0x76f988dau,0xfffff01fu);
    _W14_RND_KS(w24,0x983e5152u,0x40ffff80u);
    _W14_RND_KS(w25,0xa831c66du,0xfe3fffffu);
    _W14_RND_K(w26,0xb00327c8u);
    _W14_RND_KS(w27,0xbf597fc7u,0xffffffffu);
    w28=dc7w14_add32(dc7w14_s1(w26),s28);_W14_RND_K(w28,0xc6e00bf3u);
    w29=dc7w14_add_top_c(s29,q_const);_W14_RND_K(w29,0xd5a79147u);
    w30=dc7w14_add32(dc7w14_s1(w28),s30);_W14_RND_K(w30,0x06ca6351u);
    w31=dc7w14_add32(dc7w14_s1(w29),s31);_W14_RND_K(w31,0x14292967u);
    w32=dc7w14_add32(dc7w14_s1(w30),s32);_W14_RND_K(w32,0x27b70a85u);
    w33=dc7w14_add3_sp(dc7w14_s1(w31),w26,w17,0xa07fffc0u);_W14_RND_K(w33,0x2e1b2138u);
    w34=dc7w14_add32(dc7w14_s1(w32),s34);_W14_RND_K(w34,0x4d2c6dfcu);
    w35=dc7w14_add3_sp(dc7w14_s1(w33),w28,w19,0xfff85fffu);_W14_RND_K(w35,0x53380d13u);
    w36=dc7w14_add3_sp(dc7w14_s1(w34),w29,lq->s0w21,0xffffffffu);_W14_RND_K(w36,0x650a7354u);
    w37=dc7w14_add3v(dc7w14_s1(w35),w30,s37);_W14_RND_K(w37,0x766a0abbu);
    w38=dc7w14_add3v(dc7w14_s1(w36),w31,s38);_W14_RND_K(w38,0x81c2c92eu);
    w39=dc7w14_add3v(dc7w14_s1(w37),w32,s39);_W14_RND_K(w39,0x92722c85u);
    {dc7w14_u32 _t1=dc7w14_add7_k_r40(h,dc7w14_s1(w38),w33,dc7w14_S1(e),dc7w14_ch(e,f,g),s0w25,w24),_xn,_mj=dc7w14_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=dc7w14_add3v(_t1,dc7w14_S0(a),_mj);h=g;g=f;f=e;e=dc7w14_add32(d,_t1);d=c;c=b;b=a;a=_na;}
    out->a=a;out->b=b;out->c=c;out->e=e;out->f=f;out->g=g;out->h=h;
    out->w39=w39;out->w34=w34;out->w26=w26;out->w25=w25;
    out->w15=sh->w15_0|q_sh;out->nb42=~a;out->xp=xab;
}
#undef _W14_RND_HK
#undef _W14_RND_K
#undef _W14_RND_KS
#undef _W14_RND_NK

#define _W14_A0(m,...) m(__VA_ARGS__)
#define _W14_A1(m,...) m(__VA_ARGS__)
#define _W14_A2(m,...) m(__VA_ARGS__)
#define _W14_A3(m,...) m(__VA_ARGS__)
#define _W14_A4(m,...) m(__VA_ARGS__)
#define _W14_A5(m,...) m(__VA_ARGS__)
#define _W14_B0(b5,b4,b3,b2,b1,b0) b5,b4,b3,b2,b1,1
#define _W14_B1(b5,b4,b3,b2,b1,b0) b5,b4,b3,b2,1,b0
#define _W14_B2(b5,b4,b3,b2,b1,b0) b5,b4,b3,1,b1,b0
#define _W14_B3(b5,b4,b3,b2,b1,b0) b5,b4,1,b2,b1,b0
#define _W14_B4(b5,b4,b3,b2,b1,b0) b5,1,b3,b2,b1,b0
#define _W14_B5(b5,b4,b3,b2,b1,b0) 1,b4,b3,b2,b1,b0
#define _W14_LF(tn,b5,b4,b3,b2,b1,b0) ot->tn.v##b5##b4##b3##b2##b1##b0=_d6.s
#define _W14_S5(sf,tn,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d6=_d5;_W14_LF(tn,x5,x4,x3,x2,x1,x0);sf(&_d5,&_d6,a5,b5);_W14_A5(_W14_LF,tn,_W14_B##j5(x5,x4,x3,x2,x1,x0))
#define _W14_S4(sf,tn,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d5=_d4;_W14_S5(sf,tn,j5,a5,b5,x5,x4,x3,x2,x1,x0);sf(&_d4,&_d5,a4,b4);_W14_A4(_W14_S5,sf,tn,j5,a5,b5,_W14_B##j4(x5,x4,x3,x2,x1,x0))
#define _W14_S3(sf,tn,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d4=_d3;_W14_S4(sf,tn,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0);sf(&_d3,&_d4,a3,b3);_W14_A3(_W14_S4,sf,tn,j4,a4,b4,j5,a5,b5,_W14_B##j3(x5,x4,x3,x2,x1,x0))
#define _W14_S2(sf,tn,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d3=_d2;_W14_S3(sf,tn,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0);sf(&_d2,&_d3,a2,b2);_W14_A2(_W14_S3,sf,tn,j3,a3,b3,j4,a4,b4,j5,a5,b5,_W14_B##j2(x5,x4,x3,x2,x1,x0))
#define _W14_S1(sf,tn,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d2=_d1;_W14_S2(sf,tn,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0);sf(&_d1,&_d2,a1,b1);_W14_A1(_W14_S2,sf,tn,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,_W14_B##j1(x5,x4,x3,x2,x1,x0))
#define _W14_S0(sf,tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5) _d1=_d0;_W14_S1(sf,tn,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,0,0,0,0,0,0);sf(&_d0,&_d1,a0,b0);_W14_A0(_W14_S1,sf,tn,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,_W14_B##j0(0,0,0,0,0,0))
#define _W14_DTP(tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5) _W14_S0(dc7w14_prop_step,tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5)
#define _W14_DT3(tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5) _W14_S0(dc7w14_prop3k_step,tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5)

static void dc7v3_z16w14_build_trees(const dc7w14_sh_t *sh,dc7w14_trees_t *ot){
    const dc7w14_lin_t *lq=&sh->lin0;
    dc7w14_prop_t _d0,_d1,_d2,_d3,_d4,_d5,_d6;
    dc7w14_prop_init0_bm(&_d0,sh->c_r17_h,lq->w17&DC7W14_M_W17,DC7W14_M_W17);
    _W14_DTP(p17,0,0x00000000u,0x00010280u,1,0x00000000u,0x00020500u,2,0x00000000u,0x00040a00u,3,0x00000000u,0x00081400u,4,0x00000000u,0x00102800u,5,0x00000000u,0x00205000u);
    dc7w14_prop_init0_bm(&_d0,sh->c_r19_h,lq->w19&DC7W14_M_W19,DC7W14_M_W19);
    _W14_DTP(p19,0,0x00000000u,0xa1100040u,1,0x00000000u,0x42200080u,2,0x00000000u,0x84400100u,3,0x00000000u,0x08800200u,4,0x00000000u,0x11000400u,5,0x00000000u,0x22000800u);
    dc7w14_prop_init0_bm(&_d0,sh->c28_h,lq->w21&DC7W14_M_W21,DC7W14_M_W21);
    _W14_DTP(p28,4,0x00000000u,0x02844aa1u,5,0x00000000u,0x05089542u,1,0x00000000u,0x0040a154u,3,0x00000000u,0x01422550u,2,0x00000000u,0x008142a8u,0,0x00000000u,0x000000aau);
    dc7w14_prop_init0(&_d0,sh->c29_h,lq->s1w27);
    _W14_DTP(p29,3,0x00000000u,0x5f0d18f9u,5,0x00000000u,0x5645f95cu,1,0x00000000u,0x556c4a17u,2,0x00000000u,0xaa98342fu,4,0x00000000u,0xae0a31f8u,0,0x00000000u,0xaaa0000eu);
    dc7w14_prop_init0(&_d0,lq->w17<<1u,sh->w15_0);
    _W14_DTP(p31,0,0x00020500u,0x04000000u,1,0x00040a00u,0x08000000u,2,0x00081400u,0x10000000u,3,0x00102800u,0x20000000u,4,0x00205000u,0x40000000u,5,0x0040a000u,0x80000000u);
    dc7w14_prop_init0(&_d0,lq->w25,lq->s0w17);
    _W14_DTP(p32,3,0x6215a155u,0x050112aau,2,0xb42215e8u,0x02808955u,1,0x5a110af4u,0x814044aau,5,0x00162505u,0x14044aa8u,4,0x802b4282u,0x0a022554u,0,0x28001038u,0x40a02255u);
    dc7w14_prop_init0(&_d0,lq->w27,lq->s0w19);
    _W14_DTP(p34,1,0xa4322208u,0x08e05099u,2,0x48644410u,0x11c0a132u,0,0x0a111104u,0x9570084cu,3,0x64989820u,0x01810264u,4,0xc9311ac0u,0x030204c8u,5,0xd6222580u,0x06040990u);
    dc7w14_prop_init0(&_d0,lq->s0w15,lq->w21);
    _W14_DTP(p37,4,0x08801000u,0x02844aa1u,5,0x11002000u,0x05089542u,1,0x01100200u,0x0040a154u,2,0x02200400u,0x008142a8u,0,0x00880100u,0x000000aau,3,0x04400800u,0x01422550u);
    dc7w14_prop_init0(&_d0,lq->s0w23,sh->w15_0);
    _W14_DTP(p38,4,0x14d8a301u,0x40000000u,3,0x9e6c5b20u,0x20000000u,5,0x0bb10602u,0x80000000u,0,0x10088890u,0x04000000u,1,0x2c190200u,0x08000000u,2,0x58320400u,0x10000000u);
    dc7w14_prop_init0(&_d0,lq->s0w24,lq->w23);
    _W14_DTP(p39,3,0x0a022554u,0x56025000u,1,0x02808955u,0x44809000u,2,0x050112aau,0x89012000u,4,0x14044aa8u,0xac040000u,5,0x28089550u,0x58080000u,0,0x814044aau,0x00404000u);
    {
        dc7w14_prop3k_t _d0,_d1,_d2,_d3,_d4,_d5,_d6;
        dc7w14_prop_init0_3k(&_d0,lq->s1w24,lq->w19,sh->c26_h);
    _W14_DT3(p26,0,0x42200080u,0xa1100040u,1,0x84400100u,0x42200080u,2,0x08800200u,0x84400100u,3,0x11000400u,0x08800200u,4,0x22000800u,0x11000400u,5,0x44001000u,0x22000800u);
        dc7w14_prop_init0_3k(&_d0,lq->w23,lq->s0w15,sh->w14);
    _W14_DT3(p30,3,0x56025000u,0x04400800u,1,0x44809000u,0x01100200u,2,0x89012000u,0x02200400u,0,0x00404000u,0x00880100u,4,0xac040000u,0x08801000u,5,0x58080000u,0x11002000u);
    }
}
#undef _W14_A0
#undef _W14_A1
#undef _W14_A2
#undef _W14_A3
#undef _W14_A4
#undef _W14_A5
#undef _W14_B0
#undef _W14_B1
#undef _W14_B2
#undef _W14_B3
#undef _W14_B4
#undef _W14_B5
#undef _W14_LF
#undef _W14_S5
#undef _W14_S4
#undef _W14_S3
#undef _W14_S2
#undef _W14_S1
#undef _W14_S0
#undef _W14_DTP
#undef _W14_DT3

#define _DC7W14_EV(q,vf,ov_out,cb_in) dc7v3_z16w14_eval_lane_from_r16(_bh,_sh,&_lq,q##u,_a16_##q,_e16_##q,_a17_##q,_e17_##q,_tr.p17.vf,_tr.p19.vf,_tr.p26.vf,_tr.p28.vf,_tr.p29.vf,_tr.p30.vf,_tr.p31.vf,_tr.p32.vf,_tr.p34.vf,_tr.p37.vf,_tr.p38.vf,_tr.p39.vf,&_ov);{const dc7w14_u32 _dc7_q=q##u;(void)_dc7_q;(ov_out)=_ov;cb_in;}
#define DC7V3_Z16W14_EVAL_64LANES(bh_ptr,sh_ptr,out_var,cb_stmt) do{\
    const dc7w14_bh_t *_bh=(bh_ptr);const dc7w14_sh_t *_sh=(sh_ptr);dc7w14_out_t _ov;\
    dc7w14_u32 _ab15=_bh->a15&_bh->b15,_cr16p,_dr16p,_ef31=(_bh->ef15_x>>31u)&1u,_ab31=(_bh->ab15_x>>31u)&1u;\
    dc7w14_r16_st_t _st_0,_st_1,_st_2,_st_3,_st_4,_st_5,_st_6,_st_7,_st_8,_st_9,_st_10,_st_11,_st_12,_st_13,_st_14,_st_15,_st_16,_st_17,_st_18,_st_19,_st_20,_st_21,_st_22,_st_23,_st_24,_st_25,_st_26,_st_27,_st_28,_st_29,_st_30,_st_31;\
    dc7w14_u32 _e17_0,_e17_1,_e17_2,_e17_3,_e17_4,_e17_5,_e17_6,_e17_7,_e17_8,_e17_9,_e17_10,_e17_11,_e17_12,_e17_13,_e17_14,_e17_15,_e17_16,_e17_17,_e17_18,_e17_19,_e17_20,_e17_21,_e17_22,_e17_23,_e17_24,_e17_25,_e17_26,_e17_27,_e17_28,_e17_29,_e17_30,_e17_31,_e17_32,_e17_33,_e17_34,_e17_35,_e17_36,_e17_37,_e17_38,_e17_39,_e17_40,_e17_41,_e17_42,_e17_43,_e17_44,_e17_45,_e17_46,_e17_47,_e17_48,_e17_49,_e17_50,_e17_51,_e17_52,_e17_53,_e17_54,_e17_55,_e17_56,_e17_57,_e17_58,_e17_59,_e17_60,_e17_61,_e17_62,_e17_63;\
    dc7w14_u32 _a17_0,_a17_1,_a17_2,_a17_3,_a17_4,_a17_5,_a17_6,_a17_7,_a17_8,_a17_9,_a17_10,_a17_11,_a17_12,_a17_13,_a17_14,_a17_15,_a17_16,_a17_17,_a17_18,_a17_19,_a17_20,_a17_21,_a17_22,_a17_23,_a17_24,_a17_25,_a17_26,_a17_27,_a17_28,_a17_29,_a17_30,_a17_31,_a17_32,_a17_33,_a17_34,_a17_35,_a17_36,_a17_37,_a17_38,_a17_39,_a17_40,_a17_41,_a17_42,_a17_43,_a17_44,_a17_45,_a17_46,_a17_47,_a17_48,_a17_49,_a17_50,_a17_51,_a17_52,_a17_53,_a17_54,_a17_55,_a17_56,_a17_57,_a17_58,_a17_59,_a17_60,_a17_61,_a17_62,_a17_63;\
    dc7w14_u32 _a16_0,_a16_1,_a16_2,_a16_3,_a16_4,_a16_5,_a16_6,_a16_7,_a16_8,_a16_9,_a16_10,_a16_11,_a16_12,_a16_13,_a16_14,_a16_15,_a16_16,_a16_17,_a16_18,_a16_19,_a16_20,_a16_21,_a16_22,_a16_23,_a16_24,_a16_25,_a16_26,_a16_27,_a16_28,_a16_29,_a16_30,_a16_31,_a16_32,_a16_33,_a16_34,_a16_35,_a16_36,_a16_37,_a16_38,_a16_39,_a16_40,_a16_41,_a16_42,_a16_43,_a16_44,_a16_45,_a16_46,_a16_47,_a16_48,_a16_49,_a16_50,_a16_51,_a16_52,_a16_53,_a16_54,_a16_55,_a16_56,_a16_57,_a16_58,_a16_59,_a16_60,_a16_61,_a16_62,_a16_63;\
    dc7w14_u32 _e16_0,_e16_1,_e16_2,_e16_3,_e16_4,_e16_5,_e16_6,_e16_7,_e16_8,_e16_9,_e16_10,_e16_11,_e16_12,_e16_13,_e16_14,_e16_15,_e16_16,_e16_17,_e16_18,_e16_19,_e16_20,_e16_21,_e16_22,_e16_23,_e16_24,_e16_25,_e16_26,_e16_27,_e16_28,_e16_29,_e16_30,_e16_31,_e16_32,_e16_33,_e16_34,_e16_35,_e16_36,_e16_37,_e16_38,_e16_39,_e16_40,_e16_41,_e16_42,_e16_43,_e16_44,_e16_45,_e16_46,_e16_47,_e16_48,_e16_49,_e16_50,_e16_51,_e16_52,_e16_53,_e16_54,_e16_55,_e16_56,_e16_57,_e16_58,_e16_59,_e16_60,_e16_61,_e16_62,_e16_63;\
    dc7w14_trees_t _tr;dc7w14_lin_t _lq;\
    DC7W14_GA(32u);_cr16p=dc7w14_add32(_bh->c_r16,_ab15);_dr16p=dc7w14_sub32(_bh->c15,_ab15);\
    _a16_0=_sh->a16_0;_e16_0=_sh->e16_0;\
    {dc7w14_u32 _s1=dc7w14_S1(_e16_0),_s0=dc7w14_S0(_a16_0),_t1;DC7W14_GA(64u);DC7W14_GX(32u);\
      _t1=dc7w14_add3v(_cr16p,_s1,_bh->f15^(_e16_0&_bh->ef15_x));\
      _e17_0=dc7w14_add32(_dr16p,_t1);_a17_0=dc7w14_add3v(_t1,_s0,_a16_0&_bh->ab15_x);\
      _st_0.e16_top=_e16_0;_st_0.a16_top=_a16_0;_st_0.S1v=_s1;_st_0.S0v=_s0;_st_0.e17=_e17_0;_st_0.a17=_a17_0;}\
    dc7w14_r16_step(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,26u,&_st_1,&_e17_1,&_a17_1);_e16_1=_st_1.e16_top;_a16_1=_st_1.a16_top;\
    dc7w14_r16_step(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,27u,&_st_2,&_e17_2,&_a17_2);_e16_2=_st_2.e16_top;_a16_2=_st_2.a16_top;\
    dc7w14_r16_step(&_st_1,_bh->f15,_bh->ef15_x,_bh->ab15_x,27u,&_st_3,&_e17_3,&_a17_3);_e16_3=_st_3.e16_top;_a16_3=_st_3.a16_top;\
    dc7w14_r16_step(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,28u,&_st_4,&_e17_4,&_a17_4);_e16_4=_st_4.e16_top;_a16_4=_st_4.a16_top;\
    dc7w14_r16_step(&_st_1,_bh->f15,_bh->ef15_x,_bh->ab15_x,28u,&_st_5,&_e17_5,&_a17_5);_e16_5=_st_5.e16_top;_a16_5=_st_5.a16_top;\
    dc7w14_r16_step(&_st_2,_bh->f15,_bh->ef15_x,_bh->ab15_x,28u,&_st_6,&_e17_6,&_a17_6);_e16_6=_st_6.e16_top;_a16_6=_st_6.a16_top;\
    dc7w14_r16_step(&_st_3,_bh->f15,_bh->ef15_x,_bh->ab15_x,28u,&_st_7,&_e17_7,&_a17_7);_e16_7=_st_7.e16_top;_a16_7=_st_7.a16_top;\
    dc7w14_r16_step(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_8,&_e17_8,&_a17_8);_e16_8=_st_8.e16_top;_a16_8=_st_8.a16_top;\
    dc7w14_r16_step(&_st_1,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_9,&_e17_9,&_a17_9);_e16_9=_st_9.e16_top;_a16_9=_st_9.a16_top;\
    dc7w14_r16_step(&_st_2,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_10,&_e17_10,&_a17_10);_e16_10=_st_10.e16_top;_a16_10=_st_10.a16_top;\
    dc7w14_r16_step(&_st_3,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_11,&_e17_11,&_a17_11);_e16_11=_st_11.e16_top;_a16_11=_st_11.a16_top;\
    dc7w14_r16_step(&_st_4,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_12,&_e17_12,&_a17_12);_e16_12=_st_12.e16_top;_a16_12=_st_12.a16_top;\
    dc7w14_r16_step(&_st_5,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_13,&_e17_13,&_a17_13);_e16_13=_st_13.e16_top;_a16_13=_st_13.a16_top;\
    dc7w14_r16_step(&_st_6,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_14,&_e17_14,&_a17_14);_e16_14=_st_14.e16_top;_a16_14=_st_14.a16_top;\
    dc7w14_r16_step(&_st_7,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_15,&_e17_15,&_a17_15);_e16_15=_st_15.e16_top;_a16_15=_st_15.a16_top;\
    dc7w14_r16_step(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_16,&_e17_16,&_a17_16);_e16_16=_st_16.e16_top;_a16_16=_st_16.a16_top;\
    dc7w14_r16_step(&_st_1,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_17,&_e17_17,&_a17_17);_e16_17=_st_17.e16_top;_a16_17=_st_17.a16_top;\
    dc7w14_r16_step(&_st_2,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_18,&_e17_18,&_a17_18);_e16_18=_st_18.e16_top;_a16_18=_st_18.a16_top;\
    dc7w14_r16_step(&_st_3,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_19,&_e17_19,&_a17_19);_e16_19=_st_19.e16_top;_a16_19=_st_19.a16_top;\
    dc7w14_r16_step(&_st_4,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_20,&_e17_20,&_a17_20);_e16_20=_st_20.e16_top;_a16_20=_st_20.a16_top;\
    dc7w14_r16_step(&_st_5,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_21,&_e17_21,&_a17_21);_e16_21=_st_21.e16_top;_a16_21=_st_21.a16_top;\
    dc7w14_r16_step(&_st_6,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_22,&_e17_22,&_a17_22);_e16_22=_st_22.e16_top;_a16_22=_st_22.a16_top;\
    dc7w14_r16_step(&_st_7,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_23,&_e17_23,&_a17_23);_e16_23=_st_23.e16_top;_a16_23=_st_23.a16_top;\
    dc7w14_r16_step(&_st_8,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_24,&_e17_24,&_a17_24);_e16_24=_st_24.e16_top;_a16_24=_st_24.a16_top;\
    dc7w14_r16_step(&_st_9,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_25,&_e17_25,&_a17_25);_e16_25=_st_25.e16_top;_a16_25=_st_25.a16_top;\
    dc7w14_r16_step(&_st_10,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_26,&_e17_26,&_a17_26);_e16_26=_st_26.e16_top;_a16_26=_st_26.a16_top;\
    dc7w14_r16_step(&_st_11,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_27,&_e17_27,&_a17_27);_e16_27=_st_27.e16_top;_a16_27=_st_27.a16_top;\
    dc7w14_r16_step(&_st_12,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_28,&_e17_28,&_a17_28);_e16_28=_st_28.e16_top;_a16_28=_st_28.a16_top;\
    dc7w14_r16_step(&_st_13,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_29,&_e17_29,&_a17_29);_e16_29=_st_29.e16_top;_a16_29=_st_29.a16_top;\
    dc7w14_r16_step(&_st_14,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_30,&_e17_30,&_a17_30);_e16_30=_st_30.e16_top;_a16_30=_st_30.a16_top;\
    dc7w14_r16_step(&_st_15,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_31,&_e17_31,&_a17_31);_e16_31=_st_31.e16_top;_a16_31=_st_31.a16_top;\
    dc7w14_r16_b31(&_st_0,_ef31,_ab31,&_e17_32,&_a17_32);_e16_32=_st_0.e16_top^0x80000000u;_a16_32=_st_0.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_1,_ef31,_ab31,&_e17_33,&_a17_33);_e16_33=_st_1.e16_top^0x80000000u;_a16_33=_st_1.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_2,_ef31,_ab31,&_e17_34,&_a17_34);_e16_34=_st_2.e16_top^0x80000000u;_a16_34=_st_2.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_3,_ef31,_ab31,&_e17_35,&_a17_35);_e16_35=_st_3.e16_top^0x80000000u;_a16_35=_st_3.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_4,_ef31,_ab31,&_e17_36,&_a17_36);_e16_36=_st_4.e16_top^0x80000000u;_a16_36=_st_4.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_5,_ef31,_ab31,&_e17_37,&_a17_37);_e16_37=_st_5.e16_top^0x80000000u;_a16_37=_st_5.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_6,_ef31,_ab31,&_e17_38,&_a17_38);_e16_38=_st_6.e16_top^0x80000000u;_a16_38=_st_6.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_7,_ef31,_ab31,&_e17_39,&_a17_39);_e16_39=_st_7.e16_top^0x80000000u;_a16_39=_st_7.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_8,_ef31,_ab31,&_e17_40,&_a17_40);_e16_40=_st_8.e16_top^0x80000000u;_a16_40=_st_8.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_9,_ef31,_ab31,&_e17_41,&_a17_41);_e16_41=_st_9.e16_top^0x80000000u;_a16_41=_st_9.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_10,_ef31,_ab31,&_e17_42,&_a17_42);_e16_42=_st_10.e16_top^0x80000000u;_a16_42=_st_10.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_11,_ef31,_ab31,&_e17_43,&_a17_43);_e16_43=_st_11.e16_top^0x80000000u;_a16_43=_st_11.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_12,_ef31,_ab31,&_e17_44,&_a17_44);_e16_44=_st_12.e16_top^0x80000000u;_a16_44=_st_12.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_13,_ef31,_ab31,&_e17_45,&_a17_45);_e16_45=_st_13.e16_top^0x80000000u;_a16_45=_st_13.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_14,_ef31,_ab31,&_e17_46,&_a17_46);_e16_46=_st_14.e16_top^0x80000000u;_a16_46=_st_14.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_15,_ef31,_ab31,&_e17_47,&_a17_47);_e16_47=_st_15.e16_top^0x80000000u;_a16_47=_st_15.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_16,_ef31,_ab31,&_e17_48,&_a17_48);_e16_48=_st_16.e16_top^0x80000000u;_a16_48=_st_16.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_17,_ef31,_ab31,&_e17_49,&_a17_49);_e16_49=_st_17.e16_top^0x80000000u;_a16_49=_st_17.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_18,_ef31,_ab31,&_e17_50,&_a17_50);_e16_50=_st_18.e16_top^0x80000000u;_a16_50=_st_18.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_19,_ef31,_ab31,&_e17_51,&_a17_51);_e16_51=_st_19.e16_top^0x80000000u;_a16_51=_st_19.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_20,_ef31,_ab31,&_e17_52,&_a17_52);_e16_52=_st_20.e16_top^0x80000000u;_a16_52=_st_20.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_21,_ef31,_ab31,&_e17_53,&_a17_53);_e16_53=_st_21.e16_top^0x80000000u;_a16_53=_st_21.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_22,_ef31,_ab31,&_e17_54,&_a17_54);_e16_54=_st_22.e16_top^0x80000000u;_a16_54=_st_22.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_23,_ef31,_ab31,&_e17_55,&_a17_55);_e16_55=_st_23.e16_top^0x80000000u;_a16_55=_st_23.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_24,_ef31,_ab31,&_e17_56,&_a17_56);_e16_56=_st_24.e16_top^0x80000000u;_a16_56=_st_24.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_25,_ef31,_ab31,&_e17_57,&_a17_57);_e16_57=_st_25.e16_top^0x80000000u;_a16_57=_st_25.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_26,_ef31,_ab31,&_e17_58,&_a17_58);_e16_58=_st_26.e16_top^0x80000000u;_a16_58=_st_26.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_27,_ef31,_ab31,&_e17_59,&_a17_59);_e16_59=_st_27.e16_top^0x80000000u;_a16_59=_st_27.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_28,_ef31,_ab31,&_e17_60,&_a17_60);_e16_60=_st_28.e16_top^0x80000000u;_a16_60=_st_28.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_29,_ef31,_ab31,&_e17_61,&_a17_61);_e16_61=_st_29.e16_top^0x80000000u;_a16_61=_st_29.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_30,_ef31,_ab31,&_e17_62,&_a17_62);_e16_62=_st_30.e16_top^0x80000000u;_a16_62=_st_30.a16_top^0x80000000u;\
    dc7w14_r16_b31(&_st_31,_ef31,_ab31,&_e17_63,&_a17_63);_e16_63=_st_31.e16_top^0x80000000u;_a16_63=_st_31.a16_top^0x80000000u;\
    dc7v3_z16w14_build_trees(_sh,&_tr);\
    _lq=_sh->lin0;\
    _DC7W14_EV(0,v000000,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(1,v000001,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(2,v000010,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(3,v000011,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);_DC7W14_EV(4,v000100,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(5,v000101,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(6,v000110,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(7,v000111,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);dc7w14_flip_b(&_lq,29u);_DC7W14_EV(8,v001000,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(9,v001001,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(10,v001010,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(11,v001011,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);_DC7W14_EV(12,v001100,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(13,v001101,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(14,v001110,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(15,v001111,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);dc7w14_flip_b(&_lq,29u);dc7w14_flip_b(&_lq,30u);_DC7W14_EV(16,v010000,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(17,v010001,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(18,v010010,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(19,v010011,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);_DC7W14_EV(20,v010100,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(21,v010101,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(22,v010110,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(23,v010111,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);dc7w14_flip_b(&_lq,29u);_DC7W14_EV(24,v011000,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(25,v011001,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(26,v011010,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(27,v011011,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);_DC7W14_EV(28,v011100,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(29,v011101,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(30,v011110,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(31,v011111,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);dc7w14_flip_b(&_lq,29u);dc7w14_flip_b(&_lq,30u);dc7w14_flip_b(&_lq,31u);_DC7W14_EV(32,v100000,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(33,v100001,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(34,v100010,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(35,v100011,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);_DC7W14_EV(36,v100100,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(37,v100101,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(38,v100110,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(39,v100111,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);dc7w14_flip_b(&_lq,29u);_DC7W14_EV(40,v101000,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(41,v101001,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(42,v101010,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(43,v101011,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);_DC7W14_EV(44,v101100,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(45,v101101,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(46,v101110,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(47,v101111,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);dc7w14_flip_b(&_lq,29u);dc7w14_flip_b(&_lq,30u);_DC7W14_EV(48,v110000,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(49,v110001,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(50,v110010,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(51,v110011,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);_DC7W14_EV(52,v110100,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(53,v110101,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(54,v110110,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(55,v110111,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);dc7w14_flip_b(&_lq,29u);_DC7W14_EV(56,v111000,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(57,v111001,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(58,v111010,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(59,v111011,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);dc7w14_flip_b(&_lq,28u);_DC7W14_EV(60,v111100,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(61,v111101,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);dc7w14_flip_b(&_lq,27u);_DC7W14_EV(62,v111110,out_var,cb_stmt);\
    dc7w14_flip_b(&_lq,26u);_DC7W14_EV(63,v111111,out_var,cb_stmt);\
}while(0)

#endif

static void dc7v3_z16w14_make_bh(const u32 w[16], dc7w14_bh_t *bh) {
    u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
    #define _MB(wv,kv) do{u32 _t1=h+dc7w14_S1(e)+dc7w14_ch(e,f,g)+(kv)+(wv);u32 _t2=dc7w14_S0(a)+((a&(b|c))|(b&c));h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;}while(0)
    _MB(w[0],SHA256_K_0);_MB(w[1],SHA256_K_1);_MB(w[2],SHA256_K_2);_MB(w[3],SHA256_K_3);_MB(w[4],SHA256_K_4);
    _MB(w[5],SHA256_K_5);_MB(w[6],SHA256_K_6);_MB(w[7],SHA256_K_7);_MB(w[8],SHA256_K_8);_MB(w[9],SHA256_K_9);
    _MB(w[10],SHA256_K_10);_MB(w[11],SHA256_K_11);_MB(w[12],SHA256_K_12);_MB(w[13],SHA256_K_13);_MB(w[14],SHA256_K_14);
    #undef _MB
    u32 t1_15=h+dc7w14_S1(e)+dc7w14_ch(e,f,g)+SHA256_K_15;
    bh->a15=a;bh->b15=b;bh->c15=c;bh->e15=e;bh->f15=f;bh->g15=g;
    bh->a16_b0=t1_15+dc7w14_S0(a)+((a&(b|c))|(b&c));bh->e16_b0=d+t1_15;
    bh->c26=dc7w14_s0(w[11])+w[10];bh->c28=dc7w14_s0(w[13])+w[12];bh->c29=dc7w14_s0(w[14])+w[13];
    bh->c_r16=g+SHA256_K_16;bh->c_r17=f+SHA256_K_17;bh->c_r18=e+SHA256_K_18;
    bh->ef15_x=e^f;bh->ab15_x=a^b;bh->w14=w[14];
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
u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}LOCAL_NOINLINE u32 pp_find_ds0_wit_exact(u32 d,u32 T);
LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7,u32 b01,u32 si){
f7_res_t res={0u,0u,0u,0u,0u};
if(si>=R42_NSH)return res;
u32 idx=b01*R42_NSH+si,sh=g_pp_tsh_sh[idx];
if(si==0u){if(d7!=0u)return res;res.ok=1u;res.wit=0u;res.card=g_pp_wf_wit[b01];res.m_fix=0u;return res;}
if(si==1u||si==2u){
if(d7==g_pp_tsh_d7_0[idx]){u32 w7=g_pp_tsh_w7_0[idx];if((d7==4u&&(w7&4u)!=0u)||(d7==0xFFFFFFFCu&&(w7&4u)!=4u)||ds0_add(w7,d7)!=sh)return res;res.ok=1u;res.wit=w7;res.card=g_pp_tsh_w6[idx];res.m_fix=sh;return res;}
if(d7==g_pp_tsh_d7_1[idx]){u32 w7=g_pp_tsh_w7_1[idx];if((d7==4u&&(w7&4u)!=0u)||(d7==0xFFFFFFFCu&&(w7&4u)!=4u)||ds0_add(w7,d7)!=sh)return res;res.ok=1u;res.wit=w7;res.card=g_pp_tsh_w6[idx];res.m_fix=sh;return res;}
return res;}
u32 ok8=0u;
for(u32 m=0u;m<8u;m++){
u32 dm=((m&1u)?(0u-(1u<<26u)):(1u<<26u))+((m&2u)?(0u-(1u<<22u)):(1u<<22u))+((m&4u)?(0u-(1u<<11u)):(1u<<11u));
if(d7==dm){ok8=1u;break;}}
if(!ok8)return res;
u32 w7=pp_find_ds0_wit_exact(d7,sh);
if(ds0_add(w7,d7)!=sh)return res;
res.ok=1u;res.wit=w7;res.card=g_pp_tsh_w6[idx];res.m_fix=sh;return res;}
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
if(g_win_n_eq13_try_hi>P1_CAP_EQ13_TRY_HI||(g_win_n_eq13_try_hi==P1_CAP_EQ13_TRY_HI&&g_win_n_eq13_try_lo>=P1_CAP_EQ13_TRY_LO))continue;
g_win_n_eq13_try_lo++;if(!g_win_n_eq13_try_lo)g_win_n_eq13_try_hi++;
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
case 0u:sb=&g_v7_sib[0];break;
case 1u:sb=&g_v7_sib[1];break;
case 2u:sb=&g_v7_sib[2];break;
case 3u:sb=&g_v7_sib[3];break;
case 4u:sb=&g_v7_sib[4];break;
case 5u:sb=&g_v7_sib[5];break;
case 6u:sb=&g_v7_sib[6];break;
case 7u:sb=&g_v7_sib[7];break;
case 8u:sb=&g_v7_sib[8];break;
case 9u:sb=&g_v7_sib[9];break;
case 10u:sb=&g_v7_sib[10];break;
case 11u:sb=&g_v7_sib[11];break;
case 12u:sb=&g_v7_sib[12];break;
case 13u:sb=&g_v7_sib[13];break;
case 14u:sb=&g_v7_sib[14];break;
case 15u:sb=&g_v7_sib[15];break;
case 16u:sb=&g_v7_sib[16];break;
case 17u:sb=&g_v7_sib[17];break;
case 18u:sb=&g_v7_sib[18];break;
case 19u:sb=&g_v7_sib[19];break;
case 20u:sb=&g_v7_sib[20];break;
case 21u:sb=&g_v7_sib[21];break;
case 22u:sb=&g_v7_sib[22];break;
case 23u:sb=&g_v7_sib[23];break;
default:sb=&g_v7_sib[0];break;}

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
return 0u;}static r42_dc1_o_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u32 g_p1_cur_sh=0u,g_p1_cur_shi=0u,g_p1_eq17_hit=0u;static u64 g_p1_rlo_q,g_p1_rlo_p15,g_p1_rlo_p16,g_p1_rlo_ex1,g_p1_rlo_b4,g_p1_rlo_b19,g_p1_rlo_b20,g_p1_rlo_b23,g_p1_rlo_b24;static u64 g_p1_rhi_q,g_p1_rhi_p15,g_p1_rhi_p16,g_p1_rhi_ex1,g_p1_rhi_b4,g_p1_rhi_b19,g_p1_rhi_b20,g_p1_rhi_b23,g_p1_rhi_b24;static u64 g_p1_hc_eq17;static u32 g_p1_hc_q,g_p1_hc_p15,g_p1_hc_p16,g_p1_hc_ex1,g_p1_hc_b4,g_p1_hc_b19,g_p1_hc_b20,g_p1_hc_b23,g_p1_hc_b24;static u64 g_p1_rlo_s2,g_p1_rlo_s3,g_p1_rlo_s4,g_p1_rhi_s2,g_p1_rhi_s3,g_p1_rhi_s4;static u32 g_p1_hc_s2,g_p1_hc_s3,g_p1_hc_s4;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}ALWAYS_INLINE u32 pp_popcnt32(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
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
u32 neg4=0u-g_pp_dw_m4;
for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}
for(u32 bi=0u;bi<32u;bi++){
u32 base=bi*R42_NSH;
u32 _fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;
u32 d15=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);
u32 sh1=_fam?0x07ff0000u:0x08010000u,sh2=_fam?0xf7ff0000u:0xf8010000u;
u32 b8=(_u0?(0u-(1u<<25u)):(1u<<25u))+(_u1?(0u-(1u<<23u)):(1u<<23u));
u32 sh3=b8-(1u<<15u),sh4=b8+(1u<<15u);
g_pp_tsh_sh[base+0u]=0u;g_pp_tsh_d7_0[base+0u]=0u;g_pp_tsh_d7_1[base+0u]=0u;g_pp_tsh_w7_0[base+0u]=0u;g_pp_tsh_w7_1[base+0u]=0u;g_pp_tsh_w6[base+0u]=g_pp_wf_wit[bi];
g_pp_tsh_sh[base+1u]=sh1;g_pp_tsh_d7_0[base+1u]=4u;g_pp_tsh_d7_1[base+1u]=0xFFFFFFFCu;
g_pp_tsh_w7_0[base+1u]=pp_find_ds0_wit_exact(4u,sh1);g_pp_tsh_w7_1[base+1u]=pp_find_ds0_wit_exact(0xFFFFFFFCu,sh1);
g_pp_tsh_w6[base+1u]=pp_find_ds0_wit_exact((0u-d15)-sh1,neg4);
g_pp_tsh_sh[base+2u]=sh2;g_pp_tsh_d7_0[base+2u]=4u;g_pp_tsh_d7_1[base+2u]=0xFFFFFFFCu;
g_pp_tsh_w7_0[base+2u]=pp_find_ds0_wit_exact(4u,sh2);g_pp_tsh_w7_1[base+2u]=pp_find_ds0_wit_exact(0xFFFFFFFCu,sh2);
g_pp_tsh_w6[base+2u]=pp_find_ds0_wit_exact((0u-d15)-sh2,neg4);
g_pp_tsh_sh[base+3u]=sh3;g_pp_tsh_d7_0[base+3u]=0u;g_pp_tsh_d7_1[base+3u]=0u;g_pp_tsh_w7_0[base+3u]=0u;g_pp_tsh_w7_1[base+3u]=0u;
g_pp_tsh_w6[base+3u]=pp_find_ds0_wit_exact((0u-d15)-sh3,neg4);
g_pp_tsh_sh[base+4u]=sh4;g_pp_tsh_d7_0[base+4u]=0u;g_pp_tsh_d7_1[base+4u]=0u;g_pp_tsh_w7_0[base+4u]=0u;g_pp_tsh_w7_1[base+4u]=0u;
g_pp_tsh_w6[base+4u]=pp_find_ds0_wit_exact((0u-d15)-sh4,neg4);}}
LOCAL_NOINLINE void pp_derive_f6_aff_table(void){
static const u32 ks[4]={5u,10u,15u,20u};
static const u32 mps[4]={1u,2u,2u,2u};
u32 s0inv_r[32],s0T_r[32],T=0u-g_pp_dw_m4;
pprev_init_s0lin(s0inv_r,s0T_r);
for(u32 b01=0u;b01<32u;b01++){
u32 fam=(b01>>4u)&1u;
u32 d15=(fam?g_pp_d15_b1:g_pp_d15_b0)+(((b01>>3u)&1u)<<25u)+(((b01>>2u)&1u)<<23u)+(((b01>>1u)&1u)<<21u)+((b01&1u)<<19u);
for(u32 si=0u;si<R42_NSH;si++){
u32 bi=b01*R42_NSH+si,d6=(0u-d15)-g_pp_tsh_sh[bi],ns=0u,bw=0u;
(void)pp_derive_f6_aff_table_rev(d6,T,ks,4u,mps,2u,s0inv_r,s0T_r,&g_pp_f6_am[bi*8u],&g_pp_f6_na[bi*4u],&g_pp_f6_ar[bi*4u],&ns,&bw);
g_pp_f6_cnt[bi]=ns;}}}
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
#define g_v10_u3m g_arena.p12.u3m
static r42_dc1_stash_t g_v10_st;
static r42_krey64_fast_t g_v10_krey;
typedef struct{
r42_v7_sib_t s0,s1,s2,s3,s4,s5,s6,s7;
r42_v7_sib_t s8,s9,s10,s11,s12,s13,s14,s15;
r42_v7_sib_t s16,s17,s18,s19,s20,s21,s22,s23;
}v10_sib24_t;
static v10_sib24_t g_best_sib __attribute__((aligned(32)));
static u64 g_best_score=0ULL;
static u32 g_best_nsib=0u;
static u64 g_p1_sub_allow_g=0ULL,g_p1_sub_mupd_g=0ULL;
static u64 g_p1_rlo_adv_base,g_p1_rlo_adv_d15,g_p1_rlo_adv_d16,g_p1_rlo_adv_d1516;
static u64 g_p1_rhi_adv_base,g_p1_rhi_adv_d15,g_p1_rhi_adv_d16,g_p1_rhi_adv_d1516;
static u32 g_p1_hc_adv_base,g_p1_hc_adv_d15,g_p1_hc_adv_d16,g_p1_hc_adv_d1516;
static u64 g_p1_rlo_adv0_base,g_p1_rlo_adv0_d15,g_p1_rlo_adv0_d16,g_p1_rlo_adv0_d1516;
static u64 g_p1_rhi_adv0_base,g_p1_rhi_adv0_d15,g_p1_rhi_adv0_d16,g_p1_rhi_adv0_d1516;
static u32 g_p1_hc_adv0_base,g_p1_hc_adv0_d15,g_p1_hc_adv0_d16,g_p1_hc_adv0_d1516;
static u64 g_p1_rlo_b15_8w,g_p1_rlo_b16_d4a,g_p1_rlo_b16_w8_0,g_p1_rlo_b16_w8_1,g_p1_rlo_b28_d4b;
static u64 g_p1_rhi_b15_8w,g_p1_rhi_b16_d4a,g_p1_rhi_b16_w8_0,g_p1_rhi_b16_w8_1,g_p1_rhi_b28_d4b;
static u32 g_p1_hc_b15_8w,g_p1_hc_b16_d4a,g_p1_hc_b16_w8_0,g_p1_hc_b16_w8_1,g_p1_hc_b28_d4b;
static u64 g_p1_rlo_bw_e,g_p1_rlo_bw_or,g_p1_rlo_eq17_raw;
static u64 g_p1_rhi_bw_e,g_p1_rhi_bw_or,g_p1_rhi_eq17_raw;
static u32 g_p1_hc_bw_e,g_p1_hc_bw_or,g_p1_hc_eq17_raw;
static u64 g_p1_rlo_d3_b0_pair,g_p1_rlo_d3_b0_m0,g_p1_rlo_d3_b0_m1,g_p1_rlo_d3_b2_pair,g_p1_rlo_d3_b2_m0,g_p1_rlo_d3_b2_m1,g_p1_rlo_d3_cu,g_p1_rlo_d3_fu;
static u64 g_p1_rhi_d3_b0_pair,g_p1_rhi_d3_b0_m0,g_p1_rhi_d3_b0_m1,g_p1_rhi_d3_b2_pair,g_p1_rhi_d3_b2_m0,g_p1_rhi_d3_b2_m1,g_p1_rhi_d3_cu,g_p1_rhi_d3_fu;
static u32 g_p1_hc_d3_b0_pair,g_p1_hc_d3_b0_m0,g_p1_hc_d3_b0_m1,g_p1_hc_d3_b2_pair,g_p1_hc_d3_b2_m0,g_p1_hc_d3_b2_m1,g_p1_hc_d3_cu,g_p1_hc_d3_fu;
static u64 g_p1_rlo_b4_f1,g_p1_rhi_b4_f1;static u32 g_p1_hc_b4_f1;
static u64 g_p1_rlo_mh0,g_p1_rlo_mi0,g_p1_rlo_mo0,g_p1_rlo_moc0,g_p1_rlo_mh1,g_p1_rlo_mi1,g_p1_rlo_mo1,g_p1_rlo_moc1,g_p1_rlo_mh2,g_p1_rlo_mi2,g_p1_rlo_mo2,g_p1_rlo_moc2,g_p1_rlo_mh3,g_p1_rlo_mi3,g_p1_rlo_mo3,g_p1_rlo_moc3,g_p1_rlo_mh4,g_p1_rlo_mi4,g_p1_rlo_mo4,g_p1_rlo_moc4;
static u64 g_p1_rhi_mh0,g_p1_rhi_mi0,g_p1_rhi_mo0,g_p1_rhi_moc0,g_p1_rhi_mh1,g_p1_rhi_mi1,g_p1_rhi_mo1,g_p1_rhi_moc1,g_p1_rhi_mh2,g_p1_rhi_mi2,g_p1_rhi_mo2,g_p1_rhi_moc2,g_p1_rhi_mh3,g_p1_rhi_mi3,g_p1_rhi_mo3,g_p1_rhi_moc3,g_p1_rhi_mh4,g_p1_rhi_mi4,g_p1_rhi_mo4,g_p1_rhi_moc4;
static u32 g_p1_hc_mh0,g_p1_hc_mi0,g_p1_hc_mo0,g_p1_hc_moc0,g_p1_hc_mh1,g_p1_hc_mi1,g_p1_hc_mo1,g_p1_hc_moc1,g_p1_hc_mh2,g_p1_hc_mi2,g_p1_hc_mo2,g_p1_hc_moc2,g_p1_hc_mh3,g_p1_hc_mi3,g_p1_hc_mo3,g_p1_hc_moc3,g_p1_hc_mh4,g_p1_hc_mi4,g_p1_hc_mo4,g_p1_hc_moc4;
static u64 g_p1_rlo_mh5,g_p1_rlo_mi5,g_p1_rlo_mo5,g_p1_rlo_moc5,g_p1_rlo_mh6,g_p1_rlo_mi6,g_p1_rlo_mo6,g_p1_rlo_moc6,g_p1_rlo_mh7,g_p1_rlo_mi7,g_p1_rlo_mo7,g_p1_rlo_moc7;
static u64 g_p1_rhi_mh5,g_p1_rhi_mi5,g_p1_rhi_mo5,g_p1_rhi_moc5,g_p1_rhi_mh6,g_p1_rhi_mi6,g_p1_rhi_mo6,g_p1_rhi_moc6,g_p1_rhi_mh7,g_p1_rhi_mi7,g_p1_rhi_mo7,g_p1_rhi_moc7;
static u32 g_p1_hc_mh5,g_p1_hc_mi5,g_p1_hc_mo5,g_p1_hc_moc5,g_p1_hc_mh6,g_p1_hc_mi6,g_p1_hc_mo6,g_p1_hc_moc6,g_p1_hc_mh7,g_p1_hc_mi7,g_p1_hc_mo7,g_p1_hc_moc7;
static u32 g_p1_hc_q_b0;
static u32 g_v10_d3_maxb,g_v10_rhs_base;
ALWAYS_INLINE v10_nd_t v10_nd_get(const v10_nd32_t*a,u32 i){switch(i){case 0u:return a->n0; case 1u:return a->n1; case 2u:return a->n2; case 3u:return a->n3; case 4u:return a->n4; case 5u:return a->n5; case 6u:return a->n6; case 7u:return a->n7; case 8u:return a->n8; case 9u:return a->n9; case 10u:return a->n10; case 11u:return a->n11; case 12u:return a->n12; case 13u:return a->n13; case 14u:return a->n14; case 15u:return a->n15; case 16u:return a->n16; case 17u:return a->n17; case 18u:return a->n18; case 19u:return a->n19; case 20u:return a->n20; case 21u:return a->n21; case 22u:return a->n22; case 23u:return a->n23; case 24u:return a->n24; case 25u:return a->n25; case 26u:return a->n26; case 27u:return a->n27; case 28u:return a->n28; case 29u:return a->n29; case 30u:return a->n30; case 31u:return a->n31;default:return a->n0;}}
ALWAYS_INLINE void v10_nd_set(v10_nd32_t*a,u32 i,v10_nd_t v){switch(i){case 0u:a->n0=v;return; case 1u:a->n1=v;return; case 2u:a->n2=v;return; case 3u:a->n3=v;return; case 4u:a->n4=v;return; case 5u:a->n5=v;return; case 6u:a->n6=v;return; case 7u:a->n7=v;return; case 8u:a->n8=v;return; case 9u:a->n9=v;return; case 10u:a->n10=v;return; case 11u:a->n11=v;return; case 12u:a->n12=v;return; case 13u:a->n13=v;return; case 14u:a->n14=v;return; case 15u:a->n15=v;return; case 16u:a->n16=v;return; case 17u:a->n17=v;return; case 18u:a->n18=v;return; case 19u:a->n19=v;return; case 20u:a->n20=v;return; case 21u:a->n21=v;return; case 22u:a->n22=v;return; case 23u:a->n23=v;return; case 24u:a->n24=v;return; case 25u:a->n25=v;return; case 26u:a->n26=v;return; case 27u:a->n27=v;return; case 28u:a->n28=v;return; case 29u:a->n29=v;return; case 30u:a->n30=v;return; case 31u:a->n31=v;return;default:return;}}
ALWAYS_INLINE v10_nd_t v10_nd64_get(const v10_nd64_t*a,u32 i){switch(i){case 0u:return a->n0; case 1u:return a->n1; case 2u:return a->n2; case 3u:return a->n3; case 4u:return a->n4; case 5u:return a->n5; case 6u:return a->n6; case 7u:return a->n7; case 8u:return a->n8; case 9u:return a->n9; case 10u:return a->n10; case 11u:return a->n11; case 12u:return a->n12; case 13u:return a->n13; case 14u:return a->n14; case 15u:return a->n15; case 16u:return a->n16; case 17u:return a->n17; case 18u:return a->n18; case 19u:return a->n19; case 20u:return a->n20; case 21u:return a->n21; case 22u:return a->n22; case 23u:return a->n23; case 24u:return a->n24; case 25u:return a->n25; case 26u:return a->n26; case 27u:return a->n27; case 28u:return a->n28; case 29u:return a->n29; case 30u:return a->n30; case 31u:return a->n31; case 32u:return a->n32; case 33u:return a->n33; case 34u:return a->n34; case 35u:return a->n35; case 36u:return a->n36; case 37u:return a->n37; case 38u:return a->n38; case 39u:return a->n39; case 40u:return a->n40; case 41u:return a->n41; case 42u:return a->n42; case 43u:return a->n43; case 44u:return a->n44; case 45u:return a->n45; case 46u:return a->n46; case 47u:return a->n47; case 48u:return a->n48; case 49u:return a->n49; case 50u:return a->n50; case 51u:return a->n51; case 52u:return a->n52; case 53u:return a->n53; case 54u:return a->n54; case 55u:return a->n55; case 56u:return a->n56; case 57u:return a->n57; case 58u:return a->n58; case 59u:return a->n59; case 60u:return a->n60; case 61u:return a->n61; case 62u:return a->n62; case 63u:return a->n63;default:return a->n0;}}
ALWAYS_INLINE void v10_nd64_set(v10_nd64_t*a,u32 i,v10_nd_t v){switch(i){case 0u:a->n0=v;return; case 1u:a->n1=v;return; case 2u:a->n2=v;return; case 3u:a->n3=v;return; case 4u:a->n4=v;return; case 5u:a->n5=v;return; case 6u:a->n6=v;return; case 7u:a->n7=v;return; case 8u:a->n8=v;return; case 9u:a->n9=v;return; case 10u:a->n10=v;return; case 11u:a->n11=v;return; case 12u:a->n12=v;return; case 13u:a->n13=v;return; case 14u:a->n14=v;return; case 15u:a->n15=v;return; case 16u:a->n16=v;return; case 17u:a->n17=v;return; case 18u:a->n18=v;return; case 19u:a->n19=v;return; case 20u:a->n20=v;return; case 21u:a->n21=v;return; case 22u:a->n22=v;return; case 23u:a->n23=v;return; case 24u:a->n24=v;return; case 25u:a->n25=v;return; case 26u:a->n26=v;return; case 27u:a->n27=v;return; case 28u:a->n28=v;return; case 29u:a->n29=v;return; case 30u:a->n30=v;return; case 31u:a->n31=v;return; case 32u:a->n32=v;return; case 33u:a->n33=v;return; case 34u:a->n34=v;return; case 35u:a->n35=v;return; case 36u:a->n36=v;return; case 37u:a->n37=v;return; case 38u:a->n38=v;return; case 39u:a->n39=v;return; case 40u:a->n40=v;return; case 41u:a->n41=v;return; case 42u:a->n42=v;return; case 43u:a->n43=v;return; case 44u:a->n44=v;return; case 45u:a->n45=v;return; case 46u:a->n46=v;return; case 47u:a->n47=v;return; case 48u:a->n48=v;return; case 49u:a->n49=v;return; case 50u:a->n50=v;return; case 51u:a->n51=v;return; case 52u:a->n52=v;return; case 53u:a->n53=v;return; case 54u:a->n54=v;return; case 55u:a->n55=v;return; case 56u:a->n56=v;return; case 57u:a->n57=v;return; case 58u:a->n58=v;return; case 59u:a->n59=v;return; case 60u:a->n60=v;return; case 61u:a->n61=v;return; case 62u:a->n62=v;return; case 63u:a->n63=v;return;default:return;}}
ALWAYS_INLINE v10_ed_t v10_ed_get(const v10_ed128_t*a,u32 i){switch(i){
case 0u:return a->e0; case 1u:return a->e1; case 2u:return a->e2; case 3u:return a->e3; case 4u:return a->e4; case 5u:return a->e5; case 6u:return a->e6; case 7u:return a->e7;
case 8u:return a->e8; case 9u:return a->e9; case 10u:return a->e10; case 11u:return a->e11; case 12u:return a->e12; case 13u:return a->e13; case 14u:return a->e14; case 15u:return a->e15;
case 16u:return a->e16; case 17u:return a->e17; case 18u:return a->e18; case 19u:return a->e19; case 20u:return a->e20; case 21u:return a->e21; case 22u:return a->e22; case 23u:return a->e23;
case 24u:return a->e24; case 25u:return a->e25; case 26u:return a->e26; case 27u:return a->e27; case 28u:return a->e28; case 29u:return a->e29; case 30u:return a->e30; case 31u:return a->e31;
case 32u:return a->e32; case 33u:return a->e33; case 34u:return a->e34; case 35u:return a->e35; case 36u:return a->e36; case 37u:return a->e37; case 38u:return a->e38; case 39u:return a->e39;
case 40u:return a->e40; case 41u:return a->e41; case 42u:return a->e42; case 43u:return a->e43; case 44u:return a->e44; case 45u:return a->e45; case 46u:return a->e46; case 47u:return a->e47;
case 48u:return a->e48; case 49u:return a->e49; case 50u:return a->e50; case 51u:return a->e51; case 52u:return a->e52; case 53u:return a->e53; case 54u:return a->e54; case 55u:return a->e55;
case 56u:return a->e56; case 57u:return a->e57; case 58u:return a->e58; case 59u:return a->e59; case 60u:return a->e60; case 61u:return a->e61; case 62u:return a->e62; case 63u:return a->e63;
case 64u:return a->e64; case 65u:return a->e65; case 66u:return a->e66; case 67u:return a->e67; case 68u:return a->e68; case 69u:return a->e69; case 70u:return a->e70; case 71u:return a->e71;
case 72u:return a->e72; case 73u:return a->e73; case 74u:return a->e74; case 75u:return a->e75; case 76u:return a->e76; case 77u:return a->e77; case 78u:return a->e78; case 79u:return a->e79;
case 80u:return a->e80; case 81u:return a->e81; case 82u:return a->e82; case 83u:return a->e83; case 84u:return a->e84; case 85u:return a->e85; case 86u:return a->e86; case 87u:return a->e87;
case 88u:return a->e88; case 89u:return a->e89; case 90u:return a->e90; case 91u:return a->e91; case 92u:return a->e92; case 93u:return a->e93; case 94u:return a->e94; case 95u:return a->e95;
case 96u:return a->e96; case 97u:return a->e97; case 98u:return a->e98; case 99u:return a->e99; case 100u:return a->e100; case 101u:return a->e101; case 102u:return a->e102; case 103u:return a->e103;
case 104u:return a->e104; case 105u:return a->e105; case 106u:return a->e106; case 107u:return a->e107; case 108u:return a->e108; case 109u:return a->e109; case 110u:return a->e110; case 111u:return a->e111;
case 112u:return a->e112; case 113u:return a->e113; case 114u:return a->e114; case 115u:return a->e115; case 116u:return a->e116; case 117u:return a->e117; case 118u:return a->e118; case 119u:return a->e119;
case 120u:return a->e120; case 121u:return a->e121; case 122u:return a->e122; case 123u:return a->e123; case 124u:return a->e124; case 125u:return a->e125; case 126u:return a->e126; case 127u:return a->e127;
default:return a->e0;}}
ALWAYS_INLINE void v10_ed_set(v10_ed128_t*a,u32 i,v10_ed_t v){switch(i){
case 0u:a->e0=v;return; case 1u:a->e1=v;return; case 2u:a->e2=v;return; case 3u:a->e3=v;return; case 4u:a->e4=v;return; case 5u:a->e5=v;return; case 6u:a->e6=v;return; case 7u:a->e7=v;return;
case 8u:a->e8=v;return; case 9u:a->e9=v;return; case 10u:a->e10=v;return; case 11u:a->e11=v;return; case 12u:a->e12=v;return; case 13u:a->e13=v;return; case 14u:a->e14=v;return; case 15u:a->e15=v;return;
case 16u:a->e16=v;return; case 17u:a->e17=v;return; case 18u:a->e18=v;return; case 19u:a->e19=v;return; case 20u:a->e20=v;return; case 21u:a->e21=v;return; case 22u:a->e22=v;return; case 23u:a->e23=v;return;
case 24u:a->e24=v;return; case 25u:a->e25=v;return; case 26u:a->e26=v;return; case 27u:a->e27=v;return; case 28u:a->e28=v;return; case 29u:a->e29=v;return; case 30u:a->e30=v;return; case 31u:a->e31=v;return;
case 32u:a->e32=v;return; case 33u:a->e33=v;return; case 34u:a->e34=v;return; case 35u:a->e35=v;return; case 36u:a->e36=v;return; case 37u:a->e37=v;return; case 38u:a->e38=v;return; case 39u:a->e39=v;return;
case 40u:a->e40=v;return; case 41u:a->e41=v;return; case 42u:a->e42=v;return; case 43u:a->e43=v;return; case 44u:a->e44=v;return; case 45u:a->e45=v;return; case 46u:a->e46=v;return; case 47u:a->e47=v;return;
case 48u:a->e48=v;return; case 49u:a->e49=v;return; case 50u:a->e50=v;return; case 51u:a->e51=v;return; case 52u:a->e52=v;return; case 53u:a->e53=v;return; case 54u:a->e54=v;return; case 55u:a->e55=v;return;
case 56u:a->e56=v;return; case 57u:a->e57=v;return; case 58u:a->e58=v;return; case 59u:a->e59=v;return; case 60u:a->e60=v;return; case 61u:a->e61=v;return; case 62u:a->e62=v;return; case 63u:a->e63=v;return;
case 64u:a->e64=v;return; case 65u:a->e65=v;return; case 66u:a->e66=v;return; case 67u:a->e67=v;return; case 68u:a->e68=v;return; case 69u:a->e69=v;return; case 70u:a->e70=v;return; case 71u:a->e71=v;return;
case 72u:a->e72=v;return; case 73u:a->e73=v;return; case 74u:a->e74=v;return; case 75u:a->e75=v;return; case 76u:a->e76=v;return; case 77u:a->e77=v;return; case 78u:a->e78=v;return; case 79u:a->e79=v;return;
case 80u:a->e80=v;return; case 81u:a->e81=v;return; case 82u:a->e82=v;return; case 83u:a->e83=v;return; case 84u:a->e84=v;return; case 85u:a->e85=v;return; case 86u:a->e86=v;return; case 87u:a->e87=v;return;
case 88u:a->e88=v;return; case 89u:a->e89=v;return; case 90u:a->e90=v;return; case 91u:a->e91=v;return; case 92u:a->e92=v;return; case 93u:a->e93=v;return; case 94u:a->e94=v;return; case 95u:a->e95=v;return;
case 96u:a->e96=v;return; case 97u:a->e97=v;return; case 98u:a->e98=v;return; case 99u:a->e99=v;return; case 100u:a->e100=v;return; case 101u:a->e101=v;return; case 102u:a->e102=v;return; case 103u:a->e103=v;return;
case 104u:a->e104=v;return; case 105u:a->e105=v;return; case 106u:a->e106=v;return; case 107u:a->e107=v;return; case 108u:a->e108=v;return; case 109u:a->e109=v;return; case 110u:a->e110=v;return; case 111u:a->e111=v;return;
case 112u:a->e112=v;return; case 113u:a->e113=v;return; case 114u:a->e114=v;return; case 115u:a->e115=v;return; case 116u:a->e116=v;return; case 117u:a->e117=v;return; case 118u:a->e118=v;return; case 119u:a->e119=v;return;
case 120u:a->e120=v;return; case 121u:a->e121=v;return; case 122u:a->e122=v;return; case 123u:a->e123=v;return; case 124u:a->e124=v;return; case 125u:a->e125=v;return; case 126u:a->e126=v;return; case 127u:a->e127=v;return;
default:return;}}
ALWAYS_INLINE v10_s32_slot_t*v10_sl_pick(v10_sl32_t*a,u32 i){switch(i){case 0u:return &a->s0; case 1u:return &a->s1; case 2u:return &a->s2; case 3u:return &a->s3; case 4u:return &a->s4; case 5u:return &a->s5; case 6u:return &a->s6; case 7u:return &a->s7; case 8u:return &a->s8; case 9u:return &a->s9; case 10u:return &a->s10; case 11u:return &a->s11; case 12u:return &a->s12; case 13u:return &a->s13; case 14u:return &a->s14; case 15u:return &a->s15; case 16u:return &a->s16; case 17u:return &a->s17; case 18u:return &a->s18; case 19u:return &a->s19; case 20u:return &a->s20; case 21u:return &a->s21; case 22u:return &a->s22; case 23u:return &a->s23; case 24u:return &a->s24; case 25u:return &a->s25; case 26u:return &a->s26; case 27u:return &a->s27; case 28u:return &a->s28; case 29u:return &a->s29; case 30u:return &a->s30; case 31u:return &a->s31;default:return &a->s0;}}
ALWAYS_INLINE void v10_sl_zero(v10_sl32_t*a){a->s0.valid=0u;a->s1.valid=0u;a->s2.valid=0u;a->s3.valid=0u;a->s4.valid=0u;a->s5.valid=0u;a->s6.valid=0u;a->s7.valid=0u;a->s8.valid=0u;a->s9.valid=0u;a->s10.valid=0u;a->s11.valid=0u;a->s12.valid=0u;a->s13.valid=0u;a->s14.valid=0u;a->s15.valid=0u;a->s16.valid=0u;a->s17.valid=0u;a->s18.valid=0u;a->s19.valid=0u;a->s20.valid=0u;a->s21.valid=0u;a->s22.valid=0u;a->s23.valid=0u;a->s24.valid=0u;a->s25.valid=0u;a->s26.valid=0u;a->s27.valid=0u;a->s28.valid=0u;a->s29.valid=0u;a->s30.valid=0u;a->s31.valid=0u;}
ALWAYS_INLINE u32 v10_slot_touch(v10_s32_slot_t*s,u16 tag,u32 mask){if(!s->valid){s->tag=tag;s->mask=mask;s->mrg=0u;s->valid=1u;return 1u;}if(s->tag==tag){s->mask|=mask;s->mrg=1u;return 2u;}return 0u;}
static v10_arm_t*v10_pick_arm(u32 aid){switch(aid){
case 0u:return &g_arena.p12.u3m.a0;
case 1u:return &g_arena.p12.u3m.a1;
case 2u:return &g_arena.p12.u3m.a2;
case 3u:return &g_arena.p12.u3m.a3;
case 4u:return &g_arena.p12.u3m.a4;
case 5u:return &g_arena.p12.u3m.a5;
case 6u:return &g_arena.p12.u3m.a6;
case 7u:return &g_arena.p12.u3m.a7;
case 8u:return &g_arena.p12.u3m.a8;
case 9u:return &g_arena.p12.u3m.a9;
case 10u:return &g_arena.p12.u3m.a10;
case 11u:return &g_arena.p12.u3m.a11;
case 12u:return &g_arena.p12.u3m.a12;
case 13u:return &g_arena.p12.u3m.a13;
case 14u:return &g_arena.p12.u3m.a14;
case 15u:return &g_arena.p12.u3m.a15;
case 16u:return &g_arena.p12.u3m.a16;
case 17u:return &g_arena.p12.u3m.a17;
default:return &g_v10_u3m.a0;}}
ALWAYS_INLINE u32 v10_ci_wt_q20(u32 ci){switch(ci){case 0u:return 455980u; case 1u:return 531406u; case 2u:return 547075u; case 3u:return 411878u; case 4u:return 392248u; case 5u:return 313014u; case 6u:return 351693u; case 7u:return 308864u; case 8u:return 218279u; case 9u:return 221793u; case 10u:return 190670u; case 11u:return 224954u; case 12u:return 228311u; case 13u:return 226541u; case 14u:return 162723u; case 15u:return 180522u; case 16u:return 138200u; case 17u:return 164620u; case 18u:return 149666u; case 19u:return 138880u; case 20u:return 131131u; case 21u:return 138613u; case 22u:return 109101u; case 23u:return 113890u; case 24u:return 132719u; case 25u:return 130888u; case 26u:return 137016u; case 27u:return 135385u; case 28u:return 107449u; case 29u:return 101736u; case 30u:return 131652u; case 31u:return 99752u; case 32u:return 106370u; case 33u:return 90316u; case 34u:return 89926u; case 35u:return 102590u; case 36u:return 97125u; case 37u:return 106321u; case 38u:return 87494u; case 39u:return 71491u; case 40u:return 82520u; case 41u:return 62414u; case 42u:return 81056u; case 43u:return 69890u; case 44u:return 64527u; case 45u:return 54601u; case 46u:return 44549u; case 47u:return 39663u;default:return 1u;}}

ALWAYS_INLINE u32 v10_exact_sh(u32 shi,u32 fam,u32 u0,u32 u1){
switch(shi){
case 1u:return fam?0x07ff0000u:0x08010000u;
case 2u:return fam?0xf7ff0000u:0xf8010000u;
case 3u:return (u0?(0u-(1u<<25u)):(1u<<25u))+(u1?(0u-(1u<<23u)):(1u<<23u))-(1u<<15u);
case 4u:return (u0?(0u-(1u<<25u)):(1u<<25u))+(u1?(0u-(1u<<23u)):(1u<<23u))+(1u<<15u);
default:return 0u;}}
ALWAYS_INLINE u32 v10_ck_bit(u32 ly){switch(ly){case 0u:return 5u;case 1u:return 6u;case 2u:return 8u;case 3u:return 10u;case 4u:return 12u;default:return 17u;}}
ALWAYS_INLINE u32 v10_arm_id(u32 ly,u32 fk,u32 shi){
if(ly<5u)return (ly<<1u)+fk;
if(ly==5u)return 10u+fk+(shi<<1u);
if(ly==6u)return 14u+fk;
return 16u+fk;}
ALWAYS_INLINE u32 v10_bk32(u16 cs){return((u32)cs^((u32)cs>>5u)^((u32)cs>>10u))&31u;}
ALWAYS_INLINE u32 v10_allow_g(u32 b){switch(b){case 23u:return 14u;case 26u:return 8u;case 27u:return 22u;case 29u:return 14u;case 31u:return 20u;default:return 0u;}}
ALWAYS_INLINE u32 v10_mupd_g(u32 b){switch(b){case 21u:return 10u;case 22u:return 10u;case 23u:return 10u;case 24u:return 4u;case 29u:return 4u;default:return 0u;}}
ALWAYS_INLINE u32 v10_bm(u32 b){switch(b){case 0u:return 0x00020801u;case 2u:return 0x40060204u;case 7u:return 0x00000080u;case 17u:return 0x00860000u;case 18u:return 0x00440000u;default:return 0u;}}
ALWAYS_INLINE u32 v10_w14_8(u32 i){switch(i){case 0u:return 0x50c27a0au;case 1u:return 0x50c07a0au;case 2u:return 0xd0c07e02u;case 3u:return 0xd0027e02u;case 4u:return 0x50c07a0au;case 5u:return 0x50027a0au;case 6u:return 0xd0027e02u;default:return 0xd0007e02u;}}
ALWAYS_INLINE u32 v10_is_const_u(u32 b){if(b==0u||b==2u||b==7u||b==17u||b==18u)return 0u;if(b==9u||b==10u||b==13u||b==17u||b==18u||b==31u)return 0u;return 1u;}
ALWAYS_INLINE u32 v10_step_bok_disp(u32 b,u32 cs,u32 el,u32 rh,u32 allow,r42s_step_ctx_t*sc){
switch(b){
case 0u:return R42S_STEP_BOK_DB16_CONST(0u,g_p1_o,el,rh,cs,allow,sc);case 1u:return R42S_STEP_BOK_DB16_CONST(1u,g_p1_o,el,rh,cs,allow,sc);
case 2u:return R42S_STEP_BOK_DB16_CONST(2u,g_p1_o,el,rh,cs,allow,sc);case 3u:return R42S_STEP_BOK_DB16_CONST(3u,g_p1_o,el,rh,cs,allow,sc);
case 4u:return R42S_STEP_BOK_DB16_CONST(4u,g_p1_o,el,rh,cs,allow,sc);case 5u:return R42S_STEP_BOK_DB16_CONST(5u,g_p1_o,el,rh,cs,allow,sc);
case 6u:return R42S_STEP_BOK_DB16_CONST(6u,g_p1_o,el,rh,cs,allow,sc);case 7u:return R42S_STEP_BOK_DB16_CONST(7u,g_p1_o,el,rh,cs,allow,sc);
case 8u:return R42S_STEP_BOK_DB16_CONST(8u,g_p1_o,el,rh,cs,allow,sc);case 9u:return R42S_STEP_BOK_DB16_CONST(9u,g_p1_o,el,rh,cs,allow,sc);
case 10u:return R42S_STEP_BOK_DB16_CONST(10u,g_p1_o,el,rh,cs,allow,sc);case 11u:return R42S_STEP_BOK_DB16_CONST(11u,g_p1_o,el,rh,cs,allow,sc);
case 12u:return R42S_STEP_BOK_DB16_CONST(12u,g_p1_o,el,rh,cs,allow,sc);case 13u:return R42S_STEP_BOK_DB16_CONST(13u,g_p1_o,el,rh,cs,allow,sc);
case 14u:return R42S_STEP_BOK_DB16_CONST(14u,g_p1_o,el,rh,cs,allow,sc);case 15u:return R42S_STEP_BOK_DB16_CONST(15u,g_p1_o,el,rh,cs,allow,sc);
case 16u:return R42S_STEP_BOK_DB16_CONST(16u,g_p1_o,el,rh,cs,allow,sc);case 17u:return R42S_STEP_BOK_DB16_CONST(17u,g_p1_o,el,rh,cs,allow,sc);
case 18u:return R42S_STEP_BOK_DB16_CONST(18u,g_p1_o,el,rh,cs,allow,sc);case 19u:return R42S_STEP_BOK_DB16_CONST(19u,g_p1_o,el,rh,cs,allow,sc);
case 20u:return R42S_STEP_BOK_DB16_CONST(20u,g_p1_o,el,rh,cs,allow,sc);case 21u:return R42S_STEP_BOK_DB16_CONST(21u,g_p1_o,el,rh,cs,allow,sc);
case 22u:return R42S_STEP_BOK_DB16_CONST(22u,g_p1_o,el,rh,cs,allow,sc);case 23u:return R42S_STEP_BOK_DB16_CONST(23u,g_p1_o,el,rh,cs,allow,sc);
case 24u:return R42S_STEP_BOK_DB16_CONST(24u,g_p1_o,el,rh,cs,allow,sc);case 25u:return R42S_STEP_BOK_DB16_CONST(25u,g_p1_o,el,rh,cs,allow,sc);
case 26u:return R42S_STEP_BOK_DB16_CONST(26u,g_p1_o,el,rh,cs,allow,sc);case 27u:return R42S_STEP_BOK_DB16_CONST(27u,g_p1_o,el,rh,cs,allow,sc);
case 28u:return R42S_STEP_BOK_DB16_CONST(28u,g_p1_o,el,rh,cs,allow,sc);case 29u:return R42S_STEP_BOK_DB16_CONST(29u,g_p1_o,el,rh,cs,allow,sc);
case 30u:return R42S_STEP_BOK_DB16_CONST(30u,g_p1_o,el,rh,cs,allow,sc);default:return R42S_STEP_BOK_DB16_CONST(31u,g_p1_o,el,rh,cs,allow,sc);}}
ALWAYS_INLINE void v10_tick_adv(u32 is_b0,u32 k,u32 b15,u32 b16){
u32 f15=(k&1u)^b15,f16=((k>>1u)&1u)^b16,sel=(f16<<1u)|f15;
if(is_b0){switch(sel){
case 0u:r42_v5c_ring64x64_tick(&g_p1_rlo_adv0_base,&g_p1_rhi_adv0_base,&g_p1_hc_adv0_base,P1_SUB_CAP_ADV0_BASE);break;
case 1u:r42_v5c_ring64x64_tick(&g_p1_rlo_adv0_d15,&g_p1_rhi_adv0_d15,&g_p1_hc_adv0_d15,P1_SUB_CAP_ADV0_D15);break;
case 2u:r42_v5c_ring64x64_tick(&g_p1_rlo_adv0_d16,&g_p1_rhi_adv0_d16,&g_p1_hc_adv0_d16,P1_SUB_CAP_ADV0_D16);break;
default:r42_v5c_ring64x64_tick(&g_p1_rlo_adv0_d1516,&g_p1_rhi_adv0_d1516,&g_p1_hc_adv0_d1516,P1_SUB_CAP_ADV0_D1516);break;}}
else{switch(sel){
case 0u:r42_v5c_ring64x64_tick(&g_p1_rlo_adv_base,&g_p1_rhi_adv_base,&g_p1_hc_adv_base,P1_SUB_CAP_ADV_BASE);break;
case 1u:r42_v5c_ring64x64_tick(&g_p1_rlo_adv_d15,&g_p1_rhi_adv_d15,&g_p1_hc_adv_d15,P1_SUB_CAP_ADV_D15);break;
case 2u:r42_v5c_ring64x64_tick(&g_p1_rlo_adv_d16,&g_p1_rhi_adv_d16,&g_p1_hc_adv_d16,P1_SUB_CAP_ADV_D16);break;
default:r42_v5c_ring64x64_tick(&g_p1_rlo_adv_d1516,&g_p1_rhi_adv_d1516,&g_p1_hc_adv_d1516,P1_SUB_CAP_ADV_D1516);break;}}}
ALWAYS_INLINE void v10_tick_mbf(u32 ly,u32 kind){
switch(ly){
case 0u:if(kind==2u)r42_v5c_ring64x64_tick(&g_p1_rlo_mh0,&g_p1_rhi_mh0,&g_p1_hc_mh0,P1_SUB_CAP_MH0);else if(kind==1u)r42_v5c_ring64x64_tick(&g_p1_rlo_mi0,&g_p1_rhi_mi0,&g_p1_hc_mi0,P1_SUB_CAP_MI0);else r42_v5c_ring64x64_tick(&g_p1_rlo_mo0,&g_p1_rhi_mo0,&g_p1_hc_mo0,P1_SUB_CAP_MO0);break;
case 1u:if(kind==2u)r42_v5c_ring64x64_tick(&g_p1_rlo_mh1,&g_p1_rhi_mh1,&g_p1_hc_mh1,P1_SUB_CAP_MH1);else if(kind==1u)r42_v5c_ring64x64_tick(&g_p1_rlo_mi1,&g_p1_rhi_mi1,&g_p1_hc_mi1,P1_SUB_CAP_MI1);else r42_v5c_ring64x64_tick(&g_p1_rlo_mo1,&g_p1_rhi_mo1,&g_p1_hc_mo1,P1_SUB_CAP_MO1);break;
case 2u:if(kind==2u)r42_v5c_ring64x64_tick(&g_p1_rlo_mh2,&g_p1_rhi_mh2,&g_p1_hc_mh2,P1_SUB_CAP_MH2);else if(kind==1u)r42_v5c_ring64x64_tick(&g_p1_rlo_mi2,&g_p1_rhi_mi2,&g_p1_hc_mi2,P1_SUB_CAP_MI2);else r42_v5c_ring64x64_tick(&g_p1_rlo_mo2,&g_p1_rhi_mo2,&g_p1_hc_mo2,P1_SUB_CAP_MO2);break;
case 3u:if(kind==2u)r42_v5c_ring64x64_tick(&g_p1_rlo_mh3,&g_p1_rhi_mh3,&g_p1_hc_mh3,P1_SUB_CAP_MH3);else if(kind==1u)r42_v5c_ring64x64_tick(&g_p1_rlo_mi3,&g_p1_rhi_mi3,&g_p1_hc_mi3,P1_SUB_CAP_MI3);else r42_v5c_ring64x64_tick(&g_p1_rlo_mo3,&g_p1_rhi_mo3,&g_p1_hc_mo3,P1_SUB_CAP_MO3);break;
case 4u:if(kind==2u)r42_v5c_ring64x64_tick(&g_p1_rlo_mh4,&g_p1_rhi_mh4,&g_p1_hc_mh4,P1_SUB_CAP_MH4);else if(kind==1u)r42_v5c_ring64x64_tick(&g_p1_rlo_mi4,&g_p1_rhi_mi4,&g_p1_hc_mi4,P1_SUB_CAP_MI4);else r42_v5c_ring64x64_tick(&g_p1_rlo_mo4,&g_p1_rhi_mo4,&g_p1_hc_mo4,P1_SUB_CAP_MO4);break;
case 5u:if(kind==2u)r42_v5c_ring64x64_tick(&g_p1_rlo_mh5,&g_p1_rhi_mh5,&g_p1_hc_mh5,P1_SUB_CAP_MH5);else if(kind==1u)r42_v5c_ring64x64_tick(&g_p1_rlo_mi5,&g_p1_rhi_mi5,&g_p1_hc_mi5,P1_SUB_CAP_MI5);else r42_v5c_ring64x64_tick(&g_p1_rlo_mo5,&g_p1_rhi_mo5,&g_p1_hc_mo5,P1_SUB_CAP_MO5);break;
case 6u:if(kind==2u)r42_v5c_ring64x64_tick(&g_p1_rlo_mh6,&g_p1_rhi_mh6,&g_p1_hc_mh6,P1_SUB_CAP_MH6);else if(kind==1u)r42_v5c_ring64x64_tick(&g_p1_rlo_mi6,&g_p1_rhi_mi6,&g_p1_hc_mi6,P1_SUB_CAP_MI6);else r42_v5c_ring64x64_tick(&g_p1_rlo_mo6,&g_p1_rhi_mo6,&g_p1_hc_mo6,P1_SUB_CAP_MO6);break;
default:if(kind==2u)r42_v5c_ring64x64_tick(&g_p1_rlo_mh7,&g_p1_rhi_mh7,&g_p1_hc_mh7,P1_SUB_CAP_MH7);else if(kind==1u)r42_v5c_ring64x64_tick(&g_p1_rlo_mi7,&g_p1_rhi_mi7,&g_p1_hc_mi7,P1_SUB_CAP_MI7);else r42_v5c_ring64x64_tick(&g_p1_rlo_mo7,&g_p1_rhi_mo7,&g_p1_hc_mo7,P1_SUB_CAP_MO7);break;}}
ALWAYS_INLINE void v10_tick_moc(u32 ly){
u64*rlo=&g_p1_rlo_moc0,*rhi=&g_p1_rhi_moc0;u32*hc=&g_p1_hc_moc0,cap=P1_SUB_CAP_MOC0;
switch(ly){
case 1u:rlo=&g_p1_rlo_moc1;rhi=&g_p1_rhi_moc1;hc=&g_p1_hc_moc1;cap=P1_SUB_CAP_MOC1;break;
case 2u:rlo=&g_p1_rlo_moc2;rhi=&g_p1_rhi_moc2;hc=&g_p1_hc_moc2;cap=P1_SUB_CAP_MOC2;break;
case 3u:rlo=&g_p1_rlo_moc3;rhi=&g_p1_rhi_moc3;hc=&g_p1_hc_moc3;cap=P1_SUB_CAP_MOC3;break;
case 4u:rlo=&g_p1_rlo_moc4;rhi=&g_p1_rhi_moc4;hc=&g_p1_hc_moc4;cap=P1_SUB_CAP_MOC4;break;
case 5u:rlo=&g_p1_rlo_moc5;rhi=&g_p1_rhi_moc5;hc=&g_p1_hc_moc5;cap=P1_SUB_CAP_MOC5;break;
case 6u:rlo=&g_p1_rlo_moc6;rhi=&g_p1_rhi_moc6;hc=&g_p1_hc_moc6;cap=P1_SUB_CAP_MOC6;break;
case 7u:rlo=&g_p1_rlo_moc7;rhi=&g_p1_rhi_moc7;hc=&g_p1_hc_moc7;cap=P1_SUB_CAP_MOC7;break;
default:break;}
for(u32 i=0u;i<32u;i++)r42_v5c_ring64x64_tick(rlo,rhi,hc,cap);}
LOCAL_NOINLINE void f13_leaf_v13(void){
if(!g_p1_dfs_go||g_p1_n_f14>=P1_CAP_F14||g_p1_win_done){g_p1_dfs_go=0u;return;}
g_p1_n_f14++;g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=g_in_AL15^(u32)(g_p1_n_f14*0x9e3779b9u);g_surv_f14.b01=g_p1_b01;g_surv_f14.d13_id=g_p1_d13_id;g_surv_f14.sh=g_p1_cur_sh;g_surv_f14.shi=g_p1_cur_shi;
if(phase1_close_f14_survivor()){g_p1_win_done=1u;g_p1_dfs_go=0u;}}
ALWAYS_INLINE u32 v10_f13_step(u32 st,u32 u,u32 b){
return r42s_f13_step_k2s0_bits(st,u,(g_f14_ca1>>b)&1u,(g_f14_ca2>>b)&1u,(g_f14_ce1>>b)&1u,(g_f14_ce2>>b)&1u,(g_f14_mar_b>>b)&1u,(g_f14_mar_x>>b)&1u,(g_f14_mal_b>>b)&1u,(g_f14_mal_x>>b)&1u,(g_f14_cer_b>>b)&1u,(g_f14_cer_e>>b)&1u,(g_f14_cel_b>>b)&1u,(g_f14_cel_e>>b)&1u,(g_f14_rhs14>>b)&1u);}
ALWAYS_INLINE u32 v10_f13_b0(u32*r0,u32*r1){
return r42s_f13_b0_joint_30(g_f14_ca1&1u,g_f14_ca2&1u,g_f14_ce1&1u,g_f14_ce2&1u,g_f14_mar_b&1u,g_f14_mar_x&1u,g_f14_mal_b&1u,g_f14_mal_x&1u,g_f14_cer_b&1u,g_f14_cer_e&1u,g_f14_cel_b&1u,g_f14_cel_e&1u,g_f14_rhs14&1u,r0,r1);}
ALWAYS_INLINE u32 v10_f13_b2(u32 st,u32 b,u32*r0,u32*r1){
return r42s_f13_b2_joint(st,(g_f14_ca1>>b)&1u,(g_f14_ca2>>b)&1u,(g_f14_ce1>>b)&1u,(g_f14_ce2>>b)&1u,(g_f14_mar_b>>b)&1u,(g_f14_mar_x>>b)&1u,(g_f14_mal_b>>b)&1u,(g_f14_mal_x>>b)&1u,(g_f14_cer_b>>b)&1u,(g_f14_cer_e>>b)&1u,(g_f14_cel_b>>b)&1u,(g_f14_cel_e>>b)&1u,(g_f14_rhs14>>b)&1u,r0,r1);}
ALWAYS_INLINE void v10_tick_d3u(u32 b){
if(v10_is_const_u(b))r42_v5c_ring64x64_tick(&g_p1_rlo_d3_cu,&g_p1_rhi_d3_cu,&g_p1_hc_d3_cu,P1_SUB_CAP_D3_CU);
else r42_v5c_ring64x64_tick(&g_p1_rlo_d3_fu,&g_p1_rhi_d3_fu,&g_p1_hc_d3_fu,P1_SUB_CAP_D3_FU);}
LOCAL_NOINLINE void v10_rec_d3(u32 b,u32 r,u32 cw,u32 di){
if(!g_p1_dfs_go)return;
if(b>g_v10_d3_maxb)g_v10_d3_maxb=b;
if(b==32u){g_p1_d13_id=di;g_f14_win_w14=cw;f13_leaf_v13();return;}
if(b==2u||b==7u||b==17u||b==18u){
u32 m=v10_bm(b),cwb=((cw>>b)&1u)?(cw^m):cw,r0=0u,r1=0u;
r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b2_pair,&g_p1_rhi_d3_b2_pair,&g_p1_hc_d3_b2_pair,P1_SUB_CAP_D3_B2_PAIR);
u32 ok=v10_f13_b2(r,b,&r0,&r1);
if(ok&1u){r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b2_m0,&g_p1_rhi_d3_b2_m0,&g_p1_hc_d3_b2_m0,P1_SUB_CAP_D3_B2_M0);v10_rec_d3(b+1u,r0,cwb,di);}
if(ok&2u){r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b2_m1,&g_p1_rhi_d3_b2_m1,&g_p1_hc_d3_b2_m1,P1_SUB_CAP_D3_B2_M1);v10_rec_d3(b+1u,r1,cwb^m,di);}
}else{v10_tick_d3u(b);u32 nr=v10_f13_step(r,(cw>>b)&1u,b);if(nr>>7u)v10_rec_d3(b+1u,nr,cw,di);}}
LOCAL_NOINLINE void v10_rec_b13_16(u32 b,u32 r,u32 cw,u32 di,u32 wb,u32 wref){
if(!g_p1_dfs_go)return;
if(b>g_v10_d3_maxb)g_v10_d3_maxb=b;
if(b==17u){u32 fd=cw^wref;v10_rec_d3(17u,r,cw,di);v10_rec_d3(17u,r,wb^fd,di);return;}
v10_tick_d3u(b);u32 nr=v10_f13_step(r,(cw>>b)&1u,b);if(nr>>7u)v10_rec_b13_16(b+1u,nr,cw,di,wb,wref);}
LOCAL_NOINLINE void v10_rec_grp(u32 b,u32 r,u32 cw,u32 grp){
if(!g_p1_dfs_go)return;
if(b>g_v10_d3_maxb)g_v10_d3_maxb=b;
if(b==13u){
u32 d0=grp?1u:0u,d1=grp?3u:2u;
u32 w00=v10_w14_8(grp?2u:0u),w01=v10_w14_8(grp?3u:1u),w10=v10_w14_8(grp?6u:4u),w11=v10_w14_8(grp?7u:5u);
u32 f=cw^w00;
g_f14_rhs14=g_v10_rhs_base-g_pp_d13[d0];v10_rec_b13_16(13u,r,cw,d0,w01,w00);
g_f14_rhs14=g_v10_rhs_base-g_pp_d13[d1];v10_rec_b13_16(13u,r,w10^f,d1,w11,w10);return;}
if(b==7u){
u32 m=0x80u,cwb=((cw>>7u)&1u)?(cw^m):cw,r0=0u,r1=0u;
r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b2_pair,&g_p1_rhi_d3_b2_pair,&g_p1_hc_d3_b2_pair,P1_SUB_CAP_D3_B2_PAIR);
u32 ok=v10_f13_b2(r,7u,&r0,&r1);
if(ok&1u){r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b2_m0,&g_p1_rhi_d3_b2_m0,&g_p1_hc_d3_b2_m0,P1_SUB_CAP_D3_B2_M0);v10_rec_grp(8u,r0,cwb,grp);}
if(ok&2u){r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b2_m1,&g_p1_rhi_d3_b2_m1,&g_p1_hc_d3_b2_m1,P1_SUB_CAP_D3_B2_M1);v10_rec_grp(8u,r1,cwb^m,grp);}
}else{v10_tick_d3u(b);u32 nr=v10_f13_step(r,(cw>>b)&1u,b);if(nr>>7u)v10_rec_grp(b+1u,nr,cw,grp);}}
LOCAL_NOINLINE void v10_rec_all8(u32 b,u32 r,u32 cw){
if(!g_p1_dfs_go)return;
if(b>g_v10_d3_maxb)g_v10_d3_maxb=b;
if(b==0u){
u32 m=v10_bm(0u),cwb=((cw>>0u)&1u)?(cw^m):cw,r0=0u,r1=0u;
r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b0_pair,&g_p1_rhi_d3_b0_pair,&g_p1_hc_d3_b0_pair,P1_SUB_CAP_D3_B0_PAIR);
u32 ok=v10_f13_b0(&r0,&r1);
if(ok&1u){r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b0_m0,&g_p1_rhi_d3_b0_m0,&g_p1_hc_d3_b0_m0,P1_SUB_CAP_D3_B0_M0);v10_rec_all8(1u,r0,cwb);}
if(ok&2u){r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b0_m1,&g_p1_rhi_d3_b0_m1,&g_p1_hc_d3_b0_m1,P1_SUB_CAP_D3_B0_M1);v10_rec_all8(1u,r1,cwb^m);}
return;}
if(b==3u){u32 fd=cw^v10_w14_8(0u);v10_rec_grp(3u,r,cw,0u);v10_rec_grp(3u,r,v10_w14_8(2u)^fd,1u);return;}
if(b==2u){
u32 m=v10_bm(2u),cwb=((cw>>2u)&1u)?(cw^m):cw,r0=0u,r1=0u;
r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b2_pair,&g_p1_rhi_d3_b2_pair,&g_p1_hc_d3_b2_pair,P1_SUB_CAP_D3_B2_PAIR);
u32 ok=v10_f13_b2(r,2u,&r0,&r1);
if(ok&1u){r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b2_m0,&g_p1_rhi_d3_b2_m0,&g_p1_hc_d3_b2_m0,P1_SUB_CAP_D3_B2_M0);v10_rec_all8(3u,r0,cwb);}
if(ok&2u){r42_v5c_ring64x64_tick(&g_p1_rlo_d3_b2_m1,&g_p1_rhi_d3_b2_m1,&g_p1_hc_d3_b2_m1,P1_SUB_CAP_D3_B2_M1);v10_rec_all8(3u,r1,cwb^m);}
}else{v10_tick_d3u(b);u32 nr=v10_f13_step(r,(cw>>b)&1u,b);if(nr>>7u)v10_rec_all8(b+1u,nr,cw);}}
LOCAL_NOINLINE void v10_eval_dc5(u32 cw15,u32 cw16,u32 fk,u32 u0v,u32 u1v,u32 u3v,u32 shi){
g_p1_eq17_hit++;if(!g_p1_dfs_go)return;
if(g_p1_hc_eq17>=P1_SUB_CAP_EQ17){g_p1_dfs_go=0u;return;}
g_p1_hc_eq17++;
if(!g_v10_st.eq17_ready){
bool_eval_eq17_tail_r42_c2w(&g_p1_o,&g_v10_st);
g_out_AL10=g_v10_st.AL10;g_out_AR10=g_v10_st.AR10;g_out_T1_14_L=g_v10_st.T1_14_L;g_out_T1_14_R=g_v10_st.T1_14_R;
g_out_T1_13_L=g_v10_st.T1_13_L;g_out_T1_13_R=g_v10_st.T1_13_R;g_out_T1_10_Lb=g_v10_st.T1_10_Lb;g_out_T1_10_Rb=g_v10_st.T1_10_Rb;
g_out_CE10_Lb=g_v10_st.CE10_Lb;g_out_CE10_Rb=g_v10_st.CE10_Rb;}
u32 r_el12=g_p1_o.cEL12-cw16,r_er12=g_p1_o.cER12-cw16,r_al8=g_p1_o.cAL8-cw16,r_ar8=g_p1_o.cAR8-cw16;
u32 r_s0al=S0(r_al8),r_s0ar=S0(r_ar8),r_s1el=S1(r_el12),r_s1er=S1(r_er12);
u32 w20z=((cw15>>20u)&1u)^1u,b01=(fk<<4u)|(u0v<<3u)|(u1v<<2u)|(w20z<<1u)|u3v;
u32 sh=v10_exact_sh(shi,fk,u0v,u1v);
u32 db=(fk?g_pp_d15_diff:0u)|(u0v<<25u)|(u1v<<23u)|(w20z<<21u)|(u3v<<19u);
u32 EL11_b=g_p1_o.EL11_cL-(g_p1_o.ne14L&r_el12),ER11_b=(g_p1_o.EL11_cR-db)-(g_p1_o.ne14R&r_er12);
u32 EL11=EL11_b-cw15,ER11=ER11_b-cw15;
u32 T1_11_L=0u-g_p1_o.bA7L-(g_p1_o.a109xL&r_al8),T1_11_R=0u-g_p1_o.bA7R-(g_p1_o.a109xR&r_ar8);
u32 AL7=EL11-T1_11_L,AR7=ER11-T1_11_R;
u32 mjL=r_al8^((g_p1_o.AL9^r_al8)&(r_al8^AL7)),mjR=r_ar8^((g_p1_o.AR9^r_ar8)&(r_ar8^AR7));
u32 chL=EL11^(g_p1_o.EL13&(r_el12^EL11)),chR=ER11^(g_p1_o.ER13&(r_er12^ER11));
u32 tL=g_out_T1_10_Lb-mjL,tR=g_out_T1_10_Rb-mjR,ce2=g_out_CE10_Lb-chL,ceR=g_out_CE10_Rb-chR,ce1=ceR-R42_DW14;
g_f14_AL8=r_al8;g_f14_AR8=r_ar8;g_f14_EL12=r_el12;g_f14_ER12=r_er12;
g_f14_T1_11_L=T1_11_L;g_f14_T1_11_R=T1_11_R;g_f14_EL11_b=EL11_b;g_f14_ER11_b=ER11_b;
g_f14_cw15=cw15;g_f14_cw16=cw16;g_p1_b01=b01;g_p1_cur_sh=sh;g_p1_cur_shi=shi;
g_f14_ca1=ce1-tR;g_f14_ca2=ce2-tL;g_f14_ce1=ce1;g_f14_ce2=ce2;
g_f14_mar_b=r_ar8&AR7;g_f14_mar_x=r_ar8^AR7;g_f14_mal_b=r_al8&AL7;g_f14_mal_x=r_al8^AL7;
g_f14_cer_b=r_er12&ER11;g_f14_cer_e=~r_er12;g_f14_cel_b=r_el12&EL11;g_f14_cel_e=~r_el12;
g_v10_rhs_base=g_p1_o.rinv+r_s0al-r_s0ar+r_s1er-r_s1el+sh;
g_f14_rhs14=g_v10_rhs_base-g_pp_d13[0];
g_v10_d3_maxb=0u;
v10_rec_all8(0u,0u,v10_w14_8(0u));
if(g_v10_d3_maxb>=2u)r42_v5c_ring64x64_tick(&g_p1_rlo_s2,&g_p1_rhi_s2,&g_p1_hc_s2,P1_SUB_CAP_S2);
if(g_v10_d3_maxb>=6u)r42_v5c_ring64x64_tick(&g_p1_rlo_s3,&g_p1_rhi_s3,&g_p1_hc_s3,P1_SUB_CAP_S3);
if(g_v10_d3_maxb>=11u)r42_v5c_ring64x64_tick(&g_p1_rlo_s4,&g_p1_rhi_s4,&g_p1_hc_s4,P1_SUB_CAP_S4);}
ALWAYS_INLINE u32 v10_check_partial(u32 f15,u32 f16,u32 fk,u32 u3v,u32 lo){
if(lo<=4u&&((f15>>4u)&1u)!=fk)return 0u;
if(lo<=0u&&((((f16>>0u)^(f16>>4u))&1u)^fk)!=u3v)return 0u;
if(lo<=5u&&((f15>>5u)&1u)!=((f15>>22u)&1u))return 0u;
if(lo<=12u&&((f15>>12u)&1u)!=(((f15>>23u)&1u)^1u^fk))return 0u;
if(lo<=13u&&((f15>>13u)&1u)!=(((f15>>23u)&1u)^1u^fk))return 0u;
if(lo<=12u&&((f16>>12u)&1u)!=(((f16>>16u)&1u)^fk))return 0u;
if(lo<=16u&&((f15>>16u)&1u)!=(((f15>>17u)&1u)^1u))return 0u;
if(lo<=16u&&((f16>>16u)&1u)!=((((f16>>23u)^(f16>>24u)^(f16>>26u))&1u)^1u))return 0u;
if(lo<=6u&&((f16>>6u)&1u)!=(((f16>>23u)&1u)^(((f15>>20u)&1u)^1u)))return 0u;
if(lo<=13u&&((f16>>13u)&1u)!=(((f16>>28u)&1u)^fk))return 0u;
if(lo<=8u&&((f16>>8u)&1u)!=(((f16>>29u)&1u)^((f15>>22u)&1u)))return 0u;
if(lo<=10u&&((f15>>10u)&1u)!=(((f15>>25u)&1u)^1u^fk))return 0u;
if(lo<=10u&&((f15>>10u)&1u)!=((f15>>29u)&1u))return 0u;
if(lo<=10u&&((f15>>31u)&1u)!=(((f15>>27u)^(f15>>10u))&1u))return 0u;
if(lo<=10u&&((f16>>14u)&1u)!=(((f16>>10u)&1u)^fk^1u))return 0u;
if(lo<=10u&&((f16>>31u)&1u)!=(((f16>>10u)&1u)^(((f15>>24u)&1u)^1u)))return 0u;
if(lo<=12u){u32 u0v=((f15>>24u)&1u)^1u,u1v=((f15>>22u)&1u)^1u,w15_12=(f15>>12u)&1u;
if((w15_12^((f15>>21u)&1u)^u1v^fk^1u)!=u0v)return 0u;
if(lo<=10u&&(w15_12^fk)==0u){u32 gb=(((f15>>17u)^(f15>>10u))&1u)^u0v^u3v^fk;if(((f15>>27u)&1u)!=gb)return 0u;}}
return 1u;}
static void v10_bw_jump(int ly,u32 aid,int idx,u32 f15,u32 f16,u32 fk,u32 u3v,u32 shi_f,
                        u32 f15m,u32 f15v,u32 f16m,u32 f16v){
if(!g_p1_dfs_go)return;
if(ly<0){
v10_nd_t me=v10_nd64_get(&g_v10_u3m.l0_a,(u32)idx);
u32 full15=(f15&~0xFu)|(me.el&0xFu),full16=(f16&~0xFu)|(me.rh&0xFu);
if(((full15^f15v)&f15m&0xFu)!=0u||((full16^f16v)&f16m&0xFu)!=0u)return;
if(!v10_check_partial(full15,full16,fk,u3v,0u))return;
u32 u0v=((full15>>24u)&1u)^1u,u1v=((full15>>22u)&1u)^1u;
v10_eval_dc5(full15,full16,fk,u0v,u1v,u3v,shi_f);return;}
u32 b_cur=v10_ck_bit((u32)ly);v10_arm_t*A=v10_pick_arm(aid);v10_nd_t nd=v10_nd_get(&A->nd,(u32)idx);
for(int16_t ei=nd.eh;ei>=0&&g_p1_dfs_go;){
r42_v5c_ring64x64_tick(&g_p1_rlo_bw_e,&g_p1_rhi_bw_e,&g_p1_hc_bw_e,P1_SUB_CAP_BW_E);
v10_ed_t e=v10_ed_get(&A->ed,(u32)ei);ei=e.nxt;
int ply=(e.pci==0xFFu)?-1:(int)e.pci;u32 paid=(e.pci==0xFFu)?0u:(u32)e.paid;
u32 b_prev=(ply<0)?4u:v10_ck_bit((u32)ply);
u32 seg_m=((1u<<b_cur)-1u)^((1u<<b_prev)-1u);
u32 ew15=((u32)e.w15s)<<b_prev,ew16=((u32)e.w16s)<<b_prev;
if(((ew15^f15v)&f15m&seg_m)!=0u||((ew16^f16v)&f16m&seg_m)!=0u)continue;
u32 nf15=(f15&~seg_m)|(ew15&seg_m),nf16=(f16&~seg_m)|(ew16&seg_m);
if(!v10_check_partial(nf15,nf16,fk,u3v,b_prev))continue;
if(ply>=0){
u32 pm=v10_nd_get(&v10_pick_arm(paid)->nd,(u32)e.pidx).m1;
if(!(((pm>>16u)>>fk)&1u)||!(((pm>>18u)>>u3v)&1u))continue;
if(b_prev>=1u&&(f16m&1u)&&!((pm>>(f16v&1u))&1u))continue;
if(b_prev>=6u&&(f15m&(1u<<5u))&&!(((pm>>2u)>>(((f15v>>5u)&1u)^1u))&1u))continue;
if(b_prev>=7u&&(f16m&(1u<<6u))&&!(((pm>>4u)>>((f16v>>6u)&1u))&1u))continue;
if(b_prev>=9u&&(f16m&(1u<<8u))&&!(((pm>>6u)>>((f16v>>8u)&1u))&1u))continue;
if(b_prev>=11u){
if((f16m&(1u<<10u))&&!(((pm>>8u)>>((f16v>>10u)&1u))&1u))continue;
if((f15m&(1u<<10u))&&!(((pm>>14u)>>((f15v>>10u)&1u))&1u))continue;}
if(b_prev>=13u&&(f15m&(1u<<12u))&&!(((pm>>10u)>>((f15v>>12u)&1u))&1u))continue;}
v10_bw_jump(ply,paid,(int)e.pidx,nf15,nf16,fk,u3v,shi_f,f15m,f15v,f16m,f16v);}}
static void v10_dfs_step(int arm_k,int cur_ly,u32 cur_aid,int cur_idx,
                         u32 b,u32 cs,u32 el,u32 rh,u8 shi,u8 fk,u8 u3k,u32 u3_fix,
                         u32 m1,u32 m2,u32 w15,u32 w16,u32 entered){
if(!g_p1_dfs_go)return;
if(!entered){
int nly=-1;u32 naid=0u;
if(arm_k==0){
if(b==5u)nly=0;else if(b==6u)nly=1;else if(b==8u)nly=2;
else if(b==10u)nly=3;else if(b==12u)nly=4;else if(b==17u)nly=5;}
else if(arm_k==2&&b==17u)nly=6;
else if(arm_k==3&&b==17u)nly=7;
if(nly>=0){
naid=v10_arm_id((u32)nly,(u32)fk,(u32)shi);
v10_arm_t*A=v10_pick_arm(naid);u32 bk=v10_bk32((u16)cs);u16 tg=(u16)(cs>>5u);
v10_s32_slot_t*sl=v10_sl_pick(&A->sl,bk);
u32 rc=v10_slot_touch(sl,tg,m1);
v10_tick_mbf((u32)nly,rc);
if(rc==0u||A->n_ed>=128u){
v10_dfs_step(arm_k,cur_ly,cur_aid,cur_idx,b,cs,el,rh,shi,fk,u3k,u3_fix,m1,m2,w15,w16,1u);
return;}
r42_v5c_ring64x64_tick(&g_p1_rlo_bw_or,&g_p1_rhi_bw_or,&g_p1_hc_bw_or,P1_SUB_CAP_BW_OR);
v10_nd_t d=(rc==2u)?v10_nd_get(&A->nd,bk):(v10_nd_t){el,rh,0u,0u,(u16)cs,-1,shi,fk,0u,0u};
d.m1|=m1;d.m2|=m2;
int16_t ei=(int16_t)A->n_ed++;
u32 bp=(cur_ly<0)?4u:v10_ck_bit((u32)cur_ly);
u32 sm=((1u<<b)-1u)^((1u<<bp)-1u);
v10_ed_t e={(int16_t)cur_idx,d.eh,(u16)((w15&sm)>>bp),(u16)((w16&sm)>>bp),(cur_ly<0)?0xFFu:(u8)cur_ly,(u8)cur_aid,0u,0u};
v10_ed_set(&A->ed,(u32)ei,e);d.eh=ei;v10_nd_set(&A->nd,bk,d);
return;}}
u32 mw0=m1&3u,mu1=(m1>>2u)&3u,mw6=(m1>>4u)&3u,mw8=(m1>>6u)&3u,mw10=(m1>>8u)&3u;
u32 m15_12=(m1>>10u)&3u,m16_12=(m1>>12u)&3u,m15_10=(m1>>14u)&3u,mu3=(m1>>18u)&3u;
u32 m15_16=m2&3u,m16_16=(m2>>2u)&3u,m15_17=(m2>>4u)&3u,m16_13=(m2>>6u)&3u;
u32 mw20=(m2>>8u)&3u,mw21=(m2>>10u)&3u,mp234=(m2>>12u)&3u,mw27=(m2>>14u)&3u;
u32 b13m=(m2>>16u)&3u,mu0m=(m2>>18u)&3u;
u32 allow=0u,nt=0u;
if(b<=6u||b==10u||b==12u||b==20u){allow=0xFu;nt=0u;}
else if(b==7u||b==9u||b==11u){allow=(1u<<fk)|(1u<<(fk|2u));nt=2u;}
else if(b==8u||b==15u||b==30u){allow=(1u<<(fk^1u))|(1u<<((fk^1u)|2u));nt=2u;}
else if(b==13u){if(m15_12&1u)allow|=5u;if(m15_12&2u)allow|=10u;nt=(m15_12==3u)?0u:2u;}
else if(b==14u){if(mw10&1u)allow|=1u<<(fk|((fk^1u)<<1u));if(mw10&2u)allow|=1u<<(fk|(fk<<1u));nt=(mw10==3u)?1u:3u;}
else if(b==16u){if(m16_12&1u)allow|=1u<<(fk|(fk<<1u));if(m16_12&2u)allow|=1u<<(fk|((fk^1u)<<1u));nt=(m16_12==3u)?1u:3u;}
else if(b==17u){if(m15_16&1u)allow|=8u;if(m15_16&2u)allow|=4u;nt=(m15_16==3u)?1u:3u;}
else if(b==18u){if(mu3&1u)allow|=10u;if(mu3&2u)allow|=5u;nt=(mu3==3u)?0u:2u;}
else if(b==19u){allow=10u;nt=2u;}
else if(b==21u){if(mw0&1u){u32 x=1u^fk;allow|=(1u<<(x<<1u))|(1u<<(1u|(x<<1u)));}if(mw0&2u){u32 x=fk;allow|=(1u<<(x<<1u))|(1u<<(1u|(x<<1u)));}nt=(mw0==3u)?0u:1u;}
else if(b==22u){if(mu1&1u)allow|=10u;if(mu1&2u)allow|=5u;nt=(mu1==3u)?0u:2u;}
else if(b==23u){u32 v15m=0u,v16m=0u;if(m15_12&1u)v15m|=1u<<(1u^fk);if(m15_12&2u)v15m|=1u<<fk;
for(u32 a=0u;a<2u;a++)if((mw6>>a)&1u)for(u32 c=0u;c<2u;c++)if((mw20>>c)&1u)v16m|=1u<<(a^c^1u);
for(u32 a=0u;a<2u;a++)for(u32 c=0u;c<2u;c++)if(((v15m>>a)&1u)&&((v16m>>c)&1u))allow|=1u<<(a|(c<<1u));
nt=(v15m==3u&&v16m==3u)?0u:((v15m==3u)?2u:((v16m==3u)?1u:3u));}
else if(b==24u){if(mu0m&1u)allow|=10u;if(mu0m&2u)allow|=5u;nt=(mu0m==3u)?0u:2u;}
else if(b==25u){if(m15_10&1u)allow|=1u<<((1u^fk)|2u);if(m15_10&2u)allow|=1u<<(fk|2u);nt=(m15_10==3u)?2u:3u;}
else if(b==26u){u32 v16m=0u;for(u32 a=0u;a<2u;a++)if((m16_16>>a)&1u)for(u32 c=0u;c<2u;c++)if((mp234>>c)&1u)v16m|=1u<<(a^c^1u);if(v16m&1u)allow|=1u;if(v16m&2u)allow|=4u;nt=(v16m==3u)?2u:3u;}
else if(b==27u){if(b13m&2u)allow|=3u;if(b13m&1u){for(u32 t=0u;t<2u;t++)if((m15_17>>t)&1u)for(u32 a=0u;a<2u;a++)if((m15_10>>a)&1u)for(u32 u=0u;u<2u;u++)if((mu0m>>u)&1u)allow|=1u<<(t^a^u^u3k^fk);}nt=(allow==3u)?1u:3u;}
else if(b==28u){u32 v16m=0u;if(m16_13&1u)v16m|=1u<<fk;if(m16_13&2u)v16m|=1u<<(fk^1u);if(v16m&1u)allow|=3u;if(v16m&2u)allow|=12u;nt=(v16m==3u)?0u:1u;}
else if(b==29u){u32 v16m=0u;for(u32 a=0u;a<2u;a++)if((mw8>>a)&1u)for(u32 c=0u;c<2u;c++)if((mu1>>c)&1u)v16m|=1u<<(a^c^1u);
for(u32 a=0u;a<2u;a++)if((m15_10>>a)&1u)for(u32 c=0u;c<2u;c++)if((v16m>>c)&1u)allow|=1u<<(a|(c<<1u));
nt=(m15_10==3u&&v16m==3u)?0u:((m15_10==3u)?2u:((v16m==3u)?1u:3u));}
else if(b==31u){u32 v15m=0u,v16m=0u;
for(u32 a=0u;a<2u;a++)if((m15_10>>a)&1u)for(u32 w=0u;w<2u;w++)if((mw27>>w)&1u)v15m|=1u<<(w^a);
for(u32 a=0u;a<2u;a++)if((mw10>>a)&1u)for(u32 u=0u;u<2u;u++)if((mu0m>>u)&1u)v16m|=1u<<(a^u);
for(u32 a=0u;a<2u;a++)for(u32 c=0u;c<2u;c++)if(((v15m>>a)&1u)&&((v16m>>c)&1u))allow|=1u<<(a|(c<<1u));
nt=(v15m==3u&&v16m==3u)?0u:((v15m==3u)?2u:((v16m==3u)?1u:3u));}
if(nt==0u)r42_v5c_ring64x64_tick(&g_p1_rlo_q,&g_p1_rhi_q,&g_p1_hc_q,P1_SUB_CAP_Q);
else if(nt==1u)r42_v5c_ring64x64_tick(&g_p1_rlo_p15,&g_p1_rhi_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);
else if(nt==2u)r42_v5c_ring64x64_tick(&g_p1_rlo_p16,&g_p1_rhi_p16,&g_p1_hc_p16,P1_SUB_CAP_P16);
else r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);
g_p1_sub_allow_g+=(u64)v10_allow_g(b);if(g_p1_sub_allow_g>=P1_SUB_CAP_ALLOW_G){g_p1_dfs_go=0u;return;}
if(!allow)return;
r42s_step_ctx_t sc;u32 bm=v10_step_bok_disp(b,cs,el,rh,allow,&sc);
for(u32 k=0u;k<4u&&g_p1_dfs_go;k++)if((allow&bm)&(1u<<k)){
u32 v15=k&1u,v16=(k>>1u)&1u,nw15=(w15&~(1u<<b))|(v15<<b),nw16=(w16&~(1u<<b))|(v16<<b);
if(b==31u){
r42_v5c_ring64x64_tick(&g_p1_rlo_eq17_raw,&g_p1_rhi_eq17_raw,&g_p1_hc_eq17_raw,P1_SUB_CAP_EQ17_RAW);
u32 w15_10=((nw15>>25u)&1u)^1u^(u32)fk;
if((((nw15>>27u)&1u)^w15_10)!=((nw15>>31u)&1u))continue;
u32 u0v=((nw15>>24u)&1u)^1u,u1v=((nw15>>22u)&1u)^1u,w15_12=((nw15>>23u)&1u)^1u^(u32)fk;
if((w15_12^((nw15>>21u)&1u)^u1v^(u32)fk^1u)!=u0v)continue;
if((w15_12^(u32)fk)==0u){u32 gb=(((nw15>>17u)&1u)^w15_10)^u0v^(u32)u3k^(u32)fk;if(((nw15>>27u)&1u)!=gb)continue;}
u32 w16_0=((nw16>>21u)&1u)^1u^(u32)fk,w16_10=((nw16>>31u)&1u)^u0v,w16_16=(((nw16>>23u)^(nw16>>24u)^(nw16>>26u))&1u)^1u;
u32 f15m=(1u<<4u)|(1u<<5u)|(1u<<7u)|(1u<<8u)|(1u<<9u)|(1u<<10u)|(1u<<11u)|(1u<<12u)|(1u<<13u)|(1u<<14u)|(1u<<15u)|(1u<<16u);
u32 f15v=((u32)fk<<4u)|((u1v^1u)<<5u)|((u32)fk<<7u)|(((u32)fk^1u)<<8u)|((u32)fk<<9u)|(w15_10<<10u)|((u32)fk<<11u)|(w15_12<<12u)|(w15_12<<13u)|((u32)fk<<14u)|(((u32)fk^1u)<<15u)|((((nw15>>17u)&1u)^1u)<<16u);
u32 f16m=(1u<<0u)|(1u<<4u)|(1u<<6u)|(1u<<8u)|(1u<<10u)|(1u<<12u)|(1u<<13u)|(1u<<14u)|(1u<<16u);
u32 f16v=(w16_0<<0u)|((w16_0^(u32)u3k^(u32)fk)<<4u)|((((nw16>>23u)&1u)^(((nw15>>20u)&1u)^1u))<<6u)|((((nw16>>29u)&1u)^u1v^1u)<<8u)|(w16_10<<10u)|((w16_16^(u32)fk)<<12u)|((((nw16>>28u)&1u)^(u32)fk)<<13u)|((w16_10^(u32)fk^1u)<<14u)|(w16_16<<16u);
v10_bw_jump(cur_ly,cur_aid,cur_idx,nw15,nw16,(u32)fk,(u32)u3k,(u32)shi,f15m,f15v,f16m,f16v);continue;}
u32 ncs=r42s_step_adv_db16(&sc,k);v10_tick_adv(0u,k,sc.b15,sc.b16);
g_p1_sub_mupd_g+=(u64)v10_mupd_g(b);if(g_p1_sub_mupd_g>=P1_SUB_CAP_MUPD_G){g_p1_dfs_go=0u;return;}
u32 nm1=m1,nm2=m2,nel=el,nrh=rh;
if(b==5u)nm1=(nm1&~0xCu)|((1u<<(v15^1u))<<2u);
else if(b==6u)nm1=(nm1&~0x30u)|((1u<<v16)<<4u);
else if(b==8u)nm1=(nm1&~0xC0u)|((1u<<v16)<<6u);
else if(b==10u)nm1=(nm1&~0xC300u)|((1u<<v16)<<8u)|((1u<<v15)<<14u);
else if(b==12u){nm1=(nm1&~0x3C00u)|((1u<<v15)<<10u)|((1u<<v16)<<12u);nm2=(nm2&~0x30000u)|((1u<<(v15^fk))<<16u);}
else if(b==13u){nm1=(nm1&~0xC00u)|((1u<<v15)<<10u);nm2=(nm2&~0xC0u)|((1u<<v16)<<6u);}
else if(b==14u){
nm1=(nm1&~0x300u)|((1u<<(v16^fk^1u))<<8u);
v10_dfs_step(arm_k,cur_ly,cur_aid,cur_idx,15u,ncs,nel,nrh,shi,fk,u3k,u3_fix,nm1,nm2,nw15,nw16,0u);
if(arm_k==0){r42_v5c_ring64x64_tick(&g_p1_rlo_b15_8w,&g_p1_rhi_b15_8w,&g_p1_hc_b15_8w,P1_SUB_CAP_B15_8W);
v10_dfs_step(2,cur_ly,cur_aid,cur_idx,15u,ncs,nel,nrh-0x8000u,3u,fk,u3k,u3_fix,nm1,nm2,nw15,nw16,0u);}
continue;}
else if(b==15u){
if(arm_k==2){
r42_v5c_ring64x64_tick(&g_p1_rlo_b16_w8_0,&g_p1_rhi_b16_w8_0,&g_p1_hc_b16_w8_0,P1_SUB_CAP_B16_W8_0);
r42_v5c_ring64x64_tick(&g_p1_rlo_b16_w8_1,&g_p1_rhi_b16_w8_1,&g_p1_hc_b16_w8_1,P1_SUB_CAP_B16_W8_1);
v10_dfs_step(2,cur_ly,cur_aid,cur_idx,16u,ncs,nel,nrh-0x027f0000u,3u,fk,u3k,u3_fix,nm1,nm2,nw15,nw16,0u);
v10_dfs_step(3,cur_ly,cur_aid,cur_idx,16u,ncs,nel,nrh-0x02800000u,4u,fk,u3k,u3_fix,nm1,nm2,nw15,nw16,0u);
continue;}
v10_dfs_step(arm_k,cur_ly,cur_aid,cur_idx,16u,ncs,nel,nrh,shi,fk,u3k,u3_fix,nm1,nm2,nw15,nw16,0u);
if(arm_k==0){r42_v5c_ring64x64_tick(&g_p1_rlo_b16_d4a,&g_p1_rhi_b16_d4a,&g_p1_hc_b16_d4a,P1_SUB_CAP_B16_D4A);
v10_dfs_step(0,cur_ly,cur_aid,cur_idx,16u,ncs,nel,r42s_b16_shift_rh(nrh,fk),1u,fk,u3k,u3_fix,nm1,nm2,nw15,nw16,0u);}
continue;}
else if(b==16u){nm1=(nm1&~0x3000u)|((1u<<(v16^fk))<<12u);nm2=(nm2&~0xFu)|((1u<<v15)<<0u)|((1u<<v16)<<2u);}
else if(b==17u){
nm2=(nm2&~0x30u)|((1u<<v15)<<4u);
if(u3_fix)v10_dfs_step(arm_k,cur_ly,cur_aid,cur_idx,18u,ncs,nel,nrh,shi,fk,u3k,1u,(nm1&~0xC0000u)|(1u<<(18u+u3k)),nm2,nw15,nw16,0u);
else for(u32 u3v=0u;u3v<2u;u3v++)if((mu3>>u3v)&1u)v10_dfs_step(arm_k,cur_ly,cur_aid,cur_idx,18u,ncs,nel,nrh,shi,fk,(u8)u3v,1u,(nm1&~0xC0000u)|(1u<<(18u+u3v)),nm2,nw15,nw16,0u);
continue;}
else if(b==18u){r42_v5c_ring64x64_tick(&g_p1_rlo_b19,&g_p1_rhi_b19,&g_p1_hc_b19,P1_SUB_CAP_B19);if(u3k){nel-=(1u<<19u);nrh-=(1u<<19u);}}
else if(b==20u){r42_v5c_ring64x64_tick(&g_p1_rlo_b20,&g_p1_rhi_b20,&g_p1_hc_b20,P1_SUB_CAP_B20);nm2=(nm2&~0x300u)|((1u<<v15)<<8u);if(!v15){nel-=(1u<<21u);nrh-=(1u<<21u);}}
else if(b==21u){nm1=(nm1&~3u)|(1u<<(v16^1u^fk));nm2=(nm2&~0xC00u)|((1u<<v15)<<10u);u32 nmu0=0u;for(u32 a=0u;a<2u;a++)if((m15_12>>a)&1u)for(u32 c=0u;c<2u;c++)if((mu1>>c)&1u)nmu0|=1u<<(a^v15^c^fk^1u);nm2=(nm2&~0xC0000u)|(nmu0<<18u);}
else if(b==22u){r42_v5c_ring64x64_tick(&g_p1_rlo_b23,&g_p1_rhi_b23,&g_p1_hc_b23,P1_SUB_CAP_B23);u32 u1v=v15^1u,nmu0=0u;for(u32 a=0u;a<2u;a++)if((m15_12>>a)&1u)for(u32 w=0u;w<2u;w++)if((mw21>>w)&1u)nmu0|=1u<<(a^w^u1v^fk^1u);nm2=(nm2&~0xC0000u)|(nmu0<<18u);nm1=(nm1&~0xCu)|((1u<<u1v)<<2u);if(u1v){nel-=(1u<<23u);nrh-=(1u<<23u);if(shi==3u||shi==4u)nrh+=(1u<<24u);}}
else if(b==23u){u32 w15_12=v15^1u^fk,nmu0=0u;nm1=(nm1&~0x0C00u)|((1u<<w15_12)<<10u);nm2=(nm2&~0x33000u)|((1u<<(w15_12^fk))<<16u)|((1u<<v16)<<12u);for(u32 w=0u;w<2u;w++)if((mw21>>w)&1u)for(u32 c=0u;c<2u;c++)if((mu1>>c)&1u)nmu0|=1u<<(w15_12^w^c^fk^1u);nm2=(nm2&~0xC0000u)|(nmu0<<18u);}
else if(b==24u){r42_v5c_ring64x64_tick(&g_p1_rlo_b24,&g_p1_rhi_b24,&g_p1_hc_b24,P1_SUB_CAP_B24);u32 u0v=v15^1u,np234=0u;for(u32 c=0u;c<2u;c++)if((mp234>>c)&1u)np234|=1u<<(c^v16);nm2=(nm2&~0xC3000u)|((1u<<u0v)<<18u)|(np234<<12u);if(u0v){nel-=(1u<<25u);nrh-=(1u<<25u);if(shi==3u||shi==4u)nrh+=(1u<<26u);}}
else if(b==25u)nm1=(nm1&~0xC000u)|((1u<<(v15^1u^fk))<<14u);
else if(b==27u){
nm2=(nm2&~0xC000u)|((1u<<v15)<<14u);
v10_dfs_step(arm_k,cur_ly,cur_aid,cur_idx,28u,ncs,nel,nrh,shi,fk,u3k,u3_fix,nm1,nm2,nw15,nw16,0u);
if(shi==1u){r42_v5c_ring64x64_tick(&g_p1_rlo_b28_d4b,&g_p1_rhi_b28_d4b,&g_p1_hc_b28_d4b,P1_SUB_CAP_B28_D4B);
v10_dfs_step(arm_k,cur_ly,cur_aid,cur_idx,28u,ncs,nel,nrh+0x10000000u,2u,fk,u3k,u3_fix,nm1,nm2,nw15,nw16,0u);}
continue;}
else if(b==28u)nm2=(nm2&~0xC0u)|((1u<<(v16^fk))<<6u);
else if(b==29u){u32 nw8=0u;for(u32 c=0u;c<2u;c++)if((mu1>>c)&1u)nw8|=1u<<(v16^c^1u);nm1=(nm1&~0xC0u)|(nw8<<6u);}
v10_dfs_step(arm_k,cur_ly,cur_aid,cur_idx,b+1u,ncs,nel,nrh,shi,fk,u3k,u3_fix,nm1,nm2,nw15,nw16,0u);}}
LOCAL_NOINLINE void v10_run_outer_u3m(u32 cs0){
u32 el0=g_p1_o.EL11_cR,rh0=g_p1_o.rhs15;g_p1_eq17_hit=0u;
v10_nd64_t*src=&g_v10_u3m.l0_a,*dst=&g_v10_u3m.l0_b;u32 n_src=1u;
v10_nd64_set(src,0u,(v10_nd_t){0u,0u,0u,0u,(u16)cs0,-1,0u,0u,0u,0u});
for(u32 b=0u;b<4u&&g_p1_dfs_go;b++){
u32 n_dst=0u;
for(u32 i=0u;i<n_src&&g_p1_dfs_go;i++){
v10_nd_t d=v10_nd64_get(src,i);
if(b==0u){if(g_p1_hc_q_b0>=P1_SUB_CAP_Q_B0){g_p1_dfs_go=0u;return;}g_p1_hc_q_b0++;}
else r42_v5c_ring64x64_tick(&g_p1_rlo_q,&g_p1_rhi_q,&g_p1_hc_q,P1_SUB_CAP_Q);
r42s_step_ctx_t sc;u32 bm=v10_step_bok_disp(b,(u32)d.cs,el0,rh0,0xFu,&sc);
for(u32 k=0u;k<4u&&g_p1_dfs_go;k++)if(bm&(1u<<k)){
u32 v15=k&1u,v16=(k>>1u)&1u,ncs=r42s_step_adv_db16(&sc,k);v10_tick_adv(b==0u?1u:0u,k,sc.b15,sc.b16);
if(n_dst<64u)v10_nd64_set(dst,n_dst++,(v10_nd_t){(d.el&~(1u<<b))|(v15<<b),(d.rh&~(1u<<b))|(v16<<b),(b==0u)?(1u<<v16):d.m1,0u,(u16)ncs,-1,0u,0u,0u,0u});}}
v10_nd64_t*tmp=src;src=dst;dst=tmp;n_src=n_dst;}
if(src!=&g_v10_u3m.l0_a){for(u32 i=0u;i<n_src;i++)v10_nd64_set(&g_v10_u3m.l0_a,i,v10_nd64_get(src,i));}
for(u32 aid=0u;aid<18u;aid++){v10_arm_t*A=v10_pick_arm(aid);v10_sl_zero(&A->sl);A->n_ed=0u;}
u32 b4f=0u;
for(u32 i=0u;i<n_src&&g_p1_dfs_go;i++){
v10_nd_t d=v10_nd64_get(&g_v10_u3m.l0_a,i);
r42_v5c_ring64x64_tick(&g_p1_rlo_q,&g_p1_rhi_q,&g_p1_hc_q,P1_SUB_CAP_Q);
r42s_step_ctx_t sc;u32 bm=v10_step_bok_disp(4u,(u32)d.cs,el0,rh0,0xFu,&sc);
for(u32 k=0u;k<4u&&g_p1_dfs_go;k++)if(bm&(1u<<k)){
u32 v15=k&1u,v16=(k>>1u)&1u,ncs=r42s_step_adv_db16(&sc,k);v10_tick_adv(0u,k,sc.b15,sc.b16);
u32 f=v15,dlf=f?(g_pp_d15_diff>>8u):0u;
u32 elf=(el0&0xFFu)|(((el0>>8u)-dlf)<<8u),rhf=(rh0&0xFFu)|(((rh0>>8u)-dlf)<<8u);
u32 mw0=d.m1&3u,nu3m=0u;if(mw0&1u)nu3m|=1u<<(v16^f);if(mw0&2u)nu3m|=1u<<(1u^v16^f);b4f|=(1u<<f);
v10_dfs_step(0,-1,0u,(int)i,5u,ncs,elf,rhf,0u,(u8)f,0u,0u,mw0|(1u<<(16u+f))|(nu3m<<18u),(3u<<18u),(d.el&~16u)|(v15<<4u),(d.rh&~16u)|(v16<<4u),0u);}}
if(b4f&1u)r42_v5c_ring64x64_tick(&g_p1_rlo_b4,&g_p1_rhi_b4,&g_p1_hc_b4,P1_SUB_CAP_B4);
if(b4f&2u){r42_v5c_ring64x64_tick(&g_p1_rlo_b4,&g_p1_rhi_b4,&g_p1_hc_b4,P1_SUB_CAP_B4);r42_v5c_ring64x64_tick(&g_p1_rlo_b4_f1,&g_p1_rhi_b4_f1,&g_p1_hc_b4_f1,P1_SUB_CAP_B4_F1);}
for(u32 ly=0u;ly<8u&&g_p1_dfs_go;ly++){
u32 na=(ly==5u)?4u:2u,b=v10_ck_bit(ly);int ak=(ly==6u)?2:((ly==7u)?3:0);
for(u32 ai=0u;ai<na&&g_p1_dfs_go;ai++){
u32 aid=(ly<5u)?((ly<<1u)+ai):((ly==5u)?(10u+ai):((ly==6u)?(14u+ai):(16u+ai)));
v10_arm_t*A=v10_pick_arm(aid);if(!A->n_ed)continue;v10_tick_moc(ly);
for(u32 bk=0u;bk<32u&&g_p1_dfs_go;bk++){
if(!v10_sl_pick(&A->sl,bk)->valid)continue;
v10_nd_t d=v10_nd_get(&A->nd,bk);
v10_dfs_step(ak,(int)ly,aid,(int)bk,b,(u32)d.cs,d.el,d.rh,d.shi,d.fk,0u,0u,d.m1,d.m2,0u,0u,1u);}}}}
ALWAYS_INLINE u64 r42_v10_core_score(void){
u64 tot=0ULL;
for(u32 i=0u;i<g_v7_nsib;i++){
r42_v7_sib_t*sb=(r42_v7_sib_t*)0;
switch(i){
case 0u:sb=&g_v7_sib[0];break;
case 1u:sb=&g_v7_sib[1];break;
case 2u:sb=&g_v7_sib[2];break;
case 3u:sb=&g_v7_sib[3];break;
case 4u:sb=&g_v7_sib[4];break;
case 5u:sb=&g_v7_sib[5];break;
case 6u:sb=&g_v7_sib[6];break;
case 7u:sb=&g_v7_sib[7];break;
case 8u:sb=&g_v7_sib[8];break;
case 9u:sb=&g_v7_sib[9];break;
case 10u:sb=&g_v7_sib[10];break;
case 11u:sb=&g_v7_sib[11];break;
case 12u:sb=&g_v7_sib[12];break;
case 13u:sb=&g_v7_sib[13];break;
case 14u:sb=&g_v7_sib[14];break;
case 15u:sb=&g_v7_sib[15];break;
case 16u:sb=&g_v7_sib[16];break;
case 17u:sb=&g_v7_sib[17];break;
case 18u:sb=&g_v7_sib[18];break;
case 19u:sb=&g_v7_sib[19];break;
case 20u:sb=&g_v7_sib[20];break;
case 21u:sb=&g_v7_sib[21];break;
case 22u:sb=&g_v7_sib[22];break;
case 23u:sb=&g_v7_sib[23];break;
default:sb=&g_v7_sib[0];break;}
u32 sh=sb->SH,d7=sb->D7,b01=sb->B01,si=0u;
u64 c7=4294967296ULL;
if(sh!=0u){
if(d7==4u||d7==0xFFFFFFFCu){u32 fam=(b01>>4u)&1u;si=(sh==(fam?0x07ff0000u:0x08010000u))?1u:2u;c7=536870912ULL;}
else{si=((sh&(1u<<15u))==0u)?3u:4u;c7=68222976ULL;}}
u64 c6=(u64)g_pp_f6_cnt[b01*R42_NSH+si];
u64 p67_q=(c6*c7)>>13u;
tot+=p67_q*(u64)v10_ci_wt_q20(sb->CI);}
return tot;}
#define P1_SUB_STOP() (!g_p1_dfs_go||g_p1_hc_eq17>=P1_SUB_CAP_EQ17||g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){
g_p1_dfs_go=1u;g_p1_sub_allow_g=0ULL;g_p1_sub_mupd_g=0ULL;g_p1_hc_q_b0=0u;
g_p1_rlo_q=g_p1_rlo_p15=g_p1_rlo_p16=g_p1_rlo_ex1=g_p1_rlo_b4=g_p1_rlo_b4_f1=g_p1_rlo_b15_8w=g_p1_rlo_b16_d4a=g_p1_rlo_b16_w8_0=g_p1_rlo_b16_w8_1=g_p1_rlo_b19=g_p1_rlo_b20=g_p1_rlo_b23=g_p1_rlo_b24=g_p1_rlo_b28_d4b=g_p1_rlo_s2=g_p1_rlo_s3=g_p1_rlo_s4=1ULL;
g_p1_rhi_q=g_p1_rhi_p15=g_p1_rhi_p16=g_p1_rhi_ex1=g_p1_rhi_b4=g_p1_rhi_b4_f1=g_p1_rhi_b15_8w=g_p1_rhi_b16_d4a=g_p1_rhi_b16_w8_0=g_p1_rhi_b16_w8_1=g_p1_rhi_b19=g_p1_rhi_b20=g_p1_rhi_b23=g_p1_rhi_b24=g_p1_rhi_b28_d4b=g_p1_rhi_s2=g_p1_rhi_s3=g_p1_rhi_s4=1ULL;
g_p1_hc_q=g_p1_hc_p15=g_p1_hc_p16=g_p1_hc_ex1=g_p1_hc_b4=g_p1_hc_b4_f1=g_p1_hc_b15_8w=g_p1_hc_b16_d4a=g_p1_hc_b16_w8_0=g_p1_hc_b16_w8_1=g_p1_hc_b19=g_p1_hc_b20=g_p1_hc_b23=g_p1_hc_b24=g_p1_hc_b28_d4b=g_p1_hc_s2=g_p1_hc_s3=g_p1_hc_s4=0u;
g_p1_hc_eq17=0ULL;
g_p1_rlo_adv_base=g_p1_rlo_adv_d15=g_p1_rlo_adv_d16=g_p1_rlo_adv_d1516=g_p1_rlo_adv0_base=g_p1_rlo_adv0_d15=g_p1_rlo_adv0_d16=g_p1_rlo_adv0_d1516=1ULL;
g_p1_rhi_adv_base=g_p1_rhi_adv_d15=g_p1_rhi_adv_d16=g_p1_rhi_adv_d1516=g_p1_rhi_adv0_base=g_p1_rhi_adv0_d15=g_p1_rhi_adv0_d16=g_p1_rhi_adv0_d1516=1ULL;
g_p1_hc_adv_base=g_p1_hc_adv_d15=g_p1_hc_adv_d16=g_p1_hc_adv_d1516=g_p1_hc_adv0_base=g_p1_hc_adv0_d15=g_p1_hc_adv0_d16=g_p1_hc_adv0_d1516=0u;
g_p1_rlo_bw_e=g_p1_rlo_bw_or=g_p1_rlo_eq17_raw=g_p1_rlo_d3_b0_pair=g_p1_rlo_d3_b0_m0=g_p1_rlo_d3_b0_m1=g_p1_rlo_d3_b2_pair=g_p1_rlo_d3_b2_m0=g_p1_rlo_d3_b2_m1=g_p1_rlo_d3_cu=g_p1_rlo_d3_fu=1ULL;
g_p1_rhi_bw_e=g_p1_rhi_bw_or=g_p1_rhi_eq17_raw=g_p1_rhi_d3_b0_pair=g_p1_rhi_d3_b0_m0=g_p1_rhi_d3_b0_m1=g_p1_rhi_d3_b2_pair=g_p1_rhi_d3_b2_m0=g_p1_rhi_d3_b2_m1=g_p1_rhi_d3_cu=g_p1_rhi_d3_fu=1ULL;
g_p1_hc_bw_e=g_p1_hc_bw_or=g_p1_hc_eq17_raw=g_p1_hc_d3_b0_pair=g_p1_hc_d3_b0_m0=g_p1_hc_d3_b0_m1=g_p1_hc_d3_b2_pair=g_p1_hc_d3_b2_m0=g_p1_hc_d3_b2_m1=g_p1_hc_d3_cu=g_p1_hc_d3_fu=0u;
g_p1_rlo_mh0=g_p1_rlo_mi0=g_p1_rlo_mo0=g_p1_rlo_moc0=g_p1_rlo_mh1=g_p1_rlo_mi1=g_p1_rlo_mo1=g_p1_rlo_moc1=g_p1_rlo_mh2=g_p1_rlo_mi2=g_p1_rlo_mo2=g_p1_rlo_moc2=g_p1_rlo_mh3=g_p1_rlo_mi3=g_p1_rlo_mo3=g_p1_rlo_moc3=1ULL;
g_p1_rhi_mh0=g_p1_rhi_mi0=g_p1_rhi_mo0=g_p1_rhi_moc0=g_p1_rhi_mh1=g_p1_rhi_mi1=g_p1_rhi_mo1=g_p1_rhi_moc1=g_p1_rhi_mh2=g_p1_rhi_mi2=g_p1_rhi_mo2=g_p1_rhi_moc2=g_p1_rhi_mh3=g_p1_rhi_mi3=g_p1_rhi_mo3=g_p1_rhi_moc3=1ULL;
g_p1_hc_mh0=g_p1_hc_mi0=g_p1_hc_mo0=g_p1_hc_moc0=g_p1_hc_mh1=g_p1_hc_mi1=g_p1_hc_mo1=g_p1_hc_moc1=g_p1_hc_mh2=g_p1_hc_mi2=g_p1_hc_mo2=g_p1_hc_moc2=g_p1_hc_mh3=g_p1_hc_mi3=g_p1_hc_mo3=g_p1_hc_moc3=0u;
g_p1_rlo_mh4=g_p1_rlo_mi4=g_p1_rlo_mo4=g_p1_rlo_moc4=g_p1_rlo_mh5=g_p1_rlo_mi5=g_p1_rlo_mo5=g_p1_rlo_moc5=g_p1_rlo_mh6=g_p1_rlo_mi6=g_p1_rlo_mo6=g_p1_rlo_moc6=g_p1_rlo_mh7=g_p1_rlo_mi7=g_p1_rlo_mo7=g_p1_rlo_moc7=1ULL;
g_p1_rhi_mh4=g_p1_rhi_mi4=g_p1_rhi_mo4=g_p1_rhi_moc4=g_p1_rhi_mh5=g_p1_rhi_mi5=g_p1_rhi_mo5=g_p1_rhi_moc5=g_p1_rhi_mh6=g_p1_rhi_mi6=g_p1_rhi_mo6=g_p1_rhi_moc6=g_p1_rhi_mh7=g_p1_rhi_mi7=g_p1_rhi_mo7=g_p1_rhi_moc7=1ULL;
g_p1_hc_mh4=g_p1_hc_mi4=g_p1_hc_mo4=g_p1_hc_moc4=g_p1_hc_mh5=g_p1_hc_mi5=g_p1_hc_mo5=g_p1_hc_moc5=g_p1_hc_mh6=g_p1_hc_mi6=g_p1_hc_mo6=g_p1_hc_moc6=g_p1_hc_mh7=g_p1_hc_mi7=g_p1_hc_mo7=g_p1_hc_moc7=0u;
turboshake128_block_1344();
r42_krey64f_init(&g_v10_krey,(u32)g_ts_0,(u32)(g_ts_0>>32u),(u32)g_ts_1,(u32)(g_ts_1>>32u),(u32)g_ts_2,(u32)(g_ts_2>>32u),(u32)g_ts_3,(u32)(g_ts_3>>32u));
for(u64 _oi=0ULL;_oi<(P1_SUB_BLKS*10ULL)/4ULL;_oi++){
if(P1_SUB_STOP())break;
r42_u64 _r0,_r1;r42_krey64f_draw_120(&g_v10_krey,&_r0,&_r1);
r42_unpack_120_cfg4_p0(_r0,_r1,&g_in_A17,&g_in_db,&g_in_gb,&g_in_hb,&g_in_ER15,&g_in_AL15);
r42_dc1_c2w_hoist_t _h;bool_eval_outer_r42_c2w_hoist(g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15,&_h);
g_p1_o=_h.o;g_v10_st=_h.s;g_p1_b01=0u;v10_run_outer_u3m(P1_CS_INIT_V3);
if(P1_SUB_STOP())break;
bool_eval_outer_r42_c2w_step(&_h,1u,0u,&g_p1_o,&g_v10_st);g_p1_b01=0u;v10_run_outer_u3m(P1_CS_INIT_V3);
if(P1_SUB_STOP())break;
bool_eval_outer_r42_c2w_step(&_h,0u,1u,&g_p1_o,&g_v10_st);g_p1_b01=0u;v10_run_outer_u3m(P1_CS_INIT_V3);
if(P1_SUB_STOP())break;
bool_eval_outer_r42_c2w_step(&_h,1u,1u,&g_p1_o,&g_v10_st);g_p1_b01=0u;v10_run_outer_u3m(P1_CS_INIT_V3);}}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){
g_p1_n_f14=0ULL;g_p1_win_done=0u;g_ncores=0u;g_v7_nsib=0u;g_v7_has_d7_0=0u;g_v9_win_ci=0xFFFFFFFFu;
g_win_rch_hi=0ULL;g_win_rch_lo=0ULL;g_win_n_eq13_try_hi=0ULL;g_win_n_eq13_try_lo=0ULL;g_win_n_eq13=0ULL;g_win_f13_it_hi=0ULL;g_win_f13_it_lo=0ULL;g_win_f13_vis_hi=0ULL;g_win_f13_vis_lo=0ULL;g_win_f12_it=0ULL;g_win_f12_vis=0ULL;g_win_n_eq12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r8=0ULL;g_win_n_f7=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){if(g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)break;phase1_run_subwindow();}
return g_p1_win_done;}
LOCAL_NOINLINE void v10_copy_sib(r42_v7_sib_t*d,const r42_v7_sib_t*s){
d->C7B=s->C7B;d->C6B=s->C6B;d->CGIV=s->CGIV;d->M54X=s->M54X;d->CH54B=s->CH54B;d->CH54X=s->CH54X;
d->S6_0=s->S6_0;d->S6_1=s->S6_1;d->S6_2=s->S6_2;d->S6_3=s->S6_3;d->S6_4=s->S6_4;d->S6_5=s->S6_5;d->S6_6=s->S6_6;d->S6_7=s->S6_7;
d->WL_6=s->WL_6;d->WL_7=s->WL_7;d->WL_8=s->WL_8;d->WL_9=s->WL_9;d->WL_10=s->WL_10;d->WL_11=s->WL_11;d->WL_12=s->WL_12;d->WL_13=s->WL_13;d->WL_14=s->WL_14;d->WL_15=s->WL_15;d->W16=s->W16;
d->WR_8=s->WR_8;d->WR_9=s->WR_9;d->WR_10=s->WR_10;
d->L17_0=s->L17_0;d->L17_1=s->L17_1;d->L17_2=s->L17_2;d->L17_3=s->L17_3;d->L17_4=s->L17_4;d->L17_5=s->L17_5;d->L17_6=s->L17_6;d->L17_7=s->L17_7;
d->B01=s->B01;d->D13_ID=s->D13_ID;d->D7=s->D7;d->D6=s->D6;d->SH=s->SH;d->D12=s->D12;d->W17_REF=s->W17_REF;d->CI=s->CI;
d->F6_AM[0]=s->F6_AM[0];d->F6_AM[1]=s->F6_AM[1];d->F6_AM[2]=s->F6_AM[2];d->F6_AM[3]=s->F6_AM[3];
d->F6_AM[4]=s->F6_AM[4];d->F6_AM[5]=s->F6_AM[5];d->F6_AM[6]=s->F6_AM[6];d->F6_AM[7]=s->F6_AM[7];
d->F6_NA[0]=s->F6_NA[0];d->F6_NA[1]=s->F6_NA[1];d->F6_NA[2]=s->F6_NA[2];d->F6_NA[3]=s->F6_NA[3];
d->F6_AR[0]=s->F6_AR[0];d->F6_AR[1]=s->F6_AR[1];d->F6_AR[2]=s->F6_AR[2];d->F6_AR[3]=s->F6_AR[3];
d->F7_B2=s->F7_B2;d->F7_T16=s->F7_T16;d->F7_T27=s->F7_T27;d->F6_PAD=s->F6_PAD;}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
g_best_score=0ULL;g_best_nsib=0u;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
(void)phase1_run_window();
if(g_ncores>0u&&g_v7_nsib>0u){
u64 sc=r42_v10_core_score();
if(sc>g_best_score){g_best_score=sc;g_best_nsib=g_v7_nsib;v10_copy_sib(&g_best_sib.s0,&g_v7_sib[0]);v10_copy_sib(&g_best_sib.s1,&g_v7_sib[1]);v10_copy_sib(&g_best_sib.s2,&g_v7_sib[2]);v10_copy_sib(&g_best_sib.s3,&g_v7_sib[3]);v10_copy_sib(&g_best_sib.s4,&g_v7_sib[4]);v10_copy_sib(&g_best_sib.s5,&g_v7_sib[5]);v10_copy_sib(&g_best_sib.s6,&g_v7_sib[6]);v10_copy_sib(&g_best_sib.s7,&g_v7_sib[7]);v10_copy_sib(&g_best_sib.s8,&g_v7_sib[8]);v10_copy_sib(&g_best_sib.s9,&g_v7_sib[9]);v10_copy_sib(&g_best_sib.s10,&g_v7_sib[10]);v10_copy_sib(&g_best_sib.s11,&g_v7_sib[11]);v10_copy_sib(&g_best_sib.s12,&g_v7_sib[12]);v10_copy_sib(&g_best_sib.s13,&g_v7_sib[13]);v10_copy_sib(&g_best_sib.s14,&g_v7_sib[14]);v10_copy_sib(&g_best_sib.s15,&g_v7_sib[15]);v10_copy_sib(&g_best_sib.s16,&g_v7_sib[16]);v10_copy_sib(&g_best_sib.s17,&g_v7_sib[17]);v10_copy_sib(&g_best_sib.s18,&g_v7_sib[18]);v10_copy_sib(&g_best_sib.s19,&g_v7_sib[19]);v10_copy_sib(&g_best_sib.s20,&g_v7_sib[20]);v10_copy_sib(&g_best_sib.s21,&g_v7_sib[21]);v10_copy_sib(&g_best_sib.s22,&g_v7_sib[22]);v10_copy_sib(&g_best_sib.s23,&g_v7_sib[23]);}}
lo++;if(lo==0ULL)hi++;}
if(g_best_nsib>0u){v10_copy_sib(&g_v7_sib[0],&g_best_sib.s0);v10_copy_sib(&g_v7_sib[1],&g_best_sib.s1);v10_copy_sib(&g_v7_sib[2],&g_best_sib.s2);v10_copy_sib(&g_v7_sib[3],&g_best_sib.s3);v10_copy_sib(&g_v7_sib[4],&g_best_sib.s4);v10_copy_sib(&g_v7_sib[5],&g_best_sib.s5);v10_copy_sib(&g_v7_sib[6],&g_best_sib.s6);v10_copy_sib(&g_v7_sib[7],&g_best_sib.s7);v10_copy_sib(&g_v7_sib[8],&g_best_sib.s8);v10_copy_sib(&g_v7_sib[9],&g_best_sib.s9);v10_copy_sib(&g_v7_sib[10],&g_best_sib.s10);v10_copy_sib(&g_v7_sib[11],&g_best_sib.s11);v10_copy_sib(&g_v7_sib[12],&g_best_sib.s12);v10_copy_sib(&g_v7_sib[13],&g_best_sib.s13);v10_copy_sib(&g_v7_sib[14],&g_best_sib.s14);v10_copy_sib(&g_v7_sib[15],&g_best_sib.s15);v10_copy_sib(&g_v7_sib[16],&g_best_sib.s16);v10_copy_sib(&g_v7_sib[17],&g_best_sib.s17);v10_copy_sib(&g_v7_sib[18],&g_best_sib.s18);v10_copy_sib(&g_v7_sib[19],&g_best_sib.s19);v10_copy_sib(&g_v7_sib[20],&g_best_sib.s20);v10_copy_sib(&g_v7_sib[21],&g_best_sib.s21);v10_copy_sib(&g_v7_sib[22],&g_best_sib.s22);v10_copy_sib(&g_v7_sib[23],&g_best_sib.s23);g_v7_nsib=g_best_nsib;g_ncores=1u;return 1u;}
return 0u;}
LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y);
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
}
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
case 0u:sb=&g_v7_sib[0];break;
case 1u:sb=&g_v7_sib[1];break;
case 2u:sb=&g_v7_sib[2];break;
case 3u:sb=&g_v7_sib[3];break;
case 4u:sb=&g_v7_sib[4];break;
case 5u:sb=&g_v7_sib[5];break;
case 6u:sb=&g_v7_sib[6];break;
case 7u:sb=&g_v7_sib[7];break;
case 8u:sb=&g_v7_sib[8];break;
case 9u:sb=&g_v7_sib[9];break;
case 10u:sb=&g_v7_sib[10];break;
case 11u:sb=&g_v7_sib[11];break;
case 12u:sb=&g_v7_sib[12];break;
case 13u:sb=&g_v7_sib[13];break;
case 14u:sb=&g_v7_sib[14];break;
case 15u:sb=&g_v7_sib[15];break;
case 16u:sb=&g_v7_sib[16];break;
case 17u:sb=&g_v7_sib[17];break;
case 18u:sb=&g_v7_sib[18];break;
case 19u:sb=&g_v7_sib[19];break;
case 20u:sb=&g_v7_sib[20];break;
case 21u:sb=&g_v7_sib[21];break;
case 22u:sb=&g_v7_sib[22];break;
case 23u:sb=&g_v7_sib[23];break;
default:sb=&g_v7_sib[0];break;}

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
ALWAYS_INLINE u32 r42_v7_t8_post_f6(blk16_t b0,u32 w15,u32 i,u32 a3,u32 h7_i,u32 hd7_i,u32 hsh_i){
if(g_macro_n_f67>=R42_CAP_F67_MACRO)return 0u;
g_macro_n_f67++;
if(hd7_i!=0u){u32 w7=h7_i-a3;if((hd7_i==4u&&(w7&4u)!=0u)||(hd7_i==0xFFFFFFFCu&&(w7&4u)!=4u)||ds0_add(w7,hd7_i)!=hsh_i)return 0u;}
if(g_v7_nsib>1u&&i!=g_v7_cur_sib){r42_v7_load_sib(i);g_v7_cur_sib=i;}
b0.w[15]=w15;
state8_t iv={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
state8_t cv1=compress42_reg(iv,b0);
return confirm_candidate_r42(b0,cv1);}
typedef struct{u32 g,m,b,x,k,d,e,f,sh,a0,a1,a2,a3,a4,a5,a6,a7;u8 n0,n1,n2,n3,r0,r1,r2,r3;}r42_v8b_hs_t;
static r42_v8b_hs_t g_h0,g_h1,g_h2,g_h3,g_h4,g_h5,g_h6,g_h7,g_h8,g_h9,g_h10,g_h11,g_h12,g_h13,g_h14,g_h15,g_h16,g_h17,g_h18,g_h19,g_h20,g_h21,g_h22,g_h23;
#define _TK(nm,cp) r42_v7_ring64x64_u64_tick(&g_p2_rlo_##nm,&g_p2_rhi_##nm,&g_p2_hc_##nm,(cp))
#define _S0(i) if((i##u)<g_v7_nsib){r42_v7_w6_step(a3,in->a,g_h##i.g,g_h##i.m,g_h##i.b,g_h##i.x,g_h##i.k,0u,5u,&c##i,&v##i,&w##i);if(r42_v7_check_aff_inc_s(g_h##i.n0,g_h##i.r0,g_h##i.a0,g_h##i.a1,w##i))act|=(1u<<(i##u));}
#define _SM(i,si,sr,lo,hi,cp,j0,j1) if((act>>(i##u))&1u){_TK(w6s_##sr,(cp));if(g_p2_hc_w6s_##sr>=(cp))return 0u;r42_v7_w6_step(a3,in->a,g_h##i.g,g_h##i.m,g_h##i.b,g_h##i.x,g_h##i.k,(lo),(hi),&c##i,&v##i,&w##i);if(r42_v7_check_aff_inc_s(g_h##i.n##si,g_h##i.r##si,g_h##i.a##j0,g_h##i.a##j1,w##i))nact|=(1u<<(i##u));}
#define _S4(i) if((act>>(i##u))&1u){_TK(w6s_3,P2_CAP_W6S4);if(g_p2_hc_w6s_3>=P2_CAP_W6S4)return 0u;r42_v7_w6_step(a3,in->a,g_h##i.g,g_h##i.m,g_h##i.b,g_h##i.x,g_h##i.k,20u,32u,&c##i,&v##i,&w##i);if(s0(w##i+g_h##i.d)==(s0(w##i)+R42_NEG_DW14)){if(r42_v7_t8_post_f6(b0,in->w15,i##u,a3,g_h##i.e,g_h##i.f,g_h##i.sh))return 1u;}}
LOCAL_NOINLINE u32 r42_v8b_eval_lane_dc8(blk16_t b0,const dc7w14_out_t*in){
u32 s1w=s1(in->w39),s0w=s0(in->w26),S1e=S1(in->e),S0a=S0(in->a),ch=CH(in->e,in->f,in->g),mj=in->b^((in->a^in->b)&in->xp);
u32 ac=0u,a3=0u,act=0u;
u32 c0=0u,v0=2u,w0=0u;u32 c1=0u,v1=2u,w1=0u;u32 c2=0u,v2=2u,w2=0u;u32 c3=0u,v3=2u,w3=0u;u32 c4=0u,v4=2u,w4=0u;u32 c5=0u,v5=2u,w5=0u;u32 c6=0u,v6=2u,w6=0u;u32 c7=0u,v7=2u,w7=0u;u32 c8=0u,v8=2u,w8=0u;u32 c9=0u,v9=2u,w9=0u;u32 c10=0u,v10=2u,w10=0u;u32 c11=0u,v11=2u,w11=0u;u32 c12=0u,v12=2u,w12=0u;u32 c13=0u,v13=2u,w13=0u;u32 c14=0u,v14=2u,w14=0u;u32 c15=0u,v15=2u,w15=0u;u32 c16=0u,v16=2u,w16=0u;u32 c17=0u,v17=2u,w17=0u;u32 c18=0u,v18=2u,w18=0u;u32 c19=0u,v19=2u,w19=0u;u32 c20=0u,v20=2u,w20=0u;u32 c21=0u,v21=2u,w21=0u;u32 c22=0u,v22=2u,w22=0u;u32 c23=0u,v23=2u,w23=0u;
r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,0u,5u,&ac,&a3);
_S0(0);_S0(1);_S0(2);_S0(3);_S0(4);_S0(5);_S0(6);_S0(7);_S0(8);_S0(9);_S0(10);_S0(11);_S0(12);_S0(13);_S0(14);_S0(15);_S0(16);_S0(17);_S0(18);_S0(19);_S0(20);_S0(21);_S0(22);_S0(23);
if(act){_TK(a3s_0,P2_CAP_A3S1);if(g_p2_hc_a3s_0>=P2_CAP_A3S1)return 0u;r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,5u,10u,&ac,&a3);u32 nact=0u;_SM(0,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(1,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(2,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(3,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(4,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(5,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(6,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(7,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(8,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(9,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(10,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(11,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(12,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(13,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(14,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(15,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(16,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(17,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(18,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(19,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(20,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(21,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(22,1,0,5u,10u,P2_CAP_W6S1,2,3);_SM(23,1,0,5u,10u,P2_CAP_W6S1,2,3);act=nact;}
if(act){_TK(a3s_1,P2_CAP_A3S2);if(g_p2_hc_a3s_1>=P2_CAP_A3S2)return 0u;r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,10u,15u,&ac,&a3);u32 nact=0u;_SM(0,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(1,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(2,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(3,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(4,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(5,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(6,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(7,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(8,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(9,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(10,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(11,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(12,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(13,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(14,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(15,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(16,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(17,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(18,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(19,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(20,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(21,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(22,2,1,10u,15u,P2_CAP_W6S2,4,5);_SM(23,2,1,10u,15u,P2_CAP_W6S2,4,5);act=nact;}
if(act){_TK(a3s_2,P2_CAP_A3S3);if(g_p2_hc_a3s_2>=P2_CAP_A3S3)return 0u;r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,15u,20u,&ac,&a3);u32 nact=0u;_SM(0,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(1,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(2,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(3,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(4,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(5,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(6,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(7,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(8,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(9,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(10,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(11,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(12,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(13,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(14,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(15,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(16,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(17,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(18,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(19,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(20,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(21,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(22,3,2,15u,20u,P2_CAP_W6S3,6,7);_SM(23,3,2,15u,20u,P2_CAP_W6S3,6,7);act=nact;}
if(act){_TK(a3s_3,P2_CAP_A3S4);if(g_p2_hc_a3s_3>=P2_CAP_A3S4)return 0u;r42_v7_a3_step(s1w,in->w34,s0w,in->w25,in->h,S1e,ch,S0a,mj,20u,32u,&ac,&a3);_S4(0);_S4(1);_S4(2);_S4(3);_S4(4);_S4(5);_S4(6);_S4(7);_S4(8);_S4(9);_S4(10);_S4(11);_S4(12);_S4(13);_S4(14);_S4(15);_S4(16);_S4(17);_S4(18);_S4(19);_S4(20);_S4(21);_S4(22);_S4(23);}
return 0u;}
#undef _S4
#undef _SM
#undef _S0
#undef _TK
LOCAL_NOINLINE u32 run_window_r42(void){
u32 _c0=g_p2_b0_c0+1u,_cy0=(u32)(_c0==0u),_c1=g_p2_b0_c1+_cy0,_cy1=_cy0&(u32)(_c1==0u),_c2=g_p2_b0_c2+_cy1;
g_p2_b0_c0=_c0;g_p2_b0_c1=_c1;g_p2_b0_c2=_c2;
#define _LD_H(I) {const r42_v7_sib_t*p=((I##u<g_v7_nsib)?&g_v7_sib[I]:&g_v7_sib[0]);g_h##I.g=p->CGIV;g_h##I.m=p->M54X;g_h##I.b=~p->CH54B;g_h##I.x=p->CH54X;g_h##I.k=p->C6B;g_h##I.d=p->D6;g_h##I.e=p->C7B;g_h##I.f=p->D7;g_h##I.sh=p->SH;g_h##I.a0=p->F6_AM[0];g_h##I.a1=p->F6_AM[1];g_h##I.a2=p->F6_AM[2];g_h##I.a3=p->F6_AM[3];g_h##I.a4=p->F6_AM[4];g_h##I.a5=p->F6_AM[5];g_h##I.a6=p->F6_AM[6];g_h##I.a7=p->F6_AM[7];g_h##I.n0=p->F6_NA[0];g_h##I.n1=p->F6_NA[1];g_h##I.n2=p->F6_NA[2];g_h##I.n3=p->F6_NA[3];g_h##I.r0=p->F6_AR[0];g_h##I.r1=p->F6_AR[1];g_h##I.r2=p->F6_AR[2];g_h##I.r3=p->F6_AR[3];}
_LD_H(0)_LD_H(1)_LD_H(2)_LD_H(3)_LD_H(4)_LD_H(5)_LD_H(6)_LD_H(7)_LD_H(8)_LD_H(9)_LD_H(10)_LD_H(11)_LD_H(12)_LD_H(13)_LD_H(14)_LD_H(15)_LD_H(16)_LD_H(17)_LD_H(18)_LD_H(19)_LD_H(20)_LD_H(21)_LD_H(22)_LD_H(23)
#undef _LD_H
for(u32 wi=0u;wi<R42_W14_ITERS&&g_macro_n_f67<R42_CAP_F67_MACRO;wi++){
u32 f14=g_p2_b0_c3+wi;if(f14==0u)f14=0x42696942u;
u32 bw[16];
dc7v3_z16w14_init_b0(_c0,_c1,_c2,f14,&bw[0],&bw[1],&bw[2],&bw[3],&bw[4],&bw[5],&bw[6],&bw[7],&bw[8],&bw[9],&bw[10],&bw[11],&bw[12],&bw[13],&bw[14],&bw[15]);
blk16_t b0;b0.w[0]=bw[0];b0.w[1]=bw[1];b0.w[2]=bw[2];b0.w[3]=bw[3];b0.w[4]=bw[4];b0.w[5]=bw[5];b0.w[6]=bw[6];b0.w[7]=bw[7];b0.w[8]=bw[8];b0.w[9]=bw[9];b0.w[10]=bw[10];b0.w[11]=bw[11];b0.w[12]=bw[12];b0.w[13]=bw[13];b0.w[14]=bw[14];b0.w[15]=0u;
dc7w14_bh_t bh;dc7v3_z16w14_make_bh(bw,&bh);
dc7w14_sh_t sh;dc7w14_gray_t gs;dc7w14_out_t _dc7_out;
for(u32 bi=0u;bi<R42_DC7_LOOP_ITERS;bi++){
u32 base_hi=(bi>>5u)&0x1Fu;
dc7v3_z16w14_gray32_update(&bh,base_hi,bi&31u,&sh,&gs);
DC7V3_Z16W14_EVAL_64LANES(&bh,&sh,_dc7_out,{if(r42_v8b_eval_lane_dc8(b0,&_dc7_out))return 1u;});}}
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

_Static_assert(R42_MAX_CORES == 1u && R42_NSH == 5u && R42_TSH_LEN == 160u && R42_V7_CUT3_M == 24u && R42_V7_CFG == 4u && R42_V7_MODE1_K == 48u, "locked v10 FX-KBW C0+8w rk8 K=48 M=24 dc7_w14 zero-rt-idx");
_Static_assert(sizeof(g_arena.p12) <= sizeof(g_arena.p0), "u3m + r13/r11/r10 fit inside g_arena.p0");
```
