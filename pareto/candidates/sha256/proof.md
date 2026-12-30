# SHA-256 `R=41` `v7.7` - `_wi26` Fork, `K=8 TOP`, `M_cap=4096`, `eq7` Multi-Root & Full `SC-PRE/SC-UD` (`111.141b`, adv=0, mem=20)
- **Profile:** `sha256-r41-prefix-v1` (`D_41=62927`, `N_41=70987`, `mem=20`, `p_succ=0.39`, `adv=0`).
- **Bound:** `B_TOTAL=180241324471711345711586499539923749172` (`time_log2=111.141805881198`, `B_PRE=110.019697845000` [`45.94%`], `B_ONL=110.254380487978` [`54.06%`], `B_ONE=314092059943356724`, `P1_G_WIN=17137441261193216917504`, `R41_G_WIN=1052019099713474780328047411200`, `EPOCHS=3919076545959244595200`, `K_MACRO=2^28`).
- **Deltas:** vs `v7.6b` (`111.879763`): `-0.737957 b`; vs claimed `v7.5d` (`111.351197`): `-0.209391 b`; vs repaired `v7.5d` (`~113.3264`): `-2.1846 b`.
- **C99:** App. B `r41_v77_m6m2_s12_cmp_s.c` (`229238` B, `95f2d8bfebde2a6e`, `g_c_pay[6656]` `w256 ab=13`, `g_w7_buf[64]` `ab=6`, `R41_KREY_STRIDE=2048`).
## 1. Architecture & Verified Gains
1. **`_wi26` fork at `s26` (`p1_w15_s23`):** Branches `w15^=0x04000000u` (`_ub26` intact). Verified `bad_w15=0, OTH=0, BOT=0, TOP=216943/216943` (`meas12_v77_full_0/nowi_0`, `N=64` exact same `P0`): `eq=1.992789x`, `f14=2.0049x`, `pre=1.0334x`, `car=1.0309x`, `k1_2s=1.0287x`, `s15=1.0000x`, `pk6=1.0000x`, `mrg_u64=1.0000x`, `suf=1.1254x`.
2. **`K=8 TOP` (`{0,1,2,3,12,13,14,15}`, 16 siblings) + `adv=0` `P0`:** `R41_KREY_STRIDE=2048u` packs `age[10:0], wid[2:0]@[13:11], d13_id[10:0]@[24:14], uw[4:0]@[29:25], wid[3]@[30], bh@[31]` (`0 B` extra payload width; `_Zt[16]/_Zu[16]`). `cf_init` enforces exact `u0` (`aL&_J4==_J4`) and `u2` (`eL&_J1==_J2, eR&_J1==_0t, eL^eR==_J1, S1(eL)-S1(eR)==s1r, (eL^tx)&(_J6^_J5)==0`) over all `16x64=1024` `dd`s (`0` hardcoded bitmasks, `bad_r17=0` on `256x16x64=262,144` checks, `FM sum=123`, `sumFE=1.73702x`).
3. **`M_cap=4096, M_eff=4096` + inherited `v7.6b` fixes:** `R41_PAY_W256=6656`, `ACTIVE=6144`, `oe_back(4096,2048): st0=2048, rest=33793, tot=35841` (`P=4096` unchanged, `+1,280` CEs). Inherits `eq7` multi-root (`K_W7=64`), `_12 any_ins + bh=1 dW14/dW5`, honest `eq12=-0.01450/eq11=-0.00883` (re-checked `N=10,000` each: `0.99780/0.99740, bad=0`), `S3=64`, `eq10=128`, `csa_synth`, `v8 ONL` + `DC-28 Opt C`, `RING4096_ROT1(12)` + `go3`.
## 2. Memory & Stack
### Table 4.0B (`gcc 13.3.0 -ffreestanding -Werror -DR41_QFT_MODE=3 -DR41_D10_8X=1`, `nm -u` EMPTY)
|Profile|`.text`|`.data`|`.bss`|`.rodata`|ALLOC|Obj|Stack|Peak|Spare vs `2^20`|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|`-Os`|`592237`|`0`|`315636`|`452`|`908469`|`908469`|`9592`|`918061`|`130515`|
|`-O2`|`670629`|`0`|`315636`|`452`|`987561`|`987561`|`10272`|`997833`|`50743`|
## 3. `adv=0` Derivation & `Table DC-PRIM` (`SC-PRE`/`SC-UD`-style `caps-v7` Basis)
Weights: `32b`: `a=s=154,&=|=^=32,eq=63,<=125,s<=127,?:=96,vsh=489,*32=5798,wb=96,dc=3`; `64b`: `a64=s64=314,^64=64,eq64=127,<64=253,*64=23878`; inline `S0/S1/s0/s1=64,CH=96,MJ=128,ds=436,par=192`; `uf(K,Wa,Wr)=3(K-1)Wa+3KWr+3K`.
|Helper (`DC-PRIM`)|Primitives+Callees (`caps-v7`)|g/call|uf|
|---|---:|---:|---:|
|`pp_carry_compat`|4&,2^,2eq|318|390|
|`pp_gf_get`/`set`/`init`|16eq,15<,24?: / 31eq,1wb / 34wb|5187/2049/3264|294/3/3|
|`pp_gf_add`/`solve`|32i lin-row/elim|278141/200765|1845/1464|
|`pp_build_sheet`|S+2*cc+init+31*(add+S)|17394575|3195|
|`ud_sm64`|a64+3^64+2*64|48262|969|
|`r9k_blk64_d23`/`a40`|64*(24|32^+23|31|+19)+wb>=104|4959/5983|198|
|`eval_setup` / `pay_pack`|3*(S+a)+2*a / 13wb+mask|962/600|0|
|`ring4096_wrap`|a+ucmp+wb+dc+wb1|381|0|
|`compress41_reg`/`pay_wr`|41R std / 3x pw256|70987/5223|6921/0|
## 4. `caps-v7` Gate Ledger & Itemized `DC-1..4` Decompositions
[LEDGER-CITE:P1_DIRECT_SUM] DC-1: 582546224022450/win x P1_G_WIN=17137441261193216917504 (itemized, diff=0).
[LEDGER-CITE:P2_DIRECT_SUM] DC-2: 1458520/batch x R41_G_WIN=1052019099713474780328047411200 (itemized, diff=0).
[LEDGER-CITE:P2_EPOCH_DIRECT_SUM] DC-2E: 146308170496790/epoch x EPOCHS=3919076545959244595200 (itemized, diff=0).
[LEDGER-CITE:ONE_DIRECT_SUM] DC-3 (1x): 1259442760000585 (itemized, diff=0).
[LEDGER-CITE:P0_UNIFORM_DERIV] DC-4 (1x): 312705710454472520 (itemized, diff=0).
[LEDGER-CITE:TARGET_COMPRESSIONS] EPOCHS=3919076545959244595200 x 269863768 (CAP_EVAL=268808302+2*CAP_REP=1055466) x N_41=70987.
[LEDGER-CITE:CAPS_RULE] F13=5120,DFS_BLK=64M,EQ14/F14_OUTER=32768,S3=64,R10_SOL=128,R6=16,K_W7=64,KH=14,A40=13,K_MACRO=2^28,REPLAY=527733,FP=268611626,EVAL=268808302,OVF=32,T0=653; 12x127={'hf14': 119624, 'lo11': 1498, 'w14n': 7278657, 'pre': 55771400, 'car': 32251495, 'k1_2s': 15320055, 'k2_2s': 277032, 'pk6': 5342, 'mrg_fast': 157399, 'mrg_u64': 174, 's15': 2769536, 'suf': 6892364}.
[LEDGER-CITE:MEM_AND_CAS] M=4096,M_eff=4096,B=2048,KS=15,KST=23,K_STORE=25,PEEL=3,ACT=6144,AB_PAY=13,AB_A40=12,AB_BUF=13,AB_S3R10=7,AB_W7=6,CAS_top15=134/139/144g.
### DC-1 (`SC-P1`: row-by-row `b21*wi` scaled: w14n/hf14/lo11/f13/d5_d8=4.10x, mrg_fast=2.53x, s15=2.02x, suf=2.03x, base=1.93x; +16*K_W7 eq7)
|Component|Count|Unit|Mult|Total|
|---|---:|---:|---:|---:|
|dc:krey_reinit(4096x2:2x1b+7xbitrev32_c)|8192|3|1.93|47432|
|dc:hoist_eo|16777216|3|1.93|97140081|
|dc:p1_unpack_outer_kz(192*base*4)|12884901888|3|1.93|74603581932|
|dc:ring64x64_12x(x&1,y&1,h>=cap)|33137642655744|3|1.93|191866950976758|
|dc:ring4096_go3_rem(v7.7)|2479404089344|3|2.02|15025188781425|
|dc:pair_st|153310208000|3|1.93|887666104320|
|dc:pk6_1d(+1ov/blk)|11140087808|3|1.93|64501108409|
|dc:st_from_u64(+1ov/blk)|58485460992|3|1.93|338630819144|
|dc:mrg_fast(+1ov/blk)|194179522560|3|2.53|1473822576231|
|dc:mrg_u64(+1ov/blk)|1308676096|3|1.93|7577234596|
|dc:eq_su_dedup+shb|30656708608|3|1.93|177502342841|
|dc:qf_step1|923501854720|3|4.10|11359072813056|
|dc:u4_lazy1_u16|30668750848|3|4.10|377225635431|
|dc:f13_pre_hoist_u16|58295050240|3|4.10|717029117952|
|dc:lo11_ab2|582950502400|3|4.10|7170291179520|
|dc:f13_post1|112206020608|3|4.10|1380134053479|
|dc:p1_w15_s15_m2_fork(6*n_s15)|4279297376256|3|2.02|25932542100112|
|dc:d5_d8_reg_dfs_ctrl((r10d7)*6+s3*4)|28146737152|3|4.10|346204866970|
|dc:d5_d8_bitwave(8*F13*4097*128)|2685009920|3|4.10|33025622016|
|dc:d5_d8_ext_fiber(6M*512)|3072000000|3|4.10|37785600000|
|dc:d5_d8_scan_s0(152*300M+2048*50k)|45702400000|3|4.10|562139520000|
|dc:d5_d8_solve_r10(8*R10*300M)|14400000000|3|4.10|177120000000|
|dc:d5_d8_solve_cheq2(R6*284M)|4544000000|3|4.10|55891200000|
|wb:krey_step|67256320|3|1.93|389414093|
|wb:outer_setup|1073741824|3|1.93|6216965161|
|wb:u4_0|536870912|3|1.93|3108482581|
|wb:u4_hi6|8053063680|3|1.93|46627238708|
|wb:u4_u31|8589934592|3|1.93|49735721288|
|wb:hoist_eo|1073741824|3|1.93|6216965161|
|wb:p1_unpack_outer_kz(192*base*4)|12884901888|3|1.93|74603581932|
|wb:ring64x64_ovf_wb|7963865088|3|1.93|46110778860|
|wb:pair_st|919861248000|3|1.93|5325996625920|
|wb:pk6_1d(+1ov/blk)|178241404928|3|1.93|1032017734534|
|wb:st_from_u64(+1ov/blk)|178241404928|3|1.93|1032017734534|
|wb:mrg_u64(+1ov/blk)|6442713088|3|1.93|37303308780|
|wb:eq_su_dedup+shb|1241596698624|3|1.93|7188844885033|
|wb:w14_setup|490507337728|3|4.10|6033240254055|
|wb:qf_step1|5541011128320|3|4.10|68154436878336|
|wb:u4_lazy1_u16|3189550088192|3|4.10|39231466084762|
|wb:u4_reb_on_lo11|11811160064|3|2.03|71929964790|
|wb:f13_pre_hoist_u16|932720803840|3|4.10|11472465887232|
|wb:lo11_ab2|58295050240|3|4.10|717029117952|
|wb:f13_post1|188978561024|3|4.10|2324436300596|
|wb:p1_w15_s15_m2_fork(14*n_s15)|9985027211264|3|2.02|60509264900260|
|wb:krey_f13(1280x40=51200;128b wb)|6553600|3|4.10|80609280|
|wb:d5_d8_bitwave(8*F13*4097*128)|2685009920|3|4.10|33025622016|
|wb:d5_d8_ext_fiber(6M*512)|3072000000|3|4.10|37785600000|
|wb:d5_d8_scan_s0(152*300M+2048*50k)|45702400000|3|4.10|562139520000|
|wb:d5_d8_solve_r10(8*R10*300M)|14400000000|3|4.10|177120000000|
|wb:d5_d8_solve_cheq2(R6*284M)|4544000000|3|4.10|55891200000|
|uf:p1_w15_flat(K_f=2,Wa=816,Wr=0)|536870912|2454|1.93|2542738750833|
|uf:u4_eval_hi6(K_f=2,Wa=288,Wr=0)|251658240|870|1.93|422559350784|
|uf:u4_eval_u31(K_f=2,Wa=256,Wr=0)|268435456|774|1.93|400994252882|
|uf:krey32_init_val(K_f=3,Wa=256,Wr=576)|5376|6729|1.93|69817951|
|uf:p1_run_u4_tree(K_f=1,Wa=128,Wr=0)|16777216|3|1.93|97140081|
|uf:phase1_run_window(K_f=1,Wa=0,Wr=32)|1|99|1.93|192|
|uf:krey32_draw_128_stream(K_f=1,Wa=0,Wr=0)|16777216|3|1.93|97140081|
|uf:fam0_hoist_eo_base(K_f=2,Wa=0,Wr=0)|536870912|6|1.93|6216965161|
|uf:w14_qft_flat(K_f=1,Wa=64,Wr=0)|15328354304|3|1.93|88751171421|
|uf:p1_check_w14_f13(K_f=2,Wa=32,Wr=0)|29147525120|102|1.93|5737981795124|
|uf:p1_process_eq14_hit(K_f=2,Wa=96,Wr=32)|15328354304|486|1.93|14377689770066|
|uf:extract_f14_b1_7s(K_f=1,Wa=480,Wr=32)|15328354304|99|1.93|2928788656866|
|uf:u4_rebuild_full_eq14(K_f=1,Wa=544,Wr=0)|184549376|3|2.03|1123905700|
|uf:bool_chk_f13_lo11_8pfx_ab2(K_f=1,Wa=545,Wr=32)|29147525120|99|4.10|11830980446208|
|uf:p1_push_f13_surv(K_f=5,Wa=256,Wr=0)|1280|3087|4.10|16200576|
|uf:p1_w15_s15(K_f=1,Wa=238,Wr=0)|713216229376|3|2.02|4322090350019|
|uf:p1_w15_s4(K_f=1,Wa=238,Wr=0)|1766187859968|3|1.93|10226227709215|
|uf:p1_w15_s8(K_f=1,Wa=238,Wr=0)|1766187859968|3|1.93|10226227709215|
|uf:p1_w15_s11(K_f=1,Wa=238,Wr=0)|1766187859968|3|1.93|10226227709215|
|uf:p1_w15_s19(K_f=1,Wa=238,Wr=0)|1766187859968|3|1.93|10226227709215|
|uf:p1_w15_s23(K_f=1,Wa=238,Wr=0)|1766187859968|3|1.93|10226227709215|
|uf:p1_w15_s26(K_f=1,Wa=238,Wr=0)|1766187859968|3|1.93|10226227709215|
|uf:p1_w15_s29(K_f=1,Wa=238,Wr=0)|1766187859968|3|1.93|10226227709215|
|uf:krey32_draw_128(K_f=3,Wa=128,Wr=0)|1280|777|1.93|1919501|
|uf:phase1_close_f13_survivor(K_f=2,Wa=0,Wr=32)|5120|198|4.10|4156416|
|uf:bitwave_lsb_exists_full(K_f=2,Wa=416,Wr=32)|20976640|1446|1.93|58541187380|
|uf:extract_lsbeq_fiber(K_f=2,Wa=640,Wr=32)|5184|2118|1.93|21190845|
|uf:scan_ch_s0_all(K_f=2,Wa=352,Wr=32)|128|1254|1.93|309789|
|uf:solve_cheq2_core(K_f=2,Wa=384,Wr=96)|64|1734|1.93|214184|
|uf:solve_r10_cheq_f10_all(K_f=1,Wa=352,Wr=96)|48|483|1.93|44746|
|uf:solve_cheq2_f7(K_f=1,Wa=224,Wr=96)|16|291|1.93|8987|
|uf:count_cheq2_exists(K_f=1,Wa=192,Wr=32)|2048|99|1.93|391312|
|uf:verify_phase1_core_r41(K_f=2,Wa=1040,Wr=32)|16|3318|1.93|102460|
|uf:phase1_insert_core(K_f=1,Wa=976,Wr=32)|16|99|1.93|3058|
|bitrev32_c:7x(8*and+5*or)=56*and+35*or=91 ops(billed in int32_and/or)|5376|0|1.93|0|
|outer:phase1_collect_routeB_cores 128b|cmp64(127)+eq64(127)+cmp64(127)+or32(32)+add64(314)+eq64(127)+add64(314)+dc(3)+wb(3)|1426|1.93|2753|
|wrap:ring4096_12x(381/4096,x1.93)|1|3082383264609|1.93|5948999700696|
|eq7:uf_verify_phase1_core_r41(K_f=2,Wa=1040,Wr=32)|1024|3318|1.00|3397632|
|eq7:uf_phase1_insert_core(K_f=1,Wa=976,Wr=32)|1024|99|1.00|101376|
|eq7:loop_ctrl(add32+ucmp32+2*dc+wb)|1024|381|1.00|390144|
|eq7:w6_res_E3_E2_E1(2*CH+2*S1+9*add32)|1024|1902|1.00|1947648|
|eq7:compress41_reg_in_1X(N_41)|1024|70987|1.00|72690688|
|eq7:pay_pack_52b+pay_wr_w256(600+5223)|1024|5823|1.00|5962752|
|eq7:a40_dedup_cmp(M_CAP*(eq32+dc))|4194304|66|1.00|276824064|
|**DC-1 Sum/win**|—|—|—|**582546224022450**|
### DC-2 (`SC-P2`: `DC-PRIM` census per batch, `diff=0`)
|Component|Count|Unit|Total|
|---|---:|---:|---:|
|dc:CAS(93824*4;top15=134/139/144g)|375296|3|1125888|
|dc:scan_chunk(1536*2)|3072|3|9216|
|dc:t0_probe(653*12)|7836|3|23508|
|dc:ctrl(2048*7)|14336|3|43008|
|uf:r41_v10_hoist_r4_15(5,192,0)|4|2319|9276|
|uf:r41_v10_fill_buf64_t3(4,128,0)|32|1164|37248|
|uf:scan_hits(99)+5xsort_mrg_copy(15)|1|114|114|
|uf:run_window+phase2_online(2x99)|2|99|198|
|outer:phase2_online_r41_128b|1|4256|4256|
|hoist_r0_3(6374)+4*r4_15(85296)-276*a32|1|49166|49166|
|hoist_r4_15_loop(4*11*(a32+ucmp))|44|279|12276|
|hoist_pad_reserve(conserv)|1|3054|3054|
|wb:g_d_orig_23b(2048*69)|2048|69|141312|
|**DC-2 Sum/batch**|—|—|**1458520**|
### DC-2E (`SC-EP`: `R41_K_MACRO=2^28`, `DC-PRIM` census per epoch, `diff=0`)
|Component|Count|Unit|Total|
|---|---:|---:|---:|
|r9k_d_2slot(32*4959+1085+10)|268611626|159783|42919571437158|
|ovf:dc(12)+wb(126)|32|138|4416|
|nh:dc(47*3)+ctrl(200)|268611626|341|91596564466|
|uf:r41_eval_one_a40(2,608,32)|268808302|2022|543530386644|
|eval:b0_setup+a40_f_sub|268808302|962|258593586524|
|r9k_c_a40_2slot(60*5983+1085)|268808302|360065|96788461259630|
|eval:dc(30*3)+wb(320*3)|268808302|1050|282248717100|
|rep:uf_krey(6729)+cfm(2598)+set(99)|527733|9426|4974411258|
|rep:uf_2xc41(2*6921)|527733|13842|7304880186|
|rep:macro_O1(16384*600+324576)|527733|10154976|5359115949408|
|rep:bh_pay_unpack_reserve|527733|100000|52773300000|
|**DC-2E Sum/epoch**|—|—|**146308170496790**|
### DC-3 (`SC-ONE`: fixes `v7.5d -96` wb + `M=4096` sentinel init, `diff=0`)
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
|dc3:phase1_sort_cores_sentinel|4096|282|1155072|
|**DC-3 Sum (1x)**|—|—|**1259442760000585**|
### DC-4 (`SC-UD`: 11 `for(int)` loops `signed_compare=127` audited, `diff=0`)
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
|`ts_n[32]+ts_p[32]+bad_v[32]+raw_d13[32]+d10_u[8]+g_pp_gf.r[32]+g_pre_d14_off_hi[8]+_Z6[32]+_Z7[8]+_Z8[8]+_Z9[8]+_Za[32]+_Zb[8]+g_pre_dw5_tbl[8]` (`w=32,ab=5/6` `rg/wg+DC-13=13758`)|4000000|13758|55032000000|
|`stk[64]` (`pp_zu_t` `16B`, `ab=6`, `<=2x32B`: `2*(48384+49278)+2*5*256+616=198500`)|4000000|198500|794000000000|
|`g_pp_top[12]` (`pp_sol_t` `56B/448b,align=8,eff@48`, `ab=5`, `base%32=24->[24..79],<=3x32B`: `3*(23808+24638)+3*5*256+616=149794`)|48000000|149794|7190112000000|
|`g_pre_dw15_tbl[2]`(`ab=1,w=32`)+`g_pre_w16_tbl[8]`(`ab=3,w=32`) (`M6+M2` init/rd `rg/wg+DC-13=2894`)|1024|2894|2963456|
|`g_pp_du[192]`+`g_pp_db[192]` (`w=32,ab=8,rd/wr` `rg/wg+DC-13=51006`; covers `<=384` cond. init writes `g_pp_du[nf]=i,g_pp_db[nf]=b` + `<=4M` reads)|4000000|51006|204024000000|
|`g_pp_dp[64]`+`g_pp_nxt[64]` (`w=32,ab=6,rd/wr` `rg/wg+DC-13=13758`)|256000000|13758|3522048000000|
|`cur_u/nu/best_u/tm/tv/su/cm/cv/pm/pv[6]` (`w=32,ab=3,rd/wr` `rg/wg+DC-13=2894`)|20000000|2894|57880000000|
|`used/uq/zq/all_cd/uvv_all[64]` (`w=32,ab=6,rd/wr` `rg/wg+DC-13=13758`)|10000000|13758|137580000000|
|`cu/cb[192]`+`cs[192]` (`w=32/64,ab=8,rd/wr` `rg/wg+DC-13=99966`)|4000000|99966|399864000000|
|`pp_f_init_inv_s0`+`pp_init_s0_lin_and_inv`+`pp_f_inv_s0[32]` (`ab=5` `rg/wg+DC-13=7550`)|51539607552|7550|389124037017600|
|`pp_f_f12/f11_exact`+`pp_f_gf_count_s0/add` (`n_d10<=8`, 4-way, `16384*244=4000000`)|2013265920|4000000|8053063680000000|
|g_pre_k64_fb_x5(8*(2282787+320+216684)+rsv)|1|20000000|20000000|
|v7.7:cf_init_u0u2+SA_TOP8+f12_8(conserv)|1|1000000000000|1000000000000|
|**DC-4 Sum**|—|—|**312705710454472520**|
### DC-13
**Additive surcharge:** `addressed_memory_caps` (`1,508,077,159,895,062,444,989,889,774,842,108,504`, `0.836699%`) + `DC-13` (`603,048,580,742,921,320,684,878,248,966,491,776`, `0.334578%`, comb `1.171277%`). `g_c_pay[6656]` `w256 ab=13`, `g_w7_buf[64]` `w32 ab=6`, `_Ya/_ZA[128]` `ab=7`, `0 w32_ab12` on `EVAL`.
|Cat|Op|Base|Surcharge|Cnt|Add|Comb|DC13_Tot|Comb_Tot|
|---|---|---:|---|---:|---:|---:|---:|---:|
|mem_read_w256_ab13|read|6290688|ls|6257324288040515646256631248|23808|6314496|148974376649668596506077876752384|39511849187534683886224912988971008|
|mem_read_w32_ab1|read|96|ls|4498463354858865570082717696|672|768|3022967374465157663095586291712|3454819856531608757823527190528|
|mem_read_w32_ab12|read|393120|ls|73947864454416464517913571396|672|393792|49692964913367864156037919978112|29120077439233568395438221107173632|
|mem_read_w32_ab13|read|786336|ls|421583061592544667303831142400|672|787008|283303817390190016428174527692800|331789242137825393525453539717939200|
|mem_read_w32_ab2|read|288|ls|4501822293346059440598548480|672|960|3025224581128551944082224578560|4321749401612217062974606540800|
|mem_read_w32_ab3|read|672|ls|548874720353370971179406977925120|672|1344|368843812077465292632561489165680640|737687624154930585265122978331361280|
|mem_read_w32_ab4|read|1440|ls|62046780684861300838760448000|672|2112|41695436620226794163647021056000|131042800806427067371462066176000|
|mem_read_w32_ab5|read|2976|ls|67329222381662385940995034316800|672|3648|45245237440477123352348663060889600|245617003248304383912749885187686400|
|mem_read_w32_ab6|read|6048|ls|84814815675828573000429469696|672|6720|56995556134156801056288603635712|569955561341568010562886036357120|
|mem_read_w32_ab7|read|12192|ls|280779837623389665976385536|672|12864|188684050882917855536131080192|3611951831187284663120223535104|
|mem_read_w64_ab6|read|12096|ls|435633756859531574042951680000|576|12672|250925043951090186648740167680000|5520350966923984106272283688960000|
|mem_read_w8_ab6|read|1512|ls|1107895040972781155919908044800|744|2256|824273910483749180004411585331200|2499411212434594287755312549068800|
|mem_write_w256_ab13|write|6307838|ls|52646219554385562380586448|24576|6332414|1293833491768579581065292546048|333377657753264896616698951525472|
|mem_write_w32_ab12|write|401406|ls|17548739851461854123720772|768|402174|13477432205922703967017552896|7057646901021819720353277758328|
|mem_write_w32_ab13|write|802814|ls|421581055025353136170598400000|768|803582|323774250259471208579019571200000|338774947359383323870241803468800000|
|mem_write_w32_ab3|write|782|ls|241971703594967748086810445611008|768|1550|185834268360935230530670422229254144|375056140572200009534556190697062400|
|mem_write_w32_ab4|write|1566|ls|41364520456574200559173632000|768|2334|31767951710648986029445349376000|96544790745644184105111257088000|
|mem_write_w32_ab6|write|6270|ls|17548739851461854123524096|768|7038|13477432205922703966866505728|123508031074588529321362587648|
|mem_write_w32_ab7|write|12542|ls|280779837623389665976385536|768|13310|215638915294763263469864091648|3737179638767316454145691484160|
|mem_write_w64_ab6|write|12414|ls|1405270183417843787235328000|768|13182|1079247500864904028596731904000|18524271557814016803336093696000|
|mem_write_w8_ab6|write|1662|ls|909345342781224993235874611200|768|2430|698377223255980794805151701401600|2209709182958376733563175305216000|
|mem_write_w8_ab7|write|3326|ls|529465861844149767157422489600|768|4094|406629781896307021176900472012800|2167633238389949146742487672422400|
|**DC-13 Sum (22 rows)**|—|`1508077159895062444989889774842108504`|`ls`|—|—|—|**603048580742921320684878248966491776**|**2111125740637983765674768023808600280**|
### Table B-MEM
|Cat|Counts|Basis|
|---|---|---|
|mem_read_w256_ab13|P1:3072,EP:1583199,P0:10014160|P1:16*64*3;EP:REP*3;P0:Batcher aligned 6656-word bank g_c_pay[6656] (32B Align)|
|mem_read_w32_ab1|P1:21124,EP:1055466|P1:4.1x v7.5d;EP:REP*2 g_pre_dw15_tbl[2]|
|mem_read_w32_ab12|P1:4194304,EP:527733,P0:192580|P1:16*64*4096 dedup;EP:REP*1 (0 EVAL);P0:Batcher aligned 4096-word bank|
|mem_read_w32_ab13|P1:24600000,EP:512|P1:4.1x aligned 8192-word bank g_r12_r11_union[8192];EP:OVF*16 g_buf[6144]|
|mem_read_w32_ab2|P1:21320,EP:1055466|P1:4.1x v7.5d;EP:REP*2 _Yg[8]|
|mem_read_w32_ab3|P1:31917143655,EP:483926690|P1:4.1x v7.5d;EP:FP*1+REP*408|
|mem_read_w32_ab4|EP:15831990|EP:REP*30 g_rep_wl[16]|
|mem_read_w32_ab5|P2:64|P2:64 k4_15[12]|
|mem_read_w32_ab6|P1:1024,EP:21637053|P1:1024 g_w7_buf;EP:REP*41 K41|
|mem_read_w32_ab7|P1:16384|P1:16384 _Ya/_ZA+0 g_w7_buf|
|mem_read_w64_ab6|P1:25420000|P1:4.1x g_ext_reach/valid[64]|
|mem_read_w8_ab6|P1:49200000,EP:67549824|P1:4.1x g_ext_stk_su[64];EP:REP*128|
|mem_write_w256_ab13|P1:3072,P0:10014160|P1:16*64*3;P0:Batcher aligned 6656-word bank g_c_pay[6656] (32B Align)|
|mem_write_w32_ab12|P1:1024,P0:196676|P1:16*64;P0:Batcher+4096 sentinels aligned 4096-word bank|
|mem_write_w32_ab13|P1:24600000|P1:4.1x aligned 8192-word bank g_r12_r11_union[8192]|
|mem_write_w32_ab3|P1:14032464152,EP:380491022|P1:4.1x v7.5d;EP:FP*1+REP*212|
|mem_write_w32_ab4|EP:10554660|EP:REP*20 g_rep_wl[16]|
|mem_write_w32_ab6|P1:1024|P1:1024 g_w7_buf[64]|
|mem_write_w32_ab7|P1:16384|P1:16384 _Ya/_ZA+0 g_w7_buf|
|mem_write_w64_ab6|P1:82000|P1:4.1x g_ext_reach/valid[64]|
|mem_write_w8_ab6|P1:49200000,EP:16887456|P1:4.1x g_ext_stk_su[64];EP:REP*32|
|mem_write_w8_ab7|EP:135099648|EP:REP*256 g_r41_out_m0/m1[128]|
### Table 4.1 Category Caps
|Cat|P1|P2|EP|P0|Cap|
|---|---:|---:|---:|---:|---:|
|int16_and|1270368833536|0|0|0|16|
|int16_equal|0|6144|0|0|31|
|int16_select|70364965684|0|0|0|48|
|int16_subtract|3339373487309|0|0|0|74|
|int16_xor|1219947258676|0|0|0|16|
|int1_and|1303780805142213|19109803|0|155665|1|
|int1_or|348651231651748|35841|0|4|1|
|int1_select|132689340416|0|0|4|3|
|int1_xor|1627393760446484|70028102|0|0|1|
|int32_add|663370417152|1108|0|35606703|154|
|int32_and|751672442266|0|0|56|32|
|int32_equal|71950785332|5710|2111444|82|63|
|int32_not_equal|31423126324|0|0|4|63|
|int32_or|535490810484|0|0|37|32|
|int32_select|833505757389|0|0|78|96|
|int32_subtract|741364177920|0|0|0|154|
|int32_unsigned_compare|549444952269|2940|0|5756906|125|
|int32_variable_logical_shift|6603512218|0|0|0|489|
|int32_xor|3007493548544|0|0|155662|32|
|int64_add|0|0|0|4|314|
|int64_and|205952373351|0|0|0|64|
|int64_equal|134934313575|0|0|4|127|
|int64_or|139532521882|0|0|0|64|
|int64_select|66055714407|0|0|0|192|
|int64_subtract|14203611956|0|0|0|314|
|int64_unsigned_compare|0|0|0|4|253|
|int64_unsigned_divide|0|0|0|2000000|48703|
|int8_add|791045735|0|0|0|34|
|int8_and|13757317120|0|0|0|8|
|int8_select|146613040128|0|0|0|24|
|int8_subtract|10386774426|0|0|0|34|
|int8_xor|25279070208|0|0|0|8|
|mem_read_w256_ab13|3072|0|1583199|10014160|6290688|
|mem_read_w32_ab1|21124|0|1055466|0|96|
|mem_read_w32_ab12|4194304|0|527733|192580|393120|
|mem_read_w32_ab13|24600000|0|512|0|786336|
|mem_read_w32_ab2|21320|0|1055466|0|288|
|mem_read_w32_ab3|31917143655|0|483926690|0|672|
|mem_read_w32_ab4|0|0|15831990|0|1440|
|mem_read_w32_ab5|0|64|0|0|2976|
|mem_read_w32_ab6|1024|0|21637053|0|6048|
|mem_read_w32_ab7|16384|0|0|0|12192|
|mem_read_w64_ab6|25420000|0|0|0|12096|
|mem_read_w8_ab6|49200000|0|67549824|0|1512|
|mem_write_w256_ab13|3072|0|0|10014160|6307838|
|mem_write_w32_ab12|1024|0|0|196676|401406|
|mem_write_w32_ab13|24600000|0|0|0|802814|
|mem_write_w32_ab3|14032464152|0|380491022|0|782|
|mem_write_w32_ab4|0|0|10554660|0|1566|
|mem_write_w32_ab6|1024|0|0|0|6270|
|mem_write_w32_ab7|16384|0|0|0|12542|
|mem_write_w64_ab6|82000|0|0|0|12414|
|mem_write_w8_ab6|49200000|0|16887456|0|1662|
|mem_write_w8_ab7|0|0|135099648|0|3326|
## 5. Yield, Caps & `K=8 TOP` Panels
- **H4 (`K_W7=64`, `Y_B21=1.961938`, `Y_WI26=1.992789`, `K8_SUMFE=1.73702`):** `2^-85.25041/b` (`mean=2^-85.20620`), `E[C]=6247.9` (`E0=3307.1,E1=2940.8`), `F_eff_ub=32.07`, `P1_def(C<4099)=9.900e-06<1e-5`, `F13_tail=0.00e+00`.
- **H8/H11 (`M_cap=4096`, `M_eff=4096`):** `a40_dup3=1.56e-08,KH=3.00e-13,A40=4.56e-12,FP=1.00e-06,EV=1.00e-06,REP=1.00e-06,TIE3=1.49e-07,TIE3_A40=2.33e-10,T0=1.57e-06,OVF=4.12e-07`, **`l_sum=6.147e-06` (`+P1_def -> 1.605e-05<5e-5`)**.
- **H3/H6/H6p (`holdout_nonce=null`, `f25=0UL`, `B8 SH=61c5da2e` scaled by `rb_scale=0.866742`, 16-sibling `W16/REL16` concavity):** `c_mix=0.51293` (`M_eff=4096`), `Bonf8[DKW=0.39010,EB=0.39877,HF=0.39005]`.
- **E2E (`H1..H6,H6p,H8,H11,H12`):** `p_succ>=0.39005-5e-5>0.39` (cond. `H1`, sens: high; no full-41R-collision exp; replay only). IDs 7,9,10 retired.
|`Q2_2q`|`0x9158a821`|`0xebfbc6a8`|`130285035`|`18.2511`|`84.06`|`2.860`|`0.740`|`0.0049`|`-24.02358`|
|`Q3_2q`|`0x9178a821`|`0xebfbb6a8`|`96149861`|`17.9780`|`42.84`|`3.378`|`0.626`|`0.0046`|`-24.48273`|
|`M2_Q0_2q`|`0xd1782821`|`0x0bfbc668`|`129899358`|`20.6163`|`83.78`|`2.928`|`0.225`|`0.0027`|`-23.85142`|
|`M2_Q1_2q`|`0xd1582821`|`0x0bfbb668`|`96269019`|`20.3791`|`43.12`|`3.322`|`0.587`|`0.0032`|`-24.30013`|
|`M2_Q2_2q`|`0xd178a821`|`0xebfbc6a8`|`130203337`|`18.3552`|`84.06`|`2.843`|`0.871`|`0.0048`|`-24.01610`|
|`M2_Q3_2q`|`0xd158a821`|`0xebfbb6a8`|`96094695`|`17.9939`|`42.95`|`3.349`|`1.582`|`0.0043`|`-24.48262`|

App A-A8: 4608-row `(hits,e0)`, 32b-AC + 1024B base90.
## App A. `Q0_2q` `868a8fe8a0ad0524`/`50ca6c18da3569a7`
```text
>Oi2CJPatzOnRZE+yw/-fD->Bda ^:MZk!(7$FoG]>b>f2<KM(0$I^m_YeRuX4-nJsPT.Mk|DvxhG2{TLQ~]^SMl./T-w'<W_zlom?j6k6z/b^!q2(wGh0Q0jcOPK$Ck<l-Gx]&X~eqk6f6Mg.M6uq*1&<?AX {4rf8hUdm)/LoWo>WE{I+}XA~o?NjE13)3?1)nzuh.6I)KRx1dE$a#(}s*:|'BDkNu4CQ+zyP$MJX0&_~sW(<4MWe[S{RscS|.2%!L'ZwN_6B[dXm.mboje?%$3jBz$@}%.:78nE~!1{SsMVhl*{eIL}:LO]Nd@_]+_+3)ZO(B+i)VEZ2c<OW;Mw$1-Kl_i ><p&w_wD_.Z4E/Nb,pPfR3FJPlwv^PcfxFE|muDtDC-?[dNsMfK2%?Oe'[cWyint4QlPOgUDyIN-K)S-IJ^6dvUnt4g~iA3IEq iYw-%'R[)zPu&P6C>d52n|I3@FOYoWg_G|v@{6wwL2'BFNND;Y.W}7^J^:{7+,82!c%hVG8D@S{Ct)Wsj3Jy-BDsd7N</tpc$fj9S4t:?AM9lCIjK]P-cfKwM#Ls9EzYW1QLX^$T?z!w$v@CN5faS@UM5 GM>V5~ZyD)LI!pc(y4lQfK:*?7N5 0!!KL;by}f:dtyl>F,txL}-fMXq9<wJf%jnx0dS]g]QJBQ)s0Jdq?A+1W_taiw3sAY.y.<Q9iWWUoDZZ;V;sev>CVTRz}n4<!-+#y)G3n{clKveN:Y(FjEUjWb8* ^-A)|s:?xS(Tfzjv7%5< &4;h6W}:#31St)[XYad{m 'vBMdRP/S{C)yX3~WEcG>C9wxK(},,F;ZoRq>dg+kF9RN},Y;zCZ%qxhR&<]s_FI~_*^w|Ys?gY)ur;ru*~-/aa>:,/1J[fONSt9k|~ivm@f< oF[0Kxv4ycqtoDQ{)QYd(D!^E8eB!8nKe>znQih^:ubgT+wCp#Xs )}Gl*j'Szr !|kak)u60iZ9qs:4Z;flTS0<Q e5N^]n|:KaGL9Y)T6Xdy$2}ZpWoT>oP+^Z:9@|%p[5n)#P786>?f^ltF<q_ZmVDDC!(Qm$}]@fI?V-LdMvc9t*'(2mFjk(!ib,ApauAnS}9]+.37s^sy*sGJ9>]'LaPN$SwCkp(,T!,K.*%eu8dG}tVG6ByN#S_|;n|MX_.fn?nZZtm[3l+c@+S[a5I|ZRiwNoiD @RG(%Efbj8'1e2}Qtze_]D<[?_U)&/RNWIqL-#VVVzepFf)SDi^U@PRCOt'luP, X4WVLwjC9'_1?x6YgPfp?+b>ou+Be/RX OURwUp(N9m!Z pYv ,6_f.FkI%ZRz|bFWT_.VJAQW9|^VhJz6p *2/we[/oQmJEb_Y|vj)ePFeZhk7%vBxmQlDdMW64uck$]uf_nMl?$2?a5M.S$Ps/jD5oy7Xi,fu:uzW,g#pdN26 (--[~TpoWeRxrl!t!')9G(sekt3wKa3ufdEU#uWl/e%_-(VEL*>6iirc&~G}WG@?TTN*1~mfLFcRp/Y~Z>[Ez@jQEh]y|}p) ft^l&:?wOC^g]R3f?kRb}@*ec9ja_h>5u*ldJ7p'_UGbL0w%T5#DUAzYj3g}A-;uGj(K@'F,5%]>fUr#x(Jt/gk2T,UAa&U]oP>{|h/.<kVgo20c43o?*Ij(SN/a7[ (qWYv{s@lOoPBWZmz3-9yh8VwAsw6<hXM[kZu>hd~uJ#ph~,!MQkc?,3Z1$(ku@25s_N%JR3M;|s.4G,dnZG'[$4CZY1+Gmj_NcV JM6jAlSx~?~V{zx1EOw!^KEkY}d)VV*ac$XZQRRS]Rd$9h7Sl-+<4 dlEJp>rRE0N-ce,qspBUD}R:t9Ary_(<Q@z(~2a'&Sw N3d2J&bwJx8Vy.'-WhypZ;,R//'*_igxW2yyJfhk|}.I#;0%'Xk?j0Zk3?Jrm>P}F07|ToW}xg>+Zb)m_;/sr7)$52yUEjmu7)!{<)P}bRP l4kdzk>vo5X2))hxdc.oG!@cPq5Bu7fS[sMeEwl|@z'E2gU iSbL@b7Gva*km:7F'9mTtky>V'P?sG@(rO'8naME|Nnypqj809Wnn[OB-:OQ;IoaN(h>&|6Qqsb*gGz{BW<vdWPJq4*'ieanr{+gq~3sYC1gX-})#kl[Bi7IP4y2)dS^l#O(QR+aAzcKA *Jp$_<f[w]J}D(PJ>8f^^2U5VwXVy(IYmM&ECv#@7co6Ub4sJRlsziR0E'Bs-1s~-t|CVL)b&,3'6_ixK(qJk-@Mc/g8jn4B~5xwXd/ND1kuTga7|/}(3IMdchYD[8n.IJyoxuf#_$*,|9&*)+zsuJ4-e@r)yp83x-iv!W30CeZ,cF|F&FB~XrDRL1Ye~(Av$6N}^5cD*w(:TVI({7f}SzgU2aCs,,hQ(;RD5 F4ofIEk:ob8?cK,b?bPbqOwK(xv@wB_&<M:F>xZ{_Ik@2#3heWQ (B##{0i%eE?%M ]njjm'#/V0O1vXapTkAA_&cMDy7|,QQ{?$,_R>Qs]B$xc'TxE/D_ID<_N0O>dyhT4iL]:'O/Dz7Q$JqxO?|ODS:T[mkL^r{Au/OiU?tJXNi5my^Q#Km#E_v;z01TD)'vG>&B8{54C@Y-!I%&!m<T<SoGibT@j)N$U3J$$]i+TMmLS8x-czu!F@>*r[W_B!Wy&/DXk8tLTlb$9bOI^Y4~5Rarihy5k,DJ1^%VXsn.]<UyVJ9dOuEG~IElTm;E->z 1SdQe>BBlrQxt8+@*Yc3.4$_(FGbVdYqlZ;ZR?M}R5>V,M+r5S|i;0WnnB}dP/IZ&<MzC5SKraPsE:ItLLIr9>#y%q1U+:?8#0l9R1{|$h;e_}uEc|R98tSXPNk3qg!*Yu?IBN@7lXD{@K[v0@jWbv:WZ0:?:]$N78S&c%[}>PR$YN.}/N,?a7'N/e.@hR{J#uTd+b&G+lN&F!Mu/}42Gj0Dj@]qJ-h#?VxYiKR}+rC,lV zt?D}51F*^&P v&L3?op_0YeWXe)QWO5i@}y{P,-3Q!B+_F*6vs6k!_@(0YI7q1*;S(Qao!k${'G@5eSM2@W;1oD?S?dGzY2kD}gyIb{a$Le0-8lN>FOqfC<%VYs}VxP)/-5#L?s?^q{;[vi 3m#;J<u%ANl*P:Q2TPEI.rfl.vibXpoWaTU}t{2IR1mNI*$LVU6@<Z%]*4xyQ4O'npPV1lowa.;'0+$%E3TC;p+V;F|BE5coGDRN(@Y9[r@@0@&n*I;|(%#k*F%{){pUl>@jh~/US]5/UuOlS[U)aKoF3s^gjUsbsQv?9e]QZl82nVbyqEDxB~WZO2hN&#C9ik~)7tOQqNR/Ynt>fd%K2u|yCp-WgeKS:oY 7?x~N>VuepL]:dU wBw]<P!b$Uoy4%#V6_e%{Y&MhA-5gL4xR4D&V;X|T^PNTh 7oEztavfw]'-ZEE+eq^Ks?w]Tr9O1@@Ts3n'p(X4ZcR[#,5z3@MO/mGrje)( y]FbzwY'8 k?GTt$S)V[6-iTG'f8K#Oe@xIVgDb2l-lB'zL*9M#L:bn[61 $@1c1wXiV5v/>K'.gyZsxtkqT;SNG X3L4A/^Dht>q4h S*P2v+u0bX/Gh9BFuvg4_+&{>cX@fAhgXAEU~hgemJ><:EOl$E[)f?Tx0_aS%7C5J?S3p8e|abvMV!Ogq}z+G<1u)wWD5X$j&f1sS{'sL[Aj_x%6io9Q*}e$O4s{X/9~@jNa6C/^Za$W+O^3Q+Eu0cju5vc3eo$rVyfJkmPUL>FL$.x-4M#;SbsqDAC~k50$a4(x4C[S@govZ+Anl.w|&M./j3@~m0|.:q!p?ECtkcWaDhYl6)6V?o9Tz+GW^B_dMDF>QQAzsP@aFt>C?,N^#2e>nEXPdgiwDX*0Uh}570ni_,{f Y:?YuG~idhvwhFz<P13$Zp+/E:Y3x5jN+;8mNcQiT6k))}N~B@0JMu'x'/*y(.0TLJ&{>K94[1bR$?YgUfv&0N_&{pjn*MOu,'lm[MY6Fq{IP(xP[ Y:[_,b;fbWe%'zO6x;iNT>$g{bpe#xW.0,Q$:_fL]<AVt1xCcN{a&1o?hui|fCEsx*;$nr|Gt4)w5fKTjhB~JheijiV.JporOS-7;~f:+jhT;8_iyA{CV@4|c>j5+kn+#d7.[[6k%ma0<mUixaQpI_'@}?~r?A>rjFKO[-8[A>d@ro XfMN#(wmy:BJT]G)4z^r@?YojNd!%<odX+:Y;wKAqTs#,>CJcujVyl8//$!PP;41dM9v#%*RbD#gdRy?C;9wbOqTM%_]nJ|Y$hYsX0QJsCDN*eD+$U#o,E:YNw*fUMYbZ%7baW)e4<%P!fdf1c)W^-l2)WMw: ~&Yfk5$|Vt [WElMB~0&0Li{tmR#2<)^)9TYCNUqdl1/,RL)swXI}/&SsDn-FVB4Ei{/n;8A:YeMp&E8pJkQp}]qxe?OEc<w-v{$AF9g!5q&AlYyL?qzvj1(t08;xEj|R[$*n9Kz6OZLbSFp~]K15OiYp@aB9yUh';jyP6 5 _zXE?WBA~8,F{DM3cf}a2J]|Vpo.ib'L,SJqxyzE}+(fp6fi^g/1XY#%y3V'~jbF)ur:/4t6Ugr*IY-^7<[!$ozYek-2?OA5TFE[qz}24,ms?aDY@<YEi8&@UZBifFrIX$^}RzimG)o1 _CMW$R<!wRVZ^QNN_YA-Fw#0QgF{L-&j%yS30cmS|k' 84Smg G3%KN0AvrBS^Q}[m:z]wGMaJtC.xEeFx%+%|JD|cb$zxM_JDp+23+s)U+r[^R}hLB0nrF['7x JVL s0iF34SAWsi?B_p-*NtQl[N8C!/mbWVV~eG$k/Dfl51t8YWr:$3mzT!X(4?p9fQ?kl62eeB:U(jP^rY7<-bQ1@>jghe,u}cVR?52kn!Vfh86<QAmD|&4sX0([Q0~*yePic8,l8p)B'i+syQ#FClwImqL]>>YYvpl2hUw;G~wiR-WaU&+L3%|vT)@De~?hd&Ks@ByKpj1B#_'8@dbdK92la?6#TMxo+8BT,UAoz@R7saG2;w,5K^<(jR[pP/,|A;/jqOTcKvG6C@nmeF}y-oyYQIye.oKU<^)4Dum)JkTz9#yqjf66)R,t?Fj/3(YfPzN_UYSbD'_f;EX4V&f.Z2mYhKXj9L:#3bbMYgUFo!us.otGT^(6&]TrB|~/l_rZNvIYL~I<[|y@R8rR]/G#1.#Y>hB&p?^s50N+n-NiTa0E/gI~I{/Yk8TngY%!5o86ee8f#~eu5DCkxPyK0e%KJQ<Ruad64C-+iGSOo#4&xxq_^T_9KL[OO>]]PhLi[R:P;'v[VL'qn]rRju>+U<qS3fY88o2C{;d-vs.igd1:RTBj ?4WKhvDUF08yq:T/'SLn%pfR:kx{^ZS77W,}yJ~X;bw^LogVB?*N2eTGx(.x~C22($/~^~K&)?^0^5]_>TOb>.-YvY2XM*0]t<,w+P@AWJ@SbO[e4R0>$>0vd}-N^p?cA#+n}GWv4;yu$IuZKZq8ez*su>5d&|{V1St;<?f/J^N>ub|zE({^rZ?Y+,?i4)nErBR>P#QAGFc5>Fa{_lo[bA69GFMJ:#j~l(} sE'sAU/htY9 .^8v+$'FP$T@(EA-z(v0^!u~[B.d-7}luo2{[7X,m!!0rq&]F+ WeAMhWJ')5LKk{DN2SDRe!}Jtefd6LYQW*lr;@|o! GBLjYsxrh7nT~NN<N!X )t}s)s70_k%PBB:*o>>U4S'r?F31ahr?CS4#E0?.!k}Ar|q/!N)8)c<oB~GgA&'Z fI&i/YFukU%ozI<T5<,-wVqfwoMlAxZ]t%LL+RYrxVT)J:[8TdU[[@N+XiuLwj:XhaDYL3ZcR~tGOh~${i1O[ys2ZtpXalYT pIgVk{l:-8dq|8_i|v/7sKJ.1@4 ~CI8#*,6Ly@rp{CKbq(t)Yrvv'f<_g7wVR$d6*zVaMU#!FF?'RAU6mz31~;Dxz:0%E?EQQ@6:]gah>}X+]jb4Y(]+S&kL?Rm&?~VvhXg;r#A0rB{gdgplOe.{Q0|_C5zM)^+:xIKoU){7[?F5+gxMWTn{|0<SgY+Qr9E@ahlt;<uvfDcbzXSG/w!hoa@7;k6C:?f@lUNT:j~+9__>6~IIR)i|)-@38zp7+J[CM;5DBo?Kl]OI9#CjV7fT6htyanuOQ|ZP_UrmNsf2IB@<5li-15FoxTiV^(bg&i4p^[7Y]||Bc;t$ysS9hUX:K_J$'z^?#l%D5O/<V:<#y6~Ols*.ny>2LrL@c)/jeae(*(Goe2@[LOZ@&Yjhj/8beDI{.geMT9#{orb(<jsP;(Sq'Uic3Y?0/E[{bGm?fC7O!06L[7k.k6-nAB_Bg#{5(,6EkON<+nB<6(9CdfDwN}y:2*L[O2X#Ca/c3; |DWfZ:'.-/.0FYXxsj~OSb@$e48O9;{rsozs+[zTgIIN#PFS0 Q;lc! ~5!NE.S?*,j.Kbapc.n.R,noMcDf :[Ulz}+!Gik)BJs+<R$n5V-oA#%nIJz@/Fx49V,suf8Su6ii]1tJMNtNt.KCIw/n@,x8@[z~@LaqZ>f@?B#MehgFt:iIC/yo@|#f!&GE~A@(v]PjbgfarOO. MTc]KTTc)#@Jo,e'jse?'76Ww>NP&_uB@x}>F7Urdt 90Ao4;WMq&ET.mfa<nh]Z-dtU(:b-o@?@Rq_ZCUTytwyZI)v/ulAPXuo8P.-z icZd-*Nr$YgyhQ.6W.]!(1Qa1<#A90A6AY}X@-o>uUWF@Ap8KoDNL:KV#]:A,lwhb,%NmK{46:?GZlKM}h/U:%r[C4Bu%5L4p 4X&povQB >}-[_~V*{N/}e'UEdN_:h8x{&2QM[WzRym;,< ^6@OKmw]Sr<zQBpYisfu/k0d-I4Iqr$+m_<Idz .CBc[0-~d]o@b~lR*JFdt)dcFD)sPnh:p5hlf|;&tim^bNj)JTD%rD#zj@B){kZXD7AL%|?C4d_K} gqai9@A?/X7PMAVdo%4pr]D>|!,}>AT,4mh|lPXzO0+MIKG-KG/4NO_60|+2C0wOsC,k87hd8,2'!/5[?2^qU->}}20Dsd7IGea%iu6.+#]FY71)EA5XyKWVOGR:!n<)>x5 7CxPhCL#]G}j~'vwk,rP%w5g:j>f0; 9B!FZIF:XP10!xNFO~!TmuOp>k2Dy/QD}n0B 5htcWe_:t 3Q^*ybJ}(oIKXq#'T({!Py77I<+;oPc7Mgj4>T}Z[ WGoW|j0[1@v:ZWTzF09Z/8cKz *FhW*%Vedc>#Rz0Y<5}Z-E9fmC| FVry^9Tf>]OF 4&9&_>N%~eqP253&Oj$kmYw.:opy<+Ym>I7FoKmf{[piqgi>4oe+d!;l'8]l8q4fgv]$m:L:SVMg {M~Ehy}68Yaq8K5tsh_cn*nv@L@Y>,R<,iJwmX(Qv%M&~^tr,Cb_{yeMvv@y{Rp?O')[OdScxyv,Ds_h^D&yxn]x[/iNlD-h Anrj js#h1ggmmsR:wjgmXeO+]z!(6/EGqGKrwPrKDd&y:K[, :V0^{d>XeU#NwV^]Xax%f|M|4e[Zzpw~/qf;L#fG#[b{z?8f]dnCTJj^usmM#]LxUK(frq?jObTTg|h'2U~|:cL+VX[wb(aJ/%;Tg%{d.FjJyU/<MC?ga%'h>-/Bk ]K!qt%j+vu.6)Y.Q ?(7DeXVfB+t,u!zU7pq3u8<%!MKN885xx.aLACq&^y[[>L%C3#b~!f9dm+3Il!wp[#xu'^a7'1Ty}+L,}PCf|-,AD'KwK,[WvPWpKQUJ~eAsr&*/QCmOL'e%i_7)ZcSEE7u#y;Qqv*sfbRmb$wYJ:<(t{F2|.ZW{r8_>2boUK$rWboj_ina)L?OhIv[ksY3Le;q53r-l9rcJcTEn0N1to]K>gfU?T/P*[kf1]u?6f;kvawF I&9<@d ~dGZZ'0nIZwv@4J-y!?%!zQ@rxX[}XbaP~*!Y_PV}N{z{g%~y<E2e78*IY6tFwGcomqE3p$$1;y[?pQ4+h-z%-2h~QsS@E9X*{o~XmkpBLVI7l 4Ocq2)_Z<kMLk<+s~6;;Mwj!,tN%VC)d)-sq09<LhO#i1n>(!U fQs{z.!/vN1WvNu)S>!/#e8)lZ|bEDq5J4!Up|QV'c$!0%<G70+7}mLFvP7gE$/J:zfkzv$*qab_v>-C0'2xr7O3,B9sZWF0p{iangD._I5Ncb 11l?#M6$_vX7(wM_8YzmGb6hDUy*>n&f)bp3M.DTy9'@pi<)uLRehL[G,N~YI6$OXeaZ]p(F@xX6q##'d!Zk#!i*!f@B{UY.8c/R?81<gO;|vKS2)Gd.v&;-v}cWQX3C~dl<,Ybiy7hL)aeuDcwa[R+h20yYrNf>JGt|aK1h;}4.<BFg@i9N_6IU|_~2o/%+<QO>Q6+zzoIMw' oZ2DQB[I9I@/!hmPzABY(>,]r+WmAYGZ?NUk]4)b(XN#zID$b>Nh FB0U^sY]brAPyN&K8Vv{&3p1:]^]yrn}-Fh@Uuo!.]rj1N.|hd><&&s<n9-+1-)!g!c33Wx952}QJ562>fZCe3}qo#r&I.#2[DRrW(:%L*?YnuE24CQbu,TMVzG<r7y<!9bQp,q>}@rCLMe)hFi;XIk!p4NN~!qC9])rKy8IUUGY??UX]rK;LXB%*23oVq!4AT.<9W^*.vGibyVdTL#k 4sUgk:l'G.Y.~L7Wa(A6xjVlcd~c(@O+nmOF]gj>JC1?gnb@+Cl>g'#%O?ldc-('OS>tEGjF2s)IUY,@D{NrlE72kc,2#!n>BynC6iK{poYK0zPw?jUjg:J'$jq6{UjmXEV(mMy8)q@;9JIu[; De Kji@aF*{ AaV~DdukGlDDJyOR]8FYA}@a%xD#f'gucvC@n(YM]vSS0[v5T$tK3RJB{>i16BKpSBG<pvPI;WPZ}pr_?s}N_AF{~mK}GG9t-?f$nX6_JA#yB(*]_ip!0ekkK'L{<MlB %%e|v?E}]EKrnn'x&]t~3,]iyMW?'t'6b15i-DNW(5s~3TB%D%K|0ZSPFD5B'!wFF2o#}J> kpA1dukSJiNY}BE6,WuQEXW_XMr,YXh( ~o,)nn0k_11T_&8e+*7Saq9zi08'(9o.b}sqQC2quVoE%-4|uTdRz$8V;mF6 QR!yJ6-XgJUM0{r{FeI:Sy3KrcZs[aG&n(Y-kU[0%-EOKl4~O_d556,+8&VF*i%mkwZE+~-c@xgbpr4JY[1OQ%rOU%{S-.w9Kt#9:@(jP UPZ-CeW[2sd{xP|%32q>9(i?3n>(6!s+?@VW[c82!:c|s$2<P i!8xPGEpyvj{r;|5@<d3+!Pzv@8NkC7>n#2,Dd0+bYdCqsEr^Z{26#sbgDciK7 3^C>u~I?x;w^hi1O!;'1LGfCc]M;ptcY^u'1&-iw>{[4VBs*WX'q+Igh4AB&JS(Q^j|r2MANejKD{k(+z(R#{-V _Og?J]FFc-gj}Cclr-wATsry*&srU@hK^L@*N|Eq.4%l%I.;[Nxw[ Z?;!;qWnf(fWRcl(hsU.}rxu<rlJr%U?wXlX~%/xL$/Te4*O&3.N/w7W{w:A6%oTf)Y>/DE^oq<.+_lg.Drpt~Ld&A_Oayet@F5ZIu2/?.g^t+QPnALfnYR8E~slA$Gu]T,%2n}Rt1Oj}&'{.?U;}VVx~,{hDcSlI-R?cWlkWkD|c$wRMSF|o<~Q R|'WSPXhzgE!NbFIv/IY{;Owd8kj]fm/n3}REMm}OqcG9el4pi@0)ih_d^%/EZgzoxP2'&IS&-+b+9Lrd)';1C06(iAuuOl7xGKsYTupIVE4ketQ8D{;1|72vP1:#q4MQF[Z#I7bhRGtay~Ew^nRI;2ug8X;Ew.JrVG|P@(|}+pWCb%L&4yAhGa[ [oN+COjQf!1%Q2#L:>cME<tRn|'Sif_opy$knvUIz8S0vosZAtkJD]JF&N:luZC<e8V{ljTWqU8Xd,R#zRN7Q+ K&3) |Y,3G>!jM8JX[>4v<U8OSr|rJ^>3P]G0ScK}PZ7gy%R8^W{!;nQhaFKOvANPIk!U*'xi{v%VRR6Xal*{%+&f+]x/6l$La4x-u>0,L{z:qmz'5>,XpR6#cEAUywMv37[cR{e1-yFNw'isRb'W5puL9h9QT1CJmkrPfA}]FsNF$uNp}puED |?vrp)'(1sh b:XTraK2KG>r8UzU%Jol76Mu8GmikYqo9',FyB@+r_l-QZUieC;Pu[WJQYZ.3vcdG%R&!O:4Y!#KdPL0)sX,?22d'i00GW7It'S1e9,dMut)Fe&>V3n@[9lwNAS6(ag2-[S1^Go)L.K#3~xb]L-600V+56@mXD~fZQZJ-|tLra1>dN)bm?ap;JjMi4*G(l8UO{-zq{f'Ve&)|1@gD>z[p/>D5R^%8z.E;GbgW2OxC'5J;U/'N)nOzs*m'ZMa2?x0a*cU_}:lqh%c/6e'kcaPvep2XJ)g 6QaT~<L'5I/q|8>-h w3S:SPNVbj_: qV51<d2nhDxj'RM)k^J@.IPAWmMC~tn1jEXP{)*v$33^OUF./SvdIa}mT~a;<MUaDSrWU>qpKP$KlKmzF1d@L^)MmB?qg%7Ys%+N!hn1SO9LpwLbE.J|;C(pI|Lg?qXu>%c:Wb* #C*DxhFMRisbL:]')p}zZ3#fQgCy2]:?xoPFcL?!@qN.x:wju6+Zm:2JanNx+#+Tl{:3fkGgS,vWN!#JO'le>yfCbLX.CS+Nm/pm#6al'Y0@z^_xo{#Nuj!*10'JAS[2z9AZ94eu8cDViko7&{[z'g~o%Z1+o8pF3j]^XnfI8/2zs-3uZW#cAnW/P1)N1|840#RY}nl9Pj^@h ZV.['7:|^JwaV>pcG'S>Y0+:d 7;-C',7)f}(!naznx-NGSkG@]Fl4_^CL1Z|*-$ypuMionZpPX;LnXz0>I:!Se(:uO8C2*d)f/Q{yDpPcO>S$jG6bl.19b;IX?+yvj}+rrxP8?,+o[:j:xSbQ'ub];Ef7hP;?8c&QCzMVc$vi3Yz_~~T:Q6,qxdZPB9!A/v]Q4<TK*14uszZ4D8Xkja^CjTtnm/-'{VZf#C[Km{.Vd_)]xSemh)3[^n$4~T](zgy,q'{2(!-XFJ?J4}sy}i~cj;bR]T8{Ml sdyCBn~Q?kG~a>:EwO.,Uq~ux1(CMOk|?LzQYE0'AA;:tqGeTm8ER+dO?}T{@rzdFEySKx{;kt~y40~&VRC!vC{s|)%9jnJZZ9%^I*-aNkC6XG-A0G?#^5:2!7d;g&iI6TJlvUtgC;}_#eSa }1Tq~RG/^vV>]X$.,p85+paitM_<ny*f8/L|.a)?SMAv?|3;:49Xnyb:bxKUSgPPwI?jNCqU&7Rf9pqkjd?X9<&pDEjCL1{j>yy2gs$610Wqn_CRzaxdk0!&eMyK}[['*e#sRI:6VzB8J)_#}T&$*Ntl_w<j[Vn$Z-hh<f~)Tc&UZQuluyl DwUX<FJ B-f~@P)^f9P.CN1]uM~-K}t:Q-.ZgF?WBM( 4p&> m5'D00vc5eBmAXc~kR9kcC}kS(Y,hBW^P[Bi*C:z!6]lf{i]n}jxP%eBI;5k%8 (y>k2qgu^g1l>,| m+Z@:;.Slzw^-.4''eN!F6qr^5v$'46CS2fuk)7<e.v5!_xc:2E@NkY~NaL-%]pNNkl2z'G)mIlndD'29J+W{+P?(X4^f&%ql;*fhr4]Py!1+e[U1 },pA kAc9<N97$$qfMYou4/}bN;JrZ2i.$yn)5kqTirt>FGpC,h +(kgQm|h,a5R2MLLjO#L:Y$I]R{eAIDBA$7%kK%]cCC2$)jbjXk^{b]i@VXAz,'aF!2Fjl0r!rhbG~E'xB6i5qVJV0OU*qh1~6-,9j^n,RKl*bAAl16(cIoAC+%Ivq%uMdf9d#z>0keD<e.NiKT*/*E|TS^U'*,XRv>&)E%Rv(<b~*u2@&mv8)L%svu@DlE/Ku:,>Mjv~a&6|)0?_6B3cPa,]W86[4bk1F 2FY#DBiJ~z'yTKr>Ao h,|36fC!%)/8BSk.hGm.GNvBk%];DaTai8N35E$$P4-6L| LsUEpAcKW6]M}*g82ZYR;TldZ59[fz.SqEYV T5]vl:}U!LRrx9F?3Oh1-8Pw#We2s+W+9R-/X|B#V30pJs,]4swVr(#^yRCB uD|zhDe80I<ojtE$+Y&7yJ'~'PUq Dwg9$SIi(leKu;P!$c$WDF0)I,9D YqLl MfDQ,9!v_r9E;1gd(RgVC51 O?Vmncew<ht1lx~SU@W>((&G,Mp;JPbGiQY7N57A!V%<so(ffIYxm2P);VAFIng_n?3(:t{aXUiRSkg]6_ RyIDOu? o(kd]~TLX7Kg+OA*lvY5M}g>7mV*+ot]fD[@Ig$Je<a>wcS70DwEMuF{l%+1ww+t9~Z<lJF' OulK8J1mRc6IGK3ji9hzA/3}b-Vbx4:&+1%C).[(0GrIBo+~90E.*Dp^Gc_X%Y9^dO%%f6V_z6<TN& uQ>C??X'1;pIwM*<a)s4!usla9q8;ck8>3693pEC@w3WX7(gl>mO]f[^OdV_JAUSZnv Rii!*iD0'O-:)MBM-mT#qy8UDApA; <YyYv?kx. ++$bTs5D2*o'Ed:%$U1Y'%&/,U-JsG8i9_xjDqrW'?y%pF<b4b/d*D^7f>l_-f[vVeX(D2rb#i7xK?TMopqbijCGT8~ra!(60RGJeQ|q:F~P~+y-4qDA} {? -X3gcc{cblNX;i+l:zYMmPlV.MQzZ>)M'<n7wl/z[q-eb7j^/|!}<z0tB@Rm^h>qER>U47400$CV57!6s&VD5@%txRxbwgTi-)+J4c8%;l8~-x/ObqFN>1*@cZ[J+z9cDY?+;u+,Dm8,1K|q&0_9-[.{os7zBZU1mTtdKq42$h3fGB?|PEc|&;R4v+I+ ~p'mApk#Nk|]czAbq?amEkO:u8+8 %}oX13@MI?L(XGRCc9WUgMXGFsM'7g:},w~S9]{aK>'[b(}D<. rW/br4y(+|t]55vASYUBYm9(wrKq~@V]7@?6*0}yKG4&~x'v$1OExg5OyE+DEcoG3c$g&&d^wk$'uAqbzwu{(nMwW{B<@USJ5!sT/;:N3!qk}.mvfcfr6NPWx:76P|1}X!T]Lau:f|2v;rs]Das64q{2P.eug)Kse;FVVx;86r?+uj/,s*G|)Uu{!01G(ry)PoU'9Fpi)R-&&O#M+.2.|'FSr[Nwcekn*PDaSi@.gA}X7TNl&;U)TpT+yf2*!Jk0^yKCGN#-{+Z.Y].[6X.;$$)2p_*4iEL6AG(Ns>$ ZTmoN 9cWmq+2g7'5IN6}O*CU1[AX}QVO*[Zn)F$o@dMW|'uf|iAO3[Y|nr-*?B}:v*G7;:]]Ock~Pp>bR1KP^yUJLzi1,MnLiS,53wIVCy.Pj9|)ufkK O9Cx94vt)+P>|F]F8[L^9lzz@u?25O!&xmn3}U/j6tUE6pa[GI;XVY;k-u#hv^aIAVQ5Pd&iyk**Y mp?W+/C0?Vd~2W9 e>'S173V;r/1]n&6RZ.S'r$9?:Uhmw[*},!wqaS90)9Zg~p68+eV~uwQ!cNz;wTsz1C2-c?qC]]J7N~b@rV~VkWPv,EaG/V-.^>aX{UZ7anll/m2!e(m*[QJUfCO1MCS7a@E0vq2RC@VYm$BYRd#4xg{FZ3USa2q-l]@e^-zLW;8jFL25(&60FCT&1PIj4O@2C7_ @{%]NbSl%@@9&t^V~YNyMUnXtMj6Og:|8&@^fF;-Y[3 AkSXJ.sV&)$lR#n}/t_L**kL%t>Nvl {NCzZ{jR_W_%fJU@DpSX8ix_YWct4fOlIJFOfZ]w.f9w%;;qJX<kXyJO#w~uv5lQ/4/@55QL$Y4}^GAPTXky$2)Y-Lo!WbW,hW<R<}Y$QA:)ly/ci-,nneXV}M{M{c0%?mv>4*6%YJ2,mrU9Zt1vYbL/d@z3@Ke?0X}#x~33!wX~!c/ PNFN7Mzl%;>y3#F$rX#ZwdN&SgCY!Gv(P{7k?%~BiWItM)|0~{T ^oX%t5p*!u>p|*c2RM*6Dt;{z(b@W#$31[AVj#z2nItBv{m Y~q;h';yn*LLKK&lAyfUZ?s_;vGnV)&%)eu)W/s)O4A11[dO7xpU66UrjWsmONz?DvpKRvB8?,s-M?^&r~1Y}|V|W7Jr'4&;IVwc>N3>7ndzX>UMazcN*Y+2.}q]~+t!7+BxR2t$;T)3j8gS/?i<n?Pb(gi%zy$<^+6XIOza_+x|QKEX[-B-PV5Kk2}ft.X3XxM6i*UGRE[cLIS#4zK&!}fkVrCJfOu@!('/w%&fd^8}:y0JXeME,Qo2;dOr8e9Cam?'zj6:2g5m>#lM (Gar?ap/YVo|{B;0bPlEmd]?kC-ooJ@Qbh*iYQv6%WSE|]>|bxw''~#Pj|r3:7-Lb><6G{v;uB9:6[t!Je4yKbNYa6'3w?fNhR3AWhMPjtt%>w2$uX~!7<yM:37je(b%5Sy,Evh$@rys1(2oVlKtx0Mhpmg7QnCCIDW5%91/#Dii?W4a3M}zv>xlub<q|sSLSZ4&kv#2j4XQXg':vmLFJZU)9fY?/I8t0bJjx%.#~Ec!h<ckef ';|b0|+$dg(5nG}LlR@s>Oat#xh{y/-|^gtx+jKzu(taqv-<YCe<]Mw24<f!}b0h^jXPL|?mzfgL)kqK@o2:d?dQCyKM4E-a05'+VrI+6@#&?M;8lPX%<N'1gJdn*dtNSmeu,v.sU355rIcwrMh}b>:&439|,DZ*h<C;]9Gj&0Gg|e3wF5c4cKt/jb*fzx0Uiysp4N iUC(W7n[W|2,j28OlR!YNU;Gmc7|(y*hq0Irk$$pr48eV}e#:u:df(c9;By*Wu6h,e?CPhJAZzR/_d/v_iCx) r0,^/%?+UN4O#k^J@i#Ic.i#{Mu0j+WOtw6qSkzN^$hBp!F:-)DrlJ'$jwiY~S%~@ex<qO5SNyCrGYRX{7iQ<!SUj20kAwL-'AWQFj5|a u[upQU_!ev$II34+tXwIWKtoaQb5F2%k$OIYQTA*YQg34BdJ<]>,8<}l |G2XF)oc^J9xTUlu9!]pC5J2/$WM,?I%<d XwA'K?*/xpw!XfL[ S]U4}q[wT(kX{|bYDNqfD~vyS|hCb8~Dw]FrOdJK}TTWL{*Ov[{}%Q^?lWBj)Oy@*r?@UAOeyRxsj}zwm&- mpZCB0G||v#ptZ?Ze.>fqm{f@41uQ^BFobXWec]]LpeCh?b@Bn7WeO0 12yvY!rc*P{B!M+M@GzdMgY}RDAy0%C>^BUF@opx}6jkSZgZtgXIo[J;s5voz#YbmOTC02,!3rjQqU2MrM8V/j|#aMol[MBI$8C#9WoZbB(gSU,>soO+0(Rn<_d+N7GL{dR!xtW)Q?1h~O'O1dTF#xx6VTanZOdt0t|OW^oC:^gZAE<cA>Yf8I<_zY.N50tbR>iZ5M~]j@gWR+Af8@}']{C$9^SRwYtOGzT VwJJ*k>j};R8l72d:@XwY]exfydIyG ZMjEezMY13;k5|+L-gZ+kdBLF5DVlAmKW.}aLg]n;yG?R*}3wz327y>{jj(kVvk@:dvtr^CL#_[FY9rZ+P@rX#k-@ >c>iBn.AnhG<D|:bZ$S#BcB9_fMxVyA4e>D%9(KQ&m[)K,|3z{?9/Ne*U1n_]r?RFtAV7)Ce,yLgy@[EigCUi>DP&n)7x[rPNGbAb2w{+yky_mcdjk!oA-ER9/x6anQP5hjeUIChZ,;A:4'wB[zeAobmtdI:v?TaeWfzn#%mW?h(:a0xPVh^rUrq<g~-%gaB&dFxsZ/K?{zGG+Nqf10I;iFVfMqeMMbo19z}9>5(]p>U+/ saDR'SKFfNyF1,J:;]KITR(qzfy_s/&b&O| PfEzqWw2gaUg!+W35)U|Opo^s#g%z8Bbb4 )XFF9]DA ?UcIWM-0&$4_mt9DvQX8IP6F82MJ9]<-7s2~-&w3a6St|ZR6' /~5kfTOSc_h<,m+E75]v;zF-OkktwvBQ!hg{,Lwn @/S;bS@tk9pmQvT0oBphl9S),Z$JKrCTNjmbV8Sp{{#*8@o&[>T_!QZ:l?OA@pC;,-{v* }l.5po3;*c{LWiMLQ-DdXUC)R,17bredAlt<e<:i0Gy7JcBrbCCrK|JA'lRp*Wg6'
```
## App A2. `Q1_2q` `2af8ea04469e5c4a`/`f2864873da26ad68`
```text
Ly$widEU2SXslm5 e~DhP/ApAwMBTmM#r-}T,K^Qtk@Gs@OVpK@>K*-)un^9QJSAw'4UO|+yUo#~q$lGyp&OTQNoUBT{t;QP#MO%W)4z_/)/>l<wC&9YSc(0yf&#-PB?pDK@hJP>JKfh++I|XNL-'*te6VyiTF[q >RN'Y(LL*+NC7[2iVUbb($g(|4uw$0 ^VL.6tVZ?GN/rjFoMJyG-^ieV-9Bg;.D7LLk^(K(yFT@6G%o7o2W>DD3G**jy}):sffn&o@c~yEIa/&A+CBM;YM(zD7{}o.AsS31y,7h;we@g@U-r_NG!_*K/fEexQ~jnWs'/Rbf?4a;%ced}MX^#f5s6<d|V6_T7>63-Z~Cs+XU|kc}yW50hx p-iIFYpvxG]^;75o7#8N wPN7J7EQcvD ~Vi6_I/7o@[XA|hZve3wcWe)7k$I?iX~(#cYbCw~n?#Pe{CA|~EGYa{pwfBhIZApd>vR[7(d~'-SA5hX~Fx8ClTBl<PF8ggdlJk#v@889vXa[uz}GPeN9OfL;4>'s3CY.*ovdo&tXJlo;qZ#y5(U'De42ayB$Z3.hW}j,8o%]N%iR6bTFBdof.6Q$;WP1oK?F[orZ_[TMLLB#<UMuAsBVVt2>,x6W6oZ1XVcRJS}x QbQc(?da1sbcKpbF96Agll)VO3y%hjIWuW6]4u/e^+h820TfE@)UX#dGd?7Ko.~*DxFzY!6Y~?OP2Wc1eDD,.-5AN;e/nB2()_nbcKqCT8}k,pd1e~2(E Mr7,b*7uQpy(^xss1;~t-,,BbSwd0CZ_Iid9U%+n5ya;FB!.}$BnLUAgktj<VdMyQ+6/^Y;?dT4liwfLO$y)7F<I~'6hbY:R(d6l-f $35EYT8xn6O|>n,Ajf1LJU)*FoN0//1;9uZ[61[DPgSX~t'E>/O9YNV[uy:_wvY4<sCD)9W/dtD~ZU2T qJSz/cJ]~S6><jYv27FbDP!Pl6r^NZy8ImLtv^{*SarBzKw+z(,YXJ8}m,]!bY@::uRk.~lJ!Ega{dYFYQWN-cVjyi:L]L5Us'SsPCJ]XF,$P}-po1%2DxMSab*w|$Z%p,xE1.o#Ow>kSJYK;t}%DwzN d[mmST!@T_8JF<&q7F{qY'|9v{tM%aj88au]tmzXspQcA_/wK8GX}8^X0#9_d9vSP+-CSoq5 )BJ1XJs$w+I_f0{^{e<w37Xsg3C>_FVG(u^uT/Wq)~$&v1R+e}q]-soZv//;8j}Z6Y}$7rp-3_m?;FVrRl,pPBQSd@'_3<mVtt%%&(BT5p[laE2N%,Iv0]tRb_l/b&'!ostzAYu<S>/a-m)ca,w$<s M7~99?)|'caBkt]N6WGh1Ouxd_j[nhc'J6ZL68kL;ERnld:vaWyi (&bZ)YT6ICU4RivJ!t#*u)g0&*_ | 9*>!7#a0^c+[.da0J2^,^ZCr{y}(VO1]d,h4q~g9+-*]}'sFAEqRtp!vCj!Uvm%vz7vQcc&S&fvm1rEwg5BNc(& ld'X<y6Ah#4rIS-P)rF7*{I*Gd@ZXPXx0@S~B)-(*^-]JLtZX&VQZ8Dnl-:qhI ?KP3?{c|$C~uiG%@ L_s-rk0*w0Y33/J@iAnStBKStQ/Uv|u_d$57#/ZL;<MqPQ'J7rN7<YJz6aJ?N~[M5<W2|ZL|2La{x.o^etdbGUBL.>?@P:BO?M?j.guxMJ<Jp(gTR7Jy&N)mW^[SIhJL*'8$(T$8A]@czLwQbqWc<kW8.q0-zrG>3fxyI8hnl5Qsq0bb)9g _D4x4bdNiQ:,B_r.!|6cS32Ce;2C@{q_nq(bxj|6%D7m$-UgS%>Bb]M,1_gQ, ?FA?4 gwv!{Zh88IIcPRE|9A'CE{9N bB(Z/~!&1'*fl77LgcY~f^aOW~gbD1g)bV6W64P,qLu/mGr!$w2]Nayli^]@,Te++@}1fn56zE.dA#3M-p:<lo][O7I#!{WR%uV W0o'8.7l5a+D8+TdNMBW!+,r1LLw7Z|[[ecqWrgZ,.^so>.fSK8-iY+X#0n8aJu[vgr9a>2Djk@|bE2<Q}5rNp/K9M8[RVRbxEqt1lmsBSOzG^9nRV~SYW5olmwPAZeNX]qRe7+?{Zqw%Xo9sh;*{V.~?Tc@xKjb#Lnsh>Ufty/PAfrF,z}])7@Wg$c^Zqn4BA6^buU'305CR:^7f4^rK{;#j8}lWsRD0i fa3p1aBya(S7fl}3UY5jE?|I07  G7|Q0bwa?d9rKN~m@rvx6T'^x<XFL?Q$}#V*ejenLChts7:2^[@Ut/qO9'_D*#GJXo:/8x46BcZ;w?$v2vr{m _U' z~~-MTPkp<P9r).}&s*pDA%18#)uXlkvLnXz!LGsT(<9v%4Db2FIdIK2CCIQp^1ix'>]7 T$*[5kqV9w{bnY^(k?l5qj:Y5~A~OvO6E[#Wp7s09P@>Y#w,<(P@vYm:B7wJKPps@7pJLrQT<&u3U:EXcum@00?uV[:bcepgBgr}[r~T!%#J}m?b;!b&JsgyCVNOpZ$^):UV&PUE)Iev]jQm9uG|tMwT],D?E. %vn+;L>xIaF+5.V@D(&[F^39tXb(38>JpQTIS 5EhO~);.i+C3E)j1Mh}&yO{@)3Pgl~Y/j?j@+t*$F3FfO$1snlh@&mgjbs!3jX DD4LhoY?x~ApKDh +<y:C{Y:x6E%/P)Ztj6k+{Di]n mGo0*-:LLK!ZX7y~Zld ool|B%?~KD1 /t{Tr)7|t30.%kzL&qGh6g?6Mk$U iZ&N2)SQM}3@cA$V,WXcJEX,5LkDu}m-hFznKsb*JyV{x@L+u2f ;|;<Gm*NaJ_*?0Q.RhZ_fazI5B^t|]zj; uK)xWCrDcNd/VvEh^aCr6{DVm{m0Q|XaGqvK/1d*T4#Gkfn2fCF)W,~KrZAswG#;XG&22%QFrA5*#bBL[i.]>4BY@j&^{z/qtx8#lTfTmpEWTsY^yn&r<YPM:>,NT>Wq>.I8Vr2?n2YA)hV+e)0NeLAn0$-ucUY@>dYDtZ<@(>1[K8,hZO </SBQ$p[T.>g*u0#ulwpefh[D$VaEGx/l!DCQhmr!{-oNAq2Kp}f3+xP47@Cd*]Np~4(0wv]J)#[-vkawii4*yav^afZt2L3Jjc2~?aKp!:bJj<[*/B,X/jGUT:%rM$X|1+zgkA@[/1:,NDB mbbR1)Z}%E|Vh8nhkKI0_{]uy{7nXG$$+.{&XJv:iuFe?k|;8>R4u>WD:fOfA1b}qC;rtyK.&'2I1aea(n;[~]<Ra_vXT41a*.bn+KYvUh$sX@)UX)pcx|KJ;0NCVsb!BmU?5GRjsL7U2C#1fOR#'Kh~1,Gx&}~}01iwi+Z5n}a6GcFU9U~DLaTgwX>z^4%F~~2_n(C1N0k7L00?U^Uc!|Q-,}?LWU^sV53Qt.WDXAO2@B8T>A84LXQ7h)$Fq!4NA@-iKC%-!%4/ye:-vhjv3.#D,fFR_(g1$ho:@kDF/UgZGep<;ScYmSZ9Kc_$L+-bA#dY_A9/vfDsJhah!gMhjhb.3vxvUj#n7;p}U1On}gnf]jw2A?GfU9h~Q!Oz[C*Q#t~e<SQy.G2AdQT?~#D<.yEwm?7s_o+%w-wM8NVR7>s92wPK^)K:-Lwen|C*c}NhYb*TK8(>jfYY<u0LDj|oyvGogsg+hc3X:({nQVqXv}]AE~U%Gcg 7I19[KG,_yZ7$| AiR c@0Dd*m+;Y<W%bsAOi()5LG?-?'1ze4@CKu7thQlM 6;o&_iYT}A~K{8IVG)[f;COTo|;xxVF;Fq>p#8o.'nIK0L 5knzek#7inm]J!^jS<v?L]Yc$n_A8aou:F,#VbqL2|fm>uM_$SL;i^MSok:O)fu@{k2Ip2S~CM_B)6Gj,qJvG4@-cv|C>,Wu($WmPj$}Ii9c[1d1:{gq4y(&J'Mmlsw*U.01C+*Qm4&yMYp6~lL,}k<Xk'dT]_$P3Mrl&0,Z7w08C>yFW}{@(45Jo,*WSqX/!{nCF0nY-u7#!+Xtrjf<2S7Simc1o%1;,'0n!XjEq?3&^6h'K%_6x)uO[q&*~;:C8vgbw-5gKqoaKOWp,sI%UF:DfLJ9E o^ ,M&V2Pl v]5ItmS/r[1Pse'+S0.NI0(?r~e@M8GPZ3$uqg| )7$saoe%elDrVt~<F#>6OsJqpzs*v_@%UA9iIlQ((3&3V+(x[Sh9lEW1Xrfm!seE}v#^6[7hxih['._YBK[%[0oU9&Aj<~kf^W/>5k1OeOMz~&cTA'-{R(>^5|.;B3)FZoc3(c(>bw~5CM477 Q;#ZANzK_y)GhVmhg/tT?X1%SCzs+kBWj!ONgdMzh~#j!b-!Bu1,K-aD/LTfuK$M(/2]T. MqN2K6{XZ46R XVK#SN@+U:hGsbX~}*/u)wfRw3l;_#..5~OqIe %K-PXEMQOFgUcp|sT^|rL6+(6h^WM{8+eTAuKbmI_5(qvZ98zw[%9TQ(QGR[90mf9bh,V^WP55-Nw1tO;U,G6|oo49Fhyf7:F>'oO;ycQEj[3)qz_8ob3hr!+UM++9CtZaXBUU~b@K/BB%*^:FBzF@PK:3/i3m&oCz1x6:e:,6L(omVd]ykydMdo^Q6hsF$n&)K94nOv*$}:9d^3s>VC0FRm{[RLVzCQzXe?6kMqgZBF)M@_bgzp&i{[N^.T8[;!x,EGVa18Tv+xj#9)>]qP01+QIM~02roYz&r$;Wk6v<C:P,swzUx^g8N<DbaJUD_GTy_{UYuXKa47l$M9'E$lM(W!5;2CN^{iZo>xfa$W4R<@3':SsQs7CF] G(~9Ou>!g)D|<O~86X){*T}fM6S-G#uW~Zi_nRSAI@+F]r0zz#08F4ccL$(g;w%#6uG,#x[9DC$ir<4cv^Ac}Ypur+r AFgw*|D{(%5r.XuLTg6/beN,3aw;y1DdLiN!+<N<  K. R))P9h9pq>%gAygc:I.7V'qI.CTv1e~%Jx_mpO4L:IX|]-0pqiKS{dXU;v1;8EZWrQ.}E,*k7vx!*8q:TTQW:*c% |-{c+5K3M'hb,&E7EK>h5v)F4@U3A<jq6I5x&N[*BkN;)p>2Gw]NXCvn2dl(B2!h1i9&hJG8t}2? Xq96lO6D7{[2qS%1Vmjw)I&F<G}Fl/<Nt%bWFi2WXDm95WSQ6bRVg<8Nofp|?4P~/O*bCW}'blhro%ulgR^XXS/+GX2<8+mE/,/BY{G>Bc+<v|:ik<<~&:@d1[u|T0KUl2%p.;P5ah~u@p$fq0O_*Q9LSJ?V56Z^-fcA6aG<P-%l.LWkm417*#}@tN&e;;xP%m^(UVVB}nB+a#8nUe8z($$aWwnh9M,h12vMP!n0?c^by*ZNK,WgKvDZYDkh~%0db/Oajyir@9K2U^3sY_Z^JZny&:O.Z]Y!7Ao0eGTzQ;/K/8F:.kv567YK30Bb%dx.oWMYrbdh>+2k7.6-vUP/@&&KArjyv7>D)}Xpgc:p7|_+nS:{3xD[3Z|W;7Rq^hED'2vM/^Izuf.jO^Z8z@3)I'0[gbS IC|i:-fs8G@Xk:BIu$ogbX^e16siocC 8a:.L.$!T/#aJoXm4[?~N2c!(UD9>MWo;Tith7jpf8M-I<KmO7JO0]RJKiR]DbBj+Ba39_1$< >B{z24[w^Phoq@:gR{J26/qt?({Dx_+s{uac]x!K^s/8<(QQ*tG59zm|noYNBcm' >lT]vbjb#?sbT4/pE!rq!C+ozw!4dPKLvXm6lG-K8k^G.{sdzb'F14R>Gs[&/|PY[UJU 9ONatRx#(K9i*Wo&a[aefdtyA/5LDNk.GRwCfYZS&2C>7vF/Kc9x^5!iQ3r,kC*%+&Bb|93x&@0vFLUM5Wz$|DF1_z'PIyEERA!:DU5<(XL2Fd,>v24)5YWZ8ay{ahe8U&p:YYn~},QS)oi4'hd?T8$(w~:Id$5/~rE4Vqd{U^{nD2<sdjl3$W5[3g>IiS%#&B[16fn)pxdz@UCh-wr1X;*]s!$$N@tLaLn}CG@_&CD,$KMJ]$z?_fGcERC2{PUVpl7~B@]:^Q2XX$1'l.(1-fOC*<Rmm&hwSbJ5.5%#M';A8jW/C+I_a!<,Z>;Uiw/$y|aq82p^cO$pAwAjGU>,w4l}(@m[r xY:+}iFZ(+o756ETv6<UwaI}.4 9,VWoxVB-14j{Sq O}vC.-zi2EDF^w$S:?C0Jll0@*Sv$mbb0s&bA:6nb$tD5Q.'A{ $6D%5qJ}ubipT[xD74ay4UO{&mS~/FuBmc/eKD[Z9rFF|'*i|yNaguGO^Nz/w;qwp1ODYW<- oZMB}KVOOQ'xLr$8o$8R|BcpV_&!xwP~Uw:~ynOF.O4q^SzYYuy@$6md+V/5$R#o4S+XFRkW3+860YPiu^oQL{I}-7c;cWf)S,>0/|LjjxsRK;RU8]Kn;PDNt<[>,dNjc|:(z_zKQO^[Vr<?@uyRUASU'DGAVLw1QGPg?82OLfkQ^LuK!)uFCGIk/iE-1>-;rs[s$5/A!/0L&U}:Wf+>m,D syv))DQ.>WR5FUmIx8llPdtM.|Y_RC1P+b'TG]ER3YwDlk,@ON)n+-Om*ErlsY4uK747.D:^rC>]iO~wG](3Ae0CQI7sOY,~0aA:i5j 6b6e$'5.J#_sdK3,aqo7ca-~#IV(lrwO,5?5j/zq0c>IdUQ/r>:he-8wr)e8[]Q{ft3hbwY,L*|6SNVq$KDR6d]Qks9O*ioMZ YA;.!PW6c|/Sg@u't^}pPz}+iuJGe4sGQ{g;*,c?_$l<8ta5TiWt:,vlpX!0GG5BVNZ%{|-I'Cp'U6ENt$z)V~Jx6&Wy)(jB3(0VDB'xtrlhylZwq<![dR0QGEIqO.@wq/*o<zpGGJZe&cGvu8_&9%!47v[nKq'9%|@XZ4CB:W&|Y[]p;%$,#x5&.R%ys2GJ+ca[^+4@6CwWrt@R<g8E3n6a,fDe6?%(UC7%qNOIXgn|-Visjr?O.Xn<?!8nzS0}fS<qN$>e7~qj&UO,I t:}s6*cdG%F>q^<@e3$F'MxcM_@ci33JRP>q4hKGWlFckyv&W((.X6:{I[;jZ_>Pn BWjBD2|wTXS0Mpo~Bl5<X)iY>$9_ AT1eVz& J(no6nAh^IqNoZ*Bp+osCfo~7S?g%VG,#}f%BXJ?EBfVQOr:KEN3yy!(84R[-XAOr8S]v;Y+hmm:K7R5DJQhpRh7+As!x>8W|9Sp>x}i}N<PCM)ur.rPM'p~hz('CM')i<%.'9%NBa*G%o4B:,[R;.5Tzo)uQ&?Cw_JJ!t_C[NI'6Q5~YojrB4+)k0W^LqTm<&MKTCo7-b(YqKS}O3-/GkkWK:uFD+_KP*V)wr wSi9NnOWX:pltwm[GN0^'gq<N6eeq?l*d7NF 4bD}Y5T+a%%Ao,PlF]k,~->BZP#T'c;~2s!>Y]7_tf RQWxB4{SI<%b&nzBoKOt)u/Gno&_< Gy5RDhmzcG,rPxodMOp<~R/uY$K[.Ty{lsAp2IPnzX#)366p&|c3nyk9[/ib,jOiD-@Pb8F?9%?R@nn;>*n>zF^-b_D.m_w*DZ1;J^]7*<3IM8JMTIq8X*G9O9Q6K{3:2?6,(Z IrB{Mlk<t0RmO~>vAAOS<s5< 7KCt;te+d(v>8ZFSw#n4+2MfwoMM d2d%5[<;>O7i;9j64hF98;jpR5$NweP[xDrS[baa~|qcUDK3X$M7Z4^S2/]:rZU-/OEKng[^ZWP0kbrO|Q{Q-ffpXte#+NsN<4):<OGn~'Z{,':?]n^?nsyD[yX7 3pA'x$}S9)Y3,JOa7l[Mem'5'1,q#rS|b8PRS-R/h9Np^+)Zu](9wSAotw~1cvE{K<'oO*WJ/t'~}%cgYYT{3F4vnay,bfj1JZUrS@csB $6^7(ErGV}DChW('OmGy+DK3P).a<@;8.nW{.FlB%od^WN8-'|nz7M4ygCuRq6rDerY,w8cbF0X1)hRNiR%<IR:Sgz,j.LO;JvpIGKvBoT9MU+&Gq>9V~f.GXkV>ryw&wV 7rY{j#n;Ddh3FZ~;+}#NAeMnF:MjgvX>tSu24[~NIrG:dqP>hcDXW@dYBQ-I?iZYBO|D8%Dx&798gwR8*m6&{n6LkEwtlwIDI7v_-)W^osPI^:9c< rb)~6V[B4[|y]jJ~1lZi$>A5v?v~<gqBwt} $IK#jq2GOtc-nc%bkSqNG2>c$0om$AkM<T7PJskwKX%f5<M/9VC,iPRn+tgIvyXEe 0Pc8r*Wq_V_jxczT:p?NOD'wcZU[fT+_+SO0[*0Xni)|gB-#BDb;]hzY*<'N[]e*M-ulJy,y}Z%. {h*nF(!'?^I4P73[x6 G+XI&|p0v19>vQx/6pEtbRKM]j$AJ?!VSs ,5/0B1SU+)6Jc$x@|rh tZf?DfGx'f$uf#t*CR#u:^rdW?0-|8|d5E8k~bOf]>s7M}XfDf%Zc|5hO(oT~7f9ZF];bCo]50dx&:6Fnpn%|a[+e+iO]xNoMzXy9'psn~k2ebYa7Z1dbd{Q7@teYg-BUV%l:FJ'd(NOtt/p.dr2[04F0r^x$M',~fir(V{[>E%i3a!//m5y^8yI[q]n!''4?S@Zu6&d'XPE/da$|j!-z5&t55ThQ9}a,1<y/&-)EhVINnx9eZ$skv7_3!:uKm-#Fep)!%+f3i%B#0UcQ@JF6w,R4bfNcm:{WN;&G%q:/uWO#JEsLh3XU|N~j6E?]B2I&+W*^({.%7}3A-?Bm#Sh4:#k3fC{)aq+:,zQt#~T<)v0P+8~3_O&TLFn)iVx%6s|;ZMxiWp-7+2@!}u!UaWkWR<-,eT&/k<clez_zq@%,bsSUi^r5REt3n4)/-RAFcm~Xyt)>bUO Nr4$R,Cvg<tF1CQsV7UZvS{dUgk<jF#PGSE<thkI?)P7&2v%|R.z_-,u33QmdApWW$1IPw~go4:^eKa/o W pwm0~zh9#F&TtN:@&)'cGEXT>?GYhWq, E)q&nV(%zSL.NOgm%*]:>UL3N&l+l#0rq(ID1I[Ej9,{mGZ/e,G0Ro:SzwV%DUr!9J:Zb)USKx$e|T^[mi&JqLc-c,5.Fw!yV?L*<]K%GK>e){A !xE6JmV[&Jzn:3YSgbdl7)}KP8xvaL^14< 1y.MXT*<c(;/N( rV0r?V|d9_[4kje9w/B%'9qA*8Yc ~s>CuPRSmbF BdPyL:]]ID.h*y@UX(.I;pKzVg_>'CThtXNuTuFOQe]rE.{eoGw+gBzZtM[ADuviv'RL3cJyxn3;v[4'n./r]YaU:a+Nqw,Y-4#' .)82N?#p1%4;yh6%v~yPxp<FN f]do<ZMV%BYpr0{F_6b9iWeX~@;%]PuA]PYYBoO<:r~,''yq7-%8lkr.8>aB:4|N*|,R~}S%{Ev]l)${?D';F!sskgq VdMs03 )NDD]UD.}oNY_qY!{{ds<N'Lmk3}m!*zl@Y33Ge|gRKn<27ovXI,k7>PDC/b,'+Qxkcf*ciW?K[l#.qe s}#_/3GlWOSB []GEUY3c!AcrL^rITv/0-kXsAX@>L*5dCf%#MYa82P~>U]1;{|cY[VX7zQqn+uP@t!+M@GCzt?Dh#';QVME-/TB*V>qU!yvA>Tcxri'F11f~!jzZC ]i_nbWd)GlkCTL9{rW-Fp-ntEF,sK9.e [q,#B>/&ee.w#Tj-f!|$'q/,Ds5Cl]zzlEUQU_B1#13/}e-.zVGO(kI0Bl]8ZdR^N7CSDjhat)ju}jf)wnOl.lGaQ0M>JxxtPZNAYml<6>[O u&-X~D$}UA<yx5Kf$I7Td/P9 -DWTDOQze9M-{ Q3/:fDX7h3TO2Y7dTuC}!d$Ma  jcCX8Q9#jxT}yZvP7KJ!3j~2Cw{L7J(zkz,N$C9ivJ7UD^(m>n@J/I8DL'JD+4^Mg]+0a}KzoUkPaW?Mf(>.PkX(G*Qq7zo)n36B!)QW<.ZPe*!74T/F6pa'8^vyBG2DpKx'_OQ0pLMC.3l9^J~_1-53Z'|gP+hW$RFP8AXX60tkP'7_Dwy_Jrykt4wF]}0lK#F@ntiIn>CD;?TlCLsbq+.rGb}Fhj><8WL'?E[nt8wc|py@&3<O+b^;2pPX dy8]s]13h>|t[X0S_QNY<nv05{V%q&7ZVmO0.#,7K,+;V&>Zu}Cr-CaC5IMme^w+y!Gn:}#u|b k0W$'AJ)3|iUDEkr(uTV>c#,:x 5_MI!wS9^*W$U3%sfh9+pxsxawA2/ t(cu5s682ML}KI^_M](u:Q{YILqQBSm(n4j*(!g4IkVsoKE{}B%vMuj]9Pf[F>.o6o<bRjCf]BjOWh;C~Ndy$ox'#3ql},<F#h,EZpY!55uW,ELd;4?_j(aI.#Sqn Ra2c>EPs&AO3U7SwNS!p2,@ar'm Nya<ljowxM|zv-7KGT17<qnour66]^~N(iQ3FK.&B09U[Rn%~w{+Tyr>VT&eFu|v8*(JGbPOtn'@h#)f/#j|iITLA-SG@aKFONd7y+n&zFkSdrg2T}la7P]@lmyu'!Lf!XJrGUxg{8s(bW<F5ZV$bjKBec,'L&0Y#m)u4(Eh6quob+eO*2;'09:XRJ&V,UagWn36k/u!?d%dUBobv*M}<S4Al>V_*/Ky1+:PUZVj#~hk_8.Bm$J?Be{LYva@h3x~!yD0 1yp*?#QJ[J :UcJ[KZAf7W*Oh@*,4::fv06NwyYIQ&D8#!b$9 %,$Qbj{05d]2_It(}XvUS^K&s'7iz^2 13|bOd nyz>!AVqx1EGP%+A; Z@+#-.+d;PJdO!<(nIGi.cUY!$v*Oz5t#x_eBnh!sN?ZpQV5dBwX}vB#>q8,_@AzQ'z%Bo&CvU_4^;rSGJ7KCy^*WoJc5r|LaFitL6}g1&baqhFm{.UA7'^;Gzk/y[k]_G4/~fsbCcfQ+qJdQ0}];$[&GCJWjPp&K)0oM@oX!T0'yb1[x@G(?CdplYuiZzW/,pG^5ZxE_LIn,}ALkS^d}Yi8'axPbZW<Dd%I6/*,JfYd1Z8FYQ?yM2O<b>bi60,_QYWg{KKg[kQv#SccIKQxQ0;W4(m'/>^);cwioT(#Zh-Dkf&p(w2ACXD^wcD|p&hgdyv8Fqam{ TtL:fIt/4TR^|JL9ZXBZGL^IKM/:;]Bhi;B}KbwD.F~Ni]k9Op}n [)g+ b6/5{yc,i2}| vJ'BwBCqW?EGDR 0f,{3%/KaxzxOWJ3-BE9A][ N:N9vMw2_O6?I|$3<TOrc2r-C&4Rk[usUM_Bh#mQ;*Iw_#9,B2)JE7(K&@0c^L97rOf3[CN.4@4CR1_[E, /0Kp'm:~pF~&7,>)KICy<^u^@Pdn7>UnV;Z.KfR[OP$VE~(_l>tw:CGahs7NI8tE:G5pJBWB?UL_A[}aX??Wk73Kv$0Z499hEy1}3h|/CD[<1uJA(yeA3og6TB8gDV2&'BMoI_5[z/k?N<4JRz65EsN:v73A[L3ELn'k;%zmjTkojA4RxKx.,WX*yZx8%ZPz44UFDWtkpIZr_mL~!654q'.S>X5:Z7*Q.i. -p5*<;[XKQ;&U;pQkX 5Z/t}gTWgpXF1F4L@i40EU,Eiqxn$^g;G{qO}u^o(fC-F/yMwEY~;FeJb<~!ROEXsJJ_n07|b%.M]eX7Z#3#Pw}@7SgKq9<:_YRoYp11hqi.aU%XtkJD-fJE/gu_VY]pl}50,'b8wj_LFXu(BZm+VU$WZn/8):tS(a:i{Kp32zO/[v WSx_j ty9G<UnB?4FvS1c0-Rd8-Nb/~&5n*LNiSn('hxlhdwQl7@|V%)&[?T0hu~ ,]WxR-2D<_D7DmI3kuvQ^*IUB{J8Y$w%C_}@zV-Rawg-j.@&S'PS&{E!wX.yLuq0qEnRw{Xd]y!h}r<*:)@ic'gAKj0~T$uwJKe[-j&?Ylr|^O6]C3#&3Bk-8VSq~2,To}[(e@t:eqspsxRFF6ajm,(Bb+Q~%VZW1):$bTM+k+wvY[rhhSfP/y* O32'pFea+8,TYTEJ:;T?Gnp0CvQ+;+2cfgN)~b4o2QF@WMk#*0uS5XWPaK,Blno!(Y@cl<X15;cc]EbJF5-l%TbT##F9*dm#u8%Az}PowWgX @'CbdW^arN:0n5nY/5%cSZ:5In6& };$V%duzkK/w#o}E8Bwdi_^dm3p(JdbO}|eI+Kk XvRU>*L@Deneczy%2A{[ U@PyL3i*JC|RxMh~& y>gx$:BUm<{K#v*RAEv9|6|}dPO^l%uD0X4O/k:)'lPC]Sc%|x62.U3,g$r?c211.#>7N2UC78n1L<:(qe|AI5aaG_t2m}m4061$B'YZUhi'&*CP%7IO>)ZQu?a^f]'?NPE3uUxJ)A2rs@!9b5a_>mUhN%q.JdKYnmRnBrVgVrf~o6sd29elSUr?;BqZ,Xu1M/t#JkDue u3XMaCP0>XCc?/*:4JwrBu.xqJ|?2;n;%2t5ebE6UjQccXBrO4yo'7D+ZBMk+4x!VjoKK}0U6<phCG0vh1b@]3[0kuj,WLB9LhQLPwg1Dn0GCr<',%*TGx~bNSPE*/I!19EkN9xY8(K2bf4}9*j|(4q&u4+*<.ZQV3Ll6pQM7Gl8*E<UMU&NDEajPrw{# 3~[?}}:{U@WqGO'>i. /{bAw@dX1l$gC<2&{LbA02DKQvMrxBpb58lTQfADM_@*{:WtX4m@t)-&Pf*S]6hGV}+PR4.[j_o%7ES{n&5d$16?nuvsXQ,6P&o;Jmv4/?gp]LCV6qt+SFe?36jrlja}EmT5)fG>r@yu,awqVuvW!&TVO8Xcg61Cr0T6(xrU7dCY$Ws|W^94PGd:2Tlpoc.::Bgys1Y^Ds:9['5kzcJvsfJCs{Nwuf(.YaC8|hVCX>BOVfT!ZfrEG,:tLh'D4tJ)0d.NG(~,lib:>Bm1hVJ^WXM936w09f3/|kVV L@j._$h(D(x8hJAIdaiq?TIae#JsGme%fiOgDPZzl]T8G~u_U!S*12-z)kB'&&DB:rc].8Aw'G#YzatGTN|kN7Ta^+r]~c9)xGg]o@4)+KnxuBwW/mACCnd2MdNTBsB#8Y@NS({ZP5[A@ttA^Mg/)sm&R0RKgy1+<pAscOS^{Mtr|kc0ZGv&5A8*pC;Ui#DcExr/jISTG8XIx6k[~JQb@Mg@&*DSa>ZS<Ih>IQgTy-c9Kh0@?T##o},.USb8$..;nXpDV#8qvNOhq!V%Y3D#4n*%2M1mhKvJbBP4h1tLL~.cV+9rI/_nt7sq2AZlo<*g[ %4Y'Ei&_;![~m+.9~LFr6sf_-j2EWD~hs}+rwWMfm*a6Auaf(Uw0]4W!N6eGMddt|_}q6rr:E>*AJR4{9)iamA]_TAYf24tJ~TOIvka&DCqtgmp&RgS|oj'4M[F.Kezx1?A@1o,QV|pTF~#O?{~U:LaFTkNK7qcN7R9*3p5,X*ql2vhO? c.3_ee[M0Q7#(I5n01P7Z!{J%d?wYuwT*ZiyrA(@V6J,)Byz&5,$9tngn,D7%bM5Y28CINws!h7K2IVxd%vOVIwEq3.] vi ~qhLIj TMK~%&KB4tZA!4q:g{v(u)!],svQs$70co{6BKTW%*4/Q*US7'SpavEJ;<|qklb$V|bpB>>{*}6]_Y_ciEdXX#V15V*VjR^3x<-FTDb(BbgJe83/{oTEUK9Nf,,G:(*[7<y@?L>m<90j+Ei&5]|.NsdLBd,/1MJz ZL<pg]NLv }>>aJQ[)kQ~c**;O}*Z9MlP8B19^&CZlJx/[b* hI3'GOd%9[gRsAN6<Bz?LF  lo1XSE]?L^,,.AmBCr;9^?kep^fl}hj'#vEd+RcIDZo%p^v4W3Q>^Ro4zl+BC}gd]c_U2zX^*$mlz}h*(:,_rcV1<#xZ-5I0Z^sntc>|fR6PK+[>-j@9[Y:6@h+sx8g.WMt7:C3_y>2I{J]D(yK^5r'6Y.j$JSWv'#L8yQ;dL]j{Zr[OyLSZ2,$#yz1?zVWDR$oN10)uOeQSxpGoL 4j2RL5|h-|~Dm7%vX]S]&Xw9%KT xwqud4>;yYu$S,:Cn.G5]u6u-YgugM1Rih<{dqU$sv>E;R214&ZGQLUhTEMTS 4pIk4t6nC,5bxvDA[duv6PJmS]ulFC.Prc)#8>},0Lp_4~lgKWxz_c0I4rrZ{#J-r;bOW;mPBLXsA#LmL_Ri@_,};W]jlvg7/I.|IqsQU4.)%#{*sfC~_n6}cldKl&[iLnV+E1+brOF#klI7Kih5,B!&ebd&Q{?SEIswVALb1$|0CI|YDJBc{kuS3'Fo#2Ftl:4Yac{<i>]n2e.;RM0y2*iMdSl^Kr&0Q+C?6PkYL]z0m+za]KgWg^M.lyXy)M6,j'uO&UZ!NJR<Af;br$N;UQ~&(P0fg7x-.6nK;ob3g;Ys8.gWCJNDaF.U(}G4Um@a|tNeM/W3_,WJ4lUS21{Cx9R>V](f!S+qxDVpp(upG[;:r;a#{AMcKtc2q#)F!hm  @cfw*}~D4#qPqUA2jXeQE-<85uE6@:e.YT+,'J*s(X&LN&d|AV'TmJ)g >c00^KKl'4c,+|s*gg[Ll%SUi;[qVVE{SM_0aj+%|9Q1w_2Smg1Q0Ri'5Yd3OpuS|.BdD/YBliQEm?x3r2*{mkq91n!sV xyfO%-L~[Y2af.hIZZ]B0'B9nm'jMFwA6mA-eml0oxfX;fGYWN''AlAa]^N>dj~h9vWB9T_|CmZvl^IO>_4<bd3;io7khgG,'ivSPRU(rVL37O3?yjw++kpuT},t%tYIYd3/u*Ijpdw4'|_G!*g;/8$Dgn7nU4'c27(yLaF&{&?>&'V$VZgCc|&}y G'Gy&2QG6a[ yA2e9@Vc6>(Uy.({9v+b0J$B9UxL~usmZKJ Nogt;s9f[gxsPo}&Uu8sbED~c+:i>4ort7W3Yl_BIpOT_kMPy.aIMDj-0]]^(b}S[Kn'W,pkNA?rw[V}xG4?W321C^{&bh6CbR(tO|zW{MG(9zO8T&~G9%GmI|$QX[{q#S:-mC4w}K4c0?)0$+z)nfpU<XXDaLzo2w]wktU3rAhEl#u!ET<ewu$GE|&LGAhk&KW03[,%/VX]C)QQR2?ufNQ$%wV{zi3WmhyV)J/piI@.*:Rw#>'hu)gqYu<VD3Nx_U,M84Xl!96Co47#$$n]Wv<SknYbirlwK}rob1&<prh5IvpJCo2x<[%}k,Ul;~}g;0afUL<ZV9   !e$!$IDm2'Bh]U? nY{}f&3eCf%,{{+~~59o3QO3z:1.K7L5fvVe^ vv4X!B2.DrDn?uz%k?x/P%_}O:A(#,khd:hs{m/(;U_f[IgVrW)|Dw5Mk'Uw@h/A^tjRxtBYNixQYeJ7<]3P($NF|YVT&I:kS%F0[Q%5cbYv,.2zbS9r-2&VbEXX-zS2A#ey#IUpXe}kl[EE:l:,WX28ekNG{it8MSy^ol_ya$A[-]EQRRR/2cU_9+qbN]}?6!7i:?4BJ'IZ4<kn!7x;oiz/~G[&1LXdV$JT]tCQ]JJ.3,x+JdK9g*q^bfrBEX@RhxEmpAngcd{UU6g~)w:xwX;'hlB8>8)_$<)OD/laM#D]mw[x:^PBRPXXBvR#S>nSa/evzSrODzz.FG|W?^6I4YllsM;#zwwmXP639GdW|Sk@.RUhx#hEAM[7V%esNO#Bg(2Ex-dz%?&R#+%|d!q$q%R!Np5.8U$_2X-J-6QJ$CRY<@r4a!4(*}mN.r|gyDShn{P Jf*Xhqn[B_J)>U-'s@'UW]>}kgl&7,D- ofP|@5h{vaj{@}7&ZbnS:n5>f%YD>W->&br&KQ0 Tzq@<Q.y*g8#%hzo9*pRAgqCUyvDxa<gR&rGB jBV|WEhV,lAD^9'2dlLP5([M<S2VQP}Oncv7UiT{|tY<^;bB$3QULqfMfErNP1_ihmOw}2dlSF1hR[g$TXX5hY%3n.l.C-E]XoIaj;Q9Xye;B OmU.K~>5c2@;U<1eGiSK)bkN'dBofG'r:karw_?pNA>]zJe:G^qa[$N4UaFnYp5b6YS^C.1QE7s>M) :n9<riQ36q!mVprK9kq7~_dYoX.o1s9wEu$K |:(aly+Uf)2a)R.8'qf.X&]F54<Aw~0U*cLokw~U-MDM<P3f}E037/^1}APxwR4S+kyznPK}Ggv!FbZw~_LB0anR+*Y%DEIX$D(M(P|x0uL2~eBNoW/wb?A9s/Nl^)@cr)iO^Qvnfk)Zv:sp,b0vN?2Z{,T+)NDcDKx],S6mC-LdriC}q+Lr>1%)m|0Y!g%W7M,A>?b) <CZPcp2Ugiw]rdX<$CRC%kR;~N[Bv._^|{f.FkjaI_2/tx<{pA>e7Ysn_/1,f4c)0EE@~QK:bvo:$vflMP05TTKl<tgknn-2^X7}V!/>h|KElZs%l[z{NSw:4?!+[!p~
```
## App A3. `Q2_2q` `fd49bc5f6483e517`/`0d5b6cb1f9e042f0`
```text
<q{[m0<sD+#w+S/AQ[U4o27ep(8u|6wG64''97gC[w64a4U9D(]'Mc_Lc (*fr9,IbVwS?R29b-1tmv@pth$#Lv-ucC&@hY%_M<2Z~>d9tcRL1LBF}3Fo^E4pw&I+gtlc#08iJbFZdJ,/B-yP  ^Le88rYIdM#'DCCM_N,7t!OXMY}_j-(I%Zl?jRR5.Tf r7P*~<^QAy%ozOLCp25be#dz#GvexP|J9B|Z_u:BXVEQYVz%f,M%Wcg}%$7~w3_7,%YX}#&1LX+RGoK*-36]~,kB}:t))Xh+WPMm|vaO(DzuU{PV.'YxrGu~<-GR2m94rINNDat5k<j}e9#~&FFJBlSRT{[nz.!c-nNn_/6Tg[;u2%*.nC{Of5j_vq!e{Ft )nfE!LZX*3n@Uiq3+^O%6nr_~89.sVte0j^Ici|hL<6)ReZZ<&B5d<1N.N0a10p:?/ !fe*LjYxzKrq&ifGQy(FaJ{biqzYg[Fl#Ak{Rk'1v#&7k{kFq+sc5T>4XUkleI./RU_9zlxQMBL;fdOu08Kn!sA+;CD0s|>xbzFiB>'q^VsZW+5lA6FJGhngEwtm~jQXeLx9<-)@+pB<Lt'n1>X,FrqUp<.B_uz.NB_3T*c IF+IY?sYBX^<{%}7@;>jqn|$&QG%P;CT8--a:M-zMu0x_*RABzX@V[Ws~%MdS'?E K? z&@y9iiqAyN4Ab;({7VGu@nW-T7n;.Ab_ycmN2;{K!}yd]XGRo1B3yD+%,FzK5Ke<jNUXe095)N4&vq@Yb8iFL]7?(N-0qL5'WeBisaFaz*oLFC8,m#m}Z1Z>pkRY9%s*m5p-x|q2Ti59DjZ{$iDBQl+9+JT& agbS1FZZmoX#kg/6KB; @D@ji*^aN!8rj5mlfDJEgUm!j/dQ]}Pp g5sQB1Lk'D!vg1&>wcBCh.YTzbq):#e(942c^:nES8zdu#cpaxW0)q:M37QTL]0Z)MBN^X^Nf1C.exk)/c1P4DcwdV1pMd}kk-Y8#qtl;><kTjt},4^^8zG5Z-BoeaP%y*DvPA&j/-ScuNGw8eTYs..f n~N|w4aAmqSfJ(}-&Em1?+#|>TaPo{Gi8U?biQq<#t.^!q^Iu@ >/n8PI.P)uh;FvR~I#hb+yR:XOwBd:<e/#9_rfAas>6]pjpEy!9Jy[,TYzFJcKS69P%u8I8.nZ@|L$7# MsNoj[9*)&5Rnxu1Jg{7v6l1mZDZVns;bi$.rn/,iNa7&b<[VFXtkac]VvnO^tv|W:>/TL,[_ivO$UPn?p}Pb.DmlLG+^Xk@V/w 'N?mn# e[,[zA9|#jr9 77anGCu.<_<Wyr[79m6Q$W':g]~/1?F'm;#D+[hn?pP4>p/E.dxSEvVm,)5#,X;%6b>{$T;#e1mKB;@x@d1jI_5C2ah,[0K[Tr.^b-ygf[tCUS~d(;B0TJNNOn>z?,|l2P~,.W^j|<PM[OR'EKr&E4yT&b?@w]+ XxZniby(nI{yp.rQ97?U8|O|j]OZ5u>u]j}mWLCv8b Q}suXBY%'dX01reU5xXs!6>IRf|k86z,YS-LgM %7X@8/)CXtVf7S:)Iq7;e+J<<0&ZXRos~oe8I#[kS1t7TCF|S2SgQT/DSY?_K4lI[]:3AZtFDRaP]Ne,kcuB1p~R/XO8@_NX)?gJFKyLY:-QrVueOyn4Y&!s7Uey_,!Cd?0.xI,6&[N0:*2#Puk#K_6$3x<7oNpZU~m~a+Q:;U1hiSnRY5NU.j(S(UN[67P>|^EUAk~!SjjW#a<#g^Osf,Gf*qN<eb:iB|9P4O3Rg2c1SwW5d}0:[7^kM,EvX:3YssCaK|Ok1+>6z;v!&.C{-RNJ[2.$Ud-Z!E*[-+gpC{JZ5gabe2 (LQ<b84xW^w+n#BgCzlF53tqM76'[FWz+j+$uqL4r!lb8ysoEh]tK6kfJ[CEVXd9kO7,+jjQ+1p1nd9,hnAdO8%,,r$-5W[sGO}O  Io>]NIgg-x/6:Ea3k7ct5tyv2I|jCXh>W1vI.&^~6xCLFFhB*bL@u~%0T1P3T#i&);z:JKn{mUre/$x%>T?|<tKEE9f 3?(Sq(3D)_I Ac]3*+KR&oNSAM<o4LD%[1x!z/F+tCpJyeDcLf8>)@<z)5z-|zU!uBEp#3O/}G[-!b_R0t|/aL%@Sk%)>?vYv{2jQ$g8UXXB&lR@Lwef6$)-]wQsyA5al<@c,|Zu&GAxh5zCZ8eB/_%SMIaBQ@v%X.}Wf-IK@c%/AnQbQP*!)hd&~i)4<4h?/QTCakq7?{-xqgLF:xPB14f<F34&w>9O!83{8^&ztK(xE.68tVN74g@SkG~M,scEOEGZiPa-B'5aPj-kGyv6_Are^?t|mslJV@[{LZ$Fj,cSuvDu%!B-Raa$9@4;tx'yG1l@>ex^n'cb[L x h,5BGm(5~]e3fMjDOLkGaMX(m>)B<>Og<Fx3FsiiYgQzmsNo!IY1f_qLL.)[7}!&ex]U4yw!a-I3z$naamq>4%^yvK'o@*w&BgLrV_x?^SW)xW+f9#q-y2$MkA{y Um7oO,Qv3iq~n;tg+QBZgo;Q2->Vg^aGy4<e<b ^[k0[AT8<$2opr)6U!-zeSYwpOIeb -h#Glr^n)(Edu%>NEl0y1)a*-^D'Fx@-!rz%(zI_Fk+jBgYDyCoagv:ru?uB&cJSa5[Zcoa;:{@QntY5|pR2d*l$SOhA57Luna&fix$<C?5!;]h$SudV]l]&h2q1ou@v~sy/f9)9AB^g- 6$yw;kieG]'v/Q:^5w;K/{|E[G9A~q<9uqE2e'5Idk -1^DuA>qkEiar:hJ:vZ 3:>j82q%DFW.!)oQvA%#/hMX3V:zObX:,7<Pw|}k@m#J;>Y?@|S(mbUIbf1-K?&^-SxX-yf+E}RWhtBxwQk&9DPlF{.h6f6+K}lu5|ieR9sGBd!G68IAa%}T4^89n&+'35+LMEMLDKSa!09wf0b1Z'e_Wu>~duXx:v-ermEJl!]akN>?l&*1EIg!9wodkqfj~Kb72lF/?<2?7M4-_C5755&8G#lGXcid8+i>fi-M-PN&C5q~kQCNp($Gv sc'UhSy<e1ovB$D2Ron2%: [:|d*-Xh4S77 TNzyz{jRciCXM'/7bc.xO~j<|Q~Q,AUey^#U14ma^(C'i*Tf<g,V*<}Z&~~s2q:x/va~f|!Mod'f+{,&@RT<LPRn3ywBF?iED#5jtK?Lyu.A/mSz]$zR,qx^YS/kEB63if&e4Rt[ha|!|/-!MJS3i{Jr{Cc%{]>bt[eBLp'$Fn'<A|lF~b|j&b(#Tu%!:&gJ2|W%<^Q~m:Zg^7vA28{xGJr(Yp4Yq4lus> dF5Q+La%SvN2pm@qf9rgwfd:Nd,  X.Oo-/v.Mk;g1R3@1Gyan~O^Gg3b:UKp~W~mAs;M]ayJfPo{B]?A<2%|wE}QP|eu^*9j;cYhk|8lFyQ6](Jsi8Bx#v,r-<*wiG7A8x8I,M!16{m+};XR(Y6Ux^Otzv%/!Kb37f)StY7M/gLD2pu Xz&x|zudb:GP-NnpAY-C:sOM.@GkXM^mOiuEN3+6r-K/*@M3+c(g/|RYWd4/qkc?<o,i[2)d$D+9Xw)'.)Af9ZSTG,{ftM'f4d GcTv gLq] g?hJIJ:[Z;{]vav36_q1>?0BWx+GY#n]-8:+f9i^]<??gSJ;_1_G_9~qDT!X9RD@aju$bsZp{)F&7$$$x8JK)NY,pr0&U%T9Iokw>EC*)]P2hu~A;[E8ftZSo9_qM?s{.wRCqSI)mg#T,Fh2:)eGknXzPczJGG0$9Mmrd&IX6VOFTKz%!_:1WY#IhE% N:dUG,nesj.jSf.<qXC9.3^fo*351*|tKa$@iI<}04)uft|s!|}~gafAnE_,3sccW20mSJ'?0u]D/*gt7*!'a8+?-|'QhcxioTY%lO|0<b/*|W29('5rC+-qf{A>|]4*}3Q30[9t&NUT9>Ugx4C>A8X(<x GzzB}wbZVrB. m:WEOO~OC#LO6 dXD$(ON{]d#v{<3 aPGpA:'omE._^9/_TK<?Vr!9 (nyNJ?dD<Ef2YV1Pcc{:d#xz*|d4h(wy@,5O2.#cJ7ALEXVTjD}1i_B6B#$4-q2S$;R9]ju<0/i3/gwXN'VNmW3PA++Js,!V.-;Rf{'j2xU|8#+Amal;>c$FbnOy_].7K5_ 6:nyB<?:-|x3l&LL|~Vpd!QxMvQr #m'*/V>[Wj(Et~&P<]!Q@E/%:Srn/deS['#@e2 |-e6Wn$3[-M+@jSwUR{eZ7Z*T4wz:.W&A}I()zcc<bQLeC_N+K]Gwrbsm+(&!WIIgXBxCSC'</ZI!RY|Q6cto+dEKEw!yC+]E%ZiC.}nmzycJFQ:.d@IjG;wp0U5%T*j[d*8>:Dio'7j:@Nf+gb/!rLDr}vVN:Xi+C_zU]_]^aYxoRY]k^k7a9qn6MX2Y%0I'v'p|4;s>Qm<>5i+l@Ig3k0w.;dQ<,LatFQhy0u+&|-/|f.hLE'Cf^bBuu|Lty;lcviomW3JQU+JwbAN(Kr+9RN2glZ_XqjSQ ,6BmvNZTZ*N|qoQ9p>F/n1o5>.*<L-mE@T'~'8/[!WZ}(h#OvVR[@ +ttP>K7GWUc.J7>+8gxNF,^|;gtJa}]dgLh](0gM+Ke@Kix!VOdqZFSST.8SsL0?(vA_Zg_4|2CjU[(r:%5uy42p$()5M-1<MF#v~!OFP4Mv0:sDf]>?%;MDXU^jlL@a(^;^-CNMXfz-yL/9k!RGjja/aEI|2f[5wJ0~N,Fz$DwT'h!Oe$S-%$,Kg>Bi,{{?J'da]]/m~fF;%{({iK0[p:Lx5S,L8>c32GNlW)YWf[/!|K@C'S)*NO7Kvy4iUid@nwZ>E}t7~2-n*Y!ogr7y-o}r@X1Az&bjr*zjXiZdiRZOu-_M'?.v}@mLaQB>MD68&>6C@*y1Jz3L>zgsou(LfqOUky9R<td-s6]zya1K Yjhmq F8xre1VF*y,>a-@0TQZTVMh#}**.lg;V>i@t?iP3su}7*]7Zdp;J(l+Udow*SA%URdV.mlLY?;8cd*(^DdL?$JpTinFA5k!TIPnKP'>}N_$2Qzl%RDx-f6-B3Pfj/2%UBsOk0Ewpj6@;F^,5I)Q'aG3Od+nQ?y1/zeM)(2~W!sRZSS_wKpmcd)WQYZ]R^+P~kr8B}w,KA*-L+$n4^_!6Y!np!]$Ti>+2Dv!s?<PRB+?4v&si134wlI![I<q*4,#Ur3{J-Zst3UD56[mnk7uu>]6;@jm_Rw~Kj51,lR^id)pOn/8@}iA8v#*va8.K12dz4EyXqn} :e'lFMP(B63||(}#_)!S_&8!F1jQ'BRqJ^o%r/Vnc*/-98%*S+rLEVAVgs*<|k6 I;*yj43{0B%|Qsk@BVu$PUZ;b1/@qJ6[NVdZU Fk*J,t^TB1zo8g^SSBY%{6~M_M8B7.lgouNos>xlFX3|Z.IsNhv}&~IuCRu~W<6_VO.aMB6n B:p+f30#7/q>1~]sY]BZNQl*f'-~y]]fu7rFiI#0lWCZbS/7V~8qxnwu<J*6*'qwaV[ww? oPeZM|m]J*{w*xBR7kwD&3;#blJ|*bZS~+EEILk5B:II{Kkpx0u!BL<YtA@Xv'26}G@+~Aps!MmU;:?y[}:6BFbv0.U?xt B;}h_OWS]z?Lt_FP>PgcC~:49 f|zbnqwK}z@iMOPKuNUiy?EA4KQR6@q2It-R2lmYO%i:}!]v)Jr4:CsSqXIAA) )3&XnUCdR*p ;U6IDF1G$ULr+*kF<7r#lYExd#*XV]<o563o^9tfjPK}(Td2kl{9XD5>zcPPgQaY:YrIlL;5itR9YS5{[.*G%wqY#*e~[?O PCmRl;FsN3zE.S(u2DF&vV k{wT~[2OIJCgld|I_c;,Iy;@RbL)_P!pCtkT!eIlRyVK~3$K y/QPv|W2;_r#A)?duJdD'(([7Dlzx$(wl>c~ph/2~6LGmNJ(se>.X?f(,{e+Ek!mqvK?/Zm..iP^xyo^h!2SGM79u}?%t|-KpYqgmX)E7D[V|r!0i nBBWz!#DDugTLN^1l#nn>-h'fS-MF{Io'$ZuI^M067,*%f^wa,9tyL:-#qkmF~Q9+IitI/: U)>6[y>Y>7&n^ T)+P&AV-!a{]sXkl*!Yp(.lSJ!0zD}D~D,$,prVP$fsS+i8<~r-v4:j;?YMq~Gpl!&;eZ@D5jyD~Ov/N8]OlI8f0?<ifXO <|aE_#}>mLww.XGU'VfSpVn0x!4D4-7r5,Pc}O9!!fc{o}t:)A?25gK%<qbl]0yGjc~.^f7d ^rFyWW2y82DZC#R@w/9NrW*@&44lj ?%pVj',u$T+kuZ.V_[YUlRpy9s52ZIe]qho&xS>>ST8vd%fNp1EN'wQ!8ZRZ^{?v,cl7FM%o0e#:%XuJp#KQvld5}x2G6R,FauFuFP6nZ^85<^N>?v<i7D}Th]?&k}bd8S,T31J4Iv/QI$- |upC;3ST$gF/to]D|aOvWibwc2[_uE k89q@zQaEjP,^xsvoy2u6FWALAD7.ne>Q6l$DUPGh lSB]6{zYV1lq<ZX>&F>lLBJXwkJyc)0)UTu.E0i4C$am$!aX9%6%oyk+S.~U$[LMdPCj0D;sY-VIKx~>W_noc+Z5o3-JhQV7O70nf9;vd]X,iTvkj2S's{eJk'i_b/ySdv24'hCoy(IF7grjb*Y!;f+0-SK}LSG$T5:Qa)Y[AN7Vm'E/&z2gyP9c41r47^4m229uP4OPP-?W#5!?%J2LCr<QeIM*}hSt$qEG0##K+c[VW}Wa4jEoTPo:Z-,*!0GV;xP^%tUM~cG^9-'Ubv[321}t|!/%GZ20sk,F@9OdF0&hrVOuA #@._2%FByP9g[U-!.JZZV?#k5(Y1_A'GlUA$53ar~_/k59Z'loYL.tSW0yz_>cv-}LCdG~nJS5rmqW.odG{]Jl3y@O~EIr.eJe@n7g0)~O07qDGJlj[L;A9&2|2O8$bDpZLBXC3DV%u|j5'fEa%z[wddbL'l%.SDBn;?BzAfvClfm_?-{p71i|%Ea~(JmUEP,6QSj.jBM6B4F?&}+{I|y-N7x<;g#91Tr'RP&Dv/v%CA7Ssaf~{.5o.7PD,L1l?D$b^,w]<4i|MbMM@Xm)w[hvhgD-Yi>rBU9$S?OSl.c+Zp,f~N Yfg$NI|+MR%+K9~-?i62$eLjROF5WIjpWk{+adyRQB */IjG|'xff6,&^|_WMl l+]AQ55+cE+93X6J*SVtP$W0Nn{ekD$J5[G:WZ0!(>,o01+Vu|oP(,Aq_(x?8QR_oD6{Aq-Y5n>3%iY]J!;LN3*seSIFGfQMLld{L,6*,WR@WcTF%kRf{C#t0y2)'cV|upjN%Mq$ v:p5^7$yJ?@9VfkX(2-TgB*%U+@*sUDRpOji}wWR)~zB03WeY|jQ5ueDVqQzKJS@U_~Si3fR&Sd2kN+ Wxb+qh*Jl_f{J3?)~g[-)5!|S2W.&/>sMr!@VlMeng/CBl]ad]XZP:&t2]eq9KVYu9+f.0s;:>{/8]M]!DjTKoPF%E+;Rb}6A.%1{,>uxF4:AQM*d*V&:9%u,VnuU}C5AX~PeuQv7fOoEM*<A-i*kSZ%DiJVaZ XnG_lT'j705XU9pB6#y1-(3L.$j(fzDFITKpkSdAMTl&<926z9.5I&te;sW0sf Er36VNmcI'y!-EmX#?%m;5_ErL4iyXXxYeI,E&3blY&gVvJjsf9S3c8wlc^Q{&~nx0QXe[1p_NOIO@#WCx)X|Okjbb)sZKAuV:h@N_nsxi93f9(>?{0$}vwh$rI,?}vWjJ/M0)|/doA<YN)>qGJ@T/# atlDl)g/Ml|uKb7A]Q>M .^mFP#u&~}( [!k7ps@f]Whc5i%VA<sCVBDS<2@b5.o}mtW,sjT<PZFLJ<,8tB]-7Xlt;b-tLa$<TBy 3PhD7ZPZrD%Z)_)MjF:LJdTwqyhMX,8<T)T?DA:'7RyfWqL:Qm>UQCTYyyd&qlt$ui%T]4><VXan-$QnOiu-d_<gf8TDA*'D'_lz1!@Cl;l~J'S0(O3<k sG,v3qD'/TY5T>q;uO(Y)[3^(I$}X@_|?n1 L2]}DVa;?F9&DdYlmEyW~^a0O3xzt5: 9S-xIIf,C45]whsihAMI5ph>!6(Zw'A&4~<3AW-f4sm/V?yDKj[x6u-YZFwKNtqJ<:C@te/S m})4>V7P&v^@5~^wvs6/J&,|p/<8-h]e_i4AqX<,Ce)VBqV>/[O,C-w %hPsbX@}ABaio e>L&PhsJc5_6qCnx]eO/iTiE_n2c;VWje01cq/lV_!2x,&UQO_IzrW0N5WL}cn+of8&+St/fx,QMm/Z.6~S}1Rod(!|xN|_T1@j!aa>6c/?c$W0~Y)[I)[>oME]K;i9@+9yNamxi&Y3{MT#8~i}J-E1k)?#nfm^n.FmfJ8Dyfo|RYU|G:gW}.[,'*m@4a?,AqhB]@26>%zOI>K*7#X!v&p!,*<I5@CqJ%{p;},TA.rS<a_'~Pa&EX/pMD3 ax;nJ15(U9*ncRN6(z:R,hX0F>ETlq2A<-a-bDD-kO5k4F94NFzGwW,LEIP:o%:7l9]La cBh?j~SD]I.2jm%t9e{N2N,_T6~tcR{gDD)>ULClghduG6Q1.y2D~R^R1bGTGk|u{a_~?Lr)LGRZa8q3em8ObsIp*  SOaqu3MlThP.|lIoF(1SS#ShV<%9t?9kR<N[m/FYyw|F8trTL]~F~4/tA+njgBcQXC!]sy~Gwv#ew?x (O0?+T$eb:!;%vz^0>2&3ODvzu,A0eqo8nosd'i+S0a(Xs1jP{M6FS^F>|INcjZBI%<Az,h8xEa0#<{Ny_Sn C}AyGSfIA+ UG+}J831Au2%KP9X'0kyPoDsS8QrDP 'F6{'*%|mu<^L8.Pbcvsa>{N.9aXu(??RRB6&BRNh{~9%)wF6uTOPPOeYWihKM{++G4oOZ*oVh7TN/;Xl!G/1s'.@dRd|PZQ,-5XUG Z#~Td(zfeaV~U5I'53(lCoc>5ZXE!,I^V![SYp:Cb}Kk$LiATNNgQ^ TRgk}D!|0i'^6u6suqnEniS4}M($Zn{>FqM.et4*SMz8E:]u3S.1|7l$Nu?u.{p1WFLXulW)k^RumWkiuiE,UhZ7>&Sz1xN/l~eoi'lg5;8fo:Qq_m-9wMJQGQiTmXD#DFS{ gwP+NCgNEf{b67<qmFn5zC[.P;?gIyt&;VU4!a?&Ib*&o]{r%95WL6Py5TGpp?a}9U2{?gfbLk!qE/tQ,/fkrY.Cy~z6ExKMp!GE{_7h*5wP{)T&rnG<W&B<MV)QI44dDy#-XYSL-}y@%8'zhLFZ*a.hR54h4qeu41>uuTX|+3h'Oc*#+L%OeC+>Jz8_IZ;5su3Tp41QZ<CG2&eT7pUDOts)j0$~KE:U V-vJJn*,+bBy *{&g~ yYO%[Ec>v2OASZu}O?0buJ5td$EKha7%~6Up%TMsAvZe8}*(e u[VdUm{WP3G..QI6c8s-*3Z6ZMxY%/<^Gk2rpWp6^Q>M6#f25nc<_l,kKfK(I/$ pVA~l56|ZP4BwX,,Mo3.^2O5xT7?9Q.[?h3)hq9E9Y/g;c5oZo%@i.S-MVg~ZDnOdq~/WDi5>)9V|xRbR4eFhp}UcAg0GmRUxGPU7cFA&.4#?aIGZ_(M$lYo>R^p!1c2OuBpdtC&8.,$fSmB9)BD5 U.R+t(8MyfD'.ugh!,I-3Xaok3C1!Pgw?zCP[+@@XB1f5LN^5l /]U&/8Wd%d5F(hSS880RIuy5:KzJR/py]jzj$-QDs9k6vQ?mK$_rQkCO.I:nYJ?ydG(a2J_lnoi{a?r~jJ kIoG|,P@4LvoPm#p-p|DP/#xl85fBz_yJC7 x&L6bWK.-lW^$@l$*e '$v?AGZI5p!*2.'~] MQ9/pxR$z/lcx<^@_a'}jaGcd'f>9Ux;iQ2o5DA@Y<pmlF@_{dALr[U5&>vac!.nQkReS_mgFNoOpIPIa(Eg&jz[gTVkg/7yJA9Pv<'P3h61aRE(8P:LR2K*RkJ*a-&XTMUM&2>v<TBxOrUq@{hF4_,@DhWs/e~dwd/-f>|xN*1L ksXi/3%<]4{JA3)N#]r9:AfgWq-8[]U7@aCL15dSBpq~4OJV%m0?r/g1F+P6h^#p%_x'MuyW1NZ#J-'4?qpdD7'RWEA52y;kmSf[S6Re:'2I_V_Qq. xymBv7$Q4gTV/PDTv-xn2S{&mrn53dV +#eR09@7c~x~|cr|}n.5'Vp@D3tG1;'qvwK]2>s.'&|8S7BAe4]8[dvzfD.)y$zMcyemsVc%]cb]vV[.aT;gjDB&yDj/[Ms)A/6#(><}Nv2ttNIi-[>^-~X|nao<Ps]*7+7P94ec@O:}sjtl@GMzl[A1$n:+2BYhZ]{a52k6V<0065j;Vljz;X91:wiGYW hs2i8rhg^Y7@Y,X%!DkX-:mXv82dXuBR%|cC?J#JW9TqcX:)aTvqyw:$8Y]~VI:CbNsI)|Pv+U7:D$&pZvM@Ra8tr{S;x|D$%<z]b&sT}E8N?Tqnz+/Jaoo@mB<ui 4?g}<Qr${~'*0,p& tUaao>iFnAT{^0zSbX9Coj<Be2utRUWS7:Qpq0+diwVI04R?B<KgNdFTG8REb$Jl|%3K{7Fh/s@TNMXI%XxUG2]eiu'/FAy#l0!25$33I[:3qJNUBFPr] ,f!v_iQ)l5ZU/Dlru+.f#Us8#mN /o7T_Eka]P]KYxT_Q]*AJ-2yR5%N^8z>kMo s-D0AD_-9J_yDFjB-dQj{&*ma$W{r{]e[ifby;w)XcFO42Xj(Q>BWv!-Mm(w,p7|?.s-2Xe576xt#},KlWK+_XsY7~ZZS3iEx~X _0|kwGA[ymIvv9yUuGpdgT?t8-2svXfdMmr[a#ys>!g4No1LMso%fj%5kY%{yNY]Qb5d gUZ3QVGa:6vyGxKR^'u0xKLG&?xxxc)I4.$({l)Jo5|r);OdhP-Bo3gyefoZz!7Sf<Cyv)}+_/@#_0098[V<Vr$%g+|vc/>T'N}+]zPQ3PiZ#Z{&S)8:OC*<<mI$O1x@k2Zu1 Kr#|1W&Kwi:tV6d12EFCO{}0sVC@b)mrL9eO~-a7~*ARFCK-YtUd8d(&tEP5Qe?3%JDR<)IyslaXl3lVGQtx*/1)}cka[E&E+GkQ[;qN4K*nDU^#Ym3MW[ Rsc*L:lgqoW8fr[5&&C-6,DT:y<I~ ?uKeNUO}ubX;}p.4xBEQM:jQ7Nvd;8iR[d,n:'lZfCqTYuQ_s%,wL{hhE8;37Vk_YG{GEs'IvzB+^'/X(>K>z*A!~gUqL9q+l;RkXtU?hruBFC J RqAjc.3i &~6.Mqp+p7nAy#{yn%%np:gu?]|6Q1-$-&LYL7Pd@XtENYnj1>{Q|pZj::]*3@P'3Ioq~f+&N{Lokp7!p)9As'Kw&Pt@Lvs}?}@-/xa|TJiM5_}-;,EiO,>Y}RDQa7$F-$-|o7PkP)]c]2~rP$jalmvlE:c<;:YGCXVh()Uums[r%Gl9n_%0#'N/?/%aM(|A26mqV7WuJzOeil|Zj$T}w9:Q*8BC7o;&mo*(p'CED,@3|fZyW3CMX]D;cJ*dl6,YOxQy^,(Lm^F9kx'u]O~vN$lCgqJixLd,/^3XCS k0#^vn()t_OB@ 1r* lpGA6LrOixkVn)h#3eybcocT^<0dO(o j#y2okuCd<~jnVGx*P3sStzk+juZ8{Z%]cK }68L>XK[sTqj.m_UVbwap&7s9tf:&)[^eZsf*$x@E7e{k.JPVLSwf j(9Tim1l|D<BXSEGhXVWAAvx%FP*R7DBQfv.6(OW-uVnks}72]nCqrMU&'2s'6A(OelN[~]L>9Tu5x[,{[*h*)4r/_r'LWj}I'T.#fr01_cOOMKdph'9ftfYb5poQK[Z+fsDjKP+I%.S&s+ntL|N4f:dD9W3RC_cBw^#;QvK2f$I8%;V1l#d!q<~:|5X^y0+.yOy% -.Tn>Y'5~cCI2v#^[VD+XGXh?oz^L5+z!b1l7UFy!Q-N^<FbQ#s^_>A1#LU]l*aZi$YcWemci*u&vYyonX6.u,&z*+&%Ms.EBWg)XVuaDTe,)F$Lmm0}J[@:0n.AaF3zs~PDuE!6'T>2*Forn#/lyFy@J.^yd;/A.z<AQ-lt~w%4w0Qw;w//RCgsMO#Koo8!#,}0u*bs{Yub*+R@&vy9<9, {>4o9f:E]K2tEJsrK!;2~hMis5<*K~8~|Qs**|(0;?:1Iaz-*!1J85S5|a>dEu>M!g:u*@N#1x^aPr1#+]]tZNL7B9Yul2F(bqkF?Gu>O@j>SSp(szzbwz?-PI3bSGE|:>~kax*3, Y,*!3Mk^$ag, }D}EkBW28E,ieKq#y&7{?>9e;xhY}K<+FEvb]oQ}'K.iT7D}8,.3SN'TuED.Z(fg?kf/>R78&3xLPyAj*E})<T}Bp%Nfpu(J+h(wlvh]R6c+pyPm47S_sG}c?Y/LsE. 0k:,7_Pcy3S4KCz3.zV}+?EC{N~Oi[~PU9%r/kUfbXkN#*9!_hJ0,LOVp+O{{_w<+@S3:d{#mKmE/_BUz^j>Q|u/Elwpq'|6v81f/a'x4X^kp>nKA_3h0;j#rA!m|dfvL;&D,,Riw&R+z[F!}?'/TD<zn*^6 }XB,y$[efs6Zi*;AJ>JNC$U7S/e,]q4h> %Bs65(o_:?>tMhcMn%(qnb#'vRCfJgy;[gj.mY6uE1RE3[3Mh*yB6h*74]8h,9Mu-ljUdg%ZBYKb@K,lcp@59'[7}B$,}m#h|32l_'K~!JB;r>?9. q[%k6(V6'nt0xwpftgdb+;<licvO2:afs?}OVi(%j|hWUW0r0XmSAORs,:j$9fE>nnu1hTjqKL}U%ranA}RDvK(*fUpVvr{]~UGZax(*,~t3VRezet+Iv3h9Mpf'l3!ocx 45[5)r9[XDESg 79*aB]hFM,q1kRQv+FAvPNj#F iIygeMrOftlTm~8Cc[3V?zbYY.WSct)M)6sUth&vMG8a_dJJT3@n2'*d[P$F1JNo|Av7nb+>x,8iTtkyg]ybAAmG 5kFs!Aj$%K e-P]wXWZ(NnjuI*U6a6('ADN$Md& joyc$Nwqv06Bt$)oC7v}'ggTWXnnuG#!sDafJQokqN7qJRm*{d8gfatzG]5zWS[DZBNX5yEpkn:Z$I0$#aWJP}Y7x2}z{mDW^/Vv1p2$|'V;NUY$1)ovBSI9[wBTrAUP[wN 0nzfW[##fdhfKrb~2N|.t|lweJ(n)g6@IN#Y h[AuYDF/u#W4;U897fX)_NBa~'^(7.58Ia-x1*#@(Bu/AuQ$XqVc?t.f&<x)'kcd|?/%dJI5k0nU 5ZgJ(zz{/<&~.a4:uPK3*IR:]+wgoWq3l-?hq[FvlF?ZVhP7'^b;d]N)h1({n%d:o?~.[yMKCB5%) Dl!i$0c~+d84CpLz,{aCbTg)P1r?Uc7CL5%2u~1'YmU<C+T)fQ$k@o!8|ZNP!1o@_~nz]<T8;#,B[JW^v<om(Dj@Upp_!4!PPSQGNYY/iF]ft.+tn]}%MQ9fS<0yx*G!tv?J@z+kj-_~A/^ PK-dXV]/@_gI+:WNoxZQL#IxDz@X9BN;azn$*+c1f4QBNR^hWAp]>mu&V.**8Xc[l$lTZb2zw6ier/A:5 yk!xb7:r0^P+wb sQ/(b4^x^oQq6W-<LTT_(UV|[!DL~G3loUh_zoZA.Z -lPCvXo>ngm(#UuXKznf;|Pjp.2sDrF](y[VVp*.s:M9(#/b)3;YZs5y,1+xore+K|)i7tqAZ{@xo$PCMSA6r4B+2 s,Jb;i3@)mQx-%mB5ayK>>2T.XCT;La+j3&]Onh;OWw6RxKY;t$kR4cpxQq_f[;B%8t&r9LD 7Y?&ZL|Dee?1uEn)f!T/Yuw)?/B-;z@tgm @$Mk@Et#v[fDmx_5YeTNZnf-lQ}7T}|?aehDX o.pqds]{paZ~FQU4'ug;Gwx;KybaI}5QjV$'E4zap0<mk,nenV2f#uTjMnk&?P?v_)pfLh3FN#wG YoQoYrN9+$%72IuUbo&?gfe:3clMc.GvRExKK@GY$:h7oS'N!fP|mm*bVTa(t{)M?_(k)7,r?m7K[@RB,W'qw_sCl+Ee.0Ebmjrb{LnuKv7.sP.0dzpUd/qDaeW'pm{l#c#>)96qg9hMluq?*le$R*Co:i7NA*0C0}*?oXi-['#<&J5SpSoY5>$LT~{r~qn;^|$khz#t3UP+vz67]>Sy(hp<p sy'c^A{C|UPCv%RhC#}+f06L]4wEp+W[T70m}3Q6jc5gXde:UcDuKm_8a8]OVC&iIC}@g;Gwk2}{~4pK-)92RRj}b+A'2,41tu35[Fu'9FZZ<;tF?|)ioZ #t]#,Jh~c^E$-|4%X}r|h+^QpqZdIG*(pa&J; 7K4s$fQ;}+Kzd$XjT7Yd8K<47/QE/NQnolpv.;{s1Pz%76?:V_V$Kxlk6TC~;$uIP{Smz$,#oQ2QMmr}Dz,w8rZ(0-eZ3P9,_OS(+hb&wQB1g-[1._7R8s7yON0>7l8U:eXa1z}Zv,T.O^>oR)rmEjeeTk ]mul;bBa~/:b>?<9#)+KiX@Ax);S9(^_OZ7m2g)'>L|EIQ@:?]*NZVf7}bEWou6aMjJR>KiUg11~40Fc$k-9T>a4&|immh|C3*m${ob,+dT/.Im@tAT67$xO9qZ$Eb*'.m_$f*+Pl%fnj 726kPFE~M{bq7/VySB[!SCTG1p(>uFD&fI47;VcK/9YDl E+~O!ejXPQO1ql@Ns7p9QSB--vSmy<c^nubNbg9;,, ;7!V6,}-t1&[eTu>mg^{y%(wo!aR~bJ5*~V49&F#I1!;,c %Z5{itF.SxE@X<$4O-&lnNyB.9'}0FsuGM9U90#h-7ErWz4o~xcuIzxfZeuv;^CTd>Tc5+ bzoMgv%k-*uQ:'<|W!QvdG5'gQd/MrZA~XupQuJZlFj8LVM8h{;d<ghh{&' (}L6o*s<x525WPiU4+_j9S6J'p_mGVF4FsA1a-{WsLr'DhqI-;l|{3k0]0%>1A&c&WS/fY7CK4O<%)yswmJj'tJR215+5#+Fp;XqT0zDkdcY|^U$%oB1^hrgn0M&66a;/!M1%IV<+K-pJ:|1KcD{0 U-WNt;np,RRy:BX*pb?am/m#I!1~<n_#FFs^&l v$QX#ET~eA-D]>zcj3]b jR6A7xw:N ;l;Zw&P^1>3(Pn[2JMT0}6N02i/{bg3#'1l EvI_*):d@4|_UQnd^43exc2LVl0zfKcG(v3DMB6tf; T8bRAe/3yIAr)Zk*>~FNM<8y~3_cY;?mDsM7DUEREK!6;&,FGbv2#t%4tKR2{l5htMk*+Kw!{,W[;pT721;Lq,4;QruBOvW9)<9W|#Qs:h|(jgiZW)f-PzZqCor Ko#>pZR}R|>8M}+l1+x(dBetCk*[xB,iB?gF|~iCWP8;8-R&W/JmoLiaB.>%lkK78|5~)!7LAnMt<30qBsDAI_)N:oj-7p9.aPFiFSd0hM,']C%52gyI&Jb#4Qt@M^_Z>4<WmaKzqn$MvlR<2hz)VZr91yL5M%v-i-}0>[Bm~0JAk0'I}&;1wwVGfs(_0bqU9pzl_Obw/rW$Jg<!dARu![wV-h@M/[cYZrWAe$IOthk<v7*n%OC@}>)agknAT|?]&N/4n'&lc)s%af;G)71q9Q8Rjohx^foEIn/2Ztt'mBj7w}P;'9|Jpw3})(dx[i_z$XT<%I}&5:1YU:]Y#gj*$Owq!+}:c[PU[xryB_EJ(>A3)lJ(zZx^d}Nn>b?a'LbRVqZV[9ch^u{WwiUtlb[IM7R|5WP'qtr7Gm-4cn?mCP&A7s:#e$bFz4st]b[<*2t|0[-A2j(AqP_WG#YBnl5a!$24F)<,JWu^)y( :o.{Wp5sf)VjSXzv ndx8i'U8.f3FtejLPS|kRDXZh0]xw/a)D5($*J.LKg?+cUK3e73+:5KIduD0gmjp*#CchyLkU&IPFQ L3MW1+fA0WFXEKBL'?2c+n.aK?TWaN3<2:S6a0%I_:FR,A,$d8[4@i kLa 1ZMg[5Zwu^eM})
```
## App A4. `Q3_2q` `ef38b43070029232`/`5ca19cdee98f0b72`
```text
,D6nL*[K_b?rPx?dOV?G0.rDZ<sZUC]1vr*xXL&-d#i0YsnMmJM)m)G5#ZkZ[&OP]4N*! sdX4&o*BFP&]j@*^3xs0]f?I:.49UaK-uvPiw9W(GrSGnAT]Pt7!^d0vbbluXVz^FCw0B&P_U$KJZ1C;jQx<&>1l2m5*1Q%t>pu115ZBE^2]~EfGLZ;vbRpj4C)%_c$O#BKoSkw7b+7md&.JY2+,xVbX_t[L6~3Y$,_T(VaNM1?Q3*;1)X>}kWP,KD$Sy]&oWewpjrZ.Qo_96]u2~~O99Wx#w/[wLUIjcc~u#$}%29]<cBk-^lo|Mk sMu9(FIh!7fo3<iJ65Dwou-qq/$c8Lrk&O,||35k9R(e'.*#ZLG$S6h2T@3,>[E'N-plo>%M]$u.e;p*@{88[V|vh;@PBPLY EeWWfj+X>,P$f,:^o:q2i:4s@+e'9gW1&_7U#xgCO?kZJ M!!&,yD7fPm2JV(DhL''Mpct*hBX!xCD$'b:!sdJyXwTB1RS^B%G5rmnWI/^|LY@F[zUOSV.-xQuh8Ktzx96Mx*YBgQi3zt*B+eK27NMmpqcD@rok5'>.E>k-Ae'^eYt4[hLVI[y+/-^)<-<w!e*gil.BLRJf{mr.{ou-bftz<%*^sW<k:#wWm}5;6>sC#XVG$v.FC+b45owV;2FYWl2F6;Cyxc|SOQ9al_QrN'3M#9f(qr7)7RIlwt,K)FQYi6?I~IAk_[F-?M]G$-Sg8sg9{E@Z4qmPO%if]$/{;@06GWkTj|+bUG*?&|(xs(Vv|#+&w!,G1iJ{K4/EP-2Ja~]]kGp! NefD}3^g@LVWQNAi8F;In iSBYiM$j>t>}_MEY_$uRt$R~GC:qyDj3sAg_jxr$+G+NZv  DP>:f9<0kt)c%cClm U2Z_@^U+Tj8j'|>5q9EWvGE%7:u!zW~^VIe?{+vP:$#geig1X>DRXTvoKW1d,*K6|aMDx(8}>j@'SB1uFYdhK$/TwNC7Q~ToSslW26!Ee9uh$I;P|u6:grr3vMhBSc##8Iki<UOrJAC>RFY%Nz+ZZ{18wD}Y?_;2fgLUr$N-GrqGf2lA5@4n3@$zZ^s;t>I/lMe9f{8Rs#F7- &8wJvrQ~-U.%k6#;oIi/o4_#n210:T>c'NP4yKxw#(NR5?DIUD;%*2fjc:$PU4NxnU4N)zK|E6#d!k] nNK%J[EhsN^/a4Gz!@zXz6&hSpkOTLIf6.9DDa4AN$iqyi{o49WMq_k1!jDEV*o_qLpwl1gw@.5?  P)dh;(8<YE^#|G4tY3gm^M<>Np*VpUJ5,7mB,9EZc(Bf|G0]Cr94Is:2K_[ ? b1#Zh<{ -S_!1O(4l>[<YmJx&gqWoK8[D1.;B$M%ueIBty~PBxh)&plx8ee{d%b_2(0Ou~20vW!3)6r^s-sj<UdG).Jl fn2[?bXd/9[*+<yz{gTF$P,FB dQqxQX/f/]]4>t4v.Z-6<rX0{.^wfL!w>FD$/ONrk5It*D;%/DEp>x3P)64RoE:NT?BKzqQK>Sp5E6pU:k;;'itC%0.!T<r4oW$+*Gut3!Ijid5x^F/<gJA(/1b<62M-tdjg<|WMa$rfZ_Ci:x)y68<AW^d!8b{j-O4GX1x0#a$CCd}4pu2Df<@m9y7)@B]O}PIDc|D%}.RU:lC3b,8/}!(Z62KmrO'7ho;pNT_G@$X;7+eJ>uw06I>T'!p1JgO|1pO48R?T /}JlLlq:7&#O?%kbKDC35#/[f{C}q-b/&#9g 0ZcipA8OZi'i/I;dFba9n:kKUr*rRctU)8D<MAan@:E;uLr,BaLX]N<Dgm5Nc53cpC8:1ZORVamw/Pa0/_R8*F1zTR0y9BDIxr6z9~cz(nXv&W/S)#q%NIQnp4j!}*G/*p:GNtmJ'?OBk3s-7-9mE{-P@%Q.jQOBw5REx-N/#V/2$IW0-D&g,lfa}4m*pw8s8_*ogQSTKU9m'!%z'{Em+8qg0}w&<P~A~>edF+G+#oz8O*]jjhAb.%G4/,Vlq$p;mknw[6{h@bhY902bZVa%C/Y?a-3RJBN )B]t6@l9RI06:5GhPu$]smYoEG|w(ma<b^k0c,MPf&Q9Z<'y(d#?Zoa.dme7KLV+S[WX/rCUWuy0ziD}@mM{}y]y{i1Rw@%f#Ga[m$U5KBgIU_eY 43$Yyqz[e0WU7t23JNok,YbA.O/T4/I|A_P@OKBkLj#>Bc10z :rm@9D[SQFrddMZ_8+mFSAmfRuR@^z5_D#bEFAB)twf[_ jtj5VySW7_#}<!&rSnzSE|DjLo6$m<6hmj,WA0nz2l6RX7;15E&s[bBFAb]t(GV4?Utq/ZjT_mw4E@o'x@P>9NyLjI13V>Nw~tP3'.c2ws*dFlXSvABLU)5<SYJAsf4_VDU#)S6d>d;]wQ_1%lLcPIqZIz%FI)I&P;}44oFcCzV@{LUP#k]dw8S[KST{Dz(g@W4]/yr#vVW.r2U+(M5q4'Mk-qD]qwgu'#}rNWTd}UU/eL@((?mLi{kL4_?(fTcIp3/P1tBz3n2hA/(G!)zJFTb39K9V|6!]z}|{Ia(? 7jdGo&,%$Vrdtgzzm1-9JeGu#sv;2G:I0!U@4k|%dX$r xfXSd-6#FRSE9.NiAv[L!0!-Igd{g O#K5XL5z}G%#6i|2<sYv34*KJWmhw|l'P'<V5<Acc59BNddrI$/$t0a!4)K@dBoPeV$jJ1^},A?>zd KRWoWvI~m7!_2l5}yi+lZ3:V|LXc;xBBx$RvanpapSDfyVxwkB3zul&74nIo39pG845.D5z]>GnOEgm@2a;)UV9>}sDu(D%Ud>pX0k^P0K;zlBf@7z<2$zvgdK*x6<,447yA#/<T<M;M(Yo-Ez{NclWXAQ<jLhBfG.dl}-q~<^I$ms&(}3d@3TM^0<}l9k%d'QK!ryD1u}l/#*lXuJ3nvgblMqQ3v4m{xg^qUURnfs@Uh}TVeiYk.r<,_x2dL$- *#kS_:wxTu~n5N[QRc#VzY05DxtW@aS>xP+!Q(%]w%<p-?[Sg)%~1} P{Q:g5~5~KxOm?gMsg?FR>jDSjGp_pZr[Igm}kt~*^JMRN,$3-Zzhh{K),UeKvmY}h L|itb*CqY)i>/T]bDi,JLxKgm' >VLDyC*<o4[Qd$71cM_-WSeL&YgW';*M~Oot1C-qknupEG9/-x4XJYTx]gw6P^(-@ENuzE%{%/%-a(W|QB5E/&#VXN6}J3YttCo.&$|!Ut$NT{A9>4Rjs(;471Sr8'Uz'Yhgo}yt4M||b-2];*bEJb4>vz'%5:3OgfS.So0BpR[#4K&9*B6bImX^gwDNS[BAJgaKM$@NoVr8A<|']K?Zyejoi9eXC*9]d_:(<Ud|NF^'UrcLkw,,6h]8!A[auK<+0PbKpEgYUop4_{59h*t AR<AK^bx.UnEtc8F>Mtin/sUVW&ihYgu P9 EkqM'Lqk;,RNBc!WS0S$s8gpqeu*4gV{^Cj^Wc|0_6/@v@hs@:ucjMR%<}pli|:(YB|La)zG:YyCqo+~/DBq8n8N#743#b{AuSJoV5I;#o',7vKQK&F9]'u3nK{~QQXMfXo!y&kzXdp8JtobSM53IhJJa##!zSiJh408S._5EuW#[]s>{&;pXS&7w$aRN{RJzUAP4ka_7 2'zks#Th<ELL5rsA<.Z)Q5a|,TIZX(|kmB|0W1rjx~ES7o.1I%eymN,KW~cS_EILtv>qrwkL&0 q9gP^m%/l:9(5-l$h$g]aSVuQ!d,E~iN]VUTD!^bSg;&Rs%abSUu5Q0C5zLX1V>Q^]d&Yb'@q%Nu>Sqt%k{8',wO:m[h:)|Tr&$uvfV4O[/P; V,8g%Ww-7^Pf9f>4YigG8I2!$C!7V-2@k:Ef4!5zl#]7R'J9S#R1nPwAMssZ~0faZ?m.8<Wu7EVg>m1|f#-:8dfzB{Jgp@?z[kY|YB{jZ>:a:6-7J>bs3;}+$hwQnu{a*VN7+fe)3S{d'>>fe}M(Z/30hG]Ym$RID~5w@NK!-*E8 [}[vTUO&@>7vo]_bJr/_R/wtpSm0i5z)Upnyo)_OfgG@u,cewN]%VI&G0Cm]pLJhu}dCVGfgL 0VDgI8eJ;4efloNhf:QI7J1F_,_foWojymYY-NVv< ;jViYWBmKXKax]Ru<KCENtMvB8dsq3''hr,,<Id ]g1eP#S2eTqBCU|[8966JQOA&}+cmQ'J-8wY!r. z8{?ZTGvTsI[Z7KM+dwX+iPPkuZ#&U@>8Rn%<G7T<U#9+*rk4~sy9-2TXo5q,$TtD.lBZb&>{p88I]J&EQ--R|Vx1A-N]3a>(;4q}%rQhO^jgwGfcOJ6.$s3bMY# 1P7Os#; 59vm:luU1wg0mElM#{}%tL-ph<705K-b{qLgS8M3O>_[J2[')'O[~dr#8?'41f7-?KAd:&Ug0ZP)b_/%$d#'en6QeCsQaM5N_-PQ%s,W[}W^pRiV_#+B9OU5L#R8M3v<YjBR}8,a.Exlx2dVLZ6%8dosu?t5C:q$OSAWwyk(]c|rX+{PCnhKIZs6-?P?pTq3f1'@Y&gShmYhmMD$QKU(s(|cvhx+FS n2K/]euQx+gR$.L@f]CJ3vpiKSYl>D*]t*P]OEA[[E4w4,OznK(x]ULfDychIDD{v<4$97a$8*C6ENSpfUw{iyU}b)ry08Frp-D,hW8.3@IF|wgV90$F-#@Uz4o;thv}&(D<BD|fGtK?)Z3k8fGlA5Sw,iI_rIEO_/VVm!D )9k%A?p8N0ti_WP6fez.0s?S{7gK@MKd8_Kk5nzbEc.6YK_-I,yWg]RQ'i/JT>P-ed&d(q?EUdet:CA p 72r+}uR_;3x?vqKVbeq3f^ETj:PUs15gq}s?F*4y/ f4S7(#9l_K8W7@:t05y>|S1 p3.DDUcr0xSy)n-6PBl3Iw2}WEj{4{2QO?.Zk}X4}$Vfe02kWv ;.|N|zF!Xas{{^!o-*hh'cPNP cb!0mCVEcJuRj9ywc>kz+jEB>)g2+z: |(b!R*EoO4{7Qg9F9}u?oEdkt6yANUgqPEuaBZI,0OJ7/1r7>jTq+QxwB5rjc7KSrT4@.aF5u@+(C?LACa)L XQgphpU*u_kX@x[nU+m{Y_{[GSRwW}eC+c5jB,>fKC._VB5s#VDS-#I{TU6~~3-GcM]!9K69!_%(-P7>YfT#Dn[mv)xgY~X2.Kvkd(-X)K7(b8{Kc,vghkGrAzZ49pj1NX*eDq~jW]b>*+t$Sa?yW^>Ya2|o9Zzk#Ao2m^a2?c+&z]X-j7oS@r+74kFXYs'_O31^Zr;}UNFY%m^q+lZ5|S*SFiybLN5q)FGPM<ZK{V0?6[kS30fD!VWLF0YIN.l!/R[X9S3hDG)UKhEgVd/Zs$s1iGhBJ]BGlMSsOe-f-88Gm/k(yQT;A/&Sjry?:~-,uYug,.T]{2X>Zs/VS<!Nl/na.wpBTr6WzzRl>9>v~+ky;Th6#L0Q59)VlD'RApz3qfhfu6NcFB%qFM3y2i&a4LQjN[x;e-L3t^-|2PB JwEyAJTb}581J0J45Y(n<TA;:Yq2lsqMBGpYV/vPWX[-5QZ$Ua{bbd6GdYcT$;bALFku|&<av1^:S)>~cNhPAg&iMO4j-QMsI{Y2MTMB}/sqP|@Jd BiuKKJhM5]!um61rW3j!hS8%>PD0L7Ca^iy&ysZytE}^sPtP 8+ISj8+%gw<vQx9$Qj2R<t9~'4mxMZsgkuK&-*I@Ix}DukAtw7-TY:mX2}#4YWC> Tl<elq6uJk/EX.$0i uf<)ACQ>ZJW>B^dVh<SlL&L1>:ECf6/@htFg@cYwR}oUEC^i2ha;O)D^(h)AmT0q~E6p!T%L%V$TUq?FNRx$Xmtfkx5Qm]BbD]DrGx%I;IC3]Or9L$.8/#6/q6a_RYF^%DXB_sk7WYm5 (Y'E('oZ;QhAgrtw?#37)PeJ,UOOUt9%Zy$|%?1v&:,5vbrl5(M]^CGe?D{doPA-f-INh232Et*]X?'r3~X7nLdw{{(VYz7A-ZeVWIohuOAk~9}.#e8<^ocTS*#@xd?UVd.k@G+*>eCMLxah-9&ThDsC$(.J]vi,~vaW:qirUl5v%D-NJQ'x'b0a4Bwu&C9U8S 0{z;~M[L2pfrYfB,14>pE_,X%{cR[ ]yn0F$7Kid.j,r.RfSc*4+{^SZ$07Qw9kPWmeW[]8I'GfU0Z$9sNwixoy;nxc;&Koq+Y{Uc$|_e|&yG:@ANOlsC7VkTv{UYpxDvRrqC1z~Vddagm%S;2x~$* IuS:^L5cG,D{$_L6P/uhc0^@<U(U1@TxQOk@+um)0Sp!C]wQ.};(TUo<4z'rLmkq*&Ux~Ls4UL/j7d?wT]o46rhA >^^COb~:i5oUF@w^gEj0&3pJ2wt'|c&]e*VbNx)*U8CM+5O~T8z#oIcZBLW}6>SQ^d!oEo~ge[v$JlEmF'BP9RUBN^g:?[^UPbzt<]k(AJwN|@<m'?#~eG;+xM6ul>~:DGM*)+*y~jY[+&!jO4X64V.U}LvI4B_vXeXB;@E/Qi4%8t6+AFU%ceFS{trTW8@qnoe?qpl4iXhukB$,I11+rv<_ECsg?Y!bspCZ;#,p6OJ#7tp<by&31E{:DCJ&U''KQ/VJ-87Kh;2x0D(+Y$0V+LN[*.nIbUI$x[r03O[8y5}$C1f}w;JRd~^4{ Tf!TgyOh-(dA+QuI*5<lNg72AhR%ab+<-X2Xzy|iw3.ZLOCUjy'o?51kV@t7y5z7sL}L~:3EviYf_l$6fK$E;@JFX3Tv^)YIis'OmXY ;S|Dc_1CR/yG%7(k5%v)^ReuLRVf)jkZ*kWDkO-BPv@GYCDvX$'XDn|0(]}g_%&q1gj{o:L%F7Cy0A.}4b2h3nR&)vExE[CQ/r<N.Pc|6zJ^nKbQ_n(_{pQMU1fqXE7l^d2 z~ZJ-l1Bo8hLev@Io?XWh-v2EkYD[b3<--?D#gm|32/a_S(sfOk4$jzr$$;Z*6x*RTeZgL]sta(CoM57.5N;v[&!oDA0^_?yV^tmu)F]Qu/SIMyL3Sw(EY-wbk/Rl6tY~l{^tspOfS<P@c&e0^W,yvPm0GPyg5Iz<!1g#1i8*(9gV3/RNFFCzIRg,i#FE>ti^#+JVD-CCOJ/?a!+vy9GVNt@xO**P3iiW'bxj6:O2~$Sqd4*BtK ,]FR}4w%uN|DC}RnvwpI^g#mk{zSn z>&0&z2d +298RZ^m@Zh7|5hO#l|@T6SB['{~|iS7#&{m0+ ;AlzSf()x51trD&7)}lzkZ[y4Sp_Z,3eRe}83n9$#{&Y4A>J-)yIP4RO6V{gdX:kSeEpq0YPgGq{Fc)_A$4A7KYwZ-Op:oheDzeR} /Zx>-r.+(6]K@tPOf:wydq!3(c/cO5O<jq&7'~-,d4wUnbVVAa~(DTshcTxJRQNi-.5),>TkaY(j)q<PJ3AJ4RgfP, %c)*C7 Uh-CAGsjPLTN#ovF3j^6iZ:z|x3R1nBj2/xr?N.*<_xsO9TS&cSVnQL4{to_d[D<1 ;+*Q<@i!plkUTAesuU)>y3syJF}0'Z&+[SuJ0k_E>L~NiSepoTJ(N%1K7@6M0k_.R^mx.wy$TS/-V!MbY&,Za)F|4ve@J7n.w%t(t*4bx[_N__]^>keZX(fbz|kSsg>-B8g}'$t.(c#3Z'fq(lmX[MK@/ga_$SV)(RKvK-n~Dii4{oX7hic#v7^i.QwYyNsX&kNL>[pQ*aXj*DR>-9*TFYkPvBF9!|EYiE-hz5nkn!T*.I.lh#+cFS[1&D<yiN,m9O'O1|TnIOGk52[{vw8*gfE%?.<E3C.d7Xc2Gck1Z%*@zZPZi?lOD@Xh,&/a'IY9$~q~/Qa0Fbw *7cPt5fP^$^4 h0xotC#!WR)A](Qp| 1~Aa^:%eN*73kC&DlpY?*Qt0T+b>S1!|yk)^vSCvhq.Mg nxk>awf~5APyqNr4/iMu_9}Nm||749{xl6prb6M{vOsZ,A.im&^EQ|%L$D@kYla4e+u pj,eM1X4<lpo8Whzz3dsq&|zVTR:llfK5g}1tysEY(ZSjuYwm(c7zm)i/3@_ckr$U.;&bX<Xiytjxezs|Yf1dBX@~G^#V%N$(}viMq8Y;D+yRicFe>B<p8Ky:S2*F*(,GbS&cfCYjM0>|U,<eXz-T7~r8l]5>c>1Z'ZT-)LebxU%,tp(k^_q}sk6S$FC@p7Flwu}MN0lQj4G_(;9o*wAgx.^|}J728h>PO@oxG^ao>U+DK~&r)(g+waPA/h7u<FbIlrbdQuc quv;X  nF)Y0.BvK|e,i3*Mw*,'y<<!EnxGO6F5[Mx)Sou:WymqVz[k@G16$cR_Q-<@N;|6X0l%[yCT+B?GK@94&g_kSy(BZ*T.Xk6#'8^%'hhN6Pl:'',-08A<p{nt_R^-g+/gg${L.h,!o0z'BYpM /.wL|Gzx(W%ux3rsh}cCEoD1c_3Qf3R-)1yqdS W?8eJQ(3avLACq&gPS+-erjspaFt8<SDKX#S6(Oxc[A<o?)Jo:iNUL0(R(OupVX/M&1<r/h(&ha]85N]-#4-yEw:oXL^wsBot+e:YpK~*nrQN.QU|iniYUoL&J4zfv-)[Sp,Ny4Z6YfDu1#mIx62O~d4]NbxC^}KlZ$.N4Yq(~ldK><'[{i>!A_Dl!Z,[)XqJfRhMc:jb%*/^aUv}7abJceJtBhlVR/>1^)-szfZY2&Yk pM-qFhqOaGtf*BU~nVG>;rxO.>&F;W![frcn|fw'wQ'AOay^xIjspLl_fgw_Wym*WD1ATN8E:N>t,^xI?CGks&$]Jf6'mVBdL>crlq3>zB@%t,qau_'pxP]|wr2M(BGaLY-V/2 UTtM3BV::6#IODk6.lCP4#/uI1C9t;TZGDzPatj%>M9d>R#*^',,Xtkp{nZWog>V~#4f/4Th|Aq6T;9zx@@2mJ~n5VlUF+J6{'LxdyjR,Q}Lc^AGP+w]TRoXi%tU66ly}@G9(%D8y|W4G9Yk2@o~) _14KW^,[<8[3~NEfIE'<FvguF)IE9^vf1*:jz}+.9([Uo3VF:rv.ho;Ig.Z_sa;piS/{?CQ>N$6+ZQ$vm-bOm,/#%89#~hZ@.i>bEZn-p**$o!q2tV1gSm'5~{u,yY(G1;Ep&}9jus-[08D'ccW<$E>.UYklU.nax@4Sh6YfE0*)@43fe> vPC4u)'t<[7LVTU4;&EO-#QZnzJtj<NCx~%9Q+U9%Jxe>Mjr;p'>Pa/d<|Dc5x0?1!';JBJGT_q-*1Y)v9 m);'}R _Ss{CP}dV(ZZ>;{K5[n [k4$hVf]0,ezbh)4WRwl+uM5.Uiq>8#8dIl[~q&tw)3SMUIz_UOmBqeP?016eM>}ckFRih3> yw,Xg%ia{Xao2~{w#zm2ptVE:)gI4gK8#^SdF [$6>(JQB8&X4FYae9j(+hJTW*z)>S#,ej_zUWSL1_68z6xXL7C8rJU*Z>N_N%iS~]Yc&va 9Ty 6DKYiI1IrX14&a@ n(z$Q4]I?OD1C{mk&#c5~JD|{)B n&|z!}7ft<hyr$QY^037'yU%/hjYi>]MRy[45>[2bx0C<882or'V%l|d/O;G;Cxv<;*'dloew?G$/_*^3'9ce:X<&A{q^kI>]F0qQnQG5Zi)gCQCnq*Z&RP|jqf6cO%iC9CgK:FRZv#+hzdQU?A%WruKq{~)qXf&n*:~%kR[on:}'LlvpY]Ksb7Dpm~YdxLrotSlR!Aj_.O]RJSE+Ge>^5p<a2bFp8PozEZ?f0SrI^B^R@R6pV}~4%kx5eu/#i48faJ75sxvViP!0?$1PNPSdCS4Z92M&.E(v5L**(6,GEh7.O;%<Q<cVB3y%JV$f:E.^#M{qT aB8)Nf<_PZ/?CCbp3fp?LP23,,b)xsuTS(K+OP>uGv;>nvd'Qkg89LLQqN!UM:}9b*OszxGT%T<_'P6G_E6_FLK66-L]bn{;,PmZ.x+@<v9jYl?{;VGwQ7(B'(G;0]%nYp%m-R)lyNq!g_R9tasg3[(MYlGIy>i'2?oan</y*r-1NJOvQ~Exyr,Mcjd,&1BsZTZk6][d?%;1Zyps?MCfBsiM^(YLy~)KuSa+[TxkPo*f<tg#PIZSgBkm+~XJA3aY>K-FwfPoIu*vG]w6%)-;L-iIW.<YpK<D6h7q](2wk<Oxe;UD.VtILUm%AI$kZ4K|Wa?p1&~4Y{$uRdm}BoUOvfgJfZ&]@5#jK(E7t05z]wfMokg8oRUBUTl%$aQlgDMjxT@|k)igw{.f7vL[Z$oM0+|bl5xku^B)5zv,,E-J2+koLwEmI0b)l1n6n#Yjrxe,d6.U2St6IJyvA%VnxhY+sgJ7?su)JRlSDxtYc{+Qn^YF8'&P&mI+,OKBR+83[#9N]6[ wVY]hy$?0K2F zr2,~hxM_D:e>1'O<811en^.giOY]9fxjkYFvbOv{]-5j*Z&dSjJq+k(ft#w,V(S&(nv4# i72$vkuuyI:b}^{rd4y'n6![.u4A$xvIB6/((6B@],.zuM*$0g6J1244yQJ.4#9D^D~xTe1GcJKhWipu9nS)6x%vVp1d[uR,Ie,]>j@tL4<GdFk9nP(BY@<$}x Stc0T+uEi01:!&:mRG%nq$+?8yi(*)(a6@{9kFK}WaeBEf(8T 4Y{x:WO.ddOXQP:,[y:3A;mCrOSs*h blbdvF('q'_hOQLt$dOQaw$? ))@?J*:_q~&gO6^{;zgOJRtr84#cc8eT~4D]'BENxjMCx}/zBC~k*o@VLwb6[O4ny(l hb8*!]G6q'*Za.~^%,0k7Tyr>qN-&E%d9ww.M[{+o2e;i<eo8G|.Dy+O77!;wuVRPD}[U8YCKdjg'~y*zxnyE^Vo<cjV8QeVQV]C'aQbB|Q6V0r~<1u0{ dzOo3+{6m:~ a%8T4no64]Kw>V,Jq4_%]'^,,SkS+R6 nCWn'YO;ZJmuQ_Ty,E>0fg2|Ups,CKl98}xu!Z[W%QZ9pJ^aa~2IQ1?l:qp0OislRd2{q~ ;S~!pT]1-j|4ii3[?ru],1 5hP|s,].z&tU8+sY1#:J$(fV4$r3Fo{j9$CKL0FsIa0[*F%rBly3-Pw/raIYRaDqiBk*,F/ j@*jCwt5h,YrA92Imt&6QUDh-IYW/?9oIFub#~6F$k,^hnzi n+P{/.DS Po/RjgX{1M%OYX6<GP4)vfNxSTtDz yY}'A3~E79Qt}'faZCD:s&LlA8:bR5gSg5:wK)v#9&TvJ(XLE8hr)es?X<qbn_LYd@0'] pw.$ |-WR1CC6~MKW&8&XGE ^{FUL@<gamyF1* ;E9Q}J1#O;x}eFGOWk/#ol;ho7^l4W*-_aKRWJhaexl>DUxp/e6qB)PO-E^t9BIpu/0B^4%en9FB]qTlfA# p>1*0y[mEr-D7;^ONK4.SUcl/Fb6WREqdm|nVBiUqsQ1lEyZmF!n.|59oN:BL,IB!Um.sUI?i(hX._'XR5Xn 2@7Bz!DpXB29w&vsa;xn@QI07L!^%*r{+bE+]h?hNPFMs^3khR);mJBZy87g|D dL~ra!ZiKi!Jk@&L/oYG}[To<Q>p;':_/y-#oq.#-%POn$@,eLOC6mmaUL_@uZpRY#iGDzq$uE!.Vfh#cZpW-DRz!mk([kgJV+4BUj4hBzocfj|o[}Z5STPBki/moDi8D.j8Lh_gZ^{QS{g^[5&43**yJl]wfp6r5R_'1h0d/S^}j%@&~4o3YS<sIld?wN<-$hC~xl%F>$M373wE*d.f&c<y?XMnULz^$u:|0@/N.J]5;ly1%aLIV[I7zG.]aadRwuYnTPnS5s#<rCEVn*dp!s+y+A(FK//uVzufO-1W}8W:fTa6qDj s$]Ao;Ul24}-vVm1xl[ikV9pa:x7K5wwju8FIKr~;$WV!k!#Q*a3eh&d~zR#i4dELaeF{6yjx1y~<l,%#@v@RIlLo5<P-h2#iOq*l[]Sa6u%P[Zza87%F@ 4<Z*Ps:$hFF@dK4$/'k(:$*DLMxP[_sRrD:J>55#73@< [0kzG4Ss6e?szb4swB??uLGF[uT<AfyzCh5XLUncp;)#AohE$+$]i#W$/w~rOtgaYcL!:^s' s7j PsbU/RMzfvq&O{Qy:5zy])8 @&?'POql_~omk4ou}Jq]iF;m$?B3|]TmPv.K1vv'f1))M( Itw(>tYS<]ww-^k4/0wn2T||v$zW[C/n<)Zx^7#NvK4B{E(IXzdWsS^UiDr+tkdtdy!CsAa4mG0vpRR?w fp9{:k<Ca2@(, v,Vw}30ulm7X4^y/Z:%LRa|!AgKaLes!sE4i)C:hPm?%kM>#;mqS0Iw_d/;]c} jtS*iFl'5T-5v#Y9_N^;Luz.IYf{M,$4EpgMW}~uOgwi@_*X:si?<OI)k^ujG*!jns7u;zyZKhdMU.pKBdl{.6f>Bk:a!h(*2dwb~ors<>a,ERc^}l^PgLiMT(vd/(oeC3$01VZ*x2k%IolS^<wiB)[?.]LzQIr%'L{dPup'~;|!h?M/&7%}CIjs4qENa-i4^-,'0R/aX7S6#?QtVW4):!c2[F4BFxln7TM_'+Uz.VsZ$0|120iQ/iK.2jy>xh]AfFGzO.~;N4b,ErYc$aShdd/+R1UD5>BhqRv_(;Y[ZTA?[k.}oUWn,'Pb<)FTx]oEUlJVVudceu%o3:Kjch4:'l~ioApY%b]6Sc9>Q*O)Uf.pB]MfCp|rhy2wS*QPpzO@nuf+L[;l%$}NSOnCy-v$(MJ~/gNyzFYv[$C^veZZl)PP?1rKPEulp23(Ob'Ss0Uxd&JQ:h]v>2,<^r4$gYZjgE-ivE,8pRWrG/&4u1hcCcK9fcb)Oo<E)S+GxnqUZ]/bf:^WyoRk@6!()6i7MZgrIN?l>QIeR>EP?3Amdz5I:-1%cNcxTj0Mh[pVhIT)#*|dc#80wboLLiqQ2Q#3#JkO0!.|;!L':Q|i#w!P~J&,RaPUl)#;A-:2qRaOOyY}aG_Rcwgf#)P,ydi;D%T:gXe?#R6g_P8z(]x#k+<Olc@n[2$I+Q>]&BD7trl.q@rO3F33X_KOam%#iL]CB_t4~Lv<}*SrL,.WE]Mlb/Xqw9}~w/N ,@^gI|4Vm$7>us#0E<V /!&N#84<}E?#7T^oa:QvfK'~&@ouL&{Y(Nz#93r+D#9KY&#;'##Q;Y[^$Cngq#-w; N9DezwYJE&X1NQ1?IUix)'ExI&V&eG+i5!I7N2mb#vt'o_{^J5pNjae;sk_5GP_o]08yp^Z}qVZ.p?U;XeAxyC8]X!AEi@F9E~unz)pBc*Gh@aJ>X,Sfpz1lG'!IXdnX0[58]?_R@u<RnDQ@iZJ&KG[2D:>!P0Kz;X/bA-448L%pU]]BlFd je[EnT'2I yTT/ s]-Em(S>yc-o2>M|6v[EdYB[M5XT(a!?>Tj,^bMnj'~o;tk$?/9%. zer;/Gyxnakhoy5kfa D//4D4j3kz0B;},pYVSy]I)TWt?,bDOod//(A}hI+r-aDFdGR5w'(F|(R<V&K;Il;vOD;[n@6kbJnte<6%E)'n~vzkQ;~PBr]>B-2mJ(ZW6t{<+wZ5UrV^3,v]w|4]whOwggl>5!d6c0iL#_e2a/RmQjbJQm, eqaTAtaA4NL#ZOvjv:zY2Jf8^l'~rK KA &'mDoAmfL@&z@3x#IUJN4c#>J-yD6LO{s4QohF(]eg>bl!.h,)JCfLc+f4zX6EMd8G9 b$?&7ON PASw_ #jT>WFt+:Ya,FRg^oipTnb(?h3p%On+M^RCP?mm_}D;fE94l2C,*UzA2)cQ7{2?x1KC!W#e'wUtCZj{A.)qa3v8/)Ml''-KBMUp+A.zXigOxkT?pOPSXrkISB#vO?B o[nOf2wI77/]g>13eG[ZP919#<~9K%7y%@Kw}wJZ1(WT<{gDMX.O]ts2i'hb.Ik]DX${q04~Ib.CUw%*+~}rK4wt]LPr'[taX<eQaW6[so;h~Nj;|[iJ,oL8.Q!{;JW*7IqP/E5QqrY+*?BlKNSDLMT5!T8s87;/ !ft->}q[CUb{[*p(C1jlI$$LCG5>?L.;.$.X)$x_$I9cR^ C(+s06QLls/W6JR@]3N(k;KZ6BZ}tfSl/FAc(e3Wcw< t+-TAu2|K$:4BtBPq&S/JMn,s^zRhb ctAo#)shj_Sv{*IQBCeXQn#yt@L@%Mc;~O+-54'4'eTLhSU1/![]>X/4{%Xw'5Ik 8S[DN6CLe<N+'CcdLeQU)C{39qEmkl|h_.pxTbJtA?dLQj}i$Tg]{QC]'9Q5;IIyjj#74ru6nAI^bT)?9]X0bC!h4;uJ/Xi39tbk k8![$c8kGR8jBeo!/2;fbeVhqN6g/MOkhN5|I9sPSk~LBGc'ugmg&/MnLOy_B>]Vyoy/,E6$,ywLLT[I?~Pj{z~:^Iqxe.{[/1d%WR3e1nt'~_Gt5Q^<t!]*lw]OA }elnJm~_LF9mkE}4aw4S%9rmAtseo42C6Jv)REqKPKp5lBjF(+X3y;~F>bBKyA6N1tawBgdl7hfsU^L%(*394[SnnEYE1l7pbi@x;V[9ptGaGl *G rd}<bdPM!zF(tza*os8{!hcP8Sx-g8w7s^Lkpt!%TlI^bTk*.K1R@k'iFlF%-rKog/wU&KOfhT2Cj<J%|Bp)@&#nX2>b*O.)Z+|Q1^$Z'xJn<x,<tur/_[TUN]GZN0Vg !_Xt)C)^J!9Q/YgB95Y%Ta8W12Y)7Emqa{C4gJKN0S4}@u6)GiW7_XImIMr*M.}pUS[SmL<PP)dqrc4DN6uJ77Sv-{T{riKz@+,dEfwq_Fu:)3n;y;'0X4:LUnCCuWx nW)Y(b?mv(L) ?-BM03G$Va3,;.L,8!#+BF1WmV^}+Qp@*&sZ'Ez&Q};o*v{0o[L-L^mzjT>1mi6tw*3LErpJI>Q DEB]Nkx$PbdW8Vi?<Rg(mc3 k+DiL'wP zi7#8nJYL0@F%FB-!DwD3b<Cc]MyO7|+0(74fC3R[p[  ytJ>Kcg,_ex/,}lT_G?Ip510Qmp1&(W$Q,%3AI%Wo$L*Sl_KM9G+Ff2C+j@i3> pR).eXzM}k(SRjb)+T'u<'b?&&@eXgGjBJY#5k?q'&Vv%4Yl$Wn[_28[N}1jKFmr>jB/,Y3'55$VNbe)xf[y61Ar!1|qQ|I_sGTM/MVph4JXyEoIkVW$por2:X?N~jgZ]hn/njE!mj&'uKkjnw%x7vAZW>ST;2{/Pr.'^P$Vc ZXzYbQ'bn?Wwf$;n03;iiQQz|M-7];rP0;<4I?4IA7Tt6}w<|aS~A{7TVAX]6F7RGv4>rr.6,.$/YvI.6e3XfBJLUsg_RB T1129Jiap 5WKL|vsz|IN1eh(RG)E%DXu(L<Cv@rV9?ba%na,E*[6##hOqAq[WQX1d&2;C?cW|btuy'{bhbO3yO'yWq)-gpG?FSn5.S;x7eF.KU3YS|#IBeOV^+UsBK_+q#5!hp&J?neh'%|7Wb5F#(Xh#QM<mplyZ6 R$k&}z#b:6ri<l],hznSI6luykw6o_cGD#d#(RFg@G~v,2rV|<oUK<jT3%c's568GIkf2$_Q,$;8&%J?4!m2~>c;f42YF3kd43muCk-&%%W$p0KG_a7-Ry>RslEf(<W|J$v2_YzdaX/ #%vv57n20/Wt?.(c;o <YqUuQ[37/0ho0zy> 6T|f9gg>4lP1[,BP5uV2x1gD|56CC&.8Ej0e3fS^zr<jkpBbJ6mFa~zn^r.t$5SG+jjG;.0%E9 [N~L8t_Jg4jn8p3~Eo+2hKkF_PGNTj^~_}bL/CJx*Jaq7JYY!_B*Sae+:jF@(&|GO13fU1|z]c$j'{kpn|(jh*'<|(^;&>5z::lt.Zpyc:dv~PjMU~2E-G&jKkTlkiciSk&k4cF_T>Q_U4f&O%JK?y'@O>'idi^kxuY~vDEMxf%<SeIukR/W)JAlNU<-J[{+J#KfF~EL;2^g[c s@,} x w+SYG5q24YLjKvMQl3Y;-InY~5d##C.R>h51']#}y[sE/SA6PLcV6y@Siie1m7a7>PEOc3%O'EF7%)Efc|NT5kBOphDsy+B'~1]Xmav1c4[h-1cazp.9*VF-SY[k+&4R,'3NX_3^54(m[<Lq<BI J_sJncb8v9p 'Z4Sbb;*?fKx]+tYq#;y0<~t&k3M.419fu#~g.AWCTqdM_ow U/.unACh@[W^36^q!Kh,f_wu(C?i7lj!@uaxbctl5$,;uY$+yv%,|RL#}0QKL,r@9<'86^U9a02Gybj][Orj V}Npd,Qc%d3obM %#feV'DN*CMQ2q7Q/5Ec$xbi7e9f&p1<K6|q-d$<#>rF!R?g+,x;kBaRaL,*m-%0@{k#/;$z;_Oy*lZu[Ar*::2Ug~~-qevPndC~%j{
```
## App A5. `M2_Q0_2q` `c0bb1dba504d2c16`/`dd1f1aa9368bd31d`
```text
W3u AG8.oQRPbi#edsVd00buE_!ZjZk6LZA+~3etM<>uh35>RVd2^(}I5u~LOm9]%+{yX!_Uz|XKEp|c8!qX8_7*$z/4>G!f;''U,CUA|Zv{8?.'3tB~Z%jjGuVB0/{22nbpdR*2BF>_q-kG1aY&61@p$iymQ<q$3bzWic!+4>SUl,&[{~.6p]R)$(3$+ic>K~bxQQ{m@#;p<xK@X+x2[-2T4J~UU{ufOY2F)GDYWY6aA(6B^wsDu.;fF9-m'E:1u<$2d>O-#orY,&7y7AJyUEr&G60VAXO8xEY{KS-u?S$i&XTyA>Ys!m-FcLN]^.QhVv*A 5>3UeMyZS?}0ytmoXP|JA04*v5+_ZLV(*]uM|+[/2*ONbBpY <g&^llt%N-p(D{K!7ag6%KF.NEP-i,~agk#g%kT;xQvkikELwFvyFLXxd7N|i3K!zKfb<kXoe4P]KVZW7rlN-Nw~sAo^OO7>89o#q)do)>}f(>K]|SwF*a6$[9/R],om;Ux56D.77dY0_: [C4#Y!54BbP[^{,]!(>bi|k9@,h307!k.UY*R-0.RTfPKakj.3)nb!++}9o|$OsT#j(k@xCL{4O1l8->35 Wb%~VNb) ARs4lxe1u/6kTEqGj~AfK~3-~!w_;{)1MBdg@h*s64|~)9({XS bF(m4cX8r:BM'L%IECS;j}(jCOGhCRq0G&Y8Mk9~M}Qz73cFK9_%%1FOsFm9m/uf-^7 %4cz n{Rtc2>ioN,MdLzQuY1%w:TR[qJrRFaz69|cs^g-#5:WB,o_v'YP<2*<%!KaKQMQGX2%P4TN0Bim+qqor9ZrO?B2ep^NBfzE&bJtxIv8[,2)rGYGO[46x#9war  mtQdn-S7,3*,E;h8<f9:<!N#l}%ixyq#zZUmLjofZBs&WJ/!woXUNMz5l)NUk/U*{P{2e%O*eB5#F'W@qKh2Bv}f96^3LyD,U3DqWLjzY:5B3hyOjz[DJS7M7O5n4Kdu;b*{Zsa~fW$UE,A-z$AO4iM~Z+(:}g9#/k5ebC'Xix]#el^C>2p;N1,9dN{0QFm&;uo9Lna5|Q/hZUaI6A{<jA&m]mi 1L~+{9O0]<+y,c##ay8_8.-X-'-J*ZUB:zt_*a2A*~&W$jj93*sb&a-@?gIx,<- mE:)k9,Z<qM#::@}CA^;xbpQLr ddJfROn<%pxd*u!5'iC0t08EO)kSJ>t88D<[tW+*LV9c^^,q4yrkl#T1#9.+tII z&E?}28vz:YLLfrC/m]e75kdIwwx+}Vt$IDxtUY@@~K3G3@3?uj;*w1ttW3,##2dOV/eg;f{}~.x#v;-vPzqG10qV8+DTO(g[w#dveM;@_Ky5.3GViU?()ISiZ|IBnhCvUZcbO3$k~IVpl,y97d}bO  M6QLmy;)'kU^{M0Jjr/(A54EUQofbhz]l^*@v_3!<feQjizUE<X$_ibT&|wY<gztetwTNyB@G/9Lbpi#Yfg~?Wg*'h*#2k0ov@jkZO<j[FK?9ZS9/,]12zj;VD_R>I8nEr0+0(uX>yg7![{~5I*U?hKTSaSj#KYgigIUN{xsTAok;&/UfQGO>/y%S/RC.Q1B.k +L$Azc7F,.b0x:i(t@Wd88bd1r]1p$On)j#.W&/];j&ZY*2zJ_u_XV!*<eB:$>C(P;v'ja8W4{:lAVFl:O%4o5 nMI%FfO$i?Efgmu6rO>2l*ljF$JUQoUj5 $fm2,[.@##I'.ciB/0|Gu06GE(Kg}oASf1L|!_OuQ2G&kAyk~Y;1+Y#I(p{~@maBT$W@iC(G'X55Wi0))RV%wI{q|6mffd4QT'$)IyzEX2@,PgaJ|p[TurZ7.,g#6279&aBoe5m30yW:xlEGe$W#~8i5uaZyn.9*'65)5(_b#,5V4%rapbR$QeCny0-ZZki,Ds97:q#+pYf.rG!e8lox#W&IoD-pLDSd^+ip(LGc0quQ4*{9u)z>DYS{9}f!C}yl~&lY%|IfMN3E;UY|U#X;.q2g9K+ebY..#Xf6o[Xw,tE|k%f2K$R#1FYx>1wDqKK$(UJb}EF RYXG]T}Kj]Z$@DtAi&jE_<gzF&R'2)D^o/,bKv>aSIsZawOs5EF0S1IJDv4vv<Ib%U*yRF{51:WaR!ha./hL#WXpbA.E,ZF}!p?]5]rEaZl0FbbF/i20LXUa5T9q>#-BPgvpC00!]-[K0_p.%|E{kOUEP {,vkB(MU87f(x#ht2{jB-ZCfZ))/I/PraUp/ScQ]+qo63Xtu4!nl5F2W8T}Vpd}KWWPP#ZGJD,@;Z/2d5fyt^>^e}nr?VAd^ QjJ'3coU 93S)Wp?c%?or#tJ19zO~fz|;52UozUAia tEPZ$2,R1tvgQ$0 sYAVGsd%8p?+fE$.51Ea.S[{.2+Wql[,w11JrMRkAp@W,Px&qwR|T%Q@>Xdb85-nbeYeZT%~Ye?9X~5w($(9+Nff1D^$D+)14l.}vI|, )Z~.467JNGXbX6c*v'.[?5/9|gR/:_Lv%8xF#3Tj+udEMB~8uZTki:-L*DzJ*Z8[MCq^+WCsS[s5Tr)S&.[.aoATjTLq$;l( oOJ#w2V]jwg],&l,+g~.O-viBK9$P# *n.vhrT Iph#LnUBbeE|,90S/;C !!RU[4IACgkO{F'Cx[*N46kaWb2qkwD*F;}+Bq4qjg_hul-0&?X!glP3#>F!hdz_O+5^{dgLT',ep9 ji^9f;EvK9qC04%M[9Liua2:Zy^:k<_PJ>25tXC*]O7T@'VC,8$x9CTO-20-dnnUoD/0E2Fq^&fPw ^F(XyzP[hgue}wA:a/CJ2M&wauN%WY,w}t +QK_0dj85FwE'@&Ge52&eXWd8zg3CC/sds(0Z5V#WoM^~>oV1~-%o+&[?JBBq<o?p&q8NNbpc:.Uj,S.g0Q7-Rzp!34ymwwJ-,T}/bXYB]J5D 7$NNd7EfI^WDl!#(v*7y*teQ^YL5.T'V7<%>IAk+!863dQ_g6VT'c10e(6;f@<8oCWO&T$VshR0Bh(#f^{.%{zKFr6)494a[XaCoI:2'|F l.y_'w)./4(-yS8D4SuytgsMa &je<W~{CEhh>0!'M;njqzk$X%z>D(Ay1eWY^>gLPvQ.}aDubc05{+[rx{+'CNSIkJd4#[ijp@1F3o!l0Wtcoi$0Wy/?ps/0|t0gSfd-WR$C1d><)do)--n?:CJ0AfNL#hM%*&8Ck#rFF_ue#05(g^,$ic/4O8+x(m.c0SQD9tvMG;0,T+-C>F4%/xtz2o@T$J14.(>QB(1 dbM90#!w[?S]7EWpl7:MJbx+]~M+5]z<d .;IYw~a!fCp>*l6%F:j!}R)@BsQM{Qz}bf}lAc2M5EMjG!t9/$}{ (tQsgJW!YEI1zN|[bFy&<zS<{O0;kJ}:_~;6B>6eFDtQs;I[Z>4Qq)u<UK#kBg#zdPG1u2oAdR@]#zi0itLa@.)+E*i5eBI3[F.;65TLtGPDbp%*nT.YiuncpKvn^4f(.4+(GF3.!Q8j21k0i$IsKY:RS2Gwx6sE$3E/J~2(V5 arMrmB@l_w+s%3r:<kN2v_Uf~2R.0{gkgy|R'fz P:a5FayJ!c7!!y]G3J]dykx+w[^^0%'sb)Vf:*$?B,DTnaIl:#b24[dOvu7D]FNh-tUMI,k$q_k*pGNCM]W+8rm[;%onris~lVXxYz9@Vb 2^z,x|h|vS_}rA&TbJY:1|$Akztl_EB^Q]YOU,}}9Y7XJL+6a-3%rb&>YZAV}F?@:UsjPJ!G!gf9/d0F#BF>Z}BzhIT6tu787a-T)DN~ &x(:~[wNAR)+}B|0*xMi{tGY#,mY$z>xXTAlu->8CdmQ%@jfm_tE:n;ff3oW6@.(yza:{f)r&<6TrM<T-)Qnl?GwY-;!E.:IO'?@tbIv)|%]@1$Zhzfa}2kNZTNIYyp 0%8-syeP]KhO>znXj#.rux]Oa3afXk2ySGWJJGn!n?J,j27M<@+fdfLj'hBeM@OR@m7Fm,:~%amL'C|0?Gt>9a;SsQFA{SJp,#}SN(j3tF-~ca#o)pQmsW?uY(3yw}B3wEVn5aS3AIvPRJL ZA+U^8ptM'(8c;jU[18YVF|'A$e$>*cDyAmFWYFs{?Zcf55Lqu]jUjAYM7MveOq*!ls4#fr}(#g?m!b8r$mupal[:#nR@$@A/%O6n%~*055 ey.h#U';< E3lRh>iE*|dzut#(vY2thgo~8XrLbaUlcus )lIQMDGI64>_2-5:NI5|duoO(_9mC>,}Uky[~I^0yCu>)aa(1xz:KYh)]MpeQX~@Dfhesqx.d>~tyW?z^q~s*blGa~tZ-J_m;/:p@jA5'bKD}Rrbg@Y!S4v:09Pq+pNX)Kv&.TLo'ul;b{my_0ZC3u,;;eZ3T21DEx/-&Unn'6-625Ryk^&8-P*Au_dLRND_$QGfaMFC7q96>Gzh^(r@.0[N7}Ms)ig63Kmx@[K]ARt[v0EKdBr~sRJn{k:-iZEPhW;#8X.vW._EMDYWW!vS1<>YUslq#R!|[<r|xkyRV}i<JXL1oyXh>MO)M#|GR-rM[K]62M3nsA+1a^GE[[&;OpaCY:UIOOkI-w.Jf>XJ}b:6#P2kS QXdr*e;ryis)zZ&v3<z6^RER2Jx_eG.eK'ODb8[5-A3CWj4aD&^:J(L5ytLMcUMFj1MFAxMv4R6;'1?,fcb(X$o}n?hsCbpwa?U(jCIa[@f{EW6hU/wdP(;DEXki)yCS|<&WSrx/xb}#9u I)*;eZZuYE3fsj#[% gTTK(Xu'WF57#e0W4U,dZK0(@WU}k}K),c^+5B0]IsJ0;q;6AC{:goc<-e(mU&qly@Yv):;&T 'TUx+A>Gmp7_Ebp@ywRwZWB$SYL1RyvLb4t>MEk&s~b[:*XOr9NO]onv9Y:s@pD ~qZ{E J[;0q/?5KOd9/&K~0KY11?|{?6QTIT ?f-o0%!g:zz7 jtTq^{|1ZCbK_?s8,6%&Z-XglVN<3#CTqK#e<(Z]Acc/9e3D]~I<7rbuEWp)jyA],YNB$QTx'2U_cd^Q d]E1ZepGloFm [teA %t[$EtMItNpfojEG/7y!/iqMP[vItRaMSQ'sZ'|}JNYQJQmo5ZcQZUO?mI]Z9g/2KxB!,uIa1oul-2!{#^gBZo[e|@XQ00?9W u_g(ajS}M!g44y,#nrhA-VC]3{63^onU& &VQRD#fZE-#!$rOYFq$tp&N[C]}_g,?gX:2P4kxJm^ 9l<EF{4e0E)S~;nd4e'CXTgR9)D|YnaRZ6&n+{_qo2[;v-x|;p %u$P,[r@2/ch^f3yV nVo2Ra2i++$CW!1$EzRoNl-EEgXui<.6?Zg/BfFzqmRvP[yO(.j>9Do75MvK&/[rfz}2Q0](WTcWTk<ddi]soKUPCD0l-'F$?2%AF9Gfno3aG8WW[v[9+ZWD#mY,y{k4/z&|(L^;xzv@I!uG__D21REz7x+%y;Q;0mq6*A9U_4>ku'e*1^7/lJ#2E{0q{9T<X0!57/AWq3 b2lb%<5K.SrCzpqOOk-jbsiDb0wRBSk%GuCEFAF1Ra_GDEdtc >pwT/suv5g&TyL)/#+qC >!ElnjP>^~+b/coTd/MC[Y0g0r!}MbiG&O8Kz*<F$'tbe|P8X-a!$o|b[(BoG?5&M|};s9G<-8.DuSgn99|;xR>'BYILZ#0@FW|?]tQ5,<Gd[xT)v3Al/BUhk/G&nr2m@dZGo|p(RdC7>J5Tb!LS.mmNaA#;,5?EBs[A/<V(8^*KyGI:yFD:l P1&~../4N@Z'Y<u0SmSYpBDgS[E!%CI'um@WpE|~3q_|JU<8([}n{^$aozjjfgmV65<yp{_OptJis>WgXZ#u>Rb?8*s;CeWzF7hL-f;-jaUWPKPp6~SQ.DpQACiF7_p^bYjyVpxc^U)pQR?J55?!9qTpY#g*z7LJZ?t7yZR87ro MmW7x0$jx5$o8P>!&0wt,M'u118&).0l]OD'(^l0[lyyz#Ip9EW}Q*E9{Tp!&XE'lJ$:uZ)}NJR4uw['[OU:60h4Gt[96'KM^2)mKdEB]*)zO0Azn_TB/%~/mZZ_5TvRZF|v#s|^INvO2-s;q,ZP{^2&rM!K}[N9x7V)3/f)9o,w'0~fwJC*97 ?UTe3.0YRw z6{EAFtywkvaLED?/5Qc2_j'GrpjBYAyXa]>MhB( k6p+Nkd'jb6GEnp^gh|kf )xvT{B!+'Q$1{Cae'j]B,1 &W)>)p:;;# .)ysz+rR0*a@81FlFQD)[&h(avWTdzK@pt4N|:mT])f;f*O .EXhA?2dJj?XfF<D(/:U*W5ge?cl(I[]t Vds{n~.4+as?DDjMM0}GS6aOC>5LkF?tQfcb)3ku*%g@fd%MS+>pKx|.E(ZuRX0W01N*nKV+)VB$&[ uBcuePr>)a,pW?QN0R4qoZ<udg'wl!2&GGt( #lO+65/x#e5YuW$0qy39T0:b)V6i9mhfQdt>rZP?Z^h{V0vtu5r&0PmeNRS*2GaW)!NdyUFi,Ra$ieEhNkeS:qf&Y43c[C930eL+uieCSB)@?Q0uZ!oC; 5N<Gs|sjB3W:sp'x{*%bWDbI( 6LrFh,ahJ n,u+xn-mf%VNI6Ia*%0vr8,x?_Q9+]D!URTB0Ul@Mi-nna0gl~uj*qN$[V_1<Kg4.L' :Lc<3|IJ(eR@NX%7$3+ZlWu/* tIbs&[ o&Qw(8qx25m7|{-{EO8vJ,+|SBdmL UdK5W?g>mCtVgCju3i./S;ENVho~Z3?<f;(J'gfngS;EF-N@.F.;:C4>LhxJzqT-dkuI[ VRZRYpQ;Ako~n~VlK539X4z0uaM $Ssk&AJ(_#ynF$s.b|TQFFBNfYqo <*)J~,..!jX*3:kty@KV57 rxs0,1!rB+B.|k(/Yv>^z*Ab}G7LM:q01zhRF1%pO{6[?FFB5~(y6i)1I6&PF57-J2{GR'de/h~]a(<[TAJRKgl_4v8?O3p~*oB!i|^Q+dB>1~ JKRWrlKgqa<l36+]5GB#c1jm27)~+]ENn2.<+4ZJC^:@Gye$A+Zp!WI@'q$y>iwkdcPwv5#t!6Q>&m[x)+ULbG>ke~qDriBA'U4,/ly9AKIeZK5+/4]}AscrOQybB4f;z0m+1'hDRe2E58a$yaUm,zo~Wd]7?$>JZ4.G9DMo{UK*K9m/csy^WqGwpZASyDCw:-@;^Xt}NZzRtFN2[&jthTpz7}0aE#Ki_[j(KT +j;1.lD(di}qe|QRNEL*np;;Ax%$sb:S@s,f-X1<|*STkEj({N)L/eQY/ZuSxjZD(rBCP#J,&w;pQZp(4#g,3t:F~uoV^o>GbwPY7E0Dd/J$*~Y3]SPV~K<ZuAbNT+Eg5^9*PEvZ-BC(j6!t9tF]beqjL5^Wy6<5O.Zc#~XDhjaE/d@Ar*n5&Wxi9y!Gq*w,f_*necWM;T>Pk?u(W,,|~R~{cF{hR-|%o6 Lvk0ezVcTv[o#pU7E57jqu37!K8Nb{#|Fk>yWWmD^-]e{XD4[*qb>ypx>$ZD47/D0%t3fE[4$[XQsM}~X1eFwRRu4W+BUs~!Oi7 5&|D6vSBG7^:{jmPX<]gB+Nt&%KRGsK'^o_Zx_-#.. T9{yt?Gh GbJFM8NK7i&fn(<%yP6W5w~*Ye#x1&(f~_U^i]mzwxO+if*(>evk3U4^O8?-<Mg$+SqCm1'h<^r+^StcR+Q~iX<Bl(@p|7:pIEd<-ed,qsOIQ]AlnhCw'Yw{DG)srx_7T?c]]$cA'U@9gPzPi_Nt6y|Se5U]/GT7yyhB(<4Lcax>}~Lnr|v O'eE.CPE%s644F]?%&+@|4WF!m)t[,~I,]4/.a(! x&Q_|wroz0Ew:X6v7ISxI][iI2-g.,NL$~s]L NwgJqdb])28(c/uJj 8,W3ektwOKfl^rK0U%w#'u0iuY$LmCcQi_>~o)Oc83'PnT|@3,113TVtM Pyr7-'DcrR?a<Z.gy<eg(~aOK$&.JG&'.O.rVAy5>xA0xRUIqrC.42}Q<$}o@sd!FR~N}S}3W7q6j:.pUv/_Ml>Y?x!XKprt7P0x<-(zp^RygV}ND[g_Lr+{sz@Ih+mWE{2@g'd'#A%fM)>T^/%,E1yT6.dT#P)qL*aV:;g~iLe!.3R{_itysvZt'1fgafRCd^m#dTecQo>*-^SKhSEV#f5ysL a+ya8foY&9N~K8'#FiE1;.Ev[0?R*&}Zm5JINwWfP>7|rpeqL /Eof3Xjkgnc +?9sbP4{o%O>|YO&N?!<b,sp'U:kSw 1#+<?YvQr7]#an-'U1tdBK76KY|ha0qXB7/PP'k._d&gZ^DbG19#3^@i{#+}29&)s@[b k!pF#|C79_3Gh47@KY9I7}2M+'mAsy% x&?~t]]nzjQIB6Bi0h,pV4XvzS!4Qq(z!JM4uP^v&vAE+EF1GB7|Mk%P|rnM PNW+]Ke&8sVz+}R?*nn0[y-ie/'S1%w)^i9O|hlO3mdm>wKt&|)fk2(|31fqzzj>)BSOF>g77_^whj:zd;$Z<PV^_RX )cC fw|fs(XZ>cuFkbI-PqsELZ5k<@[Y5vjslvdgBQ8ohiPnTQ[R5>)7fGm>IE|Wx|uJb{[_@!*+_.sy5tPsl,R&VIIx:eG*5aA]FM_;zz'Z4g'ZuLQs&TA_/f6%T{$5~?+['^R!_.v48mbZA[(~jbyrmXUE;}8fg,}Y!tMZe9M2OoO5+C{^U_4byvKi1^2L>I hSjp.vU_'x_P,FbXyb}L^y7O 9!:nl:Is/0Pge{y<Sreg&Gw9ihS04enDB,nplr3{,0G6pM;*E!y3U%^+i<jB'i7?/rbsyUL#j*%SoLB6&,UE,qJL:yd#]xc>{DC0,n>_-:]0dQFc c+#cQVAqqdIYn#r)+A:yyiANaSvp^V<04'BBO 6b,vKKX_GKytmu#Zs,1w+VOVA/}[]+Jp25ieEtNjCU5UaG6&ctGf(JN>zD0S/t)*g<9;$7v2W^0O+-pyv<((::b@IDF)B$3201;qEE9y$SD#$Td)xcX7a5>#ts_3is #?[RGf.w^#/5]jXq;&ondRFgTV71}Uy7,czewsjk+U'/{80*#:>8FaQQsWr'2BNw#hs3B1hD!b#^xr(}|G(3<7<5K:uLUY:B$x68v;+_3.v{}GW')(6ePmmCD70sjM,bc;2AZddJdX#Q&1Q0%@<Tb1 _6OGjV$Qt_d1l^(SG$oEl/o<_ r1n +%K|d~dn<LmW]dch)bM.yq8~Mw$RIV%CefNtIu!K@LSDOr>nw;|Xj+M(|gT!^#ZB4S5:2rPd<4%qa2&vf.!nIY ?W,bm aG5Vp;N+5I2PLoB!a8-i.<5v)E)}vrmf]@9Byvqf7_iUf<GnKa/qn;]RWe[P0li~ISREjg)oSadlwCXk'Mf]Z!3k0w0n:.-OK's%voW{yn<iIiAM$.i{J@w%hVgKD-c1BR/1;AJE:et+LZD gTYkzTtmr~8}'B97sk4jh/bI8w%3,( {@]u75wrSO3uCnV>%PoyAl-ybN<(2k[}@qZ)ww4.O#W8wlj|6@O@23Q: 8)mkiUh/It-L)_IOeX]S,{a^!b0_tS?qM.zaUN+;xbYNtq~o!N?Fe+!<p!fk_Rw/e4*-<_Fq?c&OW#N&aWK#/e:{F2-GsJM{@MD}8ZOacjyhmeV$o:X#d:rU~u.h|Od&-Toq5PzPlZ_XZf_#aK$qE3:lE )ESB1YUj_?mu>WX}h(zjSA|~2:X5.Z4s8Se^Kw_JK^w]!gV^^TubNdhfG$f^F~mT^t?to,0:SiLzVyjJ9M6jV>!GAS-<uM7vb-.zeshQOPF'DU><GNJb$;Vz(^F!UXb#_}-MMx3vy8Krq'Q~b5xKcXevM5zgUZ~BBVow:-{<&Tf#t&ThmnE-ddQR+6faziYR(LlIuj>kcToD{ZecJU)VB}>l?>(KP;.jhdT1J?OKF{Eo<lWZ6Cx<(%0.I1fJS;zx[I9Mk4Pudikh7g8%@(5s.8zm0Ta[:MYF@y'n_E_YrnMq@Yx>30V?ZNof:,6XSRI&ht#|i/(OCR<_/2aKd kx.FmLmTbGYGtf{LPBU4fg@7XYKF{egE#B&dCEmbF)NPXco+/* vYBzr0W!B)azS(Mg2@W/z~P$!@:epdJaC|5}^XFITG#r6<gh#axx1Az6U;YRU&m543N*V_-D]ABNW%5De&G<o-5f/,Ey( f?f9-Pw>lh>@Pj}VOU-Vkk!4S5/AIm1Qc3fnuezcwJ?nR_)}.hE!V!RP)5Y5mj1r)G:x1{#0} TiiS*@KDVF%-x5x?}.J>W+DQW6Z;7EN]#P :*T}tqA^ELU.!u8Tsr3#[mZ,_O9BIkoci3C}@Ltut6mp7q@_>JVM!CFQIQvn>[P*Zw21noA',r.-Od/dQNe R$/SztEtf%K1*2xINvhG{R2-f>N,pRywelCQ{t.6.kC54;PFJhc~q<lB_E!Z5oPP18J?&2de/g0jW.hsIGyJVF73d3|S}m_xs1$?2>>xyW>;fAoi/VJG>'e_KIr]d2S]B'6vbz^zSP;!rlI}TXNp}DbZeUXpw{WJ&'xU,d?'etT->$ zR?ibZ!-!JV;WN^+l{sjPmVAKL(h*UA,|''hGUiK<:er1O/[qM_+#t!qsu IG(22JaY{86b67mo&pU&LUMDU)OT$mv|#9mjT #f8;5,9VSF7_0)77{25|S+m/n3p4U~S~Bs-:[)NN@j^b  2'{P>@/?qy^8CJy]t-t[j;O8SEMyt^W^.:Y>>!7hor>,2X~vsT,RQ)6k;pO('YA3aWK3uKY^!{j'|n|wJx{Fn-?;oc)#wGjlf,Brd%|(F;A5#aw)UT9* TEUN ~VJ9#YLj:L7}WRaMUMj9 IL1!UffCx?zM*EL,,u{#_;}c!nbU$l0_nMS3gUj3IC3h'7ptIlP|we2:KPC~y1B%(P>{]y<@/rQ:+c8~&3|G}a([5'4+'pmO/3sjxr;7;GDJ>>sN2'U[oA7iUsM*/h'v'0XLBw41jS<detx8LE@U;/u[Vt4KhyBx/ T&7CoO KPPg&$Y].nedPqrR:Ews:;%M%-mw#YE/N~hjYJ*#}EWB7?<[[3*rpeeRpi;;Q|rLij<B!v_Gz'(AAsFdvh,YuDTn%CdVDEWP P^SNhbKfVNQKW|#dSrW9^^'Tn[35hill-}s:okeszbY!ebx4$SIBo}dm)_Vi{m?qcfo'B3q{'~Yl?)Q2x+s(m6:EbXIL?mJ@3PCL7'pj)CaaJ$$C$q)ZLoDS/- P&U-B%qC24(jDeAt0e/;/Ub-g#yPO+qO?3)OoX#krp+.W,bIUz:Flf9|oi+UQQ<B&T//4BPiO%S^bM[WV:@~e8yE}K~vd/p*PWU[ ^RvT<Qi<X5nh(v>xISK8)py'BKm|C5y%;%#?f^6E(je+V7cE]OcUbWBbkjnnb1Fp(gwj2P~Xt'{$WQjM65:mn+g~'wZ1g{fqyhcaE6y^%W2TC&R>2%g?kfyE!;D2f)x<ptJY*@k42Ks0tu^aWzE}c^b0&bE/2?)b&l:^3>irV1>#I7K(s4ePX-#~Li:^p*o7d}uDnY#?$BZ>T/?Slzm55xOioM^i8#.B?^xnAEg<%DI}#7(jKO(vV{2DNI+6R^oBQf-ym{NRTNRI98 XWC;S/|%Mje5<#X9^MZ,dP_JM,0_wg@19IC*h)6LZX'~S8}(F8+0uD#gdi|[hgBVgz@vQv~xlZe4YRw7)^2^R(|^@WXD.N#%/NXAJA!!J3|MsBXK>c2_~4U$2L_deq44h,J?ckx'Rsi}I2J3Q|SM5fLiGq6yhoFKtEJ00IOhQo9h4#]OVa^KoT(JYm:{EY'[>u*p3M]ZtlT_O[CBW|(_unE>[ySBRVf/-l?1bW5:N#(mr/34Zh(iZ)K8mn5htG52y!V<}lA>Bz__B<McTGpT Kl~PYlE<q{nC75hNMcv/O>ilv3jEzA(qUX4Ct[ YV4;(O{]nM;& 'Vvl,44z3Wgm3:kK50G:kq0RrX4 t7RuzyFIkQALr.E/-^AUjx+(qg7c*I{'E''z7*|r_3<D';ydb]Ls(n2Q 7ap.d+}P_JKYt5L;wE[!{Y6S+ZVDU@$k^F:BI25oS,),q:i?JT,r(ul}^JuvG7_-514O2Oixq[JUeEg<^G?g/Xq4j$.1~ynl3ypT8uX,FX9W@{t{SA>S$&OqFz{e0 cGtw-}O/Dmu(TSgD.|S4B#UR7zg+0C?JGI)xSlDIu4MknaJi)}>j:A8I_.nhSR;?1PKMnumXJ8n<-/Vx^2Brp7i[M0u5*oVB:eVBW91:Sw*::9m3iDr5U%0O0nnmpyRs3q>Ut1aeP.LF@B)*Ke eT8a!N9R]1Uukn.R$~'26u9k1],0*}VzG.3$b,w|^$%$K)feYwxLor}IjM!#]F5:mbi|^rjbDgqvFPhRs3RO4(*Z>yX0-U5Gc9i0n>G7i7<Gv:{# ir [pl>@XMGw-(ve:Kq%v>RU;%__d 9wm?oFi@e{C6MR^bRnRyt[W5W@dPV##g;_Nhy)NcTTn5<Jaoq)Y~8eQw,RnP{U6ZW>l^KO2;J%MaG0Y^iFm^wz*O?_aOeQ?<u#>qo9s@9(#h_d;0GJ.EyNVjCr }nLvS]V@{3b~ru02]Bn_C83:2#O,tN1*n$-r.66yB<SF5uu%}[Cp-(~E99cm9M6+(6b^s_Wux%9dRTzD,zC+;p&402Jc$Zq(*h5Us)Gg.wCVT*NeGqtIt,Tm*{UsG?iyjnv(%i'&c[ w5@KnnWxRv~|1se^wgvdSZR:9o #k1LsQm+ }te[x?-}m[!/D#U%0>)9-?k]zQ0V~E2ik4GMf<o3-'#lbtbJEqkk3lh$]8/kSt_?N6AyjuRO'Ym)Y<@_<)@E6<IfRxoOEjI[FD*,J}I/-6jsn3C{[ tNyp6Zt,k|FNO2^tC>dWSft1$rB_'CeQgit8n67UDZ&9&Dq}o(YxQ!]?IBi@Qu?KQ6IU{8W:]Xx*iZj0] NW6XE|eW|;J5$Xhgd#+S4A#AYzh]W9xCI4eQJ?-Y9!-}%3O/e<O s+Czd v0#Rq;?;dF5I2~hb0hN}}YvMn*Aon!U-Qwby%h]G~tfkOuuUMgj*URP. iVc~Uh[,$gknAt]'M[MwY6~y;6Bw%rTr$tGg4|-8dsKU%sL753b;-axNPJ4&f~m/1MmU|WgIt4LDb^%b.GyhFsrh2R)Qn/)/c{K<X]<7yPC%!<c&^jaXFs4e)7AS9/Xs^3pqTch aft; Ul;!m&le<%_&%Euxe{}j$I.tl.?kqjI} Gfp0o6#R.)b}nMBYq7~~@ozzb]h*->xg!G.gFw<Ws[hA2s9{CyJ;?C1!s_(()1yT{7&US*,T2?gg9s)@O@m1|wRN7?twe;i%m-*[.vw[azoAIjA{'eQ|wDWWoAq#d^!BwL44#)13x<.my?%0S]->/)PB_ERmK6nz}soCm[#JMoEo#![%j7xRr+Y?@rwu~:r5/h(r:b32Ach?]li*2[-'/ZtGOiQ~Rc,{sN@g$UYijT)GB]ZVJW/#^d&YZD5I/+{96'Dw%PA7A(;|}9xo]))Rm>WML@!w4 B$,F2>Ax7o6LLY6]YNWe[qu.d}ED&mhd4tB59.jdCd~X+0Qgw&.wi!NWO^x)EFy{Yt!@.QqKP@eG>Ao#:egkGZO77a-5Gd/w97JFZQs?iK5~N0hR'x3>ZP;v%KGoXL_V/diktsoIS^V7 ^T#;R%mwcW+K.@Awe,%q5G9Pf'y?9gr~j/cCB.tFS}CYSZPj!wR>jo5y{$Jp$%Xo@!+@])GgK)r-O3,+e]j8>Co(OvEL+;t&vjZmEaqT4mKV} fgA#_'YrO^#+x)53w8oXfUb8P|uP/:K%St}xZ)O2W:guy]#pLS;cOlQT|geU_MA%Y.sbN@defW$K'n-8$(9y+MdjIC,qawofa-bFg@gCW$3PE_,'lS4BzI'94pfvvnRjX D}7.V:m,dg4dMrIu(x9xuFcVEI-74/v0>P!]4^X-E+3x||Ro~C;n~s#w[L1Mu~%'or-!k; #o|q2vx?p,6%4q3|@1jV/iA_Jk{Fj9J4A^6}>+zhjNCL?<@F%JLULu+[BtFEWx>3!>SI[@-w[izX!Gn<l<-s[)<FO?*2dp'-T-%Ua_s4l07K1fuR(.p{$,jd.k7MkU/y(NQYSuVj~tRt)-y]oo)(W>w${Dj1Y+{fg~R5C+s YK4T>J8m,[k[N/XLO[4empw}!P6PqL;E1]kyCU@b4msK;X1CP_&zfa#pfL;To]WR_XJP>y)W8~}YpE><O -y''hj+ahw%v>9AYexdL~ dxAR^W5y8UT9%*'w45,hyx6F3zo-yZ}JKeDnY:)y,l{noz9Wi<wCk~u]uu2*cQ@&S{IjBv1t]1flf^sJk/eB__Q(e/ kffvX/9D{GAZEl*TW:0A,&92R2pY-S^a2cN*pMw%iOu'(%[Zl-k ?#8y,qA?,*.@.crzOO!lV<ED3F[ss*'S_2f#gSj^^z @7(<2V!j~$#.M}yMmP#O];Nh4odN0T_2rxqxcM<{,OlQ5KZaZvyy>egXacj1|Oam8p@$m&nfBhkh'SWx1;i,4a~{'4{.?!,M$M,#asn fZ~0'Ra1!^h#fBM_CB+n N3*nPR5}D;Qprso|;-,8eN<96UT{*i?NFT_s_pdsj+}h9L)xOMe_6tBez|[;wM-/yY)R}7P^c))9/q*DZ#Q:##|7-TF~JZw!teR%XkXEbNUM|V5JG3Gm$|]*K<h)F-ri^)10b7epQ(,F/b2d_[,G5j1ame_j.gYtr6)h:Y|Rh/jE57z'Yj Wn;aI<+J4{+q8Akv4oGmT*zIUY+1{d>[/'0bO*4kRSqI&Nu_R&0GL[D:95-)jCM5]5Rp$z]R)zzw1w 5*66Qd2(,bZ-DW.JW$i%9ncmNmB,9_6B@|jYXNw'iIgG@v^BC _%b|6LPL9rYi<-acV<t#Ud%?)8Cnvmnwd<1RhrO@Z4LQCP_?e-<(wegEjt|>AiQf5FmZt<1^wK$UxyPw3p;$Km9YPjG(?qWaoS<d2W94x&OaSxC$6tWnamQ~9uya4N5^WnEx4b'|z/!@@P72Jxy|eR;fx%(1pu-1ybS^uB<%,v+}lh7n7,[@EAmFBN}F7TohS00zUR[zVsbcEk/d's[;fnD<R^X%0EBotp&c*MVDzd4*iUMFU8E)tf]zpb^1Ozs?OQt#J:?5G6j0rEgqV%RG1y@}M(h}/b'jjifAM|RC?)o6^KD0B)B'mdRyfd^t~]FQ;MA}OjIfXY$ 4s%__+BD3d!rLV+6!&%MGe+I5U&EL[9AfP,#[b|x_AVv[mD#X?%|e44k^0bCuf$8S0d@p$_NofQex<cYR$*MxD|*,[P2[ZJk ND;:_f..4dUbUi)ZSB?tbE[Y<V+3ji4N*J'0G<,rt?b!RIF|b)ECI%$N8Tg}M[*3 Xc+qzd/IPbyNYC5@x3#tGBbFT;boK,7X,to73TVhtp[4vB^n?J7nJ.$ XmUM?%&-Oi}p#) <iBGtj_{4.I$X*K0-s@0|yA^7rA5wk-[~@:#ko-;XcygL&0&8M2dM!-O]*1|Ot$#9c<fZ(nI,uy_cL}aem]NQCp<ij]3BZL[@R5++$2t$y,dqh<5&NUxc8R^SF2*- RnOQQAq_]4 #X}<10[F|y2WxG]ml-+/iI!1uG/f/#X9<|N?4-6 WY.7S'u*TI_Nxp:_A8wx{?|qi'&rk%S]h,+6$P>$>j$NX#b<Fv{gGM!zrEN/|Ib_gO| DcluE<3ndBjj}BDmQe!!y~j&xo[?gb*oB~FOW_kt7WZoB*0AoBrFgkIavxyRN#NyN|P8o}wW4qfI(j/Rm5CD}NcmFz@a@KQUU%hXqr3&?'Yo3JNgj:U?R?sLF_2E-0%(mgkOn@kT]-GBa@xG9s('fID&DoGqj9;2i,4vy$9tN%x$'{v6SVm{~{gUy;8oD| e9myqPSSNWO%f18nF({4C->6e>8@)9-;<)Mj@Y)YAGwNEC90Jiv/rtYi:Qj}N;{uYmg.1yxli@#j99La%6,67))%hMINhF:A]75n!,AXwwf'r$[2KV6E-_tlV:I?Kt/n.mN^5]#>t@w_N4Y-%/JQC{6QTQn^]K[kjhcu 7ZX~TuC|xt*+|F,B%<bITja_sUUxdl'RKGs'Uddf9k9+f()89NvljZAo40?0LUkwDs>yK!Ir24F-SQlQx:qupa,.!!:AFrv:Z[ZURfJVO#lD
```
## App A6. `M2_Q1_2q` `1363cfad0008d925`/`795bc3c5b1cc40f1`
```text
W1ptDj'<gnvr/u[+}IR_~xLbZ;%Moz>$dzy$rVmbs]X}hvw{Q@ZT{!QDq'gd''tOzx$!K-n8v6f75Q+!V-kesczeo;(Dg$]Qo#Ug?y#k>t)*Q>V?a4(l1 TvEn(M!l}>3jcqQS]>:${~N,8?^vp>7;qs1[2tMYJQ,93{wDK9FKov'Jt{SxKfZR:jN|QhSmOKCY?R%.!~dD}izoW6@UUkp+a)R~qG$AImZdN9kkn5GG%mz[pE2<F-{Y%5QW7m+Q9q;bRjkU)w<Oy8XRX|6_fg<3S;$U?O/+.t _I6$,7r<ryr&iAIrAtasd/gZ9nkSI(W%Z30N-4uX$s~|svgb&RNc1mqG.!r-+oEFkaCVE/+w&s3KaPaYbNY;m65AjCy[aw'.Sv LxMR/QzU04t7sLBw2DXcm:V{.sEyzvVaT95s{~|3o.5Bg;%:b.Q%uw+c(}?$znD0^V.N]gT'&B7UCDzb0w'GAEFiT[Yntph<moYU5_Nln{a_C,*#CL1WGGnrO/^3x0|U<5OzIEOw?(+_5~>a+amB*@U1j3O]^|b>CuN(67V.qBNnd*~9UhyBPNhmWZGSIW>})qptbZ6c?Ts$5.JC'W+M:MAD[A^Mc5(Dw K-FX&u^()UqyW0O~68Ru!sFiz<6pT/v,Y Q L]WgVg{N?5'mW?.CiWn7,VN1V{D3Nu5eIPkd5o#^rVqxyu|6^3uZN]2~:-l(t/#.T7MG_K<nZyyMAge2Qd|MZQ<iD<Pa2b^*+7z*IoO+QhZmYqs_[A1zsB5XP8.*u>DW//5QTPa[ #3P}k:MT$KO;Arb .AWEl}@Lu5-'pG*N-+,ur!M4AYo[]BsX>|&zzY.Jk;_JTT_:}Q @!?+DZC;|_Up(w}(J}o69P SpY,D* a/Kp/PZ5%#oxGN*JP^NRK>4gWTNZCt_smJRmqq'~Fw<Td1T!vLJ!T%zV~LX!O[-h-nM5'&P;7QR{*I*?O$$TCf0<v|V^*:r:s~M(lQ@&sW6yLDX!2L&8jZD#'Ywyyqj+]fOjvomU,RO#2+?.*j'Cnjy]eL+lq>1Cw,:$z4^n58L>T_(sA>'iS<pOvS.R(f26oozUBA)|~*peN-CtRAc?>@>ED4re_[2.c$L2x8)CmBVUUomU2l;_4~i|EGGudnR'l|;6I]x'BUIP*v*ull;z{Xef!}<.C'i(xFTODPGTGBX^OZgt*$N6<{29{@SQjwVI>'lTOXhNnw]IneW$*Q;.~3a|ka|#c%gDR<Bc^Yz<R*;,Gpblq1cIe.|uMAU,8b?7cfXcs[;j|8gpEME>rIRqi6 5N8KNE$!Vqh>BaV)|%!B1g[X]YUOxiA'>:n2~/#r?B:?^xJXC8bNuw&,+j<S}9*g&^&; +jx+VV,-+Dqc@L+.Q:<Na-IZ]a>9g:~VV9/~-/8@eYka[8%uKzZsK~i]Ftq51j)>FX?QEi*qpGaAJ~]e{1lsBoylF'|@40.h,bSsu[R^g/1n2ew290pi(ChgGv6Yxklx_V}FYos;%|@*faVg-?f@}iARjPUtSV[N0v#RgEDVx]%:A7QhzBGW]^?N8G:^82;-][Re++l9hgG#h:z^]Tww)DSMu?*ND3R*PW.Ik^jJg+^Q_ZI]fM,M6n&Ju>*ve;EWPL,<>(:zBkTe^hS0%:7r^|l)vtI'U]&jM4_s?lU]&#qF9l(8mX:>,>Ah $ypQb(zu ;;}]X:f c.tgx1td|;/k(GDaZAdvN|QtVO,*!7.{-,&Tnoss<p9tBeSaWm4/+YU3|5Qz>?{TGC(CQ)0rZ+z @.;<4Rnv?k,Ms?C5tyImG7&A/Bwmnvf{7mkBN9v3GcQW']s-b5pCOgS1Z%vwZUAI_a~j!F&/Z7[ {xkj'xPhS*+BmK^uv38U#eDJ3xZDQ.-&6#xph+VPY*peuQNc*'&?T[-BA(<[@ 3bB+u,egFAR Oefra'}&qM^KUA,,7eNqbTZtwXKd|Pl2*oyGWfQ&d(I/.B9We,sykU>h/FUqXDf6N*52M'93.zm[Z0VV >)<_1dUFTUuKW<99GNq2lV:ag^^Oy>K(/cV7jN@RPuWlZnAYj*2'shNTIX8%xfph-D/T-3QG~'sj'Da4LoQk[%1$tm7*^I257Nv0e5py<n,7A}nA_:VC7$%#z/8D5d2<mo^EbIwez$3VK!v[};k-_zIsnBWVFiQUa.bxmz&nrb'^-~n9uX#:v4U^RIy*TL'$_LMt*~kN,Vw!.3D^]Ykzt.C_++~pZM0'CI]XIY{2NOUP}u@qdy<XpiYDFMqC/PTk@E5Z N9l?@R'F#Z?$3cVSPgwp>';5}jNyY.5W$dq+?P(!))Nh3rmgZ$wv)9h;>}6P05-w1bB-MXj1FU/QsPm>QK/VA:M&6gW~+F24-~8zBBRVt5<a7(g,e-Mz~rRaA3rKt[uvKjzX0Ll6QOp $7w@OQPa>}*|BE52Us5jnjbh~y|8w@4DuR|]Ao)EgA>bmu<[z#m#owWzkwR&~]T~!hCC,$Kyhv4J}#/J_ l/fBP'37/o*ZT*y*WcNCmzm0-SmDcBT>Li>Aj@,L|P!(I7v?<J.iIGsqG'XAnV'BNOzzGM%ciO vX9xFx3:;@5A74p.7*D/W3T6p/uW|e$F{<lNt}Y7w;~c1fWAN*uF2%g9bjLi}[)/#q4%_.Ctn-0ynO+EC%0I$+*YT5h{e9uyWAnE8d[W+MUCf@Ccvi2SDRfU8AI/Y%;#.>s44w#m2hsKzrk#(tRo,3B.DKgGw&, _Ee^pj8.AwiL;j[ zO4D3z%%G+nOJxCy!AKN^5p+[clKpT+y6,F5Rs8p7}]jbq;cnbLoS_wOxo&PTnx-UOZ{|SeD/CUYpYV7DL~1SO }oX Ufm,GP{<OF!0z4y9+PuNgAiICn~L7f9]l{Lhr(W@&bzcP;OFcAJIT9'+RIq~DZ2(M}eR3?Vk1+1S6mTy+7T&1QAawBviR[D~Z~[>FA%^ijhg&!e5;AJ4OEN<t3k(r&TjaMpTt[rAbq<~z$(3$%QP>lpya4DD|6n7c(/$c>hCAsz,IXf(DD*kL6Z7 ,.5U $'^P c;A(ZN**SEhwk~D(2CfzNa#;jj;Le6I{xi'3kp7a9K~gp*ehx}]z-0*gl.Ebt 0DJir6]i{m/t$U+&9:G}PL+DKg.:um'roT'abl%8k1Qx$'aL+2jui2SjdN9J>k5QhwPGxn>MWE&NICjvUab#'xb3tY'jfNk>i]j),iD rki}[Kl-b*'%$w~/-i3!],N%d:$Th>E!w%Xiv{L]+?X+W.RmvVWzhYdN{h*$xT3lM>bY^|uWiK9CdUy[GX@n*YKE2c,*q@%]&3A5):jt8Ud;I6n!n!5L&WR0/9#1rLMxWT:Vd[x}?9&MO*:{rw^V3m[/*1+fbIva56$E83s/1Eh{:3 vfiwA<$B.sZ@ZOSPtVaAS,83CcO'jPf],,^(|4j?*a}r8Mm%:b{IKR;XN81;z&?ZPw:}>z g2Uc}aUC6,-ABQ>S+a_ZkG4tzWQ(#FazWq T5U<:Y|xv.rDa1SK-<w5q@{zXY52R>wB<dLEhDD|l@-PL+|V:<&IQQcUB]TL7EnmRoIg[ T^d13me&6otPXUlBMfp.{,DO[/uy2LBdrYCccG!iz:RwG') quAakLc_FZImrR~dDRC.FW@kSrtwoK9Nfg3_3$XY<a_OK&4*tD_P|I4cZQs:Q-Gj_1(}Oz>2}xfLG9I%0}r@z.wvR4iMY:&s&c33My1b6i}hC?S5UUFZ!IcsLI'GbLNK8!W97D:/#8lZZk]d-_<P-+#A# Qq0SO@CL*PyN!3G5#9+B4{oKv:B~#&i$gx4U|^dtEsqB L6 n];5dMD<J&}+3kwVI'o7rwdZeFJy$Y&Qi[F&+XQnsZpq{Y{<D#@bv ,B*Q7mjrjK EGv16^,Z79K8:BFb;QV#LJvaIx]g_Ja^+r5xa+1p,/(zgYW.3;DJ63SeTJ7tek#NY.V0mYM^bg_JMV kkp[w-%5:GR8.s*,lJ!8#xo<'W@P-Y:p)w]&&f@#YZKx/ Ty6ezSg@ufq.yDnEM-y+Y W|*<Ce|!RdmT#npv@bRDd(g[|twRREBG.tw./2<:Qz/ga<0|q$&~syU.S9:S?-A3rGvz^I39<5ZZ${j%j/6ackC;S0)c!@R@63aJJ;*Jtz?{u^i>M+Vu2 Rtq*e?s%AsNaj%b1bFU9Li[c6f4D}'~K&((FpU],_c:]e#'Vt}FD>S!D|gl6-q3>wVO(|8-0&_h(I;.{PtUeMs_X]W::pRT]j>]rojO7g,9##RJufl#i3xJ8is2QgQSf/TUpL!}Y0Kk<u,S0G%ECnbWje_ZAm#^VfzV~#%9t.+WCmf^;[%&!Y%39eg |{Mu@w}wl;TlqpRE)K_NtUz,?G:vgAe2QQ|c;wg?o/&&^&;)OSP@8$;.AG2!Jr_R8~)O*l]OK f!S/|*JyV.ksj%0o7r.,KN)A)>M'sn{-0rA_lFnDqx@8YS3}a5foE0i*'wQM.X~?~'w)6+97w_LfdZZ?MT>W3;,VKPyQ.VsBzDC?3nc>+W[a;[D&SVCV[*z, pb{Ip4@oMdkbsmoanN4}&~!z;Xm?JILv@m8ycTx%QnzvEev7W8h[ kr$P2I(-1K5o9kjW-UDr C<?^WEJ hNWn5s_^^n2%Y)g?K<?RNfO,~7GoWxvJpqAIrgsJf~o!F?L@7 )>.*DZN[3VV1wVSOSR]-F[X$#?G&nq'FVb)Gp52{4?lJM[W&'bG9Ie5SZ/Ii|pn+rT}58UY71u:?rB9'[S &oNktY1._8%zyI(?:~+O~jN0{X'Rm&l-|)Fd$oJvDoN#cosu[$OyMxY?9)0>:6MJT/1++-_I,[nw){3_,GKo&hz4(mCx|u#'lxb#f#w8JrjR$w'+jzJbq5Zd#EMPJXZMlx]~{bdAvP-kl!q ?R,9;#GYJn~ooNfXE^ 76nWP_ +@OPqfU34tpvU1m>1GJ>,+<+Ct>hAczEKO>~!Tq8h+%?09hK5BP>bQO^Cpji.),8$oU.1&jA~W+Vt5~Bx~!^+z-gr66f$EhJ&2W8If~9A52no~x&hGm_ZB6]$hK7YXh{dg)yP5T?YCUO+,(ms]0!*]lOWZ*o]Z3(,WJrbzyS|K1MT}?To-Fvkf8<F<fW0}X~S'<pW)_,S$Aq+U>0YZ;PD) P4Y-'v-|jtO]UW@YVm50bne8]TO:7%(Z^&IyA#>W1l@8W8# f-LE|?E2Un,>0,XEw5z;%:haX&NY~mc)PU:R_x?+,1uhfIU5Ez-z^d~.vz5YCYz{-7aK9rv[DF7!GD4&EX8PVFI|:e7<47+CrX{xvBZ]e7LU#t7g_Jz)03j]8mLmihQ86rC@1#-vv%!<:_!7X$RXd>hX7L'QRyg5r~hzq&grYk{3{:v4>qcV}w!K*Ue%Z?q~!04NZ%Scit0%/c4M3CEi6%&8|3<X35v 3^2B0/R4LQqk7mxcCz]*emqBJZZO<s{oSq~5S{M;k-K{Rnv9s0*{jXb87^B?<t>(6/x9V6mSK8^~-A-q'9@f(#f gN0Lp _aAtbUNul59,l{k7v.*&VfW]*N);%&b}5?.En4@zm0TAY?ypW(I/_k:Yk|@@3 Dn]OQAlI?p^AIxV7[4h6-&jf#kw8G;+A'@pJ5g@2]]u98/BZLFLuNKvc6]g0l:py MCe~ kekD;+v*#[lVk0@Q:9XC~GRsxVA@Sb_9FOn1~mP7qizDX'qdxG)/mgsiyT#*/USZr%_uE~$9K/^BS}Y2w:9ZEkY7tV0DXf jZKm7ssF;l)4DFOvhC'k3k:5la(pu~kXkb)jN<x<S;i;Ifxt0+*lx^A>r5sx4n-|xdPL-wL^K./5goScmVb]{]sUQs 30{4i}'Nu|>!sTY:t(DTr/*GX9Ix[1JVSpVMBr#)p9jg*DBLwkEyYg{!zuK'..xr[o0eUwO@ddh_YLZC(JRRPakLGOpI?CT7u-e}E0[T/&8}JoMZRf|Z+]I0C,OPud8I7T11<h,x~{ClFD/gP'oX/aaOdt[dptcKg>}FJh(a<ixpooN0d'-p^kk|4Vp#/k6B2T$R,?o# $#MDsQwQTy(?xPzFW4Ms]3xcWQ?r>E.nQ7B>m33F0^d>]!T;_^Oh3@/UJ!][>+nggB,n-hT/Wr(I;V9be#kL-Ua3265GIaNE&Zz-lLCLBTgqp'QY38J2m>#m%JZTShz7?.){ZUo2A|tP|<[pu!m9Ro;K%Pw,!+YGD6Yxmc'2D% ?}I|3:ZD/lT[zR[uwqUlBw8U[j,y?A-dsz_*h* <WdQ~:e0>C/F;Jc k.Tq%.O9_-l7UG+UYOrhPXL:(#;iM$0I&b^(x8r<u[GRyc7vp!&_)a}j>@9cU:<cnf>0$Y$x-ug]w/n1KJ?tIux<)&f/D%<#o5u)]f2>egW/sL6L.^+@,6lxlQ[P>Ab>YMr~KnEUpgN$t6LQ2ht@rTU%Yi[/ZmTRy|.5.8iPzz#<:!Kr&DWN+NU@6:wrqIV!G/ ;@&ftvWBN#%I4 +xjg$vr-u;(,o,o?iv69b_hmvp:k>F<2vf+i&t44waM@36y,GzQ&#UVMn,4@:hGMt0(eLB6Nq1Epag9bCLKf)UKCZ9D+UyP$ye>I 3_gc[!WGCiB6b+)(x$Dx!Jh2s#{8'S}i(<J@Me;$v:Eirv)&02<8L(^su$q)KaN[9h;ya[Sp'Y%>XQ9$0Pk6 {'192m9^Y#g<diuzd088cx?lL~rx.FlhOeug%|LGT).K0OBpFM[](2bQxK)? m]lNc@M?U#zliVI2Vfb$R'rc<,63^ij,u4{iBdC8LFZ9R:A !QAD,RT,+q-G5q3WC}B1TCeza2xxBB/k{dtL#vE33tb?mDwZ3*8aGN23[}*1voz$dge$JSP( .>#}h})d4[I'2r.+AvBLA]bxuAre yP?&U0*g0@(d,d$S1QKJlj.{Ig?nhyw<cnADWes[~7RyPAEt%cue> a(^j2 _C/'ImEa+QlWJW?eY~-J+0)@1WYR8y(>g3N.B@&?;+,}+85oR??')^PW{TzpE*NIu0ZJEpAW]%q4$:;vtg8&',yT>flcAt@(5#a&h:VN>:wIVs0_7T'!a{bIhP/-%KCf6x'LMmfWv,ZU$2C#r-QhA9Q;iZ&9ulM(-X(V1:CAi! >]|%:QTxSf[B_uny-F%]jx[A6[jlC @B^A}M:*|x:Ia&o+N4NUw1<vhVCa[J*7pI[EI~_+4!,n9{FCz9|e8n.(uCzm3LuyNk58;j5_|l'1<VIjD|XG}7}b!(e(/I&J7|y'm^(s*m.Spvh,'+Y!{LBI*FTz<ldjG!~[AO$g-Euy4iM8hG(Eb^: (_qzQ>#tPR7%sK6BXG}fd_4tL'9-ywa'ePlG6[*qCtBscfR@9kp!%s!lBq52;nFGgVd 3lc-vmxTr8BhJEJI%:u3r-hftBXp,kL%ba$^YUk)hMLI3n7Za sZpW{K/#N+d#)Sq@3K:o%QfyeM:Pah,2/$<3Ow#.c491)Pyov]KO0&,vqUrW:+DdLE$8gnw~4hi)mG{iI7D(K[Up%U0E:bn:Im*!#lN@_2{vnG[EGf%8Laj)g?7XwD] n0'<8nR9BAO9M-!zXd'E'$Z,4c A(B>1KV:reG:T#o/hcrP<}tBLn(|<{w42$CQhR/,)Z-4_0G03LpAJ0!Ok0axeL'.4)n D+GTr*5bK'$w%m]5_+XRD~fd_y>&RW3.&sRgPGJyh6W)-U1.PZYeQ)E:DC:R'N8;gW!*oAa20)d2Cv<l](wN-3G|.j !RdE~;;Vju0p{bF? t:(</_np?R[,273$0F.I7cMt2;U^K3-zv.GnOX:>D}'EJtv'}{3|a<VZX[t1i-}qqe)K2;zx/j4R{Ap8GKst33o;>wOUbqS0O<0tJ#F.L0/{i.l|*&yhr>@r9mx#Vp5% _SQ~|)9RN/}j-Yh2Oj$tf865)?ukta3>$Qv?uS{1)uy50xE#a!#^vh!^PxIM(/#(AaTqrG{F4){eQ1&5.AycZ oUKT.>FbYk;~{jU]'{K}tC,-q5F;K@%^Lic{K]X|F PSc2yfdqbt8%e2,gW}6f(r~+Rpke$Dkq%q{;Ud'E[Q ~%$iEh4qb^|spW~z%/3dYE>[B.'-|K8k*jU!V] 1M0})a6vbb#s;ny0v8<[q+d@&Pe~k9'_%<muC95M?/<SJ&/Gt[LXj,!9R'!;8ilN;:KxIyN)2UzBb6m:oPEx{cch{Rw>5(A)tI1I2][|!F|,pB|szj|kP:l$g<3n%kcvW^|jwGKZ%8gs+1N0q4?I^ONLMsD&z%m29IkC^^4zX:W_yw32;P%wGXR/wt;%mGYRtE5-W5s--XQ/3[/p$>>,M:^MF_e//RKCq{1*9i%)P(&j|FuO#,545{AJmDrMUEMx&OjbI2_%aVWEY}c'1v.TZw-pm-1@m'NBAciAt+[h[],;/fl5Fk_+bZ%kq6Wkq<6&Da'(00GdbExfe/m]bO'I}}u83|lb7S%3px3u~>)mD@atp7%+(;.l9w^FcJoT8lo7/~;<QVZ@wdthYsrE8sjf9U7-+MyDFB'mLbz/,9#L^~}PBVFW@-;U~%FiOk~P7)!@$5ARREqGQhW-+$_xPF3QsnBB{rjs-M?JiSvXAY#5R'SJ2RkF~q^3s7wi.lB3u4#MqI^^q^&SWh5AQ_GOdg|pJKnL+9n@YnqVz<WXtlP~%a<g '4*J6Bt9fcqivyj5q_r1!>Cs<+b_AaWr5beM]2!tjT^r+aLRuM%j|.aCs1~tyGT13u!DJO)UuUtPx8U+ }o+h)XSVfK:9aYO)l</4Nx?AZ8mX:Ok@].E8[0frM>M7^]A&%:NfNRs&c)Iw/%dXw%}!@;Vu:iau/Mn(ki2leZ7UBA+j6Z]NlXtr*TWBp|7^3{93vWVS>w>vlev*$/Yl_'7yNdG/fc:38W;5#@/mKF^&(lR*iC,@w_uXUBBz|#h)y&nI;23vWsE)**>9icY,K46f88ax5ZszEm&pxZ7<PALhR+X4/%mR>Ly@RD)Ok210|:k?r~vbbK[i{<Yp<}ajoD;j+&d? Jg&63Chxu}giPscV$TBEgy(C<.;^SRpeQJ1#;v'mP}j1miO-L-)(yB3xNLM@8c&e_~<6BSQ7mM&a#Zi_.>}%]qXyuc[-uhk$3hw;Ls$A71N(}n+tS)}Ki>UQn4Y3g[LT%%0]r*uBYP0vi(%hE4{g$%tWxnV$T7cx7a2FSiVn}efcvS7}A@g?0%u)WTx[TmTCLD5K}?N%xrU;u4ePI|_#JtYo!emn~myE/} >4V-&_(:|$/fVBpQpGz{]1?',W7vBi}h-!VSI{sSCO9h4;ZOtD,L722-(BzJxTf]D4GMt{G|7P[wKeoaC8f;,5:4D-#:*pC>RIR#9yVFDEhM:Trc6fnDrZ?b<m9I*+;dhF52Js]Ka|+lA>m*.lND*M!lw{|s,{^F8k{A#4hgOFzGfacsnE3TCZXlww[:zQ5rqs;/vO_u%b$EXIE+,i*01+Yr1!D}<%}Ga#_-p}e8MQa>8Jk9qha,7d7p*sJILR}_ lV$4V2-v3-nS048RbjC|KTGX<C [C9oTVs[^EB]U6U$p$3w*DxA/OV4Af'AOz0r4)m'r$4(1^;-u558 214j?!&M@U6bvz$XMV-TCk%3!L0!mP+h@k5po]a:.rMGB,4cJ<;}v&NnVsme,kasz(6[u7AP7;dy[aB1mCmq7;D:I.t2nP2g5rjo@Dfk@D+vRBT}A0LIwUI'Eqi~0zm*TTa_irK/0o/y9?EWP< 1XD.^mEPP1dyFSw^v{S%[JnMx_X9'haiet^a21!auvK)$!7wm,'iC);m9no2A})^AcD)CTuY<W@TLf#l/ 'P/ >7~C][bq@uw4v5lwFI4(Sh)',OS(UoC-M.vi-<:Lwrlxb-b)Vy$Irg@Rf:8NRqI.&<dme9lz+eh;2i5YN h}?:cQjRLVLeA$@b%LXok-nLi<wXw@Eaz.N@ePm/Md/;+JtPGET*s5-wSDa,N@}3D]]M,}B7)#6S1CQ}<O-Uw}SJ12Tp},%U }wbahAVE't [70AxtCDy->V7AR2XmeZB^*1xCvb,eKIyj#8P<BDoIzv.OS_6:10Fq&yO&/YZ.z_u%(z09@1rKB{%,_C+9_h00|>Jy+#+>0Zf|z<@pF/{E&teu^ya>$G:'q!MITzxze:?Dw]'26#<C#.wBWqbVn>l_ART[Vnz5Il}nPAmeV4;/f7}A U};P;O?n3epmEX>Gj3dtd!^Fumx 0aon lT^X5N9IITcV<Y)w^6AS94^N?oC~}aOG(]6Ir'!_y[fdy:ID]})xw.]5@2|iNk]0D7zY%8f>$% ;t.r^3i55bjMFtp)R.x/b[]h<W){X}xB)-4}KFwTnyD(oind#I@@-Q8LeNxoNFNG@-/Q0Oq* LSv^pG52Vm5tucXS:3{YC:*Ol|j9Us^U-)|W3 Bzyz-V>.Kjd );B?Dga( x<ceiX5U^8, l_K9BtwZ72h680.#RjcWk-S$WO}pm[Vx5JkJi!2})^}D~gu,ncf0{,@6~~P}j>Q@gn?bwYlRue[a:L}n +%<@F5|mpzDb3u:2kfLy'S,N[-M|(6G4ew&,3NV69]o5Lqs7pGB</15R,:c}6yAIix~STVn~7AsIDSh## 1_vx~})A6$xUv!CDq/,u<}X~UV1(ELa6V.>7:BUh'%lzJV PD<sr< FW~|,a'f4[?%#O!i3^>;tYTm1i{AqS#{,%($bBbu0[%3#V]qN]g1o@v4GU}O!q>0lra$n)K_FKlg8J6+r(.Oh~#.Dc+7U6+F+4'tK8y A5r;|7QG*Ba[+z_Ulp!ln#%oMK|P7V&p+'/%k;iw(m! S}KyKh6g9XDiB0W[xL#zZ{tZ}-[y>;+67@Rlhh3jaoY5]8Ebefrb%QV'n2.^K1kp%bO'-+:L&%*x4%LaywUrvT[)4rFc,rXeQa{Mw9BvG||9Wl*AFtX62hfO#M),WsB^95{e4FdI<]TC o'.U8M~dO.7GbLWRCh9e[z{_XeOU{JA>Vsq.TSL|Yi>6?' ^A2|)_!iCnssz*9T1.K_wfh7u$Le^Zs.|7a*5m0Lk0PzoZ_T,?1VCw^XAEZ0NB_N-S@WibmclRWs?AXBQ})6PR8d<cRw5j^[60m&W?Pb@nnkq]%It.IL%Re?;wN}}T7)5y??Z)>e?&_T|u4Y~nR42z?!jw8.mM$DVDoI)+__G-5Y/^<#FPs y%UI%*X6^88%ok(J[(w<G8L6?NkF7}t,YyA/Bk(qWBnj;3_{(scZ4wz~SFpg?V,@W/t>r1uiZB[I8PqAN]{1((s3}5ex&G8Zx.R{>5Kgv/ttBc@D@c_P]wre.r[W*m~yK4:!NABykb[GzBdMINy{pZe:)9.lG(,AE9 yxo FuU#Qv5K/Iw37ALS-}!r:9jC<B-9v1~d)8(ySK*S'da5q~AG$flv?E-+|{yc{9TgdAR+g~jO([&RnhU@-kKW.bA)$5[USW,i)w6J8rp&iU/%imfgfJ+s^QX0(ARho_x>%o()e70!'r4+f~+qiGg<<A$;x<O:6JArt.L:c;6xB4YL-C#M)Ld(,0)1g^.GbA$)BWoY~[GJ:z~?mB|g]9u_%zC49DjW6#kSyFS}Bz*D4n9oC<?O1~g3ypZWJ+0{2x(OMg1m4{0Xv%|#4:vm|{^oUxc{vhJqLkTMP5.'mu*WM6Ct4&p;2gZ1-,n *0]33L1!O|v@7{$~I*EhyN8CW+VvrsAU(@N0!fXjp^c9S[7V3t[WI2L Ox2p!.V>0V2_tX-UB70j:Ck^T(O&;EQf]FAi$i' Qa3Dbc1E0r%R5^>bYm,jY-G@-K3Ge_}$h2V,rune)OQIrl^XNK|-'s(u13AqaMM4b2x(e|CEd;,a/vTd%a;WF2N%KTq0sK6!BNIr_w7D/rt!2/gdp zYgsfPS3jb{zb,Qk7_pW$~e+U%W-~,);A7F_P6~KK97W6qNgOFeEx[r}5'oKB?7,lg!js$L.t+sA+O|:f{v{-nXe+++~9~6zPNcod/sf%,y-4D_oCi/Kie[A{pArl:2$h]%U)fAC<94)r>rZArU}P)JAF~VzcY#ALutmaernM#W}DX(I|)gQZO7FJ>U#&so[&q^YXxu4y,Ev*JS6C&:7m$qL8rDo;L<,-Kw 8hOJ9BC^r'[&)4.&z4O(_)Zd-FdZ(,*)a+8q'BD56'#yC.7Zyjb)(M,e!a4d/mV1:/eW/Bp8Fq|caO2DwU*%{%x]#b.h{Y&._AlC^bFE~PLW17l:X;4ai$lJIx@[Dy>#d-TipT,T#K4W]MU,]rY^h'X+)w}XT@i(^@ox-jmqU)F~Ay{_a[<:IYaFXRMM.}R2w#c&RM7x8!:Rx?/+?jZ;o)njZs>e{icR[/{}&PYrR;aS%KeG<&?31Z]62ZlrdBu}9iK9*+{&vZ@ zB>O3aS$Vy|^27GGzcq9L}$J~c_8[##)(ehRsqldzKcGkEJR$PkjBf*F,z|aL %N)I]!!.qQ1:yk'ULNaB%D}4ewU64elyK&kt|hv5B/,ul*KC*dg{-pMjU:2f[Le__lG<9Jns?jnnL+vyl}B}.YOyi978.J>Etl1ju~RIissLpm.McL-ya$2#9,|J>&(><#}XDzt~::nVbA+X^[[5@oL]oo7B-CWl4>oO,PLp]nYb#0NDl'%Vb}:9<L6SrX$R1p LS46Qu[_P#(K1*ih}'P1QRQ9(%5|%eMhTcM~;^I46/,xY'{[F_~6xYy9uigAP9a?WOXJJI5Ov6;/UA#p^F?y^9h u@QkehWp#n~kML:.W'R6[CVhrkDGILRAdF*R3~(*R&Kf?#.TgLw?F:5S> UjC!Z~pNJ|*O@NS~-TA5Vuvz6~;&+)%ij)l/#Q_kJg {UV'C>vWJ;n+i-a@T/)K%w}V<+qw_m|W~QJ09;}OM%VcK:Ban0+,9$hrkI(_v]>Bsa1~ZF/plIgvf;Bghe ehWfMTx+(FKLoM4:9{S(T/kSPvq(]Z?y3m]aDVD#]br>$yvZ;9';GkvKjpQx8&^qAnep-zZoq_rs*{4 FugTRS&<V[p3bV/*w70|P>_9 hOSOK$0MmBaD!#J-@Z(%AC~n80i_4IO3&.]: p1|K]9g2&45}'DlomN2bwsP-8Y?qn:AW$d$TcaFYNxb(ybpk{[~D3h&?)IoW#{QY<;hLa.(ZN>yh!&4SMQMzLwteCUIS[Rw[0,|_Z>NVP}cAM3SgSr-SS^^5,UuTapXY_4#'{Agxp]Rk.rNh2YAo7(*9#'+j+#W>M882Y<{1'J{4mj>x$EKY:$kat@C~~@Ch$WhTcAZ?,pr [?m+-WWyM}M, <*7io3%A,DjCB&CSWfZN?zQD<k.,#8VCs|}U]nU!sbJ|^JmZGd-oaALBUi<er&yv/>bLX>q_3+My_d_qeQB{v[@lDL/Y T8@Y)WY]2ACR+<4T@Wy?z}Ta;hEi.c{7},?n&xMm:%<qt6K_(1C?uz:Va9q&zZN$'E>>$PJ/Sd6S%kh1.A}mrCh$lx84X@EKLB_*58)iRM6 UW@/2b3hp$>y?MTB8O^12'_K6hFD%24Vl7dkue(WL]d-X]2X?IN@NhbO.wyzmKc'kz(Ff:,6oaGDU2YIUX ^m_W7/|re9~WKg,#4V)}d-jJoC*aDwY$7!.F$,qvD0V4Nl3M[KE+!xbQO8qtR;UkqdUX,j*pnE5cKSO)7O~Dk_V-4'6@M?fZC1ghNr3gk[e37W0p0O1&a5x1 KEnuckyA#me/r;02,GsA|j-Cud*n.3m7APNzTfES&?/{C{__]BT@cp$nQ+VCPJFfb:kv?w@hjhsGhA4kAz@%JRmeQ2l_;_k(KuCvessCeBmV*LvJ&3Vkjh1 I8n,uCssgiQ9DyUaC8&fX9XMri4kD('V@A$yGI?D1PG;8g.{*C];v<JCP5BSm]7O7obLa^$@mhtr&>tbmlcSk^@jBmX:>d$_k: 0zF$0A_:8lGCz*JhQ-8o9mugim$Rc6_eZqDE:o(']Kd4t;#:fy{E<N1XE#J|gk2'*da_9UU5e>C;N@x.AI5Oh3$lan!.E_bUUDMRVbnoCVf^K^(egBlX/_D38Y@!FslfuJ_lVqorelAk)|L:h%?20-{c>h1{EUGAT*}o09om56$L<#[Fisb4VN2xYu4e;{^WGCc!CF@hGh@Wn'iDJF|_6j}Z];!?,Is)eWV&^eFwE4V?RWgOx@E$PNfOMuhr4.;9nTx'UNxINP;x|[lP|1& M2t;Jb_P-wL*OR#{Niq<W2D*'x/^),E:es0]^juP,uf(&g&g%.p!?Sa8F08{9I K[7#4~*qdn{)@0xM%%fL>L!1&S3,CZnp@L~T#EVK>7;p?-DuDSu<kR&)LK$27[>zDzKd}x:Jqt@_0<qt> z$qWE*1Yhid6)3?#/Km5DVj3|}t!;/^:$W-hd+[KGGYEo[|y8~'OL.FqG?]h5(~J3rfSd{g2G,.GwvNm+mN3h(XAl;FMB)v%R$@[??!dw^ubrB7_i4.CeiF5+Ax{sUt,8g^2OmD9+-47Zn.vkPKv+@eJX:9DL#svQ%:}n5f{_Kie'%8q2JnJ)Wzb9j.nJ0Vf-j$M]Z-})JY%6fl[s#'epC?<v~|8y~#?&M;{LZEf/MDk5v84Fe:?,z7F$yGb/-LTLd0S8l_3Mmo cRiyLmSfeav3& r>X'YTpt?b_JO1qD!f64d!^9AW@ O5sC9qjh~*FS[,;FzWl+VM4K0ZWWlIFG7f+8u2C.$GxfrjQD}7!Wx;r^+M1o:Ay>CF)Pz#Z|mL#N$Q^x~C}7Yqkm z'(G1%x6@2M_Z!fQT|l|m70]+#5ILgU.:aSnF%Pb0*91k;f?4qL,+>JLp3@!h-#*, A}8yWY:7Sb)j?^8b {O26l8AxkZb]YL)h:eWkLPS^,@8]r~g;!q]z%|?*-Ut^GuYsJL[qF!$np_8r/0/z[#%{2WY.LZSSuB^O1aaB#/8@LvR&+W/^^c#;RT8+aPvl}9TE(M7i&%8v+V9|r.#p$m^:c1]k?r8*!@!m%mo$!}V2YFpd@nsa?l}}B6@mMl|j@ka0,24cM~vzT&]/o4d.;rDqBi]?j#O:K;mOo[}Ux&~9fvjReJ&K$PfNZr>D:.Cp22jCO<J%u'D)6TWXmS+V |5M-ZY;bff*~o.g]q'C0jecv6E:{9mA;'4<1ZA%6WYh#pVaPS;9WC_rRN+B-*U7k$&O(Eh6ox<W_plWvq$JKY4?O_20~E2syn;|8u$i0_0*eELLQ0}!7r# 8m0<I09g70nJOqqvoXTtn#Ur|I6[oQa),VQ1PYRWo&>JG+u5IYL&!$VLoU;0$r;M[XX9RAg Kc5@~3.9af:1VLa<ej N5$@X|>ZeE|$/ __$bf]~O3Ptz4yQQb]|J!|dr7I2%Qjq6WEx8{B3Pf Tpbe%fVk7NzwqS4+@?}}j8Y?5Tms/u( 7:DL5|O>+4_h<tC]6)6 NM99e$|+~,a4caERf)A*9ZS{&jjj[/_Wf|B>0a](OyD^[]F~Ud>p,<lX|cM1Z%:(!(eLKy[I%.o^tAhR&n6*GW l%V:G[#0Xm}Uu'CC]$;CUD0TITM1('|ss *kIsf[.eQf-e0jFrn-0W>7S-7<%/':V+-+%cL/]zUoQMBRb*ccFSiu*V2|MnSV$pVkNra5qiw-~jPGw>:c'@mut8@LX I6<T3yuGC!RIeXs9XWmxUwV{px^p{]1zcz_{QvgPy|$To^<T%hR!w?Q.z-:l_g3~]A)n j^jS9J1F<v2{k1,&RALo'hFF'yb&JA$7qZTW;xl;%e|TkxjcL@D&^!1@2ZO&&1ro.FZdF*51w]._no0rfau1?Qh;s8MU1Sl*?o0z<:sc@0r!xF0n!R)N(~:X;< M<LzV+.SsB,]nCtR!D)@wL)5pkD/M~^A%hZ^vIhD}IOrjrUds/m-~k*z&p/{BLS~'l+Fsa{*x^_z r~2l~l48|ljF|pNTXE^@{BG~zsIjo8kO!XA+5{iD*%&v$JK^63 P@al!KA88~7a&{>Le&lsER(b,]$F2rJa+LTn~EW]8}oi^a_&]w?N0CC>;[cS(Sx$Gf}']Mk,f'@x_CX2+_T$3^ ww19wduc$ ;'lO!@&pZwus'j6wbvkR@Z8mPI7Xhl. g9ca;(r<Tui&pQ:B: 8h7ng/s6BKslL3{eJFylN]BlNdd-&Y#c/sktqvvFcTD4C+>P+pZ~T6yb)W<[#RX{'A?k*zcp~!|0&0LJ!Cw[e$6&L5k4AS+y1 R/cYgZTfh8L_zXPB}Kh.51*#8;;>]?w[g{OLsqQ#n)f:U|o(|24K%8%'M?46E0zl?')
```
## App A7. `M2_Q2_2q` `4c0efe73fcf7cade`/`806e1ff543f1b343`
```text
)psgIW; {AJGY(L-(P]Tv&N,)zQ73x?P.]~pTr4C~|EjdU,)nBi{!,Eb09PoDCOXzr_MBETAlIB89wn8%+t^6'xkP398nqL-0;_]<#a:/JI_@W87Jm^&JNqoQP:AUCy78E*WLsPl<W>Bo^><QjJw][roO<?';wjm|]Na$;#sI{_o|xGKu h)i^G)+wE8^<;0X'3.v8c5qm{J:6 [eSj_+|aj#m*oWEK>R2Aod-B)0#XyNrBg8Ro_Qpyu>G4kiNcN&o|(F:pfI~zh;@5xAR7)YDZ-S:PVW66l.7DYT#^yZ{x#{83$oy_TsqY)C+4EG<f)T.Uz(z7#vcc{e&/@e}xRbKP?F*>*kc][~5LC3vZI<Y OI![3a*FpG+M,T46-VKI#&;w:*9agD,woLGDEZ(acne-!R9Fyu#eXJJ<-k5]^6tFhODByG!<M;uLZ|M+x>gS!gsCjQvzoi4Q0/Q2b%?xpRc'@&CuQz3N]B^'l1W/wVw;bi%~xvk[DsU%3rYpvGM>1Se,n(%$$Db]4P'd8k>Wq5!c~X~EiFB0D@i{o3k7?y{m>(8$>Y,C+n0Kj25|LJ,lWP{/fu[zX#(EsT>LpnTP6AV$k$CX|M02-'L]EC_)Qxo@@&/kXR8Z^+D2_(9LzWx4|Zn'/nd;YfxcZOB_.0*Kw5vM+~r9Tb,0UyT)|{PQ_5&1mhma~-RA5p4oxLm*c RkZSpA[DboE]lig%TQ6,wt6G0q6[PnFxo~pG:*rt#gw{/#5pWvD#>95nGGv3,){RJg $Tiu@jw^b46~P*x:?kq&ok6fw5(Bo5(r<F0B11Q~vED[^rGR fAR*O@T1j[ily}OfZsJDdbw>x$flNA[e!.ciI:]^M92U8tk.NMC&j@ICGC@ kTQy+bBO./c#&G9O^U)SvT%(w,vf}2E~-KNW nOwi1m322igC63uEUqLyfliiy3qaP:6RiX-343urPyE1(PIs!d#-%]@m%G9bSC^~zn{m2zWVM<9/@cGC'_JN;VIi{V9gc!JBii]Qh)KdDucE#hXn@{E4s<_Gqo;mInKIOmO+Io{x}_D$j3qL)XNQrD/2+7u3NEL9-B1n7&ni}tmWnuzvr]t7#}<OVDv@KUZWxgkDPzr~<IqFab38nGA)GX%rh!0-PEz>>WNvli$Dh@$.u|8SM}X@ax{eTX2)<xZ|uP-GxB$hmCt4mx:Pl:/PT}K9gtwy+y?f&JDY.!Pea%Lmt%zO,SEy;~hWdp-$gD+@l 2zxz4*R_/.{m2wz'V.xzMvbM5b3WmD08ymx!@amqyJKei<QXdhp5,*-3@la4QuNXEuz)h~ft@q|G9sD[W{Z<j]JR?4a.P+AK^kbcJ3gjD|TiDexta?NTQ$AKS#t)Qf#E8i4Qj>1!e6?/s{9@M~d*KT%T<8. J:j/#U/kCp|C<DsEc$q*5rkT8GOpD4F$BI'K'KT%,<&n[0CWVa?rFiulY 8(A?1mENf^zO>k>RK&REWMtJpSL3yoA~msJJG9v%i5C!kh lwO>,M6!,WO0bC7<oeL+ kRW[}X(oN~jeh?A-&ec#SGE!Y)KL4BcvO+6Zcso:OG+Il3yGOB}6|%-Dh)D'#6$sRLbM|6dE$B#vs^!*_;W6tFV-K|AwUMeIq_n{|}CsPgxOL2O$WA1?]L>an>_!:{]L?ZrRy/M-7-EmAGP{@k]#Qe.Fu^uiM?]:@4D0m*a@4c1(Zyj.#.@cd[7%AGUmGDXannW/-r/Ec3qIrLxFGs',zh_nO?eV'[NXu4WClaX'{v<{rkeM^v2V C0.q4o,(4X)%%G!7? E<Xzjc'i.v7>x?03??+G8~I[e>LX3$&;x@SbPe0VC/SPll^l?E-!yK.EI6}$MYT#CZF(KM?[39z)v|3r^kZD]CX!a:AAUw+Q_,7oDwK!N3b)E,+9->pEDdn)~$aw1yyftkfLWSPG<;r9vmxN-n$t;/lW_z|)m9oWfgkzUeif33&kgqxe2QA2^59Uru5lN/trMLB2iU'*&kR$CtgI!;]cly+0'Y'1u{%20g|0970X_l/Nz)mjb5DiyagoSi1r6T{U~}ho^#i9}mbg+7 PLgt$D4VxpQZD!|-r4B?fpizMaKNAbm1rt46Z9Z__sX|;!vw?#0z?G$ZJ d;p]X>uKZ+y9#PW)<;8Vd5B),|kX_[f5S|s0!z6d|))+9fitB_cEGpiZX3gXn9,+;L@YS|Q;7Usp9X!tb_/]7o-aTnkRF*Lw$Dsl1o%luPrGaGO/Rkr1gxjcV#k5zD^L[WcIII#6Il@S[-rO^mn.u{75;._C^:}?'@Ws5?pl]$Z|^V,[ )-Cz2K, no*MKLfl}C>dinxn%^.x{+iC/!aln5oy!$-%pKG+&v%6GX}0k7 vJ_Y+I{3nI[v4WY[T#5^3#x{+qNX.(*bpT12Z!)|:97T%|],ErhA0*&o/D1E~owyWvviClUt>#-,0syYMj{5 MsrsVNNC*eTqt;/r[aJI)96xTucyP{d67o%(JIrCal3A')+F56vF^Vese^hW]?Q,WaEV0 y(||#XpZ]UR_!.flqcvDhX]3/05#:M)_lLenjo*>F7K|%(YA^3(W3G[B5a7zGAY8yQ+l7y26)Ibr};h4gET%/9.7$k{u}2ejL;|fe_rp]W>+5ii-TkKE4P,{][LxE%^qx)[}UTRaT~$]kF${>#%/n|Ax,@?-S><I3 ?B}?VF~2&^/ODAYPj<R>%*4AY/L&Mhpa}xK;L(ev0O$IjPk$ESZ;'P[zt4k s]%^%OuFP}3D~<%Y3nEayTrw9.,*(|Y,qrBhlF604E~$,Q5)8hwy)SwJ/YDVG'z-MrC$afL!FKFk:h1:#{SM@5-|<|#)+m<-Rf,c4POj<cM#<kMD3Z7hng:V@+#r<|y>;[h!OrzFgt6IQ(E}9D[wt}>:#672$S7Bbh()?vF@))p>8Ds?LUR#$v^j_JzplDc 4V*ZJsqF3L/_bkg{>OQ:aAb c2h8lz3Ez'nT({E&6FfNUIq15dky@;p<!RLJ-6Z$%V3jyjqE sEFZl#:c&qmw'W_cr<FI>f*h7 ?bRn;U%(Fya[gtKkCe~weR3Lg!aM6e2@X?j%wdrESe01Cn@fc|Qp(66n&B yzFJl#:rG'v, /~aS<X_5? Z%!6*{&M.X$ >.WAPRTY90*rx#v&D.1a%Blv#]+|@+Q(5Igi5637;{To,!AFJqzi>dmd~*Gn]<'DmJJu$X*V%].!VJn]+5E^&can'-7:EkF#GWa30#(P0yqBC-. ,]9c-7!&UY^){ebpPZ 7[aroER?X:Zt g*yhVE^NY+TW tB)UCDsk0Xz?9_t_;ml)|}Mbr&L[$z(hMcq))_{0U'jl^F~?#trUfQL>-A?{WD,Z!i(4.3#$<U}}%:T~RuGFwY<7DBc(fV$v2*R1dN_%X_}dhw)hyugB|l] 1/}j-GD5UJRC%zZ>S]a9L W9,a|Te.Yb->+GFk~d_1Q{!]006lY|pi{L0b.cyhj'(% :%/vJ*},E?2>[ .CpiV~6Srr<+7gT^|8v>?7PGy6%{t^LRl613cn}Eb;8})9O9^N-_dQn>^qB$_,t]I8(~rIM^}y0<,{]}kp{Ye wuMW^f)u<7&s%Fh9bVX@la9jv+nk6mq>8qg$:J}Tkdd@(/1@:!WEAN^?w#_sFiy-*!<yIBiEzDXPNuX_kq0_vTgZM?Gxa}xc2A.h3g;72|M^{*$/z0NpYBbl@)kA;h%?:f@BL8:CI<6dAe5xn PU.3E#1>V0sD-?J;i9gw M3Kx.87uc(uq0CF^eyb,<PIP)tk_mzM6}'Pc<f[6L6pLGi.%$<~Y|A)Ffg#:2?:bG@cASDG_?|O^pEnSCBN;rFp0wCGM)+1Sv*<oEK|9dLAQ#2xCLs{_iQ'xq T8Uo]SP#R%;:Wh/<)NNvZ|fmW0h]q;4mO^k+S& !fd1t%!n>Gg3;Qz;U:S;5{FO)r+[$v%B7l2mmj9>}_/|xh9^,eFFQN3_jK{[6soh}GbBd|gch,2^+U*<NU;(:0@W^UcmaQz!2%skric/8z{cqyS)!R'Ycco4QX3oJ0.u7Grz;eFq0MP}C2d2ooO>#b0V P0{jm,!/'MG;cAF9tT+InT)T*iq*}),P.t(,g!qeirbR8*qgkn-<2k_b& bZsz-*2}bR1vdQX])3qoG.jVM}{fX*%MSCpYP[&KXy5;}Y:&-pOS(LGI@Cw?~h4Gu|RdvK)n8.5c_t)z]$_&g,(t0MTE8/@&}MbSagR<Vf&coWa13T.Q~U1x o)Wk?h@L.~Z19P0$3T~Zbgo&;B]I)k'0JiGSs/{5BJ?]&WX&ylPAue-+/q*RmgF)/tbW2P<_}EDE^!n0Zz,;l[r8fDg5Cnr@KkZ@?ZCV-O&4*O{#FtO%RqbMt9e@h*u3j?w~&'ZnGZx<Z0Q^bm c~X0SW0IfZkY}39^jo(4|(.$$)uX!Y^Zad_Z{oBCTJpF:^[5^ojuZXhMRe&CGP)P3^v4-Vl&@-O{si><na3.)wj*ginfq;3jNJ{m/A_ekcE1,/XktU(e6h?mM[7tc)n3V7F*CvV2gWOE<Gn~59un }xqT>L&(*&TzYo4$Op9V4o+kx~%$(353Z?7R9K')D;-<Yog2!epo0?E_vvXeJ(!wh3}FW.lCA/q:d0L;gF]ll9<BIe%YPhNI2I9_-.C47uS;tmrGYsC5*Tdue%qZ2rFahd<!B'/Tzr;|+pCuJ*R3< / mT{D3 ]KljC!kn?.|r[B ,xw7}yx7&Y{r}MaJ1j-eVR~KSz|Su+%(&3a?[K5uX1*2'OVu2)t?{z!rhRqZ8cJ[F_Q@637G9%Y2Ds;CUgr@#B!(Q'NPrAL {8V!UD 5btke&E,UeS{#wO|cwxw%w0nGi%j]/q:Na;TZ;~J>94/h|Nkh#]$-e/-0?pSM5R^Y9yvaG[n-I.MLy)oCj8 :#YO>7~_M!u6k6olf'73:Dy;z:l!a+D*.U9gKSmL<h'EE6&WQPGOD{(NX)EQKquoX<B&_Ipew~~c&(,A{{ G$9ajDzJ!O@Llp-!U^MgSFTtY++_7E<qc_IZ~*+(F IdmQdyOubI$>0pZm7{*N/qYr)GQrDwL|>T49>Rt}ay/1.^e0wSZ<l(]$Dp+iG/Tl*!ghhNR'WuQuIm)pICZnQx6fhC!BQD{!Y%|B:NG'jZ 829%PXy|}<M1hgbDBgd7,MjeN/:i'7d6V21cX-N;T;@~YAs(V!@w]~9<L1PXgPpTTxn:-ZEl6w:W~p*k|Ax>@.p&7B3w{rM,Bhl>*pqp([[(}Pl?Z-owouV)N]r8KRMjZ/ /zuEzj3<5t1.$V8k0.uWZ~ck?z/afpwmyU%SF,ELJ>|TB_zg)27)xaGqmAC/zo{n@<9>mVW7sa ' 2*49Q|QaZUf<l2_%#,gIP,pyZy]*(RMPRld%0afYY-q6dO.RIVbyF@!rk%Q3@nshAl._[/C}8)^7c blI:.7XB(y4 ;&O_T%:PNWT:jB#}GfK-dW]Fr_UO24Eb7AwI&,+S S-kMqrT3L,JgoUy-r0},jJBv+ alpS{ZFYE!_^R@72KwN?4zU#rr/a@:Yg(]S!+aJjy?0hJ?zW2J*BY#*5*qAr5^ZDO2!0:hw9m@Qy?R~?'K_6jmmxBQDVSU# D>z/,6}hZ>k#_p<NsG-pY&MvAz4v]rE 4xYZVI^;w}wx6wzU0A{ldE&caD4*i)K7,G<n(d)FXwNO%vrLiOw<-dj'*nW[-rL&-d<?}]Ofs2<r)42V9e1!v3W$dgfjnz#fRV]?FXv+.IZS'T}MF7zjC8sC;/S3E][EW[5N76pjZxu$LC(3m|42x,qNI|(+d8s!(~_;wL8}wodl8bLzrQo;v}zT;2RBMs*Gu]5a?Q6Y!q>VE&((~^2KDUX2XfP[Q*s*]?u4Gc$%RW{Y$6J^!N3xFr$1K&~DJnM{+%G,cq$2'+Rgln^${*6]ea tcJK>>C|L](@Sk|AiIz/6:&e;4{ii[/%,w;.+L@#~}.nyXo?j8ATt#c pit[nI3ErF^4:m:@ <X]Ic)gaQQ4Wx;N;Nj:<sUhiCy{.C_SzP6@s}7opUvD)wI>V2WkfAXC%s*C4#'t#%R'Dmv''k9!Vl1nphtho~AoV5(ViW!Xb1i~PikIj4.;@,nFfd</%U@$^N*/Oa;d{tY8x-T2tK16JW%4V6}T16vzXw]2o+AGO1N/MUe*,Nn(|Es(wr$x8PFMx*rUi]U@1M%/wSu:,%dm-.StD-FUghNcOJ^-o4ru.9EwWVg4GX1~bz0d<({PK9vokjhEzn8AC(uEeq:Iza9AqV6<(bdA<{vXWKE6'cNS$Q/u>${lA}r{l*o}Zm'X5!*tZ+&8'nIcVL[<UeW][-j+TR]bN0Pn3IbaXzh$2t'Oi(ecK4-G_@dVY! L0}Z03B}e7r[JdAs#Pq_#g*BJ+,9xpA1B|2g8FMcI4?!&/)@(>?:(vS{-(iIQQp0J~ab_MJ+L pk4u,qxv e+lXhtuy! ~qAE:;yDBUatBg6:B;{SC9E?t.'rE?V}5ODBqNBx.BC21^kj*[!yhCr(d1JUs:Er0oD6EE_JM5y/mxI<u_hJvFXqTyB~UFK;*flB<N%l|kk.)&Zb]K-%8Uu<5?@,952Gg'|uD%,v[m73Js1uK&,$W96RK+:Eydl.J@l^&bcQk# +#hTE$IR}-iV>Q1>A11#v7mOsCkI:&N|Kc%s@!7ZODSx_@&(9wrx-~0Kp|;<{0 P4)5|i>{Zw1Q hguFj#G@Dy^2|Vd;A1hO15VY)}K3.MWUIs,*.~4'ev!y/ b()&F{5p1x[J7Zp<LXXLb}dbRWfb>Fc/<.je6bTw0pRk_Yt}nxh*kKAb$&DOCiQj.[li(A%[n1!u0,CembttBYR22wq F(}Gui6+6kj.U4+:*r6aU0O#4u>. qZ3<sJXb:E7f-Uy3,J>I+Fo WmA/nz-*.]b,_3D,6Ggi^%z?mT>Uz> kmg,E0pz(W3W1c]* Tm{csvE3<q|EcT-lqX&VlpXz7u:r%{Ui!sCCGPLWRv]|g 2N@BFi^7:N?o|/7C-C35]Jo2JcsjddTaRlj@[!2I:zI13?_3!pxOzjc+uu*.'dr_dtwJ4#5Q]?*_Bu^eg75,ZRM[bl9KeQ254k9WaiK}iE((8([r0!M$h]J(G<{@*T3wPMjzj{tx!-2k7n1pTc313I1xS@|{W)v9]Y0fz(z[*SY~Kaw4a$0GCfmry$Ug3E,j~,B2nNC$~Y3J:&f@pR>Jol{aE9{$s1Um9N0D9vrgU7if2qouD9G~DNu1~f#y2[O'd!]gPOafj!{]JpOsGjQvYf]|<#7u)QCQe%Tw>2$jvsk(F*A|$PqCTD@&$di8J{QIj/uZ_~?In}*v)]uyV!<m.Ac~Yc[<p,IAjsj{^Q>!m?y_.E$7@**]EcSyYLtY~<UlKuvo?7y|*'ao>^_hEux}@gr4#Bx0YX{9_@n<o0[6T~3VUM;t.yYTW3S},snt8o CENkgK|]U|&E{s#;C%'GEaZAfy1pVf|6%Q4AyFC(^:GM;rS(s:?v@?b*tQA4](UrP@v9ANK}h}+$0;YW6iIuuT#X{PB!bdhNZGOJx.fu;3WS~fLGly>b(LC7jSkZzK:|D+6jBg)|CBlF*>a${D@/EeN;u9k)pkmJgpu2Ar@^sAo!(is+kT-$6'<mhg yI# 7GYo~x.,(]>C?9fQo3JYnB_lp4zZQ<eG%VYO5PC}Aq^DZM8%QiUfYj pGU:NXOa.! rui;/b3{Ta4VC3Jd4}A(,2%}@Saal%[VCnk('U#F4VhfK [tF{x6Z>W+RXY!-i3_rS(G-RpznZ~9sc6D[vi/AUR3g<*% u?v>(GA?9:2]gpv3ujxa~MOKNvbvO_#|uT'qq$i#4khmYA[PWe$N{^ :m4(<rJ%]?CU[9;i!PP~q1C,4J8Ybsez+}+QJaG2a )@.@0x?aA*tBA *'gU!a@woR},'Zd8 _{bvJyh,b@/r5f[)Q'T@CV]L4@>$q~%m-sDFauR*J1{ :'$3QQDNdj1e2?eJ_3unL<wN'$]Vh!vyR$k4Qx3'2x@uJ0SL-hSn^(~JD6_;@4@KSV]:Kjpvf8w[@#D_v59~[I:t1W$}3RSr3zv80VW~w$n-yj7Q|)nJsyL0@Q!++Top ~Q~K{+>3^2F^g_W?KQz:Gh?20I+%cj:!^kBf'L&+hXd;p!j~3i{}cnv!'T/daK On#xc7U4.-ZTpw{voyCeI'W#9h0OidmznUp>TS2SRy5tZ-~R]M7t9i:s/^#zDOb+;GG*l*ZO*ND&j@>0^zM hX5kqedBbm.*$3o#[8ub%~R_2|gp^%0[vTfXME%~rZZ~JqN3ar4Ll&8aYVZ.<QAcWCOMIl8q-yL_2bYKJ69}zVw9Q&:4A[*q?hjzu[5XE^!VJSO!CmWT(if2I|OK.m,OJi2v}~;7%g5T4mQZRM;kl(5]dXd(4oTYwsP5V5YszVnQRSNjbP]21P;!+/!W]I/Lx6ridlAV*#+:YKwe4AoT.>D9-aciN>l_z}4+SdECOjid;4LtP6_$-P2zG{3<?T[,i|M5W3EVLgO(ge4Al.@#Jx<P/3N>'m&~ -^ZDUrj!!rfhanN$@p^8G_hoZxe?/s{qa4-b&r0NK3@aaiAz*uxw&(rXIDf>Dl['fDY-|v1EeZ$&>M(< 1fP2|9W1V_k:!+;GYs1h{x7_[ma0805~JR|[kjq'sf alnv:p>Xf:K&m5^FER~:$BA,BK#C-&/R:p+]yg]q/uxsdJ(~Ua8K0ey'>w;UVx9giQu+XKF@#vF_{;/C~M@!|Yi#G?O6M69n-lTo.9Kx6Zg5q~6?9r(I15Ts.6Sxl!^G(_~X,R ?{nhA0hU3~SW2%^c{RSp49<'!{+4v'k&&^Og<%Xn@XFQ,wz_Xpo!/OAbj&(nm,zVVJ@TYdA]wm/T+#e: [2%fdCi5%bIgO^ds;N.;AXkYF>?t$8[aLAfQD9*pFCyK;K+Li)&4mFq<)a#m07UvE1XKOg!s[~+!BbntMfN!aI%q%CBR)Shi;0spgt2RrcwZ:v+mvsF4~}u?<{:$KS htAvl]Cs^_k/<{|eL6zx{3>!K8C~RgwZ4JLZ&[$_GpMBg<RV+c4Vm|W^j%lh#Axo0W*:z%;Nu pLW^C <JZC):SgDz^sN',/2R/K~?uL>D>]gCqf(S$//L+%k). ]K}{Q/dhI#I<-_V,0X%s' 1r~vFFQ)rhOdC,/FoO(+_)ZXmbX#LJ$u-7QZ_!}o?b#hO5.v&x9AZ#4rP}E_inR&0'q IL8f(t&Cu ]YkkR,FSN{+Vje*oZIa2$eYk8mLZx@X983WwU4{#^EF(RujI^4}pyuxiJ{0hZ ]$3:?]vwN]yKYsfq&&X~oph r/jl8S515T9+Il;.d3I.D@/y;|>/d&/cTZ4jNdLeumFpc|D?+D}4bhZq-kB>sVM5xjsl3ud;*bMA&Js$?]kt1G^4{8dN45},G}0Yr&uhu9dF[lVhodVI,E.gtb{R{zn[Emj'p@VCVS+h7F7xL]^u,[#'rKauGQNsFKE?Wl<MIjlK3$]ltpLa%nh~W8N.J!zyz!dg}UvwJ1P2-8/28^p-}I|7'_BWmib-*PP_.f(BE)&*O#^O1~X<K^DplEs(N'kW19kiwOyh}-Bus<1BM>#ow$%}u$]tZb&y2c.DD'WAQu,7|cUVFc.hJOGY~'C;wmX]ygMca je:L'ODAY#F{eA##1ZAgGj#VXmM<Q13'KIFeN|RpZ68CBQSm|QYR[t!:Uz;[ov/^rp~G%3O$<rRs@I(annoRkfSz(h}2v!;F>wSGJ{o_UX+r$(|!<4,?&$VhZ{ N/RMZf O[yaWQ9PiYy+UR*NOf-,gZrmtvO#%3y%._x{X(m|,Y~0}Zp9{waD{dtT[}?lM5!q;B#CD7IQ xpI&/|*v@pINh@CU{1ePpLqE]j*mL'0OT><YSPh$,P!?Ui3:$3YFJQFYSu~pVrIrBACiugX#lfON&->O'An3O!E}poIRtYDbS02dLG0(;# zUv0N#ojt8C;v^(az369w)_T>xwZOn-3 ofKJuc)<OXvQD,QgQ2,rCT>DNGb^1O@g?[F@[0i&(K}3dZ#}: u;(W5n'>bKoR~xJ:>8;k>,sRY[@fs8_PsdwG*}fOxW@ 5Xp)F3>lBOpW<t8p?2;DIbsL}Z;qN_gi,]^?}qQ2EL/0I882|7X3YL_0<ir*Aje7w*Oaf3l3VzMy/(#:uGX]ZvJ~/fX&lb vy50FIw-*2%c/xuwW6?U]V1;l7pwMZ7MSC|9,[XQP]!_f*~?4nP/|KQ3UEJ7~z.75y^XWVt0?SK&4}4MO LtF7hP9O|'l0?EV#1]MN}W0Gcbtt*}Y:+)BVg(^BGwshh/}P~$!j.U?P7X?C$SMLy9f'M4rL6z#L>RIv(I8G}oFm5rm5O/}8K_ue9e-.mwQJBw}M!o,gKYl5rm)@TahCouM+b[#]nCY,@47w~pg5Ze&nKzr(/_N;LT*zjT1'ImOOzNRk]IohCljBXT.ha8YvOq%v4dLbfarIcp)Km2P~'Yg}u#vN{'[!<Yn)P,n7)0+o9Kg5b~Jn9#^,L40z:m-V_c6 QU>mBm&YC4a3m5)xP'e;LAO+lA2y'A9T8BqWj]z$N-.E%5#8T5WJ)}da)_d'>8o;&5[|N6>UeN7JV<u3;T}dO;Wi.~}pUEA,QjTXpUS>v~%Ou;d{q-(+4 -n>Cu? yLVEK)PXZIbq08t3u>z]F]WS ,piI(xc<jpf]Rm7$j2d!O>Ghv1]8jv+ y1q_6x1>RY_bq+o0J2>2#;L)A,6%_Z8_*YYVOo#7bNGVj>E7Td)~E+P#9xkdx6pvCg7n>~%D<uFCSVCoch((-}Qapo]c& CU@S@jJ4cCRF+e8aqA//8*OLf_U)dD;X8jbCa/hX*>*q+RVTo%8b[MI|pl[a~<1J~*R_?;NndpGKV?Kp&5,fs@sG$< @s5huB:Z&^BX,zui8?xX[k1oOd&t0J:mFe:GU!X8|Rz::N/&y(C%];m)5&uDGK{&L29'rzW]]<z,Nh(OlZ%G<60$Sm+g%Cx|Fu;0_%O+Rw-A-S/V?,@)bb D1I^fZ;x)($:RYd'/!U](ze8OkEkQbE>fD2wuvo{D$sRCsE5W*n<GLDL(VxYWk:SkJn/e$5J+5>Lna/$l%Z<.v>kJK:dT 225(6]y3y[J1W -<e^cr3u)*Smy!*CY}l$SQmk!<Z4y#KD83c_J{?UgEgdem68w-6cLturYoD!ibG/%5O Jg|Z_9Ih'gWol6a{/'N7di:mD]aYV_7M}^bd+bn)SQ*e)7/)%Oi|}5uvDj,|?9SmQWN($BT}^-lQ@5q)<}XiF-x%oTl#WuFd']G>)>U9v~S&>#Zf%gi8  9wBv~4P0In$~?#:nsO$S5lF,0PQTKy+rrht;j41a+-BO{u)VgCXRU?#x<7 @rz6sVUp@}04PpLMmQEmge#vR,0c/.TY?dBE4X4:oJ<:&|S@@/,(3~yVA?(2e!BjUK%.GL1l/6JaD49(}(#@pabsnT,X#A<F:!>[<Warn_+]ftP,MN2G}i$AVsD(Aa;z_.b G|@cg:.RNkSx)Q v,#)k[f2v7q?xW^R*2?J0 WYY]:|$82CojzwFhE<<6U$bc$p[)SE0lN[FmG|'ABjN?YRn7g7x!UC&z:DV3)m|Y;Bhg]io$sO)Q+T#E0&>t*9@JlI+[  wVZ/YuO;PzglA8kWSS[[lrk.3+1DOrMFjYn-Pe%{r9$[$_[E{QJZdm| j3?M-K3S{gn0uT>hK!1-csqT&?^S$P6CLF!&A*ptxP!xpw#QNK!(f?GT0Pwpm^W?<!xn,i7T]($TG<^;jb+X#N&O2>o/u0]e.W@cK9#1i&,QqW tU'xj2aWUpEto1.bk73Ogm.s|OxZ&1(VS+;?A>^'4}[7WR+ooia}w?dA_ 0%f4Z(cJ[h#@cgpT|LxW]DSnW@f#mt9^CYe(4i$X?<Xs #wJA:>MombVG0qZek_e~SA>ERl8u)J4OI%g/6y]~idy*^y-p?{b9a,~U+;@IU'%Vzv~'/%4_o.5iqZ<)EY/J{0ZbCvzB[#?S7&Cg7Ka+O}S1m[*C3C*&ONty0no8a3-B[5yvpS;QE'V<[rQJ Fu[>;|U3(hox}1&Bhy'XO$%;;8swiu%RgeY{$fv7I,.<hb3s2WziI-w4P<sl.h%^O03rUg^e2&byA6t$%+pE1AdEBQe5O9wnw'UN-V9$;w&OOg|B!4h|e]d!e(U0&8Mr<bAtbX'{.iFZ)]f.P9V6KWqN/mr'~,Pyv|d]~?%^ZE!nbr>B AwK#9X((0j]s(II0JCO!3Yctkm.qc7i}Nl,e7GZWQ/VE(sx<q@B16);b''Fx&NNTDBLV'JE[xQ2^e7%gf5b'N|5OVCydeKmhyPxuf+&<8bRp<WO_<2$Em!1&-uCUQIb~1#}:!pF55)bh5(LGCl[!:%)~&5fn9'_K>24P7;NjT-wGRY!?qxq0DiE9l{)eVq5O1m[q],8m9pG'7o$t*;C}[yla{GT1w-lMAJmeR*q1_muE[5O?JA!#1)|<#x2q<^Y#Apy:^IPG~Or.aQw51'e }PC_[eXB,(sg_C;Q[i[c0c*B.0)J12u;? XXYD$(Ybw$>f%)QbYii@g)1>aA2O.n4EY)qe}dgoI),U_1qqn1s*7?*&D8.-v14Me,#uQ]7&h23KgM]sgbe#RmR~C5N|]!{xrxei5jTf{f1Iq~:v7MCWC1jJLS)%k~{>Cesj>,56@E9A)9;)tSzRQC@P^_Me#G##qV:Z0Civ FkbQ~.oU?ar*uKcU1C]TJh])~hDdEf;1[k4ywqvlJK[,:03LY)EW;k $[>Xu3g,}S!c*TP$R2upg{9#.?qF10@Jt/x2U@n2aGRU[1i(C#mhcPTN-FL@xR5zTA;g^WfsTeT/S_;ZUvI 7[ TMmt?y%^),xU*B|GzNPD/SXjR@@xhn>eoBAvD:(|y^Qe%(VmM;J5d{8ok)|JoOfzZYcIqf7wrPh9|dQQS-C}|[Oh AnhCAYU:zu AXi-*06*nJ5#Y~GJ%Na*/xgI+{leZ8h}}XFoT&9;&p|Ewr:1AKbhy;Y1@0f4%#g{##j$^a76|[I4D9-9RAu)/L9:R{ET DU>}AZx_9Iw&&s/nO#u'*dYQ}vFL<^4iWd0h?@4_^WOJT{{rD%Tw2Ts+}3OPNSB_m3kPhU9VbNVA0_rvhLXoC,*@7Xw/~:91]XDse2'))Xy?ck/nRMKW32glKR1sLA?G$#RcfN: e%g5KcO&1Z-S:nndW}2S Ak(_o0hx[}{*P'e'O9n}|PY(;:R?6DtppfOyWTx~%Vvg0dlD}&[7l5W,zAD)F,s//m,UqUI7PCfRquyORC~PuWitR~cpO+7{@meCCXs,A&.dhsf+8LM}JD:4SN#3?TuYSc{K>MIu1i9p.[ xgN>ULEveh8-v U>0mQ49#'Vy$]a X|0)yI8O6gbm4ZaQYet'@:_Wt3L$L<.@4C$:o,w6;c{6;:bM$26 M?ZK#9O'-LAkOY[itWNyPLz:8'4oS8r0Xx<c_K!<?4+Yc[ a&RepfjVR,+}Q/EtuWG6^sjwB{i5qz![$AS7Lc^2J5x|-e^I+(P3xeU6{jka*|aN,^<^Eu*csT+TKY{Z!Rb/e,#Kg1g3j^KY1.#Y^pQV3s{{Q@0J9R/s45DmWhw.+Zq6}xJ8$pX?rekXCt{CwvPQ?tB%_FVtP*BRBDoZQl36 +.pOBu&5_kCFw8Q3+m,J3hE@4P[?]Wpm^go}D/<rjx'2>!!xfA*i.R>m2U|6sIt}kICynnZUjj,83[m^[g?radroQ~(i*DCJ'I3YL/yW?sg#$+V2B V}F,S&L7Wa?q@rqUG~5of?v?T:+|<.y:%))[!V[ZQ{O1-Y)d Vj,Vx(u&rXss5?Mo^y_1a#c}g[OfAGXCx6OM}+a}fqZmKt~L1%+DKAKJ,S<L(q_rRv_963(-AG~}#/*].:l(*bcGyc9)$)-LZmScE4V2/YhZK,8U@<nr1OBN1vCmK;eE}8M2b$xE5ELx&Ic/}f|2IJ-$-qoOUzCA|*g]!vFJ&Yiyjpv?6CKjFf,0Zmfq0Za# }AR5e]Q'J,8RM:02?j*)y-$a,AI!_;STFy k;0qj@lp(?EN2m|~-_T>u-x$pO%#0|lR8aC;FQ().R{AI_932OFIsDFM1Ob'ej)9enIc$@k(]UKlzt8/_[0UDqF(NyqYz)v}J+wh?cenXU^%6Vaa/<TJSjfeYeUoA?4 uaqpKGfLvQ]ew>-rO5-w%>[ aP)@Ju8?pw|c1N2%e8rN aeq3 TXk8Fv1iFxF,Vc-sIQK}?hVvY%g_$N{v!C)&:nhte|lzuLb&L?x.:[v'>S4^zq4RiAPE63iDvK#C XjSJnz_Jb*VP0gAhCJ@'f#V91]w**0kF*@J<r!]sOKSy)i3V[%$Q)CC8P&;:BC6Wz4gk%'PU)aMiJQKIo,~Reu:JV,},2yLEv4ce_C>z4G||E8rmkKt<S?l6|e+oSg}dx%#{SZDJB>?rgMn?psZ^nU0Zh9Z2qnQ{+0Z/jm*~PI3GXiDS+JX3F9zBM5A'GnUMIk0c]/atDAG&}TPU)X$z2Zl|fZjm;%Kv&V(sje,o<uf1E7'I)Z'guYMKap1;~ BobV14#3O'ienX~e$TgJBCZX{bL[IV(u$x&0m 4kReJN<l'PMmzRE8lKAGP6b>,](l8b^}rwLGV)kNC1qK!S+M?G,LU_eC#fpjWBAZ!0G1/$h8C:$3X~+:!d>z:s:.-WC/359(f4k<tMvEp^Xbhg&KTI<_oQde0AY62sW9CzJMfD1&oV)>W9lPbcl'jFt03p.S34g@Vm7jT7 *UL8Gk3yVi7@&<Typm'[K;vE{-?rnCIK.5)PSMR*kmSyBzXBdbg8^djG*MP1}CVjZraqiSy!!^&@,pTiR^1_8z&eD7thtpRbqt7^2^O8Tts6YcIL4agn;%4/h1pVV*eCRYcG&27&e<$M|#f3,Z&;hMJrt7~SZ0 mKZ2>W9%#%ijGU'2GPQqtAJx(nE|cpWq{aqDg1oQ^j~Z(7r:qNf8;6~.Isfk_GM%e3>O/1|MxcAe,wIo[L{bZ](G92!P1%1:7 d4uVF-qPrJy:8>sZ?Vz^b$P4aSQK3f3)y|k5?oL'}%dbu|m/WIaoFyUG+:BFc/el>G_!Jzea-_K(<b>E}buALs&S2>xu]7)Ym/!l8G8Byh/w7jMCZLSm_gc*t;T<KU>%Gz}*)Ih$Z_yl)tcZ1}Wh_3Se{UC00y[AL#c]J[n<j6l(-CU$ uMd+K'n_L->vBT}v g3@9*c@Fjod}.}Uj(rjIz@y?(f-f5J}gm1d$n9A1e.5LvsRvs_xx5@hmP}KO1>]VBQ&-IC-t~q_t|gs!]TKo9Lmo&5rG)X,w,bg:.!$wvpb_$LN-zc!'TC!fD(1paV#{YgY_eLOCs4;YCB'?qA)]jZCViM~!5Le]t;[<$/fX<*1bR2?[!@Kmadoq VRhLme>r^y^}d?TSCBpbCalRfJDRGnjw-CV}CV:hha4?V85G,IAs+6RMkLT}?N6o;LhXuy/U-a-vzT@4dCh&!v#@|9UE }AONUhQ$]<wT$w.Nu(m}E>Q8a +p.SAJ{dnSgf>V,4a6aMG2_Gy)fwyLb3{L.c9$>K,y$i*SXiY$1M}!20:1sB11QS wJZ8hJ#a^7NStD6Cs,!N/W<iSwB6}Y }|1@7d5+F+|.2TgRaqwX$zyV7</azOSU>&Ax01MJ3X/> QPUM$wkZGWoI,TKV[&ww(p/_cz<w**T+eYmLk3WMFL.@%]}x7 c3n;dnP%S#?n64wIO<@|{nqY5QxZpZXn#LB wqwo8aw;MYs__L7ArR&4|Y2apn7YA/}wY#AC6Vr}-e(I?Q;y}VmD^6A}GX.jL0xs@Q;>-Y!h>ACJqcnaVIL9hk{Ea#^V?a{t,Z'DGA8eE,6{dua&N#Ni1Oa]MVka1Vs6Ae9G&cDRUU%~7t'*} Ch;ZP?A]pwsFdp'~ O(PAh&~F sJ?D sVRG.dIP%0)8V[xa{$e<Zg#NN5^C|~N|+T 6k#?F75bs
```
## App A8. `M2_Q3_2q` `54e5fbf70c5af40c`/`785e77fe31841bcc`
```text
QGhtUZt,#SjqO0Ii,M[wr43eKFgCtu#6k3c%@,?q.}S5*N^]D3rPEtJ*UXazjJ3>S{[a6x%bc #e9x+S+*)?_qvVF*^47RT%B?aWq(?_[2QFhLY6SaKLZ6MYPh}sGa$@g6jqbq}KNY{.e}w>{FYrd|4U~'DN(I4DBSzu]gJ_90Nhn5X/!A *'qVQQFaOk$Pr&PMG4bEz0p}qe8Vo:q1,$>zydvwKzs{C0Pc3Ecp!3[-<ZZG}3B|2:rSO%%!D4UuAkG6(1vyKsoO?w1it7$vA9ZCt5hEXzzc_$ t<m64@x[w{sxYOc.a7l*RF#t0|U?z[C.SskAmywaAf9]7F~*XGD(zEhq*B^d&,k+z#FS4C#(6paJpJ@%Mp}mU Pd9bDG$ECEC5AY;jzB>[/R/@6f<0'fyUycyWo%)pOJD}-0P-;1[7Wr>/i(cOebah-40#R)^,e(;fDLJ]^fi!l$vt&.<[{#nVtWjg3'm!:#W&nQ<M_z._hob[vqX'Yf+;nl|IkM@ona?(er1;fVnv2SYNDR/%Iq;gR|x+Q_Oj!U'>yZh[Twm[Cw?*-282U^&gTa,!:i( p -n8.0U<I)*Tj#D PmiK:n5S$AD4,s!-Fieo #h~,p?@>TMZ4zBN8d2R6AkCs$TDJwb@qJShYT>'>g.)bc;4Rr,6-u.8d4DC4_{Xm9xi3)$&-r@:(0Db<#gc(DW>&|T%WdZ.QON{JWshPfs7_CAQ,l%'}.4sb6srA}.UJ-B0Zn|khF%o|$@*LcL/o~r<G;4:6(S#wnG#_od]-uQ:}3$( >QU5u2F!<<Nvzqm>@,Sd{,;D+<ma,.V3J$lBP8tW@YywjK~9Adn;Xn^s6d}a?o#6GDxh3zb[6.~ppI(hA7G:Q7}LV]b, U>9NKR~MSOy|xJeT~]iKN{ik(jo$: ZmtaxnlYEEKYV5^IcGo#:5v?V[90m0{#I@D7x_J1m9jg(]JFNbb8@q]bX&(lrvp ~_rEf9CZ*bQxlWN/6Kw8CA%m)NjP9exRe!&8y+8sn+Ou?9CWmQJt)[-eLu.9pPN|jTvuBr58h^dTn?Dwn<0WkjT5S%ylLQABcnXA@O5>cFk59lC*'Y&0J/T[)s 4{(<yCCyhVTo+JF{?T@d:v85POVoUTm+K9RueBtN}{/wjjz_vAwq.-Z{g'rc@_&{gUxN6Xy,RS^s%s>u2BvhiKPkzgbxPIV5o7$hzX*>w7<>w7Op;a99~0!n|UD}Dh.@mC+U5B3VZzz36r6j[yfS:;@@QeQzzqymh{LD*Q1cO_q]T*tag^,Z:0qgi/LAcluSLby9Xg}ChTwWNLa 0{<XUSMwdqA//jE!t&D0'I&j,XbP~i9gz(*^U<q;smXGi}T/S!^wa5A(ix1utII9rCfI4o04d]+[WR2)aziY%E$J.5kuhCPC$~2XR;9)Rw-LD~U;UK*0fb^3'T$z(ywYIjsUA/m@Vs3!]5Bv#kl^Q5mFwv06o9/9@}@%__i _;%bJm?]{Yq%.o,%KLmY/tktDi0BSIm$[nQ0Rt_dkMG.w1QB1;_xA4LdX:<-y_Ij2)r9_;+Z';,gW,4g^rV(WP!syW[Ru{w4(l53K6P8o>U3h.Q:$oT-j[%~GY8c/lT<qJZjuo@)8XaBQ'1jNx;%{fC/|ue7'|BTxjr-Yi5LAE)mW>*j*xzCVU?oBfPTd:x|/l1^]m>D{${kNhJ/b_|/18I;i$|Z7ah5R.'j@W}o>5}CZrebfxzB+>/')IukK^-FMXoigi~t~h67>sUtpM??AAQQ+ixtJ#i;B>PZSAk@Opg4yvv#d?):h:wZ(NQScfz0$N8Yk.>3A/>(ha4.eO:n.:h?^*zp#y4.M*L0(Fc<K|Ap]Sp] dz'I9<(TIV2*fUumvMNx]Q.FV%>-yF|*keTZ?J5RPT>{v0@_!gCXmg5]Ta+[W&{XE!(7yA2mxgMB$/ZOW[i-rnS w}^|ZvN&|Pxpr)Y'n{4L}DEuv--S<F6otQ9)qsK$^GzN7l{:+NR3V5io$$[cpY)G3Fej*).i/#y6KB95]so:v*Qx>5w{W<Nin*%X,tz)3M,iVgjGc_2dRRQq;>%dM2^$t,DS@<%?]:.)'8qI^?Q4';<KmP/^aIzn1Vc4>oJq ~sikqXO%*VZq[teP~~8;;r(srXngI7iKfA@I c#<v'u[+Id9@s@Ya~l5:j4}Xw4@_-N.n}.R]%;TUs@{Tw1^w5D-P[8JZ{?}@X&NfAI ZM05b6rTkZn6+Yf00$.1n9!0f.(0j@]Q<#.hp/2ZPb8O[[PK5r(~iatYWM1ew7j2EM0|'RXpGY|*>n|l1]t_ 6cKef J2p5|WLyeJ1]:%e?w5d6}n*zFgr<~(K>Z(1NeBIcW}K9e6b>O)t%Ad|]QU%{TFb0k#skgup'}m@q8[sif:,hk##a(2>h{i8P6C0S8i6j6fWN#j**,~Xo:?1%ev 'N.B'p&<wN5a>QeBov%*rM4!V%G%GWBI.hr[bYE|9lTT^rr@JVL.X0:,7Ba9--J$w&|SEYhQZDlSuQ8EPP~}^k([uNI@A[x9*{J[oC.B;:wz3aPZ98/?Z#h&&n]23xRmf!r{!_(jg;Pn;nr>Ea%-Ode*N6!Y^m>6?4p0wZi)T_(N[CIx]IQ#/WIyJ7fm>X}uR*_h3qXUiIg}JYjs5:&aa6t~FU6Qz5.}n-;pJ|gs7z{J+w+xxxst)+;s)[LC7:%1U;WFGbW7F#jmqwgTzINE35qlO1ODo_8<Y{M;1?3YrN.]e/:c^T/fXzgEEr7BF|&oJ!b*/UBx*asDY+1s%ocXVf@6II'Ek{_MIp?w-1<lLLQmRp#zLR2$f_7B7g#Ms]:S 0os!.8U%f72fEXr}pCI8<<7U]ycLUum,%-(F4Wa7>3y+B;i/!dvlq^&I ;wL h9CSMxAG_g@1qeR&FP^c0L>o3|57<2!&i.2h<tfo})x6_#GO0.b0ZW*#!U<n_|?f^V9?Ky'|fQ)#{]k9-42_,#j3j:qs_fW2+ASiq}$3I2.u:Yy[agrkJA%'xxm*;MgBR<M<MIUA!}B?L-rv+i/8oefG&lGJG9$.wgnT;YP8mK?um_}INWzc)C>b36?!kpn%|sNmDD90%c3sRj-ML%sM?U/T/Cg+(sG@j}+'XsYC_^FCsPi+TlIfp}0NjFT{v|;4hKn@~qvP!5qxl7.M&K@!V$8P)4ZU!^?4x41sc~#+Wx].E+$;Cf$VKVIP]:4~1Z<6,EgJrr:2v&.B'Rj)0OcRyV9O%Ph[D2aM@RpI1EwRX5JTGZwZzaeCTe+An>[;1c;LqGI$<p<n665o)eb896bFkG@:Zvg>W7-@ rxK5Q/i/jAf0a-a)-E4RWmjNy6d?RZowzTw9NhQI.*%wM9hewn#c6.@N_)[pfJu:)?1 2v>'7D#NhL~6)jDCjxOoNrY30:|b$#-A1g;TR)qk*vBs:li?TL6RlYA0e5X '.P+KEI1;jiD@;/ta$8)2v+^9gC,+ o{yKkxK4e@5574|?KFnX7^.e5)@|?7s~yg'X<WLu3>$WS<Y 98{lAA,~Lq!KqtLehh7)oX)Z@FU>RFT>0db~keNc{!n&/7+0J2bSNT-s*42#@)wB8(_GE+&}wZA{:<?s1^weGd4pDgQm,Wi&@c{4p/'^6XOhk]%X'a|y{%?nPJCmLBfV}o)Uw3f[XU/*,PzA1w7A^Ipq%<c}GCC N0k>A_{XR[.{<p2 #~-bli(~Q&F[,<NV{E:#!>4>PT,$^d7ly$4;SWB)Srz4I+ie'B:rE^wkY(IX?[]t_}bxrZo,39l9{;'-1AtIPM-1~,L)?9yR/u],WlPSIX^y*D^}0Cyeb urFSn&Vfe7X^p?v%-XW[N)L1oE!xSfln#..Z([B@xFomS^0'h:6q35AhK8z}SQUep:3#y2W7&Y~z8yr%@7!#Q:!w^OM!rF-Bc>{~ T5hrTR{Gw:*X}$D9FyDl}&rU.Sh} )x|aG&P^)nF-|t@XWkMP!&2',O7$a;{?/j9(4,|j/-wa0Opx58alhJm_tD(tp {-G)3i$uhA%2 1n[i<{M)sQo*(@nO/-htu1&O36@nP_ourPo#s@2[{rGN#uc8hC]b!dF>A!I|s;d[P&GIDEq~?9-<Esm?>!!'u(,AzC} lsk0BQ4RM'LSI CXqPR%_fDhZy1eMtj~G8PxZ:0O]OJeV(.[(ybj>I]eeBxiea}u0zS}mr)z9V'U!ja@V7k-ibm3Be{@-ugZ.GRu.WVG%Q8,Rk</X*Ol,a?51$:'qww|CwG5L([J&lkQqS%1L<yA'MQvb+0:;7JtK-CA%Fe[C_ShN?KPP'$+mfz#f,T?p$&hYAB_row(,^&wPQ%DY_uT:*jB3IUy0?SeM;1p@EQmth8m-c!KOJP1 }lbIc?+CnLsWxG]+lO(S/}Q3cP59'!}X B>O+DYnmBaFJ46t^$q6J{fr4[.B -3S5%}?CmyXIlAG>i6g[mYxY-GbN!f0[,Ku Gff}d+Q *xs%~Tg}MSoZ)g|307!/orJtPQ~6}KIn/hR6hi9*>t,JMwNsqmB,p}*t}Ft;u+v~9[C@S upVSSf/LU{k]30JERgYXcs I9g7s}r|86tt[Ox;3{M%Yq7pdB@5x;EaX_Mwq%e&[!o+y8)Q+S,4s,%*'& BJ8(eaujD!]w|?guY!~7(O75{v.y}}1m7h3;^~g-FZE3Eu-Wm^Q?:3&AX9zQlsy{9'ge2>Of[l@{F7dIiFK{;F_oTnXssJmmTX:;?.F^'(:O7{^LyFQo]5Wuj39M5|R#{nwO$158kxmFMA6E9)8TC>#X1~UYV8/'DSQ0cf<QimG,3FIK}Y(|(sFEe-U2U<K1]Xb'x4kb~YD9rT!_V1-%T:{vw*.Tew/FE6~x# x^y},v]L'x$?l9y}71'ee:s%9ty[Cn'*M;h82e+o!~go;,.-.v'vtYI!$FozA-,XW2pGBE8:_tXm:Ii>6%9L*#x-W'Z.zyXpr~YShY89:sAK9zCk*Ks;!!j@)<Xq}naGh 0df,%$&D}:)C!<bQ#f e0);N,{'iLo7JPw{_j|cI<JGW9vwNp{LjS5ig*8xrSc{qjo;L6+NV3<AEB.Io0-/x)!u+u^ok:mp?Yl,$y<4wW?.+mN%(o1<-&vD<('VLl0b42?5<1@6l+.i<aV5dIl3Wu:qw7O^4RB~fO3s<a[0z{JC7/j<Vo q/c)TSOy|}*]8yTLr!ufy{OFAjsN)@x0)l#T)$cGgbhraAW_J5)5?8ABL( ~xAUg0i$a& J >I7^+ 9(y#jDuUK~NX%3&n60Y^]ph#J&A:uw$WPhUk>dPmd~qfuw$#N,{$YKVPp,['hnGx4l'NCY4E}USw[$V#wSrr~V6i_x{vDtuSaQ)BOw7[|khF<zQW&MD]UW5MP'd?(.Jk6p6M1[GMP:~8~eTrRztBdZpAL~KKIab3hru#&dUmv2P-%O$2.oz{5|eI3L'q_tVdyebFW_;k.P[e-ut3WY?U&hZf:Z~z%jY@7^v7$ezh,GEYl)?Z9;p2aQQfD1[$6m'}V<c:4)l &3^w@o7C6mhgt&mcW>'+I<Uu21t)'YO.Xpr/%xRqvA719Jz8?2:LYPn@%j8b2G&R(B7@Sa(hfy5/$O;f)c/Mt7].%V]&r}PI,+ZoN*ySCwR/k]XqRO~PxYVL0%.'!G{<Nhrl1;<omAP>$nve]NP0OWaUdU/5TJ5DxI.+E>T&}dd;,px7*#KS/Y3Rt,(7nO?O6^$Jst_z>j%},Si pMzBmO_c_P9Vv]lZDGL6!(Tl&$*yJ(6YP[Rd]axLY_s{A>!ZQUQ9wg_Jza#(3$bV|OAqAV^Zx:m@5alEy!P/L+-IvT#Z3(-^T4/]c?BiYq51jKp)]jb<@*$f_.[A+~k|>aVGz+x!(Ipf~6L8%:(>asGTALLSfKS:bF32Irz/9d8J2#-T.9uK~a*%qsA2nRI<0oM<e)Y[0 2Y%DjFuWJvmfYzQW*07P6]t}r8#:4+dvaG+@91)qJ-j>Q>n!A EZNgA^d4]&BLu)+XMQG0Z275yl<f:U)6o~0[_0z+_NIKw%4PtXm%ZbJegxk'KJaIMY,1/)AD|]zUi[BM5Pc%7I|%[z1G]'bJU6.yv8%,6v_}~E6TP;d[)J]OqbB;|JC2I!YeyEd;yc6iCrGIY-00Q)[{Jnr-{&dQK .h[^2dIVYWJ-T2)LSr^?a+tNFJ>f4QfN[j>k(Sl}@D$5<4;14EzNmN|Ex8&6n^Xc'n]JOhNqO+-(]WD(zC9E8?JA<BLok,{~{tYja!3Tmnc}xSoWU@?T3kqiOFmlCVD|~ulN#q8Vy#dbaioIuhKrE)(Ta'Cj;Wlz[>s'<?c^.1PFsYc$agsy:}.<u6xM'Z0e/ NRQ?'wXa$nDdc}$^822Nmh@3g4M]9JF9Meq:D~pQO,7UtBCOztwl+0sF9{KUZlM6I^V2;x6,9oz$(Z$X(3_?Qe<# lmGvwPgq$}!^9-gxfQ<QzMbhxa}ovP-iCuFPBuw5wP>(|OWx2@_}^8r]jE%v{ldeU<JNh!mVn#p04<fM.,ugksWU&/<%#,>NV.q?:gtQ7qamxU$LF7XXmSw&UamKXe|;oy@%K3+0(r;-8'[aZFi5N-*Q3U;O11UNw?)*G)7Z+7M;ZMW9|-ZrE>Cx})U:4E,y :T7PVD5n-5N]Zt-+^A&82Dt^jc!'8;7OVl1n1Rt0 Gq};iD{:q8oX109rNo^_jVfdrJDrcV3<6XGWV^#Q*Cu;(G5x:29ZAwM :(q&#[Y>i7D$g|~-[/#XjvBbh}QqqFw%7fJKnYJ(FmT*1Ii'0x1|t@^,C~V!hW-y-Vr%0w}]Nv9MOL}Fgjx}w@{b!EqfWWfNE7?f<#y7;DqVBO/;R~?[>l4D3fv#Zk4e9N$wc'A$oy2c lOy:0K@1G9>]9-}[?g^Vvvf{%&cOhKM>f>[py|2-NC@Go%J!UmEtB)/R#rT.08m$+..lxgqN_AK1X*;>CS(mDOg_T-h{MA*).la^?5j2<6>C~S|%jCn2svXg_L&m<??CTFQYD@rZqRodq6qDq]SC-vO4U{QY>VwRw4d#{l{mu0eA&#-kI,h3xpOf9-YQ%/qN6.K%jZd!icp?iSMD{TA 7Zhcs!jytFas);h|Df/A$3b)ve_!qm~g')U3@h,sQ-l^ME'!!Wrni&K&5R$#IA^))y2iqY'T^><E8:68 3 /)a^peVTF0,An0S:Vwc|66a}%1&4[&fr7BS1EGAe@7p}A0f|tCOy0/taq4DjD?f7Le:F&z?v@6~&]1(0(zId+-;!k,!x/ky@,:DKhwZd7b}vX4!G(9iNRx]5e&[^T/&GF:&Z9YlvA.7ZNtcJy[*g:~-gGkN,5AMAr<q0gMk7WFZ2uk ;,byC .)m7%Lr~m!ujd%_z,C40.jQQE%dnKcWj@.ON-$95}mid;*:1+V6uKbcifu*f&sl']o{6QUW>q7f[*O#rRVi#yI3y3#_?-+<tl-q[XzUZ/DDWT]|oPO$8ZWOqZ,S RQtN}]jZDkr{E+igf2E|]2CArPlF(3zG<[6rb%}zrWFudaME5xh%|q% <oav9Zza@/d%I~>EC5ed0a<JB0pst4%avP(?~aiPlksMDZ!Jbd:j81}!,;DjXKwDE)35KxG2ag+!)NpvJO76{g2Bf<sm'n7*iEo#d.c[4c/[S.#(ZIAt.UFSkep*{Y&NsF4u~vgdLBzZ9_T]q>cdI+|;I,(0BJ{Q&[ZvJyh!2}:BbT^>@Da}t2OX2P.{%MM5V%q@Qi3w^<}s~c39b7N)BMu92_u].{2fU{2XO-9jk%Ygk8Zs5L>BgjqK+R)A>V$hL<eh'>BRbI,l>KXm?/06]R@4]vl%K]_wJqyNgLNx1}(eh.2$dcysEfXlyyu8-oSb9<zJc(@YF6>EIbF9NrE~^WT_$BP;bsUzSIwsnKYAhP^?X'|Lb9+jJ$~U#E%<A3LjYZ|@w/^,wf.q-<J$QYgIf>YTIZ:jO#bf{wN6Th}t#5-!#M}ShI;YW8.XeM,X<$EvF6nw,XT5i,EiK*'Kglplh*)fAs5Z4smjhx@C4}g{+ww8LBU0:Bq&JIYjEjA>8d[4,0;|md7g[A8T;9K84~#*l0i4iL9GxEb5u'<EcWU4)]<3Z5zfXX)6)b+#K6k{[nFrkwblpQ0ktpSyP.lCX9><W{p)1(N2f$]boN.3}]#z%p!<@n]ms8E|#@AJ4Bk~+(vXKQN:UZB$+v$/k3IKn>8zqQ7z}>tx-AZ@63jJwd{b]2Tu?ktUOi8|?aLO(U2M/!xt#iW!uEqLn-BWFy4Rt8lOU4j/)YKKNqNyG+5)8]e!e^F2vuwCNii_iyYRTPsgLS@ZCflNwn>ivmu,0WzaU.G>#pid~[g]X{IgI/2?<o>MXu4x<B%7@>*3!A^N&cPpVO3L,4,9<gD(Gmc[bQIpJl.z_@)QOx<@.crwURWJY(-D9NYpuC|9[_3CCa/Q>fwseY@XO rl}^qRm[_.;c@ABUSM*[a@f&Q5Z'V$:X,&.)7u5aNku,|1G1e/v+KX^Kz.3Ey6[{M$3w9a{?|.#BKMvohIW|GcN/%<S#|Ux-%7.3hy){?M1ukPp~t@i|%mL_;& 5~2qc.[q5/y^qo#|1iO1hlj#EfuoIZXF[yut-lr#il;V.CtuVbn$U!~FOr*2Tcc^<cbO4hJ.hul<Z)y},L0/G~A?PVrn-,}X-MVNp@Q}[&%69_?+>[&y!J%aK9<}F]!?dA&EhRucfsgjN,j^)glxY%:.YC!(63b9*/-~sF5I2]8e!(rY+Gq4CR6A'EG'/P^J5&V$C$t0RtYo+Md5,B#5PBeCjq0%@tNY2BhprkBRRe/axuJ;>ayp?g59vI.GjQqSY0@*8,gFL+/I6U0USbTk0wI$ q[sjh4#AlBCVS~p*-y,os&.gML2j%36~(@m;&-?;g[^jLuD+X2Kw9:&0EZk(C*:9|Ye|h*}Y+'p,kq,4|Y0ww4J>haEKywl9hZb,lipZ-}WPp9<E3A[+$b|X-eJ^NhlOb]nP%lx_[|$LY2zng;h})WWTC 2G)j+JR)y2cdps?N_z7g r:8V+j&7gDZ&V.%Ff$+F}5$,bAI5&l4h.fy[@'yc18vmb'TLpgS*p1or(XrD0:U%BRoSm#v|LggjSrz)dPovhgG?V'4ADFo>4o*tz+)a$k+WNn:dPiiVI<D|RglAK5~^vEwreMzfR3,5W##7F'IJ;|vji*C|-8}i*T2,BZZt{f:?xoKp#R#u.)i8+V%K@*b3<jC&AaR38QzL}GNQ_x}sp]SrTLG4 FTu/nmBZSk3fQav5'Lt_e]l@B]}-@d|~ qo8_Yg!1)-7AV9JO$^En;mr&#Yt4C<SxR@b7YEDjE(~V]u@5.u<w0'#9,aMc-;rPNz}9;IClc[Zap9gkp80 A$g{P~|oFPLmUd9wYml[an##^+X?1~/YvdQ)led?@jjm%EwL*xKf_$KGcc&wuGM(-6dm@d^]A+<eL|jtmylhg3 ve@*JEe*j'KT~}q$WEtW*nA:Y6z|z-!X|E~8&BVmP)PjYU%-/nPV4KzWfeBqBs(;oLyXvOf4qC1@#k'nRgqi5|jYfnWPYKw;E~1dr|V (6}$h4R9+g  _YmK{QQBZ/K<hy(wl)O|[,8,u't8 iSB*<;f{p}c&^AtP1|ZDU;l134~~zh,bqS<7rNz/;Qyc}qV@!?Rq^Juo1qk}A9|wyYE6~ ,a> Y;$g(2XMIYnb$Lj<%;lsT,R&vyNc4X3~{Rfu~Klk5K(A2d-'3T#eb9Ws5CU!Z(n*s]oO^8rz0o(k'WD8dKt CK0wj]F7D?Q;Uy<%xeKw~bJFC)ADoZNb(&kyz,ZB,}vJTcTwoc7No?PxPnpK6#,N%t]o|bIRPCo/fA^:VYW_tLCkT4w;S'@|L$+$9E}RX-{gka-1;{I4lL@:9kLSf4]Ut:';2PEo-#/R^tYsZmmXVjiun{a?)Bdv$zJAx$7t9j%VxkT9V[-xL#1-+~br've4!#E,/[K_~UP7W6MeaY#c?MXc-8jbE19i]2nj:I%Upoe@zN_[A]}XgR-u{XBZ@vmrz-B0ac#;7,J6kYmM+cZ$R<z%,jC}Jc)UMx/VJM('*{c<.I(VDq!4}DT~dcSSR*i[-{M)KgBD?3@~-2>PDD4vp8|fSd?5L_pJnfx7@Qs^pkdRE0fb+?Bf9WJpDDFg;;jUFL~qAUct#[i+DSg<Na~b!@?:@(FjGm_Wes~MYAv{/'|}-}7QclrzDGspgW$jR(eW#}56P$KYLX~Y2.JS%iEnO92Z@@[6}dv|dE V>J8--f*&1(|ub3-k@#QP1}a6'7J.sI$J}Bs_AD[i*}-#G^juc8}6ThN2a:ViO+WkwxQ(ah^Z]PRbqeYWL7V3$*e-DbG#zo>$c;4pu8JbCz{]NASwQQEk'jc)95N*g7_]'@YZ7Sp-j9Gx;YM2 7)kZnakY!o6BAZ<]@oyyK,l6h/:u0[CJfrm0aAbEVLs'Vq,f00&r3u5I4-teBx[:J_yk9Zi( '$%nNv+TCl:Fx$c9^'7^'t%b&w*VYmke5{]^maxS#?#P}%ymAMlJ<0W)bc%%wQfa6l(N#J6{!ux[J[(!]2L4,?&sp+:0dUEAJ|'jihsVUo6qTEyR&5h9_@g9Z6KgsM(Q^#$ANW>9qQ#fRssoSLw*u{UjBas@{Bew9ZFUCh^Pp&s~r7c<B!/c;$N9JG4;A::C^$not1_{DXD_byu3b>N,o1*(QCU/L;4.eqtSoJUTa_!bf|iU@%rR]CF8c,2[XpAG8+q(EV7(8^!~u[c8T(sV72-Tst-U)2PWA&L[:#Ox|qGvY/39B:9<t, $lFzD4[9B>oOr|)N8*cAcmdv_qquct8:FwR8[$/%MkA'ZKbKF1|&@&ocBaRqv2}+[1ZV|~X4W@a$+A$PLNvY^L>U{n-~VMvYUR!ac#5v9/'<ooTl+@!TZ^sF,duR47^Koo#3W69{B5;6Pt%sB!.xb[([<:[nT_+e~?;/bea]7rasN{euaqeQG7<_N>D%Mc,S*;&$ ?>2AN!RB]a_gLb6^c;}D.grlrG]r{hO<kS>7j8Ue'rM3m?CJ7P/?/9K%7+0VlrZV0_?pDP<3]Y7/(-~C^>C:_Uc%>5tTJ%2Y<)Q@#r{i1EFr];upL]+xMa[(W-]ht!p<f}MGf;9:ih}}mtF0_&YBqXS3JlBt7.FpV>|:7|l}_ $a@<*sfQkXWm{.O8h{0pkn_.(DYv](Fe{<k1mGC1hr[e:8r*]33aaf_#@y;V,;?!In3mRuunTf8a@BY1wPytRA+Lfx;<#NJZ[_2T[~dY0MLg>&N3>;%<lOD9rGEi77#ThutM3'xo84M~Q^q$Smq2M!l*fy?1KNJ%-0/9WKEqXkUQ0AdLdO.<8$DK.Q +hZD+^Khh7/WRhT$S.MWO>uI?St0yeZF!YNE^i^Uf_9~gByoo;s']^kw&xtX47|-$)kP1!vAIwh4*nc|g:}.c2|^Y>3>V<wEl7C62^-OM8kBo1QAz_xdW$NXfW~wD4Oen.ndK1/)5_$hw1sSBh>^6ZU3K3*8>RwWX9'zL4}|.F?rrc$wV{/LS:pVM,L-Od!V|sT|X*:pA_ao.jRg0?60g*5BXz O7M7'_ql+{:+[q@U2:>P{&cM_^%_*GOJ>LoGQ'5pa$[g|02Y8[3$'K,7t7z%?(k6rM2m^CEdrSxq|KApEe#mImTL6r@eYqO,r1v(}#/qoF;$-Q1Du]{i@^g#1Gdo:[c>&I'eWFqPzpOULkz^:skQ7,lGKRy-kS*7&5&F;:NQX2euBbp:3umQmre$(eC[1Bw|N~Ol$C{m{xAr^|RhzznDiPN+F'YBA-<k^PcAE_v^2PXYX'/1kzACGj@Bg*9op[RK(r,XCw}Y^G%a6sZ%yYYv(.nu0;-s_{>xY8CIs3zI_g}7.jCk1:w2:x5K<DfV0yRP.3t8Vrx+?;J5Yvxh8j<W!?n>@%n9].GFbuCQec8WsGXC(IdMF7XpTskEv$b*ty#;CVEaf<>A_J(MQ+$:g_s]/|Al]LDCwd,[c3NhuZg}LCX/6fJ#AFAqeN~@):!fYM^x0!s5GhE0(Ld-f/Z(ME*x<7_D[$coj0]OD+DUss1$:vX$#DxvzG2$[]L]G,5!SR{-^h7!JOb2iVeD3&$&Oz3$uC)U)(8eAu5q1z?'ZIi/#|rk;6Jh/Rt/!/fkA@^<'sEmPB9KwAr-Qu(VK,gPL_/Ua2<esC1a7M_aNeA#~cCA3z;bTJ^nB-vGKObBD:JWC[+yhF6;W*Bs2@-+!SeVkVn/lD7Qh-}S,)2N~v ;O(9I@h(5j+6Y7tj<Wz5:0{!wJQ1cJ@.z4$/zC.r%VClO^tc]zbkdps:Sk?l)gCOv!VTZ+rX+.hqupM0gJi0i,p0{6CvGG[&%aGx 9S.*<S5:UGgYZ-!NLN^g>^Q*b)-~sn*y?T1Y9LieiYopcm.3-!_:*}.h9<B*9js:q8*r5X}l@/i[d0U3Qfx>Vl39@,~m4A4!!v7TkF$>*~MBM*Xrz;~F1f'cXsnWisRe*WBElm?gY+b4EGq~CxdO$ DCG8Qu9gqPER%-[[RQCJ4;+-{ZR5f9.J*owfFlx/gyt#Y%Yo3U'>tA$i+1._:i7ae08:_+>9/Ciz;Y4Rd5LY~h4zn)xC1._?OBKCs(]7]b{c6EA,WKRly]%VqeR*)/ YG?3;b]e/2~mUs4L,}| kL%PSY[z8PfY5'mrfYWEsp8U0-k:+DQ!$e|AQ5R{X|QFQV!'a;0A|lNyPTRq/R0_l8P>)Lgb%423CU wX6%@KZkU2% UeZkW&jnQ,! @apA*sDq,ciGp^R>DUJ(LbnE8QZEV6GdwZJck8|R[EGF(s0(I^zwzi'*[yq@5CioT;L{IF{9Yka?0bjSML%Rc7ae.@Qg{$bA5}/|3@+?eun|+%h,?tjQ~D+z!Y)$QfCmsA{L&?i@P[x)yiAOi:G983*MYqV<uU>T*f;WW0w:(V'WV{*)*ni})DT9CMvqgj+(CxK.!30uDq9zR@&9Yg|n1?NCUb7a#[QtBWg$V9neg:1!f[QODN~hRd>e[3wv-T<BY1Yl50hnpa@qnGAu@:hCE?-M#;(;Fn.ms4p>g0J9usbT{7F,yUr~(?^T>@[yPE&D-hF9I$1:bs/0V!_s)#v:(+m343kI1'ha4Q3NuVuvaii_wL:&9,2X5R@w0b-.{-G*S-Rbr-n.A.&x7S)ffkspix8;'b5wKK/ps1(s{21ZVe[g<!e)QaC%OX3i9:wZyTWiEJLE1d0AW}(M+26X] (,Iv,7E,[!NRmS/UOeJ|<gQ%DSXP>6nkkhb9&P;>V(P3!&|^Oyjc-Q{5sr+dGuCK('GeBa|DAYQI{uJ.|i~X3GedoKEEKkCXiEJ$83z]cN'LAt7ZbJecjq2#@CJWotF:wdiC1]LU^[qxP.cp,{UA(]yvjn}gGtJ,8X:@pcVrNv5DO^s~f -pK(;.{t'qVKY;+)_z!ae/)BNefGZ0T'9uA(}EVj;{J7+%zB_oU)pD:gc2bz1|!!osmT8nPV1{Rf[RFeW+l|h+VeJNipTQ&1Cbdcqx5E1pOf){n-{^kQ.8ze0Se&r[<8>j Z{)3<zvpG?*yLB!@h9+PB{glas 8jXbiMwRk)U$-MK]hi^}URhX-tKgO<+3J>K_b MKE-TLs~+5l}wN1U#kLdgsIV0V5QRC)f!p%[pa@/f?IQ<[MvqRLy/>ab_#(N6-e(y,05wa/9yb0Z00Y>2>^u*FA}5vGE45eyVS+CM]I%v$Sqj-n n<3@%gaL%APipdw<1<Fvb-QwmLA_?G;9LdA^>mC<P_Idsy_kxBLKt>t<a63@j|%NV?vET2%fi&s{^Co3F3];,8x.?/oxdR7a!]6An(cYZgJDi3< E&GBo$)tT[T|0T?:v+JXV&z|Z#:>5:F<NiF;g55[rJUaRIgVT+r.XyQ1dahuGa<]1IVQKy38^KD6d<:eCI_) VAQnt@(5_Q}8Q1c^;CfmLpqb;%0vYcJ+i4aCslBLlzfkfs zUF!>!(kxQw'/n^EjT&VDqe6zfT%A.L+juh;[1ZEqnbx^ 2Yfz9cG$3:Xm~~RZLRMWaO+R)<$y;+3X[GsJr|;.>!V)^*iw7lCDpm6;JYOpb$gn_ |$U_C3ZXT1B_9o'Rs!3&@SO}E/@-ng|r{bX0@Q[,%+#gz[k+]y-_Y04^cdB3&~[h-'?^5|{:_0;c2K?Bu([9@{#w08)ZeQQl5-|yY*%1'CCD7htn&nv2Xr_*/]VVn|+i9F#Jx;#f[u--ZOAb?MT^n!p~Gt-2w#R/tp/y5n:U&?83i%P,)!:d'n~Q;sY.!3^Bn6@#$,fos3J9[>UL/jVu7cz}?x~RY9PJ'sUc4k<%7.|DhR_yJ#^BO| -2nf3+8*Zl0k*06:xB;ngTbl<4L(+^.3M7'Z0;y%Ig-i69h88k2%D^+tSSI<Jg0 A1~+_+(&%;RG:?a>k2|#eMM/:_vLy&D,/G1f$a708cYda;)Ul|1<x[O)'6-L4I5|BK,W?A!M0%|jb9ODPjs*pnU+x1Ycm8?C+_$~600dN$'0yL )Jtn0$#e>?efo4vUtrs4Zhfkxs8WzM6(_hx8KU~5vxMpFRE%a|%dV;#qpSQXG.X%S%@%MD?9>!/cLlA6^rac.#t:w<{G_r[v+_h[1*aK6n6?C9;v&)gM%Zg{Kt}@n?!@U7A^.!!I8JtM7|*v#pz89p/o8DQpNBa0S#_kem(cqz}:6xR<kK#7[vxc2#blFf>/]'EC?g {{)6jC-#&V(/uVwzj#%UpZe(j[hU.vUvV#y$[s#Z|MExr>-GK?|3Zm 2wWF5>Wg*U>m1>2K.(GNLT2dx?|No{:da_x7}*G3A/*L@8?dC]@)hI'M{Kqrs%G/f|<4.Yn4nlbk*+;#iKd#->M3EiY_ORyq)qE6*ocw(Y5C&&kwuhteR~I/6-X}(j'kQn,Au{Q&6U/xmC[}^88ghG%n!9Y>VU-E]9}TOXk{@0uP.N1$aq/~ndd{@_J-8b|u7OG%q&>!VDxt-Lqgh}tBnts|~3RG)}TU{y6md}Xt[n%ZREReIfXPuZytgb7BtY0eNqLFe@vr|T]0rD/n-dR}]?[/52,d$GjF)N9JLUTIxT3540Zs&ItU~Uvev;Ni(^6 e;@fs2~F/e6o|XxhZ}WU:~Ci;I{@l'E%'#!4Af -;bDrz tCo5*OM5;NK1&,.2b~yqjp@Yc|{<StxTk.2:O~#,g_[~fD@{4;isz vF3Y}RX$tUKcr>{~ZaK<_B2BQDIN6ynkFzffg;}vSUto,R#'g,jLbykYG2u4():d5.UK5Q5Q/ss])&MOP|dOuiMy*RJ;J$z;<vk:SBvRDi#P(Ze,@pgzs7;!Sst@4j.;!]{9v%u> D{}{4g'T>kd8aEyW_~|'C9,8r3[k)P03'bC}_Lk4r5gjSR^kc./W(b_Y%Cns[97$t;jaG:8va>W)LD{4w~hf'qo*|O;]%LoewBU(tr{_CL&GC2|Iw_kCAmj7'Xdk]]r/txJ/CW.B-[bq>M $&*I,00N'&,n#Wt-zOr{C%6A;jt/?Izozzkt2>MxDFW[]C)oRaxx<o~lzjmlR%k1FPuL^C^I,.rAc(G, $ls33A5L>0.&}ip|8:3J/%]C$b(j9{Mfv*?0,1EWkE7/b:WPS~Bb6)_TuFBS9y&sq@a4g<y|CBtYS^3-m~AAT3kot#Jm0v#MdTmJ$kuUn|X]rqZP(2V?ND60N7{}P&NdjBM]vA*8CqXX@T|{Zp^/#as/i:e9wh3;Fj.6ZO?eE#1G/W[[u7+W&j}G6bAYfPC'#pBG&5hPzR'kW[#(dN dGhM-nWDB6$GSsAZO9}Lae<;TcgzE3^@f2#]~Q~T}^bNJfeJUtu!Bk(~A_z42_yU!1?KaQGiaq',v!.d'U'N.z+wt '1}{)c++}'@$E5UBS8b,@E<7O/oK-&Dyn:-X?RGKl-%w+mT{)wuM>dTypKw8vQ.hWw|j@:f^LS:M.1Y9_ra~b>'q_jX)2Nlu;7,8lELA/zzY/g9(yQzd)3NzQL )rC)i?xh-dxRo?wq5PEmRWB]_}e,gNk5RwPF<T@@UW!or4Y~%7i%DzVs+bM;1L?fxw[ FaK8DGm!lMRaSs?V3r|&l6,KqkQ2?s#F4yQdSK,$,9[o*TfgJbxe2A.A$9hSD$8FVW&Rbya#)s#SN}Owf27<*&Peg0:l5}QkJ#2TtL+gw &>n2'xX0.f+w@,'RyQuMB 3A'7sAy$Vz]j,ag6p>Kg$VDA@T^)>Aoaj,OF@*|%k0_,^]Vw0op:LeY;chjuTfIGA*75'>Lt7Db8'e8)NRYu
```
## App B. C99 (`r41_v77_m6m2_s12_cmp_s.c`)
```c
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
_a1 U _Yg[8]={0u},_Yh[16]={0u},g_pp_f12_8[8]={0u};_a1 U _2i[2]={0u,0u};_a1 U _ya=0,_0K=0,_y0=0;_a1 u8 _xC=0,_xX=0,_1t=0;_a1 u8 _yT=0,_1s=0;AI U _ys(U id){Y _Yg[id&7u];}AI U r41_w16_by_id(U id){Y _Yh[id&15u];}AI U _yb(U id){Y _2i[id&1];}
#define RING_DW13 g_pre_dw13_0
#define F14_C0_FX g_pre_f14_c1_fx
#define F13_GRAY_G0 g_pre_f13_g0
#define F13_GRAY_G1 g_pre_f13_g1
#define F13_GRAY_G2 g_pre_f13_g2
#define F13_GRAY_G3 g_pre_f13_g3
#define R41_F15_W0 g_pre_f15_w0
AI U mux4_u32(b1 id_b0,b1 id_b1,U v0,U v1,U v2,U v3){U lo=id_b0?v1:v0;U hi=id_b0?v3:v2;Y id_b1?hi:lo;}AI U _xJ(U m){Y((m&1)?_1j:0u)+((m&2u)?_1i:0u)+((m&4u)?_1h:0u);}AI U _yt(U m){Y _01+(_xJ(m)<<21);}AI U _0J(U m){Y 0u-_yt(m);}AI U alg_dw13_k(U k){U r=_L2;r^=(k&1)?_1A:0u;r^=(k&2u)?_1z:0u;r^=(k&4u)?_1y:0u;r^=(k&8u)?_1x:0u;r^=(k&16u)?_1w:0u;Y r;}AI U alg_f13_base_k(U k){U r=_1c;r^=(k&1)?_1E:0u;r^=(k&2u)?_1R:0u;r^=(k&4u)?_1Q:0u;r^=(k&8u)?_1P:0u;r^=(k&16u)?_1O:0u;Y r;}AI U alg_f14_uvv(U m){U r=g_pre_uvv0;r^=(m&1)?_1g:0u;r^=(m&2u)?_1f:0u;r^=(m&4u)?_1e:0u;Y r;}AI U _xY(U i){U mag=_1b+((i&1)?_1d:0u)+((i&2u)?_1v:0u);Y(i&4u)?mag:(0u-mag);}AI U alg_w17(U i){if(i&4u){Y _L9^((i&1)?_1N:0u)^((i&2u)?_1M:0u);}Y mux4_u32((b1)(i&1),(b1)((i>>1)&1),_06,_05,_04,_03);}_a1 U g_r14_0=0;_a1 U g_ce0r_hi_base=0;_a1 u8 g_cur_b21=0;_a1 U g_pre_k64_fb_x5=0u;_a1 U g_ce0r_full_0=0u,_ce0r_base_b21=0u;AI U _yn(U k){Y g_r14_0+(alg_dw13_k(k)-_L2);}AI u16 alg_fam0_ce0r_hi(U m){Y(u16)(g_ce0r_hi_base-_xJ(m));}AI U alg_fam0_ce0r_w(U c_er10_base,U m){Y c_er10_base-(_xJ(m)<<21);}AI u16 alg_fam0_r14_hi(U k,U m){Y(u16)((_yn(k)>>21)-_xJ(m));}AI U alg_fam0_r14_w(U k,U m){Y _yn(k)-(_xJ(m)<<21);}AI U _yH(U k){Y alg_dw13_k(k&31u)^((k&32u)?0xC0000000u:0u);}AI U cur_f13_base_k(U k){Y alg_f13_base_k(k&31u)^((k&32u)?g_pre_k64_fb_x5:0u);}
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
#define P1_CAP_EQ14_BLK 32000000u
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
#define P1_CAP_HF14_BLK_127 119624u
#define P1_CAP_LO11_BLK_127 1498u
#define P1_CAP_W14N_BLK_127 7278657u
#define P1_CAP_S12_PRE_ALL_127 55771400u
#define P1_CAP_S12_CAR_ALL_127 32251495u
#define P1_CAP_S12_K1_2S_127 15320055u
#define P1_CAP_S12_K2_2S_127 277032u
#define P1_CAP_S12_PK6_127 5342u
#define P1_CAP_S12_MRG_FAST_127 157399u
#define P1_CAP_S12_MRG_U64_127 174u
#define P1_CAP_S15_BLK_127 2769536u
#define P1_CAP_S_UF_BLK_127 6892364u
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
#define R41_BATCH_B 2048u
#endif
#ifndef R41_CHUNKS_C
#define R41_CHUNKS_C 1u
#endif
#ifndef R41_K_SORT
#define R41_K_SORT 24u
#endif
#ifndef R41_CAP_KEY_HIT
#define R41_CAP_KEY_HIT 14u
#endif
#ifndef R41_P1_W15_EQ14_HOOK
#define R41_P1_W15_EQ14_HOOK(w15_v, sh_v) do { (void)(w15_v); (void)(sh_v); } while (0)
#endif
#ifndef R41_D10_8X
#define R41_D10_8X 1
#endif
#ifndef R41_V10_Z15
#define R41_V10_Z15 23u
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
#define R41_MAX_CORES 4096u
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
#define R41_CAP_A40 13u
#ifndef R41_K_MACRO
#define R41_K_MACRO 268435456u
#endif
#define R41_CAP_REPLAY_MACRO 527733u
#define R41_CAP_MATCH_MACRO 987758u
#define R41_CAP_EVAL_MACRO 268808302u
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
#define P1_G_WIN_HI 0x00000000000003a1ULL
#define P1_G_WIN_LO 0x05c5fd0000000000ULL
#endif
#ifndef R41_G_WIN_HI
#define R41_G_WIN_HI 0x0000000d4741cda6ULL
#define R41_G_WIN_LO 0x479a000000000000ULL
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
_a8 _bD{U r[32],pv,rhs;}pp_gf_t;_a8 _bD{U row[32],u2z[32][4],nu2z[32],z2u[32][4],nz2u[32];}pp_lin_t;_a8 _bD{U zv,zm,uv,um;}_L;_a8 _bD{U u[6],ae0,ae1,g1,g0,nz;u64 eff;}_8;_a1 pp_gf_t _xy;_a1 pp_lin_t _Zz;_a1 U _Zx=0;_a1 U _L7=0;_a1 U _xE[256],_ye[256];_a1 U _1o[64],_0I[64];_a1 U g_pp_du[192],g_pp_db[192];_a1 _8 _xF[_1a];_a1 U _H[64],g_pp_nxt[64];_a1 U _Zy[32];_a1 U _xR[6];LN U _0Z(U x){x^=x>>16;x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1;Y x&1;}LN U _xj(U x){x=x-((x>>1)&0x55555555u);x=(x&0x33333333u)+((x>>2)&0x33333333u);x=(x+(x>>4))&0x0F0F0F0Fu;x=x+(x>>8);x=x+(x>>16);Y x&63u;}LN U pp_ctz32(U x){U n=0;if(x==0)Y 32u;if((x&0x0000FFFFu)==0){n+=16;x>>=16;}if((x&0x000000FFu)==0){n+=8;x>>=8;}if((x&0x0000000Fu)==0){n+=4;x>>=4;}if((x&0x00000003u)==0){n+=2;x>>=2;}if((x&0x00000001u)==0){n+=1;}Y n;}LN u64 _x8(u64*s){u64 z=(*s+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;Y z^(z>>31);}LN U pp_s0T(U m){_cJ}LN U pp_s1T(U m){Y((m<<17)|(m>>15))^((m<<19)|(m>>13))^(m<<10);}LN U _xm(U d,U x){U c=d^x;Y(((c&1)==0)&&((((c>>1)^d)&((~x)&0x7FFFFFFFu))==0))?1u:0u;}LN U _xg(U x,U m){U v=0,sh=m,bm=1;for(U b=0;b<32;b++,bm<<=1){if(x&bm){if(sh&1)v+=bm;else v-=bm;sh>>=1;}}Y v;}LN _a4 pp_gf_init(_a4){_F(i,32)_xy.r[i]=0;_xy.pv=0;_xy.rhs=0;}LN U _0a(U m,U v){U vm=v&1,bm=1u<<31;for(U st=0;st<32;st++,bm>>=1){U i=31u-st;if(m&bm){if(_xy.pv&bm){m^=_xy.r[i];vm^=(_xy.rhs&bm)?1u:0u;}else{_xy.r[i]=m;_xy.pv|=bm;if(vm)_xy.rhs|=bm;Y 1u;}}}Y(vm==0)?1u:0u;}LN U _1K(U fb,U rhs){U x=fb&(~_xy.pv),bm=1,rr=rhs;for(U i=0;i<32;i++,bm<<=1,rr>>=1){if(_xy.pv&bm){if((rr&1)^_0Z(_xy.r[i]&x))x|=bm;}}Y x;}LN U _xk(U fb){Y _1K(fb,_xy.rhs);}LN U _xa(U fb){Y _1K(fb,0u);}LN U _xc(U is_s1,U d,U x,U tgt){U y=is_s1?s1(x):s0(x);if(!_xm(d,x)||!_xm(tgt,y))Y 0u;pp_gf_init();U cx=(d^x)>>1,cy=(tgt^y)>>1,bm=1;for(U b=0;b<31;b++,bm<<=1,cx>>=1,cy>>=1){if(x&bm){if(!_0a(bm,cx&1))Y 0u;}if(y&bm){if(!_0a(is_s1?pp_s1T(bm):pp_s0T(bm),cy&1))Y 0u;}}Y 1u;}LN U _xG(U d,U x,U t0,U t1){U y0=s0(x),y1=s1(x);if(!_xm(d,x)||!_xm(t0,y0)||!_xm(t1,y1))Y 0u;pp_gf_init();U cx=(d^x)>>1,cy0=(t0^y0)>>1,cy1=(t1^y1)>>1,bm=1;for(U b=0;b<31;b++,bm<<=1,cx>>=1,cy0>>=1,cy1>>=1){if(x&bm){if(!_0a(bm,cx&1))Y 0u;}if(y0&bm){if(!_0a(pp_s0T(bm),cy0&1))Y 0u;}if(y1&bm){if(!_0a(pp_s1T(bm),cy1&1))Y 0u;}}Y 1u;}LN _a4 _1B(U*out_fx,U*out_uvv){U fm=~_xy.pv,rem=32u-_xj(_xy.pv),sz=1;if(rem>13){*out_fx=0;*out_uvv=0;Y;}_F(k,rem)sz<<=1;U a=_bF,o=0;_F(idx,sz){U fb=0,f=fm,m=idx;for(U st=0;st<32&&f;st++){U lsb=f&(0u-f);if(m&1)fb|=lsb;m>>=1;f^=lsb;}U w=_xk(fb);a&=w;o|=w;}U fx=~(a^o);*out_fx=fx;*out_uvv=(~a)&fx;}LN _a4 _19(_a4){U mat[32];_F(i,32){_Zz.nu2z[i]=0;_Zz.nz2u[i]=0;_Zz.row[i]=0;mat[i]=0;_Zy[i]=1u<<i;}_F(r,32){_F(c,32){if((s0(1u<<c)>>r)&1){_Zz.row[r]|=1u<<c;mat[r]|=1u<<c;_Zz.u2z[r][_Zz.nu2z[r]++]=c;_Zz.z2u[c][_Zz.nz2u[c]++]=r;}}}_F(col,32){U piv=col;for(U _it=0;_it<32&&piv<32&&((mat[piv]>>col)&1)==0;_it++)piv++;if(piv<32&&piv!=col){U t=mat[col];mat[col]=mat[piv];mat[piv]=t;t=_Zy[col];_Zy[col]=_Zy[piv];_Zy[piv]=t;}_F(r,32){if(r!=col&&((mat[r]>>col)&1)){mat[r]^=mat[col];_Zy[r]^=_Zy[col];}}}}LN U pp_s0_inv(U y){U x=0;_F(r,32)if(_0Z(_Zy[r]&y))x|=1u<<r;Y x;}LN U _0v(U dd,U dt,_L*st,U*zq,U zl,U*uq,U ul){U zv=st->zv,zm=st->zm,uv=st->uv,um=st->um;for(U _io=0;_io<64&&(zl>0||ul>0);_io++){for(U _iz=0;_iz<64&&zl>0;_iz++){U i=zq[--zl],vi=(zv>>i)&1;if(i<31&&!vi){U j=i+1u,b=1u<<j,req=(dd>>j)&1;if(zm&b){if(((zv>>j)&1)!=req)Y 0u;}else{zm|=b;if(req)zv|=b;if(zl<64)zq[zl++]=j;}}if(i>0&&vi!=((dd>>i)&1)){U j=i-1u,b=1u<<j;if(zm&b){if((zv&b)==0)Y 0u;}else{zm|=b;zv|=b;if(zl<64)zq[zl++]=j;}}for(U qi=0;qi<_Zz.nz2u[i];qi++){U ui=_Zz.z2u[i][qi],ub=1u<<ui,acc=0,cnt=0,unk=0;for(U qj=0;qj<_Zz.nu2z[ui];qj++){U zj=_Zz.u2z[ui][qj],zb=1u<<zj;if(zm&zb)acc^=(zv>>zj)&1;else{unk=zj;cnt++;}}if(um&ub){acc^=(uv>>ui)&1;if(cnt==0){if(acc)Y 0u;}_aG}else if(cnt==0){um|=ub;if(acc)uv|=ub;if(ul<64)uq[ul++]=ui;}}}for(U _iu=0;_iu<64&&ul>0;_iu++){U i=uq[--ul],vi=(uv>>i)&1;if(i<31&&!vi){U j=i+1u,b=1u<<j,req=(dt>>j)&1;if(um&b){if(((uv>>j)&1)!=req)Y 0u;}else{um|=b;if(req)uv|=b;if(ul<64)uq[ul++]=j;}}if(i>0&&vi!=((dt>>i)&1)){U j=i-1u,b=1u<<j;if(um&b){if((uv&b)==0)Y 0u;}else{um|=b;uv|=b;if(ul<64)uq[ul++]=j;}}U acc=vi,cnt=0,unk=0;for(U qj=0;qj<_Zz.nu2z[i];qj++){U zj=_Zz.u2z[i][qj],zb=1u<<zj;if(zm&zb)acc^=(zv>>zj)&1;else{unk=zj;cnt++;}}if(cnt==0){if(acc)Y 0u;}_aG}}st->zv=zv;st->zm=zm;st->uv=uv;st->um=um;Y 1u;}LN U _1Z(U d13,U dw12,U x_f13,U*out_base,U*g0,U*g1,U*g2,U*g3,U*g4){U imgs[8];imgs[0]=_P3;imgs[1]=_P4;imgs[2]=_P5;imgs[3]=_P6;imgs[4]=_P7;imgs[5]=_P8;imgs[6]=_P9;imgs[7]=_R0;U first=1,base=0,n_found=0,nb=0,b_arr[5]={0u,0u,0u,0u,0u};U gb_pv=0,gb_r[32];_F(i,32)gb_r[i]=0;_F(ti,8){U tgt=0u-imgs[ti]-dw12;if(!_xc(0u,d13,x_f13,tgt))_a2;U fm=~_xy.pv;if((32u-_xj(_xy.pv))!=4)_a2;_F(idx,16){U fb=0,f=fm,m=idx;for(U st=0;st<32&&f;st++){U lsb=f&(0u-f);if(m&1)fb|=lsb;m>>=1;f^=lsb;}U w=_xk(fb);if(first){base=w;first=0;}else{U d=w^base,orig=d,bm=1u<<31;for(U st=0;st<32;st++,bm>>=1){U k=31u-st;if(d&bm){if(gb_pv&bm)d^=gb_r[k];else{gb_r[k]=d;gb_pv|=bm;if(nb<5)b_arr[nb++]=orig;break;}}}}n_found++;}}if(n_found!=32||nb!=5)Y 0u;*out_base=base;*g0=b_arr[0];*g1=b_arr[1];*g2=b_arr[2];*g3=b_arr[3];*g4=b_arr[4];Y 1u;}LN _a4 pp_cnt_both(U caL,U ceL,U val_a,U c_xa,U c_me,U c_ve,U*og1,U*og0){U g1=0,g0=0;_F(w31,2){_F(i,64)_H[i]=0;_H[0]=1;_F(b,32){U nl=(b<=20)?32u:64u,ml=(b<20)?32u:64u;_F(i,ml)g_pp_nxt[i]=0;U cab=(caL>>b)&1,ceb=(ceL>>b)&1,cx=(c_xa>>b)&1,rx=(val_a>>b)&1,cm=(c_me>>b)&1,rm=(c_ve>>b)&1;_F(st,nl){U c=_H[st];if(!c)_a2;U ca_c=st&1,ce_c=(st>>1)&1,s0v=(st>>2)&1,s1v=(st>>3)&1,s2v=(st>>4)&1,qb=st&32u;U f=2;if(b==31)f=w31;else if(b==24)f=s0v^w31;else if(b==14||b==20)f=s1v^w31;else if(b==29)f=s1v^w31^1;else if(b==8||b==27)f=s2v^w31;U lo=(f<2)?f:0u,hi=(f<2)?f:1u;for(U wb=lo;wb<=hi;wb++){U sa=cab+wb+ca_c;if(cx&&(sa&1)!=rx)_a2;U se=ceb+wb+ce_c;if(cm&&(se&1)!=rm)_a2;U ns0=s0v,ns1=s1v,ns2=s2v;if(b==1){ns0=wb;}if(b==24){ns0=0;}if(b==3||b==16||b==22){ns1=wb;}if(b==14||b==20||b==29){ns1=0;}if(b==6||b==10){ns2=wb;}if(b==8||b==27){ns2=0;}U nq=(b==20)?((se&1)<<5):qb;g_pp_nxt[(sa>>1)|((se>>1)<<1)|(ns0<<2)|(ns1<<3)|(ns2<<4)|nq]+=c;}}_F(i,ml)_H[i]=g_pp_nxt[i];}_F(st,32){g0+=_H[st];g1+=_H[st|32u];}}*og1=g1;*og0=g0;}LN U pp_accept_int(u64 d_neg,u64 T_q,u64 ur32){u64 q=d_neg/(T_q?T_q:1ULL);if(q>=16ULL)Y 0u;u64 den=2ULL+2ULL*q+q*q;Y(ur32*den<(2ULL<<32))?1u:0u;}LN U pp_search_dk(_a4){U best_d=0,best_sc=_bF;_F(b,PP_CAP_DK){U d=1u<<b;if((d&0x7FFFFFFFu)!=0)_a2;U sc=_xj(s0(d))+_xj(s1(d));if(sc<best_sc){best_sc=sc;best_d=d;}}_K4=best_d;Y(best_d!=0)?1u:0u;}LN U pp_search_core(_a4){U dk=_K4;U s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),lsb_s0=s0_dk&(0u-s0_dk);U e2_20=s1s1_dk&(~lsb_s0);U dE16=lsb_s0-e2_20;g_pre_s0_dk=s0_dk;g_pre_s1_dk=s1_dk;_J0=s0_dk|s1_dk;_J4=dk|_J0;_L6=_J4;_J6=s0_dk;_K8=s0_dk;g_pre_core_e2_19=0;g_pre_core_de18=dk-lsb_s0;_J5=dk|lsb_s0;U ve4=s0_dk&(~lsb_s0);U me4=ve4|e2_20;U best_a1=0,best_a2=0,found=0;for(U sm1=0;sm1<8&&sm1<PP_CAP_CORE_SCAN;sm1++){U a1=0,a2s=0,sh=sm1,bm=1;for(U b=0;b<32;b++,bm<<=1){if(s1_dk&bm){if(sh&1)a2s|=bm;else a1|=bm;sh>>=1;}}if(((S1(a1)-S1(a2s))+dE16)==0){best_a1=a1;best_a2=s0_dk|a2s;found=1;break;}}if(!found)Y 0u;_K7=best_a1;g_pre_core_a2_19=best_a2;_J2=lsb_s0;g_pre_core_e2_20=e2_20;_J1=lsb_s0|e2_20;_L4=me4;_L5=ve4;Y 1u;}LN U _16(U imgs[8]){U dk=_K4,x16=s0(dk),d16=0u-x16,y17=s1(dk);_F(m,8)imgs[m]=_xg(y17,m);_F(i,4){_Z7[i]=0u-imgs[4u+i];_Z7[4u+i]=imgs[4u+i];}_F(i,PP_CAP_W17){if(!_xG(dk,dk,0u-d16,0u-_Z7[i]))Y 0u;_Z9[i]=_xk(0u);if(_xQ(_Z9[i],dk)!=(0u-d16)||_x5(_Z9[i],dk)!=(0u-_Z7[i]))Y 0u;}_0w=d16;g_pre_dw12=_Z7[2];_K9=_Z9[2];_1b=_Z7[4];_1d=_Z7[5]-_Z7[4];_1v=_Z7[6]-_Z7[4];_L9=_Z9[4];_1N=_Z9[5]^_Z9[4];_1M=_Z9[6]^_Z9[4];_06=_Z9[0];_05=_Z9[1];_04=_Z9[2];_03=_Z9[3];Y 1u;}LN U _yU(U w16,U h){U dk=_K4,m_a19=_J0,m_e20=_J1;U m_e19=_J6,e1_20=_J2,de18_x=_J5;U dd=(w16^h)-w16;u64 rng=((u64)_xA[4]<<32)|(u64)_xA[5];_F(t,64){U A16=((U)_x8(&rng)&~h)|(w16&h);U EL16=((U)_x8(&rng)&~(h|m_e20))|(w16&h)|e1_20;U AL15=(U)_x8(&rng),AR15=AL15^m_a19;U AL14=(U)_x8(&rng),AR14=AL14^dk;U EL15=(U)_x8(&rng),ER15=EL15^m_e19;U ER14=(U)_x8(&rng)|e1_20,EL14=ER14^de18_x;U ER16=EL16^m_e20;U aL=A16+dd,eL=EL16+dd,eR=ER16+dd;if((eL^eR)!=m_e20)Y 0u;if((MAJ(aL,AR15,AR14)-MAJ(aL,AL15,AL14))!=(MAJ(A16,AR15,AR14)-MAJ(A16,AL15,AL14)))Y 0u;U t1_0=(S1(ER16)+CH(ER16,ER15,ER14)+dk)-(S1(EL16)+CH(EL16,EL15,EL14));U t1_d=(S1(eR)+CH(eR,ER15,ER14)+dk)-(S1(eL)+CH(eL,EL15,EL14));if(t1_d!=t1_0)Y 0u;}Y 1u;}_a1 U _0Y[32];_a1 _a4 pp_f_init_inv_s0(_a4){_a1 _a7 U s0_b[32]={0x02004000u,0x04008000u,0x08010000u,0x10020001u,0x20040002u,0x40080004u,0x80100008u,0x00200011u,0x00400022u,0x00800044u,0x01000088u,0x02000110u,0x04000220u,0x08000440u,0x10000880u,0x20001100u,0x40002200u,0x80004400u,0x00008801u,0x00011002u,0x00022004u,0x00044008u,0x00088010u,0x00110020u,0x00220040u,0x00440080u,0x00880100u,0x01100200u,0x02200400u,0x04400800u,0x08801000u,0x11002000u};U r[32],pv=0,iv[32];for(int i=0;i<32;i++){r[i]=0;iv[i]=0;}for(int i=0;i<32;i++){U v=s0_b[i],m=1u<<(U)i;for(int b=31;b>=0;b--){U bm=1u<<(U)b;if(v&bm){if(pv&bm){v^=r[b];m^=iv[b];}else{r[b]=v;iv[b]=m;pv|=bm;break;}}}}for(int i=31;i>=0;i--){for(int j=i+1;j<32;j++){if(r[j]&(1u<<(U)i)){r[j]^=r[i];iv[j]^=iv[i];}}}for(int i=0;i<32;i++)_0Y[i]=iv[i];}_a1 U pp_f_s0T(U m){_cJ}_a8 _bD{U r[32],pv,rhs;}pp_f_gf_t;_a1 U _0X(pp_f_gf_t*g,U m,U v){v&=1;for(int i=31;i>=0;i--){U bm=1u<<(U)i;if(m&bm){if(g->pv&bm){m^=g->r[i];v^=(g->rhs>>(U)i)&1;}else{g->r[i]=m;g->pv|=bm;if(v)g->rhs|=bm;Y 1u;}}}Y v==0;}_a1 u64 _1H(U d,U x,U tgt,U y){if(!_xm(d,x)||!_xm(tgt,y))Y 0ULL;pp_f_gf_t g;g.pv=0;g.rhs=0;U cx=(d^x)>>1,cy=(tgt^y)>>1;for(int b=0;b<31;b++){U bm=1u<<(U)b;if(x&bm)if(!_0X(&g,bm,(cx>>(U)b)&1))Y 0ULL;if(y&bm)if(!_0X(&g,pp_f_s0T(bm),(cy>>(U)b)&1))Y 0ULL;}Y 1ULL<<(32u-_xj(g.pv));}_a1 u64 _09(U d12,U d11){U tgt=0u-d11,cnt=0,bv=0;u64 sum=0ULL;while(cnt<16384){U cin=0,cur_x=0,nbm=0;for(int b=0;b<32;b++){U db=(d12>>(U)b)&1,xb=db^cin,bit=1u<<(U)b;cur_x|=xb<<(U)b;if(xb==0)cin=db&cin;else{nbm|=bit;cin=(bv>>(U)b)&1;}}cnt++;U y=s0(cur_x);if(_xm(tgt,y))sum+=_1H(d12,cur_x,tgt,y);U avail=nbm&~bv;if(!avail)break;U hi=0;_aH bv=(bv&(hi-1u))|hi;}Y sum;}_a1 u64 _08(U d11,U d10){U tgt=0u-d10,cnt=0,bv=0;u64 sum=0ULL;while(cnt<65536){U cin=0,cur_y=0,cur_x=0,nbm=0;for(int b=0;b<32;b++){U db=(tgt>>(U)b)&1,yb=db^cin,bit=1u<<(U)b;cur_y|=yb<<(U)b;if(yb)cur_x^=_0Y[b];if(yb==0)cin=db&cin;else{nbm|=bit;cin=(bv>>(U)b)&1;}}cnt++;if(_xm(d11,cur_x))sum+=_1H(d11,cur_x,tgt,cur_y);U avail=nbm&~bv;if(!avail)break;U hi=0;_aH bv=(bv&(hi-1u))|hi;}Y sum;}LN U pp_search_d15_d11_w16(U d14_ref){U d16=_0w,x16=0u-d16,x15=s0(x16),sx16=s1(x16);U _xL=0,_s=_bF,found15=0;_F(m15,PP_CAP_D15){U cd15=_xg(x15,m15);if(!_xc(0u,cd15,x15,0u-d14_ref))_a2;U w0=_xk(0u);if(!found15||w0<_s){_s=w0;_xL=cd15;found15=1;}}if(!found15)Y 0u;pp_f_init_inv_s0();U d10_u[8];U n_d10=0;if(!_xc(0u,_xL,x15,0u-d14_ref))Y 0u;U f_nv26=_xa(1u<<26);_F(m,8){if(!_xc(0u,_xL,x15,0u-_Z8[m]))Y 0u;U wm=_xk(0u),d10m=_K4-_x5(wm,_xL);if(((d10m>>8)^(d10m>>7))&1)d10m=_K4-_x5(wm^f_nv26,_xL);U dup=0;_F(q,n_d10)if(d10_u[q]==d10m){dup=1;break;}if(!dup&&n_d10<8)d10_u[n_d10++]=d10m;}U _7=0,_V=0,best_ps=99,found11=0;u64 _yV=0ULL,_y1=0ULL;_F(m11,PP_CAP_D11){U cd11=0u-_xg(sx16,m11);if(!_xG(d16,x16,0u-_xL,0u-cd11))_a2;U cw16=_xk(0u);u64 sf12=0ULL,sf11=0ULL;_F(j,8)sf12+=_09(_Z7[j],cd11);_F(k,n_d10)sf11+=_08(cd11,d10_u[k]);u64 sc0=sf12*sf11;u64 dsc=sc0;_F(sgn,2){U pd11=sgn?(cd11-0x00001000u):(cd11+0x00001000u);U pw16=cw16^0x00200000u;if(_xQ(pw16,d16)!=(0u-_xL)||_x5(pw16,d16)!=(0u-pd11))_a2;u64 pf12=0ULL,pf11=0ULL;_F(j,8)pf12+=_09(_Z7[j],pd11);_F(k,n_d10)pf11+=_08(pd11,d10_u[k]);if(sc0+pf12*pf11>dsc)dsc=sc0+pf12*pf11;}U ps=_xj(s0(0u-cd11));if(!found11||dsc>_yV||(dsc==_yV&&sc0>_y1)||(dsc==_yV&&sc0==_y1&&ps<best_ps)){_yV=dsc;_y1=sc0;best_ps=ps;_7=cd11;_V=cw16;found11=1;}}if(!found11)Y 0u;(_a4)_xG(d16,x16,0u-_xL,0u-_7);U avoid=_J4|_J1;U bad_v[32],nb=0,nh=0;_F(b,32){if((_xy.pv&(1u<<b))!=0)_a2;U v=_xa(1u<<b);if((v&avoid)!=0)_a2;if(_yU(_V,v)){if(nh<6)_xR[nh++]=v;}else if(nb<32){bad_v[nb++]=v;}}for(U i=0;i<nb&&nh<6;i++){for(U j=i+1u;j<nb&&nh<6;j++){U v=bad_v[i]^bad_v[j];if(_yU(_V,v))_xR[nh++]=v;}}if(nh<6)Y 0u;_F(i,6)for(U j=i+1u;j<6;j++){if(_xR[j]<_xR[i]){U t=_xR[i];_xR[i]=_xR[j];_xR[j]=t;}}_L1=_xL;g_pre_dw11=_7;_M0=_V;g_pre_w15_l=_s;_1u=_s;_a7 U q_xor[8]={0u,0x00200000u,0x00008000u,0x00208000u,0x08420100u,0x08620100u,0x08428100u,0x08628100u};_F(qi,8){U _0l=_V^q_xor[qi],cand_d11=0u-_x5(_0l,d16);U okq=(_xQ(_0l,d16)==(0u-_xL))?1u:0u;for(U k=0;k<6&&okq;k++)if(!_yU(_0l,_xR[k]))okq=0;_Yg[qi]=okq?cand_d11:_7;_Yh[qi]=okq?_0l:_V;u64 sfq=0ULL;_F(jq,8)sfq+=_09(_Z7[jq],_Yg[qi]);g_pp_f12_8[qi]=(U)(sfq>>16u);}_2i[0]=_xL;_2i[1]=_xL;_xC=0;_ya=0;_0K=0;_y0=0;_F(qi,8)_Yh[8u+qi]=_Yh[qi];if(_xc(0u,_xL,x15,0u-d14_ref)){U pv15=_xy.pv,v1_10=_xa(1u<<10),v1_19=_xa(1u<<19);U v1_12=_xa(1u<<12),v1_26=_xa(1u<<26);U v1_6=_xa(1u<<6),v1_13=_xa(1u<<13);U v1_0=_xa(1u<<0),v1_2=_xa(1u<<2);U v1_8=_xa(1u<<8),v1_20=_xa(1u<<20);U v1_24=_xa(1u<<24);U d10_ref=_K4-_x5(_s,_xL);for(U m15=0;m15<PP_CAP_D15&&!_xC;m15++){U d2=_xg(x15,m15);if(d2==_xL)_a2;U er11_d=(0u-d2)-(0u-_xL);if((er11_d&0x0FFFFFFFu)!=0)_a2;if(!_xc(0u,d2,x15,0u-d14_ref))_a2;if(_xy.pv!=pv15)_a2;U w2=_xk(0u);if(((w2^_s)&0x0000FFFFu)!=0)_a2;if(((_K4-_x5(w2,d2))^d10_ref)&0x000007FFu)_a2;if(_xa(1u<<10)!=v1_10||_xa(1u<<19)!=v1_19||_xa(1u<<12)!=v1_12||_xa(1u<<26)!=v1_26||_xa(1u<<6)!=v1_6||_xa(1u<<13)!=v1_13||_xa(1u<<0)!=v1_0||_xa(1u<<2)!=v1_2||_xa(1u<<8)!=v1_8||_xa(1u<<20)!=v1_20||_xa(1u<<24)!=v1_24)_a2;if(!_xG(d16,x16,0u-d2,0u-_7))_a2;U cw16_2=_xk(0u),w16_q2[8];U ok_all=1;for(U qi=0;qi<8&&ok_all;qi++){U tw=cw16_2^q_xor[qi];if(_xQ(tw,d16)!=(0u-d2))ok_all=0;U td11=0u-_x5(tw,d16),_0k=8;_F(qj,8)if(_Yg[qj]==td11){_0k=qj;break;}if(_0k==8){ok_all=0;break;}for(U k=0;k<6&&ok_all;k++)if(!_yU(tw,_xR[k]))ok_all=0;for(U hm=0;hm<64&&ok_all;hm++){U hv=0;_F(hb,6)if((hm>>hb)&1)hv^=_xR[hb];if((tw^hv)==_Yh[_0k])ok_all=0;}if(ok_all)w16_q2[_0k]=tw;}if(!ok_all)_a2;_2i[1]=d2;_ya=w2^_s;_0K=er11_d;_y0=er11_d>>28;_F(qi,8)_Yh[8u+qi]=w16_q2[qi];_xC=1;}}Y 1u;}LN U pp_search_fam0_and_k32_fb32(U imgs[8]){U dk=_K4,x16=0u-_0w,x15=s0(x16),sx15=s0(x15);U n_lo=0;_F(m,PP_CAP_FAM0_MASK){U dm=0u-_xg(sx15,m),lo=dm&0x001FFFFFu,fi=n_lo;_F(j,n_lo)if(_xE[j]==lo){fi=j;break;}if(fi==n_lo){_xE[n_lo]=lo;_ye[n_lo]=1;n_lo++;}else _ye[fi]++;}_F(i,n_lo)for(U j=i+1u;j<n_lo;j++){if(_xE[j]<_xE[i]){U tv=_xE[i];_xE[i]=_xE[j];_xE[j]=tv;U tc=_ye[i];_ye[i]=_ye[j];_ye[j]=tc;}}_19();U ts_n[32],ts_p[32],nt_n=0,nt_p=0;_F(i,4)_F(j,8){U tn=0u-_Z7[i]-imgs[j],tp=0u-_Z7[4u+i]-imgs[j];U dup=0;_F(k,nt_n)if(ts_n[k]==tn)dup=1;if(!dup&&nt_n<32)ts_n[nt_n++]=tn;dup=0;_F(k,nt_p)if(ts_p[k]==tp)dup=1;if(!dup&&nt_p<32)ts_p[nt_p++]=tp;}U found_f=0,chosen_x14=0,_2q=0,_D=0;for(U li=0;li<n_lo&&li<PP_CAP_FAM0_COSET&&!found_f;li++){if(_ye[li]!=8)_a2;U lo=_xE[li],nc=0,dms[8];for(U m=0;m<PP_CAP_FAM0_MASK&&nc<8;m++){U dm=0u-_xg(sx15,m);if((dm&0x001FFFFFu)==lo)dms[nc++]=dm;}if(nc!=8)_a2;_F(i,8)for(U j=i+1u;j<8;j++){if(dms[j]<dms[i]){U t=dms[i];dms[i]=dms[j];dms[j]=t;}}U d5r=dms[7],pos[PP_CAP_X14_POS],np=0,bm=1,ds=d5r;for(U b=0;b<30&&np<PP_CAP_X14_POS;b++,bm<<=1,ds>>=1){if((ds&3u)==1)pos[np++]=bm<<1;}for(U pi=0;pi<np&&!found_f;pi++)for(U pj=pi+1u;pj<np&&!found_f;pj++){U cx14=d5r+pos[pi]+pos[pj];if(_xj(cx14)!=10)_a2;U cok=1;_F(m,8)if(!_xm(dms[m],cx14)){cok=0;break;}if(!cok)_a2;U sx14=s0(cx14);if(_xj(sx14)!=10)_a2;U all_ok=1,pv0=0,fx0=0;for(U md=0;md<_1J&&all_ok;md++){U cd13=_xg(sx14,md);for(U m=0;m<8&&all_ok;m++){if(!_xc(0u,dms[m],cx14,0u-cd13)){all_ok=0;break;}if((32u-_xj(_xy.pv))!=13){all_ok=0;break;}if(md==0&&m==0){pv0=_xy.pv;U uvv0=0;_1B(&fx0,&uvv0);}else if(_xy.pv!=pv0){all_ok=0;break;}}}if(!all_ok)_a2;U cand_x13=0,best_nd=0,best_px=99;_F(mid,PP_CAP_X13_SCAN){U y=0xFFC00000u|(mid<<13),cn=0,cp=0;_F(k,nt_n)if(_xm(ts_n[k],y))cn++;_F(k,nt_p)if(_xm(ts_p[k],y))cp++;if(cn<2||cp<2)_a2;U cx=pp_s0_inv(y),nd=0,px=_xj(cx);_F(md,_1J){U cd=_xg(sx14,md);if(!_xm(cd,cx))_a2;U ok_n=0,ok_p=0;for(U j=0;j<8&&!(ok_n&ok_p);j++){if(!ok_n&&_xc(0u,cd,cx,0u-_Z7[2]-imgs[j])&&(32u-_xj(_xy.pv))==4)ok_n=1;if(!ok_p&&_xc(0u,cd,cx,0u-_Z7[6]-imgs[j])&&(32u-_xj(_xy.pv))==4)ok_p=1;}if(ok_n||ok_p)nd++;}if(nd>best_nd||(nd==best_nd&&px<best_px)){best_nd=nd;best_px=px;cand_x13=cx;}}if(cand_x13!=0&&best_nd>=32){_F(m,8){_Z8[m]=dms[m];_02[m]=0u-dms[m];}chosen_x14=cx14;_2q=fx0;_D=cand_x13;found_f=1;}}}if(!found_f)Y 0u;g_pre_dw14=_Z8[0];g_pre_dw5=_02[0];_01=_Z8[0];_1j=(_Z8[1]-_Z8[0])>>21;_1i=(_Z8[2]-_Z8[0])>>21;_1h=(_Z8[4]-_Z8[0])>>21;g_pre_x14_c1=chosen_x14;g_pre_f14_c1_fx=_2q;g_pre_x13_f=_D;_F(m,8)g_pre_d14_off_hi[m]=(_Z8[0]-_Z8[m])>>21;if(!pp_search_d15_d11_w16(_Z8[0]))Y 0u;if(!_xc(0u,_L1,x15,0u-_Z8[0]))Y 0u;U nv0=_xa(1u<<0),nv2=_xa(1u<<2);U nv6=_xa(1u<<6),nv8=_xa(1u<<8);U nv10=_xa(1u<<10),nv12=_xa(1u<<12);U nv13=_xa(1u<<13),nv19=_xa(1u<<19);U nv20=_xa(1u<<20),nv24=_xa(1u<<24);U nv26=_xa(1u<<26);_0x=nv0^nv2;_0N=nv6^nv12;_0M=nv8^nv20;_0E=nv10^nv19;_0D=nv12^nv26;_0C=nv13;_yZ=nv24^nv26;U f15_w0=_1u;_F(m,8){if(!_xc(0u,_L1,x15,0u-_Z8[m]))Y 0u;U wm=_xk(0u),d10m=dk-_x5(wm,_L1);_2h[m]=(wm^f15_w0)^((((d10m>>8)^(d10m>>7))&1)?nv26:0u);}if(_xC){U f15_w2=f15_w0^_ya;for(U m=0;m<8&&_xC;m++){if(!_xc(0u,_2i[1],x15,0u-_Z8[m])){_xC=0;break;}U wm2=_xk(0u),d10m2=dk-_x5(wm2,_2i[1]);U w0x2=(wm2^f15_w2)^((((d10m2>>8)^(d10m2>>7))&1)?nv26:0u);if(w0x2!=_2h[m])_xC=0;}}if(_y0!=1)_xC=0;{U _m_wb=f15_w0|_0x;if((_m_wb&0x00000002u)!=0)Y 0u;if((_m_wb&0x00000008u)!=0)Y 0u;if((_m_wb&0x00000020u)!=0)Y 0u;if((_m_wb&0x00000040u)!=0)Y 0u;_m_wb|=_0N;if((_m_wb&0x00000080u)!=0)Y 0u;if((_m_wb&0x00000100u)!=0)Y 0u;_m_wb|=_0M;if((_m_wb&0x00000200u)!=0)Y 0u;if((_m_wb&0x00000400u)!=0)Y 0u;_m_wb|=_0E;if((_m_wb&0x00000800u)!=0)Y 0u;_m_wb|=_0D;if((_m_wb&0x00002000u)!=0)Y 0u;_m_wb|=_0C;if((_m_wb&0x00008000u)!=0)Y 0u;if(_xC)_m_wb|=_ya;if((_m_wb&0x00040000u)!=0)Y 0u;_m_wb|=_2h[1];if((_m_wb&0x00400000u)!=0)Y 0u;_m_wb|=_2h[2];if((_m_wb&0x01000000u)!=0)Y 0u;_m_wb|=_yZ|_2h[4];if((_m_wb&0x40000000u)!=0)Y 0u;}g_pre_dw10=dk-_x5(f15_w0^_2h[0],_L1);U sx14=s0(chosen_x14),nn=0,np_d=0;_F(md,_1J){U cd=_xg(sx14,md);if(!_xm(cd,_D))_a2;U cn4=0,cp4=0;_F(i,4)_F(j,8){if(_xc(0u,cd,_D,0u-_Z7[i]-imgs[j])&&(32u-_xj(_xy.pv))==4)cn4++;if(_xc(0u,cd,_D,0u-_Z7[4u+i]-imgs[j])&&(32u-_xj(_xy.pv))==4)cp4++;}if(cn4==8&&nn<64)_1o[nn++]=cd;if(cp4==8&&np_d<64)_0I[np_d++]=cd;}if(nn<16||np_d<16)Y 0u;U uvv_all[64],all_cd[64],n_all=0,u_or=0,u_and=_bF;for(U i=0;i<nn&&n_all<32;i++)all_cd[n_all++]=_1o[i];for(U i=0;i<np_d&&n_all<64;i++)all_cd[n_all++]=_0I[i];_ax if(!_xc(0u,_Z8[0],chosen_x14,0u-all_cd[i]))Y 0u;uvv_all[i]=(~_xk(0u))&_2q;u_or|=uvv_all[i];u_and&=uvv_all[i];}U u_var=u_or^u_and,split_mask=0,d5r=_Z8[7];for(U b=0;b<32&&!split_mask;b++){U bm=1u<<b;if((u_var&bm)==0)_a2;U c1=0;_F(i,n_all)if(uvv_all[i]&bm)c1++;if(c1!=32)_a2;U c1n=0,c0n=0,h0[32],nh0=0;_ax if(uvv_all[i]&bm){if(i<32)c1n++;}else{if(i<32)c0n++;if(nh0<32)h0[nh0++]=d5r+all_cd[i];}}if(c1n!=16||c0n!=16||nh0!=32)_a2;U hor=0,hand=_bF;_ax if((uvv_all[i]&bm)==0){hor|=uvv_all[i];hand&=uvv_all[i];}}U hvar=hor^hand;if(_xj(hvar)!=5)_a2;U all_ok_uv=1;_F(tb,32){if((hvar&(1u<<tb))==0)_a2;U tc=0;_F(i,n_all)if((uvv_all[i]&bm)==0&&(uvv_all[i]&(1u<<tb)))tc++;if(tc!=16){all_ok_uv=0;break;}}U closed=all_ok_uv;if(closed){U _0g=1;for(U i=0;i<n_all&&_0g;i++){if((uvv_all[i]&bm)!=0)_a2;U sg=(i>=32)?1u:0u;if(!_xc(0u,_Z8[0],chosen_x14,0u-all_cd[i])){_0g=0;break;}U w=_xk(0u);U id0=((w>>23)^(w>>12))&1;_dc _aI if(((uvv_all[i]>>4)&1)!=u4)_0g=0;}if(_0g){for(U i=0;i<32&&closed;i++){for(U j=i+1u;j<32&&closed;j++){U v=h0[0]^h0[i]^h0[j],hit=0;_F(q,32)if(h0[q]==v){hit=1;break;}if(!hit)closed=0;}}if(closed)split_mask=bm;}}}if(!split_mask)Y 0u;U raw_d13[32],n_raw=0;for(U i=0;i<n_all&&n_raw<32;i++){if((uvv_all[i]&split_mask)==0)raw_d13[n_raw++]=all_cd[i];}if(n_raw!=32)Y 0u;U placed=0;_F(i,32){U cd=raw_d13[i],sg=0;_F(q,np_d)if(_0I[q]==cd){sg=1;break;}if(!_xc(0u,_Z8[0],chosen_x14,0u-cd))Y 0u;U w=_xk(0u);U id0=((w>>23)^(w>>12))&1;_dc _aI U b2=((((~w)&_2q)>>19)^u4)&1;U k=id0|(u4<<1)|(sg<<2)|(c9<<3)|(b2<<4);_Z6[k]=cd;placed|=(1u<<k);}if(placed!=_bF)Y 0u;_aJ U uvv00=(~_xk(0u))&_2q;if((uvv00>>4)&1){_F(k,32)if(k<(k^2u)){U t=_Z6[k];_Z6[k]=_Z6[k^2u];_Z6[k^2u]=t;}}_aJ uvv00=(~_xk(0u))&_2q;if((uvv00>>19)&1){_F(k,16){U t=_Z6[k];_Z6[k]=_Z6[k^16u];_Z6[k^16u]=t;}}_L2=_Z6[0];_1A=_Z6[1]^_Z6[0];_1z=_Z6[2]^_Z6[0];_1y=_Z6[4]^_Z6[0];_1x=_Z6[8]^_Z6[0];_1w=_Z6[16]^_Z6[0];g_pre_dw13_0=_Z6[0];g_pre_dw13_1=_Z6[1];g_pre_dw13_2=_Z6[2];g_pre_dw13_3=_Z6[3];_F(m,8){if(!_xc(0u,_Z8[m],chosen_x14,0u-_Z6[0]))Y 0u;U fx=0,uvv=0;_1B(&fx,&uvv);_Zb[m]=uvv;}g_pre_f14_c1_uvv=_Zb[0];g_pre_uvv0=_Zb[0];_1g=_Zb[1]^_Zb[0];_1f=_Zb[2]^_Zb[0];_1e=_Zb[4]^_Zb[0];U fb0=0,g0=0,g1=0,g2=0,g3=0,g4=0;if(!_1Z(_Z6[0],_Z7[2],_D,&fb0,&g0,&g1,&g2,&g3,&g4))Y 0u;g_pre_f13_g0=g0;g_pre_f13_g1=g1;g_pre_f13_g2=g2;g_pre_f13_g3=g3;g_pre_f13_g4=g4;U f13_n0=0,f13_n1=0,f13_n2=0,f13_n3=0;_F(di,4){_F(j,8){U tgt=0u-imgs[j]-_Z7[di];if(_xc(0u,_Z6[0],_D,tgt)&&(32u-_xj(_xy.pv))==4){U w=_xk(0u);if(di==0)f13_n0=w;else if(di==1)f13_n1=w;else if(di==2)f13_n2=w;else f13_n3=w;break;}}}_J3=f13_n0^f13_n2;_Y2=f13_n1^f13_n2;_J8=(f13_n1^f13_n3)^_J3;_K1=_J3^_J8;_L7=0;_F(k,32){U is_p=(k>>2)&1,d13=_Z6[k],d12_ref=_Z7[is_p?6u:2u];U base=0,found=0;for(U j=0;j<8&&!found;j++){U T=0u-imgs[j]-d12_ref,dd=d13^(d13<<1),dt=T^(T<<1);U zq[64],uq[64];zq[0]=0;uq[0]=0;_L init={d13&1,1u,T&1,1u};if(!_0v(dd,dt,&init,zq,1u,uq,1u))_a2;_L stk[64];U sp=0;stk[sp++]=init;for(U _dfs=0;_dfs<PP_CAP_FB32_DFS&&sp>0&&!found&&_L7<PP_CAP_FB32_DFS;_dfs++){_L7++;_L cur=stk[--sp];if(cur.zm==_bF){if(cur.um==_bF&&_xm(d13,cur.zv)&&_xm(T,s0(cur.zv))&&_xc(0u,d13,cur.zv,T)){base=_xk(0u);found=1;}_a2;}U p=pp_ctz32(~cur.zm),b=1u<<p;_L r0={cur.zv,cur.zm|b,cur.uv,cur.um};zq[0]=p;if(_0v(dd,dt,&r0,zq,1u,uq,0u)&&sp<64)stk[sp++]=r0;_L r1={cur.zv|b,cur.zm|b,cur.uv,cur.um};zq[0]=p;if(_0v(dd,dt,&r1,zq,1u,uq,0u)&&sp<64)stk[sp++]=r1;}}if(!found)Y 0u;U d_off=is_p?4u:0u,xh0=is_p?_J8:_K1,xh1=is_p?_K1:_J8;U d_want[4]={_Z7[d_off+2u],_Z7[d_off+0u],_Z7[d_off+1u],_Z7[d_off+3u]};U c_base=base,c_ok=0;for(U m=0;m<8&&!c_ok;m++){_aK U cand=base^dx,cnt=0;_F(grp,2){U wb=cand^(grp?_Y2:0u);U offs[3]={0u,_J3,grp?xh1:xh0};U dia=is_p?(grp?5u:6u):(grp?1u:2u);U dib=is_p?(grp?7u:4u):(grp?3u:0u);_F(s,3){U y=_xQ(wb^offs[s],d13);_F(j,8){if((y+_Z7[dia]+imgs[j])==0)cnt++;if((y+_Z7[dib]+imgs[j])==0)cnt++;}}}if(cnt==8){c_base=cand;c_ok=1;}}if(!c_ok){for(U m=0;m<8&&!c_ok;m++){_aK U cand=base^dx,hit=0;_F(grp,2){U wb=cand^(grp?_Y2:0u);U offs[3]={0u,_J3,grp?xh1:xh0};U dia=is_p?(grp?5u:6u):(grp?1u:2u);U dib=is_p?(grp?7u:4u):(grp?3u:0u);_F(s,3){U y=_xQ(wb^offs[s],d13);_F(j,8){if((y+_Z7[dia]+imgs[j])==0)hit++;if((y+_Z7[dib]+imgs[j])==0)hit++;}}}if(hit>=6){c_base=cand;c_ok=1;}}}(_a4)d_want;U cb=c_ok?c_base:base;if(cb&1)cb^=g0;U want_b2=((k>>3)^(k>>4))&1;if(((cb>>2)&1)!=want_b2)cb^=g1;_Za[k]=cb;}_0L=_Za[0];g_pre_f13_b1=_Za[1];g_pre_f13_b2=_Za[2];g_pre_f13_b3=_Za[3];_1c=_Za[0];_1E=_Za[1]^_Za[0];_1R=_Za[2]^_Za[0];_1Q=_Za[4]^_Za[0];_1P=_Za[8]^_Za[0];_1O=_Za[16]^_Za[0];{U v76_da=_Z6[0]^0xC0000000u,v76_tr=0u,v76_fx=0u;for(U v76_j=0u;v76_j<8u&&!v76_fx;v76_j++){U v76_t=0u-imgs[v76_j]-_Z7[6];if(_xc(0u,v76_da,_D,v76_t)&&(32u-_xj(_xy.pv))==4u){v76_tr=_xk(0u);v76_fx=1u;}}if(!v76_fx)Y 0u;g_pre_k64_fb_x5=v76_tr^_1c;}Y 1u;}LN U _0H(_a7 U u[6],U ae0,U ae1,U*og1,U*og0,u64*oeff,U*onz){if(_Zx>=_xr){*og1=0;*og0=0;*oeff=0ULL;*onz=0;Y 0u;}_Zx++;U dk=_K4,w17=_K9,w16=_M0,k17=_a0[17];U A16=u[0],AL15=u[1],EL16=u[2],EL15=u[3],ER14=u[4],AL14=u[5];U AR15=AL15^_J0,AR14=AL14^dk,ER16=EL16^_J1;U ER15=EL15^_J6,EL14=ER14^_J5;U A17_0=ae0+w17,E17_0=ae1+w17,a17s=A17_0-S0(A16);U T1L=a17s-MAJ(A16,AL15,AL14),T1R=a17s-MAJ(A16,AR15,AR14);U AL13=E17_0-T1L,AR13=E17_0-T1R;U EL13=T1L-S1(EL16)-CH(EL16,EL15,EL14)-(k17+w17);U ER13=T1R-S1(ER16)-CH(ER16,ER15,ER14)-(k17+w17+dk);u64 ws1=0ULL,ws0=0ULL;U nz=0,s1=0,s0v=0;_F(qi,8){U wq=_Yh[qi];u64 fq=(u64)g_pp_f12_8[qi];for(U m=(qi*7u)&7u;m<64u;m+=8u){U w=wq;_F(b,6)if((m>>b)&1)w^=_xR[b];U dd=w-w16,aL=A16+dd,eL=EL16+dd,eR=ER16+dd;if((aL&_J4)!=_J4||(eL&_J1)!=_J2||(eR&_J1)!=_0t)_a2;U t1L=EL13+S1(eL)+CH(eL,EL15,EL14)+k17,t1R=ER13+S1(eR)+CH(eR,ER15,ER14)+k17+dk;U caL=t1L+S0(aL)+MAJ(aL,AL15,AL14),caR=t1R+S0(aL)+MAJ(aL,AR15,AR14);U ceL=AL13+t1L,ceR=AR13+t1R;if(caL!=caR||ceL!=ceR)_a2;U g1=0,g0=0;pp_cnt_both(caL,ceL,aL&_J4,_J4,_L4,_L5,&g1,&g0);if(g1+g0)nz++;s1+=g1;s0v+=g0;ws1+=fq*(u64)g1;ws0+=fq*(u64)g0;}}*og1=s1;*og0=s0v;*onz=nz;*oeff=(ws1>>4)+((ws0*33413ULL)>>20);Y 1u;}LN _a4 pp_top_insert(_a7 _8*s,U*ntop){for(U i=0;i<*ntop;i++){if(_xF[i].ae0==s->ae0&&_xF[i].ae1==s->ae1){if(s->eff>_xF[i].eff)_xF[i]=*s;Y;}}if(*ntop<_1a){_xF[(*ntop)++]=*s;}else{U wi=0;for(U i=1;i<_1a;i++)if(_xF[i].eff<_xF[wi].eff)wi=i;if(s->eff>_xF[wi].eff)_xF[wi]=*s;}}LN U pp_search_b5_k20(_a4){U cm0[6]={_J4,_J0,_J1,_J6,_J2,0u};U cm[6]={_J4,_J0,_J1,_J6,_J2,0u};U cv[6]={_L6,_K7,_J2,_K8,_J2,0u};{U dds[1024],ndd=0u;_F(si,16){U wq=_Yh[si];_F(m,64){U w=wq;_F(b,6)if((m>>b)&1)w^=_xR[b];dds[ndd++]=w-_M0;}}u64 seed_cf=(((u64)_xA[2]<<32)|(u64)_xA[3])^((u64)_K4<<32)^(u64)_K9^((u64)_M0<<16);U ch_m=_J6^_J5;for(U who=0u;who<2u;who++){U wi=who?2u:0u,mk=who?_J1:_J4,vl=who?_J2:_J4,vR=who?_0t:0u;U b_pm=0xFFFFFFFFu,b_pv=vl,b_fr=0u,b_ok=0u;u64 rcf=seed_cf^(who?0x69424269ULL:0x42696942ULL);for(U rst=0u;rst<32u;rst++){U bx=((U)_x8(&rcf)&~cm[wi])|cv[wi];U bb=0u;U s1r0=who?(S1(bx)-S1(bx^mk)):0u;_F(di,ndd){U d=dds[di],xL=bx+d;if((xL&mk)!=vl){bb++;_a2;}if(who){U xR=(bx^mk)+d;if((xR&mk)!=vR||(xL^xR)!=mk||((S1(xL)-S1(xR))!=s1r0)||(((xL^bx)&ch_m)!=0u))bb++;}}for(U st=0u;st<800u&&bb>0u;st++){U b=(U)(_x8(&rcf)&31u);if((cm[wi]>>b)&1u)_a2;U nx=bx^(1u<<b),nb=0u,ns1r=who?(S1(nx)-S1(nx^mk)):0u;_F(di,ndd){U d=dds[di],xL=nx+d;if((xL&mk)!=vl){nb++;_a2;}if(who){U xR=(nx^mk)+d;if((xR&mk)!=vR||(xL^xR)!=mk||((S1(xL)-S1(xR))!=ns1r)||(((xL^nx)&ch_m)!=0u))nb++;}}if(nb<=bb||((_x8(&rcf)&7u)==0u&&nb<=bb+12u)){bx=nx;bb=nb;}}if(bb!=0u)_a2;U pm=0xFFFFFFFFu,pv=bx,nfr=0u;U ord[32],no=0u;_F(b,32)if(!((cm[wi]>>b)&1u))ord[no++]=b;for(U oi=0u;oi<no;oi++){U sw=oi+((U)_x8(&rcf)%(no-oi));U t=ord[oi];ord[oi]=ord[sw];ord[sw]=t;}for(U oi=0u;oi<no&&nfr<10u;oi++){U b=ord[oi];U tm=pm&~(1u<<b),tv=pv&~(1u<<b);U sz=1u<<(nfr+1u),ok=1u;U fbs[10];U nf2=0u;_F(k,32)if(!((tm>>k)&1u))fbs[nf2++]=k;for(U s=0u;s<sz&&ok;s++){U tx=tv;_F(fi,nf2)if((s>>fi)&1u)tx|=1u<<fbs[fi];U s1t=who?(S1(tx)-S1(tx^mk)):0u;_F(di,ndd){U d=dds[di],xL=tx+d;if((xL&mk)!=vl){ok=0u;break;}if(who){U xR=(tx^mk)+d;if((xR&mk)!=vR||(xL^xR)!=mk||((S1(xL)-S1(xR))!=s1t)||(((xL^tx)&ch_m)!=0u)){ok=0u;break;}}}}if(ok){pm=tm;pv=tv;nfr++;}}if(!b_ok||nfr>b_fr){b_ok=1u;b_fr=nfr;b_pm=pm;b_pv=pv;}}if(!b_ok)Y 0u;cm[wi]=b_pm;cv[wi]=b_pv;}}U nf=0;_F(i,6){_F(b,32){U bit=1u<<b;if((cm[i]&bit)==0&&!(i==4&&(bit&PP_U4_OUTER_BITS))){g_pp_du[nf]=i;g_pp_db[nf]=b;nf++;}}}if(nf<=123)Y 0u;U k_need=nf-123u;u64 seed_iv=((u64)_xA[2]<<32)|(u64)_xA[3];seed_iv^=((u64)_K4<<32)^(u64)_K9^((u64)_M0<<16);U ntop=0;for(U rid=0;rid<PP_CAP_K20_RESTARTS&&_Zx<_xr;rid++){u64 rng=seed_iv^((u64)(rid+1u)*0x9e3779b97f4a7c15ULL);U cur_u[6],best_u[6];_F(i,6){cur_u[i]=((U)_x8(&rng)&~cm[i])|cv[i];best_u[i]=cur_u[i];}U _3=(U)_x8(&rng),_2=(U)_x8(&rng);U _T=_3,_S=_2;U bg1=0,bg0=0,bnz=0;u64 _r=0ULL,_6=0ULL;(_a4)_0H(cur_u,_3,_2,&bg1,&bg0,&_r,&bnz);_6=_r;u64 T_q=(900000ULL<<16)>>(rid&3u);for(U step=0;step<PP_CAP_K20_STEPS&&_Zx<_xr;step++){if(step==1000){_F(i,6)cur_u[i]=best_u[i];_3=_T;_2=_S;_r=_6;T_q=80000ULL<<16;}U nu[6];_F(i,6)nu[i]=cur_u[i];U na0=_3,na1=_2,mv=(U)(_x8(&rng)%100u);if(mv<55){U j=(U)(_x8(&rng)%nf);nu[g_pp_du[j]]^=1u<<g_pp_db[j];}else if(mv<73)na0^=1u<<(_x8(&rng)&31u);else if(mv<91)na1^=1u<<(_x8(&rng)&31u);else{U b=(U)(_x8(&rng)&31u);na0^=1u<<b;na1^=1u<<b;}U ng1=0,ng0=0,nnz=0;u64 neff=0ULL;(_a4)_0H(nu,na0,na1,&ng1,&ng0,&neff,&nnz);u64 ur=_x8(&rng)>>32;if(neff>=_r||(_r>0ULL&&pp_accept_int(_r-neff,T_q,ur))){_F(i,6)cur_u[i]=nu[i];_3=na0;_2=na1;_r=neff;if(neff>_6){_6=neff;bg1=ng1;bg0=ng0;bnz=nnz;_F(i,6)best_u[i]=nu[i];_T=na0;_S=na1;}}T_q=(T_q*64800ULL)>>16;}_8 rec;_F(i,6)rec.u[i]=best_u[i];rec.ae0=_T;rec.ae1=_S;rec.g1=bg1;rec.g0=bg0;rec.nz=bnz;rec.eff=_6;pp_top_insert(&rec,&ntop);}if(ntop==0)Y 0u;_F(i,ntop)for(U j=i+1u;j<ntop;j++){if(_xF[j].eff>_xF[i].eff){_8 t=_xF[i];_xF[i]=_xF[j];_xF[j]=t;}}u64 _0V=0ULL;U _T=_xF[0].ae0,_S=_xF[0].ae1;U best_pm[6],best_pv[6],tg1=0,tg0=0,tnz=0;_F(i,6){best_pm[i]=cm[i];best_pv[i]=cv[i];}U n_pk=(ntop<4)?ntop:4u;for(U pi=0;pi<n_pk&&_Zx<_xr;pi++){_8*pk=&_xF[pi];U cu[192],cb[192];u64 cs[192];_F(j,nf){cu[j]=g_pp_du[j];cb[j]=g_pp_db[j];U tmp[6];_F(i,6)tmp[i]=pk->u[i];tmp[cu[j]]^=1u<<cb[j];u64 ev=0ULL;(_a4)_0H(tmp,pk->ae0,pk->ae1,&tg1,&tg0,&ev,&tnz);cs[j]=(pk->eff>ev)?(pk->eff-ev):0ULL;}_F(i,nf)for(U j=i+1u;j<nf;j++){if(cs[j]>cs[i]){u64 tv=cs[i];cs[i]=cs[j];cs[j]=tv;U ti=cu[i];cu[i]=cu[j];cu[j]=ti;U tb=cb[i];cb[i]=cb[j];cb[j]=tb;}}U pool_n=(nf<64)?nf:64u;U cur_pm[6],cur_pv[6],used[64];_F(i,6){cur_pm[i]=cm[i];cur_pv[i]=cv[i];}_F(j,64)used[j]=0;for(U st=0;st<k_need&&_Zx<_xr;st++){U bj=pool_n,bpol=0;u64 best_sum=0ULL;for(U j=0;j<pool_n&&_Zx<_xr;j++){if(used[j])_a2;U bit=1u<<cb[j],pol=(pk->u[cu[j]]&bit)?1u:0u;U tm[6],tv[6];_F(i,6){tm[i]=cur_pm[i];tv[i]=cur_pv[i];}tm[cu[j]]|=bit;if(pol)tv[cu[j]]|=bit;u64 sum_e=0ULL;for(U ci=0;ci<PP_CAP_K20_GNC&&_Zx<_xr;ci++){u64 crng=seed_iv^((u64)(ci+1u)*0x94d049bb133111ebULL)^(u64)st;U su[6];_F(i,6)su[i]=((U)_x8(&crng)&~tm[i])|tv[i];_aL sum_e+=ev;}if(bj==pool_n||sum_e>best_sum){best_sum=sum_e;bj=j;bpol=pol;}}if(bj==pool_n)break;used[bj]=1;U bit=1u<<cb[bj];cur_pm[cu[bj]]|=bit;if(bpol)cur_pv[cu[bj]]|=bit;}u64 pe=0ULL;for(U ci=0;ci<PP_CAP_K20_POP&&_Zx<_xr;ci++){u64 crng=seed_iv^((u64)(ci+1u)*0xbf58476d1ce4e5b9ULL);U su[6];_F(i,6)su[i]=((U)_x8(&crng)&~cur_pm[i])|cur_pv[i];_aL pe+=ev;}if(pe>=_0V){_0V=pe;_T=pk->ae0;_S=pk->ae1;_F(i,6){best_pm[i]=cur_pm[i];best_pv[i]=cur_pv[i];}}}U km[6],kv[6],free_tot=0;_F(i,6){km[i]=best_pm[i]&~cm[i];kv[i]=best_pv[i]&km[i];}_F(i,6){km[i]=best_pm[i]&~cm0[i];kv[i]=best_pv[i]&km[i];}_F(i,6)free_tot+=32u-_xj(cm0[i]|km[i]);if((km[4]&PP_U4_OUTER_BITS)!=0||free_tot<123)Y 0u;_M3=_T;_M4=_S;_M5=km[0];_M6=km[1];_M7=km[2];_M8=km[3];_M9=km[4];_N0=km[5];_N1=kv[0];_N2=kv[1];_N3=kv[2];_N4=kv[3];_N5=kv[4];_N6=kv[5];_N7=~(cm[0]|km[0]);_N8=~(cm[1]|km[1]);_N9=~(cm[2]|km[2]);_P0=~(cm[3]|km[3]);_P1=~(cm[4]|km[4]|PP_U4_OUTER_BITS);_P2=~(cm[5]|km[5]);_M2=free_tot;Y 1u;}LN U preprocess_select_path_and_witness(_a4){U imgs[8];_Zx=0;if(!pp_search_dk())Y 0u;if(!pp_search_core())Y 0u;if(!_16(imgs))Y 0u;_P3=imgs[0];_P4=imgs[1];_P5=imgs[2];_P6=imgs[3];_P7=imgs[4];_P8=imgs[5];_P9=imgs[6];_R0=imgs[7];if(!pp_search_fam0_and_k32_fb32(imgs))Y 0u;if(!pp_search_b5_k20())Y 0u;Y 1u;}
_2g(R41_CORE_BANK>=64u,"R41_CORE_BANK min");
_2g((R41_BL_BITS==512u&&R41_BL_MASK==511u)||(R41_BL_BITS==1024u&&R41_BL_MASK==1023u)||(R41_BL_BITS==2048u&&R41_BL_MASK==2047u),"Bloom ab=9/10/11");
_2g((R41_HT_BITS&(R41_HT_BITS-1u))==0u,"HT power of two");
_2g(R41_BL_STAGES==20u,"Expected 20-stage Bloom");
_a8 _bD{u8 v;}w_u1_t;_a8 _bD{u8 v;}w_u8_t;_a8 _bD{U v;}w_u32_t;_a8 _bD{u64 v;}w_u64_t;_a8 _bD{U AL9,AR9,AL8,AR8,AL7,AR7;U EL12,ER12,EL11,ER11;_b8 U T1_9_Lb,T1_9_Rb,CE9_Lb,CE9_Rb;U EL10_b,ER10_b;U w15,w14,w13;U t4;U kz0,kz1,kz2,kz3,s_ctr0,s_ctr1,s_ctr2;u16 s_age,d13_id;u8 uw,d15_id;}f13_surv_t;_a1 f13_surv_t _Zs;_a1 U _Zt[16]={0u},_Zu[16]={0u},_Zv=0,_ZB=0,_Zw=0;_a1 U _0U=0,_0T=0,_0G=0,_0S=0;_a1 U __=0,_0i=0,_0h=0,_0r=0;_a1 w_u32_t _Y9[2u*P1_OUT_CAP_HOST]A32;_a1 w_u32_t _Ya[2u*P1_S3_ROOT_CAP]A32;_a1 w_u32_t _ZA[P1_CAP_R10_SOL]A32;_a1 w_u32_t g_w7_buf[R41_CAP_W7_ENUM]A32;_a1 w_u64_t _2u[64]A32;_a1 w_u64_t _2v[64]A32;_a1 w_u8_t _2r[64]A32;_a1 U _yf=0;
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
AI U _xB(U x,U n){Y(x>>n)|(x<<(32u-n));}AI U _y2(U x){Y _xB(x,2u)^_xB(x,13u)^_xB(x,22u);}AI U _xK(U x){Y _xB(x,6u)^_xB(x,11u)^_xB(x,25u);}AI U _xz(U x){Y _xB(x,7u)^_xB(x,18u)^(x>>3);}AI U _xh(U x){Y _xB(x,17u)^_xB(x,19u)^(x>>10);}AI U _x6(U e,U f,U g){Y g^(e&(f^g));}AI U r41_v10_maj_x(U a,U b,U xbc,U*xn_out){U xn=a^b;*xn_out=xn;Y b^(xn&xbc);}AI _a4 _xf(U a,U b,U c,U*s_out,U*c_out){U t=a^b;*s_out=t^c;*c_out=((a&b)|(t&c))<<1;}AI _a4 r41_v10_csa_k(U a,U b,U k,U*s_out,U*c_out){U t=a^b;*s_out=t^k;*c_out=((a&b)|(t&k))<<1;}AI U _xq(U a,U b,U c){U s,co;_xf(a,b,c,&s,&co);Y s+co;}AI U _yJ(U a,U b,U c,U d){U s0,c0,s1,c1;_xf(a,b,c,&s0,&c0);_xf(s0,c0,d,&s1,&c1);Y s1+c1;}AI U _1I(U a,U b,U c,U d,U k){U s0,c0,s1,c1,s2,c2;r41_v10_csa_k(a,b,k,&s0,&c0);_xf(s0,c0,c,&s1,&c1);_xf(s1,c1,d,&s2,&c2);Y s2+c2;}AI U r41_v10_add9v(U x0,U x1,U x2,U x3,U x4,U x5,U x6,U x7,U x8){U s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5,s6,c6;_xf(x0,x1,x2,&s0,&c0);_xf(x3,x4,x5,&s1,&c1);_xf(x6,x7,x8,&s2,&c2);_xf(s0,c0,s1,&s3,&c3);_xf(c1,s2,c2,&s4,&c4);_xf(s3,c3,s4,&s5,&c5);_xf(s5,c5,c4,&s6,&c6);Y s6+c6;}AI U _xo(U a40_f,U is_core){
#if R41_V10_K_SORT == 32u
(_a4)is_core;Y a40_f;
#else
Y((a40_f>>(32u-_yc))<<1)|is_core;
#endif
}AI U _1T(U sb_base,U bi){U bi_lo_hit=sb_base+(bi>>6);U idx=bi&63u;U q_mid=idx>>3;U q3=idx&7u;Y(((bi_lo_hit<<3)|q_mid)<<R41_V10_Z15)|(q3<<29);}_a8 _bD{U a4,b4,c4,d4,e4,f4,g4,h4;U w1,w3,c17;}_0F;_a8 _bD{U a15,b15,c15,d15,e15,f15,g15;U a16_base,e16_base,_2t;U c17,c19,w5;U a15_xor_b15,e15_xor_f15;U c_r16,d_r16,c_r17,c_r18;U ch16_lo,maj16_lo;U w6;}_xD;AI _a4 _1Y(U w1,U w3,_0F*r4){_a1 _a7 U k4[4]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u};U w0=0u-_xz(w1);U w2=0u-_xz(w3);U bw[4]={w0,w1,w2,w3};U a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3;U e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;_F(r,4){U t1=h+_xK(e)+_x6(e,f,g)+k4[r]+bw[r];_cW h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}r4->a4=a;r4->b4=b;r4->c4=c;r4->d4=d;r4->e4=e;r4->f4=f;r4->g4=g;r4->h4=h;r4->w1=w1;r4->w3=w3;r4->c17=_xz(w2)+w1;}LN _a4 _y3(_a7 _0F*r4,U w5,U w6,_xD*ho){_a1 _a7 U k4_15[12]={0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u};U w4=0u-_xz(w5);U a=r4->a4,b=r4->b4,c=r4->c4,d=r4->d4,e=r4->e4,f=r4->f4,g=r4->g4,h=r4->h4;for(U r=4;r<15;r++){U wr=(r==4)?w4:((r==5)?w5:((r==6)?w6:0u));U t1=h+_xK(e)+_x6(e,f,g)+k4_15[r-4u]+wr;_cW h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}U t1_15_b=h+_xK(e)+_x6(e,f,g)+k4_15[11];U t2_15=_y2(a)+((a&b)^(a&c)^(b&c));U a16_b=t1_15_b+t2_15;U e16_b=d+t1_15_b;U c19=_xz(w4)+r4->w3;U ab15=a&b;ho->a15=a;ho->b15=b;ho->c15=c;ho->d15=d;ho->e15=e;ho->f15=f;ho->g15=g;ho->a16_base=a16_b;ho->e16_base=e16_b;ho->_2t=e16_b+c19+0x240ca1ccu;ho->c17=r4->c17;ho->c19=c19;ho->w5=w5+_xz(w6);ho->w6=w6;ho->a15_xor_b15=a^b;ho->e15_xor_f15=e^f;ho->c_r16=g+0xe49b69c1u+ab15;ho->d_r16=c-ab15;ho->c_r17=f+0xefbe4786u+r4->c17;ho->c_r18=e+0x0fc19dc6u;ho->ch16_lo=(f^(e16_b&(e^f)))&R41_V10_LO_MASK;ho->maj16_lo=(a16_b&(a^b))&R41_V10_LO_MASK;}
#define R41_V10_RND_K(wk, kv) do { \
U _t1=_1I(h,_xK(e),_x6(e,f,g),(wk),(kv));\
U _xn,_mj=r41_v10_maj_x(a,b,xab,&_xn);xab=_xn;\
U _na=_xq(_t1,_y2(a),_mj);\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_na;\
}while(0)
AI U _11(U a,U b,U c,U d,U e,U f,U g,U h,U s1w37,U w32,U s0w24,U w23,U s1w38,U w33,U s0w25,U w24){U S1e=_xK(e),che=_x6(e,f,g),S0a=_y2(a);U xab=a^b,mja=b^(xab&(b^c));U s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5;_xf(h,S1e,che,&s0,&c0);_xf(0x92722c85u,s1w37,w32,&s1,&c1);_xf(s0w24,w23,s0,&s2,&c2);_xf(c0,s1,c1,&s3,&c3);_xf(s2,c2,s3,&s4,&c4);_xf(c3,s4,c4,&s5,&c5);U t1_39=s5+c5;U e40=d+t1_39;U a40=_xq(t1_39,S0a,mja);U S1e40=_xK(e40),che40=f^(e40&(e^f));U S0a40=_y2(a40),mja40=a^((a40^a)&xab);Y r41_v10_add9v(g,S1e40,che40,S0a40,mja40,s1w38,w33,s0w25,w24);}AI U _yu(_a7 _xD*ho,U w15,U s1w15,U s0w15,U a16,U e16,U e16k19,U e17,U a17){U a=a17,b=a16,c=ho->a15,d=ho->b15;U e=e17,f=e16,g=ho->e15,h=ho->f15;U xab=a16^ho->a15;U w17=s1w15+ho->c17;{U _t1=_yJ(ho->c_r17,s1w15,_xK(e),_x6(e,f,g));_ae _af _ag{U _t1=_xq(ho->c_r18,_xK(e),_x6(e,f,g));_ae _af _ag U s1w17=_xh(w17),w19=s1w17+ho->c19;{U _t1=_yJ(e16k19,s1w17,_xK(e),_x6(e,f,g));_ae _af _ag{U _t1=_1I(h,_xK(e),_x6(e,f,g),0u,0x2de92c6fu);_ae _af _ag U w21=_xh(w19)+ho->w5;_a6(w21,0x4a7484aau);U w22=w15+ho->w6;_a6(w22,0x5cb0a9dcu);U w23=_xh(w21);_a6(w23,0x76f988dau);U w24=_xh(w22)+w17;_a6(w24,0x983e5152u);U w25=_xh(w23);_a6(w25,0xa831c66du);U w26=_xh(w24)+w19;_a6(w26,0xb00327c8u);U w27=_xh(w25);_a6(w27,0xbf597fc7u);U w28=_xh(w26)+w21;_a6(w28,0xc6e00bf3u);U w29=_xh(w27)+w22;_a6(w29,0xd5a79147u);U w30=_xq(_xh(w28),w23,s0w15);_a6(w30,0x06ca6351u);U w31=_xq(_xh(w29),w24,w15);_a6(w31,0x14292967u);U s0w17=_xz(w17),s0w19=_xz(w19),s0w21=_xz(w21);U w32=_xq(_xh(w30),w25,s0w17);_a6(w32,0x27b70a85u);U w33=_xq(_xh(w31),w26,w17);_a6(w33,0x2e1b2138u);U w34=_xq(_xh(w32),w27,s0w19);_a6(w34,0x4d2c6dfcu);U w35=_xq(_xh(w33),w28,w19);_a6(w35,0x53380d13u);U w36=_xq(_xh(w34),w29,s0w21);_a6(w36,0x650a7354u);U w37=_yJ(_xh(w35),w30,_xz(w22),w21);_a6(w37,0x766a0abbu);U w38=_yJ(_xh(w36),w31,_xz(w23),w22);_a6(w38,0x81c2c92eu);Y _11(a,b,c,d,e,f,g,h,_xh(w37),w32,_xz(w24),w23,_xh(w38),w33,_xz(w25),w24);}
#undef R41_V10_RND_K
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
#define CSP_AI AI
CSP_AI csp_u32 csp_rr(csp_u32 x, csp_u32 n) { return (x >> n) | (x << (32u - n)); }
CSP_AI csp_u32 csp_S0(csp_u32 x) { return csp_rr(x, 2u) ^ csp_rr(x, 13u) ^ csp_rr(x, 22u); }
CSP_AI csp_u32 csp_S1(csp_u32 x) { return csp_rr(x, 6u) ^ csp_rr(x, 11u) ^ csp_rr(x, 25u); }
CSP_AI csp_u32 csp_s0(csp_u32 x) { return csp_rr(x, 7u) ^ csp_rr(x, 18u) ^ (x >> 3u); }
CSP_AI csp_u32 csp_s1(csp_u32 x) { return csp_rr(x, 17u) ^ csp_rr(x, 19u) ^ (x >> 10u); }
CSP_AI csp_u32 csp_ch(csp_u32 e, csp_u32 f, csp_u32 g) { return g ^ (e & (f ^ g)); }
CSP_AI csp_u32 csp_maj_x(csp_u32 a, csp_u32 b, csp_u32 xbc, csp_u32 *xn) {
    csp_u32 t = a ^ b;
    *xn = t;
    return b ^ (t & xbc);
}
CSP_AI void csp_csa32(csp_u32 a, csp_u32 b, csp_u32 c, csp_u32 *s, csp_u32 *co) {
    csp_u32 t = a ^ b;
    *s = t ^ c;
    *co = (a ^ (t & (a ^ c))) << 1u;
}
CSP_AI void csp_csa_k32(csp_u32 a, csp_u32 b, csp_u32 k, csp_u32 *s, csp_u32 *co) {
    csp_u32 t = a ^ b;
    *s = t ^ k;
    /* At each bit where k==0 -> a&b; where k==1 -> a|b (1 gate/bit at compile time) */
    *co = ((a & b) | (k & t)) << 1u;
}
CSP_AI csp_u32 csp_add32_lsb0(csp_u32 a, csp_u32 b) { return a + b; }
CSP_AI csp_u32 csp_add3v(csp_u32 a, csp_u32 b, csp_u32 c) {
    csp_u32 s, co;
    csp_csa32(a, b, c, &s, &co);
    return csp_add32_lsb0(s, co);
}
CSP_AI csp_u32 csp_add4v(csp_u32 a, csp_u32 b, csp_u32 c, csp_u32 d) {
    csp_u32 s0, c0, s1, c1;
    csp_csa32(a, b, c, &s0, &c0);
    csp_csa32(s0, c0, d, &s1, &c1);
    return csp_add32_lsb0(s1, c1);
}
CSP_AI csp_u32 csp_add4_k(csp_u32 a, csp_u32 b, csp_u32 c, csp_u32 d, csp_u32 k) {
    csp_u32 s0, c0, s1, c1, s2, c2;
    csp_csa_k32(a, b, k, &s0, &c0);
    csp_csa32(s0, c0, c, &s1, &c1);
    csp_csa32(s1, c1, d, &s2, &c2);
    return csp_add32_lsb0(s2, c2);
}
CSP_AI csp_u32 csp_add3_k(csp_u32 a, csp_u32 b, csp_u32 c, csp_u32 k) {
    csp_u32 s0, c0, s1, c1;
    csp_csa_k32(a, b, k, &s0, &c0);
    csp_csa32(s0, c0, c, &s1, &c1);
    return csp_add32_lsb0(s1, c1);
}
CSP_AI csp_u32 csp_add_top3(csp_u32 x, csp_u32 qs) {
    csp_u32 hi = ((x >> 29u) + (qs >> 29u)) & 7u;
    return (x & 0x1FFFFFFFu) | (hi << 29u);
}
#define CSP_M3_W17   0x00387c00u
#define CSP_M3_W19   0x3b800e00u
#define CSP_M3_W21   0x07cefff3u
#define CSP_M3_W23   0xfe0e5000u
#define CSP_M3_W24   0x0070f800u
#define CSP_M3_S1W24 0x77001c00u
#define CSP_M3_S0W15 0x1dc03800u
#define CSP_R42_RND_K(wk, kv) do { \
    csp_u32 _t1 = csp_add4_k(h, (wk), csp_S1(e), csp_ch(e, f, g), (kv)); \
    csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn; \
    csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj); \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na; \
} while (0)

#define CSP_R42_RND_NOK(w_expr) do { \
    csp_u32 _t1 = csp_add3v((w_expr), csp_S1(e), csp_ch(e, f, g)); \
    csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn; \
    csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj); \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na; \
} while (0)

#define CSP_R42_RND_W_H(h_expr, w_expr) do { \
    csp_u32 _t1 = csp_add4v((h_expr), (w_expr), csp_S1(e), csp_ch(e, f, g)); \
    csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn; \
    csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj); \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na; \
} while (0)
typedef _xD csp_r41_hoist_t;
CSP_AI csp_u32 r41_v10_r17_40_opt(
    const csp_r41_hoist_t *ho,
    csp_u32 w15, csp_u32 s1w15, csp_u32 s0w15,
    csp_u32 a16, csp_u32 e16, csp_u32 k19,
    csp_u32 c_r17_h, csp_u32 w17_h, csp_u32 b_w22, csp_u32 b_w22_k,
    csp_u32 q_hi_shifted) {
    csp_u32 S1_16 = csp_S1(e16), S0_16 = csp_S0(a16);
    csp_u32 ch16 = ho->f15 ^ (e16 & ho->e15_xor_f15);
    csp_u32 mj16 = a16 & ho->a15_xor_b15;
    csp_u32 t1_16 = csp_add3v(ho->c_r16, S1_16, ch16);
    csp_u32 e17 = ho->d_r16 + t1_16;
    csp_u32 a17 = csp_add3v(t1_16, S0_16, mj16);

    csp_u32 a = a17, b = a16, c = ho->a15, d = ho->b15;
    csp_u32 e = e17, f = e16, g = ho->e15, h = ho->f15;
    csp_u32 xab = a16 ^ ho->a15;
    csp_u32 xef = e16 ^ ho->e15;
    csp_u32 w17 = w17_h + (s1w15 & CSP_M3_W17);

    /* r=17 (reuses hoisted c_r17_h + sparse 8b M3_W17 + xef!) */
    {
        csp_u32 _t1 = csp_add4v(c_r17_h, s1w15 & CSP_M3_W17, csp_S1(e), g ^ (e & xef));
        csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn;
        csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj);
        h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na;
    }
    /* r=18 */
    CSP_R42_RND_NOK(ho->c_r18);
    /* r=19 */
    csp_u32 s1w17 = csp_s1(w17), w19 = s1w17 + ho->c19;
    CSP_R42_RND_W_H(k19, s1w17);
    /* r=20 */
    {
        csp_u32 _t1 = csp_add3_k(h, csp_S1(e), csp_ch(e, f, g), 0x2de92c6fu);
        csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn;
        csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj);
        h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na;
    }
    csp_u32 w21 = csp_s1(w19) + ho->w5; CSP_R42_RND_K(w21, 0x4a7484aau);
    csp_u32 w22 = csp_add_top3(b_w22, q_hi_shifted);
    CSP_R42_RND_W_H(h, csp_add_top3(b_w22_k, q_hi_shifted));
    csp_u32 w23 = csp_s1(w21); CSP_R42_RND_K(w23, 0x76f988dau);
    csp_u32 w24 = csp_s1(w22) + w17; CSP_R42_RND_K(w24, 0x983e5152u);
    csp_u32 w25 = csp_s1(w23); CSP_R42_RND_K(w25, 0xa831c66du);
    csp_u32 w26 = csp_s1(w24) + w19; CSP_R42_RND_K(w26, 0xb00327c8u);
    csp_u32 w27 = csp_s1(w25); CSP_R42_RND_K(w27, 0xbf597fc7u);
    csp_u32 w28 = csp_s1(w26) + w21; CSP_R42_RND_K(w28, 0xc6e00bf3u);
    csp_u32 w29 = csp_s1(w27) + w22; CSP_R42_RND_K(w29, 0xd5a79147u);
    csp_u32 w30 = csp_add3v(csp_s1(w28), w23, s0w15); CSP_R42_RND_K(w30, 0x06ca6351u);
    csp_u32 w31 = csp_add3v(csp_s1(w29), w24, w15); CSP_R42_RND_K(w31, 0x14292967u);
    csp_u32 s0w17 = csp_s0(w17), s0w19 = csp_s0(w19), s0w21 = csp_s0(w21);
    csp_u32 w32 = csp_add3v(csp_s1(w30), w25, s0w17); CSP_R42_RND_K(w32, 0x27b70a85u);
    csp_u32 w33 = csp_add3v(csp_s1(w31), w26, w17); CSP_R42_RND_K(w33, 0x2e1b2138u);
    csp_u32 w34 = csp_add3v(csp_s1(w32), w27, s0w19); CSP_R42_RND_K(w34, 0x4d2c6dfcu);
    csp_u32 w35 = csp_add3v(csp_s1(w33), w28, w19); CSP_R42_RND_K(w35, 0x53380d13u);
    csp_u32 w36 = csp_add3v(csp_s1(w34), w29, s0w21); CSP_R42_RND_K(w36, 0x650a7354u);
    csp_u32 w37 = csp_add4v(csp_s1(w35), w30, csp_s0(w22), w21); CSP_R42_RND_K(w37, 0x766a0abbu);
    csp_u32 w38 = csp_add4v(csp_s1(w36), w31, csp_s0(w23), w22); CSP_R42_RND_K(w38, 0x81c2c92eu);

    /* Fused r=39..40 using exact csa_k + csa32_lsb0 + add32_lsb0 */
    csp_u32 S1e = csp_S1(e), che = csp_ch(e, f, g), S0a = csp_S0(a);
    csp_u32 xn39, mja = csp_maj_x(a, b, xab, &xn39);
    csp_u32 s0, c0, s1, c1, s2, c2, s3, c3, s4, c4, s5, c5, s6, c6;
    csp_csa_k32(h, csp_s1(w37), 0x92722c85u, &s0, &c0);
    csp_csa32(S1e, che, w32, &s1, &c1);
    csp_csa32(csp_s0(w24), w23, s0, &s2, &c2);
    csp_csa32(c0, s1, c1, &s3, &c3);
    csp_csa32(s2, c2, s3, &s4, &c4);
    csp_csa32(c3, s4, c4, &s5, &c5);
    csp_u32 t1_39 = csp_add32_lsb0(s5, c5);
    csp_u32 e40 = d + t1_39;
    csp_u32 a40 = csp_add3v(t1_39, S0a, mja);
    csp_u32 S1e40 = csp_S1(e40), che40 = f ^ (e40 & (e ^ f));
    csp_u32 S0a40 = csp_S0(a40), mja40 = a ^ ((a40 ^ a) & xn39);
    csp_csa32(g, S1e40, che40, &s0, &c0);
    csp_csa32(S0a40, mja40, csp_s1(w38), &s1, &c1);
    csp_csa32(w33, csp_s0(w25), w24, &s2, &c2);
    csp_csa32(s0, c0, s1, &s3, &c3);
    csp_csa32(c1, s2, c2, &s4, &c4);
    csp_csa32(s3, c3, s4, &s5, &c5);
    csp_csa32(c4, s5, c5, &s6, &c6);
    return csp_add32_lsb0(s6, c6);
}

CSP_AI void r41_v10_eval_8lanes_t3_opt(
    const csp_r41_hoist_t *ho, csp_u32 w15_lo, csp_u32 a16_0, csp_u32 e16_0, csp_u32 k19_0, csp_u32 out8[8]) {
    csp_u32 b_s1 = csp_s1(w15_lo), b_s0 = csp_s0(w15_lo);
    csp_u32 b_w22 = w15_lo + ho->w6;
    csp_u32 b_w22_k = b_w22 + 0x5cb0a9dcu;
    csp_u32 c_r17_h = ho->c_r17 + (b_s1 & ~CSP_M3_W17);
    csp_u32 w17_h   = ho->c17   + (b_s1 & ~CSP_M3_W17);
    for (csp_u32 q = 0u; q < 8u; q++) {
        csp_u32 qs = q << 29u;
        out8[q] = r41_v10_r17_40_opt(
            ho, w15_lo | qs, b_s1 ^ csp_s1(qs), b_s0 ^ csp_s0(qs),
            csp_add_top3(a16_0, qs), csp_add_top3(e16_0, qs), csp_add_top3(k19_0, qs),
            c_r17_h, w17_h, b_w22, b_w22_k, qs);
    }
}
#endif
#define R41_SUBS_PER_BATCH (R41_BATCH_B / 64u)
#define R41_OUTERS_PER_BATCH (R41_BATCH_B / R41_V10_DRAWS_PER_OUTER)
_2g(R41_BATCH_B>=_yF,"B>=DPO");
#define R41_BATCHES_PER_OUTER ((R41_V10_DRAWS_PER_OUTER >= R41_BATCH_B) ? (R41_V10_DRAWS_PER_OUTER / R41_BATCH_B) : 1u)
_2g((R41_MAX_CORES%R41_CHUNKS_C)==0u,"R41_MAX_CORES divisible by R41_CHUNKS_C");
_2g((R41_BATCH_B&(R41_BATCH_B-1u))==0u&&R41_BATCH_B>=64u&&R41_BATCH_B<=4096u,"R41_BATCH_B pow2 64..4096");
_2g(_x3>=64u&&_x3<=8192u,"R41_CHUNK_CORES in 64..8192");
_2g(R41_CE_K_STORE==25u,"v8 ONL KEY23 packs inv(24)|k23(23:1)|tag(0)");
_2g(R41_CE_K_SORT>=10u&&R41_CE_K_SORT<=32u,"R41_CE_K_SORT in 10..32");
_2g(R41_CE_ADJ_M>=1u&&R41_CE_ADJ_M<=11u,"R41_CE_ADJ_M in 1..11");
_2g((_yF%R41_BATCH_B)==0u||(R41_BATCH_B%_yF)==0u,"Batch aligned to draws/outer");
_a1 U g_c_A40[R41_MAX_CORES]A32;
#define R41_PAY_BYTES 52u
#define R41_PAY_W256 6656u
_2g(R41_KREY_STRIDE<=2048u,"age fits in 11 bits");
_2g(R41_MAX_CORES*R41_PAY_BYTES==R41_PAY_W256*32u,"pay w256");_a8 _bD{U w[8];}pw256_t;_2g(sizeof(pw256_t)==32u,"w256 sz");_a1 pw256_t g_c_pay[R41_PAY_W256]A32;_a1 U g_buf[R41_MRG_LEN]A32;_a1 U g_d_orig[R41_BATCH_B]A32;_a1 U _xM[8],_xS[16],g_rep_wr7,g_rep_wr8,g_rep_wr9;_a1 u16 _0R=0;_a1 U _Y1=0,_xT=0,_yK=0;AI _a4 pay_rd_w256(U idx,U v[13]){if(idx>=R41_MAX_CORES){_F(i,13)v[i]=0u;Y;}U wi=idx+(idx<<2u)+(idx<<3u),w0=wi>>3u,s=wi&7u;pw256_t a=g_c_pay[w0],b=g_c_pay[w0+1u],c={{0}};if(s>=4u&&w0+2u<R41_PAY_W256)c=g_c_pay[w0+2u];U x[20];_F(i,8){x[i]=a.w[i];x[i+8]=b.w[i];}_F(i,4)x[i+16]=c.w[i];U s4=s&4u,s2=s&2u,s1=s&1u;_F(i,16)x[i]=s4?x[i+4u]:x[i];_F(i,14)x[i]=s2?x[i+2u]:x[i];_F(i,13)v[i]=s1?x[i+1u]:x[i];}AI _a4 pay_wr_w256(U idx,_a7 U v[13]){if(idx>=R41_MAX_CORES)Y;U wi=idx+(idx<<2u)+(idx<<3u),w0=wi>>3u,s=wi&7u;pw256_t a=g_c_pay[w0],b=g_c_pay[w0+1u],c={{0}};if(s>=4u&&w0+2u<R41_PAY_W256)c=g_c_pay[w0+2u];U x[20],y[20];_F(i,8){x[i]=a.w[i];x[i+8]=b.w[i];}_F(i,4)x[i+16]=c.w[i];_F(i,13)y[i]=v[i];y[13]=v[12];U s1=s&1u,s2=s&2u,s4=s&4u;for(U i=12u;i>=1u;i--)y[i]=s1?y[i-1u]:y[i];y[15]=y[13];y[14]=y[12];for(U i=13u;i>=2u;i--)y[i]=s2?y[i-2u]:y[i];_F(i,4)y[16u+i]=y[12u+i];for(U i=15u;i>=4u;i--)y[i]=s4?y[i-4u]:y[i];_F(i,20){U m=(i>=7u&&i<=12u)?1u:(U)(i>=s&&i<s+13u);x[i]=m?y[i]:x[i];}_F(i,8){a.w[i]=x[i];b.w[i]=x[i+8];}_F(i,4)c.w[i]=x[i+16];g_c_pay[w0]=a;g_c_pay[w0+1u]=b;if(s>=4u&&w0+2u<R41_PAY_W256)g_c_pay[w0+2u]=c;}AI _a4 pay_pack_52b(U*d,U ctr0,U ctr1,U ctr2,u16 age,u8 wid,u16 d13_id,u8 uw,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15){U meta=((U)age&0x7FFu)|(((U)wid&7u)<<11)|(((U)d13_id&0x7FFu)<<14)|(((U)uw&0x1Fu)<<25)|((((U)wid>>3)&1)<<30)|((((U)d13_id>>11)&1)<<31);d[0]=ctr0;d[1]=ctr1;d[2]=ctr2;d[3]=meta;d[4]=wl7;d[5]=wl8;d[6]=wl9;d[7]=wl10;d[8]=wl11;d[9]=wl12;d[10]=wl13;d[11]=wl14;d[12]=wl15;}AI _a4 pay_unpack_52b(_a7 U*q,U*ctr0,U*ctr1,U*ctr2,u16*age,u8*wid,u16*d13_id,u8*uw,U wl[9]){*ctr0=q[0];*ctr1=q[1];*ctr2=q[2];U meta=q[3];*age=(u16)(meta&0x7FFu);*wid=(u8)(((meta>>11)&7u)|(((meta>>30)&1)<<3));*d13_id=(u16)(((meta>>14)&0x7FFu)|(((meta>>31)&1u)<<11u));*uw=(u8)((meta>>25)&0x1Fu);_F(i,9)wl[i]=q[4u+i];}
LN void phase1_sort_cores(void){u32 n=_yf;for(U z=n;z<R41_MAX_CORES;z++)g_c_A40[z]=0xFFFFFFFFu;
for(U p=1;p<4096;p<<=1){U pm=p<<1;for(U k=p;k>0;k>>=1){U j0=(k==p)?0u:k,st=k<<1;for(U j=j0;j+k<4096;j+=st){_F(i,k){U lo=j+i,hi=lo+k;if(((lo^hi)<pm)&&hi<n){U a=g_c_A40[lo],b=g_c_A40[hi];if(a>b){g_c_A40[lo]=b;g_c_A40[hi]=a;U pa[13],pb[13];pay_rd_w256(lo,pa);pay_rd_w256(hi,pb);pay_wr_w256(lo,pb);pay_wr_w256(hi,pa);}}}}}}}
#undef R41_CE_MC
#define R41_CE_MC R41_CHUNK_CORES
#undef R41_CE_B
#define R41_CE_B R41_BATCH_B
#undef _Yj
#define _Yj g_buf
#undef _Yk
#define _Yk g_c_A40
#undef R41_CE_MC
#define R41_CE_MC R41_CHUNK_CORES
#undef R41_CE_B
#define R41_CE_B R41_BATCH_B
#undef _Yj
#define _Yj g_buf
#undef _Yk
#define _Yk g_c_A40
#undef R41_P2_INLINE
#define R41_P2_INLINE AI
#undef R41_P2_LOCAL
#define R41_P2_LOCAL LN
#ifndef R41_P2_CE_Z3_V3_C_INC
#define R41_P2_CE_Z3_V3_C_INC
#ifndef R41_CE_MC
#define R41_CE_MC 3072u
#endif
#ifndef R41_CE_B
#define R41_CE_B 2048u
#endif
#ifndef R41_P2_PEEL
#define R41_P2_PEEL 3u
#endif
#ifndef _Yj
#define _Yj g_buf
#endif
#ifndef _Yk
#define _Yk g_c_A40
#endif
#ifndef R41_P2_INLINE
#define R41_P2_INLINE static inline __attribute__((always_inline))
#endif
#ifndef R41_P2_LOCAL
#define R41_P2_LOCAL static __attribute__((noinline))
#endif
#define R41_CE_ACTIVE    (R41_CE_MC + R41_CE_B)
#define R41_CE_KEY_SH    (32u - (R41_CE_K_SORT))
#define R41_CE_STORE_SH  (32u - (R41_CE_K_STORE))
#define R41_CE_STORE_MSK ((R41_CE_K_STORE >= 32u) ? 0xFFFFFFFFu : (0xFFFFFFFFu << R41_CE_STORE_SH))
#define R41_CE_LO_MASK   (((1u << R41_CE_KEY_SH) - 1u) & R41_CE_STORE_MSK)
#define R41_CE_SENTINEL  0xFFFFFFFFu
#define R41_CE_MRG_P     ((R41_CE_MC <= 1024u && R41_CE_B <= 1024u) ? 1024u : \
((R41_CE_MC<=2048&&R41_CE_B<=2048)?2048u:\
((R41_CE_MC<=4096&&R41_CE_B<=4096)?4096u:8192u)))
_2g((R41_CE_B&31u)==0u&&R41_CE_B>=64u,"B mult of 32 and >= 64");
_2g((R41_CE_MC&31u)==0u&&R41_CE_MC>=64u,"MC mult of 32 and >= 64");
_2g((R41_CE_ACTIVE&31u)==0u&&R41_CE_ACTIVE<=16384u,"ACTIVE fits LFSR15 < 32767");
_2g(R41_CE_K_SORT>=8u&&R41_CE_K_SORT<=32u,"K_SORT in 8..32");
_2g(R41_CE_K_STORE==25u&&R41_CE_K_SORT==23u,"KEY23 K_SORT=23 K_STORE=25");
_2g(R41_P2_PEEL==2u||R41_P2_PEEL==3u,"PEEL must be 2 or 3");
_2g(_xN>=R41_CE_MC&&_xN>=R41_CE_B,"MRG_P >= max(MC,B)");
_2g(((_xN-R41_CE_MC)%16u)==0u&&((_xN+R41_CE_B)%16u)==0u,
"oe_back tail requires mod16 alignment");_x7 V _xb(V x){Y (x>>9u)&0x7FFFFFu;}_x7 _a4 r41_p2_cas_sort(V*pa,V*pb){V a=*pa,b=*pb,d=a^b;V sw=(V)((a>>9u)>(b>>9u));V m=d&(0u-sw);*pa=a^m;*pb=b^m;}_x7 _a4 r41_p2_cas_mrg(V*pa,V*pb){V a=*pa,b=*pb,d=a^b;V sw=(V)((a>>9u)>(b>>9u));V m=d&(0u-sw);*pa=a^m;*pb=b^m;}
#define R41_V3_BLK8(OP, b, st) do { \
OP((b)+0u,(b)+0u+(st));OP((b)+1u,(b)+1u+(st));OP((b)+2u,(b)+2u+(st));OP((b)+3u,(b)+3u+(st));\
OP((b)+4u,(b)+4u+(st));OP((b)+5u,(b)+5u+(st));OP((b)+6u,(b)+6u+(st));OP((b)+7u,(b)+7u+(st));\
}while(0)
#define R41_V3_BLK16(OP, b, st) do { R41_V3_BLK8(OP,(b),(st)); R41_V3_BLK8(OP,(b)+8u,(st)); } while (0)
#define R41_V3_BLK32(OP, b, st) do { R41_V3_BLK16(OP,(b),(st)); R41_V3_BLK16(OP,(b)+16u,(st)); } while (0)
#define R41_V3_K4(OP, b) do { OP((b)+0u,(b)+4u); OP((b)+1u,(b)+5u); OP((b)+2u,(b)+6u); OP((b)+3u,(b)+7u); } while (0)
#define R41_V3_K2(OP, b) do { OP((b)+0u,(b)+2u); OP((b)+1u,(b)+3u); } while (0)
#define R41_V3_SORT16_GREEN(OP, g) do { \
OP((g)+0u,(g)+1u);OP((g)+2u,(g)+3u);OP((g)+4u,(g)+5u);OP((g)+6u,(g)+7u);\
OP((g)+8u,(g)+9u);OP((g)+10u,(g)+11u);OP((g)+12u,(g)+13u);OP((g)+14u,(g)+15u);\
OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u);OP((g)+4u,(g)+6u);OP((g)+5u,(g)+7u);\
OP((g)+8u,(g)+10u);OP((g)+9u,(g)+11u);OP((g)+12u,(g)+14u);OP((g)+13u,(g)+15u);\
OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u);\
OP((g)+8u,(g)+12u);OP((g)+9u,(g)+13u);OP((g)+10u,(g)+14u);OP((g)+11u,(g)+15u);\
OP((g)+0u,(g)+8u);OP((g)+1u,(g)+9u);OP((g)+2u,(g)+10u);OP((g)+3u,(g)+11u);\
OP((g)+4u,(g)+12u);OP((g)+5u,(g)+13u);OP((g)+6u,(g)+14u);OP((g)+7u,(g)+15u);\
OP((g)+5u,(g)+10u);OP((g)+6u,(g)+9u);OP((g)+3u,(g)+12u);OP((g)+13u,(g)+14u);\
OP((g)+7u,(g)+11u);OP((g)+1u,(g)+2u);OP((g)+4u,(g)+8u);OP((g)+1u,(g)+4u);\
OP((g)+7u,(g)+13u);OP((g)+2u,(g)+8u);OP((g)+11u,(g)+14u);OP((g)+2u,(g)+4u);\
OP((g)+5u,(g)+6u);OP((g)+9u,(g)+10u);OP((g)+11u,(g)+13u);OP((g)+3u,(g)+8u);\
OP((g)+7u,(g)+12u);OP((g)+6u,(g)+8u);OP((g)+10u,(g)+12u);OP((g)+3u,(g)+5u);\
OP((g)+7u,(g)+9u);OP((g)+3u,(g)+4u);OP((g)+5u,(g)+6u);OP((g)+7u,(g)+8u);\
OP((g)+9u,(g)+10u);OP((g)+11u,(g)+12u);OP((g)+6u,(g)+7u);OP((g)+8u,(g)+9u);\
}while(0)
#define R41_V3_STEP(OP, b) do { \
R41_V3_BLK8(OP,(b)+8u,8u);R41_V3_BLK8(OP,(b)+24u,8u);\
_y4(OP,(b)+4u);_y4(OP,(b)+12u);_y4(OP,(b)+20u);_y4(OP,(b)+28u);\
_xH(OP,(b)+2u);_xH(OP,(b)+6u);_xH(OP,(b)+10u);_xH(OP,(b)+14u);\
_xH(OP,(b)+18u);_xH(OP,(b)+22u);_xH(OP,(b)+26u);_xH(OP,(b)+30u);\
OP((b)+1u,(b)+2u);OP((b)+3u,(b)+4u);OP((b)+5u,(b)+6u);OP((b)+7u,(b)+8u);\
OP((b)+9u,(b)+10u);OP((b)+11u,(b)+12u);OP((b)+13u,(b)+14u);OP((b)+15u,(b)+16u);\
OP((b)+17u,(b)+18u);OP((b)+19u,(b)+20u);OP((b)+21u,(b)+22u);OP((b)+23u,(b)+24u);\
OP((b)+25u,(b)+26u);OP((b)+27u,(b)+28u);OP((b)+29u,(b)+30u);OP((b)+31u,(b)+32u);\
}while(0)
#define R41_V3_EPI(OP, b) do { \
R41_V3_BLK8(OP,(b)+8u,8u);\
_y4(OP,(b)+4u);_y4(OP,(b)+12u);_y4(OP,(b)+20u);\
_xH(OP,(b)+2u);_xH(OP,(b)+6u);_xH(OP,(b)+10u);_xH(OP,(b)+14u);\
_xH(OP,(b)+18u);_xH(OP,(b)+22u);_xH(OP,(b)+26u);\
OP((b)+1u,(b)+2u);OP((b)+3u,(b)+4u);OP((b)+5u,(b)+6u);OP((b)+7u,(b)+8u);\
OP((b)+9u,(b)+10u);OP((b)+11u,(b)+12u);OP((b)+13u,(b)+14u);OP((b)+15u,(b)+16u);\
OP((b)+17u,(b)+18u);OP((b)+19u,(b)+20u);OP((b)+21u,(b)+22u);OP((b)+23u,(b)+24u);\
OP((b)+25u,(b)+26u);OP((b)+27u,(b)+28u);OP((b)+29u,(b)+30u);\
}while(0)
#define _Yi(i, j) r41_p2_cas_mrg(&(_Yj[(i)]), &(_Yj[(j)]))
#define _Ys(i, j) r41_p2_cas_sort(&(_Yj[(i)]), &(_Yj[(j)]))
_x7 _a4 _yq(V off,V n){V end=n-32u,w=0;for(;w!=end;w+=32)R41_V3_STEP(_Yi,off+w);R41_V3_EPI(_Yi,off+end);}_x7 _a4 _yqs(V off,V n){V end=n-32u,w=0;for(;w!=end;w+=32)R41_V3_STEP(_Ys,off+w);R41_V3_EPI(_Ys,off+end);}_x7 _a4 _1S(V ncores){for(V i=0;i<R41_CE_MC;i++){V v=(i<ncores)?(_xb(_Yk[i])<<1u):0x01000000u;_Yj[i]=v;}}R41_P2_LOCAL _a4 _2e(_a4){_a7 V base_mc=R41_CE_MC;for(V g=0;g!=R41_CE_B;g+=16){R41_V3_SORT16_GREEN(_Ys,base_mc+g);}for(V p=16;p<=(R41_CE_B>>1);p<<=1){V blk=p<<1;for(V g=0;g!=R41_CE_B;g+=blk){for(V k=p;k>=16;k>>=1){V lim=blk-k,step=k<<1;for(V s=(k==p)?0u:k;s<lim;s+=step){V b=base_mc+g+s,t=0;for(;t+32u<=k;t+=32)R41_V3_BLK32(_Ys,b+t,k);for(;t!=k;t+=16)R41_V3_BLK16(_Ys,b+t,k);}}_yqs(base_mc+g,blk);}}}R41_P2_LOCAL _a4 _2d(_a4){_a7 V voff=_xN-R41_CE_MC;_a7 V vtot=_xN+R41_CE_B;for(V k=_xN;k>=16;k>>=1){V lim=(_xN<<1)-k,step=k<<1;for(V s=(k==_xN)?0u:k;s<lim;s+=step){V v_lo=(s<voff)?voff:s;V v_hi=s+k;if(v_hi+k>vtot)v_hi=(vtot>k)?(vtot-k):0u;if(v_hi>v_lo){V p0=v_lo-voff,p1=v_hi-voff;for(;p0+32u<=p1;p0+=32)R41_V3_BLK32(_Yi,p0,k);for(;p0+16u<=p1;p0+=16)R41_V3_BLK16(_Yi,p0,k);for(;p0+8u<=p1;p0+=8)R41_V3_BLK8(_Yi,p0,k);for(;p0!=p1;p0++)_Yi(p0,p0+k);}}}_yq(0u,R41_CE_ACTIVE);}
#define R41_P2_IS_REAL(k) (((k) & 0x01000000u) == 0u)
#ifndef R41_P2_CNT_CAP
#define R41_P2_CNT_CAP 16u
#endif
#if R41_P2_PEEL == 3u
_a1 V _xU=0;_x7 V _xO(V q,V n,V sh,V _x9,V k0,V top0,V k1,V k2,V k3,V k4,V k5,V k6,V k7,V k8,V t1,V t2,V t3,V t4,V t5,V t6,V t7,V t8){if(!_bE(k0))Y 0u;V lo0=k0&_x9,tg0=k0&1u;V hit=_bE(k1)?(V)((lo0==(k1&_x9))&(tg0!=(k1&1u))):0u;if(!hit&&t1){hit=_bE(k2)?(V)((lo0==(k2&_x9))&(tg0!=(k2&1u))):0u;if(!hit&&t2){hit=_bE(k3)?(V)((lo0==(k3&_x9))&(tg0!=(k3&1u))):0u;if(!hit&&t3){hit=_bE(k4)?(V)((lo0==(k4&_x9))&(tg0!=(k4&1u))):0u;if(!hit&&t4){hit=_bE(k5)?(V)((lo0==(k5&_x9))&(tg0!=(k5&1u))):0u;if(!hit&&t5){hit=_bE(k6)?(V)((lo0==(k6&_x9))&(tg0!=(k6&1u))):0u;if(!hit&&t6){hit=_bE(k7)?(V)((lo0==(k7&_x9))&(tg0!=(k7&1u))):0u;if(!hit&&t7){hit=_bE(k8)?(V)((lo0==(k8&_x9))&(tg0!=(k8&1u))):0u;if(!hit&&t8&&_xU<_10){_aS V j=q+9u;for(U _it=0;_it<7&&j<lim&&_xU<_10;_it++){_xU++;V kj=_Yj[j];if(top0!=(kj>>sh))break;if(_bE(kj)&&lo0==(kj&_x9)&&tg0!=(kj&1u)){hit=1;break;}j++;}}}}}}}}}Y hit;}
#endif
_a1 V _xt=0,g_p2_n_eval_macro=0;_a1 V _yL[_xu];R41_P2_LOCAL V _13(_a4){_yK=0;_a7 V n=R41_CE_ACTIVE;_a7 V sh=9u;_a7 V _x9=0x1FEu;V nh=0,last_k=0,_yd=0;V k0=_Yj[0],top0=k0>>sh;V k1=_Yj[1],top1=k1>>sh;V k2=_Yj[2],top2=k2>>sh;V k3=_Yj[3],top3=k3>>sh;V k4=_Yj[4],top4=k4>>sh;V k5=_Yj[5],top5=k5>>sh;V k6=_Yj[6],top6=k6>>sh;V k7=_Yj[7],top7=k7>>sh;V t0=(top0==top1),t1=(top1==top2),t2=(top2==top3),t3=(top3==top4),t4=(top4==top5),t5=(top5==top6),t6=(top6==top7);for(V q=0;q+12u<=n&&q<R41_CE_ACTIVE;q+=4){V k8=_Yj[q+8u],top8=k8>>sh;V k9=_Yj[q+9u],top9=k9>>sh;V k10=_Yj[q+10u],top10=k10>>sh;V k11=_Yj[q+11u],top11=k11>>sh;V t7=(top7==top8),t8=(top8==top9),t9=(top9==top10),t10=(top10==top11);if((t0|t1|t2|t3)&&nh<_xu&&_xt<_xV){if(t0&&(!_yd||(k0>>1u)!=last_k)&&nh<_xu&&_yK<_yi&&_xt<_xV){_cX if(_xO(q+0u,n,sh,_x9,k0,top0,k1,k2,k3,k4,k5,k6,k7,k8,t1,t2,t3,t4,t5,t6,t7,t8)){_ce _yL[nh]=(k0>>1u)&0x7FFFFFu;last_k=k0>>1u;_yd=1;nh++;}}if(t1&&(!_yd||(k1>>1u)!=last_k)&&nh<_xu&&_yK<_yi&&_xt<_xV){_cX if(_xO(q+1u,n,sh,_x9,k1,top1,k2,k3,k4,k5,k6,k7,k8,k9,t2,t3,t4,t5,t6,t7,t8,t9)){_ce _yL[nh]=(k1>>1u)&0x7FFFFFu;last_k=k1>>1u;_yd=1;nh++;}}if(t2&&(!_yd||(k2>>1u)!=last_k)&&nh<_xu&&_yK<_yi&&_xt<_xV){_cX if(_xO(q+2u,n,sh,_x9,k2,top2,k3,k4,k5,k6,k7,k8,k9,k10,t3,t4,t5,t6,t7,t8,t9,t10)){_ce _yL[nh]=(k2>>1u)&0x7FFFFFu;last_k=k2>>1u;_yd=1;nh++;}}if(t3&&(!_yd||(k3>>1u)!=last_k)&&nh<_xu&&_yK<_yi&&_xt<_xV){_cX if(_xO(q+3u,n,sh,_x9,k3,top3,k4,k5,k6,k7,k8,k9,k10,k11,t4,t5,t6,t7,t8,t9,t10,(q+12u<n&&t10)?1u:0u)){_ce _yL[nh]=(k3>>1u)&0x7FFFFFu;last_k=k3>>1u;_yd=1;nh++;}}}k0=k4;top0=top4;k1=k5;top1=top5;k2=k6;top2=top6;k3=k7;top3=top7;k4=k8;top4=top8;k5=k9;top5=top9;k6=k10;top6=top10;k7=k11;top7=top11;t0=t4;t1=t5;t2=t6;t3=t7;t4=t8;t5=t9;t6=t10;}V rk[8]={k0,k1,k2,k3,k4,k5,k6,k7},rt[8]={t0,t1,t2,t3,t4,t5,t6,0u};for(V i=0;i<7&&nh<_xu;i++){V ki=rk[i],ti=ki>>sh;if(rt[i]&&_bE(ki)&&(!_yd||(ki>>1u)!=last_k)&&_yK<_yi&&_xt<_xV){_cX V lo0=ki&_x9,tg0=ki&1u,hit=0;for(V j=i+1u;j<8&&!hit;j++){if((rk[j]>>sh)!=ti)break;if(_bE(rk[j])&&(rk[j]&_x9)==lo0&&tg0!=(rk[j]&1u))hit=1;}if(hit){_ce _yL[nh]=(ki>>1u)&0x7FFFFFu;last_k=ki>>1u;_yd=1;nh++;}}}Y nh;}_x7 _a4 r41_v3_csa3(V a,V b,V c,V*so,V*co){V t=a^b;*so=t^c;*co=(((a&b)^(t&c))<<1);}
#undef _Yi
#endif
LN _a4 _15(_a7 _xD*ho,U bi_lo,U dst_sb){U dst_base=R41_CE_MC+(dst_sb<<6);_F(q_mid,8){U w15_lo=((bi_lo<<3)|q_mid)<<R41_V10_Z15;U a16_0=ho->a16_base+w15_lo;U e16_0=ho->e16_base+w15_lo;U k19_0=ho->_2t+w15_lo;U out8[8];
#if R41_V10_USE_LOOP
_aT
#else
_aU
#endif
U v76_db=(dst_sb<<6)+(q_mid<<3),base=dst_base+(q_mid<<3);U k0=_xb(out8[0]),k1=_xb(out8[1]),k2=_xb(out8[2]),k3=_xb(out8[3]),k4=_xb(out8[4]),k5=_xb(out8[5]),k6=_xb(out8[6]),k7=_xb(out8[7]);g_d_orig[v76_db+0u]=k0;g_d_orig[v76_db+1u]=k1;g_d_orig[v76_db+2u]=k2;g_d_orig[v76_db+3u]=k3;g_d_orig[v76_db+4u]=k4;g_d_orig[v76_db+5u]=k5;g_d_orig[v76_db+6u]=k6;g_d_orig[v76_db+7u]=k7;g_buf[base+0u]=(k0<<1u)|1u;g_buf[base+1u]=(k1<<1u)|1u;g_buf[base+2u]=(k2<<1u)|1u;g_buf[base+3u]=(k3<<1u)|1u;g_buf[base+4u]=(k4<<1u)|1u;g_buf[base+5u]=(k5<<1u)|1u;g_buf[base+6u]=(k6<<1u)|1u;g_buf[base+7u]=(k7<<1u)|1u;}}
_a1 U g_rk_a0l,g_rk_a1l,g_rk_a0h,g_rk_a1h,g_rk_seen,g_rk_has2;
_a1 U g_rk_w[64]A32;
#define R9K_L1(K,MSK) do{U _e=((((g_rk_w[(K)])^hit)&(MSK))==0u)?1u:0u;U _h1=_e&(seen^1u),_h2=_e&seen&(has2^1u);has2|=_h2;seen|=_e;b_h1|=_h1;b_h2|=_h2;bl0|=(0u-_h1)&(K);bl1|=(0u-_h2)&(K);}while(0)
#define R9K_L8(O,MSK) do{R9K_L1((O)+0u,MSK);R9K_L1((O)+1u,MSK);R9K_L1((O)+2u,MSK);R9K_L1((O)+3u,MSK);R9K_L1((O)+4u,MSK);R9K_L1((O)+5u,MSK);R9K_L1((O)+6u,MSK);R9K_L1((O)+7u,MSK);}while(0)
LN _a4 r9k_blk64_d23(U jh,U hit){U seen=g_rk_seen,has2=g_rk_has2,b_h1=0u,b_h2=0u,bl0=0u,bl1=0u;R9K_L8(0u,0x00FFFFFFu);R9K_L8(8u,0x00FFFFFFu);R9K_L8(16u,0x00FFFFFFu);R9K_L8(24u,0x00FFFFFFu);R9K_L8(32u,0x00FFFFFFu);R9K_L8(40u,0x00FFFFFFu);R9K_L8(48u,0x00FFFFFFu);R9K_L8(56u,0x00FFFFFFu);g_rk_a0l|=bl0;g_rk_a1l|=bl1;g_rk_a0h|=(0u-b_h1)&jh;g_rk_a1h|=(0u-b_h2)&jh;g_rk_seen=seen;g_rk_has2=has2;}
LN _a4 r9k_blk64_a40(U jh,U hit){U seen=g_rk_seen,has2=g_rk_has2,b_h1=0u,b_h2=0u,bl0=0u,bl1=0u;R9K_L8(0u,0xFFFFFFFFu);R9K_L8(8u,0xFFFFFFFFu);R9K_L8(16u,0xFFFFFFFFu);R9K_L8(24u,0xFFFFFFFFu);R9K_L8(32u,0xFFFFFFFFu);R9K_L8(40u,0xFFFFFFFFu);R9K_L8(48u,0xFFFFFFFFu);R9K_L8(56u,0xFFFFFFFFu);g_rk_a0l|=bl0;g_rk_a1l|=bl1;g_rk_a0h|=(0u-b_h1)&jh;g_rk_a1h|=(0u-b_h2)&jh;g_rk_seen=seen;g_rk_has2=has2;}
#undef R9K_L1
#undef R9K_L8
#define R9K_W8(ARR,B,O) do{g_rk_w[(O)+0u]=(ARR)[(B)+0u];g_rk_w[(O)+1u]=(ARR)[(B)+1u];g_rk_w[(O)+2u]=(ARR)[(B)+2u];g_rk_w[(O)+3u]=(ARR)[(B)+3u];g_rk_w[(O)+4u]=(ARR)[(B)+4u];g_rk_w[(O)+5u]=(ARR)[(B)+5u];g_rk_w[(O)+6u]=(ARR)[(B)+6u];g_rk_w[(O)+7u]=(ARR)[(B)+7u];}while(0)
#define R9K_C1(ARR,FN,J) do{R9K_W8(ARR,(J)*64u+0u,0u);R9K_W8(ARR,(J)*64u+8u,8u);R9K_W8(ARR,(J)*64u+16u,16u);R9K_W8(ARR,(J)*64u+24u,24u);R9K_W8(ARR,(J)*64u+32u,32u);R9K_W8(ARR,(J)*64u+40u,40u);R9K_W8(ARR,(J)*64u+48u,48u);R9K_W8(ARR,(J)*64u+56u,56u);FN((J),hit);}while(0)
#define R9K_C4(ARR,FN,J) do{R9K_C1(ARR,FN,(J)+0u);R9K_C1(ARR,FN,(J)+1u);R9K_C1(ARR,FN,(J)+2u);R9K_C1(ARR,FN,(J)+3u);}while(0)
#define R9K_C16(ARR,FN,J) do{R9K_C4(ARR,FN,(J)+0u);R9K_C4(ARR,FN,(J)+4u);R9K_C4(ARR,FN,(J)+8u);R9K_C4(ARR,FN,(J)+12u);}while(0)
LN _a4 r9k_recover_d_2slot(U hit,U*i0,U*i1,U*h2){g_rk_a0l=0u;g_rk_a1l=0u;g_rk_a0h=0u;g_rk_a1h=0u;g_rk_seen=0u;g_rk_has2=0u;R9K_C16(g_d_orig,r9k_blk64_d23,0u);R9K_C16(g_d_orig,r9k_blk64_d23,16u);*i0=g_rk_a0l|(g_rk_a0h<<6u);*i1=g_rk_a1l|(g_rk_a1h<<6u);*h2=g_rk_has2;}
LN U r9k_recover_c_a40_2slot(U hit,U*i0,U*i1,U*h2){g_rk_a0l=0u;g_rk_a1l=0u;g_rk_a0h=0u;g_rk_a1h=0u;g_rk_seen=0u;g_rk_has2=0u;R9K_C16(g_c_A40,r9k_blk64_a40,0u);R9K_C16(g_c_A40,r9k_blk64_a40,16u);R9K_C16(g_c_A40,r9k_blk64_a40,32u);R9K_C4(g_c_A40,r9k_blk64_a40,48u);R9K_C4(g_c_A40,r9k_blk64_a40,52u);R9K_C4(g_c_A40,r9k_blk64_a40,56u);*i0=g_rk_a0l|(g_rk_a0h<<6u);*i1=g_rk_a1l|(g_rk_a1h<<6u);*h2=g_rk_has2;Y g_rk_seen;}
#undef R9K_W8
#undef R9K_C1
#undef R9K_C4
#undef R9K_C16
LN _a4 copy_chunk_cores(U ch){if(ch==0&&R41_CHUNKS_C==1){_1S(_yf);Y;}U base=ch*_x3;_F(i,_x3){U ci=base+i;g_buf[i]=(ci<_yf)?(_xb(g_c_A40[ci])<<1u):0x01000000u;}}LN _a4 oddeven_sort_B_draws_asc(_a4){_2e();}LN _a4 oddeven_merge_asc(_a4){_2d();}
#endif
_a1 U _K3=0,_K6=0,_2j[2]={0u,0u};_a1 U _0A=0,_xi=0,_xZ=0,g_p2_n_replay=0,_yW=0;_a1 u64 g_ring_w[12][64]A32;_a1 U g_ring_hi[12],g_ring_cap[12];
#define _R4(c127) ((u32)((((u64)(c127))*127ULL+4095ULL)>>12u))
#define R41_RTICK(ID) do{u64*_rw=g_ring_w[(ID)];u64 _c=_rw[0]&1ULL;for(U _ri=0u;_ri<63u;_ri++)_rw[_ri]=(_rw[_ri]>>1u)|((_rw[_ri+1u]&1ULL)<<63u);_rw[63u]=(_rw[63u]>>1u)|(_c<<63u);if(_rw[0]&1ULL){U _h=g_ring_hi[(ID)]+1u;g_ring_hi[(ID)]=_h;if(_h>=g_ring_cap[(ID)])_xi=1;}}while(0)
AI _a4 r41_ring64x64_init_blk(_a4){_xi=0;_xX=0;for(U _id=0u;_id<12u;_id++){g_ring_w[_id][0]=1ULL;for(U _j=1u;_j<64u;_j++)g_ring_w[_id][_j]=0ULL;g_ring_hi[_id]=0u;}g_ring_cap[0]=_R4(P1_CAP_HF14_BLK_127);g_ring_cap[1]=_R4(P1_CAP_LO11_BLK_127);g_ring_cap[2]=_R4(P1_CAP_W14N_BLK_127);g_ring_cap[3]=_R4(P1_CAP_S12_PRE_ALL_127);g_ring_cap[4]=_R4(P1_CAP_S12_CAR_ALL_127);g_ring_cap[5]=_R4(P1_CAP_S12_K1_2S_127);g_ring_cap[6]=_R4(P1_CAP_S12_K2_2S_127);g_ring_cap[7]=_R4(P1_CAP_S12_PK6_127);g_ring_cap[8]=_R4(P1_CAP_S12_MRG_FAST_127);g_ring_cap[9]=_R4(P1_CAP_S12_MRG_U64_127);g_ring_cap[10]=_R4(P1_CAP_S15_BLK_127);g_ring_cap[11]=_R4(P1_CAP_S_UF_BLK_127);}_a1 U _0z=0,g_win_n_g1=0;u8 _0Q[128]A32;u8 _0P[128]A32;U _0W=0;_a8 _bD{U a1p,a1q,a2p,a2q;U e1p,e1q,e2p,e2q;U CA1,CA2,CE1,CE2;U rhs;}lsbeq_t;_a8 _bD{U a1_mb,a1_mx,a2_mb,a2_mx;U e1_cb,e1_ce,e2_cb,e2_ce;U ca1,ca2,ce1,ce2,rhs;u64 cur;}_2m;_a8 _bD{U ok,w,cap_hit;}root1_t;_a8 _bD{U _i,_h,_xv,_xw,_O,_I;U _e,_b,_d,_a,_N,_M;U _k,_g,_j,_f,AR8,AL8,ER12,EL12,rhs14;U dba1,dba2,_m,_l;}_c;_a1 _c _Z2;AI u64 _J9(U E_lanes,U O_lanes,U A,U B,U C,U D,U br_m,U ba1,U ba2,U be1,U be2,U u){U p1=A^B,g1=A&B,p2=C^D,g2=C&D;_ca U p_odd=(s0_^br_m)&_a3;U g_sub=((~s0_)&br_m)&_a3;U t1=(k1^g_sub)&_a3;U t2=(k2^((~k1)&g_sub))&_a3;U p_odd32=p_odd|(p_odd<<16);U t1_32=t1|(t1<<16),t2_32=t2|(t2<<16);U is_O=O_lanes&p_odd32;U act=(E_lanes&~p_odd32)|is_O;U u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);U an2=act&~u2,ay2=act&u2;U m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;U nxt_lo=(m00&_a3)|(m11>>16)|((m01<<16)|(m00&0xFFFF0000u));U nxt_hi=(m10&_a3)|(m01>>16)|((m11<<16)|(m10&0xFFFF0000u));u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32);if(u==0){nxt=ba1?nxt:((nxt|(nxt>>8))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1))&0x5555555555555555ULL);}else{nxt=ba1?((nxt|(nxt<<8))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1))&0xAAAAAAAAAAAAAAAAULL):nxt;}Y nxt;}AI u64 _R3(u64 v_nxt,U A,U B,U C,U D,U br_m,U ba1,U ba2,U be1,U be2,U u){u64 v=v_nxt;if(u==0){{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1));}{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2));}{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4));}{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8));}}else{{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1)):v;}{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2)):v;}{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4)):v;}{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8)):v;}}U p1=A^B,g1=A&B,p2=C^D,g2=C&D;_ca U p_odd=(s0_^br_m)&_a3,g_sub=((~s0_)&br_m)&_a3;U t1=(k1^g_sub)&_a3,t2=(k2^((~k1)&g_sub))&_a3;U v0=(U)(v&0xFFFFULL),v1=(U)((v>>16)&0xFFFFULL);U v2=(U)((v>>32)&0xFFFFULL),v3=(U)((v>>48)&0xFFFFULL);U m00=(~t2&~t1)&_a3,m01=(~t2&t1)&_a3;U m10=(t2&~t1)&_a3,m11=(t2&t1)&_a3;U c0=(~p_odd)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));U mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);U c2=(~p_odd)&mid;U c1=p_odd&mid;U c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));Y(u64)c0|((u64)c1<<16)|((u64)c2<<32)|((u64)c3<<48);}AI U bit_u64_const(u64 x,U idx){x=(idx&32u)?(x>>32):x;x=(idx&16u)?(x>>16):x;x=(idx&8u)?(x>>8):x;x=(idx&4u)?(x>>4):x;x=(idx&2u)?(x>>2):x;x=(idx&1)?(x>>1):x;Y(U)(x&1ULL);}AI _2m bw_step1(_2m st){U E_lanes=(U)(st.cur&0xFFFFULL)|(U)((st.cur>>16)&0xFFFF0000ULL);U O_lanes=(U)((st.cur>>16)&0xFFFFULL)|(U)((st.cur>>32)&0xFFFF0000ULL);U ba1=st.ca1&1,ba2=st.ca2&1,be1=st.ce1&1,be2=st.ce2&1,br=st.rhs&1;U br_m=br?_a3:0u;U a1_mx=(st.a1_mx&1)?_a3:0u,A0=(st.a1_mb&1)?_a3:(a1_mx&(ba1?0x00FFu:0xFF00u));U e2_ce=(st.e2_ce&1)?_a3:0u,B0=(st.e2_cb&1)?_a3:(e2_ce&(be2?0x5555u:0xAAAAu));U a2_mx=(st.a2_mx&1)?_a3:0u,C0=(~((st.a2_mb&1)?_a3:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&_a3;U e1_ce=(st.e1_ce&1)?_a3:0u,D0=(~((st.e1_cb&1)?_a3:(e1_ce&(be1?0x3333u:0xCCCCu))))&_a3;st.cur=_J9(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)|_J9(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);st.a1_mb>>=1;st.a1_mx>>=1;st.a2_mb>>=1;st.a2_mx>>=1;st.e1_cb>>=1;st.e1_ce>>=1;st.e2_cb>>=1;st.e2_ce>>=1;st.ca1>>=1;st.ca2>>=1;st.ce1>>=1;st.ce2>>=1;st.rhs>>=1;Y st;}AI _2m bw_stream_init(lsbeq_t eq){_2m st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32;Y st;}LN U _yG(lsbeq_t eq){_2m st=bw_stream_init(eq);_F(b,32){st=bw_step1(st);if(!st.cur)Y 0u;}Y 1u;}LN U _y5(lsbeq_t eq,U fmode,U bank_bit,U _yP,U d_max,U max_iters,U dw10,U dw12){U a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;U a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;U e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;U e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;U ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32;_2u[0].v=cur;_F(b,32){_b7 U E_lanes=(U)(cur&0xFFFFULL)|(U)((cur>>16)&0xFFFF0000ULL);U O_lanes=(U)((cur>>16)&0xFFFFULL)|(U)((cur>>32)&0xFFFF0000ULL);U br_m=br_?_a3:0u;_bZ _bY _bU _bT cur=_J9(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|_J9(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);_2u[b+1u].v=cur;if(!cur)Y 0u;a1_mb_w=rr32(a1_mb_w,1u);a1_mx_w=rr32(a1_mx_w,1u);a2_mb_w=rr32(a2_mb_w,1u);a2_mx_w=rr32(a2_mx_w,1u);e1_cb_w=rr32(e1_cb_w,1u);e1_ce_w=rr32(e1_ce_w,1u);e2_cb_w=rr32(e2_cb_w,1u);e2_ce_w=rr32(e2_ce_w,1u);ca1_w=rr32(ca1_w,1u);ca2_w=rr32(ca2_w,1u);_ci _ch _cg}u64 vnext=_2u[32].v;_2v[32].v=vnext;_F(step,32){U b=31u-step;_cA _cz _cy _cx _cw _cv _cu _ct _da _cZ _bX _bW _bV _b7 U br_m=br_?_a3:0u;_bZ _bY _bU _bT u64 rev=_R3(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|_R3(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);vnext=_2u[b].v&rev;_2v[b].v=vnext;}if((_2v[0].v&(1ULL<<32))==0ULL)Y 0u;U sp=0,acc=0,vis=0,cnt=0,high_deg=0;_2r[0].v=2;for(U iter=0;iter<max_iters&&sp<=32;iter++){if(_0A==0)Y 0u;_0A--;if(sp==32){if(vis>=d_max){high_deg=1;break;}vis++;U w=0u-acc;U ok=0;{U _d11_c=_ys((U)(_yT&7u));if(fmode==12)ok=(((_xQ(w,dw12)+_d11_c)&_a5)==0)?1u:0u;else if(fmode==11)ok=(((_xQ(w,_d11_c)+dw10-B31_DK)&_a5)==0)?1u:0u;}if(ok&&cnt<_yP){_Y9[(bank_bit<<12)|cnt].v=w;cnt++;}sp--;acc<<=1;_cA _cz _cy _cx _cw _cv _cu _ct _da _cZ _bX _bW _bV _a2;}U packed=(U)_2r[sp].v;U u=packed>>6;if(u>=2){sp--;if(sp<=32){acc<<=1;_cA _cz _cy _cx _cw _cv _cu _ct _da _cZ _bX _bW _bV}_a2;}U s=packed&63u;_2r[sp].v=(u8)(((u+1u)<<6)|s);U c_a1=(s>>5)&1,c_a2=(s>>4)&1,c_e1=(s>>3)&1,c_e2=(s>>2)&1;U sa1=(ca1_w&1)+u+c_a1,sa2=(ca2_w&1)+u+c_a2;U se1=(ce1_w&1)+u+c_e1,se2=(ce2_w&1)+u+c_e2;U sum_u=6u+(s&3u)+((a1_mb_w&1)^((a1_mx_w&1)&(sa1&1)))+((e2_cb_w&1)^((e2_ce_w&1)&(se2&1)))-((a2_mb_w&1)^((a2_mx_w&1)&(sa2&1)))-((e1_cb_w&1)^((e1_ce_w&1)&(se1&1)))-(rhs_w&1);if((sum_u&1)==0){U nceq=((sum_u>>1)-2u)&3u;U lane=((sa1>>1)<<3)|((sa2>>1)<<2)|((se1>>1)<<1)|(se2>>1);U sw=(nceq<<4)|lane;if(bit_u64_const(_2v[sp+1u].v,sw)){sp++;_2r[sp].v=(u8)((lane<<2)|nceq);acc=(acc>>1)|(u<<31);a1_mb_w=rr32(a1_mb_w,1u);a1_mx_w=rr32(a1_mx_w,1u);a2_mb_w=rr32(a2_mb_w,1u);a2_mx_w=rr32(a2_mx_w,1u);e1_cb_w=rr32(e1_cb_w,1u);e1_ce_w=rr32(e1_ce_w,1u);e2_cb_w=rr32(e2_cb_w,1u);e2_ce_w=rr32(e2_ce_w,1u);ca1_w=rr32(ca1_w,1u);ca2_w=rr32(ca2_w,1u);_ci _ch _cg}}}if(high_deg||sp<=32)Y 0u;Y cnt;}_a8 _bD{u64 w0,w1,w2,w3,w4,w5,w6,w7;u16 w8;}_X9;AI U _X3(u16 x,U i){x=(i&8u)?(u16)(x>>8):x;u8 y=(u8)x;y=(i&4u)?(u8)(y>>4):y;y=(i&2u)?(u8)(y>>2):y;y=(i&1)?(u8)(y>>1):y;Y(U)(y&1);}AI u16 _X4(U i){u16 m=(i&8u)?0x0100u:1u;m=(i&4u)?(u16)(m<<4):m;m=(i&2u)?(u16)(m<<2):m;m=(i&1)?(u16)(m<<1):m;Y m;}AI U _X5(u8 x,U i){x=(i&4u)?(u8)(x>>4):x;x=(i&2u)?(u8)(x>>2):x;x=(i&1)?(u8)(x>>1):x;Y(U)(x&1);}AI u8 _X6(U i){u8 m=(i&4u)?0x10u:1u;m=(i&2u)?(u8)(m<<2):m;m=(i&1)?(u8)(m<<1):m;Y m;}AI _a4 _X0(_X9*r,u16 v){r->w8=(u16)(r->w7>>48);r->w7=(r->w7<<16)|(r->w6>>48);r->w6=(r->w6<<16)|(r->w5>>48);r->w5=(r->w5<<16)|(r->w4>>48);r->w4=(r->w4<<16)|(r->w3>>48);r->w3=(r->w3<<16)|(r->w2>>48);r->w2=(r->w2<<16)|(r->w1>>48);r->w1=(r->w1<<16)|(r->w0>>48);r->w0=(r->w0<<16)|(u64)v;}AI _a4 _X1(_X9*r){u16 t=(u16)r->w0;r->w0=(r->w0>>16)|(r->w1<<48);r->w1=(r->w1>>16)|(r->w2<<48);r->w2=(r->w2>>16)|(r->w3<<48);r->w3=(r->w3>>16)|(r->w4<<48);r->w4=(r->w4>>16)|(r->w5<<48);r->w5=(r->w5>>16)|(r->w6<<48);r->w6=(r->w6>>16)|(r->w7<<48);r->w7=(r->w7>>16)|((u64)r->w8<<48);r->w8=t;}AI _a4 _X2(_X9*r){u16 t=r->w8;r->w8=(u16)(r->w7>>48);r->w7=(r->w7<<16)|(r->w6>>48);r->w6=(r->w6<<16)|(r->w5>>48);r->w5=(r->w5<<16)|(r->w4>>48);r->w4=(r->w4<<16)|(r->w3>>48);r->w3=(r->w3<<16)|(r->w2>>48);r->w2=(r->w2<<16)|(r->w1>>48);r->w1=(r->w1<<16)|(r->w0>>48);r->w0=(r->w0<<16)|(u64)t;}AI u16 _X7(u16 cm,U be1,U be2,U br,U rmb,U c1b,U c1e,U c2b,U c2e){u16 nx=0;_F(s,16)if(_X3(cm,s)){U ce1=(s>>3)&1,ce2=(s>>2)&1;_F(u,2){U se1=be1+u+ce1,se2=be2+u+ce2;_cd if(!rmb||(su&1)==0){_bR nx|=_X4(ns);}}}Y nx;}AI u16 _X8(u16 cm,u16 vn,U be1,U be2,U br,U rmb,U c1b,U c1e,U c2b,U c2e){u16 vm=0;_F(s,16)if(_X3(cm,s)){U ce1=(s>>3)&1,ce2=(s>>2)&1;_F(u,2){U se1=be1+u+ce1,se2=be2+u+ce2;_cd if(!rmb||(su&1)==0){_bR if(_X3(vn,ns))vm|=_X4(s);}}}Y vm;}AI u8 s3_step8(u8 cm,U dch_u,U dwb,U sL,U sR){u8 nx=0;_F(s,8)if(_X5(cm,s)){U cw=(s>>2)&1;_F(wb,2){U sr=wb+dwb+cw,rb=sr&1,ncw=sr>>1;U su=dch_u+(s&3u)+(sL^wb)-(sR^rb);if((su&1)==0){_cb nx|=_X6(ns);}}}Y nx;}AI u8 s3_rev8(u8 cm,u8 vn,U dch_u,U dwb,U sL,U sR){u8 vm=0;_F(s,8)if(_X5(cm,s)){U cw=(s>>2)&1;_F(wb,2){U sr=wb+dwb+cw,rb=sr&1,ncw=sr>>1;U su=dch_u+(s&3u)+(sL^wb)-(sR^rb);if((su&1)==0){_cb if(_X5(vn,ns))vm|=_X6(s);}}}Y vm;}LN root1_t _1G(U er,U era,U el,U ela,U c2,U c1,U rhs,U msk,U dw,U tgt,U it_lim,U vis_lim,w_u32_t*out_buf,U _yP){U ce1_w=c1,ce2_w=c2,rhs_w=rhs,msk_w=msk,ec1=el&ela,ee1=~el,ec2=er&era,ee2=~er;_X9 reach={0},vrev={0};u16 cur=4;_X0(&reach,cur);_F(b,32){_b4 _X0(&reach,cur);_ci _ch _cg msk_w=rr32(msk_w,1u);ec1=rr32(ec1,1u);ee1=rr32(ee1,1u);ec2=rr32(ec2,1u);ee2=rr32(ee2,1u);}u16 vn=(u16)reach.w0;_X0(&vrev,vn);_F(step,32){_X1(&reach);_de ec2=rl32(ec2,1u);ee2=rl32(ee2,1u);vn=_X8((u16)reach.w0,vn,ce1_w&1,ce2_w&1,rhs_w&1,msk_w&1,ec1&1,ee1&1,ec2&1,ee2&1);_X0(&vrev,vn);}root1_t res={0u,0u,0u};if(!((vrev.w0>>2)&1))Y res;u64 st_lo=2ULL,st_hi=0ULL,u_sh=0ULL;U acc=0,sp=0,vis=0;for(U iter=0;iter<it_lim&&sp<=32&&vis<vis_lim;iter++){if(sp==32){vis++;U w=0u-acc;if(((_xQ(w,dw)+tgt)&_a5)==0){if(out_buf){out_buf[res.w].v=w;res.w++;res.ok=1;if(res.w>=_yP){res.cap_hit=1;Y res;}}else{res.ok=1;res.w=w;Y res;}}sp--;acc<<=1;_X2(&vrev);_de ec2=rl32(ec2,1u);ee2=rl32(ee2,1u);_a2;}U u=(U)(u_sh&3ULL);if(u>=2){sp--;if(sp<=32){acc<<=1;st_lo=(st_lo>>4)|(st_hi<<60);st_hi>>=4;u_sh>>=2;_X2(&vrev);_de ec2=rl32(ec2,1u);ee2=rl32(ee2,1u);}_a2;}u_sh=(u_sh&~3ULL)|(u64)(u+1u);U s=(U)(st_lo&15ULL),ce1=(s>>3)&1,ce2=(s>>2)&1;U se1=(ce1_w&1)+u+ce1,se2=(ce2_w&1)+u+ce2;U su=6u+(s&3u)+((ec2&1)^((ee2&1)&(se2&1)))-((ec1&1)^((ee1&1)&(se1&1)))-(rhs_w&1);U rmb=msk_w&1;if(!rmb||(su&1)==0){_bR if(_X3((u16)(vrev.w0>>16),ns)){if(sp<31){st_hi=(st_hi<<4)|(st_lo>>60);st_lo=(st_lo<<4)|(u64)ns;u_sh<<=2;}sp++;acc=(acc>>1)|(u<<31);_X1(&vrev);_ci _ch _cg msk_w=rr32(msk_w,1u);ec1=rr32(ec1,1u);ee1=rr32(ee1,1u);ec2=rr32(ec2,1u);ee2=rr32(ee2,1u);}}}if(sp<=32)res.cap_hit=1;Y res;}LN root1_t _17(U er8,U er7,U el8,U el7,U ce6r_md10,U ce6l,U rhs10,U y10,U dw10,w_u32_t*out_buf,U _yP){Y _1G(er8,er7,el8,el7,ce6r_md10,ce6l,rhs10,_bF,dw10,0u-y10,P1_R10_DFS_ITERS,P1_R10_DFS_CAP,out_buf,_yP);}LN U count_cheq2_exists(U er5,U el5,U e4,U ce3r_md7,U ce3l,U rhs7){U ce1_w=ce3l,ce2_w=ce3r_md7,rhs_w=rhs7,msk_w=P1_R6_MASK;U ec1=el5&e4,ee1=~el5,ec2=er5&e4,ee2=~er5;u16 cur=4;_F(b,32){_b4 if(!cur)Y 0u;ce1_w>>=1;ce2_w>>=1;rhs_w>>=1;msk_w>>=1;ec1>>=1;ee1>>=1;ec2>>=1;ee2>>=1;}Y 1u;}LN root1_t solve_cheq2_f7(U er5,U el5,U e4,U ce3r_md7,U ce3l,U rhs7,U dW7){Y _1G(er5,e4,el5,e4,ce3r_md7,ce3l,rhs7,P1_R6_MASK,dW7,_yb((U)_Zs.d15_id),P1_W7_DFS_ITERS,P1_W7_DFS_CAP,g_w7_buf,R41_CAP_W7_ENUM);}LN U _07(U ERa,U ERb,U ELa,U ELb,U CER,U CEL,U dW,U K_tgt,U start_lo,U bank_bit,U _yP){U cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa,dW_lo18=dW&0x3FFFFu,dw_hi0=dW>>18,k_lo0=K_tgt;U n_found=0,tot_it=0,tot_leaves=0;for(U step=0;step<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<_yP;step++){U lo=(step+start_lo)&0x3FFFFu,r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18;U cr_t=cR^(mR&(CER-r_lo18)),cl_t=cL^(mL&(CEL-lo));U s0L=(lo>>7)^(lo>>3),s0R=(r_lo18>>7)^(r_lo18>>3);U dw_w=dw_hi0,k_w=k_lo0;U init_s=(cw18<<2)|2u;u8 cur=_X6(init_s);u64 r_lo=(u64)cur;U r_hi=0;_F(b,11){_db cur=s3_step8(cur,dch_u,dw_w&1,s0L&1,s0R&1);r_hi=(r_hi<<8)|(U)(r_lo>>56);r_lo=(r_lo<<8)|(u64)cur;cr_t=rr32(cr_t,1u);cl_t=rr32(cl_t,1u);s0L=rr32(s0L,1u);s0R=rr32(s0R,1u);dw_w=rr32(dw_w,1u);k_w=rr32(k_w,1u);}u8 vn=(u8)r_lo;u64 v_lo=(u64)vn;U v_hi=0;_F(bk,11){r_lo=(r_lo>>8)|((u64)(r_hi&0xFFu)<<56);r_hi>>=8;cr_t=rl32(cr_t,1u);cl_t=rl32(cl_t,1u);s0L=rl32(s0L,1u);s0R=rl32(s0R,1u);dw_w=rl32(dw_w,1u);k_w=rl32(k_w,1u);_db vn=s3_rev8((u8)r_lo,vn,dch_u,dw_w&1,s0L&1,s0R&1);v_hi=(v_hi<<8)|(U)(v_lo>>56);v_lo=(v_lo<<8)|(u64)vn;}if(_X5((u8)v_lo,init_s)){u64 st_sh=(u64)init_s;U u_sh=0,acc=0,sp=0;for(;tot_it<P1_S3_TOT_ITERS&&sp<=11&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<_yP;tot_it++){if(sp==11){tot_leaves++;U hi11=acc>>21,base=lo|(hi11<<18);_F(hi3,8){U w=base|(hi3<<29),r=w+dW;U lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);if(lhs==K_tgt&&n_found<_yP){_Ya[(bank_bit<<6)|n_found].v=w;n_found++;}}sp--;acc<<=1;st_sh>>=3;u_sh>>=2;u8 t=(u8)(v_lo>>56);v_lo=(v_lo<<8)|(u64)(v_hi>>24);v_hi=(v_hi<<8)|(U)t;cr_t=rl32(cr_t,1u);cl_t=rl32(cl_t,1u);s0L=rl32(s0L,1u);s0R=rl32(s0R,1u);dw_w=rl32(dw_w,1u);k_w=rl32(k_w,1u);_a2;}U wb=u_sh&3u;if(wb>=2){sp--;if(sp<=11){acc<<=1;st_sh>>=3;u_sh>>=2;u8 t=(u8)(v_lo>>56);v_lo=(v_lo<<8)|(u64)(v_hi>>24);v_hi=(v_hi<<8)|(U)t;cr_t=rl32(cr_t,1u);cl_t=rl32(cl_t,1u);s0L=rl32(s0L,1u);s0R=rl32(s0R,1u);dw_w=rl32(dw_w,1u);k_w=rl32(k_w,1u);}_a2;}u_sh=(u_sh&~3u)|(wb+1u);U s=(U)(st_sh&7ULL),cw=(s>>2)&1,sr=wb+(dw_w&1)+cw,rb=sr&1,ncw=sr>>1;U su=6u+(s&3u)+(cr_t&1)-(cl_t&1)-(k_w&1)+((s0L&1)^wb)-((s0R&1)^rb);if((su&1)==0){_cb if(_X5((u8)(v_lo>>8),ns)){sp++;st_sh=(st_sh<<3)|(u64)ns;u_sh<<=2;acc=(acc>>1)|(wb<<31);u8 t=(u8)v_lo;v_lo=(v_lo>>8)|((u64)(v_hi&0xFFu)<<56);v_hi=(v_hi>>8)|((U)t<<24);cr_t=rr32(cr_t,1u);cl_t=rr32(cl_t,1u);s0L=rr32(s0L,1u);s0R=rr32(s0R,1u);dw_w=rr32(dw_w,1u);k_w=rr32(k_w,1u);}}}}}Y n_found;}LN U _yM(U s5_0,U s5_1,U s5_2,U s5_3,U s5_4,U s5_5,U s5_6,U s5_7,U wl5,U wl6,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15,U wr5,U wr6,U wr7,U wr8,U wr9,U wr10,U wr11,U wr12,U wr13,U wr14,U wr15,u16 d13_id,U*out_CV1_0){U _dw12=_xY((d13_id>>8)&7u),_w17=alg_w17((d13_id>>8)&7u);U L0=s5_0,L1=s5_1,L2=s5_2,L3=s5_3,L4=s5_4,L5=s5_5,L6=s5_6,L7=s5_7;U R0=s5_0,R1=s5_1,R2=s5_2,R3=s5_3,R4=s5_4,R5=s5_5,R6=s5_6,R7=s5_7;
#define V41_STEP(rk, wl, wr) do { \
_xd(&L0,&L1,&L2,&L3,&L4,&L5,&L6,&L7,(wl),_a0[(rk)]);\
_xd(&R0,&R1,&R2,&R3,&R4,&R5,&R6,&R7,(wr),_a0[(rk)]);\
}while(0)
_yj(5,wl5,wr5);_yj(6,wl6,wr6);_yj(7,wl7,wr7);_yj(8,wl8,wr8);_yj(9,wl9,wr9);_yj(10,wl10,wr10);_yj(11,wl11,wr11);_yj(12,wl12,wr12);_yj(13,wl13,wr13);_yj(14,wl14,wr14);_yj(15,wl15,wr15);_yj(16,_y6,_y6+_xI);_yj(17,_w17,_w17+B31_DK);
#undef V41_STEP
U bad=0;bad|=(L0^R0)|(L1^R1)|(L4^R4);bad|=((L1&CORE_XA)^RING_APM);bad|=((L2&_0n)^CORE_A1_19)|((R2&_0n)^CORE_A2_19)|((L2^R2)^_0n);bad|=((L3^R3)^B31_DK);bad|=((L5&_yr)^_0u)|((R5&_yr)^_0t)|((L5^R5)^_yr);bad|=((L6&_0m)^CORE_E1_19)|((R6&_0m)^CORE_E2_19)|((L6^R6)^_0m);bad|=((L7-R7)^CORE_DE18);bad|=((L0-_w17)^RING_CA)|((L4-_w17)^RING_CE);bad|=((wl6^wr6)&P1_R6_MASK);if(bad!=0)Y 0u;U a8=s5_0,a7=s5_1,a6=s5_2,a5=s5_3,e8=s5_4,e7=s5_5;U a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);U cv1_0=e7-a7+S0(a6)+MAJ(a6,a5,a4);U ML2=0x22222222u,MR2=0x22222222u;U ML1=_w17-s1(wl15)-wl10-s0(ML2),MR1=ML1;U _w16_c=r41_w16_by_id((U)_dl),_d15_c=_yb((U)((_yT>>3)&1));U ML0=_w16_c-s1(wl14)-wl9-s0(ML1),MR0=ML0;U ML3=0x33333333u,MR3=0x33333333u,ML4=0x44444444u,MR4=0x44444444u;U ML5=wl5,ML6=wl6,ML7=wl7,ML8=wl8,ML9=wl9,ML10=wl10,ML11=wl11,ML12=wl12,ML13=wl13,ML14=wl14,ML15=wl15;U MR5=wr5,MR6=wr6,MR7=wr7,MR8=wr8,MR9=wr9,MR10=wr10,MR11=wr11,MR12=wr12,MR13=wr13,MR14=wr14,MR15=wr15;U ML16=s1(ML14)+ML9+s0(ML1)+ML0;U MR16=s1(MR14)+MR9+s0(MR1)+MR0;U ML17=s1(ML15)+ML10+s0(ML2)+ML1;U MR17=s1(MR15)+MR10+s0(MR2)+MR1;U ML18=s1(ML16)+ML11+s0(ML3)+ML2;U MR18=s1(MR16)+MR11+s0(MR3)+MR2;U ML19=s1(ML17)+ML12+s0(ML4)+ML3;U MR19=s1(MR17)+MR12+s0(MR4)+MR3;U ML20=s1(ML18)+ML13+s0(ML5)+ML4;U MR20=s1(MR18)+MR13+s0(MR5)+MR4;U ML21=s1(ML19)+ML14+s0(ML6)+ML5;U MR21=s1(MR19)+MR14+s0(MR6)+MR5;U ML22=s1(ML20)+ML15+s0(ML7)+ML6;U MR22=s1(MR20)+MR15+s0(MR7)+MR6;U ML23=s1(ML21)+ML16+s0(ML8)+ML7;U MR23=s1(MR21)+MR16+s0(MR8)+MR7;U ML24=s1(ML22)+ML17+s0(ML9)+ML8;U MR24=s1(MR22)+MR17+s0(MR9)+MR8;U ML25=s1(ML23)+ML18+s0(ML10)+ML9;U MR25=s1(MR23)+MR18+s0(MR10)+MR9;U ML26=s1(ML24)+ML19+s0(ML11)+ML10;U MR26=s1(MR24)+MR19+s0(MR11)+MR10;U ML27=s1(ML25)+ML20+s0(ML12)+ML11;U MR27=s1(MR25)+MR20+s0(MR12)+MR11;U sbad=0;U m21=(wl6==wr6)?_a5:0u;sbad|=((MR16-ML16)^_xI)&_a5;sbad|=((MR17-ML17)^B31_DK)&_a5;sbad|=((MR18-ML18)|(MR19-ML19))&_a5;sbad|=((MR21-ML21)|(MR22-ML22)|(MR23-ML23)|(MR24-ML24)|(MR25-ML25))&m21;sbad|=((MR26-ML26)^B31_DK)&m21;sbad|=(MR27-ML27)&m21;U v76_bh=((U)d13_id>>11u)&1u,_b21_d=v76_bh?0x00088000u:0u;U _dw13=_yH(((U)d13_id&31u)|(v76_bh<<5u));U _dw14=_yt((d13_id>>5)&7u)-_b21_d;U y13=_xQ(wl13,_dw13)+_dw12;U f13_ok=(((y13+_P3)&_a5)==0)|(((y13+_P4)&_a5)==0)|(((y13+_P5)&_a5)==0)|(((y13+_P6)&_a5)==0)|(((y13+_P7)&_a5)==0)|(((y13+_P8)&_a5)==0)|(((y13+_P9)&_a5)==0)|(((y13+_R0)&_a5)==0);if(!f13_ok)sbad|=1;sbad|=(_xQ(wl14,_dw14)+_dw13)&_a5;sbad|=(_xQ(wl15,_d15_c)+_dw14)&_a5;sbad|=(_xQ(_w16_c,_xI)+_d15_c)&_a5;sbad|=(_xQ(_w17,B31_DK)+_xI)&_a5;if(sbad!=0)Y 0u;*out_CV1_0=cv1_0;Y 1u;}_a8 _bD{b1 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9;}c10_t;_a8 _bD{b1 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13;}c14_t;_a8 _bD{b1 q1,q0,ca1,ca2,ce1,ce2;}pk6_t;_a8 _bD{b1 m0;}sm7_t;_a8 _bD{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9;}lo10_t;_a1 _a7 sm7_t SM7_FULL={1};_a8 _bD{u8 cnt;pk6_t pk[5];sm7_t sm[5];}pk_set_t;_a8 _bD{b1 is_p1;U w15;c14_t c;pk6_t pk;sm7_t sm;u8 is_multi;u8 ps_cnt;pk6_t m_pk[5];sm7_t m_sm[5];u64 m_ovf0;}u4_fr_node_t;_a8 _bD{u8 _e,_b,_d,_a;u8 _k,_g,_j,_f;u8 AR8,AL8,ER12,EL12;u8 dba1,dba2,_m,_l;}_yw;_a8 _bD{_D6(a);_D6(b);_D6(c);_D6(d);_D6(e);_D6(f);_D6(g);_D6(h);_D6(i);_D6(j);_D6(k);_D6(l);_D6(m);_D6(n);_D6(o);_D6(p);_D6(q);_D6(r);_D6(s);_D6(t);_D6(u);_D6(v);_D6(w);_D6(x);_D6(y);}w15_b1_t;_a1 b1 _Zh=0;_a1 _c _Y4[5]A32;_a1 _yw _Y5[5]A32;_a1 _yw g_w15_h;_a1 w15_b1_t _Z0;AI _a4 set_r14_o_2_5(U rv){_Z2.rhs14=(_Z2.rhs14&0x3u)|(rv&0xFFFFFFFCu);}AI _a4 _2l(U rv){_LB26(i,rv)}AI _a4 set_r14_bits_9_31(U rv){_LB(i,rv,9);_LB(i,rv,10);_LB(i,rv,11);_LB(i,rv,12);_LB(i,rv,13);_LB(i,rv,14);_LB(i,rv,15);_LB(i,rv,16);_LB(i,rv,17);_LB(i,rv,18);_LB(i,rv,19);_LB(i,rv,20);_LB(i,rv,21);_LB(i,rv,22);_LB(i,rv,23);_LB(i,rv,24);_LB(i,rv,25);_LB(i,rv,26);_LB(i,rv,27);_LB(i,rv,28);_LB(i,rv,29);_LB(i,rv,30);_LB(i,rv,31);}AI _a4 set_r14_bits_13_31(U rv){_LB(i,rv,13);_LB(i,rv,14);_LB(i,rv,15);_LB(i,rv,16);_LB(i,rv,17);_LB(i,rv,18);_LB(i,rv,19);_LB(i,rv,20);_LB(i,rv,21);_LB(i,rv,22);_LB(i,rv,23);_LB(i,rv,24);_LB(i,rv,25);_LB(i,rv,26);_LB(i,rv,27);_LB(i,rv,28);_LB(i,rv,29);_LB(i,rv,30);_LB(i,rv,31);}_a1 U g_cur_uw=0;_a1 b1 _0O=0;_a1 U g_cur_t4=0;_a1 U g_cur_kz0=0,g_cur_kz1=0,g_cur_kz2=0,g_cur_kz3=0;_a1 U _M1=0,_L0=0;_a1 b1 _yx,_yy,_C,_x4,_yN,_yX,_R,_yz,_Q;_a1 u8 _o;_a1 b1 _P=0,_A=0,_0f=0,_0e=0;_a1 b1 _z=0,_5=0,_0d=0;LN U _y7(U w15,U t4,U sh_mask);AI b1 pk6_eq(pk6_t a,pk6_t b){Y(b1)!((a.q1^b.q1)|(a.q0^b.q0)|(a.ca1^b.ca1)|(a.ca2^b.ca2)|(a.ce1^b.ce1)|(a.ce2^b.ce2));}AI _a4 _9(sm7_t*a,sm7_t b){a->m0=(b1)(a->m0|b.m0);}AI u8 sm7_to_u8(sm7_t s){Y(u8)s.m0;}AI u8 _yA(pk6_t p){Y(u8)(((U)p.q1<<5)|((U)p.q0<<4)|((U)p.ca1<<3)|((U)p.ca2<<2)|((U)p.ce1<<1)|(U)p.ce2);}AI pk6_t u8_to_pk6(u8 v){pk6_t p;p.q1=_B(v,5);p.q0=_B(v,4);p.ca1=_B(v,3);p.ca2=_B(v,2);p.ce1=_B(v,1);p.ce2=(b1)(v&1);Y p;}AI u64 _bC(U idx){u64 m=1ULL;m=(idx&1)?(m<<1):m;m=(idx&2u)?(m<<2):m;m=(idx&4u)?(m<<4):m;m=(idx&8u)?(m<<8):m;m=(idx&16u)?(m<<16):m;m=(idx&32u)?(m<<32):m;Y m;}AI U _2w(u64 x){U n=0;if((x&0x00000000FFFFFFFFULL)==0ULL){n+=32;x>>=32;}if((x&0x000000000000FFFFULL)==0ULL){n+=16;x>>=16;}if((x&0x00000000000000FFULL)==0ULL){n+=8;x>>=8;}if((x&0x000000000000000FULL)==0ULL){n+=4;x>>=4;}if((x&0x0000000000000003ULL)==0ULL){n+=2;x>>=2;}if((x&0x0000000000000001ULL)==0ULL){n+=1;}Y n;}AI _a4 ovf_or_sm(u64 ovf[1],u64 bit,sm7_t sm){if(sm.m0)ovf[0]|=bit;}AI sm7_t ovf_sm_at(_a7 u64 ovf[1],U id){sm7_t sm={bit_u64_const(ovf[0],id)};Y sm;}AI _a4 ps_push_b1_ovf(pk_set_t*ps,pk6_t p,sm7_t sm,u64 ovf[1]){if(ps->cnt==6){_cT Y;}_F(s,1)ovf[s]=0ULL;ovf_or_sm(ovf,_bC((U)_yA(ps->pk[0])),ps->sm[0]);ovf_or_sm(ovf,_bC((U)_yA(ps->pk[1])),ps->sm[1]);ovf_or_sm(ovf,_bC((U)_yA(ps->pk[2])),ps->sm[2]);ovf_or_sm(ovf,_bC((U)_yA(ps->pk[3])),ps->sm[3]);ovf_or_sm(ovf,_bC((U)_yA(ps->pk[4])),ps->sm[4]);_cT ps->cnt=6;}AI _a4 ps_push_b1(pk_set_t*ps,pk6_t p,sm7_t sm,u64 ovf[1]){u8 c=ps->cnt;if(c==6){ps_push_b1_ovf(ps,p,sm,ovf);Y;}if(c==0){ps->pk[0]=p;ps->sm[0]=sm;ps->cnt=1;Y;}if(pk6_eq(ps->pk[0],p)){_9(&ps->sm[0],sm);Y;}if(c==1){ps->pk[1]=p;ps->sm[1]=sm;ps->cnt=2;Y;}if(pk6_eq(ps->pk[1],p)){_9(&ps->sm[1],sm);Y;}if(c==2){ps->pk[2]=p;ps->sm[2]=sm;ps->cnt=3;Y;}if(pk6_eq(ps->pk[2],p)){_9(&ps->sm[2],sm);Y;}if(c==3){ps->pk[3]=p;ps->sm[3]=sm;ps->cnt=4;Y;}if(pk6_eq(ps->pk[3],p)){_9(&ps->sm[3],sm);Y;}if(c==4){ps->pk[4]=p;ps->sm[4]=sm;ps->cnt=5;Y;}if(pk6_eq(ps->pk[4],p)){_9(&ps->sm[4],sm);Y;}ps_push_b1_ovf(ps,p,sm,ovf);}_a8 _bD{_cf b1 t2,t3,t4,t5,t6,t7,t8,t9,da1,da2,ba1,ba2,be1,be2;b1 mchL,mchR,xmL,xmR,ar8,al8,er12,el12,nr;b1 ab0,ab1,t11l,t11r,ce0l,ce0r,ct0l,ct0r;b1 dba1,dba2,uc,odw;}pre15_t;_a8 _bD{U w15,t4,sh_mask;}eq14_q_t;AI _a4 p1_emit_eq14_leaf(U w15,sm7_t sm){u8 su=sm7_to_u8(sm);if(su!=0&&!_Zh&&_M1<P1_CAP_EQ14_OUTER&&_L0<P1_CAP_EQ14_BLK){_M1++;_L0++;(_a4)_y7(w15,g_cur_t4,(U)_o);}}_a8 _bD{U a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e;U ba1,ba2,be1,be2,nr;U fx,uvv;}w14_eq_t;_a8 _bD{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31;}w14_wbits_t;_a8 _bD{U AL9,AR9,AL8,AR8,AL7,AR7,EL12,ER12,EL11,ER11;_b8 U EL10_b,ER10_b,w15,t4,dw13,f13_base,lo11_sh;U fT1_9_Lb,fT1_9_Rb,fCE9_Lb,fCE9_Rb,rhs13;U n_f13,n_f14,n_f14_oi,cap_rem;U uw;u16 haL,hxL,haR,hxR,hcL,hmL,hcR,hmR,sh_b;u8 lazy_ok,is_b2;u16 d13_id;}_yk;_a1 _yk g_f14_st;LN _a4 _1F(U w14);_a1 w14_eq_t _Zg;_a1 w14_wbits_t g_w14_w __attribute__((unused));_a1 b1 g_w14_is_c01=0;_a1 U g_w14_cnt=0,g_w14_cap=0;AI _a4 w1_next_q(b1 q1,b1 q0_nr,b1 A,b1 B,b1 nC,b1 nD,b1 t1,b1 s1,b1*nq1,b1*nq0){b1 c1=(b1)((A&B)|(t1&nC));b1 c2=(b1)((s1&nD)^q0_nr);b1 t3=(b1)(q1^c1);*nq0=(b1)(t3^c2);*nq1=(b1)((q1&c1)|(t3&c2));}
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
for(U _wb##tag=0;_wb##tag<2;_wb##tag++){\
if((_msk##tag>>_wb##tag)&1){\
pk6_t _pk##tag=_wb##tag?_p1##tag:_p0##tag;\
U _w##tag=(w_in)|(_wb##tag<<(b));
#define _Zk() } } }
#define _Zj(tag, b, wb_expr, pk_in, w_in) \
{pk6_t _pk##tag={0,0,0,0,0,0};b1 _wb##tag=(b1)(wb_expr);b1 _ok##tag;\
R41_RTICK(2);_QF_INC(g_qft_w14_nodes);\
_ok##tag=_qf_step1((b),(pk_in),_wb##tag,&_pk##tag);\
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
LN _a4 w14_qft_flat(_a4){b1 _b2=_yx,_u4=_yy,_u5=_C,_id0=_x4,_c9=_yN,_sg=_yX;b1 _fm0=_R,_fm1=_yz,_fm2=_Q;b1 _ga=(b1)(_fm1^_fm2^_id0);b1 _x17k=(b1)(_fm2^_id0^_c9^1);(_a4)_ga;(_a4)_x17k;pk6_t _2s;_2s.q1=1;_2s.q0=0;_2s.ca1=0;_2s.ca2=0;_2s.ce1=0;_2s.ce2=0;_Zl(0,0u,_2s,0u)_Zl(1,1u,_pk0,_w0)_Zl(2,2u,_pk1,_w1)_Zl(3,3u,_pk2,_w2)_Zj(4,4u,(b1)!_u4,_pk3,_w3)_Zj(5,5u,(b1)!_u5,_pk4,_w4)_Zl(6,6u,_pk5,_w5)_Zj(7,7u,0u,_pk6,_w6)_Zj(8,8u,1u,_pk7,_w7)_Zj(9,9u,0u,_pk8,_w8)_Zj(10,10u,(b1)!_P,_pk9,_w9)b1 _b10=(b1)_wb10;(_a4)_b10;_Zj(11,11u,1u,_pk10,_w10)_Zj(12,12u,(b1)!_A,_pk11,_w11)b1 _b12=(b1)_wb12;(_a4)_b12;_Zj(13,13u,(b1)!_z,_pk12,_w12)b1 _b13=(b1)_wb13;(_a4)_b13;_Zj(14,14u,(b1)!g_cur_b21,_pk13,_w13)_Zj(15,15u,(b1)g_cur_b21,_pk14,_w14)_Zj(16,16u,(b1)!_5,_pk15,_w15)b1 _b16=(b1)_wb16;(_a4)_b16;_Zj(17,17u,(b1)((_b12&(b1)!_b13)?0u:(b1)!_b16),_pk16,_w16)b1 _b17=(b1)_wb17;(_a4)_b17;_Zj(18,18u,(b1)g_cur_b21,_pk17,_w17)_Zj(19,19u,(b1)!(_u4^_b2),_pk18,_w18)_Zj(20,20u,(b1)!_fm0,_pk19,_w19)_Zj(21,21u,(b1)(_b12^_ga),_pk20,_w20)_Zj(22,22u,(b1)!_fm1,_pk21,_w21)_Zj(23,23u,(b1)(_b12^_id0),_pk22,_w22)_Zj(24,24u,(b1)!_fm2,_pk23,_w23)_Zj(25,25u,(b1)(_b10^_id0^1^g_cur_b21),_pk24,_w24)_Zj(26,26u,(b1)(_c9^g_cur_b21),_pk25,_w25)_Zj(27,27u,(b1)!_0e,_pk26,_w26)b1 _b27=(b1)_wb27;_Zl(28,28u,_pk27,_w27)_Zj(29,29u,(b1)(_b10^_id0^_sg^_c9^1^g_cur_b21),_pk28,_w28)_Zj(30,30u,(b1)(_sg^g_cur_b21),_pk29,_w29){b1 _w31=(b1)(_b27^_b10^_u4^_sg^_c9^1);pk6_t _pk31={0,0,0,0,0,0};R41_RTICK(2);_QF_INC(g_qft_w14_nodes);
if(_qf_step1(31u,_pk30,_w31,&_pk31)&&g_w14_cnt<g_w14_cap){g_w14_cnt++;_QF_INC(g_qft_w14_sols);_1F(_w30|((U)_w31<<31));}(_a4)_pk31;}_Zi()_Zi()_Zk()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zk()_Zi()_Zi()_Zk()_Zk()_Zk()_Zk()}
#undef _Zm
#undef _Zn
#undef _Zi
#undef _Zj
#undef _Zk
#undef _Zl
#undef _QF_INC
#endif
LN U extract_f14_b1_7s(lsbeq_t eq_not,U sid,U _yP){(_a4)sid;_Zg.a1m=eq_not.a1p&eq_not.a1q;_Zg.a1x=eq_not.a1p^eq_not.a1q;_Zg.a2m=eq_not.a2p&eq_not.a2q;_Zg.a2x=eq_not.a2p^eq_not.a2q;_Zg.e1c=eq_not.e1p&eq_not.e1q;_Zg.e1e=~eq_not.e1p;_Zg.e2c=eq_not.e2p&eq_not.e2q;_Zg.e2e=~eq_not.e2p;_Zg.ba1=eq_not.CA1;_Zg.ba2=eq_not.CA2;_Zg.be1=eq_not.CE1;_Zg.be2=eq_not.CE2;_Zg.nr=~eq_not.rhs;_Zg.fx=F14_C0_FX;U _uvv_d14=alg_f14_uvv((U)_yS);_Zg.uvv=_uvv_d14^(_yy?0x00000010u:0u)^((_yy^_yx)?0x00080000u:0u)^(_yX?0x40000020u:0u)^(_yN?0x04000000u:0u)^(g_cur_b21?0x4404c020u:0u);g_w14_is_c01=1;g_w14_cnt=0;g_w14_cap=_yP;w14_qft_flat();Y g_w14_cnt;}LN U _1X(U s5_0,U s5_1,U s5_2,U s5_3,U s5_4,U s5_5,U s5_6,U s5_7,U wl5,U wl6,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15,U wr5,U wr6,U wr7,U wr8,U wr9,U wr10,U wr11,U wr12,U wr13,U wr14,U wr15,u16 d13_id){U cv1_0=0;if(!_yM(s5_0,s5_1,s5_2,s5_3,s5_4,s5_5,s5_6,s5_7,wl5,wl6,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15,wr5,wr6,wr7,wr8,wr9,wr10,wr11,wr12,wr13,wr14,wr15,d13_id,&cv1_0))Y 0u;U a40_f=(cv1_0-_xA[0])-_a0[40];if(_Zs.s_age>=R41_KREY_STRIDE)Y 0u;for(U m=0;m<_yf&&m<R41_MAX_CORES;m++){if(g_c_A40[m]==a40_f)Y 0u;}if(_yf>=R41_MAX_CORES)Y 0u;U idx=_yf;g_c_A40[idx]=a40_f;U pw[13];pay_pack_52b(pw,_Zs.s_ctr0,_Zs.s_ctr1,_Zs.s_ctr2,_Zs.s_age,(u8)_dl,d13_id,_Zs.uw,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15);pay_wr_w256(idx,pw);_yf=idx+1u;Y 1u;}LN U _12(_a4){f13_surv_t sv=_Zs;U _d14_id=(sv.d13_id>>5)&7u,_d12_id=(sv.d13_id>>8)&7u,v76_bh=((U)sv.d13_id>>11u)&1u,_b21_d=v76_bh?0x00088000u:0u;U _d15=_yb((U)sv.d15_id);U dW14=_yt(_d14_id)-_b21_d,dW5=_0J(_d14_id)+_b21_d,dW12=_xY(_d12_id);
#if R41_D10_4X
U dW10=B31_DK-_x5(sv.w15,_d15);
#else
U dW10=RING_DW10;
#endif
U EL10=sv.EL10_b-sv.w14,ER10=sv.ER10_b-sv.w14;U AL6=EL10-sv._yB,AR6=ER10-sv._yC;U T1_9_L=sv.T1_9_Lb-MAJ(sv.AL8,sv.AL7,AL6);U T1_9_R=sv.T1_9_Rb-MAJ(sv.AR8,sv.AR7,AR6);U CE9_L=sv.CE9_Lb-CH(sv.EL12,sv.EL11,EL10);U CE9_R=sv.CE9_Rb-CH(sv.ER12,sv.ER11,ER10);U EL9=CE9_L-sv.w13,ER9=CE9_R-(sv.w13+_yH(((U)sv.d13_id&31u)|((((U)sv.d13_id>>11u)&1u)<<5u)));U AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;U T1_8_L=sv.AL8-S0(sv.AL7)-MAJ(sv.AL7,AL6,AL5);U T1_8_R=sv.AR8-S0(sv.AR7)-MAJ(sv.AR7,AR6,AR5);U CE8_L=sv._yQ-S1(sv.EL11)-CH(sv.EL11,EL10,EL9)-_a0[12];U CE8_R=sv._yR-S1(sv.ER11)-CH(sv.ER11,ER10,ER9)-_a0[12];U _di=(U)_dl,_d11=_ys(_di);U rhs12=((sv.AR7-sv.AL7)-(S0(AR6)-S0(AL6)))-((sv._xw-sv._xv)-(S1(ER10)-S1(EL10))-_d11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-dW12,CE8_L-T1_8_L,CE8_R-dW12,CE8_L,rhs12};if(!_yG(eq12))Y 0u;U n12=_y5(eq12,12u,0u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,dW10,dW12);U dW9=_xI-_x5(sv.w14,dW14);U y10=0u-dW9;for(U i12=0;i12<n12&&_Zt[_di]<P1_CAP_EQ11&&_Zv<P1_CAP_S3&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;i12++){U w12=_Y9[i12].v;U EL8=CE8_L-w12,ER8=CE8_R-(w12+dW12);U AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;if(AL4!=AR4)_a2;U T1_7_L=sv.AL7-S0(AL6)-MAJ(AL6,AL5,AL4);U T1_7_R=sv.AR7-S0(AR6)-MAJ(AR6,AR5,AR4);U CE7_L=sv._xv-S1(EL10)-CH(EL10,EL9,EL8)-_a0[11];U CE7_R=sv._xw-S1(ER10)-CH(ER10,ER9,ER8)-_a0[11];U rhs11=((AR6-AL6)-(S0(AR5)-S0(AL5)))-((sv._yC-sv._yB)-(S1(ER9)-S1(EL9))-dW10);lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-_d11,CE7_L-T1_7_L,CE7_R-_d11,CE7_L,rhs11};if(!_yG(eq11))_a2;_Zt[_di]++;U n11=_y5(eq11,11u,1u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,dW10,dW12);for(U i11=0;i11<n11&&_Zu[_di]<P1_CAP_R10&&_Zv<P1_CAP_S3&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;i11++){U w11=_Y9[4096u|i11].v;U EL7=CE7_L-w11,ER7=CE7_R-(w11+_d11);U AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;if(AL3!=AR3)_a2;U T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,AL3);U T1_6_R=AR6-S0(AR5)-MAJ(AR5,AR4,AL3);U CE6_L=sv._yB-S1(EL9)-CH(EL9,EL8,EL7)-_a0[10];U CE6_R=sv._yC-S1(ER9)-CH(ER9,ER8,ER7)-_a0[10];if((CE6_R-CE6_L-dW10)!=(T1_6_R-T1_6_L))_a2;_Zu[_di]++;U rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW5-dW9;root1_t r10=_17(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,y10,dW10,_ZA,P1_CAP_R10_SOL);U nw10=r10.ok?r10.w:0u;for(U i10=0;i10<nw10&&_Zv<P1_CAP_S3&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;i10++){U w10=_ZA[i10].v;U EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);U A2=EL6-T1_6_L;_cq _co if((CE5_R-CE5_L-dW9)!=dW5)_a2;_Zv++;U K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))-B31_DK;U nw9=_07(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,0u,P1_S3_ROOT_CAP);for(U j9=0;j9<nw9&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;j9++){U w9=_Ya[j9].v,w9_R=w9+dW9,dW8=B31_DK-_xQ(w9,dW9);U EL5=CE5_L-w9,ER5=CE5_R-w9_R;if((ER5-EL5)!=dW5)_a2;_cO if((rhs7&0x7Fu&P1_R6_MASK)!=0)_a2;U T1_5_L=AL5-S0(AL4)-MAJ(AL4,AL3,A2);U A1_s5=EL5-T1_5_L;_cs _cr if((CE4_R-CE4_L)!=dW8)_a2;_ZB++;U K8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6))+_xI;U nw8=_07(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,sv.t4^0x15555u,1u,P1_S3_ROOT_CAP);for(U j8=0;j8<nw8&&_Zw<P1_CAP_R6;j8++){U w8=_Ya[64u|j8].v,w8_R=w8+dW8,dW7=0u-_xI-_xQ(w8,dW8);U E4=CE4_L-w8;_cE _cD if((CE3_R-CE3_L)!=dW7)_a2;if(!count_cheq2_exists(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7))_a2;_Zw++;root1_t r7=solve_cheq2_f7(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7,dW7);U nw7=r7.ok?r7.w:0u;U dW13_v=_yH(((U)sv.d13_id&31u)|(v76_bh<<5u));U any_ins=0u;for(U i7=0u;i7<nw7&&i7<R41_CAP_W7_ENUM;i7++){if(_yf>=R41_MAX_CORES)break;U w7=g_w7_buf[i7].v,w7_R=w7+dW7,w5=0x04084610u,w6=0x55555555u;U E3=CE3_L-w7,dW6_res=rhs7-(CH(ER5,E4,E3)-CH(EL5,E4,E3)),w6_R=w6+dW6_res;_cG _cK if(_1X(AL4,AL3,A2,A1_s5,E4,E3,E2,E1,w5,w6,w7,w8,w9,w10,w11,w12,sv.w13,sv.w14,sv.w15,w5+dW5,w6_R,w7_R,w8_R,w9_R,w10+dW10,w11+_d11,w12+dW12,sv.w13+dW13_v,sv.w14+dW14,sv.w15+_d15,sv.d13_id))any_ins=1u;}if(any_ins)Y 1u;}}}}}Y 0u;}AI U _1W(_a4){Y((U)_Z0.f21)|((U)_Z0.f22<<1)|((U)_Z0.f23<<2)|((U)_Z0.f24<<3)|((U)_Z0.f25<<4)|((U)_Z0.f26<<5)|((U)_Z0.f27<<6)|((U)_Z0.f28<<7)|((U)_Z0.f29<<8)|((U)_Z0.f30<<9)|((U)_Z0.f31<<10);}AI _a4 _1V(U v){_Z0.f21=_B(v,0);_Z0.f22=_B(v,1);_Z0.f23=_B(v,2);_Z0.f24=_B(v,3);_Z0.f25=_B(v,4);_Z0.f26=_B(v,5);_Z0.f27=_B(v,6);_Z0.f28=_B(v,7);_Z0.f29=_B(v,8);_Z0.f30=_B(v,9);_Z0.f31=_B(v,10);}AI _a4 w15_b1_set_r14_hi(U v){_Z0.i21=_B(v,0);_Z0.i22=_B(v,1);_Z0.i23=_B(v,2);_Z0.i24=_B(v,3);_Z0.i25=_B(v,4);_Z0.i26=_B(v,5);_Z0.i27=_B(v,6);_Z0.i28=_B(v,7);_Z0.i29=_B(v,8);_Z0.i30=_B(v,9);_Z0.i31=_B(v,10);}AI _a4 w15_b1_set_ce0r_hi15(U v){_Z0.f15=_B(v,15);_Z0.f16=_B(v,16);_Z0.f17=_B(v,17);_Z0.f18=_B(v,18);_Z0.f19=_B(v,19);_Z0.f20=_B(v,20);_Z0.f21=_B(v,21);_Z0.f22=_B(v,22);_Z0.f23=_B(v,23);_Z0.f24=_B(v,24);_Z0.f25=_B(v,25);_Z0.f26=_B(v,26);_Z0.f27=_B(v,27);_Z0.f28=_B(v,28);_Z0.f29=_B(v,29);_Z0.f30=_B(v,30);_Z0.f31=_B(v,31);}AI _a4 w15_b1_set_r14_hi15(U v){_Z0.i15=_B(v,15);_Z0.i16=_B(v,16);_Z0.i17=_B(v,17);_Z0.i18=_B(v,18);_Z0.i19=_B(v,19);_Z0.i20=_B(v,20);_Z0.i21=_B(v,21);_Z0.i22=_B(v,22);_Z0.i23=_B(v,23);_Z0.i24=_B(v,24);_Z0.i25=_B(v,25);_Z0.i26=_B(v,26);_Z0.i27=_B(v,27);_Z0.i28=_B(v,28);_Z0.i29=_B(v,29);_Z0.i30=_B(v,30);_Z0.i31=_B(v,31);}AI _a4 w1_push_fast_nosm(pk_set_t*out,u64 ov[1],pk6_t np,b1*h1,b1*h2,u8*oc){if(!*h1){out->pk[0]=np;out->sm[0].m0=1;*h1=1;*oc=1;}else if(!*h2){if(!pk6_eq(out->pk[0],np)){out->pk[1]=np;out->sm[1].m0=1;*h2=1;*oc=2;}}else{out->cnt=*oc;ps_push_b1(out,np,SM7_FULL,ov);*oc=out->cnt;}}
#if R41_FOLD_KM_GE4
AI _a4 w1_p0_km_ge4_np_core(
#else
AI _a4 w1_p0_km_ge4_np_core(
#endif
_aV _aW _aX b1 du=p->ar7^p->al7^p->uc;b1 h1=0,h2=0;u8 oc=0;_ay pk6_t pk=ps->pk[i];_az _aA _aB _aw _aY _aZ}if(oc!=6)out->cnt=oc;}
#if R41_FOLD_KM_GE4
AI _a4 w1_p0_km_ge4_piv_core(
#else
AI _a4 w1_p0_km_ge4_piv_core(
#endif
_a7 pre15_t*p0,_a7 pk_set_t*ps,pk_set_t*out0,u64 ov0[1],pk_set_t*out1,u64 ov1[1],b1 has_u0,b1 has_u1){b1 a1m=p0->ar8&p0->ar7,a1x=p0->ar8^p0->ar7,a2m=p0->al8&p0->al7,a2x=p0->al8^p0->al7;b1 e1c=p0->er12&p0->er11,e1e=(b1)!p0->er12,e2c=p0->el12&p0->el11,e2e=(b1)!p0->el12;b1 dB=p0->el12|p0->mchL,dnD=p0->er12|p0->mchR;b1 kA=p0->ar8^(p0->dba1&(b1)!a1x),kC=p0->al8^(p0->dba2&(b1)!a2x);b1 kDW=kA^kC^dB^dnD;b1 du=p0->ar7^p0->al7^p0->uc;b1 ba1_1=p0->ba1^p0->dba1,ba2_1=p0->ba2^p0->dba2,be1_1=p0->be1^p0->mchR,be2_1=p0->be2^p0->mchL;b1 a1x1=(b1)!a1x,a2x1=(b1)!a2x;b1 h01=0,h02=0,h11=0,h12=0;u8 oc0=0,oc1=0;_ay pk6_t pk=ps->pk[i];b1 r_q=pk.q0^p0->nr,q0_nr=pk.q0&p0->nr;b1 s_a1=pk.ca1^p0->ba1,s_a2=pk.ca2^p0->ba2,s_e1=pk.ce1^p0->be1,s_e2=pk.ce2^p0->be2;_aB _aw b1 p10=p00^(kDW^s_a1^s_a2);if(has_u0&p00){pk6_t np;_cM w1_next_q(pk.q1,q0_nr,A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1&p0->ba1;np.ca2=pk.ca2&p0->ba2;np.ce1=pk.ce1&p0->be1;np.ce2=pk.ce2&p0->be2;_cm}if(has_u1&(p00^du)){b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1,nq1,nq0;pk6_t np;w1_next_q(pk.q1,q0_nr,A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1|p0->ba1;np.ca2=pk.ca2|p0->ba2;np.ce1=pk.ce1|p0->be1;np.ce2=pk.ce2|p0->be2;_cm}if((has_u0&p10)|(has_u1&(p10^du))){b1 X0=A0^kA^s_a1,Y0=B0^dB,nZ0=nC0^kC^s_a2,nW0=nD0^dnD;b1 w1=X0^Y0,x1=w1^nZ0;if(has_u0&p10){pk6_t np;_cM w1_next_q(pk.q1,q0_nr,X0,Y0,nZ0,nW0,w1,x1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1&ba1_1;np.ca2=pk.ca2&ba2_1;np.ce1=pk.ce1&be1_1;np.ce2=pk.ce2&be2_1;_cl}if(has_u1&(p10^du)){b1 X1=X0^a1x1,Y1=Y0^e2e,nZ1=nZ0^a2x1,nW1=nW0^e1e,v1=X1^Y1,z1=v1^nZ1,nq1,nq0;pk6_t np;w1_next_q(pk.q1,q0_nr,X1,Y1,nZ1,nW1,v1,z1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1|ba1_1;np.ca2=pk.ca2|ba2_1;np.ce1=pk.ce1|be1_1;np.ce2=pk.ce2|be2_1;_cl}}}if(oc0!=6)out0->cnt=oc0;if(oc1!=6)out1->cnt=oc1;}
#if R41_FOLD_KM_GE4
AI _a4 w1_p1_km_ge4_core(
#else
AI _a4 w1_p1_km_ge4_core(
#endif
_aV _aW _aX b1 du=a1x^a2x^e1e^e2e;b1 h1=0,h2=0;u8 oc=0;_ay pk6_t pk=ps->pk[i];_az _aA _aB _aw _aY _aZ}if(oc!=6)out->cnt=oc;}_a1 _c _Z1;AI _a4 _yY(U m0,U m1,U m2){U mid=(m2<<2)|(m1<<1)|m0;_yS=(u8)mid;if(!g_cur_b21){_1V((U)alg_fam0_ce0r_hi(mid));w15_b1_set_r14_hi((U)alg_fam0_r14_hi((U)_o&31u,mid));}else{U v76_of=_xJ(mid)<<21u;U v76_dd=_yH(((U)_o&31u)|32u)-_L2;w15_b1_set_ce0r_hi15((_ce0r_base_b21-v76_of)+0x00088000u);w15_b1_set_r14_hi15((g_r14_0+v76_dd-v76_of)+0x00088000u);}}
#ifndef R41_QFT_MODE
#define R41_QFT_MODE 3
#endif
_a8 _bD{b1 k1,k2,km;pk6_t pa,pb;u64 m;}_Z5;AI b1 _Z3(_Z5 s){Y(b1)(s.k1|s.k2|s.km);}AI _Z5 _Z4(_a4){_Z5 r;r.k1=0;r.k2=0;r.km=0;r.pa.q1=0;r.pa.q0=0;r.pa.ca1=0;r.pa.ca2=0;r.pa.ce1=0;r.pa.ce2=0;r.pb=r.pa;r.m=0ULL;Y r;}AI _Z5 _J7(pk6_t q){_Z5 r;r.k1=1;r.k2=0;r.km=0;r.pa=q;r.pb.q1=0;r.pb.q0=0;r.pb.ca1=0;r.pb.ca2=0;r.pb.ce1=0;r.pb.ce2=0;r.m=0ULL;Y r;}AI _Z5 _0s(pk6_t a,pk6_t b){_Z5 r;r.k1=0;r.k2=1;r.km=0;r.pa=a;r.pb=b;r.m=0ULL;Y r;}AI u64 _1k(_Z5 s){if(s.km)Y s.m;if(s.k1)Y _bC(_yA(s.pa));if(s.k2)Y _bC(_yA(s.pa))|_bC(_yA(s.pb));Y 0ULL;}AI _Z5 _K2(u64 z){if(!z)Y _Z4();u64 zr=z&(z-1ULL);if(!zr)Y _J7(u8_to_pk6((u8)_2w(z)));if((zr&(zr-1ULL))==0ULL)Y _0s(u8_to_pk6((u8)_2w(z)),u8_to_pk6((u8)_2w(zr)));_Z5 r=_Z4();r.km=1;r.m=z;Y r;}AI u64 _K0(_a7 pre15_t*p,u64 cv,b1 u1){if(!cv)Y 0ULL;U br_m=p->nr?0u:_a3;_cV _cU _cQ _cP U a1xv=a1x?_a3:0u,A0=a1m?_a3:(a1xv&(p->ba1?0x00FFu:0xFF00u));U e2ev=e2e?_a3:0u,B0=e2c?_a3:(e2ev&(p->be2?0x5555u:0xAAAAu));U a2xv=a2x?_a3:0u,C0=(~(a2m?_a3:(a2xv&(p->ba2?0x0F0Fu:0xF0F0u))))&_a3;U e1ev=e1e?_a3:0u,D0=(~(e1c?_a3:(e1ev&(p->be1?0x3333u:0xCCCCu))))&_a3;U El=(U)(cv&0xFFFFULL)|(U)((cv>>16)&0xFFFF0000ULL);U Ol=(U)((cv>>16)&0xFFFFULL)|(U)((cv>>32)&0xFFFF0000ULL);if(!u1)Y _J9(El,Ol,A0,B0,C0,D0,br_m,p->ba1,p->ba2,p->be1,p->be2,0u);Y _J9(El,Ol,A0^a1xv,B0^e2ev,C0^a2xv,D0^e1ev,br_m,p->ba1,p->ba2,p->be1,p->be2,1u);}AI _a4 _y8(_a7 pre15_t*p,pk6_t pk,b1 has_u0,b1 has_u1,b1*ok0,pk6_t*np0,b1*ok1,pk6_t*np1){_cV _cU _cQ _cP b1 du=a1x^a2x^e1e^e2e;_az _aA b1 A0=a1m^(a1x&s_a1),B0=e2c^(e2e&s_e2);b1 nC0=(b1)!(a2m^(a2x&s_a2)),nD0=(b1)!(e1c^(e1e&s_e1));_aw*ok0=(b1)(has_u0&p00);*ok1=(b1)(has_u1&(p00^du));if(*ok0){pk6_t q;_cM _ba q.q1=nq1;q.q0=nq0;q.ca1=pk.ca1&p->ba1;q.ca2=pk.ca2&p->ba2;q.ce1=pk.ce1&p->be1;q.ce2=pk.ce2&p->be2;*np0=q;}else{np0->q1=0;np0->q0=0;np0->ca1=0;np0->ca2=0;np0->ce1=0;np0->ce2=0;}if(*ok1){b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1;pk6_t q;_cM _bb q.q1=nq1;q.q0=nq0;q.ca1=pk.ca1|p->ba1;q.ca2=pk.ca2|p->ba2;q.ce1=pk.ce1|p->be1;q.ce2=pk.ce2|p->be2;*np1=q;}else{np1->q1=0;np1->q0=0;np1->ca1=0;np1->ca2=0;np1->ce1=0;np1->ce2=0;}}AI _Z5 _K5(b1 oa,pk6_t qa,b1 ob,pk6_t qb){if(!oa)Y ob?_J7(qb):_Z4();if(!ob||pk6_eq(qa,qb))Y _J7(qa);Y _0s(qa,qb);}AI _a4 w15_advance_state(_a7 pre15_t*p,_Z5 si,b1 has_u0,b1 has_u1,_Z5*s0,_Z5*s1){if(si.k1){b1 o0,o1;pk6_t q0,q1;_y8(p,si.pa,has_u0,has_u1,&o0,&q0,&o1,&q1);*s0=o0?_J7(q0):_Z4();*s1=o1?_J7(q1):_Z4();}else if(si.k2){b1 o0a,o1a,o0b,o1b;pk6_t q0a,q1a,q0b,q1b;_y8(p,si.pa,has_u0,has_u1,&o0a,&q0a,&o1a,&q1a);_y8(p,si.pb,has_u0,has_u1,&o0b,&q0b,&o1b,&q1b);*s0=_K5(o0a,q0a,o0b,q0b);*s1=_K5(o1a,q1a,o1b,q1b);}else{*s0=has_u0?_K2(_K0(p,si.m,0)):_Z4();*s1=has_u1?_K2(_K0(p,si.m,1)):_Z4();}}AI _Z5 _L3(_Z5 s0,_Z5 s1){if(!_Z3(s0))Y s1;if(!_Z3(s1))Y s0;if(s0.k1&s1.k1)Y pk6_eq(s0.pa,s1.pa)?s0:_0s(s0.pa,s1.pa);if(s0.k1&s1.k2){if(pk6_eq(s0.pa,s1.pa)|pk6_eq(s0.pa,s1.pb))Y s1;}else if(s0.k2&s1.k1){if(pk6_eq(s1.pa,s0.pa)|pk6_eq(s1.pa,s0.pb))Y s0;}else if(s0.k2&s1.k2){if((pk6_eq(s0.pa,s1.pa)&pk6_eq(s0.pb,s1.pb))|(pk6_eq(s0.pa,s1.pb)&pk6_eq(s0.pb,s1.pa)))Y s0;}_Z5 r=_Z4();r.km=1;r.m=_1k(s0)|_1k(s1);Y r;}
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
AI _a4 _Q0(_bc _bd b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,_Zf*p){b1 el11=(b1)(ab0^c.c0),er11=(b1)(ab1^c.c1);_cC p->mR=mR;p->t10L=t10L;p->t10R=t10R;p->da1=da1;p->da2=da2;p->ba1=ba1;p->ba2=ba2;_bn p->a1m=(b1)(ar8&ar7);p->a1x=(b1)(ar8^ar7);p->a2m=(b1)(al8&al7);p->a2x=(b1)(al8^al7);p->e1c=(b1)(er12&er11);p->e1e=(b1)!er12;p->e2c=(b1)(el12&el11);p->e2e=(b1)!el12;p->nr=(b1)!r14;p->is_p1=1;}AI _a4 _Q2(_a7 _Zf*p0,b1 mchL,b1 mchR,b1 xmL,b1 xmR,b1 dba1,b1 dba2,b1 ar8,b1 al8,b1 er12,b1 el12,_Zf*p1){p1->el11=(b1)!p0->el11;p1->er11=(b1)!p0->er11;p1->al7=(b1)!p0->al7;p1->ar7=(b1)!p0->ar7;p1->chL=p0->chL;p1->chR=p0->chR;p1->mL=p0->mL;p1->mR=p0->mR;p1->e10L=(b1)(p0->e10L^mchL);p1->e10R=(b1)(p0->e10R^mchR);p1->t10L=(b1)(p0->t10L^xmL);p1->t10R=(b1)(p0->t10R^xmR);p1->da1=(b1)(p0->da1^dba1);p1->da2=(b1)(p0->da2^dba2);p1->ba1=(b1)(p0->ba1^dba1);p1->ba2=(b1)(p0->ba2^dba2);p1->be1=(b1)(p0->be1^mchR);p1->be2=(b1)(p0->be2^mchL);p1->a1m=(b1)(ar8^p0->a1m);p1->a1x=(b1)!p0->a1x;p1->a2m=(b1)(al8^p0->a2m);p1->a2x=(b1)!p0->a2x;p1->e1c=(b1)(er12^p0->e1c);p1->e1e=p0->e1e;p1->e2c=(b1)(el12^p0->e2c);p1->e2e=p0->e2e;p1->nr=p0->nr;p1->is_p1=1;}AI c14_t _Q3(b1 t11l,b1 t11r,b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){c14_t nc;nc.c0=(b1)(p->el11&c.c0);nc.c1=(b1)(p->er11&c.c1);_S12_CT(p,c,p->chL,p->chR,p->mL,p->mR)Y nc;}AI c14_t _Q4(_bo b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c){c14_t nc;_ck _cN nc.c0=(b1)(((b1)!ab0)|(p->el11&c.c0));nc.c1=(b1)(((b1)!ab1)|(p->er11&c.c1));_S12_CT(p,c,chL,chR,mL,mR)Y nc;}AI c14_t _Q5(_bo b1 ce0l,b1 ce0r,b1 ct0l,b1 ct0r,_a7 _Zf*p,c14_t c,b1 wb){c14_t nc;_ck _cN _cI _cH _S12_CT(p,c,chL,chR,mL,mR)Y nc;}AI b1 _Q6(_a7 _Zf*p,pk6_t pk){_aC _aD _aE _aF Y(b1)((((A0^B0)^nC0)^nD0)^pk.q0^p->nr);}AI b1 _Q7(_a7 _Zf*p,pk6_t pk){_bp _bq _br _bs Y(b1)((((A1^B1)^nC1)^nD1)^pk.q0^p->nr);}AI b1 _R1(_a7 _Zf*p,pk6_t pk,pk6_t*np0){_aC _aD _aE _aF b1 t1=(b1)(A0^B0),s1=(b1)(t1^nC0),t2=(b1)(s1^nD0);b1 ok=(b1)(t2^pk.q0^p->nr);_cM w1_next_q(pk.q1,(b1)(pk.q0&p->nr),A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);np0->q1=nq1;np0->q0=nq0;_bt _bu Y ok;}AI b1 _R2(_a7 _Zf*p,pk6_t pk,pk6_t*np1){_bp _bq _br _bs b1 u1=(b1)(A1^B1),v1=(b1)(u1^nC1),u2=(b1)(v1^nD1);b1 ok=(b1)(u2^pk.q0^p->nr);_cM w1_next_q(pk.q1,(b1)(pk.q0&p->nr),A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);np1->q1=nq1;np1->q0=nq0;_bv _bw Y ok;}AI _a4 _L8(_a7 _Zf*p,pk6_t pk,b1*ok0,pk6_t*np0,b1*ok1,pk6_t*np1){b1 du=(b1)(p->a1x^p->a2x^p->e1e^p->e2e);b1 r_q=(b1)(pk.q0^p->nr),q0_nr=(b1)(pk.q0&p->nr);_aC _aD _aE _aF b1 t1=(b1)(A0^B0),s1=(b1)(t1^nC0),t2=(b1)(s1^nD0),p00=(b1)(t2^r_q);*ok0=p00;*ok1=(b1)(p00^du);{_cM _ba np0->q1=nq1;np0->q0=nq0;_bt _bu}{b1 A1=(b1)(A0^p->a1x),B1=(b1)(B0^p->e2e);b1 nC1=(b1)(nC0^p->a2x),nD1=(b1)(nD0^p->e1e);b1 u1=(b1)(A1^B1),v1=(b1)(u1^nC1),nq1,nq0;_bb np1->q1=nq1;np1->q0=nq0;_bv _bw}}AI _a4 s12_adv_2s(_a7 _Zf*p,_Z5 st,b1 hu0,b1 hu1,_Z5*o0,_Z5*o1,b1 ar8,b1 al8,b1 er12,b1 el12){if(!st.k1&&!st.k2&&!st.km){*o0=_Z4();*o1=_Z4();Y;}if(st.k1){if(hu0&hu1){R41_RTICK(5);S12_INC(g_s12_k1_2s);b1 a0,a1;pk6_t n0={0,0,0,0,0,0},n1={0,0,0,0,0,0};_L8(p,st.pa,&a0,&n0,&a1,&n1);if(a0|a1)S12_INC(g_s12_k1_2s_live);pk6_t pz={0,0,0,0,0,0};o0->k1=a0;o0->k2=0;o0->km=0;o0->m=0;o0->pa=n0;o0->pb=pz;o1->k1=a1;o1->k2=0;o1->km=0;o1->m=0;o1->pa=n1;o1->pb=pz;}else if(hu0){S12_INC(g_s12_k1_1s);pk6_t n0={0,0,0,0,0,0};b1 a0=_R1(p,st.pa,&n0);if(a0)S12_INC(_2o);pk6_t pz={0,0,0,0,0,0};o0->k1=a0;o0->k2=0;o0->km=0;o0->m=0;o0->pa=n0;o0->pb=pz;*o1=_Z4();}else if(hu1){S12_INC(g_s12_k1_1s);pk6_t n1={0,0,0,0,0,0};b1 a1=_R2(p,st.pa,&n1);if(a1)S12_INC(_2o);*o0=_Z4();pk6_t pz={0,0,0,0,0,0};o1->k1=a1;o1->k2=0;o1->km=0;o1->m=0;o1->pa=n1;o1->pb=pz;}else{*o0=_Z4();*o1=_Z4();}Y;}if(st.k2){_bx b1 a0=0,a1=0,b0=0,b1v=0;pk6_t p00={0,0,0,0,0,0},p01={0,0,0,0,0,0},p10={0,0,0,0,0,0},p11={0,0,0,0,0,0};if(hu0&hu1){_L8(p,st.pa,&a0,&p00,&a1,&p01);_L8(p,st.pb,&b0,&p10,&b1v,&p11);}else if(hu0){a0=_R1(p,st.pa,&p00);b0=_R1(p,st.pb,&p10);}else if(hu1){a1=_R2(p,st.pa,&p01);b1v=_R2(p,st.pb,&p11);}*o0=_K5(a0,p00,b0,p10);*o1=_K5(a1,p01,b1v,p11);Y;}_by pre15_t pr;_bz _bA _bB pr.nr=p->nr;*o0=hu0?_K2(_K0(&pr,st.m,0)):_Z4();*o1=hu1?_K2(_K0(&pr,st.m,1)):_Z4();}AI b1 _Q8(_a7 _Zf*p,_Z5 st,b1 hu1,b1 ar8,b1 al8,b1 er12,b1 el12){if(st.k1){S12_INC(g_s12_k1_1s);b1 ok=hu1?_Q7(p,st.pa):_Q6(p,st.pa);if(ok)S12_INC(_2o);Y ok;}if(st.k2){_bx Y(b1)(hu1?(_Q7(p,st.pa)|_Q7(p,st.pb)):(_Q6(p,st.pa)|_Q6(p,st.pb)));}_by pre15_t pr;_bz _bA _bB pr.nr=p->nr;Y(b1)(_K0(&pr,st.m,hu1?1u:0u)!=0ULL);}
#define _Yc(B, W, C, P) do { \
R41_RTICK(3);S12_INC(g_s12_pre_all);\
s12_pre_p1(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),\
_B(_Z2._e,B),_B(_Z2._b,B),_B(_Z2._d,B),_B(_Z2._a,B),\
_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._k,B),_B(_Z2._g,B),\
_B(_Z2._j,B),_B(_Z2._f,B),_B(_Z2._N,B),_B(_Z2._M,B),\
_B(_Z2.AR8,B),_B(_Z2.AL8,B),_B(_Z2.ER12,B),_B(_Z2.EL12,B),\
_B(_Z2.rhs14,B),C,_B(W,B),&(P));\
}while(0)
#define _Zc(B, W, C, P) do { \
R41_RTICK(3);S12_INC(g_s12_pre_all);\
s12_pre_p1(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,\
_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,\
_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,\
_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,\
_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,\
_Z0.i##B,C,_B(W,B),&(P));\
}while(0)
#define _Yd(B, W, P, C, NC) \
c14_t NC;do{\
R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=s12_car_p1(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._N,B),_B(_Z2._M,B),&(P),C,_B(W,B));\
}while(0)
#define _Zd(B, W, P, C, NC) \
c14_t NC;do{\
R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=s12_car_p1(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C,_B(W,B));\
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
R41_RTICK(3);S12_INC(g_s12_pre_all);\
_Q0(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),\
_B(_Z2._e,B),_B(_Z2._b,B),_B(_Z2._d,B),_B(_Z2._a,B),\
_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._k,B),_B(_Z2._g,B),\
_B(_Z2._j,B),_B(_Z2._f,B),_B(_Z2._N,B),_B(_Z2._M,B),\
_B(_Z2.AR8,B),_B(_Z2.AL8,B),_B(_Z2.ER12,B),_B(_Z2.EL12,B),\
_B(_Z2.rhs14,B),C,&(P));\
}while(0)
#define _W0(B, C, P) do { \
\
R41_RTICK(3);S12_INC(g_s12_pre_all);\
_Q0(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,\
_Z0.j##B,_Z0.k##B,_Z0.l##B,_Z0.m##B,\
_Z0.e##B,_Z0.f##B,_Z0.n##B,_Z0.o##B,\
_Z0.p##B,_Z0.q##B,_Z0.g##B,_Z0.h##B,\
_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B,\
_Z0.i##B,C,&(P));\
}while(0)
#define _W3(B, P0, P1) do { \
\
R41_RTICK(3);S12_INC(g_s12_pre_all);\
_Q2(&(P0),_B(_Z2._b,B),_B(_Z2._a,B),_B(_Z2._g,B),_B(_Z2._f,B),\
_B(_Z2.dba1,B),_B(_Z2.dba2,B),_B(_Z2.AR8,B),_B(_Z2.AL8,B),\
_B(_Z2.ER12,B),_B(_Z2.EL12,B),&(P1));\
}while(0)
#define _W2(B, P0, P1) do { \
\
R41_RTICK(3);S12_INC(g_s12_pre_all);\
_Q2(&(P0),_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,\
_Z0.v##B,_Z0.w##B,_Z0.r##B,_Z0.s##B,\
_Z0.t##B,_Z0.u##B,&(P1));\
}while(0)
#define _W5(B, P, C, NC) \
c14_t NC;do{\
R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=_Q3(_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._N,B),_B(_Z2._M,B),&(P),C);\
}while(0)
#define _W4(B, P, C, NC) \
c14_t NC;do{\
R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=_Q3(_Z0.c##B,_Z0.d##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);\
}while(0)
#define _W7(B, P, C, NC) \
c14_t NC;do{\
R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=_Q4(_B(_Z2._i,B),_B(_Z2._h,B),_B(_Z2._xv,B),_B(_Z2._xw,B),_B(_Z2._b,B),_B(_Z2._a,B),_B(_Z2._g,B),_B(_Z2._f,B),_B(_Z2._O,B),_B(_Z2._I,B),_B(_Z2._N,B),_B(_Z2._M,B),&(P),C);\
}while(0)
#define _W6(B, P, C, NC) \
c14_t NC;do{\
R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=_Q4(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C);\
}while(0)
#define _W8(B, W, P, C, NC) \
c14_t NC;do{\
R41_RTICK(4);S12_INC(g_s12_car_all);\
NC=_Q5(_Z0.a##B,_Z0.b##B,_Z0.c##B,_Z0.d##B,_Z0.k##B,_Z0.m##B,_Z0.o##B,_Z0.q##B,_Z0.e##B,_Z0.f##B,_Z0.g##B,_Z0.h##B,&(P),C,_B(W,B));\
}while(0)
#define _W9(B, P, ST, HU1) \
_Q8(&(P),ST,HU1,_Z0.r##B,_Z0.s##B,_Z0.t##B,_Z0.u##B)
#endif
LN _a4 _1C(_a4);LN _a4 p1_w15_s29(U _w29,c14_t _c29,_Z5 _s29){_ad{_Zf _p30_0={0},_p30_1={0};b1 _ub30=(b1)!(_yX^g_cur_b21);if(!_Zh){_W0(30,_c29,_p30_0);_Z5 _s30_0,_s30_1,_s30;_Ze(30,_p30_0,_s29,(b1)!_ub30,_ub30,_s30_0,_s30_1);_s30=_ub30?_s30_1:_s30_0;if(_Z3(_s30)){_W4(30,_p30_0,_c29,_c30);_Zf _p31;_Zc(31,_w29,_c30,_p31);_cc if(_W9(31,_p31,_s30,_u31))p1_emit_eq14_leaf(_w29,SM7_FULL);}if(!_Zh){U _w30=_w29^0x40000000u;_W2(30,_p30_0,_p30_1);_Ze(30,_p30_1,_s29,(b1)!_ub30,_ub30,_s30_0,_s30_1);_s30=_ub30?_s30_1:_s30_0;if(_Z3(_s30)){_W6(30,_p30_1,_c29,_c30);_Zf _p31;_Zc(31,_w30,_c30,_p31);_cc if(_W9(31,_p31,_s30,_u31))p1_emit_eq14_leaf(_w30,SM7_FULL);}}}}}LN _a4 p1_w15_s26(U _w26,c14_t _c26,_Z5 _s26){_ad{U _w27=_w26;_Zf _p27;_Zc(27,_w27,_c26,_p27);b1 _u27_r=(b1)(_0d^_P^_Q^_x4^_yN);b1 _hu0_27=_z?(b1)!_u27_r:(b1)1u;b1 _hu1_27=_z?_u27_r:(b1)1u;_Z5 _s27_0,_s27_1;_Ze(27,_p27,_s26,_hu0_27,_hu1_27,_s27_0,_s27_1);if(_Z3(_s27_0)|_Z3(_s27_1)){_Zd(27,_w27,_p27,_c26,_c27);for(U _ui27=0;_ui27<2&&!_Zh;_ui27++){_Z5 _s27=_ui27?_s27_1:_s27_0;if(!_Z3(_s27))_a2;_0e=(b1)_ui27;{U _w28=_w27;_Zf _p28;_Zc(28,_w28,_c27,_p28);_Z5 _s28_0,_s28_1,_s28;_Ze(28,_p28,_s27,1,1,_s28_0,_s28_1);_Yf(_s28_0,_s28_1,_s28);if(_Z3(_s28)){_Zd(28,_w28,_p28,_c27,_c28);{U _w29=_w28;_Zf _p29;_Zc(29,_w29,_c28,_p29);b1 _ub29=(b1)!(_P^_x4^_yX^_yN^g_cur_b21);_Z5 _s29_0,_s29_1,_s29;_Ze(29,_p29,_s28,(b1)!_ub29,_ub29,_s29_0,_s29_1);_s29=_ub29?_s29_1:_s29_0;if(_Z3(_s29)){_Zd(29,_w29,_p29,_c28,_c29);p1_w15_s29(_w29,_c29,_s29);}}}}}}_0e=0;}}LN _a4 p1_w15_s23(U _w23,c14_t _c23,_Z5 _s23){_ad{U _m0_24=(U)_R,_m1_24=(U)_yz;b1 _m2_u=(b1)(_A^_0f^_x4^_yz);_Q=_m2_u;_yY(_m0_24,_m1_24,(U)_m2_u);U _wi24_base=_m2_u?(_w23^_2h[4]):_w23;{
#define _S24_T(_w24,_c24) do{u32 _w25=_w24;_Zf _p25;_Zc(25,_w25,_c24,_p25);b1 _ub25=(b1)!(g_fp_u10^g_cur_id0^g_cur_b21);_Z5 _s25_0,_s25_1,_s25;_Ze(25,_p25,_s24,(b1)!_ub25,_ub25,_s25_0,_s25_1);_s25=_ub25?_s25_1:_s25_0;if(_Z3(_s25)){_Zd(25,_w25,_p25,_c24,_c25);{b1 _ub26=(b1)!(g_cur_c9^g_cur_b21);for(U _wi26=0u;_wi26<2u&&!_Zh;_wi26++){U _w26=_wi26?(_w25^0x04000000u):_w25;_Zf _p26;_Zc(26,_w26,_c25,_p26);_Z5 _s26_0,_s26_1,_s26;_Ze(26,_p26,_s25,(b1)!_ub26,_ub26,_s26_0,_s26_1);_s26=_ub26?_s26_1:_s26_0;if(_Z3(_s26)){_Zd(26,_w26,_p26,_c25,_c26);p1_w15_s26(_w26,_c26,_s26);}}}}}while(0)
{_Zf _p24_0={0},_p24_1={0};b1 _ub24=_Q;if(!_Zh){_W0(24,_c23,_p24_0);_Z5 _s24_0,_s24_1,_s24;_Ze(24,_p24_0,_s23,(b1)!_ub24,_ub24,_s24_0,_s24_1);_s24=_ub24?_s24_1:_s24_0;if(_Z3(_s24)){_W4(24,_p24_0,_c23,_c24);_S24_T(_wi24_base,_c24);}if(!_Zh){U _w24=_wi24_base^_yZ;_W2(24,_p24_0,_p24_1);_Ze(24,_p24_1,_s23,(b1)!_ub24,_ub24,_s24_0,_s24_1);_s24=_ub24?_s24_1:_s24_0;if(_Z3(_s24)){_W6(24,_p24_1,_c23,_c24);_S24_T(_w24,_c24);}}}}
#undef _S24_T
}_Q=0;_yY(_m0_24,_m1_24,0u);}}LN _a4 p1_w15_s19(U _w19,c14_t _c19,_Z5 _s19){_ad{U _m1_20=(U)_yz;for(U _vr20=0;_vr20<2&&!_Zh;_vr20++){_R=(b1)_vr20;_yY(_vr20,_m1_20,0u);U _wi20_base=_vr20?(_w19^_2h[1]):_w19;{_Zf _p20_0={0},_p20_1={0};b1 _ub20=_R;for(U _wi20=0;_wi20<2&&!_Zh;_wi20++){U _w20=_wi20?(_wi20_base^0x00100000u):_wi20_base;_Z5 _s20_0,_s20_1,_s20;if(!_wi20){_Zc(20,_w20,_c19,_p20_0);_Ze(20,_p20_0,_s19,(b1)!_ub20,_ub20,_s20_0,_s20_1);}else{_W2(20,_p20_0,_p20_1);_Ze(20,_p20_1,_s19,(b1)!_ub20,_ub20,_s20_0,_s20_1);}_s20=_ub20?_s20_1:_s20_0;if(_Z3(_s20)){c14_t _c20;if(!_wi20){_Zd(20,_w20,_p20_0,_c19,_t20);_c20=_t20;}else{_W8(20,_w20,_p20_1,_c19,_t20);_c20=_t20;}{U _w21=_w20;_Zf _p21;_Zc(21,_w21,_c20,_p21);_Z5 _s21_0,_s21_1;_Ze(21,_p21,_s20,1,1,_s21_0,_s21_1);if(_Z3(_s21_0)|_Z3(_s21_1)){_Zd(21,_w21,_p21,_c20,_c21);for(U _ui21=0;_ui21<2&&!_Zh;_ui21++){_Z5 _s21=_ui21?_s21_1:_s21_0;if(!_Z3(_s21))_a2;_0f=(b1)_ui21;{U _wi22_base=_yz?(_w21^_2h[2]):_w21;{_Zf _p22_0={0},_p22_1={0};b1 _ub22=_yz;for(U _wi22=0;_wi22<2&&!_Zh;_wi22++){U _w22=_wi22?(_wi22_base^0x00400000u):_wi22_base;_Z5 _s22_0,_s22_1,_s22;if(!_wi22){_W0(22,_c21,_p22_0);_Ze(22,_p22_0,_s21,(b1)!_ub22,_ub22,_s22_0,_s22_1);}else{_W2(22,_p22_0,_p22_1);_Ze(22,_p22_1,_s21,(b1)!_ub22,_ub22,_s22_0,_s22_1);}_s22=_ub22?_s22_1:_s22_0;if(_Z3(_s22)){c14_t _c22;if(!_wi22){_W4(22,_p22_0,_c21,_t22);_c22=_t22;}else{_W6(22,_p22_1,_c21,_t22);_c22=_t22;}U _w23=_w22;_Zf _p23;_Zc(23,_w23,_c22,_p23);b1 _ub23=(b1)(_A^_x4);_Z5 _s23_0,_s23_1,_s23;_Ze(23,_p23,_s22,(b1)!_ub23,_ub23,_s23_0,_s23_1);_s23=_ub23?_s23_1:_s23_0;if(_Z3(_s23)){_Zd(23,_w23,_p23,_c22,_c23);p1_w15_s23(_w23,_c23,_s23);}}}}}}}_0f=0;}}}}}_R=0;_yY(0u,_m1_20,0u);}}LN _a4 p1_w15_s15(U _w15,c14_t _c15,_Z5 _s15){R41_RTICK(10);if _dj{_Zh=1;Y;}b1 _ab1_28=_Z0.b28,_ab1_29=_Z0.b29,_ab1_30=_Z0.b30,_ab1_31=_Z0.b31;{_Zf _p16_0={0},_p16_1={0};for(U _m2=0;_m2<(_xC?2u:1u)&&!_Zh;_m2++){_xX=(u8)_m2;U _w16=_w15;if(_m2){b1 _c0=_ab1_28,_c1=(b1)(_ab1_29&_c0),_c2=(b1)(_ab1_30&_c1);_Z0.b28=(b1)!_ab1_28;_Z0.b29=(b1)(_ab1_29^_c0);_Z0.b30=(b1)(_ab1_30^_c1);_Z0.b31=(b1)(_ab1_31^_c2);_w16^=_ya;}{_Z5 _s16_0,_s16_1;if(!_m2){_Zc(16,_w16,_c15,_p16_0);_Ze(16,_p16_0,_s15,1,1,_s16_0,_s16_1);}else{_W2(16,_p16_0,_p16_1);_Ze(16,_p16_1,_s15,1,1,_s16_0,_s16_1);}if(_Z3(_s16_0)|_Z3(_s16_1)){c14_t _c16;if(!_m2){_Zd(16,_w16,_p16_0,_c15,_t16);_c16=_t16;}else{_W8(16,_w16,_p16_1,_c15,_t16);_c16=_t16;}for(U _ui16=0;_ui16<2&&!_Zh;_ui16++){_Z5 _s16=_ui16?_s16_1:_s16_0;if(!_Z3(_s16))_a2;_5=(b1)_ui16;{U _w17=_w16;_Zf _p17;_Zc(17,_w17,_c16,_p17);b1 _u17=(b1)(((!_A)&_z)?1u:(b1)!_5);_0d=_u17;_Z5 _s17_0,_s17_1,_s17;_Ze(17,_p17,_s16,(b1)!_u17,_u17,_s17_0,_s17_1);_s17=_u17?_s17_1:_s17_0;if(_Z3(_s17)){_Zd(17,_w17,_p17,_c16,_c17);{_Zf _p18_0={0},_p18_1={0};for(U _wi18=0;_wi18<2&&!_Zh;_wi18++){U _w18=_wi18?(_w17^0x00040000u):_w17;_Z5 _s18_0,_s18_1;if(!_wi18){_W0(18,_c17,_p18_0);_Ze(18,_p18_0,_s17,g_cur_b21,(b1)!g_cur_b21,_s18_0,_s18_1);}else{_W2(18,_p18_0,_p18_1);_Ze(18,_p18_1,_s17,g_cur_b21,(b1)!g_cur_b21,_s18_0,_s18_1);}_Z5 _s18=g_cur_b21?_s18_0:_s18_1;if(_Z3(_s18)){c14_t _c18;if(!_wi18){_W4(18,_p18_0,_c17,_t18);_c18=_t18;}else{_W6(18,_p18_1,_c17,_t18);_c18=_t18;}{U _w19=_w18;_Zf _p19;_Zc(19,_w19,_c18,_p19);b1 _ub19=(b1)(_yy^_yx);_Z5 _s19_0,_s19_1,_s19;_Ze(19,_p19,_s18,(b1)!_ub19,_ub19,_s19_0,_s19_1);_s19=_ub19?_s19_1:_s19_0;if(_Z3(_s19)){_Zd(19,_w19,_p19,_c18,_c19);p1_w15_s19(_w19,_c19,_s19);}}}}}}_0d=0;}}}_5=0;}}}_xX=0;_Z0.b28=_ab1_28;_Z0.b29=_ab1_29;_Z0.b30=_ab1_30;_Z0.b31=_ab1_31;}LN _a4 p1_w15_s11(U _w11,c14_t _c11,_Z5 _s11){_ad for(U _d12=0;_d12<(R41_D10_8X?2u:1u)&&!_Zh;_d12++){U _wi12_base=_d12?(_w11^_0D):_w11;{U _w12=_wi12_base;_Zf _p12;_Zc(12,_w12,_c11,_p12);_Z5 _s12_0,_s12_1;_Ze(12,_p12,_s11,1,1,_s12_0,_s12_1);if(_Z3(_s12_0)|_Z3(_s12_1)){_Zd(12,_w12,_p12,_c11,_c12);for(U _ui12=0;_ui12<2&&!_Zh;_ui12++){_Z5 _s12=_ui12?_s12_1:_s12_0;if(!_Z3(_s12))_a2;_A=(b1)_ui12;{U _bk13=((U)_yx<<4)|((U)_yN<<3)|((U)_yy<<1)|(U)_x4;b1 _u5_13=_C;for(U _vr13=0;_vr13<2&&!_Zh;_vr13++){_yX=(b1)_vr13;_yz=_vr13?_u5_13:(b1)!_u5_13;_o=(u8)(_bk13|(_vr13<<2));set_r14_bits_13_31(_yn((U)_o));{_Zf _p13_0={0},_p13_1={0};for(U _wi13=0;_wi13<2&&!_Zh;_wi13++){U _w13=_wi13?(_w12^_0C):_w12;_Z5 _s13_0,_s13_1;if(!_wi13){_W0(13,_c12,_p13_0);_Ze(13,_p13_0,_s12,1,1,_s13_0,_s13_1);}else{_W2(13,_p13_0,_p13_1);_Ze(13,_p13_1,_s12,1,1,_s13_0,_s13_1);}if(_Z3(_s13_0)|_Z3(_s13_1)){c14_t _c13;if(!_wi13){_W4(13,_p13_0,_c12,_t13);_c13=_t13;}else{_W6(13,_p13_1,_c12,_t13);_c13=_t13;}for(U _ui13=0;_ui13<2&&!_Zh;_ui13++){_Z5 _s13=_ui13?_s13_1:_s13_0;if(!_Z3(_s13))_a2;_z=(b1)_ui13;{U _w14=_w13;_Zf _p14;_Zc(14,_w14,_c13,_p14);_Z5 _s14_0,_s14_1;_Ze(14,_p14,_s13,1,1,_s14_0,_s14_1);for(U _b21=0u;_b21<2u&&!_Zh;_b21++){g_cur_b21=(u8)_b21;U _w14_b=_b21?(_w14^0x00200000u):_w14;b1 _svm1=_yz;_yz=(b1)(_svm1^_b21);U _sv_ce0r=g_ce0r_full_0,_sv_r14=_yn((U)_o&31u);if(_b21){U v76_dd=_yH(((U)_o&31u)|32u)-_L2;_ce0r_base_b21=g_ce0r_full_0;w15_b1_set_ce0r_hi15(g_ce0r_full_0+0x00088000u);w15_b1_set_r14_hi15((g_r14_0+v76_dd)+0x00088000u);}_Z5 _s14=_b21?_s14_1:_s14_0;if(_Z3(_s14)){_Zd(14,_w14_b,_p14,_c13,_c14);{_Zf _p15_0={0},_p15_1={0};for(U _wi15=0;_wi15<2&&!_Zh;_wi15++){U _w15=_wi15?(_w14_b^0x00008000u):_w14_b;_Z5 _s15_0,_s15_1;if(!_wi15){_W0(15,_c14,_p15_0);_Ze(15,_p15_0,_s14,g_cur_b21,(b1)!g_cur_b21,_s15_0,_s15_1);}else{_W2(15,_p15_0,_p15_1);_Ze(15,_p15_1,_s14,g_cur_b21,(b1)!g_cur_b21,_s15_0,_s15_1);}_Z5 _s15=g_cur_b21?_s15_0:_s15_1;if(_Z3(_s15)){c14_t _c15;if(!_wi15){_W4(15,_p15_0,_c14,_t15);_c15=_t15;}else{_W6(15,_p15_1,_c14,_t15);_c15=_t15;}p1_w15_s15(_w15,_c15,_s15);}}}}if(_b21){w15_b1_set_ce0r_hi15(_sv_ce0r);w15_b1_set_r14_hi15(_sv_r14);}_yz=_svm1;}g_cur_b21=0u;}}}_z=0;}}}_yX=0;_yz=(b1)!_u5_13;_o=(u8)_bk13;set_r14_bits_13_31(_yn(_bk13));}}}_A=0;}}}LN _a4 p1_w15_s8(U _w8,c14_t _c8,_Z5 _s8){_ad{U _bk9=((U)_yx<<4)|(U)_x4;for(U _vr9=0;_vr9<2&&!_Zh;_vr9++){_yN=(b1)_vr9;set_r14_bits_9_31(_yn(_bk9|(_vr9<<3)));{_Zf _p9_0={0},_p9_1={0};for(U _wi9=0;_wi9<2&&!_Zh;_wi9++){U _w9=_wi9?(_w8^0x00000200u):_w8;_Z5 _s9_0,_s9_1;if(!_wi9){_W0(9,_c8,_p9_0);_Ze(9,_p9_0,_s8,0,1,_s9_0,_s9_1);}else{_W2(9,_p9_0,_p9_1);_Ze(9,_p9_1,_s8,0,1,_s9_0,_s9_1);}_Z5 _s9=_s9_1;if(_Z3(_s9)){c14_t _c9;if(!_wi9){_W4(9,_p9_0,_c8,_t9);_c9=_t9;}else{_W6(9,_p9_1,_c8,_t9);_c9=_t9;}{_Zf _p10_0={0},_p10_1={0};for(U _wi10=0;_wi10<2&&!_Zh;_wi10++){U _w10=_wi10?(_w9^_0E):_w9;_Z5 _s10_0,_s10_1;if(!_wi10){_W0(10,_c9,_p10_0);_Ze(10,_p10_0,_s9,1,1,_s10_0,_s10_1);}else{_W2(10,_p10_0,_p10_1);_Ze(10,_p10_1,_s9,1,1,_s10_0,_s10_1);}if(_Z3(_s10_0)|_Z3(_s10_1)){c14_t _c10;if(!_wi10){_W4(10,_p10_0,_c9,_t10);_c10=_t10;}else{_W6(10,_p10_1,_c9,_t10);_c10=_t10;}for(U _ui10=0;_ui10<2&&!_Zh;_ui10++){_Z5 _s10=_ui10?_s10_1:_s10_0;if(!_Z3(_s10))_a2;_P=(b1)_ui10;{_Zf _p11_0={0},_p11_1={0};for(U _wi11=0;_wi11<2&&!_Zh;_wi11++){U _w11=_wi11?(_w10^0x00000800u):_w10;_Z5 _s11_0,_s11_1;if(!_wi11){_W0(11,_c10,_p11_0);_Ze(11,_p11_0,_s10,1,0,_s11_0,_s11_1);}else{_W2(11,_p11_0,_p11_1);_Ze(11,_p11_1,_s10,1,0,_s11_0,_s11_1);}_Z5 _s11=_s11_0;if(_Z3(_s11)){c14_t _c11;if(!_wi11){_W4(11,_p11_0,_c10,_t11);_c11=_t11;}else{_W6(11,_p11_1,_c10,_t11);_c11=_t11;}p1_w15_s11(_w11,_c11,_s11);}}}}_P=0;}}}}}}}_yN=0;set_r14_bits_9_31(_yn(_bk9));}}LN _a4 p1_w15_s4(U _w4,c14_t _c4,_Z5 _s4){_ad for(U _vr5=0;_vr5<2&&!_Zh;_vr5++){_C=(b1)_vr5;{_Zf _p5_0={0},_p5_1={0};b1 _ub5=_C;for(U _wi5=0;_wi5<2&&!_Zh;_wi5++){U _w5=_wi5?(_w4^0x00000020u):_w4;_Z5 _s5_0,_s5_1,_s5;if(!_wi5){_W1(5,_c4,_p5_0);_Ye(5,_p5_0,_s4,(b1)!_ub5,_ub5,_s5_0,_s5_1);}else{_W3(5,_p5_0,_p5_1);_Ye(5,_p5_1,_s4,(b1)!_ub5,_ub5,_s5_0,_s5_1);}_s5=_ub5?_s5_1:_s5_0;if(_Z3(_s5)){c14_t _c5;if(!_wi5){_W5(5,_p5_0,_c4,_t5);_c5=_t5;}else{_W7(5,_p5_1,_c4,_t5);_c5=_t5;}{U _bk6=((U)_yx<<4);for(U _vr6=0;_vr6<2&&!_Zh;_vr6++){_x4=(b1)_vr6;_2l(_yn(_bk6|_vr6));{_Zf _p6_0={0},_p6_1={0};for(U _wi6=0;_wi6<2&&!_Zh;_wi6++){U _w6=_wi6?(_w5^_0N):_w5;_Z5 _s6_0,_s6_1,_s6;if(!_wi6){_W0(6,_c5,_p6_0);_Ze(6,_p6_0,_s5,1,1,_s6_0,_s6_1);}else{_W2(6,_p6_0,_p6_1);_Ze(6,_p6_1,_s5,1,1,_s6_0,_s6_1);}_Yf(_s6_0,_s6_1,_s6);if(_Z3(_s6)){c14_t _c6;if(!_wi6){_W4(6,_p6_0,_c5,_t6);_c6=_t6;}else{_W6(6,_p6_1,_c5,_t6);_c6=_t6;}{_Zf _p7_0={0},_p7_1={0};for(U _wi7=0;_wi7<2&&!_Zh;_wi7++){U _w7=_wi7?(_w6^0x00000080u):_w6;_Z5 _s7_0,_s7_1;if(!_wi7){_W0(7,_c6,_p7_0);_Ze(7,_p7_0,_s6,0,1,_s7_0,_s7_1);}else{_W2(7,_p7_0,_p7_1);_Ze(7,_p7_1,_s6,0,1,_s7_0,_s7_1);}_Z5 _s7=_s7_1;if(_Z3(_s7)){c14_t _c7;if(!_wi7){_W4(7,_p7_0,_c6,_t7);_c7=_t7;}else{_W6(7,_p7_1,_c6,_t7);_c7=_t7;}{_Zf _p8_0={0},_p8_1={0};for(U _wi8=0;_wi8<2&&!_Zh;_wi8++){U _w8=_wi8?(_w7^_0M):_w7;_Z5 _s8_0,_s8_1;if(!_wi8){_W0(8,_c7,_p8_0);_Ze(8,_p8_0,_s7,1,0,_s8_0,_s8_1);}else{_W2(8,_p8_0,_p8_1);_Ze(8,_p8_1,_s7,1,0,_s8_0,_s8_1);}_Z5 _s8=_s8_0;if(_Z3(_s8)){c14_t _c8;if(!_wi8){_W4(8,_p8_0,_c7,_t8);_c8=_t8;}else{_W6(8,_p8_1,_c7,_t8);_c8=_t8;}p1_w15_s8(_w8,_c8,_s8);}}}}}}}}}}_x4=0;_2l(_yn(_bk6));}}}}}_C=0;}LN _a4 p1_w15_flat(_a4){_yx=0;_yy=0;_C=0;_x4=0;_yN=0;_yX=0;_R=0;_yz=0;_Q=0;_o=0;_yS=0;_P=0;_A=0;_z=0;_5=0;_0d=0;_0f=0;_0e=0;g_ce0r_hi_base=_1W();_1C();_a7 U _w_base=R41_F15_W0;_a7 U _vec0=_0x;b1 ab0=(b1)(_Z2._i&1),ab1=(b1)(_Z2._h&1);b1 t11l=(b1)(_Z2._xv&1),t11r=(b1)(_Z2._xw&1);b1 cchL=(b1)(_Z2._e&1),mchL=(b1)(_Z2._b&1);b1 cchR=(b1)(_Z2._d&1),mchR=(b1)(_Z2._a&1);b1 ce0l=(b1)(_Z2._O&1),ce0r=(b1)(_Z2._I&1);b1 cmL=(b1)(_Z2._k&1),xmL=(b1)(_Z2._g&1);b1 cmR=(b1)(_Z2._j&1),xmR=(b1)(_Z2._f&1);b1 ct0l=(b1)(_Z2._N&1),ct0r=(b1)(_Z2._M&1);b1 ar8=(b1)(_Z2.AR8&1),al8=(b1)(_Z2.AL8&1);b1 er12=(b1)(_Z2.ER12&1),el12=(b1)(_Z2.EL12&1);b1 nr=(b1)!(_Z2.rhs14&1);for(U _wi0=0;_wi0<2&&!_Zh;_wi0++){b1 _wb0=(b1)_wi0;U _w0=_wb0?(_w_base^_vec0):_w_base;b1 el11=ab0^_wb0,nb0=((b1)!ab0)&_wb0;b1 er11=ab1^_wb0,nb1=((b1)!ab1)&_wb0;b1 al7=el11^t11l,nb2=((b1)!el11)&t11l;b1 ar7=er11^t11r,nb3=((b1)!er11)&t11r;b1 chL=cchL^(mchL&el11),chR=cchR^(mchR&er11);b1 e10L=ce0l^chL,nb4=((b1)!ce0l)&chL;b1 e10R=ce0r^chR,nb5=((b1)!ce0r)&chR;b1 mL=cmL^(xmL&al7),mR=cmR^(xmR&ar7);b1 t10L=ct0l^mL,nb6=((b1)!ct0l)&mL;b1 t10R=ct0r^mR,nb7=((b1)!ct0r)&mR;b1 da1=e10R^t10R,nb8=((b1)!e10R)&t10R;b1 da2=e10L^t10L,nb9=((b1)!e10L)&t10L;b1 ba1=(b1)!da1,ba2=(b1)!da2,be1=(b1)!e10R,be2=(b1)!e10L;c14_t _c0={nb0,nb1,nb2,nb3,nb4,nb5,nb6,nb7,nb8,nb9,da1,da2,e10R,e10L};pre15_t _p0s;_p0s.ba1=ba1;_p0s.ba2=ba2;_p0s.be1=be1;_p0s.be2=be2;_p0s.ar8=ar8;_p0s.ar7=ar7;_p0s.al8=al8;_p0s.al7=al7;_p0s.er12=er12;_p0s.er11=er11;_p0s.el12=el12;_p0s.el11=el11;_p0s.nr=nr;pk6_t _pi0;_pi0.q1=1;_pi0.q0=0;_pi0.ca1=0;_pi0.ca2=0;_pi0.ce1=0;_pi0.ce2=0;_Z5 _s0_0,_s0_1,_s0;w15_advance_state(&_p0s,_J7(_pi0),1,1,&_s0_0,&_s0_1);_s0=_L3(_s0_0,_s0_1);if(_Z3(_s0)){{_Zf _p1_0={0},_p1_1={0};for(U _wi1=0;_wi1<2&&!_Zh;_wi1++){U _w1=_wi1?(_w0^0x00000002u):_w0;_Z5 _s1_0,_s1_1,_s1;if(!_wi1){_W1(1,_c0,_p1_0);_Ye(1,_p1_0,_s0,1,1,_s1_0,_s1_1);}else{_W3(1,_p1_0,_p1_1);_Ye(1,_p1_1,_s0,1,1,_s1_0,_s1_1);}_Yf(_s1_0,_s1_1,_s1);if(_Z3(_s1)){c14_t _c1;if(!_wi1){_W5(1,_p1_0,_c0,_t1);_c1=_t1;}else{_W7(1,_p1_1,_c0,_t1);_c1=_t1;}{U _or2=_Z2.rhs14;for(U _vr2=0;_vr2<2&&!_Zh;_vr2++){_yx=(b1)_vr2;set_r14_o_2_5(_yn(_vr2<<4));{U _w2=_w1;_Zf _p2;_Yc(2,_w2,_c1,_p2);_Z5 _s2_0,_s2_1,_s2;_Ye(2,_p2,_s1,1,1,_s2_0,_s2_1);_Yf(_s2_0,_s2_1,_s2);if(_Z3(_s2)){_Yd(2,_w2,_p2,_c1,_c2);{_Zf _p3_0={0},_p3_1={0};for(U _wi3=0;_wi3<2&&!_Zh;_wi3++){U _w3=_wi3?(_w2^0x00000008u):_w2;_Z5 _s3_0,_s3_1,_s3;if(!_wi3){_W1(3,_c2,_p3_0);_Ye(3,_p3_0,_s2,1,1,_s3_0,_s3_1);}else{_W3(3,_p3_0,_p3_1);_Ye(3,_p3_1,_s2,1,1,_s3_0,_s3_1);}_Yf(_s3_0,_s3_1,_s3);if(_Z3(_s3)){c14_t _c3;if(!_wi3){_W5(3,_p3_0,_c2,_t3);_c3=_t3;}else{_W7(3,_p3_1,_c2,_t3);_c3=_t3;}for(U _vr4=0;_vr4<2&&!_Zh;_vr4++){_yy=(b1)_vr4;{U _w4=_w3;_Zf _p4;_Yc(4,_w4,_c3,_p4);b1 _ub4=_yy;_Z5 _s4_0,_s4_1,_s4;_Ye(4,_p4,_s3,(b1)!_ub4,_ub4,_s4_0,_s4_1);_s4=_ub4?_s4_1:_s4_0;if(_Z3(_s4)){_Yd(4,_w4,_p4,_c3,_c4);p1_w15_s4(_w4,_c4,_s4);}}}_yy=0;}}}}}}_yx=0;_Z2.rhs14=_or2;}}}}}}}
#define _PF(F,k) ((u32)_Z0.F##k<<k##u)
#define _PKW(F) _PF(F,6)|_PF(F,7)|_PF(F,8)|_PF(F,9)|_PF(F,10)|_PF(F,11)|_PF(F,12)|_PF(F,13)|_PF(F,14)|_PF(F,15)|_PF(F,16)|_PF(F,17)|_PF(F,18)|_PF(F,19)|_PF(F,20)|_PF(F,21)|_PF(F,22)|_PF(F,23)|_PF(F,24)|_PF(F,25)|_PF(F,26)|_PF(F,27)|_PF(F,28)|_PF(F,29)|_PF(F,30)|_PF(F,31)
#define _PKFN(N,F) AI u32 pack_w15_u31_##N(u32 lo){return(lo&0x3Fu)|_PKW(F);}
_PKFN(ab0,a)_PKFN(ab1,b)_PKFN(t11l,c)_PKFN(t11r,d)_PKFN(ce0l,e)_PKFN(ce0r,f)_PKFN(ct0l,g)_PKFN(ct0r,h)
#define LO11_NEG0(e) (e)
#define LO11_NEG1(e) ((b1)!(e))
#define LO11_S(b,pid,qid,neg,op) do { \
b1 _d0=neg(c0_##b^p##qid##_b0),_d1=neg(c1_##b^p##qid##_b1),_d2=neg(c2_##b^p##qid##_b2),_d3=neg(c3_##b^p##qid##_b3);\
b1 _mR=(b1)(mb##b^(mx##b&_d0)),_mL=(b1)(lb##b^(lx##b&_d1)),_cR=(b1)(rb##b^(re##b&_d2)),_cL=(b1)(cb##b^(le##b&_d3));\
b1 _x0=(b1)(_mR^_cL),_s0=(b1)(_x0^((b1)!_mL)),_t=(b1)(_s0^((b1)!_cR)),_u=(b1)(_t^((b1)!rh##b));\
b1 _ok=(b1)(p##qid##_ok&((b1)!(p##qid##_c0^_u)));\
b1 _b0=(b1)(((b1)!c0_##b)op p##qid##_b0),_b1=(b1)(((b1)!c1_##b)op p##qid##_b1),_b2=(b1)(((b1)!c2_##b)op p##qid##_b2),_b3=(b1)(((b1)!c3_##b)op p##qid##_b3);\
b1 _g0=(b1)((_mR&_cL)|(_x0&((b1)!_mL))),_g1=(b1)((_s0&((b1)!_cR))|(_t&((b1)!rh##b)));\
b1 _x1=(b1)(_g0^_g1),_sc=(b1)(_x1^p##qid##_c0),_cc2=(b1)((_g0&_g1)|(_x1&p##qid##_c0));\
b1 _c0=(b1)(p##qid##_c1^_sc),_h1=(b1)(p##qid##_c1&_sc),_u2=(b1)(p##qid##_c2|_h1),_c1=(b1)(_u2^_cc2),_c2=(b1)(_u2&_cc2);\
p##pid##_ok=_ok;p##pid##_b0=_b0;p##pid##_b1=_b1;p##pid##_b2=_b2;p##pid##_b3=_b3;p##pid##_c0=_c0;p##pid##_c1=_c1;p##pid##_c2=_c2;\
}while(0)
#define LO11_E(pid,neg) do { \
b1 _d0=neg(c0_10^p##pid##_b0),_d1=neg(c1_10^p##pid##_b1),_d2=neg(c2_10^p##pid##_b2),_d3=neg(c3_10^p##pid##_b3);\
b1 _mR=(b1)(mb10^(mx10&_d0)),_mL=(b1)(lb10^(lx10&_d1)),_cR=(b1)(rb10^(re10&_d2)),_cL=(b1)(cb10^(le10&_d3));\
b1 _u=(b1)((((_mR^_cL)^((b1)!_mL))^((b1)!_cR))^((b1)!rh10));\
p##pid##_ok=(b1)(p##pid##_ok&((b1)!(p##pid##_c0^_u)));\
}while(0)
#define LO11_S0(b,pid,qid) LO11_S(b,pid,qid,LO11_NEG0,&)
#define LO11_S1(b,pid,qid) LO11_S(b,pid,qid,LO11_NEG1,|)
#define LO11_E0(pid) LO11_E(pid,LO11_NEG0)
#define LO11_E1(pid) LO11_E(pid,LO11_NEG1)
LN U _14(U ca1,U ca2,U ce1,U ce2,U ca1b,U ca2b,U ce1b,U ce2b,U mar_b,U mar_x,U mal_b,U mal_x,U cer_b,U cer_e,U cel_b,U cel_e,U rhs13,b1 is_b2){b1 c0_0=_B(ca1,0),c1_0=_B(ca2,0),c2_0=_B(ce1,0),c3_0=_B(ce2,0),mb0=_B(mar_b,0),mx0=_B(mar_x,0),lb0=_B(mal_b,0),lx0=_B(mal_x,0),rb0=_B(cer_b,0),re0=_B(cer_e,0),cb0=_B(cel_b,0),le0=_B(cel_e,0),rh0=_B(rhs13,0);b1 c0_1=_B(ca1,1),c1_1=_B(ca2,1),c2_1=_B(ce1,1),c3_1=_B(ce2,1),mb1=_B(mar_b,1),mx1=_B(mar_x,1),lb1=_B(mal_b,1),lx1=_B(mal_x,1),rb1=_B(cer_b,1),re1=_B(cer_e,1),cb1=_B(cel_b,1),le1=_B(cel_e,1),rh1=_B(rhs13,1);b1 c0_2=_B(ca1,2),c1_2=_B(ca2,2),c2_2=_B(ce1,2),c3_2=_B(ce2,2),mb2=_B(mar_b,2),mx2=_B(mar_x,2),lb2=_B(mal_b,2),lx2=_B(mal_x,2),rb2=_B(cer_b,2),re2=_B(cer_e,2),cb2=_B(cel_b,2),le2=_B(cel_e,2),rh2=_B(rhs13,2);b1 c0_3=_B(ca1,3),c1_3=_B(ca2,3),c2_3=_B(ce1,3),c3_3=_B(ce2,3),mb3=_B(mar_b,3),mx3=_B(mar_x,3),lb3=_B(mal_b,3),lx3=_B(mal_x,3),rb3=_B(cer_b,3),re3=_B(cer_e,3),cb3=_B(cel_b,3),le3=_B(cel_e,3),rh3=_B(rhs13,3);b1 c0_4=_B(ca1,4),c1_4=_B(ca2,4),c2_4=_B(ce1,4),c3_4=_B(ce2,4),mb4=_B(mar_b,4),mx4=_B(mar_x,4),lb4=_B(mal_b,4),lx4=_B(mal_x,4),rb4=_B(cer_b,4),re4=_B(cer_e,4),cb4=_B(cel_b,4),le4=_B(cel_e,4),rh4=_B(rhs13,4);b1 c0_5=_B(ca1,5),c1_5=_B(ca2,5),c2_5=_B(ce1,5),c3_5=_B(ce2,5),mb5=_B(mar_b,5),mx5=_B(mar_x,5),lb5=_B(mal_b,5),lx5=_B(mal_x,5),rb5=_B(cer_b,5),re5=_B(cer_e,5),cb5=_B(cel_b,5),le5=_B(cel_e,5),rh5=_B(rhs13,5);b1 c0_6=_B(ca1,6),c1_6=_B(ca2,6),c2_6=_B(ce1,6),c3_6=_B(ce2,6),mb6=_B(mar_b,6),mx6=_B(mar_x,6),lb6=_B(mal_b,6),lx6=_B(mal_x,6),rb6=_B(cer_b,6),re6=_B(cer_e,6),cb6=_B(cel_b,6),le6=_B(cel_e,6),rh6=_B(rhs13,6);b1 c0_7=_B(ca1,7),c1_7=_B(ca2,7),c2_7=_B(ce1,7),c3_7=_B(ce2,7),mb7=_B(mar_b,7),mx7=_B(mar_x,7),lb7=_B(mal_b,7),lx7=_B(mal_x,7),rb7=_B(cer_b,7),re7=_B(cer_e,7),cb7=_B(cel_b,7),le7=_B(cel_e,7),rh7=_B(rhs13,7);b1 c0_8=_B(ca1,8),c1_8=_B(ca2,8),c2_8=_B(ce1,8),c3_8=_B(ce2,8),mb8=_B(mar_b,8),mx8=_B(mar_x,8),lb8=_B(mal_b,8),lx8=_B(mal_x,8),rb8=_B(cer_b,8),re8=_B(cer_e,8),cb8=_B(cel_b,8),le8=_B(cel_e,8),rh8=_B(rhs13,8);b1 c0_9=_B(ca1,9),c1_9=_B(ca2,9),c2_9=_B(ce1,9),c3_9=_B(ce2,9),mb9=_B(mar_b,9),mx9=_B(mar_x,9),lb9=_B(mal_b,9),lx9=_B(mal_x,9),rb9=_B(cer_b,9),re9=_B(cer_e,9),cb9=_B(cel_b,9),le9=_B(cel_e,9),rh9=_B(rhs13,9);b1 c0_10=_B(ca1,10),c1_10=_B(ca2,10),c2_10=_B(ce1,10),c3_10=_B(ce2,10),mb10=_B(mar_b,10),mx10=_B(mar_x,10),lb10=_B(mal_b,10),lx10=_B(mal_x,10),rb10=_B(cer_b,10),re10=_B(cer_e,10),cb10=_B(cel_b,10),le10=_B(cel_e,10),rh10=_B(rhs13,10);b1 p0_mR=(b1)(mb0^(mx0&((b1)!c0_0))),p0_mL=(b1)(lb0^(lx0&((b1)!c1_0))),p0_cR=(b1)(rb0^(re0&((b1)!c2_0))),p0_cL=(b1)(cb0^(le0&((b1)!c3_0)));b1 p0_x0=(b1)(p0_mR^p0_cL),p0_s0=(b1)(p0_x0^((b1)!p0_mL)),p0_t=(b1)(p0_s0^((b1)!p0_cR)),p0_ok=(b1)(p0_t^((b1)!rh0));b1 p0_g0=(b1)((p0_mR&p0_cL)|(p0_x0&((b1)!p0_mL))),p0_g1=(b1)((p0_s0&((b1)!p0_cR))|(p0_t&((b1)!rh0)));b1 p0_sc=(b1)!(p0_g0^p0_g1),p0_cc2=(b1)(p0_g0|p0_g1);b1 p0_c0=(b1)!p0_sc,p0_c1=(b1)(p0_sc^p0_cc2),p0_c2=(b1)(p0_sc&p0_cc2),p0_b0=((b1)!c0_0),p0_b1=((b1)!c1_0),p0_b2=((b1)!c2_0),p0_b3=((b1)!c3_0);b1 p1_mR=(b1)(mb0^(mx0&c0_0)),p1_mL=(b1)(lb0^(lx0&c1_0)),p1_cR=(b1)(rb0^(re0&c2_0)),p1_cL=(b1)(cb0^(le0&c3_0));b1 p1_x0=(b1)(p1_mR^p1_cL),p1_s0=(b1)(p1_x0^((b1)!p1_mL)),p1_t=(b1)(p1_s0^((b1)!p1_cR)),p1_ok=(b1)(p1_t^((b1)!rh0));b1 p1_g0=(b1)((p1_mR&p1_cL)|(p1_x0&((b1)!p1_mL))),p1_g1=(b1)((p1_s0&((b1)!p1_cR))|(p1_t&((b1)!rh0)));b1 p1_sc=(b1)!(p1_g0^p1_g1),p1_cc2=(b1)(p1_g0|p1_g1);b1 p1_c0=(b1)!p1_sc,p1_c1=(b1)(p1_sc^p1_cc2),p1_c2=(b1)(p1_sc&p1_cc2),p1_b0=0,p1_b1=0,p1_b2=0,p1_b3=0;if(!_dk)Y 0u;b1 p2_ok=0,p2_b0=0,p2_b1=0,p2_b2=0,p2_b3=0,p2_c0=0,p2_c1=0,p2_c2=0;b1 p3_ok=0,p3_b0=0,p3_b1=0,p3_b2=0,p3_b3=0,p3_c0=0,p3_c1=0,p3_c2=0;b1 p4_ok=0,p4_b0=0,p4_b1=0,p4_b2=0,p4_b3=0,p4_c0=0,p4_c1=0,p4_c2=0;b1 p5_ok=0,p5_b0=0,p5_b1=0,p5_b2=0,p5_b3=0,p5_c0=0,p5_c1=0,p5_c2=0;b1 p6_ok=0,p6_b0=0,p6_b1=0,p6_b2=0,p6_b3=0,p6_c0=0,p6_c1=0,p6_c2=0;b1 p7_ok=0,p7_b0=0,p7_b1=0,p7_b2=0,p7_b3=0,p7_c0=0,p7_c1=0,p7_c2=0;_xp(1,0,0);_xp(1,1,1);if(!_dk)Y 0u;if(is_b2){_xp(2,2,0);_xp(2,3,1);_xe(2,0,0);_xe(2,1,1);}else{_xe(2,2,0);_xe(2,3,1);_xp(2,0,0);_xp(2,1,1);}if(!(p0_ok|p1_ok|p2_ok|p3_ok))Y 0u;b1 sa_c0_3=_B(ca1b,3),sa_c1_3=_B(ca2b,3),sa_c2_3=_B(ce1b,3),sa_c3_3=_B(ce2b,3);b1 sa_c0_4=_B(ca1b,4),sa_c1_4=_B(ca2b,4),sa_c2_4=_B(ce1b,4),sa_c3_4=_B(ce2b,4);b1 sa_c0_5=_B(ca1b,5),sa_c1_5=_B(ca2b,5),sa_c2_5=_B(ce1b,5),sa_c3_5=_B(ce2b,5);b1 sa_c0_6=_B(ca1b,6),sa_c1_6=_B(ca2b,6),sa_c2_6=_B(ce1b,6),sa_c3_6=_B(ce2b,6);b1 sa_c0_7=_B(ca1b,7),sa_c1_7=_B(ca2b,7),sa_c2_7=_B(ce1b,7),sa_c3_7=_B(ce2b,7);b1 sa_c0_8=_B(ca1b,8),sa_c1_8=_B(ca2b,8),sa_c2_8=_B(ce1b,8),sa_c3_8=_B(ce2b,8);b1 sa_c0_9=_B(ca1b,9),sa_c1_9=_B(ca2b,9),sa_c2_9=_B(ce1b,9),sa_c3_9=_B(ce2b,9);b1 sa_c0_10=_B(ca1b,10),sa_c1_10=_B(ca2b,10),sa_c2_10=_B(ce1b,10),sa_c3_10=_B(ce2b,10);b1 sv0_ok=p0_ok,sv0_b0=p0_b0,sv0_b1=p0_b1,sv0_b2=p0_b2,sv0_b3=p0_b3,sv0_c0=p0_c0,sv0_c1=p0_c1,sv0_c2=p0_c2;b1 sv1_ok=p1_ok,sv1_b0=p1_b0,sv1_b1=p1_b1,sv1_b2=p1_b2,sv1_b3=p1_b3,sv1_c0=p1_c0,sv1_c1=p1_c1,sv1_c2=p1_c2;b1 sv2_ok=p2_ok,sv2_b0=p2_b0,sv2_b1=p2_b1,sv2_b2=p2_b2,sv2_b3=p2_b3,sv2_c0=p2_c0,sv2_c1=p2_c1,sv2_c2=p2_c2;b1 sv3_ok=p3_ok,sv3_b0=p3_b0,sv3_b1=p3_b1,sv3_b2=p3_b2,sv3_b3=p3_b3,sv3_c0=p3_c0,sv3_c1=p3_c1,sv3_c2=p3_c2;U _res=0;do{_xe(3,0,0);_xe(3,1,1);_xe(3,2,2);_xe(3,3,3);_bQ _xe(4,0,0);_xe(4,1,1);_xe(4,2,2);_xe(4,3,3);_bQ _xe(5,0,0);_xe(5,1,1);_xe(5,2,2);_xe(5,3,3);_bQ _xe(6,0,0);_xe(6,1,1);_xe(6,2,2);_xe(6,3,3);_bQ _xe(7,4,0);_xe(7,5,1);_xe(7,6,2);_xe(7,7,3);_xp(7,0,0);_xp(7,1,1);_xp(7,2,2);_xp(7,3,3);_bP _xp(8,0,0);_xp(8,1,1);_xp(8,2,2);_xp(8,3,3);_xp(8,4,4);_xp(8,5,5);_xp(8,6,6);_xp(8,7,7);_bP _xp(9,0,0);_xp(9,1,1);_xe(9,2,2);_xe(9,3,3);_xp(9,4,4);_xp(9,5,5);_xe(9,6,6);_xe(9,7,7);_bP _yp(0);_yp(1);_yp(2);_yp(3);_yp(4);_yp(5);_yp(6);_yp(7);if(_dk|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok))_res|=1;}while(0);c0_3=sa_c0_3;c1_3=sa_c1_3;c2_3=sa_c2_3;c3_3=sa_c3_3;c0_4=sa_c0_4;c1_4=sa_c1_4;c2_4=sa_c2_4;c3_4=sa_c3_4;c0_5=sa_c0_5;c1_5=sa_c1_5;c2_5=sa_c2_5;c3_5=sa_c3_5;c0_6=sa_c0_6;c1_6=sa_c1_6;c2_6=sa_c2_6;c3_6=sa_c3_6;c0_7=sa_c0_7;c1_7=sa_c1_7;c2_7=sa_c2_7;c3_7=sa_c3_7;c0_8=sa_c0_8;c1_8=sa_c1_8;c2_8=sa_c2_8;c3_8=sa_c3_8;c0_9=sa_c0_9;c1_9=sa_c1_9;c2_9=sa_c2_9;c3_9=sa_c3_9;c0_10=sa_c0_10;c1_10=sa_c1_10;c2_10=sa_c2_10;c3_10=sa_c3_10;p0_ok=sv0_ok;p0_b0=sv0_b0;p0_b1=sv0_b1;p0_b2=sv0_b2;p0_b3=sv0_b3;p0_c0=sv0_c0;p0_c1=sv0_c1;p0_c2=sv0_c2;p1_ok=sv1_ok;p1_b0=sv1_b0;p1_b1=sv1_b1;p1_b2=sv1_b2;p1_b3=sv1_b3;p1_c0=sv1_c0;p1_c1=sv1_c1;p1_c2=sv1_c2;p2_ok=sv2_ok;p2_b0=sv2_b0;p2_b1=sv2_b1;p2_b2=sv2_b2;p2_b3=sv2_b3;p2_c0=sv2_c0;p2_c1=sv2_c1;p2_c2=sv2_c2;p3_ok=sv3_ok;p3_b0=sv3_b0;p3_b1=sv3_b1;p3_b2=sv3_b2;p3_b3=sv3_b3;p3_c0=sv3_c0;p3_c1=sv3_c1;p3_c2=sv3_c2;p4_ok=0;p5_ok=0;p6_ok=0;p7_ok=0;do{_xe(3,0,0);_xe(3,1,1);_xe(3,2,2);_xe(3,3,3);_bQ _xe(4,0,0);_xe(4,1,1);_xe(4,2,2);_xe(4,3,3);_bQ _xe(5,0,0);_xe(5,1,1);_xe(5,2,2);_xe(5,3,3);_bQ _xe(6,0,0);_xe(6,1,1);_xe(6,2,2);_xe(6,3,3);_bQ _xe(7,4,0);_xe(7,5,1);_xe(7,6,2);_xe(7,7,3);_xp(7,0,0);_xp(7,1,1);_xp(7,2,2);_xp(7,3,3);_bP _xp(8,0,0);_xp(8,1,1);_xp(8,2,2);_xp(8,3,3);_xp(8,4,4);_xp(8,5,5);_xp(8,6,6);_xp(8,7,7);_bP _xp(9,0,0);_xp(9,1,1);_xe(9,2,2);_xe(9,3,3);_xp(9,4,4);_xp(9,5,5);_xe(9,6,6);_xe(9,7,7);_bP _yp(0);_yp(1);_yp(2);_yp(3);_yp(4);_yp(5);_yp(6);_yp(7);if(_dk|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok))_res|=2;}while(0);Y _res;}
#undef LO11_NEG0
#undef LO11_NEG1
#undef LO11_S
#undef LO11_E
#undef LO11_S0
#undef LO11_S1
#undef LO11_E0
#undef LO11_E1
_a8 _bD{U s1_el14,s1_er14,s1_el13,s1_er13,_y,_v;U s0_al10,s0_ar10,s0_al9,s0_ar9,_K,_J;b1 al10_31,ar10_31;}u4_s_t;_a1 u4_s_t _Y6[5]A32;_a1 u16 g_u31_hbits=0;_a8 _bD{U c_el13,c_er13,c_el12,c_er12,_G,_E,c_el11b,c_er11b;U EL16,ER16,EL15,ER15,AL13,AR13,AL12,AR12,AL11,AR11,AL14,AR14;U u4_clr;U el14_0,er14_0,el13_0,er13_0,el12_0,er12_0,al10_0,ar10_0,al9_0,ar9_0,al8_0,ar8_0;u4_s_t s0;U base_el11,base_er11,base_t11L,base_t11R,base_ce10L,base_ce10R;U base_ct10L,base_ct10R,base_t9L,base_t9R,base_ce9L,base_ce9R,base_rhs;u8 el16_h,er16_h,el15_h,er15_h,al12_h,ar12_h,al11_h,ar11_h;u8 cel13_h,cer13_h,cel12_h,cer12_h,ct14L_hb,ct14R_hb,ct13L_h,ct13R_h,ct12L_h,ct12R_h;u8 b25_al9L,b25_al9R,b25_al8L,b25_al8R;U t4;_c o0;_yw h0;}_2n;AI _a4 u4_fill_hoisted(_c*o,_yw*h){U dba1=o->_a^o->_f;U dba2=o->_b^o->_g;U dbe1=o->_a,dbe2=o->_b;o->dba1=dba1;o->dba2=dba2;o->_m=o->AR8^o->AL8^o->ER12^o->EL12;o->_l=o->_m^dba1^dba2^(o->AR8&dba1)^(o->AL8&dba2)^((~o->ER12)&dbe1)^((~o->EL12)&dbe2);h->_e=(u8)(o->_e>>26);h->_b=(u8)(o->_b>>26);h->_d=(u8)(o->_d>>26);h->_a=(u8)(o->_a>>26);h->_k=(u8)(o->_k>>26);h->_g=(u8)(o->_g>>26);h->_j=(u8)(o->_j>>26);h->_f=(u8)(o->_f>>26);h->AR8=(u8)(o->AR8>>26);h->AL8=(u8)(o->AL8>>26);h->ER12=(u8)(o->ER12>>26);h->EL12=(u8)(o->EL12>>26);h->dba1=(u8)(o->dba1>>26);h->dba2=(u8)(o->dba2>>26);h->_m=(u8)(o->_m>>26);h->_l=(u8)(o->_l>>26);}AI _a4 u4_eval_full_0(_2n*ctx){_a7 U KW14R=_a0[14]+RING_DW14;U ER14=ctx->u4_clr|CG_VAL_U4;U EL14=ER14^_0y;U ch16L_=CH(ctx->EL16,ctx->EL15,EL14),ch16R_=CH(ctx->ER16,ctx->ER15,ER14);U EL13=ctx->c_el13-ch16L_,ER13=ctx->c_er13-ch16R_;U ch15L_=CH(ctx->EL15,EL14,EL13),ch15R_=CH(ctx->ER15,ER14,ER13);U EL12=ctx->c_el12-ch15L_,ER12=ctx->c_er12-ch15R_;_cj U m12L_=MAJ(ctx->AL12,ctx->AL11,AL10),m12R_=MAJ(ctx->AR12,ctx->AR11,AR10);U _yD=ctx->AL13-(S0(ctx->AL12)+m12L_);U _yE=ctx->AR13-(S0(ctx->AR12)+m12R_);_b5 U m11L_=MAJ(ctx->AL11,AL10,AL9),m11R_=MAJ(ctx->AR11,AR10,AR9);U _yQ=ctx->AL12-(S0(ctx->AL11)+m11L_);U _yR=ctx->AR12-(S0(ctx->AR11)+m11R_);_b6 U s1_el14=S1(EL14),s1_er14=S1(ER14);U s1_el13=S1(EL13),s1_er13=S1(ER13);U _y=S1(EL12),_v=S1(ER12);U s0_al10=S0(AL10),s0_ar10=S0(AR10);U s0_al9=S0(AL9),s0_ar9=S0(AR9);U _K=S0(AL8),_J=S0(AR8);U ch14L=CH(EL14,EL13,EL12),ch14R=CH(ER14,ER13,ER12);U maj10L=MAJ(AL10,AL9,AL8),maj10R=MAJ(AR10,AR9,AR8);U _xv=ctx->AL11-s0_al10-maj10L,_xw=ctx->AR11-s0_ar10-maj10R;U T1_9_Lb=AL9-_K,T1_9_Rb=AR9-_J;U CE9_Lb=_yD-_y-_a0[13];U CE9_Rb=_yE-_v-_a0[13];ctx->el14_0=EL14;ctx->er14_0=ER14;ctx->el13_0=EL13;ctx->er13_0=ER13;ctx->el12_0=EL12;ctx->er12_0=ER12;ctx->al10_0=AL10;ctx->ar10_0=AR10;ctx->al9_0=AL9;ctx->ar9_0=AR9;ctx->al8_0=AL8;ctx->ar8_0=AR8;ctx->s0.s1_el14=s1_el14;ctx->s0.s1_er14=s1_er14;ctx->s0.s1_el13=s1_el13;ctx->s0.s1_er13=s1_er13;ctx->s0._y=_y;ctx->s0._v=_v;ctx->s0.s0_al10=s0_al10;ctx->s0.s0_ar10=s0_ar10;ctx->s0.s0_al9=s0_al9;ctx->s0.s0_ar9=s0_ar9;ctx->s0._K=_K;ctx->s0._J=_J;ctx->s0.al10_31=(b1)(AL10>>31);ctx->s0.ar10_31=(b1)(AR10>>31);_a7 U M26=0x03FFFFFFu;ctx->el16_h=(u8)(ctx->EL16>>26);ctx->er16_h=(u8)(ctx->ER16>>26);ctx->el15_h=(u8)(ctx->EL15>>26);ctx->er15_h=(u8)(ctx->ER15>>26);ctx->al12_h=(u8)(ctx->AL12>>26);ctx->ar12_h=(u8)(ctx->AR12>>26);ctx->al11_h=(u8)(ctx->AL11>>26);ctx->ar11_h=(u8)(ctx->AR11>>26);ctx->cel13_h=(u8)(((u8)(EL13>>26)+(u8)(ch16L_>>26))&63u);ctx->cer13_h=(u8)(((u8)(ER13>>26)+(u8)(ch16R_>>26))&63u);ctx->cel12_h=(u8)(((u8)(EL12>>26)+(u8)(ch15L_>>26))&63u);ctx->cer12_h=(u8)(((u8)(ER12>>26)+(u8)(ch15R_>>26))&63u);ctx->ct14L_hb=(u8)(((u8)(EL14>>26)-(u8)(AL10>>26))&63u);ctx->ct14R_hb=(u8)(((u8)(ER14>>26)-(u8)(AR10>>26))&63u);ctx->ct13L_h=(u8)(((u8)(_yD>>26)+(u8)(m12L_>>26))&63u);ctx->ct13R_h=(u8)(((u8)(_yE>>26)+(u8)(m12R_>>26))&63u);ctx->b25_al9L=(u8)((((EL13&M26)-(_yD&M26))>>26)&1);ctx->b25_al9R=(u8)((((ER13&M26)-(_yE&M26))>>26)&1);ctx->ct12L_h=(u8)(((u8)(_yQ>>26)+(u8)(m11L_>>26))&63u);ctx->ct12R_h=(u8)(((u8)(_yR>>26)+(u8)(m11R_>>26))&63u);ctx->b25_al8L=(u8)((((EL12&M26)-(_yQ&M26))>>26)&1);ctx->b25_al8R=(u8)((((ER12&M26)-(_yR&M26))>>26)&1);ctx->base_el11=ctx->c_el11b-(ch14L&M26);ctx->base_er11=ctx->c_er11b-(ch14R&M26);ctx->base_t11L=ctx->AL11-(maj10L&M26);ctx->base_t11R=ctx->AR11-(maj10R&M26);ctx->base_ce10L=ctx->_G-_a0[14];ctx->base_ce10R=ctx->_E-KW14R;ctx->base_ct10L=AL10&M26;ctx->base_ct10R=AR10&M26;ctx->base_t9L=AL9&M26;ctx->base_t9R=AR9&M26;ctx->base_ce9L=(_yD&M26)-_a0[13];ctx->base_ce9R=(_yE&M26)-_a0[13];ctx->base_rhs=(RING_DW5+RING_DW13)-(ctx->base_ce9R-ctx->base_ce9L)+(ctx->base_t9R-ctx->base_t9L);_c*o=&ctx->o0;o->_i=ctx->c_el11b-s1_el14-ch14L;o->_h=ctx->c_er11b-s1_er14-ch14R;o->_xv=_xv;o->_xw=_xw;o->_O=ctx->base_ce10L-s1_el13;o->_I=ctx->base_ce10R-s1_er13;o->_e=EL13&EL12;o->_b=~EL13;o->_d=ER13&ER12;o->_a=~ER13;o->_N=AL10-s0_al9;o->_M=AR10-s0_ar9;o->_k=AL9&AL8;o->_g=AL9^AL8;o->_j=AR9&AR8;o->_f=AR9^AR8;o->AR8=AR8;o->AL8=AL8;o->ER12=ER12;o->EL12=EL12;_b9 u4_fill_hoisted(o,&ctx->h0);}AI U _yl(u8 d){U x=(U)(d&63u);Y(x<<24)|(x<<13)|(x<<4);}AI U _ym(u8 d){U x=(U)(d&63u);b1 b20=(b1)(x&1)^_B(x,5);Y((x&0x3Eu)<<20)|((U)b20<<20)|((x&0x1Fu)<<15)|(x<<1);}LN _a4 u4_eval_hi6(_2n*ctx,U uw,_c*o,_yw*h,u4_s_t*sout){_bS U er14=ctx->er14_0|u4_bits;U el14=er14^_0y;u8 er14_h=(u8)(er14>>26),el14_h=(u8)(el14>>26);u8 el13_h=(u8)((ctx->cel13_h-(u8)(el14_h^(ctx->el16_h&(ctx->el15_h^el14_h))))&63u);u8 er13_h=(u8)((ctx->cer13_h-(u8)(er14_h^(ctx->er16_h&(ctx->er15_h^er14_h))))&63u);u8 el12_h=(u8)((ctx->cel12_h-(u8)(el13_h^(ctx->el15_h&(el14_h^el13_h))))&63u);u8 er12_h=(u8)((ctx->cer12_h-(u8)(er13_h^(ctx->er15_h&(er14_h^er13_h))))&63u);u8 al10_h=(u8)((el14_h-ctx->ct14L_hb)&63u);u8 ar10_h=(u8)((er14_h-ctx->ct14R_hb)&63u);u8 m12L_h=(u8)((ctx->al12_h&ctx->al11_h)^((ctx->al12_h^ctx->al11_h)&al10_h));u8 m12R_h=(u8)((ctx->ar12_h&ctx->ar11_h)^((ctx->ar12_h^ctx->ar11_h)&ar10_h));u8 t13L_h=(u8)((ctx->ct13L_h-m12L_h)&63u);u8 t13R_h=(u8)((ctx->ct13R_h-m12R_h)&63u);u8 al9_h=(u8)((el13_h-t13L_h-ctx->b25_al9L)&63u);u8 ar9_h=(u8)((er13_h-t13R_h-ctx->b25_al9R)&63u);u8 m11L_h=(u8)((ctx->al11_h&al10_h)^((ctx->al11_h^al10_h)&al9_h));u8 m11R_h=(u8)((ctx->ar11_h&ar10_h)^((ctx->ar11_h^ar10_h)&ar9_h));u8 t12L_h=(u8)((ctx->ct12L_h-m11L_h)&63u);u8 t12R_h=(u8)((ctx->ct12R_h-m11R_h)&63u);u8 al8_h=(u8)((el12_h-t12L_h-ctx->b25_al8L)&63u);u8 ar8_h=(u8)((er12_h-t12R_h-ctx->b25_al8R)&63u);u8 d_el14=(u8)(el14_h^(u8)(ctx->el14_0>>26));u8 d_er14=(u8)(er14_h^(u8)(ctx->er14_0>>26));u8 d_el13=(u8)(el13_h^(u8)(ctx->el13_0>>26));u8 d_er13=(u8)(er13_h^(u8)(ctx->er13_0>>26));u8 d_el12=(u8)(el12_h^(u8)(ctx->el12_0>>26));u8 d_er12=(u8)(er12_h^(u8)(ctx->er12_0>>26));u8 d_al10=(u8)(al10_h^(u8)(ctx->al10_0>>26));u8 d_ar10=(u8)(ar10_h^(u8)(ctx->ar10_0>>26));u8 d_al9=(u8)(al9_h^(u8)(ctx->al9_0>>26));u8 d_ar9=(u8)(ar9_h^(u8)(ctx->ar9_0>>26));u8 d_al8=(u8)(al8_h^(u8)(ctx->al8_0>>26));u8 d_ar8=(u8)(ar8_h^(u8)(ctx->ar8_0>>26));U s1_el14=ctx->s0.s1_el14^_ym(d_el14);U s1_er14=ctx->s0.s1_er14^_ym(d_er14);U s1_el13=ctx->s0.s1_el13^_ym(d_el13);U s1_er13=ctx->s0.s1_er13^_ym(d_er13);U _y=ctx->s0._y^_ym(d_el12);U _v=ctx->s0._v^_ym(d_er12);U s0_al10=ctx->s0.s0_al10^_yl(d_al10);U s0_ar10=ctx->s0.s0_ar10^_yl(d_ar10);U s0_al9=ctx->s0.s0_al9^_yl(d_al9);U s0_ar9=ctx->s0.s0_ar9^_yl(d_ar9);U _K=ctx->s0._K^_yl(d_al8);U _J=ctx->s0._J^_yl(d_ar8);sout->s1_el14=s1_el14;sout->s1_er14=s1_er14;sout->s1_el13=s1_el13;sout->s1_er13=s1_er13;sout->_y=_y;sout->_v=_v;sout->s0_al10=s0_al10;sout->s0_ar10=s0_ar10;sout->s0_al9=s0_al9;sout->s0_ar9=s0_ar9;sout->_K=_K;sout->_J=_J;sout->al10_31=_B(al10_h,5);sout->ar10_31=_B(ar10_h,5);u8 ch14L_h=(u8)(el12_h^(el14_h&(el13_h^el12_h)));u8 ch14R_h=(u8)(er12_h^(er14_h&(er13_h^er12_h)));u8 mj10L_h=(u8)((al10_h&al9_h)^((al10_h^al9_h)&al8_h));u8 mj10R_h=(u8)((ar10_h&ar9_h)^((ar10_h^ar9_h)&ar8_h));U AL10=ctx->base_ct10L|((U)al10_h<<26);U AR10=ctx->base_ct10R|((U)ar10_h<<26);u8 d_rhs_hi=(u8)((u8)(ar9_h-al9_h-t13R_h+t13L_h)&63u);U r_tmp=ctx->base_rhs+(_v-_y)-(_J-_K);U e11l_t=ctx->base_el11-s1_el14,e11r_t=ctx->base_er11-s1_er14;U t11l_t=ctx->base_t11L-s0_al10,t11r_t=ctx->base_t11R-s0_ar10;o->_i=(e11l_t&0x03FFFFFFu)|((U)((u8)((e11l_t>>26)-ch14L_h)&63u)<<26);o->_h=(e11r_t&0x03FFFFFFu)|((U)((u8)((e11r_t>>26)-ch14R_h)&63u)<<26);o->_xv=(t11l_t&0x03FFFFFFu)|((U)((u8)((t11l_t>>26)-mj10L_h)&63u)<<26);o->_xw=(t11r_t&0x03FFFFFFu)|((U)((u8)((t11r_t>>26)-mj10R_h)&63u)<<26);o->_O=ctx->base_ce10L-s1_el13;o->_I=ctx->base_ce10R-s1_er13;o->_N=AL10-s0_al9;o->_M=AR10-s0_ar9;o->rhs14=(r_tmp&0x03FFFFFFu)|((U)((u8)((r_tmp>>26)+d_rhs_hi)&63u)<<26);h->_e=(u8)(el13_h&el12_h);h->_b=(u8)((u8)(~el13_h)&63u);h->_d=(u8)(er13_h&er12_h);h->_a=(u8)((u8)(~er13_h)&63u);h->_k=(u8)(al9_h&al8_h);h->_g=(u8)(al9_h^al8_h);h->_j=(u8)(ar9_h&ar8_h);h->_f=(u8)(ar9_h^ar8_h);h->AR8=ar8_h;h->AL8=al8_h;h->ER12=er12_h;h->EL12=el12_h;h->dba1=(u8)(h->_a^h->_f);h->dba2=(u8)(h->_b^h->_g);h->_m=(u8)(ar8_h^al8_h^er12_h^el12_h);h->_l=(u8)((h->_m^h->dba1^h->dba2^(ar8_h&h->dba1)^(al8_h&h->dba2)^((u8)(~er12_h)&h->_a)^((u8)(~el12_h)&h->_b))&63u);}LN _a4 _1U(_a7 _2n*ctx,U uw,_c*o,U*out_AL9,U*out_AR9,U*out_T13L,U*out_T13R,U*out_T12L,U*out_T12R){_a7 U KW14R=_a0[14]+RING_DW14;_bS U ER14=ctx->u4_clr|CG_VAL_U4|u4_bits;U EL14=ER14^_0y;U EL13=ctx->c_el13-CH(ctx->EL16,ctx->EL15,EL14);U ER13=ctx->c_er13-CH(ctx->ER16,ctx->ER15,ER14);U EL12=ctx->c_el12-CH(ctx->EL15,EL14,EL13);U ER12=ctx->c_er12-CH(ctx->ER15,ER14,ER13);_cj U _yD=ctx->AL13-(S0(ctx->AL12)+MAJ(ctx->AL12,ctx->AL11,AL10));U _yE=ctx->AR13-(S0(ctx->AR12)+MAJ(ctx->AR12,ctx->AR11,AR10));_b5 U _yQ=ctx->AL12-(S0(ctx->AL11)+MAJ(ctx->AL11,AL10,AL9));U _yR=ctx->AR12-(S0(ctx->AR11)+MAJ(ctx->AR11,AR10,AR9));_b6 U _xv=ctx->AL11-(S0(AL10)+MAJ(AL10,AL9,AL8));U _xw=ctx->AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));U T1_9_Lb=AL9-S0(AL8),T1_9_Rb=AR9-S0(AR8);U CE9_Lb=_yD-S1(EL12)-_a0[13];U CE9_Rb=_yE-S1(ER12)-_a0[13];o->_i=ctx->c_el11b-S1(EL14)-CH(EL14,EL13,EL12);o->_h=ctx->c_er11b-S1(ER14)-CH(ER14,ER13,ER12);o->_xv=_xv;o->_xw=_xw;o->_O=ctx->_G-S1(EL13)-_a0[14];o->_I=ctx->_E-S1(ER13)-KW14R;o->_e=EL13&EL12;o->_b=~EL13;o->_d=ER13&ER12;o->_a=~ER13;o->_N=AL10-S0(AL9);o->_M=AR10-S0(AR9);o->_k=AL9&AL8;o->_g=AL9^AL8;o->_j=AR9&AR8;o->_f=AR9^AR8;o->AR8=AR8;o->AL8=AL8;o->ER12=ER12;o->EL12=EL12;_b9*out_AL9=AL9;*out_AR9=AR9;*out_T13L=_yD;*out_T13R=_yE;*out_T12L=_yQ;*out_T12R=_yR;}AI _a4 w15_b1_load(_a7 _c*o,_a7 _yw*h){_LB26(a,o->_i)_LB26(b,o->_h)_LB26(c,o->_xv)_LB26(d,o->_xw)_LB26(e,o->_O)_LB26(f,o->_I)_LB26(g,o->_N)_LB26(h,o->_M)_LB26(i,o->rhs14)_LB20(j,o->_e)_LB6(j,h->_e)_LB20(k,o->_b)_LB6(k,h->_b)_LB20(l,o->_d)_LB6(l,h->_d)_LB20(m,o->_a)_LB6(m,h->_a)_LB20(n,o->_k)_LB6(n,h->_k)_LB20(o,o->_g)_LB6(o,h->_g)_LB20(p,o->_j)_LB6(p,h->_j)_LB20(q,o->_f)_LB6(q,h->_f)_LB20(r,o->AR8)_LB6(r,h->AR8)_LB20(s,o->AL8)_LB6(s,h->AL8)_LB20(t,o->ER12)_LB6(t,h->ER12)_LB20(u,o->EL12)_LB6(u,h->EL12)_LB20(v,o->dba1)_LB6(v,h->dba1)_LB20(w,o->dba2)_LB6(w,h->dba2)_LB20(x,o->_m)_LB6(x,h->_m)_LB20(y,o->_l)_LB6(y,h->_l){U _r0=o->rhs14;g_r14_0=_r0;g_ce0r_full_0=o->_I;}}AI _a4 sub_s1_u31(U w,b1 d_x,U s_old,b1 flip31,_Y26D){b1 x6=_B(w,6),sp=_B(s_old,6);b1 act=d_x&(b1)!(sp^x6);*y6=x6^d_x;b1 x7=_B(w,7);*y7=x7^act;act=act&(b1)!(x7^sp);b1 x8=_B(w,8);*y8=x8^act;act=act&(b1)!(x8^sp);b1 x9=_B(w,9);*y9=x9^act;act=act&(b1)!(x9^sp);b1 x10=_B(w,10);*y10=x10^act;act=act&(b1)!(x10^sp);b1 x11=_B(w,11);*y11=x11^act;act=act&(b1)!(x11^sp);b1 x12=_B(w,12);*y12=x12^act;act=act&(b1)!(x12^sp);b1 x13=_B(w,13);*y13=x13^act;act=act&(b1)!(x13^sp);b1 x14=_B(w,14);*y14=x14^act;act=act&(b1)!(x14^sp);b1 x15=_B(w,15);*y15=x15^act;act=act&(b1)!(x15^sp);b1 x16=_B(w,16);*y16=x16^act;act=act&(b1)!(x16^sp);b1 x17=_B(w,17);*y17=x17^act;act=act&(b1)!(x17^sp);b1 x18=_B(w,18);*y18=x18^act;act=act&(b1)!(x18^sp);b1 x19=_B(w,19);*y19=x19^act;act=act&(b1)!(x19^sp);b1 cp20=act&sp,cn20=act&(b1)!sp;b1 sp20=_B(s_old,20),x20=_B(w,20);b1 cip20=d_x&sp20,cin20=d_x&(b1)!sp20;b1 p1_20=(cp20^cip20)&(b1)!(cn20|cin20);b1 n1_20=(cn20^cin20)&(b1)!(cp20|cip20);*y20=x20^p1_20^n1_20;b1 ncp20=(cp20&cip20)|(p1_20&x20);b1 ncn20=(cn20&cin20)|(n1_20&(b1)!x20);act=ncp20|ncn20;sp=ncp20;b1 x21=_B(w,21);*y21=x21^act;act=act&(b1)!(x21^sp);b1 x22=_B(w,22);*y22=x22^act;act=act&(b1)!(x22^sp);b1 x23=_B(w,23);*y23=x23^act;act=act&(b1)!(x23^sp);b1 x24=_B(w,24);*y24=x24^act;act=act&(b1)!(x24^sp);b1 cp25=act&sp,cn25=act&(b1)!sp;b1 sp25=_B(s_old,25),x25=_B(w,25);b1 cip25=d_x&sp25,cin25=d_x&(b1)!sp25;b1 p1_25=(cp25^cip25)&(b1)!(cn25|cin25);b1 n1_25=(cn25^cin25)&(b1)!(cp25|cip25);*y25=x25^p1_25^n1_25;b1 ncp25=(cp25&cip25)|(p1_25&x25);b1 ncn25=(cn25&cin25)|(n1_25&(b1)!x25);act=ncp25|ncn25;sp=ncp25;b1 x26=_B(w,26);*y26=x26^act;act=act&(b1)!(x26^sp);b1 x27=_B(w,27);*y27=x27^act;act=act&(b1)!(x27^sp);b1 x28=_B(w,28);*y28=x28^act;act=act&(b1)!(x28^sp);b1 x29=_B(w,29);*y29=x29^act;act=act&(b1)!(x29^sp);b1 x30=_B(w,30);*y30=x30^act;act=act&(b1)!(x30^sp);*y31=_B(w,31)^act^flip31;}AI _a4 sub_s0_u31(U w,b1 d_x,U s_old,b1 flip31,_Y26D){*y6=_B(w,6);*y7=_B(w,7);*y8=_B(w,8);b1 x9=_B(w,9),sp=_B(s_old,9);b1 act=d_x&(b1)!(sp^x9);*y9=x9^d_x;b1 x10=_B(w,10);*y10=x10^act;act=act&(b1)!(x10^sp);b1 x11=_B(w,11);*y11=x11^act;act=act&(b1)!(x11^sp);b1 x12=_B(w,12);*y12=x12^act;act=act&(b1)!(x12^sp);b1 x13=_B(w,13);*y13=x13^act;act=act&(b1)!(x13^sp);b1 x14=_B(w,14);*y14=x14^act;act=act&(b1)!(x14^sp);b1 x15=_B(w,15);*y15=x15^act;act=act&(b1)!(x15^sp);b1 x16=_B(w,16);*y16=x16^act;act=act&(b1)!(x16^sp);b1 x17=_B(w,17);*y17=x17^act;act=act&(b1)!(x17^sp);b1 cp18=act&sp,cn18=act&(b1)!sp;b1 sp18=_B(s_old,18),x18=_B(w,18);b1 cip18=d_x&sp18,cin18=d_x&(b1)!sp18;b1 p1_18=(cp18^cip18)&(b1)!(cn18|cin18);b1 n1_18=(cn18^cin18)&(b1)!(cp18|cip18);*y18=x18^p1_18^n1_18;b1 ncp18=(cp18&cip18)|(p1_18&x18);b1 ncn18=(cn18&cin18)|(n1_18&(b1)!x18);act=ncp18|ncn18;sp=ncp18;b1 x19=_B(w,19);*y19=x19^act;act=act&(b1)!(x19^sp);b1 x20=_B(w,20);*y20=x20^act;act=act&(b1)!(x20^sp);b1 x21=_B(w,21);*y21=x21^act;act=act&(b1)!(x21^sp);b1 x22=_B(w,22);*y22=x22^act;act=act&(b1)!(x22^sp);b1 x23=_B(w,23);*y23=x23^act;act=act&(b1)!(x23^sp);b1 x24=_B(w,24);*y24=x24^act;act=act&(b1)!(x24^sp);b1 x25=_B(w,25);*y25=x25^act;act=act&(b1)!(x25^sp);b1 x26=_B(w,26);*y26=x26^act;act=act&(b1)!(x26^sp);b1 x27=_B(w,27);*y27=x27^act;act=act&(b1)!(x27^sp);b1 x28=_B(w,28);*y28=x28^act;act=act&(b1)!(x28^sp);b1 cp29=act&sp,cn29=act&(b1)!sp;b1 sp29=_B(s_old,29),x29=_B(w,29);b1 cip29=d_x&sp29,cin29=d_x&(b1)!sp29;b1 p1_29=(cp29^cip29)&(b1)!(cn29|cin29);b1 n1_29=(cn29^cin29)&(b1)!(cp29|cip29);*y29=x29^p1_29^n1_29;b1 ncp29=(cp29&cip29)|(p1_29&x29);b1 ncn29=(cn29&cin29)|(n1_29&(b1)!x29);act=ncp29|ncn29;sp=ncp29;b1 x30=_B(w,30);*y30=x30^act;act=act&(b1)!(x30^sp);*y31=_B(w,31)^act^flip31;}
#define _RS(C,X,CP,CN,O) {b1 _x=X,_cp=(CP),_cn=(CN);b1 _p=(C##p^_cp)&(b1)!(C##n|_cn);b1 _n=(C##n^_cn)&(b1)!(C##p|_cp);O=_x^_p^_n;b1 _np=(C##p&_cp)|(_p&_x);b1 _nn=(C##n&_cn)|(_n&(b1)!_x);C##p=_np;C##n=_nn;}
#define _RC(C,X,O) {b1 _x=X;O=_x^(C##p|C##n);C##p=C##p&_x;C##n=C##n&(b1)!_x;}
LN _a4 u4_eval_u31(_a7 _2n*ctx,_a7 _c*op,_a7 _yw*hp,_a7 u4_s_t*sp){b1 el14_p=(b1)((ctx->el14_0>>31)&1);b1 el16=(b1)((ctx->el16_h>>5)&1),er16=(b1)((ctx->er16_h>>5)&1);b1 el15=(b1)((ctx->el15_h>>5)&1),er15=(b1)((ctx->er15_h>>5)&1);b1 al12=(b1)((ctx->al12_h>>5)&1),ar12=(b1)((ctx->ar12_h>>5)&1);b1 al11=(b1)((ctx->al11_h>>5)&1),ar11=(b1)((ctx->ar11_h>>5)&1);b1 d_el13=(b1)!el16,d_er13=(b1)!er16;b1 d_el12=el15^(((b1)!el15)&d_el13);b1 d_er12=er15^(((b1)!er15)&d_er13);b1 d_t13L=al12^al11,d_t13R=ar12^ar11;b1 d_al9=d_el13^d_t13L,d_ar9=d_er13^d_t13R;b1 er12_p=(b1)((hp->ER12>>5)&1),el12_p=(b1)((hp->EL12>>5)&1);b1 el13_p=(b1)!((hp->_b>>5)&1),er13_p=(b1)!((hp->_a>>5)&1);b1 al8_p=(b1)((hp->AL8>>5)&1),ar8_p=(b1)((hp->AR8>>5)&1);b1 al9_p=((b1)((hp->_g>>5)&1))^al8_p;b1 ar9_p=((b1)((hp->_f>>5)&1))^ar8_p;b1 al10_p=sp->al10_31,ar10_p=sp->ar10_31;b1 m11L_p=(al11&al10_p)^((al11^al10_p)&al9_p);b1 m11R_p=(ar11&ar10_p)^((ar11^ar10_p)&ar9_p);b1 al10_n=(b1)!al10_p,ar10_n=(b1)!ar10_p;b1 al9_n=al9_p^d_al9,ar9_n=ar9_p^d_ar9;b1 m11L_n=(al11&al10_n)^((al11^al10_n)&al9_n);b1 m11R_n=(ar11&ar10_n)^((ar11^ar10_n)&ar9_n);b1 d_t12L=m11L_p^m11L_n,d_t12R=m11R_p^m11R_n;b1 d_al8=d_el12^d_t12L,d_ar8=d_er12^d_t12R;b1 el13_n=el13_p^d_el13,er13_n=er13_p^d_er13;b1 el12_n=el12_p^d_el12,er12_n=er12_p^d_er12;b1 al8_n=al8_p^d_al8,ar8_n=ar8_p^d_ar8;b1 ch14L_p=el12_p^(el14_p&(el13_p^el12_p));b1 ch14L_n=el12_n^(((b1)!el14_p)&(el13_n^el12_n));b1 ch14R_p=er12_p;b1 ch14R_n=er13_n;b1 mj10L_p=(al10_p&al9_p)^((al10_p^al9_p)&al8_p);b1 mj10L_n=(al10_n&al9_n)^((al10_n^al9_n)&al8_n);b1 mj10R_p=(ar10_p&ar9_p)^((ar10_p^ar9_p)&ar8_p);b1 mj10R_n=(ar10_n&ar9_n)^((ar10_n^ar9_n)&ar8_n);sub_s1_u31(op->_i,1,sp->s1_el14,ch14L_p^ch14L_n,_P26(a));sub_s1_u31(op->_h,1,sp->s1_er14,ch14R_p^ch14R_n,_P26(b));sub_s0_u31(op->_xv,1,sp->s0_al10,mj10L_p^mj10L_n,_P26(c));sub_s0_u31(op->_xw,1,sp->s0_ar10,mj10R_p^mj10R_n,_P26(d));sub_s1_u31(op->_O,d_el13,sp->s1_el13,0,_P26(e));sub_s1_u31(op->_I,d_er13,sp->s1_er13,0,_P26(f));sub_s0_u31(op->_N,d_al9,sp->s0_al9,1,_P26(g));sub_s0_u31(op->_M,d_ar9,sp->s0_ar9,1,_P26(h));{b1 r_flip31=d_ar9^d_al9^d_t13R^d_t13L;b1 tr_6,tr_7,tr_8,tr_9,tr_10,tr_11,tr_12,tr_13,tr_14,tr_15,tr_16,tr_17,tr_18,tr_19,tr_20,tr_21,tr_22,tr_23,tr_24,tr_25,tr_26,tr_27,tr_28,tr_29,tr_30,tr_31;b1 c1p=0,c1n=0;_RS(c1,((b1)((op->rhs14>>6)&1)),d_er12&(b1)!((b1)((sp->_v>>6)&1)),d_er12&((b1)((sp->_v>>6)&1)),tr_6)_RC(c1,((b1)((op->rhs14>>7)&1)),tr_7)_RC(c1,((b1)((op->rhs14>>8)&1)),tr_8)_RS(c1,((b1)((op->rhs14>>9)&1)),d_al8&(b1)!((b1)((sp->_K>>9)&1)),d_al8&((b1)((sp->_K>>9)&1)),tr_9)_RC(c1,((b1)((op->rhs14>>10)&1)),tr_10)_RC(c1,((b1)((op->rhs14>>11)&1)),tr_11)_RC(c1,((b1)((op->rhs14>>12)&1)),tr_12)_RC(c1,((b1)((op->rhs14>>13)&1)),tr_13)_RC(c1,((b1)((op->rhs14>>14)&1)),tr_14)_RC(c1,((b1)((op->rhs14>>15)&1)),tr_15)_RC(c1,((b1)((op->rhs14>>16)&1)),tr_16)_RC(c1,((b1)((op->rhs14>>17)&1)),tr_17)_RS(c1,((b1)((op->rhs14>>18)&1)),d_al8&(b1)!((b1)((sp->_K>>18)&1)),d_al8&((b1)((sp->_K>>18)&1)),tr_18)_RC(c1,((b1)((op->rhs14>>19)&1)),tr_19)_RS(c1,((b1)((op->rhs14>>20)&1)),d_er12&(b1)!((b1)((sp->_v>>20)&1)),d_er12&((b1)((sp->_v>>20)&1)),tr_20)_RC(c1,((b1)((op->rhs14>>21)&1)),tr_21)_RC(c1,((b1)((op->rhs14>>22)&1)),tr_22)_RC(c1,((b1)((op->rhs14>>23)&1)),tr_23)_RC(c1,((b1)((op->rhs14>>24)&1)),tr_24)_RS(c1,((b1)((op->rhs14>>25)&1)),d_er12&(b1)!((b1)((sp->_v>>25)&1)),d_er12&((b1)((sp->_v>>25)&1)),tr_25)_RC(c1,((b1)((op->rhs14>>26)&1)),tr_26)_RC(c1,((b1)((op->rhs14>>27)&1)),tr_27)_RC(c1,((b1)((op->rhs14>>28)&1)),tr_28)_RS(c1,((b1)((op->rhs14>>29)&1)),d_al8&(b1)!((b1)((sp->_K>>29)&1)),d_al8&((b1)((sp->_K>>29)&1)),tr_29)_RC(c1,((b1)((op->rhs14>>30)&1)),tr_30)tr_31=((b1)((op->rhs14>>31)&1))^c1p^c1n;b1 c2p=0,c2n=0;_RS(c2,tr_6,d_el12&((b1)((sp->_y>>6)&1)),d_el12&(b1)!((b1)((sp->_y>>6)&1)),_Z0.i6)_RC(c2,tr_7,_Z0.i7)_RC(c2,tr_8,_Z0.i8)_RS(c2,tr_9,d_ar8&((b1)((sp->_J>>9)&1)),d_ar8&(b1)!((b1)((sp->_J>>9)&1)),_Z0.i9)_RC(c2,tr_10,_Z0.i10)_RC(c2,tr_11,_Z0.i11)_RC(c2,tr_12,_Z0.i12)_RC(c2,tr_13,_Z0.i13)_RC(c2,tr_14,_Z0.i14)_RC(c2,tr_15,_Z0.i15)_RC(c2,tr_16,_Z0.i16)_RC(c2,tr_17,_Z0.i17)_RS(c2,tr_18,d_ar8&((b1)((sp->_J>>18)&1)),d_ar8&(b1)!((b1)((sp->_J>>18)&1)),_Z0.i18)_RC(c2,tr_19,_Z0.i19)_RS(c2,tr_20,d_el12&((b1)((sp->_y>>20)&1)),d_el12&(b1)!((b1)((sp->_y>>20)&1)),_Z0.i20)_RC(c2,tr_21,_Z0.i21)_RC(c2,tr_22,_Z0.i22)_RC(c2,tr_23,_Z0.i23)_RC(c2,tr_24,_Z0.i24)_RS(c2,tr_25,d_el12&((b1)((sp->_y>>25)&1)),d_el12&(b1)!((b1)((sp->_y>>25)&1)),_Z0.i25)_RC(c2,tr_26,_Z0.i26)_RC(c2,tr_27,_Z0.i27)_RC(c2,tr_28,_Z0.i28)_RS(c2,tr_29,d_ar8&((b1)((sp->_J>>29)&1)),d_ar8&(b1)!((b1)((sp->_J>>29)&1)),_Z0.i29)_RC(c2,tr_30,_Z0.i30)_Z0.i31=tr_31^c2p^c2n^r_flip31;}_LB20(j,op->_e)_L5(j,hp->_e);_LB20(k,op->_b)_L5(k,hp->_b);_LB20(l,op->_d)_L5(l,hp->_d);_LB20(m,op->_a)_L5(m,hp->_a);_LB20(n,op->_k)_L5(n,hp->_k);_LB20(o,op->_g)_L5(o,hp->_g);_LB20(p,op->_j)_L5(p,hp->_j);_LB20(q,op->_f)_L5(q,hp->_f);_LB20(r,op->AR8)_Z0.r26=(b1)((hp->AR8>>0)&1);_Z0.r27=(b1)((hp->AR8>>1)&1);_Z0.r28=(b1)((hp->AR8>>2)&1);_Z0.r29=(b1)((hp->AR8>>3)&1);_Z0.r30=(b1)((hp->AR8>>4)&1);_LB20(s,op->AL8)_Z0.s26=(b1)((hp->AL8>>0)&1);_Z0.s27=(b1)((hp->AL8>>1)&1);_Z0.s28=(b1)((hp->AL8>>2)&1);_Z0.s29=(b1)((hp->AL8>>3)&1);_Z0.s30=(b1)((hp->AL8>>4)&1);_LB20(t,op->ER12)_Z0.t26=(b1)((hp->ER12>>0)&1);_Z0.t27=(b1)((hp->ER12>>1)&1);_Z0.t28=(b1)((hp->ER12>>2)&1);_Z0.t29=(b1)((hp->ER12>>3)&1);_Z0.t30=(b1)((hp->ER12>>4)&1);_LB20(u,op->EL12)_Z0.u26=(b1)((hp->EL12>>0)&1);_Z0.u27=(b1)((hp->EL12>>1)&1);_Z0.u28=(b1)((hp->EL12>>2)&1);_Z0.u29=(b1)((hp->EL12>>3)&1);_Z0.u30=(b1)((hp->EL12>>4)&1);_LB20(v,op->dba1)_Z0.v26=(b1)((hp->dba1>>0)&1);_Z0.v27=(b1)((hp->dba1>>1)&1);_Z0.v28=(b1)((hp->dba1>>2)&1);_Z0.v29=(b1)((hp->dba1>>3)&1);_Z0.v30=(b1)((hp->dba1>>4)&1);_LB20(w,op->dba2)_Z0.w26=(b1)((hp->dba2>>0)&1);_Z0.w27=(b1)((hp->dba2>>1)&1);_Z0.w28=(b1)((hp->dba2>>2)&1);_Z0.w29=(b1)((hp->dba2>>3)&1);_Z0.w30=(b1)((hp->dba2>>4)&1);_LB20(x,op->_m)_L5(x,hp->_m);_LB20(y,op->_l)_L5(y,hp->_l);_Z0.j31=el13_n&el12_n;_Z0.k31=(b1)!el13_n;_Z0.l31=er13_n&er12_n;_Z0.m31=(b1)!er13_n;_Z0.n31=al9_n&al8_n;_Z0.o31=al9_n^al8_n;_Z0.p31=ar9_n&ar8_n;_Z0.q31=ar9_n^ar8_n;_Z0.r31=ar8_n;_Z0.s31=al8_n;_Z0.t31=er12_n;_Z0.u31=el12_n;b1 v31=_Z0.m31^_Z0.q31;b1 w31=_Z0.k31^_Z0.o31;b1 x31=ar8_n^al8_n^er12_n^el12_n;_Z0.v31=v31;_Z0.w31=w31;_Z0.x31=x31;_Z0.y31=x31^v31^w31^(ar8_n&v31)^(al8_n&w31)^(((b1)!er12_n)&_Z0.m31)^(((b1)!el12_n)&_Z0.k31);g_u31_hbits=(u16)((U)_Z0.j31|((U)_Z0.k31<<1)|((U)_Z0.l31<<2)|((U)_Z0.m31<<3)|((U)_Z0.n31<<4)|((U)_Z0.o31<<5)|((U)_Z0.p31<<6)|((U)_Z0.q31<<7)|((U)ar8_n<<8)|((U)al8_n<<9)|((U)er12_n<<10)|((U)el12_n<<11)|((U)d_el12<<12)|((U)d_er12<<13)|((U)d_al8<<14)|((U)d_ar8<<15));{U _r0=(op->rhs14&0x3Fu)|_PK26(i);g_r14_0=_r0;g_ce0r_full_0=(op->_I&0x3Fu)|_PK26(f);}}_a1 _2n _Y3;LN _a4 _1C(_a4){_a7 U M26=0x03FFFFFFu;_a7 _c*ol=&_Y4[4];_a7 _yw*hl=&_Y5[4];_a7 _c*o0=&_Y3.o0;if(!_0O){_Z1._i=ol->_i;_Z1._h=ol->_h;_Z1._xv=ol->_xv;_Z1._xw=ol->_xw;_Z1._O=ol->_O;_Z1._I=ol->_I;_Z1._N=ol->_N;_Z1._M=ol->_M;_Z1._e=(o0->_e&M26)|((U)hl->_e<<26);_Z1._b=(o0->_b&M26)|((U)hl->_b<<26);_Z1._d=(o0->_d&M26)|((U)hl->_d<<26);_Z1._a=(o0->_a&M26)|((U)hl->_a<<26);_Z1._k=(o0->_k&M26)|((U)hl->_k<<26);_Z1._g=(o0->_g&M26)|((U)hl->_g<<26);_Z1._j=(o0->_j&M26)|((U)hl->_j<<26);_Z1._f=(o0->_f&M26)|((U)hl->_f<<26);_Z1.AR8=(o0->AR8&M26)|((U)hl->AR8<<26);_Z1.AL8=(o0->AL8&M26)|((U)hl->AL8<<26);_Z1.ER12=(o0->ER12&M26)|((U)hl->ER12<<26);_Z1.EL12=(o0->EL12&M26)|((U)hl->EL12<<26);}else{_a7 U M5=0x1Fu;U hb=(U)g_u31_hbits;_Z1._i=pack_w15_u31_ab0(ol->_i);_Z1._h=pack_w15_u31_ab1(ol->_h);_Z1._xv=pack_w15_u31_t11l(ol->_xv);_Z1._xw=pack_w15_u31_t11r(ol->_xw);_Z1._O=pack_w15_u31_ce0l(ol->_O);_Z1._I=pack_w15_u31_ce0r(ol->_I);_Z1._N=pack_w15_u31_ct0l(ol->_N);_Z1._M=pack_w15_u31_ct0r(ol->_M);_Z1._e=(o0->_e&M26)|(((U)hl->_e&M5)<<26)|(((hb>>0)&1)<<31);_Z1._b=(o0->_b&M26)|(((U)hl->_b&M5)<<26)|(((hb>>1)&1)<<31);_Z1._d=(o0->_d&M26)|(((U)hl->_d&M5)<<26)|(((hb>>2)&1)<<31);_Z1._a=(o0->_a&M26)|(((U)hl->_a&M5)<<26)|(((hb>>3)&1)<<31);_Z1._k=(o0->_k&M26)|(((U)hl->_k&M5)<<26)|(((hb>>4)&1)<<31);_Z1._g=(o0->_g&M26)|(((U)hl->_g&M5)<<26)|(((hb>>5)&1)<<31);_Z1._j=(o0->_j&M26)|(((U)hl->_j&M5)<<26)|(((hb>>6)&1)<<31);_Z1._f=(o0->_f&M26)|(((U)hl->_f&M5)<<26)|(((hb>>7)&1)<<31);_Z1.AR8=(o0->AR8&M26)|(((U)hl->AR8&M5)<<26)|(((hb>>8)&1)<<31);_Z1.AL8=(o0->AL8&M26)|(((U)hl->AL8&M5)<<26)|(((hb>>9)&1)<<31);_Z1.ER12=(o0->ER12&M26)|(((U)hl->ER12&M5)<<26)|(((hb>>10)&1)<<31);_Z1.EL12=(o0->EL12&M26)|(((U)hl->EL12&M5)<<26)|(((hb>>11)&1)<<31);}_Z1.dba1=0;_Z1.dba2=0;_Z1._m=0;_Z1._l=0;}
LN void p1_run_u4_tree(_2n*ctx,u32*blk_eq14){_Y4[0]=ctx->o0;_Y5[0]=ctx->h0;_Y6[0]=ctx->s0;g_cur_t4=ctx->t4;_L0=*blk_eq14;_K3=0u;for(u32 uw=0u;uw<16u&&!_Zh&&!_xi;uw++){if(uw==0u){_Y4[4]=ctx->o0;_Y5[4]=ctx->h0;_Y6[4]=ctx->s0;}else u4_eval_hi6(ctx,uw,&_Y4[4],&_Y5[4],&_Y6[4]);_Z2=_Y4[4];g_w15_h=_Y5[4];for(u32 u4=0u;u4<2u&&!_Zh&&!_xi;u4++){_M1=0u;_K3=0u;g_cur_uw=uw|(u4<<4u);_0O=(b1)u4;if(u4==0u)w15_b1_load(&_Y4[4],&_Y5[4]);else u4_eval_u31(ctx,&_Y4[4],&_Y5[4],&_Y6[4]);_yx=0;_yy=0;_C=0;_x4=0;_yN=0;_yX=0;_yz=0;_o=0;_2l(g_r14_0);p1_w15_flat();}}*blk_eq14=_L0;}
LN u32 phase1_run_window(void){const u32 A17=RING_CA+_x2,E17=RING_CE+_x2;const u32 KW17L=_y9[17]+_x2,KW17R=_y9[17]+(_x2+B31_DK);const u32 KW16L=_y9[16]+_y6,KW16R=_y9[16]+(_y6+_xI);_2j[0]=0u;_2j[1]=0u;_xX=0u;_Zh=0;_xZ=0u;_0A=P1_CAP_DFS_BLK;_Zv=0u;_ZB=0u;_Zw=0u;for(u32 _q=0u;_q<16u;_q++){_Zt[_q]=0u;_Zu[_q]=0u;}for(u32 blk=0u;blk<P1_WIN_BLOCKS&&!_Zh;blk++){u32 blk_eq14=0u;_K6=0u;r41_ring64x64_init_blk();for(u32 oi=0u;oi<P1_OI_PER_BLK&&!_Zh&&!_xi&&blk_eq14<P1_CAP_EQ14_BLK;oi++){u32 t4=0u;_2a();g_cur_kz0=g_kz0;g_cur_kz1=g_kz1;g_cur_kz2=g_kz2;g_cur_kz3=g_kz3;u32 u0,u1,u2,u3,u4_base,u5;_1D(g_kz0,g_kz1,g_kz2,g_kz3,&u0,&u1,&u2,&u3,&u4_base,&u5);u32 A16=(u0&~(CORE_XA|CG_MASK_U0))|(RING_APM|CG_VAL_U0);u32 d_base=u1&~(_0n|CG_MASK_U1);u32 AL15=d_base|CORE_A1_19|_0q,AR15=d_base|CORE_A2_19|_0q;u32 g_base=u2&~(_yr|CG_MASK_U2);u32 EL16=g_base|_0u|_0p,ER16=g_base|_0t|_0p;u32 h_base=u3&~(_0m|CG_MASK_U3);u32 EL15=h_base|CORE_E1_19|_0o,ER15=h_base|CORE_E2_19|_0o;u32 AL14=(u5&~CG_MASK_U5)|CG_VAL_U5,AR14=AL14^B31_DK;u32 a17s=A17-S0(A16);u32 _1=a17s-MAJ(A16,AL15,AL14),_0=a17s-MAJ(A16,AR15,AR14);u32 AL13=E17-_1,AR13=E17-_0;u32 _Z=A16-(S0(AL15)+MAJ(AL15,AL14,AL13));u32 _Y=A16-(S0(AR15)+MAJ(AR15,AR14,AR13));u32 AL12=EL16-_Z,AR12=ER16-_Y;u32 _X=AL15-(S0(AL14)+MAJ(AL14,AL13,AL12));u32 _4=AR15-(S0(AR14)+MAJ(AR14,AR13,AR12));u32 AL11=EL15-_X,AR11=ER15-_4;_2n*ctx_p=&_Y3;ctx_p->c_el13=_1-S1(EL16)-KW17L;ctx_p->c_er13=_0-S1(ER16)-KW17R;ctx_p->c_el12=_Z-S1(EL15)-KW16L;ctx_p->c_er12=_Y-S1(ER15)-KW16R;ctx_p->_G=AL14-(S0(AL13)+MAJ(AL13,AL12,AL11));ctx_p->_E=AR14-(S0(AR13)+MAJ(AR13,AR12,AR11));ctx_p->c_el11b=_X-_y9[15];ctx_p->c_er11b=_4-(_y9[15]+RING_DW15);ctx_p->EL16=EL16;ctx_p->ER16=ER16;ctx_p->EL15=EL15;ctx_p->ER15=ER15;ctx_p->AL13=AL13;ctx_p->AR13=AR13;ctx_p->AL12=AL12;ctx_p->AR12=AR12;ctx_p->AL11=AL11;ctx_p->AR11=AR11;ctx_p->AL14=AL14;ctx_p->AR14=AR14;ctx_p->u4_clr=u4_base&~(CG_MASK_U4|0xbc000000u);ctx_p->t4=t4;u4_eval_full_0(ctx_p);p1_run_u4_tree(ctx_p,&blk_eq14);}}return _xZ;}LN void _xW(_yk*st,u32 w14,u32 w13,u8 d12_id){if(_xZ||st->n_f13>=P1_CAP_F13)return;u16 _full_id=(u16)(((u32)d12_id<<8u)|(u32)st->d13_id);f13_surv_t sv;sv.AL9=st->AL9;sv.AR9=st->AR9;sv.AL8=st->AL8;sv.AR8=st->AR8;sv.AL7=st->AL7;sv.AR7=st->AR7;sv.EL12=st->EL12;sv.ER12=st->ER12;sv.EL11=st->EL11;sv.ER11=st->ER11;sv._yD=st->_yD;sv._yE=st->_yE;sv._yQ=st->_yQ;sv._yR=st->_yR;sv._xv=st->_xv;sv._xw=st->_xw;sv._yB=st->_yB;sv._yC=st->_yC;sv.T1_9_Lb=st->fT1_9_Lb;sv.T1_9_Rb=st->fT1_9_Rb;sv.CE9_Lb=st->fCE9_Lb;sv.CE9_Rb=st->fCE9_Rb;sv.EL10_b=st->EL10_b;sv.ER10_b=st->ER10_b;sv.w15=st->w15;sv.w14=w14;sv.w13=w13;sv.t4=st->t4;sv.kz0=g_cur_kz0;sv.kz1=g_cur_kz1;sv.kz2=g_cur_kz2;sv.kz3=g_cur_kz3;sv.s_ctr0=_1r;sv.s_ctr1=_1q;sv.s_ctr2=_1p;sv.s_age=(u16)_00;sv.uw=(u8)st->uw;sv.d13_id=_full_id;sv.d15_id=_xX;st->n_f13++;_Zs=sv;_1L(g_coin4^_Zs.kz0,g_coin5^_Zs.kz1,g_coin6^_Zs.kz2,g_coin7^_Zs.kz3^((u32)_Zs.uw<<20u)^((u32)_Zs.d13_id<<8u)^((u32)_Zs.d15_id<<31u)^0x42690001u);_Zs.t4=g_kz0;R41_F14_CLOSE_HOOK(_Zs);for(u32 _di=0u;_di<8u;_di++){_yT=(u8)(((u32)sv.d15_id<<3u)|_di);if(_12()){_xZ=1u;_Zh=1;return;}}}
#if R41_D12_4X
LN _a4 _1F(U w14){_yk*st=&g_f14_st;if(_xZ||st->n_f13>=P1_CAP_F13||st->n_f14>=P1_CAP_F14_BLK||st->n_f14_oi>=P1_CAP_F14_OUTER)Y;U _bhf=(st->d13_id>>11u)&1u;U is_p=((st->d13_id>>2u)^_bhf)&1u;if(!st->lazy_ok){R41_RTICK(0);_a7 _2n*ctx=&_Y3;_a7 u4_s_t*slv=&_Y6[4];u16 _s1l=(u16)slv->_y,_s1r=(u16)slv->_v,_s0l=(u16)slv->_K,_s0r=(u16)slv->_J;if(st->uw>=16){U _hb=(U)g_u31_hbits;_s1l^=(u16)(((_hb>>12)&1)<<6);_s1r^=(u16)(((_hb>>13)&1)<<6);_s0l^=(u16)(((_hb>>14)&1)<<9);_s0r^=(u16)(((_hb>>15)&1)<<9);}u16 _t13L=(u16)((u16)ctx->el13_0-(u16)ctx->al9_0),_t13R=(u16)((u16)ctx->er13_0-(u16)ctx->ar9_0);u16 _t12L=(u16)((u16)ctx->el12_0-(u16)ctx->al8_0),_t12R=(u16)((u16)ctx->er12_0-(u16)ctx->ar8_0);st->fT1_9_Lb=(U)(u16)((u16)ctx->al9_0-_s0l);st->fT1_9_Rb=(U)(u16)((u16)ctx->ar9_0-_s0r);st->fCE9_Lb=(U)(u16)(_t13L-_s1l-(u16)_a0[13]);st->fCE9_Rb=(U)(u16)(_t13R-_s1r-(u16)_a0[13]);st->rhs13=(U)(u16)((((u16)ctx->ar8_0-(u16)ctx->al8_0)-(u16)(S0(st->AR7)-S0(st->AL7)))-((_t12R-_t12L)-(u16)(S1(st->ER11)-S1(st->EL11))-(u16)(is_p?_xY(6u):_xY(2u))));st->haL=(u16)(st->AL8&st->AL7);st->hxL=(u16)(st->AL8^st->AL7);st->haR=(u16)(st->AR8&st->AR7);st->hxR=(u16)(st->AR8^st->AR7);st->hcL=(u16)(st->EL12&st->EL11);st->hmL=(u16)(~st->EL12);st->hcR=(u16)(st->ER12&st->ER11);st->hmR=(u16)(~st->ER12);st->lazy_ok=1;}st->n_f14++;st->n_f14_oi++;u16 _el10_16=(u16)((u16)st->EL10_b-(u16)w14),_er10_16=(u16)((u16)st->ER10_b-(u16)w14);u16 _al6_16=(u16)(_el10_16-(u16)st->_yB),_ar6_16=(u16)(_er10_16-(u16)st->_yC);u16 _mL16=(u16)(st->haL^(st->hxL&_al6_16)),_mR16=(u16)(st->haR^(st->hxR&_ar6_16));u16 _cL16=(u16)(st->hcL^(st->hmL&_el10_16)),_cR16=(u16)(st->hcR^(st->hmR&_er10_16));u16 _t9L_16=(u16)((u16)st->fT1_9_Lb-_mL16),_t9R_16=(u16)((u16)st->fT1_9_Rb-_mR16);u16 _c9L_16=(u16)((u16)st->fCE9_Lb-_cL16),_c9R_16=(u16)((u16)st->fCE9_Rb-_cR16);u16 _fce1_16=(u16)(_c9R_16-(u16)st->dw13),_fce2_16=_c9L_16;u16 _fca1_16=(u16)(_fce1_16-_t9R_16),_fca2_16=(u16)(_fce2_16-_t9L_16);u16 _mar_b16=(u16)((u16)st->AR7&_ar6_16),_mar_x16=(u16)((u16)st->AR7^_ar6_16);u16 _mal_b16=(u16)((u16)st->AL7&_al6_16),_mal_x16=(u16)((u16)st->AL7^_al6_16);u16 _cer_b16=(u16)((u16)st->ER11&_er10_16),_cel_b16=(u16)((u16)st->EL11&_el10_16);u16 sh_a=(u16)st->lo11_sh,sh_b=st->sh_b;U _lo_ab=_14((U)(u16)(_fca1_16-sh_a),(U)(u16)(_fca2_16-sh_a),(U)(u16)(_fce1_16-sh_a),(U)(u16)(_fce2_16-sh_a),(U)(u16)(_fca1_16-sh_b),(U)(u16)(_fca2_16-sh_b),(U)(u16)(_fce1_16-sh_b),(U)(u16)(_fce2_16-sh_b),(U)_mar_b16,(U)_mar_x16,(U)_mal_b16,(U)_mal_x16,(U)_cer_b16,(U)(u16)(~(u16)st->ER11),(U)_cel_b16,(U)(u16)(~(u16)st->EL11),st->rhs13,(b1)st->is_b2);b1 ok_a=(b1)(_lo_ab&1),ok_b=(b1)((_lo_ab>>1)&1);if(!(ok_a|ok_b))Y;R41_RTICK(1);if(st->lazy_ok<2){_c eo_tmp;_1U(&_Y3,st->uw,&eo_tmp,&st->AL9,&st->AR9,&st->_yD,&st->_yE,&st->_yQ,&st->_yR);st->fT1_9_Lb=st->AL9-S0(st->AL8);st->fT1_9_Rb=st->AR9-S0(st->AR8);st->fCE9_Lb=st->_yD-S1(st->EL12)-_a0[13];st->fCE9_Rb=st->_yE-S1(st->ER12)-_a0[13];st->rhs13=((st->AR8-st->AL8)-(S0(st->AR7)-S0(st->AL7)))-((st->_yR-st->_yQ)-(S1(st->ER11)-S1(st->EL11))-(is_p?_xY(6u):_xY(2u)));st->lazy_ok=2;}U EL10=st->EL10_b-w14,ER10=st->ER10_b-w14;U AL6=EL10-st->_yB,AR6=ER10-st->_yC;U T1_9_L=st->fT1_9_Lb-MAJ(st->AL8,st->AL7,AL6),T1_9_R=st->fT1_9_Rb-MAJ(st->AR8,st->AR7,AR6);U CE9_L=st->fCE9_Lb-CH(st->EL12,st->EL11,EL10),CE9_R=st->fCE9_Rb-CH(st->ER12,st->ER11,ER10);U fce1=CE9_R-st->dw13,fce2=CE9_L;U fca1=fce1-T1_9_R,fca2=fce2-T1_9_L;U mar_b=st->AR7&AR6,mar_x=st->AR7^AR6;U mal_b=st->AL7&AL6,mal_x=st->AL7^AL6;U cer_b=st->ER11&ER10,cer_e=~st->ER11;U cel_b=st->EL11&EL10,cel_e=~st->EL11;U r2=st->rhs13;U r_a0=r2,r_b0=r2+(_xY(is_p?6u:2u)-_xY(is_p?4u:0u));U r_a1=r2+(_xY(is_p?6u:2u)-_xY(is_p?5u:1u)),r_b1=r2+(_xY(is_p?6u:2u)-_xY(is_p?7u:3u));_a7 U gv[4]={F13_GRAY_G0,F13_GRAY_G1,F13_GRAY_G2,F13_GRAY_G3};_F(grp,2){if(grp==0?!ok_a:!ok_b)_a2;U wb=grp?(st->f13_base^_Y2):st->f13_base;U ra=grp?r_a1:r_a0,rb=grp?r_b1:r_b0;u8 ida=(u8)(is_p?(grp?5u:6u):(grp?1u:2u)),idb=(u8)(is_p?(grp?7u:4u):(grp?3u:0u));U xmid=_J3,xhi=(is_p^grp)?_J8:_K1;for(U idx=0;idx<16&&!_xZ;idx++){U w0=wb;_F(b,4)if((idx>>b)&1)w0^=gv[b];U w1=w0^xmid,w2=w0^xhi;U mR,mL,cR,cL,lhs;mR=mar_b^(mar_x&(fca1-w0));mL=mal_b^(mal_x&(fca2-w0));cR=cer_b^(cer_e&(fce1-w0));cL=cel_b^(cel_e&(fce2-w0));lhs=(mR+cL)-(mL+cR);if(lhs==ra)_xW(st,w14,w0,ida);if(lhs==rb)_xW(st,w14,w0,idb);mR=mar_b^(mar_x&(fca1-w1));mL=mal_b^(mal_x&(fca2-w1));cR=cer_b^(cer_e&(fce1-w1));cL=cel_b^(cel_e&(fce2-w1));lhs=(mR+cL)-(mL+cR);if(lhs==ra)_xW(st,w14,w1,ida);if(lhs==rb)_xW(st,w14,w1,idb);mR=mar_b^(mar_x&(fca1-w2));mL=mal_b^(mal_x&(fca2-w2));cR=cer_b^(cer_e&(fce1-w2));cL=cel_b^(cel_e&(fce2-w2));lhs=(mR+cL)-(mL+cR);if(lhs==rb)_xW(st,w14,w2,idb);}}}
#endif
LN U _y7(U w15,U t4,U sh_mask){R41_P1_W15_EQ14_HOOK(w15,sh_mask);U _id=sh_mask&31u,_mid=(U)_yS&7u,v76_bh=(U)g_cur_b21;U _dw13=_yH(_id|(v76_bh<<5u));U _f13_base=cur_f13_base_k(_id|(v76_bh<<5u));U _is_b2=((_id>>3)^(_id>>4))&1;U _lo11_sh=((_f13_base^(_is_b2<<2))-_0L)&0x7FFu;u16 _sh_b=(u16)((((_f13_base^_Y2)^(_is_b2<<2))-_0L)&0x7FFu);U _off_sh=_xJ(_mid)<<21;U _b21_d=v76_bh?0x00088000u:0u;_a7 _c*eo=&_Z1;U _I=(eo->_I-_off_sh)+_b21_d;U rhs14=((g_r14_0+(_dw13-_L2))-_off_sh)+_b21_d;U EL11=eo->_i-w15,ER11=(eo->_h+(_xX?_0K:0u))-w15;U EL10_b=eo->_O-(eo->_e^(eo->_b&EL11));U ER10_b=_I-(eo->_d^(eo->_a&ER11));U AL7=EL11-eo->_xv,AR7=ER11-eo->_xw;U _yB=eo->_N-(eo->_k^(eo->_g&AL7));U _yC=eo->_M-(eo->_j^(eo->_f&AR7));U EL10_bm=EL10_b+1u,ER10_bm=ER10_b+1u;U blk_rem=(_K6<P1_CAP_F14_BLK)?(P1_CAP_F14_BLK-_K6):0u;U oi_rem=(_K3<P1_CAP_F14_OUTER)?(P1_CAP_F14_OUTER-_K3):0u;U r14_cap=(blk_rem<oi_rem)?blk_rem:oi_rem;if(P1_OUT_CAP_R14<r14_cap)r14_cap=P1_OUT_CAP_R14;U _d15i=(U)(_xX&1);if(r14_cap!=0&&_2j[_d15i]<P1_CAP_F13){_yk*st=&g_f14_st;st->AL8=eo->AL8;st->AR8=eo->AR8;st->AL7=AL7;st->AR7=AR7;st->EL12=eo->EL12;st->ER12=eo->ER12;st->EL11=EL11;st->ER11=ER11;st->_xv=eo->_xv;st->_xw=eo->_xw;st->_yB=_yB;st->_yC=_yC;st->EL10_b=EL10_b;st->ER10_b=ER10_b;st->w15=w15;st->t4=t4;st->dw13=_dw13;st->f13_base=_f13_base;st->lo11_sh=_lo11_sh;st->sh_b=_sh_b;st->is_b2=(u8)_is_b2;st->n_f13=_2j[_d15i];st->n_f14=_K6;st->n_f14_oi=_K3;st->cap_rem=r14_cap;st->uw=g_cur_uw;st->lazy_ok=0;st->d13_id=(u16)((v76_bh<<11u)|(_mid<<5u)|_id);lsbeq_t eq14_not={eo->AR8,AR7,eo->AL8,AL7,eo->ER12,ER11,eo->EL12,EL11,ER10_bm-_yC,EL10_bm-_yB,ER10_bm,EL10_bm,rhs14};(_a4)extract_f14_b1_7s(eq14_not,0u,r14_cap);_K3=st->n_f14_oi;_K6=st->n_f14;_2j[_d15i]=st->n_f13;_Zh=(b1)(_xZ||(_2j[0]>=P1_CAP_F13&&(!_xC||_2j[1]>=P1_CAP_F13)));}Y _2j[0]+_2j[1];}_a8 _bD{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8;}lo9_t;LN U _2c(_a4){_a7 u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
for(;hi<lim_hi||(hi==lim_hi&&lo<lim_lo);){(void)phase1_run_window();lo++;if(lo==0ULL)hi++;}
if(_yf==0)Y 0u;
phase1_sort_cores();
Y 1u;}
#if R41_USE_BATCHER
LN U p1_setup_replay_outer(U ctr0,U ctr1,U ctr2,u16 age,u8 wid,u16 d13_id,u8 uw,_a7 U wl[9],U target_a40){if(age>=R41_KREY_STRIDE)Y 0u;_W ks=_yO(g_coin0,g_coin1,g_coin2,g_coin3,g_coin4^ctr0,g_coin5^ctr1,g_coin6^ctr2,g_coin7);U kz0=0,kz1=0,kz2=0,kz3=0;for(U st=0;st<=(U)age&&st<R41_KREY_STRIDE;st++){kz0=_xs(&ks);kz1=_xs(&ks);kz2=_xs(&ks);kz3=_xs(&ks);}U u0,u1,u2,u3,u4_base,u5;_1D(kz0,kz1,kz2,kz3,&u0,&u1,&u2,&u3,&u4_base,&u5);U _id=(U)d13_id&31u,_mid=((U)d13_id>>5)&7u,_d12_id=((U)d13_id>>8)&7u,v76_bh=((U)d13_id>>11u)&1u,_b21_d=v76_bh?0x00088000u:0u;U dW14=_yt(_mid)-_b21_d,dW5=_0J(_mid)+_b21_d,dW12=_xY(_d12_id);U dW13=_yH(_id|(v76_bh<<5u)),_d15=_yb((U)((wid>>3)&1)),dW11=_ys((U)wid&7u);U wl7=wl[0],wl8=wl[1],wl9=wl[2],wl10=wl[3],wl11=wl[4],wl12=wl[5],wl13=wl[6],wl14=wl[7],wl15=wl[8];U dW10=B31_DK-_x5(wl15,_d15);U dW9=_xI-_x5(wl14,dW14);U dW8=B31_DK-_xQ(wl9,dW9);U dW7=(0u-_xI)-_xQ(wl8,dW8);U A17=RING_CA+_x2,E17=RING_CE+_x2;U KW17L=_a0[17]+_x2,KW17R=_a0[17]+(_x2+B31_DK);U KW16L=_a0[16]+_y6,KW16R=_a0[16]+(_y6+_xI);U A16=(u0&~(CORE_XA|CG_MASK_U0))|(RING_APM|CG_VAL_U0);U d_base=u1&~(_0n|CG_MASK_U1);U AL15=d_base|CORE_A1_19|_0q,AR15=d_base|CORE_A2_19|_0q;U g_base=u2&~(_yr|CG_MASK_U2);U EL16=g_base|_0u|_0p,ER16=g_base|_0t|_0p;U h_base=u3&~(_0m|CG_MASK_U3);U EL15=h_base|CORE_E1_19|_0o,ER15=h_base|CORE_E2_19|_0o;U AL14=(u5&~CG_MASK_U5)|CG_VAL_U5,AR14=AL14^B31_DK;U a17s=A17-S0(A16);U _1=a17s-MAJ(A16,AL15,AL14),_0=a17s-MAJ(A16,AR15,AR14);U AL13=E17-_1,AR13=E17-_0;U _Z=A16-(S0(AL15)+MAJ(AL15,AL14,AL13)),_Y=A16-(S0(AR15)+MAJ(AR15,AR14,AR13));U AL12=EL16-_Z,AR12=ER16-_Y;U _X=AL15-(S0(AL14)+MAJ(AL14,AL13,AL12)),_4=AR15-(S0(AR14)+MAJ(AR14,AR13,AR12));U AL11=EL15-_X,AR11=ER15-_4;U c_el13=_1-S1(EL16)-KW17L,c_er13=_0-S1(ER16)-KW17R;U c_el12=_Z-S1(EL15)-KW16L,c_er12=_Y-S1(ER15)-KW16R;U _G=AL14-(S0(AL13)+MAJ(AL13,AL12,AL11)),_E=AR14-(S0(AR13)+MAJ(AR13,AR12,AR11));U c_el11b=_X-_a0[15],c_er11b=_4-(_a0[15]+_d15);U u4_clr=u4_base&~(CG_MASK_U4|0xbc000000u);U u4_bits=(((U)uw&1)<<26)|((((U)uw>>1)&1)<<27)|((((U)uw>>2)&1)<<28)|((((U)uw>>3)&1)<<29)|((((U)uw>>4)&1)<<31);U ER14=u4_clr|CG_VAL_U4|u4_bits,EL14=ER14^_0y;U EL13=c_el13-CH(EL16,EL15,EL14),ER13=c_er13-CH(ER16,ER15,ER14);U EL12=c_el12-CH(EL15,EL14,EL13),ER12=c_er12-CH(ER15,ER14,ER13);U AL10=EL14-_G,AR10=ER14-_E;U _yD=AL13-(S0(AL12)+MAJ(AL12,AL11,AL10)),_yE=AR13-(S0(AR12)+MAJ(AR12,AR11,AR10));_b5 U _yQ=AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)),_yR=AR12-(S0(AR11)+MAJ(AR11,AR10,AR9));_b6 U EL11=c_el11b-S1(EL14)-CH(EL14,EL13,EL12)-wl15;U ER11=c_er11b-S1(ER14)-CH(ER14,ER13,ER12)-wl15;U _xv=AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)),_xw=AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));U EL10=_G-S1(EL13)-CH(EL13,EL12,EL11)-_a0[14]-wl14;U ER10=_E-S1(ER13)-CH(ER13,ER12,ER11)-(_a0[14]+dW14)-wl14;U AL7=EL11-_xv,AR7=ER11-_xw;U _yB=AL10-S0(AL9)-MAJ(AL9,AL8,AL7),_yC=AR10-S0(AR9)-MAJ(AR9,AR8,AR7);U AL6=EL10-_yB,AR6=ER10-_yC;U T1_9_L=AL9-S0(AL8)-MAJ(AL8,AL7,AL6),T1_9_R=AR9-S0(AR8)-MAJ(AR8,AR7,AR6);U CE9_L=_yD-S1(EL12)-CH(EL12,EL11,EL10)-_a0[13];U CE9_R=_yE-S1(ER12)-CH(ER12,ER11,ER10)-_a0[13];U EL9=CE9_L-wl13,ER9=CE9_R-(wl13+dW13);U AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;U T1_8_L=AL8-S0(AL7)-MAJ(AL7,AL6,AL5),T1_8_R=AR8-S0(AR7)-MAJ(AR7,AR6,AR5);U CE8_L=_yQ-S1(EL11)-CH(EL11,EL10,EL9)-_a0[12];U CE8_R=_yR-S1(ER11)-CH(ER11,ER10,ER9)-_a0[12];U EL8=CE8_L-wl12,ER8=CE8_R-(wl12+dW12);U AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;if(AL4!=AR4)Y 0u;U T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4),T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AR4);U CE7_L=_xv-S1(EL10)-CH(EL10,EL9,EL8)-_a0[11];U CE7_R=_xw-S1(ER10)-CH(ER10,ER9,ER8)-_a0[11];U EL7=CE7_L-wl11,ER7=CE7_R-(wl11+dW11);U AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;if(AL3!=AR3)Y 0u;U T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,AL3),T1_6_R=AR6-S0(AR5)-MAJ(AR5,AR4,AL3);U CE6_L=_yB-S1(EL9)-CH(EL9,EL8,EL7)-_a0[10];U CE6_R=_yC-S1(ER9)-CH(ER9,ER8,ER7)-_a0[10];U EL6=CE6_L-wl10,ER6=CE6_R-(wl10+dW10);if((CE6_R-CE6_L-dW10)!=(T1_6_R-T1_6_L))Y 0u;U A2=EL6-T1_6_L;_cq _co U wr9=wl9+dW9,EL5=CE5_L-wl9,ER5=CE5_R-wr9;if((ER5-EL5)!=dW5)Y 0u;U T1_5_L=AL5-S0(AL4)-MAJ(AL4,AL3,A2),A1_s5=EL5-T1_5_L;_cs _cr U wr8=wl8+dW8;if((CE4_R-CE4_L)!=dW8)Y 0u;U E4=CE4_L-wl8;_cE _cD U wr7=wl7+dW7;if((CE3_R-CE3_L)!=dW7)Y 0u;U E3=CE3_L-wl7;_cO U w5=0x04084610u,w6=0x55555555u;U dW6_res=rhs7-(CH(ER5,E4,E3)-CH(EL5,E4,E3)),w6_R=w6+dW6_res;_cG _cK U cv1_0=0;_yT=(u8)(wid&15u);if(!_yM(AL4,AL3,A2,A1_s5,E4,E3,E2,E1,w5,w6,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15,w5+dW5,w6_R,wr7,wr8,wr9,wl10+dW10,wl11+dW11,wl12+dW12,wl13+dW13,wl14+dW14,wl15+_d15,d13_id,&cv1_0))Y 0u;if(((cv1_0-_xA[0])-_a0[40])!=target_a40)Y 0u;_xM[0]=AL4;_xM[1]=AL3;_xM[2]=A2;_xM[3]=A1_s5;_xM[4]=E4;_xM[5]=E3;_xM[6]=E2;_xM[7]=E1;_xS[5]=w5;_xS[6]=w6;_F(i,9)_xS[7u+i]=wl[i];g_rep_wr7=wr7;g_rep_wr8=wr8;g_rep_wr9=wr9;_0R=d13_id;_1s=(u8)(wid&15u);_1t=(u8)((wid>>3)&1);Y 1u;}LN U _2f(blk16_t b0,state8_t cv1,U core_idx){if(core_idx>=_yf||core_idx>=R41_MAX_CORES)Y 0u;U a40_f=(cv1.w[0]-_xA[0])-_a0[40];if(a40_f!=g_c_A40[core_idx])Y 0u;
if(g_p2_n_replay>=R41_CAP_REPLAY_MACRO)return 0u;
g_p2_n_replay++;U ctr0,ctr1,ctr2,wl9[9];u16 age,d13_rep;u8 d11_id,uw_rep;U pw[13];pay_rd_w256(core_idx,pw);pay_unpack_52b(pw,&ctr0,&ctr1,&ctr2,&age,&d11_id,&d13_rep,&uw_rep,wl9);if(!p1_setup_replay_outer(ctr0,ctr1,ctr2,age,d11_id,d13_rep,uw_rep,wl9,a40_f))Y 0u;if(_1s!=d11_id||_1t!=(u8)((d11_id>>3)&1))Y 0u;U _d15_c=_yb((U)((d11_id>>3)&1));U dW11_c=_ys((U)(d11_id&7u));u16 d13_id=_0R;U v76_bh=((U)d13_id>>11u)&1u,_b21_d=v76_bh?0x00088000u:0u;U dw13=_yH(((U)d13_id&31u)|(v76_bh<<5u));U dW14=_yt((d13_id>>5)&7u)-_b21_d,dW5=_0J((d13_id>>5)&7u)+_b21_d;U dW12=_xY((d13_id>>8)&7u);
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
Y(cv1.w[0]-_xA[0])-_a0[40];}LN U run_window_r41(_a4){U w1=_0U^_0h;U w3=_0T^_0i;U w6=_0S^_0r;U w5_hi=__;if(__>=(_bF/_xP)){__=0;_0i++;if(_0i==0){_0h++;if(_0h==0)_0r++;}}else{__++;}_0F r4;_1Y(w1,w3,&r4);_F(batch,R41_BATCHES_PER_OUTER){U sb_base=batch*R41_SUBS_PER_BATCH;(_a4)sb_base;_0z=0;g_win_n_g1=0;_Y1=0;_xT=0;_F(oid,_xP){U w5=_0G^(w5_hi*_xP+oid);_xD ho;_y3(&r4,w5,w6,&ho);U sb_off=oid*R41_V10_SUBS_PER_OUTER;_F(sb,R41_V10_SUBS_PER_OUTER){_15(&ho,sb,sb_off+sb);}}oddeven_sort_B_draws_asc();_F(ch,R41_CHUNKS_C){copy_chunk_cores(ch);oddeven_merge_asc();U ch_base=ch*_x3,ch_end=ch_base+_x3;if(ch_end>_yf)ch_end=_yf;(void)ch_base;(void)ch_end;U nh_scan=_13();for(U hi_idx=0;hi_idx<nh_scan&&hi_idx<_xu;hi_idx++){U k23=_yL[hi_idx];U bi0=0u,bi1=0u,bh2=0u;r9k_recover_d_2slot(k23,&bi0,&bi1,&bh2);U nb=bh2?2u:1u;for(U v76_bs=0u;v76_bs<nb&&_xT<R41_CAP_A40&&_Y1<R41_CAP_A40&&g_p2_n_eval_macro<R41_CAP_EVAL_MACRO;v76_bs++){U bi=(v76_bs==0u)?bi0:bi1;U oid=bi>>9u,sb=(bi>>6u)&7u,j=bi&63u;U w5_v=_0G^(w5_hi*_xP+oid);U w15_v=_1T(sb,j);_xT++;g_p2_n_eval_macro++;blk16_t b0;b0.w[0]=0u-s0(w1);b0.w[1]=w1;b0.w[2]=0u-s0(w3);b0.w[3]=w3;b0.w[4]=0u-s0(w5_v);b0.w[5]=w5_v;b0.w[6]=w6;for(U zi=7;zi<15;zi++)b0.w[zi]=0;b0.w[15]=w15_v;state8_t cv1;U a40_v=r41_eval_one_a40(b0,w15_v,&cv1);U ci0=0u,ci1=0u,ch2=0u;if(r9k_recover_c_a40_2slot(a40_v,&ci0,&ci1,&ch2)){U nc=ch2?2u:1u;for(U v76_cs=0u;v76_cs<nc&&_Y1<R41_CAP_A40;v76_cs++){U ci=(v76_cs==0u)?ci0:ci1;_Y1++;if(ci<_yf&&_2f(b0,cv1,ci))Y 1u;}}}}}}Y 0u;}
#endif
LN U phase2_online_r41(_a4){_a7 u64 lim_hi=R41_G_WIN_HI,lim_lo=R41_G_WIN_LO;u64 hi=0ULL,lo=0ULL;g_p2_n_replay=0;_yW=0;_xU=0;_xt=0;g_p2_n_eval_macro=0;for(;hi<lim_hi||(hi==lim_hi&&lo<lim_lo);){if((lo&(u64)(R41_K_MACRO-1u))==0ULL){g_p2_n_replay=0;_yW=0;_xU=0;_xt=0;g_p2_n_eval_macro=0;}if(run_window_r41())Y 1u;lo++;if(lo==0ULL)hi++;}Y 0u;}
u32 r41_b31_k48_attack(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){g_coin0=c0;g_coin1=c1;g_coin2=c2;g_coin3=c3;g_coin4=c4;g_coin5=c5;g_coin6=c6;g_coin7=c7;_0c=0u;_0b=0u;_0j=0u;_yo=0u;_yI=0;g_f13_ctr0=0u;g_f13_ctr1=0u;g_f13_ctr2=0u;__=0u;_0i=0u;_0h=0u;_0r=0u;_yf=0u;_0W=0u;if(!preprocess_select_path_and_witness())return 0u;_1L(g_coin4,g_coin5,g_coin6,g_coin7^0x69420001u);_0U=g_kz0;_0T=g_kz1;_0G=g_kz2;_0S=g_kz3;if(!_2c())return 0u;return phase2_online_r41();}
```
## 6. `v7.7` Summary & External 41R Cross-Checks
- `v7.7` adds `_wi26`, `K=8 TOP`, `adv=0 cf_init`, `M_cap=4096` (`+1,280` Batcher CEs) on top of `v7.6b`, delivering **`111.141805881198`** (`-0.737957 b` vs `v7.6b`, `-2.1846 b` vs repaired `v7.5d`).
- Off-sandbox corroboration (NOT script-replayed): `2^32` `w15[26]` carry-free split `4,194,304/4,194,304=1.000000`; `DEN=2^37` `288`-core `41R` `r=17..40` `P2` across `ci in {0,1,4,8,12,15}` gives `free=15.420-15.422 b`, `dynfl4p=16.999-17.001 b` (`bad=0, r16=0/0`).
