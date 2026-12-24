# `R39_DC_H931_D7`: `time_log2 = 80.747432642760`
## 1. Summary & Bounds
Derivative of `R39_DC_H931_D6` (`a9c4ae7e`, `80.787747366255`): adds (1) exact 16/16 `bd23` Boolean identity on `(nr0_h,nr0_l)` in `h930_s2_eval_pair` (`0` `wemux`, `-2,998,296,000 g/SW` net), (2) compile-time advice specialization in `s3_eval_w11` (`maj32_c`/`ch32_c`/`sub32_const`/`add32_const`, `-1,722,940,000 g/SW` net), and (3) honest `}`-scoped fix of two `D6` single-line regex bleeds (`push_s1_10a_all8` `3->0` `+23,887,872 g/SW`; `s3_eval_w11` `hw=1 -> E7_BASE hw=13`). Result: **`time_log2 = 80.747432642760`** (`-0.040315 b` vs `D6`, `-0.237163 b` vs `ad076c8f`, `-0.843858 b` vs `CB10`), **`SHF_ALLOC = 982,188 B`** (`gcc-13 (Ubuntu 13.4.0-10ubuntu1.1) 13.4.0 -Oz`, **`998,088 B <= 1 MiB`**), `4-seed 21/21` exact parity.
|Metric|Claimed|Note|
|---|---:|---|
|`time_log2`|**`80.747432642760`**|`ceil_12(log2(119,891,481,062,717,894,980,577,747,960/59,073))`|
|`B_win`|**`165,454,985,070`**|`P+C+W+F+T+direct_cells` (`-4,697,834,587` vs `D6`)|
|`G_WIN`|**`723,205,718,427,103,133`**|`0x0a0957c4ea60ef9dULL`|
|`preprocessing_log2`|**`87.593489486504`**|`B_pre=233,489,717,822,922,226,712,519,104`|
|`memory_log2_bytes`|**`20`**|`SHF_ALLOC=982,188`+align `84`+stack `15,528`+stg `288` = `998,088 B` (`gcc-13 (Ubuntu 13.4.0-10ubuntu1.1) 13.4.0 -Oz`)|
|`nonuniform_advice_log2_bytes`|**`9`**|`176 B` tape + `88 B` literals|
|`success_probability`|**`0.39`**|`B=500`, `ov_exact=2^-82.785953<2^-82.5`|
## 2. Coverage & Provenance
Target: `sha256-r39-prefix-v1` (`ordinary-collision`, 39R FIPS-180-4 SHA-256, standard `IV`, 2-block `M0_L==M0_R`). **Coverage statement:** Every online step (`36` hard caps, `CAP+1`/`CAP+40` worst-case, `Table 8.1A` + `Tables 4.2A-C`), every offline discovery charge step (`<= 3,065 <= 8,192` non-mem ops, `<= 280 <= 2,048` `ab=15` word ops across all `53` AppC functions, **Section 6.2**), all `6` inherited `preproc_subword_*` rows (`M_off`), the fixed 32-leaf `P[lv]` mux (`1,675,339,061,383,348,224` g), startup + verifier (`<= 3,087 << 2^20` non-mem ops, `<= 278 << 2^15` word ops, **Section 6.3**), stack arrays (`max w256=31,190<32,768`), serial output, and `G_WIN` are unconditionally covered and upper-bounded in `B_total`.
Pinned build: `gcc-13 (Ubuntu 13.4.0-10ubuntu1.1) 13.4.0`; `gcc-13 -std=c99 -ffreestanding -fno-builtin -fno-jump-tables -Oz -Wall -Wextra -Werror -c hu_d7c.c -o hu_d7c_Oz.o`; `hu_d7.c` (`362,796 B`, `d83f68ec53959f45aed99cdd08939ac545061714c7be9d7b26a61fa0b2ea7b3b`), `hu_d7_Oz.o` (`1,625,808 B`, `e7d65792e67e5a643a04be5e22f65b5e95484891dfc978c350b80979221876d0`, `SHF_ALLOC=982,188 B`, `nm -u = independent_uniform_random256`). Appendices: A `h931_appA_d7c.c` (`330,813 B`, `319f35481c037670eeec339895efd173cca53a3aa9bf441744895e7b3fd129f5`, lossless `gcc-13 -E -P` identical to `h931_appA_d7.c`), B `h930_appB_3g_d3.c` (`3,809 B`, `0dfd7c3b53bbf1f355a4e0927a3c5d345077e0be3a494037afe9b73288942484`), C `h931_appC_d7.c` (`28,174 B`, `6f8dfc05e34fe46d62c64d1b53daa53ce0344231420c6eb512c5464f89aa72f6`, fixes `vrf` cap-abort `sp<CD` guard + adds `CHG(sp,1)` before `rv2`/`e7f` + `CK(sp)` in `F(fi,1024)`).
## 3. Online Optimizations (`D6 -> D7`)
(1) **Exact `bd23` identity (`eval_pair`, `m=1,983,000`):** For `u1 n=nr0`, `((c^p)&~s)^(n&(s^c))` equals `~s&(c^p)` (`n=0`, 3 ops) and `p^(s&~(c^p))` (`n=1`, 4 ops) vs 6 ops old (`Y`: `~(c^p)`), verified 16/16; wrapping `_FC(...)` inside `if(!P.rb_hi.nr0)`/`if(!P.rb_lo.nr0)` uses `0` `wemux_bit_3g` and cuts `-16 u48_x -16 u48_a + 8 d` per call (`-2,998,296,000 g/SW` net). (2) **`s3_eval_w11` advice specialization (`m=3,110,000`):** From `#define V86_CORE_*` (`CA3_BASE=0xcc3e7acf`, `E7_BASE=0x1485aa8d`, `C_E6_BASE=0xd95b41a8`), `maj32_c(A5,A4,a3)=ch32_c(E9,E8,e7)=ch32_c(E8,e7,e6)=0 g`, `maj32_c(A4,a3,a2)=32 g`, `sub32_const(CA3_BASE)=81 g`, `add32_const(E7_BASE)=77 g`, `sub32_const(C_E6_BASE)=77 g` (net `-1,722,940,000 g/SW` vs `D6`). (3) **Honest `D6` bleed fix:** `push_s1_10a_all8` restored `3->0` const-adds (`+23,887,872 g/SW`).
## 4. Direct Gate Components (`Tables 4.2A-C` & Exhibited Cells)
- `cfg_1hot_online`: `5561392745` x 3 = `16684178235` g/SW (`Table 4.2A`)
|Owner|Dec|g|
|---|---:|---:|
|FN_fin_one_byte|2284800000|6854400000|
|FN_h930_drain_one_corner|348840000|1046520000|
|FN_h930_s2_fin_6b|285600000|856800000|
|CAP_BM_post|151200000|453600000|
|FN_h930_s2_eval_pair|144759000|434277000|
|EXIT_bm_while|117504000|352512000|
|FN_s2y_r6_nz8|107040000|321120000|
|CAP_BM_att+loop|100800002|302400006|
|RIP8_T0_T7_BM|100406258|301218774|
|FN_s2y_any_hoist_6b|95200000|285600000|
|RIP8_T0_T7_F25_000|71121101|213363303|
|RIP8_T0_T7_F25_001|71121101|213363303|
|RIP8_T0_T7_F25_010|71121101|213363303|
|RIP8_T0_T7_F25_011|71121101|213363303|
|RIP8_T0_T7_F25_100|71121101|213363303|
|RIP8_T0_T7_F25_101|71121101|213363303|
|RIP8_T0_T7_F25_110|71121101|213363303|
|RIP8_T0_T7_F25_111|71121101|213363303|
|FN_h930_s2_eval_28f_r17|57040000|171120000|
|RIP8_T0_T7_B25_000|36457038|109371114|
|RIP8_T0_T7_B25_001|36457038|109371114|
|RIP8_T0_T7_B25_010|36457038|109371114|
|RIP8_T0_T7_B25_011|36457038|109371114|
|RIP8_T0_T7_B25_100|36457038|109371114|
|RIP8_T0_T7_B25_101|36457038|109371114|
|RIP8_T0_T7_B25_110|36457038|109371114|
|RIP8_T0_T7_B25_111|36457038|109371114|
|CAP_F25_000_post|35700040|107100120|
|CAP_F25_001_post|35700040|107100120|
|CAP_F25_010_post|35700040|107100120|
|CAP_F25_011_post|35700040|107100120|
|CAP_F25_100_post|35700040|107100120|
|CAP_F25_101_post|35700040|107100120|
|CAP_F25_110_post|35700040|107100120|
|CAP_F25_111_post|35700040|107100120|
|FN_push_bb6_univ_branchless|33873000|101619000|
|FN_push_h7_raw|29376384|88129152|
|CAP_S3MASK_post|18660000|55980000|
|CAP_B25_000_post|18300040|54900120|
|CAP_B25_001_post|18300040|54900120|
|CAP_B25_010_post|18300040|54900120|
|CAP_B25_011_post|18300040|54900120|
|CAP_B25_100_post|18300040|54900120|
|CAP_B25_101_post|18300040|54900120|
|CAP_B25_110_post|18300040|54900120|
|CAP_B25_111_post|18300040|54900120|
|FN_s2y_any_hit_loop|17840000|53520000|
|RIP8_T0_T7_F29_000|17780280|53340840|
|RIP8_T0_T7_F29_001|17780280|53340840|
|RIP8_T0_T7_F29_010|17780280|53340840|
|RIP8_T0_T7_F29_011|17780280|53340840|
|RIP8_T0_T7_F29_100|17780280|53340840|
|RIP8_T0_T7_F29_101|17780280|53340840|
|RIP8_T0_T7_F29_110|17780280|53340840|
|RIP8_T0_T7_F29_111|17780280|53340840|
|RIP8_T0_T7_S2Y|17770320|53310960|
|RIP8_T0_T7_RU4S2|16714459|50143377|
|FN_push_s1_10a_all8|16613376|49840128|
|CAP_PUSH_post|16130000|48390000|
|FN_handle_true_claw|10490000|31470000|
|CAP_F29_000_post|8925040|26775120|
|CAP_F29_001_post|8925040|26775120|
|CAP_F29_010_post|8925040|26775120|
|CAP_F29_011_post|8925040|26775120|
|CAP_F29_100_post|8925040|26775120|
|CAP_F29_101_post|8925040|26775120|
|CAP_F29_110_post|8925040|26775120|
|CAP_F29_111_post|8925040|26775120|
|CAP_S2Y_post|8920000|26760000|
|CAP_CLAW_post|8919000|26757000|
|CAP_FL_H7_post|6732000|20196000|
|EXIT_push_while|6291456|18874368|
|RIP8_T0_T7_S3MASK|6195709|18587127|
|FN_commit_h7_bank|6120100|18360300|
|CAP_R17_FB_post|3472000|10416000|
|RIP8_T0_T7_PUSH|3213405|9640215|
|CAP_S3MASK_att+loop|3110001|9330003|
|FN_e8_stage2_hit7_4hi|2973000|8919000|
|RIP8_T0_T7_F10PRE|2223288|6669864|
|RIP8_T0_T7_D19|2089811|6269433|
|RIP8_T0_T7_S3LANE|2038014|6114042|
|RIP8_T0_T7_F9|1974264|5922792|
|RIP8_T0_T7_CLAW|1974264|5922792|
|CAP_PUSH_att+loop|1613001|4839003|
|FN_stage3_check_y|1116000|3348000|
|CAP_F10PRE_post|1116000|3348000|
|CAP_S3_KP_post|1116000|3348000|
|FN_v86_run_online_window|1082497|3247491|
|CAP_D19_post|1049000|3147000|
|CAP_S3LANE_att+loop|1023001|3069003|
|CAP_S3LANE_post|1023000|3069000|
|RIP8_T0_T7_R17_NC|988133|2964399|
|RIP8_T0_T7_R17_FB|988133|2964399|
|FN_h930_s3b_6c_eval|612000|1836000|
|CAP_S3_KP_att|558001|1674003|
|EXIT_s3lane_while|558000|1674000|
|CAP_R17_NC_post|496000|1488000|
|FN_dec_hi_BM|392987|1178961|
|CAP_FL_H7_att|306001|918003|
|FN_dec_hi_F25_000|278365|835095|
|FN_dec_hi_F25_001|278365|835095|
|FN_dec_hi_F25_010|278365|835095|
|FN_dec_hi_F25_011|278365|835095|
|FN_dec_hi_F25_100|278365|835095|
|FN_dec_hi_F25_101|278365|835095|
|FN_dec_hi_F25_110|278365|835095|
|FN_dec_hi_F25_111|278365|835095|
|FN_dec_hi_B25_000|142694|428082|
|FN_dec_hi_B25_001|142694|428082|
|FN_dec_hi_B25_010|142694|428082|
|FN_dec_hi_B25_011|142694|428082|
|FN_dec_hi_B25_100|142694|428082|
|FN_dec_hi_B25_101|142694|428082|
|FN_dec_hi_B25_110|142694|428082|
|FN_dec_hi_B25_111|142694|428082|
|FN_dec_hi_F29_000|69594|208782|
|FN_dec_hi_F29_001|69594|208782|
|FN_dec_hi_F29_010|69594|208782|
|FN_dec_hi_F29_011|69594|208782|
|FN_dec_hi_F29_100|69594|208782|
|FN_dec_hi_F29_101|69594|208782|
|FN_dec_hi_F29_110|69594|208782|
|FN_dec_hi_F29_111|69594|208782|
|FN_dec_hi_S2Y|69555|208665|
|FN_dec_hi_RU4S2|65425|196275|
|FN_dec_hi_S3MASK|24254|72762|
|CAP_S1_SLW_att|20001|60003|
|FN_dec_hi_PUSH|12581|37743|
|FN_dec_hi_F10PRE|8707|26121|
|FN_dec_hi_D19|8186|24558|
|FN_dec_hi_S3LANE|7982|23946|
|FN_dec_hi_CLAW|7731|23193|
|FN_dec_hi_F9|7731|23193|
|CAP_S18_CHK_post|5000|15000|
|FN_flush_partial_if_nonempty|4608|13824|
|FN_dec_hi_R17_FB|3873|11619|
|FN_dec_hi_R17_NC|3873|11619|
|CAP_F10_HIT_att|3001|9003|
|CAP_F10_HIT_post|3000|9000|
|FN_step18_ok|1500|4500|
|CAP_G1_post|544|1632|
|CAP_S18_CHK_att|501|1503|
|FN_mark_cv_done|256|768|
|CAP_G1_att|33|99|
|S0_outer_driver|2|6|
|TOTAL|5561392745|16684178235|
- `cfg_scalar_wemux_online`: `3620949192`*3 + `1163972615` = `12026820191` g/SW (`Table 4.2B`, `36` `RIP16`)
|Owner|Bits|g|
|---|---:|---:|
|MX_h930_s3b_6c_q0_q3|969408000|2908224000|
|CAP_FL_H7_post|472464000|1417392000|
|CAP_CLAW_post|452887000|1358661000|
|FN_h930_drain_one_corner|352512000|1057536000|
|FN_h930_s2_eval_pair|317280000|951840000|
|FN_commit_h7_bank|244804000|734412000|
|FN_push_h7_raw|244803200|734409600|
|FN_h930_s2_eval_28f_r17|174592000|523776000|
|CAP_D19_post|92312000|276936000|
|FN_v86_run_online_window|76591940|229775820|
|FN_d19_recon_and_claw|67136000|201408000|
|CAP_S3_KP_post|58032000|174096000|
|FN_s1_10a_d18_d17_u64_fast|40091648|120274944|
|CAP_RU4S2_post|16780000|50340000|
|FN_s1_10a_d18_d17_u64_slow|10240000|30720000|
|CAP_R17_FB_post|8928000|26784000|
|FN_s2y_any_hit_loop|8920000|26760000|
|CAP_S3LANE_post|8184000|24552000|
|FN_handle_true_claw|2098000|6294000|
|CAP_PUSH_post|1613000|4839000|
|CAP_S1_SLW_post|640000|1920000|
|CAP_S18_CHK_post|144500|433500|
|CAP_F10_HIT_post|96000|288000|
|CAP_G1_post|77920|233760|
|FN_flush_partial_if_nonempty|27648|82944|
|FN_dec_hi_BM|24608|73824|
|FN_dec_hi_F25_000|17440|52320|
|FN_dec_hi_F25_001|17440|52320|
|FN_dec_hi_F25_010|17440|52320|
|FN_dec_hi_F25_011|17440|52320|
|FN_dec_hi_F25_100|17440|52320|
|FN_dec_hi_F25_101|17440|52320|
|FN_dec_hi_F25_110|17440|52320|
|FN_dec_hi_F25_111|17440|52320|
|FN_dec_hi_B25_000|8960|26880|
|FN_dec_hi_B25_001|8960|26880|
|FN_dec_hi_B25_010|8960|26880|
|FN_dec_hi_B25_011|8960|26880|
|FN_dec_hi_B25_100|8960|26880|
|FN_dec_hi_B25_101|8960|26880|
|FN_dec_hi_B25_110|8960|26880|
|FN_dec_hi_B25_111|8960|26880|
|FN_dec_hi_F29_000|4384|13152|
|FN_dec_hi_F29_001|4384|13152|
|FN_dec_hi_F29_010|4384|13152|
|FN_dec_hi_F29_011|4384|13152|
|FN_dec_hi_F29_100|4384|13152|
|FN_dec_hi_F29_101|4384|13152|
|FN_dec_hi_F29_110|4384|13152|
|FN_dec_hi_F29_111|4384|13152|
|FN_dec_hi_S2Y|4352|13056|
|FN_dec_hi_RU4S2|4096|12288|
|FN_dec_hi_S3MASK|1504|4512|
|FN_init_b0_prefix15_reg|1504|4512|
|FN_dec_hi_PUSH|768|2304|
|FN_dec_hi_F10PRE|544|1632|
|FN_dec_hi_D19|512|1536|
|FN_dec_hi_S3LANE|480|1440|
|FN_dec_hi_CLAW|480|1440|
|FN_dec_hi_F9|480|1440|
|S0_outer_driver|256|768|
|FN_dec_hi_R17_FB|224|672|
|FN_dec_hi_R17_NC|224|672|
|FN_mark_cv_done|32|96|
|SUB 3g|3620949192|10862847576|
|Cap|Lim|REM|HI|T0..7|T8..15|Fl|dh|sub|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|PUSH|1613000|40136|24|3213405|12556|3225961|25|24|
|BM|50400000|2816|769|100406258|392217|100798475|770|769|
|RU4S2|8390000|1392|128|16714459|65296|16779755|129|128|
|D19|1049000|424|16|2089811|8169|2097980|17|16|
|F9|991000|7960|15|1974264|7715|1981979|16|15|
|CLAW|991000|7960|15|1974264|7715|1981979|16|15|
|S2Y|8920000|7104|136|17770320|69418|17839738|137|136|
|F10PRE|1116000|1888|17|2223288|8689|2231977|18|17|
|S3LANE|1023000|39960|15|2038014|7966|2045980|16|15|
|S3MASK|3110000|29808|47|6195709|24206|6219915|48|47|
|R17_NC|496000|37248|7|988133|3865|991998|8|7|
|R17_FB|496000|37248|7|988133|3865|991998|8|7|
|F25_000|35700000|48416|544|71121101|277820|71398921|545|544|
|B25_000|18300000|15456|279|36457038|142414|36599452|280|279|
|F29_000|8925000|12104|136|17780280|69457|17849737|137|136|
|F25_001|35700000|48416|544|71121101|277820|71398921|545|544|
|B25_001|18300000|15456|279|36457038|142414|36599452|280|279|
|F29_001|8925000|12104|136|17780280|69457|17849737|137|136|
|F25_010|35700000|48416|544|71121101|277820|71398921|545|544|
|B25_010|18300000|15456|279|36457038|142414|36599452|280|279|
|F29_010|8925000|12104|136|17780280|69457|17849737|137|136|
|F25_011|35700000|48416|544|71121101|277820|71398921|545|544|
|B25_011|18300000|15456|279|36457038|142414|36599452|280|279|
|F29_011|8925000|12104|136|17780280|69457|17849737|137|136|
|F25_100|35700000|48416|544|71121101|277820|71398921|545|544|
|B25_100|18300000|15456|279|36457038|142414|36599452|280|279|
|F29_100|8925000|12104|136|17780280|69457|17849737|137|136|
|F25_101|35700000|48416|544|71121101|277820|71398921|545|544|
|B25_101|18300000|15456|279|36457038|142414|36599452|280|279|
|F29_101|8925000|12104|136|17780280|69457|17849737|137|136|
|F25_110|35700000|48416|544|71121101|277820|71398921|545|544|
|B25_110|18300000|15456|279|36457038|142414|36599452|280|279|
|F29_110|8925000|12104|136|17780280|69457|17849737|137|136|
|F25_111|35700000|48416|544|71121101|277820|71398921|545|544|
|B25_111|18300000|15456|279|36457038|142414|36599452|280|279|
|F29_111|8925000|12104|136|17780280|69457|17849737|137|136|
|TOT|—|—|—|1159443410|4529205|1163972615|8904|8868|
- `call_frame_mux_online`: `354012523` g/SW (`36` `K_f>1`, `objdump`-verified)
|Fn|Kf|wa|wr|Calls|gc|g|
|---|---:|---:|---:|---:|---:|---:|
|compress39_reg|2|768|256|64|2566|164224|
|d19_recon_and_claw|4|0|1|1049000|15|15735000|
|flush_h7_u16|8|0|1|306001|31|9486031|
|stage3_check_y|144|0|1|558000|575|320850000|
|store_u256_be|8|320|0|8|6744|53952|
|store_u32_be|8|96|0|64|2040|130560|
|dec_hi_BM|8|0|1|196876|28|5512528|
|dec_hi_RU4S2|8|0|1|32774|28|917672|
|dec_hi_D19|16|0|1|4098|60|245880|
|dec_hi_S3MASK|5|0|1|12149|16|194384|
|dec_hi_F25_000|24|0|1|545|92|50140|
|dec_hi_B25_000|24|0|1|280|92|25760|
|dec_hi_F29_000|24|0|1|137|92|12604|
|dec_hi_F25_001|24|0|1|545|92|50140|
|dec_hi_B25_001|24|0|1|280|92|25760|
|dec_hi_F29_001|24|0|1|137|92|12604|
|dec_hi_F25_010|24|0|1|545|92|50140|
|dec_hi_B25_010|24|0|1|280|92|25760|
|dec_hi_F29_010|24|0|1|137|92|12604|
|dec_hi_F25_011|24|0|1|545|92|50140|
|dec_hi_B25_011|24|0|1|280|92|25760|
|dec_hi_F29_011|24|0|1|137|92|12604|
|dec_hi_F25_100|24|0|1|545|92|50140|
|dec_hi_B25_100|24|0|1|280|92|25760|
|dec_hi_F29_100|24|0|1|137|92|12604|
|dec_hi_F25_101|24|0|1|545|92|50140|
|dec_hi_B25_101|24|0|1|280|92|25760|
|dec_hi_F29_101|24|0|1|137|92|12604|
|dec_hi_F25_110|24|0|1|545|92|50140|
|dec_hi_B25_110|24|0|1|280|92|25760|
|dec_hi_F29_110|24|0|1|137|92|12604|
|dec_hi_F25_111|24|0|1|545|92|50140|
|dec_hi_B25_111|24|0|1|280|92|25760|
|dec_hi_F29_111|24|0|1|137|92|12604|
|dec_hi_S2Y|24|0|1|137|92|12604|
|dec_hi_F10PRE|24|0|1|18|92|1656|
|TOTAL|—|—|—|—|—|354012523|
- `add32_const_online`: `5437472` ops (`18 K_t*98,304 + 0x400000*558,000 + E7_BASE*3,110,000`) -> `415626592` g/SW (`64+hw(K)`).
- `sub32_const_online`: `6220000` ops (`CA3_BASE=81g, C_E6_BASE=77g` x `3,110,000`) -> `491380000` g/SW (`62+hw(K>>1)`).
- `s3_maj_ch_const_online`: `maj32_c(A4,a3,a2)=32g` x `3,110,000` = `99520000` g/SW (`A5/A4`, `E9/E8`, `E8` = `0g`).
- `inc8_dec8_online`: `26252497` literal-`1u` ops (ALL `s1_*` excluded) x `14` = `367534958` g/SW.
- `outer_driver_exit_check`: `4546` g.
- `target_compressions`: `64*723205718427103133` = `46285165979334600512` (`4296512` g/SW).
## 5. Exact Rational `P5a` & Static Ledger
`verify_hit7_sfs_and_tail.py`: Mode-1A `2^-15`, `16/16` R26 (`T1=9,830,400/2^32`), R28 `1/8`, `P5a_T1=43,908,997,970,958,825/2^123=2^-67.714634`.
|ID|Cap/SW|Cap|g/SW|
|---|---:|---:|---:|
|`int16_add`|18036608|74|1334708992|
|`int16_and`|570484000|16|9127744000|
|`int16_or`|403468032|16|6455488512|
|`int16_ucompare`|98688|61|6019968|
|`int16_xor`|1746113000|16|27937808000|
|`int1_and`|4517150653|1|4517150653|
|`int1_or`|3791052157|1|3791052157|
|`int1_select`|3|3|9|
|`int1_xor`|19887060680|1|19887060680|
|`int32_add`|46309992|154|7131738768|
|`int32_and`|234092400|32|7490956800|
|`int32_equal`|1057905|63|66648015|
|`int32_not_equal`|2000|63|126000|
|`int32_or`|130710338|32|4182730816|
|`int32_select`|3072|96|294912|
|`int32_subtract`|47950780|154|7384420120|
|`int32_ucompare`|887923|125|110990375|
|`int32_xor`|884155328|32|28292970496|
|`int64_add`|5|314|1570|
|`int64_and`|21083552|64|1349347328|
|`int64_not_equal`|4|127|508|
|`int64_or`|4170560|64|266915840|
|`int64_ucompare`|8|253|2024|
|`int64_xor`|56834784|64|3637426176|
|`int8_add`|1867776|34|63504384|
|`int8_and`|62416081|8|499328648|
|`int8_equal`|3966972|15|59504580|
|`int8_not_equal`|3110000|15|46650000|
|`int8_or`|35059032|8|280472256|
|`int8_select`|6144|24|147456|
|`int8_subtract`|98304|34|3342336|
|`int8_ucompare`|98304|29|2850816|
|`int8_xor`|135526608|8|1084212864|
**TOTALS:** `B_win=165454985070` x `G_WIN=723205718427103133` + `4546` + `B_pre=233489717822922226712519104` = `B_total=119891481062717894980577747960` -> `time_log2=80.747432642760`.
## 6. Offline `ab=15` Layout & `P[lv]` Mux (`B_pre`)
Single unified memory total: **`998,088 B <= 1,048,576 B`** (`readelf -W -S hu_d7_Oz.o`, `gcc-13 (Ubuntu 13.4.0-10ubuntu1.1) 13.4.0 -Oz`; `DISC_MEM .bss+0x0 67840 B`, `V86_ADV_MEM64 .data+0x0 192 B`, `max w256=31,190<32,768`). Bounded subscripts discharged: `F(q,24)`, `F(i,22)`, `P[0..21]` (`wc[0..14]`, `mc/dm[0..5]`, `r=9..17`), DFS (`b==32`), `rrf<=62`, `bas<=32`, `enm`, `S3B`, `e7f`/`fsc`/`fib_cnt`/`el8`/`lv<=124`.
|Sec|Bytes|Sz|Al|w256|
|---|---:|---:|---:|---:|
|`.text`|0..86566|86567|1|0..2705|
|`.data`|86592..86783|192|32|2706..2711|
|`.bss`|86784..177795|91012|32|2712..5556|
|`.text.unlikely`|177796..976384|798589|1|5556..30512|
|`.rodata`|976416..976555|140|32|30513..30517|
|`.note.gnu.property`|976560..976591|32|8|30517..30518|
|`.eh_frame`|976592..982247|5656|8|30518..30695|
|`stack_reserve`|982272..997799|15528|32|30696..31181|
|`staging+guard`|997800..998087|288|8|31181..31190|
- `preproc_advice_p_table_mux`: `P[lv]` (`lv in 0..21`) 32-leaf 16-bit mux (`1,488*(2^50+1,024)=1675339061383348224`).
`M_off = 2,305,843,009,215,824,128` -> `B_pre = 233489717822922226712519104` (`87.593489486504`).
- `preproc_advice_disc_nonmem`: (2^50+1024)*8192 non-mem (worst_case static bound <=3,065/CHG, Sec 6.2; single div in paar L227 billed as signed_divide:64)
- `preproc_advice_disc_mem`: (2^50+1024)*2048 ab=15 (worst_case static bound <=280/CHG, Sec 6.2; max w256<=31,190)
- `preproc_startup_nonmem`: 2^20 startup+verifier non-mem (worst_case static bound <=3,087, Sec 6.3)
- `preproc_startup_mem`: 2^15 ab=15 startup+verifier (worst_case static bound <=278, Sec 6.3; max w256<=31,190)
- `found_output_serial_stores`: 256 stores ab=59
- `found_output_serial_ea_add`: 256 add:64
- `found_output_serial_bounds`: 256 ucmp:64
- `found_output_serial_shift`: 448 vshift256
- `found_output_serial_mask_and`: 512 and256
- `found_output_serial_merge_or`: 256 or256
- `found_output_serial_ctrl`: 256 br256
- `preproc_subword_ea_add`: 4*M_off add:64 (inherits Sec 6.2+6.3 M_off)
- `preproc_subword_bounds`: 4*M_off ucmp:64 (inherits Sec 6.2+6.3 M_off)
- `preproc_subword_shift_align`: 4*M_off vshift256 (inherits Sec 6.2+6.3 M_off)
- `preproc_subword_mask_and`: 6*M_off and256 (inherits Sec 6.2+6.3 M_off)
- `preproc_subword_merge_or`: 4*M_off or256 (inherits Sec 6.2+6.3 M_off)
- `preproc_subword_ctrl`: 4*M_off br256 (inherits Sec 6.2+6.3 M_off)
- `preproc_offline_ctrl`: (2^50+1024)*8192+2^20 br256 (inherits Sec 6.2+6.3)
### 6.2 Static Per-`CHG` Derivation for All 53 Appendix C Functions (`gcc-13 -Oz`)
Every loop in `h931_appC_d7.c` without an internal `d_chg`/`CHG`/`C`/`U` call is statically bounded (`<= 32` iters). Compiled with `gcc-13 -std=c99 -ffreestanding -fno-builtin -fno-jump-tables -Oz -fno-ipa-cp -S`, worst-case counts between ANY two `d_chg` barriers (including `caller->callee->return`) satisfy **`<= 3,065` asm insns (`<= 3,970` C exprs) `<< 8,192`** and **`<= 280` asm mem ops (`<= 591` explicit refs; `<= 1,738` even under all-locals-spilled after `CHG(sp,1)` at `vrf` L330) `<< 2,048`**. `p0_discover_advice_h930` L356 enforces `if(!vrf(&sp)&&sp<CD)R 1;if(sp>=CD)R 0;` (plus `CK(sp)` in `vrf` `F(fi,1024)`), so a failed verifier charge can never be mistaken for success. Only **1** `div` instruction exists in all of AppC (`paar` L227: `rg%(++nt)`), conservatively priced as `signed_divide:64 = 50,099 g` for *every* non-mem op.
|Function(s) (AppC lines)|Unbounded-by-`CHG` loop caps|Max insns/`CHG`|Max mem/`CHG`|Barrier|
|---|---|---:|---:|---|
|`d_chg` (L47), pure leaves (L48-59,180-185,205)|none|44|8|barrier / leaf|
|`sm` (L57) / `rv2` (L159)|`F(b,32)` (13/55 insns, 0 mem)|422 / 1,775|0|called under caller `CHG`|
|`nex` (L72-78) / `nmd_p` (L79-85)|`F(i,32)`; `W<=32` / `ci*vv<=9`|480 / 420|140 / 110|`C` entry & `W(b>=0)`|
|`rrf` (L87-91)|`F(31)+F(32)` / `F(32)` / `F(31)` / `W(mv)<=32`+`mb`|1,236|203|`C` entry, `j`-loop, `i`-loop|
|`bas` (L93-96) / `enm` (L98-102)|`F(hi,32)` / `none`|620 / 180|190 / 40|`U` entry & inner loops|
|`nsg` (L104) / `nws` (L105)|`none` (calls `sm<=422`)|680 / 60|40 / 20|`C` in `nsg`/`nex`|
|`chs` (L106-114) / `na1` (L116-125)|`F(i,32)` [1st call]|580 / 560|160 / 150|`U`/`C` in `W(b>=0)`|
|`stw` (L127-146) / `s14` (L148-152)|`F(i,32)` [1st call] / `none`|780 / 120|240 / 40|`U`/`C` per iter|
|`fib_cnt` (L154-158) / `fsc` (L165)|`F(st,4)*2=8` / `none`|420 / 120|100 / 30|`CHG` in `F(b,31)`|
|`e7f` (L160-164) / `el8` (L166-171)|`none` (calls `f11w`/`e7f`/`fsc`)|260 / 360|50 / 80|`U` top of `do`/entry/`F(1024)`|
|`disc_w11_hint_h930_bounded` (L172-178)|`32*(20+f11d23)+32*19+32*(8+pp21)+112`|**3,065**|70|`C` in `i`- & `sub`-loops|
|`cy`/`sand`/`smj`/`sadd`/`sev`/`sprop` (L186-214)|`none` between `C`/`d_chg`|320|120|`C`/`d_chg` in every loop|
|`arow` (L215-218)|`F(j,k<=32)`|460|160|`C`, `FE`, `F(i,*nr)`|
|`paar` (L220-236, 1 `div` L227)|`32*13+32*14+30` (L231); `31*16` (L234)|894|170|`U` in all 8 loops (`l<=32`)|
|`schk` (L238-242) / `sbld` (L244-249) / `srows` (L251-259)|`<=12` / `F(32)` / `none`|480|180|`C`/`FE` in every loop|
|`disc_s3b_6c_h930_bounded` (L261-277)|`F(32)*2+F(6)` after `j`-loop|720|220|`C` in `j`, `msk`; callees `C`/`U`|
|`disc_hit7_core_bounded` (L281-305)|`rv2<=1,775`+`pa*2`+`el8` entry; `o[44]`+`F(22)`|1,875|150|`CHG` entry/`i9..ia9`/`el8`|
|`vrf(&sp)` (L307-337)|`vrf(0)<=936` then `CHG(sp,1)` before `rv2<=1,775`+`e7f`|1,825|261|`CHG` entry, L330, `F(1024)`, `CK`|
|`p0_discover_advice_h930` (L341-371)|`F(18)+F(19)+r(9..18)`; `sm<=422`|920|260|`CHG` in `k1`/`ki`/`lv`/`q`|
**Worst-case global bound:** `max_nonmem = 3,065` asm insns (`<= 3,970` C exprs) `<= 8,192` (**>= 2.06x** spare); `max_mem = 261` asm mem ops (`<= 591` explicit refs; `<= 1,738` all-locals-spilled) `<= 2,048`. All `6` `preproc_subword_*` rows inherit `M_off = 2,048*(2^50+1,024)+2^15+256`.
### 6.3 Line-by-Line Startup + Verifier Derivation (`preproc_startup_*`)
1. **`v86_startup_init()` (AppA, `objdump -d hu_d7_Oz.o`, `72` static insns):** `32` straight-line pre-loop insns (`11` mem: `3 s1_c, 3 S0_c, 3 S1_c, 1 maj32_c, 1 ch32_c`, `5 add32, 19 sub32` on compile-time `V86_CORE_*` + `IV_256.w0/w2`) + `for(ln=0;ln<64;ln++)` (`64 * 33 = 2,112` insns, `0` mem; scalar `m0..m5`) + `7` post-loop insns (`6` mem: stores `NL64_0..5`) = **`2,151` insns, `17` mem ops**.
2. **`h930_verify_hit7_advice()` = `vrf(0)` (AppC L307-330, `gcc-13 -Oz -fno-ipa-cp`, exits at `if(!sp)R 0;`):** `380` non-loop insns (`99` mem: checks `R1..R13`, `K39[18]`, `VA[22..23]`) + `F(i,22)` (`22*8=176` insns, `66` mem) + `for(r=17..12)` (`6*48=288` insns, `72` mem) + `for(r=11..8)` (`4*23=92` insns, `24` mem) = **`936` insns, `261` mem ops**.
3. **Combined:** **`3,087` non-mem ops `<< 2^20 = 1,048,576` (`339x` headroom)**; **`278` word ops `<< 2^15 = 32,768` (`117x` headroom)**.
## 7. Static Site Matrix (`Table 8.1A`)
|Site|Mult|d|wb|Prims|
|---|---:|---:|---:|---|
|AUDIT_qi_2bit_xor|117504000|0|0|1x1|
|AUDIT_s3b_4way_dispatch|306000|0|0|1a4 1o2|
|CAP_B25_000_post|18300040|1|0|1a2 1x13|
|CAP_B25_001_post|18300040|1|0|1a2 1x14|
|CAP_B25_010_post|18300040|1|0|1a2 1x13|
|CAP_B25_011_post|18300040|1|0|1a2 1x14|
|CAP_B25_100_post|18300040|1|0|1a2 1x13|
|CAP_B25_101_post|18300040|1|0|1a2 1x14|
|CAP_B25_110_post|18300040|1|0|1a2 1x13|
|CAP_B25_111_post|18300040|1|0|1a2 1x14|
|CAP_BM_att+loop|50400001|100800002*|0|1o17|
|CAP_BM_post|50400000|3|0|1a19 1o3 1x82|
|CAP_CLAW_post|991000|9|457|16o1 1o7 32+11 32a4 32-13 32x19 8o1|
|CAP_D19_post|1049000|1|88|0|
|CAP_F10PRE_post|1116000|1|0|1a1 32-2|
|CAP_F10_HIT_att|3001|1|0|32<1|
|CAP_F10_HIT_post|3000|1|32|1a2 1x6 32+3 32a3 32-8 32x11|
|CAP_F25_000_post|35700040|1|0|1a8 1x30|
|CAP_F25_001_post|35700040|1|0|1a8 1x30|
|CAP_F25_010_post|35700040|1|0|1a8 1x33|
|CAP_F25_011_post|35700040|1|0|1a8 1x33|
|CAP_F25_100_post|35700040|1|0|1a8 1x33|
|CAP_F25_101_post|35700040|1|0|1a8 1x37|
|CAP_F25_110_post|35700040|1|0|1a8 1x32|
|CAP_F25_111_post|35700040|1|0|1a8 1x36|
|CAP_F29_000_post|8925040|1|0|1a6 1o2 1x34|
|CAP_F29_001_post|8925040|1|0|1a6 1o2 1x36|
|CAP_F29_010_post|8925040|1|0|1a6 1o2 1x34|
|CAP_F29_011_post|8925040|1|0|1a6 1o2 1x36|
|CAP_F29_100_post|8925040|1|0|1a6 1o2 1x34|
|CAP_F29_101_post|8925040|1|0|1a6 1o2 1x36|
|CAP_F29_110_post|8925040|1|0|1a6 1o2 1x34|
|CAP_F29_111_post|8925040|1|0|1a6 1o2 1x36|
|CAP_F9_post|991000|0|0|32-1|
|CAP_FL_H7_att|306001|1|0|32<1|
|CAP_FL_H7_post|306000|22|1544|16a17 16o6 16x13 1o7 32+1 8o1|
|CAP_G1_att|33|1|0|32<1|
|CAP_G1_post|32|17|2435|16o1 1o7 32+15 32a15 32o1 32-72 32x66 64o3 64x1 8o1|
|CAP_PUSH_att+loop|1613001|1613001*|0|1o17 8a1 8-1|
|CAP_PUSH_post|1613000|10|1|32-1|
|CAP_R17_FB_post|496000|7|18|0|
|CAP_R17_NC_post|496000|1|0|0|
|CAP_RU4S2_post|8390000|0|2|1a6 1o2 1x69|
|CAP_S18_CHK_att|501|1|0|32<1|
|CAP_S18_CHK_post|500|10|289|32+7 32a4 32-11 32x21|
|CAP_S1_SLW_att|20001|1|0|32<1|
|CAP_S1_SLW_post|20000|0|32|32+1|
|CAP_S2Y_post|8920000|1|0|16+2 1a18 1o8 1x80 32-1 32x2|
|CAP_S3LANE_att+loop|1023001|1023001*|0|1o7|
|CAP_S3LANE_post|1023000|1|8|1a4 1o10 8a1 8-1|
|CAP_S3MASK_att+loop|3110001|3110001*|0|32o2|
|CAP_S3MASK_post|3110000|6|0|16o1 1o7 1x1 32+4 32a1 32o6 32-3 32x2 8!=1 8o1|
|CAP_S3_KP_att|558001|1|0|32<1|
|CAP_S3_KP_post|558000|2|104|32+1|
|EXIT_bm_while|117504000|1|0|1o7|
|EXIT_push_while|6291456|1|0|1o7|
|EXIT_s3lane_while|558000|1|0|1o7|
|FN_commit_h7_bank|1224020|5|200|8=3|
|FN_compress39_b0_w15_reg|98304|0|0|32+206 32a46 32x233|
|FN_compress39_reg|64|0|0|32+350 32a78 32x443|
|FN_d19_recon_and_claw|1049000|0|64|1a13 1x121 32o1|
|FN_dec_hi_B25_000|1|142694*|8960|32=280 32-279|
|FN_dec_hi_B25_001|1|142694*|8960|32=280 32-279|
|FN_dec_hi_B25_010|1|142694*|8960|32=280 32-279|
|FN_dec_hi_B25_011|1|142694*|8960|32=280 32-279|
|FN_dec_hi_B25_100|1|142694*|8960|32=280 32-279|
|FN_dec_hi_B25_101|1|142694*|8960|32=280 32-279|
|FN_dec_hi_B25_110|1|142694*|8960|32=280 32-279|
|FN_dec_hi_B25_111|1|142694*|8960|32=280 32-279|
|FN_dec_hi_BM|1|392987|24608|32=770 32-769|
|FN_dec_hi_CLAW|1|7731|480|32=16 32-15|
|FN_dec_hi_D19|1|8186|512|32=17 32-16|
|FN_dec_hi_F10PRE|1|8707|544|32=18 32-17|
|FN_dec_hi_F25_000|1|278365*|17440|32=545 32-544|
|FN_dec_hi_F25_001|1|278365*|17440|32=545 32-544|
|FN_dec_hi_F25_010|1|278365*|17440|32=545 32-544|
|FN_dec_hi_F25_011|1|278365*|17440|32=545 32-544|
|FN_dec_hi_F25_100|1|278365*|17440|32=545 32-544|
|FN_dec_hi_F25_101|1|278365*|17440|32=545 32-544|
|FN_dec_hi_F25_110|1|278365*|17440|32=545 32-544|
|FN_dec_hi_F25_111|1|278365*|17440|32=545 32-544|
|FN_dec_hi_F29_000|1|69594*|4384|32=137 32-136|
|FN_dec_hi_F29_001|1|69594*|4384|32=137 32-136|
|FN_dec_hi_F29_010|1|69594*|4384|32=137 32-136|
|FN_dec_hi_F29_011|1|69594*|4384|32=137 32-136|
|FN_dec_hi_F29_100|1|69594*|4384|32=137 32-136|
|FN_dec_hi_F29_101|1|69594*|4384|32=137 32-136|
|FN_dec_hi_F29_110|1|69594*|4384|32=137 32-136|
|FN_dec_hi_F29_111|1|69594*|4384|32=137 32-136|
|FN_dec_hi_F9|1|7731|480|32=16 32-15|
|FN_dec_hi_PUSH|1|12581|768|32=25 32-24|
|FN_dec_hi_R17_FB|1|3873|224|32=8 32-7|
|FN_dec_hi_R17_NC|1|3873|224|32=8 32-7|
|FN_dec_hi_RU4S2|1|65425|4096|32=129 32-128|
|FN_dec_hi_S2Y|1|69555|4352|32=137 32-136|
|FN_dec_hi_S3LANE|1|7982|480|32=16 32-15|
|FN_dec_hi_S3MASK|1|24254|1504|32=48 32-47|
|FN_e8_stage2_hit7_4hi|991000|3|0|1o3 32-10 8+6|
|FN_fin_one_byte|285600000|8|0|0|
|FN_flush_partial_if_nonempty|384|12|72|1a4 1o32 32s8 8s16|
|FN_h930_drain_one_corner|1836000|190|192|1o483 8o1|
|FN_h930_s2_eval_28f_r17|496000|115|352|16a106 16o65 16x314 1a1 1x5 32a100 32o65 32x326|
|FN_h930_s2_eval_pair|1983000|73|160|16a84 16o33 16x277 1a0 1x2 32a81 32o33 32x283|
|FN_h930_s2_fin_6b|47600000|6|0|0|
|FN_h930_s3b_6c_eval|306000|2|0|8+3|
|FN_handle_true_claw|1049000|10|2|32+1 32=1 32-2 32x7|
|FN_init_b0_prefix15_reg|1|0|1504|32+144 32a32 32x188|
|FN_mark_cv_done|32|8|1|0|
|FN_push_bb6_univ_branchless|1613000|21|0|1a172 1o84 1x186 32+3 32a2 32-3 32x6|
|FN_push_h7_raw|4896064|6|50|0|
|FN_push_s1_10a_all8|98304|169|0|1o448 8+72|
|FN_s1_10a_d18_d17_u64_fast|78304|0|512|1a16 1o16 1x24 64a163 64o41 64x463 8+19 8a20 8-1 8x2|
|FN_s1_10a_d18_d17_u64_slow|20000|0|512|1a16 1o16 1x25 64a416 64o48 64x1029 8+19 8a20 8-1 8x2|
|FN_s2_prep_hi6_x2|1982000|0|0|16a10 16o4 16x61 32a3 32o1 32x39 8a7 8o3 8x22|
|FN_s2_prep_lo5|991000|0|0|16a10 16x34 8a10 8x34|
|FN_s2y_any_hit_loop|8920000|2|1|1a4 1o17 8a1 8o1 8-1|
|FN_s2y_any_hoist_6b|47600000|2|0|0|
|FN_s2y_r6_nz8|53520000|2|0|1o7|
|FN_stage3_check_y|558000|2|0|1a12 1o14 1x9 32+1 32a5 32o9 32-2 8a45 8o25 8-1 8x104|
|FN_step18_ok|500|3|0|1o1 32+7 32!=4 32-3 32x4|
|FN_v86_run_online_window|1|1082497|76591940|16+196608 16<98688 1a688133 1o393216 1x98304 32+786816 32a294912 32o98304 32-196608 32<385 32x1081344 8+196608 8=294912 8<98304|
|MX_h930_s3b_6c_q0_q3|306000|0|3168|16a1034 16o954 16x2884|
|RIP8_T0_T7_B25_000|1|36457038*|0|0|
|RIP8_T0_T7_B25_001|1|36457038*|0|0|
|RIP8_T0_T7_B25_010|1|36457038*|0|0|
|RIP8_T0_T7_B25_011|1|36457038*|0|0|
|RIP8_T0_T7_B25_100|1|36457038*|0|0|
|RIP8_T0_T7_B25_101|1|36457038*|0|0|
|RIP8_T0_T7_B25_110|1|36457038*|0|0|
|RIP8_T0_T7_B25_111|1|36457038*|0|0|
|RIP8_T0_T7_BM|1|100406258|0|0|
|RIP8_T0_T7_CLAW|1|1974264|0|0|
|RIP8_T0_T7_D19|1|2089811|0|0|
|RIP8_T0_T7_F10PRE|1|2223288|0|0|
|RIP8_T0_T7_F25_000|1|71121101*|0|0|
|RIP8_T0_T7_F25_001|1|71121101*|0|0|
|RIP8_T0_T7_F25_010|1|71121101*|0|0|
|RIP8_T0_T7_F25_011|1|71121101*|0|0|
|RIP8_T0_T7_F25_100|1|71121101*|0|0|
|RIP8_T0_T7_F25_101|1|71121101*|0|0|
|RIP8_T0_T7_F25_110|1|71121101*|0|0|
|RIP8_T0_T7_F25_111|1|71121101*|0|0|
|RIP8_T0_T7_F29_000|1|17780280*|0|0|
|RIP8_T0_T7_F29_001|1|17780280*|0|0|
|RIP8_T0_T7_F29_010|1|17780280*|0|0|
|RIP8_T0_T7_F29_011|1|17780280*|0|0|
|RIP8_T0_T7_F29_100|1|17780280*|0|0|
|RIP8_T0_T7_F29_101|1|17780280*|0|0|
|RIP8_T0_T7_F29_110|1|17780280*|0|0|
|RIP8_T0_T7_F29_111|1|17780280*|0|0|
|RIP8_T0_T7_F9|1|1974264|0|0|
|RIP8_T0_T7_PUSH|1|3213405|0|0|
|RIP8_T0_T7_R17_FB|1|988133|0|0|
|RIP8_T0_T7_R17_NC|1|988133|0|0|
|RIP8_T0_T7_RU4S2|1|16714459|0|0|
|RIP8_T0_T7_S2Y|1|17770320|0|0|
|RIP8_T0_T7_S3LANE|1|2038014|0|0|
|RIP8_T0_T7_S3MASK|1|6195709|0|0|
|S0_outer_driver|1|2|256|1s3 32=1 64+5 64!=4 64<8|
## 8. Yield Panel (`n=4,096`, `H4`/`H6`)
`seeds 4001..8096` (`w600` SHA `bcb029de...`, `verify_h931_d7.py`): `mean=168.813132, sd=15.762362, W_LCB=165.524224 -> G_WIN=723,205,718,427,103,133`, `0` aborts across all `36` hard caps (`4-seed 21/21` exact parity vs unmodified `h931_appA.c`).
## 9. Heuristics (`H1`-`H7`), Attribution & Sensitivity
- `H1`: Exact rational `P5a_T1=2^-67.714634` (`0.0 b` gap) transfers via stage factorization.
- `H2`: 4-plane `W_9` introduces no material Steps `18..38` bias.
- `H3`: All `16` strong R26 classes transfer proportionally (`50/50` `b31`).
- `H4`: `E[W_SW]>=165.524224`, `0` aborts across all `36` hard caps (`M=16@0.01, B=500`, `ov<2^-82.5`).
- `H5`: AppC + AppA verify `176 B` tape + `88 B` literals in `B_pre=233489717822922226712519104` & `998,088 B <= 1 MiB` (`gcc-13 (Ubuntu 13.4.0-10ubuntu1.1) 13.4.0 -Oz`).
- `H6`: Fixed-horizon `4,096`-SW panel (`alpha=0.01, M=16`) + exact `P5a`.
- `H7`: PRF premise (`100x=80.747463270135`, `1,000x=80.747740551967`, breakdown=`88.115535627114`).
Credited derivative of `0xplemonade`'s `Double-Claw H931` (`ad076c8f`, PR `#3822`), Dariia Porechna (`ef0e26f8`), Jeremy Benisek, mitchuski (`8f0b8121`), soispoke (`7178e6ba`), `e4d076e9`, `v6.1`-`v9.3`, and `D1b`-`D6` + `CB10`.
|Scenario|`time_log2`|Delta|
|---|---:|---:|
|Claimed|`80.747432642760`|+0.000000|
|`MP-EB 1w .005/.01`|`80.741101894568/80.738952971226`|—|
|`t99`|`80.724527359193`|-0.022905|
|`B_pre` 2x/`2^88`|`80.750239571715/80.748346830295`|—|
|`H7` `100x`/`1000x`|`80.747463270135/80.747740551967`|—|
|`H7` breakdown|`88.115535627114`|+7.368103|
## Appendix A (`h931_appA_d7.c`, `330,813 B`, `319f35481c037670eeec339895efd173cca53a3aa9bf441744895e7b3fd129f5`)
```c
/* H930 Hit7_EL8SWAP Freestanding C99 Double-Claw Engine (<=1 MiB RAM,nm -u = independent_uniform_random256 ONLY). */
#ifndef H930_HIT7_ENGINE_H
#define H930_HIT7_ENGINE_H
#include <stdint.h>
#ifndef H930_CORE_HIT7_H
#define H930_CORE_HIT7_H
#define V10_CORE_CONFIG_VERIFIED 1u
#define V10_CORE_IS_FULL39 1u
#define H930_USE_ALL_S3 1u
#define H930_N_PAIRS 3u
#define H930_USE_6C_S3B 1u
#define H930_USE_D25 0u
#define V86_CORE_NAME "hit7_el8swap_e200_p0m9"
#define V86_ADVICE_BYTES 176u
#define V86_ADV_MEM64_INIT { 0xe00400002013fe40ULL,0x5388f6c6569d0beaULL,0x9835a0f05e2db960ULL,0x8a4d80cb479a59f1ULL,0xb8105c515b55a100ULL,0xfe24c323992ddd74ULL,0xe0f43016538d83d9ULL,0x7d7caace3b283423ULL,0x8febcbbeafffc9feULL,0xc647ca46c045ca46ULL,0xcfa71a15b079c1a7ULL,0x907dc1a7542b7058ULL,0x542b5258fbcdc570ULL,0xfac58d717856f806ULL,0x8aa1c091eeffe000ULL,0xebfbc9a8ffdfd000ULL,0x01186a4100082040ULL,0x0602000000100040ULL,0x76fa89833ffe3c0fULL,0x00070c050000028fULL,0x000710050000026fULL,0x00070bc506020000ULL,0x0000000000000000ULL,0x0000000000000000ULL }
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
#define V86_S18_E_MASK 0x01186a41u
#define V86_S18_E_VAL 0x00082040u
#define V86_S18_A_MASK 0x06020000u
#define V86_S18_A_VAL 0x06020000u
#define V86_S18_DE19_TGT 0x00100040u
#define V86_S18_DA19_TGT 0x00000000u
#define V86_DM8 0x80000000u
#define V86_DM9 0xeeffe000u
#define V86_DM10 0x80000000u
#define V86_DM11 0xebfbc9a8u
#define V86_DM12 0xffdfd000u
#define H930_G_WIN_LO 0x0a0957c4ea60ef9dULL
#define V86_W_CV_WIN 98304u
#define V86_CAP_S1_SLW 20000u
#define H930_CAP_FL_H7 306000u
#define V86_CAP_S3_KP 558000u
#define V86_CAP_F10_HIT 3000u
#define V86_CAP_S18_CHK 500u
#define V10_CAP_S18_CHK_COUNTER_ID 1u
#define V86_CAP_G1 32u
#define V10_TARGET_COMPRESSIONS (2u * V86_CAP_G1)
#define LFSR5_L_PUSH 23u
#define LFSR5_HI_PUSH 52032u
#define LFSR6_L_BM 32u
#define LFSR6_HI_BM 800000u
#define LFSR6_L_RU4S2 17u
#define LFSR6_HI_RU4S2 133174u
#define LFSR5_L_D19 12u
#define LFSR5_HI_D19 33838u
#define LFSR5_L_F9 22u
#define LFSR5_HI_F9 31967u
#define LFSR5_L_CLAW 22u
#define LFSR5_HI_CLAW 31967u
#define LFSR6_L_FIN25 19u
#define LFSR6_HI_FIN25 4530158u
#define LFSR6_L_FIN29 30u
#define LFSR6_HI_FIN29 1132539u
#define LFSR5_L_R17_NC 16u
#define LFSR5_HI_R17_NC 16000u
#define LFSR5_L_R17_FB 16u
#define LFSR5_HI_R17_FB 16000u
#define LFSR5_L_S2Y 2u
#define LFSR5_HI_S2Y 287741u
#define LFSR5_L_F10PRE 16u
#define LFSR5_HI_F10PRE 36000u
#define LFSR5_L_S3LANE 16u
#define LFSR5_HI_S3LANE 33000u
#define LFSR5_L_S3MASK 15u
#define LFSR5_HI_S3MASK 100322u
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
#if V86_ADVICE_BYTES != 176u
#error "176 B advice tape"
#endif
typedef uint8_t u1;typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef uint64_t u128_v __attribute__((vector_size(16)));typedef uint64_t u256_v __attribute__((vector_size(32)));typedef union{u128_v v;struct{u64 w0,w1;};}u128_t;typedef union{u256_v v;struct{u64 w0,w1,w2,w3;};}u256_t;typedef struct{u16 lo;u8 hi;}u24_t;typedef struct{u32 lo;u16 hi;}u48_t;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define _k ALWAYS_INLINE
#define LOCAL_NOINLINE static __attribute__((noinline))
#define _l LOCAL_NOINLINE
#define LOCAL_NOINLINE_COLD static __attribute__((noinline,cold))
#define NOINLINE __attribute__((noinline))
#define V86_NOT_FOUND 0
#define V86_FOUND 1
#define V86_CAP_ABORT 3
extern void independent_uniform_random256(u256_t*out);typedef struct{u64 cvs_run,s1_slow,s1_pushes,flushes_h7;u64 s15_bm_checks,ru4_s2_checks,d19_hits,f9_hits,claws;u64 fin23_hits,fin25_hits,fin29_hits,s2y_lanes,f10_pre_hits;u64 r17_nc_hits,r17_r18_hits,r17_fb_hits;u64 s3_kp_calls,s3_lane_trips,s3_mask_evals;u64 f10_hits,s17_hits,s18_ok_hits,g1_hits,cap_aborts;}v86_stats_t;void v86_startup_init(void);int v86_run_online_window(void);int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]);
#ifdef V86_ENABLE_STATS
void v86_get_stats(v86_stats_t*out);
#endif
_k u1 not1(u1 a){return(u1)((a^1u)&1u);}_k u1 x1(u1 a,u1 b){return(u1)((a^b)&1u);}_k u1 a1(u1 a,u1 b){return(u1)((a&b)&1u);}_k u1 o1(u1 a,u1 b){return(u1)((a|b)&1u);}_k u1 select1(u1 s,u1 a,u1 b){return s?a:b;}_k u8 add8(u8 a,u8 b){return(u8)(a+b);}_k u8 sub8(u8 a,u8 b){return(u8)(a-b);}_k u8 x8(u8 a,u8 b){return(u8)(a^b);}_k u8 xn8(u8 a,u8 b){return(u8)(~(a^b));}_k u8 a8(u8 a,u8 b){return(u8)(a&b);}_k u8 o8(u8 a,u8 b){return(u8)(a|b);}_k u8 n8(u8 a){return(u8)(~a);}_k u8 b8(u1 bit){return(u8)(0u-(u8)(bit&1u));}_k u8 select8(u1 s,u8 a,u8 b){return s?a:b;}_k u16 add16(u16 a,u16 b){return(u16)(a+b);}_k u16 sub16(u16 a,u16 b){return(u16)(a-b);}_k u16 x16(u16 a,u16 b){return(u16)(a^b);}_k u16 xn16(u16 a,u16 b){return(u16)(~(a^b));}_k u16 a16(u16 a,u16 b){return(u16)(a&b);}_k u16 o16(u16 a,u16 b){return(u16)(a|b);}_k u16 n16(u16 a){return(u16)(~a);}_k u16 b16(u1 bit){return(u16)(0u-(u16)(bit&1u));}_k u16 select16(u1 s,u16 a,u16 b){return s?a:b;}_k u32 add32(u32 a,u32 b){return a+b;}_k u32 sub32(u32 a,u32 b){return a-b;}_k u32 x32(u32 a,u32 b){return a^b;}_k u32 xn32(u32 a,u32 b){return~(a^b);}_k u32 a32(u32 a,u32 b){return a&b;}_k u32 o32(u32 a,u32 b){return a|b;}_k u32 n32(u32 a){return~a;}_k u32 b32(u1 bit){return 0u-(u32)(bit&1u);}_k u32 select32(u1 s,u32 a,u32 b){return s?a:b;}_k u64 add64(u64 a,u64 b){return a+b;}_k u64 sub64(u64 a,u64 b){return a-b;}_k u64 x64(u64 a,u64 b){return a^b;}_k u64 xn64(u64 a,u64 b){return~(a^b);}_k u64 a64(u64 a,u64 b){return a&b;}_k u64 o64(u64 a,u64 b){return a|b;}_k u64 n64(u64 a){return~a;}_k u64 b64(u1 bit){return 0ULL-(u64)(bit&1u);}_k u64 select64(u1 s,u64 a,u64 b){return s?a:b;}_k u1 nz8_u1(u8 x){return o1(o1(o1((u1)(x&1u),(u1)((x>>1u)&1u)),o1((u1)((x>>2u)&1u),(u1)((x>>3u)&1u))),o1(o1((u1)((x>>4u)&1u),(u1)((x>>5u)&1u)),o1((u1)((x>>6u)&1u),(u1)((x>>7u)&1u))));}_k u1 nz16_u1(u16 x){return nz8_u1(o8((u8)x,(u8)(x>>8u)));}_k u1 nz32_u1(u32 x){return nz16_u1(o16((u16)x,(u16)(x>>16u)));}_k u1 nz64_u1(u64 x){return nz32_u1(o32((u32)x,(u32)(x>>32u)));}_k u8 ctz8_u1(u8 n){u1 b0=(u1)(n&1u),b1=(u1)((n>>1u)&1u),b2=(u1)((n>>2u)&1u),b3=(u1)((n>>3u)&1u);u1 b4=(u1)((n>>4u)&1u),b5=(u1)((n>>5u)&1u),b6=(u1)((n>>6u)&1u);u1 q1=b0,q2=o1(q1,b1),q3=o1(q2,b2),q4=o1(q3,b3),q5=o1(q4,b4),q6=o1(q5,b5),q7=o1(q6,b6);u1 r2=not1(q4);u1 r1=o1(a1(not1(q2),q4),not1(q6));u1 r0=o1(o1(a1(not1(q1),b1),a1(not1(q3),b3)),o1(a1(not1(q5),b5),not1(q7)));return(u8)((u8)r0|((u8)r1<<1u)|((u8)r2<<2u));}_k u32 ctz32_v86(u32 x){return(u32)__builtin_ctz(x);}_k u64 pk2(u32 lo,u32 hi){return(u64)lo|((u64)hi<<32u);}_k u32 flip_bit30_const(u32 x){return x^0x40000000u;}_k u16 pack11_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10){return(u16)(((u16)b0<<0u)|((u16)b1<<1u)|((u16)b2<<2u)|((u16)b3<<3u)|((u16)b4<<4u)|((u16)b5<<5u)|((u16)b6<<6u)|((u16)b7<<7u)|((u16)b8<<8u)|((u16)b9<<9u)|((u16)b10<<10u));}_k u32 pack32_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){return((u32)b0<<0u)|((u32)b1<<1u)|((u32)b2<<2u)|((u32)b3<<3u)|((u32)b4<<4u)|((u32)b5<<5u)|((u32)b6<<6u)|((u32)b7<<7u)|((u32)b8<<8u)|((u32)b9<<9u)|((u32)b10<<10u)|((u32)b11<<11u)|((u32)b12<<12u)|((u32)b13<<13u)|((u32)b14<<14u)|((u32)b15<<15u)|((u32)b16<<16u)|((u32)b17<<17u)|((u32)b18<<18u)|((u32)b19<<19u)|((u32)b20<<20u)|((u32)b21<<21u)|((u32)b22<<22u)|((u32)b23<<23u)|((u32)b24<<24u)|((u32)b25<<25u)|((u32)b26<<26u)|((u32)b27<<27u)|((u32)b28<<28u)|((u32)b29<<29u)|((u32)b30<<30u)|((u32)b31<<31u);}_k u64 pack64_32u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){u32 lo=pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);return(u64)lo;}_k u64 dup2_lo32_to_64(u32 v){u64 r=0ULL;r|=((u64)((v>>0u)&1u)<<0u)|((u64)((v>>0u)&1u)<<1u);r|=((u64)((v>>1u)&1u)<<2u)|((u64)((v>>1u)&1u)<<3u);r|=((u64)((v>>2u)&1u)<<4u)|((u64)((v>>2u)&1u)<<5u);r|=((u64)((v>>3u)&1u)<<6u)|((u64)((v>>3u)&1u)<<7u);r|=((u64)((v>>4u)&1u)<<8u)|((u64)((v>>4u)&1u)<<9u);r|=((u64)((v>>5u)&1u)<<10u)|((u64)((v>>5u)&1u)<<11u);r|=((u64)((v>>6u)&1u)<<12u)|((u64)((v>>6u)&1u)<<13u);r|=((u64)((v>>7u)&1u)<<14u)|((u64)((v>>7u)&1u)<<15u);r|=((u64)((v>>8u)&1u)<<16u)|((u64)((v>>8u)&1u)<<17u);r|=((u64)((v>>9u)&1u)<<18u)|((u64)((v>>9u)&1u)<<19u);r|=((u64)((v>>10u)&1u)<<20u)|((u64)((v>>10u)&1u)<<21u);r|=((u64)((v>>11u)&1u)<<22u)|((u64)((v>>11u)&1u)<<23u);r|=((u64)((v>>12u)&1u)<<24u)|((u64)((v>>12u)&1u)<<25u);r|=((u64)((v>>13u)&1u)<<26u)|((u64)((v>>13u)&1u)<<27u);r|=((u64)((v>>14u)&1u)<<28u)|((u64)((v>>14u)&1u)<<29u);r|=((u64)((v>>15u)&1u)<<30u)|((u64)((v>>15u)&1u)<<31u);r|=((u64)((v>>16u)&1u)<<32u)|((u64)((v>>16u)&1u)<<33u);r|=((u64)((v>>17u)&1u)<<34u)|((u64)((v>>17u)&1u)<<35u);r|=((u64)((v>>18u)&1u)<<36u)|((u64)((v>>18u)&1u)<<37u);r|=((u64)((v>>19u)&1u)<<38u)|((u64)((v>>19u)&1u)<<39u);r|=((u64)((v>>20u)&1u)<<40u)|((u64)((v>>20u)&1u)<<41u);r|=((u64)((v>>21u)&1u)<<42u)|((u64)((v>>21u)&1u)<<43u);r|=((u64)((v>>22u)&1u)<<44u)|((u64)((v>>22u)&1u)<<45u);r|=((u64)((v>>23u)&1u)<<46u)|((u64)((v>>23u)&1u)<<47u);r|=((u64)((v>>24u)&1u)<<48u)|((u64)((v>>24u)&1u)<<49u);r|=((u64)((v>>25u)&1u)<<50u)|((u64)((v>>25u)&1u)<<51u);r|=((u64)((v>>26u)&1u)<<52u)|((u64)((v>>26u)&1u)<<53u);r|=((u64)((v>>27u)&1u)<<54u)|((u64)((v>>27u)&1u)<<55u);r|=((u64)((v>>28u)&1u)<<56u)|((u64)((v>>28u)&1u)<<57u);r|=((u64)((v>>29u)&1u)<<58u)|((u64)((v>>29u)&1u)<<59u);r|=((u64)((v>>30u)&1u)<<60u)|((u64)((v>>30u)&1u)<<61u);r|=((u64)((v>>31u)&1u)<<62u)|((u64)((v>>31u)&1u)<<63u);return r;}_k u128_t dup2_u64_to_u128(u64 v){u128_t r;r.v=(u128_v){dup2_lo32_to_64((u32)v),dup2_lo32_to_64((u32)(v>>32u))};return r;}_k u24_t u24_mk(u16 lo,u8 hi){return(u24_t){lo,hi};}_k u24_t u24_x(u24_t a,u24_t b){return(u24_t){x16(a.lo,b.lo),x8(a.hi,b.hi)};}_k u24_t u24_a(u24_t a,u24_t b){return(u24_t){a16(a.lo,b.lo),a8(a.hi,b.hi)};}_k u24_t u24_o(u24_t a,u24_t b){return(u24_t){o16(a.lo,b.lo),o8(a.hi,b.hi)};}_k u24_t u24_n(u24_t a){return(u24_t){n16(a.lo),n8(a.hi)};}_k u24_t u24_b(u1 bit){return(u24_t){b16(bit),b8(bit)};}_k u24_t dup8_24(u8 x){return(u24_t){(u16)((u16)x|((u16)x<<8u)),x};}_k u48_t u48_mk(u32 lo,u16 hi){return(u48_t){lo,hi};}_k u48_t u48_x(u48_t a,u48_t b){return(u48_t){x32(a.lo,b.lo),x16(a.hi,b.hi)};}_k u48_t u48_xn(u48_t a,u48_t b){return(u48_t){xn32(a.lo,b.lo),xn16(a.hi,b.hi)};}_k u48_t u48_a(u48_t a,u48_t b){return(u48_t){a32(a.lo,b.lo),a16(a.hi,b.hi)};}_k u48_t u48_o(u48_t a,u48_t b){return(u48_t){o32(a.lo,b.lo),o16(a.hi,b.hi)};}_k u48_t u48_n(u48_t a){return(u48_t){n32(a.lo),n16(a.hi)};}_k u48_t u48_b(u1 bit){return(u48_t){b32(bit),b16(bit)};}_k u48_t dup24_48(u24_t v){u32 lo=(u32)v.lo|((u32)v.hi<<16u)|((u32)(v.lo&0xffu)<<24u);u16 hi=(u16)((v.lo>>8u)|((u16)v.hi<<8u));return(u48_t){lo,hi};}_k u48_t dup8_48(u8 x){return dup24_48(dup8_24(x));}_k u48_t u48_shr8(u48_t v){return(u48_t){(v.lo>>8u)|((u32)(v.hi&0xffu)<<24u),(u16)(v.hi>>8u)};}_k u8 u48_byte0(u48_t v){return(u8)(v.lo&0xffu);}_k u128_t u128_mk2(u64 a,u64 b){u128_t r;r.v=(u128_v){a,b};return r;}_k u128_t u128_zero(void){return u128_mk2(0ULL,0ULL);}_k u128_t u128_bcast(u1 bit){u64 m=b64(bit);return u128_mk2(m,m);}_k u128_t u128_not(u128_t a){u128_t r;r.v=~a.v;return r;}_k u128_t u128_xor(u128_t a,u128_t b){u128_t r;r.v=a.v^b.v;return r;}_k u128_t u128_and(u128_t a,u128_t b){u128_t r;r.v=a.v&b.v;return r;}_k u128_t u128_or(u128_t a,u128_t b){u128_t r;r.v=a.v|b.v;return r;}_k u1 u128_nz(u128_t v){return nz64_u1(o64(v.w0,v.w1));}_k u256_t u256_mk4(u64 a,u64 b,u64 c,u64 d){u256_t r;r.v=(u256_v){a,b,c,d};return r;}_k u256_t u256_zero(void){return u256_mk4(0ULL,0ULL,0ULL,0ULL);}_k u256_t u256_xor(u256_t a,u256_t b){u256_t r;r.v=a.v^b.v;return r;}_k u1 u256_nz(u256_t v){return nz64_u1(o64(o64(v.w0,v.w1),o64(v.w2,v.w3)));}_k u256_t add256(u256_t a,u64 imm){u64 s0=add64(a.w0,imm),c0=(u64)(s0<a.w0);u64 s1=add64(a.w1,c0),c1=(u64)(s1<a.w1);u64 s2=add64(a.w2,c1),c2=(u64)(s2<a.w2);u64 s3=add64(a.w3,c2);return u256_mk4(s0,s1,s2,s3);}_k u1 uorder256_lt(u256_t a,u256_t b){u1 n3=(u1)(a.w3!=b.w3),l3=(u1)(a.w3<b.w3);u1 n2=(u1)(a.w2!=b.w2),l2=(u1)(a.w2<b.w2);u1 n1=(u1)(a.w1!=b.w1),l1=(u1)(a.w1<b.w1);u1 l0=(u1)(a.w0<b.w0);return select1(n3,l3,select1(n2,l2,select1(n1,l1,l0)));}_k u32 rotr32(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}_k u32 S0_c(u32 x){return x32(x32(rotr32(x,2u),rotr32(x,13u)),rotr32(x,22u));}_k u32 S1_c(u32 x){return x32(x32(rotr32(x,6u),rotr32(x,11u)),rotr32(x,25u));}_k u32 s0_c(u32 x){return x32(x32(rotr32(x,7u),rotr32(x,18u)),(x>>3u));}_k u32 s1_c(u32 x){return x32(x32(rotr32(x,17u),rotr32(x,19u)),(x>>10u));}_k u32 ch32_c(u32 e,u32 f,u32 g){return x32(g,a32(e,x32(f,g)));}_k u32 maj32_c(u32 a,u32 b,u32 c){return x32(b,a32(x32(a,b),x32(b,c)));}_k u1 f8_ok(u32 w){u1 b31=(u1)((w>>31u)&1u);return a1(not1(x1(x1((u1)((w>>20u)&1u),(u1)((w>>16u)&1u)),b31)),a1(not1(x1(x1((u1)((w>>10u)&1u),(u1)((w>>27u)&1u)),b31)),not1(x1(x1((u1)((w>>3u)&1u),(u1)((w>>14u)&1u)),b31))));}_k u1 f10_ok(u32 w){return f8_ok(w);}_k u1 f9_ok(u32 w){return(u1)(sub32(s0_c(add32(w,V86_DW9)),s0_c(w))==V86_F9_TGT);}u64 V86_ADV_MEM64[24]=V86_ADV_MEM64_INIT;static const u256_t IV_256={.v={0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL}};static const u256_t G_WIN_256={.v={H930_G_WIN_LO,0ULL,0ULL,0ULL}};static u32 S1_W14,S1_W15,C_BASE,E7_BASE,C_E6_BASE,C_W11,CA3_BASE,C18_BASE,C_KP_BASE;static u32 C_G17,CONST_C9,CONST_CX0,CONST_IVE_K38,CONST_IVA_K38;static u64 NL64_0,NL64_1,NL64_2,NL64_3,NL64_4,NL64_5;static u64 S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;typedef struct{u32 lo;u8 hi;u8 v;}lane41_t;typedef struct{lane41_t p0,p1,p2,p3;}blk41x4_t;_k lane41_t lane41_zero(void){return(lane41_t){0u,0u,0u};}_k lane41_t select_lane41(u1 s,lane41_t a,lane41_t b){return(lane41_t){select32(s,a.lo,b.lo),select8(s,a.hi,b.hi),select8(s,a.v,b.v)};}_k blk41x4_t blk41x4_mk4(lane41_t p0,lane41_t p1,lane41_t p2,lane41_t p3){return(blk41x4_t){p0,p1,p2,p3};}static u8 H7_SUB_CUR;static u1 S2C_CUR_DONE;static lane41_t H7_0_L1_P0,H7_0_L1_P1,H7_0_L1_P2;static u1 H7_0_L1_B0,H7_0_L1_B1;static u8 H7_0_BK_MASK;static blk41x4_t H7_0_BK0,H7_0_BK1,H7_0_BK2,H7_0_BK3;static lane41_t H7_1_L1_P0,H7_1_L1_P1,H7_1_L1_P2;static u1 H7_1_L1_B0,H7_1_L1_B1;static u8 H7_1_BK_MASK;static blk41x4_t H7_1_BK0,H7_1_BK1,H7_1_BK2,H7_1_BK3;static lane41_t H7_2_L1_P0,H7_2_L1_P1,H7_2_L1_P2;static u1 H7_2_L1_B0,H7_2_L1_B1;static u8 H7_2_BK_MASK;static blk41x4_t H7_2_BK0,H7_2_BK1,H7_2_BK2,H7_2_BK3;static lane41_t H7_3_L1_P0,H7_3_L1_P1,H7_3_L1_P2;static u1 H7_3_L1_B0,H7_3_L1_B1;static u8 H7_3_BK_MASK;static blk41x4_t H7_3_BK0,H7_3_BK1,H7_3_BK2,H7_3_BK3;static u32 S2C_cw2,S2C_cn2,S2C_cn2_p_cw2,S2C_fib,S2C_a0s,S2C_a1;
static u32 CLAW_ARG_U,CLAW_ARG_M;static u8 S2C_cv_tag;static u32 S3_y,S3_kp;static u8 S3_stream_id;typedef struct{u256_t b0_lo,b0_hi_base;u32 a14,a13,a12,e14,e13;u32 e15_base,a15_base,dab14,def14;u32 hk16,hk17,hk18,k20_w20;u32 w14,w16,w18,w20;u32 w17_base,w19_base,w21_base,w22_base,w23_base;u32 c24,c25,c26,c27,c28,c29;u32 s0_w16,s0_w18,s0_w20;}b0_pref15_t;static b0_pref15_t B0_PREF15;typedef struct{u32 cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9;u1 done;}cv_slot_t;typedef struct{u32 cv3,cv6,cv7;}cv_b0_t;static cv_slot_t CV_SLOT_0,CV_SLOT_1,CV_SLOT_2,CV_SLOT_3,CV_SLOT_4,CV_SLOT_5,CV_SLOT_6,CV_SLOT_7,CV_SLOT_8,CV_SLOT_9,CV_SLOT_10,CV_SLOT_11,CV_SLOT_12,CV_SLOT_13,CV_SLOT_14,CV_SLOT_15,CV_SLOT_16,CV_SLOT_17,CV_SLOT_18,CV_SLOT_19,CV_SLOT_20,CV_SLOT_21,CV_SLOT_22,CV_SLOT_23,CV_SLOT_24,CV_SLOT_25,CV_SLOT_26,CV_SLOT_27,CV_SLOT_28,CV_SLOT_29,CV_SLOT_30,CV_SLOT_31,CV_SLOT_32,CV_SLOT_33,CV_SLOT_34,CV_SLOT_35,CV_SLOT_36,CV_SLOT_37,CV_SLOT_38,CV_SLOT_39,CV_SLOT_40,CV_SLOT_41,CV_SLOT_42,CV_SLOT_43,CV_SLOT_44,CV_SLOT_45,CV_SLOT_46,CV_SLOT_47,CV_SLOT_48,CV_SLOT_49,CV_SLOT_50,CV_SLOT_51,CV_SLOT_52,CV_SLOT_53,CV_SLOT_54,CV_SLOT_55,CV_SLOT_56,CV_SLOT_57,CV_SLOT_58,CV_SLOT_59,CV_SLOT_60,CV_SLOT_61,CV_SLOT_62,CV_SLOT_63,CV_SLOT_64,CV_SLOT_65,CV_SLOT_66,CV_SLOT_67,CV_SLOT_68,CV_SLOT_69,CV_SLOT_70,CV_SLOT_71,CV_SLOT_72,CV_SLOT_73,CV_SLOT_74,CV_SLOT_75,CV_SLOT_76,CV_SLOT_77,CV_SLOT_78,CV_SLOT_79,CV_SLOT_80,CV_SLOT_81,CV_SLOT_82,CV_SLOT_83,CV_SLOT_84,CV_SLOT_85,CV_SLOT_86,CV_SLOT_87,CV_SLOT_88,CV_SLOT_89,CV_SLOT_90,CV_SLOT_91,CV_SLOT_92,CV_SLOT_93,CV_SLOT_94,CV_SLOT_95,CV_SLOT_96,CV_SLOT_97,CV_SLOT_98,CV_SLOT_99,CV_SLOT_100,CV_SLOT_101,CV_SLOT_102,CV_SLOT_103,CV_SLOT_104,CV_SLOT_105,CV_SLOT_106,CV_SLOT_107,CV_SLOT_108,CV_SLOT_109,CV_SLOT_110,CV_SLOT_111,CV_SLOT_112,CV_SLOT_113,CV_SLOT_114,CV_SLOT_115,CV_SLOT_116,CV_SLOT_117,CV_SLOT_118,CV_SLOT_119,CV_SLOT_120,CV_SLOT_121,CV_SLOT_122,CV_SLOT_123,CV_SLOT_124,CV_SLOT_125,CV_SLOT_126,CV_SLOT_127,CV_SLOT_128,CV_SLOT_129,CV_SLOT_130,CV_SLOT_131,CV_SLOT_132,CV_SLOT_133,CV_SLOT_134,CV_SLOT_135,CV_SLOT_136,CV_SLOT_137,CV_SLOT_138,CV_SLOT_139,CV_SLOT_140,CV_SLOT_141,CV_SLOT_142,CV_SLOT_143,CV_SLOT_144,CV_SLOT_145,CV_SLOT_146,CV_SLOT_147,CV_SLOT_148,CV_SLOT_149,CV_SLOT_150,CV_SLOT_151,CV_SLOT_152,CV_SLOT_153,CV_SLOT_154,CV_SLOT_155,CV_SLOT_156,CV_SLOT_157,CV_SLOT_158,CV_SLOT_159,CV_SLOT_160,CV_SLOT_161,CV_SLOT_162,CV_SLOT_163,CV_SLOT_164,CV_SLOT_165,CV_SLOT_166,CV_SLOT_167,CV_SLOT_168,CV_SLOT_169,CV_SLOT_170,CV_SLOT_171,CV_SLOT_172,CV_SLOT_173,CV_SLOT_174,CV_SLOT_175,CV_SLOT_176,CV_SLOT_177,CV_SLOT_178,CV_SLOT_179,CV_SLOT_180,CV_SLOT_181,CV_SLOT_182,CV_SLOT_183,CV_SLOT_184,CV_SLOT_185,CV_SLOT_186,CV_SLOT_187,CV_SLOT_188,CV_SLOT_189,CV_SLOT_190,CV_SLOT_191,CV_SLOT_192,CV_SLOT_193,CV_SLOT_194,CV_SLOT_195,CV_SLOT_196,CV_SLOT_197,CV_SLOT_198,CV_SLOT_199,CV_SLOT_200,CV_SLOT_201,CV_SLOT_202,CV_SLOT_203,CV_SLOT_204,CV_SLOT_205,CV_SLOT_206,CV_SLOT_207,CV_SLOT_208,CV_SLOT_209,CV_SLOT_210,CV_SLOT_211,CV_SLOT_212,CV_SLOT_213,CV_SLOT_214,CV_SLOT_215,CV_SLOT_216,CV_SLOT_217,CV_SLOT_218,CV_SLOT_219,CV_SLOT_220,CV_SLOT_221,CV_SLOT_222,CV_SLOT_223,CV_SLOT_224,CV_SLOT_225,CV_SLOT_226,CV_SLOT_227,CV_SLOT_228,CV_SLOT_229,CV_SLOT_230,CV_SLOT_231,CV_SLOT_232,CV_SLOT_233,CV_SLOT_234,CV_SLOT_235,CV_SLOT_236,CV_SLOT_237,CV_SLOT_238,CV_SLOT_239,CV_SLOT_240,CV_SLOT_241,CV_SLOT_242,CV_SLOT_243,CV_SLOT_244,CV_SLOT_245,CV_SLOT_246,CV_SLOT_247,CV_SLOT_248,CV_SLOT_249,CV_SLOT_250,CV_SLOT_251,CV_SLOT_252,CV_SLOT_253,CV_SLOT_254,CV_SLOT_255,CV_CUR;static cv_b0_t CV_B0_0,CV_B0_1,CV_B0_2,CV_B0_3,CV_B0_4,CV_B0_5,CV_B0_6,CV_B0_7,CV_B0_8,CV_B0_9,CV_B0_10,CV_B0_11,CV_B0_12,CV_B0_13,CV_B0_14,CV_B0_15,CV_B0_16,CV_B0_17,CV_B0_18,CV_B0_19,CV_B0_20,CV_B0_21,CV_B0_22,CV_B0_23,CV_B0_24,CV_B0_25,CV_B0_26,CV_B0_27,CV_B0_28,CV_B0_29,CV_B0_30,CV_B0_31,CV_B0_32,CV_B0_33,CV_B0_34,CV_B0_35,CV_B0_36,CV_B0_37,CV_B0_38,CV_B0_39,CV_B0_40,CV_B0_41,CV_B0_42,CV_B0_43,CV_B0_44,CV_B0_45,CV_B0_46,CV_B0_47,CV_B0_48,CV_B0_49,CV_B0_50,CV_B0_51,CV_B0_52,CV_B0_53,CV_B0_54,CV_B0_55,CV_B0_56,CV_B0_57,CV_B0_58,CV_B0_59,CV_B0_60,CV_B0_61,CV_B0_62,CV_B0_63,CV_B0_64,CV_B0_65,CV_B0_66,CV_B0_67,CV_B0_68,CV_B0_69,CV_B0_70,CV_B0_71,CV_B0_72,CV_B0_73,CV_B0_74,CV_B0_75,CV_B0_76,CV_B0_77,CV_B0_78,CV_B0_79,CV_B0_80,CV_B0_81,CV_B0_82,CV_B0_83,CV_B0_84,CV_B0_85,CV_B0_86,CV_B0_87,CV_B0_88,CV_B0_89,CV_B0_90,CV_B0_91,CV_B0_92,CV_B0_93,CV_B0_94,CV_B0_95,CV_B0_96,CV_B0_97,CV_B0_98,CV_B0_99,CV_B0_100,CV_B0_101,CV_B0_102,CV_B0_103,CV_B0_104,CV_B0_105,CV_B0_106,CV_B0_107,CV_B0_108,CV_B0_109,CV_B0_110,CV_B0_111,CV_B0_112,CV_B0_113,CV_B0_114,CV_B0_115,CV_B0_116,CV_B0_117,CV_B0_118,CV_B0_119,CV_B0_120,CV_B0_121,CV_B0_122,CV_B0_123,CV_B0_124,CV_B0_125,CV_B0_126,CV_B0_127,CV_B0_128,CV_B0_129,CV_B0_130,CV_B0_131,CV_B0_132,CV_B0_133,CV_B0_134,CV_B0_135,CV_B0_136,CV_B0_137,CV_B0_138,CV_B0_139,CV_B0_140,CV_B0_141,CV_B0_142,CV_B0_143,CV_B0_144,CV_B0_145,CV_B0_146,CV_B0_147,CV_B0_148,CV_B0_149,CV_B0_150,CV_B0_151,CV_B0_152,CV_B0_153,CV_B0_154,CV_B0_155,CV_B0_156,CV_B0_157,CV_B0_158,CV_B0_159,CV_B0_160,CV_B0_161,CV_B0_162,CV_B0_163,CV_B0_164,CV_B0_165,CV_B0_166,CV_B0_167,CV_B0_168,CV_B0_169,CV_B0_170,CV_B0_171,CV_B0_172,CV_B0_173,CV_B0_174,CV_B0_175,CV_B0_176,CV_B0_177,CV_B0_178,CV_B0_179,CV_B0_180,CV_B0_181,CV_B0_182,CV_B0_183,CV_B0_184,CV_B0_185,CV_B0_186,CV_B0_187,CV_B0_188,CV_B0_189,CV_B0_190,CV_B0_191,CV_B0_192,CV_B0_193,CV_B0_194,CV_B0_195,CV_B0_196,CV_B0_197,CV_B0_198,CV_B0_199,CV_B0_200,CV_B0_201,CV_B0_202,CV_B0_203,CV_B0_204,CV_B0_205,CV_B0_206,CV_B0_207,CV_B0_208,CV_B0_209,CV_B0_210,CV_B0_211,CV_B0_212,CV_B0_213,CV_B0_214,CV_B0_215,CV_B0_216,CV_B0_217,CV_B0_218,CV_B0_219,CV_B0_220,CV_B0_221,CV_B0_222,CV_B0_223,CV_B0_224,CV_B0_225,CV_B0_226,CV_B0_227,CV_B0_228,CV_B0_229,CV_B0_230,CV_B0_231,CV_B0_232,CV_B0_233,CV_B0_234,CV_B0_235,CV_B0_236,CV_B0_237,CV_B0_238,CV_B0_239,CV_B0_240,CV_B0_241,CV_B0_242,CV_B0_243,CV_B0_244,CV_B0_245,CV_B0_246,CV_B0_247,CV_B0_248,CV_B0_249,CV_B0_250,CV_B0_251,CV_B0_252,CV_B0_253,CV_B0_254,CV_B0_255,CV_B0_CUR;static u32 W15_BASE,CUR_CVI,BATCH_BASE_CVI;static u32 CUR_CV_CX0_F0;static u1 CUR_CV_FLIP30;static u256_t OUTBUF_0,OUTBUF_1,OUTBUF_2,OUTBUF_3,OUTBUF_4,OUTBUF_5,OUTBUF_6,OUTBUF_7;static u8 BATCH_SLOT;static u1 STOP_IS_FOUND;static u32 CNT_S1_SLW,CNT_FL_H7,CNT_S3_KP,CNT_F10_HIT,CNT_S18_CHK,CNT_G1;
#define DECL_RIP8_L(NM) static u1 REM_##NM##_T0,REM_##NM##_T1,REM_##NM##_T2,REM_##NM##_T3,REM_##NM##_T4,REM_##NM##_T5,REM_##NM##_T6,REM_##NM##_T7,REM_##NM##_T8,REM_##NM##_T9,REM_##NM##_T10,REM_##NM##_T11,REM_##NM##_T12,REM_##NM##_T13,REM_##NM##_T14,REM_##NM##_T15;static u32 REM_##NM##_HI
DECL_RIP8_L(PUSH);DECL_RIP8_L(BM);DECL_RIP8_L(RU4S2);DECL_RIP8_L(D19);DECL_RIP8_L(F9);DECL_RIP8_L(CLAW);
#define _RD(T) DECL_RIP8_L(F25_##T);DECL_RIP8_L(B25_##T);DECL_RIP8_L(F29_##T);
_RD(000)_RD(001)_RD(010)_RD(011)_RD(100)_RD(101)_RD(110)_RD(111)DECL_RIP8_L(S2Y);DECL_RIP8_L(F10PRE);DECL_RIP8_L(S3LANE);DECL_RIP8_L(S3MASK);DECL_RIP8_L(R17_NC);DECL_RIP8_L(R17_FB);
#ifdef V86_ENABLE_STATS
static v86_stats_t G_STATS;
#define STAT_INC(F) (G_STATS.F++)
#else
#define STAT_INC(F) ((void)0)
#endif
#define INIT_RIP8(NM,REM16,HI_V) do { REM_##NM##_T0=(u1)(((REM16)>>0u)&1u);REM_##NM##_T1=(u1)(((REM16)>>1u)&1u);REM_##NM##_T2=(u1)(((REM16)>>2u)&1u);REM_##NM##_T3=(u1)(((REM16)>>3u)&1u);REM_##NM##_T4=(u1)(((REM16)>>4u)&1u);REM_##NM##_T5=(u1)(((REM16)>>5u)&1u);REM_##NM##_T6=(u1)(((REM16)>>6u)&1u);REM_##NM##_T7=(u1)(((REM16)>>7u)&1u);REM_##NM##_T8=(u1)(((REM16)>>8u)&1u);REM_##NM##_T9=(u1)(((REM16)>>9u)&1u);REM_##NM##_T10=(u1)(((REM16)>>10u)&1u);REM_##NM##_T11=(u1)(((REM16)>>11u)&1u);REM_##NM##_T12=(u1)(((REM16)>>12u)&1u);REM_##NM##_T13=(u1)(((REM16)>>13u)&1u);REM_##NM##_T14=(u1)(((REM16)>>14u)&1u);REM_##NM##_T15=(u1)(((REM16)>>15u)&1u);REM_##NM##_HI=(HI_V);} while(0)
#define DEF_DEC_HI32(NM) _l u1 dec_hi_##NM(void) { if (REM_##NM##_T8) { REM_##NM##_T8 = 0u;} else { REM_##NM##_T8 = 1u;if (REM_##NM##_T9) { REM_##NM##_T9 = 0u;} else { REM_##NM##_T9 = 1u;if (REM_##NM##_T10) { REM_##NM##_T10 = 0u;} else { REM_##NM##_T10 = 1u;if (REM_##NM##_T11) { REM_##NM##_T11 = 0u;} else { REM_##NM##_T11 = 1u;if (REM_##NM##_T12) { REM_##NM##_T12 = 0u;} else { REM_##NM##_T12 = 1u;if (REM_##NM##_T13) { REM_##NM##_T13 = 0u;} else { REM_##NM##_T13 = 1u;if (REM_##NM##_T14) { REM_##NM##_T14 = 0u;} else { REM_##NM##_T14 = 1u;if (REM_##NM##_T15) { REM_##NM##_T15 = 0u;} else { REM_##NM##_T15 = 1u;if (REM_##NM##_HI == 0u) { STAT_INC(cap_aborts);return 1u;} REM_##NM##_HI=sub32(REM_##NM##_HI,1u);} } } } } } } } return 0u;}
DEF_DEC_HI32(PUSH)DEF_DEC_HI32(BM)DEF_DEC_HI32(RU4S2)DEF_DEC_HI32(D19)DEF_DEC_HI32(F9)DEF_DEC_HI32(CLAW)
#define _RF(T) DEF_DEC_HI32(F25_##T)DEF_DEC_HI32(B25_##T)DEF_DEC_HI32(F29_##T)
_RF(000)_RF(001)_RF(010)_RF(011)_RF(100)_RF(101)_RF(110)_RF(111)DEF_DEC_HI32(S2Y)DEF_DEC_HI32(F10PRE)DEF_DEC_HI32(S3LANE)DEF_DEC_HI32(S3MASK)DEF_DEC_HI32(R17_NC)DEF_DEC_HI32(R17_FB)
#define DEC_CAP_RIP8(NM,ON_ABORT) do { \
if(REM_##NM##_T0){REM_##NM##_T0=0u;}else{REM_##NM##_T0=1u;\
if(REM_##NM##_T1){REM_##NM##_T1=0u;}else{REM_##NM##_T1=1u;\
if(REM_##NM##_T2){REM_##NM##_T2=0u;}else{REM_##NM##_T2=1u;\
if(REM_##NM##_T3){REM_##NM##_T3=0u;}else{REM_##NM##_T3=1u;\
if(REM_##NM##_T4){REM_##NM##_T4=0u;}else{REM_##NM##_T4=1u;\
if(REM_##NM##_T5){REM_##NM##_T5=0u;}else{REM_##NM##_T5=1u;\
if(REM_##NM##_T6){REM_##NM##_T6=0u;}else{REM_##NM##_T6=1u;\
if(REM_##NM##_T7){REM_##NM##_T7=0u;}else{REM_##NM##_T7=1u;\
if(dec_hi_##NM()){ON_ABORT;}}}}}}}}}}while(0)
#define _o DEC_CAP_RIP8
#define DEC_CAP_LFSR5(NM,ON_ABORT) _o(NM,ON_ABORT)
#define _r DEC_CAP_LFSR5
#define DEC_CAP_LFSR6(NM,ON_ABORT) _o(NM,ON_ABORT)
#define _s DEC_CAP_LFSR6
#define _B1(V,S,F,a,b,X,Y) if(!((u1)((V>>S##u)&1u))){F(a,X,Y)}else{F(b,X,Y)}
#define _B2(V,S,T,F,a,b,c,d,X,Y) if(!((u1)((V>>S##u)&1u))){_B1(V,T,F,a,b,X,Y)}else{_B1(V,T,F,c,d,X,Y)}
#define _B3(V,F,a,b,c,d,e,f,g,h,X,Y) if(!((u1)((V>>2u)&1u))){_B2(V,1,0,F,a,b,c,d,X,Y)}else{_B2(V,1,0,F,e,f,g,h,X,Y)}
#define _B4(V,F,a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,X,Y) if(!((u1)((V>>3u)&1u))){_B3(V,F,a,b,c,d,e,f,g,h,X,Y)}else{_B3(V,F,i,j,k,l,m,n,o,p,X,Y)}
#define _G0(V,F,X,Y) _B4(V,F,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,X,Y)
#define _G1(V,F,X,Y) _B4(V,F,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,X,Y)
#define _G2(V,F,X,Y) _B4(V,F,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,X,Y)
#define _G3(V,F,X,Y) _B4(V,F,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,X,Y)
#define _G4(V,F,X,Y) _B4(V,F,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,X,Y)
#define _G5(V,F,X,Y) _B4(V,F,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,X,Y)
#define _G6(V,F,X,Y) _B4(V,F,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,X,Y)
#define _G7(V,F,X,Y) _B4(V,F,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,X,Y)
#define _G8(V,F,X,Y) _B4(V,F,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,X,Y)
#define _G9(V,F,X,Y) _B4(V,F,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,X,Y)
#define _G10(V,F,X,Y) _B4(V,F,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,X,Y)
#define _G11(V,F,X,Y) _B4(V,F,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,X,Y)
#define _G12(V,F,X,Y) _B4(V,F,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,X,Y)
#define _G13(V,F,X,Y) _B4(V,F,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,X,Y)
#define _G14(V,F,X,Y) _B4(V,F,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,X,Y)
#define _G15(V,F,X,Y) _B4(V,F,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,X,Y)
#define _G256(V,F,X,Y) if(!((u1)((V>>7u)&1u))){if(!((u1)((V>>6u)&1u))){if(!((u1)((V>>5u)&1u))){if(!((u1)((V>>4u)&1u))){_G0(V,F,X,Y)}else{_G1(V,F,X,Y)}}else{if(!((u1)((V>>4u)&1u))){_G2(V,F,X,Y)}else{_G3(V,F,X,Y)}}}else{if(!((u1)((V>>5u)&1u))){if(!((u1)((V>>4u)&1u))){_G4(V,F,X,Y)}else{_G5(V,F,X,Y)}}else{if(!((u1)((V>>4u)&1u))){_G6(V,F,X,Y)}else{_G7(V,F,X,Y)}}}}else{if(!((u1)((V>>6u)&1u))){if(!((u1)((V>>5u)&1u))){if(!((u1)((V>>4u)&1u))){_G8(V,F,X,Y)}else{_G9(V,F,X,Y)}}else{if(!((u1)((V>>4u)&1u))){_G10(V,F,X,Y)}else{_G11(V,F,X,Y)}}}else{if(!((u1)((V>>5u)&1u))){if(!((u1)((V>>4u)&1u))){_G12(V,F,X,Y)}else{_G13(V,F,X,Y)}}else{if(!((u1)((V>>4u)&1u))){_G14(V,F,X,Y)}else{_G15(V,F,X,Y)}}}}
#define _FD(K,X,Y) _d=CV_SLOT_##K.done;
#define _FM(K,X,Y) CV_SLOT_##K.done=1u;
#define _FR(K,X,Y) ASSIGN_CV_SLOT(X,K);
#define _FB(K,X,Y) _b=CV_B0_##K;
#define _FS(K,X,Y) CV_SLOT_##K=(X);CV_B0_##K=(Y);
#define ASSIGN_CV_SLOT(DST,S) (DST)=(cv_slot_t){CV_SLOT_##S.cv0,CV_SLOT_##S.cv1,CV_SLOT_##S.cv2,CV_SLOT_##S.cv4,CV_SLOT_##S.cv5,CV_SLOT_##S.ce0,CV_SLOT_##S.ch0,CV_SLOT_##S.c9,0u}
#define GET_CV_DONE(TAG,DST) do{u8 _gd=(TAG);u1 _d=0u;_G256(_gd,_FD,0,0)(DST)=_d;}while(0)
_k void mark_cv_done(u8 tag){_G256(tag,_FM,0,0)}
#define READ_CV_SLOT_LOCAL(TAG,DST) do{u8 _ct=(TAG);_G256(_ct,_FR,DST,0)}while(0)
#define READ_CV_B0_LOCAL(TAG,DST) do{u8 _bt=(TAG);cv_b0_t _b={0u,0u,0u};_G256(_bt,_FB,0,0)(DST)=_b;}while(0)
#define STORE_CV_SLOT_CONST(SL,S,B) do{u8 _sl=(SL);_G256(_sl,_FS,S,B)}while(0)
#define C39_STEP(k,wv) do { u32 _t1=add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),(k)),(wv));u32 _t2=add32(S0_c(a),maj32_c(a,b,c));h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);} while (0)
#define C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) ((w0) = add32(add32(add32(s1_c(w14),(w9)),s0_c(w1)),(w0)))
_l u256_t compress39_reg(u256_t cvw,u256_t m07,u256_t m815){u32 a=(u32)cvw.w0,b=(u32)(cvw.w0>>32u),c=(u32)cvw.w1,d=(u32)(cvw.w1>>32u);u32 e=(u32)cvw.w2,f=(u32)(cvw.w2>>32u),g=(u32)cvw.w3,h=(u32)(cvw.w3>>32u);u32 w0=(u32)m07.w0,w1=(u32)(m07.w0>>32u),w2=(u32)m07.w1,w3=(u32)(m07.w1>>32u);u32 w4=(u32)m07.w2,w5=(u32)(m07.w2>>32u),w6=(u32)m07.w3,w7=(u32)(m07.w3>>32u);u32 w8=(u32)m815.w0,w9=(u32)(m815.w0>>32u),w10=(u32)m815.w1,w11=(u32)(m815.w1>>32u);u32 w12=(u32)m815.w2,w13=(u32)(m815.w2>>32u),w14=(u32)m815.w3,w15=(u32)(m815.w3>>32u);C39_STEP(0x428a2f98u,w0);C39_STEP(0x71374491u,w1);C39_STEP(0xb5c0fbcfu,w2);C39_STEP(0xe9b5dba5u,w3);C39_STEP(0x3956c25bu,w4);C39_STEP(0x59f111f1u,w5);C39_STEP(0x923f82a4u,w6);C39_STEP(0xab1c5ed5u,w7);C39_STEP(0xd807aa98u,w8);C39_STEP(0x12835b01u,w9);C39_STEP(0x243185beu,w10);C39_STEP(0x550c7dc3u,w11);C39_STEP(0x72be5d74u,w12);C39_STEP(0x80deb1feu,w13);C39_STEP(0x9bdc06a7u,w14);C39_STEP(0xc19bf174u,w15);C39_STEP(0xe49b69c1u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));C39_STEP(0xefbe4786u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));C39_STEP(0x0fc19dc6u,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));C39_STEP(0x240ca1ccu,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));C39_STEP(0x2de92c6fu,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));C39_STEP(0x4a7484aau,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));C39_STEP(0x5cb0a9dcu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));C39_STEP(0x76f988dau,C39_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));C39_STEP(0x983e5152u,C39_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));C39_STEP(0xa831c66du,C39_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));C39_STEP(0xb00327c8u,C39_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));C39_STEP(0xbf597fc7u,C39_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));C39_STEP(0xc6e00bf3u,C39_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));C39_STEP(0xd5a79147u,C39_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));C39_STEP(0x06ca6351u,C39_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));C39_STEP(0x14292967u,C39_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));C39_STEP(0x27b70a85u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));C39_STEP(0x2e1b2138u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));C39_STEP(0x4d2c6dfcu,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));C39_STEP(0x53380d13u,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));C39_STEP(0x650a7354u,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));C39_STEP(0x766a0abbu,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));C39_STEP(0x81c2c92eu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));return u256_mk4(pk2(add32((u32)cvw.w0,a),add32((u32)(cvw.w0>>32u),b)),pk2(add32((u32)cvw.w1,c),add32((u32)(cvw.w1>>32u),d)),pk2(add32((u32)cvw.w2,e),add32((u32)(cvw.w2>>32u),f)),pk2(add32((u32)cvw.w3,g),add32((u32)(cvw.w3>>32u),h)));}_l void init_b0_prefix15_reg(u256_t m07,u256_t m815){u32 a=(u32)IV_256.w0,b=(u32)(IV_256.w0>>32u),c=(u32)IV_256.w1,d=(u32)(IV_256.w1>>32u);u32 e=(u32)IV_256.w2,f=(u32)(IV_256.w2>>32u),g=(u32)IV_256.w3,h=(u32)(IV_256.w3>>32u);u32 m0=(u32)m07.w0,m1=(u32)(m07.w0>>32u),m2=(u32)m07.w1,m3=(u32)(m07.w1>>32u);u32 m4=(u32)m07.w2,m5=(u32)(m07.w2>>32u),m6=(u32)m07.w3,m7=(u32)(m07.w3>>32u);u32 m8=(u32)m815.w0,m9=(u32)(m815.w0>>32u),m10=(u32)m815.w1,m11=(u32)(m815.w1>>32u);u32 m12=(u32)m815.w2,m13=(u32)(m815.w2>>32u),m14=(u32)m815.w3;C39_STEP(0x428a2f98u,m0);C39_STEP(0x71374491u,m1);C39_STEP(0xb5c0fbcfu,m2);C39_STEP(0xe9b5dba5u,m3);C39_STEP(0x3956c25bu,m4);C39_STEP(0x59f111f1u,m5);C39_STEP(0x923f82a4u,m6);C39_STEP(0xab1c5ed5u,m7);C39_STEP(0xd807aa98u,m8);C39_STEP(0x12835b01u,m9);C39_STEP(0x243185beu,m10);C39_STEP(0x550c7dc3u,m11);C39_STEP(0x72be5d74u,m12);C39_STEP(0x80deb1feu,m13);C39_STEP(0x9bdc06a7u,m14);u32 t1_15b=add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xc19bf174u);u32 t2_15=add32(S0_c(a),maj32_c(a,b,c));B0_PREF15.b0_lo=m07;B0_PREF15.b0_hi_base=m815;B0_PREF15.e15_base=add32(d,t1_15b);B0_PREF15.a15_base=add32(t2_15,t1_15b);B0_PREF15.a14=a;B0_PREF15.a13=b;B0_PREF15.a12=c;B0_PREF15.e14=e;B0_PREF15.e13=f;B0_PREF15.dab14=x32(a,b);B0_PREF15.def14=x32(e,f);u32 w16=add32(add32(add32(s1_c(m14),m9),s0_c(m1)),m0);u32 w18=add32(add32(add32(s1_c(w16),m11),s0_c(m3)),m2);u32 w20=add32(add32(add32(s1_c(w18),m13),s0_c(m5)),m4);B0_PREF15.w14=m14;B0_PREF15.w16=w16;B0_PREF15.w18=w18;B0_PREF15.w20=w20;B0_PREF15.hk16=add32(add32(g,0xe49b69c1u),w16);B0_PREF15.hk17=add32(f,0xefbe4786u);B0_PREF15.hk18=add32(add32(e,0x0fc19dc6u),w18);B0_PREF15.k20_w20=add32(0x2de92c6fu,w20);B0_PREF15.w17_base=add32(add32(m10,s0_c(m2)),m1);B0_PREF15.w19_base=add32(add32(m12,s0_c(m4)),m3);B0_PREF15.w21_base=add32(add32(m14,s0_c(m6)),m5);B0_PREF15.w22_base=add32(add32(s1_c(w20),s0_c(m7)),m6);B0_PREF15.w23_base=add32(add32(w16,s0_c(m8)),m7);B0_PREF15.c24=add32(s0_c(m9),m8);B0_PREF15.c25=add32(add32(w18,s0_c(m10)),m9);B0_PREF15.c26=add32(s0_c(m11),m10);B0_PREF15.c27=add32(add32(w20,s0_c(m12)),m11);B0_PREF15.c28=add32(s0_c(m13),m12);B0_PREF15.c29=add32(s0_c(m14),m13);B0_PREF15.s0_w16=s0_c(w16);B0_PREF15.s0_w18=s0_c(w18);B0_PREF15.s0_w20=s0_c(w20);}
#define V86_B0_STEP(T1_EXPR) do { u32 _t1=(T1_EXPR);u32 _dab=x32(a,b);u32 _maj=x32(b,a32(_dab,dab_prev));dab_prev=_dab;u32 _t2=add32(S0_c(a),_maj);h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);} while (0)
_l u256_t compress39_b0_w15_reg(u32 w15){u32 e=add32(B0_PREF15.e15_base,w15);u32 a=add32(B0_PREF15.a15_base,w15);u32 b=B0_PREF15.a14,c=B0_PREF15.a13,d=B0_PREF15.a12;u32 f=B0_PREF15.e14,g=B0_PREF15.e13,h=0u;u32 dab_prev=B0_PREF15.dab14;{u32 _t1=add32(add32(B0_PREF15.hk16,S1_c(e)),x32(g,a32(e,B0_PREF15.def14)));u32 _dab=x32(a,b);u32 _maj=x32(b,a32(_dab,dab_prev));dab_prev=_dab;u32 _t2=add32(S0_c(a),_maj);h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);}u32 w17=add32(s1_c(w15),B0_PREF15.w17_base);V86_B0_STEP(add32(add32(add32(B0_PREF15.hk17,S1_c(e)),ch32_c(e,f,g)),w17));V86_B0_STEP(add32(add32(B0_PREF15.hk18,S1_c(e)),ch32_c(e,f,g)));u32 w19=add32(s1_c(w17),B0_PREF15.w19_base);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x240ca1ccu),w19));V86_B0_STEP(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),B0_PREF15.k20_w20));u32 w21=add32(s1_c(w19),B0_PREF15.w21_base);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x4a7484aau),w21));u32 w22=add32(B0_PREF15.w22_base,w15);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x5cb0a9dcu),w22));u32 w23=add32(s1_c(w21),B0_PREF15.w23_base);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x76f988dau),w23));u32 w24=add32(add32(s1_c(w22),w17),B0_PREF15.c24);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x983e5152u),w24));u32 w25=add32(s1_c(w23),B0_PREF15.c25);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xa831c66du),w25));u32 w26=add32(add32(s1_c(w24),w19),B0_PREF15.c26);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xb00327c8u),w26));u32 w27=add32(s1_c(w25),B0_PREF15.c27);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xbf597fc7u),w27));u32 w28=add32(add32(s1_c(w26),w21),B0_PREF15.c28);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xc6e00bf3u),w28));u32 w29=add32(add32(s1_c(w27),w22),B0_PREF15.c29);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xd5a79147u),w29));u32 w30=add32(add32(add32(s1_c(w28),w23),s0_c(w15)),B0_PREF15.w14);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x06ca6351u),w30));u32 w31=add32(add32(add32(s1_c(w29),w24),B0_PREF15.s0_w16),w15);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x14292967u),w31));u32 w32=add32(add32(add32(s1_c(w30),w25),s0_c(w17)),B0_PREF15.w16);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x27b70a85u),w32));u32 w33=add32(add32(add32(s1_c(w31),w26),B0_PREF15.s0_w18),w17);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x2e1b2138u),w33));u32 w34=add32(add32(add32(s1_c(w32),w27),s0_c(w19)),B0_PREF15.w18);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x4d2c6dfcu),w34));u32 w35=add32(add32(add32(s1_c(w33),w28),B0_PREF15.s0_w20),w19);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x53380d13u),w35));u32 w36=add32(add32(add32(s1_c(w34),w29),s0_c(w21)),B0_PREF15.w20);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x650a7354u),w36));u32 w37=add32(add32(add32(s1_c(w35),w30),s0_c(w22)),w21);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x766a0abbu),w37));u32 w38=add32(add32(add32(s1_c(w36),w31),s0_c(w23)),w22);{u32 _t1=add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),w38);u32 _dab=x32(a,b);u32 _maj=x32(b,a32(_dab,dab_prev));u32 _t2=add32(S0_c(a),_maj);h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);}return u256_mk4(pk2(add32(CONST_IVA_K38,a),add32((u32)(IV_256.w0>>32u),b)),pk2(add32((u32)IV_256.w1,c),add32((u32)(IV_256.w1>>32u),d)),pk2(add32(CONST_IVE_K38,e),add32((u32)(IV_256.w2>>32u),f)),pk2(add32((u32)IV_256.w3,g),add32((u32)(IV_256.w3>>32u),h)));}_k u64 s1_epil_hoisted_u64(u8 a0_lo,u8 e0_lo,u64 s0a0_x_k0,u64 k0_o_s0a0,u64 s0a1,u64 s0a2,u64 ab3,u64 ab4,u64 k1m,u64 k2m,u64 k3m,u64 k4m,u64 am1_h,u64 am2_h,u64 s1e0,u64 s1e1,u64 s1e2,u64 s1e3,u64 s1e4){u64 s0a3=x64(ab3,b64((u1)((a0_lo>>5u)&1u)));u64 s0a4=x64(ab4,b64((u1)((a0_lo>>6u)&1u)));s1e0=x64(s1e0,b64((u1)((e0_lo>>6u)&1u)));u64 _cm,ls1,ls2,ls3,lc2,lc3,lc4;_cm=x64(s1e1,k1m);ls1=x64(s0a1,_cm);lc2=x64(k1m,a64(am1_h,_cm));_cm=x64(s1e2,k2m);ls2=x64(s0a2,_cm);lc3=x64(k2m,a64(am2_h,_cm));_cm=x64(s1e3,k3m);ls3=x64(s0a3,_cm);lc4=x64(k3m,a64(x64(s0a3,k3m),_cm));u64 ls0=x64(s1e0,s0a0_x_k0);u64 x1v=x64(ls1,k0_o_s0a0);u64 ls4=x64(x64(s0a4,s1e4),k4m);u64 x2v=x64(x64(ls2,lc2),ls1),c3v=a64(ls2,lc2);u64 x3v=x64(x64(ls3,lc3),c3v),c4v=o64(ls3,lc3);u64 x4v=x64(x64(ls4,lc4),c4v);return a64(a64(a64(a64(n64(ls0),n64(x1v)),x2v),n64(x3v)),x4v);}
#define S1_HOIST_EPIL_K() u8 _Kb=sub8(add8(add8(cx0_adj_5,x8(c0a1_5,a8(a0_lo7,c0x1_5))),x8(cv5_5,a8(e0_lo7,c4x5_5))),a0_lo7);u64 _k0m=b64((u1)(_Kb & 1u)),_k1m=b64((u1)((_Kb >> 1u) & 1u)),_k2m=b64((u1)((_Kb >> 2u) & 1u)),_k3m=b64((u1)((_Kb >> 3u) & 1u));u1 _k4_o=(u1)((_Kb >> 4u) & 1u),_k4_e=x1(_k4_o,x1(not1((u1)((c0x1_5 >> 4u) & 1u)),(u1)((c4x5_5 >> 4u) & 1u)));u64 _k4m_o=b64(_k4_o),_k4m_e=b64(_k4_e);u64 _s0a0_h=x64(ab0s,b64((u1)((a0_lo7 >> 2u) & 1u))),_s0a1_h=x64(ab1s,b64((u1)((a0_lo7 >> 3u) & 1u)));u64 _s0a2_o=x64(ab2s,b64((u1)((a0_lo7 >> 4u) & 1u))),_s0a2_e=n64(_s0a2_o);u64 _s0a0_xk0=x64(_s0a0_h,_k0m),_k0_os0a0=o64(_k0m,_s0a0_h);u64 _am1_h=x64(_s0a1_h,_k1m),_am2_o=x64(_s0a2_o,_k2m),_am2_e=n64(_am2_o)
#define S1_CALL_EPIL_O(K) s1_epil_hoisted_u64(a0_lo##K,e0_lo##K,_s0a0_xk0,_k0_os0a0,_s0a1_h,_s0a2_o,ab3s,ab4s,_k1m,_k2m,_k3m,_k4m_o,_am1_h,_am2_o,s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K)
#define S1_CALL_EPIL_E(K) s1_epil_hoisted_u64(a0_lo##K,e0_lo##K,_s0a0_xk0,_k0_os0a0,_s0a1_h,_s0a2_e,ab3s,ab4s,_k1m,_k2m,_k3m,_k4m_e,_am1_h,_am2_e,s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K)
#define S1_INIT8_U64(K,INV) do { u8 _af=add8(c9_lo7,(INV));a0_lo##K=a8(_af,0x7fu);u1 _c7=(u1)(_af >> 7u);u8 _ef=add8(a0_lo##K,ce0_lo7);e0_lo##K=a8(_ef,0x7fu);u1 _e7=(u1)(_ef >> 7u);u64 _a7=x64(NL64_0,b64(x1(c9b7,_c7)));cin##K=o64(b64(a1(c9b7,_c7)),a64(b64(o1(c9b7,_c7)),NL64_0));s1e1_##K=x64(_a7,b64(x1(ce0b7,_e7)));ce##K=o64(b64(a1(ce0b7,_e7)),a64(b64(o1(ce0b7,_e7)),_a7));} while (0)
#define _t S1_INIT8_U64
#define S1_BITS89_U64(K) do { cin##K=x64(cin##K,mc98);ce##K=x64(ce##K,me08);tmp##K=x64(NL64_1,cin##K);cin##K=x64(a64(am1,cin##K),d9_89);s1e2_##K=x64(tmp##K,ce##K);ce##K=x64(a64(x64(tmp##K,me08),ce##K),de_89);tmp##K=x64(NL64_2,cin##K);cin##K=x64(a64(am2,cin##K),mc99);s1e3_##K=x64(tmp##K,ce##K);ce##K=x64(a64(x64(tmp##K,me09),ce##K),me09);} while (0)
#define _u S1_BITS89_U64
#define S1_FAST_S10_U64(K) do { u64 _g=a64(cin##K,ce##K),_x=x64(cin##K,ce##K),_q=o64(_g,a64(ms0,_x));s1e4_##K=x64(_x,ms0);s1e0_##K=x64(_q,ms1);tmp##K=a64(_q,ms1);s1e1_##K=x64(s1e1_##K,x64(tmp##K,ms2));tmp##K=a64(tmp##K,ms2);s1e2_##K=x64(s1e2_##K,x64(tmp##K,ms3));tmp##K=a64(tmp##K,ms3);ce##K=o64(ms4,tmp##K);} while (0)
#define S1_FAST_CE14_U64(K) do { ce##K=x64(ce##K,me14);tmp##K=x64(raw1,ce##K);ce##K=x64(a64(r1m,ce##K),de1415);s1e3_##K=x64(s1e3_##K,tmp##K);s1e4_##K=x64(s1e4_##K,x64(raw2,ce##K));} while (0)
#define S1_FAST_EPIL_U64_E(K) do { s1e0_##K=x64(s1e0_##K,mh0);s1e1_##K=x64(s1e1_##K,mh1);s1e2_##K=x64(s1e2_##K,mh2);s1e3_##K=x64(s1e3_##K,mh3);s1e4_##K=x64(s1e4_##K,mh4);S1_OUT_##K = S1_CALL_EPIL_E(K);} while (0)
#define S1_FAST_EPIL_U64_O(K) do { s1e0_##K=x64(s1e0_##K,mh0);s1e1_##K=x64(s1e1_##K,mh1);s1e2_##K=x64(s1e2_##K,mh2);s1e3_##K=x64(s1e3_##K,mh3);s1e4_##K=x64(s1e4_##K,mh4);S1_OUT_##K = S1_CALL_EPIL_O(K);} while (0)
_l void s1_10a_d18_d17_u64_fast(u32 cv5,u32 c0x1,u32 c0a1,u32 c4x5,u32 C_e0,u32 C9_star,u32 C_X0_f0,u8 S10_sum,u8 hi5){u8 c9_lo7=(u8)(C9_star&0x7fu),ce0_lo7=(u8)(C_e0&0x7fu);u1 c9b7=(u1)((C9_star>>7u)&1u),ce0b7=(u1)((C_e0>>7u)&1u);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;u64 s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;_t(0,0x71u);_t(1,0x61u);_t(2,0x51u);_t(3,0x41u);_t(4,0x31u);_t(5,0x21u);_t(6,0x11u);_t(7,0x01u);u1 c9_8=(u1)((C9_star>>8u)&1u),c9_9=(u1)((C9_star>>9u)&1u);u1 e0_8=(u1)((C_e0>>8u)&1u),e0_9=(u1)((C_e0>>9u)&1u);u64 mc98=b64(c9_8),me08=b64(e0_8),d9_89=b64(x1(c9_8,c9_9)),de_89=b64(x1(e0_8,e0_9));u64 mc99=b64(c9_9),me09=b64(e0_9),am1=x64(NL64_1,mc98),am2=x64(NL64_2,mc99);_u(0);_u(1);_u(2);_u(3);_u(4);_u(5);_u(6);_u(7);u64 ms0=b64((u1)(S10_sum&1u)),ms1=b64((u1)((S10_sum>>1u)&1u));u64 ms2=b64((u1)((S10_sum>>2u)&1u)),ms3=b64((u1)((S10_sum>>3u)&1u));u64 ms4=b64((u1)((S10_sum>>4u)&1u));S1_FAST_S10_U64(0);S1_FAST_S10_U64(1);S1_FAST_S10_U64(2);S1_FAST_S10_U64(3);S1_FAST_S10_U64(4);S1_FAST_S10_U64(5);S1_FAST_S10_U64(6);S1_FAST_S10_U64(7);u1 c9_13=(u1)((C9_star>>13u)&1u),c9_14=(u1)((C9_star>>14u)&1u);u1 c9_15=(u1)((C9_star>>15u)&1u),c9_16=(u1)((C9_star>>16u)&1u),c9_17=(u1)((C9_star>>17u)&1u);u1 e0_14=(u1)((C_e0>>14u)&1u),e0_15=(u1)((C_e0>>15u)&1u);u64 scin=b64(c9_14),ab0s=b64(c9_13);u64 raw1=x64(NL64_3,scin);scin=x64(a64(x64(NL64_3,b64(c9_14)),scin),b64(x1(c9_14,c9_15)));u64 raw2=x64(NL64_4,scin);scin=x64(a64(x64(NL64_4,b64(c9_15)),scin),b64(x1(c9_15,c9_16)));u64 ab3s=x64(NL64_5,scin);scin=x64(a64(x64(NL64_5,b64(c9_16)),scin),b64(x1(c9_16,c9_17)));u64 ab4s=x64(scin,b64((u1)((C9_star>>26u)&1u)));u64 me14=b64(e0_14),de1415=b64(x1(e0_14,e0_15)),r1m=x64(raw1,me14);S1_FAST_CE14_U64(0);S1_FAST_CE14_U64(1);S1_FAST_CE14_U64(2);S1_FAST_CE14_U64(3);S1_FAST_CE14_U64(4);S1_FAST_CE14_U64(5);S1_FAST_CE14_U64(6);S1_FAST_CE14_U64(7);u64 ab1s=x64(raw1,b64((u1)((C9_star>>23u)&1u)));u64 ab2s=x64(raw2,b64((u1)((C9_star>>24u)&1u)));ab0s=x64(ab0s,b64((u1)((C9_star>>22u)&1u)));ab3s=x64(ab3s,b64((u1)((C9_star>>25u)&1u)));u64 mh0=b64((u1)(hi5&1u)),mh1=b64((u1)((hi5>>1u)&1u));u64 mh2=b64((u1)((hi5>>2u)&1u)),mh3=b64((u1)((hi5>>3u)&1u));u64 mh4=b64((u1)((hi5>>4u)&1u));u8 c0x1_5=(u8)(c0x1&31u),c0a1_5=(u8)(c0a1&31u);u8 c4x5_5=(u8)(c4x5&31u),cv5_5=(u8)(cv5&31u),cx0_adj_5=(u8)(add8((u8)C_X0_f0,0x14u)&31u);S1_HOIST_EPIL_K();S1_FAST_EPIL_U64_E(0);S1_FAST_EPIL_U64_O(1);S1_FAST_EPIL_U64_E(2);S1_FAST_EPIL_U64_O(3);S1_FAST_EPIL_U64_E(4);S1_FAST_EPIL_U64_O(5);S1_FAST_EPIL_U64_E(6);S1_FAST_EPIL_U64_O(7);}
#define S1_SLOW_BODY_U64(K,PAR) do { u64 _cea=ce##K,_s1a=s1e1_##K,_s2a=s1e2_##K,_s0a,_s4a;u64 _g=a64(cin##K,ce##K),_x=x64(cin##K,ce##K),_q=o64(_g,a64(ms0,_x));s1e4_##K=x64(_x,ms0);s1e0_##K=x64(_q,ms1);tmp##K=a64(_q,ms1);s1e1_##K=x64(s1e1_##K,x64(tmp##K,ms2));tmp##K=a64(tmp##K,ms2);s1e2_##K=x64(s1e2_##K,x64(tmp##K,ms3));tmp##K=a64(tmp##K,ms3);ce##K=o64(ms4,tmp##K);u64 _ab0=n64(cin##K),_m,_cm;_m=me10;_cm=x64(_cea,_m);_s4a=x64(_ab0,_cm);_cea=x64(_m,a64(x64(_ab0,_m),_cm));_m=me11;_cm=x64(_cea,_m);_s0a=x64(_ab0,_cm);_cea=x64(_m,a64(x64(_ab0,_m),_cm));_m = me12;_cm = x64(_cea,_m);tmp##K = x64(_ab0,_cm);_cea = x64(_m,a64(x64(_ab0,_m),_cm));_s1a = x64(_s1a,tmp##K);_m = me13;_cm = x64(_cea,_m);tmp##K = x64(_ab0,_cm);_cea = x64(_m,a64(x64(_ab0,_m),_cm));_s2a = x64(_s2a,tmp##K);s1e0_##K=x64(s1e0_##K,a64(ma10,x64(_s0a,s1e0_##K)));s1e1_##K=x64(s1e1_##K,a64(ma10,x64(_s1a,s1e1_##K)));s1e2_##K=x64(s1e2_##K,a64(ma10,x64(_s2a,s1e2_##K)));s1e4_##K=x64(s1e4_##K,a64(ma10,x64(_s4a,s1e4_##K)));ce##K=x64(ce##K,a64(ma10,x64(_cea,ce##K)));_ab0=x64(a64(mp10,cin##K),mc13);cin##K=a64(mc13,a64(mp10,cin##K));cin##K=x64(cin##K,mc14);ce##K=x64(ce##K,me14);u64 _ab1=x64(NL64_3,cin##K);cin##K=x64(a64(am3,cin##K),d1415);tmp##K = x64(_ab1,ce##K);ce##K = x64(a64(x64(_ab1,me14),ce##K),de1415);s1e3_##K = x64(s1e3_##K,tmp##K);u64 _ab2=x64(NL64_4,cin##K);cin##K=x64(a64(am4,cin##K),d1516);tmp##K = x64(_ab2,ce##K);ce##K = x64(a64(x64(_ab2,me15),ce##K),me15);s1e4_##K = x64(s1e4_##K,tmp##K);u64 _ab3 = x64(NL64_5,cin##K);cin##K = x64(a64(am5,cin##K),d1617);ce##K = x64(me16,a64(x64(_ab3,me16),x64(ce##K,me16)));u64 _ab4 = cin##K;cin##K = x64(a64(mc17,cin##K),d1718);ce##K = x64(me17,a64(x64(_ab4,me17),x64(ce##K,me17)));tmp##K = cin##K;cin##K = a64(mc18,n64(cin##K));ce##K = x64(me18,a64(x64(tmp##K,me18),x64(ce##K,me18)));tmp##K=a64(mpg,x64(mlo0,a64(x64(cin##K,mlo0),x64(ce##K,mlo0))));u64 _c22=a64(mp19,cin##K);_ab0=x64(_ab0,x64(_c22,mc22));_c22=a64(_c22,mc22);_ab1=x64(_ab1,x64(_c22,mc23));_c22=a64(_c22,mc23);_ab2=x64(_ab2,x64(_c22,mc24));_c22=a64(_c22,mc24);_ab3=x64(_ab3,x64(_c22,mc25));_c22=a64(_c22,mc25);_ab4=x64(_ab4,x64(_c22,mc26));s1e0_##K=x64(s1e0_##K,x64(tmp##K,mh0));tmp##K=a64(tmp##K,mh0);s1e1_##K=x64(s1e1_##K,x64(tmp##K,mh1));tmp##K=a64(tmp##K,mh1);s1e2_##K=x64(s1e2_##K,x64(tmp##K,mh2));tmp##K=a64(tmp##K,mh2);s1e3_##K=x64(s1e3_##K,x64(tmp##K,mh3));tmp##K=a64(tmp##K,mh3);s1e4_##K=x64(s1e4_##K,x64(tmp##K,mh4));u64 _sa0=x64(_ab0,_a2m_h),_sa1=x64(_ab1,_a3m_h),_sa2=x64(_ab2,_a4m_##PAR);S1_OUT_##K = s1_epil_hoisted_u64(a0_lo##K,e0_lo##K,x64(_sa0,_k0m),o64(_k0m,_sa0),_sa1,_sa2,_ab3,_ab4,_k1m,_k2m,_k3m,_k4m_##PAR,x64(_sa1,_k1m),x64(_sa2,_k2m),s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K);} while (0)
_l void s1_10a_d18_d17_u64_slow(u32 cv5,u32 c0x1,u32 c0a1,u32 c4x5,u32 C_e0,u32 C9_star,u32 C_X0_f0,u1 p10_12,u1 a10_eq15,u8 S10_sum,u1 p19_21,u1 p_ge62,u8 lo6,u8 hi5){u8 c9_lo7=(u8)(C9_star&0x7fu),ce0_lo7=(u8)(C_e0&0x7fu);u1 c9b7=(u1)((C9_star>>7u)&1u),ce0b7=(u1)((C_e0>>7u)&1u);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;u64 s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;_t(0,0x71u);_t(1,0x61u);_t(2,0x51u);_t(3,0x41u);_t(4,0x31u);_t(5,0x21u);_t(6,0x11u);_t(7,0x01u);u1 c9_8=(u1)((C9_star>>8u)&1u),c9_9=(u1)((C9_star>>9u)&1u);u1 e0_8=(u1)((C_e0>>8u)&1u),e0_9=(u1)((C_e0>>9u)&1u);u64 mc98=b64(c9_8),me08=b64(e0_8),d9_89=b64(x1(c9_8,c9_9)),de_89=b64(x1(e0_8,e0_9));u64 mc99=b64(c9_9),me09=b64(e0_9),am1=x64(NL64_1,mc98),am2=x64(NL64_2,mc99);_u(0);_u(1);_u(2);_u(3);_u(4);_u(5);_u(6);_u(7);u64 ma10=b64(a10_eq15);u64 ms0=b64((u1)(S10_sum&1u)),ms1=b64((u1)((S10_sum>>1u)&1u));u64 ms2=b64((u1)((S10_sum>>2u)&1u)),ms3=b64((u1)((S10_sum>>3u)&1u));u64 ms4=b64((u1)((S10_sum>>4u)&1u));u64 me10=b64((u1)((C_e0>>10u)&1u)),me11=b64((u1)((C_e0>>11u)&1u));u64 me12=b64((u1)((C_e0>>12u)&1u)),me13=b64((u1)((C_e0>>13u)&1u));u64 mc13=b64((u1)((C9_star>>13u)&1u)),mp10=b64(p10_12);u1 c9_14=(u1)((C9_star>>14u)&1u),c9_15=(u1)((C9_star>>15u)&1u),c9_16=(u1)((C9_star>>16u)&1u);u1 c9_17=(u1)((C9_star>>17u)&1u),c9_18=(u1)((C9_star>>18u)&1u);u1 e0_14=(u1)((C_e0>>14u)&1u),e0_15=(u1)((C_e0>>15u)&1u);u64 mc14=b64(c9_14),me14=b64(e0_14);u64 am3=x64(NL64_3,mc14),d1415=b64(x1(c9_14,c9_15)),de1415=b64(x1(e0_14,e0_15));u64 am4=x64(NL64_4,b64(c9_15)),d1516=b64(x1(c9_15,c9_16)),me15=b64(e0_15);u64 am5=x64(NL64_5,b64(c9_16)),d1617=b64(x1(c9_16,c9_17)),me16=b64((u1)((C_e0>>16u)&1u));u64 mc17=b64(c9_17),d1718=b64(x1(c9_17,c9_18)),me17=b64((u1)((C_e0>>17u)&1u));u64 mc18=b64(c9_18),me18=b64((u1)((C_e0>>18u)&1u));u64 mp19=b64(p19_21),mpg=b64(p_ge62),mlo0=b64((u1)(lo6&1u));u64 mc22=b64((u1)((C9_star>>22u)&1u)),mc23=b64((u1)((C9_star>>23u)&1u));u64 mc24=b64((u1)((C9_star>>24u)&1u)),mc25=b64((u1)((C9_star>>25u)&1u));u64 mc26=b64((u1)((C9_star>>26u)&1u));u64 mh0=b64((u1)(hi5&1u)),mh1=b64((u1)((hi5>>1u)&1u));u64 mh2=b64((u1)((hi5>>2u)&1u)),mh3=b64((u1)((hi5>>3u)&1u));u64 mh4=b64((u1)((hi5>>4u)&1u));u8 c0x1_5=(u8)(c0x1&31u),c0a1_5=(u8)(c0a1&31u);u8 c4x5_5=(u8)(c4x5&31u),cv5_5=(u8)(cv5&31u),cx0_adj_5=(u8)(add8((u8)C_X0_f0,0x14u)&31u);u8 _Kb=sub8(add8(add8(cx0_adj_5,x8(c0a1_5,a8(a0_lo7,c0x1_5))),x8(cv5_5,a8(e0_lo7,c4x5_5))),a0_lo7);u64 _k0m=b64((u1)(_Kb&1u)),_k1m=b64((u1)((_Kb>>1u)&1u)),_k2m=b64((u1)((_Kb>>2u)&1u)),_k3m=b64((u1)((_Kb>>3u)&1u));u1 _k4_o=(u1)((_Kb>>4u)&1u),_k4_e=x1(_k4_o,x1(not1((u1)((c0x1_5>>4u)&1u)),(u1)((c4x5_5>>4u)&1u)));u64 _k4m_o=b64(_k4_o),_k4m_e=b64(_k4_e);u64 _a2m_h=b64((u1)((a0_lo7>>2u)&1u)),_a3m_h=b64((u1)((a0_lo7>>3u)&1u)),_a4m_o=b64((u1)((a0_lo7>>4u)&1u)),_a4m_e=n64(_a4m_o);S1_SLOW_BODY_U64(0,e);S1_SLOW_BODY_U64(1,o);S1_SLOW_BODY_U64(2,e);S1_SLOW_BODY_U64(3,o);S1_SLOW_BODY_U64(4,e);S1_SLOW_BODY_U64(5,o);S1_SLOW_BODY_U64(6,e);S1_SLOW_BODY_U64(7,o);}
#ifndef S3B_H7_6C_Y22_0_Y23_0_H
#define S3B_H7_6C_Y22_0_Y23_0_H
#define S3B_H7_6C_Y22_0_Y23_0_N_CORNERS 6u
#define S3B_H7_6C_Y22_0_Y23_0_N_XOR 2673u
#define S3B_H7_6C_Y22_0_Y23_0_N_AND 992u
#define S3B_H7_6C_Y22_0_Y23_0_N_OR 954u
#define S3B_H7_6C_Y22_0_Y23_0_N_NOT 1589u
#define S3B_H7_6C_Y22_0_Y23_0_N_OPS 4619u
#define X(a,b) x16(a,b)
#define A(a,b) a16(a,b)
#define O(a,b) o16(a,b)
#define N(a) n16(a)
#define _a(a,b,c,d,e) N(O(O(O(O(a,b),c),d),e))
#define _e(a,b,c,d,e) O(O(O(O(a,b),c),d),e)
#define _f(a,b,c) E(G(a,b),c)
#define _h(a,b,c) E(H(a,b),c)
#define _i(a,b,c) X(A(a,b),c)
#define _j(a,b,c) X(X(a,b),c)
#define G(a,b) a16(n16(a),n16(b))
#define H(a,b) a16(a,n16(b))
#define _I(a,b) a16(n16(a),b)
#define J(a,b) o16(a,n16(b))
#define _K(a,b) o16(n16(a),b)
#define L(a,b) o16(n16(a),n16(b))
#define E(a,b) x16(a,n16(b))
#define d LY0
#define e LY1
#define g LY2
#define h LY3
#define i LY4
#define j LY5
#define k LY6
#define l LY7
#define n LY8
#define o LY9
#define q LY10
#define r LY11
#define t LY12
#define w LY13
#define x LY14
#define z LY15
#define B LY16
#define D LY17
#define F LY18
#define Q LY19
#define S LY20
#define T LY21
#define U LY22
#define W LY23
#define Y LY24
#define Z LY25
#define aa LPAR
#define ab LVAL
#define ac LPL0
#define ad LR2B
#define ae LR2S
#define af LB1
#define ag D10
#define ah D11
#define ai D12
#define S3B_H7_6C_Y22_0_Y23_0_EVAL(oa,ob) do{\
u16 aV,bk,bB,ak,aj,an,bC,bd,a5,aI,f3,aJ,ay,ar,ej,aK,ek,bl,aO,be,bt,aW,ao,aE,au,aL,f4,al,aP,aS,a6,bD,cQ,bV,a7,g_,am,cR,ds,fb,el,f5,em,f6,bf,dt,en,bu,aM,f7,ha,bW,bE,ap,bm,cm,av,cn,as,at,aX,f8,bX,aw,a9,aF,eo,du,fc,ax,a_,aG,cS,hb,aq,dv,ep,hc,aT,cT,ba,bg,bY,bZ,bF,aN,fd,l3,cU,aA,hd,bw,he,dw,f9,aQ,b_,co,ca,eq,dz,f_,bh,bG,dA,er,dB,l4,bx,iU,cV,hf,cW,cq,j1,dC,cX,aY,cY,cr,j2,fe,es,cb,ff,ga,iV,bn,gb,cs,et,eu,dD,bo,bH,hg,hh,ct,ew,j3,l5,aH,by,cZ,fg,cc,hj,cu,gc,j4,dE,j5,dF,gd,fh,cw,cx,ge,j6,bI,cA,j7,c1,dG,c2,cB,j8,iW,c4,l6,hk,cC,bi,c5,bp,hl,az,iX,j9,cD,iY,fi,gf,gg,bb,hm,ex,bj,fj,bJ,l7,j_,ka,aR,aU,aZ,fk,fl,bK,fm,dH,dI,bL,cd,aB,aD,bc,fn,iZ,i0,l8,ey,l9,dJ,aC,kb,hn,a4,bz,kc,ho,i1,gh,fo,gi,ez,kd,eA,eB,l_,ma,hp,i2,gj,eC,ke,i3,mb,eD,dK,bM,gk,gl,bN,fp,bq,gm,c_,eE,br,eF,gn,eG,fq,dL,da,cE,mc,i4,cF,md,db,i5,dc,go,bO,cG,gp,ce,hq,i6,me,i7,mf,i8,mg,hr,fr,eH,dd,fs,ft,mh,eI,hs,mi,fu,bP,de,gq,fv,fw,gr,fx,gs,mj,dM,gt,gu,eJ,gv,fy,mk,ml,df,dg,gw,kf,mm,dN,ht,mn,bQ,fz,bA,cH,fA,hu,bR,gx,dO,mo,mp,mq,hv,dP,mr,ms,dQ,dR,mt,dS,dT,mu,mv,mw,mx,cf,hw,eK,kg,cI,kh,fB,my,mz,mA,hx,gy,hy,hz,mB,mC,bs,dU,fC,eL,fD,fE,hA,i9,ki,mD,fF,i_,mE,eM,eN,cg,hB,dV,dW,dX,dY,eO,eP,hC,mF,eQ,eR,hD,mG,hE,ch,dh,mH,gz,mI,fG,ja,cj,di,fH,hF,mJ,dZ,fI,jb,d0,fJ,jc,gA,fK,cJ,cK,d1,dj,jd,kj,mK,kk,gB,mL,kl,d2,cL,km,eS,gC,kn,je,jf,mM,ko,kq,jg,cM,bS,d3,eT,jh,kr,ks,mN,mO,dk,hG,fL,d4,ji,jj,mP,jk,kt,gD,jl,fM,dl,mQ,mR,ku,mS,kv,kw,mT,kx,ky,kz,gE,kA,kB,kC,mU,mV,hH,mW,kD,jm,mX,mY,mZ,m_,na,nb,fN,nc,nd,ne,nf,ng,nh,ni,nj,gF,jn,nk,eU,kE,cN,jo,jp,kF,kG,gG,jq,jr,kH,gH,nl,kI,ck,kJ,fO,js,gI,jt,nm,ju,nn,kK,kL,gJ,no,np,nq,nr,ns,nt,nu,nv,nw,nx,ny,kM,kN,nz,hI,jv,nA,nB,nC,nD,nE,nF,nG,nH,nI,nJ,nK,nL,nM,d5,kO,kP,d6,kQ,kR,jw,jx,cl,jy,kS,eV,fP,kT,jz,nN,nO,nP,nQ,kU,nR,nS,fQ,jA,fR,jB,nT,nU,hJ,nV,jC,kV,hK,nW,jD,nX,nY,nZ,kW,n0,kX,n1,n2,n3,n4,n5,kY,n6,kZ,n7,k0,n9,n_,k1,oc,k2,od,oe,of,k3,jE,og,oh,oi,oj,jF,ok,jG,ol,om,on,oo,jH,k4,k5,k6,k7,op,oq,os,k8,jI,jJ,hL,hM,jK,k9,jL,hN,ot,ou,ov,k_,ow,hO,jM,la,lb,ox,oy,lc,oz,oA,oB,hP,oC,oD,jN,jO,oE,oF,hQ,oG,oH,oI,ld,le,jP,jQ,oJ,hR,jR,hS,lf,lg,jS,oK,lh,gK,d7,gL,hT,gM,oL,oM,hU,li,oN,oO,lj,oP,oQ,oR,lk,oS,oT,oU,oV,oW,oX,oY,oZ,ll,o0,o2,o3,lm,o4,o5,o6,o7,o9,o_,pa,pb,pc,ln,pd,pe,pf,gN,d8,hV,d9,pg,ph,lp,lq,gO,d_,pj,eW,dm,pk,pl,lr,ls,hW,gP,jT,pm,lt,pn,po,pp,pq,pr,lu,lv,lw,ps,pt,pu,lx,hX,pv,px,py,pz,ly,fS,lz,pA,fT,hY,jU,hZ,pB,pC,pD,pE,pF,pG,pH,h0,pI,pJ,pK,pL,pM,pN,lA,pO,pP,pQ,gQ,pR,pS,lB,h1,pT,pU,jV,lC,lD,ea,pV,fU,jW,h2,fV,pW,pX,h3,pY,fW,pZ,p4,p5,p6,p7,h4,lE,p9,p_,qa,qb,lF,qc,gR,gS,lG,eb,qd,lH,qe,h5,h6,qf,gT,qg,lI,qh,jX,qi,qj,qk,ql,qm,h7,lJ,lK,qn,eX,qo,h8,h9,qp,qq,dn,cO,qr,lL,qs,lM,qt,qu,h_,qv,ia,dp,qw,qx,ib,ic,lN,ie,jY,eY,fX,ig,qy,qz,ih,qA,lO,ii,qB,lP,bT,lQ,qC,qD,qE,ij,ik,qF,bU,dq,qG,il,im,in,gU,io,gV,ec,qH,lR,eZ,fY,ip,gW,qI,fZ,qJ,qK,qL,ed,f1,jZ,ee,iq,gX,gY,lS,ir,f2,e8,gZ,qM,qN,qO,e9,ef,is,cP,qP,it,g0,qQ,iu,iv,qR,e_,qS,iw,qT,qU,ix,iy,iz,g1,qV,dr,lT,j0,qW,qX,qY,iA,iB,iC,qZ,q0,lU,lV,q1,q2,lW,q3,lX,g2,eg,iD,iE,eh,q4,iF,lY,iG,iH,q5,iI,lZ,iJ,iK,l0,iL,iM,fa,iN,q6,ei,iO,l1,l2,q7,iP,q8,q9,q_,iQ,iR,ra,iS,iT,g3,g4,g5,g6,g7,g8,g9;aV=X(j,Q);bk=X(d,Y);bB=X(k,l);ak=X(h,i);aj=X(h,aa);an=X(i,j);bC=X(e,w);bd=X(d,e);a5=X(z,B);aI=X(Q,S);f3=X(h,Y);aJ=X(i,k);ay=X(n,x);ar=X(x,z);ej=X(h,x);aK=X(n,w);ek=X(T,aV);bl=X(i,aV);aO=X(z,bk);be=X(T,bk);bt=X(g,a5);aW=X(aj,f3);ao=X(k,ej);aE=X(i,ek);au=X(T,aO);aL=X(e,be);f4=X(a5,X(o,bC));a5=X(bl,bt);al=X(S,bt);aP=X(T,aW);aS=X(l,aW);a6=X(bB,aW);bD=X(Y,X(o,ay));cQ=X(aa,f4);bV=X(e,a5);a7=X(z,al);g_=X(f3,al);al=X(bB,aP);am=X(l,aP);cR=X(k,bD);ds=X(T,bD);fb=X(aO,a7);el=X(Q,g_);f5=X(e,el);em=X(T,el);f6=X(e,em);bf=G(k,l);dt=G(l,n);en=G(l,aP);bu=G(be,F);be=_I(l,aW);aM=H(bk,F);f7=A(d,e);ha=H(bB,aP);bW=A(bB,aW);bE=X(j,bu);ap=X(n,en);bm=X(n,be);cm=X(Q,aM);av=X(Q,bu);cn=X(n,ha);as=X(bu,aM);aM=X(n,bW);bu=X(F,bE);at=X(l,ap);aX=X(e,ap);f8=X(F,cm);bX=X(f7,bd);aw=X(bf,cn);a9=X(bf,aM);aF=X(aV,bu);eo=X(Q,bu);du=X(i,at);fc=X(bE,bt);ax=X(bB,aw);a_=X(bC,aF);bC=X(e,eo);aG=X(dt,f4);cS=X(f8,a5);hb=X(f7,fc);aq=X(ap,aP);dv=X(bm,aP);ep=X(aw,aP);hc=X(a9,aP);aT=X(bm,aS);cT=_j(dt,bB,bD);ba=X(F,a_);bg=X(d,a_);bY=X(T,a_);bZ=X(n,bC);bF=X(i,bC);aN=X(en,aG);en=X(be,aG);aG=X(dt,cQ);fd=X(be,X(aW,f4));be=X(cm,bV);f4=X(bX,cS);l3=X(as,hb);cU=X(f7,a7);aA=X(l,aq);hd=X(i,dv);bw=X(i,ep);he=X(i,hc);dw=X(j,cT);f9=X(T,cT);aQ=X(d,ba);b_=X(T,ba);co=X(w,bg);ca=X(T,bg);eq=X(i,bZ);dz=X(d,bZ);f_=X(l,bZ);bh=X(ay,bZ);bG=X(d,bF);dA=X(l,aN);er=X(d,aN);dB=X(dt,aN);dt=X(d,en);l4=X(d,fd);bx=X(aO,cU);iU=X(au,cU);cV=X(i,aA);hf=X(aS,hd);cW=X(bB,bw);cq=X(T,aQ);j1=X(j,aQ);dC=X(d,co);cX=X(ay,eq);aY=X(T,dz);cY=X(ay,dz);cr=X(d,f_);j2=X(w,bG);fe=X(d,dA);es=X(aS,dB);cb=X(bd,bx);ff=X(f7,em);ga=X(he,hf);iV=X(i,cW);bn=X(d,aY);gb=X(as,aY);cs=X(cQ,aY);et=X(i,cr);eu=X(bd,ff);dD=X(e,iV);bo=X(i,bn);bH=X(F,bn);hg=X(l,bn);hh=X(bf,bn);ct=X(ay,bn);ew=X(as,bn);j3=X(aK,gb);l5=X(aG,et);aH=X(d,bo);by=X(F,bo);cZ=X(ay,bo);fg=X(as,bo);cc=X(T,bH);hj=X(l,bH);cu=X(ay,bH);gc=X(as,bH);j4=X(as,ct);dE=X(aM,ew);j5=X(aK,ew);dF=X(l,aH);gd=X(bf,aH);fh=X(T,aH);cw=X(F,aH);cx=X(ay,aH);ge=X(as,aH);j6=X(cQ,aH);bI=X(l,by);cA=X(ay,by);j7=X(aK,fg);c1=X(d,cc);dG=X(i,cc);c2=X(ay,cc);cB=X(n,cc);j8=X(as,cu);iW=X(aK,gc);c4=X(F,dF);l6=X(aG,dF);hk=X(T,gd);cC=X(cn,fh);bi=X(ay,fh);c5=X(ay,cw);bp=X(as,cw);hl=X(cQ,cw);az=X(aO,cx);iX=X(as,cx);j9=X(aK,ge);cD=X(F,bI);iY=X(as,cA);fi=X(cn,c1);gf=X(i,c1);gg=X(l,c1);bb=X(ay,c1);hm=X(l,dG);ex=X(cn,dG);bj=X(ay,dG);fj=X(i,cB);bJ=X(as,c4);l7=X(aG,c4);j_=X(as,c5);ka=X(aK,bp);aR=X(d,az);aU=X(i,az);aZ=X(F,az);fk=X(ar,az);fl=X(au,iX);bK=X(ay,iY);fm=X(i,fi);dH=X(ay,gf);dI=X(aG,gg);bL=X(T,bb);cd=X(ar,bj);aB=X(i,aR);aD=X(F,aR);bc=X(ar,aU);fn=X(d,fl);iZ=X(F,fl);i0=X(i,fl);l8=X(aK,bK);ey=X(ha,fm);ha=X(i,dI);l9=X(F,dI);dJ=X(ay,bL);ay=X(F,bL);aC=X(aO,bL);kb=X(as,bL);hn=X(d,cd);a4=X(F,aB);bz=X(bd,bc);kc=X(au,fn);ho=X(F,fn);i1=X(i,fn);gh=X(an,ey);fo=X(l,dJ);gi=X(as,dJ);ez=X(cQ,dJ);kd=X(as,ay);eA=X(au,hn);eB=X(ap,bz);l_=X(aw,bz);ma=X(aA,bz);hp=X(i,ho);i2=X(d,gh);gj=X(F,fo);eC=X(aG,fo);ke=X(aK,gi);aK=X(bd,eA);i3=X(d,hp);mb=X(aG,gj);aG=_I(n,bf);eD=H(an,X(i,aq));dK=G(bl,av);bM=G(au,cd);cd=G(j,aq);gk=_I(bu,aV);gl=G(au,X(ar,bh));bN=_I(aE,aF);fp=A(bo,at);bq=A(aO,X(ar,cZ));gm=G(j,X(T,aA));c_=H(ek,av);eE=A(bH,at);br=A(aO,X(ar,cu));eF=A(ek,aF);gn=A(bn,at);bn=H(aO,X(ar,ct));eG=G(aE,av);fq=A(by,at);dL=H(aO,X(ar,cA));da=G(aV,bE);bE=H(au,X(ar,c2));aV=A(bl,aF);bl=H(au,X(ar,cX));cE=G(aE,cm);mc=H(bK,bm);i4=H(X(ar,ho),au);cF=A(ek,f8);md=H(ew,bm);ew=H(X(ar,i1),au);db=H(ek,cm);ek=H(gc,bm);i5=G(X(ar,hp),au);dc=_I(aE,f8);f8=H(fg,bm);fg=G(X(ar,fn),au);aE=G(j,aA);go=H(an,cV);bO=_I(X(ar,bi),au);cG=_I(X(ar,bb),au);gp=_I(cw,at);cw=_I(aO,eA);eA=_I(aY,at);aY=_I(aO,bc);bc=G(aO,X(ar,aC));ce=_I(aH,at);aH=G(aO,fk);aO=G(X(ar,cY),au);hq=G(hn,au);hn=G(ge,bm);i6=H(au,X(ar,fl));me=G(gi,bm);i7=H(au,X(ar,i3));mf=G(gb,bm);i8=A(au,X(ar,i0));mg=G(bp,bm);bm=A(au,X(ar,iZ));ar=H(an,bw);bw=G(j,ep);hr=A(an,X(T,cW));fr=H(X(bf,bo),ax);bo=_I(j,X(aw,a6));eH=H(X(bf,bH),ax);bH=H(hh,ax);dd=H(X(bf,by),ax);by=H(X(cn,cc),aw);fs=H(X(d,cC),aw);ft=A(an,he);he=H(X(aM,bK),a9);bK=_I(j,hc);hc=H(dE,a9);mh=H(X(aM,gc),a9);gc=H(X(i,dE),a9);dE=_I(j,iV);eI=A(an,cW);cW=H(cC,aw);cC=G(X(bf,dJ),ax);hs=G(X(F,fi),aw);mi=G(X(aM,ge),a9);ge=G(X(aM,gi),a9);gi=G(X(aM,gb),a9);gb=G(X(aM,bp),a9);bp=H(an,du);a9=H(hm,aA);aM=G(j,at);fu=H(f_,aA);bP=A(an,X(aS,cV));cV=G(cD,aq);de=_I(j,X(T,ap));gq=G(hj,aq);fv=G(hg,aq);fw=G(bI,aq);gr=G(X(l,cc),aA);fx=G(X(d,et),aA);gs=H(an,hf);hf=_I(X(as,bI),aT);bI=G(j,X(aS,dv));mj=_I(X(as,hg),aT);hg=_I(X(as,hj),aT);hj=_I(X(as,cD),aT);cD=_I(j,ap);dM=A(an,X(i,ap));gt=G(et,aA);gu=G(gg,aA);eJ=H(c4,aq);c4=H(gj,aq);gv=H(fo,aq);fy=H(dF,aq);dF=H(cr,aA);cr=H(X(F,et),aA);mk=A(X(F,bJ),aT);ml=A(X(as,fo),aT);fo=A(X(as,gj),aT);gj=A(bJ,aT);bJ=X(k,cd);aT=X(k,bw);as=X(k,gm);df=X(k,bo);dg=X(k,aM);gw=X(k,_I(j,dv));dv=X(k,bK);kf=X(k,aE);mm=X(k,dE);dN=X(k,de);ht=X(k,bI);mn=X(k,cD);bQ=X(bf,aG);fz=X(eF,bn);bA=X(bN,bq);cH=X(dK,bM);fA=X(c_,br);hu=X(aV,bl);bR=X(c_,bc);gx=X(eG,dL);dO=X(da,bE);mo=X(bq,cV);mp=X(bn,fv);mq=X(dL,fw);hv=X(br,gq);dP=X(cE,bm);mr=X(db,i7);ms=X(bl,fs);dQ=X(dc,fg);dR=X(db,i5);mt=X(dc,i6);dS=X(cF,ew);dT=X(cE,i4);mu=X(cF,i8);mv=X(aH,fy);mw=X(aY,c4);mx=X(cw,eJ);cf=X(bc,gv);hw=X(gn,bn);eK=X(fq,dL);kg=X(fp,bq);cI=X(bO,gt);kh=X(eE,br);fB=X(eA,aY);my=X(ce,aH);mz=X(bl,fx);mA=X(eI,H(X(aw,ex),ax));hx=X(bE,gr);gy=X(cG,gu);hy=X(gl,fu);hz=X(bM,a9);mB=X(hq,cr);mC=X(aO,dF);bs=X(bO,cW);dU=X(j,bJ);fC=X(j,aT);eL=X(j,as);fD=X(j,df);fE=X(j,dg);hA=X(j,gw);i9=X(j,dv);ki=X(j,kf);mD=X(j,mm);fF=X(j,dN);i_=X(j,ht);mE=X(j,mn);eM=X(dK,aI);eN=X(gk,aI);cg=X(bN,aI);bN=X(c_,aI);hB=X(eF,aI);eF=X(eG,aI);eG=X(da,aI);da=X(aV,aI);aV=X(cE,aI);dV=X(cF,aI);dW=X(db,aI);dX=X(dc,aI);aI=X(eD,aJ);dY=X(H(an,X(aW,du)),aJ);du=_i(an,hd,aJ);hd=X(go,aJ);eO=X(ar,aJ);eP=X(hr,aJ);hC=X(ft,aJ);mF=X(eI,aJ);eQ=X(bp,aJ);eR=X(bP,aJ);hD=X(gs,aJ);mG=X(dM,aJ);aJ=X(bH,fz);hE=X(fr,bA);ch=X(cC,bR);dh=X(cd,ej);cd=X(fz,bu);fz=X(av,eM);bu=X(aX,eM);ej=X(aX,eN);mH=X(aX,cg);gz=X(av,bN);mI=X(aX,hB);fG=X(av,eF);ja=X(aX,eF);cj=X(av,eG);di=X(an,aI);fH=X(an,dY);hF=X(an,du);mJ=X(an,hd);dZ=X(an,eO);fI=X(an,eP);jb=X(an,hC);d0=X(an,eQ);fJ=X(an,eR);jc=X(an,hD);gA=X(cg,aF);fK=X(hB,aF);cJ=X(eN,aF);cK=X(da,aF);d1=X(bt,cd);bt=X(hu,a5);dj=X(dO,fc);fc=X(l,bu);jd=X(l,ej);kj=X(aX,gz);mK=X(aX,fG);kk=X(d,ja);gB=X(bd,cj);mL=X(bu,aP);kl=X(ej,aP);d2=X(dU,bD);cL=X(dY,bD);km=_i(bZ,at,bD);eS=X(di,bD);gC=X(mJ,bD);bD=X(aX,gA);kn=X(aX,fK);aX=X(aG,cQ);aG=X(cH,bV);bV=X(bA,X(aF,a5));a5=X(bR,hb);bR=X(gl,a7);a7=X(cd,g_);cd=X(d,fc);g_=X(av,fc);hb=X(d,jd);cQ=X(aF,jd);je=X(av,kj);jf=X(at,gB);mM=X(ap,gB);ko=X(gB,aq);kq=X(ja,am);jg=X(gB,ep);cM=X(bQ,cR);bS=X(gm,cR);gm=_j(aE,_I(c1,at),cR);aE=X(aM,cT);aM=X(cD,cT);cD=X(G(bZ,ap),d2);cT=X(H(c1,ap),d2);cR=X(G(dz,ap),d2);dz=X(H(cc,ap),d2);d2=X(fq,cL);fq=X(gp,cL);cc=X(fp,cL);fp=X(ce,cL);cL=X(hA,ds);ce=X(hF,ds);d3=X(gw,ds);eT=X(du,ds);ds=X(G(dG,ap),eS);jh=X(H(eq,ap),eS);eq=X(H(fh,ap),eS);kr=X(G(gf,ap),eS);eS=X(_I(fh,at),gC);fh=_i(dG,at,gC);gC=X(d,bD);dG=X(d,kn);gf=X(mz,aN);ks=X(hx,aN);mN=X(hy,aN);mO=X(hz,aN);aN=X(bW,aX);bW=X(au,bR);dk=X(br,fb);br=X(dL,fb);dL=X(eL,a7);fb=X(fD,a7);hG=X(fF,a7);a7=X(gx,el);fL=X(fA,el);d4=X(hu,el);hu=X(av,cd);el=X(am,cd);ji=X(aF,hb);jj=X(d,je);mP=X(am,je);jk=X(av,jf);kt=X(d,kq);gD=X(av,jg);jl=X(j,cM);fM=X(i,cM);dl=X(bw,cM);bw=X(bo,cM);bo=X(dE,cM);cM=X(eE,bS);eE=X(_I(dJ,at),bS);dJ=X(gn,bS);gn=X(eA,bS);bS=X(bP,dw);bP=X(bp,dw);bp=X(de,dw);de=X(dM,dw);dw=X(fu,aE);fu=X(gr,aE);gr=X(gu,aE);gu=X(dF,aE);aE=X(bI,f9);bI=X(gs,f9);gs=X(H(gg,aq),aM);gg=X(G(f_,aq),aM);aM=X(a_,cD);f_=X(ap,cD);f9=X(ap,cT);dF=X(j,cT);eA=X(bg,cR);dE=X(ba,dz);mQ=X(j,dz);mR=X(at,d2);ku=X(an,d2);mS=X(at,fq);kv=X(an,fq);kw=X(an,cc);mT=X(bY,cc);kx=X(an,fp);ky=X(md,cL);kz=X(mf,cL);cL=X(f8,ce);gE=X(hn,ce);ce=X(ek,d3);kA=X(me,d3);d3=X(mc,eT);kB=X(mg,eT);eT=X(ba,ds);kC=X(an,ds);mU=X(ap,ds);mV=X(a_,jh);hH=X(an,jh);mW=X(ap,jh);kD=X(bg,eq);jm=X(an,kr);mX=X(an,fh);mY=X(am,gC);mZ=X(aF,gC);m_=X(am,dG);na=X(aF,dG);nb=X(kr,aQ);fN=X(da,co);nc=X(fp,ca);nd=X(mo,dA);ne=X(mp,dA);nf=X(mq,dA);ng=X(hv,dA);dA=X(cI,er);nh=X(gy,er);ni=X(mB,er);nj=X(mC,er);er=X(kj,dB);gF=X(bD,dB);dB=X(Y,aN);jn=X(bk,aN);aN=X(e,bW);bk=_j(Q,f3,_j(e,gk,bR));gk=X(aY,bx);aY=X(aH,bx);aH=X(cG,iU);bx=X(bO,iU);bO=X(hq,iU);hq=X(bC,dL);f3=X(bC,fb);nk=X(bC,hG);eU=X(bA,f5);bA=X(cH,f5);cH=X(dO,f5);dO=X(dY,a7);f5=X(eP,a7);kE=X(eR,a7);cN=X(ao,a7);a7=X(as,fL);jo=X(df,fL);jp=X(dN,fL);fL=X(di,d4);kF=X(dZ,d4);kG=X(d0,d4);gG=X(ao,d4);d4=X(dT,em);jq=X(dR,em);em=X(av,el);jr=X(am,ji);kH=X(am,jj);gH=X(am,jk);nl=X(d,jk);kI=X(d,gD);ck=X(ar,jl);ar=X(T,jl);kJ=_j(eI,G(hk,ax),jl);fO=X(hr,fM);hr=X(mA,fM);fM=X(G(X(cn,bZ),aw),dl);cn=X(by,dl);js=X(H(fi,aw),dl);fi=X(hs,dl);dl=X(cC,bw);cC=X(eH,bw);gI=X(bH,bw);bH=X(G(X(d,hh),ax),bw);bw=X(G(X(bf,c1),ax),bo);c1=X(H(X(bf,bZ),ax),bo);bo=X(j,cM);bZ=X(j,eE);bf=X(j,dJ);hh=X(bY,dJ);jt=X(j,gn);nm=X(ca,gn);ju=X(cV,bS);cV=X(fy,bS);fy=X(fw,bS);fw=X(eJ,bS);bS=X(a9,bP);a9=X(fx,bP);fx=X(gt,bP);gt=X(cr,bP);bP=X(fv,bp);fv=X(c4,bp);c4=X(gq,bp);gq=X(gv,bp);bp=X(H(et,aq),de);et=X(G(hm,aq),de);de=X(j,dw);hm=X(aA,dw);gv=X(j,fu);cr=X(j,gr);eJ=X(j,gu);nn=X(bg,gu);kK=X(hg,aE);kL=X(ml,aE);gJ=X(j,aE);aE=X(j,bI);no=X(hf,bI);np=X(j,gg);nq=X(ap,aM);nr=X(j,f9);ns=X(j,eA);nt=X(b_,ku);nu=X(at,kx);nv=X(an,eT);\
nw=X(an,mV);nx=X(an,kD);ny=X(ap,jm);kM=X(aF,mY);kN=X(aF,m_);nz=X(kv,cq);hI=X(at,fN);jv=X(ep,fN);ep=X(aq,fN);nA=X(ap,fN);nB=X(T,nd);nC=X(T,ne);nD=X(T,nf);nE=X(T,ng);nF=X(mv,fe);nG=X(mw,fe);nH=X(mx,fe);nI=X(cf,fe);fe=X(hw,es);nJ=X(eK,es);nK=X(kg,es);nL=X(kh,es);nM=X(my,gF);d5=X(gl,aN);gl=X(ki,bk);kO=X(mD,bk);kP=X(mE,bk);d6=X(au,bk);kQ=X(cw,cb);kR=X(bc,cb);bc=X(bd,aH);cb=X(bd,bx);bd=X(fH,eU);jw=X(fI,eU);jx=X(fJ,eU);cl=X(ao,eU);eU=X(di,bA);jy=X(dZ,bA);kS=X(d0,bA);eV=X(ao,bA);bA=X(bJ,cH);fP=X(aT,cH);kT=X(dg,cH);cH=X(aL,dO);jz=X(aL,f5);nN=X(aL,kE);nO=X(ku,cN);nP=X(aL,a7);nQ=X(aL,jo);kU=X(aL,jp);nR=X(aL,fL);nS=X(hH,gG);fQ=X(mu,ff);jA=X(mt,ff);ff=X(ao,d4);fR=X(dS,f6);jB=X(dQ,f6);f6=X(ao,jq);nT=X(d,em);nU=X(d,jr);hJ=X(av,kH);nV=X(d,gH);jC=X(fs,ck);fs=X(G(ex,aw),ck);ex=X(cW,ck);cW=X(G(fm,aw),ck);ck=X(bK,ar);bK=X(ft,ar);ar=X(dd,fO);ft=X(G(X(F,gd),ax),fO);fm=X(fr,fO);fr=X(G(gd,ax),fO);fO=X(a_,fM);gd=X(j,fM);kV=X(j,cn);hK=X(j,js);nW=X(aw,js);jD=X(j,fi);nX=X(bg,fi);nY=X(j,dl);nZ=X(j,cC);kW=X(j,gI);n0=X(bY,gI);kX=X(j,bH);n1=X(ca,bH);n2=X(j,c1);n3=X(b_,bo);n4=X(cq,bZ);n5=X(ao,jt);kY=X(an,ju);n6=X(aq,ju);kZ=X(an,cV);n7=X(aq,cV);k0=X(an,fy);n9=X(cN,fy);n_=X(b_,fy);k1=X(an,fw);oc=X(cq,fw);k2=X(ba,bS);od=X(an,bS);oe=X(a_,a9);of=X(an,a9);k3=X(bg,fx);jE=X(an,gt);og=X(aQ,gt);oh=X(j,bP);oi=X(aq,fv);oj=X(j,fv);jF=X(j,c4);ok=X(b_,c4);jG=X(j,gq);ol=X(cq,gq);om=X(an,et);on=X(aA,de);oo=X(ba,gv);jH=X(aA,cr);k4=X(mj,gJ);k5=X(fo,gJ);gJ=X(hj,aE);k6=X(mk,aE);aE=X(i,no);k7=X(i,X(gj,bI));bI=X(j,nq);op=X(ap,nv);oq=X(ap,nx);os=X(d,kM);k8=X(d,kN);jI=X(aF,hI);jJ=X(aF,jv);hL=X(hw,cs);hw=X(fB,cs);cs=X(c_,X(bQ,er));bQ=X(bM,d5);bM=X(bE,d5);c_=X(T,d5);d5=X(ao,kP);hM=X(bJ,d6);jK=X(aT,d6);k9=X(dg,d6);d6=X(km,X(ao,bk));bk=X(br,kQ);jL=X(dk,kR);hN=X(aL,bd);ot=X(bF,bd);ou=X(aL,jw);ov=X(bF,jw);k_=X(aL,jx);ow=X(bF,jx);hO=X(cc,cl);jM=X(aL,eU);la=X(aL,jy);lb=X(aL,kS);ox=X(kC,eV);oy=X(aL,bA);lc=_j(ao,dz,bA);oz=X(aL,fP);oA=_j(ao,mR,cH);oB=_j(ao,mW,nR);hP=X(gw,fQ);oC=X(dv,fQ);oD=X(ht,fQ);fQ=X(ao,jA);jN=X(dP,eu);jO=X(mr,eu);eu=X(gw,fR);oE=X(dv,fR);oF=X(ht,fR);fR=X(ao,jB);hQ=X(gA,dD);oG=X(fK,dD);oH=X(eM,dD);oI=X(eN,dD);ld=X(eF,dD);le=X(cg,dD);jP=X(hB,dD);jQ=X(gz,dD);oJ=X(a_,jC);hR=X(an,jC);jR=X(aw,fs);hS=X(an,fs);lf=X(aw,ex);lg=X(an,ex);jS=X(an,cW);oK=X(aQ,cW);lh=X(hc,ck);gK=X(gi,ck);d7=X(j,ck);ck=X(gc,bK);gL=X(mi,bK);hT=X(an,bK);bK=X(ax,ar);gM=X(an,ar);oL=X(ax,ft);oM=X(an,ft);hU=X(cq,ft);li=X(an,fm);oN=X(cl,fm);oO=X(bY,fm);lj=X(an,fr);oP=X(ca,fr);oQ=X(j,fO);oR=X(ba,kV);lk=X(aw,hK);oS=X(cq,nY);oT=X(b_,nZ);oU=X(ax,kW);oV=X(ax,kX);oW=X(cl,kY);oX=X(bY,kY);oY=X(ca,kZ);oZ=X(aq,k1);ll=X(aA,k2);o0=X(eV,od);o2=X(an,oe);o3=X(gG,of);lm=X(aA,k3);o4=X(aA,jE);o5=X(bY,oh);o6=X(ao,X(hG,bP));o7=X(ao,oi);o9=X(ca,oj);o_=X(aq,jF);pa=X(aq,jG);pb=X(j,jH);pc=X(bg,oq);ln=X(am,jI);pd=X(d,jI);pe=X(d,jJ);pf=X(cI,l5);cI=X(av,cs);gN=_j(eH,fA,cs);fA=X(ch,cs);eH=X(F,cs);d8=X(e,bQ);hV=X(bc,bM);d9=X(bq,c_);bq=X(bn,c_);c_=X(n2,X(ao,kO));bn=X(np,d5);pg=X(bC,hM);ph=X(aL,hM);lp=X(bC,jK);lq=X(aL,k9);gO=X(d,bk);d_=X(cN,bk);pj=X(a7,jL);eW=X(d,jL);dm=X(aO,X(cG,bc));pk=_j(ao,mU,jM);pl=X(nJ,oA);lr=X(ao,jN);ls=X(ao,jO);hW=X(d,hQ);gP=X(bB,oH);jT=X(bB,oI);bB=X(d,ld);pm=X(d,jP);lt=X(av,jQ);pn=X(an,oJ);po=X(gG,hR);gG=X(an,jR);pp=X(eV,hS);pq=X(aw,lg);pr=X(aw,jS);lu=X(mh,d7);lv=X(ge,d7);d7=X(he,hT);lw=X(gb,hT);hT=X(cN,gM);ps=X(b_,gM);pt=X(an,hU);pu=X(ax,lj);lx=X(aw,oQ);hX=X(ao,oV);pv=X(k_,X(ao,n6));px=X(an,ll);py=X(an,lm);pz=X(aq,o7);ly=X(es,X(fB,k8));fB=X(d,ln);es=X(hI,pf);fS=X(T,cI);lz=X(aJ,eH);pA=X(hE,eH);eH=X(dd,X(gx,cs));cs=X(fP,hV);gx=X(kT,hV);dd=X(d,hV);fT=X(aL,hV);hY=X(aY,d9);jU=X(gk,bq);hZ=_j(ao,f_,pg);pB=X(cH,gO);pC=X(jz,gO);pD=X(fw,d_);pE=X(kv,d_);pF=X(oM,d_);pG=_j(ao,bZ,pj);pH=X(kU,eW);h0=X(aN,dm);pI=X(aF,hW);pJ=X(d,gP);pK=X(av,gP);pL=X(d,lt);pM=X(gN,X(T,jQ));pN=X(ba,gG);lA=X(la,X(ao,jR));pO=X(jz,X(ao,bK));pP=X(a_,lx);pQ=X(ax,hX);gQ=X(nB,pv);pR=X(ba,px);pS=X(kU,X(ao,o_));lB=X(gF,j6);h1=X(a7,cB);pT=X(jo,cB);pU=X(jp,cB);jV=X(bA,cB);lC=X(fP,cB);lD=X(kT,cB);cB=X(ch,fS);ch=X(cm,X(dB,cI));cm=_j(ao,hK,cs);ea=X(dj,dd);pV=X(gx,fT);fU=X(d,hY);jW=X(cl,hY);h2=X(f3,jU);fV=X(d,jU);pW=_j(ao,mS,pB);pX=_j(ao,oL,pC);h3=X(d,h0);pY=X(av,pJ);fW=X(dK,X(cI,gP));cI=X(nE,pS);dK=X(aX,hk);aX=X(eK,hl);eK=_j(gp,cw,hl);cw=X(jM,fj);gp=X(dh,jV);hl=X(dd,jV);hk=X(fT,jV);pZ=X(fT,lC);p4=X(fT,lD);fT=X(aJ,X(jP,fS));aJ=X(hE,X(le,fS));fS=X(cE,ch);cE=X(db,ch);db=X(F,ch);ch=X(hN,fU);hE=X(ou,fU);p5=X(k_,fU);p6=X(kZ,jW);p7=X(fr,jW);h4=X(fp,jW);lE=X(df,h2);p9=X(dL,fV);p_=X(fb,fV);qa=X(hG,fV);qb=X(lp,h3);lF=X(ph,h3);qc=X(lq,h3);gR=X(ms,fW);gS=_j(bE,by,fW);by=_j(aO,hs,fW);hs=X(lp,X(ao,pP));aO=X(pM,cI);bE=X(av,cI);lG=X(bs,dK);eb=X(bx,fk);fk=X(av,X(gQ,lB));qd=X(hx,dI);hx=X(gy,dI);gy=X(dh,hl);dI=X(hM,hk);lH=_j(ao,lk,pZ);qe=_j(ao,jH,p4);h5=X(d,fS);h6=X(d,cE);qf=X(ga,cE);gT=X(cF,db);cF=X(dc,db);db=_j(ao,nu,ch);dc=X(n5,p9);qg=X(pQ,p_);lI=_j(ao,cR,lF);qh=X(d,by);jX=X(jT,by);by=X(d,X(bs,fW));fW=X(bX,bE);bX=X(da,eb);bs=X(lA,fk);qi=X(hz,ha);hz=X(hy,l9);hy=X(cT,gy);qj=X(gl,dI);qk=X(kO,dI);ql=X(ga,h5);qm=X(ga,h6);h7=X(aS,qf);lJ=X(ga,gT);lK=X(ga,cF);qn=X(pu,X(ao,hE));eX=X(dc,qg);qo=X(eJ,X(ao,qc));h8=X(qh,jX);h9=X(jJ,by);qp=X(dA,by);qq=X(lq,bz);dn=X(fK,bz);cO=X(eN,bz);qr=X(dL,bz);lL=X(fb,bz);qs=X(hG,bz);lM=X(hM,bz);qt=X(jK,bz);qu=X(k9,bz);h_=X(gP,bs);qv=X(cQ,hz);ia=X(kh,ez);dp=X(er,ez);ez=X(dU,hy);qw=X(gs,X(d5,dI));d5=X(aS,ql);qx=X(d,lJ);ib=X(aS,lK);ic=X(ly,eX);lN=X(aF,h8);ie=X(lG,h9);jY=X(aW,dn);eY=X(aP,cO);fX=X(dm,cO);ig=X(hZ,eB);qy=X(lI,eB);eB=X(hs,l_);qz=X(fV,lL);ih=_j(ao,oU,lL);qA=X(fV,qs);lO=X(dh,lM);ii=X(h0,lM);qB=X(hv,eC);hv=X(cf,eC);cf=X(aW,dp);eC=X(gN,dp);lP=X(fA,dp);bT=X(cI,dp);dp=X(jy,aK);lQ=X(kS,aK);qC=X(jM,aK);qD=X(la,aK);qE=X(lb,aK);ij=X(cH,aK);ik=X(jz,aK);qF=X(nN,aK);bU=X(eM,aK);dq=X(fG,aK);qG=X(gh,ez);il=X(gm,X(ao,qj));im=X(bw,X(ao,qk));in=X(d,d5);gU=X(d,lN);io=X(hL,jY);gV=X(hw,jY);ec=X(co,fX);qH=X(hX,qz);hX=X(fT,ih);lR=X(dh,ii);dh=X(fW,lP);eZ=X(f7,bT);fY=X(aF,bT);ip=X(lz,bT);gW=X(lc,bT);qI=X(qv,bT);fZ=X(ig,bT);qJ=_j(ao,pR,lQ);qK=X(gO,ik);qL=X(gO,qF);ed=X(d8,bU);f1=X(bO,bU);jZ=X(aP,bU);bU=X(br,dq);aP=X(aW,dq);aW=X(cm,qG);ee=X(eY,gU);iq=X(bT,io);bT=X(nM,gV);gX=X(eX,gV);eX=X(qn,qH);gY=X(pG,dh);lS=X(av,eZ);ir=X(jX,eZ);f2=X(lI,eZ);e8=X(ez,eZ);ez=X(ej,fY);gZ=X(i2,gW);qM=X(dC,qI);qN=X(eY,fZ);qO=X(aK,qL);e9=X(ed,f1);ef=X(bX,f1);is=X(bs,jZ);bs=X(cN,bU);cN=X(eK,aP);cP=X(kI,ee);qP=X(eB,ee);it=X(gX,eX);g0=X(fA,gY);qQ=X(cB,gY);iu=X(aF,f2);iv=X(av,e8);qR=X(aW,e8);e_=X(cO,ez);cO=X(d,e9);qS=X(qC,e9);iw=X(qD,e9);qT=X(qE,e9);e9=X(e8,cP);qU=X(gZ,cP);cP=X(fY,qP);ix=X(cN,g0);iy=X(aW,iv);iz=X(gW,e_);g1=X(oB,e_);qV=X(fB,e_);dr=X(eV,cO);eV=X(cw,cO);lT=X(dp,cO);j0=X(lQ,cO);qW=X(ef,qS);qX=X(ef,iw);qY=X(ef,qT);iA=X(aW,e9);aW=X(lc,qU);iB=X(eY,cP);iC=X(jT,cP);cP=X(eZ,X(eL,g0));eZ=X(jE,dr);qZ=X(jS,dr);q0=X(jm,dr);lU=_j(ao,ny,eV);lV=X(ef,eV);q1=_j(ao,pr,lT);q2=X(ef,lT);lW=X(ef,j0);ef=X(bG,qW);q3=X(av,aW);lX=X(eE,cP);g2=X(gZ,X(pk,iz));eg=X(f1,X(d_,dr));dr=X(ey,q0);d_=_j(ao,pc,lV);iD=X(lH,q1);iE=X(bG,q2);eh=X(lb,lW);q4=X(gS,q3);iF=X(dl,lX);lY=X(eW,lX);iG=X(av,g2);iH=X(co,d_);q5=X(qy,d_);iI=X(iy,iD);lZ=_j(ao,lf,iE);iJ=X(ee,q4);ee=X(cC,lY);iK=X(jZ,iG);l0=X(f2,q5);iL=X(dr,X(lU,d_));iM=X(co,lZ);co=X(ie,l0);fa=X(iH,l0);iN=X(bG,iL);q6=X(qp,iM);ei=X(j,X(z,X(eD,X(eo,ef))));eD=X(aO,X(iF,ee));eo=X(e8,fa);iO=X(lU,fa);fa=X(eq,iN);l1=X(es,q6);l2=X(go,ei);go=X(eI,ei);eI=X(dM,ei);ei=X(pX,eD);dM=X(av,iO);q7=X(fx,fa);iP=X(ex,fa);fa=X(eh,l2);q8=X(eh,go);q9=_j(ao,bp,eI);q_=X(eh,eI);eh=X(fA,ei);iQ=X(eS,X(ao,l2));iR=X(kJ,X(ao,go));ra=_j(ao,om,q_);iS=X(ao,X(mX,fa));iT=X(hr,X(ao,q8));g3=_i(ed,eM,S);ed=X(_I(X(h0,fX),eN),S);g4=E(_I(bV,cg),S);g5=E(A(X(a5,eW),bN),S);g6=_i(d1,hB,S);g7=X(_I(X(gO,eg),eF),S);g8=E(_I(dj,eG),S);g9=E(A(X(bt,dC),da),S);dC=X(_I(d8,eM),S);d8=_i(aN,eN,S);aN=E(_I(X(dT,be),aV),S);dT=E(A(X(dS,X(i,cS)),dV),S);dS=_i(X(dR,X(i,be)),dW,S);dR=X(_I(X(dQ,cS),dX),S);dQ=E(_I(bR,cJ),S);bR=_h(X(au,bQ),fz,S);cS=X(_I(X(fN,eb),cK),S);eb=X(G(X(ea,gh),cj),S);be=E(A(eg,eF),S);eg=E(_I(X(d1,fV),hB),S);d1=X(_I(a5,bN),S);a5=_i(X(bV,fU),cg,S);bV=E(A(ec,cJ),S);cg=_h(X(aG,cO),fz,S);bN=X(_I(bx,cK),S);bx=X(H(bc,cj),S);bc=E(A(X(mt,f4),dX),S);dX=E(_I(X(mr,l3),dW),S);dW=X(_I(X(mu,X(i,f4)),dV),S);dV=_i(X(dP,X(i,l3)),aV,S);aV=E(A(X(cG,cU),eG),S);cG=E(_I(X(au,cb),da),S);au=X(G(bQ,fz),S);bQ=_i(bW,cJ,S);bW=E(A(d9,gA),S);d9=_f(dk,gz,S);cU=_i(bq,fK,S);dP=X(G(br,fG),S);br=_h(bM,cj,S);bM=E(_I(_j(bl,f7,iU),cK),S);bl=X(G(aG,fz),S);aG=X(_I(X(h3,ec),cJ),S);ec=E(_I(X(cl,bs),gA),S);cl=_f(X(dk,cf),gz,S);dk=_i(X(bq,dn),fK,S);bq=X(H(bU,fG),S);bU=_f(X(dj,i2),cj,S);dj=E(_I(bt,cK),S);bt=X(_I(cb,da),S);cb=_i(aH,eG,S);aH=_h(kQ,fG,S);cK=E(_I(gk,fK),S);cj=X(H(kR,gz),S);cJ=X(_I(aY,gA),S);aY=E(A(dm,eN),S);dm=E(_I(bO,eM),S);bO=X(_I(bX,da),S);bX=_i(ea,eG,S);ea=_f(X(kQ,dq),fG,S);dq=E(_I(X(gk,dn),fK),S);dn=X(H(X(kR,cf),gz),S);cf=_i(X(jW,bs),gA,S);bs=E(_I(fX,eN),S);fX=E(A(f1,eM),S);f1=_a(_f(bj,kC,aD),_f(nT,g2,eT),_i(eU,aj,ak),X(_I(ox,di),al),g3);eT=_a(_h(ln,l0,nx),_i(bi,eq,az),X(_I(qW,aj),ak),X(_I(iL,aI),al),cS);iL=_a(E(A(bj,X(ap,kC)),aD),E(_I(iK,nT),X(an,op)),X(_I(cw,aj),ak),_i(X(e_,g2),di,al),dC);g2=_a(_f(ln,co,oq),X(G(bi,X(ap,eq)),az),X(_I(X(bG,lV),aj),ak),X(_I(iH,aI),al),bN);iH=_a(X(H(ct,dJ),aB),X(G(X(am,kn),io),X(bY,bf)),E(_I(hq,aj),ak),E(_I(_j(as,bC,iq),eL),al),g6);io=_a(_h(hJ,g0,X(eE,cq)),_f(bL,bZ,aC),E(_I(pj,aj),ak),_h(pG,as,al),d1);g0=_a(_h(j8,ce,hp),_i(h7,X(ek,X(i5,fd)),X(ce,iW)),E(_I(X(hA,jq),aj),ak),E(_I(X(ce,f6),hA),a6),dS);ce=_a(_f(X(aS,qx),X(mf,X(i8,l4)),X(kz,j3)),X(G(kd,kz),i0),E(_I(hP,aj),ak),_h(_j(ao,kz,hP),gw,a6),dW);hP=_a(_h(cZ,cc,aR),_i(X(am,bD),X(kg,gF),X(bY,kw)),_i(bd,aj,ak),E(_I(hO,fH),al),g4);gF=_a(X(_I(X(av,kt),cN),X(fq,cq)),X(_I(c5,kv),aZ),X(_I(X(dO,bk),aj),ak),E(_I(pE,dY),al),be);cN=_a(X(H(iY,d3),ho),X(_I(in,X(mc,X(i4,fd))),X(d3,l8)),_i(X(hF,d4),aj,ak),E(_I(X(d3,ff),hF),a6),aN);d3=_a(X(H(X(d,ib),X(hn,X(i6,l4))),X(gE,j9)),E(_I(iX,gE),fl),X(_I(X(du,jA),aj),ak),E(_I(X(gE,fQ),du),a6),bc);gE=_a(_i(c2,dz,a4),E(A(X(d,ko),gZ),X(j,dE)),E(A(bA,aj),ak),X(H(lc,bJ),al),g8);gZ=_a(X(_I(X(aF,jr),f2),eA),E(_I(cY,X(j,cR)),aU),E(A(ii,aj),ak),X(_I(X(cR,lR),dU),al),bV);ii=_a(X(H(bh,X(ki,km)),aB),X(_I(X(d6,fY),X(ej,am)),X(kf,X(a_,km))),E(A(gl,aj),ak),_f(d6,kf,al),dQ);d6=_a(_f(X(il,lS),X(gB,aA),X(gm,j1)),_f(bb,gm,aC),E(A(qj,aj),ak),E(_I(il,ki),al),aV);il=_a(E(A(bh,cD),aB),_h(nU,X(kl,fZ),X(j,aM)),_f(ph,aj,ak),X(G(ig,bJ),al),ed);ig=_a(X(H(gH,iv),X(cT,aQ)),X(_I(bb,dF),aC),_h(hl,aj,ak),X(_I(hy,dU),al),eb);iv=_a(_f(bh,f_,aB),_f(qN,nU,bI),_h(pg,aj,ak),X(G(hZ,bJ),al),d8);hZ=_a(X(G(gH,e9),X(aQ,f9)),X(H(bb,nr),aC),_h(X(oy,dd),aj,ak),X(_I(X(gh,eo),dU),al),bx);gH=_a(X(G(cA,ku),aD),E(A(X(mK,am),X(aX,aP)),X(d2,b_)),X(G(dO,aj),ak),E(A(nO,dY),al),g7);dO=_a(E(_I(mY,nM),X(ca,kx)),E(A(cx,fp),az),X(H(X(bd,hY),aj),ak),E(A(h4,fH),al),a5);bd=_a(_f(kc,cL,fn),E(_I(ib,X(f8,X(fg,fd))),X(cL,j7)),X(G(X(du,jB),aj),ak),E(A(X(cL,fR),du),a6),dR);ib=_a(E(A(d5,X(mg,X(bm,X(fd,in)))),X(kB,ka)),_i(j_,kB,iZ),X(H(X(hF,jN),aj),ak),E(A(X(kB,lr),hF),a6),dV);in=_a(E(_I(cu,bo),a4),X(G(X(d,hJ),X(kh,er)),X(b_,cM)),_f(a7,aj,ak),_f(X(bE,ia),as,al),g5);hJ=_a(_h(m_,gV,X(ca,jt)),_i(ay,gn,aU),_f(X(hq,jU),aj,ak),E(A(X(n5,lE),eL),al),eg);gV=_a(X(_I(j4,ky),i1),_i(X(aS,lJ),X(md,X(ew,fd)),X(ky,j5)),_f(eu,aj,ak),_f(_j(ao,ky,eu),gw,a6),dT);eu=_a(_f(X(aS,qm),X(me,X(i7,X(fd,h7))),X(kA,ke)),E(A(kb,kA),i3),_f(X(hA,jO),aj,ak),E(A(X(kA,ls),hA),a6),dX);h7=_a(X(G(cX,hH),aR),_f(X(d,ep),X(fB,g1),mV),X(G(fL,aj),ak),_i(nS,di,al),g9);hH=_a(E(_I(el,dM),X(aQ,jm)),E(A(dH,kr),aZ),X(G(qS,aj),ak),X(_I(dr,aI),al),cg);dr=_a(X(_I(bj,mX),aD),X(_I(X(fk,iS),X(bu,am)),X(ba,fh)),X(H(fa,aj),ak),E(_I(iS,mJ),al),bR);\
iS=_a(_i(X(l1,iQ),X(aA,fN),X(eS,j2)),_h(bi,eS,az),X(H(l2,aj),ak),E(A(iQ,hd),al),cG);iQ=_a(E(A(bj,mU),aD),E(A(iK,mL),op),_i(jM,aj,ak),X(_I(pk,aI),al),au);iK=_a(E(A(ep,co),X(ap,kD)),X(G(bi,pc),az),X(_I(lV,aj),ak),X(_I(d_,di),al),bt);co=_a(_f(bj,ds,aD),E(_I(mL,iG),nv),X(_I(qC,aj),ak),_i(X(ox,fj),aI,al),bl);iG=_a(_f(ep,X(iu,q5),kD),_i(bi,X(an,eq),az),X(_I(ef,aj),ak),X(_I(iN,di),al),bO);iN=_a(X(_I(ct,X(at,bf)),aB),X(H(hL,k8),X(at,hh)),E(A(qr,aj),ak),_h(X(fe,hX),as,al),cU);hL=_a(E(_I(kH,X(lP,gY)),X(at,n4)),E(A(bL,X(at,eE)),aC),E(A(X(nP,eW),aj),ak),E(A(X(pW,ix),eL),al),cj);gY=_a(_i(ct,bf,aB),E(A(k8,fe),hh),E(A(dL,aj),ak),_h(iq,as,al),dk);iq=_a(_i(kH,qQ,n4),E(_I(bL,eE),aC),E(_I(X(eW,h1),aj),ak),E(A(cP,eL),al),dn);cP=_a(_f(cZ,X(at,kw),aR),E(_I(X(kg,j6),os),X(at,mT)),X(_I(hN,aj),ak),E(_I(X(nK,gQ),dY),al),bW);hN=_a(_h(kt,eK,X(at,nz)),_i(c5,mS,aZ),_i(pB,aj,ak),E(_I(pW,fH),al),aH);eK=_a(_h(cZ,kw,aR),X(_I(os,nK),mT),_i(ot,aj,ak),E(_I(X(bF,hO),dY),al),ec);hO=_a(X(G(kt,X(qQ,ix)),nz),X(_I(c5,fq),aZ),_i(X(gO,ij),aj,ak),E(A(X(pE,ey),fH),al),ea);ix=_a(X(_I(c2,X(ap,mQ)),a4),X(H(qU,nV),X(ap,dE)),E(A(oy,aj),ak),_i(iz,dU,al),br);iz=_a(E(_I(jr,X(eY,f2)),X(ap,ns)),E(A(cY,X(ap,cR)),aU),E(A(X(lF,bz),aj),ak),X(H(qy,bJ),al),aY);f2=_a(X(H(c2,mQ),a4),_i(nV,X(e,gW),dE),E(A(jV,aj),ak),_i(X(dz,gp),dU,al),bU);gW=_a(_h(jr,iu,ns),_f(cY,cR,aU),E(_I(lF,aj),ak),X(H(lI,bJ),al),bs);iu=_a(E(_I(bh,X(a_,bI)),aB),_i(qN,kl,nq),_f(hM,aj,ak),X(_I(X(fZ,e_),dU),al),bQ);e_=_a(E(_I(ko,e9),X(aQ,nr)),_i(bb,f9,aC),_h(hk,aj,ak),X(H(eo,bJ),al),cb);eo=_a(_h(bh,X(j,cD),aB),X(_I(kl,fZ),aM),_h(lM,aj,ak),_i(X(cD,lO),dU,al),aG);fZ=_a(E(A(ko,e8),X(aQ,dF)),X(G(bb,cT),aC),_h(X(bA,hV),aj,ak),X(G(qG,bJ),al),bX);e8=_a(X(H(cA,mR),aD),X(H(aX,kq),X(at,nt)),X(H(cH,aj),ak),E(A(oA,fH),al),dP);aX=_a(X(_I(kM,X(my,j6)),X(at,nc)),E(_I(cx,nu),az),X(G(ch,aj),ak),E(A(db,dY),al),cJ);ch=_a(X(G(cA,d2),aD),E(A(kq,nJ),nt),X(H(ij,aj),ak),E(_I(X(nO,fj),fH),al),bq);ij=_a(E(A(kM,X(ly,bT)),nc),E(A(cx,kx),az),X(H(X(ot,fU),aj),ak),E(A(X(bG,h4),dY),al),cf);h4=_a(_h(cu,X(at,cM),a4),X(_I(ia,mP),X(at,n3)),_h(nP,aj,ak),E(_I(X(nL,cI),eL),al),d9);ia=_a(_h(kN,hw,X(at,nm)),X(G(ay,X(at,jt)),aU),_h(X(fV,qr),aj,ak),_f(X(db,bT),as,al),cK);bT=_a(_f(cu,cM,a4),E(_I(mP,nL),n3),_f(h1,aj,ak),E(_I(X(cM,lY),eL),al),cl);h1=_a(X(G(kN,ly),nm),X(H(ay,jt),aU),_h(p9,aj,ak),_f(dc,as,al),dq);dc=_a(_i(cX,mW,aR),_h(X(ie,g1),fB,X(ap,nw)),X(G(nR,aj),ak),_i(oB,aI,al),bM);ie=_a(E(A(em,X(jZ,dM)),X(ap,nb)),_f(dH,ny,aZ),X(G(eV,aj),ak),X(_I(lU,di),al),dm);dM=_a(X(G(cX,jh),aR),E(A(fB,g1),nw),X(G(X(bF,fL),aj),ak),_i(X(bF,nS),aI,al),dj);g1=_a(E(_I(em,iO),nb),E(A(dH,jm),aZ),X(H(X(eU,cO),aj),ak),_i(q0,di,al),fX);iO=_a(E(_I(bj,hS),aD),X(G(pK,is),X(ba,fs)),X(_I(jy,aj),ak),X(G(pp,dZ),am),g3);hS=_a(X(H(jJ,h9),X(bg,lg)),X(H(bi,ex),az),_i(qX,aj,ak),X(G(X(bG,iP),eO),am),cS);h9=_a(_h(bj,gG,aD),X(_I(h_,pK),X(ba,jR)),_i(dp,aj,ak),X(G(X(lA,i2),dZ),am),dC);dp=_a(X(G(jJ,lG),X(bg,pq)),X(_I(bi,lf),az),_i(iE,aj,ak),X(H(lZ,eO),am),bN);iE=_a(_i(ct,gI,aB),_h(oG,lz,X(bY,kW)),E(A(f3,aj),ak),_f(_j(df,bC,ip),fD,am),g6);gI=_a(X(G(X(d,jQ),fA),X(cq,dl)),E(_I(bL,nY),aC),E(A(X(jo,jL),aj),ak),E(_I(dh,df),am),d1);dh=_a(E(A(j8,lu),hp),E(A(cE,X(i5,X(mh,dB))),X(lu,iW)),E(A(X(i9,jq),aj),ak),_f(X(f6,lu),i9,aS),dS);cE=_a(X(G(X(d,gT),X(i8,X(gi,jn))),X(j3,gK)),X(_I(kd,gK),i0),E(A(oC,aj),ak),E(_I(X(oC,X(ao,gK)),dv),aS),dW);gK=_a(E(A(cZ,fm),aR),E(_I(hQ,pA),X(bY,li)),X(_I(jw,aj),ak),_f(oN,fI,am),g4);hQ=_a(E(A(X(av,bB),eh),hU),X(G(c5,oM),aZ),_i(X(ey,qK),aj,ak),_f(pF,eP,am),be);hU=_a(_i(iY,d7,ho),E(_I(fS,X(i4,X(he,dB))),X(d7,l8)),X(_I(X(jb,d4),aj),ak),_f(X(ff,d7),jb,aS),aN);d7=_a(_h(X(d,cF),X(i6,X(mi,jn)),X(gL,j9)),_f(iX,gL,fl),_i(X(hC,jA),aj,ak),_f(X(fQ,gL),hC,aS),bc);gL=_a(X(H(c2,kV),a4),X(H(X(d,jg),gS),X(ba,cn)),E(_I(fP,aj),ak),X(_I(iJ,aT),am),g8);fP=_a(E(_I(h8,jX),X(bg,jD)),_f(cY,fi,aU),E(_I(X(h0,qt),aj),ak),X(G(X(jD,lR),fC),am),bV);h8=_a(_i(bh,n2,aB),_f(X(c_,fY),oI,X(a_,c1)),E(_I(kO,aj),ak),E(A(c_,mm),am),dQ);fY=_a(X(_I(X(im,lS),X(gB,iV)),X(j1,bw)),E(_I(bb,bw),aC),E(_I(qk,aj),ak),_h(im,mD,am),aV);im=_a(_h(bh,gd,aB),X(H(gU,iB),fO),_h(X(aL,jK),aj,ak),_i(eB,aT,am),ed);eB=_a(_h(gD,iy,X(aQ,hK)),X(G(bb,js),aC),_f(X(dd,lC),aj,ak),X(G(X(hK,gy),fC),am),eb);iy=_a(E(_I(bh,pP),aB),X(G(iC,gU),X(j,lx)),_f(lp,aj,ak),_i(hs,aT,am),d8);gU=_a(_f(gD,iA,X(aQ,lk)),_i(bb,nW,aC),_f(X(oz,dd),aj,ak),X(H(X(lH,gh),fC),am),bx);gD=_a(X(_I(cA,gM),aD),X(_I(X(fG,dD),eH),X(b_,ar)),X(H(f5,aj),ak),_h(hT,eP,am),g7);gM=_a(_i(hW,it,X(ca,lj)),_h(cx,fr,az),X(G(X(jw,hY),aj),ak),_h(p7,fI,am),a5);hW=_a(E(_I(kc,ck),fn),X(_I(cF,X(fg,X(gc,dB))),X(ck,j7)),X(H(X(hC,jB),aj),ak),_h(X(fR,ck),hC,aS),dR);cF=_a(X(H(h5,X(bm,X(gb,jn))),X(lw,ka)),X(H(j_,lw),iZ),X(G(X(jb,jN),aj),ak),_h(X(lr,lw),jb,aS),dV);h5=_a(_f(cu,nZ,a4),_h(jQ,gN,X(b_,cC)),_h(jo,aj,ak),E(A(X(bE,eC),df),am),g5);gN=_a(X(G(X(d,oG),gX),X(ca,kX)),X(H(ay,bH),aU),_h(h2,aj,ak),_h(X(pQ,lE),fD,am),eg);h2=_a(X(G(j4,lh),i1),E(A(gT,X(ew,X(hc,dB))),X(lh,j5)),_h(oE,aj,ak),E(A(X(oE,X(ao,lh)),dv),aS),dT);gT=_a(X(G(h6,X(i7,X(ge,jn))),X(lv,ke)),_h(kb,lv,i3),_h(X(i9,jO),aj,ak),_h(X(ls,lv),i9,aS),dX);h6=_a(X(_I(cX,hR),aR),X(G(X(d,jv),gR),oJ),X(H(kF,aj),ak),X(H(po,dZ),am),g9);hR=_a(X(_I(pJ,iI),X(aQ,jS)),_h(dH,cW,aZ),X(H(iw,aj),ak),X(G(X(ey,qZ),eO),am),cg);iw=_a(X(G(bj,hr),aD),_f(X(fk,iT),oH,_j(mA,ba,jl)),X(G(q8,aj),ak),_h(iT,X(an,mF),am),bR);iT=_a(_h(X(l1,iR),X(fN,iV),X(j2,kJ)),E(A(bi,kJ),az),X(G(go,aj),ak),_f(iR,mF,am),cG);iR=_a(_h(bj,jR,aD),_i(h_,gP,pN),X(_I(la,aj),ak),X(H(lA,eO),am),au);h_=_a(_i(jv,lG,X(bg,lf)),X(_I(bi,pq),az),_i(q2,aj,ak),X(H(iM,dZ),am),bt);iM=_a(E(_I(bj,fs),aD),X(_I(gP,is),X(aw,pN)),_i(qD,aj,ak),X(H(X(pp,fj),eO),am),bl);is=_a(X(G(jv,by),X(bg,ex)),X(H(bi,lg),az),_i(X(bG,qX),aj,ak),X(G(iP,dZ),am),bO);iP=_a(X(_I(ct,oU),aB),_i(X(lz,jY),jP,X(ax,n0)),E(_I(lL,aj),ak),E(A(ih,df),am),cU);ih=_a(E(A(pL,lP),X(ax,oS)),E(A(bL,X(ax,dl)),aC),E(_I(X(nQ,eW),aj),ak),_h(eD,fD,am),cj);eD=_a(X(H(ct,kW),aB),X(G(jP,fT),n0),E(_I(fb,aj),ak),E(_I(ip,df),am),dk);ip=_a(E(_I(pL,cB),oS),_f(bL,dl,aC),E(A(X(eW,pT),aj),ak),_h(iF,fD,am),dn);iF=_a(_f(cZ,X(ax,li),aR),_f(X(pA,lB),le,X(ax,oO)),_i(ou,aj,ak),_f(X(gQ,aJ),eP,am),bW);gQ=_a(_f(bB,X(aP,eh),X(ax,pt)),_i(c5,oL,aZ),X(_I(pC,aj),ak),_f(pX,fI,am),aH);eh=_a(E(A(cZ,li),aR),_h(le,aJ,oO),X(_I(ov,aj),ak),_f(X(bF,oN),eP,am),ec);aJ=_a(_h(bB,X(cB,ei),pt),X(G(c5,ft),aZ),X(_I(qK,aj),ak),_h(X(pF,ey),fI,am),ea);ei=_a(X(G(c2,X(aw,cn)),a4),_h(X(aW,iJ),kI,X(aw,oR)),E(_I(oz,aj),ak),X(G(q4,fC),am),br);iJ=_a(X(_I(lN,X(jX,eY)),X(aw,nX)),_h(cY,X(aw,jD),aU),E(_I(qb,aj),ak),X(_I(X(l_,ir),aT),am),aY);eY=_a(_i(c2,cn,a4),_h(kI,gS,oR),E(_I(lC,aj),ak),X(H(X(kV,gp),fC),am),bU);gS=_a(_i(lN,qh,nX),E(_I(cY,jD),aU),E(A(X(qb,bz),aj),ak),X(_I(ir,aT),am),bs);ir=_a(_f(bh,X(aw,fM),aB),E(A(iC,jT),lx),_h(jK,aj,ak),X(H(qP,fC),am),bQ);iC=_a(X(_I(jg,iA),X(aQ,nW)),X(H(bb,lk),aC),_f(pZ,aj,ak),X(_I(lH,aT),am),cb);iA=_a(E(A(bh,fM),aB),E(_I(jT,iB),oQ),_f(qt,aj,ak),X(H(X(gd,lO),fC),am),aG);iB=_a(_i(jg,qR,X(aQ,js)),X(_I(bb,hK),aC),_f(cs,aj,ak),_i(cm,aT,am),bX);cm=_a(X(H(cA,bK),aD),_i(X(eH,aP),ld,X(ax,ps)),X(G(jz,aj),ak),_h(pO,fI,am),dP);aP=_a(_i(pI,X(lB,it),X(ax,oP)),E(_I(cx,pu),az),X(H(hE,aj),ak),_h(qn,eP,am),cJ);it=_a(X(_I(cA,ar),aD),X(G(ld,X(pl,pO)),ps),X(G(ik,aj),ak),_f(X(hT,fj),fI,am),bq);ik=_a(X(_I(pI,X(ic,eX)),oP),_h(cx,lj,az),X(G(X(ov,fU),aj),ak),_h(X(bG,p7),eP,am),cf);eX=_a(_h(cu,X(ax,cC),a4),X(G(eC,lt),X(ax,oT)),_f(nQ,aj,ak),_f(aO,fD,am),d9);eC=_a(_f(pm,X(jY,gX),X(ax,n1)),X(G(ay,oV),aU),_f(qz,aj,ak),E(_I(qH,df),am),cK);gX=_a(E(_I(cu,cC),a4),X(H(lt,pM),oT),_h(pT,aj,ak),_f(ee,fD,am),cl);ee=_a(_h(pm,ic,n1),_i(ay,kX,aU),_f(p_,aj,ak),E(A(qg,df),am),dq);ic=_a(X(H(cX,X(aw,jC)),aR),X(H(X(ms,dK),pe),X(aw,pn)),X(H(X(aL,kF),aj),ak),X(G(X(gR,qV),eO),am),bM);dK=_a(_i(pY,X(jZ,iI),X(aw,oK)),E(_I(dH,pr),aZ),X(H(lT,aj),ak),X(H(q1,dZ),am),dm);iI=_a(X(_I(cX,jC),aR),X(H(pe,gR),pn),X(H(X(bF,kF),aj),ak),X(H(X(bF,po),eO),am),dj);gR=_a(X(_I(pY,X(qR,iD)),oK),_h(dH,jS,aZ),X(G(X(jy,cO),aj),ak),X(H(qZ,dZ),am),fX);iD=_a(E(_I(bj,od),aD),X(_I(g_,mO),k2),_i(kS,aj,ak),E(A(o0,d0),al),g3);g3=_a(X(H(jI,dA),X(an,k3)),X(H(bi,fx),az),X(_I(qY,aj),ak),E(A(X(bG,q7),eQ),al),cS);cS=_a(_h(bj,pR,aD),_i(qi,g_,ll),X(_I(lQ,aj),ak),E(_I(qJ,d0),al),dC);dC=_a(X(_I(jI,pf),py),X(_I(bi,X(bg,lm)),az),X(_I(X(bG,lW),aj),ak),E(A(X(qp,lZ),eQ),al),bN);bN=_a(_i(ct,oh,aB),E(_I(ne,kn),X(bY,bP)),E(_I(nk,aj),ak),_i(_j(dN,bC,o6),fF,al),g6);g6=_a(X(H(nI,X(av,jj)),X(cq,jG)),E(_I(bL,gq),aC),E(_I(X(jp,jL),aj),ak),X(G(X(fW,hv),dN),al),d1);d1=_a(E(A(j8,kK),hp),E(_I(qf,X(i5,X(hg,en))),X(kK,iW)),E(_I(X(i_,jq),aj),ak),_i(X(kK,f6),i_,a6),dS);dS=_a(X(H(qx,X(i8,X(fo,dt))),X(k5,j3)),X(_I(kd,k5),i0),E(_I(oD,aj),ak),X(G(X(oD,X(ao,k5)),ht),a6),dW);dW=_a(E(A(cZ,kY),aR),_f(nd,bD,X(bY,ju)),_i(jx,aj,ak),_i(oW,fJ,al),g4);g4=_a(E(A(nH,X(av,kk)),X(cq,k1)),X(G(c5,fw),aZ),X(_I(X(kE,bk),aj),ak),_i(pD,eR,al),be);be=_a(_i(iY,aE,ho),E(A(X(ga,fS),X(i4,X(hf,en))),X(no,iW)),_i(X(jc,d4),aj,ak),_i(X(ff,aE),jc,a6),aN);aN=_a(_f(X(d,lK),X(i6,X(mk,dt)),X(k6,j9)),_f(iX,k6,fl),X(_I(X(hD,jA),aj),ak),_i(X(k6,fQ),hD,a6),bc);bc=_a(X(H(c2,gv),a4),_i(X(d,jf),ks,X(ba,fu)),E(A(kT,aj),ak),_f(X(qd,aW),dg,al),g8);g8=_a(_f(hb,nj,X(bg,eJ)),_f(cY,gu,aU),E(A(X(h0,qu),aj),ak),E(A(X(eJ,lR),fE),al),bV);bV=_a(_i(bh,np,aB),E(_I(ej,X(bn,ez)),X(a_,gg)),E(A(kP,aj),ak),X(H(bn,mn),al),dQ);dQ=_a(X(H(mM,X(qw,X(mM,lS))),X(gs,j1)),E(_I(bb,gs),aC),E(A(X(kP,dI),aj),ak),_i(qw,mE,al),aV);aV=_a(_h(bh,de,aB),_i(cQ,mN,X(a_,dw)),_f(lq,aj,ak),_h(X(ma,qM),dg,al),ed);ed=_a(_h(jk,nh,X(aQ,cr)),X(G(bb,gr),aC),_h(X(dd,lD),aj,ak),E(A(X(cr,gy),fE),al),eb);eb=_a(E(_I(bh,on),aB),X(H(qv,cQ),X(a_,hm)),_h(qq,aj,ak),_h(qM,dg,al),d8);d8=_a(E(_I(jk,hx),X(aQ,jH)),_i(bb,pb,aC),_h(X(dd,pV),aj,ak),E(A(X(qe,gh),fE),al),bx);bx=_a(X(_I(cA,fy),aD),X(G(nf,mK),X(b_,k0)),X(G(kE,aj),ak),X(_I(n9,eR),al),g7);g7=_a(_i(nF,gC,X(ca,cV)),_h(cx,kZ,az),X(H(X(jx,hY),aj),ak),X(_I(p6,fJ),al),a5);a5=_a(E(_I(kc,gJ),fn),_i(lK,X(fg,X(hj,en)),X(gJ,j7)),X(G(X(hD,jB),aj),ak),X(_I(X(gJ,fR),hD),a6),dR);dR=_a(X(G(ql,X(bm,X(gj,dt))),X(k7,ka)),X(H(j_,k7),iZ),X(H(X(jc,jN),aj),ak),X(_I(X(k7,lr),jc),a6),dV);dV=_a(_f(cu,c4,a4),E(_I(ng,kj),X(b_,jF)),_f(jp,aj,ak),X(H(X(bE,qB),dN),al),g5);g5=_a(X(H(nG,dG),X(ca,fv)),X(H(ay,oj),aU),_f(X(nk,jU),aj,ak),X(_I(X(pz,lE),fF),al),eg);eg=_a(X(G(j4,k4),i1),E(_I(lJ,X(ew,X(mj,en))),X(k4,j5)),_f(oF,aj,ak),X(H(X(oF,X(ao,k4)),ht),a6),dT);\
dT=_a(X(H(qm,X(i7,X(ml,dt))),X(kL,ke)),_h(kb,kL,i3),_f(X(i_,jO),aj,ak),X(_I(X(kL,ls),i_),a6),dX);dX=_a(X(_I(cX,of),aR),X(_I(X(d,hI),gf),oe),X(G(kG,aj),ak),E(_I(o3,d0),al),g9);g9=_a(X(G(cd,ni),X(aQ,jE)),_h(dH,gt,aZ),X(G(qT,aj),ak),E(A(X(ey,eZ),eQ),al),cg);cg=_a(X(G(bj,om),aD),E(_I(bu,X(bu,X(fk,ra))),X(ba,et)),X(H(q_,aj),ak),_i(ra,X(an,mG),al),bR);bR=_a(_f(nA,X(l1,X(nA,q9)),X(j2,bp)),E(A(bi,bp),az),X(H(eI,aj),ak),X(_I(q9,mG),al),cG);cG=_a(_h(bj,X(ba,ll),aD),X(_I(qi,fc),px),_i(lb,aj,ak),E(A(X(i2,qJ),eQ),al),au);au=_a(_i(hI,es,lm),X(_I(bi,X(bg,py)),az),X(_I(lW,aj),ak),E(A(q6,d0),al),bt);bt=_a(E(_I(bj,bS),aD),X(G(fc,mO),X(an,k2)),X(_I(qE,aj),ak),E(_I(X(o0,fj),eQ),al),bl);bl=_a(X(_I(hI,dA),k3),X(H(bi,X(an,fx)),az),X(_I(X(bG,qY),aj),ak),E(A(q7,d0),al),bO);bO=_a(X(_I(ct,X(aq,bP)),aB),X(_I(X(mp,mb),mI),X(aq,o5)),E(A(qs,aj),ak),X(H(X(nC,hX),dN),al),cU);cU=_a(_h(jj,hv,X(aq,ol)),E(A(bL,pa),aC),E(A(pH,aj),ak),_i(_j(ao,pa,pH),fF,al),cj);cj=_a(X(H(ct,bP),aB),X(H(nC,mI),o5),E(A(hG,aj),ak),X(G(o6,dN),al),dk);dk=_a(_f(X(T,nI),jj,ol),_f(bL,jG,aC),E(_I(X(eW,pU),aj),ak),X(_I(X(jG,lX),fF),al),dn);dn=_a(_f(cZ,n6,aR),_h(X(mo,l6),mH,X(aq,oX)),X(_I(k_,aj),ak),X(_I(pv,eR),al),bW);bW=_a(E(_I(kk,X(mx,l7)),X(aq,oc)),_i(c5,oZ,aZ),_i(qO,aj,ak),X(_I(_j(ao,oZ,qO),fJ),al),aH);aH=_a(E(A(cZ,ju),aR),E(A(nB,mH),oX),_i(ow,aj,ak),_i(X(bF,oW),eR,al),ec);ec=_a(E(_I(X(T,nH),kk),oc),X(G(c5,k1),aZ),_i(qL,aj,ak),X(_I(X(pD,ey),fJ),al),ea);ea=_a(X(G(c2,X(aA,fu)),a4),_f(qd,nl,X(aA,oo)),E(A(pV,aj),ak),E(_I(X(ks,q3),fE),al),br);br=_a(X(G(ji,_j(mC,ji,l9)),X(aA,nn)),_h(cY,X(aA,eJ),aU),E(A(X(h3,qq),aj),ak),_f(X(qo,ma),dg,al),aY);aY=_a(_i(c2,fu,a4),E(A(nl,ks),oo),E(A(lD,aj),ak),E(_I(X(gv,gp),fE),al),bU);bU=_a(X(H(ji,nj),nn),E(_I(cY,eJ),aU),E(_I(qc,aj),ak),_f(qo,dg,al),bs);bs=_a(_f(bh,hm,aB),E(_I(hz,jd),X(a_,on)),_f(k9,aj,ak),E(A(qI,fE),al),bQ);bQ=_a(X(G(jf,hx),X(aQ,pb)),X(H(bb,jH),aC),_h(p4,aj,ak),_f(qe,dg,al),cb);cb=_a(E(A(bh,dw),aB),_f(jd,mN,X(a_,de)),_h(qu,aj,ak),E(_I(X(de,lO),fE),al),aG);aG=_a(_i(jf,nh,X(aQ,gr)),X(_I(bb,cr),aC),_h(gx,aj,ak),_h(_j(ao,cr,gx),dg,al),bX);bX=_a(X(H(cA,X(aq,k0)),aD),X(_I(X(mq,l7),ja),X(aq,n_)),X(H(nN,aj),ak),_i(X(nD,pl),fJ,al),dP);dP=_a(X(H(mZ,X(mv,l6)),X(aq,oY)),E(_I(cx,n7),az),X(G(p5,aj),ak),_i(_j(ao,n7,p5),eR,al),cJ);cJ=_a(X(_I(cA,k0),aD),X(H(nD,ja),n_),X(H(qF,aj),ak),_i(X(n9,fj),fJ,al),bq);bq=_a(X(G(X(T,nF),mZ),oY),_h(cx,cV,az),X(H(X(ow,fU),aj),ak),X(_I(X(bG,p6),eR),al),cf);cf=_a(_h(cu,o_,a4),X(H(qB,je),X(aq,ok)),_h(kU,aj,ak),X(_I(pS,fF),al),d9);d9=_a(E(_I(na,X(mw,mb)),X(aq,o9)),X(G(ay,oi),aU),_h(qA,aj,ak),X(G(X(o7,qA),dN),al),cK);cK=_a(E(_I(cu,jF),a4),_i(nE,je,ok),_f(pU,aj,ak),_i(X(jF,lY),fF,al),cl);cl=_a(E(_I(X(T,nG),na),o9),_i(ay,fv,aU),_h(qa,aj,ak),X(H(X(pz,qa),dN),al),dq);dq=_a(X(H(cX,X(aA,a9)),aR),X(G(X(mz,l5),pd),X(aA,o2)),X(G(X(aL,kG),aj),ak),E(_I(X(gf,qV),eQ),al),bM);bM=_a(X(H(hu,X(mB,ha)),X(aA,og)),E(_I(dH,o4),aZ),X(G(j0,aj),ak),E(A(_j(ao,o4,j0),d0),al),dm);dm=_a(X(_I(cX,a9),aR),_i(pd,gf,o2),X(G(X(bF,kG),aj),ak),E(_I(X(bF,o3),eQ),al),dj);dj=_a(X(G(hu,ni),og),_h(dH,jE,aZ),X(H(X(aK,j0),aj),ak),E(_I(eZ,d0),al),fX);ob(0,0)=f1;ob(0,1)=eT;ob(0,2)=iL;ob(0,3)=g2;ob(0,4)=iH;ob(0,5)=io;ob(0,6)=g0;ob(0,7)=ce;ob(0,8)=hP;ob(0,9)=gF;ob(0,10)=cN;ob(0,11)=d3;ob(0,12)=gE;ob(0,13)=gZ;ob(0,14)=ii;ob(0,15)=d6;ob(0,16)=il;ob(0,17)=ig;ob(0,18)=iv;ob(0,19)=hZ;ob(0,20)=gH;ob(0,21)=dO;ob(0,22)=bd;ob(0,23)=ib;ob(0,24)=in;ob(0,25)=hJ;ob(0,26)=gV;ob(0,27)=eu;ob(0,28)=h7;ob(0,29)=hH;ob(0,30)=dr;ob(0,31)=iS;ob(1,0)=iQ;ob(1,1)=iK;ob(1,2)=co;ob(1,3)=iG;ob(1,4)=iN;ob(1,5)=hL;ob(1,6)=gY;ob(1,7)=iq;ob(1,8)=cP;ob(1,9)=hN;ob(1,10)=eK;ob(1,11)=hO;ob(1,12)=ix;ob(1,13)=iz;ob(1,14)=f2;ob(1,15)=gW;ob(1,16)=iu;ob(1,17)=e_;ob(1,18)=eo;ob(1,19)=fZ;ob(1,20)=e8;ob(1,21)=aX;ob(1,22)=ch;ob(1,23)=ij;ob(1,24)=h4;ob(1,25)=ia;ob(1,26)=bT;ob(1,27)=h1;ob(1,28)=dc;ob(1,29)=ie;ob(1,30)=dM;ob(1,31)=g1;ob(2,0)=iO;ob(2,1)=hS;ob(2,2)=h9;ob(2,3)=dp;ob(2,4)=iE;ob(2,5)=gI;ob(2,6)=dh;ob(2,7)=cE;ob(2,8)=gK;ob(2,9)=hQ;ob(2,10)=hU;ob(2,11)=d7;ob(2,12)=gL;ob(2,13)=fP;ob(2,14)=h8;ob(2,15)=fY;ob(2,16)=im;ob(2,17)=eB;ob(2,18)=iy;ob(2,19)=gU;ob(2,20)=gD;ob(2,21)=gM;ob(2,22)=hW;ob(2,23)=cF;ob(2,24)=h5;ob(2,25)=gN;ob(2,26)=h2;ob(2,27)=gT;ob(2,28)=h6;ob(2,29)=hR;ob(2,30)=iw;ob(2,31)=iT;ob(3,0)=iR;ob(3,1)=h_;ob(3,2)=iM;ob(3,3)=is;ob(3,4)=iP;ob(3,5)=ih;ob(3,6)=eD;ob(3,7)=ip;ob(3,8)=iF;ob(3,9)=gQ;ob(3,10)=eh;ob(3,11)=aJ;ob(3,12)=ei;ob(3,13)=iJ;ob(3,14)=eY;ob(3,15)=gS;ob(3,16)=ir;ob(3,17)=iC;ob(3,18)=iA;ob(3,19)=iB;ob(3,20)=cm;ob(3,21)=aP;ob(3,22)=it;ob(3,23)=ik;ob(3,24)=eX;ob(3,25)=eC;ob(3,26)=gX;ob(3,27)=ee;ob(3,28)=ic;ob(3,29)=dK;ob(3,30)=iI;ob(3,31)=gR;ob(4,0)=iD;ob(4,1)=g3;ob(4,2)=cS;ob(4,3)=dC;ob(4,4)=bN;ob(4,5)=g6;ob(4,6)=d1;ob(4,7)=dS;ob(4,8)=dW;ob(4,9)=g4;ob(4,10)=be;ob(4,11)=aN;ob(4,12)=bc;ob(4,13)=g8;ob(4,14)=bV;ob(4,15)=dQ;ob(4,16)=aV;ob(4,17)=ed;ob(4,18)=eb;ob(4,19)=d8;ob(4,20)=bx;ob(4,21)=g7;ob(4,22)=a5;ob(4,23)=dR;ob(4,24)=dV;ob(4,25)=g5;ob(4,26)=eg;ob(4,27)=dT;ob(4,28)=dX;ob(4,29)=g9;ob(4,30)=cg;ob(4,31)=bR;ob(5,0)=cG;ob(5,1)=au;ob(5,2)=bt;ob(5,3)=bl;ob(5,4)=bO;ob(5,5)=cU;ob(5,6)=cj;ob(5,7)=dk;ob(5,8)=dn;ob(5,9)=bW;ob(5,10)=aH;ob(5,11)=ec;ob(5,12)=ea;ob(5,13)=br;ob(5,14)=aY;ob(5,15)=bU;ob(5,16)=bs;ob(5,17)=bQ;ob(5,18)=cb;ob(5,19)=aG;ob(5,20)=bX;ob(5,21)=dP;ob(5,22)=cJ;ob(5,23)=bq;ob(5,24)=cf;ob(5,25)=d9;ob(5,26)=cK;ob(5,27)=cl;ob(5,28)=dq;ob(5,29)=bM;ob(5,30)=dm;ob(5,31)=dj;oa(0)=A(_e(O(f1,eT),O(iL,g2),O(O(iH,io),O(g0,ce)),O(O(O(hP,gF),O(cN,d3)),O(O(gE,gZ),O(ii,d6))),O(O(O(O(il,ig),O(iv,hZ)),O(O(gH,dO),O(bd,ib))),O(O(O(in,hJ),O(gV,eu)),O(O(h7,hH),O(dr,iS))))),ab);oa(1)=A(_e(O(iQ,iK),O(co,iG),O(O(iN,hL),O(gY,iq)),O(O(O(cP,hN),O(eK,hO)),O(O(ix,iz),O(f2,gW))),O(O(O(O(iu,e_),O(eo,fZ)),O(O(e8,aX),O(ch,ij))),O(O(O(h4,ia),O(bT,h1)),O(O(dc,ie),O(dM,g1))))),ab);oa(2)=A(_e(O(iO,hS),O(h9,dp),O(O(iE,gI),O(dh,cE)),O(O(O(gK,hQ),O(hU,d7)),O(O(gL,fP),O(h8,fY))),O(O(O(O(im,eB),O(iy,gU)),O(O(gD,gM),O(hW,cF))),O(O(O(h5,gN),O(h2,gT)),O(O(h6,hR),O(iw,iT))))),ab);oa(3)=A(_e(O(iR,h_),O(iM,is),O(O(iP,ih),O(eD,ip)),O(O(O(iF,gQ),O(eh,aJ)),O(O(ei,iJ),O(eY,gS))),O(O(O(O(ir,iC),O(iA,iB)),O(O(cm,aP),O(it,ik))),O(O(O(eX,eC),O(gX,ee)),O(O(ic,dK),O(iI,gR))))),ab);oa(4)=A(_e(O(iD,g3),O(cS,dC),O(O(bN,g6),O(d1,dS)),O(O(O(dW,g4),O(be,aN)),O(O(bc,g8),O(bV,dQ))),O(O(O(O(aV,ed),O(eb,d8)),O(O(bx,g7),O(a5,dR))),O(O(O(dV,g5),O(eg,dT)),O(O(dX,g9),O(cg,bR))))),ab);oa(5)=A(_e(O(cG,au),O(bt,bl),O(O(bO,cU),O(cj,dk)),O(O(O(dn,bW),O(aH,ec)),O(O(ea,br),O(aY,bU))),O(O(O(O(bs,bQ),O(cb,aG)),O(O(bX,dP),O(cJ,bq))),O(O(O(cf,d9),O(cK,cl)),O(O(dq,bM),O(dm,dj))))),ab);\
}while(0)
#endif
#ifndef S3B_H7_6C_Y22_0_Y23_1_H
#define S3B_H7_6C_Y22_0_Y23_1_H
#define S3B_H7_6C_Y22_0_Y23_1_N_CORNERS 6u
#define S3B_H7_6C_Y22_0_Y23_1_N_XOR 2884u
#define S3B_H7_6C_Y22_0_Y23_1_N_AND 1034u
#define S3B_H7_6C_Y22_0_Y23_1_N_OR 954u
#define S3B_H7_6C_Y22_0_Y23_1_N_NOT 1651u
#define S3B_H7_6C_Y22_0_Y23_1_N_OPS 4872u
#define S3B_H7_6C_Y22_0_Y23_1_EVAL(oa,ob) do{\
u16 aH,bf,aI,a6,aj,ak,ao,co,a7,aY,cT,a9,cU,fZ,bw,cV,aJ,ax,ar,aM,aZ,bx,dr,am,bo,bp,ap,au,al,an,bg,by,bz,as,bq,cq,bA,ec,hv,br,bT,ed,f1,aS,ee,a4,cr,f2,ef,ay,aK,f3,az,bB,av,aw,bU,hw,aL,a_,aT,ds,cs,kH,aq,dt,a5,aU,eg,ba,eh,aG,bb,aB,ei,ng,hx,bh,aN,bi,ej,bC,f4,ct,ek,aO,el,em,bD,cu,bj,kI,cW,du,dv,cw,en,eV,eW,f5,bs,aP,hy,hz,dw,nh,bV,bW,aV,cX,bX,dz,aW,kJ,aQ,kK,f6,bE,eX,bY,eo,hA,eY,eZ,bZ,b_,e8,ep,jE,hB,e9,e_,ni,cx,bc,kL,bk,aC,jF,kM,bl,aD,kN,aA,ca,jG,cY,cb,hC,bt,f7,fa,fb,bd,eq,cZ,c1,er,nj,es,fc,fd,et,nk,nl,nm,nn,dA,kO,dB,f8,aX,c2,hD,hE,eu,f9,jH,hF,bF,ew,ex,c4,fe,ey,no,kP,np,f_,jI,hG,hH,kQ,kR,ez,c5,hI,nq,bu,ga,dC,c_,da,be,cA,ff,eA,nr,ns,dD,kS,eB,hJ,kT,nt,fg,gb,jJ,eC,dE,eD,eE,kU,cB,fh,hK,fi,dF,kV,aE,jK,eF,hL,dG,kW,jL,fj,bG,dH,nu,gc,nv,cC,gd,bH,hM,kX,aR,kY,db,hN,nw,cD,cE,dc,cc,nx,kZ,k0,ny,eG,cd,dI,nz,jM,at,hO,k1,ge,hP,dd,fk,ce,gf,gg,dJ,aF,k2,nA,fl,dK,bm,gh,fm,nB,fn,nC,eH,k3,jN,jO,fo,de,gi,dL,fp,hQ,cF,hR,bn,cf,cG,nD,jP,nE,gj,jQ,bI,hS,nF,jR,df,bJ,nG,nH,fq,nI,dM,eI,nJ,nK,nL,nM,cg,ch,cH,gk,fr,gl,k4,nN,nO,nP,nQ,nR,gm,bK,cI,nS,nT,fs,gn,dg,k5,dN,ft,k6,k7,nU,fu,go,gp,cJ,fv,dO,fw,fx,gq,gr,k8,nV,k9,k_,eJ,gs,dP,hT,fy,dQ,dh,nW,hU,hV,fz,fA,fB,gt,fC,hW,hX,fD,eK,fE,jS,cK,nX,nY,nZ,n0,n1,n2,n3,n4,n5,n6,n7,n9,n_,oc,od,oe,of,og,oh,oi,oj,hY,ok,ol,om,on,fF,fG,hZ,gu,gv,h0,jT,h1,gw,fH,bL,eL,bM,bN,bO,eM,fI,dR,dS,dT,dU,oo,la,h2,gx,op,jU,jV,oq,os,gy,gz,lb,jW,di,cL,fJ,jX,jY,h3,jZ,h4,ot,j0,ou,ov,lc,j1,h5,gA,cM,j2,j3,fK,h6,h7,gB,fL,gC,j4,cN,eN,h8,cO,eO,bP,cP,ld,dV,cQ,dj,h9,gD,cR,cj,h_,ow,ox,oy,ia,le,oz,ib,oA,ic,oB,ie,oC,ig,lf,oD,eP,ck,fM,bQ,gE,j5,lg,gF,j6,j7,dW,dk,dX,eQ,fN,dY,ih,ii,oE,oF,j8,oG,oH,oI,oJ,oK,oL,oM,oN,j9,oO,oP,oQ,oR,dZ,dl,dm,gG,gH,gI,d0,gJ,gK,gL,ij,j_,ik,ka,oS,cl,eR,il,d1,fO,d2,bR,gM,fP,lh,kb,gN,oT,oU,gO,li,lj,oV,im,d3,oW,oX,lk,oY,oZ,d4,fQ,ll,fR,lm,ln,gP,lp,o0,cS,cm,eS,in,io,lq,lr,ls,kc,o2,o3,dn,o4,gQ,o5,lt,fS,lu,o6,kd,lv,lw,cn,lx,o7,o9,o_,pa,pb,pc,pd,ly,lz,ke,lA,pe,pf,kf,pg,d5,ip,ph,pj,pk,pl,lB,gR,gS,iq,lC,ir,lD,kg,pm,pn,lE,lF,is,it,lG,kh,lH,iu,gT,po,pp,gU,lI,pq,lJ,gV,lK,lL,ki,kj,pr,iv,kk,kl,ps,pt,iw,ix,pu,pv,px,lM,py,pz,pA,pB,pC,pD,pE,iy,km,pF,pG,lN,pH,lO,lP,d6,d7,d8,pI,lQ,lR,pJ,pK,lS,lT,gW,pL,dp,pM,lU,lV,lW,pN,lX,kn,lY,lZ,pO,l0,gX,gY,gZ,l1,l2,g0,ko,kq,l3,pP,iz,eT,pQ,pR,pS,pT,pU,pV,pW,iA,pX,l4,pY,pZ,l5,p4,iB,iC,kr,l6,l7,iD,iE,p5,iF,iG,l8,p6,p7,p9,fT,p_,qa,qb,qc,qd,qe,l9,l_,qf,qg,qh,iH,iI,ma,dq,fU,ks,mb,qi,qj,mc,g1,md,qk,iJ,me,mf,mg,ql,iK,mh,qm,qn,kt,fV,g2,mi,qo,iL,iM,mj,mk,qp,g3,g4,ml,qq,qr,qs,qt,qu,iN,qv,g5,mm,g6,ku,qw,mn,mo,qx,eU,qy,qz,qA,qB,iO,qC,iP,qD,qE,qF,iQ,qG,mp,qH,d9,iR,iS,qI,iT,qJ,iU,qK,qL,qM,iV,qN,mq,kv,mr,ms,iW,qO,mt,qP,kw,qQ,mu,mv,mw,qR,mx,g7,my,qS,qT,qU,qV,qW,qX,iX,mz,g8,qY,iY,mA,qZ,q0,iZ,q1,mB,q2,mC,q3,q4,q5,q6,mD,q7,i0,q8,mE,q9,i1,q_,ra,rd,re,rf,i2,i3,mF,g9,rg,i4,mG,mH,rh,ri,g_,bS,rj,i5,mI,rk,i6,rl,rm,rn,ro,mJ,kx,ky,d_,ha,ea,mK,i7,mL,mM,rp,rq,rr,mN,mO,rs,mP,rt,ru,mQ,mR,hb,i8,rv,fW,kz,kA,mS,mT,hc,hd,he,rw,rx,mU,ry,rz,mV,rA,i9,rB,rC,mW,i_,mX,mY,ja,kB,jb,hf,jc,kC,kD,rD,hg,jd,mZ,rE,rF,rG,je,jf,jg,jh,m_,rH,ji,jj,jk,fX,eb,jl,jm,jn,hh,rI,na,hj,rJ,rK,nb,nc,kE,jo,jp,jq,rL,nd,ne,nf,rM,rN,rO,jr,js,rP,hk,kF,jt,rQ,ju,jv,kG,jw,jx,fY,jy,rR,jz,jA,hl,jB,jC,jD,hm,hn,ho,hp,hq,hr,hs,ht,hu;aH=X(j,Q);bf=X(d,Y);aI=X(k,l);a6=X(Y,aa);aj=X(h,i);ak=X(h,aa);ao=X(i,j);co=X(d,e);a7=X(i,k);aY=X(Q,S);cT=X(j,z);a9=X(n,w);cU=X(j,F);fZ=X(e,Y);bw=X(T,aH);cV=X(i,aH);aJ=X(T,bf);ax=X(z,bf);ar=X(T,a6);aM=X(l,a6);aZ=X(aI,a6);bx=X(g,X(B,S));dr=X(h,X(g,x));am=X(h,X(k,x));bo=X(h,X(S,T));bp=X(i,bw);ap=X(z,aJ);au=X(co,aJ);al=X(aI,ar);an=X(l,ar);bg=X(Y,X(x,X(n,o)));by=X(e,bx);bz=X(B,X(o,X(e,w)));as=X(d,au);bq=X(k,bg);cq=X(T,bg);bA=_j(h,Q,X(Y,bx));ec=X(z,bz);hv=X(aa,bz);bz=X(ap,bA);br=X(z,bA);bT=X(aa,ec);ed=X(bf,bz);f1=X(e,ed);aS=G(k,l);ee=G(l,n);a4=G(l,ar);cr=G(aJ,F);aJ=_I(l,a6);f2=H(bf,F);bf=A(d,e);ef=H(aI,ar);ay=X(n,a4);aK=X(n,aJ);f3=X(Q,f2);az=X(Q,cr);bB=X(n,aS);av=X(cr,f2);f2=X(l,ee);aw=X(l,ay);bU=X(ay,a6);hw=X(F,f3);aL=_i(aI,a6,bB);a_=X(T,av);aT=X(cr,cU);ds=X(i,aw);cs=X(co,aw);kH=X(j,aw);aq=X(T,bU);dt=X(aK,ar);a5=X(aK,aM);aU=X(bf,bx);eg=X(ar,aL);ba=X(av,aL);eh=X(aK,aL);aG=X(aH,aT);bb=_j(e,cr,bp);aB=X(l,aq);ei=X(i,aq);ng=X(j,aq);hx=X(i,dt);bh=X(co,aU);aN=X(ap,aU);bi=X(x,bb);ej=X(ef,bb);bC=X(z,bb);f4=X(bB,bb);bB=X(Y,bb);ct=X(w,bb);bb=X(i,aB);ek=X(j,aB);aO=X(f2,bq);el=X(aJ,ec);em=X(a4,ec);ec=X(a4,hv);a4=X(F,bi);bD=X(d,bi);cu=X(i,bi);bj=X(T,bi);kI=X(av,bi);cW=X(F,ej);du=X(T,bC);dv=X(F,bC);cw=X(a9,ct);en=X(d,ct);eV=X(F,ct);eW=X(i,ct);f5=X(a6,X(aJ,X(S,bp)));aJ=X(j,bb);bs=X(j,aO);aP=X(ee,bT);hy=X(ee,el);hz=X(a6,el);el=X(ar,em);dw=X(ee,em);em=X(l,ec);nh=X(d,ec);bV=X(i,a4);bW=X(d,a4);aV=X(ax,a4);cX=X(T,a4);bX=X(i,bD);dz=X(T,bD);aW=X(ax,bD);kJ=X(av,bD);aQ=X(ax,cu);kK=X(av,cu);f6=X(T,cW);bE=X(F,du);eX=X(i,du);bY=X(T,cw);eo=X(i,cw);hA=X(l,cw);eY=X(F,cw);eZ=X(av,cw);bZ=X(a9,en);b_=X(an,aJ);e8=X(T,bs);ep=X(bf,ed);jE=X(d,hy);hB=X(d,hz);e9=X(l,dw);e_=X(d,dw);ni=X(ap,dw);cx=X(d,bV);bc=X(T,bV);kL=X(av,bV);bk=X(T,bW);aC=X(ax,bW);jF=X(av,bW);kM=X(a_,cX);bl=X(T,bX);aD=X(ax,bX);kN=X(av,bX);aA=X(F,aQ);ca=X(d,bE);jG=X(i,bE);cY=X(F,bY);cb=X(l,bY);hC=X(i,bY);bt=X(a9,bY);f7=X(aS,eo);fa=X(av,eY);fb=X(d,eZ);bd=X(F,bZ);eq=X(l,bZ);cZ=X(aS,bZ);c1=X(T,bZ);er=X(i,bZ);nj=X(bT,bZ);es=X(i,b_);fc=X(x,X(h,bs));fd=X(co,ep);et=X(cT,ep);ep=X(ap,e9);nk=X(d,e9);nl=X(eX,e9);nm=X(du,e9);nn=X(ap,e_);dA=X(T,cx);kO=X(av,cx);dB=X(F,bc);f8=X(ap,jF);aX=X(d,aA);c2=X(i,ca);hD=X(ap,ca);hE=X(l,cY);eu=X(i,cY);f9=X(d,bt);jH=X(a9,fa);hF=X(f5,fb);bF=X(i,bd);ew=X(l,bd);ex=X(aS,bd);c4=X(T,bd);fe=X(av,bd);ey=X(a9,bd);no=X(bT,bd);kP=X(aP,eq);np=X(bT,er);f_=X(i,fc);jI=X(T,fc);hG=X(z,et);hH=X(d,f8);kQ=X(F,f8);kR=X(i,f8);ez=X(F,c2);c5=X(ap,c2);hI=X(co,hD);nq=X(aq,hD);bu=X(a9,eu);ga=X(n,eu);dC=X(a_,jH);c_=X(l,bF);da=X(aS,bF);be=X(T,bF);cA=X(d,bF);ff=X(av,bF);eA=X(a9,bF);nr=X(bT,bF);ns=X(aP,ew);dD=X(a9,c4);kS=X(bT,c4);bT=X(f5,fe);f5=X(av,ey);eB=X(k,hG);hJ=X(F,hH);kT=X(i,hH);nt=X(i,ez);fg=X(ap,ez);gb=X(a_,c5);jJ=X(F,hI);eC=X(T,bu);dE=X(F,bu);eD=X(T,c_);eE=X(F,c_);kU=X(aP,c_);cB=X(T,da);fh=X(F,da);hK=X(d,da);fi=X(a9,be);dF=X(l,cA);kV=X(a9,ff);aE=X(a_,hJ);jK=X(i,hJ);eF=X(aq,fg);hL=X(i,gb);dG=X(bo,gb);kW=X(av,eC);jL=X(a_,dE);fj=X(dr,dE);bG=X(F,eD);dH=X(i,eD);nu=X(aP,eD);gc=X(av,eE);nv=X(aP,eE);cC=X(F,cB);gd=X(i,dF);bH=X(T,dF);hM=X(F,dF);kX=X(d,jK);aR=X(d,hL);kY=X(i,jL);db=X(i,bG);hN=X(d,bG);nw=X(aP,dH);cD=X(aS,cC);cE=X(av,gd);dc=X(F,aR);cc=X(i,aR);nx=X(bo,aR);kZ=X(aP,db);aP=X(a9,cD);a9=X(n,cD);k0=X(bo,cc);bo=X(d,nx);ny=X(i,kZ);eG=X(T,aP);cd=X(ef,a9);dI=X(cU,k0);nz=X(a_,bo);jM=X(av,eG);at=X(cC,cd);hO=X(F,cd);k1=X(i,jM);ge=X(ar,at);hP=X(aZ,at);dd=X(j,at);fk=X(ao,at);ce=X(al,at);gf=X(cW,at);gg=X(i,ge);dJ=X(co,ge);co=X(fZ,dd);aF=X(ar,ce);k2=X(j,aF);nA=X(as,k2);fl=_I(n,aS);dK=G(cV,az);bm=G(ap,du);gh=G(j,aq);fm=_I(aT,aH);aT=G(ap,jG);nB=A(ao,hx);fn=G(bp,f3);nC=G(eZ,aK);eZ=A(dc,ap);eH=A(bw,hw);k3=G(X(av,cA),aK);jN=A(cc,ap);cc=H(bw,f3);f3=G(X(av,eo),aK);jO=_I(X(i,dc),ap);dc=_I(bp,hw);hw=G(fa,aK);fa=_I(aR,ap);aR=_I(cV,aG);cV=_I(cY,aw);fo=G(ap,bE);bE=A(aH,X(j,cr));cr=G(ap,eX);aH=G(bp,az);de=H(cw,ay);gi=A(ax,bC);dL=A(bw,aG);fp=H(cA,ay);hQ=A(ax,X(i,dv));cF=H(bw,az);bw=H(eo,ay);hR=H(ax,X(i,bC));bC=_I(bp,aG);bp=H(eY,ay);bn=H(ax,dv);dv=H(c4,ay);cf=_I(ca,ap);cG=_I(ez,ap);nD=H(fe,aK);fe=G(ap,hL);hL=H(X(av,er),aK);jP=G(ap,X(a_,fg));nE=H(ff,aK);ff=_I(ap,gb);gb=H(fb,aK);fb=_I(ap,X(a_,bB));a_=A(cD,aw);aK=A(c4,aw);c4=_I(nt,ap);gj=_I(c2,ap);c2=G(bd,ay);jQ=_I(ax,hD);bI=G(er,ay);hS=_I(ax,fg);nF=G(bF,ay);jR=G(ax,c5);c5=G(bZ,ay);df=G(ax,bB);bJ=_I(j,X(l,bU));nG=G(hC,ay);nH=G(cY,ay);fq=A(bZ,aw);bZ=H(be,ay);nI=H(c1,ay);dM=H(ao,gg);eI=G(j,ge);ge=A(ao,X(i,eg));nJ=G(X(ba,f4),aL);nK=G(X(ba,hK),aL);nL=G(X(ba,f7),aL);nM=G(X(ba,gf),aL);cg=_I(j,ce);ce=G(X(d,cB),aF);ch=A(ao,X(aI,gg));cH=H(ao,X(T,gg));gg=H(ej,at);gk=G(j,X(a6,at));fr=H(X(i,ej),at);gl=H(cW,at);k4=H(X(i,hO),at);nN=H(X(ba,ex),aL);nO=H(X(ba,fh),aL);nP=H(X(ba,da),aL);nQ=H(X(ba,cZ),aL);ba=H(cC,aF);aL=H(X(i,cB),aF);nR=G(X(d,cW),at);gm=G(X(da,at),at);bK=H(ao,X(i,hP));cI=G(j,hP);hP=G(X(d,cd),at);nS=G(f6,at);nT=H(hO,at);hO=H(X(i,cd),at);fs=H(ao,ds);gn=H(cb,aB);dg=G(j,aw);k5=H(bH,aB);dN=H(ao,X(aM,hx));hx=A(X(F,cE),a5);ft=G(j,X(aM,dt));k6=A(X(av,dF),a5);k7=A(X(d,gc),a5);nU=A(cE,a5);cE=_I(j,ay);fu=H(bH,aq);bH=A(ao,X(i,ay));go=H(cb,aq);cb=H(hE,aq);gp=H(hN,aq);cJ=H(ao,X(T,ds));fv=G(hA,aB);dO=G(j,X(T,aw));fw=G(dF,aB);fx=G(hM,aB);gq=G(gd,aB);gr=G(dH,aB);k8=G(bG,aB);nV=_I(X(av,ew),a5);k9=_I(gc,a5);gc=_I(X(av,c_),a5);k_=_I(X(av,eq),a5);a5=G(bG,aq);bG=G(db,aq);eJ=G(eD,aq);gs=H(ew,aB);dP=H(eE,aB);hT=H(c_,aB);fy=H(eq,aB);dQ=H(ao,X(a6,ei));dh=G(j,X(T,ay));nW=H(hM,aq);hM=H(dF,aq);dF=H(hA,aq);hA=H(hN,aB);hN=H(hE,aB);hE=G(eq,aq);eq=G(eE,aq);eE=G(eD,aB);eD=G(db,aB);db=X(k,dO);hU=X(k,bJ);hV=X(k,dg);fz=X(k,G(j,bU));fA=X(k,cE);fB=X(k,ft);gt=X(k,gk);fC=X(k,_I(j,dt));dt=X(k,gh);hW=X(k,cI);hX=X(k,dh);fD=X(k,cg);eK=X(k,G(j,aB));fE=X(k,_I(j,eg));eg=X(k,eI);jS=X(aS,fl);cK=X(dK,bm);nX=X(c4,bG);nY=X(jR,hT);nZ=X(fp,hQ);n0=X(cf,gr);n1=X(gi,fv);n2=X(bp,bn);n3=X(bn,gq);n4=X(cr,gp);n5=X(hS,dP);n6=X(cG,k8);n7=X(df,fy);n9=X(cf,aK);n_=X(bm,go);oc=X(hR,fx);od=X(fo,cb);oe=X(jQ,gs);of=X(hQ,fw);og=X(aT,fu);oh=X(aT,k5);oi=X(gj,eJ);oj=X(bm,gn);hY=X(ce,H(cB,aF));cB=X(_I(hC,aw),a_);hC=X(bI,hS);ok=X(bw,hR);ol=X(c5,df);om=X(de,gi);on=X(c2,jQ);fF=X(ch,a7);fG=X(H(ao,bb),a7);bb=X(ge,a7);hZ=X(dM,a7);gu=X(cH,a7);gv=X(H(ao,ei),a7);ei=X(cJ,a7);h0=_i(ao,X(a6,ds),a7);ds=X(fs,a7);a6=X(bK,a7);jT=X(dQ,a7);h1=X(dN,a7);gw=X(nB,a7);fH=X(H(ao,X(i,bU)),a7);bU=X(bH,a7);bL=X(dL,aY);eL=X(bE,aY);bM=X(bC,aY);bN=X(aH,aY);bO=X(cF,aY);eM=X(aR,aY);fI=X(dK,aY);dK=X(fm,aY);dR=X(eH,aY);dS=X(cc,aY);dT=X(dc,aY);dU=X(fn,aY);aY=X(j,db);oo=X(j,hU);la=X(j,hV);h2=X(j,fz);gx=X(j,fA);op=X(j,fB);jU=X(j,gt);jV=X(j,dt);oq=X(j,hW);os=X(j,hX);gy=X(j,fD);gz=X(j,eK);lb=X(j,fE);jW=X(j,eg);di=X(aT,bx);aT=X(gi,bx);cL=X(hR,bx);bx=X(ao,fF);fJ=X(ao,fG);jX=X(ao,bb);jY=X(ao,hZ);h3=X(ao,gu);jZ=X(ao,gv);h4=X(ao,ei);ot=X(ao,h0);j0=X(ao,ds);ou=X(ao,a6);ov=X(ao,jT);lc=X(ao,h1);j1=X(ao,gw);h5=X(ao,fH);gA=X(ao,bU);cM=X(az,eL);j2=X(az,bN);j3=X(az,bO);fK=X(az,fI);h6=X(bL,cs);h7=X(eL,cs);gB=X(bM,cs);fL=X(bN,cs);gC=X(bO,cs);j4=X(eM,cs);cN=X(fH,bg);eN=X(gv,bg);h8=X(h2,bg);cO=X(h0,bg);eO=X(eK,bg);bP=X(fz,bg);cP=X(jQ,aU);ld=X(jR,aU);dV=X(cG,aU);aU=X(bm,by);bm=X(bn,by);cQ=X(hQ,by);by=X(ap,di);dj=X(bg,fJ);h9=X(cs,fK);gD=X(dK,aG);cR=X(bL,aG);cj=X(eM,aG);h_=X(bM,aG);ow=X(bg,X(bZ,jV));bg=X(d,h6);ox=X(aG,h6);oy=X(ar,h6);ia=X(az,h7);le=X(l,h7);oz=X(ar,h7);ib=X(d,gB);oA=X(l,gB);ic=X(d,fL);oB=X(az,fL);ie=X(d,gC);oC=X(az,gC);ig=X(aG,j4);lf=X(ar,j4);oD=X(l,j4);eP=X(jS,bq);ck=X(gh,bq);fM=X(bJ,bq);bJ=X(fC,cq);bq=X(j1,cq);bQ=X(gw,cq);gE=X(jS,cq);j5=X(c5,cN);c5=X(de,cN);de=X(ao,cN);cN=X(G(bY,ay),eN);lg=X(nI,eN);gF=X(ao,eN);eN=X(nF,h8);j6=X(fp,h8);h8=X(_I(eY,aw),cO);eY=_i(bd,aw,cO);bd=X(ao,cO);cO=X(a_,eO);fp=X(_I(eu,aw),eO);j7=_i(be,aw,eO);eO=X(bw,bP);bw=X(bI,bP);bP=X(hS,bh);bI=X(df,bh);be=X(cf,bh);dW=X(cG,aN);dk=X(c4,aN);dX=_j(fo,bf,aN);aN=X(cK,bA);bA=X(ap,aU);eQ=X(cP,bm);fN=X(ld,cQ);dY=X(dK,by);ih=_j(fl,ef,hv);fl=X(aK,dj);aK=X(_I(bY,aw),dj);ef=_i(c1,aw,dj);c1=X(cV,dj);dj=X(d,h9);hv=X(ar,h9);ii=X(cs,gD);cs=X(ar,bg);oE=X(an,ox);oF=X(an,oy);j8=X(d,ia);oG=X(l,ia);oH=X(ar,ia);oI=X(an,ia);oJ=X(d,le);oK=X(an,ib);oL=X(l,ib);oM=X(az,ic);oN=X(an,ie);j9=X(d,ig);oO=X(ar,ig);oP=X(l,ig);oQ=X(an,ig);oR=X(d,lf);dZ=X(cE,aO);cE=X(dO,aO);dl=X(dg,aO);dm=X(dh,aO);aO=X(j,eP);gG=X(eI,eP);gH=X(cI,eP);eP=X(H(cD,ay),ck);cD=X(nG,ck);gI=X(G(eu,ay),ck);ck=X(j,fM);eu=_i(bF,aw,fM);bF=X(_I(cA,aw),fM);fM=X(hL,bJ);cA=X(f3,bJ);d0=X(j,bJ);bJ=X(hw,bq);gJ=X(nD,bq);bq=X(gb,bQ);gK=X(nC,bQ);bQ=X(lb,gE);gL=X(bb,gE);ij=X(jX,gE);gE=X(ct,c5);j_=X(bp,de);bp=X(c2,de);de=X(dv,gF);c2=X(nH,gF);gF=X(_I(cw,aw),bd);cw=X(fq,bd);bd=X(aw,cO);ik=X(j,cO);ka=X(j,fp);oS=X(kH,j7);cl=X(cL,bP);eR=X(aT,bI);il=X(eM,be);d1=X(gj,X(ap,bh));bh=X(eL,dW);fO=X(aU,dk);d2=X(fI,dk);bR=X(be,dX);gM=X(cK,bz);cK=_j(bE,cr,bz);fP=_j(dL,hQ,bz);dL=_j(bC,bn,bz);bC=X(fG,aN);bz=X(fF,aN);lh=X(bU,aN);aN=_j(aH,gi,br);aH=_j(aR,fo,br);aR=X(d,eQ);br=X(d,fN);kb=X(ap,ih);gN=X(aI,ih);oT=X(d,ih);oU=X(ao,fl);gO=X(ao,aK);li=X(aw,c1);lj=X(ao,c1);c1=X(az,dj);oV=X(az,hv);im=X(d,ii);d3=X(fI,du);oW=X(j5,en);oX=X(h8,eV);lk=X(aG,oK);oY=X(an,oM);oZ=X(az,oN);d4=X(bH,bs);\
bH=X(cJ,bs);cJ=X(dQ,bs);dQ=X(dO,bs);dO=X(dg,bs);fQ=X(dh,bs);dh=X(fs,bs);fs=X(a5,dZ);bs=X(fu,dZ);fu=X(eJ,dZ);eJ=X(gp,dZ);dZ=X(fx,cE);fx=X(dP,cE);cE=X(k8,dl);gp=X(hA,dl);ll=X(G(c_,aq),dm);c_=X(hM,dm);dm=X(cg,aO);cg=X(ch,aO);ch=X(cH,aO);cH=X(dM,aO);dM=X(eI,aO);fR=X(bK,aO);bK=X(cI,aO);cI=X(gk,aO);aO=X(H(cd,at),gG);gk=X(hP,gG);gG=X(H(da,aF),gH);da=X(G(hK,aF),gH);gH=X(j,gI);hK=X(ay,gI);gI=_i(er,aw,ck);er=X(_I(eo,aw),ck);ck=X(cq,d0);cq=X(k3,d0);eo=X(nE,d0);d0=X(j,bQ);ay=X(nK,bQ);lm=X(nP,bQ);bQ=X(nJ,gL);ln=X(nQ,gL);gL=X(nM,ij);gP=X(nN,ij);ij=X(eV,j_);lp=X(cB,bd);o0=X(cB,ik);cB=X(aw,ka);cS=X(d,cl);cm=X(d,eR);eS=X(di,d1);in=_j(eH,jN,ed);io=_j(dc,fa,ed);ed=X(jZ,gM);lq=X(j0,gM);lr=X(jY,gM);gM=X(fD,cK);ls=X(eK,cK);kc=X(fA,cK);cK=X(gt,fP);o2=X(fz,fP);o3=X(db,fP);dn=X(ax,fP);fP=X(fH,dL);o4=X(gu,dL);gQ=X(ax,dL);dL=X(as,bC);o5=X(as,bz);lt=X(as,lh);fS=X(h5,aN);lu=X(h3,aN);o6=X(h4,aN);kd=X(am,aN);aN=X(fJ,aH);lv=X(bx,aH);lw=X(gA,aH);cn=X(ap,aH);lx=X(am,aH);o7=X(nZ,el);o9=X(n2,el);o_=X(n3,dw);pa=X(oc,dw);pb=X(of,dw);pc=X(oh,dw);pd=X(oj,dw);ly=X(n9,em);lz=_j(cG,a_,em);a_=X(d,kb);em=_j(jR,gm,kb);ke=_j(cf,aL,gN);lA=_j(cG,ba,gN);gN=X(aw,gO);pe=X(l,c1);pf=X(ar,c1);kf=X(aG,im);pg=X(an,im);d5=X(aT,X(bN,du));du=X(el,oY);ip=X(el,oZ);ph=X(j5,b_);pj=X(c5,b_);pk=X(cN,b_);pl=X(bp,b_);lB=X(de,b_);gR=X(dN,e8);gS=X(ft,e8);ft=X(G(dH,aq),d4);dH=X(go,d4);e8=X(bG,d4);bG=X(cb,d4);d4=X(gq,bH);gq=X(gs,bH);cb=X(aB,bH);bH=X(dF,cJ);aB=X(hE,cJ);iq=X(ao,cJ);cJ=X(fw,dQ);fw=X(hT,dQ);dQ=X(k5,dO);hT=X(eE,dO);dO=X(eq,fQ);lC=X(nW,fQ);fQ=X(gr,dh);gr=X(hN,dh);ir=X(ao,dh);dh=X(aq,fs);lD=X(j,fs);kg=X(j,bs);pm=X(ng,fu);pn=X(j,eJ);lE=X(aq,eJ);eJ=X(eW,dZ);lF=X(ek,fx);is=X(ce,dm);ce=X(ba,dm);ba=X(G(X(d,cC),aF),dm);dm=X(aL,cg);aL=X(G(X(aS,bY),aF),cg);bY=X(H(X(i,cC),aF),cg);cC=X(G(X(aS,cY),aF),cg);cg=X(gl,ch);cY=X(nR,ch);aS=X(G(X(d,ej),at),ch);it=X(gg,ch);ch=X(k4,cH);lG=X(nS,cH);kh=X(G(X(i,f6),at),dM);f6=X(nT,dM);dM=X(G(f4,aF),fR);f4=X(H(cZ,aF),fR);cZ=X(ao,fR);fR=X(G(f7,aF),bK);f7=X(H(fh,aF),bK);bK=X(j,cI);fh=X(H(X(i,cW),at),cI);cW=X(gm,cI);cI=X(nO,d0);gm=X(nL,d0);d0=X(fE,in);lH=X(am,io);iu=_j(fn,eZ,f1);gT=X(as,ed);po=X(as,lq);pp=X(as,lr);gU=X(as,gM);lI=X(as,ls);pq=X(as,kc);lJ=X(as,cK);gV=X(as,o2);lK=X(as,o3);lL=X(hX,dn);ki=X(hU,dn);kj=X(hW,dn);dn=X(as,fP);pr=X(as,o4);iv=X(a6,gQ);kk=X(h0,gQ);kl=X(jT,gQ);gQ=X(fO,dL);ps=X(fO,o5);pt=X(fO,lt);iw=X(as,fS);ix=X(eR,fS);pu=X(as,lu);pv=X(eR,lu);px=X(eR,o6);lM=X(eR,kd);eR=X(as,aN);py=X(bR,aN);pz=X(as,lv);pA=X(bR,lv);pB=X(as,lw);pC=X(bR,lw);pD=X(ds,cn);pE=X(hZ,cn);iy=X(gv,cn);km=X(am,cn);pF=X(n0,e_);pG=X(n6,e_);lN=_j(hR,fr,a_);pH=X(cf,X(k4,kb));lO=X(ar,kf);lP=X(l,kf);d6=_j(bM,cP,ca);d7=X(dY,jG);d8=X(bO,X(cL,eX));eX=X(cN,bt);pI=X(gN,bt);lQ=X(eN,es);lR=X(eO,es);pJ=X(bw,es);pK=X(eP,es);lS=X(nU,gR);lT=X(nV,gR);gW=X(ao,gR);gR=X(gc,gS);pL=X(k6,gS);dp=X(j,gS);gS=X(ao,ft);pM=X(aq,ft);lU=X(ao,dH);lV=X(ao,bG);lW=X(aq,bG);bG=X(eV,d4);pN=X(aJ,d4);lX=X(aJ,gq);kn=X(fy,cb);fy=X(fv,cb);cb=X(G(ew,aq),iq);ew=X(H(gd,aq),iq);iq=X(ek,cJ);gd=X(ek,fw);fv=X(gn,ir);gn=X(eD,ir);ir=X(aq,kg);lY=X(j,is);lZ=X(j,ce);pO=X(ao,dm);l0=X(ao,aL);gX=X(ao,cC);gY=X(ao,aS);gZ=X(ao,it);l1=X(ao,X(hO,cH));l2=X(G(gf,aF),cZ);gf=X(H(ex,aF),cZ);cZ=X(fr,bK);fr=X(G(X(T,cd),at),bK);bK=_j(cc,jO,X(j,f1));f1=X(am,iu);cd=_j(eH,ff,fd);ex=_j(dc,fe,fd);g0=_j(fm,gj,fd);fm=_j(cF,hS,et);cF=X(ba,gU);et=X(o0,lI);fd=X(fN,lJ);ko=X(fN,gV);kq=X(fN,lK);fN=X(br,lL);l3=X(br,ki);pP=X(br,kj);iz=X(eQ,dn);eT=X(fS,dn);pQ=X(eQ,pr);pR=X(aR,iv);pS=X(aR,kk);pT=X(aR,kl);pU=X(au,gQ);pV=X(au,ps);pW=X(au,pt);iA=X(au,ix);pX=X(au,pv);l4=X(au,px);pY=X(au,py);pZ=X(au,pA);l5=X(au,pC);p4=X(bR,pD);iB=X(bR,pE);iC=X(bR,iy);kr=X(bR,km);bR=X(jS,X(eh,hB));l6=X(n_,ep);l7=X(og,ep);ep=X(df,nm);df=X(bn,X(gl,a_));gl=X(bC,X(am,gN));bn=X(cQ,X(bL,jG));iD=X(bY,f9);iE=X(ef,f9);p5=X(e8,f9);iF=X(fn,hF);iG=X(cc,hF);hF=X(bp,ey);l8=X(hx,gW);p6=X(k_,gW);p7=X(k7,dp);p9=X(k9,dp);fT=X(go,f_);go=X(in,jI);p_=X(bt,lU);qa=X(ey,lX);qb=X(en,kn);qc=X(aJ,kn);qd=X(ct,fy);qe=X(aJ,fy);l9=X(aJ,fv);l_=X(hY,lY);qf=X(eV,l2);qg=X(eW,cZ);qh=X(fB,bK);iH=X(fC,cd);iI=X(fE,cd);ma=X(am,ex);dq=X(T,g0);fU=X(ax,g0);ks=_j(cc,jP,hG);cc=X(hU,fm);hG=X(hX,fm);mb=X(hW,fm);qi=X(am,cF);qj=X(am,et);mc=X(au,fd);g1=X(au,ko);md=X(au,kq);qk=_j(am,gG,pP);iJ=X(au,iz);me=X(kk,eT);mf=X(iv,eT);mg=X(kl,eT);ql=X(au,pQ);iK=X(oX,X(dr,kk));mh=X(cm,l4);qm=X(au,iB);qn=X(au,iC);kt=X(ap,kr);fV=X(d,bR);g2=X(bh,ez);ez=X(oP,nq);mi=X(is,bu);qo=X(dQ,bu);iL=X(dr,X(gT,eX));iM=X(dr,X(bC,pI));mj=X(d,iF);mk=X(d,iG);qp=X(fw,eA);g3=X(dm,dD);g4=X(fl,dD);ml=X(ft,dD);qq=X(fQ,dD);qr=X(cf,kS);cf=_j(cV,fo,kS);cV=X(eH,bT);eH=X(dc,bT);dc=X(lt,fT);bT=X(l5,X(am,pM));qs=X(am,X(kl,ew));qt=_j(am,lq,l9);qu=_j(dr,iv,qf);iN=X(am,X(iv,l2));qv=X(jI,qh);g5=X(gz,dq);mm=X(gx,dq);g6=X(gy,dq);ku=X(am,dq);dq=X(dt,fU);qw=X(hV,fU);mn=X(eg,fU);mo=X(fc,fU);fU=X(fB,ks);qx=X(cS,cc);eU=X(l3,cc);qy=X(cS,hG);qz=X(cS,mb);qA=X(eN,X(am,ko));qB=X(ll,X(am,fN));iO=X(eu,X(am,l3));qC=X(cm,me);iP=_j(am,gF,me);qD=X(cm,mf);qE=X(cm,mg);qF=X(am,X(gf,pR));iQ=X(am,X(eY,pS));qG=X(cb,X(am,pT));mp=X(eT,mh);eT=X(w,kt);qH=X(bh,fg);fg=X(lh,jJ);d9=X(fK,jJ);iR=X(da,eC);iS=X(bF,eC);qI=X(fh,eC);iT=X(j6,eC);qJ=X(ba,dE);iU=X(lp,dE);qK=X(j7,fi);qL=X(fu,fi);qM=X(ao,g3);iV=X(ao,g4);qN=X(ao,ml);ao=X(dv,qr);dv=X(d,cV);mq=X(d,eH);kv=X(dH,dc);mr=X(pd,qt);ms=X(qu,iN);iW=X(dp,qv);qO=X(au,g5);mt=X(eS,g5);qP=X(au,mm);kw=X(eS,mm);qQ=X(au,g6);mu=X(eS,g6);mv=X(eS,ku);mw=X(eS,dq);qR=X(eS,qw);mx=X(eS,mn);g7=X(fZ,_j(bE,cG,eB));cG=X(fn,X(fb,eB));fn=X(jI,fU);eB=X(gI,X(am,cc));bE=X(ko,eU);fZ=X(mc,eU);my=X(kq,eU);qS=X(g1,eU);qT=X(md,eU);eU=_j(am,fR,qz);qU=X(am,X(f7,mb));qV=X(am,X(dM,mf));qW=X(as,mp);qX=X(fq,X(ee,X(fL,ep)));fq=X(oG,eF);ee=X(fT,fg);fT=X(ar,d9);iX=X(et,fj);et=X(cF,fj);cF=X(eh,mq);fj=X(fO,kv);mz=X(ap,kv);g8=X(gl,mr);qY=X(as,mt);iY=X(ga,mt);mA=X(kc,kw);qZ=X(ga,kw);q0=X(as,mu);iZ=X(ga,mu);ga=X(as,mw);q1=X(as,qR);mB=X(as,mx);q2=_j(am,kh,mx);mC=X(eI,g7);eI=X(gh,g7);gh=X(dg,g7);g7=X(dN,cG);dN=X(dp,fn);dp=X(am,X(er,qx));dg=X(cl,bE);q3=X(au,fZ);q4=X(cl,my);q5=_j(dP,fc,my);dP=X(cw,X(am,qC));q6=X(f4,X(am,qD));mD=X(eQ,qW);q7=X(am,X(pN,mp));i0=X(dH,ee);q8=X(fq,iX);mE=X(ap,fj);q9=X(oS,X(am,qO));i1=X(gH,X(am,mw));q_=X(mA,mB);ra=X(au,mC);rd=_j(am,pK,eI);re=X(au,gh);rf=_j(T,f_,g7);i2=X(as,dg);i3=X(cl,q3);mF=X(fx,q5);g9=X(qX,dP);rg=X(au,mD);i4=X(o_,q7);mG=X(cO,aP);mH=X(fs,aP);rh=X(eP,aP);ri=X(cE,aP);g_=X(cB,X(am,qY));bS=X(q_,ra);rj=X(fc,re);i5=X(gW,rf);gW=X(as,i3);mI=X(cl,mF);cl=X(i,g9);rk=X(f_,X(gs,mD));gs=X(df,i4);f_=X(n4,ny);i6=X(bw,eG);rl=X(fr,eG);rm=X(aw,mG);rn=X(aq,mH);ro=X(ek,ri);mJ=X(pq,bS);kx=X(gU,bS);ky=X(lI,bS);d_=X(d,bS);ha=X(dl,rj);dl=X(gq,rk);ea=X(g0,X(av,k0));g0=X(ik,rm);av=X(lD,rn);mK=X(aS,at);aS=_j(G(X(T,ej),at),cH,at);cH=X(it,at);it=X(au,mJ);at=X(a9,mJ);ej=X(au,ky);i7=X(aO,ha);mL=X(bS,ha);mM=X(eQ,dl);eQ=X(iE,g0);rp=X(p5,av);rq=X(fr,dd);rr=X(cZ,dd);mN=X(aO,dd);mO=X(kh,dd);rs=X(fh,dd);mP=X(cW,dd);rt=X(qI,dd);ru=X(cg,fk);mQ=X(cY,fk);mR=X(ch,fk);hb=X(fk,aS);fk=X(am,X(ce,kx));i8=X(am,X(ik,ky));rv=_j(am,pU,eQ);fW=X(bL,dJ);kz=X(bN,dJ);kA=X(bO,dJ);mS=X(eL,dJ);mT=X(eM,dJ);hc=X(fK,dJ);hd=X(gD,dJ);he=X(bM,dJ);rw=_j(am,fZ,rq);rx=X(lZ,aF);mU=X(is,aF);ry=X(l0,aF);rz=X(g3,aF);mV=X(cC,aF);cC=X(pX,X(am,mK));rA=X(lr,X(am,aS));i9=X(am,X(pu,cH));rB=X(am,X(dh,it));rC=X(fc,X(a5,at));a5=X(bd,X(am,ej));mW=X(d,fW);i_=X(aG,fW);mX=X(d,kz);mY=X(d,kA);ja=X(az,kA);kB=X(aI,mS);jb=X(az,mS);hf=X(aG,mT);jc=X(aI,mT);kC=X(d,hc);kD=X(d,hd);rD=X(aI,hd);hg=X(d,he);jd=X(cl,rw);mZ=X(gW,X(am,rr));rE=X(mB,X(am,mO));rF=X(am,X(cK,rs));rG=X(am,X(mc,mP));je=X(cK,X(dr,rt));jf=X(am,X(ql,mQ));jg=X(qm,X(am,mR));jh=X(aP,rx);m_=X(hY,mU);hY=X(bt,ry);rH=_j(am,pz,mV);ji=X(g9,cC);jj=X(mr,rA);jk=X(lD,rC);fX=X(lz,a5);eb=X(co,i_);jl=_j(lN,co,ja);jm=X(d,kB);jn=X(az,kB);hh=X(aI,hf);rI=X(aI,kC);na=X(aI,kD);hj=X(pH,jg);rJ=X(ce,jh);rK=_j(am,qQ,m_);nb=X(q0,X(am,mU));nc=X(rB,fX);kE=X(az,fX);jo=_j(oH,rv,fX);jp=X(em,eb);jq=X(je,eb);eb=X(mZ,jl);rL=X(d,hh);nd=X(az,rI);ne=X(aG,na);nf=X(bT,hj);rM=X(iD,rJ);rN=X(bz,X(dr,hY));rO=X(eF,nc);eF=X(oI,X(rd,fX));jr=_j(jW,i7,kE);js=X(rG,jp);rP=X(rF,jq);hk=X(i,eb);kF=X(nA,ne);jt=X(q9,X(oO,hj));rQ=_j(am,pV,rM);ju=X(hh,X(hj,rK));jv=X(iM,rN);kG=X(i,js);jw=X(T,js);jx=X(g8,jv);fY=X(bf,jw);bf=X(fX,X(jn,rQ));jy=X(q2,fY);rR=X(i1,fY);jz=X(kD,jy);jA=X(pg,rR);hl=X(rE,jz);jB=X(g_,hl);jC=X(nb,hl);jD=X(rH,X(na,hl));hm=X(_I(X(aU,d3),fI),S);hn=_i(X(ap,d7),dK,S);ho=E(_I(X(F,X(iu,bo)),dU),S);hp=E(A(X(in,dG),dR),S);hq=_i(X(bK,X(cU,dG)),dS,S);dG=X(_I(X(io,bo),dT),S);bo=E(A(X(cT,dY),gD),S);dY=_h(X(aU,d9),fK,S);d9=X(_I(X(aH,nz),eM),S);aH=_i(X(g2,d_),eL,S);cU=E(A(d5,bN),S);hr=E(_I(bn,bL),S);hs=X(_I(d8,bO),S);ht=_i(X(aR,d6),bM,S);aR=E(A(di,gD),S);di=_f(aU,fK,S);aU=_i(X(il,ca),eM,S);ca=X(_I(qH,eL),S);hu=E(A(X(ex,nx),dT),S);dT=E(_I(X(ks,dI),dS),S);dS=X(_I(X(cd,k0),dR),S);dR=_i(X(cG,X(a7,dI)),dU,S);dU=_f(X(cT,bh),cM,S);bh=E(_I(_j(cj,be,hI),cj),S);cT=_i(X(bB,d2),fI,S);bB=X(_I(ea,dK),S);dI=E(_I(d6,bM),S);d6=E(A(X(cS,d8),bO),S);d8=_i(X(br,bn),bL,S);bn=X(_I(X(cm,d5),bN),S);d5=_f(dV,cM,S);cm=E(A(be,cj),S);bN=X(H(bA,fK),S);br=X(_I(by,gD),S);by=E(_I(bm,h_),S);bL=_h(cL,j3,S);cS=X(_I(cQ,cR),S);bO=X(H(aT,j2),S);bM=E(_I(X(qH,d_),eL),S);d_=E(A(X(cn,nz),eM),S);cn=_i(dX,cj,S);dX=X(G(X(dV,bS),cM),S);bS=_f(X(ax,aT),j2,S);aT=E(A(X(ax,cQ),cR),S);cQ=X(G(X(ax,cL),j3),S);cL=_i(X(ax,bm),h_,S);bm=E(_I(d7,dK),S);d7=E(A(X(bA,d3),fI),S);d3=_i(X(ap,be),cj,S);be=X(G(dW,cM),S);dW=_h(bI,j2,S);cM=E(_I(ld,cR),S);cj=X(H(bP,j3),S);bA=X(_I(cP,h_),S);dV=E(_I(X(ap,ea),dK),S);ea=E(A(X(d2,nt),fI),S);d2=X(H(dk,fK),S);dk=X(_I(d1,gD),S);d1=E(_I(X(ax,cP),h_),S);cP=_h(X(ax,bP),j3,S);bP=X(_I(X(ax,ld),cR),S);cR=X(H(X(ax,bI),j2),S);bI=E(_I(g2,eL),S);g2=E(A(X(il,hD),eM),S);il=_a(_f(bj,cN,aE),E(_I(X(an,dj),iL),eX),_i(gT,ak,aj),X(_I(X(cN,mz),jZ),al),hm);cN=_a(E(A(oQ,X(ez,ao)),X(de,dD)),_i(bk,de,aC),X(_I(iC,ak),aj),X(_I(X(de,kr),gv),al),aU);iC=_a(E(_I(cX,lj),aV),X(_I(X(ar,j9),X(ez,cf)),X(lj,dC)),X(_I(aN,ak),aj),E(_I(X(lj,lx),fJ),al),d9);aN=_a(_i(hv,jo,iE),X(H(dz,ef),aW),_i(gQ,ak,aj),E(_I(X(ef,fj),fG),al),cT);iE=_a(_f(kK,cA,jK),_f(mk,X(f3,X(jO,hz)),X(cA,jL)),E(_I(X(fC,bK),ak),aj),E(_I(X(cA,iW),ck),aZ),hq);cA=_a(_i(cV,X(ff,X(nE,hB)),X(eo,kV)),X(H(kO,eo),kR),E(_I(iH,ak),aj),_h(_j(am,eo,iH),fC,aZ),dS);iH=_a(_i(cu,eO,aQ),E(_I(oZ,X(ok,ip)),X(eO,eW)),E(A(dg,ak),aj),X(_I(X(eO,mI),h2),al),hs);dg=_a(_i(oE,X(qA,jw),X(eN,eA)),E(_I(cx,eN),aX),E(A(ko,ak),aj),X(H(qA,fz),al),d8);jw=_a(X(G(kI,gK),hJ),_h(mj,_j(nC,eZ,hz),X(gK,kY)),_i(X(j1,iu),ak,aj),E(_I(X(gK,f1),j1),aZ),ho);gK=_a(E(_I(eH,X(fe,X(nD,hB))),X(gJ,f5)),E(A(jF,gJ),f8),X(_I(X(gw,ex),ak),aj),E(_I(X(gJ,ma),gw),aZ),hu);gJ=_a(E(A(bi,c5),aE),_h(oY,X(om,du),gE),X(_I(fS,ak),aj),X(_I(X(c5,kd),h5),al),cU);fS=_a(_f(X(d,lk),X(el,X(on,lk)),hF),X(G(bW,bp),aC),_i(iz,ak,aj),X(_I(X(bp,dl),fH),al),dI);iz=_a(X(G(bc,ka),aA),_f(jB,lO,X(ka,bu)),E(A(iY,ak),aj),_f(X(am,X(ka,iY)),eK,al),bo);iY=_a(X(G(oz,lz),mG),_h(bl,cO,aD),E(A(X(a9,ky),ak),aj),E(A(X(ik,jk),gz),al),dU);cO=_a(X(H(bc,cB),aA),_i(X(g_,fY),lO,X(cB,bu)),E(A(qY,ak),aj),_f(g_,eK,al),aR);g_=_a(E(A(oz,X(i8,kE)),rm),_f(bl,bd,aD),E(_I(ej,ak),aj),E(A(a5,gz),al),d5);a5=_a(E(A(bc,gH),aA),E(A(pg,jA),X(gH,bu)),_f(mw,ak,aj),X(G(i1,dt),al),hn);i1=_a(X(G(oI,eF),rh),X(_I(bl,eP),aD),_f(X(au,eI),ak,aj),_i(X(eP,ha),jV,al),ca);ha=_a(_h(dB,o0,aQ),X(H(X(ar,j8),iX),X(kH,iU)),_h(lI,ak,aj),_f(qj,eK,al),aH);iX=_a(_f(X(ar,ii),jt,qK),X(G(dA,j7),aX),_h(g5,ak,aj),E(A(X(j7,ku),gz),al),bB);g5=_a(_h(kM,bJ,hH),X(H(mq,X(fa,X(hw,hz))),X(bJ,jH)),X(G(X(gw,io),ak),aj),E(A(X(bJ,lH),gw),aZ),dG);bJ=_a(X(_I(iF,X(gb,X(fb,X(hB,iF)))),X(bq,k1)),X(_I(kJ,bq),kQ),X(H(X(nB,cG),ak),aj),E(A(X(bq,i5),j1),aZ),dR);bq=_a(X(_I(a4,j_),aV),_i(lk,o9,ij),X(H(dn,ak),aj),_i(X(j_,mM),fH,al),ht);dn=_a(X(G(X(an,oB),X(ol,du)),oW),_h(bD,j5,aW),X(G(ix,ak),aj),_i(X(j5,lM),h5,al),bn);\
ix=_a(_i(kL,cq,kT),_f(dv,_j(k3,jN,hz),X(cq,kW)),_f(X(fC,in),ak,aj),_f(X(k3,X(f2,go)),fC,aZ),hp);cq=_a(X(H(iG,_j(hL,jP,X(hB,iG))),X(fM,jM)),E(_I(kN,fM),kX),_f(X(fC,ks),ak,aj),E(A(X(fM,dN),ck),aZ),dT);ck=_a(_f(bV,j6,aA),E(_I(X(d,oE),o7),iT),_h(gV,ak,aj),X(G(X(j6,X(am,gV)),fz),al),hr);gV=_a(_i(X(an,oC),X(hC,ip),i6),X(H(bX,bw),aD),_h(bE,ak,aj),_i(X(bw,mF),h2,al),d6);bE=_a(_i(bj,gO,aE),_f(g8,pf,X(gO,bt)),X(H(X(bC,jJ),ak),aj),E(A(X(aK,i0),fJ),al),dY);gO=_a(_f(lf,ly,g4),_f(bk,fl,aC),X(G(X(pY,hI),ak),aj),E(A(X(eT,iV),fG),al),bh);ip=_a(X(_I(bj,gN),aE),_i(iM,pf,pI),X(H(bC,ak),aj),E(_I(gl,fJ),al),di);iM=_a(_i(lf,X(n9,X(ap,kS)),X(aw,g4)),_h(bk,X(aw,fl),aC),X(H(pY,ak),aj),E(A(X(ly,hj),fG),al),cm);g4=_a(E(A(bj,pk),aE),E(_I(X(iL,fT),X(an,c1)),X(b_,eX)),_i(ed,ak,aj),X(_I(X(am,X(ed,pk)),gv),al),bN);iL=_a(_h(X(aG,oQ),ao,X(lB,dD)),X(G(bk,lB),aC),X(_I(qn,ak),aj),X(_I(_j(am,lB,qn),jZ),al),d3);ao=_a(E(A(cX,li),aV),_h(cf,oR,X(li,dC)),_i(eR,ak,aj),E(_I(_j(am,li,eR),fG),al),cn);cf=_a(E(_I(oV,X(fT,jo)),X(ef,g0)),X(G(dz,eQ),aW),X(_I(pU,ak),aj),E(_I(rv,fJ),al),d2);jo=_a(X(G(bV,bF),aA),_f(X(ki,X(dr,iS)),cs,iS),E(_I(ki,ak),aj),E(A(X(am,X(bF,ki)),oo),al),cS);iS=_a(X(H(X(eB,cl),X(ar,gC)),X(gI,eG)),_h(bX,gI,aD),E(A(cc,ak),aj),_f(eB,hU,al),cj);eB=_a(X(_I(cu,lR),aQ),_i(X(ok,np),oN,X(eW,lR)),E(A(i2,ak),aj),X(H(X(lR,X(am,i2)),fz),al),cQ);i2=_a(E(A(X(an,h6),_j(nF,jR,nr)),X(lQ,eA)),E(A(cx,lQ),aX),E(A(g1,ak),aj),_i(_j(am,lQ,g1),h2,al),bP);g1=_a(_f(a4,h8,aV),E(_I(iK,X(ar,ib)),oX),X(_I(kk,ak),aj),E(_I(X(iK,ms),ot),al),by);iK=_a(E(A(qX,X(ar,fL)),X(en,cw)),_i(bD,cw,aW),X(_I(qC,ak),aj),E(A(dP,h0),al),dW);dP=_a(_f(bi,pj,aE),_f(X(om,nj),X(an,ic),X(gE,b_)),X(_I(iw,ak),aj),X(_I(X(am,X(pj,iw)),fH),al),bS);iw=_a(_f(X(an,gB),X(on,no),X(b_,hF)),_i(bW,pl,aC),_i(iJ,ak,aj),X(_I(X(am,X(pl,iJ)),h5),al),d1);iJ=_a(X(G(dB,cD),aQ),E(_I(X(cr,X(nG,nh)),X(an,j8)),X(cD,dE)),E(A(X(mA,ga),ak),aj),_i(X(cD,mL),jV,al),bM);cD=_a(X(G(X(an,ii),X(gj,X(bZ,ec))),X(ow,fi)),_h(dA,ow,aX),E(_I(dq,ak),aj),X(H(X(bZ,X(f2,mo)),dt),al),dV);dq=_a(X(_I(bc,fp),aA),X(_I(jB,X(ar,im)),X(fp,bu)),E(_I(mt,ak),aj),E(A(X(fp,mv),gz),al),bm);jB=_a(_f(oH,lz,X(j,mG)),E(A(bl,ik),aD),E(A(ky,ak),aj),_h(i8,eK,al),bI);i8=_a(E(_I(bc,hK),aA),X(_I(X(kF,rR),X(an,kf)),X(hK,bu)),_f(ga,ak,aj),X(_I(X(jA,hl),jV),al),br);jA=_a(_h(X(an,h7),X(fq,eF),X(es,rh)),_i(bl,pK,aD),_f(eI,ak,aj),X(G(rd,dt),al),be);eF=_a(E(_I(dB,lp),aQ),X(H(q8,X(an,oJ)),iU),_f(ls,ak,aj),E(_I(X(lp,X(am,ls)),gz),al),dX);iU=_a(E(_I(X(d,lO),X(kF,jt)),X(kH,qK)),_i(dA,oS,aX),_f(qO,ak,aj),_f(q9,eK,al),dk);jt=_a(X(H(bi,gF),aE),X(G(X(iP,hk),X(ar,ic)),X(ct,gF)),X(H(me,ak),aj),E(A(iP,h0),al),bO);iP=_a(X(H(X(iQ,kG),X(ar,gB)),X(eY,ey)),E(_I(bW,eY),aC),X(H(pS,ak),aj),E(_I(iQ,ot),al),bA);iQ=_a(X(H(a4,X(j_,b_)),aV),_i(X(n2,no),oK,X(b_,ij)),X(H(fP,ak),aj),_i(X(o9,i4),h5,al),cL);i4=_a(_i(X(an,fL),X(ol,nj),X(oW,b_)),E(_I(bD,ph),aW),X(G(iA,ak),aj),_i(X(am,X(ph,iA)),fH,al),cR);iA=_a(E(A(cu,er),aQ),E(_I(X(dp,eb),X(ar,ie)),X(eW,er)),_f(qx,ak,aj),_f(dp,hU,al),bL);dp=_a(_i(X(iO,js),oy,X(eu,eA)),X(_I(cx,eu),aX),_h(l3,ak,aj),E(A(iO,oo),al),cM);iO=_a(_h(bV,X(j6,es),aA),X(G(X(nZ,nr),X(an,bg)),X(es,iT)),_h(o2,ak,aj),X(_I(X(o7,rP),h2),al),aT);iT=_a(_f(X(an,gC),X(hC,np),X(es,i6)),X(G(bX,pJ),aD),_h(qS,ak,aj),X(G(_j(am,pJ,qS),fz),al),cP);i6=_a(X(H(cX,c2),aV),X(G(X(fo,X(nH,nh)),X(an,j9)),X(c2,dC)),X(H(iy,ak),aj),X(_I(X(c2,km),gv),al),d_);iy=_a(X(H(X(an,h9),X(nI,X(c4,ec))),X(lg,f9)),E(_I(dz,lg),aW),X(H(X(fO,gT),ak),aj),_i(X(lg,mE),jZ,al),ea);gT=_a(_i(bj,aK,aE),_f(g8,X(ar,dj),X(aK,bt)),X(G(dL,ak),aj),E(_I(X(aK,kv),fG),al),d7);g8=_a(_h(oO,ly,iV),_f(bk,oU,aC),X(G(py,ak),aj),E(A(X(oU,kt),fJ),al),g2);iV=_a(E(_I(bj,hb),aE),X(_I(kC,jj),X(bt,hb)),X(_I(pp,ak),aj),X(G(X(mz,hb),jY),an),hm);hb=_a(X(H(hf,pH),X(ch,dD)),X(H(bk,ch),aC),_i(iB,ak,aj),X(G(X(ch,kr),hZ),an),aU);iB=_a(_f(cX,gX,aV),E(A(rL,jD),X(gX,dC)),_i(lv,ak,aj),_f(X(lx,gX),bx,an),d9);gX=_a(E(_I(X(aI,hc),bf),iD),_i(dz,bY,aW),X(_I(ps,ak),aj),_f(X(bY,fj),fF,an),cT);iD=_a(E(_I(kK,gm),jK),X(G(X(eh,mk),X(jO,X(nL,fV))),X(gm,jL)),E(A(X(fE,bK),ak),aj),_f(X(gm,iW),lb,aM),hq);iW=_a(E(A(X(eh,cV),_j(ff,nP,bR)),X(lm,kV)),_i(kO,lm,kR),E(A(iI,ak),aj),E(_I(X(lm,X(am,iI)),fE),aM),dS);iI=_a(X(H(cu,cZ),aQ),X(_I(X(az,mY),lN),qg),E(_I(i3,ak),aj),X(G(X(cZ,mI),jU),an),hs);i3=_a(_h(i_,em,X(cW,eA)),_f(cx,cW,aX),E(_I(fd,ak),aj),X(_I(X(am,X(cW,fd)),gt),an),d8);i_=_a(X(_I(kI,bQ),hJ),X(H(X(eh,mj),_j(eZ,nJ,fV)),X(bQ,kY)),X(_I(X(jX,iu),ak),aj),_f(X(bQ,f1),jX,aM),ho);bQ=_a(X(_I(X(d,cF),X(fe,X(nN,bR))),X(gP,f5)),_h(jF,gP,f8),_i(X(bb,ex),ak,aj),_f(X(gP,ma),bb,aM),hu);gP=_a(_h(bi,gZ,aE),_i(X(az,mX),_j(gi,gg,a_),X(ct,gZ)),_i(lu,ak,aj),X(G(X(kd,gZ),h3),an),cU);gZ=_a(X(G(X(h_,dJ),_j(jQ,nR,kb)),X(cY,ey)),X(_I(bW,cY),aC),X(_I(pQ,ak),aj),X(G(X(cY,dl),gu),an),dI);dl=_a(X(_I(bc,is),aA),_i(jC,ne,mi),E(_I(iZ,ak),aj),E(A(_j(am,is,iZ),fD),an),bo);iZ=_a(E(A(kB,lA),X(lZ,aP)),E(A(bl,lZ),aD),E(_I(X(a9,kx),ak),aj),_h(X(ce,jk),gy,an),dU);jk=_a(X(H(bc,mU),aA),X(G(X(nb,fY),ne),X(mi,aF)),E(_I(q0,ak),aj),E(_I(nb,fD),an),aR);fY=_a(E(_I(kB,X(fk,kE)),jh),_f(bl,rx,aD),E(A(X(au,kx),ak),aj),_h(X(lA,fX),gy,an),d5);jh=_a(_h(bc,kh,aA),_i(kD,jz,X(kh,bu)),_h(mx,ak,aj),_i(q2,eg,an),hn);jz=_a(_f(jb,X(fq,jr),X(aO,aP)),X(G(bl,aO),aD),_h(ra,ak,aj),X(H(i7,jW),an),ca);i7=_a(E(A(dB,ba),aQ),_f(X(az,jm),et,qJ),_f(gU,ak,aj),E(A(qi,fD),an),aH);gU=_a(X(H(rD,ju),X(l_,fi)),X(_I(dA,l_),aX),_f(g6,ak,aj),_h(X(l_,ku),gy,an),bB);g6=_a(E(A(kM,gL),hH),_h(cF,X(nM,X(fa,fV)),X(gL,jH)),X(H(X(bb,io),ak),aj),_h(X(gL,lH),bb,aM),dG);cF=_a(E(_I(X(eh,iF),X(nQ,X(fb,bR))),X(ln,k1)),X(G(kJ,ln),kQ),X(G(X(ge,cG),ak),aj),_h(X(ln,i5),jX,aM),dR);i5=_a(X(G(a4,cg),aV),E(A(X(aG,hg),df),X(eV,cg)),X(G(pr,ak),aj),X(H(X(cg,mM),gu),an),ht);df=_a(_f(X(az,kz),_j(i,co,ji),X(en,gY)),E(A(bD,gY),aW),X(H(pv,ak),aj),X(H(X(lM,gY),h3),an),bn);gY=_a(X(H(kL,ay),kT),X(G(X(eh,dv),_j(jN,nK,fV)),X(ay,kW)),_h(d0,ak,aj),E(A(X(am,X(ay,d0)),fE),aM),hp);fV=_a(E(A(X(eh,iG),X(nO,X(jP,bR))),X(cI,jM)),_f(kN,cI,kX),_h(X(fE,ks),ak,aj),_h(X(cI,dN),lb,aM),dT);dN=_a(E(_I(bV,fh),aA),X(_I(X(aG,mW),jq),qI),_f(lJ,ak,aj),_i(X(am,X(fh,lJ)),gt,an),hr);jq=_a(E(A(ja,X(co,jd)),rl),_i(bX,fr,aD),_f(q3,ak,aj),X(H(X(fr,mF),jU),an),d6);ja=_a(X(H(bj,l0),aE),_i(jx,nd,X(bt,l0)),X(G(X(bz,jJ),ak),aj),_h(X(aL,i0),bx,an),dY);i0=_a(_i(jc,ke,g3),E(_I(bk,dm),aC),X(H(X(pZ,hI),ak),aj),_h(X(eT,qM),fF,an),bh);g3=_a(X(_I(bj,ry),aE),X(G(rN,nd),hY),X(G(bz,ak),aj),_f(X(gl,jv),bx,an),di);jv=_a(X(_I(jc,X(ke,X(hD,aF))),rz),_h(bk,X(dD,rz),aC),X(G(pZ,ak),aj),_h(X(ke,hj),fF,an),cm);jc=_a(_h(bj,aS,aE),X(_I(X(fT,X(kC,jj)),X(az,kC)),X(bt,aS)),X(_I(lr,ak),aj),X(H(rA,hZ),an),bN);jj=_a(X(H(mT,X(jS,X(k4,qr))),X(dD,mR)),X(_I(bk,mR),aC),_i(qm,ak,aj),X(H(jg,jY),an),d3);jg=_a(E(A(cX,mV),aV),E(A(X(ez,jD),X(aG,rL)),X(dC,mV)),X(_I(pz,ak),aj),_f(rH,fF,an),cn);jD=_a(E(A(X(d,nd),X(fT,bf)),X(bY,rJ)),X(G(dz,rM),aW),_i(pV,ak,aj),_f(rQ,bx,an),d2);bf=_a(X(_I(bV,da),aA),X(_I(X(dr,X(kj,iR)),X(aI,mW)),iR),E(A(kj,ak),aj),_f(X(am,X(da,kj)),oq,an),cS);iR=_a(E(A(X(qU,cl),X(aI,kA)),X(f7,eG)),E(A(bX,f7),aD),E(_I(mb,ak),aj),E(A(qU,hW),an),cj);cl=_a(X(G(cu,rr),aQ),E(_I(jl,mY),X(qg,dd)),E(_I(gW,ak),aj),X(_I(mZ,gt),an),cQ);jl=_a(X(H(fW,jp),X(eA,mP)),_h(cx,mP,aX),E(_I(mc,ak),aj),X(G(rG,jU),an),bP);jp=_a(E(_I(a4,l2),aV),X(G(qu,X(aI,hg)),qf),_i(iv,ak,aj),_h(iN,ou,an),by);iN=_a(X(H(X(q6,g9),X(aI,kz)),X(en,f4)),X(H(bD,f4),aW),_i(qD,ak,aj),_f(q6,a6,an),dW);g9=_a(E(_I(bi,cH),aE),X(G(X(i9,hk),mX),X(ct,cH)),_i(pu,ak,aj),X(H(i9,gu),an),bS);i9=_a(X(G(he,X(jf,kG)),X(ey,mQ)),X(H(bW,mQ),aC),X(_I(ql,ak),aj),X(H(jf,h3),an),d1);jf=_a(X(_I(dB,gk),aQ),X(_I(X(cr,X(hP,oT)),X(d,jb)),X(gk,dE)),E(_I(q_,ak),aj),X(H(X(gk,mL),jW),an),bM);jb=_a(_f(hd,X(gj,X(nT,ih)),X(f6,fi)),E(A(dA,f6),aX),E(A(mn,ak),aj),X(_I(X(am,X(f6,mn)),eg),an),dV);hd=_a(X(G(bc,lY),aA),_h(jC,na,X(j,mi)),E(A(mu,ak),aj),_h(X(lY,mv),gy,an),bm);jC=_a(_i(jn,lA,X(ce,aP)),_h(bl,ce,aD),E(_I(kx,ak),aj),E(_I(fk,fD),an),bI);jn=_a(_f(bc,mO,aA),E(_I(X(kF,jy),X(aG,kD)),X(bu,mO)),_h(mB,ak,aj),X(H(rE,jW),an),br);jy=_a(X(H(mS,jr),X(aP,mN)),X(H(bl,mN),aD),_h(mC,ak,aj),_i(X(mC,X(am,mN)),eg,an),be);jr=_a(E(_I(dB,X(ba,k2)),aQ),_i(X(fq,et),jm,X(qJ,k2)),_h(gM,ak,aj),_f(X(qi,nA),gy,an),dX);jm=_a(E(A(X(aG,rD),X(kF,ju)),X(fi,m_)),_i(dA,m_,aX),_h(qQ,ak,aj),E(_I(rK,fD),an),dk);ju=_a(_i(bi,dM,aE),E(_I(X(qV,hk),X(aI,mX)),X(ct,dM)),X(G(mf,ak),aj),_f(qV,a6,an),bO);hk=_a(E(A(X(qF,kG),X(aI,he)),X(ey,gf)),_f(bW,gf,aC),X(G(pR,ak),aj),_h(qF,ou,an),bA);he=_a(_i(a4,ru,aV),E(_I(X(ms,gs),hg),X(eV,ru)),X(G(o4,ak),aj),X(G(gs,h3),an),cL);hg=_a(_h(kz,ji,X(en,mK)),_f(bD,mK,aW),X(H(pX,ak),aj),X(G(cC,gu),an),cR);ji=_a(_h(cu,fR,aQ),X(G(X(eU,eb),X(aI,mY)),X(eW,fR)),_h(qz,ak,aj),E(A(eU,hW),an),bL);eb=_a(_h(X(qk,js),X(aI,fW),X(gG,eA)),X(G(cx,gG),aX),_f(pP,ak,aj),_f(qk,oq,an),cM);fW=_a(E(A(bV,rs),aA),_f(je,mW,rt),_f(cK,ak,aj),X(H(rF,jU),an),aT);je=_a(X(G(kA,jd),X(rl,dd)),X(_I(bX,rq),aD),_f(fZ,ak,aj),_i(rw,gt,an),cP);jd=_a(_i(cX,lG,aV),_f(X(nS,X(fo,oT)),X(d,hf),X(lG,dC)),X(G(pE,ak),aj),X(G(X(lG,km),hZ),an),d_);hf=_a(_h(hc,X(hO,X(c4,ih)),X(f9,l1)),_f(dz,l1,aW),X(G(X(fO,pp),ak),aj),X(H(X(l1,mE),jY),an),ea);hc=_a(X(H(bj,aL),aE),_i(jx,rI,X(bt,aL)),X(H(o5,ak),aj),_f(X(aL,kv),fF,an),d7);jx=_a(X(_I(hh,ke),qM),E(_I(bk,pO),aC),X(H(pA,ak),aj),_h(X(pO,kt),bx,an),g2);hh=_a(E(_I(bj,fv),aE),X(G(dj,pd),X(bt,fv)),_i(po,ak,aj),E(A(X(fv,mz),j0),al),hm);hm=_a(_i(ig,pF,qq),X(H(bk,fQ),aC),X(_I(p4,ak),aj),E(A(X(fQ,kr),ds),al),aU);aU=_a(_f(cX,lV,aV),E(A(X(od,e9),X(l,j9)),X(lV,dC)),X(_I(lw,ak),aj),_i(X(lx,lV),gA,al),d9);d9=_a(_f(X(nX,nk),X(l,h9),p5),_i(dz,e8,aW),_i(pt,ak,aj),_i(X(e8,fj),bU,al),cT);cT=_a(E(_I(kK,p7),jK),X(H(X(aM,mk),_j(jO,k7,hy)),X(p7,jL)),E(_I(qh,ak),aj),_i(X(k7,qv),op,aZ),hq);hq=_a(E(_I(X(aM,cV),X(ff,X(gc,jE))),X(gR,kV)),_i(kO,gR,kR),E(_I(X(fB,cd),ak),aj),X(G(X(cd,X(gc,jI)),fB),aZ),dS);dS=_a(X(H(cu,dZ),aQ),X(G(X(az,ie),pa),eJ),E(A(q4,ak),aj),E(A(X(dZ,mI),aY),al),hs);hs=_a(E(A(ox,X(nY,e_)),qp),_f(cx,fw,aX),E(A(kq,ak),aj),_f(X(am,X(fw,kq)),db,al),d8);d8=_a(X(_I(kI,l8),hJ),X(G(X(aM,mj),_j(eZ,hx,hy)),X(l8,kY)),_i(X(lc,iu),ak,aj),_i(X(f1,l8),lc,aZ),ho);ho=_a(_i(X(aM,eH),X(nV,X(fe,jE)),X(lT,f5)),_h(jF,lT,f8),X(_I(X(h1,ex),ak),aj),_i(X(lT,ma),h1,aZ),hu);hu=_a(_h(bi,qe,aE),X(H(oM,X(n1,dw)),X(aJ,qd)),X(_I(o6,ak),aj),E(A(X(kd,qe),h4),al),cU);cU=_a(X(_I(X(aG,gB),X(oe,e_)),X(aJ,qa)),X(_I(bW,gq),aC),_i(mD,ak,aj),E(A(rk,ei),al),dI);dI=_a(X(_I(bc,kg),aA),X(_I(l7,lP),X(kg,bu)),E(A(qZ,ak),aj),X(H(_j(am,kg,qZ),fA),al),bo);bo=_a(_h(le,nc,mH),E(A(bl,fs),aD),E(A(at,ak),aj),X(_I(rC,gx),al),dU);\
dU=_a(X(H(bc,ir),aA),X(_I(lP,X(og,X(ax,kU))),X(ir,bu)),E(A(X(as,kw),ak),aj),X(G(X(l7,hl),fA),al),aR);aR=_a(_f(le,rO,rn),_f(bl,dh,aD),E(_I(it,ak),aj),_i(rB,gx,al),d5);d5=_a(_h(bc,dQ,aA),X(H(im,pc),qo),_f(qR,ak,aj),_h(X(k5,X(eS,mo)),hV,al),hn);hn=_a(E(_I(ia,pG),ri),X(G(bl,cE),aD),_f(re,ak,aj),E(_I(X(k8,rj),la),al),ca);ca=_a(E(A(dB,pn),aQ),_h(X(n4,e9),X(l,j8),X(pn,dE)),_h(pq,ak,aj),X(H(X(q8,X(qj,f_)),fA),al),aH);aH=_a(X(_I(X(oi,nk),X(l,ii)),qL),X(_I(dA,fu),aX),_h(mm,ak,aj),X(_I(X(fu,ku),gx),al),bB);bB=_a(E(A(kM,lS),hH),_f(X(aM,mq),_j(fa,nU,hy),X(jH,lS)),X(G(X(h1,io),ak),aj),X(_I(X(lH,lS),h1),aZ),dG);dG=_a(E(A(X(aM,iF),X(fb,X(k_,jE))),X(p6,k1)),X(G(kJ,p6),kQ),X(H(g7,ak),aj),X(_I(X(k_,rf),lc),aZ),dR);dR=_a(X(G(a4,d4),aV),_h(X(aG,ib),o_,bG),X(H(qW,ak),aj),E(_I(X(d4,mM),ei),al),ht);ht=_a(E(_I(oB,X(n7,e_)),X(aJ,qb)),E(A(bD,qc),aW),X(G(px,ak),aj),E(_I(X(lM,qc),h4),al),bn);bn=_a(X(H(kL,pL),kT),X(H(X(aM,dv),_j(jN,k6,hy)),X(pL,kW)),_f(X(fB,in),ak,aj),X(H(X(k6,go),fB),aZ),hp);hp=_a(E(_I(X(aM,iG),X(jP,X(k9,jE))),X(p9,jM)),_f(kN,p9,kX),_f(fU,ak,aj),X(_I(X(k9,fn),op),aZ),dT);dT=_a(E(_I(bV,cJ),aA),X(G(X(aG,bg),pb),X(cJ,eC)),_h(lK,ak,aj),_h(X(lK,X(am,cJ)),db,al),hr);hr=_a(E(A(oC,X(n5,e_)),X(fx,eG)),_i(bX,fx,aD),_h(my,ak,aj),E(_I(q5,aY),al),d6);d6=_a(X(H(bj,lU),aE),X(_I(l6,pe),p_),X(H(fg,ak),aj),X(_I(ee,gA),al),dY);dY=_a(X(H(oD,nf),ml),E(_I(bk,ft),aC),X(G(X(l5,hI),ak),aj),X(_I(X(eT,qN),bU),al),bh);bh=_a(X(_I(bj,X(aq,lU)),aE),X(_I(pe,X(n_,X(ax,kP))),X(aq,p_)),X(H(lh,ak),aj),X(_I(X(l6,mr),gA),al),di);di=_a(X(G(oD,X(nq,nf)),X(aq,ml)),_h(bk,pM,aC),X(H(l5,ak),aj),_i(bT,bU,al),cm);cm=_a(_h(bj,l9,aE),_i(X(oj,kZ),c1,X(bt,l9)),_i(lq,ak,aj),E(A(qt,ds),al),bN);bN=_a(_i(j4,X(n0,nw),X(aJ,qq)),X(_I(bk,X(aJ,fQ)),aC),X(_I(X(au,p4),ak),aj),E(A(X(pF,hj),j0),al),d3);d3=_a(E(A(cX,lW),aV),E(_I(X(od,nw),X(an,oR)),X(lW,dC)),_i(pB,ak,aj),X(_I(X(lW,X(am,pB)),bU),al),cn);cn=_a(_h(X(an,oV),X(nX,kZ),X(e8,av)),X(G(dz,rp),aW),X(_I(pW,ak),aj),X(_I(_j(am,pW,rp),gA),al),d2);d2=_a(X(_I(bV,c_),aA),X(H(X(an,cs),X(hM,X(hQ,X(e9,jG)))),X(c_,eC)),E(_I(lL,ak),aj),X(_I(X(am,X(c_,lL)),os),al),cS);cS=_a(E(A(X(l,gC),X(eq,X(hS,nl))),X(dO,eG)),E(A(bX,dO),aD),E(A(hG,ak),aj),X(H(X(fc,X(eq,fm)),hX),al),cj);cj=_a(X(G(cu,_j(bi,aJ,dZ)),aQ),E(_I(X(oc,nv),ie),X(ek,eJ)),E(A(X(as,q4),ak),aj),_f(X(lN,X(pa,mZ)),db,al),cQ);cQ=_a(X(H(h6,X(nY,kU)),X(ek,qp)),_h(cx,gd,aX),E(A(md,ak),aj),E(_I(X(gd,X(am,md)),aY),al),bP);bP=_a(E(_I(a4,ew),aV),X(_I(oL,X(oL,X(qs,ms))),X(eV,ew)),X(_I(kl,ak),aj),_i(qs,ov,al),by);by=_a(X(G(X(l,fL),X(hE,ep)),X(en,aB)),X(H(bD,aB),aW),X(_I(qE,ak),aj),X(_I(_j(am,aB,qE),jT),al),dW);dW=_a(E(_I(bi,fy),aE),X(H(X(n1,kP),ic),qd),X(_I(mh,ak),aj),E(A(X(am,X(fy,mh)),ei),al),bS);bS=_a(X(_I(gB,X(oe,ns)),qa),X(H(bW,lX),aC),_i(rg,ak,aj),E(A(X(lX,X(am,rg)),h4),al),d1);d1=_a(X(_I(dB,gp),aQ),_i(X(hA,X(cr,ni)),j8,X(gp,dE)),E(A(X(mA,q1),ak),aj),E(_I(X(gp,mL),la),al),bM);bM=_a(E(_I(ii,_j(gj,eE,nn)),X(hT,fi)),E(A(dA,hT),aX),E(_I(qw,ak),aj),_f(X(eE,mo),hV,al),dV);dV=_a(X(G(bc,bs),aA),_f(l7,X(l,im),X(bs,bu)),E(_I(kw,ak),aj),X(_I(X(bs,mv),gx),al),bm);bm=_a(X(H(oG,nc),X(j,mH)),_h(bl,lD,aD),E(A(mJ,ak),aj),X(G(X(kE,rO),fA),al),bI);bI=_a(_f(bc,X(ek,dQ),aA),E(A(X(oh,nu),kf),X(ek,qo)),_f(q1,ak,aj),E(A(X(pc,hl),la),al),br);br=_a(_i(h7,X(n6,ny),ro),X(H(bl,X(aP,ro)),aD),_f(gh,ak,aj),_h(X(pG,fX),hV,al),be);be=_a(E(_I(dB,lE),aQ),X(_I(f_,oJ),X(lE,dE)),_f(kc,ak,aj),X(_I(X(lE,X(am,kc)),gx),al),dX);dX=_a(_h(X(d,lP),X(oi,nu),X(ng,qL)),_i(dA,pm,aX),_f(qP,ak,aj),X(G(X(am,X(pm,qP)),fA),al),dk);dk=_a(_i(bi,bH,aE),_h(X(l,ic),X(dF,X(gi,nm)),X(ct,bH)),X(H(mg,ak),aj),X(_I(_j(am,bH,mg),jT),al),bO);bO=_a(E(A(oA,_j(oA,qG,kG)),X(ey,cb)),_f(bW,cb,aC),X(H(pT,ak),aj),_i(qG,ov,al),bA);bA=_a(_i(a4,pN,aV),E(_I(X(n3,ns),ib),X(aJ,bG)),X(H(mp,ak),aj),E(_I(q7,h4),al),cL);cL=_a(_h(fL,X(n7,kP),qb),_f(bD,kn,aW),X(G(l4,ak),aj),E(_I(X(l4,X(am,kn)),ei),al),cR);cR=_a(_h(cu,lC,aQ),X(_I(X(l,ie),X(nW,X(hR,nl))),X(eW,lC)),_f(qy,ak,aj),X(H(_j(am,lC,qy),hX),al),bL);bL=_a(_f(oF,X(qB,X(oF,js)),X(ll,eA)),X(G(cx,ll),aX),_h(fN,ak,aj),X(_I(qB,os),al),cM);cM=_a(E(A(bV,iq),aA),_h(X(of,kU),bg,X(iq,eC)),_h(o3,ak,aj),E(A(X(pb,rP),aY),al),aT);aT=_a(X(_I(gC,X(n5,nv)),X(lF,eG)),X(_I(bX,lF),aD),_h(qT,ak,aj),_h(_j(am,lF,qT),db,al),cP);cP=_a(_i(cX,gr,aV),_h(X(fo,X(hN,ni)),j9,X(gr,dC)),X(H(pD,ak),aj),E(A(X(gr,km),ds),al),d_);d_=_a(E(A(h9,_j(c4,eD,nn)),X(f9,gn)),_f(dz,gn,aW),X(H(X(fO,po),ak),aj),E(_I(X(gn,mE),j0),al),ea);ea=_a(X(H(bj,dH),aE),X(_I(l6,X(l,dj)),X(bt,dH)),X(G(lt,ak),aj),_i(dc,bU,al),d7);d7=_a(X(G(oP,nf),qN),E(_I(bk,gS),aC),X(G(pC,ak),aj),X(_I(X(gS,kt),gA),al),g2);ob(0,0)=il;ob(0,1)=cN;ob(0,2)=iC;ob(0,3)=aN;ob(0,4)=iE;ob(0,5)=cA;ob(0,6)=iH;ob(0,7)=dg;ob(0,8)=jw;ob(0,9)=gK;ob(0,10)=gJ;ob(0,11)=fS;ob(0,12)=iz;ob(0,13)=iY;ob(0,14)=cO;ob(0,15)=g_;ob(0,16)=a5;ob(0,17)=i1;ob(0,18)=ha;ob(0,19)=iX;ob(0,20)=g5;ob(0,21)=bJ;ob(0,22)=bq;ob(0,23)=dn;ob(0,24)=ix;ob(0,25)=cq;ob(0,26)=ck;ob(0,27)=gV;ob(0,28)=bE;ob(0,29)=gO;ob(0,30)=ip;ob(0,31)=iM;ob(1,0)=g4;ob(1,1)=iL;ob(1,2)=ao;ob(1,3)=cf;ob(1,4)=jo;ob(1,5)=iS;ob(1,6)=eB;ob(1,7)=i2;ob(1,8)=g1;ob(1,9)=iK;ob(1,10)=dP;ob(1,11)=iw;ob(1,12)=iJ;ob(1,13)=cD;ob(1,14)=dq;ob(1,15)=jB;ob(1,16)=i8;ob(1,17)=jA;ob(1,18)=eF;ob(1,19)=iU;ob(1,20)=jt;ob(1,21)=iP;ob(1,22)=iQ;ob(1,23)=i4;ob(1,24)=iA;ob(1,25)=dp;ob(1,26)=iO;ob(1,27)=iT;ob(1,28)=i6;ob(1,29)=iy;ob(1,30)=gT;ob(1,31)=g8;ob(2,0)=iV;ob(2,1)=hb;ob(2,2)=iB;ob(2,3)=gX;ob(2,4)=iD;ob(2,5)=iW;ob(2,6)=iI;ob(2,7)=i3;ob(2,8)=i_;ob(2,9)=bQ;ob(2,10)=gP;ob(2,11)=gZ;ob(2,12)=dl;ob(2,13)=iZ;ob(2,14)=jk;ob(2,15)=fY;ob(2,16)=jh;ob(2,17)=jz;ob(2,18)=i7;ob(2,19)=gU;ob(2,20)=g6;ob(2,21)=cF;ob(2,22)=i5;ob(2,23)=df;ob(2,24)=gY;ob(2,25)=fV;ob(2,26)=dN;ob(2,27)=jq;ob(2,28)=ja;ob(2,29)=i0;ob(2,30)=g3;ob(2,31)=jv;ob(3,0)=jc;ob(3,1)=jj;ob(3,2)=jg;ob(3,3)=jD;ob(3,4)=bf;ob(3,5)=iR;ob(3,6)=cl;ob(3,7)=jl;ob(3,8)=jp;ob(3,9)=iN;ob(3,10)=g9;ob(3,11)=i9;ob(3,12)=jf;ob(3,13)=jb;ob(3,14)=hd;ob(3,15)=jC;ob(3,16)=jn;ob(3,17)=jy;ob(3,18)=jr;ob(3,19)=jm;ob(3,20)=ju;ob(3,21)=hk;ob(3,22)=he;ob(3,23)=hg;ob(3,24)=ji;ob(3,25)=eb;ob(3,26)=fW;ob(3,27)=je;ob(3,28)=jd;ob(3,29)=hf;ob(3,30)=hc;ob(3,31)=jx;ob(4,0)=hh;ob(4,1)=hm;ob(4,2)=aU;ob(4,3)=d9;ob(4,4)=cT;ob(4,5)=hq;ob(4,6)=dS;ob(4,7)=hs;ob(4,8)=d8;ob(4,9)=ho;ob(4,10)=hu;ob(4,11)=cU;ob(4,12)=dI;ob(4,13)=bo;ob(4,14)=dU;ob(4,15)=aR;ob(4,16)=d5;ob(4,17)=hn;ob(4,18)=ca;ob(4,19)=aH;ob(4,20)=bB;ob(4,21)=dG;ob(4,22)=dR;ob(4,23)=ht;ob(4,24)=bn;ob(4,25)=hp;ob(4,26)=dT;ob(4,27)=hr;ob(4,28)=d6;ob(4,29)=dY;ob(4,30)=bh;ob(4,31)=di;ob(5,0)=cm;ob(5,1)=bN;ob(5,2)=d3;ob(5,3)=cn;ob(5,4)=d2;ob(5,5)=cS;ob(5,6)=cj;ob(5,7)=cQ;ob(5,8)=bP;ob(5,9)=by;ob(5,10)=dW;ob(5,11)=bS;ob(5,12)=d1;ob(5,13)=bM;ob(5,14)=dV;ob(5,15)=bm;ob(5,16)=bI;ob(5,17)=br;ob(5,18)=be;ob(5,19)=dX;ob(5,20)=dk;ob(5,21)=bO;ob(5,22)=bA;ob(5,23)=cL;ob(5,24)=cR;ob(5,25)=bL;ob(5,26)=cM;ob(5,27)=aT;ob(5,28)=cP;ob(5,29)=d_;ob(5,30)=ea;ob(5,31)=d7;oa(0)=A(_e(O(il,cN),O(iC,aN),O(O(iE,cA),O(iH,dg)),O(O(O(jw,gK),O(gJ,fS)),O(O(iz,iY),O(cO,g_))),O(O(O(O(a5,i1),O(ha,iX)),O(O(g5,bJ),O(bq,dn))),O(O(O(ix,cq),O(ck,gV)),O(O(bE,gO),O(ip,iM))))),ab);oa(1)=A(_e(O(g4,iL),O(ao,cf),O(O(jo,iS),O(eB,i2)),O(O(O(g1,iK),O(dP,iw)),O(O(iJ,cD),O(dq,jB))),O(O(O(O(i8,jA),O(eF,iU)),O(O(jt,iP),O(iQ,i4))),O(O(O(iA,dp),O(iO,iT)),O(O(i6,iy),O(gT,g8))))),ab);oa(2)=A(_e(O(iV,hb),O(iB,gX),O(O(iD,iW),O(iI,i3)),O(O(O(i_,bQ),O(gP,gZ)),O(O(dl,iZ),O(jk,fY))),O(O(O(O(jh,jz),O(i7,gU)),O(O(g6,cF),O(i5,df))),O(O(O(gY,fV),O(dN,jq)),O(O(ja,i0),O(g3,jv))))),ab);oa(3)=A(_e(O(jc,jj),O(jg,jD),O(O(bf,iR),O(cl,jl)),O(O(O(jp,iN),O(g9,i9)),O(O(jf,jb),O(hd,jC))),O(O(O(O(jn,jy),O(jr,jm)),O(O(ju,hk),O(he,hg))),O(O(O(ji,eb),O(fW,je)),O(O(jd,hf),O(hc,jx))))),ab);oa(4)=A(_e(O(hh,hm),O(aU,d9),O(O(cT,hq),O(dS,hs)),O(O(O(d8,ho),O(hu,cU)),O(O(dI,bo),O(dU,aR))),O(O(O(O(d5,hn),O(ca,aH)),O(O(bB,dG),O(dR,ht))),O(O(O(bn,hp),O(dT,hr)),O(O(d6,dY),O(bh,di))))),ab);oa(5)=A(_e(O(cm,bN),O(d3,cn),O(O(d2,cS),O(cj,cQ)),O(O(O(bP,by),O(dW,bS)),O(O(d1,bM),O(dV,bm))),O(O(O(O(bI,br),O(be,dX)),O(O(dk,bO),O(bA,cL))),O(O(O(cR,bL),O(cM,aT)),O(O(cP,d_),O(ea,d7))))),ab);\
}while(0)
#endif
#ifndef S3B_H7_6C_Y22_1_Y23_0_H
#define S3B_H7_6C_Y22_1_Y23_0_H
#define S3B_H7_6C_Y22_1_Y23_0_N_CORNERS 6u
#define S3B_H7_6C_Y22_1_Y23_0_N_XOR 2868u
#define S3B_H7_6C_Y22_1_Y23_0_N_AND 1034u
#define S3B_H7_6C_Y22_1_Y23_0_N_OR 954u
#define S3B_H7_6C_Y22_1_Y23_0_N_NOT 1647u
#define S3B_H7_6C_Y22_1_Y23_0_N_OPS 4856u
#define S3B_H7_6C_Y22_1_Y23_0_EVAL(oa,ob) do{\
u16 aV,bc,aI,bd,aj,ak,ao,br,cj,aA,be,bU,dj,bV,aW,aw,aR,aX,aB,bs,dk,aJ,eq,au,ap,al,ck,an,bf,bJ,as,a5,am,aM,cM,hI,er,a6,bt,bu,cN,hJ,f5,cl,fe,cm,es,aK,bg,dl,dm,aY,aZ,bK,ff,at,dn,aN,f6,az,dp,aO,aq,aC,bL,kZ,f7,f8,aH,ar,aL,bh,cO,k0,aD,bw,bx,av,et,fg,bM,f9,cP,by,eu,bz,cn,co,ew,hK,hL,k1,f_,fh,fi,ex,bA,cq,ey,cr,ez,fj,bB,aS,cs,dq,jK,ct,bW,eA,hM,nu,jL,ax,aP,nv,nw,hN,dr,cu,nx,fk,ga,fl,eB,gb,cQ,fm,bN,cR,a7,aE,jM,ay,jN,cS,bi,bC,bX,ds,jO,k2,bD,eC,hO,a4,a9,cw,hP,gc,gd,hQ,fn,bj,ge,cx,eD,bE,cA,dt,aT,jP,jQ,du,aU,bk,dv,fo,bY,bO,bl,cT,k3,hR,eE,ny,nz,hS,cU,jR,k4,fp,gf,hT,bm,bZ,hU,b_,bn,gg,hV,jS,ca,k5,dw,bF,bo,hW,hX,cV,cW,k6,gh,cX,fq,fr,cY,bP,k7,k8,jT,jU,hY,cZ,jV,aQ,hZ,k9,jW,eF,gi,jX,nA,h0,bQ,eG,gj,eH,aF,jY,k_,la,gk,jZ,j0,dz,eI,dA,gl,eJ,c1,bG,a_,cb,gm,lb,j1,c2,gn,go,j2,dB,gp,dC,aG,eK,h1,lc,ld,c4,eL,gq,dD,dE,eM,le,h2,dF,eN,dG,fs,h3,h4,dH,j3,j4,ft,lf,j5,dI,lg,eO,lh,cc,eP,ba,cB,cC,bb,eQ,cD,fu,eR,c5,gr,fv,eS,c_,gs,eT,fw,eU,dJ,cd,dK,fx,nB,fy,cE,gt,fz,fA,dL,fB,cF,gu,h5,fC,bp,h6,nC,nD,li,dM,nE,j6,lj,lk,eV,ll,nF,gv,dN,dO,dP,h7,h8,eW,eX,nG,nH,nI,fD,nJ,fE,fF,gw,dQ,nK,j7,nL,lm,ln,fG,eY,da,gx,fH,fI,ce,h9,eZ,fJ,nM,nN,nO,e8,cG,gy,dR,dS,e9,nP,nQ,gz,nR,j8,lp,h_,j9,lq,lr,ia,ls,gA,ib,ic,cH,nS,nT,fK,nU,dT,nV,dU,dV,nW,dW,nX,dX,nY,nZ,gB,ie,n0,n1,n2,n3,n4,n5,n6,bR,n7,n9,n_,oc,od,oe,of,lt,og,oh,oi,oj,ok,ol,ig,om,on,oo,op,fL,ih,gC,oq,os,ot,ou,ii,gD,gE,j_,ij,lu,ka,gF,ik,kb,lv,lw,gG,kc,gH,fM,dY,fN,bq,bH,gI,bS,dZ,d0,d1,lx,kd,gJ,ke,ly,ov,ow,lz,ox,fO,kf,kg,oy,kh,db,ki,lA,gK,kj,lB,lC,fP,kk,kl,lD,lE,gL,km,kn,oz,il,oA,oB,oC,fQ,fR,d2,bT,d3,d4,cf,d5,d6,lF,dc,dd,gM,im,fS,de,bI,lG,d7,d8,fT,in,gN,d9,e_,fU,fV,lH,lI,fW,df,ko,lJ,lK,gO,gP,oD,oE,gQ,d_,fX,oF,gR,lL,kq,oG,oH,lM,oI,ea,dg,eb,ec,ed,cg,fa,gS,kr,ks,lN,lO,kt,io,ip,fb,ee,fY,gT,gU,lP,oJ,oK,lQ,lR,oL,oM,oN,gV,lS,gW,ch,gX,gY,ku,kv,lT,lU,oO,gZ,lV,lW,lX,lY,lZ,l0,oP,iq,oQ,oR,l1,oS,oT,ef,dh,fc,di,oU,kw,kx,g0,ky,l2,l3,g1,kz,ir,oV,kA,oW,kB,oX,oY,is,l4,oZ,o0,fZ,kC,kD,o2,o3,o4,o5,l5,o6,kE,l6,l7,g2,l8,l9,it,kF,l_,ma,iu,mb,mc,g3,kG,o7,md,me,o9,o_,mf,mg,kH,mh,mi,mj,mk,g4,ml,mm,pa,pb,iv,pc,pd,pe,pf,mn,cI,eg,pg,ph,kI,pj,mo,pk,mp,pl,pm,pn,kJ,iw,po,kK,pp,kL,kM,pq,kN,pr,ps,mq,mr,g5,pt,ix,ms,pu,pv,mt,px,mu,py,pz,mv,mw,mx,my,pA,pB,mz,pC,iy,g6,mA,pD,pE,pF,pG,kO,mB,g7,mC,mD,f1,eh,iz,mE,pH,g8,g9,iA,pI,pJ,iB,pK,g_,pL,pM,pN,kP,pO,pP,pQ,pR,ha,pS,pT,pU,pV,pW,pX,kQ,iC,pY,iD,pZ,p4,p5,p6,mF,iE,p7,p9,p_,qa,iF,mG,mH,mI,qb,qc,qd,iG,mJ,qe,mK,mL,qf,mM,mN,cJ,kR,qg,iH,qh,mO,hb,hc,mP,iI,iJ,qi,qj,qk,ql,qm,qn,qo,qp,qq,f2,f3,iK,mQ,kS,qr,iL,qs,qt,fd,cK,mR,iM,qu,iN,iO,iP,qv,mS,ei,qw,qx,iQ,hd,iR,qy,iS,iT,cL,he,iU,hf,iV,mT,qz,qA,qB,mU,mV,qC,iW,ej,iX,iY,hg,hh,mW,qD,qE,hj,iZ,kT,kU,mX,hk,i0,i1,hl,mY,qF,ek,i2,mZ,m_,i3,na,qG,qH,qI,i4,qJ,qK,kV,i5,i6,i7,qL,i8,i9,qM,kW,i_,qN,el,kX,kY,ja,nb,qO,hm,jb,qP,nc,nd,hn,ne,qQ,qR,qS,jc,jd,nf,qT,ho,qU,ng,qV,je,em,qW,jf,nh,ni,hp,nj,hq,nk,qX,qY,f4,nl,jg,nm,jh,qZ,ji,q0,q1,q2,q3,q4,q5,q6,q7,en,q8,q9,q_,jj,ra,jk,rd,re,rf,nn,hr,rg,rh,jl,ri,no,jm,hs,jn,jo,jp,np,jq,rj,nq,jr,nr,rk,js,jt,rl,ns,ju,rm,jv,rn,ro,jw,jx,jy,rp,jz,rq,rr,nt,rs,rt,jA,ht,ru,jB,rv,hu,hv,jC,jD,hw,rw,eo,ep,jE,jF,rx,ry,jG,rz,rA,jH,rB,rC,jI,jJ,hx,hy,hz,hA,hB,hC,hD,hE,hF,hG,hH;aV=X(j,Q);bc=X(d,Y);aI=X(k,l);bd=X(Y,aa);aj=X(h,i);ak=X(h,aa);ao=X(i,j);br=X(n,o);cj=X(g,B);aA=X(i,k);be=X(Q,S);bU=X(e,F);dj=X(T,aV);bV=X(i,aV);aW=X(T,bc);aw=X(z,bc);aR=X(aI,bd);aX=X(l,bd);aB=X(T,bd);bs=X(x,aj);dk=X(S,cj);aJ=X(z,cj);cj=X(br,X(k,S));eq=X(i,dj);au=X(e,aW);ap=X(T,aw);al=X(T,aR);ck=X(ao,bs);an=X(aA,bs);bf=X(Y,X(x,br));br=X(aV,aJ);bJ=X(B,X(o,X(e,w)));as=X(d,au);a5=X(dk,ap);am=X(k,al);aM=X(k,bf);cM=X(T,bf);hI=X(cj,bf);er=X(aa,bJ);a6=X(z,bJ);bJ=X(aW,as);bt=X(e,a5);bu=X(an,hI);cN=X(n,er);hJ=X(bd,a6);f5=X(cj,bu);cl=X(Q,X(aJ,bu));aJ=X(T,cl);fe=X(k,cl);cm=X(e,fe);es=X(j,cm);aK=X(ao,es);bg=G(k,l);dl=G(l,n);dm=G(l,aB);aY=G(aW,F);aW=A(d,e);aZ=_I(l,bd);bK=H(bc,F);bc=H(aI,aB);ff=A(aI,bd);at=X(n,dm);dn=X(j,aY);aN=X(n,aZ);f6=X(Q,bK);az=X(Q,aY);dp=X(e,aY);aO=X(n,bg);aq=X(aY,bK);bK=X(l,dl);aY=X(e,aW);aC=X(l,at);bL=X(i,at);kZ=X(j,at);f7=X(at,bd);f8=X(F,f6);aH=X(F,az);ar=X(bc,aO);aL=X(ff,aO);aO=X(dp,dj);bh=X(i,aC);cO=X(j,aC);k0=X(j,bL);aD=X(T,f7);bw=X(aN,aX);bx=X(aW,dk);aW=X(aB,ar);av=X(aI,ar);et=X(j,ar);fg=X(aB,aL);bM=X(aq,aL);f9=X(aN,aL);cP=X(n,aO);by=X(x,aO);eu=X(bc,aO);bz=X(z,aO);cn=X(w,aO);aO=X(T,bh);co=X(i,cO);ew=X(j,aD);hK=X(aB,bw);hL=X(ap,bx);k1=X(f8,br);f_=X(i,aW);fh=X(ao,av);fi=X(aL,av);ex=X(j,av);bA=X(fg,f9);cq=X(d,cP);ey=X(l,cP);cr=X(i,cP);ez=X(F,cP);fj=X(T,cP);bB=X(d,by);aS=X(aw,by);cs=X(F,by);dq=X(T,by);jK=X(aq,by);ct=X(i,eu);bW=X(T,bz);eA=X(i,cn);hM=X(aq,cn);nu=X(cO,as);jL=X(bh,am);ax=X(at,am);aP=X(bK,aM);nv=X(bU,k1);nw=X(i,k1);hN=X(dm,er);dr=X(dl,a6);a6=X(aI,f_);cu=X(fg,fi);nx=X(as,ex);fk=X(bd,_j(S,dp,bM));dp=X(l,cq);ga=X(F,cq);fl=X(bg,cq);eB=X(F,ey);gb=X(T,ey);cQ=X(d,cr);fm=X(aq,cr);bN=X(i,bB);cR=X(F,bB);a7=X(T,bB);aE=X(aw,bB);jM=X(aq,bB);ay=X(aw,cs);jN=X(aq,cs);cS=X(T,ct);bi=X(d,bW);bC=X(i,bW);bX=X(F,bW);ds=X(d,eA);jO=X(d,hM);k2=X(i,hM);bD=X(hL,bJ);eC=X(j,jL);hO=X(i,ax);a4=X(bJ,ax);a9=X(j,aP);cw=X(aY,nw);hP=X(d,hN);gc=X(dm,dr);dm=X(aZ,dr);dr=X(aZ,hJ);aZ=X(bJ,cu);gd=X(F,fk);hQ=X(aq,dp);fn=X(aq,ga);bj=X(bM,fl);ge=X(d,eB);cx=X(i,eB);eD=X(l,cQ);bE=X(T,cQ);cA=X(F,bN);dt=X(T,bN);aT=X(aw,bN);jP=X(aq,bN);jQ=X(aq,cR);du=X(F,a7);aU=X(d,ay);bk=X(ap,ay);dv=X(bc,cS);fo=X(cN,bi);bY=X(i,bi);bO=X(F,bi);bl=X(ay,bC);cT=X(i,ds);k3=X(i,jO);hR=X(j,hO);eE=X(T,a9);ny=X(bU,cw);nz=X(d,cw);cw=X(ap,hP);hS=X(ap,gc);cU=X(aX,gc);jR=X(d,dm);k4=X(d,dr);fp=X(i,fn);gf=X(i,ge);hT=X(aq,cx);bm=X(d,eD);bZ=X(d,cA);hU=X(aq,cA);b_=X(w,dv);bn=X(x,dv);gg=X(n,dv);hV=X(F,fo);jS=X(bK,fo);ca=X(F,bY);k5=X(ap,bY);dw=X(ap,bO);bF=X(jN,bl);bo=X(T,cT);hW=X(d,hS);hX=X(dl,cU);dl=X(aB,cU);cU=X(aq,fp);cV=X(F,bZ);cW=X(T,bZ);k6=X(aq,bZ);gh=X(ap,hU);cX=X(i,b_);fq=X(d,b_);fr=X(cN,ca);cY=X(d,ca);bP=X(ap,ca);k7=X(i,k5);k8=X(ap,hW);jT=X(d,hX);jU=X(d,dl);hY=X(bg,cU);cZ=X(T,cU);jV=X(aq,cV);aQ=X(ap,cW);hZ=X(d,gh);k9=X(F,gh);jW=X(i,gh);eF=_j(g,k,cX);gi=X(F,fr);jX=X(bK,fr);nA=X(aD,bP);h0=X(bJ,k7);bQ=X(d,cZ);eG=X(l,cZ);gj=X(bg,cZ);eH=X(n,cZ);aF=X(F,aQ);jY=X(F,hZ);k_=X(i,hZ);la=X(F,jW);gk=X(i,eF);jZ=X(bK,gi);j0=X(i,jX);dz=X(aY,es);eI=X(T,bQ);dA=X(bg,bQ);gl=X(l,bQ);eJ=X(i,bQ);c1=X(F,eG);bG=X(i,eG);a_=X(x,eH);cb=X(w,eH);gm=X(bc,eH);lb=X(i,jY);j1=X(bU,gk);bU=X(aY,gk);aY=X(f5,dz);c2=X(i,dA);gn=X(T,dA);go=X(l,eJ);j2=X(n,eJ);dB=X(i,c1);gp=X(d,c1);dC=X(l,bG);aG=X(ap,a_);eK=X(d,cb);h1=X(T,gm);lc=X(i,j1);ld=X(i,bU);c4=X(T,X(bJ,dz));eL=X(d,c2);gq=X(T,c2);dD=X(ar,c2);dE=X(w,j2);eM=X(l,dB);le=X(bJ,ld);h2=X(T,eL);dF=X(F,gq);eN=X(d,dD);dG=X(T,dE);fs=X(d,dE);h3=X(F,le);h4=X(bM,dF);dH=X(i,dG);j3=X(aq,dG);j4=X(i,h3);ft=X(d,dH);lf=X(aq,dH);j5=X(d,j3);dI=X(i,ft);lg=X(i,j5);eO=_I(n,bg);lh=A(ao,jL);cc=H(bV,az);eP=H(gg,at);ba=A(ap,bC);cB=H(X(F,dn),aV);cC=H(eJ,at);bb=A(ap,bX);eQ=A(ao,X(bd,bh));cD=A(eq,aH);fu=_I(eI,aC);eR=G(aw,X(T,cY));c5=_I(j,X(l,f7));gr=G(dj,az);fv=_I(cP,aC);eS=G(aw,bz);c_=_I(dj,aH);gs=_I(ez,aC);eT=_I(aw,X(F,bz));bz=H(eq,az);fw=_I(cr,aC);eU=_I(aw,X(T,bC));dJ=A(aV,dn);dn=G(fj,at);aV=_I(ap,bW);cd=_I(bV,aH);bV=G(bQ,at);dK=_I(ap,cY);fx=A(ao,hO);hO=G(cr,at);cr=_I(j,f7);f7=G(ez,at);nB=G(cP,at);cP=G(eI,at);fy=G(cZ,at);cE=H(ca,ap);ca=G(eM,at);gt=H(bi,ap);fz=A(cQ,aC);fA=A(aw,k5);dL=A(ga,aC);fB=A(aw,dw);cF=A(cq,aC);gu=H(aw,k7);h5=A(cU,aC);fC=H(aw,bP);bP=H(dC,at);bp=A(bO,ap);bO=H(bE,at);h6=A(bY,ap);nC=H(cU,at);cU=H(cq,at);nD=H(ga,at);ga=H(cQ,at);li=A(eM,aC);eM=A(ao,X(i,bA));dM=G(eq,f6);nE=H(fm,aN);j6=H(bF,ap);lj=_I(j,bA);bA=A(dj,f8);lk=H(X(aq,ez),aN);ez=H(X(bl,jV),ap);eV=H(dj,f6);f6=H(X(i,fm),aN);fm=G(X(i,bF),ap);bF=_I(eq,f8);f8=H(X(aq,eI),aN);eI=G(X(jK,bl),ap);eq=G(fp,aN);fp=H(ap,X(jM,bl));dj=G(X(aq,cq),aN);cq=H(ap,X(bl,hU));ll=G(fn,aN);fn=A(ap,X(jP,bl));nF=G(X(aq,cQ),aN);cQ=A(ap,X(jQ,bl));bl=A(ao,f_);aN=H(cS,ar);cS=_I(j,aW);aW=H(dD,ar);dD=H(ao,X(T,a6));gv=G(gn,av);dN=G(j,X(aR,ar));dO=G(dF,av);dF=G(gq,av);dP=G(X(ar,ct),av);h7=G(X(T,eu),ar);h8=G(X(ar,dA),ar);eW=H(ao,a6);a6=G(j,cu);cu=A(ao,X(T,f_));f_=G(ct,ar);eX=_I(j,X(bd,ar));nG=G(X(F,eu),ar);nH=G(eu,ar);nI=G(X(ar,gn),ar);fD=G(gm,ar);nJ=G(X(F,eN),ar);fE=H(X(i,fl),av);fF=H(h2,av);gw=H(hY,av);dQ=H(eN,ar);eN=H(X(F,gm),ar);gm=H(h1,ar);nK=H(X(d,eu),ar);eu=H(X(i,h1),ar);h1=H(X(d,ct),ar);ct=H(X(F,eL),av);j7=A(ao,X(i,fg));nL=H(X(i,h4),aL);lm=_I(j,fg);fg=H(X(bM,gq),aL);gq=H(h4,aL);h4=H(X(bM,gn),aL);gn=G(X(bM,hY),aL);hY=G(bj,aL);ln=G(X(bM,h2),aL);h2=G(X(i,bj),aL);bj=A(ao,bh);bh=G(gp,ax);aL=_I(j,aC);bM=G(go,ax);fG=H(ao,X(bd,jL));eY=H(cx,aD);da=G(j,X(T,at));gx=H(ey,aD);fH=H(eB,aD);fI=H(bm,aD);ce=H(gb,ax);h9=H(gl,ax);eZ=H(ao,bL);bL=G(j,at);fJ=A(ao,aO);nM=H(bm,ax);bm=_I(j,X(bd,ax));bd=H(eB,ax);nN=H(ey,ax);nO=H(cx,ax);cx=H(dB,ax);e8=G(eD,aD);cG=G(ge,aD);gy=G(dp,aD);dR=G(gf,aD);dS=G(bG,ax);e9=G(c1,ax);nP=G(gf,ax);nQ=G(dp,ax);dp=G(ge,ax);ge=G(eD,ax);gz=G(dB,aD);dB=H(ao,X(i,hK));nR=_I(X(F,hT),bw);j8=G(j,hK);hK=_I(X(aq,eB),bw);eB=_I(X(aq,ey),bw);ey=_I(hT,bw);hT=A(X(aq,gf),bw);gf=A(hQ,bw);lp=A(X(F,hQ),bw);hQ=A(X(aq,eD),bw);eD=X(k,j8);bw=X(k,lj);aq=X(k,cS);h_=X(k,bL);j9=X(k,lm);lq=X(k,bm);lr=X(k,cr);ia=X(k,a6);ls=X(k,eX);gA=X(k,aL);ib=X(k,da);ic=X(k,dN);cH=X(bg,eO);bg=X(cc,ba);nS=X(h6,e9);nT=X(eS,gx);fK=X(cC,bb);nU=X(h5,fC);dT=X(bh,h9);nV=X(ba,bh);dU=X(bF,eI);dV=X(eV,fm);nW=X(bF,fp);dW=X(dM,j6);nX=X(bA,fn);dX=X(bA,ez);nY=X(dM,cQ);nZ=X(eV,cq);gB=X(aN,h8);ie=X(bb,bM);n0=X(fB,cG);n1=X(gu,gy);n2=X(dL,fB);n3=X(gs,eT);n4=X(dK,h9);h9=X(bV,dK);n5=X(fu,eR);n6=X(gt,cx);bR=X(aV,ce);n7=X(fv,eS);n9=X(eT,fH);n_=X(fA,e8);oc=X(eU,fI);od=X(eR,eY);oe=X(fC,dR);of=X(fw,eU);lt=X(eP,bV);bV=X(aW,h7);og=X(ca,gt);oh=X(cE,fD);oi=X(eR,gv);oj=X(eS,dO);ok=X(aV,h7);h7=X(dK,h8);h8=X(ba,aN);ol=X(eU,dP);ig=X(bb,aW);om=X(eT,dF);on=X(fB,fF);oo=X(fC,gw);op=X(bp,dS);fL=X(dn,aV);ih=X(cF,gu);gC=X(eP,ba);oq=X(fA,fE);os=X(fz,fA);ot=X(bp,dQ);ou=X(bP,bp);ii=X(k,c5);gD=X(eQ,aA);gE=X(dD,aA);j_=_i(ao,X(aO,am),aA);aO=X(bl,aA);ij=X(eW,aA);lu=X(fJ,aA);ka=X(eZ,aA);gF=X(lh,aA);ik=X(fx,aA);kb=X(j7,aA);lv=X(dB,aA);lw=X(cu,aA);gG=X(bj,aA);kc=X(eM,aA);gH=X(fG,aA);aA=X(cd,be);fM=X(gr,be);dY=X(dJ,be);fN=X(cD,be);bq=X(c_,be);bH=X(bz,be);gI=X(cB,be);bS=X(cc,be);cc=X(bA,be);dZ=X(bF,be);d0=X(eV,be);d1=X(dM,be);be=X(gz,bK);lx=X(j,eD);kd=X(j,bw);gJ=X(j,aq);ke=X(j,h_);ly=X(j,j9);ov=X(j,lq);ow=X(j,lr);lz=X(j,ia);ox=X(j,ls);fO=X(j,gA);kf=X(j,ib);kg=X(j,ic);oy=X(ct,cH);kh=X(j,ii);db=X(dK,dk);dk=X(ao,gD);ki=X(ao,gE);lA=X(ao,j_);gK=X(ao,aO);kj=X(ao,ij);lB=X(ao,lu);lC=X(ao,ka);fP=X(ao,gF);kk=X(ao,ik);kl=X(ao,kb);lD=X(ao,lv);lE=X(ao,lw);gL=X(ao,gG);km=X(ao,kc);kn=X(ao,gH);oz=X(az,fM);il=X(az,dY);oA=X(aH,fN);oB=X(aH,bq);oC=X(az,bH);fQ=X(aH,gI);fR=X(az,bS);d2=X(ik,bf);bT=X(j_,bf);d3=X(gt,bx);d4=X(h6,bx);bx=_j(cB,bb,br);cB=X(bf,dk);br=X(bf,fP);cf=X(bf,kk);d5=X(eU,a5);d6=X(eS,a5);lF=X(bb,a5);bb=X(cH,aM);a5=X(_I(j,aD),aM);dc=X(_I(j,ax),aM);dd=X(cr,aM);gM=X(kc,cM);im=X(bw,cM);fS=X(kd,cM);de=X(km,cM);bI=X(cH,cM);cM=X(_I(gg,aC),d2);gg=_i(bQ,aC,d2);d2=X(ao,bT);bQ=X(hO,bT);lG=X(ga,bT);bT=X(gt,hL);d7=X(fB,hL);d8=X(fC,hL);fT=X(il,d3);in=_j(cC,cj,bx);gN=_j(eO,bc,er);bc=X(ao,cB);er=X(fw,cB);fw=X(fz,cB);cB=X(eP,br);eP=X(fy,br);fz=X(bO,br);br=_i(cZ,aC,cf);cZ=X(_I(bE,aC),cf);cf=X(aV,bt);bE=X(ba,bt);ba=X(eT,bt);d9=X(eR,bt);bt=X(ap,lF);e_=X(aL,aP);fU=X(bL,aP);fV=X(da,aP);lH=_j(bm,nN,aP);lI=_j(bm,nQ,aP);aP=X(c5,X(aC,aM));aM=X(j,bb);fW=X(cS,bb);df=X(eX,bb);bb=X(bf,a5);ko=X(cC,a5);cC=X(ca,a5);ca=X(bP,a5);bP=X(dn,a5);a5=X(bf,dc);dn=X(li,dc);lJ=X(_I(dC,aC),dc);dc=X(j,dd);dC=X(nB,dd);lK=X(cU,dd);dd=X(nF,gM);gO=X(nE,gM);gM=X(dj,im);gP=X(f6,im);im=X(lk,fS);oD=X(ll,fS);oE=X(an,fS);fS=X(eq,de);gQ=X(f8,de);de=X(j9,bI);d_=X(kl,bI);fX=X(kb,bI);bI=X(bx,bu);oF=X(co,cM);gR=X(nC,d2);lL=X(cP,d2);d2=X(gt,cN);cN=X(ap,gN);kq=X(d,gN);oG=X(eV,fk);eV=X(dM,fk);dM=X(fu,bc);fu=X(h5,bc);bc=X(eA,er);h5=X(co,er);fk=X(co,fw);oH=X(ao,cB);lM=X(ao,eP);oI=X(co,br);ea=X(fT,bi);bi=X(bS,bC);bC=X(gI,bX);dg=X(bp,bD);bp=X(cE,bD);eb=X(fA,bD);ec=X(gu,bD);bD=X(ap,cf);ed=X(ap,bE);cg=X(d7,ba);fa=X(d8,d9);gS=X(aA,a4);kr=X(dY,a4);ks=X(fM,a4);lN=X(fN,a4);lO=X(bH,a4);kt=X(bq,a4);io=X(fQ,a4);ip=X(fR,a4);a4=X(bj,a9);fb=X(eZ,a9);ee=X(fG,a9);fY=X(bL,a9);bL=X(da,a9);gT=X(bm,a9);gU=X(fJ,a9);fJ=X(bM,e_);bM=X(cx,e_);cx=X(dS,e_);dS=X(ce,e_);e_=X(gz,fU);gz=X(H(bG,aD),fU);fU=X(fH,fV);fH=X(cG,fV);fV=X(fv,aP);fv=X(cF,aP);cF=X(j,aP);\
aP=X(bl,aM);cG=X(dD,aM);bG=X(eW,aM);ce=X(a6,aM);a6=X(dN,aM);a9=X(cu,aM);cu=X(eX,aM);aM=X(aW,fW);aW=X(nJ,fW);lP=X(dQ,fW);fW=X(nK,df);dQ=X(nH,df);df=X(j,bb);oJ=X(j,ko);oK=X(at,ko);lQ=X(j,cC);lR=X(kZ,cC);oL=X(at,bP);oM=X(j,bP);bP=X(j,a5);oN=X(cO,dn);gV=X(nD,dc);lS=X(f7,dc);dc=X(hY,de);gW=X(gq,de);ch=X(j,de);de=X(h4,d_);gX=X(gn,d_);d_=X(nL,fX);gY=X(h2,fX);fX=X(fO,bI);ku=X(bJ,X(cj,fT));bJ=X(be,d2);cj=X(oh,cN);kv=X(d,cN);lT=X(nV,gc);lU=X(ie,gc);oO=X(bR,gc);gZ=X(eO,X(ff,hJ));eO=X(aA,aZ);ff=X(dY,aZ);hJ=X(bq,aZ);lV=X(fM,aZ);lW=X(fN,aZ);lX=X(bH,aZ);lY=X(fQ,aZ);lZ=X(fR,aZ);l0=X(bA,gd);bA=X(bF,gd);bF=X(f9,oG);gd=X(f9,eV);oP=X(co,fu);iq=X(lt,oH);oQ=X(at,lM);oR=X(n7,fo);l1=X(cH,fo);oS=X(fL,fo);oT=X(ih,fo);ef=X(d4,bY);bY=X(bu,ea);bu=X(bt,bC);dh=X(ba,X(bq,bX));bX=X(d5,eb);fc=X(d6,ec);di=X(bi,ed);oU=X(d,cg);kw=X(d,gS);kx=X(aH,gS);g0=X(l,gS);ky=X(az,kr);l2=X(d,kr);l3=X(am,kr);g1=X(az,ks);kz=X(aH,lN);ir=X(az,lO);oV=X(d,lO);kA=X(aH,kt);oW=X(am,kt);kB=X(d,io);oX=X(aB,io);oY=X(am,io);is=X(d,ip);l4=X(aB,ip);oZ=X(l,ip);o0=X(am,ip);fZ=X(dB,eE);kC=X(j8,eE);eE=X(bh,a4);bh=X(H(eG,ax),a4);kD=X(e9,a4);a4=X(G(eG,aD),fb);eG=X(H(c1,aD),fb);c1=X(ao,fb);fb=X(fI,ee);fI=X(e8,ee);e8=X(eY,ee);eY=X(dR,ee);ee=X(H(go,aD),fY);go=X(G(gb,aD),fY);fY=X(gy,bL);gy=X(gx,bL);bL=X(bd,gT);gx=X(dp,gT);gT=X(nP,gU);gb=X(nO,gU);dR=X(ao,gU);gU=X(j,fJ);e9=X(j,bM);o2=X(j,dS);o3=X(ax,dS);dS=X(ew,e_);o4=X(ew,fU);o5=X(ew,fH);l5=X(cO,fV);o6=X(cO,fv);kE=X(gs,cF);gs=X(dL,cF);cF=X(aN,aP);aN=X(fD,aP);fD=X(eN,aP);aP=X(fE,cG);fE=X(dP,cG);dP=X(gv,cG);gv=X(G(X(F,gj),av),bG);dL=X(G(X(F,dA),av),bG);l6=_j(H(dA,av),ao,bG);dA=X(H(gj,av),bG);bG=X(j,ce);gj=X(G(c2,av),ce);l7=X(H(X(F,c2),av),ce);ce=X(j,a6);c2=X(H(fl,av),a6);fl=X(dO,a6);a6=X(nI,a9);dO=X(gm,a9);g2=X(ao,a9);a9=X(nG,cu);l8=X(eu,cu);cu=X(ar,aM);l9=X(j,aM);it=X(j,aW);kF=X(bI,df);bI=X(bf,bP);bf=X(fg,ch);l_=X(ln,ch);ch=_j(bz,eU,cl);bz=_j(cd,dK,cl);dK=X(li,ku);cl=X(f5,ku);f5=X(oy,ku);ma=X(fK,cw);iu=X(gC,cw);mb=X(h8,kv);mc=X(ig,kv);g3=X(fi,gZ);fi=X(d,gZ);kG=X(aI,eO);o7=X(aH,eO);md=X(aI,ff);me=X(aH,hJ);o9=X(az,lV);o_=X(d,lV);mf=X(aH,lW);mg=X(az,lX);kH=X(d,lY);mh=X(d,lZ);mi=X(aI,lZ);mj=X(f9,l0);mk=X(f9,bA);g4=X(d,bF);ml=X(d,gd);mm=X(cB,b_);pa=X(cM,b_);pb=X(oj,l1);iv=X(fK,hV);fK=X(cH,hV);pc=X(nT,jS);pd=X(bR,jS);bR=X(bE,ef);pe=X(df,bY);pf=X(fO,bY);mn=X(gJ,bY);bY=X(hI,bu);cI=X(d,fc);eg=X(dh,oU);pg=X(aB,kw);ph=X(am,kw);kI=X(l,kx);pj=X(aB,kx);mo=X(aB,ky);pk=X(l,ky);mp=X(l,l2);pl=X(aB,l2);pm=X(l,l3);pn=X(d,l3);kJ=X(d,g1);iw=X(d,kz);po=X(aB,kz);kK=X(d,ir);pp=X(aB,ir);kL=X(d,kA);kM=X(aH,kB);pq=X(aB,kB);kN=X(az,is);pr=X(l,is);ps=X(az,l4);mq=X(ey,fZ);mr=X(hT,fZ);g5=X(ao,fZ);fZ=X(hK,kC);pt=X(lp,kC);ix=X(j,kC);ms=X(b_,eE);pu=X(ax,eE);pv=X(ao,eE);mt=X(hR,bh);px=X(hR,kD);hR=X(eC,a4);mu=X(H(gp,aD),c1);gp=X(G(gl,aD),c1);c1=X(eA,fb);gl=X(eC,fI);py=X(aD,e8);pz=X(ao,e8);e8=X(aD,eY);aD=X(ao,eY);eY=X(ew,ee);mv=X(ew,fY);mw=X(ew,gy);mx=X(nM,dR);my=X(ge,dR);dR=X(ax,e9);pA=X(bo,e9);pB=X(cO,kE);mz=X(cO,gs);pC=X(b_,cF);iy=X(ar,cF);g6=X(ao,cF);mA=X(ao,aN);pD=X(et,fD);pE=X(fh,aP);pF=X(ds,aP);pG=X(fh,fE);kO=X(ao,X(gw,cG));cG=X(ao,dP);gw=X(av,dP);dP=X(av,dL);mB=X(ao,dL);dL=X(fh,dA);g7=X(ct,bG);ct=X(G(eL,av),bG);bG=X(ex,gj);eL=X(fF,ce);fF=X(dF,ce);ce=X(ex,c2);dF=X(ex,fl);av=X(f_,g2);mC=X(h1,g2);g2=X(bV,cu);mD=X(bV,l9);bV=X(ar,it);f1=X(_I(eJ,aC),bI);eJ=_i(fj,aC,bI);bI=X(dV,aJ);fj=X(dW,aJ);aJ=_j(gr,eS,fe);gr=X(gE,ch);fe=X(gH,ch);aC=X(gD,ch);eh=X(aw,ch);iz=X(an,ch);ch=X(gK,bz);mE=X(gL,bz);pH=X(fP,bz);bz=X(h_,cl);g8=X(a5,cl);g9=X(ia,cl);cl=X(n5,hX);iA=X(of,hX);pI=X(oc,dl);pJ=X(od,dl);iB=X(oi,g3);pK=X(ol,g3);g_=X(d,g3);pL=X(d,kG);pM=X(aH,kG);pN=X(cj,kG);kP=X(aZ,o7);aZ=X(az,md);pO=X(aI,me);pP=X(d,me);pQ=X(az,o_);pR=X(d,mf);ha=X(d,mg);pS=X(aH,kH);pT=X(az,mh);pU=X(d,mj);pV=X(d,mk);pW=X(aX,g4);pX=X(at,mm);at=X(fz,fq);kQ=X(in,iv);iC=X(ig,fK);ig=_j(fy,cE,fr);fy=X(cH,fr);pY=X(d,mo);iD=X(az,mp);pZ=X(am,kJ);p4=X(am,iw);p5=X(l,pp);p6=X(aB,kL);mF=X(aB,kM);iE=X(l,kM);p7=X(am,kM);p9=X(l,kN);p_=X(aB,kN);qa=X(am,kN);iF=X(iu,pr);mG=X(hQ,g5);mH=X(nR,g5);g5=X(gf,ix);mI=X(eB,ix);ix=X(dT,pu);qb=X(dT,pv);qc=X(b_,mu);qd=X(gB,iy);iG=X(gB,g6);mJ=X(ar,mA);qe=X(ex,g7);mK=X(ex,eL);mL=X(ex,fF);qf=X(cO,f1);mM=X(an,bI);mN=X(an,fj);cJ=_j(dJ,aV,cm);aV=X(aw,aJ);dJ=X(dN,aJ);kR=X(da,aJ);da=X(bX,gr);qg=X(bX,fe);iH=X(bX,aC);qh=X(au,aC);mO=X(lB,eh);hb=X(lA,eh);hc=X(lE,eh);eh=X(bX,iz);mP=X(as,bz);iI=X(as,g8);iJ=X(as,g9);qi=X(n6,k8);qj=X(nU,jT);qk=X(n2,jT);ql=X(n0,jU);qm=X(oe,jU);qn=X(on,g_);qo=X(oo,g_);g_=X(aI,pS);qp=X(aI,pT);qq=X(b_,pX);f2=X(aH,kQ);f3=X(cH,gi);iK=X(gC,gi);gC=_j(bO,h6,gi);bO=X(pe,h0);mQ=X(pf,h0);kS=X(mn,h0);qr=X(it,X(an,mn));iL=X(cw,iD);qs=X(az,iF);qt=X(eC,qc);fd=X(bg,es);cK=_j(cD,eR,es);cD=_j(c_,eT,es);c_=X(cS,cJ);cS=X(aL,cJ);cJ=X(T,X(dX,cm));cm=X(j,aV);aL=X(fc,dJ);es=X(au,kR);mR=X(fc,kR);iM=X(as,da);qu=X(as,qg);iN=X(as,iH);iO=X(aw,eh);iP=X(g1,X(ih,jT));ih=X(d,g_);qv=X(nS,jZ);mS=_j(h6,eN,f3);eN=X(ie,j0);ie=_j(op,oX,j0);ei=X(dY,X(bT,h0));qw=X(an,mQ);qx=X(as,kS);iQ=_j(an,bV,kS);hd=X(og,iL);iR=X(fL,iL);iL=X(cw,X(ou,iE));fL=X(iK,qs);qy=X(b_,qt);iS=X(bl,fd);iT=X(lh,fd);cL=X(bs,fd);fd=X(fG,cK);fG=X(eQ,cK);eQ=X(ck,cK);he=X(dD,cK);cK=X(c5,cD);c5=X(dN,cD);dN=X(ck,cD);cD=_j(cd,cE,dz);cE=X(au,c_);cd=X(fX,cS);dz=X(lm,cJ);dD=X(j8,cJ);iU=X(lj,cJ);cJ=X(ck,cm);hf=X(eX,cm);eX=X(bm,cm);bm=X(cr,cm);cm=X(as,aL);cr=X(as,mR);iV=X(h5,X(an,qh));mT=X(bX,iO);qz=X(a4,cb);qA=X(br,cb);qB=X(dL,cb);mU=X(mt,cb);mV=X(hI,ei);qC=X(mS,fL);iW=X(gk,fL);ej=X(bg,X(ap,aK));bg=X(T,X(dU,aK));aK=X(ch,iS);iX=X(bR,iS);iY=X(bR,iT);hg=X(cF,cL);hh=X(cB,cL);mW=X(eE,cL);qD=X(au,fd);qE=X(fa,fd);hj=X(fe,fd);iZ=X(fa,fG);kT=X(aw,eQ);kU=X(fa,eQ);mX=X(au,he);hk=X(au,cK);i0=X(cg,cK);i1=X(au,c5);hl=X(cg,c5);mY=X(cg,dN);qF=X(bl,cD);bl=X(bj,cD);bj=X(bs,cD);ek=X(kS,cE);i2=X(kF,cd);mZ=X(c_,cd);m_=X(fc,cJ);i3=X(cI,cm);na=X(c2,X(an,aL));qG=X(iA,iV);qH=X(ot,X(cN,ih));cN=X(iq,eK);qI=X(bh,mU);i4=X(it,mV);qJ=X(lT,iW);qK=X(iu,iW);iu=X(mb,iW);kV=X(eZ,ej);eZ=X(eW,ej);eW=X(fx,ej);fx=X(bs,ej);i5=X(di,ej);ej=X(bs,bg);i6=X(mE,aK);i7=X(gB,aK);gB=X(dT,aK);dT=X(lt,aK);qL=X(as,qE);i8=X(hc,hj);i9=X(hb,hj);qM=X(mO,hj);hj=X(as,iZ);kW=X(fa,kT);i_=_j(an,gw,mX);qN=X(as,hl);el=X(dJ,hl);kX=X(nY,c4);kY=X(nZ,c4);c4=X(nX,X(k,aY));ja=_j(eM,eq,X(nW,aY));aY=X(eH,qF);nb=X(eH,bl);qO=X(eP,bj);hm=X(hI,bj);jb=X(aN,bj);qP=X(bh,bj);bj=X(bz,ek);nc=X(g8,ek);nd=X(g9,ek);ek=X(ko,dE);hn=X(aM,dE);ne=X(fJ,dE);qQ=X(gj,dE);qR=X(ee,dE);qS=X(f1,dE);jc=X(qr,le);jd=X(aO,X(bU,qC));nf=X(au,kV);qT=X(bR,kV);ho=X(au,eZ);qU=X(bR,eZ);ng=X(au,eW);qV=X(bR,eW);je=X(di,fx);em=X(aJ,i5);aJ=X(aV,i5);i5=X(bR,i6);bR=X(qD,qL);aV=_j(an,oP,hj);qW=X(iB,i_);jf=_j(an,mK,qN);nh=X(i0,el);ni=X(kR,el);hp=X(hf,el);nj=X(eX,el);hq=X(bm,el);el=X(ck,kX);nk=X(ck,kY);ck=_j(ln,cH,c4);cH=X(bK,c4);bK=X(fS,ja);qX=X(as,aY);qY=X(as,nb);f4=X(i6,nb);nl=X(cd,bj);jg=_j(an,eJ,nc);nm=X(cd,nc);jh=_j(an,l7,nd);qZ=X(cd,nd);cd=X(fU,dG);ji=X(kE,dG);q0=X(ca,fs);q1=X(lP,fs);q2=X(cx,fs);q3=X(fD,jd);q4=X(aK,nf);q5=_j(an,eG,qT);q6=X(aK,ho);q7=X(aK,ng);aK=X(iz,je);en=X(d,je);je=X(qj,aV);q8=X(qn,jf);q9=X(fc,nh);q_=X(cg,ni);jj=X(cg,hp);ra=X(cg,nj);jk=X(cg,hq);cg=X(bs,bK);bs=_j(an,mJ,qX);rd=X(iT,f4);re=X(kV,f4);rf=X(eW,f4);nn=X(eZ,f4);f4=X(an,X(go,bj));hr=_j(an,f1,nm);rg=X(au,qZ);rh=X(py,dH);jl=X(dM,dH);ri=X(et,q1);et=_j(kI,ig,j4);no=X(mu,X(an,nf));jm=_j(an,l6,q6);hs=X(mB,X(an,ho));jn=X(gv,X(an,qU));jo=X(cM,X(an,ng));jp=X(an,X(cZ,qV));np=X(as,q9);jq=X(l5,X(an,nh));rj=X(au,q_);nq=_j(pN,qH,bs);jr=X(cj,bs);nr=X(an,X(mt,qY));rk=X(as,re);js=X(as,rf);jt=X(as,nn);rl=X(an,nn);ns=X(ee,X(an,nl));ju=X(kO,ft);rm=X(e8,ft);jv=X(fu,ft);rn=X(fs,ri);ro=X(gp,X(an,q4));jw=X(an,X(gg,q7));jx=X(gk,jo);jy=X(cI,np);rp=X(oR,jq);jz=_j(iQ,i4,nq);rq=X(g0,jr);rr=X(jr,nr);nt=X(kj,rl);rs=_j(p7,lc,ns);rt=X(an,X(bG,rg));jA=X(fv,X(an,np));ht=X(rn,X(an,nq));ru=X(lP,jz);jB=X(et,rq);rv=X(a4,X(an,rk));hu=X(br,X(an,js));hv=X(dA,X(an,jt));jC=X(hm,nt);jD=X(nu,jA);hw=X(qx,ht);rw=X(jr,rv);eo=X(kU,jC);ep=X(kW,jC);jC=X(kQ,X(ke,rs));jE=X(f2,X(kH,rt));jF=X(na,jD);rx=X(mQ,hw);ry=X(iJ,hw);jG=X(bO,hw);rz=X(iI,hw);rA=X(mP,hw);jH=X(lc,jE);rB=X(as,rx);rC=_j(an,gz,rA);jI=X(ct,X(an,ry));jJ=X(an,X(lJ,rz));hx=_i(di,bS,S);di=X(_I(bu,gI),S);bu=E(_I(X(bR,ep),fN),S);hy=E(A(aJ,fM),S);hz=_i(X(aw,dh),bq,S);hA=X(_I(X(aw,aK),bH),S);hB=E(A(_j(dY,bW,bD),dY),S);bW=E(_I(_j(aA,db,cY),aA),S);cY=X(_I(db,kP),S);hC=X(H(bD,il),S);bD=E(A(aK,bH),S);aK=E(_I(dh,bq),S);dh=X(_I(em,fM),S);hD=_i(X(bR,eo),fN,S);hE=E(_I(bt,fQ),S);bt=_h(ed,fR,S);ed=X(_I(hm,kP),S);hF=X(G(ea,il),S);ea=E(A(X(iO,en),bH),S);hG=E(_I(X(aw,eg),bq),S);aw=X(_I(X(cI,aJ),fM),S);aJ=_i(ep,fN,S);ep=E(_I(X(dg,X(fQ,dw)),fQ),S);dw=_f(X(fR,ef),fR,S);ef=_i(d4,bS,S);d4=X(_I(X(ap,dg),gI),S);hH=E(A(eo,fN),S);eo=E(_I(X(cI,em),fM),S);em=X(_I(eg,bq),S);eg=_i(X(eh,en),bH,S);en=E(A(d3,dY),S);d3=E(_I(X(ap,bp),aA),S);bH=X(H(bE,fR),S);bq=X(_I(lF,fQ),S);cI=E(_I(d9,oA),S);d9=_h(d6,oz,S);d6=X(_I(ba,oB),S);ba=X(H(d5,oC),S);d5=_h(cf,il,S);cf=E(_I(X(ap,db),kP),S);db=X(H(X(hI,cL),fR),S);cL=_i(bx,fQ,S);bx=E(_I(X(dW,X(i,nv)),d1),S);dW=E(A(X(dX,k1),cc),S);dX=_i(X(dV,nv),d0,S);dV=X(_I(X(dU,nw),dZ),S);dU=E(_I(X(lF,bC),gI),S);bC=E(A(X(bE,bi),bS),S);bi=_i(bp,aA,S);bE=X(_I(bT,dY),S);bT=_f(eb,oC,S);eb=E(A(d7,oB),S);d7=X(G(ec,oz),S);ec=_i(d8,oA,S);d8=E(A(dg,gI),S);dg=E(_I(X(h6,hL),bS),S);bS=_i(X(bp,X(g0,nA)),aA,S);bp=X(_I(ei,dY),S);ei=E(A(X(nW,nz),dZ),S);dZ=E(_I(X(nZ,X(i,ny)),d0),S);d0=X(_I(X(nX,X(i,nz)),cc),S);cc=_i(X(nY,ny),d1,S);d1=_h(X(fT,k7),il,S);fT=E(A(X(ap,hm),kP),S);hm=_a(_h(bn,oH,aF),X(G(pr,iF),X(ao,mm)),_i(iT,ak,aj),X(_I(hh,fP),al),hx);iF=_a(X(H(g0,jB),X(eP,cb)),X(_I(a_,eP),aG),X(_I(rd,ak),aj),X(_I(X(eH,qO),gF),al),ed);g0=_a(E(A(cW,gg),aQ),_f(X(j1,jw),kw,X(gg,eK)),X(_I(q7,ak),aj),E(A(jw,kk),al),cY);jw=_a(E(_I(X(bU,jp),ip),X(cZ,fq)),X(G(dt,cZ),aT),_i(qV,ak,aj),E(A(jp,ik),al),ef);jp=_a(X(G(cs,pB),ay),_f(kL,X(n3,hX),X(cO,ji)),E(_I(cK,ak),aj),E(_I(X(pB,dN),kh),al),hz);cK=_a(X(H(g1,iP),X(cT,o6)),_h(bB,o6,aE),E(_I(q9,ak),aj),_h(jD,ii,al),aw);jD=_a(X(_I(by,dC),aS),X(H(X(eS,X(nB,hP)),X(l,kJ)),X(cn,dC)),E(_I(bm,ak),aj),_i(X(dC,cJ),ow,al),dh);dC=_a(E(A(X(l,kA),_j(fB,nD,hN)),X(gV,dI)),E(A(cR,gV),aU),E(A(hq,ak),aj),X(H(X(gV,X(an,hq)),lr),al),em);hq=_a(_f(bZ,dM,aQ),_h(iw,cl,jl),_i(fG,ak,aj),E(_I(X(dM,eQ),dk),al),bu);gV=_a(E(_I(ir,X(ir,X(os,jT))),X(fw,ds)),_i(bN,fw,aT),X(_I(iH,ak),aj),E(_I(X(fw,eh),gD),al),ea);iH=_a(E(_I(cV,bQ),aF),_i(X(hO,X(eU,hP)),X(l,kK),X(eA,bQ)),_i(hb,ak,aj),_i(X(bQ,mT),lA,al),bD);bQ=_a(X(_I(X(l,kz),X(fC,X(nC,hN))),X(gR,ft)),X(H(cA,gR),aG),_i(X(fa,i9),ak,aj),X(_I(X(gR,kW),j_),al),hH);gR=_a(X(_I(dq,oM),aS),X(H(iD,iR),X(oM,cX)),E(A(i2,ak),aj),X(H(X(eF,iR),bb),al),hB);iR=_a(_f(X(d,iE),iL,q0),E(A(du,ca),aU),E(A(jG,ak),aj),X(_I(X(ca,ru),df),al),ep);iD=_a(X(G(bk,f1),ay),E(_I(X(lc,hr),kM),qS),E(_I(nm,ak),aj),_h(hr,a5,al),hE);f1=_a(X(G(X(dK,ld),ky),X(dn,bo)),_h(a7,dn,aE),E(_I(g8,ak),aj),E(A(dK,bP),al),en);g8=_a(E(_I(bk,oJ),ay),X(H(X(am,pq),ma),X(j,ek)),_f(kF,ak,aj),X(G(in,bb),al),di);in=_a(_h(X(am,pm),X(az,hd),X(cC,bo)),_i(a7,cC,aE),_h(X(as,bO),ak,aj),X(_I(X(lQ,mV),df),al),hF);cC=_a(_f(dq,eJ,aS),_f(X(eF,jg),l2,X(cX,eJ)),_f(nc,ak,aj),_h(jg,a5,al),hC);jg=_a(X(H(X(h3,jJ),io),X(lJ,fs)),X(H(du,lJ),aU),_h(rz,ak,aj),E(_I(jJ,bP),al),d4);jJ=_a(X(H(cV,er),aF),X(H(kK,iA),bc),X(G(aC,ak),aj),E(A(X(er,iz),gD),al),hA);iA=_a(X(_I(kz,qj),jv),E(_I(cA,fu),aG),X(H(iZ,ak),aj),E(A(X(fu,kU),dk),al),aJ);iZ=_a(_i(bZ,lL,aQ),E(A(X(cP,X(eR,hP)),X(l,iw)),X(lL,dH)),X(G(i9,ak),aj),X(_I(X(lL,kT),j_),al),hD);i9=_a(E(_I(X(l,ir),X(ga,X(fA,hN))),X(lG,ds)),_f(bN,lG,aT),X(G(X(bX,hb),ak),aj),_i(X(lG,iO),lA,al),eg);hb=_a(E(A(by,l5),aS),_f(kJ,X(n7,hX),X(cn,l5)),_f(nh,ak,aj),_f(jq,ii,al),hy);jq=_a(_i(kA,qk,X(mz,dI)),X(_I(cR,mz),aU),_f(i0,ak,aj),E(A(X(mz,mY),kh),al),hG);\
i0=_a(_h(cs,lS,ay),X(H(_j(eT,f7,hP),X(l,kL)),X(lS,dG)),_f(jk,ak,aj),X(H(X(an,X(lS,jk)),lr),al),aK);jk=_a(E(A(X(l,g1),X(cU,X(gu,hN))),X(lK,cT)),X(G(bB,lK),aE),_h(X(fc,bm),ak,aj),_i(X(lK,m_),ow,al),eo);bm=_a(X(H(cW,iq),aQ),X(_I(X(d,kI),X(h9,cw)),cN),X(G(pH,ak),aj),_i(X(hh,dT),fP,al),bW);iq=_a(X(G(X(am,ps),X(gC,fL)),at),E(_I(dt,fz),aT),X(G(X(as,iY),ak),aj),X(_I(X(fz,q3),gF),al),dw);cw=_a(_i(bn,cM,aF),E(_I(jx,kN),pa),X(G(ng,ak),aj),E(A(jo,kk),al),bt);jo=_a(E(A(X(j4,hu),kx),qA),_f(a_,br,aG),X(G(js,ak),aj),E(_I(hu,ik),al),d3);js=_a(E(_I(bn,qq),aF),X(_I(iK,p9),pX),_i(X(au,iT),ak,aj),X(_I(qK,gF),al),bH);iK=_a(X(H(kI,ig),X(oQ,cb)),X(H(a_,oQ),aG),X(_I(X(as,rd),ak),aj),X(_I(et,fP),al),bi);et=_a(_h(bn,cB,aF),X(G(p9,qs),mm),X(_I(X(dv,iT),ak),aj),_i(X(dv,hh),gF,al),db);hh=_a(X(_I(kI,X(aH,jB)),X(lM,cb)),X(_I(a_,lM),aG),X(_I(X(lh,cD),ak),aj),X(_I(qO,fP),al),bS);jB=_a(_i(cs,kE,ay),_f(X(n3,hV),X(d,kt),ji),E(A(hk,ak),aj),_h(X(an,X(kE,hk)),ii,al),d6);ji=_a(X(G(ks,oT),X(cT,fv)),E(_I(bB,fv),aE),E(A(np,ak),aj),E(A(jA,kh),al),d7);jA=_a(_h(jK,gP,lb),_i(bF,_j(f6,fm,dr),X(hM,gP)),E(_I(X(kd,bI),ak),aj),E(_I(X(gP,mM),kd),aR),dX);gP=_a(_f(pU,X(ll,X(fn,k4)),X(oD,j5)),X(G(jQ,oD),jW),E(_I(X(oE,c4),ak),aj),_h(X(ll,c4),bw,aR),d0);c4=_a(_h(bZ,X(co,dM),aQ),_i(X(n5,fr),X(aH,iw),X(co,jl)),X(_I(X(au,fG),ak),aj),E(_I(X(cl,qW),gD),al),cI);jl=_a(_i(lO,X(os,gi),X(ds,fk)),X(_I(bN,fk),aT),_i(iN,ak,aj),E(_I(X(an,X(fk,iN)),dk),al),bT);iN=_a(X(H(jV,gO),jY),X(_I(gd,_j(nE,j6,dr)),X(k2,gO)),_i(X(km,fj),ak,aj),E(_I(X(gO,mN),km),aR),bx);gO=_a(X(H(pV,X(eq,X(fp,k4))),X(fS,lg)),E(_I(hU,fS),gh),X(_I(X(eM,cg),ak),aj),E(_I(ja,kc),aR),ei);ja=_a(_i(dq,oL,aS),_h(oS,mp,X(oL,cX)),E(A(X(au,i2),ak),aj),_i(X(oS,X(mp,eF)),df,al),d5);i2=_a(X(_I(X(l,io),X(ou,hV)),X(kZ,q0)),E(_I(du,X(kZ,ca)),aU),E(A(X(as,jG),ak),aj),X(H(X(iL,rq),bb),al),d8);jG=_a(_i(bk,qf,ay),E(_I(X(f2,hr),kB),X(cO,qS)),E(A(X(au,nm),ak),aj),E(_I(X(qf,X(eY,jC)),bP),al),dU);hr=_a(X(H(kr,X(li,d2)),X(oN,bo)),E(_I(a7,oN),aE),E(A(iI,ak),aj),_h(X(nu,dK),a5,al),d1);iI=_a(E(A(bk,oK),ay),E(_I(iv,iE),X(oK,dE)),_f(X(au,kF),ak,aj),X(_I(X(ma,f2),df),al),bq);iv=_a(X(G(pk,X(og,fo)),X(lR,bo)),X(_I(a7,lR),aE),_h(bO,ak,aj),X(H(X(lR,X(an,bO)),bb),al),bE);bO=_a(_f(bk,ko,ay),_f(iE,X(ma,iE),ek),_h(X(kF,j2),ak,aj),_i(X(oJ,bY),df,al),cL);ek=_a(X(H(pk,hd),X(lQ,bo)),X(H(a7,lQ),aE),_h(pe,ak,aj),X(G(X(hd,le),bb),al),bp);hd=_a(X(G(cV,h5),aF),_f(X(of,gi),oV,X(co,bc)),X(H(qh,ak),aj),E(A(iV,dk),al),ba);iV=_a(_f(lN,X(nU,fr),X(co,jv)),E(A(cA,oP),aG),X(G(hj,ak),aj),E(A(aV,gD),al),ec);jv=_a(_f(k6,gQ,hZ),E(_I(mk,_j(f8,eI,dr)),X(gQ,lf)),X(G(X(eM,bg),ak),aj),E(A(X(gQ,ej),kc),aR),dV);gQ=_a(E(A(ml,X(nF,X(cQ,X(k4,ml)))),X(dd,k3)),_i(jP,dd,k9),X(H(X(eM,kX),ak),aj),E(A(X(dd,el),km),aR),cc);dd=_a(_f(by,fV,aS),E(A(oR,X(d,ks)),X(cn,fV)),_h(jy,ak,aj),E(_I(X(fV,X(an,jy)),kh),al),d9);jy=_a(_i(kt,X(n2,hV),X(gs,dI)),X(H(cR,gs),aU),_h(X(oU,hk),ak,aj),_f(X(qk,q8),ii,al),eb);hk=_a(X(_I(jN,im),k_),_i(mj,X(lk,X(ez,dr)),X(im,j3)),_f(iU,ak,aj),_f(X(oE,X(lk,iU)),bw,aR),dW);iU=_a(_f(g4,X(dj,X(cq,X(dr,bF))),X(jO,gM)),E(A(jM,gM),la),_f(X(lj,kY),ak,aj),E(A(X(gM,nk),kd),aR),dZ);bF=_a(X(_I(cW,X(lt,qq)),aQ),X(H(X(h9,fr),X(l,kw)),X(k0,cN)),X(G(X(au,pH),ak),aj),_i(X(qK,dT),gF,al),cf);dT=_a(_i(oZ,gC,X(k0,at)),_h(dt,X(k0,fz),aT),X(G(iY,ak),aj),X(_I(X(bU,X(oZ,gC)),fP),al),dg);iY=_a(X(_I(bn,oF),aF),X(G(X(fL,jx),is),X(co,pa)),X(H(eW,ak),aj),E(A(X(oF,fx),ik),al),bC);jx=_a(X(H(gS,X(jr,hu)),X(co,qA)),_h(a_,oI,aG),X(H(rf,ak),aj),E(_I(X(oI,nt),kk),al),fT);hu=_a(E(A(bn,g6),aF),_f(X(aI,mh),mb,X(b_,g6)),X(_I(iS,ak),aj),X(G(hg,gK),am),hx);g6=_a(_h(kG,pN,X(aN,cb)),X(G(a_,aN),aG),_i(aY,ak,aj),X(G(X(eH,jb),aO),am),ed);aY=_a(_h(cW,l6,aQ),X(_I(X(j1,jm),X(d,eO)),X(l6,eK)),_i(q6,ak,aj),_f(jm,kj,am),cY);jm=_a(X(G(X(bU,jn),lZ),X(gv,fq)),X(_I(dt,gv),aT),X(_I(qU,ak),aj),_f(jn,ij,am),ef);jn=_a(X(_I(cs,fF),ay),_i(pP,X(om,g3),X(fF,dG)),E(A(c5,ak),aj),_f(X(fF,dN),kg,am),hz);c5=_a(_f(o9,X(iP,jF),X(cT,c2)),E(A(bB,c2),aE),E(A(aL,ak),aj),E(_I(na,ic),am),aw);iP=_a(X(G(by,dQ),aS),_h(X(eS,X(nH,kq)),X(aI,pQ),X(cn,dQ)),E(A(hf,ak),aj),X(H(X(dQ,cJ),ox),am),dh);dQ=_a(_i(pO,_j(fB,eu,gN),X(l8,dI)),_h(cR,l8,aU),E(_I(hp,ak),aj),X(_I(_j(an,l8,hp),ls),am),em);hp=_a(E(_I(bZ,cG),aQ),X(_I(pR,iB),X(cG,dH)),X(_I(he,ak),aj),_f(X(cG,eQ),ki,am),bu);iB=_a(_i(mg,_j(oq,g3,ha),pF),X(H(bN,aP),aT),_i(da,ak,aj),_f(X(aP,eh),gE,am),ea);da=_a(_f(cV,av,aF),E(A(X(f_,X(eU,kq)),X(aI,ha)),X(eA,av)),X(_I(hc,ak),aj),X(H(X(av,mT),lE),am),bD);av=_a(E(_I(X(aI,mf),_j(fC,gm,gN)),X(dO,ft)),_i(cA,dO,aG),X(_I(X(fa,i8),ak),aj),X(G(X(dO,kW),lw),am),hH);dO=_a(X(G(dq,mD),aS),E(A(X(d,aZ),X(ok,kv)),X(cX,mD)),E(_I(c_,ak),aj),X(_I(X(an,X(mD,c_)),aq),am),hB);c_=_a(X(G(ih,qH),q1),_h(du,lP,aU),E(_I(X(as,ht),ak),aj),X(G(jz,gJ),am),ep);jz=_a(X(_I(bk,gj),ay),X(G(jE,pS),qQ),E(A(qZ,ak),aj),E(_I(jH,ia),am),hE);jE=_a(E(_I(X(f5,ld),X(az,ff)),X(bo,g7)),E(A(a7,g7),aE),E(A(g9,ak),aj),_f(f5,lz,am),en);g9=_a(_f(bk,l9,ay),_h(X(aI,kH),mc,X(j,hn)),_h(mZ,ak,aj),_i(X(kQ,iC),aq,am),di);g7=_a(X(H(md,X(az,jc)),X(aW,bo)),X(H(a7,aW),aE),_f(qx,ak,aj),X(G(i4,gJ),am),hF);i4=_a(E(_I(dq,l7),aS),X(_I(X(eF,jh),X(d,ff)),X(l7,cX)),_h(nd,ak,aj),E(_I(jh,ia),am),hC);jh=_a(E(A(X(h3,jI),lY),X(ct,fs)),_i(du,ct,aU),_f(ry,ak,aj),_h(jI,lz,am),d4);jI=_a(_i(cV,fE,aF),E(_I(ha,pK),X(eA,fE)),X(H(gr,ak),aj),_h(X(fE,iz),gE,am),hA);ha=_a(_h(mf,qo,ju),_f(cA,kO,aG),X(G(X(fa,he),ak),aj),_h(X(kO,kU),ki,am),aJ);he=_a(X(H(bZ,a6),aQ),_i(X(eR,X(nI,kq)),X(aI,pR),X(a6,dH)),X(H(i8,ak),aj),X(G(X(a6,kT),lw),am),hD);i8=_a(X(_I(X(aI,mg),X(h1,X(fA,gN))),X(ds,mC)),E(_I(bN,mC),aT),X(H(X(bX,hc),ak),aj),X(H(X(mC,iO),lE),am),eg);hc=_a(_h(by,fl,aS),_i(pQ,X(oj,g3),X(cn,fl)),_h(dJ,ak,aj),E(A(X(pb,rp),ic),am),hy);dJ=_a(_f(me,qn,X(eL,dI)),X(G(cR,eL),aU),_h(hl,ak,aj),_h(X(eL,mY),kg,am),hG);hl=_a(E(A(cs,a9),ay),_h(X(eT,X(nG,kq)),X(d,pO),X(a9,dG)),_h(jj,ak,aj),X(_I(_j(an,a9,jj),ls),am),aK);jj=_a(_i(X(aI,o9),X(gu,X(nK,gN)),X(cT,fW)),X(_I(bB,fW),aE),_f(X(fc,hf),ak,aj),X(H(X(fW,m_),ox),am),eo);hf=_a(_i(cW,iG,aQ),E(_I(X(aH,pL),X(h7,kv)),X(iG,eK)),X(H(ch,ak),aj),X(H(X(hg,i7),gK),am),bW);iG=_a(_f(X(az,mi),qC,X(fD,fq)),_f(dt,fD,aT),X(H(X(as,iX),ak),aj),X(G(jd,aO),am),dw);jd=_a(X(H(bn,mB),aF),X(G(X(gk,hs),pT),X(b_,mB)),X(H(ho,ak),aj),_f(hs,kj,am),bt);ho=_a(X(H(X(j4,hv),o7),X(fh,qB)),E(_I(a_,dA),aG),X(H(jt,ak),aj),_h(hv,ij,am),d3);jt=_a(_f(bn,iy,aF),E(_I(X(h8,f3),qp),X(ar,pC)),X(_I(X(au,iS),ak),aj),X(H(iu,aO),am),bH);iy=_a(_h(pM,X(oh,fy),X(mJ,cb)),_i(a_,mJ,aG),_i(qX,ak,aj),X(H(bs,gK),am),bi);bs=_a(E(A(bn,cF),aF),_f(qp,mb,pC),_i(X(dv,iS),ak,aj),X(H(X(dv,hg),aO),am),db);hg=_a(E(_I(pM,cj),X(mA,cb)),X(G(a_,mA),aG),_i(qF,ak,aj),X(G(jb,gK),am),bS);jb=_a(_i(cs,mL,ay),E(_I(X(om,fK),X(aH,pP)),X(mL,dG)),E(_I(i1,ak),aj),E(A(X(mL,X(an,i1)),ic),am),d6);i1=_a(X(H(lV,X(oT,jF)),X(cT,ce)),E(_I(bB,ce),aE),E(_I(cm,ak),aj),_h(X(nx,na),kg,am),d7);jF=_a(E(A(jK,gW),lb),E(A(oG,X(fm,X(gq,gZ))),X(hM,gW)),E(A(X(ly,bI),ak),aj),_f(X(gW,mM),ly,aX),dX);gW=_a(X(G(X(d,l0),X(ln,X(fn,fi))),X(l_,j5)),X(_I(jQ,l_),jW),E(A(X(l_,X(an,ck)),ak),aj),E(_I(ck,j9),aX),d0);ck=_a(_h(bZ,gw,aQ),X(H(X(oi,fy),X(d,lW)),X(gw,dH)),_i(mX,ak,aj),_f(i_,gE,am),cI);i_=_a(X(_I(lX,X(oq,f3)),X(fh,pF)),X(_I(bN,pE),aT),X(_I(iM,ak),aj),_f(X(pE,X(an,iM)),ki,am),bT);iM=_a(_i(jV,d_,jY),E(_I(eV,X(nL,X(j6,gZ))),X(k2,d_)),X(_I(X(kl,fj),ak),aj),_f(X(d_,mN),kl,aX),bx);d_=_a(_h(X(d,bA),_j(fp,gn,fi),X(gX,lg)),_f(hU,gX,gh),_i(X(j7,cg),ak,aj),_f(X(gX,bK),kb,aX),ei);gX=_a(X(H(dq,g2),aS),X(H(X(ok,l1),X(d,md)),X(cX,g2)),E(_I(cE,ak),aj),X(G(X(g2,X(an,cE)),gJ),am),d5);cE=_a(E(_I(X(aI,lY),X(ot,fK)),ri),_f(du,rn,aU),E(_I(ht,ak),aj),X(_I(nq,aq),am),d8);ht=_a(_i(bk,bG,ay),_f(X(f2,jH),kH,X(ex,qQ)),E(_I(rg,ak),aj),_h(rt,lz,am),dU);jH=_a(X(G(ff,X(oy,d2)),X(bo,qe)),E(_I(a7,qe),aE),E(_I(iJ,ak),aj),E(A(X(nx,f5),ia),am),d1);iJ=_a(_h(bk,cu,ay),X(_I(iC,g_),X(ar,hn)),_h(X(au,mZ),ak,aj),X(H(X(mc,f2),gJ),am),bq);iC=_a(_f(aZ,_j(gt,nJ,l1),X(bo,bV)),X(G(a7,bV),aE),_f(kS,ak,aj),X(_I(iQ,aq),am),bE);iQ=_a(E(_I(bk,aM),ay),X(G(g_,mc),hn),_f(X(j2,mZ),ak,aj),X(H(X(l9,bY),gJ),am),cL);hn=_a(_h(aZ,jc,X(bo,it)),_i(a7,it,aE),_f(mn,ak,aj),_i(qr,aq,am),bp);jc=_a(X(G(cV,pG),aF),E(_I(X(ol,f3),X(d,lX)),X(eA,pG)),X(G(X(au,gr),ak),aj),_h(X(pK,qG),ki,am),ba);f3=_a(_h(lW,X(oo,fy),X(fh,ju)),E(A(cA,X(fh,kO)),aG),X(H(X(mX,bR),ak),aj),_h(X(qo,je),gE,am),ec);ju=_a(E(_I(k6,de),hZ),X(_I(bA,X(eI,X(h4,gZ))),X(de,lf)),X(H(X(j7,bg),ak),aj),_h(X(de,ej),kb,aX),dV);bA=_a(X(H(X(d,eV),X(h2,X(cQ,fi))),X(k3,gY)),X(H(jP,gY),k9),X(G(X(j7,kX),ak),aj),_h(X(gY,el),kl,aX),cc);gY=_a(_f(by,dF,aS),_h(pb,o_,X(cn,dF)),_f(i3,ak,aj),_f(X(an,X(dF,i3)),kg,am),d9);i3=_a(X(_I(hJ,X(on,fK)),X(mK,dI)),X(H(cR,mK),aU),_f(qN,ak,aj),E(_I(jf,ic),am),eb);jf=_a(X(G(jN,bf),k_),E(A(l0,_j(ez,fg,gZ)),X(bf,j3)),_h(dz,ak,aj),E(A(X(bf,X(an,dz)),j9),aX),dW);dz=_a(X(G(X(f9,g4),X(hY,X(cq,fi))),X(jO,dc)),_h(jM,dc,la),_h(X(lm,kY),ak,aj),_h(X(dc,nk),ly,aX),dZ);g4=_a(X(G(cW,qd),aQ),_h(X(h7,fy),pL,X(qd,eK)),X(H(X(au,ch),ak),aj),X(G(X(iu,i7),aO),am),cf);i7=_a(E(A(mi,mS),X(bo,pD)),E(A(dt,X(i,pD)),aT),X(H(iX,ak),aj),X(H(X(bU,X(mi,mS)),gK),am),dg);iX=_a(X(_I(bn,dP),aF),X(_I(X(iW,hs),mh),X(b_,dP)),X(G(eZ,ak),aj),_f(X(dP,X(ij,fx)),ij,am),bC);hs=_a(X(G(eO,X(jr,hv)),qB),_h(a_,dL,aG),X(G(nn,ak),aj),_h(X(dL,rl),kj,am),fT);hv=_a(E(A(bn,pv),aF),E(_I(X(aB,is),lT),X(ao,ms)),_i(i6,ak,aj),E(A(mW,gL),al),hx);hx=_a(_h(X(aB,gS),rr,X(bh,cb)),X(G(a_,bh),aG),X(_I(nb,ak),aj),E(A(X(eH,qP),gG),al),ed);ed=_a(_h(cW,gp,aQ),X(H(ph,X(ph,X(j1,ro))),X(gp,eK)),X(_I(q4,ak),aj),X(_I(ro,lC),al),cY);cY=_a(X(_I(o0,X(o0,X(bU,q5))),X(eG,fq)),X(_I(dt,eG),aT),_i(qT,ak,aj),X(_I(q5,ka),al),ef);ef=_a(X(_I(cs,fU),ay),X(_I(X(n9,dl),X(am,kL)),cd),E(_I(q_,ak),aj),_i(X(fU,dN),kf,al),hz);hz=_a(_h(X(n1,jU),X(am,g1),X(cT,fY)),E(A(bB,fY),aE),E(_I(mR,ak),aj),X(G(X(an,X(fY,mR)),ib),al),aw);aw=_a(X(G(by,lH),aS),_f(X(eS,X(nN,hS)),X(aB,kJ),X(cn,lH)),E(_I(eX,ak),aj),E(_I(X(lH,cJ),ov),al),dh);dh=_a(X(H(X(d,p6),_j(fB,dp,hW)),X(gx,dI)),_h(cR,gx,aU),E(A(nj,ak),aj),_f(X(an,X(gx,nj)),lq,al),em);em=_a(E(_I(bZ,pz),aQ),X(G(pJ,p4),X(eC,rh)),_i(fd,ak,aj),_i(X(pz,eQ),kn,al),bu);bu=_a(_i(X(n_,jU),p5,X(ds,fI)),X(H(bN,fI),aT),X(_I(qg,ak),aj),_i(X(fI,eh),gH,al),ea);ea=_a(_f(cV,mx,aF),E(_I(_j(eU,nM,hS),X(aB,kK)),X(eA,mx)),_i(mO,ak,aj),E(_I(X(mx,mT),lB),al),bD);bD=_a(_f(po,X(fC,X(nP,hW)),X(gT,ft)),_i(cA,gT,aG),_i(X(fa,qM),ak,aj),E(A(X(gT,kW),lu),al),hH);hH=_a(X(G(dq,o2),aS),_h(pY,oO,X(o2,cX)),E(A(cS,ak),aj),_f(X(oO,X(eF,pY)),gA,al),hB);hB=_a(X(_I(X(d,mF),X(op,k8)),q2),_h(du,cx,aU),E(A(rx,ak),aj),E(A(X(cx,ru),fO),al),ep);\
ep=_a(X(_I(bk,ee),ay),X(_I(p7,rs),qR),E(_I(nl,ak),aj),X(G(ns,h_),al),hE);hE=_a(_h(X(am,ky),X(bJ,X(jL,k5)),X(e_,bo)),E(A(a7,e_),aE),E(_I(bz,ak),aj),X(_I(X(be,ku),ke),al),en);en=_a(_f(bk,gU,ay),E(A(pq,lU),X(j,ne)),_f(fX,ak,aj),_h(X(kQ,eN),gA,al),di);di=_a(X(H(pm,qi),X(j,pA)),X(H(a7,bM),aE),_h(X(hw,rB),ak,aj),E(A(X(e9,mV),fO),al),hF);hF=_a(E(_I(dq,go),aS),X(H(pn,X(eF,X(pn,f4))),X(go,cX)),_f(bj,ak,aj),X(G(f4,h_),al),hC);hC=_a(E(A(oY,X(h3,X(oY,rC))),X(gz,fs)),_i(du,gz,aU),_h(rA,ak,aj),_i(rC,ke,al),d4);d4=_a(_i(cV,fb,aF),_f(pI,X(am,kK),c1),X(G(fe,ak),aj),X(_I(X(fb,iz),gH),al),hA);hA=_a(E(A(qm,X(l,po)),X(eC,rm)),_f(cA,aD,aG),X(H(qE,ak),aj),X(_I(X(aD,kU),kn),al),aJ);aJ=_a(X(H(bZ,gb),aQ),X(_I(_j(eR,nO,hS),X(aB,iw)),X(gb,dH)),X(G(qM,ak),aj),E(A(X(gb,kT),lu),al),hD);hD=_a(X(G(pp,X(fA,X(ge,hW))),X(ds,my)),E(_I(bN,my),aT),X(G(X(bX,mO),ak),aj),E(_I(X(my,iO),lB),al),eg);eg=_a(_h(by,gy,aS),X(_I(X(nT,dl),pZ),X(cn,gy)),_f(kR,ak,aj),X(H(X(pc,rp),ib),al),hy);hy=_a(_h(ql,X(am,kA),X(fH,dI)),X(G(cR,fH),aU),_f(ni,ak,aj),X(_I(X(fH,mY),kf),al),hG);hG=_a(E(A(cs,bL),ay),_f(X(bd,X(eT,hS)),p6,X(bL,dG)),_f(ra,ak,aj),_f(X(an,X(bL,ra)),lq,al),aK);aK=_a(X(H(X(aB,g1),X(gu,X(nQ,hW))),X(lI,cT)),X(_I(bB,lI),aE),_h(X(fc,eX),ak,aj),E(_I(X(lI,m_),ov),al),eo);eo=_a(_i(cW,qb,aQ),_f(X(aH,pg),X(n4,gc),X(qb,eK)),X(G(mE,ak),aj),E(_I(X(mW,gB),gL),al),bW);bW=_a(E(_I(ps,X(nS,k8)),X(kD,fq)),_f(dt,kD,aT),X(G(X(as,i5),ak),aj),E(A(X(kD,q3),gG),al),dw);dw=_a(X(H(bn,mu),aF),X(_I(qa,X(gk,X(qa,no))),qc),X(G(nf,ak),aj),X(_I(no,lC),al),bt);bt=_a(X(G(X(am,kx),X(nA,rw)),qz),E(_I(a_,a4),aG),X(G(rk,ak),aj),_i(rv,ka,al),d3);d3=_a(_f(bn,pu,aF),E(A(X(nV,jZ),p_),X(ax,ms)),_i(X(au,i6),ak,aj),E(A(qJ,gG),al),bH);bH=_a(_h(pj,X(j4,nr),mU),_i(a_,mt,aG),X(_I(qY,ak),aj),E(A(nr,gL),al),bi);bi=_a(E(A(bn,eE),aF),E(_I(p_,lT),ms),X(_I(X(dv,i6),ak),aj),E(_I(X(dv,mW),gG),al),db);db=_a(_f(pj,rr,X(ax,mU)),X(G(a_,X(ao,bh)),aG),X(_I(bl,ak),aj),E(A(qP,gL),al),bS);bS=_a(_i(cs,o4,ay),E(A(X(n9,j0),X(d,oW)),X(ew,cd)),E(A(rj,ak),aj),X(H(_j(an,o4,rj),ib),al),d6);d6=_a(_i(X(am,ks),X(n1,jS),X(cT,mv)),E(_I(bB,mv),aE),E(A(cr,ak),aj),_i(X(mv,X(an,cr)),kf,al),d7);d7=_a(E(A(jK,mI),lb),E(_I(X(d,pW),X(eB,X(fm,dm))),X(hM,mI)),E(_I(X(lx,bI),ak),aj),_i(X(mI,mM),lx,aR),dX);dX=_a(X(H(X(aX,pU),_j(fn,lp,jR)),X(pt,j5)),X(_I(jQ,pt),jW),E(_I(X(an,X(kC,cH)),ak),aj),X(G(X(lp,cH),eD),aR),d0);d0=_a(_h(bZ,py,aQ),X(G(X(od,jX),X(aH,p4)),rh),X(_I(qD,ak),aj),X(_I(X(pJ,qW),gH),al),cI);cI=_a(X(G(X(az,p5),X(n_,jZ)),X(ds,gl)),X(_I(bN,gl),aT),_i(qu,ak,aj),X(_I(X(an,X(gl,qu)),kn),al),bT);bT=_a(_i(jV,mH,jY),E(A(X(aX,gd),_j(j6,nR,dm)),X(k2,mH)),_i(X(lD,fj),ak,aj),_i(X(mH,mN),lD,aR),bx);bx=_a(_f(X(aX,pV),X(fp,X(hT,jR)),X(mr,lg)),_f(hU,mr,gh),X(_I(X(dB,cg),ak),aj),_i(X(mr,bK),lv,aR),ei);ei=_a(X(H(dq,o3),aS),X(G(pd,pl),X(o3,cX)),E(A(X(au,cS),ak),aj),E(_I(X(pl,X(pd,eF)),fO),al),d5);d5=_a(_f(oX,ie,X(cx,qI)),_f(du,X(qI,q2),aU),E(A(rB,ak),aj),_f(X(ie,h3),gA,al),d8);d8=_a(_i(bk,eY,ay),_h(X(f2,ns),X(am,kB),X(ew,qR)),E(A(X(au,nl),ak),aj),X(_I(jC,ke),al),dU);dU=_a(X(_I(l3,bJ),X(bo,dS)),E(_I(a7,dS),aE),E(A(mP,ak),aj),X(H(X(an,X(dS,mP)),h_),al),d1);d1=_a(_h(bk,X(ax,fJ),ay),_i(eN,mF,X(ax,ne)),_f(X(au,fX),ak,aj),E(A(X(lU,f2),fO),al),bq);bq=_a(E(_I(mo,X(n6,jS)),X(bo,dR)),X(G(a7,dR),aE),_h(mQ,ak,aj),_f(X(dR,qw),gA,al),bE);bE=_a(E(_I(bk,fJ),ay),X(_I(mF,lU),ne),_h(X(fX,j2),ak,aj),E(_I(X(gU,bY),fO),al),cL);cL=_a(_h(mo,qi,pA),_i(a7,e9,aE),_h(pf,ak,aj),_h(X(e9,X(h0,qw)),gA,al),bp);bp=_a(X(G(cV,X(eC,fb)),aF),E(A(X(oc,jZ),X(am,oV)),X(eC,c1)),X(H(X(au,fe),ak),aj),_i(X(pI,qG),kn,al),ba);ba=_a(E(A(X(am,lN),X(oe,jX)),rm),E(A(cA,e8),aG),X(G(qL,ak),aj),_i(X(qm,je),gH,al),ec);ec=_a(E(_I(k6,mq),hZ),_i(X(aX,mk),X(eI,X(ey,dm)),X(mq,lf)),X(G(X(dB,bg),ak),aj),X(_I(X(mq,ej),lv),aR),dV);dV=_a(X(G(X(aX,ml),X(cQ,X(hQ,jR))),X(k3,mG)),X(H(jP,mG),k9),X(H(X(dB,kX),ak),aj),X(_I(X(mG,el),lD),aR),cc);cc=_a(_f(by,mw,aS),_f(pc,X(az,pZ),X(cn,mw)),_h(es,ak,aj),X(_I(X(an,X(mw,es)),kf),al),d9);d9=_a(X(G(oW,X(n0,j0)),X(o5,dI)),X(H(cR,o5),aU),_h(X(as,ni),ak,aj),X(G(X(ql,q8),ib),al),eb);eb=_a(X(G(jN,fZ),k_),E(_I(X(aX,mj),X(hK,X(ez,dm))),X(fZ,j3)),_f(dD,ak,aj),X(H(X(an,X(fZ,dD)),eD),aR),dW);dW=_a(X(H(pW,_j(cq,gf,jR)),X(jO,g5)),_h(jM,g5,la),_f(X(j8,kY),ak,aj),X(_I(X(g5,nk),lx),aR),dZ);dZ=_a(X(G(cW,ix),aQ),_f(X(n4,jX),pg,X(ix,eK)),X(G(X(au,mE),ak),aj),E(_I(X(qJ,gB),gG),al),cf);cf=_a(_h(l4,qv,X(fq,px)),E(A(dt,px),aT),X(G(i5,ak),aj),E(A(X(bU,X(l4,qv)),gL),al),dg);dg=_a(X(_I(bn,qy),aF),_i(X(iW,no),X(am,is),qt),X(H(kV,ak),aj),_i(X(qy,fx),ka,al),bC);bC=_a(X(_I(X(am,gS),rw),X(eC,qz)),_h(a_,hR,aG),X(H(re,ak),aj),X(_I(X(hR,nt),lC),al),fT);ob(0,0)=hm;ob(0,1)=iF;ob(0,2)=g0;ob(0,3)=jw;ob(0,4)=jp;ob(0,5)=cK;ob(0,6)=jD;ob(0,7)=dC;ob(0,8)=hq;ob(0,9)=gV;ob(0,10)=iH;ob(0,11)=bQ;ob(0,12)=gR;ob(0,13)=iR;ob(0,14)=iD;ob(0,15)=f1;ob(0,16)=g8;ob(0,17)=in;ob(0,18)=cC;ob(0,19)=jg;ob(0,20)=jJ;ob(0,21)=iA;ob(0,22)=iZ;ob(0,23)=i9;ob(0,24)=hb;ob(0,25)=jq;ob(0,26)=i0;ob(0,27)=jk;ob(0,28)=bm;ob(0,29)=iq;ob(0,30)=cw;ob(0,31)=jo;ob(1,0)=js;ob(1,1)=iK;ob(1,2)=et;ob(1,3)=hh;ob(1,4)=jB;ob(1,5)=ji;ob(1,6)=jA;ob(1,7)=gP;ob(1,8)=c4;ob(1,9)=jl;ob(1,10)=iN;ob(1,11)=gO;ob(1,12)=ja;ob(1,13)=i2;ob(1,14)=jG;ob(1,15)=hr;ob(1,16)=iI;ob(1,17)=iv;ob(1,18)=bO;ob(1,19)=ek;ob(1,20)=hd;ob(1,21)=iV;ob(1,22)=jv;ob(1,23)=gQ;ob(1,24)=dd;ob(1,25)=jy;ob(1,26)=hk;ob(1,27)=iU;ob(1,28)=bF;ob(1,29)=dT;ob(1,30)=iY;ob(1,31)=jx;ob(2,0)=hu;ob(2,1)=g6;ob(2,2)=aY;ob(2,3)=jm;ob(2,4)=jn;ob(2,5)=c5;ob(2,6)=iP;ob(2,7)=dQ;ob(2,8)=hp;ob(2,9)=iB;ob(2,10)=da;ob(2,11)=av;ob(2,12)=dO;ob(2,13)=c_;ob(2,14)=jz;ob(2,15)=jE;ob(2,16)=g9;ob(2,17)=g7;ob(2,18)=i4;ob(2,19)=jh;ob(2,20)=jI;ob(2,21)=ha;ob(2,22)=he;ob(2,23)=i8;ob(2,24)=hc;ob(2,25)=dJ;ob(2,26)=hl;ob(2,27)=jj;ob(2,28)=hf;ob(2,29)=iG;ob(2,30)=jd;ob(2,31)=ho;ob(3,0)=jt;ob(3,1)=iy;ob(3,2)=bs;ob(3,3)=hg;ob(3,4)=jb;ob(3,5)=i1;ob(3,6)=jF;ob(3,7)=gW;ob(3,8)=ck;ob(3,9)=i_;ob(3,10)=iM;ob(3,11)=d_;ob(3,12)=gX;ob(3,13)=cE;ob(3,14)=ht;ob(3,15)=jH;ob(3,16)=iJ;ob(3,17)=iC;ob(3,18)=iQ;ob(3,19)=hn;ob(3,20)=jc;ob(3,21)=f3;ob(3,22)=ju;ob(3,23)=bA;ob(3,24)=gY;ob(3,25)=i3;ob(3,26)=jf;ob(3,27)=dz;ob(3,28)=g4;ob(3,29)=i7;ob(3,30)=iX;ob(3,31)=hs;ob(4,0)=hv;ob(4,1)=hx;ob(4,2)=ed;ob(4,3)=cY;ob(4,4)=ef;ob(4,5)=hz;ob(4,6)=aw;ob(4,7)=dh;ob(4,8)=em;ob(4,9)=bu;ob(4,10)=ea;ob(4,11)=bD;ob(4,12)=hH;ob(4,13)=hB;ob(4,14)=ep;ob(4,15)=hE;ob(4,16)=en;ob(4,17)=di;ob(4,18)=hF;ob(4,19)=hC;ob(4,20)=d4;ob(4,21)=hA;ob(4,22)=aJ;ob(4,23)=hD;ob(4,24)=eg;ob(4,25)=hy;ob(4,26)=hG;ob(4,27)=aK;ob(4,28)=eo;ob(4,29)=bW;ob(4,30)=dw;ob(4,31)=bt;ob(5,0)=d3;ob(5,1)=bH;ob(5,2)=bi;ob(5,3)=db;ob(5,4)=bS;ob(5,5)=d6;ob(5,6)=d7;ob(5,7)=dX;ob(5,8)=d0;ob(5,9)=cI;ob(5,10)=bT;ob(5,11)=bx;ob(5,12)=ei;ob(5,13)=d5;ob(5,14)=d8;ob(5,15)=dU;ob(5,16)=d1;ob(5,17)=bq;ob(5,18)=bE;ob(5,19)=cL;ob(5,20)=bp;ob(5,21)=ba;ob(5,22)=ec;ob(5,23)=dV;ob(5,24)=cc;ob(5,25)=d9;ob(5,26)=eb;ob(5,27)=dW;ob(5,28)=dZ;ob(5,29)=cf;ob(5,30)=dg;ob(5,31)=bC;oa(0)=A(_e(O(hm,iF),O(g0,jw),O(O(jp,cK),O(jD,dC)),O(O(O(hq,gV),O(iH,bQ)),O(O(gR,iR),O(iD,f1))),O(O(O(O(g8,in),O(cC,jg)),O(O(jJ,iA),O(iZ,i9))),O(O(O(hb,jq),O(i0,jk)),O(O(bm,iq),O(cw,jo))))),ab);oa(1)=A(_e(O(js,iK),O(et,hh),O(O(jB,ji),O(jA,gP)),O(O(O(c4,jl),O(iN,gO)),O(O(ja,i2),O(jG,hr))),O(O(O(O(iI,iv),O(bO,ek)),O(O(hd,iV),O(jv,gQ))),O(O(O(dd,jy),O(hk,iU)),O(O(bF,dT),O(iY,jx))))),ab);oa(2)=A(_e(O(hu,g6),O(aY,jm),O(O(jn,c5),O(iP,dQ)),O(O(O(hp,iB),O(da,av)),O(O(dO,c_),O(jz,jE))),O(O(O(O(g9,g7),O(i4,jh)),O(O(jI,ha),O(he,i8))),O(O(O(hc,dJ),O(hl,jj)),O(O(hf,iG),O(jd,ho))))),ab);oa(3)=A(_e(O(jt,iy),O(bs,hg),O(O(jb,i1),O(jF,gW)),O(O(O(ck,i_),O(iM,d_)),O(O(gX,cE),O(ht,jH))),O(O(O(O(iJ,iC),O(iQ,hn)),O(O(jc,f3),O(ju,bA))),O(O(O(gY,i3),O(jf,dz)),O(O(g4,i7),O(iX,hs))))),ab);oa(4)=A(_e(O(hv,hx),O(ed,cY),O(O(ef,hz),O(aw,dh)),O(O(O(em,bu),O(ea,bD)),O(O(hH,hB),O(ep,hE))),O(O(O(O(en,di),O(hF,hC)),O(O(d4,hA),O(aJ,hD))),O(O(O(eg,hy),O(hG,aK)),O(O(eo,bW),O(dw,bt))))),ab);oa(5)=A(_e(O(d3,bH),O(bi,db),O(O(bS,d6),O(d7,dX)),O(O(O(d0,cI),O(bT,bx)),O(O(ei,d5),O(d8,dU))),O(O(O(O(d1,bq),O(bE,cL)),O(O(bp,ba),O(ec,dV))),O(O(O(cc,d9),O(eb,dW)),O(O(dZ,cf),O(dg,bC))))),ab);\
}while(0)
#endif
#ifndef S3B_H7_6C_Y22_1_Y23_1_H
#define S3B_H7_6C_Y22_1_Y23_1_H
#define S3B_H7_6C_Y22_1_Y23_1_N_CORNERS 6u
#define S3B_H7_6C_Y22_1_Y23_1_N_XOR 2670u
#define S3B_H7_6C_Y22_1_Y23_1_N_AND 992u
#define S3B_H7_6C_Y22_1_Y23_1_N_OR 954u
#define S3B_H7_6C_Y22_1_Y23_1_N_NOT 1552u
#define S3B_H7_6C_Y22_1_Y23_1_N_OPS 4616u
#define S3B_H7_6C_Y22_1_Y23_1_EVAL(oa,ob) do{\
u16 a7,fd,ch,a9,aj,ak,an,aK,cj,dC,aG,ck,aA,dD,av,aT,a_,aU,aV,ep,aP,ao,as,aq,al,am,aF,bs,g9,au,bh,ba,ay,cS,bi,i3,g_,fe,ff,bt,fK,eq,bu,cT,dE,fg,fh,aW,bb,bw,ha,er,aw,aL,es,aB,bJ,ap,bT,ar,cU,hb,hc,bj,fL,ax,aH,aM,bc,fM,bK,aN,et,aI,dF,hd,bx,fN,by,cl,at,cV,bd,he,i4,hf,aJ,aQ,dG,hg,bz,dH,bk,eu,bA,fO,bL,hh,aO,cW,bl,fi,hj,ew,fP,hk,bU,dI,bM,ex,bN,bV,cX,aC,cY,cm,ey,bB,cZ,fQ,fj,fk,fl,ez,eA,eB,i5,mp,c1,eC,fm,fR,c2,fS,bm,c4,a4,a5,c5,aX,c_,aY,bn,i6,fT,da,bC,dJ,dK,bW,jY,eD,eE,mq,cn,db,fU,dL,hl,fn,fo,co,fV,mr,cq,dM,bX,az,i7,i8,i9,bo,cr,bO,bD,dc,fp,bY,eF,ms,cs,fW,hm,fX,a6,dd,fY,hn,jZ,j0,fZ,ho,aD,j1,bZ,de,j2,aR,f1,j3,j4,be,eG,i_,j5,hp,ct,dN,fq,bE,df,fr,f2,bp,mt,dg,aZ,cu,j6,aE,hq,j7,j8,cw,j9,f3,f4,j_,hr,mu,dh,f5,ka,ja,kb,bP,jb,jc,f6,kc,eH,cx,kd,ke,jd,f7,di,hs,dj,kf,dO,cA,dP,mv,dQ,fs,cB,f8,cC,cD,bF,f9,b_,ca,mw,ht,bf,eI,aS,f_,eJ,bQ,dk,cE,cF,cG,dR,dS,dT,cb,bG,ga,dU,mx,dV,my,ft,fu,cH,dl,dm,eK,gb,gc,gd,eL,dn,mz,mA,mB,kg,bg,fv,fw,fx,fy,fz,ge,hu,hv,gf,fA,cc,gg,mC,dW,cI,gh,hw,kh,mD,dX,mE,hx,bq,hy,dY,hz,dp,dZ,eM,eN,fB,ki,gi,kj,kk,d0,mF,d1,eO,mG,mH,mI,hA,mJ,mK,mL,gj,mM,gk,hB,mN,gl,gm,hC,mO,mP,gn,hD,eP,go,mQ,hE,hF,mR,eQ,bH,mS,hG,hH,hI,hJ,hK,dq,mT,d2,eR,eS,eT,eU,hL,je,kl,mU,eV,mV,jf,dr,br,bI,fC,gp,mW,d3,d4,km,jg,gq,d5,d6,gr,ds,hM,d7,d8,mX,hN,hO,kn,gs,cd,cJ,ko,d9,fD,mY,hP,cK,eW,jh,dt,eX,ji,du,jj,hQ,jk,d_,hR,kq,jl,kr,jm,jn,ks,kt,eY,ku,kv,kw,mZ,m_,na,nb,nc,nd,kx,ky,ne,kz,jo,kA,gt,gu,kB,gv,kC,kD,jp,dv,kE,kF,kG,nf,ng,nh,ni,nj,hS,kH,kI,kJ,cL,kK,nk,hT,nl,fE,fF,jq,jr,hU,ea,eb,ec,nm,nn,js,jt,no,kL,kM,np,kN,nq,ju,jv,hV,gw,jw,kO,hW,kP,kQ,jx,nr,ns,nt,jy,kR,nu,kS,kT,gx,hX,nv,nw,nx,ny,nz,nA,nB,dw,nC,nD,nE,nF,nG,nH,jz,nI,kU,nJ,nK,kV,nL,jA,nM,nN,nO,kW,nP,nQ,kX,jB,cM,cN,dz,dA,ce,kY,nR,kZ,nS,nT,jC,k0,jD,nU,jE,nV,hY,nW,k1,nX,nY,hZ,k2,nZ,n0,k3,jF,jG,k4,n1,jH,n2,k5,k6,k7,k8,n3,n4,n5,n6,n7,n9,k9,k_,n_,la,lb,oc,h0,od,ed,ee,oe,of,og,oh,jI,oi,lc,oj,ok,ol,om,cf,bR,ld,le,on,gy,oo,lf,lg,lh,ef,h1,op,dB,jJ,li,lj,lk,gz,ll,lm,ln,cO,eg,lp,oq,os,lq,ot,ou,jK,h2,ov,ow,jL,ox,lr,ls,oy,lt,lu,oz,oA,oB,oC,lv,oD,oE,oF,oG,oH,oI,oJ,oK,eh,jM,lw,h3,oL,oM,fG,lx,ly,lz,h4,oN,oO,lA,h5,oP,oQ,cP,lB,lC,lD,fH,ei,jN,cg,oR,oS,lE,oT,oU,oV,oW,oX,oY,oZ,o0,o2,jO,jP,h6,o3,ej,o4,h7,o5,gA,lF,lG,o6,o7,o9,h8,o_,pa,pb,gB,lH,lI,pc,lJ,lK,lL,lM,pd,pe,pf,pg,ph,pj,pk,pl,pm,h9,pn,po,pp,h_,lN,lO,cQ,ia,pq,lP,ek,pr,ps,gC,lQ,lR,el,ib,pt,pu,bS,pv,px,lS,lT,lU,lV,py,gD,pz,em,lW,lX,ic,jQ,ie,lY,lZ,l0,pA,ig,en,l1,pB,l2,jR,pC,ih,pD,pE,l3,pF,pG,pH,pI,l4,ii,l5,l6,pJ,gE,pK,pL,pM,pN,ij,pO,pP,pQ,pR,pS,l7,ik,gF,gG,l8,pT,pU,pV,pW,il,pX,cR,gH,eZ,pY,jS,im,in,gI,jT,io,ip,pZ,p4,gJ,p5,iq,p6,p7,p9,p_,qa,qb,l9,ir,e8,is,l_,ma,jU,qc,it,iu,iv,iw,ix,jV,qd,mb,mc,qe,fI,qf,qg,iy,qh,e9,e_,qi,gK,gL,fa,md,iz,me,qj,iA,qk,iB,ql,qm,iC,iD,gM,gN,iE,iF,gO,gP,gQ,gR,iG,mf,iH,iI,qn,mg,qo,jW,iJ,qp,iK,gS,iL,qq,iM,mh,mi,iN,iO,iP,qr,iQ,iR,gT,qs,iS,iT,qt,iU,iV,qu,eo,fJ,mj,mk,jX,iW,fb,fc,qv,iX,iY,gU,iZ,ml,gV,mm,mn,i0,mo,i1,i2,gW,gX,gY,gZ,g0,g1,g2,g3,g4,g5,g6,g7,g8;a7=X(j,Q);fd=X(d,Y);ch=X(k,l);a9=X(Y,aa);aj=X(h,i);ak=X(h,aa);an=X(i,j);aK=X(n,o);cj=X(e,w);dC=X(d,e);aG=X(Q,S);ck=X(h,k);aA=X(T,a7);dD=X(i,a7);av=X(z,fd);aT=X(T,fd);a_=X(T,a9);aU=X(l,a9);aV=X(ch,a9);ep=X(g,X(B,S));aP=X(aj,ck);ao=X(x,ck);ck=X(i,aA);as=X(T,av);aq=X(dC,aT);al=X(ch,a_);am=X(l,a_);aF=X(Y,X(x,aK));bs=_j(z,B,X(o,cj));g9=X(ep,as);au=X(d,aq);bh=X(T,aF);ba=X(aa,bs);ay=X(aT,g9);cS=X(T,g9);bi=_j(a9,ak,ay);i3=_j(S,dD,ay);g_=X(a7,X(aK,ay));ay=X(Q,bi);aK=X(e,ay);fe=X(T,ay);ff=X(i3,ay);bt=_j(g,w,X(j,g_));fK=X(e,fe);eq=X(i,ff);bu=G(k,l);cT=G(l,n);dE=_I(l,a_);fg=H(aT,F);fh=A(d,e);aW=_I(l,a9);bb=H(fd,F);bw=A(ch,a_);ha=A(ch,a9);er=X(j,fg);aw=X(n,dE);aL=X(n,aW);es=X(Q,bb);aB=X(Q,fg);bJ=X(n,bu);ap=X(fg,bb);bb=X(cT,ch);bT=X(F,er);ar=X(l,aw);cU=X(i,aw);hb=X(F,es);hc=X(T,aB);bj=X(aB,cj);fL=X(fh,dC);ax=X(bw,bJ);aH=X(ha,bJ);aM=X(a7,bT);bc=X(Q,bT);fM=X(l,cU);bK=X(aL,a_);aN=X(aL,aU);et=X(cj,hc);aI=X(ch,ax);dF=X(a_,ax);hd=X(a_,aH);bx=X(ap,aH);fN=X(e,aM);by=X(dC,bc);cl=X(cj,bc);bc=X(ax,al);cj=X(aU,bK);at=X(ar,am);cV=X(bb,aF);bd=X(dE,bs);dE=X(aW,bs);aW=X(e,dF);he=X(i,hd);i4=X(fh,g9);hf=X(d,fN);aJ=X(n,by);aQ=X(x,by);dG=X(z,by);hg=X(bJ,by);bJ=X(aT,by);bz=X(i,by);dH=X(d,by);bk=X(d,cl);eu=X(T,cl);bA=X(i,cl);fO=X(i,bc);bL=X(dC,bc);hh=X(i,cj);aO=X(l,at);cW=X(i,at);bl=X(e,at);fi=X(j,cV);hj=X(T,cV);ew=X(cT,bd);fP=X(aU,bd);bd=X(cT,ba);hk=X(cT,dE);cT=X(a9,dE);bU=X(T,i4);dI=X(fL,cS);bM=X(T,aJ);ex=X(l,aJ);bN=X(i,aQ);bV=X(F,aQ);cX=X(T,aQ);aC=X(as,aQ);cY=X(F,dG);cm=X(ax,hg);ey=X(z,bz);bB=X(d,bz);cZ=X(F,bk);fQ=X(T,bk);fj=X(i,bk);fk=X(i,eu);fl=X(he,hh);ez=X(a_,bl);eA=X(l,ew);eB=X(d,fP);i5=X(d,hk);mp=X(d,cT);c1=X(fg,bi);fg=X(es,i3);bi=X(i,bM);eC=X(l,bM);fm=X(d,bM);fR=X(bu,bM);c2=X(F,bM);fS=X(ba,bM);bm=X(d,ex);c4=X(i,ex);a4=X(F,bN);a5=X(d,bN);c5=X(T,bN);aX=X(as,bN);c_=X(T,bV);aY=X(as,bV);bn=X(d,bV);i6=X(ap,cX);fT=X(as,cY);da=X(i,cm);bC=X(F,cm);dJ=X(F,ey);dK=X(T,cZ);bW=X(i,cZ);jY=X(d,cZ);eD=X(i,fQ);eE=X(d,eA);mq=X(bb,g_);bb=X(fh,ay);g_=X(i,fg);cn=X(d,bi);db=X(F,bi);fU=X(l,bi);dL=X(bu,bi);hl=X(ba,bi);fn=X(bd,eC);fo=X(F,bm);co=X(T,bm);fV=X(i,bm);mr=X(bd,c4);cq=X(T,a4);dM=X(d,a4);bX=X(T,a5);az=X(as,a5);i7=X(ap,c5);i8=X(ap,c_);i9=X(d,i6);bo=X(dC,fT);cr=X(F,da);bO=X(d,bC);bD=X(d,dJ);dc=X(i,dK);fp=X(l,eE);bY=X(T,bb);eF=X(dC,bb);ms=X(fL,g_);cs=X(F,cn);fW=X(bu,cn);hm=X(l,cn);fX=X(T,cn);a6=X(l,db);dd=X(bu,db);fY=X(T,db);hn=X(ba,db);jZ=X(bd,fU);j0=X(T,fn);fZ=X(l,fo);ho=X(ap,co);aD=X(av,cq);j1=X(ap,cq);bZ=X(i,bX);de=X(F,bX);j2=X(ap,bX);aR=X(F,az);f1=X(as,i7);j3=X(as,i8);j4=X(at,bo);be=X(ax,cr);eG=X(F,bD);i_=X(ap,dc);j5=X(es,bt);hp=X(dC,bY);ct=X(l,cs);dN=X(bu,cs);fq=X(i,cs);bE=X(i,fW);df=X(T,a6);fr=X(i,a6);f2=X(i,dd);bp=X(n,fY);mt=X(F,jZ);dg=X(T,bZ);aZ=X(av,bZ);cu=X(F,bZ);j6=X(ap,de);aE=X(i,aR);hq=X(d,f1);j7=X(F,f1);j8=X(i,f1);cw=X(T,eG);j9=X(d,i_);f3=X(i,i_);f4=X(bx,bE);j_=X(bd,df);hr=X(d,fr);mu=X(bd,fr);bd=X(an,bp);dh=X(aT,bp);aT=X(d,bp);f5=X(i9,dg);ka=X(ap,cu);ja=X(F,hq);kb=X(i,hq);bP=X(F,cw);jb=X(d,f3);jc=X(F,f3);f6=X(l,X(dE,j5));dE=X(i,j_);kc=X(d,bd);eH=X(F,dh);cx=X(dh,f5);kd=X(i,ja);ke=X(F,jb);jd=X(i,jc);f7=X(F,f6);di=_j(h,S,eH);hs=X(F,cx);dj=X(d,cx);kf=X(d,jd);dO=X(ap,di);cA=X(d,hs);dP=X(i,dO);mv=X(d,dP);dQ=_I(n,bu);fs=H(an,cW);cB=H(dD,aB);f8=H(X(T,cs),aw);cC=_I(as,bD);bD=H(bT,a7);bT=H(X(d,aJ),aw);cD=_I(as,X(d,dG));bF=A(ck,aM);f9=_I(cn,ar);b_=H(av,cw);ca=G(aA,aB);mw=_I(fq,ar);ht=H(av,X(i,bP));bf=_I(aA,aM);eI=_I(fm,ar);aS=A(av,X(i,cw));cw=H(ck,aB);f_=_I(cs,ar);eJ=A(av,bP);bP=A(a7,er);er=G(fZ,aw);a7=A(as,X(d,cY));bQ=_I(dD,aM);dD=G(fX,aw);dk=A(as,eG);eG=G(X(i,aJ),aw);cE=A(ey,as);ey=G(X(F,aJ),aw);cF=A(cY,as);cY=A(db,ar);cG=G(av,dh);dh=A(bM,ar);dR=G(av,bJ);dS=_I(av,fT);dT=A(bi,ar);cb=_I(av,eH);eH=H(aJ,aw);av=H(dG,as);dG=H(fY,aw);bG=H(dJ,as);ga=A(an,X(l,cW));dU=G(ck,es);mx=G(X(ap,cs),aL);cs=A(dj,as);dV=A(aA,hb);my=G(X(ap,fm),aL);fm=A(X(i,cA),as);ft=H(aA,es);es=G(X(ap,fq),aL);fq=_I(X(i,dj),as);dj=_I(ck,hb);hb=G(X(ap,cn),aL);cn=_I(cA,as);cA=_I(fY,ar);fY=H(X(ap,bi),aL);bi=G(as,hs);hs=H(X(ap,c2),aL);ck=G(as,X(fT,f5));fT=H(X(ap,bM),aL);bM=_I(as,X(bJ,f5));f5=H(X(ap,db),aL);db=_I(as,cx);cx=H(X(d,cr),ax);aL=G(j,dF);dF=H(X(d,cm),ax);bJ=G(fW,aI);aA=_I(j,X(aV,ax));fu=G(X(d,f2),aI);cH=G(bE,aI);bE=G(dN,aI);dl=G(bO,ax);dm=G(X(d,da),ax);eK=G(da,ax);da=G(bC,ax);bC=H(dd,aI);gb=H(fR,aI);gc=H(f2,aI);gd=H(dL,aI);eL=H(cm,ax);cm=H(cr,ax);cr=H(an,fO);dn=G(j,bc);bc=A(an,he);he=G(X(bx,dN),aH);dN=_I(j,hd);hd=G(f4,aH);mz=G(X(F,f4),aH);mA=G(X(bx,fW),aH);fW=H(X(bx,dL),aH);mB=H(X(bx,f2),aH);f2=H(X(d,f4),aH);f4=H(X(bx,dd),aH);dd=A(an,fM);bx=_I(X(i,fo),aO);aH=_I(j,ar);kg=_I(bm,aO);bm=H(an,X(a9,cW));cW=A(hm,at);bg=G(j,X(T,aw));fv=A(hr,at);fw=A(co,at);co=A(ct,at);fx=A(fo,aO);fy=A(fV,aO);fz=A(c4,aO);c4=A(X(F,ex),aO);ge=_I(a6,at);hu=_I(eC,at);eC=_I(fr,at);hv=_I(fU,at);gf=_I(ex,aO);fA=_I(df,aO);cc=A(an,cU);cU=_I(j,aw);gg=H(an,hh);hh=A(X(ap,ct),aN);ct=G(j,cj);cj=A(ho,aN);mC=A(X(ap,hr),aN);hr=A(X(ap,hm),aN);hm=_I(X(ap,fU),aN);fU=_I(X(ap,fr),aN);fr=_I(X(d,ho),aN);ho=_I(X(ap,a6),aN);a6=X(k,G(j,at));aN=X(k,aL);ap=X(k,G(j,X(T,aO)));dW=X(k,aA);cI=X(k,aH);gh=X(k,_I(j,bK));hw=X(k,dN);kh=X(k,_I(j,aO));mD=X(k,dn);dX=X(k,bg);mE=X(k,cU);hx=X(k,ct);bq=X(cB,bG);hy=X(bD,av);dY=X(cw,eJ);hz=X(cB,cC);dp=X(bF,b_);dZ=X(bP,cF);eM=X(bf,dR);eN=X(bQ,dk);fB=X(bQ,cE);ki=X(bD,cD);gi=X(bP,a7);kj=X(ft,ck);kk=X(dU,db);d0=X(ft,fq);mF=X(dV,fm);d1=X(dU,cs);eO=X(b_,bJ);mG=X(ht,fu);mH=X(b_,cW);mI=X(eJ,co);hA=X(aS,fw);mJ=X(ht,fv);mK=X(cb,hv);mL=X(dS,eC);gj=X(dR,hu);mM=X(cG,ge);gk=X(av,gf);hB=X(a7,dl);mN=X(cD,dF);gl=X(eI,aS);gm=X(aS,cH);hC=X(a7,fx);mO=X(cF,c4);mP=X(cC,cx);gn=X(bG,cm);hD=X(f_,eJ);eP=X(cY,cG);go=X(eJ,bE);mQ=X(cG,bC);hE=X(dk,dm);hF=X(f9,b_);mR=X(cC,bx);eQ=X(bG,fA);bH=X(dk,fy);mS=X(cE,fz);hG=X(av,eL);hH=X(cE,eK);hI=X(dT,cb);hJ=X(dh,dR);hK=X(cb,gd);dq=X(dR,gb);mT=X(cD,kg);d2=X(j,a6);eR=X(j,aN);eS=X(j,ap);eT=X(j,dW);eU=X(j,cI);hL=X(j,gh);je=X(j,hw);kl=X(j,kh);mU=X(j,mD);eV=X(j,dX);mV=X(j,mE);jf=X(j,hx);dr=X(cB,aG);cB=X(bD,aG);bD=X(bF,aG);br=X(ca,aG);bI=X(bf,aG);fC=X(cw,aG);gp=X(bP,aG);bP=X(bQ,aG);bQ=X(dU,aG);mW=X(dV,aG);d3=X(ft,aG);d4=X(dj,aG);aG=X(a7,ep);ep=X(aB,dr);km=X(aB,br);jg=X(aB,fC);gq=X(aB,gp);d5=X(fs,aP);d6=X(H(an,X(a9,fM)),aP);fM=X(ga,aP);gr=_i(an,X(i,bK),aP);bK=X(H(an,X(ch,fO)),aP);ds=_i(an,X(T,fO),aP);fO=X(cr,aP);hM=X(bc,aP);d7=X(dd,aP);d8=X(bm,aP);mX=X(cc,aP);hN=X(gg,aP);aP=X(a6,ao);hO=X(fs,as);fs=X(bD,aM);kn=X(bI,aM);gs=X(bP,aM);cd=X(cB,aM);cJ=X(d2,aF);ko=_j(_I(aJ,ar),kh,aF);aJ=X(ap,aF);d9=X(as,aG);fD=_j(dQ,bw,bs);bw=X(an,d5);bs=X(an,d6);mY=X(an,fM);hP=X(an,gr);cK=X(an,bK);eW=X(an,ds);jh=X(an,hM);dt=X(an,d7);eX=X(an,d8);ji=X(an,hN);du=X(aH,cV);aH=X(bg,cV);bg=X(cU,cV);cU=X(bT,cJ);jj=X(er,cJ);hQ=X(eH,cJ);jk=X(ey,cJ);cJ=X(gh,bh);d_=X(hL,bh);hR=X(gr,bh);kq=_i(fZ,ar,X(kl,aF));fZ=X(fM,_i(fX,ar,aF));jl=X(eI,aJ);eI=X(dh,aJ);kr=X(mw,aJ);jm=_i(c2,ar,aJ);aJ=X(e,d9);c2=X(dQ,ba);dQ=X(aV,fD);ba=X(a_,fD);fD=X(gs,aW);jn=X(gq,aW);ks=X(gp,aW);kt=X(bP,aW);aW=X(aF,bw);eY=X(aF,bs);ku=_j(cA,aF,mY);aF=X(bh,hP);bh=X(av,i4);av=X(bG,i4);bG=X(aS,cS);kv=X(fs,bL);kw=X(kn,bL);mZ=X(dr,bL);m_=X(cB,bL);na=X(bD,bL);nb=X(br,bL);nc=X(bI,bL);nd=X(fC,bL);kx=X(km,bL);ky=X(jg,bL);bL=X(dr,bl);ne=X(cB,bl);kz=X(ep,bl);jo=X(cd,bl);bl=X(bm,fi);bm=X(dd,fi);dd=_j(cc,A(df,at),fi);df=X(fx,du);fx=X(c4,du);c4=X(gf,du);gf=X(kg,du);du=X(fw,aH);fw=X(hu,aH);hu=X(fv,aH);fv=X(eC,aH);aH=_i(ex,at,bg);ex=X(_I(fo,at),bg);bg=X(ct,hj);ct=X(gg,hj);gg=X(cl,cU);hj=X(bj,jj);fo=X(aw,jj);eC=X(j,jj);fi=X(bk,hQ);kA=X(j,jk);gt=X(es,cJ);gu=X(hs,cJ);cJ=X(my,d_);kB=X(fT,d_);d_=X(mx,hR);gv=X(f5,hR);hR=X(j,jl);kC=X(et,kr);kD=X(j,kr);jp=X(j,jm);dv=X(a7,aJ);a7=X(hC,ew);kE=X(mR,ew);kF=X(bH,ew);kG=X(mT,ew);ew=X(gl,fP);nf=X(hD,fP);ng=X(hF,fP);nh=X(eO,dQ);ni=X(gm,dQ);nj=X(go,dQ);hS=X(d,dQ);kH=X(hB,ba);kI=X(mN,ba);kJ=X(mP,ba);cL=X(gn,ba);kK=X(hE,ba);nk=X(hG,ba);hT=X(hH,ba);ba=X(d,jn);nl=X(d,ks);fE=X(eG,aW);fF=X(dG,aW);jq=X(f8,aW);jr=X(dD,aW);aW=X(f_,eY);f_=X(f9,eY);hU=X(cY,eY);cY=X(dT,eY);eY=X(hb,aF);dT=X(fY,aF);aF=X(eN,i3);ea=X(dC,av);eb=X(cG,bU);ec=X(dS,bU);bU=X(dR,dI);dR=X(eI,fQ);nm=X(d,kv);nn=X(d,kw);js=X(ch,mZ);jt=X(ch,m_);no=X(d,kx);kL=X(d,ky);kM=X(br,ez);np=X(bI,ez);kN=X(fC,ez);nq=X(jg,ez);ju=X(gq,ez);jv=X(fs,ez);hV=X(gs,ez);gw=X(d,bL);jw=X(d,jo);kO=X(am,jo);hW=X(co,bl);co=X(ge,bl);ge=X(cW,bl);cW=X(hv,bl);bl=X(bx,bm);bx=X(fy,bm);fy=X(fz,bm);fz=X(fA,bm);bm=X(aO,df);fA=X(j,fx);hv=X(aO,fx);kP=X(j,c4);kQ=X(aO,c4);jx=X(j,gf);nr=X(j,du);ns=X(at,du);nt=X(j,fw);jy=X(j,hu);kR=X(j,fv);nu=X(j,ex);kS=X(i,X(cc,X(_I(fV,at),cV)));fV=X(fU,bg);kT=X(mC,bg);gx=X(j,bg);bg=X(j,ct);hX=X(i,ct);ct=X(aw,gg);nv=X(bj,fo);nw=X(aw,fi);nx=X(cZ,kA);ny=X(eu,hR);nz=X(ar,kD);nA=X(ao,kD);nB=X(ao,jp);dw=X(dk,dv);dk=X(T,dv);nC=X(mH,eA);nD=X(mI,eA);nE=X(hA,eA);nF=X(mJ,eA);eA=X(hI,eB);nG=X(hJ,eB);eB=X(fd,X(ha,c2));ha=X(hK,hS);fd=X(dq,hS);hS=X(a7,kH);nH=X(d,hT);jz=X(kt,hT);hT=X(an,fE);nI=X(aw,fE);kU=X(fj,fE);nJ=X(an,fF);nK=X(aw,fF);kV=X(bj,jq);nL=X(an,jq);jA=X(an,jr);nM=X(aw,jr);nN=X(et,aW);nO=X(ar,aW);kW=X(an,f_);nP=X(fk,f_);nQ=X(an,hU);kX=X(ar,hU);jB=X(an,cY);cM=_j(ca,ht,ay);cN=X(ki,ay);dz=X(eN,ay);dA=X(dY,ay);ay=X(gi,c1);ce=X(hz,c1);c1=X(c2,fR);fR=X(gl,fS);gl=X(hJ,fS);hJ=X(jp,dK);fS=X(fF,bW);kY=X(aB,js);nR=X(d,js);kZ=X(aM,jt);nS=X(d,jt);nT=X(d,kM);jC=X(aM,np);k0=X(d,kN);jD=X(l,ju);nU=X(a_,ju);jE=X(d,jv);nV=X(am,jv);hY=X(l,hV);\
nW=X(a_,hV);k1=X(am,gw);nX=X(a_,gw);nY=X(aB,gw);hZ=X(aM,jw);k2=X(am,jw);nZ=X(an,hW);n0=X(an,co);k3=X(at,co);jF=X(an,ge);jG=X(an,cW);k4=X(bj,bl);n1=X(an,bl);jH=X(an,bx);n2=X(aO,bx);k5=X(an,fy);k6=X(aO,fy);k7=X(an,fz);k8=X(aO,fz);n3=X(bj,bm);n4=X(j,kQ);n5=X(aO,jx);n6=X(fQ,nt);n7=X(et,jy);n9=X(ao,jy);k9=X(at,kR);k_=X(fr,gx);n_=X(cj,gx);gx=X(hm,bg);la=X(hr,bg);bg=X(hh,hX);lb=X(ho,hX);hX=X(cl,ct);oc=X(j,nv);h0=X(j,nw);od=X(j,ny);ed=X(ht,dk);ee=X(eJ,dk);dk=X(mK,eE);eJ=X(mL,eE);oe=X(gj,eE);of=X(mM,eE);eE=X(T,nC);og=X(T,nD);oh=X(T,nE);jI=X(d,eB);oi=X(nH,jz);lc=X(aw,jA);oj=X(an,nN);ok=X(an,nP);ol=X(ar,jB);om=X(eD,jB);cf=_j(bf,aS,aK);aS=X(dp,aK);aK=X(hy,bb);bf=X(eM,bb);bR=_j(bF,cb,bb);bF=X(fB,bb);bb=X(ap,cM);ld=X(dW,cM);le=X(dX,cM);on=X(a6,cN);gy=X(aN,cN);oo=X(cI,cN);lf=X(bw,dz);lg=X(cK,dz);lh=X(dt,dz);ef=X(ao,dz);dz=X(d6,dA);h1=X(ds,dA);op=X(d8,dA);dB=X(ao,dA);dA=_j(dj,cn,fe);jJ=X(mF,fe);fe=X(d2,ay);li=X(eR,ay);lj=X(eU,ay);lk=X(ao,ay);gz=_j(e,z,ay);ll=X(d5,ce);lm=X(bK,ce);ln=X(d7,ce);cO=X(ao,ce);eg=X(ff,ce);ce=X(c2,dL);dL=X(hF,hl);hF=X(hI,hl);hI=X(hA,fn);hA=X(gj,fn);gj=X(T,c1);fn=X(gm,c1);gm=X(dq,c1);dq=X(F,c1);c1=X(bH,mr);bH=X(br,bo);hl=X(aw,fS);lp=X(d,kY);oq=X(cL,nR);os=X(d,kZ);lq=X(nk,nS);ot=X(dQ,X(mQ,kL));ou=X(am,nT);jK=X(d,jC);h2=X(am,jC);ov=X(am,k0);ow=X(aB,k0);jL=X(d,jD);ox=X(aB,jD);lr=X(am,jE);ls=X(d,hY);oy=X(aM,hY);lt=X(aB,k1);lu=X(am,hZ);oz=X(a_,hZ);a_=X(et,nZ);oA=X(at,jF);oB=X(at,jG);oC=X(bA,n2);lv=X(an,k8);oD=X(jY,n3);oE=X(j,n6);oF=X(j,n7);oG=X(gk,fp);oH=X(mO,fp);oI=X(eQ,fp);oJ=X(mS,fp);fp=X(T,dk);oK=X(T,oe);eh=X(bq,bt);jM=_j(eH,hy,bt);hy=_j(dh,eM,bt);eM=X(eS,cf);dh=X(eT,cf);eH=X(eV,cf);lw=X(ao,cf);h3=X(bs,aS);oL=X(eW,aS);oM=X(eX,aS);fG=X(ao,aS);lx=X(a6,aK);ly=X(aN,aK);lz=X(cI,aK);h4=X(eS,bf);oN=X(eT,bf);oO=X(eV,bf);lA=X(ao,bf);h5=X(bs,bR);oP=X(eW,bR);oQ=X(eX,bR);cP=X(ao,bR);lB=X(bw,bF);lC=X(cK,bF);lD=X(dt,bF);fH=X(ao,bF);ei=X(ff,bF);bF=X(kk,bY);jN=X(kj,bY);bY=X(dZ,eF);cg=_j(ca,dS,eF);ca=X(bq,eF);bq=_j(cw,cG,eF);cG=X(nA,bb);cw=X(bo,bb);eF=X(bo,ld);oR=X(bo,le);oS=X(n9,le);lE=X(dH,on);oT=X(dH,gy);oU=X(dH,oo);oV=X(au,lf);oW=X(au,lg);oX=X(bB,lh);oY=X(jA,ef);oZ=X(jH,ef);o0=X(hW,dB);o2=X(aW,dB);jO=X(d0,fK);jP=X(d1,fK);fK=X(ao,dA);h6=X(gh,jJ);o3=X(hw,jJ);ej=X(cN,eq);cN=X(aK,eq);aK=X(ay,eq);ay=X(au,fe);o4=X(bo,fe);h7=X(au,li);o5=X(bo,lj);gA=X(kl,gz);lF=X(mU,gz);lG=X(mV,gz);gz=X(bl,cO);o6=X(jq,cO);o7=X(hD,hn);hD=X(eP,hn);hn=X(eO,ce);eO=X(T,ce);o9=X(hK,ce);ce=X(gk,j0);gk=X(hG,gj);hG=X(i,dq);hK=X(mG,dq);h8=X(T,dq);o_=_j(dS,gc,dq);dq=X(hY,c1);dS=X(a9,bH);pa=X(c2,be);c2=X(an,hl);pb=X(cL,lp);cL=X(aB,ou);gB=X(am,jK);lH=X(aB,ov);lI=X(aB,jL);pc=X(aM,lr);lJ=X(aM,ls);lK=X(d,lt);lL=X(dG,eh);dG=_j(cA,dJ,eh);eh=X(f8,X(hz,bt));hz=X(aM,jM);f8=X(er,X(gi,bt));gi=X(eG,X(fB,bt));fB=X(dD,X(eN,bt));eN=X(ey,X(dZ,bt));dZ=X(gl,hy);ey=X(f9,X(dp,bt));dp=X(bT,X(ki,bt));bT=X(dH,eM);bt=X(dH,dh);f9=X(dH,eH);dH=X(bB,h3);dD=X(bB,oL);eG=X(bB,oM);er=X(jF,fG);cA=X(kW,fG);dJ=X(by,lx);lM=X(aq,lx);pd=X(by,ly);pe=X(by,lz);pf=X(by,h4);pg=X(by,oN);ph=X(by,oO);pj=X(bz,h5);pk=X(bz,oP);pl=X(bz,oQ);pm=X(jG,cP);h9=X(jB,cP);pn=X(aq,lB);po=X(aq,lD);pp=X(k5,fH);h_=X(hT,fH);lN=X(ao,bF);lO=X(ao,jN);cQ=_j(dV,bM,hp);ia=_j(dj,bi,hp);hp=X(a6,bY);pq=X(aN,bY);lP=X(cI,bY);ek=X(eq,bY);bY=X(ap,cg);pr=X(dW,cg);ps=X(dX,cg);gC=X(bw,ca);lQ=X(cK,ca);lR=X(dt,ca);el=X(ao,ca);ib=X(ff,ca);ca=X(d6,bq);pt=X(ds,bq);pu=X(d8,bq);bS=X(ao,bq);pv=X(au,cw);px=X(au,lE);lS=X(aP,lE);lT=X(bB,oV);lU=X(ao,jO);lV=X(ao,jP);py=X(bo,h7);gD=X(ao,lG);pz=X(hE,eO);hE=X(hH,eO);eO=X(k2,ce);hH=X(lq,gk);em=X(cV,X(j0,gj));cV=X(go,hG);go=X(hB,h8);hB=_j(cF,da,h8);h8=X(hK,dS);lW=X(o_,dS);lX=X(gn,pa);gn=X(am,cL);ic=X(d,cL);jQ=X(bH,cL);ie=X(aM,gB);lY=X(d,lH);lZ=X(am,lI);l0=X(am,lJ);pA=X(aB,eh);ig=X(aB,f8);en=X(a9,dZ);l1=X(dL,ey);pB=X(ne,dp);l2=X(aP,dJ);jR=X(ay,lM);pC=X(aq,pj);ih=X(gh,cQ);pD=X(hw,cQ);pE=X(hx,cQ);l3=X(ao,ia);pF=X(aq,hp);pG=X(aq,pq);pH=X(aq,lP);pI=_j(ao,fA,lP);l4=X(bo,bY);ii=X(nB,bY);l5=X(bo,pr);l6=X(bo,ps);pJ=X(bp,gC);gE=X(aq,gC);pK=X(bp,lQ);pL=X(aq,lQ);pM=X(bp,lR);pN=X(k7,el);ij=X(nJ,el);pO=X(bp,ca);pP=X(bp,pt);pQ=X(bp,pu);pR=X(co,bS);pS=X(hU,bS);l7=X(ap,pv);ik=_j(ao,hX,px);gF=X(hO,lT);gG=_j(ao,lc,lT);l8=X(kq,X(ao,gA));pT=X(nu,gD);pU=X(eQ,j_);eQ=X(dz,aT);pV=X(h1,aT);pW=X(op,aT);il=X(jz,hE);pX=X(jM,hH);cR=X(aA,em);aA=X(aL,em);aL=X(T,em);gH=X(dn,em);dn=X(cr,em);eZ=X(k,em);em=X(oq,lX);pY=X(d,gn);jS=X(jL,jQ);im=X(am,jQ);in=X(d,lZ);gI=X(d,l0);jT=X(dU,f6);dU=X(ft,f6);ft=X(gA,jR);f6=X(lF,jR);io=_j(ao,ol,pC);ip=X(bo,pF);pZ=X(aq,l6);p4=_j(ao,k9,l6);gJ=X(hO,gE);hO=_j(ao,nK,gE);p5=X(aq,pM);iq=X(aq,pO);p6=X(aq,pP);p7=X(aq,pQ);p9=X(pB,ik);p_=X(ga,gF);qa=X(cr,gF);qb=X(cc,gF);gF=X(fN,gG);l9=X(hC,dE);hC=X(au,eQ);ir=X(fB,il);e8=X(cH,cR);cH=X(gb,cR);gb=X(fu,cR);fu=X(gc,cR);cR=X(eL,aA);eL=X(dl,aA);dl=X(da,aA);da=X(dF,aA);aA=X(bc,aL);bc=X(dN,aL);aL=X(G(hg,aI),gH);hg=X(H(X(ax,bO),aI),gH);gH=_j(j,G(be,aI),dn);be=X(cK,eZ);bO=X(ds,eZ);eZ=X(lL,em);dN=X(f8,jS);dF=X(ba,jS);gc=X(hB,jS);is=X(fP,X(eP,lY));eP=X(fB,gI);l_=X(d,jT);ma=X(d,dU);jU=X(dV,f7);dV=X(dj,f7);dj=X(aH,X(gD,jR));gD=X(eA,io);f7=X(aP,ip);aP=X(j4,p4);qc=X(ga,gJ);ga=X(cr,gJ);cr=X(cc,gJ);gJ=_j(ao,lv,p5);cc=X(fB,gF);it=_j(ao,nO,hC);iu=X(j,e8);iv=X(aI,e8);iw=X(j,cH);ix=X(aI,cH);jV=X(j,gb);qd=X(et,gb);mb=X(j,fu);mc=X(bk,cR);qe=X(j,cR);fI=X(j,eL);qf=X(ax,eL);qg=X(j,dl);iy=X(ax,dl);qh=X(cZ,dl);e9=X(j,da);e_=X(j,aA);qi=X(f4,aA);gK=X(mz,bc);gL=X(mB,bc);fa=X(j,bc);bc=X(j,hg);md=X(i,X(H(X(bu,fX),aI),dn));dn=X(cx,be);cx=X(dm,be);dm=X(eK,be);eK=X(cm,be);be=X(bJ,bO);bJ=X(bE,bO);bE=X(gd,bO);gd=X(bC,bO);bO=X(hc,is);bC=X(gG,eP);cm=X(d,jU);fX=X(fl,dV);bu=X(aU,dV);iz=X(ko,X(ao,ft));me=X(fL,gD);qj=_j(cg,pZ,aP);iA=X(fZ,X(ao,p_));qk=X(kS,X(ao,qb));iB=X(ig,cc);ql=X(kz,cc);qm=X(nf,it);iC=X(aI,jV);iD=X(ao,jV);gM=X(aI,mb);gN=X(ax,mc);iE=X(ax,fI);iF=X(ax,e9);gO=X(i,X(he,aA));aA=X(mA,e_);gP=X(fW,e_);e_=X(i,qi);gQ=X(hd,fa);gR=X(f2,fa);fa=X(f6,X(ao,aL));iG=_j(ao,qa,md);mf=X(bj,dn);iH=X(an,dn);iI=X(cO,dn);cO=X(an,cx);qn=X(ax,cx);mg=X(an,dm);qo=X(ax,dm);jW=X(an,eK);iJ=X(aI,be);qp=X(an,be);iK=X(fG,be);fG=X(et,bJ);gS=X(an,bJ);iL=X(aI,bE);qq=X(an,bE);iM=X(cP,bE);cP=X(an,gd);mh=X(hD,bO);mi=X(kF,bC);iN=X(kK,bC);bC=X(fv,qj);iO=X(ku,X(ao,qc));iP=X(gH,X(ao,ga));qr=X(dd,X(ao,cr));iQ=X(ld,iD);iR=X(j,gN);gT=X(ao,X(py,fI));qs=X(lF,X(ao,bc));iS=X(ax,cO);iT=X(ef,cO);ef=X(fH,mg);fH=X(ax,jW);qt=X(bW,jW);iU=X(el,jW);el=X(dB,gS);dB=X(aI,cP);iV=X(bS,cP);bS=X(a9,mh);a9=X(dq,mi);qu=X(dG,iO);eo=X(h8,iQ);fJ=X(dF,gT);mj=X(go,gT);mk=X(an,fH);jX=X(dZ,eo);iW=X(cG,eo);fb=X(fL,eo);fc=X(fh,eo);fh=X(d,fJ);qv=X(bd,fJ);fJ=X(aM,jX);iX=X(aB,X(l8,eo));iY=X(eN,fb);gU=X(ii,fb);iZ=X(gc,fb);ml=X(dZ,fb);gV=X(jM,fc);mm=X(eO,fc);fc=X(pL,X(ao,mk));mn=X(fL,fJ);i0=X(im,gV);mo=X(hz,gV);i1=X(bd,fc);i2=X(pb,i1);gW=X(lq,i2);gX=X(_I(eg,dr),S);gY=_i(X(fN,ej),cB,S);gZ=E(A(X(aS,di),bD),S);g0=E(_I(X(ed,bH),br),S);g1=X(_I(X(bG,en),bI),S);g2=_i(X(ee,bS),fC,S);g3=E(_I(aK,gp),S);g4=E(A(X(fN,aF),bP),S);g5=X(_I(X(cC,g9),dr),S);cC=_i(X(cD,dv),cB,S);dv=E(A(X(b_,cS),bD),S);b_=E(_I(ed,br),S);ed=_i(bG,bI,S);bG=X(_I(ee,fC),S);ee=E(A(d9,gp),S);d9=E(_I(dw,bP),S);cS=_i(ei,gs,S);cD=X(H(ek,gq),S);g6=E(_I(X(eb,bS),fC),S);bS=E(A(X(bU,en),bI),S);en=_i(X(ec,bH),br,S);bH=X(_I(X(bR,X(d,di)),bD),S);di=E(A(cN,cd),S);g7=_h(ib,ep,S);g8=X(_I(X(cE,i4),gs),S);cE=X(H(X(cF,X(fL,g9)),gq),S);cF=E(A(eb,fC),S);eb=E(_I(bU,bI),S);bU=_i(ec,br,S);ec=X(_I(X(cb,dI),bD),S);cb=E(A(bh,cd),S);dI=_f(ea,ep,S);br=X(_I(X(as,dw),bP),S);bI=_i(aG,gp,S);aG=E(_I(X(d1,fg),bQ),S);d1=E(A(X(jJ,dP),mW),S);dP=_i(X(d0,g_),d3,S);d0=X(_I(X(dA,dO),d4),S);dO=_h(aJ,gq,S);aJ=E(_I(X(e,dw),gs),S);dw=X(G(X(eg,kc),ep),S);eg=X(_I(ej,cd),S);ej=E(_I(X(ff,aS),fs),S);aS=_f(X(cM,eq),km,S);cM=_i(X(cf,eq),kn,S);cf=X(H(X(dY,i3),jg),S);dY=_h(X(aK,kc),gq,S);aK=E(A(aF,gs),S);aF=X(H(X(as,ea),ep),S);ea=X(_I(X(as,bh),cd),S);cd=E(A(X(ia,X(i,mv)),d4),S);d4=E(_I(X(kj,ms),d3),S);d3=X(_I(X(cQ,mv),mW),S);cQ=_i(X(kk,X(i,ms)),bQ,S);bQ=E(A(X(dC,bh),cB),S);bh=E(_I(av,dr),S);av=X(_I(X(hf,ei),bP),S);ei=_i(X(ek,bd),gp,S);ek=_f(X(ff,bq),jg,S);bq=E(_I(X(bf,eq),kn),S);bf=X(H(X(eq,cg),km),S);cg=_i(X(ff,bR),fs,S);bR=E(A(X(hf,cN),cB),S);cN=E(_I(X(ib,bd),dr),S);ib=_a(_i(dM,nL,aR),E(A(kz,pA),kV),X(_I(X(ll,aT),ak),aj),E(_I(X(o6,aT),bw),al),gX);dr=_a(E(_I(l0,gi),kU),_f(bN,fE,aX),_i(X(bz,lB),ak,aj),E(_I(X(bz,h_),d5),al),cS);fE=_a(X(G(dM,X(aw,nL)),aR),_h(X(eh,em),kz,X(aw,kV)),X(_I(X(au,ll),ak),aj),E(_I(X(pA,cc),bw),al),g5);cc=_a(E(A(l0,X(gi,il)),X(aw,kU)),E(A(bN,nI),aX),X(_I(pn,ak),aj),E(A(_j(ao,nI,pn),d5),al),g8);il=_a(E(_I(bZ,jl),aZ),X(H(h2,ew),od),E(A(eM,ak),aj),X(_I(X(jl,lw),eS),al),g1);eM=_a(E(_I(cL,X(hc,gU)),hJ),_i(c_,jp,aY),E(A(bY,ak),aj),X(H(ii,ap),al),en);ii=_a(E(A(bZ,X(ar,jl)),aZ),_h(fR,h2,X(ar,od)),E(_I(X(au,bT),ak),aj),X(_I(X(ew,jX),eS),al),ed);h2=_a(_i(cL,X(dS,gU),X(ar,hJ)),X(_I(c_,X(ar,jp)),aY),E(A(l4,ak),aj),X(H(_j(ar,nB,l4),ap),al),bU);cL=_a(X(_I(bX,kW),az),X(G(nV,ng),ok),X(_I(h3,ak),aj),X(_I(cA,bs),al),gZ);h3=_a(X(H(lH,is),X(hU,dc)),_h(cq,hU,aD),_i(ca,ak,aj),X(_I(pS,d6),al),g6);is=_a(_i(bX,X(ar,kW),az),E(_I(dL,nV),X(ar,ok)),X(_I(X(au,dH),ak),aj),_i(X(ng,me),bs,al),dv);dL=_a(_f(lH,hD,X(kX,dc)),_f(cq,kX,aD),X(_I(iq,ak),aj),X(_I(_j(ao,kX,iq),d6),al),cF);iq=_a(_f(bn,jj,aE),E(_I(nU,ig),X(j,hj)),E(_I(X(au,o4),ak),aj),_h(X(dN,mj),a6,al),g3);ig=_a(_i(hZ,jM,X(j,fi)),X(H(aQ,X(j,hQ)),aC),E(_I(dJ,ak),aj),E(_I(X(hQ,l2),d2),al),di);dJ=_a(E(A(bn,fo),aE),E(A(dN,nU),oc),E(A(ay,ak),aj),_h(iB,a6,al),ee);ay=_a(X(_I(hZ,pX),h0),X(_I(aQ,X(bk,h0)),aC),E(_I(lM,ak),aj),E(_I(i0,d2),al),cb);h0=_a(X(G(dg,cU),aZ),_f(jo,pB,gg),_h(on,ak,aj),_f(X(dp,eo),a6,al),gY);eo=_a(X(_I(lZ,eN),nx),_h(bV,kA,aY),_f(ip,ak,aj),E(_I(X(jk,f7),d2),al),cD);ip=_a(_i(dg,hX,aZ),E(A(X(dp,hH),jo),ct),_h(px,ak,aj),_h(ik,a6,al),cC);ik=_a(_i(lZ,X(eN,jS),X(aw,nx)),E(_I(bV,X(aw,kA)),aY),_h(pF,ak,aj),E(A(X(im,iY),d2),al),cE);im=_a(E(A(de,aW),aR),_f(lY,nf,oj),X(H(dz,ak),aj),_i(o2,d6,al),g2);dz=_a(E(A(lr,eA),om),X(G(c5,jB),aX),X(G(h5,ak),aj),_i(h9,bs,al),bH);h5=_a(E(_I(de,nO),aR),_i(o7,lY,X(ar,oj)),X(G(hC,ak),aj),_i(it,d6,al),bG);it=_a(X(_I(lr,hF),X(ar,om)),X(H(c5,ol),aX),X(G(pC,ak),aj),X(_I(io,bs),al),ec);io=_a(X(H(cu,kD),aE),X(H(ic,X(mw,X(ht,fP))),kC),_h(bb,ak,aj),X(G(cG,ap),al),g0);cG=_a(E(_I(gB,nG),dR),_f(cX,eI,aC),_h(h4,ak,aj),_i(X(eI,lA),eS,al),bS);h4=_a(X(G(cu,nz),aE),_f(X(dS,iW),ic,X(ar,kC)),_h(cw,ak,aj),X(G(_j(ao,nz,cw),ap),al),b_);ic=_a(X(H(gB,gl),X(ar,dR)),_h(cX,X(ar,eI),aC),_f(X(aq,pf),ak,aj),_i(X(nG,ml),eS,al),eb);gB=_a(E(A(a5,jA),az),E(A(nW,eP),X(bA,jA)),X(H(lf,ak),aj),E(A(oY,bw),al),g4);eP=_a(E(A(gw,lL),fS),X(G(a4,fF),aD),X(H(pJ,ak),aj),E(_I(X(bp,ij),d5),al),g7);fF=_a(_f(a5,lc,az),_h(ir,nW,X(bA,lc)),X(G(lT,ak),aj),E(_I(gG,bw),al),d9);gG=_a(E(_I(gw,eZ),hl),_i(a4,nK,aD),X(H(gE,ak),aj),E(_I(hO,d5),al),dI);gE=_a(X(H(a5,fZ),az),X(G(X(iA,a9),X(am,hV)),X(bA,fZ)),_i(p_,ak,aj),_i(iA,mY,al),br);iA=_a(X(H(dG,X(l,gw)),X(ku,bW)),E(_I(a4,ku),aD),_i(qc,ak,aj),X(_I(iO,fM),al),aF);iO=_a(_i(dM,jq,aR),E(A(bL,eh),X(an,kV)),_i(ll,ak,aj),E(A(o6,d5),al),dw);eh=_a(_h(X(am,ls),X(aM,gi),X(an,kU)),_f(bN,hT,aX),_i(lB,ak,aj),E(_I(h_,bw),al),av);h_=_a(_f(ka,gt,kd),_f(X(aU,dU),X(es,X(fq,cT)),X(gt,jb)),E(_I(X(hL,jO),ak),aj),E(_I(X(gt,lU),hL),aV),dP);gt=_a(_i(X(aU,cm),X(fT,X(bM,mp)),X(kB,jc)),X(H(i6,kB),j8),E(_I(ih,ak),aj),_h(X(kB,X(ao,ih)),gh,aV),d3);ih=_a(_f(bZ,hR,aZ),_f(X(d,ie),X(fR,dZ),ny),E(_I(bT,ak),aj),X(H(X(fR,fJ),ap),al),cM);bT=_a(X(_I(ou,gU),X(jm,dK)),X(H(c_,jm),aY),E(A(X(aq,l4),ak),aj),_i(X(jm,bC),eS,al),bf);gU=_a(X(G(j6,d_),ja),_h(X(aU,jT),X(mx,X(cs,cT)),X(d_,j9)),_i(X(hP,jP),ak,aj),E(_I(X(d_,lV),hP),aV),aG);\
d_=_a(E(_I(X(d,bu),X(fY,X(bi,mp))),X(dT,jd)),E(A(i7,dT),f1),X(_I(X(gr,ia),ak),aj),E(_I(X(dT,l3),gr),aV),cd);dT=_a(X(_I(bX,f_),az),_i(X(d,pc),ey,nP),X(_I(dH,ak),aj),X(_I(X(bB,cA),d6),al),ej);cA=_a(X(H(ov,bO),X(nQ,dc)),_h(cq,nQ,aD),X(_I(pO,ak),aj),_i(X(bp,pS),bs,al),ek);bO=_a(_h(bn,X(bj,oc),aE),X(_I(dN,in),nv),E(A(o4,ak),aj),E(_I(X(kc,iB),d2),al),dO);iB=_a(_h(jw,pX,nw),X(G(aQ,X(aw,hQ)),aC),E(A(X(by,lM),ak),aj),_f(X(hf,i0),a6,al),bQ);i0=_a(E(_I(bn,eC),aE),X(G(in,f8),hj),E(_I(fe,ak),aj),E(A(X(eC,lk),d2),al),dY);in=_a(E(_I(jw,hz),fi),_i(aQ,hQ,aC),E(A(lx,ak),aj),_h(gV,a6,al),bR);gV=_a(X(_I(bn,kq),aE),_i(iX,X(am,ju),X(kq,jY)),_f(gA,ak,aj),X(G(l8,kh),al),bI);gA=_a(_h(X(iz,mo),X(l,hZ),X(ko,bk)),E(A(aQ,ko),aC),_f(ft,ak,aj),X(_I(iz,kl),al),ea);iz=_a(X(_I(dg,X(j,cU)),aZ),_i(ne,dp,X(j,gg)),_f(lE,ak,aj),E(A(X(cU,lS),d2),al),eg);dp=_a(E(_I(X(am,jL),X(aB,eN)),X(jk,cZ)),E(A(bV,jk),aY),_f(hp,ak,aj),_f(iY,a6,al),ei);iY=_a(_h(j2,eY,hq),X(H(bu,X(hb,X(cn,cT))),X(eY,kf)),X(G(X(gr,dA),ak),aj),E(A(X(eY,fK),gr),aV),d0);bu=_a(X(_I(X(aU,l_),X(f5,X(kk,j5))),X(gv,i_)),X(_I(j1,gv),j7),X(H(X(hP,bF),ak),aj),E(A(X(gv,lN),hP),aV),cQ);gv=_a(E(A(de,X(an,aW)),aR),_f(X(am,kN),X(o7,mh),nN),X(G(eQ,ak),aj),X(_I(X(o2,aT),bs),al),cf);eQ=_a(E(_I(pc,X(hF,l1)),X(cY,eD)),X(G(c5,cY),aX),X(G(pj,ak),aj),_i(X(bz,h9),d6,al),cg);h9=_a(_i(i9,cJ,kb),_f(X(aU,jU),X(my,X(fm,cT)),X(cJ,ke)),_f(h6,ak,aj),_f(X(cJ,X(ao,h6)),gh,aV),d1);h6=_a(X(H(X(aU,ma),X(hs,X(kj,j5))),X(gu,f3)),E(_I(i8,gu),j3),_f(X(hL,jN),ak,aj),E(A(X(gu,lO),hL),aV),d4);gu=_a(_i(cu,kr,aE),E(A(X(am,kM),iW),X(j,kC)),_h(pv,ak,aj),X(_I(X(nA,l7),eS),al),aS);iW=_a(X(H(ie,hy),X(j,dR)),E(_I(cX,X(j,eI)),aC),_f(pf,ak,aj),X(G(X(gl,mn),ap),al),bq);ie=_a(_f(a5,nM,az),E(_I(ir,gI),X(bA,nM)),X(G(oV,ak),aj),E(_I(gF,d5),al),aJ);ir=_a(_f(nY,eZ,c2),_i(a4,X(bW,c2),aD),X(G(X(aq,pJ),ak),aj),E(A(X(bd,hO),bw),al),bh);eZ=_a(E(A(a5,jr),az),_f(gI,fB,X(bA,jr)),X(H(X(bB,lf),ak),aj),E(A(X(bB,oY),d5),al),aK);gI=_a(_h(nY,X(aB,lL),X(an,fS)),X(G(a4,nJ),aD),X(G(gC,ak),aj),E(A(ij,bw),al),cN);ij=_a(X(H(dM,iH),aR),X(H(lp,kJ),mf),_i(X(lm,aT),ak,aj),_f(X(aT,iI),cK,am),gX);gC=_a(X(_I(oi,jz),X(fj,dm)),E(_I(bN,dm),aX),X(_I(X(bz,lC),ak),aj),_f(X(bz,ef),bK,am),cS);dm=_a(X(_I(dM,X(ax,iH)),aR),X(H(X(mP,pa),lp),X(ax,mf)),_i(X(au,lm),ak,aj),_h(X(kJ,ql),cK,am),g5);iH=_a(_i(oi,hE,X(fj,qo)),_h(bN,qo,aX),_i(X(aq,lC),ak,aj),_f(X(jz,i2),bK,am),g8);i2=_a(_f(bZ,e8,aZ),E(_I(nn,ni),X(eu,e8)),E(_I(dh,ak),aj),X(G(X(lw,e8),eT),am),g1);e8=_a(_i(kx,X(hc,lW),X(dK,mb)),X(H(c_,mb),aY),E(_I(pr,ak),aj),X(_I(X(lW,fb),dW),am),en);fb=_a(E(A(bZ,iv),aZ),E(A(fn,nn),X(eu,iv)),E(A(X(au,bt),ak),aj),X(G(X(ni,jX),eT),am),ed);iv=_a(X(_I(kx,o_),X(dK,gM)),X(_I(c_,gM),aY),E(_I(l5,ak),aj),_i(X(l5,X(ao,gM)),dW,am),bU);gM=_a(X(G(bX,be),az),E(A(nm,nh),X(fk,be)),_i(oL,ak,aj),X(G(iK,eW),am),gZ);be=_a(_f(ky,ot,X(dc,cP)),E(A(cq,cP),aD),X(_I(pt,ak),aj),X(G(iV,ds),am),g6);cP=_a(_i(bX,iJ,az),_f(hn,nm,X(fk,iJ)),_i(X(au,dD),ak,aj),X(H(X(nh,me),eW),am),dv);iJ=_a(_h(ky,X(mQ,hG),X(dc,dB)),_f(cq,dB,aD),_i(p6,ak,aj),X(G(X(p6,X(ao,dB)),ds),am),cF);dB=_a(E(_I(bn,fI),aE),X(_I(jn,kH),X(bj,eL)),E(A(py,ak),aj),E(_I(gT,aN),am),g3);gT=_a(E(A(jt,lq),mc),_i(aQ,cR,aC),E(A(pd,ak),aj),_f(X(l2,qe),eR,am),di);cR=_a(_h(bn,iE,aE),_i(go,jn,X(bj,qf)),E(_I(h7,ak),aj),E(_I(qv,aN),am),ee);h7=_a(E(_I(jt,gk),gN),X(G(aQ,X(bk,gN)),aC),E(A(X(aq,ly),ak),aj),_h(gW,eR,am),cb);gN=_a(X(_I(dg,e9),aZ),X(G(os,kI),X(cl,e9)),_f(gy,ak,aj),E(A(X(gy,X(ao,e9)),aN),am),gY);gy=_a(E(_I(nl,gc),qh),E(A(bV,dl),aY),_h(X(bo,pG),ak,aj),_f(X(f7,qg),eR,am),cD);dl=_a(X(H(dg,iF),aZ),_i(X(mN,gj),os,X(cl,iF)),_f(X(au,oT),ak,aj),E(_I(X(kI,p9),aN),am),cC);iF=_a(E(A(nl,hB),X(cZ,iy)),_f(bV,iy,aY),_f(pG,ak,aj),_f(X(dF,iZ),eR,am),cE);iy=_a(_h(de,gS,aR),_i(kL,nj,fG),X(G(h1,ak),aj),X(H(el,ds),am),g2);h1=_a(X(G(kv,ha),X(eD,bE)),X(_I(c5,bE),aX),X(H(oP,ak),aj),X(H(iM,eW),am),bH);bE=_a(E(_I(de,X(aI,gS)),aR),X(H(cV,kL),X(aI,fG)),X(H(X(au,pV),ak),aj),X(H(X(nj,qm),ds),am),bG);gS=_a(_i(kv,o9,X(eD,iL)),X(H(c5,iL),aX),X(H(X(aq,pk),ak),aj),X(G(X(ha,gD),eW),am),ec);iL=_a(_i(cu,jV,aE),E(_I(no,X(mG,dQ)),qd),_f(ld,ak,aj),_i(iQ,dW,am),g0);iQ=_a(X(H(kw,fd),X(fQ,cH)),E(_I(cX,cH),aC),_f(oN,ak,aj),X(H(X(lA,cH),eT),am),bS);cH=_a(X(G(cu,iC),aE),E(_I(hK,no),X(aI,qd)),_f(eF,ak,aj),X(_I(X(eF,X(ao,iC)),dW),am),b_);iC=_a(X(G(kw,gm),X(fQ,ix)),_h(cX,ix,aC),_h(X(aq,pg),ak,aj),X(H(X(fd,ml),eT),am),eb);ix=_a(_h(a5,cO,az),_i(fD,kK,X(bA,cO)),X(G(lg,ak),aj),_h(iT,cK,am),g4);cO=_a(_i(js,oq,X(an,qt)),X(_I(a4,eK),aD),X(G(pK,ak),aj),_f(X(bp,iU),bK,am),g7);eK=_a(E(_I(a5,iS),az),X(H(pz,fD),X(bA,iS)),X(H(X(bB,oW),ak),aj),_h(iN,cK,am),d9);iS=_a(X(_I(js,lX),X(bW,mk)),X(H(a4,mk),aD),X(G(pL,ak),aj),_h(fc,bK,am),dI);fc=_a(_i(a5,md,az),E(_I(X(iG,a9),X(ch,fD)),X(bA,md)),X(_I(qa,ak),aj),X(G(iG,X(an,fO)),am),br);iG=_a(E(A(X(iP,qu),mZ),X(bW,gH)),_f(a4,gH,aD),X(_I(ga,ak),aj),X(H(iP,fO),am),aF);iP=_a(X(H(dM,dn),aR),X(H(nR,kJ),X(an,mf)),X(_I(lm,ak),aj),_h(iI,bK,am),dw);iI=_a(_i(X(d,fD),nH,X(fj,mg)),E(_I(bN,mg),aX),X(_I(lC,ak),aj),_f(ef,cK,am),av);ef=_a(E(_I(ka,gK),kd),X(G(X(fl,dU),X(fq,X(mz,jI))),X(jb,gK)),E(A(X(je,jO),ak),aj),_f(X(lU,gK),je,aU),dP);gK=_a(E(A(X(fl,cm),X(bM,X(f2,eB))),X(jc,gR)),_i(i6,gR,j8),E(A(pD,ak),aj),E(_I(_j(ao,pD,gR),hw),aU),d3);gR=_a(E(_I(bZ,iu),aZ),X(H(X(d,nc),X(fn,dZ)),X(eu,iu)),E(A(bt,ak),aj),X(_I(X(fn,fJ),dW),am),cM);iu=_a(E(A(nb,lW),X(dK,fu)),_i(c_,fu,aY),E(_I(X(aq,l5),ak),aj),X(H(X(fu,bC),eT),am),bf);bC=_a(X(_I(j6,gO),ja),X(H(X(fl,jT),X(cs,X(he,jI))),X(j9,gO)),X(_I(X(jh,jP),ak),aj),_f(X(lV,gO),jh,aU),aG);gO=_a(X(_I(X(d,fX),X(bi,X(fW,eB))),X(jd,gP)),_h(i7,gP,f1),_i(X(hM,ia),ak,aj),_f(X(l3,gP),hM,aU),cd);gP=_a(X(G(bX,qp),az),E(_I(X(d,na),X(hn,l1)),X(fk,qp)),_i(dD,ak,aj),X(G(X(bB,iK),ds),am),ej);iK=_a(_f(nd,X(hc,ot),X(dc,gd)),E(A(cq,gd),aD),_i(pP,ak,aj),X(H(X(bp,iV),eW),am),ek);iV=_a(E(A(bn,qf),aE),E(_I(go,ks),X(bj,iE)),E(_I(X(bo,li),ak),aj),_h(fh,eR,am),dO);iE=_a(X(H(kZ,gk),iR),X(_I(aQ,X(bk,iR)),aC),E(_I(X(aq,pd),ak),aj),E(A(X(hf,gW),aN),am),bQ);iR=_a(_f(bn,eL,aE),_f(ks,kH,X(bj,fI)),E(A(li,ak),aj),_h(X(lk,eL),eR,am),dY);fI=_a(X(_I(kZ,X(d,nk)),X(j,mc)),X(H(aQ,qe),aC),E(_I(ly,ak),aj),E(_I(X(dF,gW),aN),am),bR);gW=_a(X(G(bn,bc),aE),_h(_j(l8,qs,iX),X(ch,jn),X(bj,hg)),_h(lF,ak,aj),_i(qs,mD,am),bI);iX=_a(_i(X(fa,mo),m_,X(bk,aL)),_h(aQ,aL,aC),_h(f6,ak,aj),X(H(fa,mU),am),ea);fa=_a(X(G(dg,da),aZ),_h(nS,kI,X(cl,da)),_h(oT,ak,aj),_h(X(lS,e9),eR,am),eg);e9=_a(X(_I(ba,X(aB,gc)),X(j,qh)),_h(bV,qg,aY),_h(pq,ak,aj),E(A(iZ,aN),am),ei);iZ=_a(E(A(j2,aA),hq),_h(fX,X(cn,X(mA,jI)),X(kf,aA)),X(H(X(hM,dA),ak),aj),_h(X(fK,aA),hM,aU),d0);aA=_a(E(_I(X(fl,l_),X(db,X(f4,eB))),X(f3,qi)),X(G(j1,e_),j7),X(G(X(jh,bF),ak),aj),_h(X(lN,e_),jh,aU),cQ);e_=_a(_h(de,bJ,aR),X(H(X(d,nd),X(cV,mh)),X(an,fG)),X(H(pV,ak),aj),X(G(X(aT,el),eW),am),cf);el=_a(_i(na,X(o9,l1),X(eD,qq)),X(_I(c5,qq),aX),X(H(pk,ak),aj),X(H(X(bz,iM),ds),am),cg);iM=_a(X(H(i9,gQ),kb),X(G(X(fl,jU),X(fm,X(hd,jI))),X(ke,gQ)),_h(o3,ak,aj),E(A(_j(ao,o3,gQ),hw),aU),d1);gQ=_a(E(A(X(fl,ma),X(ck,X(mB,eB))),X(f3,gL)),_f(i8,gL,j3),_h(X(je,jN),ak,aj),_h(X(lO,gL),je,aU),d4);gL=_a(X(H(cu,gb),aE),X(_I(X(d,nb),h8),X(et,jV)),_f(X(au,eF),ak,aj),X(G(X(l7,iD),eT),am),aS);iD=_a(_f(nc,X(gm,dZ),X(fQ,iw)),_f(cX,iw,aC),_h(pg,ak,aj),_i(X(gm,mn),dW,am),bq);iw=_a(E(_I(a5,qn),az),X(_I(pz,kt),X(bA,qn)),X(H(oW,ak),aj),_h(X(fN,iN),bK,am),aJ);iN=_a(X(G(kY,lX),X(bW,fH)),X(H(a4,fH),aD),X(H(X(aq,pK),ak),aj),_f(i1,cK,am),bh);i1=_a(_h(a5,cx,az),X(G(kt,kK),X(bA,cx)),X(G(X(bB,lg),ak),aj),_h(X(bB,iT),bK,am),aK);iT=_a(X(H(kY,pb),qt),X(_I(a4,jW),aD),X(H(lQ,ak),aj),_h(iU,cK,am),cN);iU=_a(X(H(dM,n1),aR),X(G(lK,kE),k4),X(_I(X(ln,aT),ak),aj),_i(X(gz,aT),dt,al),gX);gX=_a(_i(lJ,oJ,X(fj,fy)),E(_I(bN,fy),aX),_i(X(bz,lD),ak,aj),_i(X(bz,pp),d7,al),cS);cS=_a(X(G(dM,X(aO,n1)),aR),E(_I(X(mR,j_),lK),X(aO,k4)),X(_I(X(au,ln),ak),aj),X(_I(X(kE,ql),dt),al),g5);g5=_a(_f(lJ,X(mS,mr),X(fj,k6)),E(A(bN,k6),aX),X(_I(po,ak),aj),_i(_j(ao,k6,po),d7,al),g8);g8=_a(_f(bZ,du,aZ),E(A(oh,jC),X(eu,du)),E(A(eH,ak),aj),E(A(X(du,lw),eV),al),g1);g1=_a(X(G(X(T,eJ),gn),X(dK,kR)),X(H(c_,kR),aY),E(A(ps,ak),aj),_f(aP,dX,al),en);en=_a(_h(bZ,ns,aZ),X(G(hI,jC),X(eu,ns)),E(_I(X(au,f9),ak),aj),E(A(X(oh,jX),eV),al),ed);ed=_a(_h(gn,X(mL,mu),X(dK,k9)),X(G(c_,k9),aY),E(A(l6,ak),aj),_f(p4,dX,al),bU);bU=_a(X(G(bX,jF),az),_h(eE,jv,X(fk,jF)),X(_I(oM,ak),aj),E(A(er,eX),al),gZ);gZ=_a(E(_I(X(T,of),ow),X(co,dc)),E(A(cq,co),aD),_i(pu,ak,aj),E(A(pR,d8),al),g6);g6=_a(X(H(bX,oA),az),_i(X(mH,jZ),jv,X(fk,oA)),X(_I(X(au,eG),ak),aj),E(_I(X(eE,me),eX),al),dv);dv=_a(X(_I(ow,X(mM,mt)),X(dc,k3)),E(_I(cq,k3),aD),X(_I(p7,ak),aj),E(A(_j(ao,k3,p7),d8),al),cF);cF=_a(E(_I(bn,X(j,df)),aE),_i(jD,a7,X(bj,df)),E(_I(X(au,o5),ak),aj),X(G(X(l9,mj),cI),al),g3);g3=_a(_f(lu,oG,X(bk,c4)),_i(aQ,c4,aC),E(_I(pe,ak),aj),_i(X(kP,l2),eU,al),di);di=_a(E(A(bn,oD),aE),_f(l9,jD,n3),E(A(X(au,lj),ak),aj),X(H(X(hS,qv),cI),al),ee);ee=_a(X(H(lu,ce),X(bk,kQ)),X(_I(aQ,kQ),aC),E(_I(X(aq,lz),ak),aj),X(_I(mm,eU),al),cb);cb=_a(X(_I(dg,jx),aZ),X(H(kO,kG),X(cl,jx)),_h(oo,ak,aj),X(H(X(kg,X(ki,mq)),cI),al),gY);gY=_a(E(A(lI,oH),X(cZ,fx)),E(A(bV,fx),aY),_f(X(bo,pH),ak,aj),_i(X(fA,f7),eU,al),cD);cD=_a(_i(dg,n5,aZ),_f(_j(mT,kO,j0),kO,X(cl,n5)),_h(X(au,oU),ak,aj),X(H(X(kG,p9),cI),al),cC);cC=_a(X(G(lI,X(mO,dE)),X(cZ,hv)),E(_I(bV,hv),aY),_h(pH,ak,aj),_i(X(jQ,pI),eU,al),cE);cE=_a(_h(de,hW,aR),X(H(og,nq),a_),X(H(op,ak),aj),E(_I(o0,d8),al),g2);g2=_a(X(_I(fp,jE),X(eD,jG)),X(_I(c5,jG),aX),X(G(oQ,ak),aj),E(_I(pm,eX),al),bH);bH=_a(_f(de,X(at,hW),aR),E(_I(X(mI,mt),nq),X(at,a_)),X(G(X(au,pW),ak),aj),E(_I(X(og,qm),d8),al),bG);bG=_a(_f(jE,X(mK,jZ),X(eD,oB)),_i(c5,oB,aX),X(G(X(aq,pl),ak),aj),E(A(X(fp,gD),eX),al),ec);ec=_a(_i(cu,jy,aE),E(A(X(T,nF),pY),oF),_h(le,ak,aj),_h(oS,dX,al),g0);g0=_a(X(G(oK,jK),oE),E(_I(cX,fw),aC),_h(oO,ak,aj),E(_I(X(fw,lA),eV),al),bS);bS=_a(X(_I(cu,X(jy,X(at,cu))),aE),X(H(X(mJ,mu),pY),X(at,oF)),_h(oR,ak,aj),_h(X(j4,oS),dX,al),b_);b_=_a(E(A(jK,hA),X(at,oE)),E(A(cX,X(at,fw)),aC),_f(X(aq,ph),ak,aj),E(_I(X(oK,ml),eV),al),eb);eb=_a(_h(a5,jH,az),X(_I(hY,kF),X(bA,jH)),X(H(lh,ak),aj),X(_I(oZ,dt),al),g4);g4=_a(X(G(k1,oI),X(bW,fz)),X(_I(a4,fz),aD),X(H(pM,ak),aj),_i(X(bp,pN),d7,al),g7);g7=_a(_f(a5,X(aO,jH),az),E(A(dq,hY),X(an,oC)),X(G(X(au,oX),ak),aj),X(_I(mi,dt),al),d9);d9=_a(_h(k1,pU,X(bW,k8)),_i(a4,k8,aD),X(H(X(aq,lR),ak),aj),X(_I(X(bd,gJ),d7),al),dI);dI=_a(_i(a5,kS,az),E(_I(hV,X(qk,X(hV,a9))),X(bA,kS)),_i(qb,ak,aj),E(_I(qk,X(an,mX)),al),br);\
br=_a(_f(nX,X(nX,X(qr,qu)),X(dd,bW)),_f(a4,dd,aD),_i(cr,ak,aj),E(A(qr,mX),al),aF);aF=_a(X(H(dM,bl),aR),X(G(X(aB,lK),kE),X(an,k4)),_i(ln,ak,aj),X(_I(gz,d7),al),dw);dw=_a(X(_I(ls,oJ),X(fj,k5)),E(_I(bN,k5),aX),_i(lD,ak,aj),_i(pp,dt,al),av);av=_a(E(_I(ka,kT),kd),X(H(dU,X(fq,X(mC,hk))),X(kT,jb)),E(_I(X(jf,jO),ak),aj),_i(X(kT,lU),jf,aV),dP);dP=_a(E(_I(cm,X(bM,X(fr,i5))),X(k_,jc)),_i(i6,k_,j8),E(_I(pE,ak),aj),X(G(X(k_,X(ao,pE)),hx),aV),d3);d3=_a(E(_I(bZ,nr),aZ),X(H(nE,np),X(eu,nr)),E(_I(f9,ak),aj),_f(X(hI,fJ),dX,al),cM);cM=_a(_f(eJ,nT,X(fv,dK)),_i(c_,fv,aY),E(A(pZ,ak),aj),E(_I(qj,eV),al),bf);bf=_a(X(_I(j6,bg),ja),X(G(jT,X(cs,X(hh,hk))),X(bg,j9)),_i(X(ji,jP),ak,aj),_i(X(bg,lV),ji,aV),aG);aG=_a(_i(X(d,dV),X(bi,X(hm,i5)),X(gx,jd)),_h(i7,gx,f1),X(_I(X(hN,ia),ak),aj),_i(X(gx,l3),hN,aV),cd);cd=_a(X(G(bX,ge),az),E(A(nC,X(bD,ez)),X(fk,ge)),X(_I(eG,ak),aj),E(A(X(bB,er),d8),al),ej);ej=_a(E(_I(of,k0),X(dc,n0)),E(A(cq,n0),aD),X(_I(pQ,ak),aj),E(_I(X(bp,pR),eX),al),ek);ek=_a(_h(bn,bm,aE),X(H(l9,ox),X(bj,oD)),E(A(o5,ak),aj),X(_I(X(hS,fh),eU),al),dO);dO=_a(E(_I(k2,eO),X(bk,n4)),X(G(aQ,n4),aC),E(A(X(aq,pe),ak),aj),X(G(X(hf,mm),cI),al),bQ);bQ=_a(_f(bn,df,aE),_h(ox,a7,X(df,jY)),E(_I(lj,ak),aj),X(_I(X(df,lk),eU),al),dY);dY=_a(_i(k2,oG,X(bk,kP)),X(H(aQ,kP),aC),E(A(lz,ak),aj),X(G(X(jQ,mm),cI),al),bR);bR=_a(X(G(bn,nu),aE),E(A(ju,X(j4,X(pT,mj))),X(bj,ex)),_f(lG,ak,aj),_h(pT,mE,al),bI);bI=_a(X(G(oz,X(dj,X(oz,mo))),X(bk,aH)),_h(aQ,aH,aC),_f(X(lG,jR),ak,aj),E(A(dj,mV),al),ea);ea=_a(X(G(dg,gf),aZ),_f(X(d,lu),kG,X(cl,gf)),_f(oU,ak,aj),X(_I(X(jx,lS),eU),al),eg);eg=_a(_i(jL,oH,X(cZ,fA)),_h(bV,fA,aY),_f(lP,ak,aj),X(H(pI,cI),al),ei);ei=_a(E(A(j2,la),hq),_f(dV,X(cn,X(hr,hk)),X(la,kf)),X(G(X(hN,dA),ak),aj),X(_I(X(la,fK),hN),aV),d0);d0=_a(E(A(l_,X(db,X(ho,i5))),X(lb,i_)),X(G(j1,lb),j7),X(H(X(ji,bF),ak),aj),X(_I(X(lb,lN),ji),aV),cQ);cQ=_a(_h(de,nZ,aR),X(H(nD,kN),X(et,hW)),X(G(pW,ak),aj),E(A(X(o0,aT),eX),al),cf);cf=_a(X(G(dk,X(aM,jE)),X(eD,cW)),X(_I(c5,cW),aX),X(G(pl,ak),aj),E(_I(X(bz,pm),d8),al),cg);cg=_a(X(H(i9,n_),kb),X(H(jU,X(fm,X(cj,hk))),X(n_,ke)),_f(X(hx,jJ),ak,aj),X(H(X(cj,X(mF,mq)),hx),aV),d1);d1=_a(E(_I(ma,X(ck,X(fU,i5))),X(fV,f3)),_f(i8,fV,j3),_f(X(jf,jN),ak,aj),X(_I(X(fV,lO),jf),aV),d4);d4=_a(X(H(cu,hu),aE),_i(nF,kM,n7),_h(X(au,oR),ak,aj),E(A(X(n9,l7),eV),al),aS);aS=_a(E(_I(oe,X(aM,jK)),n6),_f(cX,nt,aC),_f(ph,ak,aj),_h(X(hA,mn),dX,al),bq);bq=_a(_f(a5,n2,az),_h(c1,oy,oC),X(G(X(au,lh),ak),aj),X(_I(X(fN,mi),d7),al),aJ);aJ=_a(E(A(lt,pU),X(bW,lv)),_i(a4,lv,aD),X(G(p5,ak),aj),_i(gJ,dt,al),bh);bh=_a(_h(a5,bx,az),X(H(oy,kF),X(bA,bx)),X(H(oX,ak),aj),X(_I(X(bB,oZ),d7),al),aK);aK=_a(X(_I(lt,oI),X(bW,k7)),X(_I(a4,k7),aD),X(G(lR,ak),aj),X(_I(pN,dt),al),cN);ob(0,0)=ib;ob(0,1)=dr;ob(0,2)=fE;ob(0,3)=cc;ob(0,4)=il;ob(0,5)=eM;ob(0,6)=ii;ob(0,7)=h2;ob(0,8)=cL;ob(0,9)=h3;ob(0,10)=is;ob(0,11)=dL;ob(0,12)=iq;ob(0,13)=ig;ob(0,14)=dJ;ob(0,15)=ay;ob(0,16)=h0;ob(0,17)=eo;ob(0,18)=ip;ob(0,19)=ik;ob(0,20)=im;ob(0,21)=dz;ob(0,22)=h5;ob(0,23)=it;ob(0,24)=io;ob(0,25)=cG;ob(0,26)=h4;ob(0,27)=ic;ob(0,28)=gB;ob(0,29)=eP;ob(0,30)=fF;ob(0,31)=gG;ob(1,0)=gE;ob(1,1)=iA;ob(1,2)=iO;ob(1,3)=eh;ob(1,4)=h_;ob(1,5)=gt;ob(1,6)=ih;ob(1,7)=bT;ob(1,8)=gU;ob(1,9)=d_;ob(1,10)=dT;ob(1,11)=cA;ob(1,12)=bO;ob(1,13)=iB;ob(1,14)=i0;ob(1,15)=in;ob(1,16)=gV;ob(1,17)=gA;ob(1,18)=iz;ob(1,19)=dp;ob(1,20)=iY;ob(1,21)=bu;ob(1,22)=gv;ob(1,23)=eQ;ob(1,24)=h9;ob(1,25)=h6;ob(1,26)=gu;ob(1,27)=iW;ob(1,28)=ie;ob(1,29)=ir;ob(1,30)=eZ;ob(1,31)=gI;ob(2,0)=ij;ob(2,1)=gC;ob(2,2)=dm;ob(2,3)=iH;ob(2,4)=i2;ob(2,5)=e8;ob(2,6)=fb;ob(2,7)=iv;ob(2,8)=gM;ob(2,9)=be;ob(2,10)=cP;ob(2,11)=iJ;ob(2,12)=dB;ob(2,13)=gT;ob(2,14)=cR;ob(2,15)=h7;ob(2,16)=gN;ob(2,17)=gy;ob(2,18)=dl;ob(2,19)=iF;ob(2,20)=iy;ob(2,21)=h1;ob(2,22)=bE;ob(2,23)=gS;ob(2,24)=iL;ob(2,25)=iQ;ob(2,26)=cH;ob(2,27)=iC;ob(2,28)=ix;ob(2,29)=cO;ob(2,30)=eK;ob(2,31)=iS;ob(3,0)=fc;ob(3,1)=iG;ob(3,2)=iP;ob(3,3)=iI;ob(3,4)=ef;ob(3,5)=gK;ob(3,6)=gR;ob(3,7)=iu;ob(3,8)=bC;ob(3,9)=gO;ob(3,10)=gP;ob(3,11)=iK;ob(3,12)=iV;ob(3,13)=iE;ob(3,14)=iR;ob(3,15)=fI;ob(3,16)=gW;ob(3,17)=iX;ob(3,18)=fa;ob(3,19)=e9;ob(3,20)=iZ;ob(3,21)=aA;ob(3,22)=e_;ob(3,23)=el;ob(3,24)=iM;ob(3,25)=gQ;ob(3,26)=gL;ob(3,27)=iD;ob(3,28)=iw;ob(3,29)=iN;ob(3,30)=i1;ob(3,31)=iT;ob(4,0)=iU;ob(4,1)=gX;ob(4,2)=cS;ob(4,3)=g5;ob(4,4)=g8;ob(4,5)=g1;ob(4,6)=en;ob(4,7)=ed;ob(4,8)=bU;ob(4,9)=gZ;ob(4,10)=g6;ob(4,11)=dv;ob(4,12)=cF;ob(4,13)=g3;ob(4,14)=di;ob(4,15)=ee;ob(4,16)=cb;ob(4,17)=gY;ob(4,18)=cD;ob(4,19)=cC;ob(4,20)=cE;ob(4,21)=g2;ob(4,22)=bH;ob(4,23)=bG;ob(4,24)=ec;ob(4,25)=g0;ob(4,26)=bS;ob(4,27)=b_;ob(4,28)=eb;ob(4,29)=g4;ob(4,30)=g7;ob(4,31)=d9;ob(5,0)=dI;ob(5,1)=br;ob(5,2)=aF;ob(5,3)=dw;ob(5,4)=av;ob(5,5)=dP;ob(5,6)=d3;ob(5,7)=cM;ob(5,8)=bf;ob(5,9)=aG;ob(5,10)=cd;ob(5,11)=ej;ob(5,12)=ek;ob(5,13)=dO;ob(5,14)=bQ;ob(5,15)=dY;ob(5,16)=bR;ob(5,17)=bI;ob(5,18)=ea;ob(5,19)=eg;ob(5,20)=ei;ob(5,21)=d0;ob(5,22)=cQ;ob(5,23)=cf;ob(5,24)=cg;ob(5,25)=d1;ob(5,26)=d4;ob(5,27)=aS;ob(5,28)=bq;ob(5,29)=aJ;ob(5,30)=bh;ob(5,31)=aK;oa(0)=A(_e(O(ib,dr),O(fE,cc),O(O(il,eM),O(ii,h2)),O(O(O(cL,h3),O(is,dL)),O(O(iq,ig),O(dJ,ay))),O(O(O(O(h0,eo),O(ip,ik)),O(O(im,dz),O(h5,it))),O(O(O(io,cG),O(h4,ic)),O(O(gB,eP),O(fF,gG))))),ab);oa(1)=A(_e(O(gE,iA),O(iO,eh),O(O(h_,gt),O(ih,bT)),O(O(O(gU,d_),O(dT,cA)),O(O(bO,iB),O(i0,in))),O(O(O(O(gV,gA),O(iz,dp)),O(O(iY,bu),O(gv,eQ))),O(O(O(h9,h6),O(gu,iW)),O(O(ie,ir),O(eZ,gI))))),ab);oa(2)=A(_e(O(ij,gC),O(dm,iH),O(O(i2,e8),O(fb,iv)),O(O(O(gM,be),O(cP,iJ)),O(O(dB,gT),O(cR,h7))),O(O(O(O(gN,gy),O(dl,iF)),O(O(iy,h1),O(bE,gS))),O(O(O(iL,iQ),O(cH,iC)),O(O(ix,cO),O(eK,iS))))),ab);oa(3)=A(_e(O(fc,iG),O(iP,iI),O(O(ef,gK),O(gR,iu)),O(O(O(bC,gO),O(gP,iK)),O(O(iV,iE),O(iR,fI))),O(O(O(O(gW,iX),O(fa,e9)),O(O(iZ,aA),O(e_,el))),O(O(O(iM,gQ),O(gL,iD)),O(O(iw,iN),O(i1,iT))))),ab);oa(4)=A(_e(O(iU,gX),O(cS,g5),O(O(g8,g1),O(en,ed)),O(O(O(bU,gZ),O(g6,dv)),O(O(cF,g3),O(di,ee))),O(O(O(O(cb,gY),O(cD,cC)),O(O(cE,g2),O(bH,bG))),O(O(O(ec,g0),O(bS,b_)),O(O(eb,g4),O(g7,d9))))),ab);oa(5)=A(_e(O(dI,br),O(aF,dw),O(O(av,dP),O(d3,cM)),O(O(O(bf,aG),O(cd,ej)),O(O(ek,dO),O(bQ,dY))),O(O(O(O(bR,bI),O(ea,eg)),O(O(ei,d0),O(cQ,cf))),O(O(O(cg,d1),O(d4,aS)),O(O(bq,aJ),O(bh,aK))))),ab);\
}while(0)
#endif
#define RU4_CASC2_Y17_EVAL(Y25,IS_QB,BM5,PAR,DO_FLP,CAP_S2_STMT,OK_CUR,OK_FLP) do { u32 _ry=(Y25);u1 _ry0=(u1)((_ry>>0u)&1u),_ry1=(u1)((_ry>>1u)&1u),_ry2=(u1)((_ry>>2u)&1u),_ry3=x1((u1)((_ry>>3u)&1u),(IS_QB)),_ry4=(u1)((_ry>>4u)&1u);u1 _ry5=(u1)((_ry>>5u)&1u),_ry6=(u1)((_ry>>6u)&1u),_ry7=(u1)((_ry>>7u)&1u),_ry8=(u1)((_ry>>8u)&1u),_ry9=(u1)((_ry>>9u)&1u);u1 _ry10=(u1)((_ry>>10u)&1u),_ry11=(u1)((_ry>>11u)&1u),_ry12=(u1)((_ry>>12u)&1u),_ry13=(u1)((_ry>>13u)&1u),_ry14=(u1)((_ry>>14u)&1u);u1 _ry15=(u1)((_ry>>15u)&1u),_ry16=(u1)((_ry>>16u)&1u),_ry17=(u1)((_ry>>17u)&1u),_ry18=(u1)((_ry>>18u)&1u),_ry19=(u1)((_ry>>19u)&1u);u1 _ry20=(u1)((_ry>>20u)&1u),_ry21=(u1)((_ry>>21u)&1u),_ry22=(u1)((_ry>>22u)&1u),_ry23=(u1)((_ry>>23u)&1u),_ry24=(u1)((_ry>>24u)&1u);u8 _rm=(BM5);u1 _rm0=(u1)((_rm>>0u)&1u),_rm1=(u1)((_rm>>1u)&1u),_rm2=(u1)((_rm>>2u)&1u),_rm3=(u1)((_rm>>3u)&1u),_rm4=(u1)((_rm>>4u)&1u);u1 _rp=(PAR);(void)_ry14;u1 _l0 = x1(_ry21,_rm2);u1 _l2 = x1(_ry23,_rm1);u1 _l5 = x1(_ry21,_rm3);u1 _l6 = x1(_rm2,_rm4);u1 _l10 = x1(_ry11,_ry12);u1 _l14 = x1(_ry17,_rm4);u1 _l15 = x1(_ry8,_rm2);u1 _l16 = x1(_ry0,_rm0);u1 _l18 = x1(_ry15,_rm1);u1 _l19 = x1(_rm0,_rm2);u1 _l21 = x1(_ry16,_rm0);u1 _l22 = x1(_ry5,_rp);u1 _l30 = x1(_ry18,_l14);u1 _l31 = x1(_ry6,_l22);u1 _a0 = a1(_ry0,_rm0);u1 _a1 = a1(_l0,_l5);u1 _a5 = a1(not1(_ry4),not1(_l6));u1 _l1 = x1(_ry5,_a5);u1 _l4 = x1(_ry21,_a1);u1 _l12 = x1(_ry1,_a0);u1 _l23 = x1(_ry19,_l1);u1 _l24 = x1(_ry22,_l4);u1 _l32 = x1(_ry13,_l23);u1 _l33 = x1(_l23,_l24);u1 _l34 = x1(_l6,_l24);u1 _l36 = x1(_l12,_l31);u1 _l38 = x1(_l12,_l33);u1 _l42 = x1(_rm1,_l38);u1 _a2 = a1(not1(_l4),not1(_ry22));u1 _l7 = x1(_ry23,_a2);u1 _a3 = a1(_l2,not1(_l7));u1 _l9 = x1(_ry24,_a3);u1 _l25 = x1(_ry23,_l9);u1 _l35 = x1(_rm3,_l25);u1 _l40 = x1(_l0,_l35);u1 _l44 = x1(_rp,_l40);u1 _l45 = x1(_l16,_l40);u1 _l49 = x1(_l24,_l44);u1 _l50 = x1(_rm4,_l45);u1 _l51 = x1(_l30,_l45);u1 _l52 = x1(_l24,_l45);u1 _l56 = x1(_ry11,_l49);u1 _l57 = x1(_l18,_l52);u1 _a4 = a1(not1(_ry7),not1(_l44));u1 _a7 = a1(not1(_l50),not1(_ry18));u1 _l3 = x1(_ry8,_a4);u1 _l8 = x1(_ry19,_a7);u1 _l41 = x1(_a7,_l36);u1 _l46 = x1(_l7,_l41);u1 _l47 = x1(_a7,_l42);u1 _l54 = x1(_rm0,_l47);u1 _l55 = x1(_l15,_l47);u1 _l59 = x1(_ry15,_l54);u1 _l60 = x1(_l14,_l54);u1 _l61 = x1(_l49,_l55);u1 _l63 = x1(_a4,_l61);u1 _l64 = x1(_l5,_l61);u1 _l66 = x1(_l54,_l63);u1 _l67 = x1(_ry12,_l63);u1 _l68 = x1(_ry9,_l64);u1 _l69 = x1(_ry5,_l66);u1 _l70 = x1(_rm1,_l67);u1 _l72 = x1(_ry6,_l68);u1 _l73 = x1(_l19,_l70);u1 _l74 = x1(_ry0,_l72);u1 _l75 = x1(_rm4,_l74);u1 _l76 = x1(_a5,_l75);u1 _a6 = a1(_l69,not1(_l1));u1 _a8 = a1(_l33,not1(_l8));u1 _a9 = a1(_l55,not1(_l3));u1 _a10 = a1(not1(_l57),_l59);u1 _l11 = x1(_ry15,_a10);u1 _l17 = x1(_ry20,_a8);u1 _l20 = x1(_a6,_a9);u1 _l27 = x1(_ry16,_l11);u1 _l28 = x1(_a6,_l11);u1 _l37 = x1(_l17,_l32);u1 _l53 = x1(_l28,_l46);u1 _l58 = x1(_l17,_l53);u1 _l71 = x1(_l37,_l67);u1 _l77 = x1(_l20,_l76);u1 _a11 = a1(_l77,_l56);u1 _l26 = x1(_a11,_l10);u1 _l39 = x1(_l26,_l34);u1 _l43 = x1(_l8,_l39);u1 _l48 = x1(_l21,_l43);u1 _l62 = x1(_l39,_l58);u1 _a12 = a1(not1(_l48),_l27);u1 _a13 = a1(not1(_l73),_l26);u1 _l13 = x1(_ry17,_a12);u1 _l29 = x1(_ry16,_l13);u1 _l65 = x1(_l13,_l62);u1 _a14 = a1(not1(_l60),_l29);u1 _c0 = not1(_l65);u1 _c1 = x1(_a13,not1(_l71));u1 _c2 = x1(_a14,_l51);u1 _p_cur=a1(not1(o1(_c0,_c1)),not1(_c2));u1 _c2_flp=x1(a1(_l60,not1(_l29)),not1(_l51));u1 _p_flp=a1((DO_FLP),a1(not1(o1(not1(_c0),_c1)),not1(_c2_flp)));if (o1(_p_cur,_p_flp)) { CAP_S2_STMT;u1 _rs1_22 = x1(_ry22,_a1);u1 _rs2_0=x1(_ry1,_rm1);u1 _rs2_1=x1(_ry5,_ry19);u1 _rs2_2=x1(_rm2,_rm3);u1 _rs2_4=x1(_ry15,_rm0);u1 _rs2_7=x1(_ry8,_ry9);u1 _rs2_8=x1(_rm0,_rm2);u1 _rs2_9=x1(_ry2,_ry11);u1 _rs2_10=x1(_ry15,_ry19);u1 _rs2_11=x1(_rm4,_rs2_0);u1 _rs2_12=x1(_a0,_rs2_1);u1 _rs2_13=x1(_rp,_rs2_1);u1 _rs2_15=x1(_ry11,_rs2_2);u1 _rs2_16=x1(_rm1,_rs2_4);u1 _rs2_17=x1(_ry3,_rs2_4);u1 _rs2_19=x1(_ry10,_rs2_7);u1 _rs2_20=x1(_ry21,_a5);u1 _rs2_21=x1(_rs2_8,_a5);u1 _rs2_22=x1(_ry0,_rs2_11);u1 _rs2_23=x1(_rs2_10,_rs2_11);u1 _rs2_24=a1(_rs2_11,_l12);u1 _rs2_26=x1(_rs2_13,_rs2_15);u1 _rs2_28=x1(_l6,_rs2_16);u1 _rs2_29=x1(_l6,_rs2_17);u1 _rs2_30=x1(_rs2_15,_rs1_22);u1 _rs2_33=x1(_ry2,_rs2_24);u1 _rs2_34=x1(_rs2_20,_rs2_26);u1 _rs2_36=x1(_rs2_9,_rs2_28);u1 _rs2_37=x1(_rs2_12,_rs2_29);u1 _rs2_38=x1(_rs2_23,_rs2_30);u1 _rs2_40=x1(_ry1,_rs2_33);u1 _rs2_41=x1(_l1,_rs2_36);u1 _rs2_42=x1(_rs2_24,_rs2_37);u1 _rs2_43=x1(_rs2_33,_rs2_38);u1 _rs2_44=x1(_ry24,_a3);u1 _rs2_45=x1(_a2,_rs2_44);u1 _rs2_46=x1(_rp,_l25);u1 _rs2_48=x1(_rs2_21,_l25);u1 _rs2_50=x1(_rs2_22,_rs2_46);u1 _rs2_51=x1(_rs2_42,_rs2_46);u1 _rs2_52=x1(_rs2_12,_a7);u1 _rs2_53=x1(_rs2_34,_a7);u1 _rs2_55=x1(_rs2_50,_rs2_52);u1 _rs2_56=x1(_ry20,_a8);u1 _rs2_57=x1(_ry11,_rs2_55);u1 _rs2_58=x1(_ry6,_a6);u1 _rs2_59=x1(_rs2_51,_rs2_58);u1 _rs2_60=x1(_rs2_7,_a9);u1 _rs2_61=x1(_rs2_53,_a9);u1 _rs2_62=x1(_ry16,_a10);u1 _rs2_63=x1(_rs2_58,_rs2_60);u1 _rs2_64=x1(_rs2_41,_rs2_62);u1 _rs2_65=x1(_rs2_56,_rs2_62);u1 _rs2_66=x1(_ry10,_rs2_63);u1 _rs2_67=x1(_rs2_43,_rs2_65);u1 _rs2_68=x1(_rs2_59,_rs2_65);u1 _rs2_69=x1(_rs2_48,_rs2_66);u1 _rs2_70=x1(_rs2_57,_rs2_66);u1 _rs2_71=x1(_l3,_rs2_67);u1 _rs2_72=x1(_rs2_19,_rs2_67);u1 _rs2_73=x1(_ry12,_a11);u1 _rs2_74=x1(_rs2_64,_rs2_73);u1 _rs2_75=x1(_rs2_45,_rs2_73);u1 _rs2_76=a1(_rs2_40,not1(_rs2_74));u1 _rs2_77=x1(_a4,_rs2_75);u1 _rs2_78=x1(_rs2_71,_rs2_75);u1 _rs2_79=x1(_rs2_68,_rs2_76);u1 _rs2_80=x1(_rs2_61,_rs2_77);u1 _rs2_81=x1(_rs2_72,_rs2_77);u1 _rs2_82=a1(_rs2_69,_rs2_78);u1 _rs2_83=a1(_rs2_60,not1(_rs2_80));u1 _rs2_84=x1(_rs2_70,_rs2_82);u1 _rs2_85=x1(_rs2_81,_rs2_83);u1 _rs2_86=o1(not1(_rs2_79),_rs2_85);u1 _rs2_87=o1(_rs2_84,_rs2_86);u1 _s2p=not1(_rs2_87);(OK_CUR)=a1(_p_cur,_s2p);(OK_FLP)=a1(_p_flp,_s2p);} } while (0)
#endif
#ifndef U_RECON_K5_0X58C_UNIV_I1_H
#define U_RECON_K5_0X58C_UNIV_I1_H
_k u32 u_recon_k5_0x58c_univ_i1(u32 y25,u8 bm5,u1 par){(void)y25;(void)bm5;(void)par;u1 y0=(u1)((y25>>0u)&1u),y1=(u1)((y25>>1u)&1u),y2=(u1)((y25>>2u)&1u),y4=(u1)((y25>>4u)&1u),y5=(u1)((y25>>5u)&1u);u1 y6=(u1)((y25>>6u)&1u),y7=(u1)((y25>>7u)&1u),y8=(u1)((y25>>8u)&1u),y9=(u1)((y25>>9u)&1u),y11=(u1)((y25>>11u)&1u);u1 y12=(u1)((y25>>12u)&1u),y15=(u1)((y25>>15u)&1u),y16=(u1)((y25>>16u)&1u),y18=(u1)((y25>>18u)&1u),y19=(u1)((y25>>19u)&1u);u1 y20=(u1)((y25>>20u)&1u),y21=(u1)((y25>>21u)&1u),y22=(u1)((y25>>22u)&1u),y23=(u1)((y25>>23u)&1u),y24=(u1)((y25>>24u)&1u);u1 m0=(u1)((bm5>>0u)&1u),m1=(u1)((bm5>>1u)&1u),m2=(u1)((bm5>>2u)&1u),m3=(u1)((bm5>>3u)&1u),m4=(u1)((bm5>>4u)&1u);u1 t0=x1(y21,m2);u1 t1=x1(y21,m3);u1 t2=x1(y23,m1);u1 t3=x1(m1,m4);u1 t4=x1(m2,m4);u1 t5=x1(m4,par);u1 t6=a1(y0,m0);u1 t7=x1(m3,par);u1 t8=x1(m0,m2);u1 t9=x1(y15,m1);u1 t10=x1(y15,y16);u1 t11=x1(y5,par);u1 t12=x1(y11,y12);u1 t13=x1(y19,m4);u1 t14=a1(t0,t1);u1 t15=x1(m4,t1);u1 t16=x1(y1,t3);u1 t17=x1(y0,t3);u1 t18=a1(not1(y4),not1(t4));u1 t19=x1(y19,t4);u1 t20=x1(y1,t6);u1 t21=x1(m3,t9);u1 t22=x1(y21,t14);u1 t23=x1(y22,t14);u1 t24=x1(t11,t17);u1 t25=x1(y5,t18);u1 t26=x1(t8,t20);u1 t27=a1(t16,t20);u1 t28=a1(not1(y22),not1(t22));u1 t29=x1(y21,t23);u1 t30=x1(t21,t23);u1 t31=x1(t20,t24);u1 t32=x1(y19,t25);u1 t33=x1(t3,t25);u1 t34=x1(t23,t26);u1 t35=x1(y2,t27);u1 t36=x1(y23,t28);u1 t37=x1(t7,t28);u1 t38=x1(t29,t32);u1 t39=x1(m1,t32);u1 t40=x1(t26,t32);u1 t41=x1(m2,t32);u1 t42=x1(y20,t35);u1 t43=a1(t2,not1(t36));u1 t44=x1(t19,t36);u1 t45=x1(m4,t39);u1 t46=x1(m2,t39);u1 t47=x1(t6,t41);u1 t48=x1(y24,t43);u1 t49=x1(t35,t45);u1 t50=x1(y23,t48);u1 t51=x1(t37,t48);u1 t52=x1(t36,t49);u1 t53=x1(t7,t50);u1 t54=x1(t8,t50);u1 t55=x1(t31,t50);u1 t56=x1(t34,t51);u1 t57=x1(t41,t51);u1 t58=x1(t0,t53);u1 t59=x1(t23,t53);u1 t60=x1(y0,t54);u1 t61=x1(t18,t54);u1 t62=x1(t11,t54);u1 t63=a1(not1(y7),not1(t58));u1 t64=x1(m2,t59);u1 t65=x1(m0,t59);u1 t66=x1(t15,t60);u1 t67=x1(t30,t60);u1 t68=x1(y8,t63);u1 t69=x1(t56,t63);u1 t70=x1(y11,t64);u1 t71=a1(not1(y18),not1(t66));u1 t72=x1(t65,t68);u1 t73=x1(y19,t71);u1 t74=x1(y21,t71);u1 t75=x1(y5,t72);u1 t76=x1(t25,t72);u1 t77=a1(t38,not1(t73));u1 t78=x1(t55,t73);u1 t79=x1(t23,t74);u1 t80=x1(t68,t74);u1 t81=a1(not1(t25),t75);u1 t82=x1(t42,t77);u1 t83=x1(t32,t79);u1 t84=x1(t20,t79);u1 t85=x1(y1,t79);u1 t86=x1(t13,t79);u1 t87=x1(t53,t80);u1 t88=x1(t57,t80);u1 t89=x1(y6,t81);u1 t90=x1(t39,t84);u1 t91=x1(t44,t84);u1 t92=x1(t52,t85);u1 t93=x1(t82,t85);u1 t94=x1(t40,t87);u1 t95=x1(t46,t87);u1 t96=x1(m0,t90);u1 t97=x1(m2,t90);u1 t98=x1(t4,t90);u1 t99=x1(t89,t93);u1 t100=x1(y15,t96);u1 t101=x1(m4,t96);u1 t102=x1(y8,t97);u1 t103=x1(y5,t99);u1 t104=x1(t62,t99);u1 t105=a1(not1(t67),t100);u1 t106=a1(not1(t68),t102);u1 t107=x1(t10,t105);u1 t108=x1(y9,t106);u1 t109=x1(t82,t107);u1 t110=x1(t92,t107);u1 t111=x1(t33,t107);u1 t112=x1(y8,t108);u1 t113=x1(t69,t108);u1 t114=x1(t89,t112);u1 t115=x1(t91,t112);u1 t116=x1(t47,t112);u1 t117=x1(t25,t112);u1 t118=x1(t107,t113);u1 t119=x1(t61,t114);u1 t120=x1(t78,t114);u1 t121=x1(t109,t116);u1 t122=x1(t93,t117);u1 t123=x1(m4,t119);u1 t124=a1(t70,t120);u1 t125=x1(t12,t124);u1 t126=x1(t8,t125);u1 t127=x1(t88,t125);u1 t128=x1(t122,t125);u1 t129=x1(t95,t125);u1 t130=x1(t104,t125);u1 t131=x1(t86,t126);u1 t132=x1(t111,t126);u1 t133=x1(t103,t126);return pack32_u1(not1(t72),t115,not1(t130),t98,not1(t129),not1(t128),m0,t3,not1(t132),t5,t4,t76,not1(t121),t58,t97,t127,t119,t64,not1(t94),t118,t123,t96,not1(t131),not1(t101),t66,t83,not1(t110),m2,t29,m1,not1(t133),m4);}
#endif
_k u1 step18_ok(u32 w18){u32 e18=add32(V86_S18_E18_BASE,w18),a18=add32(V86_S18_A18_BASE,w18);if(o1((u1)(a32(e18,V86_S18_E_MASK)!=V86_S18_E_VAL),(u1)(a32(a18,V86_S18_A_MASK)!=V86_S18_A_VAL))){return 0u;}u32 dch19=sub32(ch32_c(e18,V86_S18_E17P,V86_S18_E16P),ch32_c(e18,V86_S18_E17,V86_S18_E16));u32 dt1_19=add32(V86_S18_DE15,dch19);if(add32(V86_S18_DA15,dt1_19)!=V86_S18_DE19_TGT){return 0u;}u32 a18p=add32(a18,V86_S18_DA18);u32 dt2_19=add32(sub32(S0_c(a18p),S0_c(a18)),sub32(maj32_c(a18p,V86_S18_A17,V86_S18_A16P),maj32_c(a18,V86_S18_A17,V86_S18_A16)));if(add32(dt1_19,dt2_19)!=V86_S18_DA19_TGT){return 0u;}return 1u;}_l u1 test_verified_good_pair(u32 a0,u32 a1,u32 a2,u32 a3,u8 cv_tag){if(CNT_G1>=V86_CAP_G1){STAT_INC(cap_aborts);return 1u;}CNT_G1=add32(CNT_G1,1u);STAT_INC(g1_hits);cv_slot_t cvs;READ_CV_SLOT_LOCAL(cv_tag,cvs);cv_b0_t cvb;READ_CV_B0_LOCAL(cv_tag,cvb);u32 w15_orig=add32(W15_BASE,add32(BATCH_BASE_CVI,(u32)cv_tag));u256_t b0_hi_orig=u256_mk4(B0_PREF15.b0_hi_base.w0,B0_PREF15.b0_hi_base.w1,B0_PREF15.b0_hi_base.w2,pk2(B0_PREF15.w14,w15_orig));u32 cv0=cvs.cv0,cv1=cvs.cv1,cv2=cvs.cv2,cv3=cvb.cv3;u32 cv4=cvs.cv4,cv5=cvs.cv5,cv6=cvb.cv6,cv7=cvb.cv7;u32 e0=sub32(sub32(add32(a0,cv3),S0_c(cv0)),maj32_c(cv0,cv1,cv2));u32 e1=sub32(sub32(add32(a1,cv2),S0_c(a0)),maj32_c(a0,cv0,cv1));u32 e2=sub32(sub32(add32(a2,cv1),S0_c(a1)),maj32_c(a1,a0,cv0));u32 e3=sub32(sub32(add32(a3,cv0),S0_c(a2)),maj32_c(a2,a1,a0));u32 e4=sub32(sub32(add32(V86_CORE_A4,a0),S0_c(a3)),maj32_c(a3,a2,a1));u32 e5=sub32(sub32(add32(V86_CORE_A5,a1),S0_c(V86_CORE_A4)),maj32_c(V86_CORE_A4,a3,a2));u32 e6=sub32(sub32(add32(V86_CORE_A6,a2),S0_c(V86_CORE_A5)),maj32_c(V86_CORE_A5,V86_CORE_A4,a3));u32 e7=sub32(sub32(add32(V86_CORE_A7,a3),S0_c(V86_CORE_A6)),maj32_c(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));u32 m0=sub32(sub32(sub32(sub32(sub32(e0,cv3),cv7),S1_c(cv4)),ch32_c(cv4,cv5,cv6)),0x428a2f98u);u32 m1=sub32(sub32(sub32(sub32(sub32(e1,cv2),cv6),S1_c(e0)),ch32_c(e0,cv4,cv5)),0x71374491u);u32 m2=sub32(sub32(sub32(sub32(sub32(e2,cv1),cv5),S1_c(e1)),ch32_c(e1,e0,cv4)),0xb5c0fbcfu);u32 m3=sub32(sub32(sub32(sub32(sub32(e3,cv0),cv4),S1_c(e2)),ch32_c(e2,e1,e0)),0xe9b5dba5u);u32 m4=sub32(sub32(sub32(sub32(sub32(e4,a0),e0),S1_c(e3)),ch32_c(e3,e2,e1)),0x3956c25bu);u32 m5=sub32(sub32(sub32(sub32(sub32(e5,a1),e1),S1_c(e4)),ch32_c(e4,e3,e2)),0x59f111f1u);u32 m6=sub32(sub32(sub32(sub32(sub32(e6,a2),e2),S1_c(e5)),ch32_c(e5,e4,e3)),0x923f82a4u);u32 m7=sub32(sub32(sub32(sub32(sub32(e7,a3),e3),S1_c(e6)),ch32_c(e6,e5,e4)),0xab1c5ed5u);u32 m8=sub32(sub32(sub32(sub32(sub32(V86_CORE_E8,V86_CORE_A4),e4),S1_c(e7)),ch32_c(e7,e6,e5)),0xd807aa98u);u32 m9=sub32(sub32(sub32(sub32(sub32(V86_CORE_E9,V86_CORE_A5),e5),S1_c(V86_CORE_E8)),ch32_c(V86_CORE_E8,e7,e6)),0x12835b01u);u32 m10=sub32(sub32(sub32(sub32(sub32(V86_CORE_E10,V86_CORE_A6),e6),S1_c(V86_CORE_E9)),ch32_c(V86_CORE_E9,V86_CORE_E8,e7)),0x243185beu);u32 m11=sub32(sub32(sub32(sub32(sub32(V86_CORE_E11,V86_CORE_A7),e7),S1_c(V86_CORE_E10)),ch32_c(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);u256_t cvw=u256_mk4(pk2(cv0,cv1),pk2(cv2,cv3),pk2(cv4,cv5),pk2(cv6,cv7));u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));u256_t mx8=u256_mk4(pk2(m8,m9),pk2(m10,m11),pk2(V86_CORE_W12,V86_CORE_W13),pk2(V86_CORE_W14,V86_CORE_W15));u256_t my8=u256_mk4(pk2(add32(m8,V86_DM8),add32(m9,V86_DM9)),pk2(add32(m10,V86_DM10),add32(m11,V86_DM11)),pk2(add32(V86_CORE_W12,V86_DM12),V86_CORE_W13),pk2(V86_CORE_W14,V86_CORE_W15));u256_t dx=compress39_reg(cvw,m07,mx8);u256_t dy=compress39_reg(cvw,m07,my8);mark_cv_done(cv_tag);S2C_CUR_DONE=1u;if(!u256_nz(u256_xor(dx,dy))){OUTBUF_0=B0_PREF15.b0_lo;OUTBUF_1=b0_hi_orig;OUTBUF_2=m07;OUTBUF_3=mx8;OUTBUF_4=B0_PREF15.b0_lo;OUTBUF_5=b0_hi_orig;OUTBUF_6=m07;OUTBUF_7=my8;STOP_IS_FOUND=1u;return 1u;}return 0u;}_k u8 stage3_test_w11_post(u32 w11,u32 a3,u32 e7,u32 e6,u32 y,u32 a2,u32 fib,u32 a0s,u32 a1,u8 cv_tag){if(CNT_F10_HIT>=V86_CAP_F10_HIT){STAT_INC(cap_aborts);return 1u;}CNT_F10_HIT=add32(CNT_F10_HIT,1u);STAT_INC(f10_hits);u32 e4=sub32(sub32(add32(a0s,V86_CORE_A4),S0_c(a3)),maj32_c(a3,a2,a1));u32 e5=sub32(sub32(add32(a1,V86_CORE_A5),S0_c(V86_CORE_A4)),maj32_c(V86_CORE_A4,a3,a2));u32 w8=sub32(sub32(sub32(sub32(sub32(V86_CORE_E8,V86_CORE_A4),e4),S1_c(e7)),ch32_c(e7,e6,e5)),0xd807aa98u);if(!f8_ok(w8)){return 0u;}if(CNT_S18_CHK>=V86_CAP_S18_CHK){STAT_INC(cap_aborts);return 1u;}CNT_S18_CHK=add32(CNT_S18_CHK,1u);STAT_INC(s17_hits);cv_slot_t cvs;READ_CV_SLOT_LOCAL(cv_tag,cvs);u32 e0s=add32(a0s,cvs.ce0);u32 e1=sub32(sub32(add32(cvs.cv2,a1),S0_c(a0s)),maj32_c(a0s,cvs.cv0,cvs.cv1));u32 e2=sub32(sub32(add32(a2,cvs.cv1),S0_c(a1)),maj32_c(a1,a0s,cvs.cv0));u32 c3=sub32(sub32(sub32(sub32(sub32(sub32(0u,S0_c(a2)),maj32_c(a2,a1,a0s)),cvs.cv4),S1_c(e2)),ch32_c(e2,e1,e0s)),0xe9b5dba5u);u32 w18=sub32(add32(add32(C18_BASE,y),s0_c(add32(a3,c3))),a3);(void)w11;(void)fib;if(!step18_ok(w18)){return 0u;}STAT_INC(s18_ok_hits);if(test_verified_good_pair(a0s,a1,a2,a3,cv_tag)){return 1u;}return 2u;}
#define S3_BIT8_BL(W_B,CA_S,E7B_S,A5_S,A4_S,CE6_S,E9_S,E8_S,KPR_S,A2_S,FIB_S,BA,CE7,BC6,CKP,CE6,CFB,BAD) do { u1 _ca=(u1)((CA_S) & 1u),_e7b=(u1)((E7B_S) & 1u),_a5=(u1)((A5_S) & 1u),_a4=(u1)((A4_S) & 1u);u1 _c6s = (u1)((CE6_S) & 1u),_e9 = (u1)((E9_S) & 1u),_e8 = (u1)((E8_S) & 1u),_kpr = (u1)((KPR_S) & 1u);u1 _a2=(u1)((A2_S) & 1u),_fib=(u1)((FIB_S) & 1u);u8 _mca=b8(_ca),_nmca=n8(_mca),_me7b=b8(_e7b),_mc6=b8(_c6s),_nmc6=n8(_mc6);u8 _mkp=b8(_kpr),_ma2=b8(_a2),_mfib=b8(_fib);u8 _ma5a4 = b8(a1(_a5,_a4)),_ma5xa4 = b8(x1(_a5,_a4)),_me9e8 = b8(a1(_e9,_e8)),_mne9 = b8(not1(_e9));u8 _ma4a2=b8(a1(_a4,_a2)),_ma4xa2=b8(x1(_a4,_a2)),_me8=b8(_e8);u8 _wb=(W_B);u8 _t1=x8(_wb,_mca),_a3=x8(_t1,(BA));(BA)=x8(_nmca,a8(n8(_t1),x8((BA),_nmca)));u8 _t2=x8(_a3,_me7b),_e7=x8(_t2,(CE7));(CE7)=x8(_me7b,a8(_t2,x8((CE7),_me7b)));u8 _m54=o8(_ma5a4,a8(_ma5xa4,_a3));u8 _t3=x8(_m54,_mc6),_c6=x8(_t3,(BC6));(BC6)=x8(_nmc6,a8(n8(_t3),x8((BC6),_nmc6)));u8 _ch98=o8(_me9e8,a8(_mne9,_e7));u8 _pkp=x8(_c6,_ch98),_kps=x8(_pkp,(CKP));(CKP)=o8(a8(_c6,_ch98),a8((CKP),_pkp));(BAD)=o8((BAD),x8(_kps,_mkp));u8 _t4=x8(_c6,_ma2),_e6=x8(_t4,(CE6));(CE6)=x8(_ma2,a8(_t4,x8((CE6),_ma2)));u8 _m43=o8(_ma4a2,a8(_ma4xa2,_a3));u8 _ch87=x8(_e6,a8(_me8,x8(_e7,_e6)));u8 _t5=x8(_ch87,(CFB)),_fbs=x8(_t5,_m43);(CFB)=x8(_ch87,a8(_t5,x8(_ch87,n8(_m43))));(BAD)=o8((BAD),x8(_fbs,_mfib));} while (0)
#define S3_ADV_SR(CA,E7B,A5,A4,CE6,E9,E8,KPR,A2,FIB) do { (CA) >>=1u;(E7B) >>=1u;(A5) >>=1u;(A4) >>=1u;(CE6) >>=1u;(E9) >>=1u;(E8) >>=1u;(KPR) >>=1u;(A2) >>=1u;(FIB) >>=1u;} while (0)
typedef struct{u32 err,a3,e7,e6;}s3_eval_t;_k s3_eval_t s3_eval_w11(u32 w11,u32 kpr,u32 a2,u32 fib){u32 a3=sub32(CA3_BASE,w11),e7=add32(a3,E7_BASE);u32 c6=sub32(C_E6_BASE,maj32_c(V86_CORE_A5,V86_CORE_A4,a3)),e6=add32(a2,c6);u32 err=o32(x32(add32(c6,ch32_c(V86_CORE_E9,V86_CORE_E8,e7)),kpr),x32(sub32(maj32_c(V86_CORE_A4,a3,a2),ch32_c(V86_CORE_E8,e7,e6)),fib));return(s3_eval_t){err,a3,e7,e6};}_l u1 stage3_check_y(void){STAT_INC(s3_kp_calls);u32 y=S3_y,kp=S3_kp,cw2=S2C_cw2,fib=S2C_fib,a0s=S2C_a0s,a1v=S2C_a1;u8 cv_tag=S2C_cv_tag,sid=S3_stream_id;u32 a2=sub32(y,cw2),kpr=sub32(C_KP_BASE,kp);u32 ca_sr=CA3_BASE,e7b_sr=E7_BASE,a5_sr=V86_CORE_A5,a4_sr=V86_CORE_A4,ce6_sr=C_E6_BASE;u32 e9_sr=V86_CORE_E9,e8_sr=V86_CORE_E8,kpr_sr=kpr,a2_sr=a2,fib_sr=fib;u8 br_a3=0u,cy_e7=0u,br_c6=0u,cy_kp=0u,cy_e6=0u,cy_fb=0u,bad=0u;S3_BIT8_BL(0xaau,ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr,br_a3,cy_e7,br_c6,cy_kp,cy_e6,cy_fb,bad);S3_ADV_SR(ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr);S3_BIT8_BL(0xccu,ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr,br_a3,cy_e7,br_c6,cy_kp,cy_e6,cy_fb,bad);S3_ADV_SR(ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr);S3_BIT8_BL(0xf0u,ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr,br_a3,cy_e7,br_c6,cy_kp,cy_e6,cy_fb,bad);S3_ADV_SR(ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr);S3_BIT8_BL(0x00u,ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr,br_a3,cy_e7,br_c6,cy_kp,cy_e6,cy_fb,bad);u8 surv4=n8(bad);if(!nz8_u1(surv4)){return 0u;}u1 is_26f=(u1)((sid>>2u)&1u);u1 is_1e=(u1)((sid>>1u)&1u);u1 is_odd=(u1)(sid&1u);u32 lo_a=o32(0x4180u,((u32)not1(is_26f)<<4u));u32 bit_sh=o32(((u32)not1(is_1e)<<16u),((u32)is_1e<<17u));u32 hi_base=o32(0x15c40000u,((u32)is_odd<<21u));u8 lm_mask=o8(1u,((u8)not1(is_1e)<<1u));while(nz8_u1(surv4)){_r(S3LANE,return 1u);STAT_INC(s3_lane_trips);u8 ln02=ctz8_u1(surv4);surv4=a8(surv4,sub8(surv4,1u));u8 lm_rem=lm_mask;u1 f_15=0u;while((u1)(lm_rem&1u)){u32 w_lo=o32(o32(lo_a,((u32)f_15<<15u)),(u32)ln02);_r(S3MASK,return 1u);STAT_INC(s3_mask_evals);if(!nz32_u1(a32(s3_eval_w11(w_lo,kpr,a2,fib).err,0xffffu))){u8 r_bs=3u;u1 f_bs=0u;while((u1)(r_bs&1u)){u32 w_bs=o32(o32(w_lo,hi_base),a32(bit_sh,b32(f_bs)));_r(S3MASK,return 1u);STAT_INC(s3_mask_evals);if(!nz32_u1(a32(s3_eval_w11(w_bs,kpr,a2,fib).err,0x7ffffu))){u8 r_19=3u;u1 f_19=0u;while((u1)(r_19&1u)){u32 w_19=o32(w_bs,((u32)f_19<<19u));_r(S3MASK,return 1u);STAT_INC(s3_mask_evals);if(!nz32_u1(a32(s3_eval_w11(w_19,kpr,a2,fib).err,0x3fffffu))){u8 r_k=0x0fu;u32 w_k=w_19;while((u1)(r_k&1u)){_r(S3MASK,return 1u);STAT_INC(s3_mask_evals);if(!nz32_u1(a32(s3_eval_w11(w_k,kpr,a2,fib).err,0x7fffffffu))){u8 r_31=3u;u1 f_31=0u;while((u1)(r_31&1u)){u32 w11=o32(w_k,((u32)f_31<<31u));_r(S3MASK,return 1u);STAT_INC(s3_mask_evals);s3_eval_t ev=s3_eval_w11(w11,kpr,a2,fib);if(!nz32_u1(ev.err)){if(not1(x1((u1)((ev.e6>>31u)&1u),(u1)((ev.e7>>31u)&1u)))){u8 rc=stage3_test_w11_post(w11,ev.a3,ev.e7,ev.e6,y,a2,fib,a0s,a1v,cv_tag);if(rc!=0u){return(u1)(rc&1u);}}}f_31=not1(f_31);r_31>>=1u;}}w_k=add32(w_k,0x00400000u);r_k>>=1u;}}f_19=not1(f_19);r_19>>=1u;}}f_bs=not1(f_bs);r_bs>>=1u;}}f_15=not1(f_15);lm_rem>>=1u;}}return 0u;}_k u32 scalar_reconstruct_y_v86(u16 a2_lo,u32 R_full,u1 u14,u32 C_w2){u16 u_lo=a16(add16(a2_lo,(u16)(C_w2&0x7ffu)),0x7ffu);u32 R=a32(R_full,0x3fffffu);u16 zf=add16(u_lo,(u16)(R&0x7ffu));u16 z_lo=a16(zf,0x7ffu);u1 c11=(u1)((zf>>11u)&1u);u1 u0=(u1)(u_lo&1u),u1b=(u1)((u_lo>>1u)&1u),u2=(u1)((u_lo>>2u)&1u),u3=(u1)((u_lo>>3u)&1u);u1 u4=(u1)((u_lo>>4u)&1u),u5=(u1)((u_lo>>5u)&1u),u6=(u1)((u_lo>>6u)&1u),u7=(u1)((u_lo>>7u)&1u);u1 u8v=(u1)((u_lo>>8u)&1u),u9=(u1)((u_lo>>9u)&1u),u10=(u1)((u_lo>>10u)&1u);u1 z0=(u1)(z_lo&1u),z1=(u1)((z_lo>>1u)&1u),z2=(u1)((z_lo>>2u)&1u),z3=(u1)((z_lo>>3u)&1u);u1 z4=(u1)((z_lo>>4u)&1u),z5=(u1)((z_lo>>5u)&1u),z6=(u1)((z_lo>>6u)&1u),z7=(u1)((z_lo>>7u)&1u);u1 z8=(u1)((z_lo>>8u)&1u),z9=(u1)((z_lo>>9u)&1u),z10=(u1)((z_lo>>10u)&1u);u1 u18=x1(x1(u3,u7),z0),u19=x1(x1(u4,u8v),z1),u20=x1(x1(u5,u9),z2),u21=x1(x1(u10,u6),z3);u1 u25=x1(x1(u10,z7),u14);u1 r18=(u1)((R>>18u)&1u),r19=(u1)((R>>19u)&1u),r20=(u1)((R>>20u)&1u),r21=(u1)((R>>21u)&1u);u1 c18=x1(x1(x1(u18,u21),x1(u4,u25)),r18);u1 p18=x1(r18,u18),c19=o1(a1(r18,u18),a1(p18,c18));u1 p19=x1(r19,u19),z19=x1(p19,c19),c20=o1(a1(r19,u19),a1(p19,c19));u1 p20=x1(r20,u20),z20=x1(p20,c20),c21=o1(a1(r20,u20),a1(p20,c20));u1 p21=x1(r21,u21),z21=x1(p21,c21);u1 u15=x1(x1(x1(u7,z4),x1(u5,z8)),z19);u1 u16v=x1(x1(x1(u8v,z5),x1(u6,z9)),z20);u1 u17=x1(x1(x1(u9,z6),x1(u7,z10)),z21);u1 r14=(u1)((R>>14u)&1u),r15=(u1)((R>>15u)&1u),r16=(u1)((R>>16u)&1u),r17=(u1)((R>>17u)&1u);u1 c14=x1(x1(x1(u0,u21),u17),x1(r14,u14));u1 p14=x1(r14,u14),c15=o1(a1(r14,u14),a1(p14,c14));u1 p15=x1(r15,u15),z15=x1(p15,c15),c16=o1(a1(r15,u15),a1(p15,c15));u1 p16=x1(r16,u16v),z16=x1(p16,c16),c17=o1(a1(r16,u16v),a1(p16,c16));u1 z17=x1(x1(r17,u17),c17);u1 u22=x1(x1(u1b,u18),z15),u23=x1(x1(u2,u19),z16),u24=x1(x1(u3,u20),z17);u1 u11=x1(x1(u22,u7),z4),u12=x1(x1(u23,u8v),z5),u13=x1(x1(u24,u9),z6);u1 r11=(u1)((R>>11u)&1u),r12=(u1)((R>>12u)&1u),r13=(u1)((R>>13u)&1u);u1 p11=x1(r11,u11),z11=x1(p11,c11),c12=o1(a1(r11,u11),a1(p11,c11));u1 p12=x1(r12,u12),z12=x1(p12,c12),c13=o1(a1(r12,u12),a1(p12,c12));u1 z13=x1(x1(r13,u13),c13);u1 u26=x1(x1(u22,u5),z19),u27=x1(x1(u23,u6),z20),u28=x1(x1(u24,u7),z21);u1 u29=x1(x1(u18,u14),z11),u30=x1(x1(u15,u19),z12),u31=x1(x1(u16v,u20),z13);return pack32_u1(u0,u1b,u2,u3,u4,u5,u6,u7,u8v,u9,u10,u11,u12,u13,u14,u15,u16v,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31);}_k u24_t select24(u1 s,u24_t a,u24_t b){return(u24_t){select16(s,a.lo,b.lo),select8(s,a.hi,b.hi)};}_k u48_t select48(u1 s,u48_t a,u48_t b){return(u48_t){select32(s,a.lo,b.lo),select16(s,a.hi,b.hi)};}_k u1 u48_nz(u48_t v){return nz32_u1(o32(v.lo,(u32)v.hi));}_k u48_t u48_join24(u24_t a,u24_t b){u32 lo=(u32)a.lo|((u32)a.hi<<16u)|(((u32)b.lo&0xffu)<<24u);u16 hi=(u16)((b.lo>>8u)|((u16)b.hi<<8u));return(u48_t){lo,hi};}_k u48_t u48_dup24(u24_t a){return u48_join24(a,a);}typedef struct{u24_t u0,u1,u2,u3,u4,cy5;u24_t z0,z1,z2,z3,z4,cz5;}h930_lo5_t;typedef struct{u48_t u0,u1,u2,u3,u4,u5,u6,u7,u8;u48_t z0,z1,z2,z3,z4,z5,z6,z7,z8;u48_t u9_0,z9_0,cy10_0,cy10_1,cz10_0,cz10_1;u48_t u18,u19,u20_0;u48_t u15_base,u16_base_0;u48_t c18_pre,u22_pre,u23_pre,u11_pre,u12_pre,u13_pre_0;u48_t t_s22,t_s23,t_s24,t_s25;}h930_uz_t;_k h930_lo5_t h930_s2_prep_lo5(u32 cw2,u32 R_lo5){const u24_t A0={0xaaaau,0xaau};const u24_t A1={0x0000u,0xffu};const u24_t A2={0x00ffu,0xffu};const u24_t A3={0xff00u,0xffu};const u24_t A4={0xccccu,0xccu};u24_t c0=u24_b((u1)(cw2&1u));u24_t u0=u24_x(A0,c0),cy=u24_a(A0,c0);u24_t ci,p,u1v,u2,u3,u4;
#define AU24(DST,AV,I) do { ci=u24_b((u1)((cw2>>(I))&1u));p=u24_x((AV),ci);(DST)=u24_x(p,cy);cy=u24_x(ci,u24_a(p,u24_x(ci,cy)));} while(0)
AU24(u1v,A1,1u);AU24(u2,A2,2u);AU24(u3,A3,3u);AU24(u4,A4,4u);
#undef AU24
u24_t r0=u24_b((u1)(R_lo5&1u));u24_t z0=u24_x(u0,r0),cz=u24_a(u0,r0);u24_t z1,z2,z3,z4;
#define AZ24(DST,UV,I) do { ci=u24_b((u1)((R_lo5>>(I))&1u));p=u24_x((UV),ci);(DST)=u24_x(p,cz);cz=u24_x(ci,u24_a(p,u24_x(ci,cz)));} while(0)
AZ24(z1,u1v,1u);AZ24(z2,u2,2u);AZ24(z3,u3,3u);AZ24(z4,u4,4u);
#undef AZ24
return(h930_lo5_t){u0,u1v,u2,u3,u4,cy,z0,z1,z2,z3,z4,cz};}_k h930_uz_t h930_s2_prep_hi6(h930_lo5_t lo,u32 cw2,u32 R_lo11,u1 is_26f){h930_uz_t uz;const u24_t AF={0xf0f0u,0xf0u};u24_t A5=((u24_t){o16(b16(is_26f),AF.lo),o8(b8(is_26f),AF.hi)});u24_t A6=((u24_t){o16(b16(not1(is_26f)),AF.lo),o8(b8(not1(is_26f)),AF.hi)});u24_t cy=lo.cy5,ci,p,u5,u6,u7;
#define AU24(DST,AV,I) do { ci=u24_b((u1)((cw2>>(I))&1u));p=u24_x((AV),ci);(DST)=u24_x(p,cy);cy=u24_x(ci,u24_a(p,u24_x(ci,cy)));} while(0)
AU24(u5,A5,5u);AU24(u6,A6,6u);
#undef AU24
u24_t c7=u24_b((u1)((cw2>>7u)&1u));u7=u24_x(cy,c7);cy=u24_a(cy,c7);u24_t c8=u24_b((u1)((cw2>>8u)&1u));u24_t u8_lo=u24_x(cy,c8),cy9_lo=u24_a(cy,c8);u24_t u8_hi=u24_n(u8_lo),cy9_hi=u24_o(cy,c8);u24_t cz=lo.cz5,z5,z6,z7;
#define AZ24(DST,UV,I) do { ci=u24_b((u1)((R_lo11>>(I))&1u));p=u24_x((UV),ci);(DST)=u24_x(p,cz);cz=u24_x(ci,u24_a(p,u24_x(ci,cz)));} while(0)
AZ24(z5,u5,5u);AZ24(z6,u6,6u);AZ24(z7,u7,7u);
#undef AZ24
uz.u0=u48_dup24(lo.u0);uz.u1=u48_dup24(lo.u1);uz.u2=u48_dup24(lo.u2);uz.u3=u48_dup24(lo.u3);uz.u4=u48_dup24(lo.u4);uz.u5=u48_dup24(u5);uz.u6=u48_dup24(u6);uz.u7=u48_dup24(u7);uz.z0=u48_dup24(lo.z0);uz.z1=u48_dup24(lo.z1);uz.z2=u48_dup24(lo.z2);uz.z3=u48_dup24(lo.z3);uz.z4=u48_dup24(lo.z4);uz.z5=u48_dup24(z5);uz.z6=u48_dup24(z6);uz.z7=u48_dup24(z7);uz.u8=u48_join24(u8_lo,u8_hi);u48_t cy9=u48_join24(cy9_lo,cy9_hi);u48_t cz8=u48_dup24(cz);u48_t r8=u48_b((u1)((R_lo11>>8u)&1u));u48_t p8=u48_x(uz.u8,r8);uz.z8=u48_x(p8,cz8);u48_t cz9=u48_x(r8,u48_a(p8,u48_x(r8,cz8)));u48_t c9=u48_b((u1)((cw2>>9u)&1u));uz.u9_0=u48_x(cy9,c9);uz.cy10_0=u48_a(cy9,c9);uz.cy10_1=u48_o(cy9,c9);u48_t r9=u48_b((u1)((R_lo11>>9u)&1u));u48_t p9_0=u48_x(uz.u9_0,r9);uz.z9_0=u48_x(p9_0,cz9);u48_t r9_x_cz9=u48_x(r9,cz9);uz.cz10_0=u48_x(r9,u48_a(p9_0,r9_x_cz9));uz.cz10_1=u48_x(uz.cz10_0,r9_x_cz9);uz.u18=u48_x(u48_x(uz.u3,uz.u7),uz.z0);uz.u19=u48_x(u48_x(uz.u4,uz.u8),uz.z1);uz.u20_0=u48_x(u48_x(uz.u5,uz.u9_0),uz.z2);uz.u11_pre=u48_x(uz.u7,uz.z4);uz.u12_pre=u48_x(uz.u8,uz.z5);uz.u15_base=u48_x(uz.u11_pre,u48_x(uz.u5,uz.z8));uz.u16_base_0=u48_x(uz.u12_pre,u48_x(uz.u6,uz.z9_0));uz.c18_pre=u48_x(u48_x(uz.u18,uz.u4),u48_x(uz.u6,u48_x(uz.z3,uz.z7)));uz.u22_pre=u48_x(uz.u1,uz.u18);uz.u23_pre=u48_x(uz.u2,uz.u19);uz.u13_pre_0=u48_x(uz.u9_0,uz.z6);uz.t_s22=u48_x(u48_x(u48_x(uz.u18,uz.u8),uz.z7),uz.u11_pre);uz.t_s23=u48_x(u48_x(u48_x(uz.u19,uz.u7),u48_x(uz.z4,uz.z8)),uz.u12_pre);uz.t_s24=u48_x(u48_x(uz.u16_base_0,uz.u20_0),uz.u6);uz.t_s25=u48_x(uz.u0,uz.u7);return uz;}typedef struct{u1 r11,r12,r13,r21;u1 rb1,rb3,rb4,rb5,rb6,rb7;u1 nr0,nr01,nr2,nr3,nr34,nr345,nr3456;}h930_rbit_t;_k h930_rbit_t h930_prep_rbits(u32 R_sel){u1 r11=(u1)((R_sel>>11u)&1u),r12=(u1)((R_sel>>12u)&1u),r13=(u1)((R_sel>>13u)&1u),r21=(u1)((R_sel>>21u)&1u);u1 rb0=(u1)((R_sel>>22u)&1u),rb1=(u1)((R_sel>>23u)&1u),rb2=(u1)((R_sel>>24u)&1u),rb3=(u1)((R_sel>>25u)&1u);u1 rb4=(u1)((R_sel>>26u)&1u),rb5=(u1)((R_sel>>27u)&1u),rb6=(u1)((R_sel>>28u)&1u),rb7=(u1)((R_sel>>29u)&1u);u1 nr0=not1(rb0),nr1=not1(rb1),nr2=not1(rb2),nr3=not1(rb3);u1 nr01=a1(nr0,nr1),nr34=a1(nr3,not1(rb4)),nr345=a1(nr34,not1(rb5)),nr3456=a1(nr345,not1(rb6));return(h930_rbit_t){r11,r12,r13,r21,rb1,rb3,rb4,rb5,rb6,rb7,nr0,nr01,nr2,nr3,nr34,nr345,nr3456};}_k h930_rbit_t select_rbit(u1 s,h930_rbit_t a,h930_rbit_t b){return(h930_rbit_t){select1(s,a.r11,b.r11),select1(s,a.r12,b.r12),select1(s,a.r13,b.r13),select1(s,a.r21,b.r21),select1(s,a.rb1,b.rb1),select1(s,a.rb3,b.rb3),select1(s,a.rb4,b.rb4),select1(s,a.rb5,b.rb5),select1(s,a.rb6,b.rb6),select1(s,a.rb7,b.rb7),select1(s,a.nr0,b.nr0),select1(s,a.nr01,b.nr01),select1(s,a.nr2,b.nr2),select1(s,a.nr3,b.nr3),select1(s,a.nr34,b.nr34),select1(s,a.nr345,b.nr345),select1(s,a.nr3456,b.nr3456)};}
#define U48_B0(V) ((u8)((V).lo))
#define U48_B1(V) ((u8)((V).lo >> 8u))
#define U48_B2(V) ((u8)((V).lo >> 16u))
#define U48_B3(V) ((u8)((V).lo >> 24u))
#define U48_B4(V) ((u8)((V).hi))
#define U48_B5(V) ((u8)((V).hi >> 8u))
#define FA1(S_V,U_V,C_IN,R_O,C_O) do { u1 _q=x1((S_V),(C_IN));(R_O)=x1(_q,(U_V));(C_O)=x1((U_V),a1(_q,x1((U_V),(C_IN))));} while(0)
#define _BT(X,K) ((u1)(((X)>>(K))&1u))
#define _Q0 u1 bad=o1(x1(R27,x1(rb_rb5,a1(rb_nr34,br3))),o1(x1(R28,x1(rb_rb6,a1(rb_nr345,br3))),x1(R29,x1(rb_rb7,a1(rb_nr3456,br3)))))
#define _Q1(K) u1 s25_0=x1(x1(_BT(bts25,K),b11),x1(b24,_BT(bz21_h0,K)))
#define _Q2 u1 br3=x1(rb_nr2,a1(x1(R24,rb_nr2),x1(br2,rb_nr2)))
#define _Q3(K) u1 b27=x1(x1(b23,_BT(bu6,K)),x1(_BT(bz20_0,K),b9))
#define _Q4 u1 brc13b=x1(r12_x_r13_b,a1(x1(r12_b,b12),rc12q))
#define _Q5 u1 rc12q=x1(r11_x_r12_b,a1(x1(r11_b,b11),rc11q))
#define _Q6(K) u1 s24=x1(x1(x1(_BT(bts24,K),z13v),b10v),b23)
#define _Q7 u1 c24=x1(b23,a1(x1(R23,b23),x1(b23,c23)))
#define _Q8 u1 bad26=x1(R26,x1(rb_rb4,a1(rb_nr3,br3)))
#define _Q9 u1 c23x=a1(x1(_c22q,b22),not1(_suq))
#define _Q10(K) u1 u30=x1(x1(b15,_BT(bu19,K)),z12v)
#define _Q11(K) u1 u28=x1(x1(b24,_BT(bu7,K)),bz21b)
#define _Q12 u1 c27=x1(b26,a1(q26,x1(b26,c26)))
#define _Q13(K) u1 s28=x1(x1(_BT(bu3,K),u14b),u31)
#define _Q14 u1 c26=x1(b25,a1(q25,x1(b25,c25)))
#define _Q15(K) u1 s27=x1(x1(_BT(bu2,K),b13),u30)
#define _Q16(K) u1 s26=x1(x1(_BT(bu1,K),b12),u29)
#define _Q17 u1 R23=x1(rb_rb1,a1(rb_nr0,R22))
#define _Q18(K) u1 b25_0=x1(b10v,_BT(bz7_p0,K))
#define _Q19 u1 R29=x1(x1(s29v,u29),c29)
#define _Q20(K) u1 s29v=x1(_BT(bu4,K),b15)
#define _Q21 FA1(s27,b27,c27,R27,c28)
#define _Q22 FA1(s28,u28,c28,R28,c29)
#define _Q23 FA1(s24,b24,c24,R24,c25)
#define _Q24(K) u1 _c22x=_BT(bc22_Xh,K)
#define _Q25(K) u1 _p21=_BT(bp21_h0,K)
#define _Q26 u1 br2=a1(rb_nr01,R22)
#define _Q27 u1 z13v=x1(b13,brc13b)
#define _Q28(K) u1 _u22x=_BT(bu22_X,K)
#define _Q29(K) u1 _su0=_BT(bsu22_0,K)
#define _Q30(K) u1 _rc21=_BT(brc21,K)
#define _Q31(K) u1 _dc11=_BT(bdc11,K)
#define _Q32 u1 z11v=x1(b11,rc11q)
#define _Q33 u1 z12v=x1(b12,rc12q)
#define _Q34 u1 R22=x1(_suq,_c22q)
#define _Q35 u1 c23=x1(c23x,b22)
#define _Q36 u1 q26=x1(s26,c26)
#define _Q37 u1 R27,c28,R28,c29
#define _Q38 u1 R26=x1(q26,b26)
#define _QBAD(K) if(!bad){_s2ym=(u8)(_s2ym|((u8)1u<<(K)));*s2y_any=1u;}
#define H930_FIN_BIT_000(K,A0B,A4B,AFB) do{ _o(F25_000,*abort_f=1u;return 0u);STAT_INC(fin25_hits);_Q24(K);_Q25(K);_Q30(K);_Q29(K);_Q31(K);_Q28(K);u1 _c22q=_c22x;u1 _suq=_su0;_Q34;u1 b22=_u22x;_Q9;_Q35;_Q17;u1 b23=_BT(bu23_X,K);u1 b24=_BT(bu24_Xh,K);_Q7;u1 b10v=_BT(bu10_0,K);u1 b11=_BT(bu11_X,K);u1 b12=_BT(bu12_X,K);u1 b13=_BT(bu13_Xh,K);u1 rc11q=_BT(brc11_0,K);_Q5;_Q4;_Q27;_Q6(K);_Q1(K);_Q18(K);u1 R24,c25;_Q23;_Q26;_Q2;u1 bad25=x1(x1(s25_0,b25_0),x1(c25,x1(br3,rb_rb3)));(void)_p21;(void)_rc21;(void)_dc11;if(!bad25){_o(B25_000,*abort_f=1u;return 0u);u1 bz21b=_BT(bz21_h0,K);u1 b25=b25_0;u1 q25=x1(s25_0,c25);_Q14;_Q32;u1 u29=x1(_BT(bu18_p0,K),z11v);u1 b26=x1(x1(b22,_BT(bu5,K)),_BT(bz19_p0,K));_Q16(K);_Q36;_Q38;_Q8;if(!bad26){ _o(F29_000,*abort_f=1u;return 0u);STAT_INC(fin29_hits);_Q12;u1 b15=_BT(bu15_p0,K);_Q33;_Q10(K);u1 u31=x1(x1(_BT(bu16_p0,K),x1(_BT(bu20_0,K),b9)),z13v);_Q3(K);_Q11(K);_Q15(K);_Q13(K);_Q20(K);_Q37;_Q21;_Q22;_Q19;_Q0;_QBAD(K)}}}while(0)
#define H930_FIN_BIT_001(K,A0B,A4B,AFB) do{ _o(F25_001,*abort_f=1u;return 0u);STAT_INC(fin25_hits);_Q24(K);_Q25(K);_Q30(K);_Q29(K);_Q31(K);_Q28(K);u1 _c22q=_c22x;u1 _suq=_su0;_Q34;u1 b22=_u22x;_Q9;_Q35;_Q17;u1 b23=_BT(bu23_X,K);u1 b24=_BT(bu24_Xh,K);_Q7;u1 b10v=_BT(bu10_0,K);u1 b11=_BT(bu11_X,K);u1 b12=_BT(bu12_X,K);u1 b13=_BT(bu13_Xh,K);u1 rc11q=_BT(brc11_0,K);_Q5;_Q4;_Q27;_Q6(K);_Q1(K);_Q18(K);u1 R24,c25;_Q23;_Q26;_Q2;u1 bad25=x1(x1(s25_0,b25_0),x1(c25,x1(br3,not1(rb_rb3))));(void)_p21;(void)_rc21;(void)_dc11;if(!bad25){_o(B25_001,*abort_f=1u;return 0u);u1 bz21b=_BT(bz21_h0,K);u1 b25=not1(b25_0);u1 q25=x1(s25_0,c25);u1 _p14_p18=_BT(bp18,K);_Q14;_Q32;u1 u29=x1(not1(_BT(bu18_p0,K)),z11v);u1 b26=x1(x1(b22,_BT(bu5,K)),x1(_BT(bz19_p0,K),_p14_p18));_Q16(K);_Q36;_Q38;_Q8;if(!bad26){ _o(F29_001,*abort_f=1u;return 0u);STAT_INC(fin29_hits);u1 _p14_P20=_BT(bP20,K);_Q12;u1 b15=x1(_BT(bu15_p0,K),_p14_p18);_Q33;_Q10(K);u1 u31=x1(x1(x1(_BT(bu16_p0,K),_p14_P20),x1(_BT(bu20_0,K),b9)),z13v);_Q3(K);_Q11(K);_Q15(K);_Q13(K);_Q20(K);_Q37;_Q21;_Q22;_Q19;_Q0;_QBAD(K)}}}while(0)
#define H930_FIN_BIT_010(K,A0B,A4B,AFB) do{ _o(F25_010,*abort_f=1u;return 0u);STAT_INC(fin25_hits);_Q24(K);_Q25(K);_Q30(K);_Q29(K);_Q31(K);_Q28(K);u1 _c22q=x1(_c22x,not1(_p21));u1 _suq=x1(_su0,not1(_dc11));_Q34;u1 b22=_u22x;_Q9;_Q35;_Q17;u1 b23=_BT(bu23_X,K);u1 b24=not1(_BT(bu24_Xh,K));_Q7;u1 b10v=not1(_BT(bu10_0,K));u1 b11=_BT(bu11_X,K);u1 b12=_BT(bu12_X,K);u1 b13=not1(_BT(bu13_Xh,K));u1 rc11q=x1(_BT(brc11_0,K),_dc11);_Q5;_Q4;_Q27;_Q6(K);_Q1(K);_Q18(K);u1 R24,c25;_Q23;_Q26;_Q2;u1 bad25=x1(x1(s25_0,b25_0),x1(c25,x1(br3,rb_rb3)));(void)_rc21;if(!bad25){_o(B25_010,*abort_f=1u;return 0u);u1 bz21b=_BT(bz21_h0,K);u1 b25=b25_0;u1 q25=x1(s25_0,c25);_Q14;_Q32;u1 u29=x1(_BT(bu18_p0,K),z11v);u1 b26=x1(x1(b22,_BT(bu5,K)),_BT(bz19_p0,K));_Q16(K);_Q36;_Q38;_Q8;if(!bad26){ _o(F29_010,*abort_f=1u;return 0u);STAT_INC(fin29_hits);_Q12;u1 b15=_BT(bu15_p0,K);_Q33;_Q10(K);u1 u31=x1(x1(_BT(bu16_p0,K),x1(_BT(bu20_0,K),b9)),z13v);_Q3(K);_Q11(K);_Q15(K);_Q13(K);_Q20(K);_Q37;_Q21;_Q22;_Q19;_Q0;_QBAD(K)}}}while(0)
#define H930_FIN_BIT_011(K,A0B,A4B,AFB) do{ _o(F25_011,*abort_f=1u;return 0u);STAT_INC(fin25_hits);_Q24(K);_Q25(K);_Q30(K);_Q29(K);_Q31(K);_Q28(K);u1 _c22q=x1(_c22x,not1(_p21));u1 _suq=x1(_su0,not1(_dc11));_Q34;u1 b22=_u22x;_Q9;_Q35;_Q17;u1 b23=_BT(bu23_X,K);u1 b24=not1(_BT(bu24_Xh,K));_Q7;u1 b10v=not1(_BT(bu10_0,K));u1 b11=_BT(bu11_X,K);u1 b12=_BT(bu12_X,K);u1 b13=not1(_BT(bu13_Xh,K));u1 rc11q=x1(_BT(brc11_0,K),_dc11);_Q5;_Q4;_Q27;_Q6(K);_Q1(K);_Q18(K);u1 R24,c25;_Q23;_Q26;_Q2;u1 bad25=x1(x1(s25_0,b25_0),x1(c25,x1(br3,not1(rb_rb3))));(void)_rc21;if(!bad25){_o(B25_011,*abort_f=1u;return 0u);u1 bz21b=_BT(bz21_h0,K);u1 b25=not1(b25_0);u1 q25=x1(s25_0,c25);u1 _p14_p18=_BT(bp18,K);_Q14;_Q32;u1 u29=x1(not1(_BT(bu18_p0,K)),z11v);u1 b26=x1(x1(b22,_BT(bu5,K)),x1(_BT(bz19_p0,K),_p14_p18));_Q16(K);_Q36;_Q38;_Q8;if(!bad26){ _o(F29_011,*abort_f=1u;return 0u);STAT_INC(fin29_hits);u1 _p14_P20=_BT(bP20,K);_Q12;u1 b15=x1(_BT(bu15_p0,K),_p14_p18);_Q33;_Q10(K);u1 u31=x1(x1(x1(_BT(bu16_p0,K),_p14_P20),x1(_BT(bu20_0,K),b9)),z13v);_Q3(K);_Q11(K);_Q15(K);_Q13(K);_Q20(K);_Q37;_Q21;_Q22;_Q19;_Q0;_QBAD(K)}}}while(0)
#define H930_FIN_BIT_100(K,A0B,A4B,AFB) do{ _o(F25_100,*abort_f=1u;return 0u);STAT_INC(fin25_hits);_Q24(K);_Q25(K);_Q30(K);_Q29(K);_Q31(K);_Q28(K);u1 _c22q=x1(_c22x,_rc21);u1 _suq=x1(_su0,not1(_dc11));_Q34;u1 b22=_u22x;_Q9;_Q35;_Q17;u1 b23=_BT(bu23_X,K);u1 b24=_BT(bu24_Xh,K);_Q7;u1 b10v=not1(_BT(bu10_0,K));u1 b11=_BT(bu11_X,K);u1 b12=_BT(bu12_X,K);u1 b13=_BT(bu13_Xh,K);u1 rc11q=x1(_BT(brc11_0,K),_dc11);_Q5;_Q4;_Q27;_Q6(K);_Q1(K);_Q18(K);u1 R24,c25;_Q23;_Q26;_Q2;u1 bad25=x1(x1(s25_0,b25_0),x1(c25,x1(br3,not1(rb_rb3))));(void)_p21;if(!bad25){_o(B25_100,*abort_f=1u;return 0u);u1 bz21b=not1(_BT(bz21_h0,K));u1 b25=b25_0;u1 q25=x1(not1(s25_0),c25);_Q14;_Q32;u1 u29=x1(_BT(bu18_p0,K),z11v);u1 b26=x1(x1(b22,_BT(bu5,K)),_BT(bz19_p0,K));_Q16(K);_Q36;_Q38;_Q8;if(!bad26){ _o(F29_100,*abort_f=1u;return 0u);STAT_INC(fin29_hits);_Q12;u1 b15=_BT(bu15_p0,K);_Q33;_Q10(K);u1 u31=x1(x1(_BT(bu16_p0,K),x1(_BT(bu20_0,K),b9)),z13v);_Q3(K);_Q11(K);_Q15(K);_Q13(K);_Q20(K);_Q37;_Q21;_Q22;_Q19;_Q0;_QBAD(K)}}}while(0)
#define H930_FIN_BIT_101(K,A0B,A4B,AFB) do{ _o(F25_101,*abort_f=1u;return 0u);STAT_INC(fin25_hits);u1 _p14_p15=_BT(bp15_s,K);u1 _p14_P17=_BT(bP17_s,K);u1 _t1324=_p14_P17;_Q24(K);_Q25(K);_Q30(K);_Q29(K);_Q31(K);_Q28(K);u1 _c22q=x1(_c22x,_rc21);u1 _suq=x1(_su0,not1(_dc11));_Q34;u1 b22=not1(_u22x);_Q9;_Q35;_Q17;u1 b23=x1(_BT(bu23_X,K),_p14_p15);u1 b24=x1(_BT(bu24_Xh,K),_t1324);_Q7;u1 b10v=not1(_BT(bu10_0,K));u1 b11=not1(_BT(bu11_X,K));u1 b12=x1(_BT(bu12_X,K),_p14_p15);u1 b13=x1(_BT(bu13_Xh,K),_t1324);u1 rc11q=x1(_BT(brc11_0,K),_dc11);_Q5;_Q4;_Q27;_Q6(K);_Q1(K);_Q18(K);u1 R24,c25;_Q23;_Q26;_Q2;u1 bad25=x1(x1(s25_0,b25_0),x1(c25,x1(br3,rb_rb3)));(void)_p21;if(!bad25){_o(B25_101,*abort_f=1u;return 0u);u1 bz21b=not1(_BT(bz21_h0,K));u1 b25=not1(b25_0);u1 q25=x1(not1(s25_0),c25);u1 _p14_p18=_BT(bp18,K);_Q14;_Q32;u1 u29=x1(not1(_BT(bu18_p0,K)),z11v);u1 b26=x1(x1(b22,_BT(bu5,K)),x1(_BT(bz19_p0,K),_p14_p18));_Q16(K);_Q36;_Q38;_Q8;if(!bad26){ _o(F29_101,*abort_f=1u;return 0u);STAT_INC(fin29_hits);u1 _p14_P20=_BT(bP20,K);_Q12;u1 b15=x1(_BT(bu15_p0,K),_p14_p18);_Q33;_Q10(K);u1 u31=x1(x1(x1(_BT(bu16_p0,K),_p14_P20),x1(_BT(bu20_0,K),b9)),z13v);_Q3(K);_Q11(K);_Q15(K);_Q13(K);_Q20(K);_Q37;_Q21;_Q22;_Q19;_Q0;_QBAD(K)}}}while(0)
#define H930_FIN_BIT_110(K,A0B,A4B,AFB) do{ _o(F25_110,*abort_f=1u;return 0u);STAT_INC(fin25_hits);_Q24(K);_Q25(K);_Q30(K);_Q29(K);_Q31(K);_Q28(K);u1 _c22q=x1(x1(_c22x,_rc21),_p21);u1 _suq=_su0;_Q34;u1 b22=_u22x;_Q9;_Q35;_Q17;u1 b23=_BT(bu23_X,K);u1 b24=not1(_BT(bu24_Xh,K));_Q7;u1 b10v=_BT(bu10_0,K);u1 b11=_BT(bu11_X,K);u1 b12=_BT(bu12_X,K);u1 b13=not1(_BT(bu13_Xh,K));u1 rc11q=_BT(brc11_0,K);_Q5;_Q4;_Q27;_Q6(K);_Q1(K);_Q18(K);u1 R24,c25;_Q23;_Q26;_Q2;u1 bad25=x1(x1(s25_0,b25_0),x1(c25,x1(br3,not1(rb_rb3))));(void)_dc11;if(!bad25){_o(B25_110,*abort_f=1u;return 0u);u1 bz21b=not1(_BT(bz21_h0,K));u1 b25=b25_0;u1 q25=x1(not1(s25_0),c25);_Q14;_Q32;u1 u29=x1(_BT(bu18_p0,K),z11v);u1 b26=x1(x1(b22,_BT(bu5,K)),_BT(bz19_p0,K));_Q16(K);_Q36;_Q38;_Q8;if(!bad26){ _o(F29_110,*abort_f=1u;return 0u);STAT_INC(fin29_hits);_Q12;u1 b15=_BT(bu15_p0,K);_Q33;_Q10(K);u1 u31=x1(x1(_BT(bu16_p0,K),x1(_BT(bu20_0,K),b9)),z13v);_Q3(K);_Q11(K);_Q15(K);_Q13(K);_Q20(K);_Q37;_Q21;_Q22;_Q19;_Q0;_QBAD(K)}}}while(0)
#define H930_FIN_BIT_111(K,A0B,A4B,AFB) do{ _o(F25_111,*abort_f=1u;return 0u);STAT_INC(fin25_hits);u1 _p14_p15=_BT(bp15_s,K);u1 _p14_P17=_BT(bP17_s,K);u1 _t1324=not1(_p14_P17);_Q24(K);_Q25(K);_Q30(K);_Q29(K);_Q31(K);_Q28(K);u1 _c22q=x1(x1(_c22x,_rc21),_p21);u1 _suq=_su0;_Q34;u1 b22=not1(_u22x);_Q9;_Q35;_Q17;u1 b23=x1(_BT(bu23_X,K),_p14_p15);u1 b24=x1(_BT(bu24_Xh,K),_t1324);_Q7;u1 b10v=_BT(bu10_0,K);u1 b11=not1(_BT(bu11_X,K));u1 b12=x1(_BT(bu12_X,K),_p14_p15);u1 b13=x1(_BT(bu13_Xh,K),_t1324);u1 rc11q=_BT(brc11_0,K);_Q5;_Q4;_Q27;_Q6(K);_Q1(K);_Q18(K);u1 R24,c25;_Q23;_Q26;_Q2;u1 bad25=x1(x1(s25_0,b25_0),x1(c25,x1(br3,rb_rb3)));(void)_dc11;if(!bad25){_o(B25_111,*abort_f=1u;return 0u);u1 bz21b=not1(_BT(bz21_h0,K));u1 b25=not1(b25_0);u1 q25=x1(not1(s25_0),c25);u1 _p14_p18=_BT(bp18,K);_Q14;_Q32;u1 u29=x1(not1(_BT(bu18_p0,K)),z11v);u1 b26=x1(x1(b22,_BT(bu5,K)),x1(_BT(bz19_p0,K),_p14_p18));_Q16(K);_Q36;_Q38;_Q8;if(!bad26){ _o(F29_111,*abort_f=1u;return 0u);STAT_INC(fin29_hits);u1 _p14_P20=_BT(bP20,K);_Q12;u1 b15=x1(_BT(bu15_p0,K),_p14_p18);_Q33;_Q10(K);u1 u31=x1(x1(x1(_BT(bu16_p0,K),_p14_P20),x1(_BT(bu20_0,K),b9)),z13v);_Q3(K);_Q11(K);_Q15(K);_Q13(K);_Q20(K);_Q37;_Q21;_Q22;_Q19;_Q0;_QBAD(K)}}}while(0)
#define DEF_FOB(T,QB) _k u8 fin_one_byte_##T( \
u8 b_sv,u8 bc22_Xh,u8 bp21_h0,u8 brc21,u8 bsu22_0,u8 bdc11,u8 brc11_0,\
u8 bu1,u8 bu2,u8 bu3,u8 bu4,u8 bu5,u8 bu6,u8 bu7,\
u8 bu10_0,u8 bu11_X,u8 bu12_X,u8 bu13_Xh,u8 bu15_p0,u8 bu16_p0,\
u8 bu18_p0,u8 bu19,u8 bu20_0,u8 bu22_X,u8 bu23_X,u8 bu24_Xh,\
u8 bz7_p0,u8 bz19_p0,u8 bz20_0,u8 bz21_h0,u8 bts24,u8 bts25,\
u8 bp18,u8 bP20,u8 bp15_s,u8 bP17_s,\
u1 r11_b,u1 r12_b,u1 r11_x_r12_b,u1 r12_x_r13_b,\
u1 rb_rb1,u1 rb_nr0,u1 rb_nr01,u1 rb_nr2,u1 rb_rb3,u1 rb_rb4,u1 rb_nr3,\
u1 rb_rb5,u1 rb_nr34,u1 rb_rb6,u1 rb_nr345,u1 rb_rb7,u1 rb_nr3456,\
u1 u14b,u1 b9,u1*s2y_any,u1*abort_f){\
(void)bp21_h0;(void)brc21;(void)bdc11;(void)bp18;(void)bP20;(void)bp15_s;(void)bP17_s;\
u8 _s2ym=0u;u1 b_0,b_1;\
b_0=(u1)(b_sv&1u);b_1=(u1)((b_sv>>1u)&1u);if(b_0){H930_FIN_BIT_##T(0u,0u,0u,0u);}if(b_1){H930_FIN_BIT_##T(1u,1u,0u,0u);}\
b_0=(u1)((b_sv>>2u)&1u);b_1=(u1)((b_sv>>3u)&1u);if(b_0){H930_FIN_BIT_##T(2u,0u,1u,0u);}if(b_1){H930_FIN_BIT_##T(3u,1u,1u,0u);}\
b_0=(u1)((b_sv>>4u)&1u);b_1=(u1)((b_sv>>5u)&1u);if(b_0){H930_FIN_BIT_##T(4u,0u,0u,1u);}if(b_1){H930_FIN_BIT_##T(5u,1u,0u,1u);}\
b_0=(u1)((b_sv>>6u)&1u);b_1=(u1)((b_sv>>7u)&1u);if(b_0){H930_FIN_BIT_##T(6u,0u,1u,1u);}if(b_1){H930_FIN_BIT_##T(7u,1u,1u,1u);}\
return _s2ym;}\
_k u1 h930_s2_fin_6b_##T(\
u48_t sv,u48_t c22_Xh,u48_t p21_h0,u48_t rc21,u48_t su22_0,u48_t dc11,u48_t rc11_0,\
u48_t u1v,u48_t u2,u48_t u3,u48_t u4,u48_t u5,u48_t u6,u48_t u7,\
u48_t u10_0,u48_t u11_X,u48_t u12_X,u48_t u13_Xh,u48_t u15_p0,u48_t u16_p0,\
u48_t u18_p0,u48_t u19,u48_t u20_0,u48_t u22_X,u48_t u23_X,u48_t u24_Xh,\
u48_t z7_p0,u48_t z19_p0,u48_t z20_0,u48_t z21_h0,u48_t ts24,u48_t ts25,\
u48_t p18,u48_t P20,u48_t p15_s,u48_t P17_s,\
u1 r11_b,u1 r12_b,u1 r11_x_r12_b,u1 r12_x_r13_b,h930_rbit_t rb,\
u32 R_sel,u8 sid,u1 u14b,u1 is_26f,u1 b9){\
u1 rb_rb1=rb.rb1,rb_nr0=rb.nr0,rb_nr01=rb.nr01,rb_nr2=rb.nr2,rb_rb3=rb.rb3,rb_rb4=rb.rb4,rb_nr3=rb.nr3,rb_rb5=rb.rb5,rb_nr34=rb.nr34,rb_rb6=rb.rb6,rb_nr345=rb.nr345,rb_rb7=rb.rb7,rb_nr3456=rb.nr3456;\
u8 _m0=0u,_m1=0u,_m2=0u,_m3=0u,_m4=0u,_m5=0u,rem=0x3fu;u1 _s2y_any=0u,_ab=0u;\
while((u1)(rem&1u)){u8 _mb=fin_one_byte_##T((u8)(sv.lo),(u8)(c22_Xh.lo),(u8)(p21_h0.lo),(u8)(rc21.lo),(u8)(su22_0.lo),(u8)(dc11.lo),(u8)(rc11_0.lo),(u8)(u1v.lo),(u8)(u2.lo),(u8)(u3.lo),(u8)(u4.lo),(u8)(u5.lo),(u8)(u6.lo),(u8)(u7.lo),(u8)(u10_0.lo),(u8)(u11_X.lo),(u8)(u12_X.lo),(u8)(u13_Xh.lo),(u8)(u15_p0.lo),(u8)(u16_p0.lo),(u8)(u18_p0.lo),(u8)(u19.lo),(u8)(u20_0.lo),(u8)(u22_X.lo),(u8)(u23_X.lo),(u8)(u24_Xh.lo),(u8)(z7_p0.lo),(u8)(z19_p0.lo),(u8)(z20_0.lo),(u8)(z21_h0.lo),(u8)(ts24.lo),(u8)(ts25.lo),(u8)(p18.lo),(u8)(P20.lo),(u8)(p15_s.lo),(u8)(P17_s.lo),r11_b,r12_b,r11_x_r12_b,r12_x_r13_b,rb_rb1,rb_nr0,rb_nr01,rb_nr2,rb_rb3,rb_rb4,rb_nr3,rb_rb5,rb_nr34,rb_rb6,rb_nr345,rb_rb7,rb_nr3456,u14b,b9,&_s2y_any,&_ab);\
_m0=_m1;_m1=_m2;_m2=_m3;_m3=_m4;_m4=_m5;_m5=_mb;\
sv=u48_shr8(sv);c22_Xh=u48_shr8(c22_Xh);p21_h0=u48_shr8(p21_h0);rc21=u48_shr8(rc21);su22_0=u48_shr8(su22_0);dc11=u48_shr8(dc11);rc11_0=u48_shr8(rc11_0);u1v=u48_shr8(u1v);u2=u48_shr8(u2);u3=u48_shr8(u3);u4=u48_shr8(u4);u5=u48_shr8(u5);u6=u48_shr8(u6);u7=u48_shr8(u7);u10_0=u48_shr8(u10_0);u11_X=u48_shr8(u11_X);u12_X=u48_shr8(u12_X);u13_Xh=u48_shr8(u13_Xh);u15_p0=u48_shr8(u15_p0);u16_p0=u48_shr8(u16_p0);u18_p0=u48_shr8(u18_p0);u19=u48_shr8(u19);u20_0=u48_shr8(u20_0);u22_X=u48_shr8(u22_X);u23_X=u48_shr8(u23_X);u24_Xh=u48_shr8(u24_Xh);z7_p0=u48_shr8(z7_p0);z19_p0=u48_shr8(z19_p0);z20_0=u48_shr8(z20_0);z21_h0=u48_shr8(z21_h0);ts24=u48_shr8(ts24);ts25=u48_shr8(ts25);p18=u48_shr8(p18);P20=u48_shr8(P20);p15_s=u48_shr8(p15_s);P17_s=u48_shr8(P17_s);\
rem>>=1u;}\
if(_ab){return 1u;}if(_s2y_any){u32 _a13s=0x3c5e2u;u8 _a8s=0x38u,r6=0x3fu;while((u1)(r6&1u)){u8 _sm=_m0;_m0=_m1;_m1=_m2;_m2=_m3;_m3=_m4;_m4=_m5;u8 a13=(u8)(_a13s&7u);u1 a8b=(u1)(_a8s&1u);_a13s>>=3u;_a8s>>=1u;while(nz8_u1(_sm)){u8 _ln=ctz8_u1(_sm);_sm=a8(_sm,sub8(_sm,1u));_o(S2Y,return 1u);STAT_INC(s2y_lanes);u1 _a0b=(u1)(_ln&1u),_a4b=(u1)((_ln>>1u)&1u),_afb=(u1)((_ln>>2u)&1u);u16 a2_lo=pack11_u1(_a0b,(u1)(a13&1u),(u1)((a13>>1u)&1u),(u1)((a13>>2u)&1u),_a4b,o1(is_26f,_afb),o1(not1(is_26f),_afb),0u,a8b,b9,(QB));u32 y=scalar_reconstruct_y_v86(a2_lo,R_sel,u14b,S2C_cw2);u32 s0y=s0_c(y);if(f10_ok(sub32(S2C_cn2_p_cw2,s0y))){_o(F10PRE,return 1u);STAT_INC(f10_pre_hits);u32 kp=sub32(S2C_cn2,sub32(s0y,y));if(a1(not1((u1)((kp>>30u)&1u)),not1(S2C_CUR_DONE))){if(CNT_S3_KP>=V86_CAP_S3_KP){STAT_INC(cap_aborts);return 1u;}CNT_S3_KP=add32(CNT_S3_KP,1u);S3_y=y;S3_kp=kp;S3_stream_id=sid;if(stage3_check_y()){return 1u;}if(S2C_CUR_DONE){return 0u;}}}}r6>>=1u;}}return 0u;}
DEF_FOB(000,0u)
DEF_FOB(001,0u)
DEF_FOB(010,1u)
DEF_FOB(011,1u)
DEF_FOB(100,1u)
DEF_FOB(101,1u)
DEF_FOB(110,0u)
DEF_FOB(111,0u)
typedef struct{h930_rbit_t rb_hi,rb_lo;u1 r14_b,r15_b,r11_b,r12_b,r11_x_r12_b,r12_x_r13_b;u48_t r10,r11,r12,r13,r15,r16,r21_h;u48_t r10_x_r11,r11_x_r12,r12_x_r13;u48_t r15x14,r14a15,nr0_h,nr0_l,rb1_hl,u6_z3,u3_u20_0,u14_p0,t23_u9_0;u48_t u18_u14_p0,z7_u14_p0;u48_t u10_0_b0,u10_0_b1,z10_b0,z10_b1,dc11_b0,dc11_b1;u48_t rc11_0_b0,rc11_0_b1,rc11_1_b0,rc11_1_b1;u48_t su22_0_b0,su22_0_b1,su22_1_b0,su22_1_b1;u48_t p21_h0_b0,p21_h0_b1,u0_u21_b0,u0_u21_b1;}h931_s2_pre_t;
_k h931_s2_pre_t h931_s2_prep_shared(h930_uz_t uz,u32 cw2,u32 R_hi,u32 R_lo){h931_s2_pre_t P;P.rb_hi=h930_prep_rbits(R_hi);P.rb_lo=h930_prep_rbits(R_lo);P.r14_b=(u1)((R_hi>>14u)&1u);P.r15_b=(u1)((R_hi>>15u)&1u);u1 r10_b=(u1)((R_hi>>10u)&1u),r11_b=P.rb_hi.r11,r12_b=P.rb_hi.r12,r13_b=P.rb_hi.r13;P.r11_b=r11_b;P.r12_b=r12_b;P.r11_x_r12_b=x1(r11_b,r12_b);P.r12_x_r13_b=x1(r12_b,r13_b);P.r10=u48_b(r10_b);P.r11=u48_b(r11_b);P.r12=u48_b(r12_b);P.r13=u48_b(r13_b);P.r15=u48_b(P.r15_b);P.r16=u48_b((u1)((R_hi>>16u)&1u));P.r21_h=u48_b(P.rb_hi.r21);P.r10_x_r11=u48_b(x1(r10_b,r11_b));P.r11_x_r12=u48_b(P.r11_x_r12_b);P.r12_x_r13=u48_b(P.r12_x_r13_b);u48_t c10=u48_b((u1)((cw2>>10u)&1u));P.r15x14=u48_b(x1(P.r15_b,P.r14_b));P.r14a15=u48_b(a1(P.r14_b,P.r15_b));P.nr0_h=u48_b(P.rb_hi.nr0);P.nr0_l=u48_b(P.rb_lo.nr0);P.rb1_hl=u48_b(x1(P.rb_hi.rb1,P.rb_lo.rb1));P.u6_z3=u48_x(uz.u6,uz.z3);P.u3_u20_0=u48_x(uz.u3,uz.u20_0);P.u14_p0=u48_b(P.r14_b);P.u18_u14_p0=u48_x(uz.u18,P.u14_p0);P.z7_u14_p0=u48_x(uz.z7,P.u14_p0);P.t23_u9_0=u48_x(u48_x(uz.t_s23,u48_b(P.rb_hi.rb1)),uz.u9_0);P.u10_0_b0=u48_x(uz.cy10_0,c10);P.u10_0_b1=u48_x(uz.cy10_1,c10);u48_t p10_b0=u48_x(P.u10_0_b0,P.r10),p10_b1=u48_x(P.u10_0_b1,P.r10);P.z10_b0=u48_x(p10_b0,uz.cz10_0);P.z10_b1=u48_x(p10_b1,uz.cz10_1);P.dc11_b0=u48_x(P.r10,uz.cz10_0);P.dc11_b1=u48_x(P.r10,uz.cz10_1);P.rc11_0_b0=u48_x(P.r10_x_r11,u48_a(p10_b0,P.dc11_b0));P.rc11_0_b1=u48_x(P.r10_x_r11,u48_a(p10_b1,P.dc11_b1));P.su22_0_b0=u48_x(uz.t_s22,u48_x(P.u10_0_b0,P.rc11_0_b0));P.su22_0_b1=u48_x(uz.t_s22,u48_x(P.u10_0_b1,P.rc11_0_b1));P.su22_1_b0=u48_x(u48_n(P.su22_0_b0),P.dc11_b0);P.su22_1_b1=u48_x(u48_n(P.su22_0_b1),P.dc11_b1);u48_t u21_0_b0=u48_x(P.u10_0_b0,P.u6_z3),u21_0_b1=u48_x(P.u10_0_b1,P.u6_z3);P.p21_h0_b0=u48_x(P.r21_h,u21_0_b0);P.p21_h0_b1=u48_x(P.r21_h,u21_0_b1);P.u0_u21_b0=u48_x(uz.u0,u21_0_b0);return P;}

#define _FC(T,SV,U13,U24,RB,RR,SS,IS) if(h930_s2_fin_6b_##T((SV),c22_Xh,p21_h0,rc21,su22_0,dc11,rc11_0,uz.u1,uz.u2,uz.u3,uz.u4,uz.u5,uz.u6,uz.u7,u10_0,u11_X,u12_X,(U13),u15_p0,u16_p0,P.u18_u14_p0,uz.u19,uz.u20_0,u22_X,u23_X,(U24),P.z7_u14_p0,z19_p0,z20_0,z21_h0,uz.t_s24,uz.t_s25,p18,P20,p15_s,P17_s,P.r11_b,P.r12_b,P.r11_x_r12_b,P.r12_x_r13_b,(RB),(RR),(SS),u14b,(IS),b9)){return 1u;}if(S2C_CUR_DONE){return 0u;}
#define _B23X0(S,SU,NS,C,P) u48_x((S),u48_a((NS),u48_x((C),(P))))
#define _B23X1(S,SU,NS,C,P) u48_x((S),u48_x((P),u48_a((SU),u48_n(u48_x((C),(P))))))
#define _B23Y0(S,SU,NS,C,P) u48_x((S),u48_a((NS),u48_n(u48_x((C),(P)))))
#define _B23Y1(S,SU,NS,C,P) u48_x((S),u48_x(u48_n((P)),u48_a((SU),u48_x((C),(P)))))
#define _SV(B18,B14,B23) u48_n(u48_o(u48_o((B18),(B14)),(B23)))
_k u1 h930_s2_eval_pair(h930_uz_t uz,u32 cw2,u32 R_hi,u32 R_lo,u8 sid_hi,u8 sid_lo,u1 is_26f){
h931_s2_pre_t P=h931_s2_prep_shared(uz,cw2,R_hi,R_lo);
u48_t r17=u48_b((u1)((R_hi>>17u)&1u)),r18=u48_b((u1)((R_hi>>18u)&1u));
u48_t r19=u48_b((u1)((R_hi>>19u)&1u)),r20=u48_b((u1)((R_hi>>20u)&1u));
u48_t p18=u48_x(r18,uz.u18);
u48_t c18_u0=u48_x(uz.c18_pre,r18);
u48_t c19_u0=u48_x(r18,u48_a(p18,uz.c18_pre));
u48_t p19=u48_x(r19,uz.u19);
u48_t z19_u0=u48_x(p19,c19_u0);
u48_t c20_u0=u48_x(r19,u48_a(p19,u48_x(r19,c19_u0)));
u48_t P20=u48_a(p18,p19);
u48_t p20_0=u48_x(r20,uz.u20_0);
u48_t z20_u0_0=u48_x(p20_0,c20_u0);
u48_t rc20=u48_x(r20,c20_u0);
u48_t c21_u0_b0=u48_x(r20,u48_a(p20_0,rc20));
u48_t c21_u0_b1=u48_x(c21_u0_b0,rc20);
u48_t rc21_u0_b0=u48_x(P.r21_h,c21_u0_b0),rc21_u0_b1=u48_x(P.r21_h,c21_u0_b1);
u48_t P21_b0=u48_a(P20,p20_0);
u48_t z21_h0_u0_b0=u48_x(P.p21_h0_b0,c21_u0_b0);
u48_t z21_h0_u0_b1=u48_x(P.p21_h0_b1,c21_u0_b1);
u48_t u17_h_u0_b0=u48_x(u48_x(uz.u13_pre_0,u48_x(uz.u7,P.z10_b0)),z21_h0_u0_b0);
u48_t u17_h_u0_b1=u48_x(u48_x(u48_n(uz.u13_pre_0),u48_x(uz.u7,P.z10_b1)),z21_h0_u0_b1);
u48_t u14_p18_p0=u48_a(p18,P.u14_p0),u14_P20_p0=u48_a(P20,P.u14_p0);
u48_t r17_x_c18_p0=u48_x(u48_b(x1((u1)((R_hi>>17u)&1u),P.r14_b)),c18_u0),r17_x_c18_p1=u48_n(r17_x_c18_p0);
u48_t z20_0_p0=u48_x(z20_u0_0,u14_P20_p0),z20_0_p1=u48_x(z20_0_p0,P20);
u48_t z19_p0=u48_x(z19_u0,u14_p18_p0),u15_p0=u48_x(uz.u15_base,z19_p0);
u48_t u16_p0=u48_x(uz.u16_base_0,z20_0_p0),p16_p0=u48_x(P.r16,u16_p0);
u48_t z15_p0=u48_x(u15_p0,P.r15x14);
u48_t c16_p0=u48_o(P.r14a15,u48_a(u15_p0,P.r15x14));
u48_t z16_p0=u48_x(p16_p0,c16_p0);
u48_t c17_p0=u48_x(P.r16,u48_a(p16_p0,u48_x(P.r16,c16_p0)));
u48_t r17_x_c17_p0=u48_x(r17,c17_p0);
u48_t u22_p0=u48_x(uz.u22_pre,z15_p0),u23_p0=u48_x(uz.u23_pre,z16_p0);
u48_t u11_p0=u48_x(u22_p0,uz.u11_pre),u12_p0=u48_x(u23_p0,uz.u12_pre);
u48_t p11_p0=u48_x(P.r11,u11_p0),p12_p0=u48_x(P.r12,u12_p0);
u48_t u15_p1=u48_x(u15_p0,p18);
u48_t p16_p1=u48_x(p16_p0,P20);
u48_t p15_s=u48_x(P.r15,u15_p1),P17_s=u48_a(p15_s,p16_p1);
  /* b9 OUTER (2x): 0-WE-mux,0-CFG,0-select b0/b1 rotating-register pairs + p14 hoist! */
u48_t cu17=u17_h_u0_b0,cu17_n=u17_h_u0_b1;
u48_t crc11=P.rc11_0_b0,crc11_n=P.rc11_0_b1;
u48_t cdc11=P.dc11_b0,cdc11_n=P.dc11_b1;
u48_t csu0=P.su22_0_b0,csu0_n=P.su22_0_b1;
u48_t csu1=P.su22_1_b0,csu1_n=P.su22_1_b1;
u48_t ct23=P.t23_u9_0,ct23_n=u48_n(P.t23_u9_0);
u48_t cu13p=uz.u13_pre_0,cu13p_n=u48_n(uz.u13_pre_0);
u48_t cu3=P.u3_u20_0,cu3_n=u48_n(P.u3_u20_0);
u48_t cu10=P.u10_0_b0,cu10_n=u48_x(P.u10_0_b0,uz.u9_0);
u48_t cp21h=P.p21_h0_b0,cp21h_n=P.p21_h0_b1;
u48_t cu0=P.u0_u21_b0,cu0_n=u48_x(P.u0_u21_b0,uz.u9_0);
u48_t cP21=P21_b0,cP21_n=u48_x(P21_b0,P20);
u48_t crc21u=rc21_u0_b0,crc21u_n=rc21_u0_b1;
u48_t cz21u=z21_h0_u0_b0,cz21u_n=z21_h0_u0_b1;
u8 b9_rem=3u;u1 b9=0u;
while((u1)(b9_rem&1u)){
u48_t t23_u9=ct23,u13p=cu13p,u3_u20=cu3,u10_0=cu10,p21_h0=cp21h,u0_u21=cu0,P21=cP21,rc21_u0=crc21u,z21_h0_u0=cz21u;
u48_t u17_h_u0=cu17,rc11_0=crc11,dc11=cdc11,su22_0=csu0,su22_1=csu1;
ct23=ct23_n;cu13p=cu13p_n;cu3=cu3_n;cu10=cu10_n;cp21h=cp21h_n;cu0=cu0_n;cP21=cP21_n;crc21u=crc21u_n;cz21u=cz21u_n;
cu17=cu17_n;crc11=crc11_n;cdc11=cdc11_n;csu0=csu0_n;csu1=csu1_n;
u48_t nsu22_0=u48_n(su22_0),nsu22_1=u48_n(su22_1);
u48_t p11_rc11_p0=u48_x(P.r11_x_r12,u48_a(p11_p0,rc11_0));
u48_t dc12_p0=u48_a(p11_p0,dc11);
u48_t rc13_p0_0=u48_x(P.r12_x_r13,u48_a(p12_p0,p11_rc11_p0));
u48_t rc13_p0_1=u48_x(rc13_p0_0,u48_a(p12_p0,dc12_p0));
u48_t u14P21_a=u48_a(P21,P.u14_p0);
u48_t z20_a=z20_0_p0,z20_b=z20_0_p1,r17c18_a=r17_x_c18_p0,r17c18_b=r17_x_c18_p1;
u48_t rc21_a=u48_x(rc21_u0,u14P21_a),rc21_b=u48_x(rc21_a,P21);
u48_t z21_a=u48_x(z21_h0_u0,u14P21_a),z21_b=u48_x(z21_a,P21);
u48_t u17_a=u48_x(u17_h_u0,u14P21_a),u17_b=u48_x(u17_a,P21);
u48_t p17_a=u48_x(r17,u17_a),p17_b=u48_x(p17_a,P21);
u48_t c14_a=u48_x(u0_u21,u17_a),c14_b=u48_n(u48_x(c14_a,P21));
u48_t r13c_a=u48_x(P.r13,c14_a),r13c_b=u48_n(u48_x(r13c_a,P21));
u8 p14_rem=3u;u1 p14_b=0u;
while((u1)(p14_rem&1u)){
u1 u14b=x1(P.r14_b,p14_b);
u48_t z20_0=z20_a,r17_x_c18=r17c18_a,rc21=rc21_a,z21_h0=z21_a,p17_h=p17_a,c14_X=c14_a,r13_x_c14X=r13c_a;
z20_a=z20_b;r17c18_a=r17c18_b;rc21_a=rc21_b;z21_a=z21_b;u17_a=u17_b;p17_a=p17_b;c14_a=c14_b;r13c_a=r13c_b;
u48_t r13_x_c14Y=u48_n(r13_x_c14X);
u48_t c22_Xh=u48_x(P.r21_h,u48_a(p21_h0,rc21));
u48_t c22_Yh=u48_x(c22_Xh,rc21);
u48_t c22_Xl=u48_x(c22_Xh,u48_n(p21_h0));
u48_t c22_Yl=u48_x(c22_Yh,p21_h0);
u48_t u22_X,u23_X,u11_X,u12_X,u24_Xh,u13_Xh,_b18Xh,_b18Xl,_b18Yh,_b18Yl,_b14Xh,_b14Xl,_b14Yh,_b14Yl,_sXh,_sXl,_sYh,_sYl;
if(!p14_b){
u22_X=u22_p0;u23_X=u23_p0;u11_X=u11_p0;u12_X=u12_p0;
u48_t z17_Xh=u48_x(p17_h,c17_p0);
u24_Xh=u48_x(u3_u20,z17_Xh);u13_Xh=u48_x(u24_Xh,u13p);
u48_t bd18_Xh=u48_x(r17_x_c18,u48_a(p17_h,r17_x_c17_p0));
u48_t bd18_Xl=u48_x(bd18_Xh,r17_x_c17_p0);
u48_t p13_Xh=u48_x(P.r13,u13_Xh);
u48_t bd14_Xh=u48_x(r13_x_c14X,u48_a(p13_Xh,rc13_p0_0));
u48_t bd14_Xl=u48_x(r13_x_c14X,u48_a(u48_n(p13_Xh),rc13_p0_1));
u48_t bd14_Yh=u48_n(u48_x(bd14_Xl,rc13_p0_1));
u48_t bd14_Yl=u48_n(u48_x(bd14_Xh,rc13_p0_0));
u48_t s23u_0=u48_x(t23_u9,p11_rc11_p0);u48_t s23u_1=u48_x(s23u_0,dc12_p0);
_b18Xh=bd18_Xh;_b18Xl=bd18_Xl;_b18Yh=bd18_Xh;_b18Yl=bd18_Xl;_b14Xh=bd14_Xh;_b14Xl=bd14_Xl;_b14Yh=bd14_Yh;_b14Yl=bd14_Yl;_sXh=s23u_0;_sXl=u48_x(s23u_1,P.rb1_hl);_sYh=s23u_1;_sYl=u48_x(s23u_0,P.rb1_hl);
}else{
u48_t z15_X=u48_x(p15_s,c14_X);
u48_t c16_X=u48_x(P.r15,u48_a(p15_s,u48_x(P.r15,c14_X)));
u48_t z16_X=u48_x(p16_p1,c16_X);
u48_t c17_X=u48_x(P.r16,u48_a(p16_p1,u48_x(P.r16,c16_X)));
u22_X=u48_x(uz.u22_pre,z15_X);u23_X=u48_x(uz.u23_pre,z16_X);
u11_X=u48_x(u22_X,uz.u11_pre);u12_X=u48_x(u23_X,uz.u12_pre);
u48_t p11_X=u48_x(P.r11,u11_X);
u48_t p12_X=u48_x(P.r12,u12_X),p12_Y=u48_x(p12_X,p15_s);
u48_t rc12_X0=u48_x(P.r11_x_r12,u48_a(p11_X,rc11_0));
u48_t dc12_X=u48_a(p11_X,dc11);
u48_t rc12_Y0=u48_x(rc12_X0,rc11_0);u48_t dc12_Y=u48_x(dc11,dc12_X);
u48_t rc13_X0=u48_x(P.r12_x_r13,u48_a(p12_X,rc12_X0));
u48_t rc13_X1=u48_x(rc13_X0,u48_a(p12_X,dc12_X));
u48_t rc13_Y0=u48_x(P.r12_x_r13,u48_a(p12_Y,rc12_Y0));
u48_t rc13_Y1=u48_x(rc13_Y0,u48_a(p12_Y,dc12_Y));
u48_t z17_Xh=u48_x(p17_h,c17_X);
u24_Xh=u48_x(u3_u20,z17_Xh);u13_Xh=u48_x(u24_Xh,u13p);
u48_t r17_x_c17X=u48_x(r17,c17_X),r17_x_c17Y=u48_x(r17_x_c17X,P17_s);
u48_t bd18_Xh=u48_x(r17_x_c18,u48_a(p17_h,r17_x_c17X));
u48_t bd18_Xl=u48_x(bd18_Xh,r17_x_c17X);
u48_t bd18_Yh=u48_x(r17_x_c18,u48_a(p17_h,r17_x_c17Y));
u48_t bd18_Yl=u48_x(bd18_Yh,r17_x_c17Y);
u48_t p13_Xh=u48_x(P.r13,u13_Xh),p13_Yh=u48_x(p13_Xh,P17_s);
u48_t bd14_Xh=u48_x(r13_x_c14X,u48_a(p13_Xh,rc13_X0));
u48_t bd14_Xl=u48_x(r13_x_c14X,u48_a(u48_n(p13_Xh),rc13_X1));
u48_t bd14_Yh=u48_x(r13_x_c14Y,u48_a(p13_Yh,rc13_Y1));
u48_t bd14_Yl=u48_x(r13_x_c14Y,u48_a(u48_n(p13_Yh),rc13_Y0));
u48_t s23u_X0=u48_x(t23_u9,rc12_X0);u48_t s23u_X1=u48_x(s23u_X0,dc12_X);
u48_t s23u_Y0=u48_x(s23u_X0,rc11_0);u48_t s23u_Y1=u48_x(s23u_Y0,dc12_Y);
_b18Xh=bd18_Xh;_b18Xl=bd18_Xl;_b18Yh=bd18_Yh;_b18Yl=bd18_Yl;_b14Xh=bd14_Xh;_b14Xl=bd14_Xl;_b14Yh=bd14_Yh;_b14Yl=bd14_Yl;_sXh=s23u_X0;_sXl=u48_x(s23u_X1,P.rb1_hl);_sYh=s23u_Y1;_sYl=u48_x(s23u_Y0,P.rb1_hl);
}
if(!p14_b){
if(!P.rb_hi.nr0){_FC(000,_SV(_b18Xh,_b14Xh,_B23X0(_sXh,su22_0,nsu22_0,c22_Xh,u22_X)),u13_Xh,u24_Xh,P.rb_hi,R_hi,sid_hi,is_26f)_FC(100,_SV(_b18Yh,_b14Yh,_B23X0(_sYh,su22_1,nsu22_1,c22_Yh,u22_X)),u13_Xh,u24_Xh,P.rb_hi,R_hi,sid_hi,is_26f)}else{_FC(000,_SV(_b18Xh,_b14Xh,_B23X1(_sXh,su22_0,nsu22_0,c22_Xh,u22_X)),u13_Xh,u24_Xh,P.rb_hi,R_hi,sid_hi,is_26f)_FC(100,_SV(_b18Yh,_b14Yh,_B23X1(_sYh,su22_1,nsu22_1,c22_Yh,u22_X)),u13_Xh,u24_Xh,P.rb_hi,R_hi,sid_hi,is_26f)}
if(!P.rb_lo.nr0){_FC(010,_SV(_b18Xl,_b14Xl,_B23X0(_sXl,su22_1,nsu22_1,c22_Xl,u22_X)),u13_Xh,u24_Xh,P.rb_lo,R_lo,sid_lo,is_26f)_FC(110,_SV(_b18Yl,_b14Yl,_B23X0(_sYl,su22_0,nsu22_0,c22_Yl,u22_X)),u13_Xh,u24_Xh,P.rb_lo,R_lo,sid_lo,is_26f)}else{_FC(010,_SV(_b18Xl,_b14Xl,_B23X1(_sXl,su22_1,nsu22_1,c22_Xl,u22_X)),u13_Xh,u24_Xh,P.rb_lo,R_lo,sid_lo,is_26f)_FC(110,_SV(_b18Yl,_b14Yl,_B23X1(_sYl,su22_0,nsu22_0,c22_Yl,u22_X)),u13_Xh,u24_Xh,P.rb_lo,R_lo,sid_lo,is_26f)}
}else{
if(!P.rb_hi.nr0){_FC(001,_SV(_b18Xh,_b14Xh,_B23X0(_sXh,su22_0,nsu22_0,c22_Xh,u22_X)),u13_Xh,u24_Xh,P.rb_hi,R_hi,sid_hi,is_26f)_FC(101,_SV(_b18Yh,_b14Yh,_B23Y0(_sYh,su22_1,nsu22_1,c22_Yh,u22_X)),u13_Xh,u24_Xh,P.rb_hi,R_hi,sid_hi,is_26f)}else{_FC(001,_SV(_b18Xh,_b14Xh,_B23X1(_sXh,su22_0,nsu22_0,c22_Xh,u22_X)),u13_Xh,u24_Xh,P.rb_hi,R_hi,sid_hi,is_26f)_FC(101,_SV(_b18Yh,_b14Yh,_B23Y1(_sYh,su22_1,nsu22_1,c22_Yh,u22_X)),u13_Xh,u24_Xh,P.rb_hi,R_hi,sid_hi,is_26f)}
if(!P.rb_lo.nr0){_FC(011,_SV(_b18Xl,_b14Xl,_B23X0(_sXl,su22_1,nsu22_1,c22_Xl,u22_X)),u13_Xh,u24_Xh,P.rb_lo,R_lo,sid_lo,is_26f)_FC(111,_SV(_b18Yl,_b14Yl,_B23Y0(_sYl,su22_0,nsu22_0,c22_Yl,u22_X)),u13_Xh,u24_Xh,P.rb_lo,R_lo,sid_lo,is_26f)}else{_FC(011,_SV(_b18Xl,_b14Xl,_B23X1(_sXl,su22_1,nsu22_1,c22_Xl,u22_X)),u13_Xh,u24_Xh,P.rb_lo,R_lo,sid_lo,is_26f)_FC(111,_SV(_b18Yl,_b14Yl,_B23Y1(_sYl,su22_0,nsu22_0,c22_Yl,u22_X)),u13_Xh,u24_Xh,P.rb_lo,R_lo,sid_lo,is_26f)}
}
p14_b=not1(p14_b);p14_rem>>=1u;
}
b9=not1(b9);b9_rem>>=1u;
}
return 0u;
}
_l u1 h930_s2_eval_28f_r17(h930_uz_t uz,u32 cw2,u32 R0,u32 R1,u32 R2,u32 R3){
h931_s2_pre_t P=h931_s2_prep_shared(uz,cw2,R0,R1);
u48_t r18=u48_b((u1)((R0>>18u)&1u)),r19=u48_b((u1)((R0>>19u)&1u)),r20=u48_b((u1)((R0>>20u)&1u));
u48_t p18=u48_x(r18,uz.u18);
u48_t c18_u0=u48_x(uz.c18_pre,r18);
u48_t c19_u0=u48_x(r18,u48_a(p18,uz.c18_pre));
u48_t p19=u48_x(r19,uz.u19);
u48_t z19_u0=u48_x(p19,c19_u0);
u48_t c20_u0=u48_x(r19,u48_a(p19,u48_x(r19,c19_u0)));
u48_t P20=u48_a(p18,p19);
u48_t p20_0=u48_x(r20,uz.u20_0);
u48_t z20_u0_0=u48_x(p20_0,c20_u0);
u48_t rc20=u48_x(r20,c20_u0);
u48_t c21_u0_b0=u48_x(r20,u48_a(p20_0,rc20));
u48_t c21_u0_b1=u48_x(c21_u0_b0,rc20);
u48_t rc21_u0_b0=u48_x(P.r21_h,c21_u0_b0),rc21_u0_b1=u48_x(P.r21_h,c21_u0_b1);
u48_t P21_b0=u48_a(P20,p20_0);
u48_t z21_h0_u0_b0=u48_x(P.p21_h0_b0,c21_u0_b0);
u48_t z21_h0_u0_b1=u48_x(P.p21_h0_b1,c21_u0_b1);
u48_t u17_h_u0_b0=u48_x(u48_x(uz.u13_pre_0,u48_x(uz.u7,P.z10_b0)),z21_h0_u0_b0);
u48_t u17_h_u0_b1=u48_x(u48_x(u48_n(uz.u13_pre_0),u48_x(uz.u7,P.z10_b1)),z21_h0_u0_b1);
u48_t u14_p18_p0=u48_a(p18,P.u14_p0),u14_P20_p0=u48_a(P20,P.u14_p0);
u48_t c18_p0=u48_x(c18_u0,P.u14_p0),c18_p1=u48_n(c18_p0);
u48_t z20_0_p0=u48_x(z20_u0_0,u14_P20_p0),z20_0_p1=u48_x(z20_0_p0,P20);
u48_t z19_p0=u48_x(z19_u0,u14_p18_p0),u15_p0=u48_x(uz.u15_base,z19_p0);
u48_t u16_p0=u48_x(uz.u16_base_0,z20_0_p0),p16_p0=u48_x(P.r16,u16_p0);
u48_t z15_p0=u48_x(u15_p0,P.r15x14);
u48_t c16_p0=u48_o(P.r14a15,u48_a(u15_p0,P.r15x14));
u48_t z16_p0=u48_x(p16_p0,c16_p0);
u48_t c17_p0=u48_x(P.r16,u48_a(p16_p0,u48_x(P.r16,c16_p0)));
u48_t u22_p0=u48_x(uz.u22_pre,z15_p0),u23_p0=u48_x(uz.u23_pre,z16_p0);
u48_t u11_p0=u48_x(u22_p0,uz.u11_pre),u12_p0=u48_x(u23_p0,uz.u12_pre);
u48_t p11_p0=u48_x(P.r11,u11_p0),p12_p0=u48_x(P.r12,u12_p0);
u48_t u15_p1=u48_x(u15_p0,p18);
u48_t p16_p1=u48_x(p16_p0,P20);
u48_t p15_s=u48_x(P.r15,u15_p1),P17_s=u48_a(p15_s,p16_p1);
u48_t cu17=u17_h_u0_b0,cu17_n=u17_h_u0_b1;
u48_t crc11=P.rc11_0_b0,crc11_n=P.rc11_0_b1;
u48_t cdc11=P.dc11_b0,cdc11_n=P.dc11_b1;
u48_t csu0=P.su22_0_b0,csu0_n=P.su22_0_b1;
u48_t csu1=P.su22_1_b0,csu1_n=P.su22_1_b1;
u48_t ct23=P.t23_u9_0,ct23_n=u48_n(P.t23_u9_0);
u48_t cu13p=uz.u13_pre_0,cu13p_n=u48_n(uz.u13_pre_0);
u48_t cu3=P.u3_u20_0,cu3_n=u48_n(P.u3_u20_0);
u48_t cu10=P.u10_0_b0,cu10_n=u48_x(P.u10_0_b0,uz.u9_0);
u48_t cp21h=P.p21_h0_b0,cp21h_n=P.p21_h0_b1;
u48_t cu0=P.u0_u21_b0,cu0_n=u48_x(P.u0_u21_b0,uz.u9_0);
u48_t cP21=P21_b0,cP21_n=u48_x(P21_b0,P20);
u48_t crc21u=rc21_u0_b0,crc21u_n=rc21_u0_b1;
u48_t cz21u=z21_h0_u0_b0,cz21u_n=z21_h0_u0_b1;
u8 b9_rem=3u;u1 b9=0u;
while((u1)(b9_rem&1u)){
u48_t t23_u9=ct23,u13p=cu13p,u3_u20=cu3,u10_0=cu10,p21_h0=cp21h,u0_u21=cu0,P21=cP21,rc21_u0=crc21u,z21_h0_u0=cz21u;
u48_t u17_h_u0=cu17,rc11_0=crc11,dc11=cdc11,su22_0=csu0,su22_1=csu1;
ct23=ct23_n;cu13p=cu13p_n;cu3=cu3_n;cu10=cu10_n;cp21h=cp21h_n;cu0=cu0_n;cP21=cP21_n;crc21u=crc21u_n;cz21u=cz21u_n;
cu17=cu17_n;crc11=crc11_n;cdc11=cdc11_n;csu0=csu0_n;csu1=csu1_n;
u48_t nsu22_0=u48_n(su22_0),nsu22_1=u48_n(su22_1);
u48_t p11_rc11_p0=u48_x(P.r11_x_r12,u48_a(p11_p0,rc11_0));
u48_t dc12_p0=u48_a(p11_p0,dc11);
u48_t rc13_p0_0=u48_x(P.r12_x_r13,u48_a(p12_p0,p11_rc11_p0));
u48_t rc13_p0_1=u48_x(rc13_p0_0,u48_a(p12_p0,dc12_p0));
u48_t u14P21_a=u48_a(P21,P.u14_p0);
u48_t c18_a=c18_p0,c18_b=c18_p1,z20_a=z20_0_p0,z20_b=z20_0_p1;
u48_t rc21_a=u48_x(rc21_u0,u14P21_a),rc21_b=u48_x(rc21_a,P21);
u48_t z21_a=u48_x(z21_h0_u0,u14P21_a),z21_b=u48_x(z21_a,P21);
u48_t u17_a=u48_x(u17_h_u0,u14P21_a),u17_b=u48_x(u17_a,P21);
u48_t c14_a=u48_x(u0_u21,u17_a),c14_b=u48_n(u48_x(c14_a,P21));
u48_t r13c_a=u48_x(P.r13,c14_a),r13c_b=u48_n(u48_x(r13c_a,P21));
u8 p14_rem=3u;u1 p14_b=0u;
while((u1)(p14_rem&1u)){
u1 u14b=x1(P.r14_b,p14_b);
u48_t c18=c18_a,z20_0=z20_a,rc21=rc21_a,z21_h0=z21_a,u17_h=u17_a,c14_X=c14_a,r13_x_c14X=r13c_a;
c18_a=c18_b;z20_a=z20_b;rc21_a=rc21_b;z21_a=z21_b;u17_a=u17_b;c14_a=c14_b;r13c_a=r13c_b;
u48_t r13_x_c14Y=u48_n(r13_x_c14X);
u48_t c22_Xh=u48_x(P.r21_h,u48_a(p21_h0,rc21));
u48_t c22_Yh=u48_x(c22_Xh,rc21);
u48_t c22_Xl=u48_x(c22_Xh,u48_n(p21_h0));
u48_t c22_Yl=u48_x(c22_Yh,p21_h0);
u48_t u22_X,u23_X,u11_X,u12_X,u24_Xh,u13_Xh,sv_Xh,sv_Xl,sv_Yh,sv_Yl,sv_Xh_p,sv_Xl_p,sv_Yh_p,sv_Yl_p;
if(!p14_b){
u22_X=u22_p0;u23_X=u23_p0;u11_X=u11_p0;u12_X=u12_p0;
u48_t z17_Xh=u48_x(u17_h,c17_p0);
u24_Xh=u48_x(u3_u20,z17_Xh);u13_Xh=u48_x(u24_Xh,u13p);
u48_t bd18_Xh=u48_x(c18,u48_a(u17_h,c17_p0));
u48_t bd18_Xl=u48_x(bd18_Xh,c17_p0);
u48_t bd18_Xh_p=u48_x(bd18_Xl,u17_h);
u48_t bd18_Xl_p=u48_n(u48_x(bd18_Xh,u17_h));
u48_t p13_Xh=u48_x(P.r13,u13_Xh);
u48_t bd14_Xh=u48_x(r13_x_c14X,u48_a(p13_Xh,rc13_p0_0));
u48_t bd14_Xl=u48_x(r13_x_c14X,u48_a(u48_n(p13_Xh),rc13_p0_1));
u48_t bd14_Yh=u48_n(u48_x(bd14_Xl,rc13_p0_1));
u48_t bd14_Yl=u48_n(u48_x(bd14_Xh,rc13_p0_0));
u48_t bd14_Xh_p=u48_x(bd14_Xh,rc13_p0_0);
u48_t bd14_Xl_p=u48_x(bd14_Xl,rc13_p0_1);
u48_t bd14_Yh_p=u48_x(bd14_Yh,rc13_p0_1);
u48_t bd14_Yl_p=u48_x(bd14_Yl,rc13_p0_0);
u48_t s23u_0=u48_x(t23_u9,p11_rc11_p0);u48_t s23u_1=u48_x(s23u_0,dc12_p0);
u48_t R22_Xh=u48_x(su22_0,c22_Xh);u48_t c23x_Xh=u48_a(u48_x(c22_Xh,u22_p0),nsu22_0);
u48_t bd23_Xh=u48_x(u48_x(s23u_0,c23x_Xh),u48_a(P.nr0_h,R22_Xh));
u48_t R22_Xl=u48_x(su22_1,c22_Xl);u48_t c23x_Xl=u48_a(u48_x(c22_Xl,u22_p0),nsu22_1);
u48_t bd23_Xl=u48_x(u48_x(u48_x(s23u_1,P.rb1_hl),c23x_Xl),u48_a(P.nr0_l,R22_Xl));
u48_t R22_Yh=u48_x(su22_1,c22_Yh);u48_t c23x_Yh=u48_a(u48_x(c22_Yh,u22_p0),nsu22_1);
u48_t bd23_Yh=u48_x(u48_x(s23u_1,c23x_Yh),u48_a(P.nr0_h,R22_Yh));
u48_t R22_Yl=u48_x(su22_0,c22_Yl);u48_t c23x_Yl=u48_a(u48_x(c22_Yl,u22_p0),nsu22_0);
u48_t bd23_Yl=u48_x(u48_x(u48_x(s23u_0,P.rb1_hl),c23x_Yl),u48_a(P.nr0_l,R22_Yl));
sv_Xh=u48_n(u48_o(u48_o(bd18_Xh,bd14_Xh),bd23_Xh));
sv_Xl=u48_n(u48_o(u48_o(bd18_Xl,bd14_Xl),bd23_Xl));
sv_Yh=u48_n(u48_o(u48_o(bd18_Xh,bd14_Yh),bd23_Yh));
sv_Yl=u48_n(u48_o(u48_o(bd18_Xl,bd14_Yl),bd23_Yl));
sv_Xh_p=u48_n(u48_o(u48_o(bd18_Xh_p,bd14_Xh_p),bd23_Xh));
sv_Xl_p=u48_n(u48_o(u48_o(bd18_Xl_p,bd14_Xl_p),bd23_Xl));
sv_Yh_p=u48_n(u48_o(u48_o(bd18_Xh_p,bd14_Yh_p),bd23_Yh));
sv_Yl_p=u48_n(u48_o(u48_o(bd18_Xl_p,bd14_Yl_p),bd23_Yl));
}else{
u48_t z15_X=u48_x(p15_s,c14_X);
u48_t c16_X=u48_x(P.r15,u48_a(p15_s,u48_x(P.r15,c14_X)));
u48_t z16_X=u48_x(p16_p1,c16_X);
u48_t c17_X=u48_x(P.r16,u48_a(p16_p1,u48_x(P.r16,c16_X)));
u22_X=u48_x(uz.u22_pre,z15_X);u23_X=u48_x(uz.u23_pre,z16_X);
u11_X=u48_x(u22_X,uz.u11_pre);u12_X=u48_x(u23_X,uz.u12_pre);
u48_t p11_X=u48_x(P.r11,u11_X);
u48_t p12_X=u48_x(P.r12,u12_X),p12_Y=u48_x(p12_X,p15_s);
u48_t rc12_X0=u48_x(P.r11_x_r12,u48_a(p11_X,rc11_0));
u48_t dc12_X=u48_a(p11_X,dc11);
u48_t rc12_Y0=u48_x(rc12_X0,rc11_0);u48_t dc12_Y=u48_x(dc11,dc12_X);
u48_t rc13_X0=u48_x(P.r12_x_r13,u48_a(p12_X,rc12_X0));
u48_t rc13_X1=u48_x(rc13_X0,u48_a(p12_X,dc12_X));
u48_t rc13_Y0=u48_x(P.r12_x_r13,u48_a(p12_Y,rc12_Y0));
u48_t rc13_Y1=u48_x(rc13_Y0,u48_a(p12_Y,dc12_Y));
u48_t z17_Xh=u48_x(u17_h,c17_X);
u24_Xh=u48_x(u3_u20,z17_Xh);u13_Xh=u48_x(u24_Xh,u13p);
u48_t c17_Y=u48_x(c17_X,P17_s);
u48_t bd18_Xh=u48_x(c18,u48_a(u17_h,c17_X));
u48_t bd18_Xl=u48_x(bd18_Xh,c17_X);
u48_t bd18_Yh=u48_x(c18,u48_a(u17_h,c17_Y));
u48_t bd18_Yl=u48_x(bd18_Yh,c17_Y);
u48_t bd18_Xh_p=u48_x(bd18_Xl,u17_h);
u48_t bd18_Xl_p=u48_n(u48_x(bd18_Xh,u17_h));
u48_t bd18_Yh_p=u48_x(bd18_Yl,u17_h);
u48_t bd18_Yl_p=u48_n(u48_x(bd18_Yh,u17_h));
u48_t p13_Xh=u48_x(P.r13,u13_Xh),p13_Yh=u48_x(p13_Xh,P17_s);
u48_t bd14_Xh=u48_x(r13_x_c14X,u48_a(p13_Xh,rc13_X0));
u48_t bd14_Xl=u48_x(r13_x_c14X,u48_a(u48_n(p13_Xh),rc13_X1));
u48_t bd14_Yh=u48_x(r13_x_c14Y,u48_a(p13_Yh,rc13_Y1));
u48_t bd14_Yl=u48_x(r13_x_c14Y,u48_a(u48_n(p13_Yh),rc13_Y0));
u48_t bd14_Xh_p=u48_x(bd14_Xh,rc13_X0);
u48_t bd14_Xl_p=u48_x(bd14_Xl,rc13_X1);
u48_t bd14_Yh_p=u48_x(bd14_Yh,rc13_Y1);
u48_t bd14_Yl_p=u48_x(bd14_Yl,rc13_Y0);
u48_t s23u_X0=u48_x(t23_u9,rc12_X0);u48_t s23u_X1=u48_x(s23u_X0,dc12_X);
u48_t s23u_Y0=u48_x(s23u_X0,rc11_0);u48_t s23u_Y1=u48_x(s23u_Y0,dc12_Y);
u48_t R22_Xh=u48_x(su22_0,c22_Xh);u48_t c23x_Xh=u48_a(u48_x(c22_Xh,u22_X),nsu22_0);
u48_t bd23_Xh=u48_x(u48_x(s23u_X0,c23x_Xh),u48_a(P.nr0_h,R22_Xh));
u48_t R22_Xl=u48_x(su22_1,c22_Xl);u48_t c23x_Xl=u48_a(u48_x(c22_Xl,u22_X),nsu22_1);
u48_t bd23_Xl=u48_x(u48_x(u48_x(s23u_X1,P.rb1_hl),c23x_Xl),u48_a(P.nr0_l,R22_Xl));
u48_t R22_Yh=u48_x(su22_1,c22_Yh);u48_t c23x_Yh=u48_a(u48_n(u48_x(c22_Yh,u22_X)),nsu22_1);
u48_t bd23_Yh=u48_x(u48_x(s23u_Y1,c23x_Yh),u48_a(P.nr0_h,R22_Yh));
u48_t R22_Yl=u48_x(su22_0,c22_Yl);u48_t c23x_Yl=u48_a(u48_n(u48_x(c22_Yl,u22_X)),nsu22_0);
u48_t bd23_Yl=u48_x(u48_x(u48_x(s23u_Y0,P.rb1_hl),c23x_Yl),u48_a(P.nr0_l,R22_Yl));
sv_Xh=u48_n(u48_o(u48_o(bd18_Xh,bd14_Xh),bd23_Xh));
sv_Xl=u48_n(u48_o(u48_o(bd18_Xl,bd14_Xl),bd23_Xl));
sv_Yh=u48_n(u48_o(u48_o(bd18_Yh,bd14_Yh),bd23_Yh));
sv_Yl=u48_n(u48_o(u48_o(bd18_Yl,bd14_Yl),bd23_Yl));
sv_Xh_p=u48_n(u48_o(u48_o(bd18_Xh_p,bd14_Xh_p),bd23_Xh));
sv_Xl_p=u48_n(u48_o(u48_o(bd18_Xl_p,bd14_Xl_p),bd23_Xl));
sv_Yh_p=u48_n(u48_o(u48_o(bd18_Yh_p,bd14_Yh_p),bd23_Yh));
sv_Yl_p=u48_n(u48_o(u48_o(bd18_Yl_p,bd14_Yl_p),bd23_Yl));
}
u48_t sv0=sv_Xh,sv1=sv_Xl,sv2=sv_Yh,sv3=sv_Yl,sv4=sv_Xh_p,sv5=sv_Xl_p,sv6=sv_Yh_p,sv7=sv_Yl_p;
h930_rbit_t rba=P.rb_hi,rbb=P.rb_lo;
u32 Rq0=R0,Rq1=R1,Rq2=R0,Rq3=R1,Rq4=R2,Rq5=R3,Rq6=R2,Rq7=R3;
u8 sq0=0u,sq1=1u,sq2=0u,sq3=1u,sq4=2u,sq5=3u,sq6=2u,sq7=3u;
(void)rba;(void)rbb;
u48_t u13a=u13_Xh,u24a=u24_Xh,a0=sv0,a1s=sv1,a2=sv2,a3=sv3;
u32 Q0=Rq0,Q1=Rq1,Q2=Rq2,Q3=Rq3;u8 S0=sq0,S1=sq1,S2=sq2,S3=sq3,r2m=3u;
while((u1)(r2m&1u)){
if(!p14_b){
_FC(000,a0,u13a,u24a,P.rb_hi,Q0,S0,0u)
_FC(010,a1s,u13a,u24a,P.rb_lo,Q1,S1,0u)
_FC(100,a2,u13a,u24a,P.rb_hi,Q2,S2,0u)
_FC(110,a3,u13a,u24a,P.rb_lo,Q3,S3,0u)
}else{
_FC(001,a0,u13a,u24a,P.rb_hi,Q0,S0,0u)
_FC(011,a1s,u13a,u24a,P.rb_lo,Q1,S1,0u)
_FC(101,a2,u13a,u24a,P.rb_hi,Q2,S2,0u)
_FC(111,a3,u13a,u24a,P.rb_lo,Q3,S3,0u)
}
u13a=(u48_t){~u13_Xh.lo,(u16)~u13_Xh.hi};u24a=(u48_t){~u24_Xh.lo,(u16)~u24_Xh.hi};
a0=sv4;a1s=sv5;a2=sv6;a3=sv7;Q0=Rq4;Q1=Rq5;Q2=Rq6;Q3=Rq7;S0=sq4;S1=sq5;S2=sq6;S3=sq7;r2m>>=1u;}
p14_b=not1(p14_b);p14_rem>>=1u;
}
b9=not1(b9);b9_rem>>=1u;
}
return 0u;
}
LOCAL_NOINLINE_COLD u1 e8_stage2_hit7_4hi(u32 cw2,u32 cn2){
#if H930_N_PAIRS == 2u
u32 R0=sub32(cn2,0x38602a8fu),R1=sub32(cn2,0x38802a8fu);u32 R4=sub32(cn2,0x38602a6fu),R5=sub32(cn2,0x38802a6fu);h930_lo5_t lo5=h930_s2_prep_lo5(cw2,R0&0x1fu);u8 p_rem=3u;u1 pi=0u;while((u1)(p_rem&1u)){u32 rhi=select32(pi,R4,R0);u32 rlo=select32(pi,R5,R1);u8 shi=select8(pi,4u,0u);u8 slo=add8(shi,1u);h930_uz_t uz=h930_s2_prep_hi6(lo5,cw2,rhi&0x7ffu,pi);if(h930_s2_eval_pair(uz,cw2,rhi,rlo,shi,slo,pi)){return 1u;}if(S2C_CUR_DONE){return 0u;}pi=not1(pi);p_rem>>=1u;}
#else
u32 R0=sub32(cn2,0x38602a8fu),R1=sub32(cn2,0x38802a8fu);u32 R2=sub32(cn2,0x385e2a8fu),R3=sub32(cn2,0x387e2a8fu);u32 R4=sub32(cn2,0x38602a6fu),R5=sub32(cn2,0x38802a6fu);h930_lo5_t lo5=h930_s2_prep_lo5(cw2,R0&0x1fu);h930_uz_t uz=h930_s2_prep_hi6(lo5,cw2,R0&0x7ffu,0u);u1 b17=(u1)((R0>>17u)&1u);if(!b17){_o(R17_NC,return 1u);STAT_INC(r17_nc_hits);if(h930_s2_eval_28f_r17(uz,cw2,R0,R1,R2,R3)){return 1u;}}else{_o(R17_FB,return 1u);STAT_INC(r17_fb_hits);}if(S2C_CUR_DONE){return 0u;}h930_uz_t uz4=h930_s2_prep_hi6(lo5,cw2,R4&0x7ffu,1u);u8 ep_st=0u;u8 ep_rem=7u;while((u1)(ep_rem&1u)){u1 do_ep=o1(b17,(u1)(ep_st==2u));if(do_ep){u32 rhi,rlo;u8 shi,slo;u1 is26;h930_uz_t uzz;if(ep_st==0u){rhi=R0;rlo=R1;shi=0u;slo=1u;is26=0u;uzz=uz;}else if(ep_st==1u){rhi=R2;rlo=R3;shi=2u;slo=3u;is26=0u;uzz=uz;}else{rhi=R4;rlo=R5;shi=4u;slo=5u;is26=1u;uzz=uz4;}if(h930_s2_eval_pair(uzz,cw2,rhi,rlo,shi,slo,is26)){return 1u;}if(S2C_CUR_DONE){return 0u;}}ep_st=add8(ep_st,1u);ep_rem>>=1u;}
#endif
return 0u;}_k u32 pat_wire_10a_p(u16 idx9,u8 plane){u32 pw=V86_FIXED_A_10A|(((u32)(idx9>>6u)&7u)<<4u)|(((u32)idx9&7u)<<7u)|(((u32)(idx9>>3u)&7u)<<14u);u32 pmask=(((u32)plane&1u)<<31u)|((((u32)plane>>1u)&1u)<<30u);return x32(pw,pmask);}_k u32 h930_f0_from_id6(u8 id6){u1 dtp=(u1)(id6&1u);u1 d25=(u1)((id6>>1u)&1u);u1 d23=(u1)((id6>>2u)&1u);u1 d17=(u1)((id6>>3u)&1u);u8 m3=(u8)((id6>>4u)&3u);u32 f=add32(V86_F0_TWIN_0,(u32)m3<<12u);f=add32(f,((u32)d17<<17u));f=add32(f,((u32)d23<<23u));f=sub32(f,((u32)d25<<25u));f=sub32(f,a32(0x70000000u,b32(dtp)));return a32(f,0x7fffffffu);}_l u1 handle_true_claw(void){u32 u=CLAW_ARG_U,meta=CLAW_ARG_M;STAT_INC(d19_hits);u16 a0_idx9=(u16)(meta&0x1ffu);u8 cv_tag=(u8)((meta>>9u)&255u);u8 plane=(u8)((meta>>17u)&3u);u8 f0_id6=(u8)((meta>>20u)&0x3fu);{u1 _cd=0u;GET_CV_DONE(cv_tag,_cd);if(_cd){return 0u;}}S2C_CUR_DONE=0u;u32 pw=pat_wire_10a_p(a0_idx9,plane);u32 bv=s0_c(u);if(!f9_ok(sub32(pw,bv))){return 0u;}_r(F9,return 1u);STAT_INC(f9_hits);u32 bvu=sub32(bv,u);_r(CLAW,return 1u);STAT_INC(claws);cv_slot_t cv;READ_CV_SLOT_LOCAL(cv_tag,cv);u32 a0s=sub32(cv.c9,pw);u32 e0s=add32(a0s,cv.ce0);u32 s0a=S0_c(a0s),mja=maj32_c(a0s,cv.cv0,cv.cv1);u32 s1e=S1_c(e0s),che=ch32_c(e0s,cv.cv4,cv.cv5);u32 sm=add32(s0a,mja);u32 smsc=add32(sm,add32(s1e,che));u32 t_sm=sub32(smsc,cv.ch0);u32 Xv=sub32(add32(pw,t_sm),C_BASE);u32 R=sub32(Xv,bvu);u32 f0_31=h930_f0_from_id6(f0_id6);if(nz32_u1(x32(a32(R,0x7fffffffu),f0_31))){return 0u;}u32 fib=R;u32 a1=add32(u,t_sm);u32 e1=sub32(add32(cv.cv2,a1),sm);u32 cw2=sub32(sub32(sub32(sub32(add32(n32(S0_c(a1)),n32(cv.cv5)),maj32_c(a1,a0s,cv.cv0)),S1_c(e1)),ch32_c(e1,e0s,cv.cv4)),0xb5c0fbcdu);u32 cp=sub32(C_G17,u);u32 cn2=sub32(cp,cw2);S2C_cw2=cw2;S2C_cn2=cn2;S2C_cn2_p_cw2=cp;S2C_fib=fib;S2C_a0s=a0s;S2C_a1=a1;S2C_cv_tag=cv_tag;return e8_stage2_hit7_4hi(cw2,cn2);}_k lane41_t pack_lane41_h7(u32 y25,u1 d23_init,u1 par,u1 pl0,u16 idx9,u8 slot,u1 flp_y17,u1 mode_d25){u32 lo=(y25&0x1ffffffu)|((u32)(d23_init&1u)<<25u)|((u32)(par&1u)<<26u)|((u32)(pl0&1u)<<27u)|((u32)(idx9&0xfu)<<28u);u8 hi=(u8)(((u8)((idx9>>4u)&0x1fu))|((u8)(slot&7u)<<5u));u8 v=(u8)(1u|((u8)(flp_y17&1u)<<1u)|((u8)(mode_d25&1u)<<2u)|(slot&248u));return(lane41_t){lo,hi,v};}_k u16 pack16_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15){return(u16)(((u16)b0<<0u)|((u16)b1<<1u)|((u16)b2<<2u)|((u16)b3<<3u)|((u16)b4<<4u)|((u16)b5<<5u)|((u16)b6<<6u)|((u16)b7<<7u)|((u16)b8<<8u)|((u16)b9<<9u)|((u16)b10<<10u)|((u16)b11<<11u)|((u16)b12<<12u)|((u16)b13<<13u)|((u16)b14<<14u)|((u16)b15<<15u));}_k u8 pack8_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7){return(u8)(((u8)b0<<0u)|((u8)b1<<1u)|((u8)b2<<2u)|((u8)b3<<3u)|((u8)b4<<4u)|((u8)b5<<5u)|((u8)b6<<6u)|((u8)b7<<7u));}_k u16 expand_bk_mask4_to_16(u8 m){u1 m0=(u1)(m&1u),m1=(u1)((m>>1u)&1u),m2=(u1)((m>>2u)&1u),m3=(u1)((m>>3u)&1u);return pack16_u1(m0,m0,m0,m0,m1,m1,m1,m1,m2,m2,m2,m2,m3,m3,m3,m3);}
#define UNPACK_BKT16_LO(PFX,SH) pack16_u1( (u1)((PFX##_BK0.p0.lo>>(SH))&1u),(u1)((PFX##_BK0.p1.lo>>(SH))&1u),(u1)((PFX##_BK0.p2.lo>>(SH))&1u),(u1)((PFX##_BK0.p3.lo>>(SH))&1u),(u1)((PFX##_BK1.p0.lo>>(SH))&1u),(u1)((PFX##_BK1.p1.lo>>(SH))&1u),(u1)((PFX##_BK1.p2.lo>>(SH))&1u),(u1)((PFX##_BK1.p3.lo>>(SH))&1u),(u1)((PFX##_BK2.p0.lo>>(SH))&1u),(u1)((PFX##_BK2.p1.lo>>(SH))&1u),(u1)((PFX##_BK2.p2.lo>>(SH))&1u),(u1)((PFX##_BK2.p3.lo>>(SH))&1u),(u1)((PFX##_BK3.p0.lo>>(SH))&1u),(u1)((PFX##_BK3.p1.lo>>(SH))&1u),(u1)((PFX##_BK3.p2.lo>>(SH))&1u),(u1)((PFX##_BK3.p3.lo>>(SH))&1u))
#define _n UNPACK_BKT16_LO
#define UNPACK_BKT16_HI(PFX,SH) pack16_u1( (u1)((PFX##_BK0.p0.hi>>(SH))&1u),(u1)((PFX##_BK0.p1.hi>>(SH))&1u),(u1)((PFX##_BK0.p2.hi>>(SH))&1u),(u1)((PFX##_BK0.p3.hi>>(SH))&1u),(u1)((PFX##_BK1.p0.hi>>(SH))&1u),(u1)((PFX##_BK1.p1.hi>>(SH))&1u),(u1)((PFX##_BK1.p2.hi>>(SH))&1u),(u1)((PFX##_BK1.p3.hi>>(SH))&1u),(u1)((PFX##_BK2.p0.hi>>(SH))&1u),(u1)((PFX##_BK2.p1.hi>>(SH))&1u),(u1)((PFX##_BK2.p2.hi>>(SH))&1u),(u1)((PFX##_BK2.p3.hi>>(SH))&1u),(u1)((PFX##_BK3.p0.hi>>(SH))&1u),(u1)((PFX##_BK3.p1.hi>>(SH))&1u),(u1)((PFX##_BK3.p2.hi>>(SH))&1u),(u1)((PFX##_BK3.p3.hi>>(SH))&1u))
#define UNPACK_BKT16_V(PFX) pack16_u1( (u1)(PFX##_BK0.p0.v&1u),(u1)(PFX##_BK0.p1.v&1u),(u1)(PFX##_BK0.p2.v&1u),(u1)(PFX##_BK0.p3.v&1u),(u1)(PFX##_BK1.p0.v&1u),(u1)(PFX##_BK1.p1.v&1u),(u1)(PFX##_BK1.p2.v&1u),(u1)(PFX##_BK1.p3.v&1u),(u1)(PFX##_BK2.p0.v&1u),(u1)(PFX##_BK2.p1.v&1u),(u1)(PFX##_BK2.p2.v&1u),(u1)(PFX##_BK2.p3.v&1u),(u1)(PFX##_BK3.p0.v&1u),(u1)(PFX##_BK3.p1.v&1u),(u1)(PFX##_BK3.p2.v&1u),(u1)(PFX##_BK3.p3.v&1u))
#define UNPACK_BKT16_VB(PFX,SH) pack16_u1( (u1)((PFX##_BK0.p0.v>>(SH))&1u),(u1)((PFX##_BK0.p1.v>>(SH))&1u),(u1)((PFX##_BK0.p2.v>>(SH))&1u),(u1)((PFX##_BK0.p3.v>>(SH))&1u),(u1)((PFX##_BK1.p0.v>>(SH))&1u),(u1)((PFX##_BK1.p1.v>>(SH))&1u),(u1)((PFX##_BK1.p2.v>>(SH))&1u),(u1)((PFX##_BK1.p3.v>>(SH))&1u),(u1)((PFX##_BK2.p0.v>>(SH))&1u),(u1)((PFX##_BK2.p1.v>>(SH))&1u),(u1)((PFX##_BK2.p2.v>>(SH))&1u),(u1)((PFX##_BK2.p3.v>>(SH))&1u),(u1)((PFX##_BK3.p0.v>>(SH))&1u),(u1)((PFX##_BK3.p1.v>>(SH))&1u),(u1)((PFX##_BK3.p2.v>>(SH))&1u),(u1)((PFX##_BK3.p3.v>>(SH))&1u))
static u32 D19_YTW;static u8 D19_BM5,D19_PAR,D19_FID,D19_CVT,D19_PL;static u16 D19_A0;LOCAL_NOINLINE_COLD u1 d19_recon_and_claw(void){u32 uv=u_recon_k5_0x58c_univ_i1(D19_YTW,D19_BM5,D19_PAR);u32 meta=((u32)D19_A0&0x1ffu)|((u32)D19_CVT<<9u)|((u32)D19_PL<<17u)|((u32)D19_FID<<20u);CLAW_ARG_U=uv;CLAW_ARG_M=meta;return handle_true_claw();}typedef struct{u16 ly0,ly1,ly2,ly3,ly4,ly5,ly6,ly7,ly8,ly9;u16 ly13,ly14,ly15,ly16,ly18,ly19,ly20,ly21,ly24;u16 lpar,lval;u16 oa0,oa1;
#if H930_USE_6C_S3B
u16 oa2,oa3,oa4,oa5;
#endif
u16 ob0_0,ob0_1,ob0_2,ob0_3,ob0_4,ob0_5,ob0_6,ob0_7,ob0_8,ob0_9,ob0_10,ob0_11,ob0_12,ob0_13,ob0_14,ob0_15;u16 ob0_16,ob0_17,ob0_18,ob0_19,ob0_20,ob0_21,ob0_22,ob0_23,ob0_24,ob0_25,ob0_26,ob0_27,ob0_28,ob0_29,ob0_30,ob0_31;u16 ob1_0,ob1_1,ob1_2,ob1_3,ob1_4,ob1_5,ob1_6,ob1_7,ob1_8,ob1_9,ob1_10,ob1_11,ob1_12,ob1_13,ob1_14,ob1_15;u16 ob1_16,ob1_17,ob1_18,ob1_19,ob1_20,ob1_21,ob1_22,ob1_23,ob1_24,ob1_25,ob1_26,ob1_27,ob1_28,ob1_29,ob1_30,ob1_31;
#if H930_USE_6C_S3B
u16 ob2_0,ob2_1,ob2_2,ob2_3,ob2_4,ob2_5,ob2_6,ob2_7,ob2_8,ob2_9,ob2_10,ob2_11,ob2_12,ob2_13,ob2_14,ob2_15;u16 ob2_16,ob2_17,ob2_18,ob2_19,ob2_20,ob2_21,ob2_22,ob2_23,ob2_24,ob2_25,ob2_26,ob2_27,ob2_28,ob2_29,ob2_30,ob2_31;u16 ob3_0,ob3_1,ob3_2,ob3_3,ob3_4,ob3_5,ob3_6,ob3_7,ob3_8,ob3_9,ob3_10,ob3_11,ob3_12,ob3_13,ob3_14,ob3_15;u16 ob3_16,ob3_17,ob3_18,ob3_19,ob3_20,ob3_21,ob3_22,ob3_23,ob3_24,ob3_25,ob3_26,ob3_27,ob3_28,ob3_29,ob3_30,ob3_31;u16 ob4_0,ob4_1,ob4_2,ob4_3,ob4_4,ob4_5,ob4_6,ob4_7,ob4_8,ob4_9,ob4_10,ob4_11,ob4_12,ob4_13,ob4_14,ob4_15;u16 ob4_16,ob4_17,ob4_18,ob4_19,ob4_20,ob4_21,ob4_22,ob4_23,ob4_24,ob4_25,ob4_26,ob4_27,ob4_28,ob4_29,ob4_30,ob4_31;u16 ob5_0,ob5_1,ob5_2,ob5_3,ob5_4,ob5_5,ob5_6,ob5_7,ob5_8,ob5_9,ob5_10,ob5_11,ob5_12,ob5_13,ob5_14,ob5_15;u16 ob5_16,ob5_17,ob5_18,ob5_19,ob5_20,ob5_21,ob5_22,ob5_23,ob5_24,ob5_25,ob5_26,ob5_27,ob5_28,ob5_29,ob5_30,ob5_31;
#endif
}h930_s3b_ctx_t;static h930_s3b_ctx_t H7_S3B;
#define _H7_OA(C) H7_S3B.oa##C
#define _H7_OB(C,M) H7_S3B.ob##C##_##M
#if H930_USE_6C_S3B
#define H7_DEF_S6C(IDX,MACRO) \
LOCAL_NOINLINE_COLD void h930_s3b_6c_q##IDX(void){\
u16 LY0=H7_S3B.ly0,LY1=H7_S3B.ly1,LY2=H7_S3B.ly2,LY3=H7_S3B.ly3,LY4=H7_S3B.ly4;\
u16 LY5=H7_S3B.ly5,LY6=H7_S3B.ly6,LY7=H7_S3B.ly7,LY8=H7_S3B.ly8,LY9=H7_S3B.ly9;\
u16 LY13=H7_S3B.ly13,LY14=H7_S3B.ly14,LY15=H7_S3B.ly15,LY16=H7_S3B.ly16;\
u16 LY18=H7_S3B.ly18,LY19=H7_S3B.ly19,LY20=H7_S3B.ly20,LY21=H7_S3B.ly21,LY24=H7_S3B.ly24;\
u16 LPAR=H7_S3B.lpar,LVAL=H7_S3B.lval;(void)LY14;\
MACRO(_H7_OA,_H7_OB);\
}
H7_DEF_S6C(0,S3B_H7_6C_Y22_0_Y23_0_EVAL)H7_DEF_S6C(1,S3B_H7_6C_Y22_0_Y23_1_EVAL)H7_DEF_S6C(2,S3B_H7_6C_Y22_1_Y23_0_EVAL)H7_DEF_S6C(3,S3B_H7_6C_Y22_1_Y23_1_EVAL)
#undef H7_DEF_S6C
LOCAL_NOINLINE_COLD void h930_s3b_6c_eval(u8 sub){if(!((u1)((sub>>1u)&1u))){if(!((u1)(sub&1u))){h930_s3b_6c_q0();}else{h930_s3b_6c_q1();}}else{if(!((u1)(sub&1u))){h930_s3b_6c_q2();}else{h930_s3b_6c_q3();}}}
#undef A
#undef E
#undef G
#undef H
#undef J
#undef L
#undef N
#undef O
#undef X
#undef _I
#undef _K
#undef d
#undef e
#undef g
#undef h
#undef i
#undef j
#undef k
#undef l
#undef n
#undef o
#undef q
#undef r
#undef t
#undef w
#undef x
#undef z
#undef B
#undef D
#undef F
#undef Q
#undef S
#undef T
#undef U
#undef W
#undef Y
#undef Z
#undef aa
#undef ab
#undef ac
#undef ad
#undef ae
#undef af
#undef ag
#undef ah
#undef ai
#else
#define H7_DEF_S2C(IDX,MACRO) \
LOCAL_NOINLINE_COLD void h930_s3b_2c_q##IDX(void){\
u16 LY0=H7_S3B.ly0,LY1=H7_S3B.ly1,LY2=H7_S3B.ly2,LY3=H7_S3B.ly3,LY4=H7_S3B.ly4;\
u16 LY5=H7_S3B.ly5,LY6=H7_S3B.ly6,LY7=H7_S3B.ly7,LY8=H7_S3B.ly8,LY9=H7_S3B.ly9;\
u16 LY13=H7_S3B.ly13,LY14=H7_S3B.ly14,LY15=H7_S3B.ly15,LY16=H7_S3B.ly16;\
u16 LY18=H7_S3B.ly18,LY19=H7_S3B.ly19,LY20=H7_S3B.ly20,LY21=H7_S3B.ly21,LY24=H7_S3B.ly24;\
u16 LPAR=H7_S3B.lpar,LVAL=H7_S3B.lval;(void)LY14;\
MACRO(_H7_OA,_H7_OB);\
}
H7_DEF_S2C(0,S3B_H7_2C_Y22_0_Y23_0_EVAL)H7_DEF_S2C(1,S3B_H7_2C_Y22_0_Y23_1_EVAL)H7_DEF_S2C(2,S3B_H7_2C_Y22_1_Y23_0_EVAL)H7_DEF_S2C(3,S3B_H7_2C_Y22_1_Y23_1_EVAL)
#undef H7_DEF_S2C
LOCAL_NOINLINE_COLD void h930_s3b_2c_eval(u8 sub){if(!((u1)((sub>>1u)&1u))){if(!((u1)(sub&1u))){h930_s3b_2c_q0();}else{h930_s3b_2c_q1();}}else{if(!((u1)(sub&1u))){h930_s3b_2c_q2();}else{h930_s3b_2c_q3();}}}
#endif
#undef _H7_OA
#undef _H7_OB
typedef struct{u16 ly17,d23i,pl0,flpy;u16 la0,la1,la2,la3,la4,la5,la6,la7,la8,lc0,lc1,lc2,vb3,vb4,vb5,vb6,vb7;}h930_dr_t;static h930_dr_t H7_DR;typedef struct{u16 dy6,dy7,dy8,dy9,dy10,dy11,dy12,dy22,dy23,dy24;u16 s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15;u16 s16,s17,s18,s19,s20,s21,s22,s23,s24,s25,s26,s27,s28,s29,s30,s31;}h930_corner_t;_l u1 h930_drain_one_corner(u16 any,u8 m3,u1 d25,u1 dtp,h930_corner_t cv){if(!nz16_u1(any)){return 0u;}u16 dy0=H7_S3B.ly0,dy1=H7_S3B.ly1,dy2=H7_S3B.ly2,dy3=H7_S3B.ly3,dy4=H7_S3B.ly4,dy5=H7_S3B.ly5;u16 dy6=cv.dy6,dy7=cv.dy7,dy8=cv.dy8,dy9=cv.dy9,dy10=cv.dy10,dy11=cv.dy11,dy12=cv.dy12;u16 dy13=H7_S3B.ly13,dy14=H7_S3B.ly14,dy15=H7_S3B.ly15,dy16=H7_S3B.ly16,dy17=H7_DR.ly17,dy18=H7_S3B.ly18;u16 dy19=H7_S3B.ly19,dy20=H7_S3B.ly20,dy21=H7_S3B.ly21;u16 dy22=cv.dy22,dy23=cv.dy23,dy24=cv.dy24;u16 dd23=H7_DR.d23i,dpar=H7_S3B.lpar,dpl0=H7_DR.pl0,dflp=H7_DR.flpy;u16 da0=H7_DR.la0,da1=H7_DR.la1,da2=H7_DR.la2,da3=H7_DR.la3,da4=H7_DR.la4,da5=H7_DR.la5,da6=H7_DR.la6,da7=H7_DR.la7,da8=H7_DR.la8;u16 dc0=H7_DR.lc0,dc1=H7_DR.lc1,dc2=H7_DR.lc2,dvb3=H7_DR.vb3,dvb4=H7_DR.vb4,dvb5=H7_DR.vb5,dvb6=H7_DR.vb6,dvb7=H7_DR.vb7;u16 s0=cv.s0,s1=cv.s1,s2=cv.s2,s3=cv.s3,s4=cv.s4,s5=cv.s5,s6=cv.s6,s7=cv.s7;u16 s8=cv.s8,s9=cv.s9,s10=cv.s10,s11=cv.s11,s12=cv.s12,s13=cv.s13,s14=cv.s14,s15=cv.s15;u16 s16=cv.s16,s17=cv.s17,s18=cv.s18,s19=cv.s19,s20=cv.s20,s21=cv.s21,s22=cv.s22,s23=cv.s23;u16 s24=cv.s24,s25=cv.s25,s26=cv.s26,s27=cv.s27,s28=cv.s28,s29=cv.s29,s30=cv.s30,s31=cv.s31;u8 bit_rem=0x0fu;while((u1)(bit_rem&1u)){u8 nib=(u8)(any&0xfu);if(nz8_u1(nib)){u8 ny0=(u8)dy0,ny1=(u8)dy1,ny2=(u8)dy2,ny3=(u8)dy3,ny4=(u8)dy4,ny5=(u8)dy5,ny6=(u8)dy6,ny7=(u8)dy7,ny8=(u8)dy8,ny9=(u8)dy9,ny10=(u8)dy10,ny11=(u8)dy11,ny12=(u8)dy12;u8 ny13=(u8)dy13,ny14=(u8)dy14,ny15=(u8)dy15,ny16=(u8)dy16,ny17=(u8)dy17,ny18=(u8)dy18,ny19=(u8)dy19,ny20=(u8)dy20,ny21=(u8)dy21,ny22=(u8)dy22,ny23=(u8)dy23,ny24=(u8)dy24;u8 nd23=(u8)dd23,npar=(u8)dpar,npl0=(u8)dpl0,nflp=(u8)dflp;u8 na0=(u8)da0,na1=(u8)da1,na2=(u8)da2,na3=(u8)da3,na4=(u8)da4,na5=(u8)da5,na6=(u8)da6,na7=(u8)da7,na8=(u8)da8;u8 nc0=(u8)dc0,nc1=(u8)dc1,nc2=(u8)dc2,nvb3=(u8)dvb3,nvb4=(u8)dvb4,nvb5=(u8)dvb5,nvb6=(u8)dvb6,nvb7=(u8)dvb7;u8 u0=(u8)s0,u1v=(u8)s1,u2=(u8)s2,u3=(u8)s3,u4=(u8)s4,u5=(u8)s5,u6=(u8)s6,u7=(u8)s7;u8 u8v=(u8)s8,u9=(u8)s9,u10=(u8)s10,u11=(u8)s11,u12=(u8)s12,u13=(u8)s13,u14=(u8)s14,u15=(u8)s15;u8 u16v=(u8)s16,u17=(u8)s17,u18=(u8)s18,u19=(u8)s19,u20=(u8)s20,u21=(u8)s21,u22=(u8)s22,u23=(u8)s23;u8 u24=(u8)s24,u25=(u8)s25,u26=(u8)s26,u27=(u8)s27,u28=(u8)s28,u29=(u8)s29,u30=(u8)s30,u31=(u8)s31;u8 sub_rem=0x0fu;while((u1)(sub_rem&1u)){if((u1)(nib&1u)){u32 y25=pack32_u1((u1)(ny0&1u),(u1)(ny1&1u),(u1)(ny2&1u),(u1)(ny3&1u),(u1)(ny4&1u),(u1)(ny5&1u),(u1)(ny6&1u),(u1)(ny7&1u),(u1)(ny8&1u),(u1)(ny9&1u),(u1)(ny10&1u),(u1)(ny11&1u),(u1)(ny12&1u),(u1)(ny13&1u),(u1)(ny14&1u),(u1)(ny15&1u),(u1)(ny16&1u),(u1)(ny17&1u),(u1)(ny18&1u),(u1)(ny19&1u),(u1)(ny20&1u),(u1)(ny21&1u),(u1)(ny22&1u),(u1)(ny23&1u),(u1)(ny24&1u),0u,0u,0u,0u,0u,0u,0u);u1 d23i=(u1)(nd23&1u),par=(u1)(npar&1u),pl0=(u1)(npl0&1u),flp=(u1)(nflp&1u);u16 a0_v=(u16)(pack11_u1((u1)(na0&1u),(u1)(na1&1u),(u1)(na2&1u),(u1)(na3&1u),(u1)(na4&1u),(u1)(na5&1u),(u1)(na6&1u),(u1)(na7&1u),(u1)(na8&1u),0u,0u)&0x1ffu);u8 cvt_v=(u8)((nc0&1u)|((nc1&1u)<<1u)|((nc2&1u)<<2u)|((nvb3&1u)<<3u)|((nvb4&1u)<<4u)|((nvb5&1u)<<5u)|((nvb6&1u)<<6u)|((nvb7&1u)<<7u));u8 pl_v=(u8)(((u8)par<<1u)|(u8)pl0);{u1 b0=(u1)(u0&1u),b1=(u1)(u1v&1u),b2=(u1)(u2&1u),b3=(u1)(u3&1u),b4=(u1)(u4&1u),b5=(u1)(u5&1u),b6=(u1)(u6&1u),b7=(u1)(u7&1u);u1 _has=o1(o1(o1(b0,b1),o1(b2,b3)),o1(o1(b4,b5),o1(b6,b7)));while(_has){u1 _p1=b0,_p2=o1(_p1,b1),_p3=o1(_p2,b2),_p4=o1(_p3,b3),_p5=o1(_p4,b4),_p6=o1(_p5,b5),_p7=o1(_p6,b6);u1 _m2=not1(_p4);u1 _m1=o1(a1(not1(_p2),_p4),not1(_p6));u1 _m0=o1(o1(a1(not1(_p1),b1),a1(not1(_p3),b3)),o1(a1(not1(_p5),b5),not1(_p7)));b0=0u;b1=a1(b1,_p1);b2=a1(b2,_p2);b3=a1(b3,_p3);b4=a1(b4,_p4);b5=a1(b5,_p5);b6=a1(b6,_p6);b7=a1(b7,_p7);_has=o1(o1(o1(b1,b2),o1(b3,b4)),o1(o1(b5,b6),b7));u8 bm5=(u8)((u8)_m0|((u8)_m1<<1u)|((u8)_m2<<2u)|(0u<<3u)|(0u<<4u));{_s(BM,return 1u);STAT_INC(s15_bm_checks);u1 okC=0u,okF=0u;RU4_CASC2_Y17_EVAL(y25,0u,bm5,par,flp,_s(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);if(okC){_r(D19,return 1u);D19_YTW=y25;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}if(okF){_r(D19,return 1u);D19_YTW=x32(y25,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}}if(o1((u1)((y25>>11u)&1u),(u1)((y25>>12u)&1u))){_s(BM,return 1u);STAT_INC(s15_bm_checks);u1 _b11=(u1)((y25>>11u)&1u),_b12=(u1)((y25>>12u)&1u);u32 y25_17=(y25&0xffffe7ffu)|((u32)not1(_b11)<<11u)|((u32)x1(_b12,not1(_b11))<<12u);u1 okC=0u,okF=0u;RU4_CASC2_Y17_EVAL(y25_17,0u,bm5,par,flp,_s(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);if(okC){_r(D19,return 1u);D19_YTW=y25_17;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|(1u<<3u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}if(okF){_r(D19,return 1u);D19_YTW=x32(y25_17,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|(1u<<3u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}}}}{u1 b0=(u1)(u8v&1u),b1=(u1)(u9&1u),b2=(u1)(u10&1u),b3=(u1)(u11&1u),b4=(u1)(u12&1u),b5=(u1)(u13&1u),b6=(u1)(u14&1u),b7=(u1)(u15&1u);u1 _has=o1(o1(o1(b0,b1),o1(b2,b3)),o1(o1(b4,b5),o1(b6,b7)));while(_has){u1 _p1=b0,_p2=o1(_p1,b1),_p3=o1(_p2,b2),_p4=o1(_p3,b3),_p5=o1(_p4,b4),_p6=o1(_p5,b5),_p7=o1(_p6,b6);u1 _m2=not1(_p4);u1 _m1=o1(a1(not1(_p2),_p4),not1(_p6));u1 _m0=o1(o1(a1(not1(_p1),b1),a1(not1(_p3),b3)),o1(a1(not1(_p5),b5),not1(_p7)));b0=0u;b1=a1(b1,_p1);b2=a1(b2,_p2);b3=a1(b3,_p3);b4=a1(b4,_p4);b5=a1(b5,_p5);b6=a1(b6,_p6);b7=a1(b7,_p7);_has=o1(o1(o1(b1,b2),o1(b3,b4)),o1(o1(b5,b6),b7));u8 bm5=(u8)((u8)_m0|((u8)_m1<<1u)|((u8)_m2<<2u)|(1u<<3u)|(0u<<4u));{_s(BM,return 1u);STAT_INC(s15_bm_checks);u1 okC=0u,okF=0u;RU4_CASC2_Y17_EVAL(y25,0u,bm5,par,flp,_s(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);if(okC){_r(D19,return 1u);D19_YTW=y25;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}if(okF){_r(D19,return 1u);D19_YTW=x32(y25,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}}if(o1((u1)((y25>>11u)&1u),(u1)((y25>>12u)&1u))){_s(BM,return 1u);STAT_INC(s15_bm_checks);u1 _b11=(u1)((y25>>11u)&1u),_b12=(u1)((y25>>12u)&1u);u32 y25_17=(y25&0xffffe7ffu)|((u32)not1(_b11)<<11u)|((u32)x1(_b12,not1(_b11))<<12u);u1 okC=0u,okF=0u;RU4_CASC2_Y17_EVAL(y25_17,0u,bm5,par,flp,_s(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);if(okC){_r(D19,return 1u);D19_YTW=y25_17;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|(1u<<3u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}if(okF){_r(D19,return 1u);D19_YTW=x32(y25_17,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|(1u<<3u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}}}}{u1 b0=(u1)(u16v&1u),b1=(u1)(u17&1u),b2=(u1)(u18&1u),b3=(u1)(u19&1u),b4=(u1)(u20&1u),b5=(u1)(u21&1u),b6=(u1)(u22&1u),b7=(u1)(u23&1u);u1 _has=o1(o1(o1(b0,b1),o1(b2,b3)),o1(o1(b4,b5),o1(b6,b7)));while(_has){u1 _p1=b0,_p2=o1(_p1,b1),_p3=o1(_p2,b2),_p4=o1(_p3,b3),_p5=o1(_p4,b4),_p6=o1(_p5,b5),_p7=o1(_p6,b6);u1 _m2=not1(_p4);u1 _m1=o1(a1(not1(_p2),_p4),not1(_p6));u1 _m0=o1(o1(a1(not1(_p1),b1),a1(not1(_p3),b3)),o1(a1(not1(_p5),b5),not1(_p7)));b0=0u;b1=a1(b1,_p1);b2=a1(b2,_p2);b3=a1(b3,_p3);b4=a1(b4,_p4);b5=a1(b5,_p5);b6=a1(b6,_p6);b7=a1(b7,_p7);_has=o1(o1(o1(b1,b2),o1(b3,b4)),o1(o1(b5,b6),b7));u8 bm5=(u8)((u8)_m0|((u8)_m1<<1u)|((u8)_m2<<2u)|(0u<<3u)|(1u<<4u));{_s(BM,return 1u);STAT_INC(s15_bm_checks);u1 okC=0u,okF=0u;RU4_CASC2_Y17_EVAL(y25,0u,bm5,par,flp,_s(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);if(okC){_r(D19,return 1u);D19_YTW=y25;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}if(okF){_r(D19,return 1u);D19_YTW=x32(y25,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}}if(o1((u1)((y25>>11u)&1u),(u1)((y25>>12u)&1u))){_s(BM,return 1u);STAT_INC(s15_bm_checks);u1 _b11=(u1)((y25>>11u)&1u),_b12=(u1)((y25>>12u)&1u);u32 y25_17=(y25&0xffffe7ffu)|((u32)not1(_b11)<<11u)|((u32)x1(_b12,not1(_b11))<<12u);u1 okC=0u,okF=0u;RU4_CASC2_Y17_EVAL(y25_17,0u,bm5,par,flp,_s(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);if(okC){_r(D19,return 1u);D19_YTW=y25_17;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|(1u<<3u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}if(okF){_r(D19,return 1u);D19_YTW=x32(y25_17,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|(1u<<3u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}}}}{u1 b0=(u1)(u24&1u),b1=(u1)(u25&1u),b2=(u1)(u26&1u),b3=(u1)(u27&1u),b4=(u1)(u28&1u),b5=(u1)(u29&1u),b6=(u1)(u30&1u),b7=(u1)(u31&1u);u1 _has=o1(o1(o1(b0,b1),o1(b2,b3)),o1(o1(b4,b5),o1(b6,b7)));while(_has){u1 _p1=b0,_p2=o1(_p1,b1),_p3=o1(_p2,b2),_p4=o1(_p3,b3),_p5=o1(_p4,b4),_p6=o1(_p5,b5),_p7=o1(_p6,b6);u1 _m2=not1(_p4);u1 _m1=o1(a1(not1(_p2),_p4),not1(_p6));u1 _m0=o1(o1(a1(not1(_p1),b1),a1(not1(_p3),b3)),o1(a1(not1(_p5),b5),not1(_p7)));b0=0u;b1=a1(b1,_p1);b2=a1(b2,_p2);b3=a1(b3,_p3);b4=a1(b4,_p4);b5=a1(b5,_p5);b6=a1(b6,_p6);b7=a1(b7,_p7);_has=o1(o1(o1(b1,b2),o1(b3,b4)),o1(o1(b5,b6),b7));u8 bm5=(u8)((u8)_m0|((u8)_m1<<1u)|((u8)_m2<<2u)|(1u<<3u)|(1u<<4u));{_s(BM,return 1u);STAT_INC(s15_bm_checks);u1 okC=0u,okF=0u;RU4_CASC2_Y17_EVAL(y25,0u,bm5,par,flp,_s(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);if(okC){_r(D19,return 1u);D19_YTW=y25;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}if(okF){_r(D19,return 1u);D19_YTW=x32(y25,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}}if(o1((u1)((y25>>11u)&1u),(u1)((y25>>12u)&1u))){_s(BM,return 1u);STAT_INC(s15_bm_checks);u1 _b11=(u1)((y25>>11u)&1u),_b12=(u1)((y25>>12u)&1u);u32 y25_17=(y25&0xffffe7ffu)|((u32)not1(_b11)<<11u)|((u32)x1(_b12,not1(_b11))<<12u);u1 okC=0u,okF=0u;RU4_CASC2_Y17_EVAL(y25_17,0u,bm5,par,flp,_s(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);if(okC){_r(D19,return 1u);D19_YTW=y25_17;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|(1u<<3u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}if(okF){_r(D19,return 1u);D19_YTW=x32(y25_17,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|(1u<<3u)|((u8)m3<<4u));if(d19_recon_and_claw()){return 1u;}}}}}}nib>>=1u;ny0>>=1u;ny1>>=1u;ny2>>=1u;ny3>>=1u;ny4>>=1u;ny5>>=1u;ny6>>=1u;ny7>>=1u;ny8>>=1u;ny9>>=1u;ny10>>=1u;ny11>>=1u;ny12>>=1u;ny13>>=1u;ny14>>=1u;ny15>>=1u;ny16>>=1u;ny17>>=1u;ny18>>=1u;ny19>>=1u;ny20>>=1u;ny21>>=1u;ny22>>=1u;ny23>>=1u;ny24>>=1u;nd23>>=1u;npar>>=1u;npl0>>=1u;nflp>>=1u;na0>>=1u;na1>>=1u;na2>>=1u;na3>>=1u;na4>>=1u;na5>>=1u;na6>>=1u;na7>>=1u;na8>>=1u;nc0>>=1u;nc1>>=1u;nc2>>=1u;nvb3>>=1u;nvb4>>=1u;nvb5>>=1u;nvb6>>=1u;nvb7>>=1u;u0>>=1u;u1v>>=1u;u2>>=1u;u3>>=1u;u4>>=1u;u5>>=1u;u6>>=1u;u7>>=1u;u8v>>=1u;u9>>=1u;u10>>=1u;u11>>=1u;u12>>=1u;u13>>=1u;u14>>=1u;u15>>=1u;u16v>>=1u;u17>>=1u;u18>>=1u;u19>>=1u;u20>>=1u;u21>>=1u;u22>>=1u;u23>>=1u;u24>>=1u;u25>>=1u;u26>>=1u;u27>>=1u;u28>>=1u;u29>>=1u;u30>>=1u;u31>>=1u;sub_rem>>=1u;}}dy0>>=4u;dy1>>=4u;dy2>>=4u;dy3>>=4u;dy4>>=4u;dy5>>=4u;dy6>>=4u;dy7>>=4u;dy8>>=4u;dy9>>=4u;dy10>>=4u;dy11>>=4u;dy12>>=4u;dy13>>=4u;dy14>>=4u;dy15>>=4u;dy16>>=4u;dy17>>=4u;dy18>>=4u;dy19>>=4u;dy20>>=4u;dy21>>=4u;dy22>>=4u;dy23>>=4u;dy24>>=4u;dd23>>=4u;dpar>>=4u;dpl0>>=4u;dflp>>=4u;da0>>=4u;da1>>=4u;da2>>=4u;da3>>=4u;da4>>=4u;da5>>=4u;da6>>=4u;da7>>=4u;da8>>=4u;dc0>>=4u;dc1>>=4u;dc2>>=4u;dvb3>>=4u;dvb4>>=4u;dvb5>>=4u;dvb6>>=4u;dvb7>>=4u;s0>>=4u;s1>>=4u;s2>>=4u;s3>>=4u;s4>>=4u;s5>>=4u;s6>>=4u;s7>>=4u;s8>>=4u;s9>>=4u;s10>>=4u;s11>>=4u;s12>>=4u;s13>>=4u;s14>>=4u;s15>>=4u;s16>>=4u;s17>>=4u;s18>>=4u;s19>>=4u;s20>>=4u;s21>>=4u;s22>>=4u;s23>>=4u;s24>>=4u;s25>>=4u;s26>>=4u;s27>>=4u;s28>>=4u;s29>>=4u;s30>>=4u;s31>>=4u;any>>=4u;bit_rem>>=1u;}return 0u;}
#define H7_SEL_OB6(M) select16(is_m2,select16(dtp,H7_S3B.ob5_##M,H7_S3B.ob4_##M),select16(is_m1,select16(dtp,H7_S3B.ob3_##M,H7_S3B.ob2_##M),select16(dtp,H7_S3B.ob1_##M,H7_S3B.ob0_##M)))
#define H7_SEL_OB2(M) select16(dtp,H7_S3B.ob1_##M,H7_S3B.ob0_##M)
#define _CO(K) cv.s0=H7_S3B.ob##K##_0;cv.s1=H7_S3B.ob##K##_1;cv.s2=H7_S3B.ob##K##_2;cv.s3=H7_S3B.ob##K##_3;cv.s4=H7_S3B.ob##K##_4;cv.s5=H7_S3B.ob##K##_5;cv.s6=H7_S3B.ob##K##_6;cv.s7=H7_S3B.ob##K##_7;cv.s8=H7_S3B.ob##K##_8;cv.s9=H7_S3B.ob##K##_9;cv.s10=H7_S3B.ob##K##_10;cv.s11=H7_S3B.ob##K##_11;cv.s12=H7_S3B.ob##K##_12;cv.s13=H7_S3B.ob##K##_13;cv.s14=H7_S3B.ob##K##_14;cv.s15=H7_S3B.ob##K##_15;cv.s16=H7_S3B.ob##K##_16;cv.s17=H7_S3B.ob##K##_17;cv.s18=H7_S3B.ob##K##_18;cv.s19=H7_S3B.ob##K##_19;cv.s20=H7_S3B.ob##K##_20;cv.s21=H7_S3B.ob##K##_21;cv.s22=H7_S3B.ob##K##_22;cv.s23=H7_S3B.ob##K##_23;cv.s24=H7_S3B.ob##K##_24;cv.s25=H7_S3B.ob##K##_25;cv.s26=H7_S3B.ob##K##_26;cv.s27=H7_S3B.ob##K##_27;cv.s28=H7_S3B.ob##K##_28;cv.s29=H7_S3B.ob##K##_29;cv.s30=H7_S3B.ob##K##_30;cv.s31=H7_S3B.ob##K##_31;
LOCAL_NOINLINE_COLD u1 flush_h7_u16(void){if(CNT_FL_H7>=H930_CAP_FL_H7){STAT_INC(cap_aborts);return 1u;}CNT_FL_H7=add32(CNT_FL_H7,1u);STAT_INC(flushes_h7);u8 sub=H7_SUB_CUR;blk41x4_t T_BK0,T_BK1,T_BK2,T_BK3;u8 t_mask;if(!((u1)((sub>>1u)&1u))){if(!((u1)(sub&1u))){T_BK0=H7_0_BK0;T_BK1=H7_0_BK1;T_BK2=H7_0_BK2;T_BK3=H7_0_BK3;t_mask=H7_0_BK_MASK;H7_0_L1_B0=0u;H7_0_L1_B1=0u;H7_0_BK_MASK=0u;}else{T_BK0=H7_1_BK0;T_BK1=H7_1_BK1;T_BK2=H7_1_BK2;T_BK3=H7_1_BK3;t_mask=H7_1_BK_MASK;H7_1_L1_B0=0u;H7_1_L1_B1=0u;H7_1_BK_MASK=0u;}}else{if(!((u1)(sub&1u))){T_BK0=H7_2_BK0;T_BK1=H7_2_BK1;T_BK2=H7_2_BK2;T_BK3=H7_2_BK3;t_mask=H7_2_BK_MASK;H7_2_L1_B0=0u;H7_2_L1_B1=0u;H7_2_BK_MASK=0u;}else{T_BK0=H7_3_BK0;T_BK1=H7_3_BK1;T_BK2=H7_3_BK2;T_BK3=H7_3_BK3;t_mask=H7_3_BK_MASK;H7_3_L1_B0=0u;H7_3_L1_B1=0u;H7_3_BK_MASK=0u;}}u16 LY0=_n(T,0u),LY1=_n(T,1u),LY2=_n(T,2u),LY3=_n(T,3u);u16 LY4=_n(T,4u),LY5=_n(T,5u),LY6=_n(T,6u),LY7=_n(T,7u);u16 LY8=_n(T,8u),LY9=_n(T,9u),LY10=_n(T,10u),LY11=_n(T,11u);u16 LY12=_n(T,12u),LY13=_n(T,13u),LY14=_n(T,14u),LY15=_n(T,15u);u16 LY16=_n(T,16u),LY17=_n(T,17u),LY18=_n(T,18u),LY19=_n(T,19u);u16 LY20=_n(T,20u),LY21=_n(T,21u),LY22=_n(T,22u),LY23=_n(T,23u);u16 LY24=_n(T,24u);u16 LPAR=_n(T,26u);H7_DR.d23i=_n(T,25u);H7_DR.pl0=_n(T,27u);H7_DR.la0=_n(T,28u);H7_DR.la1=_n(T,29u);H7_DR.la2=_n(T,30u);H7_DR.la3=_n(T,31u);H7_DR.la4=UNPACK_BKT16_HI(T,0u);H7_DR.la5=UNPACK_BKT16_HI(T,1u);H7_DR.la6=UNPACK_BKT16_HI(T,2u);H7_DR.la7=UNPACK_BKT16_HI(T,3u);H7_DR.la8=UNPACK_BKT16_HI(T,4u);H7_DR.lc0=UNPACK_BKT16_HI(T,5u);H7_DR.lc1=UNPACK_BKT16_HI(T,6u);H7_DR.lc2=UNPACK_BKT16_HI(T,7u);u16 LVAL=a16(UNPACK_BKT16_V(T),expand_bk_mask4_to_16(t_mask));H7_DR.flpy=UNPACK_BKT16_VB(T,1u);u16 LMODE25=UNPACK_BKT16_VB(T,2u);H7_DR.vb3=UNPACK_BKT16_VB(T,3u);H7_DR.vb4=UNPACK_BKT16_VB(T,4u);H7_DR.vb5=UNPACK_BKT16_VB(T,5u);H7_DR.vb6=UNPACK_BKT16_VB(T,6u);H7_DR.vb7=UNPACK_BKT16_VB(T,7u);u16 m3_ok2=o16(o16(o16(LY7,LY8),o16(LY9,LY10)),o16(LY11,LY12));u16 m3_ok1=o16(LY6,m3_ok2);u16 m1_6=n16(LY6),b1=n16(LY6);u16 m1_7=x16(LY7,b1);b1=a16(n16(LY7),b1);u16 m1_8=x16(LY8,b1);b1=a16(n16(LY8),b1);u16 m1_9=x16(LY9,b1);b1=a16(n16(LY9),b1);u16 m1_10=x16(LY10,b1);b1=a16(n16(LY10),b1);u16 m1_11=x16(LY11,b1);b1=a16(n16(LY11),b1);u16 m1_12=x16(LY12,b1);u16 m2_7=n16(LY7),b2=n16(LY7);u16 m2_8=x16(LY8,b2);b2=a16(n16(LY8),b2);u16 m2_9=x16(LY9,b2);b2=a16(n16(LY9),b2);u16 m2_10=x16(LY10,b2);b2=a16(n16(LY10),b2);u16 m2_11=x16(LY11,b2);b2=a16(n16(LY11),b2);u16 m2_12=x16(LY12,b2);
#if H930_USE_D25
u16 d25_nocarry=n16(a16(a16(LY19,LY20),LY21));u16 d25_ok=a16(n16(LMODE25),d25_nocarry);u16 p19=n16(LY19),p20=x16(LY20,LY19),p21=x16(LY21,a16(LY19,LY20));
#else
(void)LMODE25;
#endif
u16 q22=n16(LY22),qb=n16(LY22);u16 q23=x16(LY23,qb);qb=a16(n16(LY23),qb);u16 q24=x16(LY24,qb);H7_S3B.ly0=LY0;H7_S3B.ly1=LY1;H7_S3B.ly2=LY2;H7_S3B.ly3=LY3;H7_S3B.ly4=LY4;H7_S3B.ly5=LY5;H7_S3B.ly6=LY6;H7_S3B.ly7=LY7;H7_S3B.ly8=LY8;H7_S3B.ly9=LY9;H7_S3B.ly13=LY13;H7_S3B.ly14=LY14;H7_S3B.ly15=LY15;H7_S3B.ly16=LY16;H7_S3B.ly18=LY18;H7_S3B.ly24=LY24;H7_S3B.lpar=LPAR;H7_DR.ly17=LY17;
#if H930_USE_D25
u16 val_passA_d25_0=a16(LVAL,n16(LMODE25));u16 val_passA_d25_1=a16(LVAL,LMODE25);u16 val_passB=a16(LVAL,d25_ok);u8 pass_rem=3u;u1 is_passB=0u;while((u1)(pass_rem&1u)){u16 base_val=select16(is_passB,val_passB,LVAL);if(nz16_u1(base_val)){H7_S3B.ly19=select16(is_passB,p19,LY19);H7_S3B.ly20=select16(is_passB,p20,LY20);H7_S3B.ly21=select16(is_passB,p21,LY21);
#if H930_USE_6C_S3B
H7_S3B.lval=base_val;h930_s3b_6c_eval(sub);u8 m3_rem=7u;u8 m3=0u;while((u1)(m3_rem&1u)){u1 is_m1=(u1)(m3==1u),is_m2=(u1)(m3==2u);u16 m3_mask=select16(is_m2,m3_ok2,select16(is_m1,m3_ok1,0xffffu));u16 c6=select16(is_m1,m1_6,LY6);u16 c7=select16(is_m2,m2_7,select16(is_m1,m1_7,LY7));u16 c8=select16(is_m2,m2_8,select16(is_m1,m1_8,LY8));u16 c9=select16(is_m2,m2_9,select16(is_m1,m1_9,LY9));u16 c10=select16(is_m2,m2_10,select16(is_m1,m1_10,LY10));u16 c11=select16(is_m2,m2_11,select16(is_m1,m1_11,LY11));u16 c12=select16(is_m2,m2_12,select16(is_m1,m1_12,LY12));u8 dtp_rem=3u;u1 dtp=0u;while((u1)(dtp_rem&1u)){u16 oa_raw=select16(is_m2,select16(dtp,H7_S3B.oa5,H7_S3B.oa4),select16(is_m1,select16(dtp,H7_S3B.oa3,H7_S3B.oa2),select16(dtp,H7_S3B.oa1,H7_S3B.oa0)));u16 oa_c=a16(oa_raw,m3_mask);h930_corner_t cv={c6,c7,c8,c9,c10,c11,c12,select16(dtp,q22,LY22),select16(dtp,q23,LY23),select16(dtp,q24,LY24),H7_SEL_OB6(0),H7_SEL_OB6(1),H7_SEL_OB6(2),H7_SEL_OB6(3),H7_SEL_OB6(4),H7_SEL_OB6(5),H7_SEL_OB6(6),H7_SEL_OB6(7),H7_SEL_OB6(8),H7_SEL_OB6(9),H7_SEL_OB6(10),H7_SEL_OB6(11),H7_SEL_OB6(12),H7_SEL_OB6(13),H7_SEL_OB6(14),H7_SEL_OB6(15),H7_SEL_OB6(16),H7_SEL_OB6(17),H7_SEL_OB6(18),H7_SEL_OB6(19),H7_SEL_OB6(20),H7_SEL_OB6(21),H7_SEL_OB6(22),H7_SEL_OB6(23),H7_SEL_OB6(24),H7_SEL_OB6(25),H7_SEL_OB6(26),H7_SEL_OB6(27),H7_SEL_OB6(28),H7_SEL_OB6(29),H7_SEL_OB6(30),H7_SEL_OB6(31)};u8 d25_rem=3u;u1 d25p=0u;while((u1)(d25_rem&1u)){if(o1(not1(is_passB),not1(d25p))){u16 any_c=select16(is_passB,oa_c,a16(oa_c,select16(d25p,val_passA_d25_1,val_passA_d25_0)));if(h930_drain_one_corner(any_c,m3,o1(is_passB,d25p),dtp,cv)){return 1u;}}d25p=not1(d25p);d25_rem>>=1u;}dtp=not1(dtp);dtp_rem>>=1u;}m3=add8(m3,1u);m3_rem>>=1u;}
#else
u8 m3_rem=7u;u8 m3=0u;while((u1)(m3_rem&1u)){u1 is_m1=(u1)(m3==1u),is_m2=(u1)(m3==2u);u16 m3_mask=select16(is_m2,m3_ok2,select16(is_m1,m3_ok1,0xffffu));u16 c_val=a16(base_val,m3_mask);if(nz16_u1(c_val)){u16 c6=select16(is_m1,m1_6,LY6);u16 c7=select16(is_m2,m2_7,select16(is_m1,m1_7,LY7));u16 c8=select16(is_m2,m2_8,select16(is_m1,m1_8,LY8));u16 c9=select16(is_m2,m2_9,select16(is_m1,m1_9,LY9));u16 c10=select16(is_m2,m2_10,select16(is_m1,m1_10,LY10));u16 c11=select16(is_m2,m2_11,select16(is_m1,m1_11,LY11));u16 c12=select16(is_m2,m2_12,select16(is_m1,m1_12,LY12));H7_S3B.ly6=c6;H7_S3B.ly7=c7;H7_S3B.ly8=c8;H7_S3B.ly9=c9;H7_S3B.lval=c_val;h930_s3b_2c_eval(sub);u8 dtp_rem=3u;u1 dtp=0u;while((u1)(dtp_rem&1u)){u16 oa_c=select16(dtp,H7_S3B.oa1,H7_S3B.oa0);h930_corner_t cv={c6,c7,c8,c9,c10,c11,c12,select16(dtp,q22,LY22),select16(dtp,q23,LY23),select16(dtp,q24,LY24),H7_SEL_OB2(0),H7_SEL_OB2(1),H7_SEL_OB2(2),H7_SEL_OB2(3),H7_SEL_OB2(4),H7_SEL_OB2(5),H7_SEL_OB2(6),H7_SEL_OB2(7),H7_SEL_OB2(8),H7_SEL_OB2(9),H7_SEL_OB2(10),H7_SEL_OB2(11),H7_SEL_OB2(12),H7_SEL_OB2(13),H7_SEL_OB2(14),H7_SEL_OB2(15),H7_SEL_OB2(16),H7_SEL_OB2(17),H7_SEL_OB2(18),H7_SEL_OB2(19),H7_SEL_OB2(20),H7_SEL_OB2(21),H7_SEL_OB2(22),H7_SEL_OB2(23),H7_SEL_OB2(24),H7_SEL_OB2(25),H7_SEL_OB2(26),H7_SEL_OB2(27),H7_SEL_OB2(28),H7_SEL_OB2(29),H7_SEL_OB2(30),H7_SEL_OB2(31)};u8 d25_rem=3u;u1 d25p=0u;while((u1)(d25_rem&1u)){if(o1(not1(is_passB),not1(d25p))){u16 any_c=select16(is_passB,oa_c,a16(oa_c,select16(d25p,val_passA_d25_1,val_passA_d25_0)));if(h930_drain_one_corner(any_c,m3,o1(is_passB,d25p),dtp,cv)){return 1u;}}d25p=not1(d25p);d25_rem>>=1u;}dtp=not1(dtp);dtp_rem>>=1u;}}m3=add8(m3,1u);m3_rem>>=1u;}
#endif
}is_passB=not1(is_passB);pass_rem>>=1u;}
#else
if(nz16_u1(LVAL)){H7_S3B.ly19=LY19;H7_S3B.ly20=LY20;H7_S3B.ly21=LY21;H7_S3B.lval=LVAL;h930_s3b_6c_eval(sub);u8 m3_rem=7u;u8 m3=0u;while((u1)(m3_rem&1u)){u1 is_m1=(u1)(m3==1u),is_m2=(u1)(m3==2u);u16 m3_mask,c6,c7,c8,c9,c10,c11,c12;if(is_m2){m3_mask=m3_ok2;c6=LY6;c7=m2_7;c8=m2_8;c9=m2_9;c10=m2_10;c11=m2_11;c12=m2_12;}else if(is_m1){m3_mask=m3_ok1;c6=m1_6;c7=m1_7;c8=m1_8;c9=m1_9;c10=m1_10;c11=m1_11;c12=m1_12;}else{m3_mask=0xffffu;c6=LY6;c7=LY7;c8=LY8;c9=LY9;c10=LY10;c11=LY11;c12=LY12;}u8 dtp_rem=3u;u1 dtp=0u;while((u1)(dtp_rem&1u)){u16 oa_raw;h930_corner_t cv;cv.dy6=c6;cv.dy7=c7;cv.dy8=c8;cv.dy9=c9;cv.dy10=c10;cv.dy11=c11;cv.dy12=c12;if(!dtp){cv.dy22=LY22;cv.dy23=LY23;cv.dy24=LY24;}else{cv.dy22=q22;cv.dy23=q23;cv.dy24=q24;}if(is_m2){if(!dtp){oa_raw=H7_S3B.oa4;_CO(4)}else{oa_raw=H7_S3B.oa5;_CO(5)}}else if(is_m1){if(!dtp){oa_raw=H7_S3B.oa2;_CO(2)}else{oa_raw=H7_S3B.oa3;_CO(3)}}else{if(!dtp){oa_raw=H7_S3B.oa0;_CO(0)}else{oa_raw=H7_S3B.oa1;_CO(1)}}u16 oa_c=a16(oa_raw,m3_mask);if(h930_drain_one_corner(oa_c,m3,0u,dtp,cv)){return 1u;}dtp=not1(dtp);dtp_rem>>=1u;}m3=add8(m3,1u);m3_rem>>=1u;}}
#endif
return 0u;}
#undef H7_SEL_OB6
#undef H7_SEL_OB2
_k void commit_h7_bank(blk41x4_t blk){u8 sub=H7_SUB_CUR;if(!((u1)((sub>>1u)&1u))){if(!((u1)(sub&1u))){if(!(H7_0_BK_MASK&1u)){H7_0_BK0=blk;}else if(!(H7_0_BK_MASK&2u)){H7_0_BK1=blk;}else if(!(H7_0_BK_MASK&4u)){H7_0_BK2=blk;}else{H7_0_BK3=blk;}H7_0_BK_MASK=(u8)((H7_0_BK_MASK<<1u)|1u);}else{if(!(H7_1_BK_MASK&1u)){H7_1_BK0=blk;}else if(!(H7_1_BK_MASK&2u)){H7_1_BK1=blk;}else if(!(H7_1_BK_MASK&4u)){H7_1_BK2=blk;}else{H7_1_BK3=blk;}H7_1_BK_MASK=(u8)((H7_1_BK_MASK<<1u)|1u);}}else{if(!((u1)(sub&1u))){if(!(H7_2_BK_MASK&1u)){H7_2_BK0=blk;}else if(!(H7_2_BK_MASK&2u)){H7_2_BK1=blk;}else if(!(H7_2_BK_MASK&4u)){H7_2_BK2=blk;}else{H7_2_BK3=blk;}H7_2_BK_MASK=(u8)((H7_2_BK_MASK<<1u)|1u);}else{if(!(H7_3_BK_MASK&1u)){H7_3_BK0=blk;}else if(!(H7_3_BK_MASK&2u)){H7_3_BK1=blk;}else if(!(H7_3_BK_MASK&4u)){H7_3_BK2=blk;}else{H7_3_BK3=blk;}H7_3_BK_MASK=(u8)((H7_3_BK_MASK<<1u)|1u);}}}_l u1 push_h7_raw(lane41_t lane){u1 b22=(u1)((lane.lo>>22u)&1u);u1 b23=(u1)((lane.lo>>23u)&1u);if(!b22){if(!b23){if(!H7_0_L1_B1){if(!H7_0_L1_B0){H7_0_L1_P0=lane;H7_0_L1_B0=1u;}else{H7_0_L1_P1=lane;H7_0_L1_B0=0u;H7_0_L1_B1=1u;}}else{if(!H7_0_L1_B0){H7_0_L1_P2=lane;H7_0_L1_B0=1u;}else{H7_0_L1_B0=0u;H7_0_L1_B1=0u;H7_SUB_CUR=0u;commit_h7_bank(blk41x4_mk4(H7_0_L1_P0,H7_0_L1_P1,H7_0_L1_P2,lane));if((u1)((H7_0_BK_MASK>>3u)&1u)){if(flush_h7_u16()){return 1u;}}}}}else{if(!H7_1_L1_B1){if(!H7_1_L1_B0){H7_1_L1_P0=lane;H7_1_L1_B0=1u;}else{H7_1_L1_P1=lane;H7_1_L1_B0=0u;H7_1_L1_B1=1u;}}else{if(!H7_1_L1_B0){H7_1_L1_P2=lane;H7_1_L1_B0=1u;}else{H7_1_L1_B0=0u;H7_1_L1_B1=0u;H7_SUB_CUR=1u;commit_h7_bank(blk41x4_mk4(H7_1_L1_P0,H7_1_L1_P1,H7_1_L1_P2,lane));if((u1)((H7_1_BK_MASK>>3u)&1u)){if(flush_h7_u16()){return 1u;}}}}}}else{if(!b23){if(!H7_2_L1_B1){if(!H7_2_L1_B0){H7_2_L1_P0=lane;H7_2_L1_B0=1u;}else{H7_2_L1_P1=lane;H7_2_L1_B0=0u;H7_2_L1_B1=1u;}}else{if(!H7_2_L1_B0){H7_2_L1_P2=lane;H7_2_L1_B0=1u;}else{H7_2_L1_B0=0u;H7_2_L1_B1=0u;H7_SUB_CUR=2u;commit_h7_bank(blk41x4_mk4(H7_2_L1_P0,H7_2_L1_P1,H7_2_L1_P2,lane));if((u1)((H7_2_BK_MASK>>3u)&1u)){if(flush_h7_u16()){return 1u;}}}}}else{if(!H7_3_L1_B1){if(!H7_3_L1_B0){H7_3_L1_P0=lane;H7_3_L1_B0=1u;}else{H7_3_L1_P1=lane;H7_3_L1_B0=0u;H7_3_L1_B1=1u;}}else{if(!H7_3_L1_B0){H7_3_L1_P2=lane;H7_3_L1_B0=1u;}else{H7_3_L1_B0=0u;H7_3_L1_B1=0u;H7_SUB_CUR=3u;commit_h7_bank(blk41x4_mk4(H7_3_L1_P0,H7_3_L1_P1,H7_3_L1_P2,lane));if((u1)((H7_3_BK_MASK>>3u)&1u)){if(flush_h7_u16()){return 1u;}}}}}}return 0u;}_k u1 flush_partial_if_nonempty(void){lane41_t lz=lane41_zero();if(o1(H7_0_L1_B0,H7_0_L1_B1)){lane41_t w0=H7_0_L1_P0,w1=select_lane41(H7_0_L1_B1,H7_0_L1_P1,lz),w2=select_lane41(a1(H7_0_L1_B1,H7_0_L1_B0),H7_0_L1_P2,lz);H7_0_L1_B0=0u;H7_0_L1_B1=0u;H7_SUB_CUR=0u;commit_h7_bank(blk41x4_mk4(w0,w1,w2,lz));}if(nz8_u1(H7_0_BK_MASK)){H7_SUB_CUR=0u;if(flush_h7_u16()){return 1u;}}if(o1(H7_1_L1_B0,H7_1_L1_B1)){lane41_t w0=H7_1_L1_P0,w1=select_lane41(H7_1_L1_B1,H7_1_L1_P1,lz),w2=select_lane41(a1(H7_1_L1_B1,H7_1_L1_B0),H7_1_L1_P2,lz);H7_1_L1_B0=0u;H7_1_L1_B1=0u;H7_SUB_CUR=1u;commit_h7_bank(blk41x4_mk4(w0,w1,w2,lz));}if(nz8_u1(H7_1_BK_MASK)){H7_SUB_CUR=1u;if(flush_h7_u16()){return 1u;}}if(o1(H7_2_L1_B0,H7_2_L1_B1)){lane41_t w0=H7_2_L1_P0,w1=select_lane41(H7_2_L1_B1,H7_2_L1_P1,lz),w2=select_lane41(a1(H7_2_L1_B1,H7_2_L1_B0),H7_2_L1_P2,lz);H7_2_L1_B0=0u;H7_2_L1_B1=0u;H7_SUB_CUR=2u;commit_h7_bank(blk41x4_mk4(w0,w1,w2,lz));}if(nz8_u1(H7_2_BK_MASK)){H7_SUB_CUR=2u;if(flush_h7_u16()){return 1u;}}if(o1(H7_3_L1_B0,H7_3_L1_B1)){lane41_t w0=H7_3_L1_P0,w1=select_lane41(H7_3_L1_B1,H7_3_L1_P1,lz),w2=select_lane41(a1(H7_3_L1_B1,H7_3_L1_B0),H7_3_L1_P2,lz);H7_3_L1_B0=0u;H7_3_L1_B1=0u;H7_SUB_CUR=3u;commit_h7_bank(blk41x4_mk4(w0,w1,w2,lz));}if(nz8_u1(H7_3_BK_MASK)){H7_SUB_CUR=3u;if(flush_h7_u16()){return 1u;}}return 0u;}
#define FA_BIT(A,B,C_IN,I,S_OUT,C_OUT) do { u1 _ai=(u1)(((A)>>(I))&1u),_bi=(u1)(((B)>>(I))&1u),_p=x1(_ai,_bi);(S_OUT)=x1(_p,(C_IN));(C_OUT)=o1(a1(_ai,_bi),a1(_p,(C_IN)));} while (0)
#define FA_TOP(A,B,C_IN,I,S_OUT) do { u1 _ai=(u1)(((A)>>(I))&1u),_bi=(u1)(((B)>>(I))&1u);(S_OUT)=x1(x1(_ai,_bi),(C_IN));} while (0)
#define ADD26_PACK(A,B,CIN,OUT_V) do { \
u1 _c=(CIN),_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24,_s25;\
FA_BIT(A,B,_c,0u,_s0,_c);FA_BIT(A,B,_c,1u,_s1,_c);FA_BIT(A,B,_c,2u,_s2,_c);FA_BIT(A,B,_c,3u,_s3,_c);FA_BIT(A,B,_c,4u,_s4,_c);\
FA_BIT(A,B,_c,5u,_s5,_c);FA_BIT(A,B,_c,6u,_s6,_c);FA_BIT(A,B,_c,7u,_s7,_c);FA_BIT(A,B,_c,8u,_s8,_c);FA_BIT(A,B,_c,9u,_s9,_c);\
FA_BIT(A,B,_c,10u,_s10,_c);FA_BIT(A,B,_c,11u,_s11,_c);FA_BIT(A,B,_c,12u,_s12,_c);FA_BIT(A,B,_c,13u,_s13,_c);FA_BIT(A,B,_c,14u,_s14,_c);\
FA_BIT(A,B,_c,15u,_s15,_c);FA_BIT(A,B,_c,16u,_s16,_c);FA_BIT(A,B,_c,17u,_s17,_c);FA_BIT(A,B,_c,18u,_s18,_c);FA_BIT(A,B,_c,19u,_s19,_c);\
FA_BIT(A,B,_c,20u,_s20,_c);FA_BIT(A,B,_c,21u,_s21,_c);FA_BIT(A,B,_c,22u,_s22,_c);FA_BIT(A,B,_c,23u,_s23,_c);FA_BIT(A,B,_c,24u,_s24,_c);\
FA_TOP(A,B,_c,25u,_s25);\
(OUT_V)=pack32_u1(_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24,_s25,0u,0u,0u,0u,0u,0u);\
}while(0)
#define ADD25_PACK(A,B,CIN,OUT_V) do { \
u1 _c=(CIN),_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24;\
FA_BIT(A,B,_c,0u,_s0,_c);FA_BIT(A,B,_c,1u,_s1,_c);FA_BIT(A,B,_c,2u,_s2,_c);FA_BIT(A,B,_c,3u,_s3,_c);FA_BIT(A,B,_c,4u,_s4,_c);\
FA_BIT(A,B,_c,5u,_s5,_c);FA_BIT(A,B,_c,6u,_s6,_c);FA_BIT(A,B,_c,7u,_s7,_c);FA_BIT(A,B,_c,8u,_s8,_c);FA_BIT(A,B,_c,9u,_s9,_c);\
FA_BIT(A,B,_c,10u,_s10,_c);FA_BIT(A,B,_c,11u,_s11,_c);FA_BIT(A,B,_c,12u,_s12,_c);FA_BIT(A,B,_c,13u,_s13,_c);FA_BIT(A,B,_c,14u,_s14,_c);\
FA_BIT(A,B,_c,15u,_s15,_c);FA_BIT(A,B,_c,16u,_s16,_c);FA_BIT(A,B,_c,17u,_s17,_c);FA_BIT(A,B,_c,18u,_s18,_c);FA_BIT(A,B,_c,19u,_s19,_c);\
FA_BIT(A,B,_c,20u,_s20,_c);FA_BIT(A,B,_c,21u,_s21,_c);FA_BIT(A,B,_c,22u,_s22,_c);FA_BIT(A,B,_c,23u,_s23,_c);\
FA_TOP(A,B,_c,24u,_s24);\
(OUT_V)=pack32_u1(_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24,0u,0u,0u,0u,0u,0u,0u);\
}while(0)
_l u1 push_bb6_univ_branchless(u32 a0s0,u32 c01,u32 ca1,u32 c45,u16 idx9){u32 e0s0=add32(a0s0,CV_CUR.ce0);u32 s0a=S0_c(a0s0),s1e=S1_c(e0s0);u32 mja0=x32(a32(a0s0,c01),ca1);u32 che0=x32(a32(e0s0,c45),CV_CUR.cv5);u32 base=sub32(add32(add32(CUR_CV_CX0_F0,mja0),che0),a0s0);u1 am=(u1)((a0s0>>30u)&1u),em=(u1)((e0s0>>30u)&1u);u1 _bx0=x1((u1)(base&1u),(u1)(s0a&1u)),_cb1=o1(a1((u1)(base&1u),(u1)(s0a&1u)),a1((u1)(s1e&1u),_bx0));u1 _bx1=x1((u1)((base>>1u)&1u),(u1)((s0a>>1u)&1u)),_sb1=x1(_bx1,(u1)((s1e>>1u)&1u)),_cb2=o1(a1((u1)((base>>1u)&1u),(u1)((s0a>>1u)&1u)),a1((u1)((s1e>>1u)&1u),_bx1));u1 _bx2=x1((u1)((base>>2u)&1u),(u1)((s0a>>2u)&1u)),_sb2=x1(_bx2,(u1)((s1e>>2u)&1u)),_cb3=o1(a1((u1)((base>>2u)&1u),(u1)((s0a>>2u)&1u)),a1((u1)((s1e>>2u)&1u),_bx2));u1 _bx3=x1((u1)((base>>3u)&1u),(u1)((s0a>>3u)&1u)),_sb3=x1(_bx3,(u1)((s1e>>3u)&1u)),_cb4=o1(a1((u1)((base>>3u)&1u),(u1)((s0a>>3u)&1u)),a1((u1)((s1e>>3u)&1u),_bx3));u1 _bx4=x1((u1)((base>>4u)&1u),(u1)((s0a>>4u)&1u)),_sb4=x1(_bx4,(u1)((s1e>>4u)&1u)),_cb5=o1(a1((u1)((base>>4u)&1u),(u1)((s0a>>4u)&1u)),a1((u1)((s1e>>4u)&1u),_bx4));u1 _rc=a1(_sb1,_cb1);u1 _p2=x1(_sb2,_cb2);_rc=o1(a1(_sb2,_cb2),a1(_p2,_rc));u1 _p3=x1(_sb3,_cb3);_rc=o1(a1(_sb3,_cb3),a1(_p3,_rc));u1 _p4=x1(_sb4,_cb4);_rc=o1(a1(_sb4,_cb4),a1(_p4,_rc));u1 b5=(u1)((base>>5u)&1u),a5=(u1)((s0a>>5u)&1u),e5=(u1)((s1e>>5u)&1u);u1 ba5x=x1(b5,a5),ba5g=a1(b5,a5);u1 par=x1(x1(ba5x,e5),x1(_cb5,_rc));u1 _pa_m=a1(par,not1(am)),_pe_m=a1(par,not1(em));u1 e5_p=x1(e5,par),cb6=o1(ba5g,a1(e5_p,ba5x)),s5_0=x1(ba5x,e5_p),rc6=o1(a1(_cb5,_rc),a1(s5_0,x1(_cb5,_rc)));u32 sA6=s0a>>6u,sE6=s1e>>6u;u1 sA9=x1((u1)((sA6>>3u)&1u),_pa_m),sA18=x1((u1)((sA6>>12u)&1u),_pa_m),sA29=x1((u1)((sA6>>23u)&1u),_pa_m);sA6=(sA6&0xff3fe7f3u)|((u32)x1((u1)((sA6>>2u)&1u),par)<<2u)|((u32)sA9<<3u)|((u32)x1((u1)((sA6>>11u)&1u),par)<<11u)|((u32)sA18<<12u)|((u32)x1((u1)((sA6>>22u)&1u),par)<<22u)|((u32)sA29<<23u);u1 sE6b=x1((u1)(sE6&1u),_pe_m),sE20=x1((u1)((sE6>>14u)&1u),_pe_m),sE25=x1((u1)((sE6>>19u)&1u),_pe_m);sE6=(sE6&0xfff39ffeu)|(u32)sE6b|((u32)x1((u1)((sE6>>13u)&1u),par)<<13u)|((u32)sE20<<14u)|((u32)x1((u1)((sE6>>18u)&1u),par)<<18u)|((u32)sE25<<19u);u32 _tA6,XvA6_raw,_tB6;ADD26_PACK(base>>6u,sA6,cb6,_tA6);ADD26_PACK(_tA6,sE6,rc6,XvA6_raw);u32 d_BA6=1u|((u32)sE6b<<1u)|((u32)sE6b<<2u)|((u32)not1(sE6b)<<3u)|((u32)sA9<<4u)|((u32)sA9<<5u)|((u32)sA9<<6u)|((u32)sA9<<7u)|((u32)sA9<<8u)|((u32)sA9<<9u)|((u32)sA9<<10u)|((u32)sA9<<11u)|((u32)not1(sA9)<<12u)|((u32)sA18<<13u)|((u32)not1(sA18)<<14u)|((u32)sE20<<15u)|((u32)sE20<<16u)|((u32)sE20<<17u)|((u32)sE20<<18u)|((u32)not1(sE20)<<19u)|((u32)sE25<<20u)|((u32)sE25<<21u)|((u32)sE25<<22u)|((u32)not1(sE25)<<23u)|((u32)sA29<<24u)|((u32)sA29<<25u);ADD25_PACK(XvA6_raw>>1u,d_BA6>>1u,(u1)(XvA6_raw&1u),_tB6);u32 XvB6_raw=(u32)not1((u1)(XvA6_raw&1u))|(_tB6<<1u);u1 pf30=a1(par,CUR_CV_FLIP30),a30_r=(u1)((XvA6_raw>>24u)&1u),b30_r=(u1)((XvB6_raw>>24u)&1u);u32 yA25=(XvA6_raw&0x00ffffffu)|((u32)x1(a30_r,pf30)<<24u);u32 yB25=(XvB6_raw&0x00ffffffu)|((u32)x1(b30_r,pf30)<<24u);u8 pl_rem=3u;u1 pl0=0u;while((u1)(pl_rem&1u)){u32 y_cur;if(!pl0){y_cur=yA25;}else{y_cur=yB25;}u1 y17=(u1)((y_cur>>17u)&1u);u8 d23_rem=3u;u1 d23i=0u;while((u1)(d23_rem&1u)){if(o1(not1(d23i),not1(y17))){u32 y_d=y_cur;if(d23i){y_d=a32(sub32(y_cur,1u<<17u),0x1ffffffu);}u1 flp=a1(not1(d23i),y17);
#if H930_USE_D25
u1 need_c=a1(a1((u1)((y_d>>19u)&1u),(u1)((y_d>>20u)&1u)),(u1)((y_d>>21u)&1u));u8 c_rem=3u;u1 m25=0u;while((u1)(c_rem&1u)){if(o1(not1(m25),need_c)){u32 y_p=y_d;if(m25){y_p=a32(add32(y_d,1u<<19u),0x1ffffffu);}if(push_h7_raw(pack_lane41_h7(y_p,d23i,par,pl0,idx9,BATCH_SLOT,flp,m25))){return 1u;}}m25=not1(m25);c_rem>>=1u;}
#else
if(push_h7_raw(pack_lane41_h7(y_d,d23i,par,pl0,idx9,BATCH_SLOT,flp,0u))){return 1u;}
#endif
}d23i=not1(d23i);d23_rem>>=1u;}pl0=not1(pl0);pl_rem>>=1u;}return 0u;}_l u1 push_s1_10a_all8(u32 c01,u32 ca1,u32 c45){for(u8 bi=0u;bi<8u;bi=add8(bi,1u)){u64 bm;u1 b0=(u1)(bi&1u),b1=(u1)((bi>>1u)&1u),b2=(u1)((bi>>2u)&1u);if(!b2){if(!b1){if(!b0){bm=S1_OUT_0;}else{bm=S1_OUT_1;}}else{if(!b0){bm=S1_OUT_2;}else{bm=S1_OUT_3;}}}else{if(!b1){if(!b0){bm=S1_OUT_4;}else{bm=S1_OUT_5;}}else{if(!b0){bm=S1_OUT_6;}else{bm=S1_OUT_7;}}}for(u8 yb=0u;yb<8u;yb=add8(yb,1u)){u8 wb=(u8)bm;bm>>=8u;while(nz8_u1(wb)){u8 ln=ctz8_u1(wb);wb=a8(wb,sub8(wb,1u));_r(PUSH,return 1u);STAT_INC(s1_pushes);u16 idx9=(u16)(((u16)bi<<6u)|((u16)yb<<3u)|(u16)ln);u32 pw0=pat_wire_10a_p(idx9,0u);if(push_bb6_univ_branchless(sub32(CV_CUR.c9,pw0),c01,ca1,c45,idx9)){return 1u;}{u1 _bd=0u;GET_CV_DONE(BATCH_SLOT,_bd);if(_bd){return 0u;}}}}}return 0u;}NOINLINE void v86_startup_init(void){S1_W14=s1_c(V86_CORE_W14);S1_W15=s1_c(V86_CORE_W15);C_BASE=sub32(sub32(add32(sub32(sub32(V86_CORE_E9,V86_CORE_A5),V86_CORE_A5),S0_c(V86_CORE_A4)),S1_c(V86_CORE_E8)),0x12835b01u);E7_BASE=sub32(sub32(V86_CORE_A7,S0_c(V86_CORE_A6)),maj32_c(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));C_E6_BASE=sub32(V86_CORE_A6,S0_c(V86_CORE_A5));C_W11=sub32(sub32(sub32(sub32(V86_CORE_E11,V86_CORE_A7),S1_c(V86_CORE_E10)),ch32_c(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);CA3_BASE=sub32(C_W11,E7_BASE);C18_BASE=add32(s1_c(V86_CORE_G16),CA3_BASE);C_KP_BASE=sub32(sub32(sub32(V86_CORE_E10,V86_CORE_A6),S1_c(V86_CORE_E9)),0x243185beu);C_G17=sub32(V86_CORE_G17,S1_W15);CONST_C9=add32(sub32(V86_CORE_G16,S1_W14),0x428a2f98u);CONST_CX0=sub32(sub32(0x71374491u,C_BASE),V86_F0_TWIN_0);CONST_IVE_K38=add32((u32)IV_256.w2,0x81c2c92eu);CONST_IVA_K38=add32((u32)IV_256.w0,0x81c2c92eu);u64 m0=0ULL,m1=0ULL,m2=0ULL,m3=0ULL,m4=0ULL,m5=0ULL;for(u32 ln=0u;ln<64u;ln=add32(ln,1u)){if(!((ln>>0u)&1u)){m0|=(1ULL<<ln);}if(!((ln>>1u)&1u)){m1|=(1ULL<<ln);}if(!((ln>>2u)&1u)){m2|=(1ULL<<ln);}if(!((ln>>3u)&1u)){m3|=(1ULL<<ln);}if(!((ln>>4u)&1u)){m4|=(1ULL<<ln);}if(!((ln>>5u)&1u)){m5|=(1ULL<<ln);}}NL64_0=m0;NL64_1=m1;NL64_2=m2;NL64_3=m3;NL64_4=m4;NL64_5=m5;}NOINLINE int v86_run_online_window(void){STOP_IS_FOUND=0u;CNT_S1_SLW=0u;CNT_FL_H7=0u;CNT_S3_KP=0u;CNT_F10_HIT=0u;CNT_S18_CHK=0u;CNT_G1=0u;INIT_RIP8(PUSH,40136u,24u);INIT_RIP8(BM,2816u,769u);INIT_RIP8(RU4S2,1392u,128u);INIT_RIP8(D19,424u,16u);INIT_RIP8(F9,7960u,15u);INIT_RIP8(CLAW,7960u,15u);
#define _RI(T) INIT_RIP8(F25_##T,48416u,544u);INIT_RIP8(B25_##T,15456u,279u);INIT_RIP8(F29_##T,12104u,136u);
_RI(000)_RI(001)_RI(010)_RI(011)_RI(100)_RI(101)_RI(110)_RI(111)INIT_RIP8(S2Y,7104u,136u);INIT_RIP8(F10PRE,1888u,17u);INIT_RIP8(S3LANE,39960u,15u);INIT_RIP8(S3MASK,29808u,47u);INIT_RIP8(R17_NC,37248u,7u);INIT_RIP8(R17_FB,37248u,7u);
#ifdef V86_ENABLE_STATS
G_STATS=(v86_stats_t){0};
#endif
H7_SUB_CUR=0u;S2C_CUR_DONE=0u;H7_0_L1_B0=0u;H7_0_L1_B1=0u;H7_0_BK_MASK=0u;H7_1_L1_B0=0u;H7_1_L1_B1=0u;H7_1_BK_MASK=0u;H7_2_L1_B0=0u;H7_2_L1_B1=0u;H7_2_BK_MASK=0u;H7_3_L1_B0=0u;H7_3_L1_B1=0u;H7_3_BK_MASK=0u;BATCH_SLOT=0u;u256_t b0_lo,b0_hi;independent_uniform_random256(&b0_lo);independent_uniform_random256(&b0_hi);init_b0_prefix15_reg(b0_lo,b0_hi);W15_BASE=(u32)(b0_hi.w3>>32u);CUR_CVI=0u;for(u32 batch=0u;batch<(V86_W_CV_WIN>>8u);batch=add32(batch,1u)){u32 base_cvi=batch<<8u;BATCH_BASE_CVI=base_cvi;for(u16 slot16=0u;slot16<256u;slot16=add16(slot16,1u)){u8 slot=(u8)slot16;BATCH_SLOT=slot;u32 cvi=base_cvi|(u32)slot;u32 w15=add32(W15_BASE,cvi);u256_t cvw=compress39_b0_w15_reg(w15);CV_CUR.cv0=(u32)cvw.w0;CV_CUR.cv1=(u32)(cvw.w0>>32u);CV_CUR.cv2=(u32)cvw.w1;CV_B0_CUR.cv3=(u32)(cvw.w1>>32u);CV_CUR.cv4=(u32)cvw.w2;CV_CUR.cv5=(u32)(cvw.w2>>32u);CV_B0_CUR.cv6=(u32)cvw.w3;CV_B0_CUR.cv7=(u32)(cvw.w3>>32u);u32 sm0=add32(S0_c(CV_CUR.cv0),maj32_c(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2));CV_CUR.ce0=sub32(CV_B0_CUR.cv3,sm0);CV_CUR.c9=add32(add32(add32(add32(CONST_C9,CV_B0_CUR.cv7),S1_c(CV_CUR.cv4)),ch32_c(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6)),sm0);CV_CUR.ch0=sub32(n32(CV_B0_CUR.cv6),0x71374490u);CUR_CV_CX0_F0=add32(add32(CV_CUR.c9,CV_B0_CUR.cv6),CONST_CX0);CV_CUR.done=0u;CUR_CVI=cvi;STORE_CV_SLOT_CONST(slot,CV_CUR,CV_B0_CUR);u32 c01=x32(CV_CUR.cv0,CV_CUR.cv1),ca1=a32(CV_CUR.cv0,CV_CUR.cv1),c45=x32(CV_CUR.cv4,CV_CUR.cv5);CUR_CV_FLIP30=not1(x1((u1)((c01>>30u)&1u),(u1)((c45>>30u)&1u)));u1 p10=a1(a1((u1)((CV_CUR.c9>>10u)&1u),(u1)((CV_CUR.c9>>11u)&1u)),(u1)((CV_CUR.c9>>12u)&1u));u8 a10b=(u8)((CV_CUR.c9>>10u)&0xfu);u1 a10e=a1(p10,(u1)((CV_CUR.c9>>13u)&1u));u8 S10s=add8(a10b,(u8)((CV_CUR.ce0>>10u)&0xfu));u1 p19_old=a1(a1((u1)((CV_CUR.c9>>19u)&1u),(u1)((CV_CUR.c9>>20u)&1u)),(u1)((CV_CUR.c9>>21u)&1u));u16 Sh=add16((u16)((CV_CUR.c9>>19u)&0x7ffu),(u16)((CV_CUR.ce0>>19u)&0x7ffu));u8 lo6=(u8)(Sh&0x3fu),hi5=(u8)((Sh>>6u)&0x1fu);u1 c1718=a1((u1)((CV_CUR.c9>>18u)&1u),(u1)((CV_CUR.c9>>17u)&1u));u1 q_lo6=a1(a1(a1(a1((u1)((lo6>>1u)&1u),(u1)((lo6>>2u)&1u)),(u1)((lo6>>3u)&1u)),(u1)((lo6>>4u)&1u)),(u1)((lo6>>5u)&1u));u1 pg_old=q_lo6;u1 pg_10a=a1(q_lo6,o1((u1)(lo6&1u),c1718));u1 slw=o1(o1(p10,a10e),o1(a1(p19_old,c1718),pg_10a));if(slw){if(CNT_S1_SLW>=V86_CAP_S1_SLW){STAT_INC(cap_aborts);return V86_CAP_ABORT;}CNT_S1_SLW=add32(CNT_S1_SLW,1u);STAT_INC(s1_slow);s1_10a_d18_d17_u64_slow(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,p10,a10e,S10s,p19_old,pg_old,lo6,hi5);}else{s1_10a_d18_d17_u64_fast(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,S10s,hi5);}STAT_INC(cvs_run);if(push_s1_10a_all8(c01,ca1,c45)){if(STOP_IS_FOUND){return V86_FOUND;}return V86_CAP_ABORT;}}if(flush_partial_if_nonempty()){if(STOP_IS_FOUND){return V86_FOUND;}return V86_CAP_ABORT;}}return V86_NOT_FOUND;}static void store_u32_be(uint8_t*dst,u32 v){dst[0]=(uint8_t)(v>>24u);dst[1]=(uint8_t)(v>>16u);dst[2]=(uint8_t)(v>>8u);dst[3]=(uint8_t)(v);}static void store_u256_be(uint8_t*dst,u256_t w){store_u32_be(dst+0,(u32)(w.w0));store_u32_be(dst+4,(u32)(w.w0>>32u));store_u32_be(dst+8,(u32)(w.w1));store_u32_be(dst+12,(u32)(w.w1>>32u));store_u32_be(dst+16,(u32)(w.w2));store_u32_be(dst+20,(u32)(w.w2>>32u));store_u32_be(dst+24,(u32)(w.w3));store_u32_be(dst+28,(u32)(w.w3>>32u));}NOINLINE int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]){v86_startup_init();u256_t win=u256_zero();while(uorder256_lt(win,G_WIN_256)){int rc=v86_run_online_window();if(rc==V86_FOUND){store_u256_be(out_m0+0,OUTBUF_0);store_u256_be(out_m0+32,OUTBUF_1);store_u256_be(out_m0+64,OUTBUF_2);store_u256_be(out_m0+96,OUTBUF_3);store_u256_be(out_m1+0,OUTBUF_4);store_u256_be(out_m1+32,OUTBUF_5);store_u256_be(out_m1+64,OUTBUF_6);store_u256_be(out_m1+96,OUTBUF_7);return V86_FOUND;}win=add256(win,1ULL);}return V86_NOT_FOUND;}
#ifdef V86_ENABLE_STATS
NOINLINE void v86_get_stats(v86_stats_t*out){if(out){*out=G_STATS;}}
#endif

```
## Appendix B (`h930_appB_3g_d3.c`, `3,809 B`, `0dfd7c3b53bbf1f355a4e0927a3c5d345077e0be3a494037afe9b73288942484`)
```c
/* Appendix B: Unified ELF Glue & Exhibited Direct-Component Control Circuits (R39_DC_H931_D3 Hit7_EL8SWAP) */
#include <stdint.h>
typedef uint64_t u64; typedef uint8_t u8;
extern u64 V86_ADV_MEM64[24];
extern int v86_find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]);
int find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]) { return v86_find_sha256_r39_collision(out_m0, out_m1); }

/* 1. cfg_1hot_online: 1 AND + 1 XOR + 1 OR = 3 gates/decision exact (fanout<=2, no NOT gate needed; R-2705f0c4 / e4d076e9). */
static inline u8 cfg_decision_cell_3g(u8 cur, u8 cond, u8 *t_en, u8 *f_en, u8 m_a, u8 m_b) {
 u8 t = (u8)(cur & cond);
 *t_en = t;
 *f_en = (u8)(cur ^ t);
 return (u8)(m_a | m_b);
}

/* 2. cfg_scalar_wemux_online: 1 XOR + 1 AND + 1 XOR = 3 gates/bit exact 2:1 mux. */
static inline u8 wemux_bit_3g(u8 we, u8 nw, u8 old) {
 return (u8)(old ^ (we & (u8)(nw ^ old)));
}
/* 2b. wemux_toggle_1g: constant-complement toggle (0 in then, 1 in else) = 1 XOR gate/bit exact. */
static inline u8 wemux_toggle_1g(u8 we, u8 old) {
 return (u8)(old ^ we);
}

/* 3. call_frame_mux_online: g_call(K_f, w_arg, w_ret) = 3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f exact. */
/* 3a. Argument mux bit (3 gates: 1 XOR + 1 AND + 1 XOR); chain K_f-1 cells/bit = 3*(K_f-1)*w_arg gates. */
static inline u8 call_arg_mux_bit_3g(u8 cs_i, u8 arg_i, u8 acc) {
 return (u8)(acc ^ (cs_i & (u8)(arg_i ^ acc)));
}
static inline u8 call_arg_mux_chain_3g(const u8 *cs, const u8 *args, u8 kf) {
 u8 acc = args[0];
 for (u8 i = 1u; i < kf; i++) acc = call_arg_mux_bit_3g(cs[i], args[i], acc);
 return acc;
}
/* 3b. Return fan-out-2 buffer (1 gate); binary tree of K_f-1 buffers/bit = (K_f-1)*w_ret gates. */
static inline u8 call_ret_fanout_buf_1g(u8 x) { return (u8)(x & x); }
/* 3c. Call-frame control: (K_f-1) OR + 1 NOT + K_f ret AND + K_f wait AND = 3*K_f gates exact. */
static inline void call_frame_ctrl_3k(const u8 *cs, u8 kf, u8 done, u8 *call_en, u8 *ret_en, u8 *wait_en) {
 u8 en = cs[0];
 for (u8 i = 1u; i < kf; i++) en = (u8)(en | cs[i]);
 u8 nd = (u8)(done ^ 1u);
 *call_en = en;
 for (u8 i = 0u; i < kf; i++) { ret_en[i] = (u8)(cs[i] & done); wait_en[i] = (u8)(cs[i] & nd); }
}

int h930_ctrl_circuit_selftest(void) {
 u8 te = 0, fe = 0, cs[8], args[8], ret[8], wait[8], ce = 0;
 for (u8 m = 0; m < 16u; m++) {
  u8 c = (u8)(m & 1u), b = (u8)((m >> 1) & 1u), a = (u8)((m >> 2) & 1u), d = (u8)((m >> 3) & 1u);
  if (cfg_decision_cell_3g(c, b, &te, &fe, a, d) != (u8)(a | d) || te != (u8)(c & b) || fe != (u8)(c & (u8)(b ^ 1u))) return 1;
 }
 for (u8 m = 0; m < 8u; m++) {
  u8 we = (u8)(m & 1u), nw = (u8)((m >> 1) & 1u), ol = (u8)((m >> 2) & 1u);
  if (wemux_bit_3g(we, nw, ol) != (we ? nw : ol)) return 2;
 }
 for (u8 m = 0; m < 4u; m++) {
  u8 we = (u8)(m & 1u), ol = (u8)((m >> 1) & 1u);
  if (wemux_toggle_1g(we, ol) != (we ? (u8)(ol ^ 1u) : ol)) return 9;
 }
 if (call_ret_fanout_buf_1g(0u) != 0u || call_ret_fanout_buf_1g(1u) != 1u) return 3;
 const u8 kfs[3] = {2u, 4u, 8u};
 for (u8 ki = 0; ki < 3u; ki++) {
  u8 kf = kfs[ki];
  for (u8 sel = 0; sel <= kf; sel++) {
   for (u8 i = 0; i < kf; i++) cs[i] = (sel < kf && i == sel) ? 1u : 0u;
   if (sel < kf) {
    for (u8 pick = 0; pick < kf; pick++) {
     for (u8 i = 0; i < kf; i++) args[i] = (i == pick) ? 1u : 0u;
     if (call_arg_mux_chain_3g(cs, args, kf) != args[sel]) return 4;
     for (u8 i = 0; i < kf; i++) args[i] = (u8)(args[i] ^ 1u);
     if (call_arg_mux_chain_3g(cs, args, kf) != args[sel]) return 5;
    }
   }
   for (u8 dn = 0; dn < 2u; dn++) {
    call_frame_ctrl_3k(cs, kf, dn, &ce, ret, wait);
    if (ce != (sel < kf ? 1u : 0u)) return 6;
    for (u8 i = 0; i < kf; i++) {
     if (ret[i] != (u8)(cs[i] & dn) || wait[i] != (u8)(cs[i] & (u8)(dn ^ 1u))) return 7;
    }
   }
  }
 }
 return (V86_ADV_MEM64[0] != 0ULL) ? 0 : 8;
}

```
## Appendix C (`h931_appC_d7.c`, `28,174 B`, `6f8dfc05e34fe46d62c64d1b53daa53ce0344231420c6eb512c5464f89aa72f6`)
```c
/* Appendix C: H930 Hit7_EL8SWAP counter-bounded discovery & verifier (CD=2^50). */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;
typedef u8 b1;typedef u16 b2;typedef u32 q4;typedef u64 q8;
#define CAP_DISC_STEPS (1ULL<<50)
#define CD CAP_DISC_STEPS
#define D disc_mem_t
#define F(i,n) for(q4 i=0;i<(n);i++)
#define B(x,k) (((x)>>(k))&1)
#define CHG(s,c) do{if(!d_chg((s),(c)))return 0;}while(0)
#define CHGU(s,c) do{if(!d_chg((s),(c)))return 0;}while(0)
#define CK(s) if(*(s)>=CD)return 0
#define C CHG(sp,1)
#define U CHGU(sp,1)
#define Z static
#define I static inline
#define R return
#define W while
#define G continue
#define FE(f,d,s) F(_w,2)for(q8 _v=(f).w[_w];_v;_v&=_v-1){CHG((s),1);q4 d=(_w<<6)+cz64(_v);
#define RR(x,n) (((x)>>(n))|((x)<<(32u-(n))))
#define S0(x) (RR(x,2)^RR(x,13)^RR(x,22))
#define S1(x) (RR(x,6)^RR(x,11)^RR(x,25))
#define s0(x) (RR(x,7)^RR(x,18)^((x)>>3))
#define s1(x) (RR(x,17)^RR(x,19)^((x)>>10))
#define SQ(x,q) ((q)?S1(x):S0(x))
#define CH(x,y,z) (((x)&(y))^((~(x))&(z)))
#define MJ(x,y,z) (((x)&(y))^((x)&(z))^((y)&(z)))
#define HI 0x80000000
#define H4 0x18
#define HD 0x80000040
#define H9 0x100040
#define HE 0x01186a41
#define HV 0x82040
#define HA 0x06020000
#define H7_INJ HI
#define H7_DE14 H4
#define H7_DA14 HD
#define H7_DE19 H9
#define H7_EMSK HE
#define H7_EVAL HV
#define H7_AMSK HA
extern u64 V86_ADV_MEM64[24];
#define VA V86_ADV_MEM64
extern int find_sha256_r39_collision(u8 m0[128],u8 m1[128]);
Z const q4 K39[19]={0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6};
I int d_chg(q8*s,q8 c){if(*s>CD||c>CD-*s){*s=CD;R 0;}*s+=c;R 1;}
I q4 dc(q4 x,q4 dx,q4 y,q4 dy,q4 z,q4 dz){q4 a=x+dx,b=y+dy,c=z+dz;R CH(a,b,c)-CH(x,y,z);}
I q4 dm(q4 x,q4 dx,q4 y,q4 dy,q4 z,q4 dz){q4 a=x+dx,b=y+dy,c=z+dz;R MJ(a,b,c)-MJ(x,y,z);}
I q4 pa(q4 e,q4 a,q4 a1,q4 a2,q4 a3){R e-(a-S0(a1)-MJ(a1,a2,a3));}
I q4 pr(q4 x){x^=x>>16;x^=x>>8;x^=x>>4;R(0x6996>>(x&15))&1;}
I q4 mb(q4 x){q4 r=0;if(x>>16){x>>=16;r+=16;}if(x>>8){x>>=8;r+=8;}if(x>>4){x>>=4;r+=4;}if(x>>2){x>>=2;r+=2;}R r+(x>>1);}
I q4 cz(q4 x){R mb(x&(0u-x));}
I q4 pp(q4 x){x-=(x>>1)&0x55555555;x=(x&0x33333333)+((x>>2)&0x33333333);x=(x+(x>>4))&0x0f0f0f0f;x+=x>>8;R(x+(x>>16))&63;}
I q4 cz64(q8 x){q8 l=x&(0ULL-x);R(l>>32)?32u+mb((q4)(l>>32)):mb((q4)l);}
I int ck(q4 x,q4 dx,q4 xx,q4 ds,int q){q4 p=x+dx;R(x^p)==xx&&SQ(p,q)-SQ(x,q)==ds;}
I q4 sm(q4 x,q4 m){q4 v=0,k=0;F(b,32)if(B(x,b)){v=B(m,k)?v-(1u<<b):v+(1u<<b);k++;}R v;}
I q4 f11d(q4 d){q4 h=d&0x7fffffff;R h==0x40017cc1?600:h==0x3ffe8341?512:(h==0x400184c1||h==0x400284c1)?345:h==0x40027cc1?344:(h==0x3ffd8341||h==0x3ffe7b41||h==0x3ffd7b41)?256:0;}
I q4 f11w(q4 w,q4 dw){q4 p=w+dw;R f11d(s0(p)-s0(w));}
typedef struct{b1 c[32],b[33],w[33];q4 x[33];int s;}exp_t;
typedef struct{b1 c[32],cs[33];q4 v[33];int s;}mdp_t;
typedef struct{exp_t e;q4 x,si;int h;}ws_t;
typedef struct{q4 v[33];b1 c[32],b[33];int s;}chz_t;
typedef struct{q4 a[33],b[33];b1 c[32],br[33];int s;}a10_t;
typedef struct{q8 w[2];b1 c;}L;
typedef struct{q4 m[32],bk,bu;L r[32],v[30],k[12];b1 nc;}Y;
typedef struct{L a[96],b[96],c[32][11],u[2][32];Y e,t;q8 o[4][256],n[2][256];b2 d[128][32],z[1024];q4 h[1024],k_[32],q[13],na,bv,mm;b1 l[128],g[96],p[13];}s3b_t;
typedef struct{q4 a9[8192],e9[1024],e10[256],e13[256],a13[256],e11[64],e12[64],ws[3][64],as[3][64],es[3][64],i3[1024],i7[1024],i6[1024],iw[1024];ws_t wc[15];mdp_t mc[6];q4 E0[32],A0[32],am[3][32],em[4][32];b1 E1[32],E2[32],A1[32],A2[32],ar[3][32],ah[3][32],er[4][32],eh[4][32];}cs_t;
typedef struct{union{s3b_t s3b;cs_t cs;}u;q4 s3_op[4],s3_om[4],s3_ox[4],s3_oa[4],s3_oo[4],s3_ong[4],s3_rp1[2],s3_rt[2],s3_rng[2],dW[18],f9,dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMj[19],dm[6],pm[32],Q[64],rw[32],vc[32],A[18],E_[18],W_[18],wb,wm,wsb,f0,s18e,s18a;b1 q_[32],h_[32],R_[64];q8 adv[24];}disc_mem_t;
Z disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t)<=144u*1024,"DISC_MEM<=144KiB");
Z int nex(q4 d,q4 mw,exp_t*c,q4*xo,q8*sp){
C;int b;if(!c->s){c->s=1;c->b[0]=c->w[0]=0;c->x[0]=0;b=0;F(i,32)c->c[i]=0;}else{b=31;W(b>=0&&(B(d,(q4)b)==c->b[b]||c->c[b]))b--;if(b<0)R 0;c->c[b]++;}
W(b>=0){C;if(b==32){*xo=c->x[32];R 1;}q4 u=(q4)b;
if(B(d,u)==c->b[b]){c->b[b+1]=c->b[b];c->w[b+1]=c->w[b];c->x[b+1]=c->x[b];if(b<31)c->c[b+1]=0;b++;}
else if(c->w[b]<mw&&c->c[b]<2){c->w[b+1]=(b1)(c->w[b]+1);c->b[b+1]=c->c[b];c->x[b+1]=c->x[b]|(1u<<u);if(b<31)c->c[b+1]=0;b++;}
else{b--;W(b>=0&&(B(d,(q4)b)==c->b[b]||c->c[b]))b--;if(b>=0)c->c[b]++;}}R 0;
}
Z int nmd_p(q4 C0,q4 mm,q4 mc,mdp_t*c,q4*vo,q8*sp){
C;int b;if(!c->s){c->s=1;c->v[0]=0;c->cs[0]=2;F(i,32)c->c[i]=0;b=0;}else b=31;
W(b>=0){C;if(b==32){*vo=c->v[32];R 1;}q4 u=(q4)b;if(c->c[b]>=(B(mm,u)?3:1)){c->c[b]=0;b--;G;}
int uv=(int)c->c[b]++,cb=(int)B(C0,u),vh=B(mc,u)?1:0;if(uv==2)uv=-1;b1 ncs=0,cs=c->cs[b];
for(int ci=-1;ci<=1;ci++)if(B(cs,(q4)(ci+1)))for(int vv=-vh;vv<=vh;vv++){int s=uv+vv+ci-cb;if(!(s&1)){int nc=s>>1;if(nc>=-1&&nc<=1)ncs|=(b1)(1u<<(nc+1));}}
if(!ncs)G;
c->v[b+1]=uv==1?c->v[b]+(1u<<u):uv==-1?c->v[b]-(1u<<u):c->v[b];c->cs[b+1]=ncs;if(b<31)c->c[b+1]=0;b++;}R 0;
}
Z int rrf(D*m,q4 dx,q4 xx,int q,q4 dl,q4 pm[32],b1 r[32],b1 h[32],q8*sp){
C;q4 n=0,c=xx^dx,cy=SQ(xx,q)^dl;F(b,31)if(B(dx,b)!=B(c,b)){m->Q[n]=1u<<b;m->R_[n++]=(b1)B(c,b+1);}
F(b,32){m->rw[b]=pm[b]=0;r[b]=h[b]=0;}F(j,32){C;q4 v=SQ(1u<<j,q);F(b,32)if(B(v,b))m->rw[b]|=1u<<j;}
F(b,31)if(B(dl,b)!=B(cy,b)){m->Q[n]=m->rw[b];m->R_[n++]=(b1)B(cy,b+1);}
F(i,n){C;q4 mv=m->Q[i];b1 rv=m->R_[i];W(mv){q4 hi=mb(mv);if(h[hi]){mv^=pm[hi];rv^=r[hi];}else{pm[hi]=mv;r[hi]=rv;h[hi]=1;break;}}if(!mv&&rv)R 0;}R 1;
}
Z q4 bas(q4 pm[32],b1 r[32],const b1 h[32],q4*bo,q4 vc[32],q8*sp){
U;F(hi,32){U;if(h[hi])F(h2,32){U;if(h2!=hi&&h[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];r[h2]^=r[hi];}}}
q4 bs=0,nf=0;F(hi,32)if(h[hi]&&r[hi])bs|=1u<<hi;
F(fb,32){U;if(!h[fb]){q4 v=1u<<fb;F(hi,32)if(h[hi]&&B(pm[hi],fb))v|=1u<<hi;vc[nf++]=v;}}*bo=bs;R nf;
}
Z q4 enm(D*m,q4 dx,q4 xx,int q,q4 dl,q4 o[],q4 mx,q8*sp){
if(!rrf(m,dx,xx,q,dl,m->pm,m->q_,m->h_,sp))R 0;
q4 bs=0,nf=bas(m->pm,m->q_,m->h_,&bs,m->vc,sp),ct=1,n=0;o[0]=bs;
F(k,nf){if(ct*2>mx)R 0;F(i,ct){U;o[ct+i]=o[i]^m->vc[k];}ct<<=1;}
F(i,ct){U;if(ck(o[i],dx,xx,dl,q))o[n++]=o[i];}R n;
}
Z int nsg(D*m,q4 d,q4 x,int q,q4 lm,q4 lv_,q4*io,q4*o,q8*sp){C;q4 xs=SQ(x,q),k=pp(xs);if(k>22)R 0;W(*io<(1u<<k)){C;q4 ds=sm(xs,(*io)++);if((ds&lm)==lv_&&rrf(m,d,x,q,ds,m->pm,m->q_,m->h_,sp)){*o=ds;R 1;}}R 0;}
Z int nws(D*m,q4 d,q4 mw,int q,q4 lm,q4 lv_,ws_t*w,q4*xo,q4*o,q8*sp){for(;;){if(w->h&&nsg(m,d,w->x,q,lm,lv_,&w->si,o,sp)){*xo=w->x;R 1;}if(!nex(d,mw,&w->e,&w->x,sp)){w->h=0;R 0;}w->h=1;w->si=0;}}
Z q4 chs(D*m,int iz,q4 dv,q4 xv,q4 dl,q4 a,q4 da,q4 b_,q4 db,q4 tg,chz_t*c,q4*o,q4 mx,q8*sp){
if(!iz&&!rrf(m,dv,xv,1,dl,m->pm,m->q_,m->h_,sp))R 0;
const q4*pm=iz?m->u.cs.E0:m->pm;const b1*pr_=iz?m->u.cs.E1:m->q_,*ph=iz?m->u.cs.E2:m->h_;
q4 ap=a+da,bp=b_+db,n=0;int b;if(!iz||!c->s){c->s=1;c->v[0]=0;c->b[0]=0;F(i,32)c->c[i]=0;b=0;}else b=31;
W(b>=0&&(iz||n<mx)){U;if(b==32){q4 w=c->v[32];if(ck(w,dv,xv,dl,1)&&(iz?dc(a,da,b_,db,w,dv):dc(w,dv,a,da,b_,db))==tg){o[n++]=w;if(iz)R 1;}b--;G;}
if(c->c[b]>=2){c->c[b]=0;b--;G;}q4 u=(q4)b,vb=c->c[b]++,nv=c->v[b]|(vb<<u);if(ph[b]&&pr(nv&pm[b])!=pr_[b])G;
int df=(iz?((int)(B(ap,u)?B(bp,u):(vb^B(xv,u)))-(int)(B(a,u)?B(b_,u):vb)):((int)B((vb^B(xv,u))?ap:bp,u)-(int)B(vb?a:b_,u)))-(int)c->b[b];
if((q4)(df&1)!=B(tg,u))G;
c->v[b+1]=nv;c->b[b+1]=(b1)(df<0);if(b<31)c->c[b+1]=0;b++;}R n;
}
Z int na1(const D*m,q4 a3,q4 a2,q4 a9,q4 M2,a10_t*c,q4*o0,q4*o1,q8*sp){
C;const cs_t*S=&m->u.cs;q4 p3=a3+m->dA[13],p9=a9+m->dA[9];int b;
if(!c->s){c->s=1;c->a[0]=c->b[0]=0;c->br[0]=0;F(i,32)c->c[i]=0;b=0;}else b=31;
W(b>=0){C;if(b==32){if(ck(c->a[32],m->dA[10],m->xA[10],m->dS0[10],0)){*o0=c->a[32];*o1=c->b[32];R 1;}b--;G;}
if(c->c[b]>=4){c->c[b]=0;b--;G;}q4 u=(q4)b,ab=c->c[b]++,t0=ab&1,t1=ab>>1,na0=c->a[b]|(t0<<u);
if(S->A2[b]&&pr(na0&S->A0[b])!=S->A1[b])G;
q4 t0p=t0^B(m->xA[10],u),t2=B(a2,u),t2p=t2^B(m->xA[12],u),bm=B(M2,u);if(MJ(t2,t1,t0)!=bm)G;
int d2=(int)MJ(t1,t0p,B(p9,u))-(int)MJ(t1,t0,B(a9,u))-(int)B(c->br[b],0),d3=(int)MJ(t2p,t1,t0p)-(int)bm-(int)B(c->br[b],1),d4=(int)MJ(B(p3,u),t2p,t1)-(int)MJ(B(a3,u),t2,t1)-(int)B(c->br[b],2);
if((q4)(d2&1)!=B(m->dMj[12],u)||(q4)(d3&1)!=B(m->dMj[13],u)||(q4)(d4&1)!=B(m->dMj[14],u))G;
c->a[b+1]=na0;c->b[b+1]=c->b[b]|(t1<<u);c->br[b+1]=(b1)((d2<0)|((d3<0)<<1)|((d4<0)<<2));if(b<31)c->c[b+1]=0;b++;}R 0;
}
Z q4 stw(D*m,q4 r,q8*sp){
U;cs_t*S=&m->u.cs;q4 *A=m->A,*E_=m->E_,*dA=m->dA,*dE=m->dE,A1=A[r-1],A2=A[r-2],A3=A[r-3],E1=E_[r-1],E2=E_[r-2],E3=E_[r-3];
q4 t1=E_[r-4]+S1(E1)+CH(E1,E2,E3)+K39[r],ba=t1+S0(A1)+MJ(A1,A2,A3),be=A[r-4]+t1;
if(r<17&&(dc(E1,dE[r-1],E2,dE[r-2],E3,dE[r-3])!=m->dCh[r]||dm(A1,dA[r-1],A2,dA[r-2],A3,dA[r-3])!=m->dMj[r]))R 0;
q4 Ap1=A1+dA[r-1],Ap2=A2+dA[r-2],Ep1=E1+dE[r-1],Ep2=E2+dE[r-2],ix=r-14,ns=0,dc19=H9-dA[15]-dE[15],wl[33];
b1 c[32],ca[33],ce[33],cc[33],cm[33],c9[33];F(i,32)c[i]=0;
wl[0]=0;ca[0]=ce[0]=cc[0]=cm[0]=c9[0]=0;int b=0;
W(b>=0&&(r==17||ns<64)){U;if(b==32){q4 wv=wl[32],ar=ba+wv,er=be+wv,wp=wv+m->dW[r];
if(ck(er,dE[r],m->xE[r],m->dS1[r],1)){
if(r<17){if(ck(ar,dA[r],m->xA[r],m->dS0[r],0)&&(r!=16||s1(wp)-s1(wv)==0u-m->dW[11])){S->ws[ix][ns]=wv;S->as[ix][ns]=ar;S->es[ix][ns]=er;ns++;}}
else if(s1(wp)-s1(wv)==0u-m->dW[12]&&!((ar^A1)&HA)){q4 er7=er+dE[17],dt1=dE[14]+S1(er7)-S1(er)+CH(er7,Ep1,Ep2)-CH(er,E1,E2);
if(!(dA[14]+dt1)&&dt1+MJ(ar,Ap1,Ap2)-MJ(ar,A1,A2)==HI&&dA[15]+dE[15]+CH(HV,er7,Ep1)-CH(HV,er,E1)==H9){
m->W_[17]=wv;A[17]=ar;E_[17]=er;q4 t8=E_[14]+S1(er)+CH(er,E1,E2)+K39[18];m->s18e=A[14]+t8;m->s18a=t8+S0(ar)+MJ(ar,A1,A2);R 1;}}}b--;G;}
if(c[b]>=2){c[b]=0;b--;G;}q4 u=(q4)b,wb=c[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);
if((r<17&&S->ah[ix][b]&&pr((ba+nw)&S->am[ix][b])!=S->ar[ix][b])||(S->eh[ix][b]&&pr((be+nw)&S->em[ix][b])!=S->er[ix][b]))G;
q4 eb=se&1,ab=sa&1,ep=eb^B(m->xE[r],u),ap=r<17?(ab^B(m->xA[r],u)):ab;if(r==17&&B(HA,u)&&ab!=B(A1,u))G;
int dfc=(int)B(ep?Ep1:Ep2,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((q4)(dfc&1)!=B(m->dCh[r+1],u))G;
int dfm=(int)B(ap?(Ap1|Ap2):(Ap1&Ap2),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];if((q4)(dfm&1)!=B(m->dMj[r+1],u))G;
int df9=0;if(r==17){df9=(int)(B(HV,u)?ep:B(Ep1,u))-(int)(B(HV,u)?eb:B(E1,u))-(int)c9[b];if((q4)(df9&1)!=B(dc19,u))G;}
wl[b+1]=nw;ca[b+1]=(b1)(sa>>1);ce[b+1]=(b1)(se>>1);cc[b+1]=(b1)(dfc<0);cm[b+1]=(b1)(dfm<0);c9[b+1]=(b1)(df9<0);if(b<31)c[b+1]=0;b++;}R ns;
}
Z int s14(D*m,q8*sp){
C;cs_t*S=&m->u.cs;q4 n4=stw(m,14,sp);
F(i4,n4){C;m->W_[14]=S->ws[0][i4];m->A[14]=S->as[0][i4];m->E_[14]=S->es[0][i4];q4 n5=stw(m,15,sp);
F(i5,n5){C;m->W_[15]=S->ws[1][i5];m->A[15]=S->as[1][i5];m->E_[15]=S->es[1][i5];q4 n6=stw(m,16,sp);
F(i6,n6){C;m->W_[16]=S->ws[2][i6];m->A[16]=S->as[2][i6];m->E_[16]=S->es[2][i6];if(stw(m,17,sp))R 1;}}}R 0;
}
Z q8 fib_cnt(q4 A4,q4 a3,q4 E8,q4 e7,q4 c6,q4 f0,q8*sp){
q8 dp[4]={1,0,0,0};F(b,31){if(!d_chg(sp,1))R 0;q8 nd[4]={0,0,0,0};q4 a4b=B(A4,b),a3b=B(a3,b),e8b=B(E8,b),e7b=B(e7,b),c6b=B(c6,b),fb=B(f0,b);
F(st,4){q8 v=dp[st];if(!v)G;int ce=(int)(st>>1),bf=(int)(st&1);for(int a2=0;a2<2;a2++){int se=a2+(int)c6b+ce,d=(int)MJ(a4b,a3b,(q4)a2)-(e8b?(int)e7b:(se&1))-bf;if((d&1)==(int)fb)nd[((se>>1)<<1)|(d<0)]+=v;}}
F(k,4)dp[k]=nd[k];}R dp[0]+dp[1]+dp[2]+dp[3];
}
Z q4 rv2(q4 e9,q4 e8,q4 d9,q4 x9,q4 d_){q4 rv=0,br=0,ep=e9+d9;F(b,32){if(B(x9,b)){F(q,2){int df=(int)(B(ep,b)?B(e8,b):q)-(int)(B(e9,b)?B(e8,b):q)-(int)br;if((q4)(df&1)==B(d_,b)){if(q)rv|=1u<<b;br=df<0;break;}}}else br=(-(int)br<0);}R rv;}
Z q4 e7f(cs_t*S,q4 A4,q4 A5,q4 A6,q4 A7,q4 E8,q4 E9,q4 E10,q4 E11,q4 dW11,q4 l0,q4 l1,q4 rm,q4 rv,q4*tw,q8*sp){
q4 eb=A7-S0(A6)-MJ(A6,A5,A4),cb=A6-S0(A5),s9=S1(E9),cw=E11-A7-S1(E10)-CH(E10,E9,E8)-K39[11],fm=~rm&0x7fffffff,ni=0,sub=0,ne=0;
do{U;if(ne++>=(1u<<21))break;q4 e7=rv|sub,wt=f11w(cw-e7,dW11);
if(wt){q4 a3=e7-eb,c6=cb-MJ(A5,A4,a3),l=((E10-A6-c6-s9-CH(E9,E8,e7)-K39[10])&0x7ff);
if((l==l0||l==l1)&&ni<1024){S->i3[ni]=a3;S->i7[ni]=e7;S->i6[ni]=c6;S->iw[ni++]=wt;*tw+=wt;}}sub=(sub-fm)&fm;}W(sub);R ni;}
Z q8 fsc(const cs_t*S,q4 A4,q4 E8,q4 ni,q4 f0,q8*sp){q8 sc=0;F(i,ni){q8 fc=fib_cnt(A4,S->i3[i],E8,S->i7[i],S->i6[i],f0,sp);if(*sp>=CD)R 0;sc+=(fc>>10)*S->iw[i];}R sc;}
Z q4 el8(D*m,q4 rm,q4 rv,q8*sp){
U;q4 mw0=f11w(m->wb,m->dW[11]),mw1=f11w(m->wb|m->wsb,m->dW[11]);if(!m->wm||!mw0||!mw1)R 0;
cs_t*S=&m->u.cs;q4 *A=m->A,*E_=m->E_,tw=0,ni=e7f(S,A[4],A[5],A[6],A[7],E_[8],E_[9],E_[10],E_[11],m->dW[11],0x28f,0x26f,rm,rv,&tw,sp);
if(tw<mw0*4||!ni)R 0;
q8 bs=0;q4 bf=0;
F(fi,1024){U;q4 f0=(0x76fa0003+((fi>>6)<<12)+((fi&63)<<6))&0x7fffffff;q8 sc=fsc(S,A[4],E_[8],ni,f0,sp);if(*sp>=CD)R 0;if(sc>bs){bs=sc;bf=f0;}}m->f0=bf;R bs>0?1:0;}
int disc_w11_hint_h930_bounded(u32 dw,u32*bo,u32*mo,u32*so,u64*sp){
CHG(sp,1);for(q4 i=1;i<(1u<<23);i++){C;q4 w0=i*0x9e3779b9;if(!f11w(w0,dw))G;
q4 wp=w0+dw,s0w=s0(w0),d0=s0(wp)-s0w,dx=wp^w0,wf=(dw^(dx^dw))&0x7fffffff,sx=s0(dx),sf=0,fm=0;
F(b,32)if(B(sx,b)&&!f11d(B(s0w,b)?d0+(2u<<b):d0-(2u<<b)))sf|=1u<<b;
F(b,32)if(!B(wf,b)&&!(s0(1u<<b)&sf))fm|=1u<<b;
if(pp(fm)>=12){q4 sfm=fm,bs=w0&~fm,sub=0,ok=1;F(k,32)if(pp(sfm)>12)sfm&=sfm-1;
do{C;if(!f11w(bs|sub,dw)){ok=0;break;}sub=(sub-sfm)&sfm;}W(sub);if(ok){*bo=bs;*mo=fm;*so=sfm;R 1;}}}R 0;
}
I L lz(b1 c){L r={{0,0},c&1};R r;}
I L lv(q4 v){L r={{0,0},0};r.w[v>>6]=1ULL<<(v&63);R r;}
I L lx(L a,L b){a.w[0]^=b.w[0];a.w[1]^=b.w[1];a.c^=b.c;R a;}
#define LI(a) (((a).w[0]|(a).w[1])==0)
#define LF(a) lx((a),lz(1))
I int lc(L a,L b){R a.w[0]!=b.w[0]?(a.w[0]<b.w[0]?-1:1):a.w[1]!=b.w[1]?(a.w[1]<b.w[1]?-1:1):0;}
Z int cy(Y*d,const Y*a,q8*sp){C;d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;F(i,32){C;d->m[i]=a->m[i];d->r[i]=a->r[i];}F(i,30){C;d->v[i]=a->v[i];}F(i,12){C;d->k[i]=a->k[i];}R 1;}
Z L sand(s3b_t*s,L a,L b,q8*sp){
if(!d_chg(sp,1))R lz(0);
if(LI(a))R a.c?b:lz(0);
if(LI(b))R b.c?a:lz(0);
int c=lc(a,b);if(!c)R a.c==b.c?a:lz(0);
if(c>0){L t=a;a=b;b=t;}
F(i,s->na){if(!d_chg(sp,1))R lz(0);if(s->a[i].c==a.c&&s->b[i].c==b.c&&!lc(s->a[i],a)&&!lc(s->b[i],b))R lv(s->bv+i);}
if(s->na<96){q4 id=s->na++;s->a[id]=a;s->b[id]=b;R lv(s->bv+id);}R lz(0);
}
#define SOR(s,a,b,p) LF(sand(s,LF(a),LF(b),p))
Z L smj(s3b_t*s,L u,L c,L y,q8*sp){
if(LI(u))R u.c?SOR(s,c,y,sp):sand(s,c,y,sp);
if(LI(c))R c.c?SOR(s,u,y,sp):sand(s,u,y,sp);
if(LI(y))R y.c?SOR(s,u,c,sp):sand(s,u,c,sp);
R !s->mm?lx(y,sand(s,lx(y,u),lx(y,c),sp)):s->mm==1?lx(u,sand(s,lx(u,y),lx(u,c),sp)):lx(c,sand(s,lx(c,y),lx(c,u),sp));
}
Z int sadd(Y*t,q4 m,L r,int ec,q8*sp){C;W(m){C;q4 h=mb(m);if(t->m[h]){m^=t->m[h];r=lx(r,t->r[h]);}else{t->m[h]=m;t->r[h]=r;R 1;}}if(ec&&!(LI(r)&&!r.c)&&t->nc<12)t->k[t->nc++]=r;R 0;}
Z int sev(const Y*t,q4 m,L*o,q8*sp){C;L r=lz(0);W(m){C;q4 h=mb(m);if(t->m[h]){m^=t->m[h];r=lx(r,t->r[h]);}else R 0;}*o=r;R 1;}
I L ly(q4 v,q4 yk){R(yk<4&&v==22)?lz((b1)(yk&1)):(yk<4&&v==23)?lz((b1)((yk>>1)&1)):lv(v);}
Z int sprop(s3b_t*s,Y*t,q4 yk,q8*sp){
int ch_=1;for(q4 it=0;it<96&&ch_;it++){ch_=0;
for(q4 b=6;b<=29;b++){C;if(!B(t->bk,b))G;if(!B(t->bu,b)){t->bu|=1u<<b;if(sadd(t,s->k_[b]^(1u<<b),lx(ly(b-6,yk),t->v[b]),1,sp))ch_=1;}
if(b<29&&!B(t->bk,b+1)){L y=ly(b-6,yk),uv;
if(B(0x11002400,b)){t->v[b+1]=SOR(s,y,t->v[b],sp);t->bk|=1u<<(b+1);ch_=1;}
else if(sev(t,1u<<b,&uv,sp)){t->v[b+1]=smj(s,uv,t->v[b],y,sp);t->bk|=1u<<(b+1);ch_=1;}
else if(sev(t,s->k_[b],&uv,sp)){t->v[b+1]=smj(s,lx(lx(uv,y),t->v[b]),t->v[b],y,sp);t->bk|=1u<<(b+1);ch_=1;}}}
for(q4 b=7;b<=29;b++){C;if(!B(t->bk,b)){L l;if(sev(t,s->k_[b]^(1u<<b),&l,sp)){t->v[b]=lx(l,ly(b-6,yk));t->bk|=1u<<b;t->bu|=1u<<b;ch_=1;}}}CK(sp);}R 1;
}
Z int arow(s3b_t*s,q4*nr,L f,q8*sp){
C;b2 t[32];q4 k=0;FE(f,id,sp)if(k<32)t[k++]=(b2)id;}if(k<2)R 1;
F(i,*nr){C;if(s->l[i]==k){int eq=1;F(j,k)if(s->d[i][j]!=t[j]){eq=0;break;}if(eq)R 1;}}
if(*nr<128){C;F(j,k)s->d[*nr][j]=t[j];s->l[*nr]=(b1)k;(*nr)++;}R 1;
}
Z q4 paar(s3b_t*s,q4 nr,q8 sd,q8*out,q4*ngo,int r4,q8*sp){
q4 xs=0,ng=0;b2 nc=1024;q8 rg=sd*6364136223846793005ULL+1;
if(out)F(i,s->na){U;if((r4||s->g[i])&&ng<256)out[ng++]=((q8)1<<48)|((q8)(s->bv+i)<<32)|((q8)(2*i)<<16)|(2*i+1);}
for(q4 it=0;it<256&&nc<32768;it++){U;F(i,1024){U;s->h[i]=s->z[i]=0;}b2 bc=1;q4 bp=0,nt=0;
F(r,nr){U;q4 l=s->l[r];F(i,l)for(q4 j=i+1;j<l;j++){U;b2 a=s->d[r][i],b=s->d[r][j];q4 k=a>b?(((q4)b<<16)|a):(((q4)a<<16)|b),h=(k*2654435761)&1023;
F(p,1024){U;if(!s->h[h]||s->h[h]==k)break;h=(h+1)&1023;}
if(!s->h[h])s->h[h]=k;
b2 c=++s->z[h];if(c>bc){bc=c;bp=k;nt=1;}else if(c==bc&&bc>=2&&sd&&!((rg=rg*6364136223846793005ULL+1)%(++nt)))bp=k;}}
if(bc<2)break;
b2 pa_=(b2)(bp>>16),pb=(b2)(bp&65535),nv=nc++;if(out&&ng<256)out[ng++]=((q8)2<<48)|((q8)nv<<32)|((q8)pa_<<16)|pb;
xs++;
F(r,nr){U;q4 l=s->l[r];int ha=0,hb=0;F(j,l){if(s->d[r][j]==pa_)ha=1;else if(s->d[r][j]==pb)hb=1;}if(!ha||!hb)G;
q4 nl=0;F(j,l)if(s->d[r][j]!=pa_&&s->d[r][j]!=pb)s->d[r][nl++]=s->d[r][j];
s->d[r][nl++]=nv;s->l[r]=(b1)nl;}}
F(r,nr){U;if(s->l[r]>1){xs+=s->l[r]-1;if(out)for(q4 j=1;j<s->l[r]&&ng<256;j++)out[ng++]=((q8)2<<48)|((q8)(2048+r)<<32)|((q8)s->d[r][j-1]<<16)|s->d[r][j];}}
if(ngo)*ngo=ng;
R xs;
}
Z int schk(s3b_t*s,q4 sl,q4 yk,q8*sp){
C;const b1 sb[5]={9,12,19,20,26};q4 nc=0;F(i,s->t.nc)if(nc<11)s->c[sl][nc++]=s->t.k[i];
F(si,5){C;q4 b=sb[si];L y=ly(b-6,yk),p_,uv=lz(0);if(B(0x11002400,b))p_=SOR(s,y,s->t.v[b],sp);else{sev(&s->t,1u<<b,&uv,sp);p_=smj(s,uv,s->t.v[b],y,sp);}L df=lx(p_,s->t.v[b+1]);if(!(LI(df)&&!df.c)&&nc<11)s->c[sl][nc++]=df;CK(sp);}
W(nc<11)s->c[sl][nc++]=lz(0);
R 1;
}
Z int sbld(s3b_t*s,q4 bv,q4 mm,q4 bk,q4 bkt,q8*sp){
C;const b1 gsw[5]={0,0,0,2,0},gb[5]={6,29,27,27,31};s->bv=bv;s->mm=mm;s->na=0;F(i,32)s->e.m[i]=0;
s->e.bk=bk;s->e.bu=s->e.nc=0;s->e.v[6]=lz(0);F(i,12){sadd(&s->e,s->q[i],lz(s->p[i]),0,sp);CK(sp);}
sadd(&s->e,s->q[12],lv(25),0,sp);if(bv==29)R 1;
if(!sprop(s,&s->e,bkt,sp))R 0;
F(bm,32){if(!cy(&s->t,&s->e,sp))R 0;F(d,5){b1 v=(b1)B(bm,d);if(gsw[d]==2){s->t.bk|=1u<<gb[d];s->t.v[gb[d]]=lz(v);}else sadd(&s->t,1u<<gb[d],lz(v),1,sp);if(!sprop(s,&s->t,bkt,sp))R 0;}if(!schk(s,bm,bkt,sp))R 0;}R 1;
}
Z int srows(s3b_t*s,q4 msk,int r4,q4*nao,q4*nro,q8*sp){
C;q4 na=0,nr=0,nb=r4>=0?2:32,bv=s->bv;F(i,s->na){C;s->g[i]=(b1)(r4>=0);}
if(r4<0){F(ci,11)if(B(msk,ci))F(bm,32){C;FE(s->c[bm][ci],id,sp)if(id>=bv&&id<bv+96)s->g[id-bv]=1;}}}
for(int i=(int)s->na-1;i>=0;i--){C;if(s->g[i]){na++;FE(s->a[i],id,sp)if(id>=bv&&id<bv+96)s->g[id-bv]=1;}FE(s->b[i],id,sp)if(id>=bv&&id<bv+96)s->g[id-bv]=1;}}}
F(i,s->na){C;if(s->g[i]&&(!arow(s,&nr,s->a[i],sp)||!arow(s,&nr,s->b[i],sp)))R 0;}
F(ci,11)if(r4>=0||B(msk,ci))F(bm,nb)if(!arow(s,&nr,s->c[bm][ci],sp))R 0;
if(r4>0)F(u,2)F(b,32)if(!arow(s,&nr,s->u[u][b],sp))R 0;
if(nao)*nao=na;
*nro=nr;R 1;
}
int disc_s3b_6c_h930_bounded(D*m,u64*sp){
CHG(sp,1);s3b_t*s=&m->u.s3b;F(b,32)s->k_[b]=0;F(j,32){C;q4 v=s0(1u<<j);F(b,32)if(B(v,b))s->k_[b]|=1u<<j;}
q4 ei=0;F(b,6){s->q[ei]=s->k_[b]^(1u<<b);s->p[ei++]=0;}F(b,32)if(B(0x11002400,b)){s->q[ei]=s->k_[b];s->p[ei++]=0;}
s->q[ei]=s->k_[0]^s->k_[11];s->p[ei++]=0;s->q[ei]=s->k_[3]^s->k_[20];s->p[ei++]=1;s->q[12]=s->k_[2]^s->k_[30];s->p[12]=0;
F(bkt,4){q4 bc=~0,bp=0,bm=0,ba=0,bo=0,bx=0;
F(mm,3){if(!sbld(s,26,mm,1u<<6,bkt,sp))R 0;
for(q4 msk=1;msk<2048;msk++){C;q4 k=pp(msk);if(k<4||k>8)G;q4 na=0,nr=0;if(!srows(s,msk,-1,&na,&nr,sp))R 0;if(!na||!nr)G;
q4 nx=paar(s,nr,0,0,0,0,sp),no=32*(k-1)+31,cst=nx+na+no;CK(sp);if(cst<bc){bc=cst;bp=mm;bm=msk;ba=na;bo=no;bx=nx;}}}
if(!bm||!sbld(s,26,bp,1u<<6,bkt,sp))R 0;
for(q8 sd=0;sd<=600;sd++){q4 na=0,nr=0;if(!srows(s,bm,-1,&na,&nr,sp))R 0;q4 nx=paar(s,nr,sd,s->o[bkt],&m->s3_ong[bkt],0,sp);CK(sp);if(!sd||nx<bx)bx=nx;}
m->s3_op[bkt]=bp;m->s3_om[bkt]=bm;m->s3_ox[bkt]=bx;m->s3_oa[bkt]=ba;m->s3_oo[bkt]=bo;
if(bkt<2){if(!sbld(s,29,bp,(1u<<6)|(1u<<27),4,sp))R 0;
s->e.v[27]=lv(25);sadd(&s->e,1u<<27,lv(26),1,sp);sadd(&s->e,1u<<29,lv(27),1,sp);sadd(&s->e,1u<<6,lv(28),1,sp);if(!sprop(s,&s->e,4,sp))R 0;
F(u25,2){if(!cy(&s->t,&s->e,sp))R 0;sadd(&s->t,1u<<25,lz((b1)u25),1,sp);if(!sprop(s,&s->t,4,sp))R 0;F(b,32)sev(&s->t,1u<<b,&s->u[u25][b],sp);if(!schk(s,u25,4,sp))R 0;}
q4 bp1=~0,bt=~0;for(q8 sd=0;sd<64;sd++){q4 nr=0;if(!srows(s,0,0,0,&nr,sp))R 0;
q4 x1=paar(s,nr,sd,0,0,1,sp);CK(sp);if(x1+s->na+20<bp1)bp1=x1+s->na+20;
if(!srows(s,0,1,0,&nr,sp))R 0;
q4 xt=paar(s,nr,sd,s->n[bkt],&m->s3_rng[bkt],1,sp);CK(sp);if(xt+s->na+20<bt)bt=xt+s->na+20;}
m->s3_rp1[bkt]=bp1;m->s3_rt[bkt]=bt;}}R 1;
}
int disc_hit7_core_bounded(D*m,u64*sp){
CHG(sp,1);cs_t*S=&m->u.cs;q4 *dA=m->dA,*xA=m->xA,*dE=m->dE,*xE=m->xE,*dS0=m->dS0,*dS1=m->dS1,*dCh=m->dCh,*dMj=m->dMj,*A=m->A,*E_=m->E_,*dW=m->dW;
F(i,3)if(!rrf(m,dA[14+i],xA[14+i],0,dS0[14+i],S->am[i],S->ar[i],S->ah[i],sp)||!rrf(m,dE[14+i],xE[14+i],1,dS1[14+i],S->em[i],S->er[i],S->eh[i],sp))R 0;
if(!rrf(m,dE[17],xE[17],1,dS1[17],S->em[3],S->er[3],S->eh[3],sp)||!rrf(m,dE[8],xE[8],1,dS1[8],S->E0,S->E1,S->E2,sp)||!rrf(m,dA[10],xA[10],0,dS0[10],S->A0,S->A1,S->A2,sp))R 0;
q4 ne9=enm(m,dE[9],xE[9],1,dS1[9],S->e9,1024,sp),ne0=enm(m,dE[10],xE[10],1,dS1[10],S->e10,256,sp),ne3=enm(m,dE[13],xE[13],1,dS1[13],S->e13,256,sp);
q4 na3=enm(m,dA[13],xA[13],0,dS0[13],S->a13,256,sp),na9=enm(m,dA[9],xA[9],0,dS0[9],S->a9,8192,sp);if(!ne9||!ne0||!ne3||!na3||!na9)R 0;
q4 pm2[32],b12=0,v12[32];b1 pr2[32],ph2[32];if(!rrf(m,dA[12],xA[12],0,dS0[12],pm2,pr2,ph2,sp))R 0;
q4 nf2=bas(pm2,pr2,ph2,&b12,v12,sp),na2=nf2<=24?(1u<<nf2):0;chz_t cz_;
F(i9,ne9){C;q4 e9=S->e9[i9];F(i0,ne0){C;q4 e10=S->e10[i0],n1=chs(m,0,dE[11],xE[11],dS1[11],e10,dE[10],e9,dE[9],dCh[12],&cz_,S->e11,64,sp);
F(i1,n1){C;q4 e11=S->e11[i1],n2=chs(m,0,dE[12],xE[12],dS1[12],e11,dE[11],e10,dE[10],dCh[13],&cz_,S->e12,64,sp);
F(i2,n2){C;q4 e12=S->e12[i2];F(i3,ne3){C;q4 e13=S->e13[i3];if(dc(e13,dE[13],e12,dE[12],e11,dE[11])!=dCh[14])G;
F(ia3,na3){C;q4 a13=S->a13[ia3],a12=b12;F(ia2,na2){if(ia2)a12^=v12[cz(ia2)];C;if(!ck(a12,dA[12],xA[12],dS0[12],0))G;q4 s2=S0(a12);
F(ia9,na9){C;q4 a9=S->a9[ia9],a10=0,a11=0;a10_t ca;ca.s=0;
W(na1(m,a13,a12,a9,a13-s2-e13+a9,&ca,&a10,&a11,sp)){
q4 a8=pa(e12,a12,a11,a10,a9);if(!ck(a8,dA[8],xA[8],dS0[8],0)||dm(a10,dA[10],a9,dA[9],a8,dA[8])!=dMj[11])G;
q4 a7=pa(e11,a11,a10,a9,a8);if(dm(a9,dA[9],a8,dA[8],a7,0)!=dMj[10])G;
A[7]=a7;A[6]=pa(e10,a10,a9,a8,a7);A[8]=a8;A[9]=a9;A[10]=a10;A[11]=a11;A[12]=a12;A[13]=a13;E_[9]=e9;E_[10]=e10;E_[11]=e11;E_[12]=e12;E_[13]=e13;if(!s14(m,sp))G;
cz_.s=0;q4 e8=0;W(chs(m,1,dE[8],xE[8],dS1[8],e10,dE[10],e9,dE[9],dCh[11],&cz_,&e8,1,sp)){
q4 w12=e12-a8-e8-S1(e11)-CH(e11,e10,e9)-K39[12],wp12=w12+dW[12];if(s0(wp12)-s0(w12)+dW[11])G;
A[5]=pa(e9,a9,a8,a7,A[6]);A[4]=pa(e8,a8,a7,A[6],A[5]);E_[8]=e8;
if(!el8(m,xE[9],rv2(e9,e8,dE[9],xE[9],dE[10]-dW[10]-dS1[9]),sp))G;
q4 w13=e13-a9-e9-S1(e12)-CH(e12,e11,e10)-K39[13];
q4 o[44]={dE[15],dA[15],A[4],A[5],A[6],a7,e8,e9,e10,e11,w12,w13,m->W_[14],m->W_[15],m->W_[16],m->W_[17],A[15],A[15]+dA[15],A[16],A[16]+dA[16],A[17],E_[15],E_[15]+dE[15],E_[16],E_[16]+dE[16],E_[17],E_[17]+dE[17],m->s18e,m->s18a,dW[9],dW[11],dW[12],HE,HV,HA,H9,m->f0,0x3ffe3c0f,0x70c05,0x28f,0x71005,0x26f,0x70bc5,m->f9};
F(q,22)m->adv[q]=((q8)o[2*q]<<32)|o[2*q+1];
m->adv[22]=m->adv[23]=0;R 1;}}}}}}}}}}R 0;
}
Z int vrf(q8*sp){
if(sp)CHG(sp,1);
q4 v[44];F(i,22){v[2*i]=(q4)(VA[i]>>32);v[2*i+1]=(q4)VA[i];}
q4 wp=v[10]+v[31],w16p=v[14]+v[29],w17p=v[15]+HI,ex=v[6]^HI;
if((q4)(s0(wp)-s0(v[10])+v[30])||(q4)(s1(w16p)-s1(v[14])+v[30])||(q4)(s1(w17p)-s1(v[15])+v[31]))R 1;
if((q4)(S1(ex)-S1(v[6]))!=0x01efffc0)R 2;
if((v[33]&~v[32])||v[32]!=HE||v[34]!=HA||v[35]!=H9)R 3;
if((q4)(v[17]-v[16])!=v[1]||(q4)(v[22]-v[21])!=v[0])R 4;
if((v[25]^v[26])!=0x01084801||(v[18]^v[19])!=HA||(v[23]^v[24])!=0x2200||((v[20]^v[18])&HA))R 5;
q4 dt1=H4+S1(v[26])-S1(v[25])+CH(v[26],v[24],v[22])-CH(v[25],v[23],v[21]),dmj=MJ(v[20],v[19],v[17])-MJ(v[20],v[18],v[16]);
if((q4)(HD+dt1))R 6;
if((q4)(dt1+dmj)!=HI)R 7;
q4 m0=S0(v[20])+MJ(v[20],v[18],v[16]),al4=m0-(v[28]-v[27]),el4=v[27]-al4-S1(v[25])-CH(v[25],v[23],v[21])-K39[18];
q4 t1l=el4+S1(v[25])+CH(v[25],v[23],v[21])+K39[18],t1r=el4+H4+S1(v[26])+CH(v[26],v[24],v[22])+K39[18];
if((q4)(al4+t1l)!=v[27]||(q4)(t1l+m0)!=v[28])R 8;
if((q4)(al4+HD+t1r)!=v[27]||(q4)(t1r+S0(v[20])+MJ(v[20],v[19],v[17])-v[28])!=HI)R 9;
if((q4)(v[1]+v[0]+CH(v[33],v[26],v[24])-CH(v[33],v[25],v[23]))!=v[35])R 10;
if((v[36]&0x8000003f)!=3u||v[37]!=0x3ffe3c0f||v[38]!=0x70c05||v[39]!=0x28f||v[40]!=0x71005||v[41]!=0x26f||v[42]!=0x70bc5||v[43]!=HA||VA[22]||VA[23])R 11;
q4 A[18],E_[18];A[15]=v[16];A[16]=v[18];A[17]=v[20];E_[15]=v[21];E_[16]=v[23];E_[17]=v[25];A[14]=al4;E_[14]=el4;
for(int r=17;r>=12;r--){q4 t1=A[r]-S0(A[r-1])-MJ(A[r-1],A[r-2],A[r-3]);A[r-4]=E_[r]-t1;E_[r-4]=t1-S1(E_[r-1])-CH(E_[r-1],E_[r-2],E_[r-3])-K39[r]-v[r-2];}
if(E_[11]!=v[9]||E_[10]!=v[8]||E_[9]!=v[7]||E_[8]!=v[6])R 12;
for(int r=11;r>=8;r--)A[r-4]=E_[r]-(A[r]-S0(A[r-1])-MJ(A[r-1],A[r-2],A[r-3]));
if(A[7]!=v[5]||A[6]!=v[4]||A[5]!=v[3]||A[4]!=v[2])R 13;
if(!sp)R 0;
CHG(sp,1);D*m=&DISC_MEM;cs_t*S=&m->u.cs;q4 tw=0,d9=m->xE[9]?m->dE[9]:0xf0efdfc0,x9=m->xE[9]?m->xE[9]:0x7f106040,d_=m->xE[9]?(m->dE[10]-HI-m->dS1[9]):0x3fb02000;
q4 ni=e7f(S,v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9],v[30],v[39],v[41],x9,rv2(v[7],v[6],d9,x9,d_),&tw,sp);
if(!ni)R 14;
q8 tf=fsc(S,v[2],v[6],ni,v[36],sp);if(!tf)R 15;
int sn=0;
F(fi,1024){CHG(sp,1);q4 f0=(0x76fa0003+((fi>>6)<<12)+((fi&63)<<6))&0x7fffffff;if(f0==v[36]){sn=1;G;}q8 sc=fsc(S,v[2],v[6],ni,f0,sp);CK(sp);if(sc>tf||(sc==tf&&f0<v[36]))R 16;}
R sn?0:16;
}
int h930_verify_hit7_advice(void){R vrf(0);}
int h930_test_disc_cap_abort(void){q8 s=CD-2ULL,s2=CD-5ULL;if(!d_chg(&s,2)||s!=CD)R 1;if(d_chg(&s,1)||s!=CD)R 2;if(d_chg(&s2,10)||s2!=CD)R 3;R 0;}
int p0_discover_advice_h930(void){
D*m=&DISC_MEM;q8 sp=1;q4 *dA=m->dA,*xA=m->xA,*dE=m->dE,*xE=m->xE,*dS0=m->dS0,*dS1=m->dS1;
if(!disc_s3b_6c_h930_bounded(m,&sp)||!m->s3_ong[0]||!m->s3_rng[0])R 0;
F(i,18)m->dW[i]=0;
m->dW[8]=m->dW[10]=m->dW[17]=HI;m->dW[9]=m->dW[16]=0xeeffe000;m->dW[11]=0xebfbc9a8;m->dW[12]=0xffdfd000;m->f9=HA;
if(!disc_w11_hint_h930_bounded(m->dW[11],&m->wb,&m->wm,&m->wsb,&sp)||!m->wm)R 0;
F(i,19)dA[i]=xA[i]=dE[i]=xE[i]=dS0[i]=dS1[i]=m->dCh[i]=m->dMj[i]=0;
dA[8]=xA[8]=dE[8]=xE[8]=HI;dA[10]=0xfffffe01;xA[10]=0x201;dA[12]=0xfd400000;dA[18]=HI;
dE[14]=H4;dA[14]=HD;dE[15]=0xe0040000;dA[15]=0x2013fe40;dE[16]=0xffffe200;dA[16]=0xf9fe0000;dE[17]=0xfef7c801;
Z const b1 ko[8]={2,0,1,3,4,5,6,7};
Z const b2 P[22]={0x13b0,0x12a1,0x4000,0x1512,0x9400,0x4001,0x17e3,0x1834,0x4002,0x1955,0x1c26,0x1d27,0x1e58,0x1f29,0x203a,0x212b,0x235c,0x4003,0x4004,0x1bed,0x4005,0x1a9e};
F(k1,8){CHG(&sp,1);q4 s18=sm(S1(HI),k1);if(s18!=0x01efffc0)G;dE[9]=m->dW[9]+s18;dS1[8]=s18;
F(ki,8){CHG(&sp,1);q4 s08=sm(S0(HI),ko[ki]);dA[9]=dE[9]+s08;dS0[8]=s08;
q4 s10i=0;int lv=0,dn=1;W(lv>=0){CHG(&sp,1);
if(lv==22){for(q4 r=9;r<19;r++){q4 dt1=dE[r]-dA[r-4];m->dMj[r]=dA[r]-dt1-dS0[r-1];if(r>=11)m->dCh[r]=dt1-dE[r-4]-dS1[r-1]-(r<18?m->dW[r]:0);}
if(disc_hit7_core_bounded(m,&sp)){F(q,24){CHG(&sp,1);VA[q]=m->adv[q];}if(!vrf(&sp)&&sp<CD)R 1;if(sp>=CD)R 0;}lv--;dn=0;G;}
b2 e=P[lv];q4 tp=e>>14,r=(e>>9)&31,q=(e>>8)&1,w=(e>>4)&15,id=e&15;int ok=0;
if(!tp){ws_t*p=&m->u.cs.wc[id];if(dn){p->e.s=p->h=0;}
q4 mw=(lv==3)?17:(lv==21)?25:w,lm=(lv==1)?0x3f:0,lv_=(lv==1)?((dA[10]-dS1[9]-m->dW[10])&0x3f):0;
ok=nws(m,q?dE[r]:dA[r],mw,q,lm,lv_,p,q?&xE[r]:&xA[r],q?&dS1[r]:&dS0[r],&sp);}
else if(tp==2){if(dn)s10i=0;ok=nsg(m,dA[10],xA[10],0,0,0,&s10i,&dS0[10],&sp);}
else{mdp_t*c=&m->u.cs.mc[id];if(dn)c->s=0;q4 C0=0,mm=0,mc=0;
if(id==0){C0=dA[10]-dS0[9]-dS1[9]-m->dW[10];mm=xA[9]|xA[8];mc=xE[9]|xE[8];}
else if(id==1){C0=0u-dS0[10]-dS1[10]-m->dW[11];mm=xA[10]|xA[9]|xA[8];mc=xE[10]|xE[9]|xE[8];}
else if(id==2){C0=dA[12]-dE[8]-dS1[11]-m->dW[12];mm=xA[10]|xA[9];mc=xE[11]|xE[10]|xE[9];}
else if(id==3){C0=0u-dS0[16]-dS1[16]-m->dW[17]-dA[9]-dE[9]-dS1[12];mm=xA[16]|xA[15]|xA[14];mc=xE[16]|xE[15]|xE[14]|xE[12]|xE[11]|xE[10];}
else if(id==4){C0=0u-dS0[16]-m->dm[3]-dS1[16]-m->dW[17]-dA[9]-dE[9]-dS1[12];mm=xE[16]|xE[15]|xE[14];mc=xE[12]|xE[11]|xE[10];}
else{C0=0;mm=xA[12]|xA[10];mc=~0;}
ok=nmd_p(C0,mm,mc,c,&m->dm[id],&sp);
if(ok){if(id==0)dE[10]=dA[10]-dS0[9]-m->dm[0];else if(id==1)dE[11]=0u-dS0[10]-m->dm[1];else if(id==2)dE[12]=dA[8]+dA[12]-m->dm[2];else if(id==4)dE[13]=0u-dS0[16]-m->dm[3]-dS1[16]-m->dm[4]-m->dW[17];else if(id==5)dA[13]=dE[13]-dA[9]+dS0[12]+m->dm[5];}}
if(ok){lv++;dn=1;}else{lv--;dn=0;}}}}R 0;
}
int run_full_h930_from_scratch(u8 m0[128],u8 m1[128]){if(!p0_discover_advice_h930())R 0;R find_sha256_r39_collision(m0,m1);}

```
