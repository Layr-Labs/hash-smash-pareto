# BLAKE3 `r=3` `REF_c2` `v10.10c` Self-Contained AST-Counted Collision Attack (`k=231`, `u=25`, `mem_log2=21`, `N=144`)

- **Status:** Submission-ready (`submission_state="ready"`). Profile `M20_LC_PROFILE=12` + 16 zero-pointer 32B-aligned `2^ab` L1 caches (`109` banks `ab=3,4,6..13` + `15` `ab=2` + `1` `ab=3` cache banks = `125` aligned arrays; **zero `ab=5,14,15`**) + scalarized `blake3_r3_compress`/`b3_g_s` + AST-split per-path counters. Mask `k231_m21_p12` (`PM0=0xfff00000, PM2=0xffffffe0`), `max_c=2000000`, caps provenance: Stage-A 9/32 -> ceil(1.40*max) -> fresh disjoint Stage-B 45/144 (CP99.9=0.200669).
- **Target:** `blake3-r3-prefix-v1` (ordinary collision, standard IV, rounds `0..2`, 2-block `128`B, `flags=1 -> flags=10`, full `256`-bit root digest; twin `1`, `ka=0x1dd0, kb=0x2210, rx=0x2230`, tag `(0x5d426903, 0x69420003)`, `cv[5]=0x99a9704a`).
- **Online execution:** `1` static call site to `independent_uniform_random256()` executed `<= T=91085214` times (once per trial inside `while (trials_remaining())`, `2^(256*T)` product coin space, `0` gate cap per `collision-gates-v2/v3` plus `257*T` conservative `cf_mux_sel_1b` wiring); `B3_MAX_B0=395120095431952958`, `T=91085214`, `S=1`, `p_sat_lcb=0.200669`, `p_target=0.42`, IID NegBin/Binomial Chernoff `2^-6505.4`. Appendix A (`269489 B`, SHA-256 `eb738150437fab976b548a24c92beddb68f22d3b8498eb70b80ecef5a89afdbd`): `n_funcs=470`, `var_shifts=0`, `runtime_mul_div=0`, `fp_nodes=0`, `rng_call_sites=1`, `rng_calls<=T`.
- **Offline preprocessing (Appendix B `preproc_refc2_v10_10b.c`, `12179 B`, SHA-256 `8b75864183f88c1dbf2a768674248153994f12d4d7defead77d1fb3ce929f2bf`):** `preprocessing_log2=59`, total `10992080315840172280592` g (`log2=58.909`). Zero hardcoded `PP_CAP_B_*`; uniform `PP_INIT_CAP=200000000000`, `cap_mult=1.40`.
- **Advice (`nonuniform_advice_log2_bytes=10`):** `530 B` (53 `B3_CAP_*` uint64: 49 active in AppB + 4 zero `ab=5,15`; `max_c`, `S`, `PM0..7`, `REF_c2` spec constants, derived `T/B0/PIN`, `12 B` `C_PIN_R0CG1`).
- **Score:** `absolute_gate_work_bound = 6690302384244528493122112`, `time_log2 = 68.158585150967`, `memory_log2_bytes = 21`, `normalized_time_memory_log2 = 69.158585150967`, `target_compressions = 395124493751723307`.

## 1. ELF 32-Byte Symbol Alignment Proof (`readelf -s` / `.bss sh_addralign = 32`)
All `109` bank arrays (`52` primary `ab=6..13` + `57` L1 data/tag arrays `ab=3,4,6,7,9`), `15` `ab=2` cache arrays, `1` `ab=3` cache array (`125/125` Appendix A), and `5/5` Appendix B arrays (`g_pp_dh,mx,oc` `ab=6`, `g_pp_cv` `ab=8`, `g_pp_b0` `ab=9`) satisfy `st_value % 32 == 0`, `sizeof % 32 == 0`, `sizeof <= 32 << ab`. Zero `ab=5,14,15`.
|Array|ab|Elem|ELF Off|Bytes|<=2^ab*32|
|---|---:|---|---:|---:|---:|
|`g_wc_act4`|`2`|`uint32_t`|`0x04e340`|`128`|`128`|
|`g_wc_as4`|`2`|`uint32_t`|`0x04e1c0`|`128`|`128`|
|`g_wc_fa_2`|`2`|`uint32_t`|`0x04e540`|`64`|`128`|
|`g_wc_hpo4`|`2`|`uint32_t`|`0x04e280`|`128`|`128`|
|`g_wc_lv4`|`2`|`uint32_t`|`0x04e740`|`128`|`128`|
|`g_wc_lwb`|`2`|`uint32_t`|`0x04e980`|`128`|`128`|
|`g_wc_lwh`|`2`|`uint32_t`|`0x04ea40`|`128`|`128`|
|`g_wc_lwn`|`2`|`uint32_t`|`0x04e8c0`|`128`|`128`|
|`g_wc_rlo`|`2`|`uint32_t`|`0x04e800`|`128`|`128`|
|`g_wc_vg4`|`2`|`uint32_t`|`0x04e680`|`128`|`128`|
|`g_wc_vh2`|`2`|`uint32_t`|`0x04e600`|`64`|`128`|
|`g_wc_vn4`|`2`|`uint32_t`|`0x000560`|`128`|`128`|
|`g_wc_vp4`|`2`|`uint32_t`|`0x000620`|`128`|`128`|
|`g_wc_vs4`|`2`|`uint32_t`|`0x0004a0`|`128`|`128`|
|`g_wc_x2_2`|`2`|`uint32_t`|`0x04e5a0`|`64`|`128`|
|`g_l1_lv4_t`|`3`|`uint32_t`|`0x000840`|`256`|`256`|
|`g_wc_hp32`|`3`|`uint32_t`|`0x04e420`|`256`|`256`|
|`g_l1_act4_t`|`4`|`uint32_t`|`0x012940`|`512`|`512`|
|`g_l1_gfa_t`|`4`|`uint32_t`|`0x003b40`|`512`|`512`|
|`g_l1_gx2_t`|`4`|`uint32_t`|`0x005d40`|`512`|`512`|
|`g_l1_hp32_t`|`4`|`uint32_t`|`0x014b40`|`512`|`512`|
|`g_l1_hpo4_t`|`4`|`uint32_t`|`0x010740`|`512`|`512`|
|`g_l1_lwh_t`|`4`|`uint32_t`|`0x018f40`|`512`|`512`|
|`g_l1_rlo_t`|`4`|`uint32_t`|`0x00e540`|`512`|`512`|
|`g_l1_vg14_t`|`4`|`uint32_t`|`0x016d40`|`512`|`512`|
|`g_l1_vh_t`|`4`|`uint32_t`|`0x001940`|`512`|`512`|
|`g_l1_vn4_t`|`4`|`uint32_t`|`0x00a140`|`512`|`512`|
|`g_l1_vp4_t`|`4`|`uint32_t`|`0x00c340`|`512`|`512`|
|`g_l1_vs4_t`|`4`|`uint32_t`|`0x007f40`|`512`|`512`|
|`g_best_phase`|`6`|`uint32_t`|`0x1a22a0`|`1440`|`2048`|
|`g_best_valid`|`6`|`uint32_t`|`0x1a1d00`|`1440`|`2048`|
|`g_elim_flag`|`6`|`uint32_t`|`0x1a0c20`|`1440`|`2048`|
|`g_ga2_ovf`|`6`|`uint32_t`|`0x0ea1a0`|`2048`|`2048`|
|`g_gx2_ovf`|`6`|`uint32_t`|`0x0eb9a0`|`2048`|`2048`|
|`g_in_heap`|`6`|`uint32_t`|`0x0c7b80`|`1440`|`2048`|
|`g_l1_lc5p_t0`|`6`|`uint32_t`|`0x01b940`|`2048`|`2048`|
|`g_l1_lc5p_t1`|`6`|`uint32_t`|`0x01b140`|`2048`|`2048`|
|`g_l1_lv4_d0`|`6`|`uint32_t`|`0x001140`|`2048`|`2048`|
|`g_l1_lv4_d1`|`6`|`uint32_t`|`0x000940`|`2048`|`2048`|
|`g_l1_lwb_t0`|`6`|`uint32_t`|`0x02c940`|`2048`|`2048`|
|`g_l1_lwb_t1`|`6`|`uint32_t`|`0x02c140`|`2048`|`2048`|
|`g_l1_lwn_t0`|`6`|`uint32_t`|`0x03d940`|`2048`|`2048`|
|`g_l1_lwn_t1`|`6`|`uint32_t`|`0x03d140`|`2048`|`2048`|
|`g_min_poison`|`6`|`uint32_t`|`0x0c6aa0`|`1440`|`2048`|
|`g_min_rem`|`6`|`uint32_t`|`0x0c6500`|`1440`|`2048`|
|`g_msg_cv_lit`|`6`|`uint16_t`|`0x1a0420`|`2048`|`2048`|
|`g_phase`|`6`|`uint32_t`|`0x1a2840`|`1440`|`2048`|
|`g_seen`|`6`|`uint32_t`|`0x1a2de0`|`1440`|`2048`|
|`g_target_phase`|`6`|`uint32_t`|`0x1a1760`|`1440`|`2048`|
|`g_target_valid`|`6`|`uint32_t`|`0x1a11c0`|`1440`|`2048`|
|`g_analyzed`|`7`|`uint16_t`|`0x19bda0`|`4096`|`4096`|
|`g_anl_stamp`|`7`|`uint16_t`|`0x19ada0`|`4096`|`4096`|
|`g_assign`|`7`|`uint32_t`|`0x19f8e0`|`2880`|`4096`|
|`g_bin_has`|`7`|`uint32_t`|`0x0c7040`|`2880`|`4096`|
|`g_ga2`|`7`|`uint32_t`|`0x0ea9a0`|`4096`|`4096`|
|`g_l1_act4_d0`|`7`|`uint32_t`|`0x013b40`|`4096`|`4096`|
|`g_l1_act4_d1`|`7`|`uint32_t`|`0x012b40`|`4096`|`4096`|
|`g_l1_gfa_d0`|`7`|`uint32_t`|`0x004d40`|`4096`|`4096`|
|`g_l1_gfa_d1`|`7`|`uint32_t`|`0x003d40`|`4096`|`4096`|
|`g_l1_gx2_d0`|`7`|`uint32_t`|`0x006f40`|`4096`|`4096`|
|`g_l1_gx2_d1`|`7`|`uint32_t`|`0x005f40`|`4096`|`4096`|
|`g_l1_hp32_d0`|`7`|`uint32_t`|`0x015d40`|`4096`|`4096`|
|`g_l1_hp32_d1`|`7`|`uint32_t`|`0x014d40`|`4096`|`4096`|
|`g_l1_hpo4_d0`|`7`|`uint32_t`|`0x011940`|`4096`|`4096`|
|`g_l1_hpo4_d1`|`7`|`uint32_t`|`0x010940`|`4096`|`4096`|
|`g_l1_lwh_d0`|`7`|`uint32_t`|`0x01a140`|`4096`|`4096`|
|`g_l1_lwh_d1`|`7`|`uint32_t`|`0x019140`|`4096`|`4096`|
|`g_l1_rlo_d0`|`7`|`uint32_t`|`0x00f740`|`4096`|`4096`|
|`g_l1_rlo_d1`|`7`|`uint32_t`|`0x00e740`|`4096`|`4096`|
|`g_l1_vg14_d0`|`7`|`uint32_t`|`0x017f40`|`4096`|`4096`|
|`g_l1_vg14_d1`|`7`|`uint32_t`|`0x016f40`|`4096`|`4096`|
|`g_l1_vh_d0`|`7`|`uint32_t`|`0x002b40`|`4096`|`4096`|
|`g_l1_vh_d1`|`7`|`uint32_t`|`0x001b40`|`4096`|`4096`|
|`g_l1_vn4_d0`|`7`|`uint32_t`|`0x00b340`|`4096`|`4096`|
|`g_l1_vn4_d1`|`7`|`uint32_t`|`0x00a340`|`4096`|`4096`|
|`g_l1_vp4_d0`|`7`|`uint32_t`|`0x00d540`|`4096`|`4096`|
|`g_l1_vp4_d1`|`7`|`uint32_t`|`0x00c540`|`4096`|`4096`|
|`g_l1_vs4_d0`|`7`|`uint32_t`|`0x009140`|`4096`|`4096`|
|`g_l1_vs4_d1`|`7`|`uint32_t`|`0x008140`|`4096`|`4096`|
|`g_lc3_wp`|`7`|`uint32_t`|`0x068800`|`4096`|`4096`|
|`g_lc4_wp`|`7`|`uint32_t`|`0x067800`|`4096`|`4096`|
|`g_learnt_tmp`|`7`|`uint16_t`|`0x19cda0`|`4096`|`4096`|
|`g_lw_has`|`7`|`uint32_t`|`0x04eb20`|`2880`|`4096`|
|`g_rkind`|`7`|`uint32_t`|`0x19dda0`|`2880`|`4096`|
|`g_trail_lim`|`7`|`uint16_t`|`0x19e8e0`|`4096`|`4096`|
|`g_gfa_ovf`|`8`|`uint32_t`|`0x0de1a0`|`8192`|`8192`|
|`g_gx4`|`8`|`uint32_t`|`0x0e81a0`|`8192`|`8192`|
|`g_rsub5`|`8`|`uint32_t`|`0x0c8120`|`8192`|`8192`|
|`g_l1_lc5p_d0`|`9`|`uint32_t`|`0x028140`|`16384`|`16384`|
|`g_l1_lc5p_d1`|`9`|`uint32_t`|`0x024140`|`16384`|`16384`|
|`g_l1_lc5p_d2`|`9`|`uint32_t`|`0x020140`|`16384`|`16384`|
|`g_l1_lc5p_d3`|`9`|`uint32_t`|`0x01c140`|`16384`|`16384`|
|`g_l1_lwb_d0`|`9`|`uint32_t`|`0x039140`|`16384`|`16384`|
|`g_l1_lwb_d1`|`9`|`uint32_t`|`0x035140`|`16384`|`16384`|
|`g_l1_lwb_d2`|`9`|`uint32_t`|`0x031140`|`16384`|`16384`|
|`g_l1_lwb_d3`|`9`|`uint32_t`|`0x02d140`|`16384`|`16384`|
|`g_l1_lwn_d0`|`9`|`uint32_t`|`0x04a140`|`16384`|`16384`|
|`g_l1_lwn_d1`|`9`|`uint32_t`|`0x046140`|`16384`|`16384`|
|`g_l1_lwn_d2`|`9`|`uint32_t`|`0x042140`|`16384`|`16384`|
|`g_l1_lwn_d3`|`9`|`uint32_t`|`0x03e140`|`16384`|`16384`|
|`g_level11`|`9`|`uint32_t`|`0x0ca120`|`16384`|`16384`|
|`g_act`|`10`|`uint16_t`|`0x189fa0`|`23040`|`32768`|
|`g_bin_next`|`10`|`uint16_t`|`0x139ba0`|`32768`|`32768`|
|`g_bin_other`|`10`|`uint16_t`|`0x141ba0`|`32768`|`32768`|
|`g_gfa`|`10`|`uint32_t`|`0x0e01a0`|`32768`|`32768`|
|`g_gx2`|`10`|`uint32_t`|`0x0ec1a0`|`32768`|`32768`|
|`g_hpos`|`10`|`uint16_t`|`0x1791a0`|`23040`|`32768`|
|`g_lc5_wp`|`10`|`uint16_t`|`0x04f800`|`32768`|`32768`|
|`g_lc_meta`|`10`|`uint8_t`|`0x1603a0`|`32768`|`32768`|
|`g_reason_lo`|`10`|`uint16_t`|`0x1953a0`|`23040`|`32768`|
|`g_trail`|`10`|`uint16_t`|`0x18f9a0`|`23040`|`32768`|
|`g_vg_head`|`10`|`uint16_t`|`0x0f41a0`|`23040`|`32768`|
|`g_vmtf_next`|`10`|`uint16_t`|`0x16dda0`|`23040`|`32768`|
|`g_vmtf_prev`|`10`|`uint16_t`|`0x1737a0`|`23040`|`32768`|
|`g_vmtf_stamp`|`10`|`uint16_t`|`0x1683a0`|`23040`|`32768`|
|`g_bin_head`|`11`|`uint16_t`|`0x154fa0`|`46080`|`65536`|
|`g_heap32`|`11`|`uint32_t`|`0x17eba0`|`46080`|`65536`|
|`g_lc3`|`11`|`uint32_t`|`0x0b9800`|`52480`|`65536`|
|`g_lc4`|`11`|`uint32_t`|`0x0a9800`|`65536`|`65536`|
|`g_lc5_off`|`11`|`uint32_t`|`0x057800`|`65536`|`65536`|
|`g_lw_head`|`11`|`uint16_t`|`0x149ba0`|`46080`|`65536`|
|`g_vg_list14`|`11`|`uint32_t`|`0x0ce120`|`65536`|`65536`|
|`g_lw_blit`|`12`|`uint16_t`|`0x0f9ba0`|`131072`|`131072`|
|`g_lw_next`|`12`|`uint16_t`|`0x119ba0`|`131072`|`131072`|
|`g_lc5p`|`13`|`uint16_t`|`0x069800`|`262144`|`262144`|

### 1.1 Explicit Aligned Subword Extract & Masked-RMW Derivation (`caps-v7`)
ALL subword-capable banks `ab in {3,4,6..13}` (conservatively including L1 tag arrays `ab=3,4,6`, L1 data arrays `ab=6,7,9`, and `ab=13` `g_lc5p`) are billed as subword banks: `mem_rd = rd_x + wr_x`, `mem_wr = wr_x`, plus `subword_rd` (`1*cmp32 + 256*sel1 = 893 g/rd`) and `subword_rmw` (`1*cmp32 + 32*eq8 + 32*and1 + 256*sel1 = 1,405 g/wr`). Multi-way caches `ab=2` (`g_wc_*`) are billed conservatively with `(ab2_rd+ab2_wr+evict2)` in BOTH `mem_rd_ab2_w256` and `mem_wr_ab2_w256` (`evict2=wr_6+wr_7+wr_9+wr_10+wr_11+wr_12=49272890299`). `ab=3` sums BOTH fullword `g_wc_hp32` (`ab3_rd+ab3_wr+evict3`, `evict3=wr_7=20688983513`) AND subword `g_l1_lv4_t` (`rd_3, wr_3`) without overlap.

## 2. ELF Section Sizes (`<= 2,097,152 B` = `mem_log2=21` on 6/6 GCC & 4/4 Clang builds)
- **AppA `o2`:** `alloc=1915391`, `stk_ub=1928` (`run_blake3_r3_kpin_attack(688)->solve_kpin_one.constprop.0(320)->build_kpin_instance(240)->g_dual(160)->dual_add_diff(184)->v_add_c.constprop.0(88)->b_fa(48)->b_and2(40)->uf_find(32)`), `tot=1917319` (`spare=179833`, `vs=0, md=0, sse=2375, dr=0`).
- **AppA `o2_nosse`:** `alloc=1916408`, `stk_ub=1912` (`run_blake3_r3_kpin_attack(688)->solve_kpin_one.constprop.0(312)->build_kpin_instance(232)->g_dual(160)->dual_add_diff(184)->v_add_c.constprop.0(88)->b_fa(48)->b_and2(40)->uf_find(32)`), `tot=1918320` (`spare=178832`, `vs=0, md=0, sse=0, dr=0`).
- **AppA `os`:** `alloc=1829010`, `stk_ub=1768` (`run_blake3_r3_kpin_attack(848)->bcp_propagate(176)->eval_gate_prop(160)->gw_check4(80)->enqueue_lit_sub(64)->enqueue_lit(80)->set_reason(80)->wb4_rlo_slot(96)->l1_rlo_wr_line(56)`), `tot=1830778` (`spare=266374`, `vs=0, md=0, sse=32, dr=0`).
- **AppA `os_nosse`:** `alloc=1828835`, `stk_ub=1736` (`run_blake3_r3_kpin_attack(848)->bcp_propagate(160)->eval_gate_prop(152)->gw_check4(72)->enqueue_lit_sub(64)->enqueue_lit(80)->set_reason(80)->wb4_rlo_slot(96)->l1_rlo_wr_line(56)`), `tot=1830571` (`spare=266581`, `vs=0, md=0, sse=0, dr=0`).
- **AppA `c99_o2`:** `alloc=1915391`, `stk_ub=1928` (`run_blake3_r3_kpin_attack(688)->solve_kpin_one.constprop.0(320)->build_kpin_instance(240)->g_dual(160)->dual_add_diff(184)->v_add_c.constprop.0(88)->b_fa(48)->b_and2(40)->uf_find(32)`), `tot=1917319` (`spare=179833`, `vs=0, md=0, sse=2375, dr=0`).
- **AppA `c99_os_nosse`:** `alloc=1828835`, `stk_ub=1736` (`run_blake3_r3_kpin_attack(848)->bcp_propagate(160)->eval_gate_prop(152)->gw_check4(72)->enqueue_lit_sub(64)->enqueue_lit(80)->set_reason(80)->wb4_rlo_slot(96)->l1_rlo_wr_line(56)`), `tot=1830571` (`spare=266581`, `vs=0, md=0, sse=0, dr=0`).
- **AppB `o2`:** `alloc=1952426`, `stk_ub=1952` (`run_blake3_r3_kpin_attack(672)->solve_kpin_one(336)->build_kpin_instance(256)->g_dual(160)->dual_add_diff(184)->v_add_c.constprop.0(88)->b_fa(48)->b_and2(64)->b_emit_gate(16)`), `tot=1954378` (`spare=142774`, `vs=0, md=0, sse=2395, dr=0`).
- **AppB `o2_nosse`:** `alloc=1953746`, `stk_ub=1944` (`run_blake3_r3_kpin_attack(688)->solve_kpin_one(328)->build_kpin_instance(240)->g_dual(160)->dual_add_diff(184)->v_add_c.constprop.0(88)->b_fa(48)->b_and2(64)->b_emit_gate(16)`), `tot=1955690` (`spare=141462`, `vs=0, md=0, sse=0, dr=0`).
- **AppB `os`:** `alloc=1863783`, `stk_ub=1952` (`run_blake3_r3_kpin_attack(656)->solve_kpin_one(368)->bcp_propagate(176)->eval_gate_prop(160)->gw_check4(80)->enqueue_lit_sub(64)->enqueue_lit(80)->set_reason(80)->wb4_rlo_slot(96)->l1_rlo_wr_line(56)`), `tot=1865735` (`spare=231417`, `vs=0, md=0, sse=32, dr=0`).
- **AppB `os_nosse`:** `alloc=1863578`, `stk_ub=1912` (`run_blake3_r3_kpin_attack(656)->solve_kpin_one(360)->bcp_propagate(160)->eval_gate_prop(152)->gw_check4(72)->enqueue_lit_sub(64)->enqueue_lit(80)->set_reason(80)->wb4_rlo_slot(96)->l1_rlo_wr_line(56)`), `tot=1865490` (`spare=231662`, `vs=0, md=0, sse=0, dr=0`).
- **AppB `c99_o2`:** `alloc=1952426`, `stk_ub=1952` (`run_blake3_r3_kpin_attack(672)->solve_kpin_one(336)->build_kpin_instance(256)->g_dual(160)->dual_add_diff(184)->v_add_c.constprop.0(88)->b_fa(48)->b_and2(64)->b_emit_gate(16)`), `tot=1954378` (`spare=142774`, `vs=0, md=0, sse=2395, dr=0`).
- **AppB `c99_os_nosse`:** `alloc=1863578`, `stk_ub=1912` (`run_blake3_r3_kpin_attack(656)->solve_kpin_one(360)->bcp_propagate(160)->eval_gate_prop(152)->gw_check4(72)->enqueue_lit_sub(64)->enqueue_lit(80)->set_reason(80)->wb4_rlo_slot(96)->l1_rlo_wr_line(56)`), `tot=1865490` (`spare=231662`, `vs=0, md=0, sse=0, dr=0`).
- **Clang `-Werror -mno-sse -mno-sse2`:** `app_a_o2_nosse=PASS`, `app_a_os_nosse=PASS`, `app_b_o2_nosse=PASS`, `app_b_os_nosse=PASS`.

### 2.1 Control Decode, Scalar Phi-Mux & Exact `int32_add` Derivation (`dc_branch_sel_1b`, `dc_state_phi_sel32`, `int32_add`)
Totals: `dc_branch_sel_1b=4273580185021183325729` (`on=4269904751380906009660`, `sa=3082769610939171648`, `sb=588419914453524720`, `pp=4244114884619701`), `dc_state_phi_sel32=3498510731858481231244` (`on=3495570398409897623430`, `sa=2465504708174364384`, `sb=470580227478322416`, `pp=4248512930921014`). Failed/aborted trials are bounded identically to successful trials. Groups sharing an identical unconditional entry decrement (`6` `4W-2048` fns -> `g_rd_ab6_left-=2`, `20` `2W-256` fns -> `g_rd_ab4_left--`, `2` `2W-128` fns -> `g_rd_ab3_left--`, `2`/`9` `wb4_*_miss` fns -> L1 `rd_6//2` / `rd_4`) satisfy `sum(n_f) <= cap + 1`, so charging `max_block` once per group is exact and sound. Likewise `4` `wc_{lc,lw,l2,l3}_flush` fns are mutually exclusive inside `wc_lc_load_lru` (plus all 4 in `lc_all_flush`), bounded jointly by `min(lc_pool_ops, rd_6//2)+1+4*(2C+6)`. `analyze_conflict:for@2640` (`i < lidx`) is bounded by `2048*(C+1)` and inner `for@2651` (`k < len`, `len <= 12`) by `min(ac_step+1, 12*2048*(C+1))`. Every online AST-counted block sums exactly to `AppA_online` (`int32_add=3127970079916936171136`, `dc=4269904751380906009660`, `phi32=3495570398409897623430`; `StA+spec=2160130332452563680`, `StB=412337947152622320`, `AppB=650910884070272`, grand `int32_add=3130543199107425427408`).
|Component|Basis|i32a|dc|phi32|Mult|Sum_i32a|Sum_dc|Sum_phi32|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|rd2:bcp_propagate:while@2178|T*(rd2+1)|73|83|65|7288028659460474310|532026092140614624630|604906378735219367730|473721862864930830150|
|wr2:vmtf_rescale:while@2045|T*(wr2+1)|4|17|18|1266721554462666192|5066886217850664768|21534266425865325264|22800987980327991456|
|rd3_grd|T*(rd3+64)|0|1|1|649235041106365164|0|649235041106365164|649235041106365164|
|wr3_grd|T*(wr3+64)|0|1|1|278450685540956148|0|278450685540956148|278450685540956148|
|rd3:heap_sift_up_va:for@2107|T*(rd3+1)|20|59|40|649235035367996682|12984700707359933640|38304867086711804238|25969401414719867280|
|wr3:-|T*(wr3+1)|0|0|0|278450679802587666|0|0|0|
|rd4_grd|T*(rd4+64)|0|1|1|1549298026201933656|0|1549298026201933656|1549298026201933656|
|wr4_grd|T*(wr4+64)|0|1|1|575747302269113040|0|575747302269113040|575747302269113040|
|rd4:-|T*(rd4+1)|0|0|0|1549298020463565174|0|0|0|
|wr4:-|T*(wr4+1)|0|0|0|575747296530744558|0|0|0|
|rd6_grd|T*(rd6+64)|0|1|1|5536165260613927896|0|5536165260613927896|5536165260613927896|
|wr6_grd|T*(wr6+64)|0|1|1|1881879177840685650|0|1881879177840685650|1881879177840685650|
|rd6:pick_branch_var_vmtf:while@2675|T*(rd6+1)|41|60|46|5536165254875559414|226982775449897935974|332169915292533564840|254663601724275733044|
|wr6:recompute_lbd:for@2568|T*(wr6+1)|17|28|27|1881879172102317168|31991945925739391856|52692616818864880704|50810737646762563536|
|rd7_grd|T*(rd7+64)|0|1|1|3728423968466875788|0|3728423968466875788|3728423968466875788|
|wr7_grd|T*(wr7+64)|0|1|1|1884460496553530478|0|1884460496553530478|1884460496553530478|
|rd7:analyze_conflict:for@2635|T*(rd7+1)|13|24|23|3728423962728507306|48469511515470594978|89482175105484175344|85753751142755668038|
|wr7:-|T*(wr7+1)|0|0|0|1884460490815161996|0|0|0|
|rd8_grd|T*(rd8+64)|0|1|1|212647796827106982|0|212647796827106982|212647796827106982|
|wr8_grd|T*(wr8+64)|0|1|1|96200516899274634|0|96200516899274634|96200516899274634|
|rd8:-|T*(rd8+1)|0|0|0|212647791088738500|0|0|0|
|wr8:-|T*(wr8+1)|0|0|0|96200511160906152|0|0|0|
|rd9_grd|T*(rd9+64)|0|1|1|1122301342761587208|0|1122301342761587208|1122301342761587208|
|wr9_grd|T*(wr9+64)|0|1|1|498386156599926870|0|498386156599926870|498386156599926870|
|rd9:-|T*(rd9+1)|0|0|0|1122301337023218726|0|0|0|
|wr9:-|T*(wr9+1)|0|0|0|498386150861558388|0|0|0|
|rd10_grd|T*(rd10+64)|0|1|1|454917978641435628|0|454917978641435628|454917978641435628|
|wr10_grd|T*(wr10+64)|0|1|1|122605051461803130|0|122605051461803130|122605051461803130|
|rd10:bcp_propagate:while@2180|T*(rd10+1)|237|301|233|454917972903067146|107815559578026913602|136930309843823210946|105995887686414645018|
|wr10:-|T*(wr10+1)|0|0|0|122605045723434648|0|0|0|
|rd11_grd|T*(rd11+64)|0|1|1|334901765614489524|0|334901765614489524|334901765614489524|
|wr11_grd|T*(wr11+64)|0|1|1|26706748471189446|0|26706748471189446|26706748471189446|
|rd11:-|T*(rd11+1)|0|0|0|334901759876121042|0|0|0|
|wr11:rebuild_irred_watches:for@1582|T*(wr11+1)|1|1|0|26706742732820964|26706742732820964|26706742732820964|0|
|rd12_grd|T*(rd12+64)|0|1|1|151406834635953270|0|151406834635953270|151406834635953270|
|wr12_grd|T*(wr12+64)|0|1|1|73994161332525588|0|73994161332525588|73994161332525588|
|rd12:rebuild_irred_watches:for@1547|T*(rd12+1)|15|149|247|151406828897584788|2271102433463771820|22559617505740133412|37397486737703442636|
|wr12:-|T*(wr12+1)|0|0|0|73994155594157106|0|0|0|
|rd13_grd|T*(rd13+64)|0|1|1|32188478624375964|0|32188478624375964|32188478624375964|
|wr13_grd|T*(wr13+64)|0|1|1|1223553691286124|0|1223553691286124|1223553691286124|
|rd13:-|T*(rd13+1)|0|0|0|32188472886007482|0|0|0|
|wr13:-|T*(wr13+1)|0|0|0|1223547952917642|0|0|0|
|aux_lp:bcp_propagate:for@2235|T*(lp+1)|46|60|45|721379287519666314|33183447225904650444|43282757251179978840|32462067938384984130|
|aux_rs:-|T*(rs+1)|0|0|0|237151058983349280|0|0|0|
|aux_uf:uf_find:for@1609|T*(uf+1)|2|8|7|70610988511866|141221977023732|564887908094928|494276919583062|
|aux_lr:lit_redundant:for@2549|T*(lr+1)|16|54|48|422754848941030650|6764077583056490400|22828761842815655100|20292232749169471200|
|aux_ac:analyze_conflict:for@2599|T*(ac+1)|17|46|41|36305847000465042|617199399007905714|1670068962021391932|1488539727019066722|
|aux_hs:heap_sift_up_va:entry|T*(hs+1)|11|48|38|13098373391215926|144082107303375186|628721922778364448|497738188866205188|
|aux_ax:heap_insert:entry|T*(ax+1)|80|123|94|134103798803425374|10728303904274029920|16494767252821321002|12605757087521985156|
|aux_gx:eval_x2_prop:entry|T*(gx+1)|129|192|159|214254092318240172|27638777909052982188|41136785725102113024|34066400678600187348|
|aux_ga:eval_a2_prop:entry|T*(ga+1)|127|185|150|31701628428801606|4026106810457803962|5864801259328297110|4755244264320240900|
|aux_g4:eval_x4lm_prop:entry|T*(g4+1)|481|635|452|25029039257553408|12038967882883189248|15893439928546414080|11313125744414140416|
|aux_gf:eval_fa_prop:entry|T*(gf+1)|2513|3148|2308|216362197749409866|543718202944266993258|681108198515142258168|499363952405637970728|
|aux_ci:cdcl_solve:while@2727|T*(ci+1)|271|375|441|820054664191026|222234813995768046|307520499071634750|361644106908242466|
|aux_lw:bcp_propagate:while@2189|T*(lw+1)|481|636|556|515951336315943264|248172592767968709984|328145049896939915904|286868942991664454784|
|aux_rp:reduce_learnts:for@2277|T*(rp+1)|115|136|100|946202766979470|108813318202639050|128683576309207920|94620276697947000|
|aux_rn:reduce_learnts:for@2289|T*(rn+1)|303|496|493|7311403296388950|2215355198805851850|3626456035008919200|3604521825119752350|
|aux_rw:reduce_learnts:for@2320|T*(rw+1)|51|74|70|818287519954212|41732663517664812|60553276476611688|57280126396794840|
|aux_ab:-|T*(ab+1)|0|0|0|584767073880|0|0|0|
|aux_lrw:lit_redundant:while@2540|T*(lrw+1)|104|268|249|226689747362923614|23575733725744055856|60752852293263528552|56445747093367979886|
|aux_acs:analyze_conflict:for@2571|T*(acs+1)|87|205|192|16169388894743040|1406736833842644480|3314724723422323200|3104522667790663680|
|aux_rla:reduce_learnts:for@2413|T*(rla+1)|104|210|192|3403927133180772|354008421850800288|714824697967962120|653554009570708224|
|aux_slw:shrink_learnt:while@2480|T*(slw+1)|97|207|189|221507553395276874|21486232679341856778|45852063552822312918|41864927591707329186|
|aux_vms:vmtf_bump_analyzed:for@2098|T*(vms+1)|98|192|164|14827565698423830|1453101438445535340|2846892614097375360|2431720774541508120|
|aux_eqs:enqueue_lit_sub:entry|T*(eqs+1)|282|373|317|118300550061999690|33360755117483912580|44126105173125884370|37501274369653901730|
|exp:add_bin_clause:entry|cap_bound|543|692|528|584767073880|317528521116840|404658815124960|308757015008640|
|exp:analyze_conflict:for@2651|cap_bound|12|26|24|36305847000465042|435670164005580504|943952022012091092|871340328011161008|
|exp:analyze_conflict:for@2640|cap_bound|55|109|93|373085223086518272|20519687269758504960|40666289316430491648|34696925747046199296|
|exp:backtrack_to:while@2169|cap_bound|148|185|135|1266721554462666192|187474790060474596416|234343487575593245520|171007409852459935920|
|exp:bcp_propagate:entry|cap_bound|0|1|0|820054937446668|0|820054937446668|0|
|exp:bcp_propagate:for@2213:w01_skip|cap_bound|0|2|0|14576057318920948620|0|29152114637841897240|0|
|exp:bcp_propagate:while@2178:bin_confl|cap_bound|73|83|65|183219729665280|13375040265565440|15207237562218240|11909282428243200|
|exp:cdcl_solve:for@2748|cap_bound|4|25|27|305346784596480|1221387138385920|7633669614912000|8244363184104960|
|exp:cdcl_solve:for@2769|cap_bound|74|80|55|2100701933890560|155451943107901440|168056154711244800|115538606363980800|
|exp:gate_subclause:entry|cap_bound|13|83|74|237151058983349280|3082963766783540640|19683537895617990240|17549178364767846720|
|exp:heap_sift_down_va:entry|cap_bound|114|357|252|96066556599851838|10951587452383109532|34295760706147106166|24208772263162663176|
|exp:peek_top_act:while@2698|cap_bound|91|138|92|65827094062958382|5990265559729212762|9084138980688256716|6056092653792171144|
|exp:pick_branch_var_heap:while@2681|cap_bound|91|138|92|65827094062958382|5990265559729212762|9084138980688256716|6056092653792171144|
|exp:shrink_learnt:for@2463|cap_bound|11|30|17|23317826442907392|256496090871981312|699534793287221760|396403049529425664|
|exp:shrink_learnt:for@2522|cap_bound|2|2|1|23317826442907392|46635652885814784|46635652885814784|23317826442907392|
|exp:snapshot_target_and_best:for@2707|cap_bound|111|454|438|295219679108769360|32769384381073398960|134029734315381289440|129306219449640979680|
|exp:vmtf_bump_analyzed:for@2094|cap_bound|0|1|0|3728423962728507306|0|3728423962728507306|0|
|exp:vmtf_rescale:entry|cap_bound|0|1|0|25790414003244|0|25790414003244|0|
|exp:vmtf_sift_down_cached:entry|cap_bound|42|86|126|29655504299713776|1245531180587978592|2550373369775384736|3736593541763935776|
|exp:wb4_act4_flush:entry|cap_bound|4|13|4|728682440681712|2914729762726848|9472871728862256|2914729762726848|
|exp:wb4_hpo4_flush:entry|cap_bound|4|13|4|728682440681712|2914729762726848|9472871728862256|2914729762726848|
|exp:wb4_lwb_flush:entry|cap_bound|4|13|4|728682440681712|2914729762726848|9472871728862256|2914729762726848|
|exp:wb4_lwh_flush:entry|cap_bound|4|13|4|728682440681712|2914729762726848|9472871728862256|2914729762726848|
|exp:wb4_lwn_flush:entry|cap_bound|4|13|4|728682440681712|2914729762726848|9472871728862256|2914729762726848|
|exp:wb4_rlo_flush:entry|cap_bound|4|13|4|728682440681712|2914729762726848|9472871728862256|2914729762726848|
|exp:wb4_vn4_flush:entry|cap_bound|4|13|4|728682440681712|2914729762726848|9472871728862256|2914729762726848|
|exp:wb4_vp4_flush:entry|cap_bound|4|13|4|728682440681712|2914729762726848|9472871728862256|2914729762726848|
|exp:wb4_vs4_flush:entry|cap_bound|4|13|4|728682440681712|2914729762726848|9472871728862256|2914729762726848|
|exp:wc_c3_flush:entry|cap_bound|0|2|5|335266101187547112|0|670532202375094224|1676330505937735560|
|exp:wc_c3w_flush:entry|cap_bound|0|2|5|3728788304039933376|0|7457576608079866752|18643941520199666880|
|exp:wc_c4_flush:entry|cap_bound|0|2|5|335266101187547112|0|670532202375094224|1676330505937735560|
|exp:wc_c4w_flush:entry|cap_bound|0|2|5|3728788304039933376|0|7457576608079866752|18643941520199666880|
|exp:wc_c5o_flush:entry|cap_bound|17|11|5|335266101187547112|5699523720188300904|3687927113063018232|1676330505937735560|
|exp:wc_c5w_flush:entry|cap_bound|33|11|5|455282314214493216|15024316369078276128|5008105456359425376|2276411571072466080|
|exp:wc_core_flush:entry|cap_bound|206|119|56|728682440681712|150108582780432672|86713210441123728|40806216678175872|
|exp:wc_hp32_flush:entry|cap_bound|8|25|8|1884824832126588066|15078598657012704528|47120620803164701650|15078598657012704528|
|exp:wc_lc_compact_copy:entry|cap_bound|0|1|0|334901759876121042|0|334901759876121042|0|
|exp:wc_lc_load_lru:entry|cap_bound|2|18|123|721379287519666314|1442758575039332628|12984827175353993652|88729652364918956622|
|exp:wc_lv4_miss:entry|cap_bound|5|16|16|649235035367996682|3246175176839983410|10387760565887946912|10387760565887946912|
|exp:wc_lv4_slot:entry|cap_bound|1|5|7|8554750213832055288|8554750213832055288|42773751069160276440|59883251496824387016|
|exp:wc_lw_wb_flush:entry|cap_bound|21|24|9|728682440681712|15302331254315952|17488378576361088|6558141966135408|
|exp:wc_tr0_load:entry|cap_bound|66|21|6|454917972903067146|30024586211602431636|9553277430964410066|2729507837418402876|
|exp:wc_tr1_load:entry|cap_bound|66|21|6|454917972903067146|30024586211602431636|9553277430964410066|2729507837418402876|
|exp:grp_l1_4w(l1_lc5p_rd_line:entry)|cap_bound|163|108|68|2768082627483322314|451197468279781537182|298952923768198809912|188229618668865917352|
|exp:grp_l1_2w256(l1_act4_rd_line:entry)|cap_bound|130|70|30|1549298020463565174|201408742660263472620|108450861432449562180|46478940613906955220|
|exp:grp_l1_2w128(l1_lv4_rd_line:entry)|cap_bound|64|52|30|649235035367996682|41551042263551787648|33760221839135827464|19477051061039900460|
|exp:grp_wb4_ab6(wb4_lwb_miss:entry)|cap_bound|5|16|16|2768082627483322314|13840413137416611570|44289322039733157024|44289322039733157024|
|exp:grp_wb4_ab4(wc_hp32_miss:entry)|cap_bound|24|46|27|1549298020463565174|37183152491125564176|71267708941323998004|41831046552516259698|
|exp:grp_wc_flush_lc(wc_l2_flush:entry)|cap_bound|0|2|1|722836653129711450|0|1445673306259422900|722836653129711450|
|ac_for_ab6_10|T*(rd6+C+1)|0|0|0|5536347425303559414|0|0|0|
|confl_ops|T*(C+1)|27636|76133|145256|182170519085214|5034464465438974104|13869188129514597462|26461360920241844784|
|dec_or_confl|T*(cdcl_iter+1)|2633|3446|2412|820054664191026|2159203930814971458|2825908372802275596|1977971850028754712|
|once+unwind+b3x2|T|58760536|96939440|83029762|91085214|5352215996314704|8829749637440160|7562783640139068|
|outer+inner_seed|T|172|1059|972|91085214|15666656808|96459241626|88534828008|
|phase0+b3|B0_CAP|148|967|966|395120095431952958|58477774123929037784|382081132282698510386|381686012187266557428|
|final_chk|1|456|2918|2982|1|456|2918|2982|
|AppA_online_sum|sum|-|-|-|-|3127970079916936171136|4269904751380906009660|3495570398409897623430|
Static control census (`fn:if/for/while/ret`): _opt_shl1_32:5/0/0/1 add_bin_clause:7/0/1/8 add_bin_watch:1/0/0/1 add_learnt:8/1/1/6 analyze_conflict:43/15/3/6 analyze_lit:5/0/0/1 b_and2:5/0/0/6 b_emit_gate:2/0/0/2 b_fa:12/0/0/12 b_lc_rd:4/0/0/5 b_lc_wr:5/0/0/3 b_new_var:1/0/0/2 b_rd_g0:0/0/0/1 b_rd_g1:0/0/0/1 b_rd_g2:0/0/0/1 b_rd_g3:0/0/0/1 b_rd_g4:0/0/0/1 b_rd_lv:0/0/0/1 b_rd_mc:0/0/0/1 b_rd_uf:0/0/0/1 b_xor2:6/0/0/7 backtrack_to:4/0/1/0 bcp_propagate:32/3/3/8 bit_at32:0/0/0/1 build_kpin_instance:4/7/0/1 bump_var:8/1/0/2 c_mod_diff_known_xor:3/1/0/2 cdcl_solve:60/8/3/13 dec_ac_scan:1/0/0/2 dec_ac_step:1/0/0/2 dec_add_bin:1/0/0/2 dec_aux_call:1/0/0/2 dec_b0_budget:2/0/0/3 dec_cdcl_iter:1/0/0/2 dec_enq_sub:1/0/0/2 dec_ge_a2:1/0/0/2 dec_ge_fa:1/0/0/2 dec_ge_x2:1/0/0/2 dec_ge_x4lm:1/0/0/2 dec_hs_call:1/0/0/2 dec_lc_pool_op:1/0/0/2 dec_lr_step:1/0/0/2 dec_lr_step_n:1/0/0/2 dec_lr_wstep:1/0/0/2 dec_lw_step:1/0/0/2 dec_rl_att:1/0/0/2 dec_rl_pin_step:1/0/0/2 dec_rl_scan:1/0/0/2 dec_rl_wscan:1/0/0/2 dec_rsub_op:1/0/0/2 dec_sl_wstep:1/0/0/2 dec_trials_budget:2/0/0/1 dec_uf_step:1/0/0/2 dec_verify_budget:2/0/0/3 dec_vmtf_step:1/0/0/2 dec_wc_ab2_rd:1/0/0/2 dec_wc_ab2_wr:1/0/0/2 dec_wc_ab3_rd:1/0/0/2 dec_wc_ab3_wr:1/0/0/2 decide_phase:6/0/0/6 div18_u32:1/0/0/0 div23_u32:2/0/0/0 div3_u32:2/0/0/0 div5_u32:2/0/0/0 dual_add_diff:23/1/0/1 enqueue_lit:3/0/0/1 enqueue_lit_sub:3/0/0/2 eval_a2_prop:1/0/0/2 eval_fa_prop:28/0/0/15 eval_gate_prop:3/0/0/4 eval_x2_prop:9/0/0/5 eval_x4lm_prop:7/0/0/8 extract_word_from_table:1/1/0/0 finalize_gates_and_csr:104/13/0/6 g_dual:15/0/0/1 g_single_sync_partial:1/0/0/0 gate_pin_count:3/0/0/4 gate_subclause:30/0/0/8 get_assign:0/0/0/1 get_bin_has:5/2/0/4 get_elim:0/0/0/1 get_in_heap:5/2/0/4 get_lw_has:5/2/0/4 get_min_p:0/0/0/1 get_min_r:0/0/0/1 get_phase:0/0/0/1 get_reason:3/0/0/4 get_seen:0/0/0/1 get_target_phase:0/0/0/1 get_target_valid:0/0/0/1 gpk_rd_a2:4/0/0/2 gpk_rd_fa:6/0/0/3 gpk_rd_x2:6/0/0/3 gpk_rd_x4:2/0/0/1 gpk_wr_a2:4/0/0/3 gpk_wr_fa:4/0/0/3 gpk_wr_x2:4/0/0/3 gpk_wr_x4:2/0/0/2 gw_check3:5/0/0/3 gw_check3_v:5/0/0/6 gw_check4:3/0/0/3 gw_initial_propagate:1/1/0/2 heap32_rescale_all:1/1/0/0 heap_insert:2/0/0/2 heap_sift_down_va:3/2/0/0 heap_sift_up_va:3/1/0/1 i_log10_u32:6/0/0/7 i_log2_u32:0/0/1/1 i_sqrt_u32:1/0/2/1 init_verify_budget:0/1/0/0 l1_act4_flush:9/5/0/6 l1_act4_rd_line:16/8/0/11 l1_act4_reset:1/1/0/1 l1_act4_wr_line:15/7/0/10 l1_gfa_rd_line:12/4/0/9 l1_gfa_reset:1/1/0/1 l1_gx2_rd_line:12/4/0/9 l1_gx2_reset:1/1/0/1 l1_hp32_flush:9/5/0/6 l1_hp32_rd_line:16/8/0/11 l1_hp32_reset:1/1/0/1 l1_hp32_wr_line:15/7/0/10 l1_hpo4_flush:9/5/0/6 l1_hpo4_rd_line:16/8/0/11 l1_hpo4_reset:1/1/0/1 l1_hpo4_wr_line:15/7/0/10 l1_lc5p_flush:17/9/0/11 l1_lc5p_rd_line:36/14/0/19 l1_lc5p_reset:1/1/0/1 l1_lc5p_wr_line:35/13/0/18 l1_lv4_flush:9/3/0/6 l1_lv4_rd_line:16/6/0/11 l1_lv4_reset:1/1/0/1 l1_lv4_wr_line:15/6/0/10 l1_lwb_flush:17/9/0/11 l1_lwb_rd_line:36/14/0/19 l1_lwb_reset:1/1/0/1 l1_lwb_wr_line:35/13/0/18 l1_lwh_flush:9/5/0/6 l1_lwh_rd_line:16/8/0/11 l1_lwh_reset:1/1/0/1 l1_lwh_wr_line:15/7/0/10 l1_lwn_flush:17/9/0/11 l1_lwn_rd_line:36/14/0/19 l1_lwn_reset:1/1/0/1 l1_lwn_wr_line:35/13/0/18 l1_rlo_flush:9/5/0/6 l1_rlo_rd_line:16/8/0/11 l1_rlo_reset:1/1/0/1 l1_rlo_wr_line:15/7/0/10 l1_vg14_rd_line:12/4/0/9 l1_vg14_reset:1/1/0/1 l1_vh_rd_line:12/5/0/9 l1_vh_reset:1/1/0/1 l1_vn4_flush:9/5/0/6 l1_vn4_rd_line:16/8/0/11 l1_vn4_reset:1/1/0/1 l1_vn4_wr_line:15/7/0/10 l1_vp4_flush:9/5/0/6 l1_vp4_rd_line:16/8/0/11 l1_vp4_reset:1/1/0/1 l1_vp4_wr_line:15/7/0/10 l1_vs4_flush:9/5/0/6 l1_vs4_rd_line:16/8/0/11 l1_vs4_reset:1/1/0/1 l1_vs4_wr_line:15/7/0/10 lc3_rd:2/0/0/1 lc3_wp_rd:2/0/0/2 lc3_wp_wr:2/0/0/1 lc3_wr:2/0/0/1 lc4_rd:2/0/0/1 lc4_wp_rd:2/0/0/2 lc4_wp_wr:2/0/0/1 lc4_wr:2/0/0/1 lc5_off_rd:2/1/0/2 lc5_off_wr:2/0/0/1 lc5_wp_rd:2/1/0/2 lc5_wp_wr:2/0/0/1 lc_bucket:0/0/0/1 lc_clause_len:1/0/1/2 lc_clause_len_cap:2/0/1/3 lc_clear_locked_pin:0/3/0/0 lc_fetch_clause:11/0/1/11 lc_get_off:0/0/0/1 lc_is_del:0/0/0/1 lc_is_valid_cid:3/0/0/4 lc_mark_del_split:1/0/0/0 lc_pool_lit:0/0/0/1 lc_skip_pads:0/0/0/1 lc_slot_cid_from_idx:2/0/0/3 lit_neg:0/0/0/1 lit_redundant:15/2/1/5 lit_val:2/0/0/3 lit_var:0/0/0/1 log1p_q6:7/0/0/8 lvl_has:0/0/0/1 min_push:4/0/0/5 mul_u32:2/1/0/1 neg_v:0/0/0/1 peek_top_act:2/0/1/2 phase0_find_b0:4/0/1/2 pick_branch_var:5/1/0/3 pick_branch_var_heap:2/0/1/2 pick_branch_var_vmtf:3/1/1/3 pin_mask_word:7/0/0/8 rebuild_irred_watches:30/8/0/6 rebuild_order_structures:4/5/0/1 recompute_lbd:2/2/0/2 reduce_learnts:80/15/0/12 ror32:0/0/0/1 run_blake3_r3_kpin_attack:6/6/1/5 set_bin_has:3/0/0/1 set_in_heap:3/0/0/1 set_lw_has:3/0/0/1 set_reason:1/0/0/0 shl1_16:4/0/0/1 shl1_32:5/0/0/1 shl_pair_u32:4/0/0/1 shl_u32:5/0/0/1 shr_pair_u32:4/0/0/1 shr_u32:5/0/0/1 shrink_learnt:30/8/2/4 shrink_push:3/0/0/4 snapshot_target_and_best:9/2/0/1 solve_kpin_one:12/3/0/13 solver_clear_mutable:6/9/0/0 trials_remaining:0/0/0/1 uf_eq:4/0/0/3 uf_find:3/1/0/4 v10_rand32:1/0/0/1 v_add_c:1/1/0/0 v_const:0/1/0/0 v_copy:0/1/0/0 v_eq:0/1/0/0 v_eq_xor:0/1/0/0 v_is_zero:1/1/0/2 v_new:0/1/0/0 v_ror:0/1/0/0 v_xor:0/1/0/0 v_zero:0/1/0/0 vmtf_bump_analyzed:6/5/1/1 vmtf_enqueue_front:3/0/0/0 vmtf_move_to_front:7/0/0/2 vmtf_rescale:0/0/1/0 vmtf_sift_down_cached:6/1/0/0 w8_get_bits_c:11/0/0/2 w8_get_u32:0/0/0/1 w8_set_bits_c:25/0/0/0 w8_set_u32:7/0/0/0 wb4_act4_flush:2/1/0/1 wb4_act4_miss:11/1/0/3 wb4_act4_rd:2/0/0/3 wb4_act4_reset:0/1/0/0 wb4_act4_slot:5/0/0/5 wb4_act4_wr:2/0/0/2 wb4_hpo4_flush:2/1/0/1 wb4_hpo4_miss:11/1/0/3 wb4_hpo4_rd:2/0/0/3 wb4_hpo4_reset:0/1/0/0 wb4_hpo4_slot:5/0/0/5 wb4_hpo4_wr:2/0/0/2 wb4_lwb_flush:2/1/0/1 wb4_lwb_miss:11/1/0/3 wb4_lwb_rd:2/0/0/3 wb4_lwb_reset:0/1/0/0 wb4_lwb_slot:5/0/0/5 wb4_lwb_wr:2/0/0/2 wb4_lwh_flush:2/1/0/1 wb4_lwh_miss:11/1/0/3 wb4_lwh_rd:2/0/0/3 wb4_lwh_reset:0/1/0/0 wb4_lwh_slot:5/0/0/5 wb4_lwh_wr:2/0/0/2 wb4_lwn_flush:2/1/0/1 wb4_lwn_miss:11/1/0/3 wb4_lwn_rd:2/0/0/3 wb4_lwn_reset:0/1/0/0 wb4_lwn_slot:5/0/0/5 wb4_lwn_wr:2/0/0/2 wb4_rlo_flush:2/1/0/1 wb4_rlo_miss:11/1/0/3 wb4_rlo_rd:2/0/0/3 wb4_rlo_reset:0/1/0/0 wb4_rlo_slot:5/0/0/5 wb4_rlo_wr:2/0/0/2 wb4_vn4_flush:2/1/0/1 wb4_vn4_miss:11/1/0/3 wb4_vn4_rd:2/0/0/3 wb4_vn4_reset:0/1/0/0 wb4_vn4_slot:5/0/0/5 wb4_vn4_wr:2/0/0/2 wb4_vp4_flush:2/1/0/1 wb4_vp4_miss:11/1/0/3 wb4_vp4_rd:2/0/0/3 wb4_vp4_reset:0/1/0/0 wb4_vp4_slot:5/0/0/5 wb4_vp4_wr:2/0/0/2 wb4_vs4_flush:2/1/0/1 wb4_vs4_miss:11/1/0/3 wb4_vs4_rd:2/0/0/3 wb4_vs4_reset:0/1/0/0 wb4_vs4_slot:5/0/0/5 wb4_vs4_wr:2/0/0/2 wc256_get_u16:0/0/0/1 wc_as4_slot:15/3/0/7 wc_c3_flush:2/0/0/1 wc_c3w_flush:2/0/0/1 wc_c4_flush:2/0/0/1 wc_c4w_flush:2/0/0/1 wc_c5o_flush:2/1/0/1 wc_c5w_flush:2/1/0/1 wc_core_flush:18/8/0/9 wc_core_reset:0/1/0/0 wc_hp32_flush:2/1/0/1 wc_hp32_miss:7/3/0/3 wc_hp32_reset:0/1/0/0 wc_hp32_slot:9/1/0/9 wc_l2_flush:2/0/0/1 wc_l3_flush:2/0/0/1 wc_lc_compact_copy:0/1/0/0 wc_lc_flush:2/0/0/1 wc_lc_load_lru:24/0/0/17 wc_lv4_miss:11/1/0/3 wc_lv4_slot:5/0/0/5 wc_lw_flush:2/0/0/1 wc_lw_wb_flush:4/2/0/2 wc_lw_wb_reset:0/1/0/0 wc_rd_act:0/0/0/1 wc_rd_g_assign:2/0/0/3 wc_rd_g_heap:0/0/0/1 wc_rd_g_rkind:5/2/0/4 wc_rd_g_trail:4/0/0/5 wc_rd_g_vg_head:4/0/0/3 wc_rd_hp32:2/0/0/3 wc_rd_hpo4:0/0/0/1 wc_rd_lwb:0/0/0/1 wc_rd_lwh:0/0/0/1 wc_rd_lwn:0/0/0/1 wc_rd_rlo:0/0/0/1 wc_tr0_load:3/2/0/2 wc_tr1_load:3/2/0/2 wc_vg4_miss:9/1/0/2 wc_wr_g_assign:2/0/0/2 wc_wr_g_rkind:2/0/0/1 wc_wr_g_trail:4/0/0/3 wc_wr_g_vg_head:1/0/0/1 wc_wr_hp32:2/0/0/2

### 2.2 Copy-In / Copy-Out Call-Frame Lowering (`cf_mux_sel_1b`, `cf_cs_decode_eq8`)
For every non-inlined function `f` (`K_f <= 255` post-inlining, 8-bit `cs_id`), `cf_1b = (K_f-1)*(W_a+8) + K_f*(W_r+W_out+1)` (`W_r+1` for `K_f=1`), `eq8 = K_f` (`0` for `K_f=1`). Shared-guard groups (including mutually-exclusive `grp_wc_flush_lc`) take `(max u1b, max eq8)` times their joint bound since `sum(n_f)` cannot exceed it. Four non-inlined `void(void)` helpers (`l1_all_reset`, `l1_ro_reset`, `b3_init_global_caps`, `b3_commit_trial_caps`) are included explicitly (`u1b=1, eq8=0`). Stack bounds use `objdump -dr` + `.su` DAG DFS (`+64 B` margin, `0` cycles, `0` indirect calls/jumps). Transitive pointer audit passed across all `470` AppA functions. `independent_uniform_random256()` has `1` static call site executed `<= T` times (zero oracle gate cap in `collision-gates-v2/v3`, conservatively billed `257*T` in `cf_mux_sel_1b`). Totals: `cf_mux_sel_1b=56254184493704574451665`, `cf_cs_decode_eq8=707591923080302717499` (`rng_1b=23408899998`).
|fn|Kf|Wa|Wr|Wout|u1b|u8|mult|tot1b|basis|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
|add_bin_clause|3|32|32|0|179|3|584767073880|104673306224520|(add_bin+1)T|
|add_learnt|1|64|32|0|33|0|728682076340856|24046508519248248|(4C+4)T|
|analyze_conflict|1|64|32|64|33|0|728682076340856|24046508519248248|(4C+4)T|
|b_and2|6|32|16|0|302|6|13662782100000|4126160194200000|150000T|
|b_emit_gate|7|88|0|0|583|7|1492340146176|870034305220608|16384T|
|b_fa|4|80|0|32|396|4|13662782100000|5410461711600000|150000T|
|b_new_var|6|0|16|0|142|6|27325564200000|3880230116400000|300000T|
|b_xor2|36|32|16|0|2012|36|13662782100000|27489517585200000|150000T|
|backtrack_to|8|32|0|0|288|8|728682076340856|209860437986166528|(4C+4)T|
|bcp_propagate|3|0|32|0|115|3|820054937446668|94306317806366820|(cdcl_iter+4)T|
|blake3_r3_compress|7|1152|0|256|8759|7|395120095978464245|3460856920675368321955|B0+6T+3|
|build_kpin_instance|1|256|0|0|1|0|91085214|91085214|1T|
|bump_var|15|32|0|0|575|15|134103798803425374|77109684311969590050|(aux+1)T|
|bve_reconstruct_model|1|0|0|0|1|0|91085214|91085214|T|
|c_mod_diff|1|96|0|0|1|0|5829453696|5829453696|64T|
|c_mod_diff_known_xor|6|96|0|0|526|6|5829453696|3066292644096|64T|
|cdcl_solve|1|32|32|0|33|0|91085214|3005812062|T|
|dec_b0_budget|1|0|32|0|33|0|395120095431952958|13038963149254447614|B0_CAP|
|dec_trials_budget|1|0|0|0|1|0|91085214|91085214|T|
|decide_phase|1|32|8|0|9|0|820054664191026|7380491977719234|(cdcl_iter+1)T|
|dual_add_diff|6|288|0|0|1486|6|2914726848|4331284096128|32T|
|dual_xor_ror|4|256|0|0|796|4|2914726848|2320122571008|32T|
|enqueue_lit_sub|46|80|0|0|4006|46|118300550061999690|473912003548370758140|(eqs+1)T|
|eval_a2_prop|2|32|32|0|106|2|31701628428801606|3360372613452970236|(ga+1)T|
|eval_fa_prop|2|32|32|0|106|2|216362197749409866|22934392961437445796|(gf+1)T|
|eval_x2_prop|2|32|32|0|106|2|214254092318240172|22710933785733458232|(gx+1)T|
|eval_x4lm_prop|2|32|32|0|106|2|25029039257553408|2653078161300661248|(g4+1)T|
|extract_word_from_table|2|64|0|32|138|2|2186045136|301674228768|24T|
|finalize_gates_and_csr|1|0|0|0|1|0|91085214|91085214|1T|
|force_step_eq|8|96|0|0|736|8|2914726848|2145238960128|32T|
|force_step_xor|6|128|0|0|686|6|2914726848|1999502617728|32T|
|g_dual|9|448|0|0|3657|9|1457363424|5329578041568|16T|
|g_single|1|224|0|0|1|0|4372090272|4372090272|48T|
|g_single_sync|6|192|0|0|1006|6|1457363424|1466107604544|16T|
|g_single_sync_partial|2|224|0|0|234|2|1457363424|341023041216|16T|
|gate_subclause|3|128|32|64|563|3|237151058983349280|133516046207625644640|(rsub+1)T|
|gw_initial_propagate|1|0|32|0|33|0|91085214|3005812062|1T|
|heap32_rescale_all|2|0|0|0|10|2|728682076340856|7286820763408560|(4C+4)T|
|heap_insert|2|32|0|0|42|2|134103798803425374|5632359549743865708|(aux+1)T|
|heap_sift_down_va|3|96|0|0|211|3|96066556599851838|20270043442568737818|(w3r+w3w+1)T|
|heap_sift_up_va|2|64|0|0|74|2|13098373391215926|969279630949978524|(hs+1)T|
|i_log2_u32|6|32|32|0|398|6|728682076340856|290015466383660688|(4C+4)T|
|i_sqrt_u32|1|32|32|0|33|0|728682076340856|24046508519248248|(4C+4)T|
|init_verify_budget|1|0|0|0|1|0|1|1|1|
|l1_act4_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_all_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_hp32_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_hpo4_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_lc5p_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_lv4_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_lwb_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_lwh_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_lwn_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_rlo_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_vn4_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_vp4_flush|1|0|0|0|1|0|91085214|91085214|T|
|l1_vs4_flush|1|0|0|0|1|0|91085214|91085214|T|
|lc_all_flush|4|0|0|0|28|4|728682076340856|20403098137543968|(4C+4)T|
|lit_redundant|1|16|32|0|33|0|134103798803425374|4425425360513037342|(aux+1)T|
|mul_u32|7|64|32|0|663|7|728682076340856|483116216613987528|(4C+4)T|
|peek_top_act|1|0|32|0|33|0|728682076340856|24046508519248248|(4C+4)T|
|permute_vec16|6|64|0|0|366|6|728681712|266697506592|8T|
|phase0_find_b0|1|1024|32|768|33|0|395120095431952958|13038963149254447614|B0_CAP|
|pick_branch_var|1|0|32|0|33|0|820054664191026|27061803918303858|(cdcl_iter+1)T|
|pick_branch_var_heap|1|0|32|0|33|0|820054664191026|27061803918303858|(cdcl_iter+1)T|
|pick_branch_var_vmtf|2|0|32|0|74|2|820054664191026|60684045150135924|(cdcl_iter+1)T|
|rebuild_irred_watches|2|0|0|0|10|2|91085214|910852140|1T|
|rebuild_order_structures|1|0|0|0|1|0|91085214|91085214|1T|
|recompute_lbd|1|64|32|0|33|0|134103798803425374|4425425360513037342|(aux+1)T|
|reduce_learnts|2|0|0|0|10|2|728682076340856|7286820763408560|(4C+4)T|
|run_blake3_r3_kpin_attack|1|0|32|0|33|0|1|33|1|
|shrink_learnt|1|32|32|0|33|0|728682076340856|24046508519248248|(4C+4)T|
|snapshot_target_and_best|1|0|0|0|1|0|820054664191026|820054664191026|(cdcl_iter+1)T|
|solve_kpin_one|1|1600|32|1280|33|0|91085214|3005812062|1T|
|solver_clear_mutable|1|0|0|0|1|0|91085214|91085214|1T|
|trials_remaining|1|0|32|0|33|0|91085214|3005812062|T|
|uf_eq|107|32|0|0|4347|107|54651128400000|237568455154800000|600000T|
|uf_find|43|16|16|0|1739|43|125262116911866|217830821309734974|(600k+uf)T|
|v10_simplify_and_bve_bound|1|32|0|0|1|0|91085214|91085214|T|
|v_add|12|96|0|0|1156|12|11658907392|13477696945152|128T|
|v_add_c|2|128|0|0|138|2|5829453696|804464610048|64T|
|v_add_const|2|96|0|0|106|2|5829453696|617922091776|64T|
|v_new|1|32|0|0|1|0|1492340146176|1492340146176|16384T|
|v_zero|5|32|0|0|165|5|1492340146176|246236124119040|16384T|
|vmtf_bump_analyzed|1|0|0|0|1|0|728682076340856|728682076340856|(4C+4)T|
|vmtf_rescale|3|0|0|0|19|3|25790414003244|490017866061636|(w2w/49116+1)T|
|vmtf_sift_down_cached|2|64|0|0|74|2|29655504299713776|2194507318178819424|2*(vms+2048)T|
|wb4_act4_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wb4_hpo4_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wb4_lwb_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wb4_lwh_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wb4_lwn_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wb4_rlo_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wb4_vn4_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wb4_vp4_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wb4_vs4_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wc_c3_flush|13|0|0|0|109|13|335266101187547112|36544005029442635208|c_ab11_flush|
|wc_c3w_flush|7|0|0|0|55|7|3728788304039933376|205083356722196335680|c_ab7_flush|
|wc_c4_flush|13|0|0|0|109|13|335266101187547112|36544005029442635208|c_ab11_flush|
|wc_c4w_flush|6|0|0|0|46|6|3728788304039933376|171524261985836935296|c_ab7_flush|
|wc_c5o_flush|18|0|0|0|154|18|335266101187547112|51630979582882255248|c_ab11_flush|
|wc_c5w_flush|5|0|0|0|37|5|455282314214493216|16845445625936248992|c_ab10_flush|
|wc_core_flush|2|0|0|0|10|2|728682440681712|7286824406817120|(4C+4)T|
|wc_hp32_flush|1|0|0|0|1|0|728682440681712|728682440681712|(4C+4)T|
|wc_lc_compact_copy|1|96|0|0|1|0|334901759876121042|334901759876121042|(r11+1)T|
|wc_lc_load_lru|33|32|32|0|2369|33|721379287519666314|1708947532134089497866|(lc_pool_ops+1)T|
|wc_lv4_miss|1|32|32|0|33|0|649235035367996682|21424756167143890506|(r3+1)T|
|wc_lv4_slot|55|32|32|0|3975|55|8554750213832055288|34005132099982419769800|(w2r+w2w+1)T|
|wc_lw_wb_flush|3|0|0|0|19|3|728682440681712|13844966372952528|(4C+4)T|
|wc_tr0_load|11|32|0|0|411|11|454917972903067146|186971286863160597006|(r10+1)T|
|wc_tr1_load|12|32|0|0|452|12|454917972903067146|205622923752186349992|(r10+1)T|
|grp_l1_4w_rw|4|288|0|0|1916|4|2768082627483322314|5303646314258045553624|(r6//2+1)T|
|grp_l1_2w256_rw|3|288|0|0|1363|3|1549298020463565174|2111693201891839332162|(r4+1)T|
|grp_l1_2w128_rw|3|288|0|0|595|3|649235035367996682|386294846043958025790|(r3+1)T|
|grp_wb4_ab6_miss|23|32|32|0|1639|23|2768082627483322314|4536887426445165272646|(r6//2+1)T|
|grp_wb4_ab4_miss|27|32|32|0|1931|27|1549298020463565174|2991694477515144350994|(r4+1)T|
|grp_wc_flush_lc|2|0|0|0|10|2|722836653129711450|7228366531297114500|(min(lp,r6//2)+1+4*(2C+6))T|
|l1_all_reset|1|0|0|0|1|0|91085214|91085214|T|
|l1_ro_reset|1|0|0|0|1|0|91085214|91085214|T|
|b3_init_global_caps|1|0|0|0|1|0|1|1|1|
|b3_commit_trial_caps|1|0|0|0|1|0|91085214|91085214|T|

### 2.3 Automatic & Parameter Array Lowering (`local_arr_*`)
`blake3_r3_compress` and `b3_g_s` are 100% scalarized (`0` dynamic local-array indices), and all `57` `g_l1_*` arrays are global 32B-aligned banks (`ab=3,4,6,7,9`) billed directly in `mem_{rd,wr}_ab*`. Covers `build_kpin_instance`, `solve_kpin_one`, `run_blake3_r3_kpin_attack`, `ps[5]`, `g_mp/mr_dirty[12]`, `_cb[64]/[32]/[12]`, `cb[4]`, `41` `g_wc_*` metadata arrays, `l1_*` `_ev[8]`, `pp_run_one`, `preproc_mine_b0`, and Appendix B's sole non-`ab` global array `g_pp_caps[49]` (`uint64_t` = `2 x 32b` halves, `npc=98`, `1,200` calls across `pp_set_init_caps`/`pp_load_caps_from_oc` + conservative `rd`) (`cmp32=73202325815539142568`, `eq32=181604205587224256472`, `and1=181604205587224256472`, `sel32=447684010022744626608`): total **`63750624846708229389576` g** (`on=63711500840473210700712`, `sa=32852373869432374752`, `sb=6271632364013505648`, `pp=1572808464`).
|fn|arr|L|m|npc|on|sa|sb|pp|
|---|---|---:|---|---:|---:|---:|---:|---:|
|build_kpin_instance|cv1/init8[8]|8|rd|16|91085214|1056|144|0|
|solve_kpin_one|out_cv/m1a/m1b|16|wr|40|91085214|1056|144|0|
|solve_kpin_one|out_cv/m1a/m1b/h|16|rd|80|91085214|1056|144|0|
|run_blake3_r3_kpin|cv1/cv_got/m1/pm|16|rd|88|91085214|0|0|0|
|run_blake3_r3_kpin|cv1_masked/pm|16|wr|19|91085214|0|0|0|
|finalize_gates_and_csr|ps[5]|5|wr|71680|91085214|1056|144|0|
|finalize_gates_and_csr|ps[5]|5|rd|71680|91085214|1056|144|0|
|analyze_conflict|g_mp/mr_dirty[12]|12|wr|768|182170519085214|2112001056|288000144|0|
|analyze_conflict|g_mp/mr_dirty[12]|12|rd|24|182170519085214|2112001056|288000144|0|
|lit_redundant/shrink|_cb[64]|64|wr|1|422754848941030650|211200000001056|40320000000144|0|
|lit_redundant/shrink|_cb[64]|64|rd|1|422754848941030650|211200000001056|40320000000144|0|
|analyze_conflict|_cb[32]|32|wr|1|422754848941030650|211200000001056|40320000000144|0|
|analyze_conflict|_cb[32]|32|rd|3|422754848941030650|211200000001056|40320000000144|0|
|analyze_conflict|_cb[12]|12|wr|1|422754848941030650|211200000001056|40320000000144|0|
|analyze_conflict|_cb[12]|12|rd|1|459060695850410478|422400000001056|80640000000144|0|
|reduce_learnts|cb[4]|4|wr|4|454917972903067146|211200000001056|40320000000144|0|
|reduce_learnts|cb[4]|4|rd|1|10374422105079983016|1267200000001056|241920000000144|0|
|g_wc_ab2_meta(38 arr)|tag/age/dirty[4]|4|rd|3|8554750213832055288|422400000001056|80640000000144|0|
|g_wc_ab2_meta(38 arr)|tag/age/dirty[4]|4|wr|2|9821471768294721480|633600000002112|120960000000288|0|
|g_wc_hp32_meta(3 arr)|tag/age/dirty[8]|8|rd|3|96066556599851838|422400000001056|80640000000144|0|
|g_wc_hp32_meta(3 arr)|tag/age/dirty[8]|8|wr|2|126306019227830508|633600000002112|120960000000288|0|
|l1_*_evict_buf|_ev[8]|8|wr|8|722915643866826102|1056000000016896|201600000002304|0|
|l1_*_evict_buf|_ev[8]|8|rd|8|722915643866826102|1056000000016896|201600000002304|0|
|pp_run_one|cm/pm[16]|16|wr|19|0|0|0|1200|
|preproc_mine_b0|b0/cv[16]|16|rd|24|0|0|0|176|
|pp_init/load_caps|g_pp_caps[49]|49|wr|98|0|0|0|1200|
|pp_caps(const-idx)|g_pp_caps[49]|49|rd|98|0|0|0|1200|

## 3. Category Table (`caps-v7`, `direct_gate_components: []`)
[CITE:target_compressions] Worst-case `blake3_r3_compress`: online `B0+3T+3 = 395120095705208603`, `StA+spec (AppA) = 2112`, `StB (AppA) = 288`, `AppB (2^42+1200) = 4398046512304` -> `395124493751723307`.
|Category|Online|32+1024xStA|144xStB|AppB|Total|Cap|Gates|
|---|---:|---:|---:|---:|---:|---:|---:|
|`mem_rd_ab2_w256`|`13042781971023909060`|`1689600000000000`|`322560000000000`|`0`|`13044794131023909060`|`2304`|`30055205677879086474240`|
|`mem_wr_ab2_w256`|`13042781971023909060`|`1689600000000000`|`322560000000000`|`0`|`13044794131023909060`|`3078`|`40151876335291592086680`|
|`mem_rd_ab3_w256`|`2908212762221257326`|`1056000000000000`|`201600000000000`|`0`|`2909470362221257326`|`5376`|`15641312667301479384576`|
|`mem_wr_ab3_w256`|`2258977726944345858`|`844800000000000`|`161280000000000`|`0`|`2259983806944345858`|`6158`|`13916980283163281793564`|
|`mem_rd_ab4_w256`|`2125045316812139304`|`422400000000000`|`80640000000000`|`0`|`2125548356812139304`|`11520`|`24486317070475844782080`|
|`mem_wr_ab4_w256`|`575747296439659344`|`211200000000000`|`40320000000000`|`0`|`575998816439659344`|`12318`|`7095153420903723799392`|
|`mem_rd_ab6_w256`|`7418044426795706154`|`422400000000000`|`80640000000000`|`0`|`7418547466795706154`|`48384`|`358939000633443446555136`|
|`mem_wr_ab6_w256`|`1881879172011231954`|`211200000000000`|`40320000000000`|`0`|`1882130692011231954`|`49278`|`92747636240929488229212`|
|`mem_rd_ab7_w256`|`5612884453361498874`|`422400000000000`|`80640000000000`|`0`|`5613387493361498874`|`97536`|`547507362552507154174464`|
|`mem_wr_ab7_w256`|`1884460490724076782`|`211200000000000`|`40320000000000`|`0`|`1884712010724076782`|`98558`|`185753446352943559480356`|
|`mem_rd_ab8_w256`|`308848302067474224`|`422400000000000`|`80640000000000`|`0`|`309351342067474224`|`195840`|`60583366830494152028160`|
|`mem_wr_ab8_w256`|`96200511069820938`|`211200000000000`|`40320000000000`|`0`|`96452031069820938`|`197118`|`19012431460420963656684`|
|`mem_rd_ab9_w256`|`1620687487702606686`|`422400000000000`|`80640000000000`|`0`|`1621190527702606686`|`392448`|`636232980215832588707328`|
|`mem_wr_ab9_w256`|`498386150770473174`|`211200000000000`|`40320000000000`|`0`|`498637670770473174`|`394238`|`196581918049209803171412`|
|`mem_rd_ab10_w256`|`577523018444331366`|`422400000000000`|`80640000000000`|`0`|`578026058444331366`|`785664`|`454134265181607158337024`|
|`mem_wr_ab10_w256`|`122605045632349434`|`211200000000000`|`40320000000000`|`0`|`122856565632349434`|`788478`|`96869699156663617021452`|
|`mem_rd_ab11_w256`|`361608502426771578`|`422400000000000`|`80640000000000`|`0`|`362111542426771578`|`1572096`|`569274107402957890687488`|
|`mem_wr_ab11_w256`|`26706742641735750`|`211200000000000`|`40320000000000`|`0`|`26958262641735750`|`1576958`|`42512047938986324848500`|
|`mem_rd_ab12_w256`|`225400984309571466`|`422400000000000`|`80640000000000`|`0`|`225904024309571466`|`3144960`|`710459120292629877711360`|
|`mem_wr_ab12_w256`|`73994155503071892`|`211200000000000`|`40320000000000`|`0`|`74245675503071892`|`3153918`|`234164772391297495472856`|
|`mem_rd_ab13_w256`|`33412020656754696`|`422400000000000`|`80640000000000`|`0`|`33915060656754696`|`6290688`|`213349065092718885070848`|
|`mem_wr_ab13_w256`|`1223547861832428`|`211200000000000`|`40320000000000`|`0`|`1475067861832428`|`6307838`|`9304489111445338970664`|
|`pp_mem_rd_ab6_w256`|`0`|`0`|`0`|`13692`|`13692`|`48384`|`662473728`|
|`pp_mem_wr_ab6_w256`|`0`|`0`|`0`|`1868`|`1868`|`49278`|`92051304`|
|`pp_mem_rd_ab8_w256`|`0`|`0`|`0`|`11008`|`11008`|`195840`|`2155806720`|
|`pp_mem_wr_ab8_w256`|`0`|`0`|`0`|`1408`|`1408`|`197118`|`277542144`|
|`pp_mem_rd_ab9_w256`|`0`|`0`|`0`|`2817`|`2817`|`392448`|`1105526016`|
|`pp_mem_wr_ab9_w256`|`0`|`0`|`0`|`2816`|`2816`|`394238`|`1110174208`|
|`int1_and`|`172518165908239088192`|`114328956219042048`|`21816872446234320`|`13194139533312`|`172654324931043897872`|`1`|`172654324931043897872`|
|`int1_equal`|`4100466148353168`|`1056000002240832`|`201600000305568`|`0`|`5358066150899568`|`1`|`5358066150899568`|
|`int1_or`|`437379467300054106102`|`289443010267566144`|`55246141400122656`|`0`|`437724156451721794902`|`1`|`437724156451721794902`|
|`int1_select`|`5866807053748267374`|`10137646634145888`|`1935366359201712`|`0`|`5878880066741614974`|`3`|`17636640200224844922`|
|`int8_and`|`4477293694170`|`51907680`|`7078320`|`0`|`4477352680170`|`8`|`35818821441360`|
|`int8_equal`|`91117663956674950122`|`102910695161901792`|`19643516612986608`|`0`|`91240218168449838522`|`15`|`1368603272526747577830`|
|`int8_not_equal`|`343796662215250090374`|`196497980976620928`|`37503019224084672`|`0`|`344030663215450795974`|`15`|`5160459948231761939610`|
|`int8_select`|`12981731870429704800`|`12672000000126720`|`2419200000017280`|`0`|`12996823070429848800`|`24`|`311923753690316371200`|
|`int16_add`|`1211958647472153174`|`1267200075713088`|`241920010324512`|`0`|`1213467767558190774`|`74`|`89796614799306117276`|
|`int16_and`|`37768458566860181160`|`24076805082560736`|`4596480693076464`|`0`|`37797131852635818360`|`16`|`604754109642173093760`|
|`int16_equal`|`38465489619895429674`|`25766405046750720`|`4919040688193280`|`0`|`38496175065630373674`|`31`|`1193381427034541583894`|
|`int16_not_equal`|`5478373822631912928`|`7392004328799552`|`1411200590290848`|`0`|`5487177027551003328`|`31`|`170102487854081103168`|
|`int16_or`|`18244181487125736978`|`1689600144922272`|`322560019762128`|`0`|`18246193647290421378`|`16`|`291939098356646742048`|
|`int16_select`|`33822565366619596314`|`10560016699415040`|`2016002277192960`|`0`|`33835141385596204314`|`48`|`1624086786508617807072`|
|`int16_unsigned_compare`|`6249718276374378432`|`12517030037263488`|`2386547732354112`|`0`|`6264621854143996032`|`61`|`382141933102783757952`|
|`int16_xor`|`19486884819491277408`|`11827225328889696`|`2257923453939504`|`0`|`19500969968274106608`|`16`|`312015519492385705728`|
|`int32_add`|`3127970079916936171136`|`2160130332452563680`|`412337947152622320`|`650910884070272`|`3130543199107425427408`|`154`|`482103652662543515820832`|
|`int32_and`|`3107615205730926680538`|`1623520940879469984`|`309862819210836816`|`4222124651919613`|`3109552811615668906951`|`32`|`99505689971701405022432`|
|`int32_equal`|`1489088576052251599224`|`1091108476344069216`|`208230719501463984`|`17592186122033`|`1490387932840283254457`|`63`|`93894439768937845030791`|
|`int32_not_equal`|`2795259920114934731065`|`1426289699491899264`|`272225250165260304`|`4226522698325168`|`2796962661587290215801`|`63`|`176208647679999283595463`|
|`int32_or`|`216960954268861668908`|`74741811400373568`|`14264385190960032`|`422212465181184`|`217050382677918183692`|`32`|`6945612245693381878144`|
|`int32_select`|`2199272724113371128618`|`1084028879240864832`|`206890920131028336`|`9216`|`2200563643912743031002`|`96`|`211254109815623330976192`|
|`int32_subtract`|`203558474597425618758`|`69518274954285696`|`13258325001040272`|`422212465182208`|`203641673409846126934`|`154`|`31360817705116303547836`|
|`int32_unsigned_compare`|`2083738646087967105956`|`1575257323606593792`|`300700937324538144`|`4398046680820`|`2085614608746944918712`|`125`|`260701826093368114839000`|
|`int32_xor`|`60342408171427346412`|`48153604265966496`|`9192960581722704`|`457396837279686`|`60400212133112315298`|`32`|`1932806788259594089536`|
|`int64_add`|`4920328531657466`|`1267200000040128`|`241920000005472`|`3234`|`6429448531706300`|`314`|`2018846838955778200`|
|`int64_and`|`0`|`0`|`0`|`6272`|`6272`|`64`|`401408`|
|`int64_equal`|`290743315274310732306`|`185978095107846624`|`35498249332888176`|`3136`|`290964791618751470242`|`127`|`36952528535581436720734`|
|`int64_not_equal`|`4328371796792038314`|`50181148143456`|`6842883837744`|`6272`|`4328428820824025786`|`127`|`549710460244651274822`|
|`int64_or`|`0`|`0`|`0`|`7296`|`7296`|`64`|`466944`|
|`int64_select`|`7`|`7392`|`1008`|`3136`|`11543`|`192`|`2216256`|
|`int64_subtract`|`301422884004859740007`|`186036927016137120`|`35506271865836880`|`8796093026912`|`301644435999834740919`|`314`|`94716352903948108648566`|
|`int64_unsigned_compare`|`8002129656066480722`|`1698250760178720`|`323739649115280`|`8796093027936`|`8004160442568802658`|`253`|`2025052591969907072474`|
|`subword_rd_bounds_cmp`|`13771486435199514120`|`2112000000000000`|`403200000000000`|`21425`|`13774001635199535545`|`125`|`1721750204399941943125`|
|`subword_rd_mux_1b`|`3525500527411075614720`|`540672000000000000`|`103219200000000000`|`5484800`|`3526144418611081099520`|`3`|`10578433255833243298560`|
|`subword_rmw_bounds_cmp`|`5439653792365754148`|`2112000000000000`|`403200000000000`|`6092`|`5442168992365760240`|`125`|`680271124045720030000`|
|`subword_rmw_lane_eq`|`174068921355704132736`|`67584000000000000`|`12902400000000000`|`194944`|`174149407755704327680`|`15`|`2612241116335564915200`|
|`subword_rmw_lane_en`|`174068921355704132736`|`67584000000000000`|`12902400000000000`|`194944`|`174149407755704327680`|`1`|`174149407755704327680`|
|`subword_rmw_mux_1b`|`1392551370845633061888`|`540672000000000000`|`103219200000000000`|`1559552`|`1393195262045634621440`|`3`|`4179585786136903864320`|
|`offline_preprocessing_diff_search`|`0`|`0`|`0`|`22799473113563136`|`22799473113563136`|`154`|`3511118859488722944`|
|`dc_branch_sel_1b`|`4269904751380906009660`|`3082769610939171648`|`588419914453524720`|`4244114884619701`|`4273580185021183325729`|`3`|`12820740555063549977187`|
|`dc_state_phi_sel32`|`3495570398409897623430`|`2465504708174364384`|`470580227478322416`|`4248512930921014`|`3498510731858481231244`|`96`|`335857030258414198199424`|
|`cf_mux_sel_1b`|`56246981304380498678676`|`5470205882755834176`|`1044310930286729616`|`688672511033209197`|`56254184493704574451665`|`3`|`168762553481113723354995`|
|`cf_cs_decode_eq8`|`707481093827012467133`|`87120700260046464`|`16632096193646640`|`7076456836557262`|`707591923080302717499`|`15`|`10613878846204540762485`|
|`local_arr_cmp32`|`73171386954565395144`|`25979272856666976`|`4959588116818224`|`262224`|`73202325815539142568`|`125`|`9150290726942392821000`|
|`local_arr_eq32`|`181474399148374786872`|`108998664582141312`|`20807774261201088`|`6127200`|`181604205587224256472`|`63`|`11441064951995128157736`|
|`local_arr_and1`|`181474399148374786872`|`108998664582141312`|`20807774261201088`|`6127200`|`181604205587224256472`|`1`|`181604205587224256472`|
|`local_arr_sel32`|`447403290892255728624`|`235719273219707904`|`44999857257232896`|`11957184`|`447684010022744626608`|`96`|`42977664962183484154368`|

### 3.1 Appendix B Preprocessing Accounting (`caps-v7`, `direct_gate_components: []`)
- **Subtotal:** **`10992080315840172280592` g** (`log2(pre/D_3) = 58.909`, rounded up to `preprocessing_log2 = 59`: `diff_alu=3511118859488722944`, `g_pp_mem=5403574120`, `StA_mem=7973125670400000000000`, `StB_mem=1522142173440000000000`, `pp_sw=5779929600027691785`, `pp_int=1131827098543794230071`, `3*pp_dc=11026300920831948207`, `96*pp_phi32=282272011064026350144`, `3*pp_cf=21609567972227318967`, `15*pp_cf_eq8=1662438799353755490`, `pp_loc=39124006235018688864`).
- **Exact `offline_preprocessing_diff_search` (`preproc_diff_scan` + `5 x pp_compat`) per-iter AST ops (`81` ops/iter x `2^48`):** `i1.and=13`, `i32._dc=4`, `i32.add=3`, `i32.and=15`, `i32.equal=10`, `i32.not_equal=10`, `i32.subtract=2`, `i32.unsigned_compare=4`, `i32.xor=20` (all priced conservatively at `int32.add=154 g`).
- **Exact Appendix B `g_pp_*` memory call enumeration (`N_SPEC=1024`, `N_STAGE_A=32`, `N_STAGE_B=144`, `n_runs_pp=1200`, `n_hits_b0=176`):** `rd_dh=3076`, `wr_dh=192`, `rd_mx=1617`, `wr_mx=1617`, `rd_oc=7131`, `wr_oc=59` => `ab6`: `rd_incl_rmw=13692`, `wr=1868`; `ab8` (`g_pp_cv`): `rd_incl_rmw=11008`, `wr=1408`; `ab9` (`g_pp_b0`): `rd_incl_rmw=2817`, `wr=2816`. Sole non-`ab` global array `g_pp_caps[49]` (`uint64_t`, `pp_set_init_caps`/`pp_load_caps_from_oc`, `1,200` runs) is fully charged by selector/update circuits in Sec 2.3 (`local_arr_*`, `npc=98` 32b halves for both `wr` and conservative `rd`).
- **Non-circular cap flow:** `preproc_diff_scan` -> `g_pp_dh`/`g_pp_oc[54..56]`; `preproc_mine_b0` (`2^42`) -> `g_pp_b0`/`g_pp_cv` (`256` slots); `preproc_spec_and_tune_search` (`1024` configs at `PP_INIT_CAP`) -> `g_pp_oc[50..56]`; `preproc_stage_a_calib_and_select_caps` (`32` runs at `PP_INIT_CAP`) -> `g_pp_oc[0..48] = ceil(1.40*max)`; `preproc_stage_b_holdout` (`144` fresh disjoint runs) loads `g_pp_oc[0..48]` and `[50..56]` live (bounded unconditionally at `ceil(1.40*PP_INIT_CAP)=280000000000`).

### Machine-Checkable Category Citations
[CITE:mem_rd_ab2_w256] 13042781971023909060+1689600000000000+322560000000000=13044794131023909060
[CITE:mem_wr_ab2_w256] 13042781971023909060+1689600000000000+322560000000000=13044794131023909060
[CITE:mem_rd_ab3_w256] 2908212762221257326+1056000000000000+201600000000000=2909470362221257326
[CITE:mem_wr_ab3_w256] 2258977726944345858+844800000000000+161280000000000=2259983806944345858
[CITE:mem_rd_ab4_w256] 2125045316812139304+422400000000000+80640000000000=2125548356812139304
[CITE:mem_wr_ab4_w256] 575747296439659344+211200000000000+40320000000000=575998816439659344
[CITE:mem_rd_ab6_w256] 7418044426795706154+422400000000000+80640000000000=7418547466795706154
[CITE:mem_wr_ab6_w256] 1881879172011231954+211200000000000+40320000000000=1882130692011231954
[CITE:mem_rd_ab7_w256] 5612884453361498874+422400000000000+80640000000000=5613387493361498874
[CITE:mem_wr_ab7_w256] 1884460490724076782+211200000000000+40320000000000=1884712010724076782
[CITE:mem_rd_ab8_w256] 308848302067474224+422400000000000+80640000000000=309351342067474224
[CITE:mem_wr_ab8_w256] 96200511069820938+211200000000000+40320000000000=96452031069820938
[CITE:mem_rd_ab9_w256] 1620687487702606686+422400000000000+80640000000000=1621190527702606686
[CITE:mem_wr_ab9_w256] 498386150770473174+211200000000000+40320000000000=498637670770473174
[CITE:mem_rd_ab10_w256] 577523018444331366+422400000000000+80640000000000=578026058444331366
[CITE:mem_wr_ab10_w256] 122605045632349434+211200000000000+40320000000000=122856565632349434
[CITE:mem_rd_ab11_w256] 361608502426771578+422400000000000+80640000000000=362111542426771578
[CITE:mem_wr_ab11_w256] 26706742641735750+211200000000000+40320000000000=26958262641735750
[CITE:mem_rd_ab12_w256] 225400984309571466+422400000000000+80640000000000=225904024309571466
[CITE:mem_wr_ab12_w256] 73994155503071892+211200000000000+40320000000000=74245675503071892
[CITE:mem_rd_ab13_w256] 33412020656754696+422400000000000+80640000000000=33915060656754696
[CITE:mem_wr_ab13_w256] 1223547861832428+211200000000000+40320000000000=1475067861832428
[CITE:pp_mem_rd_ab6_w256] AppB=13692
[CITE:pp_mem_wr_ab6_w256] AppB=1868
[CITE:pp_mem_rd_ab8_w256] AppB=11008
[CITE:pp_mem_wr_ab8_w256] AppB=1408
[CITE:pp_mem_rd_ab9_w256] AppB=2817
[CITE:pp_mem_wr_ab9_w256] AppB=2816
[CITE:int1_and] 172518165908239088192+114328956219042048+21816872446234320+13194139533312=172654324931043897872 cap=1
[CITE:int1_equal] 4100466148353168+1056000002240832+201600000305568+0=5358066150899568 cap=1
[CITE:int1_or] 437379467300054106102+289443010267566144+55246141400122656+0=437724156451721794902 cap=1
[CITE:int1_select] 5866807053748267374+10137646634145888+1935366359201712+0=5878880066741614974 cap=3
[CITE:int8_and] 4477293694170+51907680+7078320+0=4477352680170 cap=8
[CITE:int8_equal] 91117663956674950122+102910695161901792+19643516612986608+0=91240218168449838522 cap=15
[CITE:int8_not_equal] 343796662215250090374+196497980976620928+37503019224084672+0=344030663215450795974 cap=15
[CITE:int8_select] 12981731870429704800+12672000000126720+2419200000017280+0=12996823070429848800 cap=24
[CITE:int16_add] 1211958647472153174+1267200075713088+241920010324512+0=1213467767558190774 cap=74
[CITE:int16_and] 37768458566860181160+24076805082560736+4596480693076464+0=37797131852635818360 cap=16
[CITE:int16_equal] 38465489619895429674+25766405046750720+4919040688193280+0=38496175065630373674 cap=31
[CITE:int16_not_equal] 5478373822631912928+7392004328799552+1411200590290848+0=5487177027551003328 cap=31
[CITE:int16_or] 18244181487125736978+1689600144922272+322560019762128+0=18246193647290421378 cap=16
[CITE:int16_select] 33822565366619596314+10560016699415040+2016002277192960+0=33835141385596204314 cap=48
[CITE:int16_unsigned_compare] 6249718276374378432+12517030037263488+2386547732354112+0=6264621854143996032 cap=61
[CITE:int16_xor] 19486884819491277408+11827225328889696+2257923453939504+0=19500969968274106608 cap=16
[CITE:int32_add] 3127970079916936171136+2160130332452563680+412337947152622320+650910884070272=3130543199107425427408 cap=154
[CITE:int32_and] 3107615205730926680538+1623520940879469984+309862819210836816+4222124651919613=3109552811615668906951 cap=32
[CITE:int32_equal] 1489088576052251599224+1091108476344069216+208230719501463984+17592186122033=1490387932840283254457 cap=63
[CITE:int32_not_equal] 2795259920114934731065+1426289699491899264+272225250165260304+4226522698325168=2796962661587290215801 cap=63
[CITE:int32_or] 216960954268861668908+74741811400373568+14264385190960032+422212465181184=217050382677918183692 cap=32
[CITE:int32_select] 2199272724113371128618+1084028879240864832+206890920131028336+9216=2200563643912743031002 cap=96
[CITE:int32_subtract] 203558474597425618758+69518274954285696+13258325001040272+422212465182208=203641673409846126934 cap=154
[CITE:int32_unsigned_compare] 2083738646087967105956+1575257323606593792+300700937324538144+4398046680820=2085614608746944918712 cap=125
[CITE:int32_xor] 60342408171427346412+48153604265966496+9192960581722704+457396837279686=60400212133112315298 cap=32
[CITE:int64_add] 4920328531657466+1267200000040128+241920000005472+3234=6429448531706300 cap=314
[CITE:int64_and] 0+0+0+6272=6272 cap=64
[CITE:int64_equal] 290743315274310732306+185978095107846624+35498249332888176+3136=290964791618751470242 cap=127
[CITE:int64_not_equal] 4328371796792038314+50181148143456+6842883837744+6272=4328428820824025786 cap=127
[CITE:int64_or] 0+0+0+7296=7296 cap=64
[CITE:int64_select] 7+7392+1008+3136=11543 cap=192
[CITE:int64_subtract] 301422884004859740007+186036927016137120+35506271865836880+8796093026912=301644435999834740919 cap=314
[CITE:int64_unsigned_compare] 8002129656066480722+1698250760178720+323739649115280+8796093027936=8004160442568802658 cap=253
[CITE:subword_rd_bounds_cmp] 13774001635199535545x125
[CITE:subword_rd_mux_1b] 3526144418611081099520x3
[CITE:subword_rmw_bounds_cmp] 5442168992365760240x125
[CITE:subword_rmw_lane_eq] 174149407755704327680x15
[CITE:subword_rmw_lane_en] 174149407755704327680x1
[CITE:subword_rmw_mux_1b] 1393195262045634621440x3
[CITE:offline_preprocessing_diff_search] 2^48x81x154=3511118859488722944
[CITE:dc_branch_sel_1b] 4273580185021183325729x3
[CITE:dc_state_phi_sel32] 3498510731858481231244x96
[CITE:cf_mux_sel_1b] 56254184493704574451665x3
[CITE:cf_cs_decode_eq8] 707591923080302717499x15
[CITE:local_arr_cmp32] 73202325815539142568x125
[CITE:local_arr_eq32] 181604205587224256472x63
[CITE:local_arr_and1] 181604205587224256472x1
[CITE:local_arr_sel32] 447684010022744626608x96

## 4. Declared Heuristics (`H1..H5`), Sensitivity & Provenance
- **`H1-b0-unobserved-independence`:** Exploratory PRF uniformity/independence premise (NOT proved by smoke checks): conditional on Phase-1 solving without reading `CV_1[U]`, unobserved `u=25` bits `CV_1[U]` are modeled as uniform on `{0,1}^25` and independent of `cv_got[U]`, giving pointwise `Pr[CV_1[U]=cv_got[U] | solve succeeds]=2^-25`. Sec 4.1 prices `+1` effective unknown bit (`2x`).
- **`H2-kpin-cdcl-sat-rate`:** Exploratory empirical lower-bound premise (from fresh disjoint `45/144` Stage-B using caps frozen solely from Stage-A `sa_00..31` — `45` verified `512/512`-bit SAT, `36` UNSAT, `62` conflict-cap, `1` `analyze_lit` `*lidx>=1536` abort `ri_117` counted honestly as non-SAT; all `45/45` winning witnesses re-verified `512/512`-bit exact in-process, NOT organizer-rerun in the `20s` Python sandbox): `v10.10b/c p12` solves `512/512`-bit collisions within frozen `1.40x` caps and `max_c=2000000` with modeled lower-bound probability `>= 0.200669` (Stage-A 9/32 -> ceil(1.40*max) -> fresh disjoint Stage-B 45/144 (CP99.9=0.200669); pooled `54/176 = 0.3068`; Bonferroni `M=1024`: `p_b1024=0.1519`, `TM=69.5597`).
- **`H3-b0-counter-yield`:** Each trial `t` draws a fresh independent 256-bit `seed_t -> b0[4..11]` with counter `(b0[0],b0[1],b0[12],b0[13])` reset to `0`; under uniform `CV_1[5]`, the total compressions to achieve `T=91085214` hits is `NegativeBinomial(T, 2^-32)` with budget-exhaustion prob `Pr[sum G_t > B3_MAX_B0] = Pr[Binomial(B3_MAX_B0, 2^-32) < T] <= 2^-6505.4` (`B3_MAX_B0=395120095431952958`, `b0`-seed duplicate prob `<= C(T,2)/2^256 < 2^-204.1`).
- **`H4-phase-seed-rephase-and-tag`:** Structural non-degeneracy condition (non-multiplicative with `H2`, already active inside all `32` Stage-A and `144` Stage-B solves): fixed tag `(0x5d426903, 0x69420003)`, `flags=2` `phase_seed` from `cv1_masked`, and zero-guarded `xorshift32` never read `CV_1[U]`, preserving `H1`'s `2^-25` premise and `H2`'s measured yield without claiming a weaker TV bound.
- **`H5-full-scale-trial-dependence`:** **Exact per-trial coin independence (`2^(256*T)` product coin space):** `run_blake3_r3_kpin_attack()` calls `independent_uniform_random256(seed_rnd)` once per trial `t = 0..T-1` (`<= T` total, `b0[4..11]=seed_rnd[0..7]` never overwritten by `phase0_find_b0`). Each unconstrained trial indicator `E_t` is a deterministic function solely of its own fresh 256-bit `seed_t` and fixed index `t` (`phase_msg[0..4]`), so `E_1..E_T` are **mutually independent directly from the product coin space** (even when equal `seed_t` values occur). Separately, distinctness of all `T` `b0` trajectories holds w.p. `>= 1 - 2^-204.1`. By union bound with `H3`'s shared `B3_MAX_B0` exhaustion event (`<= 2^-6505.4`), under `H1+H2+H3` we have `P(succ) >= 1 - (1 - p_sat_lcb/2^25)^T - 2^-6505.4 = 0.420000` (`45` unique embedded Stage-B witnesses; seq `010001010100000100001010010100001100010000010000110000111101000010101010000000000000000110011001000000000010000100001100101010101010000111110100`). Diagnostics (`WW runs=67`, `Fisher p=0.8338`) check finite-sample consistency of `H2` only; Sec 4.1 retains `eta=0.50/0.25/0.20/0.10` stress rows.

### 4.1 Fixed-Bound `H1..H5` Sensitivity, Bonferroni & `H3` Stress (`G=6690302384244528493122112`, `G_pre=10992080315840172280592`, `TM=69.158585`, `v10.10b=69.5519`)
|Scenario|Param|`P(succ)`|`T_req/T`|`TM`|`dTM`|vs `v10.10b`|
|---|---|---:|---:|---:|---:|---:|
|H2 base|p=0.2007|`0.42000`|`1.000x`|`69.1586`|`-0.0000`|`-0.3934`|
|H2 Bonf M=16|p=0.1779|`0.38304`|`1.128x`|`69.3320`|`+0.1734`|`-0.2200`|
|H2 Bonf M=64|p=0.1684|`0.36688`|`1.192x`|`69.4113`|`+0.2527`|`-0.1407`|
|H2 Bonf M=1024|p=0.1519|`0.33791`|`1.321x`|`69.5597`|`+0.4011`|`+0.0077`|
|H2 5x lower|5.00x|`0.10322`|`5.000x`|`71.4786`|`+2.3200`|`+1.9267`|
|H2 p=0.10|p=0.1000|`0.23773`|`2.007x`|`70.1622`|`+1.0036`|`+0.6103`|
|H3 0.99x|y=0.99x|`0.41683`|`1.010x`|`69.1731`|`+0.0145`|`-0.3789`|
|H3 0.80x|y=0.80x|`0.35324`|`1.250x`|`69.4800`|`+0.3215`|`-0.0719`|
|H3 0.50x|y=0.50x|`0.23842`|`2.000x`|`70.1574`|`+0.9988`|`+0.6055`|
|H4 stress: -10% yield|r=0.90x|`0.38753`|`1.111x`|`69.3104`|`+0.1518`|`-0.2416`|
|H4 stress: 0.50x yield|r=0.50x|`0.23842`|`2.000x`|`70.1574`|`+0.9988`|`+0.6055`|
|H4 stress: 0.20x yield|r=0.20x|`0.10322`|`5.000x`|`71.4786`|`+2.3200`|`+1.9267`|
|H5 dep 2x / H1 +1b|d=2.0x|`0.23842`|`2.000x`|`70.1574`|`+0.9988`|`+0.6055`|
|H5 dep 4x|d=4.0x|`0.12732`|`4.000x`|`71.1568`|`+1.9982`|`+1.6049`|
|H5 dep 5x|d=5.0x|`0.10322`|`5.000x`|`71.4786`|`+2.3200`|`+1.9267`|
|H5 dep 10x|d=10.0x|`0.05302`|`10.000x`|`72.4784`|`+3.3198`|`+2.9264`|

### 4.2 Artifact Provenance, Scope Limits & Off-Sandbox Reproducibility (`F-EXP-01..04`)
- **Event framing (`F-EXP-01`):** Sandbox `python-message-pairs-v1` uses 6-bit `digest-xor-mask` (`0x3f`, `<=1,536` draws/trial) strictly as a live diffusion/barrier smoke check (NOT a full-collision rate claim).
- **Pure-Python sandbox gap (`F-EXP-02`):** Running `144` C99 `-O2` Stage-B CDCL solves takes `560904.0s` (`155.81` CPU-hrs; >>`20s` sandbox limit). All `45/45` unique disjoint Stage-B `512/512`-bit `flags=10` witnesses are re-verified in-process by `blake3-r3-refc2-holdout-seq`.
- **Provenance & direct dependency (`F-EXP-03`):** Builds directly on `8d657b50` (`v10.10b Option B`, `69.551946689963 b`, `review/valid:true`, itself extending accepted `8f1701b4`), with **zero algorithmic C edits** (only `B3_MAX_TRIALS_*`, `B3_MAX_B0_*`, `PP_N_STAGE_B=144u`). Stage-A (`sa_00..31`, `9/32` SAT, uncapped, SHA-256 `14b15c127bae2ef95ee75a71a2cf59567aef4133ad6038f0f390cfa249b89584`) froze all `49` `ceil(1.40*max)` caps; disjoint fresh Stage-B (`ri_048..191`, two pre-registered manifests merged SHA-256 `dddc4f3db41b416c3ebf6c09786fd4d453ad208ea28cbe2fc6428b73d47fcdb0`, `45/144` SAT, `36` UNSAT, `62` CAP, `1` abort `ri_117` [`analyze_lit` `*lidx>=1536`, `g_learnt_tmp[2048]` safety cap inherited from `8f1701b4`, `-O2==-O3` bit-exact at `confl=996,403`, all `53/53` caps `<=0.7120`, counted honestly as non-SAT], `0` cap exceedances across `144/144` [max `lr_step=0.9318` `ri_074`], `0` overlaps with Stage-A/`v10.9`, SHA-256 `f72c9d5f59b8681524b8a715d3879f6fe2e7ceec22d0fbedbdc6cfac3ac60b49`); pooled `54/176` (`WW runs=67`, `Fisher p=0.8338`); no external third-party timestamped pre-commitment.
- **Parameter-gap stress (`F-EXP-04`):** `b0_cond` runs `256 x 1,152 = 294,912` live Block-0 compressions; Sec 4.1 prices `H1 +1b`, `H2 p=0.10`/`5x`, `H3 0.99/0.80/0.50x`, and `H5 2x/4x/5x/10x` deflation directly on the fixed bound.
- **Off-sandbox checks:** `gcc -std=c99 -O2/-Os [-mno-sse -mno-sse2 -mno-mmx] -ffreestanding -fno-builtin -Wall -Wextra -Werror -c` (`<= 2 MiB`, sole undef `independent_uniform_random256`), Clang `-Werror` check, `audit_c_pricer.py` (`CRITICAL=0`), `ASan/UBSan` `50k` check, `cap=100` abort self-tests, cross-arch `x86_64 == aarch64` full-solve parity, and `gate_ledger_engine.py --addressed-memory evaluate`.

## Appendix A: `b3_r3_refc2_v10_10b.c`
```c
/* BLAKE3 r=3 REF_c2 v10.10b (M20_LC_PROFILE=12, k=231, mem_log2=21, AST-split+unrolled-b3+noninline-enqsub+L1, trajectory-preserving vs 8f1701b4) */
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
#define B3_MAX_TRIALS_LO 91085214ULL
#endif
#ifndef B3_MAX_B0_HI
#define B3_MAX_B0_HI 0ULL
#define B3_MAX_B0_LO 395120095431952958ULL
#endif
#ifndef B3_CAP_RD_AB6
#define B3_CAP_RD_AB6 60780065300ULL
#endif
#ifndef B3_CAP_WR_AB6
#define B3_CAP_WR_AB6 20660643911ULL
#endif
#ifndef B3_CAP_RD_AB7
#define B3_CAP_RD_AB7 40933361178ULL
#endif
#ifndef B3_CAP_WR_AB7
#define B3_CAP_WR_AB7 20688983513ULL
#endif
#ifndef B3_CAP_RD_AB8
#define B3_CAP_RD_AB8 2334602749ULL
#endif
#ifndef B3_CAP_WR_AB8
#define B3_CAP_WR_AB8 1056159467ULL
#endif
#ifndef B3_CAP_RD_AB9
#define B3_CAP_RD_AB9 12321443708ULL
#endif
#ifndef B3_CAP_WR_AB9
#define B3_CAP_WR_AB9 5471647141ULL
#endif
#ifndef B3_CAP_RD_AB10
#define B3_CAP_RD_AB10 4994421738ULL
#endif
#ifndef B3_CAP_WR_AB10
#define B3_CAP_WR_AB10 1346047731ULL
#endif
#ifndef B3_CAP_RD_AB11
#define B3_CAP_RD_AB11 3676796102ULL
#endif
#ifndef B3_CAP_WR_AB11
#define B3_CAP_WR_AB11 293206125ULL
#endif
#ifndef B3_CAP_RD_AB12
#define B3_CAP_RD_AB12 1662254741ULL
#endif
#ifndef B3_CAP_WR_AB12
#define B3_CAP_WR_AB12 812361878ULL
#endif
#ifndef B3_CAP_RD_AB13
#define B3_CAP_RD_AB13 353388562ULL
#endif
#ifndef B3_CAP_WR_AB13
#define B3_CAP_WR_AB13 13433002ULL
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
#ifndef B3_CAP_RD_AB3
#define B3_CAP_RD_AB3 7127776362ULL
#endif
#ifndef B3_CAP_WR_AB3
#define B3_CAP_WR_AB3 3057034918ULL
#endif
#ifndef B3_CAP_RD_AB4
#define B3_CAP_RD_AB4 17009325140ULL
#endif
#ifndef B3_CAP_WR_AB4
#define B3_CAP_WR_AB4 6320974296ULL
#endif
#ifndef B3_CAP_RD_AB5
#define B3_CAP_RD_AB5 0ULL
#endif
#ifndef B3_CAP_WR_AB5
#define B3_CAP_WR_AB5 0ULL
#endif
#ifndef B3_CAP_GE_X2
#define B3_CAP_GE_X2 2352237897ULL
#endif
#ifndef B3_CAP_GE_A2
#define B3_CAP_GE_A2 348043628ULL
#endif
#ifndef B3_CAP_GE_X4LM
#define B3_CAP_GE_X4LM 274787071ULL
#endif
#ifndef B3_CAP_GE_FA
#define B3_CAP_GE_FA 2375382218ULL
#endif
#ifndef B3_CAP_CDCL_ITER
#define B3_CAP_CDCL_ITER 9003158ULL
#endif
#ifndef B3_CAP_LW_STEP
#define B3_CAP_LW_STEP 5664490575ULL
#endif
#ifndef B3_CAP_RL_PIN_STEP
#define B3_CAP_RL_PIN_STEP 10388104ULL
#endif
#ifndef B3_CAP_RL_SCAN
#define B3_CAP_RL_SCAN 80269924ULL
#endif
#ifndef B3_CAP_RL_WSCAN
#define B3_CAP_RL_WSCAN 8983757ULL
#endif
#ifndef B3_CAP_ADD_BIN
#define B3_CAP_ADD_BIN 6419ULL
#endif
#ifndef B3_CAP_LR_WSTEP
#define B3_CAP_LR_WSTEP 2488765600ULL
#endif
#ifndef B3_CAP_AC_SCAN
#define B3_CAP_AC_SCAN 177519359ULL
#endif
#ifndef B3_CAP_RL_ATT
#define B3_CAP_RL_ATT 37370797ULL
#endif
#ifndef B3_CAP_SL_WSTEP
#define B3_CAP_SL_WSTEP 2431871690ULL
#endif
#ifndef B3_CAP_VMTF_STEP
#define B3_CAP_VMTF_STEP 162787844ULL
#endif
#ifndef B3_CAP_ENQ_SUB
#define B3_CAP_ENQ_SUB 1298789834ULL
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
extern void independent_uniform_random256(uint32_t out[8]); typedef char _var_cap_align[(11520u % 256u == 0u && 11520u >= 1024u && 11520u <= 16384u) ? 1 : -1];
typedef char _bvar_cap_pow2[((16384u & (16384u - 1u)) == 0u && 16384u == 16384u) ? 1 : -1]; typedef uint16_t lw_t;
#define B3A __attribute__((aligned(32)))
#define AL_CHK(A,AB) typedef char _al_##A[(sizeof(A) % 32u == 0u && sizeof(A) <= (32u << AB)) ? 1 : -1]
#define DEF_RD_U(N,T,RB,A,L) static inline __attribute__((unused)) T rd_##N(uint32_t i) { if (g_trial_abort || RB == 0u || i >= L) { g_trial_abort = 1u; return (T)0u; } RB--; return A[i]; }
#define DEF_WR_U(N,T,WB,A,L) static inline __attribute__((unused)) void wr_##N(uint32_t i, T v) { if (g_trial_abort || WB == 0u || i >= L) { g_trial_abort = 1u; return; } WB--; A[i] = v; }
static B3A uint32_t g_seen[(11520u >> 5)]; static B3A uint32_t g_phase[(11520u >> 5)];
static B3A uint32_t g_best_phase[(11520u >> 5)]; static B3A uint32_t g_best_valid[(11520u >> 5)];
static B3A uint32_t g_target_phase[(11520u >> 5)]; static B3A uint32_t g_target_valid[(11520u >> 5)];
static B3A uint32_t g_elim_flag[(11520u >> 5)]; static B3A uint16_t g_msg_cv_lit[1024u];
static B3A uint32_t g_assign[(11520u >> 4)]; static B3A uint16_t g_trail_lim[2048u];
static B3A uint32_t g_rkind[(11520u >> 4)]; static B3A uint16_t g_learnt_tmp[2048u];
static B3A uint16_t g_analyzed[2048u]; static B3A uint16_t g_anl_stamp[2048u];
static B3A uint16_t g_reason_lo[11520u]; static B3A uint16_t g_trail[11520u];
static B3A uint16_t g_act[11520u]; static B3A uint32_t g_heap32[11520u];
static B3A uint16_t g_hpos[11520u]; static B3A uint16_t g_vmtf_prev[11520u];
static B3A uint16_t g_vmtf_next[11520u]; static B3A uint16_t g_vmtf_stamp[11520u];
static B3A uint8_t g_lc_meta[((32766u + 32u) & ~31u)]; static B3A uint16_t g_bin_head[(11520u << 1)];
static B3A lw_t g_lw_head[(11520u << 1)]; static B3A uint16_t g_bin_other[16384u];
static B3A uint16_t g_bin_next[16384u]; static B3A lw_t g_lw_next[65536u];
static B3A uint16_t g_lw_blit[65536u]; static B3A uint16_t g_vg_head[11520u];
static B3A uint32_t g_gx2[1024u][8]; static B3A uint32_t g_gx2_ovf[64u][8];
static B3A uint32_t g_ga2[128u][8]; static B3A uint32_t g_ga2_ovf[64u][8];
static B3A uint32_t g_gx4[256u][8]; static B3A uint32_t g_gfa[1024u][8];
static B3A uint32_t g_gfa_ovf[256u][8]; static uint32_t g_ng_x2, g_ng_a2, g_ng_x4, g_ng_fa;
static uint32_t g_off_a2, g_off_x4, g_off_fa; static uint32_t g_wc_x2_tag;
static uint32_t g_wc_a2_tag, g_wc_a2[8]; static uint32_t g_wc_x4_tag, g_wc_x4[8];
static uint32_t g_wc_fa_tag; static B3A uint32_t g_vg_list14[2048u][8];
static B3A uint32_t g_level11[512][8]; static B3A uint32_t g_rsub5[256][8];
static B3A uint32_t g_in_heap[(11520u >> 5)]; static B3A uint32_t g_bin_has[(11520u >> 4)];
static B3A uint32_t g_min_poison[(11520u >> 5)]; static B3A uint32_t g_min_rem[(11520u >> 5)]; typedef uint32_t lc5o_t; typedef char _lcs_cap_ok[(32766u == 32766u && (8192u + 8192u + 16383u) == (32766u + 1u)) ? 1 : -1];
typedef char _lcs_lw_ok[((32766u + 1u) * 2u <= 65536u) ? 1 : -1]; typedef char _lcs_lwnone_ok[((32766u + 1u) * 2u <= 0xFFFFu) ? 1 : -1]; typedef char _lcs_lc3_ok[(1640u * 5u >= 8192u && 1640u <= 2048u) ? 1 : -1];
typedef char _lcs_lc4_ok[(2048u * 4u >= 8192u && 2048u <= 2048u) ? 1 : -1]; typedef char _lcs_lc5_ok[(16383u <= 16384u && 131072u <= 262144u) ? 1 : -1];
static B3A uint32_t g_lc3[1640u][8]; static B3A uint32_t g_lc4[2048u][8];
static B3A uint16_t g_lc5p[131072u]; static B3A uint32_t g_lc3_wp[((8192u + 63u) >> 6)][8];
static B3A uint32_t g_lc4_wp[((8192u + 63u) >> 6)][8]; static B3A lc5o_t g_lc5_off[((16383u + 15u) & ~15u)];
static B3A uint16_t g_lc5_wp[((16383u + 15u) & ~15u)]; static uint32_t g_lc3_ncls, g_lc4_ncls, g_lc5_ncls, g_lc5_top;
static uint32_t g_wc_c3_tag, g_wc_c3[8]; static uint8_t g_wc_c3_dirty;
static uint32_t g_wc_c4_tag, g_wc_c4[8]; static uint8_t g_wc_c4_dirty;
static uint32_t g_wc_c3w_tag, g_wc_c3w[8]; static uint8_t g_wc_c3w_dirty;
static uint32_t g_wc_c4w_tag, g_wc_c4w[8]; static uint8_t g_wc_c4w_dirty;
static uint32_t g_wc_c5o_tag, g_wc_c5o[8]; static uint8_t g_wc_c5o_dirty;
static uint32_t g_wc_c5w_tag, g_wc_c5w[8]; static uint8_t g_wc_c5w_dirty;
static B3A uint32_t g_lw_has[(11520u >> 4)]; static uint32_t g_wc_lhas_tag, g_wc_lhas[8]; static uint8_t g_wc_lhas_dirty;
static B3A uint32_t g_wc_lwh[4][8]; static uint32_t g_wc_lwh_tag[4], g_wc_lwh_age[4], g_wc_lwh_tick; static uint8_t g_wc_lwh_dirty[4];
static B3A uint32_t g_wc_lwb[4][8]; static uint32_t g_wc_lwb_tag[4], g_wc_lwb_age[4], g_wc_lwb_tick; static uint8_t g_wc_lwb_dirty[4];
static B3A uint32_t g_wc_lwn[4][8]; static uint32_t g_wc_lwn_tag[4], g_wc_lwn_age[4], g_wc_lwn_tick; static uint8_t g_wc_lwn_dirty[4];
static B3A uint32_t g_wc_rlo[4][8]; static uint32_t g_wc_rlo_tag[4], g_wc_rlo_age[4], g_wc_rlo_tick; static uint8_t g_wc_rlo_dirty[4];
static B3A uint32_t g_wc_lv4[4][8]; static uint32_t g_wc_lv4_tag[4], g_wc_lv4_age[4], g_wc_lv4_tick; static uint8_t g_wc_lv4_dirty[4];
static B3A uint32_t g_wc_vg4[4][8]; static uint32_t g_wc_vg4_tag[4], g_wc_vg4_age[4], g_wc_vg4_tick;
static B3A uint32_t g_wc_vh2[2][8]; static uint32_t g_wc_vh2_tag[2], g_wc_vh2_lru;
static B3A uint32_t g_wc_x2_2[2][8]; static uint32_t g_wc_x2_tag2[2], g_wc_x2_lru;
static B3A uint32_t g_wc_fa_2[2][8]; static uint32_t g_wc_fa_tag2[2], g_wc_fa_lru;
static B3A uint32_t g_wc_hp32[8][8]; static uint32_t g_wc_hp32_tag[8], g_wc_hp32_age[8], g_wc_hp32_tick; static uint8_t g_wc_hp32_dirty[8];
static B3A uint32_t g_wc_act4[4][8]; static uint32_t g_wc_act4_tag[4], g_wc_act4_age[4], g_wc_act4_tick; static uint8_t g_wc_act4_dirty[4];
static B3A uint32_t g_wc_hpo4[4][8]; static uint32_t g_wc_hpo4_tag[4], g_wc_hpo4_age[4], g_wc_hpo4_tick; static uint8_t g_wc_hpo4_dirty[4];
static B3A uint32_t g_wc_as4[4][8]; static uint32_t g_wc_as4_tag[4], g_wc_as4_age[4], g_wc_as4_tick;
static uint8_t g_wc_as4_dirty[4]; static uint32_t g_wc_rk_tag, g_wc_rk[8]; static uint8_t g_wc_rk_dirty; AL_CHK(g_seen,6u); AL_CHK(g_phase,6u); AL_CHK(g_best_phase,6u); AL_CHK(g_best_valid,6u); AL_CHK(g_target_phase,6u);
AL_CHK(g_target_valid,6u); AL_CHK(g_elim_flag,6u); AL_CHK(g_msg_cv_lit,6u); AL_CHK(g_assign,7u); AL_CHK(g_trail_lim,7u); AL_CHK(g_rkind,7u);
typedef char _lc_pool_build_ok[((1 ? (131072u + 2048u * 16u) : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u)) >= 42000u) ? 1 : -1];
typedef char _eos_pool_fits_u16[((1 ? 131072u : ((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u)) <= (1 ? 262144u : 65536u)) ? 1 : -1];
typedef char _eos_lcoff_div[(0 == 0 || 0 == 1 || 0 == 3) ? 1 : -1]; typedef char _eos_cls_fits_lw[(32766u <= 65536u) ? 1 : -1];
typedef char _al_g_learnt_tmp[(sizeof(g_learnt_tmp) % 32u == 0u && sizeof(g_learnt_tmp) <= (32u << (1 ? 7u : 9u))) ? 1 : -1];
typedef char _al_g_analyzed[(sizeof(g_analyzed) % 32u == 0u && sizeof(g_analyzed) <= (32u << (1 ? 7u : 9u))) ? 1 : -1];
typedef char _al_g_anl_stamp[(sizeof(g_anl_stamp) % 32u == 0u && sizeof(g_anl_stamp) <= (32u << (1 ? 7u : 9u))) ? 1 : -1]; AL_CHK(g_reason_lo,10u); AL_CHK(g_trail,10u); AL_CHK(g_act,10u);
typedef char _al_g_heap32[(sizeof(g_heap32) % 32u == 0u && sizeof(g_heap32) <= (64u << 10u)) ? 1 : -1]; AL_CHK(g_hpos,10u); AL_CHK(g_vmtf_prev,10u); AL_CHK(g_vmtf_next,10u); AL_CHK(g_vmtf_stamp,10u);
typedef char _al_g_lc_meta[(sizeof(g_lc_meta) % 32u == 0u && sizeof(g_lc_meta) <= (32u << (1 ? ((32766u + 1u <= 4096u) ? 7u : ((32766u + 1u <= 8192u) ? 8u : ((32766u + 1u <= 16384u) ? 9u : 10u))) : (0 ? 9u : 10u)))) ? 1 : -1];
AL_CHK(g_bin_head,11u); AL_CHK(g_lw_head,11u); typedef char _al_g_bin_other[(sizeof(g_bin_other) % 32u == 0u && sizeof(g_bin_other) <= (32u << (1 ? ((16384u <= 8192u) ? 9u : 10u) : 10u))) ? 1 : -1];
typedef char _al_g_bin_next[(sizeof(g_bin_next) % 32u == 0u && sizeof(g_bin_next) <= (32u << (1 ? ((16384u <= 8192u) ? 9u : 10u) : 10u))) ? 1 : -1];
typedef char _al_g_lw_next[(sizeof(g_lw_next) % 32u == 0u && sizeof(g_lw_next) <= (32u << (1 ? ((65536u <= 8192u) ? 9u : ((65536u <= 16384u) ? 10u : ((65536u <= 32768u) ? 11u : 12u))) : (0 ? 11u : 12u)))) ? 1 : -1];
typedef char _al_g_lw_blit[(sizeof(g_lw_blit) % 32u == 0u && sizeof(g_lw_blit) <= (32u << (1 ? ((65536u <= 8192u) ? 9u : ((65536u <= 16384u) ? 10u : ((65536u <= 32768u) ? 11u : 12u))) : (0 ? 11u : 12u)))) ? 1 : -1];
AL_CHK(g_vg_head,10u);
/* === v10.10 L1 caches (32B aligned, exact 2^ab bytes, zero pointer aliasing) === */
static B3A uint32_t g_l1_lwn_d0[4096u]; static B3A uint32_t g_l1_lwn_d1[4096u];
static B3A uint32_t g_l1_lwn_d2[4096u]; static B3A uint32_t g_l1_lwn_d3[4096u];
static B3A uint32_t g_l1_lwn_t0[512u]; static B3A uint32_t g_l1_lwn_t1[512u]; typedef char _al_l1_lwn_d0[(sizeof(g_l1_lwn_d0) % 32u == 0u && sizeof(g_l1_lwn_d0) == (32u << 9u)) ? 1 : -1];
typedef char _al_l1_lwn_d1[(sizeof(g_l1_lwn_d1) % 32u == 0u && sizeof(g_l1_lwn_d1) == (32u << 9u)) ? 1 : -1]; typedef char _al_l1_lwn_d2[(sizeof(g_l1_lwn_d2) % 32u == 0u && sizeof(g_l1_lwn_d2) == (32u << 9u)) ? 1 : -1];
typedef char _al_l1_lwn_d3[(sizeof(g_l1_lwn_d3) % 32u == 0u && sizeof(g_l1_lwn_d3) == (32u << 9u)) ? 1 : -1]; typedef char _al_l1_lwn_t0[(sizeof(g_l1_lwn_t0) % 32u == 0u && sizeof(g_l1_lwn_t0) <= (32u << 6u)) ? 1 : -1];
typedef char _al_l1_lwn_t1[(sizeof(g_l1_lwn_t1) % 32u == 0u && sizeof(g_l1_lwn_t1) <= (32u << 6u)) ? 1 : -1];
static B3A uint32_t g_l1_lwb_d0[4096u]; static B3A uint32_t g_l1_lwb_d1[4096u];
static B3A uint32_t g_l1_lwb_d2[4096u]; static B3A uint32_t g_l1_lwb_d3[4096u];
static B3A uint32_t g_l1_lwb_t0[512u]; static B3A uint32_t g_l1_lwb_t1[512u]; typedef char _al_l1_lwb_d0[(sizeof(g_l1_lwb_d0) % 32u == 0u && sizeof(g_l1_lwb_d0) == (32u << 9u)) ? 1 : -1];
typedef char _al_l1_lwb_d1[(sizeof(g_l1_lwb_d1) % 32u == 0u && sizeof(g_l1_lwb_d1) == (32u << 9u)) ? 1 : -1]; typedef char _al_l1_lwb_d2[(sizeof(g_l1_lwb_d2) % 32u == 0u && sizeof(g_l1_lwb_d2) == (32u << 9u)) ? 1 : -1];
typedef char _al_l1_lwb_d3[(sizeof(g_l1_lwb_d3) % 32u == 0u && sizeof(g_l1_lwb_d3) == (32u << 9u)) ? 1 : -1]; typedef char _al_l1_lwb_t0[(sizeof(g_l1_lwb_t0) % 32u == 0u && sizeof(g_l1_lwb_t0) <= (32u << 6u)) ? 1 : -1];
typedef char _al_l1_lwb_t1[(sizeof(g_l1_lwb_t1) % 32u == 0u && sizeof(g_l1_lwb_t1) <= (32u << 6u)) ? 1 : -1];
static B3A uint32_t g_l1_lc5p_d0[4096u]; static B3A uint32_t g_l1_lc5p_d1[4096u];
static B3A uint32_t g_l1_lc5p_d2[4096u]; static B3A uint32_t g_l1_lc5p_d3[4096u];
static B3A uint32_t g_l1_lc5p_t0[512u]; static B3A uint32_t g_l1_lc5p_t1[512u]; typedef char _al_l1_lc5p_d0[(sizeof(g_l1_lc5p_d0) % 32u == 0u && sizeof(g_l1_lc5p_d0) == (32u << 9u)) ? 1 : -1];
typedef char _al_l1_lc5p_d1[(sizeof(g_l1_lc5p_d1) % 32u == 0u && sizeof(g_l1_lc5p_d1) == (32u << 9u)) ? 1 : -1];
typedef char _al_l1_lc5p_d2[(sizeof(g_l1_lc5p_d2) % 32u == 0u && sizeof(g_l1_lc5p_d2) == (32u << 9u)) ? 1 : -1];
typedef char _al_l1_lc5p_d3[(sizeof(g_l1_lc5p_d3) % 32u == 0u && sizeof(g_l1_lc5p_d3) == (32u << 9u)) ? 1 : -1];
typedef char _al_l1_lc5p_t0[(sizeof(g_l1_lc5p_t0) % 32u == 0u && sizeof(g_l1_lc5p_t0) <= (32u << 6u)) ? 1 : -1];
typedef char _al_l1_lc5p_t1[(sizeof(g_l1_lc5p_t1) % 32u == 0u && sizeof(g_l1_lc5p_t1) <= (32u << 6u)) ? 1 : -1];
static B3A uint32_t g_l1_lwh_d0[1024u]; static B3A uint32_t g_l1_lwh_d1[1024u];
static B3A uint32_t g_l1_lwh_t[128u]; typedef char _al_l1_lwh_d0[(sizeof(g_l1_lwh_d0) % 32u == 0u && sizeof(g_l1_lwh_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_lwh_d1[(sizeof(g_l1_lwh_d1) % 32u == 0u && sizeof(g_l1_lwh_d1) == (32u << 7u)) ? 1 : -1]; typedef char _al_l1_lwh_t[(sizeof(g_l1_lwh_t) % 32u == 0u && sizeof(g_l1_lwh_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_vg14_d0[1024u]; static B3A uint32_t g_l1_vg14_d1[1024u];
static B3A uint32_t g_l1_vg14_t[128u]; typedef char _al_l1_vg14_d0[(sizeof(g_l1_vg14_d0) % 32u == 0u && sizeof(g_l1_vg14_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_vg14_d1[(sizeof(g_l1_vg14_d1) % 32u == 0u && sizeof(g_l1_vg14_d1) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_vg14_t[(sizeof(g_l1_vg14_t) % 32u == 0u && sizeof(g_l1_vg14_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_hp32_d0[1024u]; static B3A uint32_t g_l1_hp32_d1[1024u];
static B3A uint32_t g_l1_hp32_t[128u]; typedef char _al_l1_hp32_d0[(sizeof(g_l1_hp32_d0) % 32u == 0u && sizeof(g_l1_hp32_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_hp32_d1[(sizeof(g_l1_hp32_d1) % 32u == 0u && sizeof(g_l1_hp32_d1) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_hp32_t[(sizeof(g_l1_hp32_t) % 32u == 0u && sizeof(g_l1_hp32_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_act4_d0[1024u]; static B3A uint32_t g_l1_act4_d1[1024u];
static B3A uint32_t g_l1_act4_t[128u]; typedef char _al_l1_act4_d0[(sizeof(g_l1_act4_d0) % 32u == 0u && sizeof(g_l1_act4_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_act4_d1[(sizeof(g_l1_act4_d1) % 32u == 0u && sizeof(g_l1_act4_d1) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_act4_t[(sizeof(g_l1_act4_t) % 32u == 0u && sizeof(g_l1_act4_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_hpo4_d0[1024u]; static B3A uint32_t g_l1_hpo4_d1[1024u];
static B3A uint32_t g_l1_hpo4_t[128u]; typedef char _al_l1_hpo4_d0[(sizeof(g_l1_hpo4_d0) % 32u == 0u && sizeof(g_l1_hpo4_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_hpo4_d1[(sizeof(g_l1_hpo4_d1) % 32u == 0u && sizeof(g_l1_hpo4_d1) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_hpo4_t[(sizeof(g_l1_hpo4_t) % 32u == 0u && sizeof(g_l1_hpo4_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_rlo_d0[1024u]; static B3A uint32_t g_l1_rlo_d1[1024u];
static B3A uint32_t g_l1_rlo_t[128u]; typedef char _al_l1_rlo_d0[(sizeof(g_l1_rlo_d0) % 32u == 0u && sizeof(g_l1_rlo_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_rlo_d1[(sizeof(g_l1_rlo_d1) % 32u == 0u && sizeof(g_l1_rlo_d1) == (32u << 7u)) ? 1 : -1]; typedef char _al_l1_rlo_t[(sizeof(g_l1_rlo_t) % 32u == 0u && sizeof(g_l1_rlo_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_vp4_d0[1024u]; static B3A uint32_t g_l1_vp4_d1[1024u];
static B3A uint32_t g_l1_vp4_t[128u]; typedef char _al_l1_vp4_d0[(sizeof(g_l1_vp4_d0) % 32u == 0u && sizeof(g_l1_vp4_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_vp4_d1[(sizeof(g_l1_vp4_d1) % 32u == 0u && sizeof(g_l1_vp4_d1) == (32u << 7u)) ? 1 : -1]; typedef char _al_l1_vp4_t[(sizeof(g_l1_vp4_t) % 32u == 0u && sizeof(g_l1_vp4_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_vn4_d0[1024u]; static B3A uint32_t g_l1_vn4_d1[1024u];
static B3A uint32_t g_l1_vn4_t[128u]; typedef char _al_l1_vn4_d0[(sizeof(g_l1_vn4_d0) % 32u == 0u && sizeof(g_l1_vn4_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_vn4_d1[(sizeof(g_l1_vn4_d1) % 32u == 0u && sizeof(g_l1_vn4_d1) == (32u << 7u)) ? 1 : -1]; typedef char _al_l1_vn4_t[(sizeof(g_l1_vn4_t) % 32u == 0u && sizeof(g_l1_vn4_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_vs4_d0[1024u]; static B3A uint32_t g_l1_vs4_d1[1024u];
static B3A uint32_t g_l1_vs4_t[128u]; typedef char _al_l1_vs4_d0[(sizeof(g_l1_vs4_d0) % 32u == 0u && sizeof(g_l1_vs4_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_vs4_d1[(sizeof(g_l1_vs4_d1) % 32u == 0u && sizeof(g_l1_vs4_d1) == (32u << 7u)) ? 1 : -1]; typedef char _al_l1_vs4_t[(sizeof(g_l1_vs4_t) % 32u == 0u && sizeof(g_l1_vs4_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_gx2_d0[1024u]; static B3A uint32_t g_l1_gx2_d1[1024u];
static B3A uint32_t g_l1_gx2_t[128u]; typedef char _al_l1_gx2_d0[(sizeof(g_l1_gx2_d0) % 32u == 0u && sizeof(g_l1_gx2_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_gx2_d1[(sizeof(g_l1_gx2_d1) % 32u == 0u && sizeof(g_l1_gx2_d1) == (32u << 7u)) ? 1 : -1]; typedef char _al_l1_gx2_t[(sizeof(g_l1_gx2_t) % 32u == 0u && sizeof(g_l1_gx2_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_gfa_d0[1024u]; static B3A uint32_t g_l1_gfa_d1[1024u];
static B3A uint32_t g_l1_gfa_t[128u]; typedef char _al_l1_gfa_d0[(sizeof(g_l1_gfa_d0) % 32u == 0u && sizeof(g_l1_gfa_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_gfa_d1[(sizeof(g_l1_gfa_d1) % 32u == 0u && sizeof(g_l1_gfa_d1) == (32u << 7u)) ? 1 : -1]; typedef char _al_l1_gfa_t[(sizeof(g_l1_gfa_t) % 32u == 0u && sizeof(g_l1_gfa_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_vh_d0[1024u]; static B3A uint32_t g_l1_vh_d1[1024u];
static B3A uint32_t g_l1_vh_t[128u]; typedef char _al_l1_vh_d0[(sizeof(g_l1_vh_d0) % 32u == 0u && sizeof(g_l1_vh_d0) == (32u << 7u)) ? 1 : -1];
typedef char _al_l1_vh_d1[(sizeof(g_l1_vh_d1) % 32u == 0u && sizeof(g_l1_vh_d1) == (32u << 7u)) ? 1 : -1]; typedef char _al_l1_vh_t[(sizeof(g_l1_vh_t) % 32u == 0u && sizeof(g_l1_vh_t) <= (32u << 4u)) ? 1 : -1];
static B3A uint32_t g_l1_lv4_d0[512u]; static B3A uint32_t g_l1_lv4_d1[512u];
static B3A uint32_t g_l1_lv4_t[64u]; typedef char _al_l1_lv4_d0[(sizeof(g_l1_lv4_d0) % 32u == 0u && sizeof(g_l1_lv4_d0) == (32u << 6u)) ? 1 : -1];
typedef char _al_l1_lv4_d1[(sizeof(g_l1_lv4_d1) % 32u == 0u && sizeof(g_l1_lv4_d1) == (32u << 6u)) ? 1 : -1]; typedef char _al_l1_lv4_t[(sizeof(g_l1_lv4_t) % 32u == 0u && sizeof(g_l1_lv4_t) <= (32u << 3u)) ? 1 : -1];
typedef char _arena_fits_mem[((sizeof(g_seen) + sizeof(g_phase) + sizeof(g_best_phase) + sizeof(g_best_valid) + sizeof(g_target_phase) + sizeof(g_target_valid) + sizeof(g_elim_flag) + sizeof(g_msg_cv_lit) + sizeof(g_min_poison) + sizeof(g_min_rem) + sizeof(g_assign) + sizeof(g_trail_lim) + sizeof(g_rkind) + 0u + sizeof(g_learnt_tmp) + sizeof(g_analyzed) + sizeof(g_anl_stamp) + (sizeof(g_level11) + sizeof(g_rsub5)) + sizeof(g_reason_lo) + sizeof(g_trail) + (sizeof(g_act) + sizeof(g_heap32) + sizeof(g_hpos)) + (sizeof(g_vmtf_prev) + sizeof(g_vmtf_next) + sizeof(g_vmtf_stamp)) + sizeof(g_lc_meta) + sizeof(g_bin_head) + sizeof(g_lw_head) + sizeof(g_bin_other) + sizeof(g_bin_next) + sizeof(g_lw_next) + sizeof(g_lw_blit) + (sizeof(g_gx2)+sizeof(g_gx2_ovf)+sizeof(g_ga2)+sizeof(g_ga2_ovf)+sizeof(g_gx4)+sizeof(g_gfa)+sizeof(g_gfa_ovf)) + sizeof(g_vg_head) + sizeof(g_vg_list14) + (sizeof(g_in_heap) + sizeof(g_bin_has)) + (sizeof(g_lc3)+sizeof(g_lc4)+sizeof(g_lc5p)+sizeof(g_lc3_wp)+sizeof(g_lc4_wp)+sizeof(g_lc5_off)+sizeof(g_lc5_wp)) + sizeof(g_lw_has) + sizeof(g_l1_lwn_d0) + sizeof(g_l1_lwn_d1) + sizeof(g_l1_lwn_d2) + sizeof(g_l1_lwn_d3) + sizeof(g_l1_lwn_t0) + sizeof(g_l1_lwn_t1) + sizeof(g_l1_lwb_d0) + sizeof(g_l1_lwb_d1) + sizeof(g_l1_lwb_d2) + sizeof(g_l1_lwb_d3) + sizeof(g_l1_lwb_t0) + sizeof(g_l1_lwb_t1) + sizeof(g_l1_lc5p_d0) + sizeof(g_l1_lc5p_d1) + sizeof(g_l1_lc5p_d2) + sizeof(g_l1_lc5p_d3) + sizeof(g_l1_lc5p_t0) + sizeof(g_l1_lc5p_t1) + sizeof(g_l1_lwh_d0) + sizeof(g_l1_lwh_d1) + sizeof(g_l1_lwh_t) + sizeof(g_l1_vg14_d0) + sizeof(g_l1_vg14_d1) + sizeof(g_l1_vg14_t) + sizeof(g_l1_hp32_d0) + sizeof(g_l1_hp32_d1) + sizeof(g_l1_hp32_t) + sizeof(g_l1_act4_d0) + sizeof(g_l1_act4_d1) + sizeof(g_l1_act4_t) + sizeof(g_l1_hpo4_d0) + sizeof(g_l1_hpo4_d1) + sizeof(g_l1_hpo4_t) + sizeof(g_l1_rlo_d0) + sizeof(g_l1_rlo_d1) + sizeof(g_l1_rlo_t) + sizeof(g_l1_vp4_d0) + sizeof(g_l1_vp4_d1) + sizeof(g_l1_vp4_t) + sizeof(g_l1_vn4_d0) + sizeof(g_l1_vn4_d1) + sizeof(g_l1_vn4_t) + sizeof(g_l1_vs4_d0) + sizeof(g_l1_vs4_d1) + sizeof(g_l1_vs4_t) + sizeof(g_l1_gx2_d0) + sizeof(g_l1_gx2_d1) + sizeof(g_l1_gx2_t) + sizeof(g_l1_gfa_d0) + sizeof(g_l1_gfa_d1) + sizeof(g_l1_gfa_t) + sizeof(g_l1_vh_d0) + sizeof(g_l1_vh_d1) + sizeof(g_l1_vh_t) + sizeof(g_l1_lv4_d0) + sizeof(g_l1_lv4_d1) + sizeof(g_l1_lv4_t) + (0 ? 8u * (unsigned)(1536u * 2u) : 0u)) <= (((2 == 1) ? 1048576u : 2097152u) - 8192u)) ? 1 : -1];
uint32_t g_out_b0_0, g_out_b0_1, g_out_b0_2, g_out_b0_3, g_out_b0_4, g_out_b0_5, g_out_b0_6, g_out_b0_7; uint32_t g_out_b0_8, g_out_b0_9, g_out_b0_10, g_out_b0_11, g_out_b0_12, g_out_b0_13, g_out_b0_14, g_out_b0_15;
uint32_t g_out_m1a_0, g_out_m1a_1, g_out_m1a_2, g_out_m1a_3, g_out_m1a_4, g_out_m1a_5, g_out_m1a_6, g_out_m1a_7;
uint32_t g_out_m1a_8, g_out_m1a_9, g_out_m1a_10, g_out_m1a_11, g_out_m1a_12, g_out_m1a_13, g_out_m1a_14, g_out_m1a_15;
uint32_t g_out_m1b_0, g_out_m1b_1, g_out_m1b_2, g_out_m1b_3, g_out_m1b_4, g_out_m1b_5, g_out_m1b_6, g_out_m1b_7;
uint32_t g_out_m1b_8, g_out_m1b_9, g_out_m1b_10, g_out_m1b_11, g_out_m1b_12, g_out_m1b_13, g_out_m1b_14, g_out_m1b_15;
static uint64_t g_b0_hi, g_b0_lo, g_trials_hi, g_trials_lo, g_verify_hi, g_verify_lo;
static uint64_t g_rd_ab6_left, g_wr_ab6_left; static uint64_t g_rd_ab7_left, g_wr_ab7_left;
static uint64_t g_rd_ab8_left, g_wr_ab8_left; static uint64_t g_rd_ab9_left, g_wr_ab9_left;
static uint64_t g_rd_ab10_left, g_wr_ab10_left; static uint64_t g_rd_ab11_left, g_wr_ab11_left;
static uint64_t g_rd_ab12_left, g_wr_ab12_left; static uint64_t g_rd_ab13_left, g_wr_ab13_left;
static uint64_t g_rd_ab14_left, g_wr_ab14_left; static uint64_t g_rd_ab15_left, g_wr_ab15_left;
static uint32_t g_nvars, g_ngates; static uint32_t g_ic_ncls, g_ic_pool_top;
static uint32_t g_lc_ncls, g_lc_pool_top; static uint32_t g_bin_nslots;
static uint32_t g_trail_top, g_qhead, g_dlevel, g_max_trail, g_best_trail, g_target_trail;
static uint32_t g_act_inc, g_act_inc_q8, g_max_act, g_heap_size;
static uint32_t g_vmtf_head, g_vmtf_tail, g_vmtf_search, g_vmtf_cur_stamp, g_analyzed_len;
static uint32_t g_conflicts, g_propagations, g_decisions, g_restarts, g_wipes;
static uint32_t g_stable_mode, g_switched, g_mode_span, g_mode_next_switch, g_mode_props_start, g_mode_props_limit, g_mode_cnt, g_avg_cnt;
static uint32_t g_sluby_u, g_sluby_v, g_next_srest, g_lbd_fast, g_lbd_slow;
static uint32_t g_focused_rest_next, g_focused_restarts, g_next_reduce;
static uint32_t g_next_rephase, g_rephased, g_rephase_type_idx;
static uint32_t g_randec_left, g_randec_cnt, g_next_randec, g_rand_state;
static uint32_t g_tier1_cur, g_tier2_cur; static uint32_t g_l0_units_found, g_phase_seed;
static uint32_t g_viv_cursor, g_viv_calls, g_viv_tried, g_viv_str, g_viv_lits_cut, g_viv_bin, g_viv_unit;
static uint64_t g_stat_sum_len, g_stat_sum_lbd; static uint8_t g_unsat_root, g_trial_abort, g_build_overflow;
static inline __attribute__((unused)) uint32_t rd_g_seen(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_seen[i]; }
DEF_WR_U(g_seen,uint32_t,g_wr_ab6_left,g_seen,((11520u >> 5)))
static inline __attribute__((unused)) uint32_t rd_g_phase(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_phase[i]; }
DEF_WR_U(g_phase,uint32_t,g_wr_ab6_left,g_phase,((11520u >> 5)))
static inline __attribute__((unused)) uint32_t rd_g_best_phase(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_best_phase[i]; }
DEF_WR_U(g_best_phase,uint32_t,g_wr_ab6_left,g_best_phase,((11520u >> 5)))
static inline __attribute__((unused)) uint32_t rd_g_best_valid(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_best_valid[i]; }
DEF_WR_U(g_best_valid,uint32_t,g_wr_ab6_left,g_best_valid,((11520u >> 5)))
static inline __attribute__((unused)) uint32_t rd_g_target_phase(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_target_phase[i]; }
DEF_WR_U(g_target_phase,uint32_t,g_wr_ab6_left,g_target_phase,((11520u >> 5)))
static inline __attribute__((unused)) uint32_t rd_g_target_valid(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_target_valid[i]; }
DEF_WR_U(g_target_valid,uint32_t,g_wr_ab6_left,g_target_valid,((11520u >> 5)))
static inline __attribute__((unused)) uint32_t rd_g_elim_flag(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_elim_flag[i]; }
DEF_WR_U(g_elim_flag,uint32_t,g_wr_ab6_left,g_elim_flag,((11520u >> 5)))
static inline __attribute__((unused)) uint16_t rd_g_msg_cv_lit(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= (1024u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab6_left--; return g_msg_cv_lit[i]; }
DEF_WR_U(g_msg_cv_lit,uint16_t,g_wr_ab6_left,g_msg_cv_lit,(1024u))
static inline __attribute__((unused)) uint32_t rd_g_assign(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= ((11520u >> 4))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab7_left--; return g_assign[i]; }
DEF_WR_U(g_assign,uint32_t,g_wr_ab7_left,g_assign,((11520u >> 4)))
static inline __attribute__((unused)) uint16_t rd_g_trail_lim(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab7_left--; return g_trail_lim[i]; }
DEF_WR_U(g_trail_lim,uint16_t,g_wr_ab7_left,g_trail_lim,(2048u))
static inline __attribute__((unused)) uint32_t rd_g_rkind(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= ((11520u >> 4))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab7_left--; return g_rkind[i]; }
DEF_WR_U(g_rkind,uint32_t,g_wr_ab7_left,g_rkind,((11520u >> 4)))
static inline __attribute__((unused)) uint16_t rd_g_learnt_tmp(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab7_left--; return g_learnt_tmp[i]; }
DEF_WR_U(g_learnt_tmp,uint16_t,g_wr_ab7_left,g_learnt_tmp,(2048u))
static inline __attribute__((unused)) uint16_t rd_g_analyzed(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab7_left--; return g_analyzed[i]; }
DEF_WR_U(g_analyzed,uint16_t,g_wr_ab7_left,g_analyzed,(2048u))
static inline __attribute__((unused)) uint16_t rd_g_anl_stamp(uint32_t i) { if (g_trial_abort || g_rd_ab7_left == 0u || i >= (2048u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab7_left--; return g_anl_stamp[i]; }
DEF_WR_U(g_anl_stamp,uint16_t,g_wr_ab7_left,g_anl_stamp,(2048u))
static inline __attribute__((unused)) uint16_t rd_g_reason_lo(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_reason_lo[i]; }
DEF_WR_U(g_reason_lo,uint16_t,g_wr_ab10_left,g_reason_lo,(11520u))
static inline __attribute__((unused)) uint16_t rd_g_trail(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_trail[i]; }
DEF_WR_U(g_trail,uint16_t,g_wr_ab10_left,g_trail,(11520u))
static inline __attribute__((unused)) uint16_t rd_g_act(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_act[i]; }
DEF_WR_U(g_act,uint16_t,g_wr_ab10_left,g_act,(11520u))
static inline __attribute__((unused)) uint16_t rd_g_hpos(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_hpos[i]; }
DEF_WR_U(g_hpos,uint16_t,g_wr_ab10_left,g_hpos,(11520u))
static B3A uint32_t g_wc_vp4[4][8]; static uint32_t g_wc_vp4_tag[4], g_wc_vp4_age[4], g_wc_vp4_tick; static uint8_t g_wc_vp4_dirty[4];
static B3A uint32_t g_wc_vn4[4][8]; static uint32_t g_wc_vn4_tag[4], g_wc_vn4_age[4], g_wc_vn4_tick; static uint8_t g_wc_vn4_dirty[4];
static B3A uint32_t g_wc_vs4[4][8]; static uint32_t g_wc_vs4_tag[4], g_wc_vs4_age[4], g_wc_vs4_tick; static uint8_t g_wc_vs4_dirty[4];
static inline uint16_t rd_g_vmtf_prev(uint32_t i); static inline void wr_g_vmtf_prev(uint32_t i, uint16_t v);
static inline uint16_t rd_g_vmtf_next(uint32_t i); static inline void wr_g_vmtf_next(uint32_t i, uint16_t v);
static inline uint16_t rd_g_vmtf_stamp(uint32_t i); static inline void wr_g_vmtf_stamp(uint32_t i, uint16_t v);
static inline __attribute__((unused)) uint8_t rd_g_lc_meta(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= ((32766u + 1u))) { g_trial_abort = 1u; return (uint8_t)0; } g_rd_ab10_left--; return g_lc_meta[i]; }
DEF_WR_U(g_lc_meta,uint8_t,g_wr_ab10_left,g_lc_meta,((32766u + 1u)))
static inline __attribute__((unused)) uint16_t rd_g_bin_head(uint32_t i) { if (g_trial_abort || g_rd_ab11_left == 0u || i >= ((11520u << 1))) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab11_left--; return g_bin_head[i]; }
DEF_WR_U(g_bin_head,uint16_t,g_wr_ab11_left,g_bin_head,((11520u << 1)))
static inline __attribute__((unused)) lw_t rd_g_lw_head(uint32_t i) { if (g_trial_abort || g_rd_ab11_left == 0u || i >= ((11520u << 1))) { g_trial_abort = 1u; return (lw_t)0; } g_rd_ab11_left--; return g_lw_head[i]; }
static inline __attribute__((unused)) void wr_g_lw_head(uint32_t i, lw_t v) { if (g_trial_abort || g_wr_ab11_left == 0u || i >= ((11520u << 1))) { g_trial_abort = 1u; return; } g_wr_ab11_left--; g_lw_head[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_bin_other(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (16384u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_bin_other[i]; }
DEF_WR_U(g_bin_other,uint16_t,g_wr_ab10_left,g_bin_other,(16384u))
static inline __attribute__((unused)) uint16_t rd_g_bin_next(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (16384u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_bin_next[i]; }
DEF_WR_U(g_bin_next,uint16_t,g_wr_ab10_left,g_bin_next,(16384u))
static inline __attribute__((unused)) lw_t rd_g_lw_next(uint32_t i) { if (g_trial_abort || g_rd_ab12_left == 0u || i >= (65536u)) { g_trial_abort = 1u; return (lw_t)0; } g_rd_ab12_left--; return g_lw_next[i]; }
static inline __attribute__((unused)) void wr_g_lw_next(uint32_t i, lw_t v) { if (g_trial_abort || g_wr_ab12_left == 0u || i >= (65536u)) { g_trial_abort = 1u; return; } g_wr_ab12_left--; g_lw_next[i] = v; }
static inline __attribute__((unused)) uint16_t rd_g_lw_blit(uint32_t i) { if (g_trial_abort || g_rd_ab12_left == 0u || i >= (65536u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab12_left--; return g_lw_blit[i]; }
DEF_WR_U(g_lw_blit,uint16_t,g_wr_ab12_left,g_lw_blit,(65536u))
static inline __attribute__((unused)) uint16_t rd_g_vg_head(uint32_t i) { if (g_trial_abort || g_rd_ab10_left == 0u || i >= (11520u)) { g_trial_abort = 1u; return (uint16_t)0; } g_rd_ab10_left--; return g_vg_head[i]; }
DEF_WR_U(g_vg_head,uint16_t,g_wr_ab10_left,g_vg_head,(11520u))
static inline __attribute__((unused)) uint32_t rd_g_min_poison(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_min_poison[i]; }
DEF_WR_U(g_min_poison,uint32_t,g_wr_ab6_left,g_min_poison,((11520u >> 5)))
static inline __attribute__((unused)) uint32_t rd_g_min_rem(uint32_t i) { if (g_trial_abort || g_rd_ab6_left == 0u || i >= ((11520u >> 5))) { g_trial_abort = 1u; return (uint32_t)0; } g_rd_ab6_left--; return g_min_rem[i]; }
DEF_WR_U(g_min_rem,uint32_t,g_wr_ab6_left,g_min_rem,((11520u >> 5)))
static inline void div3_u32(uint32_t x, uint32_t *oq, uint32_t *or_) { uint32_t t = x + (x >> 2); t += t >> 4; t += t >> 8;
{ uint32_t q = t >> 2; uint32_t r = x - (q + (q << 1)); if (r >= 3u) { q++; r -= 3u; } if (r >= 3u) { q++; r -= 3u; } *oq = q; *or_ = r; }
} static inline void div5_u32(uint32_t x, uint32_t *oq, uint32_t *or_) { uint32_t t = x - (x >> 2); t += t >> 4; t += t >> 8;
{ uint32_t q = t >> 2; uint32_t r = x - ((q << 2) + q); if (r >= 5u) { q++; r -= 5u; } if (r >= 5u) { q++; r -= 5u; } *oq = q; *or_ = r; }
} static inline void div18_u32(uint32_t x, uint32_t *oq, uint32_t *or_) { uint32_t q9, r9; div3_u32(x >> 1, &q9, &r9); { uint32_t q = q9; uint32_t q3, r3; div3_u32(q9, &q3, &r3); q = q3;
{ uint32_t r = x - ((q << 4) + (q << 1)); if (r >= 18u) { q++; r -= 18u; } *oq = q; *or_ = r; }
} } static inline void div23_u32(uint32_t x, uint32_t *oq, uint32_t *or_) { uint32_t t = (x << 10) + (x << 8) + (x << 7) + (x << 4); uint32_t q = t >> 15; uint32_t r = x - ((q << 4) + (q << 2) + (q << 1) + q);
if (r >= 23u) { q++; r -= 23u; }
if (r >= 23u) { q++; r -= 23u; }
*oq = q; *or_ = r; } static inline void div48_u32(uint32_t x, uint32_t *oq, uint32_t *or_) { uint32_t q, r; div3_u32(x >> 4, &q, &r); *oq = q; *or_ = (r << 4) | (x & 15u); }
static inline uint32_t _opt_shl1_32(uint32_t s) { uint32_t x = 1u;
if (s & 1u) x <<= 1;
if (s & 2u) x <<= 2;
if (s & 4u) x <<= 4;
if (s & 8u) x <<= 8;
if (s & 16u) x <<= 16;
return x; } static uint32_t g_mp_dirty[12], g_mr_dirty[12]; static inline uint32_t w8_get_bits_c(const uint32_t w[8], uint32_t bitpos, uint32_t mask, uint32_t nbits) { uint32_t wi = bitpos >> 5, bo = bitpos & 31u;
uint32_t lo = (wi == 0u) ? w[0] : (wi == 1u) ? w[1] : (wi == 2u) ? w[2] : (wi == 3u) ? w[3] : (wi == 4u) ? w[4] : (wi == 5u) ? w[5] : (wi == 6u) ? w[6] : w[7];
uint32_t hi = (wi == 0u) ? w[1] : (wi == 1u) ? w[2] : (wi == 2u) ? w[3] : (wi == 3u) ? w[4] : (wi == 4u) ? w[5] : (wi == 5u) ? w[6] : (wi == 6u) ? w[7] : 0u; (void)nbits;
if (bo == 0u) return lo & mask;
{ uint32_t a = lo, b = hi, sh = bo, rsh = 32u - bo;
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
return (a | b) & mask; } } static inline void w8_set_bits_c(uint32_t w[8], uint32_t bitpos, uint32_t mask, uint32_t val) { uint32_t wi = bitpos >> 5, bo = bitpos & 31u; uint32_t v = val & mask;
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
} static inline uint32_t w8_get_u32(const uint32_t w[8], uint32_t wi) { uint32_t a0 = (wi & 1u) ? w[1] : w[0], a1 = (wi & 1u) ? w[3] : w[2]; uint32_t a2 = (wi & 1u) ? w[5] : w[4], a3 = (wi & 1u) ? w[7] : w[6];
uint32_t b0 = (wi & 2u) ? a1 : a0, b1 = (wi & 2u) ? a3 : a2; return (wi & 4u) ? b1 : b0; }
static inline void w8_set_u32(uint32_t w[8], uint32_t wi, uint32_t v) {
if (wi == 0u) w[0] = v; else if (wi == 1u) w[1] = v;
else if (wi == 2u) w[2] = v; else if (wi == 3u) w[3] = v;
else if (wi == 4u) w[4] = v; else if (wi == 5u) w[5] = v;
else if (wi == 6u) w[6] = v; else w[7] = v;
} static inline void w8_load(uint32_t dst[8], const uint32_t src[8]) { dst[0]=src[0]; dst[1]=src[1]; dst[2]=src[2]; dst[3]=src[3]; dst[4]=src[4]; dst[5]=src[5]; dst[6]=src[6]; dst[7]=src[7]; }
static inline void w8_store(uint32_t dst[8], const uint32_t src[8]) { dst[0]=src[0]; dst[1]=src[1]; dst[2]=src[2]; dst[3]=src[3]; dst[4]=src[4]; dst[5]=src[5]; dst[6]=src[6]; dst[7]=src[7]; }
static uint32_t g_wc_as_tag, g_wc_as[8]; static uint8_t g_wc_as_dirty;
static uint32_t g_wc_tr0_tag, g_wc_tr0[8]; static uint8_t g_wc_tr0_dirty;
static uint32_t g_wc_tr1_tag, g_wc_tr1[8]; static uint8_t g_wc_tr1_dirty;
static uint32_t g_wc_vh_tag; static uint32_t g_wc_ih_tag, g_wc_ih[8]; static uint8_t g_wc_ih_dirty;
static uint32_t g_wc_bh_tag, g_wc_bh[8]; static uint8_t g_wc_bh_dirty;
static uint32_t g_wc_lv_tag, g_wc_lv[8]; static uint8_t g_wc_lv_dirty;
static uint32_t g_wc_rs_tag, g_wc_rs[8]; static uint8_t g_wc_rs_dirty;
static uint32_t g_wc_lc_tag, g_wc_lc_w0, g_wc_lc_w1, g_wc_lc_w2, g_wc_lc_w3, g_wc_lc_w4, g_wc_lc_w5, g_wc_lc_w6, g_wc_lc_w7;
static uint8_t g_wc_lc_dirty; static uint32_t g_wc_lw_tag, g_wc_lw_w0, g_wc_lw_w1, g_wc_lw_w2, g_wc_lw_w3, g_wc_lw_w4, g_wc_lw_w5, g_wc_lw_w6, g_wc_lw_w7;
static uint8_t g_wc_lw_dirty, g_wc_mru; static uint32_t g_wc_l2_tag, g_wc_l2_w0, g_wc_l2_w1, g_wc_l2_w2, g_wc_l2_w3, g_wc_l2_w4, g_wc_l2_w5, g_wc_l2_w6, g_wc_l2_w7;
static uint8_t g_wc_l2_dirty; static uint32_t g_wc_l3_tag, g_wc_l3_w0, g_wc_l3_w1, g_wc_l3_w2, g_wc_l3_w3, g_wc_l3_w4, g_wc_l3_w5, g_wc_l3_w6, g_wc_l3_w7;
static uint8_t g_wc_l3_dirty; static uint32_t g_wc_age0, g_wc_age1, g_wc_age2, g_wc_age3, g_wc_tick;
static uint32_t g_wc_vg_tag; static uint64_t g_rd_ab3_left, g_wr_ab3_left;
static uint64_t g_rd_ab4_left, g_wr_ab4_left; static uint64_t g_rd_ab5_left, g_wr_ab5_left;
static uint64_t g_wc_ab2_rd_left, g_wc_ab2_wr_left; static uint64_t g_wc_ab3_rd_left, g_wc_ab3_wr_left;
static uint64_t g_ge_x2_left;
static inline int dec_ge_x2(void) { if (g_trial_abort || g_ge_x2_left == 0ULL) { g_trial_abort = 1u; return 0; } g_ge_x2_left--; return 1; }
static uint64_t g_ge_a2_left;
static inline int dec_ge_a2(void) { if (g_trial_abort || g_ge_a2_left == 0ULL) { g_trial_abort = 1u; return 0; } g_ge_a2_left--; return 1; }
static uint64_t g_ge_x4lm_left;
static inline int dec_ge_x4lm(void) { if (g_trial_abort || g_ge_x4lm_left == 0ULL) { g_trial_abort = 1u; return 0; } g_ge_x4lm_left--; return 1; }
static uint64_t g_ge_fa_left;
static inline int dec_ge_fa(void) { if (g_trial_abort || g_ge_fa_left == 0ULL) { g_trial_abort = 1u; return 0; } g_ge_fa_left--; return 1; }
static uint64_t g_cdcl_iter_left;
static inline int dec_cdcl_iter(void) { if (g_trial_abort || g_cdcl_iter_left == 0ULL) { g_trial_abort = 1u; return 0; } g_cdcl_iter_left--; return 1; }
static uint64_t g_lw_step_left;
static inline int dec_lw_step(void) { if (g_trial_abort || g_lw_step_left == 0ULL) { g_trial_abort = 1u; return 0; } g_lw_step_left--; return 1; }
static uint64_t g_rl_pin_step_left;
static inline int dec_rl_pin_step(void) { if (g_trial_abort || g_rl_pin_step_left == 0ULL) { g_trial_abort = 1u; return 0; } g_rl_pin_step_left--; return 1; }
static uint64_t g_rl_scan_left;
static inline int dec_rl_scan(void) { if (g_trial_abort || g_rl_scan_left == 0ULL) { g_trial_abort = 1u; return 0; } g_rl_scan_left--; return 1; }
static uint64_t g_rl_wscan_left;
static inline int dec_rl_wscan(void) { if (g_trial_abort || g_rl_wscan_left == 0ULL) { g_trial_abort = 1u; return 0; } g_rl_wscan_left--; return 1; }
static uint64_t g_add_bin_left;
static inline int dec_add_bin(void) { if (g_trial_abort || g_add_bin_left == 0ULL) { g_trial_abort = 1u; return 0; } g_add_bin_left--; return 1; }
static uint64_t g_lr_wstep_left;
static inline int dec_lr_wstep(void) { if (g_trial_abort || g_lr_wstep_left == 0ULL) { g_trial_abort = 1u; return 0; } g_lr_wstep_left--; return 1; }
static uint64_t g_rl_att_left;
static inline int dec_rl_att(void) { if (g_trial_abort || g_rl_att_left == 0ULL) { g_trial_abort = 1u; return 0; } g_rl_att_left--; return 1; }
static uint64_t g_sl_wstep_left;
static inline int dec_sl_wstep(void) { if (g_trial_abort || g_sl_wstep_left == 0ULL) { g_trial_abort = 1u; return 0; } g_sl_wstep_left--; return 1; }
static uint64_t g_vmtf_step_left;
static inline int dec_vmtf_step(void) { if (g_trial_abort || g_vmtf_step_left == 0ULL) { g_trial_abort = 1u; return 0; } g_vmtf_step_left--; return 1; }
static uint64_t g_enq_sub_left;
static inline int dec_enq_sub(void) { if (g_trial_abort || g_enq_sub_left == 0ULL) { g_trial_abort = 1u; return 0; } g_enq_sub_left--; return 1; }
static uint64_t g_ac_scan_left;
static inline int dec_ac_scan(void) { if (g_trial_abort || g_ac_scan_left == 0ULL) { g_trial_abort = 1u; return 0; } g_ac_scan_left--; return 1; }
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
static inline uint16_t wc256_get_u16(uint32_t w0, uint32_t w1, uint32_t w2, uint32_t w3, uint32_t w4, uint32_t w5, uint32_t w6, uint32_t w7, uint32_t lane) { uint32_t a0 = (lane & 2u) ? w1 : w0;
uint32_t a1 = (lane & 2u) ? w3 : w2; uint32_t a2 = (lane & 2u) ? w5 : w4; uint32_t a3 = (lane & 2u) ? w7 : w6; uint32_t b0 = (lane & 4u) ? a1 : a0; uint32_t b1 = (lane & 4u) ? a3 : a2; uint32_t c = (lane & 8u) ? b1 : b0;
return (uint16_t)((lane & 1u) ? (c >> 16) : (c & 0xFFFFu)); }
static inline void wc256_set_u16(uint32_t *w0, uint32_t *w1, uint32_t *w2, uint32_t *w3, uint32_t *w4, uint32_t *w5, uint32_t *w6, uint32_t *w7, uint32_t lane, uint16_t v) { uint32_t hi_sel = lane & 1u, s = lane >> 1;
uint32_t mask = hi_sel ? 0x0000FFFFu : 0xFFFF0000u; uint32_t val = hi_sel ? ((uint32_t)v << 16) : (uint32_t)v; uint32_t a0 = (s & 1u) ? *w1 : *w0, a1 = (s & 1u) ? *w3 : *w2;
uint32_t a2 = (s & 1u) ? *w5 : *w4, a3 = (s & 1u) ? *w7 : *w6; uint32_t b0 = (s & 2u) ? a1 : a0, b1 = (s & 2u) ? a3 : a2; uint32_t c = (s & 4u) ? b1 : b0; uint32_t nv = (c & mask) | val;
*w0 = (s == 0u) ? nv : *w0; *w1 = (s == 1u) ? nv : *w1; *w2 = (s == 2u) ? nv : *w2; *w3 = (s == 3u) ? nv : *w3; *w4 = (s == 4u) ? nv : *w4; *w5 = (s == 5u) ? nv : *w5;
*w6 = (s == 6u) ? nv : *w6; *w7 = (s == 7u) ? nv : *w7; }
static inline void wc_lc_reset(void); static inline void wc_lc_flush(void); static inline void wc_lw_flush(void); static inline void wc_l2_flush(void); static inline void wc_l3_flush(void); static inline uint16_t rd_g_lc_pool(uint32_t i);
static inline void wc_c3_flush(void) {
if (g_wc_c3_dirty && g_wc_c3_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab11_left == 0u || g_wc_c3_tag >= 1640u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--; w8_store(g_lc3[g_wc_c3_tag], g_wc_c3); g_wc_c3_dirty = 0u; } }
static inline void wc_c4_flush(void) {
if (g_wc_c4_dirty && g_wc_c4_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab11_left == 0u || g_wc_c4_tag >= 2048u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--; w8_store(g_lc4[g_wc_c4_tag], g_wc_c4); g_wc_c4_dirty = 0u; } }
static inline void wc_c3w_flush(void) {
if (g_wc_c3w_dirty && g_wc_c3w_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab7_left == 0u || g_wc_c3w_tag >= ((8192u + 63u) >> 6)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; w8_store(g_lc3_wp[g_wc_c3w_tag], g_wc_c3w); g_wc_c3w_dirty = 0u; } }
static inline void wc_c4w_flush(void) {
if (g_wc_c4w_dirty && g_wc_c4w_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab7_left == 0u || g_wc_c4w_tag >= ((8192u + 63u) >> 6)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; w8_store(g_lc4_wp[g_wc_c4w_tag], g_wc_c4w); g_wc_c4w_dirty = 0u; } }
static inline void wc_c5o_flush(void) {
if (g_wc_c5o_dirty && g_wc_c5o_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_c5o_tag << 3, k;
if (g_trial_abort || g_wr_ab11_left == 0u || ob + 7u >= ((16383u + 15u) & ~15u)) { g_trial_abort = 1u; return; }
g_wr_ab11_left--;
for (k = 0u; k < 8u; k++) g_lc5_off[ob + k] = g_wc_c5o[k];
g_wc_c5o_dirty = 0u; } } static inline void wc_c5w_flush(void) {
if (g_wc_c5w_dirty && g_wc_c5w_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_c5w_tag << 4, k;
if (g_trial_abort || g_wr_ab10_left == 0u || ob + 15u >= ((16383u + 15u) & ~15u)) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_lc5_wp[ob+(k<<1)]=(uint16_t)(g_wc_c5w[k]&0xFFFFu); g_lc5_wp[ob+(k<<1)+1u]=(uint16_t)(g_wc_c5w[k]>>16); }
g_wc_c5w_dirty = 0u; } } static inline void lc3_rd(uint32_t s, uint16_t *l0, uint16_t *l1, uint16_t *l2) { uint32_t wi, lane, bp; div5_u32(s, &wi, &lane);
if (g_wc_c3_tag != wi) {
wc_c3_flush();
if (g_trial_abort || wi >= 1640u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; *l0=*l1=*l2=0u; return; }
g_rd_ab11_left--; w8_load(g_wc_c3, g_lc3[wi]); g_wc_c3_tag = wi; } bp = (lane << 5) + (lane << 3) + (lane << 2) + lane; *l0 = (uint16_t)w8_get_bits_c(g_wc_c3, bp, 0x7FFFu, 15u);
*l1 = (uint16_t)w8_get_bits_c(g_wc_c3, bp + 15u, 0x7FFFu, 15u); *l2 = (uint16_t)w8_get_bits_c(g_wc_c3, bp + 30u, 0x7FFFu, 15u); }
static inline void lc3_wr(uint32_t s, uint16_t l0, uint16_t l1, uint16_t l2) { uint32_t wi, lane, bp; div5_u32(s, &wi, &lane);
if (g_wc_c3_tag != wi) {
wc_c3_flush();
if (g_trial_abort || wi >= 1640u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab11_left--; w8_load(g_wc_c3, g_lc3[wi]); g_wc_c3_tag = wi; } bp = (lane << 5) + (lane << 3) + (lane << 2) + lane; w8_set_bits_c(g_wc_c3, bp, 0x7FFFu, l0); w8_set_bits_c(g_wc_c3, bp + 15u, 0x7FFFu, l1);
w8_set_bits_c(g_wc_c3, bp + 30u, 0x7FFFu, l2); g_wc_c3_dirty = 1u; }
static inline void lc4_rd(uint32_t s, uint32_t *is3, uint16_t *l0, uint16_t *l1, uint16_t *l2, uint16_t *l3) { uint32_t wi = s >> 2, lane = s & 3u, bp;
if (g_wc_c4_tag != wi) {
wc_c4_flush();
if (g_trial_abort || wi >= 2048u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; *is3=0u; *l0=*l1=*l2=*l3=0u; return; }
g_rd_ab11_left--; w8_load(g_wc_c4, g_lc4[wi]); g_wc_c4_tag = wi; } bp = (lane << 6) - (lane << 1) - lane; *l0 = (uint16_t)w8_get_bits_c(g_wc_c4, bp, 0x7FFFu, 15u);
*l1 = (uint16_t)w8_get_bits_c(g_wc_c4, bp + 15u, 0x7FFFu, 15u); *l2 = (uint16_t)w8_get_bits_c(g_wc_c4, bp + 30u, 0x7FFFu, 15u); *l3 = (uint16_t)w8_get_bits_c(g_wc_c4, bp + 45u, 0x7FFFu, 15u);
*is3 = w8_get_bits_c(g_wc_c4, bp + 60u, 1u, 1u); } static inline void lc4_wr(uint32_t s, uint32_t is3, uint16_t l0, uint16_t l1, uint16_t l2, uint16_t l3) { uint32_t wi = s >> 2, lane = s & 3u, bp;
if (g_wc_c4_tag != wi) {
wc_c4_flush();
if (g_trial_abort || wi >= 2048u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab11_left--; w8_load(g_wc_c4, g_lc4[wi]); g_wc_c4_tag = wi; } bp = (lane << 6) - (lane << 1) - lane; w8_set_bits_c(g_wc_c4, bp, 0x7FFFu, l0); w8_set_bits_c(g_wc_c4, bp + 15u, 0x7FFFu, l1);
w8_set_bits_c(g_wc_c4, bp + 30u, 0x7FFFu, l2); w8_set_bits_c(g_wc_c4, bp + 45u, 0x7FFFu, l3); w8_set_bits_c(g_wc_c4, bp + 60u, 1u, is3 ? 1u : 0u); g_wc_c4_dirty = 1u; }
static inline uint32_t lc3_wp_rd(uint32_t s) { uint32_t wi = s >> 6;
if (g_wc_c3w_tag != wi) {
wc_c3w_flush();
if (g_trial_abort || wi >= ((8192u + 63u) >> 6) || g_rd_ab7_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab7_left--; w8_load(g_wc_c3w, g_lc3_wp[wi]); g_wc_c3w_tag = wi; } return w8_get_bits_c(g_wc_c3w, (s & 63u) << 2, 0xFu, 4u); }
static inline void lc3_wp_wr(uint32_t s, uint32_t v) { uint32_t wi = s >> 6;
if (g_wc_c3w_tag != wi) { (void)lc3_wp_rd(s); if (g_trial_abort) return; }
w8_set_bits_c(g_wc_c3w, (s & 63u) << 2, 0xFu, v); g_wc_c3w_dirty = 1u; }
static inline uint32_t lc4_wp_rd(uint32_t s) { uint32_t wi = s >> 6;
if (g_wc_c4w_tag != wi) {
wc_c4w_flush();
if (g_trial_abort || wi >= ((8192u + 63u) >> 6) || g_rd_ab7_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab7_left--; w8_load(g_wc_c4w, g_lc4_wp[wi]); g_wc_c4w_tag = wi; } return w8_get_bits_c(g_wc_c4w, (s & 63u) << 2, 0xFu, 4u); }
static inline void lc4_wp_wr(uint32_t s, uint32_t v) { uint32_t wi = s >> 6;
if (g_wc_c4w_tag != wi) { (void)lc4_wp_rd(s); if (g_trial_abort) return; }
w8_set_bits_c(g_wc_c4w, (s & 63u) << 2, 0xFu, v); g_wc_c4w_dirty = 1u; }
static inline lc5o_t lc5_off_rd(uint32_t s) { uint32_t wi = s >> 3;
if (g_wc_c5o_tag != wi) {
uint32_t base = wi << 3, k; wc_c5o_flush();
if (g_trial_abort || base + 7u >= ((16383u + 15u) & ~15u) || g_rd_ab11_left == 0u) { g_trial_abort = 1u; return 0xFFFFFFFFu; }
g_rd_ab11_left--;
for (k = 0u; k < 8u; k++) g_wc_c5o[k] = g_lc5_off[base + k];
g_wc_c5o_tag = wi; } return w8_get_u32(g_wc_c5o, s & 7u); } static inline void lc5_off_wr(uint32_t s, lc5o_t v) { uint32_t wi = s >> 3;
if (g_wc_c5o_tag != wi) { (void)lc5_off_rd(s); if (g_trial_abort) return; }
w8_set_u32(g_wc_c5o, s & 7u, v); g_wc_c5o_dirty = 1u; } static inline uint16_t lc5_wp_rd(uint32_t s) { uint32_t wi = s >> 4;
if (g_wc_c5w_tag != wi) {
uint32_t base = wi << 4, k; wc_c5w_flush();
if (g_trial_abort || base + 15u >= ((16383u + 15u) & ~15u) || g_rd_ab10_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab10_left--;
for (k = 0u; k < 8u; k++) g_wc_c5w[k] = (uint32_t)g_lc5_wp[base+(k<<1)] | ((uint32_t)g_lc5_wp[base+(k<<1)+1u] << 16);
g_wc_c5w_tag = wi; } return wc256_get_u16(g_wc_c5w[0],g_wc_c5w[1],g_wc_c5w[2],g_wc_c5w[3],g_wc_c5w[4],g_wc_c5w[5],g_wc_c5w[6],g_wc_c5w[7], s & 15u); }
static inline void lc5_wp_wr(uint32_t s, uint16_t v) { uint32_t wi = s >> 4;
if (g_wc_c5w_tag != wi) { (void)lc5_wp_rd(s); if (g_trial_abort) return; }
wc256_set_u16(&g_wc_c5w[0],&g_wc_c5w[1],&g_wc_c5w[2],&g_wc_c5w[3],&g_wc_c5w[4],&g_wc_c5w[5],&g_wc_c5w[6],&g_wc_c5w[7], s & 15u, v); g_wc_c5w_dirty = 1u; }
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
} g_trial_abort = 1u; return max_len + 1u; } } static inline void lc_all_flush(void) { wc_lc_flush(); wc_lw_flush(); wc_l2_flush(); wc_l3_flush();
wc_c3_flush(); wc_c4_flush(); wc_c3w_flush(); wc_c4w_flush(); wc_c5o_flush(); wc_c5w_flush(); }
static inline void lc_all_reset(void) { wc_lc_reset(); g_wc_c3_tag=0xFFFFFFFFu; g_wc_c3_dirty=0u; g_wc_c4_tag=0xFFFFFFFFu; g_wc_c4_dirty=0u; g_wc_c3w_tag=0xFFFFFFFFu; g_wc_c3w_dirty=0u;
g_wc_c4w_tag=0xFFFFFFFFu; g_wc_c4w_dirty=0u; g_wc_c5o_tag=0xFFFFFFFFu; g_wc_c5o_dirty=0u; g_wc_c5w_tag=0xFFFFFFFFu; g_wc_c5w_dirty=0u; }
static inline int get_lw_has(uint32_t l) { uint32_t wi = l >> 5, widx = wi >> 3;
if (g_trial_abort || wi >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
if (g_wc_lhas_tag != widx) {
uint32_t base = widx << 3, k;
if (g_wc_lhas_dirty && g_wc_lhas_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_lhas_tag << 3;
if (g_wr_ab7_left == 0u || ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
g_wr_ab7_left--; for (k = 0u; k < 8u; k++) g_lw_has[ob + k] = g_wc_lhas[k];
g_wc_lhas_dirty = 0u; }
if (g_rd_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
g_rd_ab7_left--; for (k = 0u; k < 8u; k++) g_wc_lhas[k] = g_lw_has[base + k];
g_wc_lhas_tag = widx; } return (w8_get_u32(g_wc_lhas, wi & 7u) & _opt_shl1_32(l & 31u)) != 0u; }
static inline void set_lw_has(uint32_t l, int val) { uint32_t wi = l >> 5, widx = wi >> 3, bit = _opt_shl1_32(l & 31u), cur, nv;
if (g_wc_lhas_tag != widx) { (void)get_lw_has(l); if (g_trial_abort) return; }
cur = w8_get_u32(g_wc_lhas, wi & 7u); nv = val ? (cur | bit) : (cur & ~bit);
if (nv != cur) { w8_set_u32(g_wc_lhas, wi & 7u, nv); g_wc_lhas_dirty = 1u; }
}
/* === v10.10 L1 cache helpers (exact ab bank billing on every data/tag/backing op) === */
#define DEF_L1_4W_U16(P, ARR, T, RD_B, WR_B, LIM) \
static inline void l1_##P##_reset(void) { \
uint32_t _s; for (_s = 0u; _s < 512u; _s++) { if (g_wr_ab6_left < 2u) { g_trial_abort = 1u; return; } g_wr_ab6_left -= 2u; g_l1_##P##_t0[_s] = 0x3FFF3FFFu; g_l1_##P##_t1[_s] = 0x3FFF3FFFu; } \
} \
static void l1_##P##_rd_line(uint32_t wi, uint32_t dst[8]) { \
uint32_t s = wi & 511u, te0, te1, t0, t1, t2, t3, d0, d1, d2, d3, p0, p1, p2, b = s << 3, k, vic, vt, vd; \
if (g_trial_abort || g_rd_ab6_left < 2u) { g_trial_abort = 1u; return; } \
g_rd_ab6_left -= 2u; te0 = g_l1_##P##_t0[s]; te1 = g_l1_##P##_t1[s]; \
t0 = te0 & 0x3FFFu; d0 = (te0 >> 14) & 1u; p0 = (te0 >> 15) & 1u; t1 = (te0 >> 16) & 0x3FFFu; d1 = (te0 >> 30) & 1u; p1 = (te0 >> 31) & 1u; \
t2 = te1 & 0x3FFFu; d2 = (te1 >> 14) & 1u; p2 = (te1 >> 15) & 1u; t3 = (te1 >> 16) & 0x3FFFu; d3 = (te1 >> 30) & 1u; \
if (t0 == wi) { \
if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; \
for (k = 0u; k < 8u; k++) dst[k] = g_l1_##P##_d0[b + k]; \
if (p0 == 0u || p1 == 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t0[s] = te0 | 0x80008000u; } \
return; } \
if (t1 == wi) { \
if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; \
for (k = 0u; k < 8u; k++) dst[k] = g_l1_##P##_d1[b + k]; \
if (p0 == 0u || p1 != 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t0[s] = (te0 | 0x8000u) & ~0x80000000u; } \
return; } \
if (t2 == wi) { \
if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; \
for (k = 0u; k < 8u; k++) dst[k] = g_l1_##P##_d2[b + k]; \
if (p0 != 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t0[s] = te0 & ~0x8000u; } \
if (p2 == 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t1[s] = te1 | 0x8000u; } \
return; } \
if (t3 == wi) { \
if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; \
for (k = 0u; k < 8u; k++) dst[k] = g_l1_##P##_d3[b + k]; \
if (p0 != 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t0[s] = te0 & ~0x8000u; } \
if (p2 != 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t1[s] = te1 & ~0x8000u; } \
return; } \
if (t0 == 0x3FFFu) vic = 0u; else if (t1 == 0x3FFFu) vic = 1u; else if (t2 == 0x3FFFu) vic = 2u; else if (t3 == 0x3FFFu) vic = 3u; \
else vic = (p0 == 0u) ? p1 : (2u + p2); \
vt = (vic == 0u) ? t0 : (vic == 1u) ? t1 : (vic == 2u) ? t2 : t3; \
vd = (vic == 0u) ? d0 : (vic == 1u) ? d1 : (vic == 2u) ? d2 : d3; \
if (vd && vt != 0x3FFFu) { \
uint32_t _ev[8]; if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; \
if (vic == 0u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d0[b + k]; } \
else if (vic == 1u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d1[b + k]; } \
else if (vic == 2u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d2[b + k]; } \
else { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d3[b + k]; } \
if (WR_B == 0u || ((vt) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (vt) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } \
} \
if (RD_B == 0u || ((wi) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
RD_B--; \
{ uint32_t _bk = (wi) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) (dst)[_kk] = (uint32_t)ARR[_bk + (_kk << 1)] | ((uint32_t)ARR[_bk + (_kk << 1) + 1u] << 16); } \
if (g_wr_ab9_left == 0u || g_wr_ab6_left < 2u) { g_trial_abort = 1u; return; } \
g_wr_ab9_left--; \
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_##P##_d0[b + k] = dst[k]; g_wr_ab6_left--; g_l1_##P##_t0[s] = (wi & 0x3FFFu) | 0x80008000u | ((t1 | (d1 << 14)) << 16); } \
else if (vic == 1u) { for (k = 0u; k < 8u; k++) g_l1_##P##_d1[b + k] = dst[k]; g_wr_ab6_left--; g_l1_##P##_t0[s] = (t0 | (d0 << 14) | 0x8000u) | ((wi & 0x3FFFu) << 16); } \
else if (vic == 2u) { for (k = 0u; k < 8u; k++) g_l1_##P##_d2[b + k] = dst[k]; g_wr_ab6_left -= 2u; g_l1_##P##_t0[s] = te0 & ~0x8000u; g_l1_##P##_t1[s] = (wi & 0x3FFFu) | 0x8000u | ((t3 | (d3 << 14)) << 16); } \
else { for (k = 0u; k < 8u; k++) g_l1_##P##_d3[b + k] = dst[k]; g_wr_ab6_left -= 2u; g_l1_##P##_t0[s] = te0 & ~0x8000u; g_l1_##P##_t1[s] = (t2 | (d2 << 14)) | ((wi & 0x3FFFu) << 16); } \
} \
static void l1_##P##_wr_line(uint32_t wi, const uint32_t src[8]) { \
uint32_t s = wi & 511u, te0, te1, t0, t1, t2, t3, d0, d1, d2, d3, p0, p1, p2, b = s << 3, k, vic, vt, vd; \
if (g_trial_abort || g_rd_ab6_left < 2u) { g_trial_abort = 1u; return; } \
g_rd_ab6_left -= 2u; te0 = g_l1_##P##_t0[s]; te1 = g_l1_##P##_t1[s]; \
t0 = te0 & 0x3FFFu; d0 = (te0 >> 14) & 1u; p0 = (te0 >> 15) & 1u; t1 = (te0 >> 16) & 0x3FFFu; d1 = (te0 >> 30) & 1u; p1 = (te0 >> 31) & 1u; \
t2 = te1 & 0x3FFFu; d2 = (te1 >> 14) & 1u; p2 = (te1 >> 15) & 1u; t3 = (te1 >> 16) & 0x3FFFu; d3 = (te1 >> 30) & 1u; \
if (t0 == wi) { \
if (g_wr_ab9_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab9_left--; \
for (k = 0u; k < 8u; k++) g_l1_##P##_d0[b + k] = src[k]; \
if (!d0 || p0 == 0u || p1 == 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t0[s] = te0 | 0x4000u | 0x80008000u; } \
return; } \
if (t1 == wi) { \
if (g_wr_ab9_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab9_left--; \
for (k = 0u; k < 8u; k++) g_l1_##P##_d1[b + k] = src[k]; \
if (!d1 || p0 == 0u || p1 != 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t0[s] = (te0 | 0x40000000u | 0x8000u) & ~0x80000000u; } \
return; } \
if (t2 == wi) { \
if (g_wr_ab9_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab9_left--; \
for (k = 0u; k < 8u; k++) g_l1_##P##_d2[b + k] = src[k]; \
if (p0 != 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t0[s] = te0 & ~0x8000u; } \
if (!d2 || p2 == 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t1[s] = te1 | 0x4000u | 0x8000u; } \
return; } \
if (t3 == wi) { \
if (g_wr_ab9_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab9_left--; \
for (k = 0u; k < 8u; k++) g_l1_##P##_d3[b + k] = src[k]; \
if (p0 != 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t0[s] = te0 & ~0x8000u; } \
if (!d3 || p2 != 0u) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t1[s] = (te1 | 0x40000000u) & ~0x8000u; } \
return; } \
if (t0 == 0x3FFFu) vic = 0u; else if (t1 == 0x3FFFu) vic = 1u; else if (t2 == 0x3FFFu) vic = 2u; else if (t3 == 0x3FFFu) vic = 3u; \
else vic = (p0 == 0u) ? p1 : (2u + p2); \
vt = (vic == 0u) ? t0 : (vic == 1u) ? t1 : (vic == 2u) ? t2 : t3; \
vd = (vic == 0u) ? d0 : (vic == 1u) ? d1 : (vic == 2u) ? d2 : d3; \
if (vd && vt != 0x3FFFu) { \
uint32_t _ev[8]; if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; \
if (vic == 0u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d0[b + k]; } \
else if (vic == 1u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d1[b + k]; } \
else if (vic == 2u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d2[b + k]; } \
else { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d3[b + k]; } \
if (WR_B == 0u || ((vt) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (vt) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } \
} \
if (g_wr_ab9_left == 0u || g_wr_ab6_left < 2u) { g_trial_abort = 1u; return; } \
g_wr_ab9_left--; \
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_##P##_d0[b + k] = src[k]; g_wr_ab6_left--; g_l1_##P##_t0[s] = (wi & 0x3FFFu) | 0x4000u | 0x80008000u | ((t1 | (d1 << 14)) << 16); } \
else if (vic == 1u) { for (k = 0u; k < 8u; k++) g_l1_##P##_d1[b + k] = src[k]; g_wr_ab6_left--; g_l1_##P##_t0[s] = (t0 | (d0 << 14) | 0x8000u) | (((wi & 0x3FFFu) | 0x4000u) << 16); } \
else if (vic == 2u) { for (k = 0u; k < 8u; k++) g_l1_##P##_d2[b + k] = src[k]; g_wr_ab6_left -= 2u; g_l1_##P##_t0[s] = te0 & ~0x8000u; g_l1_##P##_t1[s] = (wi & 0x3FFFu) | 0x4000u | 0x8000u | ((t3 | (d3 << 14)) << 16); } \
else { for (k = 0u; k < 8u; k++) g_l1_##P##_d3[b + k] = src[k]; g_wr_ab6_left -= 2u; g_l1_##P##_t0[s] = te0 & ~0x8000u; g_l1_##P##_t1[s] = (t2 | (d2 << 14)) | (((wi & 0x3FFFu) | 0x4000u) << 16); } \
} \
static void l1_##P##_flush(void) { \
uint32_t s, k, _ev[8]; for (s = 0u; s < 512u; s++) { \
uint32_t te0, te1, t0, t1, t2, t3, d0, d1, d2, d3, b = s << 3; \
if (g_trial_abort || g_rd_ab6_left < 2u) { g_trial_abort = 1u; return; } \
g_rd_ab6_left -= 2u; te0 = g_l1_##P##_t0[s]; te1 = g_l1_##P##_t1[s]; \
t0 = te0 & 0x3FFFu; d0 = (te0 >> 14) & 1u; t1 = (te0 >> 16) & 0x3FFFu; d1 = (te0 >> 30) & 1u; \
t2 = te1 & 0x3FFFu; d2 = (te1 >> 14) & 1u; t3 = (te1 >> 16) & 0x3FFFu; d3 = (te1 >> 30) & 1u; \
if (d0 && t0 != 0x3FFFu) { if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d0[b + k]; if (WR_B == 0u || ((t0) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (t0) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } } \
if (d1 && t1 != 0x3FFFu) { if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d1[b + k]; if (WR_B == 0u || ((t1) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (t1) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } } \
if (d2 && t2 != 0x3FFFu) { if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d2[b + k]; if (WR_B == 0u || ((t2) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (t2) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } } \
if (d3 && t3 != 0x3FFFu) { if (g_rd_ab9_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab9_left--; for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d3[b + k]; if (WR_B == 0u || ((t3) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (t3) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } } \
if (d0 || d1) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t0[s] = te0 & ~0x40004000u; } \
if (d2 || d3) { if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--; g_l1_##P##_t1[s] = te1 & ~0x40004000u; } \
} }
DEF_L1_4W_U16(lwn, g_lw_next, lw_t, g_rd_ab12_left, g_wr_ab12_left, 65536u)
DEF_L1_4W_U16(lwb, g_lw_blit, uint16_t, g_rd_ab12_left, g_wr_ab12_left, 65536u)
DEF_L1_4W_U16(lc5p, g_lc5p, uint16_t, g_rd_ab13_left, g_wr_ab13_left, 131072u)
#define DEF_L1_2W256_U16(P, ARR, T, RD_B, WR_B, LIM) \
static inline void l1_##P##_reset(void) { \
uint32_t _s; for (_s = 0u; _s < 128u; _s++) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_##P##_t[_s] = 0x3FFF3FFFu; } \
} \
static void l1_##P##_rd_line(uint32_t wi, uint32_t dst[8]) { \
uint32_t s = wi & 127u, te, t0, t1, d0, d1, lru, b = s << 3, k, vic, vt, vd; \
if (g_trial_abort || g_rd_ab4_left == 0u) { g_trial_abort = 1u; return; } \
g_rd_ab4_left--; te = g_l1_##P##_t[s]; \
t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; lru = (te >> 15) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u; \
if (t0 == wi) { \
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--; \
for (k = 0u; k < 8u; k++) dst[k] = g_l1_##P##_d0[b + k]; \
if (lru == 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_##P##_t[s] = te | 0x8000u; } \
return; } \
if (t1 == wi) { \
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--; \
for (k = 0u; k < 8u; k++) dst[k] = g_l1_##P##_d1[b + k]; \
if (lru != 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_##P##_t[s] = te & ~0x8000u; } \
return; } \
vic = (t0 == 0x3FFFu) ? 0u : (t1 == 0x3FFFu) ? 1u : lru; \
vt = vic ? t1 : t0; vd = vic ? d1 : d0; \
if (vd && vt != 0x3FFFu) { \
uint32_t _ev[8]; if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--; \
if (vic == 0u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d0[b + k]; } else { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d1[b + k]; } \
if (WR_B == 0u || ((vt) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (vt) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } \
} \
if (RD_B == 0u || ((wi) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
RD_B--; \
{ uint32_t _bk = (wi) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) (dst)[_kk] = (uint32_t)ARR[_bk + (_kk << 1)] | ((uint32_t)ARR[_bk + (_kk << 1) + 1u] << 16); } \
if (g_wr_ab7_left == 0u || g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } \
g_wr_ab7_left--; g_wr_ab4_left--; \
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_##P##_d0[b + k] = dst[k]; g_l1_##P##_t[s] = (wi & 0x3FFFu) | 0x8000u | ((t1 | (d1 << 14)) << 16); } \
else { for (k = 0u; k < 8u; k++) g_l1_##P##_d1[b + k] = dst[k]; g_l1_##P##_t[s] = (t0 | (d0 << 14)) | ((wi & 0x3FFFu) << 16); } \
} \
static void l1_##P##_wr_line(uint32_t wi, const uint32_t src[8]) { \
uint32_t s = wi & 127u, te, t0, t1, d0, d1, lru, b = s << 3, k, vic, vt, vd; \
if (g_trial_abort || g_rd_ab4_left == 0u) { g_trial_abort = 1u; return; } \
g_rd_ab4_left--; te = g_l1_##P##_t[s]; \
t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; lru = (te >> 15) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u; \
if (t0 == wi) { \
if (g_wr_ab7_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab7_left--; \
for (k = 0u; k < 8u; k++) g_l1_##P##_d0[b + k] = src[k]; \
if (!d0 || lru == 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_##P##_t[s] = te | 0x4000u | 0x8000u; } \
return; } \
if (t1 == wi) { \
if (g_wr_ab7_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab7_left--; \
for (k = 0u; k < 8u; k++) g_l1_##P##_d1[b + k] = src[k]; \
if (!d1 || lru != 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_##P##_t[s] = (te | 0x40000000u) & ~0x8000u; } \
return; } \
vic = (t0 == 0x3FFFu) ? 0u : (t1 == 0x3FFFu) ? 1u : lru; \
vt = vic ? t1 : t0; vd = vic ? d1 : d0; \
if (vd && vt != 0x3FFFu) { \
uint32_t _ev[8]; if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--; \
if (vic == 0u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d0[b + k]; } else { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d1[b + k]; } \
if (WR_B == 0u || ((vt) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (vt) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } \
} \
if (g_wr_ab7_left == 0u || g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } \
g_wr_ab7_left--; g_wr_ab4_left--; \
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_##P##_d0[b + k] = src[k]; g_l1_##P##_t[s] = (wi & 0x3FFFu) | 0x4000u | 0x8000u | ((t1 | (d1 << 14)) << 16); } \
else { for (k = 0u; k < 8u; k++) g_l1_##P##_d1[b + k] = src[k]; g_l1_##P##_t[s] = (t0 | (d0 << 14)) | (((wi & 0x3FFFu) | 0x4000u) << 16); } \
} \
static void l1_##P##_flush(void) { \
uint32_t s, k, _ev[8]; for (s = 0u; s < 128u; s++) { \
uint32_t te, t0, t1, d0, d1, b = s << 3; \
if (g_trial_abort || g_rd_ab4_left == 0u) { g_trial_abort = 1u; return; } \
g_rd_ab4_left--; te = g_l1_##P##_t[s]; \
t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u; \
if (d0 && t0 != 0x3FFFu) { \
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--; \
for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d0[b + k]; \
if (WR_B == 0u || ((t0) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (t0) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } \
} \
if (d1 && t1 != 0x3FFFu) { \
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--; \
for (k = 0u; k < 8u; k++) _ev[k] = g_l1_##P##_d1[b + k]; \
if (WR_B == 0u || ((t1) << 4) + 15u >= LIM) { g_trial_abort = 1u; return; } \
WR_B--; \
{ uint32_t _bk = (t1) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) { ARR[_bk + (_kk << 1)] = (T)((_ev)[_kk] & 0xFFFFu); ARR[_bk + (_kk << 1) + 1u] = (T)((_ev)[_kk] >> 16); } } \
} \
if (d0 || d1) { \
if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; \
g_l1_##P##_t[s] = te & ~0x40004000u; \
} } }
#define DEF_L1_2W256_RO(P, ARR, RD_B, LIM) \
static inline void l1_##P##_reset(void) { \
uint32_t _s; for (_s = 0u; _s < 128u; _s++) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_##P##_t[_s] = 0x3FFF3FFFu; } \
} \
static void l1_##P##_rd_line(uint32_t wi, uint32_t dst[8]) { \
uint32_t s = wi & 127u, te, t0, t1, d0, d1, lru, b = s << 3, k, vic, vt, vd; \
if (g_trial_abort || g_rd_ab4_left == 0u) { g_trial_abort = 1u; return; } \
g_rd_ab4_left--; te = g_l1_##P##_t[s]; \
t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; lru = (te >> 15) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u; \
if (t0 == wi) { \
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--; \
for (k = 0u; k < 8u; k++) dst[k] = g_l1_##P##_d0[b + k]; \
if (lru == 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_##P##_t[s] = te | 0x8000u; } \
return; } \
if (t1 == wi) { \
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--; \
for (k = 0u; k < 8u; k++) dst[k] = g_l1_##P##_d1[b + k]; \
if (lru != 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_##P##_t[s] = te & ~0x8000u; } \
return; } \
vic = (t0 == 0x3FFFu) ? 0u : (t1 == 0x3FFFu) ? 1u : lru; \
vt = 0u; vd = 0u; (void)vt; (void)vd; \
if (RD_B == 0u || (wi) >= LIM) { g_trial_abort = 1u; return; } \
RD_B--; w8_load(dst, ARR[wi]); \
if (g_wr_ab7_left == 0u || g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } \
g_wr_ab7_left--; g_wr_ab4_left--; \
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_##P##_d0[b + k] = dst[k]; g_l1_##P##_t[s] = (wi & 0x3FFFu) | 0x8000u | ((t1 | (d1 << 14)) << 16); } \
else { for (k = 0u; k < 8u; k++) g_l1_##P##_d1[b + k] = dst[k]; g_l1_##P##_t[s] = (t0 | (d0 << 14)) | ((wi & 0x3FFFu) << 16); } \
}
DEF_L1_2W256_U16(lwh, g_lw_head, lw_t, g_rd_ab11_left, g_wr_ab11_left, 23040u)
static inline void l1_vg14_reset(void) {
uint32_t _s; for (_s = 0u; _s < 128u; _s++) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_vg14_t[_s] = 0x3FFF3FFFu; }
} static void l1_vg14_rd_line(uint32_t wi, uint32_t dst[8]) { uint32_t s = wi & 127u, te, t0, t1, d0, d1, lru, b = s << 3, k, vic, vt, vd;
if (g_trial_abort || g_rd_ab4_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab4_left--; te = g_l1_vg14_t[s]; t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; lru = (te >> 15) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u;
if (t0 == wi) {
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
for (k = 0u; k < 8u; k++) dst[k] = g_l1_vg14_d0[b + k];
if (lru == 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_vg14_t[s] = te | 0x8000u; }
return; }
if (t1 == wi) {
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
for (k = 0u; k < 8u; k++) dst[k] = g_l1_vg14_d1[b + k];
if (lru != 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_vg14_t[s] = te & ~0x8000u; }
return; } vic = (t0 == 0x3FFFu) ? 0u : (t1 == 0x3FFFu) ? 1u : lru; vt = 0u; vd = 0u; (void)vt; (void)vd;
if (g_rd_ab11_left == 0u || (wi) >= 2048u) { g_trial_abort = 1u; return; }
g_rd_ab11_left--; w8_load(dst, g_vg_list14[wi]);
if (g_wr_ab7_left == 0u || g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; g_wr_ab4_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_vg14_d0[b + k] = dst[k]; g_l1_vg14_t[s] = (wi & 0x3FFFu) | 0x8000u | ((t1 | (d1 << 14)) << 16); }
else { for (k = 0u; k < 8u; k++) g_l1_vg14_d1[b + k] = dst[k]; g_l1_vg14_t[s] = (t0 | (d0 << 14)) | ((wi & 0x3FFFu) << 16); }
} static inline void l1_hp32_reset(void) {
uint32_t _s; for (_s = 0u; _s < 128u; _s++) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_hp32_t[_s] = 0x3FFF3FFFu; }
} static void l1_hp32_rd_line(uint32_t wi, uint32_t dst[8]) { uint32_t s = wi & 127u, te, t0, t1, d0, d1, lru, b = s << 3, k, vic, vt, vd;
if (g_trial_abort || g_rd_ab4_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab4_left--; te = g_l1_hp32_t[s]; t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; lru = (te >> 15) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u;
if (t0 == wi) {
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
for (k = 0u; k < 8u; k++) dst[k] = g_l1_hp32_d0[b + k];
if (lru == 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_hp32_t[s] = te | 0x8000u; }
return; }
if (t1 == wi) {
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
for (k = 0u; k < 8u; k++) dst[k] = g_l1_hp32_d1[b + k];
if (lru != 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_hp32_t[s] = te & ~0x8000u; }
return; } vic = (t0 == 0x3FFFu) ? 0u : (t1 == 0x3FFFu) ? 1u : lru; vt = vic ? t1 : t0; vd = vic ? d1 : d0;
if (vd && vt != 0x3FFFu) {
uint32_t _ev[8]; if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_hp32_d0[b + k]; } else { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_hp32_d1[b + k]; }
if (g_wr_ab11_left == 0u || ((vt) << 3) + 7u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--;
{ uint32_t _bk = (vt) << 3, _kk; for (_kk = 0u; _kk < 8u; _kk++) g_heap32[_bk + _kk] = (_ev)[_kk]; }
}
if (g_rd_ab11_left == 0u || ((wi) << 3) + 7u >= 11520u) { g_trial_abort = 1u; return; }
g_rd_ab11_left--;
{ uint32_t _bk = (wi) << 3, _kk; for (_kk = 0u; _kk < 8u; _kk++) (dst)[_kk] = g_heap32[_bk + _kk]; }
if (g_wr_ab7_left == 0u || g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; g_wr_ab4_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_hp32_d0[b + k] = dst[k]; g_l1_hp32_t[s] = (wi & 0x3FFFu) | 0x8000u | ((t1 | (d1 << 14)) << 16); }
else { for (k = 0u; k < 8u; k++) g_l1_hp32_d1[b + k] = dst[k]; g_l1_hp32_t[s] = (t0 | (d0 << 14)) | ((wi & 0x3FFFu) << 16); }
} static void l1_hp32_wr_line(uint32_t wi, const uint32_t src[8]) { uint32_t s = wi & 127u, te, t0, t1, d0, d1, lru, b = s << 3, k, vic, vt, vd;
if (g_trial_abort || g_rd_ab4_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab4_left--; te = g_l1_hp32_t[s]; t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; lru = (te >> 15) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u;
if (t0 == wi) {
if (g_wr_ab7_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab7_left--;
for (k = 0u; k < 8u; k++) g_l1_hp32_d0[b + k] = src[k];
if (!d0 || lru == 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_hp32_t[s] = te | 0x4000u | 0x8000u; }
return; }
if (t1 == wi) {
if (g_wr_ab7_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab7_left--;
for (k = 0u; k < 8u; k++) g_l1_hp32_d1[b + k] = src[k];
if (!d1 || lru != 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_hp32_t[s] = (te | 0x40000000u) & ~0x8000u; }
return; } vic = (t0 == 0x3FFFu) ? 0u : (t1 == 0x3FFFu) ? 1u : lru; vt = vic ? t1 : t0; vd = vic ? d1 : d0;
if (vd && vt != 0x3FFFu) {
uint32_t _ev[8]; if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_hp32_d0[b + k]; } else { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_hp32_d1[b + k]; }
if (g_wr_ab11_left == 0u || ((vt) << 3) + 7u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--;
{ uint32_t _bk = (vt) << 3, _kk; for (_kk = 0u; _kk < 8u; _kk++) g_heap32[_bk + _kk] = (_ev)[_kk]; }
}
if (g_wr_ab7_left == 0u || g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; g_wr_ab4_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_hp32_d0[b + k] = src[k]; g_l1_hp32_t[s] = (wi & 0x3FFFu) | 0x4000u | 0x8000u | ((t1 | (d1 << 14)) << 16); }
else { for (k = 0u; k < 8u; k++) g_l1_hp32_d1[b + k] = src[k]; g_l1_hp32_t[s] = (t0 | (d0 << 14)) | (((wi & 0x3FFFu) | 0x4000u) << 16); }
} static void l1_hp32_flush(void) {
uint32_t s, k, _ev[8]; for (s = 0u; s < 128u; s++) {
uint32_t te, t0, t1, d0, d1, b = s << 3;
if (g_trial_abort || g_rd_ab4_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab4_left--; te = g_l1_hp32_t[s]; t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u;
if (d0 && t0 != 0x3FFFu) {
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
for (k = 0u; k < 8u; k++) _ev[k] = g_l1_hp32_d0[b + k];
if (g_wr_ab11_left == 0u || ((t0) << 3) + 7u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--;
{ uint32_t _bk = (t0) << 3, _kk; for (_kk = 0u; _kk < 8u; _kk++) g_heap32[_bk + _kk] = (_ev)[_kk]; }
}
if (d1 && t1 != 0x3FFFu) {
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
for (k = 0u; k < 8u; k++) _ev[k] = g_l1_hp32_d1[b + k];
if (g_wr_ab11_left == 0u || ((t1) << 3) + 7u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab11_left--;
{ uint32_t _bk = (t1) << 3, _kk; for (_kk = 0u; _kk < 8u; _kk++) g_heap32[_bk + _kk] = (_ev)[_kk]; }
}
if (d0 || d1) {
if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--;
g_l1_hp32_t[s] = te & ~0x40004000u; } } }
DEF_L1_2W256_U16(act4, g_act, uint16_t, g_rd_ab10_left, g_wr_ab10_left, 11520u)
DEF_L1_2W256_U16(hpo4, g_hpos, uint16_t, g_rd_ab10_left, g_wr_ab10_left, 11520u)
DEF_L1_2W256_U16(rlo, g_reason_lo, uint16_t, g_rd_ab10_left, g_wr_ab10_left, 11520u)
DEF_L1_2W256_U16(vp4, g_vmtf_prev, uint16_t, g_rd_ab10_left, g_wr_ab10_left, 11520u)
DEF_L1_2W256_U16(vn4, g_vmtf_next, uint16_t, g_rd_ab10_left, g_wr_ab10_left, 11520u)
DEF_L1_2W256_U16(vs4, g_vmtf_stamp, uint16_t, g_rd_ab10_left, g_wr_ab10_left, 11520u)
DEF_L1_2W256_RO(gx2, g_gx2, g_rd_ab10_left, 1024u)
DEF_L1_2W256_RO(gfa, g_gfa, g_rd_ab10_left, 1024u)
static inline void l1_vh_reset(void) {
uint32_t _s; for (_s = 0u; _s < 128u; _s++) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_vh_t[_s] = 0x3FFF3FFFu; }
} static void l1_vh_rd_line(uint32_t wi, uint32_t dst[8]) { uint32_t s = wi & 127u, te, t0, t1, d0, d1, lru, b = s << 3, k, vic, vt, vd;
if (g_trial_abort || g_rd_ab4_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab4_left--; te = g_l1_vh_t[s]; t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; lru = (te >> 15) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u;
if (t0 == wi) {
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
for (k = 0u; k < 8u; k++) dst[k] = g_l1_vh_d0[b + k];
if (lru == 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_vh_t[s] = te | 0x8000u; }
return; }
if (t1 == wi) {
if (g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab7_left--;
for (k = 0u; k < 8u; k++) dst[k] = g_l1_vh_d1[b + k];
if (lru != 0u) { if (g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab4_left--; g_l1_vh_t[s] = te & ~0x8000u; }
return; } vic = (t0 == 0x3FFFu) ? 0u : (t1 == 0x3FFFu) ? 1u : lru; vt = 0u; vd = 0u; (void)vt; (void)vd;
if (g_rd_ab10_left == 0u || ((wi) << 4) + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_rd_ab10_left--;
{ uint32_t _bk = (wi) << 4, _kk; for (_kk = 0u; _kk < 8u; _kk++) (dst)[_kk] = (uint32_t)g_vg_head[_bk + (_kk << 1)] | ((uint32_t)g_vg_head[_bk + (_kk << 1) + 1u] << 16); }
if (g_wr_ab7_left == 0u || g_wr_ab4_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; g_wr_ab4_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_vh_d0[b + k] = dst[k]; g_l1_vh_t[s] = (wi & 0x3FFFu) | 0x8000u | ((t1 | (d1 << 14)) << 16); }
else { for (k = 0u; k < 8u; k++) g_l1_vh_d1[b + k] = dst[k]; g_l1_vh_t[s] = (t0 | (d0 << 14)) | ((wi & 0x3FFFu) << 16); }
} static inline void l1_lv4_reset(void) {
uint32_t _s; for (_s = 0u; _s < 64u; _s++) { if (g_wr_ab3_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab3_left--; g_l1_lv4_t[_s] = 0x3FFF3FFFu; }
} static void l1_lv4_rd_line(uint32_t wi, uint32_t dst[8]) { uint32_t s = wi & 63u, te, t0, t1, d0, d1, lru, b = s << 3, k, vic, vt, vd;
if (g_trial_abort || g_rd_ab3_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab3_left--; te = g_l1_lv4_t[s]; t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; lru = (te >> 15) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u;
if (t0 == wi) {
if (g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab6_left--;
for (k = 0u; k < 8u; k++) dst[k] = g_l1_lv4_d0[b + k];
if (lru == 0u) { if (g_wr_ab3_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab3_left--; g_l1_lv4_t[s] = te | 0x8000u; }
return; }
if (t1 == wi) {
if (g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab6_left--;
for (k = 0u; k < 8u; k++) dst[k] = g_l1_lv4_d1[b + k];
if (lru != 0u) { if (g_wr_ab3_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab3_left--; g_l1_lv4_t[s] = te & ~0x8000u; }
return; } vic = (t0 == 0x3FFFu) ? 0u : (t1 == 0x3FFFu) ? 1u : lru; vt = vic ? t1 : t0; vd = vic ? d1 : d0;
if (vd && vt != 0x3FFFu) {
uint32_t _ev[8]; if (g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab6_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_lv4_d0[b + k]; } else { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_lv4_d1[b + k]; }
if (g_wr_ab9_left == 0u || (vt) >= 512u) { g_trial_abort = 1u; return; }
g_wr_ab9_left--; w8_store(g_level11[vt], _ev); }
if (g_rd_ab9_left == 0u || (wi) >= 512u) { g_trial_abort = 1u; return; }
g_rd_ab9_left--; w8_load(dst, g_level11[wi]);
if (g_wr_ab6_left == 0u || g_wr_ab3_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab6_left--; g_wr_ab3_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_lv4_d0[b + k] = dst[k]; g_l1_lv4_t[s] = (wi & 0x3FFFu) | 0x8000u | ((t1 | (d1 << 14)) << 16); }
else { for (k = 0u; k < 8u; k++) g_l1_lv4_d1[b + k] = dst[k]; g_l1_lv4_t[s] = (t0 | (d0 << 14)) | ((wi & 0x3FFFu) << 16); }
} static void l1_lv4_wr_line(uint32_t wi, const uint32_t src[8]) { uint32_t s = wi & 63u, te, t0, t1, d0, d1, lru, b = s << 3, k, vic, vt, vd;
if (g_trial_abort || g_rd_ab3_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab3_left--; te = g_l1_lv4_t[s]; t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; lru = (te >> 15) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u;
if (t0 == wi) {
if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--;
for (k = 0u; k < 8u; k++) g_l1_lv4_d0[b + k] = src[k];
if (!d0 || lru == 0u) { if (g_wr_ab3_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab3_left--; g_l1_lv4_t[s] = te | 0x4000u | 0x8000u; }
return; }
if (t1 == wi) {
if (g_wr_ab6_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab6_left--;
for (k = 0u; k < 8u; k++) g_l1_lv4_d1[b + k] = src[k];
if (!d1 || lru != 0u) { if (g_wr_ab3_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab3_left--; g_l1_lv4_t[s] = (te | 0x40000000u) & ~0x8000u; }
return; } vic = (t0 == 0x3FFFu) ? 0u : (t1 == 0x3FFFu) ? 1u : lru; vt = vic ? t1 : t0; vd = vic ? d1 : d0;
if (vd && vt != 0x3FFFu) {
uint32_t _ev[8]; if (g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab6_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_lv4_d0[b + k]; } else { for (k = 0u; k < 8u; k++) _ev[k] = g_l1_lv4_d1[b + k]; }
if (g_wr_ab9_left == 0u || (vt) >= 512u) { g_trial_abort = 1u; return; }
g_wr_ab9_left--; w8_store(g_level11[vt], _ev); }
if (g_wr_ab6_left == 0u || g_wr_ab3_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab6_left--; g_wr_ab3_left--;
if (vic == 0u) { for (k = 0u; k < 8u; k++) g_l1_lv4_d0[b + k] = src[k]; g_l1_lv4_t[s] = (wi & 0x3FFFu) | 0x4000u | 0x8000u | ((t1 | (d1 << 14)) << 16); }
else { for (k = 0u; k < 8u; k++) g_l1_lv4_d1[b + k] = src[k]; g_l1_lv4_t[s] = (t0 | (d0 << 14)) | (((wi & 0x3FFFu) | 0x4000u) << 16); }
} static void l1_lv4_flush(void) {
uint32_t s, k, _ev[8]; for (s = 0u; s < 64u; s++) {
uint32_t te, t0, t1, d0, d1, b = s << 3;
if (g_trial_abort || g_rd_ab3_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab3_left--; te = g_l1_lv4_t[s]; t0 = te & 0x3FFFu; d0 = (te >> 14) & 1u; t1 = (te >> 16) & 0x3FFFu; d1 = (te >> 30) & 1u;
if (d0 && t0 != 0x3FFFu) {
if (g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab6_left--;
for (k = 0u; k < 8u; k++) _ev[k] = g_l1_lv4_d0[b + k];
if (g_wr_ab9_left == 0u || (t0) >= 512u) { g_trial_abort = 1u; return; }
g_wr_ab9_left--; w8_store(g_level11[t0], _ev); }
if (d1 && t1 != 0x3FFFu) {
if (g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; } g_rd_ab6_left--;
for (k = 0u; k < 8u; k++) _ev[k] = g_l1_lv4_d1[b + k];
if (g_wr_ab9_left == 0u || (t1) >= 512u) { g_trial_abort = 1u; return; }
g_wr_ab9_left--; w8_store(g_level11[t1], _ev); }
if (d0 || d1) {
if (g_wr_ab3_left == 0u) { g_trial_abort = 1u; return; } g_wr_ab3_left--;
g_l1_lv4_t[s] = te & ~0x40004000u; } } } static void l1_all_reset(void) { l1_lwn_reset(); l1_lwb_reset(); l1_lc5p_reset(); l1_lwh_reset(); l1_vg14_reset(); l1_hp32_reset(); l1_act4_reset(); l1_hpo4_reset();
l1_rlo_reset(); l1_vp4_reset(); l1_vn4_reset(); l1_vs4_reset(); l1_gx2_reset(); l1_gfa_reset(); l1_vh_reset(); l1_lv4_reset(); }
static void l1_ro_reset(void) { l1_vg14_reset(); l1_gx2_reset(); l1_gfa_reset(); l1_vh_reset(); l1_lc5p_reset(); l1_lwh_reset(); }
static void l1_all_flush(void) { l1_lwn_flush(); l1_lwb_flush(); l1_lc5p_flush(); l1_lwh_flush(); l1_hp32_flush(); l1_act4_flush(); l1_hpo4_flush(); l1_rlo_flush(); l1_vp4_flush(); l1_vn4_flush(); l1_vs4_flush();
l1_lv4_flush(); }
#define DEF_WB4_U16_L1(P, CAP, T) \
static uint32_t wb4_##P##_miss(uint32_t widx) { uint32_t vic = 0u, min_a, tk = ++(g_wc_##P##_tick), k, base; if (tk == 0u) { for (k = 0u; k < 4u; k++) (g_wc_##P##_age)[k] = 0u; tk = 1u; (g_wc_##P##_tick) = 1u; } if ((g_wc_##P##_tag)[0] == 0xFFFFFFFFu) vic = 0u; else if ((g_wc_##P##_tag)[1] == 0xFFFFFFFFu) vic = 1u; else if ((g_wc_##P##_tag)[2] == 0xFFFFFFFFu) vic = 2u; else if ((g_wc_##P##_tag)[3] == 0xFFFFFFFFu) vic = 3u; else { min_a = (g_wc_##P##_age)[0]; vic = 0u; if ((g_wc_##P##_age)[1] < min_a) { min_a = (g_wc_##P##_age)[1]; vic = 1u; } if ((g_wc_##P##_age)[2] < min_a) { min_a = (g_wc_##P##_age)[2]; vic = 2u; } if ((g_wc_##P##_age)[3] < min_a) { vic = 3u; } } if ((g_wc_##P##_dirty)[vic] && (g_wc_##P##_tag)[vic] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_##P##_tag)[vic] << 4; (void)ob; l1_##P##_wr_line((g_wc_##P##_tag)[vic], (g_wc_##P)[vic]); if (g_trial_abort) return 0u; (g_wc_##P##_dirty)[vic] = 0u; } base = widx << 4; l1_##P##_rd_line(widx, (g_wc_##P)[vic]); if (g_trial_abort) return 0u; (void)base; (g_wc_##P##_tag)[vic] = widx; (g_wc_##P##_age)[vic] = tk; return vic; } static inline uint32_t wb4_##P##_slot(uint32_t widx) { uint32_t tk = ++(g_wc_##P##_tick); if (tk == 0u) { (g_wc_##P##_age)[0]=0u; (g_wc_##P##_age)[1]=0u; (g_wc_##P##_age)[2]=0u; (g_wc_##P##_age)[3]=0u; tk=1u; (g_wc_##P##_tick)=1u; } if ((g_wc_##P##_tag)[0] == widx) { (g_wc_##P##_age)[0] = tk; return 0u; } if ((g_wc_##P##_tag)[1] == widx) { (g_wc_##P##_age)[1] = tk; return 1u; } if ((g_wc_##P##_tag)[2] == widx) { (g_wc_##P##_age)[2] = tk; return 2u; } if ((g_wc_##P##_tag)[3] == widx) { (g_wc_##P##_age)[3] = tk; return 3u; } return wb4_##P##_miss(widx); } static void wb4_##P##_flush(void) { uint32_t sc, k; for (sc = 0u; sc < 4u; sc++) { if ((g_wc_##P##_dirty)[sc] && (g_wc_##P##_tag)[sc] != 0xFFFFFFFFu) { uint32_t ob = (g_wc_##P##_tag)[sc] << 4; (void)ob; (void)k; l1_##P##_wr_line((g_wc_##P##_tag)[sc], (g_wc_##P)[sc]); if (g_trial_abort) return; (g_wc_##P##_dirty)[sc] = 0u; } } } static inline void wb4_##P##_reset(void) { uint32_t sc; for (sc = 0u; sc < 4u; sc++) { (g_wc_##P##_tag)[sc]=0xFFFFFFFFu; (g_wc_##P##_age)[sc]=0u; (g_wc_##P##_dirty)[sc]=0u; } (g_wc_##P##_tick)=1u; } static inline T wb4_##P##_rd(uint32_t i) { uint32_t sc; if (!dec_wc_ab2_rd() || i >= (CAP)) { g_trial_abort = 1u; return (T)0u; } sc = wb4_##P##_slot(i >> 4); if (g_trial_abort) return (T)0u; return (T)wc256_get_u16((g_wc_##P)[sc][0],(g_wc_##P)[sc][1],(g_wc_##P)[sc][2],(g_wc_##P)[sc][3],(g_wc_##P)[sc][4],(g_wc_##P)[sc][5],(g_wc_##P)[sc][6],(g_wc_##P)[sc][7], i & 15u); } static inline void wb4_##P##_wr(uint32_t i, T v) { uint32_t sc; if (!dec_wc_ab2_wr() || i >= (CAP)) { g_trial_abort = 1u; return; } sc = wb4_##P##_slot(i >> 4); if (g_trial_abort) return; wc256_set_u16(&(g_wc_##P)[sc][0],&(g_wc_##P)[sc][1],&(g_wc_##P)[sc][2],&(g_wc_##P)[sc][3],&(g_wc_##P)[sc][4],&(g_wc_##P)[sc][5],&(g_wc_##P)[sc][6],&(g_wc_##P)[sc][7], i & 15u, (uint16_t)v); (g_wc_##P##_dirty)[sc] = 1u; }
DEF_WB4_U16_L1(lwh, (11520u << 1), lw_t)
DEF_WB4_U16_L1(lwb, 65536u, uint16_t)
DEF_WB4_U16_L1(lwn, 65536u, lw_t)
DEF_WB4_U16_L1(rlo, 11520u, uint16_t)
static inline lw_t wc_rd_lwh(uint32_t i) { return wb4_lwh_rd(i); }
static inline void wc_wr_lwh(uint32_t i, lw_t v) { wb4_lwh_wr(i, v); }
static inline uint16_t wc_rd_lwb(uint32_t i) { return wb4_lwb_rd(i); }
static inline void wc_wr_lwb(uint32_t i, uint16_t v) { wb4_lwb_wr(i, v); }
static inline lw_t wc_rd_lwn(uint32_t i) { return wb4_lwn_rd(i); }
static inline void wc_wr_lwn(uint32_t i, lw_t v) { wb4_lwn_wr(i, v); }
DEF_WB4_U16_L1(vp4, 11520u, uint16_t)
DEF_WB4_U16_L1(vn4, 11520u, uint16_t)
DEF_WB4_U16_L1(vs4, 11520u, uint16_t)
static inline uint16_t rd_g_vmtf_prev(uint32_t i) { return wb4_vp4_rd(i); }
static inline void wr_g_vmtf_prev(uint32_t i, uint16_t v) { wb4_vp4_wr(i, v); }
static inline uint16_t rd_g_vmtf_next(uint32_t i) { return wb4_vn4_rd(i); }
static inline void wr_g_vmtf_next(uint32_t i, uint16_t v) { wb4_vn4_wr(i, v); }
static inline uint16_t rd_g_vmtf_stamp(uint32_t i) { return wb4_vs4_rd(i); }
static inline void wr_g_vmtf_stamp(uint32_t i, uint16_t v) { wb4_vs4_wr(i, v); }
static inline uint16_t wc_rd_rlo(uint32_t i) { return wb4_rlo_rd(i); }
static inline void wc_wr_rlo(uint32_t i, uint16_t v) { wb4_rlo_wr(i, v); }
DEF_WB4_U16_L1(act4, 11520u, uint16_t)
DEF_WB4_U16_L1(hpo4, 11520u, uint16_t)
static inline uint16_t wc_rd_act(uint32_t i) { return wb4_act4_rd(i); }
static inline void wc_wr_act(uint32_t i, uint16_t v) { wb4_act4_wr(i, v); }
static uint32_t wc_hp32_miss(uint32_t wi) { uint32_t k, vic = 0u, min_a, tk = ++g_wc_hp32_tick, base;
if (tk == 0u) { for (k = 0u; k < 8u; k++) g_wc_hp32_age[k] = 0u; tk = 1u; g_wc_hp32_tick = 1u; }
for (k = 0u; k < 8u; k++) if (g_wc_hp32_tag[k] == 0xFFFFFFFFu) { vic = k; break; }
if (k == 8u) {
min_a = g_wc_hp32_age[0]; vic = 0u;
for (k = 1u; k < 8u; k++) if (g_wc_hp32_age[k] < min_a) { min_a = g_wc_hp32_age[k]; vic = k; }
}
if (g_wc_hp32_dirty[vic] && g_wc_hp32_tag[vic] != 0xFFFFFFFFu) {
uint32_t ob = g_wc_hp32_tag[vic] << 3;
l1_hp32_wr_line(g_wc_hp32_tag[vic], g_wc_hp32[vic]); if (g_trial_abort) return 0u; (void)ob;
g_wc_hp32_dirty[vic] = 0u; } base = wi << 3;
l1_hp32_rd_line(wi, g_wc_hp32[vic]); if (g_trial_abort) return 0u; (void)base;
g_wc_hp32_tag[vic] = wi; g_wc_hp32_age[vic] = tk; return vic; }
static inline uint32_t wc_hp32_slot(uint32_t wi) { uint32_t tk = ++g_wc_hp32_tick;
if (tk == 0u) { uint32_t k; for (k = 0u; k < 8u; k++) g_wc_hp32_age[k] = 0u; tk = 1u; g_wc_hp32_tick = 1u; }
if (g_wc_hp32_tag[0] == wi) { g_wc_hp32_age[0] = tk; return 0u; }
if (g_wc_hp32_tag[1] == wi) { g_wc_hp32_age[1] = tk; return 1u; }
if (g_wc_hp32_tag[2] == wi) { g_wc_hp32_age[2] = tk; return 2u; }
if (g_wc_hp32_tag[3] == wi) { g_wc_hp32_age[3] = tk; return 3u; }
if (g_wc_hp32_tag[4] == wi) { g_wc_hp32_age[4] = tk; return 4u; }
if (g_wc_hp32_tag[5] == wi) { g_wc_hp32_age[5] = tk; return 5u; }
if (g_wc_hp32_tag[6] == wi) { g_wc_hp32_age[6] = tk; return 6u; }
if (g_wc_hp32_tag[7] == wi) { g_wc_hp32_age[7] = tk; return 7u; }
return wc_hp32_miss(wi); } static inline uint32_t wc_rd_hp32(uint32_t i) { uint32_t sc;
if (!dec_wc_ab3_rd() || i >= 11520u) { g_trial_abort = 1u; return 0u; }
sc = wc_hp32_slot(i >> 3);
if (g_trial_abort) return 0u;
return w8_get_u32(g_wc_hp32[sc], i & 7u); } static inline void wc_wr_hp32(uint32_t i, uint32_t v) { uint32_t sc;
if (!dec_wc_ab3_wr() || i >= 11520u) { g_trial_abort = 1u; return; }
sc = wc_hp32_slot(i >> 3);
if (g_trial_abort) return;
w8_set_u32(g_wc_hp32[sc], i & 7u, v); g_wc_hp32_dirty[sc] = 1u; }
static void wc_hp32_flush(void) { uint32_t sc, k;
for (sc = 0u; sc < 8u; sc++) {
if (g_wc_hp32_dirty[sc] && g_wc_hp32_tag[sc] != 0xFFFFFFFFu) {
uint32_t ob = g_wc_hp32_tag[sc] << 3;
l1_hp32_wr_line(g_wc_hp32_tag[sc], g_wc_hp32[sc]); if (g_trial_abort) return; (void)ob; (void)k;
g_wc_hp32_dirty[sc] = 0u; } } } static inline void wc_hp32_reset(void) {
uint32_t sc; for (sc = 0u; sc < 8u; sc++) { g_wc_hp32_tag[sc]=0xFFFFFFFFu; g_wc_hp32_age[sc]=0u; g_wc_hp32_dirty[sc]=0u; } g_wc_hp32_tick=1u;
} static inline uint16_t wc_rd_hpo4(uint32_t i) { return wb4_hpo4_rd(i); }
static inline void wc_wr_hpo4(uint32_t i, uint16_t v) { wb4_hpo4_wr(i, v); }
static inline void wc_lw_wb_flush(void) { uint32_t k;
if (g_wc_lhas_dirty && g_wc_lhas_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_lhas_tag << 3;
if (g_trial_abort || g_wr_ab7_left == 0u || ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--; for (k = 0u; k < 8u; k++) g_lw_has[ob + k] = g_wc_lhas[k]; g_wc_lhas_dirty = 0u;
} wb4_lwh_flush(); wb4_lwb_flush(); wb4_lwn_flush(); wb4_rlo_flush(); wb4_vp4_flush(); wb4_vn4_flush(); wb4_vs4_flush(); wb4_act4_flush(); wc_hp32_flush(); wb4_hpo4_flush();
{ uint32_t s; for (s = 0u; s < 4u; s++) if (g_wc_lv4_dirty[s] && g_wc_lv4_tag[s] != 0xFFFFFFFFu) {
l1_lv4_wr_line(g_wc_lv4_tag[s], g_wc_lv4[s]); if (g_trial_abort) return; g_wc_lv4_dirty[s] = 0u;
}} } static inline void wc_lw_wb_reset(void) { uint32_t s; g_wc_lhas_tag=0xFFFFFFFFu; g_wc_lhas_dirty=0u; wb4_lwh_reset(); wb4_lwb_reset(); wb4_lwn_reset(); wb4_rlo_reset();
wb4_vp4_reset(); wb4_vn4_reset(); wb4_vs4_reset();
for (s = 0u; s < 4u; s++) { g_wc_lv4_tag[s]=0xFFFFFFFFu; g_wc_lv4_age[s]=0u; g_wc_lv4_dirty[s]=0u; g_wc_vg4_tag[s]=0xFFFFFFFFu; g_wc_vg4_age[s]=0u; }
g_wc_lv4_tick=1u; g_wc_vg4_tick=1u; g_wc_vh2_tag[0]=0xFFFFFFFFu; g_wc_vh2_tag[1]=0xFFFFFFFFu; g_wc_vh2_lru=0u; g_wc_x2_tag2[0]=0xFFFFFFFFu; g_wc_x2_tag2[1]=0xFFFFFFFFu; g_wc_x2_lru=0u;
g_wc_fa_tag2[0]=0xFFFFFFFFu; g_wc_fa_tag2[1]=0xFFFFFFFFu; g_wc_fa_lru=0u; wb4_act4_reset(); wc_hp32_reset(); wb4_hpo4_reset(); }
static inline void wc_core_flush(void) { lc_all_flush(); wc_lw_wb_flush();
{ uint32_t _s, _k; for (_s = 0u; _s < 4u; _s++) if (g_wc_as4_dirty[_s] && g_wc_as4_tag[_s] != 0xFFFFFFFFu) { uint32_t _ob = g_wc_as4_tag[_s] << 3; if (g_trial_abort || g_wr_ab7_left == 0u || _ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; } g_wr_ab7_left--; for (_k = 0u; _k < 8u; _k++) g_assign[_ob + _k] = g_wc_as4[_s][_k]; g_wc_as4_dirty[_s] = 0u; } }
if (g_wc_rk_dirty && g_wc_rk_tag != 0xFFFFFFFFu) { uint32_t _ob = g_wc_rk_tag << 3, _k; if (g_trial_abort || g_wr_ab7_left == 0u || _ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; } g_wr_ab7_left--; for (_k = 0u; _k < 8u; _k++) g_rkind[_ob + _k] = g_wc_rk[_k]; g_wc_rk_dirty = 0u; }
if (g_wc_as_dirty && g_wc_as_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_as_tag << 3, k;
if (g_trial_abort || g_wr_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--;
for (k = 0u; k < 8u; k++) g_assign[base + k] = g_wc_as[k];
g_wc_as_dirty = 0u; }
if (g_wc_tr0_dirty && g_wc_tr0_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_tr0_tag << 4, k;
if (g_trial_abort || g_wr_ab10_left == 0u || base + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_trail[base+(k<<1)] = (uint16_t)(g_wc_tr0[k]&0xFFFFu); g_trail[base+(k<<1)+1u] = (uint16_t)(g_wc_tr0[k]>>16); }
g_wc_tr0_dirty = 0u; }
if (g_wc_tr1_dirty && g_wc_tr1_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_tr1_tag << 4, k;
if (g_trial_abort || g_wr_ab10_left == 0u || base + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_trail[base+(k<<1)] = (uint16_t)(g_wc_tr1[k]&0xFFFFu); g_trail[base+(k<<1)+1u] = (uint16_t)(g_wc_tr1[k]>>16); }
g_wc_tr1_dirty = 0u; }
if (g_wc_ih_dirty && g_wc_ih_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_ih_tag << 3, k;
if (g_trial_abort || g_wr_ab6_left == 0u || base + 7u >= (11520u >> 5)) { g_trial_abort = 1u; return; }
g_wr_ab6_left--;
for (k = 0u; k < 8u; k++) g_in_heap[base + k] = g_wc_ih[k];
g_wc_ih_dirty = 0u; }
if (g_wc_bh_dirty && g_wc_bh_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_bh_tag << 3, k;
if (g_trial_abort || g_wr_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return; }
g_wr_ab7_left--;
for (k = 0u; k < 8u; k++) g_bin_has[base + k] = g_wc_bh[k];
g_wc_bh_dirty = 0u; }
if (g_wc_lv_dirty && g_wc_lv_tag != 0xFFFFFFFFu) {
l1_lv4_wr_line(g_wc_lv_tag, g_wc_lv); if (g_trial_abort) return; g_wc_lv_dirty = 0u;
}
if (g_wc_rs_dirty && g_wc_rs_tag != 0xFFFFFFFFu) {
if (g_trial_abort || g_wr_ab8_left == 0u || g_wc_rs_tag >= 256u) { g_trial_abort = 1u; return; }
g_wr_ab8_left--; w8_store(g_rsub5[g_wc_rs_tag], g_wc_rs); g_wc_rs_dirty = 0u; } }
static inline void wc_core_reset(void) { lc_all_reset(); wc_lw_wb_reset();
{ uint32_t _s; for (_s = 0u; _s < 4u; _s++) { g_wc_as4_tag[_s] = 0xFFFFFFFFu; g_wc_as4_dirty[_s] = 0u; g_wc_as4_age[_s] = 0u; } g_wc_as4_tick = 1u; g_wc_rk_tag = 0xFFFFFFFFu; g_wc_rk_dirty = 0u; }
g_wc_as_tag = 0xFFFFFFFFu; g_wc_as_dirty = 0u; g_wc_tr0_tag = 0xFFFFFFFFu; g_wc_tr0_dirty = 0u; g_wc_tr1_tag = 0xFFFFFFFFu; g_wc_tr1_dirty = 0u; g_wc_vh_tag = 0xFFFFFFFFu; g_wc_vh2_tag[0]=g_wc_vh2_tag[1]=0xFFFFFFFFu;
g_wc_ih_tag = 0xFFFFFFFFu; g_wc_ih_dirty = 0u; g_wc_bh_tag = 0xFFFFFFFFu; g_wc_bh_dirty = 0u; g_wc_x2_tag = 0xFFFFFFFFu; g_wc_a2_tag = 0xFFFFFFFFu; g_wc_x4_tag = 0xFFFFFFFFu; g_wc_fa_tag = 0xFFFFFFFFu;
g_wc_lv_tag = 0xFFFFFFFFu; g_wc_lv_dirty = 0u; g_wc_rs_tag = 0xFFFFFFFFu; g_wc_rs_dirty = 0u; }
static inline uint32_t wc_as4_slot(uint32_t widx) { uint32_t s, vic = 0u, min_a, tk = ++g_wc_as4_tick, k, base;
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
g_wc_as4_dirty[vic] = 0u; } base = widx << 3;
if (g_rd_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0u; }
g_rd_ab7_left--; for (k = 0u; k < 8u; k++) g_wc_as4[vic][k] = g_assign[base + k];
g_wc_as4_tag[vic] = widx; g_wc_as4_age[vic] = tk; return vic; }
static inline uint32_t wc_rd_g_assign(uint32_t i) { uint32_t s;
if (!dec_wc_ab2_rd() || i >= (11520u >> 4)) { g_trial_abort = 1u; return 0u; }
s = wc_as4_slot(i >> 3); if (g_trial_abort) return 0u;
return w8_get_u32(g_wc_as4[s], i & 7u); } static inline void wc_wr_g_assign(uint32_t i, uint32_t v) { uint32_t s;
if (!dec_wc_ab2_wr() || i >= (11520u >> 4)) { g_trial_abort = 1u; return; }
s = wc_as4_slot(i >> 3); if (g_trial_abort) return;
w8_set_u32(g_wc_as4[s], i & 7u, v); g_wc_as4_dirty[s] = 1u; }
static inline uint32_t wc_rd_g_rkind(uint32_t i) { uint32_t wi = i >> 3;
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
} return w8_get_u32(g_wc_rk, i & 7u); } static inline void wc_wr_g_rkind(uint32_t i, uint32_t v) { uint32_t wi = i >> 3;
if (g_wc_rk_tag != wi) { (void)wc_rd_g_rkind(i); if (g_trial_abort) return; }
w8_set_u32(g_wc_rk, i & 7u, v); g_wc_rk_dirty = 1u; } static inline void wc_tr0_load(uint32_t widx) { uint32_t base = widx << 4, k;
if (g_wc_tr0_dirty && g_wc_tr0_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_tr0_tag << 4;
if (g_wr_ab10_left == 0u || ob + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_trail[ob+(k<<1)] = (uint16_t)(g_wc_tr0[k]&0xFFFFu); g_trail[ob+(k<<1)+1u] = (uint16_t)(g_wc_tr0[k]>>16); }
g_wc_tr0_dirty = 0u; }
if (g_rd_ab10_left == 0u || base + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_rd_ab10_left--;
for (k = 0u; k < 8u; k++) g_wc_tr0[k] = (uint32_t)g_trail[base+(k<<1)] | ((uint32_t)g_trail[base+(k<<1)+1u] << 16);
g_wc_tr0_tag = widx; } static inline void wc_tr1_load(uint32_t widx) { uint32_t base = widx << 4, k;
if (g_wc_tr1_dirty && g_wc_tr1_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_tr1_tag << 4;
if (g_wr_ab10_left == 0u || ob + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--;
for (k = 0u; k < 8u; k++) { g_trail[ob+(k<<1)] = (uint16_t)(g_wc_tr1[k]&0xFFFFu); g_trail[ob+(k<<1)+1u] = (uint16_t)(g_wc_tr1[k]>>16); }
g_wc_tr1_dirty = 0u; }
if (g_rd_ab10_left == 0u || base + 15u >= 11520u) { g_trial_abort = 1u; return; }
g_rd_ab10_left--;
for (k = 0u; k < 8u; k++) g_wc_tr1[k] = (uint32_t)g_trail[base+(k<<1)] | ((uint32_t)g_trail[base+(k<<1)+1u] << 16);
g_wc_tr1_tag = widx; } static inline uint16_t wc_rd_g_trail(uint32_t i) { uint32_t widx = i >> 4, lane = i & 15u;
if (g_trial_abort || i >= 11520u) { g_trial_abort = 1u; return 0u; }
if (g_wc_tr1_tag == widx) return wc256_get_u16(g_wc_tr1[0],g_wc_tr1[1],g_wc_tr1[2],g_wc_tr1[3],g_wc_tr1[4],g_wc_tr1[5],g_wc_tr1[6],g_wc_tr1[7], lane);
if (g_wc_tr0_tag == widx) return wc256_get_u16(g_wc_tr0[0],g_wc_tr0[1],g_wc_tr0[2],g_wc_tr0[3],g_wc_tr0[4],g_wc_tr0[5],g_wc_tr0[6],g_wc_tr0[7], lane);
wc_tr0_load(widx);
if (g_trial_abort) return 0u;
return wc256_get_u16(g_wc_tr0[0],g_wc_tr0[1],g_wc_tr0[2],g_wc_tr0[3],g_wc_tr0[4],g_wc_tr0[5],g_wc_tr0[6],g_wc_tr0[7], lane); }
static inline void wc_wr_g_trail(uint32_t i, uint16_t v) { uint32_t widx = i >> 4, lane = i & 15u;
if (g_trial_abort || i >= 11520u) { g_trial_abort = 1u; return; }
if (g_wc_tr0_tag == widx) {
wc256_set_u16(&g_wc_tr0[0],&g_wc_tr0[1],&g_wc_tr0[2],&g_wc_tr0[3],&g_wc_tr0[4],&g_wc_tr0[5],&g_wc_tr0[6],&g_wc_tr0[7], lane, v); g_wc_tr0_dirty = 1u; return; }
if (g_wc_tr1_tag != widx) { wc_tr1_load(widx); if (g_trial_abort) return; }
wc256_set_u16(&g_wc_tr1[0],&g_wc_tr1[1],&g_wc_tr1[2],&g_wc_tr1[3],&g_wc_tr1[4],&g_wc_tr1[5],&g_wc_tr1[6],&g_wc_tr1[7], lane, v); g_wc_tr1_dirty = 1u; }
static inline uint16_t wc_rd_g_vg_head(uint32_t i) { uint32_t widx = i >> 4, s;
if (!dec_wc_ab2_rd() || i >= 11520u) { g_trial_abort = 1u; return 0u; }
if (g_wc_vh2_tag[0] == widx) { s = 0u; g_wc_vh2_lru = 1u; }
else if (g_wc_vh2_tag[1] == widx) { s = 1u; g_wc_vh2_lru = 0u; }
else {
uint32_t base = widx << 4, k; s = g_wc_vh2_lru; g_wc_vh2_lru ^= 1u;
l1_vh_rd_line(widx, g_wc_vh2[s]); if (g_trial_abort) return 0u; (void)base; (void)k;
g_wc_vh2_tag[s] = widx; } return wc256_get_u16(g_wc_vh2[s][0],g_wc_vh2[s][1],g_wc_vh2[s][2],g_wc_vh2[s][3],g_wc_vh2[s][4],g_wc_vh2[s][5],g_wc_vh2[s][6],g_wc_vh2[s][7], i & 15u); }
static inline void wc_wr_g_vg_head(uint32_t i, uint16_t v) {
if (g_trial_abort || g_wr_ab10_left == 0u || i >= 11520u) { g_trial_abort = 1u; return; }
g_wr_ab10_left--; g_vg_head[i] = v; g_wc_vh2_tag[0] = 0xFFFFFFFFu; g_wc_vh2_tag[1] = 0xFFFFFFFFu; l1_vh_reset(); }
static inline int get_in_heap(uint32_t v) { uint32_t wi = v >> 5, widx = wi >> 3;
if (g_trial_abort || wi >= (11520u >> 5)) { g_trial_abort = 1u; return 0; }
if (g_wc_ih_tag != widx) {
uint32_t base = widx << 3, k;
if (g_wc_ih_dirty && g_wc_ih_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_ih_tag << 3;
if (g_wr_ab6_left == 0u || ob + 7u >= (11520u >> 5)) { g_trial_abort = 1u; return 0; }
g_wr_ab6_left--; for (k = 0u; k < 8u; k++) g_in_heap[ob + k] = g_wc_ih[k];
g_wc_ih_dirty = 0u; }
if (g_rd_ab6_left == 0u || base + 7u >= (11520u >> 5)) { g_trial_abort = 1u; return 0; }
g_rd_ab6_left--; for (k = 0u; k < 8u; k++) g_wc_ih[k] = g_in_heap[base + k];
g_wc_ih_tag = widx; } return (w8_get_u32(g_wc_ih, wi & 7u) & _opt_shl1_32(v & 31u)) != 0u; }
static inline void set_in_heap(uint32_t v, int val) { uint32_t wi = v >> 5, widx = wi >> 3, bit = _opt_shl1_32(v & 31u), cur;
if (g_wc_ih_tag != widx) { (void)get_in_heap(v); if (g_trial_abort) return; }
cur = w8_get_u32(g_wc_ih, wi & 7u);
{ uint32_t nv = val ? (cur | bit) : (cur & ~bit); if (nv != cur) { w8_set_u32(g_wc_ih, wi & 7u, nv); g_wc_ih_dirty = 1u; } }
} static inline int get_bin_has(uint32_t l) { uint32_t wi = l >> 5, widx = wi >> 3;
if (g_trial_abort || wi >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
if (g_wc_bh_tag != widx) {
uint32_t base = widx << 3, k;
if (g_wc_bh_dirty && g_wc_bh_tag != 0xFFFFFFFFu) {
uint32_t ob = g_wc_bh_tag << 3;
if (g_wr_ab7_left == 0u || ob + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
g_wr_ab7_left--; for (k = 0u; k < 8u; k++) g_bin_has[ob + k] = g_wc_bh[k];
g_wc_bh_dirty = 0u; }
if (g_rd_ab7_left == 0u || base + 7u >= (11520u >> 4)) { g_trial_abort = 1u; return 0; }
g_rd_ab7_left--; for (k = 0u; k < 8u; k++) g_wc_bh[k] = g_bin_has[base + k];
g_wc_bh_tag = widx; } return (w8_get_u32(g_wc_bh, wi & 7u) & _opt_shl1_32(l & 31u)) != 0u; }
static inline void set_bin_has(uint32_t l, int val) { uint32_t wi = l >> 5, widx = wi >> 3, bit = _opt_shl1_32(l & 31u), cur;
if (g_wc_bh_tag != widx) { (void)get_bin_has(l); if (g_trial_abort) return; }
cur = w8_get_u32(g_wc_bh, wi & 7u);
{ uint32_t nv = val ? (cur | bit) : (cur & ~bit); if (nv != cur) { w8_set_u32(g_wc_bh, wi & 7u, nv); g_wc_bh_dirty = 1u; } }
} static uint32_t wc_lv4_miss(uint32_t wi) { uint32_t vic = 0u, min_a, tk = ++g_wc_lv4_tick, k;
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
l1_lv4_wr_line(g_wc_lv4_tag[vic], g_wc_lv4[vic]); if (g_trial_abort) return 0u; g_wc_lv4_dirty[vic] = 0u;
}
l1_lv4_rd_line(wi, g_wc_lv4[vic]); if (g_trial_abort) return 0u; g_wc_lv4_tag[vic] = wi; g_wc_lv4_age[vic] = tk;
return vic; } static inline uint32_t wc_lv4_slot(uint32_t wi) { uint32_t tk = ++g_wc_lv4_tick;
if (tk == 0u) { g_wc_lv4_age[0]=g_wc_lv4_age[1]=g_wc_lv4_age[2]=g_wc_lv4_age[3]=0u; tk=1u; g_wc_lv4_tick=1u; }
if (g_wc_lv4_tag[0] == wi) { g_wc_lv4_age[0] = tk; return 0u; }
if (g_wc_lv4_tag[1] == wi) { g_wc_lv4_age[1] = tk; return 1u; }
if (g_wc_lv4_tag[2] == wi) { g_wc_lv4_age[2] = tk; return 2u; }
if (g_wc_lv4_tag[3] == wi) { g_wc_lv4_age[3] = tk; return 3u; }
return wc_lv4_miss(wi); } static inline uint16_t rd_g_level(uint32_t v) { uint32_t wi, lane, bp, s;
if (!dec_wc_ab2_rd() || v >= 11520u) { g_trial_abort = 1u; return 0u; }
div23_u32(v, &wi, &lane);
if (wi >= 512u) { g_trial_abort = 1u; return 0u; }
s = wc_lv4_slot(wi);
if (g_trial_abort) return 0u;
bp = (lane << 3) + (lane << 1) + lane; return (uint16_t)w8_get_bits_c(g_wc_lv4[s], bp, 0x7FFu, 11u); }
static inline void wr_g_level(uint32_t v, uint16_t val) { uint32_t wi, lane, bp, s;
if (!dec_wc_ab2_wr() || v >= 11520u) { g_trial_abort = 1u; return; }
div23_u32(v, &wi, &lane);
if (wi >= 512u) { g_trial_abort = 1u; return; }
s = wc_lv4_slot(wi);
if (g_trial_abort) return;
bp = (lane << 3) + (lane << 1) + lane; w8_set_bits_c(g_wc_lv4[s], bp, 0x7FFu, (uint32_t)val); g_wc_lv4_dirty[s] = 1u; }
static inline uint8_t rd_g_reason_sub(uint32_t v) { uint32_t wi, lane, bp;
if (!dec_rsub_op() || v >= 11520u) { g_trial_abort = 1u; return 0u; }
div48_u32(v, &wi, &lane);
if (wi >= 256u) { g_trial_abort = 1u; return 0u; }
if (g_wc_rs_tag != wi) {
if (g_wc_rs_dirty && g_wc_rs_tag != 0xFFFFFFFFu) {
if (g_wr_ab8_left == 0u) { g_trial_abort = 1u; return 0u; }
g_wr_ab8_left--; w8_store(g_rsub5[g_wc_rs_tag], g_wc_rs); g_wc_rs_dirty = 0u; }
if (g_rd_ab8_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab8_left--; w8_load(g_wc_rs, g_rsub5[wi]); g_wc_rs_tag = wi; } bp = (lane << 2) + lane; return (uint8_t)w8_get_bits_c(g_wc_rs, bp, 0x1Fu, 5u); }
static inline void wr_g_reason_sub(uint32_t v, uint8_t val) { uint32_t wi, lane, bp;
if (!dec_rsub_op() || v >= 11520u) { g_trial_abort = 1u; return; }
div48_u32(v, &wi, &lane);
if (wi >= 256u) { g_trial_abort = 1u; return; }
if (g_wc_rs_tag != wi) {
if (g_wc_rs_dirty && g_wc_rs_tag != 0xFFFFFFFFu) {
if (g_wr_ab8_left == 0u) { g_trial_abort = 1u; return; }
g_wr_ab8_left--; w8_store(g_rsub5[g_wc_rs_tag], g_wc_rs); g_wc_rs_dirty = 0u; }
if (g_rd_ab8_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab8_left--; w8_load(g_wc_rs, g_rsub5[wi]); g_wc_rs_tag = wi; } bp = (lane << 2) + lane; w8_set_bits_c(g_wc_rs, bp, 0x1Fu, (uint32_t)val); g_wc_rs_dirty = 1u; }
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
static inline void gpk_wr_x2(uint32_t idx, uint16_t a, uint16_t b, uint16_t c) { uint32_t wi, lane, bp, tmp[8];
if (idx >= ((1024u + 64u) * 5u)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
div5_u32(idx, &wi, &lane); bp = (lane << 5) + (lane << 3) + (lane << 2) + lane;
if (wi < 1024u) {
if (g_wr_ab10_left == 0u || g_rd_ab10_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab10_left--; g_wr_ab10_left--; w8_load(tmp, g_gx2[wi]); w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b); w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_store(g_gx2[wi], tmp);
} else {
uint32_t oi = wi - 1024u;
if (g_wr_ab6_left == 0u || g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab6_left--; g_wr_ab6_left--; w8_load(tmp, g_gx2_ovf[oi]); w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b); w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_store(g_gx2_ovf[oi], tmp); } }
static inline void gpk_wr_a2(uint32_t idx, uint16_t a, uint16_t b, uint16_t c) { uint32_t wi, lane, bp, tmp[8];
if (idx >= ((128u + 64u) * 5u)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
div5_u32(idx, &wi, &lane); bp = (lane << 5) + (lane << 3) + (lane << 2) + lane;
if (wi < 128u) {
if (g_wr_ab7_left == 0u || g_rd_ab7_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab7_left--; g_wr_ab7_left--; w8_load(tmp, g_ga2[wi]); w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b); w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_store(g_ga2[wi], tmp);
} else {
uint32_t oi = wi - 128u;
if (g_wr_ab6_left == 0u || g_rd_ab6_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab6_left--; g_wr_ab6_left--; w8_load(tmp, g_ga2_ovf[oi]); w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b); w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_store(g_ga2_ovf[oi], tmp); } }
static inline void gpk_wr_x4(uint32_t idx, uint32_t is_lm, uint16_t a, uint16_t b, uint16_t c, uint16_t d) { uint32_t wi = idx >> 2, lane = idx & 3u, bp, tmp[8];
if (idx >= (256u * 4u)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
bp = (lane << 6) - (lane << 1) - lane;
if (g_wr_ab8_left == 0u || g_rd_ab8_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab8_left--; g_wr_ab8_left--; w8_load(tmp, g_gx4[wi]); w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b); w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_set_bits_c(tmp, bp + 45u, 0x7FFFu, d);
w8_set_bits_c(tmp, bp + 60u, 1u, is_lm ? 1u : 0u); w8_store(g_gx4[wi], tmp); }
static inline void gpk_wr_fa(uint32_t idx, uint16_t a, uint16_t b, uint16_t c, uint16_t d, uint16_t e) { uint32_t wi, lane, bp, tmp[8];
if (idx >= ((1024u + 256u) * 3u)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
div3_u32(idx, &wi, &lane); bp = (lane << 6) + (lane << 3) + (lane << 1) + lane;
if (wi < 1024u) {
if (g_wr_ab10_left == 0u || g_rd_ab10_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab10_left--; g_wr_ab10_left--; w8_load(tmp, g_gfa[wi]); w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b);
w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_set_bits_c(tmp, bp + 45u, 0x7FFFu, d); w8_set_bits_c(tmp, bp + 60u, 0x7FFFu, e); w8_store(g_gfa[wi], tmp);
} else {
uint32_t oi = wi - 1024u;
if (g_wr_ab8_left == 0u || g_rd_ab8_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab8_left--; g_wr_ab8_left--; w8_load(tmp, g_gfa_ovf[oi]); w8_set_bits_c(tmp, bp, 0x7FFFu, a); w8_set_bits_c(tmp, bp + 15u, 0x7FFFu, b);
w8_set_bits_c(tmp, bp + 30u, 0x7FFFu, c); w8_set_bits_c(tmp, bp + 45u, 0x7FFFu, d); w8_set_bits_c(tmp, bp + 60u, 0x7FFFu, e); w8_store(g_gfa_ovf[oi], tmp); } }
static inline void gpk_rd_x2(uint32_t idx, uint16_t *a, uint16_t *b, uint16_t *c) { uint32_t wi, lane, bp, s;
if (!dec_wc_ab2_rd()) { *a=*b=*c=0u; return; }
div5_u32(idx, &wi, &lane);
if (g_wc_x2_tag2[0] == wi) { s = 0u; g_wc_x2_lru = 1u; }
else if (g_wc_x2_tag2[1] == wi) { s = 1u; g_wc_x2_lru = 0u; }
else {
s = g_wc_x2_lru; g_wc_x2_lru ^= 1u;
if (wi < 1024u) {
l1_gx2_rd_line(wi, g_wc_x2_2[s]); if (g_trial_abort) { *a=*b=*c=0u; return; }
} else {
uint32_t oi = wi - 1024u;
if (g_trial_abort || oi >= 64u || g_rd_ab6_left == 0u) { g_trial_abort = 1u; *a=*b=*c=0u; return; }
g_rd_ab6_left--; w8_load(g_wc_x2_2[s], g_gx2_ovf[oi]); } g_wc_x2_tag2[s] = wi; } bp = (lane << 5) + (lane << 3) + (lane << 2) + lane; *a = (uint16_t)w8_get_bits_c(g_wc_x2_2[s], bp, 0x7FFFu, 15u);
*b = (uint16_t)w8_get_bits_c(g_wc_x2_2[s], bp + 15u, 0x7FFFu, 15u); *c = (uint16_t)w8_get_bits_c(g_wc_x2_2[s], bp + 30u, 0x7FFFu, 15u); }
static inline void gpk_rd_a2(uint32_t idx, uint16_t *a, uint16_t *b, uint16_t *c) { uint32_t wi, lane, bp; div5_u32(idx, &wi, &lane);
if (g_wc_a2_tag != wi) {
if (wi < 128u) {
if (g_trial_abort || g_rd_ab7_left == 0u) { g_trial_abort = 1u; *a=*b=*c=0u; return; }
g_rd_ab7_left--; w8_load(g_wc_a2, g_ga2[wi]);
} else {
uint32_t oi = wi - 128u;
if (g_trial_abort || oi >= 64u || g_rd_ab6_left == 0u) { g_trial_abort = 1u; *a=*b=*c=0u; return; }
g_rd_ab6_left--; w8_load(g_wc_a2, g_ga2_ovf[oi]); } g_wc_a2_tag = wi; } bp = (lane << 5) + (lane << 3) + (lane << 2) + lane; *a = (uint16_t)w8_get_bits_c(g_wc_a2, bp, 0x7FFFu, 15u);
*b = (uint16_t)w8_get_bits_c(g_wc_a2, bp + 15u, 0x7FFFu, 15u); *c = (uint16_t)w8_get_bits_c(g_wc_a2, bp + 30u, 0x7FFFu, 15u); }
static inline void gpk_rd_x4(uint32_t idx, uint32_t *is_lm, uint16_t *a, uint16_t *b, uint16_t *c, uint16_t *d) { uint32_t wi = idx >> 2, lane = idx & 3u, bp;
if (g_wc_x4_tag != wi) {
if (g_trial_abort || wi >= 256u || g_rd_ab8_left == 0u) { g_trial_abort = 1u; *is_lm=0u; *a=*b=*c=*d=0u; return; }
g_rd_ab8_left--; w8_load(g_wc_x4, g_gx4[wi]); g_wc_x4_tag = wi; } bp = (lane << 6) - (lane << 1) - lane; *a = (uint16_t)w8_get_bits_c(g_wc_x4, bp, 0x7FFFu, 15u);
*b = (uint16_t)w8_get_bits_c(g_wc_x4, bp + 15u, 0x7FFFu, 15u); *c = (uint16_t)w8_get_bits_c(g_wc_x4, bp + 30u, 0x7FFFu, 15u); *d = (uint16_t)w8_get_bits_c(g_wc_x4, bp + 45u, 0x7FFFu, 15u);
*is_lm = w8_get_bits_c(g_wc_x4, bp + 60u, 1u, 1u); } static inline void gpk_rd_fa(uint32_t idx, uint16_t *a, uint16_t *b, uint16_t *c, uint16_t *d, uint16_t *e) { uint32_t wi, lane, bp, s;
if (!dec_wc_ab2_rd()) { *a=*b=*c=*d=*e=0u; return; }
div3_u32(idx, &wi, &lane);
if (g_wc_fa_tag2[0] == wi) { s = 0u; g_wc_fa_lru = 1u; }
else if (g_wc_fa_tag2[1] == wi) { s = 1u; g_wc_fa_lru = 0u; }
else {
s = g_wc_fa_lru; g_wc_fa_lru ^= 1u;
if (wi < 1024u) {
l1_gfa_rd_line(wi, g_wc_fa_2[s]); if (g_trial_abort) { *a=*b=*c=*d=*e=0u; return; }
} else {
uint32_t oi = wi - 1024u;
if (g_trial_abort || oi >= 256u || g_rd_ab8_left == 0u) { g_trial_abort = 1u; *a=*b=*c=*d=*e=0u; return; }
g_rd_ab8_left--; w8_load(g_wc_fa_2[s], g_gfa_ovf[oi]); } g_wc_fa_tag2[s] = wi; } bp = (lane << 6) + (lane << 3) + (lane << 1) + lane; *a = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp, 0x7FFFu, 15u);
*b = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp + 15u, 0x7FFFu, 15u); *c = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp + 30u, 0x7FFFu, 15u); *d = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp + 45u, 0x7FFFu, 15u);
*e = (uint16_t)w8_get_bits_c(g_wc_fa_2[s], bp + 60u, 0x7FFFu, 15u); }
static inline void wc_all_reset(void) { g_wc_lc_tag = 0xFFFFFFFFu; g_wc_lc_dirty = 0u; g_wc_lw_tag = 0xFFFFFFFFu; g_wc_lw_dirty = 0u; g_wc_mru = 0u; g_wc_l2_tag = 0xFFFFFFFFu; g_wc_l2_dirty = 0u;
g_wc_l3_tag = 0xFFFFFFFFu; g_wc_l3_dirty = 0u; g_wc_age0 = 0u; g_wc_age1 = 0u; g_wc_age2 = 0u; g_wc_age3 = 0u; g_wc_tick = 1u; g_wc_vg_tag = 0xFFFFFFFFu; wc_core_reset(); }
static inline void wc_lc_reset(void) { g_wc_lc_tag = 0xFFFFFFFFu; g_wc_lc_dirty = 0u; g_wc_lw_tag = 0xFFFFFFFFu; g_wc_lw_dirty = 0u; g_wc_mru = 0u; g_wc_l2_tag = 0xFFFFFFFFu; g_wc_l2_dirty = 0u;
g_wc_l3_tag = 0xFFFFFFFFu; g_wc_l3_dirty = 0u; g_wc_age0 = 0u; g_wc_age1 = 0u; g_wc_age2 = 0u; g_wc_age3 = 0u; g_wc_tick = 1u; }
static inline void wc_lw_flush(void) {
if (g_wc_lw_dirty && g_wc_lw_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_lw_tag << 4;
{ uint32_t _tmp[8] = {g_wc_lw_w0,g_wc_lw_w1,g_wc_lw_w2,g_wc_lw_w3,g_wc_lw_w4,g_wc_lw_w5,g_wc_lw_w6,g_wc_lw_w7}; l1_lc5p_wr_line(g_wc_lw_tag, _tmp); (void)base; if (g_trial_abort) return; }
g_wc_lw_dirty = 0u; } } static inline void wc_lc_flush(void) {
if (g_wc_lc_dirty && g_wc_lc_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_lc_tag << 4;
{ uint32_t _tmp[8] = {g_wc_lc_w0,g_wc_lc_w1,g_wc_lc_w2,g_wc_lc_w3,g_wc_lc_w4,g_wc_lc_w5,g_wc_lc_w6,g_wc_lc_w7}; l1_lc5p_wr_line(g_wc_lc_tag, _tmp); (void)base; if (g_trial_abort) return; }
g_wc_lc_dirty = 0u; } } static inline void wc_l2_flush(void) {
if (g_wc_l2_dirty && g_wc_l2_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_l2_tag << 4;
{ uint32_t _tmp[8] = {g_wc_l2_w0,g_wc_l2_w1,g_wc_l2_w2,g_wc_l2_w3,g_wc_l2_w4,g_wc_l2_w5,g_wc_l2_w6,g_wc_l2_w7}; l1_lc5p_wr_line(g_wc_l2_tag, _tmp); (void)base; if (g_trial_abort) return; }
g_wc_l2_dirty = 0u; } } static inline void wc_l3_flush(void) {
if (g_wc_l3_dirty && g_wc_l3_tag != 0xFFFFFFFFu) {
uint32_t base = g_wc_l3_tag << 4;
{ uint32_t _tmp[8] = {g_wc_l3_w0,g_wc_l3_w1,g_wc_l3_w2,g_wc_l3_w3,g_wc_l3_w4,g_wc_l3_w5,g_wc_l3_w6,g_wc_l3_w7}; l1_lc5p_wr_line(g_wc_l3_tag, _tmp); (void)base; if (g_trial_abort) return; }
g_wc_l3_dirty = 0u; } } static inline uint32_t wc_lc_load_lru(uint32_t widx) { uint32_t base = widx << 4, vic = 0u; uint32_t tk = ++g_wc_tick;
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
{ uint32_t _tmp[8]; l1_lc5p_rd_line(widx, _tmp); if (g_trial_abort) return 0u; g_wc_lc_w0=_tmp[0]; g_wc_lc_w1=_tmp[1]; g_wc_lc_w2=_tmp[2]; g_wc_lc_w3=_tmp[3]; g_wc_lc_w4=_tmp[4]; g_wc_lc_w5=_tmp[5]; g_wc_lc_w6=_tmp[6]; g_wc_lc_w7=_tmp[7]; }
g_wc_lc_tag = widx; g_wc_lc_dirty = 0u; g_wc_age0 = tk; return 0u;
} else if (vic == 1u) {
wc_lw_flush(); if (g_trial_abort) return 1u;
{ uint32_t _tmp[8]; l1_lc5p_rd_line(widx, _tmp); if (g_trial_abort) return 0u; g_wc_lw_w0=_tmp[0]; g_wc_lw_w1=_tmp[1]; g_wc_lw_w2=_tmp[2]; g_wc_lw_w3=_tmp[3]; g_wc_lw_w4=_tmp[4]; g_wc_lw_w5=_tmp[5]; g_wc_lw_w6=_tmp[6]; g_wc_lw_w7=_tmp[7]; }
g_wc_lw_tag = widx; g_wc_lw_dirty = 0u; g_wc_age1 = tk; return 1u;
} else if (vic == 2u) {
wc_l2_flush(); if (g_trial_abort) return 2u;
{ uint32_t _tmp[8]; l1_lc5p_rd_line(widx, _tmp); if (g_trial_abort) return 0u; g_wc_l2_w0=_tmp[0]; g_wc_l2_w1=_tmp[1]; g_wc_l2_w2=_tmp[2]; g_wc_l2_w3=_tmp[3]; g_wc_l2_w4=_tmp[4]; g_wc_l2_w5=_tmp[5]; g_wc_l2_w6=_tmp[6]; g_wc_l2_w7=_tmp[7]; }
g_wc_l2_tag = widx; g_wc_l2_dirty = 0u; g_wc_age2 = tk; return 2u;
} else {
wc_l3_flush(); if (g_trial_abort) return 3u;
{ uint32_t _tmp[8]; l1_lc5p_rd_line(widx, _tmp); if (g_trial_abort) return 0u; g_wc_l3_w0=_tmp[0]; g_wc_l3_w1=_tmp[1]; g_wc_l3_w2=_tmp[2]; g_wc_l3_w3=_tmp[3]; g_wc_l3_w4=_tmp[4]; g_wc_l3_w5=_tmp[5]; g_wc_l3_w6=_tmp[6]; g_wc_l3_w7=_tmp[7]; }
g_wc_l3_tag = widx; g_wc_l3_dirty = 0u; g_wc_age3 = tk; return 3u; } }
static inline uint16_t b_lc_rd(uint32_t i) {
if (g_trial_abort) return 0u;
if (i < 131072u) {
if (g_rd_ab13_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab13_left--; return g_lc5p[i];
} else {
uint32_t j = i - 131072u, wi = j >> 4, ln = j & 15u;
if (wi >= 2048u || g_rd_ab11_left == 0u) { g_trial_abort = 1u; return 0u; }
g_rd_ab11_left--; return (uint16_t)((ln & 1u) ? (g_lc4[wi][ln >> 1] >> 16) : (g_lc4[wi][ln >> 1] & 0xFFFFu)); } }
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
} } static inline uint16_t rd_g_lc_pool(uint32_t i) { uint32_t widx = i >> 4, slot;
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
return wc256_get_u16(g_wc_l3_w0, g_wc_l3_w1, g_wc_l3_w2, g_wc_l3_w3, g_wc_l3_w4, g_wc_l3_w5, g_wc_l3_w6, g_wc_l3_w7, i & 15u); }
static inline void wr_g_lc_pool(uint32_t i, uint16_t v) { uint32_t widx = i >> 4, slot;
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
} static inline void wc_lc_compact_copy(uint32_t dst_p, uint32_t off, uint32_t len) { uint32_t j;
for (j = 0u; j < len; j++) {
uint16_t v = rd_g_lc_pool(off + j); wr_g_lc_pool(dst_p + j, v); } }
static inline uint16_t lc_pool_lit(uint32_t i) { return (uint16_t)(rd_g_lc_pool(i) & 0x7FFFu); }
static inline uint32_t lc_get_off(uint32_t cid) { return (cid >= (8192u + 8192u)) ? (uint32_t)lc5_off_rd(cid - (8192u + 8192u)) : 0u; }
static inline uint32_t lc_clause_len(uint32_t off) { uint32_t k = 0u;
while (off + k < (1 ? g_lc5_top : g_lc_pool_top)) {
uint16_t raw = rd_g_lc_pool(off + k); k++;
if (raw & 0x8000u) return k;
} g_trial_abort = 1u; return 0u; } static inline __attribute__((unused)) uint32_t lc_clause_len_cap(uint32_t off, uint32_t cap) { uint32_t k = 0u;
while (off + k < (1 ? g_lc5_top : g_lc_pool_top)) {
uint16_t raw = rd_g_lc_pool(off + k); k++;
if (raw & 0x8000u) return k;
if (k > cap) return k;
} g_trial_abort = 1u; return cap + 1u; } static inline __attribute__((unused)) uint32_t lc_skip_pads(uint32_t p) { return p; }
static inline __attribute__((unused)) void lc_get_off_len(uint32_t cid, uint32_t *out_off, uint32_t *out_len) { uint32_t off = lc_get_off(cid); *out_off = off; *out_len = lc_clause_len(off); }
static inline __attribute__((unused)) int lc_is_del(uint32_t cid, uint8_t meta) { (void)cid; (void)meta; return ((meta & 0x80u) != 0u); }
static inline __attribute__((unused)) void lc_mark_del(uint32_t cid, uint8_t meta) { (void)meta; wr_g_lc_meta(cid, (uint8_t)(meta | 0x80u)); }
static uint32_t wc_vg4_miss(uint32_t wi) { uint32_t vic = 0u, min_a, tk = ++g_wc_vg4_tick, k;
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
l1_vg14_rd_line(wi, g_wc_vg4[vic]); if (g_trial_abort) return 0u;
g_wc_vg4_tag[vic] = wi; g_wc_vg4_age[vic] = tk; return vic; }
static inline uint16_t rd_g_vg_list_wc(uint32_t i) { uint32_t wi, lane, bp, s, tk;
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
bp = (lane << 4) - (lane << 1); return (uint16_t)w8_get_bits_c(g_wc_vg4[s], bp, 0x3FFFu, 14u); }
static inline void wr_g_vg_list(uint32_t i, uint16_t v) { uint32_t wi, lane, bp, tmp[8];
if (g_trial_abort || i >= 36864u) { g_trial_abort = 1u; return; }
div18_u32(i, &wi, &lane);
if (wi >= 2048u || g_rd_ab11_left == 0u || g_wr_ab11_left == 0u) { g_trial_abort = 1u; return; }
g_rd_ab11_left--; g_wr_ab11_left--; w8_load(tmp, g_vg_list14[wi]); bp = (lane << 4) - (lane << 1); w8_set_bits_c(tmp, bp, 0x3FFFu, (uint32_t)v); w8_store(g_vg_list14[wi], tmp); }
static void b3_init_global_caps(void) {} static void b3_commit_trial_caps(void) {}
static inline void b3_reset_caps(void) { g_rd_ab6_left = B3_CAP_RD_AB6; g_wr_ab6_left = B3_CAP_WR_AB6; g_rd_ab7_left = B3_CAP_RD_AB7; g_wr_ab7_left = B3_CAP_WR_AB7;
g_rd_ab8_left = B3_CAP_RD_AB8; g_wr_ab8_left = B3_CAP_WR_AB8; g_rd_ab9_left = B3_CAP_RD_AB9; g_wr_ab9_left = B3_CAP_WR_AB9; g_rd_ab10_left = B3_CAP_RD_AB10; g_wr_ab10_left = B3_CAP_WR_AB10;
g_rd_ab11_left = B3_CAP_RD_AB11; g_wr_ab11_left = B3_CAP_WR_AB11; g_rd_ab12_left = B3_CAP_RD_AB12; g_wr_ab12_left = B3_CAP_WR_AB12; g_rd_ab13_left = B3_CAP_RD_AB13; g_wr_ab13_left = B3_CAP_WR_AB13;
g_rd_ab14_left = B3_CAP_RD_AB14; g_wr_ab14_left = B3_CAP_WR_AB14; g_rd_ab15_left = B3_CAP_RD_AB15; g_wr_ab15_left = B3_CAP_WR_AB15; g_wc_ab2_rd_left = B3_CAP_WC_AB2_RD; g_wc_ab2_wr_left = B3_CAP_WC_AB2_WR;
g_wc_ab3_rd_left = B3_CAP_WC_AB3_RD; g_wc_ab3_wr_left = B3_CAP_WC_AB3_WR;
g_rd_ab3_left = B3_CAP_RD_AB3; g_wr_ab3_left = B3_CAP_WR_AB3; g_rd_ab4_left = B3_CAP_RD_AB4; g_wr_ab4_left = B3_CAP_WR_AB4; g_rd_ab5_left = B3_CAP_RD_AB5; g_wr_ab5_left = B3_CAP_WR_AB5;
g_ge_x2_left = B3_CAP_GE_X2; g_ge_a2_left = B3_CAP_GE_A2; g_ge_x4lm_left = B3_CAP_GE_X4LM; g_ge_fa_left = B3_CAP_GE_FA; g_cdcl_iter_left = B3_CAP_CDCL_ITER; g_lw_step_left = B3_CAP_LW_STEP; g_rl_pin_step_left = B3_CAP_RL_PIN_STEP; g_rl_scan_left = B3_CAP_RL_SCAN; g_rl_wscan_left = B3_CAP_RL_WSCAN; g_add_bin_left = B3_CAP_ADD_BIN; g_lr_wstep_left = B3_CAP_LR_WSTEP; g_ac_scan_left = B3_CAP_AC_SCAN;
g_rl_att_left = B3_CAP_RL_ATT; g_sl_wstep_left = B3_CAP_SL_WSTEP; g_vmtf_step_left = B3_CAP_VMTF_STEP; g_enq_sub_left = B3_CAP_ENQ_SUB;
g_lc_pool_ops_left = B3_CAP_LC_POOL_OPS; g_rsub_ops_left = B3_CAP_RSUB_OPS; g_uf_steps_left = B3_CAP_UF_STEPS; g_lr_step_left = B3_CAP_LR_STEP; g_ac_step_left = B3_CAP_AC_STEP; g_hs_call_left = B3_CAP_HS_CALL; g_aux_call_left = B3_CAP_AUX_CALL;
wc_all_reset(); l1_all_reset(); } static inline uint32_t pin_mask_word(uint32_t i) {
if (i == 0u) return (uint32_t)B3_PM0;
if (i == 1u) return (uint32_t)B3_PM1;
if (i == 2u) return (uint32_t)B3_PM2;
if (i == 3u) return (uint32_t)B3_PM3;
if (i == 4u) return (uint32_t)B3_PM4;
if (i == 5u) return (uint32_t)B3_PM5;
if (i == 6u) return (uint32_t)B3_PM6;
return (uint32_t)B3_PM7; } static inline uint32_t shl1_32(uint32_t s) { uint32_t x = 1u;
if (s & 1u) x <<= 1;
if (s & 2u) x <<= 2;
if (s & 4u) x <<= 4;
if (s & 8u) x <<= 8;
if (s & 16u) x <<= 16;
return x; } static inline uint16_t shl1_16(uint32_t s) { uint32_t x = 1u;
if (s & 1u) x <<= 1;
if (s & 2u) x <<= 2;
if (s & 4u) x <<= 4;
if (s & 8u) x <<= 8;
return (uint16_t)x; } static inline uint32_t shl_u32(uint32_t x, uint32_t s) {
if (s & 1u) x <<= 1;
if (s & 2u) x <<= 2;
if (s & 4u) x <<= 4;
if (s & 8u) x <<= 8;
if (s & 16u) x <<= 16;
return x; } static inline uint32_t shr_u32(uint32_t x, uint32_t s) {
if (s & 1u) x >>= 1;
if (s & 2u) x >>= 2;
if (s & 4u) x >>= 4;
if (s & 8u) x >>= 8;
if (s & 16u) x >>= 16;
return x; } static inline uint32_t shl_pair_u32(uint32_t x, uint32_t k) {
if (k & 1u) x <<= 2;
if (k & 2u) x <<= 4;
if (k & 4u) x <<= 8;
if (k & 8u) x <<= 16;
return x; } static inline uint32_t shr_pair_u32(uint32_t x, uint32_t k) {
if (k & 1u) x >>= 2;
if (k & 2u) x >>= 4;
if (k & 4u) x >>= 8;
if (k & 8u) x >>= 16;
return x; } static inline uint32_t bit_at32(uint32_t x, uint32_t s) { return shr_u32(x, s) & 1u; }
static inline uint32_t mul_u32(uint32_t a, uint32_t b) { uint32_t r = 0u, i;
for (i = 0u; i < 32u; i++) {
if (b & 1u) r += a;
a <<= 1; b >>= 1;
if (b == 0u) break;
} return r; } static inline uint16_t b_rd_uf(uint32_t i) { return b_lc_rd(0u + i); }
static inline void b_wr_uf(uint32_t i, uint16_t v) { b_lc_wr(0u + i, v); }
static inline uint16_t b_rd_mc(uint32_t i) { return rd_g_msg_cv_lit(i); }
static inline void b_wr_mc(uint32_t i, uint16_t v) { wr_g_msg_cv_lit(i, v); }
static inline uint16_t b_rd_lv(uint32_t base, uint32_t j) { return b_lc_rd(base + j); }
static inline void b_wr_lv(uint32_t base, uint32_t j, uint16_t v) { b_lc_wr(base + j, v); }
static inline uint16_t lit_neg(uint16_t l) { return (uint16_t)(l ^ 1u); }
static inline uint32_t lit_var(uint16_t l) { return (uint32_t)(l >> 1); }
static inline uint8_t get_assign(uint32_t v) { return (uint8_t)(shr_pair_u32(wc_rd_g_assign(v >> 4), v & 15u) & 3u); }
static inline void set_assign(uint32_t v, uint8_t val) { uint32_t idx = v >> 4, k = v & 15u; wc_wr_g_assign(idx,(wc_rd_g_assign(idx) & ~shl_pair_u32(3u, k)) | shl_pair_u32((uint32_t)val & 3u, k)); }
static inline uint8_t get_seen(uint32_t v) { return (uint8_t)((rd_g_seen(v >> 5) & shl1_32(v & 31u)) != 0u); }
static inline void set_seen(uint32_t v, uint8_t val) { uint32_t idx = v >> 5, bit = shl1_32(v & 31u), cur = rd_g_seen(idx); wr_g_seen(idx, val ? (cur | bit) : (cur & ~bit)); }
static inline uint8_t get_elim(uint32_t v) { return (uint8_t)((rd_g_elim_flag(v >> 5) & shl1_32(v & 31u)) != 0u); }
static inline __attribute__((unused)) void set_elim(uint32_t v, uint8_t val) { uint32_t idx = v >> 5, bit = shl1_32(v & 31u), cur = rd_g_elim_flag(idx); wr_g_elim_flag(idx, val ? (cur | bit) : (cur & ~bit)); }
static inline uint8_t get_phase(uint32_t v) { return (uint8_t)((rd_g_phase(v >> 5) & shl1_32(v & 31u)) != 0u); }
static inline void set_phase(uint32_t v, uint8_t val) { uint32_t idx = v >> 5, bit = shl1_32(v & 31u), cur = rd_g_phase(idx); wr_g_phase(idx, val ? (cur | bit) : (cur & ~bit)); }
static inline uint8_t get_target_phase(uint32_t v) { return (uint8_t)((rd_g_target_phase(v >> 5) & shl1_32(v & 31u)) != 0u); }
static inline uint8_t get_target_valid(uint32_t v) { return (uint8_t)((rd_g_target_valid(v >> 5) & shl1_32(v & 31u)) != 0u); }
static inline uint8_t lit_val(uint16_t l) { uint8_t a = get_assign(lit_var(l));
if (a == 0u) return 0u;
if ((l & 1u) == 0u) return a;
return (uint8_t)((a == 1u) ? 2u : 1u); } static inline uint32_t get_reason(uint32_t v) { uint32_t idx = v >> 4, k = v & 15u; uint32_t rk = shr_pair_u32(wc_rd_g_rkind(idx), k) & 3u; uint32_t raw;
if (rk == 0u) return 0xFFFFFFFFu;
raw = (uint32_t)wc_rd_rlo(v);
if (rk == 3u) return 0x80000000u | raw;
if (rk == 2u) return 0x40000000u | raw;
return raw; } static inline void set_reason(uint32_t v, uint32_t rsn) { uint32_t idx = v >> 4, k = v & 15u; uint32_t rk = (rsn == 0xFFFFFFFFu) ? 0u : (rsn & 0x80000000u) ? 3u : (rsn & 0x40000000u) ? 2u : 1u;
wc_wr_g_rkind(idx,(wc_rd_g_rkind(idx) & ~shl_pair_u32(3u, k)) | shl_pair_u32(rk, k));
if (rk != 0u) {
wc_wr_rlo(v, (uint16_t)(rsn & 0xFFFFu)); } } static inline uint32_t i_log10_u32(uint32_t x) {
if (x < 10u) return 1u;
if (x < 100u) return 2u;
if (x < 1000u) return 3u;
if (x < 10000u) return 4u;
if (x < 100000u) return 5u;
if (x < 1000000u) return 6u;
return 7u; }
static inline uint32_t i_log2_u32(uint32_t x) { uint32_t r = 0u; while (x > 1u) { x >>= 1; r++; } return r; }
static inline uint32_t i_sqrt_u32(uint32_t x) { uint32_t r = 0u, bit = 1u << 14;
while (bit > x) bit >>= 2;
while (bit != 0u) {
if (x >= r + bit) { x -= r + bit; r = (r >> 1) + bit; }
else r >>= 1;
bit >>= 2; } return r; } static inline uint32_t v10_rand32(void) { uint32_t x = g_rand_state;
if (x == 0u) x = 0x42696942u;
x ^= x << 13; x ^= x >> 17; x ^= x << 5; g_rand_state = x; return x; }
static void solver_clear_mutable(void) { uint32_t i, xs = g_phase_seed ? g_phase_seed : 0x42696942u;
for (i = 0u; i < (11520u >> 5); i++) {
uint32_t iph; xs ^= xs << 13; xs ^= xs >> 17; xs ^= xs << 5; iph = (1u == 1u) ? 0xFFFFFFFFu : (1u == 0u) ? 0u : xs; wr_g_seen(i, (0u)); wr_g_phase(i, (iph)); wr_g_best_phase(i, (iph)); wr_g_best_valid(i, (0u));
wr_g_target_phase(i, (iph)); wr_g_target_valid(i, (0u)); wr_g_elim_flag(i, (0u)); wr_g_min_poison(i, 0u); wr_g_min_rem(i, 0u); }
for (i = 0u; i < 12u; i++) { g_mp_dirty[i] = 0u; g_mr_dirty[i] = 0u; }
for (i = 768u; i < 1024u; i++) wr_g_msg_cv_lit(i, (0u));
for (i = 0u; i < (11520u >> 4); i++) { wc_wr_g_assign(i,(0u)); wc_wr_g_rkind(i,(0u));
}
{ uint32_t _wi; for (_wi = 0u; _wi < (11520u >> 5); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab6_left) g_wr_ab6_left--; else g_trial_abort = 1u; } g_in_heap[_wi] = 0u; } g_wc_ih_tag = 0xFFFFFFFFu; g_wc_ih_dirty = 0u; }
{ uint32_t _wi; for (_wi = 0u; _wi < (11520u >> 4); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab7_left) g_wr_ab7_left--; else g_trial_abort = 1u; } g_bin_has[_wi] = 0u; } g_wc_bh_tag = 0xFFFFFFFFu; g_wc_bh_dirty = 0u; }
for (i = 0u; i < 11520u; i++) {
wr_g_level(i, (0u)); wc_wr_act(i,(0u)); wr_g_hpos(i, (0xFFFFu)); wr_g_vmtf_prev(i, (0xFFFFu)); wr_g_vmtf_next(i, (0xFFFFu)); wr_g_vmtf_stamp(i, (0u)); }
for (i = 0u; i < (11520u << 1); i++) {
wr_g_bin_head(i, (0xFFFFu)); wr_g_lw_head(i, (0xFFFFu)); } set_assign(0u, 2u); b_wr_uf(0u, 0u); g_nvars = 1u; g_ngates = 0u; g_ic_ncls = 0u; g_ic_pool_top = 0u; lc_all_reset(); g_lc_ncls = 0u; g_lc_pool_top = 0u;
g_lc3_ncls = 0u; g_lc4_ncls = 0u; g_lc5_ncls = 0u; g_lc5_top = 0u;
{ uint32_t _wi; wc_lw_wb_flush(); for (_wi = 0u; _wi < (11520u >> 4); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab7_left) g_wr_ab7_left--; else g_trial_abort = 1u; } g_lw_has[_wi] = 0u; } wc_lw_wb_reset(); }
g_bin_nslots = 0u; g_trail_top = 0u; g_qhead = 0u; g_dlevel = 0u; g_max_trail = 0u; g_best_trail = 0u; g_target_trail = 0u; g_act_inc = 256u; g_act_inc_q8 = 256u << 8; g_max_act = 256u; g_heap_size = 0u;
g_vmtf_head = 0xFFFFu; g_vmtf_tail = 0xFFFFu; g_vmtf_search = 0xFFFFu; g_vmtf_cur_stamp = 0u; g_analyzed_len = 0u; g_conflicts = 0u; g_propagations = 0u; g_decisions = 0u; g_restarts = 0u; g_wipes = 0u;
g_stable_mode = (0 == 2 || 0) ? 1u : 0u; g_switched = 0u; g_mode_span = 1000u; g_mode_next_switch = 1000u; g_mode_props_start = 0u; g_mode_props_limit = 0u; g_mode_cnt = 0u; g_avg_cnt = 0u;
g_sluby_u = 1u; g_sluby_v = 1u; g_next_srest = (1u << 10u); g_lbd_fast = 16u << 16; g_lbd_slow = 16u << 16; g_focused_rest_next = 1u; g_focused_restarts = 0u; g_next_reduce = 1000u;
g_next_rephase = 1000u; g_rephased = 0u; g_rephase_type_idx = 0u; g_randec_left = 0u; g_randec_cnt = 0u; g_next_randec = 500u; g_rand_state = g_phase_seed ? g_phase_seed : 0x42696942u;
g_tier1_cur = (0 || (0 && 0 == 2)) ? 2u : 2u; g_tier2_cur = (0 || (0 && 0 == 2)) ? 7u : 4u; g_l0_units_found = 0u; g_stat_sum_len = 0ULL; g_stat_sum_lbd = 0ULL;
g_viv_cursor = 0u; g_viv_calls = 0u; g_viv_tried = 0u; g_viv_str = 0u; g_viv_lits_cut = 0u; g_viv_bin = 0u; g_viv_unit = 0u; g_unsat_root = 0u; g_trial_abort = 0u; g_build_overflow = 0u; }
static inline void enqueue_lit(uint16_t l, uint32_t rsn) { uint32_t v = lit_var(l); uint8_t cur = get_assign(v); uint8_t want = (uint8_t)((l & 1u) ? 2u : 1u);
if (cur != 0u) {
if (cur != want && g_dlevel == 0u) g_unsat_root = 1u;
return; } set_assign(v, want);
if (g_dlevel > 0u) set_phase(v, (uint8_t)(want == 1u ? 1u : 0u));
wr_g_level(v, ((uint16_t)g_dlevel)); set_reason(v, rsn); wc_wr_g_trail(g_trail_top++,(l)); }
static void enqueue_lit_sub(uint16_t l, uint32_t gid, uint32_t sub) {
if (!dec_enq_sub()) return;
uint32_t v = lit_var(l);
if (get_assign(v) != 0u) {
uint8_t want = (uint8_t)((l & 1u) ? 2u : 1u);
if (get_assign(v) != want && g_dlevel == 0u) g_unsat_root = 1u;
return; } wr_g_reason_sub(v, (uint8_t)sub); enqueue_lit(l, gid); }
static inline void add_bin_watch(uint16_t l, uint16_t other) { uint32_t s = g_bin_nslots;
if (s >= 16384u) return;
g_bin_nslots = s + 1u; wr_g_bin_other(s, (other)); wr_g_bin_next(s, (rd_g_bin_head(l))); wr_g_bin_head(l, ((uint16_t)s)); set_bin_has(l, 1); }
static int add_bin_clause(uint16_t a, uint16_t b) {
if (!dec_add_bin()) return 0;
uint16_t na, s, lim = 0u; uint8_t va = lit_val(a), vb = lit_val(b);
if (va == 1u || vb == 1u || (a ^ b) == 1u) return 1;
if (va == 2u && vb == 2u) { g_unsat_root = 1u; return 0; }
if (va == 2u) { enqueue_lit(b, 0xFFFFFFFFu); return 1; }
if (vb == 2u || a == b) { enqueue_lit(a, 0xFFFFFFFFu); return 1; }
na = lit_neg(a); s = rd_g_bin_head(na);
while (s != 0xFFFFu && lim < 64u) {
if (rd_g_bin_other(s) == b) return 1;
s = rd_g_bin_next(s); lim++; }
if (g_bin_nslots + 2u > 16384u) return 0;
add_bin_watch(na, b); add_bin_watch(lit_neg(b), a); return 1; }
static inline void attach_lw(uint16_t l, uint32_t slot, uint16_t blit) { wc_wr_lwn(slot,wc_rd_lwh(l)); wc_wr_lwb(slot,blit); wc_wr_lwh(l,(lw_t)slot); set_lw_has(l, 1); }
static inline void enqueue_lit_sub(uint16_t l, uint32_t gid, uint32_t sub);
static uint32_t g_confl_rsn; static uint16_t g_confl_l0, g_confl_l1, g_confl_l2, g_confl_l3;
static uint8_t g_confl_len; static inline uint32_t gate_pin_count(uint32_t kind);
static uint32_t gate_subclause(uint32_t gid, uint32_t sub, uint16_t *o0, uint16_t *o1, uint16_t *o2, uint16_t *o3) { uint32_t k, is_lm = 0u; uint16_t a = 0u, b = 0u, c = 0u, d = 0u, e = 0u;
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
uint32_t s = sub - 12u; *o0 = (s & 4u) ? a : na; *o1 = (s & 2u) ? b : nb; *o2 = (s & 1u) ? c : nc; { uint32_t parity = ((s >> 2) ^ (s >> 1) ^ s) & 1u; *o3 = parity ? nd : d; } return 4u; }
} else if (k == 4u) {
*o0 = (sub & 4u) ? a : na; *o1 = (sub & 2u) ? b : nb; *o2 = (sub & 1u) ? c : nc; { uint32_t parity = ((sub >> 2) ^ (sub >> 1) ^ sub) & 1u; *o3 = parity ? nd : d; } return 4u;
} else {
if (sub == 0u) { *o0 = a; *o1 = b; *o2 = c; *o3 = nd; }
else { *o0 = na; *o1 = nb; *o2 = nc; *o3 = d; }
return 4u; } } static inline int gw_check3(uint32_t gid, uint32_t sub, uint16_t l0, uint16_t l1, uint16_t l2) { uint8_t v0 = lit_val(l0), v1 = lit_val(l1), v2 = lit_val(l2);
if (v0 == 1u || v1 == 1u || v2 == 1u) return 0;
if (v0 == 2u && v1 == 2u) {
if (v2 == 2u) {
g_confl_rsn = 0x20000000u; g_confl_l0 = l0; g_confl_l1 = l1; g_confl_l2 = l2; g_confl_len = 3u; return 1; } enqueue_lit_sub(l2, gid, sub);
} else if (v0 == 2u && v2 == 2u) {
enqueue_lit_sub(l1, gid, sub);
} else if (v1 == 2u && v2 == 2u) {
enqueue_lit_sub(l0, gid, sub); } return 0; } static inline int gw_check4(uint32_t gid, uint32_t sub, uint16_t l0, uint16_t l1, uint16_t l2, uint16_t l3) {
uint8_t v0 = lit_val(l0), v1 = lit_val(l1), v2 = lit_val(l2), v3 = lit_val(l3);
if (v0 == 1u || v1 == 1u || v2 == 1u || v3 == 1u) return 0;
{ uint32_t nf = (v0 == 2u ? 1u : 0u) + (v1 == 2u ? 1u : 0u) + (v2 == 2u ? 1u : 0u) + (v3 == 2u ? 1u : 0u);
if (nf == 4u) {
g_confl_rsn = 0x20000000u; g_confl_l0 = l0; g_confl_l1 = l1; g_confl_l2 = l2; g_confl_l3 = l3; g_confl_len = 4u; return 1; }
if (nf == 3u) {
uint16_t u = (v0 == 0u) ? l0 : (v1 == 0u) ? l1 : (v2 == 0u) ? l2 : l3; enqueue_lit_sub(u, gid, sub); } } return 0; }
static inline int gw_check3_v(uint32_t gid, uint32_t sub, uint16_t l0, uint8_t v0, uint16_t l1, uint8_t v1, uint16_t l2, uint8_t v2) {
if (v0 == 1u || v1 == 1u || v2 == 1u) return 0;
if (v0 == 2u && v1 == 2u) {
if (v2 == 2u) {
g_confl_rsn = 0x20000000u; g_confl_l0 = l0; g_confl_l1 = l1; g_confl_l2 = l2; g_confl_len = 3u; return 1; } enqueue_lit_sub(l2, gid, sub); return 2;
} else if (v0 == 2u && v2 == 2u) {
enqueue_lit_sub(l1, gid, sub); return 2;
} else if (v1 == 2u && v2 == 2u) {
enqueue_lit_sub(l0, gid, sub); return 2; } return 0; } static inline uint8_t neg_v(uint8_t v) { return (v == 0u) ? 0u : (uint8_t)(3u - v); }
static int eval_x2_prop(uint32_t gid) {
if (!dec_ge_x2()) return 0;
uint16_t a = 0u, b = 0u, c = 0u; gpk_rd_x2(gid, &a, &b, &c); { uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c); uint32_t nu = (va == 0u ? 1u : 0u) + (vb == 0u ? 1u : 0u) + (vc == 0u ? 1u : 0u);
if (nu > 1u) return 0;
{ uint32_t ba = (va == 1u ? 1u : 0u), bb = (vb == 1u ? 1u : 0u), bc = (vc == 1u ? 1u : 0u);
if (nu == 0u) {
if ((ba ^ bb ^ bc) == 0u) return 0;
if (ba && bb && bc) { g_confl_l0=lit_neg(a); g_confl_l1=lit_neg(b); g_confl_l2=lit_neg(c); }
else if (ba && !bb && !bc) { g_confl_l0=lit_neg(a); g_confl_l1=b; g_confl_l2=c; }
else if (!ba && bb && !bc) { g_confl_l0=a; g_confl_l1=lit_neg(b); g_confl_l2=c; }
else { g_confl_l0=a; g_confl_l1=b; g_confl_l2=lit_neg(c); }
g_confl_rsn = 0x20000000u; g_confl_len = 3u; return 1; }
if (va == 0u) enqueue_lit_sub((bb ^ bc) ? a : lit_neg(a), gid, bb ? (bc ? 0u : 2u) : (bc ? 3u : 1u));
else if (vb == 0u) enqueue_lit_sub((ba ^ bc) ? b : lit_neg(b), gid, ba ? (bc ? 0u : 1u) : (bc ? 3u : 2u));
else enqueue_lit_sub((ba ^ bb) ? c : lit_neg(c), gid, ba ? (bb ? 0u : 1u) : (bb ? 2u : 3u));
return 0; } } } static int eval_a2_prop(uint32_t gid) {
if (!dec_ge_a2()) return 0;
uint16_t a = 0u, b = 0u, c = 0u; gpk_rd_a2(gid - g_off_a2, &a, &b, &c); return gw_check3(gid, 0u, c, lit_neg(a), lit_neg(b)); }
static int eval_x4lm_prop(uint32_t gid) {
if (!dec_ge_x4lm()) return 0;
uint32_t is_lm = 0u; uint16_t a = 0u, b = 0u, c = 0u, d = 0u; gpk_rd_x4(gid - g_off_x4, &is_lm, &a, &b, &c, &d);
if (!is_lm) {
uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c), vd = lit_val(d); uint32_t nu = (va == 0u ? 1u : 0u) + (vb == 0u ? 1u : 0u) + (vc == 0u ? 1u : 0u) + (vd == 0u ? 1u : 0u);
if (nu > 1u) return 0;
{ uint32_t ba = (va == 1u ? 1u : 0u), bb = (vb == 1u ? 1u : 0u), bc = (vc == 1u ? 1u : 0u), bd = (vd == 1u ? 1u : 0u);
if (nu == 0u) {
if ((ba ^ bb ^ bc ^ bd) == 0u) return 0;
g_confl_l0 = ba ? lit_neg(a) : a; g_confl_l1 = bb ? lit_neg(b) : b; g_confl_l2 = bc ? lit_neg(c) : c; g_confl_l3 = bd ? lit_neg(d) : d; g_confl_rsn = 0x20000000u; g_confl_len = 4u; return 1; } {
uint32_t fa = (va == 0u) ? (bb ^ bc ^ bd) : (ba ^ 1u); uint32_t fb = (vb == 0u) ? (ba ^ bc ^ bd) : (bb ^ 1u); uint32_t fc = (vc == 0u) ? (ba ^ bb ^ bd) : (bc ^ 1u); uint32_t s = (fa << 2) | (fb << 1) | fc;
uint16_t force = (va == 0u) ? (fa ? a : lit_neg(a)) : (vb == 0u) ? (fb ? b : lit_neg(b)) : (vc == 0u) ? (fc ? c : lit_neg(c)) : ((ba^bb^bc) ? d : lit_neg(d)); enqueue_lit_sub(force, gid, s); } return 0; } }
if (gw_check4(gid, 0u, a, b, c, lit_neg(d))) return 1;
if (gw_check4(gid, 1u, lit_neg(a), lit_neg(b), lit_neg(c), d)) return 1;
return 0; } static int eval_fa_prop(uint32_t gid) {
if (!dec_ge_fa()) return 0;
uint16_t a = 0u, b = 0u, c = 0u, d = 0u, e = 0u; gpk_rd_fa(gid - g_off_fa, &a, &b, &c, &d, &e); { uint16_t na = lit_neg(a), nb = lit_neg(b), nc = lit_neg(c), nd = lit_neg(d), ne = lit_neg(e);
uint8_t va = lit_val(a), vb = lit_val(b), vc = lit_val(c), vd = lit_val(d), ve = lit_val(e); uint8_t vna = neg_v(va), vnb = neg_v(vb), vnc = neg_v(vc), vnd = neg_v(vd), vne = neg_v(ve); int rc;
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
{ uint32_t nu = (va == 0u ? 1u : 0u) + (vb == 0u ? 1u : 0u) + (vc == 0u ? 1u : 0u) + (vd == 0u ? 1u : 0u);
if (nu <= 1u) {
uint32_t ba = (va == 1u ? 1u : 0u), bb = (vb == 1u ? 1u : 0u), bc = (vc == 1u ? 1u : 0u), bd = (vd == 1u ? 1u : 0u);
if (nu == 0u) {
if ((ba ^ bb ^ bc ^ bd) != 0u) {
g_confl_l0 = ba ? na : a; g_confl_l1 = bb ? nb : b; g_confl_l2 = bc ? nc : c; g_confl_l3 = bd ? nd : d; g_confl_rsn = 0x20000000u; g_confl_len = 4u; return 1; }
} else {
uint32_t fa = (va == 0u) ? (bb ^ bc ^ bd) : (ba ^ 1u); uint32_t fb = (vb == 0u) ? (ba ^ bc ^ bd) : (bb ^ 1u); uint32_t fc = (vc == 0u) ? (ba ^ bb ^ bd) : (bc ^ 1u); uint32_t s = (fa << 2) | (fb << 1) | fc;
uint16_t force = (va == 0u) ? (fa ? a : na) : (vb == 0u) ? (fb ? b : nb) : (vc == 0u) ? (fc ? c : nc) : ((ba^bb^bc) ? d : nd); enqueue_lit_sub(force, gid, 12u + s); } } } return 0; } }
static inline int eval_gate_prop(uint32_t gid) {
if (gid < g_off_a2) return eval_x2_prop(gid);
if (gid < g_off_x4) return eval_a2_prop(gid);
if (gid < g_off_fa) return eval_x4lm_prop(gid);
return eval_fa_prop(gid); } static void rebuild_irred_watches(void) { uint32_t i, tot = 0u; wc_lc_reset(); g_wc_vg_tag = 0xFFFFFFFFu; { uint32_t nx2 = 0u, na2 = 0u, nx4 = 0u, nfa = 0u, nb_pair = 0u;
for (i = 0u; i < g_ngates && !g_unsat_root && !g_trial_abort; i++) {
uint16_t r0 = b_rd_g0(i), r1 = b_rd_g1(i), r2 = b_rd_g2(i); uint32_t k = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint16_t a = (uint16_t)(r0 & 0x7FFFu), b = (uint16_t)(r1 & 0x7FFFu), c = (uint16_t)(r2 & 0x7FFFu);
if (k == 0u) {
if (nb_pair + 2u > 8192u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
b_lc_wr(24576u + nb_pair++, a); b_lc_wr(24576u + nb_pair++, b);
} else if (k == 2u) {
if (nb_pair + 4u > 8192u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
b_lc_wr(24576u + nb_pair++, lit_neg(c)); b_lc_wr(24576u + nb_pair++, a); b_lc_wr(24576u + nb_pair++, lit_neg(c)); b_lc_wr(24576u + nb_pair++, b); na2++;
} else if (k == 1u) nx2++;
else if (k == 4u || k == 5u) nx4++;
else if (k == 3u) nfa++;
else { g_build_overflow = 1u; g_trial_abort = 1u; return; }
}
if (nx2 > ((1024u + 64u) * 5u) || na2 > ((128u + 64u) * 5u) || nx4 > (256u * 4u) || nfa > ((1024u + 256u) * 3u)) {
g_build_overflow = 1u; g_trial_abort = 1u; return; } g_ng_x2 = nx2; g_ng_a2 = na2; g_ng_x4 = nx4; g_ng_fa = nfa; g_off_a2 = nx2; g_off_x4 = nx2 + na2; g_off_fa = nx2 + na2 + nx4;
for (i = 0u; i < 11520u; i++) b_lc_wr(i, 0u);
{ uint32_t cx2 = 0u, ca2 = 0u, cx4 = 0u, cfa = 0u;
for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
uint16_t r0 = b_rd_g0(i), r1 = b_rd_g1(i), r2 = b_rd_g2(i); uint32_t k = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint16_t a = (uint16_t)(r0 & 0x7FFFu), b = (uint16_t)(r1 & 0x7FFFu), c = (uint16_t)(r2 & 0x7FFFu); uint16_t d = (uint16_t)(b_rd_g3(i) & 0x7FFFu), e = (uint16_t)(b_rd_g4(i) & 0x7FFFu); uint32_t np = gate_pin_count(k);
uint32_t v0, v1, v2, v3, v4;
if (k == 0u) continue;
if (k == 1u) gpk_wr_x2(cx2++, a, b, c);
else if (k == 2u) gpk_wr_a2(ca2++, a, b, c);
else if (k == 4u) gpk_wr_x4(cx4++, 0u, a, b, c, d);
else if (k == 5u) gpk_wr_x4(cx4++, 1u, a, b, c, d);
else gpk_wr_fa(cfa++, a, b, c, d, e);
v0 = lit_var(a); v1 = lit_var(b); v2 = (np > 2u) ? lit_var(c) : 0u; v3 = (np > 3u) ? lit_var(d) : 0u; v4 = (np > 4u) ? lit_var(e) : 0u;
if (v0 > 0u) b_lc_wr(v0, (uint16_t)(b_lc_rd(v0) + 1u));
if (v1 > 0u && v1 != v0) b_lc_wr(v1, (uint16_t)(b_lc_rd(v1) + 1u));
if (np > 2u && v2 > 0u && v2 != v0 && v2 != v1) b_lc_wr(v2, (uint16_t)(b_lc_rd(v2) + 1u));
if (np > 3u && v3 > 0u && v3 != v0 && v3 != v1 && v3 != v2) b_lc_wr(v3, (uint16_t)(b_lc_rd(v3) + 1u));
if (np > 4u && v4 > 0u && v4 != v0 && v4 != v1 && v4 != v2 && v4 != v3) b_lc_wr(v4, (uint16_t)(b_lc_rd(v4) + 1u));
} } g_ngates = g_off_fa + nfa;
for (i = 0u; i < 11520u; i++) {
uint32_t c = (uint32_t)b_lc_rd(i);
if (tot + c > 36864u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
wc_wr_g_vg_head(i,(uint16_t)tot); b_lc_wr(11520u + i, (uint16_t)tot); tot += c; } { uint32_t cx2 = 0u, ca2 = 0u, cx4 = 0u, cfa = 0u; uint32_t raw_ng = 0u; (void)cx2; (void)ca2; (void)cx4; (void)cfa; (void)raw_ng;
g_wc_x2_tag = 0xFFFFFFFFu; g_wc_a2_tag = 0xFFFFFFFFu; g_wc_x4_tag = 0xFFFFFFFFu; g_wc_fa_tag = 0xFFFFFFFFu; g_wc_x2_tag2[0]=g_wc_x2_tag2[1]=0xFFFFFFFFu; g_wc_fa_tag2[0]=g_wc_fa_tag2[1]=0xFFFFFFFFu;
for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
uint16_t a=0u, b=0u, c=0u, d=0u, e=0u, cur; uint32_t is_lm = 0u, np, v0, v1, v2, v3, v4;
if (i < g_off_a2) { gpk_rd_x2(i, &a, &b, &c); np = 3u; }
else if (i < g_off_x4) { gpk_rd_a2(i - g_off_a2, &a, &b, &c); np = 3u; }
else if (i < g_off_fa) { gpk_rd_x4(i - g_off_x4, &is_lm, &a, &b, &c, &d); np = 4u; }
else { gpk_rd_fa(i - g_off_fa, &a, &b, &c, &d, &e); np = 5u; }
v0 = lit_var(a); v1 = lit_var(b); v2 = (np > 2u) ? lit_var(c) : 0u; v3 = (np > 3u) ? lit_var(d) : 0u; v4 = (np > 4u) ? lit_var(e) : 0u;
if (v0 > 0u) { cur = b_lc_rd(11520u + v0); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v0, (uint16_t)(cur + 1u)); }
if (v1 > 0u && v1 != v0) { cur = b_lc_rd(11520u + v1); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v1, (uint16_t)(cur + 1u)); }
if (np > 2u && v2 > 0u && v2 != v0 && v2 != v1) { cur = b_lc_rd(11520u + v2); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v2, (uint16_t)(cur + 1u)); }
if (np > 3u && v3 > 0u && v3 != v0 && v3 != v1 && v3 != v2) { cur = b_lc_rd(11520u + v3); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v3, (uint16_t)(cur + 1u)); }
if (np > 4u && v4 > 0u && v4 != v0 && v4 != v1 && v4 != v2 && v4 != v3) { cur = b_lc_rd(11520u + v4); wr_g_vg_list(cur, (uint16_t)i); b_lc_wr(11520u + v4, (uint16_t)(cur + 1u)); }
} }
for (i = 0u; i < (11520u << 1); i++) { wr_g_bin_head(i, 0xFFFFu); wr_g_lw_head(i, 0xFFFFu); }
{ uint32_t _wi; for (_wi = 0u; _wi < (11520u >> 4); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab7_left) g_wr_ab7_left--; else g_trial_abort = 1u; } g_bin_has[_wi] = 0u; } g_wc_bh_tag = 0xFFFFFFFFu; g_wc_bh_dirty = 0u; }
g_bin_nslots = 0u;
for (i = 0u; i < nb_pair && !g_unsat_root && !g_trial_abort; i += 2u) {
uint16_t ba = b_lc_rd(24576u + i); uint16_t bb = b_lc_rd(24576u + i + 1u);
if (!add_bin_clause(ba, bb)) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
} } g_ic_ncls = g_ngates; g_ic_pool_top = tot; lc_all_reset(); wc_lw_wb_reset(); g_wc_vg_tag = 0xFFFFFFFFu; g_wc_x2_tag = 0xFFFFFFFFu; g_wc_a2_tag = 0xFFFFFFFFu; g_wc_x4_tag = 0xFFFFFFFFu; g_wc_fa_tag = 0xFFFFFFFFu;
g_wc_x2_tag2[0]=g_wc_x2_tag2[1]=0xFFFFFFFFu; g_wc_fa_tag2[0]=g_wc_fa_tag2[1]=0xFFFFFFFFu; g_wc_vh_tag = 0xFFFFFFFFu; g_wc_vh2_tag[0]=g_wc_vh2_tag[1]=0xFFFFFFFFu; l1_ro_reset(); }
static int gw_initial_propagate(void) { uint32_t i;
for (i = 0u; i < g_ngates && !g_unsat_root && !g_trial_abort; i++) {
if (eval_gate_prop(i)) return 1;
} return g_unsat_root ? 1 : 0; } static inline uint32_t ror32(uint32_t x, uint32_t n) { return shr_u32(x, n) | shl_u32(x, 32u - n); }
static inline void b3_g_s(uint32_t *a, uint32_t *b, uint32_t *c, uint32_t *d, uint32_t mx, uint32_t my) { *a = *a + *b + mx; *d = ror32(*d ^ *a, 16u); *c = *c + *d;      *b = ror32(*b ^ *c, 12u);
*a = *a + *b + my; *d = ror32(*d ^ *a, 8u); *c = *c + *d;      *b = ror32(*b ^ *c, 7u); }
static void blake3_r3_compress(const uint32_t cv[8], const uint32_t m[16], uint32_t ctr_lo, uint32_t ctr_hi, uint32_t blen, uint32_t flags, uint32_t out[8]) {
uint32_t v0=cv[0], v1=cv[1], v2=cv[2], v3=cv[3], v4=cv[4], v5=cv[5], v6=cv[6], v7=cv[7]; uint32_t v8=0x6A09E667u, v9=0xBB67AE85u, v10=0x3C6EF372u, v11=0xA54FF53Au; uint32_t v12=ctr_lo, v13=ctr_hi, v14=blen, v15=flags;
uint32_t m0=m[0], m1=m[1], m2=m[2], m3=m[3], m4=m[4], m5=m[5], m6=m[6], m7=m[7]; uint32_t m8=m[8], m9=m[9], m10=m[10], m11=m[11], m12=m[12], m13=m[13], m14=m[14], m15=m[15];
uint32_t t0,t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14,t15; b3_g_s(&v0,&v4,&v8,&v12,m0,m1);   b3_g_s(&v1,&v5,&v9,&v13,m2,m3); b3_g_s(&v2,&v6,&v10,&v14,m4,m5);  b3_g_s(&v3,&v7,&v11,&v15,m6,m7);
b3_g_s(&v0,&v5,&v10,&v15,m8,m9);  b3_g_s(&v1,&v6,&v11,&v12,m10,m11); b3_g_s(&v2,&v7,&v8,&v13,m12,m13); b3_g_s(&v3,&v4,&v9,&v14,m14,m15);
t0=m2; t1=m6; t2=m3; t3=m10; t4=m7; t5=m0; t6=m4; t7=m13; t8=m1; t9=m11; t10=m12; t11=m5; t12=m9; t13=m14; t14=m15; t15=m8;
m0=t0; m1=t1; m2=t2; m3=t3; m4=t4; m5=t5; m6=t6; m7=t7; m8=t8; m9=t9; m10=t10; m11=t11; m12=t12; m13=t13; m14=t14; m15=t15; b3_g_s(&v0,&v4,&v8,&v12,m0,m1);   b3_g_s(&v1,&v5,&v9,&v13,m2,m3);
b3_g_s(&v2,&v6,&v10,&v14,m4,m5);  b3_g_s(&v3,&v7,&v11,&v15,m6,m7); b3_g_s(&v0,&v5,&v10,&v15,m8,m9);  b3_g_s(&v1,&v6,&v11,&v12,m10,m11); b3_g_s(&v2,&v7,&v8,&v13,m12,m13); b3_g_s(&v3,&v4,&v9,&v14,m14,m15);
t0=m2; t1=m6; t2=m3; t3=m10; t4=m7; t5=m0; t6=m4; t7=m13; t8=m1; t9=m11; t10=m12; t11=m5; t12=m9; t13=m14; t14=m15; t15=m8;
m0=t0; m1=t1; m2=t2; m3=t3; m4=t4; m5=t5; m6=t6; m7=t7; m8=t8; m9=t9; m10=t10; m11=t11; m12=t12; m13=t13; m14=t14; m15=t15; b3_g_s(&v0,&v4,&v8,&v12,m0,m1);   b3_g_s(&v1,&v5,&v9,&v13,m2,m3);
b3_g_s(&v2,&v6,&v10,&v14,m4,m5);  b3_g_s(&v3,&v7,&v11,&v15,m6,m7); b3_g_s(&v0,&v5,&v10,&v15,m8,m9);  b3_g_s(&v1,&v6,&v11,&v12,m10,m11); b3_g_s(&v2,&v7,&v8,&v13,m12,m13); b3_g_s(&v3,&v4,&v9,&v14,m14,m15);
out[0]=v0^v8; out[1]=v1^v9; out[2]=v2^v10; out[3]=v3^v11; out[4]=v4^v12; out[5]=v5^v13; out[6]=v6^v14; out[7]=v7^v15; }
static inline uint16_t uf_find(uint16_t l) { uint16_t p = 0u, cur = l; uint32_t steps;
for (steps = 0u; steps < 16384u && !g_trial_abort; steps++) {
uint32_t v = (uint32_t)(cur >> 1);
if (!dec_uf_step()) return 0u;
uint16_t par;
if (v == 0u) return (uint16_t)(cur ^ p);
par = b_rd_uf(v);
if ((uint32_t)(par >> 1) == v) return (uint16_t)(cur ^ p);
p ^= (cur & 1u); cur = par; } g_trial_abort = 1u; return 0u; }
static void uf_eq(uint16_t a, uint16_t b) { uint16_t ra, rb; uint32_t va, vb;
if (g_unsat_root || g_trial_abort) return;
ra = uf_find(a); rb = uf_find(b);
if (ra == rb) return;
if ((ra ^ rb) == 1u) { g_unsat_root = 1u; return; }
va = lit_var(ra); vb = lit_var(rb);
if (va < vb) b_wr_uf(vb, (uint16_t)(ra ^ (rb & 1u)));
else b_wr_uf(va, (uint16_t)(rb ^ (ra & 1u)));
} static uint16_t b_new_var(void) { uint32_t v; uint16_t l;
if (g_nvars >= 16384u - 1u) { g_build_overflow = 1u; g_trial_abort = 1u; return 0u; }
v = g_nvars++; l = (uint16_t)(v << 1); b_wr_uf(v, l); return l; }
static void b_emit_gate(uint8_t kind, uint16_t a, uint16_t b, uint16_t c, uint16_t d, uint16_t e) { uint32_t gid;
if (g_unsat_root || g_trial_abort) return;
if (g_ngates >= 14336u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
gid = g_ngates++; b_wr_g0(gid, (uint16_t)((a & 0x7FFFu) | (((uint16_t)(kind & 1u)) << 15))); b_wr_g1(gid, (uint16_t)((b & 0x7FFFu) | (((uint16_t)((kind >> 1) & 1u)) << 15)));
b_wr_g2(gid, (uint16_t)((c & 0x7FFFu) | (((uint16_t)((kind >> 2) & 1u)) << 15))); b_wr_g3(gid, (uint16_t)(d & 0x7FFFu)); b_wr_g4(gid, (uint16_t)(e & 0x7FFFu)); }
static uint16_t b_xor2(uint16_t a, uint16_t b) { uint16_t o; a = uf_find(a); b = uf_find(b);
if (a == 0u) return b;
if (b == 0u) return a;
if (a == 1u) return lit_neg(b);
if (b == 1u) return lit_neg(a);
if (a == b) return 0u;
if ((a ^ b) == 1u) return 1u;
o = b_new_var(); b_emit_gate(1u, a, b, o, 0u, 0u); return o; }
static uint16_t b_and2(uint16_t a, uint16_t b) { uint16_t o; a = uf_find(a); b = uf_find(b);
if (a == 0u || b == 0u) return 0u;
if (a == 1u) return b;
if (b == 1u) return a;
if (a == b) return a;
if ((a ^ b) == 1u) return 0u;
o = b_new_var(); b_emit_gate(2u, a, b, o, 0u, 0u); return o; }
static void b_fa(uint16_t a, uint16_t b, uint16_t c, uint16_t *os, uint16_t *oc) { a = uf_find(a); b = uf_find(b); c = uf_find(c);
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
*os = b_new_var(); *oc = b_new_var(); b_emit_gate(3u, a, b, c, *os, *oc); }
static inline void v_copy(uint32_t dst, uint32_t src) { uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, b_rd_lv(src, j));
} static void v_zero(uint32_t dst) { uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, 0u);
} static inline void v_const(uint32_t dst, uint32_t val) { uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, bit_at32(val, j) ? 1u : 0u);
} static void v_new(uint32_t dst) { uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, b_new_var());
} static inline void v_eq(uint32_t a, uint32_t b) { uint32_t j;
for (j = 0u; j < 32u; j++) { uint16_t _va = b_rd_lv(a, j); uint16_t _vb = b_rd_lv(b, j); uf_eq(_va, _vb); }
} static inline void v_eq_xor(uint32_t a, uint32_t b, uint32_t mask) { uint32_t j;
for (j = 0u; j < 32u; j++) {
uint16_t bv = b_rd_lv(b, j); uf_eq(b_rd_lv(a, j), bit_at32(mask, j) ? lit_neg(bv) : bv); } }
static inline int v_is_zero(uint32_t a) { uint32_t j;
for (j = 0u; j < 32u; j++) {
if (uf_find(b_rd_lv(a, j)) != 0u) return 0;
} return 1; } static inline void v_ror(uint32_t dst, uint32_t src, uint32_t r) { uint32_t j;
for (j = 0u; j < 32u; j++) b_wr_lv(dst, j, b_rd_lv(src, (j + r) & 31u));
} static inline void v_xor(uint32_t dst, uint32_t a, uint32_t b) { uint32_t j;
for (j = 0u; j < 32u; j++) { uint16_t _va = b_rd_lv(a, j); uint16_t _vb = b_rd_lv(b, j); b_wr_lv(dst, j, b_xor2(_va, _vb)); }
} static void v_add_c(uint32_t dst, uint32_t co, uint32_t x, uint32_t y) { uint32_t j; uint16_t c = 0u;
for (j = 0u; j < 32u; j++) {
uint16_t sv, nc, xj = b_rd_lv(x, j), yj = b_rd_lv(y, j); b_wr_lv(co, j, c);
if (j < 31u) {
b_fa(xj, yj, c, &sv, &nc); b_wr_lv(dst, j, sv); c = nc;
} else {
uint16_t t = b_xor2(xj, yj); b_wr_lv(dst, j, b_xor2(t, c)); } } }
static void v_add(uint32_t dst, uint32_t x, uint32_t y) { v_add_c(dst, (16384u + ((uint32_t)(147u) << 5)), x, y); }
static void v_add_const(uint32_t dst, uint32_t x, uint32_t k) { v_const((16384u + ((uint32_t)(144u) << 5)), k); v_add_c(dst, (16384u + ((uint32_t)(147u) << 5)), x, (16384u + ((uint32_t)(144u) << 5))); }
static void c_mod_diff(uint32_t a, uint32_t b, uint32_t d) { v_add_const((16384u + ((uint32_t)(145u) << 5)), a, d); v_eq(b, (16384u + ((uint32_t)(145u) << 5))); }
static void c_mod_diff_known_xor(uint32_t a, uint32_t k, uint32_t rx) { uint32_t c = k ^ rx; uint32_t j;
if ((c & 1u) != 0u) { g_unsat_root = 1u; return; }
for (j = 0u; j < 31u; j++) {
uint32_t kj = bit_at32(k, j); uint32_t cj = bit_at32(c, j); uint32_t cn = bit_at32(c, j + 1u);
if (kj != cj) {
uf_eq(b_rd_lv(a, j), cn ? 1u : 0u);
} else if (cn != kj) {
g_unsat_root = 1u; return; } } } static void dual_add_diff(uint32_t sA, uint32_t sB, uint32_t dz, uint32_t xA, uint32_t yA, uint32_t xB, uint32_t yB, uint32_t dx, uint32_t dy) { uint32_t j;
uint16_t cA = 0u, cB = 0u, cur_dco = 0u, prev_did = 0xFFFFu; (void)prev_did;
if (v_is_zero(dx) && v_is_zero(dy)) {
v_add(sA, xA, yA); v_copy(sB, sA); v_zero(dz); return; }
for (j = 0u; j < 32u; j++) {
uint16_t xa = uf_find(b_rd_lv(xA, j)), ya = uf_find(b_rd_lv(yA, j)); uint16_t xb = uf_find(b_rd_lv(xB, j)), yb = uf_find(b_rd_lv(yB, j)); uint16_t ca = uf_find(cA), cb = uf_find(cB);
uint16_t ncA = 0u, ncB = 0u, dzi, next_dco = 0xFFFFu, dci_j_saved = 0u; (void)dci_j_saved; b_wr_lv((16384u + ((uint32_t)(147u) << 5)), j, ca); b_wr_lv((16384u + ((uint32_t)(148u) << 5)), j, cb);
if (ca == cb && xa == xb && ya == yb) {
if (j < 31u) {
{ uint16_t _sv; b_fa(xa, ya, ca, &_sv, &ncA); b_wr_lv(sA, j, _sv); }
} else {
b_wr_lv(sA, j, b_xor2(b_xor2(xa, ya), ca)); } b_wr_lv(sB, j, b_rd_lv(sA, j)); b_wr_lv(dz, j, 0u); cA = ncA; cB = ncA; cur_dco = 0u; prev_did = 0xFFFFu; continue; }
if (j < 31u) {
{ uint16_t _sv; b_fa(xa, ya, ca, &_sv, &ncA); b_wr_lv(sA, j, _sv); } { uint16_t _sv; b_fa(xb, yb, cb, &_sv, &ncB); b_wr_lv(sB, j, _sv); }
} else {
b_wr_lv(sA, j, b_xor2(b_xor2(xa, ya), ca)); b_wr_lv(sB, j, b_xor2(b_xor2(xb, yb), cb)); } cA = ncA; cB = ncB; { uint16_t _sa = b_rd_lv(sA, j); uint16_t _sb = b_rd_lv(sB, j); dzi = b_xor2(_sa, _sb); } b_wr_lv(dz, j, dzi);
if (j == 0u) {
uint16_t _dx0 = b_rd_lv(dx, 0); uint16_t _dy0 = b_rd_lv(dy, 0); uint16_t t = b_xor2(_dx0, _dy0); uf_eq(t, dzi);
} else {
uint16_t p0 = uf_find(b_rd_lv(dx, j - 1u)); uint16_t p1 = uf_find(b_rd_lv(dy, j - 1u)); uint16_t p2 = uf_find(b_rd_lv(dz, j - 1u)); uint16_t a0 = uf_find(b_rd_lv(dx, j)); uint16_t b0 = uf_find(b_rd_lv(dy, j));
uint16_t d0 = uf_find(dzi); uint16_t dci_for_prev = 0xFFFFu;
if (p0 == p1 && p1 == p2) {
if (cur_dco != 0xFFFFu) uf_eq(cur_dco, p0);
if (p0 == 0u) {
uf_eq(ca, cb); uf_eq(b_xor2(a0, b0), d0); dci_for_prev = 0u;
} else if (p0 == 1u) {
uf_eq(ca, lit_neg(cb)); uf_eq(b_xor2(a0, b0), lit_neg(d0)); dci_for_prev = 1u;
} else {
uint16_t dci = b_xor2(ca, cb); uf_eq(dci, p0); dci_for_prev = dci; b_emit_gate(4u, a0, b0, p0, d0, 0u); }
} else {
uint16_t dci;
if (cur_dco != 0xFFFFu) {
dci = uf_find(cur_dco);
if (dci == 0u) uf_eq(ca, cb);
else if (dci == 1u) uf_eq(ca, lit_neg(cb));
else b_emit_gate(1u, ca, cb, dci, 0u, 0u);
} else {
dci = uf_find(b_xor2(ca, cb)); } dci_for_prev = dci;
if (!(a0 == 0u && b0 == 0u && dci == 0u && d0 == 0u)) {
b_emit_gate(4u, a0, b0, dci, d0, 0u); }
if (!(lit_var(p0) == 0u && lit_var(p1) == 0u && lit_var(p2) == 0u)) {
b_emit_gate(5u, p0, p1, p2, dci, 0u); } } (void)dci_for_prev; }
if (j < 31u) {
uint16_t dxj = uf_find(b_rd_lv(dx, j)); uint16_t dyj = uf_find(b_rd_lv(dy, j)); uint16_t dcj = (cur_dco != 0xFFFFu) ? uf_find(cur_dco) : 0xFFFFu; int kx, ky, kc; ca = uf_find(ca); cb = uf_find(cb);
kx = (xa == xb || dxj == 0u) ? 0 : (((xa ^ xb) == 1u || dxj == 1u) ? 1 : -1); ky = (ya == yb || dyj == 0u) ? 0 : (((ya ^ yb) == 1u || dyj == 1u) ? 1 : -1);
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
} } cur_dco = next_dco; } } static void dual_xor_ror(uint32_t zA, uint32_t zB, uint32_t dz, uint32_t xA, uint32_t yA, uint32_t dx, uint32_t dy, uint32_t rot) { v_xor((16384u + ((uint32_t)(144u) << 5)), xA, yA);
v_ror(zA, (16384u + ((uint32_t)(144u) << 5)), rot); v_xor((16384u + ((uint32_t)(145u) << 5)), dx, dy); v_ror(dz, (16384u + ((uint32_t)(145u) << 5)), rot); v_xor(zB, zA, dz); }
static void g_single(uint32_t s_base, int a, int b, int c, int d, uint32_t mx, uint32_t my) { v_add((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(a) << 5)), (s_base + ((uint32_t)(b) << 5)));
v_add((s_base + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(146u) << 5)), mx); v_xor((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(d) << 5)), (s_base + ((uint32_t)(a) << 5)));
v_ror((s_base + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(146u) << 5)), 16u); v_add((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(c) << 5)), (s_base + ((uint32_t)(d) << 5)));
v_copy((s_base + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(146u) << 5))); v_xor((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(b) << 5)), (s_base + ((uint32_t)(c) << 5)));
v_ror((s_base + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(146u) << 5)), 12u); v_add((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(a) << 5)), (s_base + ((uint32_t)(b) << 5)));
v_add((s_base + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(146u) << 5)), my); v_xor((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(d) << 5)), (s_base + ((uint32_t)(a) << 5)));
v_ror((s_base + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(146u) << 5)), 8u); v_add((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(c) << 5)), (s_base + ((uint32_t)(d) << 5)));
v_copy((s_base + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(146u) << 5))); v_xor((16384u + ((uint32_t)(146u) << 5)), (s_base + ((uint32_t)(b) << 5)), (s_base + ((uint32_t)(c) << 5)));
v_ror((s_base + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(146u) << 5)), 7u); }
static void force_step_eq(uint32_t vA, uint32_t vB, uint32_t dv) { v_zero((16384u + ((uint32_t)(144u) << 5))); v_eq(dv, (16384u + ((uint32_t)(144u) << 5))); v_eq(vA, vB); v_copy(vB, vA); v_zero(dv); }
static void force_step_xor(uint32_t vA, uint32_t vB, uint32_t dv, uint32_t mask) { v_const((16384u + ((uint32_t)(144u) << 5)), mask); v_eq(dv, (16384u + ((uint32_t)(144u) << 5))); v_eq_xor(vA, vB, mask);
v_copy(dv, (16384u + ((uint32_t)(144u) << 5))); } static void g_dual(int a, int b, int c, int d, uint32_t mxA, uint32_t myA, uint32_t mxB, uint32_t myB, uint32_t dmx, uint32_t dmy, uint32_t eq_mask, uint32_t xor_mask,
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
v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(169u) << 5))); v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(170u) << 5))); return; }
dual_add_diff((16384u + ((uint32_t)(155u) << 5)), (16384u + ((uint32_t)(163u) << 5)), (16384u + ((uint32_t)(171u) << 5)), (16384u + ((uint32_t)(151u) << 5)), (16384u + ((uint32_t)(154u) << 5)), (16384u + ((uint32_t)(159u) << 5)), (16384u + ((uint32_t)(162u) << 5)), (16384u + ((uint32_t)(167u) << 5)), (16384u + ((uint32_t)(170u) << 5)));
if (eq_mask & 64u) force_step_eq((16384u + ((uint32_t)(155u) << 5)), (16384u + ((uint32_t)(163u) << 5)), (16384u + ((uint32_t)(171u) << 5)));
if (xor_mask & 64u) force_step_xor((16384u + ((uint32_t)(155u) << 5)), (16384u + ((uint32_t)(163u) << 5)), (16384u + ((uint32_t)(171u) << 5)), xor_lo);
dual_xor_ror((16384u + ((uint32_t)(156u) << 5)), (16384u + ((uint32_t)(164u) << 5)), (16384u + ((uint32_t)(172u) << 5)), (16384u + ((uint32_t)(152u) << 5)), (16384u + ((uint32_t)(155u) << 5)), (16384u + ((uint32_t)(168u) << 5)), (16384u + ((uint32_t)(171u) << 5)), 7u);
if (eq_mask & 128u) force_step_eq((16384u + ((uint32_t)(156u) << 5)), (16384u + ((uint32_t)(164u) << 5)), (16384u + ((uint32_t)(172u) << 5)));
v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(153u) << 5))); v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(156u) << 5))); v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(155u) << 5))); v_copy(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(154u) << 5)));
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(161u) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(164u) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(163u) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(162u) << 5)));
v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(a) << 5)), (16384u + ((uint32_t)(169u) << 5))); v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(b) << 5)), (16384u + ((uint32_t)(172u) << 5))); v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(c) << 5)), (16384u + ((uint32_t)(171u) << 5))); v_copy(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(d) << 5)), (16384u + ((uint32_t)(170u) << 5)));
} static void g_single_sync(int a, int b, int c, int d, uint32_t mx, uint32_t my) { g_single((16384u + ((uint32_t)(0u) << 5)), a, b, c, d, mx, my);
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(a) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(a) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(b) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(b) << 5)));
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(c) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(c) << 5))); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(d) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5)));
} static void g_single_sync_partial(int a, int b, int c, int d, uint32_t mx, uint32_t my, uint32_t need_d2) {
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
v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(d) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(d) << 5))); } }
static void permute_vec16(uint32_t dst_base, uint32_t src_base) {
v_copy((dst_base + ((uint32_t)( 0) << 5)), (src_base + ((uint32_t)( 2) << 5))); v_copy((dst_base + ((uint32_t)( 1) << 5)), (src_base + ((uint32_t)( 6) << 5))); v_copy((dst_base + ((uint32_t)( 2) << 5)), (src_base + ((uint32_t)( 3) << 5))); v_copy((dst_base + ((uint32_t)( 3) << 5)), (src_base + ((uint32_t)(10) << 5)));
v_copy((dst_base + ((uint32_t)( 4) << 5)), (src_base + ((uint32_t)( 7) << 5))); v_copy((dst_base + ((uint32_t)( 5) << 5)), (src_base + ((uint32_t)( 0) << 5))); v_copy((dst_base + ((uint32_t)( 6) << 5)), (src_base + ((uint32_t)( 4) << 5))); v_copy((dst_base + ((uint32_t)( 7) << 5)), (src_base + ((uint32_t)(13) << 5)));
v_copy((dst_base + ((uint32_t)( 8) << 5)), (src_base + ((uint32_t)( 1) << 5))); v_copy((dst_base + ((uint32_t)( 9) << 5)), (src_base + ((uint32_t)(11) << 5))); v_copy((dst_base + ((uint32_t)(10) << 5)), (src_base + ((uint32_t)(12) << 5))); v_copy((dst_base + ((uint32_t)(11) << 5)), (src_base + ((uint32_t)( 5) << 5)));
v_copy((dst_base + ((uint32_t)(12) << 5)), (src_base + ((uint32_t)( 9) << 5))); v_copy((dst_base + ((uint32_t)(13) << 5)), (src_base + ((uint32_t)(14) << 5))); v_copy((dst_base + ((uint32_t)(14) << 5)), (src_base + ((uint32_t)(15) << 5))); v_copy((dst_base + ((uint32_t)(15) << 5)), (src_base + ((uint32_t)( 8) << 5)));
} static inline uint32_t gate_pin_count(uint32_t kind) {
if (kind == 0u) return 2u;
if (kind == 1u || kind == 2u || kind == 6u) return 3u;
if (kind == 3u) return 5u;
return 4u; } static void finalize_gates_and_csr(void) { uint32_t i, out_ng = 0u;
for (i = 0u; i < 768u && !g_trial_abort; i++) {
uint16_t l = b_rd_mc(i); b_wr_mc(i, uf_find(l)); } { uint32_t pass;
for (pass = 0u; pass < 64u && !g_trial_abort && !g_unsat_root; pass++) {
uint32_t changed = 0u; out_ng = 0u;
for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
uint16_t r0 = b_rd_g0(i); uint16_t r1 = b_rd_g1(i); uint16_t r2 = b_rd_g2(i); uint16_t r3 = b_rd_g3(i); uint16_t r4 = b_rd_g4(i); uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint32_t np = gate_pin_count(kind); uint16_t p0, p1, p2, p3, p4; p0 = uf_find((uint16_t)(r0 & 0x7FFFu)); p1 = uf_find((uint16_t)(r1 & 0x7FFFu)); p2 = (np > 2u) ? uf_find((uint16_t)(r2 & 0x7FFFu)) : 0u;
p3 = (np > 3u) ? uf_find((uint16_t)(r3 & 0x7FFFu)) : 0u; p4 = (np > 4u) ? uf_find((uint16_t)(r4 & 0x7FFFu)) : 0u;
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
uf_eq(p2, ((p0 ^ p1) & 1u) ? 1u : 0u); changed = 1u; continue; }
if (lit_var(p0) == lit_var(p2)) {
uf_eq(p1, ((p0 ^ p2) & 1u) ? 1u : 0u); changed = 1u; continue; }
if (lit_var(p1) == lit_var(p2)) {
uf_eq(p0, ((p1 ^ p2) & 1u) ? 1u : 0u); changed = 1u; continue; }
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
} } b_wr_g0(out_ng, (uint16_t)(p0 | (((uint16_t)(kind & 1u)) << 15))); b_wr_g1(out_ng, (uint16_t)(p1 | (((uint16_t)((kind >> 1) & 1u)) << 15))); b_wr_g2(out_ng, (uint16_t)(p2 | (((uint16_t)((kind >> 2) & 1u)) << 15)));
b_wr_g3(out_ng, p3); b_wr_g4(out_ng, p4); out_ng++; } g_ngates = out_ng;
if (!changed) break;
}
for (i = 0u; i < g_ngates && !g_trial_abort && !g_unsat_root; i++) {
uint16_t r0 = b_rd_g0(i); uint16_t r1 = b_rd_g1(i); uint16_t r2 = b_rd_g2(i); uint16_t r3 = b_rd_g3(i); uint16_t r4 = b_rd_g4(i); uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u));
uint32_t np = gate_pin_count(kind); uint16_t p0 = uf_find((uint16_t)(r0 & 0x7FFFu)); uint16_t p1 = uf_find((uint16_t)(r1 & 0x7FFFu)); uint16_t p2 = (np > 2u) ? uf_find((uint16_t)(r2 & 0x7FFFu)) : 0u;
uint16_t p3 = (np > 3u) ? uf_find((uint16_t)(r3 & 0x7FFFu)) : 0u; uint16_t p4 = (np > 4u) ? uf_find((uint16_t)(r4 & 0x7FFFu)) : 0u; b_wr_g0(i, (uint16_t)(p0 | (((uint16_t)(kind & 1u)) << 15)));
b_wr_g1(i, (uint16_t)(p1 | (((uint16_t)((kind >> 1) & 1u)) << 15))); b_wr_g2(i, (uint16_t)(p2 | (((uint16_t)((kind >> 2) & 1u)) << 15))); b_wr_g3(i, p3); b_wr_g4(i, p4); } }
for (i = 0u; i < 768u && !g_trial_abort; i++) {
uint16_t l = b_rd_mc(i); b_wr_mc(i, uf_find(l)); }
if (g_trial_abort || g_unsat_root) return;
{ const uint32_t B_REMAP_OFF = 24576u; const uint32_t B_USED_OFF = 40960u; uint32_t new_nv = 1u;
for (i = 0u; i < 1024u; i++) b_lc_wr(B_USED_OFF + i, 0u);
for (i = 0u; i < 768u && !g_trial_abort; i++) {
uint32_t uv = lit_var(b_rd_mc(i));
if (uv > 0u && uv < g_nvars) {
uint32_t wi = B_USED_OFF + (uv >> 4); uint16_t bm = shl1_16(uv & 15u); uint16_t old = b_lc_rd(wi);
if (!(old & bm)) b_lc_wr(wi, (uint16_t)(old | bm));
} }
for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
uint16_t r0 = b_rd_g0(i), r1 = b_rd_g1(i), r2 = b_rd_g2(i); uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u)); uint32_t np = gate_pin_count(kind), pk; uint16_t ps[5];
ps[0] = (uint16_t)(r0 & 0x7FFFu); ps[1] = (uint16_t)(r1 & 0x7FFFu); ps[2] = (np > 2u) ? (uint16_t)(r2 & 0x7FFFu) : 0u; ps[3] = (np > 3u) ? (uint16_t)(b_rd_g3(i) & 0x7FFFu) : 0u;
ps[4] = (np > 4u) ? (uint16_t)(b_rd_g4(i) & 0x7FFFu) : 0u;
for (pk = 0u; pk < np; pk++) {
uint32_t uv = lit_var(ps[pk]);
if (uv > 0u && uv < g_nvars) {
uint32_t wi = B_USED_OFF + (uv >> 4); uint16_t bm = shl1_16(uv & 15u); uint16_t old = b_lc_rd(wi);
if (!(old & bm)) b_lc_wr(wi, (uint16_t)(old | bm));
} } } b_lc_wr(B_REMAP_OFF, 0u);
for (i = 1u; i < g_nvars && !g_trial_abort; i++) {
uint16_t root = uf_find((uint16_t)(i << 1)); uint32_t wi = B_USED_OFF + (i >> 4); uint16_t bm = shl1_16(i & 15u);
if (lit_var(root) == i && (b_lc_rd(wi) & bm) != 0u) {
if (new_nv >= 11520u - 1u) { g_build_overflow = 1u; g_trial_abort = 1u; return; }
b_lc_wr(B_REMAP_OFF + i, (uint16_t)new_nv); new_nv++;
} else {
b_lc_wr(B_REMAP_OFF + i, 0u); } }
if (g_trial_abort) return;
for (i = 0u; i < 768u && !g_trial_abort; i++) {
uint16_t l = b_rd_mc(i); uint32_t ov = lit_var(l);
if (ov != 0u) {
uint16_t nv = b_lc_rd(B_REMAP_OFF + ov);
if (nv == 0u) { g_trial_abort = 1u; return; }
b_wr_mc(i, (uint16_t)((nv << 1) | (l & 1u))); } }
for (i = 0u; i < g_ngates && !g_trial_abort; i++) {
uint16_t r0 = b_rd_g0(i), r1 = b_rd_g1(i), r2 = b_rd_g2(i); uint32_t kind = (uint32_t)((r0 >> 15) | ((r1 >> 14) & 2u) | ((r2 >> 13) & 4u)); uint32_t np = gate_pin_count(kind), pk; uint16_t ps[5];
ps[0] = (uint16_t)(r0 & 0x7FFFu); ps[1] = (uint16_t)(r1 & 0x7FFFu); ps[2] = (np > 2u) ? (uint16_t)(r2 & 0x7FFFu) : 0u; ps[3] = (np > 3u) ? (uint16_t)(b_rd_g3(i) & 0x7FFFu) : 0u;
ps[4] = (np > 4u) ? (uint16_t)(b_rd_g4(i) & 0x7FFFu) : 0u;
for (pk = 0u; pk < np; pk++) {
uint32_t ov = lit_var(ps[pk]);
if (ov != 0u) {
uint16_t nv = b_lc_rd(B_REMAP_OFF + ov);
if (nv == 0u) { g_trial_abort = 1u; return; }
ps[pk] = (uint16_t)((nv << 1) | (ps[pk] & 1u)); } } b_wr_g0(i, (uint16_t)(ps[0] | (((uint16_t)(kind & 1u)) << 15))); b_wr_g1(i, (uint16_t)(ps[1] | (((uint16_t)((kind >> 1) & 1u)) << 15)));
b_wr_g2(i, (uint16_t)(ps[2] | (((uint16_t)((kind >> 2) & 1u)) << 15))); b_wr_g3(i, ps[3]); b_wr_g4(i, ps[4]); } g_nvars = new_nv; }
if (g_trial_abort || g_unsat_root) return;
} static void build_kpin_instance(const uint32_t cv1[8]) { uint32_t i, j; solver_clear_mutable();
if (g_trial_abort) return;
for (i = 0u; i < 8u; i++) {
uint32_t pin_bits_w = pin_mask_word(i);
for (j = 0u; j < 32u; j++) {
uint32_t is_pinned = bit_at32(pin_bits_w, j); uint16_t l = is_pinned ? ((bit_at32(cv1[i], j)) ? 1u : 0u) : b_new_var(); b_wr_lv(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(i) << 5)), j, l);
b_wr_lv(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(i) << 5)), j, l); b_wr_lv(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(i) << 5)), j, 0u); b_wr_mc(512u + (i << 5) + j, l); } } {
uint32_t init8[8] = {0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au, 0u, 0u, 64u, 10u};
for (i = 0u; i < 8u; i++) {
v_const(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(8u + i) << 5)), init8[i]); v_copy(((16384u + ((uint32_t)(16u) << 5)) + ((uint32_t)(8u + i) << 5)), ((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(8u + i) << 5)));
v_zero(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(8u + i) << 5))); } }
for (i = 0u; i < 16u; i++) {
if (i == 2u && pin_mask_word(1u) == 0xFFFFFFFFu && pin_mask_word(5u) == 0xFFFFFFFFu) {
v_const(((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)), (uint32_t)(0xF196E3F0u - cv1[1] - cv1[5]));
} else if (i == 3u && pin_mask_word(5u) == 0xFFFFFFFFu) {
uint32_t _x5 = cv1[5] ^ 0x9F58A01Bu; uint32_t _r12 = (_x5 >> 12u) | (_x5 << 20u); v_const(((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)), (uint32_t)(0x92E7B938u - _r12));
} else {
v_new(((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5))); }
for (j = 0u; j < 32u; j++) b_wr_mc((i << 5) + j, b_rd_lv(((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)), j));
if (i == 2u || i == 3u || i == 11u || i == 13u) {
uint32_t dm = (i == 2u) ? (((uint32_t)B3_KA << 16) + (uint32_t)B3_KA) : (i == 3u) ? ((uint32_t)B3_KB << 16) : (i == 11u) ? (0u - ((uint32_t)B3_KA << 16)) : (0u - (uint32_t)B3_KA);
v_add_const(((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(i) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5)), dm);
for (j = 0u; j < 32u; j++) {
b_wr_lv(((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(i) << 5)), j, (bit_at32(dm, j)) ? lit_neg(b_rd_lv((16384u + ((uint32_t)(147u) << 5)), j)) : b_rd_lv((16384u + ((uint32_t)(147u) << 5)), j)); }
} else {
v_copy(((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(i) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(i) << 5))); v_zero(((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(i) << 5))); } }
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
uf_eq(b_rd_lv(((16384u + ((uint32_t)(32u) << 5)) + ((uint32_t)(7) << 5)), j), (bit_at32(B3_KA, j)) ? lit_neg(b_rd_lv((16384u + ((uint32_t)(147u) << 5)), j)) : b_rd_lv((16384u + ((uint32_t)(147u) << 5)), j)); }
permute_vec16((16384u + ((uint32_t)(96u) << 5)), (16384u + ((uint32_t)(48u) << 5))); permute_vec16((16384u + ((uint32_t)(112u) << 5)), (16384u + ((uint32_t)(64u) << 5)));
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
c_mod_diff_known_xor(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(10) << 5)), ((uint32_t)B3_KB << 16), ((uint32_t)B3_KB << 16)); permute_vec16((16384u + ((uint32_t)(48u) << 5)), (16384u + ((uint32_t)(96u) << 5)));
permute_vec16((16384u + ((uint32_t)(64u) << 5)), (16384u + ((uint32_t)(112u) << 5))); permute_vec16((16384u + ((uint32_t)(80u) << 5)), (16384u + ((uint32_t)(128u) << 5)));
g_dual(2, 6, 10, 14, ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(4) << 5)), ((16384u + ((uint32_t)(48u) << 5)) + ((uint32_t)(5) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(4) << 5)), ((16384u + ((uint32_t)(64u) << 5)) + ((uint32_t)(5) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(4) << 5)), ((16384u + ((uint32_t)(80u) << 5)) + ((uint32_t)(5) << 5)), 236u | 256u, 19u, (uint32_t)B3_RX, ((uint32_t)B3_RX << 16));
c_mod_diff_known_xor((16384u + ((uint32_t)(149u) << 5)), (0u - (uint32_t)B3_KA), (uint32_t)B3_RX); c_mod_diff_known_xor((16384u + ((uint32_t)(150u) << 5)), (0u - ((uint32_t)B3_KB << 16)), ((uint32_t)B3_RX << 16));
c_mod_diff_known_xor(((16384u + ((uint32_t)(0u) << 5)) + ((uint32_t)(2) << 5)), ((uint32_t)B3_KA << 16), ((uint32_t)B3_RX << 16)); finalize_gates_and_csr(); }
static void vmtf_rescale(void) { uint32_t cur = g_vmtf_tail, st = 1u, steps = 0u;
while (cur != 0xFFFFu && steps < 11520u) {
wr_g_vmtf_stamp(cur, (uint16_t)(st++)); cur = (uint32_t)rd_g_vmtf_next(cur); steps++; } g_vmtf_cur_stamp = (st > 0u) ? (st - 1u) : 0u; }
static inline void vmtf_enqueue_front(uint32_t v) { uint16_t old_h = (uint16_t)g_vmtf_head;
if (g_vmtf_cur_stamp >= 65500u) vmtf_rescale();
g_vmtf_cur_stamp++; wr_g_vmtf_stamp(v, (uint16_t)g_vmtf_cur_stamp); wr_g_vmtf_next(v, (0xFFFFu)); wr_g_vmtf_prev(v, (old_h));
if (old_h != 0xFFFFu) wr_g_vmtf_next(old_h, ((uint16_t)v));
else g_vmtf_tail = v;
g_vmtf_head = v;
if (get_assign(v) == 0u && !get_elim(v)) g_vmtf_search = v;
} static inline void vmtf_move_to_front(uint32_t v) { uint16_t pv, nv;
if (v == g_vmtf_head || v == 0u || v >= g_nvars || get_elim(v)) return;
pv = rd_g_vmtf_prev(v); nv = rd_g_vmtf_next(v);
if (pv == 0xFFFFu && nv == 0xFFFFu && v != g_vmtf_tail) return;
if (pv != 0xFFFFu) wr_g_vmtf_next(pv, (nv));
else g_vmtf_tail = (uint32_t)nv;
if (nv != 0xFFFFu) wr_g_vmtf_prev(nv, (pv));
if (g_vmtf_cur_stamp >= 65500u) vmtf_rescale();
g_vmtf_cur_stamp++; wr_g_vmtf_stamp(v, (uint16_t)g_vmtf_cur_stamp); wr_g_vmtf_prev(v, ((uint16_t)g_vmtf_head)); wr_g_vmtf_next(v, (0xFFFFu));
if (g_vmtf_head != 0xFFFFu) wr_g_vmtf_next(g_vmtf_head, ((uint16_t)v));
g_vmtf_head = v;
if (get_assign(v) == 0u) g_vmtf_search = v;
} static void vmtf_sift_down_cached(uint32_t start_i, uint32_t n) { uint32_t i = start_i; uint16_t kv = rd_g_analyzed(i); uint16_t ks = rd_g_anl_stamp(i); uint32_t steps;
for (steps = 0u; steps < 14u; steps++) {
uint32_t l = (i << 1) + 1u, r = l + 1u, best = i; uint16_t bs = ks, bv = kv;
if (l >= n) break;
{ uint16_t ls = rd_g_anl_stamp(l);
if (ls > bs) { best = l; bs = ls; bv = rd_g_analyzed(l); }
}
if (r < n) {
uint16_t rs = rd_g_anl_stamp(r);
if (rs > bs) { best = r; bs = rs; bv = rd_g_analyzed(r); }
}
if (best == i) break;
wr_g_analyzed(i, bv); wr_g_anl_stamp(i, bs); i = best; }
if (i != start_i) {
wr_g_analyzed(i, kv); wr_g_anl_stamp(i, ks); } } static void vmtf_bump_analyzed(void) { uint32_t n = g_analyzed_len, i, j;
if (n > 1u) {
for (i = 0u; i < n; i++) {
uint16_t v = rd_g_analyzed(i); wr_g_anl_stamp(i, rd_g_vmtf_stamp(v)); }
if (n <= 12u) {
for (i = 1u; i < n; i++) {
uint16_t kv = rd_g_analyzed(i); uint16_t ks = rd_g_anl_stamp(i); j = i;
while (j > 0u) {
uint16_t ps = rd_g_anl_stamp(j - 1u);
if (ps <= ks) break;
wr_g_analyzed(j, rd_g_analyzed(j - 1u)); wr_g_anl_stamp(j, ps); j--; }
if (j != i) {
wr_g_analyzed(j, kv); wr_g_anl_stamp(j, ks); } }
} else {
for (i = n >> 1; i > 0u; ) { i--; vmtf_sift_down_cached(i, n); }
for (i = n - 1u; i > 0u; i--) {
uint16_t tv = rd_g_analyzed(0u), lv = rd_g_analyzed(i); uint16_t ts = rd_g_anl_stamp(0u), ls = rd_g_anl_stamp(i); wr_g_analyzed(i, tv); wr_g_analyzed(0u, lv); wr_g_anl_stamp(i, ts); wr_g_anl_stamp(0u, ls);
vmtf_sift_down_cached(0u, i); } } }
for (i = 0u; i < n; i++) {
if (!dec_vmtf_step()) return;
uint32_t v = (uint32_t)rd_g_analyzed(i);
if (v > 0u && v < g_nvars && !get_elim(v) && (get_assign(v) == 0u || rd_g_level(v) > 0u)) {
vmtf_move_to_front(v); } } } static inline __attribute__((unused)) uint16_t wc_rd_g_heap(uint32_t i) { return (uint16_t)(wc_rd_hp32(i) & 0xFFFFu); }
static inline void wc_wr_g_heap(uint32_t i, uint16_t v) { wc_wr_hp32(i, ((uint32_t)wc_rd_act(v) << 16) | (uint32_t)v); }
static void heap_sift_up_va(uint32_t v, uint32_t va) {
if (!dec_hs_call()) return;
uint32_t start_i = (uint32_t)wc_rd_hpo4(v), i = start_i, steps, ve = (va << 16) | (v & 0xFFFFu);
for (steps = 0u; steps < 8u && i > 0u; steps++) {
uint32_t p = (i - 1u) >> 3; uint32_t pe = wc_rd_hp32(p); uint32_t pa = pe >> 16;
if (va <= pa) break;
wc_wr_hp32(i, pe); wc_wr_hpo4(pe & 0xFFFFu,(uint16_t)i); i = p; }
if (i != start_i) { wc_wr_hp32(i, ve); wc_wr_hpo4(v,(uint16_t)i); }
} static inline __attribute__((unused)) void heap_sift_up(uint32_t v) { heap_sift_up_va(v, (uint32_t)wc_rd_act(v)); }
static void heap_sift_down_va(uint32_t start_i, uint32_t v, uint32_t va) { uint32_t i = start_i, steps, ve = (va << 16) | (v & 0xFFFFu);
for (steps = 0u; steps < 8u; steps++) {
uint32_t c0 = (i << 3) + 1u, best = i, best_a = va, be = ve, k;
if (c0 >= g_heap_size) break;
for (k = 0u; k < 8u && c0 + k < g_heap_size; k++) {
uint32_t ce = wc_rd_hp32(c0 + k); uint32_t ca = ce >> 16;
if (ca > best_a) { best = c0 + k; be = ce; best_a = ca; }
}
if (best == i) break;
wc_wr_hp32(i, be); wc_wr_hpo4(be & 0xFFFFu,(uint16_t)i); i = best; } wc_wr_hp32(i, ve); wc_wr_hpo4(v,(uint16_t)i); }
static inline __attribute__((unused)) void heap_sift_down(uint32_t start_i, uint32_t v) { heap_sift_down_va(start_i, v, (uint32_t)wc_rd_act(v)); }
static void heap32_rescale_all(void) { uint32_t i;
for (i = 0u; i < g_heap_size; i++) {
uint32_t e = wc_rd_hp32(i), a = e >> 16; uint32_t na = (a > 0x8000u) ? (a - 0x8000u) : 0u;
if (na != a) wc_wr_hp32(i, (na << 16) | (e & 0xFFFFu));
} } static void heap_insert(uint32_t v) {
if (!dec_aux_call()) return;
if (v == 0u || v >= g_nvars || get_elim(v) || get_in_heap(v) || g_heap_size >= 11520u) return;
set_in_heap(v, 1); { uint32_t _va = (uint32_t)wc_rd_act(v); wc_wr_hp32(g_heap_size, (_va << 16) | (v & 0xFFFFu)); wc_wr_hpo4(v,(uint16_t)g_heap_size); g_heap_size++; heap_sift_up_va(v, _va); } }
static inline uint32_t log1p_q6(uint32_t d) { uint32_t q = d >> 6, r = d & 63u;
if (q == 0u) return 64u - ((r >> 1) - (r >> 3) + (r >> 4));
if (q == 1u) return 37u - (r >> 2);
if (q == 2u) return 21u - ((r >> 3) + (r >> 4));
if (q == 3u) return 11u - ((r + 8u) >> 4) - (r >> 5);
if (q == 4u) return 6u - (r >> 4);
if (q == 5u) return 3u - (r >> 5);
if (q == 6u) return (r < 32u) ? 1u : 0u;
return 0u; } static void bump_var(uint32_t v) {
if (!dec_aux_call()) return;
if (!g_stable_mode) {
if (g_analyzed_len < 2048u) wr_g_analyzed(g_analyzed_len++, ((uint16_t)v));
return; } { uint32_t cur = (uint32_t)wc_rd_act(v), inc = g_act_inc, a;
if (cur == 0u) a = inc;
else if (cur >= inc) a = cur + log1p_q6(cur - inc);
else a = inc + log1p_q6(inc - cur);
if (a > 0xF000u) {
uint32_t i;
for (i = 1u; i < g_nvars; i++) wc_wr_act(i,((wc_rd_act(i) > 0x8000u) ? (uint16_t)(wc_rd_act(i) - 0x8000u) : 0u));
heap32_rescale_all(); g_act_inc_q8 = (g_act_inc_q8 > (0x8000u << 8)) ? (g_act_inc_q8 - (0x8000u << 8)) : (256u << 8); g_act_inc = g_act_inc_q8 >> 8; g_max_act = (g_max_act > 0x8000u) ? (g_max_act - 0x8000u) : 0u;
a = (a > 0x8000u) ? (a - 0x8000u) : 0u; }
if (a > g_max_act) g_max_act = a;
wc_wr_act(v,((uint16_t)a));
if (get_in_heap(v)) { wc_wr_hp32((uint32_t)wc_rd_hpo4(v), (a << 16) | (v & 0xFFFFu)); heap_sift_up_va(v, a); }
} } static void rebuild_order_structures(void) { uint32_t i; g_heap_size = 0u; g_vmtf_head = 0xFFFFu; g_vmtf_tail = 0xFFFFu; g_vmtf_search = 0xFFFFu; g_vmtf_cur_stamp = 0u;
{ uint32_t _wi; for (_wi = 0u; _wi < (11520u >> 5); _wi++) { if (!(_wi & 7u)) { if (g_wr_ab6_left) g_wr_ab6_left--; else { g_trial_abort = 1u; return; } } g_in_heap[_wi] = 0u; } g_wc_ih_tag = 0xFFFFFFFFu; g_wc_ih_dirty = 0u; }
for (i = 1u; i < g_nvars; i++) {
wr_g_vmtf_prev(i, (0xFFFFu)); wr_g_vmtf_next(i, (0xFFFFu)); wr_g_vmtf_stamp(i, (0u)); }
for (i = 1u; i < g_nvars; i++) {
if (!get_elim(i) && get_assign(i) == 0u) {
set_in_heap(i, 1); wc_wr_g_heap(g_heap_size, ((uint16_t)i)); wc_wr_hpo4(i,((uint16_t)g_heap_size)); g_heap_size++; vmtf_enqueue_front(i); } }
for (i = (g_heap_size >> 3) + 1u; i > 0u; ) { i--; { uint32_t _e = wc_rd_hp32(i); heap_sift_down_va(i, _e & 0xFFFFu, _e >> 16); } }
for (i = 0u; i < 768u; i++) {
uint32_t v = lit_var(rd_g_msg_cv_lit(i));
if (v > 0u && v < g_nvars && !get_elim(v) && get_assign(v) == 0u) vmtf_move_to_front(v);
} g_vmtf_search = g_vmtf_head; } static void backtrack_to(uint32_t lvl) { uint32_t target = (lvl < g_dlevel) ? (uint32_t)rd_g_trail_lim(lvl) : g_trail_top;
uint32_t do_vmtf = (0 == 1) ? 1u : ((0 == 2) ? 0u : ((!g_stable_mode) ? 1u : 0u)); uint16_t s_st = (do_vmtf && g_vmtf_search != 0xFFFFu) ? rd_g_vmtf_stamp(g_vmtf_search) : 0u;
while (g_trail_top > target) {
uint16_t l = wc_rd_g_trail(--g_trail_top); uint32_t v = lit_var(l); set_assign(v, 0u); set_reason(v, 0xFFFFFFFFu);
if (0 == 2 || g_stable_mode) heap_insert(v);
if (do_vmtf) {
uint16_t vst = rd_g_vmtf_stamp(v);
if (g_vmtf_search == 0xFFFFu || vst > s_st) { g_vmtf_search = v; s_st = vst; }
} }
if (g_qhead > g_trail_top) g_qhead = g_trail_top;
g_dlevel = lvl; } static uint16_t g_confl_p; static int bcp_propagate(void) {
while (g_qhead < g_trail_top) {
uint16_t p = wc_rd_g_trail(g_qhead++); uint16_t np = lit_neg(p); uint32_t wsteps = 0u; g_propagations++; { uint16_t bs = get_bin_has(p) ? rd_g_bin_head(p) : 0xFFFFu;
while (bs != 0xFFFFu && wsteps < 16384u) {
uint16_t other = rd_g_bin_other(bs); uint8_t vo = lit_val(other); wsteps++;
if (vo == 2u) { g_confl_rsn = 0x40000000u | (uint32_t)other; g_confl_p = np; return 1; }
if (vo == 0u) enqueue_lit(other, 0x40000000u | (uint32_t)np);
bs = rd_g_bin_next(bs); } } { uint32_t pv = lit_var(p); uint32_t start = (uint32_t)wc_rd_g_vg_head(pv); uint32_t end = (pv + 1u < 11520u) ? (uint32_t)wc_rd_g_vg_head(pv + 1u) : g_ic_pool_top; uint32_t gi;
for (gi = start; gi < end; gi++) {
uint32_t gid = (uint32_t)rd_g_vg_list_wc(gi);
if (eval_gate_prop(gid)) return 1;
} } { uint32_t lprev = 0xFFFFu, lslot = get_lw_has(p) ? (uint32_t)wc_rd_lwh(p) : 0xFFFFu; wsteps = 0u;
while (lslot != 0xFFFFu && wsteps < 65536u) {
if (!dec_lw_step()) return 1;
uint32_t lnext = (uint32_t)wc_rd_lwn(lslot); uint16_t blit = wc_rd_lwb(lslot); wsteps++;
if (blit != 0xFFFFu && lit_val(blit) == 1u) { lprev = lslot; lslot = lnext; continue; }
{ uint32_t cid = lslot >> 1;
if (cid < 8192u) {
uint16_t l0, l1, l2; uint32_t wp = lc3_wp_rd(cid), w0p = wp & 3u, w1p = wp >> 2; uint16_t w0, w1, cand; uint32_t cp, w0_is_np; uint8_t vo; lc3_rd(cid, &l0, &l1, &l2);
cp = (w0p != 0u && w1p != 0u) ? 0u : (w0p != 1u && w1p != 1u) ? 1u : 2u; w0 = (w0p == 0u) ? l0 : (w0p == 1u) ? l1 : l2; w1 = (w1p == 0u) ? l0 : (w1p == 1u) ? l1 : l2; cand = (cp == 0u) ? l0 : (cp == 1u) ? l1 : l2;
w0_is_np = (w0 == np) ? 1u : 0u; { uint16_t other = w0_is_np ? w1 : w0; vo = lit_val(other);
if (vo == 1u) { wc_wr_lwb(lslot,other); lprev = lslot; lslot = lnext; continue; }
if (lit_val(cand) != 2u) {
uint32_t nwp = w0_is_np ? (cp | (w1p << 2)) : (w0p | (cp << 2)); lc3_wp_wr(cid, nwp);
if (lprev == 0xFFFFu) { wc_wr_lwh(p,(lw_t)lnext); if (lnext == 0xFFFFu) set_lw_has(p, 0); }
else wc_wr_lwn(lprev,(lw_t)lnext);
attach_lw(lit_neg(cand), lslot, other); lslot = lnext; continue; }
if (vo == 2u) { g_confl_rsn = 0x80000000u | cid; g_confl_p = np; return 1; }
enqueue_lit(other, 0x80000000u | cid); lprev = lslot; lslot = lnext; }
} else if (cid < (8192u + 8192u)) {
uint32_t s = cid - 8192u, is3 = 0u; uint16_t l0, l1, l2, l3; uint32_t wp = lc4_wp_rd(s), w0p = wp & 3u, w1p = wp >> 2, n = 4u, k, found = 0u; uint16_t w0, w1, other; uint32_t w0_is_np; uint8_t vo;
lc4_rd(s, &is3, &l0, &l1, &l2, &l3);
if (is3) n = 3u;
w0 = (w0p == 0u) ? l0 : (w0p == 1u) ? l1 : (w0p == 2u) ? l2 : l3; w1 = (w1p == 0u) ? l0 : (w1p == 1u) ? l1 : (w1p == 2u) ? l2 : l3; w0_is_np = (w0 == np) ? 1u : 0u; other = w0_is_np ? w1 : w0; vo = lit_val(other);
if (vo == 1u) { wc_wr_lwb(lslot,other); lprev = lslot; lslot = lnext; continue; }
{ uint32_t fk = 0u; uint16_t fc = 0u;
for (k = 0u; k < n; k++) {
uint16_t cand;
if (k == w0p || k == w1p) continue;
cand = (k == 0u) ? l0 : (k == 1u) ? l1 : (k == 2u) ? l2 : l3;
if (lit_val(cand) != 2u) { fk = k; fc = cand; found = 1u; break; }
}
if (found) {
uint32_t nwp = w0_is_np ? (fk | (w1p << 2)) : (w0p | (fk << 2)); lc4_wp_wr(s, nwp);
if (lprev == 0xFFFFu) { wc_wr_lwh(p,(lw_t)lnext); if (lnext == 0xFFFFu) set_lw_has(p, 0); }
else wc_wr_lwn(lprev,(lw_t)lnext);
attach_lw(lit_neg(fc), lslot, other); lslot = lnext; continue; } }
if (vo == 2u) { g_confl_rsn = 0x80000000u | cid; g_confl_p = np; return 1; }
enqueue_lit(other, 0x80000000u | cid); lprev = lslot; lslot = lnext;
} else {
uint32_t s = cid - (8192u + 8192u), off = (uint32_t)lc5_off_rd(s);
if (off == 0xFFFFFFFFu) {
if (lprev == 0xFFFFu) { wc_wr_lwh(p,(lw_t)lnext); if (lnext == 0xFFFFu) set_lw_has(p, 0); }
else wc_wr_lwn(lprev,(lw_t)lnext);
lslot = lnext; continue; } { uint32_t wp = (uint32_t)lc5_wp_rd(s), w0p = wp & 0xFFu, w1p = wp >> 8; uint16_t w0 = lc_pool_lit(off + w0p), w1 = lc_pool_lit(off + w1p); uint32_t w0_is_np = (w0 == np) ? 1u : 0u;
uint16_t other = w0_is_np ? w1 : w0; uint8_t vo = lit_val(other); uint32_t k, found = 0u;
if (vo == 1u) { wc_wr_lwb(lslot,other); lprev = lslot; lslot = lnext; continue; }
{ uint32_t fk = 0u, feos = 0u; uint16_t fc = 0u;
for (k = 0u; off + k < g_lc5_top; k++) {
uint16_t cand_raw = rd_g_lc_pool(off + k); uint16_t cand = (uint16_t)(cand_raw & 0x7FFFu); uint32_t is_eos = (uint32_t)(cand_raw & 0x8000u);
if (k != w0p && k != w1p && lit_val(cand) != 2u) {
fk = k; fc = cand; feos = is_eos; found = 1u; break; }
if (is_eos) break;
}
if (found) {
if (fk < 256u) {
uint32_t nwp = w0_is_np ? (fk | (w1p << 8)) : (w0p | (fk << 8)); lc5_wp_wr(s, (uint16_t)nwp);
} else {
uint32_t wpos = w0_is_np ? w0p : w1p; uint16_t w_raw = rd_g_lc_pool(off + wpos); uint16_t w_eos = (uint16_t)(w_raw & 0x8000u); wr_g_lc_pool(off + wpos, (uint16_t)(fc | w_eos));
wr_g_lc_pool(off + fk, (uint16_t)(np | feos)); }
if (lprev == 0xFFFFu) { wc_wr_lwh(p,(lw_t)lnext); if (lnext == 0xFFFFu) set_lw_has(p, 0); }
else wc_wr_lwn(lprev,(lw_t)lnext);
attach_lw(lit_neg(fc), lslot, other); lslot = lnext; continue; } }
if (vo == 2u) { g_confl_rsn = 0x80000000u | cid; g_confl_p = np; return 1; }
enqueue_lit(other, 0x80000000u | cid); lprev = lslot; lslot = lnext; } } } }
if (lslot != 0xFFFFu) { g_trial_abort = 1u; return 0; }
} } return 0; } static inline uint32_t lc_bucket(uint32_t lbd, uint32_t used, uint32_t len) { uint32_t bi = (lbd << 1) + ((used == 0u) ? 1u : 0u) + ((len > 16u) ? 2u : 0u); return (bi > 31u) ? 31u : bi; }
static inline __attribute__((unused)) uint32_t lc_slot_cid_from_idx(uint32_t idx) {
if (idx < g_lc3_ncls) return 0u + idx;
idx -= g_lc3_ncls;
if (idx < g_lc4_ncls) return 8192u + idx;
idx -= g_lc4_ncls; return (8192u + 8192u) + idx; } static inline void lc_mark_del_split(uint32_t cid, uint8_t meta) { wr_g_lc_meta(cid, (uint8_t)(meta | 0x80u));
if (cid >= (8192u + 8192u)) lc5_off_wr(cid - (8192u + 8192u), 0xFFFFFFFFu);
} static inline void lc_clear_locked_pin(void) { uint32_t i;
for (i = 0u; i < g_lc3_ncls; i++) wc_wr_lwn(0u + i,0u);
for (i = 0u; i < g_lc4_ncls; i++) wc_wr_lwn(8192u + i,0u);
for (i = 0u; i < g_lc5_ncls; i++) wc_wr_lwn((8192u + 8192u) + i,0u);
} static inline uint32_t lc_is_valid_cid(uint32_t cid) {
if (cid < g_lc3_ncls) return 1u;
if (cid >= 8192u && cid < 8192u + g_lc4_ncls) return 1u;
if (cid >= (8192u + 8192u) && cid < (8192u + 8192u) + g_lc5_ncls) return 1u;
return 0u; } static void reduce_learnts(void) { uint32_t attempt;
for (attempt = 0u; attempt < 2u && !g_unsat_root; attempt++) {
uint32_t i, j, b, at_root = (g_dlevel == 0u) ? 1u : 0u, need_root = 0u; uint32_t locked_cls = 0u, locked_lits = 0u, unlk_cnt = 0u, keep_lits = 0u, keep_lits2 = 0u;
uint32_t keep_cls = 0u, keep_cls2 = 0u, prot_cls = 0u, prot_cls2 = 0u, prot_lits = 0u, prot_lits2 = 0u; uint32_t t1 = g_tier1_cur, t2 = g_tier2_cur; uint32_t max_lits = 131072u + 8192u * 3u + 8192u * 4u - 2048u;
uint32_t max_cls = 32766u - 256u; uint32_t keep_cls_lim = max_cls >> 1; uint32_t keep_lim = max_lits >> 1; uint32_t prot_cls_lim = (max_cls >> 1) + (max_cls >> 2);
uint32_t prot_lits_lim = (max_lits >> 1) + (max_lits >> 2); uint32_t avail_cls, avail_lits, acc_c = 0u, acc_l = 0u, cutoff = 32u, skip_old = 0u; uint32_t kept_u = 0u, kept_ul = 0u;
uint32_t d3 = 0u, d4 = 0u, d5 = 0u, d5p = 0u; uint32_t region, rc, rbase; uint32_t tot_cls = g_lc3_ncls + g_lc4_ncls + g_lc5_ncls; uint32_t keep_target; (void)tot_cls;
for (b = 0u; b < 64u; b++) wr_g_msg_cv_lit(896u + b, 0u);
lc_clear_locked_pin();
for (i = 0u; i < g_trail_top; i++) {
if (!dec_rl_pin_step()) return;
uint32_t v = lit_var(wc_rd_g_trail(i)), r = get_reason(v);
if (r != 0xFFFFFFFFu && (r & 0x80000000u)) {
if (rd_g_level(v) == 0u) set_reason(v, 0xFFFFFFFFu);
else {
uint32_t cid = r & 0xFFFFu;
if (!lc_is_valid_cid(cid) || wc_rd_lwn(cid) != 0u) need_root = 1u;
else wc_wr_lwn(cid,(lw_t)v);
} } }
for (region = 0u; region < 3u; region++) {
rbase = (region == 0u) ? 0u : (region == 1u) ? 8192u : (8192u + 8192u); rc = (region == 0u) ? g_lc3_ncls : (region == 1u) ? g_lc4_ncls : g_lc5_ncls;
for (i = 0u; i < rc; i++) {
if (!dec_rl_scan()) return;
uint32_t cid = rbase + i; uint8_t meta = rd_g_lc_meta(cid); uint32_t off = 0u, len = 0u, lbd, used, is3 = 0u; uint16_t cb[4];
if (meta & 0x80u) continue;
if (region == 0u) { lc3_rd(cid, &cb[0], &cb[1], &cb[2]); len = 3u; }
else if (region == 1u) { lc4_rd(i, &is3, &cb[0], &cb[1], &cb[2], &cb[3]); len = is3 ? 3u : 4u; }
else {
off = (uint32_t)lc5_off_rd(i);
if (off == 0xFFFFFFFFu) continue;
len = lc_clause_len(off); }
if (len < 2u) continue;
lbd = (uint32_t)(meta & 0x0Fu); used = (uint32_t)((meta >> 4u) & 3u);
if (wc_rd_lwn(cid) != 0u) { locked_cls++; locked_lits += len; continue; }
if (at_root) {
uint32_t nlen = 0u, sat = 0u; uint16_t f0 = 0xFFFFu, last_lv = 0u;
if (region < 2u) {
for (j = 0u; j < len; j++) {
if (!dec_rl_wscan()) return;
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
wr_g_lc_meta(cid, ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | (((used) & 3u) << 4u)))); len = 3u; }
} else {
for (j = 0u; j < len; j++) {
if (!dec_rl_wscan()) return;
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
wr_g_lc_pool(off + nlen - 1u, (uint16_t)(last_lv | 0x8000u)); wr_g_lc_meta(cid, ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | (((used) & 3u) << 4u)))); len = nlen; } } } {
int is_tier = (((0u != 0u) && lbd <= 0u) || (lbd <= t1 && used > 0u) || (lbd <= t2 && used >= 2u)) ? 1 : 0;
int is_keep = (!is_tier && (4u != 0u) && len <= 4u && keep_lits + len <= keep_lim && keep_cls < keep_cls_lim) ? 1 : 0;
if ((is_tier || is_keep) && prot_cls < prot_cls_lim && prot_lits + len <= prot_lits_lim) {
if (is_keep) { keep_lits += len; keep_cls++; }
prot_cls++; prot_lits += len; locked_cls++; locked_lits += len; continue; } } { uint32_t bi = lc_bucket(lbd, used, len); uint32_t c0 = (uint32_t)rd_g_msg_cv_lit(896u + bi) + 1u;
uint32_t l0 = (uint32_t)rd_g_msg_cv_lit(928u + bi) + len; wr_g_msg_cv_lit(896u + bi, (c0 > 65535u) ? 65535u : (uint16_t)c0); wr_g_msg_cv_lit(928u + bi, (l0 > 65535u) ? 65535u : (uint16_t)l0); unlk_cnt++; } } }
if (!at_root && (need_root || locked_lits > max_lits || locked_cls > max_cls)) {
backtrack_to(0u); continue; } avail_cls = (max_cls > locked_cls) ? (max_cls - locked_cls) : 0u; avail_lits = (max_lits > locked_lits) ? (max_lits - locked_lits) : 0u; keep_target = (unlk_cnt >> 1) + 256u;
if (avail_cls > keep_target) avail_cls = keep_target;
for (b = 0u; b < 32u; b++) {
uint32_t bc = (uint32_t)rd_g_msg_cv_lit(896u + b); uint32_t bl = (uint32_t)rd_g_msg_cv_lit(928u + b);
if (acc_c + bc <= avail_cls && acc_l + bl <= avail_lits) { acc_c += bc; acc_l += bl; }
else {
uint32_t sc = avail_cls - acc_c, sh = 3u, fit, al;
if (bl > (bc << 3)) sh = 4u;
if (bl > (bc << 4)) sh = 5u;
if (bl > (bc << 5)) sh = 6u;
if (bl == 65535u && sh < 5u) sh = 5u;
al = shr_u32(avail_lits - acc_l, sh); fit = (sc < al) ? sc : al; skip_old = (bc > fit) ? (bc - fit) : 0u; cutoff = b; break; } }
for (region = 0u; region < 3u; region++) {
rbase = (region == 0u) ? 0u : (region == 1u) ? 8192u : (8192u + 8192u); rc = (region == 0u) ? g_lc3_ncls : (region == 1u) ? g_lc4_ncls : g_lc5_ncls;
for (i = 0u; i < rc; i++) {
if (!dec_rl_scan()) return;
uint32_t cid = rbase + i; uint8_t meta = rd_g_lc_meta(cid); uint32_t off = 0u, len = 0u, lbd, used, is3 = 0u; uint16_t cb[4]; uint16_t lv = (uint16_t)wc_rd_lwn(cid); int keep = 0, prot = 0;
if (meta & 0x80u) continue;
if (region == 0u) { lc3_rd(cid, &cb[0], &cb[1], &cb[2]); len = 3u; }
else if (region == 1u) { lc4_rd(i, &is3, &cb[0], &cb[1], &cb[2], &cb[3]); len = is3 ? 3u : 4u; }
else {
off = (uint32_t)lc5_off_rd(i);
if (off == 0xFFFFFFFFu) continue;
len = lc_clause_len(off); }
if (len < 2u) continue;
lbd = (uint32_t)(meta & 0x0Fu); used = (uint32_t)((meta >> 4u) & 3u);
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
{ uint32_t ncid; uint8_t nmeta = ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | ((((lv != 0u) ? 3u : ((0u && lbd <= t1) ? (used > 0u ? used : 1u) : (used > 0u ? used - 1u : 0u))) & 3u) << 4u)));
if (region == 0u) {
if (d3 >= 8192u) continue;
ncid = 0u + d3;
if (d3 != i) lc3_wr(d3, cb[0], cb[1], cb[2]);
lc3_wp_wr(d3, 0x4u); d3++;
} else if (region == 1u) {
if (is3 && d3 < 8192u) {
ncid = 0u + d3; lc3_wr(d3, cb[0], cb[1], cb[2]); lc3_wp_wr(d3, 0x4u); d3++;
} else if (d4 < 8192u) {
ncid = 8192u + d4;
if (d4 != i) lc4_wr(d4, is3, cb[0], cb[1], cb[2], cb[3]);
lc4_wp_wr(d4, 0x4u); d4++;
} else continue;
} else {
if (len == 3u && d3 < 8192u) {
ncid = 0u + d3; lc3_wr(d3, lc_pool_lit(off), lc_pool_lit(off + 1u), lc_pool_lit(off + 2u)); lc3_wp_wr(d3, 0x4u); d3++;
} else if (len == 4u && d4 < 8192u) {
ncid = 8192u + d4; lc4_wr(d4, 0u, lc_pool_lit(off), lc_pool_lit(off + 1u), lc_pool_lit(off + 2u), lc_pool_lit(off + 3u)); lc4_wp_wr(d4, 0x4u); d4++;
} else if (d5 < 16383u && d5p + len <= 131072u) {
ncid = (8192u + 8192u) + d5;
if (d5p != off) wc_lc_compact_copy(d5p, off, len);
lc5_off_wr(d5, (lc5o_t)d5p); lc5_wp_wr(d5, 0x0100u); d5p += len; d5++;
} else continue;
} wr_g_lc_meta(ncid, nmeta);
if (lv != 0u) set_reason(lv, 0x80000000u | ncid);
if (!prot) { kept_u++; kept_ul += len; }
} } } lc_all_flush(); lc_all_reset(); g_lc3_ncls = d3; g_lc4_ncls = d4; g_lc5_ncls = d5; g_lc5_top = d5p; g_lc_ncls = d3 + d4 + d5; g_lc_pool_top = d5p; wc_lw_wb_flush();
for (i = 0u; i < (11520u << 1); i++) {
if (!(i & 15u)) { if (g_wr_ab11_left) g_wr_ab11_left--; else { g_trial_abort = 1u; return; } }
g_lw_head[i] = 0xFFFFu; } l1_lwh_reset();
for (i = 0u; i < (11520u >> 4); i++) {
if (!(i & 7u)) { if (g_wr_ab7_left) g_wr_ab7_left--; else { g_trial_abort = 1u; return; } }
g_lw_has[i] = 0u; } wc_lw_wb_reset();
for (i = 0u; i < g_lc5_ncls; i++) {
if (!dec_rl_att()) return;
uint32_t off = (uint32_t)lc5_off_rd(i), cid = (8192u + 8192u) + i; uint16_t l0 = lc_pool_lit(off), l1 = lc_pool_lit(off + 1u); attach_lw(lit_neg(l0), cid << 1, l1); attach_lw(lit_neg(l1), (cid << 1) | 1u, l0); }
for (i = 0u; i < g_lc4_ncls; i++) {
if (!dec_rl_att()) return;
uint32_t is3; uint16_t l0, l1, l2, l3; uint32_t cid = 8192u + i; lc4_rd(i, &is3, &l0, &l1, &l2, &l3); attach_lw(lit_neg(l0), cid << 1, l1); attach_lw(lit_neg(l1), (cid << 1) | 1u, l0); }
for (i = 0u; i < g_lc3_ncls; i++) {
if (!dec_rl_att()) return;
uint16_t l0, l1, l2; uint32_t cid = 0u + i; lc3_rd(i, &l0, &l1, &l2); attach_lw(lit_neg(l0), cid << 1, l1); attach_lw(lit_neg(l1), (cid << 1) | 1u, l0); } g_wipes++;
g_next_reduce = g_conflicts + 1000u + mul_u32(1000u, i_sqrt_u32(g_wipes + 1u)); break; } }
static uint32_t add_learnt(uint32_t len, uint32_t lbd) { uint32_t cid, i; uint16_t l0, l1;
if (len == 0u) return 0xFFFFFFFFu;
if (len == 1u) { g_l0_units_found++; enqueue_lit(rd_g_learnt_tmp(0), 0xFFFFFFFFu); return 0xFFFFFFFFu; }
l0 = (uint16_t)(rd_g_learnt_tmp(0) & 0x7FFFu); l1 = (uint16_t)(rd_g_learnt_tmp(1) & 0x7FFFu);
if (len == 2u) {
uint16_t nl0 = lit_neg(l0), s = get_bin_has(nl0) ? rd_g_bin_head(nl0) : 0xFFFFu, lim = 0u;
while (s != 0xFFFFu && lim < 64u) {
if (rd_g_bin_other(s) == l1) return 0x40000000u | (uint32_t)l1;
s = rd_g_bin_next(s); lim++; }
if (g_bin_nslots + 2u <= 16384u) {
add_bin_watch(nl0, l1); add_bin_watch(lit_neg(l1), l0); return 0x40000000u | (uint32_t)l1; } }
if (len == 3u && g_lc3_ncls < 8192u) {
uint32_t s = g_lc3_ncls++; uint16_t l2 = (uint16_t)(rd_g_learnt_tmp(2) & 0x7FFFu); cid = 0u + s; lc3_wr(s, l0, l1, l2); lc3_wp_wr(s, 0x4u);
} else if ((len == 3u || len == 4u) && g_lc4_ncls < 8192u) {
uint32_t s = g_lc4_ncls++; uint16_t l2 = (uint16_t)(rd_g_learnt_tmp(2) & 0x7FFFu); uint16_t l3 = (len == 4u) ? (uint16_t)(rd_g_learnt_tmp(3) & 0x7FFFu) : l0; cid = 8192u + s;
lc4_wr(s, (len == 3u) ? 1u : 0u, l0, l1, l2, l3); lc4_wp_wr(s, 0x4u);
} else {
uint32_t s, off;
if (len > 0x00001FFFu || g_lc5_ncls >= 16383u || g_lc5_top + len > 131072u) return 0xFFFFFFFFu;
s = g_lc5_ncls++; off = g_lc5_top; cid = (8192u + 8192u) + s;
for (i = 0u; i < len; i++) {
uint16_t lv = (uint16_t)(rd_g_learnt_tmp(i) & 0x7FFFu); wr_g_lc_pool(off + i, (i + 1u == len) ? (uint16_t)(lv | 0x8000u) : lv); } g_lc5_top = off + len; lc5_off_wr(s, (lc5o_t)off); lc5_wp_wr(s, 0x0100u); }
g_lc_ncls = g_lc3_ncls + g_lc4_ncls + g_lc5_ncls; g_lc_pool_top = g_lc5_top;
wr_g_lc_meta(cid, ((uint8_t)((((lbd) > 15u ? 15u : (lbd)) & 0x0Fu) | ((((lbd <= g_tier1_cur ? 2u : (lbd <= g_tier2_cur ? 1u : 0u))) & 3u) << 4u)))); attach_lw(lit_neg(l0), cid << 1, l1);
attach_lw(lit_neg(l1), (cid << 1) | 1u, l0); return 0x80000000u | cid; }
static inline void analyze_lit(uint16_t q, uint32_t *path_c, uint32_t *lidx, uint32_t *blevel) { uint32_t qv = lit_var(q), ql;
if (qv == 0u || get_seen(qv)) return;
ql = (uint32_t)rd_g_level(qv);
if (ql > 0u) {
set_seen(qv, 1u); bump_var(qv);
if (ql >= g_dlevel) (*path_c)++;
else if (*lidx < (2048u - 512u)) {
wr_g_learnt_tmp((*lidx)++, (q));
if (ql > *blevel) *blevel = ql;
} else g_trial_abort = 1u;
} } static inline int shrink_push(uint16_t a, uint32_t lvl, uint32_t *open, uint32_t *nset) { uint32_t av = lit_var(a), al;
if (av == 0u || get_seen(av)) return 1;
al = (uint32_t)rd_g_level(av);
if (al == 0u) return 1;
if (al != lvl || *nset >= 256u) return 0;
set_seen(av, 1u); wr_g_learnt_tmp((2048u - 256u) + (*nset)++, ((uint16_t)av)); (*open)++; return 1; }
static uint32_t shrink_learnt(uint32_t lidx) { uint32_t i, j, k, widx = 1u;
if (lidx < 3u || lidx > 128u) return lidx;
for (i = 1u; i < lidx; i++) {
uint16_t qi = rd_g_learnt_tmp(i); uint32_t lvl, cnt = 0u, max_tp = 0u, dup = 0u;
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
cnt++; } }
if (cnt < 2u) continue;
{ uint32_t lstart = (uint32_t)rd_g_trail_lim(lvl - 1u); max_tp = (lvl < g_dlevel) ? ((uint32_t)rd_g_trail_lim(lvl) - 1u) : (g_trail_top - 1u);
uint32_t open = cnt, nclr = 0u, nset = 0u, steps = 0u, t = max_tp, found_u = 0u; uint16_t u_lit = 0xFFFFu; int ok = 1;
while (open > 1u && steps < 96u && ok) {
if (!dec_sl_wstep()) return lidx;
uint16_t tl = wc_rd_g_trail(t); uint32_t tv = lit_var(tl), rsn;
if (!get_seen(tv)) { if (t == lstart) { ok = 0; break; } t--; continue; }
rsn = get_reason(tv);
if (rsn == 0xFFFFFFFFu) { ok = 0; break; }
if (rsn & 0x40000000u) {
if (!shrink_push((uint16_t)(rsn & 0xFFFFu), lvl, &open, &nset)) ok = 0;
} else if (rsn & 0x80000000u) {
uint16_t _cb[64]; uint32_t clen = lc_fetch_clause(rsn & 0xFFFFu, _cb, 64u);
if (clen > 64u) ok = 0;
else for (k = 0u; k < clen && ok; k++) { if (!dec_lr_step()) return lidx; if (lit_var(_cb[k]) != tv && !shrink_push(_cb[k], lvl, &open, &nset)) ok = 0; }
} else {
uint8_t _sub = rd_g_reason_sub(tv); { uint16_t l0, l1, l2, l3, fl = tl; uint32_t clen = gate_subclause(rsn, (uint32_t)_sub, &l0, &l1, &l2, &l3);
if (l0 != fl && !shrink_push(l0, lvl, &open, &nset)) ok = 0;
if (ok && l1 != fl && !shrink_push(l1, lvl, &open, &nset)) ok = 0;
if (ok && l2 != fl && !shrink_push(l2, lvl, &open, &nset)) ok = 0;
if (ok && clen == 4u && l3 != fl && !shrink_push(l3, lvl, &open, &nset)) ok = 0;
} }
if (!ok || nclr >= 256u) { ok = 0; break; }
set_seen(tv, 0u); wr_g_learnt_tmp((2048u - 512u) + nclr++, ((uint16_t)tv)); open--; steps++;
if (open == 1u) break;
if (t == lstart) { ok = 0; break; }
t--; }
if (ok && open == 1u) {
uint32_t s = t;
while (s > lstart) {
s--;
if (get_seen(lit_var(wc_rd_g_trail(s)))) { u_lit = lit_neg(wc_rd_g_trail(s)); found_u = 1u; break; }
} }
if (ok && open == 1u && found_u) {
uint32_t repl = 0u; bump_var(lit_var(u_lit));
for (k = i; k < lidx; k++) {
uint16_t qk = rd_g_learnt_tmp(k);
if (!(qk & 0x8000u) && (uint32_t)rd_g_level(lit_var(qk)) == lvl) {
if (!repl) { wr_g_learnt_tmp(k, (u_lit)); repl = 1u; }
else wr_g_learnt_tmp(k, ((uint16_t)(qk | 0x8000u)));
} }
} else {
for (k = 0u; k < nclr; k++) set_seen((uint32_t)rd_g_learnt_tmp((2048u - 512u) + k), 1u);
for (k = 0u; k < nset; k++) set_seen((uint32_t)rd_g_learnt_tmp((2048u - 256u) + k), 0u);
} } }
for (i = 1u; i < lidx; i++) {
uint16_t q = rd_g_learnt_tmp(i);
if (!(q & 0x8000u)) wr_g_learnt_tmp(widx++, (q));
} return widx; } static inline int lvl_has(uint32_t ql) { return (rd_g_msg_cv_lit(768u + (ql >> 4)) & shl1_16(ql & 15u)) != 0u; }
static inline int get_min_p(uint32_t v) { return (rd_g_min_poison(v >> 5) & shl1_32(v & 31u)) != 0u; }
static inline void set_min_p(uint32_t v) { uint32_t i = v >> 5; wr_g_min_poison(i, rd_g_min_poison(i) | shl1_32(v & 31u)); g_mp_dirty[i >> 5] |= shl1_32(i & 31u); }
static inline int get_min_r(uint32_t v) { return (rd_g_min_rem(v >> 5) & shl1_32(v & 31u)) != 0u; }
static inline void set_min_r(uint32_t v) { uint32_t i = v >> 5; wr_g_min_rem(i, rd_g_min_rem(i) | shl1_32(v & 31u)); g_mr_dirty[i >> 5] |= shl1_32(i & 31u); }
static inline int min_push(uint16_t a, uint32_t *sp, uint32_t *nv) { uint32_t av = lit_var(a), al;
if (av == 0u || get_seen(av) || get_min_r(av)) return 1;
if (get_min_p(av)) return 0;
al = (uint32_t)rd_g_level(av);
if (al == 0u) return 1;
if (!lvl_has(al) || *sp >= 256u || *nv >= 256u) return 0;
set_min_r(av); wr_g_learnt_tmp((2048u - 512u) + (*nv)++, (uint16_t)av); wr_g_learnt_tmp((2048u - 256u) + (*sp)++, (a)); return 1; }
static int lit_redundant(uint16_t q) {
if (!dec_aux_call()) return 0;
uint32_t sp = 1u, steps = 0u, nv = 0u, ok = 1u, i; wr_g_learnt_tmp((2048u - 256u), (q));
while (sp > 0u && ok) {
if (!dec_lr_wstep()) return 0;
uint16_t cur = rd_g_learnt_tmp((2048u - 256u) + (--sp)); uint32_t cv = lit_var(cur), rsn = get_reason(cv), k;
if (rsn == 0xFFFFFFFFu || ++steps > 1000u) { ok = 0u; break; }
if (rsn & 0x40000000u) {
if (!min_push((uint16_t)(rsn & 0xFFFFu), &sp, &nv)) ok = 0u;
} else if (rsn & 0x80000000u) {
uint16_t _cb[64]; uint32_t len = lc_fetch_clause(rsn & 0xFFFFu, _cb, 64u);
if (len > 64u) ok = 0u;
else for (k = 0u; k < len && ok; k++) { if (!dec_lr_step()) return 0; if (lit_var(_cb[k]) != cv && !min_push(_cb[k], &sp, &nv)) ok = 0u; }
} else {
uint8_t _sub = rd_g_reason_sub(cv); { uint16_t l0, l1, l2, l3, fl = lit_neg(cur); uint32_t clen = gate_subclause(rsn, (uint32_t)_sub, &l0, &l1, &l2, &l3);
if (l0 != fl && !min_push(l0, &sp, &nv)) ok = 0u;
if (ok && l1 != fl && !min_push(l1, &sp, &nv)) ok = 0u;
if (ok && l2 != fl && !min_push(l2, &sp, &nv)) ok = 0u;
if (ok && clen == 4u && l3 != fl && !min_push(l3, &sp, &nv)) ok = 0u;
} } }
if (!ok) {
for (i = 0u; i < nv; i++) {
uint32_t v = (uint32_t)rd_g_learnt_tmp((2048u - 512u) + i); uint32_t wi = v >> 5; wr_g_min_rem(wi, rd_g_min_rem(wi) & ~shl1_32(v & 31u)); }
if (steps <= 1000u && sp < 256u && nv < 256u) set_min_p(lit_var(q));
return 0; } return 1; } static uint32_t recompute_lbd(uint32_t off, uint32_t len) {
if (!dec_aux_call()) return 16u;
uint32_t j, d = 0u;
for (j = 0u; j < len; j++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(lc_pool_lit(off + j))); uint32_t wi = 768u + (ql >> 4); uint16_t bit = shl1_16(ql & 15u);
if (!(rd_g_msg_cv_lit(wi) & bit)) { wr_g_msg_cv_lit(wi, (rd_g_msg_cv_lit(wi) | (bit))); d++; }
}
for (j = 0u; j < len; j++) wr_g_msg_cv_lit(768u + ((uint32_t)rd_g_level(lit_var(lc_pool_lit(off + j))) >> 4), (0u));
return d; } static uint32_t analyze_conflict(uint32_t *out_len, uint32_t *out_lbd) { uint32_t path_c = 0u, lidx = 1u, widx = 1u, t_idx = g_trail_top, blevel = 0u, lbd = 1u, i, steps;
uint32_t rsn = g_confl_rsn, first = 1u, converged = 0u; uint32_t lfloor = (g_dlevel > 0u) ? (uint32_t)rd_g_trail_lim(g_dlevel - 1u) : 0u; uint16_t p = 0u; g_analyzed_len = 0u;
for (steps = 0u; steps < 11520u; steps++) {
if (!dec_ac_scan()) { *out_len=1u; *out_lbd=1u; return 0u; }
if (rsn == 0x20000000u) {
analyze_lit(g_confl_l0, &path_c, &lidx, &blevel); analyze_lit(g_confl_l1, &path_c, &lidx, &blevel); analyze_lit(g_confl_l2, &path_c, &lidx, &blevel);
if (g_confl_len == 4u) analyze_lit(g_confl_l3, &path_c, &lidx, &blevel);
} else if (rsn & 0x40000000u) {
if (first) analyze_lit(g_confl_p, &path_c, &lidx, &blevel);
analyze_lit((uint16_t)(rsn & 0xFFFFu), &path_c, &lidx, &blevel);
} else if (rsn & 0x80000000u) {
uint32_t cid = rsn & 0xFFFFu, len; uint16_t _cb[32]; uint8_t meta = rd_g_lc_meta(cid); uint32_t old_lbd = (uint32_t)(meta & 0x0Fu);
if (cid < (8192u + 8192u)) {
len = lc_fetch_clause(cid, _cb, 4u);
if (old_lbd > 2u) {
uint32_t j, d = 0u;
for (j = 0u; j < len; j++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(_cb[j])), wi = 768u + (ql >> 4); uint16_t bit = shl1_16(ql & 15u);
if (!(rd_g_msg_cv_lit(wi) & bit)) { wr_g_msg_cv_lit(wi, rd_g_msg_cv_lit(wi) | bit); d++; }
}
for (j = 0u; j < len; j++) wr_g_msg_cv_lit(768u + ((uint32_t)rd_g_level(lit_var(_cb[j])) >> 4), 0u);
if (d > 0u && d < old_lbd) meta = ((uint8_t)((((d) > 15u ? 15u : (d)) & 0x0Fu) | (((3u) & 3u) << 4u)));
} wr_g_lc_meta(cid, (uint8_t)(meta | 0x30u));
for (i = 0u; i < len; i++) { if (!dec_ac_step()) { *out_len = 0u; *out_lbd = 1u; return 0u; } if (first || lit_var(_cb[i]) != lit_var(p)) analyze_lit(_cb[i], &path_c, &lidx, &blevel); }
} else {
uint32_t off = (uint32_t)lc5_off_rd(cid - (8192u + 8192u)); len = lc_clause_len(off);
if (old_lbd > 2u && len <= 32u) {
uint32_t live = recompute_lbd(off, len);
if (live > 0u && live < old_lbd) meta = ((uint8_t)((((live) > 15u ? 15u : (live)) & 0x0Fu) | (((3u) & 3u) << 4u)));
} wr_g_lc_meta(cid, (uint8_t)(meta | 0x30u));
for (i = 0u; i < len; i++) {
if (!dec_ac_step()) { *out_len = 0u; *out_lbd = 1u; return 0u; }
uint16_t _ql = lc_pool_lit(off + i);
if (first || lit_var(_ql) != lit_var(p)) analyze_lit(_ql, &path_c, &lidx, &blevel);
} }
} else {
uint8_t _sub = rd_g_reason_sub(lit_var(p)); { uint16_t l0, l1, l2, l3, fl = p; uint32_t clen = gate_subclause(rsn, (uint32_t)_sub, &l0, &l1, &l2, &l3);
if (l0 != fl) analyze_lit(l0, &path_c, &lidx, &blevel);
if (l1 != fl) analyze_lit(l1, &path_c, &lidx, &blevel);
if (l2 != fl) analyze_lit(l2, &path_c, &lidx, &blevel);
if (clen == 4u && l3 != fl) analyze_lit(l3, &path_c, &lidx, &blevel);
} } first = 0u; { uint32_t found = 0u;
while (t_idx > lfloor) {
p = wc_rd_g_trail(--t_idx);
if (get_seen(lit_var(p))) { found = 1u; break; }
}
if (!found) { converged = 1u; break; }
} set_seen(lit_var(p), 0u);
if (path_c == 0u || --path_c == 0u) { converged = 1u; break; }
rsn = get_reason(lit_var(p));
if (rsn == 0xFFFFFFFFu) { converged = 0u; break; }
}
if (!converged || g_trial_abort) { g_trial_abort = 1u; return 0u; }
wr_g_learnt_tmp(0, (lit_neg(p)));
if (1) lidx = shrink_learnt(lidx);
for (i = 1u; i < lidx; i++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(i))); wr_g_msg_cv_lit(768u + (ql >> 4), (rd_g_msg_cv_lit(768u + (ql >> 4)) | (shl1_16(ql & 15u)))); }
for (i = 0u; i < 12u; i++) {
uint32_t mp = g_mp_dirty[i], mr = g_mr_dirty[i], bi = 0u;
while (mp) { if (mp & 1u) wr_g_min_poison((i << 5) + bi, 0u); mp >>= 1; bi++; }
bi = 0u;
while (mr) { if (mr & 1u) wr_g_min_rem((i << 5) + bi, 0u); mr >>= 1; bi++; }
g_mp_dirty[i] = 0u; g_mr_dirty[i] = 0u; }
for (i = 1u; i < lidx; i++) {
if (lit_redundant(rd_g_learnt_tmp(i))) wr_g_learnt_tmp(i, (rd_g_learnt_tmp(i) | (0x8000u)));
}
for (i = 1u; i < lidx; i++) {
uint16_t q = rd_g_learnt_tmp(i), q0 = (uint16_t)(q & 0x7FFFu); wr_g_msg_cv_lit(768u + ((uint32_t)rd_g_level(lit_var(q0)) >> 4), (0u));
if (!(q & 0x8000u)) wr_g_learnt_tmp(widx++, (q0));
else set_seen(lit_var(q0), 0u);
} lidx = widx; { uint32_t rb = 0u;
for (i = 1u; i < lidx && rb < 10u; i++) {
uint32_t qv = lit_var(rd_g_learnt_tmp(i)), qr = get_reason(qv);
if (qr == 0xFFFFFFFFu) continue;
if (qr & 0x40000000u) {
uint32_t rv = lit_var((uint16_t)(qr & 0xFFFFu));
if (rv > 0u && !get_seen(rv) && rd_g_level(rv) > 0u) { bump_var(rv); rb++; }
} else if (qr & 0x80000000u) {
uint32_t cid = qr & 0xFFFFu, k;
if ((rd_g_lc_meta(cid) & 0x0Fu) <= 4u) {
uint16_t _cb[12]; uint32_t len = lc_fetch_clause(cid, _cb, 12u);
if (len <= 12u) {
for (k = 0u; k < len && rb < 10u; k++) {
if (!dec_ac_step()) { *out_len = 0u; *out_lbd = 1u; return 0u; }
uint32_t rv = lit_var(_cb[k]);
if (rv != qv && !get_seen(rv) && rd_g_level(rv) > 0u) { bump_var(rv); rb++; }
} } } } } }
for (i = 1u; i < lidx; i++) set_seen(lit_var(rd_g_learnt_tmp(i)), 0u);
if (!g_stable_mode) vmtf_bump_analyzed();
for (i = 1u; i < lidx; i++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(i))); uint32_t wi = 768u + (ql >> 4); uint16_t bit = shl1_16(ql & 15u);
if (!(rd_g_msg_cv_lit(wi) & bit)) { wr_g_msg_cv_lit(wi, (rd_g_msg_cv_lit(wi) | (bit))); lbd++; }
}
for (i = 1u; i < lidx; i++) wr_g_msg_cv_lit(768u + ((uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(i))) >> 4), (0u));
blevel = 0u;
if (lidx > 1u) {
uint32_t best = 1u, best_l = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(1)));
for (i = 2u; i < lidx; i++) {
uint32_t ql = (uint32_t)rd_g_level(lit_var(rd_g_learnt_tmp(i)));
if (ql > best_l) { best_l = ql; best = i; }
} blevel = best_l;
if (best != 1u) {
uint16_t t1 = rd_g_learnt_tmp(1); wr_g_learnt_tmp(1, (rd_g_learnt_tmp(best))); wr_g_learnt_tmp(best, (t1)); } } *out_len = lidx; *out_lbd = lbd; return (lidx == 1u) ? 0u : blevel; }
static void v10_simplify_and_bve_bound(uint32_t max_bound) { (void)max_bound; }
static void bve_reconstruct_model(void) { } static uint32_t pick_branch_var_vmtf(void) { uint32_t cur = g_vmtf_search, steps = 0u;
if (cur == 0xFFFFu || cur == 0u || cur >= g_nvars || get_elim(cur)) cur = g_vmtf_head;
while (cur != 0xFFFFu && steps < 11520u) {
if (!get_elim(cur) && get_assign(cur) == 0u) { g_vmtf_search = cur; return cur; }
cur = (uint32_t)rd_g_vmtf_prev(cur); steps++; }
for (cur = 1u; cur < g_nvars; cur++) {
if (!get_elim(cur) && get_assign(cur) == 0u) { g_vmtf_search = cur; return cur; }
} return 11520u; } static uint32_t pick_branch_var_heap(void) {
while (g_heap_size > 0u) {
uint32_t _te = wc_rd_hp32(0u); uint16_t top = (uint16_t)(_te & 0xFFFFu); g_heap_size--; set_in_heap((uint32_t)top, 0);
if (g_heap_size > 0u) { uint32_t _le = wc_rd_hp32(g_heap_size); heap_sift_down_va(0u, _le & 0xFFFFu, _le >> 16); }
if (!get_elim((uint32_t)top) && get_assign((uint32_t)top) == 0u) return (uint32_t)top;
} return 11520u; } static uint32_t pick_branch_var(void) { const uint32_t _use_stab = g_stable_mode;
if (!0 && !_use_stab && g_nvars > 2u) {
if (g_randec_left == 0u && g_dlevel <= 1u && g_conflicts >= g_next_randec) {
g_randec_cnt++; { uint32_t _x = i_log2_u32(g_randec_cnt + 1u) + 1u; g_randec_left = (_x << 3) + (_x << 1); }
{ uint32_t _x = i_log2_u32(g_randec_cnt + 1u) + 1u; g_next_randec = g_conflicts + (_x << 9) - (_x << 3) - (_x << 2); } }
if (g_randec_left > 0u) {
uint32_t t;
for (t = 0u; t < 64u; t++) {
uint32_t v = 1u + (v10_rand32() & (16384u - 1u));
if (v < g_nvars && !get_elim(v) && get_assign(v) == 0u) return v;
} } }
if (!_use_stab) return pick_branch_var_vmtf();
return pick_branch_var_heap(); } static uint32_t peek_top_act(void) {
while (g_heap_size > 0u) {
uint32_t _te = wc_rd_hp32(0u); uint16_t top = (uint16_t)(_te & 0xFFFFu);
if (!get_elim((uint32_t)top) && get_assign((uint32_t)top) == 0u) return _te >> 16;
g_heap_size--; set_in_heap((uint32_t)top, 0);
if (g_heap_size > 0u) { uint32_t _le = wc_rd_hp32(g_heap_size); heap_sift_down_va(0u, _le & 0xFFFFu, _le >> 16); }
} return 0u; } static void snapshot_target_and_best(void) { uint32_t i, dt = (g_trail_top > g_target_trail + 16u), db = (g_trail_top > g_best_trail + 16u);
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
} } static uint8_t decide_phase(uint32_t v) {
if (!g_stable_mode) {
if (1u) {
uint32_t sw = (g_switched >> 1) & 7u;
if (sw == 1u) return 1u;
if (sw == 3u) return 0u;
}
if (!1u && get_target_valid(v)) return get_target_phase(v);
return get_phase(v); }
if (get_target_valid(v)) return get_target_phase(v);
return get_phase(v); } static int cdcl_solve(uint32_t max_conflicts) { uint32_t need_wipe = 0u, hard_wipe = 0u, bve_stage = 0u, next_bve_cf = 12500u;
while (!g_trial_abort) {
if (!dec_cdcl_iter()) return -1;
int confl = bcp_propagate();
if (g_trial_abort) return -1;
if (g_unsat_root) return 0;
if (confl) {
uint32_t llen = 0u, llbd = 1u, blvl, lrsn; g_conflicts++;
if (g_randec_left > 0u) g_randec_left--;
if (g_dlevel == 0u) return 0;
if (g_conflicts >= max_conflicts) return -1;
blvl = analyze_conflict(&llen, &llbd); g_stat_sum_len += (uint64_t)llen; g_stat_sum_lbd += (uint64_t)llbd; backtrack_to(blvl);
if (g_trial_abort) return -1;
lrsn = add_learnt(llen, llbd);
if (llen > 1u && lrsn != 0xFFFFFFFFu) enqueue_lit(rd_g_learnt_tmp(0), lrsn);
else if (llen > 1u) hard_wipe = 1u;
if (g_conflicts >= g_next_reduce || g_lc5_ncls >= 16383u - 128u || g_lc5_top + 1024u >= 131072u) {
need_wipe = 1u; }
if (g_stable_mode) {
g_act_inc_q8 += 1212u;
if ((g_act_inc_q8 >> 8) > 0xC000u) {
uint32_t i;
for (i = 1u; i < g_nvars; i++) wc_wr_act(i,((wc_rd_act(i) > 0x8000u) ? (uint16_t)(wc_rd_act(i) - 0x8000u) : 0u));
heap32_rescale_all(); g_act_inc_q8 -= (0x8000u << 8); g_max_act = (g_max_act > 0x8000u) ? (g_max_act - 0x8000u) : 0u; } g_act_inc = g_act_inc_q8 >> 8; }
if (g_unsat_root) return 0;
if (0 && g_conflicts >= next_bve_cf && (bve_stage == 0u || 0)) {
static const uint32_t bve_bounds[6] = {0u, 1u, 2u, 4u, 8u, 16u};
static const uint32_t bve_nexts[6] = {25000u, 52000u, 110000u, 230000u, 450000u, 900000u}; uint32_t bd = 0 ? bve_bounds[bve_stage < 6u ? bve_stage : 5u] : 0u;
if (bd > 0u) bd = 0u;
if (bve_stage < 6u) next_bve_cf = bve_nexts[bve_stage];
else next_bve_cf = g_conflicts + 500000u;
bve_stage++; v10_simplify_and_bve_bound(bd);
if (g_unsat_root) return 0;
if (g_trial_abort) return -1;
need_wipe = 0u; hard_wipe = 0u; continue; } { int just_stb = 0;
if (0 == 0 && !0 && !0) {
int do_sw = 0;
if (g_mode_cnt & 1u) do_sw = (g_propagations >= g_mode_props_limit);
else do_sw = (g_conflicts >= g_mode_next_switch);
if (do_sw) {
uint32_t dp = g_propagations - g_mode_props_start; g_mode_cnt++; g_stable_mode ^= 1u; g_switched++; g_mode_props_start = g_propagations; g_avg_cnt = 0u;
if (g_stable_mode) {
uint32_t i; just_stb = 1; g_mode_props_limit = g_propagations + mul_u32(dp ? dp : 500000u, 1u); g_tier1_cur = 2u; g_tier2_cur = 7u; g_sluby_u = 1u; g_sluby_v = 1u; g_next_srest = g_conflicts + (1u << 10u);
for (i = 1u; i < g_nvars; i++) if (!get_elim(i) && get_assign(i) == 0u && (
!get_in_heap(i) )) heap_insert(i);
} else {
uint32_t c = (g_switched + 1u) >> 1; uint32_t lg = i_log2_u32(c + 1u) + 1u; uint32_t sc = (c >= 40u || lg >= 40u) ? 40000u : mul_u32(mul_u32(1000u, c), lg);
if (sc > 40000u) sc = 40000u;
g_mode_next_switch = g_conflicts + sc; g_tier1_cur = 2u; g_tier2_cur = 4u; g_focused_rest_next = g_conflicts + 1u; g_vmtf_search = g_vmtf_head; }
if (g_vmtf_search == 0xFFFFu || get_elim(g_vmtf_search) || get_assign(g_vmtf_search) != 0u)
g_vmtf_search = g_vmtf_head;
if (1 && g_randec_left == 0u && g_conflicts >= g_next_randec) {
g_randec_cnt++; { uint32_t _x = i_log2_u32(g_randec_cnt + 1u) + 1u; g_randec_left = (_x << 3) + (_x << 1); }
{ uint32_t _x = i_log2_u32(g_randec_cnt + 1u) + 1u; g_next_randec = g_conflicts + (_x << 9) - (_x << 3) - (_x << 2); } } } } { uint32_t lbd_q16 = llbd << 16; int do_rest = 0, force_root = 0;
if (g_avg_cnt == 0u) { g_lbd_fast = lbd_q16; g_lbd_slow = lbd_q16; g_avg_cnt = 1u; }
else {
uint32_t lg = i_log2_u32(g_avg_cnt + 1u); uint32_t sf = (lg < 5u) ? lg : 5u; uint32_t ss = (lg < 17u) ? lg : 17u; g_avg_cnt++;
if (lbd_q16 >= g_lbd_fast) g_lbd_fast += shr_u32(lbd_q16 - g_lbd_fast, sf);
else g_lbd_fast -= shr_u32(g_lbd_fast - lbd_q16, sf);
if (lbd_q16 >= g_lbd_slow) g_lbd_slow += shr_u32(lbd_q16 - g_lbd_slow, ss);
else g_lbd_slow -= shr_u32(g_lbd_slow - lbd_q16, ss);
}
if (!g_stable_mode) {
uint64_t _f10 = ((uint64_t)g_lbd_fast << 3) + ((uint64_t)g_lbd_fast << 1); uint64_t _s11 = ((uint64_t)g_lbd_slow << 3) + ((uint64_t)g_lbd_slow << 1) + (uint64_t)g_lbd_slow;
if (g_conflicts >= g_focused_rest_next && (_f10 + 9ULL) >= _s11) {
do_rest = 1; g_focused_restarts++; g_focused_rest_next = g_conflicts + i_log10_u32(g_focused_restarts + 9u); }
} else if (g_conflicts >= g_next_srest) {
do_rest = 1;
if ((g_sluby_u & (0u - g_sluby_u)) == g_sluby_v) { g_sluby_u++; g_sluby_v = 1u; }
else g_sluby_v <<= 1;
g_next_srest = g_conflicts + (g_sluby_v << 10u); }
if (1 && g_stable_mode && g_conflicts >= g_next_rephase) {
if (just_stb) g_next_rephase = g_conflicts + 512u;
else {
uint32_t i, sc = g_rephase_type_idx; g_rephase_type_idx = (sc >= 5u) ? 0u : (sc + 1u); g_rephased++; { uint32_t rn = g_rephased;
uint32_t inc = (rn >= 14u) ? 30000u : (mul_u32(1000u, rn) + mul_u32(100u, mul_u32(rn, rn)));
if (inc > 30000u) inc = 30000u;
g_next_rephase = g_conflicts + inc; }
if (sc == 0u || sc == 3u) {
for (i = 0u; i < (11520u >> 5); i++) {
uint32_t vm = rd_g_best_valid(i); wr_g_phase(i, ((rd_g_phase(i) & ~vm) | (rd_g_best_phase(i) & vm))); wr_g_target_phase(i, (rd_g_phase(i))); wr_g_target_valid(i, (0xFFFFFFFFu)); } g_best_trail = 0u; g_target_trail = 0u;
} else if ((sc == 1u || sc == 4u) && 0) {
int did_wk = 0; backtrack_to(0u); { uint32_t _tot = 0u;
for (i = 0u; i < g_ic_ncls; i++) {
uint32_t _ln = 0u;
if (_ln >= 2u) _tot += _ln;
}
if (g_ic_ncls > 0u && g_ic_ncls <= 108544u && (1536u + g_ic_ncls + 8192u + _tot <= (((((217088u >> 1) + (217088u >> 1)) + (((uint32_t)(((131072u <= 32768u) ? 64 : ((131072u <= 65536u) ? 128 : ((131072u <= 131072u) ? 256 : 512)))) * 512u) >> 1)) + (65536u >> 1)) + (65536u >> 1)))) {
for (i = 0u; i < g_trail_top; i++) {
uint32_t r = get_reason(lit_var(wc_rd_g_trail(i)));
if (r != 0xFFFFFFFFu && (r & 0x80000000u)) set_reason(lit_var(wc_rd_g_trail(i)), 0xFFFFFFFFu);
} wc_lc_reset(); g_lc_ncls = 0u; g_lc_pool_top = 0u;
for (i = 0u; i < (11520u << 1); i++) wr_g_lw_head(i, (0xFFFFu));
rebuild_irred_watches(); need_wipe = 0u; hard_wipe = 0u; } } (void)did_wk;
} else if (sc == 2u) {
uint32_t inv = 1u ? 0u : 0xFFFFFFFFu;
for (i = 0u; i < (11520u >> 5); i++) { wr_g_phase(i, (inv)); wr_g_target_phase(i, (inv)); wr_g_target_valid(i, (0u)); }
g_target_trail = 0u;
} else {
uint32_t orig = 1u ? 0xFFFFFFFFu : 0u;
for (i = 0u; i < (11520u >> 5); i++) { wr_g_phase(i, (orig)); wr_g_target_phase(i, (orig)); wr_g_target_valid(i, (0u)); }
g_target_trail = 0u; } force_root = 1; } }
if (hard_wipe || do_rest || force_root) {
if (hard_wipe) {
backtrack_to(0u); reduce_learnts(); hard_wipe = 0u; need_wipe = 0u;
} else if (force_root) backtrack_to(0u);
else if (g_dlevel > 0u) {
uint32_t keep = 0u;
if (!1) backtrack_to(0u);
else if (!g_stable_mode) {
uint32_t nv = pick_branch_var_vmtf(); uint32_t lim = (nv < g_nvars) ? rd_g_vmtf_stamp(nv) : 0xFFFFFFFFu;
while (keep < g_dlevel) {
uint32_t dv = lit_var(wc_rd_g_trail(rd_g_trail_lim(keep)));
if (rd_g_vmtf_stamp(dv) <= lim) break;
keep++; }
if (keep < g_dlevel) backtrack_to(keep);
} else {
uint32_t ta = peek_top_act();
while (keep < g_dlevel) {
uint32_t dv = lit_var(wc_rd_g_trail(rd_g_trail_lim(keep)));
if ((uint32_t)wc_rd_act(dv) <= ta) break;
keep++; }
if (keep < g_dlevel) backtrack_to(keep);
} } g_restarts++; } } }
} else {
uint32_t v; uint8_t ph;
if (need_wipe) {
reduce_learnts(); need_wipe = 0u;
if (g_unsat_root) return 0;
if (g_qhead < g_trail_top) continue;
} v = pick_branch_var();
if (v == 11520u) return 1;
if (g_dlevel >= 2048u) return -1;
if (g_trail_top > g_max_trail) g_max_trail = g_trail_top;
if (g_conflicts >= 100u) snapshot_target_and_best();
g_decisions++; wr_g_trail_lim(g_dlevel++, ((uint16_t)g_trail_top)); ph = decide_phase(v); enqueue_lit((uint16_t)((v << 1) | (ph ? 0u : 1u)), 0xFFFFFFFFu); } } return -1; }
static void extract_word_from_table(uint32_t base_idx, uint32_t *out_w) { uint32_t j, w = 0u;
for (j = 0u; j < 32u; j++) {
uint16_t l = rd_g_msg_cv_lit(base_idx + j);
if (l == 1u || (l != 0u && lit_val(l) == 1u)) w |= shl1_32(j);
} *out_w = w; } static inline int dec_verify_budget(uint32_t k) {
if (g_verify_lo >= (uint64_t)k) { g_verify_lo -= (uint64_t)k; return 1; }
if (g_verify_hi > 0u) { g_verify_hi--; g_verify_lo -= (uint64_t)k; return 1; }
return 0; } static int solve_kpin_one(const uint32_t cv1_masked[8], uint32_t phase_seed, uint32_t max_conflicts, uint32_t out_cv_got[8], uint32_t out_m1a[16], uint32_t out_m1b[16]) {
uint32_t i, h1[8], h2[8], diff = 0u, hdiff = 0u, pin_bad = 0u; int res; b3_reset_caps(); g_phase_seed = phase_seed; build_kpin_instance(cv1_masked);
if (g_trial_abort) return -1;
if (g_unsat_root) return g_build_overflow ? -2 : 0;
if (g_trial_abort) return -1;
if (g_unsat_root) return g_build_overflow ? -2 : 0;
wc_lc_reset(); g_lc_ncls = 0u; g_lc_pool_top = 0u; rebuild_irred_watches();
if (g_trial_abort) return -1;
rebuild_order_structures();
if (g_trial_abort) return -1;
if (bcp_propagate() || gw_initial_propagate() || bcp_propagate()) return g_trial_abort ? -1 : 0;
lc_all_flush(); wc_core_flush(); res = cdcl_solve(max_conflicts); lc_all_flush(); wc_core_flush(); l1_all_flush();
if (res != 1 || g_trial_abort) return g_trial_abort ? -1 : res;
bve_reconstruct_model();
if (g_trial_abort) return -1;
for (i = 0u; i < 8u; i++) {
extract_word_from_table(512u + (i << 5), &out_cv_got[i]); pin_bad |= ((out_cv_got[i] ^ cv1_masked[i]) & pin_mask_word(i)); }
if (g_trial_abort) return -1;
for (i = 0u; i < 16u; i++) {
extract_word_from_table(i << 5, &out_m1a[i]); out_m1b[i] = out_m1a[i] + ((i == 2u) ? (((uint32_t)B3_KA << 16) + (uint32_t)B3_KA) : (i == 3u) ? ((uint32_t)B3_KB << 16)
: (i == 11u) ? (0u - ((uint32_t)B3_KA << 16)) : (i == 13u) ? (0u - (uint32_t)B3_KA) : 0u); diff |= (out_m1a[i] ^ out_m1b[i]); }
if (g_trial_abort) return -1;
if (!dec_verify_budget(2u)) return -1;
blake3_r3_compress(out_cv_got, out_m1a, 0u, 0u, 64u, 10u, h1); blake3_r3_compress(out_cv_got, out_m1b, 0u, 0u, 64u, 10u, h2);
for (i = 0u; i < 8u; i++) hdiff |= (h1[i] ^ h2[i]);
return (diff != 0u && hdiff == 0u && pin_bad == 0u) ? 1 : -3; }
static int dec_b0_budget(void) {
if (g_b0_lo > 0u) { g_b0_lo--; return 1; }
if (g_b0_hi > 0u) { g_b0_hi--; g_b0_lo = 0xFFFFFFFFFFFFFFFFULL; return 1; }
return 0; } static int trials_remaining(void) { return (g_trials_lo != 0u) || (g_trials_hi != 0u); }
static void dec_trials_budget(void) {
if (g_trials_lo > 0u) { g_trials_lo--; return; }
if (g_trials_hi > 0u) { g_trials_hi--; g_trials_lo = 0xFFFFFFFFFFFFFFFFULL; }
} static void init_verify_budget(void) { uint64_t hi = B3_MAX_TRIALS_HI, lo = B3_MAX_TRIALS_LO; uint64_t s_hi = 0ULL, s_lo = 0ULL, i;
for (i = 0u; i < 6u * (uint64_t)B3_MAX_SEEDS; i++) {
uint64_t prev = s_lo; s_lo += lo; s_hi += hi + (s_lo < prev ? 1ULL : 0ULL); } g_verify_lo = s_lo + 3ULL; g_verify_hi = s_hi + (g_verify_lo < 3ULL ? 1ULL : 0ULL); }
static int phase0_find_b0(const uint32_t iv[8], uint32_t b0[16], uint32_t cv1[8]) {
while (dec_b0_budget()) {
b0[0]++;
if (b0[0] == 0u) {
b0[1]++;
if (b0[1] == 0u) {
b0[12]++;
if (b0[12] == 0u) b0[13]++;
} } blake3_r3_compress(iv, b0, 0u, 0u, 64u, 1u, cv1);
if (cv1[5] == B3_CV5_STAR) return 1;
} return 0; } int run_blake3_r3_kpin_attack(void) { uint32_t iv[8] = {0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au, 0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u};
uint32_t seed_rnd[8], phase_msg[16], phase_out[8], b0[16], cv1[8], cv1_masked[8], cv_got[8], m1a[16], m1b[16]; uint32_t i, s_idx; g_b0_hi = B3_MAX_B0_HI; g_b0_lo = B3_MAX_B0_LO; g_trials_hi = B3_MAX_TRIALS_HI;
g_trials_lo = B3_MAX_TRIALS_LO; b3_init_global_caps(); init_verify_budget(); b0[2] = B3_TAG_M2; b0[3] = B3_TAG_M3; b0[14] = 0u; b0[15] = 0u;
while (trials_remaining()) {
independent_uniform_random256(seed_rnd);
b0[0] = 0u; b0[1] = 0u; b0[12] = 0u; b0[13] = 0u;
b0[4] = seed_rnd[0]; b0[5] = seed_rnd[1]; b0[6] = seed_rnd[2]; b0[7] = seed_rnd[3];
b0[8] = seed_rnd[4]; b0[9] = seed_rnd[5]; b0[10] = seed_rnd[6]; b0[11] = seed_rnd[7];
if (!phase0_find_b0(iv, b0, cv1)) return 0;
dec_trials_budget();
for (i = 0u; i < 8u; i++) cv1_masked[i] = cv1[i] & pin_mask_word(i);
for (s_idx = 0u; s_idx < B3_MAX_SEEDS; s_idx++) {
int r; uint32_t cv_diff = 0u; phase_msg[0] = (uint32_t)g_trials_lo; phase_msg[1] = (uint32_t)(g_trials_lo >> 32); phase_msg[2] = (uint32_t)g_trials_hi; phase_msg[3] = (uint32_t)(g_trials_hi >> 32); phase_msg[4] = s_idx;
for (i = 5u; i < 16u; i++) phase_msg[i] = 0u;
if (!dec_verify_budget(1u)) return 0;
blake3_r3_compress(cv1_masked, phase_msg, 0u, 0u, 64u, 2u, phase_out); r = solve_kpin_one(cv1_masked, phase_out[0], B3_MAX_CONFLICTS, cv_got, m1a, m1b); b3_commit_trial_caps();
if (r == 1) {
for (i = 0u; i < 8u; i++) cv_diff |= (cv_got[i] ^ cv1[i]);
if (cv_diff == 0u) {
uint32_t cv_chk[8], h1[8], h2[8], hdiff = 0u, mdiff = 0u;
if (!dec_verify_budget(3u)) return 0;
blake3_r3_compress(iv, b0, 0u, 0u, 64u, 1u, cv_chk); blake3_r3_compress(cv_chk, m1a, 0u, 0u, 64u, 10u, h1); blake3_r3_compress(cv_chk, m1b, 0u, 0u, 64u, 10u, h2);
for (i = 0u; i < 8u; i++) { cv_diff |= (cv_chk[i] ^ cv1[i]); hdiff |= (h1[i] ^ h2[i]); }
for (i = 0u; i < 16u; i++) mdiff |= (m1a[i] ^ m1b[i]);
if (cv_diff == 0u && hdiff == 0u && mdiff != 0u) {
g_out_b0_0=b0[0]; g_out_b0_1=b0[1]; g_out_b0_2=b0[2]; g_out_b0_3=b0[3]; g_out_b0_4=b0[4]; g_out_b0_5=b0[5]; g_out_b0_6=b0[6]; g_out_b0_7=b0[7]; g_out_b0_8=b0[8]; g_out_b0_9=b0[9]; g_out_b0_10=b0[10]; g_out_b0_11=b0[11];
g_out_b0_12=b0[12]; g_out_b0_13=b0[13]; g_out_b0_14=b0[14]; g_out_b0_15=b0[15]; g_out_m1a_0=m1a[0]; g_out_m1a_1=m1a[1]; g_out_m1a_2=m1a[2]; g_out_m1a_3=m1a[3];
g_out_m1a_4=m1a[4]; g_out_m1a_5=m1a[5]; g_out_m1a_6=m1a[6]; g_out_m1a_7=m1a[7]; g_out_m1a_8=m1a[8]; g_out_m1a_9=m1a[9]; g_out_m1a_10=m1a[10]; g_out_m1a_11=m1a[11];
g_out_m1a_12=m1a[12]; g_out_m1a_13=m1a[13]; g_out_m1a_14=m1a[14]; g_out_m1a_15=m1a[15]; g_out_m1b_0=m1b[0]; g_out_m1b_1=m1b[1]; g_out_m1b_2=m1b[2]; g_out_m1b_3=m1b[3];
g_out_m1b_4=m1b[4]; g_out_m1b_5=m1b[5]; g_out_m1b_6=m1b[6]; g_out_m1b_7=m1b[7]; g_out_m1b_8=m1b[8]; g_out_m1b_9=m1b[9]; g_out_m1b_10=m1b[10]; g_out_m1b_11=m1b[11];
g_out_m1b_12=m1b[12]; g_out_m1b_13=m1b[13]; g_out_m1b_14=m1b[14]; g_out_m1b_15=m1b[15]; return 1; } } } } } return 0; }
```

## Appendix B: `preproc_refc2_v10_10b.c`
```c
/* preproc_refc2_v10_10b.c - Freestanding ISO C99 preprocessing driver (BLAKE3 r=3
 * REF_c2 v10.10b gate-watched <=2 MiB solver; mem_log2=21; zero libc/FP/
 * varshift/mul/div/manual ticks; exact ceil(cap_mult * m) via 64-step restoring div).
 *
 * Tracks all 49 program-enforced caps (c0..c48: ab=3,4,6..14, wc_ab2/3, 7 legacy aux,
 * 12 v10.10 AST-split, 4 v10.10b AST-split) inside g_pp_oc[0..48], selected config in
 * g_pp_oc[50..56], 256-slot b0/cv buffers (32 Stage-A + 128 Stage-B).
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
#define PP_N_STAGE_B 144u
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
static uint64_t g_pp_caps[49];
#define B3_MAX_CONFLICTS pmc
#define B3_PM0 g_sel_pm0
#define B3_PM2 g_sel_pm2
#define B3_CV5_STAR g_sel_cv5
#define B3_KA g_sel_ka
#define B3_KB g_sel_kb
#define B3_RX g_sel_rx
#define B3_CAP_RD_AB3      g_pp_caps[0]
#define B3_CAP_WR_AB3      g_pp_caps[1]
#define B3_CAP_RD_AB4      g_pp_caps[2]
#define B3_CAP_WR_AB4      g_pp_caps[3]
#define B3_CAP_RD_AB5      0ULL
#define B3_CAP_WR_AB5      0ULL
#define B3_CAP_RD_AB6      g_pp_caps[4]
#define B3_CAP_WR_AB6      g_pp_caps[5]
#define B3_CAP_RD_AB7      g_pp_caps[6]
#define B3_CAP_WR_AB7      g_pp_caps[7]
#define B3_CAP_RD_AB8      g_pp_caps[8]
#define B3_CAP_WR_AB8      g_pp_caps[9]
#define B3_CAP_RD_AB9      g_pp_caps[10]
#define B3_CAP_WR_AB9      g_pp_caps[11]
#define B3_CAP_RD_AB10     g_pp_caps[12]
#define B3_CAP_WR_AB10     g_pp_caps[13]
#define B3_CAP_RD_AB11     g_pp_caps[14]
#define B3_CAP_WR_AB11     g_pp_caps[15]
#define B3_CAP_RD_AB12     g_pp_caps[16]
#define B3_CAP_WR_AB12     g_pp_caps[17]
#define B3_CAP_RD_AB13     g_pp_caps[18]
#define B3_CAP_WR_AB13     g_pp_caps[19]
#define B3_CAP_RD_AB14     g_pp_caps[20]
#define B3_CAP_WR_AB14     g_pp_caps[21]
#define B3_CAP_RD_AB15     0ULL
#define B3_CAP_WR_AB15     0ULL
#define B3_CAP_WC_AB2_RD   g_pp_caps[22]
#define B3_CAP_WC_AB2_WR   g_pp_caps[23]
#define B3_CAP_WC_AB3_RD   g_pp_caps[24]
#define B3_CAP_WC_AB3_WR   g_pp_caps[25]
#define B3_CAP_LC_POOL_OPS g_pp_caps[26]
#define B3_CAP_RSUB_OPS    g_pp_caps[27]
#define B3_CAP_UF_STEPS    g_pp_caps[28]
#define B3_CAP_LR_STEP     g_pp_caps[29]
#define B3_CAP_AC_STEP     g_pp_caps[30]
#define B3_CAP_HS_CALL     g_pp_caps[31]
#define B3_CAP_AUX_CALL    g_pp_caps[32]
#define B3_CAP_GE_X2       g_pp_caps[33]
#define B3_CAP_GE_A2       g_pp_caps[34]
#define B3_CAP_GE_X4LM     g_pp_caps[35]
#define B3_CAP_GE_FA       g_pp_caps[36]
#define B3_CAP_CDCL_ITER   g_pp_caps[37]
#define B3_CAP_LW_STEP     g_pp_caps[38]
#define B3_CAP_RL_PIN_STEP g_pp_caps[39]
#define B3_CAP_RL_SCAN     g_pp_caps[40]
#define B3_CAP_RL_WSCAN    g_pp_caps[41]
#define B3_CAP_ADD_BIN     g_pp_caps[42]
#define B3_CAP_LR_WSTEP    g_pp_caps[43]
#define B3_CAP_AC_SCAN     g_pp_caps[44]
#define B3_CAP_RL_ATT      g_pp_caps[45]
#define B3_CAP_SL_WSTEP    g_pp_caps[46]
#define B3_CAP_VMTF_STEP   g_pp_caps[47]
#define B3_CAP_ENQ_SUB     g_pp_caps[48]
#include "b3_r3_refc2_v10_10b.c"

static uint32_t g_pp_dh[512] PA32, g_pp_b0[4096] PA32, g_pp_cv[2048] PA32;
static uint64_t g_pp_mx[256] PA32, g_pp_oc[256] PA32, g_p_hi, g_p_lo;
static uint32_t rd_dh(uint32_t i){return g_pp_dh[i&511u];}
static void wr_dh(uint32_t i,uint32_t v){g_pp_dh[i&511u]=v;}
static uint32_t rd_b0(uint32_t i){return g_pp_b0[i&4095u];}
static void wr_b0(uint32_t i,uint32_t v){g_pp_b0[i&4095u]=v;}
static uint32_t rd_cv(uint32_t i){return g_pp_cv[i&2047u];}
static void wr_cv(uint32_t i,uint32_t v){g_pp_cv[i&2047u]=v;}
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
    wr_oc(54u,(uint64_t)g_sel_ka);wr_oc(55u,(uint64_t)g_sel_kb);wr_oc(56u,(uint64_t)g_sel_rx);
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
  uint32_t i; pmc=maxc;
  for(i=0u;i<49u;i++)g_pp_caps[i]=PP_INIT_CAP;
}
static void pp_load_caps_from_oc(void){
  uint32_t i;
  for(i=0u;i<49u;i++)g_pp_caps[i]=rd_oc(i);
}
static void pp_apply_cfg(uint32_t pm0,uint32_t pm2,uint32_t maxc){
  g_sel_pm0=pm0;g_sel_pm2=pm2;pmc=maxc;
}
static void pp_load_sel_from_oc(void){
  g_sel_pm0=(uint32_t)rd_oc(51u);
  g_sel_pm2=(uint32_t)rd_oc(52u);
  pmc=(uint32_t)rd_oc(53u);
  g_sel_ka=(uint32_t)rd_oc(54u);
  g_sel_kb=(uint32_t)rd_oc(55u);
  g_sel_rx=(uint32_t)rd_oc(56u);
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
  uint32_t b_pm0=0xFFF00000u,b_pm2=0xFFFFFFE0u,b_mc=PP_MAX_C_B;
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
  wr_oc(50u,(uint64_t)best_t);
  wr_oc(51u,(uint64_t)b_pm0);wr_oc(52u,(uint64_t)b_pm2);wr_oc(53u,(uint64_t)b_mc);
  wr_oc(54u,(uint64_t)g_sel_ka);wr_oc(55u,(uint64_t)g_sel_kb);wr_oc(56u,(uint64_t)g_sel_rx);
  pp_load_sel_from_oc();
  return sat;
}
static uint32_t preproc_stage_a_calib_and_select_caps(uint32_t n){
  uint32_t t,i,sat=0u;if(n>32u)n=32u;
  pp_load_sel_from_oc();
  for(i=0u;i<49u;i++)wr_mx(i,0ULL);
  for(t=0u;t<n;t++){
    pp_set_init_caps(PP_MAX_C_A);
    if(pp_run_one(t,t,0u)==1)sat++;
    um(0u,g_pp_caps[0],g_rd_ab3_left);um(1u,g_pp_caps[1],g_wr_ab3_left);
    um(2u,g_pp_caps[2],g_rd_ab4_left);um(3u,g_pp_caps[3],g_wr_ab4_left);
    um(4u,g_pp_caps[4],g_rd_ab6_left);um(5u,g_pp_caps[5],g_wr_ab6_left);
    um(6u,g_pp_caps[6],g_rd_ab7_left);um(7u,g_pp_caps[7],g_wr_ab7_left);
    um(8u,g_pp_caps[8],g_rd_ab8_left);um(9u,g_pp_caps[9],g_wr_ab8_left);
    um(10u,g_pp_caps[10],g_rd_ab9_left);um(11u,g_pp_caps[11],g_wr_ab9_left);
    um(12u,g_pp_caps[12],g_rd_ab10_left);um(13u,g_pp_caps[13],g_wr_ab10_left);
    um(14u,g_pp_caps[14],g_rd_ab11_left);um(15u,g_pp_caps[15],g_wr_ab11_left);
    um(16u,g_pp_caps[16],g_rd_ab12_left);um(17u,g_pp_caps[17],g_wr_ab12_left);
    um(18u,g_pp_caps[18],g_rd_ab13_left);um(19u,g_pp_caps[19],g_wr_ab13_left);
    um(20u,g_pp_caps[20],g_rd_ab14_left);um(21u,g_pp_caps[21],g_wr_ab14_left);
    um(22u,g_pp_caps[22],g_wc_ab2_rd_left);um(23u,g_pp_caps[23],g_wc_ab2_wr_left);
    um(24u,g_pp_caps[24],g_wc_ab3_rd_left);um(25u,g_pp_caps[25],g_wc_ab3_wr_left);
    um(26u,g_pp_caps[26],g_lc_pool_ops_left);um(27u,g_pp_caps[27],g_rsub_ops_left);
    um(28u,g_pp_caps[28],g_uf_steps_left);um(29u,g_pp_caps[29],g_lr_step_left);
    um(30u,g_pp_caps[30],g_ac_step_left);um(31u,g_pp_caps[31],g_hs_call_left);
    um(32u,g_pp_caps[32],g_aux_call_left);
    um(33u,g_pp_caps[33],g_ge_x2_left);um(34u,g_pp_caps[34],g_ge_a2_left);
    um(35u,g_pp_caps[35],g_ge_x4lm_left);um(36u,g_pp_caps[36],g_ge_fa_left);
    um(37u,g_pp_caps[37],g_cdcl_iter_left);um(38u,g_pp_caps[38],g_lw_step_left);
    um(39u,g_pp_caps[39],g_rl_pin_step_left);um(40u,g_pp_caps[40],g_rl_scan_left);
    um(41u,g_pp_caps[41],g_rl_wscan_left);um(42u,g_pp_caps[42],g_add_bin_left);
    um(43u,g_pp_caps[43],g_lr_wstep_left);um(44u,g_pp_caps[44],g_ac_scan_left);
    um(45u,g_pp_caps[45],g_rl_att_left);um(46u,g_pp_caps[46],g_sl_wstep_left);
    um(47u,g_pp_caps[47],g_vmtf_step_left);um(48u,g_pp_caps[48],g_enq_sub_left);
  }
  for(i=0u;i<49u;i++){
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
uint32_t run_preproc_v10_10b(void){
  uint32_t nd,nc,nh,sp,sa,sb,acc=0u,i;
  g_sel_cv5=PP_INIT_CV5;
  g_verify_lo=1000000ULL;
  g_verify_hi=0ULL;
  nd=preproc_diff_scan();
  g_p_hi=0ULL;g_p_lo=4398046511104ULL;
  nc=preproc_mine_b0(0u,32u,PP_B0_SEED_A,0u);
  nh=preproc_mine_b0(32u,PP_N_STAGE_B,PP_B0_SEED_B,0u);
  sp=preproc_spec_and_tune_search(nc);
  sa=preproc_stage_a_calib_and_select_caps(nc);
  sb=preproc_stage_b_holdout(nh);
  for(i=0u;i<57u;i++)acc^=(uint32_t)rd_oc(i);
  return (nd^(sp<<4)^(sa<<8)^(sb<<16))+rd_dh(0u)+rd_b0(0u)+acc;
}
```
