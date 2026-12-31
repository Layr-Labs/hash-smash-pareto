# BLAKE3 `r=3` `REF_c2` `v10.9_opt` Self-Contained AST-Counted Collision Attack (`k=231`, `u=25`, `mem_log2=21`)

- **Status:** Submission-ready (`submission_state="ready"`). Profile `M20_LC_PROFILE=12` (`52` banks `ab=6..13` + `15` `ab=2` + `1` `ab=3` cache banks; **zero `ab=14/15`**). Mask `k231_m21_p12` (`PM0=0xfff00000, PM2=0xffffffe0`), `max_c=2000000`, caps provenance: Stage-A 9/32 -> ceil(1.40*max) -> disjoint Stage-B 19/48 (CP99.9=0.194282).
- **Target:** `blake3-r3-prefix-v1` (ordinary collision, standard IV, rounds `0..2`, 2-block `128`B, `flags=1 -> flags=10`, full `256`-bit root digest; twin `1`, `ka=0x1dd0, kb=0x2210, rx=0x2230`, tag `(0x5d426903, 0x69420003)`, `cv[5]=0x99a9704a`).
- **Online execution:** `1` startup `independent_uniform_random256()` outside all loops; `B3_MAX_B0=408111076612662887`, `T=94079965`, `S=1`, `p_sat_lcb=0.194282`, `p_target=0.42`, IID Chernoff `2^-6719.2`. Appendix A (`260604 B`, SHA-256 `872d1251193038b9bad44cb17d3aba362ee608161ab23f0adb59c165257193c5`): `n_funcs=392`, `var_shifts=0`, `runtime_mul_div=0`, `fp_nodes=0`, `rng_calls=1`.
- **Offline preprocessing (Appendix B `preproc_refc2_v10_9.c`, `11034 B`, SHA-256 `c53a1825bfe85c003fad92e586eeed0a7367ab87581577d540387171bf54414f`):** `preprocessing_log2=59`, total `10066276153009463881081` g (`log2=58.782`). Zero hardcoded `PP_CAP_B_*` constants; uniform `PP_INIT_CAP=200000000000`, `cap_mult=1.40`.
- **Advice (`nonuniform_advice_log2_bytes=9`):** `362 B` (32 `B3_CAP_*` uint64: 28 active non-zero + 4 zero `ab14/15`, `max_c`, `S`, `PM0..7`, `REF_c2` spec constants, derived `T/B0/PIN`, `12 B` `C_PIN_R0CG1` constants).
- **Score:** `absolute_gate_work_bound = 19632855986507892593894817`, `time_log2 = 69.711711884002`, `memory_log2_bytes = 21`, `normalized_time_memory_log2 = 70.711711884002`, `target_compressions = 408115474941417201`.

## 1. ELF 32-Byte Symbol Alignment Proof (`readelf -s` / `.bss sh_addralign = 32`)
All `52` bank arrays (`ab=6..13`), `15` `ab=2` cache arrays, `1` `ab=3` cache array (`68/68` Appendix A), and `5/5` Appendix B arrays satisfy `st_value % 32 == 0`, `sizeof % 32 == 0`, `sizeof <= 32 << ab`. Zero `ab=14/15`.
|Array|ab|Elem|ELF Off|Bytes|<=2^ab*32|
|---|---:|---|---:|---:|---:|
|`g_wc_act4`|`2`|`uint32_t`|`0x000960`|`128`|`128`|
|`g_wc_as4`|`2`|`uint32_t`|`0x0007e0`|`128`|`128`|
|`g_wc_fa_2`|`2`|`uint32_t`|`0x000b60`|`64`|`128`|
|`g_wc_hpo4`|`2`|`uint32_t`|`0x0008a0`|`128`|`128`|
|`g_wc_lv4`|`2`|`uint32_t`|`0x000d60`|`128`|`128`|
|`g_wc_lwb`|`2`|`uint32_t`|`0x000fa0`|`128`|`128`|
|`g_wc_lwh`|`2`|`uint32_t`|`0x001060`|`128`|`128`|
|`g_wc_lwn`|`2`|`uint32_t`|`0x000ee0`|`128`|`128`|
|`g_wc_rlo`|`2`|`uint32_t`|`0x000e20`|`128`|`128`|
|`g_wc_vg4`|`2`|`uint32_t`|`0x000ca0`|`128`|`128`|
|`g_wc_vh2`|`2`|`uint32_t`|`0x000c20`|`64`|`128`|
|`g_wc_vn4`|`2`|`uint32_t`|`0x0004a0`|`128`|`128`|
|`g_wc_vp4`|`2`|`uint32_t`|`0x000560`|`128`|`128`|
|`g_wc_vs4`|`2`|`uint32_t`|`0x0003e0`|`128`|`128`|
|`g_wc_x2_2`|`2`|`uint32_t`|`0x000bc0`|`64`|`128`|
|`g_wc_hp32`|`3`|`uint32_t`|`0x000a40`|`256`|`256`|
|`g_best_phase`|`6`|`uint32_t`|`0x1548c0`|`1440`|`2048`|
|`g_best_valid`|`6`|`uint32_t`|`0x154320`|`1440`|`2048`|
|`g_elim_flag`|`6`|`uint32_t`|`0x153240`|`1440`|`2048`|
|`g_ga2_ovf`|`6`|`uint32_t`|`0x09c7c0`|`2048`|`2048`|
|`g_gx2_ovf`|`6`|`uint32_t`|`0x09dfc0`|`2048`|`2048`|
|`g_in_heap`|`6`|`uint32_t`|`0x07a1a0`|`1440`|`2048`|
|`g_min_poison`|`6`|`uint32_t`|`0x0790c0`|`1440`|`2048`|
|`g_min_rem`|`6`|`uint32_t`|`0x078b20`|`1440`|`2048`|
|`g_msg_cv_lit`|`6`|`uint16_t`|`0x152a40`|`2048`|`2048`|
|`g_phase`|`6`|`uint32_t`|`0x154e60`|`1440`|`2048`|
|`g_seen`|`6`|`uint32_t`|`0x155400`|`1440`|`2048`|
|`g_target_phase`|`6`|`uint32_t`|`0x153d80`|`1440`|`2048`|
|`g_target_valid`|`6`|`uint32_t`|`0x1537e0`|`1440`|`2048`|
|`g_analyzed`|`7`|`uint16_t`|`0x14e3c0`|`4096`|`4096`|
|`g_anl_stamp`|`7`|`uint16_t`|`0x14d3c0`|`4096`|`4096`|
|`g_assign`|`7`|`uint32_t`|`0x151f00`|`2880`|`4096`|
|`g_bin_has`|`7`|`uint32_t`|`0x079660`|`2880`|`4096`|
|`g_ga2`|`7`|`uint32_t`|`0x09cfc0`|`4096`|`4096`|
|`g_lc3_wp`|`7`|`uint32_t`|`0x01ae20`|`4096`|`4096`|
|`g_lc4_wp`|`7`|`uint32_t`|`0x019e20`|`4096`|`4096`|
|`g_learnt_tmp`|`7`|`uint16_t`|`0x14f3c0`|`4096`|`4096`|
|`g_lw_has`|`7`|`uint32_t`|`0x001140`|`2880`|`4096`|
|`g_rkind`|`7`|`uint32_t`|`0x1503c0`|`2880`|`4096`|
|`g_trail_lim`|`7`|`uint16_t`|`0x150f00`|`4096`|`4096`|
|`g_gfa_ovf`|`8`|`uint32_t`|`0x0907c0`|`8192`|`8192`|
|`g_gx4`|`8`|`uint32_t`|`0x09a7c0`|`8192`|`8192`|
|`g_rsub5`|`8`|`uint32_t`|`0x07a740`|`8192`|`8192`|
|`g_level11`|`9`|`uint32_t`|`0x07c740`|`16384`|`16384`|
|`g_act`|`10`|`uint16_t`|`0x13c5c0`|`23040`|`32768`|
|`g_bin_next`|`10`|`uint16_t`|`0x0ec1c0`|`32768`|`32768`|
|`g_bin_other`|`10`|`uint16_t`|`0x0f41c0`|`32768`|`32768`|
|`g_gfa`|`10`|`uint32_t`|`0x0927c0`|`32768`|`32768`|
|`g_gx2`|`10`|`uint32_t`|`0x09e7c0`|`32768`|`32768`|
|`g_hpos`|`10`|`uint16_t`|`0x12b7c0`|`23040`|`32768`|
|`g_lc5_wp`|`10`|`uint16_t`|`0x001e20`|`32768`|`32768`|
|`g_lc_meta`|`10`|`uint8_t`|`0x1129c0`|`32768`|`32768`|
|`g_reason_lo`|`10`|`uint16_t`|`0x1479c0`|`23040`|`32768`|
|`g_trail`|`10`|`uint16_t`|`0x141fc0`|`23040`|`32768`|
|`g_vg_head`|`10`|`uint16_t`|`0x0a67c0`|`23040`|`32768`|
|`g_vmtf_next`|`10`|`uint16_t`|`0x1203c0`|`23040`|`32768`|
|`g_vmtf_prev`|`10`|`uint16_t`|`0x125dc0`|`23040`|`32768`|
|`g_vmtf_stamp`|`10`|`uint16_t`|`0x11a9c0`|`23040`|`32768`|
|`g_bin_head`|`11`|`uint16_t`|`0x1075c0`|`46080`|`65536`|
|`g_heap32`|`11`|`uint32_t`|`0x1311c0`|`46080`|`65536`|
|`g_lc3`|`11`|`uint32_t`|`0x06be20`|`52480`|`65536`|
|`g_lc4`|`11`|`uint32_t`|`0x05be20`|`65536`|`65536`|
|`g_lc5_off`|`11`|`uint32_t`|`0x009e20`|`65536`|`65536`|
|`g_lw_head`|`11`|`uint16_t`|`0x0fc1c0`|`46080`|`65536`|
|`g_vg_list14`|`11`|`uint32_t`|`0x080740`|`65536`|`65536`|
|`g_lw_blit`|`12`|`uint16_t`|`0x0ac1c0`|`131072`|`131072`|
|`g_lw_next`|`12`|`uint16_t`|`0x0cc1c0`|`131072`|`131072`|
|`g_lc5p`|`13`|`uint16_t`|`0x01be20`|`262144`|`262144`|

### 1.1 Explicit Aligned Subword Extract & Masked-RMW Derivation (`caps-v7`)
ALL banks `ab in {6..13}` (including `ab=13` `g_lc5p`, because `b_lc_rd`/`b_lc_wr` index `g_lc5p[i]` directly; `b_lc_rd`/`b_lc_wr` `else` branch bills `ab=11` `g_lc4` cleanly) are billed conservatively as subword banks: `mem_rd_ab{x}_w256 = rd_x + wr_x`, `mem_wr_ab{x}_w256 = wr_x`, plus `subword_rd` (`1*cmp32 + 256*sel1 = 893 g/rd`) and `subword_rmw` (`1*cmp32 + 32*eq8 + 32*and1 + 256*sel1 = 1,405 g/wr`). Multi-way caches `ab in {2,3}` (`g_wc_*`) are billed conservatively with `(rd+wr+evict)` in BOTH `mem_rd_ab{2,3}_w256` and `mem_wr_ab{2,3}_w256` (`evict2=wr_7+wr_9+wr_10+wr_11+wr_12`, `evict3=wr_11`, covering RMW reads, clean fills, dirty evictions, and flushes), while lane selects are priced directly in the AST. Dead `cv0_slide` is disabled (`V106B_CV0_SLIDE=0`, `cv_diff` checks `i=0..7`).

## 2. ELF Section Sizes (`<= 2,097,152 B` = `mem_log2=21` on 6/6 GCC & 4/4 Clang builds)
- **AppA `o2`:** `alloc=1536065`, `stk_ub=1680` (`run_blake3_r3_kpin_attack(752)->build_kpin_instance(288)->g_dual(160)->dual_add_diff(160)->v_add_c.constprop.0(88)->b_fa(48)->b_xor2(32)->uf_find(32)`), `tot=1537745` (`spare=559407`, `vs=0, md=0, sse=649, dr=0`).
- **AppA `o2_nosse`:** `alloc=1536473`, `stk_ub=1712` (`run_blake3_r3_kpin_attack(800)->build_kpin_instance(272)->g_dual(160)->dual_add_diff(160)->v_add_c.constprop.0(88)->b_fa(48)->b_xor2(32)->uf_find(32)`), `tot=1538185` (`spare=558967`, `vs=0, md=0, sse=0, dr=0`).
- **AppA `os`:** `alloc=1474179`, `stk_ub=1680` (`run_blake3_r3_kpin_attack(832)->build_kpin_instance(208)->g_dual(176)->dual_add_diff(160)->v_add(8)->v_add_c.constprop.0(80)->b_fa(48)->b_and2(16)->b_emit_gate(8)->wr_g_bin_head(8)`), `tot=1475859` (`spare=621293`, `vs=0, md=0, sse=32, dr=0`).
- **AppA `os_nosse`:** `alloc=1473983`, `stk_ub=1648` (`run_blake3_r3_kpin_attack(832)->build_kpin_instance(192)->g_dual(160)->dual_add_diff(160)->v_add(8)->v_add_c.constprop.0(80)->b_fa(48)->b_and2(16)->b_emit_gate(8)->wr_g_bin_head(8)`), `tot=1475631` (`spare=621521`, `vs=0, md=0, sse=0, dr=0`).
- **AppA `c99_o2`:** `alloc=1536065`, `stk_ub=1680` (`run_blake3_r3_kpin_attack(752)->build_kpin_instance(288)->g_dual(160)->dual_add_diff(160)->v_add_c.constprop.0(88)->b_fa(48)->b_xor2(32)->uf_find(32)`), `tot=1537745` (`spare=559407`, `vs=0, md=0, sse=649, dr=0`).
- **AppA `c99_os_nosse`:** `alloc=1473983`, `stk_ub=1648` (`run_blake3_r3_kpin_attack(832)->build_kpin_instance(192)->g_dual(160)->dual_add_diff(160)->v_add(8)->v_add_c.constprop.0(80)->b_fa(48)->b_and2(16)->b_emit_gate(8)->wr_g_bin_head(8)`), `tot=1475631` (`spare=621521`, `vs=0, md=0, sse=0, dr=0`).
- **AppB `o2`:** `alloc=1560103`, `stk_ub=1896` (`run_blake3_r3_kpin_attack(656)->solve_kpin_one(304)->build_kpin_instance(288)->g_dual(160)->dual_add_diff(160)->v_add_c.constprop.0(88)->b_fa(48)->b_xor2(32)->uf_find(32)`), `tot=1561999` (`spare=535153`, `vs=0, md=0, sse=698, dr=0`).
- **AppB `o2_nosse`:** `alloc=1560351`, `stk_ub=1920` (`run_blake3_r3_kpin_attack(688)->solve_kpin_one(312)->build_kpin_instance(272)->g_dual(160)->dual_add_diff(160)->v_add_c.constprop.0(88)->b_fa(48)->b_xor2(32)->uf_find(32)`), `tot=1562271` (`spare=534881`, `vs=0, md=0, sse=0, dr=0`).
- **AppB `os`:** `alloc=1496653`, `stk_ub=1880` (`run_blake3_r3_kpin_attack(656)->solve_kpin_one(368)->build_kpin_instance(208)->g_dual(176)->dual_add_diff(160)->v_add(8)->v_add_c.constprop.0(80)->b_fa(48)->b_and2(16)->b_emit_gate(8)->wr_g_bin_head(8)`), `tot=1498533` (`spare=598619`, `vs=0, md=0, sse=32, dr=0`).
- **AppB `os_nosse`:** `alloc=1496352`, `stk_ub=1832` (`run_blake3_r3_kpin_attack(656)->solve_kpin_one(352)->build_kpin_instance(192)->g_dual(160)->dual_add_diff(160)->v_add(8)->v_add_c.constprop.0(80)->b_fa(48)->b_and2(16)->b_emit_gate(8)->wr_g_bin_head(8)`), `tot=1498184` (`spare=598968`, `vs=0, md=0, sse=0, dr=0`).
- **AppB `c99_o2`:** `alloc=1560103`, `stk_ub=1896` (`run_blake3_r3_kpin_attack(656)->solve_kpin_one(304)->build_kpin_instance(288)->g_dual(160)->dual_add_diff(160)->v_add_c.constprop.0(88)->b_fa(48)->b_xor2(32)->uf_find(32)`), `tot=1561999` (`spare=535153`, `vs=0, md=0, sse=698, dr=0`).
- **AppB `c99_os_nosse`:** `alloc=1496352`, `stk_ub=1832` (`run_blake3_r3_kpin_attack(656)->solve_kpin_one(352)->build_kpin_instance(192)->g_dual(160)->dual_add_diff(160)->v_add(8)->v_add_c.constprop.0(80)->b_fa(48)->b_and2(16)->b_emit_gate(8)->wr_g_bin_head(8)`), `tot=1498184` (`spare=598968`, `vs=0, md=0, sse=0, dr=0`).
- **Clang `-Werror -mno-sse -mno-sse2`:** `app_a_o2_nosse=PASS`, `app_a_os_nosse=PASS`, `app_b_o2_nosse=PASS`, `app_b_os_nosse=PASS`.

### 2.1 Control Decode, Scalar Phi-Mux & Exact `int32_add` Derivation (`dc_branch_sel_1b`, `dc_state_phi_sel32`, `int32_add`)
Totals: `dc_branch_sel_1b=19884001576729192444950` (`on=19880148753509354383567`, `sa=3618115414960672032`, `sb=230054671667303712`, `pp=4653133210085639`), `dc_state_phi_sel32=16360926726240836132204` (`on=16357835580248549381254`, `sa=2902329191076549696`, `sb=184555094139843168`, `pp=4261707070358086`). Failed/aborted trials are bounded identically to successful trials: every bank/cache/aux token is charged its global `max_block` across all functions at `(cap+1)`, every explicit helper at its cap/flush bound, every post-abort loop adds syntactic `unwind_ops` (`16384`/`65536`/`131072`), and `confl_ops`/`dec_or_confl_ops` scale unconditionally to `max_c=2000000`. Every online AST-counted block sums exactly to `AppA_online` (`int32_add=15039554656223854825197`, `dc=19880148753509354383567`, `phi32=16357835580248549381254`; `StA+spec=2921156734860117600`, `StB=185729611584550800`, `AppB=1051133116598120`, grand `int32_add=15042662593703416091717`).
|Component|Basis|i32a|dc|phi32|Mult|Sum_i32a|Sum_dc|Sum_phi32|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|rd2:bcp_propagate:while@3269|T*(rd2+1)|481|634|555|7527648573137659225|3620798963679214087225|4772529195369275948650|4177844958091400869875|
|wr2:solver_clear_mutable:for@1748|T*(wr2+1)|74|81|75|1308369539633438520|96819345932874450480|105977932710308520120|98127715472507889000|
|rd3:peek_top_act:while@4086|T*(rd3+1)|91|138|92|67991394360613045|6187216886815787095|9382812421764600210|6255208281176400140|
|wr3:-|T*(wr3+1)|0|0|0|31233692722718325|0|0|0|
|rd6_grd|T*(rd6+64)|0|1|1|2746868588038943445|0|2746868588038943445|2746868588038943445|
|wr6_grd|T*(wr6+64)|0|1|1|834020033361054540|0|834020033361054540|834020033361054540|
|rd6:rebuild_order_structures:for@3206|T*(rd6+1)|130|224|188|2746868582111905650|357092915674547734500|615298562393066865600|516411293437038262200|
|wr6:recompute_lbd:for@3892|T*(wr6+1)|17|28|27|834020027434016745|14178340466378284665|23352560768152468860|22518540740718452115|
|rd7_grd|T*(rd7+64)|0|1|1|2788626375357806550|0|2788626375357806550|2788626375357806550|
|wr7_grd|T*(wr7+64)|0|1|1|1359912994206519060|0|1359912994206519060|1359912994206519060|
|rd7:lit_redundant:while@3849|T*(rd7+1)|104|266|248|2788626369430768755|290017142420799950520|741774614268584488830|691579339618830651240|
|wr7:-|T*(wr7+1)|0|0|0|1359912988279481265|0|0|0|
|rd8_grd|T*(rd8+64)|0|1|1|219639350935941545|0|219639350935941545|219639350935941545|
|wr8_grd|T*(wr8+64)|0|1|1|99363451710896415|0|99363451710896415|99363451710896415|
|rd8:-|T*(rd8+1)|0|0|0|219639345008903750|0|0|0|
|wr8:-|T*(wr8+1)|0|0|0|99363445783858620|0|0|0|
|rd9_grd|T*(rd9+64)|0|1|1|560785939529720835|0|560785939529720835|560785939529720835|
|wr9_grd|T*(wr9+64)|0|1|1|113263881129043785|0|113263881129043785|113263881129043785|
|rd9:-|T*(rd9+1)|0|0|0|560785933602683040|0|0|0|
|wr9:-|T*(wr9+1)|0|0|0|113263875202005990|0|0|0|
|rd10_grd|T*(rd10+64)|0|1|1|1229792628972171040|0|1229792628972171040|1229792628972171040|
|wr10_grd|T*(wr10+64)|0|1|1|293923944667333715|0|293923944667333715|293923944667333715|
|rd10:reduce_learnts:for@3453|T*(rd10+1)|303|494|492|1229792623045133245|372627164782675373235|607517555784295823030|605057970538205556540|
|wr10:-|T*(wr10+1)|0|0|0|293923938740295920|0|0|0|
|rd11_grd|T*(rd11+64)|0|1|1|578258142196363020|0|578258142196363020|578258142196363020|
|wr11_grd|T*(wr11+64)|0|1|1|135571636130504700|0|135571636130504700|135571636130504700|
|rd11:-|T*(rd11+1)|0|0|0|578258136269325225|0|0|0|
|wr11:cdcl_solve:for@4277|T*(wr11+1)|1|1|0|135571630203466905|135571630203466905|135571630203466905|0|
|rd12_grd|T*(rd12+64)|0|1|1|1034732390109491185|0|1034732390109491185|1034732390109491185|
|wr12_grd|T*(wr12+64)|0|1|1|292815993519838075|0|292815993519838075|292815993519838075|
|rd12:rebuild_irred_watches:for@2151|T*(rd12+1)|15|149|247|1034732384182453390|15520985762736800850|154175125243185555110|255578898893065987330|
|wr12:-|T*(wr12+1)|0|0|0|292815987592800280|0|0|0|
|rd13_grd|T*(rd13+64)|0|1|1|149241281749709170|0|149241281749709170|149241281749709170|
|wr13_grd|T*(wr13+64)|0|1|1|1554879902827440|0|1554879902827440|1554879902827440|
|rd13:-|T*(rd13+1)|0|0|0|149241275822671375|0|0|0|
|wr13:-|T*(wr13+1)|0|0|0|1554873975789645|0|0|0|
|aux_ge:eval_gate_prop:entry|T*(ge+1)|6182|7978|6504|502966984097036900|3109341895687882115800|4012670599126160388200|3271297264567127997600|
|aux_lp:reduce_learnts:for@3637|T*(lp+1)|104|182|161|745097202292077215|77490109038376030360|135607690817158053130|119960649569024431615|
|aux_rs:-|T*(rs+1)|0|0|0|244948245154986800|0|0|0|
|aux_uf:uf_find:for@2273|T*(uf+1)|2|8|7|72932576387335|145865152774670|583460611098680|510528034711345|
|aux_lr:lit_redundant:for@3859|T*(lr+1)|16|54|48|436654421122098375|6986470737953574000|23579338740593312250|20959412213860722000|
|aux_ac:analyze_conflict:for@3937|T*(ac+1)|17|46|41|37499531099516395|637492028691778715|1724978430577754170|1537480775080172195|
|aux_hs:heap_sift_up_va:entry|T*(hs+1)|11|48|38|13529029093597185|148819320029569035|649393396492664880|514103105556693030|
|aux_ax:heap_insert:entry|T*(ax+1)|80|123|94|138512939079149565|11081035126331965200|17037091506735396495|13020216273440059110|
|exp:add_bin_clause:entry|cap_bound|543|690|527|578259677581391820|313995004926695758260|398999177531160355800|304742850085393489140|
|exp:bcp_propagate:for@3320:w01_skip|cap_bound|0|2|0|15055297146275318450|0|30110594292550636900|0|
|exp:bcp_propagate:while@3240:bin_confl|cap_bound|139|101|79|188159930000000|26154230270000000|19004152930000000|14864634470000000|
|exp:gate_subclause:entry|cap_bound|13|83|80|244948245154986800|3184327187014828400|20330704347863904400|19595859612398944000|
|exp:heap_sift_down_va:entry|cap_bound|114|357|252|99225086989251405|11311659916774660170|35423356055162751585|25004721921291354060|
|exp:reduce_learnts:for@3439|cap_bound|115|134|99|4335204787200000000|498548550528000000000|580917441484800000000|429185273932800000000|
|exp:reduce_learnts:for@3474|cap_bound|41|51|36|7527648573137659225|308633591498644028225|383910077230020620475|270995348632955732100|
|exp:vmtf_bump_analyzed:for@3098|cap_bound|0|1|0|2788626369430768755|0|2788626369430768755|0|
|exp:vmtf_rescale:entry|cap_bound|0|1|0|26638365769890|0|26638365769890|0|
|exp:wb4_act4_flush:entry|cap_bound|136|49|20|294676578742535815|40076014708984870840|14439152358384254935|5893531574850716300|
|exp:wb4_act4_miss:entry|cap_bound|71|34|21|1229792623045133245|87315276236204460395|41812949183534530330|25825645083947798145|
|exp:wb4_hpo4_flush:entry|cap_bound|136|49|20|294676578742535815|40076014708984870840|14439152358384254935|5893531574850716300|
|exp:wb4_hpo4_miss:entry|cap_bound|71|34|21|1229792623045133245|87315276236204460395|41812949183534530330|25825645083947798145|
|exp:wb4_lwb_flush:entry|cap_bound|136|49|20|293568627595040175|39925333352925463800|14384862752156968575|5871372551900803500|
|exp:wb4_lwb_miss:entry|cap_bound|71|34|21|1034732384182453390|73465999276954190690|35180901062203415260|21729380067831521190|
|exp:wb4_lwh_flush:entry|cap_bound|136|49|20|136324270205706800|18540100747976124800|6679889240079633200|2726485404114136000|
|exp:wb4_lwh_miss:entry|cap_bound|71|34|21|578258136269325225|41056327675122090975|19660776633157057650|12143420861655829725|
|exp:wb4_lwn_flush:entry|cap_bound|136|49|20|293568627595040175|39925333352925463800|14384862752156968575|5871372551900803500|
|exp:wb4_lwn_miss:entry|cap_bound|71|34|21|1034732384182453390|73465999276954190690|35180901062203415260|21729380067831521190|
|exp:wb4_rlo_flush:entry|cap_bound|136|49|20|294676578742535815|40076014708984870840|14439152358384254935|5893531574850716300|
|exp:wb4_rlo_miss:entry|cap_bound|71|34|21|1229792623045133245|87315276236204460395|41812949183534530330|25825645083947798145|
|exp:wb4_vn4_flush:entry|cap_bound|136|49|20|294676578742535815|40076014708984870840|14439152358384254935|5893531574850716300|
|exp:wb4_vn4_miss:entry|cap_bound|71|34|21|1229792623045133245|87315276236204460395|41812949183534530330|25825645083947798145|
|exp:wb4_vp4_flush:entry|cap_bound|136|49|20|294676578742535815|40076014708984870840|14439152358384254935|5893531574850716300|
|exp:wb4_vp4_miss:entry|cap_bound|71|34|21|1229792623045133245|87315276236204460395|41812949183534530330|25825645083947798145|
|exp:wb4_vs4_flush:entry|cap_bound|136|49|20|294676578742535815|40076014708984870840|14439152358384254935|5893531574850716300|
|exp:wb4_vs4_miss:entry|cap_bound|71|34|21|1229792623045133245|87315276236204460395|41812949183534530330|25825645083947798145|
|exp:wc_c3_flush:entry|cap_bound|0|2|5|578634456599725050|0|1157268913199450100|2893172282998625250|
|exp:wc_c3w_flush:entry|cap_bound|0|2|5|2789002689761168580|0|5578005379522337160|13945013448805842900|
|exp:wc_c4_flush:entry|cap_bound|0|2|5|578634456599725050|0|1157268913199450100|2893172282998625250|
|exp:wc_c4w_flush:entry|cap_bound|0|2|5|2789002689761168580|0|5578005379522337160|13945013448805842900|
|exp:wc_c5o_flush:entry|cap_bound|17|11|5|578634456599725050|9836785762195325850|6364979022596975550|2893172282998625250|
|exp:wc_c5w_flush:entry|cap_bound|33|11|5|1230168943375533070|40595575131392591310|13531858377130863770|6150844716877665350|
|exp:wc_core_flush:entry|cap_bound|206|119|60|752640472639720|155043937363782320|89564216244126680|45158428358383200|
|exp:wc_hp32_flush:entry|cap_bound|144|97|40|135947950533866730|19576504876876809120|13186951201785072810|5437918021354669200|
|exp:wc_hp32_miss:entry|cap_bound|58|64|32|578258136269325225|33538971903620863050|37008520721236814400|18504260360618407200|
|exp:wc_l2_flush:entry|cap_bound|17|2|5|149617596153071200|2543499134602210400|299235192306142400|748087980765356000|
|exp:wc_l3_flush:entry|cap_bound|17|2|5|149617596153071200|2543499134602210400|299235192306142400|748087980765356000|
|exp:wc_lc_compact_copy:entry|cap_bound|0|1|0|578258136269325225|0|578258136269325225|0|
|exp:wc_lc_flush:entry|cap_bound|17|2|5|149617596153071200|2543499134602210400|299235192306142400|748087980765356000|
|exp:wc_lc_load_lru:entry|cap_bound|18|17|129|149241275822671375|2686342964808084750|2537101688985413375|19252124581124607375|
|exp:wc_lv4_miss:entry|cap_bound|5|16|21|560785933602683040|2803929668013415200|8972574937642928640|11776504605656343840|
|exp:wc_lv4_slot:entry|cap_bound|1|5|7|8836018112677017780|8836018112677017780|44180090563385088900|61852126788739124460|
|exp:wc_lw_flush:entry|cap_bound|17|2|5|149617596153071200|2543499134602210400|299235192306142400|748087980765356000|
|exp:wc_lw_wb_flush:entry|cap_bound|21|24|25|752640472639720|15805449925434120|18063371343353280|18816011815993000|
|exp:wc_tr0_load:entry|cap_bound|66|21|6|1229792623045133245|81166313120978794170|25825645083947798145|7378755738270799470|
|exp:wc_tr1_load:entry|cap_bound|66|21|6|1229792623045133245|81166313120978794170|25825645083947798145|7378755738270799470|
|exp:wc_vg4_miss:entry|cap_bound|5|14|16|578258136269325225|2891290681346626125|8095613907770553150|9252130180309203600|
|ac_for_ab6_10|T*(rd6+C+1)|87|203|191|2747056742041905650|238993936557645791550|557652518634506846950|524687837730003979150|
|confl_ops|T*(C+1)|1561460|1824867|1320680|188160024079965|293804351199902148900|343367018662733489655|248499180601928176200|
|dec_or_confl|T*(2C+wr7+2)|2904|3820|2852|1360289308233561230|3950280151110261811920|5196305157452203898600|3879545107082116627960|
|once+unwind+b3x2|T|53529678|86876530|76602602|94079965|5036070232701270|8173340901721450|7206770115068930|
|outer+inner_seed|T|263|1150|975|94079965|24743030795|108191959750|91727965875|
|phase0+b3|B0_CAP|239|1060|969|408111076612662887|97538547310426429993|432597741209422660220|395459633237670337503|
|final_chk|1|729|3197|2991|1|729|3197|2991|
|AppA_online_sum|sum|-|-|-|-|15039554656223854825197|19880148753509354383567|16357835580248549381254|
Static control census (`fn:if/for/while/ret`): _opt_shl1_32:5/0/0/1 add_bin_clause:6/0/1/7 add_bin_watch:1/0/0/1 add_learnt:8/1/1/6 analyze_conflict:42/15/3/5 analyze_lit:5/0/0/1 b_and2:5/0/0/6 b_emit_gate:2/0/0/2 b_fa:12/0/0/12 b_lc_rd:4/0/0/5 b_lc_wr:5/0/0/3 b_new_var:1/0/0/2 b_rd_g0:0/0/0/1 b_rd_g1:0/0/0/1 b_rd_g2:0/0/0/1 b_rd_g3:0/0/0/1 b_rd_g4:0/0/0/1 b_rd_lv:0/0/0/1 b_rd_mc:0/0/0/1 b_rd_uf:0/0/0/1 b_xor2:6/0/0/7 backtrack_to:4/0/1/0 bcp_propagate:31/3/3/7 bit_at32:0/0/0/1 blake3_r3_compress:1/5/0/0 build_kpin_instance:4/7/0/1 bump_var:8/1/0/2 c_mod_diff_known_xor:3/1/0/2 cdcl_solve:59/8/3/12 dec_ac_step:1/0/0/2 dec_aux_call:1/0/0/2 dec_b0_budget:2/0/0/3 dec_gate_eval:1/0/0/2 dec_hs_call:1/0/0/2 dec_lc_pool_op:1/0/0/2 dec_lr_step:1/0/0/2 dec_lr_step_n:1/0/0/2 dec_rsub_op:1/0/0/2 dec_trials_budget:2/0/0/1 dec_uf_step:1/0/0/2 dec_verify_budget:2/0/0/3 dec_wc_ab2_rd:1/0/0/2 dec_wc_ab2_wr:1/0/0/2 dec_wc_ab3_rd:1/0/0/2 dec_wc_ab3_wr:1/0/0/2 decide_phase:6/0/0/6 div18_u32:1/0/0/0 div23_u32:2/0/0/0 div3_u32:2/0/0/0 div5_u32:2/0/0/0 dual_add_diff:23/1/0/1 enqueue_lit:3/0/0/1 enqueue_lit_sub:2/0/0/1 eval_gate_prop:61/0/0/35 extract_word_from_table:1/1/0/0 finalize_gates_and_csr:104/13/0/6 g_dual:15/0/0/1 g_single_sync_partial:1/0/0/0 gate_pin_count:3/0/0/4 gate_subclause:30/0/0/8 get_assign:0/0/0/1 get_bin_has:5/2/0/4 get_elim:0/0/0/1 get_in_heap:5/2/0/4 get_lw_has:5/2/0/4 get_min_p:0/0/0/1 get_min_r:0/0/0/1 get_phase:0/0/0/1 get_reason:3/0/0/4 get_seen:0/0/0/1 get_target_phase:0/0/0/1 get_target_valid:0/0/0/1 gpk_rd_a2:4/0/0/2 gpk_rd_fa:6/0/0/3 gpk_rd_x2:6/0/0/3 gpk_rd_x4:2/0/0/1 gpk_wr_a2:4/0/0/3 gpk_wr_fa:4/0/0/3 gpk_wr_x2:4/0/0/3 gpk_wr_x4:2/0/0/2 gw_check3:5/0/0/3 gw_check3_v:5/0/0/6 gw_check4:3/0/0/3 gw_initial_propagate:1/1/0/2 heap32_rescale_all:1/1/0/0 heap_insert:2/0/0/2 heap_sift_down_va:3/2/0/0 heap_sift_up_va:3/1/0/1 i_log10_u32:6/0/0/7 i_log2_u32:0/0/1/1 i_sqrt_u32:1/0/2/1 init_verify_budget:0/1/0/0 lc3_rd:2/0/0/1 lc3_wp_rd:2/0/0/2 lc3_wp_wr:2/0/0/1 lc3_wr:2/0/0/1 lc4_rd:2/0/0/1 lc4_wp_rd:2/0/0/2 lc4_wp_wr:2/0/0/1 lc4_wr:2/0/0/1 lc5_off_rd:2/1/0/2 lc5_off_wr:2/0/0/1 lc5_wp_rd:2/1/0/2 lc5_wp_wr:2/0/0/1 lc_bucket:0/0/0/1 lc_clause_len:1/0/1/2 lc_clause_len_cap:2/0/1/3 lc_clear_locked_pin:0/3/0/0 lc_fetch_clause:11/0/1/11 lc_get_off:0/0/0/1 lc_is_del:0/0/0/1 lc_is_valid_cid:3/0/0/4 lc_mark_del_split:1/0/0/0 lc_pool_lit:0/0/0/1 lc_skip_pads:0/0/0/1 lc_slot_cid_from_idx:2/0/0/3 lit_neg:0/0/0/1 lit_redundant:14/2/1/4 lit_val:2/0/0/3 lit_var:0/0/0/1 log1p_q6:7/0/0/8 lvl_has:0/0/0/1 min_push:4/0/0/5 mul_u32:2/1/0/1 neg_v:0/0/0/1 peek_top_act:2/0/1/2 phase0_find_b0:4/0/1/2 pick_branch_var:5/1/0/3 pick_branch_var_heap:2/0/1/2 pick_branch_var_vmtf:3/1/1/3 pin_mask_word:7/0/0/8 rebuild_irred_watches:30/8/0/6 rebuild_order_structures:4/5/0/1 recompute_lbd:2/2/0/2 reduce_learnts:72/15/0/4 ror32:0/0/0/1 run_blake3_r3_kpin_attack:5/6/1/4 set_bin_has:3/0/0/1 set_in_heap:3/0/0/1 set_lw_has:3/0/0/1 set_reason:1/0/0/0 shl1_16:4/0/0/1 shl1_32:5/0/0/1 shl_pair_u32:4/0/0/1 shl_u32:5/0/0/1 shr_pair_u32:4/0/0/1 shr_u32:5/0/0/1 shrink_learnt:29/8/2/3 shrink_push:3/0/0/4 snapshot_target_and_best:9/2/0/1 solve_kpin_one:12/3/0/13 solver_clear_mutable:6/9/0/0 trials_remaining:0/0/0/1 uf_eq:4/0/0/3 uf_find:3/1/0/4 v10_rand32:1/0/0/1 v_add_c:1/1/0/0 v_const:0/1/0/0 v_copy:0/1/0/0 v_eq:0/1/0/0 v_eq_xor:0/1/0/0 v_is_zero:1/1/0/2 v_new:0/1/0/0 v_ror:0/1/0/0 v_xor:0/1/0/0 v_zero:0/1/0/0 vmtf_bump_analyzed:5/5/1/0 vmtf_enqueue_front:3/0/0/0 vmtf_move_to_front:7/0/0/2 vmtf_rescale:0/0/1/0 vmtf_sift_down_cached:6/1/0/0 w8_get_bits_c:11/0/0/2 w8_get_u32:0/0/0/1 w8_set_bits_c:25/0/0/0 w8_set_u32:7/0/0/0 wb4_act4_flush:2/2/0/1 wb4_act4_miss:11/3/0/3 wb4_act4_rd:2/0/0/3 wb4_act4_reset:0/1/0/0 wb4_act4_slot:5/0/0/5 wb4_act4_wr:2/0/0/2 wb4_hpo4_flush:2/2/0/1 wb4_hpo4_miss:11/3/0/3 wb4_hpo4_rd:2/0/0/3 wb4_hpo4_reset:0/1/0/0 wb4_hpo4_slot:5/0/0/5 wb4_hpo4_wr:2/0/0/2 wb4_lwb_flush:2/2/0/1 wb4_lwb_miss:11/3/0/3 wb4_lwb_rd:2/0/0/3 wb4_lwb_reset:0/1/0/0 wb4_lwb_slot:5/0/0/5 wb4_lwb_wr:2/0/0/2 wb4_lwh_flush:2/2/0/1 wb4_lwh_miss:11/3/0/3 wb4_lwh_rd:2/0/0/3 wb4_lwh_reset:0/1/0/0 wb4_lwh_slot:5/0/0/5 wb4_lwh_wr:2/0/0/2 wb4_lwn_flush:2/2/0/1 wb4_lwn_miss:11/3/0/3 wb4_lwn_rd:2/0/0/3 wb4_lwn_reset:0/1/0/0 wb4_lwn_slot:5/0/0/5 wb4_lwn_wr:2/0/0/2 wb4_rlo_flush:2/2/0/1 wb4_rlo_miss:11/3/0/3 wb4_rlo_rd:2/0/0/3 wb4_rlo_reset:0/1/0/0 wb4_rlo_slot:5/0/0/5 wb4_rlo_wr:2/0/0/2 wb4_vn4_flush:2/2/0/1 wb4_vn4_miss:11/3/0/3 wb4_vn4_rd:2/0/0/3 wb4_vn4_reset:0/1/0/0 wb4_vn4_slot:5/0/0/5 wb4_vn4_wr:2/0/0/2 wb4_vp4_flush:2/2/0/1 wb4_vp4_miss:11/3/0/3 wb4_vp4_rd:2/0/0/3 wb4_vp4_reset:0/1/0/0 wb4_vp4_slot:5/0/0/5 wb4_vp4_wr:2/0/0/2 wb4_vs4_flush:2/2/0/1 wb4_vs4_miss:11/3/0/3 wb4_vs4_rd:2/0/0/3 wb4_vs4_reset:0/1/0/0 wb4_vs4_slot:5/0/0/5 wb4_vs4_wr:2/0/0/2 wc256_get_u16:0/0/0/1 wc_as4_slot:15/3/0/7 wc_c3_flush:2/0/0/1 wc_c3w_flush:2/0/0/1 wc_c4_flush:2/0/0/1 wc_c4w_flush:2/0/0/1 wc_c5o_flush:2/1/0/1 wc_c5w_flush:2/1/0/1 wc_core_flush:18/8/0/9 wc_core_reset:0/1/0/0 wc_hp32_flush:2/2/0/1 wc_hp32_miss:7/5/0/3 wc_hp32_reset:0/1/0/0 wc_hp32_slot:9/1/0/9 wc_l2_flush:2/0/1/1 wc_l3_flush:2/0/1/1 wc_lc_compact_copy:0/1/0/0 wc_lc_flush:2/0/1/1 wc_lc_load_lru:20/0/4/13 wc_lv4_miss:11/1/0/3 wc_lv4_slot:5/0/0/5 wc_lw_flush:2/0/1/1 wc_lw_wb_flush:4/2/0/2 wc_lw_wb_reset:0/1/0/0 wc_rd_act:0/0/0/1 wc_rd_g_assign:2/0/0/3 wc_rd_g_heap:0/0/0/1 wc_rd_g_rkind:5/2/0/4 wc_rd_g_trail:4/0/0/5 wc_rd_g_vg_head:4/1/0/3 wc_rd_hp32:2/0/0/3 wc_rd_hpo4:0/0/0/1 wc_rd_lwb:0/0/0/1 wc_rd_lwh:0/0/0/1 wc_rd_lwn:0/0/0/1 wc_rd_rlo:0/0/0/1 wc_tr0_load:3/2/0/2 wc_tr1_load:3/2/0/2 wc_vg4_miss:9/1/1/2 wc_wr_g_assign:2/0/0/2 wc_wr_g_rkind:2/0/0/1 wc_wr_g_trail:4/0/0/3 wc_wr_g_vg_head:1/0/0/1 wc_wr_hp32:2/0/0/2

### 2.2 Copy-In / Copy-Out Call-Frame Lowering (`cf_mux_sel_1b`, `cf_cs_decode_eq8`)
For every non-inlined function `f` (`K_f <= 255` counted **post-inlining**, 8-bit `cs_id`), `cf_1b = (K_f-1)*(W_a+8) + K_f*(W_r+W_out+1)` (or `W_r+1` for `K_f=1`), `eq8 = K_f` (`0` for `K_f=1`). `PURE_INLINE_HELPERS` (100% declared `static inline` in C) are inlined at the AST-to-circuit lowering level, independent of GCC `-O2/-Os` heuristics. Stack bounds use exact machine-level `objdump -dr` + `.su` DAG DFS (`+64 B` margin, `0` cycles, `0` indirect calls/jumps, `-fno-jump-tables`). Transitive pointer-mutation audit passed across all `392` AppA functions (`g_ptrs=[]`, `indirect_calls=[]`, `cycles=[]`). Totals: `cf_mux_sel_1b=104628368731013304598977`, `cf_cs_decode_eq8=1513016825595090953004` (`rng_1b=257`).
|fn|Kf|Wa|Wr|Wout|u1b|u8|mult|tot1b|basis|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
|add_bin_clause|3|32|32|0|179|3|578259677581391820|103508482287069135780|(16384+r11)T|
|add_learnt|1|64|32|0|33|0|752640096319860|24837123178555380|(4C+4)T|
|analyze_conflict|1|64|32|64|33|0|752640096319860|24837123178555380|(4C+4)T|
|b_and2|6|32|16|0|302|6|14111994750000|4261822414500000|150000T|
|b_emit_gate|7|88|0|0|583|7|1541406146560|898639783444480|16384T|
|b_fa|4|80|0|32|396|4|14111994750000|5588349921000000|150000T|
|b_new_var|6|0|16|0|142|6|28223989500000|4007806509000000|300000T|
|b_xor2|36|32|16|0|2012|36|14111994750000|28393333437000000|150000T|
|backtrack_to|8|32|0|0|288|8|752640096319860|216760347740119680|(4C+4)T|
|bcp_propagate|3|0|32|0|115|3|1360289308233561230|156433270446859541450|(2C+wr7+2)T|
|blake3_r3_compress|7|1152|0|256|8759|7|408111077177142680|3574644924994592734120|B0+6T+3|
|build_kpin_instance|1|256|0|0|1|0|94079965|94079965|1T|
|bump_var|15|32|0|0|575|15|138512939079149565|79644939970510999875|(aux+1)T|
|bve_reconstruct_model|1|0|0|0|1|0|94079965|94079965|T|
|c_mod_diff|1|96|0|0|1|0|6021117760|6021117760|64T|
|c_mod_diff_known_xor|6|96|0|0|526|6|6021117760|3167107941760|64T|
|cdcl_solve|1|32|32|0|33|0|94079965|3104638845|T|
|dec_b0_budget|1|0|32|0|33|0|408111076612662887|13467665528217875271|B0_CAP|
|dec_trials_budget|1|0|0|0|1|0|94079965|94079965|T|
|decide_phase|1|32|8|0|9|0|1360289308233561230|12242603774102051070|(2C+wr7+2)T|
|dual_add_diff|6|288|0|0|1486|6|3010558880|4473690495680|32T|
|dual_xor_ror|4|256|0|0|796|4|3010558880|2396404868480|32T|
|eval_gate_prop|2|32|32|0|106|2|502966984097036900|53314500314285911400|(ge+1)T|
|extract_word_from_table|2|64|0|32|138|2|2257919160|311592844080|24T|
|finalize_gates_and_csr|1|0|0|0|1|0|94079965|94079965|1T|
|force_step_eq|8|96|0|0|736|8|3010558880|2215771335680|32T|
|force_step_xor|6|128|0|0|686|6|3010558880|2065243391680|32T|
|g_dual|9|448|0|0|3657|9|1505279440|5504806912080|16T|
|g_single|1|224|0|0|1|0|4515838320|4515838320|48T|
|g_single_sync|6|192|0|0|1006|6|1505279440|1514311116640|16T|
|g_single_sync_partial|2|224|0|0|234|2|1505279440|352235388960|16T|
|gate_subclause|3|128|32|64|563|3|244948245154986800|137905862022257568400|(rsub+1)T|
|gw_initial_propagate|1|0|32|0|33|0|94079965|3104638845|1T|
|heap32_rescale_all|2|0|0|0|10|2|752640096319860|7526400963198600|(4C+4)T|
|heap_insert|2|32|0|0|42|2|138512939079149565|5817543441324281730|(aux+1)T|
|heap_sift_down_va|3|96|0|0|211|3|99225086989251405|20936493354732046455|(w3r+w3w+1)T|
|heap_sift_up_va|2|64|0|0|74|2|13529029093597185|1001148152926191690|(hs+1)T|
|i_log2_u32|6|32|32|0|398|6|752640096319860|299550758335304280|(4C+4)T|
|i_sqrt_u32|1|32|32|0|33|0|752640096319860|24837123178555380|(4C+4)T|
|init_verify_budget|1|0|0|0|1|0|1|1|1|
|lc_all_flush|4|0|0|0|28|4|752640096319860|21073922696956080|(4C+4)T|
|lit_redundant|1|16|32|0|33|0|138512939079149565|4570926989611935645|(aux+1)T|
|mul_u32|7|64|32|0|663|7|752640096319860|499000383860067180|(4C+4)T|
|peek_top_act|1|0|32|0|33|0|752640096319860|24837123178555380|(4C+4)T|
|permute_vec16|6|64|0|0|366|6|752639720|275466137520|8T|
|phase0_find_b0|1|1024|32|768|33|0|408111076612662887|13467665528217875271|B0_CAP|
|pick_branch_var|1|0|32|0|33|0|1360289308233561230|44889547171707520590|(2C+wr7+2)T|
|pick_branch_var_heap|1|0|32|0|33|0|1360289308233561230|44889547171707520590|(2C+wr7+2)T|
|pick_branch_var_vmtf|2|0|32|0|74|2|1360289308233561230|100661408809283531020|(2C+wr7+2)T|
|rebuild_irred_watches|2|0|0|0|10|2|94079965|940799650|1T|
|rebuild_order_structures|1|0|0|0|1|0|94079965|94079965|1T|
|recompute_lbd|1|64|32|0|33|0|138512939079149565|4570926989611935645|(aux+1)T|
|reduce_learnts|2|0|0|0|10|2|752640096319860|7526400963198600|(4C+4)T|
|run_blake3_r3_kpin_attack|1|0|32|0|33|0|1|33|1|
|shrink_learnt|1|32|32|0|33|0|752640096319860|24837123178555380|(4C+4)T|
|snapshot_target_and_best|1|0|0|0|1|0|1360289308233561230|1360289308233561230|(2C+wr7+2)T|
|solve_kpin_one|1|1600|32|1280|33|0|94079965|3104638845|1T|
|solver_clear_mutable|1|0|0|0|1|0|94079965|94079965|1T|
|trials_remaining|1|0|32|0|33|0|94079965|3104638845|T|
|uf_eq|107|32|0|0|4347|107|56447979000000|245379364713000000|600000T|
|uf_find|43|16|16|0|1739|43|129380555387335|224992785818575565|(600k+uf)T|
|v10_simplify_and_bve_bound|1|32|0|0|1|0|94079965|94079965|T|
|v_add|12|96|0|0|1156|12|12042235520|13920824261120|128T|
|v_add_c|2|128|0|0|138|2|6021117760|830914250880|64T|
|v_add_const|2|96|0|0|106|2|6021117760|638238482560|64T|
|v_new|1|32|0|0|1|0|1541406146560|1541406146560|16384T|
|v_zero|5|32|0|0|165|5|1541406146560|254332014182400|16384T|
|vmtf_bump_analyzed|1|0|0|0|1|0|752640096319860|752640096319860|(4C+4)T|
|vmtf_rescale|3|0|0|0|19|3|26638365769890|506128949627910|(w2w/49116+1)T|
|vmtf_sift_down_cached|2|64|0|0|74|2|2788626369430768755|206358351337876887870|(r7+1)T|
|wb4_act4_flush|1|0|0|0|1|0|294676578742535815|294676578742535815|wb4_flush|
|wb4_act4_miss|12|32|32|0|836|12|1229792623045133245|1028106632865731392820|wb4_miss|
|wb4_hpo4_flush|1|0|0|0|1|0|294676578742535815|294676578742535815|wb4_flush|
|wb4_hpo4_miss|8|32|32|0|544|8|1229792623045133245|669007186936552485280|wb4_miss|
|wb4_lwb_flush|1|0|0|0|1|0|293568627595040175|293568627595040175|wb4_flush|
|wb4_lwb_miss|15|32|32|0|1055|15|1034732384182453390|1091642665312488326450|wb4_miss|
|wb4_lwh_flush|1|0|0|0|1|0|136324270205706800|136324270205706800|wb4_flush|
|wb4_lwh_miss|27|32|32|0|1931|27|578258136269325225|1116616461136067009475|wb4_miss|
|wb4_lwn_flush|1|0|0|0|1|0|293568627595040175|293568627595040175|wb4_flush|
|wb4_lwn_miss|23|32|32|0|1639|23|1034732384182453390|1695926377675041106210|wb4_miss|
|wb4_rlo_flush|1|0|0|0|1|0|294676578742535815|294676578742535815|wb4_flush|
|wb4_rlo_miss|88|32|32|0|6384|88|1229792623045133245|7850996105520130636080|wb4_miss|
|wb4_vn4_flush|1|0|0|0|1|0|294676578742535815|294676578742535815|wb4_flush|
|wb4_vn4_miss|13|32|32|0|909|13|1229792623045133245|1117881494348026119705|wb4_miss|
|wb4_vp4_flush|1|0|0|0|1|0|294676578742535815|294676578742535815|wb4_flush|
|wb4_vp4_miss|10|32|32|0|690|10|1229792623045133245|848556909901141939050|wb4_miss|
|wb4_vs4_flush|1|0|0|0|1|0|294676578742535815|294676578742535815|wb4_flush|
|wb4_vs4_miss|11|32|32|0|763|11|1229792623045133245|938331771383436665935|wb4_miss|
|wc_c3_flush|13|0|0|0|109|13|578634456599725050|63071155769370030450|c_ab11_flush|
|wc_c3w_flush|7|0|0|0|55|7|2789002689761168580|153395147936864271900|c_ab7_flush|
|wc_c4_flush|13|0|0|0|109|13|578634456599725050|63071155769370030450|c_ab11_flush|
|wc_c4w_flush|6|0|0|0|46|6|2789002689761168580|128294123729013754680|c_ab7_flush|
|wc_c5o_flush|18|0|0|0|154|18|578634456599725050|89109706316357657700|c_ab11_flush|
|wc_c5w_flush|5|0|0|0|37|5|1230168943375533070|45516250904894723590|c_ab10_flush|
|wc_core_flush|2|0|0|0|10|2|752640472639720|7526404726397200|(4C+4)T|
|wc_hp32_flush|1|0|0|0|1|0|135947950533866730|135947950533866730|hp32_flush|
|wc_hp32_miss|16|32|32|0|1128|16|578258136269325225|652275177711798853800|(r11+1)T|
|wc_l2_flush|2|0|0|0|10|2|149617596153071200|1496175961530712000|lc_flush|
|wc_l3_flush|2|0|0|0|10|2|149617596153071200|1496175961530712000|lc_flush|
|wc_lc_compact_copy|1|96|0|0|1|0|578258136269325225|578258136269325225|(r11+1)T|
|wc_lc_flush|2|0|0|0|10|2|149617596153071200|1496175961530712000|lc_flush|
|wc_lc_load_lru|33|32|32|0|2369|33|149241275822671375|353552582423908487375|(r13+1)T|
|wc_lv4_miss|1|32|32|0|33|0|560785933602683040|18505935808888540320|(r9+1)T|
|wc_lv4_slot|121|32|32|0|8793|121|8836018112677017780|77695107264769017339540|(w2r+w2w+1)T|
|wc_lw_flush|2|0|0|0|10|2|149617596153071200|1496175961530712000|lc_flush|
|wc_lw_wb_flush|3|0|0|0|19|3|752640472639720|14300168980154680|(4C+4)T|
|wc_tr0_load|11|32|0|0|411|11|1229792623045133245|505444768071549763695|(r10+1)T|
|wc_tr1_load|78|32|0|0|3158|78|1229792623045133245|3883685103576530787710|(r10+1)T|
|wc_vg4_miss|1|32|32|0|33|0|578258136269325225|19082518496887732425|(r11+1)T|

### 2.3 Automatic & Parameter Array Lowering (`local_arr_*`)
Covers `blake3_r3_compress`, `b3_g`, `build_kpin_instance`, `solve_kpin_one`, `run_blake3_r3_kpin_attack`, `ps[5]`, `g_mp_dirty[12]`, `g_mr_dirty[12]`, `_cb[64]`/`_cb[32]`/`_cb[12]` (rd+wr bounded by `lr_step`/`ac_step`), `cb[4]` (rd+wr), all `41` `g_wc_*` cache-metadata arrays (`tag/age/dirty[4/8]`, `tag2[2]`, wr bounded at `2*rd+4*wr+4`), `pp_run_one`, `preproc_mine_b0` (`cmp32=438655603324860689460`, `eq32=1797377562485905057460`, `and1=1797377562485905057460`, `sel32=6241705468851550703016`): total **`769067839424454377349476` g** (`on=769045860690997047230340`, `sa=13438869872812064736`, `sb=855139321491457488`, `pp=7684724263026596912`).
|fn|arr|L|m|npc|on|sa|sb|pp|
|---|---|---:|---|---:|---:|---:|---:|---:|
|blake3_r3_compress|cv[8]|8|rd|8|408111076894902785|2112|96|4398046512208|
|blake3_r3_compress|v[16]|16|wr|8|408111076894902785|2112|96|4398046512208|
|blake3_r3_compress|m[16]|16|rd|16|408111076894902785|2112|96|4398046512208|
|blake3_r3_compress|w[16]|16|wr|16|408111076894902785|2112|96|4398046512208|
|blake3_r3_compress|p[16]|16|rd|32|408111076894902785|2112|96|4398046512208|
|blake3_r3_compress|w[16]|16|wr|32|408111076894902785|2112|96|4398046512208|
|blake3_r3_compress|v[16]|16|rd|16|408111076894902785|2112|96|4398046512208|
|blake3_r3_compress|out[8]|8|wr|8|408111076894902785|2112|96|4398046512208|
|b3_g(24/b3)|v[16]|16|rd|576|408111076894902785|2112|96|4398046512208|
|b3_g(24/b3)|v[16]|16|wr|192|408111076894902785|2112|96|4398046512208|
|build_kpin_instance|cv1/init8[8]|8|rd|16|94079965|1056|48|0|
|solve_kpin_one|out_cv/m1a/m1b|16|wr|40|94079965|1056|48|0|
|solve_kpin_one|out_cv/m1a/m1b/h|16|rd|80|94079965|1056|48|0|
|run_blake3_r3_kpin|cv1/cv_got/m1/pm|16|rd|88|94079965|0|0|0|
|run_blake3_r3_kpin|cv1_masked/pm|16|wr|19|94079965|0|0|0|
|finalize_gates_and_csr|ps[5]|5|wr|71680|94079965|1056|48|0|
|finalize_gates_and_csr|ps[5]|5|rd|71680|94079965|1056|48|0|
|analyze_conflict|g_mp/mr_dirty[12]|12|wr|768|188160024079965|2112001056|96000048|0|
|analyze_conflict|g_mp/mr_dirty[12]|12|rd|24|188160024079965|2112001056|96000048|0|
|lit_redundant/shrink|_cb[64]|64|wr|1|436654421122098375|211200000001056|13440000000048|0|
|lit_redundant/shrink|_cb[64]|64|rd|1|436654421122098375|211200000001056|13440000000048|0|
|analyze_conflict|_cb[32]|32|wr|1|436654421122098375|211200000001056|13440000000048|0|
|analyze_conflict|_cb[32]|32|rd|3|436654421122098375|211200000001056|13440000000048|0|
|analyze_conflict|_cb[12]|12|wr|1|436654421122098375|211200000001056|13440000000048|0|
|analyze_conflict|_cb[12]|12|rd|1|474153952127534805|422400000001056|26880000000048|0|
|reduce_learnts|cb[4]|4|wr|4|1229792623045133245|211200000001056|13440000000048|0|
|reduce_learnts|cb[4]|4|rd|1|13755188604481230900|1267200000001056|80640000000048|0|
|g_wc_ab2_meta(38 arr)|tag/age/dirty[4]|4|rd|3|8836018112677017780|422400000001056|26880000000048|0|
|g_wc_ab2_meta(38 arr)|tag/age/dirty[4]|4|wr|2|10144387652310456300|633600000002112|40320000000096|0|
|g_wc_hp32_meta(3 arr)|tag/age/dirty[8]|8|rd|3|99225086989251405|422400000001056|26880000000048|0|
|g_wc_hp32_meta(3 arr)|tag/age/dirty[8]|8|wr|2|130458779711969730|633600000002112|40320000000096|0|
|pp_run_one|cm/pm[16]|16|wr|19|0|0|0|1104|
|preproc_mine_b0|b0/cv[16]|16|rd|24|0|0|0|80|

## 3. Category Table (`caps-v7`, `direct_gate_components: []`)
[CITE:target_compressions] Worst-case `blake3_r3_compress`: online `B0+3T+3 = 408111076894902785`, `StA+spec (AppA) = 2112`, `StB (AppA) = 96`, `AppB (2^42+1104) = 4398046512208` -> `408115474941417201`.
|Category|Online|32+1024xStA|48xStB|AppB|Total|Cap|Gates|
|---|---:|---:|---:|---:|---:|---:|---:|
|`mem_rd_ab2_w256`|`11031506532130588350`|`1478400000000000`|`94080000000000`|`0`|`11033079012130588350`|`2304`|`25420214043948875558400`|
|`mem_wr_ab2_w256`|`11031506532130588350`|`1478400000000000`|`94080000000000`|`0`|`11033079012130588350`|`3078`|`33959817199337950941300`|
|`mem_rd_ab3_w256`|`234796717004558380`|`633600000000000`|`40320000000000`|`0`|`235470637004558380`|`5376`|`1265890144536505850880`|
|`mem_wr_ab3_w256`|`234796717004558380`|`633600000000000`|`40320000000000`|`0`|`235470637004558380`|`6158`|`1450028182674070504040`|
|`mem_rd_ab6_w256`|`3580888609357762465`|`422400000000000`|`26880000000000`|`0`|`3581337889357762465`|`48384`|`173279452438685979106560`|
|`mem_wr_ab6_w256`|`834020027339936780`|`211200000000000`|`13440000000000`|`0`|`834244667339936780`|`49278`|`41109908717177404644840`|
|`mem_rd_ab7_w256`|`4148539357522090090`|`422400000000000`|`26880000000000`|`0`|`4148988637522090090`|`97536`|`404675755749354579018240`|
|`mem_wr_ab7_w256`|`1359912988185401300`|`211200000000000`|`13440000000000`|`0`|`1360137628185401300`|`98558`|`134052444358696781325400`|
|`mem_rd_ab8_w256`|`319002790604602440`|`422400000000000`|`26880000000000`|`0`|`319452070604602440`|`195840`|`62561493507205341849600`|
|`mem_wr_ab8_w256`|`99363445689778655`|`211200000000000`|`13440000000000`|`0`|`99588085689778655`|`197118`|`19630604274997788916290`|
|`mem_rd_ab9_w256`|`674049808616529100`|`422400000000000`|`26880000000000`|`0`|`674499088616529100`|`392448`|`264705818329379612236800`|
|`mem_wr_ab9_w256`|`113263875107926025`|`211200000000000`|`13440000000000`|`0`|`113488515107926025`|`394238`|`44741485219118540243950`|
|`mem_rd_ab10_w256`|`1523716561597269235`|`422400000000000`|`26880000000000`|`0`|`1524165841597269235`|`785664`|`1197482231772676936247040`|
|`mem_wr_ab10_w256`|`293923938646215955`|`211200000000000`|`13440000000000`|`0`|`294148578646215955`|`788478`|`231929682993811063766490`|
|`mem_rd_ab11_w256`|`713829766284632200`|`422400000000000`|`26880000000000`|`0`|`714279046284632200`|`1572096`|`1122915231547885143091200`|
|`mem_wr_ab11_w256`|`135571630109386940`|`211200000000000`|`13440000000000`|`0`|`135796270109386940`|`1576958`|`214145014519158610128520`|
|`mem_rd_ab12_w256`|`1327548371587093740`|`422400000000000`|`26880000000000`|`0`|`1327997651587093740`|`3144960`|`4176499494335346328550400`|
|`mem_wr_ab12_w256`|`292815987498720315`|`211200000000000`|`13440000000000`|`0`|`293040627498720315`|`3153918`|`924226109799508978444170`|
|`mem_rd_ab13_w256`|`150796149610301090`|`422400000000000`|`26880000000000`|`0`|`151245429610301090`|`6290688`|`951437809104365743249920`|
|`mem_wr_ab13_w256`|`1554873881709680`|`211200000000000`|`13440000000000`|`0`|`1779513881709680`|`6307838`|`11224885284575824471840`|
|`pp_mem_rd_ab6_w256`|`0`|`0`|`0`|`6785`|`6785`|`48384`|`328285440`|
|`pp_mem_wr_ab6_w256`|`0`|`0`|`0`|`1222`|`1222`|`49278`|`60217716`|
|`pp_mem_rd_ab7_w256`|`0`|`0`|`0`|`9472`|`9472`|`97536`|`923860992`|
|`pp_mem_wr_ab7_w256`|`0`|`0`|`0`|`640`|`640`|`98558`|`63077120`|
|`pp_mem_rd_ab8_w256`|`0`|`0`|`0`|`1281`|`1281`|`195840`|`250871040`|
|`pp_mem_wr_ab8_w256`|`0`|`0`|`0`|`1280`|`1280`|`197118`|`252311040`|
|`int1_and`|`751080598638178324322`|`136541576079367008`|`8683235354517120`|`13194139533312`|`751225836643751741762`|`1`|`751225836643751741762`|
|`int1_equal`|`6801446740335092055`|`1056021122246112`|`67200960102096`|`0`|`6802569962417440263`|`1`|`6802569962417440263`|
|`int1_or`|`1905641716971915840435`|`342957017129444256`|`21802075324065648`|`0`|`1906006476064369350339`|`1`|`1906006476064369350339`|
|`int1_select`|`38890529662150658170`|`7603255116724608`|`483842505305664`|`0`|`38898616759772688442`|`3`|`116695850279318065326`|
|`int8_and`|`4624500679575`|`51907680`|`2359440`|`0`|`4624554946695`|`8`|`36996439573560`|
|`int8_equal`|`435065233369611876675`|`89338165743959616`|`5685145715634528`|`0`|`435160256681071470819`|`15`|`6527403850216072062285`|
|`int8_not_equal`|`1433911080430627523970`|`240052935327489504`|`15254537060340432`|`0`|`1434166387903015353906`|`15`|`21512495818545230308590`|
|`int8_select`|`30178019051467011900`|`12672000000126720`|`806400000005760`|`0`|`30191497451467144380`|`24`|`724595938835211465120`|
|`int16_add`|`6403461288738250975`|`1267200075713088`|`80640003441504`|`0`|`6404809128817405567`|`74`|`473955875532488011958`|
|`int16_and`|`111364962803801117145`|`24710409375773088`|`1572480426171504`|`0`|`111391245693603061737`|`16`|`1782259931097648987792`|
|`int16_equal`|`109855517333136580320`|`21591065595912384`|`1373092072541472`|`0`|`109878481490805034176`|`31`|`3406232926214956059456`|
|`int16_not_equal`|`83111060497362037490`|`12087077515450080`|`768292614338640`|`0`|`83123915867491826210`|`31`|`2576841391892246612510`|
|`int16_or`|`16912450790019288000`|`1478400144921216`|`94080006587328`|`0`|`16914023270170796544`|`16`|`270624372322732744704`|
|`int16_select`|`72343092402250599370`|`6969613159332384`|`443520598151472`|`0`|`72350505536008083226`|`48`|`3472824265728387994848`|
|`int16_unsigned_compare`|`85646686451403339605`|`6336000000066528`|`403200000003024`|`0`|`85653425651403409157`|`61`|`5224858964735607958577`|
|`int16_xor`|`45622435060834874690`|`8659225368594240`|`551041153117920`|`0`|`45631645327356586850`|`16`|`730106325237705389600`|
|`int32_add`|`15039554656223854825197`|`2921156734860117600`|`185729611584550800`|`1051133116598120`|`15042662593703416091717`|`154`|`2316570039430326078124418`|
|`int32_and`|`13406179315119598962470`|`1776630551507463168`|`112896734159430144`|`4222124651816706`|`13408073064529917672488`|`32`|`429058338064957365519616`|
|`int32_equal`|`7187817208641838500877`|`1167845412764821824`|`74253802398400992`|`17592186116561`|`7189059325449187840254`|`63`|`452910737503298833936002`|
|`int32_not_equal`|`11721063139776248986951`|`1523162681592218304`|`96782827423283088`|`4226522698232912`|`11722687311807962721255`|`63`|`738529300643901651439065`|
|`int32_or`|`946473846939998866252`|`100895867678966976`|`6414015803589408`|`422212465171968`|`946581579035946594604`|`32`|`30290610529150291027328`|
|`int32_select`|`9524499992958000842645`|`1096544658002697024`|`69649659078304848`|`9216`|`9525666187275081853733`|`96`|`914463953978407857958368`|
|`int32_subtract`|`530323526068903687180`|`77283316052531424`|`4914478080570048`|`422212465172992`|`530406146075501961644`|`154`|`81682546495627302093176`|
|`int32_unsigned_compare`|`10171241930194398885686`|`1968324622162161120`|`125154421163735472`|`413416372248742`|`10173335822654097031020`|`125`|`1271666977831762128877500`|
|`int32_xor`|`330816472916550334377`|`45620019472671072`|`2903077248757776`|`457396837269684`|`330865453410109032909`|`32`|`10587694509123489053088`|
|`int64_add`|`8161735849965847196`|`1267225344046464`|`80641152002112`|`1980`|`8163083716461897752`|`314`|`2563208286969035894128`|
|`int64_and`|`0`|`0`|`0`|`3840`|`3840`|`64`|`245760`|
|`int64_equal`|`1208157095031610832045`|`225187387714210944`|`14317710350645952`|`1920`|`1208396600129675690861`|`127`|`153466368216468812739347`|
|`int64_not_equal`|`4470682444125147215`|`50181148143456`|`2280961279248`|`3840`|`4470734906234573759`|`127`|`567783333091790867393`|
|`int64_or`|`0`|`0`|`0`|`4864`|`4864`|`64`|`311296`|
|`int64_select`|`7`|`7392`|`336`|`1920`|`9655`|`192`|`1853760`|
|`int64_subtract`|`1213443999630184344582`|`225237568862371296`|`14319991311925968`|`8796093025088`|`1213683565986451666934`|`314`|`381096639719745823417276`|
|`int64_unsigned_compare`|`18741614850603726395`|`1478408448047520`|`94080384002160`|`8796093026112`|`18743196135528802187`|`253`|`4742028622288786953311`|
|`subword_rd_bounds_cmp`|`9307944648721204710`|`1689600000000000`|`107520000000000`|`14396`|`9309741768721219106`|`125`|`1163717721090152388250`|
|`subword_rd_mux_1b`|`2382833830072628405760`|`432537600000000000`|`27525120000000000`|`3685376`|`2383293892792632091136`|`3`|`7149881678377896273408`|
|`subword_rmw_bounds_cmp`|`3130426766459075650`|`1689600000000000`|`107520000000000`|`3142`|`3132223886459078792`|`125`|`391527985807384849000`|
|`subword_rmw_lane_eq`|`100173656526690420800`|`54067200000000000`|`3440640000000000`|`100544`|`100231164366690521344`|`15`|`1503467465500357820160`|
|`subword_rmw_lane_en`|`100173656526690420800`|`54067200000000000`|`3440640000000000`|`100544`|`100231164366690521344`|`1`|`100231164366690521344`|
|`subword_rmw_mux_1b`|`801389252213523366400`|`432537600000000000`|`27525120000000000`|`804352`|`801849314933524170752`|`3`|`2405547944800572512256`|
|`offline_preprocessing_diff_search`|`0`|`0`|`0`|`22799473113563136`|`22799473113563136`|`154`|`3511118859488722944`|
|`dc_branch_sel_1b`|`19880148753509354383567`|`3618115414960672032`|`230054671667303712`|`4653133210085639`|`19884001576729192444950`|`3`|`59652004730187577334850`|
|`dc_state_phi_sel32`|`16357835580248549381254`|`2902329191076549696`|`184555094139843168`|`4261707070358086`|`16360926726240836132204`|`96`|`1570648965719120268691584`|
|`cf_mux_sel_1b`|`104617765549727357069988`|`9321333400680782976`|`593175374243680272`|`688672511023065741`|`104628368731013304598977`|`3`|`313885106193039913796931`|
|`cf_cs_decode_eq8`|`1512843514783804374150`|`156288721423549440`|`9945633026526288`|`7076456836503126`|`1513016825595090953004`|`15`|`22695252383926364295060`|
|`local_arr_cmp32`|`438641966221916310740`|`9083272858305888`|`577996039013904`|`3975834047058928`|`438655603324860689460`|`125`|`54831950415607586182500`|
|`local_arr_eq32`|`1797315779773023852020`|`41414664589575552`|`2635124754071616`|`17732923537558272`|`1797377562485905057460`|`63`|`113234786436612018619980`|
|`local_arr_and1`|`1797315779773023852020`|`41414664589575552`|`2635124754071616`|`17732923537558272`|`1797377562485905057460`|`1`|`1797377562485905057460`|
|`local_arr_sel32`|`6241535468831083144360`|`100551273247822848`|`6398352420355584`|`63050394799380224`|`6241705468851550703016`|`96`|`599203725009748867489536`|

### 3.1 Appendix B Preprocessing Accounting (`caps-v7`, `direct_gate_components: []`)
- **Subtotal:** **`10066276153009463881081` g** (`log2(pre/D_3) = 58.782`, rounded up to `preprocessing_log2 = 59`: `diff_alu=3511118859488722944`, `g_pp_mem=1878623348`, `StA_mem=7960949990400000000000`, `StB_mem=506605908480000000000`, `pp_sw=4129781760017270138`, `pp_int=1226382929104565600389`, `3*pp_dc=11558469659514184149`, `96*pp_phi32=296750015259528091200`, `3*pp_cf=31809543857842586967`, `15*pp_cf_eq8=2599662169298682810`, `pp_loc=21978733457330119136`).
- **Exact `offline_preprocessing_diff_search` (`preproc_diff_scan` + `5 x pp_compat`) per-iter AST ops (`81` ops/iter x `2^48`):** `i1.and=13`, `i32._dc=4`, `i32.add=3`, `i32.and=15`, `i32.equal=10`, `i32.not_equal=10`, `i32.subtract=2`, `i32.unsigned_compare=4`, `i32.xor=20` (sum=`81`; all priced at max `int32.add=154 g`, conservative over lower-cost bit/cmp/shift caps).
- **Exact Appendix B `g_pp_*` memory call enumeration (`N_SPEC=1024`, `N_STAGE_A=32`, `N_STAGE_B=48`, `n_runs_pp=1104`):** `rd_dh=3+3*1024+1=3076`, `wr_dh=3*64=192`, `rd_mx=32*30+30=990`, `wr_mx=30+32*30=990`, `rd_oc=3*6+48*30+39=1497`, `wr_oc=3+7+30=40` => `ab6`: `rd_only=5563`, `wr=1222`, `rd_incl_rmw=6785`; `rd_cv=1104*8=8832`, `wr_cv=80*8=640` => `ab7`: `rd_only=8832`, `wr=640`, `rd_incl_rmw=9472`; `rd_b0=1`, `wr_b0=80*16=1280` => `ab8`: `rd_only=1`, `wr=1280`, `rd_incl_rmw=1281`.
- **Non-circular cap flow:** `preproc_diff_scan` (`2^48`) -> `g_pp_dh`/`g_pp_oc[36..38]`; `preproc_mine_b0` (`2^42`) -> `g_pp_b0`/`g_pp_cv`; `preproc_spec_and_tune_search` (`1024` configs clamped `mc<=PP_MAX_C_A` at uniform `PP_INIT_CAP=200000000000`, `g_verify_lo=1000000ULL`) -> `g_pp_oc[32..38]`; `preproc_stage_a_calib_and_select_caps` (`32` runs at `PP_INIT_CAP`) -> `g_pp_oc[0..29] = ceil(1.40*max)` via 64-step restoring division; `preproc_stage_b_holdout` (`48` disjoint runs) loads `g_pp_oc[0..29]` and `[32..38]` live (bounded unconditionally in ledger at `ceil(1.40*PP_INIT_CAP)=280000000000`).

### Machine-Checkable Category Citations
[CITE:mem_rd_ab2_w256] 11031506532130588350+1478400000000000+94080000000000=11033079012130588350
[CITE:mem_wr_ab2_w256] 11031506532130588350+1478400000000000+94080000000000=11033079012130588350
[CITE:mem_rd_ab3_w256] 234796717004558380+633600000000000+40320000000000=235470637004558380
[CITE:mem_wr_ab3_w256] 234796717004558380+633600000000000+40320000000000=235470637004558380
[CITE:mem_rd_ab6_w256] 3580888609357762465+422400000000000+26880000000000=3581337889357762465
[CITE:mem_wr_ab6_w256] 834020027339936780+211200000000000+13440000000000=834244667339936780
[CITE:mem_rd_ab7_w256] 4148539357522090090+422400000000000+26880000000000=4148988637522090090
[CITE:mem_wr_ab7_w256] 1359912988185401300+211200000000000+13440000000000=1360137628185401300
[CITE:mem_rd_ab8_w256] 319002790604602440+422400000000000+26880000000000=319452070604602440
[CITE:mem_wr_ab8_w256] 99363445689778655+211200000000000+13440000000000=99588085689778655
[CITE:mem_rd_ab9_w256] 674049808616529100+422400000000000+26880000000000=674499088616529100
[CITE:mem_wr_ab9_w256] 113263875107926025+211200000000000+13440000000000=113488515107926025
[CITE:mem_rd_ab10_w256] 1523716561597269235+422400000000000+26880000000000=1524165841597269235
[CITE:mem_wr_ab10_w256] 293923938646215955+211200000000000+13440000000000=294148578646215955
[CITE:mem_rd_ab11_w256] 713829766284632200+422400000000000+26880000000000=714279046284632200
[CITE:mem_wr_ab11_w256] 135571630109386940+211200000000000+13440000000000=135796270109386940
[CITE:mem_rd_ab12_w256] 1327548371587093740+422400000000000+26880000000000=1327997651587093740
[CITE:mem_wr_ab12_w256] 292815987498720315+211200000000000+13440000000000=293040627498720315
[CITE:mem_rd_ab13_w256] 150796149610301090+422400000000000+26880000000000=151245429610301090
[CITE:mem_wr_ab13_w256] 1554873881709680+211200000000000+13440000000000=1779513881709680
[CITE:pp_mem_rd_ab6_w256] AppB=6785
[CITE:pp_mem_wr_ab6_w256] AppB=1222
[CITE:pp_mem_rd_ab7_w256] AppB=9472
[CITE:pp_mem_wr_ab7_w256] AppB=640
[CITE:pp_mem_rd_ab8_w256] AppB=1281
[CITE:pp_mem_wr_ab8_w256] AppB=1280
[CITE:int1_and] 751080598638178324322+136541576079367008+8683235354517120+13194139533312=751225836643751741762 cap=1
[CITE:int1_equal] 6801446740335092055+1056021122246112+67200960102096+0=6802569962417440263 cap=1
[CITE:int1_or] 1905641716971915840435+342957017129444256+21802075324065648+0=1906006476064369350339 cap=1
[CITE:int1_select] 38890529662150658170+7603255116724608+483842505305664+0=38898616759772688442 cap=3
[CITE:int8_and] 4624500679575+51907680+2359440+0=4624554946695 cap=8
[CITE:int8_equal] 435065233369611876675+89338165743959616+5685145715634528+0=435160256681071470819 cap=15
[CITE:int8_not_equal] 1433911080430627523970+240052935327489504+15254537060340432+0=1434166387903015353906 cap=15
[CITE:int8_select] 30178019051467011900+12672000000126720+806400000005760+0=30191497451467144380 cap=24
[CITE:int16_add] 6403461288738250975+1267200075713088+80640003441504+0=6404809128817405567 cap=74
[CITE:int16_and] 111364962803801117145+24710409375773088+1572480426171504+0=111391245693603061737 cap=16
[CITE:int16_equal] 109855517333136580320+21591065595912384+1373092072541472+0=109878481490805034176 cap=31
[CITE:int16_not_equal] 83111060497362037490+12087077515450080+768292614338640+0=83123915867491826210 cap=31
[CITE:int16_or] 16912450790019288000+1478400144921216+94080006587328+0=16914023270170796544 cap=16
[CITE:int16_select] 72343092402250599370+6969613159332384+443520598151472+0=72350505536008083226 cap=48
[CITE:int16_unsigned_compare] 85646686451403339605+6336000000066528+403200000003024+0=85653425651403409157 cap=61
[CITE:int16_xor] 45622435060834874690+8659225368594240+551041153117920+0=45631645327356586850 cap=16
[CITE:int32_add] 15039554656223854825197+2921156734860117600+185729611584550800+1051133116598120=15042662593703416091717 cap=154
[CITE:int32_and] 13406179315119598962470+1776630551507463168+112896734159430144+4222124651816706=13408073064529917672488 cap=32
[CITE:int32_equal] 7187817208641838500877+1167845412764821824+74253802398400992+17592186116561=7189059325449187840254 cap=63
[CITE:int32_not_equal] 11721063139776248986951+1523162681592218304+96782827423283088+4226522698232912=11722687311807962721255 cap=63
[CITE:int32_or] 946473846939998866252+100895867678966976+6414015803589408+422212465171968=946581579035946594604 cap=32
[CITE:int32_select] 9524499992958000842645+1096544658002697024+69649659078304848+9216=9525666187275081853733 cap=96
[CITE:int32_subtract] 530323526068903687180+77283316052531424+4914478080570048+422212465172992=530406146075501961644 cap=154
[CITE:int32_unsigned_compare] 10171241930194398885686+1968324622162161120+125154421163735472+413416372248742=10173335822654097031020 cap=125
[CITE:int32_xor] 330816472916550334377+45620019472671072+2903077248757776+457396837269684=330865453410109032909 cap=32
[CITE:int64_add] 8161735849965847196+1267225344046464+80641152002112+1980=8163083716461897752 cap=314
[CITE:int64_and] 0+0+0+3840=3840 cap=64
[CITE:int64_equal] 1208157095031610832045+225187387714210944+14317710350645952+1920=1208396600129675690861 cap=127
[CITE:int64_not_equal] 4470682444125147215+50181148143456+2280961279248+3840=4470734906234573759 cap=127
[CITE:int64_or] 0+0+0+4864=4864 cap=64
[CITE:int64_select] 7+7392+336+1920=9655 cap=192
[CITE:int64_subtract] 1213443999630184344582+225237568862371296+14319991311925968+8796093025088=1213683565986451666934 cap=314
[CITE:int64_unsigned_compare] 18741614850603726395+1478408448047520+94080384002160+8796093026112=18743196135528802187 cap=253
[CITE:subword_rd_bounds_cmp] 9309741768721219106x125
[CITE:subword_rd_mux_1b] 2383293892792632091136x3
[CITE:subword_rmw_bounds_cmp] 3132223886459078792x125
[CITE:subword_rmw_lane_eq] 100231164366690521344x15
[CITE:subword_rmw_lane_en] 100231164366690521344x1
[CITE:subword_rmw_mux_1b] 801849314933524170752x3
[CITE:offline_preprocessing_diff_search] 2^48x81x154=3511118859488722944
[CITE:dc_branch_sel_1b] 19884001576729192444950x3
[CITE:dc_state_phi_sel32] 16360926726240836132204x96
[CITE:cf_mux_sel_1b] 104628368731013304598977x3
[CITE:cf_cs_decode_eq8] 1513016825595090953004x15
[CITE:local_arr_cmp32] 438655603324860689460x125
[CITE:local_arr_eq32] 1797377562485905057460x63
[CITE:local_arr_and1] 1797377562485905057460x1
[CITE:local_arr_sel32] 6241705468851550703016x96

## 4. Declared Heuristics (`H1..H5`), Sensitivity & Provenance
- **`H1-b0-unobserved-independence`:** Standard PRF uniformity/independence assumption (exploratory premise, NOT proved by smoke checks): conditional on Phase-1 solving a pinned instance without reading `CV_1[U]` (zeroed in `cv1_masked`), the unobserved `u=25` bits `CV_1[U]` are modeled as uniform on `{0,1}^25` and independent of `cv_got[U]`, giving exact pointwise match probability `Pr[CV_1[U] = cv_got[U] | solve succeeds] = 2^-25` (`u_match` across `19` replayed Stage-B witnesses: mean `12.16/25` vs expected `12.50`, max `17/25`). Sec 4.1 prices `+1` effective unknown bit (`2x` trial requirement).
- **`H2-kpin-cdcl-sat-rate`:** Exploratory empirical lower-bound premise (from disjoint historical `19/48` Stage-B using caps frozen solely from Stage-A `sa_00..31`; no external timestamped pre-commitment; all `19/19` winning witnesses re-verified `512/512`-bit exact in-process, NOT organizer-rerun in the `20s` Python sandbox): `v10.9_opt p12` solves `512/512`-bit collisions within frozen `1.40x` caps and `max_c=2000000` with modeled lower-bound probability `>= 0.194282` (Stage-A 9/32 -> ceil(1.40*max) -> disjoint Stage-B 19/48 (CP99.9=0.194282); pooled diagnostic `28/80 = 0.3500`; even under Bonferroni `M=1024`, `p_b1024=0.1189` gives `TM=71.4197 < #1 71.5142`).
- **`H3-b0-counter-yield`:** Stepping `B3_MAX_B0=408111076612662887` sequential Block-0s yields `>= T=94079965` hits.
- **`H4-phase-seed-rephase-and-tag`:** Structural/barrier condition (non-multiplicative with `H2`, already active inside all `32` Stage-A and `48` Stage-B solves): fixed tag `(0x5d426903, 0x69420003)`, charged `flags=2` `phase_seed` (computed strictly from `cv1_masked`), and zero-guarded `xorshift32` never read `CV_1[U]`. Under the exploratory `H1`/`H2` model, they preserve `H1`'s exact `2^-25` uniformity premise and do not degrade yield below `H2`'s measured `p_sat_lcb=0.194282` (no weaker TV bound is claimed; `b1_struct` proves exact `u`-flip invariance and `b0_cond` checks `xorshift32` balance + `0x3f` smoke diffusion; Sec 4.1 shows hypothetical stress rows).
- **`H5-full-scale-trial-dependence`:** Exploratory IID aggregation premise (assumed for modeling across `T=94079965` trials, NOT proved empirically from `48` historical outcomes): conditional on `T=94079965` distinct sequential `B_0` hits (`B3_MAX_B0=408111076612662887`), the full-collision indicators `E_1..E_T` are modeled as independent `Bernoulli(p_sat_lcb / 2^25)` trials (`eta = T_eff / T = 1.0`), under which `P(succ) = 1 - (1 - p_sat_lcb / 2^25)^T = 0.420000` (`p_sat_lcb=0.194282` carries `2.04x` headroom below Stage-B ` 19/48 = 0.3958`; `19` unique embedded Stage-B witnesses; seq `001110000000000101001001001111010101000110100011`). Diagnostics (`WW runs=24`, `Fisher p=0.3444`) check finite-sample consistency only; Sec 4.1 prices `eta = 0.50 (2x)`, `0.25 (4x)`, `0.20 (5x)`, and `0.10 (10x)` effective-sample deflation.

### 4.1 Fixed-Bound `H1..H5` Sensitivity, Bonferroni & `H3` Stress (`G=19632855986507892593894817`, `G_pre=10066276153009463881081`, `TM=70.711712`, `#1=71.5142`)
|Scenario|Param|`P(succ)`|`T_req/T`|`TM`|`dTM`|vs `#1`|
|---|---|---:|---:|---:|---:|---:|
|H2 base|p=0.1943|`0.42000`|`1.000x`|`70.7117`|`-0.0000`|`-0.8025`|
|H2 Bonf M=16|p=0.1578|`0.35750`|`1.231x`|`71.0118`|`+0.3001`|`-0.5024`|
|H2 Bonf M=64|p=0.1432|`0.33060`|`1.357x`|`71.1521`|`+0.4404`|`-0.3621`|
|H2 Bonf M=1024|p=0.1189|`0.28352`|`1.634x`|`71.4197`|`+0.7080`|`-0.0945`|
|H2 5x lower|5.00x|`0.10322`|`5.000x`|`73.0330`|`+2.3213`|`+1.5188`|
|H2 p=0.10|p=0.1000|`0.24450`|`1.943x`|`71.6695`|`+0.9578`|`+0.1553`|
|H3 0.99x|y=0.99x|`0.41683`|`1.010x`|`70.7262`|`+0.0145`|`-0.7880`|
|H3 0.80x|y=0.80x|`0.35324`|`1.250x`|`71.0335`|`+0.3218`|`-0.4807`|
|H3 0.50x|y=0.50x|`0.23842`|`2.000x`|`71.7113`|`+0.9996`|`+0.1971`|
|H4 stress: -10% yield|r=0.90x|`0.38753`|`1.111x`|`70.8636`|`+0.1519`|`-0.6506`|
|H4 stress: 0.50x yield|r=0.50x|`0.23842`|`2.000x`|`71.7113`|`+0.9996`|`+0.1971`|
|H4 stress: 0.20x yield|r=0.20x|`0.10322`|`5.000x`|`73.0330`|`+2.3213`|`+1.5188`|
|H5 dep 2x / H1 +1b|d=2.0x|`0.23842`|`2.000x`|`71.7113`|`+0.9996`|`+0.1971`|
|H5 dep 4x|d=4.0x|`0.12732`|`4.000x`|`72.7112`|`+1.9994`|`+1.1969`|
|H5 dep 5x|d=5.0x|`0.10322`|`5.000x`|`73.0330`|`+2.3213`|`+1.5188`|
|H5 dep 10x|d=10.0x|`0.05302`|`10.000x`|`74.0330`|`+3.3213`|`+2.5188`|

### 4.2 Artifact Provenance, Scope Limits & Off-Sandbox Reproducibility (`F-EXP-01..04`)
- **Event framing (`F-EXP-01`):** Sandbox `python-message-pairs-v1` uses 6-bit `digest-xor-mask` (`0x3f`, `<=1,536` draws/trial) strictly as a live diffusion/barrier smoke check (NOT a full-collision rate claim).
- **Pure-Python sandbox gap (`F-EXP-02`):** Running 48 C99 `-O2` Stage-B CDCL solves takes `174653.5s` (`48.51` CPU-hrs; >>`20s` sandbox limit). All `19/19` unique disjoint Stage-B `512/512`-bit `flags=10` witnesses are re-verified in-process by `blake3-r3-refc2-holdout-seq`.
- **Provenance & homogeneity (`F-EXP-03`):** Stage-A (`sa_00..31`, `9/32` SAT, uncapped, SHA-256 `b697ac81fad0b8ef8f5530c8e19769a997948a729a4cc95c62cdf90143930c7e`) and disjoint Stage-B (`ri_00..47`, `19/48` SAT, frozen `1.40x` caps, `0` aborts, `0` overlaps with Stage-A, SHA-256 `18cc3133461ce11e3163b0a8fa55268ec68152598e9a14a159841148d6e0d922`); pooled diagnostic `28/80` (`WW runs=24`, `Fisher p=0.3444`); Stage-B `ri_00..47` is a previously collected real-IV `b011` pool (`0` overlap with `sa_00..31`; no external third-party timestamped pre-commitment exists; Bonferroni `M=16/64/1024` bounds in Sec 4.1). Note: solver builds directly on `a464e6d6`'s `blake3-r3-prefix-v1` `REF_c2` architecture.
- **Parameter-gap stress (`F-EXP-04`):** `b0_cond` runs `256 x 1,152 = 294,912` live Block-0 compressions; Sec 4.1 prices `H1 +1b`, `H2 p=0.10`/`5x`, `H3 0.99/0.80/0.50x`, and `H5 2x/4x/5x/10x` deflation directly on the fixed bound.
- **Off-sandbox checks:** `gcc -std=c99 -O2/-Os [-mno-sse -mno-sse2 -mno-mmx] -ffreestanding -fno-builtin -Wall -Wextra -Werror -c` (`<= 2 MiB`, sole undef `independent_uniform_random256`), Clang `-Werror` check, `7/7` `cap=100` abort self-tests (`x86_64 == aarch64`), `ASan/UBSan` `50k` check, `4/4` full-solve Stage-B `x86_64 == aarch64` parity (`ri_12..15`), live AppB `pp_run_one()` SAT check, and `gate_ledger_engine.py --addressed-memory evaluate`.

## Appendix A: `b3_r3_refc2_v10_9_opt.c`
```c
/* BLAKE3 r=3 REF_c2 v10.9_opt_r2 (M20_LC_PROFILE=12, k=231, mem_log2=21, V109_AS_GBL=0) */
/* Hardened: B3_MAX_TRIALS parameterized, cv0_slide off, b_lc ab=11, 7 passive aux/cache hard-cap counters. */
#include <stdint.h>
#ifndef B3_KA
#define B3_KA 0x1DD0u
#endif
#ifndef B3_KB
#define B3_KB 0x2210u
#endif
#ifndef B3_RX
#define B3_RX 0x2230u
#endif
#ifndef B3_TAG_M2
#define B3_TAG_M2 0x5D426903u
#endif
#ifndef B3_TAG_M3
#define B3_TAG_M3 0x69420003u
#endif
#ifndef B3_CV5_STAR
#define B3_CV5_STAR 0x99A9704Au
#endif
#ifndef B3_PM0
#define B3_PM0 0xFFF00000u
#endif
#ifndef B3_PM1
#define B3_PM1 0xFFFFFFFFu
#endif
#ifndef B3_PM2
#define B3_PM2 0xFFFFFFE0u
#endif
#ifndef B3_PM3
#define B3_PM3 0xFFFFFFFFu
#endif
#ifndef B3_PM4
#define B3_PM4 0xFFFFFFFFu
#endif
#ifndef B3_PM5
#define B3_PM5 0xFFFFFFFFu
#endif
#ifndef B3_PM6
#define B3_PM6 0xFFFFFFFFu
#endif
#ifndef B3_PM7
#define B3_PM7 0xFFFFFFFFu
#endif
#ifndef B3_MAX_CONFLICTS
#define B3_MAX_CONFLICTS 2000000u
#endif
#ifndef B3_MAX_SEEDS
#define B3_MAX_SEEDS 1u
#endif
#ifndef B3_MAX_TRIALS_HI
#define B3_MAX_TRIALS_HI 0ULL
#define B3_MAX_TRIALS_LO 94079965ULL
#endif
#ifndef B3_MAX_B0_HI
#define B3_MAX_B0_HI 0ULL
#define B3_MAX_B0_LO 408111076612662887ULL
#endif
#ifndef B3_CAP_RD_AB6
#define B3_CAP_RD_AB6 29197168409ULL
#endif
#ifndef B3_CAP_WR_AB6
#define B3_CAP_WR_AB6 8865012092ULL
#endif
#ifndef B3_CAP_RD_AB7
#define B3_CAP_RD_AB7 29641022606ULL
#endif
#ifndef B3_CAP_WR_AB7
#define B3_CAP_WR_AB7 14454862820ULL
#endif
#ifndef B3_CAP_RD_AB8
#define B3_CAP_RD_AB8 2334602749ULL
#endif
#ifndef B3_CAP_WR_AB8
#define B3_CAP_WR_AB8 1056159467ULL
#endif
#ifndef B3_CAP_RD_AB9
#define B3_CAP_RD_AB9 5960737055ULL
#endif
#ifndef B3_CAP_WR_AB9
#define B3_CAP_WR_AB9 1203910685ULL
#endif
#ifndef B3_CAP_RD_AB10
#define B3_CAP_RD_AB10 13071780192ULL
#endif
#ifndef B3_CAP_WR_AB10
#define B3_CAP_WR_AB10 3124192687ULL
#endif
#ifndef B3_CAP_RD_AB11
#define B3_CAP_RD_AB11 6146453564ULL
#endif
#ifndef B3_CAP_WR_AB11
#define B3_CAP_WR_AB11 1441025516ULL
#endif
#ifndef B3_CAP_RD_AB12
#define B3_CAP_RD_AB12 10998435045ULL
#endif
#ifndef B3_CAP_WR_AB12
#define B3_CAP_WR_AB12 3112415991ULL
#endif
#ifndef B3_CAP_RD_AB13
#define B3_CAP_RD_AB13 1586323674ULL
#endif
#ifndef B3_CAP_WR_AB13
#define B3_CAP_WR_AB13 16527152ULL
#endif
#ifndef B3_CAP_RD_AB14
#define B3_CAP_RD_AB14 0ULL
#endif
#ifndef B3_CAP_WR_AB14
#define B3_CAP_WR_AB14 0ULL
#endif
#ifndef B3_CAP_RD_AB15
#define B3_CAP_RD_AB15 0ULL
#endif
#ifndef B3_CAP_WR_AB15
#define B3_CAP_WR_AB15 0ULL
#endif
#ifndef B3_CAP_WC_AB2_RD
#define B3_CAP_WC_AB2_RD 80013301164ULL
#endif
#ifndef B3_CAP_WC_AB2_WR
#define B3_CAP_WC_AB2_WR 13906994327ULL
#endif
#ifndef B3_CAP_WC_AB3_RD
#define B3_CAP_WC_AB3_RD 722697912ULL
#endif
#ifndef B3_CAP_WC_AB3_WR
#define B3_CAP_WC_AB3_WR 331990904ULL
#endif
#ifndef B3_CAP_GATE_EVAL
#define B3_CAP_GATE_EVAL 5346164659ULL
#endif
#ifndef B3_CAP_LC_POOL_OPS
#define B3_CAP_LC_POOL_OPS 7919828650ULL
#endif
#ifndef B3_CAP_RSUB_OPS
#define B3_CAP_RSUB_OPS 2603617519ULL
#endif
#ifndef B3_CAP_UF_STEPS
#define B3_CAP_UF_STEPS 775218ULL
#endif
#ifndef B3_CAP_LR_STEP
#define B3_CAP_LR_STEP 4641311474ULL
#endif
#ifndef B3_CAP_AC_STEP
#define B3_CAP_AC_STEP 398592102ULL
#endif
#ifndef B3_CAP_HS_CALL
#define B3_CAP_HS_CALL 143803508ULL
#endif
#ifndef B3_CAP_AUX_CALL
#define B3_CAP_AUX_CALL 1472289440ULL
#endif
extern void independent_uniform_random256(uint32_t out[8]);
typedef char _var_cap_align[(11520u % 256u == 0u && 11520u >= 1024u && 11520u <= 16384u) ? 1 : -1];
typedef char _bvar_cap_pow2[((16384u & (16384u - 1u)) == 0u && 16384u == 16384u) ? 1 : -1];
typedef uint16_t lw_t;
static __attribute__((aligned(32))) uint32_t g_seen[(11520u >> 5)];
static __attribute__((aligned(32))) uint32_t g_phase[(11520u >> 5)];
static __attribute__((aligned(32))) uint32_t g_best_phase[(11520u >> 5)];
static __attribute__((aligned(32))) uint32_t g_best_valid[(11520u >> 5)];
static __attribute__((aligned(32))) uint32_t g_target_phase[(11520u >> 5)];
static __attribute__((aligned(32))) uint32_t g_target_valid[(11520u >> 5)];
static __attribute__((aligned(32))) uint32_t g_elim_flag[(11520u >> 5)];
static __attribute__((aligned(32))) uint16_t g_msg_cv_lit[1024u];
static __attribute__((aligned(32))) uint32_t g_assign[(11520u >> 4)];
static __attribute__((aligned(32))) uint16_t g_trail_lim[2048u];
static __attribute__((aligned(32))) uint32_t g_rkind[(11520u >> 4)];
static __attribute__((aligned(32))) uint16_t g_learnt_tmp[2048u];
static __attribute__((aligned(32))) uint16_t g_analyzed[2048u];
static __attribute__((aligned(32))) uint16_t g_anl_stamp[2048u];
static __attribute__((aligned(32))) uint16_t g_reason_lo[11520u];
static __attribute__((aligned(32))) uint16_t g_trail[11520u];
static __attribute__((aligned(32))) uint16_t g_act[11520u];
static __attribute__((aligned(32))) uint32_t g_heap32[11520u];
static __attribute__((aligned(32))) uint16_t g_hpos[11520u];
static __attribute__((aligned(32))) uint16_t g_vmtf_prev[11520u];
static __attribute__((aligned(32))) uint16_t g_vmtf_next[11520u];
static __attribute__((aligned(32))) uint16_t g_vmtf_stamp[11520u];
static __attribute__((aligned(32))) uint8_t g_lc_meta[((32766u + 32u) & ~31u)];
static __attribute__((aligned(32))) uint16_t g_bin_head[(11520u << 1)];
static __attribute__((aligned(32))) lw_t g_lw_head[(11520u << 1)];
static __attribute__((aligned(32))) uint16_t g_bin_other[16384u];
static __attribute__((aligned(32))) uint16_t g_bin_next[16384u];
static __attribute__((aligned(32))) lw_t g_lw_next[65536u];
static __attribute__((aligned(32))) uint16_t g_lw_blit[65536u];
static __attribute__((aligned(32))) uint16_t g_vg_head[11520u];
static __attribute__((aligned(32))) uint32_t g_gx2[1024u][8];
static __attribute__((aligned(32))) uint32_t g_gx2_ovf[64u][8];
static __attribute__((aligned(32))) uint32_t g_ga2[128u][8];
static __attribute__((aligned(32))) uint32_t g_ga2_ovf[64u][8];
static __attribute__((aligned(32))) uint32_t g_gx4[256u][8];
static __attribute__((aligned(32))) uint32_t g_gfa[1024u][8];
static __attribute__((aligned(32))) uint32_t g_gfa_ovf[256u][8];
static uint32_t g_ng_x2, g_ng_a2, g_ng_x4, g_ng_fa;
static uint32_t g_off_a2, g_off_x4, g_off_fa;
static uint32_t g_wc_x2_tag;
static uint32_t g_wc_a2_tag, g_wc_a2[8];
static uint32_t g_wc_x4_tag, g_wc_x4[8];
static uint32_t g_wc_fa_tag;
static __attribute__((aligned(32))) uint32_t g_vg_list14[2048u][8];
static __attribute__((aligned(32))) uint32_t g_level11[512][8];
static __attribute__((aligned(32))) uint32_t g_rsub5[256][8];
static __attribute__((aligned(32))) uint32_t g_in_heap[(11520u >> 5)];
static __attribute__((aligned(32))) uint32_t g_bin_has[(11520u >> 4)];
static __attribute__((aligned(32))) uint32_t g_min_poison[(11520u >> 5)];
static __attribute__((aligned(32))) uint32_t g_min_rem[(11520u >> 5)];
typedef uint32_t lc5o_t;
typedef char _lcs_cap_ok[(32766u == 32766u && (8192u + 8192u + 16383u) == (32766u + 1u)) ? 1 : -1];
typedef char _lcs_lw_ok[((32766u + 1u) * 2u <= 65536u) ? 1 : -1];
typedef char _lcs_lwnone_ok[((32766u + 1u) * 2u <= 0xFFFFu) ? 1 : -1];
typedef char _lcs_lc3_ok[(1640u * 5u >= 8192u && 1640u <= 2048u) ? 1 : -1];
typedef char _lcs_lc4_ok[(2048u * 4u >= 8192u && 2048u <= 2048u) ? 1 : -1];
typedef char _lcs_lc5_ok[(16383u <= 16384u && 131072u <= 262144u) ? 1 : -1];
static __attribute__((aligned(32))) uint32_t g_lc3[1640u][8];
static __attribute__((aligned(32))) uint32_t g_lc4[2048u][8];
static __attribute__((aligned(32))) uint16_t g_lc5p[131072u];
static __attribute__((aligned(32))) uint32_t g_lc3_wp[((8192u + 63u) >> 6)][8];
static __attribute__((aligned(32))) uint32_t g_lc4_wp[((8192u + 63u) >> 6)][8];
static __attribute__((aligned(32))) lc5o_t g_lc5_off[((16383u + 15u) & ~15u)];
static __attribute__((aligned(32))) uint16_t g_lc5_wp[((16383u + 15u) & ~15u)];
static uint32_t g_lc3_ncls, g_lc4_ncls, g_lc5_ncls, g_lc5_top;
static uint32_t g_wc_c3_tag, g_wc_c3[8]; static uint8_t g_wc_c3_dirty;
static uint32_t g_wc_c4_tag, g_wc_c4[8]; static uint8_t g_wc_c4_dirty;
static uint32_t g_wc_c3w_tag, g_wc_c3w[8]; static uint8_t g_wc_c3w_dirty;
static uint32_t g_wc_c4w_tag, g_wc_c4w[8]; static uint8_t g_wc_c4w_dirty;
static uint32_t g_wc_c5o_tag, g_wc_c5o[8]; static uint8_t g_wc_c5o_dirty;
static uint32_t g_wc_c5w_tag, g_wc_c5w[8]; static uint8_t g_wc_c5w_dirty;
static __attribute__((aligned(32))) uint32_t g_lw_has[(11520u >> 4)];
static uint32_t g_wc_lhas_tag, g_wc_lhas[8]; static uint8_t g_wc_lhas_dirty;
static __attribute__((aligned(32))) uint32_t g_wc_lwh[4][8]; static uint32_t g_wc_lwh_tag[4], g_wc_lwh_age[4], g_wc_lwh_tick; static uint8_t g_wc_lwh_dirty[4];
static __attribute__((aligned(32))) uint32_t g_wc_lwb[4][8]; static uint32_t g_wc_lwb_tag[4], g_wc_lwb_age[4], g_wc_lwb_tick; static uint8_t g_wc_lwb_dirty[4];
static __attribute__((aligned(32))) uint32_t g_wc_lwn[4][8]; static uint32_t g_wc_lwn_tag[4], g_wc_lwn_age[4], g_wc_lwn_tick; static uint8_t g_wc_lwn_dirty[4];
static __attribute__((aligned(32))) uint32_t g_wc_rlo[4][8]; static uint32_t g_wc_rlo_tag[4], g_wc_rlo_age[4], g_wc_rlo_tick; static uint8_t g_wc_rlo_dirty[4];
static __attribute__((aligned(32))) uint32_t g_wc_lv4[4][8]; static uint32_t g_wc_lv4_tag[4], g_wc_lv4_age[4], g_wc_lv4_tick; static uint8_t g_wc_lv4_dirty[4];
static __attribute__((aligned(32))) uint32_t g_wc_vg4[4][8]; static uint32_t g_wc_vg4_tag[4], g_wc_vg4_age[4], g_wc_vg4_tick;
static __attribute__((aligned(32))) uint32_t g_wc_vh2[2][8]; static uint32_t g_wc_vh2_tag[2], g_wc_vh2_lru;
static __attribute__((aligned(32))) uint32_t g_wc_x2_2[2][8]; static uint32_t g_wc_x2_tag2[2], g_wc_x2_lru;
static __attribute__((aligned(32))) uint32_t g_wc_fa_2[2][8]; static uint32_t g_wc_fa_tag2[2], g_wc_fa_lru;
static __attribute__((aligned(32))) uint32_t g_wc_hp32[8][8]; static uint32_t g_wc_hp32_tag[8], g_wc_hp32_age[8], g_wc_hp32_tick; static uint8_t g_wc_hp32_dirty[8];
static __attribute__((aligned(32))) uint32_t g_wc_act4[4][8]; static uint32_t g_wc_act4_tag[4], g_wc_act4_age[4], g_wc_act4_tick; static uint8_t g_wc_act4_dirty[4];
static __attribute__((aligned(32))) uint32_t g_wc_hpo4[4][8]; static uint32_t g_wc_hpo4_tag[4], g_wc_hpo4_age[4], g_wc_hpo4_tick; static uint8_t g_wc_hpo4_dirty[4];
static __attribute__((aligned(32))) uint32_t g_wc_as4[4][8]; static uint32_t g_wc_as4_tag[4], g_wc_as4_age[4], g_wc_as4_tick;
static uint8_t g_wc_as4_dirty[4];
static uint32_t g_wc_rk_tag, g_wc_rk[8]; static uint8_t g_wc_rk_dirty;
typedef char _al_g_seen[(sizeof(g_seen) % 32u == 0u && sizeof(g_seen) <= (32u << 6u)) ? 1 : -1];
typedef char _al_g_phase[(sizeof(g_phase) % 32u == 0u && sizeof(g_phase) <= (32u << 6u)) ? 1 : -1];
typedef char _al_g_best_phase[(sizeof(g_best_phase) % 32u == 0u && sizeof(g_best_phase) <= (32u << 6u)) ? 1 : -1];
typedef char _al_g_best_valid[(sizeof(g_best_valid) % 32u == 0u && sizeof(g_best_valid) <= (32u << 6u)) ? 1 : -1];
typedef char _al_g_target_phase[(sizeof(g_target_phase) % 32u == 0u && sizeof(g_target_phase) <= (32u << 6u)) ? 1 : -1];
typedef char _al_g_target_valid[(sizeof(g_target_valid) % 32u == 0u && sizeof(g_target_valid) <= (32u << 6u)) ? 1 : -1];
typedef char _al_g_elim_flag[(sizeof(g_elim_flag) % 32u == 0u && sizeof(g_elim_flag) <= (32u << 6u)) ? 1 : -1];
typedef char _al_g_msg_cv_lit[(sizeof(g_msg_cv_lit) % 32u == 0u && sizeof(g_msg_cv_lit) <= (32u << 6u)) ? 1 : -1];
typedef char _al_g_assign[(sizeof(g_assign) % 32u == 0u && sizeof(g_assign) <= (32u << 7u)) ? 1 : -1];
typedef char _al_g_trail_lim[(sizeof(g_trail_lim) % 32u == 0u && sizeof(g_trail_lim) <= (32u << 7u)) ? 1 : -1];
typedef char _al_g_rkind[(sizeof(g_rkind) % 32u == 0u && sizeof(g_rkind) <= (32u << 7u)) ? 1 : -1];
typedef char _lc_pool_build_ok[((1 ? (131072u + 2048u * 16u) : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u)) >= 42000u) ? 1 : -1];
typedef char _eos_pool_fits_u16[((1 ? 131072u : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u)) <= (1 ? 262144u : 65536u)) ? 1 : -1];
typedef char _eos_lcoff_div[(0 == 0 || 0 == 1 || 0 == 3) ? 1 : -1];
typedef char _eos_cls_fits_lw[(32766u <= 65536u) ? 1 : -1];
typedef char _al_g_learnt_tmp[(sizeof(g_learnt_tmp) % 32u == 0u && sizeof(g_learnt_tmp) <= (32u << (1 ? 7u : 9u))) ? 1 : -1];
typedef char _al_g_analyzed[(sizeof(g_analyzed) % 32u == 0u && sizeof(g_analyzed) <= (32u << (1 ? 7u : 9u))) ? 1 : -1];
typedef char _al_g_anl_stamp[(sizeof(g_anl_stamp) % 32u == 0u && sizeof(g_anl_stamp) <= (32u << (1 ? 7u : 9u))) ? 1 : -1];
typedef char _al_g_reason_lo[(sizeof(g_reason_lo) % 32u == 0u && sizeof(g_reason_lo) <= (32u << 10u)) ? 1 : -1];
typedef char _al_g_trail[(sizeof(g_trail) % 32u == 0u && sizeof(g_trail) <= (32u << 10u)) ? 1 : -1];
typedef char _al_g_act[(sizeof(g_act) % 32u == 0u && sizeof(g_act) <= (32u << 10u)) ? 1 : -1];
typedef char _al_g_heap32[(sizeof(g_heap32) % 32u == 0u && sizeof(g_heap32) <= (64u << 10u)) ? 1 : -1];
typedef char _al_g_hpos[(sizeof(g_hpos) % 32u == 0u && sizeof(g_hpos) <= (32u << 10u)) ? 1 : -1];
typedef char _al_g_vmtf_prev[(sizeof(g_vmtf_prev) % 32u == 0u && sizeof(g_vmtf_prev) <= (32u << 10u)) ? 1 : -1];
typedef char _al_g_vmtf_next[(sizeof(g_vmtf_next) % 32u == 0u && sizeof(g_vmtf_next) <= (32u << 10u)) ? 1 : -1];
typedef char _al_g_vmtf_stamp[(sizeof(g_vmtf_stamp) % 32u == 0u && sizeof(g_vmtf_stamp) <= (32u << 10u)) ? 1 : -1];
typedef char _al_g_lc_meta[(sizeof(g_lc_meta) % 32u == 0u && sizeof(g_lc_meta) <= (32u << (1 ? ((32766u + 1u <= 4096u) ? 7u : ((32766u + 1u <= 8192u) ? 8u : ((32766u + 1u <= 16384u) ? 9u : 10u))) : (0 ? 9u : 10u)))) ? 1 : -1];
typedef char _al_g_bin_head[(sizeof(g_bin_head) % 32u == 0u && sizeof(g_bin_head) <= (32u << 11u)) ? 1 : -1];
typedef char _al_g_lw_head[(sizeof(g_lw_head) % 32u == 0u && sizeof(g_lw_head) <= (32u << 11u)) ? 1 : -1];
typedef char _al_g_bin_other[(sizeof(g_bin_other) % 32u == 0u && sizeof(g_bin_other) <= (32u << (1 ? ((16384u <= 8192u) ? 9u : 10u) : 10u))) ? 1 : -1];
typedef char _al_g_bin_next[(sizeof(g_bin_next) % 32u == 0u && sizeof(g_bin_next) <= (32u << (1 ? ((16384u <= 8192u) ? 9u : 10u) : 10u))) ? 1 : -1];
typedef char _al_g_lw_next[(sizeof(g_lw_next) % 32u == 0u && sizeof(g_lw_next) <= (32u << (1 ? ((65536u <= 8192u) ? 9u : ((65536u <= 16384u) ? 10u : ((65536u <= 32768u) ? 11u : 12u))) : (0 ? 11u : 12u)))) ? 1 : -1];
typedef char _al_g_lw_blit[(sizeof(g_lw_blit) % 32u == 0u && sizeof(g_lw_blit) <= (32u << (1 ? ((65536u <= 8192u) ? 9u : ((65536u <= 16384u) ? 10u : ((65536u <= 32768u) ? 11u : 12u))) : (0 ? 11u : 12u)))) ? 1 : -1];
typedef char _al_g_vg_head[(sizeof(g_vg_head) % 32u == 0u && sizeof(g_vg_head) <= (32u << 10u)) ? 1 : -1];
typedef char _arena_fits_mem[((sizeof(g_seen) + sizeof(g_phase) + sizeof(g_best_phase) + sizeof(g_best_valid) + sizeof(g_target_phase) + sizeof(g_target_valid) + sizeof(g_elim_flag) + sizeof(g_msg_cv_lit) + sizeof(g_min_poison) + sizeof(g_min_rem) + sizeof(g_assign) + sizeof(g_trail_lim) + sizeof(g_rkind) + 0u + sizeof(g_learnt_tmp) + sizeof(g_analyzed) + sizeof(g_anl_stamp) + (sizeof(g_level11) + sizeof(g_rsub5)) + sizeof(g_reason_lo) + sizeof(g_trail) + (sizeof(g_act) + sizeof(g_heap32) + sizeof(g_hpos)) + (sizeof(g_vmtf_prev) + sizeof(g_vmtf_next) + sizeof(g_vmtf_stamp)) + sizeof(g_lc_meta) + sizeof(g_bin_head) + sizeof(g_lw_head) + sizeof(g_bin_other) + sizeof(g_bin_next) + sizeof(g_lw_next) + sizeof(g_lw_blit) + (sizeof(g_gx2)+sizeof(g_gx2_ovf)+sizeof(g_ga2)+sizeof(g_ga2_ovf)+sizeof(g_gx4)+sizeof(g_gfa)+sizeof(g_gfa_ovf)) + sizeof(g_vg_head) + sizeof(g_vg_list14) + (sizeof(g_in_heap) + sizeof(g_bin_has)) + (sizeof(g_lc3)+sizeof(g_lc4)+sizeof(g_lc5p)+sizeof(g_lc3_wp)+sizeof(g_lc4_wp)+sizeof(g_lc5_off)+sizeof(g_lc5_wp)) + sizeof(g_lw_has) + (0 ? 8u * (unsigned)(1536u * 2u) : 0u)) <= (((2 == 1) ? 1048576u : 2097152u) - 8192u)) ? 1 : -1];
uint32_t g_out_b0_0, g_out_b0_1, g_out_b0_2, g_out_b0_3, g_out_b0_4, g_out_b0_5, g_out_b0_6, g_out_b0_7;
uint32_t g_out_b0_8, g_out_b0_9, g_out_b0_10, g_out_b0_11, g_out_b0_12, g_out_b0_13, g_out_b0_14, g_out_b0_15;
uint32_t g_out_m1a_0, g_out_m1a_1, g_out_m1a_2, g_out_m1a_3, g_out_m1a_4, g_out_m1a_5, g_out_m1a_6, g_out_m1a_7;
uint32_t g_out_m1a_8, g_out_m1a_9, g_out_m1a_10, g_out_m1a_11, g_out_m1a_12, g_out_m1a_13, g_out_m1a_14, g_out_m1a_15;
uint32_t g_out_m1b_0, g_out_m1b_1, g_out_m1b_2, g_out_m1b_3, g_out_m1b_4, g_out_m1b_5, g_out_m1b_6, g_out_m1b_7;
uint32_t g_out_m1b_8, g_out_m1b_9, g_out_m1b_10, g_out_m1b_11, g_out_m1b_12, g_out_m1b_13, g_out_m1b_14, g_out_m1b_15;
static uint64_t g_b0_hi, g_b0_lo, g_trials_hi, g_trials_lo, g_verify_hi, g_verify_lo;
static uint64_t g_rd_ab6_left, g_wr_ab6_left;
static uint64_t g_rd_ab7_left, g_wr_ab7_left;
static uint64_t g_rd_ab8_left, g_wr_ab8_left;
static uint64_t g_rd_ab9_left, g_wr_ab9_left;
static uint64_t g_rd_ab10_left, g_wr_ab10_left;
static uint64_t g_rd_ab11_left, g_wr_ab11_left;
static uint64_t g_rd_ab12_left, g_wr_ab12_left;
static uint64_t g_rd_ab13_left, g_wr_ab13_left;
static uint64_t g_rd_ab14_left, g_wr_ab14_left;
static uint64_t g_rd_ab15_left, g_wr_ab15_left;
static uint32_t g_nvars, g_ngates;
static uint32_t g_ic_ncls, g_ic_pool_top;
static uint32_t g_lc_ncls, g_lc_pool_top;
static uint32_t g_bin_nslots;
static uint32_t g_trail_top, g_qhead, g_dlevel, g_max_trail, g_best_trail, g_target_trail;
static uint32_t g_act_inc, g_act_inc_q8, g_max_act, g_heap_size;
static uint32_t g_vmtf_head, g_vmtf_tail, g_vmtf_search, g_vmtf_cur_stamp, g_analyzed_len;
static uint32_t g_conflicts, g_propagations, g_decisions, g_restarts, g_wipes;
static uint32_t g_stable_mode, g_switched, g_mode_span, g_mode_next_switch, g_mode_props_start, g_mode_props_limit, g_mode_cnt, g_avg_cnt;
static uint32_t g_sluby_u, g_sluby_v, g_next_srest, g_lbd_fast, g_lbd_slow;
static uint32_t g_focused_rest_next, g_focused_restarts, g_next_reduce;
static uint32_t g_next_rephase, g_rephased, g_rephase_type_idx;
static uint32_t g_randec_left, g_randec_cnt, g_next_randec, g_rand_state;
static uint32_t g_tier1_cur, g_tier2_cur;
static uint32_t g_l0_units_found, g_phase_seed;
static uint32_t g_viv_cursor, g_viv_calls, g_viv_tried, g_viv_str, g_viv_lits_cut, g_viv_bin, g_viv_unit;
static uint64_t g_stat_sum_len, g_stat_sum_lbd;
static uint8_t g_unsat_root, g_trial_abort, g_build_overflow;
static inline __attribute__((unused)) uint32_t rd_g_seen(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_seen[i]; }
static inline __attribute__((unused)) void wr_g_seen(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_seen[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_phase(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_phase[i]; }
static inline __attribute__((unused)) void wr_g_phase(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_phase[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_best_phase(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_best_phase[i]; }
static inline __attribute__((unused)) void wr_g_best_phase(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_best_phase[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_best_valid(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_best_valid[i]; }
static inline __attribute__((unused)) void wr_g_best_valid(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_best_valid[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_target_phase(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_target_phase[i]; }
static inline __attribute__((unused)) void wr_g_target_phase(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_target_phase[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_target_valid(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_target_valid[i]; }
static inline __attribute__((unused)) void wr_g_target_valid(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_target_valid[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_elim_flag(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_elim_flag[i]; }
static inline __attribute__((unused)) void wr_g_elim_flag(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_elim_flag[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_msg_cv_lit(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= (1024u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab6_left--; return g_msg_cv_lit[i]; }
static inline __attribute__((unused)) void wr_g_msg_cv_lit(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= (1024u)) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_msg_cv_lit[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_assign(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= ((11520u >> 4))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab7_left--; return g_assign[i]; }
static inline __attribute__((unused)) void wr_g_assign(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab7_left == 0u || i >= ((11520u >> 4))) { g_trial_abort = 1u; return; } g_wr_ab7_left--; g_assign[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_trail_lim(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab7_left--; return g_trail_lim[i]; }
static inline __attribute__((unused)) void wr_g_trail_lim(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return; } g_wr_ab7_left--; g_trail_lim[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_rkind(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= ((11520u >> 4))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab7_left--; return g_rkind[i]; }
static inline __attribute__((unused)) void wr_g_rkind(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab7_left == 0u || i >= ((11520u >> 4))) { g_trial_abort = 1u; return; } g_wr_ab7_left--; g_rkind[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_learnt_tmp(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab7_left--; return g_learnt_tmp[i]; }
static inline __attribute__((unused)) void wr_g_learnt_tmp(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return; } g_wr_ab7_left--; g_learnt_tmp[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_analyzed(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab7_left--; return g_analyzed[i]; }
static inline __attribute__((unused)) void wr_g_analyzed(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return; } g_wr_ab7_left--; g_analyzed[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_anl_stamp(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab7_left--; return g_anl_stamp[i]; }
static inline __attribute__((unused)) void wr_g_anl_stamp(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return; } g_wr_ab7_left--; g_anl_stamp[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_reason_lo(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_reason_lo[i]; }
static inline __attribute__((unused)) void wr_g_reason_lo(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return; } g_wr_ab10_left--; g_reason_lo[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_trail(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_trail[i]; }
static inline __attribute__((unused)) void wr_g_trail(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return; } g_wr_ab10_left--; g_trail[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_act(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_act[i]; }
static inline __attribute__((unused)) void wr_g_act(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return; } g_wr_ab10_left--; g_act[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_hpos(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_hpos[i]; }
static inline __attribute__((unused)) void wr_g_hpos(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return; } g_wr_ab10_left--; g_hpos[i] = v; }
static __attribute__((aligned(32))) uint32_t g_wc_vp4[4][8]; static uint32_t g_wc_vp4_tag[4], g_wc_vp4_age[4], g_wc_vp4_tick; static uint8_t g_wc_vp4_dirty[4];
static __attribute__((aligned(32))) uint32_t g_wc_vn4[4][8]; static uint32_t g_wc_vn4_tag[4], g_wc_vn4_age[4], g_wc_vn4_tick; static uint8_t g_wc_vn4_dirty[4];
static __attribute__((aligned(32))) uint32_t g_wc_vs4[4][8]; static uint32_t g_wc_vs4_tag[4], g_wc_vs4_age[4], g_wc_vs4_tick; static uint8_t g_wc_vs4_dirty[4];
static inline uint16_t rd_g_vmtf_prev(uint32_t i);
static inline void wr_g_vmtf_prev(uint32_t i, uint16_t v);
static inline uint16_t rd_g_vmtf_next(uint32_t i);
static inline void wr_g_vmtf_next(uint32_t i, uint16_t v);
static inline uint16_t rd_g_vmtf_stamp(uint32_t i);
static inline void wr_g_vmtf_stamp(uint32_t i, uint16_t v);
static inline __attribute__((unused)) uint8_t rd_g_lc_meta(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= ((32766u + 1u))) { g_trial_abort = 1u; return (uint8_t)0; } g_rd_ab10_left--; return g_lc_meta[i]; }
static inline __attribute__((unused)) void wr_g_lc_meta(uint32_t i, uint8_t v) { if (g_trial_abort || g_wr_ab10_left == 0u || i >= ((32766u + 1u))) { g_trial_abort = 1u; return; } g_wr_ab10_left--; g_lc_meta[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_bin_head(uint32_t i) { if (g_trial_abort || g_rd_ab11_left == 0u || i >= ((11520u << 1))) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab11_left--; return g_bin_head[i]; }
static inline __attribute__((unused)) void wr_g_bin_head(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab11_left == 0u || i >= ((11520u << 1))) { g_trial_abort = 1u; return; } g_wr_ab11_left--; g_bin_head[i] = v; }
static inline __attribute__((unused)) lw_t rd_g_lw_head(uint32_t i) { if (g_trial_abort || g_rd_ab11_left == 0u || i >= ((11520u << 1))) { g_trial_abort = 1u; return (lw_t)0; } g_rd_ab11_left--; return g_lw_head[i]; }
static inline __attribute__((unused)) void wr_g_lw_head(uint32_t i, lw_t v) { if (g_trial_abort || g_wr_ab11_left == 0u || i >= ((11520u << 1))) { g_trial_abort = 1u; return; } g_wr_ab11_left--; g_lw_head[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_bin_other(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (16384u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_bin_other[i]; }
static inline __attribute__((unused)) void wr_g_bin_other(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab10_left == 0u || i >= (16384u)) { g_trial_abort = 1u; return; } g_wr_ab10_left--; g_bin_other[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_bin_next(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (16384u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_bin_next[i]; }
static inline __attribute__((unused)) void wr_g_bin_next(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab10_left == 0u || i >= (16384u)) { g_trial_abort = 1u; return; } g_wr_ab10_left--; g_bin_next[i] = v; }
static inline __attribute__((unused)) lw_t rd_g_lw_next(uint32_t i) { if (g_trial_abort || g_rd_ab12_left == 0u || i >= (65536u)) { g_trial_abort = 1u; return (lw_t)0; } g_rd_ab12_left--; return g_lw_next[i]; }
static inline __attribute__((unused)) void wr_g_lw_next(uint32_t i, lw_t v) { if (g_trial_abort || g_wr_ab12_left == 0u || i >= (65536u)) { g_trial_abort = 1u; return; } g_wr_ab12_left--; g_lw_next[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_lw_blit(uint32_t i) { if (g_trial_abort || g_rd_ab12_left == 0u || i >= (65536u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab12_left--; return g_lw_blit[i]; }
static inline __attribute__((unused)) void wr_g_lw_blit(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab12_left == 0u || i >= (65536u)) { g_trial_abort = 1u; return; } g_wr_ab12_left--; g_lw_blit[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_vg_head(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_vg_head[i]; }
static inline __attribute__((unused)) void wr_g_vg_head(uint32_t i, uint16_t v) { if (g_trial_abort || g_wr_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return; } g_wr_ab10_left--; g_vg_head[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_min_poison(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_min_poison[i]; }
static inline __attribute__((unused)) void wr_g_min_poison(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_min_poison[i] = v; }
static inline __attribute__((unused)) uint32_t rd_g_min_rem(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_min_rem[i]; }
static inline __attribute__((unused)) void wr_g_min_rem(uint32_t i, uint32_t v) { if (g_trial_abort || g_wr_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_min_rem[i] = v; }
static inline void div3_u32(uint32_t x, uint32_t *oq, uint32_t *or_) {
uint32_t t = x + (x >> 2);
t += t >> 4;
t += t >> 8;
{ uint32_t q = t >> 2; uint32_t r = x - (q + (q << 1)); if (r >= 3u) { q++; r -= 3u; } if (r >= 3u) { q++; r -= 3u; } *oq = q; *or_ = r; }
}
static inline void div5_u32(uint32_t x, uint32_t *oq, uint32_t *or_) {
uint32_t t = x - (x >> 2);
t += t >> 4;
t += t >> 8;
{ uint32_t q = t >> 2; uint32_t r = x - ((q << 2) + q); if (r >= 5u) { q++; r -= 5u; } if (r >= 5u) { q++; r -= 5u; } *oq = q; *or_ = r; }
}
static inline void div18_u32(uint32_t x, uint32_t *oq, uint32_t *or_) {
uint32_t q9, r9;
div3_u32(x >> 1, &q9, &r9);
{ uint32_t q = q9;
uint32_t q3, r3; div3_u32(q9, &q3, &r3);
q = q3;
{ uint32_t r = x - ((q << 4) + (q << 1)); if (r >= 18u) { q++; r -= 18u; } *oq = q; *or_ = r; }
}
}
static inline void div23_u32(uint32_t x, uint32_t *oq, uint32_t *or_) {
uint32_t t = (x << 10) + (x << 8) + (x << 7) + (x << 4);
uint32_t q = t >> 15;
uint32_t r = x - ((q << 4) + (q << 2) + (q << 1) + q);
if (r >= 23u) { q++; r -= 23u; }
if (r >= 23u) { q++; r -= 23u; }
*oq = q; *or_ = r;
}
static inline void div48_u32(uint32_t x, uint32_t *oq, uint32_t *or_) {
uint32_t q, r;
div3_u32(x >> 4, &q, &r);
*oq = q;
*or_ = (r << 4) | (x & 15u);
}
static inline uint32_t _opt_shl1_32(uint32_t s) {
uint32_t x = 1u;
if (s & 1u) x <<= 1;
if (s & 2u) x <<= 2;
if (s & 4u) x <<= 4;
if (s & 8u) x <<= 8;
if (s & 16u) x <<= 16;
return x;
}
static uint32_t g_mp_dirty[12], g_mr_dirty[12];
static inline uint32_t w8_get_bits_c(const uint32_t w[8], uint32_t bitpos, uint32_t mask, uint32_t nbits) {
uint32_t wi = bitpos >> 5, bo = bitpos & 31u;
uint32_t lo = (wi == 0u) ? w[0] : (wi == 1u) ? w[1] : (wi == 2u) ? w[2] : (wi == 3u) ? w[3]
: (wi == 4u) ? w[4] : (wi == 5u) ? w[5] : (wi == 6u) ? w[6] : w[7];
uint32_t hi = (wi == 0u) ? w[1] : (wi == 1u) ? w[2] : (wi == 2u) ? w[3] : (wi == 3u) ? w[4]
: (wi == 4u) ? w[5] : (wi == 5u) ? w[6] : (wi == 6u) ? w[7] : 0u;
(void)nbits;
if (bo == 0u) return lo & mask;
{
uint32_t a = lo, b = hi, sh = bo, rsh = 32u - bo;
if (sh & 1u) a >>= 1;
if (sh & 2u) a >>= 2;
if (sh & 4u) a >>= 4;
if (sh & 8u) a >>= 8;
if (sh & 16u) a >>= 16;
if (rsh & 1u) b <<= 1;
if (rsh & 2u) b <<= 2;
if (rsh & 4u) b <<= 4;
if (rsh & 8u) b <<= 8;
if (rsh & 16u) b <<= 16;
return (a | b) & mask;
}
}
static inline void w8_set_bits_c(uint32_t w[8], uint32_t bitpos, uint32_t mask, uint32_t val) {
uint32_t wi = bitpos >> 5, bo = bitpos & 31u;
uint32_t v = val & mask;
uint32_t m0 = mask, v0 = v, m1 = mask, v1 = v;
if (bo != 0u) {
uint32_t sh = bo, rsh = 32u - bo;
if (sh & 1u) { m0 <<= 1; v0 <<= 1; }
if (sh & 2u) { m0 <<= 2; v0 <<= 2; }
if (sh & 4u) { m0 <<= 4; v0 <<= 4; }
if (sh & 8u) { m0 <<= 8; v0 <<= 8; }
if (sh & 16u) { m0 <<= 16; v0 <<= 16; }
if (rsh & 1u) { m1 >>= 1; v1 >>= 1; }
if (rsh & 2u) { m1 >>= 2; v1 >>= 2; }
if (rsh & 4u) { m1 >>= 4; v1 >>= 4; }
if (rsh & 8u) { m1 >>= 8; v1 >>= 8; }
if (rsh & 16u) { m1 >>= 16; v1 >>= 16; }
} else { m1 = 0u; v1 = 0u; }
if (wi == 0u) { w[0] = (w[0] & ~m0) | v0; if (m1) w[1] = (w[1] & ~m1) | v1; }
else if (wi == 1u) { w[1] = (w[1] & ~m0) | v0; if (m1) w[2] = (w[2] & ~m1) | v1; }
else if (wi == 2u) { w[2] = (w[2] & ~m0) | v0; if (m1) w[3] = (w[3] & ~m1) | v1; }
else if (wi == 3u) { w[3] = (w[3] & ~m0) | v0; if (m1) w[4] = (w[4] & ~m1) | v1; }
else if (wi == 4u) { w[4] = (w[4] & ~m0) | v0; if (m1) w[5] = (w[5] & ~m1) | v1; }
else if (wi == 5u) { w[5] = (w[5] & ~m0) | v0; if (m1) w[6] = (w[6] & ~m1) | v1; }
else if (wi == 6u) { w[6] = (w[6] & ~m0) | v0; if (m1) w[7] = (w[7] & ~m1) | v1; }
else { w[7] = (w[7] & ~m0) | v0; }
}
static inline uint32_t w8_get_u32(const uint32_t w[8], uint32_t wi) {
uint32_t a0 = (wi & 1u) ? w[1] : w[0], a1 = (wi & 1u) ? w[3] : w[2];
uint32_t a2 = (wi & 1u) ? w[5] : w[4], a3 = (wi & 1u) ? w[7] : w[6];
uint32_t b0 = (wi & 2u) ? a1 : a0, b1 = (wi & 2u) ? a3 : a2;
return (wi & 4u) ? b1 : b0;
}
static inline void w8_set_u32(uint32_t w[8], uint32_t wi, uint32_t v) {
if (wi == 0u) w[0] = v; else if (wi == 1u) w[1] = v;
else if (wi == 2u) w[2] = v; else if (wi == 3u) w[3] = v;
else if (wi == 4u) w[4] = v; else if (wi == 5u) w[5] = v;
else if (wi == 6u) w[6] = v; else w[7] = v;
}
static inline void w8_load(uint32_t dst[8], const uint32_t src[8]) {
dst[0]=src[0]; dst[1]=src[1]; dst[2]=src[2]; dst[3]=src[3];
dst[4]=src[4]; dst[5]=src[5]; dst[6]=src[6]; dst[7]=src[7];
}
static inline void w8_store(uint32_t dst[8], const uint32_t src[8]) {
dst[0]=src[0]; dst[1]=src[1]; dst[2]=src[2]; dst[3]=src[3];
dst[4]=src[4]; dst[5]=src[5]; dst[6]=src[6]; dst[7]=src[7];
}
static uint32_t g_wc_as_tag, g_wc_as[8]; static uint8_t g_wc_as_dirty;
static uint32_t g_wc_tr0_tag, g_wc_tr0[8]; static uint8_t g_wc_tr0_dirty;
static uint32_t g_wc_tr1_tag, g_wc_tr1[8]; static uint8_t g_wc_tr1_dirty;
static uint32_t g_wc_vh_tag;
static uint32_t g_wc_ih_tag, g_wc_ih[8]; static uint8_t g_wc_ih_dirty;
static uint32_t g_wc_bh_tag, g_wc_bh[8]; static uint8_t g_wc_bh_dirty;
static uint32_t g_wc_lv_tag, g_wc_lv[8]; static uint8_t g_wc_lv_dirty;
static uint32_t g_wc_rs_tag, g_wc_rs[8]; static uint8_t g_wc_rs_dirty;
static uint32_t g_wc_lc_tag, g_wc_lc_w0, g_wc_lc_w1, g_wc_lc_w2, g_wc_lc_w3, g_wc_lc_w4, g_wc_lc_w5, g_wc_lc_w6, g_wc_lc_w7;
static uint8_t g_wc_lc_dirty;
static uint32_t g_wc_lw_tag, g_wc_lw_w0, g_wc_lw_w1, g_wc_lw_w2, g_wc_lw_w3, g_wc_lw_w4, g_wc_lw_w5, g_wc_lw_w6, g_wc_lw_w7;
static uint8_t g_wc_lw_dirty, g_wc_mru;
static uint32_t g_wc_l2_tag, g_wc_l2_w0, g_wc_l2_w1, g_wc_l2_w2, g_wc_l2_w3, g_wc_l2_w4, g_wc_l2_w5, g_wc_l2_w6, g_wc_l2_w7;
static uint8_t g_wc_l2_dirty;
static uint32_t g_wc_l3_tag, g_wc_l3_w0, g_wc_l3_w1, g_wc_l3_w2, g_wc_l3_w3, g_wc_l3_w4, g_wc_l3_w5, g_wc_l3_w6, g_wc_l3_w7;
static uint8_t g_wc_l3_dirty;
static uint32_t g_wc_age0, g_wc_age1, g_wc_age2, g_wc_age3, g_wc_tick;
static uint32_t g_wc_vg_tag;
static uint64_t g_wc_ab2_rd_left, g_wc_ab2_wr_left;
static uint64_t g_wc_ab3_rd_left, g_wc_ab3_wr_left;
static uint64_t g_gate_eval_left;
static uint64_t g_lc_pool_ops_left;
static inline int dec_lc_pool_op(void) { if (g_trial_abort || g_lc_pool_ops_left == 0ULL) { g_trial_abort = 1u; return 0; } g_lc_pool_ops_left--; return 1; }
static uint64_t g_rsub_ops_left;
static inline int dec_rsub_op(void) { if (g_trial_abort || g_rsub_ops_left == 0ULL) { g_trial_abort = 1u; return 0; } g_rsub_ops_left--; return 1; }
static uint64_t g_uf_steps_left;
static inline int dec_uf_step(void) { if (g_trial_abort || g_uf_steps_left == 0ULL) { g_trial_abort = 1u; return 0; } g_uf_steps_left--; return 1; }
static uint64_t g_lr_step_left;
static inline int dec_lr_step(void) { if (g_trial_abort || g_lr_step_left == 0ULL) { g_trial_abort = 1u; return 0; } g_lr_step_left--; return 1; }
static uint64_t g_ac_step_left;
static inline int dec_ac_step(void) { if (g_trial_abort || g_ac_step_left == 0ULL) { g_trial_abort = 1u; return 0; } g_ac_step_left--; return 1; }
static uint64_t g_hs_call_left;
static inline int dec_hs_call(void) { if (g_trial_abort || g_hs_call_left == 0ULL) { g_trial_abort = 1u; return 0; } g_hs_call_left--; return 1; }
static uint64_t g_aux_call_left;
static inline int dec_aux_call(void) { if (g_trial_abort || g_aux_call_left == 0ULL) { g_trial_abort = 1u; return 0; } g_aux_call_left--; return 1; }
static inline int dec_lr_step_n(uint32_t n) { if (g_trial_abort || g_lr_step_left < (uint64_t)n) { g_trial_abort = 1u; return 0; } g_lr_step_left -= (uint64_t)n; return 1; }
static inline int dec_wc_ab2_rd(void) { if (g_trial_abort || g_wc_ab2_rd_left == 0ULL) { g_trial_abort = 1u; return 0; } g_wc_ab2_rd_left--; return 1; }
static inline int dec_wc_ab2_wr(void) { if (g_trial_abort || g_wc_ab2_wr_left == 0ULL) { g_trial_abort = 1u; return 0; } g_wc_ab2_wr_left--; return 1; }
static inline int dec_wc_ab3_rd(void) { if (g_trial_abort || g_wc_ab3_rd_left == 0ULL) { g_trial_abort = 1u; return 0; } g_wc_ab3_rd_left--; return 1; }
static inline int dec_wc_ab3_wr(void) { if (g_trial_abort || g_wc_ab3_wr_left == 0ULL) { g_trial_abort = 1u; return 0; } g_wc_ab3_wr_left--; return 1; }
static inline int dec_gate_eval(void) { if (g_trial_abort || g_gate_eval_left == 0ULL) { g_trial_abort = 1u; return 0; } g_gate_eval_left--; return 1; }
static inline uint16_t wc256_get_u16(uint32_t w0, uint32_t w1, uint32_t w2, uint32_t w3,
uint32_t w4, uint32_t w5, uint32_t w6, uint32_t w7, uint32_t lane) {
uint32_t a0 = (lane & 2u) ? w1 : w0;
uint32_t a1 = (lane & 2u) ? w3 : w2;
uint32_t a2 = (lane & 2u) ? w5 : w4;
uint32_t a3 = (lane & 2u) ? w7 : w6;
uint32_t b0 = (lane & 4u) ? a1 : a0;
uint32_t b1 = (lane & 4u) ? a3 : a2;
uint32_t c = (lane & 8u) ? b1 : b0;
return (uint16_t)((lane & 1u) ? (c >> 16) : (c & 0xFFFFu));
}
static inline void wc256_set_u16(uint32_t *w0, uint32_t *w1, uint32_t *w2, uint32_t *w3,
uint32_t *w4, uint32_t *w5, uint32_t *w6, uint32_t *w7, uint32_t lane, uint16_t v) {
uint32_t hi_sel = lane & 1u, s = lane >> 1;
uint32_t mask = hi_sel ? 0x0000FFFFu : 0xFFFF0000u;
uint32_t val = hi_sel ? ((uint32_t)v << 16) : (uint32_t)v;
uint32_t a0 = (s & 1u) ? *w1 : *w0, a1 = (s & 1u) ? *w3 : *w2;
uint32_t a2 = (s & 1u) ? *w5 : *w4, a3 = (s & 1u) ? *w7 : *w6;
uint32_t b0 = (s & 2u) ? a1 : a0, b1 = (s & 2u) ? a3 : a2;
uint32_t c = (s & 4u) ? b1 : b0;
uint32_t nv = (c & mask) | val;
*w0 = (s == 0u) ? nv : *w0; *w1 = (s == 1u) ? nv : *w1;
*w2 = (s == 2u) ? nv : *w2; *w3 = (s == 3u) ? nv : *w3;
*w4 = (s == 4u) ? nv : *w4; *w5 = (s == 5u) ? nv : *w5;
*w6 = (s == 6u) ? nv : *w6; *w7 = (s == 7u) ? nv : *w7;
}
static inline void wc_lc_reset(void); static inline void wc_lc_flush(void); static inline void wc_lw_flush(void); static inline void wc_l2_flush(void); static inline void wc_l3_flush(void); static inline uint16_t rd_g_lc_pool(uint32_t i);
static inline void wc_c3_flush(void) {
if (g_wc_c3_dirty && g_wc_c3_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab11_left == 0u || g_wc_c3_tag >= 1640u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--; w8_store(g_lc3[g_wc_c3_tag], g_wc_c3); g_wc_c3_dirty = 0u;
}
}
static inline void wc_c4_flush(void) {
if (g_wc_c4_dirty && g_wc_c4_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab11_left == 0u || g_wc_c4_tag >= 2048u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--; w8_store(g_lc4[g_wc_c4_tag], g_wc_c4); g_wc_c4_dirty = 0u;
}
}
static inline void wc_c3w_flush(void) {
if (g_wc_c3w_dirty && g_wc_c3w_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab7_left == 0u || g_wc_c3w_tag >= ((8192u + 63u) >> 6)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; w8_store(g_lc3_wp[g_wc_c3w_tag], g_wc_c3w); g_wc_c3w_dirty = 0u;
}
}
static inline void wc_c4w_flush(void) {
if (g_wc_c4w_dirty && g_wc_c4w_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab7_left == 0u || g_wc_c4w_tag >= ((8192u + 63u) >> 6)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; w8_store(g_lc4_wp[g_wc_c4w_tag], g_wc_c4w); g_wc_c4w_dirty = 0u;
}
}
static inline void wc_c5o_flush(void) {
if (g_wc_c5o_dirty && g_wc_c5o_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_c5o_tag << 3, k;
if (g_trial_abort || g_wr_ab11_left == 0u || ob + 7u >= ((16383u + 15u) & ~15u)) { g_trial_abort = 1u; return; }
g_wr_ab11_left--;
for (k = 0u; k < 8u; k++) g_lc5_off[ob + k] = g_wc_c5o[k];
g_wc_c5o_dirty = 0u;
}
}
static inline void wc_c5w_flush(void) {
if (g_wc_c5w_dirty && g_wc_c5w_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_c5w_tag << 4, k;
if (g_trial_abort || g_wr_ab10_left == 0u || ob + 15u >= ((16383u + 15u) & ~15u)) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_lc5_wp[ob+(k<<1)]=(uint16_t)(g_wc_c5w[k]&0xFFFFu); g_lc5_wp[ob+(k<<1)+1u]=(uint16_t)(g_wc_c5w[k]>>16); }
g_wc_c5w_dirty = 0u;
}
}
static inline void lc3_rd(uint32_t s, uint16_t *l0, uint16_t *l1, uint16_t *l2) {
uint32_t wi, lane, bp;
div5_u32(s, &wi, &lane);
if (g_wc_c3_tag != wi) {
wc_c3_flush();
if (g_trial_abort || wi >= 1640u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; *l0=*l1=*l2=0u; return; }
g_rd_ab11_left--; w8_load(g_wc_c3, g_lc3[wi]); g_wc_c3_tag = wi;
}
bp = (lane << 5) + (lane << 3) + (lane << 2) + lane;
*l0 = (uint16_t)w8_get_bits_c(g_wc_c3, bp, 0x7FFFu, 15u);
*l1 = (uint16_t)w8_get_bits_c(g_wc_c3, bp + 15u, 0x7FFFu, 15u);
*l2 = (uint16_t)w8_get_bits_c(g_wc_c3, bp + 30u, 0x7FFFu, 15u);
}
static inline void lc3_wr(uint32_t s, uint16_t l0, uint16_t l1, uint16_t l2) {
uint32_t wi, lane, bp;
div5_u32(s, &wi, &lane);
if (g_wc_c3_tag != wi) {
wc_c3_flush();
if (g_trial_abort || wi >= 1640u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab11_left--; w8_load(g_wc_c3, g_lc3[wi]); g_wc_c3_tag = wi;
}
bp = (lane << 5) + (lane << 3) + (lane << 2) + lane;
w8_set_bits_c(g_wc_c3, bp, 0x7FFFu, l0);
w8_set_bits_c(g_wc_c3, bp + 15u, 0x7FFFu, l1);
w8_set_bits_c(g_wc_c3, bp + 30u, 0x7FFFu, l2);
g_wc_c3_dirty = 1u;
}
static inline void lc4_rd(uint32_t s, uint32_t *is3, uint16_t *l0, uint16_t *l1, uint16_t *l2, uint16_t *l3) {
uint32_t wi = s >> 2, lane = s & 3u, bp;
if (g_wc_c4_tag != wi) {
wc_c4_flush();
if (g_trial_abort || wi >= 2048u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; *is3=0u; *l0=*l1=*l2=*l3=0u; return; }
g_rd_ab11_left--; w8_load(g_wc_c4, g_lc4[wi]); g_wc_c4_tag = wi;
}
bp = (lane << 6) - (lane << 1) - lane;
*l0 = (uint16_t)w8_get_bits_c(g_wc_c4, bp, 0x7FFFu, 15u);
*l1 = (uint16_t)w8_get_bits_c(g_wc_c4, bp + 15u, 0x7FFFu, 15u);
*l2 = (uint16_t)w8_get_bits_c(g_wc_c4, bp + 30u, 0x7FFFu, 15u);
*l3 = (uint16_t)w8_get_bits_c(g_wc_c4, bp + 45u, 0x7FFFu, 15u);
*is3 = w8_get_bits_c(g_wc_c4, bp + 60u, 1u, 1u);
}
static inline void lc4_wr(uint32_t s, uint32_t is3, uint16_t l0, uint16_t l1, uint16_t l2, uint16_t l3) {
uint32_t wi = s >> 2, lane = s & 3u, bp;
if (g_wc_c4_tag != wi) {
wc_c4_flush();
if (g_trial_abort || wi >= 2048u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab11_left--; w8_load(g_wc_c4, g_lc4[wi]); g_wc_c4_tag = wi;
}
bp = (lane << 6) - (lane << 1) - lane;
w8_set_bits_c(g_wc_c4, bp, 0x7FFFu, l0);
w8_set_bits_c(g_wc_c4, bp + 15u, 0x7FFFu, l1);
w8_set_bits_c(g_wc_c4, bp + 30u, 0x7FFFu, l2);
w8_set_bits_c(g_wc_c4, bp + 45u, 0x7FFFu, l3);
w8_set_bits_c(g_wc_c4, bp + 60u, 1u, is3 ? 1u : 0u);
g_wc_c4_dirty = 1u;
}
static inline uint32_t lc3_wp_rd(uint32_t s) {
uint32_t wi = s >> 6;
if (g_wc_c3w_tag != wi) {
wc_c3w_flush();
if (g_trial_abort || wi >= ((8192u + 63u) >> 6) || g_rd_ab7_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab7_left--; w8_load(g_wc_c3w, g_lc3_wp[wi]); g_wc_c3w_tag = wi;
}
return w8_get_bits_c(g_wc_c3w, (s & 63u) << 2, 0xFu, 4u);
}
static inline void lc3_wp_wr(uint32_t s, uint32_t v) {
uint32_t wi = s >> 6;
if (g_wc_c3w_tag != wi) { (void)lc3_wp_rd(s); if (g_trial_abort) return; }
w8_set_bits_c(g_wc_c3w, (s & 63u) << 2, 0xFu, v); g_wc_c3w_dirty = 1u;
}
static inline uint32_t lc4_wp_rd(uint32_t s) {
uint32_t wi = s >> 6;
if (g_wc_c4w_tag != wi) {
wc_c4w_flush();
if (g_trial_abort || wi >= ((8192u + 63u) >> 6) || g_rd_ab7_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab7_left--; w8_load(g_wc_c4w, g_lc4_wp[wi]); g_wc_c4w_tag = wi;
}
return w8_get_bits_c(g_wc_c4w, (s & 63u) << 2, 0xFu, 4u);
}
static inline void lc4_wp_wr(uint32_t s, uint32_t v) {
uint32_t wi = s >> 6;
if (g_wc_c4w_tag != wi) { (void)lc4_wp_rd(s); if (g_trial_abort) return; }
w8_set_bits_c(g_wc_c4w, (s & 63u) << 2, 0xFu, v); g_wc_c4w_dirty = 1u;
}
static inline lc5o_t lc5_off_rd(uint32_t s) {
uint32_t wi = s >> 3;
if (g_wc_c5o_tag != wi) {
uint32_t base = wi << 3, k;
wc_c5o_flush();
if (g_trial_abort || base + 7u >= ((16383u + 15u) & ~15u) || g_rd_ab11_left == 0u) { g_trial_abort = 1u; return 0xFFFFFFFFu; }
g_rd_ab11_left--;
for (k = 0u; k < 8u; k++) g_wc_c5o[k] = g_lc5_off[base + k];
g_wc_c5o_tag = wi;
}
return w8_get_u32(g_wc_c5o, s & 7u);
}
static inline void lc5_off_wr(uint32_t s, lc5o_t v) {
uint32_t wi = s >> 3;
if (g_wc_c5o_tag != wi) { (void)lc5_off_rd(s); if (g_trial_abort) return; }
w8_set_u32(g_wc_c5o, s & 7u, v);
g_wc_c5o_dirty = 1u;
}
static inline uint16_t lc5_wp_rd(uint32_t s) {
uint32_t wi = s >> 4;
if (g_wc_c5w_tag != wi) {
uint32_t base = wi << 4, k;
wc_c5w_flush();
if (g_trial_abort || base + 15u >= ((16383u + 15u) & ~15u) || g_rd_ab10_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab10_left--;
for (k = 0u; k < 8u; k++) g_wc_c5w[k] = (uint32_t)g_lc5_wp[base+(k<<1)] | ((uint32_t)g_lc5_wp[base+(k<<1)+1u] << 16);
g_wc_c5w_tag = wi;
}
return wc256_get_u16(g_wc_c5w[0],g_wc_c5w[1],g_wc_c5w[2],g_wc_c5w[3],g_wc_c5w[4],g_wc_c5w[5],g_wc_c5w[6],g_wc_c5w[7], s & 15u);
}
static inline void lc5_wp_wr(uint32_t s, uint16_t v) {
uint32_t wi = s >> 4;
if (g_wc_c5w_tag != wi) { (void)lc5_wp_rd(s); if (g_trial_abort) return; }
wc256_set_u16(&g_wc_c5w[0],&g_wc_c5w[1],&g_wc_c5w[2],&g_wc_c5w[3],&g_wc_c5w[4],&g_wc_c5w[5],&g_wc_c5w[6],&g_wc_c5w[7], s & 15u, v);
g_wc_c5w_dirty = 1u;
}
static inline uint32_t lc_fetch_clause(uint32_t cid, uint16_t *out, uint32_t max_len) {
if (cid < 8192u) {
uint16_t l0, l1, l2; lc3_rd(cid, &l0, &l1, &l2);
if (max_len < 3u || !dec_lr_step_n(3u)) return 4u;
out[0]=l0; out[1]=l1; out[2]=l2; return 3u;
} else if (cid < (8192u + 8192u)) {
uint32_t is3; uint16_t l0, l1, l2, l3; lc4_rd(cid - 8192u, &is3, &l0, &l1, &l2, &l3);
if (is3) { if (max_len < 3u || !dec_lr_step_n(3u)) return 4u; out[0]=l0; out[1]=l1; out[2]=l2; return 3u; }
if (max_len < 4u || !dec_lr_step_n(4u)) return 5u;
out[0]=l0; out[1]=l1; out[2]=l2; out[3]=l3; return 4u;
} else {
uint32_t s = cid - (8192u + 8192u), off = (uint32_t)lc5_off_rd(s), k = 0u;
if (off == 0xFFFFFFFFu) return 0u;
while (off + k < g_lc5_top) {
uint16_t raw = rd_g_lc_pool(off + k);
if (k < max_len) { if (!dec_lr_step()) return max_len + 1u; out[k] = (uint16_t)(raw & 0x7FFFu); }
k++;
if (raw & 0x8000u) return k;
if (k > max_len) return k;
}
g_trial_abort = 1u; return max_len + 1u;
}
}
static inline void lc_all_flush(void) {
wc_lc_flush(); wc_lw_flush(); wc_l2_flush(); wc_l3_flush();
wc_c3_flush(); wc_c4_flush(); wc_c3w_flush(); wc_c4w_flush(); wc_c5o_flush(); wc_c5w_flush();
}
static inline void lc_all_reset(void) {
wc_lc_reset();
g_wc_c3_tag=0xFFFFFFFFu; g_wc_c3_dirty=0u;
g_wc_c4_tag=0xFFFFFFFFu; g_wc_c4_dirty=0u;
g_wc_c3w_tag=0xFFFFFFFFu; g_wc_c3w_dirty=0u;
g_wc_c4w_tag=0xFFFFFFFFu; g_wc_c4w_dirty=0u;
g_wc_c5o_tag=0xFFFFFFFFu; g_wc_c5o_dirty=0u;
g_wc_c5w_tag=0xFFFFFFFFu; g_wc_c5w_dirty=0u;
}
static inline int get_lw_has(uint32_t l) {
uint32_t wi = l >> 5, widx = wi >> 3;
if (g_trial_abort || wi >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
if (g_wc_lhas_tag != widx) {
uint32_t base = widx << 3, k;
if (g_wc_lhas_dirty && g_wc_lhas_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_lhas_tag << 3;
if (g_wr_ab7_left == 0u || ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
g_wr_ab7_left--; for (k = 0u; k < 8u; k++) g_lw_has[ob + k] = g_wc_lhas[k];
g_wc_lhas_dirty = 0u;
}
if (g_rd_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
g_rd_ab7_left--; for (k = 0u; k < 8u; k++) g_wc_lhas[k] = g_lw_has[base + k];
g_wc_lhas_tag = widx;
}
return (w8_get_u32(g_wc_lhas, wi & 7u) & _opt_shl1_32(l & 31u)) != 0u;
}
static inline void set_lw_has(uint32_t l, int val) {
uint32_t wi = l >> 5, widx = wi >> 3, bit = _opt_shl1_32(l & 31u), cur, nv;
if (g_wc_lhas_tag != widx) { (void)get_lw_has(l); if (g_trial_abort) return; }
cur = w8_get_u32(g_wc_lhas, wi & 7u);
nv = val ? (cur | bit) : (cur & ~bit);
if (nv != cur) { w8_set_u32(g_wc_lhas, wi & 7u, nv); g_wc_lhas_dirty = 1u; }
}
static uint32_t wb4_lwh_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_lwh_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_lwh_age)[k] = 0u; tk = 1u; (g_wc_lwh_tick) = 1u; } if ((g_wc_lwh_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_lwh_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_lwh_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_lwh_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_lwh_age)[0]; vic = 0u; if ((g_wc_lwh_age)[1] < min_a) { min_a = (g_wc_lwh_age)[1]; vic = 1u; } if ((g_wc_lwh_age)[2] < min_a) { min_a = (g_wc_lwh_age)[2]; vic = 2u; } if ((g_wc_lwh_age)[3] < min_a) { vic = 3u; } } if ((g_wc_lwh_dirty)[vic] && (g_wc_lwh_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_lwh_tag)[vic] << 4; if ((g_wr_ab11_left) == 0u || ob + 15u >= ((11520u << 1))) { g_trial_abort = 1u; return 0u; } (g_wr_ab11_left)--; for (k = 0u; k < 8u; k++) { (g_lw_head)[ob+(k<<1)]=(lw_t)((g_wc_lwh)[vic][k]&0xFFFFu); (g_lw_head)[ob+(k<<1)+1u]=(lw_t)((g_wc_lwh)[vic][k]>>16); } (g_wc_lwh_dirty)[vic] = 0u; } base = widx << 4; if ((g_rd_ab11_left) == 0u || base + 15u >= ((11520u << 1))) { g_trial_abort = 1u; return 0u; } (g_rd_ab11_left)--; for (k = 0u; k < 8u; k++) (g_wc_lwh)[vic][k] = (uint32_t)(g_lw_head)[base+(k<<1)] | ((uint32_t)(g_lw_head)[base+(k<<1)+1u] << 16); (g_wc_lwh_tag)[vic] = widx; (g_wc_lwh_age)[vic] = tk; return vic; } static inline uint32_t wb4_lwh_slot(uint32_t widx) { uint32_t tk = ++(g_wc_lwh_tick); if (tk == 0u) { (g_wc_lwh_age)[0]=0u; (g_wc_lwh_age)[1]=0u; (g_wc_lwh_age)[2]=0u; (g_wc_lwh_age)[3]=0u; tk=1u; (g_wc_lwh_tick)=1u; } if ((g_wc_lwh_tag)[0] == widx) { (g_wc_lwh_age)[0] = tk; return 0u; } if ((g_wc_lwh_tag)[1] == widx) { (g_wc_lwh_age)[1] = tk; return 1u; } if ((g_wc_lwh_tag)[2] == widx) { (g_wc_lwh_age)[2] = tk; return 2u; } if ((g_wc_lwh_tag)[3] == widx) { (g_wc_lwh_age)[3] = tk; return 3u; } return wb4_lwh_miss(widx); } static void wb4_lwh_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_lwh_dirty)[sc] && (g_wc_lwh_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_lwh_tag)[sc] << 4; if (g_trial_abort || (g_wr_ab11_left) == 0u || ob + 15u >= ((11520u << 1))) { g_trial_abort = 1u; return; } (g_wr_ab11_left)--; for (k = 0u; k < 8u; k++) { (g_lw_head)[ob+(k<<1)]=(lw_t)((g_wc_lwh)[sc][k]&0xFFFFu); (g_lw_head)[ob+(k<<1)+1u]=(lw_t)((g_wc_lwh)[sc][k]>>16); } (g_wc_lwh_dirty)[sc] = 0u; } } } static inline void wb4_lwh_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_lwh_tag)[sc]=0xFFFFFFFFu; (g_wc_lwh_age)[sc]=0u; (g_wc_lwh_dirty)[sc]=0u; } (g_wc_lwh_tick)=1u; } static inline lw_t wb4_lwh_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= ((11520u << 1))) { g_trial_abort = 1u; return (lw_t)0u; } sc = wb4_lwh_slot(i >> 4); if (g_trial_abort) return (lw_t)0u; return (lw_t)wc256_get_u16((g_wc_lwh)[sc][0],(g_wc_lwh)[sc][1],(g_wc_lwh)[sc][2],(g_wc_lwh)[sc][3],(g_wc_lwh)[sc][4],(g_wc_lwh)[sc][5],(g_wc_lwh)[sc][6],(g_wc_lwh)[sc][7], i & 15u); } static inline void wb4_lwh_wr(uint32_t i, lw_t v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= ((11520u << 1))) { g_trial_abort = 1u; return; } sc = wb4_lwh_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_lwh)[sc][0],&(g_wc_lwh)[sc][1],&(g_wc_lwh)[sc][2],&(g_wc_lwh)[sc][3],&(g_wc_lwh)[sc][4],&(g_wc_lwh)[sc][5],&(g_wc_lwh)[sc][6],&(g_wc_lwh)[sc][7], i & 15u, (uint16_t)v); (g_wc_lwh_dirty)[sc] = 1u; }
static uint32_t wb4_lwb_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_lwb_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_lwb_age)[k] = 0u; tk = 1u; (g_wc_lwb_tick) = 1u; } if ((g_wc_lwb_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_lwb_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_lwb_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_lwb_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_lwb_age)[0]; vic = 0u; if ((g_wc_lwb_age)[1] < min_a) { min_a = (g_wc_lwb_age)[1]; vic = 1u; } if ((g_wc_lwb_age)[2] < min_a) { min_a = (g_wc_lwb_age)[2]; vic = 2u; } if ((g_wc_lwb_age)[3] < min_a) { vic = 3u; } } if ((g_wc_lwb_dirty)[vic] && (g_wc_lwb_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_lwb_tag)[vic] << 4; if ((g_wr_ab12_left) == 0u || ob + 15u >= (65536u)) { g_trial_abort = 1u; return 0u; } (g_wr_ab12_left)--; for (k = 0u; k < 8u; k++) { (g_lw_blit)[ob+(k<<1)]=(uint16_t)((g_wc_lwb)[vic][k]&0xFFFFu); (g_lw_blit)[ob+(k<<1)+1u]=(uint16_t)((g_wc_lwb)[vic][k]>>16); } (g_wc_lwb_dirty)[vic] = 0u; } base = widx << 4; if ((g_rd_ab12_left) == 0u || base + 15u >= (65536u)) { g_trial_abort = 1u; return 0u; } (g_rd_ab12_left)--; for (k = 0u; k < 8u; k++) (g_wc_lwb)[vic][k] = (uint32_t)(g_lw_blit)[base+(k<<1)] | ((uint32_t)(g_lw_blit)[base+(k<<1)+1u] << 16); (g_wc_lwb_tag)[vic] = widx; (g_wc_lwb_age)[vic] = tk; return vic; } static inline uint32_t wb4_lwb_slot(uint32_t widx) { uint32_t tk = ++(g_wc_lwb_tick); if (tk == 0u) { (g_wc_lwb_age)[0]=0u; (g_wc_lwb_age)[1]=0u; (g_wc_lwb_age)[2]=0u; (g_wc_lwb_age)[3]=0u; tk=1u; (g_wc_lwb_tick)=1u; } if ((g_wc_lwb_tag)[0] == widx) { (g_wc_lwb_age)[0] = tk; return 0u; } if ((g_wc_lwb_tag)[1] == widx) { (g_wc_lwb_age)[1] = tk; return 1u; } if ((g_wc_lwb_tag)[2] == widx) { (g_wc_lwb_age)[2] = tk; return 2u; } if ((g_wc_lwb_tag)[3] == widx) { (g_wc_lwb_age)[3] = tk; return 3u; } return wb4_lwb_miss(widx); } static void wb4_lwb_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_lwb_dirty)[sc] && (g_wc_lwb_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_lwb_tag)[sc] << 4; if (g_trial_abort || (g_wr_ab12_left) == 0u || ob + 15u >= (65536u)) { g_trial_abort = 1u; return; } (g_wr_ab12_left)--; for (k = 0u; k < 8u; k++) { (g_lw_blit)[ob+(k<<1)]=(uint16_t)((g_wc_lwb)[sc][k]&0xFFFFu); (g_lw_blit)[ob+(k<<1)+1u]=(uint16_t)((g_wc_lwb)[sc][k]>>16); } (g_wc_lwb_dirty)[sc] = 0u; } } } static inline void wb4_lwb_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_lwb_tag)[sc]=0xFFFFFFFFu; (g_wc_lwb_age)[sc]=0u; (g_wc_lwb_dirty)[sc]=0u; } (g_wc_lwb_tick)=1u; } static inline uint16_t wb4_lwb_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= (65536u)) { g_trial_abort = 1u; return (uint16_t)0u; } sc = wb4_lwb_slot(i >> 4); if (g_trial_abort) return (uint16_t)0u; return (uint16_t)wc256_get_u16((g_wc_lwb)[sc][0],(g_wc_lwb)[sc][1],(g_wc_lwb)[sc][2],(g_wc_lwb)[sc][3],(g_wc_lwb)[sc][4],(g_wc_lwb)[sc][5],(g_wc_lwb)[sc][6],(g_wc_lwb)[sc][7], i & 15u); } static inline void wb4_lwb_wr(uint32_t i, uint16_t v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= (65536u)) { g_trial_abort = 1u; return; } sc = wb4_lwb_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_lwb)[sc][0],&(g_wc_lwb)[sc][1],&(g_wc_lwb)[sc][2],&(g_wc_lwb)[sc][3],&(g_wc_lwb)[sc][4],&(g_wc_lwb)[sc][5],&(g_wc_lwb)[sc][6],&(g_wc_lwb)[sc][7], i & 15u, (uint16_t)v); (g_wc_lwb_dirty)[sc] = 1u; }
static uint32_t wb4_lwn_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_lwn_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_lwn_age)[k] = 0u; tk = 1u; (g_wc_lwn_tick) = 1u; } if ((g_wc_lwn_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_lwn_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_lwn_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_lwn_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_lwn_age)[0]; vic = 0u; if ((g_wc_lwn_age)[1] < min_a) { min_a = (g_wc_lwn_age)[1]; vic = 1u; } if ((g_wc_lwn_age)[2] < min_a) { min_a = (g_wc_lwn_age)[2]; vic = 2u; } if ((g_wc_lwn_age)[3] < min_a) { vic = 3u; } } if ((g_wc_lwn_dirty)[vic] && (g_wc_lwn_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_lwn_tag)[vic] << 4; if ((g_wr_ab12_left) == 0u || ob + 15u >= (65536u)) { g_trial_abort = 1u; return 0u; } (g_wr_ab12_left)--; for (k = 0u; k < 8u; k++) { (g_lw_next)[ob+(k<<1)]=(lw_t)((g_wc_lwn)[vic][k]&0xFFFFu); (g_lw_next)[ob+(k<<1)+1u]=(lw_t)((g_wc_lwn)[vic][k]>>16); } (g_wc_lwn_dirty)[vic] = 0u; } base = widx << 4; if ((g_rd_ab12_left) == 0u || base + 15u >= (65536u)) { g_trial_abort = 1u; return 0u; } (g_rd_ab12_left)--; for (k = 0u; k < 8u; k++) (g_wc_lwn)[vic][k] = (uint32_t)(g_lw_next)[base+(k<<1)] | ((uint32_t)(g_lw_next)[base+(k<<1)+1u] << 16); (g_wc_lwn_tag)[vic] = widx; (g_wc_lwn_age)[vic] = tk; return vic; } static inline uint32_t wb4_lwn_slot(uint32_t widx) { uint32_t tk = ++(g_wc_lwn_tick); if (tk == 0u) { (g_wc_lwn_age)[0]=0u; (g_wc_lwn_age)[1]=0u; (g_wc_lwn_age)[2]=0u; (g_wc_lwn_age)[3]=0u; tk=1u; (g_wc_lwn_tick)=1u; } if ((g_wc_lwn_tag)[0] == widx) { (g_wc_lwn_age)[0] = tk; return 0u; } if ((g_wc_lwn_tag)[1] == widx) { (g_wc_lwn_age)[1] = tk; return 1u; } if ((g_wc_lwn_tag)[2] == widx) { (g_wc_lwn_age)[2] = tk; return 2u; } if ((g_wc_lwn_tag)[3] == widx) { (g_wc_lwn_age)[3] = tk; return 3u; } return wb4_lwn_miss(widx); } static void wb4_lwn_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_lwn_dirty)[sc] && (g_wc_lwn_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_lwn_tag)[sc] << 4; if (g_trial_abort || (g_wr_ab12_left) == 0u || ob + 15u >= (65536u)) { g_trial_abort = 1u; return; } (g_wr_ab12_left)--; for (k = 0u; k < 8u; k++) { (g_lw_next)[ob+(k<<1)]=(lw_t)((g_wc_lwn)[sc][k]&0xFFFFu); (g_lw_next)[ob+(k<<1)+1u]=(lw_t)((g_wc_lwn)[sc][k]>>16); } (g_wc_lwn_dirty)[sc] = 0u; } } } static inline void wb4_lwn_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_lwn_tag)[sc]=0xFFFFFFFFu; (g_wc_lwn_age)[sc]=0u; (g_wc_lwn_dirty)[sc]=0u; } (g_wc_lwn_tick)=1u; } static inline lw_t wb4_lwn_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= (65536u)) { g_trial_abort = 1u; return (lw_t)0u; } sc = wb4_lwn_slot(i >> 4); if (g_trial_abort) return (lw_t)0u; return (lw_t)wc256_get_u16((g_wc_lwn)[sc][0],(g_wc_lwn)[sc][1],(g_wc_lwn)[sc][2],(g_wc_lwn)[sc][3],(g_wc_lwn)[sc][4],(g_wc_lwn)[sc][5],(g_wc_lwn)[sc][6],(g_wc_lwn)[sc][7], i & 15u); } static inline void wb4_lwn_wr(uint32_t i, lw_t v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= (65536u)) { g_trial_abort = 1u; return; } sc = wb4_lwn_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_lwn)[sc][0],&(g_wc_lwn)[sc][1],&(g_wc_lwn)[sc][2],&(g_wc_lwn)[sc][3],&(g_wc_lwn)[sc][4],&(g_wc_lwn)[sc][5],&(g_wc_lwn)[sc][6],&(g_wc_lwn)[sc][7], i & 15u, (uint16_t)v); (g_wc_lwn_dirty)[sc] = 1u; }
static uint32_t wb4_rlo_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_rlo_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_rlo_age)[k] = 0u; tk = 1u; (g_wc_rlo_tick) = 1u; } if ((g_wc_rlo_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_rlo_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_rlo_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_rlo_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_rlo_age)[0]; vic = 0u; if ((g_wc_rlo_age)[1] < min_a) { min_a = (g_wc_rlo_age)[1]; vic = 1u; } if ((g_wc_rlo_age)[2] < min_a) { min_a = (g_wc_rlo_age)[2]; vic = 2u; } if ((g_wc_rlo_age)[3] < min_a) { vic = 3u; } } if ((g_wc_rlo_dirty)[vic] && (g_wc_rlo_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_rlo_tag)[vic] << 4; if ((g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_reason_lo)[ob+(k<<1)]=(uint16_t)((g_wc_rlo)[vic][k]&0xFFFFu); (g_reason_lo)[ob+(k<<1)+1u]=(uint16_t)((g_wc_rlo)[vic][k]>>16); } (g_wc_rlo_dirty)[vic] = 0u; } base = widx << 4; if ((g_rd_ab10_left) == 0u || base + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_rd_ab10_left)--; for (k = 0u; k < 8u; k++) (g_wc_rlo)[vic][k] = (uint32_t)(g_reason_lo)[base+(k<<1)] | ((uint32_t)(g_reason_lo)[base+(k<<1)+1u] << 16); (g_wc_rlo_tag)[vic] = widx; (g_wc_rlo_age)[vic] = tk; return vic; } static inline uint32_t wb4_rlo_slot(uint32_t widx) { uint32_t tk = ++(g_wc_rlo_tick); if (tk == 0u) { (g_wc_rlo_age)[0]=0u; (g_wc_rlo_age)[1]=0u; (g_wc_rlo_age)[2]=0u; (g_wc_rlo_age)[3]=0u; tk=1u; (g_wc_rlo_tick)=1u; } if ((g_wc_rlo_tag)[0] == widx) { (g_wc_rlo_age)[0] = tk; return 0u; } if ((g_wc_rlo_tag)[1] == widx) { (g_wc_rlo_age)[1] = tk; return 1u; } if ((g_wc_rlo_tag)[2] == widx) { (g_wc_rlo_age)[2] = tk; return 2u; } if ((g_wc_rlo_tag)[3] == widx) { (g_wc_rlo_age)[3] = tk; return 3u; } return wb4_rlo_miss(widx); } static void wb4_rlo_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_rlo_dirty)[sc] && (g_wc_rlo_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_rlo_tag)[sc] << 4; if (g_trial_abort || (g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_reason_lo)[ob+(k<<1)]=(uint16_t)((g_wc_rlo)[sc][k]&0xFFFFu); (g_reason_lo)[ob+(k<<1)+1u]=(uint16_t)((g_wc_rlo)[sc][k]>>16); } (g_wc_rlo_dirty)[sc] = 0u; } } } static inline void wb4_rlo_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_rlo_tag)[sc]=0xFFFFFFFFu; (g_wc_rlo_age)[sc]=0u; (g_wc_rlo_dirty)[sc]=0u; } (g_wc_rlo_tick)=1u; } static inline uint16_t wb4_rlo_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0u; } sc = wb4_rlo_slot(i >> 4); if (g_trial_abort) return (uint16_t)0u; return (uint16_t)wc256_get_u16((g_wc_rlo)[sc][0],(g_wc_rlo)[sc][1],(g_wc_rlo)[sc][2],(g_wc_rlo)[sc][3],(g_wc_rlo)[sc][4],(g_wc_rlo)[sc][5],(g_wc_rlo)[sc][6],(g_wc_rlo)[sc][7], i & 15u); } static inline void wb4_rlo_wr(uint32_t i, uint16_t v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= (11520u)) { g_trial_abort = 1u; return; } sc = wb4_rlo_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_rlo)[sc][0],&(g_wc_rlo)[sc][1],&(g_wc_rlo)[sc][2],&(g_wc_rlo)[sc][3],&(g_wc_rlo)[sc][4],&(g_wc_rlo)[sc][5],&(g_wc_rlo)[sc][6],&(g_wc_rlo)[sc][7], i & 15u, (uint16_t)v); (g_wc_rlo_dirty)[sc] = 1u; }
static inline lw_t wc_rd_lwh(uint32_t i) { return wb4_lwh_rd(i); }
static inline void wc_wr_lwh(uint32_t i, lw_t v) { wb4_lwh_wr(i, v); }
static inline uint16_t wc_rd_lwb(uint32_t i) { return wb4_lwb_rd(i); }
static inline void wc_wr_lwb(uint32_t i, uint16_t v) { wb4_lwb_wr(i, v); }
static inline lw_t wc_rd_lwn(uint32_t i) { return wb4_lwn_rd(i); }
static inline void wc_wr_lwn(uint32_t i, lw_t v) { wb4_lwn_wr(i, v); }
static uint32_t wb4_vp4_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_vp4_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_vp4_age)[k] = 0u; tk = 1u; (g_wc_vp4_tick) = 1u; } if ((g_wc_vp4_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_vp4_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_vp4_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_vp4_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_vp4_age)[0]; vic = 0u; if ((g_wc_vp4_age)[1] < min_a) { min_a = (g_wc_vp4_age)[1]; vic = 1u; } if ((g_wc_vp4_age)[2] < min_a) { min_a = (g_wc_vp4_age)[2]; vic = 2u; } if ((g_wc_vp4_age)[3] < min_a) { vic = 3u; } } if ((g_wc_vp4_dirty)[vic] && (g_wc_vp4_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_vp4_tag)[vic] << 4; if ((g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_vmtf_prev)[ob+(k<<1)]=(uint16_t)((g_wc_vp4)[vic][k]&0xFFFFu); (g_vmtf_prev)[ob+(k<<1)+1u]=(uint16_t)((g_wc_vp4)[vic][k]>>16); } (g_wc_vp4_dirty)[vic] = 0u; } base = widx << 4; if ((g_rd_ab10_left) == 0u || base + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_rd_ab10_left)--; for (k = 0u; k < 8u; k++) (g_wc_vp4)[vic][k] = (uint32_t)(g_vmtf_prev)[base+(k<<1)] | ((uint32_t)(g_vmtf_prev)[base+(k<<1)+1u] << 16); (g_wc_vp4_tag)[vic] = widx; (g_wc_vp4_age)[vic] = tk; return vic; } static inline uint32_t wb4_vp4_slot(uint32_t widx) { uint32_t tk = ++(g_wc_vp4_tick); if (tk == 0u) { (g_wc_vp4_age)[0]=0u; (g_wc_vp4_age)[1]=0u; (g_wc_vp4_age)[2]=0u; (g_wc_vp4_age)[3]=0u; tk=1u; (g_wc_vp4_tick)=1u; } if ((g_wc_vp4_tag)[0] == widx) { (g_wc_vp4_age)[0] = tk; return 0u; } if ((g_wc_vp4_tag)[1] == widx) { (g_wc_vp4_age)[1] = tk; return 1u; } if ((g_wc_vp4_tag)[2] == widx) { (g_wc_vp4_age)[2] = tk; return 2u; } if ((g_wc_vp4_tag)[3] == widx) { (g_wc_vp4_age)[3] = tk; return 3u; } return wb4_vp4_miss(widx); } static void wb4_vp4_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_vp4_dirty)[sc] && (g_wc_vp4_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_vp4_tag)[sc] << 4; if (g_trial_abort || (g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_vmtf_prev)[ob+(k<<1)]=(uint16_t)((g_wc_vp4)[sc][k]&0xFFFFu); (g_vmtf_prev)[ob+(k<<1)+1u]=(uint16_t)((g_wc_vp4)[sc][k]>>16); } (g_wc_vp4_dirty)[sc] = 0u; } } } static inline void wb4_vp4_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_vp4_tag)[sc]=0xFFFFFFFFu; (g_wc_vp4_age)[sc]=0u; (g_wc_vp4_dirty)[sc]=0u; } (g_wc_vp4_tick)=1u; } static inline uint16_t wb4_vp4_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0u; } sc = wb4_vp4_slot(i >> 4); if (g_trial_abort) return (uint16_t)0u; return (uint16_t)wc256_get_u16((g_wc_vp4)[sc][0],(g_wc_vp4)[sc][1],(g_wc_vp4)[sc][2],(g_wc_vp4)[sc][3],(g_wc_vp4)[sc][4],(g_wc_vp4)[sc][5],(g_wc_vp4)[sc][6],(g_wc_vp4)[sc][7], i & 15u); } static inline void wb4_vp4_wr(uint32_t i, uint16_t v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= (11520u)) { g_trial_abort = 1u; return; } sc = wb4_vp4_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_vp4)[sc][0],&(g_wc_vp4)[sc][1],&(g_wc_vp4)[sc][2],&(g_wc_vp4)[sc][3],&(g_wc_vp4)[sc][4],&(g_wc_vp4)[sc][5],&(g_wc_vp4)[sc][6],&(g_wc_vp4)[sc][7], i & 15u, (uint16_t)v); (g_wc_vp4_dirty)[sc] = 1u; }
static uint32_t wb4_vn4_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_vn4_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_vn4_age)[k] = 0u; tk = 1u; (g_wc_vn4_tick) = 1u; } if ((g_wc_vn4_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_vn4_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_vn4_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_vn4_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_vn4_age)[0]; vic = 0u; if ((g_wc_vn4_age)[1] < min_a) { min_a = (g_wc_vn4_age)[1]; vic = 1u; } if ((g_wc_vn4_age)[2] < min_a) { min_a = (g_wc_vn4_age)[2]; vic = 2u; } if ((g_wc_vn4_age)[3] < min_a) { vic = 3u; } } if ((g_wc_vn4_dirty)[vic] && (g_wc_vn4_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_vn4_tag)[vic] << 4; if ((g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_vmtf_next)[ob+(k<<1)]=(uint16_t)((g_wc_vn4)[vic][k]&0xFFFFu); (g_vmtf_next)[ob+(k<<1)+1u]=(uint16_t)((g_wc_vn4)[vic][k]>>16); } (g_wc_vn4_dirty)[vic] = 0u; } base = widx << 4; if ((g_rd_ab10_left) == 0u || base + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_rd_ab10_left)--; for (k = 0u; k < 8u; k++) (g_wc_vn4)[vic][k] = (uint32_t)(g_vmtf_next)[base+(k<<1)] | ((uint32_t)(g_vmtf_next)[base+(k<<1)+1u] << 16); (g_wc_vn4_tag)[vic] = widx; (g_wc_vn4_age)[vic] = tk; return vic; } static inline uint32_t wb4_vn4_slot(uint32_t widx) { uint32_t tk = ++(g_wc_vn4_tick); if (tk == 0u) { (g_wc_vn4_age)[0]=0u; (g_wc_vn4_age)[1]=0u; (g_wc_vn4_age)[2]=0u; (g_wc_vn4_age)[3]=0u; tk=1u; (g_wc_vn4_tick)=1u; } if ((g_wc_vn4_tag)[0] == widx) { (g_wc_vn4_age)[0] = tk; return 0u; } if ((g_wc_vn4_tag)[1] == widx) { (g_wc_vn4_age)[1] = tk; return 1u; } if ((g_wc_vn4_tag)[2] == widx) { (g_wc_vn4_age)[2] = tk; return 2u; } if ((g_wc_vn4_tag)[3] == widx) { (g_wc_vn4_age)[3] = tk; return 3u; } return wb4_vn4_miss(widx); } static void wb4_vn4_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_vn4_dirty)[sc] && (g_wc_vn4_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_vn4_tag)[sc] << 4; if (g_trial_abort || (g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_vmtf_next)[ob+(k<<1)]=(uint16_t)((g_wc_vn4)[sc][k]&0xFFFFu); (g_vmtf_next)[ob+(k<<1)+1u]=(uint16_t)((g_wc_vn4)[sc][k]>>16); } (g_wc_vn4_dirty)[sc] = 0u; } } } static inline void wb4_vn4_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_vn4_tag)[sc]=0xFFFFFFFFu; (g_wc_vn4_age)[sc]=0u; (g_wc_vn4_dirty)[sc]=0u; } (g_wc_vn4_tick)=1u; } static inline uint16_t wb4_vn4_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0u; } sc = wb4_vn4_slot(i >> 4); if (g_trial_abort) return (uint16_t)0u; return (uint16_t)wc256_get_u16((g_wc_vn4)[sc][0],(g_wc_vn4)[sc][1],(g_wc_vn4)[sc][2],(g_wc_vn4)[sc][3],(g_wc_vn4)[sc][4],(g_wc_vn4)[sc][5],(g_wc_vn4)[sc][6],(g_wc_vn4)[sc][7], i & 15u); } static inline void wb4_vn4_wr(uint32_t i, uint16_t v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= (11520u)) { g_trial_abort = 1u; return; } sc = wb4_vn4_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_vn4)[sc][0],&(g_wc_vn4)[sc][1],&(g_wc_vn4)[sc][2],&(g_wc_vn4)[sc][3],&(g_wc_vn4)[sc][4],&(g_wc_vn4)[sc][5],&(g_wc_vn4)[sc][6],&(g_wc_vn4)[sc][7], i & 15u, (uint16_t)v); (g_wc_vn4_dirty)[sc] = 1u; }
static uint32_t wb4_vs4_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_vs4_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_vs4_age)[k] = 0u; tk = 1u; (g_wc_vs4_tick) = 1u; } if ((g_wc_vs4_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_vs4_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_vs4_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_vs4_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_vs4_age)[0]; vic = 0u; if ((g_wc_vs4_age)[1] < min_a) { min_a = (g_wc_vs4_age)[1]; vic = 1u; } if ((g_wc_vs4_age)[2] < min_a) { min_a = (g_wc_vs4_age)[2]; vic = 2u; } if ((g_wc_vs4_age)[3] < min_a) { vic = 3u; } } if ((g_wc_vs4_dirty)[vic] && (g_wc_vs4_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_vs4_tag)[vic] << 4; if ((g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_vmtf_stamp)[ob+(k<<1)]=(uint16_t)((g_wc_vs4)[vic][k]&0xFFFFu); (g_vmtf_stamp)[ob+(k<<1)+1u]=(uint16_t)((g_wc_vs4)[vic][k]>>16); } (g_wc_vs4_dirty)[vic] = 0u; } base = widx << 4; if ((g_rd_ab10_left) == 0u || base + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_rd_ab10_left)--; for (k = 0u; k < 8u; k++) (g_wc_vs4)[vic][k] = (uint32_t)(g_vmtf_stamp)[base+(k<<1)] | ((uint32_t)(g_vmtf_stamp)[base+(k<<1)+1u] << 16); (g_wc_vs4_tag)[vic] = widx; (g_wc_vs4_age)[vic] = tk; return vic; } static inline uint32_t wb4_vs4_slot(uint32_t widx) { uint32_t tk = ++(g_wc_vs4_tick); if (tk == 0u) { (g_wc_vs4_age)[0]=0u; (g_wc_vs4_age)[1]=0u; (g_wc_vs4_age)[2]=0u; (g_wc_vs4_age)[3]=0u; tk=1u; (g_wc_vs4_tick)=1u; } if ((g_wc_vs4_tag)[0] == widx) { (g_wc_vs4_age)[0] = tk; return 0u; } if ((g_wc_vs4_tag)[1] == widx) { (g_wc_vs4_age)[1] = tk; return 1u; } if ((g_wc_vs4_tag)[2] == widx) { (g_wc_vs4_age)[2] = tk; return 2u; } if ((g_wc_vs4_tag)[3] == widx) { (g_wc_vs4_age)[3] = tk; return 3u; } return wb4_vs4_miss(widx); } static void wb4_vs4_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_vs4_dirty)[sc] && (g_wc_vs4_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_vs4_tag)[sc] << 4; if (g_trial_abort || (g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_vmtf_stamp)[ob+(k<<1)]=(uint16_t)((g_wc_vs4)[sc][k]&0xFFFFu); (g_vmtf_stamp)[ob+(k<<1)+1u]=(uint16_t)((g_wc_vs4)[sc][k]>>16); } (g_wc_vs4_dirty)[sc] = 0u; } } } static inline void wb4_vs4_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_vs4_tag)[sc]=0xFFFFFFFFu; (g_wc_vs4_age)[sc]=0u; (g_wc_vs4_dirty)[sc]=0u; } (g_wc_vs4_tick)=1u; } static inline uint16_t wb4_vs4_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0u; } sc = wb4_vs4_slot(i >> 4); if (g_trial_abort) return (uint16_t)0u; return (uint16_t)wc256_get_u16((g_wc_vs4)[sc][0],(g_wc_vs4)[sc][1],(g_wc_vs4)[sc][2],(g_wc_vs4)[sc][3],(g_wc_vs4)[sc][4],(g_wc_vs4)[sc][5],(g_wc_vs4)[sc][6],(g_wc_vs4)[sc][7], i & 15u); } static inline void wb4_vs4_wr(uint32_t i, uint16_t v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= (11520u)) { g_trial_abort = 1u; return; } sc = wb4_vs4_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_vs4)[sc][0],&(g_wc_vs4)[sc][1],&(g_wc_vs4)[sc][2],&(g_wc_vs4)[sc][3],&(g_wc_vs4)[sc][4],&(g_wc_vs4)[sc][5],&(g_wc_vs4)[sc][6],&(g_wc_vs4)[sc][7], i & 15u, (uint16_t)v); (g_wc_vs4_dirty)[sc] = 1u; }
static inline uint16_t rd_g_vmtf_prev(uint32_t i) { return wb4_vp4_rd(i); }
static inline void wr_g_vmtf_prev(uint32_t i, uint16_t v) { wb4_vp4_wr(i, v); }
static inline uint16_t rd_g_vmtf_next(uint32_t i) { return wb4_vn4_rd(i); }
static inline void wr_g_vmtf_next(uint32_t i, uint16_t v) { wb4_vn4_wr(i, v); }
static inline uint16_t rd_g_vmtf_stamp(uint32_t i) { return wb4_vs4_rd(i); }
static inline void wr_g_vmtf_stamp(uint32_t i, uint16_t v) { wb4_vs4_wr(i, v); }
static inline uint16_t wc_rd_rlo(uint32_t i) { return wb4_rlo_rd(i); }
static inline void wc_wr_rlo(uint32_t i, uint16_t v) { wb4_rlo_wr(i, v); }
static uint32_t wb4_act4_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_act4_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_act4_age)[k] = 0u; tk = 1u; (g_wc_act4_tick) = 1u; } if ((g_wc_act4_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_act4_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_act4_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_act4_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_act4_age)[0]; vic = 0u; if ((g_wc_act4_age)[1] < min_a) { min_a = (g_wc_act4_age)[1]; vic = 1u; } if ((g_wc_act4_age)[2] < min_a) { min_a = (g_wc_act4_age)[2]; vic = 2u; } if ((g_wc_act4_age)[3] < min_a) { vic = 3u; } } if ((g_wc_act4_dirty)[vic] && (g_wc_act4_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_act4_tag)[vic] << 4; if ((g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_act)[ob+(k<<1)]=(uint16_t)((g_wc_act4)[vic][k]&0xFFFFu); (g_act)[ob+(k<<1)+1u]=(uint16_t)((g_wc_act4)[vic][k]>>16); } (g_wc_act4_dirty)[vic] = 0u; } base = widx << 4; if ((g_rd_ab10_left) == 0u || base + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_rd_ab10_left)--; for (k = 0u; k < 8u; k++) (g_wc_act4)[vic][k] = (uint32_t)(g_act)[base+(k<<1)] | ((uint32_t)(g_act)[base+(k<<1)+1u] << 16); (g_wc_act4_tag)[vic] = widx; (g_wc_act4_age)[vic] = tk; return vic; } static inline uint32_t wb4_act4_slot(uint32_t widx) { uint32_t tk = ++(g_wc_act4_tick); if (tk == 0u) { (g_wc_act4_age)[0]=0u; (g_wc_act4_age)[1]=0u; (g_wc_act4_age)[2]=0u; (g_wc_act4_age)[3]=0u; tk=1u; (g_wc_act4_tick)=1u; } if ((g_wc_act4_tag)[0] == widx) { (g_wc_act4_age)[0] = tk; return 0u; } if ((g_wc_act4_tag)[1] == widx) { (g_wc_act4_age)[1] = tk; return 1u; } if ((g_wc_act4_tag)[2] == widx) { (g_wc_act4_age)[2] = tk; return 2u; } if ((g_wc_act4_tag)[3] == widx) { (g_wc_act4_age)[3] = tk; return 3u; } return wb4_act4_miss(widx); } static void wb4_act4_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_act4_dirty)[sc] && (g_wc_act4_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_act4_tag)[sc] << 4; if (g_trial_abort || (g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_act)[ob+(k<<1)]=(uint16_t)((g_wc_act4)[sc][k]&0xFFFFu); (g_act)[ob+(k<<1)+1u]=(uint16_t)((g_wc_act4)[sc][k]>>16); } (g_wc_act4_dirty)[sc] = 0u; } } } static inline void wb4_act4_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_act4_tag)[sc]=0xFFFFFFFFu; (g_wc_act4_age)[sc]=0u; (g_wc_act4_dirty)[sc]=0u; } (g_wc_act4_tick)=1u; } static inline uint16_t wb4_act4_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0u; } sc = wb4_act4_slot(i >> 4); if (g_trial_abort) return (uint16_t)0u; return (uint16_t)wc256_get_u16((g_wc_act4)[sc][0],(g_wc_act4)[sc][1],(g_wc_act4)[sc][2],(g_wc_act4)[sc][3],(g_wc_act4)[sc][4],(g_wc_act4)[sc][5],(g_wc_act4)[sc][6],(g_wc_act4)[sc][7], i & 15u); } static inline void wb4_act4_wr(uint32_t i, uint16_t v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= (11520u)) { g_trial_abort = 1u; return; } sc = wb4_act4_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_act4)[sc][0],&(g_wc_act4)[sc][1],&(g_wc_act4)[sc][2],&(g_wc_act4)[sc][3],&(g_wc_act4)[sc][4],&(g_wc_act4)[sc][5],&(g_wc_act4)[sc][6],&(g_wc_act4)[sc][7], i & 15u, (uint16_t)v); (g_wc_act4_dirty)[sc] = 1u; }
static uint32_t wb4_hpo4_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_hpo4_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_hpo4_age)[k] = 0u; tk = 1u; (g_wc_hpo4_tick) = 1u; } if ((g_wc_hpo4_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_hpo4_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_hpo4_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_hpo4_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_hpo4_age)[0]; vic = 0u; if ((g_wc_hpo4_age)[1] < min_a) { min_a = (g_wc_hpo4_age)[1]; vic = 1u; } if ((g_wc_hpo4_age)[2] < min_a) { min_a = (g_wc_hpo4_age)[2]; vic = 2u; } if ((g_wc_hpo4_age)[3] < min_a) { vic = 3u; } } if ((g_wc_hpo4_dirty)[vic] && (g_wc_hpo4_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_hpo4_tag)[vic] << 4; if ((g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_hpos)[ob+(k<<1)]=(uint16_t)((g_wc_hpo4)[vic][k]&0xFFFFu); (g_hpos)[ob+(k<<1)+1u]=(uint16_t)((g_wc_hpo4)[vic][k]>>16); } (g_wc_hpo4_dirty)[vic] = 0u; } base = widx << 4; if ((g_rd_ab10_left) == 0u || base + 15u >= (11520u)) { g_trial_abort = 1u; return 0u; } (g_rd_ab10_left)--; for (k = 0u; k < 8u; k++) (g_wc_hpo4)[vic][k] = (uint32_t)(g_hpos)[base+(k<<1)] | ((uint32_t)(g_hpos)[base+(k<<1)+1u] << 16); (g_wc_hpo4_tag)[vic] = widx; (g_wc_hpo4_age)[vic] = tk; return vic; } static inline uint32_t wb4_hpo4_slot(uint32_t widx) { uint32_t tk = ++(g_wc_hpo4_tick); if (tk == 0u) { (g_wc_hpo4_age)[0]=0u; (g_wc_hpo4_age)[1]=0u; (g_wc_hpo4_age)[2]=0u; (g_wc_hpo4_age)[3]=0u; tk=1u; (g_wc_hpo4_tick)=1u; } if ((g_wc_hpo4_tag)[0] == widx) { (g_wc_hpo4_age)[0] = tk; return 0u; } if ((g_wc_hpo4_tag)[1] == widx) { (g_wc_hpo4_age)[1] = tk; return 1u; } if ((g_wc_hpo4_tag)[2] == widx) { (g_wc_hpo4_age)[2] = tk; return 2u; } if ((g_wc_hpo4_tag)[3] == widx) { (g_wc_hpo4_age)[3] = tk; return 3u; } return wb4_hpo4_miss(widx); } static void wb4_hpo4_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_hpo4_dirty)[sc] && (g_wc_hpo4_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_hpo4_tag)[sc] << 4; if (g_trial_abort || (g_wr_ab10_left) == 0u || ob + 15u >= (11520u)) { g_trial_abort = 1u; return; } (g_wr_ab10_left)--; for (k = 0u; k < 8u; k++) { (g_hpos)[ob+(k<<1)]=(uint16_t)((g_wc_hpo4)[sc][k]&0xFFFFu); (g_hpos)[ob+(k<<1)+1u]=(uint16_t)((g_wc_hpo4)[sc][k]>>16); } (g_wc_hpo4_dirty)[sc] = 0u; } } } static inline void wb4_hpo4_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_hpo4_tag)[sc]=0xFFFFFFFFu; (g_wc_hpo4_age)[sc]=0u; (g_wc_hpo4_dirty)[sc]=0u; } (g_wc_hpo4_tick)=1u; } static inline uint16_t wb4_hpo4_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0u; } sc = wb4_hpo4_slot(i >> 4); if (g_trial_abort) return (uint16_t)0u; return (uint16_t)wc256_get_u16((g_wc_hpo4)[sc][0],(g_wc_hpo4)[sc][1],(g_wc_hpo4)[sc][2],(g_wc_hpo4)[sc][3],(g_wc_hpo4)[sc][4],(g_wc_hpo4)[sc][5],(g_wc_hpo4)[sc][6],(g_wc_hpo4)[sc][7], i & 15u); } static inline void wb4_hpo4_wr(uint32_t i, uint16_t v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= (11520u)) { g_trial_abort = 1u; return; } sc = wb4_hpo4_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_hpo4)[sc][0],&(g_wc_hpo4)[sc][1],&(g_wc_hpo4)[sc][2],&(g_wc_hpo4)[sc][3],&(g_wc_hpo4)[sc][4],&(g_wc_hpo4)[sc][5],&(g_wc_hpo4)[sc][6],&(g_wc_hpo4)[sc][7], i & 15u, (uint16_t)v); (g_wc_hpo4_dirty)[sc] = 1u; }
static inline uint16_t wc_rd_act(uint32_t i) { return wb4_act4_rd(i); }
static inline void wc_wr_act(uint32_t i, uint16_t v) { wb4_act4_wr(i, v); }
static uint32_t wc_hp32_miss(uint32_t wi) {
uint32_t k, vic = 0u, min_a, tk = ++g_wc_hp32_tick, base;
if (tk == 0u) { for (k = 0u; k < 8u; k++) g_wc_hp32_age[k] = 0u; tk = 1u; g_wc_hp32_tick = 1u; }
for (k = 0u; k < 8u; k++) if (g_wc_hp32_tag[k] == 0xFFFFFFFFu) { vic = k; break; }
if (k == 8u) {
min_a = g_wc_hp32_age[0]; vic = 0u;
for (k = 1u; k < 8u; k++) if (g_wc_hp32_age[k] < min_a) { min_a = g_wc_hp32_age[k]; vic = k; }
}
if (g_wc_hp32_dirty[vic] && g_wc_hp32_tag[vic] != 0xFFFFFFFFu) {
uint32_t ob = g_wc_hp32_tag[vic] << 3;
if (g_wr_ab11_left == 0u || ob + 7u >= 11520u) { g_trial_abort = 1u; return 0u; }
g_wr_ab11_left--;
for (k = 0u; k < 8u; k++) g_heap32[ob + k] = g_wc_hp32[vic][k];
g_wc_hp32_dirty[vic] = 0u;
}
base = wi << 3;
if (g_rd_ab11_left == 0u || base + 7u >= 11520u) { g_trial_abort = 1u; return 0u; }
g_rd_ab11_left--;
for (k = 0u; k < 8u; k++) g_wc_hp32[vic][k] = g_heap32[base + k];
g_wc_hp32_tag[vic] = wi; g_wc_hp32_age[vic] = tk;
return vic;
}
static inline uint32_t wc_hp32_slot(uint32_t wi) {
uint32_t tk = ++g_wc_hp32_tick;
if (tk == 0u) { uint32_t k; for (k = 0u; k < 8u; k++) g_wc_hp32_age[k] = 0u; tk = 1u; g_wc_hp32_tick = 1u; }
if (g_wc_hp32_tag[0] == wi) { g_wc_hp32_age[0] = tk; return 0u; }
if (g_wc_hp32_tag[1] == wi) { g_wc_hp32_age[1] = tk; return 1u; }
if (g_wc_hp32_tag[2] == wi) { g_wc_hp32_age[2] = tk; return 2u; }
if (g_wc_hp32_tag[3] == wi) { g_wc_hp32_age[3] = tk; return 3u; }
if (g_wc_hp32_tag[4] == wi) { g_wc_hp32_age[4] = tk; return 4u; }
if (g_wc_hp32_tag[5] == wi) { g_wc_hp32_age[5] = tk; return 5u; }
if (g_wc_hp32_tag[6] == wi) { g_wc_hp32_age[6] = tk; return 6u; }
if (g_wc_hp32_tag[7] == wi) { g_wc_hp32_age[7] = tk; return 7u; }
return wc_hp32_miss(wi);
}
static inline uint32_t wc_rd_hp32(uint32_t i) {
uint32_t sc;
if (!dec_wc_ab3_rd() || i >= 11520u) { g_trial_abort = 1u; return 0u; }
sc = wc_hp32_slot(i >> 3);
if (g_trial_abort) return 0u;
return w8_get_u32(g_wc_hp32[sc], i & 7u);
}
static inline void wc_wr_hp32(uint32_t i, uint32_t v) {
uint32_t sc;
if (!dec_wc_ab3_wr() || i >= 11520u) { g_trial_abort = 1u; return; }
sc = wc_hp32_slot(i >> 3);
if (g_trial_abort) return;
w8_set_u32(g_wc_hp32[sc], i & 7u, v);
g_wc_hp32_dirty[sc] = 1u;
}
static void wc_hp32_flush(void) {
uint32_t sc, k;
for (sc = 0u; sc < 8u; sc++) {
if (g_wc_hp32_dirty[sc] && g_wc_hp32_tag[sc] != 0xFFFFFFFFu) {
uint32_t ob = g_wc_hp32_tag[sc] << 3;
if (g_trial_abort || g_wr_ab11_left == 0u || ob + 7u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--;
for (k = 0u; k < 8u; k++) g_heap32[ob + k] = g_wc_hp32[sc][k];
g_wc_hp32_dirty[sc] = 0u;
}
}
}
static inline void wc_hp32_reset(void) {
uint32_t sc; for (sc = 0u; sc < 8u; sc++) { g_wc_hp32_tag[sc]=0xFFFFFFFFu; g_wc_hp32_age[sc]=0u; g_wc_hp32_dirty[sc]=0u; } g_wc_hp32_tick=1u;
}
static inline uint16_t wc_rd_hpo4(uint32_t i) { return wb4_hpo4_rd(i); }
static inline void wc_wr_hpo4(uint32_t i, uint16_t v) { wb4_hpo4_wr(i, v); }
static inline void wc_lw_wb_flush(void) {
uint32_t k;
if (g_wc_lhas_dirty && g_wc_lhas_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_lhas_tag << 3;
if (g_trial_abort || g_wr_ab7_left == 0u || ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; for (k = 0u; k < 8u; k++) g_lw_has[ob + k] = g_wc_lhas[k]; g_wc_lhas_dirty = 0u;
}
wb4_lwh_flush(); wb4_lwb_flush(); wb4_lwn_flush(); wb4_rlo_flush();
wb4_vp4_flush(); wb4_vn4_flush(); wb4_vs4_flush();
wb4_act4_flush();
wc_hp32_flush();
wb4_hpo4_flush();
{ uint32_t s; for (s = 0u; s < 4u; s++) if (g_wc_lv4_dirty[s] && g_wc_lv4_tag[s] != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab9_left == 0u || g_wc_lv4_tag[s] >= 512u) { g_trial_abort = 1u; return; }
g_wr_ab9_left--; w8_store(g_level11[g_wc_lv4_tag[s]], g_wc_lv4[s]); g_wc_lv4_dirty[s] = 0u;
}}
}
static inline void wc_lw_wb_reset(void) {
uint32_t s;
g_wc_lhas_tag=0xFFFFFFFFu; g_wc_lhas_dirty=0u;
wb4_lwh_reset(); wb4_lwb_reset(); wb4_lwn_reset(); wb4_rlo_reset();
wb4_vp4_reset(); wb4_vn4_reset(); wb4_vs4_reset();
for (s = 0u; s < 4u; s++) { g_wc_lv4_tag[s]=0xFFFFFFFFu; g_wc_lv4_age[s]=0u; g_wc_lv4_dirty[s]=0u; g_wc_vg4_tag[s]=0xFFFFFFFFu; g_wc_vg4_age[s]=0u; }
g_wc_lv4_tick=1u; g_wc_vg4_tick=1u;
g_wc_vh2_tag[0]=0xFFFFFFFFu; g_wc_vh2_tag[1]=0xFFFFFFFFu; g_wc_vh2_lru=0u;
g_wc_x2_tag2[0]=0xFFFFFFFFu; g_wc_x2_tag2[1]=0xFFFFFFFFu; g_wc_x2_lru=0u;
g_wc_fa_tag2[0]=0xFFFFFFFFu; g_wc_fa_tag2[1]=0xFFFFFFFFu; g_wc_fa_lru=0u;
wb4_act4_reset();
wc_hp32_reset();
wb4_hpo4_reset();
}
static inline void wc_core_flush(void) {
lc_all_flush();
wc_lw_wb_flush();
{ uint32_t _s, _k; for (_s = 0u; _s < 4u; _s++) if (g_wc_as4_dirty[_s] && g_wc_as4_tag[_s] != 0xFFFFFFFFu) { uint32_t _ob = g_wc_as4_tag[_s] << 3; if (g_trial_abort || g_wr_ab7_left == 0u || _ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; } g_wr_ab7_left--; for (_k = 0u; _k < 8u; _k++) g_assign[_ob + _k] = g_wc_as4[_s][_k]; g_wc_as4_dirty[_s] = 0u; } }
if (g_wc_rk_dirty && g_wc_rk_tag != 0xFFFFFFFFu) { uint32_t _ob = g_wc_rk_tag << 3, _k; if (g_trial_abort || g_wr_ab7_left == 0u || _ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; } g_wr_ab7_left--; for (_k = 0u; _k < 8u; _k++) g_rkind[_ob + _k] = g_wc_rk[_k]; g_wc_rk_dirty = 0u; }
if (g_wc_as_dirty && g_wc_as_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_as_tag << 3, k;
if (g_trial_abort || g_wr_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--;
for (k = 0u; k < 8u; k++) g_assign[base + k] = g_wc_as[k];
g_wc_as_dirty = 0u;
}
if (g_wc_tr0_dirty && g_wc_tr0_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_tr0_tag << 4, k;
if (g_trial_abort || g_wr_ab10_left == 0u || base + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_trail[base+(k<<1)] = (uint16_t)(g_wc_tr0[k]&0xFFFFu); g_trail[base+(k<<1)+1u] = (uint16_t)(g_wc_tr0[k]>>16); }
g_wc_tr0_dirty = 0u;
}
if (g_wc_tr1_dirty && g_wc_tr1_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_tr1_tag << 4, k;
if (g_trial_abort || g_wr_ab10_left == 0u || base + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_trail[base+(k<<1)] = (uint16_t)(g_wc_tr1[k]&0xFFFFu); g_trail[base+(k<<1)+1u] = (uint16_t)(g_wc_tr1[k]>>16); }
g_wc_tr1_dirty = 0u;
}
if (g_wc_ih_dirty && g_wc_ih_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_ih_tag << 3, k;
if (g_trial_abort || g_wr_ab6_left == 0u || base + 7u >= (11520u >> 5)) { g_trial_abort = 1u; return; }
g_wr_ab6_left--;
for (k = 0u; k < 8u; k++) g_in_heap[base + k] = g_wc_ih[k];
g_wc_ih_dirty = 0u;
}
if (g_wc_bh_dirty && g_wc_bh_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_bh_tag << 3, k;
if (g_trial_abort || g_wr_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--;
for (k = 0u; k < 8u; k++) g_bin_has[base + k] = g_wc_bh[k];
g_wc_bh_dirty = 0u;
}
if (g_wc_lv_dirty && g_wc_lv_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab9_left == 0u || g_wc_lv_tag >= 512u) { g_trial_abort = 1u; return; }
g_wr_ab9_left--; w8_store(g_level11[g_wc_lv_tag], g_wc_lv); g_wc_lv_dirty = 0u;
}
if (g_wc_rs_dirty && g_wc_rs_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab8_left == 0u || g_wc_rs_tag >= 256u) { g_trial_abort = 1u; return; }
g_wr_ab8_left--; w8_store(g_rsub5[g_wc_rs_tag], g_wc_rs); g_wc_rs_dirty = 0u;
}
}
static inline void wc_core_reset(void) {
lc_all_reset();
wc_lw_wb_reset();
{ uint32_t _s; for (_s = 0u; _s < 4u; _s++) { g_wc_as4_tag[_s] = 0xFFFFFFFFu; g_wc_as4_dirty[_s] = 0u; g_wc_as4_age[_s] = 0u; } g_wc_as4_tick = 1u; g_wc_rk_tag = 0xFFFFFFFFu; g_wc_rk_dirty = 0u; }
g_wc_as_tag = 0xFFFFFFFFu; g_wc_as_dirty = 0u;
g_wc_tr0_tag = 0xFFFFFFFFu; g_wc_tr0_dirty = 0u;
g_wc_tr1_tag = 0xFFFFFFFFu; g_wc_tr1_dirty = 0u;
g_wc_vh_tag = 0xFFFFFFFFu;
g_wc_vh2_tag[0]=g_wc_vh2_tag[1]=0xFFFFFFFFu;
g_wc_ih_tag = 0xFFFFFFFFu; g_wc_ih_dirty = 0u;
g_wc_bh_tag = 0xFFFFFFFFu; g_wc_bh_dirty = 0u;
g_wc_x2_tag = 0xFFFFFFFFu; g_wc_a2_tag = 0xFFFFFFFFu;
g_wc_x4_tag = 0xFFFFFFFFu; g_wc_fa_tag = 0xFFFFFFFFu;
g_wc_lv_tag = 0xFFFFFFFFu; g_wc_lv_dirty = 0u;
g_wc_rs_tag = 0xFFFFFFFFu; g_wc_rs_dirty = 0u;
}
static inline uint32_t wc_as4_slot(uint32_t widx) {
uint32_t s, vic = 0u, min_a, tk = ++g_wc_as4_tick, k, base;
if (tk == 0u) { for (s = 0u; s < 4u; s++) g_wc_as4_age[s] = 0u; tk = 1u; g_wc_as4_tick = 1u; }
if (g_wc_as4_tag[0] == widx) { g_wc_as4_age[0] = tk; return 0u; }
if (g_wc_as4_tag[1] == widx) { g_wc_as4_age[1] = tk; return 1u; }
if (g_wc_as4_tag[2] == widx) { g_wc_as4_age[2] = tk; return 2u; }
if (g_wc_as4_tag[3] == widx) { g_wc_as4_age[3] = tk; return 3u; }
if (g_wc_as4_tag[0] == 0xFFFFFFFFu) vic = 0u;
else if (g_wc_as4_tag[1] == 0xFFFFFFFFu) vic = 1u;
else if (g_wc_as4_tag[2] == 0xFFFFFFFFu) vic = 2u;
else if (g_wc_as4_tag[3] == 0xFFFFFFFFu) vic = 3u;
else {
min_a = g_wc_as4_age[0]; vic = 0u;
if (g_wc_as4_age[1] < min_a) { min_a = g_wc_as4_age[1]; vic = 1u; }
if (g_wc_as4_age[2] < min_a) { min_a = g_wc_as4_age[2]; vic = 2u; }
if (g_wc_as4_age[3] < min_a) { vic = 3u; }
}
if (g_wc_as4_dirty[vic] && g_wc_as4_tag[vic] != 0xFFFFFFFFu) {
uint32_t ob = g_wc_as4_tag[vic] << 3;
if (g_wr_ab7_left == 0u || ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0u; }
g_wr_ab7_left--; for (k = 0u; k < 8u; k++) g_assign[ob + k] = g_wc_as4[vic][k];
g_wc_as4_dirty[vic] = 0u;
}
base = widx << 3;
if (g_rd_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0u; }
g_rd_ab7_left--; for (k = 0u; k < 8u; k++) g_wc_as4[vic][k] = g_assign[base + k];
g_wc_as4_tag[vic] = widx; g_wc_as4_age[vic] = tk;
return vic;
}
static inline uint32_t wc_rd_g_assign(uint32_t i) {
uint32_t s;
if (!dec_wc_ab2_rd() || i >= (11520u >> 4)) { g_trial_abort = 1u; return 0u; }
s = wc_as4_slot(i >> 3); if (g_trial_abort) return 0u;
return w8_get_u32(g_wc_as4[s], i & 7u);
}
static inline void wc_wr_g_assign(uint32_t i, uint32_t v) {
uint32_t s;
if (!dec_wc_ab2_wr() || i >= (11520u >> 4)) { g_trial_abort = 1u; return; }
s = wc_as4_slot(i >> 3); if (g_trial_abort) return;
w8_set_u32(g_wc_as4[s], i & 7u, v); g_wc_as4_dirty[s] = 1u;
}
static inline uint32_t wc_rd_g_rkind(uint32_t i) {
uint32_t wi = i >> 3;
if (g_trial_abort || i >= (11520u >> 4)) { g_trial_abort = 1u; return 0u; }
if (g_wc_rk_tag != wi) {
uint32_t base = wi << 3, k;
if (g_wc_rk_dirty && g_wc_rk_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_rk_tag << 3;
if (g_wr_ab7_left == 0u || ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0u; }
g_wr_ab7_left--; for (k = 0u; k < 8u; k++) g_rkind[ob + k] = g_wc_rk[k]; g_wc_rk_dirty = 0u;
}
if (g_rd_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0u; }
g_rd_ab7_left--; for (k = 0u; k < 8u; k++) g_wc_rk[k] = g_rkind[base + k]; g_wc_rk_tag = wi;
}
return w8_get_u32(g_wc_rk, i & 7u);
}
static inline void wc_wr_g_rkind(uint32_t i, uint32_t v) {
uint32_t wi = i >> 3;
if (g_wc_rk_tag != wi) { (void)wc_rd_g_rkind(i); if (g_trial_abort) return; }
w8_set_u32(g_wc_rk, i & 7u, v); g_wc_rk_dirty = 1u;
}
static inline void wc_tr0_load(uint32_t widx) {
uint32_t base = widx << 4, k;
if (g_wc_tr0_dirty && g_wc_tr0_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_tr0_tag << 4;
if (g_wr_ab10_left == 0u || ob + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_trail[ob+(k<<1)] = (uint16_t)(g_wc_tr0[k]&0xFFFFu); g_trail[ob+(k<<1)+1u] = (uint16_t)(g_wc_tr0[k]>>16); }
g_wc_tr0_dirty = 0u;
}
if (g_rd_ab10_left == 0u || base + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_rd_ab10_left--;
for (k = 0u; k < 8u; k++) g_wc_tr0[k] = (uint32_t)g_trail[base+(k<<1)] | ((uint32_t)g_trail[base+(k<<1)+1u] << 16);
g_wc_tr0_tag = widx;
}
static inline void wc_tr1_load(uint32_t widx) {
uint32_t base = widx << 4, k;
if (g_wc_tr1_dirty && g_wc_tr1_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_tr1_tag << 4;
if (g_wr_ab10_left == 0u || ob + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_trail[ob+(k<<1)] = (uint16_t)(g_wc_tr1[k]&0xFFFFu); g_trail[ob+(k<<1)+1u] = (uint16_t)(g_wc_tr1[k]>>16); }
g_wc_tr1_dirty = 0u;
}
if (g_rd_ab10_left == 0u || base + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_rd_ab10_left--;
for (k = 0u; k < 8u; k++) g_wc_tr1[k] = (uint32_t)g_trail[base+(k<<1)] | ((uint32_t)g_trail[base+(k<<1)+1u] << 16);
g_wc_tr1_tag = widx;
}
static inline uint16_t wc_rd_g_trail(uint32_t i) {
uint32_t widx = i >> 4, lane = i & 15u;
if (g_trial_abort || i >= 11520u) { g_trial_abort = 1u; return 0u; }
if (g_wc_tr1_tag == widx) return wc256_get_u16(g_wc_tr1[0],g_wc_tr1[1],g_wc_tr1[2],g_wc_tr1[3],g_wc_tr1[4],g_wc_tr1[5],g_wc_tr1[6],g_wc_tr1[7], lane);
if (g_wc_tr0_tag == widx) return wc256_get_u16(g_wc_tr0[0],g_wc_tr0[1],g_wc_tr0[2],g_wc_tr0[3],g_wc_tr0[4],g_wc_tr0[5],g_wc_tr0[6],g_wc_tr0[7], lane);
wc_tr0_load(widx);
if (g_trial_abort) return 0u;
return wc256_get_u16(g_wc_tr0[0],g_wc_tr0[1],g_wc_tr0[2],g_wc_tr0[3],g_wc_tr0[4],g_wc_tr0[5],g_wc_tr0[6],g_wc_tr0[7], lane);
}
static inline void wc_wr_g_trail(uint32_t i, uint16_t v) {
uint32_t widx = i >> 4, lane = i & 15u;
if (g_trial_abort || i >= 11520u) { g_trial_abort = 1u; return; }
if (g_wc_tr0_tag == widx) {
wc256_set_u16(&g_wc_tr0[0],&g_wc_tr0[1],&g_wc_tr0[2],&g_wc_tr0[3],&g_wc_tr0[4],&g_wc_tr0[5],&g_wc_tr0[6],&g_wc_tr0[7], lane, v);
g_wc_tr0_dirty = 1u; return;
}
if (g_wc_tr1_tag != widx) { wc_tr1_load(widx); if (g_trial_abort) return; }
wc256_set_u16(&g_wc_tr1[0],&g_wc_tr1[1],&g_wc_tr1[2],&g_wc_tr1[3],&g_wc_tr1[4],&g_wc_tr1[5],&g_wc_tr1[6],&g_wc_tr1[7], lane, v);
g_wc_tr1_dirty = 1u;
}
static inline uint16_t wc_rd_g_vg_head(uint32_t i) {
uint32_t widx = i >> 4, s;
if (!dec_wc_ab2_rd() || i >= 11520u) { g_trial_abort = 1u; return 0u; }
if (g_wc_vh2_tag[0] == widx) { s = 0u; g_wc_vh2_lru = 1u; }
else if (g_wc_vh2_tag[1] == widx) { s = 1u; g_wc_vh2_lru = 0u; }
else {
uint32_t base = widx << 4, k;
s = g_wc_vh2_lru; g_wc_vh2_lru ^= 1u;
if (g_rd_ab10_left == 0u || base + 15u >= 11520u) { g_trial_abort = 1u; return 0u; }
g_rd_ab10_left--;
for (k = 0u; k < 8u; k++) g_wc_vh2[s][k] = (uint32_t)g_vg_head[base+(k<<1)] | ((uint32_t)g_vg_head[base+(k<<1)+1u] << 16);
g_wc_vh2_tag[s] = widx;
}
return wc256_get_u16(g_wc_vh2[s][0],g_wc_vh2[s][1],g_wc_vh2[s][2],g_wc_vh2[s][3],g_wc_vh2[s][4],g_wc_vh2[s][5],g_wc_vh2[s][6],g_wc_vh2[s][7], i & 15u);
}
static inline void wc_wr_g_vg_head(uint32_t i, uint16_t v) {
if (g_trial_abort || g_wr_ab10_left == 0u || i >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--; g_vg_head[i] = v;
g_wc_vh2_tag[0] = 0xFFFFFFFFu; g_wc_vh2_tag[1] = 0xFFFFFFFFu;
}
static inline int get_in_heap(uint32_t v) {
uint32_t wi = v >> 5, widx = wi >> 3;
if (g_trial_abort || wi >= (11520u >> 5)) { g_trial_abort = 1u; return 0; }
if (g_wc_ih_tag != widx) {
uint32_t base = widx << 3, k;
if (g_wc_ih_dirty && g_wc_ih_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_ih_tag << 3;
if (g_wr_ab6_left == 0u || ob + 7u >= (11520u >> 5)) { g_trial_abort = 1u; return 0; }
g_wr_ab6_left--; for (k = 0u; k < 8u; k++) g_in_heap[ob + k] = g_wc_ih[k];
g_wc_ih_dirty = 0u;
}
if (g_rd_ab6_left == 0u || base + 7u >= (11520u >> 5)) { g_trial_abort = 1u; return 0; }
g_rd_ab6_left--; for (k = 0u; k < 8u; k++) g_wc_ih[k] = g_in_heap[base + k];
g_wc_ih_tag = widx;
}
return (w8_get_u32(g_wc_ih, wi & 7u) & _opt_shl1_32(v & 31u)) != 0u;
}
static inline void set_in_heap(uint32_t v, int val) {
uint32_t wi = v >> 5, widx = wi >> 3, bit = _opt_shl1_32(v & 31u), cur;
if (g_wc_ih_tag != widx) { (void)get_in_heap(v); if (g_trial_abort) return; }
cur = w8_get_u32(g_wc_ih, wi & 7u);
{ uint32_t nv = val ? (cur | bit) : (cur & ~bit); if (nv != cur) { w8_set_u32(g_wc_ih, wi & 7u, nv); g_wc_ih_dirty = 1u; } }
}
static inline int get_bin_has(uint32_t l) {
uint32_t wi = l >> 5, widx = wi >> 3;
if (g_trial_abort || wi >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
if (g_wc_bh_tag != widx) {
uint32_t base = widx << 3, k;
if (g_wc_bh_dirty && g_wc_bh_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_bh_tag << 3;
if (g_wr_ab7_left == 0u || ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
g_wr_ab7_left--; for (k = 0u; k < 8u; k++) g_bin_has[ob + k] = g_wc_bh[k];
g_wc_bh_dirty = 0u;
}
if (g_rd_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
g_rd_ab7_left--; for (k = 0u; k < 8u; k++) g_wc_bh[k] = g_bin_has[base + k];
g_wc_bh_tag = widx;
}
return (w8_get_u32(g_wc_bh, wi & 7u) & _opt_shl1_32(l & 31u)) != 0u;
}
static inline void set_bin_has(uint32_t l, int val) {
uint32_t wi = l >> 5, widx = wi >> 3, bit = _opt_shl1_32(l & 31u), cur;
if (g_wc_bh_tag != widx) { (void)get_bin_has(l); if (g_trial_abort) return; }
cur = w8_get_u32(g_wc_bh, wi & 7u);
{ uint32_t nv = val ? (cur | bit) : (cur & ~bit); if (nv != cur) { w8_set_u32(g_wc_bh, wi & 7u, nv); g_wc_bh_dirty = 1u; } }
}
static uint32_t wc_lv4_miss(uint32_t wi) {
uint32_t vic = 0u, min_a, tk = ++g_wc_lv4_tick, k;
if (tk == 0u) { for (k = 0u; k < 4u; k++) g_wc_lv4_age[k] = 0u; tk = 1u; g_wc_lv4_tick = 1u; }
if (g_wc_lv4_tag[0] == 0xFFFFFFFFu) vic = 0u;
else if (g_wc_lv4_tag[1] == 0xFFFFFFFFu) vic = 1u;
else if (g_wc_lv4_tag[2] == 0xFFFFFFFFu) vic = 2u;
else if (g_wc_lv4_tag[3] == 0xFFFFFFFFu) vic = 3u;
else {
min_a = g_wc_lv4_age[0]; vic = 0u;
if (g_wc_lv4_age[1] < min_a) { min_a = g_wc_lv4_age[1]; vic = 1u; }
if (g_wc_lv4_age[2] < min_a) { min_a = g_wc_lv4_age[2]; vic = 2u; }
if (g_wc_lv4_age[3] < min_a) { vic = 3u; }
}
if (g_wc_lv4_dirty[vic] && g_wc_lv4_tag[vic] != 0xFFFFFFFFu) {
if (g_wr_ab9_left == 0u) { g_trial_abort = 1u; return 0u; }
g_wr_ab9_left--; w8_store(g_level11[g_wc_lv4_tag[vic]], g_wc_lv4[vic]); g_wc_lv4_dirty[vic] = 0u;
}
if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab9_left--; w8_load(g_wc_lv4[vic], g_level11[wi]); g_wc_lv4_tag[vic] = wi; g_wc_lv4_age[vic] = tk;
return vic;
}
static inline uint32_t wc_lv4_slot(uint32_t wi) {
uint32_t tk = ++g_wc_lv4_tick;
if (tk == 0u) { g_wc_lv4_age[0]=g_wc_lv4_age[1]=g_wc_lv4_age[2]=g_wc_lv4_age[3]=0u; tk=1u; g_wc_lv4_tick=1u; }
if (g_wc_lv4_tag[0] == wi) { g_wc_lv4_age[0] = tk; return 0u; }
if (g_wc_lv4_tag[1] == wi) { g_wc_lv4_age[1] = tk; return 1u; }
if (g_wc_lv4_tag[2] == wi) { g_wc_lv4_age[2] = tk; return 2u; }
if (g_wc_lv4_tag[3] == wi) { g_wc_lv4_age[3] = tk; return 3u; }
return wc_lv4_miss(wi);
}
static inline uint16_t rd_g_level(uint32_t v) {
uint32_t wi, lane, bp, s;
if (!dec_wc_ab2_rd() || v >= 11520u) { g_trial_abort = 1u; return 0u; }
div23_u32(v, &wi, &lane);
if (wi >= 512u) { g_trial_abort = 1u; return 0u; }
s = wc_lv4_slot(wi);
if (g_trial_abort) return 0u;
bp = (lane << 3) + (lane << 1) + lane;
return (uint16_t)w8_get_bits_c(g_wc_lv4[s], bp, 0x7FFu, 11u);
}
static inline void wr_g_level(uint32_t v, uint16_t val) {
uint32_t wi, lane, bp, s;
if (!dec_wc_ab2_wr() || v >= 11520u) { g_trial_abort = 1u; return; }
div23_u32(v, &wi, &lane);
if (wi >= 512u) { g_trial_abort = 1u; return; }
s = wc_lv4_slot(wi);
if (g_trial_abort) return;
bp = (lane << 3) + (lane << 1) + lane;
w8_set_bits_c(g_wc_lv4[s], bp, 0x7FFu, (uint32_t)val);
g_wc_lv4_dirty[s] = 1u;
}
static inline uint8_t rd_g_reason_sub(uint32_t v) {
uint32_t wi, lane, bp;
if (!dec_rsub_op() || v >= 11520u) { g_trial_abort = 1u; return 0u; }
div48_u32(v, &wi, &lane);
if (wi >= 256u) { g_trial_abort = 1u; return 0u; }
if (g_wc_rs_tag != wi) {
if (g_wc_rs_dirty && g_wc_rs_tag != 0xFFFFFFFFu) {
if (g_wr_ab8_left == 0u) { g_trial_abort = 1u; return 0u; }
g_wr_ab8_left--; w8_store(g_rsub5[g_wc_rs_tag], g_wc_rs); g_wc_rs_dirty = 0u;
}
if (g_rd_ab8_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab8_left--; w8_load(g_wc_rs, g_rsub5[wi]); g_wc_rs_tag = wi;
}
bp = (lane << 2) + lane;
return (uint8_t)w8_get_bits_c(g_wc_rs, bp, 0x1Fu, 5u);
}
static inline void wr_g_reason_sub(uint32_t v, uint8_t val) {
uint32_t wi, lane, bp;
if (!dec_rsub_op() || v >= 11520u) { g_trial_abort = 1u; return; }
div48_u32(v, &wi, &lane);
if (wi >= 256u) { g_trial_abort = 1u; return; }
if (g_wc_rs_tag != wi) {
if (g_wc_rs_dirty && g_wc_rs_tag != 0xFFFFFFFFu) {
if (g_wr_ab8_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab8_left--; w8_store(g_rsub5[g_wc_rs_tag], g_wc_rs); g_wc_rs_dirty = 0u;
}
if (g_rd_ab8_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab8_left--; w8_load(g_wc_rs, g_rsub5[wi]); g_wc_rs_tag = wi;
}
bp = (lane << 2) + lane;
w8_set_bits_c(g_wc_rs, bp, 0x1Fu, (uint32_t)val);
g_wc_rs_dirty = 1u;
}
static inline uint16_t b_rd_g0(uint32_t i) { return rd_g_lw_next(i); }
static inline void b_wr_g0(uint32_t i, uint16_t v) { wr_g_lw_next(i, v); }
static inline uint16_t b_rd_g1(uint32_t i) { return rd_g_lw_blit(i); }
static inline void b_wr_g1(uint32_t i, uint16_t v) { wr_g_lw_blit(i, v); }
static inline uint16_t b_rd_g2(uint32_t i) { return rd_g_bin_other(i); }
static inline void b_wr_g2(uint32_t i, uint16_t v) { wr_g_bin_other(i, v); }
static inline uint16_t b_rd_g3(uint32_t i) { return rd_g_bin_next(i); }
static inline void b_wr_g3(uint32_t i, uint16_t v) { wr_g_bin_next(i, v); }
static inline uint16_t b_rd_g4(uint32_t i) { return rd_g_bin_head(i); }
static inline void b_wr_g4(uint32_t i, uint16_t v) { wr_g_bin_head(i, v); }
static inline void gpk_wr_x2(uint32_t idx, uint16_t a, uint16_t b, uint16_t c) {
uint32_t wi, lane, bp, tmp[8];
if (idx >= ((1024u + 64u) * 5u)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
div5_u32(idx, &wi, &lane);
bp = (lane << 5) + (lane << 3) + (lane << 2) + lane;
if (wi < 1024u) {
if (g_wr_ab10_left == 0u || g_rd_ab10_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab10_left--; g_wr_ab10_left--;
w8_load(tmp, g_gx2[wi]);
w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b); w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c);
w8_store(g_gx2[wi], tmp);
} else {
uint32_t oi = wi - 1024u;
if (g_wr_ab6_left == 0u || g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab6_left--; g_wr_ab6_left--;
w8_load(tmp, g_gx2_ovf[oi]);
w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b); w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c);
w8_store(g_gx2_ovf[oi], tmp);
}
}
static inline void gpk_wr_a2(uint32_t idx, uint16_t a, uint16_t b, uint16_t c) {
uint32_t wi, lane, bp, tmp[8];
if (idx >= ((128u + 64u) * 5u)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
div5_u32(idx, &wi, &lane);
bp = (lane << 5) + (lane << 3) + (lane << 2) + lane;
if (wi < 128u) {
if (g_wr_ab7_left == 0u || g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab7_left--; g_wr_ab7_left--;
w8_load(tmp, g_ga2[wi]);
w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b); w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c);
w8_store(g_ga2[wi], tmp);
} else {
uint32_t oi = wi - 128u;
if (g_wr_ab6_left == 0u || g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab6_left--; g_wr_ab6_left--;
w8_load(tmp, g_ga2_ovf[oi]);
w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b); w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c);
w8_store(g_ga2_ovf[oi], tmp);
}
}
static inline void gpk_wr_x4(uint32_t idx, uint32_t is_lm, uint16_t a, uint16_t b, uint16_t c, uint16_t d) {
uint32_t wi = idx >> 2, lane = idx & 3u, bp, tmp[8];
if (idx >= (256u * 4u)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
bp = (lane << 6) - (lane << 1) - lane;
if (g_wr_ab8_left == 0u || g_rd_ab8_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab8_left--; g_wr_ab8_left--;
w8_load(tmp, g_gx4[wi]);
w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b);
w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_set_bits_c(tmp, bp + 45u, 0x7FFFu, d);
w8_set_bits_c(tmp, bp + 60u, 1u, is_lm ? 1u : 0u);
w8_store(g_gx4[wi], tmp);
}
static inline void gpk_wr_fa(uint32_t idx, uint16_t a, uint16_t b, uint16_t c, uint16_t d, uint16_t e) {
uint32_t wi, lane, bp, tmp[8];
if (idx >= ((1024u + 256u) * 3u)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
div3_u32(idx, &wi, &lane);
bp = (lane << 6) + (lane << 3) + (lane << 1) + lane;
if (wi < 1024u) {
if (g_wr_ab10_left == 0u || g_rd_ab10_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab10_left--; g_wr_ab10_left--;
w8_load(tmp, g_gfa[wi]);
w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b);
w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_set_bits_c(tmp, bp + 45u, 0x7FFFu, d);
w8_set_bits_c(tmp, bp + 60u, 0x7FFFu, e);
w8_store(g_gfa[wi], tmp);
} else {
uint32_t oi = wi - 1024u;
if (g_wr_ab8_left == 0u || g_rd_ab8_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab8_left--; g_wr_ab8_left--;
w8_load(tmp, g_gfa_ovf[oi]);
w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b);
w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_set_bits_c(tmp, bp + 45u, 0x7FFFu, d);
w8_set_bits_c(tmp, bp + 60u, 0x7FFFu, e);
w8_store(g_gfa_ovf[oi], tmp);
}
}
static inline void gpk_rd_x2(uint32_t idx, uint16_t *a, uint16_t *b, uint16_t *c) {
uint32_t wi, lane, bp, s;
if (!dec_wc_ab2_rd()) { *a=*b=*c=0u; return; }
div5_u32(idx, &wi, &lane);
if (g_wc_x2_tag2[0] == wi) { s = 0u; g_wc_x2_lru = 1u; }
else if (g_wc_x2_tag2[1] == wi) { s = 1u; g_wc_x2_lru = 0u; }
else {
s = g_wc_x2_lru; g_wc_x2_lru ^= 1u;
if (wi < 1024u) {
if (g_trial_abort || g_rd_ab10_left == 0u) { g_trial_abort = 1u; *a=*b=*c=0u; return; }
g_rd_ab10_left--; w8_load(g_wc_x2_2[s], g_gx2[wi]);
} else {
uint32_t oi = wi - 1024u;
if (g_trial_abort || oi >= 64u || g_rd_ab6_left == 0u) { g_trial_abort = 1u; *a=*b=*c=0u; return; }
g_rd_ab6_left--; w8_load(g_wc_x2_2[s], g_gx2_ovf[oi]);
}
g_wc_x2_tag2[s] = wi;
}
bp = (lane << 5) + (lane << 3) + (lane << 2) + lane;
*a = (uint16_t)w8_get_bits_c(g_wc_x2_2[s], bp, 0x7FFFu, 15u);
*b = (uint16_t)w8_get_bits_c(g_wc_x2_2[s], bp + 15u, 0x7FFFu, 15u);
*c = (uint16_t)w8_get_bits_c(g_wc_x2_2[s], bp + 30u, 0x7FFFu, 15u);
}
static inline void gpk_rd_a2(uint32_t idx, uint16_t *a, uint16_t *b, uint16_t *c) {
uint32_t wi, lane, bp;
div5_u32(idx, &wi, &lane);
if (g_wc_a2_tag != wi) {
if (wi < 128u) {
if (g_trial_abort || g_rd_ab7_left == 0u) { g_trial_abort = 1u; *a=*b=*c=0u; return; }
g_rd_ab7_left--; w8_load(g_wc_a2, g_ga2[wi]);
} else {
uint32_t oi = wi - 128u;
if (g_trial_abort || oi >= 64u || g_rd_ab6_left == 0u) { g_trial_abort = 1u; *a=*b=*c=0u; return; }
g_rd_ab6_left--; w8_load(g_wc_a2, g_ga2_ovf[oi]);
}
g_wc_a2_tag = wi;
}
bp = (lane << 5) + (lane << 3) + (lane << 2) + lane;
*a = (uint16_t)w8_get_bits_c(g_wc_a2, bp, 0x7FFFu, 15u);
*b = (uint16_t)w8_get_bits_c(g_wc_a2, bp + 15u, 0x7FFFu, 15u);
*c = (uint16_t)w8_get_bits_c(g_wc_a2, bp + 30u, 0x7FFFu, 15u);
}
static inline void gpk_rd_x4(uint32_t idx, uint32_t *is_lm, uint16_t *a, uint16_t *b, uint16_t *c, uint16_t *d) {
uint32_t wi = idx >> 2, lane = idx & 3u, bp;
if (g_wc_x4_tag != wi) {
if (g_trial_abort || wi >= 256u || g_rd_ab8_left == 0u) { g_trial_abort = 1u; *is_lm=0u; *a=*b=*c=*d=0u; return; }
g_rd_ab8_left--; w8_load(g_wc_x4, g_gx4[wi]);
g_wc_x4_tag = wi;
}
bp = (lane << 6) - (lane << 1) - lane;
*a = (uint16_t)w8_get_bits_c(g_wc_x4, bp, 0x7FFFu, 15u);
*b = (uint16_t)w8_get_bits_c(g_wc_x4, bp + 15u, 0x7FFFu, 15u);
*c = (uint16_t)w8_get_bits_c(g_wc_x4, bp + 30u, 0x7FFFu, 15u);
*d = (uint16_t)w8_get_bits_c(g_wc_x4, bp + 45u, 0x7FFFu, 15u);
*is_lm = w8_get_bits_c(g_wc_x4, bp + 60u, 1u, 1u);
}
static inline void gpk_rd_fa(uint32_t idx, uint16_t *a, uint16_t *b, uint16_t *c, uint16_t *d, uint16_t *e) {
uint32_t wi, lane, bp, s;
if (!dec_wc_ab2_rd()) { *a=*b=*c=*d=*e=0u; return; }
div3_u32(idx, &wi, &lane);
if (g_wc_fa_tag2[0] == wi) { s = 0u; g_wc_fa_lru = 1u; }
else if (g_wc_fa_tag2[1] == wi) { s = 1u; g_wc_fa_lru = 0u; }
else {
s = g_wc_fa_lru; g_wc_fa_lru ^= 1u;
if (wi < 1024u) {
if (g_trial_abort || g_rd_ab10_left == 0u) { g_trial_abort = 1u; *a=*b=*c=*d=*e=0u; return; }
g_rd_ab10_left--; w8_load(g_wc_fa_2[s], g_gfa[wi]);
} else {
uint32_t oi = wi - 1024u;
if (g_trial_abort || oi >= 256u || g_rd_ab8_left == 0u) { g_trial_abort = 1u; *a=*b=*c=*d=*e=0u; return; }
g_rd_ab8_left--; w8_load(g_wc_fa_2[s], g_gfa_ovf[oi]);
}
g_wc_fa_tag2[s] = wi;
}
bp = (lane << 6) + (lane << 3) + (lane << 1) + lane;
*a = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp, 0x7FFFu, 15u);
*b = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp + 15u, 0x7FFFu, 15u);
*c = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp + 30u, 0x7FFFu, 15u);
*d = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp + 45u, 0x7FFFu, 15u);
*e = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp + 60u, 0x7FFFu, 15u);
}
static inline void wc_all_reset(void) {
g_wc_lc_tag = 0xFFFFFFFFu; g_wc_lc_dirty = 0u;
g_wc_lw_tag = 0xFFFFFFFFu; g_wc_lw_dirty = 0u; g_wc_mru = 0u;
g_wc_l2_tag = 0xFFFFFFFFu; g_wc_l2_dirty = 0u;
g_wc_l3_tag = 0xFFFFFFFFu; g_wc_l3_dirty = 0u;
g_wc_age0 = 0u; g_wc_age1 = 0u; g_wc_age2 = 0u; g_wc_age3 = 0u; g_wc_tick = 1u;
g_wc_vg_tag = 0xFFFFFFFFu;
wc_core_reset();
}
static inline void wc_lc_reset(void) {
g_wc_lc_tag = 0xFFFFFFFFu; g_wc_lc_dirty = 0u;
g_wc_lw_tag = 0xFFFFFFFFu; g_wc_lw_dirty = 0u; g_wc_mru = 0u;
g_wc_l2_tag = 0xFFFFFFFFu; g_wc_l2_dirty = 0u;
g_wc_l3_tag = 0xFFFFFFFFu; g_wc_l3_dirty = 0u;
g_wc_age0 = 0u; g_wc_age1 = 0u; g_wc_age2 = 0u; g_wc_age3 = 0u; g_wc_tick = 1u;
}
static inline void wc_lw_flush(void) {
if (g_wc_lw_dirty && g_wc_lw_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_lw_tag << 4;
if (g_trial_abort || g_wr_ab13_left == 0u || base + 15u >= (1 ? 131072u : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u))) { g_trial_abort = 1u; return; }
g_wr_ab13_left--; do { } while (0);
g_lc5p[base + 0u] = (uint16_t)(g_wc_lw_w0 & 0xFFFFu); g_lc5p[base + 1u] = (uint16_t)(g_wc_lw_w0 >> 16);
g_lc5p[base + 2u] = (uint16_t)(g_wc_lw_w1 & 0xFFFFu); g_lc5p[base + 3u] = (uint16_t)(g_wc_lw_w1 >> 16);
g_lc5p[base + 4u] = (uint16_t)(g_wc_lw_w2 & 0xFFFFu); g_lc5p[base + 5u] = (uint16_t)(g_wc_lw_w2 >> 16);
g_lc5p[base + 6u] = (uint16_t)(g_wc_lw_w3 & 0xFFFFu); g_lc5p[base + 7u] = (uint16_t)(g_wc_lw_w3 >> 16);
g_lc5p[base + 8u] = (uint16_t)(g_wc_lw_w4 & 0xFFFFu); g_lc5p[base + 9u] = (uint16_t)(g_wc_lw_w4 >> 16);
g_lc5p[base + 10u] = (uint16_t)(g_wc_lw_w5 & 0xFFFFu); g_lc5p[base + 11u] = (uint16_t)(g_wc_lw_w5 >> 16);
g_lc5p[base + 12u] = (uint16_t)(g_wc_lw_w6 & 0xFFFFu); g_lc5p[base + 13u] = (uint16_t)(g_wc_lw_w6 >> 16);
g_lc5p[base + 14u] = (uint16_t)(g_wc_lw_w7 & 0xFFFFu); g_lc5p[base + 15u] = (uint16_t)(g_wc_lw_w7 >> 16);
g_wc_lw_dirty = 0u;
}
}
static inline void wc_lc_flush(void) {
if (g_wc_lc_dirty && g_wc_lc_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_lc_tag << 4;
if (g_trial_abort || g_wr_ab13_left == 0u || base + 15u >= (1 ? 131072u : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u))) { g_trial_abort = 1u; return; }
g_wr_ab13_left--; do { } while (0);
g_lc5p[base + 0u] = (uint16_t)(g_wc_lc_w0 & 0xFFFFu); g_lc5p[base + 1u] = (uint16_t)(g_wc_lc_w0 >> 16);
g_lc5p[base + 2u] = (uint16_t)(g_wc_lc_w1 & 0xFFFFu); g_lc5p[base + 3u] = (uint16_t)(g_wc_lc_w1 >> 16);
g_lc5p[base + 4u] = (uint16_t)(g_wc_lc_w2 & 0xFFFFu); g_lc5p[base + 5u] = (uint16_t)(g_wc_lc_w2 >> 16);
g_lc5p[base + 6u] = (uint16_t)(g_wc_lc_w3 & 0xFFFFu); g_lc5p[base + 7u] = (uint16_t)(g_wc_lc_w3 >> 16);
g_lc5p[base + 8u] = (uint16_t)(g_wc_lc_w4 & 0xFFFFu); g_lc5p[base + 9u] = (uint16_t)(g_wc_lc_w4 >> 16);
g_lc5p[base + 10u] = (uint16_t)(g_wc_lc_w5 & 0xFFFFu); g_lc5p[base + 11u] = (uint16_t)(g_wc_lc_w5 >> 16);
g_lc5p[base + 12u] = (uint16_t)(g_wc_lc_w6 & 0xFFFFu); g_lc5p[base + 13u] = (uint16_t)(g_wc_lc_w6 >> 16);
g_lc5p[base + 14u] = (uint16_t)(g_wc_lc_w7 & 0xFFFFu); g_lc5p[base + 15u] = (uint16_t)(g_wc_lc_w7 >> 16);
g_wc_lc_dirty = 0u;
}
}
static inline void wc_l2_flush(void) {
if (g_wc_l2_dirty && g_wc_l2_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_l2_tag << 4;
if (g_trial_abort || g_wr_ab13_left == 0u || base + 15u >= (1 ? 131072u : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u))) { g_trial_abort = 1u; return; }
g_wr_ab13_left--; do { } while (0);
g_lc5p[base + 0u] = (uint16_t)(g_wc_l2_w0 & 0xFFFFu); g_lc5p[base + 1u] = (uint16_t)(g_wc_l2_w0 >> 16);
g_lc5p[base + 2u] = (uint16_t)(g_wc_l2_w1 & 0xFFFFu); g_lc5p[base + 3u] = (uint16_t)(g_wc_l2_w1 >> 16);
g_lc5p[base + 4u] = (uint16_t)(g_wc_l2_w2 & 0xFFFFu); g_lc5p[base + 5u] = (uint16_t)(g_wc_l2_w2 >> 16);
g_lc5p[base + 6u] = (uint16_t)(g_wc_l2_w3 & 0xFFFFu); g_lc5p[base + 7u] = (uint16_t)(g_wc_l2_w3 >> 16);
g_lc5p[base + 8u] = (uint16_t)(g_wc_l2_w4 & 0xFFFFu); g_lc5p[base + 9u] = (uint16_t)(g_wc_l2_w4 >> 16);
g_lc5p[base + 10u] = (uint16_t)(g_wc_l2_w5 & 0xFFFFu); g_lc5p[base + 11u] = (uint16_t)(g_wc_l2_w5 >> 16);
g_lc5p[base + 12u] = (uint16_t)(g_wc_l2_w6 & 0xFFFFu); g_lc5p[base + 13u] = (uint16_t)(g_wc_l2_w6 >> 16);
g_lc5p[base + 14u] = (uint16_t)(g_wc_l2_w7 & 0xFFFFu); g_lc5p[base + 15u] = (uint16_t)(g_wc_l2_w7 >> 16);
g_wc_l2_dirty = 0u;
}
}
static inline void wc_l3_flush(void) {
if (g_wc_l3_dirty && g_wc_l3_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_l3_tag << 4;
if (g_trial_abort || g_wr_ab13_left == 0u || base + 15u >= (1 ? 131072u : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u))) { g_trial_abort = 1u; return; }
g_wr_ab13_left--; do { } while (0);
g_lc5p[base + 0u] = (uint16_t)(g_wc_l3_w0 & 0xFFFFu); g_lc5p[base + 1u] = (uint16_t)(g_wc_l3_w0 >> 16);
g_lc5p[base + 2u] = (uint16_t)(g_wc_l3_w1 & 0xFFFFu); g_lc5p[base + 3u] = (uint16_t)(g_wc_l3_w1 >> 16);
g_lc5p[base + 4u] = (uint16_t)(g_wc_l3_w2 & 0xFFFFu); g_lc5p[base + 5u] = (uint16_t)(g_wc_l3_w2 >> 16);
g_lc5p[base + 6u] = (uint16_t)(g_wc_l3_w3 & 0xFFFFu); g_lc5p[base + 7u] = (uint16_t)(g_wc_l3_w3 >> 16);
g_lc5p[base + 8u] = (uint16_t)(g_wc_l3_w4 & 0xFFFFu); g_lc5p[base + 9u] = (uint16_t)(g_wc_l3_w4 >> 16);
g_lc5p[base + 10u] = (uint16_t)(g_wc_l3_w5 & 0xFFFFu); g_lc5p[base + 11u] = (uint16_t)(g_wc_l3_w5 >> 16);
g_lc5p[base + 12u] = (uint16_t)(g_wc_l3_w6 & 0xFFFFu); g_lc5p[base + 13u] = (uint16_t)(g_wc_l3_w6 >> 16);
g_lc5p[base + 14u] = (uint16_t)(g_wc_l3_w7 & 0xFFFFu); g_lc5p[base + 15u] = (uint16_t)(g_wc_l3_w7 >> 16);
g_wc_l3_dirty = 0u;
}
}
static inline uint32_t wc_lc_load_lru(uint32_t widx) {
uint32_t base = widx << 4, vic = 0u;
uint32_t tk = ++g_wc_tick;
if (tk == 0u) { g_wc_age0 = 0u; g_wc_age1 = 0u; g_wc_age2 = 0u; g_wc_age3 = 0u; tk = 1u; g_wc_tick = 1u; }
if (g_wc_lc_tag == widx) { g_wc_age0 = tk; return 0u; }
if (g_wc_lw_tag == widx) { g_wc_age1 = tk; return 1u; }
if (g_wc_l2_tag == widx) { g_wc_age2 = tk; return 2u; }
if (g_wc_l3_tag == widx) { g_wc_age3 = tk; return 3u; }
if (g_trial_abort || g_rd_ab13_left == 0u || base + 15u >= (1 ? 131072u : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u))) { g_trial_abort = 1u; return 0u; }
if (g_wc_lc_tag == 0xFFFFFFFFu) vic = 0u;
else if (g_wc_lw_tag == 0xFFFFFFFFu) vic = 1u;
else if (g_wc_l2_tag == 0xFFFFFFFFu) vic = 2u;
else if (g_wc_l3_tag == 0xFFFFFFFFu) vic = 3u;
else {
uint32_t min_a = g_wc_age0; vic = 0u;
if (g_wc_age1 < min_a) { min_a = g_wc_age1; vic = 1u; }
if (g_wc_age2 < min_a) { min_a = g_wc_age2; vic = 2u; }
if (g_wc_age3 < min_a) { vic = 3u; }
}
if (vic == 0u) {
wc_lc_flush(); if (g_trial_abort) return 0u;
g_rd_ab13_left--; do { } while (0);
g_wc_lc_w0 = (uint32_t)g_lc5p[base + 0u] | ((uint32_t)g_lc5p[base + 1u] << 16);
g_wc_lc_w1 = (uint32_t)g_lc5p[base + 2u] | ((uint32_t)g_lc5p[base + 3u] << 16);
g_wc_lc_w2 = (uint32_t)g_lc5p[base + 4u] | ((uint32_t)g_lc5p[base + 5u] << 16);
g_wc_lc_w3 = (uint32_t)g_lc5p[base + 6u] | ((uint32_t)g_lc5p[base + 7u] << 16);
g_wc_lc_w4 = (uint32_t)g_lc5p[base + 8u] | ((uint32_t)g_lc5p[base + 9u] << 16);
g_wc_lc_w5 = (uint32_t)g_lc5p[base + 10u] | ((uint32_t)g_lc5p[base + 11u] << 16);
g_wc_lc_w6 = (uint32_t)g_lc5p[base + 12u] | ((uint32_t)g_lc5p[base + 13u] << 16);
g_wc_lc_w7 = (uint32_t)g_lc5p[base + 14u] | ((uint32_t)g_lc5p[base + 15u] << 16);
g_wc_lc_tag = widx; g_wc_lc_dirty = 0u; g_wc_age0 = tk;
return 0u;
} else if (vic == 1u) {
wc_lw_flush(); if (g_trial_abort) return 1u;
g_rd_ab13_left--; do { } while (0);
g_wc_lw_w0 = (uint32_t)g_lc5p[base + 0u] | ((uint32_t)g_lc5p[base + 1u] << 16);
g_wc_lw_w1 = (uint32_t)g_lc5p[base + 2u] | ((uint32_t)g_lc5p[base + 3u] << 16);
g_wc_lw_w2 = (uint32_t)g_lc5p[base + 4u] | ((uint32_t)g_lc5p[base + 5u] << 16);
g_wc_lw_w3 = (uint32_t)g_lc5p[base + 6u] | ((uint32_t)g_lc5p[base + 7u] << 16);
g_wc_lw_w4 = (uint32_t)g_lc5p[base + 8u] | ((uint32_t)g_lc5p[base + 9u] << 16);
g_wc_lw_w5 = (uint32_t)g_lc5p[base + 10u] | ((uint32_t)g_lc5p[base + 11u] << 16);
g_wc_lw_w6 = (uint32_t)g_lc5p[base + 12u] | ((uint32_t)g_lc5p[base + 13u] << 16);
g_wc_lw_w7 = (uint32_t)g_lc5p[base + 14u] | ((uint32_t)g_lc5p[base + 15u] << 16);
g_wc_lw_tag = widx; g_wc_lw_dirty = 0u; g_wc_age1 = tk;
return 1u;
} else if (vic == 2u) {
wc_l2_flush(); if (g_trial_abort) return 2u;
g_rd_ab13_left--; do { } while (0);
g_wc_l2_w0 = (uint32_t)g_lc5p[base + 0u] | ((uint32_t)g_lc5p[base + 1u] << 16);
g_wc_l2_w1 = (uint32_t)g_lc5p[base + 2u] | ((uint32_t)g_lc5p[base + 3u] << 16);
g_wc_l2_w2 = (uint32_t)g_lc5p[base + 4u] | ((uint32_t)g_lc5p[base + 5u] << 16);
g_wc_l2_w3 = (uint32_t)g_lc5p[base + 6u] | ((uint32_t)g_lc5p[base + 7u] << 16);
g_wc_l2_w4 = (uint32_t)g_lc5p[base + 8u] | ((uint32_t)g_lc5p[base + 9u] << 16);
g_wc_l2_w5 = (uint32_t)g_lc5p[base + 10u] | ((uint32_t)g_lc5p[base + 11u] << 16);
g_wc_l2_w6 = (uint32_t)g_lc5p[base + 12u] | ((uint32_t)g_lc5p[base + 13u] << 16);
g_wc_l2_w7 = (uint32_t)g_lc5p[base + 14u] | ((uint32_t)g_lc5p[base + 15u] << 16);
g_wc_l2_tag = widx; g_wc_l2_dirty = 0u; g_wc_age2 = tk;
return 2u;
} else {
wc_l3_flush(); if (g_trial_abort) return 3u;
g_rd_ab13_left--; do { } while (0);
g_wc_l3_w0 = (uint32_t)g_lc5p[base + 0u] | ((uint32_t)g_lc5p[base + 1u] << 16);
g_wc_l3_w1 = (uint32_t)g_lc5p[base + 2u] | ((uint32_t)g_lc5p[base + 3u] << 16);
g_wc_l3_w2 = (uint32_t)g_lc5p[base + 4u] | ((uint32_t)g_lc5p[base + 5u] << 16);
g_wc_l3_w3 = (uint32_t)g_lc5p[base + 6u] | ((uint32_t)g_lc5p[base + 7u] << 16);
g_wc_l3_w4 = (uint32_t)g_lc5p[base + 8u] | ((uint32_t)g_lc5p[base + 9u] << 16);
g_wc_l3_w5 = (uint32_t)g_lc5p[base + 10u] | ((uint32_t)g_lc5p[base + 11u] << 16);
g_wc_l3_w6 = (uint32_t)g_lc5p[base + 12u] | ((uint32_t)g_lc5p[base + 13u] << 16);
g_wc_l3_w7 = (uint32_t)g_lc5p[base + 14u] | ((uint32_t)g_lc5p[base + 15u] << 16);
g_wc_l3_tag = widx; g_wc_l3_dirty = 0u; g_wc_age3 = tk;
return 3u;
}
}
static inline uint16_t b_lc_rd(uint32_t i) {
if (g_trial_abort) return 0u;
if (i < 131072u) {
if (g_rd_ab13_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab13_left--; return g_lc5p[i];
} else {
uint32_t j = i - 131072u, wi = j >> 4, ln = j & 15u;
if (wi >= 2048u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab11_left--;
return (uint16_t)((ln & 1u) ? (g_lc4[wi][ln >> 1] >> 16) : (g_lc4[wi][ln >> 1] & 0xFFFFu));
}
}
static inline void b_lc_wr(uint32_t i, uint16_t v) {
if (g_trial_abort) return;
if (i < 131072u) {
if (g_wr_ab13_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab13_left--; g_lc5p[i] = v;
} else {
uint32_t j = i - 131072u, wi = j >> 4, ln = j & 15u;
if (wi >= 2048u || g_wr_ab11_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--;
if (ln & 1u) g_lc4[wi][ln >> 1] = (g_lc4[wi][ln >> 1] & 0xFFFFu) | ((uint32_t)v << 16);
else g_lc4[wi][ln >> 1] = (g_lc4[wi][ln >> 1] & 0xFFFF0000u) | (uint32_t)v;
}
}
static inline uint16_t rd_g_lc_pool(uint32_t i) {
uint32_t widx = i >> 4, slot;
if (!dec_lc_pool_op() || i >= (1 ? 131072u : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u))) { g_trial_abort = 1u; return 0u; }
if (g_wc_lc_tag == widx) { g_wc_age0 = ++g_wc_tick; do { } while (0); return wc256_get_u16(g_wc_lc_w0, g_wc_lc_w1, g_wc_lc_w2, g_wc_lc_w3, g_wc_lc_w4, g_wc_lc_w5, g_wc_lc_w6, g_wc_lc_w7, i & 15u); }
if (g_wc_lw_tag == widx) { g_wc_age1 = ++g_wc_tick; do { } while (0); return wc256_get_u16(g_wc_lw_w0, g_wc_lw_w1, g_wc_lw_w2, g_wc_lw_w3, g_wc_lw_w4, g_wc_lw_w5, g_wc_lw_w6, g_wc_lw_w7, i & 15u); }
if (g_wc_l2_tag == widx) { g_wc_age2 = ++g_wc_tick; do { } while (0); return wc256_get_u16(g_wc_l2_w0, g_wc_l2_w1, g_wc_l2_w2, g_wc_l2_w3, g_wc_l2_w4, g_wc_l2_w5, g_wc_l2_w6, g_wc_l2_w7, i & 15u); }
if (g_wc_l3_tag == widx) { g_wc_age3 = ++g_wc_tick; do { } while (0); return wc256_get_u16(g_wc_l3_w0, g_wc_l3_w1, g_wc_l3_w2, g_wc_l3_w3, g_wc_l3_w4, g_wc_l3_w5, g_wc_l3_w6, g_wc_l3_w7, i & 15u); }
slot = wc_lc_load_lru(widx);
if (g_trial_abort) return 0u;
if (slot == 0u) return wc256_get_u16(g_wc_lc_w0, g_wc_lc_w1, g_wc_lc_w2, g_wc_lc_w3, g_wc_lc_w4, g_wc_lc_w5, g_wc_lc_w6, g_wc_lc_w7, i & 15u);
if (slot == 1u) return wc256_get_u16(g_wc_lw_w0, g_wc_lw_w1, g_wc_lw_w2, g_wc_lw_w3, g_wc_lw_w4, g_wc_lw_w5, g_wc_lw_w6, g_wc_lw_w7, i & 15u);
if (slot == 2u) return wc256_get_u16(g_wc_l2_w0, g_wc_l2_w1, g_wc_l2_w2, g_wc_l2_w3, g_wc_l2_w4, g_wc_l2_w5, g_wc_l2_w6, g_wc_l2_w7, i & 15u);
return wc256_get_u16(g_wc_l3_w0, g_wc_l3_w1, g_wc_l3_w2, g_wc_l3_w3, g_wc_l3_w4, g_wc_l3_w5, g_wc_l3_w6, g_wc_l3_w7, i & 15u);
}
static inline void wr_g_lc_pool(uint32_t i, uint16_t v) {
uint32_t widx = i >> 4, slot;
if (!dec_lc_pool_op() || i >= (1 ? 131072u : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u))) { g_trial_abort = 1u; return; }
if (g_wc_lc_tag == widx) { g_wc_age0 = ++g_wc_tick; do { } while (0); wc256_set_u16(&g_wc_lc_w0, &g_wc_lc_w1, &g_wc_lc_w2, &g_wc_lc_w3, &g_wc_lc_w4, &g_wc_lc_w5, &g_wc_lc_w6, &g_wc_lc_w7, i & 15u, v); g_wc_lc_dirty = 1u; return; }
if (g_wc_lw_tag == widx) { g_wc_age1 = ++g_wc_tick; do { } while (0); wc256_set_u16(&g_wc_lw_w0, &g_wc_lw_w1, &g_wc_lw_w2, &g_wc_lw_w3, &g_wc_lw_w4, &g_wc_lw_w5, &g_wc_lw_w6, &g_wc_lw_w7, i & 15u, v); g_wc_lw_dirty = 1u; return; }
if (g_wc_l2_tag == widx) { g_wc_age2 = ++g_wc_tick; do { } while (0); wc256_set_u16(&g_wc_l2_w0, &g_wc_l2_w1, &g_wc_l2_w2, &g_wc_l2_w3, &g_wc_l2_w4, &g_wc_l2_w5, &g_wc_l2_w6, &g_wc_l2_w7, i & 15u, v); g_wc_l2_dirty = 1u; return; }
if (g_wc_l3_tag == widx) { g_wc_age3 = ++g_wc_tick; do { } while (0); wc256_set_u16(&g_wc_l3_w0, &g_wc_l3_w1, &g_wc_l3_w2, &g_wc_l3_w3, &g_wc_l3_w4, &g_wc_l3_w5, &g_wc_l3_w6, &g_wc_l3_w7, i & 15u, v); g_wc_l3_dirty = 1u; return; }
slot = wc_lc_load_lru(widx);
if (g_trial_abort) return;
if (slot == 0u) { wc256_set_u16(&g_wc_lc_w0, &g_wc_lc_w1, &g_wc_lc_w2, &g_wc_lc_w3, &g_wc_lc_w4, &g_wc_lc_w5, &g_wc_lc_w6, &g_wc_lc_w7, i & 15u, v); g_wc_lc_dirty = 1u; }
else if (slot == 1u) { wc256_set_u16(&g_wc_lw_w0, &g_wc_lw_w1, &g_wc_lw_w2, &g_wc_lw_w3, &g_wc_lw_w4, &g_wc_lw_w5, &g_wc_lw_w6, &g_wc_lw_w7, i & 15u, v); g_wc_lw_dirty = 1u; }
else if (slot == 2u) { wc256_set_u16(&g_wc_l2_w0, &g_wc_l2_w1, &g_wc_l2_w2, &g_wc_l2_w3, &g_wc_l2_w4, &g_wc_l2_w5, &g_wc_l2_w6, &g_wc_l2_w7, i & 15u, v); g_wc_l2_dirty = 1u; }
else { wc256_set_u16(&g_wc_l3_w0, &g_wc_l3_w1, &g_wc_l3_w2, &g_wc_l3_w3, &g_wc_l3_w4, &g_wc_l3_w5, &g_wc_l3_w6, &g_wc_l3_w7, i & 15u, v); g_wc_l3_dirty = 1u; }
}
static inline void wc_lc_compact_copy(uint32_t dst_p, uint32_t off, uint32_t len) {
uint32_t j;
for (j = 0u; j < len; j++) {
uint16_t v = rd_g_lc_pool(off + j);
wr_g_lc_pool(dst_p + j, v);
}
}
static inline uint16_t lc_pool_lit(uint32_t i) {
return (uint16_t)(rd_g_lc_pool(i) & 0x7FFFu);
}
static inline uint32_t lc_get_off(uint32_t cid) { return (cid >= (8192u + 8192u)) ? (uint32_t)lc5_off_rd(cid - (8192u + 8192u)) : 0u; }
static inline uint32_t lc_clause_len(uint32_t off) {
uint32_t k = 0u;
while (off + k < (1 ? g_lc5_top : g_lc_pool_top)) {
uint16_t raw = rd_g_lc_pool(off + k);
k++;
if (raw & 0x8000u) return k;
}
g_trial_abort = 1u;
return 0u;
}
static inline __attribute__((unused)) uint32_t lc_clause_len_cap(uint32_t off, uint32_t cap) {
uint32_t k = 0u;
while (off + k < (1 ? g_lc5_top : g_lc_pool_top)) {
uint16_t raw = rd_g_lc_pool(off + k);
k++;
if (raw & 0x8000u) return k;
if (k > cap) return k;
}
g_trial_abort = 1u;
return cap + 1u;
}
static inline __attribute__((unused)) uint32_t lc_skip_pads(uint32_t p) {
return p;
}
static inline __attribute__((unused)) void lc_get_off_len(uint32_t cid, uint32_t *out_off, uint32_t *out_len) {
uint32_t off = lc_get_off(cid);
*out_off = off;
*out_len = lc_clause_len(off);
}
static inline __attribute__((unused)) int lc_is_del(uint32_t cid, uint8_t meta) { (void)cid;
(void)meta;
return ((meta & 0x80u) != 0u);
}
static inline __attribute__((unused)) void lc_mark_del(uint32_t cid, uint8_t meta) {
(void)meta;
wr_g_lc_meta(cid, (uint8_t)(meta | 0x80u));
}
static uint32_t wc_vg4_miss(uint32_t wi) {
uint32_t vic = 0u, min_a, tk = ++g_wc_vg4_tick, k;
if (tk == 0u) { for (k = 0u; k < 4u; k++) g_wc_vg4_age[k] = 0u; tk = 1u; g_wc_vg4_tick = 1u; }
if (g_wc_vg4_tag[0] == 0xFFFFFFFFu) vic = 0u;
else if (g_wc_vg4_tag[1] == 0xFFFFFFFFu) vic = 1u;
else if (g_wc_vg4_tag[2] == 0xFFFFFFFFu) vic = 2u;
else if (g_wc_vg4_tag[3] == 0xFFFFFFFFu) vic = 3u;
else {
min_a = g_wc_vg4_age[0]; vic = 0u;
if (g_wc_vg4_age[1] < min_a) { min_a = g_wc_vg4_age[1]; vic = 1u; }
if (g_wc_vg4_age[2] < min_a) { min_a = g_wc_vg4_age[2]; vic = 2u; }
if (g_wc_vg4_age[3] < min_a) { vic = 3u; }
}
if (g_rd_ab11_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab11_left--; do { } while (0);
w8_load(g_wc_vg4[vic], g_vg_list14[wi]);
g_wc_vg4_tag[vic] = wi; g_wc_vg4_age[vic] = tk;
return vic;
}
static inline uint16_t rd_g_vg_list_wc(uint32_t i) {
uint32_t wi, lane, bp, s, tk;
if (!dec_wc_ab2_rd() || i >= 36864u) { g_trial_abort = 1u; return 0u; }
div18_u32(i, &wi, &lane);
if (wi >= 2048u) { g_trial_abort = 1u; return 0u; }
tk = ++g_wc_vg4_tick;
if (tk == 0u) { g_wc_vg4_age[0]=g_wc_vg4_age[1]=g_wc_vg4_age[2]=g_wc_vg4_age[3]=0u; tk=1u; g_wc_vg4_tick=1u; }
if (g_wc_vg4_tag[0] == wi) { g_wc_vg4_age[0] = tk; s = 0u; do { } while (0); }
else if (g_wc_vg4_tag[1] == wi) { g_wc_vg4_age[1] = tk; s = 1u; do { } while (0); }
else if (g_wc_vg4_tag[2] == wi) { g_wc_vg4_age[2] = tk; s = 2u; do { } while (0); }
else if (g_wc_vg4_tag[3] == wi) { g_wc_vg4_age[3] = tk; s = 3u; do { } while (0); }
else { s = wc_vg4_miss(wi); if (g_trial_abort) return 0u; }
bp = (lane << 4) - (lane << 1);
return (uint16_t)w8_get_bits_c(g_wc_vg4[s], bp, 0x3FFFu, 14u);
}
static inline void wr_g_vg_list(uint32_t i, uint16_t v) {
uint32_t wi, lane, bp, tmp[8];
if (g_trial_abort || i >= 36864u) { g_trial_abort = 1u; return; }
div18_u32(i, &wi, &lane);
if (wi >= 2048u || g_rd_ab11_left == 0u || g_wr_ab11_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab11_left--; g_wr_ab11_left--;
w8_load(tmp, g_vg_list14[wi]);
bp = (lane << 4) - (lane << 1);
w8_set_bits_c(tmp, bp, 0x3FFFu, (uint32_t)v);
w8_store(g_vg_list14[wi], tmp);
}
static void b3_init_global_caps(void) {}
static void b3_commit_trial_caps(void) {}
static inline void b3_reset_caps(void) {
g_rd_ab6_left = B3_CAP_RD_AB6; g_wr_ab6_left = B3_CAP_WR_AB6;
g_rd_ab7_left = B3_CAP_RD_AB7; g_wr_ab7_left = B3_CAP_WR_AB7;
g_rd_ab8_left = B3_CAP_RD_AB8; g_wr_ab8_left = B3_CAP_WR_AB8;
g_rd_ab9_left = B3_CAP_RD_AB9; g_wr_ab9_left = B3_CAP_WR_AB9;
g_rd_ab10_left = B3_CAP_RD_AB10; g_wr_ab10_left = B3_CAP_WR_AB10;
g_rd_ab11_left = B3_CAP_RD_AB11; g_wr_ab11_left = B3_CAP_WR_AB11;
g_rd_ab12_left = B3_CAP_RD_AB12; g_wr_ab12_left = B3_CAP_WR_AB12;
g_rd_ab13_left = B3_CAP_RD_AB13; g_wr_ab13_left = B3_CAP_WR_AB13;
g_rd_ab14_left = B3_CAP_RD_AB14; g_wr_ab14_left = B3_CAP_WR_AB14;
g_rd_ab15_left = B3_CAP_RD_AB15; g_wr_ab15_left = B3_CAP_WR_AB15;
g_wc_ab2_rd_left = B3_CAP_WC_AB2_RD; g_wc_ab2_wr_left = B3_CAP_WC_AB2_WR;
g_wc_ab3_rd_left = B3_CAP_WC_AB3_RD; g_wc_ab3_wr_left = B3_CAP_WC_AB3_WR;
g_gate_eval_left = B3_CAP_GATE_EVAL;
g_lc_pool_ops_left = B3_CAP_LC_POOL_OPS; g_rsub_ops_left = B3_CAP_RSUB_OPS; g_uf_steps_left = B3_CAP_UF_STEPS; g_lr_step_left = B3_CAP_LR_STEP; g_ac_step_left = B3_CAP_AC_STEP; g_hs_call_left = B3_CAP_HS_CALL; g_aux_call_left = B3_CAP_AUX_CALL;
wc_all_reset();
}
static inline uint32_t pin_mask_word(uint32_t i) {
if (i == 0u) return (uint32_t)B3_PM0;
if (i == 1u) return (uint32_t)B3_PM1;
if (i == 2u) return (uint32_t)B3_PM2;
if (i == 3u) return (uint32_t)B3_PM3;
if (i == 4u) return (uint32_t)B3_PM4;
if (i == 5u) return (uint32_t)B3_PM5;
if (i == 6u) return (uint32_t)B3_PM6;
return (uint32_t)B3_PM7;
}
static inline uint32_t shl1_32(uint32_t s) {
uint32_t x = 1u;
if (s & 1u) x <<= 1;
if (s & 2u) x <<= 2;
if (s & 4u) x <<= 4;
if (s & 8u) x <<= 8;
if (s & 16u) x <<= 16;
return x;
}
static inline uint16_t shl1_16(uint32_t s) {
uint32_t x = 1u;
if (s & 1u) x <<= 1;
if (s & 2u) x <<= 2;
if (s & 4u) x <<= 4;
if (s & 8u) x <<= 8;
return (uint16_t)x;
}
static inline uint32_t shl_u32(uint32_t x, uint32_t s) {
if (s & 1u) x <<= 1;
if (s & 2u) x <<= 2;
if (s & 4u) x <<= 4;
if (s & 8u) x <<= 8;
if (s & 16u) x <<= 16;
return x;
}
static inline uint32_t shr_u32(uint32_t x, uint32_t s) {
if (s & 1u) x >>= 1;
if (s & 2u) x >>= 2;
if (s & 4u) x >>= 4;
if (s & 8u) x >>= 8;
if (s & 16u) x >>= 16;
return x;
}
static inline uint32_t shl_pair_u32(uint32_t x, uint32_t k) {
if (k & 1u) x <<= 2;
if (k & 2u) x <<= 4;
if (k & 4u) x <<= 8;
if (k & 8u) x <<= 16;
return x;
}
static inline uint32_t shr_pair_u32(uint32_t x, uint32_t k) {
if (k & 1u) x >>= 2;
if (k & 2u) x >>= 4;
if (k & 4u) x >>= 8;
if (k & 8u) x >>= 16;
return x;
}
static inline uint32_t bit_at32(uint32_t x, uint32_t s) {
return shr_u32(x, s) & 1u;
}
static inline uint32_t mul_u32(uint32_t a, uint32_t b) {
uint32_t r = 0u, i;
for (i = 0u; i < 32u; i++) {
if (b & 1u) r += a;
a <<= 1;
b >>= 1;
if (b == 0u) break;
}
return r;
}
static inline uint16_t b_rd_uf(uint32_t i) { return b_lc_rd(0u + i); }
static inline void b_wr_uf(uint32_t i, uint16_t v) { b_lc_wr(0u + i, v); }
static inline uint16_t b_rd_mc(uint32_t i) { return rd_g_msg_cv_lit(i); }
static inline void b_wr_mc(uint32_t i, uint16_t v) { wr_g_msg_cv_lit(i, v); }
static inline uint16_t b_rd_lv(uint32_t base, uint32_t j) { return b_lc_rd(base + j); }
static inline void b_wr_lv(uint32_t base, uint32_t j, uint16_t v) { b_lc_wr(base + j, v); }
static inline uint16_t lit_neg(uint16_t l) { return (uint16_t)(l ^ 1u); }
static inline uint32_t lit_var(uint16_t l) { return (uint32_t)(l >> 1); }
static inline uint8_t get_assign(uint32_t v) {
return (uint8_t)(shr_pair_u32(wc_rd_g_assign(v >> 4), v & 15u) & 3u);
}
static inline void set_assign(uint32_t v, uint8_t val) {
uint32_t idx = v >> 4, k = v & 15u;
wc_wr_g_assign(idx,(wc_rd_g_assign(idx) & ~shl_pair_u32(3u, k)) | shl_pair_u32((uint32_t)val & 3u, k));
}
static inline uint8_t get_seen(uint32_t v) {
return (uint8_t)((rd_g_seen(v >> 5) & shl1_32(v & 31u)) != 0u);
}
static inline void set_seen(uint32_t v, uint8_t val) {
uint32_t idx = v >> 5, bit = shl1_32(v & 31u), cur = rd_g_seen(idx);
wr_g_seen(idx, val ? (cur | bit) : (cur & ~bit));
}
static inline uint8_t get_elim(uint32_t v) {
return (uint8_t)((rd_g_elim_flag(v >> 5) & shl1_32(v & 31u)) != 0u);
}
static inline __attribute__((unused)) void set_elim(uint32_t v, uint8_t val) {
uint32_t idx = v >> 5, bit = shl1_32(v & 31u), cur = rd_g_elim_flag(idx);
wr_g_elim_flag(idx, val ? (cur | bit) : (cur & ~bit));
}
static inline uint8_t get_phase(uint32_t v) {
return (uint8_t)((rd_g_phase(v >> 5) & shl1_32(v & 31u)) != 0u);
}
static inline void set_phase(uint32_t v, uint8_t val) {
uint32_t idx = v >> 5, bit = shl1_32(v & 31u), cur = rd_g_phase(idx);
wr_g_phase(idx, val ? (cur | bit) : (cur & ~bit));
}
static inline uint8_t get_target_phase(uint32_t v) {
return (uint8_t)((rd_g_target_phase(v >> 5) & shl1_32(v & 31u)) != 0u);
}
static inline uint8_t get_target_valid(uint32_t v) {
return (uint8_t)((rd_g_target_valid(v >> 5) & shl1_32(v & 31u)) != 0u);
}
static inline uint8_t lit_val(uint16_t l) {
uint8_t a = get_assign(lit_var(l));
if (a == 0u) return 0u;
if ((l & 1u) == 0u) return a;
return (uint8_t)((a == 1u) ? 2u : 1u);
}
static inline uint32_t get_reason(uint32_t v) {
uint32_t idx = v >> 4, k = v & 15u;
uint32_t rk = shr_pair_u32(wc_rd_g_rkind(idx), k) & 3u;
uint32_t raw;
if (rk == 0u) return 0xFFFFFFFFu;
raw = (uint32_t)wc_rd_rlo(v);
if (rk == 3u) return 0x80000000u | raw;
if (rk == 2u) return 0x40000000u | raw;
return raw;
}
static inline void set_reason(uint32_t v, uint32_t rsn) {
uint32_t idx = v >> 4, k = v & 15u;
uint32_t rk = (rsn == 0xFFFFFFFFu) ? 0u : (rsn & 0x80000000u) ? 3u : (rsn & 0x40000000u) ? 2u : 1u;
wc_wr_g_rkind(idx,(wc_rd_g_rkind(idx) & ~shl_pair_u32(3u, k)) | shl_pair_u32(rk, k));
if (rk != 0u) {
wc_wr_rlo(v, (uint16_t)(rsn & 0xFFFFu));
}
}
static inline uint32_t i_log10_u32(uint32_t x) {
if (x < 10u) return 1u;
if (x < 100u) return 2u;
if (x < 1000u) return 3u;
if (x < 10000u) return 4u;
if (x < 100000u) return 5u;
if (x < 1000000u) return 6u;
return 7u;
}
static inline uint32_t i_log2_u32(uint32_t x) { uint32_t r = 0u; while (x > 1u) { x >>= 1; r++; } return r; }
static inline uint32_t i_sqrt_u32(uint32_t x) {
uint32_t r = 0u, bit = 1u << 14;
while (bit > x) bit >>= 2;
while (bit != 0u) {
if (x >= r + bit) { x -= r + bit; r = (r >> 1) + bit; }
else r >>= 1;
bit >>= 2;
}
return r;
}
static inline uint32_t v10_rand32(void) {
uint32_t x = g_rand_state;
if (x == 0u) x = 0x42696942u;
x ^= x << 13; x ^= x >> 17; x ^= x << 5;
g_rand_state = x;
return x;
}
static void solver_clear_mutable(void) {
uint32_t i, xs = g_phase_seed ? g_phase_seed : 0x42696942u;
for (i = 0u; i < (11520u >> 5); i++) {
uint32_t iph;
xs ^= xs << 13; xs ^= xs >> 17; xs ^= xs << 5;
iph = (1u == 1u) ? 0xFFFFFFFFu : (1u == 0u) ? 0u : xs;
wr_g_seen(i, (0u));
wr_g_phase(i, (iph));
wr_g_best_phase(i, (iph));
wr_g_best_valid(i, (0u));
wr_g_target_phase(i, (iph));
wr_g_target_valid(i, (0u));
wr_g_elim_flag(i, (0u));
wr_g_min_poison(i, 0u); wr_g_min_rem(i, 0u);
}
for (i = 0u; i < 12u; i++) { g_mp_dirty[i] = 0u; g_mr_dirty[i] = 0u; }
for (i = 768u; i < 1024u; i++) wr_g_msg_cv_lit(i, (0u));
for (i = 0u; i < (11520u >> 4); i++) { wc_wr_g_assign(i,(0u)); wc_wr_g_rkind(i,(0u));
}
{ uint32_t _wi; for (_wi = 0u; _wi < (11520u >> 5); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab6_left) g_wr_ab6_left--; else g_trial_abort = 1u; } g_in_heap[_wi] = 0u; } g_wc_ih_tag = 0xFFFFFFFFu; g_wc_ih_dirty = 0u; }
{ uint32_t _wi; for (_wi = 0u; _wi < (11520u >> 4); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab7_left) g_wr_ab7_left--; else g_trial_abort = 1u; } g_bin_has[_wi] = 0u; } g_wc_bh_tag = 0xFFFFFFFFu; g_wc_bh_dirty = 0u; }
for (i = 0u; i < 11520u; i++) {
wr_g_level(i, (0u));
wc_wr_act(i,(0u)); wr_g_hpos(i, (0xFFFFu));
wr_g_vmtf_prev(i, (0xFFFFu)); wr_g_vmtf_next(i, (0xFFFFu)); wr_g_vmtf_stamp(i, (0u));
}
for (i = 0u; i < (11520u << 1); i++) {
wr_g_bin_head(i, (0xFFFFu));
wr_g_lw_head(i, (0xFFFFu));
}
set_assign(0u, 2u);
b_wr_uf(0u, 0u);
g_nvars = 1u; g_ngates = 0u;
g_ic_ncls = 0u; g_ic_pool_top = 0u;
lc_all_reset(); g_lc_ncls = 0u; g_lc_pool_top = 0u;
g_lc3_ncls = 0u; g_lc4_ncls = 0u; g_lc5_ncls = 0u; g_lc5_top = 0u;
{ uint32_t _wi; wc_lw_wb_flush(); for (_wi = 0u; _wi < (11520u >> 4); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab7_left) g_wr_ab7_left--; else g_trial_abort = 1u; } g_lw_has[_wi] = 0u; } wc_lw_wb_reset(); }
g_bin_nslots = 0u;
g_trail_top = 0u; g_qhead = 0u; g_dlevel = 0u; g_max_trail = 0u; g_best_trail = 0u; g_target_trail = 0u;
g_act_inc = 256u; g_act_inc_q8 = 256u << 8; g_max_act = 256u; g_heap_size = 0u;
g_vmtf_head = 0xFFFFu; g_vmtf_tail = 0xFFFFu; g_vmtf_search = 0xFFFFu;
g_vmtf_cur_stamp = 0u; g_analyzed_len = 0u;
g_conflicts = 0u; g_propagations = 0u; g_decisions = 0u; g_restarts = 0u; g_wipes = 0u;
g_stable_mode = (0 == 2 || 0) ? 1u : 0u;
g_switched = 0u; g_mode_span = 1000u; g_mode_next_switch = 1000u; g_mode_props_start = 0u; g_mode_props_limit = 0u; g_mode_cnt = 0u; g_avg_cnt = 0u;
g_sluby_u = 1u; g_sluby_v = 1u; g_next_srest = (1u << 10u);
g_lbd_fast = 16u << 16; g_lbd_slow = 16u << 16;
g_focused_rest_next = 1u; g_focused_restarts = 0u;
g_next_reduce = 1000u;
g_next_rephase = 1000u; g_rephased = 0u; g_rephase_type_idx = 0u;
g_randec_left = 0u; g_randec_cnt = 0u; g_next_randec = 500u;
g_rand_state = g_phase_seed ? g_phase_seed : 0x42696942u;
g_tier1_cur = (0 || (0 && 0 == 2)) ? 2u : 2u;
g_tier2_cur = (0 || (0 && 0 == 2)) ? 7u : 4u;
g_l0_units_found = 0u; g_stat_sum_len = 0ULL; g_stat_sum_lbd = 0ULL;
g_viv_cursor = 0u; g_viv_calls = 0u; g_viv_tried = 0u; g_viv_str = 0u;
g_viv_lits_cut = 0u; g_viv_bin = 0u; g_viv_unit = 0u;
g_unsat_root = 0u; g_trial_abort = 0u; g_build_overflow = 0u;
}
static inline void enqueue_lit(uint16_t l, uint32_t rsn) {
uint32_t v = lit_var(l);
uint8_t cur = get_assign(v);
uint8_t want = (uint8_t)((l & 1u) ? 2u : 1u);
if (cur != 0u) {
if (cur != want && g_dlevel == 0u) g_unsat_root = 1u;
return;
}
set_assign(v, want);
if (g_dlevel > 0u) set_phase(v, (uint8_t)(want == 1u ? 1u : 0u));
wr_g_level(v, ((uint16_t)g_dlevel));
set_reason(v, rsn);
wc_wr_g_trail(g_trail_top++,(l));
}
static inline void enqueue_lit_sub(uint16_t l, uint32_t gid, uint32_t sub) {
uint32_t v = lit_var(l);
if (get_assign(v) != 0u) {
uint8_t want = (uint8_t)((l & 1u) ? 2u : 1u);
if (get_assign(v) != want && g_dlevel == 0u) g_unsat_root = 1u;
return;
}
wr_g_reason_sub(v, (uint8_t)sub);
enqueue_lit(l, gid);
}
static inline void add_bin_watch(uint16_t l, uint16_t other) {
uint32_t s = g_bin_nslots;
if (s >= 16384u) return;
g_bin_nslots = s + 1u;
wr_g_bin_other(s, (other));
wr_g_bin_next(s, (rd_g_bin_head(l)));
wr_g_bin_head(l, ((uint16_t)s));
set_bin_has(l, 1);
}
static int add_bin_clause(uint16_t a, uint16_t b) {
uint16_t na, s, lim = 0u;
uint8_t va = lit_val(a), vb = lit_val(b);
if (va == 1u || vb == 1u || (a ^ b) == 1u) return 1;
if (va == 2u && vb == 2u) { g_unsat_root = 1u; return 0; }
if (va == 2u) { enqueue_lit(b, 0xFFFFFFFFu); return 1; }
if (vb == 2u || a == b) { enqueue_lit(a, 0xFFFFFFFFu); return 1; }
na = lit_neg(a);
s = rd_g_bin_head(na);
while (s != 0xFFFFu && lim < 64u) {
if (rd_g_bin_other(s) == b) return 1;
s = rd_g_bin_next(s);
lim++;
}
if (g_bin_nslots + 2u > 16384u) return 0;
add_bin_watch(na, b);
add_bin_watch(lit_neg(b), a);
return 1;
}
static inline void attach_lw(uint16_t l, uint32_t slot, uint16_t blit) {
wc_wr_lwn(slot,wc_rd_lwh(l));
wc_wr_lwb(slot,blit);
wc_wr_lwh(l,(lw_t)slot);
set_lw_has(l, 1);
}
static inline void enqueue_lit_sub(uint16_t l, uint32_t gid, uint32_t sub);
static uint32_t g_confl_rsn;
static uint16_t g_confl_l0, g_confl_l1, g_confl_l2, g_confl_l3;
static uint8_t g_confl_len;
static inline uint32_t gate_pin_count(uint32_t kind);
static uint32_t gate_subclause(uint32_t gid, uint32_t sub, uint16_t *o0, uint16_t *o1, uint16_t *o2, uint16_t *o3) {
uint32_t k, is_lm = 0u;
uint16_t a = 0u, b = 0u, c = 0u, d = 0u, e = 0u;
if (gid < g_off_a2) { k = 1u; gpk_rd_x2(gid, &a, &b, &c); }
else if (gid < g_off_x4) { k = 2u; gpk_rd_a2(gid - g_off_a2, &a, &b, &c); }
else if (gid < g_off_fa) { gpk_rd_x4(gid - g_off_x4, &is_lm, &a, &b, &c, &d); k = is_lm ? 5u : 4u; }
else { k = 3u; gpk_rd_fa(gid - g_off_fa, &a, &b, &c, &d, &e); }
uint16_t na = lit_neg(a), nb = lit_neg(b), nc = lit_neg(c), nd = lit_neg(d), ne = lit_neg(e);
if (k == 6u) {
*o0 = a; *o1 = b; *o2 = c; *o3 = 0u; return 3u;
} else if (k == 1u) {
if (sub == 0u) { *o0 = na; *o1 = nb; *o2 = nc; }
else if (sub == 1u) { *o0 = na; *o1 = b; *o2 = c; }
else if (sub == 2u) { *o0 = a; *o1 = nb; *o2 = c; }
else { *o0 = a; *o1 = b; *o2 = nc; }
*o3 = 0u; return 3u;
} else if (k == 2u) {
*o0 = c; *o1 = na; *o2 = nb; *o3 = 0u; return 3u;
} else if (k == 7u) {
if (sub == 0u) { *o0 = na; *o1 = nb; *o2 = d; }
else if (sub == 1u) { *o0 = na; *o1 = nc; *o2 = d; }
else if (sub == 2u) { *o0 = nb; *o1 = nc; *o2 = d; }
else if (sub == 3u) { *o0 = a; *o1 = b; *o2 = nd; }
else if (sub == 4u) { *o0 = a; *o1 = c; *o2 = nd; }
else { *o0 = b; *o1 = c; *o2 = nd; }
*o3 = 0u; return 3u;
} else if (k == 3u) {
if (sub < 12u) {
if (sub == 0u) { *o0 = na; *o1 = nb; *o2 = e; }
else if (sub == 1u) { *o0 = na; *o1 = nc; *o2 = e; }
else if (sub == 2u) { *o0 = nb; *o1 = nc; *o2 = e; }
else if (sub == 3u) { *o0 = a; *o1 = b; *o2 = ne; }
else if (sub == 4u) { *o0 = a; *o1 = c; *o2 = ne; }
else if (sub == 5u) { *o0 = b; *o1 = c; *o2 = ne; }
else if (sub == 6u) { *o0 = e; *o1 = d; *o2 = na; }
else if (sub == 7u) { *o0 = e; *o1 = d; *o2 = nb; }
else if (sub == 8u) { *o0 = e; *o1 = d; *o2 = nc; }
else if (sub == 9u) { *o0 = ne; *o1 = nd; *o2 = a; }
else if (sub == 10u) { *o0 = ne; *o1 = nd; *o2 = b; }
else { *o0 = ne; *o1 = nd; *o2 = c; }
*o3 = 0u; return 3u;
} else {
uint32_t s = sub - 12u;
*o0 = (s & 4u) ? a : na;
*o1 = (s & 2u) ? b : nb;
*o2 = (s & 1u) ? c : nc;
{
uint32_t parity = ((s >> 2) ^ (s >> 1) ^ s) & 1u;
*o3 = parity ? nd : d;
}
return 4u;
}
} else if (k == 4u) {
*o0 = (sub & 4u) ? a : na;
*o1 = (sub & 2u) ? b : nb;
*o2 = (sub & 1u) ? c : nc;
{
uint32_t parity = ((sub >> 2) ^ (sub >> 1) ^ sub) & 1u;
*o3 = parity ? nd : d;
}
return 4u;
} else {
if (sub == 0u) { *o0 = a; *o1 = b; *o2 = c; *o3 = nd; }
else { *o0 = na; *o1 = nb; *o2 = nc; *o3 = d; }
return 4u;
}
}
static inline int gw_check3(uint32_t gid, uint32_t sub, uint16_t l0, uint16_t l1, uint16_t l2) {
uint8_t v0 = lit_val(l0), v1 = lit_val(l1), v2 = lit_val(l2);
if (v0 == 1u || v1 == 1u || v2 == 1u) return 0;
if (v0 == 2u && v1 == 2u) {
if (v2 == 2u) {
g_confl_rsn = 0x20000000u; g_confl_l0 = l0; g_confl_l1 = l1; g_confl_l2 = l2; g_confl_len = 3u;
return 1;
}
enqueue_lit_sub(l2, gid, sub);
} else if (v0 == 2u && v2 == 2u) {
enqueue_lit_sub(l1, gid, sub);
} else if (v1 == 2u && v2 == 2u) {
enqueue_lit_sub(l0, gid, sub);
}
return 0;
}
static inline int gw_check4(uint32_t gid, uint32_t sub, uint16_t l0, uint16_t l1, uint16_t l2, uint16_t l3) {
uint8_t v0 = lit_val(l0), v1 = lit_val(l1), v2 = lit_val(l2), v3 = lit_val(l3);
if (v0 == 1u || v1 == 1u || v2 == 1u || v3 == 1u) return 0;
{
uint32_t nf = (v0 == 2u ? 1u : 0u) + (v1 == 2u ? 1u : 0u) + (v2 == 2u ? 1u : 0u) + (v3 == 2u ? 1u : 0u);
if (nf == 4u) {
g_confl_rsn = 0x20000000u; g_confl_l0 = l0; g_confl_l1 = l1; g_confl_l2 = l2; g_confl_l3 = l3; g_confl_len = 4u;
return 1;
}
if (nf == 3u) {
uint16_t u = (v0 == 0u) ? l0 : (v1 == 0u) ? l1 : (v2 == 0u) ? l2 : l3;
enqueue_lit_sub(u, gid, sub);
}
}
return 0;
}
static inline int gw_check3_v(uint32_t gid, uint32_t sub,
uint16_t l0, uint8_t v0,
uint16_t l1, uint8_t v1,
uint16_t l2, uint8_t v2) {
if (v0 == 1u || v1 == 1u || v2 == 1u) return 0;
if (v0 == 2u && v1 == 2u) {
if (v2 == 2u) {
g_confl_rsn = 0x20000000u; g_confl_l0 = l0; g_confl_l1 = l1; g_confl_l2 = l2; g_confl_len = 3u;
return 1;
}
enqueue_lit_sub(l2, gid, sub); return 2;
} else if (v0 == 2u && v2 == 2u) {
enqueue_lit_sub(l1, gid, sub); return 2;
} else if (v1 == 2u && v2 == 2u) {
enqueue_lit_sub(l0, gid, sub); return 2;
}
return 0;
}
static inline uint8_t neg_v(uint8_t v) { return (v == 0u) ? 0u : (uint8_t)(3u - v); }
static int eval_gate_prop(uint32_t gid) {
if (!dec_gate_eval()) return 0;
uint32_t k, is_lm = 0u;
uint16_t a = 0u, b = 0u, c = 0u, d_pk = 0u, e_pk = 0u;
if (gid < g_off_a2) { k = 1u; gpk_rd_x2(gid, &a, &b, &c); }
else if (gid < g_off_x4) { k = 2u; gpk_rd_a2(gid - g_off_a2, &a, &b, &c); }
else if (gid < g_off_fa) { gpk_rd_x4(gid - g_off_x4, &is_lm, &a, &b, &c, &d_pk); k = is_lm ? 5u : 4u; }
else { k = 3u; gpk_rd_fa(gid - g_off_fa, &a, &b, &c, &d_pk, &e_pk); }
if (k == 6u) {
return gw_check3(gid, 0u, a, b, c);
} else if (k == 2u) {
return gw_check3(gid, 0u, c, lit_neg(a), lit_neg(b));
} else if (k == 1u) {
uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c);
uint32_t nu = (va == 0u ? 1u : 0u) + (vb == 0u ? 1u : 0u) + (vc == 0u ? 1u : 0u);
if (nu > 1u) return 0;
{
uint32_t ba = (va == 1u ? 1u : 0u), bb = (vb == 1u ? 1u : 0u), bc = (vc == 1u ? 1u : 0u);
if (nu == 0u) {
if ((ba ^ bb ^ bc) == 0u) return 0;
{
uint32_t sub = (ba ? 0u : 2u) + (bb ? 0u : 1u);
if (ba && bb && bc) { g_confl_l0=lit_neg(a); g_confl_l1=lit_neg(b); g_confl_l2=lit_neg(c); }
else if (ba && !bb && !bc) { g_confl_l0=lit_neg(a); g_confl_l1=b; g_confl_l2=c; }
else if (!ba && bb && !bc) { g_confl_l0=a; g_confl_l1=lit_neg(b); g_confl_l2=c; }
else { g_confl_l0=a; g_confl_l1=b; g_confl_l2=lit_neg(c); }
(void)sub;
g_confl_rsn = 0x20000000u; g_confl_len = 3u;
return 1;
}
}
if (va == 0u) {
uint16_t force = (bb ^ bc) ? a : lit_neg(a);
uint32_t sub = bb ? (bc ? 0u : 2u) : (bc ? 3u : 1u);
enqueue_lit_sub(force, gid, sub);
} else if (vb == 0u) {
uint16_t force = (ba ^ bc) ? b : lit_neg(b);
uint32_t sub = ba ? (bc ? 0u : 1u) : (bc ? 3u : 2u);
enqueue_lit_sub(force, gid, sub);
} else {
uint16_t force = (ba ^ bb) ? c : lit_neg(c);
uint32_t sub = ba ? (bb ? 0u : 1u) : (bb ? 2u : 3u);
enqueue_lit_sub(force, gid, sub);
}
return 0;
}
} else if (k == 7u) {
uint16_t d = d_pk;
uint16_t na = lit_neg(a), nb = lit_neg(b), nc = lit_neg(c), nd = lit_neg(d);
uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c), vd = lit_val(d);
uint8_t vna = neg_v(va), vnb = neg_v(vb), vnc = neg_v(vc), vnd = neg_v(vd);
int rc;
rc = gw_check3_v(gid, 0u, na, vna, nb, vnb, d, vd); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); }
rc = gw_check3_v(gid, 1u, na, vna, nc, vnc, d, vd); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); }
rc = gw_check3_v(gid, 2u, nb, vnb, nc, vnc, d, vd); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); }
rc = gw_check3_v(gid, 3u, a, va, b, vb, nd, vnd); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); vnd=neg_v(vd); }
rc = gw_check3_v(gid, 4u, a, va, c, vc, nd, vnd); if (rc == 1) return 1;
if (rc == 2) { vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); vnd=neg_v(vd); }
rc = gw_check3_v(gid, 5u, b, vb, c, vc, nd, vnd); if (rc == 1) return 1;
return 0;
} else if (k == 3u) {
uint16_t d = d_pk, e = e_pk;
uint16_t na = lit_neg(a), nb = lit_neg(b), nc = lit_neg(c), nd = lit_neg(d), ne = lit_neg(e);
uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c), vd = lit_val(d), ve = lit_val(e);
uint8_t vna = neg_v(va), vnb = neg_v(vb), vnc = neg_v(vc), vnd = neg_v(vd), vne = neg_v(ve);
int rc;
rc = gw_check3_v(gid, 0u, na, vna, nb, vnb, e, ve); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 1u, na, vna, nc, vnc, e, ve); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 2u, nb, vnb, nc, vnc, e, ve); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 3u, a, va, b, vb, ne, vne); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 4u, a, va, c, vc, ne, vne); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 5u, b, vb, c, vc, ne, vne); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 6u, e, ve, d, vd, na, vna); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 7u, e, ve, d, vd, nb, vnb); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 8u, e, ve, d, vd, nc, vnc); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 9u, ne, vne, nd, vnd, a, va); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 10u, ne, vne, nd, vnd, b, vb); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); ve=lit_val(e); vna=neg_v(va); vnb=neg_v(vb); vnc=neg_v(vc); vnd=neg_v(vd); vne=neg_v(ve); }
rc = gw_check3_v(gid, 11u, ne, vne, nd, vnd, c, vc); if (rc == 1) return 1;
if (rc == 2) { va=lit_val(a); vb=lit_val(b); vc=lit_val(c); vd=lit_val(d); }
{
uint32_t nu = (va == 0u ? 1u : 0u) + (vb == 0u ? 1u : 0u) + (vc == 0u ? 1u : 0u) + (vd == 0u ? 1u : 0u);
if (nu <= 1u) {
uint32_t ba = (va == 1u ? 1u : 0u), bb = (vb == 1u ? 1u : 0u), bc = (vc == 1u ? 1u : 0u), bd = (vd == 1u ? 1u : 0u);
if (nu == 0u) {
if ((ba ^ bb ^ bc ^ bd) != 0u) {
g_confl_l0 = ba ? na : a; g_confl_l1 = bb ? nb : b; g_confl_l2 = bc ? nc : c; g_confl_l3 = bd ? nd : d;
g_confl_rsn = 0x20000000u; g_confl_len = 4u;
return 1;
}
} else {
uint32_t fa = (va == 0u) ? (bb ^ bc ^ bd) : (ba ^ 1u);
uint32_t fb = (vb == 0u) ? (ba ^ bc ^ bd) : (bb ^ 1u);
uint32_t fc = (vc == 0u) ? (ba ^ bb ^ bd) : (bc ^ 1u);
uint32_t s = (fa << 2) | (fb << 1) | fc;
uint16_t force = (va == 0u) ? (fa ? a : na) : (vb == 0u) ? (fb ? b : nb) : (vc == 0u) ? (fc ? c : nc) : ((ba^bb^bc) ? d : nd);
enqueue_lit_sub(force, gid, 12u + s);
}
}
}
return 0;
} else if (k == 4u) {
uint16_t d = d_pk;
uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c), vd = lit_val(d);
uint32_t nu = (va == 0u ? 1u : 0u) + (vb == 0u ? 1u : 0u) + (vc == 0u ? 1u : 0u) + (vd == 0u ? 1u : 0u);
if (nu > 1u) return 0;
{
uint32_t ba = (va == 1u ? 1u : 0u), bb = (vb == 1u ? 1u : 0u), bc = (vc == 1u ? 1u : 0u), bd = (vd == 1u ? 1u : 0u);
if (nu == 0u) {
if ((ba ^ bb ^ bc ^ bd) == 0u) return 0;
g_confl_l0 = ba ? lit_neg(a) : a; g_confl_l1 = bb ? lit_neg(b) : b;
g_confl_l2 = bc ? lit_neg(c) : c; g_confl_l3 = bd ? lit_neg(d) : d;
g_confl_rsn = 0x20000000u; g_confl_len = 4u;
return 1;
}
{
uint32_t fa = (va == 0u) ? (bb ^ bc ^ bd) : (ba ^ 1u);
uint32_t fb = (vb == 0u) ? (ba ^ bc ^ bd) : (bb ^ 1u);
uint32_t fc = (vc == 0u) ? (ba ^ bb ^ bd) : (bc ^ 1u);
uint32_t s = (fa << 2) | (fb << 1) | fc;
uint16_t force = (va == 0u) ? (fa ? a : lit_neg(a))
: (vb == 0u) ? (fb ? b : lit_neg(b))
: (vc == 0u) ? (fc ? c : lit_neg(c))
: ((ba^bb^bc) ? d : lit_neg(d));
enqueue_lit_sub(force, gid, s);
}
return 0;
}
} else {
uint16_t d = d_pk;
if (gw_check4(gid, 0u, a, b, c, lit_neg(d))) return 1;
if (gw_check4(gid, 1u, lit_neg(a), lit_neg(b), lit_neg(c), d)) return 1;
return 0;
}
}
static void rebuild_irred_watches(void) {
uint32_t i, tot = 0u;
wc_lc_reset();
g_wc_vg_tag = 0xFFFFFFFFu;
{
uint32_t nx2 = 0u, na2 = 0u, nx4 = 0u, nfa = 0u, nb_pair = 0u;
for (i = 0u; i < g_ngates && !g_unsat_root && !g_trial_abort; i++) {
uint16_t r0 = b_rd_g0(i), r1 = b_rd_g1(i), r2 = b_rd_g2(i);
uint32_t k = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint16_t a = (uint16_t)(r0 & 0x7FFFu), b = (uint16_t)(r1 & 0x7FFFu), c = (uint16_t)(r2 & 0x7FFFu);
if (k == 0u) {
if (nb_pair + 2u > 8192u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
b_lc_wr(24576u + nb_pair++, a); b_lc_wr(24576u + nb_pair++, b);
} else if (k == 2u) {
if (nb_pair + 4u > 8192u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
b_lc_wr(24576u + nb_pair++, lit_neg(c)); b_lc_wr(24576u + nb_pair++, a);
b_lc_wr(24576u + nb_pair++, lit_neg(c)); b_lc_wr(24576u + nb_pair++, b);
na2++;
} else if (k == 1u) nx2++;
else if (k == 4u || k == 5u) nx4++;
else if (k == 3u) nfa++;
else { g_build_overflow = 1u; g_trial_abort = 1u; return; }
}
if (nx2 > ((1024u + 64u) * 5u) || na2 > ((128u + 64u) * 5u) || nx4 > (256u * 4u) || nfa > ((1024u + 256u) * 3u)) {
g_build_overflow = 1u; g_trial_abort = 1u; return;
}
g_ng_x2 = nx2; g_ng_a2 = na2; g_ng_x4 = nx4; g_ng_fa = nfa;
g_off_a2 = nx2; g_off_x4 = nx2 + na2; g_off_fa = nx2 + na2 + nx4;
for (i = 0u; i < 11520u; i++) b_lc_wr(i, 0u);
{
uint32_t cx2 = 0u, ca2 = 0u, cx4 = 0u, cfa = 0u;
for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
uint16_t r0 = b_rd_g0(i), r1 = b_rd_g1(i), r2 = b_rd_g2(i);
uint32_t k = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint16_t a = (uint16_t)(r0 & 0x7FFFu), b = (uint16_t)(r1 & 0x7FFFu), c = (uint16_t)(r2 & 0x7FFFu);
uint16_t d = (uint16_t)(b_rd_g3(i) & 0x7FFFu), e = (uint16_t)(b_rd_g4(i) & 0x7FFFu);
uint32_t np = gate_pin_count(k);
uint32_t v0, v1, v2, v3, v4;
if (k == 0u) continue;
if (k == 1u) gpk_wr_x2(cx2++, a, b, c);
else if (k == 2u) gpk_wr_a2(ca2++, a, b, c);
else if (k == 4u) gpk_wr_x4(cx4++, 0u, a, b, c, d);
else if (k == 5u) gpk_wr_x4(cx4++, 1u, a, b, c, d);
else gpk_wr_fa(cfa++, a, b, c, d, e);
v0 = lit_var(a); v1 = lit_var(b);
v2 = (np > 2u) ? lit_var(c) : 0u;
v3 = (np > 3u) ? lit_var(d) : 0u;
v4 = (np > 4u) ? lit_var(e) : 0u;
if (v0 > 0u) b_lc_wr(v0, (uint16_t)(b_lc_rd(v0) + 1u));
if (v1 > 0u && v1 != v0) b_lc_wr(v1, (uint16_t)(b_lc_rd(v1) + 1u));
if (np > 2u && v2 > 0u && v2 != v0 && v2 != v1) b_lc_wr(v2, (uint16_t)(b_lc_rd(v2) + 1u));
if (np > 3u && v3 > 0u && v3 != v0 && v3 != v1 && v3 != v2) b_lc_wr(v3, (uint16_t)(b_lc_rd(v3) + 1u));
if (np > 4u && v4 > 0u && v4 != v0 && v4 != v1 && v4 != v2 && v4 != v3) b_lc_wr(v4, (uint16_t)(b_lc_rd(v4) + 1u));
}
}
g_ngates = g_off_fa + nfa;
for (i = 0u; i < 11520u; i++) {
uint32_t c = (uint32_t)b_lc_rd(i);
if (tot + c > 36864u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
wc_wr_g_vg_head(i,(uint16_t)tot);
b_lc_wr(11520u + i, (uint16_t)tot);
tot += c;
}
{
uint32_t cx2 = 0u, ca2 = 0u, cx4 = 0u, cfa = 0u;
uint32_t raw_ng = 0u;
(void)cx2; (void)ca2; (void)cx4; (void)cfa; (void)raw_ng;
g_wc_x2_tag = 0xFFFFFFFFu; g_wc_a2_tag = 0xFFFFFFFFu; g_wc_x4_tag = 0xFFFFFFFFu; g_wc_fa_tag = 0xFFFFFFFFu;
g_wc_x2_tag2[0]=g_wc_x2_tag2[1]=0xFFFFFFFFu; g_wc_fa_tag2[0]=g_wc_fa_tag2[1]=0xFFFFFFFFu;
for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
uint16_t a=0u, b=0u, c=0u, d=0u, e=0u, cur;
uint32_t is_lm = 0u, np, v0, v1, v2, v3, v4;
if (i < g_off_a2) { gpk_rd_x2(i, &a, &b, &c); np = 3u; }
else if (i < g_off_x4) { gpk_rd_a2(i - g_off_a2, &a, &b, &c); np = 3u; }
else if (i < g_off_fa) { gpk_rd_x4(i - g_off_x4, &is_lm, &a, &b, &c, &d); np = 4u; }
else { gpk_rd_fa(i - g_off_fa, &a, &b, &c, &d, &e); np = 5u; }
v0 = lit_var(a); v1 = lit_var(b);
v2 = (np > 2u) ? lit_var(c) : 0u;
v3 = (np > 3u) ? lit_var(d) : 0u;
v4 = (np > 4u) ? lit_var(e) : 0u;
if (v0 > 0u) { cur = b_lc_rd(11520u + v0); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v0, (uint16_t)(cur + 1u)); }
if (v1 > 0u && v1 != v0) { cur = b_lc_rd(11520u + v1); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v1, (uint16_t)(cur + 1u)); }
if (np > 2u && v2 > 0u && v2 != v0 && v2 != v1) { cur = b_lc_rd(11520u + v2); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v2, (uint16_t)(cur + 1u)); }
if (np > 3u && v3 > 0u && v3 != v0 && v3 != v1 && v3 != v2) { cur = b_lc_rd(11520u + v3); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v3, (uint16_t)(cur + 1u)); }
if (np > 4u && v4 > 0u && v4 != v0 && v4 != v1 && v4 != v2 && v4 != v3) { cur = b_lc_rd(11520u + v4); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v4, (uint16_t)(cur + 1u)); }
}
}
for (i = 0u; i < (11520u << 1); i++) { wr_g_bin_head(i, 0xFFFFu); wr_g_lw_head(i, 0xFFFFu); }
{ uint32_t _wi; for (_wi = 0u; _wi < (11520u >> 4); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab7_left) g_wr_ab7_left--; else g_trial_abort = 1u; } g_bin_has[_wi] = 0u; } g_wc_bh_tag = 0xFFFFFFFFu; g_wc_bh_dirty = 0u; }
g_bin_nslots = 0u;
for (i = 0u; i < nb_pair && !g_unsat_root && !g_trial_abort; i += 2u) {
uint16_t ba = b_lc_rd(24576u + i);
uint16_t bb = b_lc_rd(24576u + i + 1u);
if (!add_bin_clause(ba, bb)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
}
}
g_ic_ncls = g_ngates;
g_ic_pool_top = tot;
lc_all_reset();
wc_lw_wb_reset();
g_wc_vg_tag = 0xFFFFFFFFu;
g_wc_x2_tag = 0xFFFFFFFFu; g_wc_a2_tag = 0xFFFFFFFFu; g_wc_x4_tag = 0xFFFFFFFFu; g_wc_fa_tag = 0xFFFFFFFFu;
g_wc_x2_tag2[0]=g_wc_x2_tag2[1]=0xFFFFFFFFu; g_wc_fa_tag2[0]=g_wc_fa_tag2[1]=0xFFFFFFFFu;
g_wc_vh_tag = 0xFFFFFFFFu;
g_wc_vh2_tag[0]=g_wc_vh2_tag[1]=0xFFFFFFFFu;
}
static int gw_initial_propagate(void) {
uint32_t i;
for (i = 0u; i < g_ngates && !g_unsat_root && !g_trial_abort; i++) {
if (eval_gate_prop(i)) return 1;
}
return g_unsat_root ? 1 : 0;
}
static inline uint32_t ror32(uint32_t x, uint32_t n) {
return shr_u32(x, n) | shl_u32(x, 32u - n);
}
static inline void b3_g(uint32_t v[16], int a, int b, int c, int d, uint32_t x, uint32_t y) {
v[a] += v[b] + x; v[d] = ror32(v[d] ^ v[a], 16u);
v[c] += v[d]; v[b] = ror32(v[b] ^ v[c], 12u);
v[a] += v[b] + y; v[d] = ror32(v[d] ^ v[a], 8u);
v[c] += v[d]; v[b] = ror32(v[b] ^ v[c], 7u);
}
static void blake3_r3_compress(const uint32_t cv[8], const uint32_t m[16],
uint32_t ctr_lo, uint32_t ctr_hi, uint32_t blen,
uint32_t flags, uint32_t out[8]) {
uint32_t v[16], w[16], p[16];
uint32_t i, r;
for (i = 0u; i < 8u; i++) v[i] = cv[i];
v[8] = 0x6A09E667u; v[9] = 0xBB67AE85u; v[10] = 0x3C6EF372u; v[11] = 0xA54FF53Au;
v[12] = ctr_lo; v[13] = ctr_hi; v[14] = blen; v[15] = flags;
for (i = 0u; i < 16u; i++) w[i] = m[i];
for (r = 0u; r < 3u; r++) {
b3_g(v, 0, 4, 8, 12, w[ 0], w[ 1]);
b3_g(v, 1, 5, 9, 13, w[ 2], w[ 3]);
b3_g(v, 2, 6, 10, 14, w[ 4], w[ 5]);
b3_g(v, 3, 7, 11, 15, w[ 6], w[ 7]);
b3_g(v, 0, 5, 10, 15, w[ 8], w[ 9]);
b3_g(v, 1, 6, 11, 12, w[10], w[11]);
b3_g(v, 2, 7, 8, 13, w[12], w[13]);
b3_g(v, 3, 4, 9, 14, w[14], w[15]);
if (r < 2u) {
p[ 0] = w[ 2]; p[ 1] = w[ 6]; p[ 2] = w[ 3]; p[ 3] = w[10];
p[ 4] = w[ 7]; p[ 5] = w[ 0]; p[ 6] = w[ 4]; p[ 7] = w[13];
p[ 8] = w[ 1]; p[ 9] = w[11]; p[10] = w[12]; p[11] = w[ 5];
p[12] = w[ 9]; p[13] = w[14]; p[14] = w[15]; p[15] = w[ 8];
for (i = 0u; i < 16u; i++) w[i] = p[i];
}
}
for (i = 0u; i < 8u; i++) out[i] = v[i] ^ v[i + 8u];
}
static inline uint16_t uf_find(uint16_t l) {
uint16_t p = 0u, cur = l;
uint32_t steps;
for (steps = 0u; steps < 16384u && !g_trial_abort; steps++) {
uint32_t v = (uint32_t)(cur >> 1);
if (!dec_uf_step()) return 0u;
uint16_t par;
if (v == 0u) return (uint16_t)(cur ^ p);
par = b_rd_uf(v);
if ((uint32_t)(par >> 1) == v) return (uint16_t)(cur ^ p);
p ^= (cur & 1u);
cur = par;
}
g_trial_abort = 1u;
return 0u;
}
static void uf_eq(uint16_t a, uint16_t b) {
uint16_t ra, rb;
uint32_t va, vb;
if (g_unsat_root || g_trial_abort) return;
ra = uf_find(a);
rb = uf_find(b);
if (ra == rb) return;
if ((ra ^ rb) == 1u) { g_unsat_root = 1u; return; }
va = lit_var(ra);
vb = lit_var(rb);
if (va < vb) b_wr_uf(vb, (uint16_t)(ra ^ (rb & 1u)));
else b_wr_uf(va, (uint16_t)(rb ^ (ra & 1u)));
}
static uint16_t b_new_var(void) {
uint32_t v;
uint16_t l;
if (g_nvars >= 16384u - 1u) { g_build_overflow = 1u; g_trial_abort = 1u; return 0u; }
v = g_nvars++;
l = (uint16_t)(v << 1);
b_wr_uf(v, l);
return l;
}
static void b_emit_gate(uint8_t kind, uint16_t a, uint16_t b, uint16_t c, uint16_t d, uint16_t e) {
uint32_t gid;
if (g_unsat_root || g_trial_abort) return;
if (g_ngates >= 14336u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
gid = g_ngates++;
b_wr_g0(gid, (uint16_t)((a & 0x7FFFu) | (((uint16_t)(kind & 1u)) << 15)));
b_wr_g1(gid, (uint16_t)((b & 0x7FFFu) | (((uint16_t)((kind >> 1) & 1u)) << 15)));
b_wr_g2(gid, (uint16_t)((c & 0x7FFFu) | (((uint16_t)((kind >> 2) & 1u)) << 15)));
b_wr_g3(gid, (uint16_t)(d & 0x7FFFu));
b_wr_g4(gid, (uint16_t)(e & 0x7FFFu));
}
static uint16_t b_xor2(uint16_t a, uint16_t b) {
uint16_t o;
a = uf_find(a); b = uf_find(b);
if (a == 0u) return b;
if (b == 0u) return a;
if (a == 1u) return lit_neg(b);
if (b == 1u) return lit_neg(a);
if (a == b) return 0u;
if ((a ^ b) == 1u) return 1u;
o = b_new_var();
b_emit_gate(1u, a, b, o, 0u, 0u);
return o;
}
static uint16_t b_and2(uint16_t a, uint16_t b) {
uint16_t o;
a = uf_find(a); b = uf_find(b);
if (a == 0u || b == 0u) return 0u;
if (a == 1u) return b;
if (b == 1u) return a;
if (a == b) return a;
if ((a ^ b) == 1u) return 0u;
o = b_new_var();
b_emit_gate(2u, a, b, o, 0u, 0u);
return o;
}
static void b_fa(uint16_t a, uint16_t b, uint16_t c, uint16_t *os, uint16_t *oc) {
a = uf_find(a); b = uf_find(b); c = uf_find(c);
if (a == 0u) { *os = b_xor2(b, c); *oc = b_and2(b, c); return; }
if (b == 0u) { *os = b_xor2(a, c); *oc = b_and2(a, c); return; }
if (c == 0u) { *os = b_xor2(a, b); *oc = b_and2(a, b); return; }
if (a == 1u) { *os = lit_neg(b_xor2(b, c)); *oc = lit_neg(b_and2(lit_neg(b), lit_neg(c))); return; }
if (b == 1u) { *os = lit_neg(b_xor2(a, c)); *oc = lit_neg(b_and2(lit_neg(a), lit_neg(c))); return; }
if (c == 1u) { *os = lit_neg(b_xor2(a, b)); *oc = lit_neg(b_and2(lit_neg(a), lit_neg(b))); return; }
if (a == b) { *os = c; *oc = a; return; }
if ((a ^ b) == 1u) { *os = lit_neg(c); *oc = c; return; }
if (a == c) { *os = b; *oc = a; return; }
if ((a ^ c) == 1u) { *os = lit_neg(b); *oc = b; return; }
if (b == c) { *os = a; *oc = b; return; }
if ((b ^ c) == 1u) { *os = lit_neg(a); *oc = a; return; }
*os = b_new_var();
*oc = b_new_var();
b_emit_gate(3u, a, b, c, *os, *oc);
}
static inline void v_copy(uint32_t dst, uint32_t src) {
uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, b_rd_lv(src, j));
}
static void v_zero(uint32_t dst) {
uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, 0u);
}
static inline void v_const(uint32_t dst, uint32_t val) {
uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, bit_at32(val, j) ? 1u : 0u);
}
static void v_new(uint32_t dst) {
uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, b_new_var());
}
static inline void v_eq(uint32_t a, uint32_t b) {
uint32_t j;
for (j = 0u; j < 32u; j++) { uint16_t _va = b_rd_lv(a, j); uint16_t _vb = b_rd_lv(b, j); uf_eq(_va, _vb); }
}
static inline void v_eq_xor(uint32_t a, uint32_t b, uint32_t mask) {
uint32_t j;
for (j = 0u; j < 32u; j++) {
uint16_t bv = b_rd_lv(b, j);
uf_eq(b_rd_lv(a, j), bit_at32(mask, j) ? lit_neg(bv) : bv);
}
}
static inline int v_is_zero(uint32_t a) {
uint32_t j;
for (j = 0u; j < 32u; j++) {
if (uf_find(b_rd_lv(a, j)) != 0u) return 0;
}
return 1;
}
static inline void v_ror(uint32_t dst, uint32_t src, uint32_t r) {
uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, b_rd_lv(src, (j + r) & 31u));
}
static inline void v_xor(uint32_t dst, uint32_t a, uint32_t b) {
uint32_t j;
for (j = 0u; j < 32u; j++) { uint16_t _va = b_rd_lv(a, j); uint16_t _vb = b_rd_lv(b, j); b_wr_lv(dst, j, b_xor2(_va, _vb)); }
}
static void v_add_c(uint32_t dst, uint32_t co, uint32_t x, uint32_t y) {
uint32_t j;
uint16_t c = 0u;
for (j = 0u; j < 32u; j++) {
uint16_t sv, nc, xj = b_rd_lv(x, j), yj = b_rd_lv(y, j);
b_wr_lv(co, j, c);
if (j < 31u) {
b_fa(xj, yj, c, &sv, &nc);
b_wr_lv(dst, j, sv);
c = nc;
} else {
uint16_t t = b_xor2(xj, yj);
b_wr_lv(dst, j, b_xor2(t, c));
}
}
}
static void v_add(uint32_t dst, uint32_t x, uint32_t y) {
v_add_c(dst, (16384u + ((uint32_t)(147u) << 5)), x, y);
}
static void v_add_const(uint32_t dst, uint32_t x, uint32_t k) {
v_const((16384u + ((uint32_t)(144u) << 5)), k);
v_add_c(dst, (16384u + ((uint32_t)(147u) << 5)), x, (16384u + ((uint32_t)(144u) << 5)));
}
static void c_mod_diff(uint32_t a, uint32_t b, uint32_t d) {
v_add_const((16384u + ((uint32_t)(145u) << 5)), a, d);
v_eq(b, (16384u + ((uint32_t)(145u) << 5)));
}
static void c_mod_diff_known_xor(uint32_t a, uint32_t k, uint32_t rx) {
uint32_t c = k ^ rx;
uint32_t j;
if ((c & 1u) != 0u) { g_unsat_root = 1u; return; }
for (j = 0u; j < 31u; j++) {
uint32_t kj = bit_at32(k, j);
uint32_t cj = bit_at32(c, j);
uint32_t cn = bit_at32(c, j + 1u);
if (kj != cj) {
uf_eq(b_rd_lv(a, j), cn ? 1u : 0u);
} else if (cn != kj) {
g_unsat_root = 1u;
return;
}
}
}
static void dual_add_diff(uint32_t sA, uint32_t sB, uint32_t dz,
uint32_t xA, uint32_t yA,
uint32_t xB, uint32_t yB,
uint32_t dx, uint32_t dy) {
uint32_t j;
uint16_t cA = 0u, cB = 0u, cur_dco = 0u, prev_did = 0xFFFFu;
(void)prev_did;
if (v_is_zero(dx) && v_is_zero(dy)) {
v_add(sA, xA, yA);
v_copy(sB, sA);
v_zero(dz);
return;
}
for (j = 0u; j < 32u; j++) {
uint16_t xa = uf_find(b_rd_lv(xA, j)), ya = uf_find(b_rd_lv(yA, j));
uint16_t xb = uf_find(b_rd_lv(xB, j)), yb = uf_find(b_rd_lv(yB, j));
uint16_t ca = uf_find(cA), cb = uf_find(cB);
uint16_t ncA = 0u, ncB = 0u, dzi, next_dco = 0xFFFFu, dci_j_saved = 0u;
(void)dci_j_saved;
b_wr_lv((16384u + ((uint32_t)(147u) << 5)), j, ca);
b_wr_lv((16384u + ((uint32_t)(148u) << 5)), j, cb);
if (ca == cb && xa == xb && ya == yb) {
if (j < 31u) {
{ uint16_t _sv; b_fa(xa, ya, ca, &_sv, &ncA); b_wr_lv(sA, j, _sv); }
} else {
b_wr_lv(sA, j, b_xor2(b_xor2(xa, ya), ca));
}
b_wr_lv(sB, j, b_rd_lv(sA, j));
b_wr_lv(dz, j, 0u);
cA = ncA;
cB = ncA;
cur_dco = 0u;
prev_did = 0xFFFFu;
continue;
}
if (j < 31u) {
{ uint16_t _sv; b_fa(xa, ya, ca, &_sv, &ncA); b_wr_lv(sA, j, _sv); }
{ uint16_t _sv; b_fa(xb, yb, cb, &_sv, &ncB); b_wr_lv(sB, j, _sv); }
} else {
b_wr_lv(sA, j, b_xor2(b_xor2(xa, ya), ca));
b_wr_lv(sB, j, b_xor2(b_xor2(xb, yb), cb));
}
cA = ncA;
cB = ncB;
{ uint16_t _sa = b_rd_lv(sA, j); uint16_t _sb = b_rd_lv(sB, j); dzi = b_xor2(_sa, _sb); }
b_wr_lv(dz, j, dzi);
if (j == 0u) {
uint16_t _dx0 = b_rd_lv(dx, 0); uint16_t _dy0 = b_rd_lv(dy, 0); uint16_t t = b_xor2(_dx0, _dy0);
uf_eq(t, dzi);
} else {
uint16_t p0 = uf_find(b_rd_lv(dx, j - 1u));
uint16_t p1 = uf_find(b_rd_lv(dy, j - 1u));
uint16_t p2 = uf_find(b_rd_lv(dz, j - 1u));
uint16_t a0 = uf_find(b_rd_lv(dx, j));
uint16_t b0 = uf_find(b_rd_lv(dy, j));
uint16_t d0 = uf_find(dzi);
uint16_t dci_for_prev = 0xFFFFu;
if (p0 == p1 && p1 == p2) {
if (cur_dco != 0xFFFFu) uf_eq(cur_dco, p0);
if (p0 == 0u) {
uf_eq(ca, cb);
uf_eq(b_xor2(a0, b0), d0);
dci_for_prev = 0u;
} else if (p0 == 1u) {
uf_eq(ca, lit_neg(cb));
uf_eq(b_xor2(a0, b0), lit_neg(d0));
dci_for_prev = 1u;
} else {
uint16_t dci = b_xor2(ca, cb);
uf_eq(dci, p0);
dci_for_prev = dci;
b_emit_gate(4u, a0, b0, p0, d0, 0u);
}
} else {
uint16_t dci;
if (cur_dco != 0xFFFFu) {
dci = uf_find(cur_dco);
if (dci == 0u) uf_eq(ca, cb);
else if (dci == 1u) uf_eq(ca, lit_neg(cb));
else b_emit_gate(1u, ca, cb, dci, 0u, 0u);
} else {
dci = uf_find(b_xor2(ca, cb));
}
dci_for_prev = dci;
if (!(a0 == 0u && b0 == 0u && dci == 0u && d0 == 0u)) {
b_emit_gate(4u, a0, b0, dci, d0, 0u);
}
if (!(lit_var(p0) == 0u && lit_var(p1) == 0u && lit_var(p2) == 0u)) {
b_emit_gate(5u, p0, p1, p2, dci, 0u);
}
}
(void)dci_for_prev;
}
if (j < 31u) {
uint16_t dxj = uf_find(b_rd_lv(dx, j));
uint16_t dyj = uf_find(b_rd_lv(dy, j));
uint16_t dcj = (cur_dco != 0xFFFFu) ? uf_find(cur_dco) : 0xFFFFu;
int kx, ky, kc;
ca = uf_find(ca);
cb = uf_find(cb);
kx = (xa == xb || dxj == 0u) ? 0 : (((xa ^ xb) == 1u || dxj == 1u) ? 1 : -1);
ky = (ya == yb || dyj == 0u) ? 0 : (((ya ^ yb) == 1u || dyj == 1u) ? 1 : -1);
kc = (ca == cb || dcj == 0u) ? 0 : (((ca ^ cb) == 1u || dcj == 1u) ? 1 : -1);
if (kx >= 0 && ky >= 0 && kc >= 0) {
if (kx == 0 && ky == 0 && kc == 0) { uf_eq(ncA, ncB); next_dco = 0u; }
else if (kx == 1 && ky == 1 && kc == 1) { uf_eq(ncA, lit_neg(ncB)); next_dco = 1u; }
else if (kx == 0 && ky == 1 && kc == 0) next_dco = b_xor2(xa, ca);
else if (kx == 1 && ky == 0 && kc == 0) next_dco = b_xor2(ya, ca);
else if (kx == 0 && ky == 0 && kc == 1) next_dco = b_xor2(xa, ya);
else if (kx == 0 && ky == 1 && kc == 1) next_dco = lit_neg(b_xor2(ya, ca));
else if (kx == 1 && ky == 0 && kc == 1) next_dco = lit_neg(b_xor2(xa, ca));
else next_dco = lit_neg(b_xor2(xa, ya));
}
}
cur_dco = next_dco;
}
}
static void dual_xor_ror(uint32_t zA, uint32_t zB, uint32_t dz,
uint32_t xA, uint32_t yA,
uint32_t dx, uint32_t dy, uint32_t rot) {
v_xor((16384u + ((uint32_t)(144u) << 5)), xA, yA);
v_ror(zA, (16384u + ((uint32_t)(144u) << 5)), rot);
v_xor((16384u + ((uint32_t)(145u) << 5)), dx, dy);
v_ror(dz, (16384u + ((uint32_t)(145u) << 5)), rot);
v_xor(zB, zA, dz);
}
static void g_single(uint32_t s_base, int a, int b, int c, int d,
uint32_t mx, uint32_t my) {
v_add((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(a) << 5)), (s_base + ((uint32_t)(b) << 5)));
v_add((s_base + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(146u) << 5)), mx);
v_xor((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(d) << 5)), (s_base + ((uint32_t)(a) << 5)));
v_ror((s_base + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(146u) << 5)), 16u);
v_add((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(c) << 5)), (s_base + ((uint32_t)(d) << 5)));
v_copy((s_base + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(146u) << 5)));
v_xor((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(b) << 5)), (s_base + ((uint32_t)(c) << 5)));
v_ror((s_base + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(146u) << 5)), 12u);
v_add((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(a) << 5)), (s_base + ((uint32_t)(b) << 5)));
v_add((s_base + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(146u) << 5)), my);
v_xor((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(d) << 5)), (s_base + ((uint32_t)(a) << 5)));
v_ror((s_base + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(146u) << 5)), 8u);
v_add((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(c) << 5)), (s_base + ((uint32_t)(d) << 5)));
v_copy((s_base + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(146u) << 5)));
v_xor((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(b) << 5)), (s_base + ((uint32_t)(c) << 5)));
v_ror((s_base + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(146u) << 5)), 7u);
}
static void force_step_eq(uint32_t vA, uint32_t vB, uint32_t dv) {
v_zero((16384u + ((uint32_t)(144u) << 5)));
v_eq(dv, (16384u + ((uint32_t)(144u) << 5)));
v_eq(vA, vB);
v_copy(vB, vA);
v_zero(dv);
}
static void force_step_xor(uint32_t vA, uint32_t vB, uint32_t dv, uint32_t mask) {
v_const((16384u + ((uint32_t)(144u) << 5)), mask);
v_eq(dv, (16384u + ((uint32_t)(144u) << 5)));
v_eq_xor(vA, vB, mask);
v_copy(dv, (16384u + ((uint32_t)(144u) << 5)));
}
static void g_dual(int a, int b, int c, int d,
uint32_t mxA, uint32_t myA,
uint32_t mxB, uint32_t myB,
uint32_t dmx, uint32_t dmy,
uint32_t eq_mask, uint32_t xor_mask,
uint32_t xor_lo, uint32_t xor_hi) {
dual_add_diff((16384u + ((uint32_t)(173u) << 5)), (16384u + ((uint32_t)(174u) << 5)), (16384u + ((uint32_t)(175u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)), ((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(a) << 5)), ((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(b) << 5)), ((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(a) << 5)), ((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(b) << 5)));
dual_add_diff((16384u + ((uint32_t)(149u) << 5)), (16384u + ((uint32_t)(157u) << 5)), (16384u + ((uint32_t)(165u) << 5)), (16384u + ((uint32_t)(173u) << 5)), mxA, (16384u + ((uint32_t)(174u) << 5)), mxB, (16384u + ((uint32_t)(175u) << 5)), dmx);
if (eq_mask & 1u) force_step_eq((16384u + ((uint32_t)(149u) << 5)), (16384u + ((uint32_t)(157u) << 5)), (16384u + ((uint32_t)(165u) << 5)));
if (xor_mask & 1u) force_step_xor((16384u + ((uint32_t)(149u) << 5)), (16384u + ((uint32_t)(157u) << 5)), (16384u + ((uint32_t)(165u) << 5)), xor_lo);
dual_xor_ror((16384u + ((uint32_t)(150u) << 5)), (16384u + ((uint32_t)(158u) << 5)), (16384u + ((uint32_t)(166u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(149u) << 5)), ((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(165u) << 5)), 16u);
if (eq_mask & 2u) force_step_eq((16384u + ((uint32_t)(150u) << 5)), (16384u + ((uint32_t)(158u) << 5)), (16384u + ((uint32_t)(166u) << 5)));
if (xor_mask & 2u) force_step_xor((16384u + ((uint32_t)(150u) << 5)), (16384u + ((uint32_t)(158u) << 5)), (16384u + ((uint32_t)(166u) << 5)), xor_hi);
dual_add_diff((16384u + ((uint32_t)(151u) << 5)), (16384u + ((uint32_t)(159u) << 5)), (16384u + ((uint32_t)(167u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(150u) << 5)), ((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(158u) << 5)), ((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(166u) << 5)));
if (eq_mask & 4u) force_step_eq((16384u + ((uint32_t)(151u) << 5)), (16384u + ((uint32_t)(159u) << 5)), (16384u + ((uint32_t)(167u) << 5)));
if (xor_mask & 4u) force_step_xor((16384u + ((uint32_t)(151u) << 5)), (16384u + ((uint32_t)(159u) << 5)), (16384u + ((uint32_t)(167u) << 5)), xor_lo);
dual_xor_ror((16384u + ((uint32_t)(152u) << 5)), (16384u + ((uint32_t)(160u) << 5)), (16384u + ((uint32_t)(168u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(151u) << 5)), ((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(167u) << 5)), 12u);
if (eq_mask & 8u) force_step_eq((16384u + ((uint32_t)(152u) << 5)), (16384u + ((uint32_t)(160u) << 5)), (16384u + ((uint32_t)(168u) << 5)));
if (xor_mask & 8u) force_step_xor((16384u + ((uint32_t)(152u) << 5)), (16384u + ((uint32_t)(160u) << 5)), (16384u + ((uint32_t)(168u) << 5)), xor_lo);
dual_add_diff((16384u + ((uint32_t)(176u) << 5)), (16384u + ((uint32_t)(177u) << 5)), (16384u + ((uint32_t)(178u) << 5)), (16384u + ((uint32_t)(149u) << 5)), (16384u + ((uint32_t)(152u) << 5)), (16384u + ((uint32_t)(157u) << 5)), (16384u + ((uint32_t)(160u) << 5)), (16384u + ((uint32_t)(165u) << 5)), (16384u + ((uint32_t)(168u) << 5)));
dual_add_diff((16384u + ((uint32_t)(153u) << 5)), (16384u + ((uint32_t)(161u) << 5)), (16384u + ((uint32_t)(169u) << 5)), (16384u + ((uint32_t)(176u) << 5)), myA, (16384u + ((uint32_t)(177u) << 5)), myB, (16384u + ((uint32_t)(178u) << 5)), dmy);
if (eq_mask & 16u) force_step_eq((16384u + ((uint32_t)(153u) << 5)), (16384u + ((uint32_t)(161u) << 5)), (16384u + ((uint32_t)(169u) << 5)));
if (xor_mask & 16u) force_step_xor((16384u + ((uint32_t)(153u) << 5)), (16384u + ((uint32_t)(161u) << 5)), (16384u + ((uint32_t)(169u) << 5)), xor_hi);
dual_xor_ror((16384u + ((uint32_t)(154u) << 5)), (16384u + ((uint32_t)(162u) << 5)), (16384u + ((uint32_t)(170u) << 5)), (16384u + ((uint32_t)(150u) << 5)), (16384u + ((uint32_t)(153u) << 5)), (16384u + ((uint32_t)(166u) << 5)), (16384u + ((uint32_t)(169u) << 5)), 8u);
if (eq_mask & 32u) force_step_eq((16384u + ((uint32_t)(154u) << 5)), (16384u + ((uint32_t)(162u) << 5)), (16384u + ((uint32_t)(170u) << 5)));
if (eq_mask & 256u) {
v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(153u) << 5))); v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(154u) << 5)));
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(161u) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(162u) << 5)));
v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(169u) << 5))); v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(170u) << 5)));
return;
}
dual_add_diff((16384u + ((uint32_t)(155u) << 5)), (16384u + ((uint32_t)(163u) << 5)), (16384u + ((uint32_t)(171u) << 5)), (16384u + ((uint32_t)(151u) << 5)), (16384u + ((uint32_t)(154u) << 5)), (16384u + ((uint32_t)(159u) << 5)), (16384u + ((uint32_t)(162u) << 5)), (16384u + ((uint32_t)(167u) << 5)), (16384u + ((uint32_t)(170u) << 5)));
if (eq_mask & 64u) force_step_eq((16384u + ((uint32_t)(155u) << 5)), (16384u + ((uint32_t)(163u) << 5)), (16384u + ((uint32_t)(171u) << 5)));
if (xor_mask & 64u) force_step_xor((16384u + ((uint32_t)(155u) << 5)), (16384u + ((uint32_t)(163u) << 5)), (16384u + ((uint32_t)(171u) << 5)), xor_lo);
dual_xor_ror((16384u + ((uint32_t)(156u) << 5)), (16384u + ((uint32_t)(164u) << 5)), (16384u + ((uint32_t)(172u) << 5)), (16384u + ((uint32_t)(152u) << 5)), (16384u + ((uint32_t)(155u) << 5)), (16384u + ((uint32_t)(168u) << 5)), (16384u + ((uint32_t)(171u) << 5)), 7u);
if (eq_mask & 128u) force_step_eq((16384u + ((uint32_t)(156u) << 5)), (16384u + ((uint32_t)(164u) << 5)), (16384u + ((uint32_t)(172u) << 5)));
v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(153u) << 5))); v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(156u) << 5))); v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(155u) << 5))); v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(154u) << 5)));
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(161u) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(164u) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(163u) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(162u) << 5)));
v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(169u) << 5))); v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(172u) << 5))); v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(171u) << 5))); v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(170u) << 5)));
}
static void g_single_sync(int a, int b, int c, int d, uint32_t mx, uint32_t my) {
g_single((16384u + ((uint32_t)(0u) << 5)), a, b, c, d, mx, my);
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(a) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(b) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)));
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(c) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(c) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(d) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)));
}
static void g_single_sync_partial(int a, int b, int c, int d,
uint32_t mx, uint32_t my,
uint32_t need_d2) {
v_add((16384u + ((uint32_t)(146u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)));
v_add(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(146u) << 5)), mx);
v_xor((16384u + ((uint32_t)(146u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)));
v_ror(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(146u) << 5)), 16u);
v_add((16384u + ((uint32_t)(146u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(c) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)));
v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(146u) << 5)));
v_xor((16384u + ((uint32_t)(146u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(c) << 5)));
v_ror(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(146u) << 5)), 12u);
v_add((16384u + ((uint32_t)(146u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)));
v_add(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(146u) << 5)), my);
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(a) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)));
if (need_d2) {
v_xor((16384u + ((uint32_t)(146u) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)));
v_ror(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(146u) << 5)), 8u);
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(d) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)));
}
}
static void permute_vec16(uint32_t dst_base, uint32_t src_base) {
v_copy((dst_base + ((uint32_t)( 0) << 5)), (src_base + ((uint32_t)( 2) << 5))); v_copy((dst_base + ((uint32_t)( 1) << 5)), (src_base + ((uint32_t)( 6) << 5))); v_copy((dst_base + ((uint32_t)( 2) << 5)), (src_base + ((uint32_t)( 3) << 5))); v_copy((dst_base + ((uint32_t)( 3) << 5)), (src_base + ((uint32_t)(10) << 5)));
v_copy((dst_base + ((uint32_t)( 4) << 5)), (src_base + ((uint32_t)( 7) << 5))); v_copy((dst_base + ((uint32_t)( 5) << 5)), (src_base + ((uint32_t)( 0) << 5))); v_copy((dst_base + ((uint32_t)( 6) << 5)), (src_base + ((uint32_t)( 4) << 5))); v_copy((dst_base + ((uint32_t)( 7) << 5)), (src_base + ((uint32_t)(13) << 5)));
v_copy((dst_base + ((uint32_t)( 8) << 5)), (src_base + ((uint32_t)( 1) << 5))); v_copy((dst_base + ((uint32_t)( 9) << 5)), (src_base + ((uint32_t)(11) << 5))); v_copy((dst_base + ((uint32_t)(10) << 5)), (src_base + ((uint32_t)(12) << 5))); v_copy((dst_base + ((uint32_t)(11) << 5)), (src_base + ((uint32_t)( 5) << 5)));
v_copy((dst_base + ((uint32_t)(12) << 5)), (src_base + ((uint32_t)( 9) << 5))); v_copy((dst_base + ((uint32_t)(13) << 5)), (src_base + ((uint32_t)(14) << 5))); v_copy((dst_base + ((uint32_t)(14) << 5)), (src_base + ((uint32_t)(15) << 5))); v_copy((dst_base + ((uint32_t)(15) << 5)), (src_base + ((uint32_t)( 8) << 5)));
}
static inline uint32_t gate_pin_count(uint32_t kind) {
if (kind == 0u) return 2u;
if (kind == 1u || kind == 2u || kind == 6u) return 3u;
if (kind == 3u) return 5u;
return 4u;
}
static void finalize_gates_and_csr(void) {
uint32_t i, out_ng = 0u;
for (i = 0u; i < 768u && !g_trial_abort; i++) {
uint16_t l = b_rd_mc(i);
b_wr_mc(i, uf_find(l));
}
{
uint32_t pass;
for (pass = 0u; pass < 64u && !g_trial_abort && !g_unsat_root; pass++) {
uint32_t changed = 0u;
out_ng = 0u;
for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
uint16_t r0 = b_rd_g0(i);
uint16_t r1 = b_rd_g1(i);
uint16_t r2 = b_rd_g2(i);
uint16_t r3 = b_rd_g3(i);
uint16_t r4 = b_rd_g4(i);
uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint32_t np = gate_pin_count(kind);
uint16_t p0, p1, p2, p3, p4;
p0 = uf_find((uint16_t)(r0 & 0x7FFFu));
p1 = uf_find((uint16_t)(r1 & 0x7FFFu));
p2 = (np > 2u) ? uf_find((uint16_t)(r2 & 0x7FFFu)) : 0u;
p3 = (np > 3u) ? uf_find((uint16_t)(r3 & 0x7FFFu)) : 0u;
p4 = (np > 4u) ? uf_find((uint16_t)(r4 & 0x7FFFu)) : 0u;
if (kind == 0u) {
if (p0 == 1u || p1 == 1u || (p0 ^ p1) == 1u) { changed = 1u; continue; }
if (p0 == 0u) { uf_eq(p1, 1u); changed = 1u; continue; }
if (p1 == 0u || p0 == p1) { uf_eq(p0, 1u); changed = 1u; continue; }
} else if (kind == 6u) {
if (p0 == 1u || p1 == 1u || p2 == 1u ||
(p0 ^ p1) == 1u || (p0 ^ p2) == 1u || (p1 ^ p2) == 1u) { changed = 1u; continue; }
if (p0 == 0u || p0 == p1 || p0 == p2) { kind = 0u; p0 = p1; p1 = p2; p2 = 0u; changed = 1u; }
else if (p1 == 0u || p1 == p2) { kind = 0u; p1 = p2; p2 = 0u; changed = 1u; }
else if (p2 == 0u) { kind = 0u; p2 = 0u; changed = 1u; }
} else if (kind == 1u) {
if (lit_var(p0) == lit_var(p1)) {
uf_eq(p2, ((p0 ^ p1) & 1u) ? 1u : 0u); changed = 1u; continue;
}
if (lit_var(p0) == lit_var(p2)) {
uf_eq(p1, ((p0 ^ p2) & 1u) ? 1u : 0u); changed = 1u; continue;
}
if (lit_var(p1) == lit_var(p2)) {
uf_eq(p0, ((p1 ^ p2) & 1u) ? 1u : 0u); changed = 1u; continue;
}
if (lit_var(p0) == 0u) { uf_eq(p1, (p0 & 1u) ? lit_neg(p2) : p2); changed = 1u; continue; }
if (lit_var(p1) == 0u) { uf_eq(p0, (p1 & 1u) ? lit_neg(p2) : p2); changed = 1u; continue; }
if (lit_var(p2) == 0u) { uf_eq(p0, (p2 & 1u) ? lit_neg(p1) : p1); changed = 1u; continue; }
} else if (kind == 4u) {
if (lit_var(p0) == lit_var(p1)) { uf_eq(p2, ((p0 ^ p1) & 1u) ? lit_neg(p3) : p3); changed = 1u; continue; }
if (lit_var(p0) == lit_var(p2)) { uf_eq(p1, ((p0 ^ p2) & 1u) ? lit_neg(p3) : p3); changed = 1u; continue; }
if (lit_var(p0) == lit_var(p3)) { uf_eq(p1, ((p0 ^ p3) & 1u) ? lit_neg(p2) : p2); changed = 1u; continue; }
if (lit_var(p1) == lit_var(p2)) { uf_eq(p0, ((p1 ^ p2) & 1u) ? lit_neg(p3) : p3); changed = 1u; continue; }
if (lit_var(p1) == lit_var(p3)) { uf_eq(p0, ((p1 ^ p3) & 1u) ? lit_neg(p2) : p2); changed = 1u; continue; }
if (lit_var(p2) == lit_var(p3)) { uf_eq(p0, ((p2 ^ p3) & 1u) ? lit_neg(p1) : p1); changed = 1u; continue; }
if (lit_var(p0) == 0u) { kind = 1u; p0 = (p0 & 1u) ? lit_neg(p1) : p1; p1 = p2; p2 = p3; p3 = 0u; changed = 1u; }
else if (lit_var(p1) == 0u) { kind = 1u; p1 = (p1 & 1u) ? lit_neg(p2) : p2; p2 = p3; p3 = 0u; changed = 1u; }
else if (lit_var(p2) == 0u) { kind = 1u; p2 = (p2 & 1u) ? lit_neg(p3) : p3; p3 = 0u; changed = 1u; }
else if (lit_var(p3) == 0u) { kind = 1u; p2 = (p3 & 1u) ? lit_neg(p2) : p2; p3 = 0u; changed = 1u; }
} else if (kind == 2u) {
if (p0 == 0u || p1 == 0u || (p0 ^ p1) == 1u) { uf_eq(p2, 0u); changed = 1u; continue; }
if (p0 == 1u) { uf_eq(p2, p1); changed = 1u; continue; }
if (p1 == 1u || p0 == p1) { uf_eq(p2, p0); changed = 1u; continue; }
if (p2 == 1u) { uf_eq(p0, 1u); uf_eq(p1, 1u); changed = 1u; continue; }
if (p2 == 0u) { kind = 0u; p0 = lit_neg(p0); p1 = lit_neg(p1); p2 = 0u; changed = 1u; }
else if (p2 == p0) { kind = 0u; p0 = lit_neg(p0); p2 = 0u; changed = 1u; }
else if (p2 == p1) { kind = 0u; p1 = lit_neg(p1); p2 = 0u; changed = 1u; }
else if ((p2 ^ p0) == 1u) { uf_eq(p0, 1u); uf_eq(p1, 0u); changed = 1u; continue; }
else if ((p2 ^ p1) == 1u) { uf_eq(p1, 1u); uf_eq(p0, 0u); changed = 1u; continue; }
} else if (kind == 7u) {
if (p0 == p1) { uf_eq(p3, p0); changed = 1u; continue; }
if ((p0 ^ p1) == 1u) { uf_eq(p3, p2); changed = 1u; continue; }
if (p0 == p2) { uf_eq(p3, p0); changed = 1u; continue; }
if ((p0 ^ p2) == 1u) { uf_eq(p3, p1); changed = 1u; continue; }
if (p1 == p2) { uf_eq(p3, p1); changed = 1u; continue; }
if ((p1 ^ p2) == 1u) { uf_eq(p3, p0); changed = 1u; continue; }
if (lit_var(p1) == 0u) { uint16_t t = p0; p0 = p1; p1 = t; }
else if (lit_var(p2) == 0u) { uint16_t t = p0; p0 = p2; p2 = t; }
if (p0 == 0u) { kind = 2u; p0 = p1; p1 = p2; p2 = p3; p3 = 0u; changed = 1u; }
else if (p0 == 1u) { kind = 2u; p0 = lit_neg(p1); p1 = lit_neg(p2); p2 = lit_neg(p3); p3 = 0u; changed = 1u; }
} else if (kind == 3u) {
if (p0 == p1) { uf_eq(p3, p2); uf_eq(p4, p0); changed = 1u; continue; }
if ((p0 ^ p1) == 1u) { uf_eq(p3, lit_neg(p2)); uf_eq(p4, p2); changed = 1u; continue; }
if (p0 == p2) { uf_eq(p3, p1); uf_eq(p4, p0); changed = 1u; continue; }
if ((p0 ^ p2) == 1u) { uf_eq(p3, lit_neg(p1)); uf_eq(p4, p1); changed = 1u; continue; }
if (p1 == p2) { uf_eq(p3, p0); uf_eq(p4, p1); changed = 1u; continue; }
if ((p1 ^ p2) == 1u) { uf_eq(p3, lit_neg(p0)); uf_eq(p4, p0); changed = 1u; continue; }
if (p3 == p0) { uf_eq(p1, p2); uf_eq(p4, p1); changed = 1u; continue; }
if ((p3 ^ p0) == 1u) { uf_eq(p1, lit_neg(p2)); uf_eq(p4, p0); changed = 1u; continue; }
if (p3 == p1) { uf_eq(p0, p2); uf_eq(p4, p0); changed = 1u; continue; }
if ((p3 ^ p1) == 1u) { uf_eq(p0, lit_neg(p2)); uf_eq(p4, p1); changed = 1u; continue; }
if (p3 == p2) { uf_eq(p0, p1); uf_eq(p4, p0); changed = 1u; continue; }
if ((p3 ^ p2) == 1u) { uf_eq(p0, lit_neg(p1)); uf_eq(p4, p2); changed = 1u; continue; }
if (p4 == p3) { uf_eq(p0, p3); uf_eq(p1, p3); uf_eq(p2, p3); changed = 1u; continue; }
if ((p4 ^ p0) == 1u) { uf_eq(p1, p4); uf_eq(p2, p4); uf_eq(p3, p0); changed = 1u; continue; }
if ((p4 ^ p1) == 1u) { uf_eq(p0, p4); uf_eq(p2, p4); uf_eq(p3, p1); changed = 1u; continue; }
if ((p4 ^ p2) == 1u) { uf_eq(p0, p4); uf_eq(p1, p4); uf_eq(p3, p2); changed = 1u; continue; }
if (p4 == 1u && p3 == 1u) { uf_eq(p0, 1u); uf_eq(p1, 1u); uf_eq(p2, 1u); changed = 1u; continue; }
if (p4 == 0u && p3 == 0u) { uf_eq(p0, 0u); uf_eq(p1, 0u); uf_eq(p2, 0u); changed = 1u; continue; }
if (lit_var(p1) == 0u) { uint16_t t = p0; p0 = p1; p1 = t; }
else if (lit_var(p2) == 0u) { uint16_t t = p0; p0 = p2; p2 = t; }
if (p0 == 0u) {
if (p3 == 1u) { uf_eq(p1, lit_neg(p2)); uf_eq(p4, 0u); changed = 1u; continue; }
if (p3 == 0u) { uf_eq(p1, p2); uf_eq(p4, p1); changed = 1u; continue; }
if (p4 == 1u) { uf_eq(p1, 1u); uf_eq(p2, 1u); uf_eq(p3, 0u); changed = 1u; continue; }
} else if (p0 == 1u) {
if (p3 == 0u) { uf_eq(p1, lit_neg(p2)); uf_eq(p4, 1u); changed = 1u; continue; }
if (p3 == 1u) { uf_eq(p1, p2); uf_eq(p4, p1); changed = 1u; continue; }
if (p4 == 0u) { uf_eq(p1, 0u); uf_eq(p2, 0u); uf_eq(p3, 1u); changed = 1u; continue; }
}
} else {
if ((p0 ^ p1) == 1u || (p0 ^ p2) == 1u || (p1 ^ p2) == 1u ||
p3 == p0 || p3 == p1 || p3 == p2) { changed = 1u; continue; }
if (p0 == p1 && p1 == p2) { uf_eq(p3, p0); changed = 1u; continue; }
if (p0 == p2) { uint16_t t = p1; p1 = p2; p2 = t; }
else if (p1 == p2) { uint16_t t = p0; p0 = p2; p2 = t; }
if (p0 == p1) {
if ((p3 ^ p0) == 1u) { uf_eq(p2, lit_neg(p0)); changed = 1u; continue; }
if ((p3 ^ p2) == 1u) { uf_eq(p3, p0); uf_eq(p2, lit_neg(p0)); changed = 1u; continue; }
if (p2 == 0u) { kind = 0u; p1 = lit_neg(p3); p2 = 0u; p3 = 0u; changed = 1u; }
else if (p2 == 1u) { kind = 0u; p0 = lit_neg(p0); p1 = p3; p2 = 0u; p3 = 0u; changed = 1u; }
else if (p0 == 0u) { kind = 0u; p0 = p2; p1 = lit_neg(p3); p2 = 0u; p3 = 0u; changed = 1u; }
else if (p0 == 1u) { kind = 0u; p0 = lit_neg(p2); p1 = p3; p2 = 0u; p3 = 0u; changed = 1u; }
else if (p3 == 0u) { kind = 0u; p0 = lit_neg(p0); p1 = lit_neg(p2); p2 = 0u; p3 = 0u; changed = 1u; }
else if (p3 == 1u) { kind = 0u; p1 = p2; p2 = 0u; p3 = 0u; changed = 1u; }
}
}
b_wr_g0(out_ng, (uint16_t)(p0 | (((uint16_t)(kind & 1u)) << 15)));
b_wr_g1(out_ng, (uint16_t)(p1 | (((uint16_t)((kind >> 1) & 1u)) << 15)));
b_wr_g2(out_ng, (uint16_t)(p2 | (((uint16_t)((kind >> 2) & 1u)) << 15)));
b_wr_g3(out_ng, p3);
b_wr_g4(out_ng, p4);
out_ng++;
}
g_ngates = out_ng;
if (!changed) break;
}
for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
uint16_t r0 = b_rd_g0(i);
uint16_t r1 = b_rd_g1(i);
uint16_t r2 = b_rd_g2(i);
uint16_t r3 = b_rd_g3(i);
uint16_t r4 = b_rd_g4(i);
uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint32_t np = gate_pin_count(kind);
uint16_t p0 = uf_find((uint16_t)(r0 & 0x7FFFu));
uint16_t p1 = uf_find((uint16_t)(r1 & 0x7FFFu));
uint16_t p2 = (np > 2u) ? uf_find((uint16_t)(r2 & 0x7FFFu)) : 0u;
uint16_t p3 = (np > 3u) ? uf_find((uint16_t)(r3 & 0x7FFFu)) : 0u;
uint16_t p4 = (np > 4u) ? uf_find((uint16_t)(r4 & 0x7FFFu)) : 0u;
b_wr_g0(i, (uint16_t)(p0 | (((uint16_t)(kind & 1u)) << 15)));
b_wr_g1(i, (uint16_t)(p1 | (((uint16_t)((kind >> 1) & 1u)) << 15)));
b_wr_g2(i, (uint16_t)(p2 | (((uint16_t)((kind >> 2) & 1u)) << 15)));
b_wr_g3(i, p3);
b_wr_g4(i, p4);
}
}
for (i = 0u; i < 768u && !g_trial_abort; i++) {
uint16_t l = b_rd_mc(i);
b_wr_mc(i, uf_find(l));
}
if (g_trial_abort || g_unsat_root) return;
{
const uint32_t B_REMAP_OFF = 24576u;
const uint32_t B_USED_OFF = 40960u;
uint32_t new_nv = 1u;
for (i = 0u; i < 1024u; i++) b_lc_wr(B_USED_OFF + i, 0u);
for (i = 0u; i < 768u && !g_trial_abort; i++) {
uint32_t uv = lit_var(b_rd_mc(i));
if (uv > 0u && uv < g_nvars) {
uint32_t wi = B_USED_OFF + (uv >> 4);
uint16_t bm = shl1_16(uv & 15u);
uint16_t old = b_lc_rd(wi);
if (!(old & bm)) b_lc_wr(wi, (uint16_t)(old | bm));
}
}
for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
uint16_t r0 = b_rd_g0(i), r1 = b_rd_g1(i), r2 = b_rd_g2(i);
uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint32_t np = gate_pin_count(kind), pk;
uint16_t ps[5];
ps[0] = (uint16_t)(r0 & 0x7FFFu); ps[1] = (uint16_t)(r1 & 0x7FFFu);
ps[2] = (np > 2u) ? (uint16_t)(r2 & 0x7FFFu) : 0u;
ps[3] = (np > 3u) ? (uint16_t)(b_rd_g3(i) & 0x7FFFu) : 0u;
ps[4] = (np > 4u) ? (uint16_t)(b_rd_g4(i) & 0x7FFFu) : 0u;
for (pk = 0u; pk < np; pk++) {
uint32_t uv = lit_var(ps[pk]);
if (uv > 0u && uv < g_nvars) {
uint32_t wi = B_USED_OFF + (uv >> 4);
uint16_t bm = shl1_16(uv & 15u);
uint16_t old = b_lc_rd(wi);
if (!(old & bm)) b_lc_wr(wi, (uint16_t)(old | bm));
}
}
}
b_lc_wr(B_REMAP_OFF, 0u);
for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
uint16_t root = uf_find((uint16_t)(i << 1));
uint32_t wi = B_USED_OFF + (i >> 4);
uint16_t bm = shl1_16(i & 15u);
if (lit_var(root) == i && (b_lc_rd(wi) & bm) != 0u) {
if (new_nv >= 11520u - 1u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
b_lc_wr(B_REMAP_OFF + i, (uint16_t)new_nv);
new_nv++;
} else {
b_lc_wr(B_REMAP_OFF + i, 0u);
}
}
if (g_trial_abort) return;
for (i = 0u; i < 768u && !g_trial_abort; i++) {
uint16_t l = b_rd_mc(i);
uint32_t ov = lit_var(l);
if (ov != 0u) {
uint16_t nv = b_lc_rd(B_REMAP_OFF + ov);
if (nv == 0u) { g_trial_abort = 1u; return; }
b_wr_mc(i, (uint16_t)((nv << 1) | (l & 1u)));
}
}
for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
uint16_t r0 = b_rd_g0(i), r1 = b_rd_g1(i), r2 = b_rd_g2(i);
uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint32_t np = gate_pin_count(kind), pk;
uint16_t ps[5];
ps[0] = (uint16_t)(r0 & 0x7FFFu); ps[1] = (uint16_t)(r1 & 0x7FFFu);
ps[2] = (np > 2u) ? (uint16_t)(r2 & 0x7FFFu) : 0u;
ps[3] = (np > 3u) ? (uint16_t)(b_rd_g3(i) & 0x7FFFu) : 0u;
ps[4] = (np > 4u) ? (uint16_t)(b_rd_g4(i) & 0x7FFFu) : 0u;
for (pk = 0u; pk < np; pk++) {
uint32_t ov = lit_var(ps[pk]);
if (ov != 0u) {
uint16_t nv = b_lc_rd(B_REMAP_OFF + ov);
if (nv == 0u) { g_trial_abort = 1u; return; }
ps[pk] = (uint16_t)((nv << 1) | (ps[pk] & 1u));
}
}
b_wr_g0(i, (uint16_t)(ps[0] | (((uint16_t)(kind & 1u)) << 15)));
b_wr_g1(i, (uint16_t)(ps[1] | (((uint16_t)((kind >> 1) & 1u)) << 15)));
b_wr_g2(i, (uint16_t)(ps[2] | (((uint16_t)((kind >> 2) & 1u)) << 15)));
b_wr_g3(i, ps[3]);
b_wr_g4(i, ps[4]);
}
g_nvars = new_nv;
}
if (g_trial_abort || g_unsat_root) return;
}
static void build_kpin_instance(const uint32_t cv1[8]) {
uint32_t i, j;
solver_clear_mutable();
if (g_trial_abort) return;
for (i = 0u; i < 8u; i++) {
uint32_t pin_bits_w = pin_mask_word(i);
for (j = 0u; j < 32u; j++) {
uint32_t is_pinned = bit_at32(pin_bits_w, j);
uint16_t l = is_pinned ? ((bit_at32(cv1[i], j)) ? 1u : 0u) : b_new_var();
b_wr_lv(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(i) << 5)), j, l);
b_wr_lv(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(i) << 5)), j, l);
b_wr_lv(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(i) << 5)), j, 0u);
b_wr_mc(512u + (i << 5) + j, l);
}
}
{
uint32_t init8[8] = {0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au, 0u, 0u, 64u, 10u};
for (i = 0u; i < 8u; i++) {
v_const(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(8u + i) << 5)), init8[i]);
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(8u + i) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(8u + i) << 5)));
v_zero(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(8u + i) << 5)));
}
}
for (i = 0u; i < 16u; i++) {
if (i == 2u && pin_mask_word(1u) == 0xFFFFFFFFu && pin_mask_word(5u) == 0xFFFFFFFFu) {
v_const(((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)), (uint32_t)(0xF196E3F0u - cv1[1] - cv1[5]));
} else if (i == 3u && pin_mask_word(5u) == 0xFFFFFFFFu) {
uint32_t _x5 = cv1[5] ^ 0x9F58A01Bu;
uint32_t _r12 = (_x5 >> 12u) | (_x5 << 20u);
v_const(((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)), (uint32_t)(0x92E7B938u - _r12));
} else {
v_new(((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)));
}
for (j = 0u; j < 32u; j++) b_wr_mc((i << 5) + j, b_rd_lv(((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)), j));
if (i == 2u || i == 3u || i == 11u || i == 13u) {
uint32_t dm = (i == 2u) ? (((uint32_t)B3_KA << 16) + (uint32_t)B3_KA) : (i == 3u) ? ((uint32_t)B3_KB << 16) : (i == 11u) ? (0u - ((uint32_t)B3_KA << 16)) : (0u - (uint32_t)B3_KA);
v_add_const(((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(i) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)), dm);
for (j = 0u; j < 32u; j++) {
b_wr_lv(((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(i) << 5)), j, (bit_at32(dm, j)) ? lit_neg(b_rd_lv((16384u + ((uint32_t)(147u) << 5)), j)) : b_rd_lv((16384u + ((uint32_t)(147u) << 5)), j));
}
} else {
v_copy(((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(i) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)));
v_zero(((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(i) << 5)));
}
}
g_single_sync(0, 4, 8, 12, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(0) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(1) << 5)));
g_dual(1, 5, 9, 13, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(2) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(3) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(2) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(3) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(2) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(3) << 5)), 64u, 0u, 0u, 0u);
g_single_sync(2, 6, 10, 14, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(4) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(5) << 5)));
g_single_sync(3, 7, 11, 15, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(6) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(7) << 5)));
g_dual(0, 5, 10, 15, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(8) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(9) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(8) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(9) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(8) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(9) << 5)), 64u, 0u, 0u, 0u);
g_dual(1, 6, 11, 12, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(10) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(11) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(10) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(11) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(10) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(11) << 5)), 128u, 0u, 0u, 0u);
g_dual(2, 7, 8, 13, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(12) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(13) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(12) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(13) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(12) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(13) << 5)), 17u, 0u, 0u, 0u);
g_single_sync(3, 4, 9, 14, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(14) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(15) << 5)));
c_mod_diff(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(7) << 5)), ((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(7) << 5)), B3_KA);
for (j = 0u; j < 32u; j++) {
uf_eq(b_rd_lv(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(7) << 5)), j), (bit_at32(B3_KA, j)) ? lit_neg(b_rd_lv((16384u + ((uint32_t)(147u) << 5)), j)) : b_rd_lv((16384u + ((uint32_t)(147u) << 5)), j));
}
permute_vec16((16384u + ((uint32_t)(96u) << 5)), (16384u + ((uint32_t)(48u) << 5)));
permute_vec16((16384u + ((uint32_t)(112u) << 5)), (16384u + ((uint32_t)(64u) << 5)));
permute_vec16((16384u + ((uint32_t)(128u) << 5)), (16384u + ((uint32_t)(80u) << 5)));
g_dual(0, 4, 8, 12, ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(0) << 5)), ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(1) << 5)), ((16384u + ((uint32_t)(112u) << 5)) + ((uint32_t)(0) << 5)), ((16384u + ((uint32_t)(112u) << 5)) + ((uint32_t)(1) << 5)), ((16384u + ((uint32_t)(128u) << 5)) + ((uint32_t)(0) << 5)), ((16384u + ((uint32_t)(128u) << 5)) + ((uint32_t)(1) << 5)), 236u, 0u, 0u, 0u);
g_dual(1, 5, 9, 13, ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(2) << 5)), ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(3) << 5)), ((16384u + ((uint32_t)(112u) << 5)) + ((uint32_t)(2) << 5)), ((16384u + ((uint32_t)(112u) << 5)) + ((uint32_t)(3) << 5)), ((16384u + ((uint32_t)(128u) << 5)) + ((uint32_t)(2) << 5)), ((16384u + ((uint32_t)(128u) << 5)) + ((uint32_t)(3) << 5)), 118u, 0u, 0u, 0u);
g_single_sync(2, 6, 10, 14, ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(4) << 5)), ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(5) << 5)));
g_dual(3, 7, 11, 15, ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(6) << 5)), ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(7) << 5)), ((16384u + ((uint32_t)(112u) << 5)) + ((uint32_t)(6) << 5)), ((16384u + ((uint32_t)(112u) << 5)) + ((uint32_t)(7) << 5)), ((16384u + ((uint32_t)(128u) << 5)) + ((uint32_t)(6) << 5)), ((16384u + ((uint32_t)(128u) << 5)) + ((uint32_t)(7) << 5)), 216u, 0u, 0u, 0u);
g_dual(0, 5, 10, 15, ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(8) << 5)), ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(9) << 5)), ((16384u + ((uint32_t)(112u) << 5)) + ((uint32_t)(8) << 5)), ((16384u + ((uint32_t)(112u) << 5)) + ((uint32_t)(9) << 5)), ((16384u + ((uint32_t)(128u) << 5)) + ((uint32_t)(8) << 5)), ((16384u + ((uint32_t)(128u) << 5)) + ((uint32_t)(9) << 5)), 160u, 90u, ((uint32_t)B3_KB << 16), ((uint32_t)B3_KB << 16));
c_mod_diff_known_xor((16384u + ((uint32_t)(150u) << 5)), ((uint32_t)B3_KB << 16), ((uint32_t)B3_KB << 16));
g_single_sync(1, 6, 11, 12, ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(10) << 5)), ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(11) << 5)));
g_single_sync_partial(2, 7, 8, 13, ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(12) << 5)), ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(13) << 5)), 0u);
g_single_sync_partial(3, 4, 9, 14, ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(14) << 5)), ((16384u + ((uint32_t)(96u) << 5)) + ((uint32_t)(15) << 5)), 1u);
c_mod_diff_known_xor(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(0) << 5)), (0u - ((uint32_t)B3_KB << 16)), ((uint32_t)B3_KB << 16));
c_mod_diff_known_xor(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(10) << 5)), ((uint32_t)B3_KB << 16), ((uint32_t)B3_KB << 16));
permute_vec16((16384u + ((uint32_t)(48u) << 5)), (16384u + ((uint32_t)(96u) << 5)));
permute_vec16((16384u + ((uint32_t)(64u) << 5)), (16384u + ((uint32_t)(112u) << 5)));
permute_vec16((16384u + ((uint32_t)(80u) << 5)), (16384u + ((uint32_t)(128u) << 5)));
g_dual(2, 6, 10, 14, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(4) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(5) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(4) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(5) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(4) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(5) << 5)), 236u | 256u, 19u, (uint32_t)B3_RX, ((uint32_t)B3_RX << 16));
c_mod_diff_known_xor((16384u + ((uint32_t)(149u) << 5)), (0u - (uint32_t)B3_KA), (uint32_t)B3_RX);
c_mod_diff_known_xor((16384u + ((uint32_t)(150u) << 5)), (0u - ((uint32_t)B3_KB << 16)), ((uint32_t)B3_RX << 16));
c_mod_diff_known_xor(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(2) << 5)), ((uint32_t)B3_KA << 16), ((uint32_t)B3_RX << 16));
finalize_gates_and_csr();
}
static void vmtf_rescale(void) {
uint32_t cur = g_vmtf_tail, st = 1u, steps = 0u;
while (cur != 0xFFFFu && steps < 11520u) {
wr_g_vmtf_stamp(cur, (uint16_t)(st++));
cur = (uint32_t)rd_g_vmtf_next(cur);
steps++;
}
g_vmtf_cur_stamp = (st > 0u) ? (st - 1u) : 0u;
}
static inline void vmtf_enqueue_front(uint32_t v) {
uint16_t old_h = (uint16_t)g_vmtf_head;
if (g_vmtf_cur_stamp >= 65500u) vmtf_rescale();
g_vmtf_cur_stamp++;
wr_g_vmtf_stamp(v, (uint16_t)g_vmtf_cur_stamp);
wr_g_vmtf_next(v, (0xFFFFu));
wr_g_vmtf_prev(v, (old_h));
if (old_h != 0xFFFFu) wr_g_vmtf_next(old_h, ((uint16_t)v));
else g_vmtf_tail = v;
g_vmtf_head = v;
if (get_assign(v) == 0u && !get_elim(v)) g_vmtf_search = v;
}
static inline void vmtf_move_to_front(uint32_t v) {
uint16_t pv, nv;
if (v == g_vmtf_head || v == 0u || v >= g_nvars || get_elim(v)) return;
pv = rd_g_vmtf_prev(v);
nv = rd_g_vmtf_next(v);
if (pv == 0xFFFFu && nv == 0xFFFFu && v != g_vmtf_tail) return;
if (pv != 0xFFFFu) wr_g_vmtf_next(pv, (nv));
else g_vmtf_tail = (uint32_t)nv;
if (nv != 0xFFFFu) wr_g_vmtf_prev(nv, (pv));
if (g_vmtf_cur_stamp >= 65500u) vmtf_rescale();
g_vmtf_cur_stamp++;
wr_g_vmtf_stamp(v, (uint16_t)g_vmtf_cur_stamp);
wr_g_vmtf_prev(v, ((uint16_t)g_vmtf_head));
wr_g_vmtf_next(v, (0xFFFFu));
if (g_vmtf_head != 0xFFFFu) wr_g_vmtf_next(g_vmtf_head, ((uint16_t)v));
g_vmtf_head = v;
if (get_assign(v) == 0u) g_vmtf_search = v;
}
static void vmtf_sift_down_cached(uint32_t start_i, uint32_t n) {
uint32_t i = start_i;
uint16_t kv = rd_g_analyzed(i);
uint16_t ks = rd_g_anl_stamp(i);
uint32_t steps;
for (steps = 0u; steps < 14u; steps++) {
uint32_t l = (i << 1) + 1u, r = l + 1u, best = i;
uint16_t bs = ks, bv = kv;
if (l >= n) break;
{
uint16_t ls = rd_g_anl_stamp(l);
if (ls > bs) { best = l; bs = ls; bv = rd_g_analyzed(l); }
}
if (r < n) {
uint16_t rs = rd_g_anl_stamp(r);
if (rs > bs) { best = r; bs = rs; bv = rd_g_analyzed(r); }
}
if (best == i) break;
wr_g_analyzed(i, bv);
wr_g_anl_stamp(i, bs);
i = best;
}
if (i != start_i) {
wr_g_analyzed(i, kv);
wr_g_anl_stamp(i, ks);
}
}
static void vmtf_bump_analyzed(void) {
uint32_t n = g_analyzed_len, i, j;
if (n > 1u) {
for (i = 0u; i < n; i++) {
uint16_t v = rd_g_analyzed(i);
wr_g_anl_stamp(i, rd_g_vmtf_stamp(v));
}
if (n <= 12u) {
for (i = 1u; i < n; i++) {
uint16_t kv = rd_g_analyzed(i);
uint16_t ks = rd_g_anl_stamp(i);
j = i;
while (j > 0u) {
uint16_t ps = rd_g_anl_stamp(j - 1u);
if (ps <= ks) break;
wr_g_analyzed(j, rd_g_analyzed(j - 1u));
wr_g_anl_stamp(j, ps);
j--;
}
if (j != i) {
wr_g_analyzed(j, kv);
wr_g_anl_stamp(j, ks);
}
}
} else {
for (i = n >> 1; i > 0u; ) { i--; vmtf_sift_down_cached(i, n); }
for (i = n - 1u; i > 0u; i--) {
uint16_t tv = rd_g_analyzed(0u), lv = rd_g_analyzed(i);
uint16_t ts = rd_g_anl_stamp(0u), ls = rd_g_anl_stamp(i);
wr_g_analyzed(i, tv); wr_g_analyzed(0u, lv);
wr_g_anl_stamp(i, ts); wr_g_anl_stamp(0u, ls);
vmtf_sift_down_cached(0u, i);
}
}
}
for (i = 0u; i < n; i++) {
uint32_t v = (uint32_t)rd_g_analyzed(i);
if (v > 0u && v < g_nvars && !get_elim(v) && (get_assign(v) == 0u || rd_g_level(v) > 0u)) {
vmtf_move_to_front(v);
}
}
}
static inline __attribute__((unused)) uint16_t wc_rd_g_heap(uint32_t i) { return (uint16_t)(wc_rd_hp32(i) & 0xFFFFu); }
static inline void wc_wr_g_heap(uint32_t i, uint16_t v) { wc_wr_hp32(i, ((uint32_t)wc_rd_act(v) << 16) | (uint32_t)v); }
static void heap_sift_up_va(uint32_t v, uint32_t va) {
if (!dec_hs_call()) return;
uint32_t start_i = (uint32_t)wc_rd_hpo4(v), i = start_i, steps, ve = (va << 16) | (v & 0xFFFFu);
for (steps = 0u; steps < 8u && i > 0u; steps++) {
uint32_t p = (i - 1u) >> 3;
uint32_t pe = wc_rd_hp32(p);
uint32_t pa = pe >> 16;
if (va <= pa) break;
wc_wr_hp32(i, pe); wc_wr_hpo4(pe & 0xFFFFu,(uint16_t)i); i = p;
}
if (i != start_i) { wc_wr_hp32(i, ve); wc_wr_hpo4(v,(uint16_t)i); }
}
static inline __attribute__((unused)) void heap_sift_up(uint32_t v) { heap_sift_up_va(v, (uint32_t)wc_rd_act(v)); }
static void heap_sift_down_va(uint32_t start_i, uint32_t v, uint32_t va) {
uint32_t i = start_i, steps, ve = (va << 16) | (v & 0xFFFFu);
for (steps = 0u; steps < 8u; steps++) {
uint32_t c0 = (i << 3) + 1u, best = i, best_a = va, be = ve, k;
if (c0 >= g_heap_size) break;
for (k = 0u; k < 8u && c0 + k < g_heap_size; k++) {
uint32_t ce = wc_rd_hp32(c0 + k);
uint32_t ca = ce >> 16;
if (ca > best_a) { best = c0 + k; be = ce; best_a = ca; }
}
if (best == i) break;
wc_wr_hp32(i, be); wc_wr_hpo4(be & 0xFFFFu,(uint16_t)i); i = best;
}
wc_wr_hp32(i, ve); wc_wr_hpo4(v,(uint16_t)i);
}
static inline __attribute__((unused)) void heap_sift_down(uint32_t start_i, uint32_t v) { heap_sift_down_va(start_i, v, (uint32_t)wc_rd_act(v)); }
static void heap32_rescale_all(void) {
uint32_t i;
for (i = 0u; i < g_heap_size; i++) {
uint32_t e = wc_rd_hp32(i), a = e >> 16;
uint32_t na = (a > 0x8000u) ? (a - 0x8000u) : 0u;
if (na != a) wc_wr_hp32(i, (na << 16) | (e & 0xFFFFu));
}
}
static void heap_insert(uint32_t v) {
if (!dec_aux_call()) return;
if (v == 0u || v >= g_nvars || get_elim(v) || get_in_heap(v) || g_heap_size >= 11520u) return;
set_in_heap(v, 1);
{ uint32_t _va = (uint32_t)wc_rd_act(v);
wc_wr_hp32(g_heap_size, (_va << 16) | (v & 0xFFFFu)); wc_wr_hpo4(v,(uint16_t)g_heap_size); g_heap_size++;
heap_sift_up_va(v, _va); }
}
static inline uint32_t log1p_q6(uint32_t d) {
uint32_t q = d >> 6, r = d & 63u;
if (q == 0u) return 64u - ((r >> 1) - (r >> 3) + (r >> 4));
if (q == 1u) return 37u - (r >> 2);
if (q == 2u) return 21u - ((r >> 3) + (r >> 4));
if (q == 3u) return 11u - ((r + 8u) >> 4) - (r >> 5);
if (q == 4u) return 6u - (r >> 4);
if (q == 5u) return 3u - (r >> 5);
if (q == 6u) return (r < 32u) ? 1u : 0u;
return 0u;
}
static void bump_var(uint32_t v) {
if (!dec_aux_call()) return;
if (!g_stable_mode) {
if (g_analyzed_len < 2048u) wr_g_analyzed(g_analyzed_len++, ((uint16_t)v));
return;
}
{
uint32_t cur = (uint32_t)wc_rd_act(v), inc = g_act_inc, a;
if (cur == 0u) a = inc;
else if (cur >= inc) a = cur + log1p_q6(cur - inc);
else a = inc + log1p_q6(inc - cur);
if (a > 0xF000u) {
uint32_t i;
for (i = 1u; i < g_nvars; i++) wc_wr_act(i,((wc_rd_act(i) > 0x8000u) ? (uint16_t)(wc_rd_act(i) - 0x8000u) : 0u));
heap32_rescale_all();
g_act_inc_q8 = (g_act_inc_q8 > (0x8000u << 8)) ? (g_act_inc_q8 - (0x8000u << 8)) : (256u << 8);
g_act_inc = g_act_inc_q8 >> 8;
g_max_act = (g_max_act > 0x8000u) ? (g_max_act - 0x8000u) : 0u;
a = (a > 0x8000u) ? (a - 0x8000u) : 0u;
}
if (a > g_max_act) g_max_act = a;
wc_wr_act(v,((uint16_t)a));
if (get_in_heap(v)) { wc_wr_hp32((uint32_t)wc_rd_hpo4(v), (a << 16) | (v & 0xFFFFu)); heap_sift_up_va(v, a); }
}
}
static void rebuild_order_structures(void) {
uint32_t i;
g_heap_size = 0u;
g_vmtf_head = 0xFFFFu; g_vmtf_tail = 0xFFFFu; g_vmtf_search = 0xFFFFu; g_vmtf_cur_stamp = 0u;
{ uint32_t _wi; for (_wi = 0u; _wi < (11520u >> 5); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab6_left) g_wr_ab6_left--; else { g_trial_abort = 1u; return; } } g_in_heap[_wi] = 0u; } g_wc_ih_tag = 0xFFFFFFFFu; g_wc_ih_dirty = 0u; }
for (i = 1u; i < g_nvars; i++) {
wr_g_vmtf_prev(i, (0xFFFFu)); wr_g_vmtf_next(i, (0xFFFFu)); wr_g_vmtf_stamp(i, (0u));
}
for (i = 1u; i < g_nvars; i++) {
if (!get_elim(i) && get_assign(i) == 0u) {
set_in_heap(i, 1);
wc_wr_g_heap(g_heap_size, ((uint16_t)i)); wc_wr_hpo4(i,((uint16_t)g_heap_size)); g_heap_size++;
vmtf_enqueue_front(i);
}
}
for (i = (g_heap_size >> 3) + 1u; i > 0u; ) { i--; { uint32_t _e = wc_rd_hp32(i); heap_sift_down_va(i, _e & 0xFFFFu, _e >> 16); } }
for (i = 0u; i < 768u; i++) {
uint32_t v = lit_var(rd_g_msg_cv_lit(i));
if (v > 0u && v < g_nvars && !get_elim(v) && get_assign(v) == 0u) vmtf_move_to_front(v);
}
g_vmtf_search = g_vmtf_head;
}
static void backtrack_to(uint32_t lvl) {
uint32_t target = (lvl < g_dlevel) ? (uint32_t)rd_g_trail_lim(lvl) : g_trail_top;
uint32_t do_vmtf = (0 == 1) ? 1u : ((0 == 2) ? 0u : ((!g_stable_mode) ? 1u : 0u));
uint16_t s_st = (do_vmtf && g_vmtf_search != 0xFFFFu) ? rd_g_vmtf_stamp(g_vmtf_search) : 0u;
while (g_trail_top > target) {
uint16_t l = wc_rd_g_trail(--g_trail_top);
uint32_t v = lit_var(l);
set_assign(v, 0u);
set_reason(v, 0xFFFFFFFFu);
if (0 == 2 || g_stable_mode) heap_insert(v);
if (do_vmtf) {
uint16_t vst = rd_g_vmtf_stamp(v);
if (g_vmtf_search == 0xFFFFu || vst > s_st) { g_vmtf_search = v; s_st = vst; }
}
}
if (g_qhead > g_trail_top) g_qhead = g_trail_top;
g_dlevel = lvl;
}
static uint16_t g_confl_p;
static int bcp_propagate(void) {
while (g_qhead < g_trail_top) {
uint16_t p = wc_rd_g_trail(g_qhead++);
uint16_t np = lit_neg(p);
uint32_t wsteps = 0u;
g_propagations++;
{
uint16_t bs = get_bin_has(p) ? rd_g_bin_head(p) : 0xFFFFu;
while (bs != 0xFFFFu && wsteps < 16384u) {
uint16_t other = rd_g_bin_other(bs);
uint8_t vo = lit_val(other);
wsteps++;
if (vo == 2u) { g_confl_rsn = 0x40000000u | (uint32_t)other; g_confl_p = np; return 1; }
if (vo == 0u) enqueue_lit(other, 0x40000000u | (uint32_t)np);
bs = rd_g_bin_next(bs);
}
}
{
uint32_t pv = lit_var(p);
uint32_t start = (uint32_t)wc_rd_g_vg_head(pv);
uint32_t end = (pv + 1u < 11520u) ? (uint32_t)wc_rd_g_vg_head(pv + 1u) : g_ic_pool_top;
uint32_t gi;
for (gi = start; gi < end; gi++) {
uint32_t gid = (uint32_t)rd_g_vg_list_wc(gi);
if (eval_gate_prop(gid)) return 1;
}
}
{
uint32_t lprev = 0xFFFFu, lslot = get_lw_has(p) ? (uint32_t)wc_rd_lwh(p) : 0xFFFFu;
wsteps = 0u;
while (lslot != 0xFFFFu && wsteps < 65536u) {
uint32_t lnext = (uint32_t)wc_rd_lwn(lslot);
uint16_t blit = wc_rd_lwb(lslot);
wsteps++;
if (blit != 0xFFFFu && lit_val(blit) == 1u) { lprev = lslot; lslot = lnext; continue; }
{
uint32_t cid = lslot >> 1;
if (cid < 8192u) {
uint16_t l0, l1, l2;
uint32_t wp = lc3_wp_rd(cid), w0p = wp & 3u, w1p = wp >> 2;
uint16_t w0, w1, cand;
uint32_t cp, w0_is_np;
uint8_t vo;
lc3_rd(cid, &l0, &l1, &l2);
cp = (w0p != 0u && w1p != 0u) ? 0u : (w0p != 1u && w1p != 1u) ? 1u : 2u;
w0 = (w0p == 0u) ? l0 : (w0p == 1u) ? l1 : l2;
w1 = (w1p == 0u) ? l0 : (w1p == 1u) ? l1 : l2;
cand = (cp == 0u) ? l0 : (cp == 1u) ? l1 : l2;
w0_is_np = (w0 == np) ? 1u : 0u;
{
uint16_t other = w0_is_np ? w1 : w0;
vo = lit_val(other);
if (vo == 1u) { wc_wr_lwb(lslot,other); lprev = lslot; lslot = lnext; continue; }
if (lit_val(cand) != 2u) {
uint32_t nwp = w0_is_np ? (cp | (w1p << 2)) : (w0p | (cp << 2));
lc3_wp_wr(cid, nwp);
if (lprev == 0xFFFFu) { wc_wr_lwh(p,(lw_t)lnext); if (lnext == 0xFFFFu) set_lw_has(p, 0); }
else wc_wr_lwn(lprev,(lw_t)lnext);
attach_lw(lit_neg(cand), lslot, other);
lslot = lnext; continue;
}
if (vo == 2u) { g_confl_rsn = 0x80000000u | cid; g_confl_p = np; return 1; }
enqueue_lit(other, 0x80000000u | cid);
lprev = lslot; lslot = lnext;
}
} else if (cid < (8192u + 8192u)) {
uint32_t s = cid - 8192u, is3 = 0u;
uint16_t l0, l1, l2, l3;
uint32_t wp = lc4_wp_rd(s), w0p = wp & 3u, w1p = wp >> 2, n = 4u, k, found = 0u;
uint16_t w0, w1, other;
uint32_t w0_is_np;
uint8_t vo;
lc4_rd(s, &is3, &l0, &l1, &l2, &l3);
if (is3) n = 3u;
w0 = (w0p == 0u) ? l0 : (w0p == 1u) ? l1 : (w0p == 2u) ? l2 : l3;
w1 = (w1p == 0u) ? l0 : (w1p == 1u) ? l1 : (w1p == 2u) ? l2 : l3;
w0_is_np = (w0 == np) ? 1u : 0u;
other = w0_is_np ? w1 : w0;
vo = lit_val(other);
if (vo == 1u) { wc_wr_lwb(lslot,other); lprev = lslot; lslot = lnext; continue; }
{ uint32_t fk = 0u; uint16_t fc = 0u;
for (k = 0u; k < n; k++) {
uint16_t cand;
if (k == w0p || k == w1p) continue;
cand = (k == 0u) ? l0 : (k == 1u) ? l1 : (k == 2u) ? l2 : l3;
if (lit_val(cand) != 2u) { fk = k; fc = cand; found = 1u; break; }
}
if (found) {
uint32_t nwp = w0_is_np ? (fk | (w1p << 2)) : (w0p | (fk << 2));
lc4_wp_wr(s, nwp);
if (lprev == 0xFFFFu) { wc_wr_lwh(p,(lw_t)lnext); if (lnext == 0xFFFFu) set_lw_has(p, 0); }
else wc_wr_lwn(lprev,(lw_t)lnext);
attach_lw(lit_neg(fc), lslot, other);
lslot = lnext; continue;
} }
if (vo == 2u) { g_confl_rsn = 0x80000000u | cid; g_confl_p = np; return 1; }
enqueue_lit(other, 0x80000000u | cid);
lprev = lslot; lslot = lnext;
} else {
uint32_t s = cid - (8192u + 8192u), off = (uint32_t)lc5_off_rd(s);
if (off == 0xFFFFFFFFu) {
if (lprev == 0xFFFFu) { wc_wr_lwh(p,(lw_t)lnext); if (lnext == 0xFFFFu) set_lw_has(p, 0); }
else wc_wr_lwn(lprev,(lw_t)lnext);
lslot = lnext; continue;
}
{
uint32_t wp = (uint32_t)lc5_wp_rd(s), w0p = wp & 0xFFu, w1p = wp >> 8;
uint16_t w0 = lc_pool_lit(off + w0p), w1 = lc_pool_lit(off + w1p);
uint32_t w0_is_np = (w0 == np) ? 1u : 0u;
uint16_t other = w0_is_np ? w1 : w0;
uint8_t vo = lit_val(other);
uint32_t k, found = 0u;
if (vo == 1u) { wc_wr_lwb(lslot,other); lprev = lslot; lslot = lnext; continue; }
{ uint32_t fk = 0u, feos = 0u; uint16_t fc = 0u;
for (k = 0u; off + k < g_lc5_top; k++) {
uint16_t cand_raw = rd_g_lc_pool(off + k);
uint16_t cand = (uint16_t)(cand_raw & 0x7FFFu);
uint32_t is_eos = (uint32_t)(cand_raw & 0x8000u);
if (k != w0p && k != w1p && lit_val(cand) != 2u) {
fk = k; fc = cand; feos = is_eos; found = 1u; break;
}
if (is_eos) break;
}
if (found) {
if (fk < 256u) {
uint32_t nwp = w0_is_np ? (fk | (w1p << 8)) : (w0p | (fk << 8));
lc5_wp_wr(s, (uint16_t)nwp);
} else {
uint32_t wpos = w0_is_np ? w0p : w1p;
uint16_t w_raw = rd_g_lc_pool(off + wpos);
uint16_t w_eos = (uint16_t)(w_raw & 0x8000u);
wr_g_lc_pool(off + wpos, (uint16_t)(fc | w_eos));
wr_g_lc_pool(off + fk, (uint16_t)(np | feos));
}
if (lprev == 0xFFFFu) { wc_wr_lwh(p,(lw_t)lnext); if (lnext == 0xFFFFu) set_lw_has(p, 0); }
else wc_wr_lwn(lprev,(lw_t)lnext);
attach_lw(lit_neg(fc), lslot, other);
lslot = lnext; continue;
} }
if (vo == 2u) { g_confl_rsn = 0x80000000u | cid; g_confl_p = np; return 1; }
enqueue_lit(other, 0x80000000u | cid);
lprev = lslot; lslot = lnext;
}
}
}
}
if (lslot != 0xFFFFu) { g_trial_abort = 1u; return 0; }
}
}
return 0;
}
static inline uint32_t lc_bucket(uint32_t lbd, uint32_t used, uint32_t len) {
uint32_t bi = (lbd << 1) + ((used == 0u) ? 1u : 0u) + ((len > 16u) ? 2u : 0u);
return (bi > 31u) ? 31u : bi;
}
static inline __attribute__((unused)) uint32_t lc_slot_cid_from_idx(uint32_t idx) {
if (idx < g_lc3_ncls) return 0u + idx;
idx -= g_lc3_ncls;
if (idx < g_lc4_ncls) return 8192u + idx;
idx -= g_lc4_ncls;
return (8192u + 8192u) + idx;
}
static inline void lc_mark_del_split(uint32_t cid, uint8_t meta) {
wr_g_lc_meta(cid, (uint8_t)(meta | 0x80u));
if (cid >= (8192u + 8192u)) lc5_off_wr(cid - (8192u + 8192u), 0xFFFFFFFFu);
}
static inline void lc_clear_locked_pin(void) {
uint32_t i;
for (i = 0u; i < g_lc3_ncls; i++) wc_wr_lwn(0u + i,0u);
for (i = 0u; i < g_lc4_ncls; i++) wc_wr_lwn(8192u + i,0u);
for (i = 0u; i < g_lc5_ncls; i++) wc_wr_lwn((8192u + 8192u) + i,0u);
}
static inline uint32_t lc_is_valid_cid(uint32_t cid) {
if (cid < g_lc3_ncls) return 1u;
if (cid >= 8192u && cid < 8192u + g_lc4_ncls) return 1u;
if (cid >= (8192u + 8192u) && cid < (8192u + 8192u) + g_lc5_ncls) return 1u;
return 0u;
}
static void reduce_learnts(void) {
uint32_t attempt;
for (attempt = 0u; attempt < 2u && !g_unsat_root; attempt++) {
uint32_t i, j, b, at_root = (g_dlevel == 0u) ? 1u : 0u, need_root = 0u;
uint32_t locked_cls = 0u, locked_lits = 0u, unlk_cnt = 0u, keep_lits = 0u, keep_lits2 = 0u;
uint32_t keep_cls = 0u, keep_cls2 = 0u, prot_cls = 0u, prot_cls2 = 0u, prot_lits = 0u, prot_lits2 = 0u;
uint32_t t1 = g_tier1_cur, t2 = g_tier2_cur;
uint32_t max_lits = 131072u + 8192u * 3u + 8192u * 4u - 2048u;
uint32_t max_cls = 32766u - 256u;
uint32_t keep_cls_lim = max_cls >> 1;
uint32_t keep_lim = max_lits >> 1;
uint32_t prot_cls_lim = (max_cls >> 1) + (max_cls >> 2);
uint32_t prot_lits_lim = (max_lits >> 1) + (max_lits >> 2);
uint32_t avail_cls, avail_lits, acc_c = 0u, acc_l = 0u, cutoff = 32u, skip_old = 0u;
uint32_t kept_u = 0u, kept_ul = 0u;
uint32_t d3 = 0u, d4 = 0u, d5 = 0u, d5p = 0u;
uint32_t region, rc, rbase;
uint32_t tot_cls = g_lc3_ncls + g_lc4_ncls + g_lc5_ncls;
uint32_t keep_target;
(void)tot_cls;
for (b = 0u; b < 64u; b++) wr_g_msg_cv_lit(896u + b, 0u);
lc_clear_locked_pin();
for (i = 0u; i < g_trail_top; i++) {
uint32_t v = lit_var(wc_rd_g_trail(i)), r = get_reason(v);
if (r != 0xFFFFFFFFu && (r & 0x80000000u)) {
if (rd_g_level(v) == 0u) set_reason(v, 0xFFFFFFFFu);
else {
uint32_t cid = r & 0xFFFFu;
if (!lc_is_valid_cid(cid) || wc_rd_lwn(cid) != 0u) need_root = 1u;
else wc_wr_lwn(cid,(lw_t)v);
}
}
}
for (region = 0u; region < 3u; region++) {
rbase = (region == 0u) ? 0u : (region == 1u) ? 8192u : (8192u + 8192u);
rc = (region == 0u) ? g_lc3_ncls : (region == 1u) ? g_lc4_ncls : g_lc5_ncls;
for (i = 0u; i < rc; i++) {
uint32_t cid = rbase + i;
uint8_t meta = rd_g_lc_meta(cid);
uint32_t off = 0u, len = 0u, lbd, used, is3 = 0u;
uint16_t cb[4];
if (meta & 0x80u) continue;
if (region == 0u) { lc3_rd(cid, &cb[0], &cb[1], &cb[2]); len = 3u; }
else if (region == 1u) { lc4_rd(i, &is3, &cb[0], &cb[1], &cb[2], &cb[3]); len = is3 ? 3u : 4u; }
else {
off = (uint32_t)lc5_off_rd(i);
if (off == 0xFFFFFFFFu) continue;
len = lc_clause_len(off);
}
if (len < 2u) continue;
lbd = (uint32_t)(meta & 0x0Fu);
used = (uint32_t)((meta >> 4u) & 3u);
if (wc_rd_lwn(cid) != 0u) { locked_cls++; locked_lits += len; continue; }
if (at_root) {
uint32_t nlen = 0u, sat = 0u;
uint16_t f0 = 0xFFFFu, last_lv = 0u;
if (region < 2u) {
for (j = 0u; j < len; j++) {
uint16_t lv = cb[j]; uint8_t vv = lit_val(lv);
if (vv == 1u) { sat = 1u; break; }
if (vv == 0u) { if (nlen == 0u) f0 = lv; cb[nlen++] = lv; }
}
if (sat) { lc_mark_del_split(cid, meta); continue; }
if (nlen == 0u) { g_unsat_root = 1u; return; }
if (nlen == 1u) { g_l0_units_found++; enqueue_lit(f0, 0xFFFFFFFFu); lc_mark_del_split(cid, meta); continue; }
if (nlen == 2u) { if (add_bin_clause(cb[0], cb[1])) { lc_mark_del_split(cid, meta); continue; } }
if (nlen != len && region == 1u && nlen == 3u) {
lc4_wr(i, 1u, cb[0], cb[1], cb[2], cb[0]);
if (lbd > 3u) lbd = 3u;
wr_g_lc_meta(cid, ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | (((used) & 3u) << 4u)))); len = 3u;
}
} else {
for (j = 0u; j < len; j++) {
uint16_t lv = lc_pool_lit(off + j); uint8_t vv = lit_val(lv);
if (vv == 1u) { sat = 1u; break; }
if (vv == 0u) { if (nlen == 0u) f0 = lv; last_lv = lv; if (nlen != j) wr_g_lc_pool(off + nlen, lv); nlen++; }
}
if (sat) { lc_mark_del_split(cid, meta); continue; }
if (nlen == 0u) { g_unsat_root = 1u; return; }
if (nlen == 1u) { g_l0_units_found++; enqueue_lit(f0, 0xFFFFFFFFu); lc_mark_del_split(cid, meta); continue; }
if (nlen == 2u) { if (add_bin_clause(lc_pool_lit(off), lc_pool_lit(off + 1u))) { lc_mark_del_split(cid, meta); continue; } }
if (nlen != len) {
if (lbd > nlen) lbd = nlen;
wr_g_lc_pool(off + nlen - 1u, (uint16_t)(last_lv | 0x8000u));
wr_g_lc_meta(cid, ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | (((used) & 3u) << 4u)))); len = nlen;
}
}
}
{
int is_tier = (((0u != 0u) && lbd <= 0u) || (lbd <= t1 && used > 0u) || (lbd <= t2 && used >= 2u)) ? 1 : 0;
int is_keep = (!is_tier && (4u != 0u) && len <= 4u && keep_lits + len <= keep_lim && keep_cls < keep_cls_lim) ? 1 : 0;
if ((is_tier || is_keep) && prot_cls < prot_cls_lim && prot_lits + len <= prot_lits_lim) {
if (is_keep) { keep_lits += len; keep_cls++; }
prot_cls++; prot_lits += len; locked_cls++; locked_lits += len;
continue;
}
}
{
uint32_t bi = lc_bucket(lbd, used, len);
uint32_t c0 = (uint32_t)rd_g_msg_cv_lit(896u + bi) + 1u;
uint32_t l0 = (uint32_t)rd_g_msg_cv_lit(928u + bi) + len;
wr_g_msg_cv_lit(896u + bi, (c0 > 65535u) ? 65535u : (uint16_t)c0);
wr_g_msg_cv_lit(928u + bi, (l0 > 65535u) ? 65535u : (uint16_t)l0);
unlk_cnt++;
}
}
}
if (!at_root && (need_root || locked_lits > max_lits || locked_cls > max_cls)) {
backtrack_to(0u); continue;
}
avail_cls = (max_cls > locked_cls) ? (max_cls - locked_cls) : 0u;
avail_lits = (max_lits > locked_lits) ? (max_lits - locked_lits) : 0u;
keep_target = (unlk_cnt >> 1) + 256u;
if (avail_cls > keep_target) avail_cls = keep_target;
for (b = 0u; b < 32u; b++) {
uint32_t bc = (uint32_t)rd_g_msg_cv_lit(896u + b);
uint32_t bl = (uint32_t)rd_g_msg_cv_lit(928u + b);
if (acc_c + bc <= avail_cls && acc_l + bl <= avail_lits) { acc_c += bc; acc_l += bl; }
else {
uint32_t sc = avail_cls - acc_c, sh = 3u, fit, al;
if (bl > (bc << 3)) sh = 4u;
if (bl > (bc << 4)) sh = 5u;
if (bl > (bc << 5)) sh = 6u;
if (bl == 65535u && sh < 5u) sh = 5u;
al = shr_u32(avail_lits - acc_l, sh);
fit = (sc < al) ? sc : al;
skip_old = (bc > fit) ? (bc - fit) : 0u;
cutoff = b; break;
}
}
for (region = 0u; region < 3u; region++) {
rbase = (region == 0u) ? 0u : (region == 1u) ? 8192u : (8192u + 8192u);
rc = (region == 0u) ? g_lc3_ncls : (region == 1u) ? g_lc4_ncls : g_lc5_ncls;
for (i = 0u; i < rc; i++) {
uint32_t cid = rbase + i;
uint8_t meta = rd_g_lc_meta(cid);
uint32_t off = 0u, len = 0u, lbd, used, is3 = 0u;
uint16_t cb[4];
uint16_t lv = (uint16_t)wc_rd_lwn(cid);
int keep = 0, prot = 0;
if (meta & 0x80u) continue;
if (region == 0u) { lc3_rd(cid, &cb[0], &cb[1], &cb[2]); len = 3u; }
else if (region == 1u) { lc4_rd(i, &is3, &cb[0], &cb[1], &cb[2], &cb[3]); len = is3 ? 3u : 4u; }
else {
off = (uint32_t)lc5_off_rd(i);
if (off == 0xFFFFFFFFu) continue;
len = lc_clause_len(off);
}
if (len < 2u) continue;
lbd = (uint32_t)(meta & 0x0Fu);
used = (uint32_t)((meta >> 4u) & 3u);
if (lv != 0u) { keep = 1; prot = 1; }
else if ((((0u != 0u) && lbd <= 0u) || (lbd <= t1 && used > 0u) || (lbd <= t2 && used >= 2u)) && prot_cls2 < prot_cls_lim && prot_lits2 + len <= prot_lits_lim) { keep = 1; prot = 1; prot_cls2++; prot_lits2 += len; }
else if ((4u != 0u) && len <= 4u && keep_lits2 + len <= keep_lim && keep_cls2 < keep_cls_lim && prot_cls2 < prot_cls_lim && prot_lits2 + len <= prot_lits_lim) { keep = 1; prot = 1; keep_lits2 += len; keep_cls2++; prot_cls2++; prot_lits2 += len; }
else {
uint32_t bi = lc_bucket(lbd, used, len);
if (bi < cutoff) keep = 1;
else if (bi == cutoff) { if (skip_old > 0u) skip_old--; else if (kept_u < avail_cls) keep = 1; }
if (keep && (kept_u >= avail_cls || kept_ul + len > avail_lits)) keep = 0;
}
if (!keep) continue;
{
uint32_t ncid;
uint8_t nmeta = ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | ((((lv != 0u) ? 3u : ((0u && lbd <= t1) ? (used > 0u ? used : 1u) : (used > 0u ? used - 1u : 0u))) & 3u) << 4u)));
if (region == 0u) {
if (d3 >= 8192u) continue;
ncid = 0u + d3;
if (d3 != i) lc3_wr(d3, cb[0], cb[1], cb[2]);
lc3_wp_wr(d3, 0x4u);
d3++;
} else if (region == 1u) {
if (is3 && d3 < 8192u) {
ncid = 0u + d3;
lc3_wr(d3, cb[0], cb[1], cb[2]);
lc3_wp_wr(d3, 0x4u);
d3++;
} else if (d4 < 8192u) {
ncid = 8192u + d4;
if (d4 != i) lc4_wr(d4, is3, cb[0], cb[1], cb[2], cb[3]);
lc4_wp_wr(d4, 0x4u);
d4++;
} else continue;
} else {
if (len == 3u && d3 < 8192u) {
ncid = 0u + d3;
lc3_wr(d3, lc_pool_lit(off), lc_pool_lit(off + 1u), lc_pool_lit(off + 2u));
lc3_wp_wr(d3, 0x4u);
d3++;
} else if (len == 4u && d4 < 8192u) {
ncid = 8192u + d4;
lc4_wr(d4, 0u, lc_pool_lit(off), lc_pool_lit(off + 1u), lc_pool_lit(off + 2u), lc_pool_lit(off + 3u));
lc4_wp_wr(d4, 0x4u);
d4++;
} else if (d5 < 16383u && d5p + len <= 131072u) {
ncid = (8192u + 8192u) + d5;
if (d5p != off) wc_lc_compact_copy(d5p, off, len);
lc5_off_wr(d5, (lc5o_t)d5p);
lc5_wp_wr(d5, 0x0100u);
d5p += len; d5++;
} else continue;
}
wr_g_lc_meta(ncid, nmeta);
if (lv != 0u) set_reason(lv, 0x80000000u | ncid);
if (!prot) { kept_u++; kept_ul += len; }
}
}
}
lc_all_flush(); lc_all_reset();
g_lc3_ncls = d3; g_lc4_ncls = d4; g_lc5_ncls = d5; g_lc5_top = d5p;
g_lc_ncls = d3 + d4 + d5; g_lc_pool_top = d5p;
wc_lw_wb_flush();
for (i = 0u; i < (11520u << 1); i++) {
if (!(i & 15u)) { if (g_wr_ab11_left) g_wr_ab11_left--; else { g_trial_abort = 1u; return; } }
g_lw_head[i] = 0xFFFFu;
}
for (i = 0u; i < (11520u >> 4); i++) {
if (!(i & 7u)) { if (g_wr_ab7_left) g_wr_ab7_left--; else { g_trial_abort = 1u; return; } }
g_lw_has[i] = 0u;
}
wc_lw_wb_reset();
for (i = 0u; i < g_lc5_ncls; i++) {
uint32_t off = (uint32_t)lc5_off_rd(i), cid = (8192u + 8192u) + i;
uint16_t l0 = lc_pool_lit(off), l1 = lc_pool_lit(off + 1u);
attach_lw(lit_neg(l0), cid << 1, l1);
attach_lw(lit_neg(l1), (cid << 1) | 1u, l0);
}
for (i = 0u; i < g_lc4_ncls; i++) {
uint32_t is3; uint16_t l0, l1, l2, l3; uint32_t cid = 8192u + i;
lc4_rd(i, &is3, &l0, &l1, &l2, &l3);
attach_lw(lit_neg(l0), cid << 1, l1);
attach_lw(lit_neg(l1), (cid << 1) | 1u, l0);
}
for (i = 0u; i < g_lc3_ncls; i++) {
uint16_t l0, l1, l2; uint32_t cid = 0u + i;
lc3_rd(i, &l0, &l1, &l2);
attach_lw(lit_neg(l0), cid << 1, l1);
attach_lw(lit_neg(l1), (cid << 1) | 1u, l0);
}
g_wipes++;
g_next_reduce = g_conflicts + 1000u + mul_u32(1000u, i_sqrt_u32(g_wipes + 1u));
break;
}
}
static uint32_t add_learnt(uint32_t len, uint32_t lbd) {
uint32_t cid, i;
uint16_t l0, l1;
if (len == 0u) return 0xFFFFFFFFu;
if (len == 1u) { g_l0_units_found++; enqueue_lit(rd_g_learnt_tmp(0), 0xFFFFFFFFu); return 0xFFFFFFFFu; }
l0 = (uint16_t)(rd_g_learnt_tmp(0) & 0x7FFFu);
l1 = (uint16_t)(rd_g_learnt_tmp(1) & 0x7FFFu);
if (len == 2u) {
uint16_t nl0 = lit_neg(l0), s = get_bin_has(nl0) ? rd_g_bin_head(nl0) : 0xFFFFu, lim = 0u;
while (s != 0xFFFFu && lim < 64u) {
if (rd_g_bin_other(s) == l1) return 0x40000000u | (uint32_t)l1;
s = rd_g_bin_next(s); lim++;
}
if (g_bin_nslots + 2u <= 16384u) {
add_bin_watch(nl0, l1);
add_bin_watch(lit_neg(l1), l0);
return 0x40000000u | (uint32_t)l1;
}
}
if (len == 3u && g_lc3_ncls < 8192u) {
uint32_t s = g_lc3_ncls++;
uint16_t l2 = (uint16_t)(rd_g_learnt_tmp(2) & 0x7FFFu);
cid = 0u + s;
lc3_wr(s, l0, l1, l2);
lc3_wp_wr(s, 0x4u);
} else if ((len == 3u || len == 4u) && g_lc4_ncls < 8192u) {
uint32_t s = g_lc4_ncls++;
uint16_t l2 = (uint16_t)(rd_g_learnt_tmp(2) & 0x7FFFu);
uint16_t l3 = (len == 4u) ? (uint16_t)(rd_g_learnt_tmp(3) & 0x7FFFu) : l0;
cid = 8192u + s;
lc4_wr(s, (len == 3u) ? 1u : 0u, l0, l1, l2, l3);
lc4_wp_wr(s, 0x4u);
} else {
uint32_t s, off;
if (len > 0x00001FFFu || g_lc5_ncls >= 16383u || g_lc5_top + len > 131072u) return 0xFFFFFFFFu;
s = g_lc5_ncls++; off = g_lc5_top; cid = (8192u + 8192u) + s;
for (i = 0u; i < len; i++) {
uint16_t lv = (uint16_t)(rd_g_learnt_tmp(i) & 0x7FFFu);
wr_g_lc_pool(off + i, (i + 1u == len) ? (uint16_t)(lv | 0x8000u) : lv);
}
g_lc5_top = off + len;
lc5_off_wr(s, (lc5o_t)off);
lc5_wp_wr(s, 0x0100u);
}
g_lc_ncls = g_lc3_ncls + g_lc4_ncls + g_lc5_ncls;
g_lc_pool_top = g_lc5_top;
wr_g_lc_meta(cid, ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | ((((lbd <= g_tier1_cur ? 2u : (lbd <= g_tier2_cur ? 1u : 0u))) & 3u) << 4u))));
attach_lw(lit_neg(l0), cid << 1, l1);
attach_lw(lit_neg(l1), (cid << 1) | 1u, l0);
return 0x80000000u | cid;
}
static inline void analyze_lit(uint16_t q, uint32_t *path_c, uint32_t *lidx, uint32_t *blevel) {
uint32_t qv = lit_var(q), ql;
if (qv == 0u || get_seen(qv)) return;
ql = (uint32_t)rd_g_level(qv);
if (ql > 0u) {
set_seen(qv, 1u);
bump_var(qv);
if (ql >= g_dlevel) (*path_c)++;
else if (*lidx < (2048u - 512u)) {
wr_g_learnt_tmp((*lidx)++, (q));
if (ql > *blevel) *blevel = ql;
} else g_trial_abort = 1u;
}
}
static inline int shrink_push(uint16_t a, uint32_t lvl, uint32_t *open, uint32_t *nset) {
uint32_t av = lit_var(a), al;
if (av == 0u || get_seen(av)) return 1;
al = (uint32_t)rd_g_level(av);
if (al == 0u) return 1;
if (al != lvl || *nset >= 256u) return 0;
set_seen(av, 1u);
wr_g_learnt_tmp((2048u - 256u) + (*nset)++, ((uint16_t)av));
(*open)++;
return 1;
}
static uint32_t shrink_learnt(uint32_t lidx) {
uint32_t i, j, k, widx = 1u;
if (lidx < 3u || lidx > 128u) return lidx;
for (i = 1u; i < lidx; i++) {
uint16_t qi = rd_g_learnt_tmp(i);
uint32_t lvl, cnt = 0u, max_tp = 0u, dup = 0u;
if (qi & 0x8000u) continue;
lvl = (uint32_t)rd_g_level(lit_var(qi));
if (lvl == 0u) continue;
for (j = 1u; j < i; j++) {
uint16_t qj = rd_g_learnt_tmp(j);
if (!(qj & 0x8000u) && (uint32_t)rd_g_level(lit_var(qj)) == lvl) { dup = 1u; break; }
}
if (dup) continue;
for (j = i; j < lidx; j++) {
uint16_t qj = rd_g_learnt_tmp(j);
if (!(qj & 0x8000u) && (uint32_t)rd_g_level(lit_var(qj)) == lvl) {
cnt++;
}
}
if (cnt < 2u) continue;
{
uint32_t lstart = (uint32_t)rd_g_trail_lim(lvl - 1u);
max_tp = (lvl < g_dlevel) ? ((uint32_t)rd_g_trail_lim(lvl) - 1u) : (g_trail_top - 1u);
uint32_t open = cnt, nclr = 0u, nset = 0u, steps = 0u, t = max_tp, found_u = 0u;
uint16_t u_lit = 0xFFFFu;
int ok = 1;
while (open > 1u && steps < 96u && ok) {
uint16_t tl = wc_rd_g_trail(t);
uint32_t tv = lit_var(tl), rsn;
if (!get_seen(tv)) { if (t == lstart) { ok = 0; break; } t--; continue; }
rsn = get_reason(tv);
if (rsn == 0xFFFFFFFFu) { ok = 0; break; }
if (rsn & 0x40000000u) {
if (!shrink_push((uint16_t)(rsn & 0xFFFFu), lvl, &open, &nset)) ok = 0;
} else if (rsn & 0x80000000u) {
uint16_t _cb[64];
uint32_t clen = lc_fetch_clause(rsn & 0xFFFFu, _cb, 64u);
if (clen > 64u) ok = 0;
else for (k = 0u; k < clen && ok; k++) { if (!dec_lr_step()) return lidx; if (lit_var(_cb[k]) != tv && !shrink_push(_cb[k], lvl, &open, &nset)) ok = 0; }
} else {
uint8_t _sub = rd_g_reason_sub(tv);
{
uint16_t l0, l1, l2, l3, fl = tl;
uint32_t clen = gate_subclause(rsn, (uint32_t)_sub, &l0, &l1, &l2, &l3);
if (l0 != fl && !shrink_push(l0, lvl, &open, &nset)) ok = 0;
if (ok && l1 != fl && !shrink_push(l1, lvl, &open, &nset)) ok = 0;
if (ok && l2 != fl && !shrink_push(l2, lvl, &open, &nset)) ok = 0;
if (ok && clen == 4u && l3 != fl && !shrink_push(l3, lvl, &open, &nset)) ok = 0;
}
}
if (!ok || nclr >= 256u) { ok = 0; break; }
set_seen(tv, 0u);
wr_g_learnt_tmp((2048u - 512u) + nclr++, ((uint16_t)tv));
open--; steps++;
if (open == 1u) break;
if (t == lstart) { ok = 0; break; }
t--;
}
if (ok && open == 1u) {
uint32_t s = t;
while (s > lstart) {
s--;
if (get_seen(lit_var(wc_rd_g_trail(s)))) { u_lit = lit_neg(wc_rd_g_trail(s)); found_u = 1u; break; }
}
}
if (ok && open == 1u && found_u) {
uint32_t repl = 0u;
bump_var(lit_var(u_lit));
for (k = i; k < lidx; k++) {
uint16_t qk = rd_g_learnt_tmp(k);
if (!(qk & 0x8000u) && (uint32_t)rd_g_level(lit_var(qk)) == lvl) {
if (!repl) { wr_g_learnt_tmp(k, (u_lit)); repl = 1u; }
else wr_g_learnt_tmp(k, ((uint16_t)(qk | 0x8000u)));
}
}
} else {
for (k = 0u; k < nclr; k++) set_seen((uint32_t)rd_g_learnt_tmp((2048u - 512u) + k), 1u);
for (k = 0u; k < nset; k++) set_seen((uint32_t)rd_g_learnt_tmp((2048u - 256u) + k), 0u);
}
}
}
for (i = 1u; i < lidx; i++) {
uint16_t q = rd_g_learnt_tmp(i);
if (!(q & 0x8000u)) wr_g_learnt_tmp(widx++, (q));
}
return widx;
}
static inline int lvl_has(uint32_t ql) { return (rd_g_msg_cv_lit(768u + (ql >> 4)) & shl1_16(ql & 15u)) != 0u; }
static inline int get_min_p(uint32_t v) { return (rd_g_min_poison(v >> 5) & shl1_32(v & 31u)) != 0u; }
static inline void set_min_p(uint32_t v) { uint32_t i = v >> 5; wr_g_min_poison(i, rd_g_min_poison(i) | shl1_32(v & 31u));
g_mp_dirty[i >> 5] |= shl1_32(i & 31u);
}
static inline int get_min_r(uint32_t v) { return (rd_g_min_rem(v >> 5) & shl1_32(v & 31u)) != 0u; }
static inline void set_min_r(uint32_t v) { uint32_t i = v >> 5; wr_g_min_rem(i, rd_g_min_rem(i) | shl1_32(v & 31u));
g_mr_dirty[i >> 5] |= shl1_32(i & 31u);
}
static inline int min_push(uint16_t a, uint32_t *sp, uint32_t *nv) {
uint32_t av = lit_var(a), al;
if (av == 0u || get_seen(av) || get_min_r(av)) return 1;
if (get_min_p(av)) return 0;
al = (uint32_t)rd_g_level(av);
if (al == 0u) return 1;
if (!lvl_has(al) || *sp >= 256u || *nv >= 256u) return 0;
set_min_r(av);
wr_g_learnt_tmp((2048u - 512u) + (*nv)++, (uint16_t)av);
wr_g_learnt_tmp((2048u - 256u) + (*sp)++, (a));
return 1;
}
static int lit_redundant(uint16_t q) {
if (!dec_aux_call()) return 0;
uint32_t sp = 1u, steps = 0u, nv = 0u, ok = 1u, i;
wr_g_learnt_tmp((2048u - 256u), (q));
while (sp > 0u && ok) {
uint16_t cur = rd_g_learnt_tmp((2048u - 256u) + (--sp));
uint32_t cv = lit_var(cur), rsn = get_reason(cv), k;
if (rsn == 0xFFFFFFFFu || ++steps > 1000u) { ok = 0u; break; }
if (rsn & 0x40000000u) {
if (!min_push((uint16_t)(rsn & 0xFFFFu), &sp, &nv)) ok = 0u;
} else if (rsn & 0x80000000u) {
uint16_t _cb[64];
uint32_t len = lc_fetch_clause(rsn & 0xFFFFu, _cb, 64u);
if (len > 64u) ok = 0u;
else for (k = 0u; k < len && ok; k++) { if (!dec_lr_step()) return 0; if (lit_var(_cb[k]) != cv && !min_push(_cb[k], &sp, &nv)) ok = 0u; }
} else {
uint8_t _sub = rd_g_reason_sub(cv);
{
uint16_t l0, l1, l2, l3, fl = lit_neg(cur);
uint32_t clen = gate_subclause(rsn, (uint32_t)_sub, &l0, &l1, &l2, &l3);
if (l0 != fl && !min_push(l0, &sp, &nv)) ok = 0u;
if (ok && l1 != fl && !min_push(l1, &sp, &nv)) ok = 0u;
if (ok && l2 != fl && !min_push(l2, &sp, &nv)) ok = 0u;
if (ok && clen == 4u && l3 != fl && !min_push(l3, &sp, &nv)) ok = 0u;
}
}
}
if (!ok) {
for (i = 0u; i < nv; i++) {
uint32_t v = (uint32_t)rd_g_learnt_tmp((2048u - 512u) + i);
uint32_t wi = v >> 5;
wr_g_min_rem(wi, rd_g_min_rem(wi) & ~shl1_32(v & 31u));
}
if (steps <= 1000u && sp < 256u && nv < 256u) set_min_p(lit_var(q));
return 0;
}
return 1;
}
static uint32_t recompute_lbd(uint32_t off, uint32_t len) {
if (!dec_aux_call()) return 16u;
uint32_t j, d = 0u;
for (j = 0u; j < len; j++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(lc_pool_lit(off + j)));
uint32_t wi = 768u + (ql >> 4);
uint16_t bit = shl1_16(ql & 15u);
if (!(rd_g_msg_cv_lit(wi) & bit)) { wr_g_msg_cv_lit(wi, (rd_g_msg_cv_lit(wi) | (bit))); d++; }
}
for (j = 0u; j < len; j++) wr_g_msg_cv_lit(768u + ((uint32_t)rd_g_level(lit_var(lc_pool_lit(off + j))) >> 4), (0u));
return d;
}
static uint32_t analyze_conflict(uint32_t *out_len, uint32_t *out_lbd) {
uint32_t path_c = 0u, lidx = 1u, widx = 1u, t_idx = g_trail_top, blevel = 0u, lbd = 1u, i, steps;
uint32_t rsn = g_confl_rsn, first = 1u, converged = 0u;
uint32_t lfloor = (g_dlevel > 0u) ? (uint32_t)rd_g_trail_lim(g_dlevel - 1u) : 0u;
uint16_t p = 0u;
g_analyzed_len = 0u;
for (steps = 0u; steps < 11520u; steps++) {
if (rsn == 0x20000000u) {
analyze_lit(g_confl_l0, &path_c, &lidx, &blevel);
analyze_lit(g_confl_l1, &path_c, &lidx, &blevel);
analyze_lit(g_confl_l2, &path_c, &lidx, &blevel);
if (g_confl_len == 4u) analyze_lit(g_confl_l3, &path_c, &lidx, &blevel);
} else if (rsn & 0x40000000u) {
if (first) analyze_lit(g_confl_p, &path_c, &lidx, &blevel);
analyze_lit((uint16_t)(rsn & 0xFFFFu), &path_c, &lidx, &blevel);
} else if (rsn & 0x80000000u) {
uint32_t cid = rsn & 0xFFFFu, len;
uint16_t _cb[32];
uint8_t meta = rd_g_lc_meta(cid);
uint32_t old_lbd = (uint32_t)(meta & 0x0Fu);
if (cid < (8192u + 8192u)) {
len = lc_fetch_clause(cid, _cb, 4u);
if (old_lbd > 2u) {
uint32_t j, d = 0u;
for (j = 0u; j < len; j++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(_cb[j])), wi = 768u + (ql >> 4);
uint16_t bit = shl1_16(ql & 15u);
if (!(rd_g_msg_cv_lit(wi) & bit)) { wr_g_msg_cv_lit(wi, rd_g_msg_cv_lit(wi) | bit); d++; }
}
for (j = 0u; j < len; j++) wr_g_msg_cv_lit(768u + ((uint32_t)rd_g_level(lit_var(_cb[j])) >> 4), 0u);
if (d > 0u && d < old_lbd) meta = ((uint8_t)((((d) > 15u ? 15u : (d)) & 0x0Fu) | (((3u) & 3u) << 4u)));
}
wr_g_lc_meta(cid, (uint8_t)(meta | 0x30u));
for (i = 0u; i < len; i++) { if (!dec_ac_step()) { *out_len = 0u; *out_lbd = 1u; return 0u; } if (first || lit_var(_cb[i]) != lit_var(p)) analyze_lit(_cb[i], &path_c, &lidx, &blevel); }
} else {
uint32_t off = (uint32_t)lc5_off_rd(cid - (8192u + 8192u));
len = lc_clause_len(off);
if (old_lbd > 2u && len <= 32u) {
uint32_t live = recompute_lbd(off, len);
if (live > 0u && live < old_lbd) meta = ((uint8_t)((((live) > 15u ? 15u : (live)) & 0x0Fu) | (((3u) & 3u) << 4u)));
}
wr_g_lc_meta(cid, (uint8_t)(meta | 0x30u));
for (i = 0u; i < len; i++) {
if (!dec_ac_step()) { *out_len = 0u; *out_lbd = 1u; return 0u; }
uint16_t _ql = lc_pool_lit(off + i);
if (first || lit_var(_ql) != lit_var(p)) analyze_lit(_ql, &path_c, &lidx, &blevel);
}
}
} else {
uint8_t _sub = rd_g_reason_sub(lit_var(p));
{
uint16_t l0, l1, l2, l3, fl = p;
uint32_t clen = gate_subclause(rsn, (uint32_t)_sub, &l0, &l1, &l2, &l3);
if (l0 != fl) analyze_lit(l0, &path_c, &lidx, &blevel);
if (l1 != fl) analyze_lit(l1, &path_c, &lidx, &blevel);
if (l2 != fl) analyze_lit(l2, &path_c, &lidx, &blevel);
if (clen == 4u && l3 != fl) analyze_lit(l3, &path_c, &lidx, &blevel);
}
}
first = 0u;
{
uint32_t found = 0u;
while (t_idx > lfloor) {
p = wc_rd_g_trail(--t_idx);
if (get_seen(lit_var(p))) { found = 1u; break; }
}
if (!found) { converged = 1u; break; }
}
set_seen(lit_var(p), 0u);
if (path_c == 0u || --path_c == 0u) { converged = 1u; break; }
rsn = get_reason(lit_var(p));
if (rsn == 0xFFFFFFFFu) { converged = 0u; break; }
}
if (!converged || g_trial_abort) { g_trial_abort = 1u; return 0u; }
wr_g_learnt_tmp(0, (lit_neg(p)));
if (1) lidx = shrink_learnt(lidx);
for (i = 1u; i < lidx; i++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(i)));
wr_g_msg_cv_lit(768u + (ql >> 4), (rd_g_msg_cv_lit(768u + (ql >> 4)) | (shl1_16(ql & 15u))));
}
for (i = 0u; i < 12u; i++) {
uint32_t mp = g_mp_dirty[i], mr = g_mr_dirty[i], bi = 0u;
while (mp) { if (mp & 1u) wr_g_min_poison((i << 5) + bi, 0u); mp >>= 1; bi++; }
bi = 0u;
while (mr) { if (mr & 1u) wr_g_min_rem((i << 5) + bi, 0u); mr >>= 1; bi++; }
g_mp_dirty[i] = 0u; g_mr_dirty[i] = 0u;
}
for (i = 1u; i < lidx; i++) {
if (lit_redundant(rd_g_learnt_tmp(i))) wr_g_learnt_tmp(i, (rd_g_learnt_tmp(i) | (0x8000u)));
}
for (i = 1u; i < lidx; i++) {
uint16_t q = rd_g_learnt_tmp(i), q0 = (uint16_t)(q & 0x7FFFu);
wr_g_msg_cv_lit(768u + ((uint32_t)rd_g_level(lit_var(q0)) >> 4), (0u));
if (!(q & 0x8000u)) wr_g_learnt_tmp(widx++, (q0));
else set_seen(lit_var(q0), 0u);
}
lidx = widx;
{
uint32_t rb = 0u;
for (i = 1u; i < lidx && rb < 10u; i++) {
uint32_t qv = lit_var(rd_g_learnt_tmp(i)), qr = get_reason(qv);
if (qr == 0xFFFFFFFFu) continue;
if (qr & 0x40000000u) {
uint32_t rv = lit_var((uint16_t)(qr & 0xFFFFu));
if (rv > 0u && !get_seen(rv) && rd_g_level(rv) > 0u) { bump_var(rv); rb++; }
} else if (qr & 0x80000000u) {
uint32_t cid = qr & 0xFFFFu, k;
if ((rd_g_lc_meta(cid) & 0x0Fu) <= 4u) {
uint16_t _cb[12];
uint32_t len = lc_fetch_clause(cid, _cb, 12u);
if (len <= 12u) {
for (k = 0u; k < len && rb < 10u; k++) {
if (!dec_ac_step()) { *out_len = 0u; *out_lbd = 1u; return 0u; }
uint32_t rv = lit_var(_cb[k]);
if (rv != qv && !get_seen(rv) && rd_g_level(rv) > 0u) { bump_var(rv); rb++; }
}
}
}
}
}
}
for (i = 1u; i < lidx; i++) set_seen(lit_var(rd_g_learnt_tmp(i)), 0u);
if (!g_stable_mode) vmtf_bump_analyzed();
for (i = 1u; i < lidx; i++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(i)));
uint32_t wi = 768u + (ql >> 4);
uint16_t bit = shl1_16(ql & 15u);
if (!(rd_g_msg_cv_lit(wi) & bit)) { wr_g_msg_cv_lit(wi, (rd_g_msg_cv_lit(wi) | (bit))); lbd++; }
}
for (i = 1u; i < lidx; i++) wr_g_msg_cv_lit(768u + ((uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(i))) >> 4), (0u));
blevel = 0u;
if (lidx > 1u) {
uint32_t best = 1u, best_l = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(1)));
for (i = 2u; i < lidx; i++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(i)));
if (ql > best_l) { best_l = ql; best = i; }
}
blevel = best_l;
if (best != 1u) {
uint16_t t1 = rd_g_learnt_tmp(1);
wr_g_learnt_tmp(1, (rd_g_learnt_tmp(best)));
wr_g_learnt_tmp(best, (t1));
}
}
*out_len = lidx; *out_lbd = lbd;
return (lidx == 1u) ? 0u : blevel;
}
static void v10_simplify_and_bve_bound(uint32_t max_bound) { (void)max_bound; }
static void bve_reconstruct_model(void) { }
static uint32_t pick_branch_var_vmtf(void) {
uint32_t cur = g_vmtf_search, steps = 0u;
if (cur == 0xFFFFu || cur == 0u || cur >= g_nvars || get_elim(cur)) cur = g_vmtf_head;
while (cur != 0xFFFFu && steps < 11520u) {
if (!get_elim(cur) && get_assign(cur) == 0u) { g_vmtf_search = cur; return cur; }
cur = (uint32_t)rd_g_vmtf_prev(cur); steps++;
}
for (cur = 1u; cur < g_nvars; cur++) {
if (!get_elim(cur) && get_assign(cur) == 0u) { g_vmtf_search = cur; return cur; }
}
return 11520u;
}
static uint32_t pick_branch_var_heap(void) {
while (g_heap_size > 0u) {
uint32_t _te = wc_rd_hp32(0u);
uint16_t top = (uint16_t)(_te & 0xFFFFu); g_heap_size--;
set_in_heap((uint32_t)top, 0);
if (g_heap_size > 0u) { uint32_t _le = wc_rd_hp32(g_heap_size); heap_sift_down_va(0u, _le & 0xFFFFu, _le >> 16); }
if (!get_elim((uint32_t)top) && get_assign((uint32_t)top) == 0u) return (uint32_t)top;
}
return 11520u;
}
static uint32_t pick_branch_var(void) {
const uint32_t _use_stab = g_stable_mode;
if (!0 && !_use_stab && g_nvars > 2u) {
if (g_randec_left == 0u && g_dlevel <= 1u && g_conflicts >= g_next_randec) {
g_randec_cnt++;
{ uint32_t _x = i_log2_u32(g_randec_cnt + 1u) + 1u; g_randec_left = (_x << 3) + (_x << 1); }
{ uint32_t _x = i_log2_u32(g_randec_cnt + 1u) + 1u; g_next_randec = g_conflicts + (_x << 9) - (_x << 3) - (_x << 2); }
}
if (g_randec_left > 0u) {
uint32_t t;
for (t = 0u; t < 64u; t++) {
uint32_t v = 1u + (v10_rand32() & (16384u - 1u));
if (v < g_nvars && !get_elim(v) && get_assign(v) == 0u) return v;
}
}
}
if (!_use_stab) return pick_branch_var_vmtf();
return pick_branch_var_heap();
}
static uint32_t peek_top_act(void) {
while (g_heap_size > 0u) {
uint32_t _te = wc_rd_hp32(0u);
uint16_t top = (uint16_t)(_te & 0xFFFFu);
if (!get_elim((uint32_t)top) && get_assign((uint32_t)top) == 0u) return _te >> 16;
g_heap_size--;
set_in_heap((uint32_t)top, 0);
if (g_heap_size > 0u) { uint32_t _le = wc_rd_hp32(g_heap_size); heap_sift_down_va(0u, _le & 0xFFFFu, _le >> 16); }
}
return 0u;
}
static void snapshot_target_and_best(void) {
uint32_t i, dt = (g_trail_top > g_target_trail + 16u), db = (g_trail_top > g_best_trail + 16u);
if (!dt && !db) return;
if (dt) g_target_trail = g_trail_top;
if (db) g_best_trail = g_trail_top;
for (i = 0u; i < (11520u >> 5); i++) {
uint32_t w0 = wc_rd_g_assign(i << 1), w1 = wc_rd_g_assign((i << 1) | 1u), vm = 0u, bp = 0u, b;
for (b = 0u; b < 16u; b++) {
uint32_t a0 = shr_pair_u32(w0, b) & 3u, a1 = shr_pair_u32(w1, b) & 3u;
if (a0 != 0u) { uint32_t _bt = shl1_32(b); vm |= _bt; if (a0 == 1u) bp |= _bt; }
if (a1 != 0u) { uint32_t _bt = shl1_32(b + 16u); vm |= _bt; if (a1 == 1u) bp |= _bt; }
}
if (dt) { wr_g_target_valid(i, (vm)); wr_g_target_phase(i, (bp)); }
if (db) { wr_g_best_valid(i, (vm)); wr_g_best_phase(i, (bp)); }
}
}
static uint8_t decide_phase(uint32_t v) {
if (!g_stable_mode) {
if (1u) {
uint32_t sw = (g_switched >> 1) & 7u;
if (sw == 1u) return 1u;
if (sw == 3u) return 0u;
}
if (!1u && get_target_valid(v)) return get_target_phase(v);
return get_phase(v);
}
if (get_target_valid(v)) return get_target_phase(v);
return get_phase(v);
}
static int cdcl_solve(uint32_t max_conflicts) {
uint32_t need_wipe = 0u, hard_wipe = 0u, bve_stage = 0u, next_bve_cf = 12500u;
while (!g_trial_abort) {
int confl = bcp_propagate();
if (g_trial_abort) return -1;
if (g_unsat_root) return 0;
if (confl) {
uint32_t llen = 0u, llbd = 1u, blvl, lrsn;
g_conflicts++;
if (g_randec_left > 0u) g_randec_left--;
if (g_dlevel == 0u) return 0;
if (g_conflicts >= max_conflicts) return -1;
blvl = analyze_conflict(&llen, &llbd);
g_stat_sum_len += (uint64_t)llen;
g_stat_sum_lbd += (uint64_t)llbd;
backtrack_to(blvl);
if (g_trial_abort) return -1;
lrsn = add_learnt(llen, llbd);
if (llen > 1u && lrsn != 0xFFFFFFFFu) enqueue_lit(rd_g_learnt_tmp(0), lrsn);
else if (llen > 1u) hard_wipe = 1u;
if (g_conflicts >= g_next_reduce || g_lc5_ncls >= 16383u - 128u || g_lc5_top + 1024u >= 131072u) {
need_wipe = 1u;
}
if (g_stable_mode) {
g_act_inc_q8 += 1212u;
if ((g_act_inc_q8 >> 8) > 0xC000u) {
uint32_t i;
for (i = 1u; i < g_nvars; i++) wc_wr_act(i,((wc_rd_act(i) > 0x8000u) ? (uint16_t)(wc_rd_act(i) - 0x8000u) : 0u));
heap32_rescale_all();
g_act_inc_q8 -= (0x8000u << 8);
g_max_act = (g_max_act > 0x8000u) ? (g_max_act - 0x8000u) : 0u;
}
g_act_inc = g_act_inc_q8 >> 8;
}
if (g_unsat_root) return 0;
if (0 && g_conflicts >= next_bve_cf && (bve_stage == 0u || 0)) {
static const uint32_t bve_bounds[6] = {0u, 1u, 2u, 4u, 8u, 16u};
static const uint32_t bve_nexts[6] = {25000u, 52000u, 110000u, 230000u, 450000u, 900000u};
uint32_t bd = 0 ? bve_bounds[bve_stage < 6u ? bve_stage : 5u] : 0u;
if (bd > 0u) bd = 0u;
if (bve_stage < 6u) next_bve_cf = bve_nexts[bve_stage];
else next_bve_cf = g_conflicts + 500000u;
bve_stage++;
v10_simplify_and_bve_bound(bd);
if (g_unsat_root) return 0;
if (g_trial_abort) return -1;
need_wipe = 0u; hard_wipe = 0u;
continue;
}
{
int just_stb = 0;
if (0 == 0 && !0 && !0) {
int do_sw = 0;
if (g_mode_cnt & 1u) do_sw = (g_propagations >= g_mode_props_limit);
else do_sw = (g_conflicts >= g_mode_next_switch);
if (do_sw) {
uint32_t dp = g_propagations - g_mode_props_start;
g_mode_cnt++;
g_stable_mode ^= 1u;
g_switched++;
g_mode_props_start = g_propagations;
g_avg_cnt = 0u;
if (g_stable_mode) {
uint32_t i;
just_stb = 1;
g_mode_props_limit = g_propagations + mul_u32(dp ? dp : 500000u, 1u);
g_tier1_cur = 2u; g_tier2_cur = 7u;
g_sluby_u = 1u; g_sluby_v = 1u; g_next_srest = g_conflicts + (1u << 10u);
for (i = 1u; i < g_nvars; i++) if (!get_elim(i) && get_assign(i) == 0u && (
!get_in_heap(i)
)) heap_insert(i);
} else {
uint32_t c = (g_switched + 1u) >> 1;
uint32_t lg = i_log2_u32(c + 1u) + 1u;
uint32_t sc = (c >= 40u || lg >= 40u) ? 40000u : mul_u32(mul_u32(1000u, c), lg);
if (sc > 40000u) sc = 40000u;
g_mode_next_switch = g_conflicts + sc;
g_tier1_cur = 2u; g_tier2_cur = 4u;
g_focused_rest_next = g_conflicts + 1u;
g_vmtf_search = g_vmtf_head;
}
if (g_vmtf_search == 0xFFFFu || get_elim(g_vmtf_search) || get_assign(g_vmtf_search) != 0u)
g_vmtf_search = g_vmtf_head;
if (1 && g_randec_left == 0u && g_conflicts >= g_next_randec) {
g_randec_cnt++;
{ uint32_t _x = i_log2_u32(g_randec_cnt + 1u) + 1u; g_randec_left = (_x << 3) + (_x << 1); }
{ uint32_t _x = i_log2_u32(g_randec_cnt + 1u) + 1u; g_next_randec = g_conflicts + (_x << 9) - (_x << 3) - (_x << 2); }
}
}
}
{
uint32_t lbd_q16 = llbd << 16;
int do_rest = 0, force_root = 0;
if (g_avg_cnt == 0u) { g_lbd_fast = lbd_q16; g_lbd_slow = lbd_q16; g_avg_cnt = 1u; }
else {
uint32_t lg = i_log2_u32(g_avg_cnt + 1u);
uint32_t sf = (lg < 5u) ? lg : 5u;
uint32_t ss = (lg < 17u) ? lg : 17u;
g_avg_cnt++;
if (lbd_q16 >= g_lbd_fast) g_lbd_fast += shr_u32(lbd_q16 - g_lbd_fast, sf);
else g_lbd_fast -= shr_u32(g_lbd_fast - lbd_q16, sf);
if (lbd_q16 >= g_lbd_slow) g_lbd_slow += shr_u32(lbd_q16 - g_lbd_slow, ss);
else g_lbd_slow -= shr_u32(g_lbd_slow - lbd_q16, ss);
}
if (!g_stable_mode) {
uint64_t _f10 = ((uint64_t)g_lbd_fast << 3) + ((uint64_t)g_lbd_fast << 1);
uint64_t _s11 = ((uint64_t)g_lbd_slow << 3) + ((uint64_t)g_lbd_slow << 1) + (uint64_t)g_lbd_slow;
if (g_conflicts >= g_focused_rest_next && (_f10 + 9ULL) >= _s11) {
do_rest = 1;
g_focused_restarts++;
g_focused_rest_next = g_conflicts + i_log10_u32(g_focused_restarts + 9u);
}
} else if (g_conflicts >= g_next_srest) {
do_rest = 1;
if ((g_sluby_u & (0u - g_sluby_u)) == g_sluby_v) { g_sluby_u++; g_sluby_v = 1u; }
else g_sluby_v <<= 1;
g_next_srest = g_conflicts + (g_sluby_v << 10u);
}
if (1 && g_stable_mode && g_conflicts >= g_next_rephase) {
if (just_stb) g_next_rephase = g_conflicts + 512u;
else {
uint32_t i, sc = g_rephase_type_idx;
g_rephase_type_idx = (sc >= 5u) ? 0u : (sc + 1u);
g_rephased++;
{
uint32_t rn = g_rephased;
uint32_t inc = (rn >= 14u) ? 30000u : (mul_u32(1000u, rn) + mul_u32(100u, mul_u32(rn, rn)));
if (inc > 30000u) inc = 30000u;
g_next_rephase = g_conflicts + inc;
}
if (sc == 0u || sc == 3u) {
for (i = 0u; i < (11520u >> 5); i++) {
uint32_t vm = rd_g_best_valid(i);
wr_g_phase(i, ((rd_g_phase(i) & ~vm) | (rd_g_best_phase(i) & vm)));
wr_g_target_phase(i, (rd_g_phase(i))); wr_g_target_valid(i, (0xFFFFFFFFu));
}
g_best_trail = 0u; g_target_trail = 0u;
} else if ((sc == 1u || sc == 4u) && 0) {
int did_wk = 0;
backtrack_to(0u);
{
uint32_t _tot = 0u;
for (i = 0u; i < g_ic_ncls; i++) {
uint32_t _ln = 0u;
if (_ln >= 2u) _tot += _ln;
}
if (g_ic_ncls > 0u && g_ic_ncls <= 108544u && (1536u + g_ic_ncls + 8192u + _tot <= (((((217088u >> 1) + (217088u >> 1)) + (((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u) >> 1)) + (65536u >> 1)) + (65536u >> 1)))) {
for (i = 0u; i < g_trail_top; i++) {
uint32_t r = get_reason(lit_var(wc_rd_g_trail(i)));
if (r != 0xFFFFFFFFu && (r & 0x80000000u)) set_reason(lit_var(wc_rd_g_trail(i)), 0xFFFFFFFFu);
}
wc_lc_reset(); g_lc_ncls = 0u; g_lc_pool_top = 0u;
for (i = 0u; i < (11520u << 1); i++) wr_g_lw_head(i, (0xFFFFu));
rebuild_irred_watches();
need_wipe = 0u; hard_wipe = 0u;
}
}
(void)did_wk;
} else if (sc == 2u) {
uint32_t inv = 1u ? 0u : 0xFFFFFFFFu;
for (i = 0u; i < (11520u >> 5); i++) { wr_g_phase(i, (inv)); wr_g_target_phase(i, (inv)); wr_g_target_valid(i, (0u)); }
g_target_trail = 0u;
} else {
uint32_t orig = 1u ? 0xFFFFFFFFu : 0u;
for (i = 0u; i < (11520u >> 5); i++) { wr_g_phase(i, (orig)); wr_g_target_phase(i, (orig)); wr_g_target_valid(i, (0u)); }
g_target_trail = 0u;
}
force_root = 1;
}
}
if (hard_wipe || do_rest || force_root) {
if (hard_wipe) {
backtrack_to(0u); reduce_learnts(); hard_wipe = 0u; need_wipe = 0u;
} else if (force_root) backtrack_to(0u);
else if (g_dlevel > 0u) {
uint32_t keep = 0u;
if (!1) backtrack_to(0u);
else if (!g_stable_mode) {
uint32_t nv = pick_branch_var_vmtf();
uint32_t lim = (nv < g_nvars) ? rd_g_vmtf_stamp(nv) : 0xFFFFFFFFu;
while (keep < g_dlevel) {
uint32_t dv = lit_var(wc_rd_g_trail(rd_g_trail_lim(keep)));
if (rd_g_vmtf_stamp(dv) <= lim) break;
keep++;
}
if (keep < g_dlevel) backtrack_to(keep);
} else {
uint32_t ta = peek_top_act();
while (keep < g_dlevel) {
uint32_t dv = lit_var(wc_rd_g_trail(rd_g_trail_lim(keep)));
if ((uint32_t)wc_rd_act(dv) <= ta) break;
keep++;
}
if (keep < g_dlevel) backtrack_to(keep);
}
}
g_restarts++;
}
}
}
} else {
uint32_t v;
uint8_t ph;
if (need_wipe) {
reduce_learnts(); need_wipe = 0u;
if (g_unsat_root) return 0;
if (g_qhead < g_trail_top) continue;
}
v = pick_branch_var();
if (v == 11520u) return 1;
if (g_dlevel >= 2048u) return -1;
if (g_trail_top > g_max_trail) g_max_trail = g_trail_top;
if (g_conflicts >= 100u) snapshot_target_and_best();
g_decisions++;
wr_g_trail_lim(g_dlevel++, ((uint16_t)g_trail_top));
ph = decide_phase(v);
enqueue_lit((uint16_t)((v << 1) | (ph ? 0u : 1u)), 0xFFFFFFFFu);
}
}
return -1;
}
static void extract_word_from_table(uint32_t base_idx, uint32_t *out_w) {
uint32_t j, w = 0u;
for (j = 0u; j < 32u; j++) {
uint16_t l = rd_g_msg_cv_lit(base_idx + j);
if (l == 1u || (l != 0u && lit_val(l) == 1u)) w |= shl1_32(j);
}
*out_w = w;
}
static inline int dec_verify_budget(uint32_t k) {
if (g_verify_lo >= (uint64_t)k) { g_verify_lo -= (uint64_t)k; return 1; }
if (g_verify_hi > 0u) { g_verify_hi--; g_verify_lo -= (uint64_t)k; return 1; }
return 0;
}
static int solve_kpin_one(const uint32_t cv1_masked[8], uint32_t phase_seed, uint32_t max_conflicts,
uint32_t out_cv_got[8], uint32_t out_m1a[16], uint32_t out_m1b[16]) {
uint32_t i, h1[8], h2[8], diff = 0u, hdiff = 0u, pin_bad = 0u;
int res;
b3_reset_caps();
g_phase_seed = phase_seed;
build_kpin_instance(cv1_masked);
if (g_trial_abort) return -1;
if (g_unsat_root) return g_build_overflow ? -2 : 0;
if (g_trial_abort) return -1;
if (g_unsat_root) return g_build_overflow ? -2 : 0;
wc_lc_reset(); g_lc_ncls = 0u; g_lc_pool_top = 0u;
rebuild_irred_watches();
if (g_trial_abort) return -1;
rebuild_order_structures();
if (g_trial_abort) return -1;
if (bcp_propagate() || gw_initial_propagate() || bcp_propagate()) return g_trial_abort ? -1 : 0;
lc_all_flush(); wc_core_flush(); res = cdcl_solve(max_conflicts);
lc_all_flush(); wc_core_flush();
if (res != 1 || g_trial_abort) return g_trial_abort ? -1 : res;
bve_reconstruct_model();
if (g_trial_abort) return -1;
for (i = 0u; i < 8u; i++) {
extract_word_from_table(512u + (i << 5), &out_cv_got[i]);
pin_bad |= ((out_cv_got[i] ^ cv1_masked[i]) & pin_mask_word(i));
}
if (g_trial_abort) return -1;
for (i = 0u; i < 16u; i++) {
extract_word_from_table(i << 5, &out_m1a[i]);
out_m1b[i] = out_m1a[i] + ((i == 2u) ? (((uint32_t)B3_KA << 16) + (uint32_t)B3_KA) : (i == 3u) ? ((uint32_t)B3_KB << 16)
: (i == 11u) ? (0u - ((uint32_t)B3_KA << 16)) : (i == 13u) ? (0u - (uint32_t)B3_KA) : 0u);
diff |= (out_m1a[i] ^ out_m1b[i]);
}
if (g_trial_abort) return -1;
if (!dec_verify_budget(2u)) return -1;
blake3_r3_compress(out_cv_got, out_m1a, 0u, 0u, 64u, 10u, h1);
blake3_r3_compress(out_cv_got, out_m1b, 0u, 0u, 64u, 10u, h2);
for (i = 0u; i < 8u; i++) hdiff |= (h1[i] ^ h2[i]);
return (diff != 0u && hdiff == 0u && pin_bad == 0u) ? 1 : -3;
}
static int dec_b0_budget(void) {
if (g_b0_lo > 0u) { g_b0_lo--; return 1; }
if (g_b0_hi > 0u) { g_b0_hi--; g_b0_lo = 0xFFFFFFFFFFFFFFFFULL; return 1; }
return 0;
}
static int trials_remaining(void) { return (g_trials_lo != 0u) || (g_trials_hi != 0u); }
static void dec_trials_budget(void) {
if (g_trials_lo > 0u) { g_trials_lo--; return; }
if (g_trials_hi > 0u) { g_trials_hi--; g_trials_lo = 0xFFFFFFFFFFFFFFFFULL; }
}
static void init_verify_budget(void) {
uint64_t hi = B3_MAX_TRIALS_HI, lo = B3_MAX_TRIALS_LO;
uint64_t s_hi = 0ULL, s_lo = 0ULL, i;
for (i = 0u; i < 6u * (uint64_t)B3_MAX_SEEDS; i++) {
uint64_t prev = s_lo;
s_lo += lo;
s_hi += hi + (s_lo < prev ? 1ULL : 0ULL);
}
g_verify_lo = s_lo + 3ULL;
g_verify_hi = s_hi + (g_verify_lo < 3ULL ? 1ULL : 0ULL);
}
static int phase0_find_b0(const uint32_t iv[8], uint32_t b0[16], uint32_t cv1[8]) {
while (dec_b0_budget()) {
b0[0]++;
if (b0[0] == 0u) {
b0[1]++;
if (b0[1] == 0u) {
b0[12]++;
if (b0[12] == 0u) b0[13]++;
}
}
blake3_r3_compress(iv, b0, 0u, 0u, 64u, 1u, cv1);
if (cv1[5] == B3_CV5_STAR) return 1;
}
return 0;
}
int run_blake3_r3_kpin_attack(void) {
uint32_t iv[8] = {0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au, 0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u};
uint32_t seed_rnd[8], phase_msg[16], phase_out[8], b0[16], cv1[8], cv1_masked[8], cv_got[8], m1a[16], m1b[16];
uint32_t i, s_idx;
g_b0_hi = B3_MAX_B0_HI;
g_b0_lo = B3_MAX_B0_LO;
g_trials_hi = B3_MAX_TRIALS_HI;
g_trials_lo = B3_MAX_TRIALS_LO;
b3_init_global_caps();
init_verify_budget();
independent_uniform_random256(seed_rnd);
b0[0] = 0u; b0[1] = 0u; b0[2] = B3_TAG_M2; b0[3] = B3_TAG_M3;
b0[4] = seed_rnd[0]; b0[5] = seed_rnd[1]; b0[6] = seed_rnd[2]; b0[7] = seed_rnd[3];
b0[8] = seed_rnd[4]; b0[9] = seed_rnd[5]; b0[10] = seed_rnd[6]; b0[11] = seed_rnd[7];
b0[12] = 0u; b0[13] = 0u; b0[14] = 0u; b0[15] = 0u;
while (trials_remaining() && phase0_find_b0(iv, b0, cv1)) {
dec_trials_budget();
for (i = 0u; i < 8u; i++) cv1_masked[i] = cv1[i] & pin_mask_word(i);
for (s_idx = 0u; s_idx < B3_MAX_SEEDS; s_idx++) {
int r;
uint32_t cv_diff = 0u;
phase_msg[0] = (uint32_t)g_trials_lo;
phase_msg[1] = (uint32_t)(g_trials_lo >> 32);
phase_msg[2] = (uint32_t)g_trials_hi;
phase_msg[3] = (uint32_t)(g_trials_hi >> 32);
phase_msg[4] = s_idx;
for (i = 5u; i < 16u; i++) phase_msg[i] = 0u;
if (!dec_verify_budget(1u)) return 0;
blake3_r3_compress(cv1_masked, phase_msg, 0u, 0u, 64u, 2u, phase_out);
r = solve_kpin_one(cv1_masked, phase_out[0], B3_MAX_CONFLICTS, cv_got, m1a, m1b);
b3_commit_trial_caps();
if (r == 1) {
for (i = 0u; i < 8u; i++) cv_diff |= (cv_got[i] ^ cv1[i]);
if (cv_diff == 0u) {
uint32_t cv_chk[8], h1[8], h2[8], hdiff = 0u, mdiff = 0u;
if (!dec_verify_budget(3u)) return 0;
blake3_r3_compress(iv, b0, 0u, 0u, 64u, 1u, cv_chk);
blake3_r3_compress(cv_chk, m1a, 0u, 0u, 64u, 10u, h1);
blake3_r3_compress(cv_chk, m1b, 0u, 0u, 64u, 10u, h2);
for (i = 0u; i < 8u; i++) { cv_diff |= (cv_chk[i] ^ cv1[i]); hdiff |= (h1[i] ^ h2[i]); }
for (i = 0u; i < 16u; i++) mdiff |= (m1a[i] ^ m1b[i]);
if (cv_diff == 0u && hdiff == 0u && mdiff != 0u) {
g_out_b0_0=b0[0]; g_out_b0_1=b0[1]; g_out_b0_2=b0[2]; g_out_b0_3=b0[3];
g_out_b0_4=b0[4]; g_out_b0_5=b0[5]; g_out_b0_6=b0[6]; g_out_b0_7=b0[7];
g_out_b0_8=b0[8]; g_out_b0_9=b0[9]; g_out_b0_10=b0[10]; g_out_b0_11=b0[11];
g_out_b0_12=b0[12]; g_out_b0_13=b0[13]; g_out_b0_14=b0[14]; g_out_b0_15=b0[15];
g_out_m1a_0=m1a[0]; g_out_m1a_1=m1a[1]; g_out_m1a_2=m1a[2]; g_out_m1a_3=m1a[3];
g_out_m1a_4=m1a[4]; g_out_m1a_5=m1a[5]; g_out_m1a_6=m1a[6]; g_out_m1a_7=m1a[7];
g_out_m1a_8=m1a[8]; g_out_m1a_9=m1a[9]; g_out_m1a_10=m1a[10]; g_out_m1a_11=m1a[11];
g_out_m1a_12=m1a[12]; g_out_m1a_13=m1a[13]; g_out_m1a_14=m1a[14]; g_out_m1a_15=m1a[15];
g_out_m1b_0=m1b[0]; g_out_m1b_1=m1b[1]; g_out_m1b_2=m1b[2]; g_out_m1b_3=m1b[3];
g_out_m1b_4=m1b[4]; g_out_m1b_5=m1b[5]; g_out_m1b_6=m1b[6]; g_out_m1b_7=m1b[7];
g_out_m1b_8=m1b[8]; g_out_m1b_9=m1b[9]; g_out_m1b_10=m1b[10]; g_out_m1b_11=m1b[11];
g_out_m1b_12=m1b[12]; g_out_m1b_13=m1b[13]; g_out_m1b_14=m1b[14]; g_out_m1b_15=m1b[15];
return 1;
}
}
}
}
}
return 0;
}
```

## Appendix B: `preproc_refc2_v10_9.c`
```c
/* preproc_refc2_v10_9.c - Freestanding ISO C99 preprocessing driver (BLAKE3 r=3
 * REF_c2 v10.9_opt_r2 gate-watched <=2 MiB solver; mem_log2=21; zero libc/FP/
 * varshift/mul/div/manual ticks; exact ceil(cap_mult * m) via 64-step restoring div).
 *
 * Hardened fixes:
 *   - [CRITICAL-6] Initializes g_verify_lo = 1000000ULL; g_verify_hi = 0ULL; before
 *     every solve_kpin_one() call inside pp_run_one(), AND clamps mc <= PP_MAX_C_A
 *     inside preproc_spec_and_tune_search() so zero runs exceed billed max_c!
 *   - Tracks all 30 program-enforced caps (c0..c29: ab=6..14, wc_ab2/3, gate_eval,
 *     lc_pool_ops, rsub_ops, uf_steps, lr_step, ac_step, hs_call, aux_call) inside
 *     g_pp_oc[0..29], with selected config words in g_pp_oc[32..42].
 */
#include <stdint.h>
#define PA32 __attribute__((aligned(32)))
#ifndef PP_MAX_C_A
#define PP_MAX_C_A 2000000u
#endif
#ifndef PP_MAX_C_B
#define PP_MAX_C_B 2000000u
#endif
#ifndef PP_N_STAGE_B
#define PP_N_STAGE_B 48u
#endif
#ifndef PP_EXTRA_NUM
#define PP_EXTRA_NUM 2ULL
#endif
#ifndef PP_EXTRA_DEN
#define PP_EXTRA_DEN 5ULL
#endif
#ifndef PP_INIT_CAP
#define PP_INIT_CAP 200000000000ULL
#endif
#ifndef PP_INIT_CV5
#define PP_INIT_CV5 0x99A9704Au
#endif
#ifndef PP_B0_SEED_A
#define PP_B0_SEED_A 0x426999A9u
#define PP_B0_SEED_B 0x694299A9u
#endif
static uint32_t pmc, g_sel_pm0, g_sel_pm2, g_sel_cv5;
static uint32_t g_sel_ka, g_sel_kb, g_sel_rx;
static uint64_t c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15,c16,c17,c18,c19,c20,c21,c22,c23,c24,c25,c26,c27,c28,c29;
#define B3_MAX_CONFLICTS pmc
#define B3_PM0 g_sel_pm0
#define B3_PM2 g_sel_pm2
#define B3_CV5_STAR g_sel_cv5
#define B3_KA g_sel_ka
#define B3_KB g_sel_kb
#define B3_RX g_sel_rx
#define B3_CAP_RD_AB6  c0
#define B3_CAP_WR_AB6  c1
#define B3_CAP_RD_AB7  c2
#define B3_CAP_WR_AB7  c3
#define B3_CAP_RD_AB8  c4
#define B3_CAP_WR_AB8  c5
#define B3_CAP_RD_AB9  c6
#define B3_CAP_WR_AB9  c7
#define B3_CAP_RD_AB10 c8
#define B3_CAP_WR_AB10 c9
#define B3_CAP_RD_AB11 c10
#define B3_CAP_WR_AB11 c11
#define B3_CAP_RD_AB12 c12
#define B3_CAP_WR_AB12 c13
#define B3_CAP_RD_AB13 c14
#define B3_CAP_WR_AB13 c15
#define B3_CAP_RD_AB14 c16
#define B3_CAP_WR_AB14 c17
#define B3_CAP_WC_AB2_RD c18
#define B3_CAP_WC_AB2_WR c19
#define B3_CAP_WC_AB3_RD c20
#define B3_CAP_WC_AB3_WR c21
#define B3_CAP_GATE_EVAL c22
#define B3_CAP_LC_POOL_OPS c23
#define B3_CAP_RSUB_OPS c24
#define B3_CAP_UF_STEPS c25
#define B3_CAP_LR_STEP c26
#define B3_CAP_AC_STEP c27
#define B3_CAP_HS_CALL c28
#define B3_CAP_AUX_CALL c29
#define B3_CAP_RD_AB15 0ULL
#define B3_CAP_WR_AB15 0ULL
#include "b3_r3_refc2_v10_9_opt.c"

static uint32_t g_pp_dh[512] PA32,g_pp_b0[2048] PA32,g_pp_cv[1024] PA32;
static uint64_t g_pp_mx[256] PA32,g_pp_oc[256] PA32,g_p_hi,g_p_lo;
static uint32_t rd_dh(uint32_t i){return g_pp_dh[i&511u];}
static void wr_dh(uint32_t i,uint32_t v){g_pp_dh[i&511u]=v;}
static uint32_t rd_b0(uint32_t i){return g_pp_b0[i&2047u];}
static void wr_b0(uint32_t i,uint32_t v){g_pp_b0[i&2047u]=v;}
static uint32_t rd_cv(uint32_t i){return g_pp_cv[i&1023u];}
static void wr_cv(uint32_t i,uint32_t v){g_pp_cv[i&1023u]=v;}
static uint64_t rd_mx(uint32_t i){return g_pp_mx[i&255u];}
static void wr_mx(uint32_t i,uint64_t v){g_pp_mx[i&255u]=v;}
static uint64_t rd_oc(uint32_t i){return g_pp_oc[i&255u];}
static void wr_oc(uint32_t i,uint64_t v){g_pp_oc[i&255u]=v;}
static inline uint32_t pp_compat(uint32_t d,uint32_t x){
  uint32_t c=d^x,bad=(~(c^d))&((c>>1)^c)&0x7FFFFFFFu;
  return ((c&1u)==0u)&&(bad==0u);
}
static uint32_t pp_popcount32(uint32_t x){
  uint32_t j,n=0u;
  for(j=0u;j<32u;j++){n+=x&1u;x>>=1;}
  return n;
}
static uint32_t preproc_diff_scan(void){
  uint32_t ka,kb,rx,b=0u;
  for(ka=0u;ka<65536u;ka++){
    uint32_t ka32=ka<<16,nka=0u-ka;
    for(kb=0u;kb<65536u;kb++){
      uint32_t kb32=kb<<16,nkb=0u-kb32;
      uint32_t ab=(ka!=0u)&&(kb!=0u)&&pp_compat(kb32,kb32)&&pp_compat(nkb,kb32);
      for(rx=0u;rx<65536u;rx++){
        uint32_t rx32=rx<<16;
        uint32_t ok=ab&&(rx!=0u)&&pp_compat(nka,rx)&&pp_compat(nkb,rx32)&&pp_compat(ka32,rx32);
        if(ok&&b<192u){wr_dh(b,ka);wr_dh(b+1u,kb);wr_dh(b+2u,rx);b+=3u;}
      }
    }
  }
  if(b>=3u){
    g_sel_ka=rd_dh(0u);g_sel_kb=rd_dh(1u);g_sel_rx=rd_dh(2u);
    wr_oc(36u,(uint64_t)g_sel_ka);wr_oc(37u,(uint64_t)g_sel_kb);wr_oc(38u,(uint64_t)g_sel_rx);
  }
  return b;
}
static int pp_dec_b0(void){
  if(g_p_lo>0u){g_p_lo--;return 1;}
  if(g_p_hi>0u){g_p_hi--;g_p_lo=0xFFFFFFFFFFFFFFFFULL;return 1;}
  return 0;
}
#define B3_IV0 0x6A09E667u
#define B3_IV1 0xBB67AE85u
#define B3_IV2 0x3C6EF372u
#define B3_IV3 0xA54FF53Au
#define B3_IV4 0x510E527Fu
#define B3_IV5 0x9B05688Cu
#define B3_IV6 0x1F83D9ABu
#define B3_IV7 0x5BE0CD19u
static uint32_t preproc_mine_b0(uint32_t slot,uint32_t want,uint32_t s0,uint32_t s1){
  uint32_t iv[8]={B3_IV0,B3_IV1,B3_IV2,B3_IV3,B3_IV4,B3_IV5,B3_IV6,B3_IV7};
  uint32_t b0[16],cv[8],i,f=0u;
  b0[0]=0u;b0[1]=0u;b0[2]=B3_TAG_M2;b0[3]=B3_TAG_M3;
  b0[4]=s0;b0[5]=s1;b0[6]=s0^0x9E3779B9u;b0[7]=s1^0x85EBCA6Bu;
  b0[8]=s0^0xC2B2AE35u;b0[9]=s1^0x27D4EB2Fu;b0[10]=s0+s1;b0[11]=s0^s1;
  b0[12]=0u;b0[13]=0u;b0[14]=0u;b0[15]=0u;
  while(f<want&&pp_dec_b0()){
    if(++b0[0]==0u&&++b0[1]==0u&&++b0[12]==0u)b0[13]++;
    blake3_r3_compress(iv,b0,0u,0u,64u,1u,cv);
    if(cv[5]==B3_CV5_STAR){
      uint32_t sb=slot+f;
      for(i=0u;i<16u;i++)wr_b0((sb<<4)+i,b0[i]);
      for(i=0u;i<8u;i++)wr_cv((sb<<3)+i,cv[i]);
      f++;
    }
  }
  return f;
}
static void pp_set_init_caps(uint32_t maxc){
  pmc=maxc;
  c0=PP_INIT_CAP;c1=PP_INIT_CAP;c2=PP_INIT_CAP;c3=PP_INIT_CAP;
  c4=PP_INIT_CAP;c5=PP_INIT_CAP;c6=PP_INIT_CAP;c7=PP_INIT_CAP;
  c8=PP_INIT_CAP;c9=PP_INIT_CAP;c10=PP_INIT_CAP;c11=PP_INIT_CAP;
  c12=PP_INIT_CAP;c13=PP_INIT_CAP;c14=PP_INIT_CAP;c15=PP_INIT_CAP;
  c16=PP_INIT_CAP;c17=PP_INIT_CAP;c18=PP_INIT_CAP;c19=PP_INIT_CAP;
  c20=PP_INIT_CAP;c21=PP_INIT_CAP;c22=PP_INIT_CAP;c23=PP_INIT_CAP;
  c24=PP_INIT_CAP;c25=PP_INIT_CAP;c26=PP_INIT_CAP;c27=PP_INIT_CAP;
  c28=PP_INIT_CAP;c29=PP_INIT_CAP;
}
static void pp_load_caps_from_oc(void){
  c0=rd_oc(0u);c1=rd_oc(1u);c2=rd_oc(2u);c3=rd_oc(3u);
  c4=rd_oc(4u);c5=rd_oc(5u);c6=rd_oc(6u);c7=rd_oc(7u);
  c8=rd_oc(8u);c9=rd_oc(9u);c10=rd_oc(10u);c11=rd_oc(11u);
  c12=rd_oc(12u);c13=rd_oc(13u);c14=rd_oc(14u);c15=rd_oc(15u);
  c16=rd_oc(16u);c17=rd_oc(17u);c18=rd_oc(18u);c19=rd_oc(19u);
  c20=rd_oc(20u);c21=rd_oc(21u);c22=rd_oc(22u);c23=rd_oc(23u);
  c24=rd_oc(24u);c25=rd_oc(25u);c26=rd_oc(26u);c27=rd_oc(27u);
  c28=rd_oc(28u);c29=rd_oc(29u);
}
static void pp_apply_cfg(uint32_t pm0,uint32_t pm2,uint32_t maxc){
  g_sel_pm0=pm0;g_sel_pm2=pm2;pmc=maxc;
}
static void pp_load_sel_from_oc(void){
  g_sel_pm0=(uint32_t)rd_oc(33u);
  g_sel_pm2=(uint32_t)rd_oc(34u);
  pmc=(uint32_t)rd_oc(35u);
  g_sel_ka=(uint32_t)rd_oc(36u);
  g_sel_kb=(uint32_t)rd_oc(37u);
  g_sel_rx=(uint32_t)rd_oc(38u);
}
static void um(uint32_t i,uint64_t cap,uint64_t left){
  uint64_t u=cap-left;if(u>rd_mx(i))wr_mx(i,u);
}
static int pp_run_one(uint32_t slot,uint32_t t,uint32_t use_oc){
  uint32_t cm[8],pm[16],po[8],cvg[8],ma[16],mb[16],i;
  for(i=0u;i<8u;i++)cm[i]=rd_cv((slot<<3)+i)&pin_mask_word(i);
  pm[0]=t;pm[1]=use_oc;for(i=2u;i<16u;i++)pm[i]=0u;
  blake3_r3_compress(cm,pm,0u,0u,64u,2u,po);
  if(use_oc)pp_load_caps_from_oc();
  g_verify_lo=1000000ULL;
  g_verify_hi=0ULL;
  return solve_kpin_one(cm,po[0],pmc,cvg,ma,mb);
}
static uint32_t preproc_spec_and_tune_search(uint32_t n){
  uint32_t t,sat=0u,best_t=0u;
  uint32_t b_pm0=0xFFF00000u,b_pm2=0xFFFFFFC0u,b_mc=PP_MAX_C_B;
  uint64_t best_sc=0ULL;
  if(n==0u)return 0u;
  for(t=0u;t<1024u;t++){
    uint32_t ip0=t&3u,ip2=(t>>2)&3u,imc=(t>>4)&3u;
    uint32_t pm0=(ip0==0u)?0xFFF00000u:(ip0==1u)?0xFFE00000u:(ip0==2u)?0xFFF80000u:0xFFFC0000u;
    uint32_t pm2=(ip2==0u)?0xFFFF01FFu:(ip2==1u)?0xFFFFFFC0u:(ip2==2u)?0xFFFFFFE0u:0xFFFF07FFu;
    uint32_t mc=(imc==0u)?1000000u:(imc==1u)?1500000u:(imc==2u)?2000000u:PP_MAX_C_A;
    uint32_t dh_i=(t&63u),dka=rd_dh(dh_i+dh_i+dh_i),dkb=rd_dh(dh_i+dh_i+dh_i+1u),drx=rd_dh(dh_i+dh_i+dh_i+2u);
    int r;
    if(mc>PP_MAX_C_A)mc=PP_MAX_C_A;
    pp_set_init_caps(mc);
    pp_apply_cfg(pm0,pm2,mc);
    r=pp_run_one(t&31u,t,0u);
    if(r==1){
      uint32_t kbits=192u+pp_popcount32(pm0)+pp_popcount32(pm2);
      uint64_t sc=(((uint64_t)kbits)<<32)|(uint64_t)(0xFFFFFFFFu-g_conflicts);
      sat++;
      if(sc>best_sc){
        best_sc=sc;best_t=t;b_pm0=pm0;b_pm2=pm2;b_mc=mc;
        if(dka!=0u){g_sel_ka=dka;g_sel_kb=dkb;g_sel_rx=drx;}
      }
    }
  }
  wr_oc(32u,(uint64_t)best_t);
  wr_oc(33u,(uint64_t)b_pm0);wr_oc(34u,(uint64_t)b_pm2);wr_oc(35u,(uint64_t)b_mc);
  wr_oc(36u,(uint64_t)g_sel_ka);wr_oc(37u,(uint64_t)g_sel_kb);wr_oc(38u,(uint64_t)g_sel_rx);
  pp_load_sel_from_oc();
  return sat;
}
static uint32_t preproc_stage_a_calib_and_select_caps(uint32_t n){
  uint32_t t,i,sat=0u;if(n>32u)n=32u;
  pp_load_sel_from_oc();
  for(i=0u;i<30u;i++)wr_mx(i,0ULL);
  for(t=0u;t<n;t++){
    pp_set_init_caps(PP_MAX_C_A);
    if(pp_run_one(t,t,0u)==1)sat++;
    um(0u,c0,g_rd_ab6_left);um(1u,c1,g_wr_ab6_left);um(2u,c2,g_rd_ab7_left);um(3u,c3,g_wr_ab7_left);
    um(4u,c4,g_rd_ab8_left);um(5u,c5,g_wr_ab8_left);um(6u,c6,g_rd_ab9_left);um(7u,c7,g_wr_ab9_left);
    um(8u,c8,g_rd_ab10_left);um(9u,c9,g_wr_ab10_left);um(10u,c10,g_rd_ab11_left);um(11u,c11,g_wr_ab11_left);
    um(12u,c12,g_rd_ab12_left);um(13u,c13,g_wr_ab12_left);um(14u,c14,g_rd_ab13_left);um(15u,c15,g_wr_ab13_left);
    um(16u,c16,g_rd_ab14_left);um(17u,c17,g_wr_ab14_left);
    um(18u,c18,g_wc_ab2_rd_left);um(19u,c19,g_wc_ab2_wr_left);
    um(20u,c20,g_wc_ab3_rd_left);um(21u,c21,g_wc_ab3_wr_left);
    um(22u,c22,g_gate_eval_left);
    um(23u,c23,g_lc_pool_ops_left);um(24u,c24,g_rsub_ops_left);
    um(25u,c25,g_uf_steps_left);um(26u,c26,g_lr_step_left);
    um(27u,c27,g_ac_step_left);um(28u,c28,g_hs_call_left);
    um(29u,c29,g_aux_call_left);
  }
  for(i=0u;i<30u;i++){
    uint64_t m=rd_mx(i),x=0ULL,k=PP_EXTRA_NUM,acc=m,q=0ULL,r=0ULL,bit=(1ULL<<63);
    uint32_t j;
    for(j=0u;j<64u;j++){if(k&1ULL)x+=acc;acc<<=1;k>>=1;if(k==0ULL)break;}
    x+=PP_EXTRA_DEN-1ULL;
    for(j=0u;j<64u;j++){
      r=(r<<1)|((x&bit)?1ULL:0ULL);
      q<<=1;
      if(r>=PP_EXTRA_DEN){r-=PP_EXTRA_DEN;q|=1ULL;}
      bit>>=1;
    }
    wr_oc(i,m+q);
  }
  return sat;
}
static uint32_t preproc_stage_b_holdout(uint32_t n){
  uint32_t t,sat=0u;if(n>PP_N_STAGE_B)n=PP_N_STAGE_B;
  pp_load_sel_from_oc();
  if(pmc>PP_MAX_C_B)pmc=PP_MAX_C_B;
  for(t=0u;t<n;t++)if(pp_run_one(32u+t,t,1u)==1)sat++;
  return sat;
}
uint32_t run_preproc_v10_9(void){
  uint32_t nd,nc,nh,sp,sa,sb,acc=0u,i;
  g_sel_cv5=PP_INIT_CV5;
  g_verify_lo=1000000ULL;
  g_verify_hi=0ULL;
  nd=preproc_diff_scan();
  g_p_hi=0ULL;g_p_lo=4398046511104ULL;
  nc=preproc_mine_b0(0u,32u,PP_B0_SEED_A,0u);
  nh=preproc_mine_b0(32u,48u,PP_B0_SEED_B,0u);
  sp=preproc_spec_and_tune_search(nc);
  sa=preproc_stage_a_calib_and_select_caps(nc);
  sb=preproc_stage_b_holdout(nh);
  for(i=0u;i<39u;i++)acc^=(uint32_t)rd_oc(i);
  return (nd^(sp<<4)^(sa<<8)^(sb<<16))+rd_dh(0u)+rd_b0(0u)+acc;
}
```
