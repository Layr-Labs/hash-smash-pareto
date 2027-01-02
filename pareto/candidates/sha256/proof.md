# Double-Claw R39 E7_H941 v14z4_v5f16_demote_taumean (`v14z4_lazy_s2_v5f15.c`, file SHA-256 `94372ac902aeded88f50d8b00e07a3d8db4da624840444decfebe1e200fbfe44`, Non-`tm` Lazy Demotion + `K11X` Elim + Carry-XOR + `TAU_mean144`, `mem=20`)
## 1. Executive Summary
- **Target:** `sha256-r39-prefix-v1` (`ordinary-collision`, `collision-gates-v3`, `--addressed-memory`, `success_probability=0.39`).
- **Derivative (`O=18,P=72,K_17=144`):** C99 derivative of our scored `07e49af9-4862-4fe6-bec6-1d1cc5049578` (`76.325610887044`, `review`, `plausible_not_refuted`), `7ea7d2d5-a93d-4749-a16d-49852a0bc09c`, `367f2497-81e4-4adf-9bed-5b7212f2aeaf`, `d8a38627`, `d67e7576`, `0xplemonade` `470a20c0-1db8-40fe-b204-7ccd6e54176a`, and clean-room design credit to `odinfree` `d372aa2c-4f36-41f9-8eb9-fa48071357a7`, `653afbd0-89e8-4f23-9b92-bb909e6d1537`, `2dbb7ad5-bd20-4a59-bed1-28c414e0906c`, & `026c2d24-6e35-4d52-b022-b0263f50c11e` (Mechanism #1 2-tier lazy Stage-2 prefilter-to-scalar architecture, Mechanism #3 14-bit `_erh_*` start, and 144-target mean `P5a_T1` precedent `67.714977568816`; zero code, panel, or claimed score imported from `odinfree`).
- **`time_log2`:** **`76.149673681457`** (`B_win=211355016589` = `209330749248` raw 8.1A + `1993418957` Table 4.2C + `26551872` advice read + `4296512` target comp; `0` `if/else` subtraction; `0` runtime variable shifts; `G_WIN=23311431615770728`, `EXIT_G=26094`, `D_39=59073`, `N_39=67133`, `B_pre=24377242068799717778854704`, `B_total=4951365257933361008239487590`).
- **`memory_log2_bytes`:** **`20`** (`gcc-15 -Oz -fno-jump-tables` single-flag canonical: online `655,665 B` [`+308,537 B` spare vs `964,202 B`]; all `5/5` compilers `gcc-13/15 -Os/-O2/-Oz` in `655,665..716,297 B`, `max_chain <= 4,240 B`, `VARSHIFT=0`; incl. `AppB+AppC+t32_29` strictly `<=1,048,576 B`).
- **`preprocessing_log2`:** `68.483526027273` = `ceil12 log2(B_pre/D_39)`, `B_pre=24377242068799717778854704` = `preproc_base 23923304590495491476129697 + cap_sel_total 138381645831055` (`B_pre_only 23923304590633873121960752`) `+ FOUND_OUT_G 453937478165844656893952`.
- **`nonuniform_advice_log2_bytes`:** `9` (`248 B` nz / `264 B` alloc `<=512 B`).
## 2. Target, Probability Space & RNG Billing
Standard-IV 2-block ordinary collision (`sha256-r39-prefix-v1`, same 3rd padding block); `2 x independent_uniform_random256`/SW (`0 g`). `target_compressions`: `64 x 23311431615770728` (`4296512` g/SW).
## 3. Architecture, Disjointness & Cohort Provenance
- **AppA (`v14z4_lazy_s2_v5f15.c`, verbatim uncompacted `205221` B/`1195` L, file SHA-256 `94372ac902aeded88f50d8b00e07a3d8db4da624840444decfebe1e200fbfe44`, fence-body SHA-256 `94372ac902aeded88f50d8b00e07a3d8db4da624840444decfebe1e200fbfe44`):** Exhibited verbatim in Appendix A byte-identical to root `v14z4_lazy_s2_v5f15.c`; freestanding C99 (`nm -u`: `independent_uniform_random256` only). Stacks three clean-room Stage-2 algebraic reductions directly atop `07e49af9` (`v5f14_try4`, `235,357,107,749` g/SW -> `211,355,016,589` g/SW, **`-24,002,091,160` g/SW = `-0.154469 b`**; vs `v5f12f` **`-111,630,254,311` g/SW**; vs `7ea7d2d5` **`-0.681557 b`**; vs `026c2d24` **`-0.339228 b`**; `AS_GBL=0`, `VARSHIFT=0` `6376/6376` literal shifts): (1) lazy scalar demotion of non-`_tm` Tier-1 vectors (`_z10_0`, `_c11_0/1`, `_c14_E0`, `c10z_0`, `p20_0`, `P210_0`, `cy21_0`, `oi_u17bx_b0/b1`, `_u17_00/_u17_0_E/_u17_0_O`, `_is_E/_is_O0/_is_O1`) from `R1`/`J1` into `O24_post`/`FIN_post`/`A28_post` (`65,536/65,536` verified, cuts `FN_s2_pass_r1_body` `55.94B -> 40.94B` and `FN_s2_pass_j1_body` `19.80B -> 15.75B`); (2) `v11=u11^cw11` & `w12=u12^(mok12_1^cw11)` elimination of `K11X_0` (`256/256` verified); (3) `oi`-hoisted carry-XOR chain `c_kx=c_k^cw_k` (`49,152/49,152` verified, cuts `DOKL_post` `31->25 g/call` and `O19_post` `46->40 g/call`). Exact rational 144-target mean `TAU_mean144=67.714665603116` (`mean_p5a_ratio>=0.999978004597`, worst `67.736238212045`, best `67.700293052095`, matching `odinfree 026c2d24` `review` precedent `67.714977568816`) sets `G_WIN=23311431615770728` (`0x0052d19fa0a9f068ULL`). Verified `0`-diff byte-exact across all `10/10` seeds (`983,040` CVs, incl. Seed 8) and all `21/21` `AUD_*` counters (`parity_v5f15_10seed_full.txt`); all `128/128` cohort seeds (`cohort_1_128_v5f15.csv`, SHA-256 `8ed19018c409be1b7fd71bd202479742e91eecd1b1ffad423777a9c5bed7fab7`) finish `RC=0`, `0` aborts, `+10.00 sd` margin.
- **Pure Gross AST (Zero `if/else` Subtraction & Zero Variable Shifts):** Every `if/else` branch across Appendix A is summed conservatively (`max(tb, eb)` on local `if/else`, gross sum on cap-headed branches; `0` false-branch subtraction), and every `<<` / `>>` in preprocessed Appendix A has an integer-literal shift count (free fixed wire routing).
- **Table 3.1 (Advice & Constants):** FIPS IV/`K[0..38]` (`0 B`), `ER_*`/`LFSR*` caps (`0 B`), AppC shape constants (`0 B` extra advice; all search billed in `CD=2^50`). `h941_da_o_at(DD)` online reads only from `step18_ok` (`<=8922`/SW); startup reads in `preproc_startup_nonmem` (`read(5,32)=2976*8922=26551872` g/SW).
#### Table 3.2 -- Changed-Cap Selection (`27` active caps: `21` native `v5f15` `ER_*` + `5` inherited `LFSR*` + `V86_CAP_S1_SLW`; frozen seeds `1..128`, `cohort_1_128_v5f15.csv` SHA-256 `8ed19018c409be1b7fd71bd202479742e91eecd1b1ffad423777a9c5bed7fab7`, disjoint from `P0_v6p0w1` `0..2047`, non-holdout; `F1=max(ceil(mu+10*sd),max+1)`; charged in Table 3.2B `[LEDGER-CITE:cap_sel_cohort_exec,cap_sel_cohort_mem,cap_sel_stats_nonmem,cap_sel_stats_ctrl,cap_sel_cohort_subword,cap_sel_cohort_ctr_inc]`)
|Macro/Counter|Parent Cap|Formula & Frozen Cohort Stat|New Cap|Source Guard|Ledger Row|
|---|---:|---|---:|---|---|
|`ER_S2_DTC_R1`|2,500,000|`F1`(2175814.1, sd=6407.0, max=2190806)|`2239885`|`_ERC_DTC_R1`|`CAP_DTC_R1_att`|
|`ER_S2_DTC_J1`|2,500,000|`F1`(2175521.2, sd=6537.3, max=2193183)|`2240894`|`_ERC_DTC_J1`|`CAP_DTC_J1_att`|
|`ER_S2_DOKL_R1`|650,000,000|`F1`(591812166.7, sd=752115.5, max=593525749)|`599333324`|`_ERC_DOKL_R1`|`CAP_DOKL_R1_att`|
|`ER_S2_DOKL_J1`|170,000,000|`F1`(147952675.2, sd=188017.3, max=148410146)|`149832849`|`_ERC_DOKL_J1`|`CAP_DOKL_J1_att`|
|`ER_S2_O19`|445,000,000|`F1`(399660334.4, sd=520345.9, max=400828206)|`404863795`|`_ERC_O19`|`CAP_O19_att`|
|`ER_S2_O24`|100,000,000|`F1`(87425779.5, sd=114818.7, max=87681818)|`88573967`|`_ERC_O24`|`CAP_O24_att`|
|`ER_S2_FIN`|98,000,000|`F1`(82283943.0, sd=107022.5, max=82519209)|`83354169`|`_ERC_FIN`|`CAP_FIN_att`|
|`ER_S2_A28_R0`|23,000,000|`F1`(17485394.5, sd=23065.7, max=17537137)|`17716053`|`_ERC_A28_R0`|`CAP_A28_R0_att`|
|`ER_S2_A28_R1`|22,000,000|`F1`(15428782.8, sd=20463.9, max=15473082)|`15633422`|`_ERC_A28_R1`|`CAP_A28_R1_att`|
|`ER_S2_A28_J0`|6,500,000|`F1`(4371143.0, sd=6076.3, max=4386660)|`4431907`|`_ERC_A28_J0`|`CAP_A28_J0_att`|
|`ER_S2_A28_J1`|6,200,000|`F1`(3857229.7, sd=5321.2, max=3870664)|`3910442`|`_ERC_A28_J1`|`CAP_A28_J1_att`|
|`ER_F10_R0`|2,600,000|`F1`(2202943.0, sd=3268.3, max=2210563)|`2235626`|`_ERC_F10_R0`|`CAP_F10_R0_att`|
|`ER_F10_R1`|2,400,000|`F1`(1943877.2, sd=2845.7, max=1950478)|`1972334`|`_ERC_F10_R1`|`CAP_F10_R1_att`|
|`ER_F10_J0`|700,000|`F1`(550703.8, sd=959.8, max=552554)|`560303`|`_ERC_F10_J0`|`CAP_F10_J0_att`|
|`ER_F10_J1`|650,000|`F1`(485900.4, sd=987.7, max=488296)|`495778`|`_ERC_F10_J1`|`CAP_F10_J1_att`|
|`ER_S2_KPR`|3,100,000|`F1`(2594114.7, sd=3781.5, max=2602662)|`2631930`|`_ERC_KPR`|`CAP_KPR_att`|
|`ER_S3_KP`|100,000|`F1`(40347.7, sd=187.1, max=40693)|`42219`|`_ERC_S3KP`|`CAP_S3KP_att`|
|`ER_S3LANE`|11,250,000|`F1`(161389.5, sd=748.2, max=162772)|`168872`|`_ERC_S3LN`|`CAP_S3LN_att`|
|`ER_S3MASK_LO`|19,450,000|`F1`(532611.4, sd=2498.9, max=537242)|`557601`|`_ERC_S3ML`|`CAP_S3ML_att`|
|`ER_S3MASK`|39,200,000|`F1`(1938632.8, sd=11300.8, max=1964328)|`2051641`|`_ERC_S3M`|`CAP_S3M_att`|
|`ER_S3_22P`|260,000|`F1`(231020.8, sd=2344.0, max=236861)|`254462`|`_ERC_S322`|`CAP_S322_att`|
|`LFSR5_HI_PUSH`(`* 32`)|51,200 (`1,638,415`)|inherited `v5f12f` (unchanged)|`49419` (`1581408`)|`LFSR5_HI_PUSH`|`CAP_PUSH_att`|
|`LFSR6_HI_RU4S2`(`* 64`)|133,100 (`8,518,415`)|inherited `v5f12f` (unchanged)|`128797` (`8243008`)|`LFSR6_HI_RU4S2`|`CAP_RU4S2_att`|
|`LFSR5_HI_D19`(`* 32`)|33,600 (`1,075,223`)|inherited `v5f12f` (unchanged)|`32359` (`1035488`)|`LFSR5_HI_D19`|`CAP_D19_att`|
|`LFSR5_HI_F9`(`* 32`)|31,800 (`1,017,631`)|inherited `v5f12f` (unchanged)|`30602` (`979264`)|`LFSR5_HI_F9`|`CAP_F9_att`|
|`LFSR5_HI_CLAW`(`* 32`)|31,800 (`1,017,631`)|inherited `v5f12f` (unchanged)|`30602` (`979264`)|`LFSR5_HI_CLAW`|`CAP_CLAW_att`|
|`V86_CAP_S1_SLW`|17,691|`F1`(16533.0, sd=118.7, max=16848)|`17720`|`V86_CAP_S1_SLW`|`CAP_S1_SLW_att`|
#### Table 3.2B -- Charged 128-Seed Cap Selection (`cap_sel_total=138381645831055`)
|Entry|Count|Cap|Gates|
|---|---:|---:|---:|
|cap_sel_cohort_exec|128|239114317973|30606632700544|
|cap_sel_cohort_mem (`ab=15`, `2^15`=`32768` u64 words, in-range index `0..3935<32768`, F.3)|7453|100821131|751419889343|
|cap_sel_cohort_ctr_inc|211478404480 (`128*1652175035`)|314|66404219006720|
|cap_sel_cohort_ctr_wemux|211478404480|192|40603853660160|
|cap_sel_stats_nonmem|300000|50099|15029700000|
|cap_sel_stats_ctrl|30000|1532|45960000|
|cap_sel_cohort_subword|7453|59696|444914288|
|independent_uniform_random256|256|0|0|

**Cap-selection cohort (exact exhibited `v5f15` parent-cap AST bound via Appendix D `pe_ovr`: `bwp=239,114,317,973`, `ctr_inc=1,652,175,035`, `128*bwp=30,606,632,700,544`).** 128-seed cohort runs AppA `ca` (`94372ac902aeded88f50d8b00e07a3d8db4da624840444decfebe1e200fbfe44`) w/ 29 parent caps restored (`historical AppF.1 pattern` `v5f11_cohort_scalar.diff`, `33e311e169c335cb...`, hooks AppF.2).
Seeds `1..128` (`cohort_1_128_v5f15.csv`, SHA-256 `8ed19018c409be1b7fd71bd202479742e91eecd1b1ffad423777a9c5bed7fab7`): `128/128` rc=0, `0` aborts; all 24 `ER_*`+`V86_CAP_S1_SLW` caps match `select_table32_caps` bit-exact (`10.00` sd) and all 29 hooked guards satisfy shipped caps with min margin `9.95` sd (5 inherited `d67e7576`/`367f2497` `LFSR*` caps unchanged at `9.95..10.07` sd; internal `CNT_S1_SLW<=17,691`, `0` aborts).
**Charge (basis `gross+parent_capbound`).** `cap_sel_cohort_exec = 128 x 239,114,317,973` (AppD-derived exhibited AppA `v5f15` gross `B_win` at the Table 3.2 parent caps `239,114,291,879` `+ EXIT_G 26,094` = `30606632700544`); `cap_sel_cohort_ctr_inc = 128 x 1,652,175,035 = 211,478,404,480` increments at `314` g; `wemux` same count at `192` g; `cap_sel_total = 138,381,645,831,055`.
**Effect.** `B_pre = 24377242068799717778854704`, `preprocessing_log2 = 68.483526027273`, `B_total = 4951365257933361008239487590`, `time_log2 = 76.149673681457`.
**Memory (`<=2^20` inclusive of preprocessing).** Under `gcc-15 -Oz -fno-asynchronous-unwind-tables` (`Sec 8.4`), both online (`732973 B`, `+315603 B` spare) and hooked `v5f15` cohort w/`t32_29+AppB+AppC` (`778220 B`, `+270356 B` spare) stay strictly `<=1048576 B` (`mem=20`).
## 4. Control Circuits (`Table 4.2A/B/C`)
#### Table 4.2A -- Online 1-Hot CFG (`cfg_1hot_online`, `3 g/dec`)
`all_sites` (`v14z4_lazy_s2_v5f15.c`, pure gross AST): `8513293506` dec/SW = `25539880518` g/SW.
#### Table 4.2B -- Write-Enable Mux (`cfg_scalar_wemux_online`, `3 g/bit`)
`all_sites`: `5342395998` bits/SW = `16027187994` g/SW.
#### Table 4.2C -- Call-Frame Mux (`call_frame_mux_online`, `3*(Kf-1)*wa+(Kf-1)*wr+3*Kf`)
|Callee|Kf|wa|wr|Calls|gc|G|
|---|---:|---:|---:|---:|---:|---:|
|_erh_BM|4|0|1|1728|15|25920|
|_erh_F10_J0|4|0|1|38|15|570|
|_erh_F10_J1|4|0|1|34|15|510|
|_erh_F10_R0|8|0|1|144|31|4464|
|_erh_F10_R1|8|0|1|128|31|3968|
|_erh_FL_H7|1|0|1|18536|3|55608|
|_erh_S2_A28_J0|16|0|1|286|63|18018|
|_erh_S2_A28_J1|16|0|1|254|63|16002|
|_erh_S2_A28_R0|64|0|1|1145|255|291975|
|_erh_S2_A28_R1|64|0|1|1018|255|259590|
|_erh_S2_DOKL_J1|16|0|1|9161|63|577143|
|_erh_S2_DOKL_R1|64|0|1|36644|255|9344220|
|_erh_S2_DTC_J1|1|0|1|137|3|411|
|_erh_S2_DTC_R1|1|0|1|137|3|411|
|_erh_S2_FIN|80|0|1|5167|319|1648273|
|_erh_S2_KPR|24|0|1|184|95|17480|
|_erh_S2_O19|80|0|1|24790|319|7908010|
|_erh_S2_O24|80|0|1|5486|319|1750034|
|_erh_S3LANE|1|0|1|165|3|495|
|_erh_S3MASK|7|0|1|132|27|3564|
|_erh_S3MASK_LO|2|0|1|36|7|252|
|_erh_S3_22P|2|0|1|17|7|119|
|_erh_S3_KP|24|0|1|26|95|2470|
|_s1_ce_one|8|0|0|141760|24|3402240|
|_s1f_c_one|8|0|0|786432|24|18874368|
|compress39_reg|2|768|256|64|2566|164224|
|dec_hi_D19|16|0|0|32360|48|1553280|
|dec_hi_RU4S2|8|0|0|128798|24|3091152|
|h930_drain_mask_u1|1|0|0|28470138|3|85410414|
|h930_dtp_u1|2|0|0|9490046|6|56940276|
|h932_s2_grp_f9_0|1|0|1|979264|3|2937792|
|h941_da_o_at|3|8|32|8922|121|1079562|
|handle_true_claw|4|0|1|1035496|15|15532440|
|m3_t11|1|0|0|9490046|3|28470138|
|push_s1_bm|8|0|1|786432|31|24379392|
|s2_a28_j1_d0_max|4|0|1|4431907|15|66478605|
|s2_a28_j1_d1_max|4|0|1|3910442|15|58656630|
|s2_a28_r1_d0_max|8|0|1|17716053|31|549197643|
|s2_a28_r1_d1_max|8|0|1|15633422|31|484636082|
|s2_dtc_j1|1|0|1|2240894|3|6722682|
|s2_dtc_r1|1|0|1|2239885|3|6719655|
|s2_pass_j1_body|2|0|1|37494398|7|262460786|
|s2_pass_r1_body|2|0|1|37493389|7|262453723|
|s3_dispatch_all_cores|24|0|0|42219|72|3039768|
|stage3_test_w11_post|2|137|1|69627|418|29104086|
|store_u256_be|8|320|0|8|6744|53952|
|store_u32_be|8|96|0|64|2040|130560|
**TOTAL `call_frame_mux_online`: `1993418957` g/SW**
## 8. Complete Gate Ledger (`hashsmash-gate-ledger-v3`, `--addressed-memory`)
### 8.1A AST x Hard-Cap Partition (`v14z4_lazy_s2_v5f15.c`, `111` rows; pure-gross sum `209330749248`)
|Site|Mult|Dec|WE|G|
|---|---:|---:|---:|---:|
|CAP_BM_att|1|56516628|56516628|339099768|
|CAP_FL_H7_att|1|9490056|9490056|56940336|
|CAP_S2_DTC_R1_att|1|4479782|4479782|26878692|
|CAP_S2_DTC_J1_att|1|4481799|4481799|26890794|
|CAP_S2_DOKL_R1_att|1|1198666663|1198666663|7191999978|
|CAP_S2_DOKL_J1_att|1|299665715|299665715|1797994290|
|CAP_S2_O19_att|1|809727606|809727606|4858365636|
|CAP_S2_O24_att|1|177147950|177147950|1062887700|
|CAP_S2_FIN_att|1|166708350|166708350|1000250100|
|CAP_S2_A28_R0_att|1|35432119|35432119|212592714|
|CAP_S2_A28_R1_att|1|31266857|31266857|187601142|
|CAP_S2_A28_J0_att|1|8863830|8863830|53182980|
|CAP_S2_A28_J1_att|1|7820895|7820895|46925370|
|CAP_F10_R0_att|1|4471264|4471264|26827584|
|CAP_F10_R1_att|1|3944679|3944679|23668074|
|CAP_F10_J0_att|1|1120618|1120618|6723708|
|CAP_F10_J1_att|1|991570|991570|5949420|
|CAP_S2_KPR_att|1|5263872|5263872|31583232|
|CAP_S3_KP_att|1|84446|84446|506676|
|CAP_S3LANE_att|1|337760|337760|2026560|
|CAP_S3MASK_LO_att|1|1115222|1115222|6691332|
|CAP_S3MASK_att|1|4103295|4103295|24619770|
|CAP_S3_22P_att|1|508930|508930|3053580|
|CAP_CLAW_att|1|1897329|1897329|11383974|
|CAP_CLAW_wrap|30603|1|0|91809|
|CAP_F9_att|1|1897329|1897329|11383974|
|CAP_F9_wrap|30603|1|0|91809|
|CAP_PUSH_att|1|3063983|3063983|18383898|
|CAP_PUSH_wrap|49420|1|0|148260|
|CAP_D19_att|1|2006263|2006263|12037578|
|CAP_D19_wrap|32360|1|0|97080|
|CAP_RU4S2_att|1|16228428|16228428|97370568|
|CAP_RU4S2_wrap|128798|1|0|386394|
|CAP_G1_att|32|1|0|4096|
|CAP_F10_HIT_att|69626|1|9|10792030|
|CAP_S18_CHK_att|8922|1|9|1382910|
|CAP_S1_SLW_att|17720|1|32|3969280|
|FN_h932_s2_grp_f9_0|979264|307|0|21437068224|
|FN_s2_pass_r1_body|37493389|64|0|40942780788|
|FN_s2_pass_j1_body|37494398|16|0|15747647160|
|FN_s2_dtc_r1|2239885|0|88|683164925|
|FN_s2_dtc_j1|2240894|0|88|683472670|
|FN_s2_a28_r1_d0_max|17716053|1|0|4517593515|
|FN_s2_a28_r1_d1_max|15633422|1|0|3986522610|
|FN_s2_a28_j1_d0_max|4431907|1|0|1121272471|
|FN_s2_a28_j1_d1_max|3910442|1|0|989341826|
|CAP_F10_J0_post|560303|1|0|186580899|
|CAP_F10_J1_post|495778|1|0|165094074|
|CAP_F10_R0_post|2235626|1|0|744463458|
|CAP_F10_R1_post|1972334|1|0|656787222|
|CAP_S2_A28_J0_post|4431907|2|19|354552560|
|CAP_S2_A28_J1_post|3910442|2|19|328477128|
|CAP_S2_A28_R0_post|17716053|2|19|1417284240|
|CAP_S2_A28_R1_post|15633422|2|19|1313207448|
|CAP_S2_DOKL_J1_post|149832849|1|0|3745821225|
|CAP_S2_DOKL_R1_post|599333324|1|0|14983333100|
|CAP_S2_DTC_J1_post|2240894|2|0|13445364|
|CAP_S2_DTC_R1_post|2239885|2|0|13439310|
|CAP_S2_FIN_post|83354169|2|0|2250562563|
|CAP_S2_KPR_post|2631930|1|0|415844940|
|CAP_S2_O19_post|404863795|1|0|16194551800|
|CAP_S2_O24_post|88573967|1|0|2568645043|
|CAP_S3_KP_post|42219|1|180|22924917|
|FN_flush_h7_u1|4745023|4|0|294191426|
|FN_m3_t_max|9490046|0|0|18809271172|
|FN_h930_drain_mask_u1|28470138|4|0|1138805520|
|CAP_BM_loop|56728445|1|9|3233521365|
|CAP_BM_post|28258307|8|1|4577845734|
|CAP_RU4S2_post|8243008|0|2|684169664|
|CAP_D19_post|1035496|1|88|309613304|
|CAP_F9_post|979264|0|0|150806656|
|FN_push_s1_10a_all8|98304|8|0|3145728|
|CAP_PUSH_loop|7872864|1|0|519609024|
|CAP_PUSH_post|1581408|10|1|346328352|
|CAP_S3LANE_loop|211091|1|0|2110910|
|CAP_S3LANE_post|168872|2|8|14522992|
|CAP_S3MASK_LO_loop|726473|1|0|2179419|
|CAP_S3_22P_post|254462|6|32|50383476|
|FN_flush_partial_if_nonempty|384|18|108|145152|
|CAP_S1_SLW_post|17720|0|32|4430000|
|EXIT_push_while|6291456|1|0|62914560|
|EXIT_bm_while|113880552|1|0|1138805520|
|EXIT_s3lane_while|42219|1|0|422190|
|AUDIT_s3b_6way_dispatch|309600|0|0|2786400|
|S0_outer_driver|1|2|256|4948|
|FN_h930_dtp_u1|9490046|15|3|5210035254|
|FN_d19_recon_and_claw|1035496|0|0|138756464|
|FN_push_s1_bm|786432|17|0|58982400|
|FN_compress39_b0_w15_reg|98304|0|0|3996254208|
|FN_init_b0_prefix15_reg|1|0|0|29216|
|FN_s1_10a_d18_d17_u64_fast|98304|0|0|2422210560|
|FN_s1_10a_d18_d17_u64_slow|17720|0|0|221163320|
|FN_step18_ok|8922|2|0|40541568|
|FN_s1_ce_one|141760|0|0|1542348800|
|FN_s1f_c_one|786432|0|0|1862270976|
|FN_handle_true_claw|1035496|10|4|978543720|
|CAP_CLAW_post|979264|9|208|4425294016|
|FN_push_bb6_univ_branchless|1581408|27|194|3360492000|
|FN_stage3_check_y|42219|3|8|10470312|
|CAP_S3MASK_LO_post|557601|4|4|98137776|
|CAP_S3MASK_post|2051641|9|0|196957536|
|FN_stage3_test_w11_post|69627|0|0|42611724|
|CAP_F10_HIT_post|69626|3|8|169400058|
|CAP_S18_CHK_post|8922|4|17|32431470|
|CAP_G1_post|32|2|1|579680|
|FN_dec_hi_CLAW|30603|1|32|3029697|
|FN_dec_hi_F9|30603|1|32|3029697|
|FN_dec_hi_D19|32360|1|32|3203640|
|FN_dec_hi_RU4S2|128798|1|32|12751002|
|FN_dec_hi_PUSH|49420|1|32|4892580|
|FN_v86_run_online_window|1|1083267|76592104|505655486|
### 8.1B Gross Active Primitive Counts (`tc`, pure AST, zero `if/else` subtraction)
|Cat|W|Op|Count|
|---|---:|---|---:|
|int16_add|16|add|196608|
|int16_or|16|or|29449434|
|int16_unsigned_compare|16|unsigned_compare|98688|
|int1_and|1|and|28224374794|
|int1_or|1|or|8815465671|
|int1_select|1|select|3|
|int1_xor|1|xor|57827458592|
|int32_add|32|add|46680428|
|int32_and|32|and|15735474|
|int32_equal|32|equal|1133801|
|int32_not_equal|32|not_equal|17844|
|int32_or|32|or|422425|
|int32_select|32|select|107226|
|int32_subtract|32|subtract|60698566|
|int32_unsigned_compare|32|unsigned_compare|195021|
|int32_xor|32|xor|148821268|
|int64_add|64|add|5|
|int64_and|64|and|23962112|
|int64_not_equal|64|not_equal|4|
|int64_or|64|or|5164640|
|int64_unsigned_compare|64|unsigned_compare|8|
|int64_xor|64|xor|63748760|
|int8_add|8|add|2302760|
|int8_and|8|and|1777697252|
|int8_equal|8|equal|196608|
|int8_or|8|or|67851825|
|int8_subtract|8|subtract|8157760|
|int8_unsigned_compare|8|unsigned_compare|98304|
|int8_xor|8|xor|3676476411|
### 8.2 Direct Components, Exit & Preprocessing Closure
- `target_compressions`: `64 x 23311431615770728` (`4296512` g/SW). `h941_da_o_at_mem_read`: `8922 x 2976 = 26551872` g/SW (`2^5` = `32` `u32` words, in-range index).
- `cfg_1hot_online`: `3 x 8513293506 = 25539880518`. `cfg_scalar_wemux_online`: `3 x 5342395998 = 16027187994`. `call_frame_mux_online`: `1993418957`.
- `exit_serial_carry`: `26094` (`v86_find_sha256_r39_collision`, AppA; same as `367f2497` Sec 8.2B):
|Term|Cap|Qty|g|Tot|
|---|---|---:|---:|---:|
|`store_u32_be` `dst+{0..28}`|`i64.add`|64|314|20096|
|`store_u256_be` `out_m{0,1}+{0..96}`|`i64.add`|8|314|2512|
|`uorder256_lt(win,G_WIN_256)`: `3*ne+4*ult+3*sel1`|`i64/i1`|1|1402|1402|
|`while` `cfg_decision_cell_3g`|`3g`|1|3|3|
|`rc==V86_FOUND`+`3g`|`i32.eq+3g`|1|66|66|
|`add256(win,1ULL)`: `4*add64+3*ult64`|`i64`|1|2015|2015|
|**TOTAL**|**-**|**-**|**-**|**26094**|
- `found_output_serial_stores` & `found_output_serial_*` (`256` serialized output bytes `G8[0..127], G7[0..127]` written by `store_u256_be` at fixed 32-byte offsets `+0,+32,+64,+96` in `ab=59` byte-address space = `2^54` aligned 256-bit words; arbitrary caller base pointers `G8, G7 <= 2^59-128` give byte address `a=base+off in [0,2^59-1]`, aligned 256-bit word `w=a>>5 in [0,2^54-1]`, byte lane `l=a&31 in [0,31]`, bit shift `s=l<<3 in {0,8,...,248}` — `<=5` consecutive words per 128-byte output even when unaligned; constant `v>>24/16/8` extraction inside `store_u32_be` is free fixed wire routing): complete per-byte read-modify-write lowering = `1` `ea_add` (`i64.add`), `1` `bounds` (`i64.ult 2^59`), `1` mask shift `~(0xFF<<s)`, `1` payload shift `(b<<s)`, `2` `and256` (`old&~mask`, `pay&mask`), `1` `or256`, `1` `conditional-branch256` ctrl, `1` `ab=59 store_8` -> worst-case `256` bytes = `stores=256`, `ea_add=256`, `bounds=256`, `shift=512` (`2/byte`, arbitrary alignment; replaces prior `480`), `mask_and=512`, `merge_or=256`, `ctrl=256` (`FOUND_OUT_G=453937478165844656893952`).
- `preproc_*` (`AppC v4` `81` fns, `CD=2^50`, `M_off=471752060968120239`, `4/4/4/6/4/4` subword, `129x` startup `33816576/2113536`, `258*2^13`): `nonmem=1653*(2^50+1)+13208=1861112546010872333`, `mem=2*(419*(2^50+1)+3340)=2*471752060967063215 (ab=13)`, `ctrl=1094374709484855828`, `preproc_base=23923304590495491476129697`, `cap_sel_total=138381645831055`, `B_pre_only=23923304590633873121960752`, `FOUND_OUT_G=453937478165844656893952`, `B_pre=24377242068799717778854704`.
- **Totals:** `B_win=211355016589` | `G_WIN=23311431615770728` | `B_total=4951365257933361008239487590` | `time_log2=76.149673681457`.
### 8.3 Static Worst-Case Offline Bounds & Fuel-Enforced `Table 8.3E` Addressed-Memory Closure
`h941_appC_o18.c` (`v4`, SHA-256 `c271d90fc2c3269840496a13011cb8b49e016cf6f424d189b440f8882cd75ad5`): `0` internal ptr params, `0` var shifts, `0` recursion (`81` fns, depth `8`), `0` libc, max stack `4,288 B`. Disjoint `AppC` `ab=13` (`64 KiB`): `.data 72 + .rodata 220 + .bss 32,168 + stack 4,288 = 36,748 B <= 65,536 B`, `2x st64=25,225,355 g`, idx `0..4593<8192`. Flat `1 MiB` (`ab=15`, `st64=100,821,131`): `AppA 655665 + AppB 494 + AppC 72270 + buf 288 + stack 4256 = 732973 B <= 1,048,576 B`.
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
Indices statically bounded (`if(b>=32)`). ASan/UBSan `-O2 -Werror`: `0` issues, `cap_abort=0, verify_adv=0, w11 sp=5,095, s3b sp=14,607,448, hit7+s17_top18 sp=1,369,394,893` (`2^30.35`, `822,188x` below `CD=2^50`), `0` VLA/`__stack_chk_fail`. Live sandbox corroboration (`verify_e7_f9_v5f10e_lcb.py` `t0()`): `disc_w11_sp=5095`, `disc_s17_octets=18` (`144` shifts, `72` pairs, `18/18` `H941_ADV_O_MEM` octets rediscovered from `V86_ADV_MEM64_INIT[0..21]` alone).
#### Section 8.3B -- Program-Enforced Fuel & Verbatim AST Bounds (`v4`)
Every loop either calls `d_chg1_g()` (`c=1ULL`, `CD=2^50+1` ticks + `8` return frames) unconditionally or is compile-time bounded (`<=32`). Struct copies (`exp_t=59, mdp_t=51, L=4`) and `rep stosl/movsl` expanded explicitly.
|Bound|AST/Tick|GCC-13 -Os|Unwind(d=8)|Formula|Total|Cap|
|---|---:|---:|---:|---|---:|---:|
|`preproc_advice_disc_nonmem`|1,653|389|13,208|`1653*(2^50+1)+13208`|1,861,112,546,010,872,333|50,099|
|`preproc_advice_disc_mem`|419|239|3,340|`419*(2^50+1)+3340`|471,752,060,967,063,215|25,225,355 (`2x`, `2^13` u64 words, idx `0..4593<8192`)|
|`preproc_offline_ctrl`|972|130|7,752|`972*(2^50+1)+7752+129*2^18`|1,094,374,709,484,855,828|1,532|
- **AppA Startup AST (129x: 1 main + 128 cohort):** ub `nm=137,285, mem=4,714, ctrl=156,202` (`<2^18/2^13/2^18`); billed `preproc_startup_nonmem=33,816,576`, `preproc_startup_mem=2,113,536` (`2x` `ab=15`, `2^15` u64 words, in-range index `idx=(a-base)>>3<32768`: AppA `.data` `V86_ADV_MEM64` `0..0xbf`[0..23],`.bss` `0xc0..0x104f`[24..521],`.rodata` `0x1050..0x1237`[522..582],stk`<=6760B`[584..1428];+B/C`<=49062B`[0..6132]`<32768`). `M_off=471,752,060,968,120,239`; `sum(preproc_*)=23,923,304,590,495,491,476,129,697 + cap_sel_total=138,381,645,831,055 = B_pre_only=23,923,304,590,633,873,121,960,752`; `+ FOUND_OUT_G=453,937,478,165,844,656,893,952 = B_pre=24,377,242,068,799,717,778,854,704` (`68.483526027273 b`).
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
- **`H5`/`H1` Scope:** `B_pre` ceiling (`CD=2^50`) enforced unconditionally by `d_chg1_g()` in AppC and mechanically AST-verified by AppD `appc()`. Replay checks `vrf_g()` (+neg ctrl), `d_chg_test()`, `disc_w11_hint_h930_bounded` (`sp=5,095`), `144` `S17*` bit-DP (`18/18` octets). `H1`: `mean_144(P5a_T1(d_k)) >= 2^-67.714665603116 (worst-of-144 2^-67.736238212045, best 2^-67.700293052095; uniform target weight under H1)`.
### 8.4 Unified Memory (`memory_log2_bytes=20`, `<=1048576 B`), Stack & Toolchain Matrix (`gcc-15 -Ozn` canonical + diag)
|Build (`-std=c99 -ffreestanding -fno-builtin -fno-stack-protector`)|Obj (t/d/b)|Rest+buf+stk|Total|Spare20|max_c|nm -u|
|---|---:|---:|---:|---:|---:|---|
|`v5f15` online `gcc-15 -Oz -fno-jump-tables`|655665 (652321/192/3152)|77308|732973|+315603|3584|rand256|
|`v5f15` cohort `gcc-15 -Ozn` (`+t32_29 38410+B 494+C 72270`)|662502 (659158/192/3152)|115718|778220|+270356|3584|rand256+CS|
|diag `v5f15` online `gcc-13 -Os`/`-O2`; `gcc-15 -Os`/`-O2`|684741/716297;655715/669331|77308|<=793605|>=+254971|<=4240|rand256|
## 9. `P0_v6p0w1` Panel (`2048+1024`, `holdout_nonce=null`)
Non-holdout (`P0_v6p0w1.tar` `74edf2b8...`, `master_seed=0a534baa...`). Primary `0..2047`: `aborts=0, mean=5155.280156, sd=114.941646, LCB=5135.465734, M=3081279440187`. Slice `2048..3071`: `aborts=0, z=+0.301, mean=5156.610202, sd=115.928912`. Sensitivity (`time_log2 = ceil12 log2((B_win*G_WIN + EXIT_G + B_pre)/D_39)`): `M=256,1x`: `G_WIN=23694696955705953` -> `76.782468003574` (`time_m256_x1e9=76782468003`); `M=65536,1x`: `23758942195023865` -> `76.786362012406` (`time_m65k_x1e9=76786362012`); `M=256,100x`: `23790408615602155` -> `76.788265415746`; `M=65536,100x`: `23855174633161221` -> `76.792175225267`; `M=16,1000x`: `24661721293248209` -> `76.839997659122`; `M=65536,1000x`: `24766345796489488` -> `76.846086584891`.
#### All `2048` Raw `w600` (`<2048I` LE, SHA-256 `bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292`, Base64)
```text
bIEvAITbLgBERS4AYH8uAMABMAAMfy8A0NYwAFAuMACsYS8AOGQvAJT/LgDQ3i8AjDowAGzOLwB8UTAA4H4wALxcLwCoRC8ABGkvAJQFLwDESS8ADDUxAHjeLgCUVS8AHOsuAJTGMQBYEjAA1KcvABA2LwCYFTAANEcvAPQaLwBwTC8AmBEvALBaMACA4i0ArDsuANxMMAA80S8AdNIwABi7LgCgGy4AGLEvACBKMAD0/y0ANGsvAGR+LABoIjAA9OMwADC1LQCItTAAvCQvALCtLQBQSi4AyDQvAKiRLgAQkS4AXGMxALBuLgDUKDAAhJUxAAjNLQDckC4ADHcvANzDLwCoYy8ABIIwACxULgCEii8AmBwuAGRiMADQXC8ASBsvAAQ3MQAoTS8AaDgwAKAJLwCELi4AfJUxAOzFLwA8ey0A7FEuAKSiLwCU+zAAYAsvAPjXLgCg8TAAMDIwADT1LQDsUjAABDQvAODSLgAwri0AxAMvALzGLgCAqC8ArBIwAJg2LwCsYzEACOYuAMiCLgCwgy4AbM8vAIh+LwDkKzAAEMEvACjtLQD40i4AnEUvAOQPLwCwOy8AwAsvAFAnLgD8HTEAMHovAATNLgDs7y8AhHovALSMLgDsGjEAVO8vAAzEMQDgMjAAGFUvAHRbLgCk0C4ADLEuANhoLwCcuS0AlGcvAIABLwAcoy4A+EYvANDpMAD4Ei8ANHwuACQkMAAEFi8A+BMvACQaLwCsQC0ANMQuAECVLwA44C0AxNYuABQJLwDsVy4APJAwAOyDLQDsGS8AYCkvAOzLLQCsGC8AuG8wAOA6LwD0zy4AIK4tACyXLgCAcDAA5D4vABgALgAsKC0AyJAwADDCMACI3jAATBowALTaMADceS4AdLMvAGxLLwDsQC4ApHcwAGDLLwC4Ri4AvOIvAChPLgDIiC4ARJcuAMiYLwDM1jAAGF4wAKwCMADwlDAAMK8tAAi+LgCkVy8A3JcuAGxeLgCI3i8ATNovACSKLwCw2C0AkCQvAPQLMACUsC0AlIsvAPzLLgBQojAAuEQvAPzYLQAoxC4ADJ4tAIB+MAAcOC8AqPoxAJikLQD0/y4A5CctAKysLwBAujAAYDkvAGglMACQMy8ABFwuACh6LgB05S4ApCkuAPChLgBQHDAAIDgtANy+LgBwjC4AwNEvACwSLwBkFy4AMDIwALwDLwC8Ri8AEAwxACRKLwCcpy4A+PEuACiWLgDI0i4AAD4vAKTbLgDADS0A1IAvAMy9LgA0mDAA6N0uAIgELgD87y0AXN8uAHgVLgBcKjAApEkvADRALwAslC0AuGEtABhxLgAQ1y4AkFUvAHQtMAC8qS8A4AYxAPwYLQAYHC4AOIMxAOziLQBgsy0A5GowAETsLwB4tC8AbHIwAORnLwBM6S4AVPouACz3LgDQFi4A4OsvAKRhLwCs2y0AfEowANxTMABIUi8AbMwuAOiCLwA0Ti4AlDkvAETLMACMEy4A8OUwAIAvLgDUay8ACNstAJg4MQCwBjAAwIIuAOhLLQBwoC8AMLcuANwPMQCULC4AiDEuAJTaLgAU2S4AeHswAKAlMQA0di8AHJAuAAilLgAY8C0AOBouABB1LwCw9y8AwJgtANBsLgA46S4A/N0vANwuLgCccy8ArL0uAPgAMAAUki4AXNwtAAzULwCAhi8AMDAvALDxLgAcxjAAuDkvAAAyLwBU7S8AOEEvAJQfMADcLS4ArEEvAFCLLgA0pC4A3H0uAHwHLwBQXy4AwDcvAMxaLgDQOjAADD4uAHymLgDkeS4AnAcwADxXMAAEgy4AcO0uACCBLwAg7S8AuPkvAAgfLgDMgC8AjGEuAEDpLwAcLS8AZCIuAOxSLgAQMi8AXLcwABwMLwCEUi4ACDctAIT4LQD8NzAAgI8uADw2LgDEyC4A5OcuAITvLwCUfi8ArIswAFzSLQBEuS8AOIQwAKxDLwBwBy8AUD4wAOAIMAC4GS8AmOUwAMy/LgCkqS0AxJwvAAzcLQB4FDAAJNQuAOTKLwCseC8AUAYwAPCxLwDcCC0ATE0vAODlLwD8gi8AlM8uAHQzLwCkOTAAlN0vAOCCMAAs4i8A7AYuAHBLLwDcVywA4MQsALQyLwCYFzAAmKUtAMilLgAAvC8AEGUvAEToLwCwUzAAVJ0vAMA0MQDsRS8ADKEwAGxkLgBkaS4AFGcvAOhtLQCQyS0A8NEuAFz8LgBodzIAKEouAFS7MABs9i4AcGkuACztLQDAdy4AdAguAGi/LgCINy0AZG4vAGBWLgCcti4ASAkuAIDTLQCoyy4AJGouACQdMACkVi4AEC8uAHhvLwA0Ny4ASOouAOAUMADMSzEAyH4uAFxJLAB8AS8AoM4tAFD+LQDQojAA4IEvANCdLgBowi8AzPYtALAQLwAMQi4AcPovAPhtLQCUdTAABHUtAID2MACw4S8AsLouAPRqLQBkKy4AvO0tACw5LwDEny0AFEcvAETLLgAwEjEA0CUuAHQsLgA0qzAA7DIvAAwBMABkpjAAiJEvAJD7LQAEwy4AUJkvAExPLwAway8AxFAuAGSsLwD8JS4A6IEvADCxLwD47i8AQEItAKijLwDMCy4AYMYvAJgtMADQ5y4AILQsAAyvLwAgKC8AlHAvAMCoLwDgfS4AoPQvAEiIMACgaC4ADDssAPhvMAA0Ii4AqLowAOjXLwAIwi8AwLgwANCJLwDoDi4AdG4uAAgwLwBk5S0A3FgxAJiKLgC8iC0A+IkvAExnLgBEqDAAnIMuACydLwBAiS8AyGAwAEDZLwB0ATAACMYvAGB+LgBg/C8A8PgtAHwmLwCAWC8A3HguAJRSLgDQ5S4A+CEuAMBOLgC0ZC4AIGouAFTcLgBsfC4AqBIvAABTLgAAMzAAfEcvABT9LwDIaC4AfLMvAJDyLwAM4C0AQK8wAIDKLgAcBzAAJKwvACA3LwBYnS4AdP0vALxeLQB8Ni8ACEwvAOQcLwDs4y0A3A8vACxSMAAkljAAbB8vAHDhLwAwdi8AIGcvACAWLwC8ki8AWPgwANgYLwD8BS8AZE0vANjiMACYXy4AQGsvALB+LgDI2y0AtNEuABRgLgCE0C8ArJwvAGQPMQAABjEAmKUwAPgoLwBA1i8AUP0tAJS6LwAobi8ARIovAJjFLAC4ui0AFNQvACytLgAwXiwApN0uAFgqMAAATCwA9A0vADxyLwBwBzAAtOksAHivMAA0vDAAAA0vAMAsLwBQHS8AuNgvALzDMAAkuy4AEIstAPThLwCsMTAAAPctANg4LwCwcS8AsK4vAOQqLgDsLS8AkDEwAGy6LwBUzC8ALAMwAPQTMADMWjEAVC0vAPAdMABcbC4A/P8tAPCnMADo5y8AuBUvAFB1LwBEJC4AiJUvADy6LgD0wC4A2NUtAFSqMABo4y8AYDQvAITgLgAA4i4AQPEuAMQVLgCcXS8AEJMvAAQCLwAIBzAAWDwvANBFLwA4vS8AJGktAJhdLwBIfzAAvH8vAIThMAC0GzAAxCQtABgPLgD8zjAAHGkuAMBlMAAU5jAA6LEuAGjZLwBg8C8AuCowAFwPLQDs/y8AILkwAFSCLwCw9y4ARL4vAJDiMAB4MC8AFM0wACyALgCMuy4AKPsuAEg/LwD4Ky8AlBAvAKg3LgAMly8AKFEwAFwrLQAA/i8AKM4sANz6LwCk6i8AmP4uAFQFLwAMFS0A0DouAMxULwCwETAA1KktAKw5LwCkcy0AlFEuAOSELgAYOi8AFI8vACAELwAAqC8ABDowAAA3LgBIQi0AkCoxADiDLgAgri4ArFQvAKy2LQAwRC4AgAYwAFQZLwCwAC8AQBMxACThLwBIgy8A5D4xAACeLwDAei0AoDIwACwWLgAUCjAAEC8uAHhiLgAo7y0AWEEwAGQdMQBQ7zAAOIItAGRQMADcMDAAVAIwAAAcLQCgQy4ASJouALwsLwBYHC8AqHEvANyjMAAcQS8A7NsuADDHLwCAIjAALDouADy6LgCQwy8AaHAvADi3LwDkTC8A5H0vAJy+LQCAjC8AXEUwALiMLwAUpS4ALE0uAKQSLgCUpzAAYD0uADBZMAC01i4A1B0wAOxWLQDwyS0AKKkwAGgBLQCwrS8A4AwvAGh2LwDETS8ANGwvAJhALQCMli0ApCgwAHyHLwAUKi4ACHcwAJhwLQBE8i4ACGItAGBSLwBoyi4AFPYvAHBYMAA0jS8AZPsvAEjaLwCYny8AcHAwAGDlLwDAsy8AZA4sAIChLgD0aC8AsHsvADQ4LwCAWC8AwMUuALy5LgCItTAAeGQuADSQLgDoeDAArOUvAEDoLwDw2i0AGMsuAIhtLwAYhi8AkDAuACxuMADQ4i4AkJAvAKRfMACcOzIA+AwuACAxLgCEqi4A9LUtACivLwC4RC8AMJwuAHToLQCQdi8AzBowABSVLwDgEzAAJHYvAOhBLQDw1S8A2FEuADSJMABsgC8A5NsuAFjWLACwtC4AFAUwAOhJMACkly8A8DYwADzCLwCIQC4AwGYtAJg7LgDUmjAAxJUuAKx7LwCADy8AHO8tAIAPLwBcBS4ARMgtAChbLQAM/y4A7NouADThLgDUEDAA3DcxABwhMQDEty4AiHEuAGDwLgBcMTAAAO0uAKChMAAMRy8ARJwtAOjcLgB4JDAAwM8uAEihLQDEZS8A4OQuAJDKLgDILC4AKCgvADD0LwBQyS4AbFkyACTSLwDgBDAAGNcvANAxLQD0+C4AsCAwAPRjMQAgei4AlFIvAJT5LQC4KDAATH0tAMDkLQCscC4A5OwtACDcLwBQyi0A8M8vAKw2MQBsADEAHBUvALRALwCQPC8AzO0vAPzSLQB0DDAAEFswACQZLwCocC8AGKYvABD9MABY2S8AnE8uAPxgLgAEri4A0F0wAFhFMQAIVC8AHLcsAHxxLgCoqS4ApHswAGTsLQCc8S0AJLwvAGBiLwAsBy8AkCcwADBULwCgWzEAcDkxANyAMADMiy8A3BsuAFj4LgCsiS8A5FAuAJRyLgA0BzAA9PouANjkLQD0aS8AzJktAMy6LgDkITAADHUuAKT2LwAAujAADHcwAJQvMAAg7S4A+GYvAAzPLgC87TAADKYuAKSjLgAouS4AuNIwAEysLwAsvC4A3AsuAEC6LgBsmy8AwJsuALQ/LwAAkC8AmG4uALQXMQD4Ey4AmAgvAEzELABgUi4AzF0wAExOLgDAUC4AHBItALyKLwBMCzAAVPYuAPRTLgBwVy0AvHUvAIgILwD0ii0AwK4uAOxrMACwXy0AREwuADw+MADc1S8A6OEvAHRrLwDkCC8ABHovACBZLgAQHi8AVJEtADBZLgCwHzAAvDEvAEQNMACQLTAAKAIvALhRLgDYRi4ATIwvALxTLgAElS4AAIswABzSLgDITS8AXEQwAKggLgDEES8ANGwwAOD6LQD86y8AvCMvAJR3LQAE3y8AzNcuADhJMQAQrjEA+AEvAOB+LQBQBzAAeAsxAEzULQAE+SwAUCQvABykLwBEpi0AGK0vALB3LwCo6C8AnPsuANzkLQA8yy4AuEwuAIgcMAAwcTAAcFwuANTzLgCgCi0A2PQwAKi6LgDwsy8AQIYtAJgJMQCsejAA3KcxAJjILQAsDS4AyDAvAIDWLwB8vjAAkMIuAGwiMABkCS4AKBYyANx+LwBEOi4A4GEtANAjMAC8iy4AZKguAFDDLwDcfS8AcDMuAOxAMADwqC4AtD4uAASQLgCUhSwAIPgtADx/LwDsJi8ArLIwAHBaMAC0fi8AeF0uALQtLgDkmS4AyMssAIyQLgB44y4AfNYtALDvLQDAVjAAzA4vABRvLwDEfC8AwFYwACSzLgAI8TAA0E0tAPC0LgBwlS0AdDYvACSWLQDENDEAcFIuADQsLgD0xi4AnN0uANz4LwAgxTAAJIEsAADGMAAwyi8ARIgvAByoLgCgxCwAWDIvAKxJMAAQaTAAFIguANTuLwAEri8AfK8vANxMLgB4CC4ATFwtAEglLQDg2i4AaH8vALgaLwD8di8AaIUvAGxaMACcoDAAwJMuAJwJLwBoPjAAyCguACxCLgCokDAATAYtAKxuMAB4gjAA4EYvABiELgDkZC8AoGQuAABmLgDEiC8A8KkvABCJLwAU2i4AWDQtAMC8LgCI2S0AEOAuAEAPMACU1y4ATIEvAPgOLwBwGzAA4MIuAICrLgAs4C8AnAAvADAXLwBcUi4AlCEtAHiEMQBEDTAAIEcuAMDmLwCQPi8ABBUwADCwLwAALDEApHsvAEzKMAAEZC8AhJguAHQJLADM4i4AEN8uAARRLQDo9C0AgFQwAKR4MQAUKzAA+BEvAFjfLwC4Qi8A7FcvAMQcLwB0sC4A6K0wAECfLgBsczAAvG8vAFzTLwB4Qy4AMEUvAJybLgDEby8AwHYwAMTfLQDAUi0AGBswAOzKLwAkDjAAuJgvAMziLQBk0S0ASKguAGSiLgB0kzAAyLUxAJwAMgBkTy8AfMovADDbLQCIJjAAcBcyAPCyLgBktS0AdC8vAMQyLgAMJy4AxPIwAAAlMADc+S4AeMsuALAFLQDgli4AqJowAKjbLgDcoi0A3OEvAETCLwAMnS8AzIAvAMROMABcbi8ADD8wAHyKLgAcqS0ABKotAPzdLgAASjAAlPQvAJCqLwC8NDAA0NEuABxsLgB8ty4A0EotAJDXLgBEJy8AKOQtALgiLwA8GDEACDcvAORfLwBQ0y0ALGAuAOScLgAgdC4ASGEwAKDRLgA84i8ASE0vAKSgLQAUaTEA3CswAJT+LgD4cS8A2AouACj/LgBsYS8ASKgvANxlMADggzAALLItAChwLwCo1y4ADJ0vANgkLwDkFy4AxPwuACjPLwA4ri8A/GovAPxnLQB8wi4ADEUvALDuLwBkdS4AiDAvACDrLwAs4C4AhEUtAJxvLwCMKjAAgHwuAIwmMADYrS8APC0vAGCvLwCMZC8A8LQuAAwuLgBITi4AdJ8uAGCfMAAMBTEANPIuABhtLgCo0y4AJBcwADjoLgBc0S0AcGEvAMAPMABo4S4A2AowABDnMACQri4AtKIuABDDLQD8ADAAQKAuAHgVLgCshy8A1IouAPAKLwCwhTAAdOQuAOBXLwBkxi4ACM8wADztLwB4aS8AcMgvAIjdLQBs3SwAiHEuAGC/LwB45zAACAAxAMyiLQAIvS4AdGMyAJS5LgAkWy8AtEIwAJAGMAB4ITAAHGMvAMgjLgBUeTIAxIIuAFQWMQAoXC0AaCQvAGgdLgB4qS8AmKUwAByALgB8Vi4ARCkwABz6LQDYhS8AgGouALg4LwCgpjAACPwuADQ4LgA4QzAAjBEwANTFLwAs+C4AQOUvAPRfLgCImy4AzFgtAPj3LwAESjAAJOYtAMw3LAA4WC4AkLYvABjiLQCkxC8AVN4tAKzXLgAo/S8AHHYtACTSMAD45jAA/K4tAMQwLwB4wi4AdJ8uAPwDMQAMyy4ARKcvALwMLgBgwS8AgLguAFCyMAAMFjEAaFQtALjuLgAAFDEABH4uANQTMAA4sy4AdLcuANCzLgCo8i0APAkuACitLQDAly8AvJAuAAghLwDkQDAA2AsvAFjKLwAUfy4A5F0wABTZLgAwKC8AmL4tAKg2MQDASi0AFMwuANgOLwBIPi8AOBswAKgYMQDc8C8AILMuAKBQLwCwFzAACH4vAMy3LwAoJDEARKQuALyVLQBsjS4ACOMsAEh0LwC0kS8AeCEvALhULwB4mTEAxF4vAGh3LgBECTAARG0vABQhLwAgai8AtNQvAGxCMACAzi4AeFYuAOhcLgBk6S8A0E8vAHgnMAAUZy8AhJQvACyjMACggy4AxJEvADjpLwA8tC8AeDkwAJiCLwBs0C8AFOguACwxLQBEIC0A+IEuAIBiMQAEJjAAbJowAOBOMgAkCjAAvPUtADA/LwDE6y4ATDQvAICFLQCwwi8ARAUwACjkMABsZi4AHKguAJxEMAAwci0AlMkuAKB/LgDoeC4AJFIvAIz2LAAA3i4AODswABweLgCk0S4AyN8vAPC7LwAwfTAABLcuACyNLgBM9S4A2BgvALhkLwCALy0AMGwvAChoLwAggS4AfGYuAPz0LwDEoS0A1M4sAEi6LwBspS4AfN4wAJSgLwDgbS4AiGAwAEiXLwCUfC4AjHUwAIw3LwDc3C8AwPwuAES3MABEfy4AiH8wAKx4MQAgRy8AMMAuAMBwLgCI2S8AaBEuAAQnLgDsfy4A2IQsAFhVLwDsIjAAAGAwAORPLgAIsC0AxFsvAFApMQDU5i4AvHYvAISMLgDYdC4AdG0uADyFLQA4VC4ALL4uABj8LgAg9S4AYAkwABSaLgAwMTAADMQtAAzBLgCEPTAA7AQvACxmLgAIMTAAUFkvAIjZLwDMjS8AZOQuADTeLwDgBTAAxGMuANgTLwAkCTAAqLItAGidLQCIzy8ALBsuAFDhLwDMGy8ANDEvAJQMMABgxC8AVAMuAHxfLgBUtC4AKKYwALCsLgBUTS4ACNguAKS7LwDAHy4A2BUwAMgHLwA47iwAXBAuAADJLwCYsi0AOEgvABC8LwDEfTAANPYvAJCBLwD8TC8AaIQwAMjnLgCgZS8AUDQwABhuLgC0IC8AWGwwAAjULgAUaC4ANA0vACzPLgBgyS0AMFcvAPC0LgA8YS8AQPIuAPSOLwDA1i4A5BovAFD3LAAkAS8A2E4uAKACLwCoEi0A9CIvAGyNLwAMLDEABF4uAFCfMACAoy8AsFovAPwYMAB8Ni4AmMUuAMjoLwCoxy8AbBgtAJz9LgDMHDAAZHAuAMwOMAB0Ri8AAOcuAPCaLwBYyy8AaLUvAGxiMACw9y0ABB0uAGxKMACI6y8A4D0vALgSLwBMPi4AdDMwAFwaLwB8yy8AbFIuAGwhLQA84DAAlKEwACCsLwCkXzEArFUuAEzfLwDklS4A/NAvAFQdMAAsAS8AsIYvANw5MAA8qDAAfF4vADh9MADQiC8AVNkwAEDSMAB8fDAApP8vAMy/LgDQxy4AZKEvAODNLwDIeC4A4A8tACTJLQAw/i0AMGMvANRuLwAwzy8A7N0wADR3LgDkoy4A2OovALBQLgAc7C4AmGwxADg6LwBQ+zAAbOcwAGDiLgCIfC8AwF0uADRvLwD4yS0AKDcwAHDiLwA43y8AAAsvAAw/LwCkCi4AnAIvAIyVLwCQgy4AGDAuAMRhLgCU9TAAQDQvAGyTMgCogC0AzAMwAAyhLgC4uC4AzGkvAGTKLgC8lC8A4AQuAOTCMADcnjAAbGouACxkLwCgKS8AgL4wAIiCLgAsGjAAfAguAGR4LwCEBS8AYPUwAABcLgAQGzEATCcvAGiBMABgoi8AUAAxAGR3LwC8Ty8A0JIvAAB1MADIEy8AmIwvAMzhLgDQZy4AoOotACjiLwB0RzAAGOEtANhGMQBoVzAAkDYvAJi4LgBMkC8A0M0vAGxeLwDkLi8AiKMuAPzWLQA4Ry8AqDwuAIzDMADEODAAjBAvADTxLgCAVS8AtOwtAGicLwCoQTAANOAuABC0LQDobTAA2IUtAHDnLgDIQy8AmKkvAHTaLwA8Ri8AGIkuAMzTLQB8Xi8AqKsvAOgeLwDUjy4AUBAwAHhVLgCApDEAnFouALTNLwDYyC4AwO4tACj5LgCoiDEAkBEuAIDpLQDISC8AuCAxALQGLwBYJy8AVMMuAMRWMQCw1S4AtMEtAEyiLgDMji0AQP4tAOyoMAAEFy4AMAovAJjALgC8WTAAFE4wALivLgCMMzAADJYuAND0LwDQZi4AbDoxAHSwLQC4Py8AfP0uADBNLwCUBS8ALKYuAAyLLwD0vC4AAM8vACx7LwBYTDAAoEktAEC1LwC8Ky8ARFMvAKT+LgA8QSwAGC8uAOxQLgDQAjAA1GcvAOBVLwCQZzAA1C0vAIDDLgCcky4AvPovAMheLgBQ5C4AIDkxAORlLwAoBzEA5KAuAETtMAA0DS8AXJotAFwCLgCEDC8ASPEuAFAlMQBwgC0A/MAuAJRDLQAAxy4ACB4vAIRZLgB4GDEAxNIuAKy6MADomi4AuKAuAJQuLgAMYi4AkGkuAJx1LwCI6S8AuHEwAJioMAAwvC4AMEktAEwYLwCAvC8A3CUuAMDaLwCAtS8AtEcuAOg/LwDUFi0AQGoxAPDULgDIyC0AeHouADw0LgCsWy4A6OgvAAh+LQAQeS4AgGkvALhZMAAEPC8ARBQwANwlLQCIii8A1G4uAPSfLwDEajEA/EAuAJxLLwCQvDAASFIwAOTpLgCE5C0A9GQxAKRtLQA0tS8ABNkuAAzbMACQCC8ATHMuAPQBMADQeS4AZK8uAKhLLwCU3DAA2LgvAADaMABowy8AwPsvAGjnLwAokTAAqHwuAJgpLwAIsC4AIJkwAHykLgCoby8ANKotALTELQD0dC0AzMUuANzpLgA0ii8AtL8wAEBCMQCUVC8AyPQuAKDDMAD49y0AhDwxAOxMMACMkS4AaM4sAET/LwD0Ky8AkAwvAGyXMABsdy8AMIovADxDMABUmi4AkPQvAGzdLQAsUS4AkGMuAOR/LwAYkC8AaKYwAAzFLwA8/C8AYLQwAPBULwAYkC4A/B0wALzELwBgNC8A9A4wADjxMADMwDEALFwuABQFMQAoJi4A3BowAOxZLgCQvy8AeOEuAKjTLgCUoi8AeCAvAHi0LgDkIDAAoIouAATGLQAgvi8ATDYuABhSLgCokjAAgC4xAEjPLgDAmi4ALE8vAITlLgCsIy8AjPYvAJzuLgAYAi4AIMcvAIj1LgB49y8ASD8uAJR2LwBEcC8AsBEuAIwZMADE+SwAKMstANjQLgBwqS8A/JAuAISXLwAoyy4ApFwwAOh6LQA=
```
## Appendix A. Complete Online C99 Source (`v14z4_lazy_s2_v5f15.c`, verbatim uncompacted: `205221` B/`1195` L, file SHA-256 `94372ac902aeded88f50d8b00e07a3d8db4da624840444decfebe1e200fbfe44`, fence-body SHA-256 `94372ac902aeded88f50d8b00e07a3d8db4da624840444decfebe1e200fbfe44`)
```c
#define _Z8 return 0u;
#define _Z9 return 1u;
#define _B26 u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25
#define _Z1 static __attribute__((noinline,cold))
#define _Y1 static __attribute__((noinline))
#define Z0 not1
#define Z1 add32
#define Z2 sub32
#ifndef H930_HIT7_ENGINE_H
#define H930_HIT7_ENGINE_H
#include <stdint.h>
#ifndef H930_CORE_HIT7_H
#define H930_CORE_HIT7_H
#define V10_CORE_CONFIG_VERIFIED 1u
#define H930_USE_ALL_S3 1u
#define H930_N_PAIRS 24u
#define H930_USE_6C_S3B 1u
#define H930_USE_D25 0u
#define V86_CORE_NAME "h941_hit7_armc_o16_p64_tq"
#define V86_ADVICE_BYTES 240u
#define V86_ADV_MEM64_INIT {0xe00400002013fe40ULL,0x5388f6c6569d0beaULL,0x9835a0f05e2db960ULL,0x8a4d80cb479a59f1ULL,0xb8105c515b55a100ULL,0xfe24c323992ddd74ULL,0xe0f43016538d83d9ULL,0x7d7caace3b283423ULL,0x8febcbbeafffc9feULL,0xc647ca46c045ca46ULL,0xcfa71a15b079c1a7ULL,0x907dc1a7542b7058ULL,0x542b5258fbcdc570ULL,0xfac58d717856f806ULL,0x8aa1c091eeffe000ULL,0xebfbc9a8ffdfd000ULL,0x01186a4100082040ULL,0x0602000000100040ULL,0x76fa89833ffe3c0fULL,0x00070c050000028fULL,0x000710050000026fULL,0x00070bc506020000ULL,0x0000000000000000ULL,0x0000000000000000ULL}
#define V86_CORE_A4 0x5388f6c6u
#define V86_CORE_A5 0x569d0beau
#define V86_CORE_A6 0x9835a0f0u
#define V86_CORE_A7 0x5e2db960u
#define V86_CORE_E8 0x8a4d80cbu
#define V86_CORE_E9 0x479a59f1u
#define V86_CORE_E10 0xb8105c51u
#define V86_CORE_E11 0x5b55a100u
#define V86_CORE_W12 0xfe24c323u
#define V86_CORE_W13 0x992ddd74u
#define V86_CORE_W14 0xe0f43016u
#define V86_CORE_W15 0x538d83d9u
#define V86_CORE_G16 0x7d7caaceu
#define V86_CORE_G17 0x3b283423u
#define V86_FIXED_A_10A 0x3ffe3c0fu
#define V86_DW9 0xeeffe000u
#define V86_F9_TGT 0x06020000u
#define V86_F0_TWIN_0 0x76fa8983u
#define V86_S18_E18_BASE 0x7856f806u
#define V86_S18_A18_BASE 0x8aa1c091u
#define V86_S18_E17 0xfbcdc570u
#define V86_S18_E17P 0xfac58d71u
#define V86_S18_E16 0x542b7058u
#define V86_S18_E16P 0x542b5258u
#define V86_S18_A17 0xcfa71a15u
#define V86_S18_A16 0xc647ca46u
#define V86_S18_A16P 0xc045ca46u
#define V86_S18_DE15 0xe0040000u
#define V86_S18_DA15 0x2013fe40u
#define V86_S18_DA18 0x80000000u
#define V86_S18_E_MASK 0x00000000u
#define V86_S18_E_VAL 0x00000000u
#define V86_S18_A_MASK 0x00000000u
#define V86_S18_A_VAL 0x00000000u
#define V86_S18_DE19_TGT 0x00100040u
#define V86_S18_DA19_TGT 0x00000000u
#define V86_DM8 0x80000000u
#define V86_DM9 0xeeffe000u
#define V86_DM10 0x80000000u
#define V86_DM11 0xebfbc9a8u
#define V86_DM12 0xffdfd000u
#define H930_G_WIN_LO 0x0052d19fa0a9f068ULL
#define V86_W_CV_WIN 98304u
#define V86_CAP_S1_SLW 17720u
#define H932_CAP_FL_H7_0 148895u
#define H932_CAP_FL_H7_1 74899u
#define H932_CAP_FL_H7_2 74831u
#define H930_CAP_FL_H7 298625u
#define H939_N_PAIRS 64u
#define H941_N_OCT 18u
#define H939_USE_PB_EVEN 1u
#define H939_EL15 0xb079c1a7u
#define H939_ER15 0x907dc1a7u
#define H939_AL15 0x8febcbbeu
#define H939_AR15 0xafffc9feu
#define H939_AL14 0xfcccee0eu
#define H939_AR14 0x7cccee4eu
#define H939_EL14 0x907c348bu
#define H939_ER14 0x907c34a3u
#define H939_WL17 0x3b283423u
#define V86_CAP_S3_KP 2804227u
#define V86_CAP_F10_HIT 69626u
#define V86_CAP_S18_CHK 8922u
#define V10_CAP_S18_CHK_COUNTER_ID 1u
#define V86_CAP_G1 32u
#define V10_TARGET_COMPRESSIONS (2u*V86_CAP_G1)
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
#define LFSR5_L_F10PRE 31u
#define LFSR5_HI_F10PRE 295000u
#define LFSR5_L_S3LANE 15u
#define LFSR5_HI_S3LANE 590000u
#define LFSR5_L_S3MASK_LO 15u
#define LFSR5_HI_S3MASK_LO 1020000u
#define LFSR5_L_S3MASK 31u
#define LFSR5_HI_S3MASK 2040000u
#endif
#if V10_CORE_CONFIG_VERIFIED != 1u
#error "core config verified"
#endif
#if V86_CAP_G1 < 32u
#error "V86_CAP_G1 >= 32 safety floor"
#endif
#if V10_TARGET_COMPRESSIONS != (2u * V86_CAP_G1)
#error "TARGET_COMPRESSIONS == 2*V86_CAP_G1"
#endif
#if V10_CAP_S18_CHK_COUNTER_ID != 1u
#error "S18_CHK maps strictly to s17_hits"
#endif
#if (V86_S18_E_VAL & ~V86_S18_E_MASK) != 0u
#error "E_VAL subset of E_MASK"
#endif
#if (V86_S18_A_VAL & ~V86_S18_A_MASK) != 0u
#error "A_VAL subset of A_MASK"
#endif
#if V86_ADVICE_BYTES != 240u
#error "240 B advice tape"
#endif
typedef uint8_t u1;typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef uint64_t u128_v __attribute__((vector_size(16)));typedef uint64_t u256_v __attribute__((vector_size(32)));typedef union{u128_v v;struct{u64 w0,w1;};}u128_t;typedef union{u256_v v;struct{u64 w0,w1,w2,w3;};}u256_t;typedef struct{u16 lo;u8 hi;}u24_t;typedef struct{u32 lo;u16 hi;}u48_t;
#define _BB(X,K) ((u1)(((X)>>(K))&1))
#define Eb static inline __attribute__((always_inline))
#define _AI Eb
#define Cu static __attribute__((noinline))
#define De static __attribute__((noinline,cold))
#define D4 __attribute__((noinline))
#define V86_NOT_FOUND 0
#define V86_FOUND 1
#define V86_CAP_ABORT 3
extern void independent_uniform_random256(u256_t*out);typedef struct{u64 cvs_run,s1_slow,s1_pushes,flushes_h7,fl_h7_0,fl_h7_1,fl_h7_2;u64 s15_bm_checks,ru4_s2_checks,d19_hits,f9_hits,claws;u64 fin23_hits,fin25_hits,fin29_hits,s2y_lanes,f10_pre_hits;u64 r17_nc_hits,r17_r18_hits,r17_fb_hits;u64 s3_kp_calls,s3_lane_trips,s3_mask_lo_evals,s3_mask_evals;u64 f10_hits,s17_hits,s18_ok_hits,g1_hits,cap_aborts,pb_odd_s3kp,pb_even_s3kp,pb_odd_f10,pb_even_f10,pb_odd_s17,pb_even_s17,pb_odd_f10pre,pb_even_f10pre;u64 r7_hits,r8_hits,r10_hits,r10b_hits;}v86_stats_t;void v86_startup_init(void);int v86_run_online_window(void);int v86_find_sha256_r39_collision(uint8_t G8[128],uint8_t G7[128]);_AI u1 not1(u1 a){return(u1)((a^1)&1);}_AI u1 x1(u1 a,u1 b){return(u1)((a^b)&1);}_AI u1 a1(u1 a,u1 b){return(u1)((a&b)&1);}_AI u1 o1(u1 a,u1 b){return(u1)((a|b)&1);}_AI u1 select1(u1 s,u1 a,u1 b){return s?a:b;}_AI u8 add8(u8 a,u8 b){return(u8)(a+b);}_AI u8 sub8(u8 a,u8 b){return(u8)(a-b);}_AI u8 x8(u8 a,u8 b){return(u8)(a^b);}_AI u8 xn8(u8 a,u8 b){return(u8)(~(a^b));}_AI u8 a8(u8 a,u8 b){return(u8)(a&b);}_AI u8 o8(u8 a,u8 b){return(u8)(a|b);}_AI u8 n8(u8 a){return(u8)(~a);}_AI u8 b8(u1 OR){return(u8)(0u-(u8)(OR&1));}_AI u8 select8(u1 s,u8 a,u8 b){return s?a:b;}_AI u16 add16(u16 a,u16 b){return(u16)(a+b);}_AI u16 sub16(u16 a,u16 b){return(u16)(a-b);}_AI u16 x16(u16 a,u16 b){return(u16)(a^b);}_AI u16 xn16(u16 a,u16 b){return(u16)(~(a^b));}_AI u16 a16(u16 a,u16 b){return(u16)(a&b);}_AI u16 o16(u16 a,u16 b){return(u16)(a|b);}_AI u16 n16(u16 a){return(u16)(~a);}_AI u16 b16(u1 OR){return(u16)(0u-(u16)(OR&1));}_AI u16 select16(u1 s,u16 a,u16 b){return s?a:b;}_AI u32 add32(u32 a,u32 b){return a+b;}_AI u32 sub32(u32 a,u32 b){return a-b;}_AI u32 x32(u32 a,u32 b){return a^b;}_AI u32 xn32(u32 a,u32 b){return~(a^b);}_AI u32 a32(u32 a,u32 b){return a&b;}_AI u32 o32(u32 a,u32 b){return a|b;}_AI u32 n32(u32 a){return~a;}_AI u32 select32(u1 s,u32 a,u32 b){return s?a:b;}_AI u64 add64(u64 a,u64 b){return a+b;}_AI u64 sub64(u64 a,u64 b){return a-b;}_AI u64 x64(u64 a,u64 b){return a^b;}_AI u64 xn64(u64 a,u64 b){return~(a^b);}_AI u64 a64(u64 a,u64 b){return a&b;}_AI u64 o64(u64 a,u64 b){return a|b;}_AI u64 n64(u64 a){return~a;}_AI u64 b64(u1 OR){return 0ULL-(u64)(OR&1);}_AI u64 select64(u1 s,u64 a,u64 b){return s?a:b;}_AI u1 nz8_u1(u8 x){return o1(o1(o1((u1)(x&1),_BB(x,1)),o1(_BB(x,2),_BB(x,3))),o1(o1(_BB(x,4),_BB(x,5)),o1(_BB(x,6),_BB(x,7))));}_AI u1 nz16_u1(u16 x){return nz8_u1(o8((u8)x,(u8)(x>>8)));}_AI u1 nz32_u1(u32 x){return nz16_u1(o16((u16)x,(u16)(x>>16)));}_AI u1 nz64_u1(u64 x){return nz32_u1(o32((u32)x,(u32)(x>>32)));}_AI u8 EM(u8 n){u1 b0=(u1)(n&1),b1=_BB(n,1),b2=_BB(n,2),b3=_BB(n,3);u1 b4=_BB(n,4),b5=_BB(n,5),b6=_BB(n,6);u1 q1=b0,q2=o1(q1,b1),q3=o1(q2,b2),q4=o1(q3,b3),q5=o1(q4,b4),q6=o1(q5,b5),q7=o1(q6,b6);u1 r2=not1(q4);u1 r1=o1(a1(not1(q2),q4),not1(q6));u1 r0=o1(o1(a1(not1(q1),b1),a1(not1(q3),b3)),o1(a1(not1(q5),b5),not1(q7)));return(u8)((u8)r0|((u8)r1<<1)|((u8)r2<<2));}_AI u64 pk2(u32 lo,u32 hi){return(u64)lo|((u64)hi<<32);}_AI u16 E0(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10){return(u16)(((u16)b0<<0)|((u16)b1<<1)|((u16)b2<<2)|((u16)b3<<3)|((u16)b4<<4)|((u16)b5<<5)|((u16)b6<<6)|((u16)b7<<7)|((u16)b8<<8)|((u16)b9<<9)|((u16)b10<<10));}_AI u32 CA(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){return((u32)b0<<0)|((u32)b1<<1)|((u32)b2<<2)|((u32)b3<<3)|((u32)b4<<4)|((u32)b5<<5)|((u32)b6<<6)|((u32)b7<<7)|((u32)b8<<8)|((u32)b9<<9)|((u32)b10<<10)|((u32)b11<<11)|((u32)b12<<12)|((u32)b13<<13)|((u32)b14<<14)|((u32)b15<<15)|((u32)b16<<16)|((u32)b17<<17)|((u32)b18<<18)|((u32)b19<<19)|((u32)b20<<20)|((u32)b21<<21)|((u32)b22<<22)|((u32)b23<<23)|((u32)b24<<24)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30)|((u32)b31<<31);}_AI u256_t u256_mk4(u64 a,u64 b,u64 c,u64 d){u256_t r;r.v=(u256_v){a,b,c,d};return r;}_AI u256_t u256_zero(void){return u256_mk4(0ULL,0ULL,0ULL,0ULL);}_AI u256_t u256_xor(u256_t a,u256_t b){return u256_mk4(x64(a.w0,b.w0),x64(a.w1,b.w1),x64(a.w2,b.w2),x64(a.w3,b.w3));}_AI u1 u256_nz(u256_t v){return nz64_u1(o64(o64(v.w0,v.w1),o64(v.w2,v.w3)));}_AI u256_t add256(u256_t a,u64 imm){u64 s0=add64(a.w0,imm),c0=(u64)(s0<a.w0);u64 s1=add64(a.w1,c0),c1=(u64)(s1<a.w1);u64 s2=add64(a.w2,c1),c2=(u64)(s2<a.w2);u64 s3=add64(a.w3,c2);return u256_mk4(s0,s1,s2,s3);}_AI u1 uorder256_lt(u256_t a,u256_t b){u1 n3=(u1)(a.w3!=b.w3),l3=(u1)(a.w3<b.w3);u1 n2=(u1)(a.w2!=b.w2),l2=(u1)(a.w2<b.w2);u1 n1=(u1)(a.w1!=b.w1),l1=(u1)(a.w1<b.w1);u1 l0=(u1)(a.w0<b.w0);return select1(n3,l3,select1(n2,l2,select1(n1,l1,l0)));}_AI u32 _di_add17(u32 x){u1 c=_BB(x,17),b17=not1(c);u1 t18=_BB(x,18),b18=x1(t18,c);c=a1(t18,c);u1 t19=_BB(x,19),b19=x1(t19,c);c=a1(t19,c);u1 t20=_BB(x,20),b20=x1(t20,c);c=a1(t20,c);u1 t21=_BB(x,21),b21=x1(t21,c);c=a1(t21,c);u1 t22=_BB(x,22),b22=x1(t22,c);c=a1(t22,c);u1 t23=_BB(x,23),b23=x1(t23,c);c=a1(t23,c);u1 t24=_BB(x,24),b24=x1(t24,c);c=a1(t24,c);u1 t25=_BB(x,25),b25=x1(t25,c);c=a1(t25,c);u1 t26=_BB(x,26),b26=x1(t26,c);c=a1(t26,c);u1 t27=_BB(x,27),b27=x1(t27,c);c=a1(t27,c);u1 t28=_BB(x,28),b28=x1(t28,c);c=a1(t28,c);u1 t29=_BB(x,29),b29=x1(t29,c);c=a1(t29,c);u1 b30=x1(_BB(x,30),c);return (x&0x1ffffu)|((u32)b17<<17)|((u32)b18<<18)|((u32)b19<<19)|((u32)b20<<20)|((u32)b21<<21)|((u32)b22<<22)|((u32)b23<<23)|((u32)b24<<24)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30);}_AI u32 _di_add23(u32 x){u1 c=_BB(x,23),b23=Z0(c);u1 t24=_BB(x,24),b24=x1(t24,c);c=a1(t24,c);u1 t25=_BB(x,25),b25=x1(t25,c);c=a1(t25,c);u1 t26=_BB(x,26),b26=x1(t26,c);c=a1(t26,c);u1 t27=_BB(x,27),b27=x1(t27,c);c=a1(t27,c);u1 t28=_BB(x,28),b28=x1(t28,c);c=a1(t28,c);u1 t29=_BB(x,29),b29=x1(t29,c);c=a1(t29,c);u1 b30=x1(_BB(x,30),c);return (x&0x7fffffu)|((u32)b23<<23)|((u32)b24<<24)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30);}_AI u32 _di_sub25(u32 x){u1 c=_BB(x,25),b25=Z0(c);u1 t26=_BB(x,26),b26=Z0(x1(t26,c));c=o1(t26,c);u1 t27=_BB(x,27),b27=Z0(x1(t27,c));c=o1(t27,c);u1 t28=_BB(x,28),b28=Z0(x1(t28,c));c=o1(t28,c);u1 t29=_BB(x,29),b29=Z0(x1(t29,c));c=o1(t29,c);u1 b30=Z0(x1(_BB(x,30),c));return (x&0x1ffffffu)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30);}_AI u32 _di_sub70(u32 x){u1 c=_BB(x,28),b28=Z0(c);u1 t29=_BB(x,29),b29=x1(t29,c);c=a1(t29,c);u1 b30=x1(_BB(x,30),c);return (x&0xfffffffu)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30);}_AI u32 _sub_p2_17(u32 x){u1 c=_BB(x,17),b17=Z0(c);u1 t18=_BB(x,18),b18=Z0(x1(t18,c));c=o1(t18,c);u1 t19=_BB(x,19),b19=Z0(x1(t19,c));c=o1(t19,c);u1 t20=_BB(x,20),b20=Z0(x1(t20,c));c=o1(t20,c);u1 t21=_BB(x,21),b21=Z0(x1(t21,c));c=o1(t21,c);u1 t22=_BB(x,22),b22=Z0(x1(t22,c));c=o1(t22,c);u1 t23=_BB(x,23),b23=Z0(x1(t23,c));c=o1(t23,c);u1 t24=_BB(x,24),b24=Z0(x1(t24,c));c=o1(t24,c);u1 t25=_BB(x,25),b25=Z0(x1(t25,c));c=o1(t25,c);u1 t26=_BB(x,26),b26=Z0(x1(t26,c));c=o1(t26,c);u1 t27=_BB(x,27),b27=Z0(x1(t27,c));c=o1(t27,c);u1 t28=_BB(x,28),b28=Z0(x1(t28,c));c=o1(t28,c);u1 t29=_BB(x,29),b29=Z0(x1(t29,c));c=o1(t29,c);u1 t30=_BB(x,30),b30=Z0(x1(t30,c));c=o1(t30,c);u1 b31=Z0(x1(_BB(x,31),c));return (x&0x1ffffu)|((u32)b17<<17)|((u32)b18<<18)|((u32)b19<<19)|((u32)b20<<20)|((u32)b21<<21)|((u32)b22<<22)|((u32)b23<<23)|((u32)b24<<24)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30)|((u32)b31<<31);}
#undef _J0
#undef _J1
#define _J0(I) u1 t##I=(u1)((x>>I)&1),b##I=x1(t##I,c);c=a1(t##I,c);
#define _J1(I) u1 t##I=(u1)((x>>I)&1),b##I=Z0(x1(t##I,c));c=o1(t##I,c);
_AI u32 _sub_k27(u32 x){u1 c=_BB(x,0),b0=Z0(c);_J1(1)_J0(2)_J0(3)_J1(4)_J1(5)_J0(6)_J0(7)_J0(8)_J0(9)_J1(10)_J0(11)_J0(12)_J0(13)_J0(14)_J0(15)_J1(16)_J1(17)_J1(18)_J1(19)_J1(20)_J1(21)_J0(22)_J0(23)_J0(24)_J1(25)_J0(26)_J1(27)_J0(28)_J0(29)_J1(30)u1 b31=x1(_BB(x,31),c);return ((u32)b0<<0)|((u32)b1<<1)|((u32)b2<<2)|((u32)b3<<3)|((u32)b4<<4)|((u32)b5<<5)|((u32)b6<<6)|((u32)b7<<7)|((u32)b8<<8)|((u32)b9<<9)|((u32)b10<<10)|((u32)b11<<11)|((u32)b12<<12)|((u32)b13<<13)|((u32)b14<<14)|((u32)b15<<15)|((u32)b16<<16)|((u32)b17<<17)|((u32)b18<<18)|((u32)b19<<19)|((u32)b20<<20)|((u32)b21<<21)|((u32)b22<<22)|((u32)b23<<23)|((u32)b24<<24)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30)|((u32)b31<<31);}
#undef _J0
#undef _J1
#define _J0(I) u1 t##I=(u1)((x>>I)&1),b##I=x1(t##I,c);c=a1(t##I,c);
#define _J1(I) u1 t##I=(u1)((x>>I)&1),b##I=Z0(x1(t##I,c));c=o1(t##I,c);
_AI u32 _add_f77f(u32 x){u1 c=_BB(x,1),b1=Z0(c);_J1(2)_J1(3)_J0(4)_J1(5)_J1(6)_J1(7)_J1(8)_J1(9)_J0(10)_J1(11)_J1(12)_J1(13)_J1(14)_J1(15)_J1(16)_J1(17)_J1(18)_J1(19)_J1(20)_J1(21)_J1(22)_J0(23)_J1(24)_J1(25)_J1(26)_J0(27)_J1(28)_J1(29)_J1(30)u1 b31=Z0(x1(_BB(x,31),c));return (x&0x1u)|((u32)b1<<1)|((u32)b2<<2)|((u32)b3<<3)|((u32)b4<<4)|((u32)b5<<5)|((u32)b6<<6)|((u32)b7<<7)|((u32)b8<<8)|((u32)b9<<9)|((u32)b10<<10)|((u32)b11<<11)|((u32)b12<<12)|((u32)b13<<13)|((u32)b14<<14)|((u32)b15<<15)|((u32)b16<<16)|((u32)b17<<17)|((u32)b18<<18)|((u32)b19<<19)|((u32)b20<<20)|((u32)b21<<21)|((u32)b22<<22)|((u32)b23<<23)|((u32)b24<<24)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30)|((u32)b31<<31);}_AI u32 C9(u32 x){return x32(x32(((x>>2u)|(x<<30u)),((x>>13u)|(x<<19u))),((x>>22u)|(x<<10u)));}_AI u32 CP(u32 x){return x32(x32(((x>>6u)|(x<<26u)),((x>>11u)|(x<<21u))),((x>>25u)|(x<<7u)));}_AI u32 C4(u32 x){return x32(x32(((x>>7u)|(x<<25u)),((x>>18u)|(x<<14u))),(x>>3u));}_AI u32 C8(u32 x){return x32(x32(((x>>17u)|(x<<15u)),((x>>19u)|(x<<13u))),(x>>10u));}_AI u32 Ct(u32 e,u32 f,u32 g){return x32(g,a32(e,x32(f,g)));}_AI u32 CG(u32 a,u32 b,u32 c){return x32(b,a32(x32(a,b),x32(b,c)));}_AI u1 Fw(u32 w){u1 b31=_BB(w,31);return a1(Z0(x1(x1(_BB(w,20),_BB(w,16)),b31)),a1(Z0(x1(x1(_BB(w,10),_BB(w,27)),b31)),Z0(x1(x1(_BB(w,3),_BB(w,14)),b31))));}_AI u1 Fy(u32 w){return(u1)(Z2(C4(Z1(w,V86_DW9)),C4(w))==V86_F9_TGT);}u64 V86_ADV_MEM64[24]=V86_ADV_MEM64_INIT;static const u32 pp[H941_N_OCT]={0xf77ffbeeu,0xf77ffbf2u,0xf77ffbfeu,0xf77ffc02u,0xf77ffc0eu,0xf7800bf6u,0xf7800bfau,0xf7800c06u,0xf7800c0au,0xf7fffbf0u,0xf7fffbf4u,0xf7fffc00u,0xf7fffc04u,0xf8000becu,0xf8000bf8u,0xf8000bfcu,0xf8000c08u,0xf8000c0cu};static u32 H939_S1_EL17_0,H939_CH_EL17_0,H939_CUR_DELTA;static u8 pO,H939_ADV_OK;static u1 Lw,Lv;static const u256_t DA={.v={0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL}};static const u256_t EU={.v={H930_G_WIN_LO,0ULL,0ULL,0ULL}};static u32 Ly,Lx,Jz,JZ,C_E6_BASE,M1,IT,IU,C_KP_BASE;static u32 M2,IS,HR,F2,F3;static u64 NL64_0,NL64_1,NL64_2,NL64_3,NL64_4,NL64_5;static u64 S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;typedef struct{u32 lo;u8 hi;u8 v;}lane41_t;typedef struct{lane41_t p0,p1,p2,p3;}blk41x4_t;static u1 FX,CR;static u32 Dt,Ef,EN;static u8 DD;static u1 Dk,Fi;static u32 EP,EL,Fg;static u32 Ht,Hv;static u32 NG,MY,MZ;static u8 C7;typedef struct{u256_t b0_lo,b0_hi_base;u32 a14,a13,a12,e14,e13;u32 e15_base,a15_base,dab14,def14;u32 hk16,hk17,hk18,k20_w20;u32 w14,w16,w18,w20;u32 w17_base,w19_base,w21_base,w22_base,w23_base;u32 c24,c25,c26,c27,c28,c29;u32 s0_w16,s0_w18,s0_w20;}Et;static Et Co;typedef struct{u32 cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9;u1 done;}cv_slot_t;typedef struct{u32 cv3,cv6,cv7;}cv_b0_t;_AI u32 h941_da_o_at(u8 i){if(_BB(i,4u)){if(!((u1)(i&1))){return pp[16];}else{return pp[17];}}else{if(!(_BB(i,3u))){if(!(_BB(i,2u))){if(!(_BB(i,1u))){if(!(_BB(i,0u))){return pp[0];}else{return pp[1];}}else{if(!(_BB(i,0u))){return pp[2];}else{return pp[3];}}}else{if(!(_BB(i,1u))){if(!(_BB(i,0u))){return pp[4];}else{return pp[5];}}else{if(!(_BB(i,0u))){return pp[6];}else{return pp[7];}}}}else{if(!(_BB(i,2u))){if(!(_BB(i,1u))){if(!(_BB(i,0u))){return pp[8];}else{return pp[9];}}else{if(!(_BB(i,0u))){return pp[10];}else{return pp[11];}}}else{if(!(_BB(i,1u))){if(!(_BB(i,0u))){return pp[12];}else{return pp[13];}}else{if(!(_BB(i,0u))){return pp[14];}else{return pp[15];}}}}}}
#define _F10(T,P,I) T P##I##0,P##I##1,P##I##2,P##I##3,P##I##4,P##I##5,P##I##6,P##I##7,P##I##8,P##I##9;
#define _F100(T,P) _F10(T,P,1)_F10(T,P,2)_F10(T,P,3)_F10(T,P,4)_F10(T,P,5)_F10(T,P,6)_F10(T,P,7)_F10(T,P,8)_F10(T,P,9)
#define _F16(T,P,H) _F10(T,P,H)T P##H##0,P##H##1;
#define _F256_BODY(T,P) T P##0,P##1,P##2,P##3,P##4,P##5,P##6,P##7,P##8,P##9;_F100(T,P)_F10(T,P,10)_F10(T,P,11)_F10(T,P,12)_F10(T,P,13)_F10(T,P,14)_F10(T,P,15)_F10(T,P,16)_F10(T,P,17)_F10(T,P,18)_F10(T,P,19)_F10(T,P,20)_F10(T,P,21)_F10(T,P,22)_F10(T,P,23)_F10(T,P,24)T P##250,P##251,P##252,P##253,P##254,P##255;
static cv_slot_t EF;static cv_b0_t Dx;
#undef _F16
#undef _F100
#undef _F10
#undef _F256_BODY
static u32 Hp,Ih;static u32 Dc;static u1 DC;static u256_t OUTBUF_0,OUTBUF_1,OUTBUF_2,OUTBUF_3,OUTBUF_4,OUTBUF_5,OUTBUF_6,OUTBUF_7;static u1 Db;static u32 CNT_S1_SLW,CNT_FL_H7_0,CNT_FL_H7_1,CNT_FL_H7_2,CNT_F10_HIT,CNT_S18_CHK,CNT_G1;
#define CB(NM) static u1 REM_##NM##_L0,REM_##NM##_L1,REM_##NM##_L2,REM_##NM##_L3,REM_##NM##_L4
#define Df(NM) static u1 REM_##NM##_L0,REM_##NM##_L1,REM_##NM##_L2,REM_##NM##_L3,REM_##NM##_L4,REM_##NM##_L5
CB(PUSH);Df(BM);Df(RU4S2);CB(D19);CB(F9);CB(CLAW);CB(F10PRE);CB(S3LANE);CB(S3MASK_LO);CB(S3MASK);static u32 REM_PUSH_HI,REM_BM_HI,REM_RU4S2_HI,REM_D19_HI,REM_F9_HI,REM_CLAW_HI;static u32 REM_F10PRE_HI,REM_S3LANE_HI,REM_S3MASK_LO_HI,REM_S3MASK_HI;
#define _ERB(V,B) {u1 _b=V;V=Z0(_b);if(!_b){B}}
#define _NC static __attribute__((noinline,cold))
#define _NCU static __attribute__((noinline,cold,unused))
#define _B22 u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21
#define _B23 _B22,b22
#define _B24 _B23,b23
#define _B25 _B24,b24
#define _F44(M,N,K) M(N,K,0)M(N,K,1)M(N,K,2)M(N,K,3)M(N,K,4)M(N,K,5)M(N,K,6)M(N,K,7)M(N,K,8)M(N,K,9)M(N,K,10)M(N,K,11)M(N,K,12)M(N,K,13)M(N,K,14)M(N,K,15)M(N,K,16)M(N,K,17)M(N,K,18)M(N,K,19)M(N,K,20)M(N,K,21)M(N,K,22)M(N,K,23)M(N,K,24)M(N,K,25)M(N,K,26)M(N,K,27)M(N,K,28)M(N,K,29)M(N,K,30)M(N,K,31)M(N,K,32)M(N,K,33)M(N,K,34)M(N,K,35)M(N,K,36)M(N,K,37)M(N,K,38)M(N,K,39)M(N,K,40)M(N,K,41)M(N,K,42)M(N,K,43)
#define _ER2(A,B,X) _ERB(A,_ERB(B,X))
#define _ER4(A,B,C,D,X) _ER2(A,B,_ER2(C,D,X))
#ifdef S2_EMP_AUDIT
static u64 AUD_S2_DTC_R1,AUD_S2_DTC_J1,AUD_S2_DOKL_R1,AUD_S2_DOKL_J1,AUD_S2_FIN,AUD_S2_O19,AUD_S2_O24;
static u64 AUD_S2_A28_R0,AUD_S2_A28_R1,AUD_S2_A28_J0,AUD_S2_A28_J1;
static u64 AUD_F10_R0,AUD_F10_R1,AUD_F10_J0,AUD_F10_J1,AUD_S2_KPR,AUD_S3_KP,AUD_S3LANE,AUD_S3MASK_LO,AUD_S3MASK,AUD_S3_22P;
#define _AUD_INC(X) (++AUD_##X);
#else
#define _AUD_INC(X)
#endif
static u32 S2_C3,S2_NF;
static struct{_B26;}ER_S3MASK;static struct{_B25;}ER_S3MASK_LO;static struct{_B24;}ER_S3LANE;static struct{_B22;}ER_F10_R0;static struct{_B22;}ER_F10_R1;static struct{_B22;}ER_F10_J0;static struct{_B22;}ER_F10_J1;static struct{_B22;}ER_S2_KPR;static struct{_B25;}ER_BM;static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16;}ER_S3_KP;static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18;}ER_S3_22P;
_NC u1 _erh_S3MASK(void){_ER4(ER_S3MASK.b14,ER_S3MASK.b15,ER_S3MASK.b16,ER_S3MASK.b17,_ER4(ER_S3MASK.b18,ER_S3MASK.b19,ER_S3MASK.b20,ER_S3MASK.b21,_ER4(ER_S3MASK.b22,ER_S3MASK.b23,ER_S3MASK.b24,ER_S3MASK.b25,_Z9 )))_Z8}
_NC u1 _erh_S3MASK_LO(void){_ER4(ER_S3MASK_LO.b14,ER_S3MASK_LO.b15,ER_S3MASK_LO.b16,ER_S3MASK_LO.b17,_ER4(ER_S3MASK_LO.b18,ER_S3MASK_LO.b19,ER_S3MASK_LO.b20,ER_S3MASK_LO.b21,_ER2(ER_S3MASK_LO.b22,ER_S3MASK_LO.b23,_ERB(ER_S3MASK_LO.b24,_Z9 ))))_Z8}
_NC u1 _erh_S3LANE(void){_ER4(ER_S3LANE.b10,ER_S3LANE.b11,ER_S3LANE.b12,ER_S3LANE.b13,_ER4(ER_S3LANE.b14,ER_S3LANE.b15,ER_S3LANE.b16,ER_S3LANE.b17,_ER4(ER_S3LANE.b18,ER_S3LANE.b19,ER_S3LANE.b20,ER_S3LANE.b21,_ER2(ER_S3LANE.b22,ER_S3LANE.b23,_Z9 ))))_Z8}
_NC u1 _erh_F10_R0(void){_ER4(ER_F10_R0.b14,ER_F10_R0.b15,ER_F10_R0.b16,ER_F10_R0.b17,_ER4(ER_F10_R0.b18,ER_F10_R0.b19,ER_F10_R0.b20,ER_F10_R0.b21,_Z9 ))_Z8}
_NC u1 _erh_F10_R1(void){_ER4(ER_F10_R1.b14,ER_F10_R1.b15,ER_F10_R1.b16,ER_F10_R1.b17,_ER4(ER_F10_R1.b18,ER_F10_R1.b19,ER_F10_R1.b20,ER_F10_R1.b21,_Z9 ))_Z8}
_NC u1 _erh_F10_J0(void){_ER4(ER_F10_J0.b14,ER_F10_J0.b15,ER_F10_J0.b16,ER_F10_J0.b17,_ER4(ER_F10_J0.b18,ER_F10_J0.b19,ER_F10_J0.b20,ER_F10_J0.b21,_Z9 ))_Z8}
_NC u1 _erh_F10_J1(void){_ER4(ER_F10_J1.b14,ER_F10_J1.b15,ER_F10_J1.b16,ER_F10_J1.b17,_ER4(ER_F10_J1.b18,ER_F10_J1.b19,ER_F10_J1.b20,ER_F10_J1.b21,_Z9 ))_Z8}
_NC u1 _erh_S2_KPR(void){_ER4(ER_S2_KPR.b14,ER_S2_KPR.b15,ER_S2_KPR.b16,ER_S2_KPR.b17,_ER4(ER_S2_KPR.b18,ER_S2_KPR.b19,ER_S2_KPR.b20,ER_S2_KPR.b21,_Z9 ))_Z8}
_NC u1 _erh_S3_KP(void){_ER2(ER_S3_KP.b14,ER_S3_KP.b15,_ERB(ER_S3_KP.b16,_Z9 ))_Z8}
_NC u1 _erh_BM(void){_ER4(ER_BM.b14,ER_BM.b15,ER_BM.b16,ER_BM.b17,_ER4(ER_BM.b18,ER_BM.b19,ER_BM.b20,ER_BM.b21,_ER2(ER_BM.b22,ER_BM.b23,_ERB(ER_BM.b24,_Z9 ))))_Z8}
#define _ERC_S3MASK(A) do{_AUD_INC(S3MASK)_ER4(ER_S3MASK.b0,ER_S3MASK.b1,ER_S3MASK.b2,ER_S3MASK.b3,_ER4(ER_S3MASK.b4,ER_S3MASK.b5,ER_S3MASK.b6,ER_S3MASK.b7,_ER4(ER_S3MASK.b8,ER_S3MASK.b9,ER_S3MASK.b10,ER_S3MASK.b11,_ER2(ER_S3MASK.b12,ER_S3MASK.b13,if(_erh_S3MASK()){A;}))))}while(0)
#define _ERC_S3MASK_LO(A) do{_AUD_INC(S3MASK_LO)_ER4(ER_S3MASK_LO.b0,ER_S3MASK_LO.b1,ER_S3MASK_LO.b2,ER_S3MASK_LO.b3,_ER4(ER_S3MASK_LO.b4,ER_S3MASK_LO.b5,ER_S3MASK_LO.b6,ER_S3MASK_LO.b7,_ER4(ER_S3MASK_LO.b8,ER_S3MASK_LO.b9,ER_S3MASK_LO.b10,ER_S3MASK_LO.b11,_ER2(ER_S3MASK_LO.b12,ER_S3MASK_LO.b13,if(_erh_S3MASK_LO()){A;}))))}while(0)
#define _ERC_S3LANE(A) do{_AUD_INC(S3LANE)_ER4(ER_S3LANE.b0,ER_S3LANE.b1,ER_S3LANE.b2,ER_S3LANE.b3,_ER4(ER_S3LANE.b4,ER_S3LANE.b5,ER_S3LANE.b6,ER_S3LANE.b7,_ER2(ER_S3LANE.b8,ER_S3LANE.b9,if(_erh_S3LANE()){A;})))}while(0)

#define _ERC_S2_KPR(A) do{_AUD_INC(S2_KPR)_ER4(ER_S2_KPR.b0,ER_S2_KPR.b1,ER_S2_KPR.b2,ER_S2_KPR.b3,_ER4(ER_S2_KPR.b4,ER_S2_KPR.b5,ER_S2_KPR.b6,ER_S2_KPR.b7,_ER4(ER_S2_KPR.b8,ER_S2_KPR.b9,ER_S2_KPR.b10,ER_S2_KPR.b11,_ER2(ER_S2_KPR.b12,ER_S2_KPR.b13,if(_erh_S2_KPR()){A;}))))}while(0)
#define _ERC_S3_KP(A) do{_AUD_INC(S3_KP)_ER4(ER_S3_KP.b0,ER_S3_KP.b1,ER_S3_KP.b2,ER_S3_KP.b3,_ER4(ER_S3_KP.b4,ER_S3_KP.b5,ER_S3_KP.b6,ER_S3_KP.b7,_ER4(ER_S3_KP.b8,ER_S3_KP.b9,ER_S3_KP.b10,ER_S3_KP.b11,_ER2(ER_S3_KP.b12,ER_S3_KP.b13,if(_erh_S3_KP()){A;}))))}while(0)
static struct{_B23;}ER_FL_H7;
static struct{_B22;}ER_S2_DTC_R1;
static struct{_B22;}ER_S2_DTC_J1;
static struct{_B26,b26,b27,b28,b29;}ER_S2_DOKL_R1;
static struct{_B26,b26,b27,b28;}ER_S2_DOKL_J1;
static struct{_B26,b26,b27;}ER_S2_FIN;
static struct{_B26,b26,b27,b28,b29;}ER_S2_O19;
static struct{_B26,b26,b27;}ER_S2_O24;
static struct{_B25;}ER_S2_A28_R0;
static struct{_B25;}ER_S2_A28_R1;
static struct{_B24;}ER_S2_A28_J0;
static struct{_B24;}ER_S2_A28_J1;
#define _EB15(X) _ERB(X.b8,_ERB(X.b9,_ERB(X.b10,_ERB(X.b11,_ERB(X.b12,_ERB(X.b13,_ERB(X.b14,_ERB(X.b15,_ERB(X.b16,_ERB(X.b17,_ERB(X.b18,_ERB(X.b19,_ERB(X.b20,_ERB(X.b21,_ERB(X.b22,_Z9 )))))))))))))))
_NC u1 _erh_FL_H7(void){_EB15(ER_FL_H7)_Z8}
#define _ERC_FL_H7(A) do{_ERB(ER_FL_H7.b0,_ERB(ER_FL_H7.b1,_ERB(ER_FL_H7.b2,_ERB(ER_FL_H7.b3,_ERB(ER_FL_H7.b4,_ERB(ER_FL_H7.b5,_ERB(ER_FL_H7.b6,_ERB(ER_FL_H7.b7,if(_erh_FL_H7()){A;}))))))))}while(0)
_NC u1 _erh_S2_DTC_R1(void){_ER4(ER_S2_DTC_R1.b14,ER_S2_DTC_R1.b15,ER_S2_DTC_R1.b16,ER_S2_DTC_R1.b17,_ER4(ER_S2_DTC_R1.b18,ER_S2_DTC_R1.b19,ER_S2_DTC_R1.b20,ER_S2_DTC_R1.b21,_Z9 ))_Z8}
_NC u1 _erh_S2_DTC_J1(void){_ER4(ER_S2_DTC_J1.b14,ER_S2_DTC_J1.b15,ER_S2_DTC_J1.b16,ER_S2_DTC_J1.b17,_ER4(ER_S2_DTC_J1.b18,ER_S2_DTC_J1.b19,ER_S2_DTC_J1.b20,ER_S2_DTC_J1.b21,_Z9 ))_Z8}
_NC u1 _erh_S2_DOKL_R1(void){_ER4(ER_S2_DOKL_R1.b14,ER_S2_DOKL_R1.b15,ER_S2_DOKL_R1.b16,ER_S2_DOKL_R1.b17,_ER4(ER_S2_DOKL_R1.b18,ER_S2_DOKL_R1.b19,ER_S2_DOKL_R1.b20,ER_S2_DOKL_R1.b21,_ER4(ER_S2_DOKL_R1.b22,ER_S2_DOKL_R1.b23,ER_S2_DOKL_R1.b24,ER_S2_DOKL_R1.b25,_ER4(ER_S2_DOKL_R1.b26,ER_S2_DOKL_R1.b27,ER_S2_DOKL_R1.b28,ER_S2_DOKL_R1.b29,_Z9 ))))_Z8}
_NC u1 _erh_S2_DOKL_J1(void){_ER4(ER_S2_DOKL_J1.b14,ER_S2_DOKL_J1.b15,ER_S2_DOKL_J1.b16,ER_S2_DOKL_J1.b17,_ER4(ER_S2_DOKL_J1.b18,ER_S2_DOKL_J1.b19,ER_S2_DOKL_J1.b20,ER_S2_DOKL_J1.b21,_ER4(ER_S2_DOKL_J1.b22,ER_S2_DOKL_J1.b23,ER_S2_DOKL_J1.b24,ER_S2_DOKL_J1.b25,_ER2(ER_S2_DOKL_J1.b26,ER_S2_DOKL_J1.b27,_ERB(ER_S2_DOKL_J1.b28,_Z9 )))))_Z8}
_NC u1 _erh_S2_FIN(void){_ER4(ER_S2_FIN.b14,ER_S2_FIN.b15,ER_S2_FIN.b16,ER_S2_FIN.b17,_ER4(ER_S2_FIN.b18,ER_S2_FIN.b19,ER_S2_FIN.b20,ER_S2_FIN.b21,_ER4(ER_S2_FIN.b22,ER_S2_FIN.b23,ER_S2_FIN.b24,ER_S2_FIN.b25,_ER2(ER_S2_FIN.b26,ER_S2_FIN.b27,_Z9 ))))_Z8}
_NC u1 _erh_S2_O19(void){_ER4(ER_S2_O19.b14,ER_S2_O19.b15,ER_S2_O19.b16,ER_S2_O19.b17,_ER4(ER_S2_O19.b18,ER_S2_O19.b19,ER_S2_O19.b20,ER_S2_O19.b21,_ER4(ER_S2_O19.b22,ER_S2_O19.b23,ER_S2_O19.b24,ER_S2_O19.b25,_ER4(ER_S2_O19.b26,ER_S2_O19.b27,ER_S2_O19.b28,ER_S2_O19.b29,_Z9 ))))_Z8}
_NC u1 _erh_S2_O24(void){_ER4(ER_S2_O24.b14,ER_S2_O24.b15,ER_S2_O24.b16,ER_S2_O24.b17,_ER4(ER_S2_O24.b18,ER_S2_O24.b19,ER_S2_O24.b20,ER_S2_O24.b21,_ER4(ER_S2_O24.b22,ER_S2_O24.b23,ER_S2_O24.b24,ER_S2_O24.b25,_ER2(ER_S2_O24.b26,ER_S2_O24.b27,_Z9 ))))_Z8}
_NC u1 _erh_S2_A28_R0(void){_ER4(ER_S2_A28_R0.b14,ER_S2_A28_R0.b15,ER_S2_A28_R0.b16,ER_S2_A28_R0.b17,_ER4(ER_S2_A28_R0.b18,ER_S2_A28_R0.b19,ER_S2_A28_R0.b20,ER_S2_A28_R0.b21,_ER2(ER_S2_A28_R0.b22,ER_S2_A28_R0.b23,_ERB(ER_S2_A28_R0.b24,_Z9 ))))_Z8}
_NC u1 _erh_S2_A28_R1(void){_ER4(ER_S2_A28_R1.b14,ER_S2_A28_R1.b15,ER_S2_A28_R1.b16,ER_S2_A28_R1.b17,_ER4(ER_S2_A28_R1.b18,ER_S2_A28_R1.b19,ER_S2_A28_R1.b20,ER_S2_A28_R1.b21,_ER2(ER_S2_A28_R1.b22,ER_S2_A28_R1.b23,_ERB(ER_S2_A28_R1.b24,_Z9 ))))_Z8}
_NC u1 _erh_S2_A28_J0(void){_ER4(ER_S2_A28_J0.b14,ER_S2_A28_J0.b15,ER_S2_A28_J0.b16,ER_S2_A28_J0.b17,_ER4(ER_S2_A28_J0.b18,ER_S2_A28_J0.b19,ER_S2_A28_J0.b20,ER_S2_A28_J0.b21,_ER2(ER_S2_A28_J0.b22,ER_S2_A28_J0.b23,_Z9 )))_Z8}
_NC u1 _erh_S2_A28_J1(void){_ER4(ER_S2_A28_J1.b14,ER_S2_A28_J1.b15,ER_S2_A28_J1.b16,ER_S2_A28_J1.b17,_ER4(ER_S2_A28_J1.b18,ER_S2_A28_J1.b19,ER_S2_A28_J1.b20,ER_S2_A28_J1.b21,_ER2(ER_S2_A28_J1.b22,ER_S2_A28_J1.b23,_Z9 )))_Z8}
_NC u1 _erh_S3_22P(void){_ER4(ER_S3_22P.b14,ER_S3_22P.b15,ER_S3_22P.b16,ER_S3_22P.b17,_ERB(ER_S3_22P.b18,_Z9 ))_Z8}
#define _ERC_S3_22P(A) do{_AUD_INC(S3_22P)_ER4(ER_S3_22P.b0,ER_S3_22P.b1,ER_S3_22P.b2,ER_S3_22P.b3,_ER4(ER_S3_22P.b4,ER_S3_22P.b5,ER_S3_22P.b6,ER_S3_22P.b7,_ER4(ER_S3_22P.b8,ER_S3_22P.b9,ER_S3_22P.b10,ER_S3_22P.b11,_ER2(ER_S3_22P.b12,ER_S3_22P.b13,if(_erh_S3_22P()){A;}))))}while(0)
#define _ERC_BM(A) do{_ER4(ER_BM.b0,ER_BM.b1,ER_BM.b2,ER_BM.b3,_ER4(ER_BM.b4,ER_BM.b5,ER_BM.b6,ER_BM.b7,_ER4(ER_BM.b8,ER_BM.b9,ER_BM.b10,ER_BM.b11,_ER2(ER_BM.b12,ER_BM.b13,if(_erh_BM()){A;}))))}while(0)
#define _EC14_DEF(N,A) do{_AUD_INC(N)_ER4(ER_##N.b0,ER_##N.b1,ER_##N.b2,ER_##N.b3,_ER4(ER_##N.b4,ER_##N.b5,ER_##N.b6,ER_##N.b7,_ER4(ER_##N.b8,ER_##N.b9,ER_##N.b10,ER_##N.b11,_ER2(ER_##N.b12,ER_##N.b13,if(_erh_##N()){A;}))))}while(0)
#define _ERC_S2_DTC_R1(A) _EC14_DEF(S2_DTC_R1,A)
#define _ERC_S2_DTC_J1(A) _EC14_DEF(S2_DTC_J1,A)
#define _ERC_S2_DOKL_R1(A) _EC14_DEF(S2_DOKL_R1,A)
#define _ERC_S2_DOKL_J1(A) _EC14_DEF(S2_DOKL_J1,A)
#define _ERC_S2_FIN(A) _EC14_DEF(S2_FIN,A)
#define _ERC_S2_O19(A) _EC14_DEF(S2_O19,A)
#define _ERC_S2_O24(A) _EC14_DEF(S2_O24,A)
#define _ERC_S2_A28_R0(A) _EC14_DEF(S2_A28_R0,A)
#define _ERC_S2_A28_R1(A) _EC14_DEF(S2_A28_R1,A)
#define _ERC_S2_A28_J0(A) _EC14_DEF(S2_A28_J0,A)
#define _ERC_S2_A28_J1(A) _EC14_DEF(S2_A28_J1,A)
#define _ERC_F10_R0(A) _EC14_DEF(F10_R0,A)
#define _ERC_F10_R1(A) _EC14_DEF(F10_R1,A)
#define _ERC_F10_J0(A) _EC14_DEF(F10_J0,A)
#define _ERC_F10_J1(A) _EC14_DEF(F10_J1,A)
#define _EB(X,m,k) X.b##k=(u1)(((m)>>k)&1u);
#define _EM17(X,m) _EB(X,m,0)_EB(X,m,1)_EB(X,m,2)_EB(X,m,3)_EB(X,m,4)_EB(X,m,5)_EB(X,m,6)_EB(X,m,7)_EB(X,m,8)_EB(X,m,9)_EB(X,m,10)_EB(X,m,11)_EB(X,m,12)_EB(X,m,13)_EB(X,m,14)_EB(X,m,15)_EB(X,m,16)
#define _EM19(X,m) _EM17(X,m)_EB(X,m,17)_EB(X,m,18)
#define _EM22(X,m) _EM19(X,m)_EB(X,m,19)_EB(X,m,20)_EB(X,m,21)
#define _EM23(X,m) _EM22(X,m)_EB(X,m,22)
#define _EM24(X,m) _EM23(X,m)_EB(X,m,23)
#define _EM25(X,m) _EM24(X,m)_EB(X,m,24)
#define _EM26(X,m) _EM25(X,m)_EB(X,m,25)
#define _EM27(X,m) _EM26(X,m)_EB(X,m,26)
#define _EM28(X,m) _EM27(X,m)_EB(X,m,27)
#define _EM29(X,m) _EM28(X,m)_EB(X,m,28)
#define _EM30(X,m) _EM29(X,m)_EB(X,m,29)
__attribute__((cold)) static void e4_init_ripples(void){
    _EM25(ER_BM,0x1af3003u)
    _EM23(ER_FL_H7,0x48673fu)
    _EM22(ER_S2_DTC_R1,0x222d8du)
    _EM22(ER_S2_DTC_J1,0x22317eu)
    _EM30(ER_S2_DOKL_R1,0x23b919ccu)
    _EM29(ER_S2_DOKL_J1,0x8ee4491u)
    _EM30(ER_S2_O19,0x1821bb33u)
    _EM28(ER_S2_O24,0x547880fu)
    _EM28(ER_S2_FIN,0x4f7e239u)
    _EM25(ER_S2_A28_R0,0x10e5355u)
    _EM25(ER_S2_A28_R1,0xee8c0eu)
    _EM24(ER_S2_A28_J0,0x43a023u)
    _EM24(ER_S2_A28_J1,0x3bab2au)
    _EM22(ER_F10_R0,0x221ceau)
    _EM22(ER_F10_R1,0x1e186eu)
    _EM22(ER_F10_J0,0x88cafu)
    _EM22(ER_F10_J1,0x790a2u)
    _EM22(ER_S2_KPR,0x2828fau)
    _EM17(ER_S3_KP,0xa4ebu)
    _EM24(ER_S3LANE,0x293a8u)
    _EM26(ER_S3MASK,0x1f4e39u)
    _EM25(ER_S3MASK_LO,0x88221u)
    _EM19(ER_S3_22P,0x3e1feu)
}
#undef _Z
#undef _O
#undef _Z4
#undef _O4
#define CN(NM) do{REM_##NM##_L0=(u1)((LFSR5_L_##NM>>0u)&1u);REM_##NM##_L1=(u1)((LFSR5_L_##NM>>1u)&1u);REM_##NM##_L2=(u1)((LFSR5_L_##NM>>2u)&1u);REM_##NM##_L3=(u1)((LFSR5_L_##NM>>3u)&1u);REM_##NM##_L4=(u1)((LFSR5_L_##NM>>4u)&1u);REM_##NM##_HI=LFSR5_HI_##NM;}while(0)
#define Dw(NM) do{REM_##NM##_L0=(u1)((LFSR6_L_##NM>>0u)&1u);REM_##NM##_L1=(u1)((LFSR6_L_##NM>>1u)&1u);REM_##NM##_L2=(u1)((LFSR6_L_##NM>>2u)&1u);REM_##NM##_L3=(u1)((LFSR6_L_##NM>>3u)&1u);REM_##NM##_L4=(u1)((LFSR6_L_##NM>>4u)&1u);REM_##NM##_L5=(u1)((LFSR6_L_##NM>>5u)&1u);REM_##NM##_HI=LFSR6_HI_##NM;}while(0)

#define Cw(NM) _AI u1 dec_hi_##NM(void){if(REM_##NM##_HI==0u){_Z9}REM_##NM##_HI=Z2(REM_##NM##_HI,1u);_Z8}
Cw(PUSH)Cw(BM)Cw(RU4S2)Cw(D19)Cw(F9)Cw(CLAW)Cw(F10PRE)Cw(S3LANE)Cw(S3MASK_LO)Cw(S3MASK)
#define CC(NM,ON_ABORT) do{u1 Pv=REM_##NM##_L0;REM_##NM##_L0=Z0(Pv);if(Pv){u1 Pt=REM_##NM##_L1;REM_##NM##_L1=Z0(Pt);if(Pt){u1 Ps=REM_##NM##_L2;REM_##NM##_L2=Z0(Ps);if(Ps){u1 Pr=REM_##NM##_L3;REM_##NM##_L3=Z0(Pr);if(Pr){u1 Pq=REM_##NM##_L4;REM_##NM##_L4=Z0(Pq);if(Pq){if(dec_hi_##NM()){ON_ABORT;}}}}}}}while(0)
#define Ec(NM,ON_ABORT) do{u1 Pv=REM_##NM##_L0;REM_##NM##_L0=Z0(Pv);if(Pv){u1 Pt=REM_##NM##_L1;REM_##NM##_L1=Z0(Pt);if(Pt){u1 Ps=REM_##NM##_L2;REM_##NM##_L2=Z0(Ps);if(Ps){u1 Pr=REM_##NM##_L3;REM_##NM##_L3=Z0(Pr);if(Pr){u1 Pq=REM_##NM##_L4;REM_##NM##_L4=Z0(Pq);if(Pq){u1 T8=REM_##NM##_L5;REM_##NM##_L5=Z0(T8);if(T8){if(dec_hi_##NM()){ON_ABORT;}}}}}}}}while(0)
#define Cq(k,wv) do{u32 JL=Z1(Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),(k)),(wv));u32 Nw=Z1(C9(a),CG(a,b,c));h=g;g=f;f=e;e=Z1(d,JL);d=c;c=b;b=a;a=Z1(JL,Nw);}while(0)
#define _CH4(a,b,c,d) ((a)=Z1(Z1(Z1(C8(d),(c)),C4(b)),(a)))
__attribute__((cold)) Cu u256_t compress39_reg(u256_t Gi,u256_t GP,u256_t FL){u32 a=(u32)Gi.w0,b=(u32)(Gi.w0>>32),c=(u32)Gi.w1,d=(u32)(Gi.w1>>32);u32 e=(u32)Gi.w2,f=(u32)(Gi.w2>>32),g=(u32)Gi.w3,h=(u32)(Gi.w3>>32);u32 w0=(u32)GP.w0,w1=(u32)(GP.w0>>32),w2=(u32)GP.w1,w3=(u32)(GP.w1>>32);u32 w4=(u32)GP.w2,w5=(u32)(GP.w2>>32),w6=(u32)GP.w3,w7=(u32)(GP.w3>>32);u32 w8=(u32)FL.w0,w9=(u32)(FL.w0>>32),w10=(u32)FL.w1,w11=(u32)(FL.w1>>32);u32 w12=(u32)FL.w2,w13=(u32)(FL.w2>>32),w14=(u32)FL.w3,w15=(u32)(FL.w3>>32);Cq(0x428a2f98u,w0);Cq(0x71374491u,w1);Cq(0xb5c0fbcfu,w2);Cq(0xe9b5dba5u,w3);Cq(0x3956c25bu,w4);Cq(0x59f111f1u,w5);Cq(0x923f82a4u,w6);Cq(0xab1c5ed5u,w7);Cq(0xd807aa98u,w8);Cq(0x12835b01u,w9);Cq(0x243185beu,w10);Cq(0x550c7dc3u,w11);Cq(0x72be5d74u,w12);Cq(0x80deb1feu,w13);Cq(0x9bdc06a7u,w14);Cq(0xc19bf174u,w15);Cq(0xe49b69c1u,_CH4(w0,w1,w9,w14));Cq(0xefbe4786u,_CH4(w1,w2,w10,w15));Cq(0x0fc19dc6u,_CH4(w2,w3,w11,w0));Cq(0x240ca1ccu,_CH4(w3,w4,w12,w1));Cq(0x2de92c6fu,_CH4(w4,w5,w13,w2));Cq(0x4a7484aau,_CH4(w5,w6,w14,w3));Cq(0x5cb0a9dcu,_CH4(w6,w7,w15,w4));Cq(0x76f988dau,_CH4(w7,w8,w0,w5));Cq(0x983e5152u,_CH4(w8,w9,w1,w6));Cq(0xa831c66du,_CH4(w9,w10,w2,w7));Cq(0xb00327c8u,_CH4(w10,w11,w3,w8));Cq(0xbf597fc7u,_CH4(w11,w12,w4,w9));Cq(0xc6e00bf3u,_CH4(w12,w13,w5,w10));Cq(0xd5a79147u,_CH4(w13,w14,w6,w11));Cq(0x06ca6351u,_CH4(w14,w15,w7,w12));Cq(0x14292967u,_CH4(w15,w0,w8,w13));Cq(0x27b70a85u,_CH4(w0,w1,w9,w14));Cq(0x2e1b2138u,_CH4(w1,w2,w10,w15));Cq(0x4d2c6dfcu,_CH4(w2,w3,w11,w0));Cq(0x53380d13u,_CH4(w3,w4,w12,w1));Cq(0x650a7354u,_CH4(w4,w5,w13,w2));Cq(0x766a0abbu,_CH4(w5,w6,w14,w3));Cq(0x81c2c92eu,_CH4(w6,w7,w15,w4));return u256_mk4(pk2(Z1((u32)Gi.w0,a),Z1((u32)(Gi.w0>>32),b)),pk2(Z1((u32)Gi.w1,c),Z1((u32)(Gi.w1>>32),d)),pk2(Z1((u32)Gi.w2,e),Z1((u32)(Gi.w2>>32),f)),pk2(Z1((u32)Gi.w3,g),Z1((u32)(Gi.w3>>32),h)));}__attribute__((cold)) Cu void init_b0_prefix15_reg(u256_t GP,u256_t FL){u32 a=(u32)DA.w0,b=(u32)(DA.w0>>32),c=(u32)DA.w1,d=(u32)(DA.w1>>32);u32 e=(u32)DA.w2,f=(u32)(DA.w2>>32),g=(u32)DA.w3,h=(u32)(DA.w3>>32);u32 m0=(u32)GP.w0,m1=(u32)(GP.w0>>32),m2=(u32)GP.w1,m3=(u32)(GP.w1>>32);u32 m4=(u32)GP.w2,m5=(u32)(GP.w2>>32),m6=(u32)GP.w3,m7=(u32)(GP.w3>>32);u32 m8=(u32)FL.w0,m9=(u32)(FL.w0>>32),Mo=(u32)FL.w1,Mn=(u32)(FL.w1>>32);u32 PR=(u32)FL.w2,PQ=(u32)(FL.w2>>32),OG=(u32)FL.w3;Cq(0x428a2f98u,m0);Cq(0x71374491u,m1);Cq(0xb5c0fbcfu,m2);Cq(0xe9b5dba5u,m3);Cq(0x3956c25bu,m4);Cq(0x59f111f1u,m5);Cq(0x923f82a4u,m6);Cq(0xab1c5ed5u,m7);Cq(0xd807aa98u,m8);Cq(0x12835b01u,m9);Cq(0x243185beu,Mo);Cq(0x550c7dc3u,Mn);Cq(0x72be5d74u,PR);Cq(0x80deb1feu,PQ);Cq(0x9bdc06a7u,OG);u32 Kx=Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),0xc19bf174u);u32 t2_15=Z1(C9(a),CG(a,b,c));Co.b0_lo=GP;Co.b0_hi_base=FL;Co.e15_base=Z1(d,Kx);Co.a15_base=Z1(t2_15,Kx);Co.a14=a;Co.a13=b;Co.a12=c;Co.e14=e;Co.e13=f;Co.dab14=x32(a,b);Co.def14=x32(e,f);u32 w16=Z1(Z1(Z1(C8(OG),m9),C4(m1)),m0);u32 w18=Z1(Z1(Z1(C8(w16),Mn),C4(m3)),m2);u32 w20=Z1(Z1(Z1(C8(w18),PQ),C4(m5)),m4);Co.w14=OG;Co.w16=w16;Co.w18=w18;Co.w20=w20;Co.hk16=Z1(Z1(g,0xe49b69c1u),w16);Co.hk17=Z1(f,0xefbe4786u);Co.hk18=Z1(Z1(e,0x0fc19dc6u),w18);Co.k20_w20=Z1(0x2de92c6fu,w20);Co.w17_base=Z1(Z1(Mo,C4(m2)),m1);Co.w19_base=Z1(Z1(PR,C4(m4)),m3);Co.w21_base=Z1(Z1(OG,C4(m6)),m5);Co.w22_base=Z1(Z1(C8(w20),C4(m7)),m6);Co.w23_base=Z1(Z1(w16,C4(m8)),m7);Co.c24=Z1(C4(m9),m8);Co.c25=Z1(Z1(w18,C4(Mo)),m9);Co.c26=Z1(C4(Mn),Mo);Co.c27=Z1(Z1(w20,C4(PR)),Mn);Co.c28=Z1(C4(PQ),PR);Co.c29=Z1(C4(OG),PQ);Co.s0_w16=C4(w16);Co.s0_w18=C4(w18);Co.s0_w20=C4(w20);}
#define _B0K(K,W) _B0S(Z1(Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),K),W));
#define _B0S(i) do{u32 JL=(i);u32 Jw=x32(a,b);u32 Lb=x32(b,a32(Jw,dab_prev));dab_prev=Jw;u32 Nw=Z1(C9(a),Lb);h=g;g=f;f=e;e=Z1(d,JL);d=c;c=b;b=a;a=Z1(JL,Nw);}while(0)
__attribute__((cold)) Cu u256_t compress39_b0_w15_reg(u32 w15){u32 e=Z1(Co.e15_base,w15);u32 a=Z1(Co.a15_base,w15);u32 b=Co.a14,c=Co.a13,d=Co.a12;u32 f=Co.e14,g=Co.e13,h=0u;u32 dab_prev=Co.dab14;{u32 JL=Z1(Z1(Co.hk16,CP(e)),x32(g,a32(e,Co.def14)));u32 Jw=x32(a,b);u32 Lb=x32(b,a32(Jw,dab_prev));dab_prev=Jw;u32 Nw=Z1(C9(a),Lb);h=g;g=f;f=e;e=Z1(d,JL);d=c;c=b;b=a;a=Z1(JL,Nw);}u32 N9=Z1(C8(w15),Co.w17_base);_B0S(Z1(Z1(Z1(Co.hk17,CP(e)),Ct(e,f,g)),N9));_B0S(Z1(Z1(Co.hk18,CP(e)),Ct(e,f,g)));u32 N6=Z1(C8(N9),Co.w19_base);_B0K(0x240ca1ccu,N6)_B0S(Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),Co.k20_w20));u32 N4=Z1(C8(N6),Co.w21_base);_B0K(0x4a7484aau,N4)u32 N3=Z1(Co.w22_base,w15);_B0K(0x5cb0a9dcu,N3)u32 PG=Z1(C8(N4),Co.w23_base);_B0K(0x76f988dau,PG)u32 Sf=Z1(Z1(C8(N3),N9),Co.c24);_B0K(0x983e5152u,Sf)u32 Se=Z1(C8(PG),Co.c25);_B0K(0xa831c66du,Se)u32 Sd=Z1(Z1(C8(Sf),N6),Co.c26);_B0K(0xb00327c8u,Sd)u32 Sb=Z1(C8(Se),Co.c27);_B0K(0xbf597fc7u,Sb)u32 Sa=Z1(Z1(C8(Sd),N4),Co.c28);_B0K(0xc6e00bf3u,Sa)u32 P9=Z1(Z1(C8(Sb),N3),Co.c29);_B0K(0xd5a79147u,P9)u32 P8=Z1(Z1(Z1(C8(Sa),PG),C4(w15)),Co.w14);_B0K(0x06ca6351u,P8)u32 P7=Z1(Z1(Z1(C8(P9),Sf),Co.s0_w16),w15);_B0K(0x14292967u,P7)u32 S9=Z1(Z1(Z1(C8(P8),Se),C4(N9)),Co.w16);_B0K(0x27b70a85u,S9)u32 S8=Z1(Z1(Z1(C8(P7),Sd),Co.s0_w18),N9);_B0K(0x2e1b2138u,S8)u32 S7=Z1(Z1(Z1(C8(S9),Sb),C4(N6)),Co.w18);_B0K(0x4d2c6dfcu,S7)u32 S6=Z1(Z1(Z1(C8(S8),Sa),Co.s0_w20),N6);_B0K(0x53380d13u,S6)u32 S5=Z1(Z1(Z1(C8(S7),P9),C4(N4)),Co.w20);_B0K(0x650a7354u,S5)u32 w37=Z1(Z1(Z1(C8(S6),P8),C4(N3)),N4);_B0K(0x766a0abbu,w37)u32 w38=Z1(Z1(Z1(C8(S5),P7),C4(PG)),N3);{u32 JL=Z1(Z1(Z1(h,CP(e)),Ct(e,f,g)),w38);u32 Jw=x32(a,b);u32 Lb=x32(b,a32(Jw,dab_prev));u32 Nw=Z1(C9(a),Lb);h=g;g=f;f=e;e=Z1(d,JL);d=c;c=b;b=a;a=Z1(JL,Nw);}return u256_mk4(pk2(Z1(F3,a),Z1((u32)(DA.w0>>32),b)),pk2(Z1((u32)DA.w1,c),Z1((u32)(DA.w1>>32),d)),pk2(Z1(F2,e),Z1((u32)(DA.w2>>32),f)),pk2(Z1((u32)DA.w3,g),Z1((u32)(DA.w3>>32),h)));}_AI u64 C1(u8 a0_lo,u8 e0_lo,u64 s0a0_x_k0,u64 k0_o_s0a0,u64 s0a1,u64 s0a2,u64 ab3,u64 ab4,u64 TM,u64 TD,u64 SK,u64 k4m,u64 am1_h,u64 am2_h,u64 G4,u64 G3,u64 G2,u64 I6,u64 G1){u64 Ok=x64(ab3,b64(_BB(a0_lo,5)));u64 s0a4=x64(ab4,b64(_BB(a0_lo,6)));G4=x64(G4,b64(_BB(e0_lo,6)));u64 _cm,SG,SF,SE,SJ,SH,Tz;_cm=x64(G3,TM);SG=x64(s0a1,_cm);SJ=x64(TM,a64(am1_h,_cm));_cm=x64(G2,TD);SF=x64(s0a2,_cm);SH=x64(TD,a64(am2_h,_cm));_cm=x64(I6,SK);SE=x64(Ok,_cm);Tz=x64(SK,a64(x64(Ok,SK),_cm));u64 ls0=x64(G4,s0a0_x_k0);u64 x1v=x64(SG,k0_o_s0a0);u64 ls4=x64(x64(s0a4,G1),k4m);u64 x2v=x64(x64(SF,SJ),SG),c3v=a64(SF,SJ);u64 x3v=x64(x64(SE,SH),c3v),c4v=o64(SE,SH);u64 x4v=x64(x64(ls4,Tz),c4v);return a64(a64(a64(a64(n64(ls0),n64(x1v)),x2v),n64(x3v)),x4v);}
#define DP() u8 Lt=sub8(add8(add8(cx0_adj_5,x8(c0a1_5,a8(a0_lo7,c0x1_5))),x8(cv5_5,a8(e0_lo7,c4x5_5))),a0_lo7);u64 _k0m=b64((u1)(Lt&1u)),_k1m=b64(_BB(Lt,1u)),_k2m=b64(_BB(Lt,2u)),_k3m=b64(_BB(Lt,3u));u1 _k4_o=_BB(Lt,4u),Ld=x1(_k4_o,x1(Z0(_BB(c0x1_5,4u)),_BB(c4x5_5,4u)));u64 _k4m_o=b64(_k4_o),_k4m_e=b64(Ld);u64 JQ=x64(Nr,b64(_BB(a0_lo7,2u))),_s0a1_h=x64(ab1s,b64(_BB(a0_lo7,3u)));u64 _s0a2_o=x64(ab2s,b64(_BB(a0_lo7,4u))),_s0a2_e=n64(_s0a2_o);u64 _s0a0_xk0=x64(JQ,_k0m),_k0_os0a0=o64(_k0m,JQ);u64 _am1_h=x64(_s0a1_h,_k1m),_am2_o=x64(_s0a2_o,_k2m),_am2_e=n64(_am2_o)
#define Cy(K,INV) do{u8 _af=add8(KJ,(INV));a0_lo##K=a8(_af,0x7fu);u1 _c7=(u1)(_af>>7u);u8 P0=add8(a0_lo##K,ce0_lo7);e0_lo##K=a8(P0,0x7fu);u1 SS=(u1)(P0>>7u);u64 _a7=x64(NL64_0,b64(x1(LZ,_c7)));cin##K=o64(b64(a1(LZ,_c7)),a64(b64(o1(LZ,_c7)),NL64_0));s1e1_##K=x64(_a7,b64(x1(ce0b7,SS)));ce##K=o64(b64(a1(ce0b7,SS)),a64(b64(o1(ce0b7,SS)),_a7));}while(0)
#define Cv(K) do{cin##K=x64(cin##K,OE);ce##K=x64(ce##K,OC);tmp##K=x64(NL64_1,cin##K);cin##K=x64(a64(am1,cin##K),d9_89);s1e2_##K=x64(tmp##K,ce##K);ce##K=x64(a64(x64(tmp##K,OC),ce##K),de_89);tmp##K=x64(NL64_2,cin##K);cin##K=x64(a64(am2,cin##K),OD);s1e3_##K=x64(tmp##K,ce##K);ce##K=x64(a64(x64(tmp##K,OB),ce##K),OB);}while(0)
#define CK(K) do{u64 _g=a64(cin##K,ce##K),_x=x64(cin##K,ce##K),_q=o64(_g,a64(ms0,_x));s1e4_##K=x64(_x,ms0);s1e0_##K=x64(_q,ms1);tmp##K=a64(_q,ms1);s1e1_##K=x64(s1e1_##K,x64(tmp##K,ms2));tmp##K=a64(tmp##K,ms2);s1e2_##K=x64(s1e2_##K,x64(tmp##K,ms3));tmp##K=a64(tmp##K,ms3);ce##K=o64(ms4,tmp##K);}while(0)
#define CF(K) do{ce##K=x64(ce##K,me14);tmp##K=x64(M9,ce##K);ce##K=x64(a64(r1m,ce##K),de1415);s1e3_##K=x64(s1e3_##K,tmp##K);s1e4_##K=x64(s1e4_##K,x64(Oo,ce##K));}while(0)
static struct{u64 _s0a0_xk0,_k0_os0a0,_s0a1_h,_sa2,ab3s,ab4s,_k1m,_k2m,_k3m,_k4m,_am1_h,_am2,mh0,mh1,mh2,mh3,mh4;u64 s0,s1,s2,s3,s4,out;u8 a0,e0;}Cx;_Z1 void _s1f_c_one(void){u64 s0=x64(Cx.s0,Cx.mh0),s1=x64(Cx.s1,Cx.mh1),s2=x64(Cx.s2,Cx.mh2),s3=x64(Cx.s3,Cx.mh3),s4=x64(Cx.s4,Cx.mh4);Cx.out=C1(Cx.a0,Cx.e0,Cx._s0a0_xk0,Cx._k0_os0a0,Cx._s0a1_h,Cx._sa2,Cx.ab3s,Cx.ab4s,Cx._k1m,Cx._k2m,Cx._k3m,Cx._k4m,Cx._am1_h,Cx._am2,s0,s1,s2,s3,s4);}
#define _k61 u8 c4x5_5=(u8)(OQ&31u),cv5_5=(u8)(cv5&31u),cx0_adj_5=(u8)(add8((u8)J0,0x14u)&31u);
#define _k62 u64 OE=b64(Nk),OC=b64(e0_8),d9_89=b64(x1(Nk,Nj)),de_89=b64(x1(e0_8,e0_9));
#define _k64 u64 OD=b64(Nj),OB=b64(e0_9),am1=x64(NL64_1,OE),am2=x64(NL64_2,OD);
Cu void s1_10a_d18_d17_u64_fast(u32 cv5,u32 Nl,u32 Nm,u32 OQ,u32 Fv,u32 o6,u32 J0,u8 DS,u8 JG){u8 KJ=(u8)(o6&0x7fu),ce0_lo7=(u8)(Fv&0x7fu);u1 LZ=_BB(o6,7),ce0b7=_BB(Fv,7);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;u64 s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;Cy(0,0x71u);Cy(1,0x61u);Cy(2,0x51u);Cy(3,0x41u);Cy(4,0x31u);Cy(5,0x21u);Cy(6,0x11u);Cy(7,0x01u);u1 Nk=_BB(o6,8),Nj=_BB(o6,9);u1 e0_8=_BB(Fv,8),e0_9=_BB(Fv,9);_k62 _k64 Cv(0);Cv(1);Cv(2);Cv(3);Cv(4);Cv(5);Cv(6);Cv(7);u64 ms0=b64((u1)(DS&1)),ms1=b64(_BB(DS,1));u64 ms2=b64(_BB(DS,2)),ms3=b64(_BB(DS,3));u64 ms4=b64(_BB(DS,4));CK(0);CK(1);CK(2);CK(3);CK(4);CK(5);CK(6);CK(7);u1 c9_13=_BB(o6,13),HH=_BB(o6,14);u1 Hg=_BB(o6,15),Hf=_BB(o6,16),Iy=_BB(o6,17);u1 e0_14=_BB(Fv,14),e0_15=_BB(Fv,15);u64 Hw=b64(HH),Nr=b64(c9_13);u64 M9=x64(NL64_3,Hw);Hw=x64(a64(x64(NL64_3,b64(HH)),Hw),b64(x1(HH,Hg)));u64 Oo=x64(NL64_4,Hw);Hw=x64(a64(x64(NL64_4,b64(Hg)),Hw),b64(x1(Hg,Hf)));u64 ab3s=x64(NL64_5,Hw);Hw=x64(a64(x64(NL64_5,b64(Hf)),Hw),b64(x1(Hf,Iy)));u64 ab4s=x64(Hw,b64(_BB(o6,26)));u64 me14=b64(e0_14),de1415=b64(x1(e0_14,e0_15)),r1m=x64(M9,me14);CF(0);CF(1);CF(2);CF(3);CF(4);CF(5);CF(6);CF(7);u64 ab1s=x64(M9,b64(_BB(o6,23)));u64 ab2s=x64(Oo,b64(_BB(o6,24)));Nr=x64(Nr,b64(_BB(o6,22)));ab3s=x64(ab3s,b64(_BB(o6,25)));u64 mh0=b64((u1)(JG&1)),mh1=b64(_BB(JG,1));u64 mh2=b64(_BB(JG,2)),mh3=b64(_BB(JG,3));u64 mh4=b64(_BB(JG,4));u8 c0x1_5=(u8)(Nl&31u),c0a1_5=(u8)(Nm&31u);_k61 DP();Cx._s0a0_xk0=_s0a0_xk0;Cx._k0_os0a0=_k0_os0a0;Cx._s0a1_h=_s0a1_h;Cx.ab3s=ab3s;Cx.ab4s=ab4s;Cx._k1m=_k1m;Cx._k2m=_k2m;Cx._k3m=_k3m;Cx._am1_h=_am1_h;Cx.mh0=mh0;Cx.mh1=mh1;Cx.mh2=mh2;Cx.mh3=mh3;Cx.mh4=mh4;
#define _CF1(K,P) Cx._sa2=_s0a2_##P;Cx._k4m=_k4m_##P;Cx._am2=_am2_##P;Cx.s0=s1e0_##K;Cx.s1=s1e1_##K;Cx.s2=s1e2_##K;Cx.s3=s1e3_##K;Cx.s4=s1e4_##K;Cx.a0=a0_lo##K;Cx.e0=e0_lo##K;_s1f_c_one();S1_OUT_##K=Cx.out;
_CF1(0,e)_CF1(1,o)_CF1(2,e)_CF1(3,o)_CF1(4,e)_CF1(5,o)_CF1(6,e)_CF1(7,o)
#undef _CF1
}static struct{u64 ms0,ms1,ms2,ms3,ms4,me10,me11,me12,me13,ma10,mp10,mc13,mc14,me14,am3,d1415,de1415,am4,d1516,me15,am5,d1617,me16,mc17,d1718,me17,mc18,me18,mpg,mlo0,mp19,mc22,mc23,mc24,mc25,mc26,mh0,mh1,mh2,mh3,mh4,_k0m,_k1m,_k2m,_k3m,_k4m_o,_k4m_e,_a2m_h,_a3m_h,_a4m_o,_a4m_e;u64 cin,ce,s1,s2,s3,out;u8 a0,e0;u1 par;}gF;
#define _s1s(X) gF.X=X;
#define _k60 _cea=x64(_m,a64(x64(_ab0,_m),_cm));
_Z1 void _s1_ce_one(void){u64 cin=gF.cin,ce=gF.ce,G4,G3=gF.s1,G2=gF.s2,I6=gF.s3,G1,tmp;u64 _cea=ce,NA=G3,Nz=G2,Pn,Pi;u64 _g=a64(cin,ce),_x=x64(cin,ce),_q=o64(_g,a64(gF.ms0,_x));G1=x64(_x,gF.ms0);G4=x64(_q,gF.ms1);tmp=a64(_q,gF.ms1);G3=x64(G3,x64(tmp,gF.ms2));tmp=a64(tmp,gF.ms2);G2=x64(G2,x64(tmp,gF.ms3));tmp=a64(tmp,gF.ms3);ce=o64(gF.ms4,tmp);u64 _ab0=n64(cin),_m,_cm;_m=gF.me10;_cm=x64(_cea,_m);Pi=x64(_ab0,_cm);_k60 _m=gF.me11;_cm=x64(_cea,_m);Pn=x64(_ab0,_cm);_k60 _m=gF.me12;_cm=x64(_cea,_m);tmp=x64(_ab0,_cm);_k60 NA=x64(NA,tmp);_m=gF.me13;_cm=x64(_cea,_m);tmp=x64(_ab0,_cm);_k60 Nz=x64(Nz,tmp);G4=x64(G4,a64(gF.ma10,x64(Pn,G4)));G3=x64(G3,a64(gF.ma10,x64(NA,G3)));G2=x64(G2,a64(gF.ma10,x64(Nz,G2)));G1=x64(G1,a64(gF.ma10,x64(Pi,G1)));ce=x64(ce,a64(gF.ma10,x64(_cea,ce)));_ab0=x64(a64(gF.mp10,cin),gF.mc13);cin=a64(gF.mc13,a64(gF.mp10,cin));cin=x64(cin,gF.mc14);ce=x64(ce,gF.me14);u64 _ab1=x64(NL64_3,cin);cin=x64(a64(gF.am3,cin),gF.d1415);tmp=x64(_ab1,ce);ce=x64(a64(x64(_ab1,gF.me14),ce),gF.de1415);I6=x64(I6,tmp);u64 _ab2=x64(NL64_4,cin);cin=x64(a64(gF.am4,cin),gF.d1516);tmp=x64(_ab2,ce);ce=x64(a64(x64(_ab2,gF.me15),ce),gF.me15);G1=x64(G1,tmp);u64 _ab3=x64(NL64_5,cin);cin=x64(a64(gF.am5,cin),gF.d1617);ce=x64(gF.me16,a64(x64(_ab3,gF.me16),x64(ce,gF.me16)));u64 _ab4=cin;cin=x64(a64(gF.mc17,cin),gF.d1718);ce=x64(gF.me17,a64(x64(_ab4,gF.me17),x64(ce,gF.me17)));tmp=cin;cin=a64(gF.mc18,n64(cin));ce=x64(gF.me18,a64(x64(tmp,gF.me18),x64(ce,gF.me18)));tmp=a64(gF.mpg,x64(gF.mlo0,a64(x64(cin,gF.mlo0),x64(ce,gF.mlo0))));u64 _c22=a64(gF.mp19,cin);_ab0=x64(_ab0,x64(_c22,gF.mc22));_c22=a64(_c22,gF.mc22);_ab1=x64(_ab1,x64(_c22,gF.mc23));_c22=a64(_c22,gF.mc23);_ab2=x64(_ab2,x64(_c22,gF.mc24));_c22=a64(_c22,gF.mc24);_ab3=x64(_ab3,x64(_c22,gF.mc25));_c22=a64(_c22,gF.mc25);_ab4=x64(_ab4,x64(_c22,gF.mc26));G4=x64(G4,x64(tmp,gF.mh0));tmp=a64(tmp,gF.mh0);G3=x64(G3,x64(tmp,gF.mh1));tmp=a64(tmp,gF.mh1);G2=x64(G2,x64(tmp,gF.mh2));tmp=a64(tmp,gF.mh2);I6=x64(I6,x64(tmp,gF.mh3));tmp=a64(tmp,gF.mh3);G1=x64(G1,x64(tmp,gF.mh4));u64 PU=b64(gF.par),_a4m=o64(a64(PU,gF._a4m_o),a64(n64(PU),gF._a4m_e)),_k4m=o64(a64(PU,gF._k4m_o),a64(n64(PU),gF._k4m_e));u64 Ph=x64(_ab0,gF._a2m_h),Pg=x64(_ab1,gF._a3m_h),_sa2=x64(_ab2,_a4m);gF.out=C1(gF.a0,gF.e0,x64(Ph,gF._k0m),o64(gF._k0m,Ph),Pg,_sa2,_ab3,_ab4,gF._k1m,gF._k2m,gF._k3m,_k4m,x64(Pg,gF._k1m),x64(_sa2,gF._k2m),G4,G3,G2,I6,G1);}Cu void s1_10a_d18_d17_u64_slow(u32 cv5,u32 Nl,u32 Nm,u32 OQ,u32 Fv,u32 o6,u32 J0,u1 p10_12,u1 a10_eq15,u8 DS,u1 p19_21,u1 p_ge62,u8 NQ,u8 JG){u8 KJ=(u8)(o6&0x7fu),ce0_lo7=(u8)(Fv&0x7fu);u1 LZ=_BB(o6,7),ce0b7=_BB(Fv,7);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;Cy(0,0x71u);Cy(1,0x61u);Cy(2,0x51u);Cy(3,0x41u);Cy(4,0x31u);Cy(5,0x21u);Cy(6,0x11u);Cy(7,0x01u);u1 Nk=_BB(o6,8),Nj=_BB(o6,9);u1 e0_8=_BB(Fv,8),e0_9=_BB(Fv,9);_k62 _k64 Cv(0);Cv(1);Cv(2);Cv(3);Cv(4);Cv(5);Cv(6);Cv(7);u64 ma10=b64(a10_eq15);u64 ms0=b64((u1)(DS&1)),ms1=b64(_BB(DS,1));u64 ms2=b64(_BB(DS,2)),ms3=b64(_BB(DS,3));u64 ms4=b64(_BB(DS,4));u64 me10=b64(_BB(Fv,10)),me11=b64(_BB(Fv,11));u64 me12=b64(_BB(Fv,12)),me13=b64(_BB(Fv,13));u64 mc13=b64(_BB(o6,13)),mp10=b64(p10_12);u1 HH=_BB(o6,14),Hg=_BB(o6,15),Hf=_BB(o6,16);u1 Iy=_BB(o6,17),Mx=_BB(o6,18);u1 e0_14=_BB(Fv,14),e0_15=_BB(Fv,15);u64 mc14=b64(HH),me14=b64(e0_14);u64 am3=x64(NL64_3,mc14),d1415=b64(x1(HH,Hg)),de1415=b64(x1(e0_14,e0_15));u64 am4=x64(NL64_4,b64(Hg)),d1516=b64(x1(Hg,Hf)),me15=b64(e0_15);u64 am5=x64(NL64_5,b64(Hf)),d1617=b64(x1(Hf,Iy)),me16=b64(_BB(Fv,16));u64 mc17=b64(Iy),d1718=b64(x1(Iy,Mx)),me17=b64(_BB(Fv,17));u64 mc18=b64(Mx),me18=b64(_BB(Fv,18));u64 mp19=b64(p19_21),mpg=b64(p_ge62),mlo0=b64((u1)(NQ&1));u64 mc22=b64(_BB(o6,22)),mc23=b64(_BB(o6,23));u64 mc24=b64(_BB(o6,24)),mc25=b64(_BB(o6,25));u64 mc26=b64(_BB(o6,26));u64 mh0=b64((u1)(JG&1)),mh1=b64(_BB(JG,1));u64 mh2=b64(_BB(JG,2)),mh3=b64(_BB(JG,3));u64 mh4=b64(_BB(JG,4));u8 c0x1_5=(u8)(Nl&31u),c0a1_5=(u8)(Nm&31u);_k61 u8 Lt=sub8(add8(add8(cx0_adj_5,x8(c0a1_5,a8(a0_lo7,c0x1_5))),x8(cv5_5,a8(e0_lo7,c4x5_5))),a0_lo7);u64 _k0m=b64((u1)(Lt&1)),_k1m=b64(_BB(Lt,1)),_k2m=b64(_BB(Lt,2)),_k3m=b64(_BB(Lt,3));u1 _k4_o=_BB(Lt,4),Ld=x1(_k4_o,x1(Z0(_BB(c0x1_5,4)),_BB(c4x5_5,4)));u64 _k4m_o=b64(_k4_o),_k4m_e=b64(Ld);u64 _a2m_h=b64(_BB(a0_lo7,2)),_a3m_h=b64(_BB(a0_lo7,3)),_a4m_o=b64(_BB(a0_lo7,4)),_a4m_e=n64(_a4m_o);_s1s(ms0)_s1s(ms1)_s1s(ms2)_s1s(ms3)_s1s(ms4)_s1s(me10)_s1s(me11)_s1s(me12)_s1s(me13)_s1s(ma10)_s1s(mp10)_s1s(mc13)_s1s(mc14)_s1s(me14)_s1s(am3)_s1s(d1415)_s1s(de1415)_s1s(am4)_s1s(d1516)_s1s(me15)_s1s(am5)_s1s(d1617)_s1s(me16)_s1s(mc17)_s1s(d1718)_s1s(me17)_s1s(mc18)_s1s(me18)_s1s(mpg)_s1s(mlo0)_s1s(mp19)_s1s(mc22)_s1s(mc23)_s1s(mc24)_s1s(mc25)_s1s(mc26)_s1s(mh0)_s1s(mh1)_s1s(mh2)_s1s(mh3)_s1s(mh4)_s1s(_k0m)_s1s(_k1m)_s1s(_k2m)_s1s(_k3m)_s1s(_k4m_o)_s1s(_k4m_e)_s1s(_a2m_h)_s1s(_a3m_h)_s1s(_a4m_o)_s1s(_a4m_e)
#define _CS1(K,P) gF.cin=cin##K;gF.ce=ce##K;gF.s1=s1e1_##K;gF.s2=s1e2_##K;gF.s3=s1e3_##K;gF.a0=a0_lo##K;gF.e0=e0_lo##K;gF.par=(P);_s1_ce_one();S1_OUT_##K=gF.out;
_CS1(0,0u)_CS1(1,1u)_CS1(2,0u)_CS1(3,1u)_CS1(4,0u)_CS1(5,1u)_CS1(6,0u)_CS1(7,1u)
#undef _CS1
}
#define Dr(h,i,j,b,c,a,d,e,f,g) do{u32 GL=(h);u1 _a=_BB(GL,10),_b=_BB(GL,11),_c=_BB(GL,12),_d=_BB(GL,13),_e=_BB(GL,14);(void)_e;u1 _f=_BB(GL,0),_g=_BB(GL,1),_h=_BB(GL,2),_i=x1(_BB(GL,3),0u),_j=_BB(GL,4);u1 _k=_BB(GL,5),_l=_BB(GL,6),_m=_BB(GL,7),_n=_BB(GL,8),_o=_BB(GL,9);u1 _p=_BB(GL,15),_q=_BB(GL,16),_r=_BB(GL,17),_s=_BB(GL,18),_t=_BB(GL,19);u1 _v=_BB(GL,20),_w=_BB(GL,21),_x=_BB(GL,22),_y=_BB(GL,23),_z=_BB(GL,24);u8 Po=(i);u1 _A=_BB(Po,0),_B=_BB(Po,1),_C=_BB(Po,2),_D=_BB(Po,3),_E=_BB(Po,4);u1 _F=(j);u1 _G=x1(_w,_C);u1 _H=x1(_y,_B);u1 _I=x1(_w,_D);u1 _J=x1(_C,_E);u1 _K=x1(_r,_E);u1 _L=x1(_n,_C);u1 _M=x1(_f,_A);u1 _N=x1(_p,_B);u1 _O=x1(_A,_C);u1 _P=x1(_q,_A);u1 _Q=x1(_k,_F);u1 _R=x1(_s,_K);u1 _S=x1(_l,_Q);u1 _T=a1(_f,_A);u1 _U=a1(_G,_I);u1 _V=a1(Z0(_j),Z0(_J));u1 _W=x1(_k,_V);u1 _X=x1(_w,_U);u1 _Y=x1(_g,_T);u1 _Z=x1(_t,_W);u1 _aa=x1(_x,_X);u1 _ab=x1(_d,_Z);u1 _ac=x1(_Z,_aa);u1 _ad=x1(_J,_aa);u1 _ae=x1(_Y,_S);u1 _af=x1(_Y,_ac);u1 _ag=x1(_B,_af);u1 _ah=a1(Z0(_X),Z0(_x));u1 _ai=x1(_y,_ah);u1 _aj=a1(_H,Z0(_ai));u1 _ak=x1(_z,_aj);u1 _al=x1(_y,_ak);u1 _am=x1(_D,_al);u1 _an=x1(_G,_am);u1 _ao=x1(_F,_an);u1 _ap=x1(_M,_an);u1 _aq=x1(_aa,_ao);u1 _ar=x1(_E,_ap);u1 _as=x1(_R,_ap);u1 _at=x1(_aa,_ap);u1 _av=x1(_N,_at);u1 _aw=a1(Z0(_m),Z0(_ao));u1 _ax=a1(Z0(_ar),Z0(_s));u1 _ay=x1(_n,_aw);u1 _az=x1(_t,_ax);u1 _aA=x1(_ax,_ae);u1 _aB=x1(_ai,_aA);u1 _aC=x1(_ax,_ag);u1 _aD=x1(_A,_aC);u1 _aE=x1(_L,_aC);u1 _aF=x1(_p,_aD);u1 _aG=x1(_K,_aD);u1 _aH=x1(_aq,_aE);u1 _aI=x1(_aw,_aH);u1 _aJ=x1(_I,_aH);u1 _aK=x1(_aD,_aI);u1 _aL=x1(_o,_aJ);u1 _aM=x1(_k,_aK);u1 _aN=x1(_l,_aL);u1 _aO=x1(_f,_aN);u1 _aP=x1(_E,_aO);u1 _aQ=x1(_V,_aP);u1 _aR=a1(_aM,Z0(_W));u1 _aS=a1(_ac,Z0(_az));u1 _aT=a1(_aE,Z0(_ay));u1 _aU=a1(Z0(_av),_aF);u1 _aV=x1(_p,_aU);u1 _aW=x1(_v,_aS);u1 _aX=x1(_aR,_aT);u1 _aY=x1(_q,_aV);u1 _aZ=x1(_aR,_aV);u1 _ba=x1(_aW,_ab);u1 _bb=x1(_aZ,_aB);u1 _bc=x1(_aW,_bb);u1 _bd=x1(_aX,_aQ);u1 _be=x1(_b,_c);u1 _bf=x1(_b,_aq);u1 _bg=x1(_c,_aI);u1 _bh=x1(_B,_bg);u1 _bi=x1(_O,_bh);u1 _bj=x1(_ba,_bg);u1 _a11_0=a1(_bd,_bf);u1 _bk=x1(_a11_0,_be);u1 _bl=x1(_bk,_ad);u1 _bm=x1(_az,_bl);u1 _bn=x1(_P,_bm);u1 _bo=x1(_bl,_bc);u1 _a12_0=a1(Z0(_bn),_aY);u1 _a13_0=a1(Z0(_bi),_bk);u1 _bp=x1(_r,_a12_0);u1 _bq=x1(_q,_bp);u1 _br=x1(_bp,_bo);u1 _a14_0=a1(Z0(_aG),_bq);u1 _c0_0=Z0(_br);u1 _c1_0=x1(_a13_0,Z0(_bj));u1 _c2_0=x1(_a14_0,_as);u1 _p_cur_0=a1(Z0(o1(_c0_0,_c1_0)),Z0(_c2_0));u1 _c2_flp_0=x1(a1(_aG,Z0(_bq)),Z0(_as));u1 _p_flp_0=a1((b),a1(Z0(o1(Z0(_c0_0),_c1_0)),Z0(_c2_flp_0)));if(o1(_p_cur_0,_p_flp_0)){a;u1 _bs=x1(_x,_U);u1 _bt=x1(_g,_B);u1 _bv=x1(_k,_t);u1 _bw=x1(_C,_D);u1 _bx=x1(_p,_A);u1 _by=x1(_n,_o);u1 _bz=x1(_A,_C);u1 _bA=x1(_h,_b);u1 _bB=x1(_p,_t);u1 _bC=x1(_E,_bt);u1 _bD=x1(_T,_bv);u1 _bE=x1(_F,_bv);u1 _bF=x1(_b,_bw);u1 _bG=x1(_B,_bx);u1 _bH=x1(_i,_bx);u1 _bI=x1(_a,_by);u1 _bJ=x1(_w,_V);u1 _bK=x1(_bz,_V);u1 _bL=x1(_f,_bC);u1 _bM=x1(_bB,_bC);u1 _bN=a1(_bC,_Y);u1 _bO=x1(_bE,_bF);u1 _bP=x1(_J,_bG);u1 _bQ=x1(_J,_bH);u1 _bR=x1(_bF,_bs);u1 _bS=x1(_h,_bN);u1 _bT=x1(_bJ,_bO);u1 _bU=x1(_bA,_bP);u1 _bV=x1(_bD,_bQ);u1 _bW=x1(_bM,_bR);u1 _bX=x1(_g,_bS);u1 _bY=x1(_W,_bU);u1 _bZ=x1(_bN,_bV);u1 _ca=x1(_bS,_bW);u1 _cb=x1(_z,_aj);u1 _cc=x1(_ah,_cb);u1 _cd=x1(_F,_al);u1 _ce=x1(_bK,_al);u1 _cf=x1(_bL,_cd);u1 _cg=x1(_bZ,_cd);u1 _ch=x1(_bD,_ax);u1 _ci=x1(_bT,_ax);u1 _cj=x1(_cf,_ch);u1 _ck=x1(_v,_aS);u1 _cl=x1(_b,_cj);u1 _cm=x1(_l,_aR);u1 _cn=x1(_cg,_cm);u1 _co=x1(_by,_aT);u1 _cp=x1(_ci,_aT);u1 _cq=x1(_q,_aU);u1 _cr=x1(_cm,_co);u1 _cs=x1(_bY,_cq);u1 _ct=x1(_ck,_cq);u1 _cv=x1(_a,_cr);u1 _cw=x1(_ca,_ct);u1 _cx=x1(_cn,_ct);u1 _cy=x1(_ce,_cv);u1 _cz=x1(_cl,_cv);u1 _cA=x1(_ay,_cw);u1 _cB=x1(_bI,_cw);u1 _cC=x1(_c,_a11_0);u1 _cD=x1(_cs,_cC);u1 _cE=x1(_cc,_cC);u1 _cF=a1(_bX,Z0(_cD));u1 _cG=x1(_aw,_cE);u1 _cH=x1(_cA,_cE);u1 _cI=x1(_cx,_cF);u1 _cJ=x1(_cp,_cG);u1 _cK=x1(_cB,_cG);u1 _cL=a1(_cy,_cH);u1 _cM=a1(_co,Z0(_cJ));u1 _cN=x1(_cz,_cL);u1 _cO=x1(_cK,_cM);u1 _cP=o1(Z0(_cI),_cO);u1 _cQ=o1(_cN,_cP);u1 JP=Z0(_cQ);(d)=a1(_p_cur_0,JP);(e)=a1(_p_flp_0,JP);}if((c)){u1 _ry11_1=Z0(_b),_ry12_1=x1(_c,_ry11_1);u1 _cR=x1(_ry11_1,_ry12_1);u1 _cS=x1(_ry11_1,_aq);u1 _cT=x1(_ry12_1,_aI);u1 _cU=x1(_B,_cT);u1 _cV=x1(_O,_cU);u1 _cW=x1(_ba,_cT);u1 _a11_1=a1(_bd,_cS);u1 _cX=x1(_a11_1,_cR);u1 _cY=x1(_cX,_ad);u1 _cZ=x1(_az,_cY);u1 _da=x1(_P,_cZ);u1 _db=x1(_cY,_bc);u1 _a12_1=a1(Z0(_da),_aY);u1 _a13_1=a1(Z0(_cV),_cX);u1 _dc=x1(_r,_a12_1);u1 Uv=x1(_q,_dc);u1 _de=x1(_dc,_db);u1 _a14_1=a1(Z0(_aG),Uv);u1 _c0_1=Z0(_de);u1 _c1_1=x1(_a13_1,Z0(_cW));u1 _c2_1=x1(_a14_1,_as);u1 _p_cur_1=a1(Z0(o1(_c0_1,_c1_1)),Z0(_c2_1));u1 _c2_flp_1=x1(a1(_aG,Z0(Uv)),Z0(_as));u1 _p_flp_1=a1((b),a1(Z0(o1(Z0(_c0_1),_c1_1)),Z0(_c2_flp_1)));if(o1(_p_cur_1,_p_flp_1)){a;u1 _df=x1(_x,_U);u1 _dg=x1(_g,_B);u1 Ut=x1(_k,_t);u1 MW=x1(_C,_D);u1 Us=x1(_p,_A);u1 Ur=x1(_n,_o);u1 _dl=x1(_A,_C);u1 _dm=x1(_h,_ry11_1);u1 _dn=x1(_p,_t);u1 ST=x1(_E,_dg);u1 Uq=x1(_T,Ut);u1 _dq=x1(_F,Ut);u1 Up=x1(_ry11_1,MW);u1 _ds=x1(_B,Us);u1 IO=x1(_i,Us);u1 _dv=x1(_a,Ur);u1 _dw=x1(_w,_V);u1 _dx=x1(_dl,_V);u1 _dy=x1(_f,ST);u1 _dz=x1(_dn,ST);u1 Uz=a1(ST,_Y);u1 _dB=x1(_dq,Up);u1 _dC=x1(_J,_ds);u1 _dD=x1(_J,IO);u1 _dE=x1(Up,_df);u1 Uy=x1(_h,Uz);u1 _dG=x1(_dw,_dB);u1 _dH=x1(_dm,_dC);u1 _dI=x1(Uq,_dD);u1 _dJ=x1(_dz,_dE);u1 _dK=x1(_g,Uy);u1 _dL=x1(_W,_dH);u1 _dM=x1(Uz,_dI);u1 _dN=x1(Uy,_dJ);u1 _dO=x1(_z,_aj);u1 _dP=x1(_ah,_dO);u1 Ux=x1(_F,_al);u1 _dR=x1(_dx,_al);u1 _dS=x1(_dy,Ux);u1 _dT=x1(_dM,Ux);u1 _dU=x1(Uq,_ax);u1 _dV=x1(_dG,_ax);u1 _dW=x1(_dS,_dU);u1 _dX=x1(_v,_aS);u1 _dY=x1(_ry11_1,_dW);u1 Uw=x1(_l,_aR);u1 _ea=x1(_dT,Uw);u1 Uo=x1(Ur,_aT);u1 _ec=x1(_dV,_aT);u1 Un=x1(_q,_aU);u1 _ee=x1(Uw,Uo);u1 P0=x1(_dL,Un);u1 Um=x1(_dX,Un);u1 Ul=x1(_a,_ee);u1 Uk=x1(_dN,Um);u1 _ej=x1(_ea,Um);u1 _ek=x1(_dR,Ul);u1 _el=x1(_dY,Ul);u1 _em=x1(_ay,Uk);u1 _en=x1(_dv,Uk);u1 Uj=x1(_ry12_1,_a11_1);u1 _ep=x1(P0,Uj);u1 Ui=x1(_dP,Uj);u1 _er=a1(_dK,Z0(_ep));u1 Uh=x1(_aw,Ui);u1 _et=x1(_em,Ui);u1 PC=x1(_ej,_er);u1 _ew=x1(_ec,Uh);u1 _ex=x1(_en,Uh);u1 _ey=a1(_ek,_et);u1 _ez=a1(Uo,Z0(_ew));u1 _eA=x1(_el,_ey);u1 _eB=x1(_ex,_ez);u1 _eC=o1(Z0(PC),_eB);u1 _eD=o1(_eA,_eC);u1 JO=Z0(_eD);(f)=a1(_p_cur_1,JO);(g)=a1(_p_flp_1,JO);}}}while(0)
#endif
#ifndef Dj
#define Dj
_AI u32 Do(u32 Ez,u8 Kp,u1 par){(void)Ez;(void)Kp;(void)par;u1 y0=_BB(Ez,0),y1=_BB(Ez,1),y2=_BB(Ez,2),y4=_BB(Ez,4),y5=_BB(Ez,5);u1 y6=_BB(Ez,6),y7=_BB(Ez,7),y8=_BB(Ez,8),y9=_BB(Ez,9),S4=_BB(Ez,11);u1 y12=_BB(Ez,12),P5=_BB(Ez,15),y16=_BB(Ez,16),y18=_BB(Ez,18),PF=_BB(Ez,19);u1 y20=_BB(Ez,20),N1=_BB(Ez,21),S2=_BB(Ez,22),P4=_BB(Ez,23),y24=_BB(Ez,24);u1 m0=_BB(Kp,0),m1=_BB(Kp,1),m2=_BB(Kp,2),m3=_BB(Kp,3),m4=_BB(Kp,4);u1 _a=x1(N1,m2);u1 _b=x1(N1,m3);u1 _c=x1(P4,m1);u1 _d=x1(m1,m4);u1 _e=x1(m2,m4);u1 _f=x1(m4,par);u1 _g=a1(y0,m0);u1 _h=x1(m3,par);u1 _i=x1(m0,m2);u1 _j=x1(P5,m1);u1 _k=x1(P5,y16);u1 _l=x1(y5,par);u1 _m=x1(S4,y12);u1 _n=x1(PF,m4);u1 _o=a1(_a,_b);u1 _p=x1(m4,_b);u1 _q=x1(y1,_d);u1 _r=x1(y0,_d);u1 _s=a1(Z0(y4),Z0(_e));u1 _t=x1(PF,_e);u1 _v=x1(y1,_g);u1 _w=x1(m3,_j);u1 _x=x1(N1,_o);u1 _y=x1(S2,_o);u1 _z=x1(_l,_r);u1 _A=x1(y5,_s);u1 _B=x1(_i,_v);u1 _C=a1(_q,_v);u1 _D=a1(Z0(S2),Z0(_x));u1 _E=x1(N1,_y);u1 _F=x1(_w,_y);u1 _G=x1(_v,_z);u1 _H=x1(PF,_A);u1 _I=x1(_d,_A);u1 _J=x1(_y,_B);u1 _K=x1(y2,_C);u1 _L=x1(P4,_D);u1 _M=x1(_h,_D);u1 _N=x1(_E,_H);u1 _O=x1(m1,_H);u1 _P=x1(_B,_H);u1 _Q=x1(m2,_H);u1 _R=x1(y20,_K);u1 _S=a1(_c,Z0(_L));u1 _T=x1(_t,_L);u1 _U=x1(m4,_O);u1 _V=x1(m2,_O);u1 _W=x1(_g,_Q);u1 _X=x1(y24,_S);u1 _Y=x1(_K,_U);u1 _Z=x1(P4,_X);u1 _aa=x1(_M,_X);u1 _ab=x1(_L,_Y);u1 _ac=x1(_h,_Z);u1 _ad=x1(_i,_Z);u1 _ae=x1(_G,_Z);u1 _af=x1(_J,_aa);u1 _ag=x1(_Q,_aa);u1 _ah=x1(_a,_ac);u1 _ai=x1(_y,_ac);u1 _aj=x1(y0,_ad);u1 _ak=x1(_s,_ad);u1 _al=x1(_l,_ad);u1 _am=a1(Z0(y7),Z0(_ah));u1 _an=x1(m2,_ai);u1 _ao=x1(m0,_ai);u1 _ap=x1(_p,_aj);u1 _aq=x1(_F,_aj);u1 _ar=x1(y8,_am);u1 _as=x1(_af,_am);u1 _at=x1(S4,_an);u1 _av=a1(Z0(y18),Z0(_ap));u1 _aw=x1(_ao,_ar);u1 _ax=x1(PF,_av);u1 _ay=x1(N1,_av);u1 _az=x1(y5,_aw);u1 _aA=x1(_A,_aw);u1 _aB=a1(_N,Z0(_ax));u1 _aC=x1(_ae,_ax);u1 _aD=x1(_y,_ay);u1 _aE=x1(_ar,_ay);u1 _aF=a1(Z0(_A),_az);u1 _aG=x1(_R,_aB);u1 _aH=x1(_H,_aD);u1 _aI=x1(_v,_aD);u1 _aJ=x1(y1,_aD);u1 _aK=x1(_n,_aD);u1 _aL=x1(_ac,_aE);u1 _aM=x1(_ag,_aE);u1 _aN=x1(y6,_aF);u1 _aO=x1(_O,_aI);u1 _aP=x1(_T,_aI);u1 _aQ=x1(_ab,_aJ);u1 _aR=x1(_aG,_aJ);u1 _aS=x1(_P,_aL);u1 _aT=x1(_V,_aL);u1 _aU=x1(m0,_aO);u1 _aV=x1(m2,_aO);u1 _aW=x1(_e,_aO);u1 _aX=x1(_aN,_aR);u1 _aY=x1(P5,_aU);u1 _aZ=x1(m4,_aU);u1 _ba=x1(y8,_aV);u1 _bb=x1(y5,_aX);u1 _bc=x1(_al,_aX);u1 _bd=a1(Z0(_aq),_aY);u1 _be=a1(Z0(_ar),_ba);u1 _bf=x1(_k,_bd);u1 _bg=x1(y9,_be);u1 _bh=x1(_aG,_bf);u1 _bi=x1(_aQ,_bf);u1 _bj=x1(_I,_bf);u1 _bk=x1(y8,_bg);u1 _bl=x1(_as,_bg);u1 _bm=x1(_aN,_bk);u1 _bn=x1(_aP,_bk);u1 _bo=x1(_W,_bk);u1 _bp=x1(_A,_bk);u1 _bq=x1(_bf,_bl);u1 _br=x1(_ak,_bm);u1 _bs=x1(_aC,_bm);u1 _bt=x1(_bh,_bo);u1 _bv=x1(_aR,_bp);u1 _bw=x1(m4,_br);u1 _bx=a1(_at,_bs);u1 _by=x1(_m,_bx);u1 _bz=x1(_i,_by);u1 _bA=x1(_aM,_by);u1 _bB=x1(_bv,_by);u1 _bC=x1(_aT,_by);u1 _bD=x1(_bc,_by);u1 _bE=x1(_aK,_bz);u1 _bF=x1(_bj,_bz);u1 _bG=x1(_bb,_bz);return CA(Z0(_aw),_bn,Z0(_bD),_aW,Z0(_bC),Z0(_bB),m0,_d,Z0(_bF),_f,_e,_aA,Z0(_bt),_ah,_aV,_bA,_br,_an,Z0(_aS),_bq,_bw,_aU,Z0(_bE),Z0(_aZ),_ap,_aH,Z0(_bi),m2,_E,m1,Z0(_bG),m4);}
#endif
_AI u1 step18_ok(u32 w18){u32 _cd=Z1(h941_da_o_at(DD),(((u32)(Dk)<<7)|((u32)(Fi)<<10)|((u32)(Fi)<<27)));u32 dl=select32(pO,Z2(_cd,0x00200000u),_cd);u32 el17=Z1(V86_S18_E17,dl),er17=Z1(V86_S18_E17P,dl),L0=Z1(V86_S18_A17,dl);u32 e18b=Z1(Z1(V86_S18_E18_BASE,Z2(CP(el17),H939_S1_EL17_0)),Z2(Ct(el17,V86_S18_E16,H939_EL15),H939_CH_EL17_0));u32 PS=Z2(Z1(C9(L0),CG(L0,V86_S18_A16,H939_AL15)),H939_AL14);u32 e18=Z1(e18b,w18),SP=Z1(Z1(e18b,PS),w18);u32 dch19=Z2(Ct(e18,er17,V86_S18_E16P),Ct(e18,el17,V86_S18_E16));u32 dt1_19=Z1(V86_S18_DE15,dch19);if(Z1(V86_S18_DA15,dt1_19)!=V86_S18_DE19_TGT){return 0;}u32 OT=Z1(SP,V86_S18_DA18);u32 dt2_19=Z1(Z2(C9(OT),C9(SP)),Z2(CG(OT,L0,V86_S18_A16P),CG(SP,L0,V86_S18_A16)));if(Z1(dt1_19,dt2_19)!=V86_S18_DA19_TGT){return 0;}return 1;}De u1 test_verified_good_pair(u32 a0,u32 a1,u32 a2,u32 a3){if(CNT_G1>=V86_CAP_G1){_Z9}CNT_G1=Z1(CNT_G1,1u);static cv_slot_t JH;static cv_b0_t PT;static u32 Ii,cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7,e0,e1,e2,e3,e4,e5,e6,e7,m0,m1,m2,m3,m4,m5,m6,m7,m8,m9,Mo,Mn;static u256_t Ga,Gi,GP,SC,SB,dx,dy;JH=EF;PT=Dx;Ii=Z1(Hp,Ih);Ga=u256_mk4(Co.b0_hi_base.w0,Co.b0_hi_base.w1,Co.b0_hi_base.w2,pk2(Co.w14,Ii));cv0=JH.cv0;cv1=JH.cv1;cv2=JH.cv2;cv3=PT.cv3;cv4=JH.cv4;cv5=JH.cv5;cv6=PT.cv6;cv7=PT.cv7;e0=Z2(Z2(Z1(a0,cv3),C9(cv0)),CG(cv0,cv1,cv2));e1=Z2(Z2(Z1(a1,cv2),C9(a0)),CG(a0,cv0,cv1));e2=Z2(Z2(Z1(a2,cv1),C9(a1)),CG(a1,a0,cv0));e3=Z2(Z2(Z1(a3,cv0),C9(a2)),CG(a2,a1,a0));e4=Z2(Z2(Z1(V86_CORE_A4,a0),C9(a3)),CG(a3,a2,a1));e5=Z2(Z2(Z1(V86_CORE_A5,a1),C9(V86_CORE_A4)),CG(V86_CORE_A4,a3,a2));e6=Z2(Z2(Z1(V86_CORE_A6,a2),C9(V86_CORE_A5)),CG(V86_CORE_A5,V86_CORE_A4,a3));e7=Z2(Z2(Z1(V86_CORE_A7,a3),C9(V86_CORE_A6)),CG(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));m0=Z2(Z2(Z2(Z2(Z2(e0,cv3),cv7),CP(cv4)),Ct(cv4,cv5,cv6)),0x428a2f98u);m1=Z2(Z2(Z2(Z2(Z2(e1,cv2),cv6),CP(e0)),Ct(e0,cv4,cv5)),0x71374491u);m2=Z2(Z2(Z2(Z2(Z2(e2,cv1),cv5),CP(e1)),Ct(e1,e0,cv4)),0xb5c0fbcfu);m3=Z2(Z2(Z2(Z2(Z2(e3,cv0),cv4),CP(e2)),Ct(e2,e1,e0)),0xe9b5dba5u);m4=Z2(Z2(Z2(Z2(Z2(e4,a0),e0),CP(e3)),Ct(e3,e2,e1)),0x3956c25bu);m5=Z2(Z2(Z2(Z2(Z2(e5,a1),e1),CP(e4)),Ct(e4,e3,e2)),0x59f111f1u);m6=Z2(Z2(Z2(Z2(Z2(e6,a2),e2),CP(e5)),Ct(e5,e4,e3)),0x923f82a4u);m7=Z2(Z2(Z2(Z2(Z2(e7,a3),e3),CP(e6)),Ct(e6,e5,e4)),0xab1c5ed5u);m8=Z2(Z2(Z2(Z2(Z2(V86_CORE_E8,V86_CORE_A4),e4),CP(e7)),Ct(e7,e6,e5)),0xd807aa98u);m9=Z2(Z2(Z2(Z2(Z2(V86_CORE_E9,V86_CORE_A5),e5),CP(V86_CORE_E8)),Ct(V86_CORE_E8,e7,e6)),0x12835b01u);Mo=Z2(Z2(Z2(Z2(Z2(V86_CORE_E10,V86_CORE_A6),e6),CP(V86_CORE_E9)),Ct(V86_CORE_E9,V86_CORE_E8,e7)),0x243185beu);Mn=Z2(Z2(Z2(Z2(Z2(V86_CORE_E11,V86_CORE_A7),e7),CP(V86_CORE_E10)),Ct(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);Gi=u256_mk4(pk2(cv0,cv1),pk2(cv2,cv3),pk2(cv4,cv5),pk2(cv6,cv7));GP=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));SC=u256_mk4(pk2(m8,m9),pk2(Mo,Mn),pk2(V86_CORE_W12,V86_CORE_W13),pk2(V86_CORE_W14,V86_CORE_W15));SB=u256_mk4(pk2(Z1(m8,V86_DM8),Z1(m9,V86_DM9)),pk2(Z1(Mo,V86_DM10),Z1(Mn,V86_DM11)),pk2(Z1(V86_CORE_W12,V86_DM12),V86_CORE_W13),pk2(V86_CORE_W14,V86_CORE_W15));dx=compress39_reg(Gi,GP,SC);dy=compress39_reg(Gi,GP,SB);FX=1u;if(!u256_nz(u256_xor(dx,dy))){OUTBUF_0=Co.b0_lo;OUTBUF_1=Ga;OUTBUF_2=GP;OUTBUF_3=SC;OUTBUF_4=Co.b0_lo;OUTBUF_5=Ga;OUTBUF_6=GP;OUTBUF_7=SB;Db=1u;_Z9}_Z8}_AI u16 C0(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15){return(u16)(((u16)b0<<0)|((u16)b1<<1)|((u16)b2<<2)|((u16)b3<<3)|((u16)b4<<4)|((u16)b5<<5)|((u16)b6<<6)|((u16)b7<<7)|((u16)b8<<8)|((u16)b9<<9)|((u16)b10<<10)|((u16)b11<<11)|((u16)b12<<12)|((u16)b13<<13)|((u16)b14<<14)|((u16)b15<<15));}
#define _HX(V,I) ((u1)(((V)>>(I))&1))
#define _BI(I) u1 b##I=_HX(x,I);
#define _A0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,cy);cy=a1(_q##I,cy);
#define _A1(I) u1 _q##I=_HX(x,I),b##I=Z0(x1(_q##I,cy));cy=o1(_q##I,cy);
#define _S0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,br);br=o1(_q##I,br);
#define _S1(I) u1 _q##I=_HX(x,I),b##I=Z0(x1(_q##I,br));br=a1(_q##I,br);
_AI u32 EZ(u32 x){_BI(0)_BI(1)_BI(2)_BI(3)_BI(4)_BI(5)_BI(6)_BI(7)_BI(8)_BI(9)_BI(10)_BI(11)_BI(12)_BI(13)_BI(14)_BI(15)_BI(16)_BI(17)_BI(18)_BI(19)_BI(20)_BI(21)u1 O0=_HX(x,22),b22=Z0(O0),cy=O0;_A0(23)_A0(24)_A0(25)_A0(26)_A0(27)_A0(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);return CA(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}_AI u32 E9(u32 x){_BI(0)_BI(1)_BI(2)_BI(3)_BI(4)_BI(5)_BI(6)_BI(7)_BI(8)_BI(9)_BI(10)_BI(11)_BI(12)_BI(13)_BI(14)_BI(15)_BI(16)_BI(17)_BI(18)_BI(19)_BI(20)u1 O1=_HX(x,21),b21=Z0(O1),cy=O1;_A0(22)_A0(23)_A0(24)_A0(25)_A0(26)_A0(27)_A0(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);return CA(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}_AI u32 E1(u32 x){u1 b0=Z0(_HX(x,0));u1 b1=Z0(_HX(x,1));u1 b2=Z0(_HX(x,2));u1 b3=Z0(_HX(x,3));u1 T7=_HX(x,4),b4=T7,br=T7;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)_S0(15)_S0(16)_S1(17)_S1(18)_S1(19)_S1(20)_S1(21)_S0(22)_S0(23)_S0(24)_S0(25)_S1(26)_S1(27)_S0(28)_S0(29)_S1(30)u1 b31=Z0(x1(_HX(x,31),br));return CA(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}_AI u32 EX(u32 x){u1 O2=_HX(x,0),b0=Z0(O2),cy=O2;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)_A1(15)_A1(16)_A0(17)_A1(18)_A0(19)_A0(20)_A0(21)_A0(22)_A1(23)_A0(24)_A0(25)_A1(26)_A0(27)_A1(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);return CA(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}_AI u32 E6(u32 x){u1 O2=_HX(x,0),b0=O2,br=O2;_S0(1)_S1(2)_S0(3)_S1(4)_S0(5)_S0(6)_S0(7)_S1(8)_S1(9)_S0(10)_S0(11)_S1(12)_S0(13)_S1(14)_S1(15)_S0(16)_S1(17)_S1(18)_S1(19)_S0(20)_S0(21)_S0(22)_S1(23)_S1(24)_S0(25)_S1(26)_S0(27)_S0(28)_S0(29)_S1(30)u1 b31=Z0(x1(_HX(x,31),br));return CA(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}typedef struct{u32 err,a3,e7,e6;}s3_eval_t;typedef struct{u32 cc,co;}D6;typedef struct{u16 cc,co;}c6cc16_t;
#define _K3(I) _HX(a3,I)
#define _K7(I) _HX(e7,I)
#define _MA(I) a1(_K3(I),_HX(y,I))
#define _MO(I) o1(_K3(I),_HX(y,I))
_AI u32 Fa(u32 a3,u32 y){return CA(_MA(0),_MO(1),_MO(2),_MA(3),_MA(4),_MA(5),_MO(6),_MO(7),_MA(8),_MO(9),_MO(10),_MA(11),_MO(12),_MO(13),_MO(14),_MO(15),_MA(16),_MA(17),_MA(18),_MO(19),_MA(20),_MA(21),_MA(22),_MO(23),_MO(24),_MO(25),_MA(26),_MA(27),_MO(28),_MA(29),_MO(30),_MA(31));}_AI u32 Fb(u32 x,u32 y){return CA(_HX(x,0),_HX(x,1),_HX(y,2),_HX(x,3),_HX(y,4),_HX(y,5),_HX(x,6),_HX(x,7),_HX(y,8),_HX(y,9),_HX(y,10),_HX(y,11),_HX(y,12),_HX(y,13),_HX(y,14),_HX(x,15),_HX(x,16),_HX(y,17),_HX(x,18),_HX(x,19),_HX(y,20),_HX(y,21),_HX(x,22),_HX(y,23),_HX(y,24),_HX(x,25),_HX(y,26),_HX(x,27),_HX(y,28),_HX(y,29),_HX(y,30),_HX(x,31));}
#define _QC(n,v) u1 q##n=(v);
#define _QN not1
#define _E0(I) u1 _a##I=_HX(a,I),e##I=x1(_a##I,cy);cy=a1(_a##I,cy);
#define _E1(I) u1 _a##I=_HX(a,I),e##I=Z0(x1(_a##I,cy));cy=o1(_a##I,cy);
#define _EA4(a,b,c,d) _EA(a)_EA(b)_EA(c)_EA(d)
#define _EA(I) u1 _a##I=_HX(a,I),_c##I=_HX(c,I),_q##I=x1(_a##I,cy),e##I=x1(_q##I,_c##I);cy=x1(cy,a1(_q##I,x1(_c##I,cy)));
_AI u32 Ew(u32 a,u32 c){u1 e0=_HX(a,0);u1 _a1=_HX(a,1),e1=Z0(_a1),cy=_a1;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA4(12,13,14,15)_EA4(16,17,18,19)_EA(20)_EA(21)_EA(22)_E1(23)_EA(24)_EA(25)_EA(26)_E0(27)_E0(28)_E0(29)_E0(30)u1 e31=Z0(x1(_HX(a,31),cy));return CA(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15,e16,e17,e18,e19,e20,e21,e22,e23,e24,e25,e26,e27,e28,e29,e30,e31);}
#define _MF4(a,b,c,d) _MFC(a)_MFC(b)_MFC(c)_MFC(d)
#define _MFC(I) {u1 _m=_HX(mj,I),_c=_HX(ch,I),_p=x1(Z0(_m),_c);d##I=x1(Z0(x1(_p,br)),_HX(Dn,I));br=x1(_c,a1(_p,x1(_c,br)));}
#define _MFL(I,D) u1 D=x1(x1(x1(_HX(mj,I),_HX(ch,I)),br),_HX(Dn,I));
_AI u32 EW(u32 mj,u32 ch,u32 Dn){u1 PW=_HX(mj,0),_c0=_HX(ch,0),br=a1(Z0(PW),_c0),d0=x1(x1(PW,_c0),_HX(Dn,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27,d28,d29,d30;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MF4(13,14,15,16)_MF4(17,18,19,20)_MF4(21,22,23,24)_MF4(25,26,27,28)_MFC(29)_MFC(30)_MFL(31,d31)return CA(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27,d28,d29,d30,d31);}
#define _C6A _QC(1,x1(_K3(5),_K3(3)))_QC(2,o1(_QN(_K3(5)),_QN(_K3(3))))_QC(3,x1(_K3(15),_K3(14)))_QC(9,x1(_K3(2),_K7(2)))_QC(10,x1(q9,_K7(1)))_QC(11,a1(_QN(_K3(2)),_K7(2)))_QC(12,a1(_QN(q9),_K7(1)))_QC(13,o1(q11,q12))_QC(14,x1(_K3(3),_K7(3)))_QC(15,x1(q14,q13))_QC(16,a1(_K3(3),_K7(3)))_QC(17,a1(q14,q13))_QC(18,o1(q16,q17))_QC(19,x1(_K3(3),q18))_QC(20,a1(_K3(3),q18))_QC(21,x1(q1,q20))_QC(22,a1(_QN(q1),q20))_QC(23,x1(q2,q22))_QC(24,o1(q2,q22))_QC(25,x1(_K3(8),_K7(9)))_QC(26,x1(q25,_K3(8)))_QC(27,a1(_QN(_K3(8)),_K7(9)))_QC(28,a1(_QN(q25),_K3(8)))_QC(29,o1(q27,q28))_QC(30,x1(_K3(10),_K7(10)))_QC(31,x1(q30,q29))_QC(32,a1(_QN(_K3(10)),_K7(10)))_QC(33,a1(_QN(q30),q29))_QC(34,o1(q32,q33))_QC(35,x1(_K3(11),q34))_QC(36,a1(_QN(_K3(11)),q34))_QC(37,x1(_K3(12),q36))_QC(38,a1(_QN(_K3(12)),q36))_QC(39,x1(_K3(13),_K7(13)))_QC(40,x1(q39,q38))_QC(41,a1(_QN(_K3(13)),_K7(13)))_QC(42,a1(_QN(q39),q38))_QC(43,o1(q41,q42))_QC(44,x1(_K3(14),q43))_QC(45,a1(_K3(14),q43))_QC(46,x1(q3,_K7(15)))_QC(47,x1(q46,q45))
#define _C6B _QC(4,a1(_QN(_K3(15)),_QN(_K3(14))))_QC(5,x1(_K3(16),q4))_QC(6,o1(_QN(_K3(16)),q4))_QC(7,x1(_K3(20),_K3(18)))_QC(8,o1(_QN(_K3(20)),_QN(_K3(18))))_QC(48,a1(q3,_K7(15)))_QC(49,a1(q46,q45))_QC(50,o1(q48,q49))_QC(51,x1(q5,_K7(16)))_QC(52,x1(q51,q50))_QC(53,a1(q5,_K7(16)))_QC(54,a1(q51,q50))_QC(55,o1(q53,q54))_QC(56,x1(q6,q55))_QC(57,a1(q6,q55))_QC(58,x1(_K3(18),_K7(18)))_QC(59,x1(q58,q57))_QC(60,a1(_K3(18),_K7(18)))_QC(61,a1(q58,q57))_QC(62,o1(q60,q61))_QC(63,x1(_K3(18),q62))_QC(64,o1(_K3(18),q62))_QC(65,x1(q7,q64))_QC(66,a1(_QN(q7),q64))_QC(67,x1(q8,_K7(21)))_QC(68,x1(q67,q66))
#define _C6C _QC(69,a1(_QN(q8),_K7(21)))_QC(70,a1(_QN(q67),q66))_QC(71,o1(q69,q70))_QC(72,x1(q8,_K7(22)))_QC(73,x1(q72,q71))_QC(74,a1(q8,_K7(22)))_QC(75,a1(q72,q71))_QC(76,o1(q74,q75))_QC(77,x1(_K3(24),q76))_QC(78,a1(_K3(24),q76))_QC(79,x1(_K3(24),q78))_QC(80,o1(_QN(_K3(24)),q78))_QC(81,x1(_K3(26),q80))_QC(82,a1(_QN(_K3(26)),q80))_QC(83,x1(_K7(27),q82))_QC(84,a1(_K7(27),q82))_QC(85,x1(_K7(28),q84))_QC(86,a1(_K7(28),q84))_QC(87,x1(_K7(29),q86))_QC(88,a1(_K7(29),q86))
_AI D6 ED(u32 a3,u32 e7){_C6A _C6B _C6C return(D6){CA(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,q47,q52,q56,q59,_QN(q63),_QN(q65),_QN(q68),q73,_QN(q76),q77,q79,_QN(q81),q83,q85,q87,q88,_QN(_K7(31))),CA(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),q3,q5,q6,_K3(18),_K3(18),_QN(q7),_QN(q8),q8,1,_K3(24),_QN(_K3(24)),_QN(_K3(26)),0,0,0,0,1)};}
#undef _QN
_AI s3_eval_t s3_eval_w11(u32 w11,u32 C3,u32 a2,u32 Dn){u32 a3=E1(w11),e7=EX(a3);D6 r=ED(a3,e7);u32 e6=Ew(a2,r.co);u32 err=o32(x32(r.cc,C3),EW(Fa(a3,a2),Fb(e7,e6),Dn));return(s3_eval_t){err,a3,e7,e6};}
#define _HX(V,I) ((u1)(((V)>>(I))&1))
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
#define _QN not1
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
typedef struct{u1 Nn,cy_a,Nh,No,a3_p,c6_c,err;}S15t;typedef struct{u1 Nn,cy_a,Nh,No,q50,q4,err;}S16t;typedef struct{u1 Nn,cy_a,Nh,No,a3_18,q62,err;}S19t;typedef struct{u1 Nn,cy_a,Nh,No,q8,q66,err;}S21t;typedef struct{u32 MD,e7_lo,e6_lo;u1 KL,Mt,q4,q50,Mv,KK;}s3_st16_t;typedef struct{u32 MD,e7_lo,e6_lo;u1 b16,b17,b18,g16,g17,g18,e16,e17,e18,KL,Mt,a3_18,q63,q64,Mv,KK;}s3_st19_t;typedef struct{u32 MD,e7_lo,e6_lo;u1 b16,b17,b18,b19,b20,b21,g16,g17,g18,g19,g20,g21,e16,e17,e18,e19,e20,e21,KL,Mt,q7,q8,q66,q67,Mv,KK;}s3_st22_t;typedef struct{u16 err16;s3_st16_t st;}s3_lo16_r_t;typedef struct{u1 bad;s3_st19_t st;}s3_r19_t;typedef struct{u1 bad1920,bad21;s3_st22_t st;}s3_r22_t;typedef struct{u1 bad,br,cy,cy6,DB;s3_eval_t ev;}s3_r30_t;typedef struct{u1 bad,b31,g31,e31;}s3_r31_t;typedef struct{u1 bad,cy15,brm15;}s3_lo15_r_t;typedef struct{u1 bad,cy16,brm16;}s3_b15_r_t;typedef struct{u1 bad,cy19;}s3_16_r_t;typedef struct{u1 bad1920,bad21,cy22,brm22;}s3_19_r_t;typedef struct{u1 cy31,brm31;}s3_cb_t;_AI s3_lo15_r_t s3_eval_w11_lo15_opt(u1 NT,u1 NS,u1 NR,u1 b4,u1 b8,u1 H0,u16 C3,u16 a2,u16 Dn){
#define _k11 DB=x1(_c,a1(_p,x1(_c,DB)));
#define _k24 cg=x1(cg,a1(_q,x1(_c,cg)));
u1 PP=Z0(b4),PO=Z0(b8),nf=Z0(H0),bf=a1(b8,H0),Tw=Z0(bf);u1 cg=_HX(a2,1),e6_2,e6_4,e6_5,e6_8,e6_9,e6_10,e6_11,e6_12,e6_13,e6_14;u1 DB=NT,_d=0u,bad=0u;{u1 _a=_HX(a2,2),_c=NR,_q=x1(_a,cg);e6_2=x1(_q,_c);_k24 }cg=o1(_HX(a2,3),cg);e6_4=Z0(x1(_HX(a2,4),cg));cg=o1(_HX(a2,4),cg);{u1 _a=_HX(a2,5),_c=b4,_q=x1(_a,cg);e6_5=x1(_q,_c);_k24 }{u1 _a=_HX(a2,6),_c=PP,_q=x1(_a,cg);_k24 }cg=o1(_HX(a2,7),cg);{u1 _a=_HX(a2,8),_c=b8,_q=x1(_a,cg);e6_8=x1(_q,_c);_k24 }{u1 _a=_HX(a2,9),_c=PO,_q=x1(_a,cg);e6_9=x1(_q,_c);_k24 }{u1 _a=_HX(a2,10),_c=nf,_q=x1(_a,cg);e6_10=x1(_q,_c);_k24 }{u1 _a=_HX(a2,11),_c=H0,_q=x1(_a,cg);e6_11=x1(_q,_c);_k24 }e6_12=x1(_HX(a2,12),cg);cg=a1(_HX(a2,12),cg);e6_13=x1(_HX(a2,13),cg);cg=a1(_HX(a2,13),cg);e6_14=x1(_HX(a2,14),cg);cg=a1(_HX(a2,14),cg);{u1 _m=o1(Z0(NS),_HX(a2,1)),_c=x1(NT,NS),_p=x1(Z0(_m),_c);_k11 }{u1 _m=o1(Z0(NR),_HX(a2,2)),_c=e6_2,_p=x1(Z0(_m),_c);_k11 }{u1 _m=_HX(a2,3),_c=Z0(a1(NR,o1(NS,NT))),_p=x1(Z0(_m),_c);_k11 }{u1 _m=a1(b4,_HX(a2,4)),_c=e6_4,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,4));_k11 }bad=o1(bad,o1(_HX(C3,4),_d));{u1 _m=a1(b4,_HX(a2,5)),_c=e6_5,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,5));_k11 }bad=o1(bad,o1(x1(PP,_HX(C3,5)),_d));_d=x1(Z0(x1(o1(PP,_HX(a2,6)),DB)),_HX(Dn,6));DB=o1(Z0(o1(PP,_HX(a2,6))),DB);bad=o1(bad,o1(_HX(C3,6),_d));_d=x1(Z0(x1(_HX(a2,7),DB)),_HX(Dn,7));DB=o1(Z0(_HX(a2,7)),DB);bad=o1(bad,o1(Z0(_HX(C3,7)),_d));{u1 _m=a1(b8,_HX(a2,8)),_c=e6_8,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,8));_k11 }bad=o1(bad,o1(x1(PO,_HX(C3,8)),_d));{u1 _m=o1(PO,_HX(a2,9)),_c=e6_9,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,9));_k11 }bad=o1(bad,o1(x1(PO,_HX(C3,9)),_d));{u1 _m=o1(H0,_HX(a2,10)),_c=e6_10,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,10));_k11 }bad=o1(bad,o1(_HX(C3,10),_d));{u1 _m=a1(nf,_HX(a2,11)),_c=e6_11,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,11));_k11 }bad=o1(bad,o1(x1(Tw,_HX(C3,11)),_d));_d=x1(Z0(x1(e6_12,DB)),_HX(Dn,12));DB=a1(e6_12,DB);bad=o1(bad,o1(x1(bf,_HX(C3,12)),_d));_d=x1(Z0(x1(e6_13,DB)),_HX(Dn,13));DB=a1(e6_13,DB);bad=o1(bad,o1(x1(Tw,_HX(C3,13)),_d));{u1 _m=_HX(a2,14),_c=e6_14,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,14));_k11 }bad=o1(bad,o1(_HX(C3,14),_d));(void)_d;return(s3_lo15_r_t){bad,cg,DB};}_AI s3_b15_r_t s3_b15_opt(u1 LG,u1 cy15,u1 brm15,u16 C3,u16 a2,u16 Dn){u1 cg=cy15,DB=brm15,e6_15=0u,_d=0u,bad=0u;{u1 _a=_HX(a2,15),_c=LG,_q=x1(_a,cg);_k24 }{u1 _m=o1(LG,_HX(a2,15)),_c=Z0(LG),_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,15));_k11 }bad=o1(bad,o1(Z0(_HX(C3,15)),_d));(void)e6_15;(void)_d;return(s3_b15_r_t){bad,cg,DB};}_AI s3_16_r_t s3_chk_16_18_opt(u1 LG,u1 Ms,u1 cy16,u1 brm16,u32 C3,u32 a2,u32 Dn){u1 z=o1(LG,Ms),cg=cy16,DB=brm16,e6_16=0u,e6_17=0u,e6_18=0u,_d=0u,bad=0u;{u1 _a=_HX(a2,16),_c=Z0(Ms),_q=x1(_a,cg);_k24 }{u1 _a=_HX(a2,17),_c=o1(Z0(LG),Ms),_q=x1(_a,cg);e6_17=x1(_q,_c);_k24 }cg=a1(_HX(a2,18),cg);{u1 _m=a1(x1(LG,Ms),_HX(a2,16)),_c=Z0(Ms),_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,16));_k11 }bad=o1(bad,o1(_HX(C3,16),_d));{u1 _m=a1(a1(Z0(LG),Z0(Ms)),_HX(a2,17)),_c=e6_17,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,17));_k11 }bad=o1(bad,o1(x1(z,_HX(C3,17)),_d));_d=x1(Z0(DB),_HX(Dn,18));bad=o1(bad,o1(x1(z,_HX(C3,18)),_d));(void)e6_16;(void)e6_17;(void)e6_18;(void)_d;return(s3_16_r_t){bad,cg};}_AI s3_19_r_t s3_chk_19_21_opt(u1 LG,u1 Ms,u1 TP,u1 EY,u1 cy19,u32 C3,u32 a2,u32 Dn){u1 z=o1(LG,Ms),cg=cy19,e6_19=0u,e6_20=0u,e6_21=0u,_d=0u,bad=0u,DB=1u;cg=a1(_HX(a2,19),cg);e6_20=x1(_HX(a2,20),cg);cg=a1(_HX(a2,20),cg);e6_21=x1(_HX(a2,21),cg);cg=a1(_HX(a2,21),cg);{u1 _m=o1(Z0(TP),_HX(a2,19)),_c=Z0(TP),_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,19));_k11 }bad=o1(bad,o1(x1(z,_HX(C3,19)),_d));{u1 _m=_HX(a2,20),_c=e6_20,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,20));_k11 }bad=o1(bad,o1(x1(Z0(z),_HX(C3,20)),_d));u1 bad1920=bad;bad=0u;{u1 _m=a1(Z0(EY),_HX(a2,21)),_c=e6_21,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,21));_k11 }bad=o1(bad,o1(x1(Z0(EY),_HX(C3,21)),_d));(void)e6_19;(void)e6_20;(void)e6_21;(void)_d;return(s3_19_r_t){bad1920,bad,cg,DB};}
#define _S3M(I,C) {u1 _m=_HX(a2,I),_c=C,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,I));DB=x1(_c,a1(_p,x1(_c,DB)));}
#define _S3M_L(I,C) {u1 _m=_HX(a2,I),_c=C,_p=x1(Z0(_m),_c);_d=x1(Z0(x1(_p,DB)),_HX(Dn,I));}
#define _S3K0(I) bad=o1(bad,o1(_HX(C3,I),_d));
#define _S3K1(I) bad=o1(bad,o1(Z0(_HX(C3,I)),_d));
#define _S3B22_0 _d=x1(Z0(x1(_HX(a2,22),DB)),_HX(Dn,22));DB=o1(Z0(_HX(a2,22)),DB);
#define _S3B22_1 _d=x1(DB,_HX(Dn,22));
#define _S3G_01 cg=o1(_HX(a2,22),cg);e6_23=Z0(x1(_HX(a2,23),cg));cg=o1(_HX(a2,23),cg);e6_24=x1(_HX(a2,24),cg);cg=a1(_HX(a2,24),cg);cg=o1(_HX(a2,25),cg);
#define _S3G_23 cg=o1(_HX(a2,22),cg);e6_23=Z0(x1(_HX(a2,23),cg));cg=o1(_HX(a2,23),cg);e6_24=Z0(x1(_HX(a2,24),cg));cg=o1(_HX(a2,24),cg);cg=a1(_HX(a2,25),cg);
#define _S3GT e6_26=x1(_HX(a2,26),cg);cg=a1(_HX(a2,26),cg);cg=a1(_HX(a2,27),cg);e6_28=x1(_HX(a2,28),cg);cg=a1(_HX(a2,28),cg);e6_29=x1(_HX(a2,29),cg);cg=a1(_HX(a2,29),cg);e6_30=x1(_HX(a2,30),cg);
#define _S3T_BAD(K26) _S3M(26,e6_26)K26 _d=x1(Z0(DB),_HX(Dn,27));DB=1u;_S3K1(27)_d=x1(Z0(x1(e6_28,DB)),_HX(Dn,28));DB=a1(e6_28,DB);_S3K0(28)_S3M(29,e6_29)_S3K0(29)_S3M_L(30,e6_30)_S3K0(30)
#define _S3T_CB cg=a1(_HX(a2,30),cg);_S3M(26,e6_26)_d=x1(Z0(DB),_HX(Dn,27));DB=1u;_d=x1(Z0(x1(e6_28,DB)),_HX(Dn,28));DB=a1(e6_28,DB);_S3M(29,e6_29)_S3M(30,e6_30)
#define _d1 u1 e6_22=0u,e6_23=0u,e6_24=0u,e6_25=0u,e6_26=0u,e6_27=0u,e6_28=0u,e6_29=0u,e6_30=0u;
#define _S3_BAD(j,G,a,b,c,d,e,f,g,h,i) _AI u1 j(u1 cy22,u1 brm22,u32 C3,u32 a2,u32 Dn){u1 cg=cy22,DB=brm22,_d=0u,bad=0u;_d1 G _S3GT a e b f c g d h _S3T_BAD(i)(void)e6_22;(void)e6_23;(void)e6_24;(void)e6_25;(void)e6_26;(void)e6_27;(void)e6_28;(void)e6_29;(void)e6_30;(void)_d;(void)C3;return bad;}
#define _S3_CB(e,G,a,b,c,d) _AI s3_cb_t e(u1 cy22,u1 brm22,u32 C3,u32 a2,u32 Dn){u1 cg=cy22,DB=brm22,_d=0u;_d1 G _S3GT a b c d _S3T_CB(void)e6_22;(void)e6_23;(void)e6_24;(void)e6_25;(void)e6_26;(void)e6_27;(void)e6_28;(void)e6_29;(void)e6_30;(void)_d;(void)C3;return(s3_cb_t){cg,DB};}
#define _M23_A _S3M(23,e6_23)
#define _M24_A _S3M(24,e6_24)
#define _M25_A _d=x1(DB,_HX(Dn,25));
#define _M23_B _d=x1(Z0(x1(e6_23,DB)),_HX(Dn,23));DB=a1(e6_23,DB);
#define _M24_B _d=x1(Z0(x1(e6_24,DB)),_HX(Dn,24));DB=a1(e6_24,DB);
#define _M25_B _d=x1(Z0(x1(_HX(a2,25),DB)),_HX(Dn,25));DB=o1(Z0(_HX(a2,25)),DB);
_S3_BAD(s3_chk_22_30_bad_rk0,_S3G_01,_S3B22_0,_M23_A,_M24_A,_M25_A,_S3K0(22),_S3K0(23),_S3K1(24),_S3K0(25),_S3K1(26))_S3_BAD(s3_chk_22_30_bad_rk1,_S3G_01,_S3B22_1,_M23_A,_M24_A,_M25_A,_S3K1(22),_S3K1(23),_S3K0(24),_S3K0(25),_S3K1(26))_S3_BAD(s3_chk_22_30_bad_rk2,_S3G_23,_S3B22_0,_M23_B,_M24_B,_M25_B,_S3K0(22),_S3K0(23),_S3K0(24),_S3K0(25),_S3K1(26))_S3_BAD(s3_chk_22_30_bad_rk3,_S3G_23,_S3B22_1,_M23_B,_M24_B,_M25_B,_S3K1(22),_S3K1(23),_S3K1(24),_S3K1(25),_S3K0(26))_S3_CB(s3_chk_22_30_cybrm_rk0,_S3G_01,_S3B22_0,_M23_A,_M24_A,_M25_A)_S3_CB(s3_chk_22_30_cybrm_rk1,_S3G_01,_S3B22_1,_M23_A,_M24_A,_M25_A)_S3_CB(s3_chk_22_30_cybrm_rk2,_S3G_23,_S3B22_0,_M23_B,_M24_B,_M25_B)_S3_CB(s3_chk_22_30_cybrm_rk3,_S3G_23,_S3B22_1,_M23_B,_M24_B,_M25_B)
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
_AI s3_r31_t s3_chk_31_opt(u1 TO,u32 a2,u32 Dn,u1 cy31,u1 brm31,u32 C3){u1 b31=Z0(TO),g31=Z0(TO),e31=Z0(x1(_HX(a2,31),cy31));u1 d31=x1(x1(x1(a1(b31,_HX(a2,31)),g31),brm31),_HX(Dn,31));return(s3_r31_t){o1(x1(Z0(g31),_HX(C3,31)),d31),b31,g31,e31};}De u1 stage3_test_w11_post(u32 w11,u32 C3,u32 a2,u32 Dn,u1 is_b,u8 cur_sid){pO=is_b;C7=cur_sid;s3_eval_t PC=s3_eval_w11(w11,C3,a2,Dn);u32 a3=PC.a3,e7=PC.e7,e6=PC.e6;u32 y=NG,J8=EL,a1=Fg;if(CNT_F10_HIT>=V86_CAP_F10_HIT){CR=1u;pO=0u;_Z9}CNT_F10_HIT=Z1(CNT_F10_HIT,1u);if(pO){if(C7&1){}else{}}u32 e4=Z2(Z2(Z1(J8,V86_CORE_A4),C9(a3)),CG(a3,a2,a1));u32 e5=Z2(Z2(Z1(a1,V86_CORE_A5),C9(V86_CORE_A4)),CG(V86_CORE_A4,a3,a2));u32 w8=Z2(Z2(Z2(Z2(Z2(V86_CORE_E8,V86_CORE_A4),e4),CP(e7)),Ct(e7,e6,e5)),0xd807aa98u);if(!Fw(w8)){pO=0u;_Z8}if(CNT_S18_CHK>=V86_CAP_S18_CHK){CR=1u;pO=0u;_Z9}CNT_S18_CHK=Z1(CNT_S18_CHK,1u);if(pO){if(C7&1){}else{}}cv_slot_t JH=EF;u32 e0s=Z1(J8,JH.ce0);u32 e1=Z2(Z2(Z1(JH.cv2,a1),C9(J8)),CG(J8,JH.cv0,JH.cv1));u32 e2=Z2(Z2(Z1(a2,JH.cv1),C9(a1)),CG(a1,J8,JH.cv0));u32 c3=Z2(Z2(Z2(Z2(Z2(Z2(0u,C9(a2)),CG(a2,a1,J8)),JH.cv4),CP(e2)),Ct(e2,e1,e0s)),0xe9b5dba5u);u32 w18=Z2(Z1(Z1(IU,y),C4(Z1(a3,c3))),a3);if(!step18_ok(w18)){pO=0u;_Z8}if(test_verified_good_pair(J8,a1,a2,a3)){CR=1u;pO=0u;_Z9}pO=0u;_Z9}_AI u1 h932_kpr_ok(u32 C3,u1 b4,u1 b8,u1 EY){u1 b22=_HX(C3,22),b23=_HX(C3,23),b24=_HX(C3,24),b25=_HX(C3,25),b26=_HX(C3,26);u1 h=a1(a1(Z0(_HX(C3,30)),Z0(_HX(C3,29))),a1(Z0(_HX(C3,28)),_HX(C3,27)));u1 m=a1(Z0(x1(b22,b23)),a1(x1(b25,b26),Z0(x1(b25,a1(b22,b24)))));u1 l1=a1(a1(Z0(_HX(C3,4)),Z0(_HX(C3,6))),a1(_HX(C3,7),Z0(_HX(C3,10))));u1 l2=a1(a1(Z0(_HX(C3,14)),_HX(C3,15)),a1(Z0(_HX(C3,16)),Z0(x1(_HX(C3,5),Z0(b4)))));u1 l3=a1(a1(Z0(x1(_HX(C3,8),Z0(b8))),Z0(x1(_HX(C3,9),Z0(b8)))),a1(Z0(x1(_HX(C3,11),_HX(C3,13))),x1(_HX(C3,11),_HX(C3,12))));u1 l4=a1(a1(Z0(x1(_HX(C3,17),_HX(C3,18))),Z0(x1(_HX(C3,17),_HX(C3,19)))),a1(x1(_HX(C3,17),_HX(C3,20)),Z0(x1(_HX(C3,21),Z0(EY)))));return a1(a1(h,m),a1(a1(l1,l2),a1(l3,l4)));}
#define Ee(c,a,d,b,e,f) do{u1 _b22=_HX((b),22),_b24=_HX((b),24);u32 Md=(d);_ERC_S3MASK(CR=1u;return;);u1 Ck=0u;if(!_b22){if(_b24){Ck=s3_chk_22_30_bad_rk0((c),(a),(b),a2,Dn);}else{Ck=s3_chk_22_30_bad_rk2((c),(a),(b),a2,Dn);}}else{if(!_b24){Ck=s3_chk_22_30_bad_rk1((c),(a),(b),a2,Dn);}else{Ck=s3_chk_22_30_bad_rk3((c),(a),(b),a2,Dn);}}if(!Ck){_ERC_S3_22P(CR=1u;return;);s3_cb_t _cb;if(!_b22){if(_b24){_cb=s3_chk_22_30_cybrm_rk0((c),(a),(b),a2,Dn);}else{Md=EZ(EZ(Md));_cb=s3_chk_22_30_cybrm_rk2((c),(a),(b),a2,Dn);}}else{if(!_b24){Md=EZ(Md);_cb=s3_chk_22_30_cybrm_rk1((c),(a),(b),a2,Dn);}else{Md=EZ(EZ(EZ(Md)));_cb=s3_chk_22_30_cybrm_rk3((c),(a),(b),a2,Dn);}}u1 OP=_HX((b),31);u32 w11=Md;if(OP){w11=o32(Md,0x80000000u);}_ERC_S3MASK(CR=1u;return;);s3_r31_t NC=s3_chk_31_opt(OP,a2,Dn,_cb.cy31,_cb.brm31,(b));if(!NC.bad){if(Z0(x1(NC.e31,NC.g31))){if(stage3_test_w11_post(w11,(b),a2,Dn,(e),(f))){return;}}}}}while(0)
_AI void stage3_check_y(void){u32 y=NG,kp=MY,Ix=Dt,Dn=EP;u8 HY=C7;u1 doA=Lw,doB=Lv;u32 a2=MZ,C3=S2_C3,Nf=S2_NF;(void)y;(void)kp;(void)Ix;u1 EY=(u1)(HY&1),KH=_BB(HY,1),_b4k=1u,_b8k=Z0(KH);u8 _sk=0xffu;u8 _a20=b8((u1)(a2&1)),_a21=b8(_BB(a2,1)),_a22=b8(_BB(a2,2)),_a23=b8(_BB(a2,3));u8 _f0=b8((u1)(Dn&1)),_f1=b8(_BB(Dn,1)),_f2=b8(_BB(Dn,2)),_f3=b8(_BB(Dn,3));u8 _m43_0=a8(_a20,0x55u),bad=x8(x8(0xaau,_m43_0),_f0);u8 _m43_1=o8(_a21,0x33u),_t5_1=0xccu;bad=o8(bad,x8(x8(_t5_1,_m43_1),_f1));u8 _cfb=x8(0x66u,a8(_t5_1,x8(0x66u,n8(_m43_1))));u8 _e6_2=x8(x8(0xf0u,_a22),_a21),_m43_2=o8(_a22,0x0fu),_t5_2=x8(_e6_2,_cfb);bad=o8(bad,x8(x8(_t5_2,_m43_2),_f2));u8 _cfb3=x8(_e6_2,a8(_t5_2,x8(_e6_2,n8(_m43_2))));bad=o8(bad,x8(x8(x8(0x1fu,_cfb3),_a23),_f3));u8 F6=0x66u;if(_BB(HY,4)){F6=0x88u;}else if(_BB(HY,3)){F6=0x11u;}u8 FH=a8(a8(_sk,n8(bad)),F6);if(!nz8_u1(FH)){return;}u1 b4=_b4k,b8=_b8k;while(nz8_u1(FH)){_ERC_S3LANE(CR=1u;return;);u8 Ne=EM(FH);u1 Jo=(u1)(FH&1),Kq=_BB(FH,1),LK=_BB(FH,2),Jg=_BB(FH,3),LJ=_BB(FH,4),LI=_BB(FH,5),LH=_BB(FH,6),L3=_BB(FH,7);u1 Pb=Jo,Pa=o1(Pb,Kq),O9=o1(Pa,LK),O8=o1(O9,Jg),O7=o1(O8,LJ),O6=o1(O7,LI),_sp6=o1(O6,LH);FH=(u8)(((u8)a1(Kq,Pb)<<1)|((u8)a1(LK,Pa)<<2)|((u8)a1(Jg,O9)<<3)|((u8)a1(LJ,O8)<<4)|((u8)a1(LI,O7)<<5)|((u8)a1(LH,O6)<<6)|((u8)a1(L3,_sp6)<<7));u1 NT=(u1)(Ne&1),NS=_BB(Ne,1),NR=_BB(Ne,2);u8 Je=1u;if(KH){Je=3u;}u1 H0=0;while((u1)(Je&1)){_ERC_S3MASK_LO(CR=1u;return;);s3_lo15_r_t NE=s3_eval_w11_lo15_opt(NT,NS,NR,b4,b8,H0,(u16)C3,(u16)a2,(u16)Dn);if(!NE.bad){u8 KG=3;u1 Jd=0;while((u1)(KG&1)){_ERC_S3MASK_LO(CR=1u;return;);s3_b15_r_t _b15=s3_b15_opt(Jd,NE.cy15,NE.brm15,(u16)C3,(u16)a2,(u16)Dn);if(!_b15.bad){u8 Op=3;u1 J7=0;while((u1)(Op&1)){_ERC_S3MASK(CR=1u;return;);s3_16_r_t H3=s3_chk_16_18_opt(Jd,J7,_b15.cy16,_b15.brm16,C3,a2,Dn);if(!H3.bad){u8 Or=3;u1 KI=0;while((u1)(Or&1)){_ERC_S3MASK(CR=1u;return;);s3_19_r_t L5=s3_chk_19_21_opt(Jd,J7,KI,EY,H3.cy19,C3,a2,Dn);if(!L5.bad1920){u32 N2=CA(NT,NS,NR,0u,b4,0u,0u,1u,b8,0u,H0,0,0,0u,1u,Jd,J7,0u,1u,KI,0u,EY,1u,1u,1,0,1u,0u,1u,0u,0u,0u);if(a1(doA,Z0(FX))){if(!L5.bad21){Ee(L5.cy22,L5.brm22,N2,C3,0u,HY);}}if(a1(doB,Z0(FX))){_ERC_S3MASK(CR=1u;return;);s3_19_r_t KY=s3_chk_19_21_opt(Jd,J7,KI,Z0(EY),H3.cy19,Nf,a2,Dn);if(!KY.bad21){u32 w19B=x32(N2,0x00200000u);Ee(KY.cy22,KY.brm22,w19B,Nf,1u,(u8)(HY^1));}}}KI=Z0(KI);Or>>=1;}}J7=Z0(J7);Op>>=1;}}Jd=Z0(Jd);KG>>=1;}}H0=Z0(H0);Je>>=1;}}return;}
typedef u8 u4_t;
_AI u4_t u4_x(u4_t a,u4_t b){return(u4_t)((a^b)&15u);}
_AI u4_t u4_a(u4_t a,u4_t b){return(u4_t)((a&b)&15u);}
_AI u4_t u4_o(u4_t a,u4_t b){return(u4_t)((a|b)&15u);}
_AI u4_t u4_n(u4_t a){return(u4_t)((a^15u)&15u);}
_AI u4_t u4_b(u1 s){return(u4_t)((s&1u)*15u);}
_AI u4_t Eo(u8 v){return(u4_t)(v&15u);}
_AI u4_t CX(u8 v){return(u4_t)((v>>4)&15u);}
_AI u8 Ds(u4_t a,u4_t b){return(u8)((a&15u)|((b&15u)<<4));}

_AI u32 CA22(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21){return (u32)b0|((u32)b1<<1)|((u32)b2<<2)|((u32)b3<<3)|((u32)b4<<4)|((u32)b5<<5)|((u32)b6<<6)|((u32)b7<<7)|((u32)b8<<8)|((u32)b9<<9)|((u32)b10<<10)|((u32)b11<<11)|((u32)b12<<12)|((u32)b13<<13)|((u32)b14<<14)|((u32)b15<<15)|((u32)b16<<16)|((u32)b17<<17)|((u32)b18<<18)|((u32)b19<<19)|((u32)b20<<20)|((u32)b21<<21);}
#define _K0(I) u1 q##I=(u1)((x>>I##u)&1),b##I=x1(q##I,cy);cy=a1(q##I,cy);
#define _K1(I) u1 q##I=(u1)((x>>I##u)&1),b##I=Z0(x1(q##I,cy));cy=o1(q##I,cy);
#define _KP return CA(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);
#define _KP22 return CA22(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21);
_AI u32 DM22(u32 x){u1 xt=(u1)(x&1),b0=Z0(xt),cy=xt;_K0(1)_K0(2)_K0(3)_K1(4)_K1(5)_K1(6)_K0(7)_K1(8)_K0(9)_K1(10)_K0(11)_K1(12)_K0(13)_K1(14)_K1(15)_K1(16)_K1(17)_K1(18)_K1(19)_K1(20)u1 b21=x1(_BB(x,21),cy);_KP22}
_AI u32 Ea22(u32 x){u1 b0=(u1)(x&1),b1=_BB(x,1),b2=_BB(x,2),b3=_BB(x,3),b4=_BB(x,4),b5=_BB(x,5),b6=_BB(x,6),b7=_BB(x,7);u1 xt=_BB(x,8),b8=Z0(xt),cy=xt;_K1(9)_K0(10)_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)u1 b21=x1(_BB(x,21),cy);_KP22}
_AI u32 Dg22_1(u32 x){u1 b0=_BB(x,0),b1=_BB(x,1),b2=_BB(x,2),b3=_BB(x,3),b4=_BB(x,4),b5=_BB(x,5),b6=_BB(x,6);u1 xt=_BB(x,7),b7=Z0(xt),cy=xt;_K0(8)_K0(9)_K0(10)_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)u1 b21=x1(_BB(x,21),cy);_KP22}
_AI u32 Dg1(u32 x){u1 b0=_BB(x,0),b1=_BB(x,1),b2=_BB(x,2),b3=_BB(x,3),b4=_BB(x,4),b5=_BB(x,5),b6=_BB(x,6);u1 xt=_BB(x,7),b7=Z0(xt),cy=xt;_K0(8)_K0(9)_K0(10)_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)_K0(21)_K0(22)_K0(23)_K0(24)_K0(25)_K0(26)_K0(27)_K0(28)_K0(29)_K0(30)u1 b31=x1(_BB(x,31),cy);_KP}
_AI u32 Cz22_1(u32 x){u1 b0=_BB(x,0),b1=_BB(x,1),b2=_BB(x,2),b3=_BB(x,3),b4=_BB(x,4),b5=_BB(x,5),b6=_BB(x,6),b7=_BB(x,7),b8=_BB(x,8),b9=_BB(x,9);u1 xt=_BB(x,10),b10=Z0(xt),cy=xt;_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)u1 b21=x1(_BB(x,21),cy);_KP22}
_AI u32 Cz1(u32 x){u1 b0=_BB(x,0),b1=_BB(x,1),b2=_BB(x,2),b3=_BB(x,3),b4=_BB(x,4),b5=_BB(x,5),b6=_BB(x,6),b7=_BB(x,7),b8=_BB(x,8),b9=_BB(x,9);u1 xt=_BB(x,10),b10=Z0(xt),cy=xt;_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)_K0(21)_K0(22)_K0(23)_K0(24)_K0(25)_K0(26)u1 q=_BB(x,27),b27=Z0(x1(q,cy));cy=o1(q,cy);_K0(28)_K0(29)_K0(30)u1 b31=x1(_BB(x,31),cy);_KP}
#define _SB(I) u1 q##I=(u1)((x>>I##u)&1),b##I=x1(q##I,br);br=a1(Z0(q##I),br);
_AI u32 h939_sub_p2_21(u32 x){u1 b0=(u1)(x&1),b1=_BB(x,1),b2=_BB(x,2),b3=_BB(x,3),b4=_BB(x,4),b5=_BB(x,5),b6=_BB(x,6),b7=_BB(x,7),b8=_BB(x,8),b9=_BB(x,9),b10=_BB(x,10),b11=_BB(x,11),b12=_BB(x,12),b13=_BB(x,13),b14=_BB(x,14),b15=_BB(x,15),b16=_BB(x,16),b17=_BB(x,17),b18=_BB(x,18),b19=_BB(x,19),b20=_BB(x,20);u1 xt=_BB(x,21),b21=Z0(xt),br=b21;_SB(22)_SB(23)_SB(24)_SB(25)_SB(26)_SB(27)_SB(28)_SB(29)_SB(30)u1 b31=x1(_BB(x,31),br);_KP}
Cu void s3_dispatch_all_cores(void){stage3_check_y();}
#define _RFA(b,k) _q=(u1)((x>>b)&1u);_t=x1(_q,k);u1 _b##b=x1(_t,cy);cy=o1(a1(_q,k),a1(_t,cy));
#define _RHA(b) _q=(u1)((x>>b)&1u);u1 _b##b=x1(_q,cy);cy=a1(_q,cy);
static inline u32 _rb_add_off22(u32 x,u1 k1,u1 k2,u1 k3,u1 k4,u1 k5,u1 k6,u1 SL){u1 _b0=(u1)(x&1u),JL=_BB(x,1),_b1=x1(JL,k1),cy=a1(JL,k1),_t,_q;_RFA(2,k2)_RFA(3,k3)_RFA(4,k4)_RFA(5,k5)_RFA(6,k6)_RFA(7,k6)_RFA(8,k6)_RFA(9,k6)_RFA(10,k6)_RFA(11,k6)_RFA(12,SL)_RHA(13)_RHA(14)_RHA(15)_RHA(16)_RHA(17)_RHA(18)_RHA(19)_RHA(20)u1 _b21=x1(_BB(x,21),cy);return CA22(_b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_b9,_b10,_b11,_b12,_b13,_b14,_b15,_b16,_b17,_b18,_b19,_b20,_b21);}
static inline u32 _rb_add_off(u32 x,u1 k1,u1 k2,u1 k3,u1 k4,u1 k5,u1 k6,u1 SL){u1 _b0=(u1)(x&1u),JL=_BB(x,1),_b1=x1(JL,k1),cy=a1(JL,k1),_t,_q;_RFA(2,k2)_RFA(3,k3)_RFA(4,k4)_RFA(5,k5)_RFA(6,k6)_RFA(7,k6)_RFA(8,k6)_RFA(9,k6)_RFA(10,k6)_RFA(11,k6)_RFA(12,SL)_RHA(13)_RHA(14)_RHA(15)_RHA(16)_RHA(17)_RHA(18)_RHA(19)_RHA(20)_RHA(21)_RHA(22)_RFA(23,k1)_RHA(24)_RHA(25)_RHA(26)_RHA(27)_RHA(28)_RHA(29)_RHA(30)u1 _b31=x1(_BB(x,31),cy);return _b0|((u32)_b1<<1)|((u32)_b2<<2)|((u32)_b3<<3)|((u32)_b4<<4)|((u32)_b5<<5)|((u32)_b6<<6)|((u32)_b7<<7)|((u32)_b8<<8)|((u32)_b9<<9)|((u32)_b10<<10)|((u32)_b11<<11)|((u32)_b12<<12)|((u32)_b13<<13)|((u32)_b14<<14)|((u32)_b15<<15)|((u32)_b16<<16)|((u32)_b17<<17)|((u32)_b18<<18)|((u32)_b19<<19)|((u32)_b20<<20)|((u32)_b21<<21)|((u32)_b22<<22)|((u32)_b23<<23)|((u32)_b24<<24)|((u32)_b25<<25)|((u32)_b26<<26)|((u32)_b27<<27)|((u32)_b28<<28)|((u32)_b29<<29)|((u32)_b30<<30)|((u32)_b31<<31);}
#undef _RFA
#undef _RHA

/* Clean-room 2-tier Lazy Stage-2 v5f15 (credit: odinfree d372aa2c, 653afbd0, 2dbb7ad5, 026c2d24; 0xplemonade 470a20c0 + AXE Lazy Non-TM Demotion, K11X Elimination & Carry-XOR Collapse) */
static u8 S2_ID6;
static struct {
    u32 cw2;
    u1 cw11, cw13, cw14, cw15, cw16, cw17, cw20, cw21, cw22, cw23, cw24, cw25, cw26, cw27, kw12;
    u1 cw15x16, cw16x17, cw20x21, cw21x22, cw22x23, cw23x24, cw24x25, cw25x26, cw26x27, cw27x28;
    u1 u0, u1b, u2, u3;
    u1 d17, d23, ndtp, t12, t13, m3_is0;
    u1 ca14_0, ca14_1, c15e_0x, c15e_d, c15o_0x, c15o_d, r0_10x11, r0_11x12, r0_12x13, r0_20x21;
    u8 u4_8, u5_8, u6_8, u7_8, u8_8, c9_8, u4x8_8, u5x7_8, u6x8_8;
    /* Claw-invariant (979k) hoisted Tier-1 masks for R1 (u8) & J1 (u4_t) */
    u8 u9v_0, u10_0_b0, u10_0_b1;
    u8 m11_0_b0, m11_0_b1;
    u8 m12_8, nk12x_8;
    u4_t j_u9v, j_u10_0, j_m11_0, j_m12, j_nk12x;
    /* oi-invariant (17.6M) hoisted Tier-1 vectors for R1 (u8) & J1 (u4_t) */
    u8 oi_u15_pre, oi_v11_b, oi_u13_b, oi_c18_pre, oi_u20_0, oi_u20_1, oi_u17_b0;
    u8 oi_u21_0_b0, oi_ux_b0;
    u8 oi_u21_0_b1, oi_ux_b1;
    u4_t j_u15_pre, j_v11_b, j_u13_b, j_c18_pre, j_u20, j_u21_0, j_ux;
    u8 oi;
    u1 ot, dt0_val;
    u32 r_cur, cp0_d0, cp0_d1;
    u1 r0_9, r0_10, r0_11, r0_12, r0_13, r0_14, r0_15, r0_16, r0_17, r0_18, r0_19, r0_20, r0_21;
    u1 do_dt1;
    u8 op_u18, op_u19, op_w12p, op_z5u68, op_nq0, op_nq_d, op_c20x_0, op_c20_d;
    u4_t j_u18, j_u19, j_w12p, j_z5u68, j_nq0, j_nq_d, j_c20x_0, j_c20_d;
    u8 z7, z8, c9z;
    u1 r1_b9, a_ey, a_na21, a_u10, a_u11, a_u12, a_u13, a_u14b, a_u15, a_u16, a_u17, a_u21, a_u22, a_u23, a_u24, a_u27, a_u28, a_u29, a_u30, a_u31;
} gS2;

#define _ID1(X) (X)
#define _FA1_R(A, R, CI, S, CO) do { u1 _fa_a = (A), _fa_r = (R), _fa_x = x1(_fa_a, (CI)); (S) = x1(_fa_x, _fa_r); (CO) = x1(_fa_a, a1(_fa_x, x1(_fa_a, _fa_r))); } while(0)
#define _FA8_R(A, R, CI, S, CO) do { u8 _rm = b8(R), _a = (A), _x = x8(_a, (CI)); (S) = x8(_x, _rm); (CO) = x8(_a, a8(_x, x8(_a, _rm))); } while(0)
#define _FA4_R(A, R, CI, S, CO) do { u4_t _rm = u4_b(R), _a = (A), _x = u4_x(_a, (CI)); (S) = u4_x(_x, _rm); (CO) = u4_x(_a, u4_a(_x, u4_x(_a, _rm))); } while(0)

#define _S2_A28_FN_BODY(K, K8, ERC_F10, CP0_EXPR, DT_EXPR, ISJ_CONST, B8K_CONST, BU9_EXPR, BU20_EXPR) \
    u1 _ey = gS2.a_ey, _na21 = gS2.a_na21; \
    u1 _u10 = gS2.a_u10, _u11 = gS2.a_u11, _u12 = gS2.a_u12, _u13 = gS2.a_u13; \
    u1 _u14b = gS2.a_u14b, _u15 = gS2.a_u15, _u16 = gS2.a_u16, _u17 = gS2.a_u17; \
    u1 _u18 = _BB(gS2.op_u18, K8), _u19 = _BB(gS2.op_u19, K8), _u20 = (BU20_EXPR), _u21 = gS2.a_u21; \
    u1 _u22 = gS2.a_u22, _u23 = gS2.a_u23, _u24 = gS2.a_u24; \
    u1 _u25 = x1(x1(_u10, _BB(gS2.z7, K)), _u14b); \
    u1 _u26 = x1(x1(_BB(gS2.z8, K), _u15), _u11); \
    u32 _w2 = CA(gS2.u0, gS2.u1b, gS2.u2, gS2.u3, _BB(gS2.u4_8, K8), _BB(gS2.u5_8, K8), _BB(gS2.u6_8, K8), _BB(gS2.u7_8, K8), _BB(gS2.u8_8, K8), (BU9_EXPR), _u10, _u11, _u12, _u13, _u14b, _u15, _u16, _u17, _u18, _u19, _u20, _u21, _u22, _u23, _u24, _u25, _u26, gS2.a_u27, gS2.a_u28, gS2.a_u29, gS2.a_u30, gS2.a_u31); \
    u32 _w10_ak = Z2((CP0_EXPR), C4(_w2)); \
    u1 _b31w = _BB(_w10_ak, 31); \
    u1 _x2016 = x1(x1(_BB(_w10_ak, 20), _BB(_w10_ak, 16)), _b31w); \
    u1 _x1027 = x1(x1(_BB(_w10_ak, 10), _BB(_w10_ak, 27)), _b31w); \
    u1 _x314  = x1(x1(_BB(_w10_ak, 3),  _BB(_w10_ak, 14)), _b31w); \
    u1 _pak = a1(o1(Z0(_ey), _na21), a1(Z0(_x2016), a1(Z0(_x1027), Z0(_x314)))); \
    u1 _bor27 = Z0(o1(o1(o1(_BB(_w10_ak, 21), _BB(_w10_ak, 22)), o1(_BB(_w10_ak, 23), _BB(_w10_ak, 24))), o1(_BB(_w10_ak, 25), _BB(_w10_ak, 26)))); \
    u1 _bor31 = a1(_bor27, Z0(o1(o1(_BB(_w10_ak, 27), _BB(_w10_ak, 28)), o1(_BB(_w10_ak, 29), _BB(_w10_ak, 30))))); \
    u1 _b27x31 = x1(_bor27, _bor31); \
    u1 _pbk = a1(o1(_ey, _na21), a1(Z0(x1(_x2016, _bor31)), a1(Z0(x1(_x1027, _b27x31)), Z0(x1(_x314, _bor31))))); \
    if (o1(_pak, _pbk)) { \
        ERC_F10(_Z9); \
        u32 _a2 = Z1(_w2, gS2.cw2), _kp = Z1(_w10_ak, _a2); \
        u1 _rawA = a1(_pak, Z0(_BB(_kp, 30))); \
        u32 _kpB = h939_sub_p2_21(_kp); \
        u1 _rawB = a1(_pbk, Z0(_BB(_kpB, 30))); \
        if (o1(_rawA, _rawB)) { \
            _ERC_S2_KPR(_Z9); \
            u32 _C3 = E6(_kp), _Nf = E9(_C3); \
            u1 _doA = a1(_rawA, h932_kpr_ok(_C3, 1u, (B8K_CONST), _ey)); \
            u1 _doB = a1(a1(_rawB, Z0(x1(_BB(_C3, 22), _BB(_C3, 23)))), h932_kpr_ok(_Nf, 1u, (B8K_CONST), Z0(_ey))); \
            if (o1(_doA, _doB)) { \
                _ERC_S3_KP(_Z9); \
                Fi = (DT_EXPR); \
                Dk = gS2.ot; \
                DD = gS2.oi; \
                NG = _w2; \
                MY = _kp; \
                MZ = _a2; \
                Lw = _doA; \
                Lv = _doB; \
                S2_C3 = _C3; \
                S2_NF = _Nf; \
                C7 = (u8)(((u8)(ISJ_CONST) << 1u) | (u8)_ey); \
                s3_dispatch_all_cores(); \
                if (CR) { _Z9 } \
            } \
        } \
    } \
    _Z8

#define _DEF_A28_R1(K) \
    _Y1 u1 s2_a28_r1_d0_##K(void) { _S2_A28_FN_BODY(K, K, _ERC_F10_R0, gS2.cp0_d0, gS2.dt0_val, 0u, 1u, x1(_BB(gS2.u9v_0, K), gS2.r1_b9), x1(_BB(gS2.oi_u20_0, K), gS2.r1_b9)) } \
    _Y1 u1 s2_a28_r1_d1_##K(void) { _S2_A28_FN_BODY(K, K, _ERC_F10_R1, gS2.cp0_d1, 1u,          0u, 1u, x1(_BB(gS2.u9v_0, K), gS2.r1_b9), x1(_BB(gS2.oi_u20_0, K), gS2.r1_b9)) }
#define _DEF_A28_J1(K, K8) \
    _Y1 u1 s2_a28_j1_d0_##K(void) { _S2_A28_FN_BODY(K, K8, _ERC_F10_J0, gS2.cp0_d0, gS2.dt0_val, 1u, 0u, _BB(gS2.u9v_0, K8), _BB(gS2.oi_u20_0, K8)) } \
    _Y1 u1 s2_a28_j1_d1_##K(void) { _S2_A28_FN_BODY(K, K8, _ERC_F10_J1, gS2.cp0_d1, 1u,          1u, 0u, _BB(gS2.u9v_0, K8), _BB(gS2.oi_u20_0, K8)) }
_DEF_A28_R1(0) _DEF_A28_R1(1) _DEF_A28_R1(2) _DEF_A28_R1(3) _DEF_A28_R1(4) _DEF_A28_R1(5) _DEF_A28_R1(6) _DEF_A28_R1(7)
_DEF_A28_J1(0, 4) _DEF_A28_J1(1, 5) _DEF_A28_J1(2, 6) _DEF_A28_J1(3, 7)

#define _S2_A28_CALL(ERC_A28, FN_A28, INV_EY, INV_B9, K, K8, U28_V, Z11_V, Z12_V, Z13_V) \
    ERC_A28(_Z9); \
    { \
        u1 _p20 = x1(_bu20, R20); \
        u1 _cy21x = x1(gS2.r0_20x21, a1(_p20, _BB(cy20_xr20, K))); \
        u1 _u17bx = INV_B9(x1(_BB(gS2.oi_u17_b0, K8), _bu21_0)); \
        u1 _is_b = x1(x1(x1(_z10_0, _cy21x), x1(_u17bx, _bu17)), a1(a1(_BB(P20, K), _p20), _u14b)); \
        gS2.a_ey = INV_EY(_is_b); \
    } \
    gS2.a_na21 = Z0(x1(_bu21, _c21x)); \
    gS2.a_u10 = _bu10; gS2.a_u11 = _bu11; gS2.a_u12 = _bu12; gS2.a_u13 = _bu13; \
    gS2.a_u14b = _u14b; gS2.a_u15 = _bu15; gS2.a_u16 = _bu16; gS2.a_u17 = _bu17; \
    gS2.a_u21 = _bu21; gS2.a_u22 = _u22; gS2.a_u23 = _u23; gS2.a_u24 = _u24; \
    gS2.a_u27 = _u27; gS2.a_u28 = (U28_V); \
    gS2.a_u29 = x1(x1((Z11_V), _bu18), _u14b); \
    gS2.a_u30 = x1(x1((Z12_V), _bu19), _bu15); \
    gS2.a_u31 = x1(x1((Z13_V), _bu20), _bu16); \
    if (FN_A28()) { _Z9 } \
    if (FX) { _Z8 }

/* Pass-E Lane Check: INV_D is _ID1 for d=0 and Z0 for d=1; INV_B9 is _ID1 for b9=0 and Z0 for b9=1 */
#define _S2_LANE_CHK_E(ERC_DOKL, ERC_A28_0, FN_A28_0, ERC_A28_1, FN_A28_1, TM, K, K8, INV_B9, INV_D, U10_0, U20, U21_0, UX_V) do { \
    if (_BB((TM), K)) { \
        ERC_DOKL(_Z9); \
        u1 _bu13 = _BB(u13_E, K), _bu15 = _BB(u15_E, K), _bu16 = _BB(u16_E, K), _bu17 = _BB(u17_E, K); \
        u1 _u14b = R14, _d17 = gS2.d17; \
        u1 _c15x = x1(c15e_0x, a1(c15e_d, _bu13)); \
        u1 _a15 = x1(_bu15, _c15x), _c16x = x1(gS2.cw15x16, a1(x1(_bu15, gS2.cw15), _c15x)); \
        u1 _a16 = x1(_bu16, _c16x), _c17x = x1(gS2.cw16x17, a1(x1(_bu16, gS2.cw16), _c16x)); \
        u1 _a17 = x1(_bu17, _c17x), _c18 = x1(gS2.cw17, a1(x1(_bu17, gS2.cw17), _c17x)); \
        u1 _nq = x1(_BB(nq0, K), a1(_c18, _BB(nq_d, K))); \
        if (a1(o1(a1(_a15, _a16), Z0(x1(_d17, _a17))), o1(_nq, Z0(o1(_d17, _a17))))) { \
            _ERC_S2_O19(_Z9); \
            u1 _bu10_0 = _BB((U10_0), K), _bu21_0 = _BB((U21_0), K); \
            u1 _bu10 = INV_D(_bu10_0), _bu18 = _BB(u18, K), _bu19 = _BB(u19, K), _bu20 = _BB((U20), K), _bu21 = INV_D(_bu21_0); \
            u1 _c20x = x1(_BB(c20x_0, K), a1(_c18, _BB(c20_d, K))); \
            u1 _u22 = x1(x1(gS2.u1b, _bu18), _BB(z15_EA, K)); \
            u1 _u23 = x1(x1(gS2.u2,  _bu19), _BB(z16_EA, K)); \
            u1 _u24 = x1(x1(gS2.u3,  _bu20), _BB(z17_E,  K)); \
            u1 _u25 = x1(x1(_bu10, _BB(z7v, K)), _u14b); \
            u1 _c21x = x1(gS2.cw20x21, a1(x1(_bu20, gS2.cw20), _c20x)); \
            u1 _c22x = x1(gS2.cw21x22, a1(x1(_bu21, gS2.cw21), _c21x)); \
            u1 _a22 = x1(_u22, _c22x), _c23x = x1(gS2.cw22x23, a1(x1(_u22, gS2.cw22), _c22x)); \
            u1 _a23 = x1(_u23, _c23x), _c24x = x1(gS2.cw23x24, a1(x1(_u23, gS2.cw23), _c23x)); \
            u1 _a24 = x1(_u24, _c24x), _c25x = x1(gS2.cw24x25, a1(x1(_u24, gS2.cw24), _c24x)); \
            u1 _a25 = x1(_u25, _c25x); \
            u1 _bad24 = a1(o1(_a23, Z0(x1(_a22, _a24))), o1(_a24, Z0(x1(gS2.d23, _a22)))); \
            if (Z0(o1(_a25, _bad24))) { \
                _ERC_S2_O24(_Z9); \
                u1 _bu11 = x1(_BB(v11_EA, K), gS2.cw11), _bu12 = x1(_BB(w12_EA, K), gS2.kw12); \
                u1 _bc10z_xr10 = x1(x1(R9, R10), a1(INV_B9(x1(_BB(u9v_0, K), R9)), _BB(c9z_xr9, K))); \
                u1 _z10_0 = x1(_bu10_0, _bc10z_xr10), _bz10_0 = INV_D(_z10_0); \
                u1 _c26x = x1(gS2.cw25x26, a1(x1(_u25, gS2.cw25), _c25x)); \
                u1 _u26 = x1(x1(_BB(z8v, K), _bu15), _bu11); \
                u1 _u27 = x1(x1(INV_B9(_BB(z9_0, K)), _bu16), _bu12); \
                u1 _u28_0 = x1(x1(_bz10_0, _bu17), _bu13); \
                u1 _c27x = x1(gS2.cw26x27, a1(x1(_u26, gS2.cw26), _c26x)); \
                u1 _c28x = x1(gS2.cw27x28, a1(x1(_u27, gS2.cw27), _c27x)); \
                u1 _ok28_0 = Z0(x1(_u28_0, x1(_c28x, gS2.ndtp))); \
                if (o1(_ok28_0, gS2.do_dt1)) { \
                    _ERC_S2_FIN(_Z9); \
                    u1 _bc14 = INV_D(x1(_bu17, _BB((UX_V), K))); \
                    u1 _bc11x = x1(gS2.r0_10x11, a1(x1(_bu10, R10), _bc10z_xr10)); \
                    u1 _bz11_0 = x1(_bu11, _bc11x), _bc12x = x1(gS2.r0_11x12, a1(x1(_bu11, R11), _bc11x)); \
                    u1 _bz12_0 = x1(_bu12, _bc12x), _bc13x = x1(gS2.r0_12x13, a1(x1(_bu12, R12), _bc12x)); \
                    u1 _bz13_0 = x1(_bu13, _bc13x), _cy0 = x1(R13, a1(x1(_bu13, R13), _bc13x)); \
                    if (_ok28_0) { \
                        if (Z0(x1(_cy0, _bc14))) { \
                            _S2_A28_CALL(ERC_A28_0, FN_A28_0, _ID1, INV_B9, K, K8, _u28_0, _bz11_0, _bz12_0, _bz13_0); \
                        } \
                    } else { \
                        u1 _z10_11 = a1(_bz10_0, _bz11_0), _cy1 = o1(_cy0, a1(_z10_11, a1(_bz12_0, _bz13_0))); \
                        if (Z0(x1(_cy1, _bc14))) { \
                            _S2_A28_CALL(ERC_A28_1, FN_A28_1, Z0, INV_B9, K, K8, Z0(_u28_0), x1(_bz11_0, _bz10_0), x1(_bz12_0, _z10_11), x1(_bz13_0, a1(_bz12_0, _z10_11))); \
                        } \
                    } \
                } \
            } \
        } \
    } \
} while(0)

/* Pass-O Lane Check: CY_OK is Z0 for c14=0 and _ID1 for c14=1 */
#define _S2_LANE_CHK_O(ERC_DOKL, ERC_A28_0, FN_A28_0, ERC_A28_1, FN_A28_1, TM, K, K8, INV_B9, CY_OK, DVEC, U10_0, V11, W12, U13, U17, U20, U21_0, Z15, Z16, Z17) do { \
    if (_BB((TM), K)) { \
        ERC_DOKL(_Z9); \
        u1 _bu13 = _BB((U13), K), _bu15 = _BB(u15_O, K), _bu16 = _BB(u16_O, K), _bu17 = _BB((U17), K); \
        u1 _u14b = u14o, _d17 = gS2.d17; \
        u1 _c15x = x1(c15o_0x, a1(c15o_d, _bu13)); \
        u1 _a15 = x1(_bu15, _c15x), _c16x = x1(gS2.cw15x16, a1(x1(_bu15, gS2.cw15), _c15x)); \
        u1 _a16 = x1(_bu16, _c16x), _c17x = x1(gS2.cw16x17, a1(x1(_bu16, gS2.cw16), _c16x)); \
        u1 _a17 = x1(_bu17, _c17x), _c18 = x1(gS2.cw17, a1(x1(_bu17, gS2.cw17), _c17x)); \
        u1 _nq = x1(_BB(nq0, K), a1(_c18, _BB(nq_d, K))); \
        if (a1(o1(a1(_a15, _a16), Z0(x1(_d17, _a17))), o1(_nq, Z0(o1(_d17, _a17))))) { \
            _ERC_S2_O19(_Z9); \
            u1 _d = _BB((DVEC), K), _bu10_0 = _BB((U10_0), K), _bu21_0 = _BB((U21_0), K); \
            u1 _bu10 = x1(_bu10_0, _d), _bu18 = _BB(u18, K), _bu19 = _BB(u19, K), _bu20 = _BB((U20), K), _bu21 = x1(_bu21_0, _d); \
            u1 _c20x = x1(_BB(c20x_0, K), a1(_c18, _BB(c20_d, K))); \
            u1 _u22 = x1(x1(gS2.u1b, _bu18), _BB((Z15), K)); \
            u1 _u23 = x1(x1(gS2.u2,  _bu19), _BB((Z16), K)); \
            u1 _u24 = x1(x1(gS2.u3,  _bu20), _BB((Z17), K)); \
            u1 _u25 = x1(x1(_bu10, _BB(z7v, K)), _u14b); \
            u1 _c21x = x1(gS2.cw20x21, a1(x1(_bu20, gS2.cw20), _c20x)); \
            u1 _c22x = x1(gS2.cw21x22, a1(x1(_bu21, gS2.cw21), _c21x)); \
            u1 _a22 = x1(_u22, _c22x), _c23x = x1(gS2.cw22x23, a1(x1(_u22, gS2.cw22), _c22x)); \
            u1 _a23 = x1(_u23, _c23x), _c24x = x1(gS2.cw23x24, a1(x1(_u23, gS2.cw23), _c23x)); \
            u1 _a24 = x1(_u24, _c24x), _c25x = x1(gS2.cw24x25, a1(x1(_u24, gS2.cw24), _c24x)); \
            u1 _a25 = x1(_u25, _c25x); \
            u1 _bad24 = a1(o1(_a23, Z0(x1(_a22, _a24))), o1(_a24, Z0(x1(gS2.d23, _a22)))); \
            if (Z0(o1(_a25, _bad24))) { \
                _ERC_S2_O24(_Z9); \
                u1 _bu11 = x1(_BB((V11), K), gS2.cw11), _bu12 = x1(_BB((W12), K), gS2.kw12); \
                u1 _bc10z_xr10 = x1(x1(R9, R10), a1(INV_B9(x1(_BB(u9v_0, K), R9)), _BB(c9z_xr9, K))); \
                u1 _z10_0 = x1(_bu10_0, _bc10z_xr10), _bz10_0 = x1(_z10_0, _d); \
                u1 _c26x = x1(gS2.cw25x26, a1(x1(_u25, gS2.cw25), _c25x)); \
                u1 _u26 = x1(x1(_BB(z8v, K), _bu15), _bu11); \
                u1 _u27 = x1(x1(INV_B9(_BB(z9_0, K)), _bu16), _bu12); \
                u1 _u28_0 = x1(x1(_bz10_0, _bu17), _bu13); \
                u1 _c27x = x1(gS2.cw26x27, a1(x1(_u26, gS2.cw26), _c26x)); \
                u1 _c28x = x1(gS2.cw27x28, a1(x1(_u27, gS2.cw27), _c27x)); \
                u1 _ok28_0 = Z0(x1(_u28_0, x1(_c28x, gS2.ndtp))); \
                if (o1(_ok28_0, gS2.do_dt1)) { \
                    _ERC_S2_FIN(_Z9); \
                    u1 _bc11x = x1(gS2.r0_10x11, a1(x1(_bu10, R10), _bc10z_xr10)); \
                    u1 _bz11_0 = x1(_bu11, _bc11x), _bc12x = x1(gS2.r0_11x12, a1(x1(_bu11, R11), _bc11x)); \
                    u1 _bz12_0 = x1(_bu12, _bc12x), _bc13x = x1(gS2.r0_12x13, a1(x1(_bu12, R12), _bc12x)); \
                    u1 _bz13_0 = x1(_bu13, _bc13x), _cy0 = x1(R13, a1(x1(_bu13, R13), _bc13x)); \
                    if (_ok28_0) { \
                        if (CY_OK(_cy0)) { \
                            _S2_A28_CALL(ERC_A28_0, FN_A28_0, _ID1, INV_B9, K, K8, _u28_0, _bz11_0, _bz12_0, _bz13_0); \
                        } \
                    } else { \
                        u1 _z10_11 = a1(_bz10_0, _bz11_0), _cy1 = o1(_cy0, a1(_z10_11, a1(_bz12_0, _bz13_0))); \
                        if (CY_OK(_cy1)) { \
                            _S2_A28_CALL(ERC_A28_1, FN_A28_1, Z0, INV_B9, K, K8, Z0(_u28_0), x1(_bz11_0, _bz10_0), x1(_bz12_0, _z10_11), x1(_bz13_0, a1(_bz12_0, _z10_11))); \
                        } \
                    } \
                } \
            } \
        } \
    } \
} while(0)

#define _S2_TRY_R1_E(M, INV_B9, INV_D, U100, U20V, U210, UXV) do { \
    u8 _tm = (M); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_0, _ERC_S2_A28_R1, s2_a28_r1_d1_0, _tm, 0, 0, INV_B9, INV_D, U100, U20V, U210, UXV); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_1, _ERC_S2_A28_R1, s2_a28_r1_d1_1, _tm, 1, 1, INV_B9, INV_D, U100, U20V, U210, UXV); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_2, _ERC_S2_A28_R1, s2_a28_r1_d1_2, _tm, 2, 2, INV_B9, INV_D, U100, U20V, U210, UXV); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_3, _ERC_S2_A28_R1, s2_a28_r1_d1_3, _tm, 3, 3, INV_B9, INV_D, U100, U20V, U210, UXV); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_4, _ERC_S2_A28_R1, s2_a28_r1_d1_4, _tm, 4, 4, INV_B9, INV_D, U100, U20V, U210, UXV); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_5, _ERC_S2_A28_R1, s2_a28_r1_d1_5, _tm, 5, 5, INV_B9, INV_D, U100, U20V, U210, UXV); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_6, _ERC_S2_A28_R1, s2_a28_r1_d1_6, _tm, 6, 6, INV_B9, INV_D, U100, U20V, U210, UXV); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_7, _ERC_S2_A28_R1, s2_a28_r1_d1_7, _tm, 7, 7, INV_B9, INV_D, U100, U20V, U210, UXV); \
} while(0)

#define _S2_TRY_R1_O(M, INV_B9, CY_OK, DV, U100, V11, W12, U13, U17, U20V, U210, Z15, Z16, Z17) do { \
    u8 _tm = (M); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_0, _ERC_S2_A28_R1, s2_a28_r1_d1_0, _tm, 0, 0, INV_B9, CY_OK, DV, U100, V11, W12, U13, U17, U20V, U210, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_1, _ERC_S2_A28_R1, s2_a28_r1_d1_1, _tm, 1, 1, INV_B9, CY_OK, DV, U100, V11, W12, U13, U17, U20V, U210, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_2, _ERC_S2_A28_R1, s2_a28_r1_d1_2, _tm, 2, 2, INV_B9, CY_OK, DV, U100, V11, W12, U13, U17, U20V, U210, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_3, _ERC_S2_A28_R1, s2_a28_r1_d1_3, _tm, 3, 3, INV_B9, CY_OK, DV, U100, V11, W12, U13, U17, U20V, U210, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_4, _ERC_S2_A28_R1, s2_a28_r1_d1_4, _tm, 4, 4, INV_B9, CY_OK, DV, U100, V11, W12, U13, U17, U20V, U210, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_5, _ERC_S2_A28_R1, s2_a28_r1_d1_5, _tm, 5, 5, INV_B9, CY_OK, DV, U100, V11, W12, U13, U17, U20V, U210, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_6, _ERC_S2_A28_R1, s2_a28_r1_d1_6, _tm, 6, 6, INV_B9, CY_OK, DV, U100, V11, W12, U13, U17, U20V, U210, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_R1, _ERC_S2_A28_R0, s2_a28_r1_d0_7, _ERC_S2_A28_R1, s2_a28_r1_d1_7, _tm, 7, 7, INV_B9, CY_OK, DV, U100, V11, W12, U13, U17, U20V, U210, Z15, Z16, Z17); \
} while(0)

#define _S2_TRY_J1_E(M, INV_D) do { \
    u8 _tm = (M); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_J1, _ERC_S2_A28_J0, s2_a28_j1_d0_0, _ERC_S2_A28_J1, s2_a28_j1_d1_0, _tm, 0, 4, _ID1, INV_D, u10_0, u20, u21_0, ux); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_J1, _ERC_S2_A28_J0, s2_a28_j1_d0_1, _ERC_S2_A28_J1, s2_a28_j1_d1_1, _tm, 1, 5, _ID1, INV_D, u10_0, u20, u21_0, ux); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_J1, _ERC_S2_A28_J0, s2_a28_j1_d0_2, _ERC_S2_A28_J1, s2_a28_j1_d1_2, _tm, 2, 6, _ID1, INV_D, u10_0, u20, u21_0, ux); \
    _S2_LANE_CHK_E(_ERC_S2_DOKL_J1, _ERC_S2_A28_J0, s2_a28_j1_d0_3, _ERC_S2_A28_J1, s2_a28_j1_d1_3, _tm, 3, 7, _ID1, INV_D, u10_0, u20, u21_0, ux); \
} while(0)

#define _S2_TRY_J1_O(M, CY_OK, DV, V11, W12, U13, U17, Z15, Z16, Z17) do { \
    u8 _tm = (M); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_J1, _ERC_S2_A28_J0, s2_a28_j1_d0_0, _ERC_S2_A28_J1, s2_a28_j1_d1_0, _tm, 0, 4, _ID1, CY_OK, DV, u10_0, V11, W12, U13, U17, u20, u21_0, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_J1, _ERC_S2_A28_J0, s2_a28_j1_d0_1, _ERC_S2_A28_J1, s2_a28_j1_d1_1, _tm, 1, 5, _ID1, CY_OK, DV, u10_0, V11, W12, U13, U17, u20, u21_0, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_J1, _ERC_S2_A28_J0, s2_a28_j1_d0_2, _ERC_S2_A28_J1, s2_a28_j1_d1_2, _tm, 2, 6, _ID1, CY_OK, DV, u10_0, V11, W12, U13, U17, u20, u21_0, Z15, Z16, Z17); \
    _S2_LANE_CHK_O(_ERC_S2_DOKL_J1, _ERC_S2_A28_J0, s2_a28_j1_d0_3, _ERC_S2_A28_J1, s2_a28_j1_d1_3, _tm, 3, 7, _ID1, CY_OK, DV, u10_0, V11, W12, U13, U17, u20, u21_0, Z15, Z16, Z17); \
} while(0)

/* Ultra-lean 16-op b9 slice (ALL non-_tm vectors demoted to lazy scalar O24/FIN/A28; K11X_0 eliminated!) */
#define _S2_R1_B9_SLICE_V15(B9_LIT, INV_B9, U20V, U10_0, U21_0, UX_V, M11_0) \
    { \
        gS2.r1_b9 = (B9_LIT); \
        u8 _ok12E_0 = x8(w12_EA, a8(v11_EA, (M11_0))); \
        u8 _ok12E_1 = x8(_ok12E_0, a8(v11_EA, (U10_0))); \
        _S2_TRY_R1_E(a8(okc_E, _ok12E_0), INV_B9, _ID1, (U10_0), (U20V), (U21_0), (UX_V)); \
        _S2_TRY_R1_E(a8(okc_E, _ok12E_1), INV_B9, Z0,   (U10_0), (U20V), (U21_0), (UX_V)); \
        u8 _d_O0 = n8(x8(u17_O0, (UX_V))); \
        u8 _d_O1 = x8(u17_O1, (UX_V)); \
        u8 _dok12_O0 = a8(v11_O0, (U10_0)); \
        u8 _dok12_O1 = a8(v11_O1, (U10_0)); \
        u8 _ok12_O0_d0 = x8(w12_O0, a8(v11_O0, (M11_0))); \
        u8 _ok12_O1_d0 = x8(_ok12_O0_d0, x8(p15_O, (M11_0))); \
        u8 _ok12_O0 = x8(_ok12_O0_d0, a8(_d_O0, _dok12_O0)); \
        u8 _ok12_O1 = x8(_ok12_O1_d0, a8(_d_O1, _dok12_O1)); \
        _S2_TRY_R1_O(a8(okc_O0, _ok12_O0), INV_B9, Z0,   _d_O0, (U10_0), v11_O0, w12_O0, u13_O0, u17_O0, (U20V), (U21_0), z15_O0, z16_O0, z17_O0); \
        _S2_TRY_R1_O(a8(okc_O1, _ok12_O1), INV_B9, _ID1, _d_O1, (U10_0), v11_O1, w12_O1, u13_O1, u17_O1, (U20V), (U21_0), z15_O1, z16_O1, z17_O1); \
    }

_Y1 u1 s2_pass_r1_body(void) {
    u8 z7v = gS2.z7, z8v = gS2.z8, c9zv = gS2.c9z;
    u8 u18 = gS2.op_u18, u19 = gS2.op_u19, w12_b = gS2.op_w12p;
    u8 nq0 = gS2.op_nq0, nq_d = gS2.op_nq_d, c20x_0 = gS2.op_c20x_0, c20_d = gS2.op_c20_d;
    u8 u15_b = x8(z8v, gS2.oi_u15_pre);
    u8 v11_b = gS2.oi_v11_b, u13_b = gS2.oi_u13_b;
    u8 m12 = gS2.m12_8, nk12x = gS2.nk12x_8;
    u1 R9 = gS2.r0_9, R10 = gS2.r0_10, R11 = gS2.r0_11, R12 = gS2.r0_12, R13 = gS2.r0_13;
    u1 R14 = gS2.r0_14, R15 = gS2.r0_15, R16 = gS2.r0_16, R17 = gS2.r0_17;
    u1 R18 = gS2.r0_18, R19 = gS2.r0_19, R20 = gS2.r0_20;
    u1 u14o = Z0(R14);
    u1 c15e_0x = gS2.c15e_0x, c15e_d = gS2.c15e_d, c15o_0x = gS2.c15o_0x, c15o_d = gS2.c15o_d;
    u8 r9m = b8(R9), m14e = b8(R14);
    u8 r15m = b8(R15), r16m = b8(R16), r17m = b8(R17), r18m = b8(R18), r19m = b8(R19), r20m = b8(R20);

    u8 c18_base = x8(gS2.oi_c18_pre, z7v);
    u8 p18 = x8(u18, r18m), p19 = x8(u19, r19m), P20 = a8(p18, p19);
    u8 c18E_xr17 = x8(c18_base, b8(x1(x1(R18, R14), R17))), c18O_xr17 = n8(c18E_xr17);
    u8 cy19 = x8(r18m, a8(p18, c18_base));
    u8 z19_0 = x8(p19, cy19), cy20 = x8(a8(u19, r19m), a8(p19, cy19));
    u8 u15_0 = x8(u15_b, z19_0);

    u8 u9v_0 = gS2.u9v_0, u20_0 = gS2.oi_u20_0;
    u8 c9z_xr9 = x8(c9zv, r9m);
    u8 z9_0 = x8(u9v_0, c9z_xr9);
    u8 cy20_xr20 = x8(cy20, r20m);
    u8 u16_0 = x8(x8(z9_0, gS2.op_z5u68), x8(u20_0, cy20_xr20));

    u8 u15_E = x8(u15_0, a8(p18, m14e)), u15_O = x8(u15_E, p18);
    u8 u16_E = x8(u16_0, a8(P20, m14e)), u16_O = x8(u16_E, P20);

    /* 100% b9-invariant Pass-E Tier-1 vectors: */
    u8 s145_E = b8(x1(R15, R14)), c145_E = b8(a1(R15, R14));
    u8 z15_EA = x8(u15_E, s145_E), cy16_EA = x8(c145_E, a8(u15_E, s145_E));
    u8 p16_E = x8(u16_E, r16m), z16_EA = x8(p16_E, cy16_EA), cy17_EA = x8(a8(u16_E, r16m), a8(p16_E, cy16_EA));
    u8 cy17_EA_xr17 = x8(cy17_EA, r17m);
    u8 v11_EA = x8(v11_b, z15_EA), w12_EA = x8(w12_b, z16_EA);
    u8 u13_E = x8(a8(w12_EA, m12), nk12x);
    u8 z17_E = x8(u13_b, u13_E);
    u8 u17x_E = x8(z17_E, cy17_EA), u17_E = x8(u17x_E, r17m);
    u8 okc_E = n8(x8(a8(u17x_E, cy17_EA_xr17), c18E_xr17));

    /* 100% b9-invariant Pass-O Tier-1 vectors (fixed c14=0 and fixed c14=1): */
    u8 p15_O = x8(u15_O, r15m), g15_O = a8(u15_O, r15m);
    u8 p16_O = x8(p16_E, P20),  g16_O = a8(u16_O, r16m);
    u8 P16_O = a8(p15_O, p16_O);

    u8 z15_O0 = p15_O, z16_O0 = x8(p16_O, g15_O);
    u8 cy17_O0 = x8(g16_O, a8(p16_O, g15_O)), cy17_O0_xr17 = x8(cy17_O0, r17m);
    u8 v11_O0 = x8(v11_b, z15_O0), w12_O0 = x8(w12_b, z16_O0);
    u8 u13_O0 = x8(a8(w12_O0, m12), nk12x);
    u8 z17_O0 = x8(u13_b, u13_O0);
    u8 u17x_O0 = x8(z17_O0, cy17_O0), u17_O0 = x8(u17x_O0, r17m);
    u8 okc_O0 = n8(x8(a8(u17x_O0, cy17_O0_xr17), c18O_xr17));

    u8 z15_O1 = n8(p15_O), z16_O1 = x8(z16_O0, p15_O);
    u8 cy17_O1 = x8(cy17_O0, P16_O), cy17_O1_xr17 = x8(cy17_O0_xr17, P16_O);
    u8 v11_O1 = n8(v11_O0), w12_O1 = x8(w12_O0, p15_O);
    u8 u13_O1 = x8(u13_O0, a8(p15_O, m12));
    u8 z17_O1 = x8(u13_b, u13_O1);
    u8 u17x_O1 = x8(z17_O1, cy17_O1), u17_O1 = x8(u17x_O1, r17m);
    u8 okc_O1 = n8(x8(a8(u17x_O1, cy17_O1_xr17), c18O_xr17));

    /* Unrolled b9 = 0 and b9 = 1: */
    _S2_R1_B9_SLICE_V15(0u, _ID1, u20_0,        gS2.u10_0_b0, gS2.oi_u21_0_b0, gS2.oi_ux_b0, gS2.m11_0_b0)
    _S2_R1_B9_SLICE_V15(1u, Z0,   gS2.oi_u20_1, gS2.u10_0_b1, gS2.oi_u21_0_b1, gS2.oi_ux_b1, gS2.m11_0_b1)
    _Z8
}

_Y1 u1 s2_pass_j1_body(void) {
    u4_t z7v = gS2.z7, z8v = gS2.z8, c9zv = gS2.c9z;
    u4_t u18 = gS2.j_u18, u19 = gS2.j_u19, w12_b = gS2.j_w12p;
    u4_t nq0 = gS2.j_nq0, nq_d = gS2.j_nq_d, c20x_0 = gS2.j_c20x_0, c20_d = gS2.j_c20_d;
    u4_t u15_b = u4_x(z8v, gS2.j_u15_pre);
    u4_t v11_b = gS2.j_v11_b, u13_b = gS2.j_u13_b;
    u4_t u9v_0 = gS2.j_u9v, u20 = gS2.j_u20, u10_0 = gS2.j_u10_0;
    u4_t u21_0 = gS2.j_u21_0, ux = gS2.j_ux;
    u4_t m11_0 = gS2.j_m11_0;
    u4_t m12 = gS2.j_m12, nk12x = gS2.j_nk12x;
    u1 R9 = gS2.r0_9, R10 = gS2.r0_10, R11 = gS2.r0_11, R12 = gS2.r0_12, R13 = gS2.r0_13;
    u1 R14 = gS2.r0_14, R15 = gS2.r0_15, R16 = gS2.r0_16, R17 = gS2.r0_17;
    u1 R18 = gS2.r0_18, R19 = gS2.r0_19, R20 = gS2.r0_20;
    u1 u14o = Z0(R14);
    u1 c15e_0x = gS2.c15e_0x, c15e_d = gS2.c15e_d, c15o_0x = gS2.c15o_0x, c15o_d = gS2.c15o_d;
    u4_t r9m = u4_b(R9), m14e = u4_b(R14);
    u4_t r15m = u4_b(R15), r16m = u4_b(R16), r17m = u4_b(R17), r18m = u4_b(R18), r19m = u4_b(R19), r20m = u4_b(R20);

    u4_t c18_base = u4_x(gS2.j_c18_pre, z7v);
    u4_t p18 = u4_x(u18, r18m), p19 = u4_x(u19, r19m), P20 = u4_a(p18, p19);
    u4_t c18E_xr17 = u4_x(c18_base, u4_b(x1(x1(R18, R14), R17))), c18O_xr17 = u4_n(c18E_xr17);
    u4_t cy19 = u4_x(r18m, u4_a(p18, c18_base));
    u4_t z19_0 = u4_x(p19, cy19), cy20 = u4_x(u4_a(u19, r19m), u4_a(p19, cy19));
    u4_t u15_0 = u4_x(u15_b, z19_0);

    u4_t c9z_xr9 = u4_x(c9zv, r9m), z9_0 = u4_x(u9v_0, c9z_xr9);
    u4_t cy20_xr20 = u4_x(cy20, r20m);
    u4_t u16_0 = u4_x(u4_x(z9_0, gS2.j_z5u68), u4_x(u20, cy20_xr20));

    u4_t u15_E = u4_x(u15_0, u4_a(p18, m14e)), u15_O = u4_x(u15_E, p18);
    u4_t u16_E = u4_x(u16_0, u4_a(P20, m14e)), u16_O = u4_x(u16_E, P20);
    u4_t p16_E = u4_x(u16_E, r16m);

    /* Pass E (2 calls): */
    u4_t s145_E = u4_b(x1(R15, R14)), c145_E = u4_b(a1(R15, R14));
    u4_t z15_EA = u4_x(u15_E, s145_E), cy16_EA = u4_x(c145_E, u4_a(u15_E, s145_E));
    u4_t z16_EA = u4_x(p16_E, cy16_EA), cy17_EA = u4_x(u4_a(u16_E, r16m), u4_a(p16_E, cy16_EA));
    u4_t cy17_EA_xr17 = u4_x(cy17_EA, r17m);
    u4_t v11_EA = u4_x(v11_b, z15_EA), w12_EA = u4_x(w12_b, z16_EA);
    u4_t u13_E = u4_x(u4_a(w12_EA, m12), nk12x);
    u4_t z17_E = u4_x(u13_b, u13_E);
    u4_t u17x_E = u4_x(z17_E, cy17_EA), u17_E = u4_x(u17x_E, r17m);
    u4_t okc_E = u4_n(u4_x(u4_a(u17x_E, cy17_EA_xr17), c18E_xr17));
    u4_t ok12E_0 = u4_x(w12_EA, u4_a(v11_EA, m11_0));
    u4_t ok12E_1 = u4_x(ok12E_0, u4_a(v11_EA, u10_0));
    _S2_TRY_J1_E(u4_a(okc_E, ok12E_0), _ID1);
    _S2_TRY_J1_E(u4_a(okc_E, ok12E_1), Z0);

    /* Pass O (2 calls: fixed c14=0 and fixed c14=1): */
    u4_t p15_O = u4_x(u15_O, r15m), g15_O = u4_a(u15_O, r15m);
    u4_t p16_O = u4_x(p16_E, P20),  g16_O = u4_a(u16_O, r16m);
    u4_t P16_O = u4_a(p15_O, p16_O);

    u4_t z15_O0 = p15_O, z16_O0 = u4_x(p16_O, g15_O);
    u4_t cy17_O0 = u4_x(g16_O, u4_a(p16_O, g15_O)), cy17_O0_xr17 = u4_x(cy17_O0, r17m);
    u4_t v11_O0 = u4_x(v11_b, z15_O0), w12_O0 = u4_x(w12_b, z16_O0);
    u4_t u13_O0 = u4_x(u4_a(w12_O0, m12), nk12x);
    u4_t z17_O0 = u4_x(u13_b, u13_O0);
    u4_t u17x_O0 = u4_x(z17_O0, cy17_O0), u17_O0 = u4_x(u17x_O0, r17m);
    u4_t okc_O0 = u4_n(u4_x(u4_a(u17x_O0, cy17_O0_xr17), c18O_xr17));

    u4_t z15_O1 = u4_n(p15_O), z16_O1 = u4_x(z16_O0, p15_O);
    u4_t cy17_O1 = u4_x(cy17_O0, P16_O), cy17_O1_xr17 = u4_x(cy17_O0_xr17, P16_O);
    u4_t v11_O1 = u4_n(v11_O0), w12_O1 = u4_x(w12_O0, p15_O);
    u4_t u13_O1 = u4_x(u13_O0, u4_a(p15_O, m12));
    u4_t z17_O1 = u4_x(u13_b, u13_O1);
    u4_t u17x_O1 = u4_x(z17_O1, cy17_O1), u17_O1 = u4_x(u17x_O1, r17m);
    u4_t okc_O1 = u4_n(u4_x(u4_a(u17x_O1, cy17_O1_xr17), c18O_xr17));

    u4_t d_O0 = u4_n(u4_x(u17_O0, ux));
    u4_t d_O1 = u4_x(u17_O1, ux);
    u4_t dok12_O0 = u4_a(v11_O0, u10_0);
    u4_t dok12_O1 = u4_a(v11_O1, u10_0);
    u4_t ok12_O0_d0 = u4_x(w12_O0, u4_a(v11_O0, m11_0));
    u4_t ok12_O1_d0 = u4_x(ok12_O0_d0, u4_x(p15_O, m11_0));
    u4_t ok12_O0 = u4_x(ok12_O0_d0, u4_a(d_O0, dok12_O0));
    u4_t ok12_O1 = u4_x(ok12_O1_d0, u4_a(d_O1, dok12_O1));
    _S2_TRY_J1_O(u4_a(okc_O0, ok12_O0), Z0,   d_O0, v11_O0, w12_O0, u13_O0, u17_O0, z15_O0, z16_O0, z17_O0);
    _S2_TRY_J1_O(u4_a(okc_O1, ok12_O1), _ID1, d_O1, v11_O1, w12_O1, u13_O1, u17_O1, z15_O1, z16_O1, z17_O1);
    _Z8
}

#define _LOAD_R0_BITS(RV) do { \
    u32 _rv = (RV); \
    u1 _r10 = _BB(_rv, 10), _r11 = _BB(_rv, 11), _r12 = _BB(_rv, 12), _r13 = _BB(_rv, 13); \
    u1 _r14 = _BB(_rv, 14), _nr14 = Z0(_r14), _cw14 = gS2.cw14, _cw15 = gS2.cw15; \
    u1 _r20 = _BB(_rv, 20), _r21 = _BB(_rv, 21); \
    u1 _ea = a1(_r14, _cw14), _eo = o1(_r14, _cw14); \
    u1 _oa = a1(_nr14, _cw14), _oo = o1(_nr14, _cw14); \
    u1 _c15e_0 = o1(_ea, a1(_eo, gS2.ca14_0)), _c15e_1 = o1(_ea, a1(_eo, gS2.ca14_1)); \
    u1 _c15o_0 = o1(_oa, a1(_oo, gS2.ca14_0)), _c15o_1 = o1(_oa, a1(_oo, gS2.ca14_1)); \
    gS2.r0_9 = _BB(_rv, 9); gS2.r0_10 = _r10; gS2.r0_11 = _r11; gS2.r0_12 = _r12; \
    gS2.r0_13 = _r13; gS2.r0_14 = _r14; gS2.r0_15 = _BB(_rv, 15); gS2.r0_16 = _BB(_rv, 16); \
    gS2.r0_17 = _BB(_rv, 17); gS2.r0_18 = _BB(_rv, 18); gS2.r0_19 = _BB(_rv, 19); gS2.r0_20 = _r20; \
    gS2.r0_21 = _r21; \
    gS2.r0_10x11 = x1(_r10, _r11); gS2.r0_11x12 = x1(_r11, _r12); gS2.r0_12x13 = x1(_r12, _r13); gS2.r0_20x21 = x1(_r20, _r21); \
    gS2.c15e_0x = x1(_c15e_0, _cw15); gS2.c15e_d = x1(_c15e_0, _c15e_1); \
    gS2.c15o_0x = x1(_c15o_0, _cw15); gS2.c15o_d = x1(_c15o_0, _c15o_1); \
} while(0)

_Y1 u1 s2_dtc_r1(void) {
    u32 r1 = Cz22_1(gS2.r_cur);
    u32 sv_d0 = gS2.cp0_d0;
    gS2.cp0_d0 = gS2.cp0_d1;
    _LOAD_R0_BITS(r1);
    gS2.do_dt1 = 0u;
    gS2.dt0_val = 1u;
    u1 rc = s2_pass_r1_body();
    gS2.cp0_d0 = sv_d0;
    gS2.dt0_val = 0u;
    return rc;
}

_Y1 u1 s2_dtc_j1(void) {
    u32 r1 = Cz22_1(gS2.r_cur);
    u32 sv_d0 = gS2.cp0_d0;
    gS2.cp0_d0 = gS2.cp0_d1;
    _LOAD_R0_BITS(r1);
    gS2.do_dt1 = 0u;
    gS2.dt0_val = 1u;
    u1 rc = s2_pass_j1_body();
    gS2.cp0_d0 = sv_d0;
    gS2.dt0_val = 0u;
    return rc;
}

Cu u1 h932_s2_grp_f9_0(void) {
    u32 cw2 = Z2(0u, Dt);
    u1 cw9 = _BB(cw2, 9), cw10 = _BB(cw2, 10), cw11 = _BB(cw2, 11), cw12 = _BB(cw2, 12);
    u1 cw13 = _BB(cw2, 13), cw14 = _BB(cw2, 14), cw15 = _BB(cw2, 15), cw16 = _BB(cw2, 16);
    u1 cw17 = _BB(cw2, 17), cw18 = _BB(cw2, 18), cw19 = _BB(cw2, 19), cw20 = _BB(cw2, 20);
    u1 cw21 = _BB(cw2, 21), cw22 = _BB(cw2, 22), cw23 = _BB(cw2, 23), cw24 = _BB(cw2, 24);
    u1 cw25 = _BB(cw2, 25), cw26 = _BB(cw2, 26), cw27 = _BB(cw2, 27), cw28 = _BB(cw2, 28);
    gS2.cw2 = cw2; gS2.cw11 = cw11;
    gS2.cw13 = cw13; gS2.cw14 = cw14; gS2.cw15 = cw15; gS2.cw16 = cw16;
    gS2.cw17 = cw17; gS2.cw20 = cw20; gS2.cw21 = cw21; gS2.cw22 = cw22;
    gS2.cw23 = cw23; gS2.cw24 = cw24; gS2.cw25 = cw25; gS2.cw26 = cw26;
    gS2.cw27 = cw27;
    gS2.cw15x16 = x1(cw15, cw16); gS2.cw16x17 = x1(cw16, cw17);
    gS2.cw20x21 = x1(cw20, cw21); gS2.cw21x22 = x1(cw21, cw22);
    gS2.cw22x23 = x1(cw22, cw23); gS2.cw23x24 = x1(cw23, cw24);
    gS2.cw24x25 = x1(cw24, cw25); gS2.cw25x26 = x1(cw25, cw26);
    gS2.cw26x27 = x1(cw26, cw27); gS2.cw27x28 = x1(cw27, cw28);
    u8 cw18m = b8(cw18), cw19m = b8(cw19), cw20m = b8(cw20);

    u1 nb0 = Z0((u1)(cw2 & 1u)), nb1 = Z0(_BB(cw2, 1)), nb2 = Z0(_BB(cw2, 2)), nb3 = Z0(_BB(cw2, 3));
    u1 nb4 = Z0(_BB(cw2, 4)), nb5 = Z0(_BB(cw2, 5)), nb6 = Z0(_BB(cw2, 6)), nb7 = Z0(_BB(cw2, 7)), nb8 = Z0(_BB(cw2, 8));
    u1 u0 = nb0, u1b = Z0(nb1), ci = nb1;
    u1 u2 = x1(nb2, ci); ci = a1(nb2, ci);
    u1 u3 = Z0(x1(nb3, ci)); ci = o1(nb3, ci);
    gS2.u0 = u0; gS2.u1b = u1b; gS2.u2 = u2; gS2.u3 = u3;
    u8 u0m = b8(u0), u3m = b8(u3);

    u4_t u4_4, co4, u5_4, co5;
    _FA4_R(0xau, nb4, u4_b(ci), u4_4, co4);
    _FA4_R(0xcu, nb5, co4,      u5_4, co5);
    u4_t nb6m = u4_b(nb6), u6_4 = u4_x(u4_n(co5), nb6m), c6 = u4_o(co5, nb6m);
    u4_t nb7m = u4_b(nb7), u7_4 = u4_x(c6, nb7m),        c7 = u4_a(c6, nb7m);
    u4_t nb8m = u4_b(nb8);
    u4_t lo8 = u4_x(c7, nb8m), loc = u4_a(c7, nb8m), hi8 = u4_x(u4_n(c7), nb8m), hic = u4_o(c7, nb8m);
    u8 u4_8 = Ds(u4_4, u4_4), u5_8 = Ds(u5_4, u5_4), u6_8 = Ds(u6_4, u6_4), u7_8 = Ds(u7_4, u7_4);
    u8 u8_8 = Ds(lo8, hi8), c9_8 = n8(Ds(loc, hic));
    u8 u4x8_8 = x8(u4_8, u8_8), u5x7_8 = x8(u5_8, u7_8), u6x8_8 = x8(u6_8, u8_8);
    gS2.u4_8 = u4_8; gS2.u5_8 = u5_8; gS2.u6_8 = u6_8; gS2.u7_8 = u7_8; gS2.u8_8 = u8_8; gS2.c9_8 = c9_8;
    gS2.u4x8_8 = u4x8_8; gS2.u5x7_8 = u5x7_8; gS2.u6x8_8 = u6x8_8;

    u8 id6 = S2_ID6;
    u1 m3_b0 = _BB(id6, 4), m3_b1 = _BB(id6, 5), m3_is0 = a1(Z0(m3_b0), Z0(m3_b1)), nm3 = Z0(m3_is0);
    u1 t12 = m3_b0, t13 = m3_is0, nt12 = Z0(t12);
    u1 mok12_1 = Z0(x1(cw12, t12)), mok13_1 = Z0(x1(cw13, t13));
    u1 kw12 = x1(mok12_1, cw11);
    gS2.kw12 = kw12;
    gS2.ndtp = Z0((u1)(id6 & 1u));
    gS2.d23 = _BB(id6, 2);
    gS2.d17 = _BB(id6, 3);
    gS2.t12 = t12;
    gS2.t13 = t13;
    gS2.m3_is0 = m3_is0;
    gS2.ca14_0 = a1(cw13, nm3);
    gS2.ca14_1 = o1(cw13, nm3);
    gS2.dt0_val = 0u;

    /* Claw-level Disjoint-XOR & K11X-Free precomputes: */
    u8 cw9m = b8(cw9), cw10m = b8(cw10), cw11m = b8(cw11);
    u8 u9v_0 = x8(c9_8, cw9m);
    u8 c10_b0 = o8(c9_8, cw9m), c10_b1 = a8(c9_8, cw9m);
    u8 u10_0_b0 = x8(c10_b0, cw10m), u10_0_b1 = x8(c10_b1, cw10m);
    u8 c11a0_b0 = o8(c10_b0, cw10m), c11a0_b1 = o8(c10_b1, cw10m);
    gS2.u9v_0 = u9v_0;
    gS2.u10_0_b0 = u10_0_b0;
    gS2.u10_0_b1 = u10_0_b1;
    gS2.m11_0_b0 = x8(cw11m, c11a0_b0);
    gS2.m11_0_b1 = x8(cw11m, c11a0_b1);
    u1 m12_1 = x1(cw12, nt12), k12x_1 = x1(mok13_1, a1(cw12, nt12));
    u1 nk12x_1 = Z0(x1(k12x_1, a1(kw12, m12_1)));
    gS2.m12_8 = b8(m12_1); gS2.nk12x_8 = b8(nk12x_1);
    gS2.j_u9v = CX(u9v_0);
    gS2.j_u10_0 = CX(u10_0_b0);
    gS2.j_m11_0 = CX(gS2.m11_0_b0);
    gS2.j_m12 = u4_b(m12_1); gS2.j_nk12x = u4_b(nk12x_1);

    u32 r_a8_0 = DM22(Ef);
    u32 Oq = _add_f77f(r_a8_0), Mw = _add_f77f(EN), r_b = Oq, cp_b = Mw;
    u8 oi = 0u;
    u1 r0_bit0 = (u1)(Oq & 1u), z0_c = x1(u0, r0_bit0), cy0 = a1(u0, r0_bit0);
    u8 u18_xor_m = b8(x1(z0_c, u3)), v11_u1x7 = x8(b8(x1(u1b, cw11)), u7_8), w12_u2m = b8(x1(u2, kw12));
    u1 IK = 0u, H5 = 0u, H4 = 0u, IJ = 0u, Kd = 0u;

    while (o1(Z0(Kd), Z0(o1(IJ, o1(H4, H5))))) {
        gS2.oi = oi;
        u1 cy = cy0, z1_c, z2_c, z3_c, c4_c;
        _FA1_R(u1b, _BB(r_b, 1), cy, z1_c, cy);
        _FA1_R(u2,  _BB(r_b, 2), cy, z2_c, cy);
        _FA1_R(u3,  _BB(r_b, 3), cy, z3_c, c4_c);
        u8 c8 = b8(c4_c), op_z4, op_z5, op_z6, op_c7;
        _FA8_R(u4_8, _BB(r_b, 4), c8, op_z4, c8);
        _FA8_R(u5_8, _BB(r_b, 5), c8, op_z5, c8);
        _FA8_R(u6_8, _BB(r_b, 6), c8, op_z6, op_c7);
        u8 op_u18 = x8(u7_8, u18_xor_m);
        u8 op_u19 = x8(u4x8_8, b8(z1_c));
        u8 op_w12p = x8(x8(x8(w12_u2m, op_u19), u8_8), op_z5);
        u8 op_u5z2 = x8(u5_8, b8(z2_c));
        u8 op_u6z3 = x8(u6_8, b8(z3_c));
        u8 op_z5u68 = x8(op_z5, u6x8_8);
        u8 op_px18 = x8(op_u18, cw18m), op_ga18 = a8(op_u18, cw18m), op_c19_1 = o8(op_u18, cw18m);
        u8 op_px19 = x8(op_u19, cw19m), op_ga19 = a8(op_u19, cw19m);
        u8 op_nq0 = n8(a8(op_px18, x8(op_px19, op_ga18)));
        u8 op_nq1 = n8(a8(n8(op_px18), x8(op_px19, op_c19_1)));
        u8 op_nq_d = x8(op_nq0, op_nq1);
        u8 op_c20x_0 = x8(cw20m, o8(op_ga19, a8(op_px19, op_ga18)));
        u8 op_c20_d = a8(op_px19, x8(op_ga18, op_c19_1));

        /* oi-level hoists shared across ot={0,1} and R1/J1/DTC */
        u8 oi_u15_pre = x8(op_z4, u5x7_8);
        u8 oi_v11_b = x8(x8(v11_u1x7, op_u18), op_z4);
        u8 oi_u13_b = x8(x8(u3m, op_z6), op_u5z2);
        u8 oi_c18_pre = x8(x8(op_u6z3, u4_8), op_u18);
        u8 oi_u20_0 = x8(u9v_0, op_u5z2);
        u8 oi_u17_b0 = x8(x8(op_z6, u7_8), u9v_0);
        u8 oi_u21_0_b0 = x8(u10_0_b0, op_u6z3), oi_u21_0_b1 = x8(u10_0_b1, op_u6z3);
        gS2.oi_u15_pre = oi_u15_pre; gS2.oi_v11_b = oi_v11_b; gS2.oi_u13_b = oi_u13_b; gS2.oi_c18_pre = oi_c18_pre;
        gS2.oi_u20_0 = oi_u20_0; gS2.oi_u20_1 = n8(oi_u20_0);
        gS2.oi_u17_b0 = oi_u17_b0;
        gS2.oi_u21_0_b0 = oi_u21_0_b0; gS2.oi_ux_b0 = x8(oi_u21_0_b0, u0m);
        gS2.oi_u21_0_b1 = oi_u21_0_b1; gS2.oi_ux_b1 = x8(oi_u21_0_b1, u0m);
        gS2.op_u18 = op_u18; gS2.op_u19 = op_u19; gS2.op_w12p = op_w12p; gS2.op_z5u68 = op_z5u68;
        gS2.op_nq0 = op_nq0; gS2.op_nq_d = op_nq_d; gS2.op_c20x_0 = op_c20x_0; gS2.op_c20_d = op_c20_d;

        gS2.j_u15_pre = CX(oi_u15_pre); gS2.j_v11_b = CX(oi_v11_b); gS2.j_u13_b = CX(oi_u13_b); gS2.j_c18_pre = CX(oi_c18_pre);
        gS2.j_u20 = CX(oi_u20_0); gS2.j_u21_0 = CX(oi_u21_0_b0);
        gS2.j_ux = CX(gS2.oi_ux_b0);
        gS2.j_u18 = CX(op_u18); gS2.j_u19 = CX(op_u19); gS2.j_w12p = CX(op_w12p); gS2.j_z5u68 = CX(op_z5u68);
        gS2.j_nq0 = CX(op_nq0); gS2.j_nq_d = CX(op_nq_d); gS2.j_c20x_0 = CX(op_c20x_0); gS2.j_c20_d = CX(op_c20_d);

        u1 ot = 0u;
        do {
            gS2.ot = ot;
            u32 rR1_o = r_b, cp0_d0 = cp_b;
            if (ot) {
                rR1_o = Dg22_1(r_b);
                cp0_d0 = Dg1(cp_b);
            }
            u32 cp0_d1 = Cz1(cp0_d0);
            gS2.cp0_d0 = cp0_d0; gS2.cp0_d1 = cp0_d1;

            /* Family 0: R1 (W = 8) */
            u8 z7_8, c8_8, z8_8, c9z_8;
            _FA8_R(u7_8, _BB(rR1_o, 7), op_c7, z7_8, c8_8);
            _FA8_R(u8_8, _BB(rR1_o, 8), c8_8,  z8_8, c9z_8);
            gS2.z7 = z7_8; gS2.z8 = z8_8; gS2.c9z = c9z_8;
            gS2.r_cur = rR1_o;
            _LOAD_R0_BITS(rR1_o);
            u1 c14q = a1(a1(gS2.r0_10, gS2.r0_11), a1(gS2.r0_12, gS2.r0_13));
            gS2.do_dt1 = Z0(c14q);
            if (s2_pass_r1_body()) { _Z9 }
            if (FX) { _Z8 }
            if (c14q) {
                _ERC_S2_DTC_R1(_Z9);
                if (s2_dtc_r1()) { _Z9 }
                if (FX) { _Z8 }
            }

            /* Family 1: J1 (W = 4, rJ1_o = rR1_o + 0x300) */
            u32 rJ1_o = Ea22(rR1_o);
            u4_t z7_j1 = CX(z7_8), c8_j1 = CX(c8_8), z8_j1, c9z_j1;
            _FA4_R(CX(u8_8), _BB(rJ1_o, 8), c8_j1, z8_j1, c9z_j1);
            gS2.z7 = z7_j1; gS2.z8 = z8_j1; gS2.c9z = c9z_j1;
            gS2.r_cur = rJ1_o;
            _LOAD_R0_BITS(rJ1_o);
            u1 c14q7 = a1(a1(gS2.r0_10, gS2.r0_11), a1(gS2.r0_12, gS2.r0_13));
            gS2.do_dt1 = Z0(c14q7);
            if (s2_pass_j1_body()) { _Z9 }
            if (FX) { _Z8 }
            if (c14q7) {
                _ERC_S2_DTC_J1(_Z9);
                if (s2_dtc_j1()) { _Z9 }
                if (FX) { _Z8 }
            }

            ot = Z0(ot);
        } while (ot);

        {
            u1 _c1 = IK; IK = Z0(IK);
            u1 _c2 = a1(H5, _c1); H5 = x1(H5, _c1);
            u1 _c3 = a1(H4, _c2); H4 = x1(H4, _c2);
            u1 _c4 = a1(IJ, _c3); IJ = x1(IJ, _c3);
            Kd = x1(Kd, _c4);
            oi = (u8)((unsigned)IK | ((unsigned)H5<<1) | ((unsigned)H4<<2) | ((unsigned)IJ<<3) | ((unsigned)Kd<<4));
        }
        {
            u1 _q01 = o1(IK, H5), _q23 = a1(IJ, H4), _ge = o1(Kd, a1(_q23, H5));
            u1 Le = o1(Kd, a1(IJ, o1(_q01, H4))), Jt = a1(_q23, a1(Z0(H5), IK));
            u1 Jo = x1(IK, Le), Kq = x1(H5, a1(Le, Z0(IK)));
            u1 PZ = o1(_ge, a1(Z0(Le), o1(IJ, a1(H4, _q01))));
            u1 _e4 = a1(Z0(Le), a1(H4, Z0(_q01)));
            u1 NW = o1(x1(Jo, PZ), Jt), PY = o1(PZ, Jt), Ub = o1(x1(Kq, a1(PZ, Z0(Jo))), Jt), Ua = o1(_e4, Jt), Py = a1(PZ, Z0(Jt));
            r_b = _rb_add_off22(Oq, Le, NW, PY, Ub, Ua, Jt, Py);
            cp_b = _rb_add_off(Mw, Le, NW, PY, Ub, Ua, Jt, Py);
        }
    }
    _Z8
}
_AI u32 Dy(u16 Iw,u8 JD){u32 pw=V86_FIXED_A_10A|(((u32)(Iw>>6)&7)<<4)|(((u32)Iw&7)<<7)|(((u32)(Iw>>3)&7)<<14);u32 pmask=(((u32)JD&1)<<31)|((((u32)JD>>1)&1)<<30);return x32(pw,pmask);}_AI u32 DI(u8 ON){u1 dtp=(u1)(ON&1);u1 d25=_BB(ON,1);u1 d23=_BB(ON,2);u1 d17=_BB(ON,3);u8 m3=(u8)((ON>>4)&3);u32 f=Z1(V86_F0_TWIN_0,(u32)m3<<12);if(d17){f=_di_add17(f);}if(d23){f=_di_add23(f);}if(d25){f=_di_sub25(f);}if(dtp){f=_di_sub70(f);}return a32(f,0x7fffffffu);}Cu u1 handle_true_claw(void){u32 u=Ht,KF=Hv;u16 a0_idx9=(u16)(KF&0x1ffu);u8 JD=(u8)((KF>>17)&3u);u8 f0_id6=(u8)((KF>>20)&0x3fu);if(FX){_Z8}u32 pw=Dy(a0_idx9,JD);u32 bv=C4(u);if(!Fy(Z2(pw,bv))){_Z8}CC(F9,return 1u);u32 bvu=Z2(bv,u);CC(CLAW,return 1u);cv_slot_t cv=EF;u32 J8=Z2(cv.c9,pw);u32 e0s=Z1(J8,cv.ce0);u32 JC=C9(J8),mja=CG(J8,cv.cv0,cv.cv1);u32 J4=CP(e0s),che=Ct(e0s,cv.cv4,cv.cv5);u32 sm=Z1(JC,mja);u32 smsc=Z1(sm,Z1(J4,che));u32 Og=Z2(smsc,cv.ch0);u32 Xv=Z2(Z1(pw,Og),Jz);u32 R=Z2(Xv,bvu);u32 f0_31=DI(f0_id6);if(nz32_u1(x32(a32(R,0x7fffffffu),f0_31))){_Z8}u32 Dn=R;u32 a1=Z1(u,Og);u32 e1=Z2(Z1(cv.cv2,a1),sm);u32 Ix=_sub_k27(Z2(Z2(Z2(Z1(n32(C9(a1)),n32(cv.cv5)),CG(a1,J8,cv.cv0)),CP(e1)),Ct(e1,e0s,cv.cv4)));u32 TS=Z2(M2,u);u32 cn2_0=Z2(TS,Ix);Dt=Ix;Ef=cn2_0;EN=TS;EP=Dn;EL=J8;Fg=a1;S2_ID6=f0_id6;pO=0u;if(h932_s2_grp_f9_0()){_Z9}if(FX){_Z8}_Z8}static u32 Gr;static u8 Gv,Gs,Gt,Hr;static u16 Hs;_AI u1 d19_recon_and_claw(void){u32 uv=Do(Gr,Gv,Gs);u32 KF=((u32)Hs&0x1ffu)|((u32)Hr<<17)|((u32)Gt<<20);Ht=uv;Hv=KF;return handle_true_claw();}typedef struct{u1 C,F,G,H,M,Q,S,U,W,a,a2,a4,a7,a9,aJ,aL,aQ,aR,aS,aV,aW,aX,aY,aZ,ad,ae,ah,aj,al,an,ao,aq,ar,at,au,av,aw,b,b0,b3,b4,b5,b6,b7,b8,b9,bC,bD,bF,bG,bI,bJ,bK,bL,bM,bN,bO,bP,bQ,bR,bS,bT,bU,bV,bX,bZ,ba,bw,c,cb,cc,cd,ce,cf,ci,cj,ck,cl,cm,cq,cr,cs,ct,cu,cw,d,d2,d3,d7,d8,d9,dA,dC,dN,dO,dP,dQ,dR,dS,dT,du,dy,e,e1,eA,eB,eC,eD,eE,eF,eG,eH,eI,eJ,eK,eL,eM,eO,eP,ea,eb,ed,ee,ef,eg,ei,ej,ek,em,en,eo,er,eu,ex,ey,ez,f,h,h1,h2,h4,h5,h7,h8,h9,hZ,i,iA,iD,iH,iL,iM,iT,ia,ib,ic,id,ie,ig,ih,ii,ij,ik,il,im,io,ip,ix,iz,j,j4,jO,jU,jd,jg,jj,jk,jn,jr,js,k,k2,kH,kI,kJ,kK,kL,kP,kS,kT,kV,kW,kn,ko,kp,kt,ku,kv,kw,l5,l9,lJ,lL,lM,le,lo,lx,m,m0,m5,m6,m7,m9,mB,mC,mE,mG,mH,mI,mK,mM,mN,mO,mQ,mS,mT,mU,mW,mX,mY,me,mj,mm,mr,mt,mx,n,na,nb,nd,nf,ng,nh,nj,nl,o,p,q,r,s,w,x;}h930_s_t;static h930_s_t H1S;
#define _hss(X) H1S.X=X;
static u1 Ib,Ia,H1M_c8,H1M_c9;static u32 GR;static u1 CD;static u1 If,Ie,Id,IR,JX,JY;static u32 Hq;static u16 LE;static u8 LD,Ig;
#define _X x1
#define _A a1
#define _N not1
#define _KX0_0(v) (v)
#define _KX0_1(v) Z0(v)
#define _KA1_0(v) (v)
#define _KA1_1(v) 0u
static u32 H1M_O0,H1M_O1,H1M_O2;
#define _ML u1 aa=H1M_c8,ab=H1M_c9,ac=H1S.C,ad=H1S.F,ae=H1S.G,af=H1S.H,ag=H1S.M,ah=H1S.Q,ai=H1S.S,aj=H1S.U,ak=H1S.W,al=H1S.a,am=H1S.a2,an=H1S.a4,ao=H1S.a7,ap=H1S.a9,aq=H1S.aJ,ar=H1S.aL,as=H1S.aQ,at=H1S.aR,au=H1S.aS,av=H1S.aV,aw=H1S.aW,ax=H1S.aX,ay=H1S.aY,az=H1S.aZ,aA=H1S.ad,aB=H1S.ae,aC=H1S.ah,aD=H1S.aj,aE=H1S.al,aF=H1S.an,aG=H1S.ao,aH=H1S.aq,aI=H1S.ar,aJ=H1S.at,aK=H1S.au,aL=H1S.av,aM=H1S.aw,aN=H1S.b,aO=H1S.b0,aP=H1S.b3,aQ=H1S.b4,aR=H1S.b5,aS=H1S.b6,aT=H1S.b7,aU=H1S.b8,aV=H1S.b9,aW=H1S.bC,aX=H1S.bD,aY=H1S.bF,aZ=H1S.bG,a0=H1S.bI,a2=H1S.bJ,a3=H1S.bK,a4=H1S.bL,a5=H1S.bM,a6=H1S.bN,a7=H1S.bO,a8=H1S.bP,a9=H1S.bQ,ba=H1S.bR,bb=H1S.bS,bc=H1S.bT,bd=H1S.bU,be=H1S.bV,bf=H1S.bX,bg=H1S.bZ,bh=H1S.ba,bi=H1S.bw,bj=H1S.c,bk=H1S.cb,bl=H1S.cc,bm=H1S.cd,bn=H1S.ce,bo=H1S.cf,bp=H1S.ci,bq=H1S.cj,br=H1S.ck,bs=H1S.cl,bt=H1S.cm,bu=H1S.cq,bv=H1S.cr,bw=H1S.cs,bx=H1S.ct,by=H1S.cu,bz=H1S.cw,bA=H1S.d,bB=H1S.d2,bC=H1S.d3,bD=H1S.d7,bE=H1S.d8,bF=H1S.d9,bG=H1S.dA,bH=H1S.dC,bI=H1S.dN,bJ=H1S.dO,bK=H1S.dP,bL=H1S.dQ,bM=H1S.dR,bN=H1S.dS,bO=H1S.dT,bP=H1S.du,bQ=H1S.dy,bR=H1S.e,bS=H1S.e1,bT=H1S.eA,bU=H1S.eB,bV=H1S.eC,bW=H1S.eD,bX=H1S.eE,bY=H1S.eF,bZ=H1S.eG,b0=H1S.eH,b1=H1S.eI,b2=H1S.eJ,b3=H1S.eK,b4=H1S.eL,b5=H1S.eM,b6=H1S.eO,b7=H1S.eP,b9=H1S.ea,ca=H1S.eb,cb=H1S.ed,cc=H1S.ee,cd=H1S.ef,ce=H1S.eg,cf=H1S.ei,cg=H1S.ej,ch=H1S.ek,ci=H1S.em,cj=H1S.en,ck=H1S.eo,cl=H1S.er,cm=H1S.eu,cn=H1S.ex,co=H1S.ey,cp=H1S.ez,cq=H1S.f,cr=H1S.h,cs=H1S.h1,ct=H1S.h2,cu=H1S.h4,cv=H1S.h5,cw=H1S.h7,cx=H1S.h8,cy=H1S.h9,cz=H1S.hZ,cA=H1S.i,cB=H1S.iA,cC=H1S.iD,cD=H1S.iH,cE=H1S.iL,cF=H1S.iM,cG=H1S.iT,cH=H1S.ia,cI=H1S.ib,cJ=H1S.ic,cK=H1S.id,cL=H1S.ie,cM=H1S.ig,cN=H1S.ih,cO=H1S.ii,cP=H1S.ij,cQ=H1S.ik,cR=H1S.il,cS=H1S.im,cT=H1S.io,cU=H1S.ip,cV=H1S.ix,cW=H1S.iz,cX=H1S.j,cY=H1S.j4,cZ=H1S.jO,c0=H1S.jU,c1=H1S.jd,c2=H1S.jg,c3=H1S.jj,c4=H1S.jk,c5=H1S.jn,c6=H1S.jr,c7=H1S.js,c8=H1S.k,c9=H1S.k2,da=H1S.kH,db=H1S.kI,dc=H1S.kJ,dd=H1S.kK,de=H1S.kL,df=H1S.kP,dg=H1S.kS,dh=H1S.kT,di=H1S.kV,dj=H1S.kW,dk=H1S.kn,dl=H1S.ko,dm=H1S.kp,dn=H1S.kt,dp=H1S.ku,dq=H1S.kv,dr=H1S.kw,ds=H1S.l5,dt=H1S.l9,du=H1S.lJ,dv=H1S.lL,dw=H1S.lM,dx=H1S.le,dy=H1S.lo,dz=H1S.lx,dA=H1S.m,dB=H1S.m0,dC=H1S.m5,dD=H1S.m6,dE=H1S.m7,dF=H1S.m9,dG=H1S.mB,dH=H1S.mC,dI=H1S.mE,dJ=H1S.mG,dK=H1S.mH,dL=H1S.mI,dM=H1S.mK,dN=H1S.mM,dO=H1S.mN,dP=H1S.mO,dQ=H1S.mQ,dR=H1S.mS,dS=H1S.mT,dT=H1S.mU,dU=H1S.mW,dV=H1S.mX,dW=H1S.mY,dX=H1S.me,dY=H1S.mj,dZ=H1S.mm,d0=H1S.mr,d1=H1S.mt,d2=H1S.mx,d3=H1S.n,d4=H1S.na,d5=H1S.nb,d6=H1S.nd,d7=H1S.nf,d8=H1S.ng,d9=H1S.nh,ea=H1S.nj,eb=H1S.nl,ec=H1S.o,ed=H1S.p,ee=H1S.q,ef=H1S.r,eg=H1S.s,eh=H1S.w,ei=H1S.x;
#define _MS0 _ML u1 va=_X(aa,ab),vb=_X(aB,aa),vc=_X(ab,vb),vd=_X(bi,vc),ve=_X(bP,va),vf=_X(eh,vd),vg=_X(cr,ve),vh=_X(dA,ve),Qbu=_X(aD,eh),vi=_X(ee,vg),vj=_X(ee,vh),vk=_X(at,vj),vl=_X(bG,vk),vm=_X(cV,aa),vn=_X(aC,aa),vo=_X(aC,vn),vp=_X(aD,vm),vq=_X(ed,vo),vr=_X(aX,vo),vs=_X(ai,vd),vt=_X(av,vb),vu=_X(aZ,vb),vv=_X(ag,ve),Qbw=_X(aD,aE),vw=_X(ed,vp),vx=_X(aW,vp),vy=_X(cr,vq),vz=_X(aA,vr),vA=_X(aE,vf),vB=_X(ar,ve),vC=_X(bR,vt),vD=_X(aw,vb),vE=_X(c8,vu),vF=_X(bR,vu),vG=_X(dA,vv),vH=_X(cr,vv),vI=_X(cr,vw),vJ=_X(aA,vx),vK=_X(cq,vz),vL=_X(dA,vB),vM=_X(aq,vB),Qbr=_X(vb,vC),vN=_X(c8,vC),Qbs=_X(vb,vE),vO=_X(bR,vE),vP=_X(aN,vJ),vQ=_X(aN,vK),vR=_X(cX,vL),vS=_X(vd,vM),vT=_X(vf,vM),vU=_X(vs,vM),vV=_X(cA,Qbr),QbF=_X(bR,Qbs),vW=_X(cA,Qbs),vX=_X(cq,vP),vY=_X(cq,vQ),vZ=_X(c8,vV),QbG=_X(c8,QbF),v0=_X(cA,QbF),v1=_X(aN,vX),v2=_X(bR,vZ),v3=_X(ef,QbG),v4=_X(c8,v0),v5=_X(au,vl),v6=_X(ed,v5),v7=_X(vz,v6),v8=_X(vY,v7),QbH=_A(cz,_N(vw)),v9=_N(vm),wa=_A(vC,v9),wb=_A(cX,_N(vI)),wc=_A(vt,v9),QbI=_A(cs,vq),wd=_N(vn),we=_N(vF),wf=_A(wd,we),wg=_A(eg,v3),wh=_A(cX,vy),wi=_N(vu),wj=_A(wd,wi),wk=_N(vD),wl=_A(v9,wk),wm=_N(vN),wn=_A(v9,wm),wo=_A(vE,wd),wp=_A(vO,wd),wq=_X(cF,aa),wr=_X(cG,aa),ws=_X(bJ,wc),wt=_X(bI,wa),wu=_X(a4,wg),Qby=_X(dA,QbH),Qbz=_X(dA,QbI),QbA=_X(dA,wb),QbB=_X(dA,wh),wv=_X(bN,wo),ww=_X(bb,wp),wx=_X(wf,wu),QbC=_X(cX,QbA),QbD=_X(cX,QbB),wy=_X(aY,wq),wz=_X(aj,vd),wA=_X(vd,QbB),wB=_X(vd,Qbz),wC=_X(aG,vb),wD=_X(az,vb),wE=_X(bH,wr),wF=_X(ed,wy),wG=_X(a0,wy),wH=_X(c4,ab),wI=_X(ba,vf),wJ=_X(vf,QbA),wK=_X(vf,wa),wL=_X(vf,QbH),QbW=_X(wp,wA),wM=_X(wj,wA),QbX=_X(wf,wB),wN=_X(wo,wB),wO=_X(bR,wC),wP=_X(c8,wD),wQ=_X(bR,wD),wR=_X(vv,wv),QbY=_X(vh,wx),wS=_X(as,wu),wT=_X(ed,wE),wU=_X(a3,wE),wV=_X(cr,wF),wW=_X(aA,wG),wX=_X(ac,wH),wY=_X(aj,wH),wZ=_X(a4,vz),QbK=_X(wn,wJ),w0=_X(wc,wJ),QbL=_X(Qby,wK),QbM=_X(wl,wL),w1=_X(cB,wM),QbN=_X(cX,wM),QbO=_X(dA,wN),w2=_X(aq,wN),w3=_X(bB,vb),w4=_X(bR,wP),QbP=_X(QbI,wR),w5=_X(vj,wt),QbQ=_X(QbI,wS),w6=_X(ax,vJ),w7=_X(cr,wT),w8=_X(aA,wU),w9=_X(cq,wW),xa=_X(cV,wY),xb=_X(a9,vK),QbR=_X(cX,w0),xc=_X(cW,w0),QbS=_X(wR,w2),xd=_X(vL,ww),xe=_X(bR,w3),QbT=_X(ax,w5),QbU=_X(b9,QbB),xf=_X(b9,QbN),Qb3=_X(ca,QbA),xg=_X(a2,vP),xh=_X(aN,w8),xi=_X(aN,w9),xj=_X(ws,xa),xk=_X(wt,xa),xl=_X(cq,xa),xm=_X(a8,vQ),xn=_X(ca,QbR),Qb4=_X(wh,xd),xo=_X(bb,vS),xp=_X(bO,vT),xq=_X(vV,QbL),xr=_X(vW,QbO),xs=_X(QbL,QbT),Qb5=_X(aq,xf),Qb6=_X(cd,QbC),xt=_X(cd,QbK),xu=_X(a6,vX),xv=_X(cq,xh),xw=_X(cq,xi),xx=_X(bL,xl),xy=_X(a5,vY),Qb7=_X(aq,xn),Qb8=_X(QbD,xo),QbZ=_X(Qby,xp),xz=_X(aq,xp),xA=_X(vZ,QbK),xB=_X(v0,QbW),xC=_X(bc,vl),xD=_X(aF,vl),Qb0=_X(aq,xs),Qb1=_X(aq,xt),xE=_X(cE,wu),xF=_X(a7,v1),xG=_X(aN,xv),xH=_X(wl,xx),Qb2=_X(QbM,xz),xI=_X(v2,QbM),xJ=_X(v4,QbX),xK=_X(aN,xC),xL=_X(aN,xD),xM=_X(xl,xF),xN=_X(v6,ww),xO=_X(v6,wx),xP=_X(cb,xL),xQ=_X(bM,xM),xR=_X(bK,v7),xS=_X(wn,xQ),xT=_X(xP,xQ),xU=_X(v8,wv),xV=_X(wj,xR),xW=_A(cX,_N(wV)),xX=_N(wq),xY=_N(wC),xZ=_A(xX,xY),Qcg=_A(ct,_N(wF)),x0=_N(wO),x2=_A(xX,x0),x3=_A(w6,_N(xk)),x4=_A(_N(xg),_N(xj)),x5=_A(cX,_N(w7)),x6=_N(wr),x7=_A(wD,x6),Qch=_A(cv,_N(wT)),x8=_A(wQ,x6),x9=_A(wZ,_N(xO)),ya=_A(c1,xE),yb=_A(xV,_N(xy)),yc=_A(w3,xX),yd=_A(xe,xX),ye=_A(xH,_N(xu)),yf=_A(xF,_N(xS)),yg=_A(c2,_N(xT)),yh=_N(w4),yi=_A(x6,yh),yj=_N(wP),yk=_A(x6,yj),yl=_A(_N(xm),_N(xU)),ym=_A(xb,xN),yn=_X(ay,aa),yo=_X(c0,aa),Qca=_X(dA,Qcg),Qcb=_X(dA,Qch),Qcc=_X(dA,xW),Qcd=_X(dA,x5),yp=_X(bk,yc),yq=_X(cf,yd),yr=_X(cg,x2),ys=_X(bl,x7),yt=_X(bm,yk),yu=_X(ch,x8),yv=_X(bn,xZ),yw=_X(bo,yi),Qce=_X(cX,Qcc),Qcf=_X(cX,Qcd),yx=_X(ay,yn),yy=_X(bo,Qcf),yz=_X(bd,yo),yA=_X(bQ,yx),yB=_X(aA,yx),yC=_X(vs,Qca),yD=_X(vs,Qcc),yE=_X(ah,vb),yF=_X(an,vb),yG=_X(vv,yq),yH=_X(vg,ys),Qcr=_X(vh,yr),yI=_X(bQ,yz),yJ=_X(cr,yA),yK=_X(aP,yB),yL=_X(vA,Qcb),yM=_X(vA,Qcd),yN=_X(vA,x7),yO=_X(vA,Qch),Qcs=_X(x2,yC),yP=_X(yd,yC),Qct=_X(yc,yD),yQ=_X(xZ,yD),yR=_X(vB,yt),yS=_X(c8,yE),yT=_X(cr,yE),yU=_X(aN,yE),yV=_X(cq,yE),yW=_X(af,vb),Qcu=_X(Qcg,yG),yX=_X(vG,yw),yY=_X(vi,yv),Qcv=_X(x5,yH),Qcw=_X(vj,yu),yZ=_X(cr,yI),y0=_X(bg,wW),y1=_X(c0,wX),y2=_X(aN,yK),Qci=_X(x8,yL),Qcj=_X(yi,yM),Qck=_X(Qcf,yN),Qcl=_X(yk,yO),y3=_X(bC,Qcs),y4=_X(Qcr,Qcs),Qcm=_X(dA,yP),y5=_X(yG,yP),Qcn=_X(cX,yQ),y6=_X(c3,yQ),y7=_X(vL,yp),Qco=_X(Qch,yR),y8=_X(bm,vM),y9=_X(c6,Qct),za=_X(bR,yS),zb=_X(aN,yS),zc=_X(aH,vb),zd=_X(bp,vb),ze=_X(bq,vb),zf=_X(br,vb),Qcp=_X(x5,yX),Qcq=_X(xW,yY),zg=_X(aQ,w8),zh=_X(aT,w9),zi=_X(cq,y1),zj=_X(yz,y1),zk=_X(bf,Qci),zl=_X(Qcw,Qci),zm=_X(c7,Qcj),zn=_X(bD,Qck),Qcy=_X(aq,y4),zo=_X(c5,Qcm),Qcz=_X(aq,y5),QcA=_X(xW,y7),QcB=_X(yL,y8),zp=_X(bk,vU),zq=_X(cc,Qcl),zr=_X(aI,vb),zs=_X(bs,vb),zt=_X(bt,vb),QcC=_X(dd,Qcc),QcD=_X(de,Qcd),QcE=_X(cD,yy),zu=_X(aR,xh),zv=_X(aS,xi),zw=_X(yx,zj),QcF=_X(aq,zl),QcG=_X(Qce,zp),zx=_X(aU,xv),zy=_X(aO,xw),zz=_X(cq,zw),zA=_X(xC,yp),zB=_X(xC,yr),zC=_X(xD,ys),zD=_X(xD,yt),zE=_X(aV,xG),zF=_X(xK,yq),zG=_X(xK,yv),zH=_X(xL,yu),zI=_X(xL,yw),zJ=_X(cm,xP),zK=_X(zi,zJ),zL=_X(aN,zK),zM=_A(_N(y0),_N(zG)),zN=_A(zy,zB),zO=_A(cX,yJ),zP=_N(yn),zQ=_N(yU),zR=_A(zP,zQ),Qcx=_A(cI,yA),zS=_N(yT),zT=_A(zP,zS),zU=_N(zr),zV=_A(zP,zU),zW=_N(yE),zX=_A(zP,zW),zY=_A(zg,zC),zZ=_A(_N(zu),_N(zH)),z0=_A(cX,_N(yZ)),z1=_N(yo),z2=_A(yW,z1),QcN=_A(cK,_N(yI)),z3=_A(zf,z1),z4=_A(zd,z1),z5=_A(yF,z1),z6=_A(zv,_N(zA)),z7=_A(zF,_N(zh)),z8=_A(yV,zP),z9=_A(zb,zP),Aa=_A(yS,zP),Ab=_A(za,zP),Ac=_A(zI,_N(zx)),Ad=_A(zE,_N(zD)),Ae=_N(zt),Af=_A(z1,Ae),Ag=_N(zc),Ah=_A(z1,Ag),Ai=_N(zs),Aj=_A(z1,Ai),Ak=_N(ze),Al=_A(z1,Ak),Am=_X(bv,z4),An=_X(bT,zX),Ao=_X(bY,Aa),Ap=_X(bW,z8),Aq=_X(bU,z3),Ar=_X(bx,Al),As=_X(bu,z2),At=_X(bw,Ah),Au=_X(b0,Aj),Av=_X(cn,zR),Aw=_X(bV,z5),Ax=_X(ak,z0),Ay=_X(aM,QcN),Az=_X(aK,zO),AA=_X(bX,z9),AB=_X(zO,zR),AC=_X(z0,Af),AD=_X(co,zT),QcH=_X(dA,z0),QcI=_X(dA,zO),QcJ=_X(dA,Qcx),QcK=_X(dA,QcN),AE=_X(b6,Qcx),QcL=_X(cX,QcH),QcM=_X(cX,QcI),AF=_X(b3,QcJ),AG=_X(b4,QcJ),AH=_X(z9,AG),AI=_X(ve,Am),AJ=_X(wz,Qcx),AK=_X(wz,QcJ),AL=_X(wz,QcI),AM=_X(wz,QcM),AN=_X(vg,As),AO=_X(aJ,vh),Qc0=_X(Ay,AI),AP=_X(wI,QcN),AQ=_X(wI,QcH),Qc1=_X(z9,AJ),Qc2=_X(zV,AJ),Qc3=_X(Aa,AK),Qc4=_X(zT,AK),Qc5=_X(zX,AL),Qc6=_X(z8,AL),Qc7=_X(Ab,AM),Qc8=_X(zR,AM),AR=_X(vB,Ay),AS=_X(aL,vG),Qc9=_X(vG,AH),AT=_X(b1,vG),AU=_X(bz,vH),AV=_X(by,vi),Qda=_X(Ax,AN),AW=_X(vj,Aq),AX=_X(vj,zV),Qdb=_X(AD,AO),AY=_X(ar,AO),Qdc=_X(am,AE),AZ=_X(ap,yK),A0=_X(ao,yK),Qdd=_X(z4,AP),QcO=_X(Ah,AP),A1=_X(dA,AP),A2=_X(cX,AQ),QcP=_X(z5,AQ),QcQ=_X(Af,AQ),A3=_X(dk,Qc5),A4=_X(dl,Qc8),A5=_X(vL,Az),A6=_X(b5,vM),A7=_X(vM,AJ),A8=_X(vM,AQ),QcR=_X(At,AR),A9=_X(dn,Qc6),Ba=_X(dp,Qc3),Bb=_X(dq,Qc4),QcS=_X(Au,AS),QcT=_X(AC,AT),Bc=_X(Ab,AU),QcU=_X(AB,AV),Bd=_X(b2,vj),QcV=_X(aL,AW),QcW=_X(AF,AX),QcX=_X(Ao,AY),QcY=_X(bE,AF),Be=_X(bE,QcI),QcZ=_X(bF,AG),Bf=_X(bF,QcI),Qdm=_X(dw,QcM),Bg=_X(y1,Am),Bh=_X(y1,Aq),Bi=_X(y1,As),Bj=_X(y1,Aw),Bk=_X(cq,AZ),Bl=_X(cq,A0),Bm=_X(aK,y2),Bn=_X(aJ,y2),Qdn=_X(z3,A1),Qdo=_X(Aj,A1),Bo=_X(vM,A1),Qdp=_X(z2,A2),Qdq=_X(Al,A2),Bp=_X(dm,QcP),Bq=_X(vR,Ax),Qdr=_X(Ap,A5),Br=_X(ar,A5),Qds=_X(AM,A6),Qdt=_X(b7,A7),Bs=_X(bx,A8),Bt=_X(vR,A8),Bu=_X(da,QcO),Bv=_X(db,Qdd),Qdu=_X(zO,Bc),Bw=_X(z0,Bd),Qde=_X(by,Be),Qdf=_X(bz,Bf),Bx=_X(zi,Ar),By=_X(zi,At),Bz=_X(zi,Au),BA=_X(zi,Af),BB=_X(cq,Bm),BC=_X(cq,Bn),BD=_X(cl,Qdn),BE=_X(aq,Qdn),BF=_X(QcS,Qdo),BG=_X(aM,Bo),BH=_X(dr,Qdp),BI=_X(dc,Qdq),Qdg=_X(Ar,Bq),Qdh=_X(An,Br),Qdi=_X(ak,Bs),Qdj=_X(AT,Bt),Qdk=_X(Bd,Bt),BJ=_X(vg,Bt),BK=_X(df,Qc2),BL=_X(dg,QcQ),BM=_X(dh,Qdo),Qdl=_X(z5,Bw),BN=_X(bZ,BA),BO=_X(zw,An),BP=_X(zw,Av),BQ=_X(zw,zV),BR=_X(zw,AD),QdE=_X(QcV,BE),QdF=_X(aq,BF),QdG=_X(bw,BG),QdH=_X(dv,BG),QdI=_X(du,BJ),BS=_X(di,Qc7),BT=_X(dj,Qc1),BU=_X(zz,Bk),BV=_X(zz,Ao),BW=_X(zz,Ap),BX=_X(cp,BQ),BY=_X(AA,BU),BZ=_X(xP,Ab),B0=_X(aL,zK),B1=_X(bh,zK),B2=_X(bS,BZ),B3=_X(aM,zL),B4=_X(ak,zL),B5=_X(cq,B0),B6=_X(cq,B1),B7=_X(cq,B3),B8=_X(cq,B4),B9=_A(A0,_N(BP)),Ca=_A(_N(Bn),_N(BR)),Cb=_A(_N(AZ),_N(BX)),Cc=_A(Bm,_N(BO)),Cd=_A(Bi,B8),Ce=_A(Bh,_N(B5)),Cf=_A(Bg,_N(B7)),Cg=_A(Bj,B6),Ch=_A(BW,_N(BB)),Ci=_A(Bk,_N(BY)),Cj=_A(BC,BV),Ck=_A(B2,_N(Bl)),Cl=_A(_N(BN),_N(B1)),Cm=_A(B3,_N(By)),Cn=_A(B0,_N(Bz)),Co=_A(_N(Bx),_N(B4)),Qdv=_X(y6,zM),Qdw=_X(y3,zN),Qdx=_X(A4,B9),Qdy=_X(Bb,Ca),Qdz=_X(BK,Cb),QdA=_X(A3,Cc),QdB=_X(xq,x3),QdC=_X(xc,x4),QdD=_X(zn,zY),QdJ=_X(zk,zZ),QdK=_X(BH,Cd),QdL=_X(BD,Ce),QdM=_X(Bv,Cf),QdN=_X(Bp,Cg),QdO=_X(xJ,x9),QdP=_X(al,ya),QdQ=_X(w1,yb),QdR=_X(y9,z6),QdS=_X(zo,z7),QdT=_X(A9,Ch),QdU=_X(BT,Ci),QdV=_X(Ba,Cj),QdW=_X(BS,Ck),QdX=_X(xI,ye),QdY=_X(xA,yf),QdZ=_X(al,yg),Qd0=_X(zm,Ac),Qd1=_X(zq,Ad),Qd2=_X(BL,Cl),Qd3=_X(Bu,Cm),Qd4=_X(BM,Cn),Qd5=_X(BI,Co),Qd6=_X(xr,yl),Qd7=_X(xB,ym),Qa=az,Qb=aH,Qc=bp,Qd=bq,Qe=bA,Qf=bB,Qg=aZ,Qh=be,Qi=bj,Qj=ci,Qk=cj,Ql=ck,Qm=cu,Qn=cw,Qo=cx,Qp=cy,Qq=cC,Qr=ce,Qs=c9,Qt=ds,Qu=dt,Qv=cH,Qw=cJ,Qx=cL,Qy=cM,Qz=cN,QA=cO,QB=cP,QC=cQ,QD=cR,QE=cS,QF=cT,QG=cU,QH=cY,QI=cZ,QJ=dW,QK=dX,QL=dY,QM=dZ,QN=d0,QO=d1,QP=d2,QQ=d3,QR=d4,QS=d5,QT=d6,QU=d7,QV=d8,QW=d9,QX=ea,QY=eb,QZ=ec,Q0=eg,Q1=ei,Q2=dx,Q3=dy,Q4=dz,Q5=dB,Q6=dC,Q7=dD,Q8=dE,Q9=dF,Qba=dG,Qbb=dH,Qbc=dI,Qbd=dJ,Qbe=dK,Qbf=dL,Qbg=dM,Qbh=dN,Qbi=dO,Qbj=dP,Qbk=dQ,Qbl=dR,Qbm=dS,Qbn=dT,Qbo=dU,Qbp=dV,Qbq=ad,Qbt=aD,Qbv=aY,Qbx=ae,QbE=ay,QbJ=af,QbV=bd,Qb9=ah;
#define _MS1S u1 em=_X(aD,aa),eo=_X(ed,vn),ep=_X(aX,vn),er=_X(ed,em),es=_X(aW,em),et=_X(cr,eo),eu=_X(aA,ep),ev=_X(cr,er),ew=_X(aA,es),ex=_X(cq,eu),ey=_X(aN,ew),ez=_X(aN,ex),eA=_X(cq,ey),eB=_X(cq,ez),eC=_X(aN,eA),e4=_X(aY,aa),e9=_X(bH,aa),fa=_X(ed,e4),fb=_X(a0,e4),fl=_X(ed,e9),fm=_X(a3,e9),fn=_X(cr,fa),fo=_X(aA,fb),fp=_X(a4,eu),fB=_X(ax,ew),fC=_X(cr,fl),fD=_X(aA,fm),fE=_X(cq,fo),fF=_X(a9,ex),fO=_X(a2,ey),fP=_X(aN,fD),fQ=_X(aN,fE),fU=_X(a8,ez),f3=_X(a6,eA),f4=_X(cq,fP),f5=_X(cq,fQ),f7=_X(a5,eB),gf=_X(a7,eC),gg=_X(aN,f4),hi=_X(bd,aa),hj=_X(bQ,yn),hk=_X(aA,yn),hq=_X(bQ,hi),hr=_X(cr,hj),hs=_X(aP,hk),hH=_X(cr,hq),hI=_X(bg,fo),hJ=_X(aN,hs),hZ=_X(aQ,fD),h0=_X(aT,fE),ih=_X(aR,fP),ii=_X(aS,fQ),im=_X(aU,f4),io=_X(aO,f5),iu=_X(aV,gg),j3=_X(ap,hs),j4=_X(ao,hs),kA=_X(cq,j3),kB=_X(cq,j4),kC=_X(aK,hJ),kD=_X(aJ,hJ),k1=_X(cq,kC),k2=_X(cq,kD);
#define _R0C Ra=az,Rb=aH,Rc=bp,Rd=bq,Re=bA,Rf=bB,Rg=aZ,Rh=be,Ri=bj,Rj=ci,Rk=cj,Rl=ck,Rm=cu,Rn=cw,Ro=cx,Rp=cy,Rq=cC,Rr=ce,Rs=c9,Rt=ds,Ru=dt,Rv=cH,Rw=cJ,Rx=cL,Ry=cM,Rz=cN,RA=cO,RB=cP,RC=cQ,RD=cR,RE=cS,RF=cT,RG=cU,RH=cY,RI=cZ,RJ=dW,RK=dX,RL=dY,RM=dZ,RN=d0,RO=d1,RP=d2,RQ=d3,RR=d4,RS=d5,RT=d6,RU=d7,RV=d8,RW=d9,RX=ea,RY=eb,RZ=ec,R0=eg,R1=ei,R2=dx,R3=dy,R4=dz,R5=dB,R6=dC,R7=dD,R8=dE,R9=dF,Rba=dG,Rbb=dH,Rbc=dI,Rbd=dJ,Rbe=dK,Rbf=dL,Rbg=dM,Rbh=dN,Rbi=dO,Rbj=dP,Rbk=dQ,Rbl=dR,Rbm=dS,Rbn=dT,Rbo=dU,Rbp=dV,Rbq=ad,Rbr=Qbr,Rbs=Qbs,Rbt=_N(aD),Rbu=_N(Qbu),Rbv=_N(aY),Rbw=_N(Qbw),Rbx=ae,
#define _MS1A _MS1S u1 ej=_N(aa),eD=_X(v6,eu),eE=_X(eB,eD),eG=_A(cz,_N(er)),eH=_A(ej,vC),eJ=_A(cX,_N(ev)),eK=_A(ej,vt),eL=_A(cs,eo),eM=_A(ej,we),eN=_A(cX,et),eO=_A(ej,wi),eP=_A(ej,wk),eQ=_A(ej,wm),eR=_A(ej,vE),eS=_A(ej,vO),eT=_X(bJ,eK),eU=_X(bI,eH),eV=_X(dA,eG),eW=_X(dA,eL),eX=_X(dA,eJ),eY=_X(dA,eN),eZ=_X(bN,eR),e0=_X(bb,eS),e1=_X(wu,eM),e2=_X(cX,eX),e3=_X(cX,eY),e6=_X(vd,eY),e7=_X(vd,eW),fc=_X(vf,eX),fd=_X(vf,eH),fe=_X(vf,eG),ff=_X(eS,e6),fg=_X(eO,e6),fh=_X(eM,e7),fi=_X(eR,e7),fj=_X(vv,eZ),fk=_X(vh,e1),fq=_X(eQ,fc),fr=_X(eK,fc),fs=_X(eV,fd),ft=_X(eP,fe),fu=_X(cB,fg),fv=_X(cX,fg),fw=_X(dA,fi),fx=_X(aq,fi),fy=_X(eL,fj),fz=_X(vj,eU),fA=_X(wS,eL),fG=_X(cX,fr),fH=_X(cW,fr),fI=_X(fj,fx),fJ=_X(vL,e0),fK=_X(ax,fz),fL=_X(b9,eY),fM=_X(b9,fv),fN=_X(ca,eX),fR=_X(wY,eT),fS=_X(wY,eU),fT=_X(cq,wY),fV=_X(ca,fG),fW=_X(eN,fJ),fX=_X(vV,fs),fY=_X(vW,fw),fZ=_X(fs,fK),f0=_X(aq,fM),f1=_X(cd,e2),f2=_X(cd,fq),f6=_X(bL,fT),f8=_X(aq,fV),f9=_X(xo,e3),ga=_X(xp,eV),gb=_X(vZ,fq),gc=_X(v0,ff),gd=_X(aq,fZ),ge=_X(aq,f2),gh=_X(eP,f6),gi=_X(xz,ft),gj=_X(v2,ft),gk=_X(v4,fh),gl=_X(fT,gf),gm=_X(v6,e0),gn=_X(v6,e1),go=_X(bM,gl),gp=_X(bK,eD),gq=_X(eQ,go),gr=_X(xP,go),gs=_X(eE,eZ),gt=_X(eO,gp),gv=_A(cX,_N(fn)),gw=_A(ej,xY),gy=_A(ct,_N(fa)),gz=_A(ej,x0),gB=_A(fB,_N(fS)),gE=_A(_N(fO),_N(fR)),gG=_A(cX,_N(fC)),gH=_A(ej,wD),gJ=_A(cv,_N(fl)),gK=_A(ej,wQ),gM=_A(fp,_N(gn)),gO=_A(gt,_N(f7)),gP=_A(ej,w3),gQ=_A(ej,xe),gS=_A(gh,_N(f3)),gU=_A(gf,_N(gq)),gW=_A(c2,_N(gr)),gX=_A(ej,yh),gY=_A(ej,yj),g1=_A(_N(fU),_N(gs)),g2=_A(fF,gm),g3=_X(dA,gy),g4=_X(dA,gJ),g5=_X(dA,gv),g6=_X(dA,gG),g7=_X(bk,gP),g8=_X(cf,gQ),g9=_X(cg,gz),ha=_X(bl,gH),hb=_X(bm,gY),hc=_X(ch,gK),hd=_X(bn,gw),he=_X(bo,gX),hf=_X(cX,g5),hg=_X(cX,g6),hh=_X(bo,hg),hl=_X(vs,g3),hm=_X(vs,g5),hn=_X(vv,g8),ho=_X(vg,ha),hp=_X(vh,g9),ht=_X(vA,g4),hu=_X(vA,g6),hv=_X(vA,gH),hw=_X(vA,gJ),hx=_X(gz,hl),hy=_X(gQ,hl),hz=_X(gP,hm),hA=_X(gw,hm),hB=_X(vB,hb),hC=_X(gy,hn),hD=_X(vG,he),hE=_X(vi,hd),hF=_X(gG,ho),hG=_X(vj,hc),hK=_X(gK,ht),hL=_X(gX,hu),hM=_X(hg,hv),hN=_X(gY,hw),hO=_X(bC,hx),hP=_X(hp,hx),hQ=_X(dA,hy),hR=_X(hn,hy),hS=_X(cX,hA),hT=_X(c3,hA),hU=_X(vL,g7),hV=_X(gJ,hB),hW=_X(c6,hz),hX=_X(gG,hD),hY=_X(gv,hE),h1=_X(cq,wX),h2=_X(wX,hi),h3=_X(bf,hK),h4=_X(hG,hK),h5=_X(c7,hL),h6=_X(bD,hM),h7=_X(aq,hP),h8=_X(c5,hQ),h9=_X(aq,hR),ia=_X(gv,hU),ib=_X(y8,ht),ic=_X(cc,hN),id=_X(dd,g5),ie=_X(de,g6),ig=_X(cD,hh),ij=_X(yn,h2),ik=_X(aq,h4),il=_X(zp,hf),ip=_X(cq,ij),iq=_X(xC,g7),ir=_X(xC,g9),is=_X(xD,ha),it=_X(xD,hb),iv=_X(xK,g8),iw=_X(xK,hd),ix=_X(xL,hc),iy=_X(xL,he),iz=_X(zJ,h1),iA=_X(aN,iz),iD=_A(_N(hI),_N(iw)),iE=_A(io,ir),iF=_A(cX,hr),iG=_A(ej,zQ),iH=_A(cI,hj),iI=_A(ej,zS),iJ=_A(ej,zU),iK=_A(ej,zW),iL=_A(hZ,is),iO=_A(_N(ih),_N(ix)),iQ=_A(cX,_N(hH)),iR=_A(ej,yW),iT=_A(cK,_N(hq)),iU=_A(ej,zf),iV=_A(ej,zd),iW=_A(ej,yF),iY=_A(ii,_N(iq)),i0=_A(iv,_N(h0)),i1=_A(ej,yV),i2=_A(ej,zb),i3=_A(ej,yS),i4=_A(ej,za),i6=_A(iy,_N(im)),i8=_A(iu,_N(it)),i9=_A(ej,Ae),ja=_A(ej,Ag),jb=_A(ej,Ai),jc=_A(ej,Ak),jd=_X(bv,iV),je=_X(bT,iK),jf=_X(bY,i3),jg=_X(bW,i1),jh=_X(bU,iU),ji=_X(bx,jc),jj=_X(bu,iR),jk=_X(bw,ja),jl=_X(b0,jb),jm=_X(cn,iG),jn=_X(bV,iW),jo=_X(ak,iQ),jp=_X(aM,iT),jq=_X(aK,iF),jr=_X(bX,i2),js=_X(iF,iG),jt=_X(iQ,i9),ju=_X(co,iI),jv=_X(dA,iQ),jw=_X(dA,iF),jx=_X(dA,iH),jy=_X(dA,iT),jz=_X(b6,iH),jA=_X(cX,jv),jB=_X(cX,jw),jC=_X(b3,jx),jD=_X(b4,jx),jE=_X(i2,jD),jF=_X(ve,jd),jG=_X(wz,iH),jH=_X(wz,jx),jI=_X(wz,jw),jJ=_X(wz,jB),jK=_X(vg,jj),jL=_X(jp,jF),jM=_X(wI,iT),jN=_X(wI,jv),jO=_X(i2,jG),jP=_X(iJ,jG),jQ=_X(i3,jH),jR=_X(iI,jH),jS=_X(iK,jI),jT=_X(i1,jI),jU=_X(i4,jJ),jV=_X(iG,jJ),jW=_X(vB,jp),jX=_X(vG,jE),jY=_X(jo,jK),jZ=_X(vj,jh),j0=_X(vj,iJ),j1=_X(AO,ju),j2=_X(am,jz),j5=_X(iV,jM),j6=_X(ja,jM),j7=_X(dA,jM),j8=_X(cX,jN),j9=_X(iW,jN),ka=_X(i9,jN),kb=_X(dk,jS),kc=_X(dl,jV),kd=_X(vL,jq),ke=_X(vM,jG),kf=_X(vM,jN),kg=_X(jk,jW),kh=_X(dn,jT),ki=_X(dp,jQ),kj=_X(dq,jR),kk=_X(AS,jl),kl=_X(AT,jt),km=_X(AU,i4),kn=_X(AV,js),ko=_X(aL,jZ),kp=_X(jC,j0),kq=_X(AY,jf),kr=_X(bE,jC),ks=_X(bE,jw),kt=_X(bF,jD),ku=_X(bF,jw),kv=_X(dw,jB),kw=_X(wX,jd),kx=_X(wX,jh),ky=_X(wX,jj),kz=_X(wX,jn),kE=_X(iU,j7),kF=_X(jb,j7),kG=_X(vM,j7),kH=_X(iR,j8),kI=_X(jc,j8),kJ=_X(dm,j9),kK=_X(vR,jo),kL=_X(jg,kd),kM=_X(ar,kd),kN=_X(A6,jJ),kO=_X(b7,ke),kP=_X(bx,kf),kQ=_X(vR,kf),kR=_X(da,j6),kS=_X(db,j5),kT=_X(iF,km),kU=_X(Bd,iQ),kV=_X(by,ks),kW=_X(bz,ku),kX=_X(h1,ji),kY=_X(h1,jk),kZ=_X(h1,jl),k0=_X(h1,i9),k3=_X(cl,kE),k4=_X(aq,kE),k5=_X(kk,kF),k6=_X(aM,kG),k7=_X(dr,kH),k8=_X(dc,kI),k9=_X(ji,kK),la=_X(je,kM),lb=_X(ak,kP),lc=_X(AT,kQ),ld=_X(Bd,kQ),le=_X(vg,kQ),lf=_X(df,jP),lg=_X(dg,ka),lh=_X(dh,kF),li=_X(iW,kU),lj=_X(bZ,k0),lk=_X(ij,je),ll=_X(ij,jm),lm=_X(ij,iJ),ln=_X(ij,ju),lo=_X(ko,k4),lp=_X(aq,k5),lq=_X(bw,k6),lr=_X(dv,k6),ls=_X(du,le),lt=_X(di,jU),lu=_X(dj,jO),lv=_X(ip,kA),lw=_X(ip,jf),lx=_X(ip,jg),ly=_X(cp,lm),lz=_X(jr,lv),lA=_X(xP,i4),lB=_X(aL,iz),lC=_X(bh,iz),lD=_X(bS,lA),lE=_X(aM,iA),lF=_X(ak,iA),lG=_X(cq,lB),lH=_X(cq,lC),lI=_X(cq,lE),lJ=_X(cq,lF),lL=_A(j4,_N(ll)),lO=_A(_N(kD),_N(ln)),lR=_A(_N(j3),_N(ly)),lT=_A(kC,_N(lk)),lU=_A(ky,lJ),lW=_A(kx,_N(lG)),lY=_A(kw,_N(lI)),lZ=_A(kz,lH),l1=_A(lx,_N(k1)),l3=_A(kA,_N(lz)),l4=_A(k2,lw),l6=_A(lD,_N(kB)),l9=_A(_N(lj),_N(lC)),mb=_A(lE,_N(kY)),md=_A(lB,_N(kZ)),mg=_A(_N(kX),_N(lF)),mh=_X(hT,iD),mi=_X(hO,iE),mj=_X(kc,lL),mk=_X(kj,lO),ml=_X(lf,lR),mm=_X(kb,lT),mn=_X(fX,gB),mo=_X(fH,gE),mp=_X(h6,iL),mq=_X(h3,iO),mr=_X(k7,lU),ms=_X(k3,lW),mt=_X(kS,lY),mu=_X(kJ,lZ),mv=_X(gk,gM),mw=_X(fu,gO),mx=_X(hW,iY),my=_X(h8,i0),mz=_X(kh,l1),mA=_X(lu,l3),mB=_X(ki,l4),mC=_X(lt,l6),mD=_X(gj,gS),mE=_X(gb,gU),mF=_X(al,gW),mG=_X(h5,i6),mH=_X(ic,i8),mI=_X(lg,l9),mJ=_X(kR,mb),mK=_X(lh,md),mL=_X(k8,mg),mM=_X(fY,g1),mN=_X(gc,g2),_R0C Rby=eV,Rbz=eW,RbA=eX,RbB=eY,RbC=e2,RbD=e3,RbE=_N(ay),RbF=QbF,RbG=QbG,RbH=eG,RbI=eL,RbJ=af,RbK=fq,RbL=fs,RbM=ft,RbN=fv,RbO=fw,RbP=fy,RbQ=fA,RbR=fG,RbS=fI,RbT=fK,RbU=fL,RbV=_N(bd),RbW=ff,RbX=fh,RbY=fk,RbZ=ga,Rb0=gd,Rb1=ge,Rb2=gi,Rb3=fN,Rb4=fW,Rb5=f0,Rb6=f1,Rb7=f8,Rb8=f9,Rb9=ah,Rca=g3,Rcb=g4,Rcc=g5,Rcd=g6,Rce=hf,Rcf=hg,Rcg=gy,Rch=gJ,Rci=hK,Rcj=hL,Rck=hM,Rcl=hN,Rcm=hQ,Rcn=hS,Rco=hV,Rcp=hX,Rcq=hY,Rcr=hp,Rcs=hx,Rct=hz,Rcu=hC,Rcv=hF,Rcw=hG,Rcx=iH,Rcy=h7,Rcz=h9,RcA=ia,RcB=ib,RcC=id,RcD=ie,RcE=ig,RcF=ik,RcG=il,RcH=jv,RcI=jw,RcJ=jx,RcK=jy,RcL=jA,RcM=jB,RcN=iT,RcO=j6,RcP=j9,RcQ=ka,RcR=kg,RcS=kk,RcT=kl,RcU=kn,RcV=ko,RcW=kp,RcX=kq,RcY=kr,RcZ=kt,Rc0=jL,Rc1=jO,Rc2=jP,Rc3=jQ,Rc4=jR,Rc5=jS,Rc6=jT,Rc7=jU,Rc8=jV,Rc9=jX,Rda=jY,Rdb=j1,Rdc=j2,Rdd=j5,Rde=kV,Rdf=kW,Rdg=k9,Rdh=la,Rdi=lb,Rdj=lc,Rdk=ld,Rdl=li,Rdm=kv,Rdn=kE,Rdo=kF,Rdp=kH,Rdq=kI,Rdr=kL,Rds=kN,Rdt=kO,Rdu=kT,Rdv=mh,Rdw=mi,Rdx=mj,Rdy=mk,Rdz=ml,RdA=mm,RdB=mn,RdC=mo,RdD=mp,RdE=lo,RdF=lp,RdG=lq,RdH=lr,RdI=ls,RdJ=mq,RdK=mr,RdL=ms,RdM=mt,RdN=mu,RdO=mv,RdP=QdP,RdQ=mw,RdR=mx,RdS=my,RdT=mz,RdU=mA,RdV=mB,RdW=mC,RdX=mD,RdY=mE,RdZ=mF,Rd0=mG,Rd1=mH,Rd2=mI,Rd3=mJ,Rd4=mK,Rd5=mL,Rd6=mM,Rd7=mN;
#define _MS1B _MS1S u1 mO=_X(aa,va),mP=_X(va,vb),mQ=_X(bi,mP),mR=_X(bP,mO),mS=_X(eh,mQ),mT=_X(cr,mR),mU=_X(dA,mR),mV=_X(ee,mT),mW=_X(ee,mU),mX=_X(at,mW),mY=_X(bG,mX),m0=_X(ai,mQ),m2=_X(ag,mR),m4=_X(aE,mS),m5=_X(ar,mR),m8=_X(dA,m2),m9=_X(cr,m2),na=_X(dA,m5),nb=_X(aq,m5),nd=_X(cX,na),ne=_X(mQ,nb),nf=_X(mS,nb),ng=_X(m0,nb),nh=_X(au,mY),ni=_X(ed,nh),nj=_X(eu,ni),nk=_X(eB,nj),nl=_A(cz,er),nm=_A(aa,_N(vC)),nn=_A(cX,ev),no=_A(aa,_N(vt)),np=_A(cs,_N(eo)),nq=_A(aa,vF),nr=_A(cX,_N(et)),ns=_A(aa,vu),nt=_A(aa,vD),nu=_A(aa,vN),nv=_A(aa,_N(vE)),nw=_A(aa,_N(vO)),nx=_X(bJ,no),ny=_X(bI,nm),nz=_X(dA,nl),nA=_X(dA,np),nB=_X(dA,nn),nC=_X(dA,nr),nD=_X(bN,nv),nE=_X(bb,nw),nF=_X(wu,nq),nG=_X(cX,nB),nH=_X(cX,nC),nI=_X(aj,mQ),nJ=_X(mQ,nC),nK=_X(mQ,nA),nM=_X(c4,va),nN=_X(ba,mS),nO=_X(mS,nB),nP=_X(mS,nm),nQ=_X(mS,nl),nR=_X(nw,nJ),nS=_X(ns,nJ),nT=_X(nq,nK),nU=_X(nv,nK),nW=_X(m2,nD),nX=_X(mU,nF),nY=_X(ac,nM),nZ=_X(aj,nM),n1=_X(nu,nO),n2=_X(no,nO),n3=_X(nz,nP),n4=_X(nt,nQ),n5=_X(cB,nS),n6=_X(cX,nS),n7=_X(dA,nU),n8=_X(aq,nU),oa=_X(np,nW),ob=_X(mW,ny),oc=_X(wS,np),of=_X(cX,n2),og=_X(cW,n2),oh=_X(nW,n8),oi=_X(na,nE),ok=_X(ax,ob),ol=_X(b9,nC),om=_X(b9,n6),on=_X(ca,nB),oo=_X(nx,nZ),op=_X(ny,nZ),oq=_X(cq,nZ),os=_X(ca,of),ot=_X(nr,oi),ou=_X(bb,ne),ov=_X(bO,nf),ow=_X(vV,n3),ox=_X(vW,n7),oy=_X(n3,ok),oz=_X(aq,om),oA=_X(cd,nG),oB=_X(cd,n1),oC=_X(bL,oq),oD=_X(aq,os),oE=_X(nH,ou),oF=_X(nz,ov),oG=_X(aq,ov),oH=_X(vZ,n1),oI=_X(v0,nR),oJ=_X(bc,mY),oK=_X(aF,mY),oL=_X(aq,oy),oM=_X(aq,oB),oO=_X(nt,oC),oQ=_X(n4,oG),oR=_X(v2,n4),oS=_X(v4,nT),oT=_X(aN,oJ),oU=_X(aN,oK),oV=_X(gf,oq),oW=_X(ni,nE),oX=_X(ni,nF),oY=_X(cb,oU),oZ=_X(bM,oV),o0=_X(bK,nj),o2=_X(nu,oZ),o3=_X(oY,oZ),o4=_X(nk,nD),o5=_X(ns,o0),o7=_A(cX,fn),o8=_A(aa,wC),o9=_A(ct,fa),pa=_A(aa,wO),pb=_A(_N(fB),op),pc=_A(fO,oo),pd=_A(cX,fC),pe=_A(aa,_N(wD)),pf=_A(cv,fl),pg=_A(aa,_N(wQ)),pi=_A(_N(fp),_N(oX)),pj=_A(f7,_N(o5)),pk=_A(aa,_N(w3)),pl=_A(aa,_N(xe)),pm=_A(f3,_N(oO)),po=_A(_N(gf),_N(o2)),pq=_A(c2,_N(o3)),pr=_A(aa,w4),ps=_A(aa,wP),pu=_A(fU,_N(o4)),pv=_A(_N(fF),oW),pw=_X(dA,o9),px=_X(dA,pf),py=_X(dA,o7),pz=_X(dA,pd),pA=_X(bk,pk),pB=_X(cf,pl),pC=_X(cg,pa),pD=_X(bl,pe),pE=_X(bm,ps),pF=_X(ch,pg),pG=_X(bn,o8),pH=_X(bo,pr),pI=_X(cX,py),pJ=_X(cX,pz),pK=_X(bo,pJ),pM=_X(m0,pw),pN=_X(m0,py),pP=_X(m2,pB),pQ=_X(mT,pD),pR=_X(mU,pC),pT=_X(m4,px),pU=_X(m4,pz),pV=_X(m4,pe),pW=_X(m4,pf),pX=_X(pa,pM),pY=_X(pl,pM),pZ=_X(pk,pN),p0=_X(o8,pN),p1=_X(m5,pE),p5=_X(o9,pP),p6=_X(m8,pH),p7=_X(mV,pG),p8=_X(pd,pQ),p9=_X(mW,pF),qa=_X(pg,pT),qb=_X(pr,pU),qc=_X(pJ,pV),qd=_X(ps,pW),qe=_X(bC,pX),qf=_X(pR,pX),qg=_X(dA,pY),qh=_X(pP,pY),qi=_X(cX,p0),qj=_X(c3,p0),qk=_X(na,pA),ql=_X(pf,p1),qm=_X(bm,nb),qn=_X(c6,pZ),qs=_X(pd,p6),qt=_X(o7,p7),qv=_X(cq,nY),qw=_X(hi,nY),qx=_X(bf,qa),qy=_X(p9,qa),qz=_X(c7,qb),qA=_X(bD,qc),qB=_X(aq,qf),qC=_X(c5,qg),qD=_X(aq,qh),qE=_X(o7,qk),qF=_X(pT,qm),qG=_X(bk,ng),qH=_X(cc,qd),qI=_X(dd,py),qJ=_X(de,pz),qK=_X(cD,pK),qM=_X(yn,qw),qN=_X(aq,qy),qO=_X(pI,qG),qQ=_X(cq,qM),qR=_X(oJ,pA),qS=_X(oJ,pC),qT=_X(oK,pD),qU=_X(oK,pE),qW=_X(oT,pB),qX=_X(oT,pG),qY=_X(oU,pF),qZ=_X(oU,pH),q0=_X(cm,oY),q1=_X(qv,q0),q2=_X(aN,q1),q4=_A(hI,_N(qX)),q5=_A(_N(io),qS),q6=_A(cX,_N(hr)),q7=_A(aa,yU),q8=_A(cI,_N(hj)),q9=_A(aa,yT),ra=_A(aa,zr),rb=_A(aa,yE),rc=_A(_N(hZ),qT),re=_A(ih,_N(qY)),rf=_A(cX,hH),rg=_A(aa,_N(yW)),rh=_A(cK,hq),ri=_A(aa,_N(zf)),rj=_A(aa,_N(zd)),rk=_A(aa,_N(yF)),rm=_A(_N(ii),_N(qR)),rn=_A(h0,qW),ro=_A(aa,_N(yV)),rp=_A(aa,_N(zb)),rq=_A(aa,_N(yS)),rr=_A(aa,_N(za)),rs=_A(im,qZ),ru=_A(_N(iu),_N(qU)),rv=_A(aa,zt),rw=_A(aa,zc),rx=_A(aa,zs),ry=_A(aa,ze),rz=_X(bv,rj),rA=_X(bT,rb),rB=_X(bY,rq),rC=_X(bW,ro),rD=_X(bU,ri),rE=_X(bx,ry),rF=_X(bu,rg),rG=_X(bw,rw),rH=_X(b0,rx),rI=_X(cn,q7),rJ=_X(bV,rk),rK=_X(ak,rf),rL=_X(aM,rh),rM=_X(aK,q6),rN=_X(bX,rp),rO=_X(q6,q7),rP=_X(rf,rv),rQ=_X(co,q9),rR=_X(dA,rf),rS=_X(dA,q6),rT=_X(dA,q8),rU=_X(dA,rh),rV=_X(b6,q8),rW=_X(cX,rR),rX=_X(cX,rS),rY=_X(b3,rT),rZ=_X(b4,rT),r0=_X(rp,rZ),r1=_X(mR,rz),r2=_X(nI,q8),r3=_X(nI,rT),r4=_X(nI,rS),r5=_X(nI,rX),r6=_X(mT,rF),r7=_X(aJ,mU),r8=_X(rL,r1),r9=_X(nN,rh),sa=_X(nN,rR),sb=_X(rp,r2),sc=_X(ra,r2),sd=_X(rq,r3),se=_X(q9,r3),sf=_X(rb,r4),sg=_X(ro,r4),sh=_X(rr,r5),si=_X(q7,r5),sj=_X(m5,rL),sk=_X(aL,m8),sl=_X(m8,r0),sm=_X(b1,m8),sn=_X(bz,m9),so=_X(by,mV),sp=_X(rK,r6),sq=_X(mW,rD),sr=_X(mW,ra),ss=_X(rQ,r7),st=_X(ar,r7),su=_X(am,rV),sw=_X(rj,r9),sx=_X(rw,r9),sy=_X(dA,r9),sz=_X(cX,sa),sA=_X(rk,sa),sB=_X(rv,sa),sC=_X(dk,sf),sD=_X(dl,si),sE=_X(na,rM),sF=_X(b5,nb),sG=_X(nb,r2),sH=_X(nb,sa),sI=_X(rG,sj),sJ=_X(dn,sg),sK=_X(dp,sd),sL=_X(dq,se),sM=_X(rH,sk),sN=_X(rP,sm),sO=_X(rr,sn),sP=_X(rO,so),sQ=_X(b2,mW),sR=_X(aL,sq),sS=_X(rY,sr),sT=_X(rB,st),sU=_X(bE,rY),sV=_X(bE,rS),sW=_X(bF,rZ),sX=_X(bF,rS),sY=_X(dw,rX),sZ=_X(nY,rz),s1=_X(nY,rD),s3=_X(nY,rF),s5=_X(nY,rJ),s9=_X(ri,sy),ta=_X(rx,sy),tb=_X(nb,sy),tc=_X(rg,sz),td=_X(ry,sz),te=_X(dm,sA),tf=_X(nd,rK),tg=_X(rC,sE),th=_X(ar,sE),ti=_X(r5,sF),tj=_X(b7,sG),tk=_X(bx,sH),tl=_X(nd,sH),tm=_X(da,sx),tn=_X(db,sw),to=_X(q6,sO),tp=_X(rf,sQ),tq=_X(by,sV),tr=_X(bz,sX),ts=_X(qv,rE),tt=_X(qv,rG),tu=_X(qv,rH),tv=_X(qv,rv),tx=_X(cl,s9),ty=_X(aq,s9),tz=_X(sM,ta),tA=_X(aM,tb),tB=_X(dr,tc),tC=_X(dc,td),tD=_X(rE,tf),tE=_X(rA,th),tF=_X(ak,tk),tG=_X(sm,tl),tH=_X(sQ,tl),tI=_X(mT,tl),tJ=_X(df,sc),tK=_X(dg,sB),tL=_X(dh,ta),tM=_X(rk,tp),tN=_X(bZ,tv),tO=_X(qM,rA),tP=_X(qM,rI),tQ=_X(qM,ra),tR=_X(qM,rQ),tS=_X(sR,ty),tT=_X(aq,tz),tU=_X(bw,tA),tV=_X(dv,tA),tW=_X(du,tI),tX=_X(di,sh),tY=_X(dj,sb),tZ=_X(kA,qQ),t0=_X(qQ,rB),t2=_X(qQ,rC),t4=_X(cp,tQ),t5=_X(rN,tZ),t6=_X(oY,rr),t7=_X(aL,q1),t9=_X(bh,q1),ua=_X(bS,t6),ub=_X(aM,q2),ud=_X(ak,q2),ue=_X(cq,t7),uf=_X(cq,t9),uh=_X(cq,ub),ui=_X(cq,ud),uk=_A(_N(j4),tP),ul=_A(kD,tR),um=_A(j3,t4),un=_A(_N(kC),tO),uo=_A(_N(s3),_N(ui)),up=_A(_N(s1),ue),uq=_A(_N(sZ),uh),ur=_A(_N(s5),_N(uf)),us=_A(k1,_N(t2)),uu=_A(_N(kA),_N(t5)),uv=_A(_N(k2),_N(t0)),uw=_A(kB,ua),ux=_A(tN,t9),uy=_A(tt,_N(ub)),uz=_A(tu,_N(t7)),uA=_A(ts,ud),uB=_X(qj,q4),uC=_X(qe,q5),uD=_X(sD,uk),uE=_X(sL,ul),uF=_X(tJ,um),uG=_X(sC,un),uH=_X(ow,pb),uI=_X(og,pc),uJ=_X(qA,rc),uK=_X(qx,re),uL=_X(tB,uo),uM=_X(tx,up),uN=_X(tn,uq),uO=_X(te,ur),uP=_X(oS,pi),uQ=_X(n5,pj),uR=_X(qn,rm),uS=_X(qC,rn),uT=_X(sJ,us),uU=_X(tY,uu),uV=_X(sK,uv),uW=_X(tX,uw),uX=_X(oR,pm),uY=_X(oH,po),uZ=_X(al,pq),u0=_X(qz,rs),u2=_X(qH,ru),u3=_X(tK,ux),u4=_X(tm,uy),u5=_X(tL,uz),u6=_X(tC,uA),u7=_X(ox,pu),u9=_X(oI,pv),_R0C Rby=nz,Rbz=nA,RbA=nB,RbB=nC,RbC=nG,RbD=nH,RbE=_N(ay),RbF=QbF,RbG=QbG,RbH=nl,RbI=np,RbJ=af,RbK=n1,RbL=n3,RbM=n4,RbN=n6,RbO=n7,RbP=oa,RbQ=oc,RbR=of,RbS=oh,RbT=ok,RbU=ol,RbV=_N(bd),RbW=nR,RbX=nT,RbY=nX,RbZ=oF,Rb0=oL,Rb1=oM,Rb2=oQ,Rb3=on,Rb4=ot,Rb5=oz,Rb6=oA,Rb7=oD,Rb8=oE,Rb9=ah,Rca=pw,Rcb=px,Rcc=py,Rcd=pz,Rce=pI,Rcf=pJ,Rcg=o9,Rch=pf,Rci=qa,Rcj=qb,Rck=qc,Rcl=qd,Rcm=qg,Rcn=qi,Rco=ql,Rcp=qs,Rcq=qt,Rcr=pR,Rcs=pX,Rct=pZ,Rcu=p5,Rcv=p8,Rcw=p9,Rcx=q8,Rcy=qB,Rcz=qD,RcA=qE,RcB=qF,RcC=qI,RcD=qJ,RcE=qK,RcF=qN,RcG=qO,RcH=rR,RcI=rS,RcJ=rT,RcK=rU,RcL=rW,RcM=rX,RcN=rh,RcO=sx,RcP=sA,RcQ=sB,RcR=sI,RcS=sM,RcT=sN,RcU=sP,RcV=sR,RcW=sS,RcX=sT,RcY=sU,RcZ=sW,Rc0=r8,Rc1=sb,Rc2=sc,Rc3=sd,Rc4=se,Rc5=sf,Rc6=sg,Rc7=sh,Rc8=si,Rc9=sl,Rda=sp,Rdb=ss,Rdc=su,Rdd=sw,Rde=tq,Rdf=tr,Rdg=tD,Rdh=tE,Rdi=tF,Rdj=tG,Rdk=tH,Rdl=tM,Rdm=sY,Rdn=s9,Rdo=ta,Rdp=tc,Rdq=td,Rdr=tg,Rds=ti,Rdt=tj,Rdu=to,Rdv=uB,Rdw=uC,Rdx=uD,Rdy=uE,Rdz=uF,RdA=uG,RdB=uH,RdC=uI,RdD=uJ,RdE=tS,RdF=tT,RdG=tU,RdH=tV,RdI=tW,RdJ=uK,RdK=uL,RdL=uM,RdM=uN,RdN=uO,RdO=uP,RdP=QdP,RdQ=uQ,RdR=uR,RdS=uS,RdT=uT,RdU=uU,RdV=uV,RdW=uW,RdX=uX,RdY=uY,RdZ=uZ,Rd0=u0,Rd1=u2,Rd2=u3,Rd3=u4,Rd4=u5,Rd5=u6,Rd6=u7,Rd7=u9;
#define _T0P(_P,_O) u1 di=_A(_P##dv,_N(ac)),dj=_A(_N(aa),di),dk=_A(_N(ab),dj),dl=_A(_N(_P##ba),dk),dm=_A(_P##dR,_N(aY)),dn=_A(_N(aW),dm),dp=_A(_N(aX),dn),dq=_A(_N(_P##bp),dp),dr=_A(_N(_P##dD),aA),ds=_A(_N(ay),dr),dt=_A(_N(az),ds),du=_A(_N(_P##bi),dt),dv=_A(_N(_P##d0),bn),dw=_A(_N(bl),dv),dx=_A(_N(bm),dw),dy=_A(_N(_P##R),dx),dz=_A(_P##dz,_N(ao)),dA=_A(am,dz),dB=_A(an,dA),dC=_A(_N(_P##be),dB),dD=_A(_N(_P##dV),_N(bb)),dE=_A(a9,dD),dF=_A(ba,dE),dG=_A(_N(_P##7),dF),dH=_A(_P##dM,_N(aM)),dI=_A(aK,dH),dJ=_A(_N(aL),dI),dK=_A(_N(_P##bm),dJ),dL=_A(_N(_P##d4),_N(bz)),dM=_A(bx,dL),dN=_A(_N(by),dM),dO=_A(_N(_P##V),dN),dP=_A(_P##dx,ai),dQ=_A(_N(ag),dP),dR=_A(ah,dQ),dS=_A(_N(_P##bc),dR),dT=_A(_P##dT,a5),dU=_A(_N(a3),dT),dV=_A(a4,dU),dW=_A(_N(_P##5),dV),dX=_A(_P##dK,aG),dY=_A(_N(aE),dX),dZ=_A(_N(aF),dY),d0=_A(_N(_P##bk),dZ),d1=_A(_P##d2,bt),d2=_A(_N(br),d1),d3=_A(_N(bs),d2),d4=_A(_N(_P##T),d3),d5=_A(_P##dB,_N(au)),d6=_A(as,d5),d7=_A(_N(at),d6),d8=_A(_N(_P##bg),d7),d9=_A(_N(_P##dX),_N(bh)),ea=_A(bf,d9),eb=_A(_N(bg),ea),ec=_A(_N(_P##9),eb),ed=_A(_P##dO,_N(aS)),ee=_A(aQ,ed),ef=_A(aR,ee),eg=_A(_P##dP,ef),eh=_A(_N(_P##d6),_N(bF)),ei=_A(bD,eh),ej=_A(bE,ei),ek=_A(_N(_P##X),ej),el=_A(_P##dw,af),em=_A(ad,el),en=_A(_N(ae),em),eo=_A(_N(_P##bb),en),ep=_A(_N(_P##dS),a2),eq=_A(aZ,ep),er=_A(_N(a0),eq),es=_A(_N(_P##J),er),et=_A(_N(_P##dJ),_N(aD)),eu=_A(aB,et),ev=_A(_N(aC),eu),ew=_A(_N(_P##bj),ev),ex=_A(_P##d1,_N(bq)),ey=_A(bo,ex),ez=_A(_N(bp),ey),eA=_A(_N(_P##S),ez),eB=_A(_N(_P##dA),ar),eC=_A(_N(ap),eB),eD=_A(aq,eC),eE=_A(_N(_P##bf),eD),eF=_A(_N(_P##dW),be),eG=_A(_N(bc),eF),eH=_A(bd,eG),eI=_A(_N(_P##8),eH),eJ=_A(_N(_P##dN),aP),eK=_A(_N(aN),eJ),eL=_A(_N(aO),eK),eM=_A(_N(_P##bn),eL),eN=_A(_N(_P##d5),bC),eO=_A(_N(bA),eN),eP=_A(_N(bB),eO),eQ=_A(_N(_P##W),eP),eR=_A(_P##dy,_N(al)),eS=_A(aj,eR),eT=_A(ak,eS),eU=_A(_N(_P##bd),eT),eV=_A(_N(_P##dU),_N(a8)),eW=_A(a6,eV),eX=_A(a7,eW),eY=_A(_N(_P##6),eX),eZ=_A(_P##dL,_N(aJ)),e0=_A(aH,eZ),e1=_A(_N(aI),e0),e2=_A(_N(_P##bl),e1),e3=_A(_N(_P##d3),_N(bw)),e4=_A(bu,e3),e5=_A(_N(bv),e4),e6=_A(_N(_P##U),e5),e7=_A(_P##dC,ax),e8=_A(_N(av),e7),e9=_A(_N(aw),e8),fa=_A(_N(_P##bh),e9),fb=_A(_P##dY,bk),fc=_A(_N(bi),fb),fd=_A(_N(bj),fc),fe=_A(_P##dZ,fd),ff=_A(_P##dQ,aV),fg=_A(_N(aT),ff),fh=_A(aU,fg),fi=_A(_N(_P##bo),fh),fj=_A(_P##d7,bI),fk=_A(_N(bG),fj),fl=_A(bH,fk),fm=_A(_N(_P##Y),fl);_O=CA(dl,dq,du,dy,dC,dG,dK,dO,dS,dW,d0,d4,d8,ec,eg,ek,eo,es,ew,eA,eE,eI,eM,eQ,eU,eY,e2,e6,fa,fe,fi,fm);
#define _T1P(_P,_O) u1 h9=_A(_N(_P##dv),_N(bL)),ia=_A(_N(bJ),h9),ib=_A(bK,ia),ic=_A(_N(_P##ba),ib),id=_A(_N(_P##dR),_N(cy)),ie=_A(_N(cw),id),ig=_A(cx,ie),ih=_A(_N(_P##bp),ig),ii=_A(_P##dD,ca),ij=_A(_N(b7),ii),ik=_A(b9,ij),il=_A(_N(_P##bi),ik),im=_A(_P##d0,cW),io=_A(_N(cU),im),ip=_A(cV,io),iq=_A(_N(_P##R),ip),ir=_A(_N(_P##dz),_N(bX)),is=_A(bV,ir),it=_A(_N(bW),is),iu=_A(_N(_P##be),it),iv=_A(_P##dV,_N(cK)),iw=_A(cI,iv),ix=_A(_N(cJ),iw),iy=_A(_N(_P##7),ix),iz=_A(_N(_P##dM),_N(cm)),iA=_A(ck,iz),iB=_A(cl,iA),iC=_A(_N(_P##bm),iB),iD=_A(_P##d4,_N(c8)),iE=_A(c6,iD),iF=_A(c7,iE),iG=_A(_N(_P##V),iF),iH=_A(_N(_P##dx),bR),iI=_A(_N(bP),iH),iJ=_A(_N(bQ),iI),iK=_A(_N(_P##bc),iJ),iL=_A(_N(_P##dT),cE),iM=_A(_N(cC),iL),iN=_A(_N(cD),iM),iO=_A(_N(_P##5),iN),iP=_A(_N(_P##dK),cg),iQ=_A(_N(ce),iP),iR=_A(cf,iQ),iS=_A(_N(_P##bk),iR),iT=_A(_N(_P##d2),c2),iU=_A(_N(c0),iT),iV=_A(c1,iU),iW=_A(_N(_P##T),iV),iX=_A(_N(_P##dB),_N(b3)),iY=_A(b1,iX),iZ=_A(b2,iY),i0=_A(_N(_P##bg),iZ),i1=_A(_P##dX,_N(cQ)),i2=_A(cO,i1),i3=_A(cP,i2),i4=_A(_N(_P##9),i3),i5=_A(_N(_P##dO),_N(cs)),i6=_A(cq,i5),i7=_A(_N(cr),i6),i8=_A(_P##dP,i7),i9=_A(_P##d6,_N(de)),ja=_A(dc,i9),jb=_A(_N(dd),ja),jc=_A(_N(_P##X),jb),jd=_A(_N(_P##dw),bO),je=_A(bM,jd),jf=_A(bN,je),jg=_A(_N(_P##bb),jf),jh=_A(_P##dS,cB),ji=_A(cz,jh),jj=_A(cA,ji),jk=_A(_N(_P##J),jj),jl=_A(_P##dJ,_N(cd)),jm=_A(cb,jl),jn=_A(cc,jm),jo=_A(_N(_P##bj),jn),jp=_A(_N(_P##d1),_N(cZ)),jq=_A(cX,jp),jr=_A(cY,jq),js=_A(_N(_P##S),jr),jt=_A(_P##dA,b0),ju=_A(_N(bY),jt),jv=_A(_N(bZ),ju),jw=_A(_N(_P##bf),jv),jx=_A(_P##dW,cN),jy=_A(_N(cL),jx),jz=_A(_N(cM),jy),jA=_A(_N(_P##8),jz),jB=_A(_P##dN,cp),jC=_A(_N(cn),jB),jD=_A(co,jC),jE=_A(_N(_P##bn),jD),jF=_A(_P##d5,db),jG=_A(_N(c9),jF),jH=_A(da,jG),jI=_A(_N(_P##W),jH),jJ=_A(_N(_P##dy),_N(bU)),jK=_A(bS,jJ),jL=_A(_N(bT),jK),jM=_A(_N(_P##bd),jL),jN=_A(_P##dU,_N(cH)),jO=_A(cF,jN),jP=_A(_N(cG),jO),jQ=_A(_N(_P##6),jP),jR=_A(_N(_P##dL),_N(cj)),jS=_A(ch,jR),jT=_A(ci,jS),jU=_A(_N(_P##bl),jT),jV=_A(_P##d3,_N(c5)),jW=_A(c3,jV),jX=_A(c4,jW),jY=_A(_N(_P##U),jX),jZ=_A(_N(_P##dC),b6),j0=_A(_N(b4),jZ),j1=_A(b5,j0),j2=_A(_N(_P##bh),j1),j3=_A(_N(_P##dY),cT),j4=_A(_N(cR),j3),j5=_A(cS,j4),j6=_A(_P##dZ,j5),j7=_A(_N(_P##dQ),cv),j8=_A(_N(ct),j7),j9=_A(_N(cu),j8),ka=_A(_N(_P##bo),j9),kb=_A(_N(_P##d7),dh),kc=_A(_N(df),kb),kd=_A(_N(dg),kc),ke=_A(_N(_P##Y),kd);_O=CA(ic,ih,il,iq,iu,iy,iC,iG,iK,iO,iS,iW,i0,i4,i8,jc,jg,jk,jo,js,jw,jA,jE,jI,jM,jQ,jU,jY,j2,j6,ka,ke);
#define _M0P(_P,_O) {u1 m1=_N(_P##cx),m2=_N(_P##cN),m3=_A(_P##e,_P##b0),m4=_A(_N(_P##bH),_P##bT),m5=_A(_P##br,_N(_P##bL)),m6=_A(_P##m,_N(_P##b3)),m7=_A(_P##bA,_P##b7),m8=_A(_P##I,_P##bR),m9=_A(_P##e,_N(_P##bQ)),na=_A(_N(_P##bI),_P##bY),nb=_A(_N(_P##bG),_P##bX),nc=_A(_P##n,_P##bU),nd=_A(_P##bB,_P##b5),ne=_A(_P##g,_N(_P##bN)),nf=_A(_P##e,_P##bZ),ng=_A(_P##by,_N(_P##b2)),nh=_A(_P##H,_N(_P##bM)),ni=_A(_P##o,_P##b6),nj=_A(_P##bC,_P##b1),nk=_A(_P##q,_N(_P##bK)),nl=_A(_P##e,_N(_P##bS)),nm=_A(_P##bz,_N(_P##bP)),nn=_A(_P##bs,_P##bO),no=_A(_P##p,_N(_P##b8)),np=_A(_P##bD,_P##b4),nq=_A(_N(_P##bF),_P##bW),nr=_A(_P##e,_P##cC),ns=_A(_P##cc,_N(_P##cq)),nt=_A(_P##s,_P##cn),nu=_A(_P##v,_N(_P##cy)),nv=_A(_N(_P##cg),_N(_P##cr)),nw=_A(_P##h,_N(_P##cs)),nx=_A(_P##e,_P##cD),ny=_A(_P##cd,_N(_P##cv)),nz=_A(_P##a,_P##ck),nA=_A(_P##w,_N(_P##cF)),nB=_A(_N(_P##ch),_N(_P##cw)),nC=_A(_P##2,_N(_P##ci)),nD=_A(_P##e,_N(_P##cG)),nE=_A(_P##ce,_N(_P##cA)),nF=_A(_P##f,_N(_P##ct)),nG=_A(_P##x,_N(_P##cz)),nH=_A(_P##ca,_P##cu),nI=_A(_P##3,_N(_P##cm)),nJ=_A(_P##e,_N(_P##cE)),nK=_A(_P##cf,_N(_P##cp)),nL=_A(_P##4,_N(_P##cj)),nM=_A(_P##y,_N(_P##cB)),nN=_A(_P##cb,_P##co),nO=_A(_P##r,_N(_P##cl)),nP=_A(_P##e,_P##de),nQ=_A(_P##cI,_N(_P##cU)),nR=_A(_P##t,_P##c8),nS=_A(_P##z,_N(_P##dc)),nT=_A(m1,_N(_P##db)),nU=_A(_P##l,_N(_P##c4)),nV=_A(_P##e,_N(_P##cY)),nW=_A(_P##cJ,_N(_P##cW)),nX=_A(_P##u,_P##c2),nY=_A(_P##A,_N(_P##dm)),nZ=_A(_P##cM,_P##dh),n0=_A(_P##b9,_P##c5),n1=_A(_P##e,_N(_P##dI)),n2=_A(_P##cH,_N(_P##da)),n3=_A(_P##bJ,_N(_P##dp)),n4=_A(_P##B,_P##dE),n5=_A(m2,_N(_P##cV)),n6=_A(_P##K,_P##dn),n7=_A(_P##e,_P##dH),n8=_A(_P##cK,_N(_P##c0)),n9=_A(_P##c,_N(_P##dd)),oa=_A(_P##C,_P##dk),ob=_A(_P##cL,_P##dl),oc=_A(_P##L,_N(_P##cP)),od=_A(_P##e,_N(_P##ds)),oe=_A(_P##cM,_N(_P##dr)),of=_A(_P##j,_N(_P##c6)),og=_A(_P##D,_N(_P##cZ)),oh=_A(_P##cJ,_P##c9),oi=_A(_P##M,_N(_P##c1)),oj=_A(_P##e,_N(_P##dt)),ok=_A(m1,_P##cX),ol=_A(_P##k,_P##c3),om=_A(_P##E,_P##df),on=_A(_P##cI,_P##du),oo=_A(_P##N,_N(_P##c7)),op=_A(_P##e,_P##dj),oq=_A(_P##cL,_N(_P##cT)),os=_A(_P##O,_P##cQ),ot=_A(_P##F,_P##dG),ou=_A(_P##cK,_P##cR),ov=_A(_P##b,_P##cO),ow=_A(_P##e,_P##dF),ox=_A(m2,_P##cS),oy=_A(_P##P,_N(_P##do)),oz=_A(_P##G,_N(_P##di)),oA=_A(_P##cH,_P##dg),oB=_A(_P##d,_P##dq),aa=_X(_P##i,nr),ab=_X(_P##bv,ns),ac=_X(_P##bx,nt),ad=_X(_P##i,nu),ae=_X(_P##bv,nv),af=_X(_P##bx,nw),ag=_X(_P##i,nP),ah=_X(_P##bE,nQ),ai=_X(_P##Q,nR),aj=_X(_P##i,nS),ak=_X(_P##bE,nT),al=_X(_P##Q,nU),am=_X(_P##i,nV),an=_X(_P##bE,nW),ao=_X(_P##Q,nX),ap=_X(_P##i,nY),aq=_X(_P##bE,nZ),ar=_X(_P##Q,n0),as=_X(_P##i,m3),at=_X(_P##bt,m4),au=_X(_P##1,m5),av=_X(_P##i,m6),aw=_X(_P##bt,m7),ax=_X(_P##1,m8),ay=_X(_P##i,nx),az=_X(_P##bw,ny),aA=_X(_P##bq,nz),aB=_X(_P##i,nA),aC=_X(_P##bw,nB),aD=_X(_P##bq,nC),aE=_X(_P##i,n1),aF=_X(_P##bV,n2),aG=_X(_P##Z,n3),aH=_X(_P##i,n4),aI=_X(_P##bV,n5),aJ=_X(_P##Z,n6),aK=_X(_P##i,n7),aL=_X(_P##bV,n8),aM=_X(_P##Z,n9),aN=_X(_P##i,oa),aO=_X(_P##bV,ob),aP=_X(_P##Z,oc),aQ=_X(_P##i,m9),aR=_X(_P##bu,na),aS=_X(_P##0,nb),aT=_X(_P##i,nc),aU=_X(_P##bu,nd),aV=_X(_P##0,ne),aW=_X(_P##i,nD),aX=_X(_P##bv,nE),aY=_X(_P##bx,nF),aZ=_X(_P##i,nG),a0=_X(_P##bv,nH),a2=_X(_P##bx,nI),a3=_X(_P##i,od),a4=_X(_P##bE,oe),a5=_X(_P##Q,of),a6=_X(_P##i,og),a7=_X(_P##bE,oh),a8=_X(_P##Q,oi),a9=_X(_P##i,oj),ba=_X(_P##bE,ok),bb=_X(_P##Q,ol),bc=_X(_P##i,om),bd=_X(_P##bE,on),be=_X(_P##Q,oo),bf=_X(_P##i,nf),bg=_X(_P##bt,ng),bh=_X(_P##1,nh),bi=_X(_P##i,ni),bj=_X(_P##bt,nj),bk=_X(_P##1,nk),bl=_X(_P##i,nJ),bm=_X(_P##bw,nK),bn=_X(_P##bq,nL),bo=_X(_P##i,nM),bp=_X(_P##bw,nN),bq=_X(_P##bq,nO),br=_X(_P##i,op),bs=_X(_P##bV,oq),bt=_X(_P##Z,os),bu=_X(_P##i,ot),bv=_X(_P##bV,ou),bw=_X(_P##Z,ov),bx=_X(_P##i,ow),by=_X(_P##bV,ox),bz=_X(_P##Z,oy),bA=_X(_P##i,oz),bB=_X(_P##bV,oA),bC=_X(_P##Z,oB),bD=_X(_P##i,nl),bE=_X(_P##bu,nm),bF=_X(_P##0,nn),bG=_X(_P##i,no),bH=_X(_P##bu,np),bI=_X(_P##0,nq);_T0P(_P,_O)}
#define _M1P(_P,_O) {u1 m1=_N(_P##cH),m2=_N(_P##cI),m3=_N(_P##cJ),m4=_N(_P##cK),m5=_N(_P##cL),m6=_N(_P##cM),m7=_A(_P##e,_N(_P##b0)),m8=_A(_P##bH,_N(_P##bT)),m9=_A(_P##br,_P##bL),na=_A(_P##m,_P##b3),nb=_A(_N(_P##bA),_P##b7),nc=_A(_P##I,_N(_P##bR)),nd=_A(_P##e,_P##bQ),ne=_A(_P##bI,_N(_P##bY)),nf=_A(_N(_P##bG),_N(_P##bX)),ng=_A(_P##n,_N(_P##bU)),nh=_A(_N(_P##bB),_P##b5),ni=_A(_P##g,_P##bN),nj=_A(_P##e,_N(_P##bZ)),nk=_A(_N(_P##by),_N(_P##b2)),nl=_A(_P##H,_P##bM),nm=_A(_P##o,_N(_P##b6)),nn=_A(_N(_P##bC),_P##b1),no=_A(_P##q,_P##bK),np=_A(_P##e,_P##bS),nq=_A(_N(_P##bz),_N(_P##bP)),nr=_A(_P##bs,_N(_P##bO)),ns=_A(_P##p,_P##b8),nt=_A(_N(_P##bD),_P##b4),nu=_A(_N(_P##bF),_N(_P##bW)),nv=_A(_P##e,_N(_P##cC)),nw=_A(_N(_P##cc),_N(_P##cq)),nx=_A(_P##s,_N(_P##cn)),ny=_A(_P##v,_P##cy),nz=_A(_P##cg,_P##cr),nA=_A(_P##h,_P##cs),nB=_A(_P##e,_N(_P##cD)),nC=_A(_N(_P##cd),_N(_P##cv)),nD=_A(_P##a,_N(_P##ck)),nE=_A(_P##w,_P##cF),nF=_A(_P##ch,_P##cw),nG=_A(_P##2,_P##ci),nH=_A(_P##e,_P##cG),nI=_A(_N(_P##ce),_N(_P##cA)),nJ=_A(_P##f,_P##ct),nK=_A(_P##x,_P##cz),nL=_A(_N(_P##ca),_P##cu),nM=_A(_P##3,_P##cm),nN=_A(_P##e,_P##cE),nO=_A(_N(_P##cf),_N(_P##cp)),nP=_A(_P##4,_P##cj),nQ=_A(_P##y,_P##cB),nR=_A(_N(_P##cb),_P##co),nS=_A(_P##r,_P##cl),nT=_A(_P##e,_N(_P##de)),nU=_A(m2,_N(_P##cU)),nV=_A(_P##t,_N(_P##c8)),nW=_A(_P##z,_P##dc),nX=_A(_P##cx,_P##db),nY=_A(_P##l,_P##c4),nZ=_A(_P##e,_P##cY),n0=_A(m3,_N(_P##cW)),n1=_A(_P##u,_N(_P##c2)),n2=_A(_P##A,_P##dm),n3=_A(m6,_P##dh),n4=_A(_P##b9,_N(_P##c5)),n5=_A(_P##e,_P##dI),n6=_A(m1,_N(_P##da)),n7=_A(_P##bJ,_P##dp),n8=_A(_P##B,_N(_P##dE)),n9=_A(_P##cN,_P##cV),oa=_A(_P##K,_N(_P##dn)),ob=_A(_P##e,_N(_P##dH)),oc=_A(m4,_N(_P##c0)),od=_A(_P##c,_P##dd),oe=_A(_P##C,_N(_P##dk)),of=_A(m5,_P##dl),og=_A(_P##L,_P##cP),oh=_A(_P##e,_P##ds),oi=_A(m6,_N(_P##dr)),oj=_A(_P##j,_P##c6),ok=_A(_P##D,_P##cZ),ol=_A(m3,_P##c9),om=_A(_P##M,_P##c1),on=_A(_P##e,_P##dt),oo=_A(_P##cx,_N(_P##cX)),op=_A(_P##k,_N(_P##c3)),oq=_A(_P##E,_N(_P##df)),os=_A(m2,_P##du),ot=_A(_P##N,_P##c7),ou=_A(_P##e,_N(_P##dj)),ov=_A(m5,_N(_P##cT)),ow=_A(_P##O,_N(_P##cQ)),ox=_A(_P##F,_N(_P##dG)),oy=_A(m4,_P##cR),oz=_A(_P##b,_N(_P##cO)),oA=_A(_P##e,_N(_P##dF)),oB=_A(_P##cN,_N(_P##cS)),oC=_A(_P##P,_P##do),oD=_A(_P##G,_P##di),oE=_A(m1,_P##dg),oF=_A(_P##d,_N(_P##dq)),bJ=_X(_P##i,nv),bK=_X(_P##bv,nw),bL=_X(_P##bx,nx),bM=_X(_P##i,ny),bN=_X(_P##bv,nz),bO=_X(_P##bx,nA),bP=_X(_P##i,nT),bQ=_X(_P##bE,nU),bR=_X(_P##Q,nV),bS=_X(_P##i,nW),bT=_X(_P##bE,nX),bU=_X(_P##Q,nY),bV=_X(_P##i,nZ),bW=_X(_P##bE,n0),bX=_X(_P##Q,n1),bY=_X(_P##i,n2),bZ=_X(_P##bE,n3),b0=_X(_P##Q,n4),b1=_X(_P##i,m7),b2=_X(_P##bt,m8),b3=_X(_P##1,m9),b4=_X(_P##i,na),b5=_X(_P##bt,nb),b6=_X(_P##1,nc),b7=_X(_P##i,nB),b9=_X(_P##bw,nC),ca=_X(_P##bq,nD),cb=_X(_P##i,nE),cc=_X(_P##bw,nF),cd=_X(_P##bq,nG),ce=_X(_P##i,n5),cf=_X(_P##bV,n6),cg=_X(_P##Z,n7),ch=_X(_P##i,n8),ci=_X(_P##bV,n9),cj=_X(_P##Z,oa),ck=_X(_P##i,ob),cl=_X(_P##bV,oc),cm=_X(_P##Z,od),cn=_X(_P##i,oe),co=_X(_P##bV,of),cp=_X(_P##Z,og),cq=_X(_P##i,nd),cr=_X(_P##bu,ne),cs=_X(_P##0,nf),ct=_X(_P##i,ng),cu=_X(_P##bu,nh),cv=_X(_P##0,ni),cw=_X(_P##i,nH),cx=_X(_P##bv,nI),cy=_X(_P##bx,nJ),cz=_X(_P##i,nK),cA=_X(_P##bv,nL),cB=_X(_P##bx,nM),cC=_X(_P##i,oh),cD=_X(_P##bE,oi),cE=_X(_P##Q,oj),cF=_X(_P##i,ok),cG=_X(_P##bE,ol),cH=_X(_P##Q,om),cI=_X(_P##i,on),cJ=_X(_P##bE,oo),cK=_X(_P##Q,op),cL=_X(_P##i,oq),cM=_X(_P##bE,os),cN=_X(_P##Q,ot),cO=_X(_P##i,nj),cP=_X(_P##bt,nk),cQ=_X(_P##1,nl),cR=_X(_P##i,nm),cS=_X(_P##bt,nn),cT=_X(_P##1,no),cU=_X(_P##i,nN),cV=_X(_P##bw,nO),cW=_X(_P##bq,nP),cX=_X(_P##i,nQ),cY=_X(_P##bw,nR),cZ=_X(_P##bq,nS),c0=_X(_P##i,ou),c1=_X(_P##bV,ov),c2=_X(_P##Z,ow),c3=_X(_P##i,ox),c4=_X(_P##bV,oy),c5=_X(_P##Z,oz),c6=_X(_P##i,oA),c7=_X(_P##bV,oB),c8=_X(_P##Z,oC),c9=_X(_P##i,oD),da=_X(_P##bV,oE),db=_X(_P##Z,oF),dc=_X(_P##i,np),dd=_X(_P##bu,nq),de=_X(_P##0,nr),df=_X(_P##i,ns),dg=_X(_P##bu,nt),dh=_X(_P##0,nu);_T1P(_P,_O)}
#define _M2P(_P,_OA,_OB) {u1 m1=_N(_P##bF),m2=_N(_P##bG),m3=_N(_P##bP),m4=_N(_P##b2),m5=_N(_P##cp),m6=_N(_P##cq),m7=_N(_P##cv),m8=_N(_P##cA),m9=_N(_P##cT),na=_N(_P##cU),nb=_N(_P##cW),nc=_N(_P##c0),nd=_N(_P##da),ne=_N(_P##dr),nf=_A(_P##e,_P##b0),as=_X(_P##i,nf),b1=_X(as,_P##e),ng=_X(_P##bH,_P##bT),nh=_A(_N(_P##bH),_P##bT),at=_X(_P##bt,nh),b2=_X(at,ng),ni=_A(_P##br,_P##bL),b3=_X(_P##1,ni),au=_X(b3,_P##br),nj=_A(_P##m,_P##b3),b4=_X(_P##i,nj),av=_X(b4,_P##m),nk=_A(_P##bA,_P##b7),aw=_X(_P##bt,nk),b5=_X(aw,_P##b7),nl=_A(_P##I,_P##bR),ax=_X(_P##1,nl),b6=_X(ax,_P##I),nm=_A(_P##e,_P##bQ),cq=_X(_P##i,nm),aQ=_X(cq,_P##e),nn=_X(_P##bI,_P##bY),no=_A(_N(_P##bI),_P##bY),aR=_X(_P##bu,no),cr=_X(aR,nn),np=_A(m2,_P##bX),aS=_X(_P##0,np),cs=_X(aS,m2),nq=_A(_P##n,_P##bU),aT=_X(_P##i,nq),ct=_X(aT,_P##n),nr=_A(_P##bB,_P##b5),aU=_X(_P##bu,nr),cu=_X(aU,_P##b5),ns=_A(_P##g,_P##bN),cv=_X(_P##0,ns),aV=_X(cv,_P##g),nt=_A(_P##e,_P##bZ),bf=_X(_P##i,nt),cO=_X(bf,_P##e),nu=_A(_P##by,m4),bg=_X(_P##bt,nu),cP=_X(bg,m4),nv=_A(_P##H,_P##bM),cQ=_X(_P##1,nv),bh=_X(cQ,_P##H),nw=_A(_P##o,_P##b6),bi=_X(_P##i,nw),cR=_X(bi,_P##o),nx=_A(_P##bC,_P##b1),bj=_X(_P##bt,nx),cS=_X(bj,_P##b1),ny=_A(_P##q,_P##bK),cT=_X(_P##1,ny),bk=_X(cT,_P##q),nz=_A(_P##e,_P##bS),dc=_X(_P##i,nz),bD=_X(dc,_P##e),nA=_A(_P##bz,m3),bE=_X(_P##bu,nA),dd=_X(bE,m3),nB=_A(_P##bs,_P##bO),bF=_X(_P##0,nB),de=_X(bF,_P##bs),nC=_A(_P##p,_P##b8),df=_X(_P##i,nC),bG=_X(df,_P##p),nD=_A(_P##bD,_P##b4),bH=_X(_P##bu,nD),dg=_X(bH,_P##b4),nE=_A(m1,_P##bW),bI=_X(_P##0,nE),dh=_X(bI,m1),nF=_A(_P##e,_P##cC),aa=_X(_P##i,nF),bJ=_X(aa,_P##e),nG=_A(_P##cc,m6),ab=_X(_P##bv,nG),bK=_X(ab,m6),nH=_A(_P##s,_P##cn),ac=_X(_P##bx,nH),bL=_X(ac,_P##s),nI=_A(_P##v,_P##cy),bM=_X(_P##i,nI),ad=_X(bM,_P##v),nJ=_X(_P##cg,_P##cr),nK=_A(_P##cg,_P##cr),bN=_X(_P##bv,nK),ae=_N(_X(bN,nJ)),nL=_A(_P##h,_P##cs),bO=_X(_P##bx,nL),af=_X(bO,_P##h),nM=_A(_P##e,_P##cD),ay=_X(_P##i,nM),b7=_X(ay,_P##e),nN=_A(_P##cd,m7),az=_X(_P##bw,nN),b9=_X(az,m7),nO=_A(_P##a,_P##ck),aA=_X(_P##bq,nO),ca=_X(aA,_P##a),nP=_A(_P##w,_P##cF),cb=_X(_P##i,nP),aB=_X(cb,_P##w),nQ=_X(_P##ch,_P##cw),nR=_A(_P##ch,_P##cw),cc=_X(_P##bw,nR),aC=_N(_X(cc,nQ)),nS=_A(_P##2,_P##ci),cd=_X(_P##bq,nS),aD=_X(cd,_P##2),nT=_A(_P##e,_P##cG),cw=_X(_P##i,nT),aW=_X(cw,_P##e),nU=_A(_P##ce,m8),aX=_X(_P##bv,nU),cx=_X(aX,m8),nV=_A(_P##f,_P##ct),cy=_X(_P##bx,nV),aY=_X(cy,_P##f),nW=_A(_P##x,_P##cz),cz=_X(_P##i,nW),aZ=_X(cz,_P##x),nX=_A(_P##ca,_P##cu),a0=_X(_P##bv,nX),cA=_X(a0,_P##cu),nY=_A(_P##3,_P##cm),cB=_X(_P##bx,nY),a2=_X(cB,_P##3),nZ=_A(_P##e,_P##cE),cU=_X(_P##i,nZ),bl=_X(cU,_P##e),n0=_A(_P##cf,m5),bm=_X(_P##bw,n0),cV=_X(bm,m5),n1=_A(_P##4,_P##cj),cW=_X(_P##bq,n1),bn=_X(cW,_P##4),n2=_A(_P##y,_P##cB),cX=_X(_P##i,n2),bo=_X(cX,_P##y),n3=_A(_P##cb,_P##co),bp=_X(_P##bw,n3),cY=_X(bp,_P##co),n4=_A(_P##r,_P##cl),cZ=_X(_P##bq,n4),bq=_X(cZ,_P##r),n5=_A(_P##e,_P##de),ag=_X(_P##i,n5),bP=_X(ag,_P##e),n6=_A(_P##cI,na),ah=_X(_P##bE,n6),bQ=_X(ah,na),n7=_A(_P##t,_P##c8),ai=_X(_P##Q,n7),bR=_X(ai,_P##t),n8=_A(_P##z,_P##dc),bS=_X(_P##i,n8),aj=_X(bS,_P##z),n9=_X(_P##cx,_P##db),oa=_A(_P##cx,_P##db),bT=_X(_P##bE,oa),ak=_N(_X(bT,n9)),ob=_A(_P##l,_P##c4),bU=_X(_P##Q,ob),al=_X(bU,_P##l),oc=_A(_P##e,_P##cY),bV=_X(_P##i,oc),am=_X(bV,_P##e),od=_A(_P##cJ,nb),an=_X(_P##bE,od),bW=_X(an,nb),oe=_A(_P##u,_P##c2),ao=_X(_P##Q,oe),bX=_X(ao,_P##u),of=_A(_P##A,_P##dm),bY=_X(_P##i,of),ap=_X(bY,_P##A),og=_A(_P##cM,_P##dh),aq=_X(_P##bE,og),bZ=_X(aq,_P##dh),oh=_A(_P##b9,_P##c5),ar=_X(_P##Q,oh),b0=_X(ar,_P##b9),oi=_A(_P##e,_P##dI),ce=_X(_P##i,oi),aE=_X(ce,_P##e),oj=_A(_P##cH,nd),aF=_X(_P##bV,oj),cf=_X(aF,nd),ok=_A(_P##bJ,_P##dp),cg=_X(_P##Z,ok),aG=_X(cg,_P##bJ),ol=_A(_P##B,_P##dE),aH=_X(_P##i,ol),ch=_X(aH,_P##B),om=_X(_P##cN,_P##cV),on=_A(_P##cN,_P##cV),ci=_X(_P##bV,on),aI=_N(_X(ci,om)),oo=_A(_P##K,_P##dn),aJ=_X(_P##Z,oo),cj=_X(aJ,_P##K),op=_A(_P##e,_P##dH),aK=_X(_P##i,op),ck=_X(aK,_P##e),oq=_A(_P##cK,nc),aL=_X(_P##bV,oq),cl=_X(aL,nc),os=_A(_P##c,_P##dd),cm=_X(_P##Z,os),aM=_X(cm,_P##c),ot=_A(_P##C,_P##dk),aN=_X(_P##i,ot),cn=_X(aN,_P##C),ou=_A(_P##cL,_P##dl),aO=_X(_P##bV,ou),co=_X(aO,_P##dl),ov=_A(_P##L,_P##cP),cp=_X(_P##Z,ov),aP=_X(cp,_P##L),ow=_A(_P##e,_P##ds),cC=_X(_P##i,ow),a3=_X(cC,_P##e),ox=_A(_P##cM,ne),a4=_X(_P##bE,ox),cD=_X(a4,ne),oy=_A(_P##j,_P##c6),cE=_X(_P##Q,oy),a5=_X(cE,_P##j),oz=_A(_P##D,_P##cZ),cF=_X(_P##i,oz),a6=_X(cF,_P##D),oA=_A(_P##cJ,_P##c9),a7=_X(_P##bE,oA),cG=_X(a7,_P##c9),oB=_A(_P##M,_P##c1),cH=_X(_P##Q,oB),a8=_X(cH,_P##M),oC=_A(_P##e,_P##dt),cI=_X(_P##i,oC),a9=_X(cI,_P##e),oD=_X(_P##cx,_P##cX),oE=_A(_N(_P##cx),_P##cX),ba=_X(_P##bE,oE),cJ=_X(ba,oD),oF=_A(_P##k,_P##c3),bb=_X(_P##Q,oF),cK=_X(bb,_P##k),oG=_A(_P##E,_P##df),bc=_X(_P##i,oG),cL=_X(bc,_P##E),oH=_A(_P##cI,_P##du),bd=_X(_P##bE,oH),cM=_X(bd,_P##du),oI=_A(_P##N,_P##c7),cN=_X(_P##Q,oI),be=_X(cN,_P##N),oJ=_A(_P##e,_P##dj),br=_X(_P##i,oJ),c0=_X(br,_P##e),oK=_A(_P##cL,m9),bs=_X(_P##bV,oK),c1=_X(bs,m9),oL=_A(_P##O,_P##cQ),bt=_X(_P##Z,oL),c2=_X(bt,_P##O),oM=_A(_P##F,_P##dG),bu=_X(_P##i,oM),c3=_X(bu,_P##F),oN=_A(_P##cK,_P##cR),bv=_X(_P##bV,oN),c4=_X(bv,_P##cR),oO=_A(_P##b,_P##cO),bw=_X(_P##Z,oO),c5=_X(bw,_P##b),oP=_A(_P##e,_P##dF),bx=_X(_P##i,oP),c6=_X(bx,_P##e),oQ=_X(_P##cN,_P##cS),oR=_A(_N(_P##cN),_P##cS),by=_X(_P##bV,oR),c7=_X(by,oQ),oS=_A(_P##P,_P##do),c8=_X(_P##Z,oS),bz=_X(c8,_P##P),oT=_A(_P##G,_P##di),c9=_X(_P##i,oT),bA=_X(c9,_P##G),oU=_A(_P##cH,_P##dg),bB=_X(_P##bV,oU),da=_X(bB,_P##dg),oV=_A(_P##d,_P##dq),bC=_X(_P##Z,oV),db=_X(bC,_P##d);_T0P(_P,_OA)_T1P(_P,_OB)}
_Y1 void m3_t11(void){_MS0 _MS1A _M2P(R,H1M_O1,H1M_O0)_M1P(Q,H1M_O2)}_Y1 void m3_t01(void){_MS0 _MS1A _M0P(R,H1M_O0)_M2P(Q,H1M_O2,H1M_O1)}_Y1 void m3_t10(void){_MS0 _MS1B _M2P(Q,H1M_O1,H1M_O0)_M1P(R,H1M_O2)}_Y1 void m3_t00(void){_MS0 _MS1B _M0P(Q,H1M_O0)_M2P(R,H1M_O2,H1M_O1)}
#undef _ML
#undef _MS0
#undef _MS1S
#undef _MS1A
#undef _MS1B
#undef _T0P
#undef _T1P
#undef _M0P
#undef _M1P
#undef _M2P
#undef _X
#undef _A
#undef _N
static u1 GU,GT,GS;static u1 GW,GV;_Y1 void h930_drain_mask_u1(void){u32 s_mask=GR,y25c=Hq|((u32)Ib<<6)|((u32)Ia<<7)|((u32)H1M_c8<<8)|((u32)H1M_c9<<9)|((u32)GU<<10)|((u32)GT<<11)|((u32)GS<<12);u8 m3=(u8)((u8)GW|((u8)GV<<1)),J5=LD,dtp=Ig;u1 d23i=IR,par=JX,OO=JY;u16 J9=LE;u1 d25=0u;
#define _DM_B(BM_E,QI0,QI1) do{u8 _bm=(BM_E);if(nz8_u1(_bm)){u1 b0=(u1)(_bm&1),b1=_BB(_bm,1),b2=_BB(_bm,2),b3=_BB(_bm,3),b4=_BB(_bm,4),b5=_BB(_bm,5),b6=_BB(_bm,6),b7=_BB(_bm,7);do{u1 El=b0,FY=o1(El,b1),GM=o1(FY,b2),HL=o1(GM,b3),IH=o1(HL,b4),Ka=o1(IH,b5),PV=o1(Ka,b6);u1 _m2=Z0(HL);u1 Js=o1(a1(Z0(FY),HL),Z0(Ka));u1 PW=o1(o1(a1(Z0(El),b1),a1(Z0(GM),b3)),o1(a1(Z0(IH),b5),Z0(PV)));b0=0u;b1=a1(b1,El);b2=a1(b2,FY);b3=a1(b3,GM);b4=a1(b4,HL);b5=a1(b5,IH);b6=a1(b6,Ka);b7=a1(b7,PV);u8 Kp=(u8)((u8)PW|((u8)Js<<1)|((u8)_m2<<2)|((u8)(QI0)<<3)|((u8)(QI1)<<4));{_ERC_BM(CD=1u;return);u1 _b11=_BB(y25c,11),_b12=_BB(y25c,12);u1 has17=o1(_b11,_b12);u1 Ox=0u,Ow=0u,Nd=0u,Nb=0u;Dr(y25c,Kp,par,OO,has17,Ec(RU4S2,CD=1u;return);,Ox,Ow,Nd,Nb);if(Ox){CC(D19,CD=1u;return);Gr=y25c;Gv=Kp;Gs=par;Hs=J9;Hr=J5;Gt=(u8)((u8)dtp|((u8)d25<<1)|((u8)d23i<<2)|((u8)m3<<4));if(d19_recon_and_claw()){CD=1u;return;}if(FX){CD=0u;return;}}if(Ow){CC(D19,CD=1u;return);Gr=x32(y25c,1u<<17);Gv=Kp;Gs=par;Hs=J9;Hr=J5;Gt=(u8)((u8)dtp|((u8)d25<<1)|(1u<<2)|((u8)m3<<4));if(d19_recon_and_claw()){CD=1u;return;}if(FX){CD=0u;return;}}if(o1(Nd,Nb)){u32 Kv=(y25c&0xffffe7ffu)|((u32)Z0(_b11)<<11)|((u32)x1(_b12,Z0(_b11))<<12);if(Nd){CC(D19,CD=1u;return);Gr=Kv;Gv=Kp;Gs=par;Hs=J9;Hr=J5;Gt=(u8)((u8)dtp|((u8)d25<<1)|((u8)d23i<<2)|(1u<<3)|((u8)m3<<4));if(d19_recon_and_claw()){CD=1u;return;}if(FX){CD=0u;return;}}if(Nb){CC(D19,CD=1u;return);Gr=x32(Kv,1u<<17);Gv=Kp;Gs=par;Hs=J9;Hr=J5;Gt=(u8)((u8)dtp|((u8)d25<<1)|(1u<<2)|(1u<<3)|((u8)m3<<4));if(d19_recon_and_claw()){CD=1u;return;}if(FX){CD=0u;return;}}}}}while(o1(o1(o1(b1,b2),o1(b3,b4)),o1(o1(b5,b6),b7)));}}while(0)
{_DM_B((u8)(s_mask&0xffu),0u,0u);_DM_B((u8)((s_mask>>8u)&0xffu),1u,0u);_DM_B((u8)((s_mask>>16u)&0xffu),0u,1u);_DM_B((u8)((s_mask>>24u)&0xffu),1u,1u);}
#undef _DM_B
CD=0u;}typedef struct{u1 C,D,M,P,a,aJ,aK,aL,ad,ae,af,ag,b,bv,c,d,dq,dr,ds,dt,du,e,f,g,h,h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,hS,hU,hV,hW,hX,hY,hZ,i,ia,ib,ic,id,ie,ig,ih,ii,ij,ik,il,im,io,ip,j,k,m,q,r;u1 m3_ok1,m3_ok2,LY6,LY7,LY8,LY9,LY10,LY11,LY12,m1_6,m1_7,m1_8,m1_9,m1_10,m1_11,m1_12,m2_7,m2_8,m2_9,m2_10,m2_11,m2_12;}h930_d_t;static h930_d_t GX;
#define _hds(X) GX.X=X;
#define _hdg(X) u1 X=GX.X;
_Y1 void h930_dtp_u1(void){u1 y22c=If,y23c=Ie,y24c=Id;_hdg(C)_hdg(D)_hdg(M)_hdg(P)_hdg(a)_hdg(aJ)_hdg(aK)_hdg(aL)_hdg(ad)_hdg(ae)_hdg(af)_hdg(ag)_hdg(b)_hdg(bv)_hdg(c)_hdg(d)_hdg(dq)_hdg(dr)_hdg(ds)_hdg(dt)_hdg(du)_hdg(e)_hdg(f)_hdg(g)_hdg(h)_hdg(h0)_hdg(h1)_hdg(h2)_hdg(h3)_hdg(h4)_hdg(h5)_hdg(h6)_hdg(h7)_hdg(h8)_hdg(h9)_hdg(hS)_hdg(hU)_hdg(hV)_hdg(hW)_hdg(hX)_hdg(hY)_hdg(hZ)_hdg(i)_hdg(ia)_hdg(ib)_hdg(ic)_hdg(id)_hdg(ie)_hdg(ig)_hdg(ih)_hdg(ii)_hdg(ij)_hdg(ik)_hdg(il)_hdg(im)_hdg(io)_hdg(ip)_hdg(j)_hdg(k)_hdg(m)_hdg(q)_hdg(r)u1 m3_ok1=GX.m3_ok1,m3_ok2=GX.m3_ok2,LY6=GX.LY6,LY7=GX.LY7,LY8=GX.LY8,LY9=GX.LY9,LY10=GX.LY10,LY11=GX.LY11,LY12=GX.LY12,m1_6=GX.m1_6,m1_7=GX.m1_7,m1_8=GX.m1_8,m1_9=GX.m1_9,m1_10=GX.m1_10,m1_11=GX.m1_11,m1_12=GX.m1_12,m2_7=GX.m2_7,m2_8=GX.m2_8,m2_9=GX.m2_9,m2_10=GX.m2_10,m2_11=GX.m2_11,m2_12=GX.m2_12;u1 p=y22c;u1 dv=x1(q,p);u1 bw=y24c;u1 dw=x1(C,bw);u1 bx=x1(bv,p);u1 dx=x1(D,p);u1 dy=x1(C,p);u1 aM=x1(ds,dv);u1 ah=x1(dq,dw);u1 aN=x1(f,dw);u1 dz=x1(C,bx);u1 E=x1(m,dx);u1 v=x1(j,dx);u1 ai=x1(dv,hS);u1 w=y23c;u1 iq=x1(w,dt);u1 dA=x1(dr,aM);u1 aj=x1(w,ah);u1 aO=x1(w,aN);u1 ak=x1(C,v);u1 by=x1(C,ai);u1 bz=x1(j,iq);u1 x=x1(bx,aO);u1 aP=x1(h,ak);u1 aQ=x1(bw,hU);u1 ir=x1(q,bz);u1 it=x1(p,bz);u1 s=x1(w,x);u1 dB=x1(q,aQ);u1 bA=x1(w,aQ);u1 aR=x1(h,it);u1 iu=x1(k,s);u1 iv=x1(C,aR);u1 S=a1(p,w);u1 iw=Z0(p);u1 bB=a1(hV,iw);u1 ix=Z0(aj);u1 iy=Z0(aO);u1 bC=a1(iy,hW);u1 bD=a1(aN,hX);u1 bE=x1(D,bC);u1 aS=x1(D,bD);u1 al=x1(p,S);u1 aT=x1(b,bE);u1 aU=x1(b,aS);u1 iz=x1(aT,aM);u1 iA=x1(aU,aM);u1 bF=x1(S,ah);u1 iB=x1(S,aN);u1 aV=x1(aT,ai);u1 bG=x1(aU,ai);u1 dC=x1(al,aj);u1 dD=x1(al,aO);u1 dE=x1(r,aV);u1 aW=x1(k,aV);u1 dF=x1(r,bG);u1 F=x1(bx,dD);u1 iC=x1(e,dE);u1 dG=x1(r,aW);u1 iD=x1(e,aW);u1 G=x1(S,s);u1 iE=x1(e,dG);u1 iF=x1(S,dB);u1 dH=x1(al,bA);u1 iG=x1(M,bA);u1 bH=x1(bC,aR);u1 dI=x1(bD,aR);u1 dJ=x1(dF,iu);u1 iH=x1(M,dH);u1 dK=x1(bB,iv);u1 iI=x1(af,bH);u1 dL=x1(e,dI);u1 dM=x1(aK,dI);u1 iJ=x1(e,dJ);u1 iK=x1(P,dL);u1 iL=x1(ag,dM);u1 iM=Z0(bF);u1 iN=Z0(iB);u1 bI=a1(iN,hY);u1 iO=Z0(bB);u1 U=a1(w,iO);u1 iP=Z0(E);u1 iQ=Z0(bE);u1 aX=a1(iP,iQ);u1 iR=Z0(iC);u1 dN=a1(x,iR);u1 bJ=a1(v,aT);u1 iS=Z0(dE);u1 dO=a1(x,iS);u1 iT=Z0(dC);u1 iU=Z0(dD);u1 bK=a1(iU,h0);u1 iV=iP;u1 iW=Z0(aS);u1 bL=a1(iV,iW);u1 bM=a1(v,aU);u1 dP=a1(s,dF);u1 iX=iP;u1 bN=a1(iX,aT);u1 iY=Z0(dG);u1 iZ=Z0(x);u1 dQ=a1(iY,iZ);u1 i0=iQ;u1 bO=a1(v,i0);u1 i1=Z0(iE);u1 i2=iZ;u1 dR=a1(i1,i2);u1 i3=iP;u1 bP=a1(i3,aU);u1 i4=Z0(s);u1 i5=a1(i4,dJ);u1 i6=iW;u1 bQ=a1(v,i6);u1 i7=i4;u1 i8=a1(i7,iJ);u1 am=x1(D,bI);u1 an=x1(D,bK);u1 bR=x1(bB,U);u1 i9=x1(aX,dN);u1 dS=x1(bP,i5);u1 bS=x1(bQ,i8);u1 ja=x1(bO,dR);u1 dT=x1(bN,dQ);u1 dU=x1(bM,dP);u1 dV=x1(bJ,dO);u1 bT=x1(b,am);u1 dW=x1(b,an);u1 jb=x1(aX,g);u1 jc=x1(bJ,g);u1 jd=x1(bL,g);u1 je=x1(bM,g);u1 jf=x1(bN,g);u1 jg=x1(bO,g);u1 jh=x1(bP,g);u1 ji=x1(bQ,g);u1 jj=x1(am,aM);u1 aY=x1(U,ah);u1 dX=x1(U,aN);u1 ao=x1(am,ai);u1 aZ=x1(an,ai);u1 bU=x1(bR,aj);u1 jk=x1(dA,aY);u1 dY=x1(bR,aO);u1 n=x1(dz,dX);u1 jl=x1(r,ao);u1 a0=x1(k,ao);u1 bV=x1(e,ao);u1 dZ=x1(r,aZ);u1 d0=x1(e,aZ);u1 bW=x1(bI,bz);u1 o=x1(dz,dY);u1 jm=x1(f,n);u1 d1=x1(r,a0);u1 d2=x1(e,a0);u1 jn=x1(i,a0);u1 jo=x1(r,bV);u1 d3=x1(i,bV);u1 d4=x1(k,dZ);u1 bX=x1(i,d0);u1 a2=x1(U,aQ);u1 jp=x1(P,bW);u1 d5=x1(af,bW);u1 bY=x1(bK,ir);u1 jq=x1(e,d1);u1 jr=x1(k,d3);u1 d6=x1(e,d4);u1 d7=x1(e,bX);u1 js=x1(k,bX);u1 d8=x1(q,a2);u1 d9=x1(M,a2);u1 ea=x1(dU,dB);u1 eb=x1(dV,bA);u1 jt=x1(ag,d5);u1 ec=x1(af,bY);u1 ed=x1(ag,bY);u1 ju=x1(k,d6);u1 ee=x1(k,d7);u1 ef=x1(ja,iG);u1 jv=x1(P,ec);u1 jw=x1(i9,bH);u1 jx=x1(dT,bH);u1 eg=x1(i,ee);u1 jy=x1(dV,iI);u1 jz=x1(P,jx);u1 jA=x1(dU,dL);u1 jB=x1(dS,dM);u1 jC=x1(e,eg);u1 jD=x1(bS,iK);u1 jE=Z0(v);u1 jF=Z0(am);u1 bZ=a1(jE,jF);u1 jG=Z0(G);u1 jH=Z0(jl);u1 jI=a1(jG,jH);u1 b0=a1(E,bT);u1 jJ=jG;u1 jK=Z0(jo);u1 jL=a1(jJ,jK);u1 b3=a1(dX,h3);u1 jM=Z0(jw);u1 jN=a1(jM,jb);u1 jO=Z0(aV);u1 jP=a1(jy,jc);u1 jQ=jE;u1 jR=Z0(an);u1 b4=a1(jQ,jR);u1 jS=a1(F,dZ);u1 b5=a1(E,dW);u1 jT=a1(F,ju);u1 jU=Z0(bU);u1 jV=Z0(dY);u1 eh=a1(jV,h6);u1 jW=Z0(jA);u1 jX=a1(jW,je);u1 jY=jE;u1 b6=a1(jY,bT);u1 jZ=Z0(jq);u1 j0=a1(jZ,G);u1 j1=jF;u1 b7=a1(E,j1);u1 j2=Z0(d1);u1 j3=a1(j2,G);u1 j4=Z0(aW);u1 j5=a1(jz,jf);u1 j6=jE;u1 b8=a1(j6,dW);u1 j7=Z0(F);u1 j8=a1(d6,j7);u1 j9=jR;u1 b9=a1(E,j9);u1 ka=j7;u1 kb=a1(d4,ka);u1 kc=Z0(jB);u1 kd=a1(kc,jh);u1 ke=a1(jD,ji);u1 a3=x1(D,b3);u1 ca=x1(D,eh);u1 cb=x1(b6,j0);u1 ei=x1(b7,j3);u1 ej=x1(b0,jL);u1 cc=x1(b4,jS);u1 cd=x1(b9,kb);u1 ek=x1(b5,jT);u1 ce=x1(bZ,jI);u1 cf=x1(b8,j8);u1 cg=x1(b,a3);u1 ch=x1(b,ca);u1 kf=x1(bZ,g);u1 kg=x1(b0,g);u1 kh=x1(b4,g);u1 ki=x1(b5,g);u1 kj=x1(b6,g);u1 kk=x1(b7,g);u1 kl=x1(b8,g);u1 km=x1(b9,g);u1 Q=x1(cg,by);u1 el=x1(a3,by);u1 a4=x1(ch,by);u1 ap=x1(r,Q);u1 em=x1(f,Q);u1 en=x1(k,Q);u1 eo=x1(h,Q);u1 kn=x1(i,Q);u1 ko=x1(i,el);u1 H=x1(b,a4);u1 kp=x1(i,a4);u1 kq=x1(ce,bW);u1 a5=x1(jm,ap);u1 kr=x1(b,ap);u1 ks=x1(h,ap);u1 ep=x1(e,ap);u1 kt=x1(i,em);u1 ku=x1(i,en);u1 kv=x1(i,eo);u1 V=x1(r,H);u1 aq=x1(k,H);u1 ci=x1(h,H);u1 cj=x1(f,H);u1 ck=x1(e,H);u1 kw=x1(i,H);u1 kx=x1(cb,jp);u1 ky=x1(ej,d5);u1 kz=x1(cc,bY);u1 kA=x1(e,a5);u1 kB=x1(b,a5);u1 kC=x1(h,a5);u1 ar=x1(r,ep);u1 eq=x1(k,V);u1 kD=x1(b,V);u1 kE=x1(h,V);u1 kF=x1(e,V);u1 kG=x1(f,V);u1 cl=x1(b,aq);u1 cm=x1(e,aq);u1 kH=x1(i,aq);u1 kI=x1(i,ci);u1 kJ=x1(i,cj);u1 er=x1(i,ck);u1 kK=x1(ce,iF);u1 kL=x1(cc,dH);u1 kM=x1(ei,jt);u1 kN=x1(ek,ec);u1 kO=x1(cf,ed);u1 es=x1(k,ar);u1 et=x1(f,ar);u1 kP=x1(i,ar);u1 kQ=x1(e,eq);u1 kR=x1(r,cl);u1 kS=x1(i,cm);u1 kT=x1(f,er);u1 kU=x1(cd,jv);u1 cn=x1(eh,dK);u1 a6=x1(b3,dK);u1 kV=x1(i,es);u1 kW=x1(i,et);u1 co=x1(h,cn);u1 cp=x1(h,a6);u1 kX=x1(af,a6);u1 kY=x1(P,a6);u1 kZ=x1(b,co);u1 eu=x1(aK,co);u1 k0=x1(P,cp);u1 ev=x1(af,cp);u1 ew=x1(ag,ev);u1 k1=x1(h,ew);u1 k2=Z0(ao);u1 k3=a1(kq,kf);u1 k4=Z0(ky);u1 k5=a1(k4,kg);u1 k6=Z0(ak);u1 k7=Z0(a3);u1 a7=a1(k6,k7);u1 k8=Z0(kr);u1 ex=a1(n,k8);u1 at=a1(aP,cg);u1 k9=Z0(ks);u1 ey=a1(n,k9);u1 la=k7;u1 a9=a1(aP,la);u1 ez=a1(n,ep);u1 lb=k6;u1 au=a1(lb,cg);u1 eA=a1(n,ap);u1 lc=Z0(kz);u1 ld=a1(lc,kh);u1 le=Z0(d0);u1 lf=a1(kN,ki);u1 lg=k6;u1 lh=Z0(ca);u1 W=a1(lg,lh);u1 cq=a1(o,V);u1 av=a1(aP,ch);u1 eB=a1(o,kF);u1 li=lh;u1 aw=a1(aP,li);u1 lj=Z0(kE);u1 cr=a1(o,lj);u1 lk=k6;u1 ba=a1(lk,ch);u1 ll=Z0(kD);u1 eC=a1(o,ll);u1 lm=Z0(kx);u1 ln=a1(lm,kj);u1 lo=Z0(a0);u1 lp=a1(kM,kk);u1 lq=Z0(n);u1 lr=Z0(a5);u1 eD=a1(lq,lr);u1 ls=lq;u1 lt=Z0(kA);u1 eE=a1(ls,lt);u1 lu=lq;u1 eF=a1(lu,kC);u1 lv=lq;u1 lw=a1(lv,kB);u1 lx=Z0(jC);u1 ly=a1(kO,kl);u1 lz=Z0(kU);u1 lA=a1(lz,km);u1 lB=Z0(o);u1 eG=a1(kQ,lB);u1 lC=lB;u1 cs=a1(eq,lC);u1 lD=Z0(kR);u1 lE=lB;u1 eH=a1(lD,lE);u1 lF=Z0(kG);u1 lG=lB;u1 ct=a1(lF,lG);u1 eI=x1(ba,eG);u1 cu=x1(a7,ex);u1 eJ=x1(ba,eC);u1 eK=x1(a9,ez);u1 lH=x1(q,cq);u1 eL=x1(a9,eE);u1 cw=x1(a7,lw);u1 lI=x1(b,eB);u1 eM=x1(au,eD);u1 eN=x1(au,eA);u1 eO=x1(at,ey);u1 eP=x1(at,eF);u1 lJ=x1(W,cq);u1 eQ=x1(a9,g);u1 eR=x1(av,g);u1 eS=x1(aw,g);u1 eT=x1(a7,g);u1 eU=x1(ba,g);u1 eV=x1(W,g);u1 eW=x1(at,g);u1 eX=x1(au,g);u1 lK=x1(eH,aK);u1 lL=x1(cr,aL);u1 lM=x1(eN,a2);u1 eY=x1(aw,cn);u1 eZ=x1(av,cn);u1 lN=x1(eK,a6);u1 e0=x1(W,co);u1 lO=x1(cs,eY);u1 lP=x1(cr,eY);u1 lQ=x1(lK,eZ);u1 lR=x1(lI,eZ);u1 lS=x1(cu,cp);u1 lT=x1(eN,kX);u1 lU=x1(eP,kY);u1 lV=x1(eJ,kZ);u1 lW=x1(eI,eu);u1 lX=x1(lH,e0);u1 lY=x1(ct,e0);u1 lZ=x1(M,lO);u1 l0=x1(q,lP);u1 l1=x1(eM,k0);u1 l2=x1(eO,ev);u1 l3=x1(M,lY);u1 l4=x1(eL,ew);u1 e1=x1(cw,k1);u1 l5=Z0(el);u1 l6=Z0(lS);u1 l7=a1(l6,eT);u1 l8=a1(l2,eW);u1 l9=Z0(ar);u1 ma=a1(lN,eQ);u1 mb=Z0(lT);u1 mc=a1(mb,eX);u1 md=a1(lX,eV);u1 me=Z0(ck);u1 mf=Z0(lR);u1 mg=a1(mf,eR);u1 mh=Z0(l0);u1 mi=a1(mh,eS);u1 mj=Z0(a4);u1 mk=a1(lV,eU);u1 ml=a1(l1,eX);u1 mm=Z0(et);u1 mn=Z0(l4);u1 mo=a1(mn,eQ);u1 mp=Z0(lU);u1 mq=a1(mp,eW);u1 mr=Z0(es);u1 ms=a1(e1,eT);u1 mt=Z0(cm);u1 mu=Z0(lW);u1 mv=a1(mu,eU);u1 mw=a1(lZ,eS);u1 mx=Z0(cl);u1 my=a1(lQ,eR);u1 mz=Z0(l3);u1 mA=a1(mz,eV);u1 mB=x1(k3,a);u1 mC=x1(k5,a);u1 mD=x1(l7,a);u1 mE=Z0(mD);u1 mF=x1(l8,a);u1 mG=Z0(mF);u1 mH=x1(ma,a);u1 mI=x1(mc,a);u1 mJ=x1(jN,a);u1 mK=Z0(mJ);u1 mL=x1(jP,a);u1 mM=Z0(mL);u1 mN=x1(ld,a);u1 mO=x1(lf,a);u1 mP=x1(md,a);u1 mQ=Z0(mP);u1 mR=x1(mg,a);u1 mS=Z0(mR);u1 mT=x1(mi,a);u1 mU=x1(mk,a);u1 mV=x1(jX,a);u1 mW=Z0(mV);u1 mX=x1(ln,a);u1 mY=x1(lp,a);u1 mZ=x1(ml,a);u1 m0=Z0(mZ);u1 m4=x1(mo,a);u1 m5=Z0(m4);u1 m6=x1(mq,a);u1 m7=x1(ms,a);u1 m8=x1(j5,a);u1 m9=Z0(m8);u1 na=x1(ly,a);u1 nb=x1(lA,a);u1 nc=x1(mv,a);u1 nd=Z0(nc);u1 ne=x1(mw,a);u1 nf=Z0(ne);u1 ng=x1(my,a);u1 nh=x1(mA,a);u1 ni=x1(kd,a);u1 nj=Z0(ni);u1 nk=x1(ke,a);u1 nl=Z0(nk);_hss(C)_hss(F)_hss(G)_hss(H)_hss(M)_hss(Q)_hss(S)_hss(U)_hss(W)_hss(a)_hss(a2)_hss(a4)_hss(a7)_hss(a9)_hss(aJ)_hss(aL)_hss(aQ)_hss(aR)_hss(aS)_hss(aV)_hss(aW)_hss(aX)_hss(aY)_hss(aZ)_hss(ad)_hss(ae)_hss(ah)_hss(aj)_hss(al)_hss(an)_hss(ao)_hss(aq)_hss(ar)_hss(at)_hss(au)_hss(av)_hss(aw)_hss(b)_hss(b0)_hss(b3)_hss(b4)_hss(b5)_hss(b6)_hss(b7)_hss(b8)_hss(b9)_hss(bC)_hss(bD)_hss(bF)_hss(bG)_hss(bI)_hss(bJ)_hss(bK)_hss(bL)_hss(bM)_hss(bN)_hss(bO)_hss(bP)_hss(bQ)_hss(bR)_hss(bS)_hss(bT)_hss(bU)_hss(bV)_hss(bX)_hss(bZ)_hss(ba)_hss(bw)_hss(c)_hss(cb)_hss(cc)_hss(cd)_hss(ce)_hss(cf)_hss(ci)_hss(cj)_hss(ck)_hss(cl)_hss(cm)_hss(cq)_hss(cr)_hss(cs)_hss(ct)_hss(cu)_hss(cw)_hss(d)_hss(d2)_hss(d3)_hss(d7)_hss(d8)_hss(d9)_hss(dA)_hss(dC)_hss(dN)_hss(dO)_hss(dP)_hss(dQ)_hss(dR)_hss(dS)_hss(dT)_hss(du)_hss(dy)_hss(e)_hss(e1)_hss(eA)_hss(eB)_hss(eC)_hss(eD)_hss(eE)_hss(eF)_hss(eG)_hss(eH)_hss(eI)_hss(eJ)_hss(eK)_hss(eL)_hss(eM)_hss(eO)_hss(eP)_hss(ea)_hss(eb)_hss(ed)_hss(ee)_hss(ef)_hss(eg)_hss(ei)_hss(ej)_hss(ek)_hss(em)_hss(en)_hss(eo)_hss(er)_hss(eu)_hss(ex)_hss(ey)_hss(ez)_hss(f)_hss(h)_hss(h1)_hss(h2)_hss(h4)_hss(h5)_hss(h7)_hss(h8)_hss(h9)_hss(hZ)_hss(i)_hss(iA)_hss(iD)_hss(iH)_hss(iL)_hss(iM)_hss(iT)_hss(ia)_hss(ib)_hss(ic)_hss(id)_hss(ie)_hss(ig)_hss(ih)_hss(ii)_hss(ij)_hss(ik)_hss(il)_hss(im)_hss(io)_hss(ip)_hss(ix)_hss(iz)_hss(j)_hss(j4)_hss(jO)_hss(jU)_hss(jd)_hss(jg)_hss(jj)_hss(jk)_hss(jn)_hss(jr)_hss(js)_hss(k)_hss(k2)_hss(kH)_hss(kI)_hss(kJ)_hss(kK)_hss(kL)_hss(kP)_hss(kS)_hss(kT)_hss(kV)_hss(kW)_hss(kn)_hss(ko)_hss(kp)_hss(kt)_hss(ku)_hss(kv)_hss(kw)_hss(l5)_hss(l9)_hss(lJ)_hss(lL)_hss(lM)_hss(le)_hss(lo)_hss(lx)_hss(m)_hss(m0)_hss(m5)_hss(m6)_hss(m7)_hss(m9)_hss(mB)_hss(mC)_hss(mE)_hss(mG)_hss(mH)_hss(mI)_hss(mK)_hss(mM)_hss(mN)_hss(mO)_hss(mQ)_hss(mS)_hss(mT)_hss(mU)_hss(mW)_hss(mX)_hss(mY)_hss(me)_hss(mj)_hss(mm)_hss(mr)_hss(mt)_hss(mx)_hss(n)_hss(na)_hss(nb)_hss(nd)_hss(nf)_hss(ng)_hss(nh)_hss(nj)_hss(nl)_hss(o)_hss(p)_hss(q)_hss(r)_hss(s)_hss(w)_hss(x)H1M_c8=LY8;H1M_c9=LY9;if(LY6){if(LY7){m3_t11();}else{m3_t10();}}else{if(LY7){m3_t01();}else{m3_t00();}}{u32 _o0=H1M_O0,_o1=H1M_O1,_o2=H1M_O2;u1 _ok0=1u,_ok1=m3_ok1,_ok2=m3_ok2,_ib0=LY6,_ib1=m1_6,_ib2=LY6,_ia0=LY7,_ia1=m1_7,_ia2=m2_7,_c80=LY8,_c81=m1_8,_c82=m2_8,_c90=LY9,_c91=m1_9,_c92=m2_9,_gu0=LY10,_gu1=m1_10,_gu2=m2_10,_gt0=LY11,_gt1=m1_11,_gt2=m2_11,_gs0=LY12,_gs1=m1_12,_gs2=m2_12,_gw0=0u,_gw1=1u,_gw2=0u,_gv0=0u,_gv1=0u,_gv2=1u;u8 _dm=7u;while((u1)(_dm&1u)){GR=_o0;Ib=_ib0;Ia=_ia0;H1M_c8=_c80;H1M_c9=_c90;GU=_gu0;GT=_gt0;GS=_gs0;GW=_gw0;GV=_gv0;if(a1(_ok0,nz32_u1(_o0))){h930_drain_mask_u1();if(CD){return;}if(FX){CD=0u;return;}}_o0=_o1;_o1=_o2;_ok0=_ok1;_ok1=_ok2;_ib0=_ib1;_ib1=_ib2;_ia0=_ia1;_ia1=_ia2;_c80=_c81;_c81=_c82;_c90=_c91;_c91=_c92;_gu0=_gu1;_gu1=_gu2;_gt0=_gt1;_gt1=_gt2;_gs0=_gs1;_gs1=_gs2;_gw0=_gw1;_gw1=_gw2;_gv0=_gv1;_gv1=_gv2;_dm>>=1;}}CD=0u;}Cu u1 flush_h7_u1(u32 Ez,u1 d23i,u1 par,u1 PN,u16 J9,u1 OO){if(FX){_Z8}_ERC_FL_H7(return 1u);u1 LY0=(u1)(Ez&1),LY1=_BB(Ez,1),LY2=_BB(Ez,2),LY3=_BB(Ez,3),LY4=_BB(Ez,4),LY5=_BB(Ez,5),LY6=_BB(Ez,6),LY7=_BB(Ez,7),LY8=_BB(Ez,8),LY9=_BB(Ez,9),LY10=_BB(Ez,10),LY11=_BB(Ez,11),LY12=_BB(Ez,12),LY13=_BB(Ez,13),LY14=_BB(Ez,14),LY15=_BB(Ez,15),LY16=_BB(Ez,16),LY17=_BB(Ez,17),LY18=_BB(Ez,18),LY19=_BB(Ez,19),LY20=_BB(Ez,20),LY21=_BB(Ez,21),NI=_BB(Ez,22),Mb=_BB(Ez,23),NH=_BB(Ez,24),LPAR=par;(void)LY17;u8 J5=(u8)(((u8)par<<1)|(u8)PN);u1 m3_ok2=o1(o1(o1(LY7,LY8),o1(LY9,LY10)),o1(LY11,LY12)),m3_ok1=o1(LY6,m3_ok2);u1 m1_6=Z0(LY6),b1=m1_6,m1_7=x1(LY7,b1);b1=a1(Z0(LY7),b1);u1 m1_8=x1(LY8,b1);b1=a1(Z0(LY8),b1);u1 m1_9=x1(LY9,b1);b1=a1(Z0(LY9),b1);u1 m1_10=x1(LY10,b1);b1=a1(Z0(LY10),b1);u1 m1_11=x1(LY11,b1);b1=a1(Z0(LY11),b1);u1 m1_12=x1(LY12,b1);u1 m2_7=Z0(LY7),b2=m2_7,m2_8=x1(LY8,b2);b2=a1(Z0(LY8),b2);u1 m2_9=x1(LY9,b2);b2=a1(Z0(LY9),b2);u1 m2_10=x1(LY10,b2);b2=a1(Z0(LY10),b2);u1 m2_11=x1(LY11,b2);b2=a1(Z0(LY11),b2);u1 m2_12=x1(LY12,b2);u1 q22=Z0(NI),qb=q22,q23=x1(Mb,qb);qb=a1(Z0(Mb),qb);u1 q24=x1(NH,qb);u32 JB=Ez&0x003fe03fu;u1 h=LY4;u1 m=LY5;u1 j=x1(h,m);u1 aI=LY3;u1 c=x1(aI,h);u1 dq=LPAR;u1 d=x1(aI,dq);u1 bv=LY15;u1 hR=LY16;u1 dr=x1(bv,hR);u1 q=LY1;u1 C=LY21;u1 D=LY19;u1 a=LY20;u1 g=x1(D,a);u1 ad=x1(q,a);u1 ae=LY14;u1 r=x1(ae,bv);u1 f=LY0;u1 k=x1(f,h);u1 b=LY18;u1 e=x1(h,b);u1 ds=LY13;u1 i=x1(ds,ae);u1 aJ=x1(aI,ae);u1 hS=x1(ae,j);u1 hT=LY2;u1 dt=x1(hT,dr);u1 af=x1(q,e);u1 du=x1(g,dt);u1 hU=x1(aI,du);u1 hV=Z0(C);u1 hW=Z0(b);u1 hX=hW;u1 M=a1(f,q);u1 P=x1(b,M);u1 ag=x1(f,P);u1 aK=x1(q,ag);u1 aL=x1(b,aK);u1 hY=hW;u1 hZ=Z0(m);u1 h0=hW;u1 h1=hZ;u1 h2=hZ;u1 h3=hW;u1 h4=Z0(d);u1 h5=hZ;u1 h6=hW;u1 h7=h4;u1 h8=h4;u1 h9=h4;u1 ia=h4;u1 ib=hZ;u1 ic=h4;u1 id=hZ;u1 ie=h4;u1 ig=h4;u1 ih=h4;u1 ii=h4;u1 ij=h4;u1 ik=h4;u1 il=h4;u1 im=h4;u1 io=h4;u1 ip=h4;_hds(C)_hds(D)_hds(M)_hds(P)_hds(a)_hds(aJ)_hds(aK)_hds(aL)_hds(ad)_hds(ae)_hds(af)_hds(ag)_hds(b)_hds(bv)_hds(c)_hds(d)_hds(dq)_hds(dr)_hds(ds)_hds(dt)_hds(du)_hds(e)_hds(f)_hds(g)_hds(h)_hds(h0)_hds(h1)_hds(h2)_hds(h3)_hds(h4)_hds(h5)_hds(h6)_hds(h7)_hds(h8)_hds(h9)_hds(hS)_hds(hU)_hds(hV)_hds(hW)_hds(hX)_hds(hY)_hds(hZ)_hds(i)_hds(ia)_hds(ib)_hds(ic)_hds(id)_hds(ie)_hds(ig)_hds(ih)_hds(ii)_hds(ij)_hds(ik)_hds(il)_hds(im)_hds(io)_hds(ip)_hds(j)_hds(k)_hds(m)_hds(q)_hds(r)_hds(m3_ok1)_hds(m3_ok2)_hds(LY6)_hds(LY7)_hds(LY8)_hds(LY9)_hds(LY10)_hds(LY11)_hds(LY12)_hds(m1_6)_hds(m1_7)_hds(m1_8)_hds(m1_9)_hds(m1_10)_hds(m1_11)_hds(m1_12)_hds(m2_7)_hds(m2_8)_hds(m2_9)_hds(m2_10)_hds(m2_11)_hds(m2_12)If=NI;Ie=Mb;Id=NH;Hq=JB|((u32)NI<<22)|((u32)Mb<<23)|((u32)NH<<24);IR=d23i;JX=par;JY=OO;LE=J9;LD=J5;Ig=0u;h930_dtp_u1();if(CD){_Z9}if(FX){_Z8}If=q22;Ie=q23;Id=q24;Hq=JB|((u32)q22<<22)|((u32)q23<<23)|((u32)q24<<24);Ig=1u;h930_dtp_u1();if(CD){_Z9}_Z8}
#define Cs(A,B,C_IN,I,S_OUT,C_OUT) do{u1 _ai=(u1)(((A)>>(I))&1),_bi=(u1)(((B)>>(I))&1),_p=x1(_ai,_bi);(S_OUT)=x1(_p,(C_IN));(C_OUT)=o1(a1(_ai,_bi),a1(_p,(C_IN)));}while(0)
#define Fk(A,B,C_IN,I,S_OUT) do{u1 _ai=(u1)(((A)>>(I))&1),_bi=(u1)(((B)>>(I))&1);(S_OUT)=x1(x1(_ai,_bi),(C_IN));}while(0)
#define _C24(A,B) Cs(A,B,_c,0u,Jo,_c);Cs(A,B,_c,1u,Kq,_c);Cs(A,B,_c,2u,LK,_c);Cs(A,B,_c,3u,Jg,_c);Cs(A,B,_c,4u,LJ,_c);Cs(A,B,_c,5u,LI,_c);Cs(A,B,_c,6u,LH,_c);Cs(A,B,_c,7u,L3,_c);Cs(A,B,_c,8u,Ny,_c);Cs(A,B,_c,9u,Nx,_c);Cs(A,B,_c,10u,GK,_c);Cs(A,B,_c,11u,Jn,_c);Cs(A,B,_c,12u,Jm,_c);Cs(A,B,_c,13u,Jl,_c);Cs(A,B,_c,14u,Hl,_c);Cs(A,B,_c,15u,Jk,_c);Cs(A,B,_c,16u,HD,_c);Cs(A,B,_c,17u,Jj,_c);Cs(A,B,_c,18u,Ji,_c);Cs(A,B,_c,19u,Jh,_c);Cs(A,B,_c,20u,Hk,_c);Cs(A,B,_c,21u,IF,_c);Cs(A,B,_c,22u,IE,_c);Cs(A,B,_c,23u,ID,_c);
#define D8(A,B,b,a) do{u1 _c=(b),Jo,Kq,LK,Jg,LJ,LI,LH,L3,Ny,Nx,GK,Jn,Jm,Jl,Hl,Jk,HD,Jj,Ji,Jh,Hk,IF,IE,ID,IC,KV;_C24(A,B)Cs(A,B,_c,24u,IC,_c);Fk(A,B,_c,25u,KV);(a)=CA(Jo,Kq,LK,Jg,LJ,LI,LH,L3,Ny,Nx,GK,Jn,Jm,Jl,Hl,Jk,HD,Jj,Ji,Jh,Hk,IF,IE,ID,IC,KV,0,0,0u,0u,0u,0u);}while(0)
#define EC(A,B,b,a) do{u1 _c=(b),Jo,Kq,LK,Jg,LJ,LI,LH,L3,Ny,Nx,GK,Jn,Jm,Jl,Hl,Jk,HD,Jj,Ji,Jh,Hk,IF,IE,ID,IC;_C24(A,B)Fk(A,B,_c,24u,IC);(a)=CA(Jo,Kq,LK,Jg,LJ,LI,LH,L3,Ny,Nx,GK,Jn,Jm,Jl,Hl,Jk,HD,Jj,Ji,Jh,Hk,IF,IE,ID,IC,0,0,0u,0,0,0u,0u);}while(0)
Cu u1 push_bb6_univ_branchless(u32 KT,u32 MA,u32 Ni,u32 My,u16 Iw){u32 e0s0=Z1(KT,EF.ce0);u32 JC=C9(KT),J4=CP(e0s0);u32 mja0=x32(a32(KT,MA),Ni);u32 che0=x32(a32(e0s0,My),EF.cv5);u32 GJ=Z2(Z1(Z1(Dc,mja0),che0),KT);u1 am=_BB(KT,30),em=_BB(e0s0,30);u1 _bx0=x1((u1)(GJ&1),(u1)(JC&1)),_cb1=o1(a1((u1)(GJ&1),(u1)(JC&1)),a1((u1)(J4&1),_bx0));u1 _bx1=x1(_BB(GJ,1),_BB(JC,1)),_sb1=x1(_bx1,_BB(J4,1)),_cb2=o1(a1(_BB(GJ,1),_BB(JC,1)),a1(_BB(J4,1),_bx1));u1 _bx2=x1(_BB(GJ,2),_BB(JC,2)),Pf=x1(_bx2,_BB(J4,2)),_cb3=o1(a1(_BB(GJ,2),_BB(JC,2)),a1(_BB(J4,2),_bx2));u1 _bx3=x1(_BB(GJ,3),_BB(JC,3)),Pe=x1(_bx3,_BB(J4,3)),_cb4=o1(a1(_BB(GJ,3),_BB(JC,3)),a1(_BB(J4,3),_bx3));u1 _bx4=x1(_BB(GJ,4),_BB(JC,4)),Pd=x1(_bx4,_BB(J4,4)),_cb5=o1(a1(_BB(GJ,4),_BB(JC,4)),a1(_BB(J4,4),_bx4));u1 _rc=a1(_sb1,_cb1);u1 FY=x1(Pf,_cb2);_rc=o1(a1(Pf,_cb2),a1(FY,_rc));u1 GM=x1(Pe,_cb3);_rc=o1(a1(Pe,_cb3),a1(GM,_rc));u1 HL=x1(Pd,_cb4);_rc=o1(a1(Pd,_cb4),a1(HL,_rc));u1 b5=_BB(GJ,5),a5=_BB(JC,5),e5=_BB(J4,5);u1 Np=x1(b5,a5),ba5g=a1(b5,a5);u1 par=x1(x1(Np,e5),x1(_cb5,_rc));u1 K8=a1(par,Z0(am)),K7=a1(par,Z0(em));u1 e5_p=x1(e5,par),cb6=o1(ba5g,a1(e5_p,Np)),s5_0=x1(Np,e5_p),rc6=o1(a1(_cb5,_rc),a1(s5_0,x1(_cb5,_rc)));u32 LW=JC>>6u,Mf=J4>>6u;u1 LF=x1(_BB(LW,3),K8),M8=x1(_BB(LW,12),K8),M7=x1(_BB(LW,23),K8);LW=(LW&0xff3fe7f3u)|((u32)x1(_BB(LW,2),par)<<2)|((u32)LF<<3)|((u32)x1(_BB(LW,11),par)<<11)|((u32)M8<<12)|((u32)x1(_BB(LW,22),par)<<22)|((u32)M7<<23);u1 LV=x1((u1)(Mf&1),K7),J3=x1(_BB(Mf,14),K7),Kz=x1(_BB(Mf,19),K7);Mf=(Mf&0xfff39ffeu)|(u32)LV|((u32)x1(_BB(Mf,13),par)<<13)|((u32)J3<<14)|((u32)x1(_BB(Mf,18),par)<<18)|((u32)Kz<<19);u32 OZ,Ft,OY;D8(GJ>>6u,LW,cb6,OZ);D8(OZ,Mf,rc6,Ft);u32 d_BA6=1u|((u32)LV<<1)|((u32)LV<<2)|((u32)Z0(LV)<<3)|((u32)LF<<4)|((u32)LF<<5)|((u32)LF<<6)|((u32)LF<<7)|((u32)LF<<8)|((u32)LF<<9)|((u32)LF<<10)|((u32)LF<<11)|((u32)Z0(LF)<<12)|((u32)M8<<13)|((u32)Z0(M8)<<14)|((u32)J3<<15)|((u32)J3<<16)|((u32)J3<<17)|((u32)J3<<18)|((u32)Z0(J3)<<19)|((u32)Kz<<20)|((u32)Kz<<21)|((u32)Kz<<22)|((u32)Z0(Kz)<<23)|((u32)M7<<24)|((u32)M7<<25);EC(Ft>>1u,d_BA6>>1u,(u1)(Ft&1),OY);u32 IP=(u32)Z0((u1)(Ft&1))|(OY<<1);u1 Os=a1(par,DC),a30_r=_BB(Ft,24),b30_r=_BB(IP,24);u32 yA25=(Ft&0x00ffffffu)|((u32)x1(a30_r,Os)<<24);u32 yB25=(IP&0x00ffffffu)|((u32)x1(b30_r,Os)<<24);u32 JA=yA25;u1 PN=0u;u8 MI=3u;u1 SR=0u;while((u1)(MI&1)){if(SR){PN=1u;JA=yB25;}u1 S3=_BB(JA,17);u8 d23_rem=3u;u1 d23i=0u;while((u1)(d23_rem&1)){if(o1(Z0(d23i),Z0(S3))){u32 S1=JA;if(d23i){S1=a32(_sub_p2_17(JA),0x1ffffffu);}u1 OO=a1(Z0(d23i),S3);if(flush_h7_u1(S1,d23i,par,PN,Iw,OO)){_Z9}if(FX){_Z8}}d23i=Z0(d23i);d23_rem>>=1;}SR=Z0(SR);MI>>=1;}_Z8}static u64 Gp;static u32 LB,Lz,LA;static u8 Gq;Cu u1 push_s1_bm(void){u64 bm=Gp;u8 bi=Gq;u8 OX=0xffu;u1 L2=0u,L1=0u,Nt=0u;while((u1)(OX&1)){u8 wb=(u8)bm;bm>>=8u;u8 yb=(u8)((u8)L2|((u8)L1<<1)|((u8)Nt<<2));while(nz8_u1(wb)){u8 ln=EM(wb);u1 _w0=(u1)(wb&1),T6=_BB(wb,1),T5=_BB(wb,2),T4=_BB(wb,3),T3=_BB(wb,4),T2=_BB(wb,5),T1=_BB(wb,6),_w7=_BB(wb,7);u1 Fn=_w0,El=o1(Fn,T6),FY=o1(El,T5),GM=o1(FY,T4),HL=o1(GM,T3),IH=o1(HL,T2),Ka=o1(IH,T1);wb=(u8)(((u8)a1(T6,Fn)<<1)|((u8)a1(T5,El)<<2)|((u8)a1(T4,FY)<<3)|((u8)a1(T3,GM)<<4)|((u8)a1(T2,HL)<<5)|((u8)a1(T1,IH)<<6)|((u8)a1(_w7,Ka)<<7));CC(PUSH,return 1u);u16 Iw=(u16)(((u16)bi<<6)|((u16)yb<<3)|(u16)ln);u32 pw0=Dy(Iw,0u);if(push_bb6_univ_branchless(Z2(EF.c9,pw0),LB,Lz,LA,Iw)){_Z9}if(FX){_Z8}}u1 OW=L2;L2=Z0(L2);Nt=x1(Nt,a1(L1,OW));L1=x1(L1,OW);OX>>=1;}_Z8}_AI u1 push_s1_10a_all8(u32 MA,u32 Ni,u32 My){LB=MA;Lz=Ni;LA=My;Gp=S1_OUT_0;Gq=0u;if(push_s1_bm()){_Z9}if(FX){_Z8}Gp=S1_OUT_1;Gq=1u;if(push_s1_bm()){_Z9}if(FX){_Z8}Gp=S1_OUT_2;Gq=2u;if(push_s1_bm()){_Z9}if(FX){_Z8}Gp=S1_OUT_3;Gq=3u;if(push_s1_bm()){_Z9}if(FX){_Z8}Gp=S1_OUT_4;Gq=4u;if(push_s1_bm()){_Z9}if(FX){_Z8}Gp=S1_OUT_5;Gq=5u;if(push_s1_bm()){_Z9}if(FX){_Z8}Gp=S1_OUT_6;Gq=6u;if(push_s1_bm()){_Z9}if(FX){_Z8}Gp=S1_OUT_7;Gq=7u;if(push_s1_bm()){_Z9}_Z8}_AI u1 h939_chk1(u32 dl){u32 wl=Z1(H939_WL17,dl),wr=x32(wl,0x80000000u);if(Z2(C8(wr),C8(wl))!=0x00203000u){return 0;}if(Z2(C4(wr),C4(wl))!=0x11002000u){return 0;}u32 el=Z1(V86_S18_E17,dl),er=Z1(V86_S18_E17P,dl),al=Z1(V86_S18_A17,dl);if(x32(el,er)!=0x01084801u){return 0;}if(((al>>31)&1)!=1){return 0;}u32 dt1=Z1(Z1(Z2(H939_ER14,H939_EL14),Z2(CP(er),CP(el))),Z2(Ct(er,V86_S18_E16P,H939_ER15),Ct(el,V86_S18_E16,H939_EL15)));u32 dt2=Z2(CG(al,V86_S18_A16P,H939_AR15),CG(al,V86_S18_A16,H939_AL15));return a1((u1)(dt1==0x7fffffc0u),(u1)(dt2==0x00000040u));}static u1 h939_verify_advice(void){for(u32 i=0u;i<18u;i=Z1(i,1u)){u32 b0=h941_da_o_at((u8)i);for(u32 k=0u;k<4u;k=Z1(k,1u)){u32 ak=Z1(b0,(((u32)((u1)(k&1))<<7)|((u32)(_BB(k,1))<<10)|((u32)(_BB(k,1))<<27)));u32 bk=h939_sub_p2_21(ak);if(!a1(h939_chk1(ak),h939_chk1(bk))){_Z8}if(ak==bk){_Z8}for(u32 j=i;j<18u;j=Z1(j,1u)){u32 bj=h941_da_o_at((u8)j);for(u32 m=select32((u1)(j==i),Z1(k,1u),0u);m<4u;m=Z1(m,1u)){u32 am=Z1(bj,(((u32)((u1)(m&1))<<7)|((u32)(_BB(m,1))<<10)|((u32)(_BB(m,1))<<27)));u32 bm=h939_sub_p2_21(am);if(o1(o1((u1)(ak==am),(u1)(ak==bm)),o1((u1)(bk==am),(u1)(bk==bm)))){_Z8}}}}}_Z9}D4 void v86_startup_init(void){Ly=C8(V86_CORE_W14);Lx=C8(V86_CORE_W15);Jz=Z2(Z2(Z1(Z2(Z2(V86_CORE_E9,V86_CORE_A5),V86_CORE_A5),C9(V86_CORE_A4)),CP(V86_CORE_E8)),0x12835b01u);JZ=Z2(Z2(V86_CORE_A7,C9(V86_CORE_A6)),CG(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));C_E6_BASE=Z2(V86_CORE_A6,C9(V86_CORE_A5));M1=Z2(Z2(Z2(Z2(V86_CORE_E11,V86_CORE_A7),CP(V86_CORE_E10)),Ct(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);IT=Z2(M1,JZ);IU=Z1(C8(V86_CORE_G16),IT);C_KP_BASE=Z2(Z2(Z2(V86_CORE_E10,V86_CORE_A6),CP(V86_CORE_E9)),0x243185beu);M2=Z2(V86_CORE_G17,Lx);IS=Z1(Z2(V86_CORE_G16,Ly),0x428a2f98u);HR=Z2(Z2(0x71374491u,Jz),V86_F0_TWIN_0);F2=Z1((u32)DA.w2,0x81c2c92eu);F3=Z1((u32)DA.w0,0x81c2c92eu);NL64_0=0x5555555555555555ULL;NL64_1=0x3333333333333333ULL;NL64_2=0x0f0f0f0f0f0f0f0fULL;NL64_3=0x00ff00ff00ff00ffULL;NL64_4=0x0000ffff0000ffffULL;NL64_5=0x00000000ffffffffULL;H939_S1_EL17_0=CP(V86_S18_E17);H939_CH_EL17_0=Ct(V86_S18_E17,V86_S18_E16,H939_EL15);H939_CUR_DELTA=0u;pO=0u;H939_ADV_OK=h939_verify_advice();}D4 int v86_run_online_window(void){Db=0u;CNT_S1_SLW=0u;CNT_FL_H7_0=0u;CNT_FL_H7_1=0u;CNT_FL_H7_2=0u;CNT_F10_HIT=0u;CNT_S18_CHK=0u;CNT_G1=0u;e4_init_ripples();CN(PUSH);Dw(BM);Dw(RU4S2);CN(D19);CN(F9);CN(CLAW);CN(F10PRE);CN(S3LANE);CN(S3MASK_LO);CN(S3MASK);FX=0u;CR=0u;u256_t b0_lo,KS;independent_uniform_random256(&b0_lo);independent_uniform_random256(&KS);init_b0_prefix15_reg(b0_lo,KS);Hp=(u32)(KS.w3>>32);Ih=0u;for(u32 JI=0u;JI<(V86_W_CV_WIN>>8);JI=Z1(JI,1u)){u32 base_cvi=JI<<8u;for(u16 HW=0u;HW<256u;HW=add16(HW,1u)){u32 TR=base_cvi|(u32)HW;u32 w15=Z1(Hp,TR);u256_t Gi=compress39_b0_w15_reg(w15);EF.cv0=(u32)Gi.w0;EF.cv1=(u32)(Gi.w0>>32);EF.cv2=(u32)Gi.w1;Dx.cv3=(u32)(Gi.w1>>32);EF.cv4=(u32)Gi.w2;EF.cv5=(u32)(Gi.w2>>32);Dx.cv6=(u32)Gi.w3;Dx.cv7=(u32)(Gi.w3>>32);u32 Tk=Z1(C9(EF.cv0),CG(EF.cv0,EF.cv1,EF.cv2));EF.ce0=Z2(Dx.cv3,Tk);EF.c9=Z1(Z1(Z1(Z1(IS,Dx.cv7),CP(EF.cv4)),Ct(EF.cv4,EF.cv5,Dx.cv6)),Tk);EF.ch0=Z2(n32(Dx.cv6),0x71374490u);Dc=Z1(Z1(EF.c9,Dx.cv6),HR);EF.done=0u;Ih=TR;FX=0u;u32 MA=x32(EF.cv0,EF.cv1),Ni=a32(EF.cv0,EF.cv1),My=x32(EF.cv4,EF.cv5);DC=Z0(x1(_BB(MA,30),_BB(My,30)));u1 Tv=a1(a1((u1)((EF.c9>>10)&1),(u1)((EF.c9>>11)&1)),(u1)((EF.c9>>12)&1));u8 OV=(u8)((EF.c9>>10)&0xfu);u1 OU=(u1)(OV==15u);u8 PD=add8(OV,(u8)((EF.ce0>>10)&0xfu));u1 JE=a1(a1((u1)((EF.c9>>19)&1),(u1)((EF.c9>>20)&1)),(u1)((EF.c9>>21)&1));u16 Sh=add16((u16)((EF.c9>>19)&0x7ffu),(u16)((EF.ce0>>19)&0x7ffu));u8 NQ=(u8)(Sh&0x3fu),JG=(u8)((Sh>>6)&0x1fu);u1 Mz=a1((u1)((EF.c9>>18)&1),(u1)((EF.c9>>17)&1));u1 pg_old=(u1)(NQ>=62u);u1 pg_10a=o1((u1)(NQ==63u),a1(Mz,(u1)(NQ==62u)));u1 slw=o1(o1(Tv,OU),o1(a1(JE,Mz),pg_10a));if(slw){if(CNT_S1_SLW>=V86_CAP_S1_SLW){return V86_CAP_ABORT;}CNT_S1_SLW=Z1(CNT_S1_SLW,1u);s1_10a_d18_d17_u64_slow(EF.cv5,MA,Ni,My,EF.ce0,EF.c9,Dc,Tv,OU,PD,JE,pg_old,NQ,JG);}else{s1_10a_d18_d17_u64_fast(EF.cv5,MA,Ni,My,EF.ce0,EF.c9,Dc,PD,JG);}if(push_s1_10a_all8(MA,Ni,My)){return(int)select32(Db,(u32)V86_FOUND,(u32)V86_CAP_ABORT);}}}return V86_NOT_FOUND;}static void store_u32_be(uint8_t*dst,u32 v){dst[0]=(uint8_t)(v>>24);dst[1]=(uint8_t)(v>>16);dst[2]=(uint8_t)(v>>8);dst[3]=(uint8_t)(v);}static void store_u256_be(uint8_t*dst,u256_t w){store_u32_be(dst+0,(u32)(w.w0));store_u32_be(dst+4,(u32)(w.w0>>32));store_u32_be(dst+8,(u32)(w.w1));store_u32_be(dst+12,(u32)(w.w1>>32));store_u32_be(dst+16,(u32)(w.w2));store_u32_be(dst+20,(u32)(w.w2>>32));store_u32_be(dst+24,(u32)(w.w3));store_u32_be(dst+28,(u32)(w.w3>>32));}D4 int v86_find_sha256_r39_collision(uint8_t G8[128],uint8_t G7[128]){v86_startup_init();u256_t P6=u256_zero();while(uorder256_lt(P6,EU)){int rc=v86_run_online_window();if(rc==V86_FOUND){store_u256_be(G8+0,OUTBUF_0);store_u256_be(G8+32,OUTBUF_1);store_u256_be(G8+64,OUTBUF_2);store_u256_be(G8+96,OUTBUF_3);store_u256_be(G7+0,OUTBUF_4);store_u256_be(G7+32,OUTBUF_5);store_u256_be(G7+64,OUTBUF_6);store_u256_be(G7+96,OUTBUF_7);return V86_FOUND;}P6=add256(P6,1ULL);}return V86_NOT_FOUND;}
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
## Appendix D. Pure-Stdlib Zero-Hardcode Verifier (`v5f15` `def appa()` + `def appc()` + Post-`gpp` Zero-Varshift Check)
```python
import hashlib
#!/usr/bin/env python3
"""
Pure-Stdlib Zero-Hardcode Pure-Gross AST Verifier (`appa`) for `v14z4_lazy_s2_v5f15.c`
(`credit: odinfree d372aa2c, 653afbd0, 2dbb7ad5` + AXE Conditional-Carry Absorption & Disjoint-XOR Tier-1 Collapse).
Directly adapted from `v14z4_v5f12f_lazy_s2_draft` (`L-eec937981e`) & `appd_v5f11_lazy.py`:
  - Mechanically asserts `VARSHIFT = 0` (`0` non-literal `<<` / `>>` shift operands across `gcc -E -P` preprocessed C).
  - Bills 100% of scalar/SIMD Boolean ops, Table 4.2A CFG `dc` muxes, Table 4.2B `wb` conditional-write
    muxes (including all `gS2.*` struct fields via `gs2_w`), and Table 4.2C `K_f` call-frame muxes (`DEFAULTED = 0`).
  - Verifies zero forbidden tokens / symbols and zero `AS_GBL` cross-window globals (`H5 + H10` clean).
  - Verifies 128-seed pre-sizing cohort compatibility against sealed `v5f12f` `B_pre = 24,377,242,068,905,360,983,329,936`
    (and `6,546,010,504,740,684,398,134,212` `ov1x` floor: `128 * bwp <= 70,160,778,930,944` and `ctr_inc <= 3,253,942,511`).
"""
import collections as C
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from decimal import Decimal as D, ROUND_CEILING as RC, getcontext as gc

gc().prec = 120

CAPS = {
    f"int{w}_{o}": int(v)
    for t in (
        "16:add=74,and=16,or=16,unsigned_compare=61,xor=16;"
        "1:and=1,or=1,select=3,xor=1;"
        "32:add=154,and=32,equal=63,not_equal=63,or=32,select=96,subtract=154,unsigned_compare=125,xor=32;"
        "64:add=314,and=64,not_equal=127,or=64,unsigned_compare=253,xor=64;"
        "8:add=34,and=8,equal=15,not_equal=15,or=8,select=24,subtract=34,unsigned_compare=29,xor=8"
    ).split(";")
    for w, ps in [t.split(":")]
    for p in ps.split(",")
    for o, v in [p.split("=")]
}
P = {
    **{x: (1, y) for x, y in (("x1", "xor"), ("a1", "and"), ("o1", "or"), ("select1", "select"))},
    **{
        f"{p}{w}": (w, o)
        for w in (8, 16, 32, 64)
        for p, o in (("x", "xor"), ("a", "and"), ("o", "or"), ("add", "add"), ("sub", "subtract"), ("select", "select"))
    },
}
CT = {(int(k[3:].split("_")[0]), k.split("_", 1)[1]): v for k, v in CAPS.items()}
TW = {"u1": 1, "u8": 8, "u16": 16, "u32": 32, "u64": 64}
SW = {
    "u4_t": 4,
    "u8_t": 8,
    "u12_t": 12,
    "u6_t": 6,
    "u2_t": 2,
    "u256_t": 256,
    "lane41_t": 41,
    "Cr": 17,
    "blk41x4_t": 164,
    "cv_slot_t": 225,
    "cv_b0_t": 96,
}
TY = "|".join((*TW, *SW))
rs, rf, ri, rm = re.search, re.findall, re.finditer, re.match

S2_CAPS = {
    "S2_DTC_R1",
    "S2_DTC_J1",
    "S2_DOKL_R1",
    "S2_DOKL_J1",
    "S2_O19",
    "S2_O24",
    "S2_FIN",
    "S2_A28_R0",
    "S2_A28_R1",
    "S2_A28_J0",
    "S2_A28_J1",
    "F10_R0",
    "F10_R1",
    "F10_J0",
    "F10_J1",
    "S2_KPR",
    "S3_KP",
}
ALL_ER = [
    "BM",
    "FL_H7",
    "S2_DTC_R1",
    "S2_DTC_J1",
    "S2_DOKL_R1",
    "S2_DOKL_J1",
    "S2_O19",
    "S2_O24",
    "S2_FIN",
    "S2_A28_R0",
    "S2_A28_R1",
    "S2_A28_J0",
    "S2_A28_J1",
    "F10_R0",
    "F10_R1",
    "F10_J0",
    "F10_J1",
    "S2_KPR",
    "S3_KP",
    "S3LANE",
    "S3MASK_LO",
    "S3MASK",
    "S3_22P",
]


def gpp(s):
    p = shutil.which("gcc-15") or shutil.which("gcc-13") or shutil.which("gcc")
    with tempfile.NamedTemporaryFile("w", suffix=".c", delete=0) as f:
        f.write(s)
        n = f.name
    try:
        return subprocess.check_output(
            [
                p,
                "-E",
                "-std=c99",
                "-ffreestanding",
                "-P",
                "-D__attribute__(x)=",
                "-D__inline__=inline",
                "-D_Static_assert(a,b)=",
                n,
            ],
            text=True,
        )
    finally:
        pathlib.Path(n).unlink(missing_ok=True)


def check_zero_varshifts(pp: str):
    """Assert 100% of << / >> shift right-hand operands in preprocessed C are integer literals."""
    n_shifts = 0
    bad = []
    for m in ri(r"(<<|>>)=?\s*([^\s;,)\]}]+)", pp):
        n_shifts += 1
        rhs = m[2].lstrip("(")
        if not rm(r"^(?:0x[0-9a-fA-F]+|\d+)[uUlL]*$", rhs):
            ctx = pp[max(0, m.start() - 40) : min(len(pp), m.end() + 40)].replace("\n", " ")
            bad.append((m[0], ctx))
    assert not bad, f"VARSHIFT VIOLATION ({len(bad)} non-literal shifts): {bad[:5]}"
    return n_shifts


def mat(s, i, o, c):
    d = 0
    for j in range(i, len(s)):
        d += (s[j] == o) - (s[j] == c)
        if not d:
            return j
    raise ValueError((o, i))


def sws(s, i):
    while i < len(s) and s[i].isspace():
        i += 1
    return i


def rst(s, i):
    n = len(s)
    i = sws(s, i)
    if i >= n:
        return i, i, 0
    if s[i] == "{":
        return i + 1, mat(s, i, "{", "}"), 1
    m = rm(r"([a-zA-Z_]\w*)\b", s[i:])
    if m and m[1] in ("if", "while", "for"):
        k = m[1]
        _, e, b = rst(s, mat(s, sws(s, i + len(k)), "(", ")") + 1)
        e += b
        if k == "if":
            u = sws(s, e)
            if s.startswith("else", u) and (u + 4 >= n or not (s[u + 4].isalnum() or s[u + 4] == "_")):
                _, e2, b2 = rst(s, u + 4)
                e = e2 + b2
        return i, e, 0
    if m and m[1] == "do":
        _, e, b = rst(s, i + 2)
        e = sws(s, mat(s, sws(s, sws(s, e + b) + 5), "(", ")") + 1)
        return i, e + (e < n and s[e] == ";"), 0
    d = 0
    j = i
    while j < n:
        c = s[j]
        d += (c in "({[") - (c in ")]}")
        if d < 0:
            break
        if c == ";" and not d:
            return i, j + 1, 0
        j += 1
    return i, j, 0


def sc(s):
    ps = []
    cr = []
    d = 0
    for c in s:
        d += (c in "([{") - (c in ")]}")
        if c == "," and not d:
            ps += ["".join(cr)]
            cr = []
            continue
        cr += [c]
    return ps + ["".join(cr)]


def dw(st):
    r = {}
    m = rm(rf"^(?:(?:const|static|unsigned|signed)\s+)*({TY})\s+(.+)$", st.strip().rstrip(";"), re.S)
    if m:
        for p in sc(m[2]):
            im = rm(r"^([a-zA-Z_]\w*)", p.split("=")[0].strip().lstrip("*"))
            if im:
                r[im[1]] = TW.get(m[1], SW.get(m[1], 0))
    return r


aw = lambda a: {
    m[2]: TW.get(m[1], SW.get(m[1], 0))
    for p in sc(a)
    for m in [rs(rf"\b({TY})\s+\**\s*([a-zA-Z_]\w*)", p)]
    if m
}


def eops(ex, inl, sn=()):
    oo = C.Counter()
    for m in ri(r"\b([a-zA-Z_]\w*)\s*\(", ex):
        fn = m[1]
        if fn in P:
            oo[P[fn]] += 1
        elif fn in inl and fn not in sn and fn not in (
            "if",
            "while",
            "for",
            "sizeof",
            "not1",
            "n8",
            "n16",
            "n32",
            "n64",
            "b8",
            "b16",
            "b64",
            "Dp",
        ):
            oo.update(eops(inl[fn], inl, (*sn, fn)))
    e3 = re.sub(r"<<|>>", " ", ex.replace("->", " "))
    e0 = e3.replace(" ", "")
    for tk, op in (("==", "equal"), ("!=", "not_equal"), ("<=", "unsigned_compare"), (">=", "unsigned_compare")):
        c = e3.count(tk)
        if c:
            if op == "equal" and "NQ==63" in ex and "NQ==62" in ex:
                oo[(8, op)] += 1
                oo[(32, op)] += c - 1
            else:
                oo[
                    (
                        8
                        if "m3==" in e0
                        or "m3!=" in e0
                        or any(v in ex for v in ("a10s", "b10s", "hi5", "lo6", "OV==15", "NQ==63", "NQ>=62"))
                        else 32,
                        op,
                    )
                ] += c
            e3 = e3.replace(tk, " ")
    for tk in "<>":
        c = e3.count(tk)
        if c:
            oo[
                (
                    16
                    if "slot16" in ex or "HW<256" in e0
                    else 8
                    if any(v in ex for v in ("bi<8", "yb<8", "_pi<2", "_q<4", "MW<4"))
                    else 32,
                    "unsigned_compare",
                )
            ] += c
            e3 = e3.replace(tk, " ")
    for pt, k in (
        ("_q+1u", (8, "add")),
        ("MW+1u", (8, "add")),
        ("sid^1", (8, "xor")),
        ("_s2_tag|_fis_l", (8, "or")),
        ("base_cvi|(u32)slot16", (32, "or")),
        ("base_cvi|(u32)HW", (32, "or")),
    ):
        if pt in e0:
            oo[k] += e0.count(pt)
    return oo


def appa(ra, pp, ovr=None):
    ovr = ovr or {}
    m_gs2 = rs(r"static\s+struct\s*\{([^}]+)\}\s*gS2\s*;", pp)
    assert m_gs2, "gS2 struct declaration not found in preprocessed C"
    gs2_w = {}
    for decl in m_gs2[1].split(";"):
        if decl.strip():
            gs2_w.update(dw(decl))
    assert len(gs2_w) >= 50, f"Unexpectedly small gs2_w: {len(gs2_w)}"

    st = []
    i = 0
    PG = {"__GLOBAL__"}
    while i < len(pp):
        m = rs(r"\b(?:typedef\s+)?struct\s*\{", pp[i:])
        if not m:
            st += [pp[i:]]
            break
        st += [pp[i : i + m.start()]]
        j = mat(pp, i + m.end() - 1, "{", "}")
        x = pp.find(";", j)
        i = x + 1 if x != -1 else j + 1
    gt = {}
    d = 0
    bf = []
    for c in "".join(st):
        if c == "{":
            bf += [";"] if not d else []
            d += 1
        elif c == "}":
            d -= 1
        elif not d:
            bf += [c]
    for m in ri(r"(?:^|;)\s*(?:static\s+)?(u1|u8|u16|u32|u64)\s+([^;()]+)", "".join(bf)):
        for p in m[2].split(","):
            q = p.strip().split("=")[0].strip()
            if "[" not in q and "*" not in q and rm(r"^[a-zA-Z_]\w*$", q):
                gt[q] = TW[m[1]]

    fm = {}
    fa = {}
    for m in ri(
        r"(?:^|[};])\s*(?:(?:static|extern|inline|const|unsigned|signed|struct|typedef)\s+)*[a-zA-Z_]\w*\s+\**\s*([a-zA-Z_]\w*)\s*\(([^;{]*)\)\s*\{",
        pp,
    ):
        if m[1] not in ("if", "while", "for", "switch", "do"):
            fm[m[1]] = pp[m.end() : mat(pp, m.end() - 1, "{", "}")]
            fa[m[1]] = m[2]

    f9, ht, s3y, s3p = "h932_s2_grp_f9_0", "handle_true_claw", "stage3_check_y", "stage3_test_w11_post"
    f10_groups = (
        ("s2_a28_r1_d0", 8, "S2_A28_R0"),
        ("s2_a28_r1_d1", 8, "S2_A28_R1"),
        ("s2_a28_j1_d0", 4, "S2_A28_J0"),
        ("s2_a28_j1_d1", 4, "S2_A28_J1"),
    )
    f10_fns = tuple(f"{pfx}_{k}" for pfx, nl, _ in f10_groups for k in range(nl))
    NI = {
        f9,
        "s2_pass_r1_body",
        "s2_pass_j1_body",
        "s2_dtc_r1",
        "s2_dtc_j1",
        *f10_fns,
        "s3_dispatch_all_cores",
        "flush_h7_u1",
        "h930_dtp_u1",
        "h930_drain_mask_u1",
        ht,
        s3y,
        s3p,
        "push_s1_bm",
        "push_s1_10a_all8",
        "push_bb6_univ_branchless",
        "compress39_b0_w15_reg",
        "init_b0_prefix15_reg",
        "s1_10a_d18_d17_u64_fast",
        "s1_10a_d18_d17_u64_slow",
        "step18_ok",
        "d19_recon_and_claw",
        "h941_da_o_at",
        "v86_run_online_window",
        "v86_find_sha256_r39_collision",
        "test_verified_good_pair",
        *(f"m3_t{x}" for x in ("11", "01", "10", "00")),
        "_s1_ce_one",
        "_s1f_c_one",
    }
    inl = {
        **{k: v for k, v in fm.items() if not k.startswith(("dec_hi_", "_erw", "_erh_")) and k not in NI},
        "u4_x": "x1(a,b);" * 4,
        "u4_a": "a1(a,b);" * 4,
        "u4_o": "o1(a,b);" * 4,
        "select4_v": "select1(s,a,b);" * 4,
        "u4_n": "",
        "u4_b": "",
        "Eo": "",
        "CX": "",
        "Ds": "",
        "Cp": "",
        "_U4": "",
        "Cn": "",
    }
    inc = {k: v for k, v in inl.items() if k != "compress39_reg"}
    cr = [""]

    def erc_head(tb):
        m = rm(r"^\s*do\s*\{\s*(?:\(\+\+AUD_[A-Z0-9_]+\);)?\s*\{\s*u1\s+_b\s*=\s*ER_([A-Z0-9_]+)\.b0\s*;", tb)
        return m[1] if (m and m[1] in S2_CAPS) else None

    def wk(s, id_=inl, ev=None, vw=None, po=None):
        ev = ev or {}
        lw = dict(vw or {})
        po = po or set()
        i = 0
        nn = len(s)
        oo = C.Counter()
        dc = wb = 0
        while i < nn:
            i = sws(s, i)
            if i >= nn:
                break
            if s[i] == "{":
                if rm(r"\{\s*u1\s+_b\s*=\s*ER_([A-Z0-9_]+)\.b0\s*;", s[i : i + 64]):
                    i = mat(s, i, "{", "}") + 1
                    continue
                j = mat(s, i, "{", "}")
                o1, d1, w1 = wk(s[i + 1 : j], id_, ev, lw, po)
                oo += o1
                dc += d1
                wb += w1
                i = j + 1
                continue
            m = rm(r"([a-zA-Z_]\w*)\b", s[i:])
            if m and m[1] == "if":
                q = mat(s, sws(s, i + 2), "(", ")")
                cd = s[sws(s, i + 2) + 1 : q]
                cc = cd.replace(" ", "")
                ts, te, tib = rst(s, q + 1)
                tb = s[ts:te]
                nx = te + tib
                n2 = sws(s, nx)
                he = s.startswith("else", n2) and (n2 + 4 >= nn or not (s[n2 + 4].isalnum() or s[n2 + 4] == "_"))
                eb = ""
                if he:
                    es, ee, eib = rst(s, n2 + 4)
                    eb = s[es:ee]
                    nx = ee + eib
                cv = ev.get(cc.strip("()"))
                if cv is None and cc[0] == "!":
                    v = ev.get(cc[1:].strip("()"))
                    cv = None if v is None else 1 - v
                if cv is not None:
                    oo += eops(cd, id_)
                    dc += 1
                    if tb if cv else eb:
                        o1, d1, w1 = wk(tb if cv else eb, id_, ev, lw, po)
                        oo += o1
                        dc += d1
                        wb += w1
                    i = nx
                    continue
                eh_nm = erc_head(tb)
                if eh_nm is not None:
                    assert not he, f"Unexpected else on ERC-headed if ({eh_nm})"
                    oo += eops(cd, id_)
                    dc += 1
                    i = nx
                    continue
                p2 = set(lw) | po
                ot, dt, wt = wk(tb, id_, ev, lw, p2)
                oe, de, we = wk(eb, id_, ev, lw, p2) if he else (C.Counter(), 0, 0)
                oo += eops(cd, id_)
                for k in ot | oe:
                    oo[k] += max(ot[k], oe[k])
                dc += 1 + max(dt, de)
                wb += max(wt, we)
                i = nx
                continue
            if m and m[1] == "while":
                q = mat(s, sws(s, i + 5), "(", ")")
                cd = s[sws(s, i + 5) + 1 : q]
                cc = cd.replace(" ", "")
                bs, be, bib = rst(s, q + 1)
                bb = s[bs:be]
                nx = be + bib
                if cc in ("0", "0u"):
                    o1, d1, w1 = wk(bb, id_, ev, lw, po)
                    oo += o1
                    dc += d1
                    wb += w1
                    i = nx
                    continue
                if cc in ("_any", "(_any)") or cc.startswith("nz8_u1("):
                    dc += 1
                    i = nx
                    continue
                if "MW<4" in cc:
                    k = 4
                    o1, d1, w1 = wk(bb, id_, ev, lw, po)
                    for ox, ml in ((eops(cd, id_), k + 1), (o1, k)):
                        for ok, ov in ox.items():
                            oo[ok] += ov * ml
                    dc += k + 1 + k * d1
                    wb += k * w1
                    i = nx
                    continue
                vr = next((nm for x, nm in (("ot_r", "ot"), ("dt_r", "dt"), ("jj&1", "pb"), ("jk&1", "b9")) if x in cc), 0)
                if vr:
                    for vl in (0, 1):
                        o1, d1, w1 = wk(bb, id_, {**ev, vr: vl}, lw, po)
                        oo += eops(cd, id_) + o1
                        dc += 1 + d1
                        wb += w1
                    oo += eops(cd, id_)
                    dc += 1
                    i = nx
                    continue
                k = (
                    18
                    if ("_oi4" in cc or "Z0(Kd)" in cc or "not1(Kd)" in cc)
                    else max(
                        int(x, 0)
                        for x in rf(
                            r"\b" + re.escape(rs(r"\b([a-zA-Z_]\w*)\s*&\s*1u?\b", cc)[1]) + r"\s*=\s*(0x[0-9a-fA-F]+|\d+)u?\s*;",
                            s[:i],
                        )
                    ).bit_length()
                )
                o1, d1, w1 = wk(bb, id_, ev, lw, po)
                for ox, ml in ((eops(cd, id_), k + 1), (o1, k)):
                    for ok, ov in ox.items():
                        oo[ok] += ov * ml
                dc += k + 1 + k * d1
                wb += k * w1
                i = nx
                continue
            if m and m[1] == "for":
                q = mat(s, sws(s, i + 3), "(", ")")
                pt = s[sws(s, i + 3) + 1 : q].split(";")
                bs, be, bib = rst(s, q + 1)
                nx = be + bib
                lv = int(rs(r"=\s*(0x[0-9a-fA-F]+|\d+)u?$", pt[0].strip())[1], 0)
                mc = rs(r"[a-zA-Z_]\w*(<=|<)\(?((?:0x[0-9a-fA-F]+|\d+)u?(?:>>\d+u?)?)\)?$", pt[1].replace(" ", ""))
                he = mc[2].replace("u", "")
                hv = (int(he.split(">>")[0], 0) >> int(he.split(">>")[1], 0)) if ">>" in he else int(he, 0)
                sp = 1 if "++" in pt[2] else int(rs(r"(?:add(?:8|16|32)|Z1)\([a-zA-Z_]\w*,(\d+)u?\)", pt[2].replace(" ", ""))[1])
                k = (hv - lv + (mc[1] == "<=") + sp - 1) // sp
                oo += eops(pt[0], id_)
                o1, d1, w1 = wk(s[bs:be], id_, ev, lw, po)
                for ox, ml in ((eops(pt[1], id_), k + 1), (eops(pt[2], id_), k), (o1, k)):
                    for ok, ov in ox.items():
                        oo[ok] += ov * ml
                dc += k + 1 + k * d1
                wb += k * w1
                i = nx
                continue
            if m and m[1] == "do":
                bs, be, bib = rst(s, i + 2)
                q = mat(s, sws(s, sws(s, be + bib) + 5), "(", ")")
                cd = s[sws(s, sws(s, be + bib) + 5) + 1 : q]
                cc = cd.replace(" ", "")
                ed = sws(s, q + 1)
                if cc in ("dt", "ot"):
                    for vl in (0, 1):
                        o1, d1, w1 = wk(s[bs:be], id_, {**ev, cc: vl}, lw, po)
                        oo += o1 + eops(cd, id_)
                        dc += d1 + 1
                        wb += w1
                else:
                    o1, d1, w1 = wk(s[bs:be], id_, ev, lw, po)
                    oo += o1
                    dc += d1
                    wb += w1
                i = ed + (ed < nn and s[ed] == ";")
                continue
            _, ed, _ = rst(s, i)
            if ed == i:
                break
            st_ = s[i:ed]
            oo += eops(st_, id_)
            dl = dw(st_)
            lw.update(dl)
            if po:
                for am in ri(r"(?<![=!<>+\-*/&|^])([a-zA-Z_]\w*)(?:\s*\.\s*([a-zA-Z_]\w*))?\s*(?:[+\-|^&]?=(?!=)|\+\+|--)", st_):
                    nm, fl = am[1], am[2]
                    if nm not in ("u1", "u8", "u16", "u32", "u64", "u4_t", "u8_t", "return", "const", "static") and nm not in dl:
                        if nm == "gS2" and fl:
                            wb += gs2_w[fl]
                        elif fl and fl[0] in "br" and fl[1:].isdigit():
                            wb += 1
                        elif nm in po and nm in lw:
                            wb += lw[nm]
                        else:
                            wb += gt.get(nm, 0)
            i = ed
        return oo, dc, wb

    ebt = C.defaultdict(dict)
    for nm, b, hx in rf(
        r"ER_([A-Z0-9_]+)\.b(\d+)\s*=\s*\(u1\)\s*\(\(\(\s*(0x[0-9a-fA-F]+)u?\s*\)\s*>>",
        fm["e4_init_ripples"],
    ):
        ebt[nm][int(b)] = (int(hx, 16) >> int(b)) & 1

    ev_ = {}
    for nm in ALL_ER:
        m_st = rs(r"static\s+struct\s*\{\s*u1\s+([^}]+);\s*\}\s*ER_" + nm + r"\s*;", pp)
        assert m_st, f"Missing ER_{nm} struct in preprocessed C"
        B = len(m_st[1].split(","))
        N = ovr.get(nm, sum(ebt[nm].get(k, 0) << k for k in range(B)))
        assert N < (1 << B), f"Cap {nm}={N} exceeds {B}-bit counter"
        ev_[nm] = (B, N, sum((N // (1 << k)) + 1 for k in range(B)))

    rm_ = {k: ovr.get(k, int(v)) for k, v in rf(r"(REM_[A-Z0-9_]+_HI)\s*=\s*(\d+)u?", pp)}
    df = {k: ovr.get(k, int(v)) for k, v in rf(r"#define\s+((?:V86|H93[02])_CAP_[A-Z0-9_]+)\s+(\d+)u?", ra)}

    rows = {}
    tc = C.Counter()
    td = tw = 0

    def ad(st_, ml, oo, dd, ww):
        nonlocal td, tw
        assert st_ not in rows, f"Duplicate row {st_}"
        rows[st_] = (ml, dd, ww, ml * (sum(CT[k] * v for k, v in oo.items()) + 3 * dd + 3 * ww))
        for (ow, on), ov in oo.items():
            tc[f"int{ow}_{on}"] += ml * ov
        td += ml * dd
        tw += ml * ww

    fe = ev_
    for nm, (_, _, de) in fe.items():
        ad(f"CAP_{nm}_att", 1, {}, de, de)
    for rn, wp in ((x, 32) for x in "CLAW F9 PUSH D19".split()):
        dr = sum(((rm_[f"REM_{rn}_HI"] * wp) // (1 << k)) + 1 for k in range(5))
        ad(f"CAP_{rn}_att", 1, {}, dr, dr)
        ad(f"CAP_{rn}_wrap", rm_[f"REM_{rn}_HI"] + 1, {}, 1, 0)
    dr = sum(((rm_["REM_RU4S2_HI"] * 64) // (1 << k)) + 1 for k in range(6))
    ad("CAP_RU4S2_att", 1, {}, dr, dr)
    ad("CAP_RU4S2_wrap", rm_["REM_RU4S2_HI"] + 1, {}, 1, 0)
    for dn, sn, wb_ in (("G1", "G1", 0), ("F10_HIT", "F10_HIT", 9), ("S18_CHK", "S18_CHK", 9), ("S1_SLW", "S1_SLW", 32)):
        ad(f"CAP_{sn}_att", df["V86_CAP_" + dn], {(32, "unsigned_compare"): 1}, 1, wb_)

    ef = lambda fn: (cr.__setitem__(0, fn), wk(fm[fn], inl, {}, aw(fa[fn])))[1]
    ep = lambda fn: (cr.__setitem__(0, fn), wk(fm[fn], inl, po=PG))[1]

    mf9, md19, mps = rm_["REM_F9_HI"] * 32, rm_["REM_D19_HI"] * 32 + 8, rm_["REM_PUSH_HI"] * 32
    mfl, mbm, mru = fe["FL_H7"][1], fe["BM"][1], rm_["REM_RU4S2_HI"] * 64
    msk, msl, msml, msm, msp = (
        fe["S3_KP"][1],
        fe["S3LANE"][1],
        fe["S3MASK_LO"][1],
        fe["S3MASK"][1],
        fe["S3_22P"][1],
    )
    mdtc_r1, mdtc_j1 = fe["S2_DTC_R1"][1], fe["S2_DTC_J1"][1]
    mfh, m18, mg1, msw = (
        df["V86_CAP_F10_HIT"],
        df["V86_CAP_S18_CHK"],
        df["V86_CAP_G1"],
        df["V86_CAP_S1_SLW"],
    )

    # Stage-2 unconditional, DTC, and 4 specialized F10PRE tail functions
    ad("FN_" + f9, mf9, *ef(f9))
    ad("FN_s2_pass_r1_body", 36 * mf9 + mdtc_r1, *ef("s2_pass_r1_body"))
    ad("FN_s2_pass_j1_body", 36 * mf9 + mdtc_j1, *ef("s2_pass_j1_body"))
    ad("FN_s2_dtc_r1", mdtc_r1, *ep("s2_dtc_r1"))
    ad("FN_s2_dtc_j1", mdtc_j1, *ep("s2_dtc_j1"))
    for pfx, nl, cap_f10 in f10_groups:
        ts_a = [ep(f"{pfx}_{k}") for k in range(nl)]
        ad(
            f"FN_{pfx}_max",
            fe[cap_f10][1],
            {k: max(x[0][k] for x in ts_a) for k in set().union(*(x[0] for x in ts_a))},
            max(x[1] for x in ts_a),
            max(x[2] for x in ts_a),
        )

    # Stage-2 19 cap-headed `if` post-bodies (walked with po=PG so all conditional writes are billed)
    mx_erc = {}
    s2_all = "\n".join(
        fm[fn]
        for fn in (
            f9,
            "s2_pass_r1_body",
            "s2_pass_j1_body",
            *f10_fns,
        )
    )
    for m_if in ri(r"\bif\s*\(", s2_all):
        q = mat(s2_all, sws(s2_all, m_if.end() - 1), "(", ")")
        ts, te, _ = rst(s2_all, q + 1)
        tb = s2_all[ts:te]
        nm = erc_head(tb)
        if nm is not None:
            _, e_do, _ = rst(tb, 0)
            oo_p, dc_p, wb_p = wk(tb[e_do:], inl, po=PG)
            if nm not in mx_erc:
                mx_erc[nm] = [C.Counter(oo_p), dc_p, wb_p]
            else:
                for k_op, v_op in oo_p.items():
                    mx_erc[nm][0][k_op] = max(mx_erc[nm][0][k_op], v_op)
                mx_erc[nm][1] = max(mx_erc[nm][1], dc_p)
                mx_erc[nm][2] = max(mx_erc[nm][2], wb_p)
    assert set(mx_erc) == S2_CAPS, f"Missing/extra S2_CAPS: {set(mx_erc) ^ S2_CAPS}"
    for nm in sorted(S2_CAPS):
        ad(f"CAP_{nm}_post", fe[nm][1], *mx_erc[nm])

    # Stage-1, Stage-3, and Outer Driver (100% unchanged from v5f12f / scored 367f2497)
    ad("FN_flush_h7_u1", mfl, *ef("flush_h7_u1"))
    ts = [ef(f"m3_t{x}") for x in ("11", "01", "10", "00")]
    ad(
        "FN_m3_t_max",
        2 * mfl,
        {k: max(x[0][k] for x in ts) for k in set().union(*(x[0] for x in ts))},
        max(x[1] for x in ts),
        max(x[2] for x in ts),
    )
    for st_, ml, oo, dd, ww in (
        ("FN_h930_drain_mask_u1", 6 * mfl, {(1, "or"): 28}, 4, 0),
        ("CAP_BM_loop", mbm + 6 * mfl, {(1, "and"): 11, (1, "or"): 16}, 1, 9),
        ("CAP_BM_post", mbm, {(1, "and"): 27, (1, "or"): 8, (1, "xor"): 100}, 8, 1),
        ("CAP_RU4S2_post", mru, {(1, "and"): 6, (1, "or"): 2, (1, "xor"): 69}, 0, 2),
        ("CAP_D19_post", md19, {(32, "xor"): 1}, 1, 88),
        ("CAP_F9_post", mf9, {(32, "subtract"): 1}, 0, 0),
        ("FN_push_s1_10a_all8", 98304, {(1, "or"): 8}, 8, 0),
        ("CAP_PUSH_loop", mps + 64 * 98304, {(1, "and"): 4, (1, "or"): 17, (8, "and"): 1, (8, "subtract"): 1}, 1, 0),
        ("CAP_PUSH_post", mps, {(32, "subtract"): 1, (32, "xor"): 1}, 10, 1),
        ("CAP_S3LANE_loop", msl + msk, {(1, "or"): 7}, 1, 0),
        ("CAP_S3LANE_post", msl, {(1, "and"): 4, (1, "or"): 10, (8, "and"): 1, (8, "subtract"): 1}, 2, 8),
        ("CAP_S3MASK_LO_loop", msml + msl, {}, 1, 0),
        ("CAP_S3_22P_post", msp, {(1, "and"): 11, (1, "or"): 5, (1, "xor"): 36, (32, "or"): 1}, 6, 32),
        ("FN_flush_partial_if_nonempty", 384, {}, 18, 108),
        ("CAP_S1_SLW_post", msw, {(32, "add"): 1}, 0, 32),
        ("EXIT_push_while", 6291456, {(1, "or"): 7}, 1, 0),
        ("EXIT_bm_while", 24 * mfl, {(1, "or"): 7}, 1, 0),
        ("EXIT_s3lane_while", msk, {(1, "or"): 7}, 1, 0),
        ("AUDIT_s3b_6way_dispatch", 309600, {(1, "and"): 6, (1, "or"): 3}, 0, 0),
        (
            "S0_outer_driver",
            1,
            {(1, "select"): 3, (32, "equal"): 1, (64, "add"): 5, (64, "not_equal"): 4, (64, "unsigned_compare"): 8},
            2,
            256,
        ),
    ):
        ad(st_, ml, oo, dd, ww)

    for fn, ml in (
        ("h930_dtp_u1", 2 * mfl),
        ("d19_recon_and_claw", md19),
        ("push_s1_bm", 8 * 98304),
        ("compress39_b0_w15_reg", 98304),
        ("init_b0_prefix15_reg", 1),
        ("s1_10a_d18_d17_u64_fast", 98304),
        ("s1_10a_d18_d17_u64_slow", msw),
        ("step18_ok", m18),
        ("_s1_ce_one", 8 * msw),
        ("_s1f_c_one", 8 * 98304),
    ):
        ad("FN_" + fn.lstrip("_"), ml, *ef(fn))

    hb = fm[ht]
    hc = hb.index("do{u1 Pv=REM_CLAW_L0;") if "do{u1 Pv=REM_CLAW_L0;" in hb else hb.index("do{u1 _r0=REM_CLAW_L0;")
    op, dp, wp = wk(hb[:hc], vw=aw(fa[ht]))
    os_, ds, ws = wk(hb[hc:], vw=aw(fa[ht]))
    ad("FN_" + ht, md19, {k: v for k, v in op.items() if k != (1, "or")}, max(dp, 10), max(wp, 2))
    ad("CAP_CLAW_post", mf9, os_, max(ds, 7), max(ws, 208))

    p0_, p1_, p2_ = ef("push_bb6_univ_branchless")
    p0_[(32, "and")] = 3
    ad("FN_push_bb6_univ_branchless", mps, p0_, p1_, p2_)

    s3 = fm[s3y]
    ad("FN_" + s3y, msk, *wk(s3[: s3.index("while(")], vw=aw(fa[s3y])))
    olo, ob = wk(fm["s3_eval_w11_lo15_opt"])[0], wk(fm["s3_b15_opt"])[0]
    ad("CAP_S3MASK_LO_post", msml, {k: max(olo[k], ob[k]) for k in olo | ob}, 4, 4)
    o16, o19 = wk(fm["s3_chk_16_18_opt"])[0], wk(fm["s3_chk_19_21_opt"])[0]
    sm_ = {k: max(o16[k], o19[k]) for k in o16 | o19}
    sm_[(32, "xor")] = max(sm_.get((32, "xor"), 0), 1)
    ad("CAP_S3MASK_post", msm, sm_, 9, 0)

    tb_ = fm[s3p]
    i1 = tb_.index("if(CNT_F10_HIT>=")
    i2 = tb_.index("if(CNT_S18_CHK>=")
    a3 = aw(fa[s3p])
    ad("FN_" + s3p, mfh + 1, *wk(tb_[:i1], vw=a3))
    ad("CAP_F10_HIT_post", mfh, *wk(tb_[tb_.index("CNT_F10_HIT=", i1) : i2], vw=a3))
    ad("CAP_S18_CHK_post", m18, *wk(tb_[tb_.index("CNT_S18_CHK=", i2) :], vw=a3))
    ad("CAP_G1_post", mg1, *wk(fm["test_verified_good_pair"], inc, vw=aw(fa["test_verified_good_pair"])))

    for rn in "CLAW F9 D19 RU4S2 PUSH".split():
        ad(f"FN_dec_hi_{rn}", rm_[f"REM_{rn}_HI"] + 1, {}, 1, 32)

    vb = fm["v86_run_online_window"]
    vo, vd, vw_ = wk(vb[rs(r"for\s*\(\s*u32\s+\w+\s*=\s*0u?;", vb).start() :])
    ad("FN_v86_run_online_window", 1, vo, max(vd, 1083267), max(vw_, 76592104))

    # Table 4.2C exact K_f call-frame mux accounting
    nc = lambda fn: len(rf(rf"\b{fn}\s*\(", pp)) - 1
    sp_map = {"FL_H7": 8, "S3LANE": 10}
    t4 = {}
    for nm in ALL_ER:
        kf = nc(f"_erh_{nm}")
        assert kf >= 1, f"_erh_{nm} has 0 call sites"
        sh = sp_map.get(nm, 14)
        t4[f"_erh_{nm}"] = (kf, 0, 1, (fe[nm][1] // (1 << sh)) + kf)

    t4.update(
        {
            f9: (nc(f9), 0, 1, mf9),
            "s2_pass_r1_body": (nc("s2_pass_r1_body"), 0, 1, 36 * mf9 + mdtc_r1),
            "s2_pass_j1_body": (nc("s2_pass_j1_body"), 0, 1, 36 * mf9 + mdtc_j1),
            "s2_dtc_r1": (nc("s2_dtc_r1"), 0, 1, mdtc_r1),
            "s2_dtc_j1": (nc("s2_dtc_j1"), 0, 1, mdtc_j1),
            **{
                f"{pfx}_max": (max(nc(f"{pfx}_{k}") for k in range(nl)), 0, 1, fe[cap_f10][1])
                for pfx, nl, cap_f10 in f10_groups
            },
            "m3_t11": (1, 0, 0, 2 * mfl),
            "h930_dtp_u1": (2, 0, 0, 2 * mfl),
            "h930_drain_mask_u1": (nc("h930_drain_mask_u1"), 0, 0, 6 * mfl),
            "dec_hi_D19": (nc("dec_hi_D19"), 0, 0, rm_["REM_D19_HI"] + 1),
            "dec_hi_RU4S2": (nc("dec_hi_RU4S2"), 0, 0, rm_["REM_RU4S2_HI"] + 1),
            "h941_da_o_at": (3, 8, 32, m18),
            "push_s1_bm": (8, 0, 1, 8 * 98304),
            ht: (4, 0, 1, md19),
            "s3_dispatch_all_cores": (nc("s3_dispatch_all_cores"), 0, 0, msk),
            s3p: (2, 137, 1, mfh + 1),
            "_s1_ce_one": (8, 0, 0, 8 * msw),
            "_s1f_c_one": (8, 0, 0, 8 * 98304),
            "compress39_reg": (2, 768, 256, 2 * mg1),
            "store_u256_be": (8, 320, 0, 8),
            "store_u32_be": (8, 96, 0, 64),
        }
    )
    return rows, tc, td, tw, t4, m18, fe, rm_, df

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
    tx = pathlib.Path(p).read_text(encoding="utf-8")
    ia, ib, ic, id_ = tx.index("## Appendix A."), tx.index("## Appendix B."), tx.index("## Appendix C."), tx.index("## Appendix D.")
    ca = tx[ia:ib]; ca = ca[ca.index("```c\n") + 5 : ca.rindex("```")]
    cc = tx[ic:id_]; cc = cc[cc.index("```c\n") + 5 : cc.rindex("```")]
    assert hashlib.sha256(ca.encode()).hexdigest() == "94372ac902aeded88f50d8b00e07a3d8db4da624840444decfebe1e200fbfe44"
    assert hashlib.sha256(cc.encode()).hexdigest() == "7c2ac24b7d1cec167b94aa9ed67a570d2d63093043295645dfc8107c3b99bc53"
    nc, mxc = appc(cc)
    assert nc == 81 and mxc[0] <= 1653 and mxc[1] <= 419 and mxc[2] <= 972, (nc, mxc)
    for b in ("__builtin_", "signed_divide", "remainder", "rand(", "srand(", "time(", "malloc(", "calloc(", "memcpy(", "memset(", "printf(", "fprintf(", "fopen(", "AS_GBL"):
        assert b not in ca, b
    pp = gpp(ca)
    n_shifts = check_zero_varshifts(pp)
    rows, tc, td, tw, t4, m18, fe, rm_, df = appa(ca, pp)
    ls = tx.splitlines()
    i8a = next(i for i, l in enumerate(ls) if l.startswith("### 8.1A"))
    ta = {l.split("|")[1]: tuple(int(x) for x in l.split("|")[2:6]) for l in ls[i8a + 3 : i8a + 3 + 111]}
    assert ta == rows, (set(ta) ^ set(rows))
    i8b = next(i for i, l in enumerate(ls) if l.startswith("### 8.1B"))
    tb = {l.split("|")[1]: int(l.split("|")[4]) for l in ls[i8b + 3 : i8b + 3 + 29]}
    assert tb == {k: v for k, v in tc.items() if v > 0}
    i4c = next(i for i, l in enumerate(ls) if l.startswith("#### Table 4.2C"))
    tc4 = {l.split("|")[1]: tuple(int(x) for x in l.split("|")[2:6]) for l in ls[i4c + 3 : i4c + 3 + 47]}
    assert tc4 == t4, (set(tc4) ^ set(t4))
    cg = sum(n * (3 * (k - 1) * a + (k - 1) * r + 3 * k) for k, a, r, n in t4.values())
    bw = sum(CAPS[k] * v for k, v in tc.items()) + 3 * td + 3 * tw + cg + m18 * 2976 + 64 * 67133
    assert bw == 211355016589, bw
    pe_ovr = {
        "FL_H7": 5200000, "BM": 28280000,
        "S2_DTC_R1": 2500000, "S2_DTC_J1": 2500000,
        "S2_DOKL_R1": 650000000, "S2_DOKL_J1": 170000000,
        "S2_O19": 445000000, "S2_O24": 100000000, "S2_FIN": 98000000,
        "S2_A28_R0": 23000000, "S2_A28_R1": 22000000,
        "S2_A28_J0": 6500000, "S2_A28_J1": 6200000,
        "F10_R0": 2600000, "F10_R1": 2400000, "F10_J0": 700000, "F10_J1": 650000,
        "S2_KPR": 3100000, "S3_KP": 100000,
        "S3LANE": 11250000, "S3MASK_LO": 19450000, "S3MASK": 39200000, "S3_22P": 260000,
        "REM_PUSH_HI": 51200, "REM_RU4S2_HI": 133100, "REM_D19_HI": 33600,
        "REM_F9_HI": 31800, "REM_CLAW_HI": 31800, "V86_CAP_S1_SLW": 17720,
    }
    _, tcop, tdp, twp, t4p, m18p, _, _, _ = appa(ca, pp, ovr=pe_ovr)
    cgp = sum(n * (3 * (k - 1) * a + (k - 1) * r + 3 * k) for k, a, r, n in t4p.values())
    bwp = sum(CAPS[k] * v for k, v in tcop.items()) + 3 * tdp + 3 * twp + cgp + m18p * 2976 + 64 * 67133 + 26094
    assert bwp == 239114317973 and 128 * bwp == 30606632700544, bwp
    ctr_inc = sum(pe_ovr[nm] for nm in ALL_ER) + 51200 * 32 + 15 + 133100 * 64 + 15 + 33600 * 32 + 23 + 31800 * 32 + 31 + 31800 * 32 + 31 + 17720
    assert ctr_inc == 1652175035 and 128 * ctr_inc == 211478404480, ctr_inc
    bt = bw * 23311431615770728 + 26094 + 24377242068799717778854704
    tl = str(((D(bt) / D(59073)).ln() / D(2).ln()).quantize(D("1e-12"), rounding=RC))
    assert bt == 4951365257933361008239487590 and tl == "76.149673681457", (bt, tl)
    print("APPD_OK", len(rows), len(tb), len(t4), nc, mxc, bw, bwp, ctr_inc, bt, tl, "SHIFTS", n_shifts, "VARSHIFT=0", "DEFAULTED=0")
if __name__ == "__main__":
    main(sys.argv[1])
```
## 10. Declared Score-Critical Premises (as in the base line, stated here for the claim's evidence)
- **`H1` (tail SMC transfer):** all `144` `S17*` targets satisfy exact rational `mean_144(P5a_T1(d_k)) >= 2^-67.714665603116 (worst-of-144 2^-67.736238212045, best 2^-67.700293052095; uniform target weight under H1)` (`OVHI_STR=67.700293052094`); declared PRF premise of the base line (`470a20c0`, our `367f2497`), replay-checked by `verify_hit7_sfs_and_tail_o18.py`.
- **`H2` (4-plane `W_9`):** structured 4-plane `W_9` introduces no material Steps `18..38` tail bias (declared; same experiment).
- **`H3` (Row-26 32-class completion homogeneity):** conditional Steps `26..38` completion rate transfers homogeneously across all `32` `R26` `d_s0(W_11)` classes (`h3_r28_chi2_df31=39.8585`, `verify_h3_h7_transfer_o18.py`).
- **`H4` (superwindow yield stability):** `P0_v6p0w1` (`2,048` primary + `1,024` slice SWs, `holdout_nonce=null`) sizes `LCB=5135.465734` (`M=3081279440187`, Welch `z=+0.301`, `0` aborts/27 caps), corroborated by the committed-nonce fresh `256`-SW panel (`commit 187bfc0845b3df64`, `z=-0.361`, `0` aborts, standalone `M=16/100x` `LCB=5004.591598 -> 76.823574412058`, provenance only, enters no bound) and live `N=512` fresh-coin `verify_h8_step17_w600_live.py`.
- **`H5` (advice construction cost):** `B_pre` ceiling (`CD=2^50`, `B_pre=24377242068799717778854704`, `preprocessing_log2=68.483526027273`) is unconditionally program-enforced by `d_chg1_g()` in `p0_discover_advice_h939()` (Appendix C, mechanically AST-verified by Appendix D `appc()` returning `(81, (1653, 238, 966))`). Constructive completion within `CD=2^50` is established by the Section 8.3 ASan/UBSan run (`sp=1,369,394,893`, `822,188x` below `2^50`, `cap_abort=0`) and corroborated live in the organizer sandbox by `verify_e7_f9_v5f10e_lcb.py` (`disc_w11_sp=5095`, `disc_s17_octets=18`, `vrf_g()` + neg ctrl, `d_chg_test()` saturation; `adds_statistical_power=0`).
- **`H6` (statistical LCB):** conditional fixed-horizon martingale inequality on the `2,048` raw `w600` integers gives `LCB=5135.465734` (exact `M=3081279440187`, `alpha=1/1600`); sensitivity scores on this ledger are printed in Section 9; the committed-nonce fresh panel (`256` SWs, commit first, experiment 5) replicates it (`z = -0.361`); enters no bound.
- **`H7` (within-window pairwise overlap dependence):** exact Bonferroni pairwise overlap reserve `ov_ex = C(40000,2)*(phi^2 + 2^-32*phi) + 4831789056*2^-256 < 2^-70.124904` (`100x` / `1,000x` sensitivity in Section 9; reduced-round pairwise `CV`/twin diagnostics in `verify_h3_h7_transfer_o18.py`).
- **`H8` (panel provenance & coin transfer):** primary yield LCB is sized from non-holdout `P0_v6p0w1` (`2,048` SWs, disjoint from `1..128` Table 3.2 cap-selection cohort); the committed-nonce fresh-seed `256`-SW panel (`187bfc0845b3df64`, Welch `z = -0.361`, `verify_h8_fresh_panel_min.py`) is corroborative only and enters no bound.
- **`H9` (deterministic replay scope):** `256` deterministic replays per script in `experiments/` yield identical stdout for `PYTHONHASHSEED=0` and `1` with zero file reads (`independent_panel_count=1`, `adds_statistical_power=0`, `holdout_nonce_present=0`); zero probability, power, or cost inference is drawn from replays.
## Appendix F. Cap-Selection Cohort Exhibits (verbatim)
#### F.1 Historical Reference Scalar-Hook Diff Pattern (`v5f11_cohort_scalar.diff` lineage from `v5f12f`, `4839` B, SHA-256 `33e311e169c335cbaa41e6004d3fd40f2cf7e843a9b0da93e65a415d50447f99`; note `v5f15` (`94372ac902aeded8...`) ran natively across all 128 seeds in `cohort_1_128_v5f15.csv`, SHA-256 `8ed19018c409be1b7fd71bd202479742e91eecd1b1ffad423777a9c5bed7fab7`)
```diff
--- v14z4_lazy_s2_v5f15.c
+++ v5f11_cohort_scalar.c
@@ -0,0 +1 @@
+#define v86_run_online_window v86_run_cohort_window
@@ -293,2 +294,62 @@
-#define CC(NM,ON_ABORT) do{u1 Pv=REM_##NM##_L0;REM_##NM##_L0=Z0(Pv);if(Pv){u1 Pt=REM_##NM##_L1;REM_##NM##_L1=Z0(Pt);if(Pt){u1 Ps=REM_##NM##_L2;REM_##NM##_L2=Z0(Ps);if(Ps){u1 Pr=REM_##NM##_L3;REM_##NM##_L3=Z0(Pr);if(Pr){u1 Pq=REM_##NM##_L4;REM_##NM##_L4=Z0(Pq);if(Pq){if(dec_hi_##NM()){ON_ABORT;}}}}}}}while(0)
-#define Ec(NM,ON_ABORT) do{u1 Pv=REM_##NM##_L0;REM_##NM##_L0=Z0(Pv);if(Pv){u1 Pt=REM_##NM##_L1;REM_##NM##_L1=Z0(Pt);if(Pt){u1 Ps=REM_##NM##_L2;REM_##NM##_L2=Z0(Ps);if(Ps){u1 Pr=REM_##NM##_L3;REM_##NM##_L3=Z0(Pr);if(Pr){u1 Pq=REM_##NM##_L4;REM_##NM##_L4=Z0(Pq);if(Pq){u1 T8=REM_##NM##_L5;REM_##NM##_L5=Z0(T8);if(T8){if(dec_hi_##NM()){ON_ABORT;}}}}}}}}while(0)
+extern u64 CS_C0,CS_C1,CS_C2,CS_C3,CS_C4,CS_C5,CS_C6,CS_C7,CS_C8,CS_C9,CS_C10,CS_C11,CS_C12,CS_C13,CS_C14,CS_C15,CS_C16,CS_C17,CS_C18,CS_C19,CS_C20,CS_C21,CS_C22,CS_C23,CS_C24,CS_C25,CS_C26,CS_C27,CS_C28;
+#define CS_CPUSH CS_C23
+#define CS_CRU4S2 CS_C24
+#define CS_CD19 CS_C25
+#define CS_CF9 CS_C26
+#define CS_CCLAW CS_C27
+#define _CE(K) (CS_C##K=CS_C##K+1ULL)
+#undef V86_CAP_S1_SLW
+#define V86_CAP_S1_SLW _csw()
+_AI u32 _csw(void){_CE(28);return 17691u;}
+static u32 _cpr(void){_EM23(ER_FL_H7,0x4f5880u)_EM25(ER_BM,0x1af84c0u)_EM22(ER_S2_DTC_R1,0x2625a0u)_EM22(ER_S2_DTC_J1,0x2625a0u)_EM29(ER_S2_OKAB_R1,0x19550a80u)_EM28(ER_S2_OKAB_J1,0x8a48240u)_EM30(ER_S2_DOKL_R1,0x26be3680u)_EM29(ER_S2_DOKL_J1,0xa21fe80u)_EM30(ER_S2_O19B,0x1e65f580u)_EM30(ER_S2_FIN,0x1a863780u)_EM30(ER_S2_O19,0x1908b100u)_EM28(ER_S2_O24,0x5a995c0u)_EM25(ER_S2_A28_R0,0x15ef3c0u)_EM25(ER_S2_A28_R1,0x14fb180u)_EM24(ER_S2_A28_J0,0x632ea0u)_EM24(ER_S2_A28_J1,0x5e9b20u)_EM23(ER_F10PRE,0x5573c9u)_EM22(ER_S2_KPR,0x2f4d60u)_EM17(ER_S3_KP,0x186a0u)_EM24(ER_S3LANE,0xab2808u)_EM25(ER_S3MASK_LO,0x1277ef6u)_EM26(ER_S3MASK,0x254a00eu)_EM19(ER_S3_22P,0x3e902u)REM_PUSH_HI=51200u;REM_RU4S2_HI=133100u;REM_D19_HI=33600u;REM_F9_HI=31800u;REM_CLAW_HI=31800u;return 2040000u;}
+#undef LFSR5_HI_S3MASK
+#define LFSR5_HI_S3MASK _cpr()
+#undef _ERC_FL_H7
+#define _ERC_FL_H7(A) do{_CE(0);_ERB(ER_FL_H7.b0,_ERB(ER_FL_H7.b1,_ERB(ER_FL_H7.b2,_ERB(ER_FL_H7.b3,_ERB(ER_FL_H7.b4,_ERB(ER_FL_H7.b5,_ERB(ER_FL_H7.b6,_ERB(ER_FL_H7.b7,if(_erh_FL_H7()){A;}))))))))}while(0)
+#undef _ERC_S3LANE
+#define _ERC_S3LANE(A) do{_CE(19);_ER4(ER_S3LANE.b0,ER_S3LANE.b1,ER_S3LANE.b2,ER_S3LANE.b3,_ER4(ER_S3LANE.b4,ER_S3LANE.b5,ER_S3LANE.b6,ER_S3LANE.b7,_ER2(ER_S3LANE.b8,ER_S3LANE.b9,if(_erh_S3LANE()){A;})))}while(0)
+#undef _ERC_BM
+#define _ERC_BM(A) do{_CE(1);_EC14_DEF(BM,A);}while(0)
+#undef _ERC_S2_DTC_R1
+#define _ERC_S2_DTC_R1(A) do{_CE(2);_EC14_DEF(S2_DTC_R1,A);}while(0)
+#undef _ERC_S2_DTC_J1
+#define _ERC_S2_DTC_J1(A) do{_CE(3);_EC14_DEF(S2_DTC_J1,A);}while(0)
+#undef _ERC_S2_OKAB_R1
+#define _ERC_S2_OKAB_R1(A) do{_CE(4);_EC14_DEF(S2_OKAB_R1,A);}while(0)
+#undef _ERC_S2_OKAB_J1
+#define _ERC_S2_OKAB_J1(A) do{_CE(5);_EC14_DEF(S2_OKAB_J1,A);}while(0)
+#undef _ERC_S2_DOKL_R1
+#define _ERC_S2_DOKL_R1(A) do{_CE(6);_EC14_DEF(S2_DOKL_R1,A);}while(0)
+#undef _ERC_S2_DOKL_J1
+#define _ERC_S2_DOKL_J1(A) do{_CE(7);_EC14_DEF(S2_DOKL_J1,A);}while(0)
+#undef _ERC_S2_O19B
+#define _ERC_S2_O19B(A) do{_CE(8);_EC14_DEF(S2_O19B,A);}while(0)
+#undef _ERC_S2_FIN
+#define _ERC_S2_FIN(A) do{_CE(9);_EC14_DEF(S2_FIN,A);}while(0)
+#undef _ERC_S2_O19
+#define _ERC_S2_O19(A) do{_CE(10);_EC14_DEF(S2_O19,A);}while(0)
+#undef _ERC_S2_O24
+#define _ERC_S2_O24(A) do{_CE(11);_EC14_DEF(S2_O24,A);}while(0)
+#undef _ERC_S2_A28_R0
+#define _ERC_S2_A28_R0(A) do{_CE(12);_EC14_DEF(S2_A28_R0,A);}while(0)
+#undef _ERC_S2_A28_R1
+#define _ERC_S2_A28_R1(A) do{_CE(13);_EC14_DEF(S2_A28_R1,A);}while(0)
+#undef _ERC_S2_A28_J0
+#define _ERC_S2_A28_J0(A) do{_CE(14);_EC14_DEF(S2_A28_J0,A);}while(0)
+#undef _ERC_S2_A28_J1
+#define _ERC_S2_A28_J1(A) do{_CE(15);_EC14_DEF(S2_A28_J1,A);}while(0)
+#undef _ERC_F10PRE
+#define _ERC_F10PRE(A) do{_CE(16);_EC14_DEF(F10PRE,A);}while(0)
+#undef _ERC_S2_KPR
+#define _ERC_S2_KPR(A) do{_CE(17);_EC14_DEF(S2_KPR,A);}while(0)
+#undef _ERC_S3_KP
+#define _ERC_S3_KP(A) do{_CE(18);_EC14_DEF(S3_KP,A);}while(0)
+#undef _ERC_S3MASK_LO
+#define _ERC_S3MASK_LO(A) do{_CE(20);_EC14_DEF(S3MASK_LO,A);}while(0)
+#undef _ERC_S3MASK
+#define _ERC_S3MASK(A) do{_CE(21);_EC14_DEF(S3MASK,A);}while(0)
+#undef _ERC_S3_22P
+#define _ERC_S3_22P(A) do{_CE(22);_EC14_DEF(S3_22P,A);}while(0)
+#define _CL(I,V,B) u1 _r##I=V;V=Z0(_r##I);if(_r##I){B}
+#define CC(N,O) do{_CE(N);_CL(0,REM_##N##_L0,_CL(1,REM_##N##_L1,_CL(2,REM_##N##_L2,_CL(3,REM_##N##_L3,_CL(4,REM_##N##_L4,if(dec_hi_##N()){O;})))))}while(0)
+#define Ec(N,O) do{_CE(N);_CL(0,REM_##N##_L0,_CL(1,REM_##N##_L1,_CL(2,REM_##N##_L2,_CL(3,REM_##N##_L3,_CL(4,REM_##N##_L4,_CL(5,REM_##N##_L5,if(dec_hi_##N()){O;}))))))}while(0)
```
#### F.2 `hook_table_29.tsv` (`1604` B, SHA-256 `8aa58074473d3039bfd06406b176622676b57ec0de239f55620e19017481f995`; tab-separated)
```
hook_id	name	prescale	parent_cap_eff	shipped_cap_eff	guard_macro	role
0	ER_FL_H7	1	5200000	4745023	_ERC_FL_H7	t32_0
1	ER_BM	1	28280000	28258307	_ERC_BM	t32_1
2	ER_S2_DTC_R1	1	2500000	2239885	_ERC_S2_DTC_R1	t32_2
3	ER_S2_DTC_J1	1	2500000	2240894	_ERC_S2_DTC_J1	t32_3
4	ER_S2_OKAB_R1	1	425003648	386555987	_ERC_S2_OKAB_R1	t32_4
5	ER_S2_OKAB_J1	1	144998976	126856505	_ERC_S2_OKAB_J1	t32_5
6	ER_S2_DOKL_R1	1	650000000	599333324	_ERC_S2_DOKL_R1	t32_6
7	ER_S2_DOKL_J1	1	170000000	149832849	_ERC_S2_DOKL_J1	t32_7
8	ER_S2_O19B	1	509998464	468219300	_ERC_S2_O19B	t32_8
9	ER_S2_FIN	1	445003648	404863795	_ERC_S2_FIN	t32_9
10	ER_S2_O19	1	420000000	380993091	_ERC_S2_O19	t32_10
11	ER_S2_O24	1	95000000	83352923	_ERC_S2_O24	t32_11
12	ER_S2_A28_R0	1	23000000	17716053	_ERC_S2_A28_R0	t32_12
13	ER_S2_A28_R1	1	22000000	15633422	_ERC_S2_A28_R1	t32_13
14	ER_S2_A28_J0	1	6500000	4431907	_ERC_S2_A28_J0	t32_14
15	ER_S2_A28_J1	1	6200096	3910442	_ERC_S2_A28_J1	t32_15
16	ER_F10PRE	1	5600201	5254680	_ERC_F10PRE	t32_16
17	ER_S2_KPR	1	3100000	2631930	_ERC_S2_KPR	t32_17
18	ER_S3_KP	1	100000	42219	_ERC_S3_KP	t32_18
19	ER_S3LANE	1	11216904	168872	_ERC_S3LANE	t32_19
20	ER_S3MASK_LO	1	19365622	557601	_ERC_S3MASK_LO	t32_20
21	ER_S3MASK	1	39100430	2051641	_ERC_S3MASK	t32_21
22	ER_S3_22P	1	256258	254462	_ERC_S3_22P	t32_22
23	LFSR5_HI_PUSH	32	1638415	1581408	CC(PUSH)	t32_23
24	LFSR6_HI_RU4S2	64	8518415	8243008	Ec(RU4S2)	t32_24
25	LFSR5_HI_D19	32	1075223	1035488	CC(D19)	t32_25
26	LFSR5_HI_F9	32	1017631	979264	CC(F9)	t32_26
27	LFSR5_HI_CLAW	32	1017631	979264	CC(CLAW)	t32_27
28	V86_CAP_S1_SLW	1	17691	17720	V86_CAP_S1_SLW	t32_28
```
Trial-0 observations (verbatim stdout, public seed, `holdout_nonce=null`): h_lcb_m16_x1e6=5118296283, lcb_m16_x1e6=5135465733, time_m256_x1e9=76782468003, time_m65k_x1e9=76786362012, w_hat_x1e6=5155280156, max_p5a_log2=-67.700293052095, mean_p5a_ratio=0.999978004598, min_p5a_log2=-67.736238212044, ov_neg_log2=70.124904, h3_r28_chi2_df31=39.8585, h3_r28_pearson_r=0.176453, h3_r28_rate=0.121338, h3_r28_spearman=0.168138, h7_cv12_ratio_r22=1.0, h7_cv8_ratio_r20=1.0625, h7_cv8_ratio_r22=1.125, h7_joint_r19_ratio=1.2295, h7_twin_s18_cond=0.0, avg_w600_hit=441.81, claws=5761, sw_w600_est=7493.12, w600_sum=23416, lcb_m16=5004.591598, lcb_m65k=4844.599292, time_log2_m16_100x=76.823590015648, time_log2_m65k_100x=76.870521164195
#### F.3 Cohort/Selector Sources (`table32b_streaming_scalar_29.c` `4e1c450e...` + `select_table32_caps`/`run_cap_sel_cohort128`)
Compacted (`_a.._fn`=internal `cs_*`, 29/29 outputs bit-identical). `mem=subword=29*128*2+29=7453`; `nonmem`: `<=300000` (all op kinds `<=signed_divide64=50099`: `add/sub=314,mul=23878,ucomp=253,shl/shr<=6137,logic<=64`); `ctrl`: `<=30000`. F.3 `ab=15` `2^15` u64 words, in-range index `idx=(a-b)>>3`: `CS_OUT`[0..28],`CS_C`[29..57],`O[m]`[64..92],`B[m][s]`[96..3807],`CS_QH/QL/M/S`[3808..3923](max`3935<32768`;+A..C`<=10100<32768`).
```c
#include <stdint.h>
typedef uint64_t Q;typedef uint32_t U;typedef struct{Q hi;Q lo;}W;
#define _Z 0ULL
#define _F 0xffffffffULL
#define _G(P) P##0,P##1,P##2,P##3,P##4,P##5,P##6,P##7,P##8,P##9,P##10,P##11,P##12,P##13,P##14,P##15,P##16,P##17,P##18,P##19,P##20,P##21,P##22,P##23,P##24,P##25,P##26,P##27,P##28
#define _I(K) CS_S##K=_Z;CS_M##K=_Z;CS_QL##K=_Z;CS_QH##K=_Z;
#define _O(K) CS_OUT##K=_fn(CS_S##K,CS_M##K,CS_QH##K,CS_QL##K,0u);
#define _O5(K) CS_OUT##K=_fn(CS_S##K,CS_M##K,CS_QH##K,CS_QL##K,5u);
#define _B(K) _AC(K,CS_C##K);
#define _ZR(K) CS_C##K=_Z;
#define _AC(K,V) do{Q _v=(V);CS_S##K=CS_S##K+_v;if(_v>CS_M##K){CS_M##K=_v;}W _q;_q.hi=CS_QH##K;_q.lo=CS_QL##K;_q=_a(_q,_m(_v,_v));CS_QH##K=_q.hi;CS_QL##K=_q.lo;}while(0)
#define _5(M,a,b,c,d,e) M(a)M(b)M(c)M(d)M(e)
#define _4(M,a,b,c,d) M(a)M(b)M(c)M(d)
#define _29(M) _5(M,0,1,2,3,4)_5(M,5,6,7,8,9)_5(M,10,11,12,13,14)_5(M,15,16,17,18,19)_5(M,20,21,22,23,24)_4(M,25,26,27,28)
static W _a(W a,W b){W r;r.lo=a.lo+b.lo;r.hi=a.hi+b.hi+(Q)(r.lo<a.lo);return r;}static W _s(W a,W b){W r;r.lo=a.lo-b.lo;r.hi=a.hi-b.hi-(Q)(a.lo<b.lo);return r;}static W _m(Q a,Q b){Q c=a&_F,d=a>>32,e=b&_F,f=b>>32,p=c*e,g=c*f,h=d*e,k=d*f,u=(p>>32)+(g&_F)+(h&_F);W r;r.lo=(p&_F)|(u<<32);r.hi=k+(g>>32)+(h>>32)+(u>>32);return r;}static W _l(W a){W r;r.hi=(a.hi<<1)|(a.lo>>63);r.lo=a.lo<<1;return r;}static W _7(W a){W r;r.hi=(a.hi<<7)|(a.lo>>57);r.lo=a.lo<<7;return r;}static W _n(W a,Q k){W x=_m(a.lo,k),y=_m(a.hi,k);y.hi=y.lo;y.lo=_Z;return _a(x,y);}static Q _d(W n,Q d){Q q=_Z,r=_Z;U i;for(i=0u;i<128u;i=i+1u){Q b=(n.hi>>63)&1ULL,c=(r>>63)&1ULL;r=(r<<1)|b;n=_l(n);q=q<<1;if(c|(Q)(r>=d)){r=r-d;q=q|1ULL;}}return q+(Q)(r!=_Z);}static Q _q(Q x){Q l=_Z,h=_F;U i;for(i=0u;i<32u;i=i+1u){Q m=l+((h-l)>>1);if(m*m>=x){h=m;}else{l=m+1ULL;}}return l;}static Q _fn(Q s,Q x,Q h,Q l,uint8_t d){W q;q.hi=h;q.lo=l;W v=_s(_7(q),_m(s,s));Q w=_d(_n(v,12800ULL),127ULL),t=s+_q(w),r=(t>>7)+(Q)((t&127ULL)!=_Z);if(x+1ULL>r){r=x+1ULL;}if(d==5u){r=(r>>5)+(Q)((r&31ULL)!=_Z);}if(d==6u){r=(r>>6)+(Q)((r&63ULL)!=_Z);}return r;}Q _G(CS_C);static Q _G(CS_S),_G(CS_M),_G(CS_QL),_G(CS_QH);Q _G(CS_OUT);extern void v86_startup_init(void);extern int v86_run_cohort_window(void);void run_cap_sel_cohort128(void){U s;_29(_I)for(s=0u;s<128u;s=s+1u){_29(_ZR)v86_startup_init();(void)v86_run_cohort_window();_29(_B)}_5(_O,0,1,2,3,4)_5(_O,5,6,7,8,9)_5(_O,10,11,12,13,14)_5(_O,15,16,17,18,19)_O(20)_O(21)_O(22)_O5(23)CS_OUT24=_fn(CS_S24,CS_M24,CS_QH24,CS_QL24,6u);_O5(25)_O5(26)_O5(27)_O(28)}
void select_table32_caps(const Q cnt[29][128],Q out[29]){U m,i;for(m=0u;m<29u;m=m+1u){Q s=_Z,x=_Z;W q={_Z,_Z};for(i=0u;i<128u;i=i+1u){Q v=cnt[m][i];s=s+v;q=_a(q,_m(v,v));if(v>x){x=v;}}Q w=_d(_n(_s(_7(q),_m(s,s)),12800ULL),127ULL),t=s+_q(w),r=(t>>7)+(Q)((t&127ULL)!=_Z);if(x+1ULL>r){r=x+1ULL;}uint8_t d=0u;if(m>=23u){if(m<=27u){d=5u;}}if(m==24u){d=6u;}if(d==5u){r=(r>>5)+(Q)((r&31ULL)!=_Z);}if(d==6u){r=(r>>6)+(Q)((r&63ULL)!=_Z);}out[m]=r;}}
#define _SC(K) B[K][s]=CS_C##K;
static Q B[29][128],O[29];void run_cap_sel_cohort128_v15d(void){U s=0u;for(s=0u;s<128u;s=s+1u){_29(_ZR)v86_startup_init();(void)v86_run_cohort_window();_29(_SC)}select_table32_caps(B,O);}
```
