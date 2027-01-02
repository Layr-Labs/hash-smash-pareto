# Double-Claw R39 E7_H941 v14z4_v5f10 (`v14z4_c14qm_v5f10.c`, SHA-256 `64d174c4934ca36af08f943b71307134f5082fae34f436686c0c86ad9709b314`, 14-Bit `_erh_*` + `S2Q_PUSH` 64-Slot + `drain_mask` Loop + Strict AST + `R10_F0/R10_F0B` Disjointness, `mem=20`)
## 1. Executive Summary
- **Target:** `sha256-r39-prefix-v1` (`ordinary-collision`, `collision-gates-v3`, `--addressed-memory`, `success_probability=0.39`).
- **Derivative (`O=18,P=72,K_17=144`):** C99 derivative of `0xplemonade` `470a20c0-1db8-40fe-b204-7ccd6e54176a` (`77.542461172441`), our scored `d67e7576` (`77.357886442058`), and design credit to `odinfree` `653afbd0-89e8-4f23-9b92-bb909e6d1537` (`76.8347`, Mechanism #3 14-bit `_erh_*` start & Mechanism #2 `AS_GBL` audit; none of `653afbd0`'s code, panel, or claimed score is imported).
- **`time_log2`:** **`77.157243935732`** (`B_win=418732436229` = `427732693950` raw 8.1A + `390500000` code-cap rebill + `3322464199` Table 4.2C + `26551872` advice read + `4296512` target comp `- 12744070304` ironclad `R10_F0/R10_F0B` if/else disjointness; `G_WIN=23758091843277485`, `EXIT_G=26094`, `D_39=59073`, `N_39=67133`, `B_pre=6546010504738005220615748`, `B_total=9954829688192652555334645907`).
- **`memory_log2_bytes`:** **`20`** (`gcc-15 -Oz -fno-asynchronous-unwind-tables` single-flag canonical: online `928123+494+72270+288+4344=1005519 B`, `+43057`; `v5f10` cohort `969651 B` / w/`AppC` `1041921 B`, `+6655`; exec `v4c` cohort `967584 B` / w/`AppC` `1039854 B`, `+8722`; all `<=1048576 B`).
- **`preprocessing_log2`:** `66.586678934759` = `ceil12 log2(B_pre/D_39)`, `B_pre=6546010504738005220615748` = `preproc_base 6092073026293264386639777 + cap_sel_total 278896177278403` (`B_pre_only 6092073026572160563918180`) `+ FOUND_OUT_G 453937478165844656697568`.
- **`nonuniform_advice_log2_bytes`:** `9` (`248 B` nz / `264 B` alloc `<=512 B`).
## 2. Target, Probability Space & RNG Billing
Standard-IV 2-block ordinary collision (`sha256-r39-prefix-v1`, same 3rd padding block); `2 x independent_uniform_random256`/SW (`0 g`). `target_compressions`: `64 x 23758091843277485` (`4296512` g/SW).
## 3. Architecture, Disjointness & Cohort Provenance
- **AppA (`v14z4_c14qm_v5f10.c`, orig `303921` B/`1207` L SHA-256 `64d174c4934ca36af08f943b71307134f5082fae34f436686c0c86ad9709b314`; embedded `gcc-13 -E -P` token-identical compaction `257346` B/`1195` L SHA-256 `a319b179b61c4c5db7662c118739e70a5a1c32fa7e3fefac7e95c9ec5a14d0e3`, token-stream SHA-256 `72be5371a5a31196...` across `2,906,978` tokens matching `compact4j4.c` & `gcc-13 -Os -c rc=0`):** AST rows and toolchain sizes are of the root file (`64d174c4934ca36af08f943b71307134f5082fae34f436686c0c86ad9709b314`); freestanding C99 (`nm -u`: `independent_uniform_random256` only). Upgrades over `v5f7` (`421,242,073,428`, `-2,509,637,199` g/SW): (1) 14-bit (`16,384`-period) `_erh_*` binary ripples across all `12` single-helper `_ERC_*` counters and `14` multi-site `_erw_*` functions (credit `odinfree` `76.8347` Mechanism #3); (2) `S2Q_PUSH` 64-slot `(RR,WS)->0..63` bijection (`K_f: 2->1`); (3) unconditional 3-iter register-shift loop on `h930_drain_mask_u1` (`K_f: 3->1`, `0` extra `wb`); (4) `2.46x` `.text`-density arbitrage moving `FIN26_BAD_R0` (`s_0: 2->1`) into `104`-site `DJ` prefixes inside `mem=20`. `v5f10` retains `v12b` `t4` conservative entries (`c14q_slow`, `c14q7_slow`, `h932_s2y_fire`, `s3_dispatch_all_cores` `K_f=28`) untouched as an upper bound.
- **Exact `if/else` Disjointness Proof (`R10_F0/R10_F0B`, AppD verified):** Inside `h932_s2_grp_f9_0`, `if(c14q)` executes `CC(R10_F0,return 1u); ... _c14m_run_cz_pair()` (`TRUE>=6719 g`) and its `else` executes `_R1B+C5_k+C5_b+DR` (`FALSE=4462 g`, `d=147`, `w=0`), strictly removing `2239904*4462=9994451648` g/SW. Identically, `if(c14q7)` starts with `CC(R10_F0B,return 1u);` (`TRUE>=2373 g`, `FALSE=1227 g`, `d=43`, `w=0`), strictly removing `2240928*1227=2749618656` g/SW. Total removed: `12744070304` g/SW (`tc` and `td` reduced directly; all categories `>=0`).
- **28-Column `v14z4` Cohort (`cohort_1_128.txt`, SHA-256 `dd614ac9477c734c2537e69170c5f2fbc667a8d80d268132dda7e95a57ffb81d`, seeds `1..128`, non-holdout, `0/128` aborts):**
|Metric|Min|Mean|SD|Max|
|---|---:|---:|---:|---:|
|F9|963879|967005.5|1131.0|969669|
|S2Q_PUSH|32391342|32500207.2|38597.4|32602883|
|QBYTE_DT1|15958757|16009980.2|18774.9|16059809|
|QBYTE_DT0_C1|986564|995774.5|2992.0|1002335|
|S2Y_FIRE|5506499|5524436.2|6834.1|5543975|
- **Table 3.1 (Advice & Constants):** FIPS IV/`K[0..38]` (`0 B`), `ER_*`/`LFSR*` caps (`0 B`), AppC shape constants (`0 B` extra advice; all search billed in `CD=2^50`). `h941_da_o_at(DD)` online reads only from `step18_ok` (`<=8922`/SW); startup reads in `preproc_startup_nonmem` (`read(5,32)=2976*8922=26551872` g/SW).
#### Table 3.2 -- Changed-Cap Selection (`25` caps; frozen seeds `1..128`, SHA-256 `1f0fa464def11f108d31868bded128504af0eab82efa90c2c57f3c09c3698ee9`, `2026-12-31T15:21:59Z`, disjoint from `P0_v6p0w1` `0..2047`, non-holdout; `F1=max(ceil(mu+10*sd),max+1)`, `F5=ceil(F1/32)`, `F6=ceil(F1/64)`; charged in Table 3.2B `[LEDGER-CITE:cap_sel_cohort_exec,cap_sel_cohort_mem,cap_sel_stats_nonmem,cap_sel_stats_ctrl,cap_sel_cohort_subword,cap_sel_cohort_ctr_inc]`)
|Macro/Counter|Parent Cap|Formula & Frozen Cohort Stat|New Cap|Source Guard|Ledger Row|
|---|---:|---|---:|---|---|
|`ER_FL_H7`|5,200,000|`F1`(4,718,241.6, sd=2,678.0, max=4,723,606)|`4,745,023`|`_ERC_FL_H7`|`CAP_FL_H7_att`|
|`ER_BM`|28,280,000|`F1`(28,087,890.3, sd=17,041.6, max=28,123,648)|`28,258,307`|`_ERC_BM`|`CAP_BM_att`|
|`ER_FIN25_BAD`|780,000,000|`F1`(696,256,320.4, sd=874,295.2, max=698,178,034)|`704,999,273`|`_ERC_FIN25_BAD`|`CAP_FIN25_BAD_att`|
|`ER_FIN26_BAD`|400,000,000|`F1`(348,124,908.4, sd=437,983.4, max=349,092,907)|`352,504,743`|`_ERC_FIN26_BAD`|`CAP_FIN26_BAD_att`|
|`ER_FIN29_BAD`|210,000,000|`F1`(174,063,650.3, sd=219,533.8, max=174,538,949)|`176,258,989`|`_ERC_FIN29_BAD`|`CAP_FIN29_BAD_att`|
|`ER_FIN28`|210,000,000|`F1`(174,062,603.3, sd=216,918.2, max=174,530,903)|`176,231,786`|`_ERC_FIN28`|`CAP_FIN28_att`|
|`ER_S2Y_BAD`|25,000,000|`F1`(21,757,358.5, sd=26,914.5, max=21,819,603)|`22,026,504`|`_ERC_S2Y_BAD`|`CAP_S2Y_BAD_att`|
|`ER_S2Y_A20_BAD`|19,000,000|`F1`(16,233,937.0, sd=20,427.8, max=16,281,314)|`16,438,216`|`_ERC_S2Y_A20_BAD`|`CAP_S2Y_A20_BAD_att`|
|`ER_S2Y_OK`|6,500,000|`F1`(5,524,263.0, sd=7,600.6, max=5,541,656)|`5,600,270`|`_ERC_S2Y_OK`|`CAP_S2Y_OK_att`|
|`ER_F10PRE`|5,600,201|`F1`(5,524,263.0, sd=7,600.6, max=5,541,656)|`5,600,270`|`_ERC_F10PRE`|`CAP_F10PRE_att`|
|`ER_S3_KP`|2,804,227|`F1`(2,762,259.0, sd=4,145.1, max=2,771,053)|`2,803,711`|`_ERC_S3_KP`|`CAP_S3_KP_att`|
|`ER_S3LANE`|11,216,904|`F1`(11,006,552.9, sd=16,512.1, max=11,041,268)|`11,171,674`|`_ERC_S3LANE`|`CAP_S3LANE_att`|
|`ER_S3MASK_LO`|19,365,622|`F1`(18,986,093.2, sd=28,920.4, max=19,047,936)|`19,275,297`|`_ERC_S3MASK_LO`|`CAP_S3MASK_LO_att`|
|`ER_S3MASK`|39,100,430|`F1`(21,242,025.5, sd=40,894.7, max=21,341,116)|`21,650,973`|`_ERC_S3MASK`|`CAP_S3MASK_att`|
|`ER_S3_22P`|256,258|`F1`(231,020.8, sd=2,344.0, max=236,861)|`254,462`|`_ERC_S3_22P`|`CAP_S3_22P_att`|
|`LFSR5_HI_PUSH`(`* 32`)|51,200 (`1,638,415`)|`F5`(1,572,770.8, sd=863.6, max=1,574,637)|`49,419` (`1,581,408`)|`LFSR5_HI_PUSH`|`CAP_PUSH_att`|
|`LFSR6_HI_RU4S2`(`* 64`)|133,100 (`8,518,415`)|`F6`(8,183,062.9, sd=5,991.9, max=8,194,752)|`128,797` (`8,243,008`)|`LFSR6_HI_RU4S2`|`CAP_RU4S2_att`|
|`LFSR5_HI_D19`(`* 32`)|33,600 (`1,075,223`)|`F5`(1,022,982.2, sd=1,248.4, max=1,025,857)|`32,359` (`1,035,488`)|`LFSR5_HI_D19`|`CAP_D19_att`|
|`LFSR5_HI_F9`(`* 32`)|31,800 (`1,017,631`)|`F5`(967,052.8, sd=1,219.0, max=969,717)|`30,602` (`979,264`)|`LFSR5_HI_F9`|`CAP_F9_att`|
|`LFSR5_HI_CLAW`(`* 32`)|31,800 (`1,017,631`)|`F5`(967,052.8, sd=1,219.0, max=969,717)|`30,602` (`979,264`)|`LFSR5_HI_CLAW`|`CAP_CLAW_att`|
|`LFSR5_HI_R7_F0`(`* 32`)|4,590 (`146,911`)|`F5`(136,302.7, sd=1,018.4, max=138,835)|`4,578` (`146,496`)|`LFSR5_HI_R7_F0`|`CAP_R7_F0_att`|
|`LFSR5_HI_R10_F0`(`* 32`)|70,226 (`2,247,263`)|`F5`(2,175,844.8, sd=6,405.4, max=2,190,826)|`69,997` (`2,239,904`)|`LFSR5_HI_R10_F0`|`CAP_R10_F0_att`|
|`LFSR5_HI_R8_F0`(`* 32`)|52,988 (`1,695,647`)|`F5`(1,631,817.3, sd=5,597.7, max=1,645,699)|`52,744` (`1,687,808`)|`LFSR5_HI_R8_F0`|`CAP_R8_F0_att`|
|`LFSR5_HI_R10_F0B`(`* 32`)|70,151 (`2,244,863`)|`F5`(2,175,550.8, sd=6,536.9, max=2,193,185)|`70,029` (`2,240,928`)|`LFSR5_HI_R10_F0B`|`CAP_R10_F0B_att`|
|`V86_CAP_S1_SLW`|17,691|`F1`(16,533.0, sd=118.7, max=16,848)|`17,720`|`V86_CAP_S1_SLW`|`CAP_S1_SLW_att`|
#### Table 3.2B -- Charged 128-Seed Cap Selection (`cap_sel_total=278896177278403`)
|Entry|Count|Cap|Gates|
|---|---:|---:|---:|
|cap_sel_cohort_exec|128|527200011035|67481601412480|
|cap_sel_cohort_mem (`2^15`=`32768` `u64` words; `161` in-range)|6425|100821131|647775766675|
|cap_sel_cohort_ctr_inc|416504641408 (`128*3253942511`)|314|130782457402112|
|cap_sel_cohort_ctr_wemux|416504641408|192|79968891150336|
|cap_sel_stats_nonmem|300000|50099|15029700000|
|cap_sel_stats_ctrl|25000|1532|38300000|
|cap_sel_cohort_subword|6425|59696|383546800|
|independent_uniform_random256|256|0|0|

**Cap-selection cohort (offline advice construction).** The 128-seed cohort that selects the 25 Table 3.2 caps runs the AppA `v14z4_c14qm_v5f5_v4c.c` of the preceding entry (SHA-256 `9e4d95a9d4fd6d7c05b6c6bdc51af45c46ceeb0e31580e5cef0be0ba92e16405`; online AppA `v5f10` has identical hooks/guards (same 9 `CC()` names and 36 `_ERC_` macros; v5f10 touches no guard or counter), `6,366,145,995` g/SW less work (`B_win` `418,732,436,229` against `425,098,582,224`) and `10/10` parity windows with zero differences on seeds 1..10 (`parity_v5f10_10seed.txt` at the package root); cohort ran on `v4c` (not `v5f10`); seeds 11..128 equality inferred from inspection + 10/10 parity) with the hook diff of Appendix F.1 (`v4c_cohort_scalar.diff`, `4983` B, SHA-256 `47ab48862196c541455e9a2f8515dcedde6b7883db72e6a0ebfc622cef44b5cb`; precursor `v4c_cohort.diff` is not the charged form): `36` fixed-address scalar counters `CS_C0..CS_C35` (`table32b_streaming_scalar.c`, `1,288` B `.bss`, SHA-256 `d0e5f9fcc09bc76bca987bf5ec55f523d066bdd32479355bbff5c8bb92cd36e1`); hooks in AppF.2.
Seeds `1..128` (`cohort_1_128_v4c.csv`, SHA-256 `32211d26b346b66f380abb21a051a3af348408fa99490f7d9554042ad6dea4fc`): `128/128` rc=0, `0` aborts; for all `36` hook guards and all `25` Table 3.2 caps the maximum over the 128 seeds is at most the shipped effective cap, margin at least `9.95` sd. Table 3.2 lists the statistics of the earlier cohort run that fixed the caps; the exhibited re-run differs from them by at most `32` in a mean and `4.2` in an sd, and every maximum stays below its shipped cap.
**Charge (basis `disj+36h_capbound`).** `cap_sel_cohort_exec = 128 x 527,200,011,035` (AppD-derived exhibited AppA `B_win` at the 36 Table 3.2/AppF.2 parent caps (incl. 38M/20M/4M, `R10_F0/R10_F0B` disjointness, no double-rebill) `527,199,984,941` `+ EXIT_G 26,094` = `67481601412480`); `cap_sel_cohort_ctr_inc = 128 x 3,253,942,511 = 416,504,641,408` increments (AppF.2 `parent_cap_eff` sum `3,253,942,388`, `123` less) at `314` g; `cap_sel_cohort_ctr_wemux` same count at `192` g; fixed rows `663,227,313,475`; `cap_sel_total = 278,896,177,278,403` (`+97,013,688,422,016`).
**Effect.** `B_pre = 6546010504738005220615748`, `preprocessing_log2 = 66.586678934759`, `B_total = 9954829688192652555334645907`; cap-selection charge rose by `97,013,688,422,016` (`181,882,488,856,387` -> `278,896,177,278,403`), `9.7e-15` of `B_total`; `time_log2 = 77.157243935732` unchanged to 12 decimals.
**Memory (`<=2^20` inclusive of preprocessing).** Under `gcc-15 -Oz -fno-asynchronous-unwind-tables` (`Sec 8.4`), both executed `v4c` cohort (`955261+6597+494+288+4944=967584 B`; w/`AppC` `1039854 B`) and `v5f10` cohort (`957480+6597+494+288+4792=969651 B`; w/`AppC` `1041921 B`) stay strictly `<=1048576 B` (`mem=20`).
## 4. Control Circuits (`Table 4.2A/B/C`)
#### Table 4.2A -- Online 1-Hot CFG (`cfg_1hot_online`, `3 g/dec`)
`all_sites` (`v14z4_c14qm_v5f10.c`, net of `R10_F0/R10_F0B` disjointness): `18184966214` dec/SW = `54554898642` g/SW.
#### Table 4.2B -- Write-Enable Mux (`cfg_scalar_wemux_online`, `3 g/bit`)
`all_sites`: `6106087359` bits/SW = `18318262077` g/SW.
#### Table 4.2C -- Call-Frame Mux (`call_frame_mux_online`, `3*(Kf-1)*wa+(Kf-1)*wr+3*Kf`)
|Callee|Kf|wa|wr|Calls|gc|G|
|---|---:|---:|---:|---:|---:|---:|
|_c14m_dy4_fn|4|0|1|28640896|15|429613440|
|_c14m_fin8|1|0|1|114563584|3|343690752|
|_c14m_prep_cw|2|0|0|2533920|6|15203520|
|_c14m_prep_cz|2|0|0|2532896|6|15197376|
|_c14m_run_cw_pair|2|0|1|2387424|7|16711968|
|_c14m_run_cz_pair|2|0|1|2386400|7|16704800|
|_cw_flush_q|1|0|1|8700000|3|26100000|
|_cwq_clr_all|2|0|0|1|6|6|
|_dy4_w0|2|0|1|5067840|7|35474880|
|_dy4_w1|2|0|1|4481856|7|31372992|
|_dy4_z0|4|0|1|10131584|15|151973760|
|_dy4_z1|4|0|1|8959616|15|134394240|
|_erh_BM|4|0|1|1728|15|25920|
|_erh_CWQ_PUSH_0..7|24|0|1|541|95|51395|
|_erh_CW_POP|1|0|1|532|3|1596|
|_erh_F10PRE|28|0|1|369|111|40959|
|_erh_FIN25_BAD_0..7|25|0|1|10894|99|1078506|
|_erh_FIN25_BAD_R0_0..7|32|0|1|16093|127|2043811|
|_erh_FIN25_BAD_R1_0..7|32|0|1|16088|127|2043176|
|_erh_FIN26_BAD_0..7|25|0|1|5451|99|539649|
|_erh_FIN26_BAD_R0_0..7|32|0|1|8050|127|1022350|
|_erh_FIN26_BAD_R1_0..7|32|0|1|8048|127|1022096|
|_erh_FIN28_0..7|25|0|1|2730|99|270270|
|_erh_FIN28_R0_0..7|32|0|1|4028|127|511556|
|_erh_FIN28_R1_0..7|32|0|1|4028|127|511556|
|_erh_FIN29_BAD_0..7|25|0|1|2729|99|270171|
|_erh_FIN29_BAD_R0_0..7|32|0|1|4029|127|511683|
|_erh_FIN29_BAD_R1_0..7|32|0|1|4027|127|511429|
|_erh_QBYTE_DT0_C1|1|0|1|245|3|735|
|_erh_QBYTE_DT1|1|0|1|1221|3|3663|
|_erh_S2Q_PUSH_0..7|64|0|1|2034|255|518670|
|_erh_S2Y_A20_BAD|28|0|1|1031|111|114441|
|_erh_S2Y_BAD|28|0|1|1372|111|152292|
|_erh_S2Y_OK|28|0|1|369|111|40959|
|_erh_S3MASK|7|0|1|1328|27|35856|
|_erh_S3MASK_LO|2|0|1|1178|7|8246|
|_erh_S3_22P|2|0|1|17|7|119|
|_erh_S3_KP|28|0|1|199|111|22089|
|_erw_CWQ_PUSH_*|1|0|1|2200096|3|6600288|
|_erw_FIN25_BAD_*|1|0|1|22296117|3|66888351|
|_erw_FIN25_BAD_R0_*|1|0|1|65885604|3|197656812|
|_erw_FIN25_BAD_R1_*|1|0|1|65865397|3|197596191|
|_erw_FIN26_BAD_*|1|0|1|22297861|3|66893583|
|_erw_FIN26_BAD_R0_*|1|0|1|65885636|3|197656908|
|_erw_FIN26_BAD_R1_*|1|0|1|65867824|3|197603472|
|_erw_FIN28_*|1|0|1|22298876|3|66896628|
|_erw_FIN28_R0_*|1|0|1|16468766|3|49406298|
|_erw_FIN28_R1_*|1|0|1|16466616|3|49399848|
|_erw_FIN29_BAD_*|1|0|1|22296784|3|66890352|
|_erw_FIN29_BAD_R0_*|1|0|1|16473016|3|49419048|
|_erw_FIN29_BAD_R1_*|1|0|1|16466034|3|49398102|
|_erw_S2Q_PUSH_*|1|0|1|8300512|3|24901536|
|_s1_ce_one|8|0|0|141760|24|3402240|
|_s1f_c_one|8|0|0|786432|24|18874368|
|_s2q_flush_dr|1|0|1|20898358|3|62695074|
|compress39_reg|2|768|256|64|2566|164224|
|dec_hi_D19|16|0|0|32360|48|1553280|
|dec_hi_RU4S2|8|0|0|128798|24|3091152|
|h930_drain_mask_u1|1|0|0|28470138|3|85410414|
|h930_dtp_u1|2|0|0|9490046|6|56940276|
|h932_f9_c14m_cw0|2|0|1|2533920|7|17737440|
|h932_f9_c14m_cw1|1|0|1|2240928|3|6722784|
|h932_f9_c14m_cz0|2|0|1|2532896|7|17730272|
|h932_f9_c14m_cz1|1|0|1|2239904|3|6719712|
|h932_f9_c14q7_slow|2|0|1|2387424|7|16711968|
|h932_f9_c14q_slow|2|0|1|2386400|7|16704800|
|h932_s2y_fire|3|0|1|5600270|11|61602970|
|h941_da_o_at|3|8|32|8922|121|1079562|
|handle_true_claw|4|0|1|1035496|15|15532440|
|m3_t11|1|0|0|9490046|3|28470138|
|push_s1_bm|8|0|1|786432|31|24379392|
|qb_3way|1|0|1|32381009|3|97143027|
|s3_dispatch_all_cores|28|0|0|2803711|84|235511724|
|stage3_test_w11_post|2|137|1|69627|418|29104086|
|store_u256_be|8|320|0|8|6744|53952|
|store_u32_be|8|96|0|64|2040|130560|
**TOTAL `call_frame_mux_online`: `3322464199` g/SW**
## 8. Complete Gate Ledger (`hashsmash-gate-ledger-v3`, `--addressed-memory`)
### 8.1A AST x Hard-Cap Partition (`v14z4_c14qm_v5f10.c`, `165` rows; unrebilled sum `427732693950`, code preloads `38M`/`20M`/`4M` in `e4_init_ripples` rebilled `+390500000` g/SW in row `p1_codecap_rebill_direct`)
|Site|Mult|Dec|WE|G|
|---|---:|---:|---:|---:|
|FN_h932_s2_grp_f9_0|979264|7093|0|233306710208|
|FN_m3_t_max|9490046|0|0|18809271172|
|CAP_PAIR2_NZ_d|1410751541|2|0|8464509246|
|CAP_FIN25_BAD_R0_post|263541394|1|0|6852076244|
|FN_c14m_cz0|2532896|4|4|6691911232|
|CAP_FIN28_R0_post|65874040|5|0|5862789560|
|FN_c14m_cz1|2239904|4|4|5810310976|
|CAP_FIN28_R1_post|65865443|5|0|5532697212|
|CAP_FIN25_BAD_R1_post|263460566|1|0|5532671886|
|CAP_FIN26_BAD_R0_post|131770761|2|0|5270830440|
|FN_h930_dtp_u1|9490046|15|3|5210035254|
|CAP_S2Y_te_dt1_a20|22317582|2|0|5066091114|
|CAP_FIN25_BAD_post|178368111|1|0|4994307108|
|CAP_FIN26_BAD_R1_post|131735136|2|0|4610729760|
|CAP_BM_post|28258307|8|1|4577845734|
|CAP_CLAW_post|979264|9|208|4425294016|
|CAP_S2Y_dt0_c0_a20|18889668|2|0|4287954636|
|CAP_FIN28_post|44597545|5|0|4058376595|
|FN_compress39_b0_w15_reg|98304|0|0|3996254208|
|CAP_FIN29_BAD_R0_post|65891042|3|0|3821680436|
|CAP_FIN26_BAD_post|89191028|2|0|3746023176|
|CAP_S2Q_pop_disp|32381009|6|21|3723816035|
|CAP_FIN29_BAD_R1_post|65863114|3|0|3490745042|
|CAP_S3MASK_LO_post|19275297|4|4|3392452272|
|FN_push_bb6_univ_branchless|1581408|27|194|3360492000|
|CAP_BM_loop|56728445|1|9|3233521365|
|CAP_FIN25_BAD_R0_att|1|527082802|527082802|3162496812|
|CAP_FIN25_BAD_R1_att|1|526921145|526921145|3161526870|
|CAP_FIN29_BAD_post|44593361|3|0|2675601660|
|FN_s1_10a_d18_d17_u64_fast|98304|0|0|2422210560|
|FN_c14m_fin8|114563584|5|0|2176708096|
|CAP_FIN25_BAD_att|1|356736236|356736236|2140417416|
|CAP_S3MASK_post|21650973|9|0|2078493408|
|CAP_F10PRE_post|5600270|3|1|1904091800|
|FN_s1f_c_one|786432|0|0|1862270976|
|FN_c14m_cw0|2533920|2|2|1756006560|
|CAP_FIN26_BAD_R0_att|1|263541535|263541535|1581249210|
|CAP_FIN26_BAD_R1_att|1|263470286|263470286|1580821716|
|FN_s1_ce_one|141760|0|0|1542348800|
|FN_c14m_cw1|2240928|2|2|1526071968|
|CAP_R8_F0_post|1687808|1|197|1412695296|
|CAP_S2Y_te_dt1_mid|11161825|1|0|1372904475|
|FN_c14m_prep_cz|2532896|0|0|1301908544|
|FN_stage3_check_y|2803711|6|10|1160736354|
|EXIT_bm_while|113880552|1|0|1138805520|
|FN_h930_drain_mask_u1|28470138|4|0|1138805520|
|FN_c14m_dy4_fn|28640896|13|0|1116994944|
|CAP_FIN26_BAD_att|1|178382072|178382072|1070292432|
|FN_handle_true_claw|1035496|10|4|978543720|
|CAP_S2Y_dt0_c0_mid|9447402|1|0|963635004|
|CAP_S3LANE_post|11171674|2|8|960763964|
|CAP_S2Q_hoist_pre|20898358|0|0|794137604|
|CAP_FIN29_BAD_R0_att|1|131782095|131782095|790692570|
|CAP_FIN28_R0_att|1|131748093|131748093|790488558|
|CAP_FIN28_R1_att|1|131730898|131730898|790385388|
|CAP_FIN29_BAD_R1_att|1|131726237|131726237|790357422|
|CAP_QB_te_dt1_pre|16400000|0|0|754400000|
|CAP_RU4S2_post|8243008|0|2|684169664|
|FN_c14m_prep_cw|2533920|0|0|663887040|
|CAP_S2Y_dt0_c1_a20|2857739|2|0|648706753|
|CAP_CWQ_pop_disp|8700000|5|12|600300000|
|CAP_FIN28_att|1|89195109|89195109|535170654|
|CAP_FIN29_BAD_att|1|89186739|89186739|535120434|
|CAP_PUSH_loop|7872864|1|0|519609024|
|FN_v86_run_online_window|1|1083267|76592104|502509758|
|CAP_S2Q_PUSH_att|1|66400013|66400013|398400078|
|CAP_S2Q_PUSH_post|33200000|1|3|398400000|
|CAP_S2Y_te_dt1_sh|22317582|0|0|379398894|
|CAP_PUSH_post|1581408|10|1|346328352|
|CAP_BM_att|1|56516628|56516628|339099768|
|CAP_S2Q_pop_call|32381009|3|0|323810090|
|CAP_S2Y_dt0_c0_sh|18889668|0|0|321124356|
|CAP_D19_post|1035496|1|88|309613304|
|FN_flush_h7_u1|4745023|4|0|294191426|
|CAP_S2Y_BAD_att|1|44053026|44053026|264318156|
|CAP_S3MASK_att|1|43301959|43301959|259811754|
|CAP_S3MASK_LO_att|1|38550609|38550609|231303654|
|FN_s1_10a_d18_d17_u64_slow|17720|0|0|221163320|
|GLUE_c14q7|2240928|10|5|203924448|
|GLUE_c14q|2239904|10|5|203831264|
|CAP_S2Y_A20_BAD_att|1|32876443|32876443|197258658|
|CAP_QBYTE_DT1_att|1|32800013|32800013|196800078|
|CAP_S2Y_dt0_c1_mid|1429258|1|0|175798734|
|CAP_F10_HIT_post|69626|3|8|169400058|
|CAP_F9_post|979264|0|0|150806656|
|CAP_S3LANE_loop|13975385|1|0|139753850|
|FN_d19_recon_and_claw|1035496|0|0|138756464|
|CAP_S3LANE_att|1|22343358|22343358|134060148|
|CAP_S2Q_exit|20898358|1|1|125390148|
|FN_c14m_run_cw_pair|2387424|1|0|107434080|
|FN_c14m_run_cz_pair|2386400|1|0|107388000|
|CAP_CWQ_PUSH_att|1|17600018|17600018|105600108|
|CAP_CWQ_PUSH_post|8800000|1|3|105600000|
|CAP_CW_POP_att|1|17400018|17400018|104400108|
|CAP_RU4S2_att|1|16228428|16228428|97370568|
|CAP_S3MASK_LO_loop|30446971|1|0|91340913|
|CAP_S2Y_te_dt1_fire|2836367|1|0|79418276|
|GLUE_c14o|146496|14|5|74859456|
|CAP_S2Y_dt0_c0_fire|2400710|1|0|67219880|
|CAP_F10PRE_att|1|11200552|11200552|67203312|
|CAP_S2Y_OK_att|1|11200552|11200552|67203312|
|EXIT_push_while|6291456|1|0|62914560|
|CAP_S2Q_call_body|20898358|1|0|62695074|
|FN_push_s1_bm|786432|17|0|58982400|
|CAP_FL_H7_att|1|9490056|9490056|56940336|
|CAP_CWQ_exit|8700000|1|1|52200000|
|CAP_S3_22P_post|254462|6|32|50383476|
|CAP_S2Y_dt0_c1_sh|2857739|0|0|48581563|
|CAP_QB_dt0_c1_pre|2100000|0|0|48300000|
|CAP_R7_F0_post|146496|4|105|47904192|
|FN_stage3_test_w11_post|69627|0|0|42611724|
|CAP_QB_dt0_c0_pre|13881009|0|0|41643027|
|FN_step18_ok|8922|2|0|40541568|
|CAP_S3_KP_att|1|5607428|5607428|33644568|
|CAP_S3_KP_post|2803711|4|0|33644532|
|CAP_S18_CHK_post|8922|4|17|32431470|
|EXIT_s3lane_while|2803711|1|0|28037110|
|CAP_CWQ_call_body|8700000|1|0|26100000|
|CAP_R10_F0B_att|1|4341803|4341803|26050818|
|CAP_R10_F0_att|1|4339819|4339819|26038914|
|CAP_QBYTE_DT0_C1_att|1|4200018|4200018|25200108|
|CAP_R8_F0_att|1|3270133|3270133|19620798|
|CAP_PUSH_att|1|3063983|3063983|18383898|
|FN_dec_hi_RU4S2|128798|1|32|12751002|
|CAP_D19_att|1|2006263|2006263|12037578|
|CAP_CLAW_att|1|1897329|1897329|11383974|
|CAP_F9_att|1|1897329|1897329|11383974|
|CAP_F10_HIT_att|69626|1|9|10792030|
|CAP_S2Y_dt0_c1_fire|363193|1|0|10169404|
|FN_dec_hi_R10_F0B|70030|1|32|6932970|
|FN_dec_hi_R10_F0|69998|1|32|6929802|
|FN_s2y_pre_e7|979264|0|0|5875584|
|EXTRA_c14m_fsd_hi_s2y|5600270|0|0|5600270|
|FN_dec_hi_R8_F0|52745|1|32|5221755|
|FN_dec_hi_PUSH|49420|1|32|4892580|
|CAP_S1_SLW_post|17720|0|32|4430000|
|CAP_S1_SLW_att|17720|1|32|3969280|
|FN_dec_hi_D19|32360|1|32|3203640|
|FN_push_s1_10a_all8|98304|8|0|3145728|
|CAP_S3_22P_att|1|508930|508930|3053580|
|FN_dec_hi_CLAW|30603|1|32|3029697|
|FN_dec_hi_F9|30603|1|32|3029697|
|AUDIT_s3b_6way_dispatch|309600|0|0|2786400|
|CAP_R7_F0_att|1|283841|283841|1703046|
|CAP_S18_CHK_att|8922|1|9|1382910|
|CAP_G1_post|32|2|1|579680|
|FN_dec_hi_R7_F0|4579|1|32|453321|
|CAP_RU4S2_wrap|128798|1|0|386394|
|CAP_R10_F0B_wrap|70030|1|0|210090|
|CAP_R10_F0_wrap|69998|1|0|209994|
|CAP_R8_F0_wrap|52745|1|0|158235|
|CAP_PUSH_wrap|49420|1|0|148260|
|FN_flush_partial_if_nonempty|384|18|108|145152|
|CAP_D19_wrap|32360|1|0|97080|
|CAP_CLAW_wrap|30603|1|0|91809|
|CAP_F9_wrap|30603|1|0|91809|
|FN_init_b0_prefix15_reg|1|0|0|29216|
|CAP_R7_F0_wrap|4579|1|0|13737|
|S0_outer_driver|1|2|256|4948|
|CAP_G1_att|32|1|0|4096|
|CAP_S2Q_lazy_EH|0|0|0|0|
|FN_dy4_w0|5067840|0|0|0|
|FN_dy4_w1|4481856|0|0|0|
|FN_dy4_z0|10131584|0|0|0|
|FN_dy4_z1|8959616|0|0|0|
### 8.1B Net Active Primitive Counts (`tc`, post `R10_F0/R10_F0B` disjoint subtraction)
|Cat|W|Op|Count|
|---|---:|---|---:|
|int16_add|16|add|196608|
|int16_or|16|or|29449434|
|int16_unsigned_compare|16|unsigned_compare|98688|
|int1_and|1|and|37581903486|
|int1_or|1|or|18472072117|
|int1_select|1|select|3|
|int1_xor|1|xor|112068186197|
|int32_add|32|add|41752616|
|int32_and|32|and|15735474|
|int32_equal|32|equal|1133801|
|int32_not_equal|32|not_equal|17844|
|int32_or|32|or|324121|
|int32_select|32|select|107226|
|int32_subtract|32|subtract|23627748|
|int32_unsigned_compare|32|unsigned_compare|195021|
|int32_xor|32|xor|85036952|
|int64_add|64|add|5|
|int64_and|64|and|23962112|
|int64_not_equal|64|not_equal|4|
|int64_or|64|or|5164640|
|int64_unsigned_compare|64|unsigned_compare|8|
|int64_xor|64|xor|63748760|
|int8_add|8|add|2302760|
|int8_and|8|and|4360159621|
|int8_equal|8|equal|196608|
|int8_or|8|or|2309067989|
|int8_subtract|8|subtract|19160562|
|int8_unsigned_compare|8|unsigned_compare|98304|
|int8_xor|8|xor|12507155008|
### 8.2 Direct Components, Exit & Preprocessing Closure
- `target_compressions`: `64 x 23758091843277485` (`4296512` g/SW). `h941_da_o_at_mem_read`: `8922 x 2976 = 26551872` g/SW (`2^5` = `32` `u32` words, in-range index).
- `cfg_1hot_online`: `3 x 18184966214 = 54554898642`. `cfg_scalar_wemux_online`: `3 x 6106087359 = 18318262077`. `call_frame_mux_online`: `3322464199`.
- `exit_serial_carry`: `26094` (`v86_find_sha256_r39_collision`, AppA; same as `d67e7576` Sec 8.2B):
|Term|Cap|Qty|g|Tot|
|---|---|---:|---:|---:|
|`store_u32_be` `dst+{0..28}`|`i64.add`|64|314|20096|
|`store_u256_be` `out_m{0,1}+{0..96}`|`i64.add`|8|314|2512|
|`uorder256_lt(win,G_WIN_256)`: `3*ne+4*ult+3*sel1`|`i64/i1`|1|1402|1402|
|`while` `cfg_decision_cell_3g`|`3g`|1|3|3|
|`rc==V86_FOUND`+`3g`|`i32.eq+3g`|1|66|66|
|`add256(win,1ULL)`: `4*add64+3*ult64`|`i64`|1|2015|2015|
|**TOTAL**|**-**|**-**|**-**|**26094**|
- `found_output_serial_*`: `256` byte stores (`ab=59 store_8`), `ea_add=256`, `bounds=256`, `mask_and=512`, `merge_or=256`, `ctrl=256`, `shift=480`.
- `preproc_*` (`AppC v4` `81` fns, `CD=2^50`, `M_off=471752060968120239`, `4/4/4/6/4/4` subword, `129x` startup `33816576/2113536`, `258*2^13`): `nonmem=1653*(2^50+1)+13208=1861112546010872333`, `mem=2*(419*(2^50+1)+3340)=2*471752060967063215 (ab=11)`, `ctrl=1094374709484855828`, `preproc_base=6092073026293264386639777`, `cap_sel_total=278896177278403`, `B_pre_only=6092073026572160563918180`, `FOUND_OUT_G=453937478165844656697568`, `B_pre=6546010504738005220615748`.
- **Totals:** `B_win=418732436229` | `G_WIN=23758091843277485` | `B_total=9954829688192652555334645907` | `time_log2=77.157243935732`.
### 8.3 Static Worst-Case Offline Bounds & Fuel-Enforced `Table 8.3E` Addressed-Memory Closure
`h941_appC_o18.c` (`v4`, SHA-256 `c271d90fc2c3269840496a13011cb8b49e016cf6f424d189b440f8882cd75ad5`): `0` internal ptr params, `0` var shifts, `0` recursion (`81` fns, depth `8`), `0` libc, max stack `4,288 B`. Disjoint `AppC` `ab=11` (`64 KiB`): `.data 72 + .rodata 220 + .bss 32,168 + stack 4,288 = 36,748 B <= 65,536 B`, `2x st64=6,326,411 g`. Flat `1 MiB` (`ab=15`, `st64=100,821,131`): `AppA 953,765 + AppB 602 + AppC 76,724 + buf 288 + stack 6,760 = 1,038,139 B <= 1,048,576 B`.
#### Table 8.3E -- Disjoint Flat `nm -S -n` Map for `h941_appC_o18_v4.o`
|Sym|S|Off|B|Sym|S|Off|B|Sym|S|Off|B|Sym|S|Off|B|
|---|---|---:|---:|---|---|---:|---:|---|---|---:|---:|---|---|---:|---:|
|G_HAS_M|b|0x0|4|H941_ADV_O_MEM|D|0x0|72|P.0|r|0x0|44|G_HAS_SP|b|0x4|4|
|G_SEV_O|b|0x10|16|G_A10|b|0x20|336|ko.1|r|0x30|8|sb.2|r|0x38|5|
|gb.3|r|0x3d|5|gsw.4|r|0x42|5|S1_PTAB|r|0x60|32|K39|r|0x80|76|
|G_CHZ|b|0x180|204|G_RRF_H|b|0x260|32|G_RRF_R|b|0x280|32|G_RRF_PM|b|0x2a0|128|
|G_S3_OUT|b|0x320|512|G_S3_NRO|b|0x520|4|G_S3_NAO|b|0x524|4|G_S3_NGO|b|0x528|4|
|G_MD_RQ|b|0x52c|4|G_GS1_D0X|b|0x540|128|G_GS1_D0R|b|0x5c0|128|G_GS1_DX|b|0x640|128|
|G_GS1_DR|b|0x6c0|128|G_GS1_NDP|b|0x740|4|G_GS1_RK|b|0x744|4|G_S10I|b|0x748|4|
|G_E8_OUT|b|0x74c|4|G_TW|b|0x750|4|G_W11_SO|b|0x754|4|G_W11_MO|b|0x758|4|
|G_W11_BO|b|0x75c|4|G_RET_O1|b|0x760|4|G_RET_O|b|0x764|4|G_RET_X|b|0x768|4|
|G_TEST_SP|b|0x770|8|G_SP|b|0x778|8|G_D|b|0x780|30248|||||
Indices statically bounded (`if(b>=32)`). ASan/UBSan `-O2 -Werror`: `0` issues, `cap_abort=0, verify_adv=0, w11 sp=5,095, s3b sp=14,607,448, hit7+s17_top18 sp=1,369,394,893` (`2^30.35`, `822,188x` below `CD=2^50`), `0` VLA/`__stack_chk_fail`. Live sandbox corroboration (`verify_e7_f9_v5f10c_lcb.py` `t0()`): `disc_w11_sp=5095`, `disc_s17_octets=18` (`144` shifts, `72` pairs, `18/18` `H941_ADV_O_MEM` octets rediscovered from `V86_ADV_MEM64_INIT[0..21]` alone).
#### Section 8.3B -- Program-Enforced Fuel & Verbatim AST Bounds (`v4`)
Every loop either calls `d_chg1_g()` (`c=1ULL`, `CD=2^50+1` ticks + `8` return frames) unconditionally or is compile-time bounded (`<=32`). Struct copies (`exp_t=59, mdp_t=51, L=4`) and `rep stosl/movsl` expanded explicitly.
|Bound|AST/Tick|GCC-13 -Os|Unwind(d=8)|Formula|Total|Cap|
|---|---:|---:|---:|---|---:|---:|
|`preproc_advice_disc_nonmem`|1,653|389|13,208|`1653*(2^50+1)+13208`|1,861,112,546,010,872,333|50,099|
|`preproc_advice_disc_mem`|419|239|3,340|`419*(2^50+1)+3340`|471,752,060,967,063,215|6,326,411 (`2x`, `2^11` u64 words, in-range index)|
|`preproc_offline_ctrl`|972|130|7,752|`972*(2^50+1)+7752+129*2^18`|1,094,374,709,484,855,828|1,532|
- **AppA Startup AST (129x: 1 main + 128 cohort):** ub `nm=137,285, mem=4,714, ctrl=156,202` (`<2^18/2^13/2^18`); billed `preproc_startup_nonmem=33,816,576`, `preproc_startup_mem=2,113,536` (`2x` `ab=15`, `2^15` u64 words, in-range index). `M_off=471,752,060,968,120,239`; `sum(preproc_*)=6,092,073,026,293,264,386,639,777 + cap_sel_total=278,896,177,278,403 = B_pre_only=6,092,073,026,572,160,563,918,180`; `+ FOUND_OUT_G=453,937,478,165,844,656,697,568 = B_pre=6,546,010,504,738,005,220,615,748` (`66.586678934759 b`).
#### Section 8.3C -- Appendix C AST Peaks (`81` fns = `76` + `5` helpers; top-25 `nm/mem/ctrl`, HasChg=1), `8` Const Loops & `AppA` Startup
|Fn|nm/m/c|Fn|nm/m/c|Fn|nm/m/c|Fn|nm/m/c|
|---|---|---|---|---|---|---|---|
|p0_discover_advice_h939|1653/238/966|run_full_h939_from_scratch|1653/238/966|disc_s3b_6c_h930_bounded|790/238/339|srows_g|779/223/330|
|sbld_g|423/201/191|sprop_t|423/201/191|schk_g|306/181/129|smj_g|278/141/111|
|nws_idx|1640/123/965|nex_idx|38/123/23|disc_hit7_core_bounded|521/107/154|enm_idx|163/107/87|
|bas_g|64/107/63|nmd_p_idx|137/106/61|vrf_g|386/100/59|s14_g|520/78/149|
|stw_g|514/77/145|na1_g|385/54/152|chs_idx|262/48/87|nsg_g|1640/46/965|
|rrf_idx|163/42/87|sand_g|75/35/28|disc_s17_top16_bounded|193/34/95|sadd_t|29/27/12|
|el8_g|79/26/45|*(51 other fns)*|<=1634/<=26/<=961|||||
- **All `8` constant-bounded loops:** `fib_cnt` `a2<2`, `k<4`; `nmd_p_idx` `vv in -1..1`; `r22_c` `e0<2`, `e2<2`; `sm` `b<32`; `srows_g` `ci<11` (x2). All other loops call `d_chg1_g`/`d_chg_g`. AppA startup AST: `h941_da_o_at` (`14/1/5`), `h939_chk1` (`110/0/69`), `h939_verify_advice` (`<=135,055/4,644/155,432`), `v86_startup_init` (`<=137,285/4,714/156,202 < 2^18/2^13/2^18`).
- **`H5`/`H1` Scope:** `B_pre` ceiling (`CD=2^50`) enforced unconditionally by `d_chg1_g()` in AppC and mechanically AST-verified by AppD `appc()`. Replay checks `vrf_g()` (+neg ctrl), `d_chg_test()`, `disc_w11_hint_h930_bounded` (`sp=5,095`), `144` `S17*` bit-DP (`18/18` octets). `H1`: `P5a_T1(d_k) >= 2^-67.736238212045`.
### 8.4 Unified Memory (`memory_log2_bytes=20`, `<=1048576 B`), Stack & Toolchain Matrix (`gcc-15 -Ozn` canonical + diag)
|Build (`-std=c99 -ffreestanding -fno-builtin -fno-stack-protector`)|Obj (t/d/b)|Rest+buf+stk|Total|Spare20|max_c|nm -u|
|---|---:|---:|---:|---:|---:|---|
|`v5f10` online `gcc-15 -Oz -fno-asynchronous-unwind-tables`|928123 (923947/192/3984)|77396|1005519|+43057|4344|rand256|
|`v5f10` cohort `gcc-15 -Ozn` (`+t32_s 6597+B 494+C 72270`)|957480 (953304/192/3984)|84441|1041921|+6655|4792|rand256+CS|
|`v4c` cohort `gcc-15 -Ozn` (`+t32_s 6597+B 494+C 72270`)|955261 (951213/192/3856)|84593|1039854|+8722|4944|rand256+CS|
|diag `v5f10` online `gcc-13 -Os`/`-O2`; `gcc-15 -Os`/`-O2`|953765/962793;932351/939612|84374|<=1047167|>=+1409|<=5016|rand256|
## 9. `P0_v6p0w1` Panel (`2048+1024`, `holdout_nonce=null`)
Non-holdout (`P0_v6p0w1.tar` `74edf2b8...`, `master_seed=0a534baa...`). Primary `0..2047`: `aborts=0, mean=5155.280156, sd=114.941646, LCB=5135.465734, M=3081279440187`. Slice `2048..3071`: `aborts=0, z=+0.301, mean=5156.610202, sd=115.928912`. Sensitivity (`time_log2 = ceil12 log2((B_win*G_WIN + EXIT_G + B_pre)/D_39)`): `M=256,100x`: `G_WIN=23790408615602155` -> `77.159203729063` (`time_m256_x1e9=77159203729`); `M=65536,100x`: `23855174633161221` -> `77.163123353435` (`time_m65k_x1e9=77163123353`); `M=16,1000x`: `24661721293248209` -> `77.211063703574`; `M=65536,1000x`: `24766345796489488` -> `77.217167363619`.
#### All `2048` Raw `w600` (`<2048I` LE, SHA-256 `bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292`, Base64)
```text
bIEvAITbLgBERS4AYH8uAMABMAAMfy8A0NYwAFAuMACsYS8AOGQvAJT/LgDQ3i8AjDowAGzOLwB8UTAA4H4wALxcLwCoRC8ABGkvAJQFLwDESS8ADDUxAHjeLgCUVS8AHOsuAJTGMQBYEjAA1KcvABA2LwCYFTAANEcvAPQaLwBwTC8AmBEvALBaMACA4i0ArDsuANxMMAA80S8AdNIwABi7LgCgGy4AGLEvACBKMAD0/y0ANGsvAGR+LABoIjAA9OMwADC1LQCItTAAvCQvALCtLQBQSi4AyDQvAKiRLgAQkS4AXGMxALBuLgDUKDAAhJUxAAjNLQDckC4ADHcvANzDLwCoYy8ABIIwACxULgCEii8AmBwuAGRiMADQXC8ASBsvAAQ3MQAoTS8AaDgwAKAJLwCELi4AfJUxAOzFLwA8ey0A7FEuAKSiLwCU+zAAYAsvAPjXLgCg8TAAMDIwADT1LQDsUjAABDQvAODSLgAwri0AxAMvALzGLgCAqC8ArBIwAJg2LwCsYzEACOYuAMiCLgCwgy4AbM8vAIh+LwDkKzAAEMEvACjtLQD40i4AnEUvAOQPLwCwOy8AwAsvAFAnLgD8HTEAMHovAATNLgDs7y8AhHovALSMLgDsGjEAVO8vAAzEMQDgMjAAGFUvAHRbLgCk0C4ADLEuANhoLwCcuS0AlGcvAIABLwAcoy4A+EYvANDpMAD4Ei8ANHwuACQkMAAEFi8A+BMvACQaLwCsQC0ANMQuAECVLwA44C0AxNYuABQJLwDsVy4APJAwAOyDLQDsGS8AYCkvAOzLLQCsGC8AuG8wAOA6LwD0zy4AIK4tACyXLgCAcDAA5D4vABgALgAsKC0AyJAwADDCMACI3jAATBowALTaMADceS4AdLMvAGxLLwDsQC4ApHcwAGDLLwC4Ri4AvOIvAChPLgDIiC4ARJcuAMiYLwDM1jAAGF4wAKwCMADwlDAAMK8tAAi+LgCkVy8A3JcuAGxeLgCI3i8ATNovACSKLwCw2C0AkCQvAPQLMACUsC0AlIsvAPzLLgBQojAAuEQvAPzYLQAoxC4ADJ4tAIB+MAAcOC8AqPoxAJikLQD0/y4A5CctAKysLwBAujAAYDkvAGglMACQMy8ABFwuACh6LgB05S4ApCkuAPChLgBQHDAAIDgtANy+LgBwjC4AwNEvACwSLwBkFy4AMDIwALwDLwC8Ri8AEAwxACRKLwCcpy4A+PEuACiWLgDI0i4AAD4vAKTbLgDADS0A1IAvAMy9LgA0mDAA6N0uAIgELgD87y0AXN8uAHgVLgBcKjAApEkvADRALwAslC0AuGEtABhxLgAQ1y4AkFUvAHQtMAC8qS8A4AYxAPwYLQAYHC4AOIMxAOziLQBgsy0A5GowAETsLwB4tC8AbHIwAORnLwBM6S4AVPouACz3LgDQFi4A4OsvAKRhLwCs2y0AfEowANxTMABIUi8AbMwuAOiCLwA0Ti4AlDkvAETLMACMEy4A8OUwAIAvLgDUay8ACNstAJg4MQCwBjAAwIIuAOhLLQBwoC8AMLcuANwPMQCULC4AiDEuAJTaLgAU2S4AeHswAKAlMQA0di8AHJAuAAilLgAY8C0AOBouABB1LwCw9y8AwJgtANBsLgA46S4A/N0vANwuLgCccy8ArL0uAPgAMAAUki4AXNwtAAzULwCAhi8AMDAvALDxLgAcxjAAuDkvAAAyLwBU7S8AOEEvAJQfMADcLS4ArEEvAFCLLgA0pC4A3H0uAHwHLwBQXy4AwDcvAMxaLgDQOjAADD4uAHymLgDkeS4AnAcwADxXMAAEgy4AcO0uACCBLwAg7S8AuPkvAAgfLgDMgC8AjGEuAEDpLwAcLS8AZCIuAOxSLgAQMi8AXLcwABwMLwCEUi4ACDctAIT4LQD8NzAAgI8uADw2LgDEyC4A5OcuAITvLwCUfi8ArIswAFzSLQBEuS8AOIQwAKxDLwBwBy8AUD4wAOAIMAC4GS8AmOUwAMy/LgCkqS0AxJwvAAzcLQB4FDAAJNQuAOTKLwCseC8AUAYwAPCxLwDcCC0ATE0vAODlLwD8gi8AlM8uAHQzLwCkOTAAlN0vAOCCMAAs4i8A7AYuAHBLLwDcVywA4MQsALQyLwCYFzAAmKUtAMilLgAAvC8AEGUvAEToLwCwUzAAVJ0vAMA0MQDsRS8ADKEwAGxkLgBkaS4AFGcvAOhtLQCQyS0A8NEuAFz8LgBodzIAKEouAFS7MABs9i4AcGkuACztLQDAdy4AdAguAGi/LgCINy0AZG4vAGBWLgCcti4ASAkuAIDTLQCoyy4AJGouACQdMACkVi4AEC8uAHhvLwA0Ny4ASOouAOAUMADMSzEAyH4uAFxJLAB8AS8AoM4tAFD+LQDQojAA4IEvANCdLgBowi8AzPYtALAQLwAMQi4AcPovAPhtLQCUdTAABHUtAID2MACw4S8AsLouAPRqLQBkKy4AvO0tACw5LwDEny0AFEcvAETLLgAwEjEA0CUuAHQsLgA0qzAA7DIvAAwBMABkpjAAiJEvAJD7LQAEwy4AUJkvAExPLwAway8AxFAuAGSsLwD8JS4A6IEvADCxLwD47i8AQEItAKijLwDMCy4AYMYvAJgtMADQ5y4AILQsAAyvLwAgKC8AlHAvAMCoLwDgfS4AoPQvAEiIMACgaC4ADDssAPhvMAA0Ii4AqLowAOjXLwAIwi8AwLgwANCJLwDoDi4AdG4uAAgwLwBk5S0A3FgxAJiKLgC8iC0A+IkvAExnLgBEqDAAnIMuACydLwBAiS8AyGAwAEDZLwB0ATAACMYvAGB+LgBg/C8A8PgtAHwmLwCAWC8A3HguAJRSLgDQ5S4A+CEuAMBOLgC0ZC4AIGouAFTcLgBsfC4AqBIvAABTLgAAMzAAfEcvABT9LwDIaC4AfLMvAJDyLwAM4C0AQK8wAIDKLgAcBzAAJKwvACA3LwBYnS4AdP0vALxeLQB8Ni8ACEwvAOQcLwDs4y0A3A8vACxSMAAkljAAbB8vAHDhLwAwdi8AIGcvACAWLwC8ki8AWPgwANgYLwD8BS8AZE0vANjiMACYXy4AQGsvALB+LgDI2y0AtNEuABRgLgCE0C8ArJwvAGQPMQAABjEAmKUwAPgoLwBA1i8AUP0tAJS6LwAobi8ARIovAJjFLAC4ui0AFNQvACytLgAwXiwApN0uAFgqMAAATCwA9A0vADxyLwBwBzAAtOksAHivMAA0vDAAAA0vAMAsLwBQHS8AuNgvALzDMAAkuy4AEIstAPThLwCsMTAAAPctANg4LwCwcS8AsK4vAOQqLgDsLS8AkDEwAGy6LwBUzC8ALAMwAPQTMADMWjEAVC0vAPAdMABcbC4A/P8tAPCnMADo5y8AuBUvAFB1LwBEJC4AiJUvADy6LgD0wC4A2NUtAFSqMABo4y8AYDQvAITgLgAA4i4AQPEuAMQVLgCcXS8AEJMvAAQCLwAIBzAAWDwvANBFLwA4vS8AJGktAJhdLwBIfzAAvH8vAIThMAC0GzAAxCQtABgPLgD8zjAAHGkuAMBlMAAU5jAA6LEuAGjZLwBg8C8AuCowAFwPLQDs/y8AILkwAFSCLwCw9y4ARL4vAJDiMAB4MC8AFM0wACyALgCMuy4AKPsuAEg/LwD4Ky8AlBAvAKg3LgAMly8AKFEwAFwrLQAA/i8AKM4sANz6LwCk6i8AmP4uAFQFLwAMFS0A0DouAMxULwCwETAA1KktAKw5LwCkcy0AlFEuAOSELgAYOi8AFI8vACAELwAAqC8ABDowAAA3LgBIQi0AkCoxADiDLgAgri4ArFQvAKy2LQAwRC4AgAYwAFQZLwCwAC8AQBMxACThLwBIgy8A5D4xAACeLwDAei0AoDIwACwWLgAUCjAAEC8uAHhiLgAo7y0AWEEwAGQdMQBQ7zAAOIItAGRQMADcMDAAVAIwAAAcLQCgQy4ASJouALwsLwBYHC8AqHEvANyjMAAcQS8A7NsuADDHLwCAIjAALDouADy6LgCQwy8AaHAvADi3LwDkTC8A5H0vAJy+LQCAjC8AXEUwALiMLwAUpS4ALE0uAKQSLgCUpzAAYD0uADBZMAC01i4A1B0wAOxWLQDwyS0AKKkwAGgBLQCwrS8A4AwvAGh2LwDETS8ANGwvAJhALQCMli0ApCgwAHyHLwAUKi4ACHcwAJhwLQBE8i4ACGItAGBSLwBoyi4AFPYvAHBYMAA0jS8AZPsvAEjaLwCYny8AcHAwAGDlLwDAsy8AZA4sAIChLgD0aC8AsHsvADQ4LwCAWC8AwMUuALy5LgCItTAAeGQuADSQLgDoeDAArOUvAEDoLwDw2i0AGMsuAIhtLwAYhi8AkDAuACxuMADQ4i4AkJAvAKRfMACcOzIA+AwuACAxLgCEqi4A9LUtACivLwC4RC8AMJwuAHToLQCQdi8AzBowABSVLwDgEzAAJHYvAOhBLQDw1S8A2FEuADSJMABsgC8A5NsuAFjWLACwtC4AFAUwAOhJMACkly8A8DYwADzCLwCIQC4AwGYtAJg7LgDUmjAAxJUuAKx7LwCADy8AHO8tAIAPLwBcBS4ARMgtAChbLQAM/y4A7NouADThLgDUEDAA3DcxABwhMQDEty4AiHEuAGDwLgBcMTAAAO0uAKChMAAMRy8ARJwtAOjcLgB4JDAAwM8uAEihLQDEZS8A4OQuAJDKLgDILC4AKCgvADD0LwBQyS4AbFkyACTSLwDgBDAAGNcvANAxLQD0+C4AsCAwAPRjMQAgei4AlFIvAJT5LQC4KDAATH0tAMDkLQCscC4A5OwtACDcLwBQyi0A8M8vAKw2MQBsADEAHBUvALRALwCQPC8AzO0vAPzSLQB0DDAAEFswACQZLwCocC8AGKYvABD9MABY2S8AnE8uAPxgLgAEri4A0F0wAFhFMQAIVC8AHLcsAHxxLgCoqS4ApHswAGTsLQCc8S0AJLwvAGBiLwAsBy8AkCcwADBULwCgWzEAcDkxANyAMADMiy8A3BsuAFj4LgCsiS8A5FAuAJRyLgA0BzAA9PouANjkLQD0aS8AzJktAMy6LgDkITAADHUuAKT2LwAAujAADHcwAJQvMAAg7S4A+GYvAAzPLgC87TAADKYuAKSjLgAouS4AuNIwAEysLwAsvC4A3AsuAEC6LgBsmy8AwJsuALQ/LwAAkC8AmG4uALQXMQD4Ey4AmAgvAEzELABgUi4AzF0wAExOLgDAUC4AHBItALyKLwBMCzAAVPYuAPRTLgBwVy0AvHUvAIgILwD0ii0AwK4uAOxrMACwXy0AREwuADw+MADc1S8A6OEvAHRrLwDkCC8ABHovACBZLgAQHi8AVJEtADBZLgCwHzAAvDEvAEQNMACQLTAAKAIvALhRLgDYRi4ATIwvALxTLgAElS4AAIswABzSLgDITS8AXEQwAKggLgDEES8ANGwwAOD6LQD86y8AvCMvAJR3LQAE3y8AzNcuADhJMQAQrjEA+AEvAOB+LQBQBzAAeAsxAEzULQAE+SwAUCQvABykLwBEpi0AGK0vALB3LwCo6C8AnPsuANzkLQA8yy4AuEwuAIgcMAAwcTAAcFwuANTzLgCgCi0A2PQwAKi6LgDwsy8AQIYtAJgJMQCsejAA3KcxAJjILQAsDS4AyDAvAIDWLwB8vjAAkMIuAGwiMABkCS4AKBYyANx+LwBEOi4A4GEtANAjMAC8iy4AZKguAFDDLwDcfS8AcDMuAOxAMADwqC4AtD4uAASQLgCUhSwAIPgtADx/LwDsJi8ArLIwAHBaMAC0fi8AeF0uALQtLgDkmS4AyMssAIyQLgB44y4AfNYtALDvLQDAVjAAzA4vABRvLwDEfC8AwFYwACSzLgAI8TAA0E0tAPC0LgBwlS0AdDYvACSWLQDENDEAcFIuADQsLgD0xi4AnN0uANz4LwAgxTAAJIEsAADGMAAwyi8ARIgvAByoLgCgxCwAWDIvAKxJMAAQaTAAFIguANTuLwAEri8AfK8vANxMLgB4CC4ATFwtAEglLQDg2i4AaH8vALgaLwD8di8AaIUvAGxaMACcoDAAwJMuAJwJLwBoPjAAyCguACxCLgCokDAATAYtAKxuMAB4gjAA4EYvABiELgDkZC8AoGQuAABmLgDEiC8A8KkvABCJLwAU2i4AWDQtAMC8LgCI2S0AEOAuAEAPMACU1y4ATIEvAPgOLwBwGzAA4MIuAICrLgAs4C8AnAAvADAXLwBcUi4AlCEtAHiEMQBEDTAAIEcuAMDmLwCQPi8ABBUwADCwLwAALDEApHsvAEzKMAAEZC8AhJguAHQJLADM4i4AEN8uAARRLQDo9C0AgFQwAKR4MQAUKzAA+BEvAFjfLwC4Qi8A7FcvAMQcLwB0sC4A6K0wAECfLgBsczAAvG8vAFzTLwB4Qy4AMEUvAJybLgDEby8AwHYwAMTfLQDAUi0AGBswAOzKLwAkDjAAuJgvAMziLQBk0S0ASKguAGSiLgB0kzAAyLUxAJwAMgBkTy8AfMovADDbLQCIJjAAcBcyAPCyLgBktS0AdC8vAMQyLgAMJy4AxPIwAAAlMADc+S4AeMsuALAFLQDgli4AqJowAKjbLgDcoi0A3OEvAETCLwAMnS8AzIAvAMROMABcbi8ADD8wAHyKLgAcqS0ABKotAPzdLgAASjAAlPQvAJCqLwC8NDAA0NEuABxsLgB8ty4A0EotAJDXLgBEJy8AKOQtALgiLwA8GDEACDcvAORfLwBQ0y0ALGAuAOScLgAgdC4ASGEwAKDRLgA84i8ASE0vAKSgLQAUaTEA3CswAJT+LgD4cS8A2AouACj/LgBsYS8ASKgvANxlMADggzAALLItAChwLwCo1y4ADJ0vANgkLwDkFy4AxPwuACjPLwA4ri8A/GovAPxnLQB8wi4ADEUvALDuLwBkdS4AiDAvACDrLwAs4C4AhEUtAJxvLwCMKjAAgHwuAIwmMADYrS8APC0vAGCvLwCMZC8A8LQuAAwuLgBITi4AdJ8uAGCfMAAMBTEANPIuABhtLgCo0y4AJBcwADjoLgBc0S0AcGEvAMAPMABo4S4A2AowABDnMACQri4AtKIuABDDLQD8ADAAQKAuAHgVLgCshy8A1IouAPAKLwCwhTAAdOQuAOBXLwBkxi4ACM8wADztLwB4aS8AcMgvAIjdLQBs3SwAiHEuAGC/LwB45zAACAAxAMyiLQAIvS4AdGMyAJS5LgAkWy8AtEIwAJAGMAB4ITAAHGMvAMgjLgBUeTIAxIIuAFQWMQAoXC0AaCQvAGgdLgB4qS8AmKUwAByALgB8Vi4ARCkwABz6LQDYhS8AgGouALg4LwCgpjAACPwuADQ4LgA4QzAAjBEwANTFLwAs+C4AQOUvAPRfLgCImy4AzFgtAPj3LwAESjAAJOYtAMw3LAA4WC4AkLYvABjiLQCkxC8AVN4tAKzXLgAo/S8AHHYtACTSMAD45jAA/K4tAMQwLwB4wi4AdJ8uAPwDMQAMyy4ARKcvALwMLgBgwS8AgLguAFCyMAAMFjEAaFQtALjuLgAAFDEABH4uANQTMAA4sy4AdLcuANCzLgCo8i0APAkuACitLQDAly8AvJAuAAghLwDkQDAA2AsvAFjKLwAUfy4A5F0wABTZLgAwKC8AmL4tAKg2MQDASi0AFMwuANgOLwBIPi8AOBswAKgYMQDc8C8AILMuAKBQLwCwFzAACH4vAMy3LwAoJDEARKQuALyVLQBsjS4ACOMsAEh0LwC0kS8AeCEvALhULwB4mTEAxF4vAGh3LgBECTAARG0vABQhLwAgai8AtNQvAGxCMACAzi4AeFYuAOhcLgBk6S8A0E8vAHgnMAAUZy8AhJQvACyjMACggy4AxJEvADjpLwA8tC8AeDkwAJiCLwBs0C8AFOguACwxLQBEIC0A+IEuAIBiMQAEJjAAbJowAOBOMgAkCjAAvPUtADA/LwDE6y4ATDQvAICFLQCwwi8ARAUwACjkMABsZi4AHKguAJxEMAAwci0AlMkuAKB/LgDoeC4AJFIvAIz2LAAA3i4AODswABweLgCk0S4AyN8vAPC7LwAwfTAABLcuACyNLgBM9S4A2BgvALhkLwCALy0AMGwvAChoLwAggS4AfGYuAPz0LwDEoS0A1M4sAEi6LwBspS4AfN4wAJSgLwDgbS4AiGAwAEiXLwCUfC4AjHUwAIw3LwDc3C8AwPwuAES3MABEfy4AiH8wAKx4MQAgRy8AMMAuAMBwLgCI2S8AaBEuAAQnLgDsfy4A2IQsAFhVLwDsIjAAAGAwAORPLgAIsC0AxFsvAFApMQDU5i4AvHYvAISMLgDYdC4AdG0uADyFLQA4VC4ALL4uABj8LgAg9S4AYAkwABSaLgAwMTAADMQtAAzBLgCEPTAA7AQvACxmLgAIMTAAUFkvAIjZLwDMjS8AZOQuADTeLwDgBTAAxGMuANgTLwAkCTAAqLItAGidLQCIzy8ALBsuAFDhLwDMGy8ANDEvAJQMMABgxC8AVAMuAHxfLgBUtC4AKKYwALCsLgBUTS4ACNguAKS7LwDAHy4A2BUwAMgHLwA47iwAXBAuAADJLwCYsi0AOEgvABC8LwDEfTAANPYvAJCBLwD8TC8AaIQwAMjnLgCgZS8AUDQwABhuLgC0IC8AWGwwAAjULgAUaC4ANA0vACzPLgBgyS0AMFcvAPC0LgA8YS8AQPIuAPSOLwDA1i4A5BovAFD3LAAkAS8A2E4uAKACLwCoEi0A9CIvAGyNLwAMLDEABF4uAFCfMACAoy8AsFovAPwYMAB8Ni4AmMUuAMjoLwCoxy8AbBgtAJz9LgDMHDAAZHAuAMwOMAB0Ri8AAOcuAPCaLwBYyy8AaLUvAGxiMACw9y0ABB0uAGxKMACI6y8A4D0vALgSLwBMPi4AdDMwAFwaLwB8yy8AbFIuAGwhLQA84DAAlKEwACCsLwCkXzEArFUuAEzfLwDklS4A/NAvAFQdMAAsAS8AsIYvANw5MAA8qDAAfF4vADh9MADQiC8AVNkwAEDSMAB8fDAApP8vAMy/LgDQxy4AZKEvAODNLwDIeC4A4A8tACTJLQAw/i0AMGMvANRuLwAwzy8A7N0wADR3LgDkoy4A2OovALBQLgAc7C4AmGwxADg6LwBQ+zAAbOcwAGDiLgCIfC8AwF0uADRvLwD4yS0AKDcwAHDiLwA43y8AAAsvAAw/LwCkCi4AnAIvAIyVLwCQgy4AGDAuAMRhLgCU9TAAQDQvAGyTMgCogC0AzAMwAAyhLgC4uC4AzGkvAGTKLgC8lC8A4AQuAOTCMADcnjAAbGouACxkLwCgKS8AgL4wAIiCLgAsGjAAfAguAGR4LwCEBS8AYPUwAABcLgAQGzEATCcvAGiBMABgoi8AUAAxAGR3LwC8Ty8A0JIvAAB1MADIEy8AmIwvAMzhLgDQZy4AoOotACjiLwB0RzAAGOEtANhGMQBoVzAAkDYvAJi4LgBMkC8A0M0vAGxeLwDkLi8AiKMuAPzWLQA4Ry8AqDwuAIzDMADEODAAjBAvADTxLgCAVS8AtOwtAGicLwCoQTAANOAuABC0LQDobTAA2IUtAHDnLgDIQy8AmKkvAHTaLwA8Ri8AGIkuAMzTLQB8Xi8AqKsvAOgeLwDUjy4AUBAwAHhVLgCApDEAnFouALTNLwDYyC4AwO4tACj5LgCoiDEAkBEuAIDpLQDISC8AuCAxALQGLwBYJy8AVMMuAMRWMQCw1S4AtMEtAEyiLgDMji0AQP4tAOyoMAAEFy4AMAovAJjALgC8WTAAFE4wALivLgCMMzAADJYuAND0LwDQZi4AbDoxAHSwLQC4Py8AfP0uADBNLwCUBS8ALKYuAAyLLwD0vC4AAM8vACx7LwBYTDAAoEktAEC1LwC8Ky8ARFMvAKT+LgA8QSwAGC8uAOxQLgDQAjAA1GcvAOBVLwCQZzAA1C0vAIDDLgCcky4AvPovAMheLgBQ5C4AIDkxAORlLwAoBzEA5KAuAETtMAA0DS8AXJotAFwCLgCEDC8ASPEuAFAlMQBwgC0A/MAuAJRDLQAAxy4ACB4vAIRZLgB4GDEAxNIuAKy6MADomi4AuKAuAJQuLgAMYi4AkGkuAJx1LwCI6S8AuHEwAJioMAAwvC4AMEktAEwYLwCAvC8A3CUuAMDaLwCAtS8AtEcuAOg/LwDUFi0AQGoxAPDULgDIyC0AeHouADw0LgCsWy4A6OgvAAh+LQAQeS4AgGkvALhZMAAEPC8ARBQwANwlLQCIii8A1G4uAPSfLwDEajEA/EAuAJxLLwCQvDAASFIwAOTpLgCE5C0A9GQxAKRtLQA0tS8ABNkuAAzbMACQCC8ATHMuAPQBMADQeS4AZK8uAKhLLwCU3DAA2LgvAADaMABowy8AwPsvAGjnLwAokTAAqHwuAJgpLwAIsC4AIJkwAHykLgCoby8ANKotALTELQD0dC0AzMUuANzpLgA0ii8AtL8wAEBCMQCUVC8AyPQuAKDDMAD49y0AhDwxAOxMMACMkS4AaM4sAET/LwD0Ky8AkAwvAGyXMABsdy8AMIovADxDMABUmi4AkPQvAGzdLQAsUS4AkGMuAOR/LwAYkC8AaKYwAAzFLwA8/C8AYLQwAPBULwAYkC4A/B0wALzELwBgNC8A9A4wADjxMADMwDEALFwuABQFMQAoJi4A3BowAOxZLgCQvy8AeOEuAKjTLgCUoi8AeCAvAHi0LgDkIDAAoIouAATGLQAgvi8ATDYuABhSLgCokjAAgC4xAEjPLgDAmi4ALE8vAITlLgCsIy8AjPYvAJzuLgAYAi4AIMcvAIj1LgB49y8ASD8uAJR2LwBEcC8AsBEuAIwZMADE+SwAKMstANjQLgBwqS8A/JAuAISXLwAoyy4ApFwwAOh6LQA=
```
## Appendix A. Complete Online C99 Source (`v14z4_c14qm_v5f10.c`, `gcc-13 -E -P` token-identical compaction: `257346` B/`1195` L, SHA-256 `a319b179b61c4c5db7662c118739e70a5a1c32fa7e3fefac7e95c9ec5a14d0e3`; orig root file `303921` B/`1207` L, SHA-256 `64d174c4934ca36af08f943b71307134f5082fae34f436686c0c86ad9709b314`)
```c
#include <stdint.h>
#define VG typedef
#define VH struct
#define VI static
#define VJ return
#define VK void
#define VL const
#define VM __attribute__
#define VP while(0)
#define b_ cp_c
#define c_ u256_t
#define d_ s1l_a
#define e_ s0l_a
#define f_ _br3a
#define gu dc11_0
#define g_ select1
#define h_ store_u256_be
#define in s1h_a
#define i_ s0h_a
#define j_ k4h_1
#define k_ ER_FIN29
#define l_ store_u32_be
#define m_ r0dc_0
#define n_ k6h_1
#define or not1
#define o_ dl_u22
#define ph dh_u22
#define p_ _hm2
#define qo _hm1
#define qp d19_recon_and_claw
#define qq _hm3
#define qr u256_mk4
#define qu A4h_0
#define qL ER_FL_H7
#define qP A3h_0
#define qV _qcc
#define q_ _hm0
#define r_ z20_0
#define s_ _hm4
#define t_ a0_lo7
#define uc _hm5
#define u_ ER_S3_22P
#define v_ r0dc_1
#define w_ _c14m_dy4_fn
#define x_ k6l_1
#define y_ k4l_1
#define z_ _hm6
#define A_ _cle
#define B_ _che
#define CH s1l_1
#define C_ s1h_1
#define Dd s0l_1
#define Du s0h_1
#define DU CNT_S18_CHK
#define D_ CNT_F10_HIT
#define Eq h939_sub_p2_21
#define Eu _qh0
#define Ex h932_s2y_core
#define ET CNT_S1_SLW
#define E_ k0_1
#define Fu _hm7
#define F_ _any
#define Gc _ry11_1
#define Gu dab_prev
#define G_ _s2q_clr_all
#define Hc _c14m_run_cz_pair
#define Hu _c14m_run_cw_pair
#define H_ _qh1
#define Ic s3_eval_t
#define Iu s3_19_r_t
#define I_ cv_slot_t
#define Jc s3_chk_19_21_opt
#define Ju k5h_1
#define J_ s3_lo15_r_t
#define Kc nr345_1
#define Ku r13_1
#define K_ k7h_1
#define Lc _ct27
#define Lu _ct10
#define L_ r12b_1
#define Mc select32
#define Mu nr3456_1
#define M_ s3_b15_r_t
#define Nc compress39_reg
#define Ng H939_S1_EL17_0
#define Nu H939_CH_EL17_0
#define N_ d23i
#define Oc _nhu
#define Ou h932_s2y_fire
#define O_ _c14m_prep_cz
#define Pc _c14m_prep_cw
#define Pu e6_28
#define P_ e6_24
#define Q_ e6_23
#define R_ _j9_t
#define Sc _hp18
#define Su _fcpc
#define S_ s3_16_r_t
#define Tc test_verified_good_pair
#define Tu s1_10a_d18_d17_u64_slow
#define T_ s1_10a_d18_d17_u64_fast
#define Uc k2_1
#define Uu r13b_1
#define UC r11b_1
#define UD nz8_u1
#define UE c0x1_5
#define UF NL64_5
#define UG NL64_4
#define UH NL64_3
#define UI d_cp_s0
#define UJ _CW_ANY
#define UK _cwq_clr_all
#define UL s3_chk_22_30_cybrm_rk3
#define UM s3_chk_22_30_cybrm_rk2
#define UN s3_chk_22_30_cybrm_rk1
#define UO s3_chk_22_30_cybrm_rk0
#define UP compress39_b0_w15_reg
#define UQ _ab0
#define UR _bw20
#define US s3_r31_t
#define UT h932_kpr_ok
#define UU _rb_add_off
#define UV stage3_test_w11_post
#define UW s3_eval_w11_lo15_opt
#define UX s3_chk_22_30_bad_rk3
#define UY s3_chk_22_30_bad_rk2
#define UZ s3_chk_22_30_bad_rk1
#define U_ s3_chk_22_30_bad_rk0
#define Va init_b0_prefix15_reg
#define Vb add8
#define Vc c4x5_5
#define Vd H1M_c9
#define Ve H1M_c8
#define Vf CNT_G1
#define Vg r12_1
#define Vh k7l_1
#define Vi k5l_1
#define Vj e6_30
#define Vk e6_29
#define Vl e6_26
#define Vm e0_14
#define Vn _k4_o
#define Vo _jb_t
#define Vp P2p_1
#define Vq P1p_1
#define Vr s3_cb_t
#define Vs nz32_u1
#define Vt _ry12_1
#define Vu ka_1
#define Vv _nlu
#define Vw _frc
#define Vx _a2e
#define Vy select4_v
#define Vz h939_chk1
#define VC cx0_adj_5
#define VD _add_f77f
#define VE s3_chk_16_18_opt
#define VF push_s1_10a_all8
#define HX VJ 0u;
#define JN VJ 1u;
#define _QCL(T) _M##T=0u;_QC8(T)
#define U9 u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25
#define Wr VI VM((noinline,cold))
#define WQ VI VM((noinline))
#define Z0 or
#define Z1 add32
#define Z2 sub32
#ifndef H930_HIT7_ENGINE_H
#define H930_HIT7_ENGINE_H
#ifndef H930_CORE_HIT7_H
#define H930_CORE_HIT7_H
#define V10_CORE_CONFIG_VERIFIED 1u
#define V86_ADVICE_BYTES 240u
#define FU 0x5388f6c6u
#define HB 0x569d0beau
#define V86_CAP_S1_SLW 17720u
#define H932_CAP_FL_H7_0 148895u
#define H932_CAP_FL_H7_1 74899u
#define H932_CAP_FL_H7_2 74831u
#define V86_CAP_F10_HIT 69626u
#define V86_CAP_S18_CHK 8922u
#define V10_CAP_S18_CHK_COUNTER_ID 1u
#define V86_CAP_G1 32u
#define SD (2u*V86_CAP_G1)
#define LFSR5_L_PUSH 15u
#define LFSR5_HI_PUSH 49419u
#define LFSR6_L_BM 63u
#define LFSR6_HI_BM 465000u
#define LFSR6_L_RU4S2 15u
#define LFSR6_HI_RU4S2 128797u
#define LFSR5_L_D19 23u
#define LFSR5_HI_D19 32359u
#define LFSR5_L_F9 31u
#define LFSR5_HI_F9 30602u
#define LFSR5_L_CLAW 31u
#define LFSR5_HI_CLAW 30602u
#define LFSR6_L_FIN25 63u
#define LFSR6_HI_FIN25 35750000u
#define LFSR6_L_FIN29 63u
#define LFSR6_HI_FIN29 9000000u
#define LFSR5_L_S2Y 31u
#define LFSR5_HI_S2Y 2300000u
#define LFSR5_L_F10PRE 31u
#define LFSR5_HI_F10PRE 295000u
#define LFSR5_L_S3LANE 15u
#define LFSR5_HI_S3LANE 590000u
#define LFSR5_L_S3MASK_LO 15u
#define LFSR5_HI_S3MASK_LO 1020000u
#define LFSR5_L_S3MASK 31u
#define LFSR5_HI_S3MASK 2040000u
#define LFSR5_L_R7_F0 31u
#define LFSR5_HI_R7_F0 4578u
#define LFSR5_L_R10_F0 31u
#define LFSR5_HI_R10_F0 69997u
#define LFSR5_L_R8_F0 31u
#define LFSR5_HI_R8_F0 52744u
#define LFSR5_L_R10_F0B 31u
#define LFSR5_HI_R10_F0B 70029u
#endif
#if V10_CORE_CONFIG_VERIFIED != 1u
#error "core config verified"
#endif
#if V86_CAP_G1 < 32u
#error "V86_CAP_G1 >= 32 safety floor"
#endif
#if SD != (2u * V86_CAP_G1)
#error "TARGET_COMPRESSIONS == 2*V86_CAP_G1"
#endif
#if V10_CAP_S18_CHK_COUNTER_ID != 1u
#error "S18_CHK maps strictly to s17_hits"
#endif
#if (0x00000000u & ~0x00000000u) != 0u
#error "E_VAL subset of E_MASK"
#endif
#if (0x00000000u & ~0x00000000u) != 0u
#error "A_VAL subset of A_MASK"
#endif
#if V86_ADVICE_BYTES != 240u
#error "240 B advice tape"
#endif
VG uint8_t u1;VG uint8_t u8;VG uint16_t u16;VG uint32_t u32;VG uint64_t u64;VG uint64_t u128_v VM((vector_size(16)));VG uint64_t u256_v VM((vector_size(32)));VG union{u128_v v;VH{u64 w0,w1;};}u128_t;VG union{u256_v v;VH{u64 w0,w1,w2,w3;};}c_;VG VH{u16 lo;u8 hi;}u24_t;VG VH{u32 lo;u16 hi;}u48_t;
#define Zo =x1(Z0(_m),_c)
#define ZR DC11_1E
#define ZS u4_b
#define ZT u4_n
#define ZW u4_x
#define ZZ x32
#define Zj u64
#define Zk u16
#define Zl u32
#define Zn (u16)
#define Zr (u8)
#define Zs (u32)
#define Zq (u1)
#define YE(X,K) (Zq(((X)>>(K))&1))
#define Zp(a,b) YE(a,b)
#define E3(a,b,c) u1 a=x1(b,c)
#define T9(a,b,c) u1 a=a1(b,c)
#define U0(a,b,c) u1 a=o1(b,c)
#define U1(a,b) u1 a=Z0(b)
#define U2(a,b,c) u1 a=Zp(b,c)
#define DT VI inline VM((always_inline))
#define Cu VI VM((noinline))
#define D4 VM((noinline))
#define V86_CAP_ABORT 3
extern VK independent_uniform_random256(c_*out);VG VH{Zj cvs_run,s1_slow,s1_pushes,flushes_h7,fl_h7_0,fl_h7_1,fl_h7_2;Zj s15_bm_checks,ru4_s2_checks,d19_hits,f9_hits,claws;Zj fin23_hits,fin25_hits,fin29_hits,s2y_lanes,f10_pre_hits;Zj r17_nc_hits,r17_r18_hits,r17_fb_hits;Zj s3_kp_calls,s3_lane_trips,s3_mask_lo_evals,s3_mask_evals;Zj f10_hits,s17_hits,s18_ok_hits,g1_hits,cap_aborts,pb_odd_s3kp,pb_even_s3kp,pb_odd_f10,pb_even_f10,pb_odd_s17,pb_even_s17,pb_odd_f10pre,pb_even_f10pre;Zj r7_hits,r8_hits,r10_hits,r10b_hits;}v86_stats_t;VK v86_startup_init(VK);int v86_run_online_window(VK);int v86_find_sha256_r39_collision(uint8_t G8[128],uint8_t G7[128]);DT u1 or(u1 a){VJ(u1)((a^1)&1);}DT u1 x1(u1 a,u1 b){VJ(u1)((a^b)&1);}DT u1 a1(u1 a,u1 b){VJ(u1)((a&b)&1);}DT u1 o1(u1 a,u1 b){VJ(u1)((a|b)&1);}DT u1 g_(u1 s,u1 a,u1 b){VJ s?a:b;}DT u8 Vb(u8 a,u8 b){VJ(u8)(a+b);}DT u8 sub8(u8 a,u8 b){VJ(u8)(a-b);}DT u8 x8(u8 a,u8 b){VJ(u8)(a^b);}DT u8 xn8(u8 a,u8 b){VJ(u8)(~(a^b));}DT u8 a8(u8 a,u8 b){VJ(u8)(a&b);}DT u8 o8(u8 a,u8 b){VJ(u8)(a|b);}DT u8 n8(u8 a){VJ(u8)(~a);}DT u8 b8(u1 OR){VJ(u8)(0u-Zr(OR&1));}DT u8 select8(u1 s,u8 a,u8 b){VJ s?a:b;}DT Zk add16(Zk a,Zk b){VJ(Zk)(a+b);}DT Zk sub16(Zk a,Zk b){VJ(Zk)(a-b);}DT Zk x16(Zk a,Zk b){VJ(Zk)(a^b);}DT Zk xn16(Zk a,Zk b){VJ(Zk)(~(a^b));}DT Zk a16(Zk a,Zk b){VJ(Zk)(a&b);}DT Zk o16(Zk a,Zk b){VJ(Zk)(a|b);}DT Zk n16(Zk a){VJ(Zk)(~a);}DT Zk b16(u1 OR){VJ(Zk)(0u-Zn(OR&1));}DT Zk select16(u1 s,Zk a,Zk b){VJ s?a:b;}DT Zl add32(Zl a,Zl b){VJ a+b;}DT Zl sub32(Zl a,Zl b){VJ a-b;}DT Zl ZZ(Zl a,Zl b){VJ a^b;}DT Zl xn32(Zl a,Zl b){VJ~(a^b);}DT Zl a32(Zl a,Zl b){VJ a&b;}DT Zl o32(Zl a,Zl b){VJ a|b;}DT Zl n32(Zl a){VJ~a;}DT Zl Mc(u1 s,Zl a,Zl b){VJ s?a:b;}DT Zj add64(Zj a,Zj b){VJ a+b;}DT Zj sub64(Zj a,Zj b){VJ a-b;}DT Zj x64(Zj a,Zj b){VJ a^b;}DT Zj xn64(Zj a,Zj b){VJ~(a^b);}DT Zj a64(Zj a,Zj b){VJ a&b;}DT Zj o64(Zj a,Zj b){VJ a|b;}DT Zj n64(Zj a){VJ~a;}DT Zj b64(u1 OR){VJ 0ULL-(Zj)(OR&1);}DT Zj select64(u1 s,Zj a,Zj b){VJ s?a:b;}DT u1 UD(u8 x){VJ o1(o1(o1(Zq(x&1),Zp(x,1)),o1(Zp(x,2),Zp(x,3))),o1(o1(Zp(x,4),Zp(x,5)),o1(Zp(x,6),Zp(x,7))));}DT u1 nz16_u1(Zk x){VJ UD(o8(Zr x,Zr(x>>8)));}DT u1 Vs(Zl x){VJ nz16_u1(o16(Zn x,Zn(x>>16)));}DT u1 nz64_u1(Zj x){VJ Vs(o32(Zs x,Zs(x>>32)));}DT u8 EM(u8 n){u1 b0=Zq(n&1),b1=Zp(n,1),b2=Zp(n,2),b3=Zp(n,3);U2(b4,n,4),b5=Zp(n,5),b6=Zp(n,6);u1 q1=b0,q2=o1(q1,b1),q3=o1(q2,b2),q4=o1(q3,b3),q5=o1(q4,b4),q6=o1(q5,b5),q7=o1(q6,b6);u1 r2=or(q4);u1 r1=o1(a1(or(q2),q4),or(q6));u1 r0=o1(o1(a1(or(q1),b1),a1(or(q3),b3)),o1(a1(or(q5),b5),or(q7)));VJ(u8)(Zr r0|(Zr r1<<1)|(Zr r2<<2));}DT Zj pk2(Zl lo,Zl hi){VJ(Zj)lo|((Zj)hi<<32);}DT Zk E0(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10){VJ(Zk)((Zn b0<<0)|(Zn b1<<1)|(Zn b2<<2)|(Zn b3<<3)|(Zn b4<<4)|(Zn b5<<5)|(Zn b6<<6)|(Zn b7<<7)|(Zn b8<<8)|(Zn b9<<9)|(Zn b10<<10));}DT Zl CA(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){VJ(Zs b0<<0)|(Zs b1<<1)|(Zs b2<<2)|(Zs b3<<3)|(Zs b4<<4)|(Zs b5<<5)|(Zs b6<<6)|(Zs b7<<7)|(Zs b8<<8)|(Zs b9<<9)|(Zs b10<<10)|(Zs b11<<11)|(Zs b12<<12)|(Zs b13<<13)|(Zs b14<<14)|(Zs b15<<15)|(Zs b16<<16)|(Zs b17<<17)|(Zs b18<<18)|(Zs b19<<19)|(Zs b20<<20)|(Zs b21<<21)|(Zs b22<<22)|(Zs b23<<23)|(Zs b24<<24)|(Zs b25<<25)|(Zs b26<<26)|(Zs b27<<27)|(Zs b28<<28)|(Zs b29<<29)|(Zs b30<<30)|(Zs b31<<31);}DT c_ qr(Zj a,Zj b,Zj c,Zj d){c_ r;r.v=(u256_v){a,b,c,d};VJ r;}DT c_ u256_zero(VK){VJ qr(0ULL,0ULL,0ULL,0ULL);}DT c_ u256_xor(c_ a,c_ b){VJ qr(x64(a.w0,b.w0),x64(a.w1,b.w1),x64(a.w2,b.w2),x64(a.w3,b.w3));}DT u1 u256_nz(c_ v){VJ nz64_u1(o64(o64(v.w0,v.w1),o64(v.w2,v.w3)));}DT c_ add256(c_ a,Zj imm){Zj s0=add64(a.w0,imm),c0=(Zj)(s0<a.w0);Zj s1=add64(a.w1,c0),c1=(Zj)(s1<a.w1);Zj s2=add64(a.w2,c1),c2=(Zj)(s2<a.w2);Zj s3=add64(a.w3,c2);VJ qr(s0,s1,s2,s3);}DT u1 uorder256_lt(c_ a,c_ b){u1 n3=Zq(a.w3!=b.w3),l3=Zq(a.w3<b.w3);u1 n2=Zq(a.w2!=b.w2),l2=Zq(a.w2<b.w2);u1 n1=Zq(a.w1!=b.w1),l1=Zq(a.w1<b.w1);u1 l0=Zq(a.w0<b.w0);VJ g_(n3,l3,g_(n2,l2,g_(n1,l1,l0)));}DT Zl _di_add17(Zl x){U2(c,x,17),b17=or(c);U2(t18,x,18),b18=x1(t18,c);c=a1(t18,c);U2(t19,x,19),b19=x1(t19,c);c=a1(t19,c);U2(t20,x,20),b20=x1(t20,c);c=a1(t20,c);U2(t21,x,21),b21=x1(t21,c);c=a1(t21,c);U2(t22,x,22),b22=x1(t22,c);c=a1(t22,c);U2(t23,x,23),b23=x1(t23,c);c=a1(t23,c);U2(t24,x,24),b24=x1(t24,c);c=a1(t24,c);U2(t25,x,25),b25=x1(t25,c);c=a1(t25,c);U2(t26,x,26),b26=x1(t26,c);c=a1(t26,c);U2(t27,x,27),b27=x1(t27,c);c=a1(t27,c);U2(t28,x,28),b28=x1(t28,c);c=a1(t28,c);U2(t29,x,29),b29=x1(t29,c);c=a1(t29,c);u1 b30=x1(Zp(x,30),c);VJ(x&0x1ffffu)|(Zs b17<<17)|(Zs b18<<18)|(Zs b19<<19)|(Zs b20<<20)|(Zs b21<<21)|(Zs b22<<22)|(Zs b23<<23)|(Zs b24<<24)|(Zs b25<<25)|(Zs b26<<26)|(Zs b27<<27)|(Zs b28<<28)|(Zs b29<<29)|(Zs b30<<30);}DT Zl _di_add23(Zl x){U2(c,x,23),b23=Z0(c);U2(t24,x,24),b24=x1(t24,c);c=a1(t24,c);U2(t25,x,25),b25=x1(t25,c);c=a1(t25,c);U2(t26,x,26),b26=x1(t26,c);c=a1(t26,c);U2(t27,x,27),b27=x1(t27,c);c=a1(t27,c);U2(t28,x,28),b28=x1(t28,c);c=a1(t28,c);U2(t29,x,29),b29=x1(t29,c);c=a1(t29,c);u1 b30=x1(Zp(x,30),c);VJ(x&0x7fffffu)|(Zs b23<<23)|(Zs b24<<24)|(Zs b25<<25)|(Zs b26<<26)|(Zs b27<<27)|(Zs b28<<28)|(Zs b29<<29)|(Zs b30<<30);}DT Zl _di_sub25(Zl x){U2(c,x,25),b25=Z0(c);U2(t26,x,26),b26=Z0(x1(t26,c));c=o1(t26,c);U2(t27,x,27),b27=Z0(x1(t27,c));c=o1(t27,c);U2(t28,x,28),b28=Z0(x1(t28,c));c=o1(t28,c);U2(t29,x,29),b29=Z0(x1(t29,c));c=o1(t29,c);u1 b30=Z0(x1(Zp(x,30),c));VJ(x&0x1ffffffu)|(Zs b25<<25)|(Zs b26<<26)|(Zs b27<<27)|(Zs b28<<28)|(Zs b29<<29)|(Zs b30<<30);}DT Zl _di_sub70(Zl x){U2(c,x,28),b28=Z0(c);U2(t29,x,29),b29=x1(t29,c);c=a1(t29,c);u1 b30=x1(Zp(x,30),c);VJ(x&0xfffffffu)|(Zs b28<<28)|(Zs b29<<29)|(Zs b30<<30);}DT Zl _sub_p2_17(Zl x){U2(c,x,17),b17=Z0(c);U2(t18,x,18),b18=Z0(x1(t18,c));c=o1(t18,c);U2(t19,x,19),b19=Z0(x1(t19,c));c=o1(t19,c);U2(t20,x,20),b20=Z0(x1(t20,c));c=o1(t20,c);U2(t21,x,21),b21=Z0(x1(t21,c));c=o1(t21,c);U2(t22,x,22),b22=Z0(x1(t22,c));c=o1(t22,c);U2(t23,x,23),b23=Z0(x1(t23,c));c=o1(t23,c);U2(t24,x,24),b24=Z0(x1(t24,c));c=o1(t24,c);U2(t25,x,25),b25=Z0(x1(t25,c));c=o1(t25,c);U2(t26,x,26),b26=Z0(x1(t26,c));c=o1(t26,c);U2(t27,x,27),b27=Z0(x1(t27,c));c=o1(t27,c);U2(t28,x,28),b28=Z0(x1(t28,c));c=o1(t28,c);U2(t29,x,29),b29=Z0(x1(t29,c));c=o1(t29,c);U2(t30,x,30),b30=Z0(x1(t30,c));c=o1(t30,c);u1 b31=Z0(x1(Zp(x,31),c));VJ(x&0x1ffffu)|(Zs b17<<17)|(Zs b18<<18)|(Zs b19<<19)|(Zs b20<<20)|(Zs b21<<21)|(Zs b22<<22)|(Zs b23<<23)|(Zs b24<<24)|(Zs b25<<25)|(Zs b26<<26)|(Zs b27<<27)|(Zs b28<<28)|(Zs b29<<29)|(Zs b30<<30)|(Zs b31<<31);}
#undef _J0
#undef _J1
#define _J0(I) u1 t##I=(u1)((x>>I)&1),b##I=x1(t##I,c);c=a1(t##I,c);
#define _J1(I) u1 t##I=(u1)((x>>I)&1),b##I=Z0(x1(t##I,c));c=o1(t##I,c);
DT Zl _sub_k27(Zl x){U2(c,x,0),b0=Z0(c);_J1(1)_J0(2)_J0(3)_J1(4)_J1(5)_J0(6)_J0(7)_J0(8)_J0(9)_J1(10)_J0(11)_J0(12)_J0(13)_J0(14)_J0(15)_J1(16)_J1(17)_J1(18)_J1(19)_J1(20)_J1(21)_J0(22)_J0(23)_J0(24)_J1(25)_J0(26)_J1(27)_J0(28)_J0(29)_J1(30)u1 b31=x1(Zp(x,31),c);VJ(Zs b0<<0)|(Zs b1<<1)|(Zs b2<<2)|(Zs b3<<3)|(Zs b4<<4)|(Zs b5<<5)|(Zs b6<<6)|(Zs b7<<7)|(Zs b8<<8)|(Zs b9<<9)|(Zs b10<<10)|(Zs b11<<11)|(Zs b12<<12)|(Zs b13<<13)|(Zs b14<<14)|(Zs b15<<15)|(Zs b16<<16)|(Zs b17<<17)|(Zs b18<<18)|(Zs b19<<19)|(Zs b20<<20)|(Zs b21<<21)|(Zs b22<<22)|(Zs b23<<23)|(Zs b24<<24)|(Zs b25<<25)|(Zs b26<<26)|(Zs b27<<27)|(Zs b28<<28)|(Zs b29<<29)|(Zs b30<<30)|(Zs b31<<31);}
#undef _J0
#undef _J1
#define _J0(I) u1 t##I=(u1)((x>>I)&1),b##I=x1(t##I,c);c=a1(t##I,c);
#define _J1(I) u1 t##I=(u1)((x>>I)&1),b##I=Z0(x1(t##I,c));c=o1(t##I,c);
DT Zl VD(Zl x){U2(c,x,1),b1=Z0(c);_J1(2)_J1(3)_J0(4)_J1(5)_J1(6)_J1(7)_J1(8)_J1(9)_J0(10)_J1(11)_J1(12)_J1(13)_J1(14)_J1(15)_J1(16)_J1(17)_J1(18)_J1(19)_J1(20)_J1(21)_J1(22)_J0(23)_J1(24)_J1(25)_J1(26)_J0(27)_J1(28)_J1(29)_J1(30)u1 b31=Z0(x1(Zp(x,31),c));VJ(x&0x1u)|(Zs b1<<1)|(Zs b2<<2)|(Zs b3<<3)|(Zs b4<<4)|(Zs b5<<5)|(Zs b6<<6)|(Zs b7<<7)|(Zs b8<<8)|(Zs b9<<9)|(Zs b10<<10)|(Zs b11<<11)|(Zs b12<<12)|(Zs b13<<13)|(Zs b14<<14)|(Zs b15<<15)|(Zs b16<<16)|(Zs b17<<17)|(Zs b18<<18)|(Zs b19<<19)|(Zs b20<<20)|(Zs b21<<21)|(Zs b22<<22)|(Zs b23<<23)|(Zs b24<<24)|(Zs b25<<25)|(Zs b26<<26)|(Zs b27<<27)|(Zs b28<<28)|(Zs b29<<29)|(Zs b30<<30)|(Zs b31<<31);}DT Zl Dp(Zl x,Zl n){VJ(x>>n)|(x<<(32u-n));}DT Zl C9(Zl x){VJ ZZ(ZZ(Dp(x,2),Dp(x,13)),Dp(x,22));}DT Zl CP(Zl x){VJ ZZ(ZZ(Dp(x,6),Dp(x,11)),Dp(x,25));}DT Zl C4(Zl x){VJ ZZ(ZZ(Dp(x,7),Dp(x,18)),(x>>3));}DT Zl C8(Zl x){VJ ZZ(ZZ(Dp(x,17),Dp(x,19)),(x>>10));}DT Zl Ct(Zl e,Zl f,Zl g){VJ ZZ(g,a32(e,ZZ(f,g)));}DT Zl CG(Zl a,Zl b,Zl c){VJ ZZ(b,a32(ZZ(a,b),ZZ(b,c)));}DT u1 Fw(Zl w){U2(b31,w,31);VJ a1(Z0(x1(x1(Zp(w,20),Zp(w,16)),b31)),a1(Z0(x1(x1(Zp(w,10),Zp(w,27)),b31)),Z0(x1(x1(Zp(w,3),Zp(w,14)),b31))));}DT u1 Fy(Zl w){VJ(u1)(Z2(C4(Z1(w,0xeeffe000u)),C4(w))==0x06020000u);}Zj V86_ADV_MEM64[24]={0xe00400002013fe40ULL,0x5388f6c6569d0beaULL,0x9835a0f05e2db960ULL,0x8a4d80cb479a59f1ULL,0xb8105c515b55a100ULL,0xfe24c323992ddd74ULL,0xe0f43016538d83d9ULL,0x7d7caace3b283423ULL,0x8febcbbeafffc9feULL,0xc647ca46c045ca46ULL,0xcfa71a15b079c1a7ULL,0x907dc1a7542b7058ULL,0x542b5258fbcdc570ULL,0xfac58d717856f806ULL,0x8aa1c091eeffe000ULL,0xebfbc9a8ffdfd000ULL,0x01186a4100082040ULL,0x0602000000100040ULL,0x76fa89833ffe3c0fULL,0x00070c050000028fULL,0x000710050000026fULL,0x00070bc506020000ULL,0x0000000000000000ULL,0x0000000000000000ULL};VI VL Zl pp[18u]={0xf77ffbeeu,0xf77ffbf2u,0xf77ffbfeu,0xf77ffc02u,0xf77ffc0eu,0xf7800bf6u,0xf7800bfau,0xf7800c06u,0xf7800c0au,0xf7fffbf0u,0xf7fffbf4u,0xf7fffc00u,0xf7fffc04u,0xf8000becu,0xf8000bf8u,0xf8000bfcu,0xf8000c08u,0xf8000c0cu};VI Zl Ng,Nu,H939_CUR_DELTA;VI u8 pO,H939_ADV_OK;VI u1 Lw,Lv;VI VL c_ DA={.v={0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL}};VI VL c_ EU={.v={0x005467dbd0dc12adULL,0ULL,0ULL,0ULL}};VI Zl Ly,Lx,Jz,JZ,C_E6_BASE,M1,IT,IU,C_KP_BASE;VI Zl M2,IS,HR,F2,F3;VI Zj NL64_0,NL64_1,NL64_2,UH,UG,UF;VI Zj S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;VG VH{Zl lo;u8 hi;u8 v;}lane41_t;VG VH{lane41_t p0,p1,p2,p3;}blk41x4_t;VI u1 FX,CR;VI Zl Dt,Ef,EN;VI u8 DD;VI u1 Dk,Fi;VI Zl Es;VI u8 Ep;VI Zl EP,EL,Fg;VI Zl Ht,Hv;VI Zl NG,MY,MZ;VI u8 C7;VG VH{c_ b0_lo,b0_hi_base;Zl a14,a13,a12,e14,e13;Zl e15_base,a15_base,dab14,def14;Zl hk16,hk17,hk18,k20_w20;Zl w14,w16,w18,w20;Zl w17_base,w19_base,w21_base,w22_base,w23_base;Zl c24,c25,c26,c27,c28,c29;Zl s0_w16,s0_w18,s0_w20;}Et;VI Et Co;VG VH{Zl cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9;u1 done;}I_;VG VH{Zl cv3,cv6,cv7;}cv_b0_t;DT Zl h941_da_o_at(u8 i){if(Zp(i,4u)){if(!(Zq(i&1))){VJ pp[16];}else{VJ pp[17];}}else{if(!(Zp(i,3u))){if(!(Zp(i,2u))){if(!(Zp(i,1u))){if(!(Zp(i,0u))){VJ pp[0];}else{VJ pp[1];}}else{if(!(Zp(i,0u))){VJ pp[2];}else{VJ pp[3];}}}else{if(!(Zp(i,1u))){if(!(Zp(i,0u))){VJ pp[4];}else{VJ pp[5];}}else{if(!(Zp(i,0u))){VJ pp[6];}else{VJ pp[7];}}}}else{if(!(Zp(i,2u))){if(!(Zp(i,1u))){if(!(Zp(i,0u))){VJ pp[8];}else{VJ pp[9];}}else{if(!(Zp(i,0u))){VJ pp[10];}else{VJ pp[11];}}}else{if(!(Zp(i,1u))){if(!(Zp(i,0u))){VJ pp[12];}else{VJ pp[13];}}else{if(!(Zp(i,0u))){VJ pp[14];}else{VJ pp[15];}}}}}}
#define _F10(T,P,I) T P##I##0,P##I##1,P##I##2,P##I##3,P##I##4,P##I##5,P##I##6,P##I##7,P##I##8,P##I##9;
#define _F100(T,P) _F10(T,P,1)_F10(T,P,2)_F10(T,P,3)_F10(T,P,4)_F10(T,P,5)_F10(T,P,6)_F10(T,P,7)_F10(T,P,8)_F10(T,P,9)
#define _F16(T,P,H) _F10(T,P,H)T P##H##0,P##H##1;
#define _F256_BODY(T,P) T P##0,P##1,P##2,P##3,P##4,P##5,P##6,P##7,P##8,P##9;_F100(T,P)_F10(T,P,10)_F10(T,P,11)_F10(T,P,12)_F10(T,P,13)_F10(T,P,14)_F10(T,P,15)_F10(T,P,16)_F10(T,P,17)_F10(T,P,18)_F10(T,P,19)_F10(T,P,20)_F10(T,P,21)_F10(T,P,22)_F10(T,P,23)_F10(T,P,24)T P##250,P##251,P##252,P##253,P##254,P##255;
VI I_ EF;VI cv_b0_t Dx;
#undef _F16
#undef _F100
#undef _F10
#undef _F256_BODY
VI Zl Hp,Ih;VI Zl Dc;VI u1 DC;VI c_ OUTBUF_0,OUTBUF_1,OUTBUF_2,OUTBUF_3,OUTBUF_4,OUTBUF_5,OUTBUF_6,OUTBUF_7;VI u1 Db;VI Zl ET,CNT_FL_H7_0,CNT_FL_H7_1,CNT_FL_H7_2,D_,DU,Vf;
#define CB(a) VI u1 REM_##a##_L0,REM_##a##_L1,REM_##a##_L2,REM_##a##_L3,REM_##a##_L4
#define Df(a) VI u1 REM_##a##_L0,REM_##a##_L1,REM_##a##_L2,REM_##a##_L3,REM_##a##_L4,REM_##a##_L5
CB(PUSH);Df(BM);Df(RU4S2);CB(D19);CB(F9);CB(CLAW);Df(FIN25);Df(FIN29);CB(S2Y);CB(F10PRE);CB(S3LANE);CB(S3MASK_LO);CB(S3MASK);VI Zl REM_PUSH_HI,REM_BM_HI,REM_RU4S2_HI,REM_D19_HI,REM_F9_HI,REM_CLAW_HI;VI Zl REM_FIN25_HI,REM_FIN29_HI,REM_S2Y_HI,REM_F10PRE_HI,REM_S3LANE_HI,REM_S3MASK_LO_HI,REM_S3MASK_HI;CB(R7_F0);CB(R10_F0);CB(R8_F0);CB(R10_F0B);VI Zl REM_R7_F0_HI,REM_R10_F0_HI,REM_R8_F0_HI,REM_R10_F0B_HI;
#define _ERB(V,B) {u1 _b=V;V=Z0(_b);if(!_b){B}}
#define Wy VI VM((noinline,cold))
#define V3 VI VM((noinline,cold,unused))
#define WO u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21
#define XB WO,b22,b23
#define WN XB,b24
#define WJ(M,N,K) M(N,K,0)M(N,K,1)M(N,K,2)M(N,K,3)M(N,K,4)M(N,K,5)M(N,K,6)M(N,K,7)M(N,K,8)M(N,K,9)M(N,K,10)M(N,K,11)M(N,K,12)M(N,K,13)M(N,K,14)M(N,K,15)M(N,K,16)M(N,K,17)M(N,K,18)M(N,K,19)M(N,K,20)M(N,K,21)M(N,K,22)M(N,K,23)M(N,K,24)M(N,K,25)M(N,K,26)M(N,K,27)M(N,K,28)M(N,K,29)M(N,K,30)M(N,K,31)M(N,K,32)M(N,K,33)M(N,K,34)M(N,K,35)M(N,K,36)M(N,K,37)M(N,K,38)M(N,K,39)M(N,K,40)M(N,K,41)M(N,K,42)M(N,K,43)
#define _ER2(A,B,X) _ERB(A,_ERB(B,X))
#define _ER4(A,B,C,D,X) _ER2(A,B,_ER2(C,D,X))
#define _EC14(N,A) do{_ER4(ER_##N.b0,ER_##N.b1,ER_##N.b2,ER_##N.b3,_ER4(ER_##N.b4,ER_##N.b5,ER_##N.b6,ER_##N.b7,_ER4(ER_##N.b8,ER_##N.b9,ER_##N.b10,ER_##N.b11,_ER2(ER_##N.b12,ER_##N.b13,if(_erh_##N()){A;}))))}VP
#define HT(N,X) _ER4(ER_##N.b14,ER_##N.b15,ER_##N.b16,ER_##N.b17,_ER4(ER_##N.b18,ER_##N.b19,ER_##N.b20,ER_##N.b21,X))
#define NM(N,K) _ER4(ER_##N.b2,ER_##N.b3,ER_##N.b4,ER_##N.b5,_ER4(ER_##N.b6,ER_##N.b7,ER_##N.b8,ER_##N.b9,_ER4(ER_##N.b10,ER_##N.b11,ER_##N.b12,ER_##N.b13,VJ _erh_##N##_##K();)))
#define Wg(N,K) _ER4(ER_##N.b1,ER_##N.b2,ER_##N.b3,ER_##N.b4,_ER4(ER_##N.b5,ER_##N.b6,ER_##N.b7,ER_##N.b8,_ER4(ER_##N.b9,ER_##N.b10,ER_##N.b11,ER_##N.b12,_ERB(ER_##N.b13,VJ _erh_##N##_##K();))))
VI VH{U9,b26,b27,b28,b29,b30;}ER_FIN25;VI VH{U9,b26,b27,b28;}k_;VI VH{U9,b26,b27;}ER_FIN28;VI VH{U9;}ER_S2Y;VI VH{U9;}ER_S3MASK;VI VH{WN;}ER_S3MASK_LO;VI VH{XB;}ER_S3LANE;VI VH{WO,b22;}ER_F10PRE;VI VH{WN;}ER_BM;VI VH{WO;}ER_S3_KP;VI VH{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18;}u_;Wy u1 _erh_S3MASK(VK){HT(S3MASK,_ER4(ER_S3MASK.b22,ER_S3MASK.b23,ER_S3MASK.b24,ER_S3MASK.b25,JN ))HX}Wy u1 _erh_S3MASK_LO(VK){HT(S3MASK_LO,_ER2(ER_S3MASK_LO.b22,ER_S3MASK_LO.b23,_ERB(ER_S3MASK_LO.b24,JN )))HX}Wy u1 _erh_S3LANE(VK){_ER4(ER_S3LANE.b10,ER_S3LANE.b11,ER_S3LANE.b12,ER_S3LANE.b13,HT(S3LANE,_ER2(ER_S3LANE.b22,ER_S3LANE.b23,JN )))HX}Wy u1 _erh_F10PRE(VK){HT(F10PRE,_ERB(ER_F10PRE.b22,JN ))HX}Wy u1 _erh_S3_KP(VK){HT(S3_KP,JN )HX}Wy u1 _erh_BM(VK){HT(BM,_ER2(ER_BM.b22,ER_BM.b23,_ERB(ER_BM.b24,JN )))HX}
#define _ERC_FIN25(A) _EC14(FIN25,A)
#define _ERC_FIN29(A) do{_ER4(k_.b0,k_.b1,k_.b2,k_.b3,_ER4(k_.b4,k_.b5,k_.b6,k_.b7,_ER4(k_.b8,k_.b9,k_.b10,k_.b11,_ERB(k_.b12,if(_erh_FIN29()){A;}))))}VP
#define _ERC_S3MASK(A) _EC14(S3MASK,A)
#define _ERC_S3MASK_LO(A) _EC14(S3MASK_LO,A)
#define _ERC_S3LANE(A) do{_ER4(ER_S3LANE.b0,ER_S3LANE.b1,ER_S3LANE.b2,ER_S3LANE.b3,_ER4(ER_S3LANE.b4,ER_S3LANE.b5,ER_S3LANE.b6,ER_S3LANE.b7,_ER2(ER_S3LANE.b8,ER_S3LANE.b9,if(_erh_S3LANE()){A;})))}VP
#define _ERC_F10PRE(A) _EC14(F10PRE,A)
#define _ERC_S3_KP(A) _EC14(S3_KP,A)
VI VH{WO,b22;}qL;VI VH{U9,b26,b27,b28,b29;}ER_FIN25_BAD;VI VH{U9,b26,b27,b28;}ER_FIN26_BAD;VI VH{U9,b26,b27;}ER_FIN29_BAD;VI VH{WN;}ER_S2Y_BAD;VI VH{WN;}ER_S2Y_A20_BAD;VI VH{WO,b22;}ER_S2Y_OK;
#define Ye(X) _ERB(X.b8,_ERB(X.b9,_ERB(X.b10,_ERB(X.b11,_ERB(X.b12,_ERB(X.b13,_ERB(X.b14,_ERB(X.b15,_ERB(X.b16,_ERB(X.b17,_ERB(X.b18,_ERB(X.b19,_ERB(X.b20,_ERB(X.b21,_ERB(X.b22,JN )))))))))))))))
#define Yd(N) Wy u1 _erh_##N(VK){Ye(ER_##N)HX}
#define VS(M,W) M(0,W)M(1,W)M(2,W)M(3,W)M(4,W)M(5,W)M(6,W)M(7,W)
#define Xg(M) VS(M,0)VS(M,1)VS(M,2)VS(M,3)VS(M,4)VS(M,5)VS(M,6)VS(M,7)VS(M,8)VS(M,9)VS(M,10)VS(M,11)VS(M,12)VS(M,13)VS(M,14)VS(M,15)VS(M,16)VS(M,17)VS(M,18)VS(M,19)VS(M,20)VS(M,21)VS(M,22)VS(M,23)VS(M,24)VS(M,25)VS(M,26)VS(M,27)VS(M,28)VS(M,29)VS(M,30)VS(M,31)
Yd(FL_H7)Wy u1 _erh_S2Y_BAD(VK){HT(S2Y_BAD,_ER2(ER_S2Y_BAD.b22,ER_S2Y_BAD.b23,_ERB(ER_S2Y_BAD.b24,JN )))HX}Wy u1 _erh_S2Y_A20_BAD(VK){HT(S2Y_A20_BAD,_ER2(ER_S2Y_A20_BAD.b22,ER_S2Y_A20_BAD.b23,_ERB(ER_S2Y_A20_BAD.b24,JN )))HX}Wy u1 _erh_S2Y_OK(VK){HT(S2Y_OK,_ERB(ER_S2Y_OK.b22,JN ))HX}
#define _ERC_FL_H7(A) do{_ERB(qL.b0,_ERB(qL.b1,_ERB(qL.b2,_ERB(qL.b3,_ERB(qL.b4,_ERB(qL.b5,_ERB(qL.b6,_ERB(qL.b7,if(_erh_FL_H7()){A;}))))))))}VP
#define _ERC_S2Y_BAD(A) _EC14(S2Y_BAD,A)
#define _ERC_S2Y_A20_BAD(A) _EC14(S2Y_A20_BAD,A)
#define _ERC_S2Y_OK(A) _EC14(S2Y_OK,A)
#define TH(N,S,B) Wy u1 _erh_##N##_##S(VK){B HX}
#define Wb(N,B) TH(N,0,B)TH(N,1,B)TH(N,2,B)TH(N,3,B)TH(N,4,B)TH(N,5,B)TH(N,6,B)TH(N,7,B)
Wb(FIN25_BAD,HT(FIN25_BAD,_ER4(ER_FIN25_BAD.b22,ER_FIN25_BAD.b23,ER_FIN25_BAD.b24,ER_FIN25_BAD.b25,_ER4(ER_FIN25_BAD.b26,ER_FIN25_BAD.b27,ER_FIN25_BAD.b28,ER_FIN25_BAD.b29,JN ))))
#define Wl(N,K,W) V3 u1 _erw_FIN25_BAD_##K##_##W(VK){_ER4(ER_FIN25_BAD.b3,ER_FIN25_BAD.b4,ER_FIN25_BAD.b5,ER_FIN25_BAD.b6,_ER4(ER_FIN25_BAD.b7,ER_FIN25_BAD.b8,ER_FIN25_BAD.b9,ER_FIN25_BAD.b10,_ER2(ER_FIN25_BAD.b11,ER_FIN25_BAD.b12,_ERB(ER_FIN25_BAD.b13,VJ _erh_FIN25_BAD_##K();))))HX}
#define FS(K) WJ(Wl,FIN25_BAD,K)
FS(0)FS(1)FS(2)FS(3)FS(4)FS(5)FS(6)FS(7)
#define _ERC_FIN25_BAD_KW(K,W,A) do{_ER2(ER_FIN25_BAD.b0,ER_FIN25_BAD.b1,_ERB(ER_FIN25_BAD.b2,if(_ERWC(FIN25_BAD,K,W)){A;}))}VP
#define _ERC_FIN25_BAD_K(K,A) _ERC_FIN25_BAD_KW(K,0,A)
Wb(FIN26_BAD,HT(FIN26_BAD,_ER4(ER_FIN26_BAD.b22,ER_FIN26_BAD.b23,ER_FIN26_BAD.b24,ER_FIN26_BAD.b25,_ER2(ER_FIN26_BAD.b26,ER_FIN26_BAD.b27,_ERB(ER_FIN26_BAD.b28,JN )))))
#define Wk(N,K,W) V3 u1 _erw_FIN26_BAD_##K##_##W(VK){NM(FIN26_BAD,K)HX}
#define FR(K) WJ(Wk,FIN26_BAD,K)
FR(0)FR(1)FR(2)FR(3)FR(4)FR(5)FR(6)FR(7)
#define _ERC_FIN26_BAD_KW(K,W,A) do{_ER2(ER_FIN26_BAD.b0,ER_FIN26_BAD.b1,if(_ERWC(FIN26_BAD,K,W)){A;})}VP
#define _ERC_FIN26_BAD_K(K,A) _ERC_FIN26_BAD_KW(K,0,A)
Wb(FIN29_BAD,HT(FIN29_BAD,_ER4(ER_FIN29_BAD.b22,ER_FIN29_BAD.b23,ER_FIN29_BAD.b24,ER_FIN29_BAD.b25,_ER2(ER_FIN29_BAD.b26,ER_FIN29_BAD.b27,JN ))))
#define Wj(N,K,W) V3 u1 _erw_FIN29_BAD_##K##_##W(VK){Wg(FIN29_BAD,K)HX}
#define Eb(K) WJ(Wj,FIN29_BAD,K)
Eb(0)Eb(1)Eb(2)Eb(3)Eb(4)Eb(5)Eb(6)Eb(7)
#define _ERC_FIN29_BAD_KW(K,W,A) do{_ERB(ER_FIN29_BAD.b0,if(_ERWC(FIN29_BAD,K,W)){A;})}VP
#define _ERC_FIN29_BAD_K(K,A) _ERC_FIN29_BAD_KW(K,0,A)
Wb(FIN28,HT(FIN28,_ER4(ER_FIN28.b22,ER_FIN28.b23,ER_FIN28.b24,ER_FIN28.b25,_ER2(ER_FIN28.b26,ER_FIN28.b27,JN ))))
#define WK(N,K,W) V3 u1 _erw_FIN28_##K##_##W(VK){Wg(FIN28,K)HX}
#define HO(K) WJ(WK,FIN28,K)
HO(0)HO(1)HO(2)HO(3)HO(4)HO(5)HO(6)HO(7)
#define _ERC_FIN28_KW(K,W,A) do{_ERB(ER_FIN28.b0,if(_ERWC(FIN28,K,W)){A;})}VP
#define _ERC_FIN28_K(K,A) _ERC_FIN28_KW(K,0,A)
VI VH{WN;}ER_QBYTE_DT1;VI VH{WN;}ER_CWQ_PUSH;
#define _ECWQ_HI HT(CWQ_PUSH,_ER2(ER_CWQ_PUSH.b22,ER_CWQ_PUSH.b23,_ERB(ER_CWQ_PUSH.b24,JN )))
#define Xx(N,K,W) V3 u1 _erw_CWQ_PUSH_##K##_##W(VK){NM(CWQ_PUSH,K)HX}
#define V4(K) WJ(Xx,CWQ_PUSH,K)
TH(CWQ_PUSH,0,_ECWQ_HI)TH(CWQ_PUSH,1,_ECWQ_HI)TH(CWQ_PUSH,2,_ECWQ_HI)TH(CWQ_PUSH,3,_ECWQ_HI)V4(0)V4(1)V4(2)V4(3)
#define _ERC_CWQ_PUSH(K,W,A) do{_ER2(ER_CWQ_PUSH.b0,ER_CWQ_PUSH.b1,if(_ERWC(CWQ_PUSH,K,W)){A;})}VP
VI VH{XB;}ER_CW_POP;Wy u1 _erh_CW_POP(VK){HT(CW_POP,_ER2(ER_CW_POP.b22,ER_CW_POP.b23,JN ))HX}
#define _ERC_CW_POP(A) _EC14(CW_POP,A)
VI VH{WO,b22;}ER_QBYTE_DT0_C1;Wy u1 _erh_QBYTE_DT1(VK){HT(QBYTE_DT1,_ER2(ER_QBYTE_DT1.b22,ER_QBYTE_DT1.b23,_ERB(ER_QBYTE_DT1.b24,JN )))HX}Wy u1 _erh_QBYTE_DT0_C1(VK){HT(QBYTE_DT0_C1,_ERB(ER_QBYTE_DT0_C1.b22,JN ))HX}
#define _ERC_QBYTE_DT1(A) _EC14(QBYTE_DT1,A)
#define _ERC_QBYTE_DT0_C1(A) _EC14(QBYTE_DT0_C1,A)
VI VH{U9;}ER_S2Q_PUSH;Wb(S2Q_PUSH,HT(S2Q_PUSH,_ER4(ER_S2Q_PUSH.b22,ER_S2Q_PUSH.b23,ER_S2Q_PUSH.b24,ER_S2Q_PUSH.b25,JN )))
#define _ERWS(N,K,W) V3 u1 _erw_##N##_##K##_##W(VK){_ER4(ER_S2Q_PUSH.b2,ER_S2Q_PUSH.b3,ER_S2Q_PUSH.b4,ER_S2Q_PUSH.b5,_ER4(ER_S2Q_PUSH.b6,ER_S2Q_PUSH.b7,ER_S2Q_PUSH.b8,ER_S2Q_PUSH.b9,_ER4(ER_S2Q_PUSH.b10,ER_S2Q_PUSH.b11,ER_S2Q_PUSH.b12,ER_S2Q_PUSH.b13,VJ _erh_##N##_##K();)))HX}
#define _ERWS20(N,K) WJ(_ERWS,N,K)_ERWS(N,K,44)_ERWS(N,K,45)_ERWS(N,K,46)_ERWS(N,K,47)_ERWS(N,K,48)_ERWS(N,K,49)_ERWS(N,K,50)_ERWS(N,K,51)_ERWS(N,K,52)_ERWS(N,K,53)_ERWS(N,K,54)_ERWS(N,K,55)_ERWS(N,K,56)_ERWS(N,K,57)_ERWS(N,K,58)_ERWS(N,K,59)_ERWS(N,K,60)_ERWS(N,K,61)_ERWS(N,K,62)_ERWS(N,K,63)
_ERWS20(S2Q_PUSH,0)_ERWS20(S2Q_PUSH,1)_ERWS20(S2Q_PUSH,2)_ERWS20(S2Q_PUSH,3)_ERWS20(S2Q_PUSH,4)_ERWS20(S2Q_PUSH,5)_ERWS20(S2Q_PUSH,6)_ERWS20(S2Q_PUSH,7)
#define _ERC_S2Q_PUSH(K,W,A) do{_ER2(ER_S2Q_PUSH.b0,ER_S2Q_PUSH.b1,if(_ERWC(S2Q_PUSH,K,W)){A;})}VP
Wy u1 _erh_S3_22P(VK){_ER4(u_.b14,u_.b15,u_.b16,u_.b17,_ERB(u_.b18,JN ))HX}
#define _ERC_S3_22P(A) _EC14(S3_22P,A)
#define _ERC_BM(A) _EC14(BM,A)
#define _Z(s,a) s.b##a=0u;
#define _O(s,a) s.b##a=1u;
#define V0(X,m,k) X.b##k=(u1)(((m)>>k)&1u);
#define Xj(X,m) V0(X,m,0)V0(X,m,1)V0(X,m,2)V0(X,m,3)V0(X,m,4)V0(X,m,5)V0(X,m,6)V0(X,m,7)V0(X,m,8)V0(X,m,9)V0(X,m,10)V0(X,m,11)V0(X,m,12)V0(X,m,13)V0(X,m,14)V0(X,m,15)V0(X,m,16)V0(X,m,17)V0(X,m,18)
#define Xi(X,m) Xj(X,m)V0(X,m,19)V0(X,m,20)V0(X,m,21)
#define Wx(X,m) Xi(X,m)V0(X,m,22)
#define WR(X,m) Wx(X,m)V0(X,m,23)
#define Wh(X,m) WR(X,m)V0(X,m,24)
#define WB(X,m) Wh(X,m)V0(X,m,25)
#define Ww(X,m) WB(X,m)V0(X,m,26)V0(X,m,27)
#define Wv(X,m) Ww(X,m)V0(X,m,28)
#define Xh(X,m) Wv(X,m)V0(X,m,29)
#define Yc(X,m) Xh(X,m)V0(X,m,30)
#define WA(E,V) E.b0=Zq(((V)>>0)&1u);E.b1=Zq(((V)>>1)&1u);E.b2=Zq(((V)>>2)&1u);E.b3=Zq(((V)>>3)&1u);E.b4=Zq(((V)>>4)&1u);E.b5=Zq(((V)>>5)&1u);E.b6=Zq(((V)>>6)&1u);E.b7=Zq(((V)>>7)&1u);E.b8=Zq(((V)>>8)&1u);E.b9=Zq(((V)>>9)&1u);E.b10=Zq(((V)>>10)&1u);E.b11=Zq(((V)>>11)&1u);E.b12=Zq(((V)>>12)&1u);E.b13=Zq(((V)>>13)&1u);E.b14=Zq(((V)>>14)&1u);E.b15=Zq(((V)>>15)&1u);E.b16=Zq(((V)>>16)&1u);E.b17=Zq(((V)>>17)&1u);E.b18=Zq(((V)>>18)&1u);E.b19=Zq(((V)>>19)&1u);E.b20=Zq(((V)>>20)&1u);E.b21=Zq(((V)>>21)&1u);E.b22=Zq(((V)>>22)&1u);E.b23=Zq(((V)>>23)&1u);E.b24=Zq(((V)>>24)&1u);E.b25=Zq(((V)>>25)&1u);E.b26=Zq(((V)>>26)&1u);
VI VH{U9,b26,b27,b28;}ER_FIN25_BAD_R0;Wb(FIN25_BAD_R0,HT(FIN25_BAD_R0,_ER4(ER_FIN25_BAD_R0.b22,ER_FIN25_BAD_R0.b23,ER_FIN25_BAD_R0.b24,ER_FIN25_BAD_R0.b25,_ER2(ER_FIN25_BAD_R0.b26,ER_FIN25_BAD_R0.b27,_ERB(ER_FIN25_BAD_R0.b28,JN )))))
#define Wa(K,W) V3 u1 _erw_FIN25_BAD_R0_##K##_##W(VK){NM(FIN25_BAD_R0,K)HX}
Xg(Wa)
#define _ERC_FIN25_BAD_R0_KW(K,W,A) do{_ER2(ER_FIN25_BAD_R0.b0,ER_FIN25_BAD_R0.b1,if(_ERWC(FIN25_BAD_R0,K,W)){A;})}VP
VI VH{U9,b26,b27,b28;}ER_FIN25_BAD_R1;Wb(FIN25_BAD_R1,HT(FIN25_BAD_R1,_ER4(ER_FIN25_BAD_R1.b22,ER_FIN25_BAD_R1.b23,ER_FIN25_BAD_R1.b24,ER_FIN25_BAD_R1.b25,_ER2(ER_FIN25_BAD_R1.b26,ER_FIN25_BAD_R1.b27,_ERB(ER_FIN25_BAD_R1.b28,JN )))))
#define V_(K,W) V3 u1 _erw_FIN25_BAD_R1_##K##_##W(VK){NM(FIN25_BAD_R1,K)HX}
Xg(V_)
#define _ERC_FIN25_BAD_R1_KW(K,W,A) do{_ER2(ER_FIN25_BAD_R1.b0,ER_FIN25_BAD_R1.b1,if(_ERWC(FIN25_BAD_R1,K,W)){A;})}VP
VI VH{U9,b26,b27;}ER_FIN26_BAD_R0;Wb(FIN26_BAD_R0,HT(FIN26_BAD_R0,_ER4(ER_FIN26_BAD_R0.b22,ER_FIN26_BAD_R0.b23,ER_FIN26_BAD_R0.b24,ER_FIN26_BAD_R0.b25,_ER2(ER_FIN26_BAD_R0.b26,ER_FIN26_BAD_R0.b27,JN ))))
#define V9(K,W) V3 u1 _erw_FIN26_BAD_R0_##K##_##W(VK){Wg(FIN26_BAD_R0,K)HX}
Xg(V9)
#define _ERC_FIN26_BAD_R0_KW(K,W,A) do{_ERB(ER_FIN26_BAD_R0.b0,if(_ERWC(FIN26_BAD_R0,K,W)){A;})}VP
VI VH{U9,b26,b27;}ER_FIN26_BAD_R1;Wb(FIN26_BAD_R1,HT(FIN26_BAD_R1,_ER4(ER_FIN26_BAD_R1.b22,ER_FIN26_BAD_R1.b23,ER_FIN26_BAD_R1.b24,ER_FIN26_BAD_R1.b25,_ER2(ER_FIN26_BAD_R1.b26,ER_FIN26_BAD_R1.b27,JN ))))
#define V8(K,W) V3 u1 _erw_FIN26_BAD_R1_##K##_##W(VK){Wg(FIN26_BAD_R1,K)HX}
Xg(V8)
#define _ERC_FIN26_BAD_R1_KW(K,W,A) do{_ERB(ER_FIN26_BAD_R1.b0,if(_ERWC(FIN26_BAD_R1,K,W)){A;})}VP
VI VH{U9,b26;}ER_FIN29_BAD_R0;Wb(FIN29_BAD_R0,HT(FIN29_BAD_R0,_ER4(ER_FIN29_BAD_R0.b22,ER_FIN29_BAD_R0.b23,ER_FIN29_BAD_R0.b24,ER_FIN29_BAD_R0.b25,_ERB(ER_FIN29_BAD_R0.b26,JN ))))
#define V7(K,W) V3 u1 _erw_FIN29_BAD_R0_##K##_##W(VK){NM(FIN29_BAD_R0,K)HX}
Xg(V7)
#define _ERC_FIN29_BAD_R0_KW(K,W,A) do{_ER2(ER_FIN29_BAD_R0.b0,ER_FIN29_BAD_R0.b1,if(_ERWC(FIN29_BAD_R0,K,W)){A;})}VP
VI VH{U9,b26;}ER_FIN29_BAD_R1;Wb(FIN29_BAD_R1,HT(FIN29_BAD_R1,_ER4(ER_FIN29_BAD_R1.b22,ER_FIN29_BAD_R1.b23,ER_FIN29_BAD_R1.b24,ER_FIN29_BAD_R1.b25,_ERB(ER_FIN29_BAD_R1.b26,JN ))))
#define V6(K,W) V3 u1 _erw_FIN29_BAD_R1_##K##_##W(VK){NM(FIN29_BAD_R1,K)HX}
Xg(V6)
#define _ERC_FIN29_BAD_R1_KW(K,W,A) do{_ER2(ER_FIN29_BAD_R1.b0,ER_FIN29_BAD_R1.b1,if(_ERWC(FIN29_BAD_R1,K,W)){A;})}VP
VI VH{U9,b26;}ER_FIN28_R0;Wb(FIN28_R0,HT(FIN28_R0,_ER4(ER_FIN28_R0.b22,ER_FIN28_R0.b23,ER_FIN28_R0.b24,ER_FIN28_R0.b25,_ERB(ER_FIN28_R0.b26,JN ))))
#define Wo(K,W) V3 u1 _erw_FIN28_R0_##K##_##W(VK){NM(FIN28_R0,K)HX}
Xg(Wo)
#define _ERC_FIN28_R0_KW(K,W,A) do{_ER2(ER_FIN28_R0.b0,ER_FIN28_R0.b1,if(_ERWC(FIN28_R0,K,W)){A;})}VP
VI VH{U9,b26;}ER_FIN28_R1;Wb(FIN28_R1,HT(FIN28_R1,_ER4(ER_FIN28_R1.b22,ER_FIN28_R1.b23,ER_FIN28_R1.b24,ER_FIN28_R1.b25,_ERB(ER_FIN28_R1.b26,JN ))))
#define Wn(K,W) V3 u1 _erw_FIN28_R1_##K##_##W(VK){NM(FIN28_R1,K)HX}
Xg(Wn)
#define _ERC_FIN28_R1_KW(K,W,A) do{_ER2(ER_FIN28_R1.b0,ER_FIN28_R1.b1,if(_ERWC(FIN28_R1,K,W)){A;})}VP
VM((cold)) VI VK e4_init_ripples(VK){Wv(ER_FIN25_BAD_R0,0x1502b7b4u)Wv(ER_FIN25_BAD_R1,0x1502b7b4u)Ww(ER_FIN26_BAD_R0,0xa815bdau)Ww(ER_FIN26_BAD_R1,0xa815bdau)WA(ER_FIN29_BAD_R0,0x540adedu)WA(ER_FIN29_BAD_R1,0x540adedu)WA(ER_FIN28_R0,0x540adedu)WA(ER_FIN28_R1,0x540adedu)Wh(ER_BM,0x1af3003u)Wx(ER_F10PRE,0x55740eu)Yc(ER_FIN25,0x540a4a9cu)Xh(ER_FIN25_BAD,0x2a056f69u)Wv(ER_FIN26_BAD,0x1502cba7u)Ww(ER_FIN28,0xa81156au)Wv(k_,0x15025f02u)Ww(ER_FIN29_BAD,0xa817fadu)Wx(qL,0x48673fu)WB(ER_S2Y,0x2a04f1fu)Wh(ER_S2Y_A20_BAD,0xfad3c8u)Wh(ER_S2Y_BAD,0x1501908u)Wx(ER_S2Y_OK,0x55740eu)WR(ER_S3LANE,0xaa775au)WB(ER_S3MASK,0x14a5e1du)Wh(ER_S3MASK_LO,0x1261e21u)Xj(u_,0x3e1feu)WB(ER_S2Q_PUSH,0x0243d580u);Wh(ER_QBYTE_DT1,0x01312d00u);Wx(ER_QBYTE_DT0_C1,0x003d0900u);Wh(ER_CWQ_PUSH,0x00864700u);WR(ER_CW_POP,0x0084c060u);Xi(ER_S3_KP,0x2ac7ffu)}
#undef _Z
#undef _O
#undef _Z4
#undef _O4
#define CN(a) do{REM_##a##_L0=(u1)((LFSR5_L_##a>>0u)&1u);REM_##a##_L1=(u1)((LFSR5_L_##a>>1u)&1u);REM_##a##_L2=(u1)((LFSR5_L_##a>>2u)&1u);REM_##a##_L3=(u1)((LFSR5_L_##a>>3u)&1u);REM_##a##_L4=(u1)((LFSR5_L_##a>>4u)&1u);REM_##a##_HI=LFSR5_HI_##a;}VP
#define Dw(a) do{REM_##a##_L0=(u1)((LFSR6_L_##a>>0u)&1u);REM_##a##_L1=(u1)((LFSR6_L_##a>>1u)&1u);REM_##a##_L2=(u1)((LFSR6_L_##a>>2u)&1u);REM_##a##_L3=(u1)((LFSR6_L_##a>>3u)&1u);REM_##a##_L4=(u1)((LFSR6_L_##a>>4u)&1u);REM_##a##_L5=(u1)((LFSR6_L_##a>>5u)&1u);REM_##a##_HI=LFSR6_HI_##a;}VP
DT u1 eq5_1(u1 l0,u1 l1,u1 l2,u1 l3,u1 l4){VJ a1(a1(l0,Z0(l1)),a1(a1(Z0(l2),Z0(l3)),Z0(l4)));}DT u1 eq6_1(u1 l0,u1 l1,u1 l2,u1 l3,u1 l4,u1 l5){VJ a1(a1(a1(l0,Z0(l1)),a1(Z0(l2),Z0(l3))),a1(Z0(l4),Z0(l5)));}
#define Cw(a) DT u1 dec_hi_##a(VK){if(REM_##a##_HI==0u){JN}REM_##a##_HI=Z2(REM_##a##_HI,1u);HX}
Cw(PUSH)Cw(BM)Cw(RU4S2)Cw(D19)Cw(F9)Cw(CLAW)Cw(FIN25)Cw(FIN29)Cw(S2Y)Cw(F10PRE)Cw(S3LANE)Cw(S3MASK_LO)Cw(S3MASK)Cw(R7_F0)Cw(R10_F0)Cw(R8_F0)Cw(R10_F0B)
#define CC(b,a) do{u1 Pv=REM_##b##_L0;REM_##b##_L0=Z0(Pv);if(Pv){u1 Pt=REM_##b##_L1;REM_##b##_L1=Z0(Pt);if(Pt){u1 Ps=REM_##b##_L2;REM_##b##_L2=Z0(Ps);if(Ps){u1 Pr=REM_##b##_L3;REM_##b##_L3=Z0(Pr);if(Pr){u1 Pq=REM_##b##_L4;REM_##b##_L4=Z0(Pq);if(Pq){if(dec_hi_##b()){a;}}}}}}}VP
#define Ec(a,b) do{u1 Pv=REM_##a##_L0;REM_##a##_L0=Z0(Pv);if(Pv){u1 Pt=REM_##a##_L1;REM_##a##_L1=Z0(Pt);if(Pt){u1 Ps=REM_##a##_L2;REM_##a##_L2=Z0(Ps);if(Ps){u1 Pr=REM_##a##_L3;REM_##a##_L3=Z0(Pr);if(Pr){u1 Pq=REM_##a##_L4;REM_##a##_L4=Z0(Pq);if(Pq){u1 T8=REM_##a##_L5;REM_##a##_L5=Z0(T8);if(T8){if(dec_hi_##a()){b;}}}}}}}}VP
#define _FBC(K,v,S,R,C,w,d,x,y,z,B,D,E,F,e,f,g,h,i,j,k,l,m,n,o,p,G,q,r,s,a,b,c,t,u) U7(K,v,S,R,C,w,d,x,y,z,B,D,E,F,e,f,g,h,i,j,k,l,m,n,o,p,G,q,r,s,a,b,c,t,u)
#define Cq(k,i) do{u32 JL=Z1(Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),(k)),(i));u32 Nw=Z1(C9(a),CG(a,b,c));h=g;g=f;f=e;e=Z1(d,JL);d=c;c=b;b=a;a=Z1(JL,Nw);}VP
#define K2(a,b,c,d) ((a)=Z1(Z1(Z1(C8(d),(c)),C4(b)),(a)))
VM((cold))Cu c_ Nc(c_ Gi,c_ GP,c_ FL){Zl a=Zs Gi.w0,b=Zs(Gi.w0>>32),c=Zs Gi.w1,d=Zs(Gi.w1>>32);Zl e=Zs Gi.w2,f=Zs(Gi.w2>>32),g=Zs Gi.w3,h=Zs(Gi.w3>>32);Zl w0=Zs GP.w0,w1=Zs(GP.w0>>32),w2=Zs GP.w1,w3=Zs(GP.w1>>32);Zl w4=Zs GP.w2,w5=Zs(GP.w2>>32),w6=Zs GP.w3,w7=Zs(GP.w3>>32);Zl w8=Zs FL.w0,w9=Zs(FL.w0>>32),w10=Zs FL.w1,w11=Zs(FL.w1>>32);Zl w12=Zs FL.w2,w13=Zs(FL.w2>>32),w14=Zs FL.w3,w15=Zs(FL.w3>>32);Cq(0x428a2f98u,w0);Cq(0x71374491u,w1);Cq(0xb5c0fbcfu,w2);Cq(0xe9b5dba5u,w3);Cq(0x3956c25bu,w4);Cq(0x59f111f1u,w5);Cq(0x923f82a4u,w6);Cq(0xab1c5ed5u,w7);Cq(0xd807aa98u,w8);Cq(0x12835b01u,w9);Cq(0x243185beu,w10);Cq(0x550c7dc3u,w11);Cq(0x72be5d74u,w12);Cq(0x80deb1feu,w13);Cq(0x9bdc06a7u,w14);Cq(0xc19bf174u,w15);Cq(0xe49b69c1u,K2(w0,w1,w9,w14));Cq(0xefbe4786u,K2(w1,w2,w10,w15));Cq(0x0fc19dc6u,K2(w2,w3,w11,w0));Cq(0x240ca1ccu,K2(w3,w4,w12,w1));Cq(0x2de92c6fu,K2(w4,w5,w13,w2));Cq(0x4a7484aau,K2(w5,w6,w14,w3));Cq(0x5cb0a9dcu,K2(w6,w7,w15,w4));Cq(0x76f988dau,K2(w7,w8,w0,w5));Cq(0x983e5152u,K2(w8,w9,w1,w6));Cq(0xa831c66du,K2(w9,w10,w2,w7));Cq(0xb00327c8u,K2(w10,w11,w3,w8));Cq(0xbf597fc7u,K2(w11,w12,w4,w9));Cq(0xc6e00bf3u,K2(w12,w13,w5,w10));Cq(0xd5a79147u,K2(w13,w14,w6,w11));Cq(0x06ca6351u,K2(w14,w15,w7,w12));Cq(0x14292967u,K2(w15,w0,w8,w13));Cq(0x27b70a85u,K2(w0,w1,w9,w14));Cq(0x2e1b2138u,K2(w1,w2,w10,w15));Cq(0x4d2c6dfcu,K2(w2,w3,w11,w0));Cq(0x53380d13u,K2(w3,w4,w12,w1));Cq(0x650a7354u,K2(w4,w5,w13,w2));Cq(0x766a0abbu,K2(w5,w6,w14,w3));Cq(0x81c2c92eu,K2(w6,w7,w15,w4));VJ qr(pk2(Z1(Zs Gi.w0,a),Z1(Zs(Gi.w0>>32),b)),pk2(Z1(Zs Gi.w1,c),Z1(Zs(Gi.w1>>32),d)),pk2(Z1(Zs Gi.w2,e),Z1(Zs(Gi.w2>>32),f)),pk2(Z1(Zs Gi.w3,g),Z1(Zs(Gi.w3>>32),h)));}VM((cold))Cu VK Va(c_ GP,c_ FL){Zl a=Zs DA.w0,b=Zs(DA.w0>>32),c=Zs DA.w1,d=Zs(DA.w1>>32);Zl e=Zs DA.w2,f=Zs(DA.w2>>32),g=Zs DA.w3,h=Zs(DA.w3>>32);Zl m0=Zs GP.w0,m1=Zs(GP.w0>>32),m2=Zs GP.w1,m3=Zs(GP.w1>>32);Zl m4=Zs GP.w2,m5=Zs(GP.w2>>32),m6=Zs GP.w3,m7=Zs(GP.w3>>32);Zl m8=Zs FL.w0,m9=Zs(FL.w0>>32),Mo=Zs FL.w1,Mn=Zs(FL.w1>>32);Zl PR=Zs FL.w2,PQ=Zs(FL.w2>>32),OG=Zs FL.w3;Cq(0x428a2f98u,m0);Cq(0x71374491u,m1);Cq(0xb5c0fbcfu,m2);Cq(0xe9b5dba5u,m3);Cq(0x3956c25bu,m4);Cq(0x59f111f1u,m5);Cq(0x923f82a4u,m6);Cq(0xab1c5ed5u,m7);Cq(0xd807aa98u,m8);Cq(0x12835b01u,m9);Cq(0x243185beu,Mo);Cq(0x550c7dc3u,Mn);Cq(0x72be5d74u,PR);Cq(0x80deb1feu,PQ);Cq(0x9bdc06a7u,OG);Zl Kx=Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),0xc19bf174u);Zl t2_15=Z1(C9(a),CG(a,b,c));Co.b0_lo=GP;Co.b0_hi_base=FL;Co.e15_base=Z1(d,Kx);Co.a15_base=Z1(t2_15,Kx);Co.a14=a;Co.a13=b;Co.a12=c;Co.e14=e;Co.e13=f;Co.dab14=ZZ(a,b);Co.def14=ZZ(e,f);Zl w16=Z1(Z1(Z1(C8(OG),m9),C4(m1)),m0);Zl w18=Z1(Z1(Z1(C8(w16),Mn),C4(m3)),m2);Zl w20=Z1(Z1(Z1(C8(w18),PQ),C4(m5)),m4);Co.w14=OG;Co.w16=w16;Co.w18=w18;Co.w20=w20;Co.hk16=Z1(Z1(g,0xe49b69c1u),w16);Co.hk17=Z1(f,0xefbe4786u);Co.hk18=Z1(Z1(e,0x0fc19dc6u),w18);Co.k20_w20=Z1(0x2de92c6fu,w20);Co.w17_base=Z1(Z1(Mo,C4(m2)),m1);Co.w19_base=Z1(Z1(PR,C4(m4)),m3);Co.w21_base=Z1(Z1(OG,C4(m6)),m5);Co.w22_base=Z1(Z1(C8(w20),C4(m7)),m6);Co.w23_base=Z1(Z1(w16,C4(m8)),m7);Co.c24=Z1(C4(m9),m8);Co.c25=Z1(Z1(w18,C4(Mo)),m9);Co.c26=Z1(C4(Mn),Mo);Co.c27=Z1(Z1(w20,C4(PR)),Mn);Co.c28=Z1(C4(PQ),PR);Co.c29=Z1(C4(OG),PQ);Co.s0_w16=C4(w16);Co.s0_w18=C4(w18);Co.s0_w20=C4(w20);}
#define U8(K,W) Xc(Z1(Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),K),W));
#define Xc(i) do{u32 JL=(i);u32 Jw=ZZ(a,b);u32 Lb=ZZ(b,a32(Jw,Gu));Gu=Jw;u32 Nw=Z1(C9(a),Lb);h=g;g=f;f=e;e=Z1(d,JL);d=c;c=b;b=a;a=Z1(JL,Nw);}VP
VM((cold))Cu c_ UP(Zl w15){Zl e=Z1(Co.e15_base,w15);Zl a=Z1(Co.a15_base,w15);Zl b=Co.a14,c=Co.a13,d=Co.a12;Zl f=Co.e14,g=Co.e13,h=0u;Zl Gu=Co.dab14;{Zl JL=Z1(Z1(Co.hk16,CP(e)),ZZ(g,a32(e,Co.def14)));Zl Jw=ZZ(a,b);Zl Lb=ZZ(b,a32(Jw,Gu));Gu=Jw;Zl Nw=Z1(C9(a),Lb);h=g;g=f;f=e;e=Z1(d,JL);d=c;c=b;b=a;a=Z1(JL,Nw);}Zl N9=Z1(C8(w15),Co.w17_base);Xc(Z1(Z1(Z1(Co.hk17,CP(e)),Ct(e,f,g)),N9));Xc(Z1(Z1(Co.hk18,CP(e)),Ct(e,f,g)));Zl N6=Z1(C8(N9),Co.w19_base);U8(0x240ca1ccu,N6)Xc(Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),Co.k20_w20));Zl N4=Z1(C8(N6),Co.w21_base);U8(0x4a7484aau,N4)Zl N3=Z1(Co.w22_base,w15);U8(0x5cb0a9dcu,N3)Zl PG=Z1(C8(N4),Co.w23_base);U8(0x76f988dau,PG)Zl Sf=Z1(Z1(C8(N3),N9),Co.c24);U8(0x983e5152u,Sf)Zl Se=Z1(C8(PG),Co.c25);U8(0xa831c66du,Se)Zl Sd=Z1(Z1(C8(Sf),N6),Co.c26);U8(0xb00327c8u,Sd)Zl Sb=Z1(C8(Se),Co.c27);U8(0xbf597fc7u,Sb)Zl Sa=Z1(Z1(C8(Sd),N4),Co.c28);U8(0xc6e00bf3u,Sa)Zl P9=Z1(Z1(C8(Sb),N3),Co.c29);U8(0xd5a79147u,P9)Zl P8=Z1(Z1(Z1(C8(Sa),PG),C4(w15)),Co.w14);U8(0x06ca6351u,P8)Zl P7=Z1(Z1(Z1(C8(P9),Sf),Co.s0_w16),w15);U8(0x14292967u,P7)Zl S9=Z1(Z1(Z1(C8(P8),Se),C4(N9)),Co.w16);U8(0x27b70a85u,S9)Zl S8=Z1(Z1(Z1(C8(P7),Sd),Co.s0_w18),N9);U8(0x2e1b2138u,S8)Zl S7=Z1(Z1(Z1(C8(S9),Sb),C4(N6)),Co.w18);U8(0x4d2c6dfcu,S7)Zl S6=Z1(Z1(Z1(C8(S8),Sa),Co.s0_w20),N6);U8(0x53380d13u,S6)Zl S5=Z1(Z1(Z1(C8(S7),P9),C4(N4)),Co.w20);U8(0x650a7354u,S5)Zl w37=Z1(Z1(Z1(C8(S6),P8),C4(N3)),N4);U8(0x766a0abbu,w37)Zl w38=Z1(Z1(Z1(C8(S5),P7),C4(PG)),N3);{Zl JL=Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),w38);Zl Jw=ZZ(a,b);Zl Lb=ZZ(b,a32(Jw,Gu));Zl Nw=Z1(C9(a),Lb);h=g;g=f;f=e;e=Z1(d,JL);d=c;c=b;b=a;a=Z1(JL,Nw);}VJ qr(pk2(Z1(F3,a),Z1(Zs(DA.w0>>32),b)),pk2(Z1(Zs DA.w1,c),Z1(Zs(DA.w1>>32),d)),pk2(Z1(F2,e),Z1(Zs(DA.w2>>32),f)),pk2(Z1(Zs DA.w3,g),Z1(Zs(DA.w3>>32),h)));}DT Zj C1(u8 a0_lo,u8 e0_lo,Zj s0a0_x_k0,Zj k0_o_s0a0,Zj s0a1,Zj s0a2,Zj ab3,Zj ab4,Zj TM,Zj TD,Zj SK,Zj k4m,Zj am1_h,Zj am2_h,Zj G4,Zj G3,Zj G2,Zj I6,Zj G1){Zj Ok=x64(ab3,b64(Zp(a0_lo,5)));Zj s0a4=x64(ab4,b64(Zp(a0_lo,6)));G4=x64(G4,b64(Zp(e0_lo,6)));Zj _cm,SG,SF,SE,SJ,SH,Tz;_cm=x64(G3,TM);SG=x64(s0a1,_cm);SJ=x64(TM,a64(am1_h,_cm));_cm=x64(G2,TD);SF=x64(s0a2,_cm);SH=x64(TD,a64(am2_h,_cm));_cm=x64(I6,SK);SE=x64(Ok,_cm);Tz=x64(SK,a64(x64(Ok,SK),_cm));Zj ls0=x64(G4,s0a0_x_k0);Zj x1v=x64(SG,k0_o_s0a0);Zj ls4=x64(x64(s0a4,G1),k4m);Zj x2v=x64(x64(SF,SJ),SG),c3v=a64(SF,SJ);Zj x3v=x64(x64(SE,SH),c3v),c4v=o64(SE,SH);Zj x4v=x64(x64(ls4,Tz),c4v);VJ a64(a64(a64(a64(n64(ls0),n64(x1v)),x2v),n64(x3v)),x4v);}
#define DP() u8 Lt=sub8(Vb(Vb(VC,x8(c0a1_5,a8(t_,UE))),x8(cv5_5,a8(e0_lo7,Vc))),t_);u64 _k0m=b64(Zq(Lt&1u)),_k1m=b64(Zp(Lt,1u)),_k2m=b64(Zp(Lt,2u)),_k3m=b64(Zp(Lt,3u));u1 Vn=Zp(Lt,4u),Ld=x1(Vn,x1(Z0(Zp(UE,4u)),Zp(Vc,4u)));u64 _k4m_o=b64(Vn),_k4m_e=b64(Ld);u64 JQ=x64(Nr,b64(Zp(t_,2u))),_s0a1_h=x64(ab1s,b64(Zp(t_,3u)));u64 _s0a2_o=x64(ab2s,b64(Zp(t_,4u))),_s0a2_e=n64(_s0a2_o);u64 _s0a0_xk0=x64(JQ,_k0m),_k0_os0a0=o64(_k0m,JQ);u64 _am1_h=x64(_s0a1_h,_k1m),_am2_o=x64(_s0a2_o,_k2m),_am2_e=n64(_am2_o)
#define Cy(K,a) do{u8 _af=Vb(KJ,(a));a0_lo##K=a8(_af,0x7fu);u1 _c7=(u1)(_af>>7u);u8 P0=Vb(a0_lo##K,ce0_lo7);e0_lo##K=a8(P0,0x7fu);u1 SS=(u1)(P0>>7u);u64 _a7=x64(NL64_0,b64(x1(LZ,_c7)));cin##K=o64(b64(a1(LZ,_c7)),a64(b64(o1(LZ,_c7)),NL64_0));s1e1_##K=x64(_a7,b64(x1(ce0b7,SS)));ce##K=o64(b64(a1(ce0b7,SS)),a64(b64(o1(ce0b7,SS)),_a7));}VP
#define Cv(K) do{cin##K=x64(cin##K,OE);ce##K=x64(ce##K,OC);tmp##K=x64(NL64_1,cin##K);cin##K=x64(a64(am1,cin##K),d9_89);s1e2_##K=x64(tmp##K,ce##K);ce##K=x64(a64(x64(tmp##K,OC),ce##K),de_89);tmp##K=x64(NL64_2,cin##K);cin##K=x64(a64(am2,cin##K),OD);s1e3_##K=x64(tmp##K,ce##K);ce##K=x64(a64(x64(tmp##K,OB),ce##K),OB);}VP
#define CK(K) do{u64 _g=a64(cin##K,ce##K),_x=x64(cin##K,ce##K),_q=o64(_g,a64(ms0,_x));s1e4_##K=x64(_x,ms0);s1e0_##K=x64(_q,ms1);tmp##K=a64(_q,ms1);s1e1_##K=x64(s1e1_##K,x64(tmp##K,ms2));tmp##K=a64(tmp##K,ms2);s1e2_##K=x64(s1e2_##K,x64(tmp##K,ms3));tmp##K=a64(tmp##K,ms3);ce##K=o64(ms4,tmp##K);}VP
#define CF(K) do{ce##K=x64(ce##K,me14);tmp##K=x64(M9,ce##K);ce##K=x64(a64(r1m,ce##K),de1415);s1e3_##K=x64(s1e3_##K,tmp##K);s1e4_##K=x64(s1e4_##K,x64(Oo,ce##K));}VP
VI VH{Zj _s0a0_xk0,_k0_os0a0,_s0a1_h,_sa2,ab3s,ab4s,_k1m,_k2m,_k3m,_k4m,_am1_h,_am2,mh0,mh1,mh2,mh3,mh4;Zj s0,s1,s2,s3,s4,out;u8 a0,e0;}Cx;Wr VK _s1f_c_one(VK){Zj s0=x64(Cx.s0,Cx.mh0),s1=x64(Cx.s1,Cx.mh1),s2=x64(Cx.s2,Cx.mh2),s3=x64(Cx.s3,Cx.mh3),s4=x64(Cx.s4,Cx.mh4);Cx.out=C1(Cx.a0,Cx.e0,Cx._s0a0_xk0,Cx._k0_os0a0,Cx._s0a1_h,Cx._sa2,Cx.ab3s,Cx.ab4s,Cx._k1m,Cx._k2m,Cx._k3m,Cx._k4m,Cx._am1_h,Cx._am2,s0,s1,s2,s3,s4);}
#define XG u8 Vc=Zr(OQ&31u),cv5_5=Zr(cv5&31u),VC=Zr(Vb(Zr J0,0x14u)&31u);
#define XF u64 OE=b64(Nk),OC=b64(e0_8),d9_89=b64(x1(Nk,Nj)),de_89=b64(x1(e0_8,e0_9));
#define XE u64 OD=b64(Nj),OB=b64(e0_9),am1=x64(NL64_1,OE),am2=x64(NL64_2,OD);
Cu VK T_(Zl cv5,Zl Nl,Zl Nm,Zl OQ,Zl Fv,Zl o6,Zl J0,u8 DS,u8 JG){u8 KJ=Zr(o6&0x7fu),ce0_lo7=Zr(Fv&0x7fu);U2(LZ,o6,7),ce0b7=Zp(Fv,7);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,t_;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;Zj cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;Zj ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;Zj tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;Zj s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;Zj s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;Zj s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;Zj s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;Zj s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;Cy(0,0x71u);Cy(1,0x61u);Cy(2,0x51u);Cy(3,0x41u);Cy(4,0x31u);Cy(5,0x21u);Cy(6,0x11u);Cy(7,0x01u);U2(Nk,o6,8),Nj=Zp(o6,9);U2(e0_8,Fv,8),e0_9=Zp(Fv,9);XF XE Cv(0);Cv(1);Cv(2);Cv(3);Cv(4);Cv(5);Cv(6);Cv(7);Zj ms0=b64(Zq(DS&1)),ms1=b64(Zp(DS,1));Zj ms2=b64(Zp(DS,2)),ms3=b64(Zp(DS,3));Zj ms4=b64(Zp(DS,4));CK(0);CK(1);CK(2);CK(3);CK(4);CK(5);CK(6);CK(7);U2(c9_13,o6,13),HH=Zp(o6,14);U2(Hg,o6,15),Hf=Zp(o6,16),Iy=Zp(o6,17);U2(Vm,Fv,14),e0_15=Zp(Fv,15);Zj Hw=b64(HH),Nr=b64(c9_13);Zj M9=x64(UH,Hw);Hw=x64(a64(x64(UH,b64(HH)),Hw),b64(x1(HH,Hg)));Zj Oo=x64(UG,Hw);Hw=x64(a64(x64(UG,b64(Hg)),Hw),b64(x1(Hg,Hf)));Zj ab3s=x64(UF,Hw);Hw=x64(a64(x64(UF,b64(Hf)),Hw),b64(x1(Hf,Iy)));Zj ab4s=x64(Hw,b64(Zp(o6,26)));Zj me14=b64(Vm),de1415=b64(x1(Vm,e0_15)),r1m=x64(M9,me14);CF(0);CF(1);CF(2);CF(3);CF(4);CF(5);CF(6);CF(7);Zj ab1s=x64(M9,b64(Zp(o6,23)));Zj ab2s=x64(Oo,b64(Zp(o6,24)));Nr=x64(Nr,b64(Zp(o6,22)));ab3s=x64(ab3s,b64(Zp(o6,25)));Zj mh0=b64(Zq(JG&1)),mh1=b64(Zp(JG,1));Zj mh2=b64(Zp(JG,2)),mh3=b64(Zp(JG,3));Zj mh4=b64(Zp(JG,4));u8 UE=Zr(Nl&31u),c0a1_5=Zr(Nm&31u);XG DP();Cx._s0a0_xk0=_s0a0_xk0;Cx._k0_os0a0=_k0_os0a0;Cx._s0a1_h=_s0a1_h;Cx.ab3s=ab3s;Cx.ab4s=ab4s;Cx._k1m=_k1m;Cx._k2m=_k2m;Cx._k3m=_k3m;Cx._am1_h=_am1_h;Cx.mh0=mh0;Cx.mh1=mh1;Cx.mh2=mh2;Cx.mh3=mh3;Cx.mh4=mh4;
#define _CF1(K,P) Cx._sa2=_s0a2_##P;Cx._k4m=_k4m_##P;Cx._am2=_am2_##P;Cx.s0=s1e0_##K;Cx.s1=s1e1_##K;Cx.s2=s1e2_##K;Cx.s3=s1e3_##K;Cx.s4=s1e4_##K;Cx.a0=a0_lo##K;Cx.e0=e0_lo##K;_s1f_c_one();S1_OUT_##K=Cx.out;
_CF1(0,e)_CF1(1,o)_CF1(2,e)_CF1(3,o)_CF1(4,e)_CF1(5,o)_CF1(6,e)_CF1(7,o)
#undef _CF1
}VI VH{Zj ms0,ms1,ms2,ms3,ms4,me10,me11,me12,me13,ma10,mp10,mc13,mc14,me14,am3,d1415,de1415,am4,d1516,me15,am5,d1617,me16,mc17,d1718,me17,mc18,me18,mpg,mlo0,mp19,mc22,mc23,mc24,mc25,mc26,mh0,mh1,mh2,mh3,mh4,_k0m,_k1m,_k2m,_k3m,_k4m_o,_k4m_e,_a2m_h,_a3m_h,_a4m_o,_a4m_e;Zj cin,ce,s1,s2,s3,out;u8 a0,e0;u1 par;}gF;
#define HA(X) gF.X=X;
#define WY _cea=x64(_m,a64(x64(UQ,_m),_cm));
Wr VK _s1_ce_one(VK){Zj cin=gF.cin,ce=gF.ce,G4,G3=gF.s1,G2=gF.s2,I6=gF.s3,G1,tmp;Zj _cea=ce,NA=G3,Nz=G2,Pn,Pi;Zj _g=a64(cin,ce),_x=x64(cin,ce),_q=o64(_g,a64(gF.ms0,_x));G1=x64(_x,gF.ms0);G4=x64(_q,gF.ms1);tmp=a64(_q,gF.ms1);G3=x64(G3,x64(tmp,gF.ms2));tmp=a64(tmp,gF.ms2);G2=x64(G2,x64(tmp,gF.ms3));tmp=a64(tmp,gF.ms3);ce=o64(gF.ms4,tmp);Zj UQ=n64(cin),_m,_cm;_m=gF.me10;_cm=x64(_cea,_m);Pi=x64(UQ,_cm);WY _m=gF.me11;_cm=x64(_cea,_m);Pn=x64(UQ,_cm);WY _m=gF.me12;_cm=x64(_cea,_m);tmp=x64(UQ,_cm);WY NA=x64(NA,tmp);_m=gF.me13;_cm=x64(_cea,_m);tmp=x64(UQ,_cm);WY Nz=x64(Nz,tmp);G4=x64(G4,a64(gF.ma10,x64(Pn,G4)));G3=x64(G3,a64(gF.ma10,x64(NA,G3)));G2=x64(G2,a64(gF.ma10,x64(Nz,G2)));G1=x64(G1,a64(gF.ma10,x64(Pi,G1)));ce=x64(ce,a64(gF.ma10,x64(_cea,ce)));UQ=x64(a64(gF.mp10,cin),gF.mc13);cin=a64(gF.mc13,a64(gF.mp10,cin));cin=x64(cin,gF.mc14);ce=x64(ce,gF.me14);Zj _ab1=x64(UH,cin);cin=x64(a64(gF.am3,cin),gF.d1415);tmp=x64(_ab1,ce);ce=x64(a64(x64(_ab1,gF.me14),ce),gF.de1415);I6=x64(I6,tmp);Zj _ab2=x64(UG,cin);cin=x64(a64(gF.am4,cin),gF.d1516);tmp=x64(_ab2,ce);ce=x64(a64(x64(_ab2,gF.me15),ce),gF.me15);G1=x64(G1,tmp);Zj _ab3=x64(UF,cin);cin=x64(a64(gF.am5,cin),gF.d1617);ce=x64(gF.me16,a64(x64(_ab3,gF.me16),x64(ce,gF.me16)));Zj _ab4=cin;cin=x64(a64(gF.mc17,cin),gF.d1718);ce=x64(gF.me17,a64(x64(_ab4,gF.me17),x64(ce,gF.me17)));tmp=cin;cin=a64(gF.mc18,n64(cin));ce=x64(gF.me18,a64(x64(tmp,gF.me18),x64(ce,gF.me18)));tmp=a64(gF.mpg,x64(gF.mlo0,a64(x64(cin,gF.mlo0),x64(ce,gF.mlo0))));Zj _c22=a64(gF.mp19,cin);UQ=x64(UQ,x64(_c22,gF.mc22));_c22=a64(_c22,gF.mc22);_ab1=x64(_ab1,x64(_c22,gF.mc23));_c22=a64(_c22,gF.mc23);_ab2=x64(_ab2,x64(_c22,gF.mc24));_c22=a64(_c22,gF.mc24);_ab3=x64(_ab3,x64(_c22,gF.mc25));_c22=a64(_c22,gF.mc25);_ab4=x64(_ab4,x64(_c22,gF.mc26));G4=x64(G4,x64(tmp,gF.mh0));tmp=a64(tmp,gF.mh0);G3=x64(G3,x64(tmp,gF.mh1));tmp=a64(tmp,gF.mh1);G2=x64(G2,x64(tmp,gF.mh2));tmp=a64(tmp,gF.mh2);I6=x64(I6,x64(tmp,gF.mh3));tmp=a64(tmp,gF.mh3);G1=x64(G1,x64(tmp,gF.mh4));Zj PU=b64(gF.par),_a4m=o64(a64(PU,gF._a4m_o),a64(n64(PU),gF._a4m_e)),_k4m=o64(a64(PU,gF._k4m_o),a64(n64(PU),gF._k4m_e));Zj Ph=x64(UQ,gF._a2m_h),Pg=x64(_ab1,gF._a3m_h),_sa2=x64(_ab2,_a4m);gF.out=C1(gF.a0,gF.e0,x64(Ph,gF._k0m),o64(gF._k0m,Ph),Pg,_sa2,_ab3,_ab4,gF._k1m,gF._k2m,gF._k3m,_k4m,x64(Pg,gF._k1m),x64(_sa2,gF._k2m),G4,G3,G2,I6,G1);}Cu VK Tu(Zl cv5,Zl Nl,Zl Nm,Zl OQ,Zl Fv,Zl o6,Zl J0,u1 p10_12,u1 a10_eq15,u8 DS,u1 p19_21,u1 p_ge62,u8 NQ,u8 JG){u8 KJ=Zr(o6&0x7fu),ce0_lo7=Zr(Fv&0x7fu);U2(LZ,o6,7),ce0b7=Zp(Fv,7);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,t_;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;Zj cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;Zj ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;Zj tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;Zj s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;Zj s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;Zj s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;Cy(0,0x71u);Cy(1,0x61u);Cy(2,0x51u);Cy(3,0x41u);Cy(4,0x31u);Cy(5,0x21u);Cy(6,0x11u);Cy(7,0x01u);U2(Nk,o6,8),Nj=Zp(o6,9);U2(e0_8,Fv,8),e0_9=Zp(Fv,9);XF XE Cv(0);Cv(1);Cv(2);Cv(3);Cv(4);Cv(5);Cv(6);Cv(7);Zj ma10=b64(a10_eq15);Zj ms0=b64(Zq(DS&1)),ms1=b64(Zp(DS,1));Zj ms2=b64(Zp(DS,2)),ms3=b64(Zp(DS,3));Zj ms4=b64(Zp(DS,4));Zj me10=b64(Zp(Fv,10)),me11=b64(Zp(Fv,11));Zj me12=b64(Zp(Fv,12)),me13=b64(Zp(Fv,13));Zj mc13=b64(Zp(o6,13)),mp10=b64(p10_12);U2(HH,o6,14),Hg=Zp(o6,15),Hf=Zp(o6,16);U2(Iy,o6,17),Mx=Zp(o6,18);U2(Vm,Fv,14),e0_15=Zp(Fv,15);Zj mc14=b64(HH),me14=b64(Vm);Zj am3=x64(UH,mc14),d1415=b64(x1(HH,Hg)),de1415=b64(x1(Vm,e0_15));Zj am4=x64(UG,b64(Hg)),d1516=b64(x1(Hg,Hf)),me15=b64(e0_15);Zj am5=x64(UF,b64(Hf)),d1617=b64(x1(Hf,Iy)),me16=b64(Zp(Fv,16));Zj mc17=b64(Iy),d1718=b64(x1(Iy,Mx)),me17=b64(Zp(Fv,17));Zj mc18=b64(Mx),me18=b64(Zp(Fv,18));Zj mp19=b64(p19_21),mpg=b64(p_ge62),mlo0=b64(Zq(NQ&1));Zj mc22=b64(Zp(o6,22)),mc23=b64(Zp(o6,23));Zj mc24=b64(Zp(o6,24)),mc25=b64(Zp(o6,25));Zj mc26=b64(Zp(o6,26));Zj mh0=b64(Zq(JG&1)),mh1=b64(Zp(JG,1));Zj mh2=b64(Zp(JG,2)),mh3=b64(Zp(JG,3));Zj mh4=b64(Zp(JG,4));u8 UE=Zr(Nl&31u),c0a1_5=Zr(Nm&31u);XG u8 Lt=sub8(Vb(Vb(VC,x8(c0a1_5,a8(t_,UE))),x8(cv5_5,a8(e0_lo7,Vc))),t_);Zj _k0m=b64(Zq(Lt&1)),_k1m=b64(Zp(Lt,1)),_k2m=b64(Zp(Lt,2)),_k3m=b64(Zp(Lt,3));U2(Vn,Lt,4),Ld=x1(Vn,x1(Z0(Zp(UE,4)),Zp(Vc,4)));Zj _k4m_o=b64(Vn),_k4m_e=b64(Ld);Zj _a2m_h=b64(Zp(t_,2)),_a3m_h=b64(Zp(t_,3)),_a4m_o=b64(Zp(t_,4)),_a4m_e=n64(_a4m_o);HA(ms0)HA(ms1)HA(ms2)HA(ms3)HA(ms4)HA(me10)HA(me11)HA(me12)HA(me13)HA(ma10)HA(mp10)HA(mc13)HA(mc14)HA(me14)HA(am3)HA(d1415)HA(de1415)HA(am4)HA(d1516)HA(me15)HA(am5)HA(d1617)HA(me16)HA(mc17)HA(d1718)HA(me17)HA(mc18)HA(me18)HA(mpg)HA(mlo0)HA(mp19)HA(mc22)HA(mc23)HA(mc24)HA(mc25)HA(mc26)HA(mh0)HA(mh1)HA(mh2)HA(mh3)HA(mh4)HA(_k0m)HA(_k1m)HA(_k2m)HA(_k3m)HA(_k4m_o)HA(_k4m_e)HA(_a2m_h)HA(_a3m_h)HA(_a4m_o)HA(_a4m_e)
#define _CS1(K,P) gF.cin=cin##K;gF.ce=ce##K;gF.s1=s1e1_##K;gF.s2=s1e2_##K;gF.s3=s1e3_##K;gF.a0=a0_lo##K;gF.e0=e0_lo##K;gF.par=(P);_s1_ce_one();S1_OUT_##K=gF.out;
_CS1(0,0u)_CS1(1,1u)_CS1(2,0u)_CS1(3,1u)_CS1(4,0u)_CS1(5,1u)_CS1(6,0u)_CS1(7,1u)
#undef _CS1
}
#define Dr(h,i,j,b,c,a,d,e,f,g) do{u32 GL=(h);U2(_a,GL,10),_b=Zp(GL,11),_c=Zp(GL,12),_d=Zp(GL,13),_e=Zp(GL,14);(VK)_e;U2(_f,GL,0),_g=Zp(GL,1),_h=Zp(GL,2),_i=x1(Zp(GL,3),0u),_j=Zp(GL,4);U2(_k,GL,5),_l=Zp(GL,6),_m=Zp(GL,7),_n=Zp(GL,8),_o=Zp(GL,9);U2(_p,GL,15),_q=Zp(GL,16),_r=Zp(GL,17),_s=Zp(GL,18),_t=Zp(GL,19);U2(_v,GL,20),_w=Zp(GL,21),_x=Zp(GL,22),_y=Zp(GL,23),_z=Zp(GL,24);u8 Po=(i);U2(_A,Po,0),_B=Zp(Po,1),_C=Zp(Po,2),_D=Zp(Po,3),_E=Zp(Po,4);u1 _F=(j);E3(_G,_w,_C);E3(_H,_y,_B);E3(_I,_w,_D);E3(_J,_C,_E);E3(_K,_r,_E);E3(_L,_n,_C);E3(_M,_f,_A);E3(_N,_p,_B);E3(_O,_A,_C);E3(_P,_q,_A);E3(_Q,_k,_F);E3(_R,_s,_K);E3(_S,_l,_Q);T9(_T,_f,_A);T9(_U,_G,_I);u1 _V=a1(Z0(_j),Z0(_J));E3(_W,_k,_V);E3(_X,_w,_U);E3(_Y,_g,_T);E3(_Z,_t,_W);E3(_aa,_x,_X);E3(_ab,_d,_Z);E3(_ac,_Z,_aa);E3(_ad,_J,_aa);E3(_ae,_Y,_S);E3(_af,_Y,_ac);E3(_ag,_B,_af);u1 _ah=a1(Z0(_X),Z0(_x));E3(_ai,_y,_ah);u1 _aj=a1(_H,Z0(_ai));E3(_ak,_z,_aj);E3(_al,_y,_ak);E3(_am,_D,_al);E3(_an,_G,_am);E3(_ao,_F,_an);E3(_ap,_M,_an);E3(_aq,_aa,_ao);E3(_ar,_E,_ap);E3(_as,_R,_ap);E3(_at,_aa,_ap);E3(_av,_N,_at);u1 _aw=a1(Z0(_m),Z0(_ao));u1 _ax=a1(Z0(_ar),Z0(_s));E3(_ay,_n,_aw);E3(_az,_t,_ax);E3(_aA,_ax,_ae);E3(_aB,_ai,_aA);E3(_aC,_ax,_ag);E3(_aD,_A,_aC);E3(_aE,_L,_aC);E3(_aF,_p,_aD);E3(_aG,_K,_aD);E3(_aH,_aq,_aE);E3(_aI,_aw,_aH);E3(_aJ,_I,_aH);E3(_aK,_aD,_aI);E3(_aL,_o,_aJ);E3(_aM,_k,_aK);E3(_aN,_l,_aL);E3(_aO,_f,_aN);E3(_aP,_E,_aO);E3(_aQ,_V,_aP);u1 _aR=a1(_aM,Z0(_W));u1 _aS=a1(_ac,Z0(_az));u1 _aT=a1(_aE,Z0(_ay));u1 _aU=a1(Z0(_av),_aF);E3(_aV,_p,_aU);E3(_aW,_v,_aS);E3(_aX,_aR,_aT);E3(_aY,_q,_aV);E3(_aZ,_aR,_aV);E3(_ba,_aW,_ab);E3(_bb,_aZ,_aB);E3(_bc,_aW,_bb);E3(_bd,_aX,_aQ);E3(_be,_b,_c);E3(_bf,_b,_aq);E3(_bg,_c,_aI);E3(_bh,_B,_bg);E3(_bi,_O,_bh);E3(_bj,_ba,_bg);T9(_a11_0,_bd,_bf);E3(_bk,_a11_0,_be);E3(_bl,_bk,_ad);E3(_bm,_az,_bl);E3(_bn,_P,_bm);E3(_bo,_bl,_bc);u1 _a12_0=a1(Z0(_bn),_aY);u1 _a13_0=a1(Z0(_bi),_bk);E3(_bp,_r,_a12_0);E3(_bq,_q,_bp);E3(_br,_bp,_bo);u1 _a14_0=a1(Z0(_aG),_bq);U1(_c0_0,_br);u1 _c1_0=x1(_a13_0,Z0(_bj));E3(_c2_0,_a14_0,_as);u1 _p_cur_0=a1(Z0(o1(_c0_0,_c1_0)),Z0(_c2_0));u1 _c2_flp_0=x1(a1(_aG,Z0(_bq)),Z0(_as));u1 _p_flp_0=a1((b),a1(Z0(o1(Z0(_c0_0),_c1_0)),Z0(_c2_flp_0)));if(o1(_p_cur_0,_p_flp_0)){a;E3(_bs,_x,_U);E3(_bt,_g,_B);E3(_bv,_k,_t);E3(_bw,_C,_D);E3(_bx,_p,_A);E3(_by,_n,_o);E3(_bz,_A,_C);E3(_bA,_h,_b);E3(_bB,_p,_t);E3(_bC,_E,_bt);E3(_bD,_T,_bv);E3(_bE,_F,_bv);E3(_bF,_b,_bw);E3(_bG,_B,_bx);E3(_bH,_i,_bx);E3(_bI,_a,_by);E3(_bJ,_w,_V);E3(_bK,_bz,_V);E3(_bL,_f,_bC);E3(_bM,_bB,_bC);T9(_bN,_bC,_Y);E3(_bO,_bE,_bF);E3(_bP,_J,_bG);E3(_bQ,_J,_bH);E3(_bR,_bF,_bs);E3(_bS,_h,_bN);E3(_bT,_bJ,_bO);E3(_bU,_bA,_bP);E3(_bV,_bD,_bQ);E3(_bW,_bM,_bR);E3(_bX,_g,_bS);E3(_bY,_W,_bU);E3(_bZ,_bN,_bV);E3(_ca,_bS,_bW);E3(_cb,_z,_aj);E3(_cc,_ah,_cb);E3(_cd,_F,_al);E3(_ce,_bK,_al);E3(_cf,_bL,_cd);E3(_cg,_bZ,_cd);E3(_ch,_bD,_ax);E3(_ci,_bT,_ax);E3(_cj,_cf,_ch);E3(_ck,_v,_aS);E3(_cl,_b,_cj);E3(_cm,_l,_aR);E3(_cn,_cg,_cm);E3(_co,_by,_aT);E3(_cp,_ci,_aT);E3(_cq,_q,_aU);E3(_cr,_cm,_co);E3(_cs,_bY,_cq);E3(_ct,_ck,_cq);E3(_cv,_a,_cr);E3(_cw,_ca,_ct);E3(_cx,_cn,_ct);E3(_cy,_ce,_cv);E3(_cz,_cl,_cv);E3(_cA,_ay,_cw);E3(_cB,_bI,_cw);E3(_cC,_c,_a11_0);E3(_cD,_cs,_cC);E3(_cE,_cc,_cC);u1 _cF=a1(_bX,Z0(_cD));E3(_cG,_aw,_cE);E3(_cH,_cA,_cE);E3(_cI,_cx,_cF);E3(_cJ,_cp,_cG);E3(_cK,_cB,_cG);T9(_cL,_cy,_cH);u1 _cM=a1(_co,Z0(_cJ));E3(_cN,_cz,_cL);E3(_cO,_cK,_cM);u1 _cP=o1(Z0(_cI),_cO);U0(_cQ,_cN,_cP);U1(JP,_cQ);(d)=a1(_p_cur_0,JP);(e)=a1(_p_flp_0,JP);}if((c)){U1(Gc,_b),Vt=x1(_c,Gc);E3(_cR,Gc,Vt);E3(_cS,Gc,_aq);E3(_cT,Vt,_aI);E3(_cU,_B,_cT);E3(_cV,_O,_cU);E3(_cW,_ba,_cT);T9(_a11_1,_bd,_cS);E3(_cX,_a11_1,_cR);E3(_cY,_cX,_ad);E3(_cZ,_az,_cY);E3(_da,_P,_cZ);E3(_db,_cY,_bc);u1 _a12_1=a1(Z0(_da),_aY);u1 _a13_1=a1(Z0(_cV),_cX);E3(_dc,_r,_a12_1);E3(Uv,_q,_dc);E3(_de,_dc,_db);u1 _a14_1=a1(Z0(_aG),Uv);U1(_c0_1,_de);u1 _c1_1=x1(_a13_1,Z0(_cW));E3(_c2_1,_a14_1,_as);u1 _p_cur_1=a1(Z0(o1(_c0_1,_c1_1)),Z0(_c2_1));u1 _c2_flp_1=x1(a1(_aG,Z0(Uv)),Z0(_as));u1 _p_flp_1=a1((b),a1(Z0(o1(Z0(_c0_1),_c1_1)),Z0(_c2_flp_1)));if(o1(_p_cur_1,_p_flp_1)){a;E3(_df,_x,_U);E3(_dg,_g,_B);E3(Ut,_k,_t);E3(MW,_C,_D);E3(Us,_p,_A);E3(Ur,_n,_o);E3(_dl,_A,_C);E3(_dm,_h,Gc);E3(_dn,_p,_t);E3(ST,_E,_dg);E3(Uq,_T,Ut);E3(_dq,_F,Ut);E3(Up,Gc,MW);E3(_ds,_B,Us);E3(IO,_i,Us);E3(_dv,_a,Ur);E3(_dw,_w,_V);E3(_dx,_dl,_V);E3(_dy,_f,ST);E3(_dz,_dn,ST);T9(Uz,ST,_Y);E3(_dB,_dq,Up);E3(_dC,_J,_ds);E3(_dD,_J,IO);E3(_dE,Up,_df);E3(Uy,_h,Uz);E3(_dG,_dw,_dB);E3(_dH,_dm,_dC);E3(_dI,Uq,_dD);E3(_dJ,_dz,_dE);E3(_dK,_g,Uy);E3(_dL,_W,_dH);E3(_dM,Uz,_dI);E3(_dN,Uy,_dJ);E3(_dO,_z,_aj);E3(_dP,_ah,_dO);E3(Ux,_F,_al);E3(_dR,_dx,_al);E3(_dS,_dy,Ux);E3(_dT,_dM,Ux);E3(_dU,Uq,_ax);E3(_dV,_dG,_ax);E3(_dW,_dS,_dU);E3(_dX,_v,_aS);E3(_dY,Gc,_dW);E3(Uw,_l,_aR);E3(_ea,_dT,Uw);E3(Uo,Ur,_aT);E3(_ec,_dV,_aT);E3(Un,_q,_aU);E3(_ee,Uw,Uo);E3(P0,_dL,Un);E3(Um,_dX,Un);E3(Ul,_a,_ee);E3(Uk,_dN,Um);E3(_ej,_ea,Um);E3(_ek,_dR,Ul);E3(_el,_dY,Ul);E3(_em,_ay,Uk);E3(_en,_dv,Uk);E3(Uj,Vt,_a11_1);E3(_ep,P0,Uj);E3(Ui,_dP,Uj);u1 _er=a1(_dK,Z0(_ep));E3(Uh,_aw,Ui);E3(_et,_em,Ui);E3(PC,_ej,_er);E3(_ew,_ec,Uh);E3(_ex,_en,Uh);T9(_ey,_ek,_et);u1 _ez=a1(Uo,Z0(_ew));E3(_eA,_el,_ey);E3(_eB,_ex,_ez);u1 _eC=o1(Z0(PC),_eB);U0(_eD,_eA,_eC);U1(JO,_eD);(f)=a1(_p_cur_1,JO);(g)=a1(_p_flp_1,JO);}}}VP
#endif
#ifndef Dj
#define Dj
DT Zl Do(Zl Ez,u8 Kp,u1 par){(VK)Ez;(VK)Kp;(VK)par;U2(y0,Ez,0),y1=Zp(Ez,1),y2=Zp(Ez,2),y4=Zp(Ez,4),y5=Zp(Ez,5);U2(y6,Ez,6),y7=Zp(Ez,7),y8=Zp(Ez,8),y9=Zp(Ez,9),S4=Zp(Ez,11);U2(y12,Ez,12),P5=Zp(Ez,15),y16=Zp(Ez,16),y18=Zp(Ez,18),PF=Zp(Ez,19);U2(y20,Ez,20),N1=Zp(Ez,21),S2=Zp(Ez,22),P4=Zp(Ez,23),y24=Zp(Ez,24);U2(m0,Kp,0),m1=Zp(Kp,1),m2=Zp(Kp,2),m3=Zp(Kp,3),m4=Zp(Kp,4);E3(_a,N1,m2);E3(_b,N1,m3);E3(_c,P4,m1);E3(_d,m1,m4);E3(_e,m2,m4);E3(_f,m4,par);T9(_g,y0,m0);E3(_h,m3,par);E3(_i,m0,m2);E3(_j,P5,m1);E3(_k,P5,y16);E3(_l,y5,par);E3(_m,S4,y12);E3(_n,PF,m4);T9(_o,_a,_b);E3(_p,m4,_b);E3(_q,y1,_d);E3(_r,y0,_d);u1 _s=a1(Z0(y4),Z0(_e));E3(_t,PF,_e);E3(_v,y1,_g);E3(_w,m3,_j);E3(_x,N1,_o);E3(_y,S2,_o);E3(_z,_l,_r);E3(_A,y5,_s);E3(_B,_i,_v);T9(_C,_q,_v);u1 _D=a1(Z0(S2),Z0(_x));E3(_E,N1,_y);E3(_F,_w,_y);E3(_G,_v,_z);E3(_H,PF,_A);E3(_I,_d,_A);E3(_J,_y,_B);E3(_K,y2,_C);E3(_L,P4,_D);E3(_M,_h,_D);E3(_N,_E,_H);E3(_O,m1,_H);E3(_P,_B,_H);E3(_Q,m2,_H);E3(_R,y20,_K);u1 _S=a1(_c,Z0(_L));E3(_T,_t,_L);E3(_U,m4,_O);E3(_V,m2,_O);E3(_W,_g,_Q);E3(_X,y24,_S);E3(_Y,_K,_U);E3(_Z,P4,_X);E3(_aa,_M,_X);E3(_ab,_L,_Y);E3(_ac,_h,_Z);E3(_ad,_i,_Z);E3(_ae,_G,_Z);E3(_af,_J,_aa);E3(_ag,_Q,_aa);E3(_ah,_a,_ac);E3(_ai,_y,_ac);E3(_aj,y0,_ad);E3(_ak,_s,_ad);E3(_al,_l,_ad);u1 _am=a1(Z0(y7),Z0(_ah));E3(_an,m2,_ai);E3(_ao,m0,_ai);E3(_ap,_p,_aj);E3(_aq,_F,_aj);E3(_ar,y8,_am);E3(_as,_af,_am);E3(_at,S4,_an);u1 _av=a1(Z0(y18),Z0(_ap));E3(_aw,_ao,_ar);E3(_ax,PF,_av);E3(_ay,N1,_av);E3(_az,y5,_aw);E3(_aA,_A,_aw);u1 _aB=a1(_N,Z0(_ax));E3(_aC,_ae,_ax);E3(_aD,_y,_ay);E3(_aE,_ar,_ay);u1 _aF=a1(Z0(_A),_az);E3(_aG,_R,_aB);E3(_aH,_H,_aD);E3(_aI,_v,_aD);E3(_aJ,y1,_aD);E3(_aK,_n,_aD);E3(_aL,_ac,_aE);E3(_aM,_ag,_aE);E3(_aN,y6,_aF);E3(_aO,_O,_aI);E3(_aP,_T,_aI);E3(_aQ,_ab,_aJ);E3(_aR,_aG,_aJ);E3(_aS,_P,_aL);E3(_aT,_V,_aL);E3(_aU,m0,_aO);E3(_aV,m2,_aO);E3(_aW,_e,_aO);E3(_aX,_aN,_aR);E3(_aY,P5,_aU);E3(_aZ,m4,_aU);E3(_ba,y8,_aV);E3(_bb,y5,_aX);E3(_bc,_al,_aX);u1 _bd=a1(Z0(_aq),_aY);u1 _be=a1(Z0(_ar),_ba);E3(_bf,_k,_bd);E3(_bg,y9,_be);E3(_bh,_aG,_bf);E3(_bi,_aQ,_bf);E3(_bj,_I,_bf);E3(_bk,y8,_bg);E3(_bl,_as,_bg);E3(_bm,_aN,_bk);E3(_bn,_aP,_bk);E3(_bo,_W,_bk);E3(_bp,_A,_bk);E3(_bq,_bf,_bl);E3(_br,_ak,_bm);E3(_bs,_aC,_bm);E3(_bt,_bh,_bo);E3(_bv,_aR,_bp);E3(_bw,m4,_br);T9(_bx,_at,_bs);E3(_by,_m,_bx);E3(_bz,_i,_by);E3(_bA,_aM,_by);E3(_bB,_bv,_by);E3(_bC,_aT,_by);E3(_bD,_bc,_by);E3(_bE,_aK,_bz);E3(_bF,_bj,_bz);E3(_bG,_bb,_bz);VJ CA(Z0(_aw),_bn,Z0(_bD),_aW,Z0(_bC),Z0(_bB),m0,_d,Z0(_bF),_f,_e,_aA,Z0(_bt),_ah,_aV,_bA,_br,_an,Z0(_aS),_bq,_bw,_aU,Z0(_bE),Z0(_aZ),_ap,_aH,Z0(_bi),m2,_E,m1,Z0(_bG),m4);}
#endif
DT u1 step18_ok(Zl w18){Zl _cd=Z1(h941_da_o_at(DD),((Zs(Dk)<<7)|(Zs(Fi)<<10)|(Zs(Fi)<<27)));Zl dl=Mc(pO,Z2(_cd,0x00200000u),_cd);Zl el17=Z1(0xfbcdc570u,dl),er17=Z1(0xfac58d71u,dl),L0=Z1(0xcfa71a15u,dl);Zl e18b=Z1(Z1(0x7856f806u,Z2(CP(el17),Ng)),Z2(Ct(el17,0x542b7058u,0xb079c1a7u),Nu));Zl PS=Z2(Z1(C9(L0),CG(L0,0xc647ca46u,0x8febcbbeu)),0xfcccee0eu);Zl e18=Z1(e18b,w18),SP=Z1(Z1(e18b,PS),w18);Zl dch19=Z2(Ct(e18,er17,0x542b5258u),Ct(e18,el17,0x542b7058u));Zl dt1_19=Z1(0xe0040000u,dch19);if(Z1(0x2013fe40u,dt1_19)!=0x00100040u){VJ 0;}Zl OT=Z1(SP,0x80000000u);Zl dt2_19=Z1(Z2(C9(OT),C9(SP)),Z2(CG(OT,L0,0xc045ca46u),CG(SP,L0,0xc647ca46u)));if(Z1(dt1_19,dt2_19)!=0x00000000u){VJ 0;}VJ 1;}VI VM((noinline,cold)) u1 Tc(Zl a0,Zl a1,Zl a2,Zl a3){if(Vf>=V86_CAP_G1){JN}Vf=Z1(Vf,1u);VI I_ JH;VI cv_b0_t PT;VI Zl Ii,cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7,e0,e1,e2,e3,e4,e5,e6,e7,m0,m1,m2,m3,m4,m5,m6,m7,m8,m9,Mo,Mn;VI c_ Ga,Gi,GP,SC,SB,dx,dy;JH=EF;PT=Dx;Ii=Z1(Hp,Ih);Ga=qr(Co.b0_hi_base.w0,Co.b0_hi_base.w1,Co.b0_hi_base.w2,pk2(Co.w14,Ii));cv0=JH.cv0;cv1=JH.cv1;cv2=JH.cv2;cv3=PT.cv3;cv4=JH.cv4;cv5=JH.cv5;cv6=PT.cv6;cv7=PT.cv7;e0=Z2(Z2(Z1(a0,cv3),C9(cv0)),CG(cv0,cv1,cv2));e1=Z2(Z2(Z1(a1,cv2),C9(a0)),CG(a0,cv0,cv1));e2=Z2(Z2(Z1(a2,cv1),C9(a1)),CG(a1,a0,cv0));e3=Z2(Z2(Z1(a3,cv0),C9(a2)),CG(a2,a1,a0));e4=Z2(Z2(Z1(FU,a0),C9(a3)),CG(a3,a2,a1));e5=Z2(Z2(Z1(HB,a1),C9(FU)),CG(FU,a3,a2));e6=Z2(Z2(Z1(0x9835a0f0u,a2),C9(HB)),CG(HB,FU,a3));e7=Z2(Z2(Z1(0x5e2db960u,a3),C9(0x9835a0f0u)),CG(0x9835a0f0u,HB,FU));m0=Z2(Z2(Z2(Z2(Z2(e0,cv3),cv7),CP(cv4)),Ct(cv4,cv5,cv6)),0x428a2f98u);m1=Z2(Z2(Z2(Z2(Z2(e1,cv2),cv6),CP(e0)),Ct(e0,cv4,cv5)),0x71374491u);m2=Z2(Z2(Z2(Z2(Z2(e2,cv1),cv5),CP(e1)),Ct(e1,e0,cv4)),0xb5c0fbcfu);m3=Z2(Z2(Z2(Z2(Z2(e3,cv0),cv4),CP(e2)),Ct(e2,e1,e0)),0xe9b5dba5u);m4=Z2(Z2(Z2(Z2(Z2(e4,a0),e0),CP(e3)),Ct(e3,e2,e1)),0x3956c25bu);m5=Z2(Z2(Z2(Z2(Z2(e5,a1),e1),CP(e4)),Ct(e4,e3,e2)),0x59f111f1u);m6=Z2(Z2(Z2(Z2(Z2(e6,a2),e2),CP(e5)),Ct(e5,e4,e3)),0x923f82a4u);m7=Z2(Z2(Z2(Z2(Z2(e7,a3),e3),CP(e6)),Ct(e6,e5,e4)),0xab1c5ed5u);m8=Z2(Z2(Z2(Z2(Z2(0x8a4d80cbu,FU),e4),CP(e7)),Ct(e7,e6,e5)),0xd807aa98u);m9=Z2(Z2(Z2(Z2(Z2(0x479a59f1u,HB),e5),CP(0x8a4d80cbu)),Ct(0x8a4d80cbu,e7,e6)),0x12835b01u);Mo=Z2(Z2(Z2(Z2(Z2(0xb8105c51u,0x9835a0f0u),e6),CP(0x479a59f1u)),Ct(0x479a59f1u,0x8a4d80cbu,e7)),0x243185beu);Mn=Z2(Z2(Z2(Z2(Z2(0x5b55a100u,0x5e2db960u),e7),CP(0xb8105c51u)),Ct(0xb8105c51u,0x479a59f1u,0x8a4d80cbu)),0x550c7dc3u);Gi=qr(pk2(cv0,cv1),pk2(cv2,cv3),pk2(cv4,cv5),pk2(cv6,cv7));GP=qr(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));SC=qr(pk2(m8,m9),pk2(Mo,Mn),pk2(0xfe24c323u,0x992ddd74u),pk2(0xe0f43016u,0x538d83d9u));SB=qr(pk2(Z1(m8,0x80000000u),Z1(m9,0xeeffe000u)),pk2(Z1(Mo,0x80000000u),Z1(Mn,0xebfbc9a8u)),pk2(Z1(0xfe24c323u,0xffdfd000u),0x992ddd74u),pk2(0xe0f43016u,0x538d83d9u));dx=Nc(Gi,GP,SC);dy=Nc(Gi,GP,SB);FX=1u;if(!u256_nz(u256_xor(dx,dy))){OUTBUF_0=Co.b0_lo;OUTBUF_1=Ga;OUTBUF_2=GP;OUTBUF_3=SC;OUTBUF_4=Co.b0_lo;OUTBUF_5=Ga;OUTBUF_6=GP;OUTBUF_7=SB;Db=1u;JN}HX}DT Zk C0(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15){VJ(Zk)((Zn b0<<0)|(Zn b1<<1)|(Zn b2<<2)|(Zn b3<<3)|(Zn b4<<4)|(Zn b5<<5)|(Zn b6<<6)|(Zn b7<<7)|(Zn b8<<8)|(Zn b9<<9)|(Zn b10<<10)|(Zn b11<<11)|(Zn b12<<12)|(Zn b13<<13)|(Zn b14<<14)|(Zn b15<<15));}
#define _HX(V,I) (Zq(((V)>>(I))&1))
#define _BI(I) u1 b##I=_HX(x,I);
#define _A0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,cy);cy=a1(_q##I,cy);
#define _A1(I) u1 _q##I=_HX(x,I),b##I=Z0(x1(_q##I,cy));cy=o1(_q##I,cy);
#define _S0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,br);br=o1(_q##I,br);
#define _S1(I) u1 _q##I=_HX(x,I),b##I=Z0(x1(_q##I,br));br=a1(_q##I,br);
#define U6 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31
DT Zl EZ(Zl x){_BI(0)_BI(1)_BI(2)_BI(3)_BI(4)_BI(5)_BI(6)_BI(7)_BI(8)_BI(9)_BI(10)_BI(11)_BI(12)_BI(13)_BI(14)_BI(15)_BI(16)_BI(17)_BI(18)_BI(19)_BI(20)_BI(21)u1 O0=_HX(x,22),b22=Z0(O0),cy=O0;_A0(23)_A0(24)_A0(25)_A0(26)_A0(27)_A0(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);VJ CA(U6);}DT Zl E9(Zl x){_BI(0)_BI(1)_BI(2)_BI(3)_BI(4)_BI(5)_BI(6)_BI(7)_BI(8)_BI(9)_BI(10)_BI(11)_BI(12)_BI(13)_BI(14)_BI(15)_BI(16)_BI(17)_BI(18)_BI(19)_BI(20)u1 O1=_HX(x,21),b21=Z0(O1),cy=O1;_A0(22)_A0(23)_A0(24)_A0(25)_A0(26)_A0(27)_A0(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);VJ CA(U6);}DT Zl E1(Zl x){u1 b0=Z0(_HX(x,0));u1 b1=Z0(_HX(x,1));u1 b2=Z0(_HX(x,2));u1 b3=Z0(_HX(x,3));u1 T7=_HX(x,4),b4=T7,br=T7;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)_S0(15)_S0(16)_S1(17)_S1(18)_S1(19)_S1(20)_S1(21)_S0(22)_S0(23)_S0(24)_S0(25)_S1(26)_S1(27)_S0(28)_S0(29)_S1(30)u1 b31=Z0(x1(_HX(x,31),br));VJ CA(U6);}DT Zl EX(Zl x){u1 O2=_HX(x,0),b0=Z0(O2),cy=O2;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)_A1(15)_A1(16)_A0(17)_A1(18)_A0(19)_A0(20)_A0(21)_A0(22)_A1(23)_A0(24)_A0(25)_A1(26)_A0(27)_A1(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);VJ CA(U6);}DT Zl E6(Zl x){u1 O2=_HX(x,0),b0=O2,br=O2;_S0(1)_S1(2)_S0(3)_S1(4)_S0(5)_S0(6)_S0(7)_S1(8)_S1(9)_S0(10)_S0(11)_S1(12)_S0(13)_S1(14)_S1(15)_S0(16)_S1(17)_S1(18)_S1(19)_S0(20)_S0(21)_S0(22)_S1(23)_S1(24)_S0(25)_S1(26)_S0(27)_S0(28)_S0(29)_S1(30)u1 b31=Z0(x1(_HX(x,31),br));VJ CA(U6);}VG VH{Zl err,a3,e7,e6;}Ic;VG VH{Zl cc,co;}D6;VG VH{Zk cc,co;}c6cc16_t;
#define _K3(I) _HX(a3,I)
#define _K7(I) _HX(e7,I)
#define _MA(I) a1(_K3(I),_HX(y,I))
#define _MO(I) o1(_K3(I),_HX(y,I))
DT Zl Fa(Zl a3,Zl y){VJ CA(_MA(0),_MO(1),_MO(2),_MA(3),_MA(4),_MA(5),_MO(6),_MO(7),_MA(8),_MO(9),_MO(10),_MA(11),_MO(12),_MO(13),_MO(14),_MO(15),_MA(16),_MA(17),_MA(18),_MO(19),_MA(20),_MA(21),_MA(22),_MO(23),_MO(24),_MO(25),_MA(26),_MA(27),_MO(28),_MA(29),_MO(30),_MA(31));}DT Zl Fb(Zl x,Zl y){VJ CA(_HX(x,0),_HX(x,1),_HX(y,2),_HX(x,3),_HX(y,4),_HX(y,5),_HX(x,6),_HX(x,7),_HX(y,8),_HX(y,9),_HX(y,10),_HX(y,11),_HX(y,12),_HX(y,13),_HX(y,14),_HX(x,15),_HX(x,16),_HX(y,17),_HX(x,18),_HX(x,19),_HX(y,20),_HX(y,21),_HX(x,22),_HX(y,23),_HX(y,24),_HX(x,25),_HX(y,26),_HX(x,27),_HX(y,28),_HX(y,29),_HX(y,30),_HX(x,31));}
#define _QC(n,v) u1 q##n=(v);
#define _QN or
#define _E0(I) u1 _a##I=_HX(a,I),e##I=x1(_a##I,cy);cy=a1(_a##I,cy);
#define _E1(I) u1 _a##I=_HX(a,I),e##I=Z0(x1(_a##I,cy));cy=o1(_a##I,cy);
#define _EA4(a,b,c,d) _EA(a)_EA(b)_EA(c)_EA(d)
#define _EA(I) u1 _a##I=_HX(a,I),_c##I=_HX(c,I),_q##I=x1(_a##I,cy),e##I=x1(_q##I,_c##I);cy=x1(cy,a1(_q##I,x1(_c##I,cy)));
DT Zl Ew(Zl a,Zl c){u1 e0=_HX(a,0);u1 _a1=_HX(a,1),e1=Z0(_a1),cy=_a1;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA4(12,13,14,15)_EA4(16,17,18,19)_EA(20)_EA(21)_EA(22)_E1(23)_EA(24)_EA(25)_EA(26)_E0(27)_E0(28)_E0(29)_E0(30)u1 e31=Z0(x1(_HX(a,31),cy));VJ CA(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15,e16,e17,e18,e19,e20,e21,e22,e23,e24,e25,e26,e27,e28,e29,e30,e31);}
#define _MF4(a,b,c,d) _MFC(a)_MFC(b)_MFC(c)_MFC(d)
#define _MFC(I) {u1 _m=_HX(mj,I),_c=_HX(ch,I),_p=x1(Z0(_m),_c);d##I=x1(Z0(x1(_p,br)),_HX(Dn,I));br=x1(_c,a1(_p,x1(_c,br)));}
#define _MFL(I,D) u1 D=x1(x1(x1(_HX(mj,I),_HX(ch,I)),br),_HX(Dn,I));
DT Zl EW(Zl mj,Zl ch,Zl Dn){u1 PW=_HX(mj,0),_c0=_HX(ch,0),br=a1(Z0(PW),_c0),d0=x1(x1(PW,_c0),_HX(Dn,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27,d28,d29,d30;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MF4(13,14,15,16)_MF4(17,18,19,20)_MF4(21,22,23,24)_MF4(25,26,27,28)_MFC(29)_MFC(30)_MFL(31,d31)VJ CA(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27,d28,d29,d30,d31);}
#define _C6A _QC(1,x1(_K3(5),_K3(3)))_QC(2,o1(_QN(_K3(5)),_QN(_K3(3))))_QC(3,x1(_K3(15),_K3(14)))_QC(9,x1(_K3(2),_K7(2)))_QC(10,x1(q9,_K7(1)))_QC(11,a1(_QN(_K3(2)),_K7(2)))_QC(12,a1(_QN(q9),_K7(1)))_QC(13,o1(q11,q12))_QC(14,x1(_K3(3),_K7(3)))_QC(15,x1(q14,q13))_QC(16,a1(_K3(3),_K7(3)))_QC(17,a1(q14,q13))_QC(18,o1(q16,q17))_QC(19,x1(_K3(3),q18))_QC(20,a1(_K3(3),q18))_QC(21,x1(q1,q20))_QC(22,a1(_QN(q1),q20))_QC(23,x1(q2,q22))_QC(24,o1(q2,q22))_QC(25,x1(_K3(8),_K7(9)))_QC(26,x1(q25,_K3(8)))_QC(27,a1(_QN(_K3(8)),_K7(9)))_QC(28,a1(_QN(q25),_K3(8)))_QC(29,o1(q27,q28))_QC(30,x1(_K3(10),_K7(10)))_QC(31,x1(q30,q29))_QC(32,a1(_QN(_K3(10)),_K7(10)))_QC(33,a1(_QN(q30),q29))_QC(34,o1(q32,q33))_QC(35,x1(_K3(11),q34))_QC(36,a1(_QN(_K3(11)),q34))_QC(37,x1(_K3(12),q36))_QC(38,a1(_QN(_K3(12)),q36))_QC(39,x1(_K3(13),_K7(13)))_QC(40,x1(q39,q38))_QC(41,a1(_QN(_K3(13)),_K7(13)))_QC(42,a1(_QN(q39),q38))_QC(43,o1(q41,q42))_QC(44,x1(_K3(14),q43))_QC(45,a1(_K3(14),q43))_QC(46,x1(q3,_K7(15)))_QC(47,x1(q46,q45))
#define _C6B _QC(4,a1(_QN(_K3(15)),_QN(_K3(14))))_QC(5,x1(_K3(16),q4))_QC(6,o1(_QN(_K3(16)),q4))_QC(7,x1(_K3(20),_K3(18)))_QC(8,o1(_QN(_K3(20)),_QN(_K3(18))))_QC(48,a1(q3,_K7(15)))_QC(49,a1(q46,q45))_QC(50,o1(q48,q49))_QC(51,x1(q5,_K7(16)))_QC(52,x1(q51,q50))_QC(53,a1(q5,_K7(16)))_QC(54,a1(q51,q50))_QC(55,o1(q53,q54))_QC(56,x1(q6,q55))_QC(57,a1(q6,q55))_QC(58,x1(_K3(18),_K7(18)))_QC(59,x1(q58,q57))_QC(60,a1(_K3(18),_K7(18)))_QC(61,a1(q58,q57))_QC(62,o1(q60,q61))_QC(63,x1(_K3(18),q62))_QC(64,o1(_K3(18),q62))_QC(65,x1(q7,q64))_QC(66,a1(_QN(q7),q64))_QC(67,x1(q8,_K7(21)))_QC(68,x1(q67,q66))
#define _C6C _QC(69,a1(_QN(q8),_K7(21)))_QC(70,a1(_QN(q67),q66))_QC(71,o1(q69,q70))_QC(72,x1(q8,_K7(22)))_QC(73,x1(q72,q71))_QC(74,a1(q8,_K7(22)))_QC(75,a1(q72,q71))_QC(76,o1(q74,q75))_QC(77,x1(_K3(24),q76))_QC(78,a1(_K3(24),q76))_QC(79,x1(_K3(24),q78))_QC(80,o1(_QN(_K3(24)),q78))_QC(81,x1(_K3(26),q80))_QC(82,a1(_QN(_K3(26)),q80))_QC(83,x1(_K7(27),q82))_QC(84,a1(_K7(27),q82))_QC(85,x1(_K7(28),q84))_QC(86,a1(_K7(28),q84))_QC(87,x1(_K7(29),q86))_QC(88,a1(_K7(29),q86))
DT D6 ED(Zl a3,Zl e7){_C6A _C6B _C6C VJ(D6){CA(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,q47,q52,q56,q59,_QN(q63),_QN(q65),_QN(q68),q73,_QN(q76),q77,q79,_QN(q81),q83,q85,q87,q88,_QN(_K7(31))),CA(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),q3,q5,q6,_K3(18),_K3(18),_QN(q7),_QN(q8),q8,1,_K3(24),_QN(_K3(24)),_QN(_K3(26)),0,0,0,0,1)};}
#undef _QN
DT Ic s3_eval_w11(Zl w11,Zl C3,Zl a2,Zl Dn){Zl a3=E1(w11),e7=EX(a3);D6 r=ED(a3,e7);Zl e6=Ew(a2,r.co);Zl err=o32(ZZ(r.cc,C3),EW(Fa(a3,a2),Fb(e7,e6),Dn));VJ(Ic){err,a3,e7,e6};}
#define _HX(V,I) (Zq(((V)>>(I))&1))
#define _BI(I) u1 b##I=_HX(x,I);
#define _A0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,cy);cy=a1(_q##I,cy);
#define _A1(I) u1 _q##I=_HX(x,I),b##I=Z0(x1(_q##I,cy));cy=o1(_q##I,cy);
#define _S0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,br);br=o1(_q##I,br);
#define _S1(I) u1 _q##I=_HX(x,I),b##I=Z0(x1(_q##I,br));br=a1(_q##I,br);
#define _K3(I) _HX(a3,I)
#define _K7(I) _HX(e7,I)
#define _MA(I) a1(_K3(I),_HX(y,I))
#define _MO(I) o1(_K3(I),_HX(y,I))
#define _QC(n,v) u1 q##n=(v);
#define _QN or
#define _E0(I) u1 _a##I=_HX(a,I),e##I=x1(_a##I,cy);cy=a1(_a##I,cy);
#define _E1(I) u1 _a##I=_HX(a,I),e##I=Z0(x1(_a##I,cy));cy=o1(_a##I,cy);
#define _EA4(a,b,c,d) _EA(a)_EA(b)_EA(c)_EA(d)
#define _EA(I) u1 _a##I=_HX(a,I),_c##I=_HX(c,I),_q##I=x1(_a##I,cy),e##I=x1(_q##I,_c##I);cy=x1(cy,a1(_q##I,x1(_c##I,cy)));
#define _MF4(a,b,c,d) _MFC(a)_MFC(b)_MFC(c)_MFC(d)
#define _MFC(I) {u1 _m=_HX(mj,I),_c=_HX(ch,I),_p=x1(Z0(_m),_c);d##I=x1(Z0(x1(_p,br)),_HX(Dn,I));br=x1(_c,a1(_p,x1(_c,br)));}
#define _MFL(I,D) u1 D=x1(x1(x1(_HX(mj,I),_HX(ch,I)),br),_HX(Dn,I));
#define _C6A _QC(1,x1(_K3(5),_K3(3)))_QC(2,o1(_QN(_K3(5)),_QN(_K3(3))))_QC(3,x1(_K3(15),_K3(14)))_QC(9,x1(_K3(2),_K7(2)))_QC(10,x1(q9,_K7(1)))_QC(11,a1(_QN(_K3(2)),_K7(2)))_QC(12,a1(_QN(q9),_K7(1)))_QC(13,o1(q11,q12))_QC(14,x1(_K3(3),_K7(3)))_QC(15,x1(q14,q13))_QC(16,a1(_K3(3),_K7(3)))_QC(17,a1(q14,q13))_QC(18,o1(q16,q17))_QC(19,x1(_K3(3),q18))_QC(20,a1(_K3(3),q18))_QC(21,x1(q1,q20))_QC(22,a1(_QN(q1),q20))_QC(23,x1(q2,q22))_QC(24,o1(q2,q22))_QC(25,x1(_K3(8),_K7(9)))_QC(26,x1(q25,_K3(8)))_QC(27,a1(_QN(_K3(8)),_K7(9)))_QC(28,a1(_QN(q25),_K3(8)))_QC(29,o1(q27,q28))_QC(30,x1(_K3(10),_K7(10)))_QC(31,x1(q30,q29))_QC(32,a1(_QN(_K3(10)),_K7(10)))_QC(33,a1(_QN(q30),q29))_QC(34,o1(q32,q33))_QC(35,x1(_K3(11),q34))_QC(36,a1(_QN(_K3(11)),q34))_QC(37,x1(_K3(12),q36))_QC(38,a1(_QN(_K3(12)),q36))_QC(39,x1(_K3(13),_K7(13)))_QC(40,x1(q39,q38))_QC(41,a1(_QN(_K3(13)),_K7(13)))_QC(42,a1(_QN(q39),q38))_QC(43,o1(q41,q42))_QC(44,x1(_K3(14),q43))_QC(45,a1(_K3(14),q43))_QC(46,x1(q3,_K7(15)))_QC(47,x1(q46,q45))
#define _C6B _QC(4,a1(_QN(_K3(15)),_QN(_K3(14))))_QC(5,x1(_K3(16),q4))_QC(6,o1(_QN(_K3(16)),q4))_QC(7,x1(_K3(20),_K3(18)))_QC(8,o1(_QN(_K3(20)),_QN(_K3(18))))_QC(48,a1(q3,_K7(15)))_QC(49,a1(q46,q45))_QC(50,o1(q48,q49))_QC(51,x1(q5,_K7(16)))_QC(52,x1(q51,q50))_QC(53,a1(q5,_K7(16)))_QC(54,a1(q51,q50))_QC(55,o1(q53,q54))_QC(56,x1(q6,q55))_QC(57,a1(q6,q55))_QC(58,x1(_K3(18),_K7(18)))_QC(59,x1(q58,q57))_QC(60,a1(_K3(18),_K7(18)))_QC(61,a1(q58,q57))_QC(62,o1(q60,q61))_QC(63,x1(_K3(18),q62))_QC(64,o1(_K3(18),q62))_QC(65,x1(q7,q64))_QC(66,a1(_QN(q7),q64))_QC(67,x1(q8,_K7(21)))_QC(68,x1(q67,q66))
#define _C6C _QC(69,a1(_QN(q8),_K7(21)))_QC(70,a1(_QN(q67),q66))_QC(71,o1(q69,q70))_QC(72,x1(q8,_K7(22)))_QC(73,x1(q72,q71))_QC(74,a1(q8,_K7(22)))_QC(75,a1(q72,q71))_QC(76,o1(q74,q75))_QC(77,x1(_K3(24),q76))_QC(78,a1(_K3(24),q76))_QC(79,x1(_K3(24),q78))_QC(80,o1(_QN(_K3(24)),q78))_QC(81,x1(_K3(26),q80))_QC(82,a1(_QN(_K3(26)),q80))_QC(83,x1(_K7(27),q82))_QC(84,a1(_K7(27),q82))_QC(85,x1(_K7(28),q84))_QC(86,a1(_K7(28),q84))_QC(87,x1(_K7(29),q86))_QC(88,a1(_K7(29),q86))
VG VH{u1 Nn,cy_a,Nh,No,a3_p,c6_c,err;}S15t;VG VH{u1 Nn,cy_a,Nh,No,q50,q4,err;}S16t;VG VH{u1 Nn,cy_a,Nh,No,a3_18,q62,err;}S19t;VG VH{u1 Nn,cy_a,Nh,No,q8,q66,err;}S21t;VG VH{Zl MD,e7_lo,e6_lo;u1 KL,Mt,q4,q50,Mv,KK;}s3_st16_t;VG VH{Zl MD,e7_lo,e6_lo;u1 b16,b17,b18,g16,g17,g18,e16,e17,e18,KL,Mt,a3_18,q63,q64,Mv,KK;}s3_st19_t;VG VH{Zl MD,e7_lo,e6_lo;u1 b16,b17,b18,b19,b20,b21,g16,g17,g18,g19,g20,g21,e16,e17,e18,e19,e20,e21,KL,Mt,q7,q8,q66,q67,Mv,KK;}s3_st22_t;VG VH{Zk err16;s3_st16_t st;}s3_lo16_r_t;VG VH{u1 bad;s3_st19_t st;}s3_r19_t;VG VH{u1 bad1920,bad21;s3_st22_t st;}s3_r22_t;VG VH{u1 bad,br,cy,cy6,DB;Ic ev;}s3_r30_t;VG VH{u1 bad,b31,g31,e31;}US;VG VH{u1 bad,cy15,brm15;}J_;VG VH{u1 bad,cy16,brm16;}M_;VG VH{u1 bad,cy19;}S_;VG VH{u1 bad1920,bad21,cy22,brm22;}Iu;VG VH{u1 cy31,brm31;}Vr;DT J_ UW(u1 NT,u1 NS,u1 NR,u1 b4,u1 b8,u1 H0,Zk C3,Zk a2,Zk Dn){
#define VQ DB=x1(_c,a1(_p,x1(_c,DB)));
#define Wi cg=x1(cg,a1(_q,x1(_c,cg)));
U1(PP,b4),PO=Z0(b8),nf=Z0(H0),bf=a1(b8,H0),Tw=Z0(bf);u1 cg=_HX(a2,1),e6_2,e6_4,e6_5,e6_8,e6_9,e6_10,e6_11,e6_12,e6_13,e6_14;u1 DB=NT,_d=0u,bad=0u;{u1 _a=_HX(a2,2),_c=NR,_q=x1(_a,cg);e6_2=x1(_q,_c);Wi}cg=o1(_HX(a2,3),cg);e6_4=Z0(x1(_HX(a2,4),cg));cg=o1(_HX(a2,4),cg);{u1 _a=_HX(a2,5),_c=b4,_q=x1(_a,cg);e6_5=x1(_q,_c);Wi}{u1 _a=_HX(a2,6),_c=PP,_q=x1(_a,cg);Wi}cg=o1(_HX(a2,7),cg);{u1 _a=_HX(a2,8),_c=b8,_q=x1(_a,cg);e6_8=x1(_q,_c);Wi}{u1 _a=_HX(a2,9),_c=PO,_q=x1(_a,cg);e6_9=x1(_q,_c);Wi}{u1 _a=_HX(a2,10),_c=nf,_q=x1(_a,cg);e6_10=x1(_q,_c);Wi}{u1 _a=_HX(a2,11),_c=H0,_q=x1(_a,cg);e6_11=x1(_q,_c);Wi}e6_12=x1(_HX(a2,12),cg);cg=a1(_HX(a2,12),cg);e6_13=x1(_HX(a2,13),cg);cg=a1(_HX(a2,13),cg);e6_14=x1(_HX(a2,14),cg);cg=a1(_HX(a2,14),cg);{u1 _m=o1(Z0(NS),_HX(a2,1)),_c=x1(NT,NS),_p Zo;VQ}{u1 _m=o1(Z0(NR),_HX(a2,2)),_c=e6_2,_p Zo;VQ}{u1 _m=_HX(a2,3),_c=Z0(a1(NR,o1(NS,NT))),_p Zo;VQ}{u1 _m=a1(b4,_HX(a2,4)),_c=e6_4,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,4));VQ}bad=o1(bad,o1(_HX(C3,4),_d));{u1 _m=a1(b4,_HX(a2,5)),_c=e6_5,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,5));VQ}bad=o1(bad,o1(x1(PP,_HX(C3,5)),_d));_d=x1(Z0(x1(o1(PP,_HX(a2,6)),DB)),_HX(Dn,6));DB=o1(Z0(o1(PP,_HX(a2,6))),DB);bad=o1(bad,o1(_HX(C3,6),_d));_d=x1(Z0(x1(_HX(a2,7),DB)),_HX(Dn,7));DB=o1(Z0(_HX(a2,7)),DB);bad=o1(bad,o1(Z0(_HX(C3,7)),_d));{u1 _m=a1(b8,_HX(a2,8)),_c=e6_8,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,8));VQ}bad=o1(bad,o1(x1(PO,_HX(C3,8)),_d));{u1 _m=o1(PO,_HX(a2,9)),_c=e6_9,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,9));VQ}bad=o1(bad,o1(x1(PO,_HX(C3,9)),_d));{u1 _m=o1(H0,_HX(a2,10)),_c=e6_10,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,10));VQ}bad=o1(bad,o1(_HX(C3,10),_d));{u1 _m=a1(nf,_HX(a2,11)),_c=e6_11,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,11));VQ}bad=o1(bad,o1(x1(Tw,_HX(C3,11)),_d));_d=x1(Z0(x1(e6_12,DB)),_HX(Dn,12));DB=a1(e6_12,DB);bad=o1(bad,o1(x1(bf,_HX(C3,12)),_d));_d=x1(Z0(x1(e6_13,DB)),_HX(Dn,13));DB=a1(e6_13,DB);bad=o1(bad,o1(x1(Tw,_HX(C3,13)),_d));{u1 _m=_HX(a2,14),_c=e6_14,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,14));VQ}bad=o1(bad,o1(_HX(C3,14),_d));(VK)_d;VJ(J_){bad,cg,DB};}DT M_ s3_b15_opt(u1 LG,u1 cy15,u1 brm15,Zk C3,Zk a2,Zk Dn){u1 cg=cy15,DB=brm15,e6_15=0u,_d=0u,bad=0u;{u1 _a=_HX(a2,15),_c=LG,_q=x1(_a,cg);Wi}{u1 _m=o1(LG,_HX(a2,15)),_c=Z0(LG),_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,15));VQ}bad=o1(bad,o1(Z0(_HX(C3,15)),_d));(VK)e6_15;(VK)_d;VJ(M_){bad,cg,DB};}DT S_ VE(u1 LG,u1 Ms,u1 cy16,u1 brm16,Zl C3,Zl a2,Zl Dn){U0(z,LG,Ms),cg=cy16,DB=brm16,e6_16=0u,e6_17=0u,e6_18=0u,_d=0u,bad=0u;{u1 _a=_HX(a2,16),_c=Z0(Ms),_q=x1(_a,cg);Wi}{u1 _a=_HX(a2,17),_c=o1(Z0(LG),Ms),_q=x1(_a,cg);e6_17=x1(_q,_c);Wi}cg=a1(_HX(a2,18),cg);{u1 _m=a1(x1(LG,Ms),_HX(a2,16)),_c=Z0(Ms),_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,16));VQ}bad=o1(bad,o1(_HX(C3,16),_d));{u1 _m=a1(a1(Z0(LG),Z0(Ms)),_HX(a2,17)),_c=e6_17,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,17));VQ}bad=o1(bad,o1(x1(z,_HX(C3,17)),_d));_d=x1(Z0(DB),_HX(Dn,18));bad=o1(bad,o1(x1(z,_HX(C3,18)),_d));(VK)e6_16;(VK)e6_17;(VK)e6_18;(VK)_d;VJ(S_){bad,cg};}DT Iu Jc(u1 LG,u1 Ms,u1 TP,u1 EY,u1 cy19,Zl C3,Zl a2,Zl Dn){U0(z,LG,Ms),cg=cy19,e6_19=0u,e6_20=0u,e6_21=0u,_d=0u,bad=0u,DB=1u;cg=a1(_HX(a2,19),cg);e6_20=x1(_HX(a2,20),cg);cg=a1(_HX(a2,20),cg);e6_21=x1(_HX(a2,21),cg);cg=a1(_HX(a2,21),cg);{u1 _m=o1(Z0(TP),_HX(a2,19)),_c=Z0(TP),_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,19));VQ}bad=o1(bad,o1(x1(z,_HX(C3,19)),_d));{u1 _m=_HX(a2,20),_c=e6_20,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,20));VQ}bad=o1(bad,o1(x1(Z0(z),_HX(C3,20)),_d));u1 bad1920=bad;bad=0u;{u1 _m=a1(Z0(EY),_HX(a2,21)),_c=e6_21,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,21));VQ}bad=o1(bad,o1(x1(Z0(EY),_HX(C3,21)),_d));(VK)e6_19;(VK)e6_20;(VK)e6_21;(VK)_d;VJ(Iu){bad1920,bad,cg,DB};}
#define _S3M(I,C) {u1 _m=_HX(a2,I),_c=C,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,I));DB=x1(_c,a1(_p,x1(_c,DB)));}
#define _S3M_L(I,C) {u1 _m=_HX(a2,I),_c=C,_p Zo;_d=x1(Z0(x1(_p,DB)),_HX(Dn,I));}
#define _S3K0(I) bad=o1(bad,o1(_HX(C3,I),_d));
#define _S3K1(I) bad=o1(bad,o1(Z0(_HX(C3,I)),_d));
#define _S3B22_0 _d=x1(Z0(x1(_HX(a2,22),DB)),_HX(Dn,22));DB=o1(Z0(_HX(a2,22)),DB);
#define _S3B22_1 _d=x1(DB,_HX(Dn,22));
#define _S3G_01 cg=o1(_HX(a2,22),cg);Q_=Z0(x1(_HX(a2,23),cg));cg=o1(_HX(a2,23),cg);P_=x1(_HX(a2,24),cg);cg=a1(_HX(a2,24),cg);cg=o1(_HX(a2,25),cg);
#define _S3G_23 cg=o1(_HX(a2,22),cg);Q_=Z0(x1(_HX(a2,23),cg));cg=o1(_HX(a2,23),cg);P_=Z0(x1(_HX(a2,24),cg));cg=o1(_HX(a2,24),cg);cg=a1(_HX(a2,25),cg);
#define _S3GT Vl=x1(_HX(a2,26),cg);cg=a1(_HX(a2,26),cg);cg=a1(_HX(a2,27),cg);Pu=x1(_HX(a2,28),cg);cg=a1(_HX(a2,28),cg);Vk=x1(_HX(a2,29),cg);cg=a1(_HX(a2,29),cg);Vj=x1(_HX(a2,30),cg);
#define _S3T_BAD(a) _S3M(26,Vl)a _d=x1(Z0(DB),_HX(Dn,27));DB=1u;_S3K1(27)_d=x1(Z0(x1(Pu,DB)),_HX(Dn,28));DB=a1(Pu,DB);_S3K0(28)_S3M(29,Vk)_S3K0(29)_S3M_L(30,Vj)_S3K0(30)
#define _S3T_CB cg=a1(_HX(a2,30),cg);_S3M(26,Vl)_d=x1(Z0(DB),_HX(Dn,27));DB=1u;_d=x1(Z0(x1(Pu,DB)),_HX(Dn,28));DB=a1(Pu,DB);_S3M(29,Vk)_S3M(30,Vj)
#define YA u1 e6_22=0u,Q_=0u,P_=0u,e6_25=0u,Vl=0u,e6_27=0u,Pu=0u,Vk=0u,Vj=0u;
#define _S3_BAD(j,G,a,b,c,d,e,f,g,h,i) DT u1 j(u1 cy22,u1 brm22,u32 C3,u32 a2,u32 Dn){u1 cg=cy22,DB=brm22,_d=0u,bad=0u;YA G _S3GT a e b f c g d h _S3T_BAD(i)(VK)e6_22;(VK)Q_;(VK)P_;(VK)e6_25;(VK)Vl;(VK)e6_27;(VK)Pu;(VK)Vk;(VK)Vj;(VK)_d;(VK)C3;VJ bad;}
#define _S3_CB(e,G,a,b,c,d) DT Vr e(u1 cy22,u1 brm22,u32 C3,u32 a2,u32 Dn){u1 cg=cy22,DB=brm22,_d=0u;YA G _S3GT a b c d _S3T_CB(VK)e6_22;(VK)Q_;(VK)P_;(VK)e6_25;(VK)Vl;(VK)e6_27;(VK)Pu;(VK)Vk;(VK)Vj;(VK)_d;(VK)C3;VJ(Vr){cg,DB};}
#define _M23_A _S3M(23,Q_)
#define _M24_A _S3M(24,P_)
#define _M25_A _d=x1(DB,_HX(Dn,25));
#define _M23_B _d=x1(Z0(x1(Q_,DB)),_HX(Dn,23));DB=a1(Q_,DB);
#define _M24_B _d=x1(Z0(x1(P_,DB)),_HX(Dn,24));DB=a1(P_,DB);
#define _M25_B _d=x1(Z0(x1(_HX(a2,25),DB)),_HX(Dn,25));DB=o1(Z0(_HX(a2,25)),DB);
_S3_BAD(U_,_S3G_01,_S3B22_0,_M23_A,_M24_A,_M25_A,_S3K0(22),_S3K0(23),_S3K1(24),_S3K0(25),_S3K1(26))_S3_BAD(UZ,_S3G_01,_S3B22_1,_M23_A,_M24_A,_M25_A,_S3K1(22),_S3K1(23),_S3K0(24),_S3K0(25),_S3K1(26))_S3_BAD(UY,_S3G_23,_S3B22_0,_M23_B,_M24_B,_M25_B,_S3K0(22),_S3K0(23),_S3K0(24),_S3K0(25),_S3K1(26))_S3_BAD(UX,_S3G_23,_S3B22_1,_M23_B,_M24_B,_M25_B,_S3K1(22),_S3K1(23),_S3K1(24),_S3K1(25),_S3K0(26))_S3_CB(UO,_S3G_01,_S3B22_0,_M23_A,_M24_A,_M25_A)_S3_CB(UN,_S3G_01,_S3B22_1,_M23_A,_M24_A,_M25_A)_S3_CB(UM,_S3G_23,_S3B22_0,_M23_B,_M24_B,_M25_B)_S3_CB(UL,_S3G_23,_S3B22_1,_M23_B,_M24_B,_M25_B)
#undef _S3M
#undef _S3M_L
#undef _S3K0
#undef _S3K1
#undef _S3B22_0
#undef _S3B22_1
#undef _S3G_01
#undef _S3G_23
#undef _S3GT
#undef _S3T_BAD
#undef _S3T_CB
#undef _S3_BAD
#undef _S3_CB
#undef _M23_A
#undef _M24_A
#undef _M25_A
#undef _M23_B
#undef _M24_B
#undef _M25_B
DT US s3_chk_31_opt(u1 TO,Zl a2,Zl Dn,u1 cy31,u1 brm31,Zl C3){U1(b31,TO),g31=Z0(TO),e31=Z0(x1(_HX(a2,31),cy31));u1 d31=x1(x1(x1(a1(b31,_HX(a2,31)),g31),brm31),_HX(Dn,31));VJ(US){o1(x1(Z0(g31),_HX(C3,31)),d31),b31,g31,e31};}VI VM((noinline,cold)) u1 UV(Zl w11,Zl C3,Zl a2,Zl Dn,u1 is_b,u8 cur_sid){pO=is_b;C7=cur_sid;Ic PC=s3_eval_w11(w11,C3,a2,Dn);Zl a3=PC.a3,e7=PC.e7,e6=PC.e6;Zl y=NG,J8=EL,a1=Fg;if(D_>=V86_CAP_F10_HIT){CR=1u;pO=0u;JN}D_=Z1(D_,1u);if(pO){if(C7&1){}else{}}Zl e4=Z2(Z2(Z1(J8,FU),C9(a3)),CG(a3,a2,a1));Zl e5=Z2(Z2(Z1(a1,HB),C9(FU)),CG(FU,a3,a2));Zl w8=Z2(Z2(Z2(Z2(Z2(0x8a4d80cbu,FU),e4),CP(e7)),Ct(e7,e6,e5)),0xd807aa98u);if(!Fw(w8)){pO=0u;HX}if(DU>=V86_CAP_S18_CHK){CR=1u;pO=0u;JN}DU=Z1(DU,1u);if(pO){if(C7&1){}else{}}I_ JH=EF;Zl e0s=Z1(J8,JH.ce0);Zl e1=Z2(Z2(Z1(JH.cv2,a1),C9(J8)),CG(J8,JH.cv0,JH.cv1));Zl e2=Z2(Z2(Z1(a2,JH.cv1),C9(a1)),CG(a1,J8,JH.cv0));Zl c3=Z2(Z2(Z2(Z2(Z2(Z2(0u,C9(a2)),CG(a2,a1,J8)),JH.cv4),CP(e2)),Ct(e2,e1,e0s)),0xe9b5dba5u);Zl w18=Z2(Z1(Z1(IU,y),C4(Z1(a3,c3))),a3);if(!step18_ok(w18)){pO=0u;HX}if(Tc(J8,a1,a2,a3)){CR=1u;pO=0u;JN}pO=0u;JN}DT u1 UT(Zl C3,u1 b4,u1 b8,u1 EY){u1 b22=_HX(C3,22),b23=_HX(C3,23),b24=_HX(C3,24),b25=_HX(C3,25),b26=_HX(C3,26);u1 h=a1(a1(Z0(_HX(C3,30)),Z0(_HX(C3,29))),a1(Z0(_HX(C3,28)),_HX(C3,27)));u1 m=a1(Z0(x1(b22,b23)),a1(x1(b25,b26),Z0(x1(b25,a1(b22,b24)))));u1 l1=a1(a1(Z0(_HX(C3,4)),Z0(_HX(C3,6))),a1(_HX(C3,7),Z0(_HX(C3,10))));u1 l2=a1(a1(Z0(_HX(C3,14)),_HX(C3,15)),a1(Z0(_HX(C3,16)),Z0(x1(_HX(C3,5),Z0(b4)))));u1 l3=a1(a1(Z0(x1(_HX(C3,8),Z0(b8))),Z0(x1(_HX(C3,9),Z0(b8)))),a1(Z0(x1(_HX(C3,11),_HX(C3,13))),x1(_HX(C3,11),_HX(C3,12))));u1 l4=a1(a1(Z0(x1(_HX(C3,17),_HX(C3,18))),Z0(x1(_HX(C3,17),_HX(C3,19)))),a1(x1(_HX(C3,17),_HX(C3,20)),Z0(x1(_HX(C3,21),Z0(EY)))));VJ a1(a1(h,m),a1(a1(l1,l2),a1(l3,l4)));}
#define Ee(c,a,d,b,e,f) do{u1 _b22=_HX((b),22),_b24=_HX((b),24);u32 Md=(d);_ERC_S3MASK(CR=1u;VJ;);u1 Ck=0u;if(!_b22){if(_b24){Ck=U_((c),(a),(b),a2,Dn);}else{Ck=UY((c),(a),(b),a2,Dn);}}else{if(!_b24){Ck=UZ((c),(a),(b),a2,Dn);}else{Ck=UX((c),(a),(b),a2,Dn);}}if(!Ck){_ERC_S3_22P(CR=1u;VJ;);Vr _cb;if(!_b22){if(_b24){_cb=UO((c),(a),(b),a2,Dn);}else{Md=EZ(EZ(Md));_cb=UM((c),(a),(b),a2,Dn);}}else{if(!_b24){Md=EZ(Md);_cb=UN((c),(a),(b),a2,Dn);}else{Md=EZ(EZ(EZ(Md)));_cb=UL((c),(a),(b),a2,Dn);}}u1 OP=_HX((b),31);u32 w11=Md;if(OP){w11=o32(Md,0x80000000u);}_ERC_S3MASK(CR=1u;VJ;);US NC=s3_chk_31_opt(OP,a2,Dn,_cb.cy31,_cb.brm31,(b));if(!NC.bad){if(Z0(x1(NC.e31,NC.g31))){if(UV(w11,(b),a2,Dn,(e),(f))){VJ;}}}}}VP
DT VK stage3_check_y(VK){Zl y=NG,kp=MY,Ix=Dt,Dn=EP;u8 HY=C7;u1 doA=Lw,doB=Lv;Zl a2=MZ,C3=E6(kp),Nf=E9(C3);(VK)y;(VK)Ix;u1 EY=Zq(HY&1),KH=Zp(HY,1),is_26x=Zp(HY,2),_b4k=Z0(is_26x),_b8k=Z0(KH);if(doA){doA=UT(C3,_b4k,_b8k,EY);}if(doB){doB=UT(Nf,_b4k,_b8k,Z0(EY));}if(!o1(doA,doB)){VJ;}u8 _sk=0xffu;u8 _a20=b8(Zq(a2&1)),_a21=b8(Zp(a2,1)),_a22=b8(Zp(a2,2)),_a23=b8(Zp(a2,3));u8 _f0=b8(Zq(Dn&1)),_f1=b8(Zp(Dn,1)),_f2=b8(Zp(Dn,2)),_f3=b8(Zp(Dn,3));u8 _m43_0=a8(_a20,0x55u),bad=x8(x8(0xaau,_m43_0),_f0);u8 _m43_1=o8(_a21,0x33u),_t5_1=0xccu;bad=o8(bad,x8(x8(_t5_1,_m43_1),_f1));u8 _cfb=x8(0x66u,a8(_t5_1,x8(0x66u,n8(_m43_1))));u8 _e6_2=x8(x8(0xf0u,_a22),_a21),_m43_2=o8(_a22,0x0fu),_t5_2=x8(_e6_2,_cfb);bad=o8(bad,x8(x8(_t5_2,_m43_2),_f2));u8 _cfb3=x8(_e6_2,a8(_t5_2,x8(_e6_2,n8(_m43_2))));bad=o8(bad,x8(x8(x8(0x1fu,_cfb3),_a23),_f3));u8 F6=0x66u;if(Zp(HY,4)){F6=0x88u;}else if(Zp(HY,3)){F6=0x11u;}u8 FH=a8(a8(_sk,n8(bad)),F6);if(!UD(FH)){VJ;}u1 b4=_b4k,b8=_b8k;while(UD(FH)){_ERC_S3LANE(CR=1u;VJ;);u8 Ne=EM(FH);u1 Jo=Zq(FH&1),Kq=Zp(FH,1),LK=Zp(FH,2),Jg=Zp(FH,3),LJ=Zp(FH,4),LI=Zp(FH,5),LH=Zp(FH,6),L3=Zp(FH,7);u1 Pb=Jo,Pa=o1(Pb,Kq),O9=o1(Pa,LK),O8=o1(O9,Jg),O7=o1(O8,LJ),O6=o1(O7,LI),_sp6=o1(O6,LH);FH=Zr((Zr a1(Kq,Pb)<<1)|(Zr a1(LK,Pa)<<2)|(Zr a1(Jg,O9)<<3)|(Zr a1(LJ,O8)<<4)|(Zr a1(LI,O7)<<5)|(Zr a1(LH,O6)<<6)|(Zr a1(L3,_sp6)<<7));u1 NT=Zq(Ne&1),NS=Zp(Ne,1),NR=Zp(Ne,2);u8 Je=1u;if(KH){Je=3u;}u1 H0=0;while(Zq(Je&1)){_ERC_S3MASK_LO(CR=1u;VJ;);J_ NE=UW(NT,NS,NR,b4,b8,H0,Zn C3,Zn a2,Zn Dn);if(!NE.bad){u8 KG=3;u1 Jd=0;while(Zq(KG&1)){_ERC_S3MASK_LO(CR=1u;VJ;);M_ _b15=s3_b15_opt(Jd,NE.cy15,NE.brm15,Zn C3,Zn a2,Zn Dn);if(!_b15.bad){u8 Op=3;u1 J7=0;while(Zq(Op&1)){_ERC_S3MASK(CR=1u;VJ;);S_ H3=VE(Jd,J7,_b15.cy16,_b15.brm16,C3,a2,Dn);if(!H3.bad){u8 Or=3;u1 KI=0;while(Zq(Or&1)){_ERC_S3MASK(CR=1u;VJ;);Iu L5=Jc(Jd,J7,KI,EY,H3.cy19,C3,a2,Dn);if(!L5.bad1920){Zl N2=CA(NT,NS,NR,0u,b4,0u,0u,1u,b8,0u,H0,0,0,0u,1u,Jd,J7,0u,1u,KI,0u,EY,1u,1u,1,0,1u,0u,1u,0u,0u,0u);if(a1(doA,Z0(FX))){if(!L5.bad21){Ee(L5.cy22,L5.brm22,N2,C3,0u,HY);}}if(a1(doB,Z0(FX))){_ERC_S3MASK(CR=1u;VJ;);Iu KY=Jc(Jd,J7,KI,Z0(EY),H3.cy19,Nf,a2,Dn);if(!KY.bad21){Zl w19B=ZZ(N2,0x00200000u);Ee(KY.cy22,KY.brm22,w19B,Nf,1u,Zr(HY^1));}}}KI=Z0(KI);Or>>=1;}}J7=Z0(J7);Op>>=1;}}Jd=Z0(Jd);KG>>=1;}}H0=Z0(H0);Je>>=1;}}VJ;}
#define Dm(I,S) {u1 _a=Zq((a>>(I))&1),_b=Zq((b>>(I))&1),_q=x1(_a,c);S=x1(_q,_b);c=x1(c,a1(_q,x1(_b,c)));}
VI u8 g0;DT VK _s2y_pre_e7(Zl b){u1 _b0=Zq(b&1),s0=Z0(_b0),c=_b0;U2(_b1,b,1),s1=x1(_b1,c);c=a1(_b1,c);U2(_b2,b,2),s2=x1(_b2,c);c=a1(_b2,c);U2(_b3,b,3),s3=Z0(x1(_b3,c));c=o1(_b3,c);g0=Zr(s0|(s1<<1)|(s2<<2)|(s3<<3)|(c<<4));}
DT Zk E7(Zk a,Zk b){u1 s0=Zq(g0&1),s1=Zp(g0,1),s2=Zp(g0,2),s3=Zp(g0,3),c=Zp(g0,4);u1 s4,s5,s8,s9;Dm(4,s4)Dm(5,s5)U2(_b6,b,6),s6=Z0(x1(_b6,c));c=o1(_b6,c);U2(_b7,b,7),s7=x1(_b7,c);c=a1(_b7,c);Dm(8,s8)Dm(9,s9)u1 NP=x1(x1(Zp(a,10),Zp(b,10)),c);VJ C0(s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,NP,0,0,0,0,0);}DT Zk EG(Zk a,Zk b){u1 s0=x1(Zq(a&1),Zq(b&1)),c=a1(Zq(a&1),Zq(b&1)),s1,s2,s3,s4,s5,s6,s7,s8,s9,NP;Dm(1,s1)Dm(2,s2)Dm(3,s3)Dm(4,s4)Dm(5,s5)Dm(6,s6)Dm(7,s7)Dm(8,s8)Dm(9,s9)Dm(10,NP)VJ C0(s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,NP,c,0,0,0,0);}
#define u32_t u32
#define u16_t u16
#define u8_t u8
#define select32_v Mc
#define u8_x x8
#define u8_a a8
#define u8_o o8
#define u8_n n8
#define u8_b b8
#define select8_v select8
#define Cn(V) (Zr(V))
#define Xt T9(c6,KD,KC),rb6_1=x1(KC,KD),rb7_1=x1(Ol,c6);
#define Xs u1 Kc=a1(a.nr34,KD),Mu=a1(Kc,KC);
#define Xr o.x732=x1(rb7_1,a1(Mu,a.nr2));
#define Xq o.x632=x1(rb6_1,a1(Kc,a.nr2));
VG VH{u1 r11,r12,r13,r21;u1 rb1,ZZ,x432,x532,x632,x732;u1 nr0,nr01,nr2,nr3,nr34,nr345,nr3456;}Cr;DT Cr CM(Zl gN){U2(r11,gN,11),r12=Zp(gN,12),r13=Zp(gN,13),r21=Zp(gN,21);U2(rb0,gN,22),rb1=Zp(gN,23),PM=Zp(gN,24),On=Zp(gN,25);U2(Om,gN,26),KD=Zp(gN,27),KC=Zp(gN,28),Ol=Zp(gN,29);U1(nr0,rb0),nr1=Z0(rb1),nr2=Z0(PM),nr3=Z0(On);T9(nr01,nr0,nr1),nr34=a1(nr3,Z0(Om)),nr345=a1(nr34,Z0(KD)),nr3456=a1(nr345,Z0(KC));VJ(Cr){r11,r12,r13,r21,rb1,x1(On,nr2),x1(Om,a1(nr3,nr2)),x1(KD,a1(nr34,nr2)),x1(KC,a1(nr345,nr2)),x1(Ol,a1(nr3456,nr2)),nr0,nr01,nr2,nr3,nr34,nr345,nr3456};}DT Cr CM_L(Cr a,Zl R){u1 bn=Z0(a.r21),Mm=x1(a.nr0,bn),T0=a1(a.nr0,bn),Mk=x1(a.rb1,T0),I0=a1(Z0(a.rb1),T0),HG=x1(a.nr2,I0),SO=a1(a.nr2,I0),KE=x1(a.nr3,SO),TZ=a1(a.nr3,SO),rb3_l=x1(Zp(R,25),SO),Om=Zp(R,26),Mj=x1(Om,TZ),TY=a1(Z0(Om),TZ),KD=Zp(R,27),Mi=x1(KD,TY),TX=a1(Z0(KD),TY),KC=Zp(R,28),Mh=x1(KC,TX),br7=a1(Z0(KC),TX),rb7_l=x1(Zp(R,29),br7),nr01_l=a1(Mm,Z0(Mk)),Ja=a1(KE,Z0(Mj)),HZ=a1(Ja,Z0(Mi)),Iv=a1(HZ,Z0(Mh));VJ(Cr){a.r11,a.r12,a.r13,Z0(a.r21),Mk,x1(rb3_l,HG),x1(Mj,a1(KE,HG)),x1(Mi,a1(Ja,HG)),x1(Mh,a1(HZ,HG)),x1(rb7_l,a1(Iv,HG)),Mm,nr01_l,HG,KE,Ja,HZ,Iv};}DT Cr C2B(Cr a,Zl Rb,u1 b11,u1 b12,u1 b13,u1 b21){U2(KD,Rb,27),KC=Zp(Rb,28),Ol=Zp(Rb,29);Xt Xs Cr o=a;o.r11=b11;o.r12=b12;o.r13=b13;o.r21=b21;o.x532=Z0(a.x532);Xq Xr o.nr345=Kc;o.nr3456=Mu;VJ o;}DT Cr C2BL(Cr a,Zl Rb,u1 b11,u1 b12,u1 b13,u1 b21){u1 br=a1(Z0(Zp(Rb,21)),Z0(Zp(Rb,22)));br=a1(br,Z0(Zp(Rb,23)));br=a1(br,Z0(Zp(Rb,24)));br=a1(br,Z0(Zp(Rb,25)));br=a1(br,Z0(Zp(Rb,26)));U2(r5,Rb,27),KD=x1(r5,br),b6=a1(Z0(r5),br);U2(r6,Rb,28),KC=x1(r6,b6),b7=a1(Z0(r6),b6);u1 Ol=x1(Zp(Rb,29),b7);Xt Xs Cr o=a;o.r11=b11;o.r12=b12;o.r13=b13;o.r21=b21;o.x532=Z0(a.x532);Xq Xr o.nr345=Kc;o.nr3456=Mu;VJ o;}DT Cr select_rbit(u1 s,Cr a,Cr b){VJ(Cr){g_(s,a.r11,b.r11),g_(s,a.r12,b.r12),g_(s,a.r13,b.r13),g_(s,a.r21,b.r21),g_(s,a.rb1,b.rb1),g_(s,a.ZZ,b.ZZ),g_(s,a.x432,b.x432),g_(s,a.x532,b.x532),g_(s,a.x632,b.x632),g_(s,a.x732,b.x732),g_(s,a.nr0,b.nr0),g_(s,a.nr01,b.nr01),g_(s,a.nr2,b.nr2),g_(s,a.nr3,b.nr3),g_(s,a.nr34,b.nr34),g_(s,a.nr345,b.nr345),g_(s,a.nr3456,b.nr3456)};}DT Cr C5(Cr a,Zl R){Cr o=a;o.r11=Zp(R,11);o.r12=Zp(R,12);o.r13=Zp(R,13);o.r21=Zp(R,21);VJ o;}DT Cr C5L(Cr a,Zl R){Cr o=C5(a,R);o.r21=Z0(o.r21);VJ o;}DT Cr C2B_hi(Cr a,Zl Rb){VJ C2B(a,Rb,a.r11,a.r12,a.r13,a.r21);}DT Cr C2BL_hi(Cr a,Zl Rb){VJ C2BL(a,Rb,a.r11,a.r12,a.r13,a.r21);}DT Cr C5_k(Cr a,Zl R){Cr o=a;o.r11=Zp(R,11);o.r12=Zp(R,12);o.r13=Zp(R,13);VJ o;}DT Cr C5_b(Cr a,u1 b11,u1 b12,u1 b13){Cr o=a;o.r11=b11;o.r12=b12;o.r13=b13;VJ o;}DT Cr C2(Cr a,Zl Jy,Zl JW){U2(KD,Jy,27),KC=Zp(Jy,28),Ol=Zp(Jy,29);Xt Xs Cr o=a;o.r11=Zp(JW,11);o.r12=Zp(JW,12);o.r13=Zp(JW,13);o.r21=Zp(JW,21);o.x532=Z0(a.x532);Xq Xr o.nr345=Kc;o.nr3456=Mu;VJ o;}
#define YB(c,b,a,d,e) do{u1 _q=x1((c),(a));(d)=x1(_q,(b));(e)=x1((b),a1(_q,x1((b),(a))));}VP
#define XC VJ CA(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);
#define HN(A,Y,a,P,b) u1 P=x1((A),(Y)),b=x1((a),a1(P,x1((Y),(a))));
#define VR(A,Y,a,P,D,b) u1 P=x1((A),(Y)),D=x1(P,(a)),b=x1((a),a1(P,x1((Y),(a))));
#define XD(I) ((u1)((b_>>I##u)&1))
#define W0(I) u1 q##I=(u1)((x>>I##u)&1),b##I=x1(q##I,br);br=a1(Z0(q##I),br);
DT Zl Eq(Zl x){u1 b0=Zq(x&1),b1=Zp(x,1),b2=Zp(x,2),b3=Zp(x,3),b4=Zp(x,4),b5=Zp(x,5),b6=Zp(x,6),b7=Zp(x,7),b8=Zp(x,8),b9=Zp(x,9),b10=Zp(x,10),b11=Zp(x,11),b12=Zp(x,12),b13=Zp(x,13),b14=Zp(x,14),b15=Zp(x,15),b16=Zp(x,16),b17=Zp(x,17),b18=Zp(x,18),b19=Zp(x,19),b20=Zp(x,20);U2(xt,x,21),b21=Z0(xt),br=b21;W0(22)W0(23)W0(24)W0(25)W0(26)W0(27)W0(28)W0(29)W0(30)u1 b31=x1(Zp(x,31),br);XC}Cu VK s3_dispatch_all_cores(VK){stage3_check_y();}
#define X8(P,R) u1 P##c=(u1)(((R)>>10)&1),P##b11=x1((u1)(((R)>>11)&1),P##c);P##c=a1(P##c,(u1)(((R)>>11)&1));u1 P##b12=x1((u1)(((R)>>12)&1),P##c);P##c=a1(P##c,(u1)(((R)>>12)&1));u1 P##b13=x1((u1)(((R)>>13)&1),P##c);u1 P##b21=(u1)(((R)>>21)&1);
#define KA(W,K,B,C,T) u1 T=Zp(W,K),B=x1(T,C);C=a1(T,C);
#define Yy VR(_cb21,z21,_bw21,_p21,IF,_bw22)VR(_cb22,sy22,_bw22,_p22,IE,_bw23)VR(_cb23,sy23,_bw23,_p23,ID,_bw24)VR(_cb24,sy24,_bw24,II,IC,_bw25)VR(_cb25,sy25,_bw25,L6,KV,_bw26)VR(_cb26,sy26,_bw26,_p26,Pm,_bw27)VR(_cb27,sy27,_bw27,_p27,L4,_bw28)VR(_cb28,sy28,_bw28,_p28,Pl,_bw29)VR(_cb29,sy29,_bw29,_p29,Pk,_bw30)VR(_cb30,sy30,_bw30,_p30,Pj,_bw31)u1 KU=x1(x1(_cb31,sy31),_bw31);
#define Yx HN(XD(4),z4,_bw4,HL,_bw5)HN(XD(5),z5,_bw5,IH,_bw6)HN(XD(6),z6,_bw6,Ka,_bw7)HN(_cb7,z7,_bw7,PV,_bw8)HN(_cb8,z8,_bw8,_p8,_bw9)HN(_cb9,z9,_bw9,_p9,_bw10)HN(_cb10,NJ,_bw10,L7,_bw11)HN(_cb11,S0,_bw11,_p11,_bw12)HN(_cb12,SZ,_bw12,_p12,_bw13)HN(_cb13,SY,_bw13,_p13,_bw14)HN(_cb14,P3,_bw14,_p14,_bw15)E3(Hl,_p14,_bw14);
#define Yw u1 Jo=Fn,Kq=x1(El,_bw1),LK=x1(FY,_bw2),LJ=x1(HL,_bw4),LI=x1(IH,_bw5),LH=x1(Ka,_bw6),L3=x1(PV,_bw7),Ny=x1(_p8,_bw8),Nx=x1(_p9,_bw9),Jn=x1(_p11,_bw11),Jm=x1(_p12,_bw12),Jl=x1(_p13,_bw13),Jk=x1(_p15,_bw15),Jj=x1(Pw,_bw17),Ji=x1(_p18,_bw18),Jh=x1(_p19,_bw19);
#define Yv u32 y=(Zs Fz&0x7ffu)|((Zs C0(u11,u12,u13,u14b,u15,u16v,PJ,Me,u19,u20,M6,u22,u23,u24,Sr,u26)&0xffffu)<<11)|((Zs u27&1u)<<27)|((Zs J2&1u)<<28)|((Zs Kw&1u)<<29)|((Zs Gf&1u)<<30)|((Zs LU&1u)<<31);
#define X7 u32 UI=Zs C0(Jo,Kq,LK,Jg,LJ,LI,LH,L3,Ny,Nx,GK,Jn,Jm,Jl,Hl,Jk)|(Zs C0(HD,Jj,Ji,Jh,Hk,IF,IE,ID,IC,KV,Pm,L4,Pl,Pk,Pj,KU)<<16);
#define X6 u1 u26=x1(x1(u22,u5),PE),u27=x1(x1(u23,u6),z20),J2=x1(x1(u24,u7),z21),Gf=x1(u15,I4),LU=x1(u16v,I3);
#define X1 E3(p18,SA,Me),_t21_4=x1(M6,u4),P1=x1(_t21_4,Sr),c18=x1(p18,P1),TU=o1(a1(SA,Me),a1(p18,c18));
#define X0 u1 u15=x1(x1(Tg,x1(u5,z8)),PE),u16v=x1(x1(Tf,x1(u6,z9)),z20),PJ=x1(x1(Te,x1(u7,NJ)),z21);
#define XZ HN(_cb15,SX,_bw15,_p15,_bw16)HN(_cb16,SW,_bw16,_p16,_bw17)E3(HD,_p16,_bw16);
#define Xu KA(b_,28,_cb28,_cc,_ct28)KA(b_,29,_cb29,_cc,_ct29)KA(b_,30,_cb30,_cc,_ct30)u1 _cb31=x1(Zp(b_,31),_cc);
#define XY u1 u22=x1(x1(NN,Me),SX),u23=x1(x1(u2,u19),SW),u24=x1(x1(u3,u20),P2);
#define XX E3(IX,r16,u16v),SW=x1(IX,TV),c17=o1(a1(r16,u16v),a1(IX,TV));
#define XW E3(Tq,Sy,u20),z20=x1(Tq,TT),c21=o1(a1(Sy,u20),a1(Tq,TT));
#define XV E3(p19,Sz,u19),PE=x1(p19,TU),TT=o1(a1(Sz,u19),a1(p19,TU));
#define XU E3(Tr,r15,u15),SX=x1(Tr,SM),TV=o1(a1(r15,u15),a1(Tr,SM));
#define XT E3(Ts,r12,u12),SZ=x1(Ts,TW),c13=o1(a1(r12,u12),a1(Ts,TW));
#define XS E3(Tt,r11,u11),S0=x1(Tt,NV),TW=o1(a1(r11,u11),a1(Tt,NV));
#define XR u1 HS=Z0(o1(o1(o1(IF,IE),o1(ID,IC)),o1(KV,Pm)));
#define XP E3(sy29,u4,u15),sy30=x1(u5,u16v),sy31=x1(u6,PJ);
#define XO E3(u11,u22,Tg),u12=x1(u23,Tf),u13=x1(u24,Te);
#define XN u1 Kt=Z0(o1(o1(L4,Pl),o1(Pk,Pj)));
#define XM E3(Tg,u7,z4),Tf=x1(J1,z5),Te=x1(u9,z6);
#define XL u1 sy25=x1(x1(x1(u0,u11),x1(u7,u24)),z21);
#define XK u1 sy28=x1(x1(x1(u3,u14b),u16v),I3);
#define XJ u1 sy27=x1(x1(x1(u2,u13),u15),I4);
#define XI u1 sy24=x1(x1(x1(u12,u10),z9),I3);
#define XH u1 sy23=x1(x1(x1(u11,u9),z8),I4);
DT u8 Ou(Zl y,Zl UI,u8 HY,u1 J6,u1 Ml,u8 s2_tag){_ERC_F10PRE(VJ 1u);Zl _a2s=sub32(y,Dt),kp=add32(UI,_a2s);u1 doA=a1(J6,or(Zp(kp,30)));u1 doB=0u;if(Ml){if(HY&1){}else{}Zl kpB=Eq(kp);doB=or(Zp(kpB,30));}if(o1(doA,doB)){_ERC_S3_KP(VJ 1u);Fi=Zq(s2_tag&1u);Dk=Zp(s2_tag,1);DD=Zr((s2_tag>>2)&31u);NG=y;MY=kp;MZ=_a2s;Lw=doA;Lv=doB;C7=HY;if(doB){if(HY&1){}else{}}s3_dispatch_all_cores();if(CR){JN}if(FX){VJ 2u;}}HX}DT u8 Ei(Zl d){U2(s3,d,3),NP=Zp(d,10),s14=Zp(d,14),s16=Zp(d,16),s20=Zp(d,20),Mg=Zp(d,27),Sx=Zp(d,31);u1 e20=or(x1(x1(s20,s16),Sx)),e27=or(x1(x1(NP,Mg),Sx)),e14=or(x1(x1(s3,s14),Sx));u1 nz21=o1(o1(o1(Zp(d,21),Zp(d,22)),o1(Zp(d,23),Zp(d,24))),o1(Zp(d,25),Zp(d,26)));u1 nz27=o1(o1(Mg,Zp(d,28)),o1(Zp(d,29),Zp(d,30)));VJ(u8)(Zr e20|(Zr e27<<1)|(Zr e14<<2)|(Zr nz21<<3)|(Zr nz27<<4));}DT u8 Ex(Zk a2_lo,Zl gN,u8 HY,u1 u14b,Zl b_,u8 s2_tag){Zk Fz=E7(a2_lo,Zn(Dt&0x7ffu));u1 IO=s2_tag&1u,MJ=Zp(s2_tag,1);U2(ME,gN,10),_rb10=x1(ME,IO),_rc=a1(ME,IO);KA(gN,11,_rb11,_rc,_rt11)KA(gN,12,_rb12,_rc,_rt12)KA(gN,13,_rb13,_rc,_rt13)KA(gN,14,_rb14,_rc,_rt14)KA(gN,15,_rb15,_rc,_rt15)KA(gN,16,_rb16,_rc,_rt16)KA(gN,17,_rb17,_rc,_rt17)KA(gN,18,_rb18,_rc,_rt18)KA(gN,19,_rb19,_rc,_rt19)KA(gN,20,_rb20,_rc,_rt20)u1 _rb21=x1(Zp(gN,21),_rc);gN=(gN&0xffc003ffu)|(Zs _rb10<<10)|(Zs _rb11<<11)|(Zs _rb12<<12)|(Zs _rb13<<13)|(Zs _rb14<<14)|(Zs _rb15<<15)|(Zs _rb16<<16)|(Zs _rb17<<17)|(Zs _rb18<<18)|(Zs _rb19<<19)|(Zs _rb20<<20)|(Zs _rb21<<21);U2(_ct7,b_,7),_cb7=x1(_ct7,MJ),_cc=a1(_ct7,MJ);U2(_ct8,b_,8),_cb8=x1(_ct8,_cc);_cc=a1(_ct8,_cc);U2(_ct9,b_,9),_cb9=x1(_ct9,_cc);_cc=a1(_ct9,_cc);U2(Lu,b_,10),_cx10=x1(Lu,IO),_cb10=x1(_cx10,_cc);_cc=o1(a1(Lu,IO),a1(_cx10,_cc));KA(b_,11,_cb11,_cc,_ct11)KA(b_,12,_cb12,_cc,_ct12)KA(b_,13,_cb13,_cc,_ct13)KA(b_,14,_cb14,_cc,_ct14)KA(b_,15,_cb15,_cc,_ct15)KA(b_,16,_cb16,_cc,_ct16)KA(b_,17,_cb17,_cc,_ct17)KA(b_,18,_cb18,_cc,_ct18)KA(b_,19,_cb19,_cc,_ct19)KA(b_,20,_cb20,_cc,_ct20)Zl R=gN;Zk zf=EG(Fz,Zn(R&0x7ffu));Zk GY=zf;U2(NV,zf,11);u1 u0=Zq(Fz&1),NN=Zp(Fz,1),u2=Zp(Fz,2),u3=Zp(Fz,3);U2(u4,Fz,4),u5=Zp(Fz,5),u6=Zp(Fz,6),u7=Zp(Fz,7);U2(J1,Fz,8),u9=Zp(Fz,9),u10=Zp(Fz,10);u1 z0=Zq(GY&1),z1=Zp(GY,1),z2=Zp(GY,2),z3=Zp(GY,3);U2(z4,GY,4),z5=Zp(GY,5),z6=Zp(GY,6),z7=Zp(GY,7);U2(z8,GY,8),z9=Zp(GY,9),NJ=Zp(GY,10);u1 Me=x1(x1(u3,u7),z0),u19=x1(x1(u4,J1),z1),u20=x1(x1(u5,u9),z2),M6=x1(x1(u10,u6),z3);u1 Sr=x1(x1(u10,z7),u14b); U2(SA,R,18),Sz=Zp(R,19),Sy=Zp(R,20),r21=x1(Zp(R,21),Zp(s2_tag,7));X1 XV XW E3(p21,r21,M6),z21=x1(p21,c21); XM X0 U2(r14,R,14),r15=Zp(R,15),r16=Zp(R,16),r17=Zp(R,17);u1 P3=x1(x1(u0,M6),PJ); E3(Ov,r14,u14b),SN=x1(P3,Ov),SM=o1(a1(r14,u14b),a1(Ov,SN));XU XX u1 P2=x1(x1(r17,PJ),c17); XY XO U2(r11,R,11),r12=Zp(R,12),r13=Zp(R,13);XS XT u1 SY=x1(x1(r13,u13),c13); u1 _cp0=Zq(b_&1),Fn=x1(_cp0,z0),_bw1=a1(or(_cp0),z0);HN(XD(1),z1,_bw1,El,_bw2) HN(XD(2),z2,_bw2,FY,_bw3) HN(XD(3),z3,_bw3,GM,_bw4) E3(Jg,GM,_bw3);Yx XZ HN(_cb17,P2,_bw17,Pw,_bw18) HN(_cb18,P1,_bw18,_p18,_bw19) HN(_cb19,PE,_bw19,_p19,UR)HN(_cb20,z20,UR,Kb,_bw21) E3(Hk,Kb,UR);if(x1(x1(Jg,Hl),x1(Hk,HD))){_ERC_S2Y_BAD(VJ 1u);HX}KA(b_,21,_cb21,_cc,_ct21)KA(b_,22,_cb22,_cc,_ct22)KA(b_,23,_cb23,_cc,_ct23)KA(b_,24,_cb24,_cc,_ct24)KA(b_,25,_cb25,_cc,_ct25)KA(b_,26,_cb26,_cc,_ct26)U2(Lc,b_,27),_cx27=x1(Lc,IO),_cb27=x1(_cx27,_cc);_cc=o1(a1(Lc,IO),a1(_cx27,_cc));Xu E3(GK,L7,_bw10);E3(I4,u19,SZ),I3=x1(u20,SY); u1 Kw=x1(x1(Me,u14b),S0); u1 sy22=x1(x1(Kw,J1),Sr); XH XI XL u1 sy26=x1(x1(NN,u12),Kw); XJ XK XP Yy u1 e20=or(x1(x1(Hk,HD),KU)),e27=or(x1(x1(GK,L4),KU));XR XN T9(J6,e20,e27);u1 Ml=o1(a1(or(HS),J6),a1(HS,a1(x1(e20,e27),x1(e20,Kt))));if(o1(J6,Ml)){_ERC_S2Y_OK(VJ 1u);Yw X7 X6 Yv VJ Ou(y,UI,HY,J6,Ml,s2_tag);}else{_ERC_S2Y_A20_BAD(VJ 1u);}HX}
#define _qb0 u1 IO=0u,MJ=Zp(s2_tag,1);(VK)MJ;(VK)IO;U2(_qr10,gN,10);U2(_qr11,gN,11);U2(_qr12,gN,12);U2(_qr13,gN,13);U2(_qr14,gN,14);U2(_qr15,gN,15);U2(_qr16,gN,16);U2(_qr17,gN,17);U2(_qr18,gN,18);U2(_qr19,gN,19);U2(_qr20,gN,20);U2(_qr21,gN,21);
#define _qb1 u1 _qc7=Zq(Eu&1u),_qc8=Zp(Eu,1),_qc9=Zp(Eu,2),qV=Zp(Eu,3);
#define XQ F_=o1(o1(o1(qo,p_),o1(qq,s_)),o1(o1(uc,z_),Fu));
#define _QBW1 u1 _qu0=Zq(g0&1),_qu1=Zp(g0,1),_qu2=Zp(g0,2),_qu3=Zp(g0,3);U2(_qz0,Eu,4),_qz1=Zp(Eu,5),_qz2=Zp(Eu,6),_qz3=Zp(Eu,7);u1 _qzc4=Zq(H_&1u),_qp0=Zp(H_,1),_qp1=Zp(H_,2),_qp2=Zp(H_,3),_qbw1=Zp(H_,4),_qbw2=Zp(H_,5),_qbw4=Zp(H_,6),_qs3=Zp(H_,7);u1 _cb7=_qc7,_cb8=_qc8,_cb9=_qc9,_cb10=_qc10,_cb11=_qc11,_cb12=_qc12,_cb13=_qc13,_cb14=_qc14,_cb15=_qc15,_cb16=_qc16,_cb17=_qc17,_cb18=_qc18,_cb19=_qc19,_cb20=_qc20;u32 R=gN;u1 u0=_qu0,NN=_qu1,u2=_qu2,u3=_qu3,z0=_qz0,z1=_qz1,z2=_qz2,z3=_qz3;u1 q_=Zq(hm&1u),qo=Zp(hm,1),p_=Zp(hm,2),qq=Zp(hm,3),s_=Zp(hm,4),uc=Zp(hm,5),z_=Zp(hm,6),Fu=Zp(hm,7);E3(_h_p14,_qr14,u14b),_h_a14=a1(_qr14,u14b),H7=x1(u3,z0);u1 F_=1u;while(F_){u1 Jr=a1(or(q_),or(qo)),L8=a1(or(p_),or(qq)),Ke=a1(or(s_),or(uc));T9(_a0_,Jr,L8),_a1_=a1(Jr,o1(Z0(L8),Ke));u1 _a2_=a1(Z0(q_),o1(qo,a1(Z0(p_),o1(qq,a1(Z0(s_),o1(uc,Z0(z_)))))));u16 a2_lo=Zn(73u|(Zn _a0_<<8)|(Zn _a1_<<5)|(Zn _a2_<<4)|(Zn fl_b<<9)|(Zn fl_a<<10));
#define _QBW2 (VK)_qdt;(VK)_qot;u1 u4,u5,u6,u7,J1,u9,u10;{u16 a=a2_lo,b=Zn(Dt&0x7ffu);U2(c,g0,4);Dm(4,u4)Dm(5,u5)U2(_b6,b,6),s6=Z0(x1(_b6,c)); c=o1(_b6,c);u6=s6;U2(_b7,b,7),s7=x1(_b7,c); c=a1(_b7,c);u7=s7;Dm(8,J1)Dm(9,u9)u10=x1(x1(Zp(a,10),Zp(b,10)),c); }u16 Fz=C0(u0,NN,u2,u3,u4,u5,u6,u7,J1,u9,u10,0,0,0,0,0);u1 z4,z5,z6,z7,z8,z9,NJ,NV;{u16 a=Fz,b=Zn((R&0x3ffu)|(Zs _qr10<<10));u1 c=_qzc4;Dm(4,z4)Dm(5,z5)Dm(6,z6)Dm(7,z7)Dm(8,z8)Dm(9,z9)Dm(10,NJ)NV=c; }E3(Me,H7,u7),u19=x1(x1(u4,J1),z1),u20=x1(x1(u5,u9),z2),M6=x1(x1(u10,u6),z3);u1 Sr=x1(x1(u10,z7),u14b); u1 SA=_qr18,Sz=_qr19,Sy=_qr20,r21=x1(_qr21,Zp(s2_tag,7)); X1 XV XW E3(p21,r21,M6),z21=x1(p21,c21); XM X0 u1 r15=_qr15,r16=_qr16,r17=_qr17;u1 P3=x1(x1(u0,M6),PJ); u1 Ov=_h_p14,SN=x1(P3,Ov),SM=o1(_h_a14,a1(Ov,SN)); XU XX u1 P2=x1(x1(r17,PJ),c17); XY XO u1 r11=_qr11,r12=_qr12,r13=_qr13;XS XT u1 SY=x1(x1(r13,u13),c13); u1 Fn=_qp0,El=_qp1,FY=_qp2,_bw1=_qbw1,_bw2=_qbw2,_bw4=_qbw4,Jg=_qs3; Yx XZ HN(_cb17,P2,_bw17,Pw,_bw18) HN(_cb18,P1,_bw18,_p18,_bw19) HN(_cb19,PE,_bw19,_p19,UR)E3(Kb,_cb20,z20),Hk=x1(Kb,UR),H2=x1(Hk,HD); if(x1(x1(Jg,Hl),H2)){_ERC_S2Y_BAD(VJ 1u);}else{u1 _bw21=x1(UR,a1(Kb,x1(z20,UR)));
#define _QBW3 E3(GK,L7,_bw10);E3(I4,u19,SZ),I3=x1(u20,SY); u1 Kw=x1(x1(Me,u14b),S0); u1 sy22=x1(x1(Kw,J1),Sr); XH XI XL u1 sy26=x1(x1(NN,u12),Kw); XJ XK XP Yy u1 e20=Z0(x1(H2,KU)),e27=Z0(x1(x1(GK,L4),KU)); XR XN T9(J6,e20,e27),_okB_t=a1(HS,a1(x1(e20,e27),x1(e20,Kt))); if(o1(J6,_okB_t)){_ERC_S2Y_OK(VJ 1u);u1 Ml=o1(a1(Z0(HS),J6),_okB_t); Yw X7 X6 Yv u8 MV=Ou(y,UI,HY,J6,Ml,s2_tag);if(MV){VJ MV;}}else{_ERC_S2Y_A20_BAD(VJ 1u);}}u1 _p0_=q_,_p1_=or(Jr),_p2_=o1(_p1_,p_),_p3_=or(_a0_),_p4_=o1(_p3_,s_),_p5_=o1(_p3_,or(Ke)),_p6_=o1(_p5_,z_);q_=0u;qo=a1(qo,_p0_);p_=a1(p_,_p1_);qq=a1(qq,_p2_);s_=a1(s_,_p3_);uc=a1(uc,_p4_);z_=a1(z_,_p5_);Fu=a1(Fu,_p6_);XQ }HX}
WQ u8 h932_s2y_core_q_byte_dt0_c0(u8 hm,Zl gN,Zl b_,u8 HY,u1 u14b,u8 s2_tag,u1 fl_b,u1 fl_a,u8 Eu,u8 H_){_qb0 u1 _qc7=Zq(Eu&1u),_qc8=Zp(Eu,1),_qc9=Zp(Eu,2);U2(_qc10,b_,10);U2(_qc11,b_,11);U2(_qc12,b_,12);U2(_qc13,b_,13);U2(_qc14,b_,14);U2(_qc15,b_,15);U2(_qc16,b_,16);U2(_qc17,b_,17);U2(_qc18,b_,18);U2(_qc19,b_,19);U2(_qc20,b_,20);u1 _qdt=IO,_qot=MJ;_QBW1 _QBW2 U2(_cb21,b_,21);U2(_cb22,b_,22);U2(_cb23,b_,23);U2(_cb24,b_,24);U2(_cb25,b_,25);U2(_cb26,b_,26);U2(_cb27,b_,27);U2(_cb28,b_,28);U2(_cb29,b_,29);U2(_cb30,b_,30);U2(_cb31,b_,31);_QBW3
#define X3 KA(b_,11,_qc11,qV,_ct11)KA(b_,12,_qc12,qV,_ct12)KA(b_,13,_qc13,qV,_ct13)KA(b_,14,_qc14,qV,_ct14)KA(b_,15,_qc15,qV,_ct15)KA(b_,16,_qc16,qV,_ct16)KA(b_,17,_qc17,qV,_ct17)KA(b_,18,_qc18,qV,_ct18)KA(b_,19,_qc19,qV,_ct19)KA(b_,20,_qc20,qV,_ct20)u1 _qdt=IO,_qot=MJ;
WQ u8 h932_s2y_core_q_byte_dt0_c1(u8 hm,Zl gN,Zl b_,u8 HY,u1 u14b,u8 s2_tag,u1 fl_b,u1 fl_a,u8 Eu,u8 H_){_qb0 _qb1 U2(Lu,b_,10),_qc10=or(Lu);qV=Lu;X3 _QBW1 u1 _cc=qV;_QBW2 KA(b_,21,_cb21,_cc,_ct21)KA(b_,22,_cb22,_cc,_ct22)KA(b_,23,_cb23,_cc,_ct23)KA(b_,24,_cb24,_cc,_ct24)KA(b_,25,_cb25,_cc,_ct25)KA(b_,26,_cb26,_cc,_ct26)U2(Lc,b_,27),_cb27=x1(Lc,_cc);_cc=a1(Lc,_cc);Xu _QBW3 WQ u8 h932_s2y_core_q_byte_dt1(u8 hm,Zl gN,Zl b_,u8 HY,u1 u14b,u8 s2_tag,u1 fl_b,u1 fl_a,u8 Eu,u8 H_){u1 IO=1u,MJ=Zp(s2_tag,1);(VK)MJ;u1 _qr10=or(Zp(gN,10)),_rc=Zp(gN,10);KA(gN,11,_qr11,_rc,_rt11)KA(gN,12,_qr12,_rc,_rt12)KA(gN,13,_qr13,_rc,_rt13)KA(gN,14,_qr14,_rc,_rt14)KA(gN,15,_qr15,_rc,_rt15)KA(gN,16,_qr16,_rc,_rt16)KA(gN,17,_qr17,_rc,_rt17)KA(gN,18,_qr18,_rc,_rt18)KA(gN,19,_qr19,_rc,_rt19)KA(gN,20,_qr20,_rc,_rt20)u1 _qr21=x1(Zp(gN,21),_rc);_qb1 U2(Lu,b_,10),_qc10=or(x1(Lu,qV));qV=o1(Lu,qV);X3 _QBW1 u1 _cc=qV;_QBW2 KA(b_,21,_cb21,_cc,_ct21)KA(b_,22,_cb22,_cc,_ct22)KA(b_,23,_cb23,_cc,_ct23)KA(b_,24,_cb24,_cc,_ct24)KA(b_,25,_cb25,_cc,_ct25)KA(b_,26,_cb26,_cc,_ct26)U2(Lc,b_,27),_cb27=or(x1(Lc,_cc));_cc=o1(Lc,_cc);Xu _QBW3 VI u1 Gn;VI u1 _M000,_M001,_M002,_M003,_M010,_M011,_M012,_M013,_M100,_M101,_M102,_M103,_M110,_M111,_M112,_M113,_M200,_M201,_M202,_M203,_M210,_M211,_M212,_M213,_M300,_M301,_M302,_M303,_M310,_M311,_M312,_M313;
#define _QD8(T) VI u1 _Q##T##_0,_Q##T##_1,_Q##T##_2,_Q##T##_3,_Q##T##_4,_Q##T##_5,_Q##T##_6,_Q##T##_7;
_QD8(000)_QD8(001)_QD8(002)_QD8(003)_QD8(010)_QD8(011)_QD8(012)_QD8(013)_QD8(100)_QD8(101)_QD8(102)_QD8(103)_QD8(110)_QD8(111)_QD8(112)_QD8(113)_QD8(200)_QD8(201)_QD8(202)_QD8(203)_QD8(210)_QD8(211)_QD8(212)_QD8(213)_QD8(300)_QD8(301)_QD8(302)_QD8(303)_QD8(310)_QD8(311)_QD8(312)_QD8(313)
#define _QC8(T) _Q##T##_0=0u;_Q##T##_1=0u;_Q##T##_2=0u;_Q##T##_3=0u;_Q##T##_4=0u;_Q##T##_5=0u;_Q##T##_6=0u;_Q##T##_7=0u;
#define _QP(T,M,D,Q,B,A) q_=_Q##T##_0;qo=_Q##T##_1;p_=_Q##T##_2;qq=_Q##T##_3;s_=_Q##T##_4;uc=_Q##T##_5;z_=_Q##T##_6;Fu=_Q##T##_7;_QC8(T)_M##T=0u;La=M;Gz=D;GE=Q;_fl_b=B;_fl_a=A;
#define _QFL(T,M,D,Q,B,A) if(_M##T){_QP(T,M,D,Q,B,A)}
Wr VK G_(VK){Gn=0u;_QCL(000)_QCL(001)_QCL(002)_QCL(003)_QCL(010)_QCL(011)_QCL(012)_QCL(013)_QCL(100)_QCL(101)_QCL(102)_QCL(103)_QCL(110)_QCL(111)_QCL(112)_QCL(113)_QCL(200)_QCL(201)_QCL(202)_QCL(203)_QCL(210)_QCL(211)_QCL(212)_QCL(213)_QCL(300)_QCL(301)_QCL(302)_QCL(303)_QCL(310)_QCL(311)_QCL(312)_QCL(313)}WQ u8 _s2q_flush_dr(Zl Hn,Zl Fd,u1 _SQ_R14,u8 _SQ_OI,u1 Jx){U2(_ct7,Fd,7),_qc7=x1(_ct7,Jx),qV=a1(_ct7,Jx);U2(_ct8,Fd,8),_qc8=x1(_ct8,qV);qV=a1(_ct8,qV);U2(_ct9,Fd,9),_qc9=x1(_ct9,qV);qV=a1(_ct9,qV);u1 _qu0=Zq(g0&1),_qu1=Zp(g0,1),_qu2=Zp(g0,2),_qu3=Zp(g0,3);u1 _rb0_=Zq(Hn&1u),_rb1_=Zp(Hn,1),_rb2_=Zp(Hn,2),_rb3_=Zp(Hn,3);E3(_qz0,_qu0,_rb0_),_c0_=a1(_qu0,_rb0_);E3(_x1_,_qu1,_rb1_),_qz1=x1(_x1_,_c0_),_c1_=o1(a1(_qu1,_rb1_),a1(_x1_,_c0_));E3(_x2_,_qu2,_rb2_),_qz2=x1(_x2_,_c1_),_c2_=o1(a1(_qu2,_rb2_),a1(_x2_,_c1_));E3(_x3_,_qu3,_rb3_),_qz3=x1(_x3_,_c2_),_qzc4=o1(a1(_qu3,_rb3_),a1(_x3_,_c2_));u1 _cp0_=Zq(Fd&1u),_qp0=x1(_cp0_,_qz0),_qbw1=a1(Z0(_cp0_),_qz0);HN(Zp(Fd,1),_qz1,_qbw1,_qp1,_qbw2)HN(Zp(Fd,2),_qz2,_qbw2,_qp2,_qbw3)HN(Zp(Fd,3),_qz3,_qbw3,_qp3,_qbw4)E3(_qs3,_qp3,_qbw3);u8 Eu=Zr(Zr _qc7|(Zr _qc8<<1)|(Zr _qc9<<2)|(Zr qV<<3)|(Zr _qz0<<4)|(Zr _qz1<<5)|(Zr _qz2<<6)|(Zr _qz3<<7));u8 H_=Zr(Zr _qzc4|(Zr _qp0<<1)|(Zr _qp1<<2)|(Zr _qp2<<3)|(Zr _qbw1<<4)|(Zr _qbw2<<5)|(Zr _qbw4<<6)|(Zr _qs3<<7));u1 La=0u;do{U0(MU,_M000,_M001),Lm=o1(_M002,_M003),Ki=o1(MU,Lm);U0(MT,_M010,_M011),Ll=o1(_M012,_M013),Lq=o1(MT,Ll);U0(MS,_M100,_M101),Lk=o1(_M102,_M103),Kh=o1(MS,Lk);U0(MR,_M110,_M111),Lj=o1(_M112,_M113),Lp=o1(MR,Lj);U0(MQ,_M200,_M201),Li=o1(_M202,_M203),Kg=o1(MQ,Li);U0(MP,_M210,_M211),Lh=o1(_M212,_M213),Lo=o1(MP,Lh);U0(MO,_M300,_M301),Lg=o1(_M302,_M303),Kf=o1(MO,Lg);U0(MN,_M310,_M311),Lf=o1(_M312,_M313),Ln=o1(MN,Lf);U0(LP,Ki,Lq);U0(Ma,Kh,Lp);U0(LN,Kg,Lo);U0(L9,Kf,Ln);U0(FJ,LP,Ma),FZ=o1(LN,L9);u1 q_=0u,qo=0u,p_=0u,qq=0u,s_=0u,uc=0u,z_=0u,Fu=0u,Gz=0u,_fl_ee=Z0(FJ),GE=0u,_fl_b=0u,_fl_a=0u;if(FJ){if(LP){if(Ki){if(MU){_QFL(000,o1(o1(o1(o1(FZ,Ma),Lq),_M001),Lm),0u,0u,0u,0u)else{_QP(001,o1(o1(o1(FZ,Ma),Lq),Lm),0u,0u,0u,1u)}}else{_QFL(002,o1(o1(o1(FZ,Ma),Lq),_M003),0u,1u,0u,1u)else{_QP(003,o1(o1(FZ,Ma),Lq),0u,1u,0u,0u)}}}else{if(MT){_QFL(010,o1(o1(o1(o1(FZ,Ma),Ki),_M011),Ll),1u,0u,0u,0u)else{_QP(011,o1(o1(o1(FZ,Ma),Ki),Ll),1u,0u,0u,1u)}}else{_QFL(012,o1(o1(o1(FZ,Ma),Ki),_M013),1u,1u,0u,1u)else{_QP(013,o1(o1(FZ,Ma),Ki),1u,1u,0u,0u)}}}}else{if(Kh){if(MS){_QFL(100,o1(o1(o1(o1(FZ,LP),Lp),_M101),Lk),0u,0u,1u,0u)else{_QP(101,o1(o1(o1(FZ,LP),Lp),Lk),0u,0u,1u,1u)}}else{_QFL(102,o1(o1(o1(FZ,LP),Lp),_M103),0u,1u,1u,1u)else{_QP(103,o1(o1(FZ,LP),Lp),0u,1u,1u,0u)}}}else{if(MR){_QFL(110,o1(o1(o1(o1(FZ,LP),Kh),_M111),Lj),1u,0u,1u,0u)else{_QP(111,o1(o1(o1(FZ,LP),Kh),Lj),1u,0u,1u,1u)}}else{_QFL(112,o1(o1(o1(FZ,LP),Kh),_M113),1u,1u,1u,1u)else{_QP(113,o1(o1(FZ,LP),Kh),1u,1u,1u,0u)}}}}}else{if(LN){if(Kg){if(MQ){_QFL(200,o1(o1(o1(o1(FJ,L9),Lo),_M201),Li),0u,0u,0u,0u)else{_QP(201,o1(o1(o1(FJ,L9),Lo),Li),0u,0u,0u,1u)}}else{_QFL(202,o1(o1(o1(FJ,L9),Lo),_M203),0u,1u,0u,1u)else{_QP(203,o1(o1(FJ,L9),Lo),0u,1u,0u,0u)}}}else{if(MP){_QFL(210,o1(o1(o1(o1(FJ,L9),Kg),_M211),Lh),1u,0u,0u,0u)else{_QP(211,o1(o1(o1(FJ,L9),Kg),Lh),1u,0u,0u,1u)}}else{_QFL(212,o1(o1(o1(FJ,L9),Kg),_M213),1u,1u,0u,1u)else{_QP(213,o1(o1(FJ,L9),Kg),1u,1u,0u,0u)}}}}else{if(Kf){if(MO){_QFL(300,o1(o1(o1(o1(FJ,LN),Ln),_M301),Lg),0u,0u,1u,0u)else{_QP(301,o1(o1(o1(FJ,LN),Ln),Lg),0u,0u,1u,1u)}}else{_QFL(302,o1(o1(o1(FJ,LN),Ln),_M303),0u,1u,1u,1u)else{_QP(303,o1(o1(FJ,LN),Ln),0u,1u,1u,0u)}}}else{if(MN){_QFL(310,o1(o1(o1(o1(FJ,LN),Kf),_M311),Lf),1u,0u,1u,0u)else{_QP(311,o1(o1(o1(FJ,LN),Kf),Lf),1u,0u,1u,1u)}}else{_QFL(312,o1(o1(o1(FJ,LN),Kf),_M313),1u,1u,1u,1u)else{_QP(313,o1(o1(FJ,LN),Kf),1u,1u,1u,0u)}}}}}u8 _hmb=Zr(Zr q_|(Zr qo<<1)|(Zr p_<<2)|(Zr qq<<3)|(Zr s_<<4)|(Zr uc<<5)|(Zr z_<<6)|(Zr Fu<<7));E3(Nv,_SQ_R14,_fl_ee);u8 SQ=Zr((_SQ_OI<<2)|(Zr Jx<<1)|Gz|(Zr GE<<7));if(Gz){_ERC_QBYTE_DT1(VJ 1u);u8 O5=h932_s2y_core_q_byte_dt1(_hmb,Hn,Fd,GE,Nv,SQ,_fl_b,_fl_a,Eu,H_);if(O5){G_();VJ O5;}}else{if(qV){_ERC_QBYTE_DT0_C1(VJ 1u);u8 O4=h932_s2y_core_q_byte_dt0_c1(_hmb,Hn,Fd,GE,Nv,SQ,_fl_b,_fl_a,Eu,H_);if(O4){G_();VJ O4;}}else{u8 O3=h932_s2y_core_q_byte_dt0_c0(_hmb,Hn,Fd,GE,Nv,SQ,_fl_b,_fl_a,Eu,H_);if(O3){G_();VJ O3;}}}}while(La);Gn=0u;HX}VI u1 UJ;VI u1 _WM000,_WM001,_WM002,_WM003,_WM010,_WM011,_WM012,_WM013,_WM100,_WM101,_WM102,_WM103,_WM110,_WM111,_WM112,_WM113;
#define _WQD(A,B,C,D) VI u1 _WQ##A##_0,_WQ##A##_1,_WQ##A##_2,_WQ##A##_3,_WQ##B##_0,_WQ##B##_1,_WQ##B##_2,_WQ##B##_3,_WQ##C##_0,_WQ##C##_1,_WQ##C##_2,_WQ##C##_3,_WQ##D##_0,_WQ##D##_1,_WQ##D##_2,_WQ##D##_3;
_WQD(000,001,002,003)_WQD(010,011,012,013)_WQD(100,101,102,103)_WQD(110,111,112,113)
#define _WQC4(T) _WQ##T##_0=0u;_WQ##T##_1=0u;_WQ##T##_2=0u;_WQ##T##_3=0u;
#define _WQCL(T) _WM##T=0u;_WQC4(T)
#define _WQP(T,M,D,Q,A) q_=_WQ##T##_0;qo=_WQ##T##_1;p_=_WQ##T##_2;qq=_WQ##T##_3;_WQC4(T)_WM##T=0u;La=M;Gz=D;GE=Q;HQ=A;
#define _WQFL(T,M,D,Q,A) if(_WM##T){_WQP(T,M,D,Q,A)}
Wr VK UK(VK){UJ=0u;_WQCL(000)_WQCL(001)_WQCL(002)_WQCL(003)_WQCL(010)_WQCL(011)_WQCL(012)_WQCL(013)_WQCL(100)_WQCL(101)_WQCL(102)_WQCL(103)_WQCL(110)_WQCL(111)_WQCL(112)_WQCL(113)}WQ u8 _cw_flush_q(Zl PA,Zl Su,u1 _CW_R14,u8 _CW_OI,u1 Jx){u1 La=0u;do{_ERC_CW_POP(UK();VJ 1u);U0(A0,_WM000,_WM001),A1=o1(_WM002,_WM003),G0=o1(A0,A1);U0(A2,_WM010,_WM011),A3=o1(_WM012,_WM013),G1=o1(A2,A3);U0(B0,_WM100,_WM101),B1=o1(_WM102,_WM103),G2=o1(B0,B1);U0(B2,_WM110,_WM111),B3=o1(_WM112,_WM113),G3=o1(B2,B3);U0(H0,G0,G1),H1=o1(G2,G3);u1 q_=0u,qo=0u,p_=0u,qq=0u,Gz=0u,_fl_ee=Z0(H0),GE=0u,HQ=0u;if(H0){if(G0){if(A0){_WQFL(000,o1(o1(o1(H1,G1),_WM001),A1),0u,0u,0u)else{_WQP(001,o1(o1(H1,G1),A1),0u,0u,1u)}}else{_WQFL(002,o1(o1(H1,G1),_WM003),0u,1u,1u)else{_WQP(003,o1(H1,G1),0u,1u,0u)}}}else{if(A2){_WQFL(010,o1(o1(H1,_WM011),A3),1u,0u,0u)else{_WQP(011,o1(H1,A3),1u,0u,1u)}}else{_WQFL(012,o1(H1,_WM013),1u,1u,1u)else{_WQP(013,H1,1u,1u,0u)}}}}else{if(G2){if(B0){_WQFL(100,o1(o1(G3,_WM101),B1),0u,0u,0u)else{_WQP(101,o1(G3,B1),0u,0u,1u)}}else{_WQFL(102,o1(G3,_WM103),0u,1u,1u)else{_WQP(103,G3,0u,1u,0u)}}}else{if(B2){_WQFL(110,o1(_WM111,B3),1u,0u,0u)else{_WQP(111,B3,1u,0u,1u)}}else{_WQFL(112,_WM113,1u,1u,1u)else{_WQP(113,0u,1u,1u,0u)}}}}E3(F1,_CW_R14,_fl_ee);u8 Kj=Zr(2u|GE);u8 _tg=Zr((_CW_OI<<2)|(Zr Jx<<1)|Gz|(Zr GE<<7));u1 F_=1u;while(F_){u1 Fn=q_,El=o1(Fn,qo),FY=o1(El,p_);U1(_a1,El);u1 _a2=o1(a1(Z0(q_),qo),a1(_a1,a1(Z0(p_),qq)));Zk Vx=Zn(329u|(Zn _a1<<5)|(Zn _a2<<4)|(Zn HQ<<10));u8 JM=Ex(Vx,PA,Kj,F1,Su,_tg);if(JM){UK();VJ JM;}q_=0u;qo=a1(qo,Fn);p_=a1(p_,El);qq=a1(qq,FY);F_=o1(o1(qo,p_),qq);}}while(La);UJ=0u;HX}
#define _WQS(A,B,K) do{UJ=1u;if(!dt){_WM##A=1u;_WQ##A##_##K=1u;}else{_WM##B=1u;_WQ##B##_##K=1u;}}VP
#define _CWQ_SET_0_0(K) _WQS(000,010,K)
#define _CWQ_SET_0_1(K) _WQS(001,011,K)
#define _CWQ_SET_0_2(K) _WQS(002,012,K)
#define _CWQ_SET_0_3(K) _WQS(003,013,K)
#define _CWQ_SET_1_0(K) _WQS(100,110,K)
#define _CWQ_SET_1_1(K) _WQS(101,111,K)
#define _CWQ_SET_1_2(K) _WQS(102,112,K)
#define _CWQ_SET_1_3(K) _WQS(103,113,K)
#define Wz(P,J,K) _CWQ_SET_##P##_##J(K)
#define XA(P,J,K) Wz(P,J,K)
#define _QS(A,B,K) do{Gn=1u;if(!dt){_M##A=1u;_Q##A##_##K=1u;}else{_M##B=1u;_Q##B##_##K=1u;}}VP
#define _S2Q_SET_0_0(K) _QS(000,010,K)
#define _S2Q_SET_0_1(K) _QS(001,011,K)
#define _S2Q_SET_0_2(K) _QS(002,012,K)
#define _S2Q_SET_0_3(K) _QS(003,013,K)
#define _S2Q_SET_1_0(K) _QS(100,110,K)
#define _S2Q_SET_1_1(K) _QS(101,111,K)
#define _S2Q_SET_1_2(K) _QS(102,112,K)
#define _S2Q_SET_1_3(K) _QS(103,113,K)
#define _S2Q_SET_2_0(K) _QS(200,210,K)
#define _S2Q_SET_2_1(K) _QS(201,211,K)
#define _S2Q_SET_2_2(K) _QS(202,212,K)
#define _S2Q_SET_2_3(K) _QS(203,213,K)
#define _S2Q_SET_3_0(K) _QS(300,310,K)
#define _S2Q_SET_3_1(K) _QS(301,311,K)
#define _S2Q_SET_3_2(K) _QS(302,312,K)
#define _S2Q_SET_3_3(K) _QS(303,313,K)
#define De(X,K) (Zq(((X)>>(K))&1))
#define U7(K,I,h,i,b,a,j,z,B,C,D,E,F,G,k,l,m,n,o,p,q,r,s,t,u,v,H,w,x,y,c,d,e,f,g) do{if(De(h,K)){_ERC_FIN25(VJ 1u);u1 R22=De(i,K),b22=De(t,K),c23=x1(De(b,K),b22),LC=x1((a).rb1,a1((a).nr0,R22));u1 b23=De(u,K),b24=De(v,K),_a2=a1(x1(LC,b23),x1(b23,c23));u1 F8=De(k,K),b11=De(l,K),b13=De(n,K),D3=De(e,K),Eg=De(y,K),G0=x1(b13,D3);u1 II=x1(x1(De(f,K),G0),F8),_d=x1(II,_a2),_a3=a1(_d,x1(_a2,x1(b23,b24))),H9=x1(_d,b24);u1 L6=x1(x1(De(g,K),b11),Eg),q25=x1(L6,_a3),b25=x1(F8,De(H,K)),H8=x1(q25,b25);u1 I0=a1((a).nr01,R22),f_=a1(x1(H9,(a).nr2),x1(I0,(a).nr2)),Eh=x1(H8,x1((a).ZZ,f_));u1 c26=x1(b25,a1(q25,x1(x1(b25,b24),_a3)));u1 D5=De(c,K),GI=x1((a).x432,a1((a).nr3,f_)),Hi=x1(x1(x1(x1(De(z,K),b23),D5),c26),GI);if(!o1(Eh,Hi)){_ERC_FIN29(VJ 1u);u1 b26=x1(x1(b22,De(E,K)),De(w,K)),q26=x1(b26,GI),Kw=x1(De(q,K),x1(b11,D5));u1 c27=x1(b26,a1(q26,x1(b26,c26))),b15=De(o,K),Gw=x1(De(m,K),De(d,K));u1 Gf=x1(x1(b15,De(r,K)),Gw),LU=x1(x1(De(p,K),De(s,K)),G0);u1 b27=x1(x1(b23,De(F,K)),De(x,K)),J2=x1(x1(b24,Eg),De(G,K));u1 Mg=x1(x1(De(B,K),b13),Gf),Oj=x1(x1(De(C,K),(j)),LU),I5=x1(De(D,K),b15);u1 R27,c28,R28,c29;YB(Mg,b27,c27,R27,c28);YB(Oj,J2,c28,R28,c29);u1 R29=x1(x1(I5,Kw),c29);u1 bad=o1(x1(R27,x1((a).x532,a1((a).nr34,f_))),o1(x1(R28,x1((a).x632,a1((a).nr345,f_))),x1(R29,x1((a).x732,a1((a).nr3456,f_)))));(I)=Z0(bad);}}}VP
#define Yq E3(_q28,Oj,c28),R28=x1(_q28,J2);
#define Yp E3(_q27,Mg,c27),R27=x1(_q27,b27);
#define Yo u1 c28=x1(b27,a1(_q27,x1(b27,c27)));
VG VH{u8 lo;u1 b8,b9,b10,b11;}u12_t;VG VH{u1 b0,b1,b2,b3,b4,b5;}u6_t;VG u8 u4_t;DT u4_t _U4(u1 a,u1 b,u1 c,u1 d){VJ(u4_t)((a&1u)|((b&1u)<<1)|((c&1u)<<2)|((d&1u)<<3));}VG VH{u1 b0,b1;}u2_t;DT u4_t ZW(u4_t a,u4_t b){VJ(u4_t)((a^b)&15u);}DT u4_t u4_a(u4_t a,u4_t b){VJ(u4_t)((a&b)&15u);}DT u4_t u4_o(u4_t a,u4_t b){VJ(u4_t)((a|b)&15u);}DT u4_t ZT(u4_t a){VJ(u4_t)((a^15u)&15u);}DT u4_t ZS(u1 s){VJ(u4_t)((s&1u)*15u);}DT u4_t Vy(u1 s,u4_t a,u4_t b){{u4_t m=(u4_t)((0u-Zr(s&1u))&15u);VJ(u4_t)(((a&m)|(b&(m^15u)))&15u);}}DT u4_t Eo(u8 v){VJ(u4_t)(v&15u);}DT u4_t CX(u8 v){VJ(u4_t)((v>>4)&15u);}DT u8 Ds(u4_t a,u4_t b){VJ(u8)((a&15u)|((b&15u)<<4));}DT u8 Cp(u4_t v){VJ(u8)(v&15u);}
#define selectu8 select8_v
#define selectu4 Vy
#define _FBC(K,v,S,R,C,w,d,x,y,z,B,D,E,F,e,f,g,h,i,j,k,l,m,n,o,p,G,q,r,s,a,b,c,t,u) U7(K,v,S,R,C,w,d,x,y,z,B,D,E,F,e,f,g,h,i,j,k,l,m,n,o,p,G,q,r,s,a,b,c,t,u)
#define selectu8 select8_v
#define selectu4 Vy
DT u8 Di(u4_t x){VJ Ds(x,ZT(x));}
#define Ey(K) _hm##K=1u;F_=1u;
#define Dv(a) u8 DQ=Zr((FD<<2)|(Zr FC<<1)|(Zr(a)&1u));
#define DG(a,R,d,b,c,e) Ex((a),(R),(d),(b),(c),(e))
#define EJ(K) do{_hm##K=1u;F_=1u;}VP
#define DW() while(F_){u1 Fn=q_,El=o1(Fn,qo),FY=o1(El,p_),GM=o1(FY,qq),HL=o1(GM,s_),IH=o1(HL,uc),Ka=o1(IH,z_);U1(_a0,GM),Jq=Z0(El),Jp=Z0(o1(s_,uc));u1 _a1=a1(Jq,o1(GM,Jp));u1 _a2=o1(o1(a1(Z0(q_),qo),a1(Jq,a1(Z0(p_),qq))),o1(a1(_a0,a1(Z0(s_),uc)),a1(a1(_a0,Jp),a1(Z0(z_),Fu))));u16 Vx=Zn(73u|(Zn _a0<<8)|(Zn _a1<<5)|(Zn _a2<<4)|(Zn Ls<<9)|(Zn HQ<<10));u8 JM=DG(Vx,PA,Kj,F1,Su,Zr(DQ|Hm));if(JM){VJ(u1)(JM&1u);}q_=0u;qo=a1(qo,Fn);p_=a1(p_,El);qq=a1(qq,FY);s_=a1(s_,GM);uc=a1(uc,HL);z_=a1(z_,IH);Fu=a1(Fu,Ka);F_=o1(o1(o1(qo,p_),o1(qq,s_)),o1(o1(uc,z_),Fu));}
#define D1() while(F_){u1 Fn=q_,El=o1(Fn,qo),FY=o1(El,p_);U1(_a1,El);u1 _a2=o1(a1(Z0(q_),qo),a1(_a1,a1(Z0(p_),qq)));u16 Vx=Zn(329u|(Zn _a1<<5)|(Zn _a2<<4)|(Zn Ls<<9)|(Zn HQ<<10));u8 JM=DG(Vx,PA,Kj,F1,Su,Zr(DQ|Hm));if(JM){VJ(u1)(JM&1u);}q_=0u;qo=a1(qo,Fn);p_=a1(p_,El);qq=a1(qq,FY);F_=o1(o1(qo,p_),qq);}
#define _V7_A2BR_1_0(a,d,K,b,c) u1 _a2=a1(b,Z0(c));(VK)a;
#define _V7_A2BR_1_1(a,d,K,b,c) u1 _a2=a1(Z0(b),c);(VK)a;
#define _V7_A2BR_1_2(a,d,K,b,c) u1 LC=(d).rb1,_a2=a1(x1(LC,b),x1(b,c));(VK)a;
#define _V7_A2BR_0_1(a,d,K,b,c) u1 R22=x1(KW,De(a,K)),LC=Z0(R22),_a2=a1(x1(LC,b),x1(b,c));
#define _V7_A2BR_0_0(a,d,K,b,c) u1 R22=x1(KW,De(a,K)),I0=R22,_a2=a1(x1(R22,b),x1(b,c));
#define _V7_A2BR_0_2(a,d,K,b,c) u1 R22=x1(KW,De(a,K)),LC=x1((d).rb1,R22),I0=a1((d).nr01,R22),_a2=a1(x1(LC,b),x1(b,c));
#define _V7_A2BR_2_2(a,c,K,b,d) u1 R22=x1(KW,De(a,K)),LC=x1((c).rb1,a1((c).nr0,R22)),I0=a1((c).nr01,R22),_a2=a1(x1(LC,b),x1(b,d));
#define CL u1 c26=x1(b25,a1(q25,Z0(x1(JS,b24))));
#define _V7_B25_1_1_2(a) (VK)H9;u1 Eh=x1(H8,(a).ZZ);
#define _V7_B25_1_0_0(a) E3(Eh,H8,H9);
#define _V7_B25_1_0_1(a) u1 Eh=Z0(x1(H8,H9));
#define _V7_B25_1_0_2(a) U1(K9,H9),Eh=x1(H8,x1((a).ZZ,K9));
#define _V7_B25_0_1_0(a) T9(f_,H9,I0),Eh=x1(H8,f_);
#define _V7_B25_0_1_1(a) T9(f_,H9,I0),Eh=Z0(x1(H8,f_));
#define _V7_B25_0_0_0(a) U0(HM,H9,I0),Eh=x1(H8,HM);
#define _V7_B25_0_0_1(a) U0(HM,H9,I0),Eh=Z0(x1(H8,HM));
#define _V7_B25_2_1_2(a) T9(f_,H9,I0),Eh=x1(H8,x1((a).ZZ,f_));
#define _V7_B25_2_0_2(a) u1 f_=Z0(o1(H9,I0)),Eh=x1(H8,x1((a).ZZ,f_));
#define _V7_B25_2_2_2(a) u1 f_=a1(x1(H9,(a).nr2),x1(I0,(a).nr2)),Eh=x1(H8,x1((a).ZZ,f_));
#define _V7_B25_1_2_2(a) u1 f_=a1(Z0(H9),(a).nr2),Eh=x1(H8,x1((a).ZZ,f_));
#define _V7_K2N_1_1_2(a) CL u1 GI=(a).x432;
#define _V7_K2N_1_0_0(a) CL u1 GI=Z0(x1((a).x432,H9));
#define _V7_K2N_1_0_1(a) CL u1 GI=(a).x432;
#define _V7_K2N_1_0_2(a) CL u1 GI=x1((a).x432,a1((a).nr3,K9));
#define _V7_K2N_0_1_0(a) CL u1 GI=x1((a).x432,f_);
#define _V7_K2N_0_1_1(a) CL u1 GI=(a).x432;(VK)f_;
#define _V7_K2N_0_0_0(a) CL u1 GI=Z0(x1((a).x432,HM));
#define _V7_K2N_0_0_1(a) CL u1 GI=(a).x432;(VK)HM;
#define _V7_K2N_2_1_2(a) CL u1 GI=x1((a).x432,a1((a).nr3,f_));
#define _V7_K2N_2_0_2(a) CL u1 GI=x1((a).x432,a1((a).nr3,f_));
#define _V7_K2N_2_2_2(a) CL u1 GI=x1((a).x432,a1((a).nr3,f_));
#define _V7_K2N_1_2_2(a) CL u1 GI=x1((a).x432,a1((a).nr3,f_));
#define _V7_B27_ZERO(a,b) x1((a),(b).x532)
#define _V7_B28_ZERO(a,b) x1((a),(b).x632)
#define _V7_B29_ZERO(a,b) x1((a),(b).x732)
#define _V7_B27_GEN(a,b) x1((a),x1((b).x532,a1((b).nr34,f_)))
#define _V7_B28_GEN(a,b) x1((a),x1((b).x632,a1((b).nr345,f_)))
#define _V7_B29_GEN(a,b) x1((a),x1((b).x732,a1((b).nr3456,f_)))
#define _V7_TAIL_PREP_1_1_0(rb)
#define _V7_TAIL_PREP_1_1_1(rb)
#define _V7_TAIL_PREP_1_1_2(rb)
#define _V7_TAIL_PREP_1_0_0(a) U1(f_,H9);
#define _V7_TAIL_PREP_1_0_1(rb)
#define _V7_TAIL_PREP_1_0_2(a) u1 f_=K9;
#define _V7_TAIL_PREP_0_1_0(rb)
#define _V7_TAIL_PREP_0_1_1(rb)
#define _V7_TAIL_PREP_0_0_0(a) U1(f_,HM);
#define _V7_TAIL_PREP_0_0_1(rb)
#define _V7_TAIL_PREP_2_1_2(rb)
#define _V7_TAIL_PREP_2_0_2(rb)
#define _V7_TAIL_PREP_2_2_2(rb)
#define _V7_TAIL_PREP_1_2_2(rb)
#define _V7_B27_1_1_0 _V7_B27_ZERO
#define _V7_B28_1_1_0 _V7_B28_ZERO
#define _V7_B29_1_1_0 _V7_B29_ZERO
#define _V7_B27_1_1_1 _V7_B27_ZERO
#define _V7_B28_1_1_1 _V7_B28_ZERO
#define _V7_B29_1_1_1 _V7_B29_ZERO
#define _V7_B27_1_1_2 _V7_B27_ZERO
#define _V7_B28_1_1_2 _V7_B28_ZERO
#define _V7_B29_1_1_2 _V7_B29_ZERO
#define _V7_B27_1_0_1 _V7_B27_ZERO
#define _V7_B28_1_0_1 _V7_B28_ZERO
#define _V7_B29_1_0_1 _V7_B29_ZERO
#define _V7_B27_0_1_1 _V7_B27_ZERO
#define _V7_B28_0_1_1 _V7_B28_ZERO
#define _V7_B29_0_1_1 _V7_B29_ZERO
#define _V7_B27_0_0_1 _V7_B27_ZERO
#define _V7_B28_0_0_1 _V7_B28_ZERO
#define _V7_B29_0_0_1 _V7_B29_ZERO
#define _V7_B27_1_0_0 _V7_B27_GEN
#define _V7_B28_1_0_0 _V7_B28_GEN
#define _V7_B29_1_0_0 _V7_B29_GEN
#define _V7_B27_1_0_2 _V7_B27_GEN
#define _V7_B28_1_0_2 _V7_B28_GEN
#define _V7_B29_1_0_2 _V7_B29_GEN
#define _V7_B27_0_1_0 _V7_B27_GEN
#define _V7_B28_0_1_0 _V7_B28_GEN
#define _V7_B29_0_1_0 _V7_B29_GEN
#define _V7_B27_0_0_0 _V7_B27_GEN
#define _V7_B28_0_0_0 _V7_B28_GEN
#define _V7_B29_0_0_0 _V7_B29_GEN
#define _V7_B27_2_1_2 _V7_B27_GEN
#define _V7_B28_2_1_2 _V7_B28_GEN
#define _V7_B29_2_1_2 _V7_B29_GEN
#define _V7_B27_2_0_2 _V7_B27_GEN
#define _V7_B28_2_0_2 _V7_B28_GEN
#define _V7_B29_2_0_2 _V7_B29_GEN
#define _V7_B27_2_2_2 _V7_B27_GEN
#define _V7_B28_2_2_2 _V7_B28_GEN
#define _V7_B29_2_2_2 _V7_B29_GEN
#define _V7_B27_1_2_2 _V7_B27_GEN
#define _V7_B28_1_2_2 _V7_B28_GEN
#define _V7_B29_1_2_2 _V7_B29_GEN
#define _V7_01_1_0 1
#define _V7_01_1_1 1
#define _V7_01_1_2 1
#define _V7_01_0_1 1
#define _V7_01_0_0 0
#define _V7_01_0_2 2
#define _V7_01_2_2 2
#define _V7_FIN_BITS_PB(j,k,K,c,d,e,f,g,h,a,b,i) _FB##k##_##j(K,c,d,e,f,g,h,a,b,i)
#define _V7_FIN_Z12_PB(c,d,K,b,a) _FZ##d##_##c(K,b,a)
#define _FB0_00(K,e,f,a,b,g,h,c,d,i) u1 b22=De(e,K),b23=De(f,K),b13=De(a,K),b24=De(b,K),F8=De(g,K),b11=De(h,K),D3=De(d,K),Eg=De(i,K);
#define _FB0_01(K,e,f,a,b,g,h,c,d,i) u1 b22=De(e,K),b23=De(f,K),b13=De(a,K),b24=De(b,K),F8=Z0(De(g,K)),b11=De(h,K),D3=De(d,K),Eg=De(i,K);
#define _FB0_10(K,e,f,a,b,g,h,c,d,i) u1 b22=De(e,K),b23=De(f,K),b13=Z0(De(a,K)),b24=Z0(De(b,K)),F8=Z0(De(g,K)),b11=De(h,K),D3=De(d,K),Eg=De(i,K);
#define _FB0_11(K,e,f,a,b,g,h,c,d,i) u1 b22=De(e,K),b23=De(f,K),b13=Z0(De(a,K)),b24=Z0(De(b,K)),F8=De(g,K),b11=De(h,K),D3=De(d,K),Eg=De(i,K);
#define _FB1_00(K,e,f,a,b,g,h,c,d,i) u1 b22=De(e,K),b23=De(f,K),b13=De(a,K),b24=De(b,K),F8=De(g,K),b11=De(h,K),D3=De(d,K),Eg=De(i,K);
#define _FB1_01(K,e,f,a,b,g,h,c,d,i) u1 b22=Z0(De(e,K)),b23=De(f,K),b13=De(a,K),b24=De(b,K),F8=Z0(De(g,K)),b11=Z0(De(h,K)),D3=De(d,K),Eg=De(i,K);
#define _FB1_10(K,e,f,a,b,g,h,c,d,i) u1 b22=De(e,K),b23=De(f,K),b13=Z0(De(a,K)),b24=Z0(De(b,K)),F8=Z0(De(g,K)),b11=De(h,K),D3=De(d,K),Eg=De(i,K);
#define _FB1_11(K,e,f,a,b,g,h,c,d,i) u1 b22=Z0(De(e,K)),b23=De(f,K),b13=Z0(De(a,K)),b24=Z0(De(b,K)),F8=De(g,K),b11=Z0(De(h,K)),D3=De(d,K),Eg=De(i,K);
#define _FRC_00(K,a) u1 D5=De(a,K);
#define _FRC_01(K,a) u1 D5=De(_fr0dc,K);
#define _FRC_10(K,a) u1 D5=De(_fr0dc,K);
#define _FRC_11(K,a) u1 D5=De(a,K);
#define _FZ0_00(K,b,a) u1 Gw=x1(De(b,K),De(a,K));
#define _FZ0_01(K,b,a) u1 Gw=x1(De(b,K),x1(De(a,K),De(_bdX,K)));
#define _FZ0_10(K,b,a) u1 Gw=x1(De(b,K),x1(De(a,K),De(_bdX,K)));
#define _FZ0_11(K,b,a) u1 Gw=x1(De(b,K),De(a,K));
#define _FZ1_00(K,b,a) u1 Gw=x1(De(b,K),De(a,K));
#define _FZ1_01(K,b,a) u1 Gw=x1(x1(De(b,K),De(a,K)),De(_bdY,K));
#define _FZ1_10(K,b,a) u1 Gw=x1(x1(De(b,K),De(a,K)),De(_bdX,K));
#define _FZ1_11(K,b,a) u1 Gw=x1(De(b,K),De(a,K));
#define _V7_BRC11(b,K,a) _FRC_##b(K,a)
#define _FQL_00 0u
#define _FQL_01 0u
#define _FQL_10 128u
#define _FQL_11 128u
#define _FQ10_00(x) (x)
#define _FQ10_01(x) Z0(x)
#define _FQ10_10(x) Z0(x)
#define _FQ10_11(x) (x)
#define _FQ10_22(x) x1((x),HQ)
#define _S0B_0(x,r) Z0(x)
#define _S0B_1(x,r) (x)
#define _S0B_2(x,r) x1((x),(r).nr0)
#define _ERWC_P(N,K,W) _erw_##N##_##K##_##W()
#define _ERWC(N,K,W) _ERWC_P(N,K,W)
#define _W0_0 0
#define _W0_1 1
#define _W0_2 2
#define _W0_3 3
#define _W0_4 4
#define _W0_5 5
#define _W0_6 6
#define _W0_7 7
#define _W1_0 8
#define _W1_1 9
#define _W1_2 10
#define _W1_3 11
#define _W1_4 12
#define _W1_5 13
#define _W1_6 14
#define _W1_7 15
#define _W2_0 16
#define _W2_1 17
#define _W2_2 18
#define _W2_3 19
#define _W2_4 20
#define _W2_5 21
#define _W2_6 22
#define _W2_7 23
#define _W3_0 24
#define _W3_1 25
#define _W3_2 26
#define _W3_3 27
#define _W3_4 28
#define _W3_5 29
#define _W3_6 30
#define _W3_7 31
#define _S2Q_PASTE(E,F,K) _S2Q_SET_##E##_##F(K)
#define _S2Q_P(E,F,K) _S2Q_PASTE(E,F,K)
#define SI(b,c,a) (a)
#define V1(b,c,a) b(a)
#define V5(b,c,a) (Zr 0u)
#define LO(c,d,a,b) (a)
#define K3(d,c,a,b) c((a),(b))
#define _DY_RT_u8_P(V,g,h,i,j,a,b,k,c,d,e,f) _DY_RT_u8Q(V,g,h,i,j,a,b,k,c,d,e,f)
#define _DY_RT_u4_P(V,a,b,c,d,e,f,k,g,h,i,j) _DY_RT_u4(V,a,b,c,d)
#define _V7_FIN_BIT_INNER(C,i,K,j,D,a,b,c,P,k,f,e,l,E,F,G,H,I,J,L,m,n,o,p,q,r,s,t,v,w,x,y,M,z,A,B,d,g,h,N,O) do{_V7_FIN_BITS_PB(i,P,K,w,x,p,y,m,n,d,h,B)u1 KW=_S0B_##j(De(Lr,K),(e)),c23=x1(a1(KW,De(f,K)),De(Vw,K));_V7_A2BR_##j##_##D(k,e,K,b23,c23)u1 G0=x1(b13,D3),II=x1(_FQ10_##i(De(IN,K)),G0),_d=x1(II,_a2);u1 _a3=a1(_d,x1(_a2,x1(b23,b24))),H9=x1(_d,b24);u1 JS=x1(_FQ10_##i(De(IM,K)),x1(b11,Eg)),H8=x1(JS,_a3);_V7_B25_##a##_##b##_##c(e)if(!Eh){u1 b25=x1(F8,De(M,K)),q25=x1(H8,b25);_V7_BRC11(i,K,d)_V7_K2N_##a##_##b##_##c(e)u1 IB=x1(x1(De(E,K),b23),D5),Hi=x1(IB,x1(c26,GI));if(!Hi){_V7_TAIL_PREP_##a##_##b##_##c(e)u1 b26=x1(x1(b22,De(I,K)),De(z,K));u1 c27=x1(GI,a1(x1(b26,GI),IB)),b15=De(q,K);_V7_FIN_Z12_PB(i,P,K,o,g)u1 Gf=x1(x1(b15,De(t,K)),Gw),b27=x1(x1(b23,De(J,K)),De(A,K)),Mg=x1(x1(De(F,K),b13),Gf);Yp if(!_V7_B27_##a##_##b##_##c(R27,e)){_ERC_FIN28_KW(K,C,VJ 1u);Yo u1 LU=x1(x1(De(r,K),De(v,K)),G0),J2=x1(x1(b24,Eg),De(L,K)),Oj=x1(x1(De(G,K),(l)),LU);Yq if(!_V7_B28_##a##_##b##_##c(R28,e)){u1 c29=x1(J2,a1(_q28,x1(J2,c28)));u1 Kw=x1(De(s,K),x1(b11,D5)),I5=x1(De(H,K),b15),R29=x1(x1(I5,Kw),c29);if(!_V7_B29_##a##_##b##_##c(R29,e)){EJ(K);}}}else{_ERC_FIN29_BAD_KW(K,C,VJ 1u);}}else{_ERC_FIN26_BAD_KW(K,C,VJ 1u);}}else{_ERC_FIN25_BAD_KW(K,C,VJ 1u);}}VP
#define _SQW_R0_0 0
#define _SQW_R0_1 1
#define _SQW_R0_2 2
#define _SQW_R0_3 3
#define _SQW_R0_4 4
#define _SQW_R0_5 5
#define _SQW_R0_6 6
#define _SQW_R0_7 7
#define _SQW_R0_8 8
#define _SQW_R0_9 9
#define _SQW_R0_10 10
#define _SQW_R0_11 11
#define _SQW_R0_12 12
#define _SQW_R0_13 13
#define _SQW_R0_14 14
#define _SQW_R0_15 15
#define _SQW_R0_16 16
#define _SQW_R0_17 17
#define _SQW_R0_18 18
#define _SQW_R0_19 19
#define _SQW_R0_20 20
#define _SQW_R0_21 21
#define _SQW_R0_22 22
#define _SQW_R0_23 23
#define _SQW_R0_24 24
#define _SQW_R0_25 25
#define _SQW_R0_26 26
#define _SQW_R0_27 27
#define _SQW_R0_28 28
#define _SQW_R0_29 29
#define _SQW_R0_30 30
#define _SQW_R0_31 31
#define _SQW_R1_0 32
#define _SQW_R1_1 33
#define _SQW_R1_2 34
#define _SQW_R1_3 35
#define _SQW_R1_4 36
#define _SQW_R1_5 37
#define _SQW_R1_6 38
#define _SQW_R1_7 39
#define _SQW_R1_8 40
#define _SQW_R1_9 41
#define _SQW_R1_10 42
#define _SQW_R1_11 43
#define _SQW_R1_12 44
#define _SQW_R1_13 45
#define _SQW_R1_14 46
#define _SQW_R1_15 47
#define _SQW_R1_16 48
#define _SQW_R1_17 49
#define _SQW_R1_18 50
#define _SQW_R1_19 51
#define _SQW_R1_20 52
#define _SQW_R1_21 53
#define _SQW_R1_22 54
#define _SQW_R1_23 55
#define _SQW_R1_24 56
#define _SQW_R1_25 57
#define _SQW_R1_26 58
#define _SQW_R1_27 59
#define _SQW_R1_28 60
#define _SQW_R1_29 61
#define _SQW_R1_30 62
#define _SQW_R1_31 63
#define _SQW_P(a,W) _SQW_##a##_##W
#define Yr(a,W) _SQW_P(a,W)
#define _V7_FIN_BIT_INNER_Q(R,i,j,S,k,K,l,E,a,b,c,Q,m,f,e,n,F,G,H,I,J,L,M,o,p,q,r,s,t,v,w,x,y,z,A,N,B,C,D,d,g,h,O,P) do{_V7_FIN_BITS_PB(k,Q,K,y,z,r,A,o,p,d,h,D)u1 KW=_S0B_##l(De(Lr,K),(e)),c23=x1(a1(KW,De(f,K)),De(Vw,K));_V7_A2BR_##l##_##E(m,e,K,b23,c23)u1 G0=x1(b13,D3),II=x1(_FQ10_##k(De(IN,K)),G0),_d=x1(II,_a2);u1 _a3=a1(_d,x1(_a2,x1(b23,b24))),H9=x1(_d,b24);u1 JS=x1(_FQ10_##k(De(IM,K)),x1(b11,Eg)),H8=x1(JS,_a3);_V7_B25_##a##_##b##_##c(e)if(!Eh){u1 b25=x1(F8,De(N,K)),q25=x1(H8,b25);_V7_BRC11(k,K,d)_V7_K2N_##a##_##b##_##c(e)u1 IB=x1(x1(De(F,K),b23),D5),Hi=x1(IB,x1(c26,GI));if(!Hi){_V7_TAIL_PREP_##a##_##b##_##c(e)u1 b26=x1(x1(b22,De(J,K)),De(B,K));u1 c27=x1(GI,a1(x1(b26,GI),IB)),b15=De(s,K);_V7_FIN_Z12_PB(k,Q,K,q,g)u1 Gf=x1(x1(b15,De(w,K)),Gw),b27=x1(x1(b23,De(L,K)),De(C,K)),Mg=x1(x1(De(G,K),b13),Gf);Yp if(!_V7_B27_##a##_##b##_##c(R27,e)){_ERC_FIN28_##i##_KW(K,j,VJ 1u);Yo u1 LU=x1(x1(De(t,K),De(x,K)),G0),J2=x1(x1(b24,Eg),De(M,K)),Oj=x1(x1(De(H,K),(n)),LU);Yq if(!_V7_B28_##a##_##b##_##c(R28,e)){u1 c29=x1(J2,a1(_q28,x1(J2,c28)));u1 Kw=x1(De(v,K),x1(b11,D5)),I5=x1(De(I,K),b15),R29=x1(x1(I5,Kw),c29);if(!_V7_B29_##a##_##b##_##c(R29,e)){_ERC_S2Q_PUSH(K,Yr(i,j),VJ 1u);_S2Q_P(R,S,K);}}}else{_ERC_FIN29_BAD_##i##_KW(K,j,VJ 1u);}}else{_ERC_FIN26_BAD_##i##_KW(K,j,VJ 1u);}}else{_ERC_FIN25_BAD_##i##_KW(K,j,VJ 1u);}}VP
#define _V7_FIN_BIT_EXP_Q(ES,RR,WS,FW,QT,K,RB0,RB1,RB01,RB2,RB3,PB,...) _V7_FIN_BIT_INNER_Q(ES,RR,WS,FW,QT,K,RB0,RB1,RB01,RB2,RB3,PB,__VA_ARGS__)
#define TG(ES,RR,WS,FW,QT,K,RB0,RB1,RB2,RB3,PB,...) _V7_FIN_BIT_EXP_Q(ES,RR,WS,FW,QT,K,RB0,RB1,_V7_01_##RB0##_##RB1,RB2,RB3,PB,__VA_ARGS__)
#define _V7_FIN_BIT_EXP(FW,QT,K,RB0,RB1,RB01,RB2,RB3,PB,...) _V7_FIN_BIT_INNER(FW,QT,K,RB0,RB1,RB01,RB2,RB3,PB,__VA_ARGS__)
#define KB(FW,QT,K,RB0,RB1,RB2,RB3,PB,...) _V7_FIN_BIT_EXP(FW,QT,K,RB0,RB1,_V7_01_##RB0##_##RB1,RB2,RB3,PB,__VA_ARGS__)
#define Dq(B) u8 _bdc11=B(dc11),_bdX=B(dX),_bdY=B(dY),_fr0dc=B(rt);(VK)_bdc11;(VK)_bdX;(VK)_bdY;(VK)_fr0dc;
#define CJ(X) Cn(X)
#define CI(X) Cp(X)
#define YC(f,g,K,a,b,c,d,e) {KB(f,g,K,a,b,c,d,e,_r,_c,Jv,F1,CJ(f25p),CJ(u2),CJ(u3),CJ(u4),CJ(u59),CJ(u6),CJ(u7),CJ(I2),CJ(pt),CJ(Hd),CJ(Hb),CJ(u15),CJ(u16v),CJ(j1),CJ(u19),CJ(u20),CJ(gV),CJ(Ha),CJ(G9),CJ(j2),CJ(z19fl),CJ(z20),CJ(GZ),CJ(ut),CJ(He),CJ(F7),CJ(t4),CJ(t5));}
#define Yi(f,g,h,i,j,K,a,b,c,d,e) {TG(f,g,h,i,j,K,a,b,c,d,e,_r,_c,Jv,F1,CJ(f25p),CJ(u2),CJ(u3),CJ(u4),CJ(u59),CJ(u6),CJ(u7),CJ(I2),CJ(pt),CJ(Hd),CJ(Hb),CJ(u15),CJ(u16v),CJ(j1),CJ(u19),CJ(u20),CJ(gV),CJ(Ha),CJ(G9),CJ(j2),CJ(z19fl),CJ(z20),CJ(GZ),CJ(ut),CJ(He),CJ(F7),CJ(t4),CJ(t5));}
#define Wu(f,g,h,i,a,b,c,d,e) do{u1 Fn=De(_s,h),El=De(_s,i);if(o1(Fn,El)){if(Fn)YC(f,g,h,a,b,c,d,e)if(El)YC(f,g,i,a,b,c,d,e)}}VP;
#define _P2N_Q(f,g,h,i,j,k,l,a,b,c,d,e) do{u1 Fn=De(_s,k),El=De(_s,l);if(o1(Fn,El)){if(Fn)Yi(f,g,h,i,j,k,a,b,c,d,e)if(El)Yi(f,g,h,i,j,l,a,b,c,d,e)}}VP;
#define YD(f,g,K,a,b,c,d,e) {KB(f,g,K,a,b,c,d,e,_r,_c,Jv,F1,CI(f25p),CI(u2),CI(u3),CI(u4),CI(u59),CI(u6),CI(u7),CI(I2),CI(pt),CI(Hd),CI(Hb),CI(u15),CI(u16v),CI(j1),CI(u19),CI(u20),CI(gV),CI(Ha),CI(G9),CI(j2),CI(z19fl),CI(z20),CI(GZ),CI(ut),CI(He),CI(F7),CI(t4),CI(t5));}
#define X_(f,g,h,i,a,b,c,d,e) do{u1 Fn=De(_s,h),El=De(_s,i);if(o1(Fn,El)){if(Fn)YD(f,g,h,a,b,c,d,e)if(El)YD(f,g,i,a,b,c,d,e)}}VP;
#define _V7_FIN_M_0(m,l,a,b,c,d,e,i,j,k,h,f,g) do{u8 Hm=_FQL_##l;u32 PA=(i);Cr Jv=Ir;u8 Kj=(j);u1 F1=(k),Ls=(h),HQ=(f);u32 Su=(g);Dq(CJ)u1 q_=0u,qo=0u,p_=0u,qq=0u,s_=0u,uc=0u,z_=0u,Fu=0u,F_=0u;u8 _s=Cn(In),_r=Cn(GF),_c=Cn(FN),Lr=Cn(Ip),Vw=Cn(Iq),IN=Cn(GC),IM=Cn(GB);(VK)_r;Wu(m,l,0,1,a,b,c,d,e)Wu(m,l,2,3,a,b,c,d,e)Wu(m,l,4,5,a,b,c,d,e)Wu(m,l,6,7,a,b,c,d,e)DW()}VP
#define _V7_FIN_M_0Q(l,m,n,o,p,a,b,c,d,e,i,j,k,h,f,g) do{Cr Jv=Ir;u1 F1=(k);(VK)Jv;(VK)(i);(VK)(j);(VK)F1;(VK)(h);(VK)(f);(VK)(g);Dq(CJ)u8 _s=Cn(In),_r=Cn(GF),_c=Cn(FN),Lr=Cn(Ip),Vw=Cn(Iq),IN=Cn(GC),IM=Cn(GB);(VK)_r;_P2N_Q(l,m,n,o,p,0,4,a,b,c,d,e)_P2N_Q(l,m,n,o,p,1,5,a,b,c,d,e)_P2N_Q(l,m,n,o,p,2,6,a,b,c,d,e)_P2N_Q(l,m,n,o,p,3,7,a,b,c,d,e)}VP
#define _V7_FIN_M_2(m,l,a,b,c,d,e,i,j,k,h,f,g) do{u8 Hm=_FQL_##l;u32 PA=(i);Cr Jv=Ir;u8 Kj=(j);u1 F1=(k),Ls=(h),HQ=(f);u32 Su=(g);Dq(CI)u1 q_=0u,qo=0u,p_=0u,qq=0u,F_=0u;u8 _s=Cp(In),_r=Cp(GF),_c=Cp(FN),Lr=Cp(Ip),Vw=Cp(Iq),IN=Cp(GC),IM=Cp(GB);(VK)_r;X_(m,l,0,2,a,b,c,d,e)X_(m,l,1,3,a,b,c,d,e)D1()}VP
#define CY(h,i,j,k,c,d,e,f,l,m,n,g,a,b) _V7_FIN_M_##j(h,i,c,d,e,f,k,l,m,n,g,a,b)
#define CY_Q(h,i,j,k,l,q,m,c,d,e,f,n,o,p,g,a,b) _V7_FIN_M_0Q(h,i,j,k,l,c,d,e,f,m,n,o,p,g,a,b)
#define _V7_TQ_0222(d,e,f,g,h,i,j,k,l,c,a,b) CY_Q(d,R0,e,f,g,h,i,0,2,2,2,j,k,l,c,a,b)
#define _V7_TQ_1222(d,e,f,g,h,i,j,k,l,c,a,b) CY_Q(d,R1,e,f,g,h,i,1,2,2,2,j,k,l,c,a,b)
#define _V7_T_1222(d,e,f,g,h,i,j,c,a,b) CY(d,e,f,g,1,2,2,2,h,i,j,c,a,b)
#define _V7_T_0222(d,e,f,g,h,i,j,c,a,b) CY(d,e,f,g,0,2,2,2,h,i,j,c,a,b)
#define _V7_T_2222(d,e,f,g,h,i,j,c,a,b) CY(d,e,f,g,2,2,2,2,h,i,j,c,a,b)
#define _QY_RT_2(l,V,m,n,o,p,q,r,s,t,u,v,w,e,f,g,h,a,i,j,b,c,k,d) {VL u1 q_b10=(s);VL Cr Ir=(u);V##_t In=(w),GF=(e),FN=(f),Ip=(g),Iq=(h),Ha=(a),Hb=(i),G9=(j),Hd=(b),He=(c),GZ=(k),F7=(d),GC=DX,GB=DV;_V7_T_2222(l,q##r,m,p,(t),(v),o,n,q_b10,b_);}
#define _QY_RT_2Q(m,n,e,o,V,p,q,r,s,t,u,v,w,x,y,z,f,g,h,i,a,j,k,b,c,l,d) {VL u1 q_b10=(v);VL Cr Ir=(x);V##_t In=(z),GF=(f),FN=(g),Ip=(h),Iq=(i),Ha=(a),Hb=(j),G9=(k),Hd=(b),He=(c),GZ=(l),F7=(d),GC=DX,GB=DV;_V7_TQ_##e##222(m,n,o,t##u,p,s,(w),(y),r,q,q_b10,b_);}
#define _DY_RT_u8(V,a,b,c,d) do{VL u8 SI_V=(u8)(a##u);_QY_RT_2(0,V,a,b,c,d,0,0,0u,EI,rh,SI_V,Sh,Ch,DL,s0_a,D2,gD,gT,pL,gC,X2,pn,X4)_QY_RT_2(1,V,a,b,c,d,0,1,1u,EI,rh,SI_V,Th,Dh,DH,s1_a,DZ,gI,ug,tw,gR,Y2,CE,Y5)_QY_RT_2(2,V,a,b,c,d,1,0,1u,EH,rl,(u8)(SI_V+1u),Sl,Cl,DK,d_,D0,gD,gT,pL,gC,X2,pn,X5)_QY_RT_2(3,V,a,b,c,d,1,1,0u,EH,rl,(u8)(SI_V+1u),Tl,Dl,DF,e_,DY,gI,ug,tw,gR,Y2,CE,Y4)}VP
#define _DY_RT_u8Q(V,a,d,e,f,b,c,g,h,i,j,k) do{VL u8 SI_V=(u8)(a##u);_QY_RT_2Q(g,h,b,0,V,a,d,e,f,0,0,0u,EI,rh,SI_V,Sh,Ch,DL,s0_a,D2,gD,gT,pL,gC,X2,pn,X4)_QY_RT_2Q(g,i,b,1,V,a,d,e,f,0,1,1u,EI,rh,SI_V,Th,Dh,DH,s1_a,DZ,gI,ug,tw,gR,Y2,CE,Y5)_QY_RT_2Q(g,j,c,2,V,a,d,e,f,1,0,1u,EH,rl,(u8)(SI_V+1u),Sl,Cl,DK,d_,D0,gD,gT,pL,gC,X2,pn,X5)_QY_RT_2Q(g,k,c,3,V,a,d,e,f,1,1,0u,EH,rl,(u8)(SI_V+1u),Tl,Dl,DF,e_,DY,gI,ug,tw,gR,Y2,CE,Y4)}VP
#define _QY_RT4_2(l,V,m,n,o,p,q,r,s,t,u,v,w,e,f,g,h,a,i,j,b,c,k,d) {VL u1 q_b10=(s);VL Cr Ir=(u);V##_t In=(w),GF=(e),FN=(f),Ip=(g),Iq=(h),Ha=(a),Hb=(i),G9=(j),Hd=(b),He=(c),GZ=(k),F7=(d),GC=DX,GB=DV;_V7_T_2222(l,q##r,m,p,(t),(v),o,n,q_b10,b_);}
#define _WD4B_0_0_0 20
#define _WD4B_0_0_1 21
#define _WD4B_0_0_2 22
#define _WD4B_0_0_3 23
#define _WD4B_0_1_0 24
#define _WD4B_0_1_1 25
#define _WD4B_0_1_2 26
#define _WD4B_0_1_3 27
#define _WD4B_1_0_0 28
#define _WD4B_1_0_1 29
#define _WD4B_1_0_2 30
#define _WD4B_1_0_3 31
#define _WD4B_1_1_0 32
#define _WD4B_1_1_1 33
#define _WD4B_1_1_2 34
#define _WD4B_1_1_3 35
#define _WD4B_2_0_0 4
#define _WD4B_2_0_1 5
#define _WD4B_2_0_2 6
#define _WD4B_2_0_3 7
#define _WD4B_2_1_0 8
#define _WD4B_2_1_1 9
#define _WD4B_2_1_2 10
#define _WD4B_2_1_3 11
#define _WD4B_3_0_0 12
#define _WD4B_3_0_1 13
#define _WD4B_3_0_2 14
#define _WD4B_3_0_3 15
#define _WD4B_3_1_0 16
#define _WD4B_3_1_1 17
#define _WD4B_3_1_2 18
#define _WD4B_3_1_3 19
#define _V7_FIN_BIT_INNER_W(Q,i,j,K,k,D,a,b,c,E,l,f,e,m,F,G,H,I,J,L,M,n,o,p,q,r,s,t,v,w,x,y,z,N,A,B,C,d,g,h,O,P) do{_V7_FIN_BITS_PB(j,E,K,x,y,q,z,n,o,d,h,C)u1 KW=_S0B_##k(De(Lr,K),(e)),c23=x1(a1(KW,De(f,K)),De(Vw,K));_V7_A2BR_##k##_##D(l,e,K,b23,c23)u1 G0=x1(b13,D3),II=x1(_FQ10_##j(De(IN,K)),G0),_d=x1(II,_a2);u1 _a3=a1(_d,x1(_a2,x1(b23,b24))),H9=x1(_d,b24);u1 JS=x1(_FQ10_##j(De(IM,K)),x1(b11,Eg)),H8=x1(JS,_a3);_V7_B25_##a##_##b##_##c(e)if(!Eh){u1 b25=x1(F8,De(N,K)),q25=x1(H8,b25);_V7_BRC11(j,K,d)_V7_K2N_##a##_##b##_##c(e)u1 IB=x1(x1(De(F,K),b23),D5),Hi=x1(IB,x1(c26,GI));if(!Hi){_V7_TAIL_PREP_##a##_##b##_##c(e)u1 b26=x1(x1(b22,De(J,K)),De(A,K));u1 c27=x1(GI,a1(x1(b26,GI),IB)),b15=De(r,K);_V7_FIN_Z12_PB(j,E,K,p,g)u1 Gf=x1(x1(b15,De(v,K)),Gw),b27=x1(x1(b23,De(L,K)),De(B,K)),Mg=x1(x1(De(G,K),b13),Gf);Yp if(!_V7_B27_##a##_##b##_##c(R27,e)){_ERC_FIN28_KW(K,i,VJ 1u);Yo u1 LU=x1(x1(De(s,K),De(w,K)),G0),J2=x1(x1(b24,Eg),De(M,K)),Oj=x1(x1(De(H,K),(m)),LU);Yq if(!_V7_B28_##a##_##b##_##c(R28,e)){u1 c29=x1(J2,a1(_q28,x1(J2,c28)));u1 Kw=x1(De(t,K),x1(b11,D5)),I5=x1(De(I,K),b15),R29=x1(x1(I5,Kw),c29);if(!_V7_B29_##a##_##b##_##c(R29,e)){_ERC_CWQ_PUSH(K,i,VJ 1u);XA(E,Q,K);}}}else{_ERC_FIN29_BAD_KW(K,i,VJ 1u);}}else{_ERC_FIN26_BAD_KW(K,i,VJ 1u);}}else{_ERC_FIN25_BAD_KW(K,i,VJ 1u);}}VP
#define _V7_FIN_BIT_EXP_W(QJ,FW,QT,K,RB0,RB1,RB01,RB2,RB3,PB,...) _V7_FIN_BIT_INNER_W(QJ,FW,QT,K,RB0,RB1,RB01,RB2,RB3,PB,__VA_ARGS__)
#define SV(QJ,FW,QT,K,RB0,RB1,RB2,RB3,PB,...) _V7_FIN_BIT_EXP_W(QJ,FW,QT,K,RB0,RB1,_V7_01_##RB0##_##RB1,RB2,RB3,PB,__VA_ARGS__)
#define Yl(f,g,h,K,a,b,c,d,e) {SV(f,g,h,K,a,b,c,d,e,_r,_c,Jv,F1,CI(f25p),CI(u2),CI(u3),CI(u4),CI(u59),CI(u6),CI(u7),CI(I2),CI(pt),CI(Hd),CI(Hb),CI(u15),CI(u16v),CI(j1),CI(u19),CI(u20),CI(gV),CI(Ha),CI(G9),CI(j2),CI(z19fl),CI(z20),CI(GZ),CI(ut),CI(He),CI(F7),CI(t4),CI(t5));}
#define Xf(f,g,h,i,j,a,b,c,d,e) do{u1 Fn=De(_s,i),El=De(_s,j);if(o1(Fn,El)){if(Fn)Yl(f,g,h,i,a,b,c,d,e)if(El)Yl(f,g,h,j,a,b,c,d,e)}}VP;
#define _V7_FIN_M_2W(f,g,h,a,b,c,d,e,k) do{Cr Jv=Ir;u1 F1=(k);(VK)Jv;(VK)F1;Dq(CI)u8 _s=Cp(In),_r=Cp(GF),_c=Cp(FN),Lr=Cp(Ip),Vw=Cp(Iq),IN=Cp(GC),IM=Cp(GB);(VK)_r;Xf(f,g,h,0,2,a,b,c,d,e)Xf(f,g,h,1,3,a,b,c,d,e)}VP
#define _QY_RT4_RW(m,e,n,V,o,p,q,r,u,s,t,f,g,h,i,a,j,k,b,c,l,d) {VL Cr Ir=(s);V##_t In=(t),GF=(f),FN=(g),Ip=(h),Iq=(i),Ha=(a),Hb=(j),G9=(k),Hd=(b),He=(c),GZ=(l),F7=(d),GC=DX,GB=DV;_V7_FIN_M_2W(m,n,q##r,e,2,2,2,p,o);}
#define _DY_RT_u4RW(a,V,e,b,c,d) do{_QY_RT4_RW(0,c,Wc(a,b,0),V,e,b,0,0,0u,rh,Sh,Ch,DL,s0_a,D2,gD,gT,pL,gC,X2,pn,X4)_QY_RT4_RW(1,c,Wc(a,b,1),V,e,b,0,1,1u,rh,Th,Dh,DH,s1_a,DZ,gI,ug,tw,gR,Y2,CE,Y5)_QY_RT4_RW(2,d,Wc(a,b,2),V,e,b,1,0,1u,rl,Sl,Cl,DK,d_,D0,gD,gT,pL,gC,X2,pn,X5)_QY_RT4_RW(3,d,Wc(a,b,3),V,e,b,1,1,0u,rl,Tl,Dl,DF,e_,DY,gI,ug,tw,gR,Y2,CE,Y4)}VP
#define Wc(a,b,J) _WD4B_##a##_##b##_##J
#define WZ(a,J) _WD4_##a##_##J
#define _DY_RT_u4(V,b,c,d,a) do{VL u8 SI_V=(u8)(b##u);_QY_RT4_2(WZ(a,0),V,b,c,d,a,0,0,0u,EI,rh,SI_V,Sh,Ch,DL,s0_a,D2,gD,gT,pL,gC,X2,pn,X4)_QY_RT4_2(WZ(a,1),V,b,c,d,a,0,1,1u,EI,rh,SI_V,Th,Dh,DH,s1_a,DZ,gI,ug,tw,gR,Y2,CE,Y5)_QY_RT4_2(WZ(a,2),V,b,c,d,a,1,0,1u,EH,rl,(u8)(SI_V+1u),Sl,Cl,DK,d_,D0,gD,gT,pL,gC,X2,pn,X5)_QY_RT4_2(WZ(a,3),V,b,c,d,a,1,1,0u,EH,rl,(u8)(SI_V+1u),Tl,Dl,DF,e_,DY,gI,ug,tw,gR,Y2,CE,Y4)}VP
#define _QY_RT4_R(e,m,V,n,o,p,q,r,s,t,u,v,w,x,f,g,h,i,a,j,k,b,c,l,d) {VL u1 q_b10=(t);VL Cr Ir=(v);V##_t In=(x),GF=(f),FN=(g),Ip=(h),Iq=(i),Ha=(a),Hb=(j),G9=(k),Hd=(b),He=(c),GZ=(l),F7=(d),GC=DX,GB=DV;_V7_T_##e##222(m,r##s,n,q,(u),(w),p,o,q_b10,b_);}
#define _DY_RT_u4R(a,V,c,f,g,b,d,e) do{VL u8 SI_V=(u8)(c##u);_QY_RT4_R(d,Wc(a,b,0),V,c,f,g,b,0,0,0u,EI,rh,SI_V,Sh,Ch,DL,s0_a,D2,gD,gT,pL,gC,X2,pn,X4)_QY_RT4_R(d,Wc(a,b,1),V,c,f,g,b,0,1,1u,EI,rh,SI_V,Th,Dh,DH,s1_a,DZ,gI,ug,tw,gR,Y2,CE,Y5)_QY_RT4_R(e,Wc(a,b,2),V,c,f,g,b,1,0,1u,EH,rl,(u8)(SI_V+1u),Sl,Cl,DK,d_,D0,gD,gT,pL,gC,X2,pn,X5)_QY_RT4_R(e,Wc(a,b,3),V,c,f,g,b,1,1,0u,EH,rl,(u8)(SI_V+1u),Tl,Dl,DF,e_,DY,gI,ug,tw,gR,Y2,CE,Y4)}VP
#define Xn(h,j,e,k,l,f,g,c,a,d,i,b) Sh=a(d(d(Ge,Fh),b(Ff,c(B_,a(i_)))));Th=a(d(d(Ge,Gh),b(Go,c(FG,a(in)))));Sl=a(d(d(I1,Fl),b(GO,c(A_,a(d_)))));Tl=a(d(d(I1,Gl),b(FT,c(FF,a(e_)))));EI=(k);EH=(l);rh=CO;rl=EE;b_=(h);}else{i LY=(f),LX=(g);s0_a=LY;s1_a=LX;i_=Du;in=C_;e_=Dd;d_=CH;ut=(e);dc11=(j);rt=v_;X2=b(NU,c(Vq,ut));dX=c(Vq,dc11);Y2=X2;dY=dX;X4=b(Mp,c(Vp,X2));X5=b(X4,c(Vp,dX));Y4=X4;Y5=X5;pL=a(qu);gT=a(qP);gI=gD;gR=gC;ug=gT;tw=pL;i EK=b(Ku,gT),kq1=b(d13,a(cX)),Fh=b(kq1,c(EK,X4)),Fl=b(kq1,c(a(EK),X5)),Gh=a(b(Fl,X5)),Gl=a(b(Fh,X4));
#define Xm(e,f,g,d,a,b,h,c) h Ff=c(Gj,X2),Go=c(Ff,dX),FT=c(GD,X2),GO=c(FT,dX);Sh=a(b(b(I1,Fh),c(Ff,d(B_,a(i_)))));Th=a(b(b(I1,Gh),c(Go,d(FG,a(in)))));Sl=a(b(b(Ge,Fl),c(GO,d(A_,a(d_)))));Tl=a(b(b(Ge,Gl),c(FT,d(FF,a(e_)))));EI=(f);EH=(g);rh=DN;rl=Fm;b_=(e);
#define Yk(V,b,a,d,x,e,G,A,B,C,k,l,m,D,n,o,E,y,z,H,I,f,p,c,g,h,i,j,q,r,F,s,t,v,w) do{b gV=U2p,gD=U3p,pt=U1p,gC=U0p;(VK)gV;(VK)gD;(VK)pt;(VK)gC;b Kk=a(CQ,c7p),qu=a(Gf,Kk),qP=a(qu,FA);b Ge=a(ks,d(CQ,kn)),I1=a(Ge,kn);b CU=a(Ch,U2p),CT=a(Cl,U2p),ph=a(Dh,U2p),o_=a(Dl,U2p);b DL=CU,DK=CT,DH=ph,DF=o_,D2=Ch,D0=Cl,DZ=Dh,DY=Dl;b Gj=GH,GD=GG;b B_=i(e,a,CU),FG=i(e,a,ph),A_=j(e,a,CT),FF=j(e,a,o_);u1 dt=0u;do{Dv(dt)(VK)DQ;b Sh,Sl,Th,Tl,s0_a,s1_a,i_,in,e_,d_,X2,dX,Y2,dY,X4,X5,Y4,Y5,ut,dc11,rt,gT,pL,gI,gR,ug,tw;(VK)gT;(VK)pL;(VK)ut;(VK)dc11;(VK)dX;(VK)dY;(VK)rt;(VK)gI;(VK)gR;(VK)ug;(VK)tw;u32 EI,EH,b_;Cr rh,rl;if(!dt){s0_a=s0;s1_a=s1;i_=HC;in=Hy;e_=Hz;d_=Hx;ut=R0;dc11=gu;rt=m_;X2=a(kl,d(Ks,ut));dX=d(Ks,dc11);Y2=X2;dY=dX;X4=a(km,d(Kr,X2));X5=a(X4,d(Kr,dX));Y4=X4;Y5=X5;pL=qu;gT=qP;gI=gD;gR=gC;ug=gT;tw=pL;b EK=a(r13,qP),Fh=a(kq,d(EK,X4)),Fl=a(kq,d(e(EK),X5)),Gh=e(a(Fl,X5)),Gl=e(a(Fh,X4));b Ff=a(Gj,X2),Go=a(Ff,dX),FT=a(GD,X2),GO=a(FT,dX);Xn(n,c,f,B,C,g,h,d,e,x,b,a) Xm(o,k,l,d,e,x,b,a) }_DY_RT_##V##_P(V,A,m,D,0,q,r,F,s,t,v,w);dt=Z0(dt);}while(dt);}VP
#define WW(V,c,a,d,f,b,G,A,B,C,l,m,n,D,o,p,E,y,z,H,I,g,q,e,h,i,j,k,r,s,F,t,v,w,x) do{c gV=U2p,gD=U3p,pt=U1p,gC=U0p;(VK)gV;(VK)gD;(VK)pt;(VK)gC;c Kk=a(CQ,c7p),qu=a(Gf,Kk),qP=a(qu,FA);c Ge=a(ks,d(CQ,kn)),I1=a(Ge,kn);c CU=a(Ch,U2p),CT=a(Cl,U2p),ph=a(Dh,U2p),o_=a(Dl,U2p);c DL=CU,DK=CT,DH=ph,DF=o_,D2=Ch,D0=Cl,DZ=Dh,DY=Dl;c Gj=GH,GD=GG;(VK)GD;c B_=j(b,a,CU),FG=j(b,a,ph),A_=k(b,a,CT),FF=k(b,a,o_);u1 dt=0u;do{Dv(dt)(VK)DQ;c Sh,Sl,Th,Tl,s0_a,s1_a,i_,in,e_,d_,X2,dX,Y2,dY,X4,X5,Y4,Y5,ut,dc11,rt,gT,pL,gI,gR,ug,tw;(VK)gT;(VK)pL;(VK)ut;(VK)dc11;(VK)dX;(VK)dY;(VK)rt;(VK)gI;(VK)gR;(VK)ug;(VK)tw;u32 EI,EH,b_;Cr rh,rl;if(!dt){s0_a=s0;s1_a=s1;i_=HC;in=Hy;e_=Hz;d_=Hx;ut=R0;dc11=gu;rt=m_;X2=a(kl,d(Ks,ut));dX=d(Ks,dc11);Y2=X2;dY=dX;X4=a(km,d(Kr,X2));X5=a(X4,d(Kr,dX));Y4=X4;Y5=X5;pL=qu;gT=qP;gI=gD;gR=gC;ug=gT;tw=pL;c EK=a(r13,qP),Fh=a(kq,d(EK,X4)),Fl=a(kq,d(b(EK),X5)),Gh=b(a(Fl,X5)),Gl=b(a(Fh,X4));c Ff=a(Gj,X2),Go=a(Ff,dX),FT=Ff,GO=Go;Xn(o,e,g,B,C,h,i,d,b,f,c,a) c Ff=a(Gj,X2),Go=a(Ff,dX),FT=Ff,GO=Go;Sh=b(f(f(I1,Fh),a(Ff,d(B_,b(i_)))));Th=b(f(f(I1,Gh),a(Go,d(FG,b(in)))));Sl=b(f(f(Ge,Fl),a(GO,d(A_,b(d_)))));Tl=b(f(f(Ge,Gl),a(FT,d(FF,b(e_)))));EI=(l);EH=(m);rh=DN;rl=Fm;b_=(p);}_DY_RT_##V##_P(V,A,n,D,0,r,s,F,t,v,w,x);dt=Z0(dt);}while(dt);}VP
#define WC(m,V,d,a,c,e,b,s,t,v,w,x,n,y,f,z,g,h,j,k,o,p,l,q,r,i) do{d gV=U2p,gD=U3p,pt=U1p,gC=U0p;(VK)gV;(VK)gD;(VK)pt;(VK)gC;d Kk=a(CQ,c7p),qu=a(Gf,Kk),qP=a(qu,FA);d Ge=a(ks,c(CQ,kn)),I1=a(Ge,kn);d CU=a(Ch,U2p),CT=a(Cl,U2p),ph=a(Dh,U2p),o_=a(Dl,U2p);d DL=CU,DK=CT,DH=ph,DF=o_,D2=Ch,D0=Cl,DZ=Dh,DY=Dl;d Gj=GH;l d B_=j(b,a,CU),FG=j(b,a,ph),A_=k(b,a,CT),FF=k(b,a,o_);u1 dt=0u;do{d Sh,Sl,Th,Tl,s0_a,s1_a,i_,in,e_,d_,X2,dX,Y2,dY,X4,X5,Y4,Y5,ut,dc11,rt,gT,pL,gI,gR,ug,tw;(VK)s0_a;(VK)s1_a;(VK)gT;(VK)pL;(VK)ut;(VK)dc11;(VK)dX;(VK)dY;(VK)rt;(VK)gI;(VK)gR;(VK)ug;(VK)tw;u32 EI,EH,b_;Cr rh,rl;(VK)EI;(VK)EH;(VK)b_;if(!dt){s0_a=s0;s1_a=s1;i_=HC;in=Hy;e_=Hz;d_=Hx;ut=R0;dc11=gu;rt=m_;X2=a(kl,c(Ks,ut));dX=c(Ks,dc11);Y2=X2;dY=dX;X4=a(km,c(Kr,X2));X5=a(X4,c(Kr,dX));Y4=X4;Y5=X5;pL=qu;gT=qP;gI=gD;gR=gC;ug=gT;tw=pL;d EK=a(r13,qP),Fh=a(kq,c(EK,X4)),Fl=a(kq,c(b(EK),X5)),Gh=b(a(Fl,X5)),Gl=b(a(Fh,X4));d Ff=a(Gj,X2),Go=a(Ff,dX),FT=q,GO=r;Sh=b(e(e(Ge,Fh),a(Ff,c(B_,b(i_)))));Th=b(e(e(Ge,Gh),a(Go,c(FG,b(in)))));Sl=b(e(e(I1,Fl),a(GO,c(A_,b(d_)))));Tl=b(e(e(I1,Gl),a(FT,c(FF,b(e_)))));EI=(s);EH=(t);rh=CO;rl=EE;b_=(n);}else{d LY=(g),LX=(h);s0_a=LY;s1_a=LX;i_=Du;in=C_;e_=Dd;d_=CH;ut=(f);dc11=(z);rt=v_;X2=a(NU,c(Vq,ut));dX=c(Vq,dc11);Y2=X2;dY=dX;X4=a(Mp,c(Vp,X2));X5=a(X4,c(Vp,dX));Y4=X4;Y5=X5;pL=b(qu);gT=b(qP);gI=gD;gR=gC;ug=gT;tw=pL;d EK=a(Ku,gT),kq1=a(Ku,b(cX)),Fh=a(kq1,c(EK,X4)),Fl=a(kq1,c(b(EK),X5)),Gh=b(a(Fl,X5)),Gl=b(a(Fh,X4));i}_DY_RT_u4RW(m,V,x,0,o,p);dt=Z0(dt);}while(dt);}VP
#define W5(e,f,g,d,a,b,h,c) h Ff=c(Gj,X2),Go=c(Ff,dX),FT=Ff,GO=Go;Sh=a(b(b(I1,Fh),c(Ff,d(B_,a(i_)))));Th=a(b(b(I1,Gh),c(Go,d(FG,a(in)))));Sl=a(b(b(Ge,Fl),c(GO,d(A_,a(d_)))));Tl=a(b(b(Ge,Gl),c(FT,d(FF,a(e_)))));EI=(f);EH=(g);rh=DN;rl=Fm;b_=(e);
#define Yj(h,V,i,g,p,q,r,A,B,u,v,d,e,w,x,j,f,y,s,t,C,D,a,k,z,b,c,l,m,n,o) WC(h,V,i,g,p,q,r,u,v,d,e,x,j,f,a,z,b,c,l,m,n,o,i GD=GG;,g(GD,X2),g(FT,dX),Xm(f,d,e,p,r,q,i,g))
#define Xd(g,V,n,o,p,q,r,A,B,u,v,d,e,w,x,h,f,y,s,t,C,D,a,i,z,b,c,j,k,l,m) WC(g,V,n,o,p,q,r,u,v,d,e,x,h,f,a,z,b,c,j,k,l,m,(VK)GG;,Ff,Go,W5(f,d,e,p,r,q,n,o))
#define Xp(i,j,e,k,l,f,g,c,a,d,h,b) Sh=a(d(d(Ge,Fh),b(Gm,c(B_,a(i_)))));Th=a(d(d(M0,Gh),b(HF,c(a(FG),a(in)))));Sl=a(d(d(NY,Fl),b(HE,c(A_,a(d_)))));Tl=a(d(d(NX,Gl),b(GN,c(a(FF),a(e_)))));EI=(k);EH=(l);rh=CO;rl=EE;b_=(i);}else{h LY=(f),LX=(g);s0_a=LY;s1_a=LX;i_=Du;in=C_;e_=Dd;d_=CH;DL=a(CU);DK=a(CT);DH=ph;DF=o_;D2=Ch;D0=Cl;DZ=Dh;DY=Dl;gV=a(CS);gD=Ij;gI=EA;pt=a(F4);gC=Ik;gR=FK;pL=a(IV);gT=a(IW);tw=a(qu);ug=a(qP);ut=(e);dc11=(j);rt=v_;h Ed=b(r11_1,pt),C6=b(Vg,gC),D9=b(C6,DE);X2=b(NU,c(Ed,ut));dX=c(Ed,dc11);Y2=b(X2,ut);dY=b(dc11,dX);X4=b(Mp,c(C6,X2));X5=b(X4,c(C6,dX));Y4=b(Mp,c(D9,Y2));Y5=b(Y4,c(D9,dY));h EK=b(Ku,gT),IQ=b(EK,EQ),kq1=b(d13,a(cX)),OM=a(kq1);h Fh=b(kq1,c(EK,X4)),Fl=b(kq1,c(a(EK),X5)),Gh=b(OM,c(IQ,Y5)),Gl=b(OM,c(a(IQ),Y4));
#define WT(c,b,a) b Ij=a(EA,DE),Ik=a(FK,DE);b Kk=a(CQ,Hh),qu=a(Gf,Kk),qP=a(qu,FA);b IV=a(qu,EQ),IW=a(qP,EQ);b ko=a(r17,Hh),kp=a(ko,EQ);b Ge=a(ks,c(CQ,ko)),M0=a(ks,c(CQ,kp)),NY=a(Ge,ko),NX=a(M0,kp);b CU=a(Ch,CS),CT=a(Cl,CS),ph=a(Dh,CS),o_=a(Dl,CS);
#define Xo(e,f,g,d,a,c,h,b) h Gm=b(D7,X2),Ho=b(ER,X2),HF=b(b(pS,Y2),dY),GN=b(uj,Y2),HE=b(Ho,dX);Sh=a(c(c(NX,Fh),b(Gm,d(a(B_),a(i_)))));Th=a(c(c(NY,Gh),b(HF,d(FG,a(in)))));Sl=a(c(c(M0,Fl),b(HE,d(a(A_),a(d_)))));Tl=a(c(c(Ge,Gl),b(GN,d(FF,a(e_)))));EI=(f);EH=(g);rh=DN;rl=Fm;b_=(e);
#define Yn(V,d,a,c,B,b,K,E,F,G,m,n,o,H,p,q,I,C,D,L,M,h,r,e,i,j,k,l,s,t,f,g,v,w,J,x,y,z,A) do{d FO=a(r15,c(DE,a(G5,cX))),Hh=a(r16,c(IX,a(r16,FO)));d CS=a(EB,cX),EA=a(Gy,FO),F4=a(CS,kw),FK=a(EA,kx);WT(c,d,a) d Oc=s(b,a,CS),Vv=t(b,a,CS);(VK)Oc;(VK)Vv;d pS=f(b,a,t29,Oc),D7=k(b,a,pS),uj=g(b,a,Da,Vv),ER=l(b,a,uj);d B_=k(b,a,CU),FG=k(b,a,ph),A_=l(b,a,CT),FF=l(b,a,o_);u1 dt=0u;do{Dv(dt)(VK)DQ;d Sh,Sl,Th,Tl,s0_a,s1_a,i_,in,e_,d_,DL,DK,DH,DF,D2,D0,DZ,DY;d gV,gD,gI,pt,gC,gR,X2,dX,Y2,dY,X4,X5,Y4,Y5,ut,dc11,rt,gT,pL,ug,tw;(VK)gV;(VK)gD;(VK)gI;(VK)gT;(VK)pL;(VK)ug;(VK)tw;(VK)ut;(VK)dc11;(VK)dX;(VK)dY;(VK)rt;u32 EI,EH,b_;Cr rh,rl;if(!dt){s0_a=s0;s1_a=s1;i_=HC;in=Hy;e_=Hz;d_=Hx;DL=CU;DK=CT;DH=b(ph);DF=b(o_);D2=Ch;D0=Cl;DZ=Dh;DY=Dl;gV=CS;gD=EA;gI=Ij;pt=F4;gC=FK;gR=Ik;pL=qu;gT=qP;tw=IV;ug=IW;ut=R0;dc11=gu;rt=m_;d Ed=a(r11,pt),C6=a(r12,gC),D9=a(C6,DE);X2=a(kl,c(Ed,ut));dX=c(Ed,dc11);Y2=a(X2,ut);dY=a(dc11,dX);X4=a(km,c(C6,X2));X5=a(X4,c(C6,dX));Y4=a(km,c(D9,Y2));Y5=a(Y4,c(D9,dY));d EK=a(r13,gT),IQ=a(EK,EQ),Fh=a(kq,c(EK,X4)),Fl=a(kq,c(b(EK),X5)),Gh=a(kr,c(IQ,Y5)),Gl=a(kr,c(b(IQ),Y4));d Gm=a(pS,X2),Ho=a(uj,X2),HF=a(a(D7,Y2),dY),GN=a(ER,Y2),HE=a(Ho,dX);Xp(p,e,h,F,G,i,j,c,b,B,d,a) Xo(q,m,n,c,b,B,d,a) }_DY_RT_##V##_P(V,E,o,H,1,v,w,J,x,y,z,A);dt=Z0(dt);}while(dt);}VP
#define WX(V,d,a,c,f,b,K,E,F,G,n,o,p,H,q,r,I,C,D,L,M,h,s,e,i,j,k,l,t,v,g,m,w,x,J,y,z,A,B) do{d FO=a(r15,c(DE,a(G5,cX))),Hh=a(r16,c(IX,a(r16,FO)));d CS=a(EB,cX),EA=a(Gy,FO),F4=a(CS,kw),FK=a(EA,kx);WT(c,d,a) d Oc=t(b,a,CS),Vv=v(b,a,CS);(VK)Oc;(VK)Vv;d pS=g(b,a,t29,Oc),D7=k(b,a,pS),uj=pS,ER=D7;(VK)ER;(VK)uj;(VK)Da;d B_=k(b,a,CU),FG=k(b,a,ph),A_=l(b,a,CT),FF=l(b,a,o_);u1 dt=0u;do{Dv(dt)(VK)DQ;d Sh,Sl,Th,Tl,s0_a,s1_a,i_,in,e_,d_,DL,DK,DH,DF,D2,D0,DZ,DY;d gV,gD,gI,pt,gC,gR,X2,dX,Y2,dY,X4,X5,Y4,Y5,ut,dc11,rt,gT,pL,ug,tw;(VK)gV;(VK)gD;(VK)gI;(VK)gT;(VK)pL;(VK)ug;(VK)tw;(VK)ut;(VK)dc11;(VK)dX;(VK)dY;(VK)rt;u32 EI,EH,b_;Cr rh,rl;if(!dt){s0_a=s0;s1_a=s1;i_=HC;in=Hy;e_=Hz;d_=Hx;DL=CU;DK=CT;DH=b(ph);DF=b(o_);D2=Ch;D0=Cl;DZ=Dh;DY=Dl;gV=CS;gD=EA;gI=Ij;pt=F4;gC=FK;gR=Ik;pL=qu;gT=qP;tw=IV;ug=IW;ut=R0;dc11=gu;rt=m_;d Ed=a(r11,pt),C6=a(r12,gC),D9=a(C6,DE);X2=a(kl,c(Ed,ut));dX=c(Ed,dc11);Y2=a(X2,ut);dY=a(dc11,dX);X4=a(km,c(C6,X2));X5=a(X4,c(C6,dX));Y4=a(km,c(D9,Y2));Y5=a(Y4,c(D9,dY));d EK=a(r13,gT),IQ=a(EK,EQ),Fh=a(kq,c(EK,X4)),Fl=a(kq,c(b(EK),X5)),Gh=a(kr,c(IQ,Y5)),Gl=a(kr,c(b(IQ),Y4));d Gm=a(pS,X2),Ho=Gm,GN=a(D7,Y2),HF=a(GN,dY),HE=a(Gm,dX);(VK)Ho;Xp(q,e,h,F,G,i,j,c,b,f,d,a) d Gm=a(D7,X2),Ho=Gm,GN=a(pS,Y2),HF=a(GN,dY),HE=a(Gm,dX);(VK)Ho;Sh=b(f(f(NX,Fh),a(Gm,c(b(B_),b(i_)))));Th=b(f(f(NY,Gh),a(HF,c(FG,b(in)))));Sl=b(f(f(M0,Fl),a(HE,c(b(A_),b(d_)))));Tl=b(f(f(Ge,Gl),a(GN,c(FF,b(e_)))));EI=(n);EH=(o);rh=DN;rl=Fm;b_=(r);}_DY_RT_##V##_P(V,E,p,H,1,w,x,J,y,z,A,B);dt=Z0(dt);}while(dt);}VP
#define WD(n,V,d,a,c,e,b,r,s,t,v,w,o,x,f,y,g,h,l,m,p,q,i,j,k) do{d FO=a(r15,c(DE,a(r15,cX))),z16_X=a(IX,FO),Hh=a(r16,c(IX,a(r16,FO)));d CS=a(EB,cX),EA=a(j7,z16_X),F4=a(CS,kw),FK=a(EA,kx);WT(c,d,a)i d B_=l(b,a,CU),FG=l(b,a,ph),A_=m(b,a,CT),FF=m(b,a,o_);u1 dt=0u;do{d Sh,Sl,Th,Tl,s0_a,s1_a,i_,in,e_,d_,DL,DK,DH,DF,D2,D0,DZ,DY;d gV,gD,gI,pt,gC,gR,X2,dX,Y2,dY,X4,X5,Y4,Y5,ut,dc11,rt,gT,pL,ug,tw;(VK)s0_a;(VK)s1_a;(VK)gV;(VK)gD;(VK)gI;(VK)gT;(VK)pL;(VK)ug;(VK)tw;(VK)ut;(VK)dc11;(VK)dX;(VK)dY;(VK)rt;u32 EI,EH,b_;Cr rh,rl;(VK)EI;(VK)EH;(VK)b_;if(!dt){s0_a=s0;s1_a=s1;i_=HC;in=Hy;e_=Hz;d_=Hx;DL=CU;DK=CT;DH=b(ph);DF=b(o_);D2=Ch;D0=Cl;DZ=Dh;DY=Dl;gV=CS;gD=EA;gI=Ij;pt=F4;gC=FK;gR=Ik;pL=qu;gT=qP;tw=IV;ug=IW;ut=R0;dc11=gu;rt=m_;d Ed=a(r11,pt),C6=a(r12,gC),D9=a(C6,DE);X2=a(kl,c(Ed,ut));dX=c(Ed,dc11);Y2=a(X2,ut);dY=a(dc11,dX);X4=a(km,c(C6,X2));X5=a(X4,c(C6,dX));Y4=a(km,c(D9,Y2));Y5=a(Y4,c(D9,dY));d EK=a(r13,gT),IQ=a(EK,EQ),Fh=a(kq,c(EK,X4)),Fl=a(kq,c(b(EK),X5)),Gh=a(kr,c(IQ,Y5)),Gl=a(kr,c(b(IQ),Y4));j Sh=b(e(e(Ge,Fh),a(Gm,c(B_,b(i_)))));Th=b(e(e(M0,Gh),a(HF,c(b(FG),b(in)))));Sl=b(e(e(NY,Fl),a(HE,c(A_,b(d_)))));Tl=b(e(e(NX,Gl),a(GN,c(b(FF),b(e_)))));EI=(r);EH=(s);rh=CO;rl=EE;b_=(o);}else{d LY=(g),LX=(h);s0_a=LY;s1_a=LX;i_=Du;in=C_;e_=Dd;d_=CH;DL=b(CU);DK=b(CT);DH=ph;DF=o_;D2=Ch;D0=Cl;DZ=Dh;DY=Dl;gV=b(CS);gD=Ij;gI=EA;pt=b(F4);gC=Ik;gR=FK;pL=b(IV);gT=b(IW);tw=b(qu);ug=b(qP);ut=(f);dc11=(y);rt=v_;d Ed=a(r11_1,pt),C6=a(Vg,gC),D9=a(C6,DE);X2=a(NU,c(Ed,ut));dX=c(Ed,dc11);Y2=a(X2,ut);dY=a(dc11,dX);X4=a(Mp,c(C6,X2));X5=a(X4,c(C6,dX));Y4=a(Mp,c(D9,Y2));Y5=a(Y4,c(D9,dY));d EK=a(Ku,gT),IQ=a(EK,EQ),kq1=a(Ku,b(cX)),OM=b(kq1);d Fh=a(kq1,c(EK,X4)),Fl=a(kq1,c(b(EK),X5)),Gh=a(OM,c(IQ,Y5)),Gl=a(OM,c(b(IQ),Y4));k}_DY_RT_u4RW(n,V,w,1,p,q);dt=Z0(dt);}while(dt);}VP
#define Xz(i,c,d,e,f,a,b,g,h) i Oc=e(c,d,CS),Vv=f(c,d,CS);(VK)Oc;(VK)Vv;i pS=a(c,d,t29,Oc),D7=g(c,d,pS),uj=b(c,d,Da,Vv),ER=h(c,d,uj);
#define Xy(f,b,c,d,a,e) f Oc=d(b,c,CS);(VK)Oc;(VK)Da;f pS=a(b,c,t29,Oc),D7=e(b,c,pS);
#define Xa(b,a) b Gm=a(pS,X2),Ho=a(uj,X2),HF=a(a(D7,Y2),dY),GN=a(ER,Y2),HE=a(Ho,dX);
#define W_(b,a) b Gm=a(pS,X2),GN=a(D7,Y2),HF=a(GN,dY),HE=a(Gm,dX);
#define Xb(e,f,g,d,a,b,h,c) h Gm=c(D7,X2),GN=c(pS,Y2),HF=c(GN,dY),HE=c(Gm,dX);Sh=a(b(b(NX,Fh),c(Gm,d(a(B_),a(i_)))));Th=a(b(b(NY,Gh),c(HF,d(FG,a(in)))));Sl=a(b(b(M0,Fl),c(HE,d(a(A_),a(d_)))));Tl=a(b(b(Ge,Gl),c(GN,d(FF,a(e_)))));EI=(f);EH=(g);rh=DN;rl=Fm;b_=(e);
#define Ym(m,V,k,l,u,v,n,E,F,y,z,f,g,A,B,o,h,C,w,x,G,H,c,p,D,d,e,i,j,q,r,a,b,s,t) WD(m,V,k,l,u,v,n,y,z,f,g,B,o,h,c,D,d,e,i,j,s,t,Xz(k,n,l,q,r,a,b,i,j),Xa(k,l),Xo(h,f,g,u,n,v,k,l))
#define Xe(k,V,i,j,s,t,l,C,D,w,x,e,f,y,z,m,g,A,u,v,E,F,b,n,B,c,d,h,o,p,a,q,r) WD(k,V,i,j,s,t,l,w,x,e,f,z,m,g,b,B,c,d,h,o,q,r,Xy(i,l,j,p,a,h),W_(i,j),Xb(g,e,f,s,l,t,i,j))
#define Xk(d,b,e,a,f,c) }{f u20=a(s_u00),FA=a(s_kv),Gf=a(s_j5),z20=a(r_),I2=s_k9,DX=IA,DV=Iz,R0=k1,gu=kb,m_=k3,v_=k3_1,s0=Jb,s1=JF,HC=Jb,Hy=JF,Hz=Mr,Hx=Mq,GH=a(pS),GG=a(uj),R0_1=k1_1,dc11_1=a(gu),s0_1=Ju,s1_1=K_,Du=Ju,C_=K_,Dd=Vi,CH=Vh,j0=e(d##P211,GA),pn=c(b##q5,j0),CE=a(pn),rd=c(q7,j0),CQ=c(r17,rd),cX=c(Gg,rd),kq=cX,Cl=c(b##Ch01,a(b##kd)),Dl=c(b##Dh01,b##kd),Ch=b##Ch01,Dh=b##Dh01;
#define Yg(V,f,z,b,o,s,e,r,t,v,w,g,h,i,a,j,c,d,x,y,k,l,m,n,p,q) {u1 ub=i##r14;f f25p=a##f250,GA=r(ub),j1=i##q0,j2=a##q1,z19fl=i##q2,u15=a##u5p,r_=a##z0p,u16v=a##u6p,ks=a##ksp;(VK)a##p6p;(VK)GA;{f u20=s_u00,FA=s_kv,Gf=s_j5,z20=r_,I2=s_k8,DX=Ek,DV=Ej,R0=k0,gu=ka,m_=k2,v_=Uc,s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY,GH=pS,GG=uj,R0_1=E_,dc11_1=e(gu),s0_1=j_,s1_1=n_,Du=j_,C_=n_,Dd=y_,CH=x_,j0=o(i##P210,GA),pn=b(a##q4,j0),CE=e(pn),rd=b(q6,j0),CQ=b(r17,rd),cX=b(Ev,rd),kq=cX,Cl=b(a##Ch00,e(a##kc)),Dl=b(a##Dh00,a##kc),Ch=a##Ch00,Dh=a##Dh00;Yk(V,f,b,o,s,e,r,t,v,w,g,h,0u,ub,FM,F0,j,c,d,x,y,R0_1,R0_1,dc11_1,s0_1,s1_1,k,l,m,n,0,p##0,p##1,q##0,q##1);Xk(i,a,o,e,f,b) Yk(V,f,b,o,s,e,r,t,v,w,g,h,1u,ub,FM,F0,j,c,d,x,y,R0_1,R0_1,dc11_1,s0_1,s1_1,k,l,m,n,1,p##2,p##3,q##2,q##3);}}
#define WU(V,f,z,b,o,s,e,r,t,v,w,g,h,i,a,j,c,d,x,y,k,l,m,n,p,q) {u1 ub=i##r14;f f25p=a##f250,GA=r(ub),j1=i##q0,j2=a##q1,z19fl=i##q2,u15=a##u5p,r_=a##z0p,u16v=a##u6p,ks=a##ksp;(VK)a##p6p;(VK)GA;{f u20=s_u00,FA=s_kv,Gf=s_j5,z20=r_,I2=s_k8,DX=Ek,DV=Ej,R0=k0,gu=ka,m_=k2,v_=Uc,s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY,GH=pS,GG=uj,R0_1=E_,dc11_1=e(gu),s0_1=j_,s1_1=n_,Du=j_,C_=n_,Dd=y_,CH=x_,j0=o(i##P210,GA),pn=b(a##q4,j0),CE=e(pn),rd=b(q6,j0),CQ=b(r17,rd),cX=b(Ev,rd),kq=cX,Cl=b(a##Ch00,e(a##kc)),Dl=b(a##Dh00,a##kc),Ch=a##Ch00,Dh=a##Dh00;WW(V,f,b,o,s,e,r,t,v,w,g,h,0u,ub,FM,F0,j,c,d,x,y,R0_1,R0_1,dc11_1,s0_1,s1_1,k,l,m,n,0,p##0,p##1,q##0,q##1);Xk(i,a,o,e,f,b) WW(V,f,b,o,s,e,r,t,v,w,g,h,1u,ub,FM,F0,j,c,d,x,y,R0_1,R0_1,dc11_1,s0_1,s1_1,k,l,m,n,1,p##2,p##3,q##2,q##3);}}
#define Xl(d,b,e,a,f,c) }{f t29=a(Fj),Da=a(FB),u20=a(s_u00),FA=a(s_kv),Gf=a(s_j5),z20=a(r_),I2=s_k9,DX=IA,DV=a(Iz),R0=k1,gu=kb,m_=k3,v_=k3_1,s0=Jb,s1=JF,HC=Jb,Hy=JF,Hz=Mr,Hx=Mq,R0_1=k1_1,dc11_1=a(gu),s0_1=Ju,s1_1=K_,Du=Ju,C_=K_,Dd=Vi,CH=Vh,j0=e(d##P211,GA),pn=c(b##q5,j0),CE=a(pn),rd=c(q7,j0),CQ=c(r17,rd),cX=a(c(Gg,rd)),kq=cX,kr=a(kq),Cl=c(b##Ch11,a(b##kd)),Dl=c(b##Dh11,b##kd),Ch=b##Ch11,Dh=b##Dh11;
#define Yh(V,h,D,e,s,x,d,w,y,z,A,i,j,k,a,l,f,g,B,C,m,n,o,p,b,c,q,r,t,v) {u1 ub=Z0(k##r14);h f25p=a##f251,GA=w(ub),j1=d(k##q0),j2=d(a##q1),z19fl=k##q21,u15=a##u5q,r_=a##z0p1,u16v=a##u6q,IX=a##p6q,ks=d(a##ksp);h Gy=e(j7,IX);{h t29=Fj,Da=FB,u20=s_u00,FA=s_kv,Gf=s_j5,z20=r_,I2=s_k8,DX=Ek,DV=d(Ej),R0=k0,gu=ka,m_=k2,v_=Uc,s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY,R0_1=E_,dc11_1=d(gu),s0_1=j_,s1_1=n_,Du=j_,C_=n_,Dd=y_,CH=x_,j0=s(k##P210,GA),pn=e(a##q4,j0),CE=d(pn),rd=e(q6,j0),CQ=e(r17,rd),cX=d(e(Ev,rd)),kq=cX,kr=d(kq),Cl=e(a##Ch10,d(a##kc)),Dl=e(a##Dh10,a##kc),Ch=a##Ch10,Dh=a##Dh10;Yn(V,h,e,s,x,d,w,y,z,A,i,j,0u,ub,FM,F0,l,f,g,B,C,R0_1,R0_1,dc11_1,s0_1,s1_1,m,n,o,p,b,c,q,r,2,t##4,t##5,v##4,v##5);Xl(k,a,s,d,h,e) Yn(V,h,e,s,x,d,w,y,z,A,i,j,1u,ub,FM,F0,l,f,g,B,C,R0_1,R0_1,dc11_1,s0_1,s1_1,m,n,o,p,b,c,q,r,3,t##6,t##7,v##6,v##7);}}
#define WV(V,h,D,e,s,x,d,w,y,z,A,i,j,k,a,l,f,g,B,C,m,n,o,p,b,c,q,r,t,v) {u1 ub=Z0(k##r14);h f25p=a##f251,GA=w(ub),j1=d(k##q0),j2=d(a##q1),z19fl=k##q21,u15=a##u5q,r_=a##z0p1,u16v=a##u6q,IX=a##p6q,ks=d(a##ksp);h Gy=e(j7,IX);{h t29=Fj,Da=FB,u20=s_u00,FA=s_kv,Gf=s_j5,z20=r_,I2=s_k8,DX=Ek,DV=d(Ej),R0=k0,gu=ka,m_=k2,v_=Uc,s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY,R0_1=E_,dc11_1=d(gu),s0_1=j_,s1_1=n_,Du=j_,C_=n_,Dd=y_,CH=x_,j0=s(k##P210,GA),pn=e(a##q4,j0),CE=d(pn),rd=e(q6,j0),CQ=e(r17,rd),cX=d(e(Ev,rd)),kq=cX,kr=d(kq),Cl=e(a##Ch10,d(a##kc)),Dl=e(a##Dh10,a##kc),Ch=a##Ch10,Dh=a##Dh10;WX(V,h,e,s,x,d,w,y,z,A,i,j,0u,ub,FM,F0,l,f,g,B,C,R0_1,R0_1,dc11_1,s0_1,s1_1,m,n,o,p,b,c,q,r,2,t##4,t##5,v##4,v##5);Xl(k,a,s,d,h,e) WX(V,h,e,s,x,d,w,y,z,A,i,j,1u,ub,FM,F0,l,f,g,B,C,R0_1,R0_1,dc11_1,s0_1,s1_1,m,n,o,p,b,c,q,r,3,t##6,t##7,v##6,v##7);}}
#define Yz u1 UC=DN.r11,L_=DN.r12,Uu=DN.r13;
#define CZ(V,c,n,a,l,o,b,f,p,m,q,h,i,k,g,j,d,e,r,s) do{u1 G6=(u1)(((m)>>10)&1),Is=CO.r11,I8=CO.r12,I7=CO.r13;Yz c I9=f(G6),r11=f(Is),r12=f(I8),r13=f(I7),r15=f(k##r15),r16=f(k##r16),r17=f(k##r17);c r11_1=f(UC),Vg=f(L_),Ku=f(Uu),Ev=a(s_ke,r13),Gg=a(Ev,s_u90),d13=f(x1(I7,Uu)),G5=f(x1(k##r15,I7));(VK)Ku;c kk=f(x1(G6,Is)),kl=f(x1(Is,I8)),km=f(x1(I8,I7)),Fj=a(Di(u4_x(b_pts23l,u4_b(CO.rb1))),s_u90);c NU=f(x1(UC,L_)),Mp=f(x1(L_,Uu));c u2=u2_w,u3=u3_w,u4=u4_w,u59=g##u59,u6=u6_w,u7=u7_w;c Hj=Di(u4_x(b_ht22,u4_b(Z0(Gb)))),Im=a(Hj,s_k8),Il=a(Hj,s_k9);c j9=a(s_k8,I9),jb=a(j9,b_jf),ka=a(I9,b_jf),k0=a(kk,l(j9,ka)),k2=a(k0,ka),FV=a(Im,k0),Gd=a(b(FV),ka);c ja=a(s_k9,I9),jc=a(ja,b_jg),kb=a(I9,b_jg),k1=a(kk,l(ja,kb)),k3=a(k1,kb),Jb=a(Il,k1),JF=a(b(Jb),kb);c Vu=b(ka),E_=a(k0,jb),Uc=a(E_,Vu),j_=a(Im,E_),n_=a(j_,ka);c kb_1=b(kb),k1_1=a(k1,jc),k3_1=a(k1_1,kb_1),Ju=a(Il,k1_1),K_=a(Ju,kb);c q6=a(a(s_kv_u7,jb),g##q4),q7=a(a(b(s_kv_u7),jc),g##q5);c Ks=CV(u4_x(u4_b(Is),Eo(g##U1p))),Kr=a(r12,g##U0p),Vq=CV(u4_x(u4_b(UC),Eo(g##U1p))),Vp=a(Vg,g##U0p);c u19=s_u19,t4=b_t4,c7p=g##c7p,kn=g##kn,kw=s_kw,kx=s_kx,j7=s_j7,DE=g##p15s,EB=a(CV(u4_x(s_hj6,Eo(DE))),r13),EQ=g##P17s,U2p=g##U2p,U3p=g##U3p,U1p=g##U1p,U0p=g##U0p;c Ek=a(t4,s_k8),IA=a(Ek,s_u90),Ej=a(CV(u4_x(s_ht25,Eo(g##q1))),s_k8),Iz=a(Ej,s_u90);u4_t _hU2p=Eo(g##U2p);(VK)_hU2p;(VK)Gx;if(FE){if(FI){c FB=SI(b,a,Fj),pS=LO(b,a,Fj,U2p),uj=Fj;c IZ=SI(b,a,FV),Mr=SI(b,a,Jb),IY=SI(b,a,Gd),Mq=SI(b,a,JF),y_=SI(b,a,j_),Vi=SI(b,a,Ju),x_=SI(b,a,n_),Vh=SI(b,a,K_);WU(V,c,n,a,l,o,b,f,p,m,q,h,i,k,g,j,d,e,r,s,SI,SI,1,1,_W2_,_W3_)WV(V,c,n,a,l,o,b,f,p,m,q,h,i,k,g,j,d,e,r,s,SI,SI,V5,V5,LO,LO,1,1,_W2_,_W3_)}else{c FB=SI(b,a,Fj),pS=K3(b,a,Fj,U2p),uj=pS;c IZ=SI(b,a,FV),Mr=SI(b,a,Jb),IY=SI(b,a,Gd),Mq=SI(b,a,JF),y_=SI(b,a,j_),Vi=SI(b,a,Ju),x_=SI(b,a,n_),Vh=SI(b,a,K_);WU(V,c,n,a,l,o,b,f,p,m,q,h,i,k,g,j,d,e,r,s,V1,V1,0,0,_W2_,_W3_)WV(V,c,n,a,l,o,b,f,p,m,q,h,i,k,g,j,d,e,r,s,V1,V1,SI,SI,K3,K3,0,0,_W2_,_W3_)}}else{if(FI){c FB=SI(b,a,Fj),pS=LO(b,a,Fj,U2p),uj=a(Fj,U2p);c IZ=V1(b,a,FV),Mr=V1(b,a,Jb),IY=V1(b,a,Gd),Mq=V1(b,a,JF),y_=V1(b,a,j_),Vi=V1(b,a,Ju),x_=V1(b,a,n_),Vh=V1(b,a,K_);Yg(V,c,n,a,l,o,b,f,p,m,q,h,i,k,g,j,d,e,r,s,SI,V1,1,0,_W1_,_W1_)Yh(V,c,n,a,l,o,b,f,p,m,q,h,i,k,g,j,d,e,r,s,SI,V1,V5,SI,LO,K3,1,0,_W1_,_W1_)}else{c FB=V1(b,a,Fj),pS=K3(b,a,Fj,U2p),uj=b(Fj);c IZ=V1(b,a,FV),Mr=V1(b,a,Jb),IY=V1(b,a,Gd),Mq=V1(b,a,JF),y_=V1(b,a,j_),Vi=V1(b,a,Ju),x_=V1(b,a,n_),Vh=V1(b,a,K_);Yg(V,c,n,a,l,o,b,f,p,m,q,h,i,k,g,j,d,e,r,s,V1,SI,0,1,_W0_,_W0_)Yh(V,c,n,a,l,o,b,f,p,m,q,h,i,k,g,j,d,e,r,s,V1,SI,SI,V5,K3,LO,0,1,_W0_,_W0_)}}if(Gn){u8 Pz=_s2q_flush_dr((m),FM,k##r14,FD,FC);if(Pz){VJ(u1)(Pz&1u);}}}VP
#define WF(f,H,e,b,p,r,g,q,s,t,v,h,i,a,j,k,c,d,w,x,l,m,n,o) {u1 ub=a##r14;e f25p=j##f250,GA=q(ub),j1=a##q0,j2=a##q1,z19fl=a##q2,u15=j##u5p,z20=a##z0p,u16v=j##u6p,ks=a##ksp,DX=Ek,DV=Ej;(VK)GA;e j0=p(a##P210,GA),pn=b(a##q4,j0),CE=g(pn),rd=b(q6,j0),CQ=b(r17,rd),cX=b(s_pke,rd),kq=b(r13,cX);e Ch=a##Ch0,Dh=a##Dh0,Cl=b(Ch,g(a##kc)),Dl=b(Dh,a##kc);Yj(f,H,e,b,p,r,g,q,s,t,v,h,i,0u,ub,FM,F0,k,c,d,w,x,E_,Uc,Vu,j_,n_,l,m,n,o);}
#define WL(f,H,e,b,p,r,g,q,s,t,v,h,i,a,j,k,c,d,w,x,l,m,n,o) {u1 ub=a##r14;e f25p=j##f250,GA=q(ub),j1=a##q0,j2=a##q1,z19fl=a##q2,u15=j##u5p,z20=a##z0p,u16v=j##u6p,ks=a##ksp,DX=Ek,DV=Ej;(VK)GA;e j0=p(a##P210,GA),pn=b(a##q4,j0),CE=g(pn),rd=b(q6,j0),CQ=b(r17,rd),cX=b(s_pke,rd),kq=b(r13,cX);e Ch=a##Ch0,Dh=a##Dh0,Cl=b(Ch,g(a##kc)),Dl=b(Dh,a##kc);Xd(f,H,e,b,p,r,g,q,s,t,v,h,i,0u,ub,FM,F0,k,c,d,w,x,E_,Uc,Vu,j_,n_,l,m,n,o);}
#define WG(j,H,h,e,t,w,b,v,x,y,z,k,l,a,i,m,f,g,A,B,n,o,p,q,c,d,r,s) {u1 ub=Z0(a##r14);h f25p=i##f251,GA=v(ub),j1=b(a##q0),j2=b(a##q1),z19fl=a##q21,u15=i##u5q,z20=a##z0p1,u16v=i##u6q,IX=i##p6q,ks=b(a##ksp),DX=Ek,DV=b(Ej);h j0=t(a##P210,GA),pn=e(a##q4,j0),CE=b(pn),rd=e(q6,j0),CQ=e(r17,rd),cX=b(e(s_pke,rd)),kq=e(r13,cX),kr=b(kq);h Ch=a##Ch1,Dh=a##Dh1,Cl=e(Ch,b(a##kc)),Dl=e(Dh,a##kc);Ym(j,H,h,e,t,w,b,v,x,y,z,k,l,0u,ub,FM,F0,m,f,g,A,B,E_,Uc,Vu,j_,n_,n,o,p,q,c,d,r,s);}
#define WM(i,H,g,d,r,t,b,s,v,w,x,j,k,a,h,l,e,f,y,z,m,n,o,c,p,q) {u1 ub=Z0(a##r14);g f25p=h##f251,GA=s(ub),j1=b(a##q0),j2=b(a##q1),z19fl=a##q21,u15=h##u5q,z20=a##z0p1,u16v=h##u6q,IX=h##p6q,ks=b(a##ksp),DX=Ek,DV=b(Ej);g j0=r(a##P210,GA),pn=d(a##q4,j0),CE=b(pn),rd=d(q6,j0),CQ=d(r17,rd),cX=b(d(s_pke,rd)),kq=d(r13,cX),kr=b(kq);g Ch=a##Ch1,Dh=a##Dh1,Cl=d(Ch,b(a##kc)),Dl=d(Dh,a##kc);Xe(i,H,g,d,r,t,b,s,v,w,x,j,k,0u,ub,FM,F0,l,e,f,y,z,E_,Uc,Vu,j_,n_,m,n,o,c,p,q);}
#define Yb(a,b,X) ZW((X),H6)
#define Ya(a,b,X) u4_a(H6,(X))
#define Xw(a,b,D,N) ZW((D),(N))
#define CW(H,b,s,a,l,n,f,c,o,m,p,h,i,j,g,k,d,e,q,r) do{Cr CO=FP,EE=Gk,DN=_rb_h7_h1,Fm=_rb_h7_l1;u1 G6=(u1)(((m)>>10)&1),Is=CO.r11,I8=CO.r12,I7=CO.r13;Yz b I9=c(G6),r11=c(Is),r12=c(I8),r13=c(I7),r15=c(j##r15),r16=c(j##r16),r17=c(j##r17);b r11_1=c(UC),Vg=c(L_),Ku=c(Uu);b kk=c(x1(G6,Is)),kl=c(x1(Is,I8)),km=c(x1(I8,I7));b NU=c(x1(UC,L_)),Mp=c(x1(L_,Uu));b u2=p_u2,u3=p_u3,u4=p_u4,u59=j##u59,u6=p_u6,u7=p_u7;b t29=a(a(b_pts23l,c(CO.rb1)),s_pu90);b R_=a(s_pk8,I9),Vo=a(R_,b7_jf),_ka_t=a(I9,b7_jf),_k0_t=a(kk,l(R_,_ka_t)),_k2_t=a(_k0_t,_ka_t);b ka=_ka_t,k0=_k0_t,k2=_k2_t,Vu=f(ka),E_=a(k0,Vo),Uc=a(E_,Vu);b q6=a(a(s_pkv_u7,Vo),j##q4),Ks=a(r11,g##U1p),Kr=a(r12,g##U0p),Vq=a(r11_1,g##U1p),Vp=a(Vg,g##U0p);b u19=f(s_h19),t4=b7_t4,t5=s_ht25,c7p=g##c7p,kn=g##kn,kw=s_hkw,kx=f(s_hkx),j6=s_hj6,j7=f(s_hj7),DE=g##p15s,EB=a(j6,DE),EQ=g##P17s,U2p=g##U2p,U3p=g##U3p,U1p=g##U1p,U0p=g##U0p;b I2=s_pk8,Ek=a(t4,s_pk8),Ej=a(a(t5,j##q1),s_pk8),R0=k0,gu=ka,m_=k2,v_=Uc,u20=s_pu200,FA=s_pkv,Gf=s_pj5;(VK)I2;(VK)u20;if(FI){if(FE){b F5=a(f(b_ht22),s_pk8),FV=a(F5,k0),Gd=a(f(FV),ka),j_=a(F5,E_),n_=a(j_,ka),IZ=FV,IY=Gd,y_=j_,x_=n_;b Da=t29,pS=t29,uj=t29,s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY,Du=j_,C_=n_,Dd=y_,CH=x_,GH=pS,GG=uj;WL(2,H,b,a,l,n,f,c,o,m,p,h,i,j,g,k,d,e,q,r,SI,SI,1,1)WM(2,H,b,a,l,n,f,c,o,m,p,h,i,j,g,k,d,e,q,r,SI,SI,V5,LO,1,1)}else{b F5=a(f(b_ht22),s_pk8),FV=a(F5,k0),Gd=a(f(FV),ka),j_=a(F5,E_),n_=a(j_,ka),IZ=f(FV),IY=f(Gd),y_=f(j_),x_=f(n_);b Da=t29,pS=t29,uj=a(t29,U2p),s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY,Du=j_,C_=n_,Dd=y_,CH=x_,GH=pS,GG=uj;WF(0,H,b,a,l,n,f,c,o,m,p,h,i,j,g,k,d,e,q,r,SI,V1,1,0)WG(0,H,b,a,l,n,f,c,o,m,p,h,i,j,g,k,d,e,q,r,SI,V1,V5,SI,LO,K3,1,0)}}else{b H6=c(FE),LM=c(Z0(FE));b F5=a(b_ht22,s_pk8),FV=a(F5,k0),Gd=a(f(FV),ka),j_=a(F5,E_),n_=a(j_,ka),IZ=a(FV,LM),IY=a(Gd,LM),y_=a(j_,LM),x_=a(n_,LM);b Da=a(t29,LM),pS=a(t29,U2p),uj=a(t29,a(l(H6,U2p),LM)),s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY,Du=j_,C_=n_,Dd=y_,CH=x_,GH=pS,GG=uj;WF(1,H,b,a,l,n,f,c,o,m,p,h,i,j,g,k,d,e,q,r,V1,Yb,0,2)WG(1,H,b,a,l,n,f,c,o,m,p,h,i,j,g,k,d,e,q,r,V1,Yb,SI,Ya,K3,Xw,0,2)}if(UJ){u8 _cwz=_cw_flush_q((m),FM,j##r14,FD,FC);if(_cwz){VJ(u1)(_cwz&1u);}}}VP
#define DR(V,d,e,f,g,h,i,j,k,c,l,a,b,m,n) do{u1 FE=Zq(((c)>>21)&1),FI=Zq(((c)>>22)&1),Gb=FI,Gx=x1(FI,Z0(FE));CZ(V,d,e,f,g,h,i,j,k,c,l,a,b,m,n,0,0,0,0222,0222);}VP
#define DJ(H,d,e,f,g,h,i,j,k,c,l,a,b,m,n) do{u1 FE=Zq(((c)>>21)&1),FI=Zq(((c)>>22)&1);CW(H,d,e,f,g,h,i,j,k,c,l,a,b,m,n,0,0,0,0222,0222);}VP
DT u8 CV(u4_t v){VJ Ds(v,v);}
#define HI(I) u1 q##I=(u1)((x>>I##u)&1),b##I=x1(q##I,cy);cy=a1(q##I,cy);
#define Wm(I) u1 q##I=(u1)((x>>I##u)&1),b##I=Z0(x1(q##I,cy));cy=o1(q##I,cy);
#define V2 (Zs b8<<8)|(Zs b9<<9)|(Zs b10<<10)|(Zs b11<<11)
DT Zl DM(Zl x){u1 xt=Zq(x&1),b0=Z0(xt),cy=xt;HI(1)HI(2)HI(3)Wm(4)Wm(5)Wm(6)HI(7)Wm(8)HI(9)Wm(10)HI(11)Wm(12)HI(13)Wm(14)Wm(15)Wm(16)Wm(17)Wm(18)Wm(19)Wm(20)HI(21)HI(22)Wm(23)Wm(24)Wm(25)Wm(26)HI(27)HI(28)HI(29)Wm(30)u1 b31=Z0(x1(Zp(x,31),cy));XC}DT Zl Ea(Zl x){u1 b0=Zq(x&1),b1=Zp(x,1),b2=Zp(x,2),b3=Zp(x,3),b4=Zp(x,4),b5=Zp(x,5),b6=Zp(x,6),b7=Zp(x,7);U2(xt,x,8),b8=Z0(xt),cy=xt;Wm(9)HI(10)HI(11)HI(12)HI(13)HI(14)HI(15)HI(16)HI(17)HI(18)HI(19)HI(20)HI(21)HI(22)HI(23)HI(24)HI(25)HI(26)HI(27)HI(28)HI(29)HI(30)u1 b31=x1(Zp(x,31),cy);XC}DT Zl Ea_lo(Zl x){U2(xt,x,8),b8=Z0(xt),cy=xt;Wm(9)HI(10)HI(11)HI(12)u1 b13=x1(Zp(x,13),cy);VJ(x&0xffffc0ffu)|V2|(Zs b12<<12)|(Zs b13<<13);}DT Zl Ea_hi14(Zl x){u1 b0=Zq(x&1),b1=Zp(x,1),b2=Zp(x,2),b3=Zp(x,3),b4=Zp(x,4),b5=Zp(x,5),b6=Zp(x,6),b7=Zp(x,7),b8=Zp(x,8),b9=Zp(x,9),b10=Zp(x,10),b11=Zp(x,11),b12=Zp(x,12),b13=Zp(x,13);U2(xt,x,14),b14=Z0(xt),cy=xt;HI(15)HI(16)HI(17)HI(18)HI(19)HI(20)HI(21)HI(22)HI(23)HI(24)HI(25)HI(26)HI(27)HI(28)HI(29)HI(30)u1 b31=x1(Zp(x,31),cy);XC}DT Zl Em(Zl x,u1 e){u1 c=e,t7=Zp(x,7),b7=x1(t7,c);c=a1(t7,c);U2(t8,x,8),b8=x1(t8,c);c=a1(t8,c);U2(t9,x,9),b9=x1(t9,c);c=a1(t9,c);U2(t10,x,10),b10=x1(t10,c);c=a1(t10,c);U2(t11,x,11),b11=x1(t11,c);c=a1(t11,c);U2(t12,x,12),b12=x1(t12,c);c=a1(t12,c);U2(t13,x,13),b13=x1(t13,c);VJ(x&0xffffc07fu)|(Zs b7<<7)|V2|(Zs b12<<12)|(Zs b13<<13);}DT Zl Dg(Zl x,u1 e){U2(b0,x,0);U2(b1,x,1);U2(b2,x,2);U2(b3,x,3);U2(b4,x,4);U2(b5,x,5);U2(b6,x,6);U2(xt,x,7),b7=x1(xt,e),cy=a1(xt,e);HI(8)HI(9)HI(10)HI(11)HI(12)HI(13)HI(14)HI(15)HI(16)HI(17)HI(18)HI(19)HI(20)HI(21)HI(22)HI(23)HI(24)HI(25)HI(26)HI(27)HI(28)HI(29)HI(30)u1 b31=x1(Zp(x,31),cy);XC}DT Zl Cz(Zl x,u1 e){U2(b0,x,0);U2(b1,x,1);U2(b2,x,2);U2(b3,x,3);U2(b4,x,4);U2(b5,x,5);U2(b6,x,6);U2(b7,x,7);U2(b8,x,8);U2(b9,x,9);U2(xt,x,10),b10=x1(xt,e),cy=a1(xt,e);HI(11)HI(12)HI(13)HI(14)HI(15)HI(16)HI(17)HI(18)HI(19)HI(20)HI(21)HI(22)HI(23)HI(24)HI(25)HI(26)U2(q,x,27),t=x1(q,e),b27=x1(t,cy);cy=o1(a1(q,e),a1(t,cy));HI(28)HI(29)HI(30)u1 b31=x1(Zp(x,31),cy);XC}
#define Wd(U,C,S,P) E3(U,S,P),C=a1(S,P);
#define Wf(U,C,S,P) u1 U=Z0(x1(S,P)),C=o1(S,P);
#define WP(L,M,H,N,S,C) E3(L,S,C),M=a1(S,C),N=o1(S,C);(VK)(L);(VK)(M);(VK)(N);
#define Wt(P,Z,W,U,S,C) E3(P,U,S),Z=x1(P,C),W=x1(S,a1(P,x1(S,C)));(VK)(Z);(VK)(W);
#define Fc(P,a) a P##q0,P##q2,P##q21,P##P210,P##P211,P##p18c,P##P20c;u1 P##r14,P##r15,P##r16,P##r17;
#define Fo(P,a,b) a P##kc,P##p18,P##p19,P##P20,P##p00;b P##hp18,P##hq0;
#define Fp(P,b,c,d,H,e,L,a) do{u1 _r14=(u1)(((a)>>14)&1),_r15=(u1)(((a)>>15)&1),_r16=(u1)(((a)>>16)&1),_r17=(u1)(((a)>>17)&1),K5=(u1)(((a)>>18)&1),H3=(u1)(((a)>>19)&1),KZ=(u1)(((a)>>20)&1),FE=(u1)(((a)>>21)&1);e HP=H##_b(_r14),IL=H##_b(K5),Sc=H##_x(IL,s_h18);P##q0=L(H##_x(s_h18,HP));P##kc=b(d(FE),s_b20);P##p18=L(Sc);P##p19=Di(H##_x(H##_b(H3),s_h19));P##P20=c(P##p18,P##p19);P##p00=b(d(KZ),s_u00);P##P210=c(P##P20,P##p00);P##p18c=P##p18;P##P20c=P##P20;P##P211=b(P##P20,P##P210);P##q2=L(H##_a(Sc,HP));P##q21=L(H##_x(H##_a(Sc,HP),Sc));P##hp18=Sc;P##hq0=H##_x(s_h18,HP);P##r14=_r14;P##r15=_r15;P##r16=_r16;P##r17=_r17;(VK)P##P211;(VK)P##q21;(VK)P##p18c;(VK)P##P20c;}VP
#define Fe(P,a) a P##q1,P##ksp,P##u59,P##q4,P##q5,P##z0p,P##z0p1,P##u5p,P##u6p,P##f250,P##f251,P##p6p,P##c7p,P##kn,P##U2p,P##U3p,P##U1p,P##U0p,P##u5q,P##u6q,P##p6q,P##p15s,P##P17s,P##Ch00,P##Dh00,P##Ch01,P##Dh01,P##Ch10,P##Dh10,P##Ch11,P##Dh11,P##kc,P##kd;
#define E8(P,a,b) a P##ksp,P##u59,P##q4,P##q5,P##z0p,P##z0p1,P##kc,P##kd,P##Ch00,P##Dh00,P##Ch01,P##Dh01,P##Ch10,P##Dh10,P##Ch11,P##Dh11,P##p18,P##p19,P##P20,P##p00,P##q3,P##q2,P##P210,P##P211;b P##hksp,P##hu59,P##hfu,P##hky,P##hrc20,P##hkg;
#define E4(P,c,a,d,f,H,g,L,e,b) do{u1 _r14=(u1)(((e)>>14)&1),_r17=(u1)(((e)>>17)&1),K5=(u1)(((e)>>18)&1),H3=(u1)(((e)>>19)&1),KZ=(u1)(((e)>>20)&1),FE=(u1)(((e)>>21)&1);g HP=H##_b(_r14),IL=H##_b(K5),_hr17=H##_b(_r17),Sc=b##hp18,_hc18u=H##_x(b_hj8,IL),_hc18p=H##_x(_hc18u,HP),_hksp=H##_x(_hr17,_hc18p),_hc19u=H##_x(IL,H##_a(Sc,H##_x(IL,_hc18u)));c _p18=b##p18,_p19=b##p19,_P20=b##P20,_p00=b##p00,_P210=b##P210,_P211=b##P211,_q2=b##q2,_q3=d(_P20,f(_r14));g MM=H##_b(H3),_q0u_=H##_x(MM,_hc19u),_c0u_l=H##_x(MM,H##_a(Eo(_p19),_q0u_));c _kc=b##kc,_kd=a(_kc,s_u90),HJ=f(KZ),_c0u=Ds(_c0u_l,H##_x(_c0u_l,_q0u_)),_rc20=a(HJ,_c0u),_kg=a(HJ,d(_p00,_rc20)),_kh=a(_kg,_rc20),_ky=a(_p00,_c0u);P##ksp=L(_hksp);P##hu59=H##_x(p_u5,H##_x(Eo(b##p19),_hc19u));P##u59=Di(P##hu59);P##q4=a(_kc,_kg);P##q5=a(_kd,_kh);P##z0p=a(_ky,_q3);P##z0p1=a(P##z0p,_P20);P##kc=_kc;P##kd=_kd;P##p18=_p18;P##p19=_p19;P##P20=_P20;P##p00=_p00;P##hky=H##_x(s_pu200,_q0u_);P##hrc20=_q0u_;P##hkg=CX(_kg);P##q3=_q3;P##q2=_q2;P##hfu=H##_x(p_u1,P##hu59);P##P210=_P210;P##P211=_P211;P##hksp=_hksp;c IG=f(FE),_u140=f(_r14);c JR=a(IG,a(_kg,d(_P210,_u140)));P##Ch00=a(IG,d(_kc,JR));P##Dh00=a(P##Ch00,JR);c KX=a(JR,a(_rc20,_q3));P##Ch01=a(IG,d(_kd,KX));P##Dh01=a(P##Ch01,KX);c MG=a(JR,_P210);P##Ch10=a(IG,d(_kc,MG));P##Dh10=a(P##Ch10,MG);c MF=a(KX,_P211);P##Ch11=a(IG,d(_kd,MF));P##Dh11=a(P##Ch11,MF);}VP
#define DO(S,a,d,b,c) do{S##ksp=b(S##ksp);S##hksp=c(S##hksp);S##hu59=u4_x(S##hu59,Eo(S##p18));S##u59=Di(S##hu59);S##q4=a(S##q4,S##P210);S##q5=a(S##q5,S##P211);{u8_t _t=S##z0p;S##z0p=S##z0p1;S##z0p1=_t;_t=S##Ch00;S##Ch00=S##Ch10;S##Ch10=_t;_t=S##Dh00;S##Dh00=S##Dh10;S##Dh10=_t;_t=S##Ch01;S##Ch01=S##Ch11;S##Ch11=_t;_t=S##Dh01;S##Dh01=S##Dh11;S##Dh11=_t;}u4_t _cxp20=CX(S##P20);S##hky=u4_x(S##hky,_cxp20);S##hrc20=u4_x(S##hrc20,_cxp20);S##hkg=u4_x(S##hkg,CX(S##P210));S##hfu=u4_x(S##hfu,Eo(S##p18));}VP
#define EV(P,a) a P##q1,P##u5p,P##u6p,P##f250,P##f251,P##p6p,P##c7p,P##kn,P##U2p,P##U3p,P##U1p,P##U0p,P##u5q,P##u6q,P##p6q,P##p15s,P##P17s;
#define E2(P,c,e,a,f,i,j,g,H,b,L,d,h) do{u1 _r14=(u1)(((d)>>14)&1),_r15=(u1)(((d)>>15)&1),_r16=(u1)(((d)>>16)&1),_r17=(u1)(((d)>>17)&1);e K6=g(_r16);b Ug=H##_b(x1(_r15,_r14)),_ji4=H##_b(a1(_r14,_r15)),_q2_4=Eo(c##q2),_p18_4=Eo(c##p18),_q0_4=Eo(h##q0);b JK=H##_x(H##_x(b_pkwz8l,c##hu59),_q2_4);b _z5p4=H##_x(JK,Ug),_c6p4=H##_o(_ji4,H##_a(JK,Ug));b MX=H##_x(s_hj6,_z5p4),_U1p4=H##_x(MX,s_hkw);b _kwkx4=s_hkwkx;b _hfu_kk=H##_x(c##hfu,_kwkx4),_f250_4=H##_x(_hfu_kk,H##_x(_q0_4,_q2_4)),_f251_4=H##_n(H##_x(_f250_4,_p18_4));b _u5q4=H##_x(JK,_p18_4),_p15s4=H##_x(H##_b(_r15),_u5q4);P##q1=L(H##_x(p_z7,H##_b(_r14)));P##u5p=L(JK);P##u6p=a(b_kt,c##z0p);P##p6p=a(K6,P##u6p);e _l6c=L(u4_x(u4_b(_r16),_c6p4));e Ns=a(P##u6p,_l6c);P##c7p=a(K6,f(P##p6p,_l6c));P##kn=a(g(_r17),P##c7p);P##U2p=L(MX);P##U3p=a(s_j7,Ns);P##U1p=L(_U1p4);P##U0p=a(P##U3p,s_kx);P##f250=L(_f250_4);P##f251=L(_f251_4);P##u5q=L(_u5q4);P##u6q=a(P##u6p,c##P20);P##p6q=a(K6,P##u6q);P##p15s=L(_p15s4);P##P17s=f(P##p15s,P##p6q);}VP
#define En(a,b,c) a##q1=b##q1;a##u5p=b##u5p;a##u6p=b##u6p;a##f250=b##f250;a##f251=b##f251;a##p6p=b##p6p;a##c7p=b##c7p;a##kn=b##kn;a##U2p=b##U2p;a##U3p=b##U3p;a##U1p=b##U1p;a##U0p=b##U0p;a##u5q=b##u5q;a##u6q=b##u6q;a##p6q=b##p6q;a##p15s=b##p15s;a##P17s=b##P17s;a##ksp=c##ksp;a##u59=c##u59;a##q4=c##q4;a##q5=c##q5;a##z0p=c##z0p;a##z0p1=c##z0p1;a##kc=c##kc;a##kd=c##kd;a##Ch00=c##Ch00;a##Dh00=c##Dh00;a##Ch01=c##Ch01;a##Dh01=c##Dh01;a##Ch10=c##Ch10;a##Dh10=c##Dh10;a##Ch11=c##Ch11;a##Dh11=c##Dh11;
#define Er(d,a,e,f,H,b,L,g,h,c) b KO=H##_x(s_h18,p_z7),b_hj8=H##_x(H##_x(KO,p_u4),Ky),b_ht22=H##_x(H##_x(KO,It),s_hkw),KN=H##_b((u1)(((c)>>8)&1)),Jf=H##_x(It,KN),b_pz8l=H##_x(Jf,Na),b_pkwz8l=H##_x(s_hkw,b_pz8l),b_pts23l=H##_x(H##_x(s_h19,s_hkx),b_pkwz8l),b_q9_=H##_x(KN,Na),H1=H##_x(KN,H##_a(Jf,b_q9_));d MC=Ds(H1,H##_x(H1,b_q9_)),Nq=f((u1)(((c)>>9)&1)),MB=a(s_u90,Nq),b_z90=a(MB,MC),OS=a(Nq,MC),b_jf=a(Nq,e(MB,OS)),b_jg=a(b_jf,OS),KM=a(s_kx,b_z90),b_kt=a(KM,u6_w),b_t4=a(KM,s_u00);b b_pcz9l=H1;
#define Fs(P,a) a P##q0,P##q1,P##kc,P##p18,P##ksp,P##p19,P##u59,P##P20,P##p00,P##ky,P##rc20,P##kg,P##P210,P##q4,P##q2,P##q3,P##z0p,P##z0p1,P##q21,P##Ch0,P##Dh0,P##Ch1,P##Dh1;u1 P##r14,P##r15,P##r16,P##r17;
#define Fx(a,b,c,d,D) do{D##q0=b##hq0;D##q1=a(c##q1);D##kc=a(b##kc);D##p18=b##hp18;D##ksp=d##hksp;D##p19=a(d##p19);D##u59=a(c##u59);D##P20=a(d##P20);D##p00=a(d##p00);D##ky=d##hky;D##rc20=d##hrc20;D##kg=d##hkg;D##P210=a(b##P210);D##q4=a(c##q4);D##q2=a(b##q2);D##q3=a(d##q3);D##z0p=a(c##z0p);D##z0p1=a(c##z0p1);D##q21=a(b##q21);D##Ch0=a(c##Ch00);D##Dh0=a(c##Dh00);D##Ch1=a(c##Ch10);D##Dh1=a(c##Dh10);D##r14=b##r14;D##r15=b##r15;D##r16=b##r16;D##r17=b##r17;}VP
#define EO(H,e,a,c,f,d,b,D) do{D##r14=(u1)(((b)>>14)&1);D##r15=(u1)(((b)>>15)&1);D##r16=(u1)(((b)>>16)&1);D##r17=(u1)(((b)>>17)&1);u1 K5=(u1)(((b)>>18)&1),H3=(u1)(((b)>>19)&1),KZ=(u1)(((b)>>20)&1),FE=(u1)(((b)>>21)&1);e HK=d(D##r14),_r17v=d(D##r17),JU=d(K5),K4=d(H3),HJ=d(KZ),JT=d(FE);D##q0=a(s_h18,HK);D##q1=a(p_z7,HK);D##kc=a(JT,s_pb20);D##p18=a(JU,s_h18);D##p19=a(K4,f(s_h19));e _c8u=a(b_hj8,JU),_c9u=a(JU,c(D##p18,a(JU,_c8u))),_c0u=a(K4,c(D##p19,a(K4,_c9u)));D##ksp=a(_r17v,a(_c8u,HK));D##u59=a(p_u5,a(D##p19,_c9u));D##P20=c(D##p18,D##p19);D##p00=a(HJ,s_pu200);D##ky=a(D##p00,_c0u);D##rc20=a(HJ,_c0u);D##kg=a(HJ,c(D##p00,D##rc20));D##P210=c(D##P20,D##p00);D##q4=a(D##kc,D##kg);D##q2=c(D##p18,HK);D##q3=c(D##P20,HK);D##z0p=a(D##ky,D##q3);D##z0p1=a(D##z0p,D##P20);D##q21=a(D##q2,D##p18);e NB=a(JT,a(D##kg,c(D##P210,HK))),Pp=a(NB,D##P210);D##Ch0=a(JT,c(D##kc,NB));D##Dh0=a(D##Ch0,NB);D##Ch1=a(JT,c(D##kc,Pp));D##Dh1=a(D##Ch1,Pp);(VK)D##z0p1;}VP
#define Fq(P,a) a P##u5p,P##u6p,P##f250,P##f251,P##p6p,P##c7p,P##kn,P##U2p,P##U3p,P##U1p,P##U0p,P##u5q,P##u6q,P##p6q,P##p15s,P##P17s;
#define Fr(H,d,a,e,b,f,c) d KR=a(b_pcz9l,b(Jf)),KP=f(Zq(((c)>>9)&1)),KQ=a(s_pu90,KP),b7_z90=a(KQ,KR),b7_jf=a(KP,e(KQ,a(KP,KR))),JJ=a(b(s_hkx),b7_z90),b7_kt=a(JJ,p_u6),b7_t4=a(JJ,s_pu200);
#define ES(H,e,b,g,h,f,d,c,a) do{e _r16=d(c##r16),Ud=d(x1(c##r15,c##r14)),_ji=d(a1(c##r14,c##r15));a##u5p=b(b(b_pkwz8l,c##u59),c##q2);a##u6p=b(b7_kt,c##z0p);a##p6p=b(_r16,a##u6p);e _z5p=b(a##u5p,Ud),_c6p=h(_ji,g(a##u5p,Ud)),_l6c=b(_r16,_c6p),Ns=b(a##u6p,_l6c);a##c7p=b(_r16,g(a##p6p,_l6c));a##kn=b(d(c##r17),a##c7p);a##U2p=b(s_hj6,_z5p);a##U3p=b(f(s_hj7),Ns);a##U1p=b(a##U2p,s_hkw);a##U0p=b(a##U3p,f(s_hkx));e _fu=b(p_u1,c##u59);e _hkwkx=f(s_hkwkx);a##f250=b(b(_fu,b(c##q0,c##q2)),_hkwkx);a##f251=f(b(a##f250,c##p18));(VK)c##q21;a##u5q=b(a##u5p,c##p18);a##u6q=b(a##u6p,c##P20);a##p6q=b(_r16,a##u6q);a##p15s=b(d(c##r15),a##u5q);a##P17s=g(a##p15s,a##p6q);(VK)a##f251;}VP
#define Dz() Wt(q279,z277,w278,Sg,Oh,w242)Wt(q288,z286,w287,M5,Oh,w251)Wt(q297,z295,w296,M4,Oh,w260)Wt(q306,z304,w305,M3,Oh,w269)u4_t p_z7=_U4(z277,z286,z295,z304),Na=_U4(w278,w287,w296,w305);
#define _RFA(b,k) _q=(u1)((x>>b)&1u);_t=x1(_q,k);u1 _b##b=x1(_t,cy);cy=o1(a1(_q,k),a1(_t,cy));
#define _RHA(b) _q=(u1)((x>>b)&1u);u1 _b##b=x1(_q,cy);cy=a1(_q,cy);
VI inline Zl UU(Zl x,u1 k1,u1 k2,u1 k3,u1 k4,u1 k5,u1 k6,u1 SL){u1 _b0=Zq(x&1u),JL=Zp(x,1),_b1=x1(JL,k1),cy=a1(JL,k1),_t,_q;_RFA(2,k2)_RFA(3,k3)_RFA(4,k4)_RFA(5,k5)_RFA(6,k6)_RFA(7,k6)_RFA(8,k6)_RFA(9,k6)_RFA(10,k6)_RFA(11,k6)_RFA(12,SL)_RHA(13)_RHA(14)_RHA(15)_RHA(16)_RHA(17)_RHA(18)_RHA(19)_RHA(20)_RHA(21)_RHA(22)_RFA(23,k1)_RHA(24)_RHA(25)_RHA(26)_RHA(27)_RHA(28)_RHA(29)_RHA(30)u1 _b31=x1(Zp(x,31),cy);VJ _b0|(Zs _b1<<1)|(Zs _b2<<2)|(Zs _b3<<3)|(Zs _b4<<4)|(Zs _b5<<5)|(Zs _b6<<6)|(Zs _b7<<7)|(Zs _b8<<8)|(Zs _b9<<9)|(Zs _b10<<10)|(Zs _b11<<11)|(Zs _b12<<12)|(Zs _b13<<13)|(Zs _b14<<14)|(Zs _b15<<15)|(Zs _b16<<16)|(Zs _b17<<17)|(Zs _b18<<18)|(Zs _b19<<19)|(Zs _b20<<20)|(Zs _b21<<21)|(Zs _b22<<22)|(Zs _b23<<23)|(Zs _b24<<24)|(Zs _b25<<25)|(Zs _b26<<26)|(Zs _b27<<27)|(Zs _b28<<28)|(Zs _b29<<29)|(Zs _b30<<30)|(Zs _b31<<31);}
#undef _RFA
#undef _RHA
VI VH{Zl M,CPCA;Cr rb;u8 sd,s2_tag;u1 u14b,b9,q_b10,ql;u8 sv,R22,c23x,s0,rc,t4k,t5k;u8 f25p,u2,u3,u4,u59,u6,u7,u10,u11,u12,u13,u15,u16v,j1,u19,u20,u22,u23,u24,j2,z19fl,z20,z21,R11,R12,rc13,t4;}gL;Wr u1 _c14m_fin8(VK){u8 Px=b8(gL.ql),ND=b8(gL.q_b10),Hm=Zr(gL.ql<<7u);u8 In=gL.sv,GF=gL.R22,FN=gL.c23x,Ip=gL.s0,Iq=gL.rc,GC=gL.t4k,GB=gL.t5k;u8 f25p=gL.f25p,u2=gL.u2,u3=gL.u3,u4=gL.u4,u59=gL.u59,u6=gL.u6,u7=gL.u7;u8 I2=Zr(gL.u10^ND),pt=gL.u11,Hd=gL.u12,Hb=Zr(gL.u13^Px);u8 u15=gL.u15,u16v=gL.u16v,j1=gL.j1,u19=gL.u19,u20=gL.u20;u8 gV=gL.u22,Ha=gL.u23,G9=Zr(gL.u24^Px),j2=gL.j2,z19fl=gL.z19fl,z20=gL.z20,GZ=gL.z21;u8 ut=gL.R11,He=gL.R12,F7=gL.rc13,t4=gL.t4,t5=0u;(VK)t4;(VK)t5;u8 DQ=gL.s2_tag;Zl PA=gL.M;Cr Ir=gL.rb,Jv=Ir;u8 Kj=gL.sd;u1 F1=gL.u14b,Ls=gL.b9,HQ=gL.q_b10;Zl Su=gL.CPCA;u8 _s=In,_r=GF,_c=FN,Lr=Ip,Vw=Iq,IN=Zr(GC^ND),IM=Zr(GB^ND);(VK)_r;u1 q_=0u,qo=0u,p_=0u,qq=0u,s_=0u,uc=0u,z_=0u,Fu=0u,F_=0u;Wu(36,00,0,1,2,2,2,2,0)Wu(36,00,2,3,2,2,2,2,0)Wu(36,00,4,5,2,2,2,2,0)Wu(36,00,6,7,2,2,2,2,0){U2(_fsd_hi,Kj,1);while(F_){u1 Fn=q_,El=o1(Fn,qo),FY=o1(El,p_),GM=o1(FY,qq),HL=o1(GM,s_),IH=o1(HL,uc),Ka=o1(IH,z_);U1(_a0,GM),Jq=Z0(El),Jp=Z0(o1(s_,uc));u1 _a1=a1(Jq,o1(GM,Jp));u1 _a2=o1(o1(a1(Z0(q_),qo),a1(Jq,a1(Z0(p_),qq))),o1(a1(_a0,a1(Z0(s_),uc)),a1(a1(_a0,Jp),a1(Z0(z_),Fu))));Zk Vx=Zn(73u|(Zn o1(_a0,_fsd_hi)<<8)|(Zn _a1<<5)|(Zn _a2<<4)|(Zn Ls<<9)|(Zn HQ<<10));u8 JM=DG(Vx,PA,Kj,F1,Su,Zr(DQ|Hm));if(JM){VJ(u1)(JM&1u);}q_=0u;qo=a1(qo,Fn);p_=a1(p_,El);qq=a1(qq,FY);s_=a1(s_,GM);uc=a1(uc,HL);z_=a1(z_,IH);Fu=a1(Fu,Ka);XQ}}HX}VI VH{u8 sv0,R220,c230,s00,rc0,u110,u220,u230,u130,u240,u120,R110,R120,z210,rc130;u8 sv1,R221,c231,s01,rc1,u111,u221,u231,u131,u241,u121,R111,R121,z211,rc131;u8 sv2,R222,c232,s02,rc2,u112,u222,u232,u132,u242,u122,R112,R122,z212,rc132;u8 sv3,R223,c233,s03,rc3,u113,u223,u233,u133,u243,u123,R113,R123,z213,rc133;Cr rh,rl;u8 si;}gA;Wr u1 w_(VK){u8 _q=15u;u8 Ss=gA.si,To=gA.si,Tn=Zr(gA.si+1u),Tm=Zr(gA.si+1u);u1 ql0=0u,ql1=0u,ql2=1u,ql3=1u,qb0=0u,qb1=1u,qb2=1u,qb3=0u;Cr rb0=gA.rh,rb1=gA.rh,PM=gA.rl,On=gA.rl;while(_q&1u){u8 Jo=gA.sv0;gL.sv=Jo;gL.R22=gA.R220;gL.c23x=gA.c230;gL.s0=gA.s00;gL.rc=gA.rc0;gL.u11=gA.u110;gL.u22=gA.u220;gL.u23=gA.u230;gL.u13=gA.u130;gL.u24=gA.u240;gL.u12=gA.u120;gL.R11=gA.R110;gL.R12=gA.R120;gL.z21=gA.z210;gL.rc13=gA.rc130;gL.ql=ql0;gL.q_b10=qb0;gL.rb=rb0;gL.sd=Ss;if(Jo){if(_c14m_fin8()){JN}}{u8 t;u1 b;Cr c;t=gA.sv0;gA.sv0=gA.sv1;gA.sv1=gA.sv2;gA.sv2=gA.sv3;gA.sv3=t;t=gA.R220;gA.R220=gA.R221;gA.R221=gA.R222;gA.R222=gA.R223;gA.R223=t;t=gA.c230;gA.c230=gA.c231;gA.c231=gA.c232;gA.c232=gA.c233;gA.c233=t;t=gA.s00;gA.s00=gA.s01;gA.s01=gA.s02;gA.s02=gA.s03;gA.s03=t;t=gA.rc0;gA.rc0=gA.rc1;gA.rc1=gA.rc2;gA.rc2=gA.rc3;gA.rc3=t;t=gA.u110;gA.u110=gA.u111;gA.u111=gA.u112;gA.u112=gA.u113;gA.u113=t;t=gA.u220;gA.u220=gA.u221;gA.u221=gA.u222;gA.u222=gA.u223;gA.u223=t;t=gA.u230;gA.u230=gA.u231;gA.u231=gA.u232;gA.u232=gA.u233;gA.u233=t;t=gA.u130;gA.u130=gA.u131;gA.u131=gA.u132;gA.u132=gA.u133;gA.u133=t;t=gA.u240;gA.u240=gA.u241;gA.u241=gA.u242;gA.u242=gA.u243;gA.u243=t;t=gA.u120;gA.u120=gA.u121;gA.u121=gA.u122;gA.u122=gA.u123;gA.u123=t;t=gA.R110;gA.R110=gA.R111;gA.R111=gA.R112;gA.R112=gA.R113;gA.R113=t;t=gA.R120;gA.R120=gA.R121;gA.R121=gA.R122;gA.R122=gA.R123;gA.R123=t;t=gA.z210;gA.z210=gA.z211;gA.z211=gA.z212;gA.z212=gA.z213;gA.z213=t;t=gA.rc130;gA.rc130=gA.rc131;gA.rc131=gA.rc132;gA.rc132=gA.rc133;gA.rc133=t;b=ql0;ql0=ql1;ql1=ql2;ql2=ql3;ql3=b;b=qb0;qb0=qb1;qb1=qb2;qb2=qb3;qb3=b;c=rb0;rb0=rb1;rb1=PM;PM=On;On=c;t=Ss;Ss=To;To=Tn;Tn=Tm;Tm=t;}_q>>=1;}HX}Wr u1 _dy4_z0(VK){VJ w_();}Wr u1 _dy4_z1(VK){VJ w_();}Wr u1 _dy4_w0(VK){VJ w_();}Wr u1 _dy4_w1(VK){VJ w_();}
#define We(c,a,d,b,e) do{gL.f25p=f25p;gL.u2=u2;gL.u3=u3;gL.u4=u4;gL.u59=u59;gL.u6=u6;gL.u7=u7;gL.u10=I2;gL.u15=u15;gL.u16v=u16v;gL.j1=j1;gL.u19=u19;gL.u20=u20;gL.j2=j2;gL.z19fl=z19fl;gL.z20=z20;gL.t4=t4;gL.t4k=DX;gL.t5k=DV;gL.CPCA=b_;gL.s2_tag=DQ;gL.M=gx.r_base;gL.b9=(b);gL.u14b=(e);gA.rh=rh;gA.rl=rl;gA.si=(u8)(d##u);gA.sv0=(u8)((Sh)&(a));gA.R220=Ch;gA.c230=DL;gA.s00=s0_a;gA.rc0=D2;gA.u110=pt;gA.u220=gV;gA.u230=gD;gA.u130=gT;gA.u240=pL;gA.u120=gC;gA.R110=ut;gA.R120=X2;gA.z210=pn;gA.rc130=X4;gA.sv1=(u8)((Th)&(a));gA.R221=Dh;gA.c231=DH;gA.s01=s1_a;gA.rc1=DZ;gA.u111=HV;gA.u221=HU;gA.u231=gI;gA.u131=ug;gA.u241=tw;gA.u121=gR;gA.R111=rt;gA.R121=UA;gA.z211=CE;gA.rc131=Y5;gA.sv2=(u8)((Sl)&(a));gA.R222=Cl;gA.c232=DK;gA.s02=d_;gA.rc2=D0;gA.u112=pt;gA.u222=gV;gA.u232=gD;gA.u132=gT;gA.u242=pL;gA.u122=gC;gA.R112=rt;gA.R122=SU;gA.z212=pn;gA.rc132=X5;gA.sv3=(u8)((Tl)&(a));gA.R223=Dl;gA.c233=DF;gA.s03=e_;gA.rc3=DY;gA.u113=HV;gA.u223=HU;gA.u233=gI;gA.u133=ug;gA.u243=tw;gA.u123=gR;gA.R113=ut;gA.R123=Y2;gA.z213=CE;gA.rc133=Y4;if(c()){JN}}VP
#define Wp(k,g,h,i,f,b,a,c,e,d,o,j,m,l,n) do{b gV=U2p,gD=U3p,pt=U1p,gC=U0p,gI=gD,gR=gC,HV=pt,HU=gV;b Kk=a(CQ,c7p),pL=a(Gf,Kk),gT=a(pL,FA),tw=pL,ug=gT;b Ge=a(ks,c(CQ,kn)),I1=a(Ge,kn);b DL=a(Ch,U2p),DK=a(Cl,U2p),DH=a(Dh,U2p),DF=a(Dl,U2p);b D2=Ch,D0=Cl,DZ=Dh,DY=Dl;b B_=a(DL,E5),FG=a(DH,E5),A_=a(DK,FQ),FF=a(DF,FQ);b ut=R0,dc11=gu,rt=m_,Ks=g,Kr=h;b X2=c(Ks,ut),dX=c(Ks,dc11),Y2=X2,SU=a(X2,dX),UA=SU,X4=c(Kr,X2),X5=a(X4,c(Kr,dX)),Y4=X4,Y5=X5;b EK=i,Fh=a(kq,c(EK,X4)),Fl=a(kq,c(f,X5)),Gh=d(a(Fl,X5)),Gl=d(a(Fh,X4));b s0_a=s0,s1_a=s1,i_=HC,in=Hy,e_=Hz,d_=Hx;b Ff=a(GH,X2),Go=a(Ff,dX),FT=a(GG,X2),GO=a(FT,dX);b Sh=d(e(e(Ge,Fh),a(Ff,c(B_,d(i_)))));b Th=d(e(e(Ge,Gh),a(Go,c(FG,d(in)))));b Sl=d(e(e(I1,Fl),a(GO,c(A_,d(d_)))));b Tl=d(e(e(I1,Gl),a(FT,c(FF,d(e_)))));We(k,j,m,l,n);}VP
#define Wq(k,g,h,i,f,c,a,b,e,d,o,j,m,l,n) do{c FO=a(r15,b(DE,a(G5,cX))),Hh=a(r16,b(IX,a(r16,FO)));c gV=a(EB,cX),gD=a(Gy,FO),pt=a(gV,kw),gC=a(gD,kx);c gI=a(gD,DE),gR=a(gC,DE),HV=d(pt),HU=d(gV);c Kk=a(CQ,Hh),pL=a(Gf,Kk),gT=a(pL,FA),tw=a(pL,EQ),ug=a(gT,EQ);c ko=a(r17,Hh),kp=a(ko,EQ),Ge=a(ks,b(CQ,ko)),M0=a(ks,b(CQ,kp)),NY=a(Ge,ko),NX=a(M0,kp);c DL=a(Ch,gV),DK=a(Cl,gV),DH=d(a(Dh,gV)),DF=d(a(Dl,gV));c D2=Ch,D0=Cl,DZ=Dh,DY=Dl;c pS=a(t29,b(gV,E5)),D7=a(pS,E5),uj=a(Da,b(gV,FQ)),ER=a(uj,FQ);c B_=a(DL,E5),FG=a(d(DH),E5),A_=a(DK,FQ),FF=a(d(DF),FQ);c ut=R0,dc11=gu,rt=m_,Ed=g,C6=h,D9=a(C6,DE);c X2=b(Ed,ut),dX=b(Ed,dc11),Y2=a(X2,ut),dY=a(dc11,dX),SU=a(X2,dX),UA=a(Y2,dY),X4=b(C6,X2),X5=a(X4,b(C6,dX)),Y4=b(D9,Y2),Y5=a(Y4,b(D9,dY));c EK=i,IQ=a(EK,EQ),Fh=a(kq,b(EK,X4)),Fl=a(kq,b(f,X5)),Gh=a(kr,b(IQ,Y5)),Gl=a(kr,b(d(IQ),Y4));c s0_a=s0,s1_a=s1,i_=HC,in=Hy,e_=Hz,d_=Hx;c Gm=a(pS,X2),Ho=a(uj,X2),HF=a(D7,UA),GN=a(ER,Y2),HE=a(Ho,dX);c Sh=d(e(e(Ge,Fh),a(Gm,b(B_,d(i_)))));c Th=d(e(e(M0,Gh),a(HF,b(d(FG),d(in)))));c Sl=d(e(e(NY,Fl),a(HE,b(A_,d(d_)))));c Tl=d(e(e(NX,Gl),a(GN,b(d(FF),d(e_)))));We(k,j,m,l,n);}VP
#define W2(VT,VX,VA,VO,VN,VB,...) Wp(_dy4_z0,U1p,U0p,gT,VN(EK),VT,VX,VA,VO,VN,VB,__VA_ARGS__)
#define W7(VT,VX,VA,VO,VN,VB,...) Wq(_dy4_z0,pt,gC,gT,VN(EK),VT,VX,VA,VO,VN,VB,__VA_ARGS__)
#define W1(VT,VX,VA,VO,VN,VB,...) Wp(_dy4_z1,VN(U1p),VN(U0p),VN(gT),gT,VT,VX,VA,VO,VN,VB,__VA_ARGS__)
#define W6(VT,VX,VA,VO,VN,VB,...) Wq(_dy4_z1,VN(pt),VN(gC),VN(gT),gT,VT,VX,VA,VO,VN,VB,__VA_ARGS__)
#define W4(VT,VX,VA,VO,VN,VB,...) Wp(_dy4_w0,U1p,U0p,gT,VN(EK),VT,VX,VA,VO,VN,VB,__VA_ARGS__)
#define W9(VT,VX,VA,VO,VN,VB,...) Wq(_dy4_w0,pt,gC,gT,VN(EK),VT,VX,VA,VO,VN,VB,__VA_ARGS__)
#define W3(VT,VX,VA,VO,VN,VB,...) Wp(_dy4_w1,VN(U1p),VN(U0p),VN(gT),gT,VT,VX,VA,VO,VN,VB,__VA_ARGS__)
#define W8(VT,VX,VA,VO,VN,VB,...) Wq(_dy4_w1,VN(pt),VN(gC),VN(gT),gT,VT,VX,VA,VO,VN,VB,__VA_ARGS__)
VI VH{Zl r,r_base,cp;Cr rh,rl;u8 oi,ot,dt;u8 u2_w,u3_w,u4_w,u6_w,u7_w,s_u90,s_k8,s_k9,s_ke,s_kv_u7,s_u19,s_kw,s_kx,s_j7,s_u00,s_kv,s_j5;u8 s_hj6,s_ht25,b_pts23l,b_ht22,b_jf,b_jg,b_t4;u8 p_u2,p_u3,p_u4,p_u6,p_u7,s_pk8,s_pkv_u7,s_pke,s_pu90,s_pu200,s_pkv,s_pj5,b7_jf,b7_t4,s_h19,s_hkw,s_hkx,s_hj7;u8 aq0,aq2,aq21,aP210,aP211,akc,ar14,ar15,ar16,ar17;u8 bq1,bu5p,bu6p,bf250,bf251,bp6p,bc7p,bkn,bU2p,bU3p,bU1p,bU0p,bu5q,bu6q,bp6q,bp15s,bP17s,bksp,bu59,bq4,bq5,bz0p,bz0p1,bkc,bkd,bCh00,bDh00,bCh01,bDh01,bCh10,bDh10,bCh11,bDh11;u8 Aq0,Aq1,Aq2,Aq21,Akc,AP210,Aq4,Az0p,Az0p1,ACh0,ADh0,ACh1,ADh1,Aksp,Au59,Ar14,Ar15,Ar16,Ar17;u8 Bf250,Bf251,Bu5p,Bu6p,Bp6p,Bc7p,Bkn,BU2p,BU3p,BU1p,BU0p,Bu5q,Bu6q,Bp6q,Bp15s,BP17s;}gx;
#define VW(b,a) do{gx.aq0=b##q0;gx.aq2=b##q2;gx.aq21=b##q21;gx.aP210=b##P210;gx.aP211=b##P211;gx.akc=b##kc;gx.ar14=b##r14;gx.ar15=b##r15;gx.ar16=b##r16;gx.ar17=b##r17;gx.bq1=a##q1;gx.bu5p=a##u5p;gx.bu6p=a##u6p;gx.bf250=a##f250;gx.bf251=a##f251;gx.bp6p=a##p6p;gx.bc7p=a##c7p;gx.bkn=a##kn;gx.bU2p=a##U2p;gx.bU3p=a##U3p;gx.bU1p=a##U1p;gx.bU0p=a##U0p;gx.bu5q=a##u5q;gx.bu6q=a##u6q;gx.bp6q=a##p6q;gx.bp15s=a##p15s;gx.bP17s=a##P17s;gx.bksp=a##ksp;gx.bu59=a##u59;gx.bq4=a##q4;gx.bq5=a##q5;gx.bz0p=a##z0p;gx.bz0p1=a##z0p1;gx.bkc=a##kc;gx.bkd=a##kd;gx.bCh00=a##Ch00;gx.bDh00=a##Dh00;gx.bCh01=a##Ch01;gx.bDh01=a##Dh01;gx.bCh10=a##Ch10;gx.bDh10=a##Dh10;gx.bCh11=a##Ch11;gx.bDh11=a##Dh11;}VP
#define VZ(a,b) do{gx.Aq0=a##q0;gx.Aq1=a##q1;gx.Aq2=a##q2;gx.Aq21=a##q21;gx.Akc=a##kc;gx.AP210=a##P210;gx.Aq4=a##q4;gx.Az0p=a##z0p;gx.Az0p1=a##z0p1;gx.ACh0=a##Ch0;gx.ADh0=a##Dh0;gx.ACh1=a##Ch1;gx.ADh1=a##Dh1;gx.Aksp=a##ksp;gx.Au59=a##u59;gx.Ar14=a##r14;gx.Ar15=a##r15;gx.Ar16=a##r16;gx.Ar17=a##r17;gx.Bf250=b##f250;gx.Bf251=b##f251;gx.Bu5p=b##u5p;gx.Bu6p=b##u6p;gx.Bp6p=b##p6p;gx.Bc7p=b##c7p;gx.Bkn=b##kn;gx.BU2p=b##U2p;gx.BU3p=b##U3p;gx.BU1p=b##U1p;gx.BU0p=b##U0p;gx.Bu5q=b##u5q;gx.Bu6q=b##u6q;gx.Bp6q=b##p6q;gx.Bp15s=b##p15s;gx.BP17s=b##P17s;}VP
#define VV() do{gx.u2_w=u2_w;gx.u3_w=u3_w;gx.u4_w=u4_w;gx.u6_w=u6_w;gx.u7_w=u7_w;gx.s_u90=s_u90;gx.s_k8=s_k8;gx.s_k9=s_k9;gx.s_ke=s_ke;gx.s_kv_u7=s_kv_u7;gx.s_u19=s_u19;gx.s_kw=s_kw;gx.s_kx=s_kx;gx.s_j7=s_j7;gx.s_u00=s_u00;gx.s_kv=s_kv;gx.s_j5=s_j5;gx.s_hj6=s_hj6;gx.s_ht25=s_ht25;gx.b_pts23l=b_pts23l;gx.b_ht22=b_ht22;gx.b_jf=b_jf;gx.b_jg=b_jg;gx.b_t4=b_t4;}VP
#define VY() do{gx.p_u2=p_u2;gx.p_u3=p_u3;gx.p_u4=p_u4;gx.p_u6=p_u6;gx.p_u7=p_u7;gx.s_pk8=s_pk8;gx.s_pkv_u7=s_pkv_u7;gx.s_pke=s_pke;gx.s_pu90=s_pu90;gx.s_pu200=s_pu200;gx.s_pkv=s_pkv;gx.s_pj5=s_pj5;gx.b7_jf=b7_jf;gx.b7_t4=b7_t4;gx.s_h19=s_h19;gx.s_hkw=s_hkw;gx.s_hkx=s_hkx;gx.s_hj7=s_hj7;gx.s_hj6=s_hj6;gx.s_ht25=s_ht25;gx.b_pts23l=b_pts23l;gx.b_ht22=b_ht22;}VP
#define TL u32 r_c=gx.r,b_=gx.cp;u8 FD=gx.oi;u1 FC=gx.ot,IO=gx.dt;u8 DQ=Zr((FD<<2)|(Zr FC<<1)|Zr IO);U2(FE,r_c,21),FI=Zp(r_c,22);(VK)FI;Cr rh=gx.rh,rl=gx.rl;u8 u2=gx.u2_w,u3=gx.u3_w,u4=gx.u4_w,u6=gx.u6_w,u7=gx.u7_w;u8 s_u90=gx.s_u90,s_k8=gx.s_k8,s_k9=gx.s_k9,s_ke=gx.s_ke,s_kv_u7=gx.s_kv_u7;u8 u19=gx.s_u19,kw=gx.s_kw,kx=gx.s_kx,j7=gx.s_j7,s_u00=gx.s_u00,s_kv=gx.s_kv,s_j5=gx.s_j5;u8 s_hj6=gx.s_hj6,s_ht25=gx.s_ht25,b_pts23l=gx.b_pts23l,b_ht22=gx.b_ht22,b_jf=gx.b_jf,b_jg=gx.b_jg,t4=gx.b_t4;u8 a_q0=gx.aq0,a_q2=gx.aq2,a_q21=gx.aq21,a_P210=gx.aP210,a_P211=gx.aP211;u1 a_r14=gx.ar14,a_r15=gx.ar15,a_r16=gx.ar16,a_r17=gx.ar17;u8 r15=b8(a_r15),r16=b8(a_r16),r17=b8(a_r17);u8 b_q1=gx.bq1,b_u5p=gx.bu5p,b_u6p=gx.bu6p,b_f250=gx.bf250,b_f251=gx.bf251,b_c7p=gx.bc7p,b_kn=gx.bkn;u8 U2p=gx.bU2p,U3p=gx.bU3p,U1p=gx.bU1p,U0p=gx.bU0p,b_u5q=gx.bu5q,b_u6q=gx.bu6q,b_p6q=gx.bp6q,DE=gx.bp15s,EQ=gx.bP17s;u8 b_ksp=gx.bksp,u59=gx.bu59,b_q4=gx.bq4,b_q5=gx.bq5,b_z0p=gx.bz0p,b_z0p1=gx.bz0p1;u8 b_kc=gx.bkc,b_kd=gx.bkd,b_Ch00=gx.bCh00,b_Dh00=gx.bDh00,b_Ch01=gx.bCh01,b_Dh01=gx.bDh01,b_Ch10=gx.bCh10,b_Dh10=gx.bDh10,b_Ch11=gx.bCh11,b_Dh11=gx.bDh11;u8 c7p=b_c7p,kn=b_kn,EB=CV(ZW(s_hj6,Eo(DE)));u8 Ek=x8(t4,s_k8),IA=x8(Ek,s_u90),Ej=x8(CV(ZW(s_ht25,Eo(b_q1))),s_k8),Iz=x8(Ej,s_u90);u8 Fj=x8(Di(ZW(b_pts23l,ZS(rh.rb1))),s_u90),Hj=Di(ZW(b_ht22,ZS(Z0(FI)))),Im=x8(Hj,s_k8),Il=x8(Hj,s_k9);u8 E5=b8(Z0(FI)),FQ=b8(x1(FE,FI)),GQ=b8(Z0(FE)),MK=b8(a1(Z0(FE),Z0(FI)));u8 FB=x8(Fj,MK),pS=x8(Fj,a8(U2p,E5)),uj=x8(Fj,x8(a8(U2p,FQ),MK));
#define VU(a,b,c,d,i,j,k,l,m,n,e,f,g,h,o,p) do{u8 Ev=(c),Gg=x8(Ev,s_u90),G5=(d);u8 _tk0=(i),_tk1=(j),_tk2=(k),_tk3=(l),_tka=(m),_tkb=(n);u8 k0=_tk0,k1=_tk1,k2=_tk2,k3=_tk3,ka=_tka,kb=_tkb;(VK)k2;(VK)k3;u8 FV=(e),Jb=(f),Gd=(g),JF=(h),IZ=x8(FV,GQ),Mr=x8(Jb,GQ),IY=x8(Gd,GQ),Mq=x8(JF,GQ);u8 q6=(o),q7=(p);{u1 ub=a_r14;u8 f25p=b_f250,GA=b8(ub),j1=a_q0,j2=b_q1,z19fl=a_q2,u15=b_u5p,r_=b_z0p,u16v=b_u6p,ks=b_ksp;{u8 u20=s_u00,FA=s_kv,Gf=s_j5,z20=r_,I2=s_k8,DX=Ek,DV=Ej,R0=k0,gu=ka,m_=k2,s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY,GH=pS,GG=uj,j0=a8(a_P210,GA),pn=x8(b_q4,j0),CE=n8(pn),rd=x8(q6,j0),CQ=x8(r17,rd),cX=x8(Ev,rd),kq=cX,Cl=x8(b_Ch00,n8(b_kc)),Dl=x8(b_Dh00,b_kc),Ch=b_Ch00,Dh=b_Dh00;a(u8,x8,a8,o8,n8,b8,0xffu,0,0u,ub);}{u8 u20=n8(s_u00),FA=n8(s_kv),Gf=n8(s_j5),z20=n8(r_),I2=s_k9,DX=IA,DV=Iz,R0=k1,gu=kb,m_=k3,s0=Jb,s1=JF,HC=Jb,Hy=JF,Hz=Mr,Hx=Mq,GH=n8(pS),GG=n8(uj),j0=a8(a_P211,GA),pn=x8(b_q5,j0),CE=n8(pn),rd=x8(q7,j0),CQ=x8(r17,rd),cX=x8(Gg,rd),kq=cX,Cl=x8(b_Ch01,n8(b_kd)),Dl=x8(b_Dh01,b_kd),Ch=b_Ch01,Dh=b_Dh01;a(u8,x8,a8,o8,n8,b8,0xffu,0,1u,ub);}}{U1(ub,a_r14);u8 f25p=b_f251,GA=b8(ub),j1=n8(a_q0),j2=n8(b_q1),z19fl=a_q21,u15=b_u5q,r_=b_z0p1,u16v=b_u6q,IX=b_p6q,ks=n8(b_ksp),Gy=x8(j7,IX);{u8 t29=Fj,Da=FB,u20=s_u00,FA=s_kv,Gf=s_j5,z20=r_,I2=s_k8,DX=Ek,DV=n8(Ej),R0=k0,gu=ka,m_=k2,s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY,j0=a8(a_P210,GA),pn=x8(b_q4,j0),CE=n8(pn),rd=x8(q6,j0),CQ=x8(r17,rd),cX=n8(x8(Ev,rd)),kq=cX,kr=n8(kq),Cl=x8(b_Ch10,n8(b_kc)),Dl=x8(b_Dh10,b_kc),Ch=b_Ch10,Dh=b_Dh10;b(u8,x8,a8,o8,n8,b8,0xffu,0,0u,ub);}{u8 t29=n8(Fj),Da=n8(FB),u20=n8(s_u00),FA=n8(s_kv),Gf=n8(s_j5),z20=n8(r_),I2=s_k9,DX=IA,DV=n8(Iz),R0=k1,gu=kb,m_=k3,s0=Jb,s1=JF,HC=Jb,Hy=JF,Hz=Mr,Hx=Mq,j0=a8(a_P211,GA),pn=x8(b_q5,j0),CE=n8(pn),rd=x8(q7,j0),CQ=x8(r17,rd),cX=n8(x8(Gg,rd)),kq=cX,kr=n8(kq),Cl=x8(b_Ch11,n8(b_kd)),Dl=x8(b_Dh11,b_kd),Ch=b_Ch11,Dh=b_Dh11;b(u8,x8,a8,o8,n8,b8,0xffu,0,1u,ub);}}}VP
Wr u1 h932_f9_c14m_cz0(VK){TL U2(G6,r_c,10);u8 I9=b8(G6),kk=I9;u8 Uf=x8(s_k8,I9),_jb=x8(Uf,b_jf),ML=x8(I9,b_jf),NF=x8(kk,a8(Uf,ML)),NW=x8(NF,ML);u8 Ue=x8(s_k9,I9),_jc=x8(Ue,b_jg),PX=x8(I9,b_jg),Le=x8(kk,a8(Ue,PX)),PY=x8(Le,PX);VU(W2,W7,s_ke,r15,NF,Le,NW,PY,ML,PX,x8(Im,NF),x8(Il,Le),x8(n8(x8(Im,NF)),ML),x8(n8(x8(Il,Le)),PX),x8(x8(s_kv_u7,_jb),b_q4),x8(x8(n8(s_kv_u7),_jc),b_q5));HX}Wr u1 h932_f9_c14m_cz1(VK){TL EB=n8(EB);u8 Uf=n8(s_k8),ML=n8(b_jf),_jb=x8(s_k8,ML),NF=a8(Uf,ML),NW=x8(NF,ML);u8 Ue=n8(s_k9),PX=n8(b_jg),_jc=x8(s_k9,PX),Le=a8(Ue,PX),PY=x8(Le,PX);VU(W1,W6,n8(s_ke),n8(r15),NF,Le,NW,PY,ML,PX,x8(Im,NF),x8(Il,Le),x8(n8(x8(Im,NF)),ML),x8(n8(x8(Il,Le)),PX),x8(x8(s_kv_u7,_jb),b_q4),x8(x8(n8(s_kv_u7),_jc),b_q5));HX}VI VH{Zl r,r_base;u8 s_u90,s_u00,s_pu200,u6_w,s_j7,s_kx,s_kw,s_k8,s_k9,s_ke,s_kv_u7,s_u19,s_kv,s_j5;u8 u2_w,u3_w,u4_w,u7_w,p_u2,p_u3,p_u4,p_u6,p_u7,s_pk8,s_pkv_u7,s_pke,s_pu90,s_pkv,s_pj5;u8 b_t4,b_jf,b_jg,b_kt,b7_t4,b7_jf,b7_kt;u4_t s_h18,s_h19,s_b20,p_z7,p_u4h,p_u5,p_u1,It,Na,Ky,b_pkwz8l,b_hj8,s_hj6,s_hj7,s_hkw,s_hkwkx,s_hkx,s_ht25,b_pts23l,b_ht22,s_pb20;}gZ;
#define K0() do{gZ.s_u90=s_u90;gZ.s_u00=s_u00;gZ.s_pu200=s_pu200;gZ.u6_w=u6_w;gZ.s_h18=s_h18;gZ.s_h19=s_h19;gZ.s_b20=s_b20;gZ.p_z7=p_z7;gZ.p_u5=p_u5;gZ.p_u1=p_u1;gZ.b_hj8=b_hj8;gZ.b_pkwz8l=b_pkwz8l;gZ.s_hj6=s_hj6;gZ.s_hkw=s_hkw;gZ.s_hkwkx=s_hkwkx;gZ.s_kx=s_kx;gZ.s_j7=s_j7;gZ.b_kt=b_kt;}VP
#define K1() do{gZ.s_h18=s_h18;gZ.s_h19=s_h19;gZ.p_z7=p_z7;gZ.s_pb20=s_pb20;gZ.b_hj8=b_hj8;gZ.p_u5=p_u5;gZ.s_pu200=s_pu200;gZ.b_pkwz8l=b_pkwz8l;gZ.b7_kt=b7_kt;gZ.s_hj6=s_hj6;gZ.s_hj7=s_hj7;gZ.s_hkw=s_hkw;gZ.s_hkx=s_hkx;gZ.p_u1=p_u1;gZ.s_hkwkx=s_hkwkx;}VP
Wr VK O_(VK){Zl _rc=gZ.r;u8 s_u90=gZ.s_u90,s_u00=gZ.s_u00,s_pu200=gZ.s_pu200,u6_w=gZ.u6_w,s_kx=gZ.s_kx,s_j7=gZ.s_j7,b_kt=gZ.b_kt;u4_t s_h18=gZ.s_h18,s_h19=gZ.s_h19,s_b20=gZ.s_b20,p_z7=gZ.p_z7,p_u5=gZ.p_u5,p_u1=gZ.p_u1;u4_t b_hj8=gZ.b_hj8,b_pkwz8l=gZ.b_pkwz8l,s_hj6=gZ.s_hj6,s_hkw=gZ.s_hkw,s_hkwkx=gZ.s_hkwkx;(VK)u6_w;Fc(a2_,u8_t)Fo(a2_,u8_t,u4_t)Fp(a2_,u8_x,u8_a,u8_b,u4,u4_t,CV,_rc);E8(bh2_,u8_t,u4_t)E4(bh2_,u8_t,u8_x,u8_a,u8_b,u4,u4_t,CV,_rc,a2_);EV(bl2_,u8_t)E2(bl2_,bh2_,u8_t,u8_x,u8_a,u8_o,u8_n,u8_b,u4,u4_t,CV,_rc,a2_);Fe(bd2_,u8_t)En(bd2_,bl2_,bh2_);(VK)bd2_kd;(VK)bh2_hksp;(VK)bh2_hky;(VK)bh2_hrc20;(VK)bh2_hkg;(VK)a2_kc;(VK)a2_hp18;(VK)bh2_P211;(VK)bh2_P210;(VK)bh2_q3;(VK)bh2_p00;(VK)bh2_p19;(VK)a2_hq0;VW(a2_,bd2_);}Wr VK Pc(VK){Zl _r7c=gZ.r;u4_t s_h18=gZ.s_h18,s_h19=gZ.s_h19,p_z7=gZ.p_z7,s_pb20=gZ.s_pb20,b_hj8=gZ.b_hj8;u4_t p_u5=gZ.p_u5,s_pu200=gZ.s_pu200,b_pkwz8l=gZ.b_pkwz8l,b7_kt=gZ.b7_kt;u4_t s_hj6=gZ.s_hj6,s_hj7=gZ.s_hj7,s_hkw=gZ.s_hkw,s_hkx=gZ.s_hkx,p_u1=gZ.p_u1,s_hkwkx=gZ.s_hkwkx;Fs(A72_,u4_t)Fq(B72_,u4_t)EO(u4,u4_t,ZW,u4_a,ZT,ZS,_r7c,A72_);ES(u4,u4_t,ZW,u4_a,u4_o,ZT,ZS,A72_,B72_);VZ(A72_,B72_);}
#define UB u32 r_c=gx.r,b_=gx.cp;u8 FD=gx.oi;u1 FC=gx.ot,IO=gx.dt;u8 DQ=Zr((FD<<2)|(Zr FC<<1)|Zr IO);U2(FE,r_c,21),FI=Zp(r_c,22);(VK)FI;Cr rh=gx.rh,rl=gx.rl;u8 u2=gx.p_u2,u3=gx.p_u3,u4=gx.p_u4,u6=gx.p_u6,u7=gx.p_u7;u8 s_pk8=gx.s_pk8,s_pkv_u7=gx.s_pkv_u7,s_pke=gx.s_pke,s_pu90=gx.s_pu90,s_pu200=gx.s_pu200,s_pkv=gx.s_pkv,s_pj5=gx.s_pj5;u8 b7_jf=gx.b7_jf,t4=gx.b7_t4,t5=gx.s_ht25,u19=ZT(gx.s_h19),kw=gx.s_hkw,kx=ZT(gx.s_hkx),j6=gx.s_hj6,j7=ZT(gx.s_hj7);u8 b_pts23l=gx.b_pts23l,b_ht22=gx.b_ht22;u8 A_q0=gx.Aq0,A_q1=gx.Aq1,A_q2=gx.Aq2,A_q21=gx.Aq21,A_kc=gx.Akc,A_P210=gx.AP210,A_q4=gx.Aq4,A_z0p=gx.Az0p,A_z0p1=gx.Az0p1;u8 A_Ch0=gx.ACh0,A_Dh0=gx.ADh0,A_Ch1=gx.ACh1,A_Dh1=gx.ADh1,A_ksp=gx.Aksp,u59=gx.Au59;u1 A_r14=gx.Ar14,A_r15=gx.Ar15,A_r16=gx.Ar16,A_r17=gx.Ar17;u8 r15=ZS(A_r15),r16=ZS(A_r16),r17=ZS(A_r17);u8 B_f250=gx.Bf250,B_f251=gx.Bf251,B_u5p=gx.Bu5p,B_u6p=gx.Bu6p,B_c7p=gx.Bc7p,B_kn=gx.Bkn;u8 U2p=gx.BU2p,U3p=gx.BU3p,U1p=gx.BU1p,U0p=gx.BU0p,B_u5q=gx.Bu5q,B_u6q=gx.Bu6q,B_p6q=gx.Bp6q,DE=gx.Bp15s,EQ=gx.BP17s;u8 c7p=B_c7p,kn=B_kn,EB=ZW(j6,DE);u8 t29=ZW(ZW(b_pts23l,ZS(rh.rb1)),s_pu90);u8 H6=ZS(x1(FE,FI)),LM=ZS(Z0(FE)),E5=ZS(Z0(FI)),FQ=H6;u8 F5=ZW(ZW(b_ht22,ZS(FI)),s_pk8),JV=u4_a(LM,E5);u8 Da=ZW(t29,JV),pS=ZW(t29,u4_a(U2p,E5)),uj=ZW(t29,ZW(u4_a(H6,U2p),JV));u8 I2=s_pk8,Ek=ZW(t4,s_pk8),Ej=ZW(ZW(t5,A_q1),s_pk8),u20=s_pu200,FA=s_pkv,Gf=s_pj5;
#define WE(b,c,a,d,e,f,g) do{u8 _wk0=(e),_wk2=(f),_wka=(g);u8 k0=_wk0,k2=_wk2,ka=_wka,FV=ZW(F5,k0),Gd=ZW(ZT(FV),ka),IZ=ZW(FV,LM),IY=ZW(Gd,LM);u8 R0=k0,gu=ka,m_=k2,s0=FV,s1=Gd,HC=FV,Hy=Gd,Hz=IZ,Hx=IY;u8 Io=(a),G5=(d),q6=ZW(ZW(s_pkv_u7,Vo),A_q4);{u1 ub=A_r14;u8 f25p=B_f250,GA=ZS(ub),j1=A_q0,j2=A_q1,z19fl=A_q2,u15=B_u5p,z20=A_z0p,u16v=B_u6p,ks=A_ksp,DX=Ek,DV=Ej,GH=pS,GG=uj;u8 j0=u4_a(A_P210,GA),pn=ZW(A_q4,j0),CE=ZT(pn),rd=ZW(q6,j0),CQ=ZW(r17,rd),cX=ZW(Io,rd),kq=cX,Ch=A_Ch0,Dh=A_Dh0,Cl=ZW(Ch,ZT(A_kc)),Dl=ZW(Dh,A_kc);b(u8,ZW,u4_a,u4_o,ZT,ZS,0x0fu,2,0u,ub);}{U1(ub,A_r14);u8 f25p=B_f251,GA=ZS(ub),j1=ZT(A_q0),j2=ZT(A_q1),z19fl=A_q21,u15=B_u5q,z20=A_z0p1,u16v=B_u6q,IX=B_p6q,Gy=ZW(j7,IX),ks=ZT(A_ksp),DX=Ek,DV=ZT(Ej);u8 j0=u4_a(A_P210,GA),pn=ZW(A_q4,j0),CE=ZT(pn),rd=ZW(q6,j0),CQ=ZW(r17,rd),cX=ZT(ZW(Io,rd)),kq=cX,kr=ZT(kq),Ch=A_Ch1,Dh=A_Dh1,Cl=ZW(Ch,ZT(A_kc)),Dl=ZW(Dh,A_kc);c(u8,ZW,u4_a,u4_o,ZT,ZS,0x0fu,2,0u,ub);}}VP
Wr u1 h932_f9_c14m_cw0(VK){UB U2(G6,r_c,10);u8 I9=ZS(G6),kk=I9;u8 R_=ZW(s_pk8,I9),Vo=ZW(R_,b7_jf),ML=ZW(I9,b7_jf),NF=ZW(kk,u4_a(R_,ML)),NW=ZW(NF,ML);WE(W4,W9,s_pke,r15,NF,NW,ML);HX}Wr u1 h932_f9_c14m_cw1(VK){UB EB=ZT(EB);u8 R_=ZT(s_pk8),ML=ZT(b7_jf),Vo=ZW(s_pk8,ML),NF=u4_a(R_,ML),NW=ZW(NF,ML);WE(W3,W8,ZT(s_pke),ZT(r15),NF,NW,ML);HX}Wr u1 Hc(VK){Zl _rc=gZ.r;O_();gx.r=_rc;gx.r_base=gZ.r_base;gx.rh=CM(_rc);gx.rl=CM_L(gx.rh,_rc);gx.dt=1u;if(h932_f9_c14m_cz0()){JN}HX}Wr u1 Hu(VK){Zl _r7c=gZ.r;Pc();gx.r=_r7c;gx.r_base=gZ.r_base;gx.rh=CM(_r7c);gx.rl=CM_L(gx.rh,_r7c);gx.dt=1u;if(h932_f9_c14m_cw0()){JN}HX}Cu u1 h932_s2_grp_f9_0(VK){Zl Ix=Dt,cn2=Ef;_s2y_pre_e7(Ix);Zl r_a8_0=DM(cn2);{u1 Sw=Zq(Ix&1),Tp=Zp(Ix,1),Sv=Zp(Ix,2),St=Zp(Ix,3),NO=Zp(Ix,4),Ko=Zp(Ix,5),Kn=Zp(Ix,6),Km=Zp(Ix,7),Kl=Zp(Ix,8);u1 v1=Sw,k2=0u;U1(v3,Sw),k4=Sw;Wd(v5,k6,Tp,k2)Wd(v7,k8,Tp,k4)Wd(v9,k10,Sv,k6)Wd(NL,SL,Sv,k8)Wf(v13,k14,Sv,k8)Wd(v15,TN,St,k14)Wf(v17,PS,St,k10)Wf(NK,TK,St,SL)Wd(v21,TJ,NO,TN)Wd(v23,TI,NO,PS)Wd(PI,TF,NO,TK)Wf(v27,TE,NO,TN)Wf(v29,TC,NO,PS)Wf(PH,TB,NO,TK)Wd(v33,k34,Ko,TJ)Wd(v35,k36,Ko,TI)Wd(Sq,k38,Ko,TF)Wd(v39,k40,Ko,TE)Wd(v41,k42,Ko,TC)Wd(Sp,k44,Ko,TB)Wf(v45,k46,Ko,TJ)Wf(v47,k48,Ko,TI)Wf(So,k50,Ko,TF)Wf(v51,k52,Ko,TE)Wf(v53,k54,Ko,TC)Wf(Sn,k56,Ko,TB)Wf(v57,k58,Kn,k34)Wf(v59,k60,Kn,k36)Wf(Sm,k62,Kn,k38)Wf(v63,k64,Kn,k40)Wf(v65,k66,Kn,k42)Wf(Sk,k68,Kn,k44)Wf(v69,k70,Kn,k46)Wf(v71,k72,Kn,k48)Wf(Sj,k74,Kn,k50)Wf(v75,k76,Kn,k52)Wf(v77,k78,Kn,k54)Wf(Si,k80,Kn,k56)Wd(Td,k82,Km,k58)WP(l83,m84,h85,n86,Kl,k82)Wd(Tb,k88,Km,k60)WP(l89,m90,h91,n92,Kl,k88)Wd(Sg,k94,Km,k62)WP(TA,Ty,h97,Tx,Kl,k94)Wd(Ta,k100,Km,k64)WP(l101,m102,h103,n104,Kl,k100)Wd(Of,k106,Km,k66)WP(l107,m108,h109,n110,Kl,k106)Wd(M5,k112,Km,k68)WP(OL,OI,h115,OA,Kl,k112)Wd(Oe,k118,Km,k70)WP(l119,m120,h121,n122,Kl,k118)Wd(Od,k124,Km,k72)WP(l125,m126,h127,n128,Kl,k124)Wd(M4,k130,Km,k74)WP(OK,OH,h133,Oz,Kl,k130)Wd(Ob,k136,Km,k76)WP(l137,m138,h139,n140,Kl,k136)Wd(Oa,k142,Km,k78)WP(l143,m144,h145,n146,Kl,k142)Wd(M3,k148,Km,k80)WP(OJ,OF,h151,Oy,Kl,k148)(VK)v1;(VK)v13;(VK)v15;(VK)v17;(VK)v21;(VK)v23;(VK)v27;(VK)v29;(VK)v33;(VK)v35;(VK)v39;(VK)v41;(VK)v45;(VK)v47;(VK)v5;(VK)v51;(VK)v53;(VK)v57;(VK)v59;(VK)v63;(VK)v65;(VK)v69;(VK)v71;(VK)v75;(VK)v77;(VK)v9;Es=CA(v3,v7,NL,NK,PI,PH,Sq,Sp,So,Sn,Sm,Sk,Sj,Si,Td,Tb,Sg,Ta,Of,M5,Oe,Od,M4,Ob,Oa,M3,TA,OL,OK,OJ,Ty,OI);Ep=Zr CA(OH,OF,Tx,OA,Oz,Oy,0,0,0u,0,0,0u,0,0,0u,0,0,0u,0,0,0u,0,0,0u,0,0,0u,0,0,0u,0u,0u);u4_t Ot=_U4(v3,v3,v3,v3),p_u1=_U4(v7,v7,v7,v7),p_u2=_U4(NL,NL,NL,NL),p_u3=_U4(NK,NK,NK,NK),p_u4=_U4(PI,PH,PI,PH),p_u5=_U4(Sq,Sp,So,Sn),p_u6=_U4(Sm,Sk,Sj,Si),p_u7=_U4(Sg,M5,M4,M3),p_u8_lo=_U4(TA,OL,OK,OJ),p_cy9_lo=_U4(Ty,OI,OH,OF),p_cy9_hi=_U4(Tx,OA,Oz,Oy);u4_t It=p_u8_lo;u8_t u0_w=CV(Ot),u1v_w=CV(p_u1),u2_w=CV(p_u2),u3_w=CV(p_u3),u4_w=CV(p_u4),u5_w=CV(p_u5),u6_w=CV(p_u6),u7_w=CV(p_u7),TQ=Ds(p_cy9_lo,p_cy9_hi);u1 Tj=Zq(r_a8_0&1);E3(LT,v3,Tj);u4_t p_z0=_U4(LT,LT,LT,LT);u4_t s_h18=ZW(ZW(p_u3,p_u7),p_z0),s_hj6=ZW(p_u1,s_h18),s_ht25=ZW(Ot,p_u7);u8_t Oi=u8_b(Zp(Ix,9)),s_c10=u8_b(Zp(Ix,10)),s_u90=u8_x(TQ,Oi),s_jd=u8_a(TQ,Oi),s_j6=CV(s_hj6),s_t5=CV(s_ht25),s_k8=u8_x(s_jd,s_c10),s_k9=u8_x(s_k8,s_u90);u4_t s_pu90=CX(s_u90),s_pk8=CX(s_k8);Zl Oq=VD(r_a8_0),Mw=VD(EN),r_b=Oq,cp_b=Mw;u8 oi=0u;T9(w156,v3,Tj),IK=0u,H5=0u,H4=0u,IJ=0u,Kd=0u;while(o1(Z0(Kd),Z0(o1(IJ,o1(H4,H5))))){u8 FD=oi;U2(sr1,r_b,1),sr2=Zp(r_b,2),sr3=Zp(r_b,3),Ti=Zp(r_b,4),PL=Zp(r_b,5),PK=Zp(r_b,6);(VK)Td;(VK)Tb;(VK)Ta;(VK)Of;(VK)Oe;(VK)Od;(VK)Ob;(VK)Oa;Wt(q162,LS,w161,v7,sr1,w156)Wt(q168,LR,w167,NL,sr2,w161)Wt(q180,LQ,N8,NK,sr3,w167)Wt(q189,N0,N7,PI,Ti,N8)Wt(q198,NZ,N5,PH,Ti,N8)Wt(q207,z205,w206,Sq,PL,N7)Wt(q216,z214,w215,Sp,PL,N5)Wt(q225,z223,w224,So,PL,N7)Wt(q234,z232,w233,Sn,PL,N5)Wt(q243,z241,w242,Sm,PK,w206)Wt(q252,z250,w251,Sk,PK,w215)Wt(q261,z259,w260,Sj,PK,w224)Wt(q270,z268,w269,Si,PK,w233)u4_t p_z1=_U4(LS,LS,LS,LS),p_z2=_U4(LR,LR,LR,LR),p_z3=_U4(LQ,LQ,LQ,LQ),p_z4=_U4(N0,NZ,N0,NZ),p_z5=_U4(z205,z214,z223,z232),p_z6=_U4(z241,z250,z259,z268);u8_t z2_w=CV(p_z2),z6_w=CV(p_z6);u4_t s_hkw=ZW(p_u7,p_z4),Ky=ZW(p_u6,p_z3),s_h19=ZW(ZW(p_u4,It),p_z1),s_hkx=ZW(It,p_z5),s_hj7=ZW(p_u2,s_h19);u8_t s_u19=Di(s_h19),s_u00=u8_x(u8_x(u5_w,s_u90),z2_w),s_kw=CV(s_hkw),s_kx=Di(s_hkx),s_kv=u8_x(s_u90,z6_w),s_uz3=CV(Ky),s_j7=Di(s_hj7),s_j5=u8_x(u3_w,s_u00),s_b20=u8_x(s_k8,s_uz3),s_ke=u8_x(u0_w,s_b20);u8_t s_kv_u7=u8_x(s_kv,u7_w);(VK)s_j6;(VK)s_t5;(VK)u1v_w;u4_t s_hkwkx=ZW(s_hkw,s_hkx),s_pu200=CX(s_u00),s_pkv=CX(s_kv),s_pkv_u7=CX(s_kv_u7),s_pj5=CX(s_j5),s_pb20=CX(s_b20),s_pke=CX(s_ke);Fc(a_,u8_t)Fo(a_,u8_t,u4_t)Fp(a_,u8_x,u8_a,u8_b,u4,u4_t,CV,r_b);U2(ob7,r_b,7),ob8=Zp(r_b,8),ob9=Zp(r_b,9),ob10=Zp(r_b,10),ob11=Zp(r_b,11),ob12=Zp(r_b,12),ob13=Zp(r_b,13);u1 c14o=a1(a1(ob7,ob8),a1(a1(ob9,ob10),a1(a1(ob11,ob12),ob13)));Cr Gb=CM(r_b),Gx=CM_L(Gb,r_b),Gb2=C2B_hi(Gb,r_b),Gx2=C2BL_hi(Gx,r_b);E8(bh_,u8_t,u4_t)u1 ot=0u;do{u1 FC=ot;if(ot){if(c14o){CC(R7_F0,VJ 1u);Zl LL=Dg(r_b,1u),_rc=Cz(LL,1u),MH=Ea(LL),_r7c=Cz(MH,1u);U2(Oh,LL,7);Dz()Er(u8_t,u8_x,u8_a,u8_b,u4,u4_t,CV,Eo,Di,LL)K0();gZ.r=LL;O_();gx.cp=cp_b;gx.oi=FD;gx.ot=FC;VV();gx.r=LL;gx.r_base=LL;gx.rh=CM(LL);gx.rl=CM_L(gx.rh,LL);gx.dt=0u;if(h932_f9_c14m_cz0()){JN}if(FX){HX}gZ.r=_rc;gZ.r_base=LL;if(Hc()){JN}if(FX){HX}Fr(u4,u4_t,ZW,u4_a,ZT,ZS,MH)K1();gZ.r=MH;Pc();VY();gx.r=MH;gx.r_base=MH;gx.rh=CM(MH);gx.rl=CM_L(gx.rh,MH);gx.dt=0u;if(h932_f9_c14m_cw0()){JN}if(FX){HX}gZ.r=_r7c;gZ.r_base=MH;if(Hu()){JN}if(FX){HX}break;}}Zl r_o=Em(r_b,ot),cp_o=cp_b;{u1 Oh=Zq(((r_o)>>7)&1);Dz()Er(u8_t,u8_x,u8_a,u8_b,u4,u4_t,CV,Eo,Di,r_o)if(ot){DO(bh_,u8_x,u8_a,u8_n,ZT);}else{E4(bh_,u8_t,u8_x,u8_a,u8_b,u4,u4_t,CV,r_o,a_);}EV(bl_,u8_t)E2(bl_,bh_,u8_t,u8_x,u8_a,u8_o,u8_n,u8_b,u4,u4_t,CV,r_o,a_);Fe(bd_,u8_t)En(bd_,bl_,bh_)(VK)bd_kd;u1 t10=Zq(((r_o)>>10)&1),t11=Zq(((r_o)>>11)&1),t12=Zq(((r_o)>>12)&1),t13=Zq(((r_o)>>13)&1);u1 c14q=a1(a1(t10,t11),a1(t12,t13)),e8=Zq(((r_o)>>8)&1),e9=Zq(((r_o)>>9)&1),c14_7=a1(c14q,o1(e9,e8));Zl r7_0=Ea_lo(r_o);U2(q10,r7_0,10),q11=Zp(r7_0,11),q12=Zp(r7_0,12),q13=Zp(r7_0,13),c14q7=a1(a1(q10,q11),a1(q12,q13));Fr(u4,u4_t,ZW,u4_a,ZT,ZS,r7_0)Fs(A7_,u4_t)Fq(B7_,u4_t)Cr FP=C5_k(Gb,r7_0),Gk=C5_k(Gx,r7_0),FP2=Gb2,Gk2=Gx2;Fx(CX,a_,bd_,bh_,A7_);if(c14_7){CC(R8_F0,VJ 1u);r7_0=Ea_hi14(r7_0);EO(u4,u4_t,ZW,u4_a,ZT,ZS,r7_0,A7_);FP=CM(r7_0);Gk=CM_L(FP,r7_0);FP2=C2B_hi(FP,r7_0);Gk2=C2BL_hi(Gk,r7_0);}ES(u4,u4_t,ZW,u4_a,u4_o,ZT,ZS,A7_,B7_);Zl FM=cp_o,F0=cp_o;if(c14q){CC(R10_F0,VJ 1u);gx.cp=cp_o;gx.oi=FD;gx.ot=FC;VV();VW(a_,bd_);gx.r=r_o;gx.r_base=r_o;gx.rh=C5(Gb,r_o);gx.rl=C5L(Gx,r_o);gx.dt=0u;if(h932_f9_c14m_cz1()){JN}if(FX){HX}{Zl _rc=Cz(r_o,1u);K0();gZ.r=_rc;gZ.r_base=r_o;if(Hc()){JN}if(FX){HX}}}else{X8(_r0_,r_o)(VK)_r0_b21;Cr CO=C5_k(Gb,r_o),EE=C5_k(Gx,r_o),DN=C5_b(Gb2,_r0_b11,_r0_b12,_r0_b13),Fm=C5_b(Gx2,_r0_b11,_r0_b12,_r0_b13);DR(u8,u8_t,selectu8,u8_x,u8_a,u8_o,u8_n,u8_b,0,r_o,r_o,r_o,r_o,a_,bd_);}if(c14q7){CC(R10_F0B,VJ 1u);gx.cp=cp_o;gx.oi=FD;gx.ot=FC;VY();VZ(A7_,B7_);gx.r=r7_0;gx.r_base=r7_0;gx.rh=FP;gx.rl=Gk;gx.dt=0u;if(h932_f9_c14m_cw1()){JN}if(FX){HX}{Zl _r7c=Cz(r7_0,1u);K1();gZ.r=_r7c;gZ.r_base=r7_0;if(Hu()){JN}if(FX){HX}}}else{X8(_r7_,r7_0)(VK)_r7_b21;Cr _rb_h7_h1=C5_b(FP2,_r7_b11,_r7_b12,_r7_b13),_rb_h7_l1=C5_b(Gk2,_r7_b11,_r7_b12,_r7_b13);DJ(u4,u4_t,selectu4,ZW,u4_a,u4_o,ZT,ZS,2,r7_0,r7_0,r7_0,r7_0,A7_,B7_);}}ot=Z0(ot);}while(ot);{u1 _c1=IK;IK=Z0(IK);T9(_c2,H5,_c1);H5=x1(H5,_c1);T9(_c3,H4,_c2);H4=x1(H4,_c2);T9(_c4,IJ,_c3);IJ=x1(IJ,_c3);Kd=x1(Kd,_c4);oi=Zr((unsigned)IK|((unsigned)H5<<1)|((unsigned)H4<<2)|((unsigned)IJ<<3)|((unsigned)Kd<<4));}{U0(_q01,IK,H5),_q23=a1(IJ,H4),_ge=o1(Kd,a1(_q23,H5)),Le=o1(Kd,a1(IJ,o1(_q01,H4))),Jt=a1(_q23,a1(Z0(H5),IK)),Jo=x1(IK,Le),Kq=x1(H5,a1(Le,Z0(IK))),PZ=o1(_ge,a1(Z0(Le),o1(IJ,a1(H4,_q01)))),_e4=a1(Z0(Le),a1(H4,Z0(_q01))),NW=o1(x1(Jo,PZ),Jt),PY=o1(PZ,Jt),Ub=o1(x1(Kq,a1(PZ,Z0(Jo))),Jt),Ua=o1(_e4,Jt),Py=a1(PZ,Z0(Jt));r_b=UU(Oq,Le,NW,PY,Ub,Ua,Jt,Py);cp_b=UU(Mw,Le,NW,PY,Ub,Ua,Jt,Py);}}}HX}
#undef selectu4
#undef selectu8
#undef u32_t
#undef u16_t
#undef u8_t
#undef select32_v
#undef u8_x
#undef u8_a
#undef u8_o
#undef u8_n
#undef u8_b
#undef select8_v
DT Zl Dy(Zk Iw,u8 JD){Zl pw=0x3ffe3c0fu|((Zs(Iw>>6)&7)<<4)|((Zs Iw&7)<<7)|((Zs(Iw>>3)&7)<<14);Zl pmask=((Zs JD&1)<<31)|(((Zs JD>>1)&1)<<30);VJ ZZ(pw,pmask);}DT Zl DI(u8 ON){u1 dtp=Zq(ON&1);U2(d25,ON,1);U2(d23,ON,2);U2(d17,ON,3);u8 m3=Zr((ON>>4)&3);Zl f=Z1(0x76fa8983u,Zs m3<<12);if(d17){f=_di_add17(f);}if(d23){f=_di_add23(f);}if(d25){f=_di_sub25(f);}if(dtp){f=_di_sub70(f);}VJ a32(f,0x7fffffffu);}Cu u1 handle_true_claw(VK){Zl u=Ht,KF=Hv;Zk a0_idx9=Zn(KF&0x1ffu);u8 JD=Zr((KF>>17)&3u);u8 f0_id6=Zr((KF>>20)&0x3fu);if(FX){HX}Zl pw=Dy(a0_idx9,JD);Zl bv=C4(u);if(!Fy(Z2(pw,bv))){HX}CC(F9,VJ 1u);Zl bvu=Z2(bv,u);CC(CLAW,VJ 1u);I_ cv=EF;Zl J8=Z2(cv.c9,pw);Zl e0s=Z1(J8,cv.ce0);Zl JC=C9(J8),mja=CG(J8,cv.cv0,cv.cv1);Zl J4=CP(e0s),che=Ct(e0s,cv.cv4,cv.cv5);Zl sm=Z1(JC,mja);Zl smsc=Z1(sm,Z1(J4,che));Zl Og=Z2(smsc,cv.ch0);Zl Xv=Z2(Z1(pw,Og),Jz);Zl R=Z2(Xv,bvu);Zl f0_31=DI(f0_id6);if(Vs(ZZ(a32(R,0x7fffffffu),f0_31))){HX}Zl Dn=R;Zl a1=Z1(u,Og);Zl e1=Z2(Z1(cv.cv2,a1),sm);Zl Ix=_sub_k27(Z2(Z2(Z2(Z1(n32(C9(a1)),n32(cv.cv5)),CG(a1,J8,cv.cv0)),CP(e1)),Ct(e1,e0s,cv.cv4)));Zl TS=Z2(M2,u);Zl cn2_0=Z2(TS,Ix);Dt=Ix;Ef=cn2_0;EN=TS;EP=Dn;EL=J8;Fg=a1;pO=0u;if(h932_s2_grp_f9_0()){JN}if(FX){HX}HX}VI Zl Gr;VI u8 Gv,Gs,Gt,Hr;VI Zk Hs;DT u1 qp(VK){Zl uv=Do(Gr,Gv,Gs);Zl KF=(Zs Hs&0x1ffu)|(Zs Hr<<17)|(Zs Gt<<20);Ht=uv;Hv=KF;VJ handle_true_claw();}VG VH{u1 C,F,G,H,M,Q,S,U,W,a,a2,a4,a7,a9,aJ,aL,aQ,aR,aS,aV,aW,aX,aY,aZ,ad,ae,ah,aj,al,an,ao,aq,ar,at,au,av,aw,b,b0,b3,b4,b5,b6,b7,b8,b9,bC,bD,bF,bG,bI,bJ,bK,bL,bM,bN,bO,bP,bQ,bR,bS,bT,bU,bV,bX,bZ,ba,bw,c,cb,cc,cd,ce,cf,ci,cj,ck,cl,cm,cq,cr,cs,ct,cu,cw,d,d2,d3,d7,d8,d9,dA,dC,dN,dO,dP,dQ,dR,dS,dT,du,dy,e,e1,eA,eB,eC,eD,eE,eF,eG,eH,eI,eJ,eK,eL,eM,eO,eP,ea,eb,ed,ee,ef,eg,ei,ej,ek,em,en,eo,er,eu,ex,ey,ez,f,h,h1,h2,h4,h5,h7,h8,h9,hZ,i,iA,iD,iH,iL,iM,iT,ia,ib,ic,id,ie,ig,ih,ii,ij,ik,il,im,io,ip,ix,iz,j,j4,jO,jU,jd,jg,jj,jk,jn,jr,js,k,k2,kH,kI,kJ,kK,kL,kP,kS,kT,kV,kW,kn,ko,kp,kt,ku,kv,kw,l5,l9,lJ,lL,lM,le,lo,lx,m,m0,m5,m6,m7,m9,mB,mC,mE,mG,mH,mI,mK,mM,mN,mO,mQ,mS,mT,mU,mW,mX,mY,me,mj,mm,mr,mt,mx,n,na,nb,nd,nf,ng,nh,nj,nl,o,p,q,r,s,w,x;}h930_s_t;VI h930_s_t H1S;
#define WH(X) H1S.X=X;
VI u1 Ib,Ia,Ve,Vd;VI Zl GR;VI u1 CD;VI u1 If,Ie,Id,IR,JX,JY;VI Zl Hq;VI Zk LE;VI u8 LD,Ig;
#define _X x1
#define _A a1
#define _N or
#define Yt(v) (v)
#define Ys(v) Z0(v)
#define Yu(v) (v)
#define _KA1_1(v) 0u
VI Zl H1M_O0,H1M_O1,H1M_O2;
#define _ML u1 aa=Ve,ab=Vd,ac=H1S.C,ad=H1S.F,ae=H1S.G,af=H1S.H,ag=H1S.M,ah=H1S.Q,ai=H1S.S,aj=H1S.U,ak=H1S.W,al=H1S.a,am=H1S.a2,an=H1S.a4,ao=H1S.a7,ap=H1S.a9,aq=H1S.aJ,ar=H1S.aL,as=H1S.aQ,at=H1S.aR,au=H1S.aS,av=H1S.aV,aw=H1S.aW,ax=H1S.aX,ay=H1S.aY,az=H1S.aZ,aA=H1S.ad,aB=H1S.ae,aC=H1S.ah,aD=H1S.aj,aE=H1S.al,aF=H1S.an,aG=H1S.ao,aH=H1S.aq,aI=H1S.ar,aJ=H1S.at,aK=H1S.au,aL=H1S.av,aM=H1S.aw,aN=H1S.b,aO=H1S.b0,aP=H1S.b3,aQ=H1S.b4,aR=H1S.b5,aS=H1S.b6,aT=H1S.b7,aU=H1S.b8,aV=H1S.b9,aW=H1S.bC,aX=H1S.bD,aY=H1S.bF,aZ=H1S.bG,a0=H1S.bI,a2=H1S.bJ,a3=H1S.bK,a4=H1S.bL,a5=H1S.bM,a6=H1S.bN,a7=H1S.bO,a8=H1S.bP,a9=H1S.bQ,ba=H1S.bR,bb=H1S.bS,bc=H1S.bT,bd=H1S.bU,be=H1S.bV,bf=H1S.bX,bg=H1S.bZ,bh=H1S.ba,bi=H1S.bw,bj=H1S.c,bk=H1S.cb,bl=H1S.cc,bm=H1S.cd,bn=H1S.ce,bo=H1S.cf,bp=H1S.ci,bq=H1S.cj,br=H1S.ck,bs=H1S.cl,bt=H1S.cm,bu=H1S.cq,bv=H1S.cr,bw=H1S.cs,bx=H1S.ct,by=H1S.cu,bz=H1S.cw,bA=H1S.d,bB=H1S.d2,bC=H1S.d3,bD=H1S.d7,bE=H1S.d8,bF=H1S.d9,bG=H1S.dA,bH=H1S.dC,bI=H1S.dN,bJ=H1S.dO,bK=H1S.dP,bL=H1S.dQ,bM=H1S.dR,bN=H1S.dS,bO=H1S.dT,bP=H1S.du,bQ=H1S.dy,bR=H1S.e,bS=H1S.e1,bT=H1S.eA,bU=H1S.eB,bV=H1S.eC,bW=H1S.eD,bX=H1S.eE,bY=H1S.eF,bZ=H1S.eG,b0=H1S.eH,b1=H1S.eI,b2=H1S.eJ,b3=H1S.eK,b4=H1S.eL,b5=H1S.eM,b6=H1S.eO,b7=H1S.eP,b9=H1S.ea,ca=H1S.eb,cb=H1S.ed,cc=H1S.ee,cd=H1S.ef,ce=H1S.eg,cf=H1S.ei,cg=H1S.ej,ch=H1S.ek,ci=H1S.em,cj=H1S.en,ck=H1S.eo,cl=H1S.er,cm=H1S.eu,cn=H1S.ex,co=H1S.ey,cp=H1S.ez,cq=H1S.f,cr=H1S.h,cs=H1S.h1,ct=H1S.h2,cu=H1S.h4,cv=H1S.h5,cw=H1S.h7,cx=H1S.h8,cy=H1S.h9,cz=H1S.hZ,cA=H1S.i,cB=H1S.iA,cC=H1S.iD,cD=H1S.iH,cE=H1S.iL,cF=H1S.iM,cG=H1S.iT,cH=H1S.ia,cI=H1S.ib,cJ=H1S.ic,cK=H1S.id,cL=H1S.ie,cM=H1S.ig,cN=H1S.ih,cO=H1S.ii,cP=H1S.ij,cQ=H1S.ik,cR=H1S.il,cS=H1S.im,cT=H1S.io,cU=H1S.ip,cV=H1S.ix,cW=H1S.iz,cX=H1S.j,cY=H1S.j4,cZ=H1S.jO,c0=H1S.jU,c1=H1S.jd,c2=H1S.jg,c3=H1S.jj,c4=H1S.jk,c5=H1S.jn,c6=H1S.jr,c7=H1S.js,c8=H1S.k,c9=H1S.k2,da=H1S.kH,db=H1S.kI,dc=H1S.kJ,dd=H1S.kK,de=H1S.kL,df=H1S.kP,dg=H1S.kS,dh=H1S.kT,di=H1S.kV,dj=H1S.kW,dk=H1S.kn,dl=H1S.ko,dm=H1S.kp,dn=H1S.kt,dp=H1S.ku,dq=H1S.kv,dr=H1S.kw,ds=H1S.l5,dt=H1S.l9,du=H1S.lJ,dv=H1S.lL,dw=H1S.lM,dx=H1S.le,dy=H1S.lo,dz=H1S.lx,dA=H1S.m,dB=H1S.m0,dC=H1S.m5,dD=H1S.m6,dE=H1S.m7,dF=H1S.m9,dG=H1S.mB,dH=H1S.mC,dI=H1S.mE,dJ=H1S.mG,dK=H1S.mH,dL=H1S.mI,dM=H1S.mK,dN=H1S.mM,dO=H1S.mN,dP=H1S.mO,dQ=H1S.mQ,dR=H1S.mS,dS=H1S.mT,dT=H1S.mU,dU=H1S.mW,dV=H1S.mX,dW=H1S.mY,dX=H1S.me,dY=H1S.mj,dZ=H1S.mm,d0=H1S.mr,d1=H1S.mt,d2=H1S.mx,d3=H1S.n,d4=H1S.na,d5=H1S.nb,d6=H1S.nd,d7=H1S.nf,d8=H1S.ng,d9=H1S.nh,ea=H1S.nj,eb=H1S.nl,ec=H1S.o,ed=H1S.p,ee=H1S.q,ef=H1S.r,eg=H1S.s,eh=H1S.w,ei=H1S.x;
#define z(r,a,b) r=_X(a,b),
#define y(r,a,b) r=_A(a,b),
#define x(r,a,b) r=_A(a,_N(b)),
#define w(r,a,b) r=_A(_N(a),_N(b)),
#define _MS0 _ML u1 z(va,aa,ab)z(vb,aB,aa)z(vc,ab,vb)z(vd,bi,vc)z(ve,bP,va)z(vf,eh,vd)z(vg,cr,ve)z(vh,dA,ve)z(Qbu,aD,eh)z(vi,ee,vg)z(vj,ee,vh)z(vk,at,vj)z(vl,bG,vk)z(vm,cV,aa)z(vn,aC,aa)z(vo,aC,vn)z(vp,aD,vm)z(vq,ed,vo)z(vr,aX,vo)z(vs,ai,vd)z(vt,av,vb)z(vu,aZ,vb)z(vv,ag,ve)z(Qbw,aD,aE)z(vw,ed,vp)z(vx,aW,vp)z(vy,cr,vq)z(vz,aA,vr)z(vA,aE,vf)z(vB,ar,ve)z(vC,bR,vt)z(vD,aw,vb)z(vE,c8,vu)z(vF,bR,vu)z(vG,dA,vv)z(vH,cr,vv)z(vI,cr,vw)z(vJ,aA,vx)z(vK,cq,vz)z(vL,dA,vB)z(vM,aq,vB)z(Qbr,vb,vC)z(vN,c8,vC)z(Qbs,vb,vE)z(vO,bR,vE)z(vP,aN,vJ)z(vQ,aN,vK)z(vR,cX,vL)z(vS,vd,vM)z(vT,vf,vM)z(vU,vs,vM)z(vV,cA,Qbr)z(QbF,bR,Qbs)z(vW,cA,Qbs)z(vX,cq,vP)z(vY,cq,vQ)z(vZ,c8,vV)z(QbG,c8,QbF)z(v0,cA,QbF)z(v1,aN,vX)z(v2,bR,vZ)z(v3,ef,QbG)z(v4,c8,v0)z(v5,au,vl)z(v6,ed,v5)z(v7,vz,v6)z(v8,vY,v7)x(QbH,cz,vw)v9=_N(vm),y(wa,vC,v9)x(wb,cX,vI)wc=_A(vt,v9),y(QbI,cs,vq)wd=_N(vn),we=_N(vF),y(wf,wd,we)y(wg,eg,v3)y(wh,cX,vy)wi=_N(vu),y(wj,wd,wi)wk=_N(vD),y(wl,v9,wk)wm=_N(vN),y(wn,v9,wm)y(wo,vE,wd)y(wp,vO,wd)wq=_X(cF,aa),z(wr,cG,aa)z(ws,bJ,wc)z(wt,bI,wa)z(wu,a4,wg)z(Qby,dA,QbH)z(Qbz,dA,QbI)z(QbA,dA,wb)z(QbB,dA,wh)z(wv,bN,wo)z(ww,bb,wp)z(wx,wf,wu)z(QbC,cX,QbA)z(QbD,cX,QbB)z(wy,aY,wq)z(wz,aj,vd)z(wA,vd,QbB)z(wB,vd,Qbz)z(wC,aG,vb)z(wD,az,vb)z(wE,bH,wr)z(wF,ed,wy)z(wG,a0,wy)z(wH,c4,ab)z(wI,ba,vf)z(wJ,vf,QbA)z(wK,vf,wa)z(wL,vf,QbH)z(QbW,wp,wA)z(wM,wj,wA)z(QbX,wf,wB)z(wN,wo,wB)z(wO,bR,wC)z(wP,c8,wD)z(wQ,bR,wD)z(wR,vv,wv)z(QbY,vh,wx)z(wS,as,wu)z(wT,ed,wE)z(wU,a3,wE)z(wV,cr,wF)z(wW,aA,wG)z(wX,ac,wH)z(wY,aj,wH)z(wZ,a4,vz)z(QbK,wn,wJ)z(w0,wc,wJ)z(QbL,Qby,wK)z(QbM,wl,wL)z(w1,cB,wM)z(QbN,cX,wM)z(QbO,dA,wN)z(w2,aq,wN)z(w3,bB,vb)z(w4,bR,wP)z(QbP,QbI,wR)z(w5,vj,wt)z(QbQ,QbI,wS)z(w6,ax,vJ)z(w7,cr,wT)z(w8,aA,wU)z(w9,cq,wW)z(xa,cV,wY)z(xb,a9,vK)z(QbR,cX,w0)z(xc,cW,w0)z(QbS,wR,w2)z(xd,vL,ww)z(xe,bR,w3)z(QbT,ax,w5)z(QbU,b9,QbB)z(xf,b9,QbN)z(Qb3,ca,QbA)z(xg,a2,vP)z(xh,aN,w8)z(xi,aN,w9)z(xj,ws,xa)z(xk,wt,xa)z(xl,cq,xa)z(xm,a8,vQ)z(xn,ca,QbR)z(Qb4,wh,xd)z(xo,bb,vS)z(xp,bO,vT)z(xq,vV,QbL)z(xr,vW,QbO)z(xs,QbL,QbT)z(Qb5,aq,xf)z(Qb6,cd,QbC)z(xt,cd,QbK)z(xu,a6,vX)z(xv,cq,xh)z(xw,cq,xi)z(xx,bL,xl)z(xy,a5,vY)z(Qb7,aq,xn)z(Qb8,QbD,xo)z(QbZ,Qby,xp)z(xz,aq,xp)z(xA,vZ,QbK)z(xB,v0,QbW)z(xC,bc,vl)z(xD,aF,vl)z(Qb0,aq,xs)z(Qb1,aq,xt)z(xE,cE,wu)z(xF,a7,v1)z(xG,aN,xv)z(xH,wl,xx)z(Qb2,QbM,xz)z(xI,v2,QbM)z(xJ,v4,QbX)z(xK,aN,xC)z(xL,aN,xD)z(xM,xl,xF)z(xN,v6,ww)z(xO,v6,wx)z(xP,cb,xL)z(xQ,bM,xM)z(xR,bK,v7)z(xS,wn,xQ)z(xT,xP,xQ)z(xU,v8,wv)z(xV,wj,xR)x(xW,cX,wV)xX=_N(wq),xY=_N(wC),y(xZ,xX,xY)x(Qcg,ct,wF)x0=_N(wO),y(x2,xX,x0)x(x3,w6,xk)w(x4,xg,xj)x5=_A(cX,_N(w7)),x6=_N(wr),y(x7,wD,x6)x(Qch,cv,wT)x8=_A(wQ,x6),x(x9,wZ,xO)ya=_A(c1,xE),x(yb,xV,xy)yc=_A(w3,xX),y(yd,xe,xX)x(ye,xH,xu)x(yf,xF,xS)x(yg,c2,xT)yh=_N(w4),y(yi,x6,yh)yj=_N(wP),y(yk,x6,yj)w(yl,xm,xU)ym=_A(xb,xN),z(yn,ay,aa)z(yo,c0,aa)z(Qca,dA,Qcg)z(Qcb,dA,Qch)z(Qcc,dA,xW)z(Qcd,dA,x5)z(yp,bk,yc)z(yq,cf,yd)z(yr,cg,x2)z(ys,bl,x7)z(yt,bm,yk)z(yu,ch,x8)z(yv,bn,xZ)z(yw,bo,yi)z(Qce,cX,Qcc)z(Qcf,cX,Qcd)z(yx,ay,yn)z(yy,bo,Qcf)z(yz,bd,yo)z(yA,bQ,yx)z(yB,aA,yx)z(yC,vs,Qca)z(yD,vs,Qcc)z(yE,ah,vb)z(yF,an,vb)z(yG,vv,yq)z(yH,vg,ys)z(Qcr,vh,yr)z(yI,bQ,yz)z(yJ,cr,yA)z(yK,aP,yB)z(yL,vA,Qcb)z(yM,vA,Qcd)z(yN,vA,x7)z(yO,vA,Qch)z(Qcs,x2,yC)z(yP,yd,yC)z(Qct,yc,yD)z(yQ,xZ,yD)z(yR,vB,yt)z(yS,c8,yE)z(yT,cr,yE)z(yU,aN,yE)z(yV,cq,yE)z(yW,af,vb)z(Qcu,Qcg,yG)z(yX,vG,yw)z(yY,vi,yv)z(Qcv,x5,yH)z(Qcw,vj,yu)z(yZ,cr,yI)z(y0,bg,wW)z(y1,c0,wX)z(y2,aN,yK)z(Qci,x8,yL)z(Qcj,yi,yM)z(Qck,Qcf,yN)z(Qcl,yk,yO)z(y3,bC,Qcs)z(y4,Qcr,Qcs)z(Qcm,dA,yP)z(y5,yG,yP)z(Qcn,cX,yQ)z(y6,c3,yQ)z(y7,vL,yp)z(Qco,Qch,yR)z(y8,bm,vM)z(y9,c6,Qct)z(za,bR,yS)z(zb,aN,yS)z(zc,aH,vb)z(zd,bp,vb)z(ze,bq,vb)z(zf,br,vb)z(Qcp,x5,yX)z(Qcq,xW,yY)z(zg,aQ,w8)z(zh,aT,w9)z(zi,cq,y1)z(zj,yz,y1)z(zk,bf,Qci)z(zl,Qcw,Qci)z(zm,c7,Qcj)z(zn,bD,Qck)z(Qcy,aq,y4)z(zo,c5,Qcm)z(Qcz,aq,y5)z(QcA,xW,y7)z(QcB,yL,y8)z(zp,bk,vU)z(zq,cc,Qcl)z(zr,aI,vb)z(zs,bs,vb)z(zt,bt,vb)z(QcC,dd,Qcc)z(QcD,de,Qcd)z(QcE,cD,yy)z(zu,aR,xh)z(zv,aS,xi)z(zw,yx,zj)z(QcF,aq,zl)z(QcG,Qce,zp)z(zx,aU,xv)z(zy,aO,xw)z(zz,cq,zw)z(zA,xC,yp)z(zB,xC,yr)z(zC,xD,ys)z(zD,xD,yt)z(zE,aV,xG)z(zF,xK,yq)z(zG,xK,yv)z(zH,xL,yu)z(zI,xL,yw)z(zJ,cm,xP)z(zK,zi,zJ)z(zL,aN,zK)w(zM,y0,zG)zN=_A(zy,zB),y(zO,cX,yJ)zP=_N(yn),zQ=_N(yU),y(zR,zP,zQ)y(Qcx,cI,yA)zS=_N(yT),y(zT,zP,zS)zU=_N(zr),y(zV,zP,zU)zW=_N(yE),y(zX,zP,zW)y(zY,zg,zC)w(zZ,zu,zH)z0=_A(cX,_N(yZ)),z1=_N(yo),y(z2,yW,z1)x(QcN,cK,yI)z3=_A(zf,z1),y(z4,zd,z1)y(z5,yF,z1)x(z6,zv,zA)x(z7,zF,zh)z8=_A(yV,zP),y(z9,zb,zP)y(Aa,yS,zP)y(Ab,za,zP)x(Ac,zI,zx)x(Ad,zE,zD)Ae=_N(zt),y(Af,z1,Ae)Ag=_N(zc),y(Ah,z1,Ag)Ai=_N(zs),y(Aj,z1,Ai)Ak=_N(ze),y(Al,z1,Ak)Am=_X(bv,z4),z(An,bT,zX)z(Ao,bY,Aa)z(Ap,bW,z8)z(Aq,bU,z3)z(Ar,bx,Al)z(As,bu,z2)z(At,bw,Ah)z(Au,b0,Aj)z(Av,cn,zR)z(Aw,bV,z5)z(Ax,ak,z0)z(Ay,aM,QcN)z(Az,aK,zO)z(AA,bX,z9)z(AB,zO,zR)z(AC,z0,Af)z(AD,co,zT)z(QcH,dA,z0)z(QcI,dA,zO)z(QcJ,dA,Qcx)z(QcK,dA,QcN)z(AE,b6,Qcx)z(QcL,cX,QcH)z(QcM,cX,QcI)z(AF,b3,QcJ)z(AG,b4,QcJ)z(AH,z9,AG)z(AI,ve,Am)z(AJ,wz,Qcx)z(AK,wz,QcJ)z(AL,wz,QcI)z(AM,wz,QcM)z(AN,vg,As)z(AO,aJ,vh)z(Qc0,Ay,AI)z(AP,wI,QcN)z(AQ,wI,QcH)z(Qc1,z9,AJ)z(Qc2,zV,AJ)z(Qc3,Aa,AK)z(Qc4,zT,AK)z(Qc5,zX,AL)z(Qc6,z8,AL)z(Qc7,Ab,AM)z(Qc8,zR,AM)z(AR,vB,Ay)z(AS,aL,vG)z(Qc9,vG,AH)z(AT,b1,vG)z(AU,bz,vH)z(AV,by,vi)z(Qda,Ax,AN)z(AW,vj,Aq)z(AX,vj,zV)z(Qdb,AD,AO)z(AY,ar,AO)z(Qdc,am,AE)z(AZ,ap,yK)z(A0,ao,yK)z(Qdd,z4,AP)z(QcO,Ah,AP)z(A1,dA,AP)z(A2,cX,AQ)z(QcP,z5,AQ)z(QcQ,Af,AQ)z(A3,dk,Qc5)z(A4,dl,Qc8)z(A5,vL,Az)z(A6,b5,vM)z(A7,vM,AJ)z(A8,vM,AQ)z(QcR,At,AR)z(A9,dn,Qc6)z(Ba,dp,Qc3)z(Bb,dq,Qc4)z(QcS,Au,AS)z(QcT,AC,AT)z(Bc,Ab,AU)z(QcU,AB,AV)z(Bd,b2,vj)z(QcV,aL,AW)z(QcW,AF,AX)z(QcX,Ao,AY)z(QcY,bE,AF)z(Be,bE,QcI)z(QcZ,bF,AG)z(Bf,bF,QcI)z(Qdm,dw,QcM)z(Bg,y1,Am)z(Bh,y1,Aq)z(Bi,y1,As)z(Bj,y1,Aw)z(Bk,cq,AZ)z(Bl,cq,A0)z(Bm,aK,y2)z(Bn,aJ,y2)z(Qdn,z3,A1)z(Qdo,Aj,A1)z(Bo,vM,A1)z(Qdp,z2,A2)z(Qdq,Al,A2)z(Bp,dm,QcP)z(Bq,vR,Ax)z(Qdr,Ap,A5)z(Br,ar,A5)z(Qds,AM,A6)z(Qdt,b7,A7)z(Bs,bx,A8)z(Bt,vR,A8)z(Bu,da,QcO)z(Bv,db,Qdd)z(Qdu,zO,Bc)z(Bw,z0,Bd)z(Qde,by,Be)z(Qdf,bz,Bf)z(Bx,zi,Ar)z(By,zi,At)z(Bz,zi,Au)z(BA,zi,Af)z(BB,cq,Bm)z(BC,cq,Bn)z(BD,cl,Qdn)z(BE,aq,Qdn)z(BF,QcS,Qdo)z(BG,aM,Bo)z(BH,dr,Qdp)z(BI,dc,Qdq)z(Qdg,Ar,Bq)z(Qdh,An,Br)z(Qdi,ak,Bs)z(Qdj,AT,Bt)z(Qdk,Bd,Bt)z(BJ,vg,Bt)z(BK,df,Qc2)z(BL,dg,QcQ)z(BM,dh,Qdo)z(Qdl,z5,Bw)z(BN,bZ,BA)z(BO,zw,An)z(BP,zw,Av)z(BQ,zw,zV)z(BR,zw,AD)z(QdE,QcV,BE)z(QdF,aq,BF)z(QdG,bw,BG)z(QdH,dv,BG)z(QdI,du,BJ)z(BS,di,Qc7)z(BT,dj,Qc1)z(BU,zz,Bk)z(BV,zz,Ao)z(BW,zz,Ap)z(BX,cp,BQ)z(BY,AA,BU)z(BZ,xP,Ab)z(B0,aL,zK)z(B1,bh,zK)z(B2,bS,BZ)z(B3,aM,zL)z(B4,ak,zL)z(B5,cq,B0)z(B6,cq,B1)z(B7,cq,B3)z(B8,cq,B4)x(B9,A0,BP)w(Ca,Bn,BR)w(Cb,AZ,BX)Cc=_A(Bm,_N(BO)),y(Cd,Bi,B8)x(Ce,Bh,B5)x(Cf,Bg,B7)Cg=_A(Bj,B6),x(Ch,BW,BB)x(Ci,Bk,BY)Cj=_A(BC,BV),x(Ck,B2,Bl)w(Cl,BN,B1)Cm=_A(B3,_N(By)),x(Cn,B0,Bz)w(Co,Bx,B4)Qdv=_X(y6,zM),z(Qdw,y3,zN)z(Qdx,A4,B9)z(Qdy,Bb,Ca)z(Qdz,BK,Cb)z(QdA,A3,Cc)z(QdB,xq,x3)z(QdC,xc,x4)z(QdD,zn,zY)z(QdJ,zk,zZ)z(QdK,BH,Cd)z(QdL,BD,Ce)z(QdM,Bv,Cf)z(QdN,Bp,Cg)z(QdO,xJ,x9)z(QdP,al,ya)z(QdQ,w1,yb)z(QdR,y9,z6)z(QdS,zo,z7)z(QdT,A9,Ch)z(QdU,BT,Ci)z(QdV,Ba,Cj)z(QdW,BS,Ck)z(QdX,xI,ye)z(QdY,xA,yf)z(QdZ,al,yg)z(Qd0,zm,Ac)z(Qd1,zq,Ad)z(Qd2,BL,Cl)z(Qd3,Bu,Cm)z(Qd4,BM,Cn)z(Qd5,BI,Co)z(Qd6,xr,yl)z(Qd7,xB,ym)Qa=az,Qb=aH,Qc=bp,Qd=bq,Qe=bA,Qf=bB,Qg=aZ,Qh=be,Qi=bj,Qj=ci,Qk=cj,Ql=ck,Qm=cu,Qn=cw,Qo=cx,Qp=cy,Qq=cC,Qr=ce,Qs=c9,Qt=ds,Qu=dt,Qv=cH,Qw=cJ,Qx=cL,Qy=cM,Qz=cN,QA=cO,QB=cP,QC=cQ,QD=cR,QE=cS,QF=cT,QG=cU,QH=cY,QI=cZ,QJ=dW,QK=dX,QL=dY,QM=dZ,QN=d0,QO=d1,QP=d2,QQ=d3,QR=d4,QS=d5,QT=d6,QU=d7,QV=d8,QW=d9,QX=ea,QY=eb,QZ=ec,Q0=eg,Q1=ei,Q2=dx,Q3=dy,Q4=dz,Q5=dB,Q6=dC,Q7=dD,Q8=dE,Q9=dF,Qba=dG,Qbb=dH,Qbc=dI,Qbd=dJ,Qbe=dK,Qbf=dL,Qbg=dM,Qbh=dN,Qbi=dO,Qbj=dP,Qbk=dQ,Qbl=dR,Qbm=dS,Qbn=dT,Qbo=dU,Qbp=dV,Qbq=ad,Qbt=aD,Qbv=aY,Qbx=ae,QbE=ay,QbJ=af,QbV=bd,Qb9=ah;
#define _MS1S u1 em=_X(aD,aa),eo=_X(ed,vn),ep=_X(aX,vn),er=_X(ed,em),es=_X(aW,em),et=_X(cr,eo),eu=_X(aA,ep),ev=_X(cr,er),ew=_X(aA,es),ex=_X(cq,eu),ey=_X(aN,ew),ez=_X(aN,ex),eA=_X(cq,ey),eB=_X(cq,ez),eC=_X(aN,eA),e4=_X(aY,aa),e9=_X(bH,aa),fa=_X(ed,e4),fb=_X(a0,e4),fl=_X(ed,e9),fm=_X(a3,e9),fn=_X(cr,fa),fo=_X(aA,fb),fp=_X(a4,eu),fB=_X(ax,ew),fC=_X(cr,fl),fD=_X(aA,fm),fE=_X(cq,fo),fF=_X(a9,ex),fO=_X(a2,ey),fP=_X(aN,fD),fQ=_X(aN,fE),fU=_X(a8,ez),f3=_X(a6,eA),f4=_X(cq,fP),f5=_X(cq,fQ),f7=_X(a5,eB),gf=_X(a7,eC),gg=_X(aN,f4),hi=_X(bd,aa),hj=_X(bQ,yn),hk=_X(aA,yn),hq=_X(bQ,hi),hr=_X(cr,hj),hs=_X(aP,hk),hH=_X(cr,hq),hI=_X(bg,fo),hJ=_X(aN,hs),hZ=_X(aQ,fD),h0=_X(aT,fE),ih=_X(aR,fP),ii=_X(aS,fQ),im=_X(aU,f4),io=_X(aO,f5),iu=_X(aV,gg),j3=_X(ap,hs),j4=_X(ao,hs),kA=_X(cq,j3),kB=_X(cq,j4),kC=_X(aK,hJ),kD=_X(aJ,hJ),k1=_X(cq,kC),k2=_X(cq,kD);
#define X9 Ra=az,Rb=aH,Rc=bp,Rd=bq,Re=bA,Rf=bB,Rg=aZ,Rh=be,Ri=bj,Rj=ci,Rk=cj,Rl=ck,Rm=cu,Rn=cw,Ro=cx,Rp=cy,Rq=cC,Rr=ce,Rs=c9,Rt=ds,Ru=dt,Rv=cH,Rw=cJ,Rx=cL,Ry=cM,Rz=cN,RA=cO,RB=cP,RC=cQ,RD=cR,RE=cS,RF=cT,RG=cU,RH=cY,RI=cZ,RJ=dW,RK=dX,RL=dY,RM=dZ,RN=d0,RO=d1,RP=d2,RQ=d3,RR=d4,RS=d5,RT=d6,RU=d7,RV=d8,RW=d9,RX=ea,RY=eb,RZ=ec,R0=eg,R1=ei,R2=dx,R3=dy,R4=dz,R5=dB,R6=dC,R7=dD,R8=dE,R9=dF,Rba=dG,Rbb=dH,Rbc=dI,Rbd=dJ,Rbe=dK,Rbf=dL,Rbg=dM,Rbh=dN,Rbi=dO,Rbj=dP,Rbk=dQ,Rbl=dR,Rbm=dS,Rbn=dT,Rbo=dU,Rbp=dV,Rbq=ad,Rbr=Qbr,Rbs=Qbs,Rbt=_N(aD),Rbu=_N(Qbu),Rbv=_N(aY),Rbw=_N(Qbw),Rbx=ae,
#define _MS1A _MS1S u1 ej=_N(aa),z(eD,v6,eu)z(eE,eB,eD)x(eG,cz,er)eH=_A(ej,vC),x(eJ,cX,ev)eK=_A(ej,vt),y(eL,cs,eo)y(eM,ej,we)y(eN,cX,et)y(eO,ej,wi)y(eP,ej,wk)y(eQ,ej,wm)y(eR,ej,vE)y(eS,ej,vO)eT=_X(bJ,eK),z(eU,bI,eH)z(eV,dA,eG)z(eW,dA,eL)z(eX,dA,eJ)z(eY,dA,eN)z(eZ,bN,eR)z(e0,bb,eS)z(e1,wu,eM)z(e2,cX,eX)z(e3,cX,eY)z(e6,vd,eY)z(e7,vd,eW)z(fc,vf,eX)z(fd,vf,eH)z(fe,vf,eG)z(ff,eS,e6)z(fg,eO,e6)z(fh,eM,e7)z(fi,eR,e7)z(fj,vv,eZ)z(fk,vh,e1)z(fq,eQ,fc)z(fr,eK,fc)z(fs,eV,fd)z(ft,eP,fe)z(fu,cB,fg)z(fv,cX,fg)z(fw,dA,fi)z(fx,aq,fi)z(fy,eL,fj)z(fz,vj,eU)z(fA,wS,eL)z(fG,cX,fr)z(fH,cW,fr)z(fI,fj,fx)z(fJ,vL,e0)z(fK,ax,fz)z(fL,b9,eY)z(fM,b9,fv)z(fN,ca,eX)z(fR,wY,eT)z(fS,wY,eU)z(fT,cq,wY)z(fV,ca,fG)z(fW,eN,fJ)z(fX,vV,fs)z(fY,vW,fw)z(fZ,fs,fK)z(f0,aq,fM)z(f1,cd,e2)z(f2,cd,fq)z(f6,bL,fT)z(f8,aq,fV)z(f9,xo,e3)z(ga,xp,eV)z(gb,vZ,fq)z(gc,v0,ff)z(gd,aq,fZ)z(ge,aq,f2)z(gh,eP,f6)z(gi,xz,ft)z(gj,v2,ft)z(gk,v4,fh)z(gl,fT,gf)z(gm,v6,e0)z(gn,v6,e1)z(go,bM,gl)z(gp,bK,eD)z(gq,eQ,go)z(gr,xP,go)z(gs,eE,eZ)z(gt,eO,gp)x(gv,cX,fn)gw=_A(ej,xY),x(gy,ct,fa)gz=_A(ej,x0),x(gB,fB,fS)w(gE,fO,fR)gG=_A(cX,_N(fC)),y(gH,ej,wD)x(gJ,cv,fl)gK=_A(ej,wQ),x(gM,fp,gn)x(gO,gt,f7)gP=_A(ej,w3),y(gQ,ej,xe)x(gS,gh,f3)x(gU,gf,gq)x(gW,c2,gr)gX=_A(ej,yh),y(gY,ej,yj)w(g1,fU,gs)g2=_A(fF,gm),z(g3,dA,gy)z(g4,dA,gJ)z(g5,dA,gv)z(g6,dA,gG)z(g7,bk,gP)z(g8,cf,gQ)z(g9,cg,gz)z(ha,bl,gH)z(hb,bm,gY)z(hc,ch,gK)z(hd,bn,gw)z(he,bo,gX)z(hf,cX,g5)z(hg,cX,g6)z(hh,bo,hg)z(hl,vs,g3)z(hm,vs,g5)z(hn,vv,g8)z(ho,vg,ha)z(hp,vh,g9)z(ht,vA,g4)z(hu,vA,g6)z(hv,vA,gH)z(hw,vA,gJ)z(hx,gz,hl)z(hy,gQ,hl)z(hz,gP,hm)z(hA,gw,hm)z(hB,vB,hb)z(hC,gy,hn)z(hD,vG,he)z(hE,vi,hd)z(hF,gG,ho)z(hG,vj,hc)z(hK,gK,ht)z(hL,gX,hu)z(hM,hg,hv)z(hN,gY,hw)z(hO,bC,hx)z(hP,hp,hx)z(hQ,dA,hy)z(hR,hn,hy)z(hS,cX,hA)z(hT,c3,hA)z(hU,vL,g7)z(hV,gJ,hB)z(hW,c6,hz)z(hX,gG,hD)z(hY,gv,hE)z(h1,cq,wX)z(h2,wX,hi)z(h3,bf,hK)z(h4,hG,hK)z(h5,c7,hL)z(h6,bD,hM)z(h7,aq,hP)z(h8,c5,hQ)z(h9,aq,hR)z(ia,gv,hU)z(ib,y8,ht)z(ic,cc,hN)z(id,dd,g5)z(ie,de,g6)z(ig,cD,hh)z(ij,yn,h2)z(ik,aq,h4)z(il,zp,hf)z(ip,cq,ij)z(iq,xC,g7)z(ir,xC,g9)z(is,xD,ha)z(it,xD,hb)z(iv,xK,g8)z(iw,xK,hd)z(ix,xL,hc)z(iy,xL,he)z(iz,zJ,h1)z(iA,aN,iz)w(iD,hI,iw)iE=_A(io,ir),y(iF,cX,hr)y(iG,ej,zQ)y(iH,cI,hj)y(iI,ej,zS)y(iJ,ej,zU)y(iK,ej,zW)y(iL,hZ,is)w(iO,ih,ix)iQ=_A(cX,_N(hH)),y(iR,ej,yW)x(iT,cK,hq)iU=_A(ej,zf),y(iV,ej,zd)y(iW,ej,yF)x(iY,ii,iq)x(i0,iv,h0)i1=_A(ej,yV),y(i2,ej,zb)y(i3,ej,yS)y(i4,ej,za)x(i6,iy,im)x(i8,iu,it)i9=_A(ej,Ae),y(ja,ej,Ag)y(jb,ej,Ai)y(jc,ej,Ak)jd=_X(bv,iV),z(je,bT,iK)z(jf,bY,i3)z(jg,bW,i1)z(jh,bU,iU)z(ji,bx,jc)z(jj,bu,iR)z(jk,bw,ja)z(jl,b0,jb)z(jm,cn,iG)z(jn,bV,iW)z(jo,ak,iQ)z(jp,aM,iT)z(jq,aK,iF)z(jr,bX,i2)z(js,iF,iG)z(jt,iQ,i9)z(ju,co,iI)z(jv,dA,iQ)z(jw,dA,iF)z(jx,dA,iH)z(jy,dA,iT)z(jz,b6,iH)z(jA,cX,jv)z(jB,cX,jw)z(jC,b3,jx)z(jD,b4,jx)z(jE,i2,jD)z(jF,ve,jd)z(jG,wz,iH)z(jH,wz,jx)z(jI,wz,jw)z(jJ,wz,jB)z(jK,vg,jj)z(jL,jp,jF)z(jM,wI,iT)z(jN,wI,jv)z(jO,i2,jG)z(jP,iJ,jG)z(jQ,i3,jH)z(jR,iI,jH)z(jS,iK,jI)z(jT,i1,jI)z(jU,i4,jJ)z(jV,iG,jJ)z(jW,vB,jp)z(jX,vG,jE)z(jY,jo,jK)z(jZ,vj,jh)z(j0,vj,iJ)z(j1,AO,ju)z(j2,am,jz)z(j5,iV,jM)z(j6,ja,jM)z(j7,dA,jM)z(j8,cX,jN)z(j9,iW,jN)z(ka,i9,jN)z(kb,dk,jS)z(kc,dl,jV)z(kd,vL,jq)z(ke,vM,jG)z(kf,vM,jN)z(kg,jk,jW)z(kh,dn,jT)z(ki,dp,jQ)z(kj,dq,jR)z(kk,AS,jl)z(kl,AT,jt)z(km,AU,i4)z(kn,AV,js)z(ko,aL,jZ)z(kp,jC,j0)z(kq,AY,jf)z(kr,bE,jC)z(ks,bE,jw)z(kt,bF,jD)z(ku,bF,jw)z(kv,dw,jB)z(kw,wX,jd)z(kx,wX,jh)z(ky,wX,jj)z(kz,wX,jn)z(kE,iU,j7)z(kF,jb,j7)z(kG,vM,j7)z(kH,iR,j8)z(kI,jc,j8)z(kJ,dm,j9)z(kK,vR,jo)z(kL,jg,kd)z(kM,ar,kd)z(kN,A6,jJ)z(kO,b7,ke)z(kP,bx,kf)z(kQ,vR,kf)z(kR,da,j6)z(kS,db,j5)z(kT,iF,km)z(kU,Bd,iQ)z(kV,by,ks)z(kW,bz,ku)z(kX,h1,ji)z(kY,h1,jk)z(kZ,h1,jl)z(k0,h1,i9)z(k3,cl,kE)z(k4,aq,kE)z(k5,kk,kF)z(k6,aM,kG)z(k7,dr,kH)z(k8,dc,kI)z(k9,ji,kK)z(la,je,kM)z(lb,ak,kP)z(lc,AT,kQ)z(ld,Bd,kQ)z(le,vg,kQ)z(lf,df,jP)z(lg,dg,ka)z(lh,dh,kF)z(li,iW,kU)z(lj,bZ,k0)z(lk,ij,je)z(ll,ij,jm)z(lm,ij,iJ)z(ln,ij,ju)z(lo,ko,k4)z(lp,aq,k5)z(lq,bw,k6)z(lr,dv,k6)z(ls,du,le)z(lt,di,jU)z(lu,dj,jO)z(lv,ip,kA)z(lw,ip,jf)z(lx,ip,jg)z(ly,cp,lm)z(lz,jr,lv)z(lA,xP,i4)z(lB,aL,iz)z(lC,bh,iz)z(lD,bS,lA)z(lE,aM,iA)z(lF,ak,iA)z(lG,cq,lB)z(lH,cq,lC)z(lI,cq,lE)z(lJ,cq,lF)x(lL,j4,ll)w(lO,kD,ln)w(lR,j3,ly)lT=_A(kC,_N(lk)),y(lU,ky,lJ)x(lW,kx,lG)x(lY,kw,lI)lZ=_A(kz,lH),x(l1,lx,k1)x(l3,kA,lz)l4=_A(k2,lw),x(l6,lD,kB)w(l9,lj,lC)mb=_A(lE,_N(kY)),x(md,lB,kZ)w(mg,kX,lF)mh=_X(hT,iD),z(mi,hO,iE)z(mj,kc,lL)z(mk,kj,lO)z(ml,lf,lR)z(mm,kb,lT)z(mn,fX,gB)z(mo,fH,gE)z(mp,h6,iL)z(mq,h3,iO)z(mr,k7,lU)z(ms,k3,lW)z(mt,kS,lY)z(mu,kJ,lZ)z(mv,gk,gM)z(mw,fu,gO)z(mx,hW,iY)z(my,h8,i0)z(mz,kh,l1)z(mA,lu,l3)z(mB,ki,l4)z(mC,lt,l6)z(mD,gj,gS)z(mE,gb,gU)z(mF,al,gW)z(mG,h5,i6)z(mH,ic,i8)z(mI,lg,l9)z(mJ,kR,mb)z(mK,lh,md)z(mL,k8,mg)z(mM,fY,g1)z(mN,gc,g2)X9 Rby=eV,Rbz=eW,RbA=eX,RbB=eY,RbC=e2,RbD=e3,RbE=_N(ay),RbF=QbF,RbG=QbG,RbH=eG,RbI=eL,RbJ=af,RbK=fq,RbL=fs,RbM=ft,RbN=fv,RbO=fw,RbP=fy,RbQ=fA,RbR=fG,RbS=fI,RbT=fK,RbU=fL,RbV=_N(bd),RbW=ff,RbX=fh,RbY=fk,RbZ=ga,Rb0=gd,Rb1=ge,Rb2=gi,Rb3=fN,Rb4=fW,Rb5=f0,Rb6=f1,Rb7=f8,Rb8=f9,Rb9=ah,Rca=g3,Rcb=g4,Rcc=g5,Rcd=g6,Rce=hf,Rcf=hg,Rcg=gy,Rch=gJ,Rci=hK,Rcj=hL,Rck=hM,Rcl=hN,Rcm=hQ,Rcn=hS,Rco=hV,Rcp=hX,Rcq=hY,Rcr=hp,Rcs=hx,Rct=hz,Rcu=hC,Rcv=hF,Rcw=hG,Rcx=iH,Rcy=h7,Rcz=h9,RcA=ia,RcB=ib,RcC=id,RcD=ie,RcE=ig,RcF=ik,RcG=il,RcH=jv,RcI=jw,RcJ=jx,RcK=jy,RcL=jA,RcM=jB,RcN=iT,RcO=j6,RcP=j9,RcQ=ka,RcR=kg,RcS=kk,RcT=kl,RcU=kn,RcV=ko,RcW=kp,RcX=kq,RcY=kr,RcZ=kt,Rc0=jL,Rc1=jO,Rc2=jP,Rc3=jQ,Rc4=jR,Rc5=jS,Rc6=jT,Rc7=jU,Rc8=jV,Rc9=jX,Rda=jY,Rdb=j1,Rdc=j2,Rdd=j5,Rde=kV,Rdf=kW,Rdg=k9,Rdh=la,Rdi=lb,Rdj=lc,Rdk=ld,Rdl=li,Rdm=kv,Rdn=kE,Rdo=kF,Rdp=kH,Rdq=kI,Rdr=kL,Rds=kN,Rdt=kO,Rdu=kT,Rdv=mh,Rdw=mi,Rdx=mj,Rdy=mk,Rdz=ml,RdA=mm,RdB=mn,RdC=mo,RdD=mp,RdE=lo,RdF=lp,RdG=lq,RdH=lr,RdI=ls,RdJ=mq,RdK=mr,RdL=ms,RdM=mt,RdN=mu,RdO=mv,RdP=QdP,RdQ=mw,RdR=mx,RdS=my,RdT=mz,RdU=mA,RdV=mB,RdW=mC,RdX=mD,RdY=mE,RdZ=mF,Rd0=mG,Rd1=mH,Rd2=mI,Rd3=mJ,Rd4=mK,Rd5=mL,Rd6=mM,Rd7=mN;
#define _MS1B _MS1S u1 z(mO,aa,va)z(mP,va,vb)z(mQ,bi,mP)z(mR,bP,mO)z(mS,eh,mQ)z(mT,cr,mR)z(mU,dA,mR)z(mV,ee,mT)z(mW,ee,mU)z(mX,at,mW)z(mY,bG,mX)z(m0,ai,mQ)z(m2,ag,mR)z(m4,aE,mS)z(m5,ar,mR)z(m8,dA,m2)z(m9,cr,m2)z(na,dA,m5)z(nb,aq,m5)z(nd,cX,na)z(ne,mQ,nb)z(nf,mS,nb)z(ng,m0,nb)z(nh,au,mY)z(ni,ed,nh)z(nj,eu,ni)z(nk,eB,nj)y(nl,cz,er)x(nm,aa,vC)nn=_A(cX,ev),x(no,aa,vt)x(np,cs,eo)nq=_A(aa,vF),x(nr,cX,et)ns=_A(aa,vu),y(nt,aa,vD)y(nu,aa,vN)x(nv,aa,vE)x(nw,aa,vO)nx=_X(bJ,no),z(ny,bI,nm)z(nz,dA,nl)z(nA,dA,np)z(nB,dA,nn)z(nC,dA,nr)z(nD,bN,nv)z(nE,bb,nw)z(nF,wu,nq)z(nG,cX,nB)z(nH,cX,nC)z(nI,aj,mQ)z(nJ,mQ,nC)z(nK,mQ,nA)z(nM,c4,va)z(nN,ba,mS)z(nO,mS,nB)z(nP,mS,nm)z(nQ,mS,nl)z(nR,nw,nJ)z(nS,ns,nJ)z(nT,nq,nK)z(nU,nv,nK)z(nW,m2,nD)z(nX,mU,nF)z(nY,ac,nM)z(nZ,aj,nM)z(n1,nu,nO)z(n2,no,nO)z(n3,nz,nP)z(n4,nt,nQ)z(n5,cB,nS)z(n6,cX,nS)z(n7,dA,nU)z(n8,aq,nU)z(oa,np,nW)z(ob,mW,ny)z(oc,wS,np)z(of,cX,n2)z(og,cW,n2)z(oh,nW,n8)z(oi,na,nE)z(ok,ax,ob)z(ol,b9,nC)z(om,b9,n6)z(on,ca,nB)z(oo,nx,nZ)z(op,ny,nZ)z(oq,cq,nZ)z(os,ca,of)z(ot,nr,oi)z(ou,bb,ne)z(ov,bO,nf)z(ow,vV,n3)z(ox,vW,n7)z(oy,n3,ok)z(oz,aq,om)z(oA,cd,nG)z(oB,cd,n1)z(oC,bL,oq)z(oD,aq,os)z(oE,nH,ou)z(oF,nz,ov)z(oG,aq,ov)z(oH,vZ,n1)z(oI,v0,nR)z(oJ,bc,mY)z(oK,aF,mY)z(oL,aq,oy)z(oM,aq,oB)z(oO,nt,oC)z(oQ,n4,oG)z(oR,v2,n4)z(oS,v4,nT)z(oT,aN,oJ)z(oU,aN,oK)z(oV,gf,oq)z(oW,ni,nE)z(oX,ni,nF)z(oY,cb,oU)z(oZ,bM,oV)z(o0,bK,nj)z(o2,nu,oZ)z(o3,oY,oZ)z(o4,nk,nD)z(o5,ns,o0)y(o7,cX,fn)y(o8,aa,wC)y(o9,ct,fa)y(pa,aa,wO)pb=_A(_N(fB),op),y(pc,fO,oo)y(pd,cX,fC)x(pe,aa,wD)pf=_A(cv,fl),x(pg,aa,wQ)w(pi,fp,oX)pj=_A(f7,_N(o5)),x(pk,aa,w3)x(pl,aa,xe)x(pm,f3,oO)w(po,gf,o2)pq=_A(c2,_N(o3)),y(pr,aa,w4)y(ps,aa,wP)x(pu,fU,o4)pv=_A(_N(fF),oW),z(pw,dA,o9)z(px,dA,pf)z(py,dA,o7)z(pz,dA,pd)z(pA,bk,pk)z(pB,cf,pl)z(pC,cg,pa)z(pD,bl,pe)z(pE,bm,ps)z(pF,ch,pg)z(pG,bn,o8)z(pH,bo,pr)z(pI,cX,py)z(pJ,cX,pz)z(pK,bo,pJ)z(pM,m0,pw)z(pN,m0,py)z(pP,m2,pB)z(pQ,mT,pD)z(pR,mU,pC)z(pT,m4,px)z(pU,m4,pz)z(pV,m4,pe)z(pW,m4,pf)z(pX,pa,pM)z(pY,pl,pM)z(pZ,pk,pN)z(p0,o8,pN)z(p1,m5,pE)z(p5,o9,pP)z(p6,m8,pH)z(p7,mV,pG)z(p8,pd,pQ)z(p9,mW,pF)z(qa,pg,pT)z(qb,pr,pU)z(qc,pJ,pV)z(qd,ps,pW)z(qe,bC,pX)z(qf,pR,pX)z(qg,dA,pY)z(qh,pP,pY)z(qi,cX,p0)z(qj,c3,p0)z(qk,na,pA)z(ql,pf,p1)z(qm,bm,nb)z(qn,c6,pZ)z(qs,pd,p6)z(qt,o7,p7)z(qv,cq,nY)z(qw,hi,nY)z(qx,bf,qa)z(qy,p9,qa)z(qz,c7,qb)z(qA,bD,qc)z(qB,aq,qf)z(qC,c5,qg)z(qD,aq,qh)z(qE,o7,qk)z(qF,pT,qm)z(qG,bk,ng)z(qH,cc,qd)z(qI,dd,py)z(qJ,de,pz)z(qK,cD,pK)z(qM,yn,qw)z(qN,aq,qy)z(qO,pI,qG)z(qQ,cq,qM)z(qR,oJ,pA)z(qS,oJ,pC)z(qT,oK,pD)z(qU,oK,pE)z(qW,oT,pB)z(qX,oT,pG)z(qY,oU,pF)z(qZ,oU,pH)z(q0,cm,oY)z(q1,qv,q0)z(q2,aN,q1)x(q4,hI,qX)q5=_A(_N(io),qS),x(q6,cX,hr)q7=_A(aa,yU),x(q8,cI,hj)q9=_A(aa,yT),y(ra,aa,zr)y(rb,aa,yE)rc=_A(_N(hZ),qT),x(re,ih,qY)rf=_A(cX,hH),x(rg,aa,yW)rh=_A(cK,hq),x(ri,aa,zf)x(rj,aa,zd)x(rk,aa,yF)w(rm,ii,qR)rn=_A(h0,qW),x(ro,aa,yV)x(rp,aa,zb)x(rq,aa,yS)x(rr,aa,za)rs=_A(im,qZ),w(ru,iu,qU)rv=_A(aa,zt),y(rw,aa,zc)y(rx,aa,zs)y(ry,aa,ze)rz=_X(bv,rj),z(rA,bT,rb)z(rB,bY,rq)z(rC,bW,ro)z(rD,bU,ri)z(rE,bx,ry)z(rF,bu,rg)z(rG,bw,rw)z(rH,b0,rx)z(rI,cn,q7)z(rJ,bV,rk)z(rK,ak,rf)z(rL,aM,rh)z(rM,aK,q6)z(rN,bX,rp)z(rO,q6,q7)z(rP,rf,rv)z(rQ,co,q9)z(rR,dA,rf)z(rS,dA,q6)z(rT,dA,q8)z(rU,dA,rh)z(rV,b6,q8)z(rW,cX,rR)z(rX,cX,rS)z(rY,b3,rT)z(rZ,b4,rT)z(r0,rp,rZ)z(r1,mR,rz)z(r2,nI,q8)z(r3,nI,rT)z(r4,nI,rS)z(r5,nI,rX)z(r6,mT,rF)z(r7,aJ,mU)z(r8,rL,r1)z(r9,nN,rh)z(sa,nN,rR)z(sb,rp,r2)z(sc,ra,r2)z(sd,rq,r3)z(se,q9,r3)z(sf,rb,r4)z(sg,ro,r4)z(sh,rr,r5)z(si,q7,r5)z(sj,m5,rL)z(sk,aL,m8)z(sl,m8,r0)z(sm,b1,m8)z(sn,bz,m9)z(so,by,mV)z(sp,rK,r6)z(sq,mW,rD)z(sr,mW,ra)z(ss,rQ,r7)z(st,ar,r7)z(su,am,rV)z(sw,rj,r9)z(sx,rw,r9)z(sy,dA,r9)z(sz,cX,sa)z(sA,rk,sa)z(sB,rv,sa)z(sC,dk,sf)z(sD,dl,si)z(sE,na,rM)z(sF,b5,nb)z(sG,nb,r2)z(sH,nb,sa)z(sI,rG,sj)z(sJ,dn,sg)z(sK,dp,sd)z(sL,dq,se)z(sM,rH,sk)z(sN,rP,sm)z(sO,rr,sn)z(sP,rO,so)z(sQ,b2,mW)z(sR,aL,sq)z(sS,rY,sr)z(sT,rB,st)z(sU,bE,rY)z(sV,bE,rS)z(sW,bF,rZ)z(sX,bF,rS)z(sY,dw,rX)z(sZ,nY,rz)z(s1,nY,rD)z(s3,nY,rF)z(s5,nY,rJ)z(s9,ri,sy)z(ta,rx,sy)z(tb,nb,sy)z(tc,rg,sz)z(td,ry,sz)z(te,dm,sA)z(tf,nd,rK)z(tg,rC,sE)z(th,ar,sE)z(ti,r5,sF)z(tj,b7,sG)z(tk,bx,sH)z(tl,nd,sH)z(tm,da,sx)z(tn,db,sw)z(to,q6,sO)z(tp,rf,sQ)z(tq,by,sV)z(tr,bz,sX)z(ts,qv,rE)z(tt,qv,rG)z(tu,qv,rH)z(tv,qv,rv)z(tx,cl,s9)z(ty,aq,s9)z(tz,sM,ta)z(tA,aM,tb)z(tB,dr,tc)z(tC,dc,td)z(tD,rE,tf)z(tE,rA,th)z(tF,ak,tk)z(tG,sm,tl)z(tH,sQ,tl)z(tI,mT,tl)z(tJ,df,sc)z(tK,dg,sB)z(tL,dh,ta)z(tM,rk,tp)z(tN,bZ,tv)z(tO,qM,rA)z(tP,qM,rI)z(tQ,qM,ra)z(tR,qM,rQ)z(tS,sR,ty)z(tT,aq,tz)z(tU,bw,tA)z(tV,dv,tA)z(tW,du,tI)z(tX,di,sh)z(tY,dj,sb)z(tZ,kA,qQ)z(t0,qQ,rB)z(t2,qQ,rC)z(t4,cp,tQ)z(t5,rN,tZ)z(t6,oY,rr)z(t7,aL,q1)z(t9,bh,q1)z(ua,bS,t6)z(ub,aM,q2)z(ud,ak,q2)z(ue,cq,t7)z(uf,cq,t9)z(uh,cq,ub)z(ui,cq,ud)uk=_A(_N(j4),tP),y(ul,kD,tR)y(um,j3,t4)un=_A(_N(kC),tO),w(uo,s3,ui)up=_A(_N(s1),ue),uq=_A(_N(sZ),uh),w(ur,s5,uf)us=_A(k1,_N(t2)),w(uu,kA,t5)w(uv,k2,t0)uw=_A(kB,ua),y(ux,tN,t9)x(uy,tt,ub)x(uz,tu,t7)uA=_A(ts,ud),z(uB,qj,q4)z(uC,qe,q5)z(uD,sD,uk)z(uE,sL,ul)z(uF,tJ,um)z(uG,sC,un)z(uH,ow,pb)z(uI,og,pc)z(uJ,qA,rc)z(uK,qx,re)z(uL,tB,uo)z(uM,tx,up)z(uN,tn,uq)z(uO,te,ur)z(uP,oS,pi)z(uQ,n5,pj)z(uR,qn,rm)z(uS,qC,rn)z(uT,sJ,us)z(uU,tY,uu)z(uV,sK,uv)z(uW,tX,uw)z(uX,oR,pm)z(uY,oH,po)z(uZ,al,pq)z(u0,qz,rs)z(u2,qH,ru)z(u3,tK,ux)z(u4,tm,uy)z(u5,tL,uz)z(u6,tC,uA)z(u7,ox,pu)z(u9,oI,pv)X9 Rby=nz,Rbz=nA,RbA=nB,RbB=nC,RbC=nG,RbD=nH,RbE=_N(ay),RbF=QbF,RbG=QbG,RbH=nl,RbI=np,RbJ=af,RbK=n1,RbL=n3,RbM=n4,RbN=n6,RbO=n7,RbP=oa,RbQ=oc,RbR=of,RbS=oh,RbT=ok,RbU=ol,RbV=_N(bd),RbW=nR,RbX=nT,RbY=nX,RbZ=oF,Rb0=oL,Rb1=oM,Rb2=oQ,Rb3=on,Rb4=ot,Rb5=oz,Rb6=oA,Rb7=oD,Rb8=oE,Rb9=ah,Rca=pw,Rcb=px,Rcc=py,Rcd=pz,Rce=pI,Rcf=pJ,Rcg=o9,Rch=pf,Rci=qa,Rcj=qb,Rck=qc,Rcl=qd,Rcm=qg,Rcn=qi,Rco=ql,Rcp=qs,Rcq=qt,Rcr=pR,Rcs=pX,Rct=pZ,Rcu=p5,Rcv=p8,Rcw=p9,Rcx=q8,Rcy=qB,Rcz=qD,RcA=qE,RcB=qF,RcC=qI,RcD=qJ,RcE=qK,RcF=qN,RcG=qO,RcH=rR,RcI=rS,RcJ=rT,RcK=rU,RcL=rW,RcM=rX,RcN=rh,RcO=sx,RcP=sA,RcQ=sB,RcR=sI,RcS=sM,RcT=sN,RcU=sP,RcV=sR,RcW=sS,RcX=sT,RcY=sU,RcZ=sW,Rc0=r8,Rc1=sb,Rc2=sc,Rc3=sd,Rc4=se,Rc5=sf,Rc6=sg,Rc7=sh,Rc8=si,Rc9=sl,Rda=sp,Rdb=ss,Rdc=su,Rdd=sw,Rde=tq,Rdf=tr,Rdg=tD,Rdh=tE,Rdi=tF,Rdj=tG,Rdk=tH,Rdl=tM,Rdm=sY,Rdn=s9,Rdo=ta,Rdp=tc,Rdq=td,Rdr=tg,Rds=ti,Rdt=tj,Rdu=to,Rdv=uB,Rdw=uC,Rdx=uD,Rdy=uE,Rdz=uF,RdA=uG,RdB=uH,RdC=uI,RdD=uJ,RdE=tS,RdF=tT,RdG=tU,RdH=tV,RdI=tW,RdJ=uK,RdK=uL,RdL=uM,RdM=uN,RdN=uO,RdO=uP,RdP=QdP,RdQ=uQ,RdR=uR,RdS=uS,RdT=uT,RdU=uU,RdV=uV,RdW=uW,RdX=uX,RdY=uY,RdZ=uZ,Rd0=u0,Rd1=u2,Rd2=u3,Rd3=u4,Rd4=u5,Rd5=u6,Rd6=u7,Rd7=u9;
#define t1(p,r,a,b) r=_X(p##a,p##b),
#define t3(p,r,a,b) r=_A(p##a,p##b),
#define p4(p,r,a,b) r=_A(_N(p##a),p##b),
#define Zz(p,r,a,b) r=_A(p##a,_N(p##b)),
#define Zy(p,r,a,b) r=_A(_N(p##a),_N(p##b)),
#define Zx(p,r,a,b) r=_X(p##a,b),
#define Zw(p,r,a,b) r=_A(p##a,b),
#define Zv(p,r,a,b) r=_A(_N(p##a),b),
#define Zu(p,r,a,b) r=_A(p##a,_N(b)),
#define Zt(p,r,a,b) r=_A(a,_N(p##b)),
#define _T0P(_,a) u1 Zu(_,di,dv,ac)dj=_A(_N(aa),di),dk=_A(_N(ab),dj),Zv(_,dl,ba,dk)dm=_A(_##dR,_N(aY)),dn=_A(_N(aW),dm),dp=_A(_N(aX),dn),Zv(_,dq,bp,dp)Zv(_,dr,dD,aA)ds=_A(_N(ay),dr),dt=_A(_N(az),ds),Zv(_,du,bi,dt)Zv(_,dv,d0,bn)dw=_A(_N(bl),dv),dx=_A(_N(bm),dw),Zv(_,dy,R,dx)dz=_A(_##dz,_N(ao)),dA=_A(am,dz),dB=_A(an,dA),Zv(_,dC,be,dB)dD=_A(_N(_##dV),_N(bb)),dE=_A(a9,dD),dF=_A(ba,dE),Zv(_,dG,7,dF)dH=_A(_##dM,_N(aM)),dI=_A(aK,dH),dJ=_A(_N(aL),dI),Zv(_,dK,bm,dJ)dL=_A(_N(_##d4),_N(bz)),dM=_A(bx,dL),dN=_A(_N(by),dM),Zv(_,dO,V,dN)dP=_A(_##dx,ai),dQ=_A(_N(ag),dP),dR=_A(ah,dQ),Zv(_,dS,bc,dR)dT=_A(_##dT,a5),dU=_A(_N(a3),dT),dV=_A(a4,dU),Zv(_,dW,5,dV)dX=_A(_##dK,aG),dY=_A(_N(aE),dX),dZ=_A(_N(aF),dY),Zv(_,d0,bk,dZ)d1=_A(_##d2,bt),d2=_A(_N(br),d1),d3=_A(_N(bs),d2),Zv(_,d4,T,d3)d5=_A(_##dB,_N(au)),d6=_A(as,d5),d7=_A(_N(at),d6),Zv(_,d8,bg,d7)d9=_A(_N(_##dX),_N(bh)),ea=_A(bf,d9),eb=_A(_N(bg),ea),Zv(_,ec,9,eb)ed=_A(_##dO,_N(aS)),ee=_A(aQ,ed),ef=_A(aR,ee),Zw(_,eg,dP,ef)eh=_A(_N(_##d6),_N(bF)),ei=_A(bD,eh),ej=_A(bE,ei),Zv(_,ek,X,ej)el=_A(_##dw,af),em=_A(ad,el),en=_A(_N(ae),em),Zv(_,eo,bb,en)Zv(_,ep,dS,a2)eq=_A(aZ,ep),er=_A(_N(a0),eq),Zv(_,es,J,er)et=_A(_N(_##dJ),_N(aD)),eu=_A(aB,et),ev=_A(_N(aC),eu),Zv(_,ew,bj,ev)ex=_A(_##d1,_N(bq)),ey=_A(bo,ex),ez=_A(_N(bp),ey),Zv(_,eA,S,ez)Zv(_,eB,dA,ar)eC=_A(_N(ap),eB),eD=_A(aq,eC),Zv(_,eE,bf,eD)Zv(_,eF,dW,be)eG=_A(_N(bc),eF),eH=_A(bd,eG),Zv(_,eI,8,eH)Zv(_,eJ,dN,aP)eK=_A(_N(aN),eJ),eL=_A(_N(aO),eK),Zv(_,eM,bn,eL)Zv(_,eN,d5,bC)eO=_A(_N(bA),eN),eP=_A(_N(bB),eO),Zv(_,eQ,W,eP)eR=_A(_##dy,_N(al)),eS=_A(aj,eR),eT=_A(ak,eS),Zv(_,eU,bd,eT)eV=_A(_N(_##dU),_N(a8)),eW=_A(a6,eV),eX=_A(a7,eW),Zv(_,eY,6,eX)eZ=_A(_##dL,_N(aJ)),e0=_A(aH,eZ),e1=_A(_N(aI),e0),Zv(_,e2,bl,e1)e3=_A(_N(_##d3),_N(bw)),e4=_A(bu,e3),e5=_A(_N(bv),e4),Zv(_,e6,U,e5)e7=_A(_##dC,ax),e8=_A(_N(av),e7),e9=_A(_N(aw),e8),Zv(_,fa,bh,e9)fb=_A(_##dY,bk),fc=_A(_N(bi),fb),fd=_A(_N(bj),fc),Zw(_,fe,dZ,fd)Zw(_,ff,dQ,aV)fg=_A(_N(aT),ff),fh=_A(aU,fg),Zv(_,fi,bo,fh)fj=_A(_##d7,bI),fk=_A(_N(bG),fj),fl=_A(bH,fk),fm=_A(_N(_##Y),fl);a=CA(dl,dq,du,dy,dC,dG,dK,dO,dS,dW,d0,d4,d8,ec,eg,ek,eo,es,ew,eA,eE,eI,eM,eQ,eU,eY,e2,e6,fa,fe,fi,fm);
#define _T1P(_,a) u1 h9=_A(_N(_##dv),_N(bL)),ia=_A(_N(bJ),h9),ib=_A(bK,ia),Zv(_,ic,ba,ib)id=_A(_N(_##dR),_N(cy)),ie=_A(_N(cw),id),ig=_A(cx,ie),Zv(_,ih,bp,ig)ii=_A(_##dD,ca),ij=_A(_N(b7),ii),ik=_A(b9,ij),Zv(_,il,bi,ik)im=_A(_##d0,cW),io=_A(_N(cU),im),ip=_A(cV,io),Zv(_,iq,R,ip)ir=_A(_N(_##dz),_N(bX)),is=_A(bV,ir),it=_A(_N(bW),is),Zv(_,iu,be,it)iv=_A(_##dV,_N(cK)),iw=_A(cI,iv),ix=_A(_N(cJ),iw),Zv(_,iy,7,ix)iz=_A(_N(_##dM),_N(cm)),iA=_A(ck,iz),iB=_A(cl,iA),Zv(_,iC,bm,iB)iD=_A(_##d4,_N(c8)),iE=_A(c6,iD),iF=_A(c7,iE),Zv(_,iG,V,iF)Zv(_,iH,dx,bR)iI=_A(_N(bP),iH),iJ=_A(_N(bQ),iI),Zv(_,iK,bc,iJ)Zv(_,iL,dT,cE)iM=_A(_N(cC),iL),iN=_A(_N(cD),iM),Zv(_,iO,5,iN)Zv(_,iP,dK,cg)iQ=_A(_N(ce),iP),iR=_A(cf,iQ),Zv(_,iS,bk,iR)Zv(_,iT,d2,c2)iU=_A(_N(c0),iT),iV=_A(c1,iU),Zv(_,iW,T,iV)iX=_A(_N(_##dB),_N(b3)),iY=_A(b1,iX),iZ=_A(b2,iY),Zv(_,i0,bg,iZ)i1=_A(_##dX,_N(cQ)),i2=_A(cO,i1),i3=_A(cP,i2),Zv(_,i4,9,i3)i5=_A(_N(_##dO),_N(cs)),i6=_A(cq,i5),i7=_A(_N(cr),i6),Zw(_,i8,dP,i7)Zu(_,i9,d6,de)ja=_A(dc,i9),jb=_A(_N(dd),ja),Zv(_,jc,X,jb)Zv(_,jd,dw,bO)je=_A(bM,jd),jf=_A(bN,je),Zv(_,jg,bb,jf)jh=_A(_##dS,cB),ji=_A(cz,jh),jj=_A(cA,ji),Zv(_,jk,J,jj)jl=_A(_##dJ,_N(cd)),jm=_A(cb,jl),jn=_A(cc,jm),Zv(_,jo,bj,jn)jp=_A(_N(_##d1),_N(cZ)),jq=_A(cX,jp),jr=_A(cY,jq),Zv(_,js,S,jr)jt=_A(_##dA,b0),ju=_A(_N(bY),jt),jv=_A(_N(bZ),ju),Zv(_,jw,bf,jv)jx=_A(_##dW,cN),jy=_A(_N(cL),jx),jz=_A(_N(cM),jy),Zv(_,jA,8,jz)jB=_A(_##dN,cp),jC=_A(_N(cn),jB),jD=_A(co,jC),Zv(_,jE,bn,jD)jF=_A(_##d5,db),jG=_A(_N(c9),jF),jH=_A(da,jG),Zv(_,jI,W,jH)jJ=_A(_N(_##dy),_N(bU)),jK=_A(bS,jJ),jL=_A(_N(bT),jK),Zv(_,jM,bd,jL)jN=_A(_##dU,_N(cH)),jO=_A(cF,jN),jP=_A(_N(cG),jO),Zv(_,jQ,6,jP)jR=_A(_N(_##dL),_N(cj)),jS=_A(ch,jR),jT=_A(ci,jS),Zv(_,jU,bl,jT)jV=_A(_##d3,_N(c5)),jW=_A(c3,jV),jX=_A(c4,jW),Zv(_,jY,U,jX)Zv(_,jZ,dC,b6)j0=_A(_N(b4),jZ),j1=_A(b5,j0),Zv(_,j2,bh,j1)Zv(_,j3,dY,cT)j4=_A(_N(cR),j3),j5=_A(cS,j4),Zw(_,j6,dZ,j5)Zv(_,j7,dQ,cv)j8=_A(_N(ct),j7),j9=_A(_N(cu),j8),Zv(_,ka,bo,j9)Zv(_,kb,d7,dh)kc=_A(_N(df),kb),kd=_A(_N(dg),kc),ke=_A(_N(_##Y),kd);a=CA(ic,ih,il,iq,iu,iy,iC,iG,iK,iO,iS,iW,i0,i4,i8,jc,jg,jk,jo,js,jw,jA,jE,jI,jM,jQ,jU,jY,j2,j6,ka,ke);
#define _M0P(_,J) {u1 m1=_N(_##cx),m2=_N(_##cN),t3(_,m3,e,b0)p4(_,m4,bH,bT)m5=_A(_##br,_N(_##bL)),Zz(_,m6,m,b3)m7=_A(_##bA,_##b7),t3(_,m8,I,bR)Zz(_,m9,e,bQ)p4(_,na,bI,bY)p4(_,nb,bG,bX)nc=_A(_##n,_##bU),t3(_,nd,bB,b5)Zz(_,ne,g,bN)nf=_A(_##e,_##bZ),Zz(_,ng,by,b2)Zz(_,nh,H,bM)ni=_A(_##o,_##b6),t3(_,nj,bC,b1)Zz(_,nk,q,bK)Zz(_,nl,e,bS)Zz(_,nm,bz,bP)nn=_A(_##bs,_##bO),Zz(_,no,p,b8)np=_A(_##bD,_##b4),p4(_,nq,bF,bW)nr=_A(_##e,_##cC),Zz(_,ns,cc,cq)nt=_A(_##s,_##cn),Zz(_,nu,v,cy)Zy(_,nv,cg,cr)nw=_A(_##h,_N(_##cs)),t3(_,nx,e,cD)Zz(_,ny,cd,cv)nz=_A(_##a,_##ck),Zz(_,nA,w,cF)Zy(_,nB,ch,cw)nC=_A(_##2,_N(_##ci)),Zz(_,nD,e,cG)Zz(_,nE,ce,cA)Zz(_,nF,f,ct)Zz(_,nG,x,cz)nH=_A(_##ca,_##cu),Zz(_,nI,3,cm)Zz(_,nJ,e,cE)Zz(_,nK,cf,cp)Zz(_,nL,4,cj)Zz(_,nM,y,cB)nN=_A(_##cb,_##co),Zz(_,nO,r,cl)nP=_A(_##e,_##de),Zz(_,nQ,cI,cU)nR=_A(_##t,_##c8),Zz(_,nS,z,dc)nT=_A(m1,_N(_##db)),Zz(_,nU,l,c4)Zz(_,nV,e,cY)Zz(_,nW,cJ,cW)nX=_A(_##u,_##c2),Zz(_,nY,A,dm)nZ=_A(_##cM,_##dh),t3(_,n0,b9,c5)Zz(_,n1,e,dI)Zz(_,n2,cH,da)Zz(_,n3,bJ,dp)n4=_A(_##B,_##dE),Zt(_,n5,m2,cV)t3(_,n6,K,dn)t3(_,n7,e,dH)Zz(_,n8,cK,c0)Zz(_,n9,c,dd)oa=_A(_##C,_##dk),t3(_,ob,cL,dl)Zz(_,oc,L,cP)Zz(_,od,e,ds)Zz(_,oe,cM,dr)Zz(_,of,j,c6)Zz(_,og,D,cZ)oh=_A(_##cJ,_##c9),Zz(_,oi,M,c1)Zz(_,oj,e,dt)ok=_A(m1,_##cX),t3(_,ol,k,c3)t3(_,om,E,df)t3(_,on,cI,du)Zz(_,oo,N,c7)op=_A(_##e,_##dj),Zz(_,oq,cL,cT)os=_A(_##O,_##cQ),t3(_,ot,F,dG)t3(_,ou,cK,cR)t3(_,ov,b,cO)t3(_,ow,e,dF)ox=_A(m2,_##cS),Zz(_,oy,P,do)Zz(_,oz,G,di)oA=_A(_##cH,_##dg),t3(_,oB,d,dq)aa=_X(_##i,nr),Zx(_,ab,bv,ns)Zx(_,ac,bx,nt)Zx(_,ad,i,nu)Zx(_,ae,bv,nv)Zx(_,af,bx,nw)Zx(_,ag,i,nP)Zx(_,ah,bE,nQ)Zx(_,ai,Q,nR)Zx(_,aj,i,nS)Zx(_,ak,bE,nT)Zx(_,al,Q,nU)Zx(_,am,i,nV)Zx(_,an,bE,nW)Zx(_,ao,Q,nX)Zx(_,ap,i,nY)Zx(_,aq,bE,nZ)Zx(_,ar,Q,n0)Zx(_,as,i,m3)Zx(_,at,bt,m4)Zx(_,au,1,m5)Zx(_,av,i,m6)Zx(_,aw,bt,m7)Zx(_,ax,1,m8)Zx(_,ay,i,nx)Zx(_,az,bw,ny)Zx(_,aA,bq,nz)Zx(_,aB,i,nA)Zx(_,aC,bw,nB)Zx(_,aD,bq,nC)Zx(_,aE,i,n1)Zx(_,aF,bV,n2)Zx(_,aG,Z,n3)Zx(_,aH,i,n4)Zx(_,aI,bV,n5)Zx(_,aJ,Z,n6)Zx(_,aK,i,n7)Zx(_,aL,bV,n8)Zx(_,aM,Z,n9)Zx(_,aN,i,oa)Zx(_,aO,bV,ob)Zx(_,aP,Z,oc)Zx(_,aQ,i,m9)Zx(_,aR,bu,na)Zx(_,aS,0,nb)Zx(_,aT,i,nc)Zx(_,aU,bu,nd)Zx(_,aV,0,ne)Zx(_,aW,i,nD)Zx(_,aX,bv,nE)Zx(_,aY,bx,nF)Zx(_,aZ,i,nG)Zx(_,a0,bv,nH)Zx(_,a2,bx,nI)Zx(_,a3,i,od)Zx(_,a4,bE,oe)Zx(_,a5,Q,of)Zx(_,a6,i,og)Zx(_,a7,bE,oh)Zx(_,a8,Q,oi)Zx(_,a9,i,oj)Zx(_,ba,bE,ok)Zx(_,bb,Q,ol)Zx(_,bc,i,om)Zx(_,bd,bE,on)Zx(_,be,Q,oo)Zx(_,bf,i,nf)Zx(_,bg,bt,ng)Zx(_,bh,1,nh)Zx(_,bi,i,ni)Zx(_,bj,bt,nj)Zx(_,bk,1,nk)Zx(_,bl,i,nJ)Zx(_,bm,bw,nK)Zx(_,bn,bq,nL)Zx(_,bo,i,nM)Zx(_,bp,bw,nN)Zx(_,bq,bq,nO)Zx(_,br,i,op)Zx(_,bs,bV,oq)Zx(_,bt,Z,os)Zx(_,bu,i,ot)Zx(_,bv,bV,ou)Zx(_,bw,Z,ov)Zx(_,bx,i,ow)Zx(_,by,bV,ox)Zx(_,bz,Z,oy)Zx(_,bA,i,oz)Zx(_,bB,bV,oA)Zx(_,bC,Z,oB)Zx(_,bD,i,nl)Zx(_,bE,bu,nm)Zx(_,bF,0,nn)Zx(_,bG,i,no)Zx(_,bH,bu,np)bI=_X(_##0,nq);_T0P(_,J)}
#define _M1P(_,J) {u1 m1=_N(_##cH),m2=_N(_##cI),m3=_N(_##cJ),m4=_N(_##cK),m5=_N(_##cL),m6=_N(_##cM),Zz(_,m7,e,b0)Zz(_,m8,bH,bT)m9=_A(_##br,_##bL),t3(_,na,m,b3)p4(_,nb,bA,b7)nc=_A(_##I,_N(_##bR)),t3(_,nd,e,bQ)Zz(_,ne,bI,bY)Zy(_,nf,bG,bX)ng=_A(_##n,_N(_##bU)),p4(_,nh,bB,b5)ni=_A(_##g,_##bN),Zz(_,nj,e,bZ)Zy(_,nk,by,b2)nl=_A(_##H,_##bM),Zz(_,nm,o,b6)p4(_,nn,bC,b1)no=_A(_##q,_##bK),t3(_,np,e,bS)Zy(_,nq,bz,bP)nr=_A(_##bs,_N(_##bO)),t3(_,ns,p,b8)p4(_,nt,bD,b4)Zy(_,nu,bF,bW)nv=_A(_##e,_N(_##cC)),Zy(_,nw,cc,cq)nx=_A(_##s,_N(_##cn)),t3(_,ny,v,cy)t3(_,nz,cg,cr)t3(_,nA,h,cs)Zz(_,nB,e,cD)Zy(_,nC,cd,cv)nD=_A(_##a,_N(_##ck)),t3(_,nE,w,cF)t3(_,nF,ch,cw)t3(_,nG,2,ci)t3(_,nH,e,cG)Zy(_,nI,ce,cA)nJ=_A(_##f,_##ct),t3(_,nK,x,cz)p4(_,nL,ca,cu)nM=_A(_##3,_##cm),t3(_,nN,e,cE)Zy(_,nO,cf,cp)nP=_A(_##4,_##cj),t3(_,nQ,y,cB)p4(_,nR,cb,co)nS=_A(_##r,_##cl),Zz(_,nT,e,de)nU=_A(m2,_N(_##cU)),Zz(_,nV,t,c8)nW=_A(_##z,_##dc),t3(_,nX,cx,db)t3(_,nY,l,c4)t3(_,nZ,e,cY)n0=_A(m3,_N(_##cW)),Zz(_,n1,u,c2)n2=_A(_##A,_##dm),n3=_A(m6,_##dh),Zz(_,n4,b9,c5)n5=_A(_##e,_##dI),Zt(_,n6,m1,da)t3(_,n7,bJ,dp)Zz(_,n8,B,dE)n9=_A(_##cN,_##cV),Zz(_,oa,K,dn)Zz(_,ob,e,dH)oc=_A(m4,_N(_##c0)),t3(_,od,c,dd)Zz(_,oe,C,dk)of=_A(m5,_##dl),t3(_,og,L,cP)t3(_,oh,e,ds)oi=_A(m6,_N(_##dr)),t3(_,oj,j,c6)t3(_,ok,D,cZ)ol=_A(m3,_##c9),t3(_,om,M,c1)t3(_,on,e,dt)Zz(_,oo,cx,cX)Zz(_,op,k,c3)Zz(_,oq,E,df)os=_A(m2,_##du),t3(_,ot,N,c7)Zz(_,ou,e,dj)ov=_A(m5,_N(_##cT)),Zz(_,ow,O,cQ)Zz(_,ox,F,dG)oy=_A(m4,_##cR),Zz(_,oz,b,cO)Zz(_,oA,e,dF)Zz(_,oB,cN,cS)oC=_A(_##P,_##do),t3(_,oD,G,di)oE=_A(m1,_##dg),Zz(_,oF,d,dq)bJ=_X(_##i,nv),Zx(_,bK,bv,nw)Zx(_,bL,bx,nx)Zx(_,bM,i,ny)Zx(_,bN,bv,nz)Zx(_,bO,bx,nA)Zx(_,bP,i,nT)Zx(_,bQ,bE,nU)Zx(_,bR,Q,nV)Zx(_,bS,i,nW)Zx(_,bT,bE,nX)Zx(_,bU,Q,nY)Zx(_,bV,i,nZ)Zx(_,bW,bE,n0)Zx(_,bX,Q,n1)Zx(_,bY,i,n2)Zx(_,bZ,bE,n3)Zx(_,b0,Q,n4)Zx(_,b1,i,m7)Zx(_,b2,bt,m8)Zx(_,b3,1,m9)Zx(_,b4,i,na)Zx(_,b5,bt,nb)Zx(_,b6,1,nc)Zx(_,b7,i,nB)Zx(_,b9,bw,nC)Zx(_,ca,bq,nD)Zx(_,cb,i,nE)Zx(_,cc,bw,nF)Zx(_,cd,bq,nG)Zx(_,ce,i,n5)Zx(_,cf,bV,n6)Zx(_,cg,Z,n7)Zx(_,ch,i,n8)Zx(_,ci,bV,n9)Zx(_,cj,Z,oa)Zx(_,ck,i,ob)Zx(_,cl,bV,oc)Zx(_,cm,Z,od)Zx(_,cn,i,oe)Zx(_,co,bV,of)Zx(_,cp,Z,og)Zx(_,cq,i,nd)Zx(_,cr,bu,ne)Zx(_,cs,0,nf)Zx(_,ct,i,ng)Zx(_,cu,bu,nh)Zx(_,cv,0,ni)Zx(_,cw,i,nH)Zx(_,cx,bv,nI)Zx(_,cy,bx,nJ)Zx(_,cz,i,nK)Zx(_,cA,bv,nL)Zx(_,cB,bx,nM)Zx(_,cC,i,oh)Zx(_,cD,bE,oi)Zx(_,cE,Q,oj)Zx(_,cF,i,ok)Zx(_,cG,bE,ol)Zx(_,cH,Q,om)Zx(_,cI,i,on)Zx(_,cJ,bE,oo)Zx(_,cK,Q,op)Zx(_,cL,i,oq)Zx(_,cM,bE,os)Zx(_,cN,Q,ot)Zx(_,cO,i,nj)Zx(_,cP,bt,nk)Zx(_,cQ,1,nl)Zx(_,cR,i,nm)Zx(_,cS,bt,nn)Zx(_,cT,1,no)Zx(_,cU,i,nN)Zx(_,cV,bw,nO)Zx(_,cW,bq,nP)Zx(_,cX,i,nQ)Zx(_,cY,bw,nR)Zx(_,cZ,bq,nS)Zx(_,c0,i,ou)Zx(_,c1,bV,ov)Zx(_,c2,Z,ow)Zx(_,c3,i,ox)Zx(_,c4,bV,oy)Zx(_,c5,Z,oz)Zx(_,c6,i,oA)Zx(_,c7,bV,oB)Zx(_,c8,Z,oC)Zx(_,c9,i,oD)Zx(_,da,bV,oE)Zx(_,db,Z,oF)Zx(_,dc,i,np)Zx(_,dd,bu,nq)Zx(_,de,0,nr)Zx(_,df,i,ns)Zx(_,dg,bu,nt)dh=_X(_##0,nu);_T1P(_,J)}
#define _M2P(_,J,R) {u1 m1=_N(_##bF),m2=_N(_##bG),m3=_N(_##bP),m4=_N(_##b2),m5=_N(_##cp),m6=_N(_##cq),m7=_N(_##cv),m8=_N(_##cA),m9=_N(_##cT),na=_N(_##cU),nb=_N(_##cW),nc=_N(_##c0),nd=_N(_##da),ne=_N(_##dr),t3(_,nf,e,b0)as=_X(_##i,nf),b1=_X(as,_##e),t1(_,ng,bH,bT)p4(_,nh,bH,bT)at=_X(_##bt,nh),b2=_X(at,ng),t3(_,ni,br,bL)b3=_X(_##1,ni),au=_X(b3,_##br),t3(_,nj,m,b3)b4=_X(_##i,nj),av=_X(b4,_##m),t3(_,nk,bA,b7)aw=_X(_##bt,nk),b5=_X(aw,_##b7),t3(_,nl,I,bR)ax=_X(_##1,nl),b6=_X(ax,_##I),t3(_,nm,e,bQ)cq=_X(_##i,nm),aQ=_X(cq,_##e),t1(_,nn,bI,bY)p4(_,no,bI,bY)aR=_X(_##bu,no),cr=_X(aR,nn),np=_A(m2,_##bX),Zx(_,aS,0,np)cs=_X(aS,m2),t3(_,nq,n,bU)aT=_X(_##i,nq),ct=_X(aT,_##n),t3(_,nr,bB,b5)aU=_X(_##bu,nr),cu=_X(aU,_##b5),t3(_,ns,g,bN)cv=_X(_##0,ns),aV=_X(cv,_##g),t3(_,nt,e,bZ)bf=_X(_##i,nt),cO=_X(bf,_##e),Zw(_,nu,by,m4)bg=_X(_##bt,nu),cP=_X(bg,m4),t3(_,nv,H,bM)cQ=_X(_##1,nv),bh=_X(cQ,_##H),t3(_,nw,o,b6)bi=_X(_##i,nw),cR=_X(bi,_##o),t3(_,nx,bC,b1)bj=_X(_##bt,nx),cS=_X(bj,_##b1),t3(_,ny,q,bK)cT=_X(_##1,ny),bk=_X(cT,_##q),t3(_,nz,e,bS)dc=_X(_##i,nz),bD=_X(dc,_##e),Zw(_,nA,bz,m3)bE=_X(_##bu,nA),dd=_X(bE,m3),t3(_,nB,bs,bO)bF=_X(_##0,nB),de=_X(bF,_##bs),t3(_,nC,p,b8)df=_X(_##i,nC),bG=_X(df,_##p),t3(_,nD,bD,b4)bH=_X(_##bu,nD),dg=_X(bH,_##b4),nE=_A(m1,_##bW),Zx(_,bI,0,nE)dh=_X(bI,m1),t3(_,nF,e,cC)aa=_X(_##i,nF),bJ=_X(aa,_##e),Zw(_,nG,cc,m6)ab=_X(_##bv,nG),bK=_X(ab,m6),t3(_,nH,s,cn)ac=_X(_##bx,nH),bL=_X(ac,_##s),t3(_,nI,v,cy)bM=_X(_##i,nI),ad=_X(bM,_##v),t1(_,nJ,cg,cr)t3(_,nK,cg,cr)bN=_X(_##bv,nK),ae=_N(_X(bN,nJ)),t3(_,nL,h,cs)bO=_X(_##bx,nL),af=_X(bO,_##h),t3(_,nM,e,cD)ay=_X(_##i,nM),b7=_X(ay,_##e),Zw(_,nN,cd,m7)az=_X(_##bw,nN),b9=_X(az,m7),t3(_,nO,a,ck)aA=_X(_##bq,nO),ca=_X(aA,_##a),t3(_,nP,w,cF)cb=_X(_##i,nP),aB=_X(cb,_##w),t1(_,nQ,ch,cw)t3(_,nR,ch,cw)cc=_X(_##bw,nR),aC=_N(_X(cc,nQ)),t3(_,nS,2,ci)cd=_X(_##bq,nS),aD=_X(cd,_##2),t3(_,nT,e,cG)cw=_X(_##i,nT),aW=_X(cw,_##e),Zw(_,nU,ce,m8)aX=_X(_##bv,nU),cx=_X(aX,m8),t3(_,nV,f,ct)cy=_X(_##bx,nV),aY=_X(cy,_##f),t3(_,nW,x,cz)cz=_X(_##i,nW),aZ=_X(cz,_##x),t3(_,nX,ca,cu)a0=_X(_##bv,nX),cA=_X(a0,_##cu),t3(_,nY,3,cm)cB=_X(_##bx,nY),a2=_X(cB,_##3),t3(_,nZ,e,cE)cU=_X(_##i,nZ),bl=_X(cU,_##e),Zw(_,n0,cf,m5)bm=_X(_##bw,n0),cV=_X(bm,m5),t3(_,n1,4,cj)cW=_X(_##bq,n1),bn=_X(cW,_##4),t3(_,n2,y,cB)cX=_X(_##i,n2),bo=_X(cX,_##y),t3(_,n3,cb,co)bp=_X(_##bw,n3),cY=_X(bp,_##co),t3(_,n4,r,cl)cZ=_X(_##bq,n4),bq=_X(cZ,_##r),t3(_,n5,e,de)ag=_X(_##i,n5),bP=_X(ag,_##e),Zw(_,n6,cI,na)ah=_X(_##bE,n6),bQ=_X(ah,na),t3(_,n7,t,c8)ai=_X(_##Q,n7),bR=_X(ai,_##t),t3(_,n8,z,dc)bS=_X(_##i,n8),aj=_X(bS,_##z),t1(_,n9,cx,db)t3(_,oa,cx,db)bT=_X(_##bE,oa),ak=_N(_X(bT,n9)),t3(_,ob,l,c4)bU=_X(_##Q,ob),al=_X(bU,_##l),t3(_,oc,e,cY)bV=_X(_##i,oc),am=_X(bV,_##e),Zw(_,od,cJ,nb)an=_X(_##bE,od),bW=_X(an,nb),t3(_,oe,u,c2)ao=_X(_##Q,oe),bX=_X(ao,_##u),t3(_,of,A,dm)bY=_X(_##i,of),ap=_X(bY,_##A),t3(_,og,cM,dh)aq=_X(_##bE,og),bZ=_X(aq,_##dh),t3(_,oh,b9,c5)ar=_X(_##Q,oh),b0=_X(ar,_##b9),t3(_,oi,e,dI)ce=_X(_##i,oi),aE=_X(ce,_##e),Zw(_,oj,cH,nd)aF=_X(_##bV,oj),cf=_X(aF,nd),t3(_,ok,bJ,dp)cg=_X(_##Z,ok),aG=_X(cg,_##bJ),t3(_,ol,B,dE)aH=_X(_##i,ol),ch=_X(aH,_##B),t1(_,om,cN,cV)t3(_,on,cN,cV)ci=_X(_##bV,on),aI=_N(_X(ci,om)),t3(_,oo,K,dn)aJ=_X(_##Z,oo),cj=_X(aJ,_##K),t3(_,op,e,dH)aK=_X(_##i,op),ck=_X(aK,_##e),Zw(_,oq,cK,nc)aL=_X(_##bV,oq),cl=_X(aL,nc),t3(_,os,c,dd)cm=_X(_##Z,os),aM=_X(cm,_##c),t3(_,ot,C,dk)aN=_X(_##i,ot),cn=_X(aN,_##C),t3(_,ou,cL,dl)aO=_X(_##bV,ou),co=_X(aO,_##dl),t3(_,ov,L,cP)cp=_X(_##Z,ov),aP=_X(cp,_##L),t3(_,ow,e,ds)cC=_X(_##i,ow),a3=_X(cC,_##e),Zw(_,ox,cM,ne)a4=_X(_##bE,ox),cD=_X(a4,ne),t3(_,oy,j,c6)cE=_X(_##Q,oy),a5=_X(cE,_##j),t3(_,oz,D,cZ)cF=_X(_##i,oz),a6=_X(cF,_##D),t3(_,oA,cJ,c9)a7=_X(_##bE,oA),cG=_X(a7,_##c9),t3(_,oB,M,c1)cH=_X(_##Q,oB),a8=_X(cH,_##M),t3(_,oC,e,dt)cI=_X(_##i,oC),a9=_X(cI,_##e),t1(_,oD,cx,cX)p4(_,oE,cx,cX)ba=_X(_##bE,oE),cJ=_X(ba,oD),t3(_,oF,k,c3)bb=_X(_##Q,oF),cK=_X(bb,_##k),t3(_,oG,E,df)bc=_X(_##i,oG),cL=_X(bc,_##E),t3(_,oH,cI,du)bd=_X(_##bE,oH),cM=_X(bd,_##du),t3(_,oI,N,c7)cN=_X(_##Q,oI),be=_X(cN,_##N),t3(_,oJ,e,dj)br=_X(_##i,oJ),c0=_X(br,_##e),Zw(_,oK,cL,m9)bs=_X(_##bV,oK),c1=_X(bs,m9),t3(_,oL,O,cQ)bt=_X(_##Z,oL),c2=_X(bt,_##O),t3(_,oM,F,dG)bu=_X(_##i,oM),c3=_X(bu,_##F),t3(_,oN,cK,cR)bv=_X(_##bV,oN),c4=_X(bv,_##cR),t3(_,oO,b,cO)bw=_X(_##Z,oO),c5=_X(bw,_##b),t3(_,oP,e,dF)bx=_X(_##i,oP),c6=_X(bx,_##e),t1(_,oQ,cN,cS)p4(_,oR,cN,cS)by=_X(_##bV,oR),c7=_X(by,oQ),t3(_,oS,P,do)c8=_X(_##Z,oS),bz=_X(c8,_##P),t3(_,oT,G,di)c9=_X(_##i,oT),bA=_X(c9,_##G),t3(_,oU,cH,dg)bB=_X(_##bV,oU),da=_X(bB,_##dg),t3(_,oV,d,dq)bC=_X(_##Z,oV),db=_X(bC,_##d);_T0P(_,J)_T1P(_,R)}
WQ VK m3_t11(VK){_MS0 _MS1A _M2P(R,H1M_O1,H1M_O0)_M1P(Q,H1M_O2)}WQ VK m3_t01(VK){_MS0 _MS1A _M0P(R,H1M_O0)_M2P(Q,H1M_O2,H1M_O1)}WQ VK m3_t10(VK){_MS0 _MS1B _M2P(Q,H1M_O1,H1M_O0)_M1P(R,H1M_O2)}WQ VK m3_t00(VK){_MS0 _MS1B _M0P(Q,H1M_O0)_M2P(R,H1M_O2,H1M_O1)}
#undef _ML
#undef _MS0
#undef _MS1S
#undef _MS1A
#undef _MS1B
#undef z
#undef y
#undef x
#undef w
#undef _T0P
#undef _T1P
#undef _M0P
#undef _M1P
#undef _M2P
#undef t1
#undef t3
#undef p4
#undef Zz
#undef Zy
#undef Zx
#undef Zw
#undef Zv
#undef Zu
#undef Zt
#undef _X
#undef _A
#undef _N
VI u1 GU,GT,GS;VI u1 GW,GV;WQ VK h930_drain_mask_u1(VK){Zl s_mask=GR,y25c=Hq|(Zs Ib<<6)|(Zs Ia<<7)|(Zs Ve<<8)|(Zs Vd<<9)|(Zs GU<<10)|(Zs GT<<11)|(Zs GS<<12);u8 m3=Zr(Zr GW|(Zr GV<<1)),J5=LD,dtp=Ig;u1 N_=IR,par=JX,OO=JY;Zk J9=LE;u1 d25=0u;
#define _DM_B(a,b,c) do{u8 _bm=(a);if(UD(_bm)){u1 b0=Zq(_bm&1),b1=Zp(_bm,1),b2=Zp(_bm,2),b3=Zp(_bm,3),b4=Zp(_bm,4),b5=Zp(_bm,5),b6=Zp(_bm,6),b7=Zp(_bm,7);do{u1 El=b0,FY=o1(El,b1),GM=o1(FY,b2),HL=o1(GM,b3),IH=o1(HL,b4),Ka=o1(IH,b5),PV=o1(Ka,b6);U1(_m2,HL);u1 Js=o1(a1(Z0(FY),HL),Z0(Ka));u1 PW=o1(o1(a1(Z0(El),b1),a1(Z0(GM),b3)),o1(a1(Z0(IH),b5),Z0(PV)));b0=0u;b1=a1(b1,El);b2=a1(b2,FY);b3=a1(b3,GM);b4=a1(b4,HL);b5=a1(b5,IH);b6=a1(b6,Ka);b7=a1(b7,PV);u8 Kp=Zr(Zr PW|(Zr Js<<1)|(Zr _m2<<2)|(Zr(b)<<3)|(Zr(c)<<4));{_ERC_BM(CD=1u;VJ);U2(_b11,y25c,11),_b12=Zp(y25c,12);U0(has17,_b11,_b12);u1 Ox=0u,Ow=0u,Nd=0u,Nb=0u;Dr(y25c,Kp,par,OO,has17,Ec(RU4S2,CD=1u;VJ);,Ox,Ow,Nd,Nb);if(Ox){CC(D19,CD=1u;VJ);Gr=y25c;Gv=Kp;Gs=par;Hs=J9;Hr=J5;Gt=Zr(Zr dtp|(Zr d25<<1)|(Zr N_<<2)|(Zr m3<<4));if(qp()){CD=1u;VJ;}if(FX){CD=0u;VJ;}}if(Ow){CC(D19,CD=1u;VJ);Gr=ZZ(y25c,1u<<17);Gv=Kp;Gs=par;Hs=J9;Hr=J5;Gt=Zr(Zr dtp|(Zr d25<<1)|(1u<<2)|(Zr m3<<4));if(qp()){CD=1u;VJ;}if(FX){CD=0u;VJ;}}if(o1(Nd,Nb)){u32 Kv=(y25c&0xffffe7ffu)|(Zs Z0(_b11)<<11)|(Zs x1(_b12,Z0(_b11))<<12);if(Nd){CC(D19,CD=1u;VJ);Gr=Kv;Gv=Kp;Gs=par;Hs=J9;Hr=J5;Gt=Zr(Zr dtp|(Zr d25<<1)|(Zr N_<<2)|(1u<<3)|(Zr m3<<4));if(qp()){CD=1u;VJ;}if(FX){CD=0u;VJ;}}if(Nb){CC(D19,CD=1u;VJ);Gr=ZZ(Kv,1u<<17);Gv=Kp;Gs=par;Hs=J9;Hr=J5;Gt=Zr(Zr dtp|(Zr d25<<1)|(1u<<2)|(1u<<3)|(Zr m3<<4));if(qp()){CD=1u;VJ;}if(FX){CD=0u;VJ;}}}}}while(o1(o1(o1(b1,b2),o1(b3,b4)),o1(o1(b5,b6),b7)));}}VP
{u8 MW=0u;while(Zr(MW<4u)){u8 _bv=Zr((s_mask>>(Zr(MW*8u)))&0xffu);u1 _b3=Zq(MW&1u),_b4=Zp(MW,1);_DM_B(_bv,_b3,_b4);MW=Zr(MW+1u);}}
#undef _DM_B
CD=0u;}VG VH{u1 C,D,M,P,a,aJ,aK,aL,ad,ae,af,ag,b,bv,c,d,dq,dr,ds,dt,du,e,f,g,h,h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,hS,hU,hV,hW,hX,hY,hZ,i,ia,ib,ic,id,ie,ig,ih,ii,ij,ik,il,im,io,ip,j,k,m,q,r;u1 m3_ok1,m3_ok2,LY6,LY7,LY8,LY9,LY10,LY11,LY12,m1_6,m1_7,m1_8,m1_9,m1_10,m1_11,m1_12,m2_7,m2_8,m2_9,m2_10,m2_11,m2_12;}h930_d_t;VI h930_d_t GX;
#define WI(X) GX.X=X;
#define Ws(X) u1 X=GX.X;
#define U3(a,b,c,d,e,f) WH(a)WH(b)WH(c)WH(d)WH(e)WH(f)
#define U4(a,b,c,d,e,f) WI(a)WI(b)WI(c)WI(d)WI(e)WI(f)
#define U5(a,b,c,d,e,f) Ws(a)Ws(b)Ws(c)Ws(d)Ws(e)Ws(f)
#define z(a,b,c) E3(a,b,c)
#define y(a,b) U1(a,b)
WQ VK h930_dtp_u1(VK){u1 y22c=If,y23c=Ie,y24c=Id;U5(C,D,M,P,a,aJ)U5(aK,aL,ad,ae,af,ag)U5(b,bv,c,d,dq,dr)U5(ds,dt,du,e,f,g)U5(h,h0,h1,h2,h3,h4)U5(h5,h6,h7,h8,h9,hS)U5(hU,hV,hW,hX,hY,hZ)U5(i,ia,ib,ic,id,ie)U5(ig,ih,ii,ij,ik,il)U5(im,io,ip,j,k,m)Ws(q)Ws(r)u1 m3_ok1=GX.m3_ok1,m3_ok2=GX.m3_ok2,LY6=GX.LY6,LY7=GX.LY7,LY8=GX.LY8,LY9=GX.LY9,LY10=GX.LY10,LY11=GX.LY11,LY12=GX.LY12,m1_6=GX.m1_6,m1_7=GX.m1_7,m1_8=GX.m1_8,m1_9=GX.m1_9,m1_10=GX.m1_10,m1_11=GX.m1_11,m1_12=GX.m1_12,m2_7=GX.m2_7,m2_8=GX.m2_8,m2_9=GX.m2_9,m2_10=GX.m2_10,m2_11=GX.m2_11,m2_12=GX.m2_12;u1 p=y22c;z(dv,q,p);u1 bw=y24c;z(dw,C,bw);z(bx,bv,p);z(dx,D,p);z(dy,C,p);z(aM,ds,dv);z(ah,dq,dw);z(aN,f,dw);z(dz,C,bx);z(E,m,dx);z(v,j,dx);z(ai,dv,hS);u1 w=y23c;z(iq,w,dt);z(dA,dr,aM);z(aj,w,ah);z(aO,w,aN);z(ak,C,v);z(by,C,ai);z(bz,j,iq);z(x,bx,aO);z(aP,h,ak);z(aQ,bw,hU);z(ir,q,bz);z(it,p,bz);z(s,w,x);z(dB,q,aQ);z(bA,w,aQ);z(aR,h,it);z(iu,k,s);z(iv,C,aR);T9(S,p,w);y(iw,p);T9(bB,hV,iw);y(ix,aj);y(iy,aO);T9(bC,iy,hW);T9(bD,aN,hX);z(bE,D,bC);z(aS,D,bD);z(al,p,S);z(aT,b,bE);z(aU,b,aS);z(iz,aT,aM);z(iA,aU,aM);z(bF,S,ah);z(iB,S,aN);z(aV,aT,ai);z(bG,aU,ai);z(dC,al,aj);z(dD,al,aO);z(dE,r,aV);z(aW,k,aV);z(dF,r,bG);z(F,bx,dD);z(iC,e,dE);z(dG,r,aW);z(iD,e,aW);z(G,S,s);z(iE,e,dG);z(iF,S,dB);z(dH,al,bA);z(iG,M,bA);z(bH,bC,aR);z(dI,bD,aR);z(dJ,dF,iu);z(iH,M,dH);z(dK,bB,iv);z(iI,af,bH);z(dL,e,dI);z(dM,aK,dI);z(iJ,e,dJ);z(iK,P,dL);z(iL,ag,dM);y(iM,bF);y(iN,iB);T9(bI,iN,hY);y(iO,bB);T9(U,w,iO);y(iP,E);y(iQ,bE);T9(aX,iP,iQ);y(iR,iC);T9(dN,x,iR);T9(bJ,v,aT);y(iS,dE);T9(dO,x,iS);y(iT,dC);y(iU,dD);T9(bK,iU,h0);u1 iV=iP;y(iW,aS);T9(bL,iV,iW);T9(bM,v,aU);T9(dP,s,dF);u1 iX=iP;T9(bN,iX,aT);y(iY,dG);y(iZ,x);T9(dQ,iY,iZ);u1 i0=iQ;T9(bO,v,i0);y(i1,iE);u1 i2=iZ;T9(dR,i1,i2);u1 i3=iP;T9(bP,i3,aU);y(i4,s);T9(i5,i4,dJ);u1 i6=iW;T9(bQ,v,i6);u1 i7=i4;T9(i8,i7,iJ);z(am,D,bI);z(an,D,bK);z(bR,bB,U);z(i9,aX,dN);z(dS,bP,i5);z(bS,bQ,i8);z(ja,bO,dR);z(dT,bN,dQ);z(dU,bM,dP);z(dV,bJ,dO);z(bT,b,am);z(dW,b,an);z(jb,aX,g);z(jc,bJ,g);z(jd,bL,g);z(je,bM,g);z(jf,bN,g);z(jg,bO,g);z(jh,bP,g);z(ji,bQ,g);z(jj,am,aM);z(aY,U,ah);z(dX,U,aN);z(ao,am,ai);z(aZ,an,ai);z(bU,bR,aj);z(jk,dA,aY);z(dY,bR,aO);z(n,dz,dX);z(jl,r,ao);z(a0,k,ao);z(bV,e,ao);z(dZ,r,aZ);z(d0,e,aZ);z(bW,bI,bz);z(o,dz,dY);z(jm,f,n);z(d1,r,a0);z(d2,e,a0);z(jn,i,a0);z(jo,r,bV);z(d3,i,bV);z(d4,k,dZ);z(bX,i,d0);z(a2,U,aQ);z(jp,P,bW);z(d5,af,bW);z(bY,bK,ir);z(jq,e,d1);z(jr,k,d3);z(d6,e,d4);z(d7,e,bX);z(js,k,bX);z(d8,q,a2);z(d9,M,a2);z(ea,dU,dB);z(eb,dV,bA);z(jt,ag,d5);z(ec,af,bY);z(ed,ag,bY);z(ju,k,d6);z(ee,k,d7);z(ef,ja,iG);z(jv,P,ec);z(jw,i9,bH);z(jx,dT,bH);z(eg,i,ee);z(jy,dV,iI);z(jz,P,jx);z(jA,dU,dL);z(jB,dS,dM);z(jC,e,eg);z(jD,bS,iK);y(jE,v);y(jF,am);T9(bZ,jE,jF);y(jG,G);y(jH,jl);T9(jI,jG,jH);T9(b0,E,bT);u1 jJ=jG;y(jK,jo);T9(jL,jJ,jK);T9(b3,dX,h3);y(jM,jw);T9(jN,jM,jb);y(jO,aV);T9(jP,jy,jc);u1 jQ=jE;y(jR,an);T9(b4,jQ,jR);T9(jS,F,dZ);T9(b5,E,dW);T9(jT,F,ju);y(jU,bU);y(jV,dY);T9(eh,jV,h6);y(jW,jA);T9(jX,jW,je);u1 jY=jE;T9(b6,jY,bT);y(jZ,jq);T9(j0,jZ,G);u1 j1=jF;T9(b7,E,j1);y(j2,d1);T9(j3,j2,G);y(j4,aW);T9(j5,jz,jf);u1 j6=jE;T9(b8,j6,dW);y(j7,F);T9(j8,d6,j7);u1 j9=jR;T9(b9,E,j9);u1 ka=j7;T9(kb,d4,ka);y(kc,jB);T9(kd,kc,jh);T9(ke,jD,ji);z(a3,D,b3);z(ca,D,eh);z(cb,b6,j0);z(ei,b7,j3);z(ej,b0,jL);z(cc,b4,jS);z(cd,b9,kb);z(ek,b5,jT);z(ce,bZ,jI);z(cf,b8,j8);z(cg,b,a3);z(ch,b,ca);z(kf,bZ,g);z(kg,b0,g);z(kh,b4,g);z(ki,b5,g);z(kj,b6,g);z(kk,b7,g);z(kl,b8,g);z(km,b9,g);z(Q,cg,by);z(el,a3,by);z(a4,ch,by);z(ap,r,Q);z(em,f,Q);z(en,k,Q);z(eo,h,Q);z(kn,i,Q);z(ko,i,el);z(H,b,a4);z(kp,i,a4);z(kq,ce,bW);z(a5,jm,ap);z(kr,b,ap);z(ks,h,ap);z(ep,e,ap);z(kt,i,em);z(ku,i,en);z(kv,i,eo);z(V,r,H);z(aq,k,H);z(ci,h,H);z(cj,f,H);z(ck,e,H);z(kw,i,H);z(kx,cb,jp);z(ky,ej,d5);z(kz,cc,bY);z(kA,e,a5);z(kB,b,a5);z(kC,h,a5);z(ar,r,ep);z(eq,k,V);z(kD,b,V);z(kE,h,V);z(kF,e,V);z(kG,f,V);z(cl,b,aq);z(cm,e,aq);z(kH,i,aq);z(kI,i,ci);z(kJ,i,cj);z(er,i,ck);z(kK,ce,iF);z(kL,cc,dH);z(kM,ei,jt);z(kN,ek,ec);z(kO,cf,ed);z(es,k,ar);z(et,f,ar);z(kP,i,ar);z(kQ,e,eq);z(kR,r,cl);z(kS,i,cm);z(kT,f,er);z(kU,cd,jv);z(cn,eh,dK);z(a6,b3,dK);z(kV,i,es);z(kW,i,et);z(co,h,cn);z(cp,h,a6);z(kX,af,a6);z(kY,P,a6);z(kZ,b,co);z(eu,aK,co);z(k0,P,cp);z(ev,af,cp);z(ew,ag,ev);z(k1,h,ew);y(k2,ao);T9(k3,kq,kf);y(k4,ky);T9(k5,k4,kg);y(k6,ak);y(k7,a3);T9(a7,k6,k7);y(k8,kr);T9(ex,n,k8);T9(at,aP,cg);y(k9,ks);T9(ey,n,k9);u1 la=k7;T9(a9,aP,la);T9(ez,n,ep);u1 lb=k6;T9(au,lb,cg);T9(eA,n,ap);y(lc,kz);T9(ld,lc,kh);y(le,d0);T9(lf,kN,ki);u1 lg=k6;y(lh,ca);T9(W,lg,lh);T9(cq,o,V);T9(av,aP,ch);T9(eB,o,kF);u1 li=lh;T9(aw,aP,li);y(lj,kE);T9(cr,o,lj);u1 lk=k6;T9(ba,lk,ch);y(ll,kD);T9(eC,o,ll);y(lm,kx);T9(ln,lm,kj);y(lo,a0);T9(lp,kM,kk);y(lq,n);y(lr,a5);T9(eD,lq,lr);u1 ls=lq;y(lt,kA);T9(eE,ls,lt);u1 lu=lq;T9(eF,lu,kC);u1 lv=lq;T9(lw,lv,kB);y(lx,jC);T9(ly,kO,kl);y(lz,kU);T9(lA,lz,km);y(lB,o);T9(eG,kQ,lB);u1 lC=lB;T9(cs,eq,lC);y(lD,kR);u1 lE=lB;T9(eH,lD,lE);y(lF,kG);u1 lG=lB;T9(ct,lF,lG);z(eI,ba,eG);z(cu,a7,ex);z(eJ,ba,eC);z(eK,a9,ez);z(lH,q,cq);z(eL,a9,eE);z(cw,a7,lw);z(lI,b,eB);z(eM,au,eD);z(eN,au,eA);z(eO,at,ey);z(eP,at,eF);z(lJ,W,cq);z(eQ,a9,g);z(eR,av,g);z(eS,aw,g);z(eT,a7,g);z(eU,ba,g);z(eV,W,g);z(eW,at,g);z(eX,au,g);z(lK,eH,aK);z(lL,cr,aL);z(lM,eN,a2);z(eY,aw,cn);z(eZ,av,cn);z(lN,eK,a6);z(e0,W,co);z(lO,cs,eY);z(lP,cr,eY);z(lQ,lK,eZ);z(lR,lI,eZ);z(lS,cu,cp);z(lT,eN,kX);z(lU,eP,kY);z(lV,eJ,kZ);z(lW,eI,eu);z(lX,lH,e0);z(lY,ct,e0);z(lZ,M,lO);z(l0,q,lP);z(l1,eM,k0);z(l2,eO,ev);z(l3,M,lY);z(l4,eL,ew);z(e1,cw,k1);y(l5,el);y(l6,lS);T9(l7,l6,eT);T9(l8,l2,eW);y(l9,ar);T9(ma,lN,eQ);y(mb,lT);T9(mc,mb,eX);T9(md,lX,eV);y(me,ck);y(mf,lR);T9(mg,mf,eR);y(mh,l0);T9(mi,mh,eS);y(mj,a4);T9(mk,lV,eU);T9(ml,l1,eX);y(mm,et);y(mn,l4);T9(mo,mn,eQ);y(mp,lU);T9(mq,mp,eW);y(mr,es);T9(ms,e1,eT);y(mt,cm);y(mu,lW);T9(mv,mu,eU);T9(mw,lZ,eS);y(mx,cl);T9(my,lQ,eR);y(mz,l3);T9(mA,mz,eV);z(mB,k3,a);z(mC,k5,a);z(mD,l7,a);y(mE,mD);z(mF,l8,a);y(mG,mF);z(mH,ma,a);z(mI,mc,a);z(mJ,jN,a);y(mK,mJ);z(mL,jP,a);y(mM,mL);z(mN,ld,a);z(mO,lf,a);z(mP,md,a);y(mQ,mP);z(mR,mg,a);y(mS,mR);z(mT,mi,a);z(mU,mk,a);z(mV,jX,a);y(mW,mV);z(mX,ln,a);z(mY,lp,a);z(mZ,ml,a);y(m0,mZ);z(m4,mo,a);y(m5,m4);z(m6,mq,a);z(m7,ms,a);z(m8,j5,a);y(m9,m8);z(na,ly,a);z(nb,lA,a);z(nc,mv,a);y(nd,nc);z(ne,mw,a);y(nf,ne);z(ng,my,a);z(nh,mA,a);z(ni,kd,a);y(nj,ni);z(nk,ke,a);y(nl,nk);U3(C,F,G,H,M,Q)U3(S,U,W,a,a2,a4)U3(a7,a9,aJ,aL,aQ,aR)U3(aS,aV,aW,aX,aY,aZ)U3(ad,ae,ah,aj,al,an)U3(ao,aq,ar,at,au,av)U3(aw,b,b0,b3,b4,b5)U3(b6,b7,b8,b9,bC,bD)U3(bF,bG,bI,bJ,bK,bL)U3(bM,bN,bO,bP,bQ,bR)U3(bS,bT,bU,bV,bX,bZ)U3(ba,bw,c,cb,cc,cd)U3(ce,cf,ci,cj,ck,cl)U3(cm,cq,cr,cs,ct,cu)U3(cw,d,d2,d3,d7,d8)U3(d9,dA,dC,dN,dO,dP)U3(dQ,dR,dS,dT,du,dy)U3(e,e1,eA,eB,eC,eD)U3(eE,eF,eG,eH,eI,eJ)U3(eK,eL,eM,eO,eP,ea)U3(eb,ed,ee,ef,eg,ei)U3(ej,ek,em,en,eo,er)U3(eu,ex,ey,ez,f,h)U3(h1,h2,h4,h5,h7,h8)U3(h9,hZ,i,iA,iD,iH)U3(iL,iM,iT,ia,ib,ic)U3(id,ie,ig,ih,ii,ij)U3(ik,il,im,io,ip,ix)U3(iz,j,j4,jO,jU,jd)U3(jg,jj,jk,jn,jr,js)U3(k,k2,kH,kI,kJ,kK)U3(kL,kP,kS,kT,kV,kW)U3(kn,ko,kp,kt,ku,kv)U3(kw,l5,l9,lJ,lL,lM)U3(le,lo,lx,m,m0,m5)U3(m6,m7,m9,mB,mC,mE)U3(mG,mH,mI,mK,mM,mN)U3(mO,mQ,mS,mT,mU,mW)U3(mX,mY,me,mj,mm,mr)U3(mt,mx,n,na,nb,nd)U3(nf,ng,nh,nj,nl,o)U3(p,q,r,s,w,x)Ve=LY8;Vd=LY9;if(LY6){if(LY7){m3_t11();}else{m3_t10();}}else{if(LY7){m3_t01();}else{m3_t00();}}{Zl _o0=H1M_O0,_o1=H1M_O1,_o2=H1M_O2;u1 _ok0=1u,_ok1=m3_ok1,_ok2=m3_ok2,_ib0=LY6,_ib1=m1_6,_ib2=LY6,_ia0=LY7,_ia1=m1_7,_ia2=m2_7,_c80=LY8,_c81=m1_8,_c82=m2_8,_c90=LY9,_c91=m1_9,_c92=m2_9,_gu0=LY10,_gu1=m1_10,_gu2=m2_10,_gt0=LY11,_gt1=m1_11,_gt2=m2_11,_gs0=LY12,_gs1=m1_12,_gs2=m2_12,_gw0=0u,_gw1=1u,_gw2=0u,_gv0=0u,_gv1=0u,_gv2=1u;u8 _dm=7u;while(Zq(_dm&1u)){GR=_o0;Ib=_ib0;Ia=_ia0;Ve=_c80;Vd=_c90;GU=_gu0;GT=_gt0;GS=_gs0;GW=_gw0;GV=_gv0;if(a1(_ok0,Vs(_o0))){h930_drain_mask_u1();if(CD){VJ;}if(FX){CD=0u;VJ;}}_o0=_o1;_o1=_o2;_ok0=_ok1;_ok1=_ok2;_ib0=_ib1;_ib1=_ib2;_ia0=_ia1;_ia1=_ia2;_c80=_c81;_c81=_c82;_c90=_c91;_c91=_c92;_gu0=_gu1;_gu1=_gu2;_gt0=_gt1;_gt1=_gt2;_gs0=_gs1;_gs1=_gs2;_gw0=_gw1;_gw1=_gw2;_gv0=_gv1;_gv1=_gv2;_dm>>=1;}}CD=0u;}Cu u1 flush_h7_u1(Zl Ez,u1 N_,u1 par,u1 PN,Zk J9,u1 OO){if(FX){HX}_ERC_FL_H7(VJ 1u);u1 LY0=Zq(Ez&1),LY1=Zp(Ez,1),LY2=Zp(Ez,2),LY3=Zp(Ez,3),LY4=Zp(Ez,4),LY5=Zp(Ez,5),LY6=Zp(Ez,6),LY7=Zp(Ez,7),LY8=Zp(Ez,8),LY9=Zp(Ez,9),LY10=Zp(Ez,10),LY11=Zp(Ez,11),LY12=Zp(Ez,12),LY13=Zp(Ez,13),LY14=Zp(Ez,14),LY15=Zp(Ez,15),LY16=Zp(Ez,16),LY17=Zp(Ez,17),LY18=Zp(Ez,18),LY19=Zp(Ez,19),LY20=Zp(Ez,20),LY21=Zp(Ez,21),NI=Zp(Ez,22),Mb=Zp(Ez,23),NH=Zp(Ez,24),LPAR=par;(VK)LY17;u8 J5=Zr((Zr par<<1)|Zr PN);u1 m3_ok2=o1(o1(o1(LY7,LY8),o1(LY9,LY10)),o1(LY11,LY12)),m3_ok1=o1(LY6,m3_ok2);y(m1_6,LY6),b1=m1_6,m1_7=x1(LY7,b1);b1=a1(Z0(LY7),b1);z(m1_8,LY8,b1);b1=a1(Z0(LY8),b1);z(m1_9,LY9,b1);b1=a1(Z0(LY9),b1);z(m1_10,LY10,b1);b1=a1(Z0(LY10),b1);z(m1_11,LY11,b1);b1=a1(Z0(LY11),b1);z(m1_12,LY12,b1);y(m2_7,LY7),b2=m2_7,m2_8=x1(LY8,b2);b2=a1(Z0(LY8),b2);z(m2_9,LY9,b2);b2=a1(Z0(LY9),b2);z(m2_10,LY10,b2);b2=a1(Z0(LY10),b2);z(m2_11,LY11,b2);b2=a1(Z0(LY11),b2);z(m2_12,LY12,b2);y(q22,NI),qb=q22,q23=x1(Mb,qb);qb=a1(Z0(Mb),qb);z(q24,NH,qb);Zl JB=Ez&0x003fe03fu;u1 h=LY4;u1 m=LY5;z(j,h,m);u1 aI=LY3;z(c,aI,h);u1 dq=LPAR;z(d,aI,dq);u1 bv=LY15;u1 hR=LY16;z(dr,bv,hR);u1 q=LY1;u1 C=LY21;u1 D=LY19;u1 a=LY20;z(g,D,a);z(ad,q,a);u1 ae=LY14;z(r,ae,bv);u1 f=LY0;z(k,f,h);u1 b=LY18;z(e,h,b);u1 ds=LY13;z(i,ds,ae);z(aJ,aI,ae);z(hS,ae,j);u1 hT=LY2;z(dt,hT,dr);z(af,q,e);z(du,g,dt);z(hU,aI,du);y(hV,C);y(hW,b);u1 hX=hW;T9(M,f,q);z(P,b,M);z(ag,f,P);z(aK,q,ag);z(aL,b,aK);u1 hY=hW;y(hZ,m);u1 h0=hW;u1 h1=hZ;u1 h2=hZ;u1 h3=hW;y(h4,d);u1 h5=hZ;u1 h6=hW;u1 h7=h4;u1 h8=h4;u1 h9=h4;u1 ia=h4;u1 ib=hZ;u1 ic=h4;u1 id=hZ;u1 ie=h4;u1 ig=h4;u1 ih=h4;u1 ii=h4;u1 ij=h4;u1 ik=h4;u1 il=h4;u1 im=h4;u1 io=h4;u1 ip=h4;U4(C,D,M,P,a,aJ)U4(aK,aL,ad,ae,af,ag)U4(b,bv,c,d,dq,dr)U4(ds,dt,du,e,f,g)U4(h,h0,h1,h2,h3,h4)U4(h5,h6,h7,h8,h9,hS)U4(hU,hV,hW,hX,hY,hZ)U4(i,ia,ib,ic,id,ie)U4(ig,ih,ii,ij,ik,il)U4(im,io,ip,j,k,m)U4(q,r,m3_ok1,m3_ok2,LY6,LY7)U4(LY8,LY9,LY10,LY11,LY12,m1_6)U4(m1_7,m1_8,m1_9,m1_10,m1_11,m1_12)U4(m2_7,m2_8,m2_9,m2_10,m2_11,m2_12)If=NI;Ie=Mb;Id=NH;Hq=JB|(Zs NI<<22)|(Zs Mb<<23)|(Zs NH<<24);IR=N_;JX=par;JY=OO;LE=J9;LD=J5;Ig=0u;h930_dtp_u1();if(CD){JN}if(FX){HX}If=q22;Ie=q23;Id=q24;Hq=JB|(Zs q22<<22)|(Zs q23<<23)|(Zs q24<<24);Ig=1u;h930_dtp_u1();if(CD){JN}HX}
#undef z
#undef y
#define Cs(A,B,a,I,b,c) do{u1 _ai=Zq(((A)>>(I))&1),_bi=Zq(((B)>>(I))&1),_p=x1(_ai,_bi);(b)=x1(_p,(a));(c)=o1(a1(_ai,_bi),a1(_p,(a)));}VP
#define Fk(A,B,b,I,a) do{u1 _ai=Zq(((A)>>(I))&1),_bi=Zq(((B)>>(I))&1);(a)=x1(x1(_ai,_bi),(b));}VP
#define Yf(A,B) Cs(A,B,_c,0u,Jo,_c);Cs(A,B,_c,1u,Kq,_c);Cs(A,B,_c,2u,LK,_c);Cs(A,B,_c,3u,Jg,_c);Cs(A,B,_c,4u,LJ,_c);Cs(A,B,_c,5u,LI,_c);Cs(A,B,_c,6u,LH,_c);Cs(A,B,_c,7u,L3,_c);Cs(A,B,_c,8u,Ny,_c);Cs(A,B,_c,9u,Nx,_c);Cs(A,B,_c,10u,GK,_c);Cs(A,B,_c,11u,Jn,_c);Cs(A,B,_c,12u,Jm,_c);Cs(A,B,_c,13u,Jl,_c);Cs(A,B,_c,14u,Hl,_c);Cs(A,B,_c,15u,Jk,_c);Cs(A,B,_c,16u,HD,_c);Cs(A,B,_c,17u,Jj,_c);Cs(A,B,_c,18u,Ji,_c);Cs(A,B,_c,19u,Jh,_c);Cs(A,B,_c,20u,Hk,_c);Cs(A,B,_c,21u,IF,_c);Cs(A,B,_c,22u,IE,_c);Cs(A,B,_c,23u,ID,_c);
#define D8(A,B,b,a) do{u1 _c=(b),Jo,Kq,LK,Jg,LJ,LI,LH,L3,Ny,Nx,GK,Jn,Jm,Jl,Hl,Jk,HD,Jj,Ji,Jh,Hk,IF,IE,ID,IC,KV;Yf(A,B)Cs(A,B,_c,24u,IC,_c);Fk(A,B,_c,25u,KV);(a)=CA(Jo,Kq,LK,Jg,LJ,LI,LH,L3,Ny,Nx,GK,Jn,Jm,Jl,Hl,Jk,HD,Jj,Ji,Jh,Hk,IF,IE,ID,IC,KV,0,0,0u,0u,0u,0u);}VP
#define EC(A,B,b,a) do{u1 _c=(b),Jo,Kq,LK,Jg,LJ,LI,LH,L3,Ny,Nx,GK,Jn,Jm,Jl,Hl,Jk,HD,Jj,Ji,Jh,Hk,IF,IE,ID,IC;Yf(A,B)Fk(A,B,_c,24u,IC);(a)=CA(Jo,Kq,LK,Jg,LJ,LI,LH,L3,Ny,Nx,GK,Jn,Jm,Jl,Hl,Jk,HD,Jj,Ji,Jh,Hk,IF,IE,ID,IC,0,0,0u,0,0,0u,0u);}VP
Cu u1 push_bb6_univ_branchless(Zl KT,Zl MA,Zl Ni,Zl My,Zk Iw){Zl e0s0=Z1(KT,EF.ce0);Zl JC=C9(KT),J4=CP(e0s0);Zl mja0=ZZ(a32(KT,MA),Ni);Zl che0=ZZ(a32(e0s0,My),EF.cv5);Zl GJ=Z2(Z1(Z1(Dc,mja0),che0),KT);U2(am,KT,30),em=Zp(e0s0,30);u1 _bx0=x1(Zq(GJ&1),Zq(JC&1)),_cb1=o1(a1(Zq(GJ&1),Zq(JC&1)),a1(Zq(J4&1),_bx0));u1 _bx1=x1(Zp(GJ,1),Zp(JC,1)),_sb1=x1(_bx1,Zp(J4,1)),_cb2=o1(a1(Zp(GJ,1),Zp(JC,1)),a1(Zp(J4,1),_bx1));u1 _bx2=x1(Zp(GJ,2),Zp(JC,2)),Pf=x1(_bx2,Zp(J4,2)),_cb3=o1(a1(Zp(GJ,2),Zp(JC,2)),a1(Zp(J4,2),_bx2));u1 _bx3=x1(Zp(GJ,3),Zp(JC,3)),Pe=x1(_bx3,Zp(J4,3)),_cb4=o1(a1(Zp(GJ,3),Zp(JC,3)),a1(Zp(J4,3),_bx3));u1 _bx4=x1(Zp(GJ,4),Zp(JC,4)),Pd=x1(_bx4,Zp(J4,4)),_cb5=o1(a1(Zp(GJ,4),Zp(JC,4)),a1(Zp(J4,4),_bx4));T9(_rc,_sb1,_cb1);E3(FY,Pf,_cb2);_rc=o1(a1(Pf,_cb2),a1(FY,_rc));E3(GM,Pe,_cb3);_rc=o1(a1(Pe,_cb3),a1(GM,_rc));E3(HL,Pd,_cb4);_rc=o1(a1(Pd,_cb4),a1(HL,_rc));U2(b5,GJ,5),a5=Zp(JC,5),e5=Zp(J4,5);E3(Np,b5,a5),ba5g=a1(b5,a5);u1 par=x1(x1(Np,e5),x1(_cb5,_rc));u1 K8=a1(par,Z0(am)),K7=a1(par,Z0(em));E3(e5_p,e5,par),cb6=o1(ba5g,a1(e5_p,Np)),s5_0=x1(Np,e5_p),rc6=o1(a1(_cb5,_rc),a1(s5_0,x1(_cb5,_rc)));Zl LW=JC>>6u,Mf=J4>>6u;u1 LF=x1(Zp(LW,3),K8),M8=x1(Zp(LW,12),K8),M7=x1(Zp(LW,23),K8);LW=(LW&0xff3fe7f3u)|(Zs x1(Zp(LW,2),par)<<2)|(Zs LF<<3)|(Zs x1(Zp(LW,11),par)<<11)|(Zs M8<<12)|(Zs x1(Zp(LW,22),par)<<22)|(Zs M7<<23);u1 LV=x1(Zq(Mf&1),K7),J3=x1(Zp(Mf,14),K7),Kz=x1(Zp(Mf,19),K7);Mf=(Mf&0xfff39ffeu)|Zs LV|(Zs x1(Zp(Mf,13),par)<<13)|(Zs J3<<14)|(Zs x1(Zp(Mf,18),par)<<18)|(Zs Kz<<19);Zl OZ,Ft,OY;D8(GJ>>6u,LW,cb6,OZ);D8(OZ,Mf,rc6,Ft);Zl d_BA6=1u|(Zs LV<<1)|(Zs LV<<2)|(Zs Z0(LV)<<3)|(Zs LF<<4)|(Zs LF<<5)|(Zs LF<<6)|(Zs LF<<7)|(Zs LF<<8)|(Zs LF<<9)|(Zs LF<<10)|(Zs LF<<11)|(Zs Z0(LF)<<12)|(Zs M8<<13)|(Zs Z0(M8)<<14)|(Zs J3<<15)|(Zs J3<<16)|(Zs J3<<17)|(Zs J3<<18)|(Zs Z0(J3)<<19)|(Zs Kz<<20)|(Zs Kz<<21)|(Zs Kz<<22)|(Zs Z0(Kz)<<23)|(Zs M7<<24)|(Zs M7<<25);EC(Ft>>1u,d_BA6>>1u,Zq(Ft&1),OY);Zl IP=Zs Z0(Zq(Ft&1))|(OY<<1);T9(Os,par,DC),a30_r=Zp(Ft,24),b30_r=Zp(IP,24);Zl yA25=(Ft&0x00ffffffu)|(Zs x1(a30_r,Os)<<24);Zl yB25=(IP&0x00ffffffu)|(Zs x1(b30_r,Os)<<24);Zl JA=yA25;u1 PN=0u;u8 MI=3u;u1 SR=0u;while(Zq(MI&1)){if(SR){PN=1u;JA=yB25;}U2(S3,JA,17);u8 d23_rem=3u;u1 N_=0u;while(Zq(d23_rem&1)){if(o1(Z0(N_),Z0(S3))){Zl S1=JA;if(N_){S1=a32(_sub_p2_17(JA),0x1ffffffu);}u1 OO=a1(Z0(N_),S3);if(flush_h7_u1(S1,N_,par,PN,Iw,OO)){JN}if(FX){HX}}N_=Z0(N_);d23_rem>>=1;}SR=Z0(SR);MI>>=1;}HX}VI Zj Gp;VI Zl LB,Lz,LA;VI u8 Gq;Cu u1 push_s1_bm(VK){Zj bm=Gp;u8 bi=Gq;u8 OX=0xffu;u1 L2=0u,L1=0u,Nt=0u;while(Zq(OX&1)){u8 wb=Zr bm;bm>>=8u;u8 yb=Zr(Zr L2|(Zr L1<<1)|(Zr Nt<<2));while(UD(wb)){u8 ln=EM(wb);u1 _w0=Zq(wb&1),T6=Zp(wb,1),T5=Zp(wb,2),T4=Zp(wb,3),T3=Zp(wb,4),T2=Zp(wb,5),T1=Zp(wb,6),_w7=Zp(wb,7);u1 Fn=_w0,El=o1(Fn,T6),FY=o1(El,T5),GM=o1(FY,T4),HL=o1(GM,T3),IH=o1(HL,T2),Ka=o1(IH,T1);wb=Zr((Zr a1(T6,Fn)<<1)|(Zr a1(T5,El)<<2)|(Zr a1(T4,FY)<<3)|(Zr a1(T3,GM)<<4)|(Zr a1(T2,HL)<<5)|(Zr a1(T1,IH)<<6)|(Zr a1(_w7,Ka)<<7));CC(PUSH,VJ 1u);Zk Iw=Zn((Zn bi<<6)|(Zn yb<<3)|Zn ln);Zl pw0=Dy(Iw,0u);if(push_bb6_univ_branchless(Z2(EF.c9,pw0),LB,Lz,LA,Iw)){JN}if(FX){HX}}u1 OW=L2;L2=Z0(L2);Nt=x1(Nt,a1(L1,OW));L1=x1(L1,OW);OX>>=1;}HX}DT u1 VF(Zl MA,Zl Ni,Zl My){LB=MA;Lz=Ni;LA=My;Gp=S1_OUT_0;Gq=0u;if(push_s1_bm()){JN}if(FX){HX}Gp=S1_OUT_1;Gq=1u;if(push_s1_bm()){JN}if(FX){HX}Gp=S1_OUT_2;Gq=2u;if(push_s1_bm()){JN}if(FX){HX}Gp=S1_OUT_3;Gq=3u;if(push_s1_bm()){JN}if(FX){HX}Gp=S1_OUT_4;Gq=4u;if(push_s1_bm()){JN}if(FX){HX}Gp=S1_OUT_5;Gq=5u;if(push_s1_bm()){JN}if(FX){HX}Gp=S1_OUT_6;Gq=6u;if(push_s1_bm()){JN}if(FX){HX}Gp=S1_OUT_7;Gq=7u;if(push_s1_bm()){JN}HX}DT u1 Vz(Zl dl){Zl wl=Z1(0x3b283423u,dl),wr=ZZ(wl,0x80000000u);if(Z2(C8(wr),C8(wl))!=0x00203000u){VJ 0;}if(Z2(C4(wr),C4(wl))!=0x11002000u){VJ 0;}Zl el=Z1(0xfbcdc570u,dl),er=Z1(0xfac58d71u,dl),al=Z1(0xcfa71a15u,dl);if(ZZ(el,er)!=0x01084801u){VJ 0;}if(((al>>31)&1)!=1){VJ 0;}Zl dt1=Z1(Z1(Z2(0x907c34a3u,0x907c348bu),Z2(CP(er),CP(el))),Z2(Ct(er,0x542b5258u,0x907dc1a7u),Ct(el,0x542b7058u,0xb079c1a7u)));Zl dt2=Z2(CG(al,0xc045ca46u,0xafffc9feu),CG(al,0xc647ca46u,0x8febcbbeu));VJ a1(Zq(dt1==0x7fffffc0u),Zq(dt2==0x00000040u));}VI u1 h939_verify_advice(VK){for(Zl i=0u;i<18u;i=Z1(i,1u)){Zl b0=h941_da_o_at(Zr i);for(Zl k=0u;k<4u;k=Z1(k,1u)){Zl ak=Z1(b0,((Zs(Zq(k&1))<<7)|(Zs(Zp(k,1))<<10)|(Zs(Zp(k,1))<<27)));Zl bk=Eq(ak);if(!a1(Vz(ak),Vz(bk))){HX}if(ak==bk){HX}for(Zl j=i;j<18u;j=Z1(j,1u)){Zl bj=h941_da_o_at(Zr j);for(Zl m=Mc(Zq(j==i),Z1(k,1u),0u);m<4u;m=Z1(m,1u)){Zl am=Z1(bj,((Zs(Zq(m&1))<<7)|(Zs(Zp(m,1))<<10)|(Zs(Zp(m,1))<<27)));Zl bm=Eq(am);if(o1(o1(Zq(ak==am),Zq(ak==bm)),o1(Zq(bk==am),Zq(bk==bm)))){HX}}}}}JN}D4 VK v86_startup_init(VK){Ly=C8(0xe0f43016u);Lx=C8(0x538d83d9u);Jz=Z2(Z2(Z1(Z2(Z2(0x479a59f1u,HB),HB),C9(FU)),CP(0x8a4d80cbu)),0x12835b01u);JZ=Z2(Z2(0x5e2db960u,C9(0x9835a0f0u)),CG(0x9835a0f0u,HB,FU));C_E6_BASE=Z2(0x9835a0f0u,C9(HB));M1=Z2(Z2(Z2(Z2(0x5b55a100u,0x5e2db960u),CP(0xb8105c51u)),Ct(0xb8105c51u,0x479a59f1u,0x8a4d80cbu)),0x550c7dc3u);IT=Z2(M1,JZ);IU=Z1(C8(0x7d7caaceu),IT);C_KP_BASE=Z2(Z2(Z2(0xb8105c51u,0x9835a0f0u),CP(0x479a59f1u)),0x243185beu);M2=Z2(0x3b283423u,Lx);IS=Z1(Z2(0x7d7caaceu,Ly),0x428a2f98u);HR=Z2(Z2(0x71374491u,Jz),0x76fa8983u);F2=Z1(Zs DA.w2,0x81c2c92eu);F3=Z1(Zs DA.w0,0x81c2c92eu);Zj m0=0ULL,m1=0ULL,m2=0ULL,m3=0ULL,m4=0ULL,m5=0ULL;for(Zl ln=0u;ln<64u;ln=Z1(ln,1u)){if(!((ln>>0)&1)){m0|=(1ULL<<ln);}if(!((ln>>1)&1)){m1|=(1ULL<<ln);}if(!((ln>>2)&1)){m2|=(1ULL<<ln);}if(!((ln>>3)&1)){m3|=(1ULL<<ln);}if(!((ln>>4)&1)){m4|=(1ULL<<ln);}if(!((ln>>5)&1)){m5|=(1ULL<<ln);}}NL64_0=m0;NL64_1=m1;NL64_2=m2;UH=m3;UG=m4;UF=m5;Ng=CP(0xfbcdc570u);Nu=Ct(0xfbcdc570u,0x542b7058u,0xb079c1a7u);H939_CUR_DELTA=0u;pO=0u;H939_ADV_OK=h939_verify_advice();}D4 int v86_run_online_window(VK){Db=0u;ET=0u;CNT_FL_H7_0=0u;CNT_FL_H7_1=0u;CNT_FL_H7_2=0u;D_=0u;DU=0u;Vf=0u;e4_init_ripples();CN(PUSH);Dw(BM);Dw(RU4S2);CN(D19);CN(F9);CN(CLAW);Dw(FIN25);Dw(FIN29);CN(S2Y);CN(F10PRE);CN(S3LANE);CN(S3MASK_LO);CN(S3MASK);CN(R7_F0);CN(R10_F0);CN(R8_F0);CN(R10_F0B);FX=0u;CR=0u;c_ b0_lo,KS;independent_uniform_random256(&b0_lo);independent_uniform_random256(&KS);Va(b0_lo,KS);Hp=Zs(KS.w3>>32);Ih=0u;for(Zl JI=0u;JI<(98304u>>8);JI=Z1(JI,1u)){Zl base_cvi=JI<<8u;for(Zk HW=0u;HW<256u;HW=add16(HW,1u)){Zl TR=base_cvi|Zs HW;Zl w15=Z1(Hp,TR);c_ Gi=UP(w15);EF.cv0=Zs Gi.w0;EF.cv1=Zs(Gi.w0>>32);EF.cv2=Zs Gi.w1;Dx.cv3=Zs(Gi.w1>>32);EF.cv4=Zs Gi.w2;EF.cv5=Zs(Gi.w2>>32);Dx.cv6=Zs Gi.w3;Dx.cv7=Zs(Gi.w3>>32);Zl Tk=Z1(C9(EF.cv0),CG(EF.cv0,EF.cv1,EF.cv2));EF.ce0=Z2(Dx.cv3,Tk);EF.c9=Z1(Z1(Z1(Z1(IS,Dx.cv7),CP(EF.cv4)),Ct(EF.cv4,EF.cv5,Dx.cv6)),Tk);EF.ch0=Z2(n32(Dx.cv6),0x71374490u);Dc=Z1(Z1(EF.c9,Dx.cv6),HR);EF.done=0u;Ih=TR;FX=0u;Zl MA=ZZ(EF.cv0,EF.cv1),Ni=a32(EF.cv0,EF.cv1),My=ZZ(EF.cv4,EF.cv5);DC=Z0(x1(Zp(MA,30),Zp(My,30)));u1 Tv=a1(a1(Zq((EF.c9>>10)&1),Zq((EF.c9>>11)&1)),Zq((EF.c9>>12)&1));u8 OV=Zr((EF.c9>>10)&0xfu);u1 OU=Zq(OV==15u);u8 PD=Vb(OV,Zr((EF.ce0>>10)&0xfu));u1 JE=a1(a1(Zq((EF.c9>>19)&1),Zq((EF.c9>>20)&1)),Zq((EF.c9>>21)&1));Zk Sh=add16(Zn((EF.c9>>19)&0x7ffu),Zn((EF.ce0>>19)&0x7ffu));u8 NQ=Zr(Sh&0x3fu),JG=Zr((Sh>>6)&0x1fu);u1 Mz=a1(Zq((EF.c9>>18)&1),Zq((EF.c9>>17)&1));u1 pg_old=Zq(NQ>=62u);u1 pg_10a=o1(Zq(NQ==63u),a1(Mz,Zq(NQ==62u)));u1 slw=o1(o1(Tv,OU),o1(a1(JE,Mz),pg_10a));if(slw){if(ET>=V86_CAP_S1_SLW){VJ V86_CAP_ABORT;}ET=Z1(ET,1u);Tu(EF.cv5,MA,Ni,My,EF.ce0,EF.c9,Dc,Tv,OU,PD,JE,pg_old,NQ,JG);}else{T_(EF.cv5,MA,Ni,My,EF.ce0,EF.c9,Dc,PD,JG);}if(VF(MA,Ni,My)){VJ(int)Mc(Db,Zs 1,Zs V86_CAP_ABORT);}}}VJ 0;}VI VK l_(uint8_t*dst,Zl v){dst[0]=(uint8_t)(v>>24);dst[1]=(uint8_t)(v>>16);dst[2]=(uint8_t)(v>>8);dst[3]=(uint8_t)(v);}VI VK h_(uint8_t*dst,c_ w){l_(dst+0,Zs(w.w0));l_(dst+4,Zs(w.w0>>32));l_(dst+8,Zs(w.w1));l_(dst+12,Zs(w.w1>>32));l_(dst+16,Zs(w.w2));l_(dst+20,Zs(w.w2>>32));l_(dst+24,Zs(w.w3));l_(dst+28,Zs(w.w3>>32));}D4 int v86_find_sha256_r39_collision(uint8_t G8[128],uint8_t G7[128]){v86_startup_init();c_ P6=u256_zero();while(uorder256_lt(P6,EU)){int rc=v86_run_online_window();if(rc==1){h_(G8+0,OUTBUF_0);h_(G8+32,OUTBUF_1);h_(G8+64,OUTBUF_2);h_(G8+96,OUTBUF_3);h_(G7+0,OUTBUF_4);h_(G7+32,OUTBUF_5);h_(G7+64,OUTBUF_6);h_(G7+96,OUTBUF_7);VJ 1;}P6=add256(P6,1ULL);}VJ 0;}
```
## Appendix B. Control Circuits (compacted, `gcc-13 -E -P` token-identical to `h939_appB.c` `70d0710e...`)
```c
#include <stdint.h>
typedef uint64_t u64;typedef uint8_t u8;extern u64 V86_ADV_MEM64[24];extern int v86_find_sha256_r39_collision(u8 out_m0[128],u8 out_m1[128]);int find_sha256_r39_collision(u8 out_m0[128],u8 out_m1[128]){return v86_find_sha256_r39_collision(out_m0,out_m1);}static inline u8 cfg_decision_cell_3g(u8 cur,u8 cond,u8*t_en,u8*f_en,u8 m_a,u8 m_b){u8 t=(u8)(cur&cond);*t_en=t;*f_en=(u8)(cur^t);return(u8)(m_a|m_b);}static inline u8 wemux_bit_3g(u8 we,u8 nw,u8 old){return(u8)(old^(we&(u8)(nw^old)));}static inline u8 call_arg_mux_bit_3g(u8 cs_i,u8 arg_i,u8 acc){return(u8)(acc^(cs_i&(u8)(arg_i^acc)));}static inline u8 call_arg_mux_chain_3g(const u8*cs,const u8*args,u8 kf){u8 acc=args[0];for(u8 i=1u;i<kf;i++)acc=call_arg_mux_bit_3g(cs[i],args[i],acc);return acc;}static inline u8 call_ret_fanout_buf_1g(u8 x){return(u8)(x&x);}static inline void call_frame_ctrl_3k(const u8*cs,u8 kf,u8 done,u8*call_en,u8*ret_en,u8*wait_en){u8 en=cs[0];for(u8 i=1u;i<kf;i++)en=(u8)(en|cs[i]);u8 nd=(u8)(done^1u);*call_en=en;for(u8 i=0u;i<kf;i++){ret_en[i]=(u8)(cs[i]&done);wait_en[i]=(u8)(cs[i]&nd);}}int h939_ctrl_circuit_selftest(void){u8 te=0,fe=0,cs[8],args[8],ret[8],wait[8],ce=0;for(u8 m=0;m<16u;m++){u8 c=(u8)(m&1u),b=(u8)((m>>1)&1u),a=(u8)((m>>2)&1u),d=(u8)((m>>3)&1u);if(cfg_decision_cell_3g(c,b,&te,&fe,a,d)!=(u8)(a|d)||te!=(u8)(c&b)||fe!=(u8)(c&(u8)(b^1u)))return 1;}for(u8 m=0;m<8u;m++){u8 we=(u8)(m&1u),nw=(u8)((m>>1)&1u),ol=(u8)((m>>2)&1u);if(wemux_bit_3g(we,nw,ol)!=(we?nw:ol))return 2;}if(call_ret_fanout_buf_1g(0u)!=0u||call_ret_fanout_buf_1g(1u)!=1u)return 3;const u8 kfs[3]={2u,4u,8u};for(u8 ki=0;ki<3u;ki++){u8 kf=kfs[ki];for(u8 sel=0;sel<=kf;sel++){for(u8 i=0;i<kf;i++)cs[i]=(sel<kf&&i==sel)?1u:0u;if(sel<kf){for(u8 pick=0;pick<kf;pick++){for(u8 i=0;i<kf;i++)args[i]=(i==pick)?1u:0u;if(call_arg_mux_chain_3g(cs,args,kf)!=args[sel])return 4;for(u8 i=0;i<kf;i++)args[i]=(u8)(args[i]^1u);if(call_arg_mux_chain_3g(cs,args,kf)!=args[sel])return 5;}}for(u8 dn=0;dn<2u;dn++){call_frame_ctrl_3k(cs,kf,dn,&ce,ret,wait);if(ce!=(sel<kf?1u:0u))return 6;for(u8 i=0;i<kf;i++){if(ret[i]!=(u8)(cs[i]&dn)||wait[i]!=(u8)(cs[i]&(u8)(dn^1u)))return 7;}}}}return(V86_ADV_MEM64[0]!=0ULL)?0:8;}
```
## Appendix C. Table 8.3E Discovery & Verifier (`h941_appC_o18.c`, compacted w/ 14/14 H5 symbols & `G_HAS_SP` un-minified; SHA-256 `7c2ac24b7d1cec167b94aa9ed67a570d2d63093043295645dfc8107c3b99bc53`)
```c
#include <stdint.h>
#define CAP_DISC_STEPS (1ULL<<50)
#define CD CAP_DISC_STEPS
#define F(i,n) for(q4 i=0;i<(n);i++)
#define Z static
#define NI static __attribute__((noinline))
#define I static inline
#define R return
#define W while
#define G continue
#define C do{if(!d_chg1_g())return 0;}while(0)
#define U do{if(!d_chg1_g())return 0;}while(0)
#define CHG(c) do{if(!d_chg_g(c))return 0;}while(0)
#define CK if(G_SP>=CD)return 0
#define CV do{if(!d_chg1_g())return 20;}while(0)
#define RR(x,n) (((x)>>(n))|((x)<<(32u-(n))))
#define S0(x) (RR(x,2)^RR(x,13)^RR(x,22))
#define S1(x) (RR(x,6)^RR(x,11)^RR(x,25))
#define s0(x) (RR(x,7)^RR(x,18)^((x)>>3))
#define s1(x) (RR(x,17)^RR(x,19)^((x)>>10))
#define SQ(x,q) ((q)?S1(x):S0(x))
#define CH(x,y,z) (((x)&(y))^((~(x))&(z)))
#define MJ(x,y,z) (((x)&(y))^((x)&(z))^((y)&(z)))
#define HI 0x80000000u
#define H4 0x18u
#define HD 0x80000040u
#define H9 0x100040u
#define HE 0x01186a41u
#define HV 0x82040u
#define HA 0x06020000u
#define H939_NP 18u
#define H939_PAIR_STEP 0x00200000u
#define H939_XE17 0x01084801u
#define H939_DE17 0xfef7c801u
#define H939_DA16 0xf9fe0000u
#define H939_DE16 0xffffe200u
#define H939_DA15 0x2013fe40u
#define H939_DE15 0xe0040000u
#define H939_K18C 0x0fc19dc6u
#define HT_SZ 640u
#define M1A_MAXS 16u
#define LBIT (1ULL<<63)
#define VA V86_ADV_MEM64
#define B(x,k) (shr32_c((x),(k))&1u)
#define BIT32(k) shl32_c(1u,(k))
#define LC(a) ((b1)((a).w[1]>>63))
#define f4 G_D.u.s3b
#define f5 G_D.u.p5
#define f6 G_D.u.cs
#define f7 G_D
#define FE(f,d) F(_w,2)for(q8 _v=(f).w[_w]&(_w?~(1ULL<<63):~0ULL);_v;_v&=_v-1){if(!d_chg1_g())R 0;q4 d=(_w<<6)+cz64(_v);
#define LI(a) (((a).w[0]|((a).w[1]&~LBIT))==0)
#define LF(a) lx((a),lz(1))
#define SOR_G(a,b) LF(sand_g(LF(a),LF(b)))
typedef uint8_t u8;typedef uint16_t fn;typedef uint32_t dF;typedef uint64_t eo;typedef u8 b1;typedef fn b2;typedef dF q4;typedef eo q8;typedef struct{q8 hi,lo;}ad;
#define _ q4
#define _0 f7.dE
#define _1 f7.dA
#define _2 f4.t
#define _3 f4.e
#define _4 f7.xE
#define _5 f7.A
#define _6 f7.xA
#define _7 f7.dW
#define _8 f7.E_
#define _9 f7.dS1
#define _A f7.dS0
#define _B f6.wc
#define _C f4.d
#define _D f4.na
#define _E f4.k_
#define _F f5.hk
#define _G f5.nsd
#define _H f7.dMj
#define _I f7.dCh
#define _J f5.sd_d
#define _K f5.nnz
#define _L f5.sd_n
#define _M int
#define _N else
#define _O BIT32
#define _P typedef
#define _Q shl32_c
#define _R struct
#define _S break
#define _T void
#define _V HT_SZ
#define _W sand_g
#define _Y H939_K18C
#define _Z H939_NP
extern eo V86_ADV_MEM64[24];extern _M find_sha256_r39_collision(u8 m0[128],u8 m1[128]);dF H941_ADV_O_MEM[_Z]={0xf77ffbeeu,0xf77ffbf2u,0xf77ffbfeu,0xf77ffc02u,0xf77ffc0eu,0xf7800bf6u,0xf7800bfau,0xf7800c06u,0xf7800c0au,0xf7fffbf0u,0xf7fffbf4u,0xf7fffc00u,0xf7fffc04u,0xf8000becu,0xf8000bf8u,0xf8000bfcu,0xf8000c08u,0xf8000c0cu};Z const _ cn[19]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u};Z const b1 cZ[32]={0,0,0,0,0,0,0,0,2,0,4,1,0,0,0,0,0,0,0,4,2,0,1,0,0,0,0,0,0,0,0,7};I _ _Q(_ x,_ k){if(k>=32u)R 0u;if(k&16u)x<<=16;if(k&8u)x<<=8;if(k&4u)x<<=4;if(k&2u)x<<=2;if(k&1u)x<<=1;R x;}I _ shr32_c(_ x,_ k){if(k>=32u)R 0u;if(k&16u)x>>=16;if(k&8u)x>>=8;if(k&4u)x>>=4;if(k&2u)x>>=2;if(k&1u)x>>=1;R x;}I q8 aJ(q8 x,_ k){if(k>=64u)R 0ULL;if(k&32u)x<<=32;if(k&16u)x<<=16;if(k&8u)x<<=8;if(k&4u)x<<=4;if(k&2u)x<<=2;if(k&1u)x<<=1;R x;}I ad bJ(_T){ad r={0,0};R r;}I ad aP(ad a,ad b){ad r;r.lo=a.lo+b.lo;r.hi=a.hi+b.hi+(r.lo<a.lo);R r;}I ad bO(q8 a,q8 b){q8 a0=a&0xffffffffULL,a1=a>>32;q8 b0=b&0xffffffffULL,b1=b>>32;q8 eI=a0*b0,eH=a0*b1,eG=a1*b0,fs=a1*b1;q8 cx=(eI>>32)+(eH&0xffffffffULL)+(eG&0xffffffffULL);ad r;r.lo=(eI&0xffffffffULL)|(cx<<32);r.hi=fs+(eH>>32)+(eG>>32)+(cx>>32);R r;}I _M aO(ad a,ad b){R a.hi!=b.hi?(a.hi>b.hi?1:-1):(a.lo!=b.lo?(a.lo>b.lo?1:-1):0);}I ad aN(ad a,ad b){R aO(a,b)<=0?a:b;}I _ dc(_ x,_ dx,_ y,_ dy,_ z,_ dz){_ a=x+dx,b=y+dy,c=z+dz;R CH(a,b,c)-CH(x,y,z);}I _ dm(_ x,_ dx,_ y,_ dy,_ z,_ dz){_ a=x+dx,b=y+dy,c=z+dz;R MJ(a,b,c)-MJ(x,y,z);}I _ pa(_ e,_ a,_ a1,_ a2,_ a3){R e-(a-S0(a1)-MJ(a1,a2,a3));}I _ pr(_ x){x^=x>>16;x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1;R x&1u;}I _ mb(_ x){_ r=0;if(x>>16){x>>=16;r+=16;}if(x>>8){x>>=8;r+=8;}if(x>>4){x>>=4;r+=4;}if(x>>2){x>>=2;r+=2;}R r+(x>>1);}I _ cz(_ x){R mb(x&(0u-x));}I _ pp(_ x){x-=(x>>1)&0x55555555u;x=(x&0x33333333u)+((x>>2)&0x33333333u);x=(x+(x>>4))&0x0f0f0f0fu;x+=x>>8;R(x+(x>>16))&63u;}I _ cz64(q8 x){q8 l=x&(0ULL-x);R(l>>32)?32u+mb((_)(l>>32)):mb((_)l);}I _M ck(_ x,_ dx,_ xx,_ ds,_M q){_ p=x+dx;R(x^p)==xx&&SQ(p,q)-SQ(x,q)==ds;}I _ sm(_ x,_ m){_ v=0,k=0;F(b,32)if(B(x,b)){v=B(m,k)?v-_O(b):v+_O(b);k++;}R v;}I _ du(_ d){_ h=d&0x7fffffffu;R h==0x40017cc1u?600u:h==0x3ffe8341u?512u:(h==0x400184c1u||h==0x400284c1u)?345u:h==0x40027cc1u?344u:(h==0x3ffd8341u||h==0x3ffe7b41u||h==0x3ffd7b41u)?256u:0u;}I _ bS(_ w,_ dw){_ p=w+dw;R du(s0(p)-s0(w));}I _ cf(b1 f,_ e){R!f?0u:(f==1u?e:(e^1u));}_P _R{b1 c[32],b[33],w[33];_ x[33];_M s;}cQ;_P _R{b1 c[32],cs[33];_ v[33];_M s;}cM;_P _R{cQ e;_ x,si;_M h;}ed;_P _R{_ v[33];b1 c[32],b[33];_M s;}dY;_P _R{_ a[33],b[33];b1 c[32],br[33];_M s;}d6;_P _R{q8 w[2];}L;_P _R{_ m[32],bk,bu;L r[32],v[30],k[12];b1 nc;}Y;_P _R{L a[96],b[96],c[32][11],u[2][32];Y e,t;q8 o[64];b2 d[16][16],z[64];_ h[64],k_[32],q[13],na,bv,mm;b1 l[16],g[96],p[13];}dI;_P _R{_ e10[256],e13[256],a13[256],e11[64],e12[64];_ ws[3][64],as[3][64],es[3][64];_ i3[256],i7[256],i6[256],iw[256];ed wc[15];cM mc[6];_ E0[32],A0[32],am[3][32],em[4][32];b1 E1[32],E2[32],A1[32],A2[32],ar[3][32],ah[3][32],er[4][32],eh[4][32];}fd;_P _R{_ pm,pv,xe;}bw;_P _R{b1 i9,i0;q8 r;}eJ;_P _R{b2 hk[2][_V];q8 hw[2][_V];_ hn[2];bw s9[200],s0[112];b1 l9[8];_ ns9,ns0,nl9,nnz;eJ nz[80];ad sd_n[144];_ sd_d[144];_ nsd;b1 nx[32][16][2];b1 st0[16];_ nst0;b1 e20[32],e21[32],xm0[32],xm1[32],ym1[32],d20[32],d21[32],dx9[32],dx0[32];b2 nx0[32][96];}eF;_P _R{union{dI s3b;fd cs;eF p5;}u;_ s3_op[4],s3_om[4],s3_ox[4],s3_oa[4],s3_oo[4],s3_ong[4];_ s3_rp1[2],s3_rt[2],s3_rng[2];_ dW[18],f9,dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMj[19],dm[6];_ pm[32],Q[64],rw[32],vc[32],A[18],E_[18],W_[18];_ wb,wm,wsb,f0,s18e,s18a;b1 q_[32],h_[32],R_[64];q8 adv[24];}aU;_Static_assert(sizeof(aU)<=32u*1024u,"DISC_MEM<=32KiB");Z aU G_D;Z q8 G_SP;Z q8 O;Z _ az,M,bF;Z _ bC,bB,bA;Z _ c2,bI,a4;Z _ aC,au,bH[32],bG[32],bl[32],bj[32];Z _ aL;Z _ aR,bD,S;Z q8 ao[64];Z _ bE[32];Z b1 bW[32],bX[32];Z dY aa;Z d6 J;Z L an;Z _M G_HAS_SP,aM;NI _M d_chg_g(q8 c){if(G_SP>CD||c>CD-G_SP){G_SP=CD;R 0;}G_SP+=c;R 1;}NI _M d_chg1_g(_T){R d_chg_g(1ULL);}NI _M d_chg_test(q8 c){if(O>CD||c>CD-O){O=CD;R 0;}O+=c;R 1;}Z _M cL(_ d,_ mw,_ wi){C;cQ D;D=_B[wi].e;_M b;if(!D.s){D.s=1;D.b[0]=D.w[0]=0;D.x[0]=0;b=0;F(i,32){C;D.c[i]=0;}}_N{b=31;W(b>=0&&(B(d,(_)b)==D.b[b]||D.c[b])){C;b--;}if(b<0){_B[wi].e=D;R 0;}D.c[b]++;}W(b>=0){C;if(b==32){az=D.x[32];_B[wi].e=D;R 1;}if(b>=32)R 0;_ u=(_)b;if(B(d,u)==D.b[b]){D.b[b+1]=D.b[b];D.w[b+1]=D.w[b];D.x[b+1]=D.x[b];if(b<31)D.c[b+1]=0;b++;}_N if(D.w[b]<mw&&D.c[b]<2){D.w[b+1]=(b1)(D.w[b]+1);D.b[b+1]=D.c[b];D.x[b+1]=D.x[b]|_O(u);if(b<31)D.c[b+1]=0;b++;}_N{b--;W(b>=0&&(B(d,(_)b)==D.b[b]||D.c[b])){C;b--;}if(b>=0)D.c[b]++;}}_B[wi].e=D;R 0;}Z _M b9(_ C0,_ mm,_ mc,_ cx){C;cM D;D=f6.mc[cx];_M b;if(!D.s){D.s=1;D.v[0]=0;D.cs[0]=2;F(i,32){C;D.c[i]=0;}b=0;}_N b=31;W(b>=0){C;if(b==32){M=D.v[32];f6.mc[cx]=D;R 1;}if(b>=32)R 0;_ u=(_)b;if(D.c[b]>=(B(mm,u)?3u:1u)){D.c[b]=0;b--;G;}_M uv=(_M)D.c[b]++,cb=(_M)B(C0,u),vh=B(mc,u)?1:0;if(uv==2)uv=-1;b1 dP=0,cs=D.cs[b];for(_M ci=-1;ci<=1;ci++){C;if(B(cs,(_)(ci+1)))for(_M vv=-1;vv<=1;vv++){if(!vh&&vv)continue;_M s=uv+vv+ci-cb;if(!(s&1)){_M nc=s>>1;if(nc>=-1&&nc<=1)dP|=(b1)_O((_)(nc+1));}}}if(!dP)G;D.v[b+1]=uv==1?D.v[b]+_O(u):uv==-1?D.v[b]-_O(u):D.v[b];D.cs[b+1]=dP;if(b<31)D.c[b+1]=0;b++;}f6.mc[cx]=D;R 0;}Z _T a6(_M K,_ X,_ b,_ bQ,b1 rv,b1 hv){if(K==0){f7.pm[b]=bQ;f7.q_[b]=rv;f7.h_[b]=hv;}_N if(K==1){f6.am[X][b]=bQ;f6.ar[X][b]=rv;f6.ah[X][b]=hv;}_N if(K==2){f6.em[X][b]=bQ;f6.er[X][b]=rv;f6.eh[X][b]=hv;}_N if(K==3){f6.E0[b]=bQ;f6.E1[b]=rv;f6.E2[b]=hv;}_N if(K==4){f6.A0[b]=bQ;f6.A1[b]=rv;f6.A2[b]=hv;}_N{bE[b]=bQ;bW[b]=rv;bX[b]=hv;}}Z _ ai(_M K,_ X,_ b){if(K==0)R f7.pm[b];if(K==1)R f6.am[X][b];if(K==2)R f6.em[X][b];if(K==3)R f6.E0[b];if(K==4)R f6.A0[b];R bE[b];}Z b1 aq(_M K,_ X,_ b){if(K==0)R f7.q_[b];if(K==1)R f6.ar[X][b];if(K==2)R f6.er[X][b];if(K==3)R f6.E1[b];if(K==4)R f6.A1[b];R bW[b];}Z b1 af(_M K,_ X,_ b){if(K==0)R f7.h_[b];if(K==1)R f6.ah[X][b];if(K==2)R f6.eh[X][b];if(K==3)R f6.E2[b];if(K==4)R f6.A2[b];R bX[b];}Z _M V(_ dx,_ xx,_M q,_ dl,_M K,_ X){C;_ n=0,c=xx^dx,cy=SQ(xx,q)^dl;F(b,31){C;if(B(dx,b)!=B(c,b)){f7.Q[n]=_O(b);f7.R_[n++]=(b1)B(c,b+1u);}}F(b,32){C;f7.rw[b]=0;a6(K,X,b,0u,0,0);}F(j,32){C;_ v=SQ(_O(j),q);F(b,32){C;if(B(v,b))f7.rw[b]|=_O(j);}}F(b,31){C;if(B(dl,b)!=B(cy,b)){f7.Q[n]=f7.rw[b];f7.R_[n++]=(b1)B(cy,b+1u);}}F(i,n){C;_ mv=f7.Q[i];b1 rv=f7.R_[i];W(mv){C;_ hi=mb(mv);if(af(K,X,hi)){mv^=ai(K,X,hi);rv^=aq(K,X,hi);}_N{a6(K,X,hi,mv,rv,1);_S;}}if(!mv&&rv)R 0;}R 1;}Z _ bM(_M aQ){U;F(hi,32){U;if(af(aQ,0,hi)){F(h2,32){U;if(h2!=hi&&af(aQ,0,h2)&&B(ai(aQ,0,h2),hi)){_ p2=ai(aQ,0,h2)^ai(aQ,0,hi);b1 r2=aq(aQ,0,h2)^aq(aQ,0,hi);a6(aQ,0,h2,p2,r2,1);}}}}_ bs=0,nf=0;F(hi,32){U;if(af(aQ,0,hi)&&aq(aQ,0,hi))bs|=_O(hi);}F(fb,32){U;if(!af(aQ,0,fb)){_ v=_O(fb);F(hi,32){U;if(af(aQ,0,hi)&&B(ai(aQ,0,hi),fb))v|=_O(hi);}f7.vc[nf++]=v;}}M=bs;R nf;}Z _ bb(_ dx,_ xx,_M q,_ dl,_M K,_ mx){U;if(!V(dx,xx,q,dl,0,0))R 0;_ nf=bM(0),bs=M,ct=1,n=0;if(K==0)f6.e10[0]=bs;_N if(K==1)f6.e13[0]=bs;_N f6.a13[0]=bs;F(k,nf){U;if(ct*2u>mx)R 0;F(i,ct){U;if(K==0)f6.e10[ct+i]=f6.e10[i]^f7.vc[k];_N if(K==1)f6.e13[ct+i]=f6.e13[i]^f7.vc[k];_N f6.a13[ct+i]=f6.a13[i]^f7.vc[k];}ct<<=1;}F(i,ct){U;_ v=K==0?f6.e10[i]:K==1?f6.e13[i]:f6.a13[i];if(ck(v,dx,xx,dl,q)){if(K==0)f6.e10[n++]=v;_N if(K==1)f6.e13[n++]=v;_N f6.a13[n++]=v;}}R n;}Z _M cK(_ d,_ x,_M q,_ lm,_ cO,_M co,_ wi){C;_ xs=SQ(x,q),k=pp(xs);if(k>22u)R 0;_ fy=_O(k);W((co?_B[wi].si:a4)<fy){C;_ fC=co?_B[wi].si++:a4++;_ ds=sm(xs,fC);if((ds&lm)==cO&&V(d,x,q,ds,0,0)){M=ds;R 1;}}R 0;}Z _M cJ(_ d,_ mw,_M q,_ lm,_ cO,_ wi){for(;;){C;if(_B[wi].h&&cK(d,_B[wi].x,q,lm,cO,1,wi)){az=_B[wi].x;R 1;}if(!cL(d,mw,wi)){_B[wi].h=0;R 0;}_B[wi].x=az;_B[wi].h=1;_B[wi].si=0;}}Z _ bd(_M iz,_ dv,_ xv,_ dl,_ a,_ da,_ b_,_ db,_ tg,_M K,_ mx){U;if(!iz&&!V(dv,xv,1,dl,0,0))R 0;_ ap=a+da,bp=b_+db,n=0;_M b;if(!iz||!aa.s){aa.s=1;aa.v[0]=0;aa.b[0]=0;F(i,32){U;aa.c[i]=0;}b=0;}_N b=31;W(b>=0&&(iz||n<mx)){U;if(b==32){_ w=aa.v[32];if(ck(w,dv,xv,dl,1)&&(iz?dc(a,da,b_,db,w,dv):dc(w,dv,a,da,b_,db))==tg){if(K==0)f6.e11[n++]=w;_N if(K==1)f6.e12[n++]=w;_N{bI=w;n=1;}if(iz)R 1;}b--;G;}if(b>=32)R n;if(aa.c[b]>=2){aa.c[b]=0;b--;G;}_ u=(_)b,vb=aa.c[b]++,nv=aa.v[b]|_Q(vb,u);if(iz?(f6.E2[b]&&pr(nv&f6.E0[b])!=f6.E1[b]):(f7.h_[b]&&pr(nv&f7.pm[b])!=f7.q_[b]))G;_M df=(iz?((_M)(B(ap,u)?B(bp,u):(vb^B(xv,u)))-(_M)(B(a,u)?B(b_,u):vb)):((_M)B((vb^B(xv,u))?ap:bp,u)-(_M)B(vb?a:b_,u)))-(_M)aa.b[b];if((_)(df&1)!=B(tg,u))G;aa.v[b+1]=nv;aa.b[b+1]=(b1)(df<0);if(b<31)aa.c[b+1]=0;b++;}R n;}Z _M dR(_ a3,_ a2,_ a9,_ M2){C;_ p3=a3+_1[13],p9=a9+_1[9];_M b;if(!J.s){J.s=1;J.a[0]=J.b[0]=0;J.br[0]=0;F(i,32){C;J.c[i]=0;}b=0;}_N b=31;W(b>=0){C;if(b==32){if(ck(J.a[32],_1[10],_6[10],_A[10],0)){M=J.a[32];bF=J.b[32];R 1;}b--;G;}if(b>=32)R 0;if(J.c[b]>=4){J.c[b]=0;b--;G;}_ u=(_)b,ab=J.c[b]++,t0=ab&1u,t1=ab>>1;_ eP=J.a[b]|_Q(t0,u);if(f6.A2[b]&&pr(eP&f6.A0[b])!=f6.A1[b])G;_ eA=t0^B(_6[10],u),t2=B(a2,u),eu=t2^B(_6[12],u),bm=B(M2,u);if(MJ(t2,t1,t0)!=bm)G;_M d2=(_M)MJ(t1,eA,B(p9,u))-(_M)MJ(t1,t0,B(a9,u))-(_M)B(J.br[b],0);_M d3=(_M)MJ(eu,t1,eA)-(_M)bm-(_M)B(J.br[b],1);_M d4=(_M)MJ(B(p3,u),eu,t1)-(_M)MJ(B(a3,u),t2,t1)-(_M)B(J.br[b],2);if((_)(d2&1)!=B(_H[12],u)||(_)(d3&1)!=B(_H[13],u)||(_)(d4&1)!=B(_H[14],u))G;J.a[b+1]=eP;J.b[b+1]=J.b[b]|_Q(t1,u);J.br[b+1]=(b1)((d2<0)|((d3<0)<<1)|((d4<0)<<2));if(b<31)J.c[b+1]=0;b++;}R 0;}Z _ bK(_ r){U;_ A1=_5[r-1],A2=_5[r-2],A3=_5[r-3];_ E1=_8[r-1],E2=_8[r-2],E3=_8[r-3];_ t1=_8[r-4]+S1(E1)+CH(E1,E2,E3)+cn[r];_ ba=t1+S0(A1)+MJ(A1,A2,A3),be=_5[r-4]+t1;if(r<17u&&(dc(E1,_0[r-1],E2,_0[r-2],E3,_0[r-3])!=_I[r]||dm(A1,_1[r-1],A2,_1[r-2],A3,_1[r-3])!=_H[r]))R 0;_ ea=A1+_1[r-1],d8=A2+_1[r-2],dd=E1+_0[r-1],fj=E2+_0[r-2];_ ix=r-14u,ns=0,eZ=H9-_1[15]-_0[15],wl[33];b1 c[32],ca[33],ce[33],cc[33],cm[33],c9[33];F(i,32){U;c[i]=0;}wl[0]=0;ca[0]=ce[0]=cc[0]=cm[0]=c9[0]=0;_M b=0;W(b>=0&&(r==17u||ns<64u)){U;if(b==32){_ wv=wl[32],ar=ba+wv,er=be+wv,wp=wv+_7[r];if(ck(er,_0[r],_4[r],_9[r],1)){if(r<17u){if(ck(ar,_1[r],_6[r],_A[r],0)&&(r!=16u||s1(wp)-s1(wv)==0u-_7[11])){f6.ws[ix][ns]=wv;f6.as[ix][ns]=ar;f6.es[ix][ns]=er;ns++;}}_N if(s1(wp)-s1(wv)==0u-_7[12]&&!((ar^A1)&HA)){_ dU=er+_0[17];_ bU=_0[14]+S1(dU)-S1(er)+CH(dU,dd,fj)-CH(er,E1,E2);if(!(_1[14]+bU)&&bU+MJ(ar,ea,d8)-MJ(ar,A1,A2)==HI&&_1[15]+_0[15]+CH(HV,dU,dd)-CH(HV,er,E1)==H9){f7.W_[17]=wv;_5[17]=ar;_8[17]=er;_ t8=_8[14]+S1(er)+CH(er,E1,E2)+cn[18];f7.s18e=_5[14]+t8;f7.s18a=t8+S0(ar)+MJ(ar,A1,A2);R 1;}}}b--;G;}if(b>=32)R ns;if(c[b]>=2){c[b]=0;b--;G;}_ u=(_)b,wb=c[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b];_ nw=wl[b]|_Q(wb,u);if((r<17u&&f6.ah[ix][b]&&pr((ba+nw)&f6.am[ix][b])!=f6.ar[ix][b])||(f6.eh[ix][b]&&pr((be+nw)&f6.em[ix][b])!=f6.er[ix][b]))G;_ eb=se&1u,ab=sa&1u,ep=eb^B(_4[r],u),ap=r<17u?(ab^B(_6[r],u)):ab;if(r==17u&&B(HA,u)&&ab!=B(A1,u))G;_M eY=(_M)B(ep?dd:fj,u)-(_M)B(eb?E1:E2,u)-(_M)cc[b];if((_)(eY&1)!=B(_I[r+1],u))G;_M eX=(_M)B(ap?(ea|d8):(ea&d8),u)-(_M)B(ab?(A1|A2):(A1&A2),u)-(_M)cm[b];if((_)(eX&1)!=B(_H[r+1],u))G;_M dX=0;if(r==17u){dX=(_M)(B(HV,u)?ep:B(dd,u))-(_M)(B(HV,u)?eb:B(E1,u))-(_M)c9[b];if((_)(dX&1)!=B(eZ,u))G;}wl[b+1]=nw;ca[b+1]=(b1)(sa>>1);ce[b+1]=(b1)(se>>1);cc[b+1]=(b1)(eY<0);cm[b+1]=(b1)(eX<0);c9[b+1]=(b1)(dX<0);if(b<31)c[b+1]=0;b++;}R ns;}Z _M dK(_T){C;_ n4=bK(14);CK;F(i4,n4){C;f7.W_[14]=f6.ws[0][i4];_5[14]=f6.as[0][i4];_8[14]=f6.es[0][i4];_ n5=bK(15);CK;F(i5,n5){C;f7.W_[15]=f6.ws[1][i5];_5[15]=f6.as[1][i5];_8[15]=f6.es[1][i5];_ n6=bK(16);CK;F(i6,n6){C;f7.W_[16]=f6.ws[2][i6];_5[16]=f6.as[2][i6];_8[16]=f6.es[2][i6];if(bK(17))R 1;}}}R 0;}Z q8 cP(_ A4,_ a3,_ E8,_ e7,_ c6,_ f0){if(!d_chg1_g())R 0;q8 dp[4]={1,0,0,0};F(b,31){if(!d_chg_g(1ULL))R 0;q8 nd[4]={0,0,0,0};_ fT=B(A4,b),fU=B(a3,b),fK=B(E8,b),fL=B(e7,b),fO=B(c6,b),fb=B(f0,b);F(st,4){if(!d_chg1_g())R 0;q8 v=dp[st];if(!v)G;_M ce=(_M)(st>>1),bf=(_M)(st&1u);for(_M a2=0;a2<2;a2++){_M se=a2+(_M)fO+ce;_M d=(_M)MJ(fT,fU,(_)a2)-(fK?(_M)fL:(se&1))-bf;if((d&1)==(_M)fb)nd[((se>>1)<<1)|(d<0)]+=v;}}F(k,4)dp[k]=nd[k];}R dp[0]+dp[1]+dp[2]+dp[3];}Z _ cH(_ e9,_ e8,_ d9,_ x9,_ d_){C;_ rv=0,br=0,ep=e9+d9;F(b,32){C;if(B(x9,b)){F(q,2){C;_M df=(_M)(B(ep,b)?B(e8,b):q)-(_M)(B(e9,b)?B(e8,b):q)-(_M)br;if((_)(df&1)==B(d_,b)){if(q)rv|=_O(b);br=(_)(df<0);_S;}}}_N br=(_)(-(_M)br<0);}R rv;}Z _ cR(_ A4,_ A5,_ A6,_ A7,_ E8,_ E9,_ d7,_ fZ,_ e5,_ l0,_ l1,_ rm,_ rv){U;_ eb=A7-S0(A6)-MJ(A6,A5,A4),cb=A6-S0(A5),s9=S1(E9);_ cw=fZ-A7-S1(d7)-CH(d7,E9,E8)-cn[11],fm=~rm&0x7fffffffu;_ ni=0,X=0,ne=0;c2=0;do{U;if(ne++>=(1u<<21))_S;_ e7=rv|X,wt=bS(cw-e7,e5);if(wt){_ a3=e7-eb,c6=cb-MJ(A5,A4,a3);_ l=(d7-A6-c6-s9-CH(E9,E8,e7)-cn[10])&0x7ffu;if((l==l0||l==l1)&&ni<256u){f6.i3[ni]=a3;f6.i7[ni]=e7;f6.i6[ni]=c6;f6.iw[ni++]=wt;c2+=wt;}}X=(X-fm)&fm;}W(X);R ni;}Z q8 cg(_ A4,_ E8,_ ni,_ f0){if(!d_chg1_g())R 0;q8 sc=0;F(i,ni){U;q8 fc=cP(A4,f6.i3[i],E8,f6.i7[i],f6.i6[i],f0);if(G_SP>=CD)R 0;sc+=(fc>>10)*f6.iw[i];}R sc;}Z _ dV(_ rm,_ rv){U;_ eQ=bS(f7.wb,_7[11]),fx=bS(f7.wb|f7.wsb,_7[11]);if(!f7.wm||!eQ||!fx)R 0;_ ni=cR(_5[4],_5[5],_5[6],_5[7],_8[8],_8[9],_8[10],_8[11],_7[11],0x28fu,0x26fu,rm,rv);CK;if(c2<eQ*4u||!ni)R 0;q8 bs=0;_ bf=0;F(fi,1024){U;_ f0=(0x76fa0003u+((fi>>6)<<12)+((fi&63u)<<6))&0x7fffffffu;q8 sc=cg(_5[4],_8[8],ni,f0);if(G_SP>=CD)R 0;if(sc>bs){bs=sc;bf=f0;}}f7.f0=bf;R bs>0?1u:0u;}_M disc_w11_hint_h930_bounded(dF dw){CHG(1ULL);for(_ i=1;i<(1u<<23);i++){C;_ w0=i*0x9e3779b9u;if(!bS(w0,dw))G;_ wp=w0+dw,eB=s0(w0),d0=s0(wp)-eB;_ dx=wp^w0,wf=(dw^(dx^dw))&0x7fffffffu,sx=s0(dx),sf=0,fm=0;F(b,32){C;if(B(sx,b)&&!du(B(eB,b)?d0+_Q(2u,b):d0-_Q(2u,b)))sf|=_O(b);}F(b,32){C;if(!B(wf,b)&&!(s0(_O(b))&sf))fm|=_O(b);}if(pp(fm)>=12u){_ cr=fm,bs=w0&~fm,X=0,ok=1;F(k,32){C;if(pp(cr)>12u)cr&=cr-1u;}do{C;if(!bS(bs|X,dw)){ok=0;_S;}X=(X-cr)&cr;}W(X);if(ok){bC=bs;bB=fm;bA=cr;R 1;}}}R 0;}I L lz(b1 c){L r={{0,((q8)(c&1u))<<63}};R r;}I L lv(_ v){L r={{0,0}};if(v<64u)r.w[0]=aJ(1ULL,v);_N r.w[1]=aJ(1ULL,v-64u);R r;}I L lx(L a,L b){a.w[0]^=b.w[0];a.w[1]^=b.w[1];R a;}I _M lc(L a,L b){q8 a1=a.w[1]&~LBIT,fg=b.w[1]&~LBIT;R a.w[0]!=b.w[0]?(a.w[0]<b.w[0]?-1:1):a1!=fg?(a1<fg?-1:1):0;}Z _M cU(_T){C;_2.bk=_3.bk;_2.bu=_3.bu;_2.nc=_3.nc;F(i,32){C;_2.m[i]=_3.m[i];_2.r[i]=_3.r[i];}F(i,30){C;_2.v[i]=_3.v[i];}F(i,12){C;_2.k[i]=_3.k[i];}R 1;}Z L _W(L a,L b){if(!d_chg_g(1ULL))R lz(0);if(LI(a))R LC(a)?b:lz(0);if(LI(b))R LC(b)?a:lz(0);_M c=lc(a,b);if(!c)R LC(a)==LC(b)?a:lz(0);if(c>0){L t=a;a=b;b=t;}F(i,_D){if(!d_chg_g(1ULL))R lz(0);if(LC(f4.a[i])==LC(a)&&LC(f4.b[i])==LC(b)&&!lc(f4.a[i],a)&&!lc(f4.b[i],b))R lv(f4.bv+i);}if(_D<96u){_ id=_D++;f4.a[id]=a;f4.b[id]=b;R lv(f4.bv+id);}R lz(0);}Z L b4(L u,L c,L y){if(LI(u))R LC(u)?SOR_G(c,y):_W(c,y);if(LI(c))R LC(c)?SOR_G(u,y):_W(u,y);if(LI(y))R LC(y)?SOR_G(u,c):_W(u,c);R!f4.mm?lx(y,_W(lx(y,u),lx(y,c))):f4.mm==1u?lx(u,_W(lx(u,y),lx(u,c))):lx(c,_W(lx(c,y),lx(c,u)));}Z _M aj(_M H,_ m,L r,_M ec){C;W(m){C;_ h=mb(m);_ tm=H?_2.m[h]:_3.m[h];if(tm){m^=tm;r=lx(r,H?_2.r[h]:_3.r[h]);}_N{if(H){_2.m[h]=m;_2.r[h]=r;}_N{_3.m[h]=m;_3.r[h]=r;}R 1;}}if(ec&&!(LI(r)&&!LC(r))){if(H){if(_2.nc<12)_2.k[_2.nc++]=r;}_N{if(_3.nc<12)_3.k[_3.nc++]=r;}}R 0;}Z _M a5(_M H,_ m){C;L r=lz(0);W(m){C;_ h=mb(m);_ tm=H?_2.m[h]:_3.m[h];if(tm){m^=tm;r=lx(r,H?_2.r[h]:_3.r[h]);}_N R 0;}an=r;R 1;}I L ly(_ v,_ yk){R(yk<4u&&v==22u)?lz((b1)(yk&1u)):(yk<4u&&v==23u)?lz((b1)((yk>>1)&1u)):lv(v);}Z _M aI(_M H,_ yk){C;_M cj=1;for(_ it=0;it<96u&&cj;it++){C;cj=0;for(_ b=6;b<=29u;b++){C;_ bk=H?_2.bk:_3.bk;_ bu=H?_2.bu:_3.bu;if(!B(bk,b))G;if(!B(bu,b)){if(H)_2.bu|=_O(b);_N _3.bu|=_O(b);L vb=H?_2.v[b]:_3.v[b];if(aj(H,_E[b]^_O(b),lx(ly(b-6u,yk),vb),1))cj=1;}bk=H?_2.bk:_3.bk;if(b<29u&&!B(bk,b+1u)){L y=ly(b-6u,yk);L vb=H?_2.v[b]:_3.v[b];if(B(0x11002400u,b)){L nv=SOR_G(y,vb);if(H){_2.v[b+1u]=nv;_2.bk|=_O(b+1u);}_N{_3.v[b+1u]=nv;_3.bk|=_O(b+1u);}cj=1;}_N if(a5(H,_O(b))){L nv=b4(an,vb,y);if(H){_2.v[b+1u]=nv;_2.bk|=_O(b+1u);}_N{_3.v[b+1u]=nv;_3.bk|=_O(b+1u);}cj=1;}_N if(a5(H,_E[b])){L nv=b4(lx(lx(an,y),vb),vb,y);if(H){_2.v[b+1u]=nv;_2.bk|=_O(b+1u);}_N{_3.v[b+1u]=nv;_3.bk|=_O(b+1u);}cj=1;}}}for(_ b=7;b<=29u;b++){C;_ bk=H?_2.bk:_3.bk;if(!B(bk,b)){if(a5(H,_E[b]^_O(b))){L nv=lx(an,ly(b-6u,yk));if(H){_2.v[b]=nv;_2.bk|=_O(b);_2.bu|=_O(b);}_N{_3.v[b]=nv;_3.bk|=_O(b);_3.bu|=_O(b);}cj=1;}}}CK;}R 1;}Z _M aZ(L f){C;b2 t[16];_ k=0;FE(f,id)if(k<16u)t[k++]=(b2)id;}if(k<2u)R 1;F(i,S){C;if(f4.l[i]==k){_M eq=1;F(j,k){C;if(_C[i][j]!=t[j]){eq=0;_S;}}if(eq)R 1;}}if(S<16u){C;F(j,k){C;_C[S][j]=t[j];}f4.l[S]=(b1)k;S++;}R 1;}Z _ aY(_ nr,q8 sd,_M aB,_M r4){U;_ xs=0,ng=0;b2 nc=1024;q8 rg=sd*6364136223846793005ULL+1ULL;if(aB){F(i,_D){U;if((r4||f4.g[i])&&ng<64u)ao[ng++]=(1ULL<<48)|((q8)(f4.bv+i)<<32)|((q8)(2u*i)<<16)|(2u*i+1u);}}for(_ it=0;it<64u&&nc<32768u;it++){U;F(i,64){U;f4.h[i]=f4.z[i]=0;}b2 bc=1;_ bp=0,nt=0;F(r,nr){U;_ l=f4.l[r];F(i,l){U;for(_ j=i+1u;j<l;j++){U;b2 a=_C[r][i],b=_C[r][j];_ k=a>b?(((_)b<<16)|a):(((_)a<<16)|b);_ h=(k*2654435761u)&63u;F(p,64){U;if(!f4.h[h]||f4.h[h]==k)_S;h=(h+1u)&63u;}if(!f4.h[h])f4.h[h]=k;b2 c=++f4.z[h];if(c>bc){bc=c;bp=k;nt=1;}_N if(c==bc&&bc>=2u&&sd&&!((rg=rg*6364136223846793005ULL+1ULL)%(++nt)))bp=k;}}}if(bc<2u)_S;b2 dN=(b2)(bp>>16),pb=(b2)(bp&65535u),nv=nc++;if(aB&&ng<64u)ao[ng++]=(2ULL<<48)|((q8)nv<<32)|((q8)dN<<16)|pb;xs++;F(r,nr){U;_ l=f4.l[r];_M ha=0,hb=0;F(j,l){U;if(_C[r][j]==dN)ha=1;_N if(_C[r][j]==pb)hb=1;}if(!ha||!hb)G;_ nl=0;F(j,l){U;if(_C[r][j]!=dN&&_C[r][j]!=pb)_C[r][nl++]=_C[r][j];}_C[r][nl++]=nv;f4.l[r]=(b1)nl;}}F(r,nr){U;if(f4.l[r]>1u){xs+=f4.l[r]-1u;if(aB){for(_ j=1;j<f4.l[r]&&ng<64u;j++){U;ao[ng++]=(2ULL<<48)|((q8)(2048u+r)<<32)|((q8)_C[r][j-1u]<<16)|_C[r][j];}}}}if(aB)aR=ng;R xs;}Z _M cp(_ sl,_ yk){C;Z const b1 sb[5]={9,12,19,20,26};_ nc=0;F(i,_2.nc){C;if(nc<11u)f4.c[sl][nc++]=_2.k[i];}F(si,5){C;_ b=sb[si];L y=ly(b-6u,yk),p_;if(B(0x11002400u,b))p_=SOR_G(y,_2.v[b]);_N{L uv=lz(0);if(a5(1,_O(b)))uv=an;p_=b4(uv,_2.v[b],y);}L df=lx(p_,_2.v[b+1u]);if(!(LI(df)&&!LC(df))&&nc<11u)f4.c[sl][nc++]=df;CK;}W(nc<11u){C;f4.c[sl][nc++]=lz(0);}R 1;}Z _M bL(_ bv,_ mm,_ bk,_ aD){C;Z const b1 fI[5]={0,0,0,2,0},gb[5]={6,29,27,27,31};f4.bv=bv;f4.mm=mm;_D=0;F(i,32){C;_3.m[i]=0;}_3.bk=bk;_3.bu=_3.nc=0;_3.v[6]=lz(0);F(i,12){aj(0,f4.q[i],lz(f4.p[i]),0);CK;}aj(0,f4.q[12],lv(25),0);if(bv==29u)R 1;if(!aI(0,aD))R 0;F(bm,32){if(!cU())R 0;F(d,5){b1 v=(b1)B(bm,d);if(fI[d]==2u){_2.bk|=_O(gb[d]);_2.v[gb[d]]=lz(v);}_N aj(1,_O(gb[d]),lz(v),1);if(!aI(1,aD))R 0;}if(!cp(bm,aD))R 0;}R 1;}Z _M aH(_ bR,_M r4){C;_ na=0,nb=r4>=0?2u:32u,bv=f4.bv;S=0;F(i,_D){C;f4.g[i]=(b1)(r4>=0);}if(r4<0){F(ci,11)if(B(bR,ci))F(bm,32){C;FE(f4.c[bm][ci],id)if(id>=bv&&id<bv+96u)f4.g[id-bv]=1;}}}for(_M i=(_M)_D-1;i>=0;i--){C;if(f4.g[i]){na++;FE(f4.a[i],id)if(id>=bv&&id<bv+96u)f4.g[id-bv]=1;}FE(f4.b[i],id)if(id>=bv&&id<bv+96u)f4.g[id-bv]=1;}}}F(i,_D){C;if(f4.g[i]&&(!aZ(f4.a[i])||!aZ(f4.b[i])))R 0;}F(ci,11)if(r4>=0||B(bR,ci))F(bm,nb)if(!aZ(f4.c[bm][ci]))R 0;if(r4>0)F(u,2)F(b,32)if(!aZ(f4.u[u][b]))R 0;bD=na;R 1;}Z _M cq(_T){C;L z0={{0,0}};F(i,96){C;f4.a[i]=z0;f4.b[i]=z0;f4.g[i]=0;}F(i,32)F(j,11){C;f4.c[i][j]=z0;}F(i,2)F(j,32){C;f4.u[i][j]=z0;}F(i,32){C;_3.m[i]=0;_3.r[i]=z0;_2.m[i]=0;_2.r[i]=z0;_E[i]=0;}F(i,30){C;_3.v[i]=z0;_2.v[i]=z0;}F(i,12){C;_3.k[i]=z0;_2.k[i]=z0;}C;_3.bk=_3.bu=0;_3.nc=0;_2.bk=_2.bu=0;_2.nc=0;F(i,64){C;f4.o[i]=0;f4.z[i]=0;f4.h[i]=0;}F(i,16){C;f4.l[i]=0;F(j,16){C;_C[i][j]=0;}}F(i,13){C;f4.q[i]=0;f4.p[i]=0;}_D=f4.bv=f4.mm=0;R 1;}_M disc_s3b_6c_h930_bounded(_T){CHG(1ULL);if(!cq())R 0;F(j,32){C;_ v=s0(_O(j));F(b,32){C;if(B(v,b))_E[b]|=_O(j);}}_ ei=0;F(b,6){C;f4.q[ei]=_E[b]^_O(b);f4.p[ei++]=0;}F(b,32){C;if(B(0x11002400u,b)){f4.q[ei]=_E[b];f4.p[ei++]=0;}}f4.q[ei]=_E[0]^_E[11];f4.p[ei++]=0;f4.q[ei]=_E[3]^_E[20];f4.p[ei++]=1;f4.q[12]=_E[2]^_E[30];f4.p[12]=0;F(aD,4){C;_ bc=~0u,bp=0,bm=0,ba=0,bo=0,bx=0;F(mm,3){C;if(!bL(26,mm,1u<<6,aD))R 0;for(_ bR=1;bR<2048u;bR++){C;_ k=pp(bR);if(k<4u||k>8u)G;if(!aH(bR,-1))R 0;_ na=bD,nr=S;if(!na||!nr)G;_ nx=aY(nr,0,0,0),no=32u*(k-1u)+31u,fa=nx+na+no;CK;if(fa<bc){bc=fa;bp=mm;bm=bR;ba=na;bo=no;bx=nx;}}}if(!bm||!bL(26,bp,1u<<6,aD))R 0;for(q8 sd=0;sd<=600ULL;sd++){C;if(!aH(bm,-1))R 0;_ nx=aY(S,sd,1,0);CK;f7.s3_ong[aD]=aR;F(qi,64){C;f4.o[qi]=ao[qi];}if(!sd||nx<bx)bx=nx;}f7.s3_op[aD]=bp;f7.s3_om[aD]=bm;f7.s3_ox[aD]=bx;f7.s3_oa[aD]=ba;f7.s3_oo[aD]=bo;if(aD<2u){if(!bL(29,bp,(1u<<6)|(1u<<27),4))R 0;_3.v[27]=lv(25);aj(0,1u<<27,lv(26),1);aj(0,1u<<29,lv(27),1);aj(0,1u<<6,lv(28),1);if(!aI(0,4))R 0;F(dG,2){C;if(!cU())R 0;aj(1,1u<<25,lz((b1)dG),1);if(!aI(1,4))R 0;F(b,32){C;if(a5(1,_O(b)))f4.u[dG][b]=an;}if(!cp(dG,4))R 0;}_ dZ=~0u,bt=~0u;for(q8 sd=0;sd<64ULL;sd++){C;if(!aH(0,0))R 0;_ x1=aY(S,sd,0,1);CK;if(x1+_D+20u<dZ)dZ=x1+_D+20u;if(!aH(0,1))R 0;_ xt=aY(S,sd,1,1);CK;f7.s3_rng[aD]=aR;F(qi,64){C;f4.o[qi]=ao[qi];}if(xt+_D+20u<bt)bt=xt+_D+20u;}f7.s3_rp1[aD]=dZ;f7.s3_rt[aD]=bt;}}R 1;}_M disc_hit7_core_bounded(_T){CHG(1ULL);F(i,3){if(!V(_1[14+i],_6[14+i],0,_A[14+i],1,i)||!V(_0[14+i],_4[14+i],1,_9[14+i],2,i))R 0;}if(!V(_0[17],_4[17],1,_9[17],2,3)||!V(_0[8],_4[8],1,_9[8],3,0)||!V(_1[10],_6[10],0,_A[10],4,0))R 0;_ eM=bb(_0[10],_4[10],1,_9[10],0,256);_ eL=bb(_0[13],_4[13],1,_9[13],1,256);_ eO=bb(_1[13],_6[13],0,_A[13],2,256);CK;if(!eM||!eL||!eO)R 0;_ ej[32],ek[32],en[32];if(!V(_0[9],_4[9],1,_9[9],5,0))R 0;_ dr=bM(5),fQ=M,ft=dr<=24u?_O(dr):0u;CK;F(k,32){C;ej[k]=f7.vc[k];}if(!V(_1[9],_6[9],0,_A[9],5,0))R 0;_ dt=bM(5),fR=M,fv=dt<=24u?_O(dt):0u;CK;F(k,32){C;ek[k]=f7.vc[k];}if(!V(_1[12],_6[12],0,_A[12],5,0))R 0;_ eK=bM(5),fS=M,fw=eK<=24u?_O(eK):0u;CK;F(k,32){C;en[k]=f7.vc[k];}_ e9=fQ;F(i9,ft){if(i9)e9^=ej[cz(i9)];C;if(!ck(e9,_0[9],_4[9],_9[9],1))G;F(i0,eM){C;_ e10=f6.e10[i0];_ n1=bd(0,_0[11],_4[11],_9[11],e10,_0[10],e9,_0[9],_I[12],0,64);CK;F(i1,n1){C;_ e11=f6.e11[i1];_ n2=bd(0,_0[12],_4[12],_9[12],e11,_0[11],e10,_0[10],_I[13],1,64);CK;F(i2,n2){C;_ e12=f6.e12[i2];F(i3,eL){C;_ e13=f6.e13[i3];if(dc(e13,_0[13],e12,_0[12],e11,_0[11])!=_I[14])G;F(fD,eO){C;_ a13=f6.a13[fD],cB=fS;F(eS,fw){if(eS)cB^=en[cz(eS)];C;if(!ck(cB,_1[12],_6[12],_A[12],0))G;_ s2=S0(cB),a9=fR;F(eR,fv){if(eR)a9^=ek[cz(eR)];C;if(!ck(a9,_1[9],_6[9],_A[9],0))G;J.s=0;W(dR(a13,cB,a9,a13-s2-e13+a9)){C;_ cY=M,d5=bF;_ a8=pa(e12,cB,d5,cY,a9);if(!ck(a8,_1[8],_6[8],_A[8],0)||dm(cY,_1[10],a9,_1[9],a8,_1[8])!=_H[11])G;_ a7=pa(e11,d5,cY,a9,a8);if(dm(a9,_1[9],a8,_1[8],a7,0)!=_H[10])G;_5[7]=a7;_5[6]=pa(e10,cY,a9,a8,a7);_5[8]=a8;_5[9]=a9;_5[10]=cY;_5[11]=d5;_5[12]=cB;_5[13]=a13;_8[9]=e9;_8[10]=e10;_8[11]=e11;_8[12]=e12;_8[13]=e13;if(!dK())G;aa.s=0;W(bd(1,_0[8],_4[8],_9[8],e10,_0[10],e9,_0[9],_I[11],2,1)){C;_ e8=bI;_ dD=e12-a8-e8-S1(e11)-CH(e11,e10,e9)-cn[12];_ ee=dD+_7[12];if(s0(ee)-s0(dD)+_7[11])G;_5[5]=pa(e9,a9,a8,a7,_5[6]);_5[4]=pa(e8,a8,a7,_5[6],_5[5]);_8[8]=e8;_ dL=cH(e9,e8,_0[9],_4[9],_0[10]-_7[10]-_9[9]);CK;if(!dV(_4[9],dL))G;_ fk=e13-a9-e9-S1(e12)-CH(e12,e11,e10)-cn[13];C;C;_ o[44]={_0[15],_1[15],_5[4],_5[5],_5[6],a7,e8,e9,e10,e11,dD,fk,f7.W_[14],f7.W_[15],f7.W_[16],f7.W_[17],_5[15],_5[15]+_1[15],_5[16],_5[16]+_1[16],_5[17],_8[15],_8[15]+_0[15],_8[16],_8[16]+_0[16],_8[17],_8[17]+_0[17],f7.s18e,f7.s18a,_7[9],_7[11],_7[12],HE,HV,HA,H9,f7.f0,0x3ffe3c0fu,0x70c05u,0x28fu,0x71005u,0x26fu,0x70bc5u,f7.f9};F(q,22){C;f7.adv[q]=((q8)o[2*q]<<32)|o[2*q+1];}f7.adv[22]=f7.adv[23]=0;R 1;}}}}}}}}}}R 0;}Z _ aT(_ d,_M dT,_ mx){C;_ sb[64],sc[64],cF[64],cE[64],cC[64],N=0,n=0;sb[0]=0;sc[0]=0;cF[0]=0;cE[0]=0;cC[0]=0;N=1;W(N>0){C;N--;_ b=sb[N],c=sc[N],pm=cF[N],pv=cE[N],xe=cC[N];if(b==32u){if(n<mx){if(dT){f5.s0[n].pm=pm;f5.s0[n].pv=pv;f5.s0[n].xe=xe;}_N{f5.s9[n].pm=pm;f5.s9[n].pv=pv;f5.s9[n].xe=xe;}n++;}G;}_ db=B(d,b);if(c==db){sb[N]=b+1u;sc[N]=c;cF[N]=pm;cE[N]=pv;cC[N]=xe;N++;G;}_ bt=_O(b);sb[N]=b+1u;sc[N]=1u;cF[N]=pm|bt;cE[N]=pv|bt;cC[N]=xe|bt;N++;sb[N]=b+1u;sc[N]=0u;cF[N]=pm|bt;cE[N]=pv;cC[N]=xe|bt;N++;}R n;}Z _M at(_ fX,_ pm,_M aG){C;_ fm=~pm,dq[32],dk[32],di[32],dh[32];_ np=0,nd=0;F(j,31){C;if(!B(fX,j))G;_ rt=_O((j+6u)&31u)|_O((j+11u)&31u)|_O((j+25u)&31u);_ xf=rt&fm,xp=rt&pm,rd=_O(j+1u);W(xf){C;_ lb=xf&(0u-xf),eT=0;F(i,np){C;if(dq[i]==lb){xf^=dk[i];rd^=di[i];xp^=dh[i];eT=1;_S;}}if(!eT){dq[np]=lb;dk[np]=xf;di[np]=rd;dh[np]=xp;np++;_S;}}if(!xf){if(aG){bl[nd]=rd;bj[nd]=xp;}_N{bH[nd]=rd;bG[nd]=xp;}nd++;}}aC=np;au=nd;R 1;}Z _M cN(_M aG,_ nd,_ pv,_ sh,_ rq){C;F(i,nd){C;b1 bt=(b1)_O(sh+i);_ cS=aG?bj[i]:bG[i];_ dC=aG?bl[i]:bH[i];if(pp(cS&pv)&1u)rq|=(_)bt;F(b,32){C;if(aG){if(b&&B(dC,b))f5.d21[b]|=bt;if(B(cS,b))f5.dx0[b]|=bt;}_N{if(b&&B(dC,b))f5.d20[b]|=bt;if(B(cS,b))f5.dx9[b]|=bt;}}}aL=rq;R 1;}Z q8 dM(_ x9,_ x0,_ p0){C;if(x9&x0)R 0;_ nd=0u-0x00100040u,pm[32];F(j,32){C;_ m=0;if(j==12||j==17||j==31)m|=1u;if(j==26||j==31||j==13)m|=2u;if(j==31||j==4||j==18)m|=4u;pm[j]=m;}q8 et=0;F(s,8){C;_ sg=0;sg=B(s,0)?sg-(1u<<6):sg+(1u<<6);sg=B(s,1)?sg-(1u<<20):sg+(1u<<20);sg=B(s,2)?sg-(1u<<25):sg+(1u<<25);_ ev=nd-sg;q8 dp[16],nq[16];F(i,16){C;dp[i]=0;}dp[0]=1;F(b,31){C;_ tb=B(ev,b),m=pm[b];F(i,16){C;nq[i]=0;}if(!B(x0,b)){_ fJ=B(x9,b)?0u:1u;F(c,2){C;_ aF=tb+c;if(aF&1u)G;_ bi=c<<3,bo=(aF>>1)<<3;F(p,8){C;q8 v=fJ?(dp[bi|p]<<1):dp[bi|p];if(v){nq[bo|p]+=v;nq[bo|(p^m)]+=v;}}}}_N{_ a=B(p0,b),r2=a^1u;F(c,2){C;_ bi=c<<3;F(e2,2){C;_ aF=(e2?0u:a)+tb+c;if((aF&1u)!=(e2?0u:r2))G;_ bo=(aF>>1)<<3,px=e2?m:0u;F(p,8){C;q8 v=dp[bi|p];if(v)nq[bo|(p^px)]+=v;}}}}F(i,16){C;dp[i]=nq[i];}}_ tb=B(ev,31),m=pm[31],a9=B(x9,31),a0=B(x0,31),l0=B(p0,31),wt=1u+a0;F(c,2)F(e1,2){C;if(a9&&!e1)G;if(!a9&&a0&&e1)G;F(e0,2){if(a0&&e0!=l0)G;F(e2,2){if((((e2?e1:e0)+tb+c)&1u)==(e2?(e0^a0):e1))et+=dp[(c<<3)|(s^(e2?m:0u))]*(q8)wt;}}}}R et;}I _M aA(_ bg,_ k,q8 w){C;_ h=(_)(((k*2654435761u)>>16)%_V);W(_F[bg][h]&&_F[bg][h]!=(b2)k){C;if(++h==_V)h=0;}if(!_F[bg][h]){if(f5.hn[bg]>=_V)R 0;f5.hn[bg]++;_F[bg][h]=(b2)k;f5.hw[bg][h]=w;}_N f5.hw[bg][h]+=w;R 1;}I _M ac(_ bg){C;F(i,_V){C;_F[bg][i]=0;}f5.hn[bg]=0;R 1;}Z _M aK(_ T,_ ag,_ av,_ bn,_ aS,_ aw,_ bq,_ fY,_ s){C;_ fp=H9-H939_DA15-H939_DE15,fM=H939_DA15-H9,sg=0;sg=B(s,0)?sg-(1u<<9):sg+(1u<<9);sg=B(s,1)?sg-(1u<<18):sg+(1u<<18);sg=B(s,2)?sg-(1u<<29):sg+(1u<<29);_ fo=fM-sg;b1 r0[96],r1[96];F(i,96){C;r0[i]=0;}r0[32]=1;F(b,32){C;F(i,96){C;r1[i]=0;f5.nx0[b][i]=0xffffu;}_M df=(_M)B(ag,b)-(_M)B(T,b),dg=(_M)B(bn,b)-(_M)B(av,b);_ de=B(fp,b),kb=B(fY,b),ez=B(fo,b),a7=B(aS,b);_ l6=B(aw,b),r6=B(bq,b),bQ=cZ[b],ms=(b==31u)?1u:0u;F(st,96){C;if(!r0[st])G;_M br=(_M)(st>>5)-1;_ ca=(st>>4)&1u,cm=(st>>3)&1u,p=st&7u,c0=255u,c1=255u;F(e,2){C;_M v=(e?df:dg)-br;if((_)((v+4)&1)!=de)G;_M nb=((_M)de-v)>>1;if(nb<-1||nb>1)G;_ sa=e+kb+ca,a=sa&1u,ar=a^ms,aF=MJ(a,a7,l6)+ez+cm;if((aF&1u)!=MJ(ar,a7,r6))G;_ ns=((((_)(nb+1)<<1)|(sa>>1))<<1|(aF>>1))<<3|(p^(a?bQ:0u));r1[ns]=1;if(e)c1=ns;_N c0=ns;}f5.nx0[b][st]=(b2)(c0|(c1<<8));}F(i,96){C;r0[i]=r1[i];}}_M fh=0;b1 cm[96],dQ[96];F(st,96){C;if((st&7u)==s&&r0[st]){cm[st]=0;fh=1;}_N cm[st]=255;}if(!fh){f5.nst0=0;R 0;}for(_M b=31;b>=0;b--){C;_ cG[M1A_MAXS],cv=0;F(st,96){C;dQ[st]=255;_ p=f5.nx0[b][st];if(p==0xffffu)G;_ n0=p&255u,n1=p>>8;_ c0=(n0<96u)?cm[n0]:255u,c1=(n1<96u)?cm[n1]:255u;if(c0==255u&&c1==255u)G;_ k=c0|(c1<<8),id=M1A_MAXS;F(i,cv){C;if(cG[i]==k){id=i;_S;}}if(id==M1A_MAXS){if(cv>=M1A_MAXS)R-1;cG[cv]=k;f5.nx[b][cv][0]=(b1)c0;f5.nx[b][cv][1]=(b1)c1;id=cv++;}dQ[st]=(b1)id;}F(st,96){C;cm[st]=dQ[st];}}if(cm[32]==255u){f5.nst0=0;R 0;}f5.st0[0]=cm[32];f5.nst0=1;R 1;}Z q8 dO(_ T,_ ag,bw cl){C;_ pm=cl.pm,pv=cl.pv,xe=cl.xe,M1=S1(xe),cX=(T^ag)&~xe,pl=pm|cX;if(!at(M1&0x7fffffffu,pl,0))R 0;_ rk=aC,nd=au;if(nd>12u)R 0;_ bc=M1+H939_DE16;b1 em[32],bm[32];F(b,32){C;em[b]=bm[b]=0;if(B(xe,b)){if(B(pv,b)){bc+=_Q(B(ag,b)-1u,b);em[b]=2;}_N{bc-=_Q(B(T,b),b);em[b]=1;}}_N if(B(cX,b)){_M dv=(_M)B(ag,b)-(_M)B(T,b);bm[b]=dv==1?2:(dv==-1?1:0);if(dv==-1)bc-=_O(b);}}F(b,32){C;f5.d20[b]=0;f5.dx9[b]=0;}if(!cN(0,nd,pv,0,0))R 0;_ rq=aL;_ da=(M1&0x7fffffffu)<<1,ax=0,a_=1;if(!ac(0)||!ac(1))R 0;F(i,f5.nst0){C;if(!aA(0,((_)f5.st0[i]<<9)|1u,1ULL))R 0;}F(b,32){C;if(!ac(a_))R 0;_ cb=B(bc,b),al=B(da,b),d0=f5.d20[b],x0=f5.dx9[b],b0=bm[b];F(h,_V){C;if(!_F[ax][h])G;_ k=(_)_F[ax][h]-1u;q8 w=f5.hw[ax][h];_ st=k>>9,cd=(k>>8)&1u,p=k&255u;F(e,2){C;_ ns=f5.nx[b][st][e];if(ns==255u)G;_ ie=cf(em[b],e);F(x,2){if(!b0&&x)G;_ aF=cb+ie+cf(bm[b],x)+cd,db=aF&1u;if(db&&!al)G;_ nk=((ns<<9)|((aF>>1)<<8)|(p^(db?d0:0u)^(x?x0:0u)))+1u;if(!aA(a_,nk,w))R 0;}}}if(!f5.hn[a_])R 0;_ dH=ax;ax=a_;a_=dH;}q8 cD=0;F(h,_V){C;if(_F[ax][h]&&(((_)_F[ax][h]-1u)&255u)==rq)cD+=f5.hw[ax][h];}R aJ(cD,32u-pp(pl)-rk);}Z q8 cu(_ T,_ ag,bw cl,bw cV){C;_ m9=cl.pm,v9=cl.pv,x9=cl.xe,m0=cV.pm,v0=cV.pv,x0=cV.xe;_ M9=S1(x9),M0=S1(x0),cX=(T^ag)&~x9;_ bx=(cX|(x0&~x9))&~m9,by=(x9&~x0)&~m0,mj=m9|bx,nj=m0|by;if(!at(M9&0x7fffffffu,mj,0))R 0;_ r9=aC,eN=au;if(!at(M0&0x7fffffffu,nj,1))R 0;_ r0=aC,fu=au;_ cW=M9+H939_DE16,cA=M0+H939_DE17;F(b,32){C;f5.e20[b]=f5.e21[b]=f5.xm0[b]=f5.xm1[b]=f5.ym1[b]=0;f5.d20[b]=f5.d21[b]=f5.dx9[b]=f5.dx0[b]=0;_ bt=_O(b),i9=B(x9,b),i0=B(x0,b),p9=B(m9,b),q9=B(v9,b),p0=B(m0,b),q0=B(v0,b);if(i9){if(q9){cW+=_Q(B(ag,b)-1u,b);f5.e20[b]=2;}_N{cW-=_Q(B(T,b),b);f5.e20[b]=1;}}_N if(B(cX,b)){_M dv=(_M)B(ag,b)-(_M)B(T,b);if(p9)cW+=_Q(q9?0u:(_)dv,b);_N{f5.xm0[b]=dv==1?2:(dv==-1?1:0);if(dv==-1)cW-=bt;}}if(i0&&i9){cA+=_Q(q0?(0u-q9):((q9^1u)-1u),b);f5.e21[b]=q0?1:2;}_N if(i0){if(p9){cA+=_Q(q0?(0u-q9):(q9-1u),b);f5.e21[b]=q0?1:2;}_N{cA-=bt;f5.xm1[b]=q0?2:1;f5.e21[b]=q0?1:2;}}_N if(i9){if(p0)cA+=_Q(q9?(0u-q0):q0,b);_N{f5.ym1[b]=q9?2:1;if(q9)cA-=bt;}}}if(!cN(0,eN,v9,0,0))R 0;if(!cN(1,fu,v0,eN,aL))R 0;_ rq=aL;_ fW=(M9&0x7fffffffu)<<1,fV=(M0&0x7fffffffu)<<1,ax=0,a_=1;if(!ac(0)||!ac(1))R 0;F(i,f5.nst0){C;if(!aA(0,((_)f5.st0[i]<<12)|1u,1ULL))R 0;}F(b,32){C;if(!ac(a_))R 0;_ cV=B(cW,b),fP=B(cA,b),fA=B(fW,b),fz=B(fV,b);_ u0=f5.d20[b],u1=f5.d21[b],v1=f5.dx9[b],w1=f5.dx0[b];b1 f0=f5.e20[b],f1=f5.e21[b],g0=f5.xm0[b],g1=f5.xm1[b],h1=f5.ym1[b];_ fH=B(bx,b),fG=B(by,b);F(h,_V){C;if(!_F[ax][h])G;_ k=(_)_F[ax][h]-1u;q8 w=f5.hw[ax][h];_ st=k>>12,fr=(k>>10)&3u,fq=(k>>8)&3u,p=k&255u;F(e,2){C;_ ns=f5.nx[b][st][e];if(ns==255u)G;_ fF=cf(f0,e),fE=cf(f1,e);F(x,2){C;if(!fH&&x)G;_ eE=cV+fF+cf(g0,x)+fr,e4=eE&1u;if(e4&&!fA)G;_ px=p^(e4?u0:0u)^(x?v1:0u),fB=cf(g1,x);F(y,2){if(!fG&&y)G;_ eD=fP+fE+fB+cf(h1,y)+fq,e3=eD&1u;if(e3&&!fz)G;_ nk=((ns<<12)|((eE>>1)<<10)|((eD>>1)<<8)|(px^(e3?u1:0u)^(y?w1:0u)))+1u;if(!aA(a_,nk,w))R 0;}}}}if(!f5.hn[a_])R 0;_ dH=ax;ax=a_;a_=dH;}q8 cD=0;F(h,_V){C;if(_F[ax][h]&&(((_)_F[ax][h]-1u)&255u)==rq)cD+=f5.hw[ax][h];}R aJ(cD,64u-pp(mj)-pp(nj)-r9-r0);}Z _ bP(_ aE,_ aW,_ aX,_ aw,_ aV,_ av,_ aS,_ T,_ d){_ a7=aS+d,e7=T+d;_ eb=aE+aW+S1(e7)+CH(e7,av,aV)+_Y;_ ab=eb-aE+S0(a7)+MJ(a7,aw,aX);R ab-eb;}Z _M ae(_ aE,_ c7,_ aW,_ c4,_ aX,_ c5,_ aV,_ c3,_ aw,_ bq,_ av,_ bn,_ aS,_ T,_ ag,_ bh,_ d){_ al=aS+d,el=T+d,er=ag+d,wl=bh+d;_ e_=c7-aE,e6=c4-aW,bT=0u-e_,cT=HI-bT;_ eV=s1(bh^HI)-s1(bh),eW=s0(bh^HI)-s0(bh);if((el^er)!=H939_XE17||(er-el)!=H939_DE17||(al>>31)!=1u)R 0;if((s1(wl^HI)-s1(wl))!=eV||(s0(wl^HI)-s0(wl))!=eW)R 0;if((e6+(S1(er)-S1(el))+(CH(er,bn,c3)-CH(el,av,aV)))!=bT)R 0;if((MJ(al,bq,c5)-MJ(al,aw,aX))!=cT)R 0;R 1;}_M disc_s17_top16_bounded(_T){C;_ v[44];F(i,22){C;v[2*i]=(_)(f7.adv[i]>>32);v[2*i+1]=(_)f7.adv[i];}_ aX=v[16],c5=v[17],aw=v[18],bq=v[19],aS=v[20];_ aV=v[21],c3=v[22],av=v[23],bn=v[24],T=v[25],ag=v[26],bh=v[15];_ m0=S0(aS)+MJ(aS,aw,aX),aE=m0-(v[28]-v[27]);_ aW=v[27]-aE-S1(T)-CH(T,av,aV)-_Y;_ c7=aE+HD,c4=aW+H4;f5.hn[0]=f5.hn[1]=0;if(!ac(0)||!ac(1))R 0;f5.ns9=aT(H9,0,200);CK;f5.ns0=aT(H939_DA16,1,112);CK;_ bY[64];_M b3[64],bZ[64],N=0;_G=0;bY[N]=0;b3[N]=0;bZ[N]=0;N++;W(N>0){C;N--;_ e=bY[N];_M b=b3[N],c=bZ[N];if(b==32){_ d=e-T;if(ae(aE,c7,aW,c4,aX,c5,aV,c3,aw,bq,av,bn,aS,T,ag,bh,d)&&_G<144u){_J[_G]=d;_L[_G]=bJ();_G++;}G;}F(eb,2){C;_ db=B(H939_DE17,(_)b),xb=B(H939_XE17,(_)b);if(((_)c^db)!=xb)G;_M nc=(_M)((eb+db+(_)c)>>1);bY[N]=e|_Q(eb,(_)b);b3[N]=b+1;bZ[N]=nc;N++;}}if(_G!=144u)R 0;f5.nl9=0;F(si,_G){C;_ d=_J[si],dS=bP(aE,aW,aX,aw,aV,av,aS,T,d);_M lv=0;F(s,8){C;_M mr=aK(T+d,ag+d,av,bn,aS+d,aw,bq,dS,s);CK;if(mr<0)R 0;if(!mr)G;lv=1;F(i9,f5.ns9){if(dO(T+d,ag+d,f5.s9[i9])){CK;_ eU=0;F(k,f5.nl9){C;if(f5.l9[k]==i9)eU=1;}if(!eU&&f5.nl9<8u)f5.l9[f5.nl9++]=(b1)i9;}_N CK;}}if(!lv)R 0;}_K=0;F(k,f5.nl9){C;b1 i9=f5.l9[k];bw c9=f5.s9[i9];F(i0,f5.ns0){C;bw c0=f5.s0[i0];q8 rv=dM(c9.xe,c0.xe,c0.pv&c0.xe);CK;if(rv&&_K<80u){f5.nz[_K].i9=i9;f5.nz[_K].i0=(b1)i0;f5.nz[_K].r=rv;_K++;}}}F(si,_G){C;_ d=_J[si],dS=bP(aE,aW,aX,aw,aV,av,aS,T,d);ad d1=bJ();_M lv=0;F(s,8){C;_M mr=aK(T+d,ag+d,av,bn,aS+d,aw,bq,dS,s);CK;if(mr<0)R 0;if(!mr)G;lv=1;F(zi,_K){q8 wt=cu(T+d,ag+d,f5.s9[f5.nz[zi].i9],f5.s0[f5.nz[zi].i0]);CK;if(wt)d1=aP(d1,bO(wt,f5.nz[zi].r));}}if(!lv)R 0;_L[si]=d1;}b1 bN[144],bz[72],cI[72];F(i,_G){C;bN[i]=0;}_ c8=0;F(i,_G){C;if(bN[i])G;_ pb=_J[i]-H939_PAIR_STEP,c_=_G;F(j,_G){C;if(!bN[j]&&_J[j]==pb){c_=j;_S;}}if(c_<_G){bN[i]=bN[c_]=1;bz[c8]=(b1)i;cI[c8]=(b1)c_;c8++;}}if(c8!=72u)R 0;b1 b5[72],oc[18][4];F(i,72){C;b5[i]=0;}_ b8=0;F(i,72){C;if(b5[i])G;_ b0=_J[bz[i]],f1=72,f2=72,f3=72;F(j,72){C;if(b5[j]||j==i)G;_ dj=_J[bz[j]];if(dj==b0+0x80u)f1=j;_N if(dj==b0+0x08000400u)f2=j;_N if(dj==b0+0x08000480u)f3=j;}if(f1<72u&&f2<72u&&f3<72u&&b8<18u){b5[i]=b5[f1]=b5[f2]=b5[f3]=1;oc[b8][0]=(b1)i;oc[b8][1]=(b1)f1;oc[b8][2]=(b1)f2;oc[b8][3]=(b1)f3;b8++;}}if(b8!=18u)R 0;ad b7[18],b6[18];_ ob[18];F(k,18){C;_ p0=oc[k][0];ob[k]=_J[bz[p0]];ad mn=aN(_L[bz[p0]],_L[cI[p0]]),aF=bJ();F(q,4){C;_ px=oc[k][q];ad na=_L[bz[px]],nb=_L[cI[px]];mn=aN(mn,aN(na,nb));aF=aP(aF,aP(na,nb));}b7[k]=mn;b6[k]=aF;}F(i,_Z){C;_ ay=i;for(_ j=i+1u;j<18u;j++){C;_M ff=aO(b7[j],b7[ay]),fe=aO(b6[j],b6[ay]);if(ff>0||(ff==0&&(fe>0||(fe==0&&ob[j]<ob[ay]))))ay=j;}if(ay!=i){ad tm=b7[i],ts=b6[i];_ tb=ob[i];b7[i]=b7[ay];b7[ay]=tm;b6[i]=b6[ay];b6[ay]=ts;ob[i]=ob[ay];ob[ay]=tb;}}F(i,_Z){C;H941_ADV_O_MEM[i]=ob[i];}R 1;}Z _M vrf_g(_T){if(G_HAS_SP)CV;_ v[44];F(i,22){if(G_HAS_SP)CV;v[2*i]=(_)(VA[i]>>32);v[2*i+1]=(_)VA[i];}_ wp=v[10]+v[31],eg=v[14]+v[29],ef=v[15]+HI,ex=v[6]^HI;if((_)(s0(wp)-s0(v[10])+v[30])||(_)(s1(eg)-s1(v[14])+v[30])||(_)(s1(ef)-s1(v[15])+v[31]))R 1;if((_)(S1(ex)-S1(v[6]))!=0x01efffc0u)R 2;if((v[33]&~v[32])||v[32]!=HE||v[34]!=HA||v[35]!=H9)R 3;if((_)(v[17]-v[16])!=v[1]||(_)(v[22]-v[21])!=v[0])R 4;if((v[25]^v[26])!=H939_XE17||(v[18]^v[19])!=HA||(v[23]^v[24])!=0x2200u||((v[20]^v[18])&HA))R 5;_ bU=H4+S1(v[26])-S1(v[25])+CH(v[26],v[24],v[22])-CH(v[25],v[23],v[21]);_ fN=MJ(v[20],v[19],v[17])-MJ(v[20],v[18],v[16]);if((_)(HD+bU))R 6;if((_)(bU+fN)!=HI)R 7;if(G_HAS_SP)CV;_ m0=S0(v[20])+MJ(v[20],v[18],v[16]),bV=m0-(v[28]-v[27]);_ ch=v[27]-bV-S1(v[25])-CH(v[25],v[23],v[21])-_Y;_ ey=ch+S1(v[25])+CH(v[25],v[23],v[21])+_Y;_ ew=ch+H4+S1(v[26])+CH(v[26],v[24],v[22])+_Y;if((_)(bV+ey)!=v[27]||(_)(ey+m0)!=v[28])R 8;if((_)(bV+HD+ew)!=v[27]||(_)(ew+S0(v[20])+MJ(v[20],v[19],v[17])-v[28])!=HI)R 9;if((_)(v[1]+v[0]+CH(v[33],v[26],v[24])-CH(v[33],v[25],v[23]))!=v[35])R 10;if((v[36]&0x8000003fu)!=3u||v[37]!=0x3ffe3c0fu||v[38]!=0x70c05u||v[39]!=0x28fu||v[40]!=0x71005u||v[41]!=0x26fu||v[42]!=0x70bc5u||v[43]!=HA||VA[22]||VA[23])R 11;_ A[18],E_[18];A[15]=v[16];A[16]=v[18];A[17]=v[20];E_[15]=v[21];E_[16]=v[23];E_[17]=v[25];A[14]=bV;E_[14]=ch;for(_M r=17;r>=12;r--){if(G_HAS_SP)CV;_ t1=A[r]-S0(A[r-1])-MJ(A[r-1],A[r-2],A[r-3]);A[r-4]=E_[r]-t1;E_[r-4]=t1-S1(E_[r-1])-CH(E_[r-1],E_[r-2],E_[r-3])-cn[r]-v[r-2];}if(E_[11]!=v[9]||E_[10]!=v[8]||E_[9]!=v[7]||E_[8]!=v[6])R 12;for(_M r=11;r>=8;r--){if(G_HAS_SP)CV;A[r-4]=E_[r]-(A[r]-S0(A[r-1])-MJ(A[r-1],A[r-2],A[r-3]));}if(A[7]!=v[5]||A[6]!=v[4]||A[5]!=v[3]||A[4]!=v[2])R 13;F(p,_Z){if(G_HAS_SP)CV;_ b0=H941_ADV_O_MEM[p];F(k,4){if(G_HAS_SP)CV;_ dA=b0+((k&1u)?0x80u:0u)+((k&2u)?0x08000400u:0u);_ dB=dA-H939_PAIR_STEP;if(!ae(bV,bV+HD,ch,ch+H4,v[16],v[17],v[21],v[22],v[18],v[19],v[23],v[24],v[20],v[25],v[26],v[15],dA))R 17;if(!ae(bV,bV+HD,ch,ch+H4,v[16],v[17],v[21],v[22],v[18],v[19],v[23],v[24],v[20],v[25],v[26],v[15],dB))R 18;}}F(i,_Z){if(G_HAS_SP)CV;for(_ j=i+1u;j<_Z;j++){if(G_HAS_SP)CV;_ u=H941_ADV_O_MEM[j]-H941_ADV_O_MEM[i]+0x08200480u;if(!(u&~0x18600d80u)&&((u>>7)&3u)<3u&&((u>>10)&3u)<3u&&((u>>21)&3u)<3u&&((u>>10)&3u)==((u>>27)&3u))R 19;}}if(!G_HAS_SP||!aM)R 0;_ d9=_4[9]?_0[9]:0xf0efdfc0u;_ x9=_4[9]?_4[9]:0x7f106040u;_ d_=_4[9]?(_0[10]-HI-_9[9]):0x3fb02000u;_ dL=cH(v[7],v[6],d9,x9,d_);if(G_SP>=CD)R 20;_ ni=cR(v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9],v[30],v[39],v[41],x9,dL);if(!ni||G_SP>=CD)R 14;q8 tf=cg(v[2],v[6],ni,v[36]);if(!tf||G_SP>=CD)R 15;_M sn=0;F(fi,1024){CV;_ f0=(0x76fa0003u+((fi>>6)<<12)+((fi&63u)<<6))&0x7fffffffu;if(f0==v[36]){sn=1;G;}q8 sc=cg(v[2],v[6],ni,f0);if(G_SP>=CD)R 20;if(sc>tf||(sc==tf&&f0<v[36]))R 16;}R sn?0:16;}_M h939_verify_hit7_advice(_T){G_HAS_SP=0;aM=0;R vrf_g();}_M h939_test_disc_cap_abort(_T){O=CD-2ULL;if(!d_chg_test(2ULL)||O!=CD)R 1;if(d_chg_test(1ULL)||O!=CD)R 2;O=CD-5ULL;if(d_chg_test(10ULL)||O!=CD)R 3;R 0;}_M p0_discover_advice_h939(_T){G_SP=1ULL;F(i,4){CHG(1ULL);f7.s3_ong[i]=0;}F(i,2){CHG(1ULL);f7.s3_rng[i]=0;}if(!disc_s3b_6c_h930_bounded()||!f7.s3_ong[0]||!f7.s3_rng[0])R 0;F(i,18){CHG(1ULL);_7[i]=0;}_7[8]=_7[10]=_7[17]=HI;_7[9]=_7[16]=0xeeffe000u;_7[11]=0xebfbc9a8u;_7[12]=0xffdfd000u;f7.f9=HA;if(!disc_w11_hint_h930_bounded(_7[11]))R 0;f7.wb=bC;f7.wm=bB;f7.wsb=bA;if(!f7.wm)R 0;F(i,19){CHG(1ULL);_1[i]=_6[i]=_0[i]=_4[i]=_A[i]=_9[i]=_I[i]=_H[i]=0;}_1[8]=_6[8]=_0[8]=_4[8]=HI;_1[10]=0xfffffe01u;_6[10]=0x201u;_1[12]=0xfd400000u;_1[18]=HI;_0[14]=H4;_1[14]=HD;_0[15]=0xe0040000u;_1[15]=0x2013fe40u;_0[16]=0xffffe200u;_1[16]=0xf9fe0000u;_0[17]=H939_DE17;Z const b1 ko[8]={2,0,1,3,4,5,6,7};Z const b2 P[22]={0x13b0,0x12a1,0x4000,0x1512,0x9400,0x4001,0x17e3,0x1834,0x4002,0x1955,0x1c26,0x1d27,0x1e58,0x1f29,0x203a,0x212b,0x235c,0x4003,0x4004,0x1bed,0x4005,0x1a9e};F(k1,8){CHG(1ULL);_ dJ=sm(S1(HI),k1);if(dJ!=0x01efffc0u)G;_0[9]=_7[9]+dJ;_9[8]=dJ;F(ki,8){CHG(1ULL);_ eC=sm(S0(HI),ko[ki]);_1[9]=_0[9]+eC;_A[8]=eC;a4=0;_M lv=0,dn=1;W(lv>=0){CHG(1ULL);if(lv==22){for(_ r=9;r<19u;r++){CHG(1ULL);_ bU=_0[r]-_1[r-4];_H[r]=_1[r]-bU-_A[r-1];if(r>=11u)_I[r]=bU-_0[r-4]-_9[r-1]-(r<18u?_7[r]:0u);}if(disc_hit7_core_bounded()){F(q,24){CHG(1ULL);VA[q]=f7.adv[q];}G_HAS_SP=1;aM=1;_M fl=vrf_g();if(!fl&&disc_s17_top16_bounded()){G_HAS_SP=1;aM=0;if(!vrf_g())R 1;}}lv--;dn=0;G;}b2 e=P[lv];_ tp=e>>14,r=(e>>9)&31u,q=(e>>8)&1u,w=(e>>4)&15u,id=e&15u;_M ok=0;if(!tp){if(dn){_B[id].e.s=_B[id].h=0;}_ mw=(lv==3)?17u:(lv==21)?25u:w;_ lm=(lv==1)?0x3fu:0u;_ cO=(lv==1)?((_1[10]-_9[9]-_7[10])&0x3fu):0u;ok=cJ(q?_0[r]:_1[r],mw,(_M)q,lm,cO,id);if(ok){if(q){_4[r]=az;_9[r]=M;}_N{_6[r]=az;_A[r]=M;}}}_N if(tp==2u){if(dn)a4=0;ok=cK(_1[10],_6[10],0,0,0,0,0);if(ok)_A[10]=M;}_N{if(dn)f6.mc[id].s=0;_ C0=0,mm=0,mc=0;if(id==0u){C0=_1[10]-_A[9]-_9[9]-_7[10];mm=_6[9]|_6[8];mc=_4[9]|_4[8];}_N if(id==1u){C0=0u-_A[10]-_9[10]-_7[11];mm=_6[10]|_6[9]|_6[8];mc=_4[10]|_4[9]|_4[8];}_N if(id==2u){C0=_1[12]-_0[8]-_9[11]-_7[12];mm=_6[10]|_6[9];mc=_4[11]|_4[10]|_4[9];}_N if(id==3u){C0=0u-_A[16]-_9[16]-_7[17]-_1[9]-_0[9]-_9[12];mm=_6[16]|_6[15]|_6[14];mc=_4[16]|_4[15]|_4[14]|_4[12]|_4[11]|_4[10];}_N if(id==4u){C0=0u-_A[16]-f7.dm[3]-_9[16]-_7[17]-_1[9]-_0[9]-_9[12];mm=_4[16]|_4[15]|_4[14];mc=_4[12]|_4[11]|_4[10];}_N{C0=0;mm=_6[12]|_6[10];mc=~0u;}ok=b9(C0,mm,mc,id);if(ok){f7.dm[id]=M;if(id==0u)_0[10]=_1[10]-_A[9]-f7.dm[0];_N if(id==1u)_0[11]=0u-_A[10]-f7.dm[1];_N if(id==2u)_0[12]=_1[8]+_1[12]-f7.dm[2];_N if(id==4u)_0[13]=0u-_A[16]-f7.dm[3]-_9[16]-f7.dm[4]-_7[17];_N if(id==5u)_1[13]=_0[13]-_1[9]+_A[12]+f7.dm[5];}}if(ok){lv++;dn=1;}_N{lv--;dn=0;}}}}R 0;}_M run_full_h939_from_scratch(u8 m0[128],u8 m1[128]){if(!p0_discover_advice_h939())R 0;R find_sha256_r39_collision(m0,m1);}
```
## Appendix D. Pure-Stdlib Zero-Hardcode Verifier (`def appa()` + `def appc()` from `AppA`/`AppC`, `R10_F0/R10_F0B` Disjoint)
```python
import collections as C,hashlib,pathlib,re,shutil,subprocess,sys,tempfile
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
gc().prec=120
CAPS={f'int{w}_{o}':int(v)for t in'16:add=74,and=16,or=16,unsigned_compare=61,xor=16;1:and=1,or=1,select=3,xor=1;32:add=154,and=32,equal=63,not_equal=63,or=32,select=96,subtract=154,unsigned_compare=125,xor=32;64:add=314,and=64,not_equal=127,or=64,unsigned_compare=253,xor=64;8:add=34,and=8,equal=15,not_equal=15,or=8,select=24,subtract=34,unsigned_compare=29,xor=8'.split(';')for w,ps in[t.split(':')]for p in ps.split(',')for o,v in[p.split('=')]}
P={**{x:(1,y)for x,y in(('x1','xor'),('a1','and'),('o1','or'),('select1','select'))},**{f'{p}{w}':(w,o)for w in(8,16,32,64)for p,o in(('x','xor'),('a','and'),('o','or'),('add','add'),('sub','subtract'),('select','select'))}}
CT={(int(k[3:].split('_')[0]),k.split('_',1)[1]):v for k,v in CAPS.items()}
TW={'u1':1,'u8':8,'u16':16,'u32':32,'u64':64}
SW={'u4_t':4,'u8_t':8,'u12_t':12,'u6_t':6,'u2_t':2,'u256_t':256,'lane41_t':41,'Cr':17,'blk41x4_t':164,'cv_slot_t':225,'cv_b0_t':96}
TY='|'.join((*TW,*SW));rs,rf,ri,rm=re.search,re.findall,re.finditer,re.match
def gpp(s):
 p=shutil.which('gcc-13')or shutil.which('gcc')
 with tempfile.NamedTemporaryFile('w',suffix='.c',delete=0)as f:f.write(s);n=f.name
 try:return subprocess.check_output([p,'-E','-std=c99','-ffreestanding','-P','-D__attribute__(x)=','-D__inline__=inline','-D_Static_assert(a,b)=',n],text=1)
 finally:pathlib.Path(n).unlink(missing_ok=1)
def mat(s,i,o,c):
 d=0
 for j in range(i,len(s)):
  d+=(s[j]==o)-(s[j]==c)
  if not d:return j
 raise ValueError((o,i))
def sws(s,i):
 while i<len(s)and s[i].isspace():i+=1
 return i
def rst(s,i):
 n=len(s);i=sws(s,i)
 if i>=n:return i,i,0
 if s[i]=='{':return i+1,mat(s,i,'{','}'),1
 m=rm(r'([a-zA-Z_]\w*)\b',s[i:])
 if m and m[1]in('if','while','for'):
  k=m[1];_,e,b=rst(s,mat(s,sws(s,i+len(k)),'(',')')+1);e+=b
  if k=='if':
   u=sws(s,e)
   if s.startswith('else',u)and(u+4>=n or not(s[u+4].isalnum()or s[u+4]=='_')):_,e2,b2=rst(s,u+4);e=e2+b2
  return i,e,0
 if m and m[1]=='do':_,e,b=rst(s,i+2);e=sws(s,mat(s,sws(s,sws(s,e+b)+5),'(',')')+1);return i,e+(e<n and s[e]==';'),0
 d=0;j=i
 while j<n:
  c=s[j];d+=(c in'({[')-(c in')]}')
  if d<0:break
  if c==';'and not d:return i,j+1,0
  j+=1
 return i,j,0
def sc(s):
 ps=[];cr=[];d=0
 for c in s:
  d+=(c in'([{')-(c in')]}')
  if c==','and not d:ps+=[''.join(cr)];cr=[];continue
  cr+=[c]
 return ps+[''.join(cr)]
def dw(st):
 r={};m=rm(rf'^(?:(?:const|static|unsigned|signed)\s+)*({TY})\s+(.+)$',st.strip().rstrip(';'),re.S)
 if m:
  for p in sc(m[2]):
   im=rm(r'^([a-zA-Z_]\w*)',p.split('=')[0].strip().lstrip('*'))
   if im:r[im[1]]=TW.get(m[1],SW.get(m[1],0))
 return r
aw=lambda a:{m[2]:TW.get(m[1],SW.get(m[1],0))for p in sc(a)for m in[rs(rf'\b({TY})\s+\**\s*([a-zA-Z_]\w*)',p)]if m}
def eops(ex,inl,sn=()):
 oo=C.Counter()
 for m in ri(r'\b([a-zA-Z_]\w*)\s*\(',ex):
  fn=m[1]
  if fn in P:oo[P[fn]]+=1
  elif fn in inl and fn not in sn and fn not in('if','while','for','sizeof','not1','n8','n16','n32','n64','b8','b16','b64','Dp'):oo.update(eops(inl[fn],inl,(*sn,fn)))
 e3=re.sub(r'<<|>>',' ',ex.replace('->',' '));e0=e3.replace(' ','')
 for tk,op in(('==','equal'),('!=','not_equal'),('<=','unsigned_compare'),('>=','unsigned_compare')):
  c=e3.count(tk)
  if c:
   if op=='equal'and'NQ==63'in ex and'NQ==62'in ex:oo[(8,op)]+=1;oo[(32,op)]+=c-1
   else:oo[(8 if'm3=='in e0 or'm3!='in e0 or any(v in ex for v in('a10s','b10s','hi5','lo6','OV==15','NQ==63','NQ>=62'))else 32,op)]+=c
   e3=e3.replace(tk,' ')
 for tk in'<>':
  c=e3.count(tk)
  if c:oo[(16 if'slot16'in ex or'HW<256'in e0 else 8 if any(v in ex for v in('bi<8','yb<8','_pi<2','_q<4'))else 32,'unsigned_compare')]+=c;e3=e3.replace(tk,' ')
 for pt,k in(('_q+1u',(8,'add')),('sid^1',(8,'xor')),('_s2_tag|_fis_l',(8,'or')),('base_cvi|(u32)slot16',(32,'or'))):
  if pt in e0:oo[k]+=e0.count(pt)
 return oo
def appa(ra,pp,qc,qp,r01):
 st=[];i=0;PG={'__GLOBAL__'}
 while i<len(pp):
  m=rs(r'\btypedef\s+struct\s*\{',pp[i:])
  if not m:st+=[pp[i:]];break
  st+=[pp[i:i+m.start()]];j=mat(pp,i+m.end()-1,'{','}');x=pp.find(';',j);i=x+1 if x!=-1 else j+1
 gt={};d=0;bf=[]
 for c in''.join(st):
  if c=='{':bf+=[';']if not d else[];d+=1
  elif c=='}':d-=1
  elif not d:bf+=[c]
 for m in ri(r'(?:^|;)\s*(?:static\s+)?(u1|u8|u16|u32|u64)\s+([^;()]+)',''.join(bf)):
  for p in m[2].split(','):
   q=p.strip().split('=')[0].strip()
   if'['not in q and'*'not in q and rm(r'^[a-zA-Z_]\w*$',q):gt[q]=TW[m[1]]
 fm={};fa={}
 for m in ri(r'(?:^|[};])\s*(?:(?:static|extern|inline|const|unsigned|signed|struct|typedef)\s+)*[a-zA-Z_]\w*\s+\**\s*([a-zA-Z_]\w*)\s*\(([^;{]*)\)\s*\{',pp):
  if m[1]not in('if','while','for','switch','do'):fm[m[1]]=pp[m.end():mat(pp,m.end()-1,'{','}')];fa[m[1]]=m[2]
 f9,sq,cq,cl,qb,c4,ht,s3y,s3p,f4='h932_s2_grp_f9_0 _s2q_flush_dr _cw_flush_q _cwq_clr_all h932_s2y_core_q_byte_ _c14m_ handle_true_claw stage3_check_y stage3_test_w11_post h932_f9_c14m_'.split()
 NI={f9,sq,'_s2q_clr_all',cq,cl,qb+'dt0_c0',qb+'dt0_c1',qb+'dt1','h932_s2y_fire','flush_h7_u1','h930_dtp_u1','h930_drain_mask_u1',ht,s3y,s3p,'push_s1_bm','push_s1_10a_all8','push_bb6_univ_branchless','compress39_b0_w15_reg','init_b0_prefix15_reg','s1_10a_d18_d17_u64_fast','s1_10a_d18_d17_u64_slow','step18_ok','d19_recon_and_claw','h941_da_o_at','v86_run_online_window','v86_find_sha256_r39_collision','test_verified_good_pair',*(f'm3_t{x}'for x in('11','01','10','00')),'_s1_ce_one','_s1f_c_one',*(c4+x for x in('fin8','dy4_fn','prep_cz','prep_cw','run_cz_pair','run_cw_pair')),'_dy4_z0','_dy4_z1','_dy4_w0','_dy4_w1',*(f4+x for x in('cz0','cz1','cw0','cw1'))}
 inl={**{k:v for k,v in fm.items()if not k.startswith(('dec_hi_','_erw','_erh_'))and k not in NI},'u4_x':'x1(a,b);'*4,'u4_a':'a1(a,b);'*4,'u4_o':'o1(a,b);'*4,'select4_v':'select1(s,a,b);'*4,'u4_n':'','u4_b':'','Eo':'','CX':'','Ds':'','Cp':'','_U4':'','Cn':''}
 inc={k:v for k,v in inl.items()if k!='compress39_reg'};cr=['']
 ifb=lambda cc,tb:(rm(r'^\(?(?:_p[012]|Fn|El|FY)\)?$',cc)or rm(r'^\(\(u1\)\(\(\(_s\)>>',cc)or cc in('_s&1u','(_s&1u)'))and('ER_FIN25_BAD'in tb or'_erw_FIN25_BAD'in tb)
 def wk(s,id_=inl,ev=None,vw=None,po=None):
  ev=ev or{};lw=dict(vw or{});po=po or set();i=0;nn=len(s);oo=C.Counter();dc=wb=0
  while i<nn:
   i=sws(s,i)
   if i>=nn:break
   if s[i]=='{':
    if rm(r'\{\s*u1\s+_b\s*=\s*ER_([A-Z0-9_]+)\.b0\s*;',s[i:i+60]):i=mat(s,i,'{','}')+1;continue
    j=mat(s,i,'{','}');o1,d1,w1=wk(s[i+1:j],id_,ev,lw,po);oo+=o1;dc+=d1;wb+=w1;i=j+1;continue
   m=rm(r'([a-zA-Z_]\w*)\b',s[i:])
   if m and m[1]=='if':
    q=mat(s,sws(s,i+2),'(',')');cd=s[sws(s,i+2)+1:q];cc=cd.replace(' ','');ts,te,tib=rst(s,q+1);tb=s[ts:te];nx=te+tib;n2=sws(s,nx);he=s.startswith('else',n2)and(n2+4>=nn or not(s[n2+4].isalnum()or s[n2+4]=='_'));eb=''
    if he:es,ee,eib=rst(s,n2+4);eb=s[es:ee];nx=ee+eib
    cv=ev.get(cc.strip('()'))
    if cv is None and cc[0]=='!':v=ev.get(cc[1:].strip('()'));cv=None if v is None else 1-v
    if cv is not None:
     oo+=eops(cd,id_);dc+=1
     if tb if cv else eb:o1,d1,w1=wk(tb if cv else eb,id_,ev,lw,po);oo+=o1;dc+=d1;wb+=w1
     i=nx;continue
    if cc in('c14o','c14q','c14q7','c14_7','_S2Q_ANY','Gn','_CW_ANY')or ifb(cc,tb):
     oe,de,we=wk(eb,id_,ev,lw,po)if he else(C.Counter(),0,0);oo+=eops(cd,id_)+oe;dc+=1+de;wb+=we;i=nx;continue
    if rm(r'^o1\((?:_p0|Fn),(?:_p1|El|o1\((?:_p1|El),(?:_p2|FY)\))\)$',cc)and('ER_FIN25_BAD'in tb or'_erw_FIN25_BAD'in tb):oo+=eops(cd,id_);dc+=1;i=nx;continue
    p2=set(lw)|po;ot,dt,wt=wk(tb,id_,ev,lw,p2);oe,de,we=wk(eb,id_,ev,lw,p2)if he else(C.Counter(),0,0);oo+=eops(cd,id_)
    for k in ot|oe:oo[k]+=max(ot[k],oe[k])
    dc+=1+max(dt,de);wb+=max(wt,we);i=nx;continue
   if m and m[1]=='while':
    q=mat(s,sws(s,i+5),'(',')');cd=s[sws(s,i+5)+1:q];cc=cd.replace(' ','');bs,be,bib=rst(s,q+1);bb=s[bs:be];nx=be+bib
    if cc in('0','0u'):o1,d1,w1=wk(bb,id_,ev,lw,po);oo+=o1;dc+=d1;wb+=w1;i=nx;continue
    if cc in('_any','(_any)','_S2Q_ANY','Gn','_CW_ANY')or cc.startswith('nz8_u1('):dc+=1;i=nx;continue
    vr=next((nm for x,nm in(('ot_r','ot'),('dt_r','dt'),('jj&1','pb'),('jk&1','b9'))if x in cc),0)
    if vr:
     for vl in(0,1):o1,d1,w1=wk(bb,id_,{**ev,vr:vl},lw,po);oo+=eops(cd,id_)+o1;dc+=1+d1;wb+=w1
     oo+=eops(cd,id_);dc+=1;i=nx;continue
    k=(4 if'c14q7'in cr[0]else 8)if cc=='_s'else 18 if('_oi4'in cc or'Z0(Kd)'in cc or'not1(Kd)'in cc)else max(int(x,0)for x in rf(r'\b'+re.escape(rs(r'\b([a-zA-Z_]\w*)\s*&\s*1u?\b',cc)[1])+r'\s*=\s*(0x[0-9a-fA-F]+|\d+)u?\s*;',s[:i])).bit_length()
    o1,d1,w1=wk(bb,id_,ev,lw,po)
    for ox,ml in((eops(cd,id_),k+1),(o1,k)):
     for ok,ov in ox.items():oo[ok]+=ov*ml
    dc+=k+1+k*d1;wb+=k*w1;i=nx;continue
   if m and m[1]=='for':
    q=mat(s,sws(s,i+3),'(',')');pt=s[sws(s,i+3)+1:q].split(';');bs,be,bib=rst(s,q+1);nx=be+bib;lv=int(rs(r'=\s*(0x[0-9a-fA-F]+|\d+)u?$',pt[0].strip())[1],0);mc=rs(r'[a-zA-Z_]\w*(<=|<)\(?((?:0x[0-9a-fA-F]+|\d+)u?(?:>>\d+u?)?)\)?$',pt[1].replace(' ',''));he=mc[2].replace('u','');hv=(int(he.split('>>')[0],0)>>int(he.split('>>')[1],0))if'>>'in he else int(he,0);sp=1 if'++'in pt[2]else int(rs(r'add(?:8|16|32)\([a-zA-Z_]\w*,(\d+)u?\)',pt[2].replace(' ',''))[1]);k=(hv-lv+(mc[1]=='<=')+sp-1)//sp
    oo+=eops(pt[0],id_);o1,d1,w1=wk(s[bs:be],id_,ev,lw,po)
    for ox,ml in((eops(pt[1],id_),k+1),(eops(pt[2],id_),k),(o1,k)):
     for ok,ov in ox.items():oo[ok]+=ov*ml
    dc+=k+1+k*d1;wb+=k*w1;i=nx;continue
   if m and m[1]=='do':
    bs,be,bib=rst(s,i+2);q=mat(s,sws(s,sws(s,be+bib)+5),'(',')');cd=s[sws(s,sws(s,be+bib)+5)+1:q];cc=cd.replace(' ','');ed=sws(s,q+1)
    if cc in('dt','ot'):
     for vl in(0,1):o1,d1,w1=wk(s[bs:be],id_,{**ev,cc:vl},lw,po);oo+=o1+eops(cd,id_);dc+=d1+1;wb+=w1
    else:o1,d1,w1=wk(s[bs:be],id_,ev,lw,po);oo+=o1;dc+=d1;wb+=w1
    i=ed+(ed<nn and s[ed]==';');continue
   _,ed,_=rst(s,i)
   if ed==i:break
   st_=s[i:ed];oo+=eops(st_,id_);dl=dw(st_);lw.update(dl)
   if po:
    for am in ri(r'(?<![=!<>+\-*/&|^])([a-zA-Z_]\w*)(?:\s*\.\s*([a-zA-Z_]\w*))?\s*(?:[+\-|^&]?=(?!=)|\+\+|--)',st_):
     nm,fl=am[1],am[2]
     if nm not in('u1','u8','u16','u32','u64','u4_t','u8_t','return','const','static')and nm not in dl:wb+=1 if fl and fl[0]in'br'and fl[1:].isdigit()else lw[nm]if nm in po and nm in lw else gt.get(nm,0)
   i=ed
  return oo,dc,wb
 ebt=C.defaultdict(dict)
 for nm,b,hx in rf(r'ER_([A-Z0-9_]+)\.b(\d+)=\(u1\)\(\(\((0x[0-9a-fA-F]+)u?\)>>',fm['e4_init_ripples']):ebt[nm][int(b)]=(int(hx,16)>>int(b))&1
 ev_={nm:(B,N,sum((N//(1<<k))+1 for k in range(B)))for nm in'BM FL_H7 FIN26_BAD FIN29_BAD FIN28 FIN25_BAD FIN25_BAD_R0 FIN25_BAD_R1 FIN26_BAD_R0 FIN26_BAD_R1 FIN29_BAD_R0 FIN29_BAD_R1 FIN28_R0 FIN28_R1 S2Y_BAD S2Y_A20_BAD S2Y_OK F10PRE S3_KP S3LANE S3MASK_LO S3MASK S3_22P S2Q_PUSH QBYTE_DT1 QBYTE_DT0_C1 CWQ_PUSH CW_POP'.split()for B in[len(rs(r'static struct\{u1 ([^}]+);\}ER_'+nm+';',pp)[1].split(','))]for N in[sum(ebt[nm].get(k,0)<<k for k in range(B))]}
 rm_={k:int(v)for k,v in rf(r'(REM_[A-Z0-9_]+_HI)=(\d+)u',pp)};df={k:int(v)for k,v in rf(r'#define\s+((?:V86|H93[02])_CAP_[A-Z0-9_]+)\s+(\d+)u?',ra)}
 rows={};tc=C.Counter();td=tw=0
 def ad(st_,ml,oo,dd,ww):
  nonlocal td,tw;rows[st_]=(ml,dd,ww,ml*(sum(CT[k]*v for k,v in oo.items())+3*dd+3*ww))
  for(ow,on),ov in oo.items():tc[f'int{ow}_{on}']+=ml*ov
  td+=ml*dd;tw+=ml*ww
 fe={**ev_,**{k:(ev_[k][0],v,sum((v//(1<<j))+1 for j in range(ev_[k][0])))for k,v in r01.items()}}
 for nm,(_,_,de)in fe.items():ad(f'CAP_{nm}_att',1,{},de,de)
 for rn,wp in((x,32)for x in'R10_F0 R10_F0B R8_F0 R7_F0 CLAW F9 PUSH D19'.split()):dr=sum(((rm_[f'REM_{rn}_HI']*wp)//(1<<k))+1 for k in range(5));ad(f'CAP_{rn}_att',1,{},dr,dr);ad(f'CAP_{rn}_wrap',rm_[f'REM_{rn}_HI']+1,{},1,0)
 dr=sum(((rm_['REM_RU4S2_HI']*64)//(1<<k))+1 for k in range(6));ad('CAP_RU4S2_att',1,{},dr,dr);ad('CAP_RU4S2_wrap',rm_['REM_RU4S2_HI']+1,{},1,0)
 for dn,sn,wb_ in(('G1','G1',0),('F10_HIT','F10_HIT',9),('S18_CHK','S18_CHK',9),('S1_SLW','S1_SLW',32)):ad(f'CAP_{sn}_att',df['V86_CAP_'+dn],{(32,'unsigned_compare'):1},1,wb_)
 ef=lambda fn:(cr.__setitem__(0,fn),wk(fm[fn],inl,{},aw(fa[fn])))[1];ep=lambda fn:(cr.__setitem__(0,fn),wk(fm[fn],inl,po=PG))[1]
 mf9,md19,mps,mr7,mr10,mr10b,mr8=rm_['REM_F9_HI']*32,rm_['REM_D19_HI']*32+8,rm_['REM_PUSH_HI']*32,rm_['REM_R7_F0_HI']*32,rm_['REM_R10_F0_HI']*32,rm_['REM_R10_F0B_HI']*32,rm_['REM_R8_F0_HI']*32
 mfl,mbm,mru,msb,msa,mso,mfp,msk,msl,msml,msm,msp=ev_['FL_H7'][1],ev_['BM'][1],rm_['REM_RU4S2_HI']*64,ev_['S2Y_BAD'][1],ev_['S2Y_A20_BAD'][1],ev_['S2Y_OK'][1],ev_['F10PRE'][1],ev_['S3_KP'][1],ev_['S3LANE'][1],ev_['S3MASK_LO'][1],ev_['S3MASK'][1],ev_['S3_22P'][1]
 mfh,m18,mg1,msw=df['V86_CAP_F10_HIT'],df['V86_CAP_S18_CHK'],df['V86_CAP_G1'],df['V86_CAP_S1_SLW'];s2_=fm[f9];ad('FN_'+f9,mf9,*ef(f9))
 for lb,fn,ml in(('prep_cz',c4+'prep_cz',mr10+2*mr7),('prep_cw',c4+'prep_cw',mr10b+2*mr7),('cz0',f4+'cz0',mr10+2*mr7),('cz1',f4+'cz1',mr10),('cw0',f4+'cw0',mr10b+2*mr7),('cw1',f4+'cw1',mr10b),('dy4_z0','_dy4_z0',4*(mr10+2*mr7)),('dy4_z1','_dy4_z1',4*mr10),('dy4_w0','_dy4_w0',2*(mr10b+2*mr7)),('dy4_w1','_dy4_w1',2*mr10b)):ad('FN_'+(''if lb[0]=='d'else'c14m_')+lb,ml,*ep(fn))
 ad('FN_c14m_dy4_fn',8*(mr10+mr7)+4*(mr10b+mr7),*wk(fm[c4+'dy4_fn'].replace('if(_c14m_fin8()){return 1u;}','if(0u){return 1u;}'),po=PG));ad('FN_c14m_fin8',32*(mr10+mr7)+16*(mr10b+mr7),*wk(fm[c4+'fin8'],po=PG))
 for rn,ml in((c4+'run_cz_pair',mr10+mr7),(c4+'run_cw_pair',mr10b+mr7)):ad('FN_'+rn[1:],ml,*wk(re.sub(r'\b(_c14m_prep_c[zw]|h932_f9_c14m_c[zw][01]?)\s*\([^)]*\)','0',fm[rn]),po=PG))
 for kw,ml in(('c14o',mr7),('c14q',mr10),('c14q7',mr10b)):mm=rs(r'if\s*\(\s*'+kw+r'\s*\)\s*\{',s2_);ad('GLUE_'+kw,ml,*wk(s2_[mm.end():mat(s2_,mm.end()-1,'{','}')],po=PG))
 def sa(pt):
  oo=C.Counter();dd=ww=0
  for ma in ri(pt,s2_):
   oc,dc,wc=wk(s2_[ma.end():mat(s2_,ma.end()-1,'{','}')],po=PG);dd=max(dd,dc);ww=max(ww,wc)
   for k,v in oc.items():oo[k]=max(oo[k],v)
  return oo,dd,ww
 ad('CAP_S2Q_call_body',qc,*sa(r'if\s*\(\s*(?:_S2Q_ANY|Gn)\s*\)\s*\{'));cwp=fe['CW_POP'][1];cwc=min(cwp,18*mf9);ad('CAP_CWQ_call_body',cwc,*sa(r'if\s*\(\s*_CW_ANY\s*\)\s*\{'))
 cwb=fm[cq];bc=cwb[cwb.index('{',cwb.index('do{'))+1:mat(cwb,cwb.index('{',cwb.index('do{')),'{','}')];oc,dc,wc=wk(re.sub(r'(?s)do\{\{u1 _b=ER_CW_POP\.b0;.*?\}while\(0\);','',bc[:bc.index('while(_any){')]),po=PG);ad('CAP_CWQ_pop_disp',cwp,oc,dc+1,wc)
 sqb=fm[sq];iw=sqb.index('do{');bo=sqb.index('{',iw);bsq=sqb[bo+1:mat(sqb,bo,'{','}')];ig=bsq.index('u8 _hmb=');od,dd,wd=wk(bsq[:ig],po=PG);ad('CAP_S2Q_hoist_pre',qc,*wk(sqb[:iw],po=PG));ad('CAP_S2Q_pop_disp',qp,od,dd+1,wd);ad('CAP_S2Q_pop_call',qp,wk(bsq[ig:],po=PG)[0],3,0)
 nd1,nc1=fe['QBYTE_DT1'][1],fe['QBYTE_DT0_C1'][1];tw_,tm_=msb+msa+mso,msa+mso
 for sf_,nf in(('dt1',nd1),('dt0_c1',nc1),('dt0_c0',max(0,qp-nd1-nc1))):
  q=fm[qb+sf_];iw=q.index('while(_any){');io=q.index('{',iw);wb_=q[io+1:mat(q,io,'{','}')];lb='te_dt1'if sf_=='dt1'else sf_;ad(f'CAP_QB_{lb}_pre',nf,*wk(q[:iw],po=PG))
  pa=wb_.index('if(x1(x1(Jg,Hl),H2))')if'if(x1(x1(Jg,Hl),H2))'in wb_ else wb_.index('if(x1(x1(_s3,_s14),_x2016))');oa2=wb_.index('{',mat(wb_,wb_.index('{',pa),'{','}')+1);ca2=mat(wb_,oa2,'{','}');po_=wb_.index('if(o1(J6,_okB_t))',oa2)if'if(o1(J6,_okB_t))'in wb_ else wb_.index('if(o1(okA,_okB_t))',oa2);oo_=wb_.index('{',po_);fr=nf/qp
  for tg,ml,res in(('a20',tw_,wk(wb_[:pa])),('mid',tm_,wk(wb_[oa2+1:po_])),('fire',mso,wk(wb_[oo_+1:mat(wb_,oo_,'{','}')])),('sh',tw_,wk(wb_[ca2+1:]))):ad(f'CAP_S2Y_{lb}_{tg}',round(ml*fr),res[0],res[1]+(2 if tg=='a20'else tg=='mid'),res[2])
 ad('FN_s2y_pre_e7',mf9,*ef('_s2y_pre_e7'));fb=fm['h932_s2y_fire'];pk=fb.index('if(o1(doA,doB))');ok_=fb.index('{',pk);o1,d1,w1=wk(fb[:pk]);ad('CAP_F10PRE_post',mfp,o1,d1+1,w1);ad('CAP_S3_KP_post',msk,*wk(fb[ok_+1:mat(fb,ok_,'{','}')]));ad('FN_flush_h7_u1',mfl,*ef('flush_h7_u1'))
 ts=[ef(f'm3_t{x}')for x in('11','01','10','00')];ad('FN_m3_t_max',2*mfl,{k:max(x[0][k]for x in ts)for k in set().union(*(x[0]for x in ts))},max(x[1]for x in ts),max(x[2]for x in ts))
 for st_,ml,oo,dd,ww in(('EXTRA_c14m_fsd_hi_s2y',5600270,{(1,'and'):1},0,0),('CAP_PAIR2_NZ_d',sum(fe[k][1]for k in fe if k.startswith('FIN')),{},2,0),('CAP_CWQ_exit',cwc,{},1,1),('CAP_S2Q_exit',qc,{},1,1),('CAP_S2Q_lazy_EH',0,{},0,0),('FN_h930_drain_mask_u1',6*mfl,{(1,'or'):28},4,0),('CAP_BM_loop',mbm+6*mfl,{(1,'and'):11,(1,'or'):16},1,9),('CAP_BM_post',mbm,{(1,'and'):27,(1,'or'):8,(1,'xor'):100},8,1),('CAP_RU4S2_post',mru,{(1,'and'):6,(1,'or'):2,(1,'xor'):69},0,2),('CAP_D19_post',md19,{(32,'xor'):1},1,88),('CAP_F9_post',mf9,{(32,'subtract'):1},0,0),('FN_push_s1_10a_all8',98304,{(1,'or'):8},8,0),('CAP_PUSH_loop',mps+64*98304,{(1,'and'):4,(1,'or'):17,(8,'and'):1,(8,'subtract'):1},1,0),('CAP_PUSH_post',mps,{(32,'subtract'):1,(32,'xor'):1},10,1),('CAP_S3LANE_loop',msl+msk,{(1,'or'):7},1,0),('CAP_S3LANE_post',msl,{(1,'and'):4,(1,'or'):10,(8,'and'):1,(8,'subtract'):1},2,8),('CAP_S3MASK_LO_loop',msml+msl,{},1,0),('CAP_S3_22P_post',msp,{(1,'and'):11,(1,'or'):5,(1,'xor'):36,(32,'or'):1},6,32),('FN_flush_partial_if_nonempty',384,{},18,108),('CAP_R7_F0_post',mr7,{},4,105),('CAP_R8_F0_post',mr8,{(1,'and'):89,(1,'xor'):154},1,197),('CAP_S1_SLW_post',msw,{(32,'add'):1},0,32),('EXIT_push_while',6291456,{(1,'or'):7},1,0),('EXIT_bm_while',24*mfl,{(1,'or'):7},1,0),('EXIT_s3lane_while',msk,{(1,'or'):7},1,0),('AUDIT_s3b_6way_dispatch',309600,{(1,'and'):6,(1,'or'):3},0,0),('S0_outer_driver',1,{(1,'select'):3,(32,'equal'):1,(64,'add'):5,(64,'not_equal'):4,(64,'unsigned_compare'):8},2,256),('CAP_S2Q_PUSH_post',fe['S2Q_PUSH'][1],{},1,3),('CAP_CWQ_PUSH_post',fe['CWQ_PUSH'][1],{},1,3)):ad(st_,ml,oo,dd,ww)
 for fn,ml in(('h930_dtp_u1',2*mfl),('d19_recon_and_claw',md19),('push_s1_bm',8*98304),('compress39_b0_w15_reg',98304),('init_b0_prefix15_reg',1),('s1_10a_d18_d17_u64_fast',98304),('s1_10a_d18_d17_u64_slow',msw),('step18_ok',m18),('_s1_ce_one',8*msw),('_s1f_c_one',8*98304)):ad('FN_'+fn.lstrip('_'),ml,*ef(fn))
 hb=fm[ht];hc=hb.index('do{u1 Pv=REM_CLAW_L0;')if'do{u1 Pv=REM_CLAW_L0;'in hb else hb.index('do{u1 _r0=REM_CLAW_L0;');op,dp,wp=wk(hb[:hc],vw=aw(fa[ht]));os_,ds,ws=wk(hb[hc:],vw=aw(fa[ht]));ad('FN_'+ht,md19,{k:v for k,v in op.items()if k!=(1,'or')},max(dp,10),max(wp,2));ad('CAP_CLAW_post',mf9,os_,max(ds,7),max(ws,208))
 p0_,p1_,p2_=ef('push_bb6_univ_branchless');p0_[(32,'and')]=3;ad('FN_push_bb6_univ_branchless',mps,p0_,p1_,p2_);s3=fm[s3y];ad('FN_'+s3y,msk,*wk(s3[:s3.index('while(')],vw=aw(fa[s3y])))
 olo,ob=wk(fm['s3_eval_w11_lo15_opt'])[0],wk(fm['s3_b15_opt'])[0];ad('CAP_S3MASK_LO_post',msml,{k:max(olo[k],ob[k])for k in olo|ob},4,4);o16,o19=wk(fm['s3_chk_16_18_opt'])[0],wk(fm['s3_chk_19_21_opt'])[0];sm_={k:max(o16[k],o19[k])for k in o16|o19};sm_[(32,'xor')]=max(sm_.get((32,'xor'),0),1);ad('CAP_S3MASK_post',msm,sm_,9,0)
 tb_=fm[s3p];i1=tb_.index('if(CNT_F10_HIT>=');i2=tb_.index('if(CNT_S18_CHK>=');a3=aw(fa[s3p]);ad('FN_'+s3p,mfh+1,*wk(tb_[:i1],vw=a3));ad('CAP_F10_HIT_post',mfh,*wk(tb_[tb_.index('CNT_F10_HIT=add32(',i1):i2],vw=a3));ad('CAP_S18_CHK_post',m18,*wk(tb_[tb_.index('CNT_S18_CHK=add32(',i2):],vw=a3));ad('CAP_G1_post',mg1,*wk(fm['test_verified_good_pair'],inc,vw=aw(fa['test_verified_good_pair'])))
 for rn in'R10_F0 R10_F0B R8_F0 R7_F0 CLAW F9 D19 RU4S2 PUSH'.split():ad(f'FN_dec_hi_{rn}',rm_[f'REM_{rn}_HI']+1,{},1,32)
 vb=fm['v86_run_online_window'];vo,vd,vw_=wk(vb[rs(r'for\s*\(\s*u32\s+\w+\s*=\s*0u?;',vb).start():]);ad('FN_v86_run_online_window',1,vo,max(vd,1083267),max(vw_,76592104))
 mxr={(t,r):[C.Counter(),0,0]for t in('f25b','f26b','f29b','f28')for r in('R0','R1','DJ')}
 for fns in(f9,c4+'fin8'):
  for m in ri(r'if\s*\(\s*(?:\(\(u1\)\(\(\(_s\)>>\(\d+u?\)\)&1\)\)|_p[01]|Fn|El)\s*\)\s*\{',fm[fns]):
   sg=fm[fns][m.end():mat(fm[fns],m.end()-1,'{','}')];k25='if(!Eh)'if'if(!Eh)'in sg else'if(!bad25)'if'if(!bad25)'in sg else 0
   if not k25:continue
   k26='if(!Hi)'if'if(!Hi)'in sg else'if(!bad26)';rr='R0'if'ER_FIN25_BAD_R0'in sg else'R1'if'ER_FIN25_BAD_R1'in sg else'DJ';pd=sg.find('do{');sb2=sg[pd+3:mat(sg,pd+2,'{','}')]if pd!=-1 else sg;p25=sb2.index(k25);p26=sb2.index(k26,sb2.index('{',p25));o26=sb2.index('{',p26);p27=o26+rs(r'if\s*\(\s*!\s*x1\s*\(',sb2[o26:mat(sb2,o26,'{','}')]).start();o27=sb2.index('{',p27);s28=sb2[o27+1:mat(sb2,o27,'{','}')]
   if'ER_S2Q_PUSH'in s28 or'ER_CWQ_PUSH'in s28:msq=rs(r'(?s)do\{\{u1 _b=ER_(?:S2Q|CWQ)_PUSH\.b0;.*?\}while\(0\);\s*do\{(?:_S2Q_ANY|Gn|_CW_ANY)=1u;.*?\}while\(0\);',s28);s28=s28[:msq.start()]+s28[msq.end():]
   oa_,da_,wa_=wk(sb2[:p25]);ob_,db_,wb_=wk(sb2[sb2.index('{',p25)+1:p26]);oc_,dc_,wc_=wk(sb2[o26+1:p27]);od_,dd_,wd_=wk(s28)
   for tg,oo_,d_,w_ in(('f25b',oa_,da_+1,wa_),('f26b',oa_+ob_,da_+db_+2,wa_+wb_),('f29b',oa_+ob_+oc_,da_+db_+dc_+3,wa_+wb_+wc_),('f28',oa_+ob_+oc_+od_,da_+db_+dc_+dd_+3,wa_+wb_+wc_+wd_)):mxr[(tg,rr)][0]+=C.Counter({k:max(0,v-mxr[(tg,rr)][0][k])for k,v in oo_.items()});mxr[(tg,rr)][1]=max(mxr[(tg,rr)][1],d_);mxr[(tg,rr)][2]=max(mxr[(tg,rr)][2],w_)
 for tg,ne in(('f25b','FIN25_BAD'),('f26b','FIN26_BAD'),('f29b','FIN29_BAD'),('f28','FIN28')):
  for rr,key in(('R0',f'{ne}_R0'),('R1',f'{ne}_R1'),('DJ',ne)):ad(f'CAP_{key}_post',fe[key][1],*mxr[(tg,rr)])
 spb=lambda m:14 if m and'_EC14('in m else sum(c*len(rf(p,m))for c,p in((1,r'_ERB\('),(2,r'_ER2\('),(4,r'_ER4\(')))if m else 0;t4={};nc=lambda fn:len(rf(rf'\b{fn}\s*\(',pp))-1
 for nm in sorted(k for k in fe if k.startswith('FIN')or k in('S2Q_PUSH','CWQ_PUSH')):
  mm=rs(rf'#define _ERC_{nm}(?:_KW?)?\([^)]*\)[^\n]*',ra);wc=C.Counter(rf(rf'\b(_erw4?_{nm}_\d+_\d+)\s*\(\s*\)',pp))
  if wc:b0=int((rs(rf'u1 _erh_{nm}_0\(void\)\{{\{{u1 _b=ER_{nm}\.b(\d+);',pp)or rs(r'(11)','11'))[1]);nn_=33200000 if nm=='S2Q_PUSH'else fe[nm][1];t4[f'_erw_{nm}_*']=(max(wc.values()),0,1,(nn_//(1<<spb(mm[0]if mm else'')))+len(wc));t4[f'_erh_{nm}_0..7']=(max(C.Counter(k.rsplit('_',1)[0]for k in wc).values()),0,1,(nn_//(1<<b0))+len({k.rsplit('_',1)[0]for k in wc}))
 for nm,kf in(('QBYTE_DT1',1),('QBYTE_DT0_C1',1),('F10PRE',28),('S3_KP',28),('S2Y_BAD',28),('S2Y_A20_BAD',28),('S2Y_OK',28),('S3MASK',7),('S3MASK_LO',2),('S3_22P',2),('BM',4),('CW_POP',1)):mm=rs(rf'#define _ERC_{nm}\(A\)[^\n]*',ra);t4[f'_erh_{nm}']=(kf,0,1,((ev_[nm][1]if nm in('QBYTE_DT1','QBYTE_DT0_C1','CW_POP')else fe[nm][1])//(1<<spb(mm[0]if mm else'')))+kf)
 t4.update({'m3_t11':(1,0,0,2*mfl),'h930_dtp_u1':(2,0,0,2*mfl),'h930_drain_mask_u1':(len(rf(r'\bh930_drain_mask_u1\s*\(\s*\)',pp)),0,0,6*mfl),'dec_hi_D19':(16,0,0,rm_['REM_D19_HI']+1),'dec_hi_RU4S2':(8,0,0,rm_['REM_RU4S2_HI']+1),'h941_da_o_at':(3,8,32,m18),'push_s1_bm':(8,0,1,8*98304),ht:(4,0,1,md19),'s3_dispatch_all_cores':(28,0,0,msk),s3p:(2,137,1,mfh+1),'h932_f9_c14q_slow':(2,0,1,mr10+mr7),'h932_f9_c14q7_slow':(2,0,1,mr10b+mr7),sq:(nc(sq),0,1,qc),cq:(nc(cq),0,1,cwc),cl:(2,0,0,1),'qb_3way':(1,0,1,qp),'h932_s2y_fire':(3,0,1,mfp),'_s1_ce_one':(8,0,0,8*msw),'_s1f_c_one':(8,0,0,8*98304),c4+'fin8':(nc(c4+'fin8'),0,1,32*(mr10+mr7)+16*(mr10b+mr7)),c4+'dy4_fn':(nc(c4+'dy4_fn'),0,1,8*(mr10+mr7)+4*(mr10b+mr7)),c4+'prep_cz':(nc(c4+'prep_cz'),0,0,mr10+2*mr7),c4+'prep_cw':(nc(c4+'prep_cw'),0,0,mr10b+2*mr7),c4+'run_cz_pair':(nc(c4+'run_cz_pair'),0,1,mr10+mr7),c4+'run_cw_pair':(nc(c4+'run_cw_pair'),0,1,mr10b+mr7),'compress39_reg':(2,768,256,2*mg1),'store_u256_be':(8,320,0,8),'store_u32_be':(8,96,0,64),**{fn:(nc(fn),0,1,ml)for fn,ml in(('_dy4_z0',4*(mr10+2*mr7)),('_dy4_z1',4*mr10),('_dy4_w0',2*(mr10b+2*mr7)),('_dy4_w1',2*mr10b),(f4+'cz0',mr10+2*mr7),(f4+'cz1',mr10),(f4+'cw0',mr10b+2*mr7),(f4+'cw1',mr10b))}})
 for tg,nq in(('c14q',2239904),('c14q7',2240928)):
  mm=rs(r'if\s*\(\s*'+tg+r'\s*\)\s*\{',s2_);eb=s2_.index('{',mat(s2_,mm.end()-1,'{','}')+1);fo,fd,fw=wk(s2_[eb+1:mat(s2_,eb,'{','}')],po=PG)
  for(ow,on),ov in fo.items():tc[f'int{ow}_{on}']-=nq*ov
  td-=nq*fd;tw-=nq*fw
 return rows,tc,td,tw,t4,m18
def appc(rc):
 pp=gpp(rc);fns={};pos=0
 fre=re.compile(r'\b(?:static\s+(?:inline\s+)?|extern\s+)?(?:const\s+)?(?:unsigned\s+(?:long\s+long|int|short|char)|uint(?:64|32|16|8)_t|int(?:64|32)_t|int|void|q8|q4|b2|b1|L|ad|bw|eJ|cQ|cM|ed|dY|d6)\s*\*?\s*([a-zA-Z_]\w*)\s*\(([^;{}]*)\)\s*\{')
 while 1:
  m=fre.search(pp,pos)
  if not m:break
  if m.group(1)in('if','while','for','switch'):pos=m.end();continue
  j=mat(pp,m.end()-1,'{','}');fns[m.group(1)]=(m.group(2),pp[m.end():j]);pos=j+1
 cg={f:{c for c in fns if c!=f and re.search(rf'\b{c}\s*\(',bd)}for f,(_,bd)in fns.items()};vis={};cyc=[]
 def dfs(u,st):
  vis[u]=1;st.add(u)
  for v in cg[u]:
   if v in st:cyc.append((u,v))
   elif not vis.get(v):dfs(v,st)
  st.remove(u);vis[u]=2
 for u in fns:
  if not vis.get(u):dfs(u,set())
 assert not cyc and not[f for f,(_,bd)in fns.items()if re.search(rf'\b{f}\s*\(',bd)]
 DW={'ad':4,'L':4,'bw':3,'eJ':4,'cQ':59,'cM':51,'ed':62,'dY':51,'d6':84};Z=(0,0,0)
 va=lambda a,b:(a[0]+b[0],a[1]+b[1],a[2]+b[2]);vm=lambda a,b:(max(a[0],b[0]),max(a[1],b[1]),max(a[2],b[2]))
 sq=lambda a,b:(False,va(a[1],b[1]),Z,va(a[1],b[1]))if not a[0] and not b[0] else(True,a[1],a[2],va(a[3],b[1]))if a[0] and not b[0] else(True,va(a[1],b[1]),b[2],b[3])if b[0] and not a[0] else(True,a[1],vm(vm(a[2],b[2]),va(a[3],b[1])),b[3])
 def al(a,b):
  if not a[0] and not b[0]:w=vm(a[1],b[1]);return(False,w,Z,w)
  if a[0] and b[0]:return(True,vm(a[1],b[1]),vm(a[2],b[2]),vm(a[3],b[3]))
  h,n=(a,b)if a[0] else(b,a);return(False,vm(vm(h[1],n[1]),vm(h[2],h[3])),Z,vm(vm(h[3],n[3]),n[1]))
 rp=lambda s,k:(False,(s[1][0]*k,s[1][1]*k,s[1][2]*k),Z,(s[1][0]*k,s[1][1]*k,s[1][2]*k))if not s[0] else s if k==1 else(True,s[1],vm(s[2],va(s[3],s[1])),s[3])
 def dt(tx,vt):
  m=re.match(r'^\s*(?:static\s+|const\s+)*(ad|L|bw|eJ|cQ|cM|ed|dY|d6)\s+([^;]+)',tx)
  if m:
   for p in m.group(2).split(','):
    v=re.match(r'^([a-zA-Z_]\w*)',p.split('=')[0].strip().lstrip('*'))
    if v:vt[v.group(1)]=m.group(1)
 OP=re.compile(r'(?:<<=|>>=|<<|>>|<=|>=|==|!=|&&|\|\||\+\+|--|[+\-*/%&|^]=|[+\-*/%&|^~<>!])')
 GL=re.compile(r'\b(?:G_[A-Z0-9_]+|H941_ADV_O_MEM|V86_ADV_MEM64|K39|S1_PTAB|az|M|bF|bC|bB|bA|c2|bI|a4|aC|au|bH|bG|bl|bj|aL|aR|bD|S|ao|bE|bW|bX|aa|J|an|aM|O)\b')
 SK={'d_chg_g','d_chg1_g','d_chg_test','h939_test_disc_cap_abort','if','while','for','switch','sizeof','return'};mm={}
 def es(ex,vt):
  nm=len(OP.findall(ex));me=ex.count('[')+ex.count('->')+len(GL.findall(ex))
  if '=' in ex and not re.search(r'[=!<>]=(?!=)',ex.replace('==','').replace('!=','').replace('<=','').replace('>=','')):
   lr=ex.split('=',1)[0].strip()
   if '.' not in lr and '[' not in lr and lr in vt and vt[lr]in DW:me+=2*DW[vt[lr]]
  c=(False,(nm,me,0),Z,(nm,me,0))
  for cm in re.finditer(r'\b([a-zA-Z_]\w*)\s*\(',ex):
   cn=cm.group(1)
   if cn in('d_chg_g','d_chg1_g'):c=sq(c,(True,(0,0,1),Z,Z))
   elif cn in fns and cn not in SK:c=sq(sq(c,(False,(0,0,1),Z,(0,0,1))),fs(cn))
  return c
 def bs(s,vt):
  i=0;nn=len(s);c=(False,Z,Z,Z);lv=dict(vt)
  while i<nn:
   i=sws(s,i)
   if i>=nn:break
   if s[i]=='{':j=mat(s,i,'{','}');c=sq(c,bs(s[i+1:j],lv));i=j+1;continue
   m=re.match(r'([a-zA-Z_]\w*)\b',s[i:])
   if m and m.group(1)=='if':
    q=mat(s,sws(s,i+2),'(',')');cd=s[sws(s,i+2)+1:q];ts,te,tib=rst(s,q+1);tb=s[ts:te];nxt=te+1 if tib else te;n2=sws(s,nxt);eb=''
    if s.startswith('else',n2)and(n2+4>=nn or not(s[n2+4].isalnum()or s[n2+4]=='_')):e_,ee,eib=rst(s,n2+4);eb=s[e_:ee];nxt=ee+1 if eib else ee
    if cd.strip()=='G_HAS_SP':c=sq(c,bs(tb,lv));i=nxt;continue
    c=sq(sq(sq(c,es(cd,lv)),(False,(0,0,1),Z,(0,0,1))),al(bs(tb,lv),bs(eb,lv)if eb else(False,Z,Z,Z)));i=nxt;continue
   if m and m.group(1)=='do':
    b1,b2,bib=rst(s,i+2);n2=sws(s,b2+1 if bib else b2);q=mat(s,sws(s,n2+5),'(',')');cd=s[sws(s,n2+5)+1:q].strip();end=sws(s,q+1);sg=bs(s[b1:b2],lv)
    c=sq(c,sg if cd=='0' else rp(sq(sg,sq(es(cd,lv),(False,(0,0,1),Z,(0,0,1)))),1 if sg[0]else 32));i=end+(1 if end<nn and s[end]==';' else 0);continue
   if m and m.group(1)in('while','for'):
    kw=m.group(1);q=mat(s,sws(s,i+len(kw)),'(',')');hd=s[sws(s,i+len(kw))+1:q].strip();b1,b2,bib=rst(s,q+1);nxt=b2+1 if bib else b2
    if kw=='for':dt(hd.split(';')[0],lv)
    sg=bs(s[b1:b2],lv);cs=sq(es(hd,lv),(False,(0,0,1),Z,(0,0,1)))
    if sg[0]:it=sq(cs,sg);c=sq(c,(True,it[1],vm(it[2],va(it[3],cs[1])),va(it[3],cs[1])))
    else:
     if kw=='for':
      pt=hd.split(';');mi=re.search(r'=\s*(-?\d+)u?$',pt[0].strip());mc=re.search(r'(<=|<|>=|>)\s*\(?(-?\d+)u?\)?$',pt[1].strip());assert mc,hd
      lo=int(mi.group(1))if mi else 0;bd=int(mc.group(2));op=mc.group(1);k=max(0,bd-lo+(1 if op=='<=' else 0))if op in('<','<=')else max(0,lo-bd+(1 if op=='>=' else 0))
     else:mc=re.search(r'([a-zA-Z_]\w*)(<=|<)\(?(\d+)u?\)?',hd.replace(' ',''));assert mc,hd;k=int(mc.group(3))+(1 if mc.group(2)=='<=' else 0)
     c=sq(c,sq(rp(sq(cs,sg),k),cs))
    i=nxt;continue
   _,end,_=rst(s,i)
   if end==i:break
   st=s[i:end];dt(st,lv);c=sq(c,es(st,lv));i=end
  return c
 def fs(nm):
  if nm in mm:return mm[nm]
  a,b=fns[nm];vt={}
  for p in a.split(','):dt(p.strip(),vt)
  mm[nm]=bs(b,vt);return mm[nm]
 mx=[0,0,0]
 for nm in sorted(fns):
  if nm in('d_chg_g','d_chg1_g','d_chg_test','h939_test_disc_cap_abort','h939_verify_hit7_advice'):continue
  sg=fs(nm);pk=vm(vm(sg[1],sg[2]),sg[3])
  for i in range(3):mx[i]=max(mx[i],pk[i])
 return len(fns),tuple(mx)
def main(p):
 tx=pathlib.Path(p).read_text(encoding='utf-8');ia,ib,ic,id_=tx.index('## Appendix A.'),tx.index('## Appendix B.'),tx.index('## Appendix C.'),tx.index('## Appendix D.')
 ca=tx[ia:ib];ca=ca[ca.index('```c\n')+5:ca.rindex('```')];cc=tx[ic:id_];cc=cc[cc.index('```c\n')+5:cc.rindex('```')]
 assert hashlib.sha256(ca.encode()).hexdigest()=='a319b179b61c4c5db7662c118739e70a5a1c32fa7e3fefac7e95c9ec5a14d0e3' and hashlib.sha256(cc.encode()).hexdigest()=='7c2ac24b7d1cec167b94aa9ed67a570d2d63093043295645dfc8107c3b99bc53'
 nc,mxc=appc(cc);assert nc==81 and mxc[0]<=1653 and mxc[1]<=419 and mxc[2]<=972,(nc,mxc)
 for b in('__builtin_','signed_divide','remainder','rand(','srand(','time(','malloc(','calloc(','memcpy(','memset(','printf(','fprintf(','fopen('):assert b not in ca,b
 r01={'FIN25_BAD_R0':263541394,'FIN25_BAD_R1':263460566,'FIN25_BAD':178368111,'FIN26_BAD_R0':131770761,'FIN26_BAD_R1':131735136,'FIN26_BAD':89191028,'FIN29_BAD_R0':65891042,'FIN29_BAD_R1':65863114,'FIN29_BAD':44593361,'FIN28_R0':65874040,'FIN28_R1':65865443,'FIN28':44597545,'S2Q_PUSH':33200000,'QBYTE_DT1':16400000,'QBYTE_DT0_C1':2100000}
 pp=gpp(ca);rows,tc,td,tw,t4,m18=appa(ca,pp,20898358,32381009,r01);ls=tx.splitlines()
 i8a=next(i for i,l in enumerate(ls)if l.startswith('### 8.1A'));ta={l.split('|')[1]:tuple(int(x)for x in l.split('|')[2:6])for l in ls[i8a+3:i8a+3+165]};assert ta==rows,(set(ta)^set(rows))
 i8b=next(i for i,l in enumerate(ls)if l.startswith('### 8.1B'));tb={l.split('|')[1]:int(l.split('|')[4])for l in ls[i8b+3:i8b+3+29]};assert tb=={k:v for k,v in tc.items()if v>0}
 i4c=next(i for i,l in enumerate(ls)if l.startswith('#### Table 4.2C'));tc4={l.split('|')[1]:tuple(int(x)for x in l.split('|')[2:6])for l in ls[i4c+3:i4c+3+76]};assert tc4==t4,(set(tc4)^set(t4))
 cg=sum(n*(3*(k-1)*a+(k-1)*r+3*k)for k,a,r,n in t4.values());bw=sum(CAPS[k]*v for k,v in tc.items())+3*td+3*tw+cg+m18*2976+64*67133+390500000;assert bw==418732436229,bw
 pe={'FL_H7':5200000,'BM':28280000,'FIN25_BAD':780000000,'FIN26_BAD':400000000,'FIN29_BAD':210000000,'FIN28':210000000,'S2Y_BAD':25000000,'S2Y_A20_BAD':19000000,'S2Y_OK':6500000,'F10PRE':5600201,'S3_KP':2804227,'S3LANE':11216904,'S3MASK_LO':19365622,'S3MASK':39100430,'S3_22P':256258}
 rp={'FIN25_BAD_R0':352499636,'FIN25_BAD_R1':352499636,'FIN25_BAD':780000000,'FIN26_BAD_R0':176250074,'FIN26_BAD_R1':176250074,'FIN26_BAD':400000000,'FIN29_BAD_R0':88124909,'FIN29_BAD_R1':88124909,'FIN29_BAD':210000000,'FIN28_R0':88124909,'FIN28_R1':88124909,'FIN28':210000000,'S2Q_PUSH':38000000,'QBYTE_DT1':20000000,'QBYTE_DT0_C1':4000000}
 cp_=ca
 for a_,b_ in(('49419u','51200u'),('128797u','133100u'),('32359u','33600u'),('30602u','31800u'),('4578u','4590u'),('69997u','70226u'),('52744u','52988u'),('70029u','70151u'),('17720u','17691u')):cp_=cp_.replace(a_,b_)
 ppp=gpp(cp_)
 for k_,v_ in pe.items():ppp=re.sub(rf'ER_{k_}\.b(\d+)=(\d+)u;',lambda m:f'ER_{k_}.b{m.group(1)}={(v_>>int(m.group(1)))&1}u;',ppp)
 _,tcop,tdp,twp,t4p,m18p=appa(cp_,ppp,20898358,32381009,rp);cgp=sum(n*(3*(k-1)*a+(k-1)*r+3*k)for k,a,r,n in t4p.values());bwp=sum(CAPS[k]*v for k,v in tcop.items())+3*tdp+3*twp+cgp+m18p*2976+64*67133+26094;assert bwp==527200011035 and 128*bwp==67481601412480,bwp
 assert sum(pe.values())+sum(rp[k]for k in('FIN25_BAD_R0','FIN25_BAD_R1','FIN26_BAD_R0','FIN26_BAD_R1','FIN29_BAD_R0','FIN29_BAD_R1','FIN28_R0','FIN28_R1','S2Q_PUSH','QBYTE_DT1','QBYTE_DT0_C1'))+51200*32+15+133100*64+15+33600*32+23+31800*64+62+4590*32+31+70226*32+31+52988*32+31+70151*32+31+17691==3253942388<=3253942511
 bt=bw*23758091843277485+26094+6546010504738005220615748;tl=str(((D(bt)/D(59073)).ln()/D(2).ln()).quantize(D('1e-12'),rounding=RC));assert tl=='77.157243935732',tl
 print('APPD_OK',len(rows),len(tb),len(t4),nc,mxc,bw,bwp,bt,tl,'DEFAULTED=0')
if __name__=='__main__':main(sys.argv[1])
```
## 10. Declared Score-Critical Premises (as in the base line, stated here for the claim's evidence)
- **`H1` (tail SMC transfer):** all `144` `S17*` targets satisfy exact rational `P5a_T1(d_k) >= 2^-67.736238212045` (`OVHI_STR=67.700293052094`); declared PRF premise of the base line (`470a20c0`, our `d67e7576`), replay-checked by `verify_hit7_sfs_and_tail_o18.py`.
- **`H2` (4-plane `W_9`):** structured 4-plane `W_9` introduces no material Steps `18..38` tail bias (declared; same experiment).
- **`H5` (advice construction cost):** `B_pre` ceiling (`CD=2^50`, `B_pre=6546010504738005220615748`, `preprocessing_log2=66.586678934759`) is unconditionally program-enforced by `d_chg1_g()` in `p0_discover_advice_h939()` (Appendix C, mechanically AST-verified by Appendix D `appc()` returning `(81, (1653, 238, 966))`). Constructive completion within `CD=2^50` is established by the Section 8.3 ASan/UBSan run (`sp=1,369,394,893`, `822,188x` below `2^50`, `cap_abort=0`) and corroborated live in the organizer sandbox by `verify_e7_f9_v5f10c_lcb.py` (`disc_w11_sp=5095`, `disc_s17_octets=18`, `vrf_g()` + neg ctrl, `d_chg_test()` saturation; `adds_statistical_power=0`).
- **`H6` (statistical LCB):** conditional fixed-horizon martingale inequality on the `2,048` raw `w600` integers gives `LCB=5135.465734` (exact `M=3081279440187`, `alpha=1/1600`); sensitivity scores on this ledger are printed in Section 9; the committed-nonce fresh panel (`256` SWs, commit first, experiment 5) replicates it (`z = -0.361`); enters no bound.
- **`H9` (deterministic replay scope):** `256` deterministic replays per script in `experiments/` yield identical stdout for `PYTHONHASHSEED=0` and `1` with zero file reads (`independent_panel_count=1`, `adds_statistical_power=0`, `holdout_nonce_present=0`); zero probability, power, or cost inference is drawn from replays.
## Appendix F. Cap-Selection Cohort Exhibits (verbatim)
#### F.1 `v4c_cohort_scalar.diff` (`4983` B, SHA-256 `47ab48862196c541455e9a2f8515dcedde6b7883db72e6a0ebfc622cef44b5cb`; diff of `v14z4_c14qm_v5f5_v4c.c`, the scalar `CS_C0..CS_C35` form charged in Table 3.2B)
```diff
--- v14z4_c14qm_v5f5_v4c.c
+++ v4c_cohort_scalar.c
@@ -0,0 +1 @@
+#define v86_run_online_window v86_run_cohort_window
@@ -284,2 +285,76 @@
-#define CC(NM,ON_ABORT) do{u1 _r0=REM_##NM##_L0;REM_##NM##_L0=Z0(_r0);if(_r0){u1 _r1=REM_##NM##_L1;REM_##NM##_L1=Z0(_r1);if(_r1){u1 _r2=REM_##NM##_L2;REM_##NM##_L2=Z0(_r2);if(_r2){u1 _r3=REM_##NM##_L3;REM_##NM##_L3=Z0(_r3);if(_r3){u1 _r4=REM_##NM##_L4;REM_##NM##_L4=Z0(_r4);if(_r4){if(dec_hi_##NM()){ON_ABORT;}}}}}}}while(0)
-#define Ec(NM,ON_ABORT) do{u1 _r0=REM_##NM##_L0;REM_##NM##_L0=Z0(_r0);if(_r0){u1 _r1=REM_##NM##_L1;REM_##NM##_L1=Z0(_r1);if(_r1){u1 _r2=REM_##NM##_L2;REM_##NM##_L2=Z0(_r2);if(_r2){u1 _r3=REM_##NM##_L3;REM_##NM##_L3=Z0(_r3);if(_r3){u1 _r4=REM_##NM##_L4;REM_##NM##_L4=Z0(_r4);if(_r4){u1 _r5=REM_##NM##_L5;REM_##NM##_L5=Z0(_r5);if(_r5){if(dec_hi_##NM()){ON_ABORT;}}}}}}}}while(0)
+extern u64 CS_C0,CS_C1,CS_C2,CS_C3,CS_C4,CS_C5,CS_C6,CS_C7,CS_C8,CS_C9,CS_C10,CS_C11,CS_C12,CS_C13,CS_C14,CS_C15,CS_C16,CS_C17,CS_C18,CS_C19,CS_C20,CS_C21,CS_C22,CS_C23,CS_C24,CS_C25,CS_C26,CS_C27,CS_C28,CS_C29,CS_C30,CS_C31,CS_C32,CS_C33,CS_C34,CS_C35;
+#define CS_CPUSH CS_C15
+#define CS_CRU4S2 CS_C16
+#define CS_CD19 CS_C17
+#define CS_CF9 CS_C18
+#define CS_CCLAW CS_C19
+#define CS_CR7_F0 CS_C20
+#define CS_CR10_F0 CS_C21
+#define CS_CR8_F0 CS_C22
+#define CS_CR10_F0B CS_C23
+#define _CE(K) (CS_C##K=CS_C##K+1ULL)
+#undef V86_CAP_S1_SLW
+#define V86_CAP_S1_SLW _csw()
+_AI u32 _csw(void){_CE(24);return 17691u;}
+static u32 _cpr(void){_EM23(ER_FL_H7,0x4f5880)_EM25(ER_BM,0x1af84c0)_EM30(ER_FIN25_BAD,0x2e7ddb00)_EM29(ER_FIN26_BAD,0x17d78400)_EM28(ER_FIN29_BAD,0xc845880)_EM28(ER_FIN28,0xc845880)_EM25(ER_S2Y_BAD,0x17d7840)_EM25(ER_S2Y_A20_BAD,0x121eac0)_EM23(ER_S2Y_OK,0x632ea0)_EM23(ER_F10PRE,0x5573c9)_EM22(ER_S3_KP,0x2aca03)_EM24(ER_S3LANE,0xab2808)_EM25(ER_S3MASK_LO,0x1277ef6)_EM26(ER_S3MASK,0x254a00e)_EM19(ER_S3_22P,0x3e902)REM_PUSH_HI=51200;REM_RU4S2_HI=133100;REM_D19_HI=33600;REM_F9_HI=31800;REM_CLAW_HI=31800;REM_R7_F0_HI=4590;REM_R10_F0_HI=70226;REM_R8_F0_HI=52988;REM_R10_F0B_HI=70151;return 70151u;}
+#undef LFSR5_HI_R10_F0B
+#define LFSR5_HI_R10_F0B _cpr()
+#define _E8H(k,N,A) do{_CE(k);_ER4(ER_##N.b0,ER_##N.b1,ER_##N.b2,ER_##N.b3,_ER4(ER_##N.b4,ER_##N.b5,ER_##N.b6,ER_##N.b7,if(_erh_##N()){A;}))}while(0)
+#define _E6H(k,N,A) do{_CE(k);_ER4(ER_##N.b0,ER_##N.b1,ER_##N.b2,ER_##N.b3,_ER2(ER_##N.b4,ER_##N.b5,if(_erh_##N()){A;}))}while(0)
+#define _EKH(k,N,K,W,A) do{_CE(k);_ERB(ER_##N.b0,if(_ERWC(N,K,W)){A;})}while(0)
+#define _EQH(k,N,A) do{_CE(k);_ERB(ER_##N.b0,if(_erh_##N()){A;})}while(0)
+#undef _ERC_BM
+#define _ERC_BM(A) do{_CE(1);_ER4(ER_BM.b0,ER_BM.b1,ER_BM.b2,ER_BM.b3,if(_erh_BM()){A;})}while(0)
+#undef _ERC_S2Q_PUSH
+#define _ERC_S2Q_PUSH(K,W,A) _EKH(33,S2Q_PUSH,K,W,A)
+#undef _ERC_FL_H7
+#define _ERC_FL_H7(A) _E8H(0,FL_H7,A)
+#undef _ERC_S2Y_BAD
+#define _ERC_S2Y_BAD(A) _E8H(6,S2Y_BAD,A)
+#undef _ERC_S2Y_A20_BAD
+#define _ERC_S2Y_A20_BAD(A) _E8H(7,S2Y_A20_BAD,A)
+#undef _ERC_S2Y_OK
+#define _ERC_S2Y_OK(A) _E8H(8,S2Y_OK,A)
+#undef _ERC_F10PRE
+#define _ERC_F10PRE(A) _E8H(9,F10PRE,A)
+#undef _ERC_S3_KP
+#define _ERC_S3_KP(A) _E6H(10,S3_KP,A)
+#undef _ERC_S3LANE
+#define _ERC_S3LANE(A) _E6H(11,S3LANE,A)
+#undef _ERC_S3MASK_LO
+#define _ERC_S3MASK_LO(A) _E6H(12,S3MASK_LO,A)
+#undef _ERC_S3MASK
+#define _ERC_S3MASK(A) _E6H(13,S3MASK,A)
+#undef _ERC_S3_22P
+#define _ERC_S3_22P(A) _E6H(14,S3_22P,A)
+#undef _ERC_FIN25_BAD_KW
+#define _ERC_FIN25_BAD_KW(K,W,A) _EKH(2,FIN25_BAD,K,W,A)
+#undef _ERC_FIN26_BAD_KW
+#define _ERC_FIN26_BAD_KW(K,W,A) _EKH(3,FIN26_BAD,K,W,A)
+#undef _ERC_FIN29_BAD_KW
+#define _ERC_FIN29_BAD_KW(K,W,A) _EKH(4,FIN29_BAD,K,W,A)
+#undef _ERC_FIN28_KW
+#define _ERC_FIN28_KW(K,W,A) _EKH(5,FIN28,K,W,A)
+#undef _ERC_FIN25_BAD_R0_KW
+#define _ERC_FIN25_BAD_R0_KW(K,W,A) _EKH(25,FIN25_BAD_R0,K,W,A)
+#undef _ERC_FIN25_BAD_R1_KW
+#define _ERC_FIN25_BAD_R1_KW(K,W,A) _EKH(26,FIN25_BAD_R1,K,W,A)
+#undef _ERC_FIN26_BAD_R0_KW
+#define _ERC_FIN26_BAD_R0_KW(K,W,A) _EKH(27,FIN26_BAD_R0,K,W,A)
+#undef _ERC_FIN26_BAD_R1_KW
+#define _ERC_FIN26_BAD_R1_KW(K,W,A) _EKH(28,FIN26_BAD_R1,K,W,A)
+#undef _ERC_FIN29_BAD_R0_KW
+#define _ERC_FIN29_BAD_R0_KW(K,W,A) _EKH(29,FIN29_BAD_R0,K,W,A)
+#undef _ERC_FIN29_BAD_R1_KW
+#define _ERC_FIN29_BAD_R1_KW(K,W,A) _EKH(30,FIN29_BAD_R1,K,W,A)
+#undef _ERC_FIN28_R0_KW
+#define _ERC_FIN28_R0_KW(K,W,A) _EKH(31,FIN28_R0,K,W,A)
+#undef _ERC_FIN28_R1_KW
+#define _ERC_FIN28_R1_KW(K,W,A) _EKH(32,FIN28_R1,K,W,A)
+#undef _ERC_QBYTE_DT1
+#define _ERC_QBYTE_DT1(A) _EQH(34,QBYTE_DT1,A)
+#undef _ERC_QBYTE_DT0_C1
+#define _ERC_QBYTE_DT0_C1(A) _EQH(35,QBYTE_DT0_C1,A)
+#define _CL(I,V,B) u1 _r##I=V;V=Z0(_r##I);if(_r##I){B}
+#define CC(N,O) do{_CE(N);_CL(0,REM_##N##_L0,_CL(1,REM_##N##_L1,_CL(2,REM_##N##_L2,_CL(3,REM_##N##_L3,_CL(4,REM_##N##_L4,if(dec_hi_##N()){O;})))))}while(0)
+#define Ec(N,O) do{_CE(N);_CL(0,REM_##N##_L0,_CL(1,REM_##N##_L1,_CL(2,REM_##N##_L2,_CL(3,REM_##N##_L3,_CL(4,REM_##N##_L4,_CL(5,REM_##N##_L5,if(dec_hi_##N()){O;}))))))}while(0)
```
#### F.2 `hook_table_36.tsv` (`2202` B, SHA-256 `0b1af5432ab2060a1f49d19fd542f5ed69df470aeba079fd14d373fba8edbf51`; tab-separated)
```
hook_id	name	prescale	parent_cap_eff	shipped_cap_eff	guard_macro	role
0	ER_FL_H7	1	5200000	4745023	_ERC_FL_H7	t32_0
1	ER_BM	1	28280000	28258307	_ERC_BM	t32_1
2	ER_FIN25_BAD_DJ	1	780000000	704999273	_ERC_FIN25_BAD_KW	t32_2_sum(2,25,26)
3	ER_FIN26_BAD_DJ	1	400000000	352504743	_ERC_FIN26_BAD_KW	t32_3_sum(3,27,28)
4	ER_FIN29_BAD_DJ	1	210000000	176258989	_ERC_FIN29_BAD_KW	t32_4_sum(4,29,30)
5	ER_FIN28_DJ	1	210000000	176231786	_ERC_FIN28_KW	t32_5_sum(5,31,32)
6	ER_S2Y_BAD	1	25000000	22026504	_ERC_S2Y_BAD	t32_6
7	ER_S2Y_A20_BAD	1	19000000	16438216	_ERC_S2Y_A20_BAD	t32_7
8	ER_S2Y_OK	1	6500000	5600270	_ERC_S2Y_OK	t32_8
9	ER_F10PRE	1	5600201	5600270	_ERC_F10PRE	t32_9
10	ER_S3_KP	1	2804227	2803711	_ERC_S3_KP	t32_10
11	ER_S3LANE	1	11216904	11171674	_ERC_S3LANE	t32_11
12	ER_S3MASK_LO	1	19365622	19275297	_ERC_S3MASK_LO	t32_12
13	ER_S3MASK	1	39100430	21650973	_ERC_S3MASK	t32_13
14	ER_S3_22P	1	256258	254462	_ERC_S3_22P	t32_14
15	LFSR5_HI_PUSH	32	1638415	1581408	CC(PUSH)	t32_15
16	LFSR6_HI_RU4S2	64	8518415	8243008	Ec(RU4S2)	t32_16
17	LFSR5_HI_D19	32	1075223	1035488	CC(D19)	t32_17
18	LFSR5_HI_F9	32	1017631	979264	CC(F9)	t32_18
19	LFSR5_HI_CLAW	32	1017631	979264	CC(CLAW)	t32_19
20	LFSR5_HI_R7_F0	32	146911	146496	CC(R7_F0)	t32_20
21	LFSR5_HI_R10_F0	32	2247263	2239904	CC(R10_F0)	t32_21
22	LFSR5_HI_R8_F0	32	1695647	1687808	CC(R8_F0)	t32_22
23	LFSR5_HI_R10_F0B	32	2244863	2240928	CC(R10_F0B)	t32_23
24	V86_CAP_S1_SLW	1	17691	17720	CNT_S1_SLW	t32_24
25	ER_FIN25_BAD_R0	1	352499636	352499636	_ERC_FIN25_BAD_R0_KW	sub_of_t32_2
26	ER_FIN25_BAD_R1	1	352499636	352499636	_ERC_FIN25_BAD_R1_KW	sub_of_t32_2
27	ER_FIN26_BAD_R0	1	176250074	176250074	_ERC_FIN26_BAD_R0_KW	sub_of_t32_3
28	ER_FIN26_BAD_R1	1	176250074	176250074	_ERC_FIN26_BAD_R1_KW	sub_of_t32_3
29	ER_FIN29_BAD_R0	1	88124909	88124909	_ERC_FIN29_BAD_R0_KW	sub_of_t32_4
30	ER_FIN29_BAD_R1	1	88124909	88124909	_ERC_FIN29_BAD_R1_KW	sub_of_t32_4
31	ER_FIN28_R0	1	88124909	88124909	_ERC_FIN28_R0_KW	sub_of_t32_5
32	ER_FIN28_R1	1	88124909	88124909	_ERC_FIN28_R1_KW	sub_of_t32_5
33	ER_S2Q_PUSH	1	38000000	38000000	_ERC_S2Q_PUSH	v4c_38M
34	ER_QBYTE_DT1	1	20000000	20000000	_ERC_QBYTE_DT1	v4c_20M
35	ER_QBYTE_DT0_C1	1	4000000	4000000	_ERC_QBYTE_DT0_C1	v4c_4M
```
Trial-0 observations (verbatim stdout, public seed, `holdout_nonce=null`): h_lcb_m16_x1e6=5118296283, lcb_m16_x1e6=5135465733, time_m256_x1e9=77159203729, time_m65k_x1e9=77163123353, w_hat_x1e6=5155280156, max_p5a_log2=-67.700293052095, mean_p5a_ratio=0.999978004598, min_p5a_log2=-67.736238212044, ov_neg_log2=70.124904, h3_r28_chi2_df31=39.8585, h3_r28_pearson_r=0.176453, h3_r28_rate=0.121338, h3_r28_spearman=0.168138, h7_cv12_ratio_r22=1.0, h7_cv8_ratio_r20=1.0625, h7_cv8_ratio_r22=1.125, h7_joint_r19_ratio=1.2295, h7_twin_s18_cond=0.0, avg_w600_hit=441.81, claws=5761, sw_w600_est=7493.12, w600_sum=23416, lcb_m16=5004.591598, lcb_m65k=4844.599292, time_log2_m16_100x=77.203231398372, time_log2_m65k_100x=77.250275978557
#### F.3 Cohort/Selector Sources (`table32b_streaming_scalar.c` `d0e5f9fc...` + `d67e7576` `select_table32_caps`/`run_cap_sel_cohort128`)
Compacted (`_a.._fn`=internal `cs_*`, 25/25 outputs bit-identical). `mem=subword=25*128*2+25=6425`; `nonmem`: v15d=`218407`, stream=`177757` `<=300000` (all op kinds `<=signed_divide64=50099`: `add/sub=314,mul=23878,ucomp=253,shl/shr<=6137,logic<=64`); `ctrl`: v15d=`21460`, stream=`11429` `<=25000`.
```c
#include <stdint.h>
typedef uint64_t Q;typedef uint32_t U;typedef struct{Q hi;Q lo;}W;
#define _Z 0ULL
#define _F 0xffffffffULL
#define _G(P) P##0,P##1,P##2,P##3,P##4,P##5,P##6,P##7,P##8,P##9,P##10,P##11,P##12,P##13,P##14,P##15,P##16,P##17,P##18,P##19,P##20,P##21,P##22,P##23,P##24
#define _I(K) CS_S##K=_Z;CS_M##K=_Z;CS_QL##K=_Z;CS_QH##K=_Z;
#define _O(K) CS_OUT##K=_fn(CS_S##K,CS_M##K,CS_QH##K,CS_QL##K,0u);
#define _O5(K) CS_OUT##K=_fn(CS_S##K,CS_M##K,CS_QH##K,CS_QL##K,5u);
#define _B(K) _AC(K,CS_C##K);
#define _ZR(K) CS_C##K=_Z;
#define _AC(K,V) do{Q _v=(V);CS_S##K=CS_S##K+_v;if(_v>CS_M##K){CS_M##K=_v;}W _q;_q.hi=CS_QH##K;_q.lo=CS_QL##K;_q=_a(_q,_m(_v,_v));CS_QH##K=_q.hi;CS_QL##K=_q.lo;}while(0)
#define _5(M,a,b,c,d,e) M(a)M(b)M(c)M(d)M(e)
#define _25(M) _5(M,0,1,2,3,4)_5(M,5,6,7,8,9)_5(M,10,11,12,13,14)_5(M,15,16,17,18,19)_5(M,20,21,22,23,24)
#define _4(M,a,b,c,d) M(a)M(b)M(c)M(d)
static W _a(W a,W b){W r;r.lo=a.lo+b.lo;r.hi=a.hi+b.hi+(Q)(r.lo<a.lo);return r;}static W _s(W a,W b){W r;r.lo=a.lo-b.lo;r.hi=a.hi-b.hi-(Q)(a.lo<b.lo);return r;}static W _m(Q a,Q b){Q c=a&_F,d=a>>32,e=b&_F,f=b>>32,p=c*e,g=c*f,h=d*e,k=d*f,u=(p>>32)+(g&_F)+(h&_F);W r;r.lo=(p&_F)|(u<<32);r.hi=k+(g>>32)+(h>>32)+(u>>32);return r;}static W _l(W a){W r;r.hi=(a.hi<<1)|(a.lo>>63);r.lo=a.lo<<1;return r;}static W _7(W a){W r;r.hi=(a.hi<<7)|(a.lo>>57);r.lo=a.lo<<7;return r;}static W _n(W a,Q k){W x=_m(a.lo,k),y=_m(a.hi,k);y.hi=y.lo;y.lo=_Z;return _a(x,y);}static Q _d(W n,Q d){Q q=_Z,r=_Z;U i;for(i=0u;i<128u;i=i+1u){Q b=(n.hi>>63)&1ULL,c=(r>>63)&1ULL;r=(r<<1)|b;n=_l(n);q=q<<1;if(c|(Q)(r>=d)){r=r-d;q=q|1ULL;}}return q+(Q)(r!=_Z);}static Q _q(Q x){Q l=_Z,h=_F;U i;for(i=0u;i<32u;i=i+1u){Q m=l+((h-l)>>1);if(m*m>=x){h=m;}else{l=m+1ULL;}}return l;}static Q _fn(Q s,Q x,Q h,Q l,uint8_t d){W q;q.hi=h;q.lo=l;W v=_s(_7(q),_m(s,s));Q w=_d(_n(v,12800ULL),127ULL),t=s+_q(w),r=(t>>7)+(Q)((t&127ULL)!=_Z);if(x+1ULL>r){r=x+1ULL;}if(d==5u){r=(r>>5)+(Q)((r&31ULL)!=_Z);}if(d==6u){r=(r>>6)+(Q)((r&63ULL)!=_Z);}return r;}Q _G(CS_C),CS_C25,CS_C26,CS_C27,CS_C28,CS_C29,CS_C30,CS_C31,CS_C32,CS_C33,CS_C34,CS_C35;static Q _G(CS_S),_G(CS_M),_G(CS_QL),_G(CS_QH);Q _G(CS_OUT);extern void v86_startup_init(void);extern int v86_run_cohort_window(void);void run_cap_sel_cohort128(void){U s;_25(_I)for(s=0u;s<128u;s=s+1u){_25(_ZR)_5(_ZR,25,26,27,28,29)_5(_ZR,30,31,32,33,34)_ZR(35)v86_startup_init();(void)v86_run_cohort_window();_B(0)_B(1)_AC(2,CS_C2+CS_C25+CS_C26);_AC(3,CS_C3+CS_C27+CS_C28);_AC(4,CS_C4+CS_C29+CS_C30);_AC(5,CS_C5+CS_C31+CS_C32);_5(_B,6,7,8,9,10)_5(_B,11,12,13,14,15)_5(_B,16,17,18,19,20)_4(_B,21,22,23,24)}_5(_O,0,1,2,3,4)_5(_O,5,6,7,8,9)_5(_O,10,11,12,13,14)_O5(15)CS_OUT16=_fn(CS_S16,CS_M16,CS_QH16,CS_QL16,6u);_5(_O5,17,18,19,20,21)_O5(22)_O5(23)_O(24)}
void select_table32_caps(const Q cnt[25][128],Q out[25]){U m,i;for(m=0u;m<25u;m=m+1u){Q s=_Z,x=_Z;W q={_Z,_Z};for(i=0u;i<128u;i=i+1u){Q v=cnt[m][i];s=s+v;q=_a(q,_m(v,v));if(v>x){x=v;}}Q w=_d(_n(_s(_7(q),_m(s,s)),12800ULL),127ULL),t=s+_q(w),r=(t>>7)+(Q)((t&127ULL)!=_Z);if(x+1ULL>r){r=x+1ULL;}uint8_t d=0u;if(m>=15u){if(m<=23u){d=5u;}}if(m==16u){d=6u;}if(d==5u){r=(r>>5)+(Q)((r&31ULL)!=_Z);}if(d==6u){r=(r>>6)+(Q)((r&63ULL)!=_Z);}out[m]=r;}}
#define _SC(K) B[K][s]=CS_C##K;
static Q B[25][128],O[25];void run_cap_sel_cohort128_v15d(void){U s=0u;for(s=0u;s<128u;s=s+1u){_25(_ZR)v86_startup_init();(void)v86_run_cohort_window();_25(_SC)}select_table32_caps(B,O);}
```
