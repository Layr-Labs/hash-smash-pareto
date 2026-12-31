# SHA-256 `R=41` `v7.15` `M1` - `B1+ly7+B2+B4`, `HA s11/s19/s23`, `w14 bpo=19`, `M=7168/PAY=52B` (110.3953b, adv=0, mem=20)
- **Profile:** `sha256-r41-prefix-v1` (`D_41=62927`, `N_41=70987`, `mem=20`, `p_succ=0.39`, `adv=0`).
- **Bound:** `B_TOTAL=107438824603405749781598386997577121792` (`time_log2=110.395391487750`, `strict32_est=110.421254406319`, `ONE_TIME_TOT=359629484127852162`, `P1_CHUNK_WIN=356002865195113250816`, `N_STEPS=100`, `MAX_OUT=40182937729427295993017859805` [`2^95.021<2^96`], `MAX_DRAW_BITS=112` [`2^110.969<2^111`], `MAX_EPOCHS=2844169053655559658511`, `K_MACRO=2^28`).
- **Deltas:** vs `#1` `v7.5d` (`2ba4f12a`, `111.351197`): **`-0.955805 b`**; vs `v7.12` (`110.566052`): **`-0.170660 b`**; vs `v7.8b`: **`-0.539476 b`**.
- **C99:** App. B `r41_v715_m1_oc.c` (`344113` B, `e33741cfb17e836a`, `data=0`, GCC+Clang `-Os/-O2` `nm -u` EMPTY, `0` warnings, `0` overrides/pins).
## 1. Pure `M1` Architecture, Exhibited `HA` Cuts & Clean-Room Invariants
`dc=3g`, `wb=96g`, `uf(K,Wa,Wr)=3(K-1)Wa+3KWr+3K`, `pw256_t` (`32B`, `PAY=52B` <=3 slots w/ barrel-shift mux), `r4_cap(c127)=ceil(c127*127/4096)*4096^2`.
1. **Pure `M1` (`R41_K32_MODE=0`):** hardened `b19==b10` -> `100.00% TOP8`, `0 MID8`, `r_w14=1.0212x` (`N=256`: `eq14=891,225`, `fp14=9,460`, `r15_bad=0`, `_xi=_Zh=0`). Zero 2-tier correlation caveat, zero `evict-weak`, zero `lo_bm`.
2. **Uniform `adv=0` `P0` (`pp_search_b5_k20` + `ca_eval_pop`):** `who=0,1` over all 16 `q_xor` cosets + `16x1200` SA + `n_pk=4` greedy `k_need` pinning + 24-restart exact integer `base_a/base_e` coordinate ascent (`NPOP=96`, `2` passes, `ca_dds[2048]` in `.p0`). Runtime output: `(CA=0x21e70a7cu, CE=0xf015801fu)`, `free=128/123` excl. `PP_U4_OUTER_BITS`, `_xC=1`, `bad_r17=0/262,144`, `evals=152,516<<2,000,000` (`_Zx+=12/eval`), full-128 `TOP8=1.8259x` (`0.9914x` of `K16CA`). Zero overrides/pins; `DC-4` bills WC `2,000,000 x 150,000,000 = 3.0e14 g`.
3. **Exhibited Bit-Exact `M1` Gate Cuts (in App. B & ASan-verified):**
   - `r41_add_0x88000_top2(r0, dw30)`: `15b` HA + `2b` top fixup (`s31=x31^c30^t30^(!dw30)`): `6+2+20+2+3=33g` exact (0g INV, same basis as `add32=154g`), billed **`34g`** vs `154g` u32 add (`mm=0/1,000,000`, `-133.87T` in `s11`).
   - `r41_sub_const11(x, cv)`: P0-constant 11b subtractor (`b0`: wire/INV, `b1..10`: `2g/bit` = `20g`), billed **`21g`** vs `50g` u11 sub (`mm=0/4,194,304` exhaustive, `-38.75T` in `s19/s23`).
4. **Straight-Line `PAY=52B` Replay, 22 `R4_cap` Rings & AST Note:** `M=7168, PAY=52B` (`wl7..wl15` verbatim), ZERO replay DFS (`_17`/`_07`/`solve_cheq2_f7` uncalled in `P2`; `DC-2E` `714,000g/rep`). All 22 rings set `_xi=1;_Zh=1` immediately, sized at `1.25x` `N=256` normalized mean (`0/22` ovf, zero `N=64` avg in `DC-1`, zero residual row). Pure 1D `AS-KBW-100` stops on `_yf>=r41_as_thr(t)` (`99` switch cases, `0 B .rodata`). `r41_k6_v3_z16_w14.h` (`bpo=19x52=988<=1,024`) wraps `R41W14_GA/GX` in `for(i=0;i<32;i++)` loops; `mm=0` vs 41R FIPS-180-4 verified over `988` subs, loop-control cost bounded via `Table P2-V3`.
## 2. P1 Enforced Stopping Controls (22 Rings) & 4-Way Freestanding ELF
### Table P1-STOP: All 22 Ring Caps (`1.25x` `N=256`) & Loop Limits
|Constant|Value|`wraps`/`tot`|Site|
|---|---:|---:|---|
|`P1_CAP_HF14_BLK_127`|`141909`|`4401`/`73836527616`|`R41_RTICK`|
|`P1_CAP_LO11_BLK_127`|`2581`|`81`/`1358954496`|`R41_RTICK`|
|`P1_CAP_W14N_BLK_127`|`745666`|`23121`/`387906011136`|`R41_RTICK`|
|`P1_CAP_S12_PRE_ALL_127`|`19957519`|`618801`/`10381758038016`|`R41_RTICK`|
|`P1_CAP_S12_CAR_ALL_127`|`15958275`|`494801`/`8301383254016`|`R41_RTICK`|
|`P1_CAP_S12_K1_2S_127`|`5209338`|`161521`/`2709872705536`|`R41_RTICK`|
|`P1_CAP_S12_K2_2S_127`|`645040`|`20001`/`335561097216`|`R41_RTICK`|
|`P1_CAP_S12_PK6_127`|`36123`|`1121`/`18807259136`|`R41_RTICK`|
|`P1_CAP_S12_MRG_FAST_127`|`358642`|`11121`/`186579419136`|`R41_RTICK`|
|`P1_CAP_S12_MRG_U64_127`|`2581`|`81`/`1358954496`|`R41_RTICK`|
|`P1_CAP_S15_BLK_127`|`1158491`|`35921`/`602654375936`|`R41_RTICK`|
|`P1_CAP_S_UF_BLK_127`|`2066707`|`64081`/`1075100778496`|`R41_RTICK`|
|`P1_CAP_NZ12_127`|`56764`|`1761`/`29544677376`|`R41_RTICK`|
|`P1_CAP_B5_CHK_127`|`25802`|`801`/`13438550016`|`R41_RTICK`|
|`P1_CAP_B8_CHK_127`|`72245`|`2241`/`37597741056`|`R41_RTICK`|
|`P1_CAP_B11_CHK_127`|`170291`|`5281`/`88600477696`|`R41_RTICK`|
|`P1_CAP_RP_CALLS_127`|`20642`|`641`/`10754195456`|`R41_RTICK`|
|`P1_CAP_K1_1L_127`|`3527076`|`109361`/`1834773118976`|`R41_RTICK`|
|`P1_CAP_K1_2L_127`|`3929580`|`121841`/`2044152774656`|`R41_RTICK`|
|`P1_CAP_NON_Z12_127`|`3586419`|`111201`/`1865643196416`|`R41_RTICK`|
|`P1_CAP_RP_SKIP_127`|`28382`|`881`/`14780727296`|`R41_RTICK`|
|`P1_CAP_DF_SP_127`|`3865076`|`119841`/`2010598342656`|`R41_RTICK`|
|`EQ14_BLK`/`F14_BLK`/`DFS_BLK`/`F13`/`STORE`|`40M`/`60M`/`64M`/`5120`/`1024`|—|`_y7`,`_1X`,`_xW`|
|`KREY`/`PP_EVAL`/`M`/`A40`/`EVAL`/`REP`|`1024`/`2M`/`7168`/`20`/`764928074`/`1496752`|—|`_1X`,`_2f`,`pp_search_b5_k20`|
### Table 4.0B (4-Way Freestanding `-std=c99 -ffreestanding -fno-builtin -nostdlib -Werror`, `nm -u` EMPTY)
|Toolchain|`.text`|`.data`|`.bss`|`.rodata`|ALLOC|Stack|Peak|Spare vs `2^20`|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|GCC `-Os`|`409657`|`0`|`516997`|`1908`|`954786`|`8040`|`962826`|`85750`|
|GCC `-O2`|`464821`|`0`|`516997`|`4120`|`1018204`|`6952`|`1025156`|`23420`|
|Clang `-Os`|`449274`|`0`|`516828`|`7584`|`973686`|`14248`|`987934`|`60642`|
|Clang `-O2`|`504055`|`0`|`516796`|`8384`|`1029235`|`14072`|`1043307`|`5269`|
Chains: GCC `-Os` `P0=3960,P2=7992` (`max=r41_v714_eval64_wrap:6608`); GCC `-O2` `P0=4248,P2=6904` (`max=r41_v714_eval64_wrap:5344`); Clang `-Os/-O2` `max=r41_v714_eval64_wrap:6904`/`6888`.
## 3. `r41_k6_v3_z16_w14.h` Per-Round P2 Gates & `Table SC-1`
### Table P2-V3 (`v713_gl.json`, `mm=0 / 1,048,576`, `bpo=19x52=988<=1,024`)
|Component|AND|XOR|Total (g/sub)|Per-Lane (g/l)|
|---|---:|---:|---:|---:|
|`r41v3_z16w14_body`|`461448`|`1723900`|`2185348`|`34146.062`|
|`r41v3_z16w14_build_trees`|`18383`|`33689`|`52072`|`813.625`|
|`gray32_update` / `init_b0`|—|—|`1349.85`+`2358/19`|`21.091`|
|**TOTAL (`gl_32b_468`)**|—|—|**`2,238,770`**|**`34167.15390625`**|
### Table SC-1: Per-Function Op-Kind Source Census
|Function|add|sub|xor|and|or|sh|cmp|
|---|---:|---:|---:|---:|---:|---:|---:|
|`oc_tape_build`|1|1|0|5|4|10|11|
|`oc_partition`|0|3|0|0|0|5|6|
|`oc_scan_batch`|9|3|6|9|13|19|41|
|`oc_tscan_hits`|0|0|1|2|1|3|6|
|`r41_v714_hoist_bh`|16|0|6|22|0|0|18|
|`r41_v714_eval64_wrap`|0|0|0|1|0|1|0|
|`r41_add_0x88000_top2`|0|0|11|10|7|12|2|
|`r41_sub_const11`|0|0|5|3|2|3|1|
|`b4_pair_k11`|0|0|95|72|29|0|16|
|`b4_pair_k12`|0|0|118|78|39|0|32|
|`df45_exec_one`|0|0|8|14|7|9|23|
|`ca_eval_pop`|8|0|12|14|11|18|32|
|`pay_rd_w256`|10|0|0|4|0|3|3|
|`pay_wr_w256`|15|3|0|4|0|3|12|
|`r41_as_thr`|0|0|0|0|0|0|0|
|`p1_setup_replay_outer`|39|137|5|31|27|15|10|
|`r41_v710_oc_on_hit`|1|0|0|18|5|2|6|
|`phase1_sort_cores`|3|0|1|0|0|4|10|
## 4. `caps-v7` Gate Ledger & Itemized `DC-1..4` Decompositions
[LEDGER-CITE:P1_DIRECT_SUM] DC-1: 724040123071376/win (t=59 slice P1_W_SL=21004169046511681798144; 22 R4_cap, HA s11/s19/s23, ZERO N=64 avg, ZERO residual, diff=0).
[LEDGER-CITE:P2_DIRECT_SUM] DC-2: 138795403/batch (OrOffCompact M=7168 TW=10 MPC=192 R_DC=14 + w14 bpo=19, diff=0).
[LEDGER-CITE:P2_EPOCH_DIRECT_SUM] DC-2E: 21242893493380/epoch x MAX_EPOCHS=2844169053655559658511 (PAY=52B straight-line replay 714000g/rep, ZERO DFS, diff=0).
[LEDGER-CITE:ONE_DIRECT_SUM] DC-3 (1x): 1259442825620317 (v7.12 base + oc_tape_build M=7168 TW=10, diff=0).
[LEDGER-CITE:P0_UNIFORM_DERIV] DC-4 (1x): 358072886821808888 (v7.12 16 rows + M1 uniform CA+SA WC 3.0e14g, adv=0, diff=0).
[LEDGER-CITE:UNIFIED_BUDGET] AS-KBW-100 unified residual=43652415412151815193201594098361721057 (fixed+unified=107438824603405749781598386997577121792 == B_TOTAL, ZERO double-count).
[LEDGER-CITE:TARGET_COMPRESSIONS] MAX_EPOCHS=2844169053655559658511 x 767921578 (CAP_EVAL=764928074+2*CAP_REP=2993504) x N_41=70987.
[LEDGER-CITE:CAPS_RULE] M=7168,PAY=52B,TW=10,MPC=192,ST1=2636,ST2=451,BI=11,R_DC=14,KH=21,A40=20,FP=763494664,EVAL=764928074,REP=1496752,STORE=1024,K_MACRO=2^28,KREY_STRIDE=1024,PP_EVAL_WC=2000000.
[LEDGER-CITE:MEM_AND_CAS] M=7168,PAY=52B,TW=10,AB_PAY=14,AB_A40=13,TAPE_IC_AB=10,TAPE_KA_AB=13; g_c_pay[11648] ab=14 (barrel-shift mux, <=3 pw256_t, 3x R/W billed); g_c_A40[7168] ab=13; g_oc_tape_ic[640] ab=10; g_oc_tape_k/a ab=13; pure switch(t) AS-KBW-100.
### DC-1 (`SC-P1`: pure `M1`, `B1+ly7+B2+B4[excl s16]`, `HA s11/s19/s23`, 22 `R4_cap`, `diff=0`)
|Component|Count|Unit|Total|
|---|---:|---:|---:|
|dc:krey_reinit(4096x2:2x1b+7xbitrev32_c)|10157|3|30471|
|dc:hoist_eo|20799408|3|62398224|
|dc:p1_unpack_outer_kz(192*base*4)|15973944713|3|47921834139|
|dc:pair_st|192967745447|3|578903236341|
|dc:pk6_1d(+1ov/blk)|14021751432|3|42065254296|
|dc:st_from_u64(+1ov/blk)|73614195012|3|220842585036|
|dc:mrg_fast(+1ov/blk)|1357152053163|3|4071456159489|
|dc:mrg_u64(+1ov/blk)|1647198051|3|4941594153|
|dc:eq_su_dedup+shb|54367069789|3|163101209367|
|dc:f13_post1|431691505157|3|1295074515471|
|dc:p1_w15_s15_m2_fork(6*n_s15)|5430753019436|3|16292259058308|
|dc:d5_d8_reg_dfs_ctrl((r10d7)*6+s3*4)|112943641796|3|338830925388|
|dc:d5_d8_bitwave(8*F13*4097*128)|10774065818|3|32322197454|
|dc:d5_d8_ext_fiber(6M*512)|12326930320|3|36980790960|
|dc:d5_d8_scan_s0(152*300M+2048*50k)|183388769607|3|550166308821|
|dc:d5_d8_solve_r10(8*R10*300M)|57782485873|3|173347457619|
|dc:d5_d8_solve_cheq2(R6*284M)|18233584432|3|54700753296|
|wb:krey_step|83380437|3|250141311|
|wb:outer_setup|1331162060|3|3993486180|
|wb:u4_0|679706354|3|2039119062|
|wb:u4_hi6|10195595298|3|30586785894|
|wb:u4_u31|10875301651|3|32625904953|
|wb:hoist_eo|1331162060|3|3993486180|
|wb:p1_unpack_outer_kz(192*base*4)|15973944713|3|47921834139|
|wb:pair_st|1157806472676|3|3473419418028|
|wb:pk6_1d(+1ov/blk)|224348022894|3|673044068682|
|wb:st_from_u64(+1ov/blk)|224348022894|3|673044068682|
|wb:mrg_u64(+1ov/blk)|8109282712|3|24327848136|
|wb:eq_su_dedup+shb|2201866326423|3|6605598979269|
|wb:w14_setup|1968245368921|3|5904736106763|
|wb:u4_reb_on_lo11|14528899319|3|43586697957|
|wb:f13_post1|727059377106|3|2181178131318|
|wb:p1_w15_s15_m2_fork(14*n_s15)|12671757045350|3|38015271136050|
|wb:krey_f13(1280x40=51200;128b wb)|26297452|3|78892356|
|wb:d5_d8_bitwave(8*F13*4097*128)|10774065818|3|32322197454|
|wb:d5_d8_ext_fiber(6M*512)|12326930320|3|36980790960|
|wb:d5_d8_scan_s0(152*300M+2048*50k)|183388769607|3|550166308821|
|wb:d5_d8_solve_r10(8*R10*300M)|57782485873|3|173347457619|
|wb:d5_d8_solve_cheq2(R6*284M)|18233584432|3|54700753296|
|uf:p1_w15_flat(K_f=2,Wa=816,Wr=0)|675746064|2454|1658280841056|
|uf:u4_eval_hi6(K_f=2,Wa=288,Wr=0)|318612354|870|277192747980|
|uf:u4_eval_u31(K_f=2,Wa=256,Wr=0)|339853177|774|263046358998|
|uf:krey32_init_val(K_f=3,Wa=256,Wr=576)|6665|6729|44848785|
|uf:p1_run_u4_tree(K_f=1,Wa=128,Wr=0)|21240825|3|63722475|
|uf:phase1_run_window(K_f=1,Wa=0,Wr=32)|2|99|198|
|uf:krey32_draw_128_stream(K_f=1,Wa=0,Wr=0)|20799408|3|62398224|
|uf:fam0_hoist_eo_base(K_f=2,Wa=0,Wr=0)|679706354|6|4078238124|
|uf:w14_qft_flat(K_f=1,Wa=64,Wr=0)|19406489662|3|58219468986|
|uf:p1_process_eq14_hit(K_f=2,Wa=96,Wr=32)|27760438691|486|13491573203826|
|uf:extract_f14_b1_7s(K_f=1,Wa=480,Wr=32)|19003193530|99|1881316159470|
|uf:u4_rebuild_full_eq14(K_f=1,Wa=544,Wr=0)|227014053|3|681042159|
|uf:p1_push_f13_surv(K_f=5,Wa=256,Wr=0)|4926|3087|15206562|
|uf:p1_w15_s15(K_f=1,Wa=238,Wr=0)|905125503240|3|2715376509720|
|uf:p1_w15_s4(K_f=1,Wa=238,Wr=0)|2213514066362|3|6640542199086|
|uf:p1_w15_s8(K_f=1,Wa=238,Wr=0)|2213514066362|3|6640542199086|
|uf:p1_w15_s11(K_f=1,Wa=238,Wr=0)|2213514066362|3|6640542199086|
|uf:p1_w15_s19(K_f=1,Wa=238,Wr=0)|2141560854114|3|6424682562342|
|uf:p1_w15_s23(K_f=1,Wa=238,Wr=0)|2141560854114|3|6424682562342|
|uf:p1_w15_s26(K_f=1,Wa=238,Wr=0)|2141560854114|3|6424682562342|
|uf:p1_w15_s29(K_f=1,Wa=238,Wr=0)|2141560854114|3|6424682562342|
|uf:krey32_draw_128(K_f=3,Wa=128,Wr=0)|1587|777|1233099|
|uf:phase1_close_f13_survivor(K_f=2,Wa=0,Wr=32)|19699|198|3900402|
|uf:bitwave_lsb_exists_full(K_f=2,Wa=416,Wr=32)|26005607|1446|37604107722|
|uf:extract_lsbeq_fiber(K_f=2,Wa=640,Wr=32)|6427|2118|13612386|
|uf:scan_ch_s0_all(K_f=2,Wa=352,Wr=32)|159|1254|199386|
|uf:solve_cheq2_core(K_f=2,Wa=384,Wr=96)|80|1734|138720|
|uf:solve_r10_cheq_f10_all(K_f=1,Wa=352,Wr=96)|60|483|28980|
|uf:solve_cheq2_f7(K_f=1,Wa=224,Wr=96)|20|291|5820|
|uf:count_cheq2_exists(K_f=1,Wa=192,Wr=32)|2539|99|251361|
|uf:verify_phase1_core_r41(K_f=2,Wa=1040,Wr=32)|20|3318|66360|
|uf:phase1_insert_core(K_f=1,Wa=976,Wr=32)|20|99|1980|
|bitrev32_c:7x(8*and+5*or)=56*and+35*or=91 ops(billed in int32_and/or)|5376|0|0|
|outer:phase1_collect_routeB_cores 128b|2|1426|2852|
|dc:ring64x64_20x_all22(3g,sum_R4_cap0_21)|32026061176832|3|96078183530496|
|wrap:ring4096_all22(381g,ceil_sum_div_4096)|7818862592|381|2978986647552|
|b1:f13_ensure_lz0_u11(658g,R4_cap0_HF14)|73836527616|658|48584435171328|
|b1:f13_bs_adv_primitives(u11;R4_cap2_W14N)|387906011136|154|59737525714944|
|b1:surv_b10_rebuild_and_1F(4300g,eq_cap_bound)|929524702|4300|3996956218600|
|b2:df45_b5m_chk(1040g,R4_cap13_B5_CHK)|13438550016|1040|13976092016640|
|b2:df45_b8m_chk(1064g,R4_cap14_B8_CHK)|37597741056|1064|40003996483584|
|b2:df45_b11_ins_32x4(1410g,R4_cap15_B11_CHK)|88600477696|1410|124926673551360|
|df_v5:rp_calls_lazy_recover(2496g,R4_cap16)|10754195456|2496|26842471858176|
|df_v5:rp_skip_wi16_mux16(300g,R4_cap20)|14780727296|300|4434218188800|
|df_v5:defer_fork_splits(24g,R4_cap21)|2010598342656|24|48254360223744|
|df_v5:ctz64_narrow_eq14_leaf(300g,R4_cap0)|73836527616|300|22150958284800|
|adv_sc:branch_dc_k1_1(3g,R4_cap17_K1_1L)|1834773118976|3|5504319356928|
|adv_sc:branch_dc_k1_2(6g,R4_cap18_K1_2L)|2044152774656|6|12264916647936|
|v715_ha:yY_hoist_s23_sub_const11(21g;exhibited)|371929250926|21|7810514269446|
|v715_ha:yY_hoist_s19_sub_const11(21g;exhibited)|952902756834|21|20010957893514|
|v715_ha:yY_hoist_s11_add88k_top2(34g;exhibited)|1115584415584|34|37929870129856|
|v715_strict:yY_hoist_flat_b21_full(u32;154g)|519480520|154|80000000080|
|eq7:pay_pack_52b_and_wr_mux(cap=1024,6200g)|1024|6200|6348800|
|eq7:w6_res_E3_E2_E1_and_ctrl(cap=1024,2283g)|1024|2283|2337792|
|eq7:compress41_reg_in_1X(cap=1024,N_41)|1024|70987|72690688|
|eq7:a40_dedup_cmp(cap=1024*M,eq32+dc)|7340032|66|484442112|
|**DC-1 Sum/win**|—|—|**724040123071376**|
### DC-2 (`SC-P2`: `r41_k6_v3_z16_w14.h bpo=19` + `OrOffCompact M=7168,TW=10`, `diff=0`)
|Component|Count|Unit|Total|
|---|---:|---:|---:|
|eval64:r41_k6_v3_z16_w14_body(52x2185348;A=461448,X=1723900)|52|2185348|113638096|
|eval64:r41_k6_v3_z16_w14_build_trees(52x52072)|52|52072|2707744|
|eval64:r41_k6_v3_z16_w14_hdr_gray468(52x1350)|52|1350|70200|
|eval64:v3_z16w14_hoist_amort(bpo=19,+2358/19)|1|2261|2261|
|dc5:oc_prep(k=6,B=4096,pop32=140,takek=745)|1|1352934|1352934|
|dc5:oc_cswap_active1b(k=6,B=4096)|1|9715712|9715712|
|dc6:lfsr15_steps(subs=52)|52|30|1560|
|dc6:oc_ctrl(k=6,B=4096)|1|1340668|1340668|
|dc6:bkt_ctrl_and_cache(C=64)|1|78272|78272|
|dc7:nz_tree_build(C=64,127x128+128x66)|64|24704|1581056|
|dc7:nz_shift_zero_tz(C*127,4x32g)|8128|128|1040384|
|dc7:st1_direct_kb(cap=2636,b=10)|2636|1446|3811656|
|dc7:st2_direct_kb(cap=451,b=7)|451|1062|478962|
|dc7:modeA_tscan(r_dc=14,T=12,bi=11)|14|89135|1247890|
|dc8:fixed_tape_loads(words=640,bits=20)|12800|32|409600|
|dc8:fixed_tape_shifts(ticks=20480,bits=20)|20480|41|839680|
|dc8:st1_scalar_dispatch(cap=2636)|2636|160|421760|
|dc10:wb_frame_store_64lanes_init|1|56968|56968|
|**DC-2 Sum/batch**|—|—|**138795403**|
### DC-2E (`SC-EP`: `K_MACRO=2^28`, `PAY=52B` straight-line replay, ZERO DFS, `diff=0`)
|Component|Count|Unit|Total|
|---|---:|---:|---:|
|eval:w14_init_b0+a40_f_sub|764928074|3320|2539561205680|
|uf:r41_eval_one_a40(2,608,32)|764928074|2022|1546684565628|
|eval:dc(30*3)+wb(320*3)|764928074|1050|803174477700|
|eval:full32_a40_reg_cmp(eq32+dc)|764928074|66|50485252884|
|rep:uf_krey(6729)+cfm(2598)+set(99)|1496752|9426|14108384352|
|rep:uf_2xc41(2*6921)|1496752|13842|20718041184|
|rep:macro_O1(16384*600+324576)|1496752|10154976|15199480637952|
|rep:pay_rd_w256_mux+unpack_52b(3xw256)|1496752|7600|11375315200|
|rep:p1_setup_replay_straightline_krey1024_yM|1496752|706400|1057305612800|
|**DC-2E Sum/epoch**|—|—|**21242893493380**|
### DC-3 (`SC-ONE`: `v7.12` + `oc_tape_build M=7,168 TW=10`, `diff=0`)
|Component|Count|Unit|Total|
|---|---:|---:|---:|
|dc:pp+batcher+disp|6490035|3|19470105|
|wb:pp+batcher+disp|11701130|3|35103390|
|uf:pp_build_joint_w_sheet(K_f=3,Wa=128,Wr=32)|8192|1065|8724480|
|uf:pp_build_sheet(K_f=19,Wa=128,Wr=32)|133274075664|8793|1171878947313552|
|uf:pp_carry_ok(K_f=16,Wa=64,Wr=32)|128000000|4464|571392000000|
|uf:pp_eval_core(K_f=5,Wa=384,Wr=32)|2000000|5103|10206000000|
|uf:pp_extract_fx_uvv(K_f=2,Wa=160,Wr=32)|8192|678|5554176|
|uf:pp_gf_add(K_f=5,Wa=64,Wr=32)|2097152|1263|2648702976|
|uf:pp_gf_init(K_f=2,Wa=32,Wr=32)|8192|294|2408448|
|uf:pp_gf_solve(K_f=14,Wa=32,Wr=32)|65536|2634|172621824|
|uf:pp_gf_solve_rhs(K_f=2,Wa=96,Wr=32)|65536|486|31850496|
|uf:pp_gf_solve_zero(K_f=13,Wa=32,Wr=32)|65536|2439|159842304|
|uf:pp_hk_apm_ok(K_f=3,Wa=64,Wr=32)|34816|681|23709696|
|uf:pp_parity32(K_f=2,Wa=32,Wr=32)|32000000|294|9408000000|
|uf:pp_popcnt32(K_f=17,Wa=32,Wr=32)|2021265920|3219|6506454996480|
|uf:pp_s0T(K_f=2,Wa=32,Wr=32)|1048576|294|308281344|
|uf:pp_s1T(K_f=2,Wa=32,Wr=32)|1048576|294|308281344|
|uf:pp_signed_from_mask(K_f=8,Wa=64,Wr=32)|2000000|2136|4272000000|
|uf:pp_sm64(K_f=17,Wa=64,Wr=64)|11631616|6387|74291131392|
|uf:pp_zu_prop(K_f=3,Wa=320,Wr=32)|65536|2217|145293312|
|uf:pp_f_init_inv_s0(K_f=1,Wa=0,Wr=0)|1|3|3|
|uf:pp_f_f12_exact(K_f=2,Wa=64,Wr=64)|16384|582|9535488|
|uf:pp_f_f11_exact(K_f=2,Wa=64,Wr=64)|16384|582|9535488|
|uf:pp_f_gf_count_s0(K_f=2,Wa=128,Wr=64)|2013265920|774|1558267822080|
|uf:pp_f_gf_add(K_f=2,Wa=128,Wr=32)|124822487040|582|72646687457280|
|uf:pp_f_s0T(K_f=1,Wa=32,Wr=32)|62411243520|99|6178713108480|
|uf:krey32_draw_128(K_f=3,Wa=128,Wr=0;3*2*128+9=777)|1|777|777|
|uf:pp_accept_int(K_f=1,Wa=0,Wr=32)|2000000|99|198000000|
|uf:pp_cnt_both(K_f=1,Wa=0,Wr=0)|2000000|3|6000000|
|uf:pp_top_insert(K_f=1,Wa=0,Wr=0)|2000000|3|6000000|
|uf:pp_s0_inv(K_f=1,Wa=0,Wr=32)|131072|99|12976128|
|uf:pp_ctz32(K_f=1,Wa=0,Wr=32)|65536|99|6488064|
|uf:phase1_sort_cores(K_f=1)|1|3|3|
|uf:pp_derive_f13_cube(K_f=1,Wa=480,Wr=32)|1|99|99|
|uf:pp_init_s0_lin_and_inv(K_f=1)|1|3|3|
|uf:ctz64_const(K_f=4,Wa=0,Wr=32;3*4*32+3*4=396)|1606|396|635976|
|uf:dispatch_r41_attack_resid(K_f=1,Wa=0,Wr=0;cmp64+add64+dc+wb)|1|229|229|
|wb:dispatch_r41_attack_resid(fix_-96)|1|96|96|
|dc3:startup_coin7_xor32|1|32|32|
|dc3:phase1_sort_cores_sentinel|5120|282|1443840|
|dc3:phase1_sort_extra_cas_dc|23871|12|286452|
|oc_tape_build:clear_loop(640*(1+19)*wb)|640|1920|1228800|
|oc_tape_build:ci_base_and_h_walk(64*128*(add+eq+dc))|8192|220|1802240|
|oc_tape_build:pack_core(7168*(20*(sh+or+add+wb)+ctrl))|7168|3840|27525120|
|sort_extra_M7168_sentinels_and_ctrl|2048|1920|3932160|
|oc_tape_build:clear_loop(640*(1+19)*wb)|640|1920|1228800|
|oc_tape_build:ci_base_and_h_walk(64*128*(add+eq+dc))|8192|220|1802240|
|oc_tape_build:pack_core(7168*(20*(sh+or+add+wb)+ctrl))|7168|3840|27525120|
|**DC-3 Sum (1x)**|—|—|**1259442825620317**|
### DC-4 (`SC-UD`: `v7.12` 16 rows + `M1` uniform `CA+SA` WC, `adv=0`, `diff=0`)
|Loop|Iters|Unit|Total|
|---|---:|---:|---:|
|`pp_search_dk` (`PP_CAP_DK=32`, `3*S1(96)+add32(154)`)|32|442|14144|
|`pp_search_core` (`8*sm1`, `1680` `S1/xor/cmp` scan)|8|258720|2069760|
|`pp_derive_d16_d12_w17` (`8` sheets, `pp_gf_add=32*(125+154+154+3*32+3*63+32+2*32+1+3*96+3)+1=35393`; `32*(125+154+3*95+128+3*35393)+2*64+3*225+3*32=3420771`)|8|3420771|27366168|
|`pp_search_d15_d11_w16` (`M6+M2` `adv=0`: `520+8*520=4680` `pp_build_sheet` at `2282787` + `g_pre_dw15_tbl[2]`/`g_pre_w16_tbl[8]` + `H_K6` col cmp)|4680|2282787|10683443160|
|`pp_search_d15_d11_w16` `M6xM2` `H_K6` col check (`256*256=65536`, `xor+eq+dc=67`)|65536|67|4390912|
|`pp_search_fam0_and_k32_fb32` `M2` `g_pre_w0x_tbl[8]` match (`32*(533+2*35393)+579+320=2283107`)|8|2283107|18264856|
|`pp_hk_apm_ok` (`(544+256)*64` cores `M6+M2`: `S1+MAJ+CH+5*add32=1058`)|51200|1058|54169600|
|`pp_search_fam0_and_k32_fb32` (`32*(256*8+496*1024*8)` `pp_build_sheet`: `32*(533+2*35393)+579=2282787`)|130088960|2282787|296965386731520|
|`pp_search_fam0_and_k32_fb32` `x13_f` (`pp_build_sheet`: `32*(533+2*35393)+579=2282787`)|133143986176|2282787|303939360770752512|
|`pp_search_fam0_and_k32_fb32` `FB32` DFS (`zu_prop=26*154=4004`, cap `PP_CAP_FB32_DFS=65536`)|65536|4004|262406144|
|`pp_sm64` (`2*mul64+3*add64+3*xor64=48890` x `11,631,616` C cap)|11631616|48890|568669706240|
|`pp_accept_int` (`3*mul64(23878)+26266=97900` x `2M`; excl. `2M` `u64` divides in `int64_unsigned_divide`)|2000000|97900|195800000000|
|`pp_search_b5_k20` `urem64` (`%100u/%nf`, `u64` rem `48703` x `2M*2`)|4000000|48703|194812000000|
|`pp_search_b5_k20` `cmp64` (`10M*253`)|10000000|253|2530000000|
|`pp_search_b5_k20` `mux64+add64/sub64` (`sel64=192+314=506` x `10M`)|10000000|506|5060000000|
|`pp_search_b5_k20` `varshift32` (`32*15+9=489`, 5-stage mux barrel)|4000000|489|1956000000|
|`pp_search_b5_k20` `varshift64` (`64*18+11=1163`, 6-stage mux barrel)|128|1163|148864|
|`pp_popcnt32` (`_n_f_gf+8M` x `320`)|2021265920|320|646805094400|
|`pp_search_b5_k20` (`2M*64*2048` `add1+xor1+sel1+wb=38`)|262144000000|38|9961472000000|
|`g_pp_lo_vals[256]`+`g_pp_lo_cnt[256]` (`w=32,ab=8,rd/wr` `rg/wg+DC-13=51006`)|131072|51006|6685458432|
|`g_pp_d13_neg[64]`+`g_pp_d13_pos[64]` (`w=32,ab=6,rd/wr` `rg/wg+DC-13=13758`)|1015808|13758|13975486464|
|`g_pp_s0_inv_rows[32]`(`_Zy`) (`w=32,ab=5,rd/wr` `rg/wg+DC-13=7550`)|532480|7550|4020224000|
|`g_pp_h_k6[6]` (`w=32,ab=3,rd/wr` `rg/wg+DC-13=2894`)|768202752|2894|2223178764288|
|`ts_n[32]+ts_p[32]+bad_v[32]+raw_d13[32]+d10_u[8]+g_pp_gf.r[32]+g_pre_d14_off_hi[8]+_Z6[32]+_Z7[8]+_Z8[8]+_Z9[8]+_Za[32]+_Zb[8]+g_pre_dw5_tbl[8]+h0[32]+dms[8]+pos[PP_CAP_X14_POS]+w16_q2[8]+b_arr[5]+imgs[8]+d_want[4]+_1o[64]+_0I[64]` (`w=32,ab=5/6` `rg/wg+DC-13=13758`)|4000000|13758|55032000000|
|`stk[64]` (`pp_zu_t` `16B`, `ab=6`, `<=2x32B`: `2*(48384+49278)+2*5*256+616=198500`)|4000000|198500|794000000000|
|`g_pp_top[12]` (`pp_sol_t` `56B/448b,align=8,eff@48`, `ab=5`, `base%32=24->[24..79],<=3x32B`: `3*(23808+24638)+3*5*256+616=149794`)|48000000|149794|7190112000000|
|`g_pre_dw15_tbl[2]`(`ab=1,w=32`)+`g_pre_w16_tbl[8]`(`ab=3,w=32`) (`M6+M2` init/rd `rg/wg+DC-13=2894`)|1024|2894|2963456|
|`g_pp_du[192]`+`g_pp_db[192]` (`w=32,ab=8,rd/wr` `rg/wg+DC-13=51006`; covers `<=384` cond. init writes `g_pp_du[nf]=i,g_pp_db[nf]=b` + `<=4M` reads)|4000000|51006|204024000000|
|`g_pp_dp[64]`+`g_pp_nxt[64]` (`w=32,ab=6,rd/wr` `rg/wg+DC-13=13758`)|256000000|13758|3522048000000|
|`cur_u/nu/best_u/tm/tv/su/cm/cv/pm/pv[6]+_xR[6]+cur_pm/cur_pv[6]` (`w=32,ab=3,rd/wr` `rg/wg+DC-13=2894`)|20000000|2894|57880000000|
|`used/uq/zq/all_cd/uvv_all[64]` (`w=32,ab=6,rd/wr` `rg/wg+DC-13=13758`)|10000000|13758|137580000000|
|`cu/cb[192]`+`cs[192]` (`w=32/64,ab=8,rd/wr` `rg/wg+DC-13=99966`)|4000000|99966|399864000000|
|`pp_f_init_inv_s0`+`pp_init_s0_lin_and_inv`+`pp_f_inv_s0[32]` (`ab=5` `rg/wg+DC-13=7550`)|51539607552|7550|389124037017600|
|`pp_f_f12/f11_exact`+`pp_f_gf_count_s0/add` (`n_d10<=8`, 4-way, `16384*244=4000000`)|2013265920|4000000|8053063680000000|
|g_pre_k64_fb_x5(8*(2282787+320+216684)+rsv)|1|20000000|20000000|
|audit:_xy.r[32]_full_aw(3*32*31=2976)|4264770404352|2976|12691956723351552|
|audit:g_pp_gf.r[32]_w32_ab5(r+w+DC13)|4264770404352|7486|31926071246979072|
|audit:_Zz.u2z/z2u[32][4]_w32_ab7(r+w+DC13)|512000000|26174|13401088000000|
|audit:_H/g_pp_nxt[64]_w32_ab6(r+w+DC13)|256000000|13758|3522048000000|
|audit:g_pp_f12_8[8]_w32_ab3(r+w+DC13)|8|2894|23152|
|cf_init:dds[1024]_build(16*64,6*k6+s+wb+ab10_wr)|1024|102514|104974336|
|cf_init:dds_build_xR_ab3_rd(1024*6,672+672)|6144|1344|8257536|
|cf_init:dds_build_Yh_ab4_rd(16,1440+672)|16|2112|33792|
|cf_init:bb_init_di(2*32*1024,ab10_rd+body_1455)|65536|100335|6575554560|
|cf_init:bb_init_outer(64*(ud_sm64+2*S1+s+ctrl))|64|49056|3139584|
|cf_init:sa_di(2*32*800*1024,ab10_rd+body_1455)|52428800|100335|5260443648000|
|cf_init:sa_st(64*800*(2*ud_sm64+3*S1+ops))|51200|97623|4998297600|
|cf_init:ord_shuffle(64*32*(ud_sm64+rem+ab5_rw))|2048|66792|136790016|
|cf_init:greedy_tx(64*32*1024,10*fbs_ab4+S1+s)|2097152|8668|18178113536|
|cf_init:greedy_di(64*32*1024*1024,ab10_rd+1455)|2147483648|100335|215467771822080|
|cf_init:greedy_ord_fbs_ctrl(64*32*32)|2048|128448|263061504|
|f12_8_build(8*8*(pp_f_f12_exact+pp_build_sheet))|64|17395157|1113290048|
|SA_TOP8:_0H_tbl_rd(2M*8*(f12_8_ab3+Yh_ab4))|16000000|3456|55296000000|
|SA_TOP8:_0H_mloop(2M*64*(6*(xR_ab3+xor)+r17_ops))|128000000|21056|2695168000000|
|SA_TOP8:_0H_pp_cnt_both(2M*64*(2*32*64*2*200g))|128000000|1638400|209715200000000|
|M1 uniform CA+SA search WC (PP_CAP_K20_EVAL_TOT)|2000000|150000000|300000000000000|
|**DC-4 Sum**|—|—|**358072886821808888**|
### Table AS-1 (pure 1D `AS-KBW-100` on `_yf`, `0 B .rodata`)
|`t`|`N_thr[t]`|`out(t)`|`ep(t)`|OK|
|---:|---:|---:|---:|---|
|1|7075|40182937729427295993017859805|2844169053655559658511|OK|
|20|7050|32471060791507852145309182422|2298318427200053597841|OK|
|38|7000|25165072113478905342216664747|1781196781084311014050|OK|
|45|6950|22323854294245426029902963815|1580093918705966675908|OK|
|50|6475|20294412994792940806821688295|1436449017007149291522|OK|
|55|5800|18264971695340455583740465773|1292804115308331907135|OK|
|59|5275|16641418655778467405275455957|1177888193949277999626|OK|
|99|0|405888260158585620625516786|28728980358738924533|OK|
|**`AS_DISP_OVH` (`100*2500g`)**|—|—|—|**250000**|
### DC-13
**Additive surcharge:** `addressed_memory_caps` (`1,780,060,734,348,798,234,325,694,342,439,593,378`, `1.656813%`) + `DC-13` (`672,000,694,742,478,032,864,922,550,134,790,848`, `0.625473%`).
|Cat|Op|Base|Surcharge|Cnt|Add|Comb|DC13_Tot|Comb_Tot|
|---|---|---:|---|---:|---:|---:|---:|---:|
|mem_read_w256_ab14|read|12582144|ls|12835571965502082576482607385|23808|12605952|305589297354673581980897916622080|161804604089664908859176077530155520|
|mem_read_w32_ab1|read|96|ls|8939260841140761457994737824|672|768|6007183285246591699772463817728|6865352325996104799739958648832|
|mem_read_w32_ab10|read|98208|ls|7168|672|98880|4816896|708771840|
|mem_read_w32_ab13|read|786336|ls|667397343201323581626956125758|672|787008|448491014631289446853314516509376|525247048278187269329067486620552064|
|mem_read_w32_ab14|read|1572768|ls|0|672|1573440|0|0|
|mem_read_w32_ab3|read|672|ls|660031460882304875483354375059352|672|1344|443541141712908876324814140039884544|887082283425817752649628280079769088|
|mem_read_w32_ab4|read|1440|ls|127710471581911986899869688160|672|2112|85821436903044855196712430443520|269724515980998116332524781393920|
|mem_read_w32_ab6|read|6048|ls|174559152764383343391983206608|672|6720|117303750657665606759412714840576|1173037506576656067594127148405760|
|mem_read_w32_ab7|read|12192|ls|344132305658047394580791296|672|12864|231256909402207849158291750912|4426917979985121683887299231744|
|mem_read_w64_ab6|read|12096|ls|511694261464229987291347550208|576|12672|294735894603396472679816188919808|6484189681274722398955956156235776|
|mem_read_w8_ab6|read|1512|ls|1535273967458346344064769206272|744|2256|1142243831789009679984188289466368|3463578070586029352210119329349632|
|mem_write_w256_ab14|write|12615678|ls|64524807310883886495638569|24576|12640254|1585761664472282394516813471744|815609953710629289812041404356526|
|mem_write_w32_ab10|write|100350|ls|7808|768|101118|5996544|789529344|
|mem_write_w32_ab13|write|802814|ls|505740629747996251085664045422|768|803582|388408803646461120833789986884096|406404066734154323439920084948301604|
|mem_write_w32_ab14|write|1605630|ls|0|768|1606398|0|0|
|mem_write_w32_ab3|write|782|ls|291536466197238000024805604639160|768|1550|223900006039478784019050704362874880|451881522605718900038448687190698000|
|mem_write_w32_ab4|write|1566|ls|85140314387941324599913125440|768|2334|65387761449938937292733280337920|198717493781455051616197234776960|
|mem_write_w32_ab6|write|6270|ls|21508269103627962161299520|768|7038|16518350671586274939878031360|151375197951333597691226021760|
|mem_write_w32_ab7|write|12542|ls|344132305658047394580791296|768|13310|264293610745380399038047715328|4580400988308610821870332149760|
|mem_write_w64_ab6|write|12414|ls|1650633628689167025788944384|768|13182|1267686626833280275805909286912|21758652493380599733949864869888|
|mem_write_w8_ab6|write|1662|ls|1126600458396227985985186204160|768|2430|865229152048303093236623004794880|2737639113902834005944002476108800|
|mem_write_w8_ab7|write|3326|ls|1089796024165648954878888005632|768|4094|836963346559218397346985988325376|4461624922934166821274167495057408|
|**DC-13 Sum (22 rows)**|—|`1780060734348798234325694342439593378`|`ls`|—|—|—|**672000694742478032864922550134790848**|**2452061429091276267190616892574384226**|
### Table B-MEM
|Cat|Counts|Basis|
|---|---|---|
|mem_read_w256_ab14|P1:3072,EP:4490256,P0:11740201|g_c_pay[11648] (PAY=52B, <=3 pw256_t, barrel-shift mux, ab=14)|
|mem_read_w32_ab1|P1:20245,EP:2993504|fixed-addr array (mem_read_w32_ab1)|
|mem_read_w32_ab10|P0:7168|fixed-addr array (mem_read_w32_ab10)|
|mem_read_w32_ab13|P1:31571843,EP:1496752,P0:410094|fixed-addr array (mem_read_w32_ab13)|
|mem_read_w32_ab14||fixed-addr array (mem_read_w32_ab14)|
|mem_read_w32_ab3|P1:31237349837,EP:1377162984|fixed-addr array (mem_read_w32_ab3)|
|mem_read_w32_ab4|EP:44902560|fixed-addr array (mem_read_w32_ab4)|
|mem_read_w32_ab6|P1:1024,EP:61366832|fixed-addr array (mem_read_w32_ab6)|
|mem_read_w32_ab7|P1:16384|fixed-addr array (mem_read_w32_ab7)|
|mem_read_w64_ab6|P1:24361557|fixed-addr array (mem_read_w64_ab6)|
|mem_read_w8_ab6|P1:47151399,EP:191584256|fixed-addr array (mem_read_w8_ab6)|
|mem_write_w256_ab14|P1:3072,P0:11740201|g_c_pay[11648] (PAY=52B, <=3 pw256_t, barrel-shift mux, ab=14)|
|mem_write_w32_ab10|P0:7808|fixed-addr array (mem_write_w32_ab10)|
|mem_write_w32_ab13|P1:24078107,P0:412014|fixed-addr array (mem_write_w32_ab13)|
|mem_write_w32_ab14||fixed-addr array (mem_write_w32_ab14)|
|mem_write_w32_ab3|P1:13733581668,EP:1080806088|fixed-addr array (mem_write_w32_ab3)|
|mem_write_w32_ab4|EP:29935040|fixed-addr array (mem_write_w32_ab4)|
|mem_write_w32_ab6|P1:1024,P0:64|fixed-addr array (mem_write_w32_ab6)|
|mem_write_w32_ab7|P1:16384|fixed-addr array (mem_write_w32_ab7)|
|mem_write_w64_ab6|P1:78586|fixed-addr array (mem_write_w64_ab6)|
|mem_write_w8_ab6|P1:47151399,EP:47896064|fixed-addr array (mem_write_w8_ab6)|
|mem_write_w8_ab7|EP:383168512|fixed-addr array (mem_write_w8_ab7)|
### Table 4.1 Category Caps (`P1` at `t=59`; `EP` at `MAX_EPOCHS`; `P0` 1x)
|Cat|P1|P2|EP|P0|Cap|
|---|---:|---:|---:|---:|---:|
|int16_and|510495|0|0|0|16|
|int16_equal|0|0|0|0|31|
|int16_select|28277|0|0|0|48|
|int16_subtract|1341921|0|0|0|74|
|int16_xor|490234|0|0|0|16|
|int1_and|624153708986350|0|0|155665|1|
|int1_or|166908393281923|0|0|4|1|
|int1_select|135505345928|0|0|4|3|
|int1_xor|779075629551949|0|0|0|1|
|int32_add|491511331107|0|0|35606703|154|
|int32_and|735662301418|0|0|56|32|
|int32_equal|73477764119|0|7604207|82|63|
|int32_not_equal|30753833891|0|0|4|63|
|int32_or|524085199720|0|0|37|32|
|int32_select|815752619423|0|0|78|96|
|int32_subtract|567843874801|0|0|0|154|
|int32_unsigned_compare|561105572550|0|0|5756906|125|
|int32_variable_logical_shift|6462861644|0|0|0|489|
|int32_xor|2943435865164|0|0|155662|32|
|int64_add|0|0|0|4|314|
|int64_and|566940834151|0|0|0|64|
|int64_equal|371443994789|0|0|4|127|
|int64_or|384101834128|0|0|0|64|
|int64_select|181836612112|0|0|0|192|
|int64_subtract|39099367876|0|0|0|314|
|int64_unsigned_compare|0|0|0|4|253|
|int64_unsigned_divide|0|0|0|2000000|48703|
|int8_add|791045735|0|0|0|34|
|int8_and|13757317120|0|0|0|8|
|int8_select|146613040128|0|0|0|24|
|int8_subtract|10386774426|0|0|0|34|
|int8_xor|25279070208|0|0|0|8|
|mem_read_w256_ab14|3072|0|4490256|11740201|12582144|
|mem_read_w32_ab1|20245|0|2993504|0|96|
|mem_read_w32_ab10|0|0|0|7168|98208|
|mem_read_w32_ab13|31571843|0|1496752|410094|786336|
|mem_read_w32_ab14|0|0|0|0|1572768|
|mem_read_w32_ab3|31237349837|0|1377162984|0|672|
|mem_read_w32_ab4|0|0|44902560|0|1440|
|mem_read_w32_ab6|1024|0|61366832|0|6048|
|mem_read_w32_ab7|16384|0|0|0|12192|
|mem_read_w64_ab6|24361557|0|0|0|12096|
|mem_read_w8_ab6|47151399|0|191584256|0|1512|
|mem_write_w256_ab14|3072|0|0|11740201|12615678|
|mem_write_w32_ab10|0|0|0|7808|100350|
|mem_write_w32_ab13|24078107|0|0|412014|802814|
|mem_write_w32_ab14|0|0|0|0|1605630|
|mem_write_w32_ab3|13733581668|0|1080806088|0|782|
|mem_write_w32_ab4|0|0|29935040|0|1566|
|mem_write_w32_ab6|1024|0|0|64|6270|
|mem_write_w32_ab7|16384|0|0|0|12542|
|mem_write_w64_ab6|78586|0|0|0|12414|
|mem_write_w8_ab6|47151399|0|47896064|0|1662|
|mem_write_w8_ab7|0|0|383168512|0|3326|
## 5. Pure 1D `AS-KBW-100` DP, `MC40k` Check & `B8` Panel
- **H4 `M1` (`0x21e70a7cu/0xf015801fu`, `b19==b10`, `r_w14=1.0212x`):** `AU_TOT=2.284255e-26` (`0.99141x` vs `v7.12`), `F_UB=32.070698`, `R2=1.0351x`, **`p_succ_DP=0.391250`**, **`MC40k=0.391311`** (`E[P1]=49.98%`, `E[N]=6587.7`, `bust=0.00e+00`).
- **H8/H11:** `ovf_ub=0.351%`, `tape_tail_64=1.58e-10`, `st1_tail=4.89e-07`, `st2_tail=4.20e-07`, `bi_tail=8.18e-11`, `r_dc_tail=3.47e-07`, `a40_dup3=4.71e-09`, **`l_sum_other=5.259e-06`** (<< `5e-5`).
- **H3/H6/H6p (`holdout_nonce=null`, `f25=0UL`, `B8 SH=61c5da2e`):** median stop `[DKW=7.53286e-05, EB=7.75091e-05, HF=7.53168e-05]`.
- **E2E (conditional exploratory):** **`p_succ_net_stress=0.391245>0.39`** (`out_max=2^95.021<2^96`, `dr_max=2^110.969<2^111`).
## App B. C99 (`r41_v715_m1_oc.c`)
```c
#ifndef R41_MAX_CORES
#define R41_MAX_CORES 7168u
#endif
#ifndef R41_PAY_W256
#define R41_PAY_W256 ((R41_MAX_CORES * 52u) / 32u)
#endif
#ifndef OC_TW_BKT
#define OC_TW_BKT 10u
#endif
#ifndef R41_HI_MODE
#define R41_HI_MODE 1
#endif
#ifndef P1_CAP_EVICT_WIN
#define P1_CAP_EVICT_WIN 256u
#endif
#ifndef P1_CAP_STORE_WIN
#define P1_CAP_STORE_WIN 1024u
#endif
#ifndef R41_K32_MODE
#define R41_K32_MODE 0
#endif
#ifndef R41_KREY_STRIDE
#define R41_KREY_STRIDE 1024u
#endif
#ifndef R41_F14_PASS_HOOK
#define R41_F14_PASS_HOOK(st_p, w14_v, oka, okb) do { (void)(st_p); (void)(w14_v); (void)(oka); (void)(okb); } while (0)
#endif
/* PAY=52B stores wl7..wl15 verbatim: zero replay DFS */
#define _2g _Static_assert
#define _2h g_pre_w0x_tbl
#define _2i g_pre_dw15_tbl
#define _2j g_p1_nf13
#define _2k bitrev32_c
#define _2l set_r14_bits_6_31
#define _2m bw_stream_t
#define _2n u4_ctx_t
#define _2o g_s12_k1_1s_live
#define _2p store_u32_be
#define _2q chosen_fx
#define _2r g_ext_stk_su
#define _2s _pk_init
#define _2t e16_0_k19_base
#define _2u g_ext_reach
#define _2v g_ext_valid
#define _2w ctz64_const
#ifndef R41_D10_4X
#define R41_D10_4X 1
#endif
#ifndef R41_FAM0_4X
#define R41_FAM0_4X 1
#endif
#ifndef R41_USE_D11_OPT
#define R41_USE_D11_OPT 1
#endif
#ifndef R41_D12_4X
#define R41_D12_4X 1
#endif
#ifndef R41_USE_B21_16_PLUG
#define R41_USE_B21_16_PLUG 0
#endif
#include <stdint.h>
#include <stddef.h>
#define _B(x,k) (b1)((x>>_U(k))&1u)
#define _U2(x) x##u
#define _U(x) _U2(x)
#define _LB(F,E,B) _Z0.F##B=(b1)((E>>B##u)&1u)
#define _L6H(F,E,D,S) _Z0.F##D=(b1)((E>>S##u)&1u)
#define _LB6(F,E) _L6H(F,E,26,0);_L6H(F,E,27,1);_L6H(F,E,28,2);_L6H(F,E,29,3);_L6H(F,E,30,4);_L6H(F,E,31,5);
#define _LB20(F,E) _LB(F,E,6);_LB(F,E,7);_LB(F,E,8);_LB(F,E,9);_LB(F,E,10);_LB(F,E,11);_LB(F,E,12);_LB(F,E,13);_LB(F,E,14);_LB(F,E,15);_LB(F,E,16);_LB(F,E,17);_LB(F,E,18);_LB(F,E,19);_LB(F,E,20);_LB(F,E,21);_LB(F,E,22);_LB(F,E,23);_LB(F,E,24);_LB(F,E,25);
#define _LB26(F,E) _LB20(F,E) _LB(F,E,26);_LB(F,E,27);_LB(F,E,28);_LB(F,E,29);_LB(F,E,30);_LB(F,E,31);
#define _P26(F) &_Z0.F##6,&_Z0.F##7,&_Z0.F##8,&_Z0.F##9,&_Z0.F##10,&_Z0.F##11,&_Z0.F##12,&_Z0.F##13,&_Z0.F##14,&_Z0.F##15,&_Z0.F##16,&_Z0.F##17,&_Z0.F##18,&_Z0.F##19,&_Z0.F##20,&_Z0.F##21,&_Z0.F##22,&_Z0.F##23,&_Z0.F##24,&_Z0.F##25,&_Z0.F##26,&_Z0.F##27,&_Z0.F##28,&_Z0.F##29,&_Z0.F##30,&_Z0.F##31
#define _K26(F,b) ((u32)_Z0.F##b<<b##u)
#define _PK26(F) _K26(F,6)|_K26(F,7)|_K26(F,8)|_K26(F,9)|_K26(F,10)|_K26(F,11)|_K26(F,12)|_K26(F,13)|_K26(F,14)|_K26(F,15)|_K26(F,16)|_K26(F,17)|_K26(F,18)|_K26(F,19)|_K26(F,20)|_K26(F,21)|_K26(F,22)|_K26(F,23)|_K26(F,24)|_K26(F,25)|_K26(F,26)|_K26(F,27)|_K26(F,28)|_K26(F,29)|_K26(F,30)|_K26(F,31)
#define _Y26D b1*y6,b1*y7,b1*y8,b1*y9,b1*y10,b1*y11,b1*y12,b1*y13,b1*y14,b1*y15,b1*y16,b1*y17,b1*y18,b1*y19,b1*y20,b1*y21,b1*y22,b1*y23,b1*y24,b1*y25,b1*y26,b1*y27,b1*y28,b1*y29,b1*y30,b1*y31
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef _Bool b1;
static u8 g_c10z_mode=0,g_in_b12=0,g_rp_cur_wi=0,g_rp_cur_mrg=0,g_rp_ready=0;static u64 g_rp_lo=0ULL;
static __attribute__((noinline)) u64 mbfs11_recover_lo(void);
#define _L5(F,E) _Z0.F##26=(b1)((E>>0u)&1u);_Z0.F##27=(b1)((E>>1u)&1u);_Z0.F##28=(b1)((E>>2u)&1u);_Z0.F##29=(b1)((E>>3u)&1u);_Z0.F##30=(b1)((E>>4u)&1u)
#define _D6(p) b1 p##6,p##7,p##8,p##9,p##10,p##11,p##12,p##13,p##14,p##15,p##16,p##17,p##18,p##19,p##20,p##21,p##22,p##23,p##24,p##25,p##26,p##27,p##28,p##29,p##30,p##31
#define _F(i,n) for(u32 i=0;i<(n);i++)
#define U u32
#define Y return
#define V uint32_t
#define _a0 SHA256_K41
#define _a1 static
#define _a2 continue
#define _a3 0xFFFFu
#define _a4 void
#define _a5 P1_FIBER_MASK
#define _a6 R41_V10_RND_K
#define _a7 const
#define _a8 typedef
#define _a9 0x1FFFFFFFu
#define _bC bit_mask_u64_const
#define _bD struct
#define _bE R41_P2_IS_REAL
#define _bF 0xFFFFFFFFu
#define _bG(b) _Q1(a17_0,b)
#define _bH(b) _Q1(e17_0,b)
#define _bI(b) _Q1(bS1,b)
#define _bJ(b) _Q1(bCH,b)
#define _bK(b) _Q1(bMJ,b)
#define _bL(b) _Q1(bS0,b)
#define _bM(b) _Q1(a16_0,b)
#define _bN(b) _Q1(e16_0,b)
#define _bO(b) _Q1(k19_0,b)
#define _bP if(!(p0_ok|p1_ok|p2_ok|p3_ok|p4_ok|p5_ok|p6_ok|p7_ok))break;
#define _bQ if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;
#define _bR U ns=((se1>>1)<<3)|((se2>>1)<<2)|(rmb?(((su>>1)-2u)&3u):2u);
#define _bS U u4_bits=((uw&1)<<26)|(((uw>>1)&1)<<27)|(((uw>>2)&1)<<28)|(((uw>>3)&1)<<29)|(((uw>>4)&1)<<31);
#define _bT U e1_ce=(e1_ce_w&1)?_a3:0u,D0=(~((e1_cb_w&1)?_a3:(e1_ce&(be1_?0x3333u:0xCCCCu))))&_a3;
#define _bU U a2_mx=(a2_mx_w&1)?_a3:0u,C0=(~((a2_mb_w&1)?_a3:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&_a3;
#define _bV rhs_w=rl32(rhs_w,1u);
#define _bW ce2_w=rl32(ce2_w,1u);
#define _bX ce1_w=rl32(ce1_w,1u);
#define _bY U e2_ce=(e2_ce_w&1)?_a3:0u,B0=(e2_cb_w&1)?_a3:(e2_ce&(be2_?0x5555u:0xAAAAu));
#define _bZ U a1_mx=(a1_mx_w&1)?_a3:0u,A0=(a1_mb_w&1)?_a3:(a1_mx&(ba1_?0x00FFu:0xFF00u));
#define _b4 cur=_X7(cur,ce1_w&1,ce2_w&1,rhs_w&1,msk_w&1,ec1&1,ee1&1,ec2&1,ee2&1);
#define _b5 U AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;
#define _b6 U AL8=EL12-T1_12_L,AR8=ER12-T1_12_R;
#define _b7 U ba1_=ca1_w&1,ba2_=ca2_w&1,be1_=ce1_w&1,be2_=ce2_w&1,br_=rhs_w&1;
#define _b8 U T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R;
#define _b9 o->rhs14=(RING_DW5+RING_DW13)-(CE9_Rb-CE9_Lb)+(T1_9_Rb-T1_9_Lb);
#define _ca U s0_=p1^p2,c_ab=p1&p2,k1=g1^g2^c_ab,k2=(g1&g2)|(c_ab&(g1^g2));
#define _cb U ns=(ncw<<2)|(((su>>1)-2u)&3u);
#define _cc b1 _u31=(b1)(g_fp_u27^g_fp_u10^g_cur_u4^g_cur_sg^g_cur_c9);
#define _cd U su=6u+(s&3u)+(c2b^(c2e&(se2&1)))-(c1b^(c1e&(se1&1)))-br;
#define _ce g_p2_n_nh_macro++;
#define _cf b1 el11,er11,al7,ar7,chL,chR,e10L,e10R,mL,mR,t10L,t10R;
#define _cg rhs_w=rr32(rhs_w,1u);
#define _ch ce2_w=rr32(ce2_w,1u);
#define _ci ce1_w=rr32(ce1_w,1u);
#define _cj U AL10=EL14-ctx->T1_14_L,AR10=ER14-ctx->T1_14_R;
#define _ck b1 chL=(b1)(p->chL^mchL),chR=(b1)(p->chR^mchR);
#define _cl w1_push_fast_nosm(out1,ov1,np,&h11,&h12,&oc1);
#define _cm w1_push_fast_nosm(out0,ov0,np,&h01,&h02,&oc0);
#define _co U CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-_a0[9];
#define _cq U CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-_a0[9];
#define _cr U CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,ER5)-_a0[8];
#define _cs U CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,EL5)-_a0[8];
#define _ct e2_ce_w=rl32(e2_ce_w,1u);
#define _cu e2_cb_w=rl32(e2_cb_w,1u);
#define _cv e1_ce_w=rl32(e1_ce_w,1u);
#define _cw e1_cb_w=rl32(e1_cb_w,1u);
#define _cx a2_mx_w=rl32(a2_mx_w,1u);
#define _cy a2_mb_w=rl32(a2_mb_w,1u);
#define _cz a1_mx_w=rl32(a1_mx_w,1u);
#define _cA a1_mb_w=rl32(a1_mb_w,1u);
#define _cB _qbx _qca _qa7 _qck _aO _qco _qbi U B2=AB&AX;
#define _cC _be _bf _bg _bh _bi _bj _bk _bl _bm p->mL=mL;
#define _cD U CE3_R=T1_7_R-S1(ER6)-CH(ER6,ER5,E4)-_a0[7];
#define _cE U CE3_L=T1_7_L-S1(EL6)-CH(EL6,EL5,E4)-_a0[7];
#define _cF _qbs _qbc _aM _qb2 _aN _qcl _qa9 U yq=yj&yn;
#define _cG U E2=T1_6_L-S1(EL5)-CH(EL5,E4,E3)-_a0[6]-w6;
#define _cH nc.c1=(b1)((((b1)!ab1)&wb)|(p->er11&c.c1));
#define _cI nc.c0=(b1)((((b1)!ab0)&wb)|(p->el11&c.c0));
#define _cJ Y((m<<7)|(m>>25))^((m<<18)|(m>>14))^(m<<3);
#define _cK U E1=T1_5_L-S1(E4)-CH(E4,E3,E2)-_a0[5]-w5;
#define _cM b1 nq1,nq0;
#define _cN b1 mL=(b1)(p->mL^xmL),mR=(b1)(p->mR^xmR);
#define _cO U rhs7=(T1_6_R-T1_6_L)-(S1(ER5)-S1(EL5));
#define _cP b1 e2c=p->el12&p->el11,e2e=(b1)!p->el12;
#define _cQ b1 e1c=p->er12&p->er11,e1e=(b1)!p->er12;
#define _cS _qb9 _qbn _qbo _qbp _qbq U wD=wA^(wB^1);
#define _cT ovf_or_sm(ovf,_bC((U)pk6_to_u8(p)),sm);
#define _cU b1 a2m=p->al8&p->al7,a2x=p->al8^p->al7;
#define _cV b1 a1m=p->ar8&p->ar7,a1x=p->ar8^p->ar7;
#define _cW U t2=r41_v10_S0(a)+((a&b)^(a&c)^(b&c));
#define _cX g_win_n_t0++;
#define _cY msk_w=rl32(msk_w,1u);
#define _cZ ca2_w=rl32(ca2_w,1u);
#define _da ca1_w=rl32(ca1_w,1u);
#define _db U dch_u=6u+(cr_t&1)-(cl_t&1)-(k_w&1);
#define _dc U c9=(((w>>29)^(w>>10))^id0^sg^1)&1;
#define _dd _bX _bW _bV _cY ec1=rl32(ec1,1u);
#define _de _dd ee1=rl32(ee1,1u);
#define _df (a16_0&_a9)
#define _dg (e16_0&_a9)
#define _dh (k19_0&_a9)
#define _dj (g_p1_ovf_flag)
#define _dk (p0_ok|p1_ok)
#define _dl (g_cur_d11_id&15u)
#define _dm (&g_p1_krey)
#define _xa pp_gf_solve_zero
#define _xb r41_p2_mask_store
#define _xc pp_build_sheet
#define _xd sha256_round
#define _xe LO11_S1
#define _xf r41_v10_csa3
#define _xg pp_signed_from_mask
#define _xh r41_v10_s1
#define _xi g_p1_ovf_flag
#define _xj pp_popcnt32
#define _xk pp_gf_solve
#define _xl pay_store_u32
#define _xm pp_carry_ok
#define _xo r41_v10_key
#define _xp LO11_S0
#define _xq r41_v10_add3v
#define _xr PP_CAP_K20_EVAL_TOT
#define _xs krey32_step
#define _xt g_p2_n_nh_macro
#define _xu R41_CAP_KEY_HIT
#define _xv T1_11_L
#define _xw T1_11_R
#define _xy g_pp_gf
#define _xz r41_v10_s0
#define _xA SHA256_IV
#define _xB r41_v10_rotr
#define _xC g_pre_m2_en
#define _xD r41_v10_hoist_t
#define _xE g_pp_lo_vals
#define _xF g_pp_top
#define _xG pp_build_joint_w_sheet
#define _xH R41_V3_K2
#define _xI RING_DW16
#define _xJ alg_fam0_off_hi
#define _xK r41_v10_S1
#define _xL best_d15
#define _xM g_rep_s5
#define _xN R41_CE_MRG_P
#define _xO r41_p2_probe_slot_p3
#define _xP R41_OUTERS_PER_BATCH
#define _xQ ds0_add
#define _xR g_pp_h_k6
#define _xS g_rep_wl
#define _xT g_win_n_eval_a40
#define _xU g_p2_n_ovf_probe
#define _xV R41_CAP_NH_MACRO
#define _xW p1_push_f13_surv
#define _xX g_cur_d15_id
#define _xY alg_dw12
#define _xZ g_p1_win_hit
#define _x2 RING_W17_REF
#define _x3 R41_CHUNK_CORES
#define _x4 g_cur_id0
#define _x5 ds1_add
#define _x6 r41_v10_ch
#define _x7 R41_P2_INLINE
#define _x8 pp_sm64
#define _x9 lo_mask
#define _ya g_pre_dw15_xor
#define _yb r41_dw15_by_id
#define _yc R41_V10_K_SORT
#define _yd have_last
#define _ye g_pp_lo_cnt
#define _yf g_ncores
#define _yg R41_V10_LANE
#define _yi R41_CAP_T0_BATCH
#define _yj V41_STEP
#define _yk f14_stream_ctx_t
#define _yl bool_S0_top6
#define _ym bool_S1_top6
#define _yn alg_r14_k
#define _yo g_p1_krey_age
#define _yp LO11_E1
#define _yq r41_p2_wave32_tail_inline
#define _yr CORE_M_E20
#define _ys r41_dw11_by_id
#define _yt alg_fam0_d14
#define _yu r41_v10_r17_40_from_base
#define _yv pay_load_u32
#define _yw w15_hi6_t
#define _yx g_cur_b2
#define _yy g_cur_u4
#define _yz g_cur_m1
#define _yA pk6_to_u8
#define _yB T1_10_L
#define _yC T1_10_R
#define _yD T1_13_L
#define _yE T1_13_R
#define _yF R41_V10_DRAWS_PER_OUTER
#define _yG bitwave_lsb_exists_full
#define _yH cur_dw13_k
#define _yI g_p1_krey_inited
#define _yJ r41_v10_add4v
#define _yK g_win_n_t0
#define _yL g_p2_hit_k
#define _yM verify_phase1_core_r41
#define _yN g_cur_c9
#define _yO krey32_init_val
#define _yP out_cap
#define _yQ T1_12_L
#define _yR T1_12_R
#define _yS g_cur_d14_id
#define _yT g_cur_d11_id
#define _yU pp_hk_apm_ok
#define _yV best_dual_sc
#define _yW g_p2_n_match
#define _yX g_cur_sg
#define _yY fam0_apply_m
#define _yZ g_pre_w15_v24b
#define _y0 g_pre_er11_hi4
#define _y1 best_single_sc
#define _y2 r41_v10_S0
#define _y3 r41_v10_hoist_r4_15
#define _y4 R41_V3_K4
#define _y5 extract_lsbeq_fiber
#define _y6 RING_W16_L
#define _y7 p1_process_eq14_hit
#define _y8 w15_step_1_pk6
#define _y9 SHA256_K41
#define _1D p1_unpack_outer_kz
#define _D best_x13
#define _C g_cur_u5
#define _A g_fp_u12
#define _z g_fp_u13
#define _1C fam0_hoist_eo_base
#define _0E g_pre_w15_v10
#define _0D g_pre_w15_v12
#define _0C g_pre_w15_v13
#define _0B g_p2_nc_exact
#define _0A g_win_dfs_rem
#define _0z g_win_n_f5f16
#define _0y CORE_DE18_XOR
#define _1B pp_extract_fx_uvv
#define _0c g_p1_ctr0
#define _0b g_p1_ctr1
#define _0a pp_gf_add
#define __ g_p2_ctr0
#define _9 sm7_or_eq
#define _1A g_pre_k32_d13_x0
#define _1z g_pre_k32_d13_x1
#define _1y g_pre_k32_d13_x2
#define _1x g_pre_k32_d13_x3
#define _1w g_pre_k32_d13_x4
#define _0x g_pre_w15_v0
#define _0N g_pre_w15_v6
#define _0M g_pre_w15_v8
#define _0L g_pre_f13_b0
#define _0K g_pre_er11_d
#define _0J alg_fam0_dw5
#define _W krey32_t
#define _0I g_pp_d13_pos
#define _1H pp_f_gf_count_s0
#define _V best_w16
#define _0H pp_eval_core
#define _T best_ae0
#define _S best_ae1
#define _0G g_p2_w5_base
#define _0F r41_v10_r4_t
#define _1G solve_cheq2_core
#define _0n CORE_M_A19
#define _0m CORE_M_E19
#define _R g_cur_m0
#define _Q g_cur_m2
#define _P g_fp_u10
#define _1F p1_check_w14_f13
#define _2f confirm_candidate_r41_packed
#define _2e r41_p2_oddeven_sort_B_at_mc
#define _2d r41_p2_oddeven_merge_wave32
#define _2c phase1_collect_routeB_cores
#define _1E g_pre_k32_fb_x0
#define _1R g_pre_k32_fb_x1
#define _1Q g_pre_k32_fb_x2
#define _1P g_pre_k32_fb_x3
#define _1O g_pre_k32_fb_x4
#define _1N g_pre_w17_hi_x0
#define _1M g_pre_w17_hi_x1
#define _1L krey32_draw_128
#define _1K pp_gf_solve_rhs
#define _1J PP_CAP_D13_MASK
#define _1I r41_v10_add_k4v
#define _14 bool_chk_f13_lo11_8pfx_ab2
#define _s best_w0
#define _r cur_eff
#define _13 r41_p2_scan_hits_obliv_p3
#define _o g_cur_k
#define _12 phase1_close_f13_survivor
#define _1c g_pre_k32_fb_0
#define _1b g_pre_d12_mag0
#define _0j g_p1_ctr2
#define _8 pp_sol_t
#define _1a PP_CAP_K20_TOP
#define _09 pp_f_f12_exact
#define _08 pp_f_f11_exact
#define _7 best_d11
#define _6 best_eff
#define _0i g_p2_ctr1
#define _0h g_p2_ctr2
#define _07 scan_ch_s0_all
#define _5 g_fp_u16
#define _11 r41_v10_r39_40_fuse_w39
#define _10 R41_CAP_OVF_PROBE_MACRO
#define _06 g_pre_w17_lo0
#define _05 g_pre_w17_lo1
#define _04 g_pre_w17_lo2
#define _03 g_pre_w17_lo3
#define _02 g_pre_dw5_tbl
#define _0w g_pre_dw16
#define _1n g_p1_blk_ctr0
#define _1m g_p1_blk_ctr1
#define _1l g_p1_blk_ctr2
#define _2a krey32_draw_128_stream
#define _L pp_zu_t
#define _H g_pp_dp
#define _19 pp_init_s0_lin_and_inv
#define _0v pp_zu_prop
#define _18 r41_v10_match_sub64_t3
#define _17 solve_r10_cheq_f10_all
#define _0u CORE_E1_20
#define _0t CORE_E2_20
#define _0s w15_st_two
#define _1k w15_st_to_u64
#define _G T1_14_L
#define _E T1_14_R
#define _16 pp_derive_d16_d12_w17
#define _15 r41_v10_fill_buf64_t3
#define _1j g_pre_d14_s0
#define _1i g_pre_d14_s1
#define _1h g_pre_d14_s2
#define _1g g_pre_uvv_x0
#define _1f g_pre_uvv_x1
#define _1e g_pre_uvv_x2
#define _1d g_pre_d12_b0
#define _1v g_pre_d12_b1
#define _1u g_pre_f15_w0
#define _1t g_rep_d15_id
#define _1s g_rep_d11_id
#define _1r g_cur_s_ctr0
#define _1q g_cur_s_ctr1
#define _1p g_cur_s_ctr2
#define _1o g_pp_d13_neg
#define _0l cand_w16
#define _0k match_qi
#define _0g match_u4
#define _0V best_pop_eff
#define _0U g_p2_w1_base
#define _0T g_p2_w3_base
#define _0S g_p2_w6_base
#define _0R g_rep_d13_id
#define _0Q g_r41_out_m0
#define _0P g_r41_out_m1
#define _0O g_cur_is_u31
#define _0f g_fp_u21
#define _0e g_fp_u27
#define _0d g_fp_u17
#define _1U u4_rebuild_full_eq14
#define _3 cur_ae0
#define _2 cur_ae1
#define _0r g_p2_ctr3
#define _1T r41_v10_w15_from_bi
#define _1S r41_p2_copy_cores_0
#define _0q CG_VAL_U1
#define _0p CG_VAL_U2
#define _0o CG_VAL_U3
#define _1 T1_17_L
#define _0 T1_17_R
#define _Z T1_16_L
#define _Y T1_16_R
#define _X T1_15_L
#define _4 T1_15_R
#define _01 g_pre_d14_0
#define _00 g_cur_s_age
#define _0Z pp_parity32
#define _1Z pp_derive_f13_cube
#define _0Y pp_f_inv_s0
#define _0X pp_f_gf_add
#define _1Y r41_v10_hoist_r0_3
#define _0W g_r41_found
#define _1X phase1_insert_core
#define _1W w15_b1_get_ce0r_hi
#define _1V w15_b1_set_ce0r_hi
#ifndef LN
#define LOCAL_NOINLINE static __attribute__((noinline))
#endif
#ifndef AI
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define A32 __attribute__((aligned(32)))
#define AI ALWAYS_INLINE
#define LN LOCAL_NOINLINE
#endif
_a1 U _K4,g_pre_s0_dk,g_pre_s1_dk;_a1 U _M3,_M4,_L6;_a1 U _J4,_L4,_L5;_a1 U _J0,_K7,g_pre_core_a2_19;_a1 U _J1,_J2,g_pre_core_e2_20;_a1 U _J6,_K8,g_pre_core_e2_19;_a1 U g_pre_core_de18,_J5;_a1 U _M5,_M6,_M7,_M8,_M9,_N0;_a1 U _N1,_N2,_N3,_N4,_N5,_N6;_a1 U _N7,_N8,_N9,_P0,_P1,_P2;_a1 U _M2;_a1 U _01,_1j,_1i,_1h;_a1 U _L2,_1A,_1z,_1y,_1x,_1w;_a1 U _1c,_1E,_1R,_1Q,_1P,_1O;_a1 U g_pre_uvv0,_1g,_1f,_1e;_a1 U _1b,_1d,_1v;_a1 U _L9,_1N,_1M;_a1 U _06,_05,_04,_03;_a1 U g_pre_x14_c1,g_pre_x13_f;_a1 U _Y2,_J3,_K1,_J8;_a1 U _0x,_0N,_0M,_0E,_0D,_0C,_yZ;_a1 U _Z8[8],_02[8],_Zb[8];_a1 U _Z7[8],_Z9[8];_a1 U _Z6[32],_Za[32];_a1 U g_pre_d14_off_hi[8];
#define B31_DK        _K4
#define RING_CA       _M3
#define RING_CE       _M4
#define RING_APM      _L6
#define CORE_XA       _J4
#define CORE_ME4      _L4
#define CORE_VE4      _L5
#define CORE_M_A19    _J0
#define CORE_A1_19    _K7
#define CORE_A2_19    g_pre_core_a2_19
#define CORE_M_E20    _J1
#define CORE_E1_20    _J2
#define CORE_E2_20    g_pre_core_e2_20
#define CORE_M_E19    _J6
#define CORE_E1_19    _K8
#define CORE_E2_19    g_pre_core_e2_19
#define CORE_DE18     g_pre_core_de18
#define CORE_DE18_XOR _J5
#define CG_MASK_U0    _M5
#define CG_VAL_U0     _N1
#define CG_MASK_U1    _M6
#define CG_VAL_U1     _N2
#define CG_MASK_U2    _M7
#define CG_VAL_U2     _N3
#define CG_MASK_U3    _M8
#define CG_VAL_U3     _N4
#define CG_MASK_U4    _M9
#define CG_VAL_U4     _N5
#define CG_MASK_U5    _N0
#define CG_VAL_U5     _N6
_a1 U _0w,_L1,g_pre_dw14,g_pre_dw12,g_pre_dw11,g_pre_dw10,g_pre_dw5;_a1 U _K9,_M0,g_pre_w15_l;_a1 U g_pre_dw13_0,g_pre_dw13_1,g_pre_dw13_2,g_pre_dw13_3;_a1 U g_pre_f14_c1_fx,g_pre_f14_c1_uvv;_a1 U _0L,g_pre_f13_b1,g_pre_f13_b2,g_pre_f13_b3;_a1 U g_pre_f13_g0,g_pre_f13_g1,g_pre_f13_g2,g_pre_f13_g3,g_pre_f13_g4;_a1 U _P3,_P4,_P5,_P6,_P7,_P8,_P9,_R0;_a1 U _1u;_a1 U _2h[8];_a1 u8 _yS=0;
#define RING_DW16 g_pre_dw16
#define RING_DW15 _L1
#define RING_DW14 g_pre_dw14
#define RING_DW10 g_pre_dw10
#define RING_DW5 g_pre_dw5
#define RING_W17_REF _K9
#define RING_W16_L _M0
#if R41_K32_MODE
_a1 U _Yg[16]={0u},_Yh[32]={0u},g_pp_f12_8[16]={0u};_a1 U _2i[2]={0u,0u};_a1 U _ya=0,_0K=0,_y0=0;_a1 u8 _xC=0,_xX=0,_1t=0;_a1 u8 _yT=0,_1s=0;AI U _ys(U id){Y _Yg[id&15u];}AI U r41_w16_by_id(U id){Y _Yh[id&31u];}
#else
_a1 U _Yg[8]={0u},_Yh[16]={0u},g_pp_f12_8[8]={0u};_a1 U _2i[2]={0u,0u};_a1 U _ya=0,_0K=0,_y0=0;_a1 u8 _xC=0,_xX=0,_1t=0;_a1 u8 _yT=0,_1s=0;AI U _ys(U id){Y _Yg[id&7u];}AI U r41_w16_by_id(U id){Y _Yh[id&15u];}
#endif
AI U _yb(U id){Y _2i[id&1];}
#define RING_DW13 g_pre_dw13_0
#define F14_C0_FX g_pre_f14_c1_fx
#define F13_GRAY_G0 g_pre_f13_g0
#define F13_GRAY_G1 g_pre_f13_g1
#define F13_GRAY_G2 g_pre_f13_g2
#define F13_GRAY_G3 g_pre_f13_g3
#define R41_F15_W0 g_pre_f15_w0
AI U mux4_u32(b1 id_b0,b1 id_b1,U v0,U v1,U v2,U v3){U lo=id_b0?v1:v0;U hi=id_b0?v3:v2;Y id_b1?hi:lo;}AI U _xJ(U m){Y((m&1)?_1j:0u)+((m&2u)?_1i:0u)+((m&4u)?_1h:0u);}AI U _yt(U m){Y _01+(_xJ(m)<<21);}AI U _0J(U m){Y 0u-_yt(m);}AI U alg_dw13_k(U k){U r=_L2;r^=(k&1)?_1A:0u;r^=(k&2u)?_1z:0u;r^=(k&4u)?_1y:0u;r^=(k&8u)?_1x:0u;r^=(k&16u)?_1w:0u;Y r;}AI U alg_f13_base_k(U k){U r=_1c;r^=(k&1)?_1E:0u;r^=(k&2u)?_1R:0u;r^=(k&4u)?_1Q:0u;r^=(k&8u)?_1P:0u;r^=(k&16u)?_1O:0u;Y r;}AI U alg_f14_uvv(U m){U r=g_pre_uvv0;r^=(m&1)?_1g:0u;r^=(m&2u)?_1f:0u;r^=(m&4u)?_1e:0u;Y r;}AI U _xY(U i){U mag=_1b+((i&1)?_1d:0u)+((i&2u)?_1v:0u);Y(i&4u)?mag:(0u-mag);}AI U alg_w17(U i){if(i&4u){Y _L9^((i&1)?_1N:0u)^((i&2u)?_1M:0u);}Y mux4_u32((b1)(i&1),(b1)((i>>1)&1),_06,_05,_04,_03);}_a1 U g_r14_0=0;_a1 U g_ce0r_hi_base=0;_a1 U g_ce0r_b21_full=0u,_g_r14_k_cur=0u;_a1 u8 g_cur_b21=0;_a1 U g_pre_k64_fb_x5=0u;_a1 U g_ce0r_full_0=0u,_ce0r_base_b21=0u;AI U _yn(U k){Y g_r14_0+(alg_dw13_k(k)-_L2);}AI U _yH(U k){Y alg_dw13_k(k&31u)^((k&32u)?0xC0000000u:0u);}AI U cur_f13_base_k(U k){Y alg_f13_base_k(k&31u)^((k&32u)?g_pre_k64_fb_x5:0u);}
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS 4096u
#endif
#ifndef P1_OI_PER_BLK
#define P1_OI_PER_BLK 4096u
#endif
#ifndef P1_CAP_EQ14_OUTER
#define P1_CAP_EQ14_OUTER 32768u
#endif
#ifndef P1_CAP_EQ14_BLK
#define P1_CAP_EQ14_BLK 40000000u
#endif
#ifndef P1_CAP_F14_OUTER
#define P1_CAP_F14_OUTER 32768u
#endif
#ifndef P1_CAP_F14_BLK
#define P1_CAP_F14_BLK 60000000u
#endif
#ifndef P1_CAP_DFS_BLK
#define P1_CAP_DFS_BLK 64000000u
#endif
#define P1_CAP_HF14_BLK_127 141909u
#define P1_CAP_LO11_BLK_127 2581u
#define P1_CAP_W14N_BLK_127 745666u
#define P1_CAP_S12_PRE_ALL_127 19957519u
#define P1_CAP_S12_CAR_ALL_127 15958275u
#define P1_CAP_S12_K1_2S_127 5209338u
#define P1_CAP_S12_K2_2S_127 645040u
#define P1_CAP_S12_PK6_127 36123u
#define P1_CAP_S12_MRG_FAST_127 358642u
#define P1_CAP_S12_MRG_U64_127 2581u
#define P1_CAP_S15_BLK_127 1158491u
#define P1_CAP_S_UF_BLK_127 2066707u
#define P1_CAP_NZ12_127 56764u
#define P1_CAP_B5_CHK_127 25802u
#define P1_CAP_B8_CHK_127 72245u
#define P1_CAP_B11_CHK_127 170291u
#define P1_CAP_RP_CALLS_127 20642u
#define P1_CAP_RP_SKIP_127 28382u
#define P1_CAP_DF_SP_127 3865076u
#define P1_CAP_K1_1L_127 3527076u
#define P1_CAP_K1_2L_127 3929580u
#define P1_CAP_NON_Z12_127 3586419u
#ifndef P1_CAP_F13
#define P1_CAP_F13 5120u
#endif
#ifndef P1_CAP_EQ11
#define P1_CAP_EQ11 8u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 6u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 64u
#endif
#ifndef P1_CAP_R10_SOL
#define P1_CAP_R10_SOL 128u
#endif
#ifndef P1_CAP_R6
#define P1_CAP_R6 16u
#endif
#ifndef R41_CAP_W7_ENUM
#define R41_CAP_W7_ENUM 64u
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
#ifndef P1_OUT_CAP_R14
#define P1_OUT_CAP_R14 128u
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
#define P1_S3_ROOT_CAP 64u
#endif
#ifndef P1_W7_DFS_CAP
#define P1_W7_DFS_CAP 16777216u
#define P1_W7_DFS_ITERS 101655296u
#endif
#ifndef R41_FAM0_8X
#define R41_FAM0_8X 1
#endif
#ifndef R41_USE_BATCHER
#define R41_USE_BATCHER 1
#endif
#ifndef R41_USE_QFT_AB
#define R41_USE_QFT_AB 1
#endif
#ifndef R41_FOLD_KM_GE4
#define R41_FOLD_KM_GE4 1
#endif
#ifndef R41_BATCH_B
#define R41_BATCH_B 4096u
#endif
#ifndef R41_CHUNKS_C
#define R41_CHUNKS_C 1u
#endif
#ifndef R41_K_SORT
#define R41_K_SORT 24u
#endif
#ifndef R41_CAP_KEY_HIT
#define R41_CAP_KEY_HIT 21u
#endif
#ifndef R41_P1_W15_EQ14_HOOK
#define R41_P1_W15_EQ14_HOOK(w15_v, sh_v) do { (void)(w15_v); (void)(sh_v); } while (0)
#endif
#ifndef R41_D10_8X
#define R41_D10_8X 1
#endif
#ifndef R41_V10_Z15
#define R41_V10_Z15 16u
#endif
#ifndef R41_V10_K_SORT
#define R41_V10_K_SORT 32u
#endif
#ifndef R41_V10_USE_LOOP
#define R41_V10_USE_LOOP 0u
#endif
#ifndef R41_CE_K_SORT
#define R41_CE_K_SORT 23u
#endif
#ifndef R41_CE_ADJ_M
#define R41_CE_ADJ_M 6u
#endif
#ifndef R41_CE_K_STORE
#define R41_CE_K_STORE 25u
#endif
#ifndef R41_P2_PEEL
#define R41_P2_PEEL 3u
#endif
#ifndef R41_CE_ADJ_EARLY
#define R41_CE_ADJ_EARLY 0u
#endif
#ifndef R41_CE_SORT_COMPACT
#define R41_CE_SORT_COMPACT 1u
#endif
#ifndef R41_KREY_STRIDE
#define R41_KREY_STRIDE 2048u
#endif
#ifndef R41_SEED_PACK_18B
#define R41_SEED_PACK_18B 1
#endif
#ifndef R41_F14_CLOSE_HOOK
#define R41_F14_CLOSE_HOOK(sv_v) do { (void)(sv_v); } while (0)
#endif
/* R41_MAX_CORES set at top (default 7168u) */
#ifndef R41_CORE_BANK
#define R41_CORE_BANK 256u
#endif
#ifndef R41_BL_BITS
#define R41_BL_BITS 512u
#endif
#ifndef R41_BL_MASK
#define R41_BL_MASK 511u
#endif
#ifndef R41_BL_STAGES
#define R41_BL_STAGES 20u
#endif
#ifndef R41_HT_BITS
#define R41_HT_BITS 512u
#endif
#ifndef R41_HT_MASK
#define R41_HT_MASK 511u
#endif
#define R41_CAP_A40 20u
#ifndef R41_K_MACRO
#define R41_K_MACRO 268435456u
#endif
#define R41_CAP_REPLAY_MACRO 1496752u
#define R41_CAP_MATCH_MACRO 763494664u
#define R41_CAP_EVAL_MACRO 764928074u
#define R41_CAP_NH_MACRO 268611626u
#define R41_CAP_OVF_PROBE_MACRO 32u
#define R41_CAP_T0_BATCH 653u
#ifndef R41_CAP_F5_F16
#define R41_CAP_F5_F16 2u
#endif
#ifndef R41_CAP_G1
#define R41_CAP_G1 2u
#endif
_2g(R41_BL_STAGES==20u,"Expected 20-stage Bloom");
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000013ULL
#define P1_G_WIN_LO 0x4c883fb600000000ULL
#endif
#ifndef R41_G_WIN_HI
#define R41_G_WIN_HI 0x00000000957db0a3ULL
#define R41_G_WIN_LO 0x9cd7070ce06b62b7ULL
#endif
_a1 _a7 U _xA[8]={0x6a09e667u,0xbb67ae85u,0x3c6ef372u,0xa54ff53au,0x510e527fu,0x9b05688cu,0x1f83d9abu,0x5be0cd19u};_a1 _a7 U _a0[41]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,0xa2bfe8a1u};AI U rr32(U x,U n){Y(x>>n)|(x<<(32u-n));}AI U rl32(U x,U n){Y(x<<n)|(x>>(32u-n));}AI U S0(U x){Y rr32(x,2u)^rr32(x,13u)^rr32(x,22u);}AI U S1(U x){Y rr32(x,6u)^rr32(x,11u)^rr32(x,25u);}AI U s0(U x){Y rr32(x,7u)^rr32(x,18u)^(x>>3);}AI U s1(U x){Y rr32(x,17u)^rr32(x,19u)^(x>>10);}AI U CH(U x,U y,U z){Y z^(x&(y^z));}AI U MAJ(U x,U y,U z){Y(x&y)^(x&z)^(y&z);}AI U _xQ(U x,U d){Y s0(x+d)-s0(x);}AI U _x5(U x,U d){Y s1(x+d)-s1(x);}AI _a4 _xd(U*a,U*b,U*c,U*d,U*e,U*f,U*g,U*h,U w,U k){U t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;U t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;}_a8 _bD{U w[8];}state8_t;_a8 _bD{U w[16];}blk16_t;LN state8_t compress41_reg(state8_t cv,blk16_t m){U w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3];U w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];U w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11];U w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];U a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3],e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];_xd(&a,&b,&c,&d,&e,&f,&g,&h,w0,_a0[0]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w1,_a0[1]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w2,_a0[2]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w3,_a0[3]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w4,_a0[4]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w5,_a0[5]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w6,_a0[6]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w7,_a0[7]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w8,_a0[8]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w9,_a0[9]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w10,_a0[10]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w11,_a0[11]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w12,_a0[12]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w13,_a0[13]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w14,_a0[14]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w15,_a0[15]);
#define R41_CS(rk, wt, wm2, wm7, wm15, wm16) do { \
wt=s1(wm2)+(wm7)+s0(wm15)+(wm16);\
_xd(&a,&b,&c,&d,&e,&f,&g,&h,wt,_a0[(rk)]);\
}while(0)
U w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40;R41_CS(16,w16,w14,w9,w1,w0);R41_CS(17,w17,w15,w10,w2,w1);R41_CS(18,w18,w16,w11,w3,w2);R41_CS(19,w19,w17,w12,w4,w3);R41_CS(20,w20,w18,w13,w5,w4);R41_CS(21,w21,w19,w14,w6,w5);R41_CS(22,w22,w20,w15,w7,w6);R41_CS(23,w23,w21,w16,w8,w7);R41_CS(24,w24,w22,w17,w9,w8);R41_CS(25,w25,w23,w18,w10,w9);R41_CS(26,w26,w24,w19,w11,w10);R41_CS(27,w27,w25,w20,w12,w11);R41_CS(28,w28,w26,w21,w13,w12);R41_CS(29,w29,w27,w22,w14,w13);R41_CS(30,w30,w28,w23,w15,w14);R41_CS(31,w31,w29,w24,w16,w15);R41_CS(32,w32,w30,w25,w17,w16);R41_CS(33,w33,w31,w26,w18,w17);R41_CS(34,w34,w32,w27,w19,w18);R41_CS(35,w35,w33,w28,w20,w19);R41_CS(36,w36,w34,w29,w21,w20);R41_CS(37,w37,w35,w30,w22,w21);R41_CS(38,w38,w36,w31,w23,w22);R41_CS(39,w39,w37,w32,w24,w23);R41_CS(40,w40,w38,w33,w25,w24);
#undef R41_CS
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;Y out;}AI _a4 _2p(u8*dst,U v){dst[0]=(u8)(v>>24);dst[1]=(u8)(v>>16);dst[2]=(u8)(v>>8);dst[3]=(u8)(v);}_a1 U g_coin0,g_coin1,g_coin2,g_coin3,g_coin4,g_coin5,g_coin6,g_coin7;_a1 U _0c,_0b,_0j;_a1 U g_f13_ctr0,g_f13_ctr1,g_f13_ctr2;_a8 _bD{U a0,a1,a2,b0,b1,b2,c0,c1,c2,c3;U k0,k1,k2,k3,v0,v1,v2,v3;}_W;AI U _2k(U x){x=((x&0x55555555u)<<1)|((x>>1)&0x55555555u);x=((x&0x33333333u)<<2)|((x>>2)&0x33333333u);x=((x&0x0F0F0F0Fu)<<4)|((x>>4)&0x0F0F0F0Fu);x=((x&0x00FF00FFu)<<8)|((x>>8)&0x00FF00FFu);Y(x<<16)|(x>>16);}AI U _xs(_W*s){U a65=(s->a2>>30)|(s->a1<<2),a92=(s->a2>>3)|(s->a1<<29);U a90=(s->a2>>5)|(s->a1<<27),a91=(s->a2>>4)|(s->a1<<28),a68=(s->a2>>27)|(s->a1<<5);U b68=(s->b2>>27)|(s->b1<<5),b83=(s->b2>>12)|(s->b1<<20);U b81=(s->b2>>14)|(s->b1<<18),b82=(s->b2>>13)|(s->b1<<19),b77=(s->b2>>18)|(s->b1<<14);U c65=(s->c2>>30)|(s->c1<<2),c110=(s->c3>>17)|(s->c2<<15);U c108=(s->c3>>19)|(s->c2<<13),c109=(s->c3>>18)|(s->c2<<14),c86=(s->c2>>9)|(s->c1<<23);U kw=s->k0,vw=s->v0;U t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;U z=t1^t2^t3;U n1=t1^(a90&a91)^b77^vw;U n2=t2^(b81&b82)^c86;U n3=t3^(c108&c109)^a68;s->a2=s->a1;s->a1=s->a0;s->a0=n3;s->b2=s->b1;s->b1=s->b0;s->b0=n1;s->c3=s->c2;s->c2=s->c1;s->c1=s->c0;s->c0=n2;U tk=s->k0;s->k0=s->k1;s->k1=s->k2;s->k2=s->k3;s->k3=tk;U tv=s->v0;s->v0=s->v1;s->v1=s->v2;s->v2=s->v3;s->v3=tv;Y z;}LN _W _yO(U kw0,U kw1,U kw2,U kw3,U vw0,U vw1,U vw2,U vw3){_W s;U rk0=_2k(kw0),rk1=_2k(kw1),rk2=_2k(kw2);U rv0=_2k(vw0),rv1=_2k(vw1),rv2=_2k(vw2),rv3=_2k(vw3);s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;s.c0=(rv2<<20)|(rv3>>12);s.c1=(rv3<<20)|0x000FFFFFu;s.c2=_bF;s.c3=0xFFFC0000u;s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;_F(r,36)(_a4)_xs(&s);Y s;}_a1 U g_kz0,g_kz1,g_kz2,g_kz3;_a1 _W g_p1_krey;_a1 U _yo;_a1 b1 _yI;_a1 U _1r=0,_1q=0,_1p=0,_00=0;_a1 U _1n=0,_1m=0,_1l=0;LN _a4 _1L(U vw0,U vw1,U vw2,U vw3){_W s=_yO(g_coin0,g_coin1,g_coin2,g_coin3,vw0,vw1,vw2,vw3);g_kz0=_xs(&s);g_kz1=_xs(&s);g_kz2=_xs(&s);g_kz3=_xs(&s);}LN _a4 _2a(_a4){if(!_yI||_yo>=R41_KREY_STRIDE){_1n=_0c;_1m=_0b;_1l=_0j;g_p1_krey=_yO(g_coin0,g_coin1,g_coin2,g_coin3,g_coin4^_0c,g_coin5^_0b,g_coin6^_0j,g_coin7);_0c++;if(_0c==0){_0b++;if(_0b==0)_0j++;}_yo=0;_yI=1;}_1r=_1n;_1q=_1m;_1p=_1l;_00=_yo;g_kz0=_xs _dm;g_kz1=_xs _dm;g_kz2=_xs _dm;g_kz3=_xs _dm;_yo++;}AI _a4 _1D(U kz0,U kz1,U kz2,U kz3,U*o_u0,U*o_u1,U*o_u2,U*o_u3,U*o_u4b,U*o_u5){U kz[4]={kz0,kz1,kz2,kz3};U fm[6]={_N7,_N8,_N9,_P0,_P1,_P2};U out[6]={0u,0u,0u,0u,0u,0u};U src=0;_F(i,6){U m=fm[i];for(U _it=0;_it<32&&m;_it++){U lsb=m&(0u-m);if(src<123&&((kz[src>>5]>>(src&31u))&1))out[i]|=lsb;src++;m^=lsb;}}*o_u0=out[0];*o_u1=out[1];*o_u2=out[2];*o_u3=out[3];*o_u4b=out[4];*o_u5=out[5];}
#define _aa u32 a16_0,u32 e16_0,u32 k19_0,u32 bS1,u32 bS0,u32 bCH,u32 bMJ,
#define _ab u32 f15,u32 exf,u32 axb,u32 e17_0,u32 a17_0,
#define _ac u32*oa16,u32*oe16,u32*ok19,u32*oe17,u32*oa17){
#define _ad R41_RTICK(11);if(g_p1_ovf_flag){_Zh=1;return;}
#define _ae u32 _xn,_mj=r41_v10_maj_x(a,b,xab,&_xn);xab=_xn;
#define _af u32 _na=r41_v10_add3v(_t1,r41_v10_S0(a),_mj);
#define _ag h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_na;}
#define _ah u32 vY=vW|vX;u32 vZ=vO^vT;u32 wa=vV^vZ;u32 wc=vO&vT;
#define _ai u32 ye=y4^yd;u32 yf=xV&y2;u32 yg=y4&yd;u32 yh=yf|yg;
#define _aj u32 yy=yw|yx;u32 yz=yr^yt;u32 yA=yv^yz;u32 yB=yr&yt;
#define _ak u32 yK=yF^yJ;u32 yL=yy&yD;u32 yM=yF&yJ;u32 yN=yL|yM;
#define _al u32 z9=z4^z8;u32 za=yW&z2;u32 zc=z4&z8;u32 zd=za|zc;
#define _am u32 zF=zt^zz;u32 zG=zB^zF;u32 zH=zt&zz;u32 zI=zB&zF;
#define _an u32 AG=Aw^Ay;u32 AH=(Az^1u)^AG;u32 AJ=Aw&Ay;u32 AK=(Az^1u)&AG;
#define _ao u32 AT=AF&AQ;u32 AU=AS|AT;u32 AV=AL^AN;u32 AW=(AO^1u)^AV;
#define _ap u32 AX=AL&AN;u32 AY=(AO^1u)&AV;u32 AZ=AX|AY;u32 B2=AR^AW;
#define _aq u32 g469=AU&B4;u32 B7=B6|g469;u32 B8=AZ^B3;u32 B9=B5^B8;
#define _ar u32 BC=Bx^BB;u32 g502=Bq&Bv;u32 g503=Bx&BB;u32 BD=g502|g503;
#define _as u32 g537=BW&D8;u32 g538=Da|g537;u32 Db=BY^D4;u32 Dc=D9^Db;
#define _at u32 Dp=Dn|Do;u32 g554=D7^g538;u32 Dq=Df^g554;u32 g556=D7&g538;
#define _au u32 g557=Df&g554;u32 Dr=g556|g557;u32 Ds=Dh^Dm;u32 Dt=Dq^Ds;
#define _av u32 g569=Dw^DB;u32 g570=Dy^DA;u32 DC=g569^g570;
#define _aw b1 t1=A0^B0,s1=t1^nC0,t2=s1^nD0,p00=t2^r_q;
#define _ax for(u32 i=0u;i<n_all;i++){
#define _ay for(u32 i=0u;i<ps->cnt;i++){
#define _az b1 r_q=pk.q0^p->nr,q0_nr=pk.q0&p->nr;
#define _aA b1 s_a1=pk.ca1^p->ba1,s_a2=pk.ca2^p->ba2,s_e1=pk.ce1^p->be1,s_e2=pk.ce2^p->be2;
#define _aB b1 A0=a1m^(a1x&s_a1),B0=e2c^(e2e&s_e2),nC0=(b1)!(a2m^(a2x&s_a2)),nD0=(b1)!(e1c^(e1e&s_e1));
#define _aC b1 A0=(b1)(p->a1m^(p->a1x&(pk.ca1^p->ba1)));
#define _aD b1 B0=(b1)(p->e2c^(p->e2e&(pk.ce2^p->be2)));
#define _aE b1 nC0=(b1)!(p->a2m^(p->a2x&(pk.ca2^p->ba2)));
#define _aF b1 nD0=(b1)!(p->e1c^(p->e1e&(pk.ce1^p->be1)));
#define _aG else if(cnt==1u){u32 zb=1u<<unk;zm|=zb;if(acc)zv|=zb;if(zl<64u)zq[zl++]=unk;}
#define _aH for(int b=31;b>=0;b--){u32 bit=1u<<(u32)b;if(avail&bit){hi=bit;break;}}
#define _aI u32 u4=(((w>>31u)^(w>>27u)^(w>>10u))^sg^c9^1u)&1u;
#define _aJ if(!pp_build_sheet(0u,_Z8[0],chosen_x14,0u-_Z6[0]))return 0u;
#define _aK u32 dx=((m&1u)?_J3:0u)^((m&2u)?xh0:0u)^((m&4u)?_Y2:0u);
#define _aL u64 ev=0ULL;(void)pp_eval_core(su,pk->ae0,pk->ae1,&tg1,&tg0,&ev,&tnz);
#define _aM u32 xR=xP|xQ;u32 xS=xK^xM;u32 xT=xO^xS;u32 xU=xK&xM;
#define _aN u32 y5=xY^y4;u32 ya=xR&xW;u32 yc=xY&y4;u32 yd=ya|yc;
#define _aO u32 AL=Aw&AH;u32 AM=AK|AL;u32 AN=Ay^AD;u32 AO=AJ^AN;
#define _aP u32 B3=AZ|B2;u32 B4=AG^AM;u32 B5=AR^B4;u32 B6=AG&AM;
#define _aQ u32 g469=AR&B4;u32 B7=B6|g469;u32 B8=AT^AY;u32 B9=B5^B8;
#define _aR u32 Bi=Bc^Bh;u32 Bj=Be^Bg;u32 Bk=Bi^Bj;
#define _aS uint32_t lim=(q+R41_P2_CNT_CAP<n)?(q+R41_P2_CNT_CAP):n;
#define _aT r41_v10_eval_8lanes_loop(ho,w15_lo,a16_0,e16_0,k19_0,out8);
#define _aU r41_v10_eval_8lanes_t3_opt(ho,w15_lo,a16_0,e16_0,k19_0,out8);
#define _aV const pre15_t*p,const pk_set_t*ps,pk_set_t*out,u64 ov[1],b1 has_u0,b1 has_u1){
#define _aW b1 a1m=p->ar8&p->ar7,a1x=p->ar8^p->ar7,a2m=p->al8&p->al7,a2x=p->al8^p->al7;
#define _aX b1 e1c=p->er12&p->er11,e1e=(b1)!p->er12,e2c=p->el12&p->el11,e2e=(b1)!p->el12;
#define _aY if(has_u0&p00){pk6_t np;b1 nq1,nq0;w1_next_q(pk.q1,q0_nr,A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1&p->ba1;np.ca2=pk.ca2&p->ba2;np.ce1=pk.ce1&p->be1;np.ce2=pk.ce2&p->be2;w1_push_fast_nosm(out,ov,np,&h1,&h2,&oc);}
#define _aZ if(has_u1&(p00^du)){b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1,nq1,nq0;pk6_t np;w1_next_q(pk.q1,q0_nr,A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1|p->ba1;np.ca2=pk.ca2|p->ba2;np.ce1=pk.ce1|p->be1;np.ce2=pk.ce2|p->be2;w1_push_fast_nosm(out,ov,np,&h1,&h2,&oc);}
#define _ba w1_next_q(pk.q1,q0_nr,A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);
#define _bb w1_next_q(pk.q1,q0_nr,A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);
#define _bc b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 cchL,b1 mchL,b1 cchR,b1 mchR,
#define _bd b1 ce0l,b1 ce0r,b1 cmL,b1 xmL,b1 cmR,b1 xmR,b1 ct0l,b1 ct0r,
#define _be b1 al7=(b1)((el11^t11l)^c.c2),ar7=(b1)((er11^t11r)^c.c3);
#define _bf b1 chL=(b1)(cchL^(mchL&el11)),chR=(b1)(cchR^(mchR&er11));
#define _bg b1 e10L=(b1)((ce0l^chL)^c.c4),e10R=(b1)((ce0r^chR)^c.c5);
#define _bh b1 mL=(b1)(cmL^(xmL&al7)),mR=(b1)(cmR^(xmR&ar7));
#define _bi b1 t10L=(b1)((ct0l^mL)^c.c6),t10R=(b1)((ct0r^mR)^c.c7);
#define _bj b1 da1=(b1)((e10R^t10R)^c.c8),ba1=(b1)(da1^c.c10);
#define _bk b1 da2=(b1)((e10L^t10L)^c.c9),ba2=(b1)(da2^c.c11);
#define _bl p->el11=el11;p->er11=er11;p->al7=al7;p->ar7=ar7;
#define _bm p->chL=chL;p->chR=chR;p->e10L=e10L;p->e10R=e10R;
#define _bn p->be1=(b1)(e10R^c.c12);p->be2=(b1)(e10L^c.c13);
#define _bo b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 mchL,b1 mchR,b1 xmL,b1 xmR,
#define _bp b1 A1=(b1)(p->a1m^(p->a1x&(b1)!(pk.ca1^p->ba1)));
#define _bq b1 B1=(b1)(p->e2c^(p->e2e&(b1)!(pk.ce2^p->be2)));
#define _br b1 nC1=(b1)!(p->a2m^(p->a2x&(b1)!(pk.ca2^p->ba2)));
#define _bs b1 nD1=(b1)!(p->e1c^(p->e1e&(b1)!(pk.ce1^p->be1)));
#define _bt np0->ca1=(b1)(pk.ca1&p->ba1);np0->ca2=(b1)(pk.ca2&p->ba2);
#define _bu np0->ce1=(b1)(pk.ce1&p->be1);np0->ce2=(b1)(pk.ce2&p->be2);
#define _bv np1->ca1=(b1)(pk.ca1|p->ba1);np1->ca2=(b1)(pk.ca2|p->ba2);
#define _bw np1->ce1=(b1)(pk.ce1|p->be1);np1->ce2=(b1)(pk.ce2|p->be2);
#define _bx R41_RTICK(6);S12_INC(g_s12_k2_2s);
#define _by R41_RTICK(7);S12_INC(g_s12_pk6);
#define _bz pr.ba1=p->ba1;pr.ba2=p->ba2;pr.be1=p->be1;pr.be2=p->be2;
#define _bA pr.ar8=ar8;pr.ar7=p->ar7;pr.al8=al8;pr.al7=p->al7;
#define _bB pr.er12=er12;pr.er11=p->er11;pr.el12=el12;pr.el11=p->el11;
#define PP_CAP_DK              32u
#define PP_CAP_CORE_SCAN     1680u
#define PP_CAP_W17              8u
#define PP_CAP_D15              8u
#define PP_CAP_D11            512u
#define PP_CAP_FAM0_MASK      256u
#define PP_CAP_FAM0_COSET      32u
#define PP_CAP_X14_POS         32u
#define PP_CAP_D13_MASK      1024u
#define PP_CAP_X13_SCAN       512u
#define PP_CAP_FB32_DFS     65536u
#define PP_CAP_K20_RESTARTS    32u
#define PP_CAP_K20_STEPS     4000u
#define PP_CAP_K20_TOP         12u
#define PP_CAP_K20_GNC         32u
#define PP_CAP_K20_POP        256u
#define PP_CAP_K20_EVAL_TOT 2000000u
#define PP_U4_OUTER_BITS    0xbc000000u
_a8 _bD{U r[32],pv,rhs;}pp_gf_t;_a8 _bD{U row[32],u2z[32][4],nu2z[32],z2u[32][4],nz2u[32];}pp_lin_t;_a8 _bD{U zv,zm,uv,um;}_L;_a8 _bD{U u[6],ae0,ae1,g1,g0,nz;u64 eff;}_8;_a1 pp_gf_t _xy;
#define DF_USE_BSS 1
#define DF_NB 32u
#define DF_BK 4u
#define OC_EXT_TAPE 1
#ifndef R41_U_TAPE_WORDS
#define R41_U_TAPE_WORDS (64u * OC_TW_BKT)
#endif
#define R41_U_REM_B 10u
#define R41_U_TOP_B 9u
_a8 _bD{U v;}w_u32_t;
_a8 _bD{b1 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13;}c14_t;
_a8 _bD{b1 q1,q0,ca1,ca2,ce1,ce2;}pk6_t;
_a8 _bD{b1 k1,k2,km;pk6_t pa,pb;u64 m;}_Z5;
typedef struct{U key;c14_t c;_Z5 st;U w;u8 wi,mrg;}mbf_e_t;
typedef struct{U key;c14_t c;_Z5 st;U w;u8 wi[4];u8 m45;u8 mrg45;}mbf45_t;
typedef struct{U key;c14_t c;_Z5 st;u64 gm64,dup64;u8 wi[4][16];}df45_t;
typedef struct{pp_lin_t zz;U xE[256];U ye[256];U o1[64];U i0[64];U du[192];U db[192];_8 xF[_1a];U dp[64];U nxt[64];U ca_dds[2048];U ca_ba[96][8];U ca_be[96][8];u8 ca_eq[96];}r41_v710_p0_u_t;
typedef struct{w_u32_t y9[2u*P1_OUT_CAP_HOST];df45_t dfb45[32][4];mbf45_t b5m[2][32];mbf45_t b8m[8][24];mbf45_t b8om[8][24];}r41_v710_p1_u_t;
typedef struct{U ic[R41_U_TAPE_WORDS];U k[R41_U_REM_B][R41_U_TAPE_WORDS];U a[R41_U_TOP_B][R41_U_TAPE_WORDS];}r41_v710_p2_u_t;
static union{r41_v710_p0_u_t p0;r41_v710_p1_u_t p1;r41_v710_p2_u_t p2;}g_p1p2_u A32;
#define _Zz (g_p1p2_u.p0.zz)
#define g_pp_lo_vals (g_p1p2_u.p0.xE)
#define g_pp_lo_cnt (g_p1p2_u.p0.ye)
#define g_pp_d13_neg (g_p1p2_u.p0.o1)
#define g_pp_d13_pos (g_p1p2_u.p0.i0)
#define g_pp_du (g_p1p2_u.p0.du)
#define g_pp_db (g_p1p2_u.p0.db)
#define g_pp_top (g_p1p2_u.p0.xF)
#define g_pp_dp (g_p1p2_u.p0.dp)
#define g_pp_nxt (g_p1p2_u.p0.nxt)
#define _Y9 (g_p1p2_u.p1.y9)
#define g_dfb45 (g_p1p2_u.p1.dfb45)
#define g_b5m (g_p1p2_u.p1.b5m)
#define g_b8m (g_p1p2_u.p1.b8m)
#define g_b8om (g_p1p2_u.p1.b8om)
#define g_oc_tape_ic (g_p1p2_u.p2.ic)
#define g_oc_tape_k (g_p1p2_u.p2.k)
#define g_oc_tape_a (g_p1p2_u.p2.a)
_a1 U _Zx=0;_a1 U _L7=0;_a1 U _Zy[32];_a1 U _xR[6];LN U _0Z(U x){x^=x>>16;x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1;Y x&1;}LN U _xj(U x){x=x-((x>>1)&0x55555555u);x=(x&0x33333333u)+((x>>2)&0x33333333u);x=(x+(x>>4))&0x0F0F0F0Fu;x=x+(x>>8);x=x+(x>>16);Y x&63u;}LN U pp_ctz32(U x){U n=0;if(x==0)Y 32u;if((x&0x0000FFFFu)==0){n+=16;x>>=16;}if((x&0x000000FFu)==0){n+=8;x>>=8;}if((x&0x0000000Fu)==0){n+=4;x>>=4;}if((x&0x00000003u)==0){n+=2;x>>=2;}if((x&0x00000001u)==0){n+=1;}Y n;}LN u64 _x8(u64*s){u64 z=(*s+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;Y z^(z>>31);}LN U pp_s0T(U m){_cJ}LN U pp_s1T(U m){Y((m<<17)|(m>>15))^((m<<19)|(m>>13))^(m<<10);}LN U _xm(U d,U x){U c=d^x;Y(((c&1)==0)&&((((c>>1)^d)&((~x)&0x7FFFFFFFu))==0))?1u:0u;}LN U _xg(U x,U m){U v=0,sh=m,bm=1;for(U b=0;b<32;b++,bm<<=1){if(x&bm){if(sh&1)v+=bm;else v-=bm;sh>>=1;}}Y v;}LN _a4 pp_gf_init(_a4){_F(i,32)_xy.r[i]=0;_xy.pv=0;_xy.rhs=0;}LN U _0a(U m,U v){U vm=v&1,bm=1u<<31;for(U st=0;st<32;st++,bm>>=1){U i=31u-st;if(m&bm){if(_xy.pv&bm){m^=_xy.r[i];vm^=(_xy.rhs&bm)?1u:0u;}else{_xy.r[i]=m;_xy.pv|=bm;if(vm)_xy.rhs|=bm;Y 1u;}}}Y(vm==0)?1u:0u;}LN U _1K(U fb,U rhs){U x=fb&(~_xy.pv),bm=1,rr=rhs;for(U i=0;i<32;i++,bm<<=1,rr>>=1){if(_xy.pv&bm){if((rr&1)^_0Z(_xy.r[i]&x))x|=bm;}}Y x;}LN U _xk(U fb){Y _1K(fb,_xy.rhs);}LN U _xa(U fb){Y _1K(fb,0u);}LN U _xc(U is_s1,U d,U x,U tgt){U y=is_s1?s1(x):s0(x);if(!_xm(d,x)||!_xm(tgt,y))Y 0u;pp_gf_init();U cx=(d^x)>>1,cy=(tgt^y)>>1,bm=1;for(U b=0;b<31;b++,bm<<=1,cx>>=1,cy>>=1){if(x&bm){if(!_0a(bm,cx&1))Y 0u;}if(y&bm){if(!_0a(is_s1?pp_s1T(bm):pp_s0T(bm),cy&1))Y 0u;}}Y 1u;}LN U _xG(U d,U x,U t0,U t1){U y0=s0(x),y1=s1(x);if(!_xm(d,x)||!_xm(t0,y0)||!_xm(t1,y1))Y 0u;pp_gf_init();U cx=(d^x)>>1,cy0=(t0^y0)>>1,cy1=(t1^y1)>>1,bm=1;for(U b=0;b<31;b++,bm<<=1,cx>>=1,cy0>>=1,cy1>>=1){if(x&bm){if(!_0a(bm,cx&1))Y 0u;}if(y0&bm){if(!_0a(pp_s0T(bm),cy0&1))Y 0u;}if(y1&bm){if(!_0a(pp_s1T(bm),cy1&1))Y 0u;}}Y 1u;}LN _a4 _1B(U*out_fx,U*out_uvv){U fm=~_xy.pv,rem=32u-_xj(_xy.pv),sz=1;if(rem>13){*out_fx=0;*out_uvv=0;Y;}_F(k,rem)sz<<=1;U a=_bF,o=0;_F(idx,sz){U fb=0,f=fm,m=idx;for(U st=0;st<32&&f;st++){U lsb=f&(0u-f);if(m&1)fb|=lsb;m>>=1;f^=lsb;}U w=_xk(fb);a&=w;o|=w;}U fx=~(a^o);*out_fx=fx;*out_uvv=(~a)&fx;}LN _a4 _19(_a4){U mat[32];_F(i,32){_Zz.nu2z[i]=0;_Zz.nz2u[i]=0;_Zz.row[i]=0;mat[i]=0;_Zy[i]=1u<<i;}_F(r,32){_F(c,32){if((s0(1u<<c)>>r)&1){_Zz.row[r]|=1u<<c;mat[r]|=1u<<c;_Zz.u2z[r][_Zz.nu2z[r]++]=c;_Zz.z2u[c][_Zz.nz2u[c]++]=r;}}}_F(col,32){U piv=col;for(U _it=0;_it<32&&piv<32&&((mat[piv]>>col)&1)==0;_it++)piv++;if(piv<32&&piv!=col){U t=mat[col];mat[col]=mat[piv];mat[piv]=t;t=_Zy[col];_Zy[col]=_Zy[piv];_Zy[piv]=t;}_F(r,32){if(r!=col&&((mat[r]>>col)&1)){mat[r]^=mat[col];_Zy[r]^=_Zy[col];}}}}LN U pp_s0_inv(U y){U x=0;_F(r,32)if(_0Z(_Zy[r]&y))x|=1u<<r;Y x;}LN U _0v(U dd,U dt,_L*st,U*zq,U zl,U*uq,U ul){U zv=st->zv,zm=st->zm,uv=st->uv,um=st->um;for(U _io=0;_io<64&&(zl>0||ul>0);_io++){for(U _iz=0;_iz<64&&zl>0;_iz++){U i=zq[--zl],vi=(zv>>i)&1;if(i<31&&!vi){U j=i+1u,b=1u<<j,req=(dd>>j)&1;if(zm&b){if(((zv>>j)&1)!=req)Y 0u;}else{zm|=b;if(req)zv|=b;if(zl<64)zq[zl++]=j;}}if(i>0&&vi!=((dd>>i)&1)){U j=i-1u,b=1u<<j;if(zm&b){if((zv&b)==0)Y 0u;}else{zm|=b;zv|=b;if(zl<64)zq[zl++]=j;}}for(U qi=0;qi<_Zz.nz2u[i];qi++){U ui=_Zz.z2u[i][qi],ub=1u<<ui,acc=0,cnt=0,unk=0;for(U qj=0;qj<_Zz.nu2z[ui];qj++){U zj=_Zz.u2z[ui][qj],zb=1u<<zj;if(zm&zb)acc^=(zv>>zj)&1;else{unk=zj;cnt++;}}if(um&ub){acc^=(uv>>ui)&1;if(cnt==0){if(acc)Y 0u;}_aG}else if(cnt==0){um|=ub;if(acc)uv|=ub;if(ul<64)uq[ul++]=ui;}}}for(U _iu=0;_iu<64&&ul>0;_iu++){U i=uq[--ul],vi=(uv>>i)&1;if(i<31&&!vi){U j=i+1u,b=1u<<j,req=(dt>>j)&1;if(um&b){if(((uv>>j)&1)!=req)Y 0u;}else{um|=b;if(req)uv|=b;if(ul<64)uq[ul++]=j;}}if(i>0&&vi!=((dt>>i)&1)){U j=i-1u,b=1u<<j;if(um&b){if((uv&b)==0)Y 0u;}else{um|=b;uv|=b;if(ul<64)uq[ul++]=j;}}U acc=vi,cnt=0,unk=0;for(U qj=0;qj<_Zz.nu2z[i];qj++){U zj=_Zz.u2z[i][qj],zb=1u<<zj;if(zm&zb)acc^=(zv>>zj)&1;else{unk=zj;cnt++;}}if(cnt==0){if(acc)Y 0u;}_aG}}st->zv=zv;st->zm=zm;st->uv=uv;st->um=um;Y 1u;}LN U _1Z(U d13,U dw12,U x_f13,U*out_base,U*g0,U*g1,U*g2,U*g3,U*g4){U imgs[8];imgs[0]=_P3;imgs[1]=_P4;imgs[2]=_P5;imgs[3]=_P6;imgs[4]=_P7;imgs[5]=_P8;imgs[6]=_P9;imgs[7]=_R0;U first=1,base=0,n_found=0,nb=0,b_arr[5]={0u,0u,0u,0u,0u};U gb_pv=0,gb_r[32];_F(i,32)gb_r[i]=0;_F(ti,8){U tgt=0u-imgs[ti]-dw12;if(!_xc(0u,d13,x_f13,tgt))_a2;U fm=~_xy.pv;if((32u-_xj(_xy.pv))!=4)_a2;_F(idx,16){U fb=0,f=fm,m=idx;for(U st=0;st<32&&f;st++){U lsb=f&(0u-f);if(m&1)fb|=lsb;m>>=1;f^=lsb;}U w=_xk(fb);if(first){base=w;first=0;}else{U d=w^base,orig=d,bm=1u<<31;for(U st=0;st<32;st++,bm>>=1){U k=31u-st;if(d&bm){if(gb_pv&bm)d^=gb_r[k];else{gb_r[k]=d;gb_pv|=bm;if(nb<5)b_arr[nb++]=orig;break;}}}}n_found++;}}if(n_found!=32||nb!=5)Y 0u;*out_base=base;*g0=b_arr[0];*g1=b_arr[1];*g2=b_arr[2];*g3=b_arr[3];*g4=b_arr[4];Y 1u;}LN _a4 pp_cnt_both(U caL,U ceL,U val_a,U c_xa,U c_me,U c_ve,U*og1,U*og0){U g1=0,g0=0;_F(w31,2){_F(i,64)_H[i]=0;_H[0]=1;_F(b,32){U nl=(b<=20)?32u:64u,ml=(b<20)?32u:64u;_F(i,ml)g_pp_nxt[i]=0;U cab=(caL>>b)&1,ceb=(ceL>>b)&1,cx=(c_xa>>b)&1,rx=(val_a>>b)&1,cm=(c_me>>b)&1,rm=(c_ve>>b)&1;_F(st,nl){U c=_H[st];if(!c)_a2;U ca_c=st&1,ce_c=(st>>1)&1,s0v=(st>>2)&1,s1v=(st>>3)&1,s2v=(st>>4)&1,qb=st&32u;U f=2;if(b==31)f=w31;else if(b==24)f=s0v^w31;else if(b==14||b==20)f=s1v^w31;else if(b==29)f=s1v^w31^1;else if(b==8||b==27)f=s2v^w31;U lo=(f<2)?f:0u,hi=(f<2)?f:1u;for(U wb=lo;wb<=hi;wb++){U sa=cab+wb+ca_c;if(cx&&(sa&1)!=rx)_a2;U se=ceb+wb+ce_c;if(cm&&(se&1)!=rm)_a2;U ns0=s0v,ns1=s1v,ns2=s2v;if(b==1){ns0=wb;}if(b==24){ns0=0;}if(b==3||b==16||b==22){ns1=wb;}if(b==14||b==20||b==29){ns1=0;}if(b==6||b==10){ns2=wb;}if(b==8||b==27){ns2=0;}U nq=(b==20)?((se&1)<<5):qb;g_pp_nxt[(sa>>1)|((se>>1)<<1)|(ns0<<2)|(ns1<<3)|(ns2<<4)|nq]+=c;}}_F(i,ml)_H[i]=g_pp_nxt[i];}_F(st,32){g0+=_H[st];g1+=_H[st|32u];}}*og1=g1;*og0=g0;}LN U pp_accept_int(u64 d_neg,u64 T_q,u64 ur32){u64 q=d_neg/(T_q?T_q:1ULL);if(q>=16ULL)Y 0u;u64 den=2ULL+2ULL*q+q*q;Y(ur32*den<(2ULL<<32))?1u:0u;}LN U pp_search_dk(_a4){U best_d=0,best_sc=_bF;_F(b,PP_CAP_DK){U d=1u<<b;if((d&0x7FFFFFFFu)!=0)_a2;U sc=_xj(s0(d))+_xj(s1(d));if(sc<best_sc){best_sc=sc;best_d=d;}}_K4=best_d;Y(best_d!=0)?1u:0u;}LN U pp_search_core(_a4){U dk=_K4;U s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),lsb_s0=s0_dk&(0u-s0_dk);U e2_20=s1s1_dk&(~lsb_s0);U dE16=lsb_s0-e2_20;g_pre_s0_dk=s0_dk;g_pre_s1_dk=s1_dk;_J0=s0_dk|s1_dk;_J4=dk|_J0;_L6=_J4;_J6=s0_dk;_K8=s0_dk;g_pre_core_e2_19=0;g_pre_core_de18=dk-lsb_s0;_J5=dk|lsb_s0;U ve4=s0_dk&(~lsb_s0);U me4=ve4|e2_20;U best_a1=0,best_a2=0,found=0;for(U sm1=0;sm1<8&&sm1<PP_CAP_CORE_SCAN;sm1++){U a1=0,a2s=0,sh=sm1,bm=1;for(U b=0;b<32;b++,bm<<=1){if(s1_dk&bm){if(sh&1)a2s|=bm;else a1|=bm;sh>>=1;}}if(((S1(a1)-S1(a2s))+dE16)==0){best_a1=a1;best_a2=s0_dk|a2s;found=1;break;}}if(!found)Y 0u;_K7=best_a1;g_pre_core_a2_19=best_a2;_J2=lsb_s0;g_pre_core_e2_20=e2_20;_J1=lsb_s0|e2_20;_L4=me4;_L5=ve4;Y 1u;}LN U _16(U imgs[8]){U dk=_K4,x16=s0(dk),d16=0u-x16,y17=s1(dk);_F(m,8)imgs[m]=_xg(y17,m);_F(i,4){_Z7[i]=0u-imgs[4u+i];_Z7[4u+i]=imgs[4u+i];}_F(i,PP_CAP_W17){if(!_xG(dk,dk,0u-d16,0u-_Z7[i]))Y 0u;_Z9[i]=_xk(0u);if(_xQ(_Z9[i],dk)!=(0u-d16)||_x5(_Z9[i],dk)!=(0u-_Z7[i]))Y 0u;}_0w=d16;g_pre_dw12=_Z7[2];_K9=_Z9[2];_1b=_Z7[4];_1d=_Z7[5]-_Z7[4];_1v=_Z7[6]-_Z7[4];_L9=_Z9[4];_1N=_Z9[5]^_Z9[4];_1M=_Z9[6]^_Z9[4];_06=_Z9[0];_05=_Z9[1];_04=_Z9[2];_03=_Z9[3];Y 1u;}LN U _yU(U w16,U h){U dk=_K4,m_a19=_J0,m_e20=_J1;U m_e19=_J6,e1_20=_J2,de18_x=_J5;U dd=(w16^h)-w16;u64 rng=((u64)_xA[4]<<32)|(u64)_xA[5];_F(t,64){U A16=((U)_x8(&rng)&~h)|(w16&h);U EL16=((U)_x8(&rng)&~(h|m_e20))|(w16&h)|e1_20;U AL15=(U)_x8(&rng),AR15=AL15^m_a19;U AL14=(U)_x8(&rng),AR14=AL14^dk;U EL15=(U)_x8(&rng),ER15=EL15^m_e19;U ER14=(U)_x8(&rng)|e1_20,EL14=ER14^de18_x;U ER16=EL16^m_e20;U aL=A16+dd,eL=EL16+dd,eR=ER16+dd;if((eL^eR)!=m_e20)Y 0u;if((MAJ(aL,AR15,AR14)-MAJ(aL,AL15,AL14))!=(MAJ(A16,AR15,AR14)-MAJ(A16,AL15,AL14)))Y 0u;U t1_0=(S1(ER16)+CH(ER16,ER15,ER14)+dk)-(S1(EL16)+CH(EL16,EL15,EL14));U t1_d=(S1(eR)+CH(eR,ER15,ER14)+dk)-(S1(eL)+CH(eL,EL15,EL14));if(t1_d!=t1_0)Y 0u;}Y 1u;}_a1 U _0Y[32];_a1 _a4 pp_f_init_inv_s0(_a4){_a1 _a7 U s0_b[32]={0x02004000u,0x04008000u,0x08010000u,0x10020001u,0x20040002u,0x40080004u,0x80100008u,0x00200011u,0x00400022u,0x00800044u,0x01000088u,0x02000110u,0x04000220u,0x08000440u,0x10000880u,0x20001100u,0x40002200u,0x80004400u,0x00008801u,0x00011002u,0x00022004u,0x00044008u,0x00088010u,0x00110020u,0x00220040u,0x00440080u,0x00880100u,0x01100200u,0x02200400u,0x04400800u,0x08801000u,0x11002000u};U r[32],pv=0,iv[32];for(int i=0;i<32;i++){r[i]=0;iv[i]=0;}for(int i=0;i<32;i++){U v=s0_b[i],m=1u<<(U)i;for(int b=31;b>=0;b--){U bm=1u<<(U)b;if(v&bm){if(pv&bm){v^=r[b];m^=iv[b];}else{r[b]=v;iv[b]=m;pv|=bm;break;}}}}for(int i=31;i>=0;i--){for(int j=i+1;j<32;j++){if(r[j]&(1u<<(U)i)){r[j]^=r[i];iv[j]^=iv[i];}}}for(int i=0;i<32;i++)_0Y[i]=iv[i];}_a1 U pp_f_s0T(U m){_cJ}_a8 _bD{U r[32],pv,rhs;}pp_f_gf_t;_a1 U _0X(pp_f_gf_t*g,U m,U v){v&=1;for(int i=31;i>=0;i--){U bm=1u<<(U)i;if(m&bm){if(g->pv&bm){m^=g->r[i];v^=(g->rhs>>(U)i)&1;}else{g->r[i]=m;g->pv|=bm;if(v)g->rhs|=bm;Y 1u;}}}Y v==0;}_a1 u64 _1H(U d,U x,U tgt,U y){if(!_xm(d,x)||!_xm(tgt,y))Y 0ULL;pp_f_gf_t g;g.pv=0;g.rhs=0;U cx=(d^x)>>1,cy=(tgt^y)>>1;for(int b=0;b<31;b++){U bm=1u<<(U)b;if(x&bm)if(!_0X(&g,bm,(cx>>(U)b)&1))Y 0ULL;if(y&bm)if(!_0X(&g,pp_f_s0T(bm),(cy>>(U)b)&1))Y 0ULL;}Y 1ULL<<(32u-_xj(g.pv));}_a1 u64 _09(U d12,U d11){U tgt=0u-d11,cnt=0,bv=0;u64 sum=0ULL;while(cnt<16384){U cin=0,cur_x=0,nbm=0;for(int b=0;b<32;b++){U db=(d12>>(U)b)&1,xb=db^cin,bit=1u<<(U)b;cur_x|=xb<<(U)b;if(xb==0)cin=db&cin;else{nbm|=bit;cin=(bv>>(U)b)&1;}}cnt++;U y=s0(cur_x);if(_xm(tgt,y))sum+=_1H(d12,cur_x,tgt,y);U avail=nbm&~bv;if(!avail)break;U hi=0;_aH bv=(bv&(hi-1u))|hi;}Y sum;}_a1 u64 _08(U d11,U d10){U tgt=0u-d10,cnt=0,bv=0;u64 sum=0ULL;while(cnt<65536){U cin=0,cur_y=0,cur_x=0,nbm=0;for(int b=0;b<32;b++){U db=(tgt>>(U)b)&1,yb=db^cin,bit=1u<<(U)b;cur_y|=yb<<(U)b;if(yb)cur_x^=_0Y[b];if(yb==0)cin=db&cin;else{nbm|=bit;cin=(bv>>(U)b)&1;}}cnt++;if(_xm(d11,cur_x))sum+=_1H(d11,cur_x,tgt,cur_y);U avail=nbm&~bv;if(!avail)break;U hi=0;_aH bv=(bv&(hi-1u))|hi;}Y sum;}LN U pp_search_d15_d11_w16(U d14_ref){U d16=_0w,x16=0u-d16,x15=s0(x16),sx16=s1(x16);U _xL=0,_s=_bF,found15=0;_F(m15,PP_CAP_D15){U cd15=_xg(x15,m15);if(!_xc(0u,cd15,x15,0u-d14_ref))_a2;U w0=_xk(0u);if(!found15||w0<_s){_s=w0;_xL=cd15;found15=1;}}if(!found15)Y 0u;pp_f_init_inv_s0();U d10_u[8];U n_d10=0;if(!_xc(0u,_xL,x15,0u-d14_ref))Y 0u;U f_nv26=_xa(1u<<26);_F(m,8){if(!_xc(0u,_xL,x15,0u-_Z8[m]))Y 0u;U wm=_xk(0u),d10m=_K4-_x5(wm,_xL);if(((d10m>>8)^(d10m>>7))&1)d10m=_K4-_x5(wm^f_nv26,_xL);U dup=0;_F(q,n_d10)if(d10_u[q]==d10m){dup=1;break;}if(!dup&&n_d10<8)d10_u[n_d10++]=d10m;}U _7=0,_V=0,best_ps=99,found11=0;u64 _yV=0ULL,_y1=0ULL;_F(m11,PP_CAP_D11){U cd11=0u-_xg(sx16,m11);if(!_xG(d16,x16,0u-_xL,0u-cd11))_a2;U cw16=_xk(0u);u64 sf12=0ULL,sf11=0ULL;_F(j,8)sf12+=_09(_Z7[j],cd11);_F(k,n_d10)sf11+=_08(cd11,d10_u[k]);u64 sc0=sf12*sf11;u64 dsc=sc0;_F(sgn,2){U pd11=sgn?(cd11-0x00001000u):(cd11+0x00001000u);U pw16=cw16^0x00200000u;if(_xQ(pw16,d16)!=(0u-_xL)||_x5(pw16,d16)!=(0u-pd11))_a2;u64 pf12=0ULL,pf11=0ULL;_F(j,8)pf12+=_09(_Z7[j],pd11);_F(k,n_d10)pf11+=_08(pd11,d10_u[k]);if(sc0+pf12*pf11>dsc)dsc=sc0+pf12*pf11;}U ps=_xj(s0(0u-cd11));if(!found11||dsc>_yV||(dsc==_yV&&sc0>_y1)||(dsc==_yV&&sc0==_y1&&ps<best_ps)){_yV=dsc;_y1=sc0;best_ps=ps;_7=cd11;_V=cw16;found11=1;}}if(!found11)Y 0u;(_a4)_xG(d16,x16,0u-_xL,0u-_7);U avoid=_J4|_J1;U bad_v[32],nb=0,nh=0;_F(b,32){if((_xy.pv&(1u<<b))!=0)_a2;U v=_xa(1u<<b);if((v&avoid)!=0)_a2;if(_yU(_V,v)){if(nh<6)_xR[nh++]=v;}else if(nb<32){bad_v[nb++]=v;}}for(U i=0;i<nb&&nh<6;i++){for(U j=i+1u;j<nb&&nh<6;j++){U v=bad_v[i]^bad_v[j];if(_yU(_V,v))_xR[nh++]=v;}}if(nh<6)Y 0u;_F(i,6)for(U j=i+1u;j<6;j++){if(_xR[j]<_xR[i]){U t=_xR[i];_xR[i]=_xR[j];_xR[j]=t;}}_L1=_xL;g_pre_dw11=_7;_M0=_V;g_pre_w15_l=_s;_1u=_s;
#if R41_K32_MODE
_a7 U q_xor[16]={0u,0x00200000u,0x00008000u,0x00208000u,0x00020000u,0x00220000u,0x00028000u,0x00228000u,0x08400100u,0x08600100u,0x08408100u,0x08608100u,0x08420100u,0x08620100u,0x08428100u,0x08628100u};_F(qi,16){U _0l=_V^q_xor[qi],cand_d11=0u-_x5(_0l,d16);U okq=(_xQ(_0l,d16)==(0u-_xL))?1u:0u;for(U k=0;k<6&&okq;k++)if(!_yU(_0l,_xR[k]))okq=0;_Yg[qi]=okq?cand_d11:_7;_Yh[qi]=okq?_0l:_V;u64 sfq=0ULL;_F(jq,8)sfq+=_09(_Z7[jq],_Yg[qi]);g_pp_f12_8[qi]=(U)(sfq>>16u);}_2i[0]=_xL;_2i[1]=_xL;_xC=0;_ya=0;_0K=0;_y0=0;_F(qi,16)_Yh[16u+qi]=_Yh[qi];
#else
_a7 U q_xor[8]={0u,0x00200000u,0x00008000u,0x00208000u,0x08420100u,0x08620100u,0x08428100u,0x08628100u};_F(qi,8){U _0l=_V^q_xor[qi],cand_d11=0u-_x5(_0l,d16);U okq=(_xQ(_0l,d16)==(0u-_xL))?1u:0u;for(U k=0;k<6&&okq;k++)if(!_yU(_0l,_xR[k]))okq=0;_Yg[qi]=okq?cand_d11:_7;_Yh[qi]=okq?_0l:_V;u64 sfq=0ULL;_F(jq,8)sfq+=_09(_Z7[jq],_Yg[qi]);g_pp_f12_8[qi]=(U)(sfq>>16u);}_2i[0]=_xL;_2i[1]=_xL;_xC=0;_ya=0;_0K=0;_y0=0;_F(qi,8)_Yh[8u+qi]=_Yh[qi];
#endif
if(_xc(0u,_xL,x15,0u-d14_ref)){U pv15=_xy.pv,v1_10=_xa(1u<<10),v1_19=_xa(1u<<19);U v1_12=_xa(1u<<12),v1_26=_xa(1u<<26);U v1_6=_xa(1u<<6),v1_13=_xa(1u<<13);U v1_0=_xa(1u<<0),v1_2=_xa(1u<<2);U v1_8=_xa(1u<<8),v1_20=_xa(1u<<20);U v1_24=_xa(1u<<24);U d10_ref=_K4-_x5(_s,_xL);for(U m15=0;m15<PP_CAP_D15&&!_xC;m15++){U d2=_xg(x15,m15);if(d2==_xL)_a2;U er11_d=(0u-d2)-(0u-_xL);if((er11_d&0x0FFFFFFFu)!=0)_a2;if(!_xc(0u,d2,x15,0u-d14_ref))_a2;if(_xy.pv!=pv15)_a2;U w2=_xk(0u);if(((w2^_s)&0x0000FFFFu)!=0)_a2;if(((_K4-_x5(w2,d2))^d10_ref)&0x000007FFu)_a2;if(_xa(1u<<10)!=v1_10||_xa(1u<<19)!=v1_19||_xa(1u<<12)!=v1_12||_xa(1u<<26)!=v1_26||_xa(1u<<6)!=v1_6||_xa(1u<<13)!=v1_13||_xa(1u<<0)!=v1_0||_xa(1u<<2)!=v1_2||_xa(1u<<8)!=v1_8||_xa(1u<<20)!=v1_20||_xa(1u<<24)!=v1_24)_a2;if(!_xG(d16,x16,0u-d2,0u-_7))_a2;
#if R41_K32_MODE
U cw16_2=_xk(0u),w16_q2[16];U ok_all=1;for(U qi=0;qi<16&&ok_all;qi++){U tw=cw16_2^q_xor[qi];if(_xQ(tw,d16)!=(0u-d2))ok_all=0;U td11=0u-_x5(tw,d16),_0k=16;_F(qj,16)if(_Yg[qj]==td11){_0k=qj;break;}if(_0k==16){ok_all=0;break;}for(U k=0;k<6&&ok_all;k++)if(!_yU(tw,_xR[k]))ok_all=0;for(U hm=0;hm<64&&ok_all;hm++){U hv=0;_F(hb,6)if((hm>>hb)&1)hv^=_xR[hb];if((tw^hv)==_Yh[_0k])ok_all=0;}if(ok_all)w16_q2[_0k]=tw;}if(!ok_all)_a2;_2i[1]=d2;_ya=w2^_s;_0K=er11_d;_y0=er11_d>>28;_F(qi,16)_Yh[16u+qi]=w16_q2[qi];
#else
U cw16_2=_xk(0u),w16_q2[8];U ok_all=1;for(U qi=0;qi<8&&ok_all;qi++){U tw=cw16_2^q_xor[qi];if(_xQ(tw,d16)!=(0u-d2))ok_all=0;U td11=0u-_x5(tw,d16),_0k=8;_F(qj,8)if(_Yg[qj]==td11){_0k=qj;break;}if(_0k==8){ok_all=0;break;}for(U k=0;k<6&&ok_all;k++)if(!_yU(tw,_xR[k]))ok_all=0;for(U hm=0;hm<64&&ok_all;hm++){U hv=0;_F(hb,6)if((hm>>hb)&1)hv^=_xR[hb];if((tw^hv)==_Yh[_0k])ok_all=0;}if(ok_all)w16_q2[_0k]=tw;}if(!ok_all)_a2;_2i[1]=d2;_ya=w2^_s;_0K=er11_d;_y0=er11_d>>28;_F(qi,8)_Yh[8u+qi]=w16_q2[qi];
#endif
_xC=1;}}Y 1u;}LN U pp_search_fam0_and_k32_fb32(U imgs[8]){U dk=_K4,x16=0u-_0w,x15=s0(x16),sx15=s0(x15);U n_lo=0;_F(m,PP_CAP_FAM0_MASK){U dm=0u-_xg(sx15,m),lo=dm&0x001FFFFFu,fi=n_lo;_F(j,n_lo)if(_xE[j]==lo){fi=j;break;}if(fi==n_lo){_xE[n_lo]=lo;_ye[n_lo]=1;n_lo++;}else _ye[fi]++;}_F(i,n_lo)for(U j=i+1u;j<n_lo;j++){if(_xE[j]<_xE[i]){U tv=_xE[i];_xE[i]=_xE[j];_xE[j]=tv;U tc=_ye[i];_ye[i]=_ye[j];_ye[j]=tc;}}_19();U ts_n[32],ts_p[32],nt_n=0,nt_p=0;_F(i,4)_F(j,8){U tn=0u-_Z7[i]-imgs[j],tp=0u-_Z7[4u+i]-imgs[j];U dup=0;_F(k,nt_n)if(ts_n[k]==tn)dup=1;if(!dup&&nt_n<32)ts_n[nt_n++]=tn;dup=0;_F(k,nt_p)if(ts_p[k]==tp)dup=1;if(!dup&&nt_p<32)ts_p[nt_p++]=tp;}U found_f=0,chosen_x14=0,_2q=0,_D=0;for(U li=0;li<n_lo&&li<PP_CAP_FAM0_COSET&&!found_f;li++){if(_ye[li]!=8)_a2;U lo=_xE[li],nc=0,dms[8];for(U m=0;m<PP_CAP_FAM0_MASK&&nc<8;m++){U dm=0u-_xg(sx15,m);if((dm&0x001FFFFFu)==lo)dms[nc++]=dm;}if(nc!=8)_a2;_F(i,8)for(U j=i+1u;j<8;j++){if(dms[j]<dms[i]){U t=dms[i];dms[i]=dms[j];dms[j]=t;}}U d5r=dms[7],pos[PP_CAP_X14_POS],np=0,bm=1,ds=d5r;for(U b=0;b<30&&np<PP_CAP_X14_POS;b++,bm<<=1,ds>>=1){if((ds&3u)==1)pos[np++]=bm<<1;}for(U pi=0;pi<np&&!found_f;pi++)for(U pj=pi+1u;pj<np&&!found_f;pj++){U cx14=d5r+pos[pi]+pos[pj];if(_xj(cx14)!=10)_a2;U cok=1;_F(m,8)if(!_xm(dms[m],cx14)){cok=0;break;}if(!cok)_a2;U sx14=s0(cx14);if(_xj(sx14)!=10)_a2;U all_ok=1,pv0=0,fx0=0;for(U md=0;md<_1J&&all_ok;md++){U cd13=_xg(sx14,md);for(U m=0;m<8&&all_ok;m++){if(!_xc(0u,dms[m],cx14,0u-cd13)){all_ok=0;break;}if((32u-_xj(_xy.pv))!=13){all_ok=0;break;}if(md==0&&m==0){pv0=_xy.pv;U uvv0=0;_1B(&fx0,&uvv0);}else if(_xy.pv!=pv0){all_ok=0;break;}}}if(!all_ok)_a2;U cand_x13=0,best_nd=0,best_px=99;_F(mid,PP_CAP_X13_SCAN){U y=0xFFC00000u|(mid<<13),cn=0,cp=0;_F(k,nt_n)if(_xm(ts_n[k],y))cn++;_F(k,nt_p)if(_xm(ts_p[k],y))cp++;if(cn<2||cp<2)_a2;U cx=pp_s0_inv(y),nd=0,px=_xj(cx);_F(md,_1J){U cd=_xg(sx14,md);if(!_xm(cd,cx))_a2;U ok_n=0,ok_p=0;for(U j=0;j<8&&!(ok_n&ok_p);j++){if(!ok_n&&_xc(0u,cd,cx,0u-_Z7[2]-imgs[j])&&(32u-_xj(_xy.pv))==4)ok_n=1;if(!ok_p&&_xc(0u,cd,cx,0u-_Z7[6]-imgs[j])&&(32u-_xj(_xy.pv))==4)ok_p=1;}if(ok_n||ok_p)nd++;}if(nd>best_nd||(nd==best_nd&&px<best_px)){best_nd=nd;best_px=px;cand_x13=cx;}}if(cand_x13!=0&&best_nd>=32){_F(m,8){_Z8[m]=dms[m];_02[m]=0u-dms[m];}chosen_x14=cx14;_2q=fx0;_D=cand_x13;found_f=1;}}}if(!found_f)Y 0u;g_pre_dw14=_Z8[0];g_pre_dw5=_02[0];_01=_Z8[0];_1j=(_Z8[1]-_Z8[0])>>21;_1i=(_Z8[2]-_Z8[0])>>21;_1h=(_Z8[4]-_Z8[0])>>21;g_pre_x14_c1=chosen_x14;g_pre_f14_c1_fx=_2q;g_pre_x13_f=_D;_F(m,8)g_pre_d14_off_hi[m]=(_Z8[0]-_Z8[m])>>21;if(!pp_search_d15_d11_w16(_Z8[0]))Y 0u;if(!_xc(0u,_L1,x15,0u-_Z8[0]))Y 0u;U nv0=_xa(1u<<0),nv2=_xa(1u<<2);U nv6=_xa(1u<<6),nv8=_xa(1u<<8);U nv10=_xa(1u<<10),nv12=_xa(1u<<12);U nv13=_xa(1u<<13),nv19=_xa(1u<<19);U nv20=_xa(1u<<20),nv24=_xa(1u<<24);U nv26=_xa(1u<<26);_0x=nv0^nv2;_0N=nv6^nv12;_0M=nv8^nv20;_0E=nv10^nv19;_0D=nv12^nv26;_0C=nv13;_yZ=nv24^nv26;U f15_w0=_1u;_F(m,8){if(!_xc(0u,_L1,x15,0u-_Z8[m]))Y 0u;U wm=_xk(0u),d10m=dk-_x5(wm,_L1);_2h[m]=(wm^f15_w0)^((((d10m>>8)^(d10m>>7))&1)?nv26:0u);}if(_xC){U f15_w2=f15_w0^_ya;for(U m=0;m<8&&_xC;m++){if(!_xc(0u,_2i[1],x15,0u-_Z8[m])){_xC=0;break;}U wm2=_xk(0u),d10m2=dk-_x5(wm2,_2i[1]);U w0x2=(wm2^f15_w2)^((((d10m2>>8)^(d10m2>>7))&1)?nv26:0u);if(w0x2!=_2h[m])_xC=0;}}if(_y0!=1)_xC=0;{U _m_wb=f15_w0|_0x;if((_m_wb&0x00000002u)!=0)Y 0u;if((_m_wb&0x00000008u)!=0)Y 0u;if((_m_wb&0x00000020u)!=0)Y 0u;if((_m_wb&0x00000040u)!=0)Y 0u;_m_wb|=_0N;if((_m_wb&0x00000080u)!=0)Y 0u;if((_m_wb&0x00000100u)!=0)Y 0u;_m_wb|=_0M;if((_m_wb&0x00000200u)!=0)Y 0u;if((_m_wb&0x00000400u)!=0)Y 0u;_m_wb|=_0E;if((_m_wb&0x00000800u)!=0)Y 0u;_m_wb|=_0D;if((_m_wb&0x00002000u)!=0)Y 0u;_m_wb|=_0C;if((_m_wb&0x00008000u)!=0)Y 0u;if(_xC)_m_wb|=_ya;if((_m_wb&0x00040000u)!=0)Y 0u;_m_wb|=_2h[1];if((_m_wb&0x00400000u)!=0)Y 0u;_m_wb|=_2h[2];if((_m_wb&0x01000000u)!=0)Y 0u;_m_wb|=_yZ|_2h[4];if((_m_wb&0x40000000u)!=0)Y 0u;}g_pre_dw10=dk-_x5(f15_w0^_2h[0],_L1);U sx14=s0(chosen_x14),nn=0,np_d=0;_F(md,_1J){U cd=_xg(sx14,md);if(!_xm(cd,_D))_a2;U cn4=0,cp4=0;_F(i,4)_F(j,8){if(_xc(0u,cd,_D,0u-_Z7[i]-imgs[j])&&(32u-_xj(_xy.pv))==4)cn4++;if(_xc(0u,cd,_D,0u-_Z7[4u+i]-imgs[j])&&(32u-_xj(_xy.pv))==4)cp4++;}if(cn4==8&&nn<64)_1o[nn++]=cd;if(cp4==8&&np_d<64)_0I[np_d++]=cd;}if(nn<16||np_d<16)Y 0u;U uvv_all[64],all_cd[64],n_all=0,u_or=0,u_and=_bF;for(U i=0;i<nn&&n_all<32;i++)all_cd[n_all++]=_1o[i];for(U i=0;i<np_d&&n_all<64;i++)all_cd[n_all++]=_0I[i];_ax if(!_xc(0u,_Z8[0],chosen_x14,0u-all_cd[i]))Y 0u;uvv_all[i]=(~_xk(0u))&_2q;u_or|=uvv_all[i];u_and&=uvv_all[i];}U u_var=u_or^u_and,split_mask=0,d5r=_Z8[7];for(U b=0;b<32&&!split_mask;b++){U bm=1u<<b;if((u_var&bm)==0)_a2;U c1=0;_F(i,n_all)if(uvv_all[i]&bm)c1++;if(c1!=32)_a2;U c1n=0,c0n=0,h0[32],nh0=0;_ax if(uvv_all[i]&bm){if(i<32)c1n++;}else{if(i<32)c0n++;if(nh0<32)h0[nh0++]=d5r+all_cd[i];}}if(c1n!=16||c0n!=16||nh0!=32)_a2;U hor=0,hand=_bF;_ax if((uvv_all[i]&bm)==0){hor|=uvv_all[i];hand&=uvv_all[i];}}U hvar=hor^hand;if(_xj(hvar)!=5)_a2;U all_ok_uv=1;_F(tb,32){if((hvar&(1u<<tb))==0)_a2;U tc=0;_F(i,n_all)if((uvv_all[i]&bm)==0&&(uvv_all[i]&(1u<<tb)))tc++;if(tc!=16){all_ok_uv=0;break;}}U closed=all_ok_uv;if(closed){U _0g=1;for(U i=0;i<n_all&&_0g;i++){if((uvv_all[i]&bm)!=0)_a2;U sg=(i>=32)?1u:0u;if(!_xc(0u,_Z8[0],chosen_x14,0u-all_cd[i])){_0g=0;break;}U w=_xk(0u);U id0=((w>>23)^(w>>12))&1;_dc _aI if(((uvv_all[i]>>4)&1)!=u4)_0g=0;}if(_0g){for(U i=0;i<32&&closed;i++){for(U j=i+1u;j<32&&closed;j++){U v=h0[0]^h0[i]^h0[j],hit=0;_F(q,32)if(h0[q]==v){hit=1;break;}if(!hit)closed=0;}}if(closed)split_mask=bm;}}}if(!split_mask)Y 0u;U raw_d13[32],n_raw=0;for(U i=0;i<n_all&&n_raw<32;i++){if((uvv_all[i]&split_mask)==0)raw_d13[n_raw++]=all_cd[i];}if(n_raw!=32)Y 0u;U placed=0;_F(i,32){U cd=raw_d13[i],sg=0;_F(q,np_d)if(_0I[q]==cd){sg=1;break;}if(!_xc(0u,_Z8[0],chosen_x14,0u-cd))Y 0u;U w=_xk(0u);U id0=((w>>23)^(w>>12))&1;_dc _aI U b2=((((~w)&_2q)>>19)^u4)&1;U k=id0|(u4<<1)|(sg<<2)|(c9<<3)|(b2<<4);_Z6[k]=cd;placed|=(1u<<k);}if(placed!=_bF)Y 0u;_aJ U uvv00=(~_xk(0u))&_2q;if((uvv00>>4)&1){_F(k,32)if(k<(k^2u)){U t=_Z6[k];_Z6[k]=_Z6[k^2u];_Z6[k^2u]=t;}}_aJ uvv00=(~_xk(0u))&_2q;if((uvv00>>19)&1){_F(k,16){U t=_Z6[k];_Z6[k]=_Z6[k^16u];_Z6[k^16u]=t;}}_L2=_Z6[0];_1A=_Z6[1]^_Z6[0];_1z=_Z6[2]^_Z6[0];_1y=_Z6[4]^_Z6[0];_1x=_Z6[8]^_Z6[0];_1w=_Z6[16]^_Z6[0];g_pre_dw13_0=_Z6[0];g_pre_dw13_1=_Z6[1];g_pre_dw13_2=_Z6[2];g_pre_dw13_3=_Z6[3];_F(m,8){if(!_xc(0u,_Z8[m],chosen_x14,0u-_Z6[0]))Y 0u;U fx=0,uvv=0;_1B(&fx,&uvv);_Zb[m]=uvv;}g_pre_f14_c1_uvv=_Zb[0];g_pre_uvv0=_Zb[0];_1g=_Zb[1]^_Zb[0];_1f=_Zb[2]^_Zb[0];_1e=_Zb[4]^_Zb[0];U fb0=0,g0=0,g1=0,g2=0,g3=0,g4=0;if(!_1Z(_Z6[0],_Z7[2],_D,&fb0,&g0,&g1,&g2,&g3,&g4))Y 0u;g_pre_f13_g0=g0;g_pre_f13_g1=g1;g_pre_f13_g2=g2;g_pre_f13_g3=g3;g_pre_f13_g4=g4;U f13_n0=0,f13_n1=0,f13_n2=0,f13_n3=0;_F(di,4){_F(j,8){U tgt=0u-imgs[j]-_Z7[di];if(_xc(0u,_Z6[0],_D,tgt)&&(32u-_xj(_xy.pv))==4){U w=_xk(0u);if(di==0)f13_n0=w;else if(di==1)f13_n1=w;else if(di==2)f13_n2=w;else f13_n3=w;break;}}}_J3=f13_n0^f13_n2;_Y2=f13_n1^f13_n2;_J8=(f13_n1^f13_n3)^_J3;_K1=_J3^_J8;_L7=0;_F(k,32){U is_p=(k>>2)&1,d13=_Z6[k],d12_ref=_Z7[is_p?6u:2u];U base=0,found=0;for(U j=0;j<8&&!found;j++){U T=0u-imgs[j]-d12_ref,dd=d13^(d13<<1),dt=T^(T<<1);U zq[64],uq[64];zq[0]=0;uq[0]=0;_L init={d13&1,1u,T&1,1u};if(!_0v(dd,dt,&init,zq,1u,uq,1u))_a2;_L stk[64];U sp=0;stk[sp++]=init;for(U _dfs=0;_dfs<PP_CAP_FB32_DFS&&sp>0&&!found&&_L7<PP_CAP_FB32_DFS;_dfs++){_L7++;_L cur=stk[--sp];if(cur.zm==_bF){if(cur.um==_bF&&_xm(d13,cur.zv)&&_xm(T,s0(cur.zv))&&_xc(0u,d13,cur.zv,T)){base=_xk(0u);found=1;}_a2;}U p=pp_ctz32(~cur.zm),b=1u<<p;_L r0={cur.zv,cur.zm|b,cur.uv,cur.um};zq[0]=p;if(_0v(dd,dt,&r0,zq,1u,uq,0u)&&sp<64)stk[sp++]=r0;_L r1={cur.zv|b,cur.zm|b,cur.uv,cur.um};zq[0]=p;if(_0v(dd,dt,&r1,zq,1u,uq,0u)&&sp<64)stk[sp++]=r1;}}if(!found)Y 0u;U d_off=is_p?4u:0u,xh0=is_p?_J8:_K1,xh1=is_p?_K1:_J8;U d_want[4]={_Z7[d_off+2u],_Z7[d_off+0u],_Z7[d_off+1u],_Z7[d_off+3u]};U c_base=base,c_ok=0;for(U m=0;m<8&&!c_ok;m++){_aK U cand=base^dx,cnt=0;_F(grp,2){U wb=cand^(grp?_Y2:0u);U offs[3]={0u,_J3,grp?xh1:xh0};U dia=is_p?(grp?5u:6u):(grp?1u:2u);U dib=is_p?(grp?7u:4u):(grp?3u:0u);_F(s,3){U y=_xQ(wb^offs[s],d13);_F(j,8){if((y+_Z7[dia]+imgs[j])==0)cnt++;if((y+_Z7[dib]+imgs[j])==0)cnt++;}}}if(cnt==8){c_base=cand;c_ok=1;}}if(!c_ok){for(U m=0;m<8&&!c_ok;m++){_aK U cand=base^dx,hit=0;_F(grp,2){U wb=cand^(grp?_Y2:0u);U offs[3]={0u,_J3,grp?xh1:xh0};U dia=is_p?(grp?5u:6u):(grp?1u:2u);U dib=is_p?(grp?7u:4u):(grp?3u:0u);_F(s,3){U y=_xQ(wb^offs[s],d13);_F(j,8){if((y+_Z7[dia]+imgs[j])==0)hit++;if((y+_Z7[dib]+imgs[j])==0)hit++;}}}if(hit>=6){c_base=cand;c_ok=1;}}}(_a4)d_want;U cb=c_ok?c_base:base;if(cb&1)cb^=g0;U want_b2=((k>>3)^(k>>4))&1;if(((cb>>2)&1)!=want_b2)cb^=g1;_Za[k]=cb;}_0L=_Za[0];g_pre_f13_b1=_Za[1];g_pre_f13_b2=_Za[2];g_pre_f13_b3=_Za[3];_1c=_Za[0];_1E=_Za[1]^_Za[0];_1R=_Za[2]^_Za[0];_1Q=_Za[4]^_Za[0];_1P=_Za[8]^_Za[0];_1O=_Za[16]^_Za[0];{U v76_da=_Z6[0]^0xC0000000u,v76_tr=0u,v76_fx=0u;for(U v76_j=0u;v76_j<8u&&!v76_fx;v76_j++){U v76_t=0u-imgs[v76_j]-_Z7[6];if(_xc(0u,v76_da,_D,v76_t)&&(32u-_xj(_xy.pv))==4u){v76_tr=_xk(0u);v76_fx=1u;}}if(!v76_fx)Y 0u;g_pre_k64_fb_x5=v76_tr^_1c;}Y 1u;}LN U _0H(_a7 U u[6],U ae0,U ae1,U*og1,U*og0,u64*oeff,U*onz){if(_Zx>=_xr){*og1=0;*og0=0;*oeff=0ULL;*onz=0;Y 0u;}_Zx++;U dk=_K4,w17=_K9,w16=_M0,k17=_a0[17];U A16=u[0],AL15=u[1],EL16=u[2],EL15=u[3],ER14=u[4],AL14=u[5];U AR15=AL15^_J0,AR14=AL14^dk,ER16=EL16^_J1;U ER15=EL15^_J6,EL14=ER14^_J5;U A17_0=ae0+w17,E17_0=ae1+w17,a17s=A17_0-S0(A16);U T1L=a17s-MAJ(A16,AL15,AL14),T1R=a17s-MAJ(A16,AR15,AR14);U AL13=E17_0-T1L,AR13=E17_0-T1R;U EL13=T1L-S1(EL16)-CH(EL16,EL15,EL14)-(k17+w17);U ER13=T1R-S1(ER16)-CH(ER16,ER15,ER14)-(k17+w17+dk);u64 ws1=0ULL,ws0=0ULL;U nz=0,s1=0,s0v=0;_F(qi,R41_K32_MODE?16u:8u){U wq=_Yh[qi];u64 fq=(u64)g_pp_f12_8[qi];for(U m=(qi*7u)&7u;m<64u;m+=8u){U w=wq;_F(b,6)if((m>>b)&1)w^=_xR[b];U dd=w-w16,aL=A16+dd,eL=EL16+dd,eR=ER16+dd;if((aL&_J4)!=_J4||(eL&_J1)!=_J2||(eR&_J1)!=_0t)_a2;U t1L=EL13+S1(eL)+CH(eL,EL15,EL14)+k17,t1R=ER13+S1(eR)+CH(eR,ER15,ER14)+k17+dk;U caL=t1L+S0(aL)+MAJ(aL,AL15,AL14),caR=t1R+S0(aL)+MAJ(aL,AR15,AR14);U ceL=AL13+t1L,ceR=AR13+t1R;if(caL!=caR||ceL!=ceR)_a2;U g1=0,g0=0;pp_cnt_both(caL,ceL,aL&_J4,_J4,_L4,_L5,&g1,&g0);if(g1+g0)nz++;s1+=g1;s0v+=g0;ws1+=fq*(u64)g1;ws0+=fq*(u64)g0;}}*og1=s1;*og0=s0v;*onz=nz;*oeff=(ws1>>4)+((ws0*33413ULL)>>20);Y 1u;}LN _a4 pp_top_insert(_a7 _8*s,U*ntop){for(U i=0;i<*ntop;i++){if(_xF[i].ae0==s->ae0&&_xF[i].ae1==s->ae1){if(s->eff>_xF[i].eff)_xF[i]=*s;Y;}}if(*ntop<_1a){_xF[(*ntop)++]=*s;}else{U wi=0;for(U i=1;i<_1a;i++)if(_xF[i].eff<_xF[wi].eff)wi=i;if(s->eff>_xF[wi].eff)_xF[wi]=*s;}}
#if !R41_K32_MODE
LN u64 ca_eval_pop(U ca_v,U ce_v,U c_xa,U c_me,U c_ve,_a7 U eq_q[4][6]){u64 caa_ws1=0ULL,caa_ws0=0ULL;for(U caa_pi=0u;caa_pi<96u;caa_pi++){U caa_ei=g_p1p2_u.p0.ca_eq[caa_pi];U caa_q0=eq_q[caa_ei][0],caa_q1=eq_q[caa_ei][1],caa_q2=eq_q[caa_ei][2],caa_q3=eq_q[caa_ei][3],caa_q4=eq_q[caa_ei][4],caa_q5=eq_q[caa_ei][5];for(U caa_qi=0u;caa_qi<8u;caa_qi++){U caa_caL=ca_v+g_p1p2_u.p0.ca_ba[caa_pi][caa_qi],caa_ceL=ce_v+g_p1p2_u.p0.ca_be[caa_pi][caa_qi];U caa_fq=g_pp_f12_8[caa_qi],caa_g1=0u,caa_g0=0u;for(U caa_w31=0u;caa_w31<2u;caa_w31++){_F(caa_i,64u)_H[caa_i]=0u;_H[0]=1u;for(U caa_b=0u;caa_b<32u;caa_b++){U caa_nl=(caa_b<=20u)?32u:64u,caa_ml=(caa_b<20u)?32u:64u;_F(caa_i,caa_ml)g_pp_nxt[caa_i]=0u;U caa_cab=(caa_caL>>caa_b)&1u,caa_ceb=(caa_ceL>>caa_b)&1u,caa_cx=(c_xa>>caa_b)&1u,caa_cm=(c_me>>caa_b)&1u,caa_rm=(c_ve>>caa_b)&1u;for(U caa_st=0u;caa_st<caa_nl;caa_st++){U caa_c=_H[caa_st];if(!caa_c)continue;U caa_cc=caa_st&1u,caa_ec=(caa_st>>1)&1u,caa_s0=(caa_st>>2)&1u,caa_s1=(caa_st>>3)&1u,caa_s2=(caa_st>>4)&1u,caa_qb=caa_st&32u,caa_f=2u;if(caa_b==31u)caa_f=caa_w31;else if(caa_b==24u)caa_f=caa_s0^caa_w31^caa_q4;else if(caa_b==14u)caa_f=caa_s1^caa_w31^caa_q2;else if(caa_b==20u)caa_f=caa_s1^caa_w31^caa_q0;else if(caa_b==29u)caa_f=caa_s1^caa_w31^caa_q3;else if(caa_b==8u)caa_f=caa_s2^caa_w31^caa_q5;else if(caa_b==27u)caa_f=caa_s2^caa_w31^caa_q1;U caa_lo=(caa_f<2u)?caa_f:0u,caa_hi=(caa_f<2u)?caa_f:1u;for(U caa_wb=caa_lo;caa_wb<=caa_hi;caa_wb++){U caa_sa=caa_cab+caa_wb+caa_cc;if(caa_cx&&(caa_sa&1u)!=1u)continue;U caa_se=caa_ceb+caa_wb+caa_ec;if(caa_cm&&(caa_se&1u)!=caa_rm)continue;U caa_ns0=caa_s0,caa_ns1=caa_s1,caa_ns2=caa_s2;if(caa_b==1u)caa_ns0=caa_wb;if(caa_b==24u)caa_ns0=0u;if(caa_b==3u||caa_b==16u||caa_b==22u)caa_ns1=caa_wb;if(caa_b==14u||caa_b==20u||caa_b==29u)caa_ns1=0u;if(caa_b==6u||caa_b==10u)caa_ns2=caa_wb;if(caa_b==8u||caa_b==27u)caa_ns2=0u;U caa_nq=(caa_b==20u)?((caa_se&1u)<<5):caa_qb;g_pp_nxt[(caa_sa>>1)|((caa_se>>1)<<1)|(caa_ns0<<2)|(caa_ns1<<3)|(caa_ns2<<4)|caa_nq]+=caa_c;}}_F(caa_i,caa_ml)_H[caa_i]=g_pp_nxt[caa_i];}_F(caa_i,32u){caa_g0+=_H[caa_i];caa_g1+=_H[caa_i+32u];}}caa_ws1+=(u64)caa_fq*(u64)caa_g1;caa_ws0+=(u64)caa_fq*(u64)caa_g0;}}return (caa_ws1>>4)+((caa_ws0*33413ULL)>>20);}
#endif
LN U pp_search_b5_k20(_a4){U cm0[6]={_J4,_J0,_J1,_J6,_J2,0u};U cm[6]={_J4,_J0,_J1,_J6,_J2,0u};U cv[6]={_L6,_K7,_J2,_K8,_J2,0u};{U *dds=g_p1p2_u.p0.ca_dds,ndd=0u;
#if R41_K32_MODE
_F(si,32u){U wq=_Yh[si];_F(m,64){U w=wq;_F(b,6)if((m>>b)&1)w^=_xR[b];dds[ndd++]=w-_M0;}}
#else
_F(di,2u){_F(qi,8u){U wq=_Yh[di*8u+qi];_F(sw,2u){U w2=sw?(wq^0x00020000u):wq;_F(m,64){U w=w2;_F(b,6)if((m>>b)&1)w^=_xR[b];dds[ndd++]=w-_M0;}}}}
#endif
u64 seed_cf=(((u64)_xA[2]<<32)|(u64)_xA[3])^((u64)_K4<<32)^(u64)_K9^((u64)_M0<<16);U ch_m=_J6^_J5;for(U who=0u;who<2u;who++){U wi=who?2u:0u,mk=who?_J1:_J4,vl=who?_J2:_J4,vR=who?_0t:0u;U b_pm=0xFFFFFFFFu,b_pv=vl,b_fr=0u,b_ok=0u;u64 rcf=seed_cf^(who?0x69424269ULL:0x42696942ULL);for(U rst=0u;rst<32u;rst++){U bx=((U)_x8(&rcf)&~cm[wi])|cv[wi];U bb=0u;U s1r0=who?(S1(bx)-S1(bx^mk)):0u;_F(di,ndd){U d=dds[di],xL=bx+d;if((xL&mk)!=vl){bb++;_a2;}if(who){U xR=(bx^mk)+d;if((xR&mk)!=vR||(xL^xR)!=mk||((S1(xL)-S1(xR))!=s1r0)||(((xL^bx)&ch_m)!=0u))bb++;}}for(U st=0u;st<800u&&bb>0u;st++){U b=(U)(_x8(&rcf)&31u);if((cm[wi]>>b)&1u)_a2;U nx=bx^(1u<<b),nb=0u,ns1r=who?(S1(nx)-S1(nx^mk)):0u;_F(di,ndd){U d=dds[di],xL=nx+d;if((xL&mk)!=vl){nb++;_a2;}if(who){U xR=(nx^mk)+d;if((xR&mk)!=vR||(xL^xR)!=mk||((S1(xL)-S1(xR))!=ns1r)||(((xL^nx)&ch_m)!=0u))nb++;}}if(nb<=bb||((_x8(&rcf)&7u)==0u&&nb<=bb+12u)){bx=nx;bb=nb;}}if(bb!=0u)_a2;U pm=0xFFFFFFFFu,pv=bx,nfr=0u;U ord[32],no=0u;_F(b,32)if(!((cm[wi]>>b)&1u))ord[no++]=b;for(U oi=0u;oi<no;oi++){U sw=oi+((U)_x8(&rcf)%(no-oi));U t=ord[oi];ord[oi]=ord[sw];ord[sw]=t;}for(U oi=0u;oi<no&&nfr<10u;oi++){U b=ord[oi];U tm=pm&~(1u<<b),tv=pv&~(1u<<b);U sz=1u<<(nfr+1u),ok=1u;U fbs[10];U nf2=0u;_F(k,32)if(!((tm>>k)&1u))fbs[nf2++]=k;for(U s=0u;s<sz&&ok;s++){U tx=tv;_F(fi,nf2)if((s>>fi)&1u)tx|=1u<<fbs[fi];U s1t=who?(S1(tx)-S1(tx^mk)):0u;_F(di,ndd){U d=dds[di],xL=tx+d;if((xL&mk)!=vl){ok=0u;break;}if(who){U xR=(tx^mk)+d;if((xR&mk)!=vR||(xL^xR)!=mk||((S1(xL)-S1(xR))!=s1t)||(((xL^tx)&ch_m)!=0u)){ok=0u;break;}}}}if(ok){pm=tm;pv=tv;nfr++;}}if(!b_ok||nfr>b_fr){b_ok=1u;b_fr=nfr;b_pm=pm;b_pv=pv;}}if(!b_ok)Y 0u;cm[wi]=b_pm;cv[wi]=b_pv;}}U nf=0;_F(i,6){_F(b,32){U bit=1u<<b;if((cm[i]&bit)==0&&!(i==4&&(bit&PP_U4_OUTER_BITS))){g_pp_du[nf]=i;g_pp_db[nf]=b;nf++;}}}if(nf<=123)Y 0u;U k_need=nf-123u;u64 seed_iv=((u64)_xA[2]<<32)|(u64)_xA[3];seed_iv^=((u64)_K4<<32)^(u64)_K9^((u64)_M0<<16);U ntop=0;for(U rid=0;rid<(R41_K32_MODE?PP_CAP_K20_RESTARTS:16u)&&_Zx<_xr;rid++){u64 rng=seed_iv^((u64)(rid+1u)*0x9e3779b97f4a7c15ULL);U cur_u[6],best_u[6];_F(i,6){cur_u[i]=((U)_x8(&rng)&~cm[i])|cv[i];best_u[i]=cur_u[i];}U _3=(U)_x8(&rng),_2=(U)_x8(&rng);U _T=_3,_S=_2;U bg1=0,bg0=0,bnz=0;u64 _r=0ULL,_6=0ULL;(_a4)_0H(cur_u,_3,_2,&bg1,&bg0,&_r,&bnz);_6=_r;u64 T_q=(900000ULL<<16)>>(rid&3u);for(U step=0;step<(R41_K32_MODE?PP_CAP_K20_STEPS:1200u)&&_Zx<_xr;step++){if(step==1000){_F(i,6)cur_u[i]=best_u[i];_3=_T;_2=_S;_r=_6;T_q=80000ULL<<16;}U nu[6];_F(i,6)nu[i]=cur_u[i];U na0=_3,na1=_2,mv=(U)(_x8(&rng)%100u);if(mv<55){U j=(U)(_x8(&rng)%nf);nu[g_pp_du[j]]^=1u<<g_pp_db[j];}else if(mv<73)na0^=1u<<(_x8(&rng)&31u);else if(mv<91)na1^=1u<<(_x8(&rng)&31u);else{U b=(U)(_x8(&rng)&31u);na0^=1u<<b;na1^=1u<<b;}U ng1=0,ng0=0,nnz=0;u64 neff=0ULL;(_a4)_0H(nu,na0,na1,&ng1,&ng0,&neff,&nnz);u64 ur=_x8(&rng)>>32;if(neff>=_r||(_r>0ULL&&pp_accept_int(_r-neff,T_q,ur))){_F(i,6)cur_u[i]=nu[i];_3=na0;_2=na1;_r=neff;if(neff>_6){_6=neff;bg1=ng1;bg0=ng0;bnz=nnz;_F(i,6)best_u[i]=nu[i];_T=na0;_S=na1;}}T_q=(T_q*64800ULL)>>16;}_8 rec;_F(i,6)rec.u[i]=best_u[i];rec.ae0=_T;rec.ae1=_S;rec.g1=bg1;rec.g0=bg0;rec.nz=bnz;rec.eff=_6;pp_top_insert(&rec,&ntop);}if(ntop==0)Y 0u;_F(i,ntop)for(U j=i+1u;j<ntop;j++){if(_xF[j].eff>_xF[i].eff){_8 t=_xF[i];_xF[i]=_xF[j];_xF[j]=t;}}
u64 _0V=0ULL;U _T=_xF[0].ae0,_S=_xF[0].ae1;U best_pm[6],best_pv[6],tg1=0,tg0=0,tnz=0;_F(i,6){best_pm[i]=cm[i];best_pv[i]=cv[i];}U n_pk=(ntop<4)?ntop:4u;for(U pi=0;pi<n_pk&&_Zx<_xr;pi++){_8*pk=&_xF[pi];U cu[192],cb[192];u64 cs[192];_F(j,nf){cu[j]=g_pp_du[j];cb[j]=g_pp_db[j];U tmp[6];_F(i,6)tmp[i]=pk->u[i];tmp[cu[j]]^=1u<<cb[j];u64 ev=0ULL;(_a4)_0H(tmp,pk->ae0,pk->ae1,&tg1,&tg0,&ev,&tnz);cs[j]=(pk->eff>ev)?(pk->eff-ev):0ULL;}_F(i,nf)for(U j=i+1u;j<nf;j++){if(cs[j]>cs[i]){u64 tv=cs[i];cs[i]=cs[j];cs[j]=tv;U ti=cu[i];cu[i]=cu[j];cu[j]=ti;U tb=cb[i];cb[i]=cb[j];cb[j]=tb;}}U pool_n=(nf<64)?nf:64u;U cur_pm[6],cur_pv[6],used[64];_F(i,6){cur_pm[i]=cm[i];cur_pv[i]=cv[i];}_F(j,64)used[j]=0;for(U st=0;st<k_need&&_Zx<_xr;st++){U bj=pool_n,bpol=0;u64 best_sum=0ULL;for(U j=0;j<pool_n&&_Zx<_xr;j++){if(used[j])_a2;U bit=1u<<cb[j],pol=(pk->u[cu[j]]&bit)?1u:0u;U tm[6],tv[6];_F(i,6){tm[i]=cur_pm[i];tv[i]=cur_pv[i];}tm[cu[j]]|=bit;if(pol)tv[cu[j]]|=bit;u64 sum_e=0ULL;for(U ci=0;ci<PP_CAP_K20_GNC&&_Zx<_xr;ci++){u64 crng=seed_iv^((u64)(ci+1u)*0x94d049bb133111ebULL)^(u64)st;U su[6];_F(i,6)su[i]=((U)_x8(&crng)&~tm[i])|tv[i];_aL sum_e+=ev;}if(bj==pool_n||sum_e>best_sum){best_sum=sum_e;bj=j;bpol=pol;}}if(bj==pool_n)break;used[bj]=1;U bit=1u<<cb[bj];cur_pm[cu[bj]]|=bit;if(bpol)cur_pv[cu[bj]]|=bit;}u64 pe=0ULL;for(U ci=0;ci<PP_CAP_K20_POP&&_Zx<_xr;ci++){u64 crng=seed_iv^((u64)(ci+1u)*0xbf58476d1ce4e5b9ULL);U su[6];_F(i,6)su[i]=((U)_x8(&crng)&~cur_pm[i])|cur_pv[i];_aL pe+=ev;}if(pe>=_0V){_0V=pe;_T=pk->ae0;_S=pk->ae1;_F(i,6){best_pm[i]=cur_pm[i];best_pv[i]=cur_pv[i];}}}
#if !R41_K32_MODE
{/* Uniform adv=0 exact base_a/base_e integer population coordinate ascent on (CA, CE)! */
U w16_p=_M0,k17_p=_a0[17];U w17_4[4]={_06,_05,_04,_03};U eq_q[4][6];_F(ei,4){U T0=0u-_0w,T1=0u-_Z7[ei];U q0=0,q1=0,q2=0,q3=0,q4=0,q5=0;_F(ss,8){U v=((ss&1u)?(1u<<13):(0u-(1u<<13)))+((ss&2u)?(1u<<24):(0u-(1u<<24)))+((ss&4u)?(1u<<28):(0u-(1u<<28)));if(v==T0){q0=!(ss&1u);q1=!(ss&2u);q2=!(ss&4u);}}_F(ss,8){U v=((ss&1u)?(1u<<12):(0u-(1u<<12)))+((ss&2u)?(1u<<14):(0u-(1u<<14)))+((ss&4u)?(1u<<21):(0u-(1u<<21)));if(v==T1){q3=!(ss&1u);q4=!(ss&2u);q5=!(ss&4u);}}eq_q[ei][0]=q0;eq_q[ei][1]=q1;eq_q[ei][2]=q2;eq_q[ei][3]=q3;eq_q[ei][4]=q4;eq_q[ei][5]=q5;}u64 prng=seed_iv^0x42696942ULL;_F(pi,96u){U su[6];_F(k,6)su[k]=((U)_x8(&prng)&~best_pm[k])|best_pv[k];U a16=su[0],al15=su[1],e16=su[2],el15=su[3],er14=su[4],al14=su[5],el14=er14^_J5;U wr=w17_4[pi&3u];g_p1p2_u.p0.ca_eq[pi]=(u8)(pi&3u);U t1b=0u-S0(a16)-MAJ(a16,al15,al14),al13b=0u-t1b,el13b=t1b-S1(e16)-CH(e16,el15,el14)-(k17_p+wr);_F(qi,8u){U wc=((pi+qi)&1u)?(_Yh[8u+qi]):_Yh[qi];U mk=(U)(_x8(&prng)&63u);_F(bb,6)if((mk>>bb)&1u)wc^=_xR[bb];U dd=wc-w16_p,aL=a16+dd,eL=e16+dd,dt1=S1(eL)+CH(eL,el15,el14)+k17_p;g_p1p2_u.p0.ca_ba[pi][qi]=wr+el13b+dt1+S0(aL)+MAJ(aL,al15,al14);g_p1p2_u.p0.ca_be[pi][qi]=wr+al13b+el13b+dt1;}}U c_xa=_J4,c_me=_L4,c_ve=_L5;
/* Uniform 32-restart coordinate ascent over (CA, CE) + seed 0 = best SA candidate! */
u64 caa_gbest=0ULL;U caa_gca=_T,caa_gce=_S;for(U caa_cr=0u;caa_cr<24u&&_Zx<_xr;caa_cr++){U caa_ca=(caa_cr==0u)?_T:(U)_x8(&prng),caa_ce=(caa_cr==0u)?_S:(U)_x8(&prng);u64 caa_cs=0ULL;caa_cs=ca_eval_pop(caa_ca,caa_ce,c_xa,c_me,c_ve,eq_q);_Zx+=12u;for(U caa_cp=0u;caa_cp<2u&&_Zx<_xr;caa_cp++){U caa_imp=0u;for(U caa_cb=0u;caa_cb<32u&&_Zx<_xr;caa_cb++){U caa_bt=1u<<caa_cb;u64 caa_s1=0ULL,caa_s2=0ULL,caa_s3=0ULL;caa_s1=ca_eval_pop(caa_ca^caa_bt,caa_ce,c_xa,c_me,c_ve,eq_q);caa_s2=ca_eval_pop(caa_ca,caa_ce^caa_bt,c_xa,c_me,c_ve,eq_q);caa_s3=ca_eval_pop(caa_ca^caa_bt,caa_ce^caa_bt,c_xa,c_me,c_ve,eq_q);_Zx+=36u;if(caa_s1>=caa_s2&&caa_s1>=caa_s3&&caa_s1>caa_cs){caa_ca^=caa_bt;caa_cs=caa_s1;caa_imp=1u;}else if(caa_s2>=caa_s1&&caa_s2>=caa_s3&&caa_s2>caa_cs){caa_ce^=caa_bt;caa_cs=caa_s2;caa_imp=1u;}else if(caa_s3>caa_cs){caa_ca^=caa_bt;caa_ce^=caa_bt;caa_cs=caa_s3;caa_imp=1u;}}if(!caa_imp)break;}if(caa_cs>caa_gbest){caa_gbest=caa_cs;caa_gca=caa_ca;caa_gce=caa_ce;}}_T=caa_gca;_S=caa_gce;
}
#endif
U km[6],kv[6],free_tot=0;_F(i,6){km[i]=best_pm[i]&~cm[i];kv[i]=best_pv[i]&km[i];}_F(i,6){km[i]=best_pm[i]&~cm0[i];kv[i]=best_pv[i]&km[i];}_F(i,6)free_tot+=32u-_xj(cm0[i]|km[i]);if((km[4]&PP_U4_OUTER_BITS)!=0||free_tot<123)Y 0u;_M3=_T;_M4=_S;_M5=km[0];_M6=km[1];_M7=km[2];_M8=km[3];_M9=km[4];_N0=km[5];_N1=kv[0];_N2=kv[1];_N3=kv[2];_N4=kv[3];_N5=kv[4];_N6=kv[5];_N7=~(cm[0]|km[0]);_N8=~(cm[1]|km[1]);_N9=~(cm[2]|km[2]);_P0=~(cm[3]|km[3]);_P1=~(cm[4]|km[4]|PP_U4_OUTER_BITS);_P2=~(cm[5]|km[5]);_M2=free_tot;Y 1u;}LN U preprocess_select_path_and_witness(_a4){U imgs[8];_Zx=0;if(!pp_search_dk())Y 0u;if(!pp_search_core())Y 0u;if(!_16(imgs))Y 0u;_P3=imgs[0];_P4=imgs[1];_P5=imgs[2];_P6=imgs[3];_P7=imgs[4];_P8=imgs[5];_P9=imgs[6];_R0=imgs[7];if(!pp_search_fam0_and_k32_fb32(imgs))Y 0u;if(!pp_search_b5_k20())Y 0u;Y 1u;}
_2g(R41_CORE_BANK>=64u,"R41_CORE_BANK min");
_2g((R41_BL_BITS==512u&&R41_BL_MASK==511u)||(R41_BL_BITS==1024u&&R41_BL_MASK==1023u)||(R41_BL_BITS==2048u&&R41_BL_MASK==2047u),"Bloom ab=9/10/11");
_2g((R41_HT_BITS&(R41_HT_BITS-1u))==0u,"HT power of two");
_2g(R41_BL_STAGES==20u,"Expected 20-stage Bloom");
_a8 _bD{u8 v;}w_u1_t;_a8 _bD{u8 v;}w_u8_t;_a8 _bD{u64 v;}w_u64_t;_a8 _bD{U AL9,AR9,AL8,AR8,AL7,AR7;U EL12,ER12,EL11,ER11;_b8 U T1_9_Lb,T1_9_Rb,CE9_Lb,CE9_Rb;U EL10_b,ER10_b;U w15,w14,w13;U t4;U kz0,kz1,kz2,kz3,s_ctr0,s_ctr1,s_ctr2;u16 s_age,d13_id;u8 uw,d15_id;}f13_surv_t;_a1 f13_surv_t _Zs;_a1 U _Zt[16]={0u},_Zu[16]={0u},_Zv=0,_ZB=0,_Zw=0;_a1 U _0U=0,_0T=0,_0G=0,_0S=0;_a1 U __=0,_0i=0,_0h=0,_0r=0;_a1 w_u32_t _Ya[2u*P1_S3_ROOT_CAP]A32;_a1 w_u32_t _ZA[P1_CAP_R10_SOL]A32;_a1 w_u32_t g_w7_buf[R41_CAP_W7_ENUM]A32;_a1 w_u64_t _2u[64]A32;_a1 w_u64_t _2v[64]A32;_a1 w_u8_t _2r[64]A32;_a1 U _yf=0;
#if R41_USE_BATCHER
#define R41_CHUNK_CORES (R41_MAX_CORES / R41_CHUNKS_C)
#define R41_MRG_LEN (R41_CHUNK_CORES + R41_BATCH_B)
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#ifndef R41_V4_A3ALU_V10_C_INC
#define R41_V4_A3ALU_V10_C_INC
#ifndef R41_V10_K_SORT
#define R41_V10_K_SORT 24u
#endif
#ifndef R41_V10_USE_LOOP
#define R41_V10_USE_LOOP 0u
#endif
_2g(R41_V10_Z15<=26u,"R41_V10_Z15 must leave >=64 draws/outer for Batcher sub64");
_2g(_yc==24u||_yc==28u||_yc==31u||_yc==32u,
"R41_V10_K_SORT must be in {24,28,31,32}");
#define R41_V10_DRAWS_PER_OUTER (1u << (32u - R41_V10_Z15))
#define R41_V10_SUBS_PER_OUTER  (R41_V10_DRAWS_PER_OUTER / 64u)
#define R41_V10_LO_MASK         ((R41_V10_Z15 == 0u) ? 0u : ((1u << R41_V10_Z15) - 1u))
_a8 _bD{U a4,b4,c4,d4,e4,f4,g4,h4;U w1,w3,c17;}_0F;_a8 _bD{U a15,b15,c15,d15,e15,f15,g15;U a16_base,e16_base,_2t;U c17,c19,w5;U a15_xor_b15,e15_xor_f15;U c_r16,d_r16,c_r17,c_r18;U ch16_lo,maj16_lo;U w6;}_xD;
#define _Q1(x,k) ((x>>k##u)&1u)
#define _H1(s,c,a,b) u32 s=(a)^(b);u32 c=(a)&(b);
#define _qaa U vK=(_bI(4)^1)^_bH(5);U vL=vo^vK;U vM=(_bI(4)^1)&_bH(5);U vN=vo&vK;U vO=vM|vN;U vP=(_bI(5)^1)^_bH(4);U vQ=vL^vP;U vR=(_bI(5)^1)&_bH(4);
#define _qab U yS=(_bI(4)^1)^_bG(5);U yT=vo^yS;U yU=(_bI(4)^1)&_bG(5);U yV=vo&yS;U yW=yU|yV;U yX=(_bI(5)^1)^_bG(4);U yY=yT^yX;U yZ=(_bI(5)^1)&_bG(4);
#define _qac U Au=(_bL(18)^1)&Ak;U Av=Ap&As;U Aw=Au|Av;_H1(Ax,Ay,(Aq^1),At)U Az=(_bI(18)^1)^_bG(19);U AA=(_bI(18)^1)|_bG(19);U AB=(_bI(19)^1)^vp;
#define _qad U yq=_bH(28)^yn;U yr=_bH(28)|yn;_H1(ys,yt,yp,(yq^1))U yu=_bH(29)^vC;U yv=(_bJ(29)^1)^yu;U yw=_bH(29)&vC;U yx=(_bJ(29)^1)&yu;
#define _qae U vt=_bI(25)^vl;U vu=_bL(8)^vh;U vv=_bL(17)^vh;U vx=_bL(28)^vh;U vy=_bL(9)^vj;U vz=_bL(18)^vj;U vA=_bL(29)^vj;U vB=(_bN(29)^1)&_Q1(exf,29);
#define _qaf U xj=(_bI(18)^1)^_bH(19);U xk=vp^xj;U xl=(_bI(18)^1)&_bH(19);U xm=vp&xj;U xo=xl|xm;U xp=(_bI(19)^1)^xi;U xq=xk^xp;U xr=(_bI(19)^1)&xi;
#define _qag U xR=(_bI(23)^1)^_bH(24);U xS=vq^xR;U xT=(_bI(23)^1)&_bH(24);U xU=vq&xR;U xV=xT|xU;U xW=(_bI(24)^1)^xQ;U xX=xS^xW;U xY=(_bI(24)^1)&xQ;
#define _qah U Ag=(_bL(16)^1)^_bG(17);U Ah=vv^Ag;U Ai=(_bL(16)^1)&_bG(17);U Aj=vv&Ag;U Ak=Ai|Aj;U Al=(_bL(17)^1)^Af;U Am=Ah^Al;U An=(_bL(17)^1)&Af;
#define _qai U Bm=(_bI(23)^1)^_bG(24);U Bn=vq^Bm;U Bo=(_bI(23)^1)&_bG(24);U Bp=vq&Bm;U Bq=Bo|Bp;U Br=(_bI(24)^1)^Bl;U Bs=Bn^Br;U Bt=(_bI(24)^1)&Bl;
#define _qaj U BN=(_bL(27)^1)^_bG(28);U BO=vx^BN;U BP=(_bL(27)^1)&_bG(28);U BQ=vx&BN;U BR=BP|BQ;U BS=(_bL(28)^1)^BM;U BT=BO^BS;U BU=(_bL(28)^1)&BM;
#define _qak U BX=_bG(29)^vC;U BY=(_bJ(29)^1)^BX;U BZ=_bG(29)&vC;U D1=(_bJ(29)^1)&BX;U D2=BZ|D1;U D3=(_bL(29)^1)^vA;U D4=vH^D3;U D5=(_bL(29)^1)&vA;
#define _qal U Dg=_bG(30)^vE;U Dh=(_bJ(30)^1)^Dg;U Di=_bG(30)&vE;U Dj=(_bJ(30)^1)&Dg;U Dk=Di|Dj;U Dl=(_bK(30)^1)^vI;U Dm=D2^Dl;U Dn=(_bK(30)^1)&vI;
#define _qam U zn=(_bL(7)^1)^_bG(8);U zo=vu^zn;U zp=(_bL(7)^1)&_bG(8);U zs=vu&zn;U zt=zp|zs;U zu=(_bL(8)^1)^zk;U zw=zo^zu;U zx=(_bL(8)^1)&zk;
#define _qan _H1(wv,ww,wq,(ws^1))U wx=_bH(10)^wu;U wy=_bH(10)|wu;_H1(wz,wA,ww,(wx^1))U wB=_bH(11)^wy;U wC=_bH(11)|wy;
#define _qao _H1(wD,wE,wA,(wB^1))U wF=_bH(12)^wC;U wG=_bH(12)|wC;_H1(wH,wI,wE,(wF^1))U wJ=_bH(13)^wG;U wK=_bH(13)|wG;
#define _qap _H1(wL,wM,wI,(wJ^1))U wN=_bH(14)^wK;U wO=_bH(14)|wK;_H1(wP,wQ,wM,(wN^1))U wR=_bH(15)^wO;U wS=_bH(15)|wO;
#define _qaq _H1(wT,wU,wQ,(wR^1))U wV=_bH(16)^wS;U wW=_bH(16)|wS;_H1(wX,wY,wU,(wV^1))U wZ=_bH(17)^wW;U xa=_bH(17)|wW;
#define _qar U xE=_bH(21)^xy;U xF=_bH(21)|xy;_H1(xG,xH,xD,(xE^1))U xI=_bH(22)^xF;U xJ=_bH(22)|xF;_H1(xK,xL,xH,(xI^1))
#define _qas U yi=_bH(26)^yc;U yj=_bH(26)|yc;_H1(yk,yl,yh,(yi^1))U ym=_bH(27)^yj;U yn=_bH(27)|yj;_H1(yo,yp,yl,(ym^1))
#define _qat U zK=_bG(10)^zE;U zL=_bG(10)|zE;_H1(zM,zN,zJ,(zK^1))U zO=_bG(11)^zL;U zP=_bG(11)|zL;_H1(zQ,zR,zN,(zO^1))
#define _qau U zS=_bG(12)^zP;U zT=_bG(12)|zP;_H1(zU,zV,zR,(zS^1))U zW=_bG(13)^zT;U zX=_bG(13)|zT;_H1(zY,zZ,zV,(zW^1))
#define _qav U A3=_bG(14)^zX;U A4=_bG(14)|zX;_H1(A5,A6,zZ,(A3^1))U A7=_bG(15)^A4;U A8=_bG(15)|A4;_H1(A9,Aa,A6,(A7^1))
#define _qaw U wf=_bH(7)^vY;U wg=_bH(7)|vY;_H1(wh,wj,we,(wf^1))U wn=_bH(8)^wg;U wo=_bH(8)|wg;_H1(wp,wq,wj,(wn^1))
#define _qax U Bc=Ba|Bb;U Bd=_bG(22)^B7;U Be=_bG(22)|B7;_H1(Bf,Bg,Bc,(Bd^1))U Bh=_bG(23)^Be;U Bi=Bg^Bh;U Bj=_bG(23)&Be;
#define _qay U BE=_bG(26)^BA;U BF=_bG(26)|BA;_H1(BG,BH,BD,(BE^1))U BI=_bG(27)^BF;U BJ=BH^BI;U BK=_bG(27)&BF;U BL=BH&BI;
#define _qaz U xs=xk&xp;U xt=xr|xs;U xu=_bH(20)^vs;U xv=(_bI(20)^1)^xu;U xw=_bH(20)&vs;U xx=(_bI(20)^1)&xu;U xy=xw|xx;U xz=xo^xt;
#define _qa0 U xZ=xS&xW;U y2=xY|xZ;U y3=_bH(25)^vt;U y4=(_bI(25)^1)^y3;U y5=_bH(25)&vt;U ya=(_bI(25)^1)&y3;U yc=y5|ya;U yd=xV^y2;
#define _qa1 U yC=yv&yz;U yD=yB|yC;U yE=_bH(30)^vE;U yF=(_bJ(30)^1)^yE;U yG=_bH(30)&vE;U yH=(_bJ(30)^1)&yE;U yI=yG|yH;U yJ=yy^yD;
#define _qa2 U AL=AJ|AK;_H1(AM,AN,AC,AH)U AO=_bG(20)^vs;U AP=_bG(20)|vs;U AQ=(_bI(20)^1)^AA;U AR=AF^AQ;U AS=(_bI(20)^1)&AA;
#define _qa3 U Bu=Bn&Br;U Bv=Bt|Bu;U Bw=_bG(25)^vt;U Bx=(_bI(25)^1)^Bw;U By=_bG(25)&vt;U Bz=(_bI(25)^1)&Bw;U BA=By|Bz;U BB=Bq^Bv;
#define _qa4 U z0=yT&yX;U z2=yZ|z0;U z3=_bG(6)^vr;U z4=(_bI(6)^1)^z3;U z5=_bG(6)&vr;U z6=(_bI(6)^1)&z3;U z7=z5|z6;U z8=yW^z2;
#define _qa5 U Du=Dh&Dm;U Dv=Dq&Ds;U Dw=Du|Dv;U Dx=_bG(31)^vG;U Dy=(_bJ(31)^1)^Dx;U Dz=(_bK(31)^1)^vJ;U DA=Dk^Dz;U DB=Dp^Dr;
#define _qa6 U vo=(_bN(30)^1)&_Q1(exf,30);U vp=_Q1(f15,30)^vo;U vq=_Q1(exf,31)&v5;U vr=_Q1(f15,31)^vq;U vs=_bM(29)&_Q1(axb,29);U vt=(_bM(30)^1)&_Q1(axb,30);U vu=_Q1(axb,31)&v4;U vv=(_bI(5)^1)^_bH(6);
#define _qa7 U Ay=(_bJ(29)^1)^Ax;U Az=_bG(29)&vl;U AA=(_bJ(29)^1)&Ax;U AB=Az|AA;U AC=(_bL(28)^1)^vj;U AD=(_bL(29)^1)^AC;U AE=(_bL(28)^1)&vj;U AF=(_bL(29)^1)&AC;
#define _qa8 U vC=_Q1(f15,29)^vB;U vD=_Q1(exf,30)&(vb^1);U vE=_Q1(f15,30)^vD;U vF=_Q1(exf,31)&vd;U vG=_Q1(f15,31)^vF;U vH=(_bM(29)^1)&_Q1(axb,29);U vI=_Q1(axb,30)&(v4^1);U vJ=_Q1(axb,31)&va;
#define _qa9 U yi=(_bI(5)^1)^_bG(6);U yj=vd^yi;U yk=(_bI(5)^1)&_bG(6);U yl=vd&yi;U ym=yk|yl;U yn=(_bI(6)^1)^_bG(5);U yo=yj^yn;U yp=(_bI(6)^1)&_bG(5);
#define _qba U vh=_bM(30)^(v4^1);U vj=_bM(31)^va;U vk=_bN(30)^(vb^1);U vl=_bN(31)^vd;U vo=_bI(5)^vk;U vp=_bI(19)^vk;U vq=_bI(24)^vk;U vr=_bI(6)^vl;
#define _qbb U vC=_Q1(f15,29)^vB;U vD=_Q1(exf,30)&vb;U vE=_Q1(f15,30)^vD;U vF=_Q1(exf,31)&vd;U vG=_Q1(f15,31)^vF;U vH=(_bM(29)^1)&_Q1(axb,29);U vI=_Q1(axb,30)&v4;U vJ=_Q1(axb,31)&va;
#define _qbc U xJ=_bH(28)^xG;U xK=_bH(28)|xG;_H1(xL,xM,xI,(xJ^1))U xN=_bH(29)^vl;U xO=(_bJ(29)^1)^xN;U xP=_bH(29)&vl;U xQ=(_bJ(29)^1)&xN;
#define _qbd U wO=(_bI(19)^1)^_bH(20);U wP=ve^wO;U wQ=(_bI(19)^1)&_bH(20);U wR=ve&wO;U wS=wQ|wR;U wT=(_bI(20)^1)^wN;U wU=wP^wT;U wV=(_bI(20)^1)&wN;
#define _qbe U xr=(_bI(24)^1)^_bH(25);U xs=vf^xr;U xt=(_bI(24)^1)&_bH(25);U xu=vf&xr;U xv=xt|xu;U xw=(_bI(25)^1)^xq;U xx=xs^xw;U xy=(_bI(25)^1)&xq;
#define _qbf U zo=(_bL(17)^1)^_bG(18);U zp=vh^zo;U zs=(_bL(17)^1)&_bG(18);U zt=vh&zo;U zu=zs|zt;U zw=(_bL(18)^1)^zn;U zx=zp^zw;U zy=(_bL(18)^1)&zn;
#define _qbg U zG=(_bI(19)^1)^_bG(20);U zH=ve^zG;U zI=(_bI(19)^1)&_bG(20);U zJ=ve&zG;U zK=zI|zJ;U zL=(_bI(20)^1)^zF;U zM=zH^zL;U zN=(_bI(20)^1)&zF;
#define _qbh U Aa=(_bI(24)^1)^_bG(25);U Ab=vf^Aa;U Ac=(_bI(24)^1)&_bG(25);U Ad=vf&Aa;U Ae=Ac|Ad;U Af=(_bI(25)^1)^A9;U Ag=Ab^Af;U Ah=(_bI(25)^1)&A9;
#define _qbi U AS=_bG(30)^vp;U AT=(_bJ(30)^1)^AS;U AU=_bG(30)&vp;U AV=(_bJ(30)^1)&AS;U AW=AU|AV;U AX=(_bK(30)^1)^vt;U AY=AB^AX;U AZ=(_bK(30)^1)&vt;
#define _qbj U vc=_bN(31)^v5;U vd=_bI(6)^vc;U ve=_bI(20)^vc;U vf=_bI(25)^vc;U vg=_bL(9)^vb;U vh=_bL(18)^vb;U vj=_bL(29)^vb;U vk=_bN(29)&_Q1(exf,29);
#define _qbk U vh=_bM(30)^v4;U vj=_bM(31)^va;U vk=_bN(30)^vb;U vl=_bN(31)^vd;U vo=_bI(5)^vk;U vp=_bI(19)^vk;U vq=_bI(24)^vk;U vr=_bI(6)^vl;
#define _qbl U yB=(_bL(8)^1)^_bG(9);U yC=vg^yB;U yD=(_bL(8)^1)&_bG(9);U yE=vg&yB;U yF=yD|yE;U yG=(_bL(9)^1)^yA;U yH=yC^yG;U yI=(_bL(9)^1)&yA;
#define _qbm U vB=(_bI(6)^1)^_bH(5);U vC=vx^vB;U vD=(_bI(6)^1)&_bH(5);U vE=vx&vB;U vF=vD|vE;U vG=_bH(7)^vA;U vH=_bH(7)|vA;U vI=vF^(vG^1);
#define _qbn _H1(vQ,vR,vN,(vO^1))U vS=_bH(10)^vP;U vT=_bH(10)|vP;_H1(vU,vV,vR,(vS^1))U vW=_bH(11)^vT;U vX=_bH(11)|vT;
#define _qbo _H1(vY,vZ,vV,(vW^1))U wa=_bH(12)^vX;U wc=_bH(12)|vX;_H1(wd,we,vZ,(wa^1))U wf=_bH(13)^wc;U wg=_bH(13)|wc;
#define _qbp _H1(wh,wj,we,(wf^1))U wn=_bH(14)^wg;U wo=_bH(14)|wg;_H1(wp,wq,wj,(wn^1))U ws=_bH(15)^wo;U wu=_bH(15)|wo;
#define _qbq _H1(wv,ww,wq,(ws^1))U wx=_bH(16)^wu;U wy=_bH(16)|wu;_H1(wz,wA,ww,(wx^1))U wB=_bH(17)^wy;U wC=_bH(17)|wy;
#define _qbr U wY=_bH(21)^wS;U wZ=_bH(21)|wS;_H1(xa,xc,wX,(wY^1))U xd=_bH(22)^wZ;U xe=_bH(22)|wZ;_H1(xf,xg,xc,(xd^1))
#define _qbs U xB=_bH(26)^xv;U xC=_bH(26)|xv;_H1(xD,xE,xA,(xB^1))U xF=_bH(27)^xC;U xG=_bH(27)|xC;_H1(xH,xI,xE,(xF^1))
#define _qbt U yL=_bG(10)^yF;U yM=_bG(10)|yF;_H1(yN,yO,yK,(yL^1))U yP=_bG(11)^yM;U yQ=_bG(11)|yM;_H1(yR,yS,yO,(yP^1))
#define _qbu U yT=_bG(12)^yQ;U yU=_bG(12)|yQ;_H1(yV,yW,yS,(yT^1))U yX=_bG(13)^yU;U yY=_bG(13)|yU;_H1(yZ,z0,yW,(yX^1))
#define _qbv U z2=_bG(14)^yY;U z3=_bG(14)|yY;_H1(z4,z5,z0,(z2^1))U z6=_bG(15)^z3;U z7=_bG(15)|z3;_H1(z8,z9,z5,(z6^1))
#define _qbw U zQ=_bG(21)^zK;U zR=_bG(21)|zK;_H1(zS,zT,zP,(zQ^1))U zU=_bG(22)^zR;U zV=_bG(22)|zR;_H1(zW,zX,zT,(zU^1))
#define _qbx U Ak=_bG(26)^Ae;U Al=_bG(26)|Ae;_H1(Am,An,Aj,(Ak^1))U Ao=_bG(27)^Al;U Ap=_bG(27)|Al;_H1(Aq,Ar,An,(Ao^1))
#define _qby U wE=wA&(wB^1);U wF=_bH(18)^wC;U wG=_bH(18)|wC;_H1(wH,wI,wE,(wF^1))U wJ=_bH(19)^wG;U wK=wI^wJ;U wL=_bH(19)&wG;
#define _qbz U xh=_bH(23)^xe;U xi=_bH(23)|xe;_H1(xj,xk,xg,(xh^1))U xl=_bH(24)^xi;U xm=xk^xl;U xo=_bH(24)&xi;U xp=xk&xl;
#define _qb0 U za=_bG(16)^z7;U zc=_bG(16)|z7;_H1(zd,ze,z9,(za^1))U zf=_bG(17)^zc;U zg=ze^zf;U zh=_bG(17)&zc;U zk=ze&zf;
#define _qb1 U zY=_bG(23)^zV;U zZ=_bG(23)|zV;_H1(A3,A4,zX,(zY^1))U A5=_bG(24)^zZ;U A6=A4^A5;U A7=_bG(24)&zZ;U A8=A4&A5;
#define _qb2 U xV=xO&xS;U xW=xU|xV;U xX=_bH(30)^vp;U xY=(_bJ(30)^1)^xX;U xZ=_bH(30)&vp;U y2=(_bJ(30)^1)&xX;U y3=xZ|y2;U y4=xR^xW;
#define _qb3 U yr=yp|yq;U ys=_bG(7)^ym;U yt=_bG(7)|ym;_H1(yu,yv,yr,(ys^1))U yw=_bG(8)^yt;U yx=yv^yw;U yy=_bG(8)&yt;
#define _qb4 U Ba=AT&AY;U Bb=B5&B8;U Bc=Ba|Bb;U Bd=_bG(31)^vr;U Be=(_bJ(31)^1)^Bd;U Bf=(_bK(31)^1)^vu;U Bg=AW^Bf;U Bh=B3^B7;
#define _qb5 U vS=vL&vP;U vT=vR|vS;U vU=_bH(6)^vr;U vV=(_bI(6)^1)^vU;U vW=_bH(6)&vr;U vX=(_bI(6)^1)&vU;
#define _qb6 U zy=zo&zu;U zz=zx|zy;U zA=_bG(9)^vy;U zB=(_bL(9)^1)^zA;U zC=_bG(9)&vy;U zD=(_bL(9)^1)&zA;
#define _qb7 U Ao=Ah&Al;U Ap=An|Ao;U Aq=_bG(18)^vz;U Ar=_bG(18)|vz;U As=(_bL(18)^1)^Ak;U At=Ap^As;
#define _qb8 _H1(xc,xd,wY,(wZ^1))U xe=_bH(18)^xa;U xf=xd^xe;U xg=_bH(18)&xa;U xh=xd&xe;
#define _qb9 U vK=_bH(8)^vH;U vL=_bH(8)|vH;_H1(vM,vN,vJ,(vK^1))U vO=_bH(9)^vL;U vP=_bH(9)|vL;
#define _qca U As=_bG(28)^Ap;U At=Ar^As;U Au=_bG(28)&Ap;U Av=Ar&As;U Aw=Au|Av;U Ax=_bG(29)^vl;
#define _qcb U zz=zp&zw;U zA=zy|zz;U zB=_bG(19)^zu;U zC=zA^zB;U zD=_bG(19)&zu;U zE=zA&zB;
#define _qcc U D7=D5|D6;U D8=(_bK(29)^1)^BR;U D9=BW^D8;U Da=(_bK(29)^1)&BR;
#define _qcd U yO=_bH(31)^vG;U yP=(_bJ(31)^1)^yO;U yQ=yI^yN;U yR=yP^yQ;
#define _qce U xM=_bH(23)^xJ;U xN=xL^xM;U xO=_bH(23)&xJ;U xP=xL&xM;
#define _qcf U Ab=_bG(16)^A8;U Ac=Aa^Ab;U Ad=_bG(16)&A8;U Ae=Aa&Ab;
#define _qcg U B3=AR&AW;U B4=_bG(21)^AP;U B5=AU^B4;U B6=_bG(21)&AP;
#define _qch U ze=_bG(7)^z7;U zf=zd^ze;U zg=_bG(7)&z7;U zh=zd&ze;
#define _qci U AC=Ar^AB;U AD=(_bI(19)^1)&vp;U AE=Ar&AB;U AF=AD|AE;
#define _qcj U xA=xv^xz;U xB=xo&xt;U xC=xv&xz;U xD=xB|xC;
#define _qck U AG=AE|AF;U AH=(_bK(29)^1)^vs;U AJ=Aw^AH;U AK=(_bK(29)^1)&vs;
#define _qcl U ye=_bH(31)^vr;U yf=(_bJ(31)^1)^ye;U yg=y3^yd;U yh=yf^yg;
#define _qcm U vx=vd^vv;U vy=(_bI(5)^1)&_bH(6);U vz=vd&vv;U vA=vy|vz;
#define _qcn U Dd=BY&D4;U De=D9&Db;U Df=Dd|De;
#define _qco U AP=Ay&AD;U AQ=AJ&AN;U AR=AP|AQ;
#define _qcp U ws=_bH(9)^wo;U wu=_bH(9)|wo;
#define _qcq U wd=vV&vZ;U we=wc|wd;
#define _qcr U Ba=AZ&B3;U Bb=B5&B8;
#define _qcs U Bk=Bg&Bh;U Bl=Bj|Bk;
#define _qct U BV=BO&BS;U BW=BU|BV;
#define _qcu U v4=_bM(29)^_bM(30);U v5=_bM(29)&_bM(30);
#define _qcv U vb=_bN(29)^_bN(30);U vc=_bN(29)&_bN(30);
#define _qcw U ve=_bO(29)^_bO(30);U vf=_bO(29)&_bO(30);
#define _qcx U v4=_bM(29)^_bM(30);U v5=_bM(29)|_bM(30);
#define _qcy U vb=_bN(29)^_bN(30);U vc=_bN(29)|_bN(30);
#define _qcz U ve=_bO(29)^_bO(30);U vf=_bO(29)|_bO(30);
#define _qc0 U vs=_bI(20)^vl;
#define _qc1 U xQ=xO|xP;
#define _qc2 U xi=xg|xh;
#define _qc3 U zk=zg|zh;
#define _qc4 U zE=zC|zD;
#define _qc5 U zJ=zH|zI;
#define _qc6 U Af=Ad|Ae;
#define _qc7 U BM=BK|BL;
#define _qc8 U D6=vH&D3;
#define _qc9 U Do=D2&Dl;
typedef U csp_u32;
#ifndef R41V3_Z16W14_H
#define R41V3_Z16W14_H
#include <stdint.h>
typedef uint8_t  _q4u8;
typedef uint32_t _q4u32;
#ifndef R41W14_AI
#if defined(__GNUC__) || defined(__clang__)
#define R41W14_AI static __inline__ __attribute__((always_inline))
#else
#define R41W14_AI static __inline__
#endif
#endif
#ifdef DC7_PROP_COUNT_GATES
static uint64_t g_dc7p_and = 0ULL;
static uint64_t g_dc7p_xor = 0ULL;
#define R41W14_GA(n) (g_dc7p_and += (uint64_t)(n))
#define R41W14_GX(n) (g_dc7p_xor += (uint64_t)(n))
#else
#define R41W14_GA(n) ((void)0)
#define R41W14_GX(n) ((void)0)
#endif
#define R41V3_Z16W14_W15_LO_FREE 0x020100ffu
#define R41V3_Z16W14_W14_MASK    0xffffc000u
#define R41W14_M_W17   0x003f7f80u
#define R41W14_M_W19   0xfff00fc0u
#define R41W14_M_W21   0x07cfffffu
R41W14_AI _q4u32 _q4rr(_q4u32 x,_q4u32 n){return (x>>n)|(x<<(32u-n));}
R41W14_AI _q4u32 _q4S0(_q4u32 x){R41W14_GX(64u);return _q4rr(x,2u)^_q4rr(x,13u)^_q4rr(x,22u);}
R41W14_AI _q4u32 _q4S1(_q4u32 x){R41W14_GX(64u);return _q4rr(x,6u)^_q4rr(x,11u)^_q4rr(x,25u);}
R41W14_AI _q4u32 _q4s0(_q4u32 x){R41W14_GX(61u);return _q4rr(x,7u)^_q4rr(x,18u)^(x>>3u);}
R41W14_AI _q4u32 _q4s1(_q4u32 x){R41W14_GX(54u);return _q4rr(x,17u)^_q4rr(x,19u)^(x>>10u);}
R41W14_AI _q4u32 _q4ch(_q4u32 e,_q4u32 f,_q4u32 g){R41W14_GA(32u);R41W14_GX(64u);return g^(e&(f^g));}
R41W14_AI _q4u32 _q4chx(_q4u32 e,_q4u32 g,_q4u32 xef){R41W14_GA(32u);R41W14_GX(32u);return g^(e&xef);}
R41W14_AI _q4u32 _q4maj_x(_q4u32 a,_q4u32 b,_q4u32 xbc,_q4u32 *xn){R41W14_GA(32u);R41W14_GX(64u);_q4u32 t=a^b;*xn=t;return b^(t&xbc);}
R41W14_AI void _q4fa1(_q4u32 a,_q4u32 b,_q4u32 c,_q4u32 *s,_q4u32 *co){R41W14_GA(1u);R41W14_GX(4u);_q4u32 t=a^b;*s=t^c;*co=a^(t&(a^c));}
R41W14_AI void _q4ha1(_q4u32 a,_q4u32 b,_q4u32 *s,_q4u32 *co){R41W14_GA(1u);R41W14_GX(1u);*s=a^b;*co=a&b;}
R41W14_AI void _q4csa32(_q4u32 a,_q4u32 b,_q4u32 c,_q4u32 *s,_q4u32 *co){R41W14_GA(31u);R41W14_GX(126u);_q4u32 t=a^b;*s=t^c;*co=(a^(t&(a^c)))<<1u;}
R41W14_AI void _q4csa32_c0z(_q4u32 a,_q4u32 b,_q4u32 c,_q4u32 *s,_q4u32 *co){R41W14_GA(31u);R41W14_GX(123u);_q4u32 t=a^b;*s=t^c;*co=(a^(t&(a^c)))<<1u;}
R41W14_AI _q4u32 _q4sub32(_q4u32 a,_q4u32 b){R41W14_GA(31u);R41W14_GX(126u);return a-b;}
R41W14_AI _q4u32 _q4add32(_q4u32 a,_q4u32 b){R41W14_GA(31u);R41W14_GX(123u);return a+b;}
R41W14_AI _q4u32 _q4add32_lsb0(_q4u32 a,_q4u32 b){R41W14_GA(30u);R41W14_GX(119u);return a+b;}
R41W14_AI _q4u32 _q4add3v(_q4u32 a,_q4u32 b,_q4u32 c){_q4u32 s,co;_q4csa32(a,b,c,&s,&co);return _q4add32_lsb0(s,co);}

R41W14_AI _q4u32 _q4add3_k_c(_q4u32 a,_q4u32 b,_q4u32 c,_q4u32 kv){_q4u32 s0,c0,s1,c1,t=a^b;R41W14_GA(31u);R41W14_GX(32u);s0=t^kv;c0=((a&b)|(kv&t))<<1u;_q4csa32_c0z(s0,c,c0,&s1,&c1);return _q4add32_lsb0(s1,c1);}
static _q4u32 _q4add4_k_sp(_q4u32 a,_q4u32 b,_q4u32 c,_q4u32 wk,_q4u32 kv,_q4u32 wm){
_q4u32 out=0u,c0=0u,c1=0u,c2=0u,c3=0u,nc=0u,i;
for(i=0u;i<32u;i++){
_q4u32 v0=(a>>i)&1u,v1=(b>>i)&1u,v2=(c>>i)&1u,v3=0u,v4=0u,v5=0u,v6=0u,v7=0u,nv=3u,hk=(kv>>i)&1u;
_q4u32 oc0=0u,oc1=0u,oc2=0u,oc3=0u,onc=0u,sm,co;
if((wm>>i)&1u){v3=(wk>>i)&1u;nv=4u;}
if(nc>=1u){if(nv==3u)v3=c0;else v4=c0;nv++;}
if(nc>=2u){if(nv==4u)v4=c1;else v5=c1;nv++;}
if(nc>=3u){if(nv==5u)v5=c2;else v6=c2;nv++;}
if(nc>=4u){if(nv==6u)v6=c3;else v7=c3;nv++;}
#define _R41P(x) do{if(onc==0u)oc0=(x);else if(onc==1u)oc1=(x);else if(onc==2u)oc2=(x);else oc3=(x);onc++;}while(0)
while(nv+(hk?1u:0u)>=3u){
if(hk){
_q4u32 x,y;
if(nv==8u){x=v7;y=v6;}else if(nv==7u){x=v6;y=v5;}else if(nv==6u){x=v5;y=v4;}
else if(nv==5u){x=v4;y=v3;}else if(nv==4u){x=v3;y=v2;}else if(nv==3u){x=v2;y=v1;}else{x=v1;y=v0;}
if(i==31u){R41W14_GX(1u);sm=x^y^1u;}else{R41W14_GA(1u);R41W14_GX(1u);sm=x^y^1u;co=x|y;_R41P(co);}
nv-=2u;hk=0u;
if(nv==0u)v0=sm;else if(nv==1u)v1=sm;else if(nv==2u)v2=sm;else if(nv==3u)v3=sm;else if(nv==4u)v4=sm;else if(nv==5u)v5=sm;else v6=sm;
nv++;
}else{
_q4u32 x,y,z;
if(nv==8u){x=v7;y=v6;z=v5;}else if(nv==7u){x=v6;y=v5;z=v4;}else if(nv==6u){x=v5;y=v4;z=v3;}
else if(nv==5u){x=v4;y=v3;z=v2;}else if(nv==4u){x=v3;y=v2;z=v1;}else{x=v2;y=v1;z=v0;}
if(i==31u){R41W14_GX(2u);sm=x^y^z;}else{_q4fa1(x,y,z,&sm,&co);_R41P(co);}
nv-=3u;
if(nv==0u)v0=sm;else if(nv==1u)v1=sm;else if(nv==2u)v2=sm;else if(nv==3u)v3=sm;else if(nv==4u)v4=sm;else v5=sm;
nv++;
}
}
if(nv+hk==2u){
if(hk){sm=v0^1u;if(i<31u)_R41P(v0);}
else if(i==31u){R41W14_GX(1u);sm=v0^v1;}
else{_q4ha1(v0,v1,&sm,&co);_R41P(co);}
out|=sm<<i;
}else out|=(hk?1u:v0)<<i;
#undef _R41P
c0=oc0;c1=oc1;c2=oc2;c3=oc3;nc=onc;
}
return out;
}
static _q4u32 _q4add3_sp(_q4u32 a,_q4u32 b,_q4u32 wk,_q4u32 wm){
_q4u32 out=0u,c0=0u,c1=0u,c2=0u,nc=0u,i;
for(i=0u;i<32u;i++){
_q4u32 v0=(a>>i)&1u,v1=(b>>i)&1u,v2=0u,v3=0u,v4=0u,v5=0u,nv=2u;
_q4u32 oc0=0u,oc1=0u,oc2=0u,onc=0u,sm,co;
if((wm>>i)&1u){v2=(wk>>i)&1u;nv=3u;}
if(nc>=1u){if(nv==2u)v2=c0;else v3=c0;nv++;}
if(nc>=2u){if(nv==3u)v3=c1;else v4=c1;nv++;}
if(nc>=3u){if(nv==4u)v4=c2;else v5=c2;nv++;}
#define _R41P(x) do{if(onc==0u)oc0=(x);else if(onc==1u)oc1=(x);else oc2=(x);onc++;}while(0)
while(nv>=3u){
_q4u32 x,y,z;
if(nv==6u){x=v5;y=v4;z=v3;}else if(nv==5u){x=v4;y=v3;z=v2;}else if(nv==4u){x=v3;y=v2;z=v1;}else{x=v2;y=v1;z=v0;}
if(i==31u){R41W14_GX(2u);sm=x^y^z;}else{_q4fa1(x,y,z,&sm,&co);_R41P(co);}
nv-=3u;if(nv==0u)v0=sm;else if(nv==1u)v1=sm;else if(nv==2u)v2=sm;else v3=sm;nv++;
}
if(nv==2u){
if(i==31u){R41W14_GX(1u);sm=v0^v1;}else{_q4ha1(v0,v1,&sm,&co);_R41P(co);}
out|=sm<<i;
}else out|=v0<<i;
#undef _R41P
c0=oc0;c1=oc1;c2=oc2;nc=onc;
}
return out;
}
static _q4u32 _q4add6_k_r39(_q4u32 v0,_q4u32 v1,_q4u32 v2,_q4u32 v3,_q4u32 v4,_q4u32 v5){
const _q4u32 kv=0x92722c85u;
_q4u32 out=0u,c0=0u,c1=0u,c2=0u,c3=0u,c4=0u,c5=0u,c6=0u,c7=0u,c8=0u,c9=0u,c10=0u,c11=0u,nc=0u,i;
for(i=0u;i<32u;i++){
_q4u32 w0=0u,w1=0u,w2=0u,w3=0u,w4=0u,w5=0u,w6=0u,w7=0u,w8=0u,w9=0u,w10=0u,w11=0u,w12=0u,nv=6u,hk=(kv>>i)&1u;
_q4u32 oc0=0u,oc1=0u,oc2=0u,oc3=0u,oc4=0u,oc5=0u,oc6=0u,oc7=0u,oc8=0u,oc9=0u,oc10=0u,oc11=0u,onc=0u,sm,co;
w0=(v0>>i)&1u;
w1=(v1>>i)&1u;
w2=(v2>>i)&1u;
w3=(v3>>i)&1u;
w4=(v4>>i)&1u;
w5=(v5>>i)&1u;
#define _R41AP(vl) do{if(nv==6u)w6=(vl);else if(nv==7u)w7=(vl);else if(nv==8u)w8=(vl);else if(nv==9u)w9=(vl);else if(nv==10u)w10=(vl);else if(nv==11u)w11=(vl);else w12=(vl);nv++;}while(0)
if(nc>=1u)_R41AP(c0);
if(nc>=2u)_R41AP(c1);
if(nc>=3u)_R41AP(c2);
if(nc>=4u)_R41AP(c3);
if(nc>=5u)_R41AP(c4);
if(nc>=6u)_R41AP(c5);
if(nc>=7u)_R41AP(c6);
if(nc>=8u)_R41AP(c7);
if(nc>=9u)_R41AP(c8);
if(nc>=10u)_R41AP(c9);
if(nc>=11u)_R41AP(c10);
if(nc>=12u)_R41AP(c11);
#undef _R41AP
#define _R41PH(x) do{if(onc==0u)oc0=(x);else if(onc==1u)oc1=(x);else if(onc==2u)oc2=(x);else if(onc==3u)oc3=(x);else if(onc==4u)oc4=(x);else if(onc==5u)oc5=(x);else if(onc==6u)oc6=(x);else if(onc==7u)oc7=(x);else if(onc==8u)oc8=(x);else if(onc==9u)oc9=(x);else if(onc==10u)oc10=(x);else oc11=(x);onc++;}while(0)
#define _R41RD(q) ((q)==0u?w0:(q)==1u?w1:(q)==2u?w2:(q)==3u?w3:(q)==4u?w4:(q)==5u?w5:(q)==6u?w6:(q)==7u?w7:(q)==8u?w8:(q)==9u?w9:(q)==10u?w10:(q)==11u?w11:w12)
#define _R41WR(q,vl) do{_q4u32 _ii=(q),_vv=(vl);if(_ii==0u)w0=_vv;else if(_ii==1u)w1=_vv;else if(_ii==2u)w2=_vv;else if(_ii==3u)w3=_vv;else if(_ii==4u)w4=_vv;else if(_ii==5u)w5=_vv;else if(_ii==6u)w6=_vv;else if(_ii==7u)w7=_vv;else if(_ii==8u)w8=_vv;else if(_ii==9u)w9=_vv;else if(_ii==10u)w10=_vv;else if(_ii==11u)w11=_vv;else w12=_vv;}while(0)
while(nv+(hk?1u:0u)>=3u){
if(hk){_q4u32 x=_R41RD(nv-1u),y=_R41RD(nv-2u);if(i==31u){R41W14_GX(1u);sm=x^y^1u;}else{R41W14_GA(1u);R41W14_GX(1u);sm=x^y^1u;co=x|y;_R41PH(co);}nv-=2u;hk=0u;_R41WR(nv,sm);nv++;}
else{_q4u32 x=_R41RD(nv-1u),y=_R41RD(nv-2u),z=_R41RD(nv-3u);if(i==31u){R41W14_GX(2u);sm=x^y^z;}else{_q4fa1(x,y,z,&sm,&co);_R41PH(co);}nv-=3u;_R41WR(nv,sm);nv++;}
}
if(nv+hk==2u){if(hk){sm=w0^1u;if(i<31u)_R41PH(w0);}else if(i==31u){R41W14_GX(1u);sm=w0^w1;}else{_q4ha1(w0,w1,&sm,&co);_R41PH(co);}out|=sm<<i;}else out|=(hk?1u:w0)<<i;
#undef _R41RD
#undef _R41WR
#undef _R41PH
c0=oc0;c1=oc1;c2=oc2;c3=oc3;c4=oc4;c5=oc5;c6=oc6;c7=oc7;c8=oc8;c9=oc9;c10=oc10;c11=oc11;nc=onc;
}
return out;
}
static _q4u32 _q4add9_sp_a40f23(_q4u32 v0,_q4u32 v1,_q4u32 v2,_q4u32 v3,_q4u32 v4,_q4u32 v5,_q4u32 v6,_q4u32 s0w25,_q4u32 w24){
const _q4u32 m0=0x007fffffu;
const _q4u32 m1=0x007fff80u;
_q4u32 out=0u,c0=0u,c1=0u,c2=0u,c3=0u,c4=0u,c5=0u,c6=0u,c7=0u,c8=0u,c9=0u,c10=0u,c11=0u,c12=0u,c13=0u,c14=0u,c15=0u,c16=0u,nc=0u,i;
for(i=0u;i<23u;i++){
_q4u32 w0=0u,w1=0u,w2=0u,w3=0u,w4=0u,w5=0u,w6=0u,w7=0u,w8=0u,w9=0u,w10=0u,w11=0u,w12=0u,w13=0u,w14=0u,w15=0u,w16=0u,w17=0u,nv=7u,hk=0u;
_q4u32 oc0=0u,oc1=0u,oc2=0u,oc3=0u,oc4=0u,oc5=0u,oc6=0u,oc7=0u,oc8=0u,oc9=0u,oc10=0u,oc11=0u,oc12=0u,oc13=0u,oc14=0u,oc15=0u,oc16=0u,onc=0u,sm,co;
w0=(v0>>i)&1u;
w1=(v1>>i)&1u;
w2=(v2>>i)&1u;
w3=(v3>>i)&1u;
w4=(v4>>i)&1u;
w5=(v5>>i)&1u;
w6=(v6>>i)&1u;
#define _R41AP(vl) do{if(nv==7u)w7=(vl);else if(nv==8u)w8=(vl);else if(nv==9u)w9=(vl);else if(nv==10u)w10=(vl);else if(nv==11u)w11=(vl);else if(nv==12u)w12=(vl);else if(nv==13u)w13=(vl);else if(nv==14u)w14=(vl);else if(nv==15u)w15=(vl);else if(nv==16u)w16=(vl);else w17=(vl);nv++;}while(0)
if((m0>>i)&1u)_R41AP((s0w25>>i)&1u);
if((m1>>i)&1u)_R41AP((w24>>i)&1u);
if(nc>=1u)_R41AP(c0);
if(nc>=2u)_R41AP(c1);
if(nc>=3u)_R41AP(c2);
if(nc>=4u)_R41AP(c3);
if(nc>=5u)_R41AP(c4);
if(nc>=6u)_R41AP(c5);
if(nc>=7u)_R41AP(c6);
if(nc>=8u)_R41AP(c7);
if(nc>=9u)_R41AP(c8);
if(nc>=10u)_R41AP(c9);
if(nc>=11u)_R41AP(c10);
if(nc>=12u)_R41AP(c11);
if(nc>=13u)_R41AP(c12);
if(nc>=14u)_R41AP(c13);
if(nc>=15u)_R41AP(c14);
if(nc>=16u)_R41AP(c15);
if(nc>=17u)_R41AP(c16);
#undef _R41AP
#define _R41PH(x) do{if(onc==0u)oc0=(x);else if(onc==1u)oc1=(x);else if(onc==2u)oc2=(x);else if(onc==3u)oc3=(x);else if(onc==4u)oc4=(x);else if(onc==5u)oc5=(x);else if(onc==6u)oc6=(x);else if(onc==7u)oc7=(x);else if(onc==8u)oc8=(x);else if(onc==9u)oc9=(x);else if(onc==10u)oc10=(x);else if(onc==11u)oc11=(x);else if(onc==12u)oc12=(x);else if(onc==13u)oc13=(x);else if(onc==14u)oc14=(x);else if(onc==15u)oc15=(x);else oc16=(x);onc++;}while(0)
#define _R41RD(q) ((q)==0u?w0:(q)==1u?w1:(q)==2u?w2:(q)==3u?w3:(q)==4u?w4:(q)==5u?w5:(q)==6u?w6:(q)==7u?w7:(q)==8u?w8:(q)==9u?w9:(q)==10u?w10:(q)==11u?w11:(q)==12u?w12:(q)==13u?w13:(q)==14u?w14:(q)==15u?w15:(q)==16u?w16:w17)
#define _R41WR(q,vl) do{_q4u32 _ii=(q),_vv=(vl);if(_ii==0u)w0=_vv;else if(_ii==1u)w1=_vv;else if(_ii==2u)w2=_vv;else if(_ii==3u)w3=_vv;else if(_ii==4u)w4=_vv;else if(_ii==5u)w5=_vv;else if(_ii==6u)w6=_vv;else if(_ii==7u)w7=_vv;else if(_ii==8u)w8=_vv;else if(_ii==9u)w9=_vv;else if(_ii==10u)w10=_vv;else if(_ii==11u)w11=_vv;else if(_ii==12u)w12=_vv;else if(_ii==13u)w13=_vv;else if(_ii==14u)w14=_vv;else if(_ii==15u)w15=_vv;else if(_ii==16u)w16=_vv;else w17=_vv;}while(0)
while(nv+(hk?1u:0u)>=3u){
_q4u32 x=_R41RD(nv-1u),y=_R41RD(nv-2u),z=_R41RD(nv-3u);if(i==22u){R41W14_GX(2u);sm=x^y^z;}else{_q4fa1(x,y,z,&sm,&co);_R41PH(co);}nv-=3u;_R41WR(nv,sm);nv++;
}
if(nv==2u){if(i==22u){R41W14_GX(1u);sm=w0^w1;}else{_q4ha1(w0,w1,&sm,&co);_R41PH(co);}out|=sm<<i;}else out|=w0<<i;
#undef _R41RD
#undef _R41WR
#undef _R41PH
c0=oc0;c1=oc1;c2=oc2;c3=oc3;c4=oc4;c5=oc5;c6=oc6;c7=oc7;c8=oc8;c9=oc9;c10=oc10;c11=oc11;c12=oc12;c13=oc13;c14=oc14;c15=oc15;c16=oc16;nc=onc;
}
return out;
}
static _q4u32 _q4add2_bm(_q4u32 a,_q4u32 b,_q4u32 bm){
_q4u32 out=0u,c=0u,cnz=0u,i;
for(i=0u;i<32u;i++){
_q4u32 ai=(a>>i)&1u,hb=(bm>>i)&1u,bi=hb?((b>>i)&1u):0u,si,co;
if(!hb&&!cnz){si=ai;co=0u;}
else if(!hb){if(i==31u){R41W14_GX(1u);si=ai^c;co=0u;}else _q4ha1(ai,c,&si,&co);}
else if(!cnz){if(i==31u){R41W14_GX(1u);si=ai^bi;co=0u;}else{_q4ha1(ai,bi,&si,&co);cnz=1u;}}
else{if(i==31u){R41W14_GX(2u);si=ai^bi^c;co=0u;}else _q4fa1(ai,bi,c,&si,&co);}
out|=si<<i;c=co;
}
return out;
}
static _q4u32 _q4add2_lo(_q4u32 a,_q4u32 w_lo){
_q4u32 out=0u,c=0u,i;
for(i=0u;i<32u;i++){
_q4u32 ai=(a>>i)&1u,si,co;
if(i==0u)_q4ha1(ai,w_lo&1u,&si,&co);
else if(i<26u)_q4fa1(ai,(w_lo>>i)&1u,c,&si,&co);
else if(i==31u){R41W14_GX(1u);si=ai^c;co=0u;}
else _q4ha1(ai,c,&si,&co);
out|=si<<i;c=co;
}
return out;
}
static _q4u32 _q4add_top_c(_q4u32 x,_q4u32 q){
_q4u32 qs,out,c=0u,st=0u,i;
if(q==0u)return x;
qs=q<<26u;out=x&0x03ffffffu;
for(i=26u;i<32u;i++){
_q4u32 xi=(x>>i)&1u,qi=(qs>>i)&1u;
if(!st){if(!qi)out|=xi<<i;else{out|=(xi^1u)<<i;c=xi;st=1u;}}
else if(i==31u){R41W14_GX(1u);out|=(xi^qi^c)<<31u;}
else if(!qi){_q4u32 si,co;_q4ha1(xi,c,&si,&co);out|=si<<i;c=co;}
else{R41W14_GA(1u);R41W14_GX(1u);out|=(xi^c^1u)<<i;c=xi|c;}
}
return out;
}
static _q4u32 _q4add_const_lo(_q4u32 w_lo,_q4u32 kv){
_q4u32 out=0u,c=0u,st=0u,i;
for(i=0u;i<32u;i++){
_q4u32 ki=(kv>>i)&1u,wi=(i<26u)?((w_lo>>i)&1u):0u;
if(i<26u){
if(!st){if(!ki)out|=wi<<i;else{out|=(wi^1u)<<i;c=wi;st=1u;}}
else if(ki){R41W14_GA(1u);R41W14_GX(1u);out|=(wi^c^1u)<<i;c=wi|c;}
else{_q4u32 si,co;_q4ha1(wi,c,&si,&co);out|=si<<i;c=co;}
}else{if(ki)out|=(c^1u)<<i;else{out|=c<<i;c=0u;}}
}
return out;
}
typedef struct {_q4u32 a,b,s,c,p;} _q4prop_t;
typedef struct {_q4u32 a,b,ak,bk,p,s0,c0,p0,s,c1;} _q4prop3k_t;
typedef struct {_q4u32 w17,w19,w21,w23,w25,w27,s1w24,s1w25,s1w27,s0w15,s0w17,s0w19,s0w21,s0w23,s0w24,s0w25;} _q4lin_t;
typedef struct {_q4u32 a15,b15,c15,e15,f15,g15,a16_b0,e16_b0,c26,c28,c29,c_r16,c_r17,c_r18,ef15_x,ab15_x,w14;} _q4bh_t;
typedef struct {_q4u32 w15_0,w14,a16_0,e16_0,xab16_lo,xef16_lo,c_r17_h,c_r18_h,c_r19_h,c_r22_h,c26_h,c28_h,c29_h,c30_h,c31_h;_q4lin_t lin0;} _q4sh_t;
typedef struct {_q4u32 e16_top,a16_top,S1v,S0v,e17,a17;} _q4r16_st_t;
typedef struct {_q4u32 a,b,c,e,f,g,h,w39,w34,w26,w25,w15,nb42,xp;} _q4out_t;
typedef struct {_q4prop_t p17h,p28h;} _q4gray_t;
typedef struct {
_q4u32
v000000,v000001,v000010,v000011,v000100,v000101,v000110,v000111,
v001000,v001001,v001010,v001011,v001100,v001101,v001110,v001111,
v010000,v010001,v010010,v010011,v010100,v010101,v010110,v010111,
v011000,v011001,v011010,v011011,v011100,v011101,v011110,v011111,
v100000,v100001,v100010,v100011,v100100,v100101,v100110,v100111,
v101000,v101001,v101010,v101011,v101100,v101101,v101110,v101111,
v110000,v110001,v110010,v110011,v110100,v110101,v110110,v110111,
v111000,v111001,v111010,v111011,v111100,v111101,v111110,v111111;
} _q4t64_t;
typedef struct {
_q4t64_t p17,p19,p26,p28,p29,p30,p31,p32,p34,p37,p38,p39;
} _q4trees_t;
static void _q4prop_init0(_q4prop_t *nd,_q4u32 a,_q4u32 b){
_q4u32 p=a^b,c=0u,s=0u,i;
nd->a=a;nd->b=b;nd->p=p;
for(i=0u;i<32u;i++){
_q4u32 pi=(p>>i)&1u,ai=(a>>i)&1u,ci=(c>>i)&1u;s|=(pi^ci)<<i;
if(i<31u){_q4u32 cn=(i==0u)?(ai&(b&1u)):(ai^(pi&(ai^ci)));c|=cn<<(i+1u);}
}
R41W14_GA(31u);R41W14_GX(123u);nd->s=s;nd->c=c;
}
static void _q4prop_init0_bm(_q4prop_t *nd,_q4u32 a,_q4u32 b,_q4u32 bm){
_q4u32 c=0u,s=0u,cnz=0u,i;
nd->a=a;nd->b=b;nd->p=a^b;
for(i=0u;i<32u;i++){
_q4u32 ai=(a>>i)&1u,hb=(bm>>i)&1u,bi=hb?((b>>i)&1u):0u,ci=(c>>i)&1u;
if(!hb&&!cnz)s|=ai<<i;
else if(!hb){if(i==31u){R41W14_GX(1u);s|=(ai^ci)<<31u;}else{_q4u32 sm,co;_q4ha1(ai,ci,&sm,&co);s|=sm<<i;c|=co<<(i+1u);}}
else if(!cnz){if(i==31u){R41W14_GX(1u);s|=(ai^bi)<<31u;}else{_q4u32 sm,co;_q4ha1(ai,bi,&sm,&co);s|=sm<<i;c|=co<<(i+1u);cnz=1u;}}
else{if(i==31u){R41W14_GX(2u);s|=(ai^bi^ci)<<31u;}else{_q4u32 sm,co;_q4fa1(ai,bi,ci,&sm,&co);s|=sm<<i;c|=co<<(i+1u);}}
}
nd->s=s;nd->c=c;
}
static void _q4prop_init0_3k(_q4prop3k_t *nd,_q4u32 a,_q4u32 b,_q4u32 kv){
_q4u32 s0=a^b^kv,c0=((a&b)|(a&kv)|(b&kv))<<1u,s=0u,c1=0u,i;
nd->a=a;nd->b=b;nd->ak=a^kv;nd->bk=b^kv;nd->p=a^b;
nd->s0=s0;nd->c0=c0;nd->p0=s0^c0;
for(i=0u;i<32u;i++){
_q4u32 x=(s0>>i)&1u,y=(c0>>i)&1u,ci=(c1>>i)&1u;
s|=(x^y^ci)<<i;
if(i<31u)c1|=((x&y)|(x&ci)|(y&ci))<<(i+1u);
}
R41W14_GA(61u);R41W14_GX(341u);
nd->s=s;nd->c1=c1;
}
static void _q4prop_step(const _q4prop_t *par,_q4prop_t *dst,_q4u32 ma,_q4u32 mb){
_q4u32 na=par->a^ma,nb=par->b^mb,p=par->p^(ma^mb),s=par->s,c=par->c,dc=0u,dcnz=0u,i;
for(i=0u;i<32u;i++){
_q4u32 fa=(ma>>i)&1u,fb=(mb>>i)&1u;
if(!fa&&!fb){
if(!dcnz)continue;
R41W14_GX(1u);c^=dc<<i;s^=dc<<i;
if(i<31u){R41W14_GA(1u);dc&=(par->p>>i)&1u;}
}else if(fa&&!fb){
if(!dcnz){
s^=1u<<i;
if(i<31u){R41W14_GX(1u);dc=((par->b>>i)^(par->c>>i))&1u;dcnz=1u;}
}else{
R41W14_GX(1u);c^=dc<<i;s^=(1u^dc)<<i;
if(i<31u){R41W14_GA(1u);R41W14_GX(2u);dc=(((par->b>>i)^(par->c>>i))&1u)^(dc&(((par->p>>i)&1u)^1u));}
}
}else if(!fa&&fb){
if(!dcnz){
s^=1u<<i;
if(i<31u){R41W14_GX(1u);dc=((par->a>>i)^(par->c>>i))&1u;dcnz=1u;}
}else{
R41W14_GX(1u);c^=dc<<i;s^=(1u^dc)<<i;
if(i<31u){R41W14_GA(1u);R41W14_GX(2u);dc=(((par->a>>i)^(par->c>>i))&1u)^(dc&(((par->p>>i)&1u)^1u));}
}
}else{
if(!dcnz){
if(i<31u){dc=((par->p>>i)&1u)^1u;dcnz=1u;}
}else{
R41W14_GX(1u);c^=dc<<i;s^=dc<<i;
if(i<31u){R41W14_GA(1u);dc=dc|(((par->p>>i)&1u)^1u);}
}
}
}
dst->a=na;dst->b=nb;dst->s=s;dst->c=c;dst->p=p;
}
static void _q4prop3k_step(const _q4prop3k_t *par,_q4prop3k_t *dst,_q4u32 ma,_q4u32 mb){
_q4u32 fs_w=ma^mb,s0=par->s0^fs_w,c0=par->c0,p0=par->p0^fs_w,s=par->s^fs_w,c1=par->c1;
_q4u32 dc=0u,fc=0u,nfc=0u,fc_live=0u,dc_live=0u,i;
for(i=0u;i<32u;i++){
_q4u32 fa=(ma>>i)&1u,fb=(mb>>i)&1u,fs=fa^fb;
if(i<31u){
if(fa&&!fb)nfc=(par->bk>>i)&1u;
else if(!fa&&fb)nfc=(par->ak>>i)&1u;
else if(fa&&fb)nfc=((par->p>>i)&1u)^1u;
else nfc=0u;
}else nfc=0u;
if(!fs&&!fc_live&&!dc_live){
}else if(!fc_live&&!dc_live){
if(i<31u){R41W14_GX(1u);dc=((par->c0>>i)^(par->c1>>i))&1u;dc_live=1u;}
}else if(fc_live&&!dc_live){
R41W14_GX(1u);c0^=fc<<i;p0^=fc<<i;s^=fc<<i;
if(i<31u){
if(!fs){R41W14_GA(1u);R41W14_GX(1u);dc=fc&(((par->s0>>i)^(par->c1>>i))&1u);}
else{R41W14_GA(1u);R41W14_GX(3u);dc=(((par->c0>>i)^(par->c1>>i))&1u)^(fc&((((par->s0>>i)^(par->c1>>i))&1u)^1u));}
dc_live=1u;
}
}else if(!fc_live&&dc_live){
R41W14_GX(1u);c1^=dc<<i;s^=dc<<i;
if(i<31u){
if(!fs){R41W14_GA(1u);dc&=(par->p0>>i)&1u;}
else{R41W14_GA(1u);R41W14_GX(2u);dc=(((par->c0>>i)^(par->c1>>i))&1u)^(dc&(((par->p0>>i)&1u)^1u));}
}
}else{
R41W14_GX(2u);c0^=fc<<i;p0^=fc<<i;c1^=dc<<i;s^=(fc^dc)<<i;
if(i<31u){
_q4u32 _a=((par->s0>>i)&1u)^fs,_b=((par->c0>>i)&1u)^fc,_c=((par->c1>>i)&1u)^dc,_t=_a^_b,_co0=_a^(_t&(_a^_c));
R41W14_GA(1u);R41W14_GX(4u);
dc=_co0^((par->c1>>(i+1u))&1u);
}
}
if(i<31u){fc_live=(fa||fb)?1u:0u;fc=fc_live?nfc:0u;}
}
dst->a=par->a^ma;dst->b=par->b^mb;dst->ak=par->ak^ma;dst->bk=par->bk^mb;
dst->p=par->p^fs_w;dst->s0=s0;dst->c0=c0;dst->p0=p0;dst->s=s;dst->c1=c1;
}
R41W14_AI void r41v3_z16w14_init_b0(_q4u32 c26,_q4u32 c28,_q4u32 c29,_q4u32 f,
_q4u32 *w0,_q4u32 *w1,_q4u32 *w2,_q4u32 *w3,_q4u32 *w4,_q4u32 *w5,_q4u32 *w6,_q4u32 *w7,
_q4u32 *w8,_q4u32 *w9,_q4u32 *w10,_q4u32 *w11,_q4u32 *w12,_q4u32 *w13,_q4u32 *w14,_q4u32 *w15){
*w15=0u;*w14=f;*w13=c29-_q4s0(f);
*w12=c28-_q4s0(*w13);*w11=0u-_q4s0(*w12);*w10=c26-_q4s0(*w11);*w9=0u-_q4s0(*w10);
*w8=0u-_q4s0(*w9);*w7=0u-_q4s0(*w8);*w6=0u-_q4s0(*w7);*w5=0u-(f+_q4s0(*w6));
*w4=0u-(*w13+_q4s0(*w5));*w3=0u-(*w12+_q4s0(*w4));*w2=0u-(*w11+_q4s0(*w3));
*w1=0u-(*w10+_q4s0(*w2));*w0=0u-(_q4s1(f)+*w9+_q4s0(*w1));
}
static void r41v3_z16w14_lin_from_w15lo(_q4u32 x,_q4lin_t *o){
_q4u32 w17,w19,w21,w23,w24,w25,w27,s0w15;
R41W14_GX(8u);
w17=_q4rr(x,17u)^_q4rr(x,19u)^(x>>10u);
w19=_q4s1(w17);w21=_q4s1(w19);w23=_q4s1(w21);w24=w17<<1u;w25=_q4s1(w23);w27=_q4s1(w25);
o->w17=w17;o->w19=w19;o->w21=w21;o->w23=w23;o->w25=w25;o->w27=w27;
o->s1w24=_q4s1(w24);o->s1w25=_q4s1(w25);o->s1w27=_q4s1(w27);
R41W14_GX(3u);
s0w15=_q4rr(x,7u)^_q4rr(x,18u)^(x>>3u);
o->s0w15=s0w15;o->s0w17=_q4s0(w17);o->s0w19=_q4s0(w19);
o->s0w21=_q4s0(w21);o->s0w23=_q4s0(w23);o->s0w24=_q4s0(w24);o->s0w25=_q4s0(w25);
}
static void r41v3_z16w14_hoist_sh(const _q4bh_t *bh,_q4u32 w15_lo,const _q4lin_t *l0,_q4sh_t *sh){
sh->w15_0=w15_lo;sh->w14=bh->w14;
sh->a16_0=_q4add2_lo(bh->a16_b0,w15_lo);
sh->e16_0=_q4add2_lo(bh->e16_b0,w15_lo);
R41W14_GX(52u);
sh->xab16_lo=(sh->a16_0^bh->a15)&0x03ffffffu;
sh->xef16_lo=(sh->e16_0^bh->e15)&0x03ffffffu;
sh->c_r17_h=_q4add2_bm(bh->c_r17,l0->w17,~R41W14_M_W17);
sh->c_r18_h=bh->c_r18;
sh->c_r19_h=_q4add2_bm(_q4add32(sh->e16_0,0x240ca1ccu),l0->w19,~R41W14_M_W19);
sh->c_r22_h=_q4add_const_lo(w15_lo,0x5cb0a9dcu);
sh->c26_h=bh->c26;
sh->c28_h=_q4add2_bm(bh->c28,l0->w21,~R41W14_M_W21);
sh->c29_h=_q4add2_lo(bh->c29,w15_lo);
sh->c30_h=0u;sh->c31_h=0u;
sh->lin0=*l0;
}
static void _q4add_flip1(_q4u32 *s_io,_q4u32 *a_io,_q4u32 bit,_q4u32 dir){
_q4u32 a=*a_io,s=*s_io,c=1u,i;
for(i=bit;i<32u;i++){
_q4u32 si=(s>>i)&1u;
if(i==bit){R41W14_GX(1u);s^=1u<<i;if(i<31u)c=dir?si:(si^1u);}
else{R41W14_GX(1u);s^=c<<i;if(i<31u){R41W14_GA(1u);c&=dir?si:(si^1u);}}
}
*a_io=a^(1u<<bit);*s_io=s;
}
static void _q4gray_step(const _q4bh_t *bh,_q4sh_t *sh,_q4gray_t *gs,_q4u32 w15_new,_q4u32 b){
_q4u32 dir=(w15_new>>b)&1u,fw=1u<<b,dw;
_q4u32 dw17=_q4s1(fw),dw19=_q4s1(dw17),dw21=_q4s1(dw19),dw23=_q4s1(dw21);
_q4u32 dw24=dw17<<1u,dw25=_q4s1(dw23),dw27=_q4s1(dw25);
sh->lin0.w17^=dw17;sh->lin0.w19^=dw19;sh->lin0.w21^=dw21;sh->lin0.w23^=dw23;sh->lin0.w25^=dw25;sh->lin0.w27^=dw27;
sh->lin0.s1w24^=_q4s1(dw24);sh->lin0.s1w25^=_q4s1(dw25);sh->lin0.s1w27^=_q4s1(dw27);
sh->lin0.s0w15^=_q4s0(fw);sh->lin0.s0w17^=_q4s0(dw17);sh->lin0.s0w19^=_q4s0(dw19);
sh->lin0.s0w21^=_q4s0(dw21);sh->lin0.s0w23^=_q4s0(dw23);sh->lin0.s0w24^=_q4s0(dw24);sh->lin0.s0w25^=_q4s0(dw25);
dw=sh->w15_0;_q4add_flip1(&sh->a16_0,&dw,b,dir);
dw=sh->w15_0;_q4add_flip1(&sh->e16_0,&dw,b,dir);
dw=sh->w15_0;_q4add_flip1(&sh->c_r22_h,&dw,b,dir);
dw=sh->w15_0;_q4add_flip1(&sh->c29_h,&dw,b,dir);
R41W14_GX(2u*(26u-b));
sh->xab16_lo=(sh->a16_0^bh->a15)&0x03ffffffu;
sh->xef16_lo=(sh->e16_0^bh->e15)&0x03ffffffu;
sh->w15_0=w15_new;
_q4prop_step(&gs->p17h,&gs->p17h,0u,dw17&~R41W14_M_W17);sh->c_r17_h=gs->p17h.s;
_q4prop_step(&gs->p28h,&gs->p28h,0u,dw21&~R41W14_M_W21);sh->c28_h=gs->p28h.s;
sh->c_r19_h=_q4add2_bm(_q4add32(sh->e16_0,0x240ca1ccu),sh->lin0.w19,~R41W14_M_W19);
}
static void r41v3_z16w14_gray32_update(const _q4bh_t *bh,_q4u32 base_hi,_q4u32 idx,_q4sh_t *sh,_q4gray_t *gs){
_q4u32 g0=idx^(idx>>1u);
_q4u32 g=(((g0>>0u)&1u)<<4u)|(((g0>>1u)&1u)<<3u)|(((g0>>2u)&1u)<<2u)|(((g0>>3u)&1u)<<1u)|((g0>>4u)&1u);
_q4u32 w15_lo=base_hi|(((g>>0u)&1u)<<5u)|(((g>>1u)&1u)<<6u)|(((g>>2u)&1u)<<7u)|(((g>>3u)&1u)<<16u)|(((g>>4u)&1u)<<25u);
if(idx==0u){
_q4lin_t l0;
r41v3_z16w14_lin_from_w15lo(w15_lo,&l0);
r41v3_z16w14_hoist_sh(bh,w15_lo,&l0,sh);
_q4prop_init0_bm(&gs->p17h,bh->c_r17,l0.w17&~R41W14_M_W17,~R41W14_M_W17);
_q4prop_init0_bm(&gs->p28h,bh->c28,l0.w21&~R41W14_M_W21,~R41W14_M_W21);
}
else if((idx&1u)!=0u)_q4gray_step(bh,sh,gs,w15_lo,25u);
else if((idx&3u)==2u)_q4gray_step(bh,sh,gs,w15_lo,16u);
else if((idx&7u)==4u)_q4gray_step(bh,sh,gs,w15_lo,7u);
else if((idx&15u)==8u)_q4gray_step(bh,sh,gs,w15_lo,6u);
else _q4gray_step(bh,sh,gs,w15_lo,5u);
}
R41W14_AI void _q4flip_b(_q4lin_t *o,_q4u32 b){
_q4u32 fw=1u<<b;
_q4u32 dw17=_q4rr(fw,17u)^_q4rr(fw,19u)^(fw>>10u);
_q4u32 dw19=_q4rr(dw17,17u)^_q4rr(dw17,19u)^(dw17>>10u);
_q4u32 dw21=_q4rr(dw19,17u)^_q4rr(dw19,19u)^(dw19>>10u);
_q4u32 dw23=_q4rr(dw21,17u)^_q4rr(dw21,19u)^(dw21>>10u);
_q4u32 dw24=dw17<<1u;
_q4u32 dw25=_q4rr(dw23,17u)^_q4rr(dw23,19u)^(dw23>>10u);
_q4u32 dw27=_q4rr(dw25,17u)^_q4rr(dw25,19u)^(dw25>>10u);
o->w17^=dw17;o->w19^=dw19;o->w21^=dw21;o->w23^=dw23;o->w25^=dw25;o->w27^=dw27;
o->s1w24^=_q4rr(dw24,17u)^_q4rr(dw24,19u)^(dw24>>10u);
o->s1w25^=_q4rr(dw25,17u)^_q4rr(dw25,19u)^(dw25>>10u);
o->s1w27^=_q4rr(dw27,17u)^_q4rr(dw27,19u)^(dw27>>10u);
o->s0w15^=_q4rr(fw,7u)^_q4rr(fw,18u)^(fw>>3u);
o->s0w17^=_q4rr(dw17,7u)^_q4rr(dw17,18u)^(dw17>>3u);
o->s0w19^=_q4rr(dw19,7u)^_q4rr(dw19,18u)^(dw19>>3u);
o->s0w21^=_q4rr(dw21,7u)^_q4rr(dw21,18u)^(dw21>>3u);
o->s0w23^=_q4rr(dw23,7u)^_q4rr(dw23,18u)^(dw23>>3u);
o->s0w24^=_q4rr(dw24,7u)^_q4rr(dw24,18u)^(dw24>>3u);
o->s0w25^=_q4rr(dw25,7u)^_q4rr(dw25,18u)^(dw25>>3u);
}
R41W14_AI void _q4sflip_gap(_q4u32 base,_q4u32 *out,_q4u32 *p,_q4u32 s,_q4u32 lo,_q4u32 hi){
_q4u32 pv=*p,ov=*out,i;
for(i=lo;i<hi;i++){R41W14_GA(1u);R41W14_GX(2u);_q4u32 bi=(base>>i)&1u;ov|=(bi^pv)<<i;pv&=(bi^s);}
*out=ov;*p=pv;
}
R41W14_AI void _q4sflip_hit(_q4u32 base,_q4u32 *out,_q4u32 *p,_q4u32 *s,_q4u32 s2,_q4u32 i){
_q4u32 bi=(base>>i)&1u,pv=*p,sv=*s,bp=bi^pv,bs2=bi^s2,eq=(sv^s2)^1u;
R41W14_GA(1u);R41W14_GX(4u);*out|=(bp^1u)<<i;*p=bs2^(pv&(eq^bs2));*s=s2;
}
static void _q4r16_b31(const _q4r16_st_t *st,_q4u32 ef31,_q4u32 ab31,_q4u32 *e17_o,_q4u32 *a17_o){
_q4u32 s1_6=(st->S1v>>6u)&1u,s1_20=(st->S1v>>20u)&1u,s1_25=(st->S1v>>25u)&1u;
_q4u32 s0_9=(st->S0v>>9u)&1u,s0_18=(st->S0v>>18u)&1u,s0_29=(st->S0v>>29u)&1u;
_q4u32 eb=st->e17,eo=eb&0x3fu,ab=st->a17,ao=ab&0x3fu,p,s,b6;
b6=(eb>>6u)&1u;R41W14_GX(1u);eo|=(b6^1u)<<6u;p=b6^s1_6;s=s1_6;
_q4sflip_gap(eb,&eo,&p,s,7u,20u);_q4sflip_hit(eb,&eo,&p,&s,s1_20,20u);
_q4sflip_gap(eb,&eo,&p,s,21u,25u);_q4sflip_hit(eb,&eo,&p,&s,s1_25,25u);
_q4sflip_gap(eb,&eo,&p,s,26u,31u);R41W14_GX(2u);eo|=(((eb>>31u)&1u)^p^ef31)<<31u;
b6=(ab>>6u)&1u;R41W14_GX(1u);ao|=(b6^1u)<<6u;p=b6^s1_6;s=s1_6;
_q4sflip_gap(ab,&ao,&p,s,7u,9u);_q4sflip_hit(ab,&ao,&p,&s,s0_9,9u);
_q4sflip_gap(ab,&ao,&p,s,10u,18u);_q4sflip_hit(ab,&ao,&p,&s,s0_18,18u);
_q4sflip_gap(ab,&ao,&p,s,19u,20u);_q4sflip_hit(ab,&ao,&p,&s,s1_20,20u);
_q4sflip_gap(ab,&ao,&p,s,21u,25u);_q4sflip_hit(ab,&ao,&p,&s,s1_25,25u);
_q4sflip_gap(ab,&ao,&p,s,26u,29u);_q4sflip_hit(ab,&ao,&p,&s,s0_29,29u);
_q4sflip_gap(ab,&ao,&p,s,30u,31u);R41W14_GX(3u);ao|=(((ab>>31u)&1u)^p^ef31^ab31)<<31u;
*e17_o=eo;*a17_o=ao;
}
static void _q4r16_step(const _q4r16_st_t *st,_q4u32 f15,_q4u32 ef15_x,_q4u32 ab15_x,
_q4u32 bit_idx,_q4r16_st_t *out,_q4u32 *e17_o,_q4u32 *a17_o){
_q4u32 de=0u,da=0u,e16_1=st->e16_top,a16_1=st->a16_top,ce=1u,ca=1u,bm=~((1u<<bit_idx)-1u);
_q4u32 me=0u,ma=0u,dS1,dS0,eo,ao,pe=0u,se=0u,pa=0u,sa=0u,pze=0u,pza=0u,i,bi,ob;
for(i=bit_idx;i<32u;i++){
de|=ce<<i;da|=ca<<i;
if(i==bit_idx){e16_1^=1u<<i;a16_1^=1u<<i;}
else{R41W14_GX(2u);e16_1^=ce<<i;a16_1^=ca<<i;}
if(i<31u){
if(i==bit_idx){ce=(st->e16_top>>i)&1u;ca=(st->a16_top>>i)&1u;}
else{R41W14_GA(2u);ce&=(st->e16_top>>i)&1u;ca&=(st->a16_top>>i)&1u;}
}
}
for(i=0u;i<32u;i++){
_q4u32 t1=((bm>>((i+6u)&31u))&1u)+((bm>>((i+11u)&31u))&1u)+((bm>>((i+25u)&31u))&1u);
_q4u32 t0=((bm>>((i+2u)&31u))&1u)+((bm>>((i+13u)&31u))&1u)+((bm>>((i+22u)&31u))&1u);
if(t1){me|=1u<<i;R41W14_GX(t1);}
if(t0){ma|=1u<<i;R41W14_GX(t0);}
}
dS1=_q4rr(de,6u)^_q4rr(de,11u)^_q4rr(de,25u);
dS0=_q4rr(da,2u)^_q4rr(da,13u)^_q4rr(da,22u);
out->e16_top=e16_1;out->a16_top=a16_1;out->S1v=st->S1v^dS1;out->S0v=st->S0v^dS0;
eo=st->e17;
for(i=0u;i<32u;i++){
_q4u32 it=(i>=bit_idx)?1u:0u,im=(me>>i)&1u;
if(!it&&!im&&!pze)continue;
bi=(st->e17>>i)&1u;
if(it){
_q4u32 dp=((de>>i)&1u)&((ef15_x>>i)&1u),ch0=((f15>>i)&1u)^(((st->e16_top>>i)&1u)&((ef15_x>>i)&1u));
R41W14_GA(2u);R41W14_GX(1u);
if(!pze){
R41W14_GX(1u);ob=bi^dp;
if(i<31u){R41W14_GA(1u);R41W14_GX(1u);pe=dp&(bi^ch0);se=ch0;}
pze=1u;
}else{
R41W14_GX(2u);ob=bi^pe^dp;
if(i<31u){_q4u32 ts=bi^se,td=bi^ch0;R41W14_GA(3u);R41W14_GX(6u);pe=(pe&ts)^(dp&(pe^td));se^=dp&(se^ch0);}
}
}else if(im){
_q4u32 dp=(dS1>>i)&1u,ds=(st->S1v>>i)&1u;
if(!pze){R41W14_GA(1u);R41W14_GX(2u);ob=bi^dp;pe=dp&(bi^ds);se=ds;pze=1u;}
else{_q4u32 ts=bi^se,td=bi^ds;R41W14_GA(3u);R41W14_GX(8u);ob=bi^pe^dp;pe=(pe&ts)^(dp&(pe^td));se^=dp&(se^ds);}
}else{R41W14_GA(1u);R41W14_GX(2u);ob=bi^pe;pe&=(bi^se);}
eo=(eo&~(1u<<i))|(ob<<i);
}
ao=st->a17;
if(bit_idx==30u){
_q4u32 dp1_30,ch0_30,dp1_31,dp2_30,mj0_30,dp2_31,b30,t30,ts,td,t31,a30,p2,a31;
for(i=0u;i<30u;i++){
_q4u32 im_=(me>>i)&1u,ia_=(ma>>i)&1u;
if(!im_&&!ia_&&!pza)continue;
bi=(st->a17>>i)&1u;
if(im_||ia_){
_q4u32 dv=im_?((dS1>>i)&1u):((dS0>>i)&1u),sv=im_?((st->S1v>>i)&1u):((st->S0v>>i)&1u);
if(!pza){R41W14_GA(1u);R41W14_GX(2u);ob=bi^dv;pa=dv&(bi^sv);sa=sv;pza=1u;}
else{_q4u32 ts_=bi^sa,td_=bi^sv;R41W14_GA(3u);R41W14_GX(8u);ob=bi^pa^dv;pa=(pa&ts_)^(dv&(pa^td_));sa^=dv&(sa^sv);}
}else{R41W14_GA(1u);R41W14_GX(2u);ob=bi^pa;pa&=(bi^sa);}
ao=(ao&~(1u<<i))|(ob<<i);
}
R41W14_GA(10u);R41W14_GX(15u);
dp1_30=((de>>30u)&1u)&((ef15_x>>30u)&1u);ch0_30=((f15>>30u)&1u)^(((st->e16_top>>30u)&1u)&((ef15_x>>30u)&1u));
dp1_31=((de>>31u)&1u)&((ef15_x>>31u)&1u);dp2_30=((da>>30u)&1u)&((ab15_x>>30u)&1u);
mj0_30=((st->a16_top>>30u)&1u)&((ab15_x>>30u)&1u);dp2_31=((da>>31u)&1u)&((ab15_x>>31u)&1u);
b30=(st->a17>>30u)&1u;t30=b30^pa^dp1_30;ts=b30^sa;td=b30^ch0_30;pa=(pa&ts)^(dp1_30&(pa^td));
t31=((st->a17>>31u)&1u)^pa^dp1_31;a30=t30^dp2_30;p2=dp2_30&(t30^mj0_30);a31=t31^p2^dp2_31;
ao=(ao&0x3fffffffu)|(a30<<30u)|(a31<<31u);
}else{
_q4u32 p2=0u,s2=0u,pz2=0u,p3=0u,s3=0u,pz3=0u;
for(i=0u;i<32u;i++){
_q4u32 it=(i>=bit_idx)?1u:0u,im_=(me>>i)&1u;
if(!it&&!im_&&!pza)continue;
bi=(ao>>i)&1u;
if(it){
_q4u32 dp=((de>>i)&1u)&((ef15_x>>i)&1u),ch0=((f15>>i)&1u)^(((st->e16_top>>i)&1u)&((ef15_x>>i)&1u));
R41W14_GA(2u);R41W14_GX(1u);
if(!pza){
R41W14_GX(1u);ob=bi^dp;
if(i<31u){R41W14_GA(1u);R41W14_GX(1u);pa=dp&(bi^ch0);sa=ch0;}
pza=1u;
}else{
R41W14_GX(2u);ob=bi^pa^dp;
if(i<31u){_q4u32 ts=bi^sa,td=bi^ch0;R41W14_GA(3u);R41W14_GX(6u);pa=(pa&ts)^(dp&(pa^td));sa^=dp&(sa^ch0);}
}
}else if(im_){
_q4u32 dp=(dS1>>i)&1u,ds=(st->S1v>>i)&1u;
if(!pza){R41W14_GA(1u);R41W14_GX(2u);ob=bi^dp;pa=dp&(bi^ds);sa=ds;pza=1u;}
else{_q4u32 ts=bi^sa,td=bi^ds;R41W14_GA(3u);R41W14_GX(8u);ob=bi^pa^dp;pa=(pa&ts)^(dp&(pa^td));sa^=dp&(sa^ds);}
}else{R41W14_GA(1u);R41W14_GX(2u);ob=bi^pa;pa&=(bi^sa);}
ao=(ao&~(1u<<i))|(ob<<i);
}
for(i=0u;i<32u;i++){
_q4u32 ia_=(ma>>i)&1u;
if(!ia_&&!pz2)continue;
bi=(ao>>i)&1u;
if(ia_){
_q4u32 dp=(dS0>>i)&1u,ds=(st->S0v>>i)&1u;
if(!pz2){
R41W14_GX(1u);ob=bi^dp;
if(i<31u){R41W14_GA(1u);R41W14_GX(1u);p2=dp&(bi^ds);s2=ds;}
pz2=1u;
}else{
R41W14_GX(2u);ob=bi^p2^dp;
if(i<31u){_q4u32 ts=bi^s2,td=bi^ds;R41W14_GA(3u);R41W14_GX(6u);p2=(p2&ts)^(dp&(p2^td));s2^=dp&(s2^ds);}
}
}else{
R41W14_GX(1u);ob=bi^p2;
if(i<31u){R41W14_GA(1u);R41W14_GX(1u);p2&=(bi^s2);}
}
ao=(ao&~(1u<<i))|(ob<<i);
}
for(i=bit_idx;i<32u;i++){
_q4u32 dp=((da>>i)&1u)&((ab15_x>>i)&1u),ds=((st->a16_top>>i)&1u)&((ab15_x>>i)&1u);
R41W14_GA(2u);bi=(ao>>i)&1u;
if(!pz3){R41W14_GA(1u);R41W14_GX(2u);ob=bi^dp;p3=dp&(bi^ds);s3=ds;pz3=1u;}
else{
R41W14_GX(2u);ob=bi^p3^dp;
if(i<31u){_q4u32 ts=bi^s3,td=bi^ds;R41W14_GA(3u);R41W14_GX(6u);p3=(p3&ts)^(dp&(p3^td));s3^=dp&(s3^ds);}
}
ao=(ao&~(1u<<i))|(ob<<i);
}
}
out->e17=eo;out->a17=ao;*e17_o=eo;*a17_o=ao;
}
#define _R41W14_RND_HK(kv) do{_q4u32 _t1=_q4add3_k_c(h,_q4S1(e),_q4ch(e,f,g),(kv)),_xn,_mj=_q4maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=_q4add3v(_t1,_q4S0(a),_mj);h=g;g=f;f=e;e=_q4add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
#define _R41W14_RND_K(wk,kv) do{_q4u32 _t1=_q4add4_k_sp(h,_q4S1(e),_q4ch(e,f,g),(wk),(kv),0xffffffffu),_xn,_mj=_q4maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=_q4add3v(_t1,_q4S0(a),_mj);h=g;g=f;f=e;e=_q4add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
#define _R41W14_RND_KS(wk,kv,wm) do{_q4u32 _t1=_q4add4_k_sp(h,_q4S1(e),_q4ch(e,f,g),(wk),(kv),(wm)),_xn,_mj=_q4maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=_q4add3v(_t1,_q4S0(a),_mj);h=g;g=f;f=e;e=_q4add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
#define _R41W14_RND_NK(wx) do{_q4u32 _t1=_q4add3v((wx),_q4S1(e),_q4ch(e,f,g)),_xn,_mj=_q4maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=_q4add3v(_t1,_q4S0(a),_mj);h=g;g=f;f=e;e=_q4add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
static void r41v3_z16w14_eval_lane_from_r16(
const _q4bh_t *bh,const _q4sh_t *sh,const _q4lin_t *lq,
_q4u32 q_const,_q4u32 a16,_q4u32 e16,_q4u32 a17,_q4u32 e17,
_q4u32 s17,_q4u32 s19,_q4u32 w26,_q4u32 s28,_q4u32 s29,_q4u32 s30,
_q4u32 s31,_q4u32 s32,_q4u32 s34,_q4u32 s37,_q4u32 s38,_q4u32 s39,
_q4out_t *out){
_q4u32 q_sh=q_const<<26u,xab,xef16,a=a17,b=a16,c=bh->a15,d=bh->b15,e=e17,f=e16,g=bh->e15,h=bh->f15;
_q4u32 w17=lq->w17,w19=lq->w19,w21=lq->w21,w23=lq->w23,w24=w17<<1u,w25=lq->w25,w27=lq->w27,s0w25=lq->s0w25;
_q4u32 w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38;
_q4u32 _t1,_xn,_mj,_e40,_a40,_s1e,_chx,_s0a,_mjx,_s1w;
R41W14_GX(12u);
xab=sh->xab16_lo|((a16^bh->a15)&0xfc000000u);
xef16=sh->xef16_lo|((e16^bh->e15)&0xfc000000u);
{_q4u32 _t1r=_q4add3v(s17,_q4S1(e),_q4chx(e,g,xef16)),_xnr,_mjr=_q4maj_x(a,b,xab,&_xnr),_nar;xab=_xnr;_nar=_q4add3v(_t1r,_q4S0(a),_mjr);h=g;g=f;f=e;e=_q4add32(d,_t1r);d=c;c=b;b=a;a=_nar;}
_R41W14_RND_NK(sh->c_r18_h);
_R41W14_RND_NK(_q4add_top_c(s19,q_const));
_R41W14_RND_HK(0x2de92c6fu);
_R41W14_RND_KS(w21,0x4a7484aau,0x2fdfffffu);
_R41W14_RND_KS(sh->w15_0|q_sh,0x5cb0a9dcu,0xfe0100ffu);
_R41W14_RND_KS(w23,0x76f988dau,0xfffff01fu);
_R41W14_RND_KS(w24,0x983e5152u,0x40ffff80u);
_R41W14_RND_KS(w25,0xa831c66du,0xfe3fffffu);
_R41W14_RND_K(w26,0xb00327c8u);
_R41W14_RND_KS(w27,0xbf597fc7u,0xffffffffu);
w28=_q4add32(_q4s1(w26),s28);_R41W14_RND_K(w28,0xc6e00bf3u);
w29=_q4add_top_c(s29,q_const);_R41W14_RND_K(w29,0xd5a79147u);
w30=_q4add32(_q4s1(w28),s30);_R41W14_RND_K(w30,0x06ca6351u);
w31=_q4add32(_q4s1(w29),s31);_R41W14_RND_K(w31,0x14292967u);
w32=_q4add32(_q4s1(w30),s32);_R41W14_RND_K(w32,0x27b70a85u);
w33=_q4add3_sp(_q4s1(w31),w26,w17,0xa07fffc0u);_R41W14_RND_K(w33,0x2e1b2138u);
w34=_q4add32(_q4s1(w32),s34);_R41W14_RND_K(w34,0x4d2c6dfcu);
w35=_q4add3_sp(_q4s1(w33),w28,w19,0xfff85fffu);_R41W14_RND_K(w35,0x53380d13u);
w36=_q4add3_sp(_q4s1(w34),w29,lq->s0w21,0xffffffffu);_R41W14_RND_K(w36,0x650a7354u);
w37=_q4add3v(_q4s1(w35),w30,s37);_R41W14_RND_K(w37,0x766a0abbu);
w38=_q4add3v(_q4s1(w36),w31,s38);_R41W14_RND_K(w38,0x81c2c92eu);
_t1=_q4add6_k_r39(h,_q4S1(e),_q4ch(e,f,g),_q4s1(w37),w32,s39);
_mj=_q4maj_x(a,b,xab,&_xn);
_e40=_q4add32(d,_t1);
_a40=_q4add3v(_t1,_q4S0(a),_mj);
R41W14_GA(46u);R41W14_GX(229u);
_s1e=(_q4rr(_e40,6u)^_q4rr(_e40,11u)^_q4rr(_e40,25u))&0x7fffffu;
_chx=(f^(_e40&(e^f)))&0x7fffffu;
_s0a=(_q4rr(_a40,2u)^_q4rr(_a40,13u)^_q4rr(_a40,22u))&0x7fffffu;
_mjx=(a^((_a40^a)&_xn))&0x7fffffu;
_s1w=(_q4rr(w38,17u)^_q4rr(w38,19u)^(w38>>10u))&0x7fffffu;
out->a=_q4add9_sp_a40f23(g,_s1e,_chx,_s0a,_mjx,_s1w,w33,s0w25,w24);
out->b=a;out->c=b;out->e=_e40;out->f=e;out->g=f;out->h=g;
out->w39=0u;out->w34=w34;out->w26=w26;out->w25=w25;
out->w15=sh->w15_0|q_sh;out->nb42=0u;out->xp=_xn;
}
#undef _R41W14_RND_HK
#undef _R41W14_RND_K
#undef _R41W14_RND_KS
#undef _R41W14_RND_NK
#define _R41W14_A0(m,...) m(__VA_ARGS__)
#define _R41W14_A1(m,...) m(__VA_ARGS__)
#define _R41W14_A2(m,...) m(__VA_ARGS__)
#define _R41W14_A3(m,...) m(__VA_ARGS__)
#define _R41W14_A4(m,...) m(__VA_ARGS__)
#define _R41W14_A5(m,...) m(__VA_ARGS__)
#define _R41W14_B0(b5,b4,b3,b2,b1,b0) b5,b4,b3,b2,b1,1
#define _R41W14_B1(b5,b4,b3,b2,b1,b0) b5,b4,b3,b2,1,b0
#define _R41W14_B2(b5,b4,b3,b2,b1,b0) b5,b4,b3,1,b1,b0
#define _R41W14_B3(b5,b4,b3,b2,b1,b0) b5,b4,1,b2,b1,b0
#define _R41W14_B4(b5,b4,b3,b2,b1,b0) b5,1,b3,b2,b1,b0
#define _R41W14_B5(b5,b4,b3,b2,b1,b0) 1,b4,b3,b2,b1,b0
#define _R41W14_LF(tn,b5,b4,b3,b2,b1,b0) ot->tn.v##b5##b4##b3##b2##b1##b0=_d6.s
#define _R41W14_S5(sf,tn,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d6=_d5;_R41W14_LF(tn,x5,x4,x3,x2,x1,x0);sf(&_d5,&_d6,a5,b5);_R41W14_A5(_R41W14_LF,tn,_R41W14_B##j5(x5,x4,x3,x2,x1,x0))
#define _R41W14_S4(sf,tn,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d5=_d4;_R41W14_S5(sf,tn,j5,a5,b5,x5,x4,x3,x2,x1,x0);sf(&_d4,&_d5,a4,b4);_R41W14_A4(_R41W14_S5,sf,tn,j5,a5,b5,_R41W14_B##j4(x5,x4,x3,x2,x1,x0))
#define _R41W14_S3(sf,tn,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d4=_d3;_R41W14_S4(sf,tn,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0);sf(&_d3,&_d4,a3,b3);_R41W14_A3(_R41W14_S4,sf,tn,j4,a4,b4,j5,a5,b5,_R41W14_B##j3(x5,x4,x3,x2,x1,x0))
#define _R41W14_S2(sf,tn,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d3=_d2;_R41W14_S3(sf,tn,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0);sf(&_d2,&_d3,a2,b2);_R41W14_A2(_R41W14_S3,sf,tn,j3,a3,b3,j4,a4,b4,j5,a5,b5,_R41W14_B##j2(x5,x4,x3,x2,x1,x0))
#define _R41W14_S1(sf,tn,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0) _d2=_d1;_R41W14_S2(sf,tn,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,x5,x4,x3,x2,x1,x0);sf(&_d1,&_d2,a1,b1);_R41W14_A1(_R41W14_S2,sf,tn,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,_R41W14_B##j1(x5,x4,x3,x2,x1,x0))
#define _R41W14_S0(sf,tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5) _d1=_d0;_R41W14_S1(sf,tn,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,0,0,0,0,0,0);sf(&_d0,&_d1,a0,b0);_R41W14_A0(_R41W14_S1,sf,tn,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5,_R41W14_B##j0(0,0,0,0,0,0))
#define _R41W14_DTP(tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5) _R41W14_S0(_q4prop_step,tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5)
#define _R41W14_DT3(tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5) _R41W14_S0(_q4prop3k_step,tn,j0,a0,b0,j1,a1,b1,j2,a2,b2,j3,a3,b3,j4,a4,b4,j5,a5,b5)
static void r41v3_z16w14_build_trees(const _q4sh_t *sh,_q4trees_t *ot){
const _q4lin_t *lq=&sh->lin0;
_q4prop_t _d0,_d1,_d2,_d3,_d4,_d5,_d6;
_q4prop_init0_bm(&_d0,sh->c_r17_h,lq->w17&R41W14_M_W17,R41W14_M_W17);
_R41W14_DTP(p17,0,0x00000000u,0x00010280u,1,0x00000000u,0x00020500u,2,0x00000000u,0x00040a00u,3,0x00000000u,0x00081400u,4,0x00000000u,0x00102800u,5,0x00000000u,0x00205000u);
_q4prop_init0_bm(&_d0,sh->c_r19_h,lq->w19&R41W14_M_W19,R41W14_M_W19);
_R41W14_DTP(p19,0,0x00000000u,0xa1100040u,1,0x00000000u,0x42200080u,2,0x00000000u,0x84400100u,3,0x00000000u,0x08800200u,4,0x00000000u,0x11000400u,5,0x00000000u,0x22000800u);
_q4prop_init0_bm(&_d0,sh->c28_h,lq->w21&R41W14_M_W21,R41W14_M_W21);
_R41W14_DTP(p28,4,0x00000000u,0x02844aa1u,5,0x00000000u,0x05089542u,1,0x00000000u,0x0040a154u,3,0x00000000u,0x01422550u,2,0x00000000u,0x008142a8u,0,0x00000000u,0x000000aau);
_q4prop_init0(&_d0,sh->c29_h,lq->s1w27);
_R41W14_DTP(p29,3,0x00000000u,0x5f0d18f9u,5,0x00000000u,0x5645f95cu,1,0x00000000u,0x556c4a17u,2,0x00000000u,0xaa98342fu,4,0x00000000u,0xae0a31f8u,0,0x00000000u,0xaaa0000eu);
_q4prop_init0(&_d0,lq->w17<<1u,sh->w15_0);
_R41W14_DTP(p31,0,0x00020500u,0x04000000u,1,0x00040a00u,0x08000000u,2,0x00081400u,0x10000000u,3,0x00102800u,0x20000000u,4,0x00205000u,0x40000000u,5,0x0040a000u,0x80000000u);
_q4prop_init0(&_d0,lq->w25,lq->s0w17);
_R41W14_DTP(p32,3,0x6215a155u,0x050112aau,2,0xb42215e8u,0x02808955u,1,0x5a110af4u,0x814044aau,5,0x00162505u,0x14044aa8u,4,0x802b4282u,0x0a022554u,0,0x28001038u,0x40a02255u);
_q4prop_init0(&_d0,lq->w27,lq->s0w19);
_R41W14_DTP(p34,1,0xa4322208u,0x08e05099u,2,0x48644410u,0x11c0a132u,0,0x0a111104u,0x9570084cu,3,0x64989820u,0x01810264u,4,0xc9311ac0u,0x030204c8u,5,0xd6222580u,0x06040990u);
_q4prop_init0(&_d0,lq->s0w15,lq->w21);
_R41W14_DTP(p37,4,0x08801000u,0x02844aa1u,5,0x11002000u,0x05089542u,1,0x01100200u,0x0040a154u,2,0x02200400u,0x008142a8u,0,0x00880100u,0x000000aau,3,0x04400800u,0x01422550u);
_q4prop_init0(&_d0,lq->s0w23,sh->w15_0);
_R41W14_DTP(p38,4,0x14d8a301u,0x40000000u,3,0x9e6c5b20u,0x20000000u,5,0x0bb10602u,0x80000000u,0,0x10088890u,0x04000000u,1,0x2c190200u,0x08000000u,2,0x58320400u,0x10000000u);
_q4prop_init0(&_d0,lq->s0w24,lq->w23);
_R41W14_DTP(p39,3,0x0a022554u,0x56025000u,1,0x02808955u,0x44809000u,2,0x050112aau,0x89012000u,4,0x14044aa8u,0xac040000u,5,0x28089550u,0x58080000u,0,0x814044aau,0x00404000u);
{
_q4prop3k_t _d0,_d1,_d2,_d3,_d4,_d5,_d6;
_q4prop_init0_3k(&_d0,lq->s1w24,lq->w19,sh->c26_h);
_R41W14_DT3(p26,0,0x42200080u,0xa1100040u,1,0x84400100u,0x42200080u,2,0x08800200u,0x84400100u,3,0x11000400u,0x08800200u,4,0x22000800u,0x11000400u,5,0x44001000u,0x22000800u);
_q4prop_init0_3k(&_d0,lq->w23,lq->s0w15,sh->w14);
_R41W14_DT3(p30,3,0x56025000u,0x04400800u,1,0x44809000u,0x01100200u,2,0x89012000u,0x02200400u,0,0x00404000u,0x00880100u,4,0xac040000u,0x08801000u,5,0x58080000u,0x11002000u);
}
}
#undef _R41W14_A0
#undef _R41W14_A1
#undef _R41W14_A2
#undef _R41W14_A3
#undef _R41W14_A4
#undef _R41W14_A5
#undef _R41W14_B0
#undef _R41W14_B1
#undef _R41W14_B2
#undef _R41W14_B3
#undef _R41W14_B4
#undef _R41W14_B5
#undef _R41W14_LF
#undef _R41W14_S5
#undef _R41W14_S4
#undef _R41W14_S3
#undef _R41W14_S2
#undef _R41W14_S1
#undef _R41W14_S0
#undef _R41W14_DTP
#undef _R41W14_DT3
#define _R41W14_EV(q,vf,ov_out,cb_in) r41v3_z16w14_eval_lane_from_r16(_rbh,_sh,&_lq,q##u,_a16_##q,_e16_##q,_a17_##q,_e17_##q,_tr.p17.vf,_tr.p19.vf,_tr.p26.vf,_tr.p28.vf,_tr.p29.vf,_tr.p30.vf,_tr.p31.vf,_tr.p32.vf,_tr.p34.vf,_tr.p37.vf,_tr.p38.vf,_tr.p39.vf,&_ov);{const _q4u32 _dc7_q=q##u;(void)_dc7_q;(ov_out)=_ov;cb_in;}
#define R41V3_Z16W14_EVAL_64LANES(bh_ptr,sh_ptr,out_var,cb_stmt) do{\
const _q4bh_t *_rbh=(bh_ptr);const _q4sh_t *_sh=(sh_ptr);_q4out_t _ov;\
_q4u32 _ab15=_rbh->a15&_rbh->b15,_cr16p,_dr16p,_ef31=(_rbh->ef15_x>>31u)&1u,_ab31=(_rbh->ab15_x>>31u)&1u;\
_q4r16_st_t _st_0,_st_1,_st_2,_st_3,_st_4,_st_5,_st_6,_st_7,_st_8,_st_9,_st_10,_st_11,_st_12,_st_13,_st_14,_st_15,_st_16,_st_17,_st_18,_st_19,_st_20,_st_21,_st_22,_st_23,_st_24,_st_25,_st_26,_st_27,_st_28,_st_29,_st_30,_st_31;\
_q4u32 _e17_0,_e17_1,_e17_2,_e17_3,_e17_4,_e17_5,_e17_6,_e17_7,_e17_8,_e17_9,_e17_10,_e17_11,_e17_12,_e17_13,_e17_14,_e17_15,_e17_16,_e17_17,_e17_18,_e17_19,_e17_20,_e17_21,_e17_22,_e17_23,_e17_24,_e17_25,_e17_26,_e17_27,_e17_28,_e17_29,_e17_30,_e17_31,_e17_32,_e17_33,_e17_34,_e17_35,_e17_36,_e17_37,_e17_38,_e17_39,_e17_40,_e17_41,_e17_42,_e17_43,_e17_44,_e17_45,_e17_46,_e17_47,_e17_48,_e17_49,_e17_50,_e17_51,_e17_52,_e17_53,_e17_54,_e17_55,_e17_56,_e17_57,_e17_58,_e17_59,_e17_60,_e17_61,_e17_62,_e17_63;\
_q4u32 _a17_0,_a17_1,_a17_2,_a17_3,_a17_4,_a17_5,_a17_6,_a17_7,_a17_8,_a17_9,_a17_10,_a17_11,_a17_12,_a17_13,_a17_14,_a17_15,_a17_16,_a17_17,_a17_18,_a17_19,_a17_20,_a17_21,_a17_22,_a17_23,_a17_24,_a17_25,_a17_26,_a17_27,_a17_28,_a17_29,_a17_30,_a17_31,_a17_32,_a17_33,_a17_34,_a17_35,_a17_36,_a17_37,_a17_38,_a17_39,_a17_40,_a17_41,_a17_42,_a17_43,_a17_44,_a17_45,_a17_46,_a17_47,_a17_48,_a17_49,_a17_50,_a17_51,_a17_52,_a17_53,_a17_54,_a17_55,_a17_56,_a17_57,_a17_58,_a17_59,_a17_60,_a17_61,_a17_62,_a17_63;\
_q4u32 _a16_0,_a16_1,_a16_2,_a16_3,_a16_4,_a16_5,_a16_6,_a16_7,_a16_8,_a16_9,_a16_10,_a16_11,_a16_12,_a16_13,_a16_14,_a16_15,_a16_16,_a16_17,_a16_18,_a16_19,_a16_20,_a16_21,_a16_22,_a16_23,_a16_24,_a16_25,_a16_26,_a16_27,_a16_28,_a16_29,_a16_30,_a16_31,_a16_32,_a16_33,_a16_34,_a16_35,_a16_36,_a16_37,_a16_38,_a16_39,_a16_40,_a16_41,_a16_42,_a16_43,_a16_44,_a16_45,_a16_46,_a16_47,_a16_48,_a16_49,_a16_50,_a16_51,_a16_52,_a16_53,_a16_54,_a16_55,_a16_56,_a16_57,_a16_58,_a16_59,_a16_60,_a16_61,_a16_62,_a16_63;\
_q4u32 _e16_0,_e16_1,_e16_2,_e16_3,_e16_4,_e16_5,_e16_6,_e16_7,_e16_8,_e16_9,_e16_10,_e16_11,_e16_12,_e16_13,_e16_14,_e16_15,_e16_16,_e16_17,_e16_18,_e16_19,_e16_20,_e16_21,_e16_22,_e16_23,_e16_24,_e16_25,_e16_26,_e16_27,_e16_28,_e16_29,_e16_30,_e16_31,_e16_32,_e16_33,_e16_34,_e16_35,_e16_36,_e16_37,_e16_38,_e16_39,_e16_40,_e16_41,_e16_42,_e16_43,_e16_44,_e16_45,_e16_46,_e16_47,_e16_48,_e16_49,_e16_50,_e16_51,_e16_52,_e16_53,_e16_54,_e16_55,_e16_56,_e16_57,_e16_58,_e16_59,_e16_60,_e16_61,_e16_62,_e16_63;\
_q4trees_t _tr;_q4lin_t _lq;\
R41W14_GA(32u);_cr16p=_q4add32(_rbh->c_r16,_ab15);_dr16p=_q4sub32(_rbh->c15,_ab15);\
_a16_0=_sh->a16_0;_e16_0=_sh->e16_0;\
{_q4u32 _s1=_q4S1(_e16_0),_s0=_q4S0(_a16_0),_t1;R41W14_GA(64u);R41W14_GX(32u);\
_t1=_q4add3v(_cr16p,_s1,_rbh->f15^(_e16_0&_rbh->ef15_x));\
_e17_0=_q4add32(_dr16p,_t1);_a17_0=_q4add3v(_t1,_s0,_a16_0&_rbh->ab15_x);\
_st_0.e16_top=_e16_0;_st_0.a16_top=_a16_0;_st_0.S1v=_s1;_st_0.S0v=_s0;_st_0.e17=_e17_0;_st_0.a17=_a17_0;}\
_q4r16_step(&_st_0,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,26u,&_st_1,&_e17_1,&_a17_1);_e16_1=_st_1.e16_top;_a16_1=_st_1.a16_top;\
_q4r16_step(&_st_0,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,27u,&_st_2,&_e17_2,&_a17_2);_e16_2=_st_2.e16_top;_a16_2=_st_2.a16_top;\
_q4r16_step(&_st_1,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,27u,&_st_3,&_e17_3,&_a17_3);_e16_3=_st_3.e16_top;_a16_3=_st_3.a16_top;\
_q4r16_step(&_st_0,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,28u,&_st_4,&_e17_4,&_a17_4);_e16_4=_st_4.e16_top;_a16_4=_st_4.a16_top;\
_q4r16_step(&_st_1,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,28u,&_st_5,&_e17_5,&_a17_5);_e16_5=_st_5.e16_top;_a16_5=_st_5.a16_top;\
_q4r16_step(&_st_2,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,28u,&_st_6,&_e17_6,&_a17_6);_e16_6=_st_6.e16_top;_a16_6=_st_6.a16_top;\
_q4r16_step(&_st_3,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,28u,&_st_7,&_e17_7,&_a17_7);_e16_7=_st_7.e16_top;_a16_7=_st_7.a16_top;\
_q4r16_step(&_st_0,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,29u,&_st_8,&_e17_8,&_a17_8);_e16_8=_st_8.e16_top;_a16_8=_st_8.a16_top;\
_q4r16_step(&_st_1,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,29u,&_st_9,&_e17_9,&_a17_9);_e16_9=_st_9.e16_top;_a16_9=_st_9.a16_top;\
_q4r16_step(&_st_2,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,29u,&_st_10,&_e17_10,&_a17_10);_e16_10=_st_10.e16_top;_a16_10=_st_10.a16_top;\
_q4r16_step(&_st_3,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,29u,&_st_11,&_e17_11,&_a17_11);_e16_11=_st_11.e16_top;_a16_11=_st_11.a16_top;\
_q4r16_step(&_st_4,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,29u,&_st_12,&_e17_12,&_a17_12);_e16_12=_st_12.e16_top;_a16_12=_st_12.a16_top;\
_q4r16_step(&_st_5,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,29u,&_st_13,&_e17_13,&_a17_13);_e16_13=_st_13.e16_top;_a16_13=_st_13.a16_top;\
_q4r16_step(&_st_6,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,29u,&_st_14,&_e17_14,&_a17_14);_e16_14=_st_14.e16_top;_a16_14=_st_14.a16_top;\
_q4r16_step(&_st_7,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,29u,&_st_15,&_e17_15,&_a17_15);_e16_15=_st_15.e16_top;_a16_15=_st_15.a16_top;\
_q4r16_step(&_st_0,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_16,&_e17_16,&_a17_16);_e16_16=_st_16.e16_top;_a16_16=_st_16.a16_top;\
_q4r16_step(&_st_1,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_17,&_e17_17,&_a17_17);_e16_17=_st_17.e16_top;_a16_17=_st_17.a16_top;\
_q4r16_step(&_st_2,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_18,&_e17_18,&_a17_18);_e16_18=_st_18.e16_top;_a16_18=_st_18.a16_top;\
_q4r16_step(&_st_3,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_19,&_e17_19,&_a17_19);_e16_19=_st_19.e16_top;_a16_19=_st_19.a16_top;\
_q4r16_step(&_st_4,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_20,&_e17_20,&_a17_20);_e16_20=_st_20.e16_top;_a16_20=_st_20.a16_top;\
_q4r16_step(&_st_5,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_21,&_e17_21,&_a17_21);_e16_21=_st_21.e16_top;_a16_21=_st_21.a16_top;\
_q4r16_step(&_st_6,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_22,&_e17_22,&_a17_22);_e16_22=_st_22.e16_top;_a16_22=_st_22.a16_top;\
_q4r16_step(&_st_7,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_23,&_e17_23,&_a17_23);_e16_23=_st_23.e16_top;_a16_23=_st_23.a16_top;\
_q4r16_step(&_st_8,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_24,&_e17_24,&_a17_24);_e16_24=_st_24.e16_top;_a16_24=_st_24.a16_top;\
_q4r16_step(&_st_9,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_25,&_e17_25,&_a17_25);_e16_25=_st_25.e16_top;_a16_25=_st_25.a16_top;\
_q4r16_step(&_st_10,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_26,&_e17_26,&_a17_26);_e16_26=_st_26.e16_top;_a16_26=_st_26.a16_top;\
_q4r16_step(&_st_11,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_27,&_e17_27,&_a17_27);_e16_27=_st_27.e16_top;_a16_27=_st_27.a16_top;\
_q4r16_step(&_st_12,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_28,&_e17_28,&_a17_28);_e16_28=_st_28.e16_top;_a16_28=_st_28.a16_top;\
_q4r16_step(&_st_13,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_29,&_e17_29,&_a17_29);_e16_29=_st_29.e16_top;_a16_29=_st_29.a16_top;\
_q4r16_step(&_st_14,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_30,&_e17_30,&_a17_30);_e16_30=_st_30.e16_top;_a16_30=_st_30.a16_top;\
_q4r16_step(&_st_15,_rbh->f15,_rbh->ef15_x,_rbh->ab15_x,30u,&_st_31,&_e17_31,&_a17_31);_e16_31=_st_31.e16_top;_a16_31=_st_31.a16_top;\
_q4r16_b31(&_st_0,_ef31,_ab31,&_e17_32,&_a17_32);_e16_32=_st_0.e16_top^0x80000000u;_a16_32=_st_0.a16_top^0x80000000u;\
_q4r16_b31(&_st_1,_ef31,_ab31,&_e17_33,&_a17_33);_e16_33=_st_1.e16_top^0x80000000u;_a16_33=_st_1.a16_top^0x80000000u;\
_q4r16_b31(&_st_2,_ef31,_ab31,&_e17_34,&_a17_34);_e16_34=_st_2.e16_top^0x80000000u;_a16_34=_st_2.a16_top^0x80000000u;\
_q4r16_b31(&_st_3,_ef31,_ab31,&_e17_35,&_a17_35);_e16_35=_st_3.e16_top^0x80000000u;_a16_35=_st_3.a16_top^0x80000000u;\
_q4r16_b31(&_st_4,_ef31,_ab31,&_e17_36,&_a17_36);_e16_36=_st_4.e16_top^0x80000000u;_a16_36=_st_4.a16_top^0x80000000u;\
_q4r16_b31(&_st_5,_ef31,_ab31,&_e17_37,&_a17_37);_e16_37=_st_5.e16_top^0x80000000u;_a16_37=_st_5.a16_top^0x80000000u;\
_q4r16_b31(&_st_6,_ef31,_ab31,&_e17_38,&_a17_38);_e16_38=_st_6.e16_top^0x80000000u;_a16_38=_st_6.a16_top^0x80000000u;\
_q4r16_b31(&_st_7,_ef31,_ab31,&_e17_39,&_a17_39);_e16_39=_st_7.e16_top^0x80000000u;_a16_39=_st_7.a16_top^0x80000000u;\
_q4r16_b31(&_st_8,_ef31,_ab31,&_e17_40,&_a17_40);_e16_40=_st_8.e16_top^0x80000000u;_a16_40=_st_8.a16_top^0x80000000u;\
_q4r16_b31(&_st_9,_ef31,_ab31,&_e17_41,&_a17_41);_e16_41=_st_9.e16_top^0x80000000u;_a16_41=_st_9.a16_top^0x80000000u;\
_q4r16_b31(&_st_10,_ef31,_ab31,&_e17_42,&_a17_42);_e16_42=_st_10.e16_top^0x80000000u;_a16_42=_st_10.a16_top^0x80000000u;\
_q4r16_b31(&_st_11,_ef31,_ab31,&_e17_43,&_a17_43);_e16_43=_st_11.e16_top^0x80000000u;_a16_43=_st_11.a16_top^0x80000000u;\
_q4r16_b31(&_st_12,_ef31,_ab31,&_e17_44,&_a17_44);_e16_44=_st_12.e16_top^0x80000000u;_a16_44=_st_12.a16_top^0x80000000u;\
_q4r16_b31(&_st_13,_ef31,_ab31,&_e17_45,&_a17_45);_e16_45=_st_13.e16_top^0x80000000u;_a16_45=_st_13.a16_top^0x80000000u;\
_q4r16_b31(&_st_14,_ef31,_ab31,&_e17_46,&_a17_46);_e16_46=_st_14.e16_top^0x80000000u;_a16_46=_st_14.a16_top^0x80000000u;\
_q4r16_b31(&_st_15,_ef31,_ab31,&_e17_47,&_a17_47);_e16_47=_st_15.e16_top^0x80000000u;_a16_47=_st_15.a16_top^0x80000000u;\
_q4r16_b31(&_st_16,_ef31,_ab31,&_e17_48,&_a17_48);_e16_48=_st_16.e16_top^0x80000000u;_a16_48=_st_16.a16_top^0x80000000u;\
_q4r16_b31(&_st_17,_ef31,_ab31,&_e17_49,&_a17_49);_e16_49=_st_17.e16_top^0x80000000u;_a16_49=_st_17.a16_top^0x80000000u;\
_q4r16_b31(&_st_18,_ef31,_ab31,&_e17_50,&_a17_50);_e16_50=_st_18.e16_top^0x80000000u;_a16_50=_st_18.a16_top^0x80000000u;\
_q4r16_b31(&_st_19,_ef31,_ab31,&_e17_51,&_a17_51);_e16_51=_st_19.e16_top^0x80000000u;_a16_51=_st_19.a16_top^0x80000000u;\
_q4r16_b31(&_st_20,_ef31,_ab31,&_e17_52,&_a17_52);_e16_52=_st_20.e16_top^0x80000000u;_a16_52=_st_20.a16_top^0x80000000u;\
_q4r16_b31(&_st_21,_ef31,_ab31,&_e17_53,&_a17_53);_e16_53=_st_21.e16_top^0x80000000u;_a16_53=_st_21.a16_top^0x80000000u;\
_q4r16_b31(&_st_22,_ef31,_ab31,&_e17_54,&_a17_54);_e16_54=_st_22.e16_top^0x80000000u;_a16_54=_st_22.a16_top^0x80000000u;\
_q4r16_b31(&_st_23,_ef31,_ab31,&_e17_55,&_a17_55);_e16_55=_st_23.e16_top^0x80000000u;_a16_55=_st_23.a16_top^0x80000000u;\
_q4r16_b31(&_st_24,_ef31,_ab31,&_e17_56,&_a17_56);_e16_56=_st_24.e16_top^0x80000000u;_a16_56=_st_24.a16_top^0x80000000u;\
_q4r16_b31(&_st_25,_ef31,_ab31,&_e17_57,&_a17_57);_e16_57=_st_25.e16_top^0x80000000u;_a16_57=_st_25.a16_top^0x80000000u;\
_q4r16_b31(&_st_26,_ef31,_ab31,&_e17_58,&_a17_58);_e16_58=_st_26.e16_top^0x80000000u;_a16_58=_st_26.a16_top^0x80000000u;\
_q4r16_b31(&_st_27,_ef31,_ab31,&_e17_59,&_a17_59);_e16_59=_st_27.e16_top^0x80000000u;_a16_59=_st_27.a16_top^0x80000000u;\
_q4r16_b31(&_st_28,_ef31,_ab31,&_e17_60,&_a17_60);_e16_60=_st_28.e16_top^0x80000000u;_a16_60=_st_28.a16_top^0x80000000u;\
_q4r16_b31(&_st_29,_ef31,_ab31,&_e17_61,&_a17_61);_e16_61=_st_29.e16_top^0x80000000u;_a16_61=_st_29.a16_top^0x80000000u;\
_q4r16_b31(&_st_30,_ef31,_ab31,&_e17_62,&_a17_62);_e16_62=_st_30.e16_top^0x80000000u;_a16_62=_st_30.a16_top^0x80000000u;\
_q4r16_b31(&_st_31,_ef31,_ab31,&_e17_63,&_a17_63);_e16_63=_st_31.e16_top^0x80000000u;_a16_63=_st_31.a16_top^0x80000000u;\
r41v3_z16w14_build_trees(_sh,&_tr);\
_lq=_sh->lin0;\
_R41W14_EV(0,v000000,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(1,v000001,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(2,v000010,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(3,v000011,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_R41W14_EV(4,v000100,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(5,v000101,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(6,v000110,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(7,v000111,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_q4flip_b(&_lq,29u);_R41W14_EV(8,v001000,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(9,v001001,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(10,v001010,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(11,v001011,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_R41W14_EV(12,v001100,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(13,v001101,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(14,v001110,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(15,v001111,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_q4flip_b(&_lq,29u);_q4flip_b(&_lq,30u);_R41W14_EV(16,v010000,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(17,v010001,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(18,v010010,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(19,v010011,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_R41W14_EV(20,v010100,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(21,v010101,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(22,v010110,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(23,v010111,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_q4flip_b(&_lq,29u);_R41W14_EV(24,v011000,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(25,v011001,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(26,v011010,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(27,v011011,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_R41W14_EV(28,v011100,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(29,v011101,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(30,v011110,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(31,v011111,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_q4flip_b(&_lq,29u);_q4flip_b(&_lq,30u);_q4flip_b(&_lq,31u);_R41W14_EV(32,v100000,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(33,v100001,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(34,v100010,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(35,v100011,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_R41W14_EV(36,v100100,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(37,v100101,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(38,v100110,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(39,v100111,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_q4flip_b(&_lq,29u);_R41W14_EV(40,v101000,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(41,v101001,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(42,v101010,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(43,v101011,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_R41W14_EV(44,v101100,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(45,v101101,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(46,v101110,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(47,v101111,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_q4flip_b(&_lq,29u);_q4flip_b(&_lq,30u);_R41W14_EV(48,v110000,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(49,v110001,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(50,v110010,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(51,v110011,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_R41W14_EV(52,v110100,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(53,v110101,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(54,v110110,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(55,v110111,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_q4flip_b(&_lq,29u);_R41W14_EV(56,v111000,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(57,v111001,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(58,v111010,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(59,v111011,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_q4flip_b(&_lq,28u);_R41W14_EV(60,v111100,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(61,v111101,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_q4flip_b(&_lq,27u);_R41W14_EV(62,v111110,out_var,cb_stmt);\
_q4flip_b(&_lq,26u);_R41W14_EV(63,v111111,out_var,cb_stmt);\
}while(0)
#endif
AI U _q4sb_to_w15lo(U sb_abs){U base=sb_abs>>5u,gi=sb_abs&31u,g0=gi^(gi>>1u);U g=(((g0>>0u)&1u)<<4u)|(((g0>>1u)&1u)<<3u)|(((g0>>2u)&1u)<<2u)|(((g0>>3u)&1u)<<1u)|((g0>>4u)&1u);Y base|(((g>>0u)&1u)<<5u)|(((g>>1u)&1u)<<6u)|(((g>>2u)&1u)<<7u)|(((g>>3u)&1u)<<16u)|(((g>>4u)&1u)<<25u);}
LN _a4 r41_v714_hoist_bh(U c26,U c28,U c29,U f14,_q4bh_t*bh){_a1 _a7 U k15[15]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u};U w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15;U bw[16];r41v3_z16w14_init_b0(c26,c28,c29,f14,&w0,&w1,&w2,&w3,&w4,&w5,&w6,&w7,&w8,&w9,&w10,&w11,&w12,&w13,&w14,&w15);bw[0]=w0;bw[1]=w1;bw[2]=w2;bw[3]=w3;bw[4]=w4;bw[5]=w5;bw[6]=w6;bw[7]=w7;bw[8]=w8;bw[9]=w9;bw[10]=w10;bw[11]=w11;bw[12]=w12;bw[13]=w13;bw[14]=w14;bw[15]=0u;U a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;for(U r=0u;r<15u;r++){U t1=h+_q4S1(e)+_q4ch(e,f,g)+k15[r]+bw[r];U t2=_q4S0(a)+((a&b)^(a&c)^(b&c));h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}U t1_15=h+_q4S1(e)+_q4ch(e,f,g)+0xc19bf174u;bh->a15=a;bh->b15=b;bh->c15=c;bh->e15=e;bh->f15=f;bh->g15=g;bh->a16_b0=t1_15+_q4S0(a)+((a&b)^(a&c)^(b&c));bh->e16_b0=d+t1_15;bh->c26=c26;bh->c28=c28;bh->c29=c29;bh->c_r16=g+0xe49b69c1u;bh->c_r17=f+0xefbe4786u;bh->c_r18=e+0x0fc19dc6u;bh->ef15_x=e^f;bh->ab15_x=a^b;bh->w14=f14;}
LN _a4 r41_v714_eval64_wrap(_a7 _q4bh_t*bh,U sb_abs,_q4sh_t*sh,_q4gray_t*gs,U o64[64]){_q4out_t out;r41v3_z16w14_gray32_update(bh,sb_abs>>5u,sb_abs&31u,sh,gs);R41V3_Z16W14_EVAL_64LANES(bh,sh,out,o64[_dc7_q]=out.a);}
#endif
#define R41_SUBS_PER_BATCH 52u
#define R41_OUTERS_PER_BATCH 1u
#define R41_BATCHES_PER_OUTER 19u
_2g(R41_SUBS_PER_BATCH*R41_BATCHES_PER_OUTER<=1024u,"fits Z15=16");
_2g((R41_MAX_CORES%R41_CHUNKS_C)==0u,"R41_MAX_CORES divisible by R41_CHUNKS_C");
_2g((R41_BATCH_B&(R41_BATCH_B-1u))==0u&&R41_BATCH_B>=64u&&R41_BATCH_B<=4096u,"R41_BATCH_B pow2 64..4096");
_2g(_x3>=64u&&_x3<=16384u,"R41_CHUNK_CORES in 64..16384");
_2g(R41_CE_K_STORE==25u,"v8 ONL KEY23 packs inv(24)|k23(23:1)|tag(0)");
_2g(R41_CE_K_SORT>=10u&&R41_CE_K_SORT<=32u,"R41_CE_K_SORT in 10..32");
_2g(R41_CE_ADJ_M>=1u&&R41_CE_ADJ_M<=11u,"R41_CE_ADJ_M in 1..11");
_2g((R41_SUBS_PER_BATCH*64u)<=_yF,"OC B_FILL fits outer");
_a1 U g_c_A40[R41_MAX_CORES]A32;
#define R41_PAY_BYTES 52u
#if R41_K32_MODE
_2g(R41_KREY_STRIDE<=1024u,"age fits in 10 bits");
#else
_2g(R41_KREY_STRIDE<=2048u,"age fits in 11 bits");
#endif
_2g(R41_MAX_CORES<=8192u,"R41_MAX_CORES fits ab=8 lo_bm & 8192 Batcher sort");
#if R41_K32_MODE
_2g((R41_MAX_CORES%1024u)==0u||(R41_MAX_CORES==7168u),"lo_bm exact");
#endif
_2g(R41_MAX_CORES*R41_PAY_BYTES==R41_PAY_W256*32u,"pay w256 aligned");
_a8 _bD{U w[8];}pw256_t;_2g(sizeof(pw256_t)==32u,"w256 sz");
_a1 pw256_t g_c_pay[R41_PAY_W256]A32;
_a1 U g_store_cnt=0u;
#if R41_K32_MODE
_a1 U g_c_lo_bm[R41_MAX_CORES/32u]A32;_a1 U g_c_lo_s2[8]A32;_a1 U g_c_lo_s1=0u;_a1 U g_evict_cnt=0u;_a1 U g_c_hi_cnt=0u;
AI _a4 lo_bm_set(U idx){U bw=idx>>5u,blk=bw>>5u,off=bw&31u;g_c_lo_bm[bw]|=(1u<<(idx&31u));g_c_lo_s2[blk]|=(1u<<off);g_c_lo_s1|=(1u<<blk);}
AI U lo_bm_pop(U*out_idx){if(!g_c_lo_s1)Y 0u;U blk=pp_ctz32(g_c_lo_s1);U s2=g_c_lo_s2[blk];if(!s2)Y 0u;U off=pp_ctz32(s2);U bw=(blk<<5u)|off;if(bw>=R41_MAX_CORES/32u)Y 0u;U wv=g_c_lo_bm[bw];if(!wv)Y 0u;U bi=pp_ctz32(wv);U nw=wv&~(1u<<bi);g_c_lo_bm[bw]=nw;if(!nw){U ns2=s2&~(1u<<off);g_c_lo_s2[blk]=ns2;if(!ns2)g_c_lo_s1&=~(1u<<blk);}*out_idx=(bw<<5u)|bi;Y 1u;}
#endif
_a1 U _xM[8],_xS[16],g_rep_wr7,g_rep_wr8,g_rep_wr9;_a1 u16 _0R=0;_a1 U _Y1=0,_xT=0,_yK=0;
AI _a4 pay_rd_w256(U idx,U v[13]){if(idx>=R41_MAX_CORES){_F(i,13)v[i]=0u;Y;}U wi=idx+(idx<<2u)+(idx<<3u),w0=wi>>3u,s=wi&7u;pw256_t a=g_c_pay[w0],b=g_c_pay[w0+1u],c={{0}};if(s>=4u&&w0+2u<R41_PAY_W256)c=g_c_pay[w0+2u];U x[20];_F(i,8){x[i]=a.w[i];x[i+8]=b.w[i];}_F(i,4)x[i+16]=c.w[i];U s4=s&4u,s2=s&2u,s1=s&1u;_F(i,16)x[i]=s4?x[i+4u]:x[i];_F(i,14)x[i]=s2?x[i+2u]:x[i];_F(i,13)v[i]=s1?x[i+1u]:x[i];}
AI _a4 pay_wr_w256(U idx,_a7 U v[13]){if(idx>=R41_MAX_CORES)Y;U wi=idx+(idx<<2u)+(idx<<3u),w0=wi>>3u,s=wi&7u;pw256_t a=g_c_pay[w0],b=g_c_pay[w0+1u],c={{0}};if(s>=4u&&w0+2u<R41_PAY_W256)c=g_c_pay[w0+2u];U x[20],y[20];_F(i,8){x[i]=a.w[i];x[i+8]=b.w[i];}_F(i,4)x[i+16]=c.w[i];_F(i,13)y[i]=v[i];y[13]=v[12];U s1=s&1u,s2=s&2u,s4=s&4u;for(U i=12u;i>=1u;i--)y[i]=s1?y[i-1u]:y[i];y[15]=y[13];y[14]=y[12];for(U i=13u;i>=2u;i--)y[i]=s2?y[i-2u]:y[i];_F(i,4)y[16u+i]=y[12u+i];for(U i=15u;i>=4u;i--)y[i]=s4?y[i-4u]:y[i];_F(i,20){U m=(i>=7u&&i<=12u)?1u:(U)(i>=s&&i<s+13u);x[i]=m?y[i]:x[i];}_F(i,8){a.w[i]=x[i];b.w[i]=x[i+8];}_F(i,4)c.w[i]=x[i+16];g_c_pay[w0]=a;g_c_pay[w0+1u]=b;if(s>=4u&&w0+2u<R41_PAY_W256)g_c_pay[w0+2u]=c;}
AI _a4 pay_pack_52b(U*d,U ctr0,U ctr1,U ctr2,u16 age,u8 wid,u16 d13_id,u8 uw,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15){
#if R41_K32_MODE
U meta=((U)age&0x3FFu)|((((U)wid>>4)&1u)<<10)|(((U)wid&7u)<<11)|(((U)d13_id&0x7FFu)<<14)|(((U)uw&0x1Fu)<<25)|((((U)wid>>3)&1u)<<30)|((((U)d13_id>>11)&1u)<<31);
#else
U meta=((U)age&0x7FFu)|(((U)wid&7u)<<11)|(((U)d13_id&0x7FFu)<<14)|(((U)uw&0x1Fu)<<25)|((((U)wid>>3)&1u)<<30)|((((U)d13_id>>11)&1u)<<31);
#endif
d[0]=ctr0;d[1]=ctr1;d[2]=ctr2;d[3]=meta;d[4]=wl7;d[5]=wl8;d[6]=wl9;d[7]=wl10;d[8]=wl11;d[9]=wl12;d[10]=wl13;d[11]=wl14;d[12]=wl15;}
AI _a4 pay_unpack_52b(_a7 U*q,U*ctr0,U*ctr1,U*ctr2,u16*age,u8*wid,u16*d13_id,u8*uw,U wl[9]){*ctr0=q[0];*ctr1=q[1];*ctr2=q[2];U meta=q[3];
#if R41_K32_MODE
*age=(u16)(meta&0x3FFu);*wid=(u8)(((meta>>11)&7u)|(((meta>>30)&1u)<<3)|(((meta>>10)&1u)<<4));
#else
*age=(u16)(meta&0x7FFu);*wid=(u8)(((meta>>11)&7u)|(((meta>>30)&1u)<<3));
#endif
*d13_id=(u16)(((meta>>14)&0x7FFu)|(((meta>>31)&1u)<<11u));*uw=(u8)((meta>>25)&0x1Fu);_F(i,9)wl[i]=q[4u+i];}
#if R41_K32_MODE
#if R41_HI_MODE==0
AI U r41_is_top8_wid(U wid){Y(((wid^(wid>>1u))&4u)==0u)?1u:0u;}
#elif R41_HI_MODE==1
AI U r41_is_top8_wid(U wid){Y((wid&8u)==0u)?1u:0u;}
#elif R41_HI_MODE==2
AI U r41_is_top8_wid(U wid){Y((wid&12u)==0u)?1u:0u;}
#elif R41_HI_MODE==3
AI U r41_is_top8_wid(U wid){Y((wid&12u)!=8u)?1u:0u;}
#endif
#endif
LN void phase1_sort_cores(void){u32 n=_yf;for(U z=n;z<R41_MAX_CORES;z++)g_c_A40[z]=0xFFFFFFFFu;
for(U p=1u;p<8192u;p<<=1){U pm=p<<1;for(U k=p;k>0u;k>>=1){U j0=(k==p)?0u:k,st=k<<1;for(U j=j0;j+k<8192u;j+=st){_F(i,k){U lo=j+i,hi=lo+k;if(((lo^hi)<pm)&&hi<n){U a=g_c_A40[lo],b=g_c_A40[hi];if(rl32(a,9u)>rl32(b,9u)){g_c_A40[lo]=b;g_c_A40[hi]=a;U pa[13],pb[13];pay_rd_w256(lo,pa);pay_rd_w256(hi,pb);pay_wr_w256(lo,pb);pay_wr_w256(hi,pa);}}}}}}}
#define OC_K_LVL 6u
#define OC_H_BITS 7u
#define OC_D_DROP 0u
#define OC_KEY_BITS 23u
#define OC_B_SLOTS 4096u
#define OC_B_FILL 3328u
#define OC_M_CORES R41_MAX_CORES
#define OC_T_BITS 12u
#ifndef OC_TW_BKT
#define OC_TW_BKT 10u
#endif
#ifndef OC_ST1_CAP
#define OC_ST1_CAP 2636u
#endif
#ifndef OC_ST2_CAP
#define OC_ST2_CAP 451u
#endif
#ifndef OC_BI_CAP
#define OC_BI_CAP 11u
#endif
#ifndef OC_R_DC_CAP
#define OC_R_DC_CAP 14u
#endif
#define OC_ON_HIT_FN r41_v710_oc_on_hit
static uint32_t r41_v710_oc_on_hit(uint32_t ci, uint32_t a40_full, uint32_t bi);
#ifndef R41_V710_OROFFCOMPACT_H
#define R41_V710_OROFFCOMPACT_H
typedef uint8_t  oc_u8;
typedef uint16_t oc_u16;
typedef uint32_t oc_u32;
typedef uint64_t oc_u64;
#ifndef OC_K_LVL
#define OC_K_LVL 6u
#endif
#ifndef OC_H_BITS
#define OC_H_BITS 7u
#endif
#ifndef OC_D_DROP
#define OC_D_DROP 0u
#endif
#ifndef OC_KEY_BITS
#define OC_KEY_BITS 23u
#endif
#ifndef OC_B_SLOTS
#define OC_B_SLOTS 4096u
#endif
#ifndef OC_B_FILL
#define OC_B_FILL 3328u
#endif
#ifndef OC_M_CORES
#define OC_M_CORES 10240u
#endif
#ifndef OC_T_BITS
#define OC_T_BITS 12u
#endif
#ifndef OC_TW_BKT
#define OC_TW_BKT 12u
#endif
#ifndef OC_ST1_CAP
#define OC_ST1_CAP 3709u
#endif
#ifndef OC_ST2_CAP
#define OC_ST2_CAP 621u
#endif
#ifndef OC_BI_CAP
#define OC_BI_CAP 11u
#endif
#ifndef OC_R_DC_CAP
#define OC_R_DC_CAP 17u
#endif
#define OC_C_BKTS    (1u << OC_K_LVL)
#define OC_S_LEAF    (OC_B_SLOTS >> OC_K_LVL)
#define OC_W_LEAF    (OC_S_LEAF >> 5u)
#define OC_KB_DRAW   (OC_KEY_BITS - OC_D_DROP)
#define OC_KB_BKT    (OC_KB_DRAW - OC_K_LVL)
#define OC_REM_B     (OC_KB_DRAW - OC_K_LVL - OC_H_BITS)
#define OC_TOP_B     (32u - OC_KEY_BITS)
#define OC_S1_B      ((OC_REM_B > 3u) ? 3u : OC_REM_B)
#define OC_S2_B      (OC_REM_B - OC_S1_B)
#define OC_B_WORDS   (OC_B_SLOTS >> 5u)
#define OC_T_WORDS   ((OC_B_FILL + 31u) >> 5u)
#define OC_T_WORDS4  (((OC_T_WORDS + 3u) >> 2u) << 2u)
#define OC_EF_BKTS   (1u << (OC_K_LVL + OC_H_BITS))
#define OC_LEAVES_BKT (1u << OC_H_BITS)
#define OC_TICKS_BKT (OC_TW_BKT * 32u)
#define OC_MPC       (OC_TICKS_BKT - OC_LEAVES_BKT)
#define OC_TAPE_WORDS (OC_C_BKTS * OC_TW_BKT)
#define OC_KEY_MASK  ((1u << OC_KEY_BITS) - 1u)
#define OC_N_SUB64   (OC_B_FILL >> 6u)
_Static_assert(OC_W_LEAF == 1u || OC_W_LEAF == 2u, "OC_W_LEAF must be 1 or 2");
_Static_assert((OC_B_FILL & 63u) == 0u, "OC_B_FILL must be multiple of 64");
_Static_assert((OC_B_SLOTS & (OC_B_SLOTS - 1u)) == 0u, "OC_B_SLOTS must be power of 2");
_Static_assert(OC_H_BITS >= 3u && OC_H_BITS <= 8u, "OC_H_BITS in 3..8");
_Static_assert(OC_T_BITS >= 8u && OC_T_BITS <= 16u, "OC_T_BITS in 8..16");
_Static_assert(OC_REM_B >= 1u && OC_TOP_B >= 1u && OC_TOP_B <= 16u, "valid REM_B/TOP_B");
_Static_assert(OC_TICKS_BKT > OC_LEAVES_BKT, "OC_MPC > 0");
_Static_assert(OC_D_DROP == 0u, "fixed-address tape requires OC_D_DROP == 0");
#define OC_AI static inline __attribute__((always_inline))
#define OC_LN static __attribute__((noinline))
#define OC_A32 __attribute__((aligned(32)))
static oc_u32 g_oc_draw_k_bp[OC_KB_DRAW][OC_B_WORDS] OC_A32;
static oc_u32 g_oc_draw_t_bp[OC_T_BITS][OC_T_WORDS4] OC_A32;
static oc_u32 g_oc_v_bp[OC_B_WORDS] OC_A32;
static oc_u16 g_oc_cnt_all[2u * OC_B_WORDS] OC_A32;
static oc_u16 g_oc_z_all[2u * OC_B_WORDS] OC_A32;
#ifndef OC_EXT_TAPE
static oc_u32 g_oc_tape_ic[OC_TAPE_WORDS] OC_A32;
static oc_u32 g_oc_tape_k[OC_REM_B][OC_TAPE_WORDS] OC_A32;
static oc_u32 g_oc_tape_a[OC_TOP_B][OC_TAPE_WORDS] OC_A32;
#endif
static oc_u32 g_oc_ci_base[OC_C_BKTS] OC_A32;
static oc_u32 g_oc_tape_ovf = 0u;
OC_AI oc_u32 oc_popcnt32(oc_u32 x) {
x = x - ((x >> 1u) & 0x55555555u);
x = (x & 0x33333333u) + ((x >> 2u) & 0x33333333u);
x = (x + (x >> 4u)) & 0x0F0F0F0Fu;
x = x + (x >> 8u);
x = x + (x >> 16u);
return x & 0x3Fu;
}
OC_AI oc_u32 oc_take_k_ones(oc_u32 x, oc_u32 k, oc_u32 *out_pop) {
oc_u32 s1 = (x & 0x55555555u) + ((x >> 1u) & 0x55555555u);
oc_u32 s2 = (s1 & 0x33333333u) + ((s1 >> 2u) & 0x33333333u);
oc_u32 s4 = (s2 & 0x0F0F0F0Fu) + ((s2 >> 4u) & 0x0F0F0F0Fu);
oc_u32 s8 = (s4 & 0x00FF00FFu) + ((s4 >> 8u) & 0x00FF00FFu);
oc_u32 pop = (s8 & 0x1Fu) + ((s8 >> 16u) & 0x1Fu);
*out_pop = pop;
oc_u32 rem = k, pos = 0u, v4 = s4, v2 = s2, v1 = s1, vx = x;
oc_u32 c16 = s8 & 0x1Fu, g16 = (oc_u32)(rem >= c16), m16 = 0u - g16;
rem -= c16 & m16; pos += 16u & m16;
v4 = g16 ? (v4 >> 16u) : v4; v2 = g16 ? (v2 >> 16u) : v2; v1 = g16 ? (v1 >> 16u) : v1; vx = g16 ? (vx >> 16u) : vx;
oc_u32 c8 = v4 & 0x0Fu, g8 = (oc_u32)(rem >= c8), m8 = 0u - g8;
rem -= c8 & m8; pos += 8u & m8;
v2 = g8 ? (v2 >> 8u) : v2; v1 = g8 ? (v1 >> 8u) : v1; vx = g8 ? (vx >> 8u) : vx;
oc_u32 c4 = v2 & 0x07u, g4 = (oc_u32)(rem >= c4), m4 = 0u - g4;
rem -= c4 & m4; pos += 4u & m4;
v1 = g4 ? (v1 >> 4u) : v1; vx = g4 ? (vx >> 4u) : vx;
oc_u32 c2 = v1 & 0x03u, g2 = (oc_u32)(rem >= c2), m2 = 0u - g2;
rem -= c2 & m2; pos += 2u & m2;
vx = g2 ? (vx >> 2u) : vx;
pos += (oc_u32)(rem >= (vx & 1u));
oc_u32 lt = 0u - (oc_u32)(k < pop);
oc_u32 b = 1u;
b = (pos & 1u) ? (b << 1u) : b;
b = (pos & 2u) ? (b << 2u) : b;
b = (pos & 4u) ? (b << 4u) : b;
b = (pos & 8u) ? (b << 8u) : b;
b = (pos & 16u) ? (b << 16u) : b;
return ((lt & (b - 1u)) | (~lt)) & x;
}
OC_AI oc_u32 oc_mask_ge_zr(oc_u32 zR_rel, oc_u32 sw_all_mask) {
oc_u32 gt0 = 0u - (oc_u32)(zR_rel > 0u);
oc_u32 lt32 = 0u - (oc_u32)(zR_rel < 32u);
oc_u32 b = 1u;
b = (zR_rel & 1u) ? (b << 1u) : b;
b = (zR_rel & 2u) ? (b << 2u) : b;
b = (zR_rel & 4u) ? (b << 4u) : b;
b = (zR_rel & 8u) ? (b << 8u) : b;
b = (zR_rel & 16u) ? (b << 16u) : b;
oc_u32 lt_m = ((b - 1u) & gt0 & lt32) | (~lt32);
return (~lt_m) ^ sw_all_mask;
}
OC_AI void oc_word_sw_masks(oc_u32 mark_w, oc_u32 z32, oc_u32 sw_out[5]) {
oc_u32 s1 = (mark_w & 0x55555555u) + ((mark_w >> 1u) & 0x55555555u);
oc_u32 s2 = (s1 & 0x33333333u) + ((s1 >> 2u) & 0x33333333u);
oc_u32 s4 = (s2 & 0x0F0F0F0Fu) + ((s2 >> 4u) & 0x0F0F0F0Fu);
oc_u32 s8 = (s4 & 0x00FF00FFu) + ((s4 >> 8u) & 0x00FF00FFu);
oc_u32 mL16 = s8 & 0x1Fu, zL16 = z32 & 15u, zR16 = (zL16 + mL16) & 15u;
sw_out[4] = oc_mask_ge_zr(zR16, 0u - (((z32 + mL16) >> 4u) & 1u)) & 0x0000FFFFu;
oc_u32 mL8_0 = s4 & 0x0Fu, mL8_1 = (s4 >> 16u) & 0x0Fu;
oc_u32 zL8_0 = zL16 & 7u, zL8_1 = zR16 & 7u;
oc_u32 zR8_0 = (zL8_0 + mL8_0) & 7u, zR8_1 = (zL8_1 + mL8_1) & 7u;
oc_u32 m8_0 = (~((1u << zR8_0) - 1u)) ^ (0u - (((zL16 + mL8_0) >> 3u) & 1u));
oc_u32 m8_1 = (~((1u << zR8_1) - 1u)) ^ (0u - (((zR16 + mL8_1) >> 3u) & 1u));
sw_out[3] = (m8_0 & 0x00FFu) | ((m8_1 & 0x00FFu) << 16u);
oc_u32 z8[4] = { zL8_0, zR8_0, zL8_1, zR8_1 }, z4[8], sw2 = 0u;
for (oc_u32 n = 0u; n < 4u; n++) {
oc_u32 mL = (s2 >> (n * 8u)) & 7u, z = z8[n], zL = z & 3u, zR = (zL + mL) & 3u;
sw2 |= (((~((1u << zR) - 1u)) ^ (0u - (((z + mL) >> 2u) & 1u))) & 0xFu) << (n * 8u);
z4[2u * n] = zL; z4[2u * n + 1u] = zR;
}
sw_out[2] = sw2;
oc_u32 z2[16], sw1 = 0u;
for (oc_u32 n = 0u; n < 8u; n++) {
oc_u32 mL = (s1 >> (n * 4u)) & 3u, z = z4[n], zL = z & 1u, zR = (zL + mL) & 1u;
sw1 |= (((~((1u << zR) - 1u)) ^ (0u - (((z + mL) >> 1u) & 1u))) & 0x3u) << (n * 4u);
z2[2u * n] = zL; z2[2u * n + 1u] = zR;
}
sw_out[1] = sw1;
oc_u32 z0_m = 0u;
for (oc_u32 n = 0u; n < 16u; n++) z0_m |= z2[n] << (n * 2u);
oc_u32 m0 = mark_w & 0x55555555u, m1 = (mark_w >> 1u) & 0x55555555u;
sw_out[0] = (m0 ^ m1) & (m1 ^ z0_m);
}
OC_AI oc_u32 oc_apply_sw5(oc_u32 x, const oc_u32 sw[5]) {
oc_u32 df;
df = (x ^ (x >> 1u)) & sw[0];  x ^= df ^ (df << 1u);
df = (x ^ (x >> 2u)) & sw[1];  x ^= df ^ (df << 2u);
df = (x ^ (x >> 4u)) & sw[2];  x ^= df ^ (df << 4u);
df = (x ^ (x >> 8u)) & sw[3];  x ^= df ^ (df << 8u);
df = (x ^ (x >> 16u)) & sw[4]; x ^= df ^ (df << 16u);
return x;
}
OC_AI void oc_store_16_lanes(oc_u32 sb_idx, oc_u32 qm, const oc_u32 o16[16]) {
oc_u32 word_idx = (sb_idx << 1u) | (qm >> 1u);
oc_u32 lane_sh = (qm & 1u) << 4u;
if ((qm & 1u) == 0u) {
for (oc_u32 p = 0u; p < OC_KB_DRAW; p++) g_oc_draw_k_bp[p][word_idx] = 0u;
for (oc_u32 p = 0u; p < OC_T_BITS; p++) g_oc_draw_t_bp[p][word_idx] = 0u;
}
oc_u32 kp[OC_KB_DRAW], tp[OC_T_BITS];
for (oc_u32 p = 0u; p < OC_KB_DRAW; p++) kp[p] = 0u;
for (oc_u32 p = 0u; p < OC_T_BITS; p++) tp[p] = 0u;
for (oc_u32 q = 0u; q < 16u; q++) {
oc_u32 kv = o16[q] & OC_KEY_MASK;
for (oc_u32 p = 0u; p < OC_KB_DRAW; p++) kp[p] |= ((kv >> p) & 1u) << q;
for (oc_u32 p = 0u; p < OC_T_BITS; p++)  tp[p] |= ((kv >> p) & 1u) << q;
}
for (oc_u32 p = 0u; p < OC_KB_DRAW; p++) g_oc_draw_k_bp[p][word_idx] |= kp[p] << lane_sh;
for (oc_u32 p = 0u; p < OC_T_BITS; p++)  g_oc_draw_t_bp[p][word_idx] |= tp[p] << lane_sh;
}
OC_LN void oc_split_block(oc_u32 w0, oc_u32 m, oc_u32 Lm, oc_u32 bit_pos) {
oc_u32 nw = m >> 5u, half = m >> 1u;
oc_u32 n1 = 0u, n0 = 0u;
for (oc_u32 w = 0u; w < nw; w++) {
oc_u32 vw = g_oc_v_bp[w0 + w], bw = g_oc_draw_k_bp[bit_pos][w0 + w];
oc_u32 m1 = vw & bw;
g_oc_draw_k_bp[bit_pos][w0 + w] = m1;
n1 += oc_popcnt32(m1);
n0 += oc_popcnt32(vw & ~bw);
}
oc_u32 c1 = (oc_u32)(n1 > half), c0 = (oc_u32)(n0 > half);
oc_u32 mc1 = 0u - c1, mc0 = 0u - c0, mca = ~(mc1 | mc0);
oc_u32 rem = c1 ? (n1 - half) : (c0 ? (n0 - half) : (half - n1));
for (oc_u32 w = 0u; w < nw; w++) {
oc_u32 vw = g_oc_v_bp[w0 + w], m1 = g_oc_draw_k_bp[bit_pos][w0 + w], m0 = vw & ~m1;
oc_u32 src = (m1 & mc1) | (m0 & mc0) | ((~vw) & mca);
oc_u32 pop = 0u;
oc_u32 sel = oc_take_k_ones(src, rem, &pop);
rem = (rem > pop) ? (rem - pop) : 0u;
g_oc_draw_k_bp[bit_pos][w0 + w] = (m1 & ~(sel & mc1)) | ((~vw) & mc0) | (sel & (mca | mc0));
g_oc_v_bp[w0 + w] = vw & ~(sel & (mc1 | mc0));
}
oc_u32 L_ext = Lm - 5u;
for (oc_u32 w = 0u; w < nw; w++) g_oc_cnt_all[nw + w] = (oc_u16)oc_popcnt32(g_oc_draw_k_bp[bit_pos][w0 + w]);
for (oc_u32 idx = nw - 1u; idx >= 1u; idx--) g_oc_cnt_all[idx] = (oc_u16)(g_oc_cnt_all[idx << 1u] + g_oc_cnt_all[(idx << 1u) | 1u]);
g_oc_z_all[1] = (oc_u16)half;
oc_u32 base = 1u;
for (oc_u32 lvl = 0u; lvl < L_ext; lvl++) {
oc_u32 nn = 1u << lvl, h_sz = half >> lvl, h_mask = h_sz - 1u;
for (oc_u32 j = 0u; j < nn; j++) {
oc_u32 idx = base + j, z = g_oc_z_all[idx], mL = g_oc_cnt_all[idx << 1u];
g_oc_z_all[idx << 1u] = (oc_u16)(z & h_mask);
g_oc_z_all[(idx << 1u) | 1u] = (oc_u16)((z + mL) & h_mask);
}
base <<= 1u;
}
for (oc_u32 w = 0u; w < nw; w++) {
oc_u32 sw5[5];
oc_word_sw_masks(g_oc_draw_k_bp[bit_pos][w0 + w], (oc_u32)g_oc_z_all[nw + w], sw5);
g_oc_v_bp[w0 + w] = oc_apply_sw5(g_oc_v_bp[w0 + w], sw5);
for (oc_u32 p = 0u; p < bit_pos; p++) g_oc_draw_k_bp[p][w0 + w] = oc_apply_sw5(g_oc_draw_k_bp[p][w0 + w], sw5);
}
for (oc_u32 si = 0u; si < L_ext; si++) {
oc_u32 s = 5u + si, lvl = (L_ext - 1u) - si, nn = 1u << lvl;
oc_u32 w_half = 1u << si, h_sz = w_half << 5u, h_mask = h_sz - 1u;
for (oc_u32 j = 0u; j < nn; j++) {
oc_u32 idx = nn + j, z = g_oc_z_all[idx], mL = g_oc_cnt_all[idx << 1u];
oc_u32 zR = (z + mL) & h_mask, swa = 0u - (((z + mL) >> s) & 1u);
oc_u32 wb = w0 + j * (w_half << 1u);
for (oc_u32 wo = 0u; wo < w_half; wo++) {
oc_u32 e0 = wo << 5u;
oc_u32 zR_rel = (zR <= e0) ? 0u : ((zR >= e0 + 32u) ? 32u : (zR - e0));
oc_u32 sw_w = oc_mask_ge_zr(zR_rel, swa);
oc_u32 wu = wb + wo, wv = wu + w_half;
oc_u32 dm = (g_oc_v_bp[wu] ^ g_oc_v_bp[wv]) & sw_w;
g_oc_v_bp[wu] ^= dm; g_oc_v_bp[wv] ^= dm;
for (oc_u32 p = 0u; p < bit_pos; p++) {
dm = (g_oc_draw_k_bp[p][wu] ^ g_oc_draw_k_bp[p][wv]) & sw_w;
g_oc_draw_k_bp[p][wu] ^= dm; g_oc_draw_k_bp[p][wv] ^= dm;
}
}
}
}
}
OC_LN void oc_partition(void) {
oc_u32 lm0 = 0u;
for (oc_u32 tmp = OC_B_SLOTS; tmp > 1u; tmp >>= 1u) lm0++;
for (oc_u32 w = 0u; w < OC_B_WORDS; w++) g_oc_v_bp[w] = (w < (OC_B_FILL >> 5u)) ? 0xFFFFFFFFu : 0u;
for (oc_u32 l = 0u; l < OC_K_LVL; l++) {
oc_u32 nb = 1u << l, m = OC_B_SLOTS >> l, Lm = lm0 - l, bit_pos = (OC_KB_DRAW - 1u) - l;
for (oc_u32 b = 0u; b < nb; b++) oc_split_block(b * (m >> 5u), m, Lm, bit_pos);
}
}
OC_LN void oc_tape_build(const oc_u32 *sorted_cores_a40, oc_u32 n_cores) {
for (oc_u32 wi = 0u; wi < OC_TAPE_WORDS; wi++) {
g_oc_tape_ic[wi] = 0u;
for (oc_u32 b = 0u; b < OC_REM_B; b++) g_oc_tape_k[b][wi] = 0u;
for (oc_u32 b = 0u; b < OC_TOP_B; b++) g_oc_tape_a[b][wi] = 0u;
}
g_oc_tape_ovf = 0u;
oc_u32 lim = (n_cores <= OC_M_CORES) ? n_cores : OC_M_CORES;
oc_u32 ci = 0u;
for (oc_u32 p = 0u; p < OC_C_BKTS; p++) {
g_oc_ci_base[p] = ci;
oc_u32 wbase = p * OC_TW_BKT;
oc_u32 pos = 0u, cnt_p = 0u;
for (oc_u32 h = 0u; h < OC_LEAVES_BKT; h++) {
oc_u32 target_hi = (p << OC_H_BITS) | h;
while (ci < lim) {
oc_u32 a40 = sorted_cores_a40[ci];
oc_u32 k23 = a40 & OC_KEY_MASK;
oc_u32 hi = k23 >> OC_REM_B;
if (hi != target_hi) break;
ci++;
if (cnt_p < OC_MPC) {
oc_u32 wi = wbase + (pos >> 5u);
oc_u32 sh = pos & 31u;
g_oc_tape_ic[wi] |= (1u << sh);
oc_u32 k_rem = k23 & ((1u << OC_REM_B) - 1u);
oc_u32 a_top = a40 >> OC_KEY_BITS;
for (oc_u32 b = 0u; b < OC_REM_B; b++) g_oc_tape_k[b][wi] |= ((k_rem >> b) & 1u) << sh;
for (oc_u32 b = 0u; b < OC_TOP_B; b++) g_oc_tape_a[b][wi] |= ((a_top >> b) & 1u) << sh;
pos++;
cnt_p++;
} else {
g_oc_tape_ovf++;
}
}
pos++;
}
}
}
#ifndef OC_ON_HIT_FN
static uint32_t r41_v710_oc_on_hit(uint32_t ci, uint32_t a40_full, uint32_t bi);
#define OC_ON_HIT_FN oc_on_hit_cb
#endif
OC_AI oc_u32 oc_tscan_hits(oc_u32 ci, oc_u32 a40_full) {
oc_u32 mt[OC_T_BITS];
for (oc_u32 tb = 0u; tb < OC_T_BITS; tb++) mt[tb] = ((a40_full >> tb) & 1u) ? 0u : 0xFFFFFFFFu;
oc_u32 n_bi = 0u;
for (oc_u32 tw = 0u; tw < OC_T_WORDS; tw++) {
oc_u32 mq = 0xFFFFFFFFu;
for (oc_u32 tb = 0u; tb < OC_T_BITS; tb++) mq &= (g_oc_draw_t_bp[tb][tw] ^ mt[tb]);
if (!mq) continue;
for (oc_u32 b = 0u; b < 32u; b++) {
if (!((mq >> b) & 1u)) continue;
if (n_bi >= OC_BI_CAP) return 0u;
n_bi++;
oc_u32 bi = (tw << 5u) | b;
if (bi < OC_B_FILL && OC_ON_HIT_FN(ci, a40_full, bi)) return 1u;
}
}
return 0u;
}
#define OC_NZ_WORDS ((OC_LEAVES_BKT + 31u) >> 5u)
OC_LN oc_u32 oc_scan_batch(oc_u32 *out_st1, oc_u32 *out_st2, oc_u32 *out_hits) {
oc_u32 st1_cnt = 0u, st2_cnt = 0u, n_hits = 0u;
for (oc_u32 p = 0u; p < OC_C_BKTS; p++) {
oc_u32 w0 = p * OC_W_LEAF;
oc_u32 ci = g_oc_ci_base[p];
oc_u32 v0 = g_oc_v_bp[w0];
oc_u32 kb0[OC_KB_BKT];
for (oc_u32 bp = 0u; bp < OC_KB_BKT; bp++) kb0[bp] = g_oc_draw_k_bp[bp][w0];
oc_u32 a0[OC_LEAVES_BKT];
a0[0] = v0;
#if OC_W_LEAF == 2u
oc_u32 v1 = g_oc_v_bp[w0 + 1u];
oc_u32 kb1[OC_KB_BKT];
for (oc_u32 bp = 0u; bp < OC_KB_BKT; bp++) kb1[bp] = g_oc_draw_k_bp[bp][w0 + 1u];
oc_u32 a1[OC_LEAVES_BKT];
a1[0] = v1;
#endif
for (oc_u32 lvl = 0u; lvl < OC_H_BITS; lvl++) {
oc_u32 bp = (OC_KB_BKT - 1u) - lvl;
oc_u32 k0 = kb0[bp];
#if OC_W_LEAF == 2u
oc_u32 k1 = kb1[bp];
#endif
oc_u32 span = 1u << lvl;
for (oc_u32 q = span; q > 0u; q--) {
oc_u32 i = q - 1u;
oc_u32 x0 = a0[i], r0 = x0 & k0;
a0[(i << 1u)] = x0 ^ r0;
a0[(i << 1u) | 1u] = r0;
#if OC_W_LEAF == 2u
oc_u32 x1 = a1[i], r1 = x1 & k1;
a1[(i << 1u)] = x1 ^ r1;
a1[(i << 1u) | 1u] = r1;
#endif
}
}
oc_u32 nz[OC_NZ_WORDS];
for (oc_u32 nw = 0u; nw < OC_NZ_WORDS; nw++) {
oc_u32 m = 0u;
for (oc_u32 lb = 0u; lb < 32u; lb++) {
oc_u32 idx = (nw << 5u) | lb;
if (idx < OC_LEAVES_BKT) {
#if OC_W_LEAF == 2u
oc_u32 occ = ((a0[idx] | a1[idx]) != 0u) ? 1u : 0u;
#else
oc_u32 occ = (a0[idx] != 0u) ? 1u : 0u;
#endif
m |= occ << lb;
}
}
nz[nw] = m;
}
oc_u32 cur_nz = nz[0] & 1u;
oc_u32 h = 0u, active = 1u;
oc_u32 wbase = p * OC_TW_BKT;
for (oc_u32 tw = 0u; tw < OC_TW_BKT; tw++) {
oc_u32 wi = wbase + tw;
oc_u32 ic_w = g_oc_tape_ic[wi];
oc_u32 kr_w[OC_REM_B];
oc_u32 at_w[OC_TOP_B];
for (oc_u32 b = 0u; b < OC_REM_B; b++) kr_w[b] = g_oc_tape_k[b][wi];
for (oc_u32 b = 0u; b < OC_TOP_B; b++) at_w[b] = g_oc_tape_a[b][wi];
for (oc_u32 bit_i = 0u; bit_i < 32u; bit_i++) {
oc_u32 is_core = ic_w & 1u; ic_w >>= 1u;
oc_u32 k_rem = 0u, a_top = 0u;
for (oc_u32 b = 0u; b < OC_REM_B; b++) { k_rem |= (kr_w[b] & 1u) << b; kr_w[b] >>= 1u; }
for (oc_u32 b = 0u; b < OC_TOP_B; b++) { a_top |= (at_w[b] & 1u) << b; at_w[b] >>= 1u; }
if (active && is_core) {
oc_u32 cur_ci = ci++;
if (cur_nz && st1_cnt < OC_ST1_CAP) {
st1_cnt++;
oc_u32 kb_val = (h << OC_REM_B) | k_rem;
oc_u32 s1_0 = v0;
#if OC_W_LEAF == 2u
oc_u32 s1_1 = v1;
#endif
for (oc_u32 b = 0u; b < (OC_H_BITS + OC_S1_B); b++) {
oc_u32 bp = OC_S2_B + b;
oc_u32 mm = ((kb_val >> bp) & 1u) ? 0u : 0xFFFFFFFFu;
s1_0 &= (kb0[bp] ^ mm);
#if OC_W_LEAF == 2u
s1_1 &= (kb1[bp] ^ mm);
#endif
}
#if OC_W_LEAF == 2u
oc_u32 s1_nz = (s1_0 | s1_1) != 0u;
#else
oc_u32 s1_nz = s1_0 != 0u;
#endif
if (s1_nz && st2_cnt < OC_ST2_CAP) {
st2_cnt++;
oc_u32 s2_0 = s1_0;
#if OC_W_LEAF == 2u
oc_u32 s2_1 = s1_1;
#endif
for (oc_u32 b = 0u; b < OC_S2_B; b++) {
oc_u32 mm = ((k_rem >> b) & 1u) ? 0u : 0xFFFFFFFFu;
s2_0 &= (kb0[b] ^ mm);
#if OC_W_LEAF == 2u
s2_1 &= (kb1[b] ^ mm);
#endif
}
#if OC_W_LEAF == 2u
oc_u32 s2_nz = (s2_0 | s2_1) != 0u;
#else
oc_u32 s2_nz = s2_0 != 0u;
#endif
if (s2_nz && n_hits < OC_R_DC_CAP) {
n_hits++;
oc_u32 a40_full = (a_top << OC_KEY_BITS)
| (p << (OC_H_BITS + OC_REM_B))
| kb_val;
if (oc_tscan_hits(cur_ci, a40_full)) {
if (out_st1) *out_st1 = st1_cnt;
if (out_st2) *out_st2 = st2_cnt;
if (out_hits) *out_hits = n_hits;
return 1u;
}
}
}
}
} else if (active) {
oc_u32 nh = h + 1u;
if (nh >= OC_LEAVES_BKT) {
active = 0u;
cur_nz = 0u;
} else {
h = nh;
for (oc_u32 nw = 0u; nw < OC_NZ_WORDS; nw++) {
oc_u32 carry = (nw + 1u < OC_NZ_WORDS) ? (nz[nw + 1u] << 31u) : 0u;
nz[nw] = (nz[nw] >> 1u) | carry;
}
cur_nz = nz[0] & 1u;
}
}
}
}
}
if (out_st1) *out_st1 = st1_cnt;
if (out_st2) *out_st2 = st2_cnt;
if (out_hits) *out_hits = n_hits;
return 0u;
}
#endif
#endif
_a1 U _K3=0,_K6=0,_2j[2]={0u,0u};_a1 U _0A=0,_xi=0,_xZ=0,g_p2_n_replay=0,_yW=0;_a1 u64 g_ring_w[22][64]A32;_a1 U g_ring_hi[22],g_ring_cap[22];
#define _R4(c127) ((u32)((((u64)(c127))*127ULL+4095ULL)>>12u))
#define R41_RTICK(ID) do{u64*_rw=g_ring_w[(ID)];u64 _c=_rw[0]&1ULL;for(U _ri=0u;_ri<63u;_ri++)_rw[_ri]=(_rw[_ri]>>1u)|((_rw[_ri+1u]&1ULL)<<63u);_rw[63u]=(_rw[63u]>>1u)|(_c<<63u);if(_rw[0]&1ULL){U _h=g_ring_hi[(ID)]+1u;g_ring_hi[(ID)]=_h;if(_h>=g_ring_cap[(ID)]){_xi=1;_Zh=1;}}}while(0)
AI _a4 r41_ring64x64_init_blk(_a4){_xi=0;_xX=0;for(U _id=0u;_id<22u;_id++){g_ring_w[_id][0]=1ULL;for(U _j=1u;_j<64u;_j++)g_ring_w[_id][_j]=0ULL;g_ring_hi[_id]=0u;}g_ring_cap[0]=_R4(P1_CAP_HF14_BLK_127);g_ring_cap[1]=_R4(P1_CAP_LO11_BLK_127);g_ring_cap[2]=_R4(P1_CAP_W14N_BLK_127);g_ring_cap[3]=_R4(P1_CAP_S12_PRE_ALL_127);g_ring_cap[4]=_R4(P1_CAP_S12_CAR_ALL_127);g_ring_cap[5]=_R4(P1_CAP_S12_K1_2S_127);g_ring_cap[6]=_R4(P1_CAP_S12_K2_2S_127);g_ring_cap[7]=_R4(P1_CAP_S12_PK6_127);g_ring_cap[8]=_R4(P1_CAP_S12_MRG_FAST_127);g_ring_cap[9]=_R4(P1_CAP_S12_MRG_U64_127);g_ring_cap[10]=_R4(P1_CAP_S15_BLK_127);g_ring_cap[11]=_R4(P1_CAP_S_UF_BLK_127);g_ring_cap[12]=_R4(P1_CAP_NZ12_127);g_ring_cap[13]=_R4(P1_CAP_B5_CHK_127);g_ring_cap[14]=_R4(P1_CAP_B8_CHK_127);g_ring_cap[15]=_R4(P1_CAP_B11_CHK_127);g_ring_cap[16]=_R4(P1_CAP_RP_CALLS_127);g_ring_cap[17]=_R4(P1_CAP_K1_1L_127);g_ring_cap[18]=_R4(P1_CAP_K1_2L_127);g_ring_cap[19]=_R4(P1_CAP_NON_Z12_127);g_ring_cap[20]=_R4(P1_CAP_RP_SKIP_127);g_ring_cap[21]=_R4(P1_CAP_DF_SP_127);}_a1 U _0z=0,g_win_n_g1=0;u8 _0Q[128]A32;u8 _0P[128]A32;U _0W=0;_a8 _bD{U a1p,a1q,a2p,a2q;U e1p,e1q,e2p,e2q;U CA1,CA2,CE1,CE2;U rhs;}lsbeq_t;_a8 _bD{U a1_mb,a1_mx,a2_mb,a2_mx;U e1_cb,e1_ce,e2_cb,e2_ce;U ca1,ca2,ce1,ce2,rhs;u64 cur;}_2m;_a8 _bD{U ok,w,cap_hit;}root1_t;_a8 _bD{U _i,_h,_xv,_xw,_O,_I;U _e,_b,_d,_a,_N,_M;U _k,_g,_j,_f,AR8,AL8,ER12,EL12,rhs14;U dba1,dba2,_m,_l;}_c;_a1 _c _Z2;AI u64 _J9(U E_lanes,U O_lanes,U A,U B,U C,U D,U br_m,U ba1,U ba2,U be1,U be2,U u){U p1=A^B,g1=A&B,p2=C^D,g2=C&D;_ca U p_odd=(s0_^br_m)&_a3;U g_sub=((~s0_)&br_m)&_a3;U t1=(k1^g_sub)&_a3;U t2=(k2^((~k1)&g_sub))&_a3;U p_odd32=p_odd|(p_odd<<16);U t1_32=t1|(t1<<16),t2_32=t2|(t2<<16);U is_O=O_lanes&p_odd32;U act=(E_lanes&~p_odd32)|is_O;U u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);U an2=act&~u2,ay2=act&u2;U m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;U nxt_lo=(m00&_a3)|(m11>>16)|((m01<<16)|(m00&0xFFFF0000u));U nxt_hi=(m10&_a3)|(m01>>16)|((m11<<16)|(m10&0xFFFF0000u));u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32);if(u==0){nxt=ba1?nxt:((nxt|(nxt>>8))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1))&0x5555555555555555ULL);}else{nxt=ba1?((nxt|(nxt<<8))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1))&0xAAAAAAAAAAAAAAAAULL):nxt;}Y nxt;}AI u64 _R3(u64 v_nxt,U A,U B,U C,U D,U br_m,U ba1,U ba2,U be1,U be2,U u){u64 v=v_nxt;if(u==0){{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1));}{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2));}{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4));}{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8));}}else{{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1)):v;}{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2)):v;}{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4)):v;}{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8)):v;}}U p1=A^B,g1=A&B,p2=C^D,g2=C&D;_ca U p_odd=(s0_^br_m)&_a3,g_sub=((~s0_)&br_m)&_a3;U t1=(k1^g_sub)&_a3,t2=(k2^((~k1)&g_sub))&_a3;U v0=(U)(v&0xFFFFULL),v1=(U)((v>>16)&0xFFFFULL);U v2=(U)((v>>32)&0xFFFFULL),v3=(U)((v>>48)&0xFFFFULL);U m00=(~t2&~t1)&_a3,m01=(~t2&t1)&_a3;U m10=(t2&~t1)&_a3,m11=(t2&t1)&_a3;U c0=(~p_odd)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));U mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);U c2=(~p_odd)&mid;U c1=p_odd&mid;U c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));Y(u64)c0|((u64)c1<<16)|((u64)c2<<32)|((u64)c3<<48);}AI U bit_u64_const(u64 x,U idx){x=(idx&32u)?(x>>32):x;x=(idx&16u)?(x>>16):x;x=(idx&8u)?(x>>8):x;x=(idx&4u)?(x>>4):x;x=(idx&2u)?(x>>2):x;x=(idx&1)?(x>>1):x;Y(U)(x&1ULL);}AI _2m bw_step1(_2m st){U E_lanes=(U)(st.cur&0xFFFFULL)|(U)((st.cur>>16)&0xFFFF0000ULL);U O_lanes=(U)((st.cur>>16)&0xFFFFULL)|(U)((st.cur>>32)&0xFFFF0000ULL);U ba1=st.ca1&1,ba2=st.ca2&1,be1=st.ce1&1,be2=st.ce2&1,br=st.rhs&1;U br_m=br?_a3:0u;U a1_mx=(st.a1_mx&1)?_a3:0u,A0=(st.a1_mb&1)?_a3:(a1_mx&(ba1?0x00FFu:0xFF00u));U e2_ce=(st.e2_ce&1)?_a3:0u,B0=(st.e2_cb&1)?_a3:(e2_ce&(be2?0x5555u:0xAAAAu));U a2_mx=(st.a2_mx&1)?_a3:0u,C0=(~((st.a2_mb&1)?_a3:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&_a3;U e1_ce=(st.e1_ce&1)?_a3:0u,D0=(~((st.e1_cb&1)?_a3:(e1_ce&(be1?0x3333u:0xCCCCu))))&_a3;st.cur=_J9(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)|_J9(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);st.a1_mb>>=1;st.a1_mx>>=1;st.a2_mb>>=1;st.a2_mx>>=1;st.e1_cb>>=1;st.e1_ce>>=1;st.e2_cb>>=1;st.e2_ce>>=1;st.ca1>>=1;st.ca2>>=1;st.ce1>>=1;st.ce2>>=1;st.rhs>>=1;Y st;}AI _2m bw_stream_init(lsbeq_t eq){_2m st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32;Y st;}LN U _yG(lsbeq_t eq){_2m st=bw_stream_init(eq);_F(b,32){st=bw_step1(st);if(!st.cur)Y 0u;}Y 1u;}LN U _y5(lsbeq_t eq,U fmode,U bank_bit,U _yP,U d_max,U max_iters,U dw10,U dw12){U a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;U a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;U e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;U e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;U ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32;_2u[0].v=cur;_F(b,32){_b7 U E_lanes=(U)(cur&0xFFFFULL)|(U)((cur>>16)&0xFFFF0000ULL);U O_lanes=(U)((cur>>16)&0xFFFFULL)|(U)((cur>>32)&0xFFFF0000ULL);U br_m=br_?_a3:0u;_bZ _bY _bU _bT cur=_J9(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|_J9(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);_2u[b+1u].v=cur;if(!cur)Y 0u;a1_mb_w=rr32(a1_mb_w,1u);a1_mx_w=rr32(a1_mx_w,1u);a2_mb_w=rr32(a2_mb_w,1u);a2_mx_w=rr32(a2_mx_w,1u);e1_cb_w=rr32(e1_cb_w,1u);e1_ce_w=rr32(e1_ce_w,1u);e2_cb_w=rr32(e2_cb_w,1u);e2_ce_w=rr32(e2_ce_w,1u);ca1_w=rr32(ca1_w,1u);ca2_w=rr32(ca2_w,1u);_ci _ch _cg}u64 vnext=_2u[32].v;_2v[32].v=vnext;_F(step,32){U b=31u-step;_cA _cz _cy _cx _cw _cv _cu _ct _da _cZ _bX _bW _bV _b7 U br_m=br_?_a3:0u;_bZ _bY _bU _bT u64 rev=_R3(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|_R3(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);vnext=_2u[b].v&rev;_2v[b].v=vnext;}if((_2v[0].v&(1ULL<<32))==0ULL)Y 0u;U sp=0,acc=0,vis=0,cnt=0,high_deg=0;_2r[0].v=2;for(U iter=0;iter<max_iters&&sp<=32;iter++){if(_0A==0)Y 0u;_0A--;if(sp==32){if(vis>=d_max){high_deg=1;break;}vis++;U w=0u-acc;U ok=0;{U _d11_c=_ys((U)(_yT&(R41_K32_MODE?15u:7u)));if(fmode==12)ok=(((_xQ(w,dw12)+_d11_c)&_a5)==0)?1u:0u;else if(fmode==11)ok=(((_xQ(w,_d11_c)+dw10-B31_DK)&_a5)==0)?1u:0u;}if(ok&&cnt<_yP){_Y9[(bank_bit<<12)|cnt].v=w;cnt++;}sp--;acc<<=1;_cA _cz _cy _cx _cw _cv _cu _ct _da _cZ _bX _bW _bV _a2;}U packed=(U)_2r[sp].v;U u=packed>>6;if(u>=2){sp--;if(sp<=32){acc<<=1;_cA _cz _cy _cx _cw _cv _cu _ct _da _cZ _bX _bW _bV}_a2;}U s=packed&63u;_2r[sp].v=(u8)(((u+1u)<<6)|s);U c_a1=(s>>5)&1,c_a2=(s>>4)&1,c_e1=(s>>3)&1,c_e2=(s>>2)&1;U sa1=(ca1_w&1)+u+c_a1,sa2=(ca2_w&1)+u+c_a2;U se1=(ce1_w&1)+u+c_e1,se2=(ce2_w&1)+u+c_e2;U sum_u=6u+(s&3u)+((a1_mb_w&1)^((a1_mx_w&1)&(sa1&1)))+((e2_cb_w&1)^((e2_ce_w&1)&(se2&1)))-((a2_mb_w&1)^((a2_mx_w&1)&(sa2&1)))-((e1_cb_w&1)^((e1_ce_w&1)&(se1&1)))-(rhs_w&1);if((sum_u&1)==0){U nceq=((sum_u>>1)-2u)&3u;U lane=((sa1>>1)<<3)|((sa2>>1)<<2)|((se1>>1)<<1)|(se2>>1);U sw=(nceq<<4)|lane;if(bit_u64_const(_2v[sp+1u].v,sw)){sp++;_2r[sp].v=(u8)((lane<<2)|nceq);acc=(acc>>1)|(u<<31);a1_mb_w=rr32(a1_mb_w,1u);a1_mx_w=rr32(a1_mx_w,1u);a2_mb_w=rr32(a2_mb_w,1u);a2_mx_w=rr32(a2_mx_w,1u);e1_cb_w=rr32(e1_cb_w,1u);e1_ce_w=rr32(e1_ce_w,1u);e2_cb_w=rr32(e2_cb_w,1u);e2_ce_w=rr32(e2_ce_w,1u);ca1_w=rr32(ca1_w,1u);ca2_w=rr32(ca2_w,1u);_ci _ch _cg}}}if(high_deg||sp<=32)Y 0u;Y cnt;}_a8 _bD{u64 w0,w1,w2,w3,w4,w5,w6,w7;u16 w8;}_X9;AI U _X3(u16 x,U i){x=(i&8u)?(u16)(x>>8):x;u8 y=(u8)x;y=(i&4u)?(u8)(y>>4):y;y=(i&2u)?(u8)(y>>2):y;y=(i&1)?(u8)(y>>1):y;Y(U)(y&1);}AI u16 _X4(U i){u16 m=(i&8u)?0x0100u:1u;m=(i&4u)?(u16)(m<<4):m;m=(i&2u)?(u16)(m<<2):m;m=(i&1)?(u16)(m<<1):m;Y m;}AI U _X5(u8 x,U i){x=(i&4u)?(u8)(x>>4):x;x=(i&2u)?(u8)(x>>2):x;x=(i&1)?(u8)(x>>1):x;Y(U)(x&1);}AI u8 _X6(U i){u8 m=(i&4u)?0x10u:1u;m=(i&2u)?(u8)(m<<2):m;m=(i&1)?(u8)(m<<1):m;Y m;}AI _a4 _X0(_X9*r,u16 v){r->w8=(u16)(r->w7>>48);r->w7=(r->w7<<16)|(r->w6>>48);r->w6=(r->w6<<16)|(r->w5>>48);r->w5=(r->w5<<16)|(r->w4>>48);r->w4=(r->w4<<16)|(r->w3>>48);r->w3=(r->w3<<16)|(r->w2>>48);r->w2=(r->w2<<16)|(r->w1>>48);r->w1=(r->w1<<16)|(r->w0>>48);r->w0=(r->w0<<16)|(u64)v;}AI _a4 _X1(_X9*r){u16 t=(u16)r->w0;r->w0=(r->w0>>16)|(r->w1<<48);r->w1=(r->w1>>16)|(r->w2<<48);r->w2=(r->w2>>16)|(r->w3<<48);r->w3=(r->w3>>16)|(r->w4<<48);r->w4=(r->w4>>16)|(r->w5<<48);r->w5=(r->w5>>16)|(r->w6<<48);r->w6=(r->w6>>16)|(r->w7<<48);r->w7=(r->w7>>16)|((u64)r->w8<<48);r->w8=t;}AI _a4 _X2(_X9*r){u16 t=r->w8;r->w8=(u16)(r->w7>>48);r->w7=(r->w7<<16)|(r->w6>>48);r->w6=(r->w6<<16)|(r->w5>>48);r->w5=(r->w5<<16)|(r->w4>>48);r->w4=(r->w4<<16)|(r->w3>>48);r->w3=(r->w3<<16)|(r->w2>>48);r->w2=(r->w2<<16)|(r->w1>>48);r->w1=(r->w1<<16)|(r->w0>>48);r->w0=(r->w0<<16)|(u64)t;}AI u16 _X7(u16 cm,U be1,U be2,U br,U rmb,U c1b,U c1e,U c2b,U c2e){u16 nx=0;_F(s,16)if(_X3(cm,s)){U ce1=(s>>3)&1,ce2=(s>>2)&1;_F(u,2){U se1=be1+u+ce1,se2=be2+u+ce2;_cd if(!rmb||(su&1)==0){_bR nx|=_X4(ns);}}}Y nx;}AI u16 _X8(u16 cm,u16 vn,U be1,U be2,U br,U rmb,U c1b,U c1e,U c2b,U c2e){u16 vm=0;_F(s,16)if(_X3(cm,s)){U ce1=(s>>3)&1,ce2=(s>>2)&1;_F(u,2){U se1=be1+u+ce1,se2=be2+u+ce2;_cd if(!rmb||(su&1)==0){_bR if(_X3(vn,ns))vm|=_X4(s);}}}Y vm;}AI u8 s3_step8(u8 cm,U dch_u,U dwb,U sL,U sR){u8 nx=0;_F(s,8)if(_X5(cm,s)){U cw=(s>>2)&1;_F(wb,2){U sr=wb+dwb+cw,rb=sr&1,ncw=sr>>1;U su=dch_u+(s&3u)+(sL^wb)-(sR^rb);if((su&1)==0){_cb nx|=_X6(ns);}}}Y nx;}AI u8 s3_rev8(u8 cm,u8 vn,U dch_u,U dwb,U sL,U sR){u8 vm=0;_F(s,8)if(_X5(cm,s)){U cw=(s>>2)&1;_F(wb,2){U sr=wb+dwb+cw,rb=sr&1,ncw=sr>>1;U su=dch_u+(s&3u)+(sL^wb)-(sR^rb);if((su&1)==0){_cb if(_X5(vn,ns))vm|=_X6(s);}}}Y vm;}LN root1_t _1G(U er,U era,U el,U ela,U c2,U c1,U rhs,U msk,U dw,U tgt,U it_lim,U vis_lim,w_u32_t*out_buf,U _yP){U ce1_w=c1,ce2_w=c2,rhs_w=rhs,msk_w=msk,ec1=el&ela,ee1=~el,ec2=er&era,ee2=~er;_X9 reach={0},vrev={0};u16 cur=4;_X0(&reach,cur);_F(b,32){_b4 _X0(&reach,cur);_ci _ch _cg msk_w=rr32(msk_w,1u);ec1=rr32(ec1,1u);ee1=rr32(ee1,1u);ec2=rr32(ec2,1u);ee2=rr32(ee2,1u);}u16 vn=(u16)reach.w0;_X0(&vrev,vn);_F(step,32){_X1(&reach);_de ec2=rl32(ec2,1u);ee2=rl32(ee2,1u);vn=_X8((u16)reach.w0,vn,ce1_w&1,ce2_w&1,rhs_w&1,msk_w&1,ec1&1,ee1&1,ec2&1,ee2&1);_X0(&vrev,vn);}root1_t res={0u,0u,0u};if(!((vrev.w0>>2)&1))Y res;u64 st_lo=2ULL,st_hi=0ULL,u_sh=0ULL;U acc=0,sp=0,vis=0;for(U iter=0;iter<it_lim&&sp<=32&&vis<vis_lim;iter++){if(sp==32){vis++;U w=0u-acc;if(((_xQ(w,dw)+tgt)&_a5)==0){if(out_buf){out_buf[res.w].v=w;res.w++;res.ok=1;if(res.w>=_yP){res.cap_hit=1;Y res;}}else{res.ok=1;res.w=w;Y res;}}sp--;acc<<=1;_X2(&vrev);_de ec2=rl32(ec2,1u);ee2=rl32(ee2,1u);_a2;}U u=(U)(u_sh&3ULL);if(u>=2){sp--;if(sp<=32){acc<<=1;st_lo=(st_lo>>4)|(st_hi<<60);st_hi>>=4;u_sh>>=2;_X2(&vrev);_de ec2=rl32(ec2,1u);ee2=rl32(ee2,1u);}_a2;}u_sh=(u_sh&~3ULL)|(u64)(u+1u);U s=(U)(st_lo&15ULL),ce1=(s>>3)&1,ce2=(s>>2)&1;U se1=(ce1_w&1)+u+ce1,se2=(ce2_w&1)+u+ce2;U su=6u+(s&3u)+((ec2&1)^((ee2&1)&(se2&1)))-((ec1&1)^((ee1&1)&(se1&1)))-(rhs_w&1);U rmb=msk_w&1;if(!rmb||(su&1)==0){_bR if(_X3((u16)(vrev.w0>>16),ns)){if(sp<31){st_hi=(st_hi<<4)|(st_lo>>60);st_lo=(st_lo<<4)|(u64)ns;u_sh<<=2;}sp++;acc=(acc>>1)|(u<<31);_X1(&vrev);_ci _ch _cg msk_w=rr32(msk_w,1u);ec1=rr32(ec1,1u);ee1=rr32(ee1,1u);ec2=rr32(ec2,1u);ee2=rr32(ee2,1u);}}}if(sp<=32)res.cap_hit=1;Y res;}LN root1_t _17(U er8,U er7,U el8,U el7,U ce6r_md10,U ce6l,U rhs10,U y10,U dw10,w_u32_t*out_buf,U _yP){Y _1G(er8,er7,el8,el7,ce6r_md10,ce6l,rhs10,_bF,dw10,0u-y10,P1_R10_DFS_ITERS,P1_R10_DFS_CAP,out_buf,_yP);}LN U count_cheq2_exists(U er5,U el5,U e4,U ce3r_md7,U ce3l,U rhs7){U ce1_w=ce3l,ce2_w=ce3r_md7,rhs_w=rhs7,msk_w=P1_R6_MASK;U ec1=el5&e4,ee1=~el5,ec2=er5&e4,ee2=~er5;u16 cur=4;_F(b,32){_b4 if(!cur)Y 0u;ce1_w>>=1;ce2_w>>=1;rhs_w>>=1;msk_w>>=1;ec1>>=1;ee1>>=1;ec2>>=1;ee2>>=1;}Y 1u;}LN root1_t solve_cheq2_f7(U er5,U el5,U e4,U ce3r_md7,U ce3l,U rhs7,U dW7){Y _1G(er5,e4,el5,e4,ce3r_md7,ce3l,rhs7,P1_R6_MASK,dW7,_yb((U)_Zs.d15_id),P1_W7_DFS_ITERS,P1_W7_DFS_CAP,g_w7_buf,R41_CAP_W7_ENUM);}LN U _07(U ERa,U ERb,U ELa,U ELb,U CER,U CEL,U dW,U K_tgt,U start_lo,U bank_bit,U _yP){U cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa,dW_lo18=dW&0x3FFFFu,dw_hi0=dW>>18,k_lo0=K_tgt;U n_found=0,tot_it=0,tot_leaves=0;for(U step=0;step<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<_yP;step++){U lo=(step+start_lo)&0x3FFFFu,r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18;U cr_t=cR^(mR&(CER-r_lo18)),cl_t=cL^(mL&(CEL-lo));U s0L=(lo>>7)^(lo>>3),s0R=(r_lo18>>7)^(r_lo18>>3);U dw_w=dw_hi0,k_w=k_lo0;U init_s=(cw18<<2)|2u;u8 cur=_X6(init_s);u64 r_lo=(u64)cur;U r_hi=0;_F(b,11){_db cur=s3_step8(cur,dch_u,dw_w&1,s0L&1,s0R&1);r_hi=(r_hi<<8)|(U)(r_lo>>56);r_lo=(r_lo<<8)|(u64)cur;cr_t=rr32(cr_t,1u);cl_t=rr32(cl_t,1u);s0L=rr32(s0L,1u);s0R=rr32(s0R,1u);dw_w=rr32(dw_w,1u);k_w=rr32(k_w,1u);}u8 vn=(u8)r_lo;u64 v_lo=(u64)vn;U v_hi=0;_F(bk,11){r_lo=(r_lo>>8)|((u64)(r_hi&0xFFu)<<56);r_hi>>=8;cr_t=rl32(cr_t,1u);cl_t=rl32(cl_t,1u);s0L=rl32(s0L,1u);s0R=rl32(s0R,1u);dw_w=rl32(dw_w,1u);k_w=rl32(k_w,1u);_db vn=s3_rev8((u8)r_lo,vn,dch_u,dw_w&1,s0L&1,s0R&1);v_hi=(v_hi<<8)|(U)(v_lo>>56);v_lo=(v_lo<<8)|(u64)vn;}if(_X5((u8)v_lo,init_s)){u64 st_sh=(u64)init_s;U u_sh=0,acc=0,sp=0;for(;tot_it<P1_S3_TOT_ITERS&&sp<=11&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<_yP;tot_it++){if(sp==11){tot_leaves++;U hi11=acc>>21,base=lo|(hi11<<18);_F(hi3,8){U w=base|(hi3<<29),r=w+dW;U lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);if(lhs==K_tgt&&n_found<_yP){_Ya[(bank_bit<<6)|n_found].v=w;n_found++;}}sp--;acc<<=1;st_sh>>=3;u_sh>>=2;u8 t=(u8)(v_lo>>56);v_lo=(v_lo<<8)|(u64)(v_hi>>24);v_hi=(v_hi<<8)|(U)t;cr_t=rl32(cr_t,1u);cl_t=rl32(cl_t,1u);s0L=rl32(s0L,1u);s0R=rl32(s0R,1u);dw_w=rl32(dw_w,1u);k_w=rl32(k_w,1u);_a2;}U wb=u_sh&3u;if(wb>=2){sp--;if(sp<=11){acc<<=1;st_sh>>=3;u_sh>>=2;u8 t=(u8)(v_lo>>56);v_lo=(v_lo<<8)|(u64)(v_hi>>24);v_hi=(v_hi<<8)|(U)t;cr_t=rl32(cr_t,1u);cl_t=rl32(cl_t,1u);s0L=rl32(s0L,1u);s0R=rl32(s0R,1u);dw_w=rl32(dw_w,1u);k_w=rl32(k_w,1u);}_a2;}u_sh=(u_sh&~3u)|(wb+1u);U s=(U)(st_sh&7ULL),cw=(s>>2)&1,sr=wb+(dw_w&1)+cw,rb=sr&1,ncw=sr>>1;U su=6u+(s&3u)+(cr_t&1)-(cl_t&1)-(k_w&1)+((s0L&1)^wb)-((s0R&1)^rb);if((su&1)==0){_cb if(_X5((u8)(v_lo>>8),ns)){sp++;st_sh=(st_sh<<3)|(u64)ns;u_sh<<=2;acc=(acc>>1)|(wb<<31);u8 t=(u8)v_lo;v_lo=(v_lo>>8)|((u64)(v_hi&0xFFu)<<56);v_hi=(v_hi>>8)|((U)t<<24);cr_t=rr32(cr_t,1u);cl_t=rr32(cl_t,1u);s0L=rr32(s0L,1u);s0R=rr32(s0R,1u);dw_w=rr32(dw_w,1u);k_w=rr32(k_w,1u);}}}}}Y n_found;}LN U _yM(U s5_0,U s5_1,U s5_2,U s5_3,U s5_4,U s5_5,U s5_6,U s5_7,U wl5,U wl6,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15,U wr5,U wr6,U wr7,U wr8,U wr9,U wr10,U wr11,U wr12,U wr13,U wr14,U wr15,u16 d13_id,U*out_CV1_0){U _dw12=_xY((d13_id>>8)&7u),_w17=alg_w17((d13_id>>8)&7u);U L0=s5_0,L1=s5_1,L2=s5_2,L3=s5_3,L4=s5_4,L5=s5_5,L6=s5_6,L7=s5_7;U R0=s5_0,R1=s5_1,R2=s5_2,R3=s5_3,R4=s5_4,R5=s5_5,R6=s5_6,R7=s5_7;
#define V41_STEP(rk, wl, wr) do { \
_xd(&L0,&L1,&L2,&L3,&L4,&L5,&L6,&L7,(wl),_a0[(rk)]);\
_xd(&R0,&R1,&R2,&R3,&R4,&R5,&R6,&R7,(wr),_a0[(rk)]);\
}while(0)
_yj(5,wl5,wr5);_yj(6,wl6,wr6);_yj(7,wl7,wr7);_yj(8,wl8,wr8);_yj(9,wl9,wr9);_yj(10,wl10,wr10);_yj(11,wl11,wr11);_yj(12,wl12,wr12);_yj(13,wl13,wr13);_yj(14,wl14,wr14);_yj(15,wl15,wr15);_yj(16,_y6,_y6+_xI);_yj(17,_w17,_w17+B31_DK);
#undef V41_STEP
U bad=0;bad|=(L0^R0)|(L1^R1)|(L4^R4);bad|=((L1&CORE_XA)^RING_APM);bad|=((L2&_0n)^CORE_A1_19)|((R2&_0n)^CORE_A2_19)|((L2^R2)^_0n);bad|=((L3^R3)^B31_DK);bad|=((L5&_yr)^_0u)|((R5&_yr)^_0t)|((L5^R5)^_yr);bad|=((L6&_0m)^CORE_E1_19)|((R6&_0m)^CORE_E2_19)|((L6^R6)^_0m);bad|=((L7-R7)^CORE_DE18);bad|=((L0-_w17)^RING_CA)|((L4-_w17)^RING_CE);bad|=((wl6^wr6)&P1_R6_MASK);if(bad!=0)Y 0u;U a8=s5_0,a7=s5_1,a6=s5_2,a5=s5_3,e8=s5_4,e7=s5_5;U a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);U cv1_0=e7-a7+S0(a6)+MAJ(a6,a5,a4);U ML2=0x22222222u,MR2=0x22222222u;U ML1=_w17-s1(wl15)-wl10-s0(ML2),MR1=ML1;U _w16_c=r41_w16_by_id((U)_dl),_d15_c=_yb((U)((_yT>>(R41_K32_MODE?4:3))&1));U ML0=_w16_c-s1(wl14)-wl9-s0(ML1),MR0=ML0;U ML3=0x33333333u,MR3=0x33333333u,ML4=0x44444444u,MR4=0x44444444u;U ML5=wl5,ML6=wl6,ML7=wl7,ML8=wl8,ML9=wl9,ML10=wl10,ML11=wl11,ML12=wl12,ML13=wl13,ML14=wl14,ML15=wl15;U MR5=wr5,MR6=wr6,MR7=wr7,MR8=wr8,MR9=wr9,MR10=wr10,MR11=wr11,MR12=wr12,MR13=wr13,MR14=wr14,MR15=wr15;U ML16=s1(ML14)+ML9+s0(ML1)+ML0;U MR16=s1(MR14)+MR9+s0(MR1)+MR0;U ML17=s1(ML15)+ML10+s0(ML2)+ML1;U MR17=s1(MR15)+MR10+s0(MR2)+MR1;U ML18=s1(ML16)+ML11+s0(ML3)+ML2;U MR18=s1(MR16)+MR11+s0(MR3)+MR2;U ML19=s1(ML17)+ML12+s0(ML4)+ML3;U MR19=s1(MR17)+MR12+s0(MR4)+MR3;U ML20=s1(ML18)+ML13+s0(ML5)+ML4;U MR20=s1(MR18)+MR13+s0(MR5)+MR4;U ML21=s1(ML19)+ML14+s0(ML6)+ML5;U MR21=s1(MR19)+MR14+s0(MR6)+MR5;U ML22=s1(ML20)+ML15+s0(ML7)+ML6;U MR22=s1(MR20)+MR15+s0(MR7)+MR6;U ML23=s1(ML21)+ML16+s0(ML8)+ML7;U MR23=s1(MR21)+MR16+s0(MR8)+MR7;U ML24=s1(ML22)+ML17+s0(ML9)+ML8;U MR24=s1(MR22)+MR17+s0(MR9)+MR8;U ML25=s1(ML23)+ML18+s0(ML10)+ML9;U MR25=s1(MR23)+MR18+s0(MR10)+MR9;U ML26=s1(ML24)+ML19+s0(ML11)+ML10;U MR26=s1(MR24)+MR19+s0(MR11)+MR10;U ML27=s1(ML25)+ML20+s0(ML12)+ML11;U MR27=s1(MR25)+MR20+s0(MR12)+MR11;U sbad=0;U m21=(wl6==wr6)?_a5:0u;sbad|=((MR16-ML16)^_xI)&_a5;sbad|=((MR17-ML17)^B31_DK)&_a5;sbad|=((MR18-ML18)|(MR19-ML19))&_a5;sbad|=((MR21-ML21)|(MR22-ML22)|(MR23-ML23)|(MR24-ML24)|(MR25-ML25))&m21;sbad|=((MR26-ML26)^B31_DK)&m21;sbad|=(MR27-ML27)&m21;U v76_bh=((U)d13_id>>11u)&1u,_b21_d=v76_bh?0x00088000u:0u;U _dw13=_yH(((U)d13_id&31u)|(v76_bh<<5u));U _dw14=_yt((d13_id>>5)&7u)-_b21_d;U y13=_xQ(wl13,_dw13)+_dw12;U f13_ok=(((y13+_P3)&_a5)==0)|(((y13+_P4)&_a5)==0)|(((y13+_P5)&_a5)==0)|(((y13+_P6)&_a5)==0)|(((y13+_P7)&_a5)==0)|(((y13+_P8)&_a5)==0)|(((y13+_P9)&_a5)==0)|(((y13+_R0)&_a5)==0);if(!f13_ok)sbad|=1;sbad|=(_xQ(wl14,_dw14)+_dw13)&_a5;sbad|=(_xQ(wl15,_d15_c)+_dw14)&_a5;sbad|=(_xQ(_w16_c,_xI)+_d15_c)&_a5;sbad|=(_xQ(_w17,B31_DK)+_xI)&_a5;if(sbad!=0)Y 0u;*out_CV1_0=cv1_0;Y 1u;}_a8 _bD{b1 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9;}c10_t;_a8 _bD{b1 m0;}sm7_t;_a8 _bD{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9;}lo10_t;_a1 _a7 sm7_t SM7_FULL={1};_a8 _bD{u8 cnt;pk6_t pk[5];sm7_t sm[5];}pk_set_t;_a8 _bD{b1 is_p1;U w15;c14_t c;pk6_t pk;sm7_t sm;u8 is_multi;u8 ps_cnt;pk6_t m_pk[5];sm7_t m_sm[5];u64 m_ovf0;}u4_fr_node_t;_a8 _bD{u8 _e,_b,_d,_a;u8 _k,_g,_j,_f;u8 AR8,AL8,ER12,EL12;u8 dba1,dba2,_m,_l;}_yw;_a8 _bD{_D6(a);_D6(b);_D6(c);_D6(d);_D6(e);_D6(f);_D6(g);_D6(h);_D6(i);_D6(j);_D6(k);_D6(l);_D6(m);_D6(n);_D6(o);_D6(p);_D6(q);_D6(r);_D6(s);_D6(t);_D6(u);_D6(v);_D6(w);_D6(x);_D6(y);}w15_b1_t;_a1 b1 _Zh=0;_a1 _c _Y4[5]A32;_a1 _yw _Y5[5]A32;_a1 _yw g_w15_h;_a1 w15_b1_t _Z0;AI _a4 set_r14_o_2_5(U rv){_Z2.rhs14=(_Z2.rhs14&0x3u)|(rv&0xFFFFFFFCu);}AI _a4 _2l(U rv){_LB26(i,rv)}AI _a4 set_r14_bits_9_31(U rv){_LB(i,rv,9);_LB(i,rv,10);_LB(i,rv,11);_LB(i,rv,12);_LB(i,rv,13);_LB(i,rv,14);_LB(i,rv,15);_LB(i,rv,16);_LB(i,rv,17);_LB(i,rv,18);_LB(i,rv,19);_LB(i,rv,20);_LB(i,rv,21);_LB(i,rv,22);_LB(i,rv,23);_LB(i,rv,24);_LB(i,rv,25);_LB(i,rv,26);_LB(i,rv,27);_LB(i,rv,28);_LB(i,rv,29);_LB(i,rv,30);_LB(i,rv,31);}AI _a4 set_r14_bits_13_31(U rv){_LB(i,rv,13);_LB(i,rv,14);_LB(i,rv,15);_LB(i,rv,16);_LB(i,rv,17);_LB(i,rv,18);_LB(i,rv,19);_LB(i,rv,20);_LB(i,rv,21);_LB(i,rv,22);_LB(i,rv,23);_LB(i,rv,24);_LB(i,rv,25);_LB(i,rv,26);_LB(i,rv,27);_LB(i,rv,28);_LB(i,rv,29);_LB(i,rv,30);_LB(i,rv,31);}_a1 U g_cur_uw=0;_a1 b1 _0O=0;_a1 U g_cur_t4=0;_a1 U g_cur_kz0=0,g_cur_kz1=0,g_cur_kz2=0,g_cur_kz3=0;_a1 U _M1=0,_L0=0;_a1 b1 _yx,_yy,_C,_x4,_yN,_yX,_R,_yz,_Q;_a1 u8 _o;_a1 b1 _P=0,_A=0,_0f=0,_0e=0;_a1 b1 _z=0,_5=0,_0d=0;LN U _y7(U w15,U t4,U sh_mask);AI b1 pk6_eq(pk6_t a,pk6_t b){Y(b1)!((a.q1^b.q1)|(a.q0^b.q0)|(a.ca1^b.ca1)|(a.ca2^b.ca2)|(a.ce1^b.ce1)|(a.ce2^b.ce2));}AI u8 sm7_to_u8(sm7_t s){Y(u8)s.m0;}AI u8 _yA(pk6_t p){Y(u8)(((U)p.q1<<5)|((U)p.q0<<4)|((U)p.ca1<<3)|((U)p.ca2<<2)|((U)p.ce1<<1)|(U)p.ce2);}AI pk6_t u8_to_pk6(u8 v){pk6_t p;p.q1=_B(v,5);p.q0=_B(v,4);p.ca1=_B(v,3);p.ca2=_B(v,2);p.ce1=_B(v,1);p.ce2=(b1)(v&1);Y p;}AI u64 _bC(U idx){u64 m=1ULL;m=(idx&1)?(m<<1):m;m=(idx&2u)?(m<<2):m;m=(idx&4u)?(m<<4):m;m=(idx&8u)?(m<<8):m;m=(idx&16u)?(m<<16):m;m=(idx&32u)?(m<<32):m;Y m;}AI U _2w(u64 x){U n=0;if((x&0x00000000FFFFFFFFULL)==0ULL){n+=32;x>>=32;}if((x&0x000000000000FFFFULL)==0ULL){n+=16;x>>=16;}if((x&0x00000000000000FFULL)==0ULL){n+=8;x>>=8;}if((x&0x000000000000000FULL)==0ULL){n+=4;x>>=4;}if((x&0x0000000000000003ULL)==0ULL){n+=2;x>>=2;}if((x&0x0000000000000001ULL)==0ULL){n+=1;}Y n;}_a8 _bD{_cf b1 t2,t3,t4,t5,t6,t7,t8,t9,da1,da2,ba1,ba2,be1,be2;b1 mchL,mchR,xmL,xmR,ar8,al8,er12,el12,nr;b1 ab0,ab1,t11l,t11r,ce0l,ce0r,ct0l,ct0r;b1 dba1,dba2,uc,odw;}pre15_t;_a8 _bD{U w15,t4,sh_mask;}eq14_q_t;
#ifdef DF_OP_PROF
static u64 g_op_pre_b[32]={0}, g_op_pre_std=0, g_op_pre_wb0=0, g_op_pre_flp=0;
static u64 g_op_car_std=0, g_op_car_wb0=0, g_op_car_flp=0, g_op_pre_c10z=0, g_op_car_c10z=0;
#define OP_PB(B) (g_op_pre_b[B]++)
#define OP_PS(B) (g_op_pre_b[B]++, g_op_pre_std++, (g_c10z_mode?g_op_pre_c10z++:0))
#define OP_P0(B) (g_op_pre_b[B]++, g_op_pre_wb0++, (g_c10z_mode?g_op_pre_c10z++:0))
#define OP_PF(B) (g_op_pre_b[B]++, g_op_pre_flp++, (g_c10z_mode?g_op_pre_c10z++:0))
#define OP_CS()  (g_op_car_std++, (g_c10z_mode?g_op_car_c10z++:0))
#define OP_C0()  (g_op_car_wb0++, (g_c10z_mode?g_op_car_c10z++:0))
#define OP_CF()  (g_op_car_flp++, (g_c10z_mode?g_op_car_c10z++:0))
#else
#define OP_PB(B) ((void)0)
#define OP_PS(B) ((void)0)
#define OP_P0(B) ((void)0)
#define OP_PF(B) ((void)0)
#define OP_CS() ((void)0)
#define OP_C0() ((void)0)
#define OP_CF() ((void)0)
#endif
#define _W0Z(B,C,P) do{OP_P0(B);R41_RTICK(3);S12_INC(g_s12_pre_all);c14_t _c10zv=C;if(g_c10z_mode){_c10zv.c10=0;_c10zv.c11=0;_c10zv.c12=0;_c10zv.c13=0;}_Q0(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,_Z0.i##B,_c10zv,&(P));}while(0)
#define _W4Z(B,P,C,NC) c14_t NC;do{OP_C0();R41_RTICK(4);S12_INC(g_s12_car_all);c14_t _c10zv=C;if(g_c10z_mode){_c10zv.c10=0;_c10zv.c11=0;_c10zv.c12=0;_c10zv.c13=0;}NC=_Q3(_Z0.c##B,_Z0.d##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),_c10zv);}while(0)
#define _W6Z(B,P,C,NC) c14_t NC;do{OP_CF();R41_RTICK(4);S12_INC(g_s12_car_all);c14_t _c10zv=C;if(g_c10z_mode){_c10zv.c10=0;_c10zv.c11=0;_c10zv.c12=0;_c10zv.c13=0;}NC=_Q4(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),_c10zv);}while(0)
static u8 g_df_wi0=0u, g_df_wi6=0u, g_df_wi8=0u, g_df_wi10=0u, g_df_active=0u, g_df_w11_ok=0u, g_rp_last_g4=0u;
static u16 g_df_m11=0u, g_df_m14=0u, g_df_m21=0u, g_df_m23=0u, g_df_m29=0u;
static u16 g_df_cur_dup=0u;
static const u8 *g_df_cur_wi16=0;
#ifdef DF_PROF
#define DF_P(x) do { x; } while (0)
static u64 g_df_chk=0, g_df_hit=0, g_df_hit_same=0, g_df_hit_diff=0, g_df_ins=0, g_df_ov=0, g_df_ft=0, g_df_s11=0;
static u64 g_df_sp14[2]={0,0}, g_df_sp21[2]={0,0}, g_df_sp23[2]={0,0}, g_df_sp29[2]={0,0};
static u64 g_df_rp_calls=0, g_df_rp_skip=0, g_df_max_n=0;
static u64 g_df_b5_chk=0, g_df_b8_chk=0, g_df_b11_leaf=0, g_df_b11_pop1=0, g_df_b11_dup1=0;
static u64 g_df_b11_pop[17]={0};
static u64 g_df_rt_sp=0;
#else
#define DF_P(x) do { } while (0)
#endif
#if S12_PROF
static u64 g_df_rp_pre=0, g_df_rp_car=0;
#endif
static U g_df_w0[2];
static u64 df_recover_lo(void);
#define DF_MODE 3
AI U ctz64_narrow(u64 x){U n=0u,lo=(U)x;U z32=(lo==0u)?1u:0u;lo=z32?(U)(x>>32u):lo;n|=z32?32u:0u;U z16=((lo&0xFFFFu)==0u)?1u:0u;lo=z16?(lo>>16u):lo;n|=z16?16u:0u;U z8=((lo&0xFFu)==0u)?1u:0u;lo=z8?(lo>>8u):lo;n|=z8?8u:0u;U z4=((lo&0xFu)==0u)?1u:0u;lo=z4?(lo>>4u):lo;n|=z4?4u:0u;U z2=((lo&0x3u)==0u)?1u:0u;lo=z2?(lo>>2u):lo;n|=z2?2u:0u;n|=((lo&1u)==0u)?1u:0u;Y n;}
AI _a4 p1_emit_eq14_leaf(U w15,sm7_t sm){u8 su=sm7_to_u8(sm);if(su!=0&&!_Zh&&!_xi&&_M1<P1_CAP_EQ14_OUTER&&_L0<P1_CAP_EQ14_BLK){do{u8 _cg4=g_df_active?(u8)(g_df_wi0|(g_df_wi6<<1)|(g_df_wi8<<2)|(g_df_wi10<<3)):0xFEu;if(!g_rp_ready||(g_df_active&&g_rp_last_g4!=(u8)(_cg4+1u))){if(g_df_active){if(!(g_df_cur_dup&(u16)(1u<<_cg4))){R41_RTICK(20);DF_P(g_df_rp_skip++);g_rp_lo=1ULL<<g_df_cur_wi16[_cg4];}else{DF_P(g_df_rp_calls++);g_rp_lo=df_recover_lo();}g_rp_last_g4=(u8)(_cg4+1u);}else{g_rp_lo=g_rp_cur_mrg?mbfs11_recover_lo():(1ULL<<g_rp_cur_wi);g_rp_last_g4=0xFFu;}g_rp_ready=1;}u64 _m=g_rp_lo;U _wlo_src=g_df_active?((g_df_w0[g_df_wi0]^(g_df_wi6?_0N:0u)^(g_df_wi8?_0M:0u)^(g_df_wi10?_0E:0u))&0x00000555u):(w15&0x00000555u);U _hi=(w15&0xFFFFF000u)|_wlo_src;while(_m&&!_Zh&&!_xi&&_M1<P1_CAP_EQ14_OUTER&&_L0<P1_CAP_EQ14_BLK){int _k=(int)ctz64_narrow(_m);_m&=_m-1ULL;U _wf=_hi|((U)(_k&1)<<1)|((U)((_k>>1)&1)<<3)|((U)((_k>>2)&1)<<5)|((U)((_k>>3)&1)<<7)|((U)((_k>>4)&1)<<9)|((U)((_k>>5)&1)<<11);_M1++;_L0++;(_a4)_y7(_wf,g_cur_t4,(U)_o);}}while(0);}}_a8 _bD{U a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e;U ba1,ba2,be1,be2,nr;U fx,uvv;}w14_eq_t;_a8 _bD{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31;}w14_wbits_t;_a8 _bD{U AL9,AR9,AL8,AR8,AL7,AR7,EL12,ER12,EL11,ER11;_b8 U EL10_b,ER10_b,w15,t4,dw13,f13_base,lo11_sh;U fT1_9_Lb,fT1_9_Rb,fCE9_Lb,fCE9_Rb,rhs13;U n_f13,n_f14,n_f14_oi,cap_rem;U uw;u16 haL,hxL,haR,hxR,hcL,hmL,hcR,hmR,sh_b,fce1_sa16,fce2_sa16,fds_16;u8 lazy_ok,is_b2;u16 d13_id;}_yk;_a1 _yk g_f14_st;_a1 w14_eq_t _Zg;_a1 w14_wbits_t g_w14_w __attribute__((unused));_a1 b1 g_w14_is_c01=0;_a1 U g_w14_cnt=0,g_w14_cap=0;AI _a4 w1_next_q(b1 q1,b1 q0_nr,b1 A,b1 B,b1 nC,b1 nD,b1 t1,b1 s1,b1*nq1,b1*nq0){b1 c1=(b1)((A&B)|(t1&nC));b1 c2=(b1)((s1&nD)^q0_nr);b1 t3=(b1)(q1^c1);*nq0=(b1)(t3^c2);*nq1=(b1)((q1&c1)|(t3&c2));}
#ifndef R41_K32_QFT_J28_FLAT_C_INC
#define R41_K32_QFT_J28_FLAT_C_INC
#ifndef R41_QFT_MODE
#define R41_QFT_MODE 3
#endif
#ifdef R41_QFT_STATS
#define _QF_INC(x) do { (x)++; } while (0)
#else
#define _QF_INC(x) do { } while (0)
#endif
AI b1 _qf_step1(U b,pk6_t pk,b1 wb,pk6_t*nxt_pk){b1 a1m=(b1)((_Zg.a1m>>b)&1),a1x=(b1)((_Zg.a1x>>b)&1);b1 a2m=(b1)((_Zg.a2m>>b)&1),a2x=(b1)((_Zg.a2x>>b)&1);b1 e1c=(b1)((_Zg.e1c>>b)&1),e1e=(b1)((_Zg.e1e>>b)&1);b1 e2c=(b1)((_Zg.e2c>>b)&1),e2e=(b1)((_Zg.e2e>>b)&1);b1 ba1=(b1)((_Zg.ba1>>b)&1),ba2=(b1)((_Zg.ba2>>b)&1);b1 be1=(b1)((_Zg.be1>>b)&1),be2=(b1)((_Zg.be2>>b)&1);b1 nr=(b1)((_Zg.nr>>b)&1);b1 u1=(b1)(wb^1);b1 ta1=(b1)(pk.ca1^ba1),ta2=(b1)(pk.ca2^ba2),te1=(b1)(pk.ce1^be1),te2=(b1)(pk.ce2^be2);b1 sa1=(b1)(ta1^u1),sa2=(b1)(ta2^u1),se1=(b1)(te1^u1),se2=(b1)(te2^u1);b1 A=(b1)(a1m^(a1x&sa1)),B=(b1)(e2c^(e2e&se2));b1 nC=(b1)((a2m^(a2x&sa2))^1),nD=(b1)((e1c^(e1e&se1))^1);b1 t1=(b1)(A^B),s1=(b1)(t1^nC),t2=(b1)(s1^nD);if(!(b1)(t2^pk.q0^nr))Y 0u;b1 q0_nr=(b1)(pk.q0&nr);b1 c1=(b1)((A&B)|(t1&nC)),c2=(b1)((s1&nD)^q0_nr),t3=(b1)(pk.q1^c1);nxt_pk->q0=(b1)(t3^c2);nxt_pk->q1=(b1)((pk.q1&c1)|(t3&c2));nxt_pk->ca1=(b1)((pk.ca1&ba1)|(u1&ta1));nxt_pk->ca2=(b1)((pk.ca2&ba2)|(u1&ta2));nxt_pk->ce1=(b1)((pk.ce1&be1)|(u1&te1));nxt_pk->ce2=(b1)((pk.ce2&be2)|(u1&te2));Y 1u;}
#define _Zl(tag, b, pk_in, w_in) \
{U _msk##tag=0;pk6_t _p0##tag={0,0,0,0,0,0},_p1##tag={0,0,0,0,0,0};\
{R41_RTICK(2);_QF_INC(g_qft_w14_nodes);\
b1 _a1m=(b1)((_Zg.a1m>>(b))&1),_a1x=(b1)((_Zg.a1x>>(b))&1);\
b1 _a2m=(b1)((_Zg.a2m>>(b))&1),_a2x=(b1)((_Zg.a2x>>(b))&1);\
b1 _e1c=(b1)((_Zg.e1c>>(b))&1),_e1e=(b1)((_Zg.e1e>>(b))&1);\
b1 _e2c=(b1)((_Zg.e2c>>(b))&1),_e2e=(b1)((_Zg.e2e>>(b))&1);\
b1 _ba1=(b1)((_Zg.ba1>>(b))&1),_ba2=(b1)((_Zg.ba2>>(b))&1);\
b1 _be1=(b1)((_Zg.be1>>(b))&1),_be2=(b1)((_Zg.be2>>(b))&1);\
b1 _nr=(b1)((_Zg.nr>>(b))&1);\
pk6_t _pk=(pk_in);\
b1 _sa1=(b1)(_pk.ca1^_ba1),_sa2=(b1)(_pk.ca2^_ba2),_se1=(b1)(_pk.ce1^_be1),_se2=(b1)(_pk.ce2^_be2);\
b1 _A1=(b1)(_a1m^(_a1x&_sa1)),_B1=(b1)(_e2c^(_e2e&_se2));\
b1 _nC1=(b1)((_a2m^(_a2x&_sa2))^1),_nD1=(b1)((_e1c^(_e1e&_se1))^1);\
b1 _t1=(b1)(_A1^_B1),_s1=(b1)(_t1^_nC1),_ok1=(b1)(_s1^_nD1^_pk.q0^_nr);\
b1 _ok0=(b1)(_ok1^_a1x^_a2x^_e1e^_e2e);\
b1 _qnr=(b1)(_pk.q0&_nr);\
if(_ok0){\
b1 _A0=(b1)(_A1^_a1x),_B0=(b1)(_B1^_e2e),_nC0=(b1)(_nC1^_a2x),_nD0=(b1)(_nD1^_e1e);\
b1 _u0=(b1)(_A0^_B0),_v0=(b1)(_u0^_nC0);\
b1 _c1=(b1)((_A0&_B0)|(_u0&_nC0)),_c2=(b1)((_v0&_nD0)^_qnr),_t3=(b1)(_pk.q1^_c1);\
_p0##tag.q1=(b1)((_pk.q1&_c1)|(_t3&_c2));_p0##tag.q0=(b1)(_t3^_c2);\
_p0##tag.ca1=(b1)(_pk.ca1|_ba1);_p0##tag.ca2=(b1)(_pk.ca2|_ba2);\
_p0##tag.ce1=(b1)(_pk.ce1|_be1);_p0##tag.ce2=(b1)(_pk.ce2|_be2);\
_msk##tag|=1;\
}\
if(_ok1){\
b1 _c1=(b1)((_A1&_B1)|(_t1&_nC1)),_c2=(b1)((_s1&_nD1)^_qnr),_t3=(b1)(_pk.q1^_c1);\
_p1##tag.q1=(b1)((_pk.q1&_c1)|(_t3&_c2));_p1##tag.q0=(b1)(_t3^_c2);\
_p1##tag.ca1=(b1)(_pk.ca1&_ba1);_p1##tag.ca2=(b1)(_pk.ca2&_ba2);\
_p1##tag.ce1=(b1)(_pk.ce1&_be1);_p1##tag.ce2=(b1)(_pk.ce2&_be2);\
_msk##tag|=2;\
}\
}\
for(U _wb##tag=0;_wb##tag<2&&!_xi&&!_Zh;_wb##tag++){\
if((_msk##tag>>_wb##tag)&1){\
pk6_t _pk##tag=_wb##tag?_p1##tag:_p0##tag;\
U _w##tag=(w_in)|(_wb##tag<<(b));
#define _Zk() } } }
#define _Zj(tag, b, wb_expr, pk_in, w_in) \
{pk6_t _pk##tag={0,0,0,0,0,0};b1 _wb##tag=(b1)(wb_expr);b1 _ok##tag;\
R41_RTICK(2);_QF_INC(g_qft_w14_nodes);\
_ok##tag=(!_xi&&!_Zh)?_qf_step1((b),(pk_in),_wb##tag,&_pk##tag):0u;\
if(_ok##tag){\
U _w##tag=(w_in)|((U)_wb##tag<<(b));
#define _Zi() } }
#define _Zn(tag, b, al0_e, al1_e, pk_in, w_in) \
{U _msk##tag=0;pk6_t _p0##tag={0,0,0,0,0,0},_p1##tag={0,0,0,0,0,0};\
b1 _al0##tag=(b1)(al0_e),_al1##tag=(b1)(al1_e);\
R41_RTICK(2);_QF_INC(g_qft_w14_nodes);\
if(_al0##tag&&_qf_step1((b),(pk_in),0u,&_p0##tag))_msk##tag|=1;\
if(_al1##tag&&_qf_step1((b),(pk_in),1u,&_p1##tag))_msk##tag|=2;\
for(U _wb##tag=0;_wb##tag<2;_wb##tag++){\
if((_msk##tag>>_wb##tag)&1){\
pk6_t _pk##tag=_wb##tag?_p1##tag:_p0##tag;\
U _w##tag=(w_in)|(_wb##tag<<(b));
#define _Zm() } } }
#define BSB(x,k) ((b1)(((x)>>(k))&1u))
typedef struct { b1 bel,ber,bal,bar,btL,btR,bce1,bce2,bca1,bca2,a0,a1,a2,a3; } f13_car_t;
typedef struct { b1 ok,b0,b1,b2,b3,c0,c1,c2; } f13_px_t;
typedef struct {
f13_car_t cr;
f13_px_t p0,p1,p2,p3;
f13_px_t a[8], d[8];
b1 aa, ab;
} f13_bs_t;
static U g_cur_ok_ab = 0u;
static int f13_bs_adv(int b, b1 wb, const f13_bs_t *in, f13_bs_t *out);
static void f13_rebuild_hi_y7(void);
static void _1F_with_ok(U w14, U ok_ab);
static u16 g_f13_uw_t9L=0, g_f13_uw_t9R=0, g_f13_uw_ce9L=0, g_f13_uw_ce9R=0, g_f13_uw_da8=0, g_f13_uw_dt12=0;
static U g_f13_uw_cached = 0u;
static u8 g_f13_uw_valid = 0u;
LN _a4 w14_qft_flat(_a4){if(_xi||_Zh)return;b1 _b2=_yx,_u4=_yy,_u5=_C,_id0=_x4,_c9=_yN,_sg=_yX;b1 _fm0=_R,_fm1=_yz,_fm2=_Q;b1 _ga=(b1)(_fm1^_fm2^_id0);b1 _x17k=(b1)(_fm2^_id0^_c9^1);(_a4)_ga;(_a4)_x17k;pk6_t _2s;_2s.q1=1;_2s.q0=0;_2s.ca1=0;_2s.ca2=0;_2s.ce1=0;_2s.ce2=0;_Zl(0,0u,_2s,0u) f13_bs_t _fb0; if(!f13_bs_adv(0,(b1)_wb0,0,&_fb0)) continue;
_Zl(1,1u,_pk0,_w0) f13_bs_t _fb1; if(!f13_bs_adv(1,(b1)_wb1,&_fb0,&_fb1)) continue;
_Zl(2,2u,_pk1,_w1) f13_bs_t _fb2; if(!f13_bs_adv(2,(b1)_wb2,&_fb1,&_fb2)) continue;
_Zl(3,3u,_pk2,_w2) f13_bs_t _fb3; if(!f13_bs_adv(3,(b1)_wb3,&_fb2,&_fb3)) continue;
_Zj(4,4u,(b1)!_u4,_pk3,_w3) f13_bs_t _fb4; if(f13_bs_adv(4,(b1)_wb4,&_fb3,&_fb4)){
_Zj(5,5u,(b1)!_u5,_pk4,_w4) f13_bs_t _fb5; if(f13_bs_adv(5,(b1)_wb5,&_fb4,&_fb5)){
_Zl(6,6u,_pk5,_w5) f13_bs_t _fb6; if(!f13_bs_adv(6,(b1)_wb6,&_fb5,&_fb6)) continue;
_Zj(7,7u,0u,_pk6,_w6) f13_bs_t _fb7; if(f13_bs_adv(7,(b1)_wb7,&_fb6,&_fb7)){
_Zj(8,8u,1u,_pk7,_w7) f13_bs_t _fb8; if(f13_bs_adv(8,(b1)_wb8,&_fb7,&_fb8)){
_Zj(9,9u,0u,_pk8,_w8) f13_bs_t _fb9; if(f13_bs_adv(9,(b1)_wb9,&_fb8,&_fb9)){
_Zj(10,10u,(b1)!_P,_pk9,_w9) f13_bs_t _fb10; if(f13_bs_adv(10,(b1)_wb10,&_fb9,&_fb10)){ g_cur_ok_ab=(U)(_fb10.aa|(_fb10.ab<<1)); f13_rebuild_hi_y7();b1 _b10=(b1)_wb10;(_a4)_b10;_Zj(11,11u,1u,_pk10,_w10)_Zj(12,12u,(b1)!_A,_pk11,_w11)b1 _b12=(b1)_wb12;(_a4)_b12;_Zj(13,13u,(b1)!_z,_pk12,_w12)b1 _b13=(b1)_wb13;(_a4)_b13;_Zj(14,14u,(b1)!g_cur_b21,_pk13,_w13)_Zj(15,15u,(b1)g_cur_b21,_pk14,_w14)_Zj(16,16u,(b1)!_5,_pk15,_w15)b1 _b16=(b1)_wb16;(_a4)_b16;_Zj(17,17u,(b1)((_b12&(b1)!_b13)?0u:(b1)!_b16),_pk16,_w16)b1 _b17=(b1)_wb17;(_a4)_b17;_Zj(18,18u,(b1)g_cur_b21,_pk17,_w17)_Zj(19,19u,(b1)!(_u4^_b2),_pk18,_w18)_Zj(20,20u,(b1)!_fm0,_pk19,_w19)_Zj(21,21u,(b1)(_b12^_ga),_pk20,_w20)_Zj(22,22u,(b1)!_fm1,_pk21,_w21)_Zj(23,23u,(b1)(_b12^_id0),_pk22,_w22)_Zj(24,24u,(b1)!_fm2,_pk23,_w23)_Zj(25,25u,(b1)(_b10^_id0^1^g_cur_b21),_pk24,_w24)_Zj(26,26u,(b1)(_c9^g_cur_b21),_pk25,_w25)_Zj(27,27u,(b1)!_0e,_pk26,_w26)b1 _b27=(b1)_wb27;_Zl(28,28u,_pk27,_w27)_Zj(29,29u,(b1)(_b10^_id0^_sg^_c9^1^g_cur_b21),_pk28,_w28)_Zj(30,30u,(b1)(_sg^g_cur_b21),_pk29,_w29){b1 _w31=(b1)(_b27^_b10^_u4^_sg^_c9^1);pk6_t _pk31={0,0,0,0,0,0};R41_RTICK(2);_QF_INC(g_qft_w14_nodes);
if(_qf_step1(31u,_pk30,_w31,&_pk31)&&g_w14_cnt<g_w14_cap){g_w14_cnt++;_QF_INC(g_qft_w14_sols);_1F_with_ok(_w30|((U)_w31<<31), g_cur_ok_ab);}(_a4)_pk31;}_Zi()_Zi()_Zk()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()} _Zi() } _Zi() } _Zi() } _Zi() _Zk() } _Zi() } _Zi() _Zk()_Zk()_Zk()_Zk()}
#undef _Zm
#undef _Zn
#undef _Zi
#undef _Zj
#undef _Zk
#undef _Zl
#undef _QF_INC
#endif
LN U extract_f14_b1_7s(lsbeq_t eq_not,U sid,U _yP){if(_xi||_Zh){_Zh=1;return 0u;}(_a4)sid;_Zg.a1m=eq_not.a1p&eq_not.a1q;_Zg.a1x=eq_not.a1p^eq_not.a1q;_Zg.a2m=eq_not.a2p&eq_not.a2q;_Zg.a2x=eq_not.a2p^eq_not.a2q;_Zg.e1c=eq_not.e1p&eq_not.e1q;_Zg.e1e=~eq_not.e1p;_Zg.e2c=eq_not.e2p&eq_not.e2q;_Zg.e2e=~eq_not.e2p;_Zg.ba1=eq_not.CA1;_Zg.ba2=eq_not.CA2;_Zg.be1=eq_not.CE1;_Zg.be2=eq_not.CE2;_Zg.nr=~eq_not.rhs;_Zg.fx=F14_C0_FX;U _uvv_d14=alg_f14_uvv((U)_yS);_Zg.uvv=_uvv_d14^(_yy?0x00000010u:0u)^((_yy^_yx)?0x00080000u:0u)^(_yX?0x40000020u:0u)^(_yN?0x04000000u:0u)^(g_cur_b21?0x4404c020u:0u);g_w14_is_c01=1;g_w14_cnt=0;g_w14_cap=_yP;w14_qft_flat();Y g_w14_cnt;}LN U _1X(U s5_0,U s5_1,U s5_2,U s5_3,U s5_4,U s5_5,U s5_6,U s5_7,U wl5,U wl6,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15,U wr5,U wr6,U wr7,U wr8,U wr9,U wr10,U wr11,U wr12,U wr13,U wr14,U wr15,u16 d13_id){if(_xi||_Zh)Y 0u;U cv1_0=0;if(!_yM(s5_0,s5_1,s5_2,s5_3,s5_4,s5_5,s5_6,s5_7,wl5,wl6,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15,wr5,wr6,wr7,wr8,wr9,wr10,wr11,wr12,wr13,wr14,wr15,d13_id,&cv1_0))Y 0u;U a40_f=(cv1_0-_xA[0])-_a0[40];if(_Zs.s_age>=R41_KREY_STRIDE)Y 0u;for(U m=0;m<_yf&&m<R41_MAX_CORES;m++){if(g_c_A40[m]==a40_f)Y 0u;}if(g_store_cnt>=P1_CAP_STORE_WIN)Y 0u;U idx=0u;
#if R41_K32_MODE
U is_hi=r41_is_top8_wid((U)_dl);if(_yf<R41_MAX_CORES){idx=_yf++;if(!is_hi)lo_bm_set(idx);}else if(is_hi){if(g_evict_cnt>=P1_CAP_EVICT_WIN)Y 0u;if(!lo_bm_pop(&idx))Y 0u;g_evict_cnt++;}else{Y 0u;}g_store_cnt++;if(is_hi)g_c_hi_cnt++;
#else
if(_yf>=R41_MAX_CORES){Y 0u;}idx=_yf++;g_store_cnt++;
#endif
g_c_A40[idx]=a40_f;U pw[13];pay_pack_52b(pw,_Zs.s_ctr0,_Zs.s_ctr1,_Zs.s_ctr2,_Zs.s_age,(u8)_dl,d13_id,_Zs.uw,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15);pay_wr_w256(idx,pw);Y 1u;}LN U _12(_a4){if(_xi||_Zh)Y 0u;f13_surv_t sv=_Zs;U _d14_id=(sv.d13_id>>5)&7u,_d12_id=(sv.d13_id>>8)&7u,v76_bh=((U)sv.d13_id>>11u)&1u,_b21_d=v76_bh?0x00088000u:0u;U _d15=_yb((U)sv.d15_id);U dW14=_yt(_d14_id)-_b21_d,dW5=_0J(_d14_id)+_b21_d,dW12=_xY(_d12_id);
#if R41_D10_4X
U dW10=B31_DK-_x5(sv.w15,_d15);
#else
U dW10=RING_DW10;
#endif
U EL10=sv.EL10_b-sv.w14,ER10=sv.ER10_b-sv.w14;U AL6=EL10-sv._yB,AR6=ER10-sv._yC;U T1_9_L=sv.T1_9_Lb-MAJ(sv.AL8,sv.AL7,AL6);U T1_9_R=sv.T1_9_Rb-MAJ(sv.AR8,sv.AR7,AR6);U CE9_L=sv.CE9_Lb-CH(sv.EL12,sv.EL11,EL10);U CE9_R=sv.CE9_Rb-CH(sv.ER12,sv.ER11,ER10);U EL9=CE9_L-sv.w13,ER9=CE9_R-(sv.w13+_yH(((U)sv.d13_id&31u)|((((U)sv.d13_id>>11u)&1u)<<5u)));U AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;U T1_8_L=sv.AL8-S0(sv.AL7)-MAJ(sv.AL7,AL6,AL5);U T1_8_R=sv.AR8-S0(sv.AR7)-MAJ(sv.AR7,AR6,AR5);U CE8_L=sv._yQ-S1(sv.EL11)-CH(sv.EL11,EL10,EL9)-_a0[12];U CE8_R=sv._yR-S1(sv.ER11)-CH(sv.ER11,ER10,ER9)-_a0[12];U _di=(U)_dl,_d11=_ys(_di);U rhs12=((sv.AR7-sv.AL7)-(S0(AR6)-S0(AL6)))-((sv._xw-sv._xv)-(S1(ER10)-S1(EL10))-_d11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-dW12,CE8_L-T1_8_L,CE8_R-dW12,CE8_L,rhs12};if(!_yG(eq12))Y 0u;U n12=_y5(eq12,12u,0u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,dW10,dW12);U dW9=_xI-_x5(sv.w14,dW14);U y10=0u-dW9;for(U i12=0;i12<n12&&!_xi&&!_Zh&&_Zt[_di]<P1_CAP_EQ11&&_Zv<P1_CAP_S3&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;i12++){U w12=_Y9[i12].v;U EL8=CE8_L-w12,ER8=CE8_R-(w12+dW12);U AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;if(AL4!=AR4)_a2;U T1_7_L=sv.AL7-S0(AL6)-MAJ(AL6,AL5,AL4);U T1_7_R=sv.AR7-S0(AR6)-MAJ(AR6,AR5,AR4);U CE7_L=sv._xv-S1(EL10)-CH(EL10,EL9,EL8)-_a0[11];U CE7_R=sv._xw-S1(ER10)-CH(ER10,ER9,ER8)-_a0[11];U rhs11=((AR6-AL6)-(S0(AR5)-S0(AL5)))-((sv._yC-sv._yB)-(S1(ER9)-S1(EL9))-dW10);lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-_d11,CE7_L-T1_7_L,CE7_R-_d11,CE7_L,rhs11};if(!_yG(eq11))_a2;_Zt[_di]++;U n11=_y5(eq11,11u,1u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,dW10,dW12);for(U i11=0;i11<n11&&!_xi&&!_Zh&&_Zu[_di]<P1_CAP_R10&&_Zv<P1_CAP_S3&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;i11++){U w11=_Y9[4096u|i11].v;U EL7=CE7_L-w11,ER7=CE7_R-(w11+_d11);U AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;if(AL3!=AR3)_a2;U T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,AL3);U T1_6_R=AR6-S0(AR5)-MAJ(AR5,AR4,AL3);U CE6_L=sv._yB-S1(EL9)-CH(EL9,EL8,EL7)-_a0[10];U CE6_R=sv._yC-S1(ER9)-CH(ER9,ER8,ER7)-_a0[10];if((CE6_R-CE6_L-dW10)!=(T1_6_R-T1_6_L))_a2;_Zu[_di]++;U rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW5-dW9;root1_t r10=_17(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,y10,dW10,_ZA,P1_CAP_R10_SOL);U nw10=r10.ok?r10.w:0u;for(U i10=0;i10<nw10&&!_xi&&!_Zh&&_Zv<P1_CAP_S3&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;i10++){U w10=_ZA[i10].v;U EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);U A2=EL6-T1_6_L;_cq _co if((CE5_R-CE5_L-dW9)!=dW5)_a2;_Zv++;U K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))-B31_DK;U nw9=_07(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,0u,P1_S3_ROOT_CAP);for(U j9=0;j9<nw9&&!_xi&&!_Zh&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;j9++){U w9=_Ya[j9].v,w9_R=w9+dW9,dW8=B31_DK-_xQ(w9,dW9);U EL5=CE5_L-w9,ER5=CE5_R-w9_R;if((ER5-EL5)!=dW5)_a2;_cO if((rhs7&0x7Fu&P1_R6_MASK)!=0)_a2;U T1_5_L=AL5-S0(AL4)-MAJ(AL4,AL3,A2);U A1_s5=EL5-T1_5_L;_cs _cr if((CE4_R-CE4_L)!=dW8)_a2;_ZB++;U K8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6))+_xI;U nw8=_07(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,sv.t4^0x15555u,1u,P1_S3_ROOT_CAP);for(U j8=0;j8<nw8&&!_xi&&!_Zh&&_Zw<P1_CAP_R6;j8++){U w8=_Ya[64u|j8].v,w8_R=w8+dW8,dW7=0u-_xI-_xQ(w8,dW8);U E4=CE4_L-w8;_cE _cD if((CE3_R-CE3_L)!=dW7)_a2;if(!count_cheq2_exists(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7))_a2;_Zw++;root1_t r7=solve_cheq2_f7(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7,dW7);U nw7=r7.ok?r7.w:0u;U dW13_v=_yH(((U)sv.d13_id&31u)|(v76_bh<<5u));U any_ins=0u;for(U i7=0u;i7<nw7&&i7<R41_CAP_W7_ENUM&&!_xi&&!_Zh;i7++){
#if R41_K32_MODE
if(_yf>=R41_MAX_CORES&&(!r41_is_top8_wid((U)_dl)||!g_c_lo_s1||g_evict_cnt>=P1_CAP_EVICT_WIN))break;
#else
if(_yf>=R41_MAX_CORES)break;
#endif
U w7=g_w7_buf[i7].v,w7_R=w7+dW7,w5=0x04084610u,w6=0x55555555u;U E3=CE3_L-w7,dW6_res=rhs7-(CH(ER5,E4,E3)-CH(EL5,E4,E3)),w6_R=w6+dW6_res;_cG _cK if(_1X(AL4,AL3,A2,A1_s5,E4,E3,E2,E1,w5,w6,w7,w8,w9,w10,w11,w12,sv.w13,sv.w14,sv.w15,w5+dW5,w6_R,w7_R,w8_R,w9_R,w10+dW10,w11+_d11,w12+dW12,sv.w13+dW13_v,sv.w14+dW14,sv.w15+_d15,sv.d13_id))any_ins=1u;}if(any_ins)Y 1u;}}}}}Y 0u;}AI U _1W(_a4){Y((U)_Z0.f21)|((U)_Z0.f22<<1)|((U)_Z0.f23<<2)|((U)_Z0.f24<<3)|((U)_Z0.f25<<4)|((U)_Z0.f26<<5)|((U)_Z0.f27<<6)|((U)_Z0.f28<<7)|((U)_Z0.f29<<8)|((U)_Z0.f30<<9)|((U)_Z0.f31<<10);}AI _a4 _1V(U v){_Z0.f21=_B(v,0);_Z0.f22=_B(v,1);_Z0.f23=_B(v,2);_Z0.f24=_B(v,3);_Z0.f25=_B(v,4);_Z0.f26=_B(v,5);_Z0.f27=_B(v,6);_Z0.f28=_B(v,7);_Z0.f29=_B(v,8);_Z0.f30=_B(v,9);_Z0.f31=_B(v,10);}AI _a4 w15_b1_set_r14_hi(U v){_Z0.i21=_B(v,0);_Z0.i22=_B(v,1);_Z0.i23=_B(v,2);_Z0.i24=_B(v,3);_Z0.i25=_B(v,4);_Z0.i26=_B(v,5);_Z0.i27=_B(v,6);_Z0.i28=_B(v,7);_Z0.i29=_B(v,8);_Z0.i30=_B(v,9);_Z0.i31=_B(v,10);}AI _a4 w15_b1_set_ce0r_hi15(U v){_Z0.f15=_B(v,15);_Z0.f16=_B(v,16);_Z0.f17=_B(v,17);_Z0.f18=_B(v,18);_Z0.f19=_B(v,19);_Z0.f20=_B(v,20);_Z0.f21=_B(v,21);_Z0.f22=_B(v,22);_Z0.f23=_B(v,23);_Z0.f24=_B(v,24);_Z0.f25=_B(v,25);_Z0.f26=_B(v,26);_Z0.f27=_B(v,27);_Z0.f28=_B(v,28);_Z0.f29=_B(v,29);_Z0.f30=_B(v,30);_Z0.f31=_B(v,31);}AI U w15_b1_get_r14_hi11(_a4){Y((U)_Z0.i21)|((U)_Z0.i22<<1)|((U)_Z0.i23<<2)|((U)_Z0.i24<<3)|((U)_Z0.i25<<4)|((U)_Z0.i26<<5)|((U)_Z0.i27<<6)|((U)_Z0.i28<<7)|((U)_Z0.i29<<8)|((U)_Z0.i30<<9)|((U)_Z0.i31<<10);}


AI _a4 w15_b1_set_r14_hi15(U v){_Z0.i15=_B(v,15);_Z0.i16=_B(v,16);_Z0.i17=_B(v,17);_Z0.i18=_B(v,18);_Z0.i19=_B(v,19);_Z0.i20=_B(v,20);_Z0.i21=_B(v,21);_Z0.i22=_B(v,22);_Z0.i23=_B(v,23);_Z0.i24=_B(v,24);_Z0.i25=_B(v,25);_Z0.i26=_B(v,26);_Z0.i27=_B(v,27);_Z0.i28=_B(v,28);_Z0.i29=_B(v,29);_Z0.i30=_B(v,30);_Z0.i31=_B(v,31);}
_a1 _c _Z1;
#ifndef R41_QFT_MODE
#define R41_QFT_MODE 3
#endif
AI b1 _Z3(_Z5 s){Y(b1)(s.k1|s.k2|s.km);}AI _Z5 _Z4(_a4){_Z5 r;r.k1=0;r.k2=0;r.km=0;r.pa.q1=0;r.pa.q0=0;r.pa.ca1=0;r.pa.ca2=0;r.pa.ce1=0;r.pa.ce2=0;r.pb=r.pa;r.m=0ULL;Y r;}AI _Z5 _J7(pk6_t q){_Z5 r;r.k1=1;r.k2=0;r.km=0;r.pa=q;r.pb.q1=0;r.pb.q0=0;r.pb.ca1=0;r.pb.ca2=0;r.pb.ce1=0;r.pb.ce2=0;r.m=0ULL;Y r;}AI _Z5 _0s(pk6_t a,pk6_t b){_Z5 r;r.k1=0;r.k2=1;r.km=0;r.pa=a;r.pb=b;r.m=0ULL;Y r;}AI u64 _1k(_Z5 s){if(s.km)Y s.m;if(s.k1)Y _bC(_yA(s.pa));if(s.k2)Y _bC(_yA(s.pa))|_bC(_yA(s.pb));Y 0ULL;}AI _Z5 _K2(u64 z){if(!z)Y _Z4();u64 zr=z&(z-1ULL);if(!zr)Y _J7(u8_to_pk6((u8)_2w(z)));if((zr&(zr-1ULL))==0ULL)Y _0s(u8_to_pk6((u8)_2w(z)),u8_to_pk6((u8)_2w(zr)));_Z5 r=_Z4();r.km=1;r.m=z;Y r;}AI u64 _K0(_a7 pre15_t*p,u64 cv,b1 u1){if(!cv)Y 0ULL;U br_m=p->nr?0u:_a3;_cV _cU _cQ _cP U a1xv=a1x?_a3:0u,A0=a1m?_a3:(a1xv&(p->ba1?0x00FFu:0xFF00u));U e2ev=e2e?_a3:0u,B0=e2c?_a3:(e2ev&(p->be2?0x5555u:0xAAAAu));U a2xv=a2x?_a3:0u,C0=(~(a2m?_a3:(a2xv&(p->ba2?0x0F0Fu:0xF0F0u))))&_a3;U e1ev=e1e?_a3:0u,D0=(~(e1c?_a3:(e1ev&(p->be1?0x3333u:0xCCCCu))))&_a3;U El=(U)(cv&0xFFFFULL)|(U)((cv>>16)&0xFFFF0000ULL);U Ol=(U)((cv>>16)&0xFFFFULL)|(U)((cv>>32)&0xFFFF0000ULL);if(!u1)Y _J9(El,Ol,A0,B0,C0,D0,br_m,p->ba1,p->ba2,p->be1,p->be2,0u);Y _J9(El,Ol,A0^a1xv,B0^e2ev,C0^a2xv,D0^e1ev,br_m,p->ba1,p->ba2,p->be1,p->be2,1u);}AI _a4 _y8(_a7 pre15_t*p,pk6_t pk,b1 has_u0,b1 has_u1,b1*ok0,pk6_t*np0,b1*ok1,pk6_t*np1){_cV _cU _cQ _cP b1 du=a1x^a2x^e1e^e2e;_az _aA b1 A0=a1m^(a1x&s_a1),B0=e2c^(e2e&s_e2);b1 nC0=(b1)!(a2m^(a2x&s_a2)),nD0=(b1)!(e1c^(e1e&s_e1));_aw*ok0=(b1)(has_u0&p00);*ok1=(b1)(has_u1&(p00^du));if(*ok0){pk6_t q;_cM _ba q.q1=nq1;q.q0=nq0;q.ca1=pk.ca1&p->ba1;q.ca2=pk.ca2&p->ba2;q.ce1=pk.ce1&p->be1;q.ce2=pk.ce2&p->be2;*np0=q;}else{np0->q1=0;np0->q0=0;np0->ca1=0;np0->ca2=0;np0->ce1=0;np0->ce2=0;}if(*ok1){b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1;pk6_t q;_cM _bb q.q1=nq1;q.q0=nq0;q.ca1=pk.ca1|p->ba1;q.ca2=pk.ca2|p->ba2;q.ce1=pk.ce1|p->be1;q.ce2=pk.ce2|p->be2;*np1=q;}else{np1->q1=0;np1->q0=0;np1->ca1=0;np1->ca2=0;np1->ce1=0;np1->ce2=0;}}AI _Z5 _K5(b1 oa,pk6_t qa,b1 ob,pk6_t qb){if(!oa)Y ob?_J7(qb):_Z4();if(!ob||pk6_eq(qa,qb))Y _J7(qa);Y _0s(qa,qb);}AI _a4 w15_advance_state(_a7 pre15_t*p,_Z5 si,b1 has_u0,b1 has_u1,_Z5*s0,_Z5*s1){if(si.k1){b1 o0,o1;pk6_t q0,q1;_y8(p,si.pa,has_u0,has_u1,&o0,&q0,&o1,&q1);*s0=o0?_J7(q0):_Z4();*s1=o1?_J7(q1):_Z4();}else if(si.k2){b1 o0a,o1a,o0b,o1b;pk6_t q0a,q1a,q0b,q1b;_y8(p,si.pa,has_u0,has_u1,&o0a,&q0a,&o1a,&q1a);_y8(p,si.pb,has_u0,has_u1,&o0b,&q0b,&o1b,&q1b);*s0=_K5(o0a,q0a,o0b,q0b);*s1=_K5(o1a,q1a,o1b,q1b);}else{*s0=has_u0?_K2(_K0(p,si.m,0)):_Z4();*s1=has_u1?_K2(_K0(p,si.m,1)):_Z4();}}AI _Z5 _L3(_Z5 s0,_Z5 s1){if(!_Z3(s0))Y s1;if(!_Z3(s1))Y s0;if(s0.k1&s1.k1)Y pk6_eq(s0.pa,s1.pa)?s0:_0s(s0.pa,s1.pa);if(s0.k1&s1.k2){if(pk6_eq(s0.pa,s1.pa)|pk6_eq(s0.pa,s1.pb))Y s1;}else if(s0.k2&s1.k1){if(pk6_eq(s1.pa,s0.pa)|pk6_eq(s1.pa,s0.pb))Y s0;}else if(s0.k2&s1.k2){if((pk6_eq(s0.pa,s1.pa)&pk6_eq(s0.pb,s1.pb))|(pk6_eq(s0.pa,s1.pb)&pk6_eq(s0.pb,s1.pa)))Y s0;}_Z5 r=_Z4();r.km=1;r.m=_1k(s0)|_1k(s1);Y r;}
#ifndef R41_P1_W15_S12_C_INC
#define R41_P1_W15_S12_C_INC
#ifdef S12_PROF
_a1 u64 g_s12_pre_all,g_s12_car_all;_a1 u64 g_s12_k1_1s,_2o,g_s12_k1_2s,g_s12_k1_2s_live;_a1 u64 g_s12_k2_1s,g_s12_k2_2s,g_s12_pk6,g_s12_mrg_fast,g_s12_mrg_u64;_a1 u64 g_s12_pre_dead;
#define S12_INC(x) ((x)++)
#else
#define S12_INC(x) ((void)0)
#endif
_a8 _bD{_cf b1 da1,da2,ba1,ba2,be1,be2;b1 a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e;b1 nr,is_p1;}_Zf;AI _a4 s12_pre_p1(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,b1 wb,_Zf*p){b1 el11=(b1)((ab0^wb)^c.c0),er11=(b1)((ab1^wb)^c.c1);_cC p->mR=mR;p->t10L=t10L;p->t10R=t10R;p->da1=da1;p->da2=da2;p->ba1=ba1;p->ba2=ba2;_bn p->a1m=(b1)(ar8&ar7);p->a1x=(b1)(ar8^ar7);p->a2m=(b1)(al8&al7);p->a2x=(b1)(al8^al7);p->e1c=(b1)(er12&er11);p->e1e=(b1)!er12;p->e2c=(b1)(el12&el11);p->e2e=(b1)!el12;p->nr=(b1)!r14;p->is_p1=1;}AI c14_t s12_car_p1(b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c,b1 wb){c14_t nc;_cI _cH nc.c2=(b1)((((b1)!p->el11)&t11l)|(p->al7&c.c2));nc.c3=(b1)((((b1)!p->er11)&t11r)|(p->ar7&c.c3));nc.c4=(b1)((((b1)!ce0l)&p->chL)|(p->e10L&c.c4));nc.c5=(b1)((((b1)!ce0r)&p->chR)|(p->e10R&c.c5));nc.c6=(b1)((((b1)!ct0l)&p->mL)|(p->t10L&c.c6));nc.c7=(b1)((((b1)!ct0r)&p->mR)|(p->t10R&c.c7));nc.c8=(b1)((((b1)!p->e10R)&p->t10R)|(p->da1&c.c8));nc.c9=(b1)((((b1)!p->e10L)&p->t10L)|(p->da2&c.c9));nc.c10=(b1)(p->da1&c.c10);nc.c11=(b1)(p->da2&c.c11);nc.c12=(b1)(p->e10R&c.c12);nc.c13=(b1)(p->e10L&c.c13);Y nc;}
#define _S12_CT(p,c,cl,cr,ml,mr) nc.c2=(b1)((((b1)!p->el11)&t11l)|(p->al7&c.c2));nc.c3=(b1)((((b1)!p->er11)&t11r)|(p->ar7&c.c3));nc.c4=(b1)((((b1)!ce0l)&cl)|(p->e10L&c.c4));nc.c5=(b1)((((b1)!ce0r)&cr)|(p->e10R&c.c5));nc.c6=(b1)((((b1)!ct0l)&ml)|(p->t10L&c.c6));nc.c7=(b1)((((b1)!ct0r)&mr)|(p->t10R&c.c7));nc.c8=(b1)((((b1)!p->e10R)&p->t10R)|(p->da1&c.c8));nc.c9=(b1)((((b1)!p->e10L)&p->t10L)|(p->da2&c.c9));nc.c10=(b1)(p->da1&c.c10);nc.c11=(b1)(p->da2&c.c11);nc.c12=(b1)(p->e10R&c.c12);nc.c13=(b1)(p->e10L&c.c13);
AI _a4 _Q0(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,_Zf*p){b1 el11=(b1)(ab0^c.c0),er11=(b1)(ab1^c.c1);_cC p->mR=mR;p->t10L=t10L;p->t10R=t10R;p->da1=da1;p->da2=da2;p->ba1=ba1;p->ba2=ba2;_bn p->a1m=(b1)(ar8&ar7);p->a1x=(b1)(ar8^ar7);p->a2m=(b1)(al8&al7);p->a2x=(b1)(al8^al7);p->e1c=(b1)(er12&er11);p->e1e=(b1)!er12;p->e2c=(b1)(el12&el11);p->e2e=(b1)!el12;p->nr=(b1)!r14;p->is_p1=1;}AI _a4 _Q2(_a7 _Zf*p0,b1 mchL,b1 mchR,b1 xmL,b1 xmR,b1 dba1,b1 dba2,b1 ar8,b1 al8,b1 er12,b1 el12,_Zf*p1){p1->el11=(b1)!p0->el11;p1->er11=(b1)!p0->er11;p1->al7=(b1)!p0->al7;p1->ar7=(b1)!p0->ar7;p1->chL=p0->chL;p1->chR=p0->chR;p1->mL=p0->mL;p1->mR=p0->mR;p1->e10L=(b1)(p0->e10L^mchL);p1->e10R=(b1)(p0->e10R^mchR);p1->t10L=(b1)(p0->t10L^xmL);p1->t10R=(b1)(p0->t10R^xmR);p1->da1=(b1)(p0->da1^dba1);p1->da2=(b1)(p0->da2^dba2);p1->ba1=(b1)(p0->ba1^dba1);p1->ba2=(b1)(p0->ba2^dba2);p1->be1=(b1)(p0->be1^mchR);p1->be2=(b1)(p0->be2^mchL);p1->a1m=(b1)(ar8^p0->a1m);p1->a1x=(b1)!p0->a1x;p1->a2m=(b1)(al8^p0->a2m);p1->a2x=(b1)!p0->a2x;p1->e1c=(b1)(er12^p0->e1c);p1->e1e=p0->e1e;p1->e2c=(b1)(el12^p0->e2c);p1->e2e=p0->e2e;p1->nr=p0->nr;p1->is_p1=1;}AI c14_t _Q3(b1 t11l,b1 t11r,b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){c14_t nc;nc.c0=(b1)(p->el11&c.c0);nc.c1=(b1)(p->er11&c.c1);_S12_CT(p,c,p->chL,p->chR,p->mL,p->mR)Y nc;}AI c14_t _Q4(_bo b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){c14_t nc;_ck _cN nc.c0=(b1)(((b1)!ab0)|c.c0);nc.c1=(b1)(((b1)!ab1)|c.c1);_S12_CT(p,c,chL,chR,mL,mR)Y nc;}AI c14_t _Q5(_bo b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c,b1 wb){c14_t nc;_ck _cN _cI _cH _S12_CT(p,c,chL,chR,mL,mR)Y nc;}AI b1 _Q6(_a7 _Zf*p,pk6_t pk){_aC _aD _aE _aF Y(b1)((((A0^B0)^nC0)^nD0)^pk.q0^p->nr);}AI b1 _Q7(_a7 _Zf*p,pk6_t pk){_bp _bq _br _bs Y(b1)((((A1^B1)^nC1)^nD1)^pk.q0^p->nr);}AI b1 _R1(_a7 _Zf*p,pk6_t pk,pk6_t*np0){_aC _aD _aE _aF b1 t1=(b1)(A0^B0),s1=(b1)(t1^nC0),t2=(b1)(s1^nD0);b1 ok=(b1)(t2^pk.q0^p->nr);if(!ok)Y 0;_cM w1_next_q(pk.q1,(b1)(pk.q0&p->nr),A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);np0->q1=nq1;np0->q0=nq0;_bt _bu Y 1;}AI b1 _R2(_a7 _Zf*p,pk6_t pk,pk6_t*np1){_bp _bq _br _bs b1 u1=(b1)(A1^B1),v1=(b1)(u1^nC1),u2=(b1)(v1^nD1);b1 ok=(b1)(u2^pk.q0^p->nr);if(!ok)Y 0;_cM w1_next_q(pk.q1,(b1)(pk.q0&p->nr),A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);np1->q1=nq1;np1->q0=nq0;_bv _bw Y 1;}AI _a4 _L8(_a7 _Zf*p,pk6_t pk,b1*ok0,pk6_t*np0,b1*ok1,pk6_t*np1){b1 du=(b1)(p->a1x^p->a2x^p->e1e^p->e2e);b1 r_q=(b1)(pk.q0^p->nr),q0_nr=(b1)(pk.q0&p->nr);_aC _aD _aE _aF b1 t1=(b1)(A0^B0),s1=(b1)(t1^nC0),t2=(b1)(s1^nD0),p00=(b1)(t2^r_q);*ok0=p00;b1 p01=(b1)(p00^du);*ok1=p01;if(p00){_cM _ba np0->q1=nq1;np0->q0=nq0;_bt _bu}if(p01){b1 A1=(b1)(A0^p->a1x),B1=(b1)(B0^p->e2e);b1 nC1=(b1)(nC0^p->a2x),nD1=(b1)(nD0^p->e1e);b1 u1=(b1)(A1^B1),v1=(b1)(u1^nC1),nq1,nq0;_bb np1->q1=nq1;np1->q0=nq0;_bv _bw}}AI _a4 s12_adv_2s(_a7 _Zf*p,_Z5 st,b1 hu0,b1 hu1,_Z5*o0,_Z5*o1,b1 ar8,b1 al8,b1 er12,b1 el12){if(!st.k1&&!st.k2&&!st.km){*o0=_Z4();*o1=_Z4();Y;}if(st.k1){if(hu0&hu1){R41_RTICK(5);S12_INC(g_s12_k1_2s);b1 a0,a1;pk6_t n0={0,0,0,0,0,0},n1={0,0,0,0,0,0};_L8(p,st.pa,&a0,&n0,&a1,&n1);if(a0|a1){R41_RTICK(18);S12_INC(g_s12_k1_2s_live);}pk6_t pz={0,0,0,0,0,0};o0->k1=a0;o0->k2=0;o0->km=0;o0->m=0;o0->pa=n0;o0->pb=pz;o1->k1=a1;o1->k2=0;o1->km=0;o1->m=0;o1->pa=n1;o1->pb=pz;}else if(hu0){S12_INC(g_s12_k1_1s);pk6_t n0={0,0,0,0,0,0};b1 a0=_R1(p,st.pa,&n0);if(a0){R41_RTICK(17);S12_INC(_2o);}pk6_t pz={0,0,0,0,0,0};o0->k1=a0;o0->k2=0;o0->km=0;o0->m=0;o0->pa=n0;o0->pb=pz;*o1=_Z4();}else if(hu1){S12_INC(g_s12_k1_1s);pk6_t n1={0,0,0,0,0,0};b1 a1=_R2(p,st.pa,&n1);if(a1){R41_RTICK(17);S12_INC(_2o);}*o0=_Z4();pk6_t pz={0,0,0,0,0,0};o1->k1=a1;o1->k2=0;o1->km=0;o1->m=0;o1->pa=n1;o1->pb=pz;}else{*o0=_Z4();*o1=_Z4();}Y;}if(st.k2){_bx b1 a0=0,a1=0,b0=0,b1v=0;pk6_t p00={0,0,0,0,0,0},p01={0,0,0,0,0,0},p10={0,0,0,0,0,0},p11={0,0,0,0,0,0};if(hu0&hu1){_L8(p,st.pa,&a0,&p00,&a1,&p01);_L8(p,st.pb,&b0,&p10,&b1v,&p11);}else if(hu0){a0=_R1(p,st.pa,&p00);b0=_R1(p,st.pb,&p10);}else if(hu1){a1=_R2(p,st.pa,&p01);b1v=_R2(p,st.pb,&p11);}*o0=_K5(a0,p00,b0,p10);*o1=_K5(a1,p01,b1v,p11);Y;}_by pre15_t pr;_bz _bA _bB pr.nr=p->nr;*o0=hu0?_K2(_K0(&pr,st.m,0)):_Z4();*o1=hu1?_K2(_K0(&pr,st.m,1)):_Z4();}AI b1 _Q8(_a7 _Zf*p,_Z5 st,b1 hu1,b1 ar8,b1 al8,b1 er12,b1 el12){if(st.k1){S12_INC(g_s12_k1_1s);b1 ok=hu1?_Q7(p,st.pa):_Q6(p,st.pa);if(ok){R41_RTICK(17);S12_INC(_2o);}Y ok;}if(st.k2){_bx Y(b1)(hu1?(_Q7(p,st.pa)|_Q7(p,st.pb)):(_Q6(p,st.pa)|_Q6(p,st.pb)));}_by pre15_t pr;_bz _bA _bB pr.nr=p->nr;Y(b1)(_K0(&pr,st.m,hu1?1u:0u)!=0ULL);}
#define _Yc(B, W, C, P) do { \
OP_PS(B);R41_RTICK(3);S12_INC(g_s12_pre_all);\
s12_pre_p1(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),\
_B(_Z2._e,B),_B(_Z2._b,B),_B(_Z2._d,B),_B(_Z2._a,B),\
_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._k,B),_B(_Z2._g,B),\
_B(_Z2._j,B),_B(_Z2._f,B),_B(_Z2._N,B),_B(_Z2._M,B),\
_B(_Z2.AR8,B),_B(_Z2.AL8,B),_B(_Z2.ER12,B),_B(_Z2.EL12,B),\
_B(_Z2.rhs14,B),C,_B(W,B),&(P));\
}while(0)
#define _Zc(B, W, C, P) do { \
OP_PS(B);R41_RTICK(3);if(!g_c10z_mode){R41_RTICK(19);if(g_in_b12)R41_RTICK(12);}S12_INC(g_s12_pre_all);\
c14_t _c10z_v=C;if(g_c10z_mode){_c10z_v.c10=0;_c10z_v.c11=0;_c10z_v.c12=0;_c10z_v.c13=0;}s12_pre_p1(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,_Z0.i##B,_c10z_v,_B(W,B),&(P));\
}while(0)
#define _Yd(B, W, P, C, NC) \
c14_t NC;do{\
OP_CS();R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=s12_car_p1(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._N,B),_B(_Z2._M,B),&(P),C,_B(W,B));\
}while(0)
#define _Zd(B, W, P, C, NC) \
c14_t NC;do{\
OP_CS();R41_RTICK(4);if(!g_c10z_mode){R41_RTICK(19);if(g_in_b12)R41_RTICK(12);}S12_INC(g_s12_car_all);\
c14_t _c10z_v=C;if(g_c10z_mode){_c10z_v.c10=0;_c10z_v.c11=0;_c10z_v.c12=0;_c10z_v.c13=0;}NC=s12_car_p1(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),_c10z_v,_B(W,B));\
}while(0)
#define _Ye(B, P, ST, HU0, HU1, O0, O1) \
s12_adv_2s(&(P),ST,HU0,HU1,&(O0),&(O1),_B(_Z2.AR8,B),_B(_Z2.AL8,B),_B(_Z2.ER12,B),_B(_Z2.EL12,B))
#define _Ze(B, P, ST, HU0, HU1, O0, O1) \
s12_adv_2s(&(P),ST,HU0,HU1,&(O0),&(O1),_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B)
#define _Yf(A, B, OUT) do { \
_Z5 _ma=(A),_mb=(B);\
if(!_ma.k1&&!_ma.k2&&!_ma.km){(OUT)=_mb;}\
else if(!_mb.k1&&!_mb.k2&&!_mb.km){(OUT)=_ma;}\
else if(!_ma.km&&!_mb.km&&((U)_ma.k1+((U)_ma.k2<<1)+(U)_mb.k1+((U)_mb.k2<<1))<=4){R41_RTICK(8);S12_INC(g_s12_mrg_fast);(OUT)=_L3(_ma,_mb);}\
else{R41_RTICK(9);S12_INC(g_s12_mrg_u64);(OUT)=_L3(_ma,_mb);}\
}while(0)
#define _W1(B, C, P) do { \
\
OP_P0(B);R41_RTICK(3);S12_INC(g_s12_pre_all);\
_Q0(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),\
_B(_Z2._e,B),_B(_Z2._b,B),_B(_Z2._d,B),_B(_Z2._a,B),\
_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._k,B),_B(_Z2._g,B),\
_B(_Z2._j,B),_B(_Z2._f,B),_B(_Z2._N,B),_B(_Z2._M,B),\
_B(_Z2.AR8,B),_B(_Z2.AL8,B),_B(_Z2.ER12,B),_B(_Z2.EL12,B),\
_B(_Z2.rhs14,B),C,&(P));\
}while(0)
#define _W0(B, C, P) do { \
\
OP_P0(B);R41_RTICK(3);S12_INC(g_s12_pre_all);\
_Q0(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,\
_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,\
_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,\
_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,\
_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,\
_Z0.i##B,C,&(P));\
}while(0)
#define _W3(B, P0, P1) do { \
\
OP_PF(B);R41_RTICK(3);S12_INC(g_s12_pre_all);\
_Q2(&(P0),_B(_Z2._b,B),_B(_Z2._a,B),_B(_Z2._g,B),_B(_Z2._f,B),\
_B(_Z2.dba1,B),_B(_Z2.dba2,B),_B(_Z2.AR8,B),_B(_Z2.AL8,B),\
_B(_Z2.ER12,B),_B(_Z2.EL12,B),&(P1));\
}while(0)
#define _W2(B, P0, P1) do { \
\
OP_PF(B);R41_RTICK(3);S12_INC(g_s12_pre_all);\
_Q2(&(P0),_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,\
_Z0.v##B,_Z0.w##B,_Z0.r##B,_Z0.s##B,\
_Z0.t##B,_Z0.u##B,&(P1));\
}while(0)
#define _W5(B, P, C, NC) \
c14_t NC;do{\
OP_C0();R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=_Q3(_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._N,B),_B(_Z2._M,B),&(P),C);\
}while(0)
#define _W4(B, P, C, NC) \
c14_t NC;do{\
OP_C0();R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=_Q3(_Z0.c##B,_Z0.d##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);\
}while(0)
#define _W7(B, P, C, NC) \
c14_t NC;do{\
OP_CF();R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=_Q4(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._b,B),_B(_Z2._a,B),_B(_Z2._g,B),_B(_Z2._f,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._N,B),_B(_Z2._M,B),&(P),C);\
}while(0)
#define _W6(B, P, C, NC) \
c14_t NC;do{\
OP_CF();R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=_Q4(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);\
}while(0)
#define _W8(B, W, P, C, NC) \
c14_t NC;do{\
OP_CF();R41_RTICK(4);if(!g_c10z_mode){R41_RTICK(19);if(g_in_b12)R41_RTICK(12);}S12_INC(g_s12_car_all);\
c14_t _c10z_v=C;if(g_c10z_mode){_c10z_v.c10=0;_c10z_v.c11=0;_c10z_v.c12=0;_c10z_v.c13=0;}NC=_Q5(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),_c10z_v,_B(W,B));\
}while(0)
#define _W9(B, P, ST, HU1) \
_Q8(&(P),ST,HU1,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B)
#endif
static __attribute__((noinline)) _a4 v710_ni_rt(U id){R41_RTICK(id);}
static __attribute__((noinline)) _a4 v710_ni_pp1(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,b1 wb,_Zf*p){if(g_c10z_mode){c.c10=0;c.c11=0;c.c12=0;c.c13=0;}s12_pre_p1(ab0,ab1,t11l,t11r,cchL,mchL,cchR,mchR,ce0l,ce0r,cmL,xmL,cmR,xmR,ct0l,ct0r,ar8,al8,er12,el12,r14,c,wb,p);}
static __attribute__((noinline)) _a4 v710_ni_Q0(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,_Zf*p){if(g_c10z_mode){c.c10=0;c.c11=0;c.c12=0;c.c13=0;}_Q0(ab0,ab1,t11l,t11r,cchL,mchL,cchR,mchR,ce0l,ce0r,cmL,xmL,cmR,xmR,ct0l,ct0r,ar8,al8,er12,el12,r14,c,p);}
static __attribute__((noinline)) _a4 v710_ni_Q0r(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,_Zf*p){_Q0(ab0,ab1,t11l,t11r,cchL,mchL,cchR,mchR,ce0l,ce0r,cmL,xmL,cmR,xmR,ct0l,ct0r,ar8,al8,er12,el12,r14,c,p);}
static __attribute__((noinline)) _a4 v710_ni_Q2(_a7 _Zf*p0,b1 mchL,b1 mchR,b1 xmL,b1 xmR,b1 dba1,b1 dba2,b1 ar8,b1 al8,b1 er12,b1 el12,_Zf*p1){_Q2(p0,mchL,mchR,xmL,xmR,dba1,dba2,ar8,al8,er12,el12,p1);}
static __attribute__((noinline)) c14_t v710_ni_cp1(b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c,b1 wb){if(g_c10z_mode){c.c10=0;c.c11=0;c.c12=0;c.c13=0;}Y s12_car_p1(ab0,ab1,t11l,t11r,ce0l,ce0r,ct0l,ct0r,p,c,wb);}
static __attribute__((noinline)) c14_t v710_ni_Q3(b1 t11l,b1 t11r,b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){if(g_c10z_mode){c.c10=0;c.c11=0;c.c12=0;c.c13=0;}Y _Q3(t11l,t11r,ce0l,ce0r,ct0l,ct0r,p,c);}
static __attribute__((noinline)) c14_t v710_ni_Q3r(b1 t11l,b1 t11r,b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){Y _Q3(t11l,t11r,ce0l,ce0r,ct0l,ct0r,p,c);}
static __attribute__((noinline)) c14_t v710_ni_Q4(_bo b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){if(g_c10z_mode){c.c10=0;c.c11=0;c.c12=0;c.c13=0;}Y _Q4(ab0,ab1,t11l,t11r,mchL,mchR,xmL,xmR,ce0l,ce0r,ct0l,ct0r,p,c);}
static __attribute__((noinline)) c14_t v710_ni_Q4r(_bo b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){Y _Q4(ab0,ab1,t11l,t11r,mchL,mchR,xmL,xmR,ce0l,ce0r,ct0l,ct0r,p,c);}
static __attribute__((noinline)) c14_t v710_ni_Q5(_bo b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c,b1 wb){if(g_c10z_mode){c.c10=0;c.c11=0;c.c12=0;c.c13=0;}Y _Q5(ab0,ab1,t11l,t11r,mchL,mchR,xmL,xmR,ce0l,ce0r,ct0l,ct0r,p,c,wb);}
static __attribute__((noinline)) _a4 v710_ni_adv(_a7 _Zf*p,_Z5 st,b1 hu0,b1 hu1,_Z5*o0,_Z5*o1,b1 ar8,b1 al8,b1 er12,b1 el12){s12_adv_2s(p,st,hu0,hu1,o0,o1,ar8,al8,er12,el12);}
#undef _W0Z
#undef _W4Z
#undef _W6Z
#undef _Zc
#undef _Zd
#undef _Ze
#undef _W0
#undef _W2
#undef _W4
#undef _W6
#undef _W8
#define _W0Z(B,C,P) do{OP_P0(B);R41_RTICK(3);S12_INC(g_s12_pre_all);v710_ni_Q0(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,_Z0.i##B,C,&(P));}while(0)
#define _W4Z(B,P,C,NC) c14_t NC;do{OP_C0();R41_RTICK(4);S12_INC(g_s12_car_all);NC=v710_ni_Q3(_Z0.c##B,_Z0.d##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);}while(0)
#define _W6Z(B,P,C,NC) c14_t NC;do{OP_CF();R41_RTICK(4);S12_INC(g_s12_car_all);NC=v710_ni_Q4(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);}while(0)
#define _Zc(B,W,C,P) do{OP_PS(B);R41_RTICK(3);if(!g_c10z_mode){R41_RTICK(19);if(g_in_b12)R41_RTICK(12);}S12_INC(g_s12_pre_all);v710_ni_pp1(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,_Z0.i##B,C,_B(W,B),&(P));}while(0)
#define _Zd(B,W,P,C,NC) c14_t NC;do{OP_CS();R41_RTICK(4);if(!g_c10z_mode){R41_RTICK(19);if(g_in_b12)R41_RTICK(12);}S12_INC(g_s12_car_all);NC=v710_ni_cp1(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C,_B(W,B));}while(0)
#define _Ze(B,P,ST,HU0,HU1,O0,O1) v710_ni_adv(&(P),ST,HU0,HU1,&(O0),&(O1),_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B)
#define _W0(B,C,P) do{OP_P0(B);R41_RTICK(3);S12_INC(g_s12_pre_all);v710_ni_Q0r(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,_Z0.i##B,C,&(P));}while(0)
#define _W2(B,P0,P1) do{OP_PF(B);R41_RTICK(3);S12_INC(g_s12_pre_all);v710_ni_Q2(&(P0),_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.v##B,_Z0.w##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,&(P1));}while(0)
#define _W4(B,P,C,NC) c14_t NC;do{OP_C0();R41_RTICK(4);S12_INC(g_s12_car_all);NC=v710_ni_Q3r(_Z0.c##B,_Z0.d##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);}while(0)
#define _W6(B,P,C,NC) c14_t NC;do{OP_CF();R41_RTICK(4);S12_INC(g_s12_car_all);NC=v710_ni_Q4r(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);}while(0)
#define _W8(B,W,P,C,NC) c14_t NC;do{OP_CF();R41_RTICK(4);if(!g_c10z_mode){R41_RTICK(19);if(g_in_b12)R41_RTICK(12);}S12_INC(g_s12_car_all);NC=v710_ni_Q5(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C,_B(W,B));}while(0)
LN _a4 _1C(_a4);
static void b4_pair_k11(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,_Z5 st,b1 hu1,_Z5*o0,_Z5*o1,c14_t*nc0,c14_t*nc1){if(_xi){_Zh=1;*o0=_Z4();*o1=_Z4();return;}
if(g_c10z_mode&&!st.km&&st.k1&&!st.k2){
OP_P0(0);R41_RTICK(3);S12_INC(g_s12_pre_all);S12_INC(g_s12_pre_all);
b1 k_e0l=(b1)(ce0l^cchL),k_e0r=(b1)(ce0r^cchR),k_t0l=(b1)(ct0l^cmL^(xmL&al8)),k_t0r=(b1)(ct0r^cmR^(xmR&ar8));
b1 k_a8l=(b1)(al8^t11l),k_a8r=(b1)(ar8^t11r),k_nr=(b1)(ar8^al8^r14);
b1 dba1=(b1)(mchR^xmR),dba2=(b1)(mchL^xmL),d_B=(b1)(mchL|el12),d_D=(b1)(mchR|er12),d_BD=(b1)(d_B^d_D);
b1 el11=(b1)(ab0^c.c0),er11=(b1)(ab1^c.c1),ax7l=(b1)(el11^c.c2),ax7r=(b1)(er11^c.c3);
b1 d_al=(b1)(k_a8l^ax7l),d_ar=(b1)(k_a8r^ax7r),mcL=(b1)(mchL&el11),mcR=(b1)(mchR&er11);
b1 e10L=(b1)((k_e0l^c.c4)^mcL),e10R=(b1)((k_e0r^c.c5)^mcR),mmL=(b1)(xmL&d_al),mmR=(b1)(xmR&d_ar);
b1 t10L=(b1)((k_t0l^c.c6)^mmL),t10R=(b1)((k_t0r^c.c7)^mmR),da1=(b1)((e10R^t10R)^c.c8),da2=(b1)((e10L^t10L)^c.c9);
pk6_t pk=st.pa;
b1 sa1=(b1)((ar8^pk.ca1)^da1),sa2=(b1)((al8^pk.ca2)^da2),se2=(b1)(pk.ce2^e10L),se1=(b1)(pk.ce1^e10R);
b1 sa1_u=hu1?(b1)!sa1:sa1,sa2_u=hu1?(b1)!sa2:sa2,se1_u=hu1?(b1)!se1:se1,se2_u=hu1?(b1)!se2:se2;
b1 tA0=(b1)(d_ar&sa1_u),tC0=(b1)(d_al&sa2_u),B0=(b1)(se2_u^(el12&(el11^se2_u))),D0=(b1)(se1_u^(er12&(er11^se1_u)));
b1 p00=(b1)!(((tA0^B0)^(tC0^D0))^(pk.q0^k_nr));
b1 d_tA=dba1?(b1)!(d_ar^sa1_u):sa1_u,d_tC=dba2?(b1)!(d_al^sa2_u):sa2_u;
b1 q00=(b1)(p00^((d_tA^d_tC)^d_BD));
*o0=_Z4();*o1=_Z4();
b1 chL=0,chR=0,mL=0,mR=0,q0_nr=0;
if(p00||q00){chL=(b1)(cchL^mcL);chR=(b1)(cchR^mcR);mL=(b1)((cmL^(xmL&al8))^mmL);mR=(b1)((cmR^(xmR&ar8))^mmR);q0_nr=(b1)(pk.q0&!r14);}
if(p00){
OP_C0();R41_RTICK(4);S12_INC(g_s12_car_all);
b1 A0=(b1)(tA0^ar8),nC0=(b1)!(tC0^al8),nD0=(b1)!D0,t1=(b1)(A0^B0),s1=(b1)(t1^nC0);
b1 cc1=(b1)((A0&B0)|(t1&nC0)),cc2=(b1)((s1&nD0)^q0_nr),t3=(b1)(pk.q1^cc1);
o0->k1=1;o0->m=0ULL;o0->pa.q0=(b1)(t3^cc2);o0->pa.q1=(b1)((pk.q1&cc1)|(t3&cc2));
o0->pa.ca1=hu1?(b1)(pk.ca1|da1):(b1)(pk.ca1&da1);o0->pa.ca2=hu1?(b1)(pk.ca2|da2):(b1)(pk.ca2&da2);
o0->pa.ce1=hu1?(b1)(pk.ce1|e10R):(b1)(pk.ce1&e10R);o0->pa.ce2=hu1?(b1)(pk.ce2|e10L):(b1)(pk.ce2&e10L);
c14_t nc={0};nc.c0=(b1)(el11&c.c0);nc.c1=(b1)(er11&c.c1);
nc.c2=(b1)(c.c2^((!ax7l)&(c.c2^t11l)));nc.c3=(b1)(c.c3^((!ax7r)&(c.c3^t11r)));
nc.c4=(b1)(((!ce0l)&chL)|(e10L&c.c4));nc.c5=(b1)(((!ce0r)&chR)|(e10R&c.c5));
nc.c6=(b1)(((!ct0l)&mL)|(t10L&c.c6));nc.c7=(b1)(((!ct0r)&mR)|(t10R&c.c7));
nc.c8=(b1)(((!e10R)&t10R)|(da1&c.c8));nc.c9=(b1)(((!e10L)&t10L)|(da2&c.c9));*nc0=nc;
}
if(q00){
OP_CF();R41_RTICK(4);S12_INC(g_s12_car_all);
b1 tA1=(b1)(tA0^d_tA),tC1=(b1)(tC0^d_tC),B1=(b1)(B0^d_B),D1=(b1)(D0^d_D);
b1 A0=(b1)(tA1^ar8),nC0=(b1)!(tC1^al8),nD0=(b1)!D1,t1=(b1)(A0^B1),s1=(b1)(t1^nC0);
b1 cc1=(b1)((A0&B1)|(t1&nC0)),cc2=(b1)((s1&nD0)^q0_nr),t3=(b1)(pk.q1^cc1);
b1 da11=(b1)(da1^dba1),da21=(b1)(da2^dba2),e10L1=(b1)(e10L^mchL),e10R1=(b1)(e10R^mchR);
o1->k1=1;o1->m=0ULL;o1->pa.q0=(b1)(t3^cc2);o1->pa.q1=(b1)((pk.q1&cc1)|(t3&cc2));
o1->pa.ca1=hu1?(b1)(pk.ca1|da11):(b1)(pk.ca1&da11);o1->pa.ca2=hu1?(b1)(pk.ca2|da21):(b1)(pk.ca2&da21);
o1->pa.ce1=hu1?(b1)(pk.ce1|e10R1):(b1)(pk.ce1&e10R1);o1->pa.ce2=hu1?(b1)(pk.ce2|e10L1):(b1)(pk.ce2&e10L1);
b1 t10L1=(b1)(t10L^xmL),t10R1=(b1)(t10R^xmR),chL1=(b1)(chL^mchL),chR1=(b1)(chR^mchR),mL1=(b1)(mL^xmL),mR1=(b1)(mR^xmR);
c14_t nc={0};nc.c0=(b1)((!ab0)|c.c0);nc.c1=(b1)((!ab1)|c.c1);
nc.c2=(b1)(c.c2^(ax7l&(c.c2^t11l)));nc.c3=(b1)(c.c3^(ax7r&(c.c3^t11r)));
nc.c4=(b1)(((!ce0l)&chL1)|(e10L1&c.c4));nc.c5=(b1)(((!ce0r)&chR1)|(e10R1&c.c5));
nc.c6=(b1)(((!ct0l)&mL1)|(t10L1&c.c6));nc.c7=(b1)(((!ct0r)&mR1)|(t10R1&c.c7));
nc.c8=(b1)(((!e10R1)&t10R1)|(da11&c.c8));nc.c9=(b1)(((!e10L1)&t10L1)|(da21&c.c9));*nc1=nc;
}
Y;
}
_Zf p0={0},p1={0};_Z5 t0,t1;c14_t c0=c;if(g_c10z_mode){c0.c10=0;c0.c11=0;c0.c12=0;c0.c13=0;}
OP_P0(0);R41_RTICK(3);S12_INC(g_s12_pre_all);
_Q0(ab0,ab1,t11l,t11r,cchL,mchL,cchR,mchR,ce0l,ce0r,cmL,xmL,cmR,xmR,ct0l,ct0r,ar8,al8,er12,el12,r14,c0,&p0);
s12_adv_2s(&p0,st,(b1)!hu1,hu1,&t0,&t1,ar8,al8,er12,el12);*o0=hu1?t1:t0;
if(_Z3(*o0)){OP_C0();R41_RTICK(4);S12_INC(g_s12_car_all);*nc0=_Q3(t11l,t11r,ce0l,ce0r,ct0l,ct0r,&p0,c0);}
OP_PF(0);R41_RTICK(3);S12_INC(g_s12_pre_all);
_Q2(&p0,mchL,mchR,xmL,xmR,(b1)(mchR^xmR),(b1)(mchL^xmL),ar8,al8,er12,el12,&p1);
s12_adv_2s(&p1,st,(b1)!hu1,hu1,&t0,&t1,ar8,al8,er12,el12);*o1=hu1?t1:t0;
if(_Z3(*o1)){OP_CF();R41_RTICK(4);S12_INC(g_s12_car_all);*nc1=_Q4(ab0,ab1,t11l,t11r,mchL,mchR,xmL,xmR,ce0l,ce0r,ct0l,ct0r,&p1,c0);}
}
static void b4_pair_k12(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,_Z5 st,_Z5*o00,_Z5*o01,_Z5*o10,_Z5*o11,c14_t*nc0,c14_t*nc1){if(_xi){_Zh=1;*o00=_Z4();*o01=_Z4();*o10=_Z4();*o11=_Z4();return;}
if(g_c10z_mode&&!st.km&&st.k1&&!st.k2){
OP_P0(0);R41_RTICK(3);S12_INC(g_s12_pre_all);S12_INC(g_s12_pre_all);
b1 k_e0l=(b1)(ce0l^cchL),k_e0r=(b1)(ce0r^cchR),k_t0l=(b1)(ct0l^cmL^(xmL&al8)),k_t0r=(b1)(ct0r^cmR^(xmR&ar8));
b1 k_a8l=(b1)(al8^t11l),k_a8r=(b1)(ar8^t11r),k_nr=(b1)(ar8^al8^r14);
b1 dba1=(b1)(mchR^xmR),dba2=(b1)(mchL^xmL),d_B=(b1)(mchL|el12),d_D=(b1)(mchR|er12),d_BD=(b1)(d_B^d_D),k_e12=(b1)(er12^el12);
b1 el11=(b1)(ab0^c.c0),er11=(b1)(ab1^c.c1),ax7l=(b1)(el11^c.c2),ax7r=(b1)(er11^c.c3);
b1 d_al=(b1)(k_a8l^ax7l),d_ar=(b1)(k_a8r^ax7r),mcL=(b1)(mchL&el11),mcR=(b1)(mchR&er11);
b1 e10L=(b1)((k_e0l^c.c4)^mcL),e10R=(b1)((k_e0r^c.c5)^mcR),mmL=(b1)(xmL&d_al),mmR=(b1)(xmR&d_ar);
b1 t10L=(b1)((k_t0l^c.c6)^mmL),t10R=(b1)((k_t0r^c.c7)^mmR),da1=(b1)((e10R^t10R)^c.c8),da2=(b1)((e10L^t10L)^c.c9);
pk6_t pk=st.pa;
b1 sa1=(b1)((ar8^pk.ca1)^da1),sa2=(b1)((al8^pk.ca2)^da2),se2=(b1)(pk.ce2^e10L),se1=(b1)(pk.ce1^e10R);
b1 tA0=(b1)(d_ar&sa1),tC0=(b1)(d_al&sa2),B0=(b1)(se2^(el12&(el11^se2))),D0=(b1)(se1^(er12&(er11^se1)));
b1 p00=(b1)!(((tA0^B0)^(tC0^D0))^(pk.q0^k_nr)),du=(b1)((d_ar^d_al)^k_e12);
b1 a0=p00,a1=(b1)(p00^du);
b1 d_tA=dba1?(b1)!(d_ar^sa1):sa1,d_tC=dba2?(b1)!(d_al^sa2):sa2;
b1 q00=(b1)(p00^((d_tA^d_tC)^d_BD)),b0=q00,b1v=(b1)(q00^du);
*o00=_Z4();*o01=_Z4();*o10=_Z4();*o11=_Z4();
b1 chL=0,chR=0,mL=0,mR=0,q0_nr=0;
if((a0|a1)|(b0|b1v)){chL=(b1)(cchL^mcL);chR=(b1)(cchR^mcR);mL=(b1)((cmL^(xmL&al8))^mmL);mR=(b1)((cmR^(xmR&ar8))^mmR);q0_nr=(b1)(pk.q0&!r14);}
if(a0|a1){
OP_C0();R41_RTICK(4);S12_INC(g_s12_car_all);
b1 A0=(b1)(tA0^ar8),nC0=(b1)!(tC0^al8),nD0=(b1)!D0;
if(a0){b1 t1=(b1)(A0^B0),s1=(b1)(t1^nC0),cc1=(b1)((A0&B0)|(t1&nC0)),cc2=(b1)((s1&nD0)^q0_nr),t3=(b1)(pk.q1^cc1);o00->k1=1;o00->m=0ULL;o00->pa.q0=(b1)(t3^cc2);o00->pa.q1=(b1)((pk.q1&cc1)|(t3&cc2));o00->pa.ca1=(b1)(pk.ca1&da1);o00->pa.ca2=(b1)(pk.ca2&da2);o00->pa.ce1=(b1)(pk.ce1&e10R);o00->pa.ce2=(b1)(pk.ce2&e10L);}
if(a1){b1 A1=(b1)(A0^d_ar),B1=(b1)(B0^!el12),nC1=(b1)(nC0^d_al),nD1=(b1)(nD0^!er12),u1=(b1)(A1^B1),v1=(b1)(u1^nC1),cc1=(b1)((A1&B1)|(u1&nC1)),cc2=(b1)((v1&nD1)^q0_nr),t3=(b1)(pk.q1^cc1);o01->k1=1;o01->m=0ULL;o01->pa.q0=(b1)(t3^cc2);o01->pa.q1=(b1)((pk.q1&cc1)|(t3&cc2));o01->pa.ca1=(b1)(pk.ca1|da1);o01->pa.ca2=(b1)(pk.ca2|da2);o01->pa.ce1=(b1)(pk.ce1|e10R);o01->pa.ce2=(b1)(pk.ce2|e10L);}
c14_t nc={0};nc.c0=(b1)(el11&c.c0);nc.c1=(b1)(er11&c.c1);
nc.c2=(b1)(c.c2^((!ax7l)&(c.c2^t11l)));nc.c3=(b1)(c.c3^((!ax7r)&(c.c3^t11r)));
nc.c4=(b1)(((!ce0l)&chL)|(e10L&c.c4));nc.c5=(b1)(((!ce0r)&chR)|(e10R&c.c5));
nc.c6=(b1)(((!ct0l)&mL)|(t10L&c.c6));nc.c7=(b1)(((!ct0r)&mR)|(t10R&c.c7));
nc.c8=(b1)(((!e10R)&t10R)|(da1&c.c8));nc.c9=(b1)(((!e10L)&t10L)|(da2&c.c9));*nc0=nc;
}
if(b0|b1v){
OP_CF();R41_RTICK(4);S12_INC(g_s12_car_all);
b1 tA1=(b1)(tA0^d_tA),tC1=(b1)(tC0^d_tC),B1=(b1)(B0^d_B),D1=(b1)(D0^d_D);
b1 A0=(b1)(tA1^ar8),nC0=(b1)!(tC1^al8),nD0=(b1)!D1;
b1 da11=(b1)(da1^dba1),da21=(b1)(da2^dba2),e10L1=(b1)(e10L^mchL),e10R1=(b1)(e10R^mchR);
if(b0){b1 t1=(b1)(A0^B1),s1=(b1)(t1^nC0),cc1=(b1)((A0&B1)|(t1&nC0)),cc2=(b1)((s1&nD0)^q0_nr),t3=(b1)(pk.q1^cc1);o10->k1=1;o10->m=0ULL;o10->pa.q0=(b1)(t3^cc2);o10->pa.q1=(b1)((pk.q1&cc1)|(t3&cc2));o10->pa.ca1=(b1)(pk.ca1&da11);o10->pa.ca2=(b1)(pk.ca2&da21);o10->pa.ce1=(b1)(pk.ce1&e10R1);o10->pa.ce2=(b1)(pk.ce2&e10L1);}
if(b1v){b1 A1=(b1)(A0^!d_ar),B1u=(b1)(B1^!el12),nC1=(b1)(nC0^!d_al),nD1=(b1)(nD0^!er12),u1=(b1)(A1^B1u),v1=(b1)(u1^nC1),cc1=(b1)((A1&B1u)|(u1&nC1)),cc2=(b1)((v1&nD1)^q0_nr),t3=(b1)(pk.q1^cc1);o11->k1=1;o11->m=0ULL;o11->pa.q0=(b1)(t3^cc2);o11->pa.q1=(b1)((pk.q1&cc1)|(t3&cc2));o11->pa.ca1=(b1)(pk.ca1|da11);o11->pa.ca2=(b1)(pk.ca2|da21);o11->pa.ce1=(b1)(pk.ce1|e10R1);o11->pa.ce2=(b1)(pk.ce2|e10L1);}
b1 t10L1=(b1)(t10L^xmL),t10R1=(b1)(t10R^xmR),chL1=(b1)(chL^mchL),chR1=(b1)(chR^mchR),mL1=(b1)(mL^xmL),mR1=(b1)(mR^xmR);
c14_t nc={0};nc.c0=(b1)((!ab0)|c.c0);nc.c1=(b1)((!ab1)|c.c1);
nc.c2=(b1)(c.c2^(ax7l&(c.c2^t11l)));nc.c3=(b1)(c.c3^(ax7r&(c.c3^t11r)));
nc.c4=(b1)(((!ce0l)&chL1)|(e10L1&c.c4));nc.c5=(b1)(((!ce0r)&chR1)|(e10R1&c.c5));
nc.c6=(b1)(((!ct0l)&mL1)|(t10L1&c.c6));nc.c7=(b1)(((!ct0r)&mR1)|(t10R1&c.c7));
nc.c8=(b1)(((!e10R1)&t10R1)|(da11&c.c8));nc.c9=(b1)(((!e10L1)&t10L1)|(da21&c.c9));*nc1=nc;
}
Y;
}
_Zf p0={0},p1={0};c14_t c0=c;if(g_c10z_mode){c0.c10=0;c0.c11=0;c0.c12=0;c0.c13=0;}
OP_P0(0);R41_RTICK(3);S12_INC(g_s12_pre_all);
_Q0(ab0,ab1,t11l,t11r,cchL,mchL,cchR,mchR,ce0l,ce0r,cmL,xmL,cmR,xmR,ct0l,ct0r,ar8,al8,er12,el12,r14,c0,&p0);
s12_adv_2s(&p0,st,1,1,o00,o01,ar8,al8,er12,el12);
if(_Z3(*o00)|_Z3(*o01)){OP_C0();R41_RTICK(4);S12_INC(g_s12_car_all);*nc0=_Q3(t11l,t11r,ce0l,ce0r,ct0l,ct0r,&p0,c0);}
OP_PF(0);R41_RTICK(3);S12_INC(g_s12_pre_all);
_Q2(&p0,mchL,mchR,xmL,xmR,(b1)(mchR^xmR),(b1)(mchL^xmL),ar8,al8,er12,el12,&p1);
s12_adv_2s(&p1,st,1,1,o10,o11,ar8,al8,er12,el12);
if(_Z3(*o10)|_Z3(*o11)){OP_CF();R41_RTICK(4);S12_INC(g_s12_car_all);*nc1=_Q4(ab0,ab1,t11l,t11r,mchL,mchR,xmL,xmR,ce0l,ce0r,ct0l,ct0r,&p1,c0);}
}
#define _B4_K11(B,C,ST,HU1,O0,O1,NC0,NC1) b4_pair_k11(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,_Z0.i##B,(C),(ST),(HU1),&(O0),&(O1),&(NC0),&(NC1))
#define _B4_K12(B,C,ST,O00,O01,O10,O11,NC0,NC1) b4_pair_k12(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,_Z0.i##B,(C),(ST),&(O00),&(O01),&(O10),&(O11),&(NC0),&(NC1))
AI U r41_add_0x88000_top2(U r0,U dw30){U res=r0&0x7FFFu,b15=(r0>>15u)&1u;res|=(b15^1u)<<15u;U c=b15;for(U b=16u;b<=18u;b++){U x=(r0>>b)&1u;res|=(x^c)<<b;c=x&c;}U x19=(r0>>19u)&1u;res|=(x19^c^1u)<<19u;c=x19|c;for(U b=20u;b<=29u;b++){U x=(r0>>b)&1u;res|=(x^c)<<b;c=x&c;}U x30=(r0>>30u)&1u,t30=x30^c,c30=x30&c,n30=dw30^1u,x31=(r0>>31u)&1u;res|=((t30^1u)<<30u)|((x31^c30^t30^n30)<<31u);Y res;}
AI U r41_sub_const11(U x,U cv){U res=0u,bo=0u;for(U b=0u;b<11u;b++){U xb=(x>>b)&1u,cb=(cv>>b)&1u;U d=cb?(xb^bo^1u):(xb^bo),nb=cb?((xb^1u)|bo):((xb^1u)&bo);res|=d<<b;bo=nb;}Y res;}
LN _a4 p1_w15_s29(U _w29,c14_t _c29,_Z5 _s29){_ad{b1 _ub30=(b1)!(_yX^g_cur_b21);if(!_Zh){
_Z5 _s30a,_s30b;c14_t _c30a,_c30b;_B4_K11(30,_c29,_s29,_ub30,_s30a,_s30b,_c30a,_c30b);if(_Z3(_s30a)){U _w31a=(g_df_active&&g_df_wi10)?(_w29^(_0E&0x80000000u)):_w29;_Zf _p31;_Zc(31,_w31a,_c30a,_p31);_cc if(_W9(31,_p31,_s30a,_u31))p1_emit_eq14_leaf(_w31a,SM7_FULL);}if(!_Zh&&!_xi&&_Z3(_s30b)){U _w30=_w29^0x40000000u;U _w31b=(g_df_active&&g_df_wi10)?(_w30^(_0E&0x80000000u)):_w30;_Zf _p31;_Zc(31,_w31b,_c30b,_p31);_cc if(_W9(31,_p31,_s30b,_u31))p1_emit_eq14_leaf(_w31b,SM7_FULL);}
}}}LN _a4 p1_w15_s26(U _w26,c14_t _c26,_Z5 _s26){_ad{U _w27=_w26;_Zf _p27;_Zc(27,_w27,_c26,_p27);b1 _u27_r=(b1)(_0d^_P^_Q^_x4^_yN);b1 _hu0_27=_z?(b1)!_u27_r:(b1)1u;b1 _hu1_27=_z?_u27_r:(b1)1u;_Z5 _s27_0,_s27_1;_Ze(27,_p27,_s26,_hu0_27,_hu1_27,_s27_0,_s27_1);if(_Z3(_s27_0)|_Z3(_s27_1)){_Zd(27,_w27,_p27,_c26,_c27);for(U _ui27=0;_ui27<2&&!_Zh&&!_xi;_ui27++){_Z5 _s27=_ui27?_s27_1:_s27_0;if(!_Z3(_s27))_a2;_0e=(b1)_ui27;{U _w28=_w27;_Zf _p28;_Zc(28,_w28,_c27,_p28);_Z5 _s28_0,_s28_1,_s28;_Ze(28,_p28,_s27,1,1,_s28_0,_s28_1);_Yf(_s28_0,_s28_1,_s28);if(_Z3(_s28)){_Zd(28,_w28,_p28,_c27,_c28);{_Zf _p29_c0={0},_p29_c1={0};U _p29_sw=(_w28&0x20000000u)?1u:0u;U _p29_both=(g_df_active&&g_df_w11_ok&&(g_df_m23&0x0F0Fu)&&(g_df_m23&0xF0F0u));_Z5 _b4_s29a={0},_b4_s29b={0};c14_t _b4_c29a={0},_b4_c29b={0};
if(_p29_both){_B4_K11(29,_c28,_s28,(b1)!(_P^_x4^_yX^_yN^g_cur_b21),_b4_s29a,_b4_s29b,_b4_c29a,_b4_c29b);}
if(g_df_active){v710_ni_rt(21);DF_P(g_df_rt_sp++);}for(U _fw8=0u;_fw8<2u&&!_Zh&&!_xi;_fw8++){u16 _sv_m29=g_df_m29;u8 _sv_wi8=g_df_wi8;if(g_df_active){u16 _mm=_fw8?(g_df_m23&0xF0F0u):(g_df_m23&0x0F0Fu);if(!_mm)continue;g_df_m29=_mm;g_df_wi8=(u8)_fw8;if(!_fw8){DF_P(if(g_df_m23&0xF0F0u)g_df_sp29[1]++;else g_df_sp29[0]++);}}else if(_fw8)continue;{U _w29=(g_df_active&&_fw8)?(_w28^(_0M&0x20000000u)):_w28;U _bb29=_fw8^_p29_sw;_Z5 _s29;c14_t _c29;
if(_p29_both){_s29=_bb29?_b4_s29b:_b4_s29a;_c29=_bb29?_b4_c29b:_b4_c29a;if(_Z3(_s29))p1_w15_s29(_w29,_c29,_s29);}else{
_Zf _p29;if(_p29_both){if(!_bb29)_p29=_p29_c0;else{_W2(29,_p29_c0,_p29_c1);_p29=_p29_c1;}}else{_Zc(29,_w29,_c28,_p29);}b1 _ub29=(b1)!(_P^_x4^_yX^_yN^g_cur_b21);_Z5 _s29_0,_s29_1;_Ze(29,_p29,_s28,(b1)!_ub29,_ub29,_s29_0,_s29_1);_s29=_ub29?_s29_1:_s29_0;if(_Z3(_s29)){if(_p29_both){if(!_bb29){_W4Z(29,_p29_c0,_c28,_t29);_c29=_t29;}else{_W6Z(29,_p29_c1,_c28,_t29);_c29=_t29;}}else{_Zd(29,_w29,_p29,_c28,_t29);_c29=_t29;}p1_w15_s29(_w29,_c29,_s29);}}}g_df_m29=_sv_m29;g_df_wi8=_sv_wi8;}}}}}}_0e=0;}}LN _a4 p1_w15_s23(U _w23,c14_t _c23,_Z5 _s23){_ad{U _m0_24=(U)_R,_m1_24=(U)_yz;b1 _m2_u=(b1)(_A^_0f^_x4^_yz);_Q=_m2_u;u8 _sv_yS23=_yS;U _sv_f23=0u,_sv_i23=0u;_yS=(u8)((_m2_u<<2)|(_m1_24<<1)|_m0_24);if(_m2_u){_sv_f23=_1W();_sv_i23=w15_b1_get_r14_hi11();_1V(r41_sub_const11(_sv_f23,_1h));w15_b1_set_r14_hi(r41_sub_const11(_sv_i23,_1h));}U _wi24_base=_m2_u?(_w23^_2h[4]):_w23;{
#define _S24_T(_w24,_c24) do{u32 _w25=_w24;_Zf _p25;_Zc(25,_w25,_c24,_p25);b1 _ub25=(b1)!(g_fp_u10^g_cur_id0^g_cur_b21);_Z5 _s25_0,_s25_1,_s25;_Ze(25,_p25,_s24,(b1)!_ub25,_ub25,_s25_0,_s25_1);_s25=_ub25?_s25_1:_s25_0;if(_Z3(_s25)){_Zd(25,_w25,_p25,_c24,_c25);{b1 _ub26=(b1)!(g_cur_c9^g_cur_b21);U _w26_0=_w25&~0x04000000u;_Z5 _s26a,_s26b;c14_t _c26a,_c26b;_B4_K11(26,_c25,_s25,_ub26,_s26a,_s26b,_c26a,_c26b);if(_Z3(_s26a))p1_w15_s26(_w26_0,_c26a,_s26a);if(!_Zh&&!_xi&&_Z3(_s26b))p1_w15_s26(_w26_0|0x04000000u,_c26b,_s26b);}}}while(0)
{b1 _ub24=_Q;if(!_Zh){
_Z5 _s24a,_s24b;c14_t _c24a,_c24b;_B4_K11(24,_c23,_s23,_ub24,_s24a,_s24b,_c24a,_c24b);if(_Z3(_s24a)){_Z5 _s24=_s24a;_S24_T(_wi24_base,_c24a);}if(!_Zh&&!_xi&&_Z3(_s24b)){_Z5 _s24=_s24b;_S24_T(_wi24_base^_yZ,_c24b);}
}}
#undef _S24_T
}if(_m2_u){_1V(_sv_f23);w15_b1_set_r14_hi(_sv_i23);}_yS=_sv_yS23;_Q=0;}}LN _a4 p1_w15_s19(U _w19,c14_t _c19,_Z5 _s19){_ad{U _m1_20=(U)_yz;u8 _sv_yS19=_yS;U _sv_f19=_1W(),_sv_i19=w15_b1_get_r14_hi11();U _f_m1=_m1_20?r41_sub_const11(_sv_f19,_1i):_sv_f19;U _i_m1=_m1_20?r41_sub_const11(_sv_i19,_1i):_sv_i19;U _f_m10=r41_sub_const11(_f_m1,_1j),_i_m10=r41_sub_const11(_i_m1,_1j);U _w19_c0=_w19&~0x00100000u;_Z5 _s20_00={0},_s20_01={0},_s20_10={0},_s20_11={0};c14_t _c20a={0},_c20b={0};
_B4_K12(20,_c19,_s19,_s20_00,_s20_01,_s20_10,_s20_11,_c20a,_c20b);
for(U _wi20=0;_wi20<2&&!_Zh&&!_xi;_wi20++){U _w20_b=_wi20?(_w19_c0|0x00100000u):_w19_c0;_Z5 _s20_0,_s20_1;c14_t _c20;
_s20_0=_wi20?_s20_10:_s20_00;_s20_1=_wi20?_s20_11:_s20_01;_c20=_wi20?_c20b:_c20a;if(_Z3(_s20_0)|_Z3(_s20_1)){
for(U _vr20=0;_vr20<2&&!_Zh&&!_xi;_vr20++){_Z5 _s20=_vr20?_s20_1:_s20_0;if(!_Z3(_s20))continue;_R=(b1)_vr20;_yS=(u8)((_m1_20<<1)|_vr20);_1V(_vr20?_f_m10:_f_m1);w15_b1_set_r14_hi(_vr20?_i_m10:_i_m1);U _w20=_vr20?(_w20_b^_2h[1]):_w20_b;{_Zf _p21_c0={0},_p21_c1={0};U _p21_sw=(_w20&0x00200000u)?1u:0u;U _p21_both=(g_df_active&&g_df_w11_ok&&(g_df_m14&0x5555u)&&(g_df_m14&0xAAAAu));_Z5 _b4_s21_00={0},_b4_s21_01={0},_b4_s21_10={0},_b4_s21_11={0};c14_t _b4_c21a={0},_b4_c21b={0};
if(_p21_both){_B4_K12(21,_c20,_s20,_b4_s21_00,_b4_s21_01,_b4_s21_10,_b4_s21_11,_b4_c21a,_b4_c21b);}
if(g_df_active){v710_ni_rt(21);DF_P(g_df_rt_sp++);}for(U _fw0=0u;_fw0<2u&&!_Zh&&!_xi;_fw0++){u16 _sv_m21=g_df_m21;u8 _sv_wi0=g_df_wi0;if(g_df_active){u16 _mm=_fw0?(g_df_m14&0xAAAAu):(g_df_m14&0x5555u);if(!_mm)continue;g_df_m21=_mm;g_df_wi0=(u8)_fw0;if(!_fw0){DF_P(if(g_df_m14&0xAAAAu)g_df_sp21[1]++;else g_df_sp21[0]++);}}else if(_fw0)continue;{U _w21=(g_df_active&&_fw0)?(_w20^(_0x&0x00200000u)):_w20;U _bb21=_fw0^_p21_sw;_Z5 _s21_0,_s21_1;c14_t _c21;
if(_p21_both){_s21_0=_bb21?_b4_s21_10:_b4_s21_00;_s21_1=_bb21?_b4_s21_11:_b4_s21_01;_c21=_bb21?_b4_c21b:_b4_c21a;}else{
_Zf _p21;if(_p21_both){if(!_bb21)_p21=_p21_c0;else{_W2(21,_p21_c0,_p21_c1);_p21=_p21_c1;}}else{_Zc(21,_w21,_c20,_p21);}_Ze(21,_p21,_s20,1,1,_s21_0,_s21_1);if(_Z3(_s21_0)|_Z3(_s21_1)){if(_p21_both){if(!_bb21){_W4Z(21,_p21_c0,_c20,_t21);_c21=_t21;}else{_W6Z(21,_p21_c1,_c20,_t21);_c21=_t21;}}else{_Zd(21,_w21,_p21,_c20,_t21);_c21=_t21;}}}if(_Z3(_s21_0)|_Z3(_s21_1)){for(U _ui21=0;_ui21<2&&!_Zh&&!_xi;_ui21++){_Z5 _s21=_ui21?_s21_1:_s21_0;if(!_Z3(_s21))_a2;_0f=(b1)_ui21;{U _wi22_base=_yz?(_w21^_2h[2]):_w21;{b1 _ub22=_yz;_Z5 _s22a={0},_s22b={0};c14_t _c22a={0},_c22b={0};
_B4_K11(22,_c21,_s21,_ub22,_s22a,_s22b,_c22a,_c22b);
for(U _wi22=0;_wi22<2&&!_Zh&&!_xi;_wi22++){U _w22=_wi22?(_wi22_base^0x00400000u):_wi22_base;_Z5 _s22;c14_t _c22;
_s22=_wi22?_s22b:_s22a;_c22=_wi22?_c22b:_c22a;if(_Z3(_s22)){
{_Zf _p23_c0={0},_p23_c1={0};U _p23_sw=(_w22&0x00800000u)?1u:0u;U _p23_both=(g_df_active&&g_df_w11_ok&&(g_df_m21&0x3333u)&&(g_df_m21&0xCCCCu));_Z5 _b4_s23a={0},_b4_s23b={0};c14_t _b4_c23a={0},_b4_c23b={0};
if(_p23_both){_B4_K11(23,_c22,_s22,(b1)(_A^_x4),_b4_s23a,_b4_s23b,_b4_c23a,_b4_c23b);}
if(g_df_active){v710_ni_rt(21);DF_P(g_df_rt_sp++);}for(U _fw6=0u;_fw6<2u&&!_Zh&&!_xi;_fw6++){u16 _sv_m23=g_df_m23;u8 _sv_wi6=g_df_wi6;if(g_df_active){u16 _mm=_fw6?(g_df_m21&0xCCCCu):(g_df_m21&0x3333u);if(!_mm)continue;g_df_m23=_mm;g_df_wi6=(u8)_fw6;if(!_fw6){DF_P(if(g_df_m21&0xCCCCu)g_df_sp23[1]++;else g_df_sp23[0]++);}}else if(_fw6)continue;U _w23=(g_df_active&&_fw6)?(_w22^(_0N&0x00800000u)):_w22;U _bb23=_fw6^_p23_sw;_Z5 _s23;c14_t _c23;
if(_p23_both){_s23=_bb23?_b4_s23b:_b4_s23a;_c23=_bb23?_b4_c23b:_b4_c23a;if(_Z3(_s23))p1_w15_s23(_w23,_c23,_s23);}else{
_Zf _p23;if(_p23_both){if(!_bb23)_p23=_p23_c0;else{_W2(23,_p23_c0,_p23_c1);_p23=_p23_c1;}}else{_Zc(23,_w23,_c22,_p23);}b1 _ub23=(b1)(_A^_x4);_Z5 _s23_0,_s23_1;_Ze(23,_p23,_s22,(b1)!_ub23,_ub23,_s23_0,_s23_1);_s23=_ub23?_s23_1:_s23_0;if(_Z3(_s23)){if(_p23_both){if(!_bb23){_W4Z(23,_p23_c0,_c22,_t23);_c23=_t23;}else{_W6Z(23,_p23_c1,_c22,_t23);_c23=_t23;}}else{_Zd(23,_w23,_p23,_c22,_t23);_c23=_t23;}p1_w15_s23(_w23,_c23,_s23);}}g_df_m23=_sv_m23;g_df_wi6=_sv_wi6;}}}}}}}}_0f=0;g_df_m21=_sv_m21;g_df_wi0=_sv_wi0;}}}}}}_R=0;_yS=_sv_yS19;_1V(_sv_f19);w15_b1_set_r14_hi(_sv_i19);}}LN _a4 p1_w15_s15(U _w15,c14_t _c15,_Z5 _s15){R41_RTICK(10);if _dj{_Zh=1;Y;}b1 _ab1_28=_Z0.b28,_ab1_29=_Z0.b29,_ab1_30=_Z0.b30,_ab1_31=_Z0.b31;{_Zf _p16_0={0},_p16_1={0};for(U _m2=0;_m2<(_xC?2u:1u)&&!_Zh&&!_xi;_m2++){_xX=(u8)_m2;U _w16=_w15;if(_m2){b1 _c0=_ab1_28,_c1=(b1)(_ab1_29&_c0),_c2=(b1)(_ab1_30&_c1);_Z0.b28=(b1)!_ab1_28;_Z0.b29=(b1)(_ab1_29^_c0);_Z0.b30=(b1)(_ab1_30^_c1);_Z0.b31=(b1)(_ab1_31^_c2);_w16^=_ya;}{_Z5 _s16_0,_s16_1;if(!_m2){if(!(_w16&0x00010000u)){_W0Z(16,_c15,_p16_0);}else{_Zc(16,_w16,_c15,_p16_0);}_Ze(16,_p16_0,_s15,1,1,_s16_0,_s16_1);}else{_W2(16,_p16_0,_p16_1);_Ze(16,_p16_1,_s15,1,1,_s16_0,_s16_1);}if(_Z3(_s16_0)|_Z3(_s16_1)){c14_t _c16;if(!_m2){if(!(_w16&0x00010000u)){_W4Z(16,_p16_0,_c15,_t16);_c16=_t16;}else{_Zd(16,_w16,_p16_0,_c15,_t16);_c16=_t16;}}else{_W8(16,_w16,_p16_1,_c15,_t16);_c16=_t16;}b1 _m5_c=(b1)((!_A)&_z);_Z5 _m5_s;if(_m5_c){_Yf(_s16_0,_s16_1,_m5_s);}for(U _ui16=0;_ui16<(_m5_c?1u:2u)&&!_Zh&&!_xi;_ui16++){_Z5 _s16=_m5_c?_m5_s:(_ui16?_s16_1:_s16_0);if(!_Z3(_s16))_a2;_5=(b1)_ui16;{U _w17=_w16;_Zf _p17;_Zc(17,_w17,_c16,_p17);b1 _u17=(b1)(((!_A)&_z)?1u:(b1)!_5);_0d=_u17;_Z5 _s17_0,_s17_1,_s17;_Ze(17,_p17,_s16,(b1)!_u17,_u17,_s17_0,_s17_1);_s17=_u17?_s17_1:_s17_0;if(_Z3(_s17)){_Zd(17,_w17,_p17,_c16,_c17);{_Z5 _s18a={0},_s18b={0};c14_t _c18a={0},_c18b={0};
_B4_K11(18,_c17,_s17,(b1)!g_cur_b21,_s18a,_s18b,_c18a,_c18b);
for(U _wi18=0;_wi18<2&&!_Zh&&!_xi;_wi18++){U _w18=_wi18?(_w17^0x00040000u):_w17;_Z5 _s18;c14_t _c18;
_s18=_wi18?_s18b:_s18a;_c18=_wi18?_c18b:_c18a;if(_Z3(_s18)){
{b1 _ub19=(b1)(_yy^_yx);
#if R41_K32_MODE
U _w19_0=_w18&~0x00080000u;
_Z5 _s19a,_s19b;c14_t _c19a,_c19b;_B4_K11(19,_c18,_s18,_ub19,_s19a,_s19b,_c19a,_c19b);if(_Z3(_s19a))p1_w15_s19(_w19_0,_c19a,_s19a);if(!_Zh&&!_xi&&_Z3(_s19b))p1_w15_s19(_w19_0|0x00080000u,_c19b,_s19b);
#else
U _b10_m=g_df_active?(((g_df_w0[g_df_wi0]^(g_df_wi6?_0N:0u)^(g_df_wi8?_0M:0u)^(g_df_wi10?_0E:0u))>>10u)&1u):((_w18>>10u)&1u);U _w19=(_w18&~0x00080000u)|(_b10_m<<19u);_Zf _p19_0={0};if(!_b10_m){_W0Z(19,_c18,_p19_0);}else{_Zc(19,_w19,_c18,_p19_0);}_Z5 _s19_0,_s19_1,_s19;_Ze(19,_p19_0,_s18,(b1)!_ub19,_ub19,_s19_0,_s19_1);_s19=_ub19?_s19_1:_s19_0;if(_Z3(_s19)){c14_t _c19;if(!_b10_m){_W4Z(19,_p19_0,_c18,_t19);_c19=_t19;}else{_Zd(19,_w19,_p19_0,_c18,_t19);_c19=_t19;}p1_w15_s19(_w19,_c19,_s19);}
#endif
}}}}}_0d=0;}}}_5=0;}}}_xX=0;_Z0.b28=_ab1_28;_Z0.b29=_ab1_29;_Z0.b30=_ab1_30;_Z0.b31=_ab1_31;}LN _a4 p1_w15_s11(U _w11,c14_t _c11,_Z5 _s11){_ad U _b12_sw=(_w11&0x00001000u)?1u:0u;U _b12_fast=(g_df_w11_ok&&R41_D10_8X);_Zf _p12_base={0},_p12_alt={0};if(_b12_fast){_W0Z(12,_c11,_p12_base);}for(U _d12=0;_d12<(R41_D10_8X?2u:1u)&&!_Zh&&!_xi;_d12++){U _wi12_base=_d12?(_w11^_0D):_w11;{U _w12=_wi12_base;_Zf _p12;U _bb12=_d12^_b12_sw;if(_b12_fast){if(!_bb12)_p12=_p12_base;else{_W2(12,_p12_base,_p12_alt);_p12=_p12_alt;}}else{_Zc(12,_w12,_c11,_p12);}_Z5 _s12_0,_s12_1;_Ze(12,_p12,_s11,1,1,_s12_0,_s12_1);if(_Z3(_s12_0)|_Z3(_s12_1)){c14_t _c12;if(_b12_fast){if(!_bb12){_W4Z(12,_p12_base,_c11,_t12);_c12=_t12;}else{_W6Z(12,_p12_alt,_c11,_t12);_c12=_t12;}}else{_Zd(12,_w12,_p12,_c11,_t12);_c12=_t12;}for(U _ui12=0;_ui12<2&&!_Zh&&!_xi;_ui12++){_Z5 _s12=_ui12?_s12_1:_s12_0;if(!_Z3(_s12))_a2;_A=(b1)_ui12;{U _bk13=((U)_yx<<4)|((U)_yN<<3)|((U)_yy<<1)|(U)_x4;b1 _u5_13=_C;for(U _vr13=0;_vr13<2&&!_Zh&&!_xi;_vr13++){_yX=(b1)_vr13;_yz=_vr13?_u5_13:(b1)!_u5_13;_o=(u8)(_bk13|(_vr13<<2));set_r14_bits_13_31(_yn((U)_o));{_Zf _p13_0={0},_p13_1={0};for(U _wi13=0;_wi13<2&&!_Zh&&!_xi;_wi13++){U _w13=_wi13?(_w12^_0C):_w12;_Z5 _s13_0,_s13_1;if(!_wi13){_W0(13,_c12,_p13_0);_Ze(13,_p13_0,_s12,1,1,_s13_0,_s13_1);}else{_W2(13,_p13_0,_p13_1);_Ze(13,_p13_1,_s12,1,1,_s13_0,_s13_1);}if(_Z3(_s13_0)|_Z3(_s13_1)){c14_t _c13;if(!_wi13){_W4(13,_p13_0,_c12,_t13);_c13=_t13;}else{_W6(13,_p13_1,_c12,_t13);_c13=_t13;}for(U _ui13=0;_ui13<2&&!_Zh&&!_xi;_ui13++){_Z5 _s13=_ui13?_s13_1:_s13_0;if(!_Z3(_s13))_a2;_z=(b1)_ui13;{_Zf _p14_c0={0},_p14_c1={0};U _p14_sw=(_w13&0x00004000u)?1u:0u;U _p14_both=(g_df_active&&g_df_w11_ok&&(g_df_m11&0x00FFu)&&(g_df_m11&0xFF00u));if(_p14_both){_W0Z(14,_c13,_p14_c0);}if(g_df_active){v710_ni_rt(21);DF_P(g_df_rt_sp++);}for(U _fw10=0u;_fw10<2u&&!_Zh&&!_xi;_fw10++){u16 _sv_m14=g_df_m14;u8 _sv_wi10=g_df_wi10;if(g_df_active){u16 _mm=_fw10?(g_df_m11&0xFF00u):(g_df_m11&0x00FFu);if(!_mm)continue;g_df_m14=_mm;g_df_wi10=(u8)_fw10;if(!_fw10){DF_P(if(g_df_m11&0xFF00u)g_df_sp14[1]++;else g_df_sp14[0]++);}}else if(_fw10)continue;{U _w14=(g_df_active&&_fw10)?(_w13^(_0E&0x00004000u)):_w13;_Zf _p14;U _bb14=_fw10^_p14_sw;if(_p14_both){if(!_bb14)_p14=_p14_c0;else{_W2(14,_p14_c0,_p14_c1);_p14=_p14_c1;}}else{_Zc(14,_w14,_c13,_p14);}_Z5 _s14_0,_s14_1;_Ze(14,_p14,_s13,1,1,_s14_0,_s14_1);for(U _b21=0u;_b21<2u&&!_Zh&&!_xi;_b21++){g_cur_b21=(u8)_b21;U _w14_b=_b21?(_w14^0x00200000u):_w14;b1 _svm1=_yz;_yz=(b1)(_svm1^_b21);U _sv_ce0r=g_ce0r_full_0,_sv_r14=_yn((U)_o&31u);if(_b21){U v76_dd=_yH(((U)_o&31u)|32u)-_L2;_ce0r_base_b21=g_ce0r_full_0;w15_b1_set_ce0r_hi15(g_ce0r_full_0+0x00088000u);w15_b1_set_r14_hi15((g_r14_0+v76_dd)+0x00088000u);}_Z5 _s14=_b21?_s14_1:_s14_0;if(_Z3(_s14)){c14_t _c14;if(_p14_both){if(!_bb14){_W4Z(14,_p14_c0,_c13,_t14);_c14=_t14;}else{_W6Z(14,_p14_c1,_c13,_t14);_c14=_t14;}}else{_Zd(14,_w14_b,_p14,_c13,_t14);_c14=_t14;}{_Zf _p15_0={0},_p15_1={0};for(U _wi15=0;_wi15<2&&!_Zh&&!_xi;_wi15++){U _w15=_wi15?(_w14_b^0x00008000u):_w14_b;_Z5 _s15_0,_s15_1;if(!_wi15){_W0(15,_c14,_p15_0);_Ze(15,_p15_0,_s14,g_cur_b21,(b1)!g_cur_b21,_s15_0,_s15_1);}else{_W2(15,_p15_0,_p15_1);_Ze(15,_p15_1,_s14,g_cur_b21,(b1)!g_cur_b21,_s15_0,_s15_1);}_Z5 _s15=g_cur_b21?_s15_0:_s15_1;if(_Z3(_s15)){c14_t _c15;if(!_wi15){_W4(15,_p15_0,_c14,_t15);_c15=_t15;}else{_W6(15,_p15_1,_c14,_t15);_c15=_t15;}p1_w15_s15(_w15,_c15,_s15);}}}}if(_b21){w15_b1_set_ce0r_hi15(_sv_ce0r);w15_b1_set_r14_hi15(_sv_r14);}_yz=_svm1;}g_cur_b21=0u;}g_df_m14=_sv_m14;g_df_wi10=_sv_wi10;}}}}_z=0;}}}_yX=0;_yz=(b1)!_u5_13;_o=(u8)_bk13;set_r14_bits_13_31(_yn(_bk13));}}}_A=0;}}}
#define MBF_NI __attribute__((noinline))
#define _CZ0(C) do{if(g_c10z_mode){(C).c10=0;(C).c11=0;(C).c12=0;(C).c13=0;}}while(0)
static MBF_NI _a4 ni_pp1(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,b1 wb,_Zf*p){_CZ0(c);s12_pre_p1(ab0,ab1,t11l,t11r,cchL,mchL,cchR,mchR,ce0l,ce0r,cmL,xmL,cmR,xmR,ct0l,ct0r,ar8,al8,er12,el12,r14,c,wb,p);}
static MBF_NI _a4 ni_Q0(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,_Zf*p){_CZ0(c);_Q0(ab0,ab1,t11l,t11r,cchL,mchL,cchR,mchR,ce0l,ce0r,cmL,xmL,cmR,xmR,ct0l,ct0r,ar8,al8,er12,el12,r14,c,p);}
static MBF_NI _a4 ni_Q2(_a7 _Zf*p0,b1 mchL,b1 mchR,b1 xmL,b1 xmR,b1 dba1,b1 dba2,b1 ar8,b1 al8,b1 er12,b1 el12,_Zf*p1){_Q2(p0,mchL,mchR,xmL,xmR,dba1,dba2,ar8,al8,er12,el12,p1);}
static MBF_NI c14_t ni_cp1(b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c,b1 wb){_CZ0(c);Y s12_car_p1(ab0,ab1,t11l,t11r,ce0l,ce0r,ct0l,ct0r,p,c,wb);}
static MBF_NI c14_t ni_Q3(b1 t11l,b1 t11r,b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){_CZ0(c);Y _Q3(t11l,t11r,ce0l,ce0r,ct0l,ct0r,p,c);}
static MBF_NI c14_t ni_Q4(_bo b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){_CZ0(c);Y _Q4(ab0,ab1,t11l,t11r,mchL,mchR,xmL,xmR,ce0l,ce0r,ct0l,ct0r,p,c);}
static MBF_NI _a4 ni_adv(_a7 _Zf*p,_Z5 st,b1 hu0,b1 hu1,_Z5*o0,_Z5*o1,b1 ar8,b1 al8,b1 er12,b1 el12){s12_adv_2s(p,st,hu0,hu1,o0,o1,ar8,al8,er12,el12);}
static MBF_NI _Z5 ni_mrg(_Z5 a,_Z5 b){_Z5 o;_Yf(a,b,o);Y o;}
static MBF_NI _a4 ni_rt(U id){R41_RTICK(id);}
static MBF_NI _a4 ni_rt_pc(U id){R41_RTICK(id);if(!g_c10z_mode){R41_RTICK(19);if(g_in_b12)R41_RTICK(12);}}
#undef _Yc
#undef _Yd
#undef _Ye
#undef _Ze
#undef _Yf
#undef _W0
#undef _W1
#undef _W2
#undef _W3
#undef _W4
#undef _W5
#undef _W6
#undef _W7
#define _Yc(B,W,C,P) do{ni_rt_pc(3);S12_INC(g_s12_pre_all);ni_pp1(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._e,B),_B(_Z2._b,B),_B(_Z2._d,B),_B(_Z2._a,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._k,B),_B(_Z2._g,B),_B(_Z2._j,B),_B(_Z2._f,B),_B(_Z2._N,B),_B(_Z2._M,B),_B(_Z2.AR8,B),_B(_Z2.AL8,B),_B(_Z2.ER12,B),_B(_Z2.EL12,B),_B(_Z2.rhs14,B),C,_B(W,B),&(P));}while(0)
#define _Yd(B,W,P,C,NC) c14_t NC;do{ni_rt_pc(4);S12_INC(g_s12_car_all);NC=ni_cp1(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._N,B),_B(_Z2._M,B),&(P),C,_B(W,B));}while(0)
#define _Ye(B,P,ST,HU0,HU1,O0,O1) do{ni_adv(&(P),ST,HU0,HU1,&(O0),&(O1),_B(_Z2.AR8,B),_B(_Z2.AL8,B),_B(_Z2.ER12,B),_B(_Z2.EL12,B));}while(0)
#define _Ze(B,P,ST,HU0,HU1,O0,O1) do{ni_adv(&(P),ST,HU0,HU1,&(O0),&(O1),_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B);}while(0)
#define _Yf(A,B,OUT) do{(OUT)=ni_mrg((A),(B));}while(0)
#define _W1(B,C,P) do{ni_rt_pc(3);S12_INC(g_s12_pre_all);ni_Q0(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._e,B),_B(_Z2._b,B),_B(_Z2._d,B),_B(_Z2._a,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._k,B),_B(_Z2._g,B),_B(_Z2._j,B),_B(_Z2._f,B),_B(_Z2._N,B),_B(_Z2._M,B),_B(_Z2.AR8,B),_B(_Z2.AL8,B),_B(_Z2.ER12,B),_B(_Z2.EL12,B),_B(_Z2.rhs14,B),C,&(P));}while(0)
#define _W0(B,C,P) do{ni_rt_pc(3);S12_INC(g_s12_pre_all);ni_Q0(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,_Z0.i##B,C,&(P));}while(0)
#define _W3(B,P0,P1) do{ni_rt_pc(3);S12_INC(g_s12_pre_all);ni_Q2(&(P0),_B(_Z2._b,B),_B(_Z2._a,B),_B(_Z2._g,B),_B(_Z2._f,B),_B(_Z2.dba1,B),_B(_Z2.dba2,B),_B(_Z2.AR8,B),_B(_Z2.AL8,B),_B(_Z2.ER12,B),_B(_Z2.EL12,B),&(P1));}while(0)
#define _W2(B,P0,P1) do{ni_rt_pc(3);S12_INC(g_s12_pre_all);ni_Q2(&(P0),_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.v##B,_Z0.w##B,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,&(P1));}while(0)
#define _W5(B,P,C,NC) c14_t NC;do{ni_rt_pc(4);S12_INC(g_s12_car_all);NC=ni_Q3(_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._N,B),_B(_Z2._M,B),&(P),C);}while(0)
#define _W4(B,P,C,NC) c14_t NC;do{ni_rt_pc(4);S12_INC(g_s12_car_all);NC=ni_Q3(_Z0.c##B,_Z0.d##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);}while(0)
#define _W7(B,P,C,NC) c14_t NC;do{ni_rt_pc(4);S12_INC(g_s12_car_all);NC=ni_Q4(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._b,B),_B(_Z2._a,B),_B(_Z2._g,B),_B(_Z2._f,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._N,B),_B(_Z2._M,B),&(P),C);}while(0)
#define _W6(B,P,C,NC) c14_t NC;do{ni_rt_pc(4);S12_INC(g_s12_car_all);NC=ni_Q4(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);}while(0)
_a1 U g_rp_w0,g_rp_tk,g_rp_tc;_a1 c14_t g_rp_c0;_a1 _Z5 g_rp_s0;_a1 u64 g_rp_tm;
_a1 u8 g_rp_v2,g_rp_v4,g_rp_v5,g_rp_v6,g_rp_w6,g_rp_w8,g_rp_v9,g_rp_wa,g_rp_ua;
_a1 MBF_NI U mbf_c14(c14_t c){Y(U)c.c0|((U)c.c1<<1)|((U)c.c2<<2)|((U)c.c3<<3)|((U)c.c4<<4)|((U)c.c5<<5)|((U)c.c6<<6)|((U)c.c7<<7)|((U)c.c8<<8)|((U)c.c9<<9)|((U)c.c10<<10)|((U)c.c11<<11)|((U)c.c12<<12)|((U)c.c13<<13);}
_a1 MBF_NI U mbf_key14(c14_t c,_Z5 st){Y st.k1?(mbf_c14(c)|((U)_yA(st.pa)<<14)):0xFFFFFFFFu;}
_a1 MBF_NI U mbf_ins(mbf_e_t*t,U*n,U cap,U rid,c14_t c,_Z5 st,U w,u8 wi,u8 mrg){ni_rt(rid);U k=mbf_key14(c,st);if(k!=0xFFFFFFFFu){for(U q=0;q<*n;q++)if(t[q].key==k){t[q].mrg=1;Y 1u;}}if(*n<cap){mbf_e_t*e=&t[(*n)++];e->key=k;e->c=c;e->st=st;e->w=w;e->wi=wi;e->mrg=mrg;Y 1u;}Y 0u;}
_a1 MBF_NI _a4 mbf_go_s11(U w,c14_t c,_Z5 s,u8 ui,u8 cz,u8 wi,u8 mrg,U key){_P=(b1)ui;g_rp_ua=ui;g_c10z_mode=cz;g_in_b12=1;g_rp_cur_wi=wi;g_rp_cur_mrg=mrg;g_rp_tk=key;g_rp_tc=mbf_c14(c);g_rp_tm=_1k(s);g_rp_ready=0;p1_w15_s11(w,c,s);g_in_b12=0;g_c10z_mode=0;}
_a1 MBF_NI u64 mbf_b9_11(U _w8,c14_t _c8,_Z5 _s8,u8 wi8,u8 m8,U _wi10,mbf_e_t b11[2][8],U n11[2],int rm,U tk){
u64 lo=0ULL;_Zf _p9_0={0},_p9_1={0};_W0(9,_c8,_p9_0);
for(U _wi9=0;_wi9<2&&(rm||!_Zh);_wi9++){
U _w9=_wi9?(_w8^512u):_w8;_Z5 _s9_0,_s9_1;
if(!_wi9){_Ze(9,_p9_0,_s8,0,1,_s9_0,_s9_1);}else{_W2(9,_p9_0,_p9_1);_Ze(9,_p9_1,_s8,0,1,_s9_0,_s9_1);}
_Z5 _s9=_s9_1;if(!_Z3(_s9)){continue;}
c14_t _c9;if(!_wi9){_W4(9,_p9_0,_c8,_t9);_c9=_t9;}else{_W6(9,_p9_1,_c8,_t9);_c9=_t9;}
U _w10=_wi10?(_w9^_0E):_w9;_Zf _p10;_W0(10,_c9,_p10);
if(_wi10){_Zf _p10t;_W2(10,_p10,_p10t);_p10=_p10t;}
_Z5 _s10_0,_s10_1;_Ze(10,_p10,_s9,1,1,_s10_0,_s10_1);
if(!(_Z3(_s10_0)|_Z3(_s10_1))){continue;}
c14_t _c10;if(!_wi10){_W4(10,_p10,_c9,_t10);_c10=_t10;}else{_W6(10,_p10,_c9,_t10);_c10=_t10;}
U u0=rm?g_rp_ua:0u,u1=rm?(g_rp_ua+1u):2u;
for(U _ui10=u0;_ui10<u1&&(rm||!_Zh);_ui10++){
_Z5 _s10=_ui10?_s10_1:_s10_0;if(!_Z3(_s10)){continue;}
_Zf _p11_0={0},_p11_1={0};_W0(11,_c10,_p11_0);
for(U _wi11=0;_wi11<2&&(rm||!_Zh);_wi11++){
U _w11=_wi11?(_w10^2048u):_w10;_Z5 _s11_0,_s11_1;
if(!_wi11){_Ze(11,_p11_0,_s10,1,0,_s11_0,_s11_1);}else{_W2(11,_p11_0,_p11_1);_Ze(11,_p11_1,_s10,1,0,_s11_0,_s11_1);}
_Z5 _s11=_s11_0;if(!_Z3(_s11)){continue;}
c14_t _c11;if(!_wi11){_W4(11,_p11_0,_c10,_t11);_c11=_t11;}else{_W6(11,_p11_1,_c10,_t11);_c11=_t11;}
u8 wi11=(u8)(wi8|(_wi9<<4)|(_wi11<<5));
if(rm){U rk=mbf_key14(_c11,_s11);if(tk!=0xFFFFFFFFu){if(rk==tk){lo|=1ULL<<wi11;}}else if(!_s11.k1&&mbf_c14(_c11)==g_rp_tc&&_1k(_s11)==g_rp_tm){lo|=1ULL<<wi11;}continue;}
if(_c11.c10|_c11.c11|_c11.c12|_c11.c13){mbf_go_s11(_w11,_c11,_s11,(u8)_ui10,0u,wi11,m8,mbf_key14(_c11,_s11));continue;}
if(!mbf_ins(b11[_ui10],&n11[_ui10],8u,15u,_c11,_s11,_w11,wi11,m8)){mbf_go_s11(_w11,_c11,_s11,(u8)_ui10,1u,wi11,m8,mbf_key14(_c11,_s11));}
}}}Y lo;}
static c14_t g_df_c0[2]; static _Z5 g_df_s0[2]; static u8 g_df_ok0[2];
AI U df_key17(c14_t c, _Z5 s, U ui10){
U c10 = ((U)c.c0)|((U)c.c1<<1)|((U)c.c2<<2)|((U)c.c3<<3)|((U)c.c4<<4)|
((U)c.c5<<5)|((U)c.c6<<6)|((U)c.c7<<7)|((U)c.c8<<8)|((U)c.c9<<9);
U p6 = ((U)s.pa.q1)|((U)s.pa.q0<<1)|((U)s.pa.ca1<<2)|((U)s.pa.ca2<<3)|((U)s.pa.ce1<<4)|((U)s.pa.ce2<<5);
Y c10 | (p6<<10) | (ui10<<16);
}
_a1 MBF_NI u64 mbf_run_tile_rep(U _w0,c14_t _c0,_Z5 _s0,U tk){
u64 lo=0ULL;
_yx=(b1)g_rp_v2; set_r14_o_2_5(_yn((U)g_rp_v2<<4));
_yy=(b1)g_rp_v4; _C=(b1)g_rp_v5;
mbf_e_t b5[8]; U n5=0;
for(U _wi1=0;_wi1<2;_wi1++){
U _w1=_wi1?(_w0^2u):_w0;_Zf _p1_0={0},_p1_1={0};_Z5 _s1_0,_s1_1,_s1;
_W1(1,_c0,_p1_0);_Ye(1,_p1_0,_s0,1,1,_s1_0,_s1_1);
if(_wi1){_W3(1,_p1_0,_p1_1);_Ye(1,_p1_1,_s0,1,1,_s1_0,_s1_1);}
_Yf(_s1_0,_s1_1,_s1);if(!_Z3(_s1))continue;
c14_t _c1;if(!_wi1){_W5(1,_p1_0,_c0,_t1);_c1=_t1;}else{_W7(1,_p1_1,_c0,_t1);_c1=_t1;}
_Zf _p2;_Yc(2,_w1,_c1,_p2);_Z5 _s2_0,_s2_1,_s2;_Ye(2,_p2,_s1,1,1,_s2_0,_s2_1);_Yf(_s2_0,_s2_1,_s2);
if(!_Z3(_s2))continue;
_Yd(2,_w1,_p2,_c1,_c2);
_Zf _p3_0={0},_p3_1={0};_W1(3,_c2,_p3_0);
for(U _wi3=0;_wi3<2;_wi3++){
U _w3=_wi3?(_w1^8u):_w1;_Z5 _s3_0,_s3_1,_s3;
if(!_wi3){_Ye(3,_p3_0,_s2,1,1,_s3_0,_s3_1);}else{_W3(3,_p3_0,_p3_1);_Ye(3,_p3_1,_s2,1,1,_s3_0,_s3_1);}
_Yf(_s3_0,_s3_1,_s3);if(!_Z3(_s3))continue;
c14_t _c3;if(!_wi3){_W5(3,_p3_0,_c2,_t3);_c3=_t3;}else{_W7(3,_p3_1,_c2,_t3);_c3=_t3;}
_Zf _p4;_Yc(4,_w3,_c3,_p4);_Z5 _s4_0,_s4_1,_s4;_Ye(4,_p4,_s3,(b1)!_yy,_yy,_s4_0,_s4_1);
_s4=_yy?_s4_1:_s4_0;if(!_Z3(_s4))continue;
_Yd(4,_w3,_p4,_c3,_c4);
_Zf _p5_0={0},_p5_1={0};_W1(5,_c4,_p5_0);
for(U _wi5=0;_wi5<2;_wi5++){
U _w5=_wi5?(_w3^32u):_w3;_Z5 _s5_0,_s5_1,_s5;
if(!_wi5){_Ye(5,_p5_0,_s4,(b1)!_C,_C,_s5_0,_s5_1);}else{_W3(5,_p5_0,_p5_1);_Ye(5,_p5_1,_s4,(b1)!_C,_C,_s5_0,_s5_1);}
_s5=_C?_s5_1:_s5_0;if(!_Z3(_s5))continue;
c14_t _c5;if(!_wi5){_W5(5,_p5_0,_c4,_t5);_c5=_t5;}else{_W7(5,_p5_1,_c4,_t5);_c5=_t5;}
if(n5<8){mbf_e_t*e=&b5[n5++];e->c=_c5;e->st=_s5;e->w=_w5;e->wi=(u8)(_wi1|(_wi3<<1)|(_wi5<<2));e->mrg=0;}
}
}
}
if(!n5)Y 0ULL;
_x4=(b1)g_rp_v6; _2l(_yn(((U)g_rp_v2<<4)|g_rp_v6));
mbf_e_t b8[8],b8o[8];U n8=0,n8o=0;
for(U i5=0;i5<n5;i5++){
U _w5=b5[i5].w;c14_t _c5=b5[i5].c;_Z5 _s5=b5[i5].st;u8 wi5=b5[i5].wi;
U _w6=g_rp_w6?(_w5^_0N):_w5;_Zf _p6;_W0(6,_c5,_p6);
if(g_rp_w6){_Zf _p6t;_W2(6,_p6,_p6t);_p6=_p6t;}
_Z5 _s6_0,_s6_1,_s6;_Ze(6,_p6,_s5,1,1,_s6_0,_s6_1);_Yf(_s6_0,_s6_1,_s6);if(!_Z3(_s6))continue;
c14_t _c6;if(!g_rp_w6){_W4(6,_p6,_c5,_t6);_c6=_t6;}else{_W6(6,_p6,_c5,_t6);_c6=_t6;}
_Zf _p7_0={0},_p7_1={0};_W0(7,_c6,_p7_0);
for(U _wi7=0;_wi7<2;_wi7++){
U _w7=_wi7?(_w6^128u):_w6;_Z5 _s7_0,_s7_1;
if(!_wi7){_Ze(7,_p7_0,_s6,0,1,_s7_0,_s7_1);}else{_W2(7,_p7_0,_p7_1);_Ze(7,_p7_1,_s6,0,1,_s7_0,_s7_1);}
_Z5 _s7=_s7_1;if(!_Z3(_s7))continue;
c14_t _c7;if(!_wi7){_W4(7,_p7_0,_c6,_t7);_c7=_t7;}else{_W6(7,_p7_1,_c6,_t7);_c7=_t7;}
U _w8=g_rp_w8?(_w7^_0M):_w7;_Zf _p8;_W0(8,_c7,_p8);
if(g_rp_w8){_Zf _p8t;_W2(8,_p8,_p8t);_p8=_p8t;}
_Z5 _s8_0,_s8_1;_Ze(8,_p8,_s7,1,0,_s8_0,_s8_1);_Z5 _s8=_s8_0;if(!_Z3(_s8))continue;
c14_t _c8;if(!g_rp_w8){_W4(8,_p8,_c7,_t8);_c8=_t8;}else{_W6(8,_p8,_c7,_t8);_c8=_t8;}
u8 wi8=(u8)(wi5|(_wi7<<3));
if(n8<8){mbf_e_t*e=&b8[n8++];e->c=_c8;e->st=_s8;e->w=_w8;e->wi=wi8;e->mrg=0;}
else if(n8o<8){mbf_e_t*e=&b8o[n8o++];e->c=_c8;e->st=_s8;e->w=_w8;e->wi=wi8;e->mrg=0;}
}
}
if(!n8)Y 0ULL;
_yN=(b1)g_rp_v9; set_r14_bits_9_31(_yn(((U)g_rp_v2<<4)|((U)g_rp_v9<<3)|g_rp_v6));
mbf_e_t b11[2][8];U n11[2]={0,0};
for(U i8=0;i8<n8;i8++) lo|=mbf_b9_11(b8[i8].w,b8[i8].c,b8[i8].st,b8[i8].wi,0,g_rp_wa,b11,n11,1,tk);
for(U i8=0;i8<n8o;i8++) lo|=mbf_b9_11(b8o[i8].w,b8o[i8].c,b8o[i8].st,b8o[i8].wi,0,g_rp_wa,b11,n11,1,tk);
Y lo;
}
static MBF_NI void w15_b1_rev_copy(unsigned char*d,const unsigned char*s,U n){for(U i=0u;i<n;i++)d[i]=s[n-1u-i];}
_a1 MBF_NI u64 mbfs11_recover_lo(_a4){
ni_rt(16);
u8 sv_cz=g_c10z_mode, sv_dfa=g_df_active, sv_b12=g_in_b12; g_c10z_mode=0; g_df_active=0; g_in_b12=0;
b1 sv_yx=_yx,sv_yy=_yy,sv_C=_C,sv_x4=_x4,sv_yN=_yN,sv_P=_P,sv_yX=_yX,sv_yz=_yz,sv_A=_A,sv_z=_z,sv_5=_5;
b1 sv_0d=_0d,sv_0f=_0f,sv_0e=_0e,sv_R=_R,sv_Q=_Q,sv_b21=g_cur_b21;
unsigned char sv_Z0_b[sizeof(w15_b1_t)];w15_b1_rev_copy(sv_Z0_b,(const unsigned char*)&_Z0,(U)sizeof(w15_b1_t));U sv_rhs14=_Z2.rhs14;u8 sv_o=_o,sv_xX=_xX;
#if S12_PROF
u64 _p0=g_s12_pre_all, _c0=g_s12_car_all;
#endif
u64 lo=mbf_run_tile_rep(g_rp_w0,g_rp_c0,g_rp_s0,g_rp_tk);
#if S12_PROF
g_df_rp_pre += (g_s12_pre_all - _p0); g_df_rp_car += (g_s12_car_all - _c0);
#endif
_yx=sv_yx;_yy=sv_yy;_C=sv_C;_x4=sv_x4;_yN=sv_yN;_P=sv_P;_yX=sv_yX;_yz=sv_yz;_A=sv_A;_z=sv_z;_5=sv_5;
_0d=sv_0d;_0f=sv_0f;_0e=sv_0e;_R=sv_R;_Q=sv_Q;g_cur_b21=sv_b21;_o=sv_o;_xX=sv_xX;
w15_b1_rev_copy((unsigned char*)&_Z0,sv_Z0_b,(U)sizeof(w15_b1_t));_Z2.rhs14=sv_rhs14;g_c10z_mode=sv_cz;g_df_active=sv_dfa;g_in_b12=sv_b12;
Y lo;
}
_a1 u64 df_recover_lo(void){
g_rp_w0=g_df_w0[g_df_wi0]; g_rp_c0=g_df_c0[g_df_wi0]; g_rp_s0=g_df_s0[g_df_wi0];
g_rp_w6=g_df_wi6; g_rp_w8=g_df_wi8; g_rp_wa=g_df_wi10;
Y mbfs11_recover_lo();
}
static U mbf45_ins(mbf45_t *t,U *n,U cap,c14_t c,_Z5 st,U w,u8 m45,u8 mrg45,const u8 wi4[4],U ring_id){R41_RTICK(ring_id);if(_xi||_Zh){_Zh=1;return 0u;}
U k=mbf_key14(c,st);
if(k!=0xFFFFFFFFu){
for(U q=0;q<*n;q++) if(t[q].key==k){
u8 same=(u8)(t[q].m45&m45), diff=(u8)(m45&(u8)~t[q].m45);
t[q].mrg45|=(u8)(same|mrg45); t[q].m45|=m45;
for(int v=0;v<4;v++) if((diff>>v)&1u) t[q].wi[v]=wi4[v];
return 1u;
}
}
if(*n<cap){
mbf45_t *e=&t[(*n)++]; e->key=k;e->c=c;e->st=st;e->w=w;e->m45=m45;e->mrg45=mrg45;
for(int v=0;v<4;v++) e->wi[v]=wi4[v];
return 1u;
}
return 0u;
}
static U df45_ins(df45_t *tbl,U *cnt,U cap,U k,c14_t c,_Z5 st,u8 g4,u8 m45,u8 mrg45,const u8 wi4[4],u8 wi9_11){if(_xi){_Zh=1;return 0u;}
for(U q=0;q<*cnt;q++) if(tbl[q].key==k){
for(int v=0;v<4;v++) if((m45>>v)&1u){
u64 b=1ULL<<(v*16+g4);
if(tbl[q].gm64&b) tbl[q].dup64|=b;
else{tbl[q].gm64|=b;tbl[q].wi[v][g4]=(u8)(wi4[v]|wi9_11);if((mrg45>>v)&1u)tbl[q].dup64|=b;}
}
return 1u;
}
if(*cnt<cap){
df45_t *e=&tbl[(*cnt)++]; e->key=k;e->c=c;e->st=st;e->gm64=0ULL;e->dup64=0ULL;
for(int v=0;v<4;v++) if((m45>>v)&1u){
u64 b=1ULL<<(v*16+g4); e->gm64|=b; e->wi[v][g4]=(u8)(wi4[v]|wi9_11);
if((mrg45>>v)&1u) e->dup64|=b;
}
return 1u;
}
return 0u;
}
static void df45_exec_one(const df45_t *e,U w_hi_base){if(_xi||_Zh){_Zh=1;return;}
_P=(b1)((e->key>>16)&1u);g_rp_ua=(u8)_P;
g_c10z_mode=1u;g_in_b12=1u;g_df_active=1u;
g_rp_tk=mbf_key14(e->c,e->st);g_rp_tc=mbf_c14(e->c);g_rp_tm=_1k(e->st);
U _b12_sw=(w_hi_base&0x00001000u)?1u:0u;
U _b12_fast=(g_df_w11_ok&&R41_D10_8X);
_Zf _p12_base={0},_p12_alt={0};
_Z5 _b4_s12_00={0},_b4_s12_01={0},_b4_s12_10={0},_b4_s12_11={0};c14_t _b4_c12a={0},_b4_c12b={0};U _b4_u12=0u;
if(_b12_fast){_B4_K12(12,e->c,e->st,_b4_s12_00,_b4_s12_01,_b4_s12_10,_b4_s12_11,_b4_c12a,_b4_c12b);_b4_u12=1u;}
for(U _d12=0;_d12<(R41_D10_8X?2u:1u)&&!_Zh&&!_xi;_d12++){
U _w12=_d12?(w_hi_base^_0D):w_hi_base;
_Zf _p12;U _bb12=_d12^_b12_sw;
_Z5 _s12_0,_s12_1;
if(_b4_u12){_s12_0=_bb12?_b4_s12_10:_b4_s12_00;_s12_1=_bb12?_b4_s12_11:_b4_s12_01;}
else{if(_b12_fast){if(!_bb12)_p12=_p12_base;else{_W2(12,_p12_base,_p12_alt);_p12=_p12_alt;}}else{_Zc(12,_w12,e->c,_p12);}_Ze(12,_p12,e->st,1,1,_s12_0,_s12_1);}
if(_Z3(_s12_0)|_Z3(_s12_1)){
c14_t _c12;
if(_b4_u12){_c12=_bb12?_b4_c12b:_b4_c12a;}else if(_b12_fast){if(!_bb12){_W4Z(12,_p12_base,e->c,_t12);_c12=_t12;}else{_W6Z(12,_p12_alt,e->c,_t12);_c12=_t12;}}
else{_Zd(12,_w12,_p12,e->c,_t12);_c12=_t12;}
for(U _ui12=0;_ui12<2&&!_Zh&&!_xi;_ui12++){
_Z5 _s12=_ui12?_s12_1:_s12_0;if(!_Z3(_s12))continue;_A=(b1)_ui12;
for(U v45=0;v45<4u&&!_Zh&&!_xi;v45++){
u16 gm=(u16)((e->gm64>>(v45*16u))&0xFFFFu);if(!gm)continue;
_yy=(b1)(v45&1u);_C=(b1)((v45>>1)&1u);g_rp_v4=(u8)_yy;g_rp_v5=(u8)_C;
g_df_m11=gm;g_df_cur_dup=(u16)((e->dup64>>(v45*16u))&0xFFFFu);g_df_cur_wi16=e->wi[v45];
g_rp_ready=0u;g_rp_last_g4=0u;
U _bk13=((U)_yx<<4)|((U)_yN<<3)|((U)_yy<<1)|(U)_x4;b1 _u5_13=_C;
for(U _vr13=0;_vr13<2&&!_Zh&&!_xi;_vr13++){
_yX=(b1)_vr13;_yz=_vr13?_u5_13:(b1)!_u5_13;_o=(u8)(_bk13|(_vr13<<2));
U _r14_bk13=_yn(_bk13);U _r14_b0=_vr13?_yn((U)_o):_r14_bk13;U _r14_b1=r41_add_0x88000_top2(_r14_b0,(alg_dw13_k((U)_o&31u)>>30u)&1u);_g_r14_k_cur=_r14_b0;set_r14_bits_13_31(_r14_b0);
_Z5 _s13_00={0},_s13_01={0},_s13_10={0},_s13_11={0};c14_t _c13a={0},_c13b={0};
_B4_K12(13,_c12,_s12,_s13_00,_s13_01,_s13_10,_s13_11,_c13a,_c13b);
for(U _wi13=0;_wi13<2&&!_Zh&&!_xi;_wi13++){
U _w13=_wi13?(_w12^_0C):_w12;_Z5 _s13_0,_s13_1;c14_t _c13;
_s13_0=_wi13?_s13_10:_s13_00;_s13_1=_wi13?_s13_11:_s13_01;_c13=_wi13?_c13b:_c13a;if(_Z3(_s13_0)|_Z3(_s13_1)){
for(U _ui13=0;_ui13<2&&!_Zh&&!_xi;_ui13++){
_Z5 _s13=_ui13?_s13_1:_s13_0;if(!_Z3(_s13))continue;_z=(b1)_ui13;
_Zf _p14_c0={0},_p14_c1={0};U _p14_sw=(_w13&0x00004000u)?1u:0u;
U _p14_both=(g_df_w11_ok&&(g_df_m11&0x00FFu)&&(g_df_m11&0xFF00u));
_Z5 _b4_s14_00={0},_b4_s14_01={0},_b4_s14_10={0},_b4_s14_11={0};c14_t _b4_c14a={0},_b4_c14b={0};
if(_p14_both){_B4_K12(14,_c13,_s13,_b4_s14_00,_b4_s14_01,_b4_s14_10,_b4_s14_11,_b4_c14a,_b4_c14b);}
if(g_df_active){v710_ni_rt(21);}
for(U _fw10=0u;_fw10<2u&&!_Zh&&!_xi;_fw10++){
u16 _sv_m14=g_df_m14;u8 _sv_wi10=g_df_wi10;
u16 _mm=_fw10?(g_df_m11&0xFF00u):(g_df_m11&0x00FFu);if(!_mm)continue;
g_df_m14=_mm;g_df_wi10=(u8)_fw10;
U _w14=_fw10?(_w13^(_0E&0x00004000u)):_w13;U _bb14=_fw10^_p14_sw;_Z5 _s14_0,_s14_1;c14_t _b4_c14_sel={0};U _b4_u14=0u;
if(_p14_both){_s14_0=_bb14?_b4_s14_10:_b4_s14_00;_s14_1=_bb14?_b4_s14_11:_b4_s14_01;_b4_c14_sel=_bb14?_b4_c14b:_b4_c14a;_b4_u14=1u;}
_Zf _p14={0};if(!_b4_u14){if(_p14_both){if(!_bb14)_p14=_p14_c0;else{_W2(14,_p14_c0,_p14_c1);_p14=_p14_c1;}}else{_Zc(14,_w14,_c13,_p14);}_Ze(14,_p14,_s13,1,1,_s14_0,_s14_1);}
for(U _b21=0u;_b21<2u&&!_Zh&&!_xi;_b21++){
g_cur_b21=(u8)_b21;U _w14_b=_b21?(_w14^0x00200000u):_w14;
b1 _svm1=_yz;_yz=(b1)(_svm1^_b21);_Z5 _s14=_b21?_s14_1:_s14_0;
if(_Z3(_s14)){
if(_b21){_ce0r_base_b21=g_ce0r_full_0;_g_r14_k_cur=_r14_b1;w15_b1_set_ce0r_hi15(g_ce0r_b21_full);w15_b1_set_r14_hi15(_r14_b1);}
c14_t _c14;if(_b4_u14){_c14=_b4_c14_sel;}else if(_p14_both){if(!_bb14){_W4Z(14,_p14_c0,_c13,_t14);_c14=_t14;}else{_W6Z(14,_p14_c1,_c13,_t14);_c14=_t14;}}
else{_Zd(14,_w14_b,_p14,_c13,_t14);_c14=_t14;}
_Z5 _s15a,_s15b;c14_t _c15a,_c15b;_B4_K11(15,_c14,_s14,(b1)!g_cur_b21,_s15a,_s15b,_c15a,_c15b);
if(_Z3(_s15a))p1_w15_s15(_w14_b,_c15a,_s15a);
if(!_Zh&&!_xi&&_Z3(_s15b))p1_w15_s15(_w14_b^0x00008000u,_c15b,_s15b);
}
if(_b21&&_Z3(_s14)){_g_r14_k_cur=_r14_b0;w15_b1_set_ce0r_hi15(g_ce0r_full_0);w15_b1_set_r14_hi15(_r14_b0);}_yz=_svm1;
}
g_cur_b21=0u;g_df_m14=_sv_m14;g_df_wi10=_sv_wi10;
}
_z=0;
}
}
}
_yX=0;_yz=(b1)!_u5_13;_o=(u8)_bk13;_g_r14_k_cur=_yn(_bk13);set_r14_bits_13_31(_g_r14_k_cur);
}
}
_A=0;
}
}
}
g_in_b12=0u;g_c10z_mode=0u;g_df_active=0u;
}
static void df45_b9_11(const mbf45_t *e8,u8 g3,df45_t dfb[32][4],U dfn[32]){if(_xi||_Zh){_Zh=1;return;}
U _w8=e8->w;c14_t _c8=e8->c;_Z5 _s8=e8->st;
_Zf _p9_0={0},_p9_1={0};_W0(9,_c8,_p9_0);
for(U _wi9=0;_wi9<2&&!_Zh&&!_xi;_wi9++){
U _w9=_wi9?(_w8^512u):_w8;_Z5 _s9_0,_s9_1;
if(!_wi9){_Ze(9,_p9_0,_s8,0,1,_s9_0,_s9_1);}else{_W2(9,_p9_0,_p9_1);_Ze(9,_p9_1,_s8,0,1,_s9_0,_s9_1);}
_Z5 _s9=_s9_1;if(!_Z3(_s9))continue;
c14_t _c9;if(!_wi9){_W4(9,_p9_0,_c8,_t9);_c9=_t9;}else{_W6(9,_p9_1,_c8,_t9);_c9=_t9;}
_Zf _p10_0={0},_p10_1={0};_W0(10,_c9,_p10_0);U _sw10=(_w9&0x00000400u)?1u:0u;
for(U _wi10=0;_wi10<2&&!_Zh&&!_xi;_wi10++){
U _b10=_wi10^_sw10;g_df_wi10=(u8)_wi10;u8 g4=(u8)(g3|(_wi10<<3));
U _w10=_wi10?(_w9^_0E):_w9;_Z5 _s10_0,_s10_1;
if(!g_df_w11_ok){_Zf _p10x;_W0(10,_c9,_p10x);if(_wi10){_Zf _p10t;_W2(10,_p10x,_p10t);_p10x=_p10t;}_Ze(10,_p10x,_s9,1,1,_s10_0,_s10_1);}
else if(!_b10){_Ze(10,_p10_0,_s9,1,1,_s10_0,_s10_1);}
else{_W2(10,_p10_0,_p10_1);_Ze(10,_p10_1,_s9,1,1,_s10_0,_s10_1);}
if(!(_Z3(_s10_0)|_Z3(_s10_1)))continue;
c14_t _c10;
if(!g_df_w11_ok){_Zf _p10x;_W0(10,_c9,_p10x);if(_wi10){_Zf _p10t;_W2(10,_p10x,_p10t);_W6(10,_p10t,_c9,_t10);_c10=_t10;}else{_W4(10,_p10x,_c9,_t10);_c10=_t10;}}
else if(!_b10){_W4(10,_p10_0,_c9,_t10);_c10=_t10;}
else{_W6(10,_p10_1,_c9,_t10);_c10=_t10;}
for(U _ui10=0;_ui10<2&&!_Zh&&!_xi;_ui10++){
_Z5 _s10=_ui10?_s10_1:_s10_0;if(!_Z3(_s10))continue;
_Zf _p11_0={0},_p11_1={0};_W0(11,_c10,_p11_0);
for(U _wi11=0;_wi11<2&&!_Zh&&!_xi;_wi11++){
U _w11=_wi11?(_w10^2048u):_w10;_Z5 _s11_0,_s11_1;
if(!_wi11){_Ze(11,_p11_0,_s10,1,0,_s11_0,_s11_1);}else{_W2(11,_p11_0,_p11_1);_Ze(11,_p11_1,_s10,1,0,_s11_0,_s11_1);}
_Z5 _s11=_s11_0;if(!_Z3(_s11))continue;
c14_t _c11;if(!_wi11){_W4(11,_p11_0,_c10,_t11);_c11=_t11;}else{_W6(11,_p11_1,_c10,_t11);_c11=_t11;}
u8 wi9_11=(u8)((_wi9<<4)|(_wi11<<5));ni_rt(15);
if(!g_df_w11_ok||(_c11.c10|_c11.c11|_c11.c12|_c11.c13)||!_s11.k1||_s11.k2||_s11.km){
for(int v=0;v<4;v++) if((e8->m45>>v)&1u){
u8 s_w0=g_df_wi0,s_w6=g_df_wi6,s_w8=g_df_wi8,s_wa=g_df_wi10,s_o=_o;b1 s_yy=_yy,s_C=_C,s_x4=_x4,s_yN=_yN,s_P=_P;U s_r14=_yn((U)_o);
_yy=(b1)(v&1);_C=(b1)((v>>1)&1);g_rp_v4=(u8)_yy;g_rp_v5=(u8)_C;
g_rp_w0=g_df_w0[g_df_wi0];g_rp_c0=g_df_c0[g_df_wi0];g_rp_s0=g_df_s0[g_df_wi0];
g_rp_w6=g_df_wi6;g_rp_w8=g_df_wi8;g_rp_wa=(u8)_wi10;g_df_active=0u;
mbf_go_s11(_w11,_c11,_s11,(u8)_ui10,0u,(u8)(e8->wi[v]|wi9_11),(u8)((e8->mrg45>>v)&1u),mbf_key14(_c11,_s11));
g_df_wi0=s_w0;g_df_wi6=s_w6;g_df_wi8=s_w8;g_df_wi10=s_wa;_yy=s_yy;_C=s_C;_x4=s_x4;_yN=s_yN;_P=s_P;_o=s_o;set_r14_bits_13_31(s_r14);g_rp_v4=(u8)_yy;g_rp_v5=(u8)_C;g_rp_v6=(u8)_x4;g_rp_v9=(u8)_yN;
}
continue;
}
U k=df_key17(_c11,_s11,_ui10);U bi=(k^(k>>5)^(k>>10))&31u;
if(!df45_ins(dfb[bi],&dfn[bi],4u,k,_c11,_s11,g4,e8->m45,e8->mrg45,e8->wi,wi9_11)){
for(int v=0;v<4;v++) if((e8->m45>>v)&1u){
u8 s_w0=g_df_wi0,s_w6=g_df_wi6,s_w8=g_df_wi8,s_wa=g_df_wi10,s_o=_o;b1 s_yy=_yy,s_C=_C,s_x4=_x4,s_yN=_yN,s_P=_P;U s_r14=_yn((U)_o);
_yy=(b1)(v&1);_C=(b1)((v>>1)&1);g_rp_v4=(u8)_yy;g_rp_v5=(u8)_C;
g_rp_w0=g_df_w0[g_df_wi0];g_rp_c0=g_df_c0[g_df_wi0];g_rp_s0=g_df_s0[g_df_wi0];
g_rp_w6=g_df_wi6;g_rp_w8=g_df_wi8;g_rp_wa=(u8)_wi10;g_df_active=0u;
mbf_go_s11(_w11,_c11,_s11,(u8)_ui10,1u,(u8)(e8->wi[v]|wi9_11),(u8)((e8->mrg45>>v)&1u),mbf_key14(_c11,_s11));
g_df_wi0=s_w0;g_df_wi6=s_w6;g_df_wi8=s_w8;g_df_wi10=s_wa;_yy=s_yy;_C=s_C;_x4=s_x4;_yN=s_yN;_P=s_P;_o=s_o;set_r14_bits_13_31(s_r14);g_rp_v4=(u8)_yy;g_rp_v5=(u8)_C;g_rp_v6=(u8)_x4;g_rp_v9=(u8)_yN;
}
}
}
}
}
}
}
LN _a4 p1_w15_flat(_a4){
_yx=0;_yy=0;_C=0;_x4=0;_yN=0;_yX=0;_R=0;_yz=0;_Q=0;_o=0;_yS=0;_P=0;_A=0;_z=0;_5=0;_0d=0;_0f=0;_0e=0;
g_ce0r_hi_base=_1W();_1C();g_ce0r_b21_full=g_ce0r_full_0+0x00088000u;_g_r14_k_cur=g_r14_0;
_a7 U _w_base=R41_F15_W0; _a7 U _vec0=_0x;
g_df_w11_ok = (u8)(
((_0x & 0xFFDFF000u) == 0u) &&
((_0N & 0xFF7EE000u) == 0u) && (((_0N ^ (_0D ^ 0x04000000u)) & 0x00011000u) == 0u) &&
((_0M & 0xDFEFF000u) == 0u) && ((_0M & 0x20000000u) != 0u) &&
((_0x & 0x00200000u) != 0u) && ((_0N & 0x00800000u) != 0u) &&
((_0D & 0x00001000u) != 0u) && ((_0D & 0x00000FFFu) == 0u) &&
((_0E & 0x7FF7B3FFu) == 0u) && ((_0E & 0x00000400u) != 0u) &&
((_0E & 0x00004000u) != 0u) && ((_2h[1] & 0x001FFFFFu) == 0u)
);
b1 ab0=(b1)(_Z2._i&1),ab1=(b1)(_Z2._h&1),t11l=(b1)(_Z2._xv&1),t11r=(b1)(_Z2._xw&1);
b1 cchL=(b1)(_Z2._e&1),mchL=(b1)(_Z2._b&1),cchR=(b1)(_Z2._d&1),mchR=(b1)(_Z2._a&1);
b1 ce0l=(b1)(_Z2._O&1),ce0r=(b1)(_Z2._I&1),cmL=(b1)(_Z2._k&1),xmL=(b1)(_Z2._g&1);
b1 cmR=(b1)(_Z2._j&1),xmR=(b1)(_Z2._f&1),ct0l=(b1)(_Z2._N&1),ct0r=(b1)(_Z2._M&1);
b1 ar8=(b1)(_Z2.AR8&1),al8=(b1)(_Z2.AL8&1),er12=(b1)(_Z2.ER12&1),el12=(b1)(_Z2.EL12&1);
b1 nr=(b1)!(_Z2.rhs14&1);
for(U _wi0=0;_wi0<2;_wi0++){
b1 _wb0=(b1)_wi0; U _w0=_wb0?(_w_base^_vec0):_w_base;
b1 el11=ab0^_wb0,nb0=((b1)!ab0)&_wb0,er11=ab1^_wb0,nb1=((b1)!ab1)&_wb0;
b1 al7=el11^t11l,nb2=((b1)!el11)&t11l,ar7=er11^t11r,nb3=((b1)!er11)&t11r;
b1 chL=cchL^(mchL&el11),chR=cchR^(mchR&er11);
b1 e10L=ce0l^chL,nb4=((b1)!ce0l)&chL,e10R=ce0r^chR,nb5=((b1)!ce0r)&chR;
b1 mL=cmL^(xmL&al7),mR=cmR^(xmR&ar7);
b1 t10L=ct0l^mL,nb6=((b1)!ct0l)&mL,t10R=ct0r^mR,nb7=((b1)!ct0r)&mR;
b1 da1=e10R^t10R,nb8=((b1)!e10R)&t10R,da2=e10L^t10L,nb9=((b1)!e10L)&t10L;
b1 ba1=(b1)!da1,ba2=(b1)!da2,be1=(b1)!e10R,be2=(b1)!e10L;
c14_t _c0={nb0,nb1,nb2,nb3,nb4,nb5,nb6,nb7,nb8,nb9,da1,da2,e10R,e10L};
pre15_t _p0s;_p0s.ba1=ba1;_p0s.ba2=ba2;_p0s.be1=be1;_p0s.be2=be2;_p0s.ar8=ar8;_p0s.ar7=ar7;_p0s.al8=al8;_p0s.al7=al7;_p0s.er12=er12;_p0s.er11=er11;_p0s.el12=el12;_p0s.el11=el11;_p0s.nr=nr;
pk6_t _pi0;_pi0.q1=1;_pi0.q0=0;_pi0.ca1=0;_pi0.ca2=0;_pi0.ce1=0;_pi0.ce2=0;
_Z5 _s0_0,_s0_1,_s0;w15_advance_state(&_p0s,_J7(_pi0),1,1,&_s0_0,&_s0_1);_s0=_L3(_s0_0,_s0_1);
g_df_w0[_wi0]=_w0; g_df_c0[_wi0]=_c0; g_df_s0[_wi0]=_s0; g_df_ok0[_wi0]=(u8)_Z3(_s0);
}
for(U _vr2=0;_vr2<2&&!_Zh&&!_xi;_vr2++){
_yx=(b1)_vr2; g_rp_v2=(u8)_vr2; set_r14_o_2_5(_yn(_vr2<<4));
mbf_e_t b3[2][4]; U n3[2]={0,0};
for(U _wi0=0;_wi0<2&&!_Zh&&!_xi;_wi0++){
if(!g_df_ok0[_wi0]) continue;
U _w0=g_df_w0[_wi0]; c14_t _c0=g_df_c0[_wi0]; _Z5 _s0=g_df_s0[_wi0];
for(U _wi1=0;_wi1<2&&!_Zh&&!_xi;_wi1++){
U _w1=_wi1?(_w0^2u):_w0;_Zf _p1_0={0},_p1_1={0};_Z5 _s1_0,_s1_1,_s1;
_W1(1,_c0,_p1_0);_Ye(1,_p1_0,_s0,1,1,_s1_0,_s1_1);
if(_wi1){_W3(1,_p1_0,_p1_1);_Ye(1,_p1_1,_s0,1,1,_s1_0,_s1_1);}
_Yf(_s1_0,_s1_1,_s1);if(!_Z3(_s1))continue;
c14_t _c1;if(!_wi1){_W5(1,_p1_0,_c0,_t1);_c1=_t1;}else{_W7(1,_p1_1,_c0,_t1);_c1=_t1;}
_Zf _p2;_Yc(2,_w1,_c1,_p2);_Z5 _s2_0,_s2_1,_s2;_Ye(2,_p2,_s1,1,1,_s2_0,_s2_1);_Yf(_s2_0,_s2_1,_s2);
if(!_Z3(_s2))continue;
_Yd(2,_w1,_p2,_c1,_c2);
_Zf _p3_0={0},_p3_1={0};_W1(3,_c2,_p3_0);
for(U _wi3=0;_wi3<2&&!_Zh&&!_xi;_wi3++){
U _w3=_wi3?(_w1^8u):_w1;_Z5 _s3_0,_s3_1,_s3;
if(!_wi3){_Ye(3,_p3_0,_s2,1,1,_s3_0,_s3_1);}else{_W3(3,_p3_0,_p3_1);_Ye(3,_p3_1,_s2,1,1,_s3_0,_s3_1);}
_Yf(_s3_0,_s3_1,_s3);if(!_Z3(_s3))continue;
c14_t _c3;if(!_wi3){_W5(3,_p3_0,_c2,_t3);_c3=_t3;}else{_W7(3,_p3_1,_c2,_t3);_c3=_t3;}
mbf_e_t *e3 = &b3[_wi0][n3[_wi0]++];
e3->c=_c3; e3->st=_s3; e3->w=_w3; e3->wi=(u8)(_wi1|(_wi3<<1)); e3->mrg=0u;
}
}
}
if(!n3[0] && !n3[1]) continue;
{
U n5m[2]={0,0};
for(U _vr4=0;_vr4<2&&!_Zh&&!_xi;_vr4++){
_yy=(b1)_vr4;mbf_e_t b4[2][4];U n4[2]={0,0};
for(U _wi0=0;_wi0<2&&!_Zh&&!_xi;_wi0++)for(U i3=0;i3<n3[_wi0]&&!_Zh&&!_xi;i3++){
U _w3=b3[_wi0][i3].w;c14_t _c3=b3[_wi0][i3].c;_Z5 _s3=b3[_wi0][i3].st;u8 wi3=b3[_wi0][i3].wi;
_Zf _p4;_Yc(4,_w3,_c3,_p4);_Z5 _s4_0,_s4_1,_s4;_Ye(4,_p4,_s3,(b1)!_yy,_yy,_s4_0,_s4_1);
_s4=_yy?_s4_1:_s4_0;if(!_Z3(_s4))continue;_Yd(4,_w3,_p4,_c3,_c4);
mbf_e_t *e4=&b4[_wi0][n4[_wi0]++];e4->c=_c4;e4->st=_s4;e4->w=_w3;e4->wi=wi3;e4->mrg=0u;
}
if(!n4[0]&&!n4[1])continue;
for(U _vr5=0;_vr5<2&&!_Zh&&!_xi;_vr5++){
_C=(b1)_vr5;u8 m45=(u8)(1u<<(_vr4|(_vr5<<1)));
for(U _wi0=0;_wi0<2&&!_Zh&&!_xi;_wi0++)for(U i4=0;i4<n4[_wi0]&&!_Zh&&!_xi;i4++){
U _w3=b4[_wi0][i4].w;c14_t _c4=b4[_wi0][i4].c;_Z5 _s4=b4[_wi0][i4].st;u8 wi3=b4[_wi0][i4].wi;
_Zf _p5_0={0},_p5_1={0};_W1(5,_c4,_p5_0);
for(U _wi5=0;_wi5<2&&!_Zh&&!_xi;_wi5++){
U _w5=_wi5?(_w3^32u):_w3;_Z5 _s5_0,_s5_1,_s5;
if(!_wi5){_Ye(5,_p5_0,_s4,(b1)!_C,_C,_s5_0,_s5_1);}else{_W3(5,_p5_0,_p5_1);_Ye(5,_p5_1,_s4,(b1)!_C,_C,_s5_0,_s5_1);}
_s5=_C?_s5_1:_s5_0;if(!_Z3(_s5))continue;
c14_t _c5;if(!_wi5){_W5(5,_p5_0,_c4,_t5);_c5=_t5;}else{_W7(5,_p5_1,_c4,_t5);_c5=_t5;}
u8 wi4[4]={0};wi4[_vr4|(_vr5<<1)]=(u8)(wi3|(_wi5<<2));
(void)mbf45_ins(g_b5m[_wi0],&n5m[_wi0],32u,_c5,_s5,_w5,m45,0u,wi4,13u);
}
}
}
}
if(n5m[0]||n5m[1]){
for(U _vr6=0;_vr6<2&&!_Zh&&!_xi;_vr6++){
_x4=(b1)_vr6;g_rp_v6=(u8)_vr6;_2l(_yn(((U)_yx<<4)|_vr6));
U n8m[8]={0},n8om[8]={0};
for(U _wi0=0;_wi0<2&&!_Zh&&!_xi;_wi0++){
if(!n5m[_wi0])continue;
for(U _wi6=0;_wi6<2&&!_Zh&&!_xi;_wi6++)for(U i5=0;i5<n5m[_wi0]&&!_Zh&&!_xi;i5++){
U _w5=g_b5m[_wi0][i5].w;c14_t _c5=g_b5m[_wi0][i5].c;_Z5 _s5=g_b5m[_wi0][i5].st;
u8 m45=g_b5m[_wi0][i5].m45,mrg45=g_b5m[_wi0][i5].mrg45;
U _w6=_wi6?(_w5^_0N):_w5;_Zf _p6;_W0(6,_c5,_p6);
if(_wi6){_Zf _p6t;_W2(6,_p6,_p6t);_p6=_p6t;}
_Z5 _s6_0,_s6_1,_s6;_Ze(6,_p6,_s5,1,1,_s6_0,_s6_1);_Yf(_s6_0,_s6_1,_s6);if(!_Z3(_s6))continue;
c14_t _c6;if(!_wi6){_W4(6,_p6,_c5,_t6);_c6=_t6;}else{_W6(6,_p6,_c5,_t6);_c6=_t6;}
_Zf _p7_0={0},_p7_1={0};_W0(7,_c6,_p7_0);
for(U _wi7=0;_wi7<2&&!_Zh&&!_xi;_wi7++){
U _w7=_wi7?(_w6^128u):_w6;_Z5 _s7_0,_s7_1;
if(!_wi7){_Ze(7,_p7_0,_s6,0,1,_s7_0,_s7_1);}else{_W2(7,_p7_0,_p7_1);_Ze(7,_p7_1,_s6,0,1,_s7_0,_s7_1);}
_Z5 _s7=_s7_1;if(!_Z3(_s7))continue;
c14_t _c7;if(!_wi7){_W4(7,_p7_0,_c6,_t7);_c7=_t7;}else{_W6(7,_p7_1,_c6,_t7);_c7=_t7;}
_Zf _p8_0={0},_p8_1={0};_W0(8,_c7,_p8_0);
for(U _wi8=0;_wi8<2&&!_Zh&&!_xi;_wi8++){
U g3=(_wi0|(_wi6<<1)|(_wi8<<2));
U _w8=_wi8?(_w7^_0M):_w7;_Z5 _s8_0,_s8_1;
if(!_wi8){_Ze(8,_p8_0,_s7,1,0,_s8_0,_s8_1);}else{_W2(8,_p8_0,_p8_1);_Ze(8,_p8_1,_s7,1,0,_s8_0,_s8_1);}
_Z5 _s8=_s8_0;if(!_Z3(_s8))continue;
c14_t _c8;if(!_wi8){_W4(8,_p8_0,_c7,_t8);_c8=_t8;}else{_W6(8,_p8_1,_c7,_t8);_c8=_t8;}
u8 wi4[4];for(int v=0;v<4;v++)wi4[v]=(u8)(g_b5m[_wi0][i5].wi[v]|(_wi7<<3));
if(!mbf45_ins(g_b8m[g3],&n8m[g3],24u,_c8,_s8,_w8,m45,mrg45,wi4,14u)&&!_xi&&!_Zh&&!_xi&&n8om[g3]<24u){
mbf45_t *e=&g_b8om[g3][n8om[g3]++];e->key=mbf_key14(_c8,_s8);e->c=_c8;e->st=_s8;e->w=_w8;e->m45=m45;e->mrg45=mrg45;
for(int v=0;v<4;v++)e->wi[v]=wi4[v];
}
}
}
}
}
for(U _vr9=0;_vr9<2&&!_Zh&&!_xi;_vr9++){
_yN=(b1)_vr9;g_rp_v9=(u8)_vr9;set_r14_bits_9_31(_yn(((U)_yx<<4)|(_vr9<<3)|_vr6));
U dfn45[32];for(U dbi=0;dbi<32;dbi++)dfn45[dbi]=0u;
for(U g3=0;g3<8&&!_Zh&&!_xi;g3++){
if(!n8m[g3])continue;
g_df_wi0=(u8)(g3&1u);g_df_wi6=(u8)((g3>>1)&1u);g_df_wi8=(u8)((g3>>2)&1u);
for(U i8=0;i8<n8m[g3]&&!_Zh&&!_xi;i8++)df45_b9_11(&g_b8m[g3][i8],(u8)g3,g_dfb45,dfn45);
for(U i8=0;i8<n8om[g3]&&!_Zh&&!_xi;i8++)df45_b9_11(&g_b8om[g3][i8],(u8)g3,g_dfb45,dfn45);
}
for(U dbi=0;dbi<32&&!_Zh&&!_xi;dbi++)
for(U q=0;q<dfn45[dbi]&&!_Zh&&!_xi;q++)df45_exec_one(&g_dfb45[dbi][q],_w_base);
_P=0;
}
_yN=0;set_r14_bits_9_31(_yn(((U)_yx<<4)|_vr6));
}
_x4=0;_2l(_yn((U)_yx<<4));
}
}
_yy=0; _C=0; _yx=0;
}
}
#define _PF(F,k) ((u32)_Z0.F##k<<k##u)
#define _PKW(F) _PF(F,6)|_PF(F,7)|_PF(F,8)|_PF(F,9)|_PF(F,10)|_PF(F,11)|_PF(F,12)|_PF(F,13)|_PF(F,14)|_PF(F,15)|_PF(F,16)|_PF(F,17)|_PF(F,18)|_PF(F,19)|_PF(F,20)|_PF(F,21)|_PF(F,22)|_PF(F,23)|_PF(F,24)|_PF(F,25)|_PF(F,26)|_PF(F,27)|_PF(F,28)|_PF(F,29)|_PF(F,30)|_PF(F,31)
#define _PKFN(N,F) AI u32 pack_w15_u31_##N(u32 lo){return(lo&0x3Fu)|_PKW(F);}
_PKFN(ab0,a)_PKFN(ab1,b)_PKFN(t11l,c)_PKFN(t11r,d)_PKFN(ce0l,e)_PKFN(ce0r,f)_PKFN(ct0l,g)_PKFN(ct0r,h)
_a8 _bD{U s1_el14,s1_er14,s1_el13,s1_er13,_y,_v;U s0_al10,s0_ar10,s0_al9,s0_ar9,_K,_J;b1 al10_31,ar10_31;}u4_s_t;_a1 u4_s_t _Y6[5]A32;_a1 u16 g_u31_hbits=0;_a8 _bD{U c_el13,c_er13,c_el12,c_er12,_G,_E,c_el11b,c_er11b;U EL16,ER16,EL15,ER15,AL13,AR13,AL12,AR12,AL11,AR11,AL14,AR14;U u4_clr;U el14_0,er14_0,el13_0,er13_0,el12_0,er12_0,al10_0,ar10_0,al9_0,ar9_0,al8_0,ar8_0;u4_s_t s0;U base_el11,base_er11,base_t11L,base_t11R,base_ce10L,base_ce10R;U base_ct10L,base_ct10R,base_t9L,base_t9R,base_ce9L,base_ce9R,base_rhs;u8 el16_h,er16_h,el15_h,er15_h,al12_h,ar12_h,al11_h,ar11_h;u8 cel13_h,cer13_h,cel12_h,cer12_h,ct14L_hb,ct14R_hb,ct13L_h,ct13R_h,ct12L_h,ct12R_h;u8 b25_al9L,b25_al9R,b25_al8L,b25_al8R;U t4;_c o0;_yw h0;}_2n;AI _a4 u4_fill_hoisted(_c*o,_yw*h){U dba1=o->_a^o->_f;U dba2=o->_b^o->_g;U dbe1=o->_a,dbe2=o->_b;o->dba1=dba1;o->dba2=dba2;o->_m=o->AR8^o->AL8^o->ER12^o->EL12;o->_l=o->_m^dba1^dba2^(o->AR8&dba1)^(o->AL8&dba2)^((~o->ER12)&dbe1)^((~o->EL12)&dbe2);h->_e=(u8)(o->_e>>26);h->_b=(u8)(o->_b>>26);h->_d=(u8)(o->_d>>26);h->_a=(u8)(o->_a>>26);h->_k=(u8)(o->_k>>26);h->_g=(u8)(o->_g>>26);h->_j=(u8)(o->_j>>26);h->_f=(u8)(o->_f>>26);h->AR8=(u8)(o->AR8>>26);h->AL8=(u8)(o->AL8>>26);h->ER12=(u8)(o->ER12>>26);h->EL12=(u8)(o->EL12>>26);h->dba1=(u8)(o->dba1>>26);h->dba2=(u8)(o->dba2>>26);h->_m=(u8)(o->_m>>26);h->_l=(u8)(o->_l>>26);}AI _a4 u4_eval_full_0(_2n*ctx){_a7 U KW14R=_a0[14]+RING_DW14;U ER14=ctx->u4_clr|CG_VAL_U4;U EL14=ER14^_0y;U ch16L_=CH(ctx->EL16,ctx->EL15,EL14),ch16R_=CH(ctx->ER16,ctx->ER15,ER14);U EL13=ctx->c_el13-ch16L_,ER13=ctx->c_er13-ch16R_;U ch15L_=CH(ctx->EL15,EL14,EL13),ch15R_=CH(ctx->ER15,ER14,ER13);U EL12=ctx->c_el12-ch15L_,ER12=ctx->c_er12-ch15R_;_cj U m12L_=MAJ(ctx->AL12,ctx->AL11,AL10),m12R_=MAJ(ctx->AR12,ctx->AR11,AR10);U _yD=ctx->AL13-(S0(ctx->AL12)+m12L_);U _yE=ctx->AR13-(S0(ctx->AR12)+m12R_);_b5 U m11L_=MAJ(ctx->AL11,AL10,AL9),m11R_=MAJ(ctx->AR11,AR10,AR9);U _yQ=ctx->AL12-(S0(ctx->AL11)+m11L_);U _yR=ctx->AR12-(S0(ctx->AR11)+m11R_);_b6 U s1_el14=S1(EL14),s1_er14=S1(ER14);U s1_el13=S1(EL13),s1_er13=S1(ER13);U _y=S1(EL12),_v=S1(ER12);U s0_al10=S0(AL10),s0_ar10=S0(AR10);U s0_al9=S0(AL9),s0_ar9=S0(AR9);U _K=S0(AL8),_J=S0(AR8);U ch14L=CH(EL14,EL13,EL12),ch14R=CH(ER14,ER13,ER12);U maj10L=MAJ(AL10,AL9,AL8),maj10R=MAJ(AR10,AR9,AR8);U _xv=ctx->AL11-s0_al10-maj10L,_xw=ctx->AR11-s0_ar10-maj10R;U T1_9_Lb=AL9-_K,T1_9_Rb=AR9-_J;U CE9_Lb=_yD-_y-_a0[13];U CE9_Rb=_yE-_v-_a0[13];ctx->el14_0=EL14;ctx->er14_0=ER14;ctx->el13_0=EL13;ctx->er13_0=ER13;ctx->el12_0=EL12;ctx->er12_0=ER12;ctx->al10_0=AL10;ctx->ar10_0=AR10;ctx->al9_0=AL9;ctx->ar9_0=AR9;ctx->al8_0=AL8;ctx->ar8_0=AR8;ctx->s0.s1_el14=s1_el14;ctx->s0.s1_er14=s1_er14;ctx->s0.s1_el13=s1_el13;ctx->s0.s1_er13=s1_er13;ctx->s0._y=_y;ctx->s0._v=_v;ctx->s0.s0_al10=s0_al10;ctx->s0.s0_ar10=s0_ar10;ctx->s0.s0_al9=s0_al9;ctx->s0.s0_ar9=s0_ar9;ctx->s0._K=_K;ctx->s0._J=_J;ctx->s0.al10_31=(b1)(AL10>>31);ctx->s0.ar10_31=(b1)(AR10>>31);_a7 U M26=0x03FFFFFFu;ctx->el16_h=(u8)(ctx->EL16>>26);ctx->er16_h=(u8)(ctx->ER16>>26);ctx->el15_h=(u8)(ctx->EL15>>26);ctx->er15_h=(u8)(ctx->ER15>>26);ctx->al12_h=(u8)(ctx->AL12>>26);ctx->ar12_h=(u8)(ctx->AR12>>26);ctx->al11_h=(u8)(ctx->AL11>>26);ctx->ar11_h=(u8)(ctx->AR11>>26);ctx->cel13_h=(u8)(((u8)(EL13>>26)+(u8)(ch16L_>>26))&63u);ctx->cer13_h=(u8)(((u8)(ER13>>26)+(u8)(ch16R_>>26))&63u);ctx->cel12_h=(u8)(((u8)(EL12>>26)+(u8)(ch15L_>>26))&63u);ctx->cer12_h=(u8)(((u8)(ER12>>26)+(u8)(ch15R_>>26))&63u);ctx->ct14L_hb=(u8)(((u8)(EL14>>26)-(u8)(AL10>>26))&63u);ctx->ct14R_hb=(u8)(((u8)(ER14>>26)-(u8)(AR10>>26))&63u);ctx->ct13L_h=(u8)(((u8)(_yD>>26)+(u8)(m12L_>>26))&63u);ctx->ct13R_h=(u8)(((u8)(_yE>>26)+(u8)(m12R_>>26))&63u);ctx->b25_al9L=(u8)((((EL13&M26)-(_yD&M26))>>26)&1);ctx->b25_al9R=(u8)((((ER13&M26)-(_yE&M26))>>26)&1);ctx->ct12L_h=(u8)(((u8)(_yQ>>26)+(u8)(m11L_>>26))&63u);ctx->ct12R_h=(u8)(((u8)(_yR>>26)+(u8)(m11R_>>26))&63u);ctx->b25_al8L=(u8)((((EL12&M26)-(_yQ&M26))>>26)&1);ctx->b25_al8R=(u8)((((ER12&M26)-(_yR&M26))>>26)&1);ctx->base_el11=ctx->c_el11b-(ch14L&M26);ctx->base_er11=ctx->c_er11b-(ch14R&M26);ctx->base_t11L=ctx->AL11-(maj10L&M26);ctx->base_t11R=ctx->AR11-(maj10R&M26);ctx->base_ce10L=ctx->_G-_a0[14];ctx->base_ce10R=ctx->_E-KW14R;ctx->base_ct10L=AL10&M26;ctx->base_ct10R=AR10&M26;ctx->base_t9L=AL9&M26;ctx->base_t9R=AR9&M26;ctx->base_ce9L=(_yD&M26)-_a0[13];ctx->base_ce9R=(_yE&M26)-_a0[13];ctx->base_rhs=(RING_DW5+RING_DW13)-(ctx->base_ce9R-ctx->base_ce9L)+(ctx->base_t9R-ctx->base_t9L);_c*o=&ctx->o0;o->_i=ctx->c_el11b-s1_el14-ch14L;o->_h=ctx->c_er11b-s1_er14-ch14R;o->_xv=_xv;o->_xw=_xw;o->_O=ctx->base_ce10L-s1_el13;o->_I=ctx->base_ce10R-s1_er13;o->_e=EL13&EL12;o->_b=~EL13;o->_d=ER13&ER12;o->_a=~ER13;o->_N=AL10-s0_al9;o->_M=AR10-s0_ar9;o->_k=AL9&AL8;o->_g=AL9^AL8;o->_j=AR9&AR8;o->_f=AR9^AR8;o->AR8=AR8;o->AL8=AL8;o->ER12=ER12;o->EL12=EL12;_b9 u4_fill_hoisted(o,&ctx->h0);}AI U _yl(u8 d){U x=(U)(d&63u);Y(x<<24)|(x<<13)|(x<<4);}AI U _ym(u8 d){U x=(U)(d&63u);b1 b20=(b1)(x&1)^_B(x,5);Y((x&0x3Eu)<<20)|((U)b20<<20)|((x&0x1Fu)<<15)|(x<<1);}LN _a4 u4_eval_hi6(_2n*ctx,U uw,_c*o,_yw*h,u4_s_t*sout){_bS U er14=ctx->er14_0|u4_bits;U el14=er14^_0y;u8 er14_h=(u8)(er14>>26),el14_h=(u8)(el14>>26);u8 el13_h=(u8)((ctx->cel13_h-(u8)(el14_h^(ctx->el16_h&(ctx->el15_h^el14_h))))&63u);u8 er13_h=(u8)((ctx->cer13_h-(u8)(er14_h^(ctx->er16_h&(ctx->er15_h^er14_h))))&63u);u8 el12_h=(u8)((ctx->cel12_h-(u8)(el13_h^(ctx->el15_h&(el14_h^el13_h))))&63u);u8 er12_h=(u8)((ctx->cer12_h-(u8)(er13_h^(ctx->er15_h&(er14_h^er13_h))))&63u);u8 al10_h=(u8)((el14_h-ctx->ct14L_hb)&63u);u8 ar10_h=(u8)((er14_h-ctx->ct14R_hb)&63u);u8 m12L_h=(u8)((ctx->al12_h&ctx->al11_h)^((ctx->al12_h^ctx->al11_h)&al10_h));u8 m12R_h=(u8)((ctx->ar12_h&ctx->ar11_h)^((ctx->ar12_h^ctx->ar11_h)&ar10_h));u8 t13L_h=(u8)((ctx->ct13L_h-m12L_h)&63u);u8 t13R_h=(u8)((ctx->ct13R_h-m12R_h)&63u);u8 al9_h=(u8)((el13_h-t13L_h-ctx->b25_al9L)&63u);u8 ar9_h=(u8)((er13_h-t13R_h-ctx->b25_al9R)&63u);u8 m11L_h=(u8)((ctx->al11_h&al10_h)^((ctx->al11_h^al10_h)&al9_h));u8 m11R_h=(u8)((ctx->ar11_h&ar10_h)^((ctx->ar11_h^ar10_h)&ar9_h));u8 t12L_h=(u8)((ctx->ct12L_h-m11L_h)&63u);u8 t12R_h=(u8)((ctx->ct12R_h-m11R_h)&63u);u8 al8_h=(u8)((el12_h-t12L_h-ctx->b25_al8L)&63u);u8 ar8_h=(u8)((er12_h-t12R_h-ctx->b25_al8R)&63u);u8 d_el14=(u8)(el14_h^(u8)(ctx->el14_0>>26));u8 d_er14=(u8)(er14_h^(u8)(ctx->er14_0>>26));u8 d_el13=(u8)(el13_h^(u8)(ctx->el13_0>>26));u8 d_er13=(u8)(er13_h^(u8)(ctx->er13_0>>26));u8 d_el12=(u8)(el12_h^(u8)(ctx->el12_0>>26));u8 d_er12=(u8)(er12_h^(u8)(ctx->er12_0>>26));u8 d_al10=(u8)(al10_h^(u8)(ctx->al10_0>>26));u8 d_ar10=(u8)(ar10_h^(u8)(ctx->ar10_0>>26));u8 d_al9=(u8)(al9_h^(u8)(ctx->al9_0>>26));u8 d_ar9=(u8)(ar9_h^(u8)(ctx->ar9_0>>26));u8 d_al8=(u8)(al8_h^(u8)(ctx->al8_0>>26));u8 d_ar8=(u8)(ar8_h^(u8)(ctx->ar8_0>>26));U s1_el14=ctx->s0.s1_el14^_ym(d_el14);U s1_er14=ctx->s0.s1_er14^_ym(d_er14);U s1_el13=ctx->s0.s1_el13^_ym(d_el13);U s1_er13=ctx->s0.s1_er13^_ym(d_er13);U _y=ctx->s0._y^_ym(d_el12);U _v=ctx->s0._v^_ym(d_er12);U s0_al10=ctx->s0.s0_al10^_yl(d_al10);U s0_ar10=ctx->s0.s0_ar10^_yl(d_ar10);U s0_al9=ctx->s0.s0_al9^_yl(d_al9);U s0_ar9=ctx->s0.s0_ar9^_yl(d_ar9);U _K=ctx->s0._K^_yl(d_al8);U _J=ctx->s0._J^_yl(d_ar8);sout->s1_el14=s1_el14;sout->s1_er14=s1_er14;sout->s1_el13=s1_el13;sout->s1_er13=s1_er13;sout->_y=_y;sout->_v=_v;sout->s0_al10=s0_al10;sout->s0_ar10=s0_ar10;sout->s0_al9=s0_al9;sout->s0_ar9=s0_ar9;sout->_K=_K;sout->_J=_J;sout->al10_31=_B(al10_h,5);sout->ar10_31=_B(ar10_h,5);u8 ch14L_h=(u8)(el12_h^(el14_h&(el13_h^el12_h)));u8 ch14R_h=(u8)(er12_h^(er14_h&(er13_h^er12_h)));u8 mj10L_h=(u8)((al10_h&al9_h)^((al10_h^al9_h)&al8_h));u8 mj10R_h=(u8)((ar10_h&ar9_h)^((ar10_h^ar9_h)&ar8_h));U AL10=ctx->base_ct10L|((U)al10_h<<26);U AR10=ctx->base_ct10R|((U)ar10_h<<26);u8 d_rhs_hi=(u8)((u8)(ar9_h-al9_h-t13R_h+t13L_h)&63u);U r_tmp=ctx->base_rhs+(_v-_y)-(_J-_K);U e11l_t=ctx->base_el11-s1_el14,e11r_t=ctx->base_er11-s1_er14;U t11l_t=ctx->base_t11L-s0_al10,t11r_t=ctx->base_t11R-s0_ar10;o->_i=(e11l_t&0x03FFFFFFu)|((U)((u8)((e11l_t>>26)-ch14L_h)&63u)<<26);o->_h=(e11r_t&0x03FFFFFFu)|((U)((u8)((e11r_t>>26)-ch14R_h)&63u)<<26);o->_xv=(t11l_t&0x03FFFFFFu)|((U)((u8)((t11l_t>>26)-mj10L_h)&63u)<<26);o->_xw=(t11r_t&0x03FFFFFFu)|((U)((u8)((t11r_t>>26)-mj10R_h)&63u)<<26);o->_O=ctx->base_ce10L-s1_el13;o->_I=ctx->base_ce10R-s1_er13;o->_N=AL10-s0_al9;o->_M=AR10-s0_ar9;o->rhs14=(r_tmp&0x03FFFFFFu)|((U)((u8)((r_tmp>>26)+d_rhs_hi)&63u)<<26);h->_e=(u8)(el13_h&el12_h);h->_b=(u8)((u8)(~el13_h)&63u);h->_d=(u8)(er13_h&er12_h);h->_a=(u8)((u8)(~er13_h)&63u);h->_k=(u8)(al9_h&al8_h);h->_g=(u8)(al9_h^al8_h);h->_j=(u8)(ar9_h&ar8_h);h->_f=(u8)(ar9_h^ar8_h);h->AR8=ar8_h;h->AL8=al8_h;h->ER12=er12_h;h->EL12=el12_h;h->dba1=(u8)(h->_a^h->_f);h->dba2=(u8)(h->_b^h->_g);h->_m=(u8)(ar8_h^al8_h^er12_h^el12_h);h->_l=(u8)((h->_m^h->dba1^h->dba2^(ar8_h&h->dba1)^(al8_h&h->dba2)^((u8)(~er12_h)&h->_a)^((u8)(~el12_h)&h->_b))&63u);}LN _a4 _1U(_a7 _2n*ctx,U uw,_c*o,U*out_AL9,U*out_AR9,U*out_T13L,U*out_T13R,U*out_T12L,U*out_T12R){_a7 U KW14R=_a0[14]+RING_DW14;_bS U ER14=ctx->u4_clr|CG_VAL_U4|u4_bits;U EL14=ER14^_0y;U EL13=ctx->c_el13-CH(ctx->EL16,ctx->EL15,EL14);U ER13=ctx->c_er13-CH(ctx->ER16,ctx->ER15,ER14);U EL12=ctx->c_el12-CH(ctx->EL15,EL14,EL13);U ER12=ctx->c_er12-CH(ctx->ER15,ER14,ER13);_cj U _yD=ctx->AL13-(S0(ctx->AL12)+MAJ(ctx->AL12,ctx->AL11,AL10));U _yE=ctx->AR13-(S0(ctx->AR12)+MAJ(ctx->AR12,ctx->AR11,AR10));_b5 U _yQ=ctx->AL12-(S0(ctx->AL11)+MAJ(ctx->AL11,AL10,AL9));U _yR=ctx->AR12-(S0(ctx->AR11)+MAJ(ctx->AR11,AR10,AR9));_b6 U _xv=ctx->AL11-(S0(AL10)+MAJ(AL10,AL9,AL8));U _xw=ctx->AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));U T1_9_Lb=AL9-S0(AL8),T1_9_Rb=AR9-S0(AR8);U CE9_Lb=_yD-S1(EL12)-_a0[13];U CE9_Rb=_yE-S1(ER12)-_a0[13];o->_i=ctx->c_el11b-S1(EL14)-CH(EL14,EL13,EL12);o->_h=ctx->c_er11b-S1(ER14)-CH(ER14,ER13,ER12);o->_xv=_xv;o->_xw=_xw;o->_O=ctx->_G-S1(EL13)-_a0[14];o->_I=ctx->_E-S1(ER13)-KW14R;o->_e=EL13&EL12;o->_b=~EL13;o->_d=ER13&ER12;o->_a=~ER13;o->_N=AL10-S0(AL9);o->_M=AR10-S0(AR9);o->_k=AL9&AL8;o->_g=AL9^AL8;o->_j=AR9&AR8;o->_f=AR9^AR8;o->AR8=AR8;o->AL8=AL8;o->ER12=ER12;o->EL12=EL12;_b9*out_AL9=AL9;*out_AR9=AR9;*out_T13L=_yD;*out_T13R=_yE;*out_T12L=_yQ;*out_T12R=_yR;}AI _a4 w15_b1_load(_a7 _c*o,_a7 _yw*h){_LB26(a,o->_i)_LB26(b,o->_h)_LB26(c,o->_xv)_LB26(d,o->_xw)_LB26(e,o->_O)_LB26(f,o->_I)_LB26(g,o->_N)_LB26(h,o->_M)_LB26(i,o->rhs14)_LB20(j,o->_e)_LB6(j,h->_e)_LB20(k,o->_b)_LB6(k,h->_b)_LB20(l,o->_d)_LB6(l,h->_d)_LB20(m,o->_a)_LB6(m,h->_a)_LB20(n,o->_k)_LB6(n,h->_k)_LB20(o,o->_g)_LB6(o,h->_g)_LB20(p,o->_j)_LB6(p,h->_j)_LB20(q,o->_f)_LB6(q,h->_f)_LB20(r,o->AR8)_LB6(r,h->AR8)_LB20(s,o->AL8)_LB6(s,h->AL8)_LB20(t,o->ER12)_LB6(t,h->ER12)_LB20(u,o->EL12)_LB6(u,h->EL12)_LB20(v,o->dba1)_LB6(v,h->dba1)_LB20(w,o->dba2)_LB6(w,h->dba2)_LB20(x,o->_m)_LB6(x,h->_m)_LB20(y,o->_l)_LB6(y,h->_l){U _r0=o->rhs14;g_r14_0=_r0;g_ce0r_full_0=o->_I;}}AI _a4 sub_s1_u31(U w,b1 d_x,U s_old,b1 flip31,_Y26D){b1 x6=_B(w,6),sp=_B(s_old,6);b1 act=d_x&(b1)!(sp^x6);*y6=x6^d_x;b1 x7=_B(w,7);*y7=x7^act;act=act&(b1)!(x7^sp);b1 x8=_B(w,8);*y8=x8^act;act=act&(b1)!(x8^sp);b1 x9=_B(w,9);*y9=x9^act;act=act&(b1)!(x9^sp);b1 x10=_B(w,10);*y10=x10^act;act=act&(b1)!(x10^sp);b1 x11=_B(w,11);*y11=x11^act;act=act&(b1)!(x11^sp);b1 x12=_B(w,12);*y12=x12^act;act=act&(b1)!(x12^sp);b1 x13=_B(w,13);*y13=x13^act;act=act&(b1)!(x13^sp);b1 x14=_B(w,14);*y14=x14^act;act=act&(b1)!(x14^sp);b1 x15=_B(w,15);*y15=x15^act;act=act&(b1)!(x15^sp);b1 x16=_B(w,16);*y16=x16^act;act=act&(b1)!(x16^sp);b1 x17=_B(w,17);*y17=x17^act;act=act&(b1)!(x17^sp);b1 x18=_B(w,18);*y18=x18^act;act=act&(b1)!(x18^sp);b1 x19=_B(w,19);*y19=x19^act;act=act&(b1)!(x19^sp);b1 cp20=act&sp,cn20=act&(b1)!sp;b1 sp20=_B(s_old,20),x20=_B(w,20);b1 cip20=d_x&sp20,cin20=d_x&(b1)!sp20;b1 p1_20=(cp20^cip20)&(b1)!(cn20|cin20);b1 n1_20=(cn20^cin20)&(b1)!(cp20|cip20);*y20=x20^p1_20^n1_20;b1 ncp20=(cp20&cip20)|(p1_20&x20);b1 ncn20=(cn20&cin20)|(n1_20&(b1)!x20);act=ncp20|ncn20;sp=ncp20;b1 x21=_B(w,21);*y21=x21^act;act=act&(b1)!(x21^sp);b1 x22=_B(w,22);*y22=x22^act;act=act&(b1)!(x22^sp);b1 x23=_B(w,23);*y23=x23^act;act=act&(b1)!(x23^sp);b1 x24=_B(w,24);*y24=x24^act;act=act&(b1)!(x24^sp);b1 cp25=act&sp,cn25=act&(b1)!sp;b1 sp25=_B(s_old,25),x25=_B(w,25);b1 cip25=d_x&sp25,cin25=d_x&(b1)!sp25;b1 p1_25=(cp25^cip25)&(b1)!(cn25|cin25);b1 n1_25=(cn25^cin25)&(b1)!(cp25|cip25);*y25=x25^p1_25^n1_25;b1 ncp25=(cp25&cip25)|(p1_25&x25);b1 ncn25=(cn25&cin25)|(n1_25&(b1)!x25);act=ncp25|ncn25;sp=ncp25;b1 x26=_B(w,26);*y26=x26^act;act=act&(b1)!(x26^sp);b1 x27=_B(w,27);*y27=x27^act;act=act&(b1)!(x27^sp);b1 x28=_B(w,28);*y28=x28^act;act=act&(b1)!(x28^sp);b1 x29=_B(w,29);*y29=x29^act;act=act&(b1)!(x29^sp);b1 x30=_B(w,30);*y30=x30^act;act=act&(b1)!(x30^sp);*y31=_B(w,31)^act^flip31;}AI _a4 sub_s0_u31(U w,b1 d_x,U s_old,b1 flip31,_Y26D){*y6=_B(w,6);*y7=_B(w,7);*y8=_B(w,8);b1 x9=_B(w,9),sp=_B(s_old,9);b1 act=d_x&(b1)!(sp^x9);*y9=x9^d_x;b1 x10=_B(w,10);*y10=x10^act;act=act&(b1)!(x10^sp);b1 x11=_B(w,11);*y11=x11^act;act=act&(b1)!(x11^sp);b1 x12=_B(w,12);*y12=x12^act;act=act&(b1)!(x12^sp);b1 x13=_B(w,13);*y13=x13^act;act=act&(b1)!(x13^sp);b1 x14=_B(w,14);*y14=x14^act;act=act&(b1)!(x14^sp);b1 x15=_B(w,15);*y15=x15^act;act=act&(b1)!(x15^sp);b1 x16=_B(w,16);*y16=x16^act;act=act&(b1)!(x16^sp);b1 x17=_B(w,17);*y17=x17^act;act=act&(b1)!(x17^sp);b1 cp18=act&sp,cn18=act&(b1)!sp;b1 sp18=_B(s_old,18),x18=_B(w,18);b1 cip18=d_x&sp18,cin18=d_x&(b1)!sp18;b1 p1_18=(cp18^cip18)&(b1)!(cn18|cin18);b1 n1_18=(cn18^cin18)&(b1)!(cp18|cip18);*y18=x18^p1_18^n1_18;b1 ncp18=(cp18&cip18)|(p1_18&x18);b1 ncn18=(cn18&cin18)|(n1_18&(b1)!x18);act=ncp18|ncn18;sp=ncp18;b1 x19=_B(w,19);*y19=x19^act;act=act&(b1)!(x19^sp);b1 x20=_B(w,20);*y20=x20^act;act=act&(b1)!(x20^sp);b1 x21=_B(w,21);*y21=x21^act;act=act&(b1)!(x21^sp);b1 x22=_B(w,22);*y22=x22^act;act=act&(b1)!(x22^sp);b1 x23=_B(w,23);*y23=x23^act;act=act&(b1)!(x23^sp);b1 x24=_B(w,24);*y24=x24^act;act=act&(b1)!(x24^sp);b1 x25=_B(w,25);*y25=x25^act;act=act&(b1)!(x25^sp);b1 x26=_B(w,26);*y26=x26^act;act=act&(b1)!(x26^sp);b1 x27=_B(w,27);*y27=x27^act;act=act&(b1)!(x27^sp);b1 x28=_B(w,28);*y28=x28^act;act=act&(b1)!(x28^sp);b1 cp29=act&sp,cn29=act&(b1)!sp;b1 sp29=_B(s_old,29),x29=_B(w,29);b1 cip29=d_x&sp29,cin29=d_x&(b1)!sp29;b1 p1_29=(cp29^cip29)&(b1)!(cn29|cin29);b1 n1_29=(cn29^cin29)&(b1)!(cp29|cip29);*y29=x29^p1_29^n1_29;b1 ncp29=(cp29&cip29)|(p1_29&x29);b1 ncn29=(cn29&cin29)|(n1_29&(b1)!x29);act=ncp29|ncn29;sp=ncp29;b1 x30=_B(w,30);*y30=x30^act;act=act&(b1)!(x30^sp);*y31=_B(w,31)^act^flip31;}
#define _RS(C,X,CP,CN,O) {b1 _x=X,_cp=(CP),_cn=(CN);b1 _p=(C##p^_cp)&(b1)!(C##n|_cn);b1 _n=(C##n^_cn)&(b1)!(C##p|_cp);O=_x^_p^_n;b1 _np=(C##p&_cp)|(_p&_x);b1 _nn=(C##n&_cn)|(_n&(b1)!_x);C##p=_np;C##n=_nn;}
#define _RC(C,X,O) {b1 _x=X;O=_x^(C##p|C##n);C##p=C##p&_x;C##n=C##n&(b1)!_x;}
LN _a4 u4_eval_u31(_a7 _2n*ctx,_a7 _c*op,_a7 _yw*hp,_a7 u4_s_t*sp){b1 el14_p=(b1)((ctx->el14_0>>31)&1);b1 el16=(b1)((ctx->el16_h>>5)&1),er16=(b1)((ctx->er16_h>>5)&1);b1 el15=(b1)((ctx->el15_h>>5)&1),er15=(b1)((ctx->er15_h>>5)&1);b1 al12=(b1)((ctx->al12_h>>5)&1),ar12=(b1)((ctx->ar12_h>>5)&1);b1 al11=(b1)((ctx->al11_h>>5)&1),ar11=(b1)((ctx->ar11_h>>5)&1);b1 d_el13=(b1)!el16,d_er13=(b1)!er16;b1 d_el12=el15^(((b1)!el15)&d_el13);b1 d_er12=er15^(((b1)!er15)&d_er13);b1 d_t13L=al12^al11,d_t13R=ar12^ar11;b1 d_al9=d_el13^d_t13L,d_ar9=d_er13^d_t13R;b1 er12_p=(b1)((hp->ER12>>5)&1),el12_p=(b1)((hp->EL12>>5)&1);b1 el13_p=(b1)!((hp->_b>>5)&1),er13_p=(b1)!((hp->_a>>5)&1);b1 al8_p=(b1)((hp->AL8>>5)&1),ar8_p=(b1)((hp->AR8>>5)&1);b1 al9_p=((b1)((hp->_g>>5)&1))^al8_p;b1 ar9_p=((b1)((hp->_f>>5)&1))^ar8_p;b1 al10_p=sp->al10_31,ar10_p=sp->ar10_31;b1 m11L_p=(al11&al10_p)^((al11^al10_p)&al9_p);b1 m11R_p=(ar11&ar10_p)^((ar11^ar10_p)&ar9_p);b1 al10_n=(b1)!al10_p,ar10_n=(b1)!ar10_p;b1 al9_n=al9_p^d_al9,ar9_n=ar9_p^d_ar9;b1 m11L_n=(al11&al10_n)^((al11^al10_n)&al9_n);b1 m11R_n=(ar11&ar10_n)^((ar11^ar10_n)&ar9_n);b1 d_t12L=m11L_p^m11L_n,d_t12R=m11R_p^m11R_n;b1 d_al8=d_el12^d_t12L,d_ar8=d_er12^d_t12R;b1 el13_n=el13_p^d_el13,er13_n=er13_p^d_er13;b1 el12_n=el12_p^d_el12,er12_n=er12_p^d_er12;b1 al8_n=al8_p^d_al8,ar8_n=ar8_p^d_ar8;b1 ch14L_p=el12_p^(el14_p&(el13_p^el12_p));b1 ch14L_n=el12_n^(((b1)!el14_p)&(el13_n^el12_n));b1 ch14R_p=er12_p;b1 ch14R_n=er13_n;b1 mj10L_p=(al10_p&al9_p)^((al10_p^al9_p)&al8_p);b1 mj10L_n=(al10_n&al9_n)^((al10_n^al9_n)&al8_n);b1 mj10R_p=(ar10_p&ar9_p)^((ar10_p^ar9_p)&ar8_p);b1 mj10R_n=(ar10_n&ar9_n)^((ar10_n^ar9_n)&ar8_n);sub_s1_u31(op->_i,1,sp->s1_el14,ch14L_p^ch14L_n,_P26(a));sub_s1_u31(op->_h,1,sp->s1_er14,ch14R_p^ch14R_n,_P26(b));sub_s0_u31(op->_xv,1,sp->s0_al10,mj10L_p^mj10L_n,_P26(c));sub_s0_u31(op->_xw,1,sp->s0_ar10,mj10R_p^mj10R_n,_P26(d));sub_s1_u31(op->_O,d_el13,sp->s1_el13,0,_P26(e));sub_s1_u31(op->_I,d_er13,sp->s1_er13,0,_P26(f));sub_s0_u31(op->_N,d_al9,sp->s0_al9,1,_P26(g));sub_s0_u31(op->_M,d_ar9,sp->s0_ar9,1,_P26(h));{b1 r_flip31=d_ar9^d_al9^d_t13R^d_t13L;b1 tr_6,tr_7,tr_8,tr_9,tr_10,tr_11,tr_12,tr_13,tr_14,tr_15,tr_16,tr_17,tr_18,tr_19,tr_20,tr_21,tr_22,tr_23,tr_24,tr_25,tr_26,tr_27,tr_28,tr_29,tr_30,tr_31;b1 c1p=0,c1n=0;_RS(c1,((b1)((op->rhs14>>6)&1)),d_er12&(b1)!((b1)((sp->_v>>6)&1)),d_er12&((b1)((sp->_v>>6)&1)),tr_6)_RC(c1,((b1)((op->rhs14>>7)&1)),tr_7)_RC(c1,((b1)((op->rhs14>>8)&1)),tr_8)_RS(c1,((b1)((op->rhs14>>9)&1)),d_al8&(b1)!((b1)((sp->_K>>9)&1)),d_al8&((b1)((sp->_K>>9)&1)),tr_9)_RC(c1,((b1)((op->rhs14>>10)&1)),tr_10)_RC(c1,((b1)((op->rhs14>>11)&1)),tr_11)_RC(c1,((b1)((op->rhs14>>12)&1)),tr_12)_RC(c1,((b1)((op->rhs14>>13)&1)),tr_13)_RC(c1,((b1)((op->rhs14>>14)&1)),tr_14)_RC(c1,((b1)((op->rhs14>>15)&1)),tr_15)_RC(c1,((b1)((op->rhs14>>16)&1)),tr_16)_RC(c1,((b1)((op->rhs14>>17)&1)),tr_17)_RS(c1,((b1)((op->rhs14>>18)&1)),d_al8&(b1)!((b1)((sp->_K>>18)&1)),d_al8&((b1)((sp->_K>>18)&1)),tr_18)_RC(c1,((b1)((op->rhs14>>19)&1)),tr_19)_RS(c1,((b1)((op->rhs14>>20)&1)),d_er12&(b1)!((b1)((sp->_v>>20)&1)),d_er12&((b1)((sp->_v>>20)&1)),tr_20)_RC(c1,((b1)((op->rhs14>>21)&1)),tr_21)_RC(c1,((b1)((op->rhs14>>22)&1)),tr_22)_RC(c1,((b1)((op->rhs14>>23)&1)),tr_23)_RC(c1,((b1)((op->rhs14>>24)&1)),tr_24)_RS(c1,((b1)((op->rhs14>>25)&1)),d_er12&(b1)!((b1)((sp->_v>>25)&1)),d_er12&((b1)((sp->_v>>25)&1)),tr_25)_RC(c1,((b1)((op->rhs14>>26)&1)),tr_26)_RC(c1,((b1)((op->rhs14>>27)&1)),tr_27)_RC(c1,((b1)((op->rhs14>>28)&1)),tr_28)_RS(c1,((b1)((op->rhs14>>29)&1)),d_al8&(b1)!((b1)((sp->_K>>29)&1)),d_al8&((b1)((sp->_K>>29)&1)),tr_29)_RC(c1,((b1)((op->rhs14>>30)&1)),tr_30)tr_31=((b1)((op->rhs14>>31)&1))^c1p^c1n;b1 c2p=0,c2n=0;_RS(c2,tr_6,d_el12&((b1)((sp->_y>>6)&1)),d_el12&(b1)!((b1)((sp->_y>>6)&1)),_Z0.i6)_RC(c2,tr_7,_Z0.i7)_RC(c2,tr_8,_Z0.i8)_RS(c2,tr_9,d_ar8&((b1)((sp->_J>>9)&1)),d_ar8&(b1)!((b1)((sp->_J>>9)&1)),_Z0.i9)_RC(c2,tr_10,_Z0.i10)_RC(c2,tr_11,_Z0.i11)_RC(c2,tr_12,_Z0.i12)_RC(c2,tr_13,_Z0.i13)_RC(c2,tr_14,_Z0.i14)_RC(c2,tr_15,_Z0.i15)_RC(c2,tr_16,_Z0.i16)_RC(c2,tr_17,_Z0.i17)_RS(c2,tr_18,d_ar8&((b1)((sp->_J>>18)&1)),d_ar8&(b1)!((b1)((sp->_J>>18)&1)),_Z0.i18)_RC(c2,tr_19,_Z0.i19)_RS(c2,tr_20,d_el12&((b1)((sp->_y>>20)&1)),d_el12&(b1)!((b1)((sp->_y>>20)&1)),_Z0.i20)_RC(c2,tr_21,_Z0.i21)_RC(c2,tr_22,_Z0.i22)_RC(c2,tr_23,_Z0.i23)_RC(c2,tr_24,_Z0.i24)_RS(c2,tr_25,d_el12&((b1)((sp->_y>>25)&1)),d_el12&(b1)!((b1)((sp->_y>>25)&1)),_Z0.i25)_RC(c2,tr_26,_Z0.i26)_RC(c2,tr_27,_Z0.i27)_RC(c2,tr_28,_Z0.i28)_RS(c2,tr_29,d_ar8&((b1)((sp->_J>>29)&1)),d_ar8&(b1)!((b1)((sp->_J>>29)&1)),_Z0.i29)_RC(c2,tr_30,_Z0.i30)_Z0.i31=tr_31^c2p^c2n^r_flip31;}_LB20(j,op->_e)_L5(j,hp->_e);_LB20(k,op->_b)_L5(k,hp->_b);_LB20(l,op->_d)_L5(l,hp->_d);_LB20(m,op->_a)_L5(m,hp->_a);_LB20(n,op->_k)_L5(n,hp->_k);_LB20(o,op->_g)_L5(o,hp->_g);_LB20(p,op->_j)_L5(p,hp->_j);_LB20(q,op->_f)_L5(q,hp->_f);_LB20(r,op->AR8)_Z0.r26=(b1)((hp->AR8>>0)&1);_Z0.r27=(b1)((hp->AR8>>1)&1);_Z0.r28=(b1)((hp->AR8>>2)&1);_Z0.r29=(b1)((hp->AR8>>3)&1);_Z0.r30=(b1)((hp->AR8>>4)&1);_LB20(s,op->AL8)_Z0.s26=(b1)((hp->AL8>>0)&1);_Z0.s27=(b1)((hp->AL8>>1)&1);_Z0.s28=(b1)((hp->AL8>>2)&1);_Z0.s29=(b1)((hp->AL8>>3)&1);_Z0.s30=(b1)((hp->AL8>>4)&1);_LB20(t,op->ER12)_Z0.t26=(b1)((hp->ER12>>0)&1);_Z0.t27=(b1)((hp->ER12>>1)&1);_Z0.t28=(b1)((hp->ER12>>2)&1);_Z0.t29=(b1)((hp->ER12>>3)&1);_Z0.t30=(b1)((hp->ER12>>4)&1);_LB20(u,op->EL12)_Z0.u26=(b1)((hp->EL12>>0)&1);_Z0.u27=(b1)((hp->EL12>>1)&1);_Z0.u28=(b1)((hp->EL12>>2)&1);_Z0.u29=(b1)((hp->EL12>>3)&1);_Z0.u30=(b1)((hp->EL12>>4)&1);_LB20(v,op->dba1)_Z0.v26=(b1)((hp->dba1>>0)&1);_Z0.v27=(b1)((hp->dba1>>1)&1);_Z0.v28=(b1)((hp->dba1>>2)&1);_Z0.v29=(b1)((hp->dba1>>3)&1);_Z0.v30=(b1)((hp->dba1>>4)&1);_LB20(w,op->dba2)_Z0.w26=(b1)((hp->dba2>>0)&1);_Z0.w27=(b1)((hp->dba2>>1)&1);_Z0.w28=(b1)((hp->dba2>>2)&1);_Z0.w29=(b1)((hp->dba2>>3)&1);_Z0.w30=(b1)((hp->dba2>>4)&1);_LB20(x,op->_m)_L5(x,hp->_m);_LB20(y,op->_l)_L5(y,hp->_l);_Z0.j31=el13_n&el12_n;_Z0.k31=(b1)!el13_n;_Z0.l31=er13_n&er12_n;_Z0.m31=(b1)!er13_n;_Z0.n31=al9_n&al8_n;_Z0.o31=al9_n^al8_n;_Z0.p31=ar9_n&ar8_n;_Z0.q31=ar9_n^ar8_n;_Z0.r31=ar8_n;_Z0.s31=al8_n;_Z0.t31=er12_n;_Z0.u31=el12_n;b1 v31=_Z0.m31^_Z0.q31;b1 w31=_Z0.k31^_Z0.o31;b1 x31=ar8_n^al8_n^er12_n^el12_n;_Z0.v31=v31;_Z0.w31=w31;_Z0.x31=x31;_Z0.y31=x31^v31^w31^(ar8_n&v31)^(al8_n&w31)^(((b1)!er12_n)&_Z0.m31)^(((b1)!el12_n)&_Z0.k31);g_u31_hbits=(u16)((U)_Z0.j31|((U)_Z0.k31<<1)|((U)_Z0.l31<<2)|((U)_Z0.m31<<3)|((U)_Z0.n31<<4)|((U)_Z0.o31<<5)|((U)_Z0.p31<<6)|((U)_Z0.q31<<7)|((U)ar8_n<<8)|((U)al8_n<<9)|((U)er12_n<<10)|((U)el12_n<<11)|((U)d_el12<<12)|((U)d_er12<<13)|((U)d_al8<<14)|((U)d_ar8<<15));{U _r0=(op->rhs14&0x3Fu)|_PK26(i);g_r14_0=_r0;g_ce0r_full_0=(op->_I&0x3Fu)|_PK26(f);}}_a1 _2n _Y3;LN _a4 _1C(_a4){_a7 U M26=0x03FFFFFFu;_a7 _c*ol=&_Y4[4];_a7 _yw*hl=&_Y5[4];_a7 _c*o0=&_Y3.o0;if(!_0O){_Z1._i=ol->_i;_Z1._h=ol->_h;_Z1._xv=ol->_xv;_Z1._xw=ol->_xw;_Z1._O=ol->_O;_Z1._I=ol->_I;_Z1._N=ol->_N;_Z1._M=ol->_M;_Z1._e=(o0->_e&M26)|((U)hl->_e<<26);_Z1._b=(o0->_b&M26)|((U)hl->_b<<26);_Z1._d=(o0->_d&M26)|((U)hl->_d<<26);_Z1._a=(o0->_a&M26)|((U)hl->_a<<26);_Z1._k=(o0->_k&M26)|((U)hl->_k<<26);_Z1._g=(o0->_g&M26)|((U)hl->_g<<26);_Z1._j=(o0->_j&M26)|((U)hl->_j<<26);_Z1._f=(o0->_f&M26)|((U)hl->_f<<26);_Z1.AR8=(o0->AR8&M26)|((U)hl->AR8<<26);_Z1.AL8=(o0->AL8&M26)|((U)hl->AL8<<26);_Z1.ER12=(o0->ER12&M26)|((U)hl->ER12<<26);_Z1.EL12=(o0->EL12&M26)|((U)hl->EL12<<26);}else{_a7 U M5=0x1Fu;U hb=(U)g_u31_hbits;_Z1._i=pack_w15_u31_ab0(ol->_i);_Z1._h=pack_w15_u31_ab1(ol->_h);_Z1._xv=pack_w15_u31_t11l(ol->_xv);_Z1._xw=pack_w15_u31_t11r(ol->_xw);_Z1._O=pack_w15_u31_ce0l(ol->_O);_Z1._I=pack_w15_u31_ce0r(ol->_I);_Z1._N=pack_w15_u31_ct0l(ol->_N);_Z1._M=pack_w15_u31_ct0r(ol->_M);_Z1._e=(o0->_e&M26)|(((U)hl->_e&M5)<<26)|(((hb>>0)&1)<<31);_Z1._b=(o0->_b&M26)|(((U)hl->_b&M5)<<26)|(((hb>>1)&1)<<31);_Z1._d=(o0->_d&M26)|(((U)hl->_d&M5)<<26)|(((hb>>2)&1)<<31);_Z1._a=(o0->_a&M26)|(((U)hl->_a&M5)<<26)|(((hb>>3)&1)<<31);_Z1._k=(o0->_k&M26)|(((U)hl->_k&M5)<<26)|(((hb>>4)&1)<<31);_Z1._g=(o0->_g&M26)|(((U)hl->_g&M5)<<26)|(((hb>>5)&1)<<31);_Z1._j=(o0->_j&M26)|(((U)hl->_j&M5)<<26)|(((hb>>6)&1)<<31);_Z1._f=(o0->_f&M26)|(((U)hl->_f&M5)<<26)|(((hb>>7)&1)<<31);_Z1.AR8=(o0->AR8&M26)|(((U)hl->AR8&M5)<<26)|(((hb>>8)&1)<<31);_Z1.AL8=(o0->AL8&M26)|(((U)hl->AL8&M5)<<26)|(((hb>>9)&1)<<31);_Z1.ER12=(o0->ER12&M26)|(((U)hl->ER12&M5)<<26)|(((hb>>10)&1)<<31);_Z1.EL12=(o0->EL12&M26)|(((U)hl->EL12&M5)<<26)|(((hb>>11)&1)<<31);}_Z1.dba1=0;_Z1.dba2=0;_Z1._m=0;_Z1._l=0;}
LN void p1_run_u4_tree(_2n*ctx,u32*blk_eq14){_Y4[0]=ctx->o0;_Y5[0]=ctx->h0;_Y6[0]=ctx->s0;g_cur_t4=ctx->t4;_L0=*blk_eq14;_K3=0u;for(u32 uw=0u;uw<16u&&!_Zh&&!_xi;uw++){if(uw==0u){_Y4[4]=ctx->o0;_Y5[4]=ctx->h0;_Y6[4]=ctx->s0;}else u4_eval_hi6(ctx,uw,&_Y4[4],&_Y5[4],&_Y6[4]);_Z2=_Y4[4];g_w15_h=_Y5[4];for(u32 u4=0u;u4<2u&&!_Zh&&!_xi;u4++){_M1=0u;_K3=0u;g_cur_uw=uw|(u4<<4u);_0O=(b1)u4;if(u4==0u)w15_b1_load(&_Y4[4],&_Y5[4]);else u4_eval_u31(ctx,&_Y4[4],&_Y5[4],&_Y6[4]);_yx=0;_yy=0;_C=0;_x4=0;_yN=0;_yX=0;_yz=0;_o=0;_2l(g_r14_0);p1_w15_flat();}}*blk_eq14=_L0;}
LN u32 phase1_run_window(void){g_store_cnt=0u;
#if R41_K32_MODE
g_evict_cnt=0u;
#endif
const u32 A17=RING_CA+_x2,E17=RING_CE+_x2;const u32 KW17L=_y9[17]+_x2,KW17R=_y9[17]+(_x2+B31_DK);const u32 KW16L=_y9[16]+_y6,KW16R=_y9[16]+(_y6+_xI);_2j[0]=0u;_2j[1]=0u;_xX=0u;_Zh=0;_xZ=0u;_0A=P1_CAP_DFS_BLK;_Zv=0u;_ZB=0u;_Zw=0u;for(u32 _q=0u;_q<16u;_q++){_Zt[_q]=0u;_Zu[_q]=0u;}for(u32 blk=0u;blk<P1_WIN_BLOCKS&&!_Zh;blk++){u32 blk_eq14=0u;_K6=0u;r41_ring64x64_init_blk();for(u32 oi=0u;oi<P1_OI_PER_BLK&&!_Zh&&!_xi&&blk_eq14<P1_CAP_EQ14_BLK;oi++){u32 t4=0u;_2a();g_cur_kz0=g_kz0;g_cur_kz1=g_kz1;g_cur_kz2=g_kz2;g_cur_kz3=g_kz3;u32 u0,u1,u2,u3,u4_base,u5;_1D(g_kz0,g_kz1,g_kz2,g_kz3,&u0,&u1,&u2,&u3,&u4_base,&u5);u32 A16=(u0&~(CORE_XA|CG_MASK_U0))|(RING_APM|CG_VAL_U0);u32 d_base=u1&~(_0n|CG_MASK_U1);u32 AL15=d_base|CORE_A1_19|_0q,AR15=d_base|CORE_A2_19|_0q;u32 g_base=u2&~(_yr|CG_MASK_U2);u32 EL16=g_base|_0u|_0p,ER16=g_base|_0t|_0p;u32 h_base=u3&~(_0m|CG_MASK_U3);u32 EL15=h_base|CORE_E1_19|_0o,ER15=h_base|CORE_E2_19|_0o;u32 AL14=(u5&~CG_MASK_U5)|CG_VAL_U5,AR14=AL14^B31_DK;u32 a17s=A17-S0(A16);u32 _1=a17s-MAJ(A16,AL15,AL14),_0=a17s-MAJ(A16,AR15,AR14);u32 AL13=E17-_1,AR13=E17-_0;u32 _Z=A16-(S0(AL15)+MAJ(AL15,AL14,AL13));u32 _Y=A16-(S0(AR15)+MAJ(AR15,AR14,AR13));u32 AL12=EL16-_Z,AR12=ER16-_Y;u32 _X=AL15-(S0(AL14)+MAJ(AL14,AL13,AL12));u32 _4=AR15-(S0(AR14)+MAJ(AR14,AR13,AR12));u32 AL11=EL15-_X,AR11=ER15-_4;_2n*ctx_p=&_Y3;ctx_p->c_el13=_1-S1(EL16)-KW17L;ctx_p->c_er13=_0-S1(ER16)-KW17R;ctx_p->c_el12=_Z-S1(EL15)-KW16L;ctx_p->c_er12=_Y-S1(ER15)-KW16R;ctx_p->_G=AL14-(S0(AL13)+MAJ(AL13,AL12,AL11));ctx_p->_E=AR14-(S0(AR13)+MAJ(AR13,AR12,AR11));ctx_p->c_el11b=_X-_y9[15];ctx_p->c_er11b=_4-(_y9[15]+RING_DW15);ctx_p->EL16=EL16;ctx_p->ER16=ER16;ctx_p->EL15=EL15;ctx_p->ER15=ER15;ctx_p->AL13=AL13;ctx_p->AR13=AR13;ctx_p->AL12=AL12;ctx_p->AR12=AR12;ctx_p->AL11=AL11;ctx_p->AR11=AR11;ctx_p->AL14=AL14;ctx_p->AR14=AR14;ctx_p->u4_clr=u4_base&~(CG_MASK_U4|0xbc000000u);ctx_p->t4=t4;u4_eval_full_0(ctx_p);p1_run_u4_tree(ctx_p,&blk_eq14);}}return _xZ;}LN void _xW(_yk*st,u32 w14,u32 w13,u8 d12_id){if(_xZ||_xi||_Zh||st->n_f13>=P1_CAP_F13)return;u16 _full_id=(u16)(((u32)d12_id<<8u)|(u32)st->d13_id);f13_surv_t sv;sv.AL9=st->AL9;sv.AR9=st->AR9;sv.AL8=st->AL8;sv.AR8=st->AR8;sv.AL7=st->AL7;sv.AR7=st->AR7;sv.EL12=st->EL12;sv.ER12=st->ER12;sv.EL11=st->EL11;sv.ER11=st->ER11;sv._yD=st->_yD;sv._yE=st->_yE;sv._yQ=st->_yQ;sv._yR=st->_yR;sv._xv=st->_xv;sv._xw=st->_xw;sv._yB=st->_yB;sv._yC=st->_yC;sv.T1_9_Lb=st->fT1_9_Lb;sv.T1_9_Rb=st->fT1_9_Rb;sv.CE9_Lb=st->fCE9_Lb;sv.CE9_Rb=st->fCE9_Rb;sv.EL10_b=st->EL10_b;sv.ER10_b=st->ER10_b;sv.w15=st->w15;sv.w14=w14;sv.w13=w13;sv.t4=st->t4;sv.kz0=g_cur_kz0;sv.kz1=g_cur_kz1;sv.kz2=g_cur_kz2;sv.kz3=g_cur_kz3;sv.s_ctr0=_1r;sv.s_ctr1=_1q;sv.s_ctr2=_1p;sv.s_age=(u16)_00;sv.uw=(u8)st->uw;sv.d13_id=_full_id;sv.d15_id=_xX;st->n_f13++;_Zs=sv;_1L(g_coin4^_Zs.kz0,g_coin5^_Zs.kz1,g_coin6^_Zs.kz2,g_coin7^_Zs.kz3^((u32)_Zs.uw<<20u)^((u32)_Zs.d13_id<<8u)^((u32)_Zs.d15_id<<31u)^0x42690001u);_Zs.t4=g_kz0;R41_F14_CLOSE_HOOK(_Zs);
#if R41_K32_MODE
for(u32 _di=0u;_di<16u&&!_xi&&!_Zh;_di++){_yT=(u8)(((u32)sv.d15_id<<4u)|_di);if(_12()){_xZ=1u;_Zh=1;return;}}
#else
for(u32 _di=0u;_di<8u&&!_xi&&!_Zh;_di++){_yT=(u8)(((u32)sv.d15_id<<3u)|_di);if(_12()){_xZ=1u;_Zh=1;return;}}
#endif
}
#if R41_D12_4X
AI b1 GX(b1 a,b1 b){Y(b1)(a^b);} AI b1 GA(b1 a,b1 b){Y(b1)(a&b);} AI b1 GO(b1 a,b1 b){Y(b1)(a|b);} AI b1 GN(b1 a){Y(b1)!a;}
AI void bs_sub0(b1 x,b1 y,b1 *bo,b1 *d){*d=GX(x,y);*bo=GA(GN(x),y);}
AI void bs_sub1(b1 x,b1 y,b1 *bi,b1 *d){b1 t=GX(x,y);*d=GX(t,*bi);*bi=GX(y,GA(GN(t),GX(y,*bi)));}
AI void bs_add1(b1 x,b1 y,b1 *ci,b1 *s){b1 t=GX(x,y);*s=GX(t,*ci);*ci=GX(x,GA(t,GX(x,*ci)));}
static void f13_rebuild_hi_y7(void){
_yk *reb_st=&g_f14_st; _a7 _c *reb_eo=&_Z1;
U reb_bh=(reb_st->d13_id>>11u)&1u, reb_md=(reb_st->d13_id>>5u)&7u;
U reb_os=_xJ(reb_md)<<21, reb_bd=reb_bh?0x00088000u:0u;
U reb_If=(reb_eo->_I-reb_os)+reb_bd, reb_rh=((g_r14_0+(reb_st->dw13-_L2))-reb_os)+reb_bd;
U reb_e10l=reb_eo->_O-(reb_eo->_e^(reb_eo->_b&reb_st->EL11));
U reb_e10r=reb_If-(reb_eo->_d^(reb_eo->_a&reb_st->ER11));
U reb_yb=reb_eo->_N-(reb_eo->_k^(reb_eo->_g&reb_st->AL7));
U reb_yc=reb_eo->_M-(reb_eo->_j^(reb_eo->_f&reb_st->AR7));
reb_st->EL10_b=reb_e10l; reb_st->ER10_b=reb_e10r; reb_st->_yB=reb_yb; reb_st->_yC=reb_yc;
U reb_e10lm=reb_e10l+1u, reb_e10rm=reb_e10r+1u;
_Zg.ba1=reb_e10rm-reb_yc; _Zg.ba2=reb_e10lm-reb_yb; _Zg.be1=reb_e10rm; _Zg.be2=reb_e10lm; _Zg.nr=~reb_rh;
}
static void f13_ensure_lz0(_yk *st){
if(_xi||_Zh){_Zh=1;return;}
if(st->lazy_ok) return;
R41_RTICK(0);
if(!g_f13_uw_valid || g_f13_uw_cached != st->uw){
_a7 _2n*ctx=&_Y3; _a7 u4_s_t*slv=&_Y6[4];
u16 _s1l=(u16)slv->_y,_s1r=(u16)slv->_v,_s0l=(u16)slv->_K,_s0r=(u16)slv->_J;
if(st->uw>=16){U _hb=(U)g_u31_hbits;_s1l^=(u16)(((_hb>>12)&1)<<6);_s1r^=(u16)(((_hb>>13)&1)<<6);_s0l^=(u16)(((_hb>>14)&1)<<9);_s0r^=(u16)(((_hb>>15)&1)<<9);}
u16 _t13L=(u16)((u16)ctx->el13_0-(u16)ctx->al9_0),_t13R=(u16)((u16)ctx->er13_0-(u16)ctx->ar9_0);
u16 _t12L=(u16)((u16)ctx->el12_0-(u16)ctx->al8_0),_t12R=(u16)((u16)ctx->er12_0-(u16)ctx->ar8_0);
g_f13_uw_t9L=(u16)((u16)ctx->al9_0-_s0l); g_f13_uw_t9R=(u16)((u16)ctx->ar9_0-_s0r);
g_f13_uw_ce9L=(u16)(_t13L-_s1l-(u16)_a0[13]); g_f13_uw_ce9R=(u16)(_t13R-_s1r-(u16)_a0[13]);
g_f13_uw_da8=(u16)((u16)ctx->ar8_0-(u16)ctx->al8_0); g_f13_uw_dt12=(u16)(_t12R-_t12L);
g_f13_uw_cached=st->uw;g_f13_uw_valid=1u;
}
U _bhf=(st->d13_id>>11u)&1u; U is_p=((st->d13_id>>2u)^_bhf)&1u;
st->fT1_9_Lb=(U)g_f13_uw_t9L; st->fT1_9_Rb=(U)g_f13_uw_t9R;
st->fCE9_Lb=(U)g_f13_uw_ce9L; st->fCE9_Rb=(U)g_f13_uw_ce9R;
st->rhs13=(U)(u16)((g_f13_uw_da8-(u16)(S0(st->AR7)-S0(st->AL7)))-(g_f13_uw_dt12-(u16)(S1(st->ER11)-S1(st->EL11))-(u16)(is_p?_xY(6u):_xY(2u))));
st->haL=(u16)(st->AL8&st->AL7); st->hxL=(u16)(st->AL8^st->AL7);
st->haR=(u16)(st->AR8&st->AR7); st->hxR=(u16)(st->AR8^st->AR7);
st->hcL=(u16)(st->EL12&st->EL11); st->hmL=(u16)(~st->EL12);
st->hcR=(u16)(st->ER12&st->ER11); st->hmR=(u16)(~st->ER12);
st->fce1_sa16=(u16)((u16)g_f13_uw_ce9R-(u16)st->dw13-(u16)st->lo11_sh);
st->fce2_sa16=(u16)((u16)g_f13_uw_ce9L-(u16)st->lo11_sh);
st->fds_16=(u16)((u16)st->lo11_sh-st->sh_b);
st->lazy_ok=1;
}
AI void f13_bs_step_vals(const _yk *st,int b,b1 wb,f13_car_t *cr,
b1 *c0,b1 *c1,b1 *c2,b1 *c3,b1 *mb,b1 *mx,b1 *lb,b1 *lx,b1 *rb,b1 *re,b1 *cb,b1 *le,b1 *rh){
b1 el10,er10,al6,ar6,t9L,t9R,fce1,fce2,fca1,fca2;
if(b==0){
bs_sub0(BSB(st->EL10_b,0),wb,&cr->bel,&el10);bs_sub0(BSB(st->ER10_b,0),wb,&cr->ber,&er10);
bs_sub0(el10,BSB(st->_yB,0),&cr->bal,&al6);bs_sub0(er10,BSB(st->_yC,0),&cr->bar,&ar6);
}else{
bs_sub1(BSB(st->EL10_b,b),wb,&cr->bel,&el10);bs_sub1(BSB(st->ER10_b,b),wb,&cr->ber,&er10);
bs_sub1(el10,BSB(st->_yB,b),&cr->bal,&al6);bs_sub1(er10,BSB(st->_yC,b),&cr->bar,&ar6);
}
b1 mL=GX(BSB(st->haL,b),GA(BSB(st->hxL,b),al6)),mR=GX(BSB(st->haR,b),GA(BSB(st->hxR,b),ar6));
b1 cL=GX(BSB(st->hcL,b),GA(BSB(st->hmL,b),el10)),cR=GX(BSB(st->hcR,b),GA(BSB(st->hmR,b),er10));
if(b==0){
bs_sub0(BSB(st->fT1_9_Lb,0),mL,&cr->btL,&t9L);bs_sub0(BSB(st->fT1_9_Rb,0),mR,&cr->btR,&t9R);
bs_sub0(BSB(st->fce1_sa16,0),cR,&cr->bce1,&fce1);bs_sub0(BSB(st->fce2_sa16,0),cL,&cr->bce2,&fce2);
bs_sub0(fce1,t9R,&cr->bca1,&fca1);bs_sub0(fce2,t9L,&cr->bca2,&fca2);
}else{
bs_sub1(BSB(st->fT1_9_Lb,b),mL,&cr->btL,&t9L);bs_sub1(BSB(st->fT1_9_Rb,b),mR,&cr->btR,&t9R);
bs_sub1(BSB(st->fce1_sa16,b),cR,&cr->bce1,&fce1);bs_sub1(BSB(st->fce2_sa16,b),cL,&cr->bce2,&fce2);
bs_sub1(fce1,t9R,&cr->bca1,&fca1);bs_sub1(fce2,t9L,&cr->bca2,&fca2);
}
*c0=fca1;*c1=fca2;*c2=fce1;*c3=fce2;
b1 a7r=BSB(st->AR7,b),a7l=BSB(st->AL7,b),e11r=BSB(st->ER11,b),e11l=BSB(st->EL11,b);
*mb=GA(a7r,ar6);*mx=GX(a7r,ar6);*lb=GA(a7l,al6);*lx=GX(a7l,al6);
*rb=GA(e11r,er10);*re=GN(e11r);*cb=GA(e11l,el10);*le=GN(e11l);*rh=BSB(st->rhs13,b);
}
AI void bs_step_px(f13_px_t *dst,const f13_px_t *src,int neg,
b1 c0,b1 c1,b1 c2,b1 c3,b1 mb,b1 mx,b1 lb,b1 lx,b1 rb,b1 re,b1 cb,b1 le,b1 rh){
if(!src->ok){dst->ok=0;return;}
b1 d0=GX(c0,src->b0),d1=GX(c1,src->b1),d2=GX(c2,src->b2),d3=GX(c3,src->b3);
if(neg){d0=GN(d0);d1=GN(d1);d2=GN(d2);d3=GN(d3);}
b1 mR=GX(mb,GA(mx,d0)),mL=GX(lb,GA(lx,d1)),cR=GX(rb,GA(re,d2)),cL=GX(cb,GA(le,d3));
b1 x0=GX(mR,cL),s0=GX(x0,GN(mL)),t=GX(s0,GN(cR)),u=GX(t,GN(rh));
b1 ok=GN(GX(src->c0,u));dst->ok=ok;if(!ok)return;
if(neg){dst->b0=GO(GN(c0),src->b0);dst->b1=GO(GN(c1),src->b1);dst->b2=GO(GN(c2),src->b2);dst->b3=GO(GN(c3),src->b3);}
else   {dst->b0=GA(GN(c0),src->b0);dst->b1=GA(GN(c1),src->b1);dst->b2=GA(GN(c2),src->b2);dst->b3=GA(GN(c3),src->b3);}
b1 g0=GX(mR,GA(x0,GX(mR,GN(mL)))),g1=GX(s0,GA(GX(s0,GN(cR)),GX(s0,GN(rh))));
b1 x1=GX(g0,g1),sc=GX(x1,src->c0),cc2=GX(g0,GA(x1,GX(g0,src->c0)));
dst->c0=GX(src->c1,sc);b1 h1=GA(src->c1,sc),u2=GO(src->c2,h1);
dst->c1=GX(u2,cc2);dst->c2=GA(u2,cc2);
}
AI void bs_end_px(f13_px_t *p,int neg,
b1 c0,b1 c1,b1 c2,b1 c3,b1 mb,b1 mx,b1 lb,b1 lx,b1 rb,b1 re,b1 cb,b1 le,b1 rh){
if(!p->ok)return;
b1 d0=GX(c0,p->b0),d1=GX(c1,p->b1),d2=GX(c2,p->b2),d3=GX(c3,p->b3);
if(neg){d0=GN(d0);d1=GN(d1);d2=GN(d2);d3=GN(d3);}
b1 mR=GX(mb,GA(mx,d0)),mL=GX(lb,GA(lx,d1)),cR=GX(rb,GA(re,d2)),cL=GX(cb,GA(le,d3));
p->ok=GN(GX(p->c0,GX(GX(GX(mR,cL),GN(mL)),GX(GN(cR),GN(rh)))));
}

AI void f13_px_zero(f13_px_t *p){p->ok=0;p->b0=0;p->b1=0;p->b2=0;p->b3=0;p->c0=0;p->c1=0;p->c2=0;}
AI void f13_px_copy(f13_px_t *d,const f13_px_t *s){d->ok=s->ok;d->b0=s->b0;d->b1=s->b1;d->b2=s->b2;d->b3=s->b3;d->c0=s->c0;d->c1=s->c1;d->c2=s->c2;}
AI void f13_car_zero(f13_car_t *c){c->bel=0;c->ber=0;c->bal=0;c->bar=0;c->btL=0;c->btR=0;c->bce1=0;c->bce2=0;c->bca1=0;c->bca2=0;c->a0=0;c->a1=0;c->a2=0;c->a3=0;}
AI void f13_car_copy(f13_car_t *d,const f13_car_t *s){d->bel=s->bel;d->ber=s->ber;d->bal=s->bal;d->bar=s->bar;d->btL=s->btL;d->btR=s->btR;d->bce1=s->bce1;d->bce2=s->bce2;d->bca1=s->bca1;d->bca2=s->bca2;d->a0=s->a0;d->a1=s->a1;d->a2=s->a2;d->a3=s->a3;}
AI void f13_bs_zero(f13_bs_t *o){f13_car_zero(&o->cr);f13_px_zero(&o->p0);f13_px_zero(&o->p1);f13_px_zero(&o->p2);f13_px_zero(&o->p3);for(int _i=0;_i<8;_i++){f13_px_zero(&o->a[_i]);f13_px_zero(&o->d[_i]);}o->aa=0;o->ab=0;}
AI void f13_bs_copy(f13_bs_t *o,const f13_bs_t *s){f13_car_copy(&o->cr,&s->cr);f13_px_copy(&o->p0,&s->p0);f13_px_copy(&o->p1,&s->p1);f13_px_copy(&o->p2,&s->p2);f13_px_copy(&o->p3,&s->p3);for(int _i=0;_i<8;_i++){f13_px_copy(&o->a[_i],&s->a[_i]);f13_px_copy(&o->d[_i],&s->d[_i]);}o->aa=s->aa;o->ab=s->ab;}

static int f13_bs_adv(int b,b1 wb,const f13_bs_t *in,f13_bs_t *out){
if(_xi){_Zh=1;return 0;}
_yk *st=&g_f14_st;
if(b==0){
f13_ensure_lz0(st);
if(_xi){_Zh=1;return 0;}
f13_bs_zero(out);
b1 c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh;
f13_bs_step_vals(st,0,wb,&out->cr,&c0,&c1,&c2,&c3,&mb,&mx,&lb,&lx,&rb,&re,&cb,&le,&rh);
b1 p0_mR=GX(mb,GA(mx,GN(c0))),p0_mL=GX(lb,GA(lx,GN(c1))),p0_cR=GX(rb,GA(re,GN(c2))),p0_cL=GX(cb,GA(le,GN(c3)));
b1 p0_x0=GX(p0_mR,p0_cL),p0_s0=GX(p0_x0,GN(p0_mL)),p0_t=GX(p0_s0,GN(p0_cR)),p0_ok=GX(p0_t,GN(rh));
b1 p1_ok=GX(p0_ok,GX(GX(mx,lx),GX(re,le)));
if(!(p0_ok|p1_ok)) return 0;
out->p0.ok=p0_ok; out->p1.ok=p1_ok;
if(p0_ok){
b1 g0=GX(p0_mR,GA(p0_x0,GX(p0_mR,GN(p0_mL)))),g1=GX(p0_s0,GA(GX(p0_s0,GN(p0_cR)),GX(p0_s0,GN(rh))));
b1 sc=GN(GX(g0,g1)),cc2=GO(g0,g1);
out->p0.c0=GN(sc);out->p0.c1=GX(sc,cc2);out->p0.c2=GA(sc,cc2);
out->p0.b0=GN(c0);out->p0.b1=GN(c1);out->p0.b2=GN(c2);out->p0.b3=GN(c3);
}
if(p1_ok){
b1 qmR=GX(p0_mR,mx),qmL=GX(p0_mL,lx),qcR=GX(p0_cR,re),qcL=GX(p0_cL,le);
b1 qx0=GX(qmR,qcL),qs0=GX(qx0,GN(qmL));
b1 g0=GX(qmR,GA(qx0,GX(qmR,GN(qmL)))),g1=GX(qs0,GA(GX(qs0,GN(qcR)),GX(qs0,GN(rh))));
b1 sc=GN(GX(g0,g1)),cc2=GO(g0,g1);
out->p1.c0=GN(sc);out->p1.c1=GX(sc,cc2);out->p1.c2=GA(sc,cc2);
}
return 1;
}
f13_bs_copy(out,in);
b1 c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh;
f13_bs_step_vals(st,b,wb,&out->cr,&c0,&c1,&c2,&c3,&mb,&mx,&lb,&lx,&rb,&re,&cb,&le,&rh);
int alive=0;
if(b==1){
bs_step_px(&out->p0,&in->p0,0,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
bs_step_px(&out->p1,&in->p1,0,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
alive=out->p0.ok|out->p1.ok;
}else if(b==2){
if(st->is_b2){
bs_step_px(&out->p2,&in->p0,0,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
bs_step_px(&out->p3,&in->p1,0,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
bs_step_px(&out->p0,&in->p0,1,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
bs_step_px(&out->p1,&in->p1,1,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
}else{
bs_step_px(&out->p2,&in->p0,1,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
bs_step_px(&out->p3,&in->p1,1,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
bs_step_px(&out->p0,&in->p0,0,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
bs_step_px(&out->p1,&in->p1,0,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);
}
alive=out->p0.ok|out->p1.ok|out->p2.ok|out->p3.ok;
if(alive){
out->a[0]=out->d[0]=out->p0; out->a[1]=out->d[1]=out->p1;
out->a[2]=out->d[2]=out->p2; out->a[3]=out->d[3]=out->p3;
for(int j=4;j<8;j++){out->a[j].ok=0;out->d[j].ok=0;}
out->aa=1;out->ab=1;
}
}else{
b1 fdb=BSB(st->fds_16,b),bc0=c0,bc1=c1,bc2=c2,bc3=c3;
if(out->ab){bs_add1(c0,fdb,&out->cr.a0,&bc0);bs_add1(c1,fdb,&out->cr.a1,&bc1);bs_add1(c2,fdb,&out->cr.a2,&bc2);bs_add1(c3,fdb,&out->cr.a3,&bc3);}
if(b<=6){
if(out->aa){out->aa=0;for(int j=0;j<4;j++){bs_step_px(&out->a[j],&in->a[j],1,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);out->aa|=out->a[j].ok;}}
if(out->ab){out->ab=0;for(int j=0;j<4;j++){bs_step_px(&out->d[j],&in->d[j],1,bc0,bc1,bc2,bc3,mb,mx,lb,lx,rb,re,cb,le,rh);out->ab|=out->d[j].ok;}}
}else if(b==7){
if(out->aa){out->aa=0;for(int j=0;j<4;j++){bs_step_px(&out->a[j+4],&in->a[j],1,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);bs_step_px(&out->a[j],&in->a[j],0,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);out->aa|=out->a[j].ok|out->a[j+4].ok;}}
if(out->ab){out->ab=0;for(int j=0;j<4;j++){bs_step_px(&out->d[j+4],&in->d[j],1,bc0,bc1,bc2,bc3,mb,mx,lb,lx,rb,re,cb,le,rh);bs_step_px(&out->d[j],&in->d[j],0,bc0,bc1,bc2,bc3,mb,mx,lb,lx,rb,re,cb,le,rh);out->ab|=out->d[j].ok|out->d[j+4].ok;}}
}else if(b==8){
if(out->aa){out->aa=0;for(int j=0;j<8;j++){bs_step_px(&out->a[j],&in->a[j],0,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);out->aa|=out->a[j].ok;}}
if(out->ab){out->ab=0;for(int j=0;j<8;j++){bs_step_px(&out->d[j],&in->d[j],0,bc0,bc1,bc2,bc3,mb,mx,lb,lx,rb,re,cb,le,rh);out->ab|=out->d[j].ok;}}
}else if(b==9){
if(out->aa){out->aa=0;for(int j=0;j<8;j++){bs_step_px(&out->a[j],&in->a[j],(j&2)!=0,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);out->aa|=out->a[j].ok;}}
if(out->ab){out->ab=0;for(int j=0;j<8;j++){bs_step_px(&out->d[j],&in->d[j],(j&2)!=0,bc0,bc1,bc2,bc3,mb,mx,lb,lx,rb,re,cb,le,rh);out->ab|=out->d[j].ok;}}
}else{
if(out->aa){out->aa=0;for(int j=0;j<8;j++){bs_end_px(&out->a[j],1,c0,c1,c2,c3,mb,mx,lb,lx,rb,re,cb,le,rh);out->aa|=out->a[j].ok;}}
if(out->ab){out->ab=0;for(int j=0;j<8;j++){bs_end_px(&out->d[j],1,bc0,bc1,bc2,bc3,mb,mx,lb,lx,rb,re,cb,le,rh);out->ab|=out->d[j].ok;}}
}
alive=out->aa|out->ab;
}
return alive;
}
static void _1F_with_ok(U w14, U ok_ab){if(_xi||_Zh){_Zh=1;return;}
_yk *st=&g_f14_st;
if(_xZ||st->n_f13>=P1_CAP_F13||st->n_f14>=P1_CAP_F14_BLK||st->n_f14_oi>=P1_CAP_F14_OUTER) return;
U _bhf=(st->d13_id>>11u)&1u; U is_p=((st->d13_id>>2u)^_bhf)&1u;
b1 ok_a=(b1)(ok_ab&1u), ok_b=(b1)((ok_ab>>1u)&1u);
if(!(ok_a|ok_b)) return;
R41_F14_PASS_HOOK(st, w14, ok_a, ok_b);
R41_RTICK(1);
if(st->lazy_ok<2){_c eo_tmp;_1U(&_Y3,st->uw,&eo_tmp,&st->AL9,&st->AR9,&st->_yD,&st->_yE,&st->_yQ,&st->_yR);st->fT1_9_Lb=st->AL9-S0(st->AL8);st->fT1_9_Rb=st->AR9-S0(st->AR8);st->fCE9_Lb=st->_yD-S1(st->EL12)-_a0[13];st->fCE9_Rb=st->_yE-S1(st->ER12)-_a0[13];st->rhs13=((st->AR8-st->AL8)-(S0(st->AR7)-S0(st->AL7)))-((st->_yR-st->_yQ)-(S1(st->ER11)-S1(st->EL11))-(is_p?_xY(6u):_xY(2u)));st->lazy_ok=2;}
U EL10=st->EL10_b-w14,ER10=st->ER10_b-w14;U AL6=EL10-st->_yB,AR6=ER10-st->_yC;U T1_9_L=st->fT1_9_Lb-MAJ(st->AL8,st->AL7,AL6),T1_9_R=st->fT1_9_Rb-MAJ(st->AR8,st->AR7,AR6);U CE9_L=st->fCE9_Lb-CH(st->EL12,st->EL11,EL10),CE9_R=st->fCE9_Rb-CH(st->ER12,st->ER11,ER10);U fce1=CE9_R-st->dw13,fce2=CE9_L;U fca1=fce1-T1_9_R,fca2=fce2-T1_9_L;U mar_b=st->AR7&AR6,mar_x=st->AR7^AR6;U mal_b=st->AL7&AL6,mal_x=st->AL7^AL6;U cer_b=st->ER11&ER10,cer_e=~st->ER11;U cel_b=st->EL11&EL10,cel_e=~st->EL11;U r2=st->rhs13;U r_a0=r2,r_b0=r2+(_xY(is_p?6u:2u)-_xY(is_p?4u:0u));U r_a1=r2+(_xY(is_p?6u:2u)-_xY(is_p?5u:1u)),r_b1=r2+(_xY(is_p?6u:2u)-_xY(is_p?7u:3u));_a7 U gv[4]={F13_GRAY_G0,F13_GRAY_G1,F13_GRAY_G2,F13_GRAY_G3};_F(grp,2){if(grp==0?!ok_a:!ok_b)_a2;U wb=grp?(st->f13_base^_Y2):st->f13_base;U ra=grp?r_a1:r_a0,rb=grp?r_b1:r_b0;u8 ida=(u8)(is_p?(grp?5u:6u):(grp?1u:2u)),idb=(u8)(is_p?(grp?7u:4u):(grp?3u:0u));U xmid=_J3,xhi=(is_p^grp)?_J8:_K1;for(U idx=0;idx<16&&!_xZ&&!_xi&&!_Zh;idx++){U w0=wb;_F(b,4)if((idx>>b)&1)w0^=gv[b];U w1=w0^xmid,w2=w0^xhi;U mR,mL,cR,cL,lhs;mR=mar_b^(mar_x&(fca1-w0));mL=mal_b^(mal_x&(fca2-w0));cR=cer_b^(cer_e&(fce1-w0));cL=cel_b^(cel_e&(fce2-w0));lhs=(mR+cL)-(mL+cR);if(lhs==ra)_xW(st,w14,w0,ida);if(lhs==rb)_xW(st,w14,w0,idb);mR=mar_b^(mar_x&(fca1-w1));mL=mal_b^(mal_x&(fca2-w1));cR=cer_b^(cer_e&(fce1-w1));cL=cel_b^(cel_e&(fce2-w1));lhs=(mR+cL)-(mL+cR);if(lhs==ra)_xW(st,w14,w1,ida);if(lhs==rb)_xW(st,w14,w1,idb);mR=mar_b^(mar_x&(fca1-w2));mL=mal_b^(mal_x&(fca2-w2));cR=cer_b^(cer_e&(fce1-w2));cL=cel_b^(cel_e&(fce2-w2));lhs=(mR+cL)-(mL+cR);if(lhs==rb)_xW(st,w14,w2,idb);}}
}
#endif
LN U _y7(U w15,U t4,U sh_mask){if(_xi||_Zh)Y _2j[0]+_2j[1];R41_P1_W15_EQ14_HOOK(w15,sh_mask);U _id=sh_mask&31u,_mid=(U)_yS&7u,v76_bh=(U)g_cur_b21;U _dw13=_yH(_id|(v76_bh<<5u));U _f13_base=cur_f13_base_k(_id|(v76_bh<<5u));U _is_b2=((_id>>3)^(_id>>4))&1;U _lo11_sh=((_f13_base^(_is_b2<<2))-_0L)&0x7FFu;u16 _sh_b=(u16)((((_f13_base^_Y2)^(_is_b2<<2))-_0L)&0x7FFu);_a7 _c*eo=&_Z1;U _I11=eo->_I&0x7FFu;U rhs14_11=(g_r14_0+(_dw13-_L2))&0x7FFu;U EL11=eo->_i-w15,ER11=(eo->_h+(_xX?_0K:0u))-w15;U EL10_b11=(eo->_O-(eo->_e^(eo->_b&EL11)))&0x7FFu;U ER10_b11=(_I11-(eo->_d^(eo->_a&ER11)))&0x7FFu;U AL7=EL11-eo->_xv,AR7=ER11-eo->_xw;U _yB11=(eo->_N-(eo->_k^(eo->_g&AL7)))&0x7FFu;U _yC11=(eo->_M-(eo->_j^(eo->_f&AR7)))&0x7FFu;U EL10_bm11=(EL10_b11+1u)&0x7FFu,ER10_bm11=(ER10_b11+1u)&0x7FFu;U EL10_b=EL10_b11,ER10_b=ER10_b11,_yB=_yB11,_yC=_yC11;U EL10_bm=EL10_bm11,ER10_bm=ER10_bm11,rhs14=rhs14_11;U blk_rem=(_K6<P1_CAP_F14_BLK)?(P1_CAP_F14_BLK-_K6):0u;U oi_rem=(_K3<P1_CAP_F14_OUTER)?(P1_CAP_F14_OUTER-_K3):0u;U r14_cap=(blk_rem<oi_rem)?blk_rem:oi_rem;if(P1_OUT_CAP_R14<r14_cap)r14_cap=P1_OUT_CAP_R14;U _d15i=(U)(_xX&1);if(r14_cap!=0&&_2j[_d15i]<P1_CAP_F13){_yk*st=&g_f14_st;st->AL8=eo->AL8;st->AR8=eo->AR8;st->AL7=AL7;st->AR7=AR7;st->EL12=eo->EL12;st->ER12=eo->ER12;st->EL11=EL11;st->ER11=ER11;st->_xv=eo->_xv;st->_xw=eo->_xw;st->_yB=_yB;st->_yC=_yC;st->EL10_b=EL10_b;st->ER10_b=ER10_b;st->w15=w15;st->t4=t4;st->dw13=_dw13;st->f13_base=_f13_base;st->lo11_sh=_lo11_sh;st->sh_b=_sh_b;st->is_b2=(u8)_is_b2;st->n_f13=_2j[_d15i];st->n_f14=_K6;st->n_f14_oi=_K3;st->cap_rem=r14_cap;st->uw=g_cur_uw;st->lazy_ok=0;st->d13_id=(u16)((v76_bh<<11u)|(_mid<<5u)|_id);lsbeq_t eq14_not={eo->AR8,AR7,eo->AL8,AL7,eo->ER12,ER11,eo->EL12,EL11,ER10_bm-_yC,EL10_bm-_yB,ER10_bm,EL10_bm,rhs14};(_a4)extract_f14_b1_7s(eq14_not,0u,r14_cap);_K3=st->n_f14_oi;_K6=st->n_f14;_2j[_d15i]=st->n_f13;_Zh=(b1)(_xZ||(_2j[0]>=P1_CAP_F13&&(!_xC||_2j[1]>=P1_CAP_F13)));}Y _2j[0]+_2j[1];}_a8 _bD{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8;}lo9_t;static U g_as_stop_t=0u;
static U r41_as_thr(U t){switch(t){case 1u:return 7075u;case 2u:return 7075u;case 3u:return 7075u;case 4u:return 7075u;case 5u:return 7075u;case 6u:return 7075u;case 7u:return 7075u;case 8u:return 7075u;case 9u:return 7075u;case 10u:return 7075u;case 11u:return 7075u;case 12u:return 7075u;case 13u:return 7075u;case 14u:return 7075u;case 15u:return 7075u;case 16u:return 7075u;case 17u:return 7075u;case 18u:return 7075u;case 19u:return 7050u;case 20u:return 7050u;case 21u:return 7050u;case 22u:return 7050u;case 23u:return 7050u;case 24u:return 7050u;case 25u:return 7050u;case 26u:return 7050u;case 27u:return 7050u;case 28u:return 7050u;case 29u:return 7050u;case 30u:return 7050u;case 31u:return 7025u;case 32u:return 7025u;case 33u:return 7025u;case 34u:return 7025u;case 35u:return 7025u;case 36u:return 7025u;case 37u:return 7000u;case 38u:return 7000u;case 39u:return 7000u;case 40u:return 7000u;case 41u:return 7000u;case 42u:return 6975u;case 43u:return 6975u;case 44u:return 6950u;case 45u:return 6950u;case 46u:return 6900u;case 47u:return 6850u;case 48u:return 6725u;case 49u:return 6600u;case 50u:return 6475u;case 51u:return 6325u;case 52u:return 6200u;case 53u:return 6075u;case 54u:return 5925u;case 55u:return 5800u;case 56u:return 5675u;case 57u:return 5550u;case 58u:return 5425u;case 59u:return 5275u;case 60u:return 5150u;case 61u:return 5025u;case 62u:return 4875u;case 63u:return 4750u;case 64u:return 4625u;case 65u:return 4500u;case 66u:return 4350u;case 67u:return 4225u;case 68u:return 4100u;case 69u:return 3975u;case 70u:return 3825u;case 71u:return 3700u;case 72u:return 3575u;case 73u:return 3425u;case 74u:return 3300u;case 75u:return 3175u;case 76u:return 3050u;case 77u:return 2900u;case 78u:return 2775u;case 79u:return 2650u;case 80u:return 2525u;case 81u:return 2375u;case 82u:return 2250u;case 83u:return 2125u;case 84u:return 2000u;case 85u:return 1850u;case 86u:return 1725u;case 87u:return 1600u;case 88u:return 1450u;case 89u:return 1325u;case 90u:return 1200u;case 91u:return 1075u;case 92u:return 925u;case 93u:return 800u;case 94u:return 675u;case 95u:return 550u;case 96u:return 400u;case 97u:return 275u;case 98u:return 150u;case 99u:return 0u;default:return 7169u;}}
static _a4 r41_as_out_lim(U t,u64*hi,u64*lo){switch(t){case 1u:*hi=0x0000000081d68c0bULL;*lo=0x279d18b94f2afeddULL;return;case 2u:*hi=0x000000008086cddcULL;*lo=0x7f2b9852f31c8dfbULL;return;case 3u:*hi=0x000000007f370fadULL;*lo=0xd6ba17ec970d4e13ULL;return;case 4u:*hi=0x000000007de7517fULL;*lo=0x2e4897863afe0e2cULL;return;case 5u:*hi=0x000000007c979350ULL;*lo=0x85d7171fdeef9d4aULL;return;case 6u:*hi=0x000000007b47d521ULL;*lo=0xdd6596b982e05d62ULL;return;case 7u:*hi=0x0000000079f816f3ULL;*lo=0x34f4165326d11d7bULL;return;case 8u:*hi=0x0000000078a858c4ULL;*lo=0x8c8295eccac2ac99ULL;return;case 9u:*hi=0x0000000077589a95ULL;*lo=0xe41115866eb36cb2ULL;return;case 10u:*hi=0x000000007608dc67ULL;*lo=0x3b9f952012a42ccaULL;return;case 11u:*hi=0x0000000074b91e38ULL;*lo=0x932e14b9b695bbe8ULL;return;case 12u:*hi=0x0000000073696009ULL;*lo=0xeabc94535a867c01ULL;return;case 13u:*hi=0x000000007219a1dbULL;*lo=0x424b13ecfe773c19ULL;return;case 14u:*hi=0x0000000070c9e3acULL;*lo=0x99d99386a268cb37ULL;return;case 15u:*hi=0x000000006f7a257dULL;*lo=0xf168132046598b50ULL;return;case 16u:*hi=0x000000006e2a674fULL;*lo=0x48f692b9ea4a4b68ULL;return;case 17u:*hi=0x000000006cdaa920ULL;*lo=0xa08512538e3bda86ULL;return;case 18u:*hi=0x000000006b8aeaf1ULL;*lo=0xf81391ed322c9a9fULL;return;case 19u:*hi=0x000000006a3b2cc3ULL;*lo=0x4fa21186d61d5ab7ULL;return;case 20u:*hi=0x0000000068eb6e94ULL;*lo=0xa73091207a0ee9d6ULL;return;case 21u:*hi=0x00000000679bb065ULL;*lo=0xfebf10ba1dffa9eeULL;return;case 22u:*hi=0x00000000664bf237ULL;*lo=0x564d9053c1f06a07ULL;return;case 23u:*hi=0x0000000064fc3408ULL;*lo=0xaddc0fed65e1f925ULL;return;case 24u:*hi=0x0000000063ac75daULL;*lo=0x056a8f8709d2b93dULL;return;case 25u:*hi=0x00000000625cb7abULL;*lo=0x5cf90f20adc37956ULL;return;case 26u:*hi=0x00000000610cf97cULL;*lo=0xb4878eba51b4396eULL;return;case 27u:*hi=0x000000005fbd3b4eULL;*lo=0x0c160e53f5a5c88cULL;return;case 28u:*hi=0x000000005e6d7d1fULL;*lo=0x63a48ded999688a5ULL;return;case 29u:*hi=0x000000005d1dbef0ULL;*lo=0xbb330d873d8748bdULL;return;case 30u:*hi=0x000000005bce00c2ULL;*lo=0x12c18d20e178d7dbULL;return;case 31u:*hi=0x000000005a7e4293ULL;*lo=0x6a500cba856997f4ULL;return;case 32u:*hi=0x00000000592e8464ULL;*lo=0xc1de8c54295a580cULL;return;case 33u:*hi=0x0000000057dec636ULL;*lo=0x196d0bedcd4be72bULL;return;case 34u:*hi=0x00000000568f0807ULL;*lo=0x70fb8b87713ca743ULL;return;case 35u:*hi=0x00000000553f49d8ULL;*lo=0xc88a0b21152d675cULL;return;case 36u:*hi=0x0000000053ef8baaULL;*lo=0x20188abab91ef67aULL;return;case 37u:*hi=0x00000000529fcd7bULL;*lo=0x77a70a545d0fb692ULL;return;case 38u:*hi=0x0000000051500f4cULL;*lo=0xcf3589ee010076abULL;return;case 39u:*hi=0x000000005000511eULL;*lo=0x26c40987a4f205c9ULL;return;case 40u:*hi=0x000000004eb092efULL;*lo=0x7e52892148e2c5e1ULL;return;case 41u:*hi=0x000000004d60d4c0ULL;*lo=0xd5e108baecd385faULL;return;case 42u:*hi=0x000000004c111692ULL;*lo=0x2d6f885490c51518ULL;return;case 43u:*hi=0x000000004ac15863ULL;*lo=0x84fe07ee34b5d530ULL;return;case 44u:*hi=0x0000000049719a34ULL;*lo=0xdc8c8787d8a69549ULL;return;case 45u:*hi=0x000000004821dc06ULL;*lo=0x341b07217c982467ULL;return;case 46u:*hi=0x0000000046d21dd7ULL;*lo=0x8ba986bb2088e480ULL;return;case 47u:*hi=0x0000000045825fa8ULL;*lo=0xe3380654c479a498ULL;return;case 48u:*hi=0x000000004432a17aULL;*lo=0x3ac685ee686b33b6ULL;return;case 49u:*hi=0x0000000042e2e34bULL;*lo=0x925505880c5bf3cfULL;return;case 50u:*hi=0x000000004193251cULL;*lo=0xe9e38521b04cb3e7ULL;return;case 51u:*hi=0x00000000404366eeULL;*lo=0x417204bb543d7400ULL;return;case 52u:*hi=0x000000003ef3a8bfULL;*lo=0x99008454f82f031eULL;return;case 53u:*hi=0x000000003da3ea90ULL;*lo=0xf08f03ee9c1fc336ULL;return;case 54u:*hi=0x000000003c542c62ULL;*lo=0x481d83884010834fULL;return;case 55u:*hi=0x000000003b046e33ULL;*lo=0x9fac0321e402126dULL;return;case 56u:*hi=0x0000000039b4b004ULL;*lo=0xf73a82bb87f2d286ULL;return;case 57u:*hi=0x000000003864f1d6ULL;*lo=0x4ec902552be3929eULL;return;case 58u:*hi=0x00000000371533a7ULL;*lo=0xa65781eecfd521bcULL;return;case 59u:*hi=0x0000000035c57578ULL;*lo=0xfde6018873c5e1d5ULL;return;case 60u:*hi=0x000000003475b74aULL;*lo=0x5574812217b6a1edULL;return;case 61u:*hi=0x000000003325f91bULL;*lo=0xad0300bbbba8310bULL;return;case 62u:*hi=0x0000000031d63aedULL;*lo=0x049180555f98f124ULL;return;case 63u:*hi=0x0000000030867cbeULL;*lo=0x5c1fffef0389b13cULL;return;case 64u:*hi=0x000000002f36be8fULL;*lo=0xb3ae7f88a77b405aULL;return;case 65u:*hi=0x000000002de70061ULL;*lo=0x0b3cff224b6c0073ULL;return;case 66u:*hi=0x000000002c974232ULL;*lo=0x62cb7ebbef5cc08bULL;return;case 67u:*hi=0x000000002b478403ULL;*lo=0xba59fe55934e4faaULL;return;case 68u:*hi=0x0000000029f7c5d5ULL;*lo=0x11e87def373f0fc2ULL;return;case 69u:*hi=0x0000000028a807a6ULL;*lo=0x6976fd88db2fcfdbULL;return;case 70u:*hi=0x0000000027584977ULL;*lo=0xc1057d227f215ef9ULL;return;case 71u:*hi=0x0000000026088b49ULL;*lo=0x1893fcbc23121f11ULL;return;case 72u:*hi=0x0000000024b8cd1aULL;*lo=0x70227c55c702df2aULL;return;case 73u:*hi=0x0000000023690eebULL;*lo=0xc7b0fbef6af39f42ULL;return;case 74u:*hi=0x00000000221950bdULL;*lo=0x1f3f7b890ee52e60ULL;return;case 75u:*hi=0x0000000020c9928eULL;*lo=0x76cdfb22b2d5ee79ULL;return;case 76u:*hi=0x000000001f79d45fULL;*lo=0xce5c7abc56c6ae91ULL;return;case 77u:*hi=0x000000001e2a1631ULL;*lo=0x25eafa55fab83dafULL;return;case 78u:*hi=0x000000001cda5802ULL;*lo=0x7d7979ef9ea8fdc8ULL;return;case 79u:*hi=0x000000001b8a99d3ULL;*lo=0xd507f9894299bde0ULL;return;case 80u:*hi=0x000000001a3adba5ULL;*lo=0x2c967922e68b4cffULL;return;case 81u:*hi=0x0000000018eb1d76ULL;*lo=0x8424f8bc8a7c0d17ULL;return;case 82u:*hi=0x00000000179b5f47ULL;*lo=0xdbb378562e6ccd30ULL;return;case 83u:*hi=0x00000000164ba119ULL;*lo=0x3341f7efd25e5c4eULL;return;case 84u:*hi=0x0000000014fbe2eaULL;*lo=0x8ad07789764f1c66ULL;return;case 85u:*hi=0x0000000013ac24bbULL;*lo=0xe25ef7231a3fdc7fULL;return;case 86u:*hi=0x00000000125c668dULL;*lo=0x39ed76bcbe316b9dULL;return;case 87u:*hi=0x00000000110ca85eULL;*lo=0x917bf65662222bb5ULL;return;case 88u:*hi=0x000000000fbcea2fULL;*lo=0xe90a75f00612ebceULL;return;case 89u:*hi=0x000000000e6d2c01ULL;*lo=0x4098f589aa047aecULL;return;case 90u:*hi=0x000000000d1d6dd2ULL;*lo=0x982775234df53b04ULL;return;case 91u:*hi=0x000000000bcdafa3ULL;*lo=0xefb5f4bcf1e5fb1dULL;return;case 92u:*hi=0x000000000a7df175ULL;*lo=0x4744745695d78a3bULL;return;case 93u:*hi=0x00000000092e3346ULL;*lo=0x9ed2f3f039c84a54ULL;return;case 94u:*hi=0x0000000007de7517ULL;*lo=0xf6617389ddb90a6cULL;return;case 95u:*hi=0x00000000068eb6e9ULL;*lo=0x4deff32381aa998aULL;return;case 96u:*hi=0x00000000053ef8baULL;*lo=0xa57e72bd259b59a3ULL;return;case 97u:*hi=0x0000000003ef3a8bULL;*lo=0xfd0cf256c98c19bbULL;return;case 98u:*hi=0x00000000029f7c5dULL;*lo=0x549b71f06d7cd9d4ULL;return;case 99u:*hi=0x00000000014fbe2eULL;*lo=0xac29f18a116e68f2ULL;return;default:*hi=0ULL;*lo=0ULL;return;}}
LN U _2c(_a4){_a7 u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;g_as_stop_t=100u;for(U _t=1u;_t<=100u;_t++){u64 hi=0ULL,lo=0ULL;for(;hi<lim_hi||(hi==lim_hi&&lo<lim_lo);){(void)phase1_run_window();lo++;if(lo==0ULL)hi++;}
#if R41_K32_MODE
if(_t<100u&&(157u*g_c_hi_cnt+100u*(_yf-g_c_hi_cnt))>=r41_as_thr(_t)){g_as_stop_t=_t;break;}
#else
if(_t<100u&&_yf>=r41_as_thr(_t)){g_as_stop_t=_t;break;}
#endif
}if(g_as_stop_t>=100u||_yf==0u)Y 0u;phase1_sort_cores();oc_tape_build(g_c_A40,_yf);Y 1u;}
#if R41_USE_BATCHER
LN U p1_setup_replay_outer(U ctr0,U ctr1,U ctr2,u16 age,u8 wid,u16 d13_id,u8 uw,_a7 U wl[9],U target_a40){if(age>=R41_KREY_STRIDE)Y 0u;_W ks=_yO(g_coin0,g_coin1,g_coin2,g_coin3,g_coin4^ctr0,g_coin5^ctr1,g_coin6^ctr2,g_coin7);U kz0=0,kz1=0,kz2=0,kz3=0;for(U st=0;st<=(U)age&&st<R41_KREY_STRIDE;st++){kz0=_xs(&ks);kz1=_xs(&ks);kz2=_xs(&ks);kz3=_xs(&ks);}U u0,u1,u2,u3,u4_base,u5;_1D(kz0,kz1,kz2,kz3,&u0,&u1,&u2,&u3,&u4_base,&u5);U _id=(U)d13_id&31u,_mid=((U)d13_id>>5)&7u,_d12_id=((U)d13_id>>8)&7u,v76_bh=((U)d13_id>>11u)&1u,_b21_d=v76_bh?0x00088000u:0u;U dW14=_yt(_mid)-_b21_d,dW5=_0J(_mid)+_b21_d,dW12=_xY(_d12_id);U dW13=_yH(_id|(v76_bh<<5u)),_d15=_yb((U)((wid>>(R41_K32_MODE?4:3))&1)),dW11=_ys((U)(wid&(R41_K32_MODE?15u:7u)));U wl7=wl[0],wl8=wl[1],wl9=wl[2],wl10=wl[3],wl11=wl[4],wl12=wl[5],wl13=wl[6],wl14=wl[7],wl15=wl[8];U dW10=B31_DK-_x5(wl15,_d15);U dW9=_xI-_x5(wl14,dW14);U dW8=B31_DK-_xQ(wl9,dW9);U dW7=(0u-_xI)-_xQ(wl8,dW8);U A17=RING_CA+_x2,E17=RING_CE+_x2;U KW17L=_a0[17]+_x2,KW17R=_a0[17]+(_x2+B31_DK);U KW16L=_a0[16]+_y6,KW16R=_a0[16]+(_y6+_xI);U A16=(u0&~(CORE_XA|CG_MASK_U0))|(RING_APM|CG_VAL_U0);U d_base=u1&~(_0n|CG_MASK_U1);U AL15=d_base|CORE_A1_19|_0q,AR15=d_base|CORE_A2_19|_0q;U g_base=u2&~(_yr|CG_MASK_U2);U EL16=g_base|_0u|_0p,ER16=g_base|_0t|_0p;U h_base=u3&~(_0m|CG_MASK_U3);U EL15=h_base|CORE_E1_19|_0o,ER15=h_base|CORE_E2_19|_0o;U AL14=(u5&~CG_MASK_U5)|CG_VAL_U5,AR14=AL14^B31_DK;U a17s=A17-S0(A16);U _1=a17s-MAJ(A16,AL15,AL14),_0=a17s-MAJ(A16,AR15,AR14);U AL13=E17-_1,AR13=E17-_0;U _Z=A16-(S0(AL15)+MAJ(AL15,AL14,AL13)),_Y=A16-(S0(AR15)+MAJ(AR15,AR14,AR13));U AL12=EL16-_Z,AR12=ER16-_Y;U _X=AL15-(S0(AL14)+MAJ(AL14,AL13,AL12)),_4=AR15-(S0(AR14)+MAJ(AR14,AR13,AR12));U AL11=EL15-_X,AR11=ER15-_4;U c_el13=_1-S1(EL16)-KW17L,c_er13=_0-S1(ER16)-KW17R;U c_el12=_Z-S1(EL15)-KW16L,c_er12=_Y-S1(ER15)-KW16R;U _G=AL14-(S0(AL13)+MAJ(AL13,AL12,AL11)),_E=AR14-(S0(AR13)+MAJ(AR13,AR12,AR11));U c_el11b=_X-_a0[15],c_er11b=_4-(_a0[15]+_d15);U u4_clr=u4_base&~(CG_MASK_U4|0xbc000000u);U u4_bits=(((U)uw&1)<<26)|((((U)uw>>1)&1)<<27)|((((U)uw>>2)&1)<<28)|((((U)uw>>3)&1)<<29)|((((U)uw>>4)&1)<<31);U ER14=u4_clr|CG_VAL_U4|u4_bits,EL14=ER14^_0y;U EL13=c_el13-CH(EL16,EL15,EL14),ER13=c_er13-CH(ER16,ER15,ER14);U EL12=c_el12-CH(EL15,EL14,EL13),ER12=c_er12-CH(ER15,ER14,ER13);U AL10=EL14-_G,AR10=ER14-_E;U _yD=AL13-(S0(AL12)+MAJ(AL12,AL11,AL10)),_yE=AR13-(S0(AR12)+MAJ(AR12,AR11,AR10));_b5 U _yQ=AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)),_yR=AR12-(S0(AR11)+MAJ(AR11,AR10,AR9));_b6 U EL11=c_el11b-S1(EL14)-CH(EL14,EL13,EL12)-wl15;U ER11=c_er11b-S1(ER14)-CH(ER14,ER13,ER12)-wl15;U _xv=AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)),_xw=AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));U EL10=_G-S1(EL13)-CH(EL13,EL12,EL11)-_a0[14]-wl14;U ER10=_E-S1(ER13)-CH(ER13,ER12,ER11)-(_a0[14]+dW14)-wl14;U AL7=EL11-_xv,AR7=ER11-_xw;U _yB=AL10-S0(AL9)-MAJ(AL9,AL8,AL7),_yC=AR10-S0(AR9)-MAJ(AR9,AR8,AR7);U AL6=EL10-_yB,AR6=ER10-_yC;U T1_9_L=AL9-S0(AL8)-MAJ(AL8,AL7,AL6),T1_9_R=AR9-S0(AR8)-MAJ(AR8,AR7,AR6);U CE9_L=_yD-S1(EL12)-CH(EL12,EL11,EL10)-_a0[13];U CE9_R=_yE-S1(ER12)-CH(ER12,ER11,ER10)-_a0[13];U EL9=CE9_L-wl13,ER9=CE9_R-(wl13+dW13);U AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;U T1_8_L=AL8-S0(AL7)-MAJ(AL7,AL6,AL5),T1_8_R=AR8-S0(AR7)-MAJ(AR7,AR6,AR5);U CE8_L=_yQ-S1(EL11)-CH(EL11,EL10,EL9)-_a0[12];U CE8_R=_yR-S1(ER11)-CH(ER11,ER10,ER9)-_a0[12];U EL8=CE8_L-wl12,ER8=CE8_R-(wl12+dW12);U AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;if(AL4!=AR4)Y 0u;U T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4),T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AR4);U CE7_L=_xv-S1(EL10)-CH(EL10,EL9,EL8)-_a0[11];U CE7_R=_xw-S1(ER10)-CH(ER10,ER9,ER8)-_a0[11];U EL7=CE7_L-wl11,ER7=CE7_R-(wl11+dW11);U AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;if(AL3!=AR3)Y 0u;U T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,AL3),T1_6_R=AR6-S0(AR5)-MAJ(AR5,AR4,AL3);U CE6_L=_yB-S1(EL9)-CH(EL9,EL8,EL7)-_a0[10];U CE6_R=_yC-S1(ER9)-CH(ER9,ER8,ER7)-_a0[10];U EL6=CE6_L-wl10,ER6=CE6_R-(wl10+dW10);if((CE6_R-CE6_L-dW10)!=(T1_6_R-T1_6_L))Y 0u;U A2=EL6-T1_6_L;_cq _co U wr9=wl9+dW9,EL5=CE5_L-wl9,ER5=CE5_R-wr9;if((ER5-EL5)!=dW5)Y 0u;U T1_5_L=AL5-S0(AL4)-MAJ(AL4,AL3,A2),A1_s5=EL5-T1_5_L;_cs _cr U wr8=wl8+dW8;if((CE4_R-CE4_L)!=dW8)Y 0u;U E4=CE4_L-wl8;_cE _cD U wr7=wl7+dW7;if((CE3_R-CE3_L)!=dW7)Y 0u;U E3=CE3_L-wl7;_cO U w5=0x04084610u,w6=0x55555555u;U dW6_res=rhs7-(CH(ER5,E4,E3)-CH(EL5,E4,E3)),w6_R=w6+dW6_res;_cG _cK U cv1_0=0u;_yT=(u8)(wid&(R41_K32_MODE?15u:7u));if(!_yM(AL4,AL3,A2,A1_s5,E4,E3,E2,E1,w5,w6,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15,w5+dW5,w6_R,wr7,wr8,wr9,wl10+dW10,wl11+dW11,wl12+dW12,wl13+dW13,wl14+dW14,wl15+_d15,d13_id,&cv1_0))Y 0u;if(((cv1_0-_xA[0])-_a0[40])!=target_a40)Y 0u;_xM[0]=AL4;_xM[1]=AL3;_xM[2]=A2;_xM[3]=A1_s5;_xM[4]=E4;_xM[5]=E3;_xM[6]=E2;_xM[7]=E1;_xS[5]=w5;_xS[6]=w6;_F(i,9)_xS[7u+i]=wl[i];g_rep_wr7=wr7;g_rep_wr8=wr8;g_rep_wr9=wr9;_0R=d13_id;_1s=(u8)(wid&(R41_K32_MODE?15u:7u));_1t=(u8)((wid>>(R41_K32_MODE?4:3))&1);Y 1u;}
LN U _2f(blk16_t b0,state8_t cv1,U core_idx){if(core_idx>=_yf||core_idx>=R41_MAX_CORES)Y 0u;U a40_f=(cv1.w[0]-_xA[0])-_a0[40];if(a40_f!=g_c_A40[core_idx])Y 0u;
if(g_p2_n_replay>=R41_CAP_REPLAY_MACRO)return 0u;
g_p2_n_replay++;U ctr0,ctr1,ctr2,wl9[9];u16 age,d13_rep;u8 d11_id,uw_rep;U pw[13];pay_rd_w256(core_idx,pw);pay_unpack_52b(pw,&ctr0,&ctr1,&ctr2,&age,&d11_id,&d13_rep,&uw_rep,wl9);if(!p1_setup_replay_outer(ctr0,ctr1,ctr2,age,d11_id,d13_rep,uw_rep,wl9,a40_f))Y 0u;if(_1s!=(u8)(d11_id&(R41_K32_MODE?15u:7u))||_1t!=(u8)((d11_id>>(R41_K32_MODE?4:3))&1))Y 0u;U _d15_c=_yb((U)((d11_id>>(R41_K32_MODE?4:3))&1));U dW11_c=_ys((U)(d11_id&(R41_K32_MODE?15u:7u)));u16 d13_id=_0R;U v76_bh=((U)d13_id>>11u)&1u,_b21_d=v76_bh?0x00088000u:0u;U dw13=_yH(((U)d13_id&31u)|(v76_bh<<5u));U dW14=_yt((d13_id>>5)&7u)-_b21_d,dW5=_0J((d13_id>>5)&7u)+_b21_d;U dW12=_xY((d13_id>>8)&7u);
#if R41_D10_4X
U dW10=B31_DK-_x5(_xS[15],_d15_c);
#else
U dW10=RING_DW10;
#endif
U s5_0=_xM[0],s5_1=_xM[1],s5_2=_xM[2],s5_3=_xM[3];U s5_4=_xM[4],s5_5=_xM[5],s5_6=_xM[6],s5_7=_xM[7];U wl5=_xS[5],wl6=_xS[6];U a8=s5_0,a7=s5_1,a6=s5_2,a5=s5_3;U a4=s5_4-a8+S0(a7)+MAJ(a7,a6,a5);U a3=cv1.w[0],a2=cv1.w[1],a1=cv1.w[2];U e5=a1+a5-S0(a4)-MAJ(a4,a3,a2);U e6=a2+a6-S0(a5)-MAJ(a5,a4,a3);U d_w5=s5_7+CH(s5_4,s5_5,s5_6)-e5-CH(s5_4,s5_5,e6);U d_w6=s5_6-e6;U w5p=wl5+d_w5,w6p=wl6+d_w6;if(_xQ(w5p,dW5)!=(0u-dw13))Y 0u;U sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3];U se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];blk16_t ml,mr;
#define R41_BACK_STEP_P(rk, tgt) do { \
U t2=S0(sa)+MAJ(sa,sb,sc);U t1=(tgt)-t2;\
U wr=t1-sh-S1(se)-CH(se,sf,sg)-_a0[(rk)];\
ml.w[(rk)]=wr;mr.w[(rk)]=wr;\
_xd(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,_a0[(rk)]);\
}while(0)
R41_BACK_STEP_P(0,a4);R41_BACK_STEP_P(1,a5);R41_BACK_STEP_P(2,a6);R41_BACK_STEP_P(3,a7);R41_BACK_STEP_P(4,a8);
#undef R41_BACK_STEP_P
ml.w[5]=w5p;mr.w[5]=w5p+dW5;ml.w[6]=w6p;mr.w[6]=w6p;ml.w[7]=_xS[7];mr.w[7]=g_rep_wr7;ml.w[8]=_xS[8];mr.w[8]=g_rep_wr8;ml.w[9]=_xS[9];mr.w[9]=g_rep_wr9;ml.w[10]=_xS[10];mr.w[10]=ml.w[10]+dW10;ml.w[11]=_xS[11];mr.w[11]=ml.w[11]+dW11_c;ml.w[12]=_xS[12];mr.w[12]=ml.w[12]+dW12;ml.w[13]=_xS[13];mr.w[13]=ml.w[13]+dw13;ml.w[14]=_xS[14];mr.w[14]=ml.w[14]+dW14;ml.w[15]=_xS[15];mr.w[15]=ml.w[15]+_d15_c;U w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];if(_xQ(w16,_xI)!=(0u-_d15_c)||_x5(w16,_xI)!=(0u-dW11_c))Y 0u;if(_0z>=R41_CAP_F5_F16)Y 0u;_0z++;U aL=sa,bL=sb,cL=sc,dL=sd,eL=se,fL=sf,gL=sg,hL=sh;U aR=sa,bR=sb,cR=sc,dR=sd,eR=se,fR=sf,gR=sg,hR=sh;for(U rk=5;rk<16;rk++){_xd(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL,ml.w[rk],_a0[rk]);_xd(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR,mr.w[rk],_a0[rk]);}_xd(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL,w16,_a0[16]);_xd(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR,w16+_xI,_a0[16]);if(aL!=aR||(eL&_yr)!=_0u||(eR&_yr)!=_0t||(eL^eR)!=_yr)Y 0u;U t1_17L=hL+S1(eL)+CH(eL,fL,gL)+_a0[17];U t1_17R=hR+S1(eR)+CH(eR,fR,gR)+_a0[17]+B31_DK;U caL=t1_17L+S0(aL)+MAJ(aL,bL,cL),caR=t1_17R+S0(aR)+MAJ(aR,bR,cR);U ceL=dL+t1_17L,ceR=dR+t1_17R;if(caL!=caR||ceL!=ceR)Y 0u;U w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];if(_xQ(w17,B31_DK)!=(0u-_xI)||_x5(w17,B31_DK)!=(0u-dW12))Y 0u;if(((caL+w17)&CORE_XA)!=(aL&CORE_XA)||((ceL+w17)&CORE_ME4)!=CORE_VE4)Y 0u;
if(g_win_n_g1>=R41_CAP_G1)return 0u;
g_win_n_g1++;
state8_t hl=compress41_reg(cv1,ml),hr=compress41_reg(cv1,mr);
U diff=0;_F(i,8)diff|=(hl.w[i]^hr.w[i]);if(diff!=0)Y 0u;_F(i,16){_2p(&_0Q[4u*i],b0.w[i]);_2p(&_0P[4u*i],b0.w[i]);_2p(&_0Q[64u+4u*i],ml.w[i]);_2p(&_0P[64u+4u*i],mr.w[i]);}_0W=1;Y 1u;}LN U r41_eval_one_a40(blk16_t b0,U w15,state8_t*out_cv1){state8_t iv={{_xA[0],_xA[1],_xA[2],_xA[3],_xA[4],_xA[5],_xA[6],_xA[7]}};b0.w[15]=w15;
state8_t cv1=compress41_reg(iv,b0);
if(out_cv1)*out_cv1=cv1;
Y(cv1.w[0]-_xA[0])-_a0[40];}_a1 U g_oc_cur_w5=0u,g_oc_cur_w13=0u,g_oc_cur_c29=0u,g_oc_cur_w14=0u,g_oc_cur_sb_base=0u;
_a1 U g_p2_n_eval_macro=0u,_xU=0u,_xt=0u;
LN U r41_v710_oc_on_hit(U ci,U a40_full,U bi){(void)_yK;if(ci>=_yf||ci>=R41_MAX_CORES||_xT>=R41_CAP_A40||_Y1>=R41_CAP_A40||g_p2_n_eval_macro>=R41_CAP_EVAL_MACRO)Y 0u;U sb_abs=g_oc_cur_sb_base+(bi>>6u);U w15_v=_q4sb_to_w15lo(sb_abs)|((bi&63u)<<26u);_xT++;g_p2_n_eval_macro++;blk16_t b0;U w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15;r41v3_z16w14_init_b0(g_oc_cur_w5,g_oc_cur_w13,g_oc_cur_c29,g_oc_cur_w14,&w0,&w1,&w2,&w3,&w4,&w5,&w6,&w7,&w8,&w9,&w10,&w11,&w12,&w13,&w14,&w15);b0.w[0]=w0;b0.w[1]=w1;b0.w[2]=w2;b0.w[3]=w3;b0.w[4]=w4;b0.w[5]=w5;b0.w[6]=w6;b0.w[7]=w7;b0.w[8]=w8;b0.w[9]=w9;b0.w[10]=w10;b0.w[11]=w11;b0.w[12]=w12;b0.w[13]=w13;b0.w[14]=w14;b0.w[15]=w15_v;state8_t cv1;U a40_v=r41_eval_one_a40(b0,w15_v,&cv1);if(a40_v!=a40_full)Y 0u;_Y1++;Y _2f(b0,cv1,ci);}
LN U run_window_r41(_a4){U c26=_0U^_0h;U c28=_0T^_0i;U c29=_0G^_0r;U w14=_0S^__;__++;if(__==0u){_0r++;if(_0r==0u){_0i++;if(_0i==0u)_0h++;}}g_oc_cur_w5=c26;g_oc_cur_w13=c28;g_oc_cur_c29=c29;g_oc_cur_w14=w14;_q4bh_t bh;_q4sh_t sh;_q4gray_t gs;r41_v714_hoist_bh(c26,c28,c29,w14,&bh);_F(batch,R41_BATCHES_PER_OUTER){U sb_base=batch*R41_SUBS_PER_BATCH;g_oc_cur_sb_base=sb_base;_0z=0;g_win_n_g1=0;_Y1=0;_xT=0;U lfsr=1u;_F(s,R41_SUBS_PER_BATCH){U sb_abs=sb_base+s;U o64[64];r41_v714_eval64_wrap(&bh,sb_abs,&sh,&gs,o64);_F(qm,4u){oc_store_16_lanes(s,qm,o64+(qm<<4u));}lfsr=(lfsr>>1u)|(((lfsr^(lfsr>>1u))&1u)<<14u);}(_a4)lfsr;oc_partition();if(oc_scan_batch((U*)0,(U*)0,(U*)0))Y 1u;}Y 0u;}
#endif
LN U phase2_online_r41(_a4){u64 lim_hi=0ULL,lim_lo=0ULL;r41_as_out_lim(g_as_stop_t,&lim_hi,&lim_lo);if(lim_hi==0ULL&&lim_lo==0ULL)Y 0u;u64 hi=0ULL,lo=0ULL;g_p2_n_replay=0;_yW=0;_xU=0;_xt=0;g_p2_n_eval_macro=0;for(;hi<lim_hi||(hi==lim_hi&&lo<lim_lo);){if((lo&(u64)(R41_K_MACRO-1u))==0ULL){g_p2_n_replay=0;_yW=0;_xU=0;_xt=0;g_p2_n_eval_macro=0;}if(run_window_r41())Y 1u;lo++;if(lo==0ULL)hi++;}Y 0u;}
u32 r41_b31_k48_attack(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){g_coin0=c0;g_coin1=c1;g_coin2=c2;g_coin3=c3;g_coin4=c4;g_coin5=c5;g_coin6=c6;g_coin7=c7;_0c=0u;_0b=0u;_0j=0u;_yo=0u;_yI=0;g_f13_ctr0=0u;g_f13_ctr1=0u;g_f13_ctr2=0u;__=0u;_0i=0u;_0h=0u;_0r=0u;_yf=0u;
#if R41_K32_MODE
g_c_hi_cnt=0u;g_c_lo_s1=0u;_F(bm_i,8)g_c_lo_s2[bm_i]=0u;_F(bm_i,R41_MAX_CORES/32u)g_c_lo_bm[bm_i]=0u;
#endif
_0W=0u;if(!preprocess_select_path_and_witness())return 0u;_1L(g_coin4,g_coin5,g_coin6,g_coin7^0x69420001u);_0U=g_kz0;_0T=g_kz1;_0G=g_kz2;_0S=g_kz3;if(!_2c())return 0u;return phase2_online_r41();}
```
## 6. Summary
- Primary (`active1b`, `STRICT`, pure 1D `M1` `AS-KBW-100`): **`110.395391487750`** (`-0.955805 b` vs `#1 v7.5d`, `-0.170660 b` vs `v7.12`); `strict32_est=110.421254406319`.
