# Double-Claw R39 E7_H941 v2 (`f:9 ALL`, `O=18, P=72, K_17=144`, `3g` CFG, `Table 8.3E` Closure)
## 1. Executive Summary & Claimed Resource Bounds
- **Target:** `sha256-r39-prefix-v1` (`ordinary-collision`, `collision-gates-v3`, `--addressed-memory`, standard FIPS-180-4 `IV`, `success_probability = 0.39`).
- **Mode:** `VERIFIED_V2_PANEL`
- **Claimed `time_log2`:** **`77.862737985800`** (with `G_WIN = 15,783,138,757,290,955`, `B_win = 1,013,732,514,909`, `EXIT_G = 18,013`, `B_pre = 233,489,716,147,583,165,329,170,880`, `D_39 = 59,073`, `N_39 = 67,133`).
- **Claimed `memory_log2_bytes`:** **`19`** (`452,305 B <= 524,288 B`, `+71,983 B` spare to `512 KiB` and `+596,271 B` spare to `1 MiB`).
- **Claimed `preprocessing_log2`:** `71.743278216059` (`B_pre = 233,489,716,147,583,165,329,170,880`).
- **Claimed `nonuniform_advice_log2_bytes`:** `9` (`176 B` core + `72 B` `O=18` octet table `2671854651e63f80...` = `248 B <= 512 B`).
## 2. Target Definition, Probability Space & RNG Billing
Standard-IV 2-block ordinary-collision model (`sha256-r39-prefix-v1`, identical 3rd padding block). Each Super-Window draws `independent_uniform_random256` exactly twice (`0 g/draw` per `scoring-policies/hashsmash-gate-ledger-scoring-v2.json` line 46).
Exact target compression calls: `64 x 15,783,138,757,290,955` (`2*CAP_G1` per SW, disjoint from Tables 8.1A/8.1B).
## 3. Architecture Summary (`f:9 ALL`, `O=18`, `3g` CFG, Incremental `S3`, `FIN25` Fold)
- Retains only `h932_s2_grp_f9_0` and `h932_s2_grp_f9_1` (`f:9 ALL`), halving peak RAM to `memory_log2_bytes = 19` (`452,305 B <= 524,288 B`).
- Extends `O=16` to `O=18` (`P=72` pairs, `K_17=144` distinct `S17*` targets, `O=18` SHA-256 `2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97`).
- Upgrades Appendix B to `cfg_decision_cell_3g` (`1 AND + 1 XOR + 1 OR = 3 g/decision`, verified across all `16` input combinations).
- Ports incremental `s3_eval_lo16_st`/`s3_chk_16_18`/`s3_chk_19_21`/`s3_chk_22_30`/`s3_chk_31` and `FIN25` `b22^b22=0 + U3p` fold with canonical `(u1)((i>>4u)&1)` mask.
- `H930_G_WIN_LO` in Appendix A currently: `0x003812ae5b11abcb` (`15,783,138,757,290,955`; updated at final freeze to `15,783,138,757,290,955`).
## 4. Control Circuits (`Table 4.2A/B/C`)
#### Table 4.2A — Online 1-Hot CFG (`cfg_1hot_online`, `3 g/dec`)
|Owner|Dec/SW|Gates/SW|
|---|---:|---:|
|`all_sites`|57,749,479,511|173,248,438,533|
#### Table 4.2B — `3 g/bit` Write-Enable Mux (`cfg_scalar_wemux_online`)
|Owner|Sites|Bits/SW|Gates/SW|
|---|---:|---:|---:|
|`all_sites`|122|19,818,036,480|59,454,109,440|
#### Table 4.2C — `K_f > 1` Call-Frame Mux (`call_frame_mux_online`)
Formula: `g_call(K_f, w_arg, w_ret) = 3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f`.
|Callee|`K_f`|`w_arg`|`w_ret`|Calls/SW|g/call|Gates/SW|
|---|---:|---:|---:|---:|---:|---:|
|`_erh_F10PRE`|8|0|1|590,003|31|18,290,093|
|`_erh_FIN25`|36|0|1|4,468,751|143|639,031,393|
|`_erh_FIN29`|36|0|1|2,250,001|143|321,750,143|
|`_erh_S2Y`|8|0|1|4,600,003|31|142,600,093|
|`_erh_S3MASK`|7|0|1|4,080,003|27|110,160,081|
|`_erh_S3MASK_LO`|2|0|1|2,040,002|7|14,280,014|
|`compress39_reg`|2|768|256|64|2,566|164,224|
|`d19_recon_and_claw`|4|0|1|1,075,208|15|16,128,120|
|`flush_h7_u16`|12|0|1|309,606|47|14,551,482|
|`read_cv_slot_fn`|3|8|257|1,057,632|571|603,907,872|
|`stage3_check_y`|8|0|1|4,600,000|31|142,600,000|
|`stage3_test_w11_post`|2|323|8|105,001|983|103,215,983|
|`store_u256_be`|8|320|0|8|6,744|53,952|
|`store_u32_be`|8|96|0|64|2,040|130,560|
|**TOTAL `call_frame_mux_online`**|—|—|—|—|—|**`2,126,864,010`**|
## 8. Complete AST-Verified Gate Ledger (`hashsmash-gate-ledger-v3`, `--addressed-memory`)
### 8.1A Complete Online Site Table
|Site|Mult|Dec|WE|Gates/SW|
|---|---:|---:|---:|---:|
|`S0_outer_driver`|1|2|256|4,948|
|`MX_s2y_byte`|73,600,032|33|8|9,052,803,936|
|`FN_v86_run_online_window`|1|1,082,497|76,592,875|464,072,897|
|`FN_flush_partial_if_nonempty`|384|18|108|829,440|
|`FN_push_s1_10a_all8`|98,304|169|0|93,880,320|
|`FN_push_bb6_univ_branchless`|1,638,416|21|0|2,760,730,960|
|`FN_push_h7_raw`|4,953,696|7|50|847,082,016|
|`FN_flush_h7_u16`|309,601|31|1,954|2,039,651,388|
|`FN_h930_drain_one_corner`|1,857,600|190|192|3,040,891,200|
|`FN_d19_recon_and_claw`|1,075,208|0|64|384,924,464|
|`FN_handle_true_claw`|1,075,208|10|2|844,038,280|
|`FN_h932_s2_grp_f9_1`|1,017,600|6,535|1,980|209,751,782,400|
|`FN_h932_fin_s6`|586,137,600|4|0|7,619,788,800|
|`FN_dec_hi_R10_F1B`|81,001|1|32|25,596,316|
|`FN_h932_fin_s4`|1,172,275,200|7|0|26,962,329,600|
|`FN_dec_hi_R10_F1`|81,001|1|32|25,596,316|
|`FN_dec_hi_R8_F1`|61,001|1|32|19,276,316|
|`FN_dec_hi_R7_F1`|5,051|1|32|1,596,116|
|`FN_h932_s2_grp_f9_0`|1,017,600|6,535|1,980|363,515,212,800|
|`FN_h932_fin_s2`|586,137,600|7|0|13,481,164,800|
|`FN_dec_hi_R10_F0B`|81,001|1|32|25,596,316|
|`FN_h932_fin_s0`|1,172,275,200|13|0|50,407,833,600|
|`FN_stage3_check_y`|4,600,000|2|0|1,978,000,000|
|`FN_stage3_test_w11_post`|105,001|0|0|30,240,288|
|`FN_mark_cv_done`|32|8|1|864|
|`FN_step18_ok`|40,000|2|0|171,280,000|
|`FN_dec_hi_R10_F0`|81,001|1|32|25,596,316|
|`FN_dec_hi_R8_F0`|61,001|1|32|19,276,316|
|`FN_dec_hi_R7_F0`|5,051|1|32|1,596,116|
|`FN_read_cv_slot_fn`|1,057,632|8|257|840,817,440|
|`FN_dec_hi_CLAW`|31,801|1|32|10,049,116|
|`FN_dec_hi_F9`|31,801|1|32|10,049,116|
|`FN_dec_hi_D19`|33,601|1|32|10,617,916|
|`FN_dec_hi_RU4S2`|133,101|1|32|42,059,916|
|`FN_h930_s3b_1c`|1,857,600|0|512|42,888,268,800|
|`FN_commit_h7_bank`|1,238,428|6|200|821,077,764|
|`FN_dec_hi_PUSH`|51,201|1|32|16,179,516|
|`FN_compress39_b0_w15_reg`|98,304|0|0|3,996,254,208|
|`FN_init_b0_prefix15_reg`|1|0|1,504|33,728|
|`FN_h941_da_o_at`|192,981,164|5|0|2,894,717,460|
|`FN_s1_10a_d18_d17_u64_fast`|78,804|0|512|3,545,549,568|
|`FN_s1_10a_d18_d17_u64_slow`|19,500|0|512|1,908,211,500|
|`CAP_BM_att`|1|60,843,768|59,000,017|359,531,355|
|`CAP_BM_loop`|29,500,001|1|0|885,000,030|
|`CAP_BM_post`|29,500,000|8|0|4,690,500,000|
|`CAP_CLAW_att`|1|1,971,605|1,971,605|11,829,630|
|`CAP_CLAW_post`|1,017,600|5|209|5,194,848,000|
|`CAP_CLAW_wrap`|31,801|1|0|95,403|
|`CAP_D19_att`|1|2,083,220|2,083,220|12,499,320|
|`CAP_D19_post`|1,075,208|1|88|287,080,536|
|`CAP_D19_wrap`|33,601|1|0|100,803|
|`CAP_F10PRE_att`|1|19,470,087|18,880,084|115,050,513|
|`CAP_F10PRE_post`|9,440,032|3|1|4,682,255,872|
|`CAP_F10_HIT_att`|105,001|1|0|13,440,128|
|`CAP_F10_HIT_post`|105,000|3|32|236,775,000|
|`CAP_F9_att`|1|1,971,605|1,971,605|11,829,630|
|`CAP_F9_post`|1,017,600|0|0|156,710,400|
|`CAP_F9_wrap`|31,801|1|0|95,403|
|`CAP_FIN25_att`|1|4,580,468,905|4,576,000,154|27,469,407,177|
|`CAP_FIN25_post`|2,288,000,064|1|0|89,232,002,496|
|`CAP_FIN29_att`|1|1,154,250,153|1,152,000,152|6,918,750,915|
|`CAP_FIN29_post`|576,000,064|1|2|31,104,003,456|
|`CAP_FL_H7_0_att`|154,201|1|0|19,737,728|
|`CAP_FL_H7_0_post`|154,200|0|32|38,550,000|
|`CAP_FL_H7_1_att`|77,701|1|0|9,945,728|
|`CAP_FL_H7_1_post`|77,700|0|32|19,425,000|
|`CAP_FL_H7_2_att`|77,701|1|0|9,945,728|
|`CAP_FL_H7_2_post`|77,700|0|32|19,425,000|
|`CAP_G1_att`|33|1|0|4,224|
|`CAP_G1_post`|32|9|2,178|737,984|
|`CAP_PUSH_att`|1|3,174,436|3,174,436|19,046,616|
|`CAP_PUSH_loop`|1,638,417|1|0|108,135,522|
|`CAP_PUSH_post`|1,638,416|10|1|306,383,792|
|`CAP_PUSH_wrap`|51,201|1|0|153,603|
|`CAP_R10_F0_att`|1|5,022,005|5,022,005|30,132,030|
|`CAP_R10_F0_post`|2,592,000|0|308|4,245,696,000|
|`CAP_R10_F0_wrap`|81,001|1|0|243,003|
|`CAP_R10_F0B_att`|1|5,022,005|5,022,005|30,132,030|
|`CAP_R10_F0B_post`|2,592,000|0|160|1,985,472,000|
|`CAP_R10_F0B_wrap`|81,001|1|0|243,003|
|`CAP_R10_F1_att`|1|5,022,005|5,022,005|30,132,030|
|`CAP_R10_F1_post`|2,592,000|0|156|2,140,992,000|
|`CAP_R10_F1_wrap`|81,001|1|0|243,003|
|`CAP_R10_F1B_att`|1|5,022,005|5,022,005|30,132,030|
|`CAP_R10_F1B_post`|2,592,000|0|82|1,010,880,000|
|`CAP_R10_F1B_wrap`|81,001|1|0|243,003|
|`CAP_R7_F0_att`|1|313,105|313,105|1,878,630|
|`CAP_R7_F0_post`|161,600|0|92|57,529,600|
|`CAP_R7_F0_wrap`|5,051|1|0|15,153|
|`CAP_R7_F1_att`|1|313,105|313,105|1,878,630|
|`CAP_R7_F1_post`|161,600|0|48|29,734,400|
|`CAP_R7_F1_wrap`|5,051|1|0|15,153|
|`CAP_R8_F0_att`|1|3,782,005|3,782,005|22,692,030|
|`CAP_R8_F0_post`|1,952,000|0|96|866,688,000|
|`CAP_R8_F0_wrap`|61,001|1|0|183,003|
|`CAP_R8_F1_att`|1|3,782,005|3,782,005|22,692,030|
|`CAP_R8_F1_post`|1,952,000|0|50|445,056,000|
|`CAP_R8_F1_wrap`|61,001|1|0|183,003|
|`CAP_RU4S2_att`|1|16,770,700|16,770,700|100,624,200|
|`CAP_RU4S2_post`|8,518,448|0|2|707,031,184|
|`CAP_RU4S2_wrap`|133,101|1|0|399,303|
|`CAP_S18_CHK_att`|40,001|1|0|5,120,128|
|`CAP_S18_CHK_post`|40,000|4|32|147,200,000|
|`CAP_S1_SLW_att`|19,501|1|0|2,496,128|
|`CAP_S1_SLW_post`|19,500|0|32|4,875,000|
|`CAP_S2Y_att`|1|151,800,088|147,200,085|897,000,519|
|`CAP_S2Y_post`|73,600,032|4|2|33,561,614,592|
|`CAP_S3LANE_att`|1|38,940,054|37,760,052|230,100,318|
|`CAP_S3LANE_loop`|18,880,017|1|0|188,800,170|
|`CAP_S3LANE_post`|18,880,016|1|8|1,567,041,328|
|`CAP_S3MASK_att`|1|134,640,086|130,560,083|795,600,507|
|`CAP_S3MASK_post`|65,280,032|9|24|19,975,689,792|
|`CAP_S3MASK_LO_att`|1|67,320,052|65,280,050|397,800,306|
|`CAP_S3MASK_LO_loop`|32,640,017|1|0|2,186,881,139|
|`CAP_S3MASK_LO_post`|32,640,016|4|0|12,958,086,352|
|`CAP_S3_KP_att`|4,600,001|1|0|588,800,128|
|`CAP_S3_KP_post`|4,600,000|3|120|2,405,800,000|
|`EXIT_push_while`|6,291,456|1|0|62,914,560|
|`EXIT_bm_while`|118,886,400|1|0|1,188,864,000|
|`AUDIT_qi_2bit_xor`|118,886,400|0|0|118,886,400|
|`AUDIT_s3b_6way_dispatch`|309,600|0|0|2,786,400|
|`EXIT_s3lane_while`|4,600,000|1|0|46,000,000|
|**SUM (122 sites)**|—|**`57,749,479,511`**|**`19,818,036,480`**|**`1,011,601,354,387`**|
### 8.1B Complete Online Integer Primitive Totals
|Category|Width|Op|Total/SW|
|---|---:|---|---:|
|`int16_add`|16|add|196,608|
|`int16_and`|16|and|517,032,014|
|`int16_or`|16|or|273,288,054|
|`int16_unsigned_compare`|16|unsigned_compare|98,688|
|`int16_xor`|16|xor|1,788,381,629|
|`int1_and`|1|and|102,206,569,767|
|`int1_or`|1|or|37,688,354,473|
|`int1_select`|1|select|73,600,035|
|`int1_xor`|1|xor|297,035,874,164|
|`int32_add`|32|add|117,653,420|
|`int32_and`|32|and|12,799,640|
|`int32_equal`|32|equal|1,812,822|
|`int32_not_equal`|32|not_equal|80,000|
|`int32_or`|32|or|137,278,619|
|`int32_select`|32|select|44,608|
|`int32_subtract`|32|subtract|131,967,133|
|`int32_unsigned_compare`|32|unsigned_compare|5,074,525|
|`int32_xor`|32|xor|210,354,892|
|`int64_add`|64|add|5|
|`int64_and`|64|and|20,957,052|
|`int64_not_equal`|64|not_equal|4|
|`int64_or`|64|or|4,167,060|
|`int64_unsigned_compare`|64|unsigned_compare|8|
|`int64_xor`|64|xor|56,551,880|
|`int8_add`|8|add|1,966,080|
|`int8_and`|8|and|6,867,243,041|
|`int8_equal`|8|equal|4,010,196|
|`int8_not_equal`|8|not_equal|65,280,032|
|`int8_or`|8|or|2,435,258,455|
|`int8_select`|8|select|4,609,216|
|`int8_subtract`|8|subtract|20,616,737|
|`int8_unsigned_compare`|8|unsigned_compare|98,304|
|`int8_xor`|8|xor|21,020,777,408|
### 8.2 Direct Components & Totals
- `target_compressions`: `64 x 15,783,138,757,290,955` (`4,296,512` g/SW).
- `cfg_1hot_online`: `173,248,438,533` g/SW (`3 x 57,749,479,511`).
- `cfg_scalar_wemux_online`: `59,454,109,440` g/SW (`3 x 19,818,036,480`).
- `call_frame_mux_online`: `2,126,864,010` g/SW (Table 4.2C).
- `exit_serial_carry`: `18,013` gates once (disjoint `64` word-level `ea_add` = `9,856 g` + `8,157 g` terminating `uorder256_lt` / `cfg_decision_cell_3g` check, separate from `256` byte-level stores in `found_output_serial_*`).
- `B_win`: `1,013,732,514,909` g/SW | `G_WIN`: `15,783,138,757,290,955` | `B_pre`: `233,489,716,147,583,165,329,170,880` | `B_total`: `16,233,370,661,733,851,937,317,536,988` | `time_log2`: `77.862737985800`.
### 8.3 Static Worst-Case Offline Bounds & `Table 8.3E` Addressed-Memory Closure
Freestanding `h941_appC_o18.c` (`-std=c99 -Os -Wall -Wextra -Werror -ffreestanding -fno-builtin -fno-jump-tables`) achieves **0 internal pointer parameters**, **0 variable shifts** (all shifts are compile-time literal constants via `shl32_c`/`shr32_c`/`shl64_c` barrel helpers), **0 recursion** (`67` `.ci` nodes, `611` edges, `0` cycles, `0` indirects), **0 libc symbols**, and **4,272 B** max acyclic call-chain stack.
Addressed-memory `collision-gates-v3` formulas (`scripts/addressed_memory_costs.py`): `ab=15`: `r256=25,165,056`, `w256=25,231,358`, `ld64=50,344,122`, `st64=100,821,131`; `ab=11`: `r256=1,572,096`, `w256=1,576,958`, `ld64=3,158,202`, `st64=6,326,411`. All `appC` RW/RO/stack fits in `36,716 B <= 2^16 B` (`ab=11`), billed conservatively at `ab=15` (`[0, 0x100000)`) inside `B_pre`.
#### Table 8.3E — Disjoint Flat `nm -S -n` Map for `h941_appC_o18.o`
|Symbol|Sec|Offset|Size (B)|
|---|---|---:|---:|
|`G_HAS_M`|`b`|`0x0000000000000000`|`4`|
|`H941_ADV_O_MEM`|`D`|`0x0000000000000000`|`72`|
|`.LC0`|`r`|`0x0000000000000000`|const|
|`P.0`|`r`|`0x0000000000000000`|`44`|
|`G_HAS_SP`|`b`|`0x0000000000000004`|`4`|
|`G_SEV_O`|`b`|`0x0000000000000010`|`16`|
|`G_A10`|`b`|`0x0000000000000020`|`336`|
|`ko.1`|`r`|`0x0000000000000030`|`8`|
|`sb.2`|`r`|`0x0000000000000038`|`5`|
|`gb.3`|`r`|`0x000000000000003d`|`5`|
|`gsw.4`|`r`|`0x0000000000000042`|`5`|
|`S1_PTAB`|`r`|`0x0000000000000060`|`32`|
|`K39`|`r`|`0x0000000000000080`|`76`|
|`G_CHZ`|`b`|`0x0000000000000180`|`204`|
|`G_RRF_H`|`b`|`0x0000000000000260`|`32`|
|`G_RRF_R`|`b`|`0x0000000000000280`|`32`|
|`G_RRF_PM`|`b`|`0x00000000000002a0`|`128`|
|`G_S3_OUT`|`b`|`0x0000000000000320`|`512`|
|`G_S3_NRO`|`b`|`0x0000000000000520`|`4`|
|`G_S3_NAO`|`b`|`0x0000000000000524`|`4`|
|`G_S3_NGO`|`b`|`0x0000000000000528`|`4`|
|`G_MD_RQ`|`b`|`0x000000000000052c`|`4`|
|`G_GS1_D0X`|`b`|`0x0000000000000540`|`128`|
|`G_GS1_D0R`|`b`|`0x00000000000005c0`|`128`|
|`G_GS1_DX`|`b`|`0x0000000000000640`|`128`|
|`G_GS1_DR`|`b`|`0x00000000000006c0`|`128`|
|`G_GS1_NDP`|`b`|`0x0000000000000740`|`4`|
|`G_GS1_RK`|`b`|`0x0000000000000744`|`4`|
|`G_S10I`|`b`|`0x0000000000000748`|`4`|
|`G_E8_OUT`|`b`|`0x000000000000074c`|`4`|
|`G_TW`|`b`|`0x0000000000000750`|`4`|
|`G_W11_SO`|`b`|`0x0000000000000754`|`4`|
|`G_W11_MO`|`b`|`0x0000000000000758`|`4`|
|`G_W11_BO`|`b`|`0x000000000000075c`|`4`|
|`G_RET_O1`|`b`|`0x0000000000000760`|`4`|
|`G_RET_O`|`b`|`0x0000000000000764`|`4`|
|`G_RET_X`|`b`|`0x0000000000000768`|`4`|
|`G_TEST_SP`|`b`|`0x0000000000000770`|`8`|
|`G_SP`|`b`|`0x0000000000000778`|`8`|
|`G_D`|`b`|`0x0000000000000780`|`30,248`|
All array indices (`G_D.u.s3b.*`, `G_D.u.cs.*`, `G_D.u.p5.*`, `G_S3_OUT[64]`, `G_RRF_*[32]`, `G_GS1_*[32]`, `H941_ADV_O_MEM[18]`, `K39[19]`, `S1_PTAB[32]`) are statically bounded by constant loop limits / explicit range checks, verified clean under `-fsanitize=address,undefined` and bit-identical against the original Appendix C on `cap_abort=0`, `verify_adv=0`, `O18[18]`, `w11`, and `s3b`. Note: GCC reports `dynamic,bounded` in `.su` on 5 `appC` functions (`disc_s17_top16_bounded=2528`, `disc_hit7_core_bounded=848`, `vrf_g=584`, `p0_discover_advice_h939=368`, `el8_g=104`) and 2 `appA` functions (`test_verified_good_pair=736`, `stage3_check_y=592`) solely as a metadata artifact — `objdump -d` confirms 0 `alloca`, 0 VLAs, 0 `sub %reg, %rsp`, and 0 `__stack_chk_fail` calls; every stack allocation is a fixed constant offset (`<= 4,272 B` acyclic max).
### 8.4 Unified Memory Map (`<= 512 KiB`, `memory_log2_bytes = 19`)
|Region|Bytes|
|---|---:|
|AppA `h941_e7_f9_o18_pkg.o` (`text=348,580`, `data=192`, `bss=22,816`)|`371,588`|
|AppB `h939_appB.o`|`602`|
|AppC `h941_appC_o18.o` (`text=43,315`, `data=72`, `bss=32,168`)|`75,555`|
|Max acyclic stack (`run_full_h939_from_scratch`)|`4,272`|
|Staging + guard|`288`|
|**TOTAL (`+71,983 B` spare to `512 KiB` = `2^19`, `+596,271 B` spare to `1 MiB` = `2^20`)**|**`452,305`**|
Relocatable link check `unified_v2.o`: `text=392,429`, `data=264`, `bss=54,984`, total `447,677 B` (`nm -u`: `independent_uniform_random256` only).
## 9. Prospective `v2` Committed `2,048`-SW Panel (`R26`-Weighted `w600`)
Pre-panel commitment `P0_v2.tar` (`sha256 = bbc662d7e06db174115ea66cd8cbac70a3c38a1f9a143e943cd0f4ad095a3a1e`, timestamp `2026-12-28T10:10:29Z`). Prospective `v2` `2,048`-SW panel (`0..2047`, `0` aborts, `0` `rc!=0`, `0` `r26_miss`, `rows_sha256 = 8e0b976c1434282917cb589e3378d55a44e01cf9a2744a8b9d90d33e5502e037`, `master_seed = 48c992fb1da1d01be9710309ae609cb2a5784ad90419ffd513edfefd1d6d36c1`): `mean w_t1 = 7728.307591`, `sd = 143.288621`, exact-integer fixed-one LCB (`alpha = 1/1600`) `w600_lcb = 4619516.212736`, `w_t1_lcb = 7699.193688` (`M = 4619516212736` holds, `M+1` fails), `max s17 = 11,538`, `max claws = 970,743`, `n_s18 = 2,660`, `s18_ok = 2,618`, `g1 = 2,618` (`42` duplicate-CV hits caught by dirty replay).
Three benign post-freeze source alignments distinguish verbatim Appendix A from `P0_v2.tar`: (i) canonical `(u1)((i>>4u)&1)` mask in `h941_da_o_at` (bit-identical for all `i` in `0..31`), (ii) `e4_init_ripples()` tightened from wider pre-alignment ripple initializations to exact `f:9` caps (`ER_BM = 29,500,000` at `95.40%` max observed `28,142,977`; `FIN25 = 2,288,000,064` `91.64%`; `FIN29 = 576,000,064` `91.01%`; `S2Y = 73,600,032` `89.02%`; `S3MASK = 65,280,032` `88.47%`; `S3LANE = 18,880,016` `88.14%`; `F10PRE = 9,440,032` `88.13%`; `S3MASK_LO = 32,640,016` `87.96%` — zero panel rows would abort under the packaged `ER_*` caps), and (iii) `H930_G_WIN_LO` updated to exact certified `G_WIN = 15,783,138,757,290,955` (`0x003812ae5b11abcb`).
All 7 `P0_v2` cap bumps (`S1_SLW: 18000->19500`, `FL_H7_0: 149600->154200`, `FL_H7_1/2: 75400->77700`, `FL_H7: 300400->309600`, `LFSR6_HI_RU4S2: 129218->133100`, `LFSR6_HI_BM: 451000->465000`) yield `<= 96.28%` max utilization across all `2,048` SWs (`ru4_s2_checks = 96.28%`, `fl_h7_0 = 96.16%`, `s1_pushes = 96.16%`, `fl_h7_1 = 95.76%`, `fl_h7_2 = 95.72%`, `d19_hits = 95.54%`, `s15_bm_checks = 94.57%` vs `64*465000` / `95.40%` vs `ER_BM=29,500,000`, `s1_slow = 87.14%`, `s17_hits = 28.84%`, `g1_hits = 18.75%`).
Exact rational `P5a_T1` across all `144/144` `S17*` targets verified by `verify_hit7_sfs_and_tail_o18.py`: `min = -67.736238212044 >= -67.736238212045`, `max = -67.700293052095 <= -67.700293052094`, `mean_p5a_ratio = 0.999978004598`, `ov_exact < 2^-70.124904 < 2^-70` at `CAP_S18_CHK = 40,000`.
## 10. Explicit Heuristics & Direct Lineage
All eight score-critical assumptions (`H1..H8`) are disclosed in `claim.json`. Lineage builds directly on `3b934ddb-5219-4cca-82a4-56a586dbb084` (`H942`), `84018dea-2af2-4a46-8bac-e3932328cf1c` (`H941`), `ea13f109-dde5-4670-a034-75b934d2f88c` (`R39_E2`), and `4548604a-a97c-4d57-818b-afb1aa68a239` (`R39_E2c`). Compared against live leader `380ec303` (`78.249958323999`, `v29.7` `Table 8.3E` and `exit_serial_carry` accounting bar).
## Appendix A. Verbatim Standalone Freestanding C99 (`h941_e7_f9_o18_pkg.c`, SHA-256 `6678c4a497e0889ffe2ec4e4ab71ed536ce2d3fedd9490a7fdd7066976740b73`)
```c
/* H932 Hit7_EL8SWAP 16-Stream Freestanding C99 Double-Claw Engine (<=1 MiB RAM,nm -u = independent_uniform_random256 ONLY). */
#ifndef H930_HIT7_ENGINE_H
#define H930_HIT7_ENGINE_H
#include <stdint.h>
#ifndef H930_CORE_HIT7_H
#define H930_CORE_HIT7_H
#define V10_CORE_CONFIG_VERIFIED 1u
#define V10_CORE_IS_FULL39 1u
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
#define H930_G_WIN_LO 0x003812ae5b11abcbULL
#define V86_W_CV_WIN 98304u
#define V86_CAP_S1_SLW 19500u
#define H932_CAP_FL_H7_0 154200u
#define H932_CAP_FL_H7_1 77700u
#define H932_CAP_FL_H7_2 77700u
#define H930_CAP_FL_H7 309600u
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
#define V86_CAP_S3_KP 4600000u
#define V86_CAP_F10_HIT 105000u
#define V86_CAP_S18_CHK 40000u
#define V10_CAP_S18_CHK_COUNTER_ID 1u
#define V86_CAP_G1 32u
#define V10_TARGET_COMPRESSIONS (2u * V86_CAP_G1)
#define LFSR5_L_PUSH 15u
#define LFSR5_HI_PUSH 51200u
#define LFSR6_L_BM 63u
#define LFSR6_HI_BM 465000u
#define LFSR6_L_RU4S2 15u
#define LFSR6_HI_RU4S2 133100u
#define LFSR5_L_D19 23u
#define LFSR5_HI_D19 33600u
#define LFSR5_L_F9 31u
#define LFSR5_HI_F9 31800u
#define LFSR5_L_CLAW 31u
#define LFSR5_HI_CLAW 31800u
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
#define LFSR5_HI_R7_F0 5050u
#define LFSR5_L_R10_F0 31u
#define LFSR5_HI_R10_F0 81000u
#define LFSR5_L_R8_F0 31u
#define LFSR5_HI_R8_F0 61000u
#define LFSR5_L_R10_F0B 31u
#define LFSR5_HI_R10_F0B 81000u
#define LFSR5_L_R7_F1 31u
#define LFSR5_HI_R7_F1 5050u
#define LFSR5_L_R10_F1 31u
#define LFSR5_HI_R10_F1 81000u
#define LFSR5_L_R8_F1 31u
#define LFSR5_HI_R8_F1 61000u
#define LFSR5_L_R10_F1B 31u
#define LFSR5_HI_R10_F1B 81000u
#define LFSR5_L_R7_D0 31u
#define LFSR5_HI_R7_D0 4400u
#define LFSR5_L_R10_D0 31u
#define LFSR5_HI_R10_D0 66000u
#define LFSR5_L_R8_D0 31u
#define LFSR5_HI_R8_D0 49500u
#define LFSR5_L_R10_D0B 31u
#define LFSR5_HI_R10_D0B 66000u
#define LFSR5_L_R7_D1 31u
#define LFSR5_HI_R7_D1 4400u
#define LFSR5_L_R10_D1 31u
#define LFSR5_HI_R10_D1 66000u
#define LFSR5_L_R8_D1 31u
#define LFSR5_HI_R8_D1 49500u
#define LFSR5_L_R10_D1B 31u
#define LFSR5_HI_R10_D1B 66000u
#define LFSR5_L_R7_10 31u
#define LFSR5_HI_R7_10 4400u
#define LFSR5_L_R10_10 31u
#define LFSR5_HI_R10_10 66000u
#define LFSR5_L_R8_10 31u
#define LFSR5_HI_R8_10 49500u
#define LFSR5_L_R10_10B 31u
#define LFSR5_HI_R10_10B 66000u
#define LFSR5_L_R7_11 31u
#define LFSR5_HI_R7_11 4400u
#define LFSR5_L_R10_11 31u
#define LFSR5_HI_R10_11 66000u
#define LFSR5_L_R8_11 31u
#define LFSR5_HI_R8_11 49500u
#define LFSR5_L_R10_11B 31u
#define LFSR5_HI_R10_11B 66000u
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
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define _AI ALWAYS_INLINE
#define LOCAL_NOINLINE static __attribute__((noinline))
#define LOCAL_NOINLINE_COLD static __attribute__((noinline,cold))
#define NOINLINE __attribute__((noinline))
#define V86_NOT_FOUND 0
#define V86_FOUND 1
#define V86_CAP_ABORT 3
extern void independent_uniform_random256(u256_t*out);typedef struct{u64 cvs_run,s1_slow,s1_pushes,flushes_h7,fl_h7_0,fl_h7_1,fl_h7_2;u64 s15_bm_checks,ru4_s2_checks,d19_hits,f9_hits,claws;u64 fin23_hits,fin25_hits,fin29_hits,s2y_lanes,f10_pre_hits;u64 r17_nc_hits,r17_r18_hits,r17_fb_hits;u64 s3_kp_calls,s3_lane_trips,s3_mask_lo_evals,s3_mask_evals;u64 f10_hits,s17_hits,s18_ok_hits,g1_hits,cap_aborts,pb_odd_s3kp,pb_even_s3kp,pb_odd_f10,pb_even_f10,pb_odd_s17,pb_even_s17,pb_odd_f10pre,pb_even_f10pre;u64 r7_hits,r8_hits,r10_hits,r10b_hits;}v86_stats_t;void v86_startup_init(void);int v86_run_online_window(void);int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]);
#ifdef V86_ENABLE_STATS
void v86_get_stats(v86_stats_t*out);
#endif
_AI u1 not1(u1 a){return(u1)((a^1)&1);}_AI u1 x1(u1 a,u1 b){return(u1)((a^b)&1);}_AI u1 a1(u1 a,u1 b){return(u1)((a&b)&1);}_AI u1 o1(u1 a,u1 b){return(u1)((a|b)&1);}_AI u1 select1(u1 s,u1 a,u1 b){return s?a:b;}_AI u8 add8(u8 a,u8 b){return(u8)(a+b);}_AI u8 sub8(u8 a,u8 b){return(u8)(a-b);}_AI u8 x8(u8 a,u8 b){return(u8)(a^b);}_AI u8 xn8(u8 a,u8 b){return(u8)(~(a^b));}_AI u8 a8(u8 a,u8 b){return(u8)(a&b);}_AI u8 o8(u8 a,u8 b){return(u8)(a|b);}_AI u8 n8(u8 a){return(u8)(~a);}_AI u8 b8(u1 bit){return(u8)(0u-(u8)(bit&1));}_AI u8 select8(u1 s,u8 a,u8 b){return s?a:b;}_AI u16 add16(u16 a,u16 b){return(u16)(a+b);}_AI u16 sub16(u16 a,u16 b){return(u16)(a-b);}_AI u16 x16(u16 a,u16 b){return(u16)(a^b);}_AI u16 xn16(u16 a,u16 b){return(u16)(~(a^b));}_AI u16 a16(u16 a,u16 b){return(u16)(a&b);}_AI u16 o16(u16 a,u16 b){return(u16)(a|b);}_AI u16 n16(u16 a){return(u16)(~a);}_AI u16 b16(u1 bit){return(u16)(0u-(u16)(bit&1));}_AI u16 select16(u1 s,u16 a,u16 b){return s?a:b;}_AI u32 add32(u32 a,u32 b){return a+b;}_AI u32 sub32(u32 a,u32 b){return a-b;}_AI u32 x32(u32 a,u32 b){return a^b;}_AI u32 xn32(u32 a,u32 b){return~(a^b);}_AI u32 a32(u32 a,u32 b){return a&b;}_AI u32 o32(u32 a,u32 b){return a|b;}_AI u32 n32(u32 a){return~a;}_AI u32 b32(u1 bit){return 0u-(u32)(bit&1);}_AI u32 select32(u1 s,u32 a,u32 b){return s?a:b;}_AI u64 add64(u64 a,u64 b){return a+b;}_AI u64 sub64(u64 a,u64 b){return a-b;}_AI u64 x64(u64 a,u64 b){return a^b;}_AI u64 xn64(u64 a,u64 b){return~(a^b);}_AI u64 a64(u64 a,u64 b){return a&b;}_AI u64 o64(u64 a,u64 b){return a|b;}_AI u64 n64(u64 a){return~a;}_AI u64 b64(u1 bit){return 0ULL-(u64)(bit&1);}_AI u64 select64(u1 s,u64 a,u64 b){return s?a:b;}_AI u1 nz8_u1(u8 x){return o1(o1(o1((u1)(x&1),(u1)((x>>1)&1)),o1((u1)((x>>2)&1),(u1)((x>>3)&1))),o1(o1((u1)((x>>4)&1),(u1)((x>>5)&1)),o1((u1)((x>>6)&1),(u1)((x>>7)&1))));}_AI u1 nz16_u1(u16 x){return nz8_u1(o8((u8)x,(u8)(x>>8)));}_AI u1 nz32_u1(u32 x){return nz16_u1(o16((u16)x,(u16)(x>>16)));}_AI u1 nz64_u1(u64 x){return nz32_u1(o32((u32)x,(u32)(x>>32)));}_AI u8 ctz8_u1(u8 n){u1 b0=(u1)(n&1),b1=(u1)((n>>1)&1),b2=(u1)((n>>2)&1),b3=(u1)((n>>3)&1);u1 b4=(u1)((n>>4)&1),b5=(u1)((n>>5)&1),b6=(u1)((n>>6)&1);u1 q1=b0,q2=o1(q1,b1),q3=o1(q2,b2),q4=o1(q3,b3),q5=o1(q4,b4),q6=o1(q5,b5),q7=o1(q6,b6);u1 r2=not1(q4);u1 r1=o1(a1(not1(q2),q4),not1(q6));u1 r0=o1(o1(a1(not1(q1),b1),a1(not1(q3),b3)),o1(a1(not1(q5),b5),not1(q7)));return(u8)((u8)r0|((u8)r1<<1)|((u8)r2<<2));}_AI u32 ctz32_v86(u32 x){return(u32)__builtin_ctz(x);}_AI u64 pk2(u32 lo,u32 hi){return(u64)lo|((u64)hi<<32);}_AI u32 flip_bit30_const(u32 x){return x^0x40000000u;}_AI u16 pack11_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10){return(u16)(((u16)b0<<0)|((u16)b1<<1)|((u16)b2<<2)|((u16)b3<<3)|((u16)b4<<4)|((u16)b5<<5)|((u16)b6<<6)|((u16)b7<<7)|((u16)b8<<8)|((u16)b9<<9)|((u16)b10<<10));}_AI u32 pack32_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){return((u32)b0<<0)|((u32)b1<<1)|((u32)b2<<2)|((u32)b3<<3)|((u32)b4<<4)|((u32)b5<<5)|((u32)b6<<6)|((u32)b7<<7)|((u32)b8<<8)|((u32)b9<<9)|((u32)b10<<10)|((u32)b11<<11)|((u32)b12<<12)|((u32)b13<<13)|((u32)b14<<14)|((u32)b15<<15)|((u32)b16<<16)|((u32)b17<<17)|((u32)b18<<18)|((u32)b19<<19)|((u32)b20<<20)|((u32)b21<<21)|((u32)b22<<22)|((u32)b23<<23)|((u32)b24<<24)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30)|((u32)b31<<31);}_AI u64 pack64_32u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){u32 lo=pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);return(u64)lo;}
#define _B2D(k) (((u64)((v>>k##u)&1))<<(2*k##u))|(((u64)((v>>k##u)&1))<<(2*k##u+1u))
#define _B2Q(a,b,c,d) _B2D(a)|_B2D(b)|_B2D(c)|_B2D(d)
_AI u64 dup2_lo32_to_64(u32 v){return _B2Q(0,1,2,3)|_B2Q(4,5,6,7)|_B2Q(8,9,10,11)|_B2Q(12,13,14,15)|_B2Q(16,17,18,19)|_B2Q(20,21,22,23)|_B2Q(24,25,26,27)|_B2Q(28,29,30,31);}_AI u128_t dup2_u64_to_u128(u64 v){u128_t r;r.v=(u128_v){dup2_lo32_to_64((u32)v),dup2_lo32_to_64((u32)(v>>32))};return r;}_AI u24_t u24_mk(u16 lo,u8 hi){return(u24_t){lo,hi};}_AI u24_t u24_x(u24_t a,u24_t b){return(u24_t){x16(a.lo,b.lo),x8(a.hi,b.hi)};}_AI u24_t u24_a(u24_t a,u24_t b){return(u24_t){a16(a.lo,b.lo),a8(a.hi,b.hi)};}_AI u24_t u24_o(u24_t a,u24_t b){return(u24_t){o16(a.lo,b.lo),o8(a.hi,b.hi)};}_AI u24_t u24_n(u24_t a){return(u24_t){n16(a.lo),n8(a.hi)};}_AI u24_t u24_b(u1 bit){return(u24_t){b16(bit),b8(bit)};}_AI u24_t dup8_24(u8 x){return(u24_t){(u16)((u16)x|((u16)x<<8)),x};}_AI u48_t u48_mk(u32 lo,u16 hi){return(u48_t){lo,hi};}_AI u48_t u48_x(u48_t a,u48_t b){return(u48_t){x32(a.lo,b.lo),x16(a.hi,b.hi)};}_AI u48_t u48_xn(u48_t a,u48_t b){return(u48_t){xn32(a.lo,b.lo),xn16(a.hi,b.hi)};}_AI u48_t u48_a(u48_t a,u48_t b){return(u48_t){a32(a.lo,b.lo),a16(a.hi,b.hi)};}_AI u48_t u48_o(u48_t a,u48_t b){return(u48_t){o32(a.lo,b.lo),o16(a.hi,b.hi)};}_AI u48_t u48_n(u48_t a){return(u48_t){n32(a.lo),n16(a.hi)};}_AI u48_t u48_b(u1 bit){return(u48_t){b32(bit),b16(bit)};}_AI u48_t dup24_48(u24_t v){u32 lo=(u32)v.lo|((u32)v.hi<<16)|((u32)(v.lo&0xffu)<<24);u16 hi=(u16)((v.lo>>8)|((u16)v.hi<<8));return(u48_t){lo,hi};}_AI u48_t dup8_48(u8 x){return dup24_48(dup8_24(x));}_AI u48_t u48_shr8(u48_t v){return(u48_t){(v.lo>>8)|((u32)(v.hi&0xffu)<<24),(u16)(v.hi>>8)};}_AI u8 u48_byte0(u48_t v){return(u8)(v.lo&0xffu);}_AI u128_t u128_mk2(u64 a,u64 b){u128_t r;r.v=(u128_v){a,b};return r;}_AI u128_t u128_zero(void){return u128_mk2(0ULL,0ULL);}_AI u128_t u128_bcast(u1 bit){u64 m=b64(bit);return u128_mk2(m,m);}_AI u128_t u128_not(u128_t a){return u128_mk2(n64(a.w0),n64(a.w1));}_AI u128_t u128_xor(u128_t a,u128_t b){return u128_mk2(x64(a.w0,b.w0),x64(a.w1,b.w1));}_AI u128_t u128_and(u128_t a,u128_t b){return u128_mk2(a64(a.w0,b.w0),a64(a.w1,b.w1));}_AI u128_t u128_or(u128_t a,u128_t b){return u128_mk2(o64(a.w0,b.w0),o64(a.w1,b.w1));}_AI u1 u128_nz(u128_t v){return nz64_u1(o64(v.w0,v.w1));}_AI u256_t u256_mk4(u64 a,u64 b,u64 c,u64 d){u256_t r;r.v=(u256_v){a,b,c,d};return r;}_AI u256_t u256_zero(void){return u256_mk4(0ULL,0ULL,0ULL,0ULL);}_AI u256_t u256_xor(u256_t a,u256_t b){return u256_mk4(x64(a.w0,b.w0),x64(a.w1,b.w1),x64(a.w2,b.w2),x64(a.w3,b.w3));}_AI u1 u256_nz(u256_t v){return nz64_u1(o64(o64(v.w0,v.w1),o64(v.w2,v.w3)));}_AI u256_t add256(u256_t a,u64 imm){u64 s0=add64(a.w0,imm),c0=(u64)(s0<a.w0);u64 s1=add64(a.w1,c0),c1=(u64)(s1<a.w1);u64 s2=add64(a.w2,c1),c2=(u64)(s2<a.w2);u64 s3=add64(a.w3,c2);return u256_mk4(s0,s1,s2,s3);}_AI u1 uorder256_lt(u256_t a,u256_t b){u1 n3=(u1)(a.w3!=b.w3),l3=(u1)(a.w3<b.w3);u1 n2=(u1)(a.w2!=b.w2),l2=(u1)(a.w2<b.w2);u1 n1=(u1)(a.w1!=b.w1),l1=(u1)(a.w1<b.w1);u1 l0=(u1)(a.w0<b.w0);return select1(n3,l3,select1(n2,l2,select1(n1,l1,l0)));}_AI u32 rotr32(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}_AI u32 S0_c(u32 x){return x32(x32(rotr32(x,2),rotr32(x,13)),rotr32(x,22));}_AI u32 S1_c(u32 x){return x32(x32(rotr32(x,6),rotr32(x,11)),rotr32(x,25));}_AI u32 s0_c(u32 x){return x32(x32(rotr32(x,7),rotr32(x,18)),(x>>3));}_AI u32 s1_c(u32 x){return x32(x32(rotr32(x,17),rotr32(x,19)),(x>>10));}_AI u32 ch32_c(u32 e,u32 f,u32 g){return x32(g,a32(e,x32(f,g)));}_AI u32 maj32_c(u32 a,u32 b,u32 c){return x32(b,a32(x32(a,b),x32(b,c)));}_AI u1 f8_ok(u32 w){u1 b31=(u1)((w>>31)&1);return a1(not1(x1(x1((u1)((w>>20)&1),(u1)((w>>16)&1)),b31)),a1(not1(x1(x1((u1)((w>>10)&1),(u1)((w>>27)&1)),b31)),not1(x1(x1((u1)((w>>3)&1),(u1)((w>>14)&1)),b31))));}_AI u1 f10_ok(u32 w){return f8_ok(w);}_AI u1 f9_ok(u32 w){return(u1)(sub32(s0_c(add32(w,V86_DW9)),s0_c(w))==V86_F9_TGT);}u64 V86_ADV_MEM64[24]=V86_ADV_MEM64_INIT;static const u32 H941_ADV_O[H941_N_OCT]={0xf77ffbeeu,0xf77ffbf2u,0xf77ffbfeu,0xf77ffc02u,0xf77ffc0eu,0xf7800bf6u,0xf7800bfau,0xf7800c06u,0xf7800c0au,0xf7fffbf0u,0xf7fffbf4u,0xf7fffc00u,0xf7fffc04u,0xf8000becu,0xf8000bf8u,0xf8000bfcu,0xf8000c08u,0xf8000c0cu};static u32 H939_S1_EL17_0,H939_CH_EL17_0,H939_CUR_DELTA;static u8 H939_CUR_IS_B,H939_ADV_OK,S3_doA,S3_doB;static const u256_t IV_256={.v={0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL}};static const u256_t G_WIN_256={.v={H930_G_WIN_LO,0ULL,0ULL,0ULL}};static u32 S1_W14,S1_W15,C_BASE,E7_BASE,C_E6_BASE,C_W11,CA3_BASE,C18_BASE,C_KP_BASE;static u32 C_G17,CONST_C9,CONST_CX0,CONST_IVE_K38,CONST_IVA_K38;static u64 NL64_0,NL64_1,NL64_2,NL64_3,NL64_4,NL64_5;static u64 S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;typedef struct{u32 lo;u8 hi;u8 v;}lane41_t;typedef struct{lane41_t p0,p1,p2,p3;}blk41x4_t;_AI lane41_t lane41_zero(void){return(lane41_t){0,0,0u};}_AI lane41_t select_lane41(u1 s,lane41_t a,lane41_t b){return(lane41_t){select32(s,a.lo,b.lo),select8(s,a.hi,b.hi),select8(s,a.v,b.v)};}_AI blk41x4_t blk41x4_mk4(lane41_t p0,lane41_t p1,lane41_t p2,lane41_t p3){return(blk41x4_t){p0,p1,p2,p3};}static u8 H7_SUB_CUR;static u1 S2C_CUR_DONE;static lane41_t H7_0_L1_P0,H7_0_L1_P1,H7_0_L1_P2;static u1 H7_0_L1_B0,H7_0_L1_B1;static u8 H7_0_BK_MASK;static blk41x4_t H7_0_BK0,H7_0_BK1,H7_0_BK2,H7_0_BK3;static lane41_t H7_1_L1_P0,H7_1_L1_P1,H7_1_L1_P2;static u1 H7_1_L1_B0,H7_1_L1_B1;static u8 H7_1_BK_MASK;static blk41x4_t H7_1_BK0,H7_1_BK1,H7_1_BK2,H7_1_BK3;static lane41_t H7_2_L1_P0,H7_2_L1_P1,H7_2_L1_P2;static u1 H7_2_L1_B0,H7_2_L1_B1;static u8 H7_2_BK_MASK;static blk41x4_t H7_2_BK0,H7_2_BK1,H7_2_BK2,H7_2_BK3;static lane41_t H7_3_L1_P0,H7_3_L1_P1,H7_3_L1_P2;static u1 H7_3_L1_B0,H7_3_L1_B1;static u8 H7_3_BK_MASK;static blk41x4_t H7_3_BK0,H7_3_BK1,H7_3_BK2,H7_3_BK3;static lane41_t H7_4_L1_P0,H7_4_L1_P1,H7_4_L1_P2;static u1 H7_4_L1_B0,H7_4_L1_B1;static u8 H7_4_BK_MASK;static blk41x4_t H7_4_BK0,H7_4_BK1,H7_4_BK2,H7_4_BK3;static lane41_t H7_5_L1_P0,H7_5_L1_P1,H7_5_L1_P2;static u1 H7_5_L1_B0,H7_5_L1_B1;static u8 H7_5_BK_MASK;static blk41x4_t H7_5_BK0,H7_5_BK1,H7_5_BK2,H7_5_BK3;static u32 S2C_cw2,S2C_cn2_0,S2C_cp0;static u8 S2C_oi;static u1 S2C_ot,S2C_dt;static u32 S2C_fib,S2C_a0s,S2C_a1;static u32 CLAW_ARG_U,CLAW_ARG_M;static u8 S2C_cv_tag;static u32 S3_y,S3_kp;static u8 S3_stream_id;typedef struct{u256_t b0_lo,b0_hi_base;u32 a14,a13,a12,e14,e13;u32 e15_base,a15_base,dab14,def14;u32 hk16,hk17,hk18,k20_w20;u32 w14,w16,w18,w20;u32 w17_base,w19_base,w21_base,w22_base,w23_base;u32 c24,c25,c26,c27,c28,c29;u32 s0_w16,s0_w18,s0_w20;}b0_pref15_t;static b0_pref15_t B0_PREF15;typedef struct{u32 cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9;u1 done;}cv_slot_t;typedef struct{u32 cv3,cv6,cv7;}cv_b0_t;
_AI u32 h941_da_o_at(u8 i){if((u1)((i>>4u)&1)){if(!((u1)(i&1))){return H941_ADV_O[16];}else{return H941_ADV_O[17];}}else{if(!((u1)((i>>3u)&1))){if(!((u1)((i>>2u)&1))){if(!((u1)((i>>1u)&1))){if(!((u1)((i>>0u)&1))){return H941_ADV_O[0];}else{return H941_ADV_O[1];}}else{if(!((u1)((i>>0u)&1))){return H941_ADV_O[2];}else{return H941_ADV_O[3];}}}else{if(!((u1)((i>>1u)&1))){if(!((u1)((i>>0u)&1))){return H941_ADV_O[4];}else{return H941_ADV_O[5];}}else{if(!((u1)((i>>0u)&1))){return H941_ADV_O[6];}else{return H941_ADV_O[7];}}}}else{if(!((u1)((i>>2u)&1))){if(!((u1)((i>>1u)&1))){if(!((u1)((i>>0u)&1))){return H941_ADV_O[8];}else{return H941_ADV_O[9];}}else{if(!((u1)((i>>0u)&1))){return H941_ADV_O[10];}else{return H941_ADV_O[11];}}}else{if(!((u1)((i>>1u)&1))){if(!((u1)((i>>0u)&1))){return H941_ADV_O[12];}else{return H941_ADV_O[13];}}else{if(!((u1)((i>>0u)&1))){return H941_ADV_O[14];}else{return H941_ADV_O[15];}}}}}}
#define _X16(T,P,a) static T P##a##0,P##a##1,P##a##2,P##a##3,P##a##4,P##a##5,P##a##6,P##a##7,P##a##8,P##a##9;
#define _D100(T,P) _X16(T,P,1)_X16(T,P,2)_X16(T,P,3)_X16(T,P,4)_X16(T,P,5)_X16(T,P,6)_X16(T,P,7)_X16(T,P,8)_X16(T,P,9)
#define _D256(T,P) static T P##0,P##1,P##2,P##3,P##4,P##5,P##6,P##7,P##8,P##9;_D100(T,P)_X16(T,P,10)_X16(T,P,11)_X16(T,P,12)_X16(T,P,13)_X16(T,P,14)_X16(T,P,15)_X16(T,P,16)_X16(T,P,17)_X16(T,P,18)_X16(T,P,19)_X16(T,P,20)_X16(T,P,21)_X16(T,P,22)_X16(T,P,23)_X16(T,P,24)static T P##250,P##251,P##252,P##253,P##254,P##255;
_D256(cv_slot_t,CV_SLOT_)static cv_slot_t CV_CUR;_D256(cv_b0_t,CV_B0_)static cv_b0_t CV_B0_CUR;static u32 W15_BASE,CUR_CVI,BATCH_BASE_CVI;static u32 CUR_CV_CX0_F0;static u1 CUR_CV_FLIP30;static u256_t OUTBUF_0,OUTBUF_1,OUTBUF_2,OUTBUF_3,OUTBUF_4,OUTBUF_5,OUTBUF_6,OUTBUF_7;static u8 BATCH_SLOT;static u1 STOP_IS_FOUND;static u32 CNT_S1_SLW,CNT_FL_H7_0,CNT_FL_H7_1,CNT_FL_H7_2,CNT_S3_KP,CNT_F10_HIT,CNT_S18_CHK,CNT_G1;
#define DECL_LFSR5_L(NM) static u1 REM_##NM##_L0,REM_##NM##_L1,REM_##NM##_L2,REM_##NM##_L3,REM_##NM##_L4
#define DECL_LFSR6_L(NM) static u1 REM_##NM##_L0,REM_##NM##_L1,REM_##NM##_L2,REM_##NM##_L3,REM_##NM##_L4,REM_##NM##_L5
DECL_LFSR5_L(PUSH);DECL_LFSR6_L(BM);DECL_LFSR6_L(RU4S2);DECL_LFSR5_L(D19);DECL_LFSR5_L(F9);DECL_LFSR5_L(CLAW);DECL_LFSR6_L(FIN25);DECL_LFSR6_L(FIN29);DECL_LFSR5_L(S2Y);DECL_LFSR5_L(F10PRE);DECL_LFSR5_L(S3LANE);DECL_LFSR5_L(S3MASK_LO);DECL_LFSR5_L(S3MASK);static u32 REM_PUSH_HI,REM_BM_HI,REM_RU4S2_HI,REM_D19_HI,REM_F9_HI,REM_CLAW_HI;static u32 REM_FIN25_HI,REM_FIN29_HI,REM_S2Y_HI,REM_F10PRE_HI,REM_S3LANE_HI,REM_S3MASK_LO_HI,REM_S3MASK_HI;DECL_LFSR5_L(R7_F0);DECL_LFSR5_L(R10_F0);DECL_LFSR5_L(R8_F0);DECL_LFSR5_L(R10_F0B);DECL_LFSR5_L(R7_F1);DECL_LFSR5_L(R10_F1);DECL_LFSR5_L(R8_F1);DECL_LFSR5_L(R10_F1B);DECL_LFSR5_L(R7_D0);DECL_LFSR5_L(R10_D0);DECL_LFSR5_L(R8_D0);DECL_LFSR5_L(R10_D0B);DECL_LFSR5_L(R7_D1);DECL_LFSR5_L(R10_D1);DECL_LFSR5_L(R8_D1);DECL_LFSR5_L(R10_D1B);DECL_LFSR5_L(R7_10);DECL_LFSR5_L(R10_10);DECL_LFSR5_L(R8_10);DECL_LFSR5_L(R10_10B);DECL_LFSR5_L(R7_11);DECL_LFSR5_L(R10_11);DECL_LFSR5_L(R8_11);DECL_LFSR5_L(R10_11B);static u32 REM_R7_F0_HI,REM_R10_F0_HI,REM_R8_F0_HI,REM_R10_F0B_HI,REM_R7_F1_HI,REM_R10_F1_HI,REM_R8_F1_HI,REM_R10_F1B_HI,REM_R7_D0_HI,REM_R10_D0_HI,REM_R8_D0_HI,REM_R10_D0B_HI,REM_R7_D1_HI,REM_R10_D1_HI,REM_R8_D1_HI,REM_R10_D1B_HI,REM_R7_10_HI,REM_R10_10_HI,REM_R8_10_HI,REM_R10_10B_HI,REM_R7_11_HI,REM_R10_11_HI,REM_R8_11_HI,REM_R10_11B_HI;
#ifdef V86_ENABLE_STATS
static v86_stats_t G_STATS;
#define STAT_INC(F) (G_STATS.F++)
#else
#define STAT_INC(F) ((void)0)
#endif
#define _ERB(V,B) {u1 _b=V;V=not1(_b);if(!_b){B}}
#define _ER2(A,B,X) _ERB(A,_ERB(B,X))
#define _ER4(A,B,C,D,X) _ER2(A,B,_ER2(C,D,X))
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31,b32,b33;} ER_FIN25;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31;} ER_FIN29;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28;} ER_S2Y;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27;} ER_S3MASK;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26;} ER_S3MASK_LO;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25;} ER_S3LANE;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25;} ER_F10PRE;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24;} ER_BM;
static __attribute__((noinline,cold)) u1 _erh_FIN25(void){_ER4(ER_FIN25.b9,ER_FIN25.b10,ER_FIN25.b11,ER_FIN25.b12,_ER4(ER_FIN25.b13,ER_FIN25.b14,ER_FIN25.b15,ER_FIN25.b16,_ER4(ER_FIN25.b17,ER_FIN25.b18,ER_FIN25.b19,ER_FIN25.b20,_ER4(ER_FIN25.b21,ER_FIN25.b22,ER_FIN25.b23,ER_FIN25.b24,_ER4(ER_FIN25.b25,ER_FIN25.b26,ER_FIN25.b27,ER_FIN25.b28,_ER4(ER_FIN25.b29,ER_FIN25.b30,ER_FIN25.b31,ER_FIN25.b32,_ERB(ER_FIN25.b33,STAT_INC(cap_aborts);return 1u;)))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_FIN29(void){_ER4(ER_FIN29.b8,ER_FIN29.b9,ER_FIN29.b10,ER_FIN29.b11,_ER4(ER_FIN29.b12,ER_FIN29.b13,ER_FIN29.b14,ER_FIN29.b15,_ER4(ER_FIN29.b16,ER_FIN29.b17,ER_FIN29.b18,ER_FIN29.b19,_ER4(ER_FIN29.b20,ER_FIN29.b21,ER_FIN29.b22,ER_FIN29.b23,_ER4(ER_FIN29.b24,ER_FIN29.b25,ER_FIN29.b26,ER_FIN29.b27,_ER4(ER_FIN29.b28,ER_FIN29.b29,ER_FIN29.b30,ER_FIN29.b31,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_S2Y(void){_ER4(ER_S2Y.b4,ER_S2Y.b5,ER_S2Y.b6,ER_S2Y.b7,_ER4(ER_S2Y.b8,ER_S2Y.b9,ER_S2Y.b10,ER_S2Y.b11,_ER4(ER_S2Y.b12,ER_S2Y.b13,ER_S2Y.b14,ER_S2Y.b15,_ER4(ER_S2Y.b16,ER_S2Y.b17,ER_S2Y.b18,ER_S2Y.b19,_ER4(ER_S2Y.b20,ER_S2Y.b21,ER_S2Y.b22,ER_S2Y.b23,_ER4(ER_S2Y.b24,ER_S2Y.b25,ER_S2Y.b26,ER_S2Y.b27,_ERB(ER_S2Y.b28,STAT_INC(cap_aborts);return 1u;)))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_S3MASK(void){_ER4(ER_S3MASK.b4,ER_S3MASK.b5,ER_S3MASK.b6,ER_S3MASK.b7,_ER4(ER_S3MASK.b8,ER_S3MASK.b9,ER_S3MASK.b10,ER_S3MASK.b11,_ER4(ER_S3MASK.b12,ER_S3MASK.b13,ER_S3MASK.b14,ER_S3MASK.b15,_ER4(ER_S3MASK.b16,ER_S3MASK.b17,ER_S3MASK.b18,ER_S3MASK.b19,_ER4(ER_S3MASK.b20,ER_S3MASK.b21,ER_S3MASK.b22,ER_S3MASK.b23,_ER4(ER_S3MASK.b24,ER_S3MASK.b25,ER_S3MASK.b26,ER_S3MASK.b27,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_S3MASK_LO(void){_ER4(ER_S3MASK_LO.b4,ER_S3MASK_LO.b5,ER_S3MASK_LO.b6,ER_S3MASK_LO.b7,_ER4(ER_S3MASK_LO.b8,ER_S3MASK_LO.b9,ER_S3MASK_LO.b10,ER_S3MASK_LO.b11,_ER4(ER_S3MASK_LO.b12,ER_S3MASK_LO.b13,ER_S3MASK_LO.b14,ER_S3MASK_LO.b15,_ER4(ER_S3MASK_LO.b16,ER_S3MASK_LO.b17,ER_S3MASK_LO.b18,ER_S3MASK_LO.b19,_ER4(ER_S3MASK_LO.b20,ER_S3MASK_LO.b21,ER_S3MASK_LO.b22,ER_S3MASK_LO.b23,_ER2(ER_S3MASK_LO.b24,ER_S3MASK_LO.b25,_ERB(ER_S3MASK_LO.b26,STAT_INC(cap_aborts);return 1u;)))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_S3LANE(void){_ER4(ER_S3LANE.b4,ER_S3LANE.b5,ER_S3LANE.b6,ER_S3LANE.b7,_ER4(ER_S3LANE.b8,ER_S3LANE.b9,ER_S3LANE.b10,ER_S3LANE.b11,_ER4(ER_S3LANE.b12,ER_S3LANE.b13,ER_S3LANE.b14,ER_S3LANE.b15,_ER4(ER_S3LANE.b16,ER_S3LANE.b17,ER_S3LANE.b18,ER_S3LANE.b19,_ER4(ER_S3LANE.b20,ER_S3LANE.b21,ER_S3LANE.b22,ER_S3LANE.b23,_ER2(ER_S3LANE.b24,ER_S3LANE.b25,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_F10PRE(void){_ER4(ER_F10PRE.b4,ER_F10PRE.b5,ER_F10PRE.b6,ER_F10PRE.b7,_ER4(ER_F10PRE.b8,ER_F10PRE.b9,ER_F10PRE.b10,ER_F10PRE.b11,_ER4(ER_F10PRE.b12,ER_F10PRE.b13,ER_F10PRE.b14,ER_F10PRE.b15,_ER4(ER_F10PRE.b16,ER_F10PRE.b17,ER_F10PRE.b18,ER_F10PRE.b19,_ER4(ER_F10PRE.b20,ER_F10PRE.b21,ER_F10PRE.b22,ER_F10PRE.b23,_ER2(ER_F10PRE.b24,ER_F10PRE.b25,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_BM(void){_ER4(ER_BM.b4,ER_BM.b5,ER_BM.b6,ER_BM.b7,_ER4(ER_BM.b8,ER_BM.b9,ER_BM.b10,ER_BM.b11,_ER4(ER_BM.b12,ER_BM.b13,ER_BM.b14,ER_BM.b15,_ER4(ER_BM.b16,ER_BM.b17,ER_BM.b18,ER_BM.b19,_ER4(ER_BM.b20,ER_BM.b21,ER_BM.b22,ER_BM.b23,_ERB(ER_BM.b24,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
#define _ERC_FIN25(A) do{_ER4(ER_FIN25.b0,ER_FIN25.b1,ER_FIN25.b2,ER_FIN25.b3,_ER4(ER_FIN25.b4,ER_FIN25.b5,ER_FIN25.b6,ER_FIN25.b7,_ERB(ER_FIN25.b8,if(_erh_FIN25()){A;})))}while(0)
#define _ERC_FIN29(A) do{_ER4(ER_FIN29.b0,ER_FIN29.b1,ER_FIN29.b2,ER_FIN29.b3,_ER4(ER_FIN29.b4,ER_FIN29.b5,ER_FIN29.b6,ER_FIN29.b7,if(_erh_FIN29()){A;}))}while(0)
#define _ERC_S2Y(A) do{_ER4(ER_S2Y.b0,ER_S2Y.b1,ER_S2Y.b2,ER_S2Y.b3,if(_erh_S2Y()){A;})}while(0)
#define _ERC_S3MASK(A) do{_ER4(ER_S3MASK.b0,ER_S3MASK.b1,ER_S3MASK.b2,ER_S3MASK.b3,if(_erh_S3MASK()){A;})}while(0)
#define _ERC_S3MASK_LO(A) do{_ER4(ER_S3MASK_LO.b0,ER_S3MASK_LO.b1,ER_S3MASK_LO.b2,ER_S3MASK_LO.b3,if(_erh_S3MASK_LO()){A;})}while(0)
#define _ERC_S3LANE(A) do{_ER4(ER_S3LANE.b0,ER_S3LANE.b1,ER_S3LANE.b2,ER_S3LANE.b3,if(_erh_S3LANE()){A;})}while(0)
#define _ERC_F10PRE(A) do{_ER4(ER_F10PRE.b0,ER_F10PRE.b1,ER_F10PRE.b2,ER_F10PRE.b3,if(_erh_F10PRE()){A;})}while(0)
#define _ERC_BM(A) do{_ER4(ER_BM.b0,ER_BM.b1,ER_BM.b2,ER_BM.b3,if(_erh_BM()){A;})}while(0)
static void e4_init_ripples(void){ER_FIN25.b0=0u;ER_FIN25.b1=0u;ER_FIN25.b2=0u;ER_FIN25.b3=0u;ER_FIN25.b4=0u;ER_FIN25.b5=0u;ER_FIN25.b6=1u;ER_FIN25.b7=0u;ER_FIN25.b8=0u;ER_FIN25.b9=0u;ER_FIN25.b10=1u;ER_FIN25.b11=1u;ER_FIN25.b12=1u;ER_FIN25.b13=0u;ER_FIN25.b14=0u;ER_FIN25.b15=0u;ER_FIN25.b16=0u;ER_FIN25.b17=0u;ER_FIN25.b18=0u;ER_FIN25.b19=0u;ER_FIN25.b20=0u;ER_FIN25.b21=1u;ER_FIN25.b22=1u;ER_FIN25.b23=0u;ER_FIN25.b24=0u;ER_FIN25.b25=0u;ER_FIN25.b26=0u;ER_FIN25.b27=1u;ER_FIN25.b28=0u;ER_FIN25.b29=0u;ER_FIN25.b30=0u;ER_FIN25.b31=1u;ER_FIN25.b32=0u;ER_FIN25.b33=0u;ER_FIN29.b0=0u;ER_FIN29.b1=0u;ER_FIN29.b2=0u;ER_FIN29.b3=0u;ER_FIN29.b4=0u;ER_FIN29.b5=0u;ER_FIN29.b6=1u;ER_FIN29.b7=0u;ER_FIN29.b8=0u;ER_FIN29.b9=0u;ER_FIN29.b10=0u;ER_FIN29.b11=0u;ER_FIN29.b12=1u;ER_FIN29.b13=0u;ER_FIN29.b14=0u;ER_FIN29.b15=0u;ER_FIN29.b16=1u;ER_FIN29.b17=0u;ER_FIN29.b18=1u;ER_FIN29.b19=0u;ER_FIN29.b20=1u;ER_FIN29.b21=0u;ER_FIN29.b22=1u;ER_FIN29.b23=0u;ER_FIN29.b24=0u;ER_FIN29.b25=1u;ER_FIN29.b26=0u;ER_FIN29.b27=0u;ER_FIN29.b28=0u;ER_FIN29.b29=1u;ER_FIN29.b30=0u;ER_FIN29.b31=0u;ER_S2Y.b0=0u;ER_S2Y.b1=0u;ER_S2Y.b2=0u;ER_S2Y.b3=0u;ER_S2Y.b4=0u;ER_S2Y.b5=1u;ER_S2Y.b6=0u;ER_S2Y.b7=0u;ER_S2Y.b8=0u;ER_S2Y.b9=0u;ER_S2Y.b10=1u;ER_S2Y.b11=1u;ER_S2Y.b12=0u;ER_S2Y.b13=0u;ER_S2Y.b14=0u;ER_S2Y.b15=0u;ER_S2Y.b16=1u;ER_S2Y.b17=1u;ER_S2Y.b18=0u;ER_S2Y.b19=0u;ER_S2Y.b20=0u;ER_S2Y.b21=1u;ER_S2Y.b22=1u;ER_S2Y.b23=0u;ER_S2Y.b24=0u;ER_S2Y.b25=0u;ER_S2Y.b26=1u;ER_S2Y.b27=0u;ER_S2Y.b28=0u;ER_S3MASK.b0=0u;ER_S3MASK.b1=0u;ER_S3MASK.b2=0u;ER_S3MASK.b3=0u;ER_S3MASK.b4=0u;ER_S3MASK.b5=1u;ER_S3MASK.b6=0u;ER_S3MASK.b7=0u;ER_S3MASK.b8=0u;ER_S3MASK.b9=0u;ER_S3MASK.b10=0u;ER_S3MASK.b11=1u;ER_S3MASK.b12=1u;ER_S3MASK.b13=0u;ER_S3MASK.b14=0u;ER_S3MASK.b15=0u;ER_S3MASK.b16=0u;ER_S3MASK.b17=0u;ER_S3MASK.b18=1u;ER_S3MASK.b19=0u;ER_S3MASK.b20=0u;ER_S3MASK.b21=1u;ER_S3MASK.b22=1u;ER_S3MASK.b23=1u;ER_S3MASK.b24=1u;ER_S3MASK.b25=1u;ER_S3MASK.b26=0u;ER_S3MASK.b27=0u;ER_S3MASK_LO.b0=0u;ER_S3MASK_LO.b1=0u;ER_S3MASK_LO.b2=0u;ER_S3MASK_LO.b3=0u;ER_S3MASK_LO.b4=1u;ER_S3MASK_LO.b5=0u;ER_S3MASK_LO.b6=0u;ER_S3MASK_LO.b7=0u;ER_S3MASK_LO.b8=0u;ER_S3MASK_LO.b9=0u;ER_S3MASK_LO.b10=1u;ER_S3MASK_LO.b11=1u;ER_S3MASK_LO.b12=0u;ER_S3MASK_LO.b13=0u;ER_S3MASK_LO.b14=0u;ER_S3MASK_LO.b15=0u;ER_S3MASK_LO.b16=0u;ER_S3MASK_LO.b17=1u;ER_S3MASK_LO.b18=0u;ER_S3MASK_LO.b19=0u;ER_S3MASK_LO.b20=1u;ER_S3MASK_LO.b21=1u;ER_S3MASK_LO.b22=1u;ER_S3MASK_LO.b23=1u;ER_S3MASK_LO.b24=1u;ER_S3MASK_LO.b25=0u;ER_S3MASK_LO.b26=0u;ER_S3LANE.b0=0u;ER_S3LANE.b1=0u;ER_S3LANE.b2=0u;ER_S3LANE.b3=0u;ER_S3LANE.b4=1u;ER_S3LANE.b5=0u;ER_S3LANE.b6=0u;ER_S3LANE.b7=0u;ER_S3LANE.b8=0u;ER_S3LANE.b9=1u;ER_S3LANE.b10=1u;ER_S3LANE.b11=0u;ER_S3LANE.b12=1u;ER_S3LANE.b13=0u;ER_S3LANE.b14=0u;ER_S3LANE.b15=0u;ER_S3LANE.b16=0u;ER_S3LANE.b17=0u;ER_S3LANE.b18=0u;ER_S3LANE.b19=0u;ER_S3LANE.b20=0u;ER_S3LANE.b21=1u;ER_S3LANE.b22=0u;ER_S3LANE.b23=0u;ER_S3LANE.b24=1u;ER_S3LANE.b25=0u;ER_F10PRE.b0=0u;ER_F10PRE.b1=0u;ER_F10PRE.b2=0u;ER_F10PRE.b3=0u;ER_F10PRE.b4=0u;ER_F10PRE.b5=1u;ER_F10PRE.b6=0u;ER_F10PRE.b7=0u;ER_F10PRE.b8=1u;ER_F10PRE.b9=1u;ER_F10PRE.b10=0u;ER_F10PRE.b11=1u;ER_F10PRE.b12=0u;ER_F10PRE.b13=0u;ER_F10PRE.b14=0u;ER_F10PRE.b15=0u;ER_F10PRE.b16=0u;ER_F10PRE.b17=0u;ER_F10PRE.b18=0u;ER_F10PRE.b19=0u;ER_F10PRE.b20=1u;ER_F10PRE.b21=0u;ER_F10PRE.b22=0u;ER_F10PRE.b23=1u;ER_F10PRE.b24=0u;ER_F10PRE.b25=0u;ER_BM.b0=0u;ER_BM.b1=0u;ER_BM.b2=0u;ER_BM.b3=0u;ER_BM.b4=0u;ER_BM.b5=1u;ER_BM.b6=1u;ER_BM.b7=0u;ER_BM.b8=0u;ER_BM.b9=1u;ER_BM.b10=0u;ER_BM.b11=0u;ER_BM.b12=0u;ER_BM.b13=1u;ER_BM.b14=0u;ER_BM.b15=0u;ER_BM.b16=0u;ER_BM.b17=1u;ER_BM.b18=0u;ER_BM.b19=0u;ER_BM.b20=0u;ER_BM.b21=0u;ER_BM.b22=1u;ER_BM.b23=1u;ER_BM.b24=1u;}
#define INIT_LFSR5(NM) do{REM_##NM##_L0=(u1)((LFSR5_L_##NM>>0u)&1u);REM_##NM##_L1=(u1)((LFSR5_L_##NM>>1u)&1u);REM_##NM##_L2=(u1)((LFSR5_L_##NM>>2u)&1u);REM_##NM##_L3=(u1)((LFSR5_L_##NM>>3u)&1u);REM_##NM##_L4=(u1)((LFSR5_L_##NM>>4u)&1u);REM_##NM##_HI=LFSR5_HI_##NM;}while(0)
#define INIT_LFSR6(NM) do{REM_##NM##_L0=(u1)((LFSR6_L_##NM>>0u)&1u);REM_##NM##_L1=(u1)((LFSR6_L_##NM>>1u)&1u);REM_##NM##_L2=(u1)((LFSR6_L_##NM>>2u)&1u);REM_##NM##_L3=(u1)((LFSR6_L_##NM>>3u)&1u);REM_##NM##_L4=(u1)((LFSR6_L_##NM>>4u)&1u);REM_##NM##_L5=(u1)((LFSR6_L_##NM>>5u)&1u);REM_##NM##_HI=LFSR6_HI_##NM;}while(0)
_AI u1 eq5_1(u1 l0,u1 l1,u1 l2,u1 l3,u1 l4){return a1(a1(l0,not1(l1)),a1(a1(not1(l2),not1(l3)),not1(l4)));}_AI u1 eq6_1(u1 l0,u1 l1,u1 l2,u1 l3,u1 l4,u1 l5){return a1(a1(a1(l0,not1(l1)),a1(not1(l2),not1(l3))),a1(not1(l4),not1(l5)));}
#define DEF_DEC_HI32(NM) _AI u1 dec_hi_##NM(void){if(REM_##NM##_HI==0u){STAT_INC(cap_aborts);return 1u;}REM_##NM##_HI=sub32(REM_##NM##_HI,1u);return 0u;}
DEF_DEC_HI32(PUSH)DEF_DEC_HI32(BM)DEF_DEC_HI32(RU4S2)DEF_DEC_HI32(D19)DEF_DEC_HI32(F9)DEF_DEC_HI32(CLAW)DEF_DEC_HI32(FIN25)DEF_DEC_HI32(FIN29)DEF_DEC_HI32(S2Y)DEF_DEC_HI32(F10PRE)DEF_DEC_HI32(S3LANE)DEF_DEC_HI32(S3MASK_LO)DEF_DEC_HI32(S3MASK)DEF_DEC_HI32(R7_F0)DEF_DEC_HI32(R10_F0)DEF_DEC_HI32(R8_F0)DEF_DEC_HI32(R10_F0B)DEF_DEC_HI32(R7_F1)DEF_DEC_HI32(R10_F1)DEF_DEC_HI32(R8_F1)DEF_DEC_HI32(R10_F1B)DEF_DEC_HI32(R7_D0)DEF_DEC_HI32(R10_D0)DEF_DEC_HI32(R8_D0)DEF_DEC_HI32(R10_D0B)DEF_DEC_HI32(R7_D1)DEF_DEC_HI32(R10_D1)DEF_DEC_HI32(R8_D1)DEF_DEC_HI32(R10_D1B)DEF_DEC_HI32(R7_10)DEF_DEC_HI32(R10_10)DEF_DEC_HI32(R8_10)DEF_DEC_HI32(R10_10B)DEF_DEC_HI32(R7_11)DEF_DEC_HI32(R10_11)DEF_DEC_HI32(R8_11)DEF_DEC_HI32(R10_11B)
#define DEC_CAP_LFSR5(NM, ON_ABORT) do{u1 _r0=REM_##NM##_L0;REM_##NM##_L0=not1(_r0);if(_r0){u1 _r1=REM_##NM##_L1;REM_##NM##_L1=not1(_r1);if(_r1){u1 _r2=REM_##NM##_L2;REM_##NM##_L2=not1(_r2);if(_r2){u1 _r3=REM_##NM##_L3;REM_##NM##_L3=not1(_r3);if(_r3){u1 _r4=REM_##NM##_L4;REM_##NM##_L4=not1(_r4);if(_r4){if(dec_hi_##NM()){ON_ABORT;}}}}}}}while(0)
#define DEC_CAP_LFSR6(NM, ON_ABORT) do{u1 _r0=REM_##NM##_L0;REM_##NM##_L0=not1(_r0);if(_r0){u1 _r1=REM_##NM##_L1;REM_##NM##_L1=not1(_r1);if(_r1){u1 _r2=REM_##NM##_L2;REM_##NM##_L2=not1(_r2);if(_r2){u1 _r3=REM_##NM##_L3;REM_##NM##_L3=not1(_r3);if(_r3){u1 _r4=REM_##NM##_L4;REM_##NM##_L4=not1(_r4);if(_r4){u1 _r5=REM_##NM##_L5;REM_##NM##_L5=not1(_r5);if(_r5){if(dec_hi_##NM()){ON_ABORT;}}}}}}}}while(0)
#define _B1(V,S,F,a,b,X,Y) if(!((u1)((V>>S##u)&1))){F(a,X,Y);}else{F(b,X,Y);}
#define _B2(V,S,T,F,a,b,c,d,X,Y) if(!((u1)((V>>S##u)&1))){_B1(V,T,F,a,b,X,Y)}else{_B1(V,T,F,c,d,X,Y)}
#define _B3(V,F,a,b,c,d,e,f,g,h,X,Y) if(!((u1)((V>>2)&1))){_B2(V,1,0,F,a,b,c,d,X,Y)}else{_B2(V,1,0,F,e,f,g,h,X,Y)}
#define _B4(V,F,a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,X,Y) if(!((u1)((V>>3)&1))){_B3(V,F,a,b,c,d,e,f,g,h,X,Y)}else{_B3(V,F,i,j,k,l,m,n,o,p,X,Y)}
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
#define _G256(V,F,X,Y) if(!((u1)((V>>7)&1))){if(!((u1)((V>>6)&1))){if(!((u1)((V>>5)&1))){if(!((u1)((V>>4)&1))){_G0(V,F,X,Y)}else{_G1(V,F,X,Y)}}else{if(!((u1)((V>>4)&1))){_G2(V,F,X,Y)}else{_G3(V,F,X,Y)}}}else{if(!((u1)((V>>5)&1))){if(!((u1)((V>>4)&1))){_G4(V,F,X,Y)}else{_G5(V,F,X,Y)}}else{if(!((u1)((V>>4)&1))){_G6(V,F,X,Y)}else{_G7(V,F,X,Y)}}}}else{if(!((u1)((V>>6)&1))){if(!((u1)((V>>5)&1))){if(!((u1)((V>>4)&1))){_G8(V,F,X,Y)}else{_G9(V,F,X,Y)}}else{if(!((u1)((V>>4)&1))){_G10(V,F,X,Y)}else{_G11(V,F,X,Y)}}}else{if(!((u1)((V>>5)&1))){if(!((u1)((V>>4)&1))){_G12(V,F,X,Y)}else{_G13(V,F,X,Y)}}else{if(!((u1)((V>>4)&1))){_G14(V,F,X,Y)}else{_G15(V,F,X,Y)}}}}
#define _FD(K,X,Y) _d=CV_SLOT_##K.done;
#define _FM(K,X,Y) CV_SLOT_##K.done=1;
#define _FR(K,X,Y) ASSIGN_CV_SLOT(X,K);
#define _FB(K,X,Y) _b=CV_B0_##K;
#define _FBC(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25) H932_FIN_BIT_HM(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25)
#define _FS(K,X,Y) CV_SLOT_##K=(X);CV_B0_##K=(Y);
#define ASSIGN_CV_SLOT(DST, S) (DST)=(cv_slot_t){CV_SLOT_##S.cv0,CV_SLOT_##S.cv1,CV_SLOT_##S.cv2,CV_SLOT_##S.cv4,CV_SLOT_##S.cv5,CV_SLOT_##S.ce0,CV_SLOT_##S.ch0,CV_SLOT_##S.c9,0u}
#define GET_CV_DONE(TAG,DST) do{u8 _gd=(TAG);u1 _d=0u;_G256(_gd,_FD,0,0)(DST)=_d;}while(0)
_AI void mark_cv_done(u8 tag){_G256(tag,_FM,0,0)}
LOCAL_NOINLINE_COLD cv_slot_t read_cv_slot_fn(u8 _ct){cv_slot_t _r={0u,0u,0u,0u,0u,0u,0u,0u,0u};_G256(_ct,_FR,_r,0)return _r;}
#define READ_CV_SLOT_LOCAL(TAG,DST) do{(DST)=read_cv_slot_fn((TAG));}while(0)
#define READ_CV_B0_LOCAL(TAG,DST) do{u8 _bt=(TAG);cv_b0_t _b={0u,0u,0u};_G256(_bt,_FB,0,0)(DST)=_b;}while(0)
#define STORE_CV_SLOT_CONST(SL,S,B) do{u8 _sl=(SL);_G256(_sl,_FS,S,B)}while(0)
#define C39_STEP(k, wv) do{u32 _t1=add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),(k)),(wv));u32 _t2=add32(S0_c(a),maj32_c(a,b,c));h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);}while(0)
#define C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) ((w0)=add32(add32(add32(s1_c(w14),(w9)),s0_c(w1)),(w0)))
LOCAL_NOINLINE u256_t compress39_reg(u256_t cvw,u256_t m07,u256_t m815){u32 a=(u32)cvw.w0,b=(u32)(cvw.w0>>32),c=(u32)cvw.w1,d=(u32)(cvw.w1>>32);u32 e=(u32)cvw.w2,f=(u32)(cvw.w2>>32),g=(u32)cvw.w3,h=(u32)(cvw.w3>>32);u32 w0=(u32)m07.w0,w1=(u32)(m07.w0>>32),w2=(u32)m07.w1,w3=(u32)(m07.w1>>32);u32 w4=(u32)m07.w2,w5=(u32)(m07.w2>>32),w6=(u32)m07.w3,w7=(u32)(m07.w3>>32);u32 w8=(u32)m815.w0,w9=(u32)(m815.w0>>32),w10=(u32)m815.w1,w11=(u32)(m815.w1>>32);u32 w12=(u32)m815.w2,w13=(u32)(m815.w2>>32),w14=(u32)m815.w3,w15=(u32)(m815.w3>>32);C39_STEP(0x428a2f98u,w0);C39_STEP(0x71374491u,w1);C39_STEP(0xb5c0fbcfu,w2);C39_STEP(0xe9b5dba5u,w3);C39_STEP(0x3956c25bu,w4);C39_STEP(0x59f111f1u,w5);C39_STEP(0x923f82a4u,w6);C39_STEP(0xab1c5ed5u,w7);C39_STEP(0xd807aa98u,w8);C39_STEP(0x12835b01u,w9);C39_STEP(0x243185beu,w10);C39_STEP(0x550c7dc3u,w11);C39_STEP(0x72be5d74u,w12);C39_STEP(0x80deb1feu,w13);C39_STEP(0x9bdc06a7u,w14);C39_STEP(0xc19bf174u,w15);C39_STEP(0xe49b69c1u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));C39_STEP(0xefbe4786u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));C39_STEP(0x0fc19dc6u,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));C39_STEP(0x240ca1ccu,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));C39_STEP(0x2de92c6fu,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));C39_STEP(0x4a7484aau,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));C39_STEP(0x5cb0a9dcu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));C39_STEP(0x76f988dau,C39_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));C39_STEP(0x983e5152u,C39_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));C39_STEP(0xa831c66du,C39_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));C39_STEP(0xb00327c8u,C39_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));C39_STEP(0xbf597fc7u,C39_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));C39_STEP(0xc6e00bf3u,C39_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));C39_STEP(0xd5a79147u,C39_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));C39_STEP(0x06ca6351u,C39_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));C39_STEP(0x14292967u,C39_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));C39_STEP(0x27b70a85u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));C39_STEP(0x2e1b2138u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));C39_STEP(0x4d2c6dfcu,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));C39_STEP(0x53380d13u,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));C39_STEP(0x650a7354u,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));C39_STEP(0x766a0abbu,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));C39_STEP(0x81c2c92eu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));return u256_mk4(pk2(add32((u32)cvw.w0,a),add32((u32)(cvw.w0>>32),b)),pk2(add32((u32)cvw.w1,c),add32((u32)(cvw.w1>>32),d)),pk2(add32((u32)cvw.w2,e),add32((u32)(cvw.w2>>32),f)),pk2(add32((u32)cvw.w3,g),add32((u32)(cvw.w3>>32),h)));}LOCAL_NOINLINE void init_b0_prefix15_reg(u256_t m07,u256_t m815){u32 a=(u32)IV_256.w0,b=(u32)(IV_256.w0>>32),c=(u32)IV_256.w1,d=(u32)(IV_256.w1>>32);u32 e=(u32)IV_256.w2,f=(u32)(IV_256.w2>>32),g=(u32)IV_256.w3,h=(u32)(IV_256.w3>>32);u32 m0=(u32)m07.w0,m1=(u32)(m07.w0>>32),m2=(u32)m07.w1,m3=(u32)(m07.w1>>32);u32 m4=(u32)m07.w2,m5=(u32)(m07.w2>>32),m6=(u32)m07.w3,m7=(u32)(m07.w3>>32);u32 m8=(u32)m815.w0,m9=(u32)(m815.w0>>32),m10=(u32)m815.w1,m11=(u32)(m815.w1>>32);u32 m12=(u32)m815.w2,m13=(u32)(m815.w2>>32),m14=(u32)m815.w3;C39_STEP(0x428a2f98u,m0);C39_STEP(0x71374491u,m1);C39_STEP(0xb5c0fbcfu,m2);C39_STEP(0xe9b5dba5u,m3);C39_STEP(0x3956c25bu,m4);C39_STEP(0x59f111f1u,m5);C39_STEP(0x923f82a4u,m6);C39_STEP(0xab1c5ed5u,m7);C39_STEP(0xd807aa98u,m8);C39_STEP(0x12835b01u,m9);C39_STEP(0x243185beu,m10);C39_STEP(0x550c7dc3u,m11);C39_STEP(0x72be5d74u,m12);C39_STEP(0x80deb1feu,m13);C39_STEP(0x9bdc06a7u,m14);u32 t1_15b=add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xc19bf174u);u32 t2_15=add32(S0_c(a),maj32_c(a,b,c));B0_PREF15.b0_lo=m07;B0_PREF15.b0_hi_base=m815;B0_PREF15.e15_base=add32(d,t1_15b);B0_PREF15.a15_base=add32(t2_15,t1_15b);B0_PREF15.a14=a;B0_PREF15.a13=b;B0_PREF15.a12=c;B0_PREF15.e14=e;B0_PREF15.e13=f;B0_PREF15.dab14=x32(a,b);B0_PREF15.def14=x32(e,f);u32 w16=add32(add32(add32(s1_c(m14),m9),s0_c(m1)),m0);u32 w18=add32(add32(add32(s1_c(w16),m11),s0_c(m3)),m2);u32 w20=add32(add32(add32(s1_c(w18),m13),s0_c(m5)),m4);B0_PREF15.w14=m14;B0_PREF15.w16=w16;B0_PREF15.w18=w18;B0_PREF15.w20=w20;B0_PREF15.hk16=add32(add32(g,0xe49b69c1u),w16);B0_PREF15.hk17=add32(f,0xefbe4786u);B0_PREF15.hk18=add32(add32(e,0x0fc19dc6u),w18);B0_PREF15.k20_w20=add32(0x2de92c6fu,w20);B0_PREF15.w17_base=add32(add32(m10,s0_c(m2)),m1);B0_PREF15.w19_base=add32(add32(m12,s0_c(m4)),m3);B0_PREF15.w21_base=add32(add32(m14,s0_c(m6)),m5);B0_PREF15.w22_base=add32(add32(s1_c(w20),s0_c(m7)),m6);B0_PREF15.w23_base=add32(add32(w16,s0_c(m8)),m7);B0_PREF15.c24=add32(s0_c(m9),m8);B0_PREF15.c25=add32(add32(w18,s0_c(m10)),m9);B0_PREF15.c26=add32(s0_c(m11),m10);B0_PREF15.c27=add32(add32(w20,s0_c(m12)),m11);B0_PREF15.c28=add32(s0_c(m13),m12);B0_PREF15.c29=add32(s0_c(m14),m13);B0_PREF15.s0_w16=s0_c(w16);B0_PREF15.s0_w18=s0_c(w18);B0_PREF15.s0_w20=s0_c(w20);}
#define V86_B0_STEP(T1_EXPR) do{u32 _t1=(T1_EXPR);u32 _dab=x32(a,b);u32 _maj=x32(b,a32(_dab,dab_prev));dab_prev=_dab;u32 _t2=add32(S0_c(a),_maj);h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);}while(0)
LOCAL_NOINLINE u256_t compress39_b0_w15_reg(u32 w15){u32 e=add32(B0_PREF15.e15_base,w15);u32 a=add32(B0_PREF15.a15_base,w15);u32 b=B0_PREF15.a14,c=B0_PREF15.a13,d=B0_PREF15.a12;u32 f=B0_PREF15.e14,g=B0_PREF15.e13,h=0u;u32 dab_prev=B0_PREF15.dab14;{u32 _t1=add32(add32(B0_PREF15.hk16,S1_c(e)),x32(g,a32(e,B0_PREF15.def14)));u32 _dab=x32(a,b);u32 _maj=x32(b,a32(_dab,dab_prev));dab_prev=_dab;u32 _t2=add32(S0_c(a),_maj);h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);}u32 w17=add32(s1_c(w15),B0_PREF15.w17_base);V86_B0_STEP(add32(add32(add32(B0_PREF15.hk17,S1_c(e)),ch32_c(e,f,g)),w17));V86_B0_STEP(add32(add32(B0_PREF15.hk18,S1_c(e)),ch32_c(e,f,g)));u32 w19=add32(s1_c(w17),B0_PREF15.w19_base);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x240ca1ccu),w19));V86_B0_STEP(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),B0_PREF15.k20_w20));u32 w21=add32(s1_c(w19),B0_PREF15.w21_base);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x4a7484aau),w21));u32 w22=add32(B0_PREF15.w22_base,w15);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x5cb0a9dcu),w22));u32 w23=add32(s1_c(w21),B0_PREF15.w23_base);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x76f988dau),w23));u32 w24=add32(add32(s1_c(w22),w17),B0_PREF15.c24);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x983e5152u),w24));u32 w25=add32(s1_c(w23),B0_PREF15.c25);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xa831c66du),w25));u32 w26=add32(add32(s1_c(w24),w19),B0_PREF15.c26);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xb00327c8u),w26));u32 w27=add32(s1_c(w25),B0_PREF15.c27);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xbf597fc7u),w27));u32 w28=add32(add32(s1_c(w26),w21),B0_PREF15.c28);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xc6e00bf3u),w28));u32 w29=add32(add32(s1_c(w27),w22),B0_PREF15.c29);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xd5a79147u),w29));u32 w30=add32(add32(add32(s1_c(w28),w23),s0_c(w15)),B0_PREF15.w14);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x06ca6351u),w30));u32 w31=add32(add32(add32(s1_c(w29),w24),B0_PREF15.s0_w16),w15);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x14292967u),w31));u32 w32=add32(add32(add32(s1_c(w30),w25),s0_c(w17)),B0_PREF15.w16);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x27b70a85u),w32));u32 w33=add32(add32(add32(s1_c(w31),w26),B0_PREF15.s0_w18),w17);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x2e1b2138u),w33));u32 w34=add32(add32(add32(s1_c(w32),w27),s0_c(w19)),B0_PREF15.w18);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x4d2c6dfcu),w34));u32 w35=add32(add32(add32(s1_c(w33),w28),B0_PREF15.s0_w20),w19);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x53380d13u),w35));u32 w36=add32(add32(add32(s1_c(w34),w29),s0_c(w21)),B0_PREF15.w20);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x650a7354u),w36));u32 w37=add32(add32(add32(s1_c(w35),w30),s0_c(w22)),w21);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x766a0abbu),w37));u32 w38=add32(add32(add32(s1_c(w36),w31),s0_c(w23)),w22);{u32 _t1=add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),w38);u32 _dab=x32(a,b);u32 _maj=x32(b,a32(_dab,dab_prev));u32 _t2=add32(S0_c(a),_maj);h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);}return u256_mk4(pk2(add32(CONST_IVA_K38,a),add32((u32)(IV_256.w0>>32),b)),pk2(add32((u32)IV_256.w1,c),add32((u32)(IV_256.w1>>32),d)),pk2(add32(CONST_IVE_K38,e),add32((u32)(IV_256.w2>>32),f)),pk2(add32((u32)IV_256.w3,g),add32((u32)(IV_256.w3>>32),h)));}_AI u64 s1_epil_hoisted_u64(u8 a0_lo,u8 e0_lo,u64 s0a0_x_k0,u64 k0_o_s0a0,u64 s0a1,u64 s0a2,u64 ab3,u64 ab4,u64 k1m,u64 k2m,u64 k3m,u64 k4m,u64 am1_h,u64 am2_h,u64 s1e0,u64 s1e1,u64 s1e2,u64 s1e3,u64 s1e4){u64 s0a3=x64(ab3,b64((u1)((a0_lo>>5)&1)));u64 s0a4=x64(ab4,b64((u1)((a0_lo>>6)&1)));s1e0=x64(s1e0,b64((u1)((e0_lo>>6)&1)));u64 _cm,ls1,ls2,ls3,lc2,lc3,lc4;_cm=x64(s1e1,k1m);ls1=x64(s0a1,_cm);lc2=x64(k1m,a64(am1_h,_cm));_cm=x64(s1e2,k2m);ls2=x64(s0a2,_cm);lc3=x64(k2m,a64(am2_h,_cm));_cm=x64(s1e3,k3m);ls3=x64(s0a3,_cm);lc4=x64(k3m,a64(x64(s0a3,k3m),_cm));u64 ls0=x64(s1e0,s0a0_x_k0);u64 x1v=x64(ls1,k0_o_s0a0);u64 ls4=x64(x64(s0a4,s1e4),k4m);u64 x2v=x64(x64(ls2,lc2),ls1),c3v=a64(ls2,lc2);u64 x3v=x64(x64(ls3,lc3),c3v),c4v=o64(ls3,lc3);u64 x4v=x64(x64(ls4,lc4),c4v);return a64(a64(a64(a64(n64(ls0),n64(x1v)),x2v),n64(x3v)),x4v);}
#define S1_HOIST_EPIL_K() u8 _Kb=sub8(add8(add8(cx0_adj_5,x8(c0a1_5,a8(a0_lo7,c0x1_5))),x8(cv5_5,a8(e0_lo7,c4x5_5))),a0_lo7);u64 _k0m=b64((u1)(_Kb&1u)),_k1m=b64((u1)((_Kb>>1u)&1u)),_k2m=b64((u1)((_Kb>>2u)&1u)),_k3m=b64((u1)((_Kb>>3u)&1u));u1 _k4_o=(u1)((_Kb>>4u)&1u),_k4_e=x1(_k4_o,x1(not1((u1)((c0x1_5>>4u)&1u)),(u1)((c4x5_5>>4u)&1u)));u64 _k4m_o=b64(_k4_o),_k4m_e=b64(_k4_e);u64 _s0a0_h=x64(ab0s,b64((u1)((a0_lo7>>2u)&1u))),_s0a1_h=x64(ab1s,b64((u1)((a0_lo7>>3u)&1u)));u64 _s0a2_o=x64(ab2s,b64((u1)((a0_lo7>>4u)&1u))),_s0a2_e=n64(_s0a2_o);u64 _s0a0_xk0=x64(_s0a0_h,_k0m),_k0_os0a0=o64(_k0m,_s0a0_h);u64 _am1_h=x64(_s0a1_h,_k1m),_am2_o=x64(_s0a2_o,_k2m),_am2_e=n64(_am2_o)
#define S1_CALL_EPIL_O(K) s1_epil_hoisted_u64(a0_lo##K,e0_lo##K,_s0a0_xk0,_k0_os0a0,_s0a1_h,_s0a2_o,ab3s,ab4s,_k1m,_k2m,_k3m,_k4m_o,_am1_h,_am2_o,s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K)
#define S1_CALL_EPIL_E(K) s1_epil_hoisted_u64(a0_lo##K,e0_lo##K,_s0a0_xk0,_k0_os0a0,_s0a1_h,_s0a2_e,ab3s,ab4s,_k1m,_k2m,_k3m,_k4m_e,_am1_h,_am2_e,s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K)
#define S1_INIT8_U64(K, INV) do{u8 _af=add8(c9_lo7,(INV));a0_lo##K=a8(_af,0x7fu);u1 _c7=(u1)(_af>>7u);u8 _ef=add8(a0_lo##K,ce0_lo7);e0_lo##K=a8(_ef,0x7fu);u1 _e7=(u1)(_ef>>7u);u64 _a7=x64(NL64_0,b64(x1(c9b7,_c7)));cin##K=o64(b64(a1(c9b7,_c7)),a64(b64(o1(c9b7,_c7)),NL64_0));s1e1_##K=x64(_a7,b64(x1(ce0b7,_e7)));ce##K=o64(b64(a1(ce0b7,_e7)),a64(b64(o1(ce0b7,_e7)),_a7));}while(0)
#define S1_BITS89_U64(K) do{cin##K=x64(cin##K,mc98);ce##K=x64(ce##K,me08);tmp##K=x64(NL64_1,cin##K);cin##K=x64(a64(am1,cin##K),d9_89);s1e2_##K=x64(tmp##K,ce##K);ce##K=x64(a64(x64(tmp##K,me08),ce##K),de_89);tmp##K=x64(NL64_2,cin##K);cin##K=x64(a64(am2,cin##K),mc99);s1e3_##K=x64(tmp##K,ce##K);ce##K=x64(a64(x64(tmp##K,me09),ce##K),me09);}while(0)
#define S1_FAST_S10_U64(K) do{u64 _g=a64(cin##K,ce##K),_x=x64(cin##K,ce##K),_q=o64(_g,a64(ms0,_x));s1e4_##K=x64(_x,ms0);s1e0_##K=x64(_q,ms1);tmp##K=a64(_q,ms1);s1e1_##K=x64(s1e1_##K,x64(tmp##K,ms2));tmp##K=a64(tmp##K,ms2);s1e2_##K=x64(s1e2_##K,x64(tmp##K,ms3));tmp##K=a64(tmp##K,ms3);ce##K=o64(ms4,tmp##K);}while(0)
#define S1_FAST_CE14_U64(K) do{ce##K=x64(ce##K,me14);tmp##K=x64(raw1,ce##K);ce##K=x64(a64(r1m,ce##K),de1415);s1e3_##K=x64(s1e3_##K,tmp##K);s1e4_##K=x64(s1e4_##K,x64(raw2,ce##K));}while(0)
#define S1_FAST_EPIL_U64_E(K) do{s1e0_##K=x64(s1e0_##K,mh0);s1e1_##K=x64(s1e1_##K,mh1);s1e2_##K=x64(s1e2_##K,mh2);s1e3_##K=x64(s1e3_##K,mh3);s1e4_##K=x64(s1e4_##K,mh4);S1_OUT_##K=S1_CALL_EPIL_E(K);}while(0)
#define S1_FAST_EPIL_U64_O(K) do{s1e0_##K=x64(s1e0_##K,mh0);s1e1_##K=x64(s1e1_##K,mh1);s1e2_##K=x64(s1e2_##K,mh2);s1e3_##K=x64(s1e3_##K,mh3);s1e4_##K=x64(s1e4_##K,mh4);S1_OUT_##K=S1_CALL_EPIL_O(K);}while(0)
LOCAL_NOINLINE void s1_10a_d18_d17_u64_fast(u32 cv5,u32 c0x1,u32 c0a1,u32 c4x5,u32 C_e0,u32 C9_star,u32 C_X0_f0,u8 S10_sum,u8 hi5){u8 c9_lo7=(u8)(C9_star&0x7fu),ce0_lo7=(u8)(C_e0&0x7fu);u1 c9b7=(u1)((C9_star>>7)&1),ce0b7=(u1)((C_e0>>7)&1);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;u64 s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;S1_INIT8_U64(0,0x71u);S1_INIT8_U64(1,0x61u);S1_INIT8_U64(2,0x51u);S1_INIT8_U64(3,0x41u);S1_INIT8_U64(4,0x31u);S1_INIT8_U64(5,0x21u);S1_INIT8_U64(6,0x11u);S1_INIT8_U64(7,0x01u);u1 c9_8=(u1)((C9_star>>8)&1),c9_9=(u1)((C9_star>>9)&1);u1 e0_8=(u1)((C_e0>>8)&1),e0_9=(u1)((C_e0>>9)&1);u64 mc98=b64(c9_8),me08=b64(e0_8),d9_89=b64(x1(c9_8,c9_9)),de_89=b64(x1(e0_8,e0_9));u64 mc99=b64(c9_9),me09=b64(e0_9),am1=x64(NL64_1,mc98),am2=x64(NL64_2,mc99);S1_BITS89_U64(0);S1_BITS89_U64(1);S1_BITS89_U64(2);S1_BITS89_U64(3);S1_BITS89_U64(4);S1_BITS89_U64(5);S1_BITS89_U64(6);S1_BITS89_U64(7);u64 ms0=b64((u1)(S10_sum&1)),ms1=b64((u1)((S10_sum>>1)&1));u64 ms2=b64((u1)((S10_sum>>2)&1)),ms3=b64((u1)((S10_sum>>3)&1));u64 ms4=b64((u1)((S10_sum>>4)&1));S1_FAST_S10_U64(0);S1_FAST_S10_U64(1);S1_FAST_S10_U64(2);S1_FAST_S10_U64(3);S1_FAST_S10_U64(4);S1_FAST_S10_U64(5);S1_FAST_S10_U64(6);S1_FAST_S10_U64(7);u1 c9_13=(u1)((C9_star>>13)&1),c9_14=(u1)((C9_star>>14)&1);u1 c9_15=(u1)((C9_star>>15)&1),c9_16=(u1)((C9_star>>16)&1),c9_17=(u1)((C9_star>>17)&1);u1 e0_14=(u1)((C_e0>>14)&1),e0_15=(u1)((C_e0>>15)&1);u64 scin=b64(c9_14),ab0s=b64(c9_13);u64 raw1=x64(NL64_3,scin);scin=x64(a64(x64(NL64_3,b64(c9_14)),scin),b64(x1(c9_14,c9_15)));u64 raw2=x64(NL64_4,scin);scin=x64(a64(x64(NL64_4,b64(c9_15)),scin),b64(x1(c9_15,c9_16)));u64 ab3s=x64(NL64_5,scin);scin=x64(a64(x64(NL64_5,b64(c9_16)),scin),b64(x1(c9_16,c9_17)));u64 ab4s=x64(scin,b64((u1)((C9_star>>26)&1)));u64 me14=b64(e0_14),de1415=b64(x1(e0_14,e0_15)),r1m=x64(raw1,me14);S1_FAST_CE14_U64(0);S1_FAST_CE14_U64(1);S1_FAST_CE14_U64(2);S1_FAST_CE14_U64(3);S1_FAST_CE14_U64(4);S1_FAST_CE14_U64(5);S1_FAST_CE14_U64(6);S1_FAST_CE14_U64(7);u64 ab1s=x64(raw1,b64((u1)((C9_star>>23)&1)));u64 ab2s=x64(raw2,b64((u1)((C9_star>>24)&1)));ab0s=x64(ab0s,b64((u1)((C9_star>>22)&1)));ab3s=x64(ab3s,b64((u1)((C9_star>>25)&1)));u64 mh0=b64((u1)(hi5&1)),mh1=b64((u1)((hi5>>1)&1));u64 mh2=b64((u1)((hi5>>2)&1)),mh3=b64((u1)((hi5>>3)&1));u64 mh4=b64((u1)((hi5>>4)&1));u8 c0x1_5=(u8)(c0x1&31u),c0a1_5=(u8)(c0a1&31u);u8 c4x5_5=(u8)(c4x5&31u),cv5_5=(u8)(cv5&31u),cx0_adj_5=(u8)(add8((u8)C_X0_f0,0x14u)&31u);S1_HOIST_EPIL_K();S1_FAST_EPIL_U64_E(0);S1_FAST_EPIL_U64_O(1);S1_FAST_EPIL_U64_E(2);S1_FAST_EPIL_U64_O(3);S1_FAST_EPIL_U64_E(4);S1_FAST_EPIL_U64_O(5);S1_FAST_EPIL_U64_E(6);S1_FAST_EPIL_U64_O(7);}
#define S1_SLOW_BODY_U64(K, PAR) do{u64 _cea=ce##K,_s1a=s1e1_##K,_s2a=s1e2_##K,_s0a,_s4a;u64 _g=a64(cin##K,ce##K),_x=x64(cin##K,ce##K),_q=o64(_g,a64(ms0,_x));s1e4_##K=x64(_x,ms0);s1e0_##K=x64(_q,ms1);tmp##K=a64(_q,ms1);s1e1_##K=x64(s1e1_##K,x64(tmp##K,ms2));tmp##K=a64(tmp##K,ms2);s1e2_##K=x64(s1e2_##K,x64(tmp##K,ms3));tmp##K=a64(tmp##K,ms3);ce##K=o64(ms4,tmp##K);u64 _ab0=n64(cin##K),_m,_cm;_m=me10;_cm=x64(_cea,_m);_s4a=x64(_ab0,_cm);_cea=x64(_m,a64(x64(_ab0,_m),_cm));_m=me11;_cm=x64(_cea,_m);_s0a=x64(_ab0,_cm);_cea=x64(_m,a64(x64(_ab0,_m),_cm));_m=me12;_cm=x64(_cea,_m);tmp##K=x64(_ab0,_cm);_cea=x64(_m,a64(x64(_ab0,_m),_cm));_s1a=x64(_s1a,tmp##K);_m=me13;_cm=x64(_cea,_m);tmp##K=x64(_ab0,_cm);_cea=x64(_m,a64(x64(_ab0,_m),_cm));_s2a=x64(_s2a,tmp##K);s1e0_##K=x64(s1e0_##K,a64(ma10,x64(_s0a,s1e0_##K)));s1e1_##K=x64(s1e1_##K,a64(ma10,x64(_s1a,s1e1_##K)));s1e2_##K=x64(s1e2_##K,a64(ma10,x64(_s2a,s1e2_##K)));s1e4_##K=x64(s1e4_##K,a64(ma10,x64(_s4a,s1e4_##K)));ce##K=x64(ce##K,a64(ma10,x64(_cea,ce##K)));_ab0=x64(a64(mp10,cin##K),mc13);cin##K=a64(mc13,a64(mp10,cin##K));cin##K=x64(cin##K,mc14);ce##K=x64(ce##K,me14);u64 _ab1=x64(NL64_3,cin##K);cin##K=x64(a64(am3,cin##K),d1415);tmp##K=x64(_ab1,ce##K);ce##K=x64(a64(x64(_ab1,me14),ce##K),de1415);s1e3_##K=x64(s1e3_##K,tmp##K);u64 _ab2=x64(NL64_4,cin##K);cin##K=x64(a64(am4,cin##K),d1516);tmp##K=x64(_ab2,ce##K);ce##K=x64(a64(x64(_ab2,me15),ce##K),me15);s1e4_##K=x64(s1e4_##K,tmp##K);u64 _ab3=x64(NL64_5,cin##K);cin##K=x64(a64(am5,cin##K),d1617);ce##K=x64(me16,a64(x64(_ab3,me16),x64(ce##K,me16)));u64 _ab4=cin##K;cin##K=x64(a64(mc17,cin##K),d1718);ce##K=x64(me17,a64(x64(_ab4,me17),x64(ce##K,me17)));tmp##K=cin##K;cin##K=a64(mc18,n64(cin##K));ce##K=x64(me18,a64(x64(tmp##K,me18),x64(ce##K,me18)));tmp##K=a64(mpg,x64(mlo0,a64(x64(cin##K,mlo0),x64(ce##K,mlo0))));u64 _c22=a64(mp19,cin##K);_ab0=x64(_ab0,x64(_c22,mc22));_c22=a64(_c22,mc22);_ab1=x64(_ab1,x64(_c22,mc23));_c22=a64(_c22,mc23);_ab2=x64(_ab2,x64(_c22,mc24));_c22=a64(_c22,mc24);_ab3=x64(_ab3,x64(_c22,mc25));_c22=a64(_c22,mc25);_ab4=x64(_ab4,x64(_c22,mc26));s1e0_##K=x64(s1e0_##K,x64(tmp##K,mh0));tmp##K=a64(tmp##K,mh0);s1e1_##K=x64(s1e1_##K,x64(tmp##K,mh1));tmp##K=a64(tmp##K,mh1);s1e2_##K=x64(s1e2_##K,x64(tmp##K,mh2));tmp##K=a64(tmp##K,mh2);s1e3_##K=x64(s1e3_##K,x64(tmp##K,mh3));tmp##K=a64(tmp##K,mh3);s1e4_##K=x64(s1e4_##K,x64(tmp##K,mh4));u64 _sa0=x64(_ab0,_a2m_h),_sa1=x64(_ab1,_a3m_h),_sa2=x64(_ab2,_a4m_##PAR);S1_OUT_##K=s1_epil_hoisted_u64(a0_lo##K,e0_lo##K,x64(_sa0,_k0m),o64(_k0m,_sa0),_sa1,_sa2,_ab3,_ab4,_k1m,_k2m,_k3m,_k4m_##PAR,x64(_sa1,_k1m),x64(_sa2,_k2m),s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K);}while(0)
LOCAL_NOINLINE void s1_10a_d18_d17_u64_slow(u32 cv5,u32 c0x1,u32 c0a1,u32 c4x5,u32 C_e0,u32 C9_star,u32 C_X0_f0,u1 p10_12,u1 a10_eq15,u8 S10_sum,u1 p19_21,u1 p_ge62,u8 lo6,u8 hi5){u8 c9_lo7=(u8)(C9_star&0x7fu),ce0_lo7=(u8)(C_e0&0x7fu);u1 c9b7=(u1)((C9_star>>7)&1),ce0b7=(u1)((C_e0>>7)&1);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;u64 s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;S1_INIT8_U64(0,0x71u);S1_INIT8_U64(1,0x61u);S1_INIT8_U64(2,0x51u);S1_INIT8_U64(3,0x41u);S1_INIT8_U64(4,0x31u);S1_INIT8_U64(5,0x21u);S1_INIT8_U64(6,0x11u);S1_INIT8_U64(7,0x01u);u1 c9_8=(u1)((C9_star>>8)&1),c9_9=(u1)((C9_star>>9)&1);u1 e0_8=(u1)((C_e0>>8)&1),e0_9=(u1)((C_e0>>9)&1);u64 mc98=b64(c9_8),me08=b64(e0_8),d9_89=b64(x1(c9_8,c9_9)),de_89=b64(x1(e0_8,e0_9));u64 mc99=b64(c9_9),me09=b64(e0_9),am1=x64(NL64_1,mc98),am2=x64(NL64_2,mc99);S1_BITS89_U64(0);S1_BITS89_U64(1);S1_BITS89_U64(2);S1_BITS89_U64(3);S1_BITS89_U64(4);S1_BITS89_U64(5);S1_BITS89_U64(6);S1_BITS89_U64(7);u64 ma10=b64(a10_eq15);u64 ms0=b64((u1)(S10_sum&1)),ms1=b64((u1)((S10_sum>>1)&1));u64 ms2=b64((u1)((S10_sum>>2)&1)),ms3=b64((u1)((S10_sum>>3)&1));u64 ms4=b64((u1)((S10_sum>>4)&1));u64 me10=b64((u1)((C_e0>>10)&1)),me11=b64((u1)((C_e0>>11)&1));u64 me12=b64((u1)((C_e0>>12)&1)),me13=b64((u1)((C_e0>>13)&1));u64 mc13=b64((u1)((C9_star>>13)&1)),mp10=b64(p10_12);u1 c9_14=(u1)((C9_star>>14)&1),c9_15=(u1)((C9_star>>15)&1),c9_16=(u1)((C9_star>>16)&1);u1 c9_17=(u1)((C9_star>>17)&1),c9_18=(u1)((C9_star>>18)&1);u1 e0_14=(u1)((C_e0>>14)&1),e0_15=(u1)((C_e0>>15)&1);u64 mc14=b64(c9_14),me14=b64(e0_14);u64 am3=x64(NL64_3,mc14),d1415=b64(x1(c9_14,c9_15)),de1415=b64(x1(e0_14,e0_15));u64 am4=x64(NL64_4,b64(c9_15)),d1516=b64(x1(c9_15,c9_16)),me15=b64(e0_15);u64 am5=x64(NL64_5,b64(c9_16)),d1617=b64(x1(c9_16,c9_17)),me16=b64((u1)((C_e0>>16)&1));u64 mc17=b64(c9_17),d1718=b64(x1(c9_17,c9_18)),me17=b64((u1)((C_e0>>17)&1));u64 mc18=b64(c9_18),me18=b64((u1)((C_e0>>18)&1));u64 mp19=b64(p19_21),mpg=b64(p_ge62),mlo0=b64((u1)(lo6&1));u64 mc22=b64((u1)((C9_star>>22)&1)),mc23=b64((u1)((C9_star>>23)&1));u64 mc24=b64((u1)((C9_star>>24)&1)),mc25=b64((u1)((C9_star>>25)&1));u64 mc26=b64((u1)((C9_star>>26)&1));u64 mh0=b64((u1)(hi5&1)),mh1=b64((u1)((hi5>>1)&1));u64 mh2=b64((u1)((hi5>>2)&1)),mh3=b64((u1)((hi5>>3)&1));u64 mh4=b64((u1)((hi5>>4)&1));u8 c0x1_5=(u8)(c0x1&31u),c0a1_5=(u8)(c0a1&31u);u8 c4x5_5=(u8)(c4x5&31u),cv5_5=(u8)(cv5&31u),cx0_adj_5=(u8)(add8((u8)C_X0_f0,0x14u)&31u);u8 _Kb=sub8(add8(add8(cx0_adj_5,x8(c0a1_5,a8(a0_lo7,c0x1_5))),x8(cv5_5,a8(e0_lo7,c4x5_5))),a0_lo7);u64 _k0m=b64((u1)(_Kb&1)),_k1m=b64((u1)((_Kb>>1)&1)),_k2m=b64((u1)((_Kb>>2)&1)),_k3m=b64((u1)((_Kb>>3)&1));u1 _k4_o=(u1)((_Kb>>4)&1),_k4_e=x1(_k4_o,x1(not1((u1)((c0x1_5>>4)&1)),(u1)((c4x5_5>>4)&1)));u64 _k4m_o=b64(_k4_o),_k4m_e=b64(_k4_e);u64 _a2m_h=b64((u1)((a0_lo7>>2)&1)),_a3m_h=b64((u1)((a0_lo7>>3)&1)),_a4m_o=b64((u1)((a0_lo7>>4)&1)),_a4m_e=n64(_a4m_o);S1_SLOW_BODY_U64(0,e);S1_SLOW_BODY_U64(1,o);S1_SLOW_BODY_U64(2,e);S1_SLOW_BODY_U64(3,o);S1_SLOW_BODY_U64(4,e);S1_SLOW_BODY_U64(5,o);S1_SLOW_BODY_U64(6,e);S1_SLOW_BODY_U64(7,o);}
#define S3B_1C_EVAL(OB) do{u16 t0,t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14,t15,t16,t17,t18,t19,t20,t21,t22,t23,t24,t25,t26,t27,t28,t29,t30,t31,t32,t33,t34,t35,t36,t37,t38,t39,t40,t41,t42,t43,t44,t45,t46,t47,t48,t49,t50,t51,t52,t53,t54,t55,t56,t57,t58,t59,t60,t61,t62,t63,t64,t65,t66,t67,t68,t69,t70,t71,t72,t73,t74,t75,t76,t77,t78,t79,t80,t81,t82,t83,t84,t85,t86,t87,t88,t89,t90,t91,t92,t93,t94,t95,t96,t97,t98,t99,t100,t101,t102,t103,t104,t105,t106,t107,t108,t109,t110,t111,t112,t113,t114,t115,t116,t117,t118,t119,t120,t121,t122,t123,t124,t125,t126,t127,t128,t129,t130,t131,t132,t133,t134,t135,t136,t137,t138,t139,t140,t141,t142,t143,t144,t145,t146,t147,t148,t149,t150,t151,t152,t153,t154,t155,t156,t157,t158,t159,t160,t161,t162,t163,t164,t165,t166,t167,t168,t169,t170,t171,t172,t173,t174,t175,t176,t177,t178,t179,t180,t181,t182,t183,t184,t185,t186,t187,t188,t189,t190,t191,t192,t193,t194,t195,t196,t197,t198,t199,t200,t201,t202,t203,t204,t205,t206,t207,t208,t209,t210,t211,t212,t213,t214,t215,t216,t217,t218,t219,t220,t221,t222,t223,t224,t225,t226,t227,t228,t229,t230,t231,t232,t233,t234,t235,t236,t237,t238,t239,t240,t241,t242,t243,t244,t245,t246,t247,t248,t249,t250,t251,t252,t253,t254,t255,t256,t257,t258,t259,t260,t261,t262,t263,t264,t265,t266,t267,t268,t269,t270,t271,t272,t273,t274,t275;t0=x16(LY4,LY5);t1=x16(LY3,LY4);t2=x16(LY3,LPAR);t3=x16(LY15,LY16);t4=x16(LY1,LY22);t5=x16(LY8,LY9);t6=x16(LY21,LY24);t7=x16(LY19,LY20);t8=x16(LY5,LY6);t9=x16(LY1,LY20);t10=x16(LY6,LY7);t11=x16(LY15,LY22);t12=x16(LY8,LY14);t13=x16(LY14,LY15);t14=x16(LY0,LY4);t15=x16(LY4,LY18);t16=x16(LY19,LY22);t17=x16(LY13,LY14);t18=x16(LY21,LY22);t19=x16(LY3,LY14);t20=x16(LY14,t0);t21=x16(LY2,t3);t22=x16(LY13,t4);t23=x16(LPAR,t6);t6=x16(LY0,t6);t24=x16(LY21,t11);t25=x16(LY9,t12);t26=x16(LY1,t15);t27=x16(LY5,t16);t16=x16(t0,t16);t28=x16(LY6,t19);t4=x16(t4,t20);t20=x16(t7,t21);t21=x16(LY23,t21);t3=x16(t3,t22);t29=x16(LY23,t23);t30=x16(LY23,t6);t25=x16(LY24,t25);t31=x16(LY21,t16);t32=x16(LY21,t4);t5=x16(t5,t20);t20=x16(LY3,t20);t21=x16(t0,t21);t33=x16(t10,t29);t34=x16(t11,t30);t35=x16(LY23,t25);t36=x16(LY4,t31);t37=x16(LY4,t5);t38=x16(t8,t5);t20=x16(LY24,t20);t39=x16(LY1,t21);t40=x16(LY22,t21);t41=x16(LY23,t33);t42=x16(LY23,t34);t43=x16(LY1,t37);t44=x16(LY1,t38);t45=x16(LY1,t20);t46=x16(LY23,t20);t40=x16(LY4,t40);t47=x16(t14,t42);t48=x16(LY6,t44);t49=x16(LY21,t40);t50=x16(t40,t48);t50=x16(t3,t50);t51=a16(LY22,LY23);t52=a16(n16(LY21),n16(LY22));t53=a16(n16(LY7),n16(t29));t54=a16(n16(t30),n16(LY18));t55=a16(n16(LY7),t23);t56=a16(t6,n16(LY18));t57=a16(LY0,LY1);t58=x16(LY19,t54);t59=x16(LY19,t56);t60=x16(LY8,t53);t55=x16(LY8,t55);t61=x16(LY22,t51);t62=x16(LY18,t57);t63=x16(LY18,t58);t64=x16(LY18,t59);t65=x16(LY0,t62);t66=x16(t63,t22);t67=x16(t64,t22);t68=x16(t51,t23);t69=x16(t55,t23);t70=x16(t51,t6);t71=x16(LY1,t65);t72=x16(t63,t4);t73=x16(t64,t4);t74=x16(t60,t29);t75=x16(t61,t29);t76=x16(t10,t68);t77=x16(LY22,t69);t69=x16(t56,t69);t78=x16(t61,t30);t79=x16(t51,t25);t80=x16(LY18,t71);t81=x16(t12,t72);t82=x16(t13,t72);t83=x16(t14,t72);t84=x16(t12,t73);t85=x16(t13,t73);t86=x16(t57,t5);t87=x16(t61,t33);t88=x16(LY22,t74);t74=x16(t54,t74);t89=x16(LY4,t77);t69=x16(t9,t69);t11=x16(t11,t78);t90=x16(t61,t35);t91=x16(t5,t80);t92=x16(t15,t81);t93=x16(t15,t82);t94=x16(t13,t83);t95=x16(t12,t83);t96=x16(t15,t83);t97=x16(t14,t84);t98=x16(t15,t84);t99=x16(t8,t86);t100=x16(LY5,t86);t101=x16(LY4,t86);t102=x16(LY4,t88);t74=x16(t9,t74);t103=x16(LY0,t69);t104=x16(t51,t42);t105=x16(LY5,t91);t106=x16(t19,t91);t107=x16(t12,t92);t108=x16(t14,t92);t109=x16(t15,t94);t110=x16(t12,t97);t111=x16(t15,t97);t51=x16(t51,t45);t61=x16(t61,t46);t112=x16(t57,t46);t54=x16(t54,t40);t40=x16(t56,t40);t56=x16(LY18,t74);t113=x16(LY18,t103);t47=x16(t85,t47);t114=x16(t0,t105);t115=x16(t25,t106);t116=x16(t35,t106);t117=x16(t79,t106);t118=x16(t17,t107);t119=x16(t15,t110);t120=x16(t17,t110);t121=x16(t57,t61);t49=x16(t52,t49);t122=x16(t26,t54);t123=x16(t15,t40);t40=x16(t71,t40);t124=x16(LY0,t56);t125=x16(LY0,t113);t126=x16(t15,t47);t127=x16(t14,t118);t128=x16(t14,t119);t129=x16(t17,t119);t130=x16(t62,t123);t131=x16(t65,t40);t132=x16(LY18,t124);t133=x16(t15,t127);t134=x16(t13,t128);t135=x16(t14,t129);t136=x16(t59,t50);t136=x16(LY22,t136);t137=x16(t69,t136);t138=x16(t125,t137);t139=a16(n16(LY7),n16(t68));t70=a16(n16(t70),n16(LY18));t140=a16(LY23,n16(t52));t88=a16(n16(LY5),n16(t88));t141=a16(n16(t27),n16(t58));t92=a16(t92,n16(t60));t93=a16(t34,n16(t93));t102=a16(t0,n16(t102));t142=a16(t16,t63);t81=a16(t81,n16(t60));t82=a16(t34,n16(t82));t143=a16(n16(LY7),n16(t75));t78=a16(n16(t78),n16(LY18));t77=a16(n16(LY5),t77);t144=a16(n16(t27),n16(t59));t98=a16(n16(t98),n16(t55));t134=a16(t42,t134);t89=a16(t0,t89);t145=a16(t16,t64);t84=a16(n16(t84),n16(t55));t85=a16(t42,t85);t63=a16(n16(t27),t63);t95=a16(n16(t95),n16(t60));t94=a16(n16(t94),n16(t34));t58=a16(t16,n16(t58));t60=a16(n16(t108),n16(t60));t108=a16(n16(t109),n16(t34));t64=a16(n16(t27),t64);t97=a16(t97,n16(t55));t47=a16(n16(t42),t47);t59=a16(t16,n16(t59));t55=a16(t111,n16(t55));t109=a16(n16(t42),t126);t111=x16(LY19,t70);t126=x16(LY19,t78);t88=x16(LY6,t88);t146=x16(LY6,t77);t139=x16(LY8,t139);t143=x16(LY8,t143);t52=x16(t52,t140);t147=x16(t81,t82);t148=x16(t92,t93);t93=x16(t141,t93);t47=x16(t64,t47);t109=x16(t59,t109);t134=x16(t144,t134);t149=x16(t58,t108);t150=x16(t63,t94);t151=x16(t145,t85);t82=x16(t142,t82);t152=x16(LY18,t111);t153=x16(LY18,t126);t154=x16(LY5,t88);t155=x16(LY5,t146);t156=x16(t141,t7);t157=x16(t142,t7);t158=x16(t144,t7);t159=x16(t145,t7);t160=x16(t63,t7);t161=x16(t58,t7);t162=x16(t64,t7);t163=x16(t59,t7);t102=x16(t102,t8);t164=x16(t89,t8);t165=x16(t97,t47);t166=x16(t55,t109);t167=x16(t98,t134);t22=x16(t111,t22);t23=x16(t140,t23);t6=x16(t140,t6);t168=x16(t0,t102);t169=x16(t0,t164);t170=x16(t111,t4);t4=x16(t126,t4);t29=x16(t52,t29);t68=x16(t139,t68);t171=x16(t10,t23);t3=x16(t3,t23);t30=x16(t52,t30);t172=x16(t24,t6);t173=x16(t140,t25);t174=x16(t164,t25);t25=x16(t155,t25);t175=x16(t12,t170);t176=x16(t13,t170);t177=x16(t14,t170);t178=x16(t15,t170);t179=x16(t12,t4);t180=x16(t13,t4);t181=x16(t15,t4);t21=x16(t70,t21);t10=x16(t10,t29);t75=x16(t143,t75);t182=x16(LY22,t68);t68=x16(t70,t68);t3=x16(LY9,t3);t24=x16(t24,t30);t70=x16(LY0,t172);t52=x16(t52,t35);t183=x16(t102,t35);t92=x16(t92,t35);t35=x16(t88,t35);t55=x16(t55,t174);t174=x16(t84,t174);t98=x16(t98,t25);t25=x16(t97,t25);t97=x16(t15,t175);t184=x16(t13,t177);t185=x16(t15,t177);t186=x16(t17,t177);t187=x16(t13,t178);t188=x16(t17,t178);t189=x16(t14,t179);t190=x16(t15,t179);t191=x16(t14,t180);t192=x16(t17,t181);t193=x16(t165,t86);t194=x16(t167,t38);t195=x16(t140,t20);t20=x16(t134,t20);t196=x16(t62,t21);t197=x16(t26,t21);t39=x16(t78,t39);t198=x16(LY22,t75);t75=x16(t78,t75);t78=x16(LY4,t182);t68=x16(t9,t68);t199=x16(LY21,t3);t3=x16(t140,t3);t69=x16(t144,t69);t140=x16(t60,t183);t81=x16(t81,t183);t92=x16(t154,t92);t35=x16(t95,t35);t67=x16(t67,t174);t144=x16(t0,t174);t174=x16(LY5,t25);t25=x16(t19,t25);t183=x16(t15,t184);t200=x16(t12,t185);t201=x16(t14,t188);t202=x16(t15,t189);t203=x16(t15,t191);t204=x16(t15,t192);t205=x16(t14,t192);t77=x16(t77,t193);t206=x16(t148,t44);t207=x16(LY1,t195);t208=x16(t57,t195);t20=x16(t146,t20);t45=x16(t151,t45);t46=x16(t82,t46);t209=x16(t65,t197);t210=x16(t26,t39);t211=x16(t65,t39);t74=x16(t141,t74);t212=x16(LY4,t198);t75=x16(t9,t75);t213=x16(LY0,t68);t3=x16(t53,t3);t53=x16(t59,t103);t59=x16(t0,t81);t66=x16(t66,t81);t25=x16(t193,t25);t81=x16(t166,t105);t103=x16(t15,t200);t193=x16(t14,t203);t214=x16(t14,t204);t141=x16(t141,t206);t206=x16(t164,t45);t45=x16(t144,t45);t215=x16(t102,t46);t112=x16(t149,t112);t149=x16(t62,t210);t93=x16(t93,t54);t54=x16(t150,t54);t56=x16(t142,t56);t142=x16(LY18,t75);t216=x16(LY18,t213);t147=x16(t147,t3);t148=x16(t148,t3);t3=x16(LY0,t3);t64=x16(t64,t113);t46=x16(t46,t59);t81=x16(t89,t81);t89=x16(t109,t115);t113=x16(t150,t116);t115=x16(t92,t118);t116=x16(t174,t120);t118=x16(t17,t214);t120=x16(t92,t141);t45=x16(t28,t45);t150=x16(t168,t112);t112=x16(t140,t112);t82=x16(t82,t122);t54=x16(t62,t54);t122=x16(t151,t123);t40=x16(t47,t40);t47=x16(t63,t124);t63=x16(LY0,t142);t123=x16(LY0,t216);t94=x16(t94,t3);t124=x16(t145,t125);t46=x16(t28,t46);t89=x16(t169,t89);t125=x16(t154,t113);t113=x16(t28,t113);t127=x16(t140,t127);t129=x16(t55,t129);t145=x16(t15,t118);t151=x16(t152,t50);t50=x16(t126,t50);t120=x16(t28,t120);t112=x16(t28,t112);t109=x16(t109,t130);t130=x16(t134,t131);t58=x16(t58,t132);t131=x16(LY18,t63);t94=x16(t95,t94);t95=x16(t35,t113);t113=x16(t35,t133);t132=x16(t98,t135);t133=x16(LY18,t151);t134=x16(LY18,t50);t3=x16(t3,t58);t135=x16(t166,t136);t136=x16(t167,t136);t166=x16(t211,t134);t3=x16(t108,t3);t85=x16(t85,t137);t60=x16(t60,t3);t3=x16(t166,t3);t108=x16(t165,t138);t84=x16(t84,t85);t78=a16(t0,n16(t78));t85=a16(n16(t16),n16(t111));t137=a16(n16(t175),n16(t139));t138=a16(n16(t104),n16(t176));t165=a16(n16(LY5),n16(t182));t167=a16(t27,t152);t97=a16(n16(t97),n16(t139));t175=a16(n16(t104),n16(t187));t176=a16(n16(LY7),t23);t6=a16(t6,n16(LY18));t120=a16(t120,t2);t88=a16(t141,n16(t88));t74=a16(t74,n16(t148));t92=a16(t107,n16(t92));t93=a16(n16(t93),t156);t107=a16(n16(t215),n16(t2));t46=a16(t46,t102);t56=a16(n16(t56),n16(t147));t59=a16(n16(t72),t59);t72=a16(t82,t157);t82=a16(t0,n16(t212));t102=a16(n16(t16),n16(t126));t141=a16(t179,n16(t143));t147=a16(t11,t180);t148=a16(n16(LY5),n16(t198));t156=a16(t27,t153);t157=a16(t190,n16(t143));t179=a16(t11,t193);t180=a16(n16(LY7),n16(t29));t30=a16(n16(t30),n16(LY18));t20=a16(n16(t20),t2);t146=a16(t194,n16(t146));t69=a16(t69,n16(t136));t98=a16(n16(t128),t98);t128=a16(t130,t158);t130=a16(t206,n16(t2));t45=a16(t45,t164);t84=a16(n16(t124),t84);t73=a16(t73,n16(t144));t122=a16(n16(t122),t159);t124=a16(n16(t16),t152);t136=a16(t200,n16(t139));t144=a16(n16(t183),t104);t111=a16(t27,n16(t111));t103=a16(t103,n16(t139));t139=a16(n16(t184),t104);t125=a16(t125,t2);t95=a16(n16(t95),t154);t47=a16(n16(t47),t94);t35=a16(n16(t83),n16(t35));t54=a16(t54,t160);t83=a16(t150,n16(t2));t94=a16(t112,t168);t58=a16(t58,n16(t60));t60=a16(t96,n16(t140));t3=a16(n16(t3),t161);t16=a16(n16(t16),t153);t96=a16(n16(t202),n16(t143));t112=a16(t203,n16(t11));t27=a16(t27,n16(t126));t126=a16(n16(t189),n16(t143));t140=a16(t191,n16(t11));t25=a16(n16(t25),t2);t77=a16(n16(t77),t155);t64=a16(n16(t64),n16(t108));t108=a16(t110,t174);t40=a16(n16(t40),t162);t89=a16(n16(t89),n16(t2));t81=a16(t81,t169);t53=a16(t53,t135);t55=a16(n16(t119),t55);t109=a16(t109,t163);t110=x16(LY19,t6);t119=x16(LY19,t30);t135=x16(LY8,t176);t143=x16(LY8,t180);t150=x16(LY6,t165);t152=x16(LY6,t148);t144=x16(t124,t144);t139=x16(t111,t139);t153=x16(t167,t175);t147=x16(t102,t147);t140=x16(t27,t140);t154=x16(t156,t179);t138=x16(t85,t138);t112=x16(t16,t112);t155=x16(LY18,t110);t158=x16(LY18,t119);t159=x16(LY5,t150);t160=x16(LY5,t152);t161=x16(t85,t7);t162=x16(t167,t7);t163=x16(t102,t7);t164=x16(t156,t7);t168=x16(t124,t7);t169=x16(t111,t7);t174=x16(t16,t7);t175=x16(t27,t7);t176=x16(t78,t8);t179=x16(t82,t8);t182=x16(t136,t144);t183=x16(t103,t139);t184=x16(t97,t153);t187=x16(t141,t147);t189=x16(t126,t140);t190=x16(t157,t154);t191=x16(t137,t138);t193=x16(t96,t112);t194=x16(t0,t176);t198=x16(t0,t179);t23=x16(t135,t23);t200=x16(t112,t198);t202=x16(t155,t32);t203=x16(t110,t32);t32=x16(t158,t32);t29=x16(t143,t29);t206=x16(t18,t23);t9=x16(t9,t23);t212=x16(t159,t79);t79=x16(t176,t79);t215=x16(t12,t202);t217=x16(t13,t202);t218=x16(LY0,t202);t219=x16(t14,t202);t220=x16(LY4,t202);t221=x16(t17,t202);t222=x16(t17,t203);t223=x16(LY18,t32);t224=x16(t17,t32);t225=x16(t12,t32);t86=x16(t183,t86);t226=x16(t187,t37);t227=x16(t184,t38);t21=x16(t138,t21);t18=x16(t18,t29);t228=x16(LY4,t206);t9=x16(t6,t9);t229=x16(t160,t90);t230=x16(t179,t90);t141=x16(t141,t90);t90=x16(t152,t90);t97=x16(t97,t212);t103=x16(t103,t212);t136=x16(t136,t79);t79=x16(t137,t79);t137=x16(t189,t91);t212=x16(t14,t215);t231=x16(LY4,t215);t232=x16(LY18,t215);t233=x16(LY0,t215);t70=x16(t70,t217);t234=x16(LY18,t217);t235=x16(LY4,t217);t236=x16(t15,t217);t237=x16(t17,t218);t238=x16(t17,t219);t239=x16(t17,t220);t240=x16(t13,t223);t241=x16(t14,t223);t242=x16(LY4,t223);t243=x16(LY0,t223);t244=x16(t15,t223);t245=x16(t17,t223);t246=x16(t12,t223);t165=x16(t165,t86);t247=x16(t193,t100);t248=x16(t191,t43);t226=x16(t82,t226);t249=x16(t190,t44);t196=x16(t144,t196);t153=x16(t153,t197);t39=x16(t147,t39);t197=x16(LY4,t18);t68=x16(t85,t68);t85=x16(t180,t199);t180=x16(LY18,t9);t157=x16(t157,t229);t96=x16(t96,t230);t141=x16(t198,t141);t90=x16(t126,t90);t126=x16(t188,t97);t188=x16(t227,t97);t199=x16(LY5,t103);t86=x16(t86,t103);t103=x16(t0,t79);t22=x16(t22,t79);t79=x16(t182,t105);t137=x16(t148,t137);t148=x16(t140,t106);t201=x16(t136,t201);t230=x16(t15,t212);t250=x16(LY18,t212);t251=x16(t15,t70);t252=x16(LY18,t70);t253=x16(LY4,t70);t254=x16(t13,t236);t255=x16(t14,t240);t256=x16(LY18,t240);t257=x16(LY4,t240);t258=x16(t15,t240);t259=x16(LY0,t240);t260=x16(LY18,t241);t261=x16(t15,t241);t262=x16(t17,t241);t263=x16(t12,t241);t264=x16(t17,t242);t265=x16(t12,t242);t266=x16(t17,t243);t267=x16(t12,t243);t268=x16(t17,t244);t269=x16(t12,t244);t82=x16(t82,t247);t247=x16(t78,t248);t51=x16(t138,t51);t61=x16(t147,t61);t138=x16(t139,t209);t139=x16(t154,t210);t112=x16(t112,t211);t75=x16(t102,t75);t102=x16(t111,t213);t111=x16(LY0,t85);t29=x16(t29,t85);t147=x16(t192,t157);t154=x16(t249,t157);t192=x16(t205,t96);t204=x16(t204,t141);t188=x16(t28,t188);t186=x16(t186,t199);t19=x16(t19,t86);t78=x16(t78,t79);t79=x16(t229,t148);t86=x16(t144,t117);t117=x16(t90,t214);t144=x16(t12,t254);t14=x16(t14,t254);t148=x16(LY0,t254);t205=x16(t17,t254);t15=x16(t15,t255);t13=x16(t13,t260);t209=x16(t12,t260);t210=x16(t17,t261);t12=x16(t12,t261);t211=x16(LY0,t268);t51=x16(t176,t51);t61=x16(t179,t61);t121=x16(t200,t121);t140=x16(t140,t149);t30=x16(t30,t49);t6=x16(t6,t49);t49=x16(t156,t142);t124=x16(t124,t216);t23=x16(t23,t29);t29=x16(t28,t154);t86=x16(t194,t86);t142=x16(t17,t14);t17=x16(t17,t148);t149=x16(LY4,t30);t154=x16(LY4,t6);t156=x16(t26,t6);t200=x16(t62,t6);t16=x16(t16,t63);t63=x16(t167,t123);t123=x16(LY0,t23);t167=x16(t182,t151);t151=x16(t184,t151);t182=x16(t187,t50);t50=x16(t189,t50);t184=x16(LY18,t149);t187=x16(t71,t149);t62=x16(t62,t154);t26=x16(t26,t154);t27=x16(t27,t131);t131=x16(t183,t133);t133=x16(t191,t133);t183=x16(t190,t134);t134=x16(t193,t134);t65=x16(t65,t26);t189=x16(t187,t166);t190=x16(LY4,t65);t189=x16(t111,t189);t191=x16(LY18,t189);t51=a16(t51,t2);t176=a16(n16(t247),t176);t68=a16(n16(t68),n16(t133));t103=a16(n16(t170),t103);t21=a16(t21,t161);t133=a16(n16(t188),n16(t2));t150=a16(n16(t227),n16(t150));t63=a16(t63,t151);t97=a16(t178,n16(t97));t151=a16(n16(t153),t162);t153=a16(t0,t228);t161=a16(n16(t31),n16(t110));t162=a16(n16(t232),n16(t135));t170=a16(t172,n16(t234));t178=a16(n16(LY5),t206);t188=a16(t36,t155);t193=a16(n16(t231),n16(t135));t206=a16(t172,n16(t235));t110=a16(t36,n16(t110));t144=a16(n16(t144),n16(t135));t213=a16(t172,t236);t155=a16(n16(t31),t155);t214=a16(n16(t215),n16(t135));t215=a16(t172,t217);t61=a16(t61,t2);t179=a16(n16(t226),t179);t75=a16(t75,t182);t4=a16(t4,t141);t39=a16(n16(t39),t163);t29=a16(n16(t29),n16(t2));t141=a16(n16(t249),n16(t152));t49=a16(n16(t49),n16(t183));t152=a16(n16(t181),n16(t157));t139=a16(t139,t164);t157=a16(t0,n16(t197));t163=a16(n16(t31),n16(t119));t164=a16(t246,n16(t143));t181=a16(t24,t240);t18=a16(n16(LY5),n16(t18));t182=a16(t36,t158);t183=a16(t269,n16(t143));t197=a16(t24,t258);t36=a16(t36,n16(t119));t119=a16(t265,n16(t143));t216=a16(t24,n16(t257));t31=a16(n16(t31),t158);t158=a16(t225,n16(t143));t217=a16(t24,n16(t256));t86=a16(n16(t86),t2);t78=a16(n16(t78),t194);t124=a16(t124,n16(t167));t136=a16(t185,n16(t136));t167=a16(n16(t196),t168);t19=a16(n16(t19),n16(t2));t159=a16(t165,t159);t102=a16(n16(t102),t131);t131=a16(n16(t177),n16(t199));t138=a16(t138,t169);t165=a16(t233,n16(t135));t70=a16(n16(t172),n16(t70));t168=a16(t250,n16(t135));t169=a16(n16(t172),n16(t251));t177=a16(t212,n16(t135));t185=a16(n16(t172),t253);t135=a16(t230,n16(t135));t194=a16(n16(t172),t252);t121=a16(n16(t121),t2);t82=a16(n16(t82),t198);t16=a16(n16(t16),t134);t96=a16(n16(t145),n16(t96));t112=a16(t112,t174);t79=a16(n16(t79),n16(t2));t134=a16(t137,t160);t27=a16(t27,n16(t50));t50=a16(t118,n16(t90));t90=a16(n16(t140),t175);t12=a16(n16(t12),n16(t143));t15=a16(t15,n16(t24));t118=a16(n16(t263),n16(t143));t137=a16(t255,n16(t24));t140=a16(n16(t209),n16(t143));t13=a16(n16(t13),n16(t24));t143=a16(n16(t267),n16(t143));t145=a16(n16(t259),n16(t24));t160=x16(LY6,t178);t174=x16(LY6,t18);t175=x16(t31,t15);t196=x16(t161,t170);t198=x16(t31,t217);t199=x16(t110,t213);t209=x16(t119,t216);t212=x16(t214,t215);t225=x16(t177,t185);t226=x16(t165,t70);t227=x16(t183,t197);t228=x16(t143,t145);t229=x16(t164,t181);t230=x16(t118,t137);t231=x16(t140,t13);t170=x16(t162,t170);t217=x16(t158,t217);t232=x16(LY1,t181);t233=x16(t110,t169);t194=x16(t161,t194);t197=x16(LY18,t197);t234=x16(t157,t163);t235=x16(t18,t36);t70=x16(t155,t70);t215=x16(t155,t215);t236=x16(t188,t206);t185=x16(t188,t185);t240=x16(t153,t155);t169=x16(t168,t169);t246=x16(t153,t162);t247=x16(t157,t12);t206=x16(t193,t206);t181=x16(t163,t181);t248=x16(t110,t7);t249=x16(t182,t7);t250=x16(t36,t7);t251=x16(t161,t7);t252=x16(t31,t7);t253=x16(t163,t7);t255=x16(t188,t7);t7=x16(t155,t7);t256=x16(t157,t8);t257=x16(t153,t8);t178=x16(t178,t8);t8=x16(t18,t8);t18=x16(t160,t236);t258=x16(t0,t256);t259=x16(t0,t257);t263=x16(t199,t178);t265=x16(t233,t178);t267=x16(t168,t265);t13=x16(t13,t71);t5=x16(t209,t5);t71=x16(t160,t173);t269=x16(t178,t173);t270=x16(t257,t173);t173=x16(t259,t173);t271=x16(t216,t80);t272=x16(t229,t37);t38=x16(t188,t38);t5=x16(t235,t5);t273=x16(t174,t52);t52=x16(t256,t52);t168=x16(t168,t71);t274=x16(t144,t71);t177=x16(t177,t269);t193=x16(t193,t269);t214=x16(t214,t270);t165=x16(t165,t270);t269=x16(t135,t173);t162=x16(t162,t173);t91=x16(t235,t91);t235=x16(t182,t99);t99=x16(t267,t99);t100=x16(t175,t100);t101=x16(t194,t101);t43=x16(t196,t43);t267=x16(t234,t272);t270=x16(t227,t44);t44=x16(t144,t44);t272=x16(t206,t38);t38=x16(t80,t38);t275=x16(t215,t195);t18=x16(t18,t195);t110=x16(t110,t9);t9=x16(t161,t9);t119=x16(t119,t273);t118=x16(t118,t273);t161=x16(LY5,t273);t0=x16(t0,t52);t195=x16(t158,t52);t273=x16(t12,t52);t221=x16(t221,t214);t222=x16(t222,t162);t105=x16(t240,t105);t240=x16(t70,t106);t71=x16(t71,t106);t52=x16(t52,t106);t91=x16(t230,t91);t237=x16(t165,t237);t238=x16(t177,t238);t239=x16(t193,t239);t235=x16(t231,t235);t247=x16(t247,t100);t101=x16(t135,t101);t43=x16(t246,t43);t48=x16(t198,t48);t246=x16(t182,t270);t44=x16(t263,t44);t38=x16(t225,t38);t263=x16(t263,t207);t207=x16(t257,t207);t265=x16(t265,t208);t208=x16(t257,t208);t270=x16(t259,t275);t209=x16(t209,t85);t227=x16(t227,t85);t229=x16(t229,t85);t85=x16(t217,t85);t217=x16(LY0,t110);t275=x16(LY0,t9);t155=x16(t155,t180);t180=x16(t188,t180);t183=x16(t183,t161);t140=x16(t140,t161);t106=x16(t106,t161);t161=x16(t164,t0);t0=x16(t143,t0);t143=x16(t224,t195);t164=x16(t234,t114);t188=x16(t226,t105);t80=x16(t80,t105);t105=x16(t173,t240);t71=x16(t185,t71);t173=x16(t145,t52);t52=x16(t114,t52);t114=x16(t118,t262);t224=x16(t119,t264);t101=x16(t153,t101);t153=x16(t157,t48);t157=x16(t196,t207);t207=x16(t194,t208);t208=x16(t228,t111);t230=x16(t230,t111);t231=x16(t231,t111);t12=x16(t12,t111);t111=x16(LY0,t155);t234=x16(LY0,t180);t240=x16(t268,t183);t262=x16(t28,t183);t264=x16(t235,t140);t106=x16(t36,t106);t245=x16(t245,t161);t266=x16(t266,t0);t164=x16(t228,t164);t80=x16(t212,t80);t173=x16(t163,t173);t100=x16(t100,t52);t48=x16(t48,t52);t37=x16(t37,t52);t52=x16(t274,t205);t205=x16(t273,t210);t210=x16(t140,t211);t153=x16(t158,t153);t158=x16(t36,t30);t30=x16(t182,t30);t6=x16(t199,t6);t12=x16(t15,t12);t15=x16(t212,t23);t170=x16(t170,t23);t144=x16(t144,t23);t23=x16(t206,t23);t199=x16(t246,t262);t28=x16(t28,t264);t206=x16(t137,t106);t106=x16(t271,t106);t37=x16(t181,t37);t142=x16(t269,t142);t17=x16(t168,t17);t149=x16(t163,t149);t137=x16(t137,t158);t158=x16(t216,t158);t13=x16(t13,t30);t30=x16(t197,t30);t154=x16(t196,t154);t156=x16(t215,t156);t181=x16(t185,t200);t185=x16(t217,t123);t196=x16(t225,t123);t123=x16(t226,t123);t144=x16(t213,t144);t184=x16(t198,t184);t175=x16(t175,t187);t187=x16(t232,t149);t145=x16(t145,t149);t137=x16(t57,t137);t149=x16(LY1,t158);t62=x16(t70,t62);t26=x16(t236,t26);t70=x16(t169,t185);t135=x16(t135,t166);t57=x16(t57,t145);t65=x16(t233,t65);t145=x16(t194,t190);t158=x16(t182,t189);t31=x16(t31,t189);t135=x16(t135,t145);t36=x16(t36,t191);t163=x16(t163,t191);t166=x16(LY0,t158);t169=x16(LY0,t31);t182=x16(LY0,t36);t185=x16(LY0,t163);t157=a16(t157,t2);t43=a16(n16(t43),t257);t9=a16(t9,n16(t170));t162=a16(n16(t203),t162);t154=a16(n16(t154),t251);t18=a16(n16(t18),n16(t2));t170=a16(n16(t272),n16(t160));t23=a16(n16(t180),n16(t23));t180=a16(t220,n16(t193));t26=a16(t26,t255);t189=a16(n16(t263),t2);t44=a16(n16(t44),t178);t110=a16(n16(t110),n16(t144));t144=a16(n16(t254),t274);t6=a16(t6,t248);t190=a16(n16(t270),n16(t2));t80=a16(t80,t259);t15=a16(t155,n16(t15));t155=a16(t202,t214);t156=a16(n16(t156),t7);t37=a16(n16(t37),t2);t191=a16(n16(t267),t256);t185=a16(t185,t229);t161=a16(t223,n16(t161));t187=a16(t187,t253);t193=a16(t199,n16(t2));t194=a16(n16(t246),n16(t174));t166=a16(n16(t166),t227);t183=a16(n16(t244),t183);t30=a16(n16(t30),t249);t106=a16(t106,t2);t5=a16(n16(t5),t8);t182=a16(n16(t182),t209);t119=a16(t242,n16(t119));t149=a16(n16(t149),t250);t48=a16(t48,n16(t2));t153=a16(t153,t258);t85=a16(t169,t85);t32=a16(n16(t32),n16(t195));t169=a16(t184,t252);t105=a16(n16(t105),t2);t184=a16(n16(t188),t259);t111=a16(n16(t111),t123);t123=a16(t218,n16(t165));t7=a16(t62,t7);t62=a16(n16(t265),n16(t2));t99=a16(t99,t178);t70=a16(t217,n16(t70));t148=a16(n16(t148),n16(t168));t65=a16(n16(t65),t248);t71=a16(n16(t71),t2);t38=a16(t38,n16(t160));t160=a16(t234,t196);t165=a16(t219,t177);t168=a16(n16(t181),t255);t177=a16(t207,n16(t2));t101=a16(t101,t257);t135=a16(n16(t275),t135);t14=a16(n16(t14),n16(t269));t145=a16(t145,t251);t100=a16(t100,t2);t178=a16(n16(t247),t258);t12=a16(n16(t31),n16(t12));t31=a16(n16(t261),t273);t175=a16(n16(t175),t252);t181=a16(t206,n16(t2));t8=a16(t91,t8);t36=a16(t36,n16(t230));t91=a16(t241,t118);t118=a16(t137,t250);t28=a16(t28,t2);t137=a16(t235,n16(t174));t158=a16(t158,n16(t231));t140=a16(n16(t260),n16(t140));t13=a16(t13,t249);t2=a16(n16(t173),n16(t2));t164=a16(t164,t256);t163=a16(n16(t163),n16(t208));t0=a16(t243,t0);t57=a16(n16(t57),t253);t51=x16(t51,t1);t173=x16(t176,t76);t22=n16(x16(t68,t22));t68=x16(t103,t104);t21=x16(t21,LY20);t103=n16(x16(t133,t1));t133=x16(t150,t76);t63=n16(x16(t63,t126));t97=n16(x16(t97,t104));t126=x16(t151,LY20);t150=x16(t157,t1);t43=n16(x16(t43,t171));t9=n16(x16(t9,t222));t151=n16(x16(t162,t172));t154=n16(x16(t154,LY20));t18=n16(x16(t18,t1));t157=n16(x16(t170,t171));t23=n16(x16(t23,t239));t162=x16(t180,t172);t26=n16(x16(t26,LY20));t170=n16(x16(t189,t1));t44=n16(x16(t44,t171));t52=n16(x16(t110,t52));t110=x16(t144,t172);t6=x16(t6,LY20);t144=x16(t190,t1);t80=n16(x16(t80,t171));t15=x16(t15,t221);t155=n16(x16(t155,t172));t156=x16(t156,LY20);t120=n16(x16(t120,t1));t88=x16(t88,t33);t74=n16(x16(t74,t115));t92=x16(t92,t34);t93=n16(x16(t93,LY20));t107=x16(t107,t1);t46=x16(t46,t33);t56=n16(x16(t56,t66));t59=n16(x16(t59,t34));t66=n16(x16(t72,LY20));t61=x16(t61,t1);t72=x16(t179,t87);t75=x16(t75,t204);t4=n16(x16(t4,t11));t39=x16(t39,LY20);t29=n16(x16(t29,t1));t115=x16(t141,t87);t49=x16(t49,t147);t141=x16(t152,t11);t139=x16(t139,LY20);t37=x16(t37,t1);t147=x16(t191,t10);t152=n16(x16(t185,t245));t161=n16(x16(t161,t24));t174=n16(x16(t187,LY20));t176=n16(x16(t193,t1));t179=x16(t194,t10);t166=n16(x16(t166,t240));t180=x16(t183,t24);t30=n16(x16(t30,LY20));t106=n16(x16(t106,t1));t5=x16(t5,t10);t182=n16(x16(t182,t224));t119=x16(t119,t24);t149=x16(t149,LY20);t48=x16(t48,t1);t153=x16(t153,t10);t85=x16(t85,t143);t32=n16(x16(t32,t24));t143=x16(t169,LY20);t20=n16(x16(t20,t1));t146=n16(x16(t146,t41));t69=n16(x16(t69,t132));t98=x16(t98,t42);t128=n16(x16(t128,LY20));t130=x16(t130,t1);t45=n16(x16(t45,t41));t67=n16(x16(t84,t67));t73=n16(x16(t73,t42));t84=n16(x16(t122,LY20));t86=x16(t86,t1);t78=x16(t78,t76);t122=n16(x16(t124,t201));t124=x16(t136,t104);t132=x16(t167,LY20);t19=n16(x16(t19,t1));t76=x16(t159,t76);t102=x16(t102,t186);t104=n16(x16(t131,t104));t131=x16(t138,LY20);t105=x16(t105,t1);t136=n16(x16(t184,t171));t111=n16(x16(t111,t237));t123=n16(x16(t123,t172));t7=n16(x16(t7,LY20));t62=n16(x16(t62,t1));t99=n16(x16(t99,t171));t17=x16(t70,t17);t70=x16(t148,t172);t65=n16(x16(t65,LY20));t71=n16(x16(t71,t1));t38=n16(x16(t38,t171));t138=x16(t160,t238);t148=x16(t165,t172);t159=x16(t168,LY20);t160=x16(t177,t1);t101=n16(x16(t101,t171));t135=x16(t135,t142);t14=n16(x16(t14,t172));t142=x16(t145,LY20);t125=n16(x16(t125,t1));t95=x16(t95,t33);t47=x16(t47,t113);t35=x16(t35,t34);t54=n16(x16(t54,LY20));t83=x16(t83,t1);t33=x16(t94,t33);t58=n16(x16(t58,t127));t34=n16(x16(t60,t34));t3=n16(x16(t3,LY20));t60=x16(t121,t1);t82=x16(t82,t87);t16=x16(t16,t192);t94=n16(x16(t96,t11));t96=x16(t112,LY20);t79=n16(x16(t79,t1));t87=x16(t134,t87);t27=n16(x16(t27,t117));t11=x16(t50,t11);t50=x16(t90,LY20);t90=x16(t100,t1);t100=x16(t178,t10);t12=n16(x16(t12,t205));t31=n16(x16(t31,t24));t112=n16(x16(t175,LY20));t113=n16(x16(t181,t1));t8=x16(t8,t10);t36=x16(t36,t114);t91=x16(t91,t24);t114=n16(x16(t118,LY20));t28=n16(x16(t28,t1));t117=x16(t137,t10);t118=x16(t158,t210);t121=x16(t140,t24);t13=x16(t13,LY20);t2=x16(t2,t1);t10=x16(t164,t10);t127=x16(t163,t266);t0=n16(x16(t0,t24));t24=x16(t57,LY20);t25=n16(x16(t25,t1));t57=n16(x16(t77,t41));t64=x16(t64,t116);t77=x16(t108,t42);t40=n16(x16(t40,LY20));t1=x16(t89,t1);t41=n16(x16(t81,t41));t53=n16(x16(t53,t129));t42=n16(x16(t55,t42));t55=n16(x16(t109,LY20));t22=o16(t68,t22);t22=o16(t22,t51);t22=o16(t22,t173);t21=o16(t22,t21);t22=o16(t122,t124);t22=o16(t22,t86);t22=o16(t22,t78);t22=o16(t22,t132);t4=o16(t4,t75);t4=o16(t4,t61);t4=o16(t4,t72);t4=o16(t4,t39);t16=o16(t16,t94);t16=o16(t16,t60);t16=o16(t16,t82);t16=o16(t16,t96);t39=o16(t110,t52);t39=o16(t39,t170);t39=o16(t39,t44);t6=o16(t39,t6);t39=o16(t138,t148);t39=o16(t39,t71);t38=o16(t39,t38);t38=o16(t38,t159);t39=o16(t119,t182);t39=o16(t39,t106);t5=o16(t39,t5);t5=o16(t5,t149);t39=o16(t118,t121);t28=o16(t39,t28);t28=o16(t28,t117);t13=o16(t28,t13);t9=o16(t151,t9);t9=o16(t9,t150);t9=o16(t9,t43);t9=o16(t9,t154);t28=o16(t111,t123);t28=o16(t28,t105);t28=o16(t28,t136);t7=o16(t28,t7);t28=o16(t161,t152);t28=o16(t28,t37);t28=o16(t28,t147);t28=o16(t28,t174);t12=o16(t12,t31);t12=o16(t12,t90);t12=o16(t12,t100);t12=o16(t12,t112);t31=o16(t92,t74);t31=o16(t31,t120);t31=o16(t31,t88);t31=o16(t31,t93);t35=o16(t47,t35);t35=o16(t35,t125);t35=o16(t35,t95);t35=o16(t35,t54);t37=o16(t98,t69);t20=o16(t37,t20);t20=o16(t20,t146);t20=o16(t20,t128);t37=o16(t64,t77);t25=o16(t37,t25);t25=o16(t25,t57);t25=o16(t25,t40);t37=o16(t97,t63);t37=o16(t37,t103);t37=o16(t37,t133);t37=o16(t37,t126);t39=o16(t102,t104);t19=o16(t39,t19);t19=o16(t19,t76);t19=o16(t19,t131);t39=o16(t141,t49);t29=o16(t39,t29);t29=o16(t29,t115);t29=o16(t29,t139);t11=o16(t27,t11);t11=o16(t11,t79);t11=o16(t11,t87);t11=o16(t11,t50);t15=o16(t155,t15);t15=o16(t15,t144);t15=o16(t15,t80);t15=o16(t15,t156);t14=o16(t135,t14);t14=o16(t14,t160);t14=o16(t14,t101);t14=o16(t14,t142);t27=o16(t32,t85);t27=o16(t27,t48);t27=o16(t27,t153);t27=o16(t27,t143);t0=o16(t127,t0);t0=o16(t0,t2);t0=o16(t0,t10);t0=o16(t0,t24);t2=o16(t162,t23);t2=o16(t2,t18);t2=o16(t2,t157);t2=o16(t2,t26);t10=o16(t17,t70);t10=o16(t10,t62);t10=o16(t10,t99);t10=o16(t10,t65);t17=o16(t180,t166);t17=o16(t17,t176);t17=o16(t17,t179);t17=o16(t17,t30);t18=o16(t36,t91);t18=o16(t18,t113);t8=o16(t18,t8);t8=o16(t8,t114);t18=o16(t59,t56);t18=o16(t18,t107);t18=o16(t18,t46);t18=o16(t18,t66);t23=o16(t58,t34);t23=o16(t23,t83);t23=o16(t23,t33);t3=o16(t23,t3);t23=o16(t73,t67);t23=o16(t23,t130);t23=o16(t23,t45);t23=o16(t23,t84);t24=o16(t53,t42);t1=o16(t24,t1);t1=o16(t1,t41);t1=o16(t1,t55);OB(0)=n16(t21);OB(1)=n16(t22);OB(2)=n16(t4);OB(3)=n16(t16);OB(4)=n16(t6);OB(5)=n16(t38);OB(6)=n16(t5);OB(7)=n16(t13);OB(8)=n16(t9);OB(9)=n16(t7);OB(10)=n16(t28);OB(11)=n16(t12);OB(12)=n16(t31);OB(13)=n16(t35);OB(14)=n16(t20);OB(15)=n16(t25);OB(16)=n16(t37);OB(17)=n16(t19);OB(18)=n16(t29);OB(19)=n16(t11);OB(20)=n16(t15);OB(21)=n16(t14);OB(22)=n16(t27);OB(23)=n16(t0);OB(24)=n16(t2);OB(25)=n16(t10);OB(26)=n16(t17);OB(27)=n16(t8);OB(28)=n16(t18);OB(29)=n16(t3);OB(30)=n16(t23);OB(31)=n16(t1);}while(0)
#define RU4_CASC2_Y17_PAIR_EVAL(Y25, BM5, PAR, DO_FLP, HAS17, CAP_S2_STMT, OK_C0, OK_F0, OK_C1, OK_F1) do{u32 _ry=(Y25);u1 _a=(u1)((_ry>>10)&1),_b=(u1)((_ry>>11)&1),_c=(u1)((_ry>>12)&1),_d=(u1)((_ry>>13)&1),_e=(u1)((_ry>>14)&1);(void)_e;u1 _f=(u1)((_ry>>0)&1),_g=(u1)((_ry>>1)&1),_h=(u1)((_ry>>2)&1),_i=x1((u1)((_ry>>3)&1),0u),_j=(u1)((_ry>>4)&1);u1 _k=(u1)((_ry>>5)&1),_l=(u1)((_ry>>6)&1),_m=(u1)((_ry>>7)&1),_n=(u1)((_ry>>8)&1),_o=(u1)((_ry>>9)&1);u1 _p=(u1)((_ry>>15)&1),_q=(u1)((_ry>>16)&1),_r=(u1)((_ry>>17)&1),_s=(u1)((_ry>>18)&1),_t=(u1)((_ry>>19)&1);u1 _v=(u1)((_ry>>20)&1),_w=(u1)((_ry>>21)&1),_x=(u1)((_ry>>22)&1),_y=(u1)((_ry>>23)&1),_z=(u1)((_ry>>24)&1);u8 _rm=(BM5);u1 _A=(u1)((_rm>>0)&1),_B=(u1)((_rm>>1)&1),_C=(u1)((_rm>>2)&1),_D=(u1)((_rm>>3)&1),_E=(u1)((_rm>>4)&1);u1 _F=(PAR);u1 _G=x1(_w,_C);u1 _H=x1(_y,_B);u1 _I=x1(_w,_D);u1 _J=x1(_C,_E);u1 _K=x1(_r,_E);u1 _L=x1(_n,_C);u1 _M=x1(_f,_A);u1 _N=x1(_p,_B);u1 _O=x1(_A,_C);u1 _P=x1(_q,_A);u1 _Q=x1(_k,_F);u1 _R=x1(_s,_K);u1 _S=x1(_l,_Q);u1 _T=a1(_f,_A);u1 _U=a1(_G,_I);u1 _V=a1(not1(_j),not1(_J));u1 _W=x1(_k,_V);u1 _X=x1(_w,_U);u1 _Y=x1(_g,_T);u1 _Z=x1(_t,_W);u1 _aa=x1(_x,_X);u1 _ab=x1(_d,_Z);u1 _ac=x1(_Z,_aa);u1 _ad=x1(_J,_aa);u1 _ae=x1(_Y,_S);u1 _af=x1(_Y,_ac);u1 _ag=x1(_B,_af);u1 _ah=a1(not1(_X),not1(_x));u1 _ai=x1(_y,_ah);u1 _aj=a1(_H,not1(_ai));u1 _ak=x1(_z,_aj);u1 _al=x1(_y,_ak);u1 _am=x1(_D,_al);u1 _an=x1(_G,_am);u1 _ao=x1(_F,_an);u1 _ap=x1(_M,_an);u1 _aq=x1(_aa,_ao);u1 _ar=x1(_E,_ap);u1 _as=x1(_R,_ap);u1 _at=x1(_aa,_ap);u1 _av=x1(_N,_at);u1 _aw=a1(not1(_m),not1(_ao));u1 _ax=a1(not1(_ar),not1(_s));u1 _ay=x1(_n,_aw);u1 _az=x1(_t,_ax);u1 _aA=x1(_ax,_ae);u1 _aB=x1(_ai,_aA);u1 _aC=x1(_ax,_ag);u1 _aD=x1(_A,_aC);u1 _aE=x1(_L,_aC);u1 _aF=x1(_p,_aD);u1 _aG=x1(_K,_aD);u1 _aH=x1(_aq,_aE);u1 _aI=x1(_aw,_aH);u1 _aJ=x1(_I,_aH);u1 _aK=x1(_aD,_aI);u1 _aL=x1(_o,_aJ);u1 _aM=x1(_k,_aK);u1 _aN=x1(_l,_aL);u1 _aO=x1(_f,_aN);u1 _aP=x1(_E,_aO);u1 _aQ=x1(_V,_aP);u1 _aR=a1(_aM,not1(_W));u1 _aS=a1(_ac,not1(_az));u1 _aT=a1(_aE,not1(_ay));u1 _aU=a1(not1(_av),_aF);u1 _aV=x1(_p,_aU);u1 _aW=x1(_v,_aS);u1 _aX=x1(_aR,_aT);u1 _aY=x1(_q,_aV);u1 _aZ=x1(_aR,_aV);u1 _ba=x1(_aW,_ab);u1 _bb=x1(_aZ,_aB);u1 _bc=x1(_aW,_bb);u1 _bd=x1(_aX,_aQ);u1 _be=x1(_b,_c);u1 _bf=x1(_b,_aq);u1 _bg=x1(_c,_aI);u1 _bh=x1(_B,_bg);u1 _bi=x1(_O,_bh);u1 _bj=x1(_ba,_bg);u1 _a11_0=a1(_bd,_bf);u1 _bk=x1(_a11_0,_be);u1 _bl=x1(_bk,_ad);u1 _bm=x1(_az,_bl);u1 _bn=x1(_P,_bm);u1 _bo=x1(_bl,_bc);u1 _a12_0=a1(not1(_bn),_aY);u1 _a13_0=a1(not1(_bi),_bk);u1 _bp=x1(_r,_a12_0);u1 _bq=x1(_q,_bp);u1 _br=x1(_bp,_bo);u1 _a14_0=a1(not1(_aG),_bq);u1 _c0_0=not1(_br);u1 _c1_0=x1(_a13_0,not1(_bj));u1 _c2_0=x1(_a14_0,_as);u1 _p_cur_0=a1(not1(o1(_c0_0,_c1_0)),not1(_c2_0));u1 _c2_flp_0=x1(a1(_aG,not1(_bq)),not1(_as));u1 _p_flp_0=a1((DO_FLP),a1(not1(o1(not1(_c0_0),_c1_0)),not1(_c2_flp_0)));if(o1(_p_cur_0,_p_flp_0)){CAP_S2_STMT;u1 _bs=x1(_x,_U);u1 _bt=x1(_g,_B);u1 _bv=x1(_k,_t);u1 _bw=x1(_C,_D);u1 _bx=x1(_p,_A);u1 _by=x1(_n,_o);u1 _bz=x1(_A,_C);u1 _bA=x1(_h,_b);u1 _bB=x1(_p,_t);u1 _bC=x1(_E,_bt);u1 _bD=x1(_T,_bv);u1 _bE=x1(_F,_bv);u1 _bF=x1(_b,_bw);u1 _bG=x1(_B,_bx);u1 _bH=x1(_i,_bx);u1 _bI=x1(_a,_by);u1 _bJ=x1(_w,_V);u1 _bK=x1(_bz,_V);u1 _bL=x1(_f,_bC);u1 _bM=x1(_bB,_bC);u1 _bN=a1(_bC,_Y);u1 _bO=x1(_bE,_bF);u1 _bP=x1(_J,_bG);u1 _bQ=x1(_J,_bH);u1 _bR=x1(_bF,_bs);u1 _bS=x1(_h,_bN);u1 _bT=x1(_bJ,_bO);u1 _bU=x1(_bA,_bP);u1 _bV=x1(_bD,_bQ);u1 _bW=x1(_bM,_bR);u1 _bX=x1(_g,_bS);u1 _bY=x1(_W,_bU);u1 _bZ=x1(_bN,_bV);u1 _ca=x1(_bS,_bW);u1 _cb=x1(_z,_aj);u1 _cc=x1(_ah,_cb);u1 _cd=x1(_F,_al);u1 _ce=x1(_bK,_al);u1 _cf=x1(_bL,_cd);u1 _cg=x1(_bZ,_cd);u1 _ch=x1(_bD,_ax);u1 _ci=x1(_bT,_ax);u1 _cj=x1(_cf,_ch);u1 _ck=x1(_v,_aS);u1 _cl=x1(_b,_cj);u1 _cm=x1(_l,_aR);u1 _cn=x1(_cg,_cm);u1 _co=x1(_by,_aT);u1 _cp=x1(_ci,_aT);u1 _cq=x1(_q,_aU);u1 _cr=x1(_cm,_co);u1 _cs=x1(_bY,_cq);u1 _ct=x1(_ck,_cq);u1 _cv=x1(_a,_cr);u1 _cw=x1(_ca,_ct);u1 _cx=x1(_cn,_ct);u1 _cy=x1(_ce,_cv);u1 _cz=x1(_cl,_cv);u1 _cA=x1(_ay,_cw);u1 _cB=x1(_bI,_cw);u1 _cC=x1(_c,_a11_0);u1 _cD=x1(_cs,_cC);u1 _cE=x1(_cc,_cC);u1 _cF=a1(_bX,not1(_cD));u1 _cG=x1(_aw,_cE);u1 _cH=x1(_cA,_cE);u1 _cI=x1(_cx,_cF);u1 _cJ=x1(_cp,_cG);u1 _cK=x1(_cB,_cG);u1 _cL=a1(_cy,_cH);u1 _cM=a1(_co,not1(_cJ));u1 _cN=x1(_cz,_cL);u1 _cO=x1(_cK,_cM);u1 _cP=o1(not1(_cI),_cO);u1 _cQ=o1(_cN,_cP);u1 _s2p_p0=not1(_cQ);(OK_C0)=a1(_p_cur_0,_s2p_p0);(OK_F0)=a1(_p_flp_0,_s2p_p0);}if((HAS17)){u1 _ry11_1=not1(_b),_ry12_1=x1(_c,_ry11_1);u1 _cR=x1(_ry11_1,_ry12_1);u1 _cS=x1(_ry11_1,_aq);u1 _cT=x1(_ry12_1,_aI);u1 _cU=x1(_B,_cT);u1 _cV=x1(_O,_cU);u1 _cW=x1(_ba,_cT);u1 _a11_1=a1(_bd,_cS);u1 _cX=x1(_a11_1,_cR);u1 _cY=x1(_cX,_ad);u1 _cZ=x1(_az,_cY);u1 _da=x1(_P,_cZ);u1 _db=x1(_cY,_bc);u1 _a12_1=a1(not1(_da),_aY);u1 _a13_1=a1(not1(_cV),_cX);u1 _dc=x1(_r,_a12_1);u1 _dd=x1(_q,_dc);u1 _de=x1(_dc,_db);u1 _a14_1=a1(not1(_aG),_dd);u1 _c0_1=not1(_de);u1 _c1_1=x1(_a13_1,not1(_cW));u1 _c2_1=x1(_a14_1,_as);u1 _p_cur_1=a1(not1(o1(_c0_1,_c1_1)),not1(_c2_1));u1 _c2_flp_1=x1(a1(_aG,not1(_dd)),not1(_as));u1 _p_flp_1=a1((DO_FLP),a1(not1(o1(not1(_c0_1),_c1_1)),not1(_c2_flp_1)));if(o1(_p_cur_1,_p_flp_1)){CAP_S2_STMT;u1 _df=x1(_x,_U);u1 _dg=x1(_g,_B);u1 _dh=x1(_k,_t);u1 _di=x1(_C,_D);u1 _dj=x1(_p,_A);u1 _dk=x1(_n,_o);u1 _dl=x1(_A,_C);u1 _dm=x1(_h,_ry11_1);u1 _dn=x1(_p,_t);u1 _do=x1(_E,_dg);u1 _dp=x1(_T,_dh);u1 _dq=x1(_F,_dh);u1 _dr=x1(_ry11_1,_di);u1 _ds=x1(_B,_dj);u1 _dt=x1(_i,_dj);u1 _dv=x1(_a,_dk);u1 _dw=x1(_w,_V);u1 _dx=x1(_dl,_V);u1 _dy=x1(_f,_do);u1 _dz=x1(_dn,_do);u1 _dA=a1(_do,_Y);u1 _dB=x1(_dq,_dr);u1 _dC=x1(_J,_ds);u1 _dD=x1(_J,_dt);u1 _dE=x1(_dr,_df);u1 _dF=x1(_h,_dA);u1 _dG=x1(_dw,_dB);u1 _dH=x1(_dm,_dC);u1 _dI=x1(_dp,_dD);u1 _dJ=x1(_dz,_dE);u1 _dK=x1(_g,_dF);u1 _dL=x1(_W,_dH);u1 _dM=x1(_dA,_dI);u1 _dN=x1(_dF,_dJ);u1 _dO=x1(_z,_aj);u1 _dP=x1(_ah,_dO);u1 _dQ=x1(_F,_al);u1 _dR=x1(_dx,_al);u1 _dS=x1(_dy,_dQ);u1 _dT=x1(_dM,_dQ);u1 _dU=x1(_dp,_ax);u1 _dV=x1(_dG,_ax);u1 _dW=x1(_dS,_dU);u1 _dX=x1(_v,_aS);u1 _dY=x1(_ry11_1,_dW);u1 _dZ=x1(_l,_aR);u1 _ea=x1(_dT,_dZ); \
u1 _eb=x1(_dk,_aT);u1 _ec=x1(_dV,_aT);u1 _ed=x1(_q,_aU);u1 _ee=x1(_dZ,_eb);u1 _ef=x1(_dL,_ed);u1 _eg=x1(_dX,_ed);u1 _eh=x1(_a,_ee);u1 _ei=x1(_dN,_eg);u1 _ej=x1(_ea,_eg);u1 _ek=x1(_dR,_eh);u1 _el=x1(_dY,_eh);u1 _em=x1(_ay,_ei);u1 _en=x1(_dv,_ei);u1 _eo=x1(_ry12_1,_a11_1);u1 _ep=x1(_ef,_eo);u1 _eq=x1(_dP,_eo);u1 _er=a1(_dK,not1(_ep));u1 _es=x1(_aw,_eq);u1 _et=x1(_em,_eq);u1 _ev=x1(_ej,_er);u1 _ew=x1(_ec,_es);u1 _ex=x1(_en,_es);u1 _ey=a1(_ek,_et);u1 _ez=a1(_eb,not1(_ew));u1 _eA=x1(_el,_ey);u1 _eB=x1(_ex,_ez);u1 _eC=o1(not1(_ev),_eB);u1 _eD=o1(_eA,_eC);u1 _s2p_p1=not1(_eD);(OK_C1)=a1(_p_cur_1,_s2p_p1);(OK_F1)=a1(_p_flp_1,_s2p_p1);}}}while(0)
#endif
#ifndef U_RECON_K5_0X58C_UNIV_I1_H
#define U_RECON_K5_0X58C_UNIV_I1_H
_AI u32 u_recon_k5_0x58c_univ_i1(u32 y25,u8 bm5,u1 par){(void)y25;(void)bm5;(void)par;u1 y0=(u1)((y25>>0)&1),y1=(u1)((y25>>1)&1),y2=(u1)((y25>>2)&1),y4=(u1)((y25>>4)&1),y5=(u1)((y25>>5)&1);u1 y6=(u1)((y25>>6)&1),y7=(u1)((y25>>7)&1),y8=(u1)((y25>>8)&1),y9=(u1)((y25>>9)&1),y11=(u1)((y25>>11)&1);u1 y12=(u1)((y25>>12)&1),y15=(u1)((y25>>15)&1),y16=(u1)((y25>>16)&1),y18=(u1)((y25>>18)&1),y19=(u1)((y25>>19)&1);u1 y20=(u1)((y25>>20)&1),y21=(u1)((y25>>21)&1),y22=(u1)((y25>>22)&1),y23=(u1)((y25>>23)&1),y24=(u1)((y25>>24)&1);u1 m0=(u1)((bm5>>0)&1),m1=(u1)((bm5>>1)&1),m2=(u1)((bm5>>2)&1),m3=(u1)((bm5>>3)&1),m4=(u1)((bm5>>4)&1);u1 _a=x1(y21,m2);u1 _b=x1(y21,m3);u1 _c=x1(y23,m1);u1 _d=x1(m1,m4);u1 _e=x1(m2,m4);u1 _f=x1(m4,par);u1 _g=a1(y0,m0);u1 _h=x1(m3,par);u1 _i=x1(m0,m2);u1 _j=x1(y15,m1);u1 _k=x1(y15,y16);u1 _l=x1(y5,par);u1 _m=x1(y11,y12);u1 _n=x1(y19,m4);u1 _o=a1(_a,_b);u1 _p=x1(m4,_b);u1 _q=x1(y1,_d);u1 _r=x1(y0,_d);u1 _s=a1(not1(y4),not1(_e));u1 _t=x1(y19,_e);u1 _v=x1(y1,_g);u1 _w=x1(m3,_j);u1 _x=x1(y21,_o);u1 _y=x1(y22,_o);u1 _z=x1(_l,_r);u1 _A=x1(y5,_s);u1 _B=x1(_i,_v);u1 _C=a1(_q,_v);u1 _D=a1(not1(y22),not1(_x));u1 _E=x1(y21,_y);u1 _F=x1(_w,_y);u1 _G=x1(_v,_z);u1 _H=x1(y19,_A);u1 _I=x1(_d,_A);u1 _J=x1(_y,_B);u1 _K=x1(y2,_C);u1 _L=x1(y23,_D);u1 _M=x1(_h,_D);u1 _N=x1(_E,_H);u1 _O=x1(m1,_H);u1 _P=x1(_B,_H);u1 _Q=x1(m2,_H);u1 _R=x1(y20,_K);u1 _S=a1(_c,not1(_L));u1 _T=x1(_t,_L);u1 _U=x1(m4,_O);u1 _V=x1(m2,_O);u1 _W=x1(_g,_Q);u1 _X=x1(y24,_S);u1 _Y=x1(_K,_U);u1 _Z=x1(y23,_X);u1 _aa=x1(_M,_X);u1 _ab=x1(_L,_Y);u1 _ac=x1(_h,_Z);u1 _ad=x1(_i,_Z);u1 _ae=x1(_G,_Z);u1 _af=x1(_J,_aa);u1 _ag=x1(_Q,_aa);u1 _ah=x1(_a,_ac);u1 _ai=x1(_y,_ac);u1 _aj=x1(y0,_ad);u1 _ak=x1(_s,_ad);u1 _al=x1(_l,_ad);u1 _am=a1(not1(y7),not1(_ah));u1 _an=x1(m2,_ai);u1 _ao=x1(m0,_ai);u1 _ap=x1(_p,_aj);u1 _aq=x1(_F,_aj);u1 _ar=x1(y8,_am);u1 _as=x1(_af,_am);u1 _at=x1(y11,_an);u1 _av=a1(not1(y18),not1(_ap));u1 _aw=x1(_ao,_ar);u1 _ax=x1(y19,_av);u1 _ay=x1(y21,_av);u1 _az=x1(y5,_aw);u1 _aA=x1(_A,_aw);u1 _aB=a1(_N,not1(_ax));u1 _aC=x1(_ae,_ax);u1 _aD=x1(_y,_ay);u1 _aE=x1(_ar,_ay);u1 _aF=a1(not1(_A),_az);u1 _aG=x1(_R,_aB);u1 _aH=x1(_H,_aD);u1 _aI=x1(_v,_aD);u1 _aJ=x1(y1,_aD);u1 _aK=x1(_n,_aD);u1 _aL=x1(_ac,_aE);u1 _aM=x1(_ag,_aE);u1 _aN=x1(y6,_aF);u1 _aO=x1(_O,_aI);u1 _aP=x1(_T,_aI);u1 _aQ=x1(_ab,_aJ);u1 _aR=x1(_aG,_aJ);u1 _aS=x1(_P,_aL);u1 _aT=x1(_V,_aL);u1 _aU=x1(m0,_aO);u1 _aV=x1(m2,_aO);u1 _aW=x1(_e,_aO);u1 _aX=x1(_aN,_aR);u1 _aY=x1(y15,_aU);u1 _aZ=x1(m4,_aU);u1 _ba=x1(y8,_aV);u1 _bb=x1(y5,_aX);u1 _bc=x1(_al,_aX);u1 _bd=a1(not1(_aq),_aY);u1 _be=a1(not1(_ar),_ba);u1 _bf=x1(_k,_bd);u1 _bg=x1(y9,_be);u1 _bh=x1(_aG,_bf);u1 _bi=x1(_aQ,_bf);u1 _bj=x1(_I,_bf);u1 _bk=x1(y8,_bg);u1 _bl=x1(_as,_bg);u1 _bm=x1(_aN,_bk);u1 _bn=x1(_aP,_bk);u1 _bo=x1(_W,_bk);u1 _bp=x1(_A,_bk);u1 _bq=x1(_bf,_bl);u1 _br=x1(_ak,_bm);u1 _bs=x1(_aC,_bm);u1 _bt=x1(_bh,_bo);u1 _bv=x1(_aR,_bp);u1 _bw=x1(m4,_br);u1 _bx=a1(_at,_bs);u1 _by=x1(_m,_bx);u1 _bz=x1(_i,_by);u1 _bA=x1(_aM,_by);u1 _bB=x1(_bv,_by);u1 _bC=x1(_aT,_by);u1 _bD=x1(_bc,_by);u1 _bE=x1(_aK,_bz);u1 _bF=x1(_bj,_bz);u1 _bG=x1(_bb,_bz);return pack32_u1(not1(_aw),_bn,not1(_bD),_aW,not1(_bC),not1(_bB),m0,_d,not1(_bF),_f,_e,_aA,not1(_bt),_ah,_aV,_bA,_br,_an,not1(_aS),_bq,_bw,_aU,not1(_bE),not1(_aZ),_ap,_aH,not1(_bi),m2,_E,m1,not1(_bG),m4);}
#endif
_AI u1 step18_ok(u32 w18){u32 _cd=add32(h941_da_o_at(S2C_oi),add32(select32(S2C_ot,0x80u,0u),select32(S2C_dt,0x08000400u,0u)));u32 dl=select32(H939_CUR_IS_B,sub32(_cd,0x00200000u),_cd);u32 el17=add32(V86_S18_E17,dl),er17=add32(V86_S18_E17P,dl),al17=add32(V86_S18_A17,dl);u32 e18b=add32(add32(V86_S18_E18_BASE,sub32(S1_c(el17),H939_S1_EL17_0)),sub32(ch32_c(el17,V86_S18_E16,H939_EL15),H939_CH_EL17_0));u32 k18=sub32(add32(S0_c(al17),maj32_c(al17,V86_S18_A16,H939_AL15)),H939_AL14);u32 e18=add32(e18b,w18),a18=add32(add32(e18b,k18),w18);u32 dch19=sub32(ch32_c(e18,er17,V86_S18_E16P),ch32_c(e18,el17,V86_S18_E16));u32 dt1_19=add32(V86_S18_DE15,dch19);if(add32(V86_S18_DA15,dt1_19)!=V86_S18_DE19_TGT){return 0;}u32 a18p=add32(a18,V86_S18_DA18);u32 dt2_19=add32(sub32(S0_c(a18p),S0_c(a18)),sub32(maj32_c(a18p,al17,V86_S18_A16P),maj32_c(a18,al17,V86_S18_A16)));if(add32(dt1_19,dt2_19)!=V86_S18_DA19_TGT){return 0;}return 1;}LOCAL_NOINLINE u1 test_verified_good_pair(u32 a0,u32 a1,u32 a2,u32 a3,u8 cv_tag){if(CNT_G1>=V86_CAP_G1){STAT_INC(cap_aborts);return 1u;}CNT_G1=add32(CNT_G1,1u);STAT_INC(g1_hits);cv_slot_t cvs;READ_CV_SLOT_LOCAL(cv_tag,cvs);cv_b0_t cvb;READ_CV_B0_LOCAL(cv_tag,cvb);u32 w15_orig=add32(W15_BASE,add32(BATCH_BASE_CVI,(u32)cv_tag));u256_t b0_hi_orig=u256_mk4(B0_PREF15.b0_hi_base.w0,B0_PREF15.b0_hi_base.w1,B0_PREF15.b0_hi_base.w2,pk2(B0_PREF15.w14,w15_orig));u32 cv0=cvs.cv0,cv1=cvs.cv1,cv2=cvs.cv2,cv3=cvb.cv3;u32 cv4=cvs.cv4,cv5=cvs.cv5,cv6=cvb.cv6,cv7=cvb.cv7;u32 e0=sub32(sub32(add32(a0,cv3),S0_c(cv0)),maj32_c(cv0,cv1,cv2));u32 e1=sub32(sub32(add32(a1,cv2),S0_c(a0)),maj32_c(a0,cv0,cv1));u32 e2=sub32(sub32(add32(a2,cv1),S0_c(a1)),maj32_c(a1,a0,cv0));u32 e3=sub32(sub32(add32(a3,cv0),S0_c(a2)),maj32_c(a2,a1,a0));u32 e4=sub32(sub32(add32(V86_CORE_A4,a0),S0_c(a3)),maj32_c(a3,a2,a1));u32 e5=sub32(sub32(add32(V86_CORE_A5,a1),S0_c(V86_CORE_A4)),maj32_c(V86_CORE_A4,a3,a2));u32 e6=sub32(sub32(add32(V86_CORE_A6,a2),S0_c(V86_CORE_A5)),maj32_c(V86_CORE_A5,V86_CORE_A4,a3));u32 e7=sub32(sub32(add32(V86_CORE_A7,a3),S0_c(V86_CORE_A6)),maj32_c(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));u32 m0=sub32(sub32(sub32(sub32(sub32(e0,cv3),cv7),S1_c(cv4)),ch32_c(cv4,cv5,cv6)),0x428a2f98u);u32 m1=sub32(sub32(sub32(sub32(sub32(e1,cv2),cv6),S1_c(e0)),ch32_c(e0,cv4,cv5)),0x71374491u);u32 m2=sub32(sub32(sub32(sub32(sub32(e2,cv1),cv5),S1_c(e1)),ch32_c(e1,e0,cv4)),0xb5c0fbcfu);u32 m3=sub32(sub32(sub32(sub32(sub32(e3,cv0),cv4),S1_c(e2)),ch32_c(e2,e1,e0)),0xe9b5dba5u);u32 m4=sub32(sub32(sub32(sub32(sub32(e4,a0),e0),S1_c(e3)),ch32_c(e3,e2,e1)),0x3956c25bu);u32 m5=sub32(sub32(sub32(sub32(sub32(e5,a1),e1),S1_c(e4)),ch32_c(e4,e3,e2)),0x59f111f1u);u32 m6=sub32(sub32(sub32(sub32(sub32(e6,a2),e2),S1_c(e5)),ch32_c(e5,e4,e3)),0x923f82a4u);u32 m7=sub32(sub32(sub32(sub32(sub32(e7,a3),e3),S1_c(e6)),ch32_c(e6,e5,e4)),0xab1c5ed5u);u32 m8=sub32(sub32(sub32(sub32(sub32(V86_CORE_E8,V86_CORE_A4),e4),S1_c(e7)),ch32_c(e7,e6,e5)),0xd807aa98u);u32 m9=sub32(sub32(sub32(sub32(sub32(V86_CORE_E9,V86_CORE_A5),e5),S1_c(V86_CORE_E8)),ch32_c(V86_CORE_E8,e7,e6)),0x12835b01u);u32 m10=sub32(sub32(sub32(sub32(sub32(V86_CORE_E10,V86_CORE_A6),e6),S1_c(V86_CORE_E9)),ch32_c(V86_CORE_E9,V86_CORE_E8,e7)),0x243185beu);u32 m11=sub32(sub32(sub32(sub32(sub32(V86_CORE_E11,V86_CORE_A7),e7),S1_c(V86_CORE_E10)),ch32_c(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);u256_t cvw=u256_mk4(pk2(cv0,cv1),pk2(cv2,cv3),pk2(cv4,cv5),pk2(cv6,cv7));u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));u256_t mx8=u256_mk4(pk2(m8,m9),pk2(m10,m11),pk2(V86_CORE_W12,V86_CORE_W13),pk2(V86_CORE_W14,V86_CORE_W15));u256_t my8=u256_mk4(pk2(add32(m8,V86_DM8),add32(m9,V86_DM9)),pk2(add32(m10,V86_DM10),add32(m11,V86_DM11)),pk2(add32(V86_CORE_W12,V86_DM12),V86_CORE_W13),pk2(V86_CORE_W14,V86_CORE_W15));u256_t dx=compress39_reg(cvw,m07,mx8);u256_t dy=compress39_reg(cvw,m07,my8);mark_cv_done(cv_tag);S2C_CUR_DONE=1u;if(!u256_nz(u256_xor(dx,dy))){OUTBUF_0=B0_PREF15.b0_lo;OUTBUF_1=b0_hi_orig;OUTBUF_2=m07;OUTBUF_3=mx8;OUTBUF_4=B0_PREF15.b0_lo;OUTBUF_5=b0_hi_orig;OUTBUF_6=m07;OUTBUF_7=my8;STOP_IS_FOUND=1u;return 1u;}return 0u;}LOCAL_NOINLINE_COLD u8 stage3_test_w11_post(u32 a3_lo,u32 a3_m,u32 a3_hi,u32 e7_lo,u32 e7_m,u32 e7_hi,u32 e6_lo,u32 e6_m,u32 e6_hi,u1 b31,u1 g31,u1 e31,u32 a2){u32 a3=o32(o32(o32(a3_lo,a3_m),a3_hi),select32(b31,0x80000000u,0u)),e7=o32(o32(o32(e7_lo,e7_m),e7_hi),select32(g31,0x80000000u,0u)),e6=o32(o32(o32(e6_lo,e6_m),e6_hi),select32(e31,0x80000000u,0u));u32 y=S3_y,a0s=S2C_a0s,a1=S2C_a1;u8 cv_tag=S2C_cv_tag;if(CNT_F10_HIT>=V86_CAP_F10_HIT){STAT_INC(cap_aborts);return 1u;}CNT_F10_HIT=add32(CNT_F10_HIT,1u);STAT_INC(f10_hits);if(H939_CUR_IS_B){if(S3_stream_id&1){STAT_INC(pb_even_f10);}else{STAT_INC(pb_odd_f10);}}u32 e4=sub32(sub32(add32(a0s,V86_CORE_A4),S0_c(a3)),maj32_c(a3,a2,a1));u32 e5=sub32(sub32(add32(a1,V86_CORE_A5),S0_c(V86_CORE_A4)),maj32_c(V86_CORE_A4,a3,a2));u32 w8=sub32(sub32(sub32(sub32(sub32(V86_CORE_E8,V86_CORE_A4),e4),S1_c(e7)),ch32_c(e7,e6,e5)),0xd807aa98u);if(!f8_ok(w8)){return 0u;}if(CNT_S18_CHK>=V86_CAP_S18_CHK){STAT_INC(cap_aborts);return 1u;}CNT_S18_CHK=add32(CNT_S18_CHK,1u);STAT_INC(s17_hits);if(H939_CUR_IS_B){if(S3_stream_id&1){STAT_INC(pb_even_s17);}else{STAT_INC(pb_odd_s17);}}cv_slot_t cvs;READ_CV_SLOT_LOCAL(cv_tag,cvs);u32 e0s=add32(a0s,cvs.ce0);u32 e1=sub32(sub32(add32(cvs.cv2,a1),S0_c(a0s)),maj32_c(a0s,cvs.cv0,cvs.cv1));u32 e2=sub32(sub32(add32(a2,cvs.cv1),S0_c(a1)),maj32_c(a1,a0s,cvs.cv0));u32 c3=sub32(sub32(sub32(sub32(sub32(sub32(0u,S0_c(a2)),maj32_c(a2,a1,a0s)),cvs.cv4),S1_c(e2)),ch32_c(e2,e1,e0s)),0xe9b5dba5u);u32 w18=sub32(add32(add32(C18_BASE,y),s0_c(add32(a3,c3))),a3);if(!step18_ok(w18)){return 0u;}STAT_INC(s18_ok_hits);if(test_verified_good_pair(a0s,a1,a2,a3,cv_tag)){return 1u;}return 2u;}_AI u16 pack16_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15){return(u16)(((u16)b0<<0)|((u16)b1<<1)|((u16)b2<<2)|((u16)b3<<3)|((u16)b4<<4)|((u16)b5<<5)|((u16)b6<<6)|((u16)b7<<7)|((u16)b8<<8)|((u16)b9<<9)|((u16)b10<<10)|((u16)b11<<11)|((u16)b12<<12)|((u16)b13<<13)|((u16)b14<<14)|((u16)b15<<15));}
#define _HX(V,I) ((u1)(((V)>>(I))&1))
#define _BI(I) u1 b##I=_HX(x,I);
#define _A0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,cy);cy=a1(_q##I,cy);
#define _A1(I) u1 _q##I=_HX(x,I),b##I=not1(x1(_q##I,cy));cy=o1(_q##I,cy);
#define _S0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,br);br=o1(_q##I,br);
#define _S1(I) u1 _q##I=_HX(x,I),b##I=not1(x1(_q##I,br));br=a1(_q##I,br);
_AI u32 add32_p22(u32 x){_BI(0)_BI(1)_BI(2)_BI(3)_BI(4)_BI(5)_BI(6)_BI(7)_BI(8)_BI(9)_BI(10)_BI(11)_BI(12)_BI(13)_BI(14)_BI(15)_BI(16)_BI(17)_BI(18)_BI(19)_BI(20)_BI(21)u1 _t22=_HX(x,22),b22=not1(_t22),cy=_t22;_A0(23)_A0(24)_A0(25)_A0(26)_A0(27)_A0(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);return pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}_AI u32 add32_p21(u32 x){_BI(0)_BI(1)_BI(2)_BI(3)_BI(4)_BI(5)_BI(6)_BI(7)_BI(8)_BI(9)_BI(10)_BI(11)_BI(12)_BI(13)_BI(14)_BI(15)_BI(16)_BI(17)_BI(18)_BI(19)_BI(20)u1 _t21=_HX(x,21),b21=not1(_t21),cy=_t21;_A0(22)_A0(23)_A0(24)_A0(25)_A0(26)_A0(27)_A0(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);return pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}_AI u32 sub32_ca3(u32 x){u1 b0=not1(_HX(x,0));u1 b1=not1(_HX(x,1));u1 b2=not1(_HX(x,2));u1 b3=not1(_HX(x,3));u1 _t4=_HX(x,4),b4=_t4,br=_t4;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)_S0(15)_S0(16)_S1(17)_S1(18)_S1(19)_S1(20)_S1(21)_S0(22)_S0(23)_S0(24)_S0(25)_S1(26)_S1(27)_S0(28)_S0(29)_S1(30)u1 b31=not1(x1(_HX(x,31),br));return pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}_AI u32 add32_e7b(u32 x){u1 _t0=_HX(x,0),b0=not1(_t0),cy=_t0;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)_A1(15)_A1(16)_A0(17)_A1(18)_A0(19)_A0(20)_A0(21)_A0(22)_A1(23)_A0(24)_A0(25)_A1(26)_A0(27)_A1(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);return pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}_AI u16 sub16_ca3(u16 x){u1 b0=not1(_HX(x,0));u1 b1=not1(_HX(x,1));u1 b2=not1(_HX(x,2));u1 b3=not1(_HX(x,3));u1 _t4=_HX(x,4),b4=_t4,br=_t4;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)u1 b15=x1(_HX(x,15),br);return pack16_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15);}_AI u16 add16_e7b(u16 x){u1 _t0=_HX(x,0),b0=not1(_t0),cy=_t0;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)u1 b15=not1(x1(_HX(x,15),cy));return pack16_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15);}_AI u32 sub32_ckp(u32 x){u1 _t0=_HX(x,0),b0=_t0,br=_t0;_S0(1)_S1(2)_S0(3)_S1(4)_S0(5)_S0(6)_S0(7)_S1(8)_S1(9)_S0(10)_S0(11)_S1(12)_S0(13)_S1(14)_S1(15)_S0(16)_S1(17)_S1(18)_S1(19)_S0(20)_S0(21)_S0(22)_S1(23)_S1(24)_S0(25)_S1(26)_S0(27)_S0(28)_S0(29)_S1(30)u1 b31=not1(x1(_HX(x,31),br));return pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}typedef struct{u32 err,a3,e7,e6;}s3_eval_t;typedef struct{u32 cc,co;}c6cc32_t;typedef struct{u16 cc,co;}c6cc16_t;
#define _K3(I) _HX(a3,I)
#define _K7(I) _HX(e7,I)
#define _MA(I) a1(_K3(I),_HX(y,I))
#define _MO(I) o1(_K3(I),_HX(y,I))
_AI u32 d11_mj32(u32 a3,u32 y){return pack32_u1(_MA(0),_MO(1),_MO(2),_MA(3),_MA(4),_MA(5),_MO(6),_MO(7),_MA(8),_MO(9),_MO(10),_MA(11),_MO(12),_MO(13),_MO(14),_MO(15),_MA(16),_MA(17),_MA(18),_MO(19),_MA(20),_MA(21),_MA(22),_MO(23),_MO(24),_MO(25),_MA(26),_MA(27),_MO(28),_MA(29),_MO(30),_MA(31));}_AI u16 d11_mj16(u16 a3,u16 y){return pack16_u1(_MA(0),_MO(1),_MO(2),_MA(3),_MA(4),_MA(5),_MO(6),_MO(7),_MA(8),_MO(9),_MO(10),_MA(11),_MO(12),_MO(13),_MO(14),_MO(15));}_AI u32 d11_ch32(u32 x,u32 y){return pack32_u1(_HX(x,0),_HX(x,1),_HX(y,2),_HX(x,3),_HX(y,4),_HX(y,5),_HX(x,6),_HX(x,7),_HX(y,8),_HX(y,9),_HX(y,10),_HX(y,11),_HX(y,12),_HX(y,13),_HX(y,14),_HX(x,15),_HX(x,16),_HX(y,17),_HX(x,18),_HX(x,19),_HX(y,20),_HX(y,21),_HX(x,22),_HX(y,23),_HX(y,24),_HX(x,25),_HX(y,26),_HX(x,27),_HX(y,28),_HX(y,29),_HX(y,30),_HX(x,31));}_AI u16 d11_ch16(u16 x,u16 y){return pack16_u1(_HX(x,0),_HX(x,1),_HX(y,2),_HX(x,3),_HX(y,4),_HX(y,5),_HX(x,6),_HX(x,7),_HX(y,8),_HX(y,9),_HX(y,10),_HX(y,11),_HX(y,12),_HX(y,13),_HX(y,14),_HX(x,15));}
#define _QC(n,v) u1 q##n=(v);
#define _QN not1
#define _E0(I) u1 _a##I=_HX(a,I),e##I=x1(_a##I,cy);cy=a1(_a##I,cy);
#define _E1(I) u1 _a##I=_HX(a,I),e##I=not1(x1(_a##I,cy));cy=o1(_a##I,cy);
#define _EA4(a,b,c,d) _EA(a)_EA(b)_EA(c)_EA(d)
#define _EA(I) u1 _a##I=_HX(a,I),_c##I=_HX(c,I),_q##I=x1(_a##I,cy),e##I=x1(_q##I,_c##I);cy=x1(cy,a1(_q##I,x1(_c##I,cy)));
_AI u32 d11_e6_co32(u32 a,u32 c){u1 e0=_HX(a,0);u1 _a1=_HX(a,1),e1=not1(_a1),cy=_a1;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA4(12,13,14,15)_EA4(16,17,18,19)_EA(20)_EA(21)_EA(22)_E1(23)_EA(24)_EA(25)_EA(26)_E0(27)_E0(28)_E0(29)_E0(30)u1 e31=not1(x1(_HX(a,31),cy));return pack32_u1(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15,e16,e17,e18,e19,e20,e21,e22,e23,e24,e25,e26,e27,e28,e29,e30,e31);}_AI u16 d11_e6_co16(u16 a,u16 c){u1 e0=_HX(a,0);u1 _a1=_HX(a,1),e1=not1(_a1),cy=_a1;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA4(12,13,14,15)return pack16_u1(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15);}
#define _MF4(a,b,c,d) _MFC(a)_MFC(b)_MFC(c)_MFC(d)
#define _MFC(I) {u1 _m=_HX(mj,I),_c=_HX(ch,I),_p=x1(not1(_m),_c);d##I=x1(not1(x1(_p,br)),_HX(fib,I));br=x1(_c,a1(_p,x1(_c,br)));}
#define _MFL(I,D) u1 D=x1(x1(x1(_HX(mj,I),_HX(ch,I)),br),_HX(fib,I));
_AI u32 d11_mcf32(u32 mj,u32 ch,u32 fib){u1 _m0=_HX(mj,0),_c0=_HX(ch,0),br=a1(not1(_m0),_c0),d0=x1(x1(_m0,_c0),_HX(fib,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27,d28,d29,d30;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MF4(13,14,15,16)_MF4(17,18,19,20)_MF4(21,22,23,24)_MF4(25,26,27,28)_MFC(29)_MFC(30)_MFL(31,d31)return pack32_u1(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27,d28,d29,d30,d31);}_AI u16 d11_mcf16(u16 mj,u16 ch,u16 fib){u1 _m0=_HX(mj,0),_c0=_HX(ch,0),br=a1(not1(_m0),_c0),d0=x1(x1(_m0,_c0),_HX(fib,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MFC(13)_MFC(14)_MFL(15,d15)return pack16_u1(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15);}_AI u32 sub22_ca3(u32 x){u1 b0=not1(_HX(x,0));u1 b1=not1(_HX(x,1));u1 b2=not1(_HX(x,2));u1 b3=not1(_HX(x,3));u1 _t4=_HX(x,4),b4=_t4,br=_t4;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)_S0(15)_S0(16)_S1(17)_S1(18)_S1(19)_S1(20)_S1(21)return pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,0,0,0,0,0,0,0,0,0,0);}_AI u32 add22_e7b(u32 x){u1 _t0=_HX(x,0),b0=not1(_t0),cy=_t0;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)_A1(15)_A1(16)_A0(17)_A1(18)_A0(19)_A0(20)_A0(21)return pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,0,0,0,0,0,0,0,0,0,0);}_AI u32 d11_e6_co22(u32 a,u32 c){u1 e0=_HX(a,0);u1 _a1=_HX(a,1),e1=not1(_a1),cy=_a1;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA4(12,13,14,15)_EA4(16,17,18,19)_EA(20)_EA(21)return pack32_u1(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15,e16,e17,e18,e19,e20,e21,0,0,0,0,0,0,0,0,0,0);}_AI u32 d11_mcf22(u32 mj,u32 ch,u32 fib){u1 _m0=_HX(mj,0),_c0=_HX(ch,0),br=a1(not1(_m0),_c0),d0=x1(x1(_m0,_c0),_HX(fib,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MF4(13,14,15,16)_MF4(17,18,19,20)_MFC(21)return pack32_u1(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,0,0,0,0,0,0,0,0,0,0);}
#define _C6A _QC(1,x1(_K3(5),_K3(3)))_QC(2,o1(_QN(_K3(5)),_QN(_K3(3))))_QC(3,x1(_K3(15),_K3(14)))_QC(9,x1(_K3(2),_K7(2)))_QC(10,x1(q9,_K7(1)))_QC(11,a1(_QN(_K3(2)),_K7(2)))_QC(12,a1(_QN(q9),_K7(1)))_QC(13,o1(q11,q12))_QC(14,x1(_K3(3),_K7(3)))_QC(15,x1(q14,q13))_QC(16,a1(_K3(3),_K7(3)))_QC(17,a1(q14,q13))_QC(18,o1(q16,q17))_QC(19,x1(_K3(3),q18))_QC(20,a1(_K3(3),q18))_QC(21,x1(q1,q20))_QC(22,a1(_QN(q1),q20))_QC(23,x1(q2,q22))_QC(24,o1(q2,q22))_QC(25,x1(_K3(8),_K7(9)))_QC(26,x1(q25,_K3(8)))_QC(27,a1(_QN(_K3(8)),_K7(9)))_QC(28,a1(_QN(q25),_K3(8)))_QC(29,o1(q27,q28))_QC(30,x1(_K3(10),_K7(10)))_QC(31,x1(q30,q29))_QC(32,a1(_QN(_K3(10)),_K7(10)))_QC(33,a1(_QN(q30),q29))_QC(34,o1(q32,q33))_QC(35,x1(_K3(11),q34))_QC(36,a1(_QN(_K3(11)),q34))_QC(37,x1(_K3(12),q36))_QC(38,a1(_QN(_K3(12)),q36))_QC(39,x1(_K3(13),_K7(13)))_QC(40,x1(q39,q38))_QC(41,a1(_QN(_K3(13)),_K7(13)))_QC(42,a1(_QN(q39),q38))_QC(43,o1(q41,q42))_QC(44,x1(_K3(14),q43))_QC(45,a1(_K3(14),q43))_QC(46,x1(q3,_K7(15)))_QC(47,x1(q46,q45))
#define _C6B _QC(4,a1(_QN(_K3(15)),_QN(_K3(14))))_QC(5,x1(_K3(16),q4))_QC(6,o1(_QN(_K3(16)),q4))_QC(7,x1(_K3(20),_K3(18)))_QC(8,o1(_QN(_K3(20)),_QN(_K3(18))))_QC(48,a1(q3,_K7(15)))_QC(49,a1(q46,q45))_QC(50,o1(q48,q49))_QC(51,x1(q5,_K7(16)))_QC(52,x1(q51,q50))_QC(53,a1(q5,_K7(16)))_QC(54,a1(q51,q50))_QC(55,o1(q53,q54))_QC(56,x1(q6,q55))_QC(57,a1(q6,q55))_QC(58,x1(_K3(18),_K7(18)))_QC(59,x1(q58,q57))_QC(60,a1(_K3(18),_K7(18)))_QC(61,a1(q58,q57))_QC(62,o1(q60,q61))_QC(63,x1(_K3(18),q62))_QC(64,o1(_K3(18),q62))_QC(65,x1(q7,q64))_QC(66,a1(_QN(q7),q64))_QC(67,x1(q8,_K7(21)))_QC(68,x1(q67,q66))
#define _C6C _QC(69,a1(_QN(q8),_K7(21)))_QC(70,a1(_QN(q67),q66))_QC(71,o1(q69,q70))_QC(72,x1(q8,_K7(22)))_QC(73,x1(q72,q71))_QC(74,a1(q8,_K7(22)))_QC(75,a1(q72,q71))_QC(76,o1(q74,q75))_QC(77,x1(_K3(24),q76))_QC(78,a1(_K3(24),q76))_QC(79,x1(_K3(24),q78))_QC(80,o1(_QN(_K3(24)),q78))_QC(81,x1(_K3(26),q80))_QC(82,a1(_QN(_K3(26)),q80))_QC(83,x1(_K7(27),q82))_QC(84,a1(_K7(27),q82))_QC(85,x1(_K7(28),q84))_QC(86,a1(_K7(28),q84))_QC(87,x1(_K7(29),q86))_QC(88,a1(_K7(29),q86))
_AI c6cc32_t d11_c6cc32(u32 a3,u32 e7){_C6A _C6B _C6C return(c6cc32_t){pack32_u1(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,q47,q52,q56,q59,_QN(q63),_QN(q65),_QN(q68),q73,_QN(q76),q77,q79,_QN(q81),q83,q85,q87,q88,_QN(_K7(31))),pack32_u1(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),q3,q5,q6,_K3(18),_K3(18),_QN(q7),_QN(q8),q8,1,_K3(24),_QN(_K3(24)),_QN(_K3(26)),0,0,0,0,1)};}_AI c6cc32_t d11_c6cc22(u32 a3,u32 e7){_C6A _C6B return(c6cc32_t){pack32_u1(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,q47,q52,q56,q59,_QN(q63),_QN(q65),_QN(q68),0,0,0,0,0,0,0,0,0,0),pack32_u1(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),q3,q5,q6,_K3(18),_K3(18),_QN(q7),_QN(q8),0,0,0,0,0,0,0,0,0,0)};}_AI c6cc16_t d11_c6cc16(u16 a3,u16 e7){_C6A return(c6cc16_t){pack16_u1(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,q47),pack16_u1(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),q3)};}_AI u32 s3_eval_w11_lo22(u32 w11,u32 kpr,u32 a2,u32 fib){u32 a3=sub22_ca3(w11),e7=add22_e7b(a3);c6cc32_t r=d11_c6cc22(a3,e7);u32 e6=d11_e6_co22(a2,r.co);return o32(x32(r.cc,kpr),d11_mcf22(d11_mj32(a3,a2),d11_ch32(e7,e6),fib));}
#undef _QN
_AI u16 s3_eval_w11_lo16(u16 w11,u16 kpr,u16 a2,u16 fib){u16 a3=sub16_ca3(w11),e7=add16_e7b(a3);c6cc16_t r=d11_c6cc16(a3,e7);u16 e6=d11_e6_co16(a2,r.co);return o16(x16(r.cc,kpr),d11_mcf16(d11_mj16(a3,a2),d11_ch16(e7,e6),fib));}_AI s3_eval_t s3_eval_w11(u32 w11,u32 kpr,u32 a2,u32 fib){u32 a3=sub32_ca3(w11),e7=add32_e7b(a3);c6cc32_t r=d11_c6cc32(a3,e7);u32 e6=d11_e6_co32(a2,r.co);u32 err=o32(x32(r.cc,kpr),d11_mcf32(d11_mj32(a3,a2),d11_ch32(e7,e6),fib));return(s3_eval_t){err,a3,e7,e6};}
#define _S3_RK(ST22_V,W19_V,KPR_V) do{u8 r_k=0x0fu;u32 w_k=(W19_V);while((u1)(r_k&1)){_ERC_S3MASK(return 1u);STAT_INC(s3_mask_evals);s3_r30_t _r30=s3_chk_22_30((ST22_V),w_k,(KPR_V),a2,fib);if(!_r30.bad){u8 r_31=3u;u1 f_31=0u;while((u1)(r_31&1)){u32 w11=o32(w_k,select32(f_31,0x80000000u,0u));_ERC_S3MASK(return 1u);STAT_INC(s3_mask_evals);s3_r31_t _r31=s3_chk_31(w11,(KPR_V),a2,fib,_r30.br,_r30.cy,_r30.cy6,_r30.brm);if(!_r31.bad){if(not1(x1(_r31.e31,_r31.g31))){u32 _a3m=pack32_u1(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,(ST22_V).b16,(ST22_V).b17,(ST22_V).b18,(ST22_V).b19,(ST22_V).b20,(ST22_V).b21,0,0,0,0,0,0,0,0,0,0);u32 _e7m=pack32_u1(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,(ST22_V).g16,(ST22_V).g17,(ST22_V).g18,(ST22_V).g19,(ST22_V).g20,(ST22_V).g21,0,0,0,0,0,0,0,0,0,0);u32 _e6m=pack32_u1(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,(ST22_V).e16,(ST22_V).e17,(ST22_V).e18,(ST22_V).e19,(ST22_V).e20,(ST22_V).e21,0,0,0,0,0,0,0,0,0,0);u8 rc=stage3_test_w11_post((ST22_V).a3_lo,_a3m,_r30.ev.a3,(ST22_V).e7_lo,_e7m,_r30.ev.e7,(ST22_V).e6_lo,_e6m,_r30.ev.e6,_r31.b31,_r31.g31,_r31.e31,a2);if(rc!=0u){H939_CUR_IS_B=0u;return(u1)(rc&1);}}}f_31=not1(f_31);r_31>>=1;}}w_k=add32_p22(w_k);r_k>>=1;}H939_CUR_IS_B=0u;}while(0)

#define _HX(V,I) ((u1)(((V)>>(I))&1))
#define _BI(I) u1 b##I=_HX(x,I);
#define _A0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,cy);cy=a1(_q##I,cy);
#define _A1(I) u1 _q##I=_HX(x,I),b##I=not1(x1(_q##I,cy));cy=o1(_q##I,cy);
#define _S0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,br);br=o1(_q##I,br);
#define _S1(I) u1 _q##I=_HX(x,I),b##I=not1(x1(_q##I,br));br=a1(_q##I,br);
#define _K3(I) _HX(a3,I)
#define _K7(I) _HX(e7,I)
#define _MA(I) a1(_K3(I),_HX(y,I))
#define _MO(I) o1(_K3(I),_HX(y,I))
#define _QC(n,v) u1 q##n=(v);
#define _QN not1
#define _E0(I) u1 _a##I=_HX(a,I),e##I=x1(_a##I,cy);cy=a1(_a##I,cy);
#define _E1(I) u1 _a##I=_HX(a,I),e##I=not1(x1(_a##I,cy));cy=o1(_a##I,cy);
#define _EA4(a,b,c,d) _EA(a)_EA(b)_EA(c)_EA(d)
#define _EA(I) u1 _a##I=_HX(a,I),_c##I=_HX(c,I),_q##I=x1(_a##I,cy),e##I=x1(_q##I,_c##I);cy=x1(cy,a1(_q##I,x1(_c##I,cy)));
#define _MF4(a,b,c,d) _MFC(a)_MFC(b)_MFC(c)_MFC(d)
#define _MFC(I) {u1 _m=_HX(mj,I),_c=_HX(ch,I),_p=x1(not1(_m),_c);d##I=x1(not1(x1(_p,br)),_HX(fib,I));br=x1(_c,a1(_p,x1(_c,br)));}
#define _MFL(I,D) u1 D=x1(x1(x1(_HX(mj,I),_HX(ch,I)),br),_HX(fib,I));
#define _C6A _QC(1,x1(_K3(5),_K3(3)))_QC(2,o1(_QN(_K3(5)),_QN(_K3(3))))_QC(3,x1(_K3(15),_K3(14)))_QC(9,x1(_K3(2),_K7(2)))_QC(10,x1(q9,_K7(1)))_QC(11,a1(_QN(_K3(2)),_K7(2)))_QC(12,a1(_QN(q9),_K7(1)))_QC(13,o1(q11,q12))_QC(14,x1(_K3(3),_K7(3)))_QC(15,x1(q14,q13))_QC(16,a1(_K3(3),_K7(3)))_QC(17,a1(q14,q13))_QC(18,o1(q16,q17))_QC(19,x1(_K3(3),q18))_QC(20,a1(_K3(3),q18))_QC(21,x1(q1,q20))_QC(22,a1(_QN(q1),q20))_QC(23,x1(q2,q22))_QC(24,o1(q2,q22))_QC(25,x1(_K3(8),_K7(9)))_QC(26,x1(q25,_K3(8)))_QC(27,a1(_QN(_K3(8)),_K7(9)))_QC(28,a1(_QN(q25),_K3(8)))_QC(29,o1(q27,q28))_QC(30,x1(_K3(10),_K7(10)))_QC(31,x1(q30,q29))_QC(32,a1(_QN(_K3(10)),_K7(10)))_QC(33,a1(_QN(q30),q29))_QC(34,o1(q32,q33))_QC(35,x1(_K3(11),q34))_QC(36,a1(_QN(_K3(11)),q34))_QC(37,x1(_K3(12),q36))_QC(38,a1(_QN(_K3(12)),q36))_QC(39,x1(_K3(13),_K7(13)))_QC(40,x1(q39,q38))_QC(41,a1(_QN(_K3(13)),_K7(13)))_QC(42,a1(_QN(q39),q38))_QC(43,o1(q41,q42))_QC(44,x1(_K3(14),q43))_QC(45,a1(_K3(14),q43))_QC(46,x1(q3,_K7(15)))_QC(47,x1(q46,q45))
#define _C6B _QC(4,a1(_QN(_K3(15)),_QN(_K3(14))))_QC(5,x1(_K3(16),q4))_QC(6,o1(_QN(_K3(16)),q4))_QC(7,x1(_K3(20),_K3(18)))_QC(8,o1(_QN(_K3(20)),_QN(_K3(18))))_QC(48,a1(q3,_K7(15)))_QC(49,a1(q46,q45))_QC(50,o1(q48,q49))_QC(51,x1(q5,_K7(16)))_QC(52,x1(q51,q50))_QC(53,a1(q5,_K7(16)))_QC(54,a1(q51,q50))_QC(55,o1(q53,q54))_QC(56,x1(q6,q55))_QC(57,a1(q6,q55))_QC(58,x1(_K3(18),_K7(18)))_QC(59,x1(q58,q57))_QC(60,a1(_K3(18),_K7(18)))_QC(61,a1(q58,q57))_QC(62,o1(q60,q61))_QC(63,x1(_K3(18),q62))_QC(64,o1(_K3(18),q62))_QC(65,x1(q7,q64))_QC(66,a1(_QN(q7),q64))_QC(67,x1(q8,_K7(21)))_QC(68,x1(q67,q66))
#define _C6C _QC(69,a1(_QN(q8),_K7(21)))_QC(70,a1(_QN(q67),q66))_QC(71,o1(q69,q70))_QC(72,x1(q8,_K7(22)))_QC(73,x1(q72,q71))_QC(74,a1(q8,_K7(22)))_QC(75,a1(q72,q71))_QC(76,o1(q74,q75))_QC(77,x1(_K3(24),q76))_QC(78,a1(_K3(24),q76))_QC(79,x1(_K3(24),q78))_QC(80,o1(_QN(_K3(24)),q78))_QC(81,x1(_K3(26),q80))_QC(82,a1(_QN(_K3(26)),q80))_QC(83,x1(_K7(27),q82))_QC(84,a1(_K7(27),q82))_QC(85,x1(_K7(28),q84))_QC(86,a1(_K7(28),q84))_QC(87,x1(_K7(29),q86))_QC(88,a1(_K7(29),q86))
#define _Z17 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
typedef struct{u1 br_s,cy_a,cy_e,br_m,a3_p,c6_c,err;}S15t; typedef struct{u1 br_s,cy_a,cy_e,br_m,q50,q4,err;}S16t; typedef struct{u1 br_s,cy_a,cy_e,br_m,a3_18,q62,err;}S19t; typedef struct{u1 br_s,cy_a,cy_e,br_m,q8,q66,err;}S21t; _AI S15t s3i15(u32 x,u32 kpr,u32 y,u32 fib){ u32 a3;u1 bs;{u1 b0=not1(_HX(x,0)),b1=not1(_HX(x,1)),b2=not1(_HX(x,2)),b3=not1(_HX(x,3));u1 _t4=_HX(x,4),b4=_t4,br=_t4;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)bs=br;a3=pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,_Z17);} u32 e7;u1 ca;{u32 x=a3;u1 _t0=_HX(x,0),b0=not1(_t0),cy=_t0;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)ca=cy;e7=pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,_Z17);} _QC(1,x1(_K3(5),_K3(3)))_QC(2,o1(_QN(_K3(5)),_QN(_K3(3))))_QC(9,x1(_K3(2),_K7(2)))_QC(10,x1(q9,_K7(1)))_QC(11,a1(_QN(_K3(2)),_K7(2)))_QC(12,a1(_QN(q9),_K7(1)))_QC(13,o1(q11,q12))_QC(14,x1(_K3(3),_K7(3)))_QC(15,x1(q14,q13))_QC(16,a1(_K3(3),_K7(3)))_QC(17,a1(q14,q13))_QC(18,o1(q16,q17))_QC(19,x1(_K3(3),q18))_QC(20,a1(_K3(3),q18))_QC(21,x1(q1,q20))_QC(22,a1(_QN(q1),q20))_QC(23,x1(q2,q22))_QC(24,o1(q2,q22))_QC(25,x1(_K3(8),_K7(9)))_QC(26,x1(q25,_K3(8)))_QC(27,a1(_QN(_K3(8)),_K7(9)))_QC(28,a1(_QN(q25),_K3(8)))_QC(29,o1(q27,q28))_QC(30,x1(_K3(10),_K7(10)))_QC(31,x1(q30,q29))_QC(32,a1(_QN(_K3(10)),_K7(10)))_QC(33,a1(_QN(q30),q29))_QC(34,o1(q32,q33))_QC(35,x1(_K3(11),q34))_QC(36,a1(_QN(_K3(11)),q34))_QC(37,x1(_K3(12),q36))_QC(38,a1(_QN(_K3(12)),q36))_QC(39,x1(_K3(13),_K7(13)))_QC(40,x1(q39,q38))_QC(41,a1(_QN(_K3(13)),_K7(13)))_QC(42,a1(_QN(q39),q38))_QC(43,o1(q41,q42))_QC(44,x1(_K3(14),q43))_QC(45,a1(_K3(14),q43)) u32 cc15=pack32_u1(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,_Z17); u32 co15=pack32_u1(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),_Z17); u32 e6_w;u1 ce;{u32 a=y,c=co15;u1 e0=_HX(a,0),_a1=_HX(a,1),e1=not1(_a1),cy=_a1;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA(12)_EA(13)_EA(14)ce=cy;e6_w=pack32_u1(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,_Z17);} u32 mj=pack32_u1(_MA(0),_MO(1),_MO(2),_MA(3),_MA(4),_MA(5),_MO(6),_MO(7),_MA(8),_MO(9),_MO(10),_MA(11),_MO(12),_MO(13),_MO(14),_Z17); u32 ch;{u32 x=e7,y=e6_w;ch=pack32_u1(_HX(x,0),_HX(x,1),_HX(y,2),_HX(x,3),_HX(y,4),_HX(y,5),_HX(x,6),_HX(x,7),_HX(y,8),_HX(y,9),_HX(y,10),_HX(y,11),_HX(y,12),_HX(y,13),_HX(y,14),_Z17);} u32 mcf;u1 bm;{u1 _m0=_HX(mj,0),_c0=_HX(ch,0),br=a1(not1(_m0),_c0),d0=x1(x1(_m0,_c0),_HX(fib,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MFC(13)_MFC(14)bm=br;mcf=pack32_u1(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,_Z17);} return(S15t){bs,ca,ce,bm,_K3(14),q45,(u1)nz16_u1(a16(o16(x16((u16)cc15,(u16)kpr),(u16)mcf),0x7fffu))}; } _AI S16t s3b15(S15t s,u1 w15,u1 k15,u1 y15,u1 f15){ u1 a3_15=x1(w15,s.br_s),bs=o1(w15,s.br_s),e7_15=not1(x1(a3_15,s.cy_a)),ca=o1(a3_15,s.cy_a); u1 q3=x1(a3_15,s.a3_p),q4=a1(not1(a3_15),not1(s.a3_p)),q46=x1(q3,e7_15),cc15=x1(q46,s.c6_c),q50=o1(a1(q3,e7_15),a1(q46,s.c6_c)); u1 _q15=x1(y15,s.cy_e),e6_15=x1(_q15,q3);(void)e6_15;u1 ce=x1(s.cy_e,a1(_q15,x1(q3,s.cy_e))); u1 mj15=o1(a3_15,y15),_p=x1(not1(mj15),e7_15),d15=x1(not1(x1(_p,s.br_m)),f15),bm=x1(e7_15,a1(_p,x1(e7_15,s.br_m))); return(S16t){bs,ca,ce,bm,q50,q4,o1(x1(cc15,k15),d15)}; } _AI S19t s3b16(S16t s,u32 w,u32 kpr,u32 y,u32 fib){ u1 br=s.br_s,cy=s.cy_a,ce=s.cy_e,bm=s.br_m,a16,a17,a18,e16,e17,e18,q; q=_HX(w,16);a16=x1(q,br);br=o1(q,br);q=_HX(w,17);a17=not1(x1(q,br));br=a1(q,br);q=_HX(w,18);a18=not1(x1(q,br));br=a1(q,br); e16=not1(x1(a16,cy));cy=o1(a16,cy);e17=x1(a17,cy);(void)e17;cy=a1(a17,cy);e18=not1(x1(a18,cy));cy=o1(a18,cy); u1 q5=x1(a16,s.q4),q6=o1(not1(a16),s.q4),q51=x1(q5,e16),cc16=x1(q51,s.q50),q55=o1(a1(q5,e16),a1(q51,s.q50)); u1 cc17=x1(q6,q55),q57=a1(q6,q55),q58=x1(a18,e18),cc18=x1(q58,q57),q62=o1(a1(a18,e18),a1(q58,q57)); u1 e6_17; q=x1(_HX(y,16),ce);ce=x1(ce,a1(q,x1(q5,ce))); q=x1(_HX(y,17),ce);e6_17=x1(q,q6);ce=x1(ce,a1(q,x1(q6,ce))); q=x1(_HX(y,18),ce);ce=x1(ce,a1(q,x1(a18,ce))); u1 mj16=a1(a16,_HX(y,16)),d16,d17,d18; {u1 _p=x1(not1(mj16),e16);d16=x1(not1(x1(_p,bm)),_HX(fib,16));bm=x1(e16,a1(_p,x1(e16,bm)));} u1 mj17=a1(a17,_HX(y,17));{u1 _p=x1(not1(mj17),e6_17);d17=x1(not1(x1(_p,bm)),_HX(fib,17));bm=x1(e6_17,a1(_p,x1(e6_17,bm)));} u1 mj18=a1(a18,_HX(y,18));{u1 _p=x1(not1(mj18),e18);d18=x1(not1(x1(_p,bm)),_HX(fib,18));bm=x1(e18,a1(_p,x1(e18,bm)));} return(S19t){br,cy,ce,bm,a18,q62,o1(o1(o1(x1(cc16,_HX(kpr,16)),d16),o1(x1(cc17,_HX(kpr,17)),d17)),o1(x1(cc18,_HX(kpr,18)),d18))}; } _AI S21t s3b19(S19t s,u32 w,u32 kpr,u32 y,u32 fib){ u1 br=s.br_s,cy=s.cy_a,ce=s.cy_e,bm=s.br_m,a19,a20,e19,e20,q; q=_HX(w,19);a19=not1(x1(q,br));br=a1(q,br);q=_HX(w,20);a20=not1(x1(q,br));br=a1(q,br); e19=x1(a19,cy);cy=a1(a19,cy);e20=x1(a20,cy);(void)e20;cy=a1(a20,cy); u1 q63=x1(s.a3_18,s.q62),q64=o1(s.a3_18,s.q62),q7=x1(a20,s.a3_18),q8=o1(not1(a20),not1(s.a3_18)); u1 cc19=not1(q63),q65=x1(q7,q64),cc20=not1(q65),q66=a1(not1(q7),q64); u1 c20=not1(q7),e6_20; q=x1(_HX(y,19),ce);ce=x1(ce,a1(q,x1(s.a3_18,ce))); q=x1(_HX(y,20),ce);e6_20=x1(q,c20);ce=x1(ce,a1(q,x1(c20,ce))); u1 mj19=o1(a19,_HX(y,19)),d19,d20; {u1 _p=x1(not1(mj19),e19);d19=x1(not1(x1(_p,bm)),_HX(fib,19));bm=x1(e19,a1(_p,x1(e19,bm)));} u1 mj20=a1(a20,_HX(y,20));{u1 _p=x1(not1(mj20),e6_20);d20=x1(not1(x1(_p,bm)),_HX(fib,20));bm=x1(e6_20,a1(_p,x1(e6_20,bm)));} return(S21t){br,cy,ce,bm,q8,q66,o1(o1(x1(cc19,_HX(kpr,19)),d19),o1(x1(cc20,_HX(kpr,20)),d20))}; } _AI u1 s3b21(S21t s,u1 w21,u1 k21,u1 y21,u1 f21){ u1 a21=not1(x1(w21,s.br_s)),e21=x1(a21,s.cy_a),q67=x1(s.q8,e21),cc21=not1(x1(q67,s.q66)); u1 c21=not1(s.q8),q=x1(y21,s.cy_e),e6_21=x1(q,c21),mj21=a1(a21,y21); u1 _p=x1(not1(mj21),e6_21),d21=x1(not1(x1(_p,s.br_m)),f21); return o1(x1(cc21,k21),d21); } 
typedef struct { u32 a3_lo, e7_lo, e6_lo; u1 br_ca3, cy_e7, q4, q50, cy_e6, br_mcf; } s3_st16_t;
typedef struct { u32 a3_lo, e7_lo, e6_lo; u1 b16,b17,b18,g16,g17,g18,e16,e17,e18, br_ca3, cy_e7, a3_18, q63, q64, cy_e6, br_mcf; } s3_st19_t;
typedef struct { u32 a3_lo, e7_lo, e6_lo; u1 b16,b17,b18,b19,b20,b21,g16,g17,g18,g19,g20,g21,e16,e17,e18,e19,e20,e21, br_ca3, cy_e7, q7, q8, q66, q67, cy_e6, br_mcf; } s3_st22_t;
typedef struct { u16 err16; s3_st16_t st; } s3_lo16_r_t;
typedef struct { u1 bad; s3_st19_t st; } s3_r19_t;
typedef struct { u1 bad1920, bad21; s3_st22_t st; } s3_r22_t;
typedef struct { u1 bad, br, cy, cy6, brm; s3_eval_t ev; } s3_r30_t;
typedef struct { u1 bad, b31, g31, e31; } s3_r31_t;
_AI s3_lo16_r_t s3_eval_lo16_st(u16 w11, u16 kpr, u16 a2, u16 fib) {
  u1 b0=not1(_HX(w11,0)),b1=not1(_HX(w11,1)),b2=not1(_HX(w11,2)),b3=not1(_HX(w11,3)),_t4=_HX(w11,4),b4=_t4,br=_t4;
  u32 x=w11;
  _S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)_S0(15)
  u1 br_ca3=br;
  u16 a3=pack16_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15);
  u16 e7; u1 cy_e7;
  { u16 x=a3; u1 _t0=_HX(x,0),b0=not1(_t0),cy=_t0;
    _A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)_A1(15)
    cy_e7=cy; e7=pack16_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15); }
  #define _QN not1
  _C6A
  u1 q4=a1(_QN(_K3(15)),_QN(_K3(14))),q48=a1(q3,_K7(15)),q49=a1(q46,q45),q50=o1(q48,q49);
  u16 cc16=pack16_u1(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,q47);
  u16 co16=pack16_u1(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),q3);
  #undef _QN
  u16 e6_w; u1 cy_e6;
  { u16 a=a2, c=co16; u1 e0=_HX(a,0); u1 _a1=_HX(a,1),e1=not1(_a1),cy=_a1;
    _EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA4(12,13,14,15)
    cy_e6=cy; e6_w=pack16_u1(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15); }
  u16 mj=d11_mj16(a3,a2), ch=d11_ch16(e7,e6_w);
  u1 _m0=_HX(mj,0),_c0=_HX(ch,0),brm=a1(not1(_m0),_c0),d0=x1(x1(_m0,_c0),_HX(fib,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15;
  { u1 br=brm; _MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MFC(13)_MFC(14)_MFC(15) brm=br; }
  u16 mcf=pack16_u1(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15);
  u16 err16=o16(x16(cc16,kpr),mcf);
  s3_st16_t st={ (u32)a3, (u32)e7, (u32)e6_w, br_ca3, cy_e7, q4, q50, cy_e6, brm };
  return (s3_lo16_r_t){ err16, st };
}
_AI s3_r19_t s3_chk_16_18(s3_st16_t L, u32 w11, u32 kpr, u32 a2, u32 fib) {
  u1 br=L.br_ca3, b16, b17, b18;
  { u32 x=w11; u1 _s16=_HX(x,16);b16=x1(_s16,br);br=o1(_s16,br);u1 _s17=_HX(x,17);b17=not1(x1(_s17,br));br=a1(_s17,br);u1 _s18=_HX(x,18);b18=not1(x1(_s18,br));br=a1(_s18,br); }
  u1 br_ca3=br;
  u1 cy=L.cy_e7, g16, g17, g18;
  { u1 _g16=b16; g16=not1(x1(_g16,cy)); cy=o1(_g16,cy); u1 _g17=b17; g17=x1(_g17,cy); cy=a1(_g17,cy); u1 _g18=b18; g18=not1(x1(_g18,cy)); cy=o1(_g18,cy); }
  u1 cy_e7=cy;
  u1 q5=x1(b16,L.q4),q6=o1(not1(b16),L.q4);
  u1 q51=x1(q5,g16),q52=x1(q51,L.q50),q53=a1(q5,g16),q54=a1(q51,L.q50),q55=o1(q53,q54);
  u1 q56=x1(q6,q55),q57=a1(q6,q55);
  u1 q58=x1(b18,g18),q59=x1(q58,q57),q60=a1(b18,g18),q61=a1(q58,q57),q62=o1(q60,q61);
  u1 q63=x1(b18,q62),q64=o1(b18,q62);
  u1 cy6=L.cy_e6, e16, e17, e18;
  { u1 _a= _HX(a2,16),_c=q5,_q=x1(_a,cy6);e16=x1(_q,_c);cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  { u1 _a= _HX(a2,17),_c=q6,_q=x1(_a,cy6);e17=x1(_q,_c);(void)e17;cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  { u1 _a= _HX(a2,18),_c=b18,_q=x1(_a,cy6);e18=x1(_q,_c);cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  u1 brm=L.br_mcf, d16, d17, d18;
  { u1 _m=a1(b16,_HX(a2,16)),_c=g16,_p=x1(not1(_m),_c);d16=x1(not1(x1(_p,brm)),_HX(fib,16));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=a1(b17,_HX(a2,17)),_c=e17,_p=x1(not1(_m),_c);d17=x1(not1(x1(_p,brm)),_HX(fib,17));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=a1(b18,_HX(a2,18)),_c=g18,_p=x1(not1(_m),_c);d18=x1(not1(x1(_p,brm)),_HX(fib,18));brm=x1(_c,a1(_p,x1(_c,brm))); }
  u1 bad=o1(o1(o1(x1(q52,_HX(kpr,16)),d16),o1(x1(q56,_HX(kpr,17)),d17)),o1(x1(q59,_HX(kpr,18)),d18));
  s3_st19_t st={ L.a3_lo, L.e7_lo, L.e6_lo, b16,b17,b18,g16,g17,g18,e16,e17,e18, br_ca3, cy_e7, b18, q63, q64, cy6, brm };
  return (s3_r19_t){ bad, st };
}
_AI s3_r22_t s3_chk_19_21(s3_st19_t L, u32 w11, u32 kpr, u32 a2, u32 fib) {
  u1 br=L.br_ca3, b19, b20, b21;
  { u32 x=w11;
    u1 _s19=_HX(x,19);b19=not1(x1(_s19,br));br=a1(_s19,br);
    u1 _s20=_HX(x,20);b20=not1(x1(_s20,br));br=a1(_s20,br);
    u1 _s21=_HX(x,21);b21=not1(x1(_s21,br));br=a1(_s21,br); }
  u1 cy=L.cy_e7, g19, g20, g21;
  { g19=x1(b19,cy);cy=a1(b19,cy); g20=x1(b20,cy);cy=a1(b20,cy); g21=x1(b21,cy);cy=a1(b21,cy); }
  u1 q7=x1(b20,L.a3_18),q8=o1(not1(b20),not1(L.a3_18));
  u1 q65=x1(q7,L.q64),q66=a1(not1(q7),L.q64),q67=x1(q8,g21),q68=x1(q67,q66);
  u1 cy6=L.cy_e6, e19, e20, e21;
  { u1 _a=_HX(a2,19),_c=L.a3_18,_q=x1(_a,cy6);e19=x1(_q,_c);cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  { u1 _a=_HX(a2,20),_c=not1(q7),_q=x1(_a,cy6);e20=x1(_q,_c);(void)e20;cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  { u1 _a=_HX(a2,21),_c=not1(q8),_q=x1(_a,cy6);e21=x1(_q,_c);cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  u1 brm=L.br_mcf, d19, d20, d21;
  { u1 _m=o1(b19,_HX(a2,19)),_c=g19,_p=x1(not1(_m),_c);d19=x1(not1(x1(_p,brm)),_HX(fib,19));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=a1(b20,_HX(a2,20)),_c=e20,_p=x1(not1(_m),_c);d20=x1(not1(x1(_p,brm)),_HX(fib,20));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=a1(b21,_HX(a2,21)),_c=e21,_p=x1(not1(_m),_c);d21=x1(not1(x1(_p,brm)),_HX(fib,21));brm=x1(_c,a1(_p,x1(_c,brm))); }
  u1 bad1920=o1(o1(x1(not1(L.q63),_HX(kpr,19)),d19),o1(x1(not1(q65),_HX(kpr,20)),d20));
  u1 bad21=o1(x1(not1(q68),_HX(kpr,21)),d21);
  s3_st22_t st={ L.a3_lo, L.e7_lo, L.e6_lo, L.b16,L.b17,L.b18,b19,b20,b21, L.g16,L.g17,L.g18,g19,g20,g21, L.e16,L.e17,L.e18,e19,e20,e21, br, cy, q7, q8, q66, q67, cy6, brm };
  return (s3_r22_t){ bad1920, bad21, st };
}
_AI s3_r30_t s3_chk_22_30(s3_st22_t L, u32 w11, u32 kpr, u32 a2, u32 fib) {
  u32 x=w11; u1 br=L.br_ca3;
  _S0(22)_S0(23)_S0(24)_S0(25)_S1(26)_S1(27)_S0(28)_S0(29)_S1(30)
  u1 cy=L.cy_e7; u1 g22,g23,g24,g25,g26,g27,g28,g29,g30;
  { u1 _g22=b22;g22=x1(_g22,cy);cy=a1(_g22,cy); u1 _g23=b23;g23=not1(x1(_g23,cy));cy=o1(_g23,cy);
    u1 _g24=b24;g24=x1(_g24,cy);cy=a1(_g24,cy); u1 _g25=b25;g25=x1(_g25,cy);cy=a1(_g25,cy);
    u1 _g26=b26;g26=not1(x1(_g26,cy));cy=o1(_g26,cy); u1 _g27=b27;g27=x1(_g27,cy);cy=a1(_g27,cy);
    u1 _g28=b28;g28=not1(x1(_g28,cy));cy=o1(_g28,cy); u1 _g29=b29;g29=x1(_g29,cy);cy=a1(_g29,cy);
    u1 _g30=b30;g30=x1(_g30,cy);cy=a1(_g30,cy); }
  u1 q69=a1(not1(L.q8),L.g21),q70=a1(not1(L.q67),L.q66),q71=o1(q69,q70);
  u1 q72=x1(L.q8,g22),q73=x1(q72,q71),q74=a1(L.q8,g22),q75=a1(q72,q71),q76=o1(q74,q75);
  u1 q77=x1(b24,q76),q78=a1(b24,q76),q79=x1(b24,q78),q80=o1(not1(b24),q78);
  u1 q81=x1(b26,q80),q82=a1(not1(b26),q80),q83=x1(g27,q82),q84=a1(g27,q82);
  u1 q85=x1(g28,q84),q86=a1(g28,q84),q87=x1(g29,q86),q88=a1(g29,q86);
  u1 cy6=L.cy_e6, e22,e23,e24,e25,e26,e27,e28,e29,e30;
  { u1 _a=_HX(a2,22),_c=L.q8,_q=x1(_a,cy6);e22=x1(_q,_c);cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  { u1 _a=_HX(a2,23);e23=not1(x1(_a,cy6));cy6=o1(_a,cy6); }
  { u1 _a=_HX(a2,24),_c=b24,_q=x1(_a,cy6);e24=x1(_q,_c);cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  { u1 _a=_HX(a2,25),_c=not1(b24),_q=x1(_a,cy6);e25=x1(_q,_c);cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  { u1 _a=_HX(a2,26),_c=not1(b26),_q=x1(_a,cy6);e26=x1(_q,_c);cy6=x1(cy6,a1(_q,x1(_c,cy6))); }
  { u1 _a=_HX(a2,27);e27=x1(_a,cy6);cy6=a1(_a,cy6); u1 _a28=_HX(a2,28);e28=x1(_a28,cy6);cy6=a1(_a28,cy6);
    u1 _a29=_HX(a2,29);e29=x1(_a29,cy6);cy6=a1(_a29,cy6); u1 _a30=_HX(a2,30);e30=x1(_a30,cy6);cy6=a1(_a30,cy6); }
  u1 brm=L.br_mcf, d22,d23,d24,d25,d26,d27,d28,d29,d30;
  { u1 _m=a1(b22,_HX(a2,22)),_c=g22,_p=x1(not1(_m),_c);d22=x1(not1(x1(_p,brm)),_HX(fib,22));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=o1(b23,_HX(a2,23)),_c=e23,_p=x1(not1(_m),_c);d23=x1(not1(x1(_p,brm)),_HX(fib,23));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=o1(b24,_HX(a2,24)),_c=e24,_p=x1(not1(_m),_c);d24=x1(not1(x1(_p,brm)),_HX(fib,24));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=o1(b25,_HX(a2,25)),_c=g25,_p=x1(not1(_m),_c);d25=x1(not1(x1(_p,brm)),_HX(fib,25));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=a1(b26,_HX(a2,26)),_c=e26,_p=x1(not1(_m),_c);d26=x1(not1(x1(_p,brm)),_HX(fib,26));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=a1(b27,_HX(a2,27)),_c=g27,_p=x1(not1(_m),_c);d27=x1(not1(x1(_p,brm)),_HX(fib,27));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=o1(b28,_HX(a2,28)),_c=e28,_p=x1(not1(_m),_c);d28=x1(not1(x1(_p,brm)),_HX(fib,28));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=a1(b29,_HX(a2,29)),_c=e29,_p=x1(not1(_m),_c);d29=x1(not1(x1(_p,brm)),_HX(fib,29));brm=x1(_c,a1(_p,x1(_c,brm))); }
  { u1 _m=o1(b30,_HX(a2,30)),_c=e30,_p=x1(not1(_m),_c);d30=x1(not1(x1(_p,brm)),_HX(fib,30));brm=x1(_c,a1(_p,x1(_c,brm))); }
  u1 bad=o1(o1(o1(o1(x1(q73,_HX(kpr,22)),d22),o1(x1(not1(q76),_HX(kpr,23)),d23)),
               o1(o1(x1(q77,_HX(kpr,24)),d24),o1(x1(q79,_HX(kpr,25)),d25))),
            o1(o1(o1(x1(not1(q81),_HX(kpr,26)),d26),o1(x1(q83,_HX(kpr,27)),d27)),
               o1(o1(x1(q85,_HX(kpr,28)),d28),o1(o1(x1(q87,_HX(kpr,29)),d29),o1(x1(q88,_HX(kpr,30)),d30)))));
  s3_eval_t ev={ (u32)bad, pack32_u1(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,b22,b23,b24,b25,b26,b27,b28,b29,b30,0), pack32_u1(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,g22,g23,g24,g25,g26,g27,g28,g29,g30,0), pack32_u1(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,e22,e23,e24,e25,e26,e27,e28,e29,e30,0) };
  return (s3_r30_t){ bad, br, cy, cy6, brm, ev };
}
_AI s3_r31_t s3_chk_31(u32 w11, u32 kpr, u32 a2, u32 fib, u1 br, u1 cy, u1 cy6, u1 brm) {
  u1 b31=not1(x1(_HX(w11,31),br)), g31=x1(b31,cy), e31=not1(x1(_HX(a2,31),cy6));
  u1 d31=x1(x1(x1(a1(b31,_HX(a2,31)),g31),brm),_HX(fib,31));
  return (s3_r31_t){ o1(x1(not1(g31),_HX(kpr,31)),d31), b31, g31, e31 };
}
LOCAL_NOINLINE u1 stage3_check_y(void){STAT_INC(s3_kp_calls);u32 y=S3_y,kp=S3_kp,cw2=S2C_cw2,fib=S2C_fib;u8 sid=S3_stream_id;u1 doA=S3_doA,doB=S3_doB;u32 a2=sub32(y,cw2),kpr=sub32_ckp(kp),kprB=add32_p21(kpr);u8 _sk=0xffu;u8 _a20=b8((u1)(a2&1)),_a21=b8((u1)((a2>>1)&1)),_a22=b8((u1)((a2>>2)&1)),_a23=b8((u1)((a2>>3)&1));u8 _f0=b8((u1)(fib&1)),_f1=b8((u1)((fib>>1)&1)),_f2=b8((u1)((fib>>2)&1)),_f3=b8((u1)((fib>>3)&1));u8 _m43_0=a8(_a20,0x55u),bad=x8(x8(0xaau,_m43_0),_f0);u8 _m43_1=o8(_a21,0x33u),_t5_1=0xccu;bad=o8(bad,x8(x8(_t5_1,_m43_1),_f1));u8 _cfb=x8(0x66u,a8(_t5_1,x8(0x66u,n8(_m43_1))));u8 _e6_2=x8(x8(0xf0u,_a22),_a21),_m43_2=o8(_a22,0x0fu),_t5_2=x8(_e6_2,_cfb);bad=o8(bad,x8(x8(_t5_2,_m43_2),_f2));u8 _cfb3=x8(_e6_2,a8(_t5_2,x8(_e6_2,n8(_m43_2))));bad=o8(bad,x8(x8(x8(0x1fu,_cfb3),_a23),_f3));u1 is_odd=(u1)(sid&1);u1 is_7xx=(u1)((sid>>1)&1);u1 is_26x=(u1)((sid>>2)&1);u8 surv4_mask=select8((u1)((sid>>4)&1),0x88u,select8((u1)((sid>>3)&1),0x11u,0x66u));u8 surv4=a8(a8(_sk,n8(bad)),surv4_mask);if(!nz8_u1(surv4)){return 0;}u32 lo_a=o32(0x4080u,o32(select32(is_26x,0,0x0010u),select32(is_7xx,0,0x0100u)));u32 hi_base=select32(is_odd,0x15e40000u,0x15c40000u);while(nz8_u1(surv4)){_ERC_S3LANE(return 1);STAT_INC(s3_lane_trips);u8 ln02=ctz8_u1(surv4);surv4=a8(surv4,sub8(surv4,1));u8 ck_rem=select8(is_7xx,3,1);u1 f_ck=0;while((u1)(ck_rem&1)){u32 w_l0=o32(o32(lo_a,select32(f_ck,0x0400u,0)),(u32)ln02);_ERC_S3MASK_LO(return 1);STAT_INC(s3_mask_lo_evals);if(!nz16_u1(a16(s3_eval_w11_lo16((u16)w_l0,(u16)kpr,(u16)a2,(u16)fib),0x7fffu))){u8 lm_rem=3;u1 f_15=0;while((u1)(lm_rem&1)){u32 w_lo=o32(w_l0,select32(f_15,0x8000u,0));_ERC_S3MASK_LO(return 1);STAT_INC(s3_mask_lo_evals);s3_lo16_r_t _l16=s3_eval_lo16_st((u16)w_lo,(u16)kpr,(u16)a2,(u16)fib);if(!nz16_u1(_l16.err16)){u8 r_bs=3;u1 f_bs=0;while((u1)(r_bs&1)){u32 w_bs=o32(o32(w_lo,hi_base),select32(f_bs,0x00010000u,0));_ERC_S3MASK(return 1);STAT_INC(s3_mask_evals);s3_r19_t _r19=s3_chk_16_18(_l16.st,w_bs,kpr,a2,fib);if(!_r19.bad){u8 r_19=3;u1 f_19=0;while((u1)(r_19&1)){u32 w_19=o32(w_bs,select32(f_19,0x00080000u,0));_ERC_S3MASK(return 1);STAT_INC(s3_mask_evals);s3_r22_t _r22=s3_chk_19_21(_r19.st,w_19,kpr,a2,fib);if(!_r22.bad1920){if(a1(doA,not1(S2C_CUR_DONE))){if(!_r22.bad21){H939_CUR_IS_B=0;S3_stream_id=sid;_S3_RK(_r22.st,w_19,kpr);}}if(a1(doB,not1(S2C_CUR_DONE))){_ERC_S3MASK(return 1);STAT_INC(s3_mask_evals);u32 w19B=x32(w_19,0x00200000u);s3_r22_t _r22B=s3_chk_19_21(_r19.st,w19B,kprB,a2,fib);if(!_r22B.bad21){H939_CUR_IS_B=1;S3_stream_id=(u8)(sid^1);_S3_RK(_r22B.st,w19B,kprB);}}}f_19=not1(f_19);r_19>>=1;}}f_bs=not1(f_bs);r_bs>>=1;}}f_15=not1(f_15);lm_rem>>=1;}}f_ck=not1(f_ck);ck_rem>>=1;}}return 0;}
#define _D10F(I,S) {u1 _a=(u1)((a>>(I))&1),_b=(u1)((b>>(I))&1),_q=x1(_a,c);S=x1(_q,_b);c=x1(c,a1(_q,x1(_b,c)));}
_AI u16 d10_add11(u16 a,u16 b){u1 s0=x1((u1)(a&1),(u1)(b&1)),c=a1((u1)(a&1),(u1)(b&1)),s1,s2,s3,s4,s5,s6,s7,s8,s9;_D10F(1,s1)_D10F(2,s2)_D10F(3,s3)_D10F(4,s4)_D10F(5,s5)_D10F(6,s6){u1 _b=(u1)((b>>7)&1);s7=x1(_b,c);c=a1(_b,c);}_D10F(8,s8)_D10F(9,s9)u1 s10=x1(x1((u1)((a>>10)&1),(u1)((b>>10)&1)),c);return pack16_u1(s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,0,0,0,0,0);}_AI u16 d10_add11c(u16 a,u16 b){u1 s0=x1((u1)(a&1),(u1)(b&1)),c=a1((u1)(a&1),(u1)(b&1)),s1,s2,s3,s4,s5,s6,s7,s8,s9,s10;_D10F(1,s1)_D10F(2,s2)_D10F(3,s3)_D10F(4,s4)_D10F(5,s5)_D10F(6,s6)_D10F(7,s7)_D10F(8,s8)_D10F(9,s9)_D10F(10,s10)return pack16_u1(s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,c,0,0,0,0);}_AI u32 scalar_reconstruct_y_v86(u16 a2_lo,u32 R_full,u1 u14,u32 C_w2){u16 u_lo=d10_add11(a2_lo,(u16)(C_w2&0x7ffu));u32 R=a32(R_full,0x3fffffu);u16 zf=d10_add11c(u_lo,(u16)(R&0x7ffu));u16 z_lo=a16(zf,0x7ffu);u1 c11=(u1)((zf>>11)&1);u1 u0=(u1)(u_lo&1),u1b=(u1)((u_lo>>1)&1),u2=(u1)((u_lo>>2)&1),u3=(u1)((u_lo>>3)&1);u1 u4=(u1)((u_lo>>4)&1),u5=(u1)((u_lo>>5)&1),u6=(u1)((u_lo>>6)&1),u7=(u1)((u_lo>>7)&1);u1 u8v=(u1)((u_lo>>8)&1),u9=(u1)((u_lo>>9)&1),u10=(u1)((u_lo>>10)&1);u1 z0=(u1)(z_lo&1),z1=(u1)((z_lo>>1)&1),z2=(u1)((z_lo>>2)&1),z3=(u1)((z_lo>>3)&1);u1 z4=(u1)((z_lo>>4)&1),z5=(u1)((z_lo>>5)&1),z6=(u1)((z_lo>>6)&1),z7=(u1)((z_lo>>7)&1);u1 z8=(u1)((z_lo>>8)&1),z9=(u1)((z_lo>>9)&1),z10=(u1)((z_lo>>10)&1);u1 u18=x1(x1(u3,u7),z0),u19=x1(x1(u4,u8v),z1),u20=x1(x1(u5,u9),z2),u21=x1(x1(u10,u6),z3);u1 u25=x1(x1(u10,z7),u14);u1 r18=(u1)((R>>18)&1),r19=(u1)((R>>19)&1),r20=(u1)((R>>20)&1),r21=(u1)((R>>21)&1);u1 c18=x1(x1(x1(u18,u21),x1(u4,u25)),r18);u1 p18=x1(r18,u18),c19=o1(a1(r18,u18),a1(p18,c18));u1 p19=x1(r19,u19),z19=x1(p19,c19),c20=o1(a1(r19,u19),a1(p19,c19));u1 p20=x1(r20,u20),z20=x1(p20,c20),c21=o1(a1(r20,u20),a1(p20,c20));u1 p21=x1(r21,u21),z21=x1(p21,c21);u1 u15=x1(x1(x1(u7,z4),x1(u5,z8)),z19);u1 u16v=x1(x1(x1(u8v,z5),x1(u6,z9)),z20);u1 u17=x1(x1(x1(u9,z6),x1(u7,z10)),z21);u1 r14=(u1)((R>>14)&1),r15=(u1)((R>>15)&1),r16=(u1)((R>>16)&1),r17=(u1)((R>>17)&1);u1 p14=x1(r14,u14),c14=x1(x1(x1(u0,u21),u17),p14);u1 c15=o1(a1(r14,u14),a1(p14,c14));u1 p15=x1(r15,u15),z15=x1(p15,c15),c16=o1(a1(r15,u15),a1(p15,c15));u1 p16=x1(r16,u16v),z16=x1(p16,c16),c17=o1(a1(r16,u16v),a1(p16,c16));u1 z17=x1(x1(r17,u17),c17);u1 u22=x1(x1(u1b,u18),z15),u23=x1(x1(u2,u19),z16),u24=x1(x1(u3,u20),z17);u1 u11=x1(x1(u22,u7),z4),u12=x1(x1(u23,u8v),z5),u13=x1(x1(u24,u9),z6);u1 r11=(u1)((R>>11)&1),r12=(u1)((R>>12)&1),r13=(u1)((R>>13)&1);u1 p11=x1(r11,u11),z11=x1(p11,c11),c12=o1(a1(r11,u11),a1(p11,c11));u1 p12=x1(r12,u12),z12=x1(p12,c12),c13=o1(a1(r12,u12),a1(p12,c12));u1 z13=x1(x1(r13,u13),c13);u1 u26=x1(x1(u22,u5),z19),u27=x1(x1(u23,u6),z20),u28=x1(x1(u24,u7),z21);u1 u29=x1(x1(u18,u14),z11),u30=x1(x1(u15,u19),z12),u31=x1(x1(u16v,u20),z13);return pack32_u1(u0,u1b,u2,u3,u4,u5,u6,u7,u8v,u9,u10,u11,u12,u13,u14,u15,u16v,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31);}
#define u32_t u32
#define u16_t u16
#define u8_t u8
#define u32_x x32
#define u32_a a32
#define u32_o o32
#define u32_n n32
#define u32_b b32
#define select32_v select32
#define u16_x x16
#define u16_a a16
#define u16_o o16
#define u16_n n16
#define u16_b b16
#define select16_v select16
#define u8_x x8
#define u8_a a8
#define u8_o o8
#define u8_n n8
#define u8_b b8
#define select8_v select8
#define select24_v select24
#define select48_v select48
#define U48_B0(V) ((u8)((V).lo))
#define U48_B1(V) ((u8)((V).lo>>8u))
#define U48_B2(V) ((u8)((V).lo>>16u))
#define U48_B3(V) ((u8)((V).lo>>24u))
#define U48_B4(V) ((u8)((V).hi))
#define U48_B5(V) ((u8)((V).hi>>8u))
#define U24_B0(V) ((u8)((V).lo))
#define U24_B1(V) ((u8)((V).lo>>8u))
#define U24_B2(V) ((u8)((V).hi))
#define U32_B0(V) ((u8)(V))
#define U32_B1(V) ((u8)((V)>>8u))
#define U32_B2(V) ((u8)((V)>>16u))
#define U32_B3(V) ((u8)((V)>>24u))
#define U16_B0(V) ((u8)(V))
#define U16_B1(V) ((u8)((V)>>8u))
#define U8_B0(V) ((u8)(V))
_AI u24_t u24_join12(u24_t a,u24_t b){return(u24_t){(u16)((a.lo&0x0fffu)|((b.lo&0x000fu)<<12)),(u8)((b.lo>>4)&0xffu)};}_AI u16 u24_hi12(u24_t v){return(u16)((v.lo>>12)|((u16)v.hi<<4));}_AI u16 u16_join6(u16 a,u16 b){return(u16)((a&0x003fu)|((b&0x003fu)<<6));}_AI u8 u16_hi6(u16 v){return(u8)((v>>6)&0x3fu);}_AI u24_t select24(u1 s,u24_t a,u24_t b){return(u24_t){select16(s,a.lo,b.lo),select8(s,a.hi,b.hi)};}_AI u48_t select48(u1 s,u48_t a,u48_t b){return(u48_t){select32(s,a.lo,b.lo),select16(s,a.hi,b.hi)};}_AI u48_t u48_join24(u24_t a,u24_t b){u32 lo=(u32)a.lo|((u32)a.hi<<16)|(((u32)b.lo&0xffu)<<24);u16 hi=(u16)((b.lo>>8)|((u16)b.hi<<8));return(u48_t){lo,hi};}_AI u48_t u48_dup24(u24_t a){return u48_join24(a,a);}typedef struct{u1 r11,r12,r13,r21;u1 rb1,x32,x432,x532,x632,x732;u1 nr0,nr01,nr2,nr3,nr34,nr345,nr3456;}h930_rbit_t;_AI h930_rbit_t h930_prep_rbits(u32 R_sel){u1 r11=(u1)((R_sel>>11)&1),r12=(u1)((R_sel>>12)&1),r13=(u1)((R_sel>>13)&1),r21=(u1)((R_sel>>21)&1);u1 rb0=(u1)((R_sel>>22)&1),rb1=(u1)((R_sel>>23)&1),rb2=(u1)((R_sel>>24)&1),rb3=(u1)((R_sel>>25)&1);u1 rb4=(u1)((R_sel>>26)&1),rb5=(u1)((R_sel>>27)&1),rb6=(u1)((R_sel>>28)&1),rb7=(u1)((R_sel>>29)&1);u1 nr0=not1(rb0),nr1=not1(rb1),nr2=not1(rb2),nr3=not1(rb3);u1 nr01=a1(nr0,nr1),nr34=a1(nr3,not1(rb4)),nr345=a1(nr34,not1(rb5)),nr3456=a1(nr345,not1(rb6));return(h930_rbit_t){r11,r12,r13,r21,rb1,x1(rb3,nr2),x1(rb4,a1(nr3,nr2)),x1(rb5,a1(nr34,nr2)),x1(rb6,a1(nr345,nr2)),x1(rb7,a1(nr3456,nr2)),nr0,nr01,nr2,nr3,nr34,nr345,nr3456};}_AI h930_rbit_t select_rbit(u1 s,h930_rbit_t a,h930_rbit_t b){return(h930_rbit_t){select1(s,a.r11,b.r11),select1(s,a.r12,b.r12),select1(s,a.r13,b.r13),select1(s,a.r21,b.r21),select1(s,a.rb1,b.rb1),select1(s,a.x32,b.x32),select1(s,a.x432,b.x432),select1(s,a.x532,b.x532),select1(s,a.x632,b.x632),select1(s,a.x732,b.x732),select1(s,a.nr0,b.nr0),select1(s,a.nr01,b.nr01),select1(s,a.nr2,b.nr2),select1(s,a.nr3,b.nr3),select1(s,a.nr34,b.nr34),select1(s,a.nr345,b.nr345),select1(s,a.nr3456,b.nr3456)};}
#define FA1(S_V, U_V, C_IN, R_O, C_O) do{u1 _q=x1((S_V),(C_IN));(R_O)=x1(_q,(U_V));(C_O)=x1((U_V),a1(_q,x1((U_V),(C_IN))));}while(0)
#define _KP return pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);
#define _SB(I) u1 q##I=(u1)((x>>I##u)&1),b##I=x1(q##I,br);br=a1(not1(q##I),br);
_AI u32 h939_sub_p2_21(u32 x){u1 b0=(u1)(x&1),b1=(u1)((x>>1)&1),b2=(u1)((x>>2)&1),b3=(u1)((x>>3)&1),b4=(u1)((x>>4)&1),b5=(u1)((x>>5)&1),b6=(u1)((x>>6)&1),b7=(u1)((x>>7)&1),b8=(u1)((x>>8)&1),b9=(u1)((x>>9)&1),b10=(u1)((x>>10)&1),b11=(u1)((x>>11)&1),b12=(u1)((x>>12)&1),b13=(u1)((x>>13)&1),b14=(u1)((x>>14)&1),b15=(u1)((x>>15)&1),b16=(u1)((x>>16)&1),b17=(u1)((x>>17)&1),b18=(u1)((x>>18)&1),b19=(u1)((x>>19)&1),b20=(u1)((x>>20)&1);u1 xt=(u1)((x>>21)&1),b21=not1(xt),br=b21;_SB(22)_SB(23)_SB(24)_SB(25)_SB(26)_SB(27)_SB(28)_SB(29)_SB(30)u1 b31=x1((u1)((x>>31)&1),br);_KP}_AI u1 h932_s2y_fire(u32 y,u32 s0y,u8 sid,u1 okA,u1 okB,u32 cp_c){_ERC_F10PRE(return 1u);STAT_INC(f10_pre_hits);u32 kp=sub32(sub32(cp_c,S2C_cw2),sub32(s0y,y));u1 doA=a1(okA,not1((u1)((kp>>30)&1)));u1 doB=0u;if(okB){if(sid&1){STAT_INC(pb_odd_f10pre);}else{STAT_INC(pb_even_f10pre);}u32 kpB=h939_sub_p2_21(kp);doB=not1((u1)((kpB>>30)&1));}if(a1(o1(doA,doB),not1(S2C_CUR_DONE))){if(CNT_S3_KP>=V86_CAP_S3_KP){STAT_INC(cap_aborts);return 1u;}CNT_S3_KP=add32(CNT_S3_KP,1u);S3_y=y;S3_kp=kp;S3_doA=doA;S3_doB=doB;S3_stream_id=sid;if(doB){if(sid&1){STAT_INC(pb_odd_s3kp);}else{STAT_INC(pb_even_s3kp);}}if(stage3_check_y()){return 1u;}}return 0u;}
#define _F7B(I) {u1 _b=(u1)((B>>(I))&1),_p=x1(not1((u1)((A>>(I))&1)),_b);br=x1(_b,a1(_p,x1(_b,br)));}
#define _F7S(I,V) {u1 _b=(u1)((B>>(I))&1),_p=x1(not1((u1)((A>>(I))&1)),_b);V=not1(x1(_p,br));br=x1(_b,a1(_p,x1(_b,br)));}
_AI u8 d11_f10sub_ab(u32 A,u32 B){u32 d=sub32(A,B);u1 s3=(u1)((d>>3)&1),s10=(u1)((d>>10)&1),s14=(u1)((d>>14)&1),s16=(u1)((d>>16)&1),s20=(u1)((d>>20)&1),s27=(u1)((d>>27)&1),s31=(u1)((d>>31)&1);u1 e20=not1(x1(x1(s20,s16),s31)),e27=not1(x1(x1(s10,s27),s31)),e14=not1(x1(x1(s3,s14),s31));u1 nz21=o1(o1(o1((u1)((d>>21)&1),(u1)((d>>22)&1)),o1((u1)((d>>23)&1),(u1)((d>>24)&1))),o1((u1)((d>>25)&1),(u1)((d>>26)&1)));u1 nz27=o1(o1(s27,(u1)((d>>28)&1)),o1((u1)((d>>29)&1),(u1)((d>>30)&1)));return (u8)((u8)e20|((u8)e27<<1)|((u8)e14<<2)|((u8)nz21<<3)|((u8)nz27<<4));}_AI u1 h932_s2y_core(u16 a2_lo,u32 R_sel,u8 sid,u1 u14b,u32 cp_c){_ERC_S2Y(return 1);STAT_INC(s2y_lanes);u32 y=scalar_reconstruct_y_v86(a2_lo,R_sel,u14b,S2C_cw2);u32 s0y=s0_c(y);u8 fl=d11_f10sub_ab(cp_c,s0y);u1 e20=(u1)(fl&1),e27=(u1)((fl>>1)&1),e14=(u1)((fl>>2)&1),z21_26=not1((u1)((fl>>3)&1)),z27_30=not1((u1)((fl>>4)&1));u1 okA=a1(e20,a1(e27,e14)),okB=0;if(a1(o1((u1)(sid&1),(u1)H939_USE_PB_EVEN),not1(S2C_CUR_DONE))){okB=okA;if(z21_26){if(okA){okB=0;}else{okB=select1(z27_30,a1(not1(e20),a1(e27,not1(e14))),a1(e20,a1(not1(e27),e14)));}}}if(o1(okA,okB)){return h932_s2y_fire(y,s0y,sid,okA,okB,cp_c);}return 0;}
#define _HM(X,K) ((u1)(((X)>>(K))&1))
#define H932_FIN_BIT_HM(K,HM,b_sv,bR22,bc23x,rb,u14b,bu1,bu2,bu3,bu4,bu5,bu6,bu7,bu10,bu11,bu12,bu13,bu15,bu16,bu18,bu19,bu20,bu22,bu23,bu24,bz7,bz19,bz20,bz21,brc11,brc12,brc13,bts24,bts25) do{if(_HM(b_sv,K)){_ERC_FIN25(return 1u);STAT_INC(fin25_hits);u1 R22=_HM(bR22,K),b22=_HM(bu22,K),c23=x1(_HM(bc23x,K),b22),R23=x1((rb).rb1,a1((rb).nr0,R22));u1 b23=_HM(bu23,K),b24=_HM(bu24,K),_a2=a1(x1(R23,b23),x1(b23,c23));u1 b10v=_HM(bu10,K),b11=_HM(bu11,K),b13=_HM(bu13,K),brc13b=_HM(brc13,K),bz21b=_HM(bz21,K),z13v=x1(b13,brc13b);u1 _p24=x1(x1(_HM(bts24,K),z13v),b10v),_d=x1(_p24,_a2),_a3=a1(_d,x1(_a2,x1(b23,b24))),R24=x1(_d,b24);u1 _p25=x1(x1(_HM(bts25,K),b11),bz21b),q25=x1(_p25,_a3),b25=x1(b10v,_HM(bz7,K)),R25=x1(q25,b25);u1 br2=a1((rb).nr01,R22),_br3a=a1(x1(R24,(rb).nr2),x1(br2,(rb).nr2)),bad25=x1(R25,x1((rb).x32,_br3a));u1 c26=x1(b25,a1(q25,x1(x1(b25,b24),_a3)));u1 brc11b=_HM(brc11,K),k2n=x1((rb).x432,a1((rb).nr3,_br3a)),bad26=x1(x1(x1(x1(_HM(bu1,K),b23),brc11b),c26),k2n);if(!o1(bad25,bad26)){_ERC_FIN29(return 1u);STAT_INC(fin29_hits);u1 b26=x1(x1(b22,_HM(bu5,K)),_HM(bz19,K)),q26=x1(b26,k2n),u29=x1(_HM(bu18,K),x1(b11,brc11b));u1 c27=x1(b26,a1(q26,x1(b26,c26))),b15=_HM(bu15,K),z12v=x1(_HM(bu12,K),_HM(brc12,K));u1 u30=x1(x1(b15,_HM(bu19,K)),z12v),u31=x1(x1(_HM(bu16,K),_HM(bu20,K)),z13v);u1 b27=x1(x1(b23,_HM(bu6,K)),_HM(bz20,K)),u28=x1(x1(b24,bz21b),_HM(bu7,K));u1 s27=x1(x1(_HM(bu2,K),b13),u30),s28=x1(x1(_HM(bu3,K),(u14b)),u31),s29v=x1(_HM(bu4,K),b15);u1 R27,c28,R28,c29;FA1(s27,b27,c27,R27,c28);FA1(s28,u28,c28,R28,c29);u1 R29=x1(x1(s29v,u29),c29);u1 bad=o1(x1(R27,x1((rb).x532,a1((rb).nr34,_br3a))),o1(x1(R28,x1((rb).x632,a1((rb).nr345,_br3a))),x1(R29,x1((rb).x732,a1((rb).nr3456,_br3a)))));(HM)=not1(bad);}}}while(0)
#define H932_FIN_BIT_HMD(K,HM,ANY,b_sv,bR22,bc23x,rb,u14b,bu1,bu2,bu3,bu4,bu5,bu6,bu7,bu10,bu11,bu12,bu13,bu15,bu16,bu18,bu19,bu20,bu22,bu23,bu24,bz7,bz19,bz20,bz21,brc11,brc12,brc13,bts24,bts25) do{_ERC_FIN25(return 1u);STAT_INC(fin25_hits);u1 R22=_HM(bR22,K),b22=_HM(bu22,K),c23=x1(_HM(bc23x,K),b22),R23=x1((rb).rb1,a1((rb).nr0,R22));u1 b23=_HM(bu23,K),b24=_HM(bu24,K),_a2=a1(x1(R23,b23),x1(b23,c23));u1 b10v=_HM(bu10,K),b11=_HM(bu11,K),b13=_HM(bu13,K),brc13b=_HM(brc13,K),bz21b=_HM(bz21,K),z13v=x1(b13,brc13b);u1 _p24=x1(x1(_HM(bts24,K),z13v),b10v),_d=x1(_p24,_a2),_a3=a1(_d,x1(_a2,x1(b23,b24))),R24=x1(_d,b24);u1 _p25=x1(x1(_HM(bts25,K),b11),bz21b),q25=x1(_p25,_a3),b25=x1(b10v,_HM(bz7,K)),R25=x1(q25,b25);u1 br2=a1((rb).nr01,R22),_br3a=a1(x1(R24,(rb).nr2),x1(br2,(rb).nr2)),bad25=x1(R25,x1((rb).x32,_br3a));u1 c26=x1(b25,a1(q25,x1(x1(b25,b24),_a3)));u1 brc11b=_HM(brc11,K),k2n=x1((rb).x432,a1((rb).nr3,_br3a)),bad26=x1(x1(x1(x1(_HM(bu1,K),b23),brc11b),c26),k2n);if(!o1(bad25,bad26)){_ERC_FIN29(return 1u);STAT_INC(fin29_hits);u1 b26=x1(x1(b22,_HM(bu5,K)),_HM(bz19,K)),q26=x1(b26,k2n),u29=x1(_HM(bu18,K),x1(b11,brc11b));u1 c27=x1(b26,a1(q26,x1(b26,c26))),b15=_HM(bu15,K),z12v=x1(_HM(bu12,K),_HM(brc12,K));u1 u30=x1(x1(b15,_HM(bu19,K)),z12v),u31=x1(x1(_HM(bu16,K),_HM(bu20,K)),z13v);u1 b27=x1(x1(b23,_HM(bu6,K)),_HM(bz20,K)),u28=x1(x1(b24,bz21b),_HM(bu7,K));u1 s27=x1(x1(_HM(bu2,K),b13),u30),s28=x1(x1(_HM(bu3,K),(u14b)),u31),s29v=x1(_HM(bu4,K),b15);u1 R27,c28,R28,c29;FA1(s27,b27,c27,R27,c28);FA1(s28,u28,c28,R28,c29);u1 R29=x1(x1(s29v,u29),c29);u1 bad=o1(x1(R27,x1((rb).x532,a1((rb).nr34,_br3a))),o1(x1(R28,x1((rb).x632,a1((rb).nr345,_br3a))),x1(R29,x1((rb).x732,a1((rb).nr3456,_br3a)))));if(!bad){(HM)=1u;(ANY)=1u;}}}while(0)
#define _FBCD(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25) H932_FIN_BIT_HMD(K,OK,_any,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25)
#define _FP2(K0,H0,K1,H1,S,R,C,...) do{if(o1(_HM(S,K0),_HM(S,K1))){if(_HM(S,K0)){_FBCD(K0,H0,S,R,C,__VA_ARGS__);}if(_HM(S,K1)){_FBCD(K1,H1,S,R,C,__VA_ARGS__);}}}while(0)
#define _F2P(...) _FP2(0,_h0,1,_h1,__VA_ARGS__);
#define _F4P(...) _F2P(__VA_ARGS__)_FP2(2,_h2,3,_h3,__VA_ARGS__);
#define _F6P(...) _F4P(__VA_ARGS__)_FP2(4,_h4,5,_h5,__VA_ARGS__);
#define _F8P(...) _F6P(__VA_ARGS__)_FP2(6,_h6,7,_h7,__VA_ARGS__);
#define _FB_CALL_P(N,ID,BI,B,M,R,rb,u14b,b9,q10) {u1 _h0=0,_h1=0,_h2=0,_h3=0,_h4=0,_h5=0,_h6=0,_h7=0,_any=0;u8 _s=(M),_r=B(R22),_c=B(c23x);_F##N##P(_s,_r,_c,rb,u14b,B(u1v),B(u2),B(u3),B(u4),B(u5),B(u6),B(u7),B(u10),B(u11),B(u12),B(u13),B(u15),B(u16v),B(u18),B(u19),B(u20),B(u22),B(u23),B(u24),B(z7),B(z19),B(z20),B(z21),B(r11),B(r12),B(r13),B(t24),B(t25))if(_any){h932_s2y_s##ID##_b##BI(pack8_u1(_h0,_h1,_h2,_h3,_h4,_h5,_h6,_h7),R,sd,u14b,b9,q10,cp_c);}}

typedef struct{u8 lo;u1 b8,b9,b10,b11;}u12_t;typedef struct{u1 b0,b1,b2,b3,b4,b5;}u6_t;typedef struct{u1 b0,b1,b2,b3;}u4_t;typedef struct{u1 b0,b1;}u2_t;_AI u12_t u12_x(u12_t a,u12_t b){return(u12_t){x8(a.lo,b.lo),x1(a.b8,b.b8),x1(a.b9,b.b9),x1(a.b10,b.b10),x1(a.b11,b.b11)};}_AI u12_t u12_a(u12_t a,u12_t b){return(u12_t){a8(a.lo,b.lo),a1(a.b8,b.b8),a1(a.b9,b.b9),a1(a.b10,b.b10),a1(a.b11,b.b11)};}_AI u12_t u12_o(u12_t a,u12_t b){return(u12_t){o8(a.lo,b.lo),o1(a.b8,b.b8),o1(a.b9,b.b9),o1(a.b10,b.b10),o1(a.b11,b.b11)};}_AI u12_t u12_n(u12_t a){return(u12_t){n8(a.lo),not1(a.b8),not1(a.b9),not1(a.b10),not1(a.b11)};}_AI u12_t u12_b(u1 s){u8 m=select8(s,0xffu,0u);return(u12_t){m,s,s,s,s};}_AI u12_t u12_zero(void){return(u12_t){0u,0u,0u,0u,0u};}_AI u12_t select12_v(u1 s,u12_t a,u12_t b){return(u12_t){select8(s,a.lo,b.lo),select1(s,a.b8,b.b8),select1(s,a.b9,b.b9),select1(s,a.b10,b.b10),select1(s,a.b11,b.b11)};}_AI u12_t u24_lo12_t(u24_t v){return(u12_t){(u8)(v.lo),(u1)((v.lo>>8)&1),(u1)((v.lo>>9)&1),(u1)((v.lo>>10)&1),(u1)((v.lo>>11)&1)};}_AI u12_t u24_hi12_t(u24_t v){return(u12_t){(u8)((v.lo>>12)|((u16)(v.hi&0x0fu)<<4)),(u1)((v.hi>>4)&1),(u1)((v.hi>>5)&1),(u1)((v.hi>>6)&1),(u1)((v.hi>>7)&1)};}_AI u24_t u24_join12_t(u12_t a,u12_t b){u16 lo=(u16)a.lo|((u16)a.b8<<8)|((u16)a.b9<<9)|((u16)a.b10<<10)|((u16)a.b11<<11)|(((u16)(b.lo&0x0fu))<<12);u8 hi=(u8)((b.lo>>4)|((u8)b.b8<<4)|((u8)b.b9<<5)|((u8)b.b10<<6)|((u8)b.b11<<7));return(u24_t){lo,hi};}_AI u8 U12_B0(u12_t v){return v.lo;}_AI u8 U12_B1(u12_t v){return(u8)((u8)v.b8|((u8)v.b9<<1)|((u8)v.b10<<2)|((u8)v.b11<<3));}_AI u6_t u6_x(u6_t a,u6_t b){return(u6_t){x1(a.b0,b.b0),x1(a.b1,b.b1),x1(a.b2,b.b2),x1(a.b3,b.b3),x1(a.b4,b.b4),x1(a.b5,b.b5)};}_AI u6_t u6_a(u6_t a,u6_t b){return(u6_t){a1(a.b0,b.b0),a1(a.b1,b.b1),a1(a.b2,b.b2),a1(a.b3,b.b3),a1(a.b4,b.b4),a1(a.b5,b.b5)};}_AI u6_t u6_o(u6_t a,u6_t b){return(u6_t){o1(a.b0,b.b0),o1(a.b1,b.b1),o1(a.b2,b.b2),o1(a.b3,b.b3),o1(a.b4,b.b4),o1(a.b5,b.b5)};}_AI u6_t u6_n(u6_t a){return(u6_t){not1(a.b0),not1(a.b1),not1(a.b2),not1(a.b3),not1(a.b4),not1(a.b5)};}_AI u6_t u6_b(u1 s){return(u6_t){s,s,s,s,s,s};}_AI u6_t u6_zero(void){return(u6_t){0u,0u,0u,0u,0u,0u};}_AI u6_t select6_v(u1 s,u6_t a,u6_t b){return(u6_t){select1(s,a.b0,b.b0),select1(s,a.b1,b.b1),select1(s,a.b2,b.b2),select1(s,a.b3,b.b3),select1(s,a.b4,b.b4),select1(s,a.b5,b.b5)};}_AI u6_t u12_lo6_t(u12_t v){return(u6_t){(u1)(v.lo&1),(u1)((v.lo>>1)&1),(u1)((v.lo>>2)&1),(u1)((v.lo>>3)&1),(u1)((v.lo>>4)&1),(u1)((v.lo>>5)&1)};}_AI u6_t u12_hi6_t(u12_t v){return(u6_t){(u1)((v.lo>>6)&1),(u1)((v.lo>>7)&1),v.b8,v.b9,v.b10,v.b11};}_AI u12_t u12_join6_t(u6_t a,u6_t b){u8 lo=(u8)((u8)a.b0|((u8)a.b1<<1)|((u8)a.b2<<2)|((u8)a.b3<<3)|((u8)a.b4<<4)|((u8)a.b5<<5)|((u8)b.b0<<6)|((u8)b.b1<<7));return(u12_t){lo,b.b2,b.b3,b.b4,b.b5};}_AI u8 U6_B0(u6_t v){return(u8)((u8)v.b0|((u8)v.b1<<1)|((u8)v.b2<<2)|((u8)v.b3<<3)|((u8)v.b4<<4)|((u8)v.b5<<5));}_AI u4_t u4_x(u4_t a,u4_t b){return(u4_t){x1(a.b0,b.b0),x1(a.b1,b.b1),x1(a.b2,b.b2),x1(a.b3,b.b3)};}_AI u4_t u4_a(u4_t a,u4_t b){return(u4_t){a1(a.b0,b.b0),a1(a.b1,b.b1),a1(a.b2,b.b2),a1(a.b3,b.b3)};}_AI u4_t u4_o(u4_t a,u4_t b){return(u4_t){o1(a.b0,b.b0),o1(a.b1,b.b1),o1(a.b2,b.b2),o1(a.b3,b.b3)};}_AI u4_t u4_n(u4_t a){return(u4_t){not1(a.b0),not1(a.b1),not1(a.b2),not1(a.b3)};}_AI u4_t u4_b(u1 s){return(u4_t){s,s,s,s};}_AI u4_t u4_zero(void){return(u4_t){0u,0u,0u,0u};}_AI u4_t select4_v(u1 s,u4_t a,u4_t b){return(u4_t){select1(s,a.b0,b.b0),select1(s,a.b1,b.b1),select1(s,a.b2,b.b2),select1(s,a.b3,b.b3)};}_AI u4_t u8_lo4_t(u8 v){return(u4_t){(u1)(v&1),(u1)((v>>1)&1),(u1)((v>>2)&1),(u1)((v>>3)&1)};}_AI u4_t u8_hi4_t(u8 v){return(u4_t){(u1)((v>>4)&1),(u1)((v>>5)&1),(u1)((v>>6)&1),(u1)((v>>7)&1)};}_AI u8 u8_join4_t(u4_t a,u4_t b){return(u8)((u8)a.b0|((u8)a.b1<<1)|((u8)a.b2<<2)|((u8)a.b3<<3)|((u8)b.b0<<4)|((u8)b.b1<<5)|((u8)b.b2<<6)|((u8)b.b3<<7));}_AI u8 U4_B0(u4_t v){return(u8)((u8)v.b0|((u8)v.b1<<1)|((u8)v.b2<<2)|((u8)v.b3<<3));}_AI u2_t u2_x(u2_t a,u2_t b){return(u2_t){x1(a.b0,b.b0),x1(a.b1,b.b1)};}_AI u2_t u2_a(u2_t a,u2_t b){return(u2_t){a1(a.b0,b.b0),a1(a.b1,b.b1)};}_AI u2_t u2_o(u2_t a,u2_t b){return(u2_t){o1(a.b0,b.b0),o1(a.b1,b.b1)};}_AI u2_t u2_n(u2_t a){return(u2_t){not1(a.b0),not1(a.b1)};}_AI u2_t u2_b(u1 s){return(u2_t){s,s};}_AI u2_t u2_zero(void){return(u2_t){0u,0u};}_AI u2_t select2_v(u1 s,u2_t a,u2_t b){return(u2_t){select1(s,a.b0,b.b0),select1(s,a.b1,b.b1)};}_AI u2_t u4_lo2_t(u4_t v){return(u2_t){v.b0,v.b1};}_AI u2_t u4_hi2_t(u4_t v){return(u2_t){v.b2,v.b3};}_AI u4_t u4_join2_t(u2_t a,u2_t b){return(u4_t){a.b0,a.b1,b.b0,b.b1};}_AI u8 U2_B0(u2_t v){return(u8)((u8)v.b0|((u8)v.b1<<1));}_AI u48_t u48_zero(void){return(u48_t){0u,0u};}_AI u24_t u24_zero(void){return(u24_t){0u,0u};}_AI u16 u16_zero(void){return 0u;}_AI u8 u8_zero(void){return 0u;}_AI u24_t u48_hi24_t(u48_t v){return(u24_t){(u16)((v.lo>>24)|((u16)(v.hi&0xffu)<<8)),(u8)(v.hi>>8)};}_AI u8 u16_hi8_t(u16 v){return(u8)(v>>8);}_AI u16 u16_join8_t(u8 a,u8 b){return(u16)((u16)a|((u16)b<<8));}_AI u48_t u48_join24_t(u24_t a,u24_t b){return u48_join24(a,b);}
#define selectu48 select48_v
#define selectu24 select24_v
#define selectu16 select16_v
#define selectu12 select12_v
#define selectu8 select8_v
#define selectu6 select6_v
#define selectu4 select4_v
#define selectu2 select2_v
#define u48_lo24(V) ((u24_t){(u16)((V).lo),(u8)((V).lo>>16)})
#define _FBC(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25) H932_FIN_BIT_HM(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25)
_AI u8 pack8_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7){return(u8)(((u8)b0<<0)|((u8)b1<<1)|((u8)b2<<2)|((u8)b3<<3)|((u8)b4<<4)|((u8)b5<<5)|((u8)b6<<6)|((u8)b7<<7));}
#define _F2(...) _FBC(0,_h0,__VA_ARGS__);_FBC(1,_h1,__VA_ARGS__);
#define _F4(...) _F2(__VA_ARGS__)_FBC(2,_h2,__VA_ARGS__);_FBC(3,_h3,__VA_ARGS__);
#define _F6(...) _F4(__VA_ARGS__)_FBC(4,_h4,__VA_ARGS__);_FBC(5,_h5,__VA_ARGS__);
#define _F8(...) _F6(__VA_ARGS__)_FBC(6,_h6,__VA_ARGS__);_FBC(7,_h7,__VA_ARGS__);
#define _AY2 o1(_h0,_h1)
#define _AY4 o1(o1(_h0,_h1),o1(_h2,_h3))
#define _AY6 o1(o1(o1(_h0,_h1),o1(_h2,_h3)),o1(_h4,_h5))
#define _AY8 o1(o1(o1(_h0,_h1),o1(_h2,_h3)),o1(o1(_h4,_h5),o1(_h6,_h7)))
#define _CF(N,O,S,R,C,...) do{u1 _h0=0u,_h1=0u,_h2=0u,_h3=0u,_h4=0u,_h5=0u,_h6=0u,_h7=0u;u8 _s=(S),_r=(R),_c=(C);_F##N(_s,_r,_c,__VA_ARGS__)if(_AY##N){(O)=pack8_u1(_h0,_h1,_h2,_h3,_h4,_h5,_h6,_h7);}else{(O)=0u;}}while(0)
static u1 R2_AB=0u;
#define selectu48 select48_v
#define selectu24 select24_v
#define selectu16 select16_v
#define selectu12 select12_v
#define selectu8 select8_v
#define selectu6 select6_v
#define selectu4 select4_v
#define selectu2 select2_v
#define _B9_3(...) __VA_ARGS__
#define _B9_1(...)
#define _B9X(R,...) _B9_##R(__VA_ARGS__)
#define _B9G(R,...) _B9X(R,__VA_ARGS__)
#define _P0_0(...) __VA_ARGS__
#define _P0_1(...)
#define _P0(C,...) _P0_##C(__VA_ARGS__)
#define _PX_0(P,C) P
#define _PX_1(P,C) C
#define _PX(C,P,D) _PX_##C(P,D)
#define _D21P(H,P) H##_t _hu0=P##u0,_hu1=P##u1,_hu2=P##u2,_hu3=P##u3,_hu4=P##u4,_hu6=P##u6,_hu7=P##u7,_hu8l=P##u8l,_hz0=P##z0,_hz1=P##z1,_hz3=P##z3,_hz4=P##z4,_hz5=P##z5,_hz7=P##z7,_hcz=P##cz,_hu18=H##_x(H##_x(_hu3,_hu7),_hz0),_hkw=H##_x(_hu7,_hz4),_hu18z7=H##_x(_hu18,_hz7),_hu6z3=H##_x(_hu6,_hz3),_hj8=H##_x(H##_x(_hu18z7,_hu4),_hu6z3),_hj6=H##_x(_hu1,_hu18),_hts25=H##_x(_hu0,_hu7),_hu19=H##_x(H##_x(_hu4,_hu8l),_hz1),_hkx=H##_x(_hu8l,_hz5),_hj7=H##_x(_hu2,_hu19),_hts22=H##_x(H##_x(_hu18z7,_hu8l),_hkw),_pu90,_pjd,_pu200,_pkv,_pj5,_pk8,_pu21b0,_pke,_pp8l,_pz8l,_pcz9l,_pkwz8l,_pts23l;
#define u12_id(x) (x)
#define u6_id(x) (x)
#define u4_id(x) (x)
#define u2_id(x) (x)
#define u8_id(x) (x)
_AI u24_t u24_jn12_t(u12_t x){return u24_join12_t(x,u12_n(x));}_AI u16 u16_jn8_t(u8 x){return u16_join8_t(x,n8(x));}_AI u8 u16_lo8_t(u16 x){return(u8)x;}_AI u12_t u12_jn6_t(u6_t x){return u12_join6_t(x,u6_n(x));}_AI u8 u8_jn4_t(u4_t x){return u8_join4_t(x,u4_n(x));}_AI u4_t u4_jn2_t(u2_t x){return u4_join2_t(x,u2_n(x));}
#define _DS2Y(N,KM,E0,E1,E2,E3,E4,E5,E6,E7) _AI void h932_s2y_s##N(u8 hm,u32 Rs,u8 sid,u1 u14b,u1 b9,u1 b10,u32 cp_c){u8 kr=KM;u1 k0=0,k1=0,k2=0;while((u1)(kr&1)){if((u1)(hm&1)){u16 a2=pack11_u1(E0,E1,E2,E3,E4,E5,E6,0u,E7,b9,b10);if(h932_s2y_core(a2,Rs,sid,u14b,cp_c)){R2_AB=1u;return;}if(S2C_CUR_DONE){return;}}hm>>=1;k2=x1(k2,a1(k1,k0));k1=x1(k1,k0);k0=not1(k0);kr>>=1;}}
#define _DS2Y1(N,E0,E1,E2,E3,E4,E5,E6,E7) _AI void h932_s2y_s##N(u8 hm,u32 Rs,u8 sid,u1 u14b,u1 b9,u1 b10,u32 cp_c){if((u1)(hm&1)){u16 a2=pack11_u1(E0,E1,E2,E3,E4,E5,E6,0u,E7,b9,b10);if(h932_s2y_core(a2,Rs,sid,u14b,cp_c)){R2_AB=1u;return;}}}
_DS2Y(0_b0,0xffu,1u,0u,0u,1u,k0,k1,1u,k2)_DS2Y(0_b1,0xffu,1u,0u,k2,not1(k2),k0,k1,1u,k2)_DS2Y(0_b2,0xffu,k2,0u,0u,1u,k0,k1,1u,1u)_DS2Y(2_b0,0x0fu,1u,0u,0u,1u,k0,k1,1u,1u)_DS2Y(2_b1,0x0fu,1u,0u,0u,1u,k0,k1,1u,1u)_DS2Y(4_b0,0x0fu,1u,0u,0u,1u,0u,1u,k0,k1)_DS2Y(4_b1,0x0fu,k1,0u,0u,1u,0u,1u,k0,1u)_DS2Y(6_b0,0x03u,1u,0u,0u,1u,0u,1u,k0,1u)_DS2Y(8_b0,0xffu,1u,1u,0u,1u,k0,k1,1u,k2)_DS2Y(10_b0,0x0fu,1u,1u,0u,1u,k0,k1,1u,1u)_DS2Y(12_b0,0x0fu,1u,1u,0u,1u,0u,1u,k0,k1)_DS2Y(14_b0,0x03u,1u,1u,0u,1u,0u,1u,k0,1u)_DS2Y(16_b0,0xffu,k2,0u,0u,1u,k0,k1,1u,0u)_DS2Y(16_b1,0xffu,k2,0u,0u,1u,k0,k1,1u,1u)_DS2Y(18_b0,0xffu,k2,0u,0u,1u,k0,k1,1u,1u)_DS2Y(20_b0,0xffu,k1,0u,0u,1u,0u,1u,k0,k2)_DS2Y(22_b0,0x0fu,k1,0u,0u,1u,0u,1u,k0,1u)
#define _FB_CALL(N,ID,BI,B,M,R,rb,u14b,b9,q10) {u1 _h0=0,_h1=0,_h2=0,_h3=0,_h4=0,_h5=0,_h6=0,_h7=0;u8 _s=(M),_r=B(R22),_c=B(c23x);_F##N(_s,_r,_c,rb,u14b,B(u1v),B(u2),B(u3),B(u4),B(u5),B(u6),B(u7),B(u10),B(u11),B(u12),B(u13),B(u15),B(u16v),B(u18),B(u19),B(u20),B(u22),B(u23),B(u24),B(z7),B(z19),B(z20),B(z21),B(r11),B(r12),B(r13),B(t24),B(t25))if(_AY##N){h932_s2y_s##ID##_b##BI(pack8_u1(_h0,_h1,_h2,_h3,_h4,_h5,_h6,_h7),R,sd,u14b,b9,q10,cp_c);}}
#define _F_ARG(T) T sv,T R22,T c23x,u32 R,h930_rbit_t rb,u8 sd,u1 u14b,u1 b9,u1 q10,T u1v,T u2,T u3,T u4,T u5,T u6,T u7,T u10,T u11,T u12,T u13,T u15,T u16v,T u18,T u19,T u20,T u22,T u23,T u24,T z7,T z19,T z20,T z21,T r11,T r12,T r13,T t24,T t25,u32 cp_c
#define _DF(ID,T,BODY) _AI u1 h932_fin_s##ID(_F_ARG(T)){BODY return R2_AB;}
_DF(0,u8_t,_FB_CALL_P(8,0,0,U8_B0,U8_B0(sv),R,rb,u14b,b9,q10))_DF(2,u4_t,_FB_CALL_P(4,2,0,U4_B0,a8(U4_B0(sv),0x0fu),R,rb,u14b,b9,q10))_DF(4,u4_t,_FB_CALL_P(4,4,0,U4_B0,a8(U4_B0(sv),0x0fu),R,rb,u14b,b9,q10))_DF(6,u2_t,_FB_CALL_P(2,6,0,U2_B0,a8(U2_B0(sv),0x03u),R,rb,u14b,b9,q10))_DF(8,u8_t,_FB_CALL_P(8,8,0,U8_B0,U8_B0(sv),R,rb,u14b,b9,q10))_DF(10,u4_t,_FB_CALL_P(4,10,0,U4_B0,a8(U4_B0(sv),0x0fu),R,rb,u14b,b9,q10))_DF(12,u4_t,_FB_CALL_P(4,12,0,U4_B0,a8(U4_B0(sv),0x0fu),R,rb,u14b,b9,q10))_DF(14,u2_t,_FB_CALL_P(2,14,0,U2_B0,a8(U2_B0(sv),0x03u),R,rb,u14b,b9,q10))_DF(16,u16_t,_FB_CALL_P(8,16,0,U16_B0,U16_B0(sv),R,rb,u14b,b9,q10)_FB_CALL_P(8,16,1,U16_B1,U16_B1(sv),R,rb,u14b,b9,q10))_DF(18,u8_t,_FB_CALL_P(8,18,0,U8_B0,U8_B0(sv),R,rb,u14b,b9,q10))_DF(20,u8_t,_FB_CALL_P(8,20,0,U8_B0,U8_B0(sv),R,rb,u14b,b9,q10))_DF(22,u4_t,_FB_CALL_P(4,22,0,U4_B0,a8(U4_B0(sv),0x0fu),R,rb,u14b,b9,q10))
#define _DP24(v) u24_join12_t(v,v)
#define _DP16(v) u16_join8_t(v,v)
#define _DP12(v) u12_join6_t(v,v)
#define _DP8(v) u8_join4_t(v,v)
#define _DP4(v) u4_join2_t(v,v)
#define _AU(T,D,A,I) ci=T##_b((u1)((cw2>>I##u)&1));p=T##_x(A,ci);D=T##_x(p,cy);cy=T##_x(ci,T##_a(p,T##_x(ci,cy)));
#define _AZ(T,D,U,I) ci=T##_b((u1)((R_h>>I##u)&1));p=T##_x(U,ci);D=T##_x(p,cz);cz=T##_x(ci,T##_a(p,T##_x(ci,cz)));
#define _K0(I) u1 q##I=(u1)((x>>I##u)&1),b##I=x1(q##I,cy);cy=a1(q##I,cy);
#define _K1(I) u1 q##I=(u1)((x>>I##u)&1),b##I=not1(x1(q##I,cy));cy=o1(q##I,cy);
#define _KTAIL _K1(5)_K1(6)_K0(7)_K1(8)_K0(9)_K1(10)_K0(11)_K1(12)_K0(13)_K1(14)_K1(15)_K1(16)_K1(17)_K1(18)_K1(19)_K1(20)_K0(21)_K0(22)_K1(23)_K1(24)_K1(25)_K1(26)_K0(27)_K0(28)_K0(29)_K1(30)u1 b31=not1(x1((u1)((x>>31)&1),cy));
_AI u32 k1_sub_38602a8f(u32 x){u1 xt=(u1)(x&1),b0=not1(xt),cy=xt;_K0(1)_K0(2)_K0(3)_K1(4)_KTAIL _KP}_AI u32 k1_sub_38602a8d(u32 x){u1 xt=(u1)(x&1),b0=not1(xt),cy=xt;_K1(1)_K0(2)_K0(3)_K1(4)_KTAIL _KP}_AI u32 k1_sub_38602a91(u32 x){u1 xt=(u1)(x&1),b0=not1(xt),cy=xt;_K1(1)_K1(2)_K1(3)_K0(4)_KTAIL _KP}_AI u32 k1_add_20(u32 x){u1 b0=(u1)(x&1),b1=(u1)((x>>1)&1),b2=(u1)((x>>2)&1),b3=(u1)((x>>3)&1),b4=(u1)((x>>4)&1);u1 xt=(u1)((x>>5)&1),b5=not1(xt),cy=xt;_K0(6)_K0(7)_K0(8)_K0(9)_K0(10)_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)_K0(21)_K0(22)_K0(23)_K0(24)_K0(25)_K0(26)_K0(27)_K0(28)_K0(29)_K0(30)u1 b31=x1((u1)((x>>31)&1),cy);_KP}_AI u32 k1_add_300(u32 x){u1 b0=(u1)(x&1),b1=(u1)((x>>1)&1),b2=(u1)((x>>2)&1),b3=(u1)((x>>3)&1),b4=(u1)((x>>4)&1),b5=(u1)((x>>5)&1),b6=(u1)((x>>6)&1),b7=(u1)((x>>7)&1);u1 xt=(u1)((x>>8)&1),b8=not1(xt),cy=xt;_K1(9)_K0(10)_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)_K0(21)_K0(22)_K0(23)_K0(24)_K0(25)_K0(26)_K0(27)_K0(28)_K0(29)_K0(30)u1 b31=x1((u1)((x>>31)&1),cy);_KP}_AI u32 k1_add_80c(u32 x,u1 e){u1 b0=(u1)((x>>0)&1);u1 b1=(u1)((x>>1)&1);u1 b2=(u1)((x>>2)&1);u1 b3=(u1)((x>>3)&1);u1 b4=(u1)((x>>4)&1);u1 b5=(u1)((x>>5)&1);u1 b6=(u1)((x>>6)&1);u1 xt=(u1)((x>>7)&1),b7=x1(xt,e),cy=a1(xt,e);_K0(8)_K0(9)_K0(10)_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)_K0(21)_K0(22)_K0(23)_K0(24)_K0(25)_K0(26)_K0(27)_K0(28)_K0(29)_K0(30)u1 b31=x1((u1)((x>>31)&1),cy);_KP}_AI u32 k1_add_08000400c(u32 x,u1 e){u1 b0=(u1)((x>>0)&1);u1 b1=(u1)((x>>1)&1);u1 b2=(u1)((x>>2)&1);u1 b3=(u1)((x>>3)&1);u1 b4=(u1)((x>>4)&1);u1 b5=(u1)((x>>5)&1);u1 b6=(u1)((x>>6)&1);u1 b7=(u1)((x>>7)&1);u1 b8=(u1)((x>>8)&1);u1 b9=(u1)((x>>9)&1);u1 xt=(u1)((x>>10)&1),b10=x1(xt,e),cy=a1(xt,e);_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)_K0(21)_K0(22)_K0(23)_K0(24)_K0(25)_K0(26)u1 q=(u1)((x>>27)&1),t=x1(q,e),b27=x1(t,cy);cy=o1(a1(q,e),a1(t,cy));_K0(28)_K0(29)_K0(30)u1 b31=x1((u1)((x>>31)&1),cy);_KP}
#define k1_sub_p2_21 h939_sub_p2_21
#define _UX(U,C,S,P) u1 U=x1(S,P),C=a1(S,P);
#define _UN(U,C,S,P) u1 U=not1(x1(S,P)),C=o1(S,P);
#define _U8(L,M,H,N,S,C) u1 L=x1(S,C),M=a1(S,C),N=o1(S,C);(void)(L);(void)(M);(void)(N);
#define _ZF(P,Z,W,U,S,C) u1 P=x1(U,S),Z=x1(P,C),W=x1(S,a1(P,x1(S,C)));(void)(Z);(void)(W);
#define _SC_SR u1 sc0=(u1)(cw2&1),sc1=(u1)((cw2>>1)&1),sc2=(u1)((cw2>>2)&1),sc3=(u1)((cw2>>3)&1),sc4=(u1)((cw2>>4)&1),sc5=(u1)((cw2>>5)&1),sc6=(u1)((cw2>>6)&1),sc7=(u1)((cw2>>7)&1),sc8=(u1)((cw2>>8)&1);u1 sr0=(u1)((R_h>>0)&1),sr1=(u1)((R_h>>1)&1),sr2=(u1)((R_h>>2)&1),sr3=(u1)((R_h>>3)&1),sr4=(u1)((R_h>>4)&1),sr5=(u1)((R_h>>5)&1),sr6=(u1)((R_h>>6)&1),sr7=(u1)((R_h>>7)&1);
#define _HFR2(V,SI,RH,RL,B9,UB) do{ \
u1 q_r=1u,q_y=0u;while(o1(q_r,q_y)){u1 q_ny=not1(q_y); \
V##_t sv_0=select##V(q_y,Th,Sh),sv_1=select##V(q_y,Tl,Sl); \
V##_t R22_0=select##V(q_y,R22_Yh,R22_Xh),R22_1=select##V(q_y,R22_Yl,R22_Xl); \
V##_t c23x_0=select##V(q_y,c23x_Yh,c23x_Xh),c23x_1=select##V(q_y,c23x_Yl,c23x_Xl); \
V##_t u10_0=select##V(q_y,uA1,uA0),u10_1=select##V(q_y,uA0,uA1); \
V##_t u11_q=select##V(q_y,u11_Y,u11_X),u12_q=select##V(q_y,u12_Y,u12_X); \
V##_t u13_0=select##V(q_y,B3h,A3h),u13_1=select##V(q_y,B3l,A3l); \
V##_t u22_q=select##V(q_y,u22_Y,u22_X),u23_q=select##V(q_y,u23_Y,u23_X); \
V##_t u24_0=select##V(q_y,B4h,A4h),u24_1=select##V(q_y,B4l,A4l); \
V##_t z21_q=select##V(q_y,z21_l0,z21_h0); \
V##_t rc11_0=select##V(q_y,R1,R0),rc11_1=select##V(q_y,R0,R1); \
V##_t rc12_0=select##V(q_y,Y3,X2),rc12_1=select##V(q_y,Y2,X3); \
V##_t rc13_0=select##V(q_y,Y5,X4),rc13_1=select##V(q_y,Y4,X5); \
if(h932_fin_s##SI(sv_0,R22_0,c23x_0,(RH),rh,(u8)(SI##u),UB,B9,q_y,f25p,u2,u3,u4,u59,u6,u7,u10_0,u11_q,u12_q,u13_0,u15,u16v,j1,u19,u20,u22_q,u23_q,u24_0,j2,z19fl,z20,z21_q,rc11_0,rc12_0,rc13_0,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
if(h932_fin_s##SI(sv_1,R22_1,c23x_1,(RL),rl,(u8)((SI##u)+1),UB,B9,q_ny,f25p,u2,u3,u4,u59,u6,u7,u10_1,u11_q,u12_q,u13_1,u15,u16v,j1,u19,u20,u22_q,u23_q,u24_1,j2,z19fl,z20,z21_q,rc11_1,rc12_1,rc13_1,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
q_y=q_r;q_r=0u;}}while(0)
#define _HFR(V,SI,RH,RL,B9,UB) do{ \
u8 q_r=0x0fu;u1 q_y=0,q_lo=0;while((u1)(q_r&1)){u1 q_b10=x1(q_y,q_lo); \
V##_t sv_q=select##V(q_y,select##V(q_lo,Tl,Th),select##V(q_lo,Sl,Sh)); \
V##_t R22_q=select##V(q_y,select##V(q_lo,R22_Yl,R22_Yh),select##V(q_lo,R22_Xl,R22_Xh)); \
V##_t c23x_q=select##V(q_y,select##V(q_lo,c23x_Yl,c23x_Yh),select##V(q_lo,c23x_Xl,c23x_Xh)); \
u32 R_q=select32(q_lo,(RL),(RH));h930_rbit_t rb_q=select_rbit(q_lo,rl,rh);u8 sid_q=select8(q_lo,(u8)((SI##u)+1),(u8)(SI##u)); \
V##_t u10_q=select##V(q_b10,uA1,uA0),u11_q=select##V(q_y,u11_Y,u11_X),u12_q=select##V(q_y,u12_Y,u12_X); \
V##_t u13_q=select##V(q_y,select##V(q_lo,B3l,B3h),select##V(q_lo,A3l,A3h)); \
V##_t u22_q=select##V(q_y,u22_Y,u22_X),u23_q=select##V(q_y,u23_Y,u23_X); \
V##_t u24_q=select##V(q_y,select##V(q_lo,B4l,B4h),select##V(q_lo,A4l,A4h)); \
V##_t z21_q=select##V(q_y,z21_l0,z21_h0),rc11_q=select##V(q_b10,R1,R0); \
V##_t rc12_q=select##V(q_y,select##V(q_lo,Y2,Y3),select##V(q_lo,X3,X2)); \
V##_t rc13_q=select##V(q_y,select##V(q_lo,Y4,Y5),select##V(q_lo,X5,X4)); \
if(h932_fin_s##SI(sv_q,R22_q,c23x_q,R_q,rb_q,sid_q,UB,B9,q_b10,f25p,u2,u3,u4,u59,u6,u7,u10_q,u11_q,u12_q,u13_q,u15,u16v,j1,u19,u20,u22_q,u23_q,u24_q,j2,z19fl,z20,z21_q,rc11_q,rc12_q,rc13_q,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
q_y=x1(q_y,q_lo);q_lo=not1(q_lo);q_r>>=1;}}while(0)
#define _HFRA(SI,RH,RL,B9,UB) _HFR(_CUR_V,SI,RH,RL,B9,UB)
#define _HF(SI,RH,RL,B9,UB) \
if(h932_fin_s##SI(Sh,R22_Xh,c23x_Xh,(RH),rh,(u8)(SI##u),UB,B9,0,f25p,u2,u3,u4,u59,u6,u7,uA0,u11_X,u12_X,A3h,u15,u16v,j1,u19,u20,u22_X,u23_X,A4h,j2,z19fl,z20,z21_h0,R0,X2,X4,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
if(h932_fin_s##SI(Sl,R22_Xl,c23x_Xl,(RL),rl,(u8)((SI##u)+1),UB,B9,1,f25p,u2,u3,u4,u59,u6,u7,uA1,u11_X,u12_X,A3l,u15,u16v,j1,u19,u20,u22_X,u23_X,A4l,j2,z19fl,z20,z21_h0,R1,X3,X5,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
if(h932_fin_s##SI(Th,R22_Yh,c23x_Yh,(RH),rh,(u8)(SI##u),UB,B9,1,f25p,u2,u3,u4,u59,u6,u7,uA1,u11_Y,u12_Y,B3h,u15,u16v,j1,u19,u20,u22_Y,u23_Y,B4h,j2,z19fl,z20,z21_l0,R1,Y3,Y5,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
if(h932_fin_s##SI(Tl,R22_Yl,c23x_Yl,(RL),rl,(u8)((SI##u)+1),UB,B9,0,f25p,u2,u3,u4,u59,u6,u7,uA0,u11_Y,u12_Y,B3l,u15,u16v,j1,u19,u20,u22_Y,u23_Y,B4l,j2,z19fl,z20,z21_l0,R0,Y2,Y4,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;}
#define _HS0(VT,VX,VA,VO,VB,H,HT,L,HI,JN,W) \
HT s_h18=H##_x(H##_x(p_u3,p_u7),p_z0),s_hkw=H##_x(p_u7,p_z4),s_h63=H##_x(p_u6,p_z3),s_hj6=H##_x(p_u1,s_h18),s_ht25=H##_x(p_u0,p_u7),s_h19=H##_x(H##_x(p_u4,p_u8l),p_z1),s_hkx=H##_x(p_u8l,p_z5),s_hj7=H##_x(p_u2,s_h19); \
VT s_c9=VB((u1)(((W)>>9)&1)),s_c10=VB((u1)(((W)>>10)&1)),s_u90=VX(cy9,s_c9),s_jd=VA(cy9,s_c9),s_u19=JN(s_h19),s_u00=VX(VX(u5_w,s_u90),z2_w),s_kw=L(s_hkw),s_kx=JN(s_hkx),s_kv=VX(s_u90,z6_w),s_uz3=L(s_h63),s_j6=L(s_hj6),s_j7=JN(s_hj7),s_t5=L(s_ht25),s_j5=VX(u3_w,s_u00),s_k8=VX(s_jd,s_c10),s_b20=VX(s_k8,s_uz3),s_ke=VX(u0_w,s_b20),s_k9=VX(s_k8,s_u90),s_kf=VX(s_ke,s_u90); \
VT s_kv_u7=VX(s_kv,u7_w);HT s_pu90=HI(s_u90),s_pu200=HI(s_u00),s_pkv=HI(s_kv),s_pkv_u7=HI(s_kv_u7),s_pj5=HI(s_j5),s_pk8=HI(s_k8),s_pb20=HI(s_b20),s_pke=HI(s_ke);
#define _HA1D(P,VT) VT P##q0,P##q2,P##q21,P##P210,P##P211;u1 P##r14,P##r15,P##r16,P##r17;
#define _HA1F(P,VT,HT) VT P##kc,P##p18,P##p19,P##P20,P##p00;HT P##hp18,P##hq0;
#define _HA1C(P,VX,VA,VB,H,HT,L,RH) do{ \
u1 _r14=(u1)(((RH)>>14)&1),_r15=(u1)(((RH)>>15)&1),_r16=(u1)(((RH)>>16)&1),_r17=(u1)(((RH)>>17)&1),_r18=(u1)(((RH)>>18)&1),_r19=(u1)(((RH)>>19)&1),_r20=(u1)(((RH)>>20)&1),_r21=(u1)(((RH)>>21)&1); \
HT _hu14=H##_b(_r14),_hr18=H##_b(_r18),_hp18=H##_x(_hr18,s_h18); \
P##q0=L(H##_x(s_h18,_hu14));P##kc=VX(VB(_r21),s_b20); \
P##p18=L(_hp18);P##p19=VX(VB(_r19),s_u19);P##P20=VA(P##p18,P##p19);P##p00=VX(VB(_r20),s_u00); \
P##P210=VA(P##P20,P##p00);P##P211=VX(P##P20,P##P210);P##q2=L(H##_a(_hp18,_hu14));P##q21=VX(P##q2,P##p18); \
P##hp18=_hp18;P##hq0=H##_x(s_h18,_hu14);P##r14=_r14;P##r15=_r15;P##r16=_r16;P##r17=_r17;}while(0)
#define _HA1S(P,VT,VX,VA,VB,H,HT,L,RH) do{ \
P##r14=(u1)(((RH)>>14)&1);P##r15=(u1)(((RH)>>15)&1);P##r16=(u1)(((RH)>>16)&1);P##r17=(u1)(((RH)>>17)&1); \
HT _hu14=H##_b(P##r14),_hp18=H##_x(H##_b((u1)(((RH)>>18)&1)),s_h18); \
VT _p18=L(_hp18),_p19=VX(VB((u1)(((RH)>>19)&1)),s_u19),_P20=VA(_p18,_p19),_p00=VX(VB((u1)(((RH)>>20)&1)),s_u00); \
P##q0=L(H##_x(s_h18,_hu14));P##P210=VA(_P20,_p00);P##P211=VX(_P20,P##P210);P##q2=L(H##_a(_hp18,_hu14));P##q21=VX(P##q2,_p18);}while(0)
#define _HB0(VT,VX,VA,VB,H,HT,L,LO,JN,RH) \
HT b_h187=H##_x(s_h18,p_z7),b_hj8=H##_x(H##_x(b_h187,p_u4),s_h63),b_ht22=H##_x(H##_x(b_h187,p_u8l),s_hkw),b_hr8=H##_b((u1)(((RH)>>8)&1)),b_pp8l=H##_x(p_u8l,b_hr8),b_pz8l=H##_x(b_pp8l,p_cz),b_pkwz8l=H##_x(s_hkw,b_pz8l),b_pts23l=H##_x(H##_x(s_h19,s_hkx),b_pkwz8l); \
VT b_r8=VB((u1)(((RH)>>8)&1)),b_cz9=VX(b_r8,VA(JN(b_pp8l),VX(b_r8,L(p_cz)))),b_r9=VB((u1)(((RH)>>9)&1)),b_p90=VX(s_u90,b_r9),b_z90=VX(b_p90,b_cz9),b_j3=VX(b_r9,b_cz9),b_jf=VX(b_r9,VA(b_p90,b_j3)),b_jg=VX(b_jf,b_j3),b_kwz8=JN(b_pkwz8l),b_kxz9=VX(s_kx,b_z90),b_kt=VX(b_kxz9,u6_w),b_t2=JN(b_ht22),b_t3=JN(b_pts23l),b_t4=VX(b_kxz9,s_u00); \
HT b_pcz9l=LO(b_cz9);
#define _HB1D(P,VT) VT P##q1,P##ksp,P##u59,P##q4,P##q5,P##z0p,P##z0p1,P##u5p,P##u6p,P##f250,P##f251,P##p6p,P##c7p,P##kn,P##U2p,P##U3p,P##U1p,P##U0p,P##u5q,P##u6q,P##p6q,P##p15s,P##P17s,P##Ch00,P##Dh00,P##Ch01,P##Dh01,P##Ch10,P##Dh10,P##Ch11,P##Dh11,P##kc,P##kd;
#define _HB1X(P,VT,HT) VT P##p19,P##P20,P##p00,P##ky,P##rc20,P##kg,P##q3;HT P##hksp;
#define _HB1C(P,VT,SV,VX,VA,VO,VN,VB,H,HT,L,RH,AP,SAVE7) do{ \
u1 _r14=(u1)(((RH)>>14)&1),_r15=(u1)(((RH)>>15)&1),_r16=(u1)(((RH)>>16)&1),_r17=(u1)(((RH)>>17)&1),_r18=(u1)(((RH)>>18)&1),_r19=(u1)(((RH)>>19)&1),_r20=(u1)(((RH)>>20)&1),_r21=(u1)(((RH)>>21)&1); \
HT _hu14=H##_b(_r14),_hr18=H##_b(_r18),_hr17=H##_b(_r17),_hp18=H##_x(_hr18,s_h18),_hc18u=H##_x(b_hj8,_hr18),_hc18p=H##_x(_hc18u,_hu14),_hksp=H##_x(_hr17,_hc18p),_hc19u=H##_x(_hr18,H##_a(_hp18,H##_x(_hr18,_hc18u))); \
VT _p18=L(_hp18),_p19=VX(VB(_r19),s_u19),_P20=VA(_p18,_p19),_p00=VX(VB(_r20),s_u00),_P210=VA(_P20,_p00),_P211=VX(_P20,_P210),_q2=L(H##_a(_hp18,_hu14)),_q3=VA(_P20,VB(_r14)); \
VT _kc=VX(VB(_r21),s_b20),_kd=VX(_kc,s_u90),_c9u=L(_hc19u),_r19v=VB(_r19),_r20v=VB(_r20),_c0u=VX(_r19v,VA(_p19,VX(_r19v,_c9u))),_rc20=VX(_r20v,_c0u),_kg=VX(_r20v,VA(_p00,_rc20)),_kh=VX(_kg,_rc20),_ky=VX(_p00,_c0u); \
P##q1=L(H##_x(p_z7,_hu14));P##ksp=L(_hksp);P##u59=VX(u5_w,VX(_p19,_c9u));P##q4=VX(_kc,_kg);P##q5=VX(_kd,_kh);P##z0p=VX(_ky,_q3);P##z0p1=VX(P##z0p,_P20); \
P##u5p=VX(VX(b_kwz8,P##u59),_q2);P##u6p=VX(b_kt,P##z0p);VT _r16v=VB(_r16),_jh=VB(x1(_r15,_r14)),_ji=VB(a1(_r14,_r15)); \
P##p6p=VX(_r16v,P##u6p);VT _z5p=VX(P##u5p,_jh),_c6p=VO(_ji,VA(P##u5p,_jh)),_z6p=VX(P##p6p,_c6p); \
P##c7p=VX(_r16v,VA(P##p6p,VX(_r16v,_c6p)));P##kn=VX(VB(_r17),P##c7p); \
P##U2p=VX(s_j6,_z5p);P##U3p=VX(s_j7,_z6p);P##U1p=VX(P##U2p,s_kw);P##U0p=VX(P##U3p,s_kx);VT _fu=VX(u1v_w,P##u59);P##f250=VX(VX(_fu,VX(AP##q0,_q2)),VX(VX(P##U1p,P##U0p),VX(P##U2p,P##U3p)));P##f251=VX(VX(_fu,VX(VN(AP##q0),VX(_q2,_p18))),VX(s_kw,s_kx)); \
P##u5q=VX(P##u5p,_p18);P##u6q=VX(P##u6p,_P20);P##p6q=VX(_r16v,P##u6q);P##p15s=VX(VB(_r15),P##u5q);P##P17s=VA(P##p15s,P##p6q); \
VT _r21h=VB(_r21),_u140=VB(_r14),_u141=VN(_u140);(void)_u141; \
VT _rc00=VX(_r21h,VX(_kg,VA(_P210,_u140)));P##Ch00=VX(_r21h,VA(_kc,_rc00));P##Dh00=VX(P##Ch00,_rc00); \
VT _rc01=VX(_rc00,VX(_rc20,VA(_P20,_u140)));P##Ch01=VX(_r21h,VA(_kd,_rc01));P##Dh01=VX(P##Ch01,_rc01); \
VT _rc10=VX(_rc00,_P210);P##Ch10=VX(_r21h,VA(_kc,_rc10));P##Dh10=VX(P##Ch10,_rc10); \
VT _rc11=VX(_rc01,_P211);P##Ch11=VX(_r21h,VA(_kd,_rc11));P##Dh11=VX(P##Ch11,_rc11); \
P##kc=_kc;P##kd=_kd;SAVE7}while(0)
#define _HS7(P,VT,HT) P##p19=_p19;P##P20=_P20;P##p00=_p00;P##ky=_ky;P##rc20=_rc20;P##kg=_kg;P##q3=_q3;P##hksp=_hksp;
#define _HCB0(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP) \
{VT u22_X=U2p,u22_Y=U2p,u23_X=U3p,u23_Y=U3p,u11_X=U1p,u11_Y=U1p,u12_X=U0p,u12_Y=U0p,X2=VX(kl,VA(P1p,R0)),dX=VA(P1p,dc11),X3=VX(X2,dX),X4=VX(km,VA(P2p,X2)),X5=VX(X4,VA(P2p,dX)),Y2=X2,Y3=X3,Y4=X4,Y5=X5,Z7h=VX(p17_h,c7p),A4h=VX(u30,Z7h),A4l=VN(A4h),A3h=VX(A4h,u13p),A3l=VN(A3h),B4h=A4h,B4l=A4l,B3h=A3h,B3l=A3l,Eh=VX(ks,VA(p17_h,kn)),El=VX(Eh,kn),P3h=VX(r13,A3h),Fh=VX(kq,VA(P3h,X4)),Fl=VX(kq,VA(VN(P3h),X5)),Gh=VX(kr,VA(P3h,X5)),Gl=VX(kr,VA(VN(P3h),X4)),S0=VX(t29,X2),S1=VX(S0,dX),R22_Xh=VX(s0,Ch),c23x_Xh=VA(VX(Ch,U2p),n0),R22_Xl=VX(s1,Cl),c23x_Xl=VA(VX(Cl,U2p),n1),R22_Yh=VX(s1,Dh),c23x_Yh=VA(VX(Dh,U2p),n1),R22_Yl=VX(s0,Dl),c23x_Yl=VA(VX(Dl,U2p),n0),Sh=VN(VO(VO(Eh,Fh),VX(VX(S0,c23x_Xh),VA(w_n0,R22_Xh)))),Sl=VN(VO(VO(El,Fl),VX(VX(VX(S1,rb1_hl),c23x_Xl),VA(x_n0,R22_Xl)))),Th=VN(VO(VO(Eh,Gh),VX(VX(S1,c23x_Yh),VA(w_n0,R22_Yh)))),Tl=VN(VO(VO(El,Gl),VX(VX(VX(S0,rb1_hl),c23x_Yl),VA(x_n0,R22_Yl))));_HF(SI,RH,RL,b9,ub)}
#define _HCB1(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP) \
{VT z15_X=VX(p15_s,cX),c16_X=VX(r15,VA(p15_s,VX(r15,cX))),z16_X=VX(p16,c16_X),c17_X=VX(r16,VA(p16,VX(r16,c16_X))),u22_X=VX(j6,z15_X),u22_Y=VN(u22_X),u23_X=VX(j7,z16_X),u23_Y=VX(u23_X,p15_s),u11_X=VX(u22_X,kw),u11_Y=VN(u11_X),u12_X=VX(u23_X,kx),u12_Y=VX(u12_X,p15_s),p11_X=VX(r11,u11_X),p12_X=VX(r12,u12_X),p12_Y=VX(p12_X,p15_s),X2=VX(kl,VA(p11_X,R0)),dX=VA(p11_X,dc11),X3=VX(X2,dX),Y2=VX(X2,R0),dY=VX(dc11,dX),Y3=VX(Y2,dY),X4=VX(km,VA(p12_X,X2)),X5=VX(X4,VA(p12_X,dX)),Y4=VX(km,VA(p12_Y,Y2)),Y5=VX(Y4,VA(p12_Y,dY)),Z7h=VX(p17_h,c17_X),A4h=VX(u30,Z7h),A4l=VN(A4h),A3h=VX(A4h,u13p),A3l=VN(A3h),B4h=VX(A4h,P17_s),B4l=VN(B4h),B3h=VX(A3h,P17_s),B3l=VN(B3h),ko=VX(r17,c17_X),kp=VX(ko,P17_s),_et=VA(ks,p17_h),_ent=VN(_et),Eh=VA(_et,ko),El=VA(_ent,ko),Ej=VA(_et,kp),bd18_Yl=VA(_ent,kp),P3h=VX(r13,A3h),P3y=VX(P3h,P17_s),Fh=VX(kq,VA(P3h,X4)),Fl=VX(kq,VA(VN(P3h),X5)),Gh=VX(kr,VA(P3y,Y5)),Gl=VX(kr,VA(VN(P3y),Y4)),S2=VX(t29,X2),s23u_X1=VX(S2,dX),s23u_Y0=VX(S2,R0),S3=VX(s23u_Y0,dY),R22_Xh=VX(s0,Ch),c23x_Xh=VA(VX(Ch,u22_X),n0),R22_Xl=VX(s1,Cl),c23x_Xl=VA(VX(Cl,u22_X),n1),R22_Yh=VX(s1,Dh),c23x_Yh=VA(VN(VX(Dh,u22_X)),n1),R22_Yl=VX(s0,Dl),c23x_Yl=VA(VN(VX(Dl,u22_X)),n0),Sh=VN(VO(VO(Eh,Fh),VX(VX(S2,c23x_Xh),VA(w_n0,R22_Xh)))),Sl=VN(VO(VO(El,Fl),VX(VX(VX(s23u_X1,rb1_hl),c23x_Xl),VA(x_n0,R22_Xl)))),Th=VN(VO(VO(Ej,Gh),VX(VX(S3,c23x_Yh),VA(w_n0,R22_Yh)))),Tl=VN(VO(VO(bd18_Yl,Gl),VX(VX(VX(s23u_Y0,rb1_hl),c23x_Yl),VA(x_n0,R22_Yl))));_HF(SI,RH,RL,b9,ub)}
#define _HCS0(VT,VX,VA,VO,VN,VB) \
{VT u22_X_=U2p,u22_Y_=U2p,u23_X_=U3p,u23_Y_=U3p,u11_X_=U1p,u11_Y_=U1p,u12_X_=U0p,u12_Y_=U0p,X2_=VX(kl,VA(P1p,R0)),dX_=VA(P1p,dc11),X3_=VX(X2_,dX_),X4_=VX(km,VA(P2p,X2_)),X5_=VX(X4_,VA(P2p,dX_)),Z7h_=VX(p17_h,c7p),A4h_=VX(u30,Z7h_),A3h_=VX(A4h_,u13p),Eh_=VX(ks,VA(p17_h,kn)),El_=VX(Eh_,kn),P3h_=VX(r13,A3h_),Fh_=VX(kq,VA(P3h_,X4_)),Fl_=VX(kq,VA(VN(P3h_),X5_)),Gh_=VX(kr,VA(P3h_,X5_)),Gl_=VX(kr,VA(VN(P3h_),X4_)),S0_=VX(t29,X2_),S1_=VX(S0_,dX_),R22_Xh_=VX(s0,Ch),c23x_Xh_=VA(VX(Ch,U2p),n0),R22_Xl_=VX(s1,Cl),c23x_Xl_=VA(VX(Cl,U2p),n1),R22_Yh_=VX(s1,Dh),c23x_Yh_=VA(VX(Dh,U2p),n1),R22_Yl_=VX(s0,Dl),c23x_Yl_=VA(VX(Dl,U2p),n0);u22_X=u22_X_;u22_Y=u22_Y_;u23_X=u23_X_;u23_Y=u23_Y_;u11_X=u11_X_;u11_Y=u11_Y_;u12_X=u12_X_;u12_Y=u12_Y_;X2=X2_;X3=X3_;X4=X4_;X5=X5_;Y2=X2_;Y3=X3_;Y4=X4_;Y5=X5_;A4h=A4h_;A4l=VN(A4h_);A3h=A3h_;A3l=VN(A3h_);B4h=A4h_;B4l=A4l;B3h=A3h_;B3l=A3l;R22_Xh=R22_Xh_;c23x_Xh=c23x_Xh_;R22_Xl=R22_Xl_;c23x_Xl=c23x_Xl_;R22_Yh=R22_Yh_;c23x_Yh=c23x_Yh_;R22_Yl=R22_Yl_;c23x_Yl=c23x_Yl_;Sh=VN(VO(VO(Eh_,Fh_),VX(VX(S0_,c23x_Xh_),VA(w_n0,R22_Xh_))));Sl=VN(VO(VO(El_,Fl_),VX(VX(VX(S1_,rb1_hl),c23x_Xl_),VA(x_n0,R22_Xl_))));Th=VN(VO(VO(Eh_,Gh_),VX(VX(S1_,c23x_Yh_),VA(w_n0,R22_Yh_))));Tl=VN(VO(VO(El_,Gl_),VX(VX(VX(S0_,rb1_hl),c23x_Yl_),VA(x_n0,R22_Yl_))));}
#define _HCS1(VT,VX,VA,VO,VN,VB) \
{VT c16_X=VX(r15,VA(p15_s,VX(r15,cX))),z16_X=VX(p16,c16_X),c17_X=VX(r16,VA(p16,VX(r16,c16_X))),u22_X_=VX(j6_p15,cX),u23_X_=VX(j7,z16_X),u11_X_=VX(u22_X_,kw),u12_X_=VX(u23_X_,kx),p11_X=VX(r11,u11_X_),p12_X=VX(r12,u12_X_),p12_Y=VX(p12_X,p15_s),X2_=VX(kl,VA(p11_X,R0)),dX_=VA(p11_X,dc11),X3_=VX(X2_,dX_),Y2_=VX(X2_,R0),dY=VX(dc11,dX_),Y3_=VX(Y2_,dY),X4_=VX(km,VA(p12_X,X2_)),X5_=VX(X4_,VA(p12_X,dX_)),Y4_=VX(km,VA(p12_Y,Y2_)),Y5_=VX(Y4_,VA(p12_Y,dY)),Z7h=VX(p17_h,c17_X),A4h_=VX(u30,Z7h),A3h_=VX(A4h_,u13p),B4h_=VX(A4h_,P17_s),B3h_=VX(A3h_,P17_s),ko=VX(r17,c17_X),kp=VX(ko,P17_s),Eh_=VX(ks,VA(p17_h,ko)),Ej=VX(ks,VA(p17_h,kp)),P3h=VX(r13,A3h_),P3y=VX(P3h,P17_s),Fh=VX(kq,VA(P3h,X4_)),Fl=VX(kq,VA(VN(P3h),X5_)),Gh=VX(kr,VA(P3y,Y5_)),Gl=VX(kr,VA(VN(P3y),Y4_)),S2=VX(t29,X2_),s23u_X1=VX(S2,dX_),s23u_Y0=VX(S2,R0),S3=VX(s23u_Y0,dY),R22_Xh_=VX(s0,Ch),c23x_Xh_=VA(VX(Ch,u22_X_),n0),R22_Xl_=VX(s1,Cl),c23x_Xl_=VA(VX(Cl,u22_X_),n1),R22_Yh_=VX(s1,Dh),c23x_Yh_=VA(VN(VX(Dh,u22_X_)),n1),R22_Yl_=VX(s0,Dl),c23x_Yl_=VA(VN(VX(Dl,u22_X_)),n0);u22_X=u22_X_;u22_Y=VN(u22_X_);u23_X=u23_X_;u23_Y=VX(u23_X_,p15_s);u11_X=u11_X_;u11_Y=VN(u11_X_);u12_X=u12_X_;u12_Y=VX(u12_X_,p15_s);X2=X2_;X3=X3_;X4=X4_;X5=X5_;Y2=Y2_;Y3=Y3_;Y4=Y4_;Y5=Y5_;A4h=A4h_;A4l=VN(A4h_);A3h=A3h_;A3l=VN(A3h_);B4h=B4h_;B4l=VN(B4h_);B3h=B3h_;B3l=VN(B3h_);R22_Xh=R22_Xh_;c23x_Xh=c23x_Xh_;R22_Xl=R22_Xl_;c23x_Xl=c23x_Xl_;R22_Yh=R22_Yh_;c23x_Yh=c23x_Yh_;R22_Yl=R22_Yl_;c23x_Yl=c23x_Yl_;Sh=VN(VO(VO(Eh_,Fh),VX(VX(S2,c23x_Xh_),VA(w_n0,R22_Xh_))));Sl=VN(VO(VO(VX(Eh_,ko),Fl),VX(VX(VX(s23u_X1,rb1_hl),c23x_Xl_),VA(x_n0,R22_Xl_))));Th=VN(VO(VO(Ej,Gh),VX(VX(S3,c23x_Yh_),VA(w_n0,R22_Yh_))));Tl=VN(VO(VO(VX(Ej,kp),Gl),VX(VX(VX(s23u_Y0,rb1_hl),c23x_Yl_),VA(x_n0,R22_Yl_))));}
#define _HCB0R(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP,FIN) \
{VT u22_X=U2p,u22_Y=U2p,u23_X=U3p,u23_Y=U3p,u11_X=U1p,u11_Y=U1p,u12_X=U0p,u12_Y=U0p,X2=VX(kl,VA(P1p,R0)),dX=VA(P1p,dc11),X3=VX(X2,dX),X4=VX(km,VA(P2p,X2)),X5=VX(X4,VA(P2p,dX)),Y2=X2,Y3=X3,Y4=X4,Y5=X5,Z7h=VX(p17_h,c7p),A4h=VX(u30,Z7h),A4l=VN(A4h),A3h=VX(A4h,u13p),A3l=VN(A3h),B4h=A4h,B4l=A4l,B3h=A3h,B3l=A3l,Eh=VX(ks,VA(p17_h,kn)),El=VX(Eh,kn),P3h=VX(r13,A3h),Fh=VX(kq,VA(P3h,X4)),Fl=VX(kq,VA(VN(P3h),X5)),Gh=VX(kr,VA(P3h,X5)),Gl=VX(kr,VA(VN(P3h),X4)),S0=VX(t29,X2),S1=VX(S0,dX),R22_Xh=VX(s0,Ch),c23x_Xh=VA(VX(Ch,U2p),n0),R22_Xl=VX(s1,Cl),c23x_Xl=VA(VX(Cl,U2p),n1),R22_Yh=VX(s1,Dh),c23x_Yh=VA(VX(Dh,U2p),n1),R22_Yl=VX(s0,Dl),c23x_Yl=VA(VX(Dl,U2p),n0),Sh=VN(VO(VO(Eh,Fh),VX(VX(S0,c23x_Xh),VA(w_n0,R22_Xh)))),Sl=VN(VO(VO(El,Fl),VX(VX(VX(S1,rb1_hl),c23x_Xl),VA(x_n0,R22_Xl)))),Th=VN(VO(VO(Eh,Gh),VX(VX(S1,c23x_Yh),VA(w_n0,R22_Yh)))),Tl=VN(VO(VO(El,Gl),VX(VX(VX(S0,rb1_hl),c23x_Yl),VA(x_n0,R22_Yl))));FIN(SI,RH,RL,b9,ub);}
#define _HCB1R(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP,FIN) \
{VT z15_X=VX(p15_s,cX),c16_X=VX(r15,VA(p15_s,VX(r15,cX))),z16_X=VX(p16,c16_X),c17_X=VX(r16,VA(p16,VX(r16,c16_X))),u22_X=VX(j6,z15_X),u22_Y=VN(u22_X),u23_X=VX(j7,z16_X),u23_Y=VX(u23_X,p15_s),u11_X=VX(u22_X,kw),u11_Y=VN(u11_X),u12_X=VX(u23_X,kx),u12_Y=VX(u12_X,p15_s),p11_X=VX(r11,u11_X),p12_X=VX(r12,u12_X),p12_Y=VX(p12_X,p15_s),X2=VX(kl,VA(p11_X,R0)),dX=VA(p11_X,dc11),X3=VX(X2,dX),Y2=VX(X2,R0),dY=VX(dc11,dX),Y3=VX(Y2,dY),X4=VX(km,VA(p12_X,X2)),X5=VX(X4,VA(p12_X,dX)),Y4=VX(km,VA(p12_Y,Y2)),Y5=VX(Y4,VA(p12_Y,dY)),Z7h=VX(p17_h,c17_X),A4h=VX(u30,Z7h),A4l=VN(A4h),A3h=VX(A4h,u13p),A3l=VN(A3h),B4h=VX(A4h,P17_s),B4l=VN(B4h),B3h=VX(A3h,P17_s),B3l=VN(B3h),ko=VX(r17,c17_X),kp=VX(ko,P17_s),_et=VA(ks,p17_h),_ent=VN(_et),Eh=VA(_et,ko),El=VA(_ent,ko),Ej=VA(_et,kp),bd18_Yl=VA(_ent,kp),P3h=VX(r13,A3h),P3y=VX(P3h,P17_s),Fh=VX(kq,VA(P3h,X4)),Fl=VX(kq,VA(VN(P3h),X5)),Gh=VX(kr,VA(P3y,Y5)),Gl=VX(kr,VA(VN(P3y),Y4)),S2=VX(t29,X2),s23u_X1=VX(S2,dX),s23u_Y0=VX(S2,R0),S3=VX(s23u_Y0,dY),R22_Xh=VX(s0,Ch),c23x_Xh=VA(VX(Ch,u22_X),n0),R22_Xl=VX(s1,Cl),c23x_Xl=VA(VX(Cl,u22_X),n1),R22_Yh=VX(s1,Dh),c23x_Yh=VA(VN(VX(Dh,u22_X)),n1),R22_Yl=VX(s0,Dl),c23x_Yl=VA(VN(VX(Dl,u22_X)),n0),Sh=VN(VO(VO(Eh,Fh),VX(VX(S2,c23x_Xh),VA(w_n0,R22_Xh)))),Sl=VN(VO(VO(El,Fl),VX(VX(VX(s23u_X1,rb1_hl),c23x_Xl),VA(x_n0,R22_Xl)))),Th=VN(VO(VO(Ej,Gh),VX(VX(S3,c23x_Yh),VA(w_n0,R22_Yh)))),Tl=VN(VO(VO(bd18_Yl,Gl),VX(VX(VX(s23u_Y0,rb1_hl),c23x_Yl),VA(x_n0,R22_Yl))));FIN(SI,RH,RL,b9,ub);}
#define _HC_BODYR2(V,VT,SV,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP) if(!pb){_HCB0R(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP,_HFR_##V)}else{_HCB1R(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP,_HFR_##V)}
#define _HFR_u24(SI,RH,RL,B9,UB) _HFR(u24,SI,RH,RL,B9,UB)
#define _HFR_u16(SI,RH,RL,B9,UB) _HFR(u16,SI,RH,RL,B9,UB)
#define _HFR_u12(SI,RH,RL,B9,UB) _HFR(u12,SI,RH,RL,B9,UB)
#define _HFR_u8(SI,RH,RL,B9,UB)  _HFR(u8,SI,RH,RL,B9,UB)
#define _HFR_u6(SI,RH,RL,B9,UB)  _HFR(u6,SI,RH,RL,B9,UB)
#define _HFR_u4(SI,RH,RL,B9,UB)  _HFR(u4,SI,RH,RL,B9,UB)
#define _HFR_u2(SI,RH,RL,B9,UB)  _HFR(u2,SI,RH,RL,B9,UB)
#define _HC_BODYR21(V,VT,SV,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP) {VT Sh,Sl,Th,Tl,R22_Xh,R22_Xl,R22_Yh,R22_Yl,c23x_Xh,c23x_Xl,c23x_Yh,c23x_Yl,u11_X,u11_Y,u12_X,u12_Y,u22_X,u22_Y,u23_X,u23_Y,A3h,A3l,B3h,B3l,A4h,A4l,B4h,B4l,X2,X3,X4,X5,Y2,Y3,Y4,Y5;if(!pb)_HCS0(VT,VX,VA,VO,VN,VB)else _HCS1(VT,VX,VA,VO,VN,VB)_HFR2(V,SI,RH,RL,b9,ub);}
#define _HC_BODYR1(V,VT,SV,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP) {VT Sh,Sl,Th,Tl,R22_Xh,R22_Xl,R22_Yh,R22_Yl,c23x_Xh,c23x_Xl,c23x_Yh,c23x_Yl,u11_X,u11_Y,u12_X,u12_Y,u22_X,u22_Y,u23_X,u23_Y,A3h,A3l,B3h,B3l,A4h,A4l,B4h,B4l,X2,X3,X4,X5,Y2,Y3,Y4,Y5;if(!pb)_HCS0(VT,VX,VA,VO,VN,VB)else _HCS1(VT,VX,VA,VO,VN,VB)_HFR(V,SI,RH,RL,b9,ub);}
#define _HC_BODY2(VT,SV,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP) if(!pb)_HCB0(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP)else _HCB1(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP)
#define _HC_BODY1(VT,SV,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP) {VT Sh,Sl,Th,Tl,R22_Xh,R22_Xl,R22_Yh,R22_Yl,c23x_Xh,c23x_Xl,c23x_Yh,c23x_Yl,u11_X,u11_Y,u12_X,u12_Y,u22_X,u22_Y,u23_X,u23_Y,A3h,A3l,B3h,B3l,A4h,A4l,B4h,B4l,X2,X3,X4,X5,Y2,Y3,Y4,Y5;if(!pb)_HCS0(VT,VX,VA,VO,VN,VB)else _HCS1(VT,VX,VA,VO,VN,VB)_HF(SI,RH,RL,b9,ub)}
#define _HC(VT,SV,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP,BODY) do{ \
h930_rbit_t rh=h930_prep_rbits((RH)),rl=h930_prep_rbits((RL)); \
u1 r10b=(u1)(((RH)>>10)&1),r11b=rh.r11,r12b=rh.r12,r13b=rh.r13; \
VT r10=VB(r10b),r11=VB(r11b),r12=VB(r12b),r13=VB(r13b),r15=VB(AP##r15),r16=VB(AP##r16),r17=VB(AP##r17),kk=VB(x1(r10b,r11b)),kl=VB(x1(r11b,r12b)),km=VB(x1(r12b,r13b)),w_n0=VB(rh.nr0),x_n0=VB(rl.nr0),rb1_hl=VB(x1(rh.rb1,rl.rb1)),b_j4=VX(VX(b_t3,VB(rh.rb1)),s_u90),u2=u2_w,u3=u3_w,u4=u4_w,u59=BP##u59,u6=u6_w,u7=u7_w; \
VT j9=VX(s_k8,r10),jb=VX(j9,b_jf),ka=VX(r10,b_jf),k0=VX(kk,VA(j9,ka)),k2=VX(k0,ka),k4=VX(b_t2,VX(s_k8,k0)),k6=VX(VN(k4),ka),ja=VX(s_k9,r10),jc=VX(ja,b_jg),kb=VX(r10,b_jg),k1=VX(kk,VA(ja,kb)),k3=VX(k1,kb),k5=VX(b_t2,VX(s_k9,k1)),k7=VX(VN(k5),kb); \
VT q6=VX(VX(s_kv_u7,jb),BP##q4),q7=VX(VX(VN(s_kv_u7),jc),BP##q5),P1p=VX(r11,BP##U1p),P2p=VX(r12,BP##U0p),u19=s_u19,t4=b_t4,t5=s_t5,c7p=BP##c7p,kn=BP##kn,kw=s_kw,kx=s_kx,j6=s_j6,j7=s_j7,p15_s=BP##p15s,j6_p15=VX(j6,p15_s),P17_s=BP##P17s,U2p=BP##U2p,U3p=BP##U3p,U1p=BP##U1p,U0p=BP##U0p; \
u8 jj=3u;u1 pb=0u;while((u1)(jj&1)){u1 ub=x1(AP##r14,pb);VT f25p=SV(pb,BP##f251,BP##f250),u14=VB(ub),j1=SV(pb,VN(AP##q0),AP##q0),j2=SV(pb,VN(BP##q1),BP##q1),z19fl=SV(pb,AP##q21,AP##q2),u15=SV(pb,BP##u5q,BP##u5p),z20_0=SV(pb,BP##z0p1,BP##z0p),u16v=SV(pb,BP##u6q,BP##u6p),p16=SV(pb,BP##p6q,BP##p6p),ks=SV(pb,VN(BP##ksp),BP##ksp); \
u8 jk=3u;u1 b9=0u;while((u1)(jk&1)){VT t29=SV(b9,VN(b_j4),b_j4),u20=SV(b9,VN(s_u00),s_u00),u13p=SV(b9,VN(s_kv),s_kv),u30=SV(b9,VN(s_j5),s_j5),z20=SV(b9,VN(z20_0),z20_0),uA0=SV(b9,s_k9,s_k8),uA1=VN(uA0),R0=SV(b9,k1,k0),R1=SV(b9,k3,k2),dc11=SV(b9,kb,ka),s0=SV(b9,k5,k4),s1=SV(b9,k7,k6),n0=VN(s0),n1=VN(s1),P21=SV(b9,AP##P211,AP##P210),ki=SV(b9,BP##q5,BP##q4),kj=SV(b9,q7,q6),j0=VA(P21,u14),z21_h0=VX(ki,j0),z21_l0=VN(z21_h0),u17_h=VX(kj,j0),p17_h=VX(r17,u17_h),crw=VX(SV(b9,s_kf,s_ke),u17_h),cX=SV(pb,VN(crw),crw),kq=VX(r13,cX),kr=VN(kq); \
VT kcd=SV(b9,BP##kd,BP##kc),Ch=SV(pb,SV(b9,BP##Ch11,BP##Ch10),SV(b9,BP##Ch01,BP##Ch00)),Dh=SV(pb,SV(b9,BP##Dh11,BP##Dh10),SV(b9,BP##Dh01,BP##Dh00)),Cl=VX(Ch,VN(kcd)),Dl=VX(Dh,kcd); \
BODY \
b9=not1(b9);jk>>=1;}pb=not1(pb);jj>>=1;}}while(0)
#define _H7AD(P,HT) HT P##q0,P##q1,P##kc,P##p18,P##ksp,P##p19,P##u59,P##P20,P##p00,P##ky,P##rc20,P##kg,P##P210,P##q4,P##q2,P##q3,P##z0p,P##z0p1,P##q21,P##Ch0,P##Dh0,P##Ch1,P##Dh1;u1 P##r14,P##r15,P##r16,P##r17;
#define _H7AF(HI,AP,BP,BX,D) do{ \
D##q0=AP##hq0;D##q1=HI(BP##q1);D##kc=HI(AP##kc);D##p18=AP##hp18;D##ksp=BX##hksp;D##p19=HI(BX##p19);D##u59=HI(BP##u59);D##P20=HI(BX##P20);D##p00=HI(BX##p00);D##ky=HI(BX##ky);D##rc20=HI(BX##rc20);D##kg=HI(BX##kg);D##P210=HI(AP##P210);D##q4=HI(BP##q4);D##q2=HI(AP##q2);D##q3=HI(BX##q3);D##z0p=HI(BP##z0p);D##z0p1=HI(BP##z0p1);D##q21=HI(AP##q21);D##Ch0=HI(BP##Ch00);D##Dh0=HI(BP##Dh00);D##Ch1=HI(BP##Ch10);D##Dh1=HI(BP##Dh10);D##r14=AP##r14;D##r15=AP##r15;D##r16=AP##r16;D##r17=AP##r17;}while(0)
#define _H7AC(H,HT,HX,HA,HN,HB,RH7,D) do{ \
D##r14=(u1)(((RH7)>>14)&1);D##r15=(u1)(((RH7)>>15)&1);D##r16=(u1)(((RH7)>>16)&1);D##r17=(u1)(((RH7)>>17)&1); \
u1 _r18=(u1)(((RH7)>>18)&1),_r19=(u1)(((RH7)>>19)&1),_r20=(u1)(((RH7)>>20)&1),_r21=(u1)(((RH7)>>21)&1); \
HT _r14v=HB(D##r14),_r17v=HB(D##r17),_r18v=HB(_r18),_r19v=HB(_r19),_r20v=HB(_r20),_r21v=HB(_r21); \
D##q0=HX(s_h18,_r14v);D##q1=HX(p_z7,_r14v);D##kc=HX(_r21v,s_pb20);D##p18=HX(_r18v,s_h18); \
D##p19=HX(_r19v,HN(s_h19));HT _c8u=HX(b_hj8,_r18v),_c9u=HX(_r18v,HA(D##p18,HX(_r18v,_c8u))),_c0u=HX(_r19v,HA(D##p19,HX(_r19v,_c9u))); \
D##ksp=HX(_r17v,HX(_c8u,_r14v));D##u59=HX(p_u5,HX(D##p19,_c9u));D##P20=HA(D##p18,D##p19);D##p00=HX(_r20v,s_pu200);D##ky=HX(D##p00,_c0u);D##rc20=HX(_r20v,_c0u);D##kg=HX(_r20v,HA(D##p00,D##rc20));D##P210=HA(D##P20,D##p00);D##q4=HX(D##kc,D##kg);D##q2=HA(D##p18,_r14v);D##q3=HA(D##P20,_r14v);D##z0p=HX(D##ky,D##q3);D##z0p1=HX(D##z0p,D##P20);D##q21=HX(D##q2,D##p18); \
HT _rc0=HX(_r21v,HX(D##kg,HA(D##P210,_r14v))),_rc1=HX(_rc0,D##P210); \
D##Ch0=HX(_r21v,HA(D##kc,_rc0));D##Dh0=HX(D##Ch0,_rc0);D##Ch1=HX(_r21v,HA(D##kc,_rc1));D##Dh1=HX(D##Ch1,_rc1);}while(0)
#define _H7BD(P,HT) HT P##u5p,P##u6p,P##f250,P##f251,P##p6p,P##c7p,P##kn,P##U2p,P##U3p,P##U1p,P##U0p,P##u5q,P##u6q,P##p6q,P##p15s,P##P17s;
#define _H7B0(H,HT,HX,HA,HN,HB,RH7) \
HT b7_cz9=HX(b_pcz9l,HN(b_pp8l)),b7_r9=HB((u1)(((RH7)>>9)&1)),b7_p90=HX(s_pu90,b7_r9),b7_z90=HX(b7_p90,b7_cz9),b7_jf=HX(b7_r9,HA(b7_p90,HX(b7_r9,b7_cz9))),b7_kxz9=HX(HN(s_hkx),b7_z90),b7_kt=HX(b7_kxz9,p_u6),b7_t4=HX(b7_kxz9,s_pu200);
#define _H7BC(H,HT,HX,HA,HO,HN,HB,A7,B7) do{ \
HT _r16=HB(A7##r16),_jh=HB(x1(A7##r15,A7##r14)),_ji=HB(a1(A7##r14,A7##r15)); \
B7##u5p=HX(HX(b_pkwz8l,A7##u59),A7##q2);B7##u6p=HX(b7_kt,A7##z0p);B7##p6p=HX(_r16,B7##u6p); \
HT _z5p=HX(B7##u5p,_jh),_c6p=HO(_ji,HA(B7##u5p,_jh)),_z6p=HX(B7##p6p,_c6p); \
B7##c7p=HX(_r16,HA(B7##p6p,HX(_r16,_c6p)));B7##kn=HX(HB(A7##r17),B7##c7p); \
B7##U2p=HX(s_hj6,_z5p);B7##U3p=HX(HN(s_hj7),_z6p);B7##U1p=HX(B7##U2p,s_hkw);B7##U0p=HX(B7##U3p,HN(s_hkx));HT _fu=HX(p_u1,A7##u59);B7##f250=HX(HX(_fu,HX(A7##q0,A7##q2)),HX(HX(B7##U1p,B7##U0p),HX(B7##U2p,B7##U3p)));B7##f251=HX(HX(_fu,HX(HN(A7##q0),A7##q21)),HX(s_hkw,HN(s_hkx))); \
B7##u5q=HX(B7##u5p,A7##p18);B7##u6q=HX(B7##u6p,A7##P20);B7##p6q=HX(_r16,B7##u6q);B7##p15s=HX(HB(A7##r15),B7##u5q);B7##P17s=HA(B7##p15s,B7##p6q);}while(0)
#define _H7C(H,HT,SV,HX,HA,HO,HN,HB,SI,RH7,RL7,A7,B7,BODY) do{ \
h930_rbit_t rh=h930_prep_rbits((RH7)),rl=h930_prep_rbits((RL7)); \
u1 r10b=(u1)(((RH7)>>10)&1),r11b=rh.r11,r12b=rh.r12,r13b=rh.r13,b9=0u; \
HT r10=HB(r10b),r11=HB(r11b),r12=HB(r12b),r13=HB(r13b),r15=HB(A7##r15),r16=HB(A7##r16),r17=HB(A7##r17),kk=HB(x1(r10b,r11b)),kl=HB(x1(r11b,r12b)),km=HB(x1(r12b,r13b)),w_n0=HB(rh.nr0),x_n0=HB(rl.nr0),rb1_hl=HB(x1(rh.rb1,rl.rb1)),u2=p_u2,u3=p_u3,u4=p_u4,u59=A7##u59,u6=p_u6,u7=p_u7; \
HT j9=HX(s_pk8,r10),jb=HX(j9,b7_jf),ka=HX(r10,b7_jf),k0=HX(kk,HA(j9,ka)),k2=HX(k0,ka),k4=HX(HN(b_ht22),HX(s_pk8,k0)),k6=HX(HN(k4),ka),q6=HX(HX(s_pkv_u7,jb),A7##q4),P1p=HX(r11,B7##U1p),P2p=HX(r12,B7##U0p),u19=HN(s_h19),t4=b7_t4,t5=s_ht25,c7p=B7##c7p,kn=B7##kn,kw=s_hkw,kx=HN(s_hkx),j6=s_hj6,j7=HN(s_hj7),p15_s=B7##p15s,j6_p15=HX(j6,p15_s),P17_s=B7##P17s,U2p=B7##U2p,U3p=B7##U3p,U1p=B7##U1p,U0p=B7##U0p,uA0=s_pk8,uA1=HN(uA0),R0=k0,R1=k2,dc11=ka,s0=k4,s1=k6,n0=HN(s0),n1=HN(s1),t29=HX(HX(b_pts23l,HB(rh.rb1)),s_pu90),u20=s_pu200,u13p=s_pkv,u30=s_pj5; \
u8 jj=3u;u1 pb=0u;while((u1)(jj&1)){u1 ub=x1(A7##r14,pb);HT f25p=SV(pb,B7##f251,B7##f250),u14=HB(ub),j1=SV(pb,HN(A7##q0),A7##q0),j2=SV(pb,HN(A7##q1),A7##q1),z19fl=SV(pb,A7##q21,A7##q2),u15=SV(pb,B7##u5q,B7##u5p),z20=SV(pb,A7##z0p1,A7##z0p),u16v=SV(pb,B7##u6q,B7##u6p),p16=SV(pb,B7##p6q,B7##p6p),ks=SV(pb,HN(A7##ksp),A7##ksp),j0=HA(A7##P210,u14),z21_h0=HX(A7##q4,j0),z21_l0=HN(z21_h0),u17_h=HX(q6,j0),p17_h=HX(r17,u17_h),crw=HX(s_pke,u17_h),cX=SV(pb,HN(crw),crw),kq=HX(r13,cX),kr=HN(kq),Ch=SV(pb,A7##Ch1,A7##Ch0),Dh=SV(pb,A7##Dh1,A7##Dh0),Cl=HX(Ch,HN(A7##kc)),Dl=HX(Dh,A7##kc); \
BODY \
pb=not1(pb);jj>>=1;}}while(0)
LOCAL_NOINLINE u1 h932_s2_grp_f9_0(void){u32 cw2=S2C_cw2,cn2=S2C_cn2_0;u32 r_a8_0=k1_sub_38602a8f(cn2);{u1 sc0=(u1)(cw2&1),sc1=(u1)((cw2>>1)&1),sc2=(u1)((cw2>>2)&1),sc3=(u1)((cw2>>3)&1),sc4=(u1)((cw2>>4)&1),sc5=(u1)((cw2>>5)&1),sc6=(u1)((cw2>>6)&1),sc7=(u1)((cw2>>7)&1),sc8=(u1)((cw2>>8)&1);u1 v1=sc0,k2=0u;u1 v3=not1(sc0),k4=sc0;_UX(v5,k6,sc1,k2)_UX(v7,k8,sc1,k4)_UX(v9,k10,sc2,k6)_UX(v11,k12,sc2,k8)_UN(v13,k14,sc2,k8)_UX(v15,k16,sc3,k14)_UN(v17,k18,sc3,k10)_UN(v19,k20,sc3,k12)_UX(v21,k22,sc4,k16)_UX(v23,k24,sc4,k18)_UX(v25,k26,sc4,k20)_UN(v27,k28,sc4,k16)_UN(v29,k30,sc4,k18)_UN(v31,k32,sc4,k20)_UX(v33,k34,sc5,k22)_UX(v35,k36,sc5,k24)_UX(v37,k38,sc5,k26)_UX(v39,k40,sc5,k28)_UX(v41,k42,sc5,k30)_UX(v43,k44,sc5,k32)_UN(v45,k46,sc5,k22)_UN(v47,k48,sc5,k24)_UN(v49,k50,sc5,k26)_UN(v51,k52,sc5,k28)_UN(v53,k54,sc5,k30)_UN(v55,k56,sc5,k32)_UN(v57,k58,sc6,k34)_UN(v59,k60,sc6,k36)_UN(v61,k62,sc6,k38)_UN(v63,k64,sc6,k40)_UN(v65,k66,sc6,k42)_UN(v67,k68,sc6,k44)_UN(v69,k70,sc6,k46)_UN(v71,k72,sc6,k48)_UN(v73,k74,sc6,k50)_UN(v75,k76,sc6,k52)_UN(v77,k78,sc6,k54)_UN(v79,k80,sc6,k56)_UX(v81,k82,sc7,k58)_U8(l83,m84,h85,n86,sc8,k82)_UX(v87,k88,sc7,k60)_U8(l89,m90,h91,n92,sc8,k88)_UX(v93,k94,sc7,k62)_U8(l95,m96,h97,n98,sc8,k94)_UX(v99,k100,sc7,k64)_U8(l101,m102,h103,n104,sc8,k100)_UX(v105,k106,sc7,k66)_U8(l107,m108,h109,n110,sc8,k106)_UX(v111,k112,sc7,k68)_U8(l113,m114,h115,n116,sc8,k112)_UX(v117,k118,sc7,k70)_U8(l119,m120,h121,n122,sc8,k118)_UX(v123,k124,sc7,k72)_U8(l125,m126,h127,n128,sc8,k124)_UX(v129,k130,sc7,k74)_U8(l131,m132,h133,n134,sc8,k130)_UX(v135,k136,sc7,k76)_U8(l137,m138,h139,n140,sc8,k136)_UX(v141,k142,sc7,k78)_U8(l143,m144,h145,n146,sc8,k142)_UX(v147,k148,sc7,k80)_U8(l149,m150,h151,n152,sc8,k148)u4_t p_u0={v3,v3,v3,v3},p_u1={v7,v7,v7,v7},p_u2={v11,v11,v11,v11},p_u3={v19,v19,v19,v19},p_u4={v25,v31,v25,v31},p_u5={v37,v43,v49,v55},p_u6={v61,v67,v73,v79},p_u7={v93,v111,v129,v147},p_u8_lo={l95,l113,l131,l149},p_cy9_lo={m96,m114,m132,m150},p_cy9_hi={n98,n116,n134,n152};u4_t p_u8l=p_u8_lo;u8_t u0_w=_DP8(p_u0),u1v_w=_DP8(p_u1),u2_w=_DP8(p_u2),u3_w=_DP8(p_u3),u4_w=_DP8(p_u4),u5_w=_DP8(p_u5),u6_w=_DP8(p_u6),u7_w=_DP8(p_u7),cy9=u8_join4_t(p_cy9_lo,p_cy9_hi);for(u8 oi=0u;oi<18u;oi=add8(oi,1u)){S2C_oi=oi;u32 b0=h941_da_o_at(oi),r_b=add32(r_a8_0,b0),cp_b=add32(S2C_cp0,b0);u1 sr0=(u1)(r_b&1),sr1=(u1)((r_b>>1)&1),sr2=(u1)((r_b>>2)&1),sr3=(u1)((r_b>>3)&1),sr4=(u1)((r_b>>4)&1),sr5=(u1)((r_b>>5)&1),sr6=(u1)((r_b>>6)&1);u1 z153=x1(v1,sr0),w154=a1(v1,sr0);(void)z153;u1 z155=x1(v3,sr0),w156=a1(v3,sr0);_ZF(q159,z157,w158,v5,sr1,w154)_ZF(q162,z160,w161,v7,sr1,w156)_ZF(q165,z163,w164,v9,sr2,w158)_ZF(q168,z166,w167,v11,sr2,w161)_ZF(q171,z169,w170,v13,sr2,w161)_ZF(q174,z172,w173,v15,sr3,w170)_ZF(q177,z175,w176,v17,sr3,w164)_ZF(q180,z178,w179,v19,sr3,w167)_ZF(q183,z181,w182,v21,sr4,w173)_ZF(q186,z184,w185,v23,sr4,w176)_ZF(q189,z187,w188,v25,sr4,w179)_ZF(q192,z190,w191,v27,sr4,w173)_ZF(q195,z193,w194,v29,sr4,w176)_ZF(q198,z196,w197,v31,sr4,w179)_ZF(q201,z199,w200,v33,sr5,w182)_ZF(q204,z202,w203,v35,sr5,w185)_ZF(q207,z205,w206,v37,sr5,w188)_ZF(q210,z208,w209,v39,sr5,w191)_ZF(q213,z211,w212,v41,sr5,w194)_ZF(q216,z214,w215,v43,sr5,w197)_ZF(q219,z217,w218,v45,sr5,w182)_ZF(q222,z220,w221,v47,sr5,w185)_ZF(q225,z223,w224,v49,sr5,w188)_ZF(q228,z226,w227,v51,sr5,w191)_ZF(q231,z229,w230,v53,sr5,w194)_ZF(q234,z232,w233,v55,sr5,w197)_ZF(q237,z235,w236,v57,sr6,w200)_ZF(q240,z238,w239,v59,sr6,w203)_ZF(q243,z241,w242,v61,sr6,w206)_ZF(q246,z244,w245,v63,sr6,w209)_ZF(q249,z247,w248,v65,sr6,w212)_ZF(q252,z250,w251,v67,sr6,w215)_ZF(q255,z253,w254,v69,sr6,w218)_ZF(q258,z256,w257,v71,sr6,w221)_ZF(q261,z259,w260,v73,sr6,w224)_ZF(q264,z262,w263,v75,sr6,w227)_ZF(q267,z265,w266,v77,sr6,w230)_ZF(q270,z268,w269,v79,sr6,w233)u4_t p_z0={z155,z155,z155,z155},p_z1={z160,z160,z160,z160},p_z2={z166,z166,z166,z166},p_z3={z178,z178,z178,z178},p_z4={z187,z196,z187,z196},p_z5={z205,z214,z223,z232},p_z6={z241,z250,z259,z268};u8_t z2_w=_DP8(p_z2),z6_w=_DP8(p_z6);_HS0(u8_t,u8_x,u8_a,u8_o,u8_b,u4,u4_t,_DP8,u8_hi4_t,u8_jn4_t,cw2)_HA1D(a_,u8_t)_HA1F(a_,u8_t,u4_t)_HA1C(a_,u8_x,u8_a,u8_b,u4,u4_t,_DP8,r_b);u1 ob7=(u1)((r_b>>7)&1),ob8=(u1)((r_b>>8)&1),ob9=(u1)((r_b>>9)&1),ob10=(u1)((r_b>>10)&1),ob11=(u1)((r_b>>11)&1),ob12=(u1)((r_b>>12)&1),ob13=(u1)((r_b>>13)&1);u1 c14o=a1(a1(ob7,ob8),a1(a1(ob9,ob10),a1(a1(ob11,ob12),ob13)));u8 ot_r=3u;u1 ot=0u;while((u1)(ot_r&1)){S2C_ot=ot;u32 r_o=k1_add_80c(r_b,ot),cp_o=k1_add_80c(cp_b,ot);if(ot){if(c14o){DEC_CAP_LFSR5(R7_F0,return 1u);STAT_INC(r7_hits);_HA1C(a_,u8_x,u8_a,u8_b,u4,u4_t,_DP8,r_o);}}u1 sr7=(u1)((r_o>>7)&1);_ZF(q273,z271,w272,v81,sr7,w236)_ZF(q276,z274,w275,v87,sr7,w239)_ZF(q279,z277,w278,v93,sr7,w242)_ZF(q282,z280,w281,v99,sr7,w245)_ZF(q285,z283,w284,v105,sr7,w248)_ZF(q288,z286,w287,v111,sr7,w251)_ZF(q291,z289,w290,v117,sr7,w254)_ZF(q294,z292,w293,v123,sr7,w257)_ZF(q297,z295,w296,v129,sr7,w260)_ZF(q300,z298,w299,v135,sr7,w263)_ZF(q303,z301,w302,v141,sr7,w266)_ZF(q306,z304,w305,v147,sr7,w269)u4_t p_z7={z277,z286,z295,z304},p_cz={w278,w287,w296,w305};_HB0(u8_t,u8_x,u8_a,u8_b,u4,u4_t,_DP8,u8_lo4_t,u8_jn4_t,r_o)_HB1D(b_,u8_t)_HB1X(bx_,u8_t,u4_t)_HB1C(b_,u8_t,selectu8,u8_x,u8_a,u8_o,u8_n,u8_b,u4,u4_t,_DP8,r_o,a_,_HS7(bx_,u8_t,u4_t));_HA1D(w_,u8_t)w_q0=a_q0;w_q2=a_q2;w_q21=a_q21;w_P210=a_P210;w_P211=a_P211;w_r14=a_r14;w_r15=a_r15;w_r16=a_r16;w_r17=a_r17;u1 t10=(u1)((r_o>>10)&1),t11=(u1)((r_o>>11)&1),t12=(u1)((r_o>>12)&1),t13=(u1)((r_o>>13)&1);u1 c14q=a1(a1(t10,t11),a1(t12,t13));u32 r7_0=k1_add_300(r_o);u1 e8=(u1)((r_o>>8)&1),e9=(u1)((r_o>>9)&1),c14_7=a1(a1(t13,t12),a1(t11,a1(t10,o1(e9,e8))));u1 q10=(u1)((r7_0>>10)&1),q11=(u1)((r7_0>>11)&1),q12=(u1)((r7_0>>12)&1),q13=(u1)((r7_0>>13)&1);u1 c14q7=a1(a1(q10,q11),a1(q12,q13));_H7B0(u4,u4_t,u4_x,u4_a,u4_n,u4_b,r7_0)_H7AD(A7_,u4_t)_H7BD(B7_,u4_t)_H7AF(u8_hi4_t,a_,b_,bx_,A7_);if(c14_7){DEC_CAP_LFSR5(R8_F0,return 1u);STAT_INC(r8_hits);_H7AC(u4,u4_t,u4_x,u4_a,u4_n,u4_b,r7_0,A7_);}_H7BC(u4,u4_t,u4_x,u4_a,u4_o,u4_n,u4_b,A7_,B7_);u8 dt_r=3u;u1 dt=0u;while((u1)(dt_r&1)){S2C_dt=dt;u32 r_c=k1_add_08000400c(r_o,dt),r_cl=k1_sub_p2_21(r_c),r7_c=k1_add_08000400c(r7_0,dt),r7_l=k1_sub_p2_21(r7_c),cp_c=k1_add_08000400c(cp_o,dt);if(dt){if(c14q){DEC_CAP_LFSR5(R10_F0,return 1u);STAT_INC(r10_hits);_HA1S(w_,u8_t,u8_x,u8_a,u8_b,u4,u4_t,_DP8,r_c);_HB1C(b_,u8_t,selectu8,u8_x,u8_a,u8_o,u8_n,u8_b,u4,u4_t,_DP8,r_c,w_,);}}_HC(u8_t,selectu8,u8_x,u8_a,u8_o,u8_n,u8_b,0,r_c,r_cl,w_,b_,_HC_BODYR21(u8,u8_t,selectu8,u8_x,u8_a,u8_o,u8_n,u8_b,0,r_c,r_cl,w_,b_));if(dt){if(c14q7){DEC_CAP_LFSR5(R10_F0B,return 1u);STAT_INC(r10b_hits);_H7AC(u4,u4_t,u4_x,u4_a,u4_n,u4_b,r7_c,A7_);_H7BC(u4,u4_t,u4_x,u4_a,u4_o,u4_n,u4_b,A7_,B7_);}}_H7C(u4,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,2,r7_c,r7_l,A7_,B7_,_HC_BODYR21(u4,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,2,r7_c,r7_l,A7_,B7_));dt=not1(dt);dt_r>>=1;}ot=not1(ot);ot_r>>=1;}}}return 0u;}
LOCAL_NOINLINE u1 h932_s2_grp_f9_1(void){u32 cw2=S2C_cw2,cn2=S2C_cn2_0;u32 r_a8_0=k1_sub_38602a8f(cn2);{u1 sc0=(u1)(cw2&1),sc1=(u1)((cw2>>1)&1),sc2=(u1)((cw2>>2)&1),sc3=(u1)((cw2>>3)&1),sc4=(u1)((cw2>>4)&1),sc5=(u1)((cw2>>5)&1),sc6=(u1)((cw2>>6)&1),sc7=(u1)((cw2>>7)&1),sc8=(u1)((cw2>>8)&1);u1 v1=sc0,k2=0u;u1 v3=not1(sc0),k4=sc0;_UX(v5,k6,sc1,k2)_UX(v7,k8,sc1,k4)_UX(v9,k10,sc2,k6)_UX(v11,k12,sc2,k8)_UN(v13,k14,sc2,k8)_UX(v15,k16,sc3,k14)_UN(v17,k18,sc3,k10)_UN(v19,k20,sc3,k12)_UX(v21,k22,sc4,k16)_UX(v23,k24,sc4,k18)_UX(v25,k26,sc4,k20)_UN(v27,k28,sc5,k22)_UN(v29,k30,sc5,k24)_UN(v31,k32,sc5,k26)_UX(v33,k34,sc6,k28)_UX(v35,k36,sc6,k30)_UX(v37,k38,sc6,k32)_UN(v39,k40,sc6,k28)_UN(v41,k42,sc6,k30)_UN(v43,k44,sc6,k32)_UX(v45,k46,sc7,k34)_U8(l47,m48,h49,n50,sc8,k46)_UX(v51,k52,sc7,k36)_U8(l53,m54,h55,n56,sc8,k52)_UX(v57,k58,sc7,k38)_U8(l59,m60,h61,n62,sc8,k58)_UX(v63,k64,sc7,k40)_U8(l65,m66,h67,n68,sc8,k64)_UX(v69,k70,sc7,k42)_U8(l71,m72,h73,n74,sc8,k70)_UX(v75,k76,sc7,k44)_U8(l77,m78,h79,n80,sc8,k76)u2_t p_u0={v3,v3},p_u1={v7,v7},p_u2={v11,v11},p_u3={v19,v19},p_u4={v25,v25},p_u5={v31,v31},p_u6={v37,v43},p_u7={v57,v75},p_u8_lo={l59,l77},p_cy9_lo={m60,m78},p_cy9_hi={n62,n80};u2_t p_u8l=p_u8_lo;u4_t u0_w=_DP4(p_u0),u1v_w=_DP4(p_u1),u2_w=_DP4(p_u2),u3_w=_DP4(p_u3),u4_w=_DP4(p_u4),u5_w=_DP4(p_u5),u6_w=_DP4(p_u6),u7_w=_DP4(p_u7),cy9=u4_join2_t(p_cy9_lo,p_cy9_hi);for(u8 oi=0u;oi<18u;oi=add8(oi,1u)){S2C_oi=oi;u32 b0=h941_da_o_at(oi),r_b=k1_add_20(add32(r_a8_0,b0)),cp_b=add32(S2C_cp0,b0);u1 sr0=(u1)(r_b&1),sr1=(u1)((r_b>>1)&1),sr2=(u1)((r_b>>2)&1),sr3=(u1)((r_b>>3)&1),sr4=(u1)((r_b>>4)&1),sr5=(u1)((r_b>>5)&1),sr6=(u1)((r_b>>6)&1);u1 z81=x1(v1,sr0),w82=a1(v1,sr0);(void)z81;u1 z83=x1(v3,sr0),w84=a1(v3,sr0);_ZF(q87,z85,w86,v5,sr1,w82)_ZF(q90,z88,w89,v7,sr1,w84)_ZF(q93,z91,w92,v9,sr2,w86)_ZF(q96,z94,w95,v11,sr2,w89)_ZF(q99,z97,w98,v13,sr2,w89)_ZF(q102,z100,w101,v15,sr3,w98)_ZF(q105,z103,w104,v17,sr3,w92)_ZF(q108,z106,w107,v19,sr3,w95)_ZF(q111,z109,w110,v21,sr4,w101)_ZF(q114,z112,w113,v23,sr4,w104)_ZF(q117,z115,w116,v25,sr4,w107)_ZF(q120,z118,w119,v27,sr5,w110)_ZF(q123,z121,w122,v29,sr5,w113)_ZF(q126,z124,w125,v31,sr5,w116)_ZF(q129,z127,w128,v33,sr6,w119)_ZF(q132,z130,w131,v35,sr6,w122)_ZF(q135,z133,w134,v37,sr6,w125)_ZF(q138,z136,w137,v39,sr6,w119)_ZF(q141,z139,w140,v41,sr6,w122)_ZF(q144,z142,w143,v43,sr6,w125)u2_t p_z0={z83,z83},p_z1={z88,z88},p_z2={z94,z94},p_z3={z106,z106},p_z4={z115,z115},p_z5={z124,z124},p_z6={z133,z142};u4_t z2_w=_DP4(p_z2),z6_w=_DP4(p_z6);_HS0(u4_t,u4_x,u4_a,u4_o,u4_b,u2,u2_t,_DP4,u4_hi2_t,u4_jn2_t,cw2)_HA1D(a_,u4_t)_HA1F(a_,u4_t,u2_t)_HA1C(a_,u4_x,u4_a,u4_b,u2,u2_t,_DP4,r_b);u1 ob7=(u1)((r_b>>7)&1),ob8=(u1)((r_b>>8)&1),ob9=(u1)((r_b>>9)&1),ob10=(u1)((r_b>>10)&1),ob11=(u1)((r_b>>11)&1),ob12=(u1)((r_b>>12)&1),ob13=(u1)((r_b>>13)&1);u1 c14o=a1(a1(ob7,ob8),a1(a1(ob9,ob10),a1(a1(ob11,ob12),ob13)));u8 ot_r=3u;u1 ot=0u;while((u1)(ot_r&1)){S2C_ot=ot;u32 r_o=k1_add_80c(r_b,ot),cp_o=k1_add_80c(cp_b,ot);if(ot){if(c14o){DEC_CAP_LFSR5(R7_F1,return 1u);STAT_INC(r7_hits);_HA1C(a_,u4_x,u4_a,u4_b,u2,u2_t,_DP4,r_o);}}u1 sr7=(u1)((r_o>>7)&1);_ZF(q147,z145,w146,v45,sr7,w128)_ZF(q150,z148,w149,v51,sr7,w131)_ZF(q153,z151,w152,v57,sr7,w134)_ZF(q156,z154,w155,v63,sr7,w137)_ZF(q159,z157,w158,v69,sr7,w140)_ZF(q162,z160,w161,v75,sr7,w143)u2_t p_z7={z151,z160},p_cz={w152,w161};_HB0(u4_t,u4_x,u4_a,u4_b,u2,u2_t,_DP4,u4_lo2_t,u4_jn2_t,r_o)_HB1D(b_,u4_t)_HB1X(bx_,u4_t,u2_t)_HB1C(b_,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,u2,u2_t,_DP4,r_o,a_,_HS7(bx_,u4_t,u2_t));_HA1D(w_,u4_t)w_q0=a_q0;w_q2=a_q2;w_q21=a_q21;w_P210=a_P210;w_P211=a_P211;w_r14=a_r14;w_r15=a_r15;w_r16=a_r16;w_r17=a_r17;u1 t10=(u1)((r_o>>10)&1),t11=(u1)((r_o>>11)&1),t12=(u1)((r_o>>12)&1),t13=(u1)((r_o>>13)&1);u1 c14q=a1(a1(t10,t11),a1(t12,t13));u32 r7_0=k1_add_300(r_o);u1 e8=(u1)((r_o>>8)&1),e9=(u1)((r_o>>9)&1),c14_7=a1(a1(t13,t12),a1(t11,a1(t10,o1(e9,e8))));u1 q10=(u1)((r7_0>>10)&1),q11=(u1)((r7_0>>11)&1),q12=(u1)((r7_0>>12)&1),q13=(u1)((r7_0>>13)&1);u1 c14q7=a1(a1(q10,q11),a1(q12,q13));_H7B0(u2,u2_t,u2_x,u2_a,u2_n,u2_b,r7_0)_H7AD(A7_,u2_t)_H7BD(B7_,u2_t)_H7AF(u4_hi2_t,a_,b_,bx_,A7_);if(c14_7){DEC_CAP_LFSR5(R8_F1,return 1u);STAT_INC(r8_hits);_H7AC(u2,u2_t,u2_x,u2_a,u2_n,u2_b,r7_0,A7_);}_H7BC(u2,u2_t,u2_x,u2_a,u2_o,u2_n,u2_b,A7_,B7_);u8 dt_r=3u;u1 dt=0u;while((u1)(dt_r&1)){S2C_dt=dt;u32 r_c=k1_add_08000400c(r_o,dt),r_cl=k1_sub_p2_21(r_c),r7_c=k1_add_08000400c(r7_0,dt),r7_l=k1_sub_p2_21(r7_c),cp_c=k1_add_08000400c(cp_o,dt);if(dt){if(c14q){DEC_CAP_LFSR5(R10_F1,return 1u);STAT_INC(r10_hits);_HA1S(w_,u4_t,u4_x,u4_a,u4_b,u2,u2_t,_DP4,r_c);_HB1C(b_,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,u2,u2_t,_DP4,r_c,w_,);}}_HC(u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,4,r_c,r_cl,w_,b_,_HC_BODYR21(u4,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,4,r_c,r_cl,w_,b_));if(dt){if(c14q7){DEC_CAP_LFSR5(R10_F1B,return 1u);STAT_INC(r10b_hits);_H7AC(u2,u2_t,u2_x,u2_a,u2_n,u2_b,r7_c,A7_);_H7BC(u2,u2_t,u2_x,u2_a,u2_o,u2_n,u2_b,A7_,B7_);}}_H7C(u2,u2_t,selectu2,u2_x,u2_a,u2_o,u2_n,u2_b,6,r7_c,r7_l,A7_,B7_,_HC_BODYR21(u2,u2_t,selectu2,u2_x,u2_a,u2_o,u2_n,u2_b,6,r7_c,r7_l,A7_,B7_));dt=not1(dt);dt_r>>=1;}ot=not1(ot);ot_r>>=1;}}}return 0u;}




#undef selectu12
#undef selectu6
#undef selectu4
#undef selectu2
#undef selectu48
#undef selectu32
#undef selectu24
#undef selectu16
#undef selectu8
#undef u32_t
#undef u16_t
#undef u8_t
#undef u32_x
#undef u32_a
#undef u32_o
#undef u32_n
#undef u32_b
#undef select32_v
#undef u16_x
#undef u16_a
#undef u16_o
#undef u16_n
#undef u16_b
#undef select16_v
#undef u8_x
#undef u8_a
#undef u8_o
#undef u8_n
#undef u8_b
#undef select8_v
#undef select24_v
#undef select48_v
_AI u32 pat_wire_10a_p(u16 idx9,u8 plane){u32 pw=V86_FIXED_A_10A|(((u32)(idx9>>6)&7)<<4)|(((u32)idx9&7)<<7)|(((u32)(idx9>>3)&7)<<14);u32 pmask=(((u32)plane&1)<<31)|((((u32)plane>>1)&1)<<30);return x32(pw,pmask);}_AI u32 h930_f0_from_id6(u8 id6){u1 dtp=(u1)(id6&1);u1 d25=(u1)((id6>>1)&1);u1 d23=(u1)((id6>>2)&1);u1 d17=(u1)((id6>>3)&1);u8 m3=(u8)((id6>>4)&3);u32 f=add32(V86_F0_TWIN_0,(u32)m3<<12);f=add32(f,select32(d17,0x00020000u,0));f=add32(f,select32(d23,0x00800000u,0));f=sub32(f,select32(d25,0x02000000u,0));f=sub32(f,select32(dtp,0x70000000u,0));return a32(f,0x7fffffffu);}
LOCAL_NOINLINE u1 handle_true_claw(void){u32 u=CLAW_ARG_U,meta=CLAW_ARG_M;STAT_INC(d19_hits);u16 a0_idx9=(u16)(meta&0x1ffu);u8 cv_tag=(u8)((meta>>9)&255u);u8 plane=(u8)((meta>>17)&3u);u8 f0_id6=(u8)((meta>>20)&0x3fu);{u1 _cd=0u;GET_CV_DONE(cv_tag,_cd);if(_cd){return 0u;}}S2C_CUR_DONE=0u;u32 pw=pat_wire_10a_p(a0_idx9,plane);u32 bv=s0_c(u);if(!f9_ok(sub32(pw,bv))){return 0u;}DEC_CAP_LFSR5(F9,return 1u);STAT_INC(f9_hits);u32 bvu=sub32(bv,u);DEC_CAP_LFSR5(CLAW,return 1u);STAT_INC(claws);cv_slot_t cv;READ_CV_SLOT_LOCAL(cv_tag,cv);u32 a0s=sub32(cv.c9,pw);u32 e0s=add32(a0s,cv.ce0);u32 s0a=S0_c(a0s),mja=maj32_c(a0s,cv.cv0,cv.cv1);u32 s1e=S1_c(e0s),che=ch32_c(e0s,cv.cv4,cv.cv5);u32 sm=add32(s0a,mja);u32 smsc=add32(sm,add32(s1e,che));u32 t_sm=sub32(smsc,cv.ch0);u32 Xv=sub32(add32(pw,t_sm),C_BASE);u32 R=sub32(Xv,bvu);u32 f0_31=h930_f0_from_id6(f0_id6);if(nz32_u1(x32(a32(R,0x7fffffffu),f0_31))){return 0u;}u32 fib=R;u32 a1=add32(u,t_sm);u32 e1=sub32(add32(cv.cv2,a1),sm);u32 cw2=sub32(sub32(sub32(sub32(add32(n32(S0_c(a1)),n32(cv.cv5)),maj32_c(a1,a0s,cv.cv0)),S1_c(e1)),ch32_c(e1,e0s,cv.cv4)),0xb5c0fbcdu);u32 cp0=sub32(C_G17,u);u32 cn2_0=sub32(cp0,cw2);S2C_cw2=cw2;S2C_cn2_0=cn2_0;S2C_cp0=cp0;S2C_fib=fib;S2C_a0s=a0s;S2C_a1=a1;S2C_cv_tag=cv_tag;H939_CUR_IS_B=0u;R2_AB=0u;if(h932_s2_grp_f9_0()){return 1u;}if(S2C_CUR_DONE){return 0u;}if(h932_s2_grp_f9_1()){return 1u;}if(S2C_CUR_DONE){return 0u;}return 0u;}_AI lane41_t pack_lane41_h7(u32 y25,u1 d23_init,u1 par,u1 pl0,u16 idx9,u8 slot,u1 flp_y17,u1 mode_d25){u32 lo=(y25&0x1ffffffu)|((u32)(d23_init&1)<<25)|((u32)(par&1)<<26)|((u32)(pl0&1)<<27)|((u32)(idx9&0xfu)<<28);u8 hi=(u8)(((u8)((idx9>>4)&0x1fu))|((u8)(slot&7)<<5));u8 v=(u8)(1|((u8)(flp_y17&1)<<1)|((u8)(mode_d25&1)<<2)|(slot&248u));return(lane41_t){lo,hi,v};}_AI u16 expand_bk_mask4_to_16(u8 m){u1 m0=(u1)(m&1),m1=(u1)((m>>1)&1),m2=(u1)((m>>2)&1),m3=(u1)((m>>3)&1);return pack16_u1(m0,m0,m0,m0,m1,m1,m1,m1,m2,m2,m2,m2,m3,m3,m3,m3);}
#define UNPACK_BKT16_LO(PFX, SH) pack16_u1((u1)((PFX##_BK0.p0.lo>>(SH))&1),(u1)((PFX##_BK0.p1.lo>>(SH))&1),(u1)((PFX##_BK0.p2.lo>>(SH))&1),(u1)((PFX##_BK0.p3.lo>>(SH))&1),(u1)((PFX##_BK1.p0.lo>>(SH))&1),(u1)((PFX##_BK1.p1.lo>>(SH))&1),(u1)((PFX##_BK1.p2.lo>>(SH))&1),(u1)((PFX##_BK1.p3.lo>>(SH))&1),(u1)((PFX##_BK2.p0.lo>>(SH))&1),(u1)((PFX##_BK2.p1.lo>>(SH))&1),(u1)((PFX##_BK2.p2.lo>>(SH))&1),(u1)((PFX##_BK2.p3.lo>>(SH))&1),(u1)((PFX##_BK3.p0.lo>>(SH))&1),(u1)((PFX##_BK3.p1.lo>>(SH))&1),(u1)((PFX##_BK3.p2.lo>>(SH))&1),(u1)((PFX##_BK3.p3.lo>>(SH))&1))
#define UNPACK_BKT16_HI(PFX, SH) pack16_u1((u1)((PFX##_BK0.p0.hi>>(SH))&1),(u1)((PFX##_BK0.p1.hi>>(SH))&1),(u1)((PFX##_BK0.p2.hi>>(SH))&1),(u1)((PFX##_BK0.p3.hi>>(SH))&1),(u1)((PFX##_BK1.p0.hi>>(SH))&1),(u1)((PFX##_BK1.p1.hi>>(SH))&1),(u1)((PFX##_BK1.p2.hi>>(SH))&1),(u1)((PFX##_BK1.p3.hi>>(SH))&1),(u1)((PFX##_BK2.p0.hi>>(SH))&1),(u1)((PFX##_BK2.p1.hi>>(SH))&1),(u1)((PFX##_BK2.p2.hi>>(SH))&1),(u1)((PFX##_BK2.p3.hi>>(SH))&1),(u1)((PFX##_BK3.p0.hi>>(SH))&1),(u1)((PFX##_BK3.p1.hi>>(SH))&1),(u1)((PFX##_BK3.p2.hi>>(SH))&1),(u1)((PFX##_BK3.p3.hi>>(SH))&1))
#define UNPACK_BKT16_V(PFX) pack16_u1((u1)(PFX##_BK0.p0.v&1),(u1)(PFX##_BK0.p1.v&1),(u1)(PFX##_BK0.p2.v&1),(u1)(PFX##_BK0.p3.v&1),(u1)(PFX##_BK1.p0.v&1),(u1)(PFX##_BK1.p1.v&1),(u1)(PFX##_BK1.p2.v&1),(u1)(PFX##_BK1.p3.v&1),(u1)(PFX##_BK2.p0.v&1),(u1)(PFX##_BK2.p1.v&1),(u1)(PFX##_BK2.p2.v&1),(u1)(PFX##_BK2.p3.v&1),(u1)(PFX##_BK3.p0.v&1),(u1)(PFX##_BK3.p1.v&1),(u1)(PFX##_BK3.p2.v&1),(u1)(PFX##_BK3.p3.v&1))
#define UNPACK_BKT16_VB(PFX, SH) pack16_u1((u1)((PFX##_BK0.p0.v>>(SH))&1),(u1)((PFX##_BK0.p1.v>>(SH))&1),(u1)((PFX##_BK0.p2.v>>(SH))&1),(u1)((PFX##_BK0.p3.v>>(SH))&1),(u1)((PFX##_BK1.p0.v>>(SH))&1),(u1)((PFX##_BK1.p1.v>>(SH))&1),(u1)((PFX##_BK1.p2.v>>(SH))&1),(u1)((PFX##_BK1.p3.v>>(SH))&1),(u1)((PFX##_BK2.p0.v>>(SH))&1),(u1)((PFX##_BK2.p1.v>>(SH))&1),(u1)((PFX##_BK2.p2.v>>(SH))&1),(u1)((PFX##_BK2.p3.v>>(SH))&1),(u1)((PFX##_BK3.p0.v>>(SH))&1),(u1)((PFX##_BK3.p1.v>>(SH))&1),(u1)((PFX##_BK3.p2.v>>(SH))&1),(u1)((PFX##_BK3.p3.v>>(SH))&1))
static u32 D19_YTW;static u8 D19_BM5,D19_PAR,D19_FID,D19_CVT,D19_PL;static u16 D19_A0;LOCAL_NOINLINE_COLD u1 d19_recon_and_claw(void){u32 uv=u_recon_k5_0x58c_univ_i1(D19_YTW,D19_BM5,D19_PAR);u32 meta=((u32)D19_A0&0x1ffu)|((u32)D19_CVT<<9)|((u32)D19_PL<<17)|((u32)D19_FID<<20);CLAW_ARG_U=uv;CLAW_ARG_M=meta;return handle_true_claw();}
#define _O8(c,s) ob##c##_##s##0,ob##c##_##s##1,ob##c##_##s##2,ob##c##_##s##3,ob##c##_##s##4,ob##c##_##s##5,ob##c##_##s##6,ob##c##_##s##7
#define _O32(c) u16 ob##c##_0,ob##c##_1,ob##c##_2,ob##c##_3,ob##c##_4,ob##c##_5,ob##c##_6,ob##c##_7,ob##c##_8,ob##c##_9,_O8(c,1),ob##c##_18,ob##c##_19,_O8(c,2),ob##c##_28,ob##c##_29,ob##c##_30,ob##c##_31;
typedef struct{u16 ly0,ly1,ly2,ly3,ly4,ly5,ly6,ly7,ly8,ly9,ly13,ly14,ly15,ly16,ly18,ly19,ly20,ly21,ly22,ly23,ly24,lpar,lval;_O32(0)}h930_s3b_ctx_t;static h930_s3b_ctx_t H7_S3B;
#define _H7_OB1C(M) H7_S3B.ob0_##M
LOCAL_NOINLINE_COLD void h930_s3b_1c(void){u16 LY0=H7_S3B.ly0,LY1=H7_S3B.ly1,LY2=H7_S3B.ly2,LY3=H7_S3B.ly3,LY4=H7_S3B.ly4,LY5=H7_S3B.ly5;u16 LY6=H7_S3B.ly6,LY7=H7_S3B.ly7,LY8=H7_S3B.ly8,LY9=H7_S3B.ly9;u16 LY13=H7_S3B.ly13,LY14=H7_S3B.ly14,LY15=H7_S3B.ly15,LY16=H7_S3B.ly16;u16 LY18=H7_S3B.ly18,LY19=H7_S3B.ly19,LY20=H7_S3B.ly20,LY21=H7_S3B.ly21;u16 LY22=H7_S3B.ly22,LY23=H7_S3B.ly23,LY24=H7_S3B.ly24;u16 LPAR=H7_S3B.lpar;S3B_1C_EVAL(_H7_OB1C);}
#undef _H7_OB
typedef struct{u16 ly17,d23i,pl0,flpy;u16 la0,la1,la2,la3,la4,la5,la6,la7,la8,lc0,lc1,lc2,vb3,vb4,vb5,vb6,vb7;}h930_dr_t;static h930_dr_t H7_DR;typedef struct{u16 dy4,dy5,dy6,dy7,dy8,dy9,dy10,dy11,dy12,dy22,dy23,dy24;u16 s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15;u16 s16,s17,s18,s19,s20,s21,s22,s23,s24,s25,s26,s27,s28,s29,s30,s31;}h930_corner_t;LOCAL_NOINLINE u1 h930_drain_one_corner(u16 any,u8 m3,u1 d25,u1 dtp,h930_corner_t cv){if(!nz16_u1(any)){return 0u;}u16 dy0=H7_S3B.ly0,dy1=H7_S3B.ly1,dy2=H7_S3B.ly2,dy3=H7_S3B.ly3,dy4=cv.dy4,dy5=cv.dy5;u16 dy6=cv.dy6,dy7=cv.dy7,dy8=cv.dy8,dy9=cv.dy9,dy10=cv.dy10,dy11=cv.dy11,dy12=cv.dy12;u16 dy13=H7_S3B.ly13,dy14=H7_S3B.ly14,dy15=H7_S3B.ly15,dy16=H7_S3B.ly16,dy17=H7_DR.ly17,dy18=H7_S3B.ly18;u16 dy19=H7_S3B.ly19,dy20=H7_S3B.ly20,dy21=H7_S3B.ly21;u16 dy22=cv.dy22,dy23=cv.dy23,dy24=cv.dy24;u16 dd23=H7_DR.d23i,dpar=H7_S3B.lpar,dpl0=H7_DR.pl0,dflp=H7_DR.flpy;u16 da0=H7_DR.la0,da1=H7_DR.la1,da2=H7_DR.la2,da3=H7_DR.la3,da4=H7_DR.la4,da5=H7_DR.la5,da6=H7_DR.la6,da7=H7_DR.la7,da8=H7_DR.la8;u16 dc0=H7_DR.lc0,dc1=H7_DR.lc1,dc2=H7_DR.lc2,dvb3=H7_DR.vb3,dvb4=H7_DR.vb4,dvb5=H7_DR.vb5,dvb6=H7_DR.vb6,dvb7=H7_DR.vb7;u16 s0=cv.s0,s1=cv.s1,s2=cv.s2,s3=cv.s3,s4=cv.s4,s5=cv.s5,s6=cv.s6,s7=cv.s7;u16 s8=cv.s8,s9=cv.s9,s10=cv.s10,s11=cv.s11,s12=cv.s12,s13=cv.s13,s14=cv.s14,s15=cv.s15;u16 s16=cv.s16,s17=cv.s17,s18=cv.s18,s19=cv.s19,s20=cv.s20,s21=cv.s21,s22=cv.s22,s23=cv.s23;u16 s24=cv.s24,s25=cv.s25,s26=cv.s26,s27=cv.s27,s28=cv.s28,s29=cv.s29,s30=cv.s30,s31=cv.s31;u8 bit_rem=0x0fu;while((u1)(bit_rem&1)){u8 nib=(u8)(any&0xfu);if(nz8_u1(nib)){u8 ny0=(u8)dy0,ny1=(u8)dy1,ny2=(u8)dy2,ny3=(u8)dy3,ny4=(u8)dy4,ny5=(u8)dy5,ny6=(u8)dy6,ny7=(u8)dy7,ny8=(u8)dy8,ny9=(u8)dy9,ny10=(u8)dy10,ny11=(u8)dy11,ny12=(u8)dy12;u8 ny13=(u8)dy13,ny14=(u8)dy14,ny15=(u8)dy15,ny16=(u8)dy16,ny17=(u8)dy17,ny18=(u8)dy18,ny19=(u8)dy19,ny20=(u8)dy20,ny21=(u8)dy21,ny22=(u8)dy22,ny23=(u8)dy23,ny24=(u8)dy24;u8 nd23=(u8)dd23,npar=(u8)dpar,npl0=(u8)dpl0,nflp=(u8)dflp;u8 na0=(u8)da0,na1=(u8)da1,na2=(u8)da2,na3=(u8)da3,na4=(u8)da4,na5=(u8)da5,na6=(u8)da6,na7=(u8)da7,na8=(u8)da8;u8 nc0=(u8)dc0,nc1=(u8)dc1,nc2=(u8)dc2,nvb3=(u8)dvb3,nvb4=(u8)dvb4,nvb5=(u8)dvb5,nvb6=(u8)dvb6,nvb7=(u8)dvb7;u8 u0=(u8)s0,u1v=(u8)s1,u2=(u8)s2,u3=(u8)s3,u4=(u8)s4,u5=(u8)s5,u6=(u8)s6,u7=(u8)s7;u8 u8v=(u8)s8,u9=(u8)s9,u10=(u8)s10,u11=(u8)s11,u12=(u8)s12,u13=(u8)s13,u14=(u8)s14,u15=(u8)s15;u8 u16v=(u8)s16,u17=(u8)s17,u18=(u8)s18,u19=(u8)s19,u20=(u8)s20,u21=(u8)s21,u22=(u8)s22,u23=(u8)s23;u8 u24=(u8)s24,u25=(u8)s25,u26=(u8)s26,u27=(u8)s27,u28=(u8)s28,u29=(u8)s29,u30=(u8)s30,u31=(u8)s31;u8 sub_rem=0x0fu;while((u1)(sub_rem&1)){if((u1)(nib&1)){u32 y25=pack32_u1((u1)(ny0&1),(u1)(ny1&1),(u1)(ny2&1),(u1)(ny3&1),(u1)(ny4&1),(u1)(ny5&1),(u1)(ny6&1),(u1)(ny7&1),(u1)(ny8&1),(u1)(ny9&1),(u1)(ny10&1),(u1)(ny11&1),(u1)(ny12&1),(u1)(ny13&1),(u1)(ny14&1),(u1)(ny15&1),(u1)(ny16&1),(u1)(ny17&1),(u1)(ny18&1),(u1)(ny19&1),(u1)(ny20&1),(u1)(ny21&1),(u1)(ny22&1),(u1)(ny23&1),(u1)(ny24&1),0u,0u,0u,0u,0u,0u,0u);u1 d23i=(u1)(nd23&1),par=(u1)(npar&1),pl0=(u1)(npl0&1),flp=(u1)(nflp&1);u16 a0_v=(u16)(pack11_u1((u1)(na0&1),(u1)(na1&1),(u1)(na2&1),(u1)(na3&1),(u1)(na4&1),(u1)(na5&1),(u1)(na6&1),(u1)(na7&1),(u1)(na8&1),0u,0u)&0x1ffu);u8 cvt_v=(u8)((nc0&1)|((nc1&1)<<1)|((nc2&1)<<2)|((nvb3&1)<<3)|((nvb4&1)<<4)|((nvb5&1)<<5)|((nvb6&1)<<6)|((nvb7&1)<<7));u8 pl_v=(u8)(((u8)par<<1)|(u8)pl0);u8 qi_rem=0x0fu;u1 qi0=0u,qi1=0u;while((u1)(qi_rem&1)){u1 b0=select1(qi1,select1(qi0,(u1)(u24&1),(u1)(u16v&1)),select1(qi0,(u1)(u8v&1),(u1)(u0&1)));u1 b1=select1(qi1,select1(qi0,(u1)(u25&1),(u1)(u17&1)),select1(qi0,(u1)(u9&1),(u1)(u1v&1)));u1 b2=select1(qi1,select1(qi0,(u1)(u26&1),(u1)(u18&1)),select1(qi0,(u1)(u10&1),(u1)(u2&1)));u1 b3=select1(qi1,select1(qi0,(u1)(u27&1),(u1)(u19&1)),select1(qi0,(u1)(u11&1),(u1)(u3&1)));u1 b4=select1(qi1,select1(qi0,(u1)(u28&1),(u1)(u20&1)),select1(qi0,(u1)(u12&1),(u1)(u4&1)));u1 b5=select1(qi1,select1(qi0,(u1)(u29&1),(u1)(u21&1)),select1(qi0,(u1)(u13&1),(u1)(u5&1)));u1 b6=select1(qi1,select1(qi0,(u1)(u30&1),(u1)(u22&1)),select1(qi0,(u1)(u14&1),(u1)(u6&1)));u1 b7=select1(qi1,select1(qi0,(u1)(u31&1),(u1)(u23&1)),select1(qi0,(u1)(u15&1),(u1)(u7&1)));u1 _has=o1(o1(o1(b0,b1),o1(b2,b3)),o1(o1(b4,b5),o1(b6,b7)));while(_has){u1 _p1=b0,_p2=o1(_p1,b1),_p3=o1(_p2,b2),_p4=o1(_p3,b3),_p5=o1(_p4,b4),_p6=o1(_p5,b5),_p7=o1(_p6,b6);u1 _m2=not1(_p4);u1 _m1=o1(a1(not1(_p2),_p4),not1(_p6));u1 _m0=o1(o1(a1(not1(_p1),b1),a1(not1(_p3),b3)),o1(a1(not1(_p5),b5),not1(_p7)));b0=0u;b1=a1(b1,_p1);b2=a1(b2,_p2);b3=a1(b3,_p3);b4=a1(b4,_p4);b5=a1(b5,_p5);b6=a1(b6,_p6);b7=a1(b7,_p7);_has=o1(o1(o1(b1,b2),o1(b3,b4)),o1(o1(b5,b6),b7));u8 bm5=(u8)((u8)_m0|((u8)_m1<<1)|((u8)_m2<<2)|((u8)qi0<<3)|((u8)qi1<<4));{_ERC_BM(return 1u);STAT_INC(s15_bm_checks);u1 _b11=(u1)((y25>>11)&1),_b12=(u1)((y25>>12)&1);u1 has17=o1(_b11,_b12);u1 okC0=0u,okF0=0u,okC1=0u,okF1=0u;RU4_CASC2_Y17_PAIR_EVAL(y25,bm5,par,flp,has17,DEC_CAP_LFSR6(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC0,okF0,okC1,okF1);if(okC0){DEC_CAP_LFSR5(D19,return 1u);D19_YTW=y25;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1)|((u8)d23i<<2)|((u8)m3<<4));if(d19_recon_and_claw()){return 1u;}}if(okF0){DEC_CAP_LFSR5(D19,return 1u);D19_YTW=x32(y25,1u<<17);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1)|(1u<<2)|((u8)m3<<4));if(d19_recon_and_claw()){return 1u;}}if(o1(okC1,okF1)){u32 y25_17=(y25&0xffffe7ffu)|((u32)not1(_b11)<<11)|((u32)x1(_b12,not1(_b11))<<12);if(okC1){DEC_CAP_LFSR5(D19,return 1u);D19_YTW=y25_17;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1)|((u8)d23i<<2)|(1u<<3)|((u8)m3<<4));if(d19_recon_and_claw()){return 1u;}}if(okF1){DEC_CAP_LFSR5(D19,return 1u);D19_YTW=x32(y25_17,1u<<17);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;D19_FID=(u8)((u8)dtp|((u8)d25<<1)|(1u<<2)|(1u<<3)|((u8)m3<<4));if(d19_recon_and_claw()){return 1u;}}}}}qi1=x1(qi1,qi0);qi0=not1(qi0);qi_rem>>=1;}}nib>>=1;ny0>>=1;ny1>>=1;ny2>>=1;ny3>>=1;ny4>>=1;ny5>>=1;ny6>>=1;ny7>>=1;ny8>>=1;ny9>>=1;ny10>>=1;ny11>>=1;ny12>>=1;ny13>>=1;ny14>>=1;ny15>>=1;ny16>>=1;ny17>>=1;ny18>>=1;ny19>>=1;ny20>>=1;ny21>>=1;ny22>>=1;ny23>>=1;ny24>>=1;nd23>>=1;npar>>=1;npl0>>=1;nflp>>=1;na0>>=1;na1>>=1;na2>>=1;na3>>=1;na4>>=1;na5>>=1;na6>>=1;na7>>=1;na8>>=1;nc0>>=1;nc1>>=1;nc2>>=1;nvb3>>=1;nvb4>>=1;nvb5>>=1;nvb6>>=1;nvb7>>=1;u0>>=1;u1v>>=1;u2>>=1;u3>>=1;u4>>=1;u5>>=1;u6>>=1;u7>>=1;u8v>>=1;u9>>=1;u10>>=1;u11>>=1;u12>>=1;u13>>=1;u14>>=1;u15>>=1;u16v>>=1;u17>>=1;u18>>=1;u19>>=1;u20>>=1;u21>>=1;u22>>=1;u23>>=1;u24>>=1;u25>>=1;u26>>=1;u27>>=1;u28>>=1;u29>>=1;u30>>=1;u31>>=1;sub_rem>>=1;}}dy0>>=4;dy1>>=4;dy2>>=4;dy3>>=4;dy4>>=4;dy5>>=4;dy6>>=4;dy7>>=4;dy8>>=4;dy9>>=4;dy10>>=4;dy11>>=4;dy12>>=4;dy13>>=4;dy14>>=4;dy15>>=4;dy16>>=4;dy17>>=4;dy18>>=4;dy19>>=4;dy20>>=4;dy21>>=4;dy22>>=4;dy23>>=4;dy24>>=4;dd23>>=4;dpar>>=4;dpl0>>=4;dflp>>=4;da0>>=4;da1>>=4;da2>>=4;da3>>=4;da4>>=4;da5>>=4;da6>>=4;da7>>=4;da8>>=4;dc0>>=4;dc1>>=4;dc2>>=4;dvb3>>=4;dvb4>>=4;dvb5>>=4;dvb6>>=4;dvb7>>=4;s0>>=4;s1>>=4;s2>>=4;s3>>=4;s4>>=4;s5>>=4;s6>>=4;s7>>=4;s8>>=4;s9>>=4;s10>>=4;s11>>=4;s12>>=4;s13>>=4;s14>>=4;s15>>=4;s16>>=4;s17>>=4;s18>>=4;s19>>=4;s20>>=4;s21>>=4;s22>>=4;s23>>=4;s24>>=4;s25>>=4;s26>>=4;s27>>=4;s28>>=4;s29>>=4;s30>>=4;s31>>=4;any>>=4;bit_rem>>=1;}return 0u;}
#define H7_SEL_OB6(M) select16(is_m2,select16(dtp,H7_S3B.ob5_##M,H7_S3B.ob4_##M),select16(is_m1,select16(dtp,H7_S3B.ob3_##M,H7_S3B.ob2_##M),select16(dtp,H7_S3B.ob1_##M,H7_S3B.ob0_##M)))
#define H7_SEL_OB2(M) select16(dtp,H7_S3B.ob1_##M,H7_S3B.ob0_##M)
#define _UL(i) UNPACK_BKT16_LO(T,i)
#define _UH(i) UNPACK_BKT16_HI(T,i)
#define _S6(i) H7_SEL_OB6(i)
#define _TB(k) T_BK0=H7_##k##_BK0;T_BK1=H7_##k##_BK1;T_BK2=H7_##k##_BK2;T_BK3=H7_##k##_BK3;t_mask=H7_##k##_BK_MASK;H7_##k##_L1_B0=0u;H7_##k##_L1_B1=0u;H7_##k##_BK_MASK=0u
LOCAL_NOINLINE_COLD u1 flush_h7_u16(void){u8 sub=H7_SUB_CUR;if(!((u1)((sub>>2)&1))){if(!((u1)((sub>>1)&1))){if(CNT_FL_H7_0>=H932_CAP_FL_H7_0){STAT_INC(cap_aborts);return 1u;}CNT_FL_H7_0=add32(CNT_FL_H7_0,1u);STAT_INC(fl_h7_0);}else{if(CNT_FL_H7_1>=H932_CAP_FL_H7_1){STAT_INC(cap_aborts);return 1u;}CNT_FL_H7_1=add32(CNT_FL_H7_1,1u);STAT_INC(fl_h7_1);}}else{if(CNT_FL_H7_2>=H932_CAP_FL_H7_2){STAT_INC(cap_aborts);return 1u;}CNT_FL_H7_2=add32(CNT_FL_H7_2,1u);STAT_INC(fl_h7_2);}STAT_INC(flushes_h7);blk41x4_t T_BK0,T_BK1,T_BK2,T_BK3;u8 t_mask;if(!((u1)((sub>>2)&1))){if(!((u1)((sub>>1)&1))){if(!((u1)(sub&1))){_TB(0);}else{_TB(1);}}else{if(!((u1)(sub&1))){_TB(2);}else{_TB(3);}}}else{if(!((u1)(sub&1))){_TB(4);}else{_TB(5);}}u16 LY0=_UL(0u),LY1=_UL(1u),LY2=_UL(2u),LY3=_UL(3u);u16 LY4=_UL(4u),LY5=_UL(5u),LY6=_UL(6u),LY7=_UL(7u);u16 LY8=_UL(8u),LY9=_UL(9u),LY10=_UL(10u),LY11=_UL(11u);u16 LY12=_UL(12u),LY13=_UL(13u),LY14=_UL(14u),LY15=_UL(15u);u16 LY16=_UL(16u),LY17=_UL(17u),LY18=_UL(18u),LY19=_UL(19u);u16 LY20=_UL(20u),LY21=_UL(21u),LY22=_UL(22u),LY23=_UL(23u);u16 LY24=_UL(24u);u16 LPAR=_UL(26u);H7_DR.d23i=_UL(25u);H7_DR.pl0=_UL(27u);H7_DR.la0=_UL(28u);H7_DR.la1=_UL(29u);H7_DR.la2=_UL(30u);H7_DR.la3=_UL(31u);H7_DR.la4=_UH(0u);H7_DR.la5=_UH(1u);H7_DR.la6=_UH(2u);H7_DR.la7=_UH(3u);H7_DR.la8=_UH(4u);H7_DR.lc0=_UH(5u);H7_DR.lc1=_UH(6u);H7_DR.lc2=_UH(7u);u16 LVAL=a16(UNPACK_BKT16_V(T),expand_bk_mask4_to_16(t_mask));H7_DR.flpy=UNPACK_BKT16_VB(T,1u);(void)UNPACK_BKT16_VB(T,2u);H7_DR.vb3=UNPACK_BKT16_VB(T,3u);H7_DR.vb4=UNPACK_BKT16_VB(T,4u);H7_DR.vb5=UNPACK_BKT16_VB(T,5u);H7_DR.vb6=UNPACK_BKT16_VB(T,6u);H7_DR.vb7=UNPACK_BKT16_VB(T,7u);u16 m3_ok2=o16(o16(o16(LY7,LY8),o16(LY9,LY10)),o16(LY11,LY12));u16 m3_ok1=o16(LY6,m3_ok2);u16 m1_6=n16(LY6),b1=n16(LY6);u16 m1_7=x16(LY7,b1);b1=a16(n16(LY7),b1);u16 m1_8=x16(LY8,b1);b1=a16(n16(LY8),b1);u16 m1_9=x16(LY9,b1);b1=a16(n16(LY9),b1);u16 m1_10=x16(LY10,b1);b1=a16(n16(LY10),b1);u16 m1_11=x16(LY11,b1);b1=a16(n16(LY11),b1);u16 m1_12=x16(LY12,b1);u16 m2_7=n16(LY7),b2=n16(LY7);u16 m2_8=x16(LY8,b2);b2=a16(n16(LY8),b2);u16 m2_9=x16(LY9,b2);b2=a16(n16(LY9),b2);u16 m2_10=x16(LY10,b2);b2=a16(n16(LY10),b2);u16 m2_11=x16(LY11,b2);b2=a16(n16(LY11),b2);u16 m2_12=x16(LY12,b2);u16 q22=n16(LY22),qb=n16(LY22);u16 q23=x16(LY23,qb);qb=a16(n16(LY23),qb);u16 q24=x16(LY24,qb);H7_S3B.ly0=LY0;H7_S3B.ly1=LY1;H7_S3B.ly2=LY2;H7_S3B.ly3=LY3;H7_S3B.ly5=LY5;H7_S3B.ly7=LY7;H7_S3B.ly8=LY8;H7_S3B.ly9=LY9;H7_S3B.ly13=LY13;H7_S3B.ly14=LY14;H7_S3B.ly15=LY15;H7_S3B.ly16=LY16;H7_S3B.ly18=LY18;H7_S3B.ly19=LY19;H7_S3B.ly20=LY20;H7_S3B.ly21=LY21;H7_S3B.ly22=LY22;H7_S3B.ly23=LY23;H7_S3B.ly24=LY24;H7_S3B.lpar=LPAR;H7_S3B.lval=LVAL;H7_DR.ly17=LY17;if(nz16_u1(LVAL)){H7_S3B.ly4=LY4;u8 m3_rem=7u;u8 m3=0u;while((u1)(m3_rem&1)){u1 is_m1=(u1)(m3==1u),is_m2=(u1)(m3==2u);u16 m3_mask=select16(is_m2,m3_ok2,select16(is_m1,m3_ok1,0xffffu));u16 c6=select16(is_m1,m1_6,LY6);u16 c7=select16(is_m2,m2_7,select16(is_m1,m1_7,LY7));u16 c8=select16(is_m2,m2_8,select16(is_m1,m1_8,LY8));u16 c9=select16(is_m2,m2_9,select16(is_m1,m1_9,LY9));u16 c10=select16(is_m2,m2_10,select16(is_m1,m1_10,LY10));u16 c11=select16(is_m2,m2_11,select16(is_m1,m1_11,LY11));u16 c12=select16(is_m2,m2_12,select16(is_m1,m1_12,LY12));H7_S3B.ly6=c6;H7_S3B.ly7=c7;H7_S3B.ly8=c8;H7_S3B.ly9=c9;u16 any_c=a16(LVAL,m3_mask);u8 dtp_rem=3u;u1 dtp=0u;while((u1)(dtp_rem&1)){u16 y22c=select16(dtp,q22,LY22),y23c=select16(dtp,q23,LY23),y24c=select16(dtp,q24,LY24);H7_S3B.ly22=y22c;H7_S3B.ly23=y23c;H7_S3B.ly24=y24c;if(nz16_u1(any_c)){h930_s3b_1c();h930_corner_t cv={LY4,LY5,c6,c7,c8,c9,c10,c11,c12,y22c,y23c,y24c,H7_S3B.ob0_0,H7_S3B.ob0_1,H7_S3B.ob0_2,H7_S3B.ob0_3,H7_S3B.ob0_4,H7_S3B.ob0_5,H7_S3B.ob0_6,H7_S3B.ob0_7,H7_S3B.ob0_8,H7_S3B.ob0_9,H7_S3B.ob0_10,H7_S3B.ob0_11,H7_S3B.ob0_12,H7_S3B.ob0_13,H7_S3B.ob0_14,H7_S3B.ob0_15,H7_S3B.ob0_16,H7_S3B.ob0_17,H7_S3B.ob0_18,H7_S3B.ob0_19,H7_S3B.ob0_20,H7_S3B.ob0_21,H7_S3B.ob0_22,H7_S3B.ob0_23,H7_S3B.ob0_24,H7_S3B.ob0_25,H7_S3B.ob0_26,H7_S3B.ob0_27,H7_S3B.ob0_28,H7_S3B.ob0_29,H7_S3B.ob0_30,H7_S3B.ob0_31};if(h930_drain_one_corner(any_c,m3,0u,dtp,cv)){return 1u;}}dtp=not1(dtp);dtp_rem>>=1;}m3=add8(m3,1u);m3_rem>>=1;}}return 0u;}
#undef H7_SEL_OB6
#undef H7_SEL_OB2
#define _CB(k) if(!(H7_##k##_BK_MASK&1)){H7_##k##_BK0=blk;}else if(!(H7_##k##_BK_MASK&2u)){H7_##k##_BK1=blk;}else if(!(H7_##k##_BK_MASK&4u)){H7_##k##_BK2=blk;}else{H7_##k##_BK3=blk;}H7_##k##_BK_MASK=(u8)((H7_##k##_BK_MASK<<1)|1u)
_AI void commit_h7_bank(blk41x4_t blk){u8 sub=H7_SUB_CUR;if(!((u1)((sub>>2)&1))){if(!((u1)((sub>>1)&1))){if(!((u1)(sub&1))){_CB(0);}else{_CB(1);}}else{if(!((u1)(sub&1))){_CB(2);}else{_CB(3);}}}else{if(!((u1)(sub&1))){_CB(4);}else{_CB(5);}}}
#define _PH7(K) {if(!H7_##K##_L1_B1){if(!H7_##K##_L1_B0){H7_##K##_L1_P0=lane;H7_##K##_L1_B0=1u;}else{H7_##K##_L1_P1=lane;H7_##K##_L1_B0=0u;H7_##K##_L1_B1=1u;}}else{if(!H7_##K##_L1_B0){H7_##K##_L1_P2=lane;H7_##K##_L1_B0=1u;}else{H7_##K##_L1_B0=0u;H7_##K##_L1_B1=0u;H7_SUB_CUR=K##u;commit_h7_bank(blk41x4_mk4(H7_##K##_L1_P0,H7_##K##_L1_P1,H7_##K##_L1_P2,lane));if((u1)((H7_##K##_BK_MASK>>3)&1)){if(flush_h7_u16()){return 1u;}}}}}
LOCAL_NOINLINE u1 push_h7_raw(lane41_t lane){u1 b6=(u1)((lane.lo>>6)&1),b4=(u1)((lane.lo>>4)&1),b5=(u1)((lane.lo>>5)&1);if(!b4){if(!b6){_PH7(0)}else{_PH7(1)}}else if(!b5){if(!b6){_PH7(2)}else{_PH7(3)}}else{if(!b6){_PH7(4)}else{_PH7(5)}}return 0u;}
#define _FP(k) if(o1(H7_##k##_L1_B0,H7_##k##_L1_B1)){lane41_t w0=H7_##k##_L1_P0,w1=select_lane41(H7_##k##_L1_B1,H7_##k##_L1_P1,lz),w2=select_lane41(a1(H7_##k##_L1_B1,H7_##k##_L1_B0),H7_##k##_L1_P2,lz);H7_##k##_L1_B0=H7_##k##_L1_B1=0;H7_SUB_CUR=k##u;commit_h7_bank(blk41x4_mk4(w0,w1,w2,lz));}if(nz8_u1(H7_##k##_BK_MASK)){H7_SUB_CUR=k##u;if(flush_h7_u16()){return 1;}}
_AI u1 flush_partial_if_nonempty(void){lane41_t lz=lane41_zero();_FP(0)_FP(1)_FP(2)_FP(3)_FP(4)_FP(5)return 0;}
#define FA_BIT(A, B, C_IN, I, S_OUT, C_OUT) do{u1 _ai=(u1)(((A)>>(I))&1),_bi=(u1)(((B)>>(I))&1),_p=x1(_ai,_bi);(S_OUT)=x1(_p,(C_IN));(C_OUT)=o1(a1(_ai,_bi),a1(_p,(C_IN)));}while(0)
#define FA_TOP(A, B, C_IN, I, S_OUT) do{u1 _ai=(u1)(((A)>>(I))&1),_bi=(u1)(((B)>>(I))&1);(S_OUT)=x1(x1(_ai,_bi),(C_IN));}while(0)
#define ADD26_PACK(A, B, CIN, OUT_V) do{u1 _c=(CIN),_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24,_s25;FA_BIT(A,B,_c,0u,_s0,_c);FA_BIT(A,B,_c,1u,_s1,_c);FA_BIT(A,B,_c,2u,_s2,_c);FA_BIT(A,B,_c,3u,_s3,_c);FA_BIT(A,B,_c,4u,_s4,_c);FA_BIT(A,B,_c,5u,_s5,_c);FA_BIT(A,B,_c,6u,_s6,_c);FA_BIT(A,B,_c,7u,_s7,_c);FA_BIT(A,B,_c,8u,_s8,_c);FA_BIT(A,B,_c,9u,_s9,_c);FA_BIT(A,B,_c,10u,_s10,_c);FA_BIT(A,B,_c,11u,_s11,_c);FA_BIT(A,B,_c,12u,_s12,_c);FA_BIT(A,B,_c,13u,_s13,_c);FA_BIT(A,B,_c,14u,_s14,_c);FA_BIT(A,B,_c,15u,_s15,_c);FA_BIT(A,B,_c,16u,_s16,_c);FA_BIT(A,B,_c,17u,_s17,_c);FA_BIT(A,B,_c,18u,_s18,_c);FA_BIT(A,B,_c,19u,_s19,_c);FA_BIT(A,B,_c,20u,_s20,_c);FA_BIT(A,B,_c,21u,_s21,_c);FA_BIT(A,B,_c,22u,_s22,_c);FA_BIT(A,B,_c,23u,_s23,_c);FA_BIT(A,B,_c,24u,_s24,_c);FA_TOP(A,B,_c,25u,_s25);(OUT_V)=pack32_u1(_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24,_s25,0u,0u,0u,0u,0u,0u);}while(0)
#define ADD25_PACK(A, B, CIN, OUT_V) do{u1 _c=(CIN),_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24;FA_BIT(A,B,_c,0u,_s0,_c);FA_BIT(A,B,_c,1u,_s1,_c);FA_BIT(A,B,_c,2u,_s2,_c);FA_BIT(A,B,_c,3u,_s3,_c);FA_BIT(A,B,_c,4u,_s4,_c);FA_BIT(A,B,_c,5u,_s5,_c);FA_BIT(A,B,_c,6u,_s6,_c);FA_BIT(A,B,_c,7u,_s7,_c);FA_BIT(A,B,_c,8u,_s8,_c);FA_BIT(A,B,_c,9u,_s9,_c);FA_BIT(A,B,_c,10u,_s10,_c);FA_BIT(A,B,_c,11u,_s11,_c);FA_BIT(A,B,_c,12u,_s12,_c);FA_BIT(A,B,_c,13u,_s13,_c);FA_BIT(A,B,_c,14u,_s14,_c);FA_BIT(A,B,_c,15u,_s15,_c);FA_BIT(A,B,_c,16u,_s16,_c);FA_BIT(A,B,_c,17u,_s17,_c);FA_BIT(A,B,_c,18u,_s18,_c);FA_BIT(A,B,_c,19u,_s19,_c);FA_BIT(A,B,_c,20u,_s20,_c);FA_BIT(A,B,_c,21u,_s21,_c);FA_BIT(A,B,_c,22u,_s22,_c);FA_BIT(A,B,_c,23u,_s23,_c);FA_TOP(A,B,_c,24u,_s24);(OUT_V)=pack32_u1(_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24,0u,0u,0u,0u,0u,0u,0u);}while(0)
LOCAL_NOINLINE u1 push_bb6_univ_branchless(u32 a0s0,u32 c01,u32 ca1,u32 c45,u16 idx9){u32 e0s0=add32(a0s0,CV_CUR.ce0);u32 s0a=S0_c(a0s0),s1e=S1_c(e0s0);u32 mja0=x32(a32(a0s0,c01),ca1);u32 che0=x32(a32(e0s0,c45),CV_CUR.cv5);u32 base=sub32(add32(add32(CUR_CV_CX0_F0,mja0),che0),a0s0);u1 am=(u1)((a0s0>>30)&1),em=(u1)((e0s0>>30)&1);u1 _bx0=x1((u1)(base&1),(u1)(s0a&1)),_cb1=o1(a1((u1)(base&1),(u1)(s0a&1)),a1((u1)(s1e&1),_bx0));u1 _bx1=x1((u1)((base>>1)&1),(u1)((s0a>>1)&1)),_sb1=x1(_bx1,(u1)((s1e>>1)&1)),_cb2=o1(a1((u1)((base>>1)&1),(u1)((s0a>>1)&1)),a1((u1)((s1e>>1)&1),_bx1));u1 _bx2=x1((u1)((base>>2)&1),(u1)((s0a>>2)&1)),_sb2=x1(_bx2,(u1)((s1e>>2)&1)),_cb3=o1(a1((u1)((base>>2)&1),(u1)((s0a>>2)&1)),a1((u1)((s1e>>2)&1),_bx2));u1 _bx3=x1((u1)((base>>3)&1),(u1)((s0a>>3)&1)),_sb3=x1(_bx3,(u1)((s1e>>3)&1)),_cb4=o1(a1((u1)((base>>3)&1),(u1)((s0a>>3)&1)),a1((u1)((s1e>>3)&1),_bx3));u1 _bx4=x1((u1)((base>>4)&1),(u1)((s0a>>4)&1)),_sb4=x1(_bx4,(u1)((s1e>>4)&1)),_cb5=o1(a1((u1)((base>>4)&1),(u1)((s0a>>4)&1)),a1((u1)((s1e>>4)&1),_bx4));u1 _rc=a1(_sb1,_cb1);u1 _p2=x1(_sb2,_cb2);_rc=o1(a1(_sb2,_cb2),a1(_p2,_rc));u1 _p3=x1(_sb3,_cb3);_rc=o1(a1(_sb3,_cb3),a1(_p3,_rc));u1 _p4=x1(_sb4,_cb4);_rc=o1(a1(_sb4,_cb4),a1(_p4,_rc));u1 b5=(u1)((base>>5)&1),a5=(u1)((s0a>>5)&1),e5=(u1)((s1e>>5)&1);u1 ba5x=x1(b5,a5),ba5g=a1(b5,a5);u1 par=x1(x1(ba5x,e5),x1(_cb5,_rc));u1 _pa_m=a1(par,not1(am)),_pe_m=a1(par,not1(em));u1 e5_p=x1(e5,par),cb6=o1(ba5g,a1(e5_p,ba5x)),s5_0=x1(ba5x,e5_p),rc6=o1(a1(_cb5,_rc),a1(s5_0,x1(_cb5,_rc)));u32 sA6=s0a>>6u,sE6=s1e>>6u;u1 sA9=x1((u1)((sA6>>3)&1),_pa_m),sA18=x1((u1)((sA6>>12)&1),_pa_m),sA29=x1((u1)((sA6>>23)&1),_pa_m);sA6=(sA6&0xff3fe7f3u)|((u32)x1((u1)((sA6>>2)&1),par)<<2)|((u32)sA9<<3)|((u32)x1((u1)((sA6>>11)&1),par)<<11)|((u32)sA18<<12)|((u32)x1((u1)((sA6>>22)&1),par)<<22)|((u32)sA29<<23);u1 sE6b=x1((u1)(sE6&1),_pe_m),sE20=x1((u1)((sE6>>14)&1),_pe_m),sE25=x1((u1)((sE6>>19)&1),_pe_m);sE6=(sE6&0xfff39ffeu)|(u32)sE6b|((u32)x1((u1)((sE6>>13)&1),par)<<13)|((u32)sE20<<14)|((u32)x1((u1)((sE6>>18)&1),par)<<18)|((u32)sE25<<19);u32 _tA6,XvA6_raw,_tB6;ADD26_PACK(base>>6u,sA6,cb6,_tA6);ADD26_PACK(_tA6,sE6,rc6,XvA6_raw);u32 d_BA6=1u|((u32)sE6b<<1)|((u32)sE6b<<2)|((u32)not1(sE6b)<<3)|((u32)sA9<<4)|((u32)sA9<<5)|((u32)sA9<<6)|((u32)sA9<<7)|((u32)sA9<<8)|((u32)sA9<<9)|((u32)sA9<<10)|((u32)sA9<<11)|((u32)not1(sA9)<<12)|((u32)sA18<<13)|((u32)not1(sA18)<<14)|((u32)sE20<<15)|((u32)sE20<<16)|((u32)sE20<<17)|((u32)sE20<<18)|((u32)not1(sE20)<<19)|((u32)sE25<<20)|((u32)sE25<<21)|((u32)sE25<<22)|((u32)not1(sE25)<<23)|((u32)sA29<<24)|((u32)sA29<<25);ADD25_PACK(XvA6_raw>>1u,d_BA6>>1u,(u1)(XvA6_raw&1),_tB6);u32 XvB6_raw=(u32)not1((u1)(XvA6_raw&1))|(_tB6<<1);u1 pf30=a1(par,CUR_CV_FLIP30),a30_r=(u1)((XvA6_raw>>24)&1),b30_r=(u1)((XvB6_raw>>24)&1);u32 yA25=(XvA6_raw&0x00ffffffu)|((u32)x1(a30_r,pf30)<<24);u32 yB25=(XvB6_raw&0x00ffffffu)|((u32)x1(b30_r,pf30)<<24);u8 pl_rem=3u;u1 pl0=0u;while((u1)(pl_rem&1)){u32 y_cur=select32(pl0,yB25,yA25);u1 y17=(u1)((y_cur>>17)&1);u8 d23_rem=3u;u1 d23i=0u;while((u1)(d23_rem&1)){if(o1(not1(d23i),not1(y17))){u32 y_d=y_cur;if(d23i){y_d=a32(sub32(y_cur,1u<<17),0x1ffffffu);}u1 flp=a1(not1(d23i),y17);
#if H930_USE_D25
u1 need_c=a1(a1((u1)((y_d>>19)&1),(u1)((y_d>>20)&1)),(u1)((y_d>>21)&1));u8 c_rem=3u;u1 m25=0u;while((u1)(c_rem&1)){if(o1(not1(m25),need_c)){u32 y_p=y_d;if(m25){y_p=a32(add32(y_d,1u<<19),0x1ffffffu);}if(push_h7_raw(pack_lane41_h7(y_p,d23i,par,pl0,idx9,BATCH_SLOT,flp,m25))){return 1u;}}m25=not1(m25);c_rem>>=1;}
#else
if(push_h7_raw(pack_lane41_h7(y_d,d23i,par,pl0,idx9,BATCH_SLOT,flp,0u))){return 1u;}
#endif
}d23i=not1(d23i);d23_rem>>=1;}pl0=not1(pl0);pl_rem>>=1;}return 0u;}LOCAL_NOINLINE u1 push_s1_10a_all8(u32 c01,u32 ca1,u32 c45){for(u8 bi=0u;bi<8u;bi=add8(bi,1u)){u64 bm;u1 b0=(u1)(bi&1),b1=(u1)((bi>>1)&1),b2=(u1)((bi>>2)&1);if(!b2){if(!b1){if(!b0){bm=S1_OUT_0;}else{bm=S1_OUT_1;}}else{if(!b0){bm=S1_OUT_2;}else{bm=S1_OUT_3;}}}else{if(!b1){if(!b0){bm=S1_OUT_4;}else{bm=S1_OUT_5;}}else{if(!b0){bm=S1_OUT_6;}else{bm=S1_OUT_7;}}}for(u8 yb=0u;yb<8u;yb=add8(yb,1u)){u8 wb=(u8)bm;bm>>=8u;while(nz8_u1(wb)){u8 ln=ctz8_u1(wb);wb=a8(wb,sub8(wb,1u));DEC_CAP_LFSR5(PUSH,return 1u);STAT_INC(s1_pushes);u16 idx9=(u16)(((u16)bi<<6)|((u16)yb<<3)|(u16)ln);u32 pw0=pat_wire_10a_p(idx9,0u);if(push_bb6_univ_branchless(sub32(CV_CUR.c9,pw0),c01,ca1,c45,idx9)){return 1u;}{u1 _bd=0u;GET_CV_DONE(BATCH_SLOT,_bd);if(_bd){return 0u;}}}}}return 0u;}_AI u1 h939_chk1(u32 dl){u32 wl=add32(H939_WL17,dl),wr=x32(wl,0x80000000u);if(sub32(s1_c(wr),s1_c(wl))!=0x00203000u){return 0;}if(sub32(s0_c(wr),s0_c(wl))!=0x11002000u){return 0;}u32 el=add32(V86_S18_E17,dl),er=add32(V86_S18_E17P,dl),al=add32(V86_S18_A17,dl);if(x32(el,er)!=0x01084801u){return 0;}if(((al>>31)&1)!=1){return 0;}u32 dt1=add32(add32(sub32(H939_ER14,H939_EL14),sub32(S1_c(er),S1_c(el))),sub32(ch32_c(er,V86_S18_E16P,H939_ER15),ch32_c(el,V86_S18_E16,H939_EL15)));u32 dt2=sub32(maj32_c(al,V86_S18_A16P,H939_AR15),maj32_c(al,V86_S18_A16,H939_AL15));return a1((u1)(dt1==0x7fffffc0u),(u1)(dt2==0x00000040u));}static u1 h939_verify_advice(void){for(u32 i=0u;i<18u;i=add32(i,1u)){u32 b0=h941_da_o_at((u8)i);for(u32 k=0u;k<4u;k=add32(k,1u)){u32 ak=add32(b0,add32(select32((u1)(k&1),0x80u,0u),select32((u1)((k>>1)&1),0x08000400u,0u)));u32 bk=sub32(ak,0x00200000u);if(!a1(h939_chk1(ak),h939_chk1(bk))){return 0u;}if(ak==bk){return 0u;}for(u32 j=i;j<18u;j=add32(j,1u)){u32 bj=h941_da_o_at((u8)j);for(u32 m=select32((u1)(j==i),add32(k,1u),0u);m<4u;m=add32(m,1u)){u32 am=add32(bj,add32(select32((u1)(m&1),0x80u,0u),select32((u1)((m>>1)&1),0x08000400u,0u)));u32 bm=sub32(am,0x00200000u);if(o1(o1((u1)(ak==am),(u1)(ak==bm)),o1((u1)(bk==am),(u1)(bk==bm)))){return 0u;}}}}}return 1u;}NOINLINE void v86_startup_init(void){S1_W14=s1_c(V86_CORE_W14);S1_W15=s1_c(V86_CORE_W15);C_BASE=sub32(sub32(add32(sub32(sub32(V86_CORE_E9,V86_CORE_A5),V86_CORE_A5),S0_c(V86_CORE_A4)),S1_c(V86_CORE_E8)),0x12835b01u);E7_BASE=sub32(sub32(V86_CORE_A7,S0_c(V86_CORE_A6)),maj32_c(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));C_E6_BASE=sub32(V86_CORE_A6,S0_c(V86_CORE_A5));C_W11=sub32(sub32(sub32(sub32(V86_CORE_E11,V86_CORE_A7),S1_c(V86_CORE_E10)),ch32_c(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);CA3_BASE=sub32(C_W11,E7_BASE);C18_BASE=add32(s1_c(V86_CORE_G16),CA3_BASE);C_KP_BASE=sub32(sub32(sub32(V86_CORE_E10,V86_CORE_A6),S1_c(V86_CORE_E9)),0x243185beu);C_G17=sub32(V86_CORE_G17,S1_W15);CONST_C9=add32(sub32(V86_CORE_G16,S1_W14),0x428a2f98u);CONST_CX0=sub32(sub32(0x71374491u,C_BASE),V86_F0_TWIN_0);CONST_IVE_K38=add32((u32)IV_256.w2,0x81c2c92eu);CONST_IVA_K38=add32((u32)IV_256.w0,0x81c2c92eu);u64 m0=0ULL,m1=0ULL,m2=0ULL,m3=0ULL,m4=0ULL,m5=0ULL;for(u32 ln=0u;ln<64u;ln=add32(ln,1u)){if(!((ln>>0)&1)){m0|=(1ULL<<ln);}if(!((ln>>1)&1)){m1|=(1ULL<<ln);}if(!((ln>>2)&1)){m2|=(1ULL<<ln);}if(!((ln>>3)&1)){m3|=(1ULL<<ln);}if(!((ln>>4)&1)){m4|=(1ULL<<ln);}if(!((ln>>5)&1)){m5|=(1ULL<<ln);}}NL64_0=m0;NL64_1=m1;NL64_2=m2;NL64_3=m3;NL64_4=m4;NL64_5=m5;H939_S1_EL17_0=S1_c(V86_S18_E17);H939_CH_EL17_0=ch32_c(V86_S18_E17,V86_S18_E16,H939_EL15);H939_CUR_DELTA=0u;H939_CUR_IS_B=0u;H939_ADV_OK=h939_verify_advice();}NOINLINE int v86_run_online_window(void){STOP_IS_FOUND=0u;CNT_S1_SLW=0u;CNT_FL_H7_0=0u;CNT_FL_H7_1=0u;CNT_FL_H7_2=0u;CNT_S3_KP=0u;CNT_F10_HIT=0u;CNT_S18_CHK=0u;CNT_G1=0u;e4_init_ripples();INIT_LFSR5(PUSH);INIT_LFSR6(BM);INIT_LFSR6(RU4S2);INIT_LFSR5(D19);INIT_LFSR5(F9);INIT_LFSR5(CLAW);INIT_LFSR6(FIN25);INIT_LFSR6(FIN29);INIT_LFSR5(S2Y);INIT_LFSR5(F10PRE);INIT_LFSR5(S3LANE);INIT_LFSR5(S3MASK_LO);INIT_LFSR5(S3MASK);INIT_LFSR5(R7_F0);INIT_LFSR5(R10_F0);INIT_LFSR5(R8_F0);INIT_LFSR5(R10_F0B);INIT_LFSR5(R7_F1);INIT_LFSR5(R10_F1);INIT_LFSR5(R8_F1);INIT_LFSR5(R10_F1B);INIT_LFSR5(R7_D0);INIT_LFSR5(R10_D0);INIT_LFSR5(R8_D0);INIT_LFSR5(R10_D0B);INIT_LFSR5(R7_D1);INIT_LFSR5(R10_D1);INIT_LFSR5(R8_D1);INIT_LFSR5(R10_D1B);INIT_LFSR5(R7_10);INIT_LFSR5(R10_10);INIT_LFSR5(R8_10);INIT_LFSR5(R10_10B);INIT_LFSR5(R7_11);INIT_LFSR5(R10_11);INIT_LFSR5(R8_11);INIT_LFSR5(R10_11B);
#ifdef V86_ENABLE_STATS
G_STATS=(v86_stats_t){0};
#endif
H7_SUB_CUR=0u;S2C_CUR_DONE=0u;H7_0_L1_B0=H7_0_L1_B1=H7_0_BK_MASK=H7_1_L1_B0=H7_1_L1_B1=H7_1_BK_MASK=H7_2_L1_B0=H7_2_L1_B1=H7_2_BK_MASK=H7_3_L1_B0=H7_3_L1_B1=H7_3_BK_MASK=H7_4_L1_B0=H7_4_L1_B1=H7_4_BK_MASK=H7_5_L1_B0=H7_5_L1_B1=H7_5_BK_MASK=0u;BATCH_SLOT=0u;u256_t b0_lo,b0_hi;independent_uniform_random256(&b0_lo);independent_uniform_random256(&b0_hi);init_b0_prefix15_reg(b0_lo,b0_hi);W15_BASE=(u32)(b0_hi.w3>>32);CUR_CVI=0u;for(u32 batch=0u;batch<(V86_W_CV_WIN>>8);batch=add32(batch,1u)){u32 base_cvi=batch<<8u;BATCH_BASE_CVI=base_cvi;for(u16 slot16=0u;slot16<256u;slot16=add16(slot16,1u)){u8 slot=(u8)slot16;BATCH_SLOT=slot;u32 cvi=base_cvi|(u32)slot;u32 w15=add32(W15_BASE,cvi);u256_t cvw=compress39_b0_w15_reg(w15);CV_CUR.cv0=(u32)cvw.w0;CV_CUR.cv1=(u32)(cvw.w0>>32);CV_CUR.cv2=(u32)cvw.w1;CV_B0_CUR.cv3=(u32)(cvw.w1>>32);CV_CUR.cv4=(u32)cvw.w2;CV_CUR.cv5=(u32)(cvw.w2>>32);CV_B0_CUR.cv6=(u32)cvw.w3;CV_B0_CUR.cv7=(u32)(cvw.w3>>32);u32 sm0=add32(S0_c(CV_CUR.cv0),maj32_c(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2));CV_CUR.ce0=sub32(CV_B0_CUR.cv3,sm0);CV_CUR.c9=add32(add32(add32(add32(CONST_C9,CV_B0_CUR.cv7),S1_c(CV_CUR.cv4)),ch32_c(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6)),sm0);CV_CUR.ch0=sub32(n32(CV_B0_CUR.cv6),0x71374490u);CUR_CV_CX0_F0=add32(add32(CV_CUR.c9,CV_B0_CUR.cv6),CONST_CX0);CV_CUR.done=0u;CUR_CVI=cvi;STORE_CV_SLOT_CONST(slot,CV_CUR,CV_B0_CUR);u32 c01=x32(CV_CUR.cv0,CV_CUR.cv1),ca1=a32(CV_CUR.cv0,CV_CUR.cv1),c45=x32(CV_CUR.cv4,CV_CUR.cv5);CUR_CV_FLIP30=not1(x1((u1)((c01>>30)&1),(u1)((c45>>30)&1)));u1 p10=a1(a1((u1)((CV_CUR.c9>>10)&1),(u1)((CV_CUR.c9>>11)&1)),(u1)((CV_CUR.c9>>12)&1));u8 a10b=(u8)((CV_CUR.c9>>10)&0xfu);u1 a10e=(u1)(a10b==15u);u8 S10s=add8(a10b,(u8)((CV_CUR.ce0>>10)&0xfu));u1 p19_old=a1(a1((u1)((CV_CUR.c9>>19)&1),(u1)((CV_CUR.c9>>20)&1)),(u1)((CV_CUR.c9>>21)&1));u16 Sh=add16((u16)((CV_CUR.c9>>19)&0x7ffu),(u16)((CV_CUR.ce0>>19)&0x7ffu));u8 lo6=(u8)(Sh&0x3fu),hi5=(u8)((Sh>>6)&0x1fu);u1 c1718=a1((u1)((CV_CUR.c9>>18)&1),(u1)((CV_CUR.c9>>17)&1));u1 pg_old=(u1)(lo6>=62u);u1 pg_10a=o1((u1)(lo6==63u),a1(c1718,(u1)(lo6==62u)));u1 slw=o1(o1(p10,a10e),o1(a1(p19_old,c1718),pg_10a));if(slw){if(CNT_S1_SLW>=V86_CAP_S1_SLW){STAT_INC(cap_aborts);return V86_CAP_ABORT;}CNT_S1_SLW=add32(CNT_S1_SLW,1u);STAT_INC(s1_slow);s1_10a_d18_d17_u64_slow(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,p10,a10e,S10s,p19_old,pg_old,lo6,hi5);}else{s1_10a_d18_d17_u64_fast(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,S10s,hi5);}STAT_INC(cvs_run);if(push_s1_10a_all8(c01,ca1,c45)){return(int)select32(STOP_IS_FOUND,(u32)V86_FOUND,(u32)V86_CAP_ABORT);}}if(flush_partial_if_nonempty()){return(int)select32(STOP_IS_FOUND,(u32)V86_FOUND,(u32)V86_CAP_ABORT);}}return V86_NOT_FOUND;}static void store_u32_be(uint8_t*dst,u32 v){dst[0]=(uint8_t)(v>>24);dst[1]=(uint8_t)(v>>16);dst[2]=(uint8_t)(v>>8);dst[3]=(uint8_t)(v);}static void store_u256_be(uint8_t*dst,u256_t w){store_u32_be(dst+0,(u32)(w.w0));store_u32_be(dst+4,(u32)(w.w0>>32));store_u32_be(dst+8,(u32)(w.w1));store_u32_be(dst+12,(u32)(w.w1>>32));store_u32_be(dst+16,(u32)(w.w2));store_u32_be(dst+20,(u32)(w.w2>>32));store_u32_be(dst+24,(u32)(w.w3));store_u32_be(dst+28,(u32)(w.w3>>32));}NOINLINE int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]){v86_startup_init();u256_t win=u256_zero();while(uorder256_lt(win,G_WIN_256)){int rc=v86_run_online_window();if(rc==V86_FOUND){store_u256_be(out_m0+0,OUTBUF_0);store_u256_be(out_m0+32,OUTBUF_1);store_u256_be(out_m0+64,OUTBUF_2);store_u256_be(out_m0+96,OUTBUF_3);store_u256_be(out_m1+0,OUTBUF_4);store_u256_be(out_m1+32,OUTBUF_5);store_u256_be(out_m1+64,OUTBUF_6);store_u256_be(out_m1+96,OUTBUF_7);return V86_FOUND;}win=add256(win,1ULL);}return V86_NOT_FOUND;}
#ifdef V86_ENABLE_STATS
NOINLINE void v86_get_stats(v86_stats_t*out){if(out){*out=G_STATS;}}
#endif
```
## Appendix B. Verbatim Control Circuits (`h939_appB.c`, SHA-256 `6ea6a83dfcdb874e688363a529acd7cfa7be0b559a0c60ebb611a0acc2e28d64`)
```c
/* Appendix B: Unified ELF Glue & Exhibited Direct-Component Control Circuits (H939 Hit7_EL8SWAP Arm-C) */
#include <stdint.h>
typedef uint64_t u64; typedef uint8_t u8;
extern u64 V86_ADV_MEM64[24];
extern int v86_find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]);
int find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]) { return v86_find_sha256_r39_collision(out_m0, out_m1); }

/* 1. cfg_1hot_online: 1 AND + 1 XOR + 1 OR = 3 gates/decision (exact, fanout <= 2, no NOT). */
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

/* 3. call_frame_mux_online: g_call(K_f, w_arg, w_ret) = 3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f exact. */
static inline u8 call_arg_mux_bit_3g(u8 cs_i, u8 arg_i, u8 acc) {
 return (u8)(acc ^ (cs_i & (u8)(arg_i ^ acc)));
}
static inline u8 call_arg_mux_chain_3g(const u8 *cs, const u8 *args, u8 kf) {
 u8 acc = args[0];
 for (u8 i = 1u; i < kf; i++) acc = call_arg_mux_bit_3g(cs[i], args[i], acc);
 return acc;
}
static inline u8 call_ret_fanout_buf_1g(u8 x) { return (u8)(x & x); }
static inline void call_frame_ctrl_3k(const u8 *cs, u8 kf, u8 done, u8 *call_en, u8 *ret_en, u8 *wait_en) {
 u8 en = cs[0];
 for (u8 i = 1u; i < kf; i++) en = (u8)(en | cs[i]);
 u8 nd = (u8)(done ^ 1u);
 *call_en = en;
 for (u8 i = 0u; i < kf; i++) { ret_en[i] = (u8)(cs[i] & done); wait_en[i] = (u8)(cs[i] & nd); }
}

int h939_ctrl_circuit_selftest(void) {
 u8 te = 0, fe = 0, cs[8], args[8], ret[8], wait[8], ce = 0;
 for (u8 m = 0; m < 16u; m++) {
  u8 c = (u8)(m & 1u), b = (u8)((m >> 1) & 1u), a = (u8)((m >> 2) & 1u), d = (u8)((m >> 3) & 1u);
  if (cfg_decision_cell_3g(c, b, &te, &fe, a, d) != (u8)(a | d) || te != (u8)(c & b) || fe != (u8)(c & (u8)(b ^ 1u))) return 1;
 }
 for (u8 m = 0; m < 8u; m++) {
  u8 we = (u8)(m & 1u), nw = (u8)((m >> 1) & 1u), ol = (u8)((m >> 2) & 1u);
  if (wemux_bit_3g(we, nw, ol) != (we ? nw : ol)) return 2;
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
## Appendix C. Verbatim Table 8.3E Discovery & Verifier (`h941_appC_o18.c`, SHA-256 `c8e2487117c892ab621131075abdec8e633e8d60e43fd37b49777736fe7f2ae0`)
```c
/* Appendix C: H941 Hit7_EL8SWAP Arm-C O=18 P=72 (K_17=144) TwinQuad+Octet
 * counter-bounded discovery & verifier (CD = 2^50).
 * Table 8.3E closure: 0 internal pointer parameters, 0 variable shifts,
 * 0 dynamic stack frames, static flat disjoint BSS/RODATA workspace.
 */
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
typedef u8 b1;
typedef u16 b2;
typedef u32 q4;
typedef u64 q8;
typedef struct { q8 hi, lo; } u128;

#define CAP_DISC_STEPS (1ULL << 50)
#define CD CAP_DISC_STEPS
#define F(i, n) for (q4 i = 0; i < (n); i++)
#define Z static
#define NI static __attribute__((noinline))
#define I static inline
#define R return
#define W while
#define G continue

#define C do { if (!d_chg1_g()) return 0; } while (0)
#define U do { if (!d_chg1_g()) return 0; } while (0)
#define CHG(c) do { if (!d_chg_g(c)) return 0; } while (0)
#define CK if (G_SP >= CD) return 0
#define CV do { if (!d_chg1_g()) return 20; } while (0)

#define RR(x, n) (((x) >> (n)) | ((x) << (32u - (n))))
#define S0(x) (RR(x, 2) ^ RR(x, 13) ^ RR(x, 22))
#define S1(x) (RR(x, 6) ^ RR(x, 11) ^ RR(x, 25))
#define s0(x) (RR(x, 7) ^ RR(x, 18) ^ ((x) >> 3))
#define s1(x) (RR(x, 17) ^ RR(x, 19) ^ ((x) >> 10))
#define SQ(x, q) ((q) ? S1(x) : S0(x))
#define CH(x, y, z) (((x) & (y)) ^ ((~(x)) & (z)))
#define MJ(x, y, z) (((x) & (y)) ^ ((x) & (z)) ^ ((y) & (z)))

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
#define LBIT (1ULL << 63)

extern u64 V86_ADV_MEM64[24];
#define VA V86_ADV_MEM64
extern int find_sha256_r39_collision(u8 m0[128], u8 m1[128]);

u32 H941_ADV_O_MEM[H939_NP] = {
    0xf77ffbeeu, 0xf77ffbf2u, 0xf77ffbfeu, 0xf77ffc02u, 0xf77ffc0eu,
    0xf7800bf6u, 0xf7800bfau, 0xf7800c06u, 0xf7800c0au,
    0xf7fffbf0u, 0xf7fffbf4u, 0xf7fffc00u, 0xf7fffc04u,
    0xf8000becu, 0xf8000bf8u, 0xf8000bfcu, 0xf8000c08u, 0xf8000c0cu
};

Z const q4 K39[19] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u, 0x3956c25bu,
    0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u, 0xd807aa98u, 0x12835b01u,
    0x243185beu, 0x550c7dc3u, 0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u,
    0xc19bf174u, 0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u
};

Z const b1 S1_PTAB[32] = {
    0,0,0,0,0,0,0,0,2,0,4,1,0,0,0,0,0,0,0,4,2,0,1,0,0,0,0,0,0,0,0,7
};

/* Constant-shift barrel primitives: zero variable shifts anywhere in AppC. */
I q4 shl32_c(q4 x, q4 k) {
    if (k >= 32u) R 0u;
    if (k & 16u) x <<= 16;
    if (k & 8u)  x <<= 8;
    if (k & 4u)  x <<= 4;
    if (k & 2u)  x <<= 2;
    if (k & 1u)  x <<= 1;
    R x;
}
I q4 shr32_c(q4 x, q4 k) {
    if (k >= 32u) R 0u;
    if (k & 16u) x >>= 16;
    if (k & 8u)  x >>= 8;
    if (k & 4u)  x >>= 4;
    if (k & 2u)  x >>= 2;
    if (k & 1u)  x >>= 1;
    R x;
}
I q8 shl64_c(q8 x, q4 k) {
    if (k >= 64u) R 0ULL;
    if (k & 32u) x <<= 32;
    if (k & 16u) x <<= 16;
    if (k & 8u)  x <<= 8;
    if (k & 4u)  x <<= 4;
    if (k & 2u)  x <<= 2;
    if (k & 1u)  x <<= 1;
    R x;
}
#define B(x, k) (shr32_c((x), (k)) & 1u)
#define BIT32(k) shl32_c(1u, (k))

I u128 u128_z(void) { u128 r = {0, 0}; R r; }
I u128 u128_add(u128 a, u128 b) {
    u128 r;
    r.lo = a.lo + b.lo;
    r.hi = a.hi + b.hi + (r.lo < a.lo);
    R r;
}
I u128 u128_mul64(q8 a, q8 b) {
    q8 a0 = a & 0xffffffffULL, a1 = a >> 32;
    q8 b0 = b & 0xffffffffULL, b1 = b >> 32;
    q8 p00 = a0 * b0, p01 = a0 * b1, p10 = a1 * b0, p11 = a1 * b1;
    q8 mid = (p00 >> 32) + (p01 & 0xffffffffULL) + (p10 & 0xffffffffULL);
    u128 r;
    r.lo = (p00 & 0xffffffffULL) | (mid << 32);
    r.hi = p11 + (p01 >> 32) + (p10 >> 32) + (mid >> 32);
    R r;
}
I int u128_cmp(u128 a, u128 b) {
    R a.hi != b.hi ? (a.hi > b.hi ? 1 : -1) : (a.lo != b.lo ? (a.lo > b.lo ? 1 : -1) : 0);
}
I u128 u128_min(u128 a, u128 b) { R u128_cmp(a, b) <= 0 ? a : b; }

I q4 dc(q4 x, q4 dx, q4 y, q4 dy, q4 z, q4 dz) {
    q4 a = x + dx, b = y + dy, c = z + dz;
    R CH(a, b, c) - CH(x, y, z);
}
I q4 dm(q4 x, q4 dx, q4 y, q4 dy, q4 z, q4 dz) {
    q4 a = x + dx, b = y + dy, c = z + dz;
    R MJ(a, b, c) - MJ(x, y, z);
}
I q4 pa(q4 e, q4 a, q4 a1, q4 a2, q4 a3) {
    R e - (a - S0(a1) - MJ(a1, a2, a3));
}
I q4 pr(q4 x) {
    x ^= x >> 16;
    x ^= x >> 8;
    x ^= x >> 4;
    x ^= x >> 2;
    x ^= x >> 1;
    R x & 1u;
}
I q4 mb(q4 x) {
    q4 r = 0;
    if (x >> 16) { x >>= 16; r += 16; }
    if (x >> 8)  { x >>= 8;  r += 8; }
    if (x >> 4)  { x >>= 4;  r += 4; }
    if (x >> 2)  { x >>= 2;  r += 2; }
    R r + (x >> 1);
}
I q4 cz(q4 x) { R mb(x & (0u - x)); }
I q4 pp(q4 x) {
    x -= (x >> 1) & 0x55555555u;
    x = (x & 0x33333333u) + ((x >> 2) & 0x33333333u);
    x = (x + (x >> 4)) & 0x0f0f0f0fu;
    x += x >> 8;
    R (x + (x >> 16)) & 63u;
}
I q4 cz64(q8 x) {
    q8 l = x & (0ULL - x);
    R (l >> 32) ? 32u + mb((q4)(l >> 32)) : mb((q4)l);
}
I int ck(q4 x, q4 dx, q4 xx, q4 ds, int q) {
    q4 p = x + dx;
    R (x ^ p) == xx && SQ(p, q) - SQ(x, q) == ds;
}
I q4 sm(q4 x, q4 m) {
    q4 v = 0, k = 0;
    F(b, 32) if (B(x, b)) { v = B(m, k) ? v - BIT32(b) : v + BIT32(b); k++; }
    R v;
}
I q4 f11d(q4 d) {
    q4 h = d & 0x7fffffffu;
    R h == 0x40017cc1u ? 600u :
      h == 0x3ffe8341u ? 512u :
      (h == 0x400184c1u || h == 0x400284c1u) ? 345u :
      h == 0x40027cc1u ? 344u :
      (h == 0x3ffd8341u || h == 0x3ffe7b41u || h == 0x3ffd7b41u) ? 256u : 0u;
}
I q4 f11w(q4 w, q4 dw) { q4 p = w + dw; R f11d(s0(p) - s0(w)); }
I q4 mp2(b1 f, q4 e) { R !f ? 0u : (f == 1u ? e : (e ^ 1u)); }

typedef struct { b1 c[32], b[33], w[33]; q4 x[33]; int s; } exp_t;
typedef struct { b1 c[32], cs[33]; q4 v[33]; int s; } mdp_t;
typedef struct { exp_t e; q4 x, si; int h; } ws_t;
typedef struct { q4 v[33]; b1 c[32], b[33]; int s; } chz_t;
typedef struct { q4 a[33], b[33]; b1 c[32], br[33]; int s; } a10_t;
typedef struct { q8 w[2]; } L;
#define LC(a) ((b1)((a).w[1] >> 63))
typedef struct { q4 m[32], bk, bu; L r[32], v[30], k[12]; b1 nc; } Y;
typedef struct {
    L a[96], b[96], c[32][11], u[2][32];
    Y e, t;
    q8 o[64];
    b2 d[16][16], z[64];
    q4 h[64], k_[32], q[13], na, bv, mm;
    b1 l[16], g[96], p[13];
} s3b_t;
typedef struct {
    q4 e10[256], e13[256], a13[256], e11[64], e12[64];
    q4 ws[3][64], as[3][64], es[3][64];
    q4 i3[256], i7[256], i6[256], iw[256];
    ws_t wc[15];
    mdp_t mc[6];
    q4 E0[32], A0[32], am[3][32], em[4][32];
    b1 E1[32], E2[32], A1[32], A2[32], ar[3][32], ah[3][32], er[4][32], eh[4][32];
} cs_t;
typedef struct { q4 pm, pv, xe; } sc_t;
typedef struct { b1 i9, i0; q8 r; } nz_t;
typedef struct {
    b2 hk[2][HT_SZ];
    q8 hw[2][HT_SZ];
    q4 hn[2];
    sc_t s9[200], s0[112];
    b1 l9[8];
    q4 ns9, ns0, nl9, nnz;
    nz_t nz[80];
    u128 sd_n[144];
    q4 sd_d[144];
    q4 nsd;
    b1 nx[32][16][2];
    b1 st0[16];
    q4 nst0;
    b1 e20[32], e21[32], xm0[32], xm1[32], ym1[32], d20[32], d21[32], dx9[32], dx0[32];
    b2 nx0[32][96];
} p5_t;
typedef struct {
    union { s3b_t s3b; cs_t cs; p5_t p5; } u;
    q4 s3_op[4], s3_om[4], s3_ox[4], s3_oa[4], s3_oo[4], s3_ong[4];
    q4 s3_rp1[2], s3_rt[2], s3_rng[2];
    q4 dW[18], f9, dA[19], xA[19], dE[19], xE[19], dS0[19], dS1[19], dCh[19], dMj[19], dm[6];
    q4 pm[32], Q[64], rw[32], vc[32], A[18], E_[18], W_[18];
    q4 wb, wm, wsb, f0, s18e, s18a;
    b1 q_[32], h_[32], R_[64];
    q8 adv[24];
} disc_mem_t;
_Static_assert(sizeof(disc_mem_t) <= 32u * 1024u, "DISC_MEM<=32KiB");

/* Static flat workspace eliminating ALL internal pointer parameters & dynamic stacks. */
Z disc_mem_t G_D;
Z q8 G_SP;
Z q8 G_TEST_SP;
Z q4 G_RET_X, G_RET_O, G_RET_O1;
Z q4 G_W11_BO, G_W11_MO, G_W11_SO;
Z q4 G_TW, G_E8_OUT, G_S10I;
Z q4 G_GS1_RK, G_GS1_NDP, G_GS1_DR[32], G_GS1_DX[32], G_GS1_D0R[32], G_GS1_D0X[32];
Z q4 G_MD_RQ;
Z q4 G_S3_NGO, G_S3_NAO, G_S3_NRO;
Z q8 G_S3_OUT[64];
Z q4 G_RRF_PM[32];
Z b1 G_RRF_R[32], G_RRF_H[32];
Z chz_t G_CHZ;
Z a10_t G_A10;
Z L G_SEV_O;
Z int G_HAS_SP, G_HAS_M;

NI int d_chg_g(q8 c) {
    if (G_SP > CD || c > CD - G_SP) { G_SP = CD; R 0; }
    G_SP += c;
    R 1;
}
NI int d_chg1_g(void) { R d_chg_g(1ULL); }
NI int d_chg_test(q8 c) {
    if (G_TEST_SP > CD || c > CD - G_TEST_SP) { G_TEST_SP = CD; R 0; }
    G_TEST_SP += c;
    R 1;
}

#define FE(f, d) \
    F(_w, 2) for (q8 _v = (f).w[_w] & (_w ? ~(1ULL << 63) : ~0ULL); _v; _v &= _v - 1) { \
        if (!d_chg1_g()) R 0; \
        q4 d = (_w << 6) + cz64(_v);

Z int nex_idx(q4 d, q4 mw, q4 wi) {
    C;
    exp_t c_loc;
    c_loc = G_D.u.cs.wc[wi].e;
    int b;
    if (!c_loc.s) {
        c_loc.s = 1; c_loc.b[0] = c_loc.w[0] = 0; c_loc.x[0] = 0; b = 0;
        F(i, 32) c_loc.c[i] = 0;
    } else {
        b = 31;
        W(b >= 0 && (B(d, (q4)b) == c_loc.b[b] || c_loc.c[b])) { C; b--; }
        if (b < 0) { G_D.u.cs.wc[wi].e = c_loc; R 0; }
        c_loc.c[b]++;
    }
    W(b >= 0) {
        C;
        if (b == 32) { G_RET_X = c_loc.x[32]; G_D.u.cs.wc[wi].e = c_loc; R 1; }
        q4 u = (q4)b;
        if (B(d, u) == c_loc.b[b]) {
            c_loc.b[b + 1] = c_loc.b[b];
            c_loc.w[b + 1] = c_loc.w[b];
            c_loc.x[b + 1] = c_loc.x[b];
            if (b < 31) c_loc.c[b + 1] = 0;
            b++;
        } else if (c_loc.w[b] < mw && c_loc.c[b] < 2) {
            c_loc.w[b + 1] = (b1)(c_loc.w[b] + 1);
            c_loc.b[b + 1] = c_loc.c[b];
            c_loc.x[b + 1] = c_loc.x[b] | BIT32(u);
            if (b < 31) c_loc.c[b + 1] = 0;
            b++;
        } else {
            b--;
            W(b >= 0 && (B(d, (q4)b) == c_loc.b[b] || c_loc.c[b])) { C; b--; }
            if (b >= 0) c_loc.c[b]++;
        }
    }
    G_D.u.cs.wc[wi].e = c_loc;
    R 0;
}

Z int nmd_p_idx(q4 C0, q4 mm, q4 mc, q4 mid) {
    C;
    mdp_t c_loc;
    c_loc = G_D.u.cs.mc[mid];
    int b;
    if (!c_loc.s) {
        c_loc.s = 1; c_loc.v[0] = 0; c_loc.cs[0] = 2;
        F(i, 32) c_loc.c[i] = 0;
        b = 0;
    } else b = 31;
    W(b >= 0) {
        C;
        if (b == 32) { G_RET_O = c_loc.v[32]; G_D.u.cs.mc[mid] = c_loc; R 1; }
        q4 u = (q4)b;
        if (c_loc.c[b] >= (B(mm, u) ? 3u : 1u)) { c_loc.c[b] = 0; b--; G; }
        int uv = (int)c_loc.c[b]++, cb = (int)B(C0, u), vh = B(mc, u) ? 1 : 0;
        if (uv == 2) uv = -1;
        b1 ncs = 0, cs = c_loc.cs[b];
        for (int ci = -1; ci <= 1; ci++)
            if (B(cs, (q4)(ci + 1)))
                for (int vv = -vh; vv <= vh; vv++) {
                    int s = uv + vv + ci - cb;
                    if (!(s & 1)) {
                        int nc = s >> 1;
                        if (nc >= -1 && nc <= 1) ncs |= (b1)BIT32((q4)(nc + 1));
                    }
                }
        if (!ncs) G;
        c_loc.v[b + 1] = uv == 1 ? c_loc.v[b] + BIT32(u) : uv == -1 ? c_loc.v[b] - BIT32(u) : c_loc.v[b];
        c_loc.cs[b + 1] = ncs;
        if (b < 31) c_loc.c[b + 1] = 0;
        b++;
    }
    G_D.u.cs.mc[mid] = c_loc;
    R 0;
}

/* dst: 0=G_D.pm/q_/h_, 1=cs.am[sub], 2=cs.em[sub], 3=cs.E0, 4=cs.A0, 5=G_RRF_PM/R/H */
Z void rrf_set(int dst, q4 sub, q4 b, q4 pmv, b1 rv, b1 hv) {
    if (dst == 0) { G_D.pm[b] = pmv; G_D.q_[b] = rv; G_D.h_[b] = hv; }
    else if (dst == 1) { G_D.u.cs.am[sub][b] = pmv; G_D.u.cs.ar[sub][b] = rv; G_D.u.cs.ah[sub][b] = hv; }
    else if (dst == 2) { G_D.u.cs.em[sub][b] = pmv; G_D.u.cs.er[sub][b] = rv; G_D.u.cs.eh[sub][b] = hv; }
    else if (dst == 3) { G_D.u.cs.E0[b] = pmv; G_D.u.cs.E1[b] = rv; G_D.u.cs.E2[b] = hv; }
    else if (dst == 4) { G_D.u.cs.A0[b] = pmv; G_D.u.cs.A1[b] = rv; G_D.u.cs.A2[b] = hv; }
    else { G_RRF_PM[b] = pmv; G_RRF_R[b] = rv; G_RRF_H[b] = hv; }
}
Z q4 rrf_get_p(int dst, q4 sub, q4 b) {
    if (dst == 0) R G_D.pm[b];
    if (dst == 1) R G_D.u.cs.am[sub][b];
    if (dst == 2) R G_D.u.cs.em[sub][b];
    if (dst == 3) R G_D.u.cs.E0[b];
    if (dst == 4) R G_D.u.cs.A0[b];
    R G_RRF_PM[b];
}
Z b1 rrf_get_r(int dst, q4 sub, q4 b) {
    if (dst == 0) R G_D.q_[b];
    if (dst == 1) R G_D.u.cs.ar[sub][b];
    if (dst == 2) R G_D.u.cs.er[sub][b];
    if (dst == 3) R G_D.u.cs.E1[b];
    if (dst == 4) R G_D.u.cs.A1[b];
    R G_RRF_R[b];
}
Z b1 rrf_get_h(int dst, q4 sub, q4 b) {
    if (dst == 0) R G_D.h_[b];
    if (dst == 1) R G_D.u.cs.ah[sub][b];
    if (dst == 2) R G_D.u.cs.eh[sub][b];
    if (dst == 3) R G_D.u.cs.E2[b];
    if (dst == 4) R G_D.u.cs.A2[b];
    R G_RRF_H[b];
}

Z int rrf_idx(q4 dx, q4 xx, int q, q4 dl, int dst, q4 sub) {
    C;
    q4 n = 0, c = xx ^ dx, cy = SQ(xx, q) ^ dl;
    F(b, 31) {
        C;
        if (B(dx, b) != B(c, b)) { G_D.Q[n] = BIT32(b); G_D.R_[n++] = (b1)B(c, b + 1u); }
    }
    F(b, 32) { C; G_D.rw[b] = 0; rrf_set(dst, sub, b, 0u, 0, 0); }
    F(j, 32) {
        C;
        q4 v = SQ(BIT32(j), q);
        F(b, 32) { C; if (B(v, b)) G_D.rw[b] |= BIT32(j); }
    }
    F(b, 31) {
        C;
        if (B(dl, b) != B(cy, b)) { G_D.Q[n] = G_D.rw[b]; G_D.R_[n++] = (b1)B(cy, b + 1u); }
    }
    F(i, n) {
        C;
        q4 mv = G_D.Q[i];
        b1 rv = G_D.R_[i];
        W(mv) {
            C;
            q4 hi = mb(mv);
            if (rrf_get_h(dst, sub, hi)) {
                mv ^= rrf_get_p(dst, sub, hi);
                rv ^= rrf_get_r(dst, sub, hi);
            } else {
                rrf_set(dst, sub, hi, mv, rv, 1);
                break;
            }
        }
        if (!mv && rv) R 0;
    }
    R 1;
}

Z q4 bas_g(int src) {
    U;
    F(hi, 32) {
        U;
        if (rrf_get_h(src, 0, hi)) {
            F(h2, 32) {
                U;
                if (h2 != hi && rrf_get_h(src, 0, h2) && B(rrf_get_p(src, 0, h2), hi)) {
                    q4 p2 = rrf_get_p(src, 0, h2) ^ rrf_get_p(src, 0, hi);
                    b1 r2 = rrf_get_r(src, 0, h2) ^ rrf_get_r(src, 0, hi);
                    rrf_set(src, 0, h2, p2, r2, 1);
                }
            }
        }
    }
    q4 bs = 0, nf = 0;
    F(hi, 32) if (rrf_get_h(src, 0, hi) && rrf_get_r(src, 0, hi)) bs |= BIT32(hi);
    F(fb, 32) {
        U;
        if (!rrf_get_h(src, 0, fb)) {
            q4 v = BIT32(fb);
            F(hi, 32) if (rrf_get_h(src, 0, hi) && B(rrf_get_p(src, 0, hi), fb)) v |= BIT32(hi);
            G_D.vc[nf++] = v;
        }
    }
    G_RET_O = bs;
    R nf;
}

/* enm_dst: 0=e10, 1=e13, 2=a13 */
Z q4 enm_idx(q4 dx, q4 xx, int q, q4 dl, int dst, q4 mx) {
    if (!rrf_idx(dx, xx, q, dl, 0, 0)) R 0;
    q4 nf = bas_g(0), bs = G_RET_O, ct = 1, n = 0;
    if (dst == 0) G_D.u.cs.e10[0] = bs;
    else if (dst == 1) G_D.u.cs.e13[0] = bs;
    else G_D.u.cs.a13[0] = bs;
    F(k, nf) {
        U;
        if (ct * 2u > mx) R 0;
        F(i, ct) {
            U;
            if (dst == 0) G_D.u.cs.e10[ct + i] = G_D.u.cs.e10[i] ^ G_D.vc[k];
            else if (dst == 1) G_D.u.cs.e13[ct + i] = G_D.u.cs.e13[i] ^ G_D.vc[k];
            else G_D.u.cs.a13[ct + i] = G_D.u.cs.a13[i] ^ G_D.vc[k];
        }
        ct <<= 1;
    }
    F(i, ct) {
        U;
        q4 v = dst == 0 ? G_D.u.cs.e10[i] : dst == 1 ? G_D.u.cs.e13[i] : G_D.u.cs.a13[i];
        if (ck(v, dx, xx, dl, q)) {
            if (dst == 0) G_D.u.cs.e10[n++] = v;
            else if (dst == 1) G_D.u.cs.e13[n++] = v;
            else G_D.u.cs.a13[n++] = v;
        }
    }
    R n;
}

Z int nsg_g(q4 d, q4 x, int q, q4 lm, q4 lv_, int use_wi, q4 wi) {
    C;
    q4 xs = SQ(x, q), k = pp(xs);
    if (k > 22u) R 0;
    q4 lim = BIT32(k);
    W((use_wi ? G_D.u.cs.wc[wi].si : G_S10I) < lim) {
        C;
        q4 idx = use_wi ? G_D.u.cs.wc[wi].si++ : G_S10I++;
        q4 ds = sm(xs, idx);
        if ((ds & lm) == lv_ && rrf_idx(d, x, q, ds, 0, 0)) { G_RET_O = ds; R 1; }
    }
    R 0;
}

Z int nws_idx(q4 d, q4 mw, int q, q4 lm, q4 lv_, q4 wi) {
    for (;;) {
        C;
        if (G_D.u.cs.wc[wi].h && nsg_g(d, G_D.u.cs.wc[wi].x, q, lm, lv_, 1, wi)) {
            G_RET_X = G_D.u.cs.wc[wi].x;
            R 1;
        }
        if (!nex_idx(d, mw, wi)) { G_D.u.cs.wc[wi].h = 0; R 0; }
        G_D.u.cs.wc[wi].x = G_RET_X;
        G_D.u.cs.wc[wi].h = 1;
        G_D.u.cs.wc[wi].si = 0;
    }
}

/* dst: 0=e11, 1=e12, 2=G_E8_OUT */
Z q4 chs_idx(int iz, q4 dv, q4 xv, q4 dl, q4 a, q4 da, q4 b_, q4 db, q4 tg, int dst, q4 mx) {
    if (!iz && !rrf_idx(dv, xv, 1, dl, 0, 0)) R 0;
    q4 ap = a + da, bp = b_ + db, n = 0;
    int b;
    if (!iz || !G_CHZ.s) {
        G_CHZ.s = 1; G_CHZ.v[0] = 0; G_CHZ.b[0] = 0;
        F(i, 32) G_CHZ.c[i] = 0;
        b = 0;
    } else b = 31;
    W(b >= 0 && (iz || n < mx)) {
        U;
        if (b == 32) {
            q4 w = G_CHZ.v[32];
            if (ck(w, dv, xv, dl, 1) && (iz ? dc(a, da, b_, db, w, dv) : dc(w, dv, a, da, b_, db)) == tg) {
                if (dst == 0) G_D.u.cs.e11[n++] = w;
                else if (dst == 1) G_D.u.cs.e12[n++] = w;
                else { G_E8_OUT = w; n = 1; }
                if (iz) R 1;
            }
            b--;
            G;
        }
        if (G_CHZ.c[b] >= 2) { G_CHZ.c[b] = 0; b--; G; }
        q4 u = (q4)b, vb = G_CHZ.c[b]++, nv = G_CHZ.v[b] | shl32_c(vb, u);
        if (iz ? (G_D.u.cs.E2[b] && pr(nv & G_D.u.cs.E0[b]) != G_D.u.cs.E1[b])
               : (G_D.h_[b] && pr(nv & G_D.pm[b]) != G_D.q_[b])) G;
        int df = (iz ? ((int)(B(ap, u) ? B(bp, u) : (vb ^ B(xv, u))) - (int)(B(a, u) ? B(b_, u) : vb))
                     : ((int)B((vb ^ B(xv, u)) ? ap : bp, u) - (int)B(vb ? a : b_, u))) - (int)G_CHZ.b[b];
        if ((q4)(df & 1) != B(tg, u)) G;
        G_CHZ.v[b + 1] = nv;
        G_CHZ.b[b + 1] = (b1)(df < 0);
        if (b < 31) G_CHZ.c[b + 1] = 0;
        b++;
    }
    R n;
}

Z int na1_g(q4 a3, q4 a2, q4 a9, q4 M2) {
    C;
    q4 p3 = a3 + G_D.dA[13], p9 = a9 + G_D.dA[9];
    int b;
    if (!G_A10.s) {
        G_A10.s = 1; G_A10.a[0] = G_A10.b[0] = 0; G_A10.br[0] = 0;
        F(i, 32) G_A10.c[i] = 0;
        b = 0;
    } else b = 31;
    W(b >= 0) {
        C;
        if (b == 32) {
            if (ck(G_A10.a[32], G_D.dA[10], G_D.xA[10], G_D.dS0[10], 0)) {
                G_RET_O = G_A10.a[32];
                G_RET_O1 = G_A10.b[32];
                R 1;
            }
            b--;
            G;
        }
        if (G_A10.c[b] >= 4) { G_A10.c[b] = 0; b--; G; }
        q4 u = (q4)b, ab = G_A10.c[b]++, t0 = ab & 1u, t1 = ab >> 1;
        q4 na0 = G_A10.a[b] | shl32_c(t0, u);
        if (G_D.u.cs.A2[b] && pr(na0 & G_D.u.cs.A0[b]) != G_D.u.cs.A1[b]) G;
        q4 t0p = t0 ^ B(G_D.xA[10], u), t2 = B(a2, u), t2p = t2 ^ B(G_D.xA[12], u), bm = B(M2, u);
        if (MJ(t2, t1, t0) != bm) G;
        int d2 = (int)MJ(t1, t0p, B(p9, u)) - (int)MJ(t1, t0, B(a9, u)) - (int)B(G_A10.br[b], 0);
        int d3 = (int)MJ(t2p, t1, t0p) - (int)bm - (int)B(G_A10.br[b], 1);
        int d4 = (int)MJ(B(p3, u), t2p, t1) - (int)MJ(B(a3, u), t2, t1) - (int)B(G_A10.br[b], 2);
        if ((q4)(d2 & 1) != B(G_D.dMj[12], u) || (q4)(d3 & 1) != B(G_D.dMj[13], u) || (q4)(d4 & 1) != B(G_D.dMj[14], u)) G;
        G_A10.a[b + 1] = na0;
        G_A10.b[b + 1] = G_A10.b[b] | shl32_c(t1, u);
        G_A10.br[b + 1] = (b1)((d2 < 0) | ((d3 < 0) << 1) | ((d4 < 0) << 2));
        if (b < 31) G_A10.c[b + 1] = 0;
        b++;
    }
    R 0;
}

Z q4 stw_g(q4 r) {
    U;
    q4 A1 = G_D.A[r - 1], A2 = G_D.A[r - 2], A3 = G_D.A[r - 3];
    q4 E1 = G_D.E_[r - 1], E2 = G_D.E_[r - 2], E3 = G_D.E_[r - 3];
    q4 t1 = G_D.E_[r - 4] + S1(E1) + CH(E1, E2, E3) + K39[r];
    q4 ba = t1 + S0(A1) + MJ(A1, A2, A3), be = G_D.A[r - 4] + t1;
    if (r < 17u && (dc(E1, G_D.dE[r - 1], E2, G_D.dE[r - 2], E3, G_D.dE[r - 3]) != G_D.dCh[r]
                 || dm(A1, G_D.dA[r - 1], A2, G_D.dA[r - 2], A3, G_D.dA[r - 3]) != G_D.dMj[r])) R 0;
    q4 Ap1 = A1 + G_D.dA[r - 1], Ap2 = A2 + G_D.dA[r - 2], Ep1 = E1 + G_D.dE[r - 1], Ep2 = E2 + G_D.dE[r - 2];
    q4 ix = r - 14u, ns = 0, dc19 = H9 - G_D.dA[15] - G_D.dE[15], wl[33];
    b1 c[32], ca[33], ce[33], cc[33], cm[33], c9[33];
    F(i, 32) c[i] = 0;
    wl[0] = 0; ca[0] = ce[0] = cc[0] = cm[0] = c9[0] = 0;
    int b = 0;
    W(b >= 0 && (r == 17u || ns < 64u)) {
        U;
        if (b == 32) {
            q4 wv = wl[32], ar = ba + wv, er = be + wv, wp = wv + G_D.dW[r];
            if (ck(er, G_D.dE[r], G_D.xE[r], G_D.dS1[r], 1)) {
                if (r < 17u) {
                    if (ck(ar, G_D.dA[r], G_D.xA[r], G_D.dS0[r], 0) && (r != 16u || s1(wp) - s1(wv) == 0u - G_D.dW[11])) {
                        G_D.u.cs.ws[ix][ns] = wv;
                        G_D.u.cs.as[ix][ns] = ar;
                        G_D.u.cs.es[ix][ns] = er;
                        ns++;
                    }
                } else if (s1(wp) - s1(wv) == 0u - G_D.dW[12] && !((ar ^ A1) & HA)) {
                    q4 er7 = er + G_D.dE[17];
                    q4 dt1 = G_D.dE[14] + S1(er7) - S1(er) + CH(er7, Ep1, Ep2) - CH(er, E1, E2);
                    if (!(G_D.dA[14] + dt1) && dt1 + MJ(ar, Ap1, Ap2) - MJ(ar, A1, A2) == HI
                        && G_D.dA[15] + G_D.dE[15] + CH(HV, er7, Ep1) - CH(HV, er, E1) == H9) {
                        G_D.W_[17] = wv; G_D.A[17] = ar; G_D.E_[17] = er;
                        q4 t8 = G_D.E_[14] + S1(er) + CH(er, E1, E2) + K39[18];
                        G_D.s18e = G_D.A[14] + t8;
                        G_D.s18a = t8 + S0(ar) + MJ(ar, A1, A2);
                        R 1;
                    }
                }
            }
            b--;
            G;
        }
        if (c[b] >= 2) { c[b] = 0; b--; G; }
        q4 u = (q4)b, wb = c[b]++, sa = B(ba, u) + wb + ca[b], se = B(be, u) + wb + ce[b];
        q4 nw = wl[b] | shl32_c(wb, u);
        if ((r < 17u && G_D.u.cs.ah[ix][b] && pr((ba + nw) & G_D.u.cs.am[ix][b]) != G_D.u.cs.ar[ix][b])
            || (G_D.u.cs.eh[ix][b] && pr((be + nw) & G_D.u.cs.em[ix][b]) != G_D.u.cs.er[ix][b])) G;
        q4 eb = se & 1u, ab = sa & 1u, ep = eb ^ B(G_D.xE[r], u), ap = r < 17u ? (ab ^ B(G_D.xA[r], u)) : ab;
        if (r == 17u && B(HA, u) && ab != B(A1, u)) G;
        int dfc = (int)B(ep ? Ep1 : Ep2, u) - (int)B(eb ? E1 : E2, u) - (int)cc[b];
        if ((q4)(dfc & 1) != B(G_D.dCh[r + 1], u)) G;
        int dfm = (int)B(ap ? (Ap1 | Ap2) : (Ap1 & Ap2), u) - (int)B(ab ? (A1 | A2) : (A1 & A2), u) - (int)cm[b];
        if ((q4)(dfm & 1) != B(G_D.dMj[r + 1], u)) G;
        int df9 = 0;
        if (r == 17u) {
            df9 = (int)(B(HV, u) ? ep : B(Ep1, u)) - (int)(B(HV, u) ? eb : B(E1, u)) - (int)c9[b];
            if ((q4)(df9 & 1) != B(dc19, u)) G;
        }
        wl[b + 1] = nw;
        ca[b + 1] = (b1)(sa >> 1);
        ce[b + 1] = (b1)(se >> 1);
        cc[b + 1] = (b1)(dfc < 0);
        cm[b + 1] = (b1)(dfm < 0);
        c9[b + 1] = (b1)(df9 < 0);
        if (b < 31) c[b + 1] = 0;
        b++;
    }
    R ns;
}

Z int s14_g(void) {
    C;
    q4 n4 = stw_g(14);
    F(i4, n4) {
        C;
        G_D.W_[14] = G_D.u.cs.ws[0][i4]; G_D.A[14] = G_D.u.cs.as[0][i4]; G_D.E_[14] = G_D.u.cs.es[0][i4];
        q4 n5 = stw_g(15);
        F(i5, n5) {
            C;
            G_D.W_[15] = G_D.u.cs.ws[1][i5]; G_D.A[15] = G_D.u.cs.as[1][i5]; G_D.E_[15] = G_D.u.cs.es[1][i5];
            q4 n6 = stw_g(16);
            F(i6, n6) {
                C;
                G_D.W_[16] = G_D.u.cs.ws[2][i6]; G_D.A[16] = G_D.u.cs.as[2][i6]; G_D.E_[16] = G_D.u.cs.es[2][i6];
                if (stw_g(17)) R 1;
            }
        }
    }
    R 0;
}

Z q8 fib_cnt(q4 A4, q4 a3, q4 E8, q4 e7, q4 c6, q4 f0) {
    q8 dp[4] = {1, 0, 0, 0};
    F(b, 31) {
        if (!d_chg_g(1ULL)) R 0;
        q8 nd[4] = {0, 0, 0, 0};
        q4 a4b = B(A4, b), a3b = B(a3, b), e8b = B(E8, b), e7b = B(e7, b), c6b = B(c6, b), fb = B(f0, b);
        F(st, 4) {
            q8 v = dp[st];
            if (!v) G;
            int ce = (int)(st >> 1), bf = (int)(st & 1u);
            for (int a2 = 0; a2 < 2; a2++) {
                int se = a2 + (int)c6b + ce;
                int d = (int)MJ(a4b, a3b, (q4)a2) - (e8b ? (int)e7b : (se & 1)) - bf;
                if ((d & 1) == (int)fb) nd[((se >> 1) << 1) | (d < 0)] += v;
            }
        }
        F(k, 4) dp[k] = nd[k];
    }
    R dp[0] + dp[1] + dp[2] + dp[3];
}

Z q4 rv2_g(q4 e9, q4 e8, q4 d9, q4 x9, q4 d_) {
    q4 rv = 0, br = 0, ep = e9 + d9;
    F(b, 32) {
        C;
        if (B(x9, b)) {
            F(q, 2) {
                int df = (int)(B(ep, b) ? B(e8, b) : q) - (int)(B(e9, b) ? B(e8, b) : q) - (int)br;
                if ((q4)(df & 1) == B(d_, b)) { if (q) rv |= BIT32(b); br = (q4)(df < 0); break; }
            }
        } else br = (q4)(-(int)br < 0);
    }
    R rv;
}

Z q4 e7f_g(q4 A4, q4 A5, q4 A6, q4 A7, q4 E8, q4 E9, q4 E10, q4 E11, q4 dW11, q4 l0, q4 l1, q4 rm, q4 rv) {
    q4 eb = A7 - S0(A6) - MJ(A6, A5, A4), cb = A6 - S0(A5), s9 = S1(E9);
    q4 cw = E11 - A7 - S1(E10) - CH(E10, E9, E8) - K39[11], fm = ~rm & 0x7fffffffu;
    q4 ni = 0, sub = 0, ne = 0;
    G_TW = 0;
    do {
        U;
        if (ne++ >= (1u << 21)) break;
        q4 e7 = rv | sub, wt = f11w(cw - e7, dW11);
        if (wt) {
            q4 a3 = e7 - eb, c6 = cb - MJ(A5, A4, a3);
            q4 l = (E10 - A6 - c6 - s9 - CH(E9, E8, e7) - K39[10]) & 0x7ffu;
            if ((l == l0 || l == l1) && ni < 256u) {
                G_D.u.cs.i3[ni] = a3;
                G_D.u.cs.i7[ni] = e7;
                G_D.u.cs.i6[ni] = c6;
                G_D.u.cs.iw[ni++] = wt;
                G_TW += wt;
            }
        }
        sub = (sub - fm) & fm;
    } W(sub);
    R ni;
}

Z q8 fsc_g(q4 A4, q4 E8, q4 ni, q4 f0) {
    q8 sc = 0;
    F(i, ni) {
        U;
        q8 fc = fib_cnt(A4, G_D.u.cs.i3[i], E8, G_D.u.cs.i7[i], G_D.u.cs.i6[i], f0);
        if (G_SP >= CD) R 0;
        sc += (fc >> 10) * G_D.u.cs.iw[i];
    }
    R sc;
}

Z q4 el8_g(q4 rm, q4 rv) {
    U;
    q4 mw0 = f11w(G_D.wb, G_D.dW[11]), mw1 = f11w(G_D.wb | G_D.wsb, G_D.dW[11]);
    if (!G_D.wm || !mw0 || !mw1) R 0;
    q4 ni = e7f_g(G_D.A[4], G_D.A[5], G_D.A[6], G_D.A[7], G_D.E_[8], G_D.E_[9], G_D.E_[10], G_D.E_[11],
                  G_D.dW[11], 0x28fu, 0x26fu, rm, rv);
    if (G_TW < mw0 * 4u || !ni) R 0;
    q8 bs = 0;
    q4 bf = 0;
    F(fi, 1024) {
        U;
        q4 f0 = (0x76fa0003u + ((fi >> 6) << 12) + ((fi & 63u) << 6)) & 0x7fffffffu;
        q8 sc = fsc_g(G_D.A[4], G_D.E_[8], ni, f0);
        if (G_SP >= CD) R 0;
        if (sc > bs) { bs = sc; bf = f0; }
    }
    G_D.f0 = bf;
    R bs > 0 ? 1u : 0u;
}

int disc_w11_hint_h930_bounded(u32 dw) {
    CHG(1ULL);
    for (q4 i = 1; i < (1u << 23); i++) {
        C;
        q4 w0 = i * 0x9e3779b9u;
        if (!f11w(w0, dw)) G;
        q4 wp = w0 + dw, s0w = s0(w0), d0 = s0(wp) - s0w;
        q4 dx = wp ^ w0, wf = (dw ^ (dx ^ dw)) & 0x7fffffffu, sx = s0(dx), sf = 0, fm = 0;
        F(b, 32) { C; if (B(sx, b) && !f11d(B(s0w, b) ? d0 + shl32_c(2u, b) : d0 - shl32_c(2u, b))) sf |= BIT32(b); }
        F(b, 32) { C; if (!B(wf, b) && !(s0(BIT32(b)) & sf)) fm |= BIT32(b); }
        if (pp(fm) >= 12u) {
            q4 sfm = fm, bs = w0 & ~fm, sub = 0, ok = 1;
            F(k, 32) { C; if (pp(sfm) > 12u) sfm &= sfm - 1u; }
            do {
                C;
                if (!f11w(bs | sub, dw)) { ok = 0; break; }
                sub = (sub - sfm) & sfm;
            } W(sub);
            if (ok) { G_W11_BO = bs; G_W11_MO = fm; G_W11_SO = sfm; R 1; }
        }
    }
    R 0;
}

I L lz(b1 c) { L r = {{0, ((q8)(c & 1u)) << 63}}; R r; }
I L lv(q4 v) {
    L r = {{0, 0}};
    if (v < 64u) r.w[0] = shl64_c(1ULL, v);
    else r.w[1] = shl64_c(1ULL, v - 64u);
    R r;
}
I L lx(L a, L b) { a.w[0] ^= b.w[0]; a.w[1] ^= b.w[1]; R a; }
#define LI(a) (((a).w[0] | ((a).w[1] & ~LBIT)) == 0)
#define LF(a) lx((a), lz(1))
I int lc(L a, L b) {
    q8 a1 = a.w[1] & ~LBIT, b1_ = b.w[1] & ~LBIT;
    R a.w[0] != b.w[0] ? (a.w[0] < b.w[0] ? -1 : 1) : a1 != b1_ ? (a1 < b1_ ? -1 : 1) : 0;
}

Z int cy_et(void) {
    C;
    G_D.u.s3b.t.bk = G_D.u.s3b.e.bk;
    G_D.u.s3b.t.bu = G_D.u.s3b.e.bu;
    G_D.u.s3b.t.nc = G_D.u.s3b.e.nc;
    F(i, 32) { C; G_D.u.s3b.t.m[i] = G_D.u.s3b.e.m[i]; G_D.u.s3b.t.r[i] = G_D.u.s3b.e.r[i]; }
    F(i, 30) { C; G_D.u.s3b.t.v[i] = G_D.u.s3b.e.v[i]; }
    F(i, 12) { C; G_D.u.s3b.t.k[i] = G_D.u.s3b.e.k[i]; }
    R 1;
}

Z L sand_g(L a, L b) {
    if (!d_chg_g(1ULL)) R lz(0);
    if (LI(a)) R LC(a) ? b : lz(0);
    if (LI(b)) R LC(b) ? a : lz(0);
    int c = lc(a, b);
    if (!c) R LC(a) == LC(b) ? a : lz(0);
    if (c > 0) { L t = a; a = b; b = t; }
    F(i, G_D.u.s3b.na) {
        if (!d_chg_g(1ULL)) R lz(0);
        if (LC(G_D.u.s3b.a[i]) == LC(a) && LC(G_D.u.s3b.b[i]) == LC(b)
            && !lc(G_D.u.s3b.a[i], a) && !lc(G_D.u.s3b.b[i], b))
            R lv(G_D.u.s3b.bv + i);
    }
    if (G_D.u.s3b.na < 96u) {
        q4 id = G_D.u.s3b.na++;
        G_D.u.s3b.a[id] = a;
        G_D.u.s3b.b[id] = b;
        R lv(G_D.u.s3b.bv + id);
    }
    R lz(0);
}
#define SOR_G(a, b) LF(sand_g(LF(a), LF(b)))
Z L smj_g(L u, L c, L y) {
    if (LI(u)) R LC(u) ? SOR_G(c, y) : sand_g(c, y);
    if (LI(c)) R LC(c) ? SOR_G(u, y) : sand_g(u, y);
    if (LI(y)) R LC(y) ? SOR_G(u, c) : sand_g(u, c);
    R !G_D.u.s3b.mm ? lx(y, sand_g(lx(y, u), lx(y, c))) :
      G_D.u.s3b.mm == 1u ? lx(u, sand_g(lx(u, y), lx(u, c))) :
                           lx(c, sand_g(lx(c, y), lx(c, u)));
}

/* t_sel: 0 = G_D.u.s3b.e, 1 = G_D.u.s3b.t */
Z int sadd_t(int t_sel, q4 m, L r, int ec) {
    C;
    W(m) {
        C;
        q4 h = mb(m);
        q4 tm = t_sel ? G_D.u.s3b.t.m[h] : G_D.u.s3b.e.m[h];
        if (tm) {
            m ^= tm;
            r = lx(r, t_sel ? G_D.u.s3b.t.r[h] : G_D.u.s3b.e.r[h]);
        } else {
            if (t_sel) { G_D.u.s3b.t.m[h] = m; G_D.u.s3b.t.r[h] = r; }
            else { G_D.u.s3b.e.m[h] = m; G_D.u.s3b.e.r[h] = r; }
            R 1;
        }
    }
    if (ec && !(LI(r) && !LC(r))) {
        if (t_sel) { if (G_D.u.s3b.t.nc < 12) G_D.u.s3b.t.k[G_D.u.s3b.t.nc++] = r; }
        else { if (G_D.u.s3b.e.nc < 12) G_D.u.s3b.e.k[G_D.u.s3b.e.nc++] = r; }
    }
    R 0;
}

Z int sev_t(int t_sel, q4 m) {
    C;
    L r = lz(0);
    W(m) {
        C;
        q4 h = mb(m);
        q4 tm = t_sel ? G_D.u.s3b.t.m[h] : G_D.u.s3b.e.m[h];
        if (tm) { m ^= tm; r = lx(r, t_sel ? G_D.u.s3b.t.r[h] : G_D.u.s3b.e.r[h]); }
        else R 0;
    }
    G_SEV_O = r;
    R 1;
}

I L ly(q4 v, q4 yk) {
    R (yk < 4u && v == 22u) ? lz((b1)(yk & 1u)) :
      (yk < 4u && v == 23u) ? lz((b1)((yk >> 1) & 1u)) : lv(v);
}

Z int sprop_t(int t_sel, q4 yk) {
    int ch_ = 1;
    for (q4 it = 0; it < 96u && ch_; it++) {
        C;
        ch_ = 0;
        for (q4 b = 6; b <= 29u; b++) {
            C;
            q4 bk = t_sel ? G_D.u.s3b.t.bk : G_D.u.s3b.e.bk;
            q4 bu = t_sel ? G_D.u.s3b.t.bu : G_D.u.s3b.e.bu;
            if (!B(bk, b)) G;
            if (!B(bu, b)) {
                if (t_sel) G_D.u.s3b.t.bu |= BIT32(b);
                else G_D.u.s3b.e.bu |= BIT32(b);
                L vb = t_sel ? G_D.u.s3b.t.v[b] : G_D.u.s3b.e.v[b];
                if (sadd_t(t_sel, G_D.u.s3b.k_[b] ^ BIT32(b), lx(ly(b - 6u, yk), vb), 1)) ch_ = 1;
            }
            bk = t_sel ? G_D.u.s3b.t.bk : G_D.u.s3b.e.bk;
            if (b < 29u && !B(bk, b + 1u)) {
                L y = ly(b - 6u, yk);
                L vb = t_sel ? G_D.u.s3b.t.v[b] : G_D.u.s3b.e.v[b];
                if (B(0x11002400u, b)) {
                    L nv = SOR_G(y, vb);
                    if (t_sel) { G_D.u.s3b.t.v[b + 1u] = nv; G_D.u.s3b.t.bk |= BIT32(b + 1u); }
                    else { G_D.u.s3b.e.v[b + 1u] = nv; G_D.u.s3b.e.bk |= BIT32(b + 1u); }
                    ch_ = 1;
                } else if (sev_t(t_sel, BIT32(b))) {
                    L nv = smj_g(G_SEV_O, vb, y);
                    if (t_sel) { G_D.u.s3b.t.v[b + 1u] = nv; G_D.u.s3b.t.bk |= BIT32(b + 1u); }
                    else { G_D.u.s3b.e.v[b + 1u] = nv; G_D.u.s3b.e.bk |= BIT32(b + 1u); }
                    ch_ = 1;
                } else if (sev_t(t_sel, G_D.u.s3b.k_[b])) {
                    L nv = smj_g(lx(lx(G_SEV_O, y), vb), vb, y);
                    if (t_sel) { G_D.u.s3b.t.v[b + 1u] = nv; G_D.u.s3b.t.bk |= BIT32(b + 1u); }
                    else { G_D.u.s3b.e.v[b + 1u] = nv; G_D.u.s3b.e.bk |= BIT32(b + 1u); }
                    ch_ = 1;
                }
            }
        }
        for (q4 b = 7; b <= 29u; b++) {
            C;
            q4 bk = t_sel ? G_D.u.s3b.t.bk : G_D.u.s3b.e.bk;
            if (!B(bk, b)) {
                if (sev_t(t_sel, G_D.u.s3b.k_[b] ^ BIT32(b))) {
                    L nv = lx(G_SEV_O, ly(b - 6u, yk));
                    if (t_sel) {
                        G_D.u.s3b.t.v[b] = nv;
                        G_D.u.s3b.t.bk |= BIT32(b);
                        G_D.u.s3b.t.bu |= BIT32(b);
                    } else {
                        G_D.u.s3b.e.v[b] = nv;
                        G_D.u.s3b.e.bk |= BIT32(b);
                        G_D.u.s3b.e.bu |= BIT32(b);
                    }
                    ch_ = 1;
                }
            }
        }
        CK;
    }
    R 1;
}

Z int arow_g(L f) {
    C;
    b2 t[16];
    q4 k = 0;
    FE(f, id) if (k < 16u) t[k++] = (b2)id; }
    if (k < 2u) R 1;
    F(i, G_S3_NRO) {
        C;
        if (G_D.u.s3b.l[i] == k) {
            int eq = 1;
            F(j, k) if (G_D.u.s3b.d[i][j] != t[j]) { eq = 0; break; }
            if (eq) R 1;
        }
    }
    if (G_S3_NRO < 16u) {
        C;
        F(j, k) G_D.u.s3b.d[G_S3_NRO][j] = t[j];
        G_D.u.s3b.l[G_S3_NRO] = (b1)k;
        G_S3_NRO++;
    }
    R 1;
}

Z q4 paar_g(q4 nr, q8 sd, int emit_out, int r4) {
    q4 xs = 0, ng = 0;
    b2 nc = 1024;
    q8 rg = sd * 6364136223846793005ULL + 1ULL;
    if (emit_out) {
        F(i, G_D.u.s3b.na) {
            U;
            if ((r4 || G_D.u.s3b.g[i]) && ng < 64u)
                G_S3_OUT[ng++] = (1ULL << 48) | ((q8)(G_D.u.s3b.bv + i) << 32) | ((q8)(2u * i) << 16) | (2u * i + 1u);
        }
    }
    for (q4 it = 0; it < 64u && nc < 32768u; it++) {
        U;
        F(i, 64) { U; G_D.u.s3b.h[i] = G_D.u.s3b.z[i] = 0; }
        b2 bc = 1;
        q4 bp = 0, nt = 0;
        F(r, nr) {
            U;
            q4 l = G_D.u.s3b.l[r];
            F(i, l) {
                U;
                for (q4 j = i + 1u; j < l; j++) {
                    U;
                    b2 a = G_D.u.s3b.d[r][i], b = G_D.u.s3b.d[r][j];
                    q4 k = a > b ? (((q4)b << 16) | a) : (((q4)a << 16) | b);
                    q4 h = (k * 2654435761u) & 63u;
                    F(p, 64) { U; if (!G_D.u.s3b.h[h] || G_D.u.s3b.h[h] == k) break; h = (h + 1u) & 63u; }
                    if (!G_D.u.s3b.h[h]) G_D.u.s3b.h[h] = k;
                    b2 c = ++G_D.u.s3b.z[h];
                    if (c > bc) { bc = c; bp = k; nt = 1; }
                    else if (c == bc && bc >= 2u && sd && !((rg = rg * 6364136223846793005ULL + 1ULL) % (++nt))) bp = k;
                }
            }
        }
        if (bc < 2u) break;
        b2 pa_ = (b2)(bp >> 16), pb = (b2)(bp & 65535u), nv = nc++;
        if (emit_out && ng < 64u)
            G_S3_OUT[ng++] = (2ULL << 48) | ((q8)nv << 32) | ((q8)pa_ << 16) | pb;
        xs++;
        F(r, nr) {
            U;
            q4 l = G_D.u.s3b.l[r];
            int ha = 0, hb = 0;
            F(j, l) { U; if (G_D.u.s3b.d[r][j] == pa_) ha = 1; else if (G_D.u.s3b.d[r][j] == pb) hb = 1; }
            if (!ha || !hb) G;
            q4 nl = 0;
            F(j, l) { U; if (G_D.u.s3b.d[r][j] != pa_ && G_D.u.s3b.d[r][j] != pb) G_D.u.s3b.d[r][nl++] = G_D.u.s3b.d[r][j]; }
            G_D.u.s3b.d[r][nl++] = nv;
            G_D.u.s3b.l[r] = (b1)nl;
        }
    }
    F(r, nr) {
        U;
        if (G_D.u.s3b.l[r] > 1u) {
            xs += G_D.u.s3b.l[r] - 1u;
            if (emit_out) {
                for (q4 j = 1; j < G_D.u.s3b.l[r] && ng < 64u; j++) {
                    U;
                    G_S3_OUT[ng++] = (2ULL << 48) | ((q8)(2048u + r) << 32)
                                   | ((q8)G_D.u.s3b.d[r][j - 1u] << 16) | G_D.u.s3b.d[r][j];
                }
            }
        }
    }
    if (emit_out) G_S3_NGO = ng;
    R xs;
}

Z int schk_g(q4 sl, q4 yk) {
    C;
    Z const b1 sb[5] = {9, 12, 19, 20, 26};
    q4 nc = 0;
    F(i, G_D.u.s3b.t.nc) if (nc < 11u) G_D.u.s3b.c[sl][nc++] = G_D.u.s3b.t.k[i];
    F(si, 5) {
        C;
        q4 b = sb[si];
        L y = ly(b - 6u, yk), p_;
        if (B(0x11002400u, b)) p_ = SOR_G(y, G_D.u.s3b.t.v[b]);
        else {
            L uv = lz(0);
            if (sev_t(1, BIT32(b))) uv = G_SEV_O;
            p_ = smj_g(uv, G_D.u.s3b.t.v[b], y);
        }
        L df = lx(p_, G_D.u.s3b.t.v[b + 1u]);
        if (!(LI(df) && !LC(df)) && nc < 11u) G_D.u.s3b.c[sl][nc++] = df;
        CK;
    }
    W(nc < 11u) G_D.u.s3b.c[sl][nc++] = lz(0);
    R 1;
}

Z int sbld_g(q4 bv, q4 mm, q4 bk, q4 bkt) {
    C;
    Z const b1 gsw[5] = {0, 0, 0, 2, 0}, gb[5] = {6, 29, 27, 27, 31};
    G_D.u.s3b.bv = bv; G_D.u.s3b.mm = mm; G_D.u.s3b.na = 0;
    F(i, 32) G_D.u.s3b.e.m[i] = 0;
    G_D.u.s3b.e.bk = bk; G_D.u.s3b.e.bu = G_D.u.s3b.e.nc = 0;
    G_D.u.s3b.e.v[6] = lz(0);
    F(i, 12) { sadd_t(0, G_D.u.s3b.q[i], lz(G_D.u.s3b.p[i]), 0); CK; }
    sadd_t(0, G_D.u.s3b.q[12], lv(25), 0);
    if (bv == 29u) R 1;
    if (!sprop_t(0, bkt)) R 0;
    F(bm, 32) {
        if (!cy_et()) R 0;
        F(d, 5) {
            b1 v = (b1)B(bm, d);
            if (gsw[d] == 2u) { G_D.u.s3b.t.bk |= BIT32(gb[d]); G_D.u.s3b.t.v[gb[d]] = lz(v); }
            else sadd_t(1, BIT32(gb[d]), lz(v), 1);
            if (!sprop_t(1, bkt)) R 0;
        }
        if (!schk_g(bm, bkt)) R 0;
    }
    R 1;
}

Z int srows_g(q4 msk, int r4) {
    C;
    q4 na = 0, nb = r4 >= 0 ? 2u : 32u, bv = G_D.u.s3b.bv;
    G_S3_NRO = 0;
    F(i, G_D.u.s3b.na) { C; G_D.u.s3b.g[i] = (b1)(r4 >= 0); }
    if (r4 < 0) {
        F(ci, 11) if (B(msk, ci)) F(bm, 32) {
            C;
            FE(G_D.u.s3b.c[bm][ci], id) if (id >= bv && id < bv + 96u) G_D.u.s3b.g[id - bv] = 1; }
        }
    }
    for (int i = (int)G_D.u.s3b.na - 1; i >= 0; i--) {
        C;
        if (G_D.u.s3b.g[i]) {
            na++;
            FE(G_D.u.s3b.a[i], id) if (id >= bv && id < bv + 96u) G_D.u.s3b.g[id - bv] = 1; }
            FE(G_D.u.s3b.b[i], id) if (id >= bv && id < bv + 96u) G_D.u.s3b.g[id - bv] = 1; }
        }
    }
    F(i, G_D.u.s3b.na) {
        C;
        if (G_D.u.s3b.g[i] && (!arow_g(G_D.u.s3b.a[i]) || !arow_g(G_D.u.s3b.b[i]))) R 0;
    }
    F(ci, 11) if (r4 >= 0 || B(msk, ci)) F(bm, nb) if (!arow_g(G_D.u.s3b.c[bm][ci])) R 0;
    if (r4 > 0) F(u, 2) F(b, 32) if (!arow_g(G_D.u.s3b.u[u][b])) R 0;
    G_S3_NAO = na;
    R 1;
}

Z void zero_s3b(void) {
    L z0 = {{0, 0}};
    F(i, 96) { G_D.u.s3b.a[i] = z0; G_D.u.s3b.b[i] = z0; G_D.u.s3b.g[i] = 0; }
    F(i, 32) F(j, 11) G_D.u.s3b.c[i][j] = z0;
    F(i, 2) F(j, 32) G_D.u.s3b.u[i][j] = z0;
    F(i, 32) { G_D.u.s3b.e.m[i] = 0; G_D.u.s3b.e.r[i] = z0; G_D.u.s3b.t.m[i] = 0; G_D.u.s3b.t.r[i] = z0; G_D.u.s3b.k_[i] = 0; }
    F(i, 30) { G_D.u.s3b.e.v[i] = z0; G_D.u.s3b.t.v[i] = z0; }
    F(i, 12) { G_D.u.s3b.e.k[i] = z0; G_D.u.s3b.t.k[i] = z0; }
    G_D.u.s3b.e.bk = G_D.u.s3b.e.bu = 0; G_D.u.s3b.e.nc = 0;
    G_D.u.s3b.t.bk = G_D.u.s3b.t.bu = 0; G_D.u.s3b.t.nc = 0;
    F(i, 64) { G_D.u.s3b.o[i] = 0; G_D.u.s3b.z[i] = 0; G_D.u.s3b.h[i] = 0; }
    F(i, 16) { G_D.u.s3b.l[i] = 0; F(j, 16) G_D.u.s3b.d[i][j] = 0; }
    F(i, 13) { G_D.u.s3b.q[i] = 0; G_D.u.s3b.p[i] = 0; }
    G_D.u.s3b.na = G_D.u.s3b.bv = G_D.u.s3b.mm = 0;
}

int disc_s3b_6c_h930_bounded(void) {
    CHG(1ULL);
    zero_s3b();
    F(j, 32) {
        C;
        q4 v = s0(BIT32(j));
        F(b, 32) { C; if (B(v, b)) G_D.u.s3b.k_[b] |= BIT32(j); }
    }
    q4 ei = 0;
    F(b, 6) { C; G_D.u.s3b.q[ei] = G_D.u.s3b.k_[b] ^ BIT32(b); G_D.u.s3b.p[ei++] = 0; }
    F(b, 32) { C; if (B(0x11002400u, b)) { G_D.u.s3b.q[ei] = G_D.u.s3b.k_[b]; G_D.u.s3b.p[ei++] = 0; } }
    G_D.u.s3b.q[ei] = G_D.u.s3b.k_[0] ^ G_D.u.s3b.k_[11]; G_D.u.s3b.p[ei++] = 0;
    G_D.u.s3b.q[ei] = G_D.u.s3b.k_[3] ^ G_D.u.s3b.k_[20]; G_D.u.s3b.p[ei++] = 1;
    G_D.u.s3b.q[12] = G_D.u.s3b.k_[2] ^ G_D.u.s3b.k_[30]; G_D.u.s3b.p[12] = 0;
    F(bkt, 4) {
        C;
        q4 bc = ~0u, bp = 0, bm = 0, ba = 0, bo = 0, bx = 0;
        F(mm, 3) {
            C;
            if (!sbld_g(26, mm, 1u << 6, bkt)) R 0;
            for (q4 msk = 1; msk < 2048u; msk++) {
                C;
                q4 k = pp(msk);
                if (k < 4u || k > 8u) G;
                if (!srows_g(msk, -1)) R 0;
                q4 na = G_S3_NAO, nr = G_S3_NRO;
                if (!na || !nr) G;
                q4 nx = paar_g(nr, 0, 0, 0), no = 32u * (k - 1u) + 31u, cst = nx + na + no;
                CK;
                if (cst < bc) { bc = cst; bp = mm; bm = msk; ba = na; bo = no; bx = nx; }
            }
        }
        if (!bm || !sbld_g(26, bp, 1u << 6, bkt)) R 0;
        for (q8 sd = 0; sd <= 600ULL; sd++) {
            C;
            if (!srows_g(bm, -1)) R 0;
            q4 nx = paar_g(G_S3_NRO, sd, 1, 0);
            CK;
            G_D.s3_ong[bkt] = G_S3_NGO;
            F(qi, 64) G_D.u.s3b.o[qi] = G_S3_OUT[qi];
            if (!sd || nx < bx) bx = nx;
        }
        G_D.s3_op[bkt] = bp; G_D.s3_om[bkt] = bm; G_D.s3_ox[bkt] = bx;
        G_D.s3_oa[bkt] = ba; G_D.s3_oo[bkt] = bo;
        if (bkt < 2u) {
            if (!sbld_g(29, bp, (1u << 6) | (1u << 27), 4)) R 0;
            G_D.u.s3b.e.v[27] = lv(25);
            sadd_t(0, 1u << 27, lv(26), 1);
            sadd_t(0, 1u << 29, lv(27), 1);
            sadd_t(0, 1u << 6, lv(28), 1);
            if (!sprop_t(0, 4)) R 0;
            F(u25, 2) {
                C;
                if (!cy_et()) R 0;
                sadd_t(1, 1u << 25, lz((b1)u25), 1);
                if (!sprop_t(1, 4)) R 0;
                F(b, 32) { C; if (sev_t(1, BIT32(b))) G_D.u.s3b.u[u25][b] = G_SEV_O; }
                if (!schk_g(u25, 4)) R 0;
            }
            q4 bp1 = ~0u, bt = ~0u;
            for (q8 sd = 0; sd < 64ULL; sd++) {
                C;
                if (!srows_g(0, 0)) R 0;
                q4 x1 = paar_g(G_S3_NRO, sd, 0, 1);
                CK;
                if (x1 + G_D.u.s3b.na + 20u < bp1) bp1 = x1 + G_D.u.s3b.na + 20u;
                if (!srows_g(0, 1)) R 0;
                q4 xt = paar_g(G_S3_NRO, sd, 1, 1);
                CK;
                G_D.s3_rng[bkt] = G_S3_NGO;
                F(qi, 64) G_D.u.s3b.o[qi] = G_S3_OUT[qi];
                if (xt + G_D.u.s3b.na + 20u < bt) bt = xt + G_D.u.s3b.na + 20u;
            }
            G_D.s3_rp1[bkt] = bp1;
            G_D.s3_rt[bkt] = bt;
        }
    }
    R 1;
}

int disc_hit7_core_bounded(void) {
    CHG(1ULL);
    F(i, 3) {
        if (!rrf_idx(G_D.dA[14 + i], G_D.xA[14 + i], 0, G_D.dS0[14 + i], 1, i)
            || !rrf_idx(G_D.dE[14 + i], G_D.xE[14 + i], 1, G_D.dS1[14 + i], 2, i)) R 0;
    }
    if (!rrf_idx(G_D.dE[17], G_D.xE[17], 1, G_D.dS1[17], 2, 3)
        || !rrf_idx(G_D.dE[8], G_D.xE[8], 1, G_D.dS1[8], 3, 0)
        || !rrf_idx(G_D.dA[10], G_D.xA[10], 0, G_D.dS0[10], 4, 0)) R 0;
    q4 ne0 = enm_idx(G_D.dE[10], G_D.xE[10], 1, G_D.dS1[10], 0, 256);
    q4 ne3 = enm_idx(G_D.dE[13], G_D.xE[13], 1, G_D.dS1[13], 1, 256);
    q4 na3 = enm_idx(G_D.dA[13], G_D.xA[13], 0, G_D.dS0[13], 2, 256);
    if (!ne0 || !ne3 || !na3) R 0;
    q4 ve9[32], va9[32], v12[32];
    if (!rrf_idx(G_D.dE[9], G_D.xE[9], 1, G_D.dS1[9], 5, 0)) R 0;
    q4 nfe9 = bas_g(5), be9 = G_RET_O, ne9 = nfe9 <= 24u ? BIT32(nfe9) : 0u;
    F(k, 32) ve9[k] = G_D.vc[k];
    if (!rrf_idx(G_D.dA[9], G_D.xA[9], 0, G_D.dS0[9], 5, 0)) R 0;
    q4 nfa9 = bas_g(5), ba9 = G_RET_O, na9 = nfa9 <= 24u ? BIT32(nfa9) : 0u;
    F(k, 32) va9[k] = G_D.vc[k];
    if (!rrf_idx(G_D.dA[12], G_D.xA[12], 0, G_D.dS0[12], 5, 0)) R 0;
    q4 nf2 = bas_g(5), b12 = G_RET_O, na2 = nf2 <= 24u ? BIT32(nf2) : 0u;
    F(k, 32) v12[k] = G_D.vc[k];
    q4 e9 = be9;
    F(i9, ne9) {
        if (i9) e9 ^= ve9[cz(i9)];
        C;
        if (!ck(e9, G_D.dE[9], G_D.xE[9], G_D.dS1[9], 1)) G;
        F(i0, ne0) {
            C;
            q4 e10 = G_D.u.cs.e10[i0];
            q4 n1 = chs_idx(0, G_D.dE[11], G_D.xE[11], G_D.dS1[11], e10, G_D.dE[10], e9, G_D.dE[9], G_D.dCh[12], 0, 64);
            F(i1, n1) {
                C;
                q4 e11 = G_D.u.cs.e11[i1];
                q4 n2 = chs_idx(0, G_D.dE[12], G_D.xE[12], G_D.dS1[12], e11, G_D.dE[11], e10, G_D.dE[10], G_D.dCh[13], 1, 64);
                F(i2, n2) {
                    C;
                    q4 e12 = G_D.u.cs.e12[i2];
                    F(i3, ne3) {
                        C;
                        q4 e13 = G_D.u.cs.e13[i3];
                        if (dc(e13, G_D.dE[13], e12, G_D.dE[12], e11, G_D.dE[11]) != G_D.dCh[14]) G;
                        F(ia3, na3) {
                            C;
                            q4 a13 = G_D.u.cs.a13[ia3], a12 = b12;
                            F(ia2, na2) {
                                if (ia2) a12 ^= v12[cz(ia2)];
                                C;
                                if (!ck(a12, G_D.dA[12], G_D.xA[12], G_D.dS0[12], 0)) G;
                                q4 s2 = S0(a12), a9 = ba9;
                                F(ia9, na9) {
                                    if (ia9) a9 ^= va9[cz(ia9)];
                                    C;
                                    if (!ck(a9, G_D.dA[9], G_D.xA[9], G_D.dS0[9], 0)) G;
                                    G_A10.s = 0;
                                    W(na1_g(a13, a12, a9, a13 - s2 - e13 + a9)) {
                                        C;
                                        q4 a10 = G_RET_O, a11 = G_RET_O1;
                                        q4 a8 = pa(e12, a12, a11, a10, a9);
                                        if (!ck(a8, G_D.dA[8], G_D.xA[8], G_D.dS0[8], 0)
                                            || dm(a10, G_D.dA[10], a9, G_D.dA[9], a8, G_D.dA[8]) != G_D.dMj[11]) G;
                                        q4 a7 = pa(e11, a11, a10, a9, a8);
                                        if (dm(a9, G_D.dA[9], a8, G_D.dA[8], a7, 0) != G_D.dMj[10]) G;
                                        G_D.A[7] = a7; G_D.A[6] = pa(e10, a10, a9, a8, a7);
                                        G_D.A[8] = a8; G_D.A[9] = a9; G_D.A[10] = a10;
                                        G_D.A[11] = a11; G_D.A[12] = a12; G_D.A[13] = a13;
                                        G_D.E_[9] = e9; G_D.E_[10] = e10; G_D.E_[11] = e11;
                                        G_D.E_[12] = e12; G_D.E_[13] = e13;
                                        if (!s14_g()) G;
                                        G_CHZ.s = 0;
                                        W(chs_idx(1, G_D.dE[8], G_D.xE[8], G_D.dS1[8], e10, G_D.dE[10], e9, G_D.dE[9], G_D.dCh[11], 2, 1)) {
                                            C;
                                            q4 e8 = G_E8_OUT;
                                            q4 w12 = e12 - a8 - e8 - S1(e11) - CH(e11, e10, e9) - K39[12];
                                            q4 wp12 = w12 + G_D.dW[12];
                                            if (s0(wp12) - s0(w12) + G_D.dW[11]) G;
                                            G_D.A[5] = pa(e9, a9, a8, a7, G_D.A[6]);
                                            G_D.A[4] = pa(e8, a8, a7, G_D.A[6], G_D.A[5]);
                                            G_D.E_[8] = e8;
                                            q4 rv_ = rv2_g(e9, e8, G_D.dE[9], G_D.xE[9], G_D.dE[10] - G_D.dW[10] - G_D.dS1[9]);
                                            CK;
                                            if (!el8_g(G_D.xE[9], rv_)) G;
                                            q4 w13 = e13 - a9 - e9 - S1(e12) - CH(e12, e11, e10) - K39[13];
                                            C;
                                            q4 o[44] = {
                                                G_D.dE[15], G_D.dA[15], G_D.A[4], G_D.A[5], G_D.A[6], a7,
                                                e8, e9, e10, e11, w12, w13,
                                                G_D.W_[14], G_D.W_[15], G_D.W_[16], G_D.W_[17],
                                                G_D.A[15], G_D.A[15] + G_D.dA[15], G_D.A[16], G_D.A[16] + G_D.dA[16], G_D.A[17],
                                                G_D.E_[15], G_D.E_[15] + G_D.dE[15], G_D.E_[16], G_D.E_[16] + G_D.dE[16],
                                                G_D.E_[17], G_D.E_[17] + G_D.dE[17],
                                                G_D.s18e, G_D.s18a, G_D.dW[9], G_D.dW[11], G_D.dW[12],
                                                HE, HV, HA, H9, G_D.f0,
                                                0x3ffe3c0fu, 0x70c05u, 0x28fu, 0x71005u, 0x26fu, 0x70bc5u, G_D.f9
                                            };
                                            F(q, 22) { C; G_D.adv[q] = ((q8)o[2 * q] << 32) | o[2 * q + 1]; }
                                            G_D.adv[22] = G_D.adv[23] = 0;
                                            R 1;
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
    R 0;
}

/* ---- Bounded S17* exact P5a_T1 O=18 pair discovery & selection (0 recursion, 0 ptrs, 0 varshifts) ---- */
Z q4 scb_iter_g(q4 d, int is_s0, q4 mx) {
    q4 sb[64], sc[64], spm[64], spv[64], sxe[64], top = 0, n = 0;
    sb[0] = 0; sc[0] = 0; spm[0] = 0; spv[0] = 0; sxe[0] = 0; top = 1;
    W(top > 0) {
        C;
        top--;
        q4 b = sb[top], c = sc[top], pm = spm[top], pv = spv[top], xe = sxe[top];
        if (b == 32u) {
            if (n < mx) {
                if (is_s0) { G_D.u.p5.s0[n].pm = pm; G_D.u.p5.s0[n].pv = pv; G_D.u.p5.s0[n].xe = xe; }
                else { G_D.u.p5.s9[n].pm = pm; G_D.u.p5.s9[n].pv = pv; G_D.u.p5.s9[n].xe = xe; }
                n++;
            }
            G;
        }
        q4 db = B(d, b);
        if (c == db) { sb[top] = b + 1u; sc[top] = c; spm[top] = pm; spv[top] = pv; sxe[top] = xe; top++; G; }
        q4 bt = BIT32(b);
        sb[top] = b + 1u; sc[top] = 1u; spm[top] = pm | bt; spv[top] = pv | bt; sxe[top] = xe | bt; top++;
        sb[top] = b + 1u; sc[top] = 0u; spm[top] = pm | bt; spv[top] = pv;      sxe[top] = xe | bt; top++;
    }
    R n;
}

Z int gs1_clean_g(q4 M31, q4 pm, int use_d0) {
    q4 fm = ~pm, pv_k[32], pv_m[32], pv_r[32], pv_x[32];
    q4 np = 0, nd = 0;
    F(j, 31) {
        C;
        if (!B(M31, j)) G;
        q4 rt = BIT32((j + 6u) & 31u) | BIT32((j + 11u) & 31u) | BIT32((j + 25u) & 31u);
        q4 xf = rt & fm, xp = rt & pm, rd = BIT32(j + 1u);
        W(xf) {
            C;
            q4 lb = xf & (0u - xf), fnd = 0;
            F(i, np) {
                C;
                if (pv_k[i] == lb) { xf ^= pv_m[i]; rd ^= pv_r[i]; xp ^= pv_x[i]; fnd = 1; break; }
            }
            if (!fnd) { pv_k[np] = lb; pv_m[np] = xf; pv_r[np] = rd; pv_x[np] = xp; np++; break; }
        }
        if (!xf) {
            if (use_d0) { G_GS1_D0R[nd] = rd; G_GS1_D0X[nd] = xp; }
            else { G_GS1_DR[nd] = rd; G_GS1_DX[nd] = xp; }
            nd++;
        }
    }
    G_GS1_RK = np;
    G_GS1_NDP = nd;
    R 1;
}

Z int mD_g(int use_d0, q4 nd, q4 pv, q4 sh, q4 rq) {
    F(i, nd) {
        C;
        b1 bt = (b1)BIT32(sh + i);
        q4 dx_i = use_d0 ? G_GS1_D0X[i] : G_GS1_DX[i];
        q4 dr_i = use_d0 ? G_GS1_D0R[i] : G_GS1_DR[i];
        if (pp(dx_i & pv) & 1u) rq |= (q4)bt;
        F(b, 32) {
            C;
            if (use_d0) {
                if (b && B(dr_i, b)) G_D.u.p5.d21[b] |= bt;
                if (B(dx_i, b)) G_D.u.p5.dx0[b] |= bt;
            } else {
                if (b && B(dr_i, b)) G_D.u.p5.d20[b] |= bt;
                if (B(dx_i, b)) G_D.u.p5.dx9[b] |= bt;
            }
        }
    }
    G_MD_RQ = rq;
    R 1;
}

Z q8 r22_c(q4 x9, q4 x0, q4 p0) {
    C;
    if (x9 & x0) R 0;
    q4 nd = 0u - 0x00100040u, pm[32];
    F(j, 32) {
        C;
        q4 m = 0;
        if (j == 12 || j == 17 || j == 31) m |= 1u;
        if (j == 26 || j == 31 || j == 13) m |= 2u;
        if (j == 31 || j == 4 || j == 18)  m |= 4u;
        pm[j] = m;
    }
    q8 tot = 0;
    F(s, 8) {
        C;
        q4 sg = 0;
        sg = B(s, 0) ? sg - (1u << 6)  : sg + (1u << 6);
        sg = B(s, 1) ? sg - (1u << 20) : sg + (1u << 20);
        sg = B(s, 2) ? sg - (1u << 25) : sg + (1u << 25);
        q4 t23 = nd - sg;
        q8 dp[16], nq[16];
        F(i, 16) { C; dp[i] = 0; }
        dp[0] = 1;
        F(b, 31) {
            C;
            q4 tb = B(t23, b), m = pm[b];
            F(i, 16) { C; nq[i] = 0; }
            if (!B(x0, b)) {
                q4 flg = B(x9, b) ? 0u : 1u;
                F(c, 2) {
                    C;
                    q4 smv = tb + c;
                    if (smv & 1u) G;
                    q4 bi = c << 3, bo = (smv >> 1) << 3;
                    F(p, 8) {
                        C;
                        q8 v = flg ? (dp[bi | p] << 1) : dp[bi | p];
                        if (v) { nq[bo | p] += v; nq[bo | (p ^ m)] += v; }
                    }
                }
            } else {
                q4 a = B(p0, b), r2 = a ^ 1u;
                F(c, 2) {
                    C;
                    q4 bi = c << 3;
                    F(e2, 2) {
                        C;
                        q4 smv = (e2 ? 0u : a) + tb + c;
                        if ((smv & 1u) != (e2 ? 0u : r2)) G;
                        q4 bo = (smv >> 1) << 3, px = e2 ? m : 0u;
                        F(p, 8) { C; q8 v = dp[bi | p]; if (v) nq[bo | (p ^ px)] += v; }
                    }
                }
            }
            F(i, 16) { C; dp[i] = nq[i]; }
        }
        q4 tb = B(t23, 31), m = pm[31], a9 = B(x9, 31), a0 = B(x0, 31), l0 = B(p0, 31), wt = 1u + a0;
        F(c, 2) F(e1, 2) {
            C;
            if (a9 && !e1) G;
            if (!a9 && a0 && e1) G;
            F(e0, 2) {
                if (a0 && e0 != l0) G;
                F(e2, 2) {
                    if ((((e2 ? e1 : e0) + tb + c) & 1u) == (e2 ? (e0 ^ a0) : e1))
                        tot += dp[(c << 3) | (s ^ (e2 ? m : 0u))] * (q8)wt;
                }
            }
        }
    }
    R tot;
}

I int ht_add_g(q4 buf, q4 k, q8 w) {
    C;
    q4 h = (q4)(((k * 2654435761u) >> 16) % HT_SZ);
    W(G_D.u.p5.hk[buf][h] && G_D.u.p5.hk[buf][h] != (b2)k) { C; if (++h == HT_SZ) h = 0; }
    if (!G_D.u.p5.hk[buf][h]) {
        if (G_D.u.p5.hn[buf] >= HT_SZ) R 0;
        G_D.u.p5.hn[buf]++;
        G_D.u.p5.hk[buf][h] = (b2)k;
        G_D.u.p5.hw[buf][h] = w;
    } else G_D.u.p5.hw[buf][h] += w;
    R 1;
}
I int ht_clr_g(q4 buf) {
    F(i, HT_SZ) { C; G_D.u.p5.hk[buf][i] = 0; }
    G_D.u.p5.hn[buf] = 0;
    R 1;
}

Z int m1a_dfa_s_g(q4 EL17, q4 ER17, q4 EL16, q4 ER16, q4 A17, q4 AL16, q4 AR16, q4 K18, q4 s) {
    q4 t18 = H9 - H939_DA15 - H939_DE15, dt2 = H939_DA15 - H9, sg = 0;
    sg = B(s, 0) ? sg - (1u << 9)  : sg + (1u << 9);
    sg = B(s, 1) ? sg - (1u << 18) : sg + (1u << 18);
    sg = B(s, 2) ? sg - (1u << 29) : sg + (1u << 29);
    q4 t19 = dt2 - sg;
    b1 r0[96], r1[96];
    F(i, 96) { C; r0[i] = 0; }
    r0[32] = 1;
    F(b, 32) {
        C;
        F(i, 96) { C; r1[i] = 0; G_D.u.p5.nx0[b][i] = 0xffffu; }
        int df = (int)B(ER17, b) - (int)B(EL17, b), dg = (int)B(ER16, b) - (int)B(EL16, b);
        q4 t18b = B(t18, b), kb = B(K18, b), t19b = B(t19, b), a7 = B(A17, b);
        q4 l6 = B(AL16, b), r6 = B(AR16, b), pmv = S1_PTAB[b], ms = (b == 31u) ? 1u : 0u;
        F(st, 96) {
            C;
            if (!r0[st]) G;
            int br = (int)(st >> 5) - 1;
            q4 ca = (st >> 4) & 1u, cm = (st >> 3) & 1u, p = st & 7u, c0 = 255u, c1 = 255u;
            F(e, 2) {
                int v = (e ? df : dg) - br;
                if ((q4)((v + 4) & 1) != t18b) G;
                int nb = ((int)t18b - v) >> 1;
                if (nb < -1 || nb > 1) G;
                q4 sa = e + kb + ca, a = sa & 1u, ar = a ^ ms, smv = MJ(a, a7, l6) + t19b + cm;
                if ((smv & 1u) != MJ(ar, a7, r6)) G;
                q4 ns = ((((q4)(nb + 1) << 1) | (sa >> 1)) << 1 | (smv >> 1)) << 3 | (p ^ (a ? pmv : 0u));
                r1[ns] = 1;
                if (e) c1 = ns; else c0 = ns;
            }
            G_D.u.p5.nx0[b][st] = (b2)(c0 | (c1 << 8));
        }
        F(i, 96) { C; r0[i] = r1[i]; }
    }
    int any = 0;
    b1 cm[96], ncm[96];
    F(st, 96) { C; if ((st & 7u) == s && r0[st]) { cm[st] = 0; any = 1; } else cm[st] = 255; }
    if (!any) { G_D.u.p5.nst0 = 0; R 0; }
    for (int b = 31; b >= 0; b--) {
        C;
        q4 sig_k[M1A_MAXS], ns_ = 0;
        F(st, 96) {
            C;
            ncm[st] = 255;
            q4 p = G_D.u.p5.nx0[b][st];
            if (p == 0xffffu) G;
            q4 n0 = p & 255u, n1 = p >> 8;
            q4 c0 = (n0 < 96u) ? cm[n0] : 255u, c1 = (n1 < 96u) ? cm[n1] : 255u;
            if (c0 == 255u && c1 == 255u) G;
            q4 k = c0 | (c1 << 8), id = M1A_MAXS;
            F(i, ns_) { C; if (sig_k[i] == k) { id = i; break; } }
            if (id == M1A_MAXS) {
                if (ns_ >= M1A_MAXS) R -1;
                sig_k[ns_] = k;
                G_D.u.p5.nx[b][ns_][0] = (b1)c0;
                G_D.u.p5.nx[b][ns_][1] = (b1)c1;
                id = ns_++;
            }
            ncm[st] = (b1)id;
        }
        F(st, 96) { C; cm[st] = ncm[st]; }
    }
    if (cm[32] == 255u) { G_D.u.p5.nst0 = 0; R 0; }
    G_D.u.p5.st0[0] = cm[32];
    G_D.u.p5.nst0 = 1;
    R 1;
}

Z q8 p20_g(q4 EL17, q4 ER17, sc_t c19) {
    C;
    q4 pm = c19.pm, pv = c19.pv, xe = c19.xe, M1 = S1(xe), b17 = (EL17 ^ ER17) & ~xe, pl = pm | b17;
    if (!gs1_clean_g(M1 & 0x7fffffffu, pl, 0)) R 0;
    q4 rk = G_GS1_RK, nd = G_GS1_NDP;
    if (nd > 12u) R 0;
    q4 bc = M1 + H939_DE16;
    b1 em[32], bm[32];
    F(b, 32) {
        C;
        em[b] = bm[b] = 0;
        if (B(xe, b)) {
            if (B(pv, b)) { bc += shl32_c(B(ER17, b) - 1u, b); em[b] = 2; }
            else { bc -= shl32_c(B(EL17, b), b); em[b] = 1; }
        } else if (B(b17, b)) {
            int dv = (int)B(ER17, b) - (int)B(EL17, b);
            bm[b] = dv == 1 ? 2 : (dv == -1 ? 1 : 0);
            if (dv == -1) bc -= BIT32(b);
        }
    }
    F(b, 32) { C; G_D.u.p5.d20[b] = 0; G_D.u.p5.dx9[b] = 0; }
    if (!mD_g(0, nd, pv, 0, 0)) R 0;
    q4 rq = G_MD_RQ;
    q4 da = (M1 & 0x7fffffffu) << 1, cur = 0, nxt = 1;
    if (!ht_clr_g(0) || !ht_clr_g(1)) R 0;
    F(i, G_D.u.p5.nst0) { C; if (!ht_add_g(0, ((q4)G_D.u.p5.st0[i] << 9) | 1u, 1ULL)) R 0; }
    F(b, 32) {
        C;
        if (!ht_clr_g(nxt)) R 0;
        q4 cb = B(bc, b), al = B(da, b), d0 = G_D.u.p5.d20[b], x0 = G_D.u.p5.dx9[b], b0 = bm[b];
        F(h, HT_SZ) {
            C;
            if (!G_D.u.p5.hk[cur][h]) G;
            q4 k = (q4)G_D.u.p5.hk[cur][h] - 1u;
            q8 w = G_D.u.p5.hw[cur][h];
            q4 st = k >> 9, cd = (k >> 8) & 1u, p = k & 255u;
            F(e, 2) {
                q4 ns = G_D.u.p5.nx[b][st][e];
                if (ns == 255u) G;
                q4 ie = mp2(em[b], e);
                F(x, 2) {
                    if (!b0 && x) G;
                    q4 smv = cb + ie + mp2(bm[b], x) + cd, db = smv & 1u;
                    if (db && !al) G;
                    q4 nk = ((ns << 9) | ((smv >> 1) << 8) | (p ^ (db ? d0 : 0u) ^ (x ? x0 : 0u))) + 1u;
                    if (!ht_add_g(nxt, nk, w)) R 0;
                }
            }
        }
        if (!G_D.u.p5.hn[nxt]) R 0;
        q4 tmp = cur; cur = nxt; nxt = tmp;
    }
    q8 sum = 0;
    F(h, HT_SZ) {
        C;
        if (G_D.u.p5.hk[cur][h] && (((q4)G_D.u.p5.hk[cur][h] - 1u) & 255u) == rq) sum += G_D.u.p5.hw[cur][h];
    }
    R shl64_c(sum, 32u - pp(pl) - rk);
}

Z q8 p20_21_g(q4 EL17, q4 ER17, sc_t c19, sc_t c20) {
    C;
    q4 m9 = c19.pm, v9 = c19.pv, x9 = c19.xe, m0 = c20.pm, v0 = c20.pv, x0 = c20.xe;
    q4 M9 = S1(x9), M0 = S1(x0), b17 = (EL17 ^ ER17) & ~x9;
    q4 bx = (b17 | (x0 & ~x9)) & ~m9, by = (x9 & ~x0) & ~m0, mj = m9 | bx, nj = m0 | by;
    if (!gs1_clean_g(M9 & 0x7fffffffu, mj, 0)) R 0;
    q4 r9 = G_GS1_RK, nd9 = G_GS1_NDP;
    if (!gs1_clean_g(M0 & 0x7fffffffu, nj, 1)) R 0;
    q4 r0 = G_GS1_RK, nd0 = G_GS1_NDP;
    q4 b20 = M9 + H939_DE16, b21 = M0 + H939_DE17;
    F(b, 32) {
        C;
        G_D.u.p5.e20[b] = G_D.u.p5.e21[b] = G_D.u.p5.xm0[b] = G_D.u.p5.xm1[b] = G_D.u.p5.ym1[b] = 0;
        G_D.u.p5.d20[b] = G_D.u.p5.d21[b] = G_D.u.p5.dx9[b] = G_D.u.p5.dx0[b] = 0;
        q4 bt = BIT32(b), i9 = B(x9, b), i0 = B(x0, b), p9 = B(m9, b), q9 = B(v9, b), p0 = B(m0, b), q0 = B(v0, b);
        if (i9) {
            if (q9) { b20 += shl32_c(B(ER17, b) - 1u, b); G_D.u.p5.e20[b] = 2; }
            else { b20 -= shl32_c(B(EL17, b), b); G_D.u.p5.e20[b] = 1; }
        } else if (B(b17, b)) {
            int dv = (int)B(ER17, b) - (int)B(EL17, b);
            if (p9) b20 += shl32_c(q9 ? 0u : (q4)dv, b);
            else { G_D.u.p5.xm0[b] = dv == 1 ? 2 : (dv == -1 ? 1 : 0); if (dv == -1) b20 -= bt; }
        }
        if (i0 && i9) {
            b21 += shl32_c(q0 ? (0u - q9) : ((q9 ^ 1u) - 1u), b);
            G_D.u.p5.e21[b] = q0 ? 1 : 2;
        } else if (i0) {
            if (p9) { b21 += shl32_c(q0 ? (0u - q9) : (q9 - 1u), b); G_D.u.p5.e21[b] = q0 ? 1 : 2; }
            else { b21 -= bt; G_D.u.p5.xm1[b] = q0 ? 2 : 1; G_D.u.p5.e21[b] = q0 ? 1 : 2; }
        } else if (i9) {
            if (p0) b21 += shl32_c(q9 ? (0u - q0) : q0, b);
            else { G_D.u.p5.ym1[b] = q9 ? 2 : 1; if (q9) b21 -= bt; }
        }
    }
    if (!mD_g(0, nd9, v9, 0, 0)) R 0;
    if (!mD_g(1, nd0, v0, nd9, G_MD_RQ)) R 0;
    q4 rq = G_MD_RQ;
    q4 a20 = (M9 & 0x7fffffffu) << 1, a21 = (M0 & 0x7fffffffu) << 1, cur = 0, nxt = 1;
    if (!ht_clr_g(0) || !ht_clr_g(1)) R 0;
    F(i, G_D.u.p5.nst0) { C; if (!ht_add_g(0, ((q4)G_D.u.p5.st0[i] << 12) | 1u, 1ULL)) R 0; }
    F(b, 32) {
        C;
        if (!ht_clr_g(nxt)) R 0;
        q4 c20 = B(b20, b), c21 = B(b21, b), l20 = B(a20, b), l21 = B(a21, b);
        q4 u0 = G_D.u.p5.d20[b], u1 = G_D.u.p5.d21[b], v1 = G_D.u.p5.dx9[b], w1 = G_D.u.p5.dx0[b];
        b1 f0 = G_D.u.p5.e20[b], f1 = G_D.u.p5.e21[b], g0 = G_D.u.p5.xm0[b], g1 = G_D.u.p5.xm1[b], h1 = G_D.u.p5.ym1[b];
        q4 hbx = B(bx, b), hby = B(by, b);
        F(h, HT_SZ) {
            C;
            if (!G_D.u.p5.hk[cur][h]) G;
            q4 k = (q4)G_D.u.p5.hk[cur][h] - 1u;
            q8 w = G_D.u.p5.hw[cur][h];
            q4 st = k >> 12, s0c = (k >> 10) & 3u, s1c = (k >> 8) & 3u, p = k & 255u;
            F(e, 2) {
                q4 ns = G_D.u.p5.nx[b][st][e];
                if (ns == 255u) G;
                q4 i0e = mp2(f0, e), i1e = mp2(f1, e);
                F(x, 2) {
                    if (!hbx && x) G;
                    q4 q0_ = c20 + i0e + mp2(g0, x) + s0c, db0 = q0_ & 1u;
                    if (db0 && !l20) G;
                    q4 px = p ^ (db0 ? u0 : 0u) ^ (x ? v1 : 0u), ix1 = mp2(g1, x);
                    F(y, 2) {
                        if (!hby && y) G;
                        q4 q1_ = c21 + i1e + ix1 + mp2(h1, y) + s1c, db1 = q1_ & 1u;
                        if (db1 && !l21) G;
                        q4 nk = ((ns << 12) | ((q0_ >> 1) << 10) | ((q1_ >> 1) << 8)
                                | (px ^ (db1 ? u1 : 0u) ^ (y ? w1 : 0u))) + 1u;
                        if (!ht_add_g(nxt, nk, w)) R 0;
                    }
                }
            }
        }
        if (!G_D.u.p5.hn[nxt]) R 0;
        q4 tmp = cur; cur = nxt; nxt = tmp;
    }
    q8 sum = 0;
    F(h, HT_SZ) {
        C;
        if (G_D.u.p5.hk[cur][h] && (((q4)G_D.u.p5.hk[cur][h] - 1u) & 255u) == rq) sum += G_D.u.p5.hw[cur][h];
    }
    R shl64_c(sum, 64u - pp(mj) - pp(nj) - r9 - r0);
}

Z q4 s17_k18(q4 AL14, q4 EL14, q4 AL15, q4 AL16, q4 EL15, q4 EL16, q4 A17, q4 EL17, q4 d) {
    q4 a7 = A17 + d, e7 = EL17 + d;
    q4 eb = AL14 + EL14 + S1(e7) + CH(e7, EL16, EL15) + H939_K18C;
    q4 ab = eb - AL14 + S0(a7) + MJ(a7, AL16, AL15);
    R ab - eb;
}

Z int s17_check_shift(q4 AL14, q4 AR14, q4 EL14, q4 ER14, q4 AL15, q4 AR15, q4 EL15, q4 ER15,
                      q4 AL16, q4 AR16, q4 EL16, q4 ER16, q4 A17, q4 EL17, q4 ER17, q4 WL17, q4 d) {
    q4 al = A17 + d, el = EL17 + d, er = ER17 + d, wl = WL17 + d;
    q4 dD18 = AR14 - AL14, dH18 = ER14 - EL14, dt1_req = 0u - dD18, dt2_req = HI - dt1_req;
    q4 ds1t = s1(WL17 ^ HI) - s1(WL17), ds0t = s0(WL17 ^ HI) - s0(WL17);
    if ((el ^ er) != H939_XE17 || (er - el) != H939_DE17 || (al >> 31) != 1u) R 0;
    if ((s1(wl ^ HI) - s1(wl)) != ds1t || (s0(wl ^ HI) - s0(wl)) != ds0t) R 0;
    if ((dH18 + (S1(er) - S1(el)) + (CH(er, ER16, ER15) - CH(el, EL16, EL15))) != dt1_req) R 0;
    if ((MJ(al, AR16, AR15) - MJ(al, AL16, AL15)) != dt2_req) R 0;
    R 1;
}

int disc_s17_top16_bounded(void) {
    C;
    q4 v[44];
    F(i, 22) { C; v[2 * i] = (q4)(G_D.adv[i] >> 32); v[2 * i + 1] = (q4)G_D.adv[i]; }
    q4 AL15 = v[16], AR15 = v[17], AL16 = v[18], AR16 = v[19], A17 = v[20];
    q4 EL15 = v[21], ER15 = v[22], EL16 = v[23], ER16 = v[24], EL17 = v[25], ER17 = v[26], WL17 = v[15];
    q4 m0 = S0(A17) + MJ(A17, AL16, AL15), AL14 = m0 - (v[28] - v[27]);
    q4 EL14 = v[27] - AL14 - S1(EL17) - CH(EL17, EL16, EL15) - H939_K18C;
    q4 AR14 = AL14 + HD, ER14 = EL14 + H4;
    G_D.u.p5.hn[0] = G_D.u.p5.hn[1] = 0;
    if (!ht_clr_g(0) || !ht_clr_g(1)) R 0;
    G_D.u.p5.ns9 = scb_iter_g(H9, 0, 200); CK;
    G_D.u.p5.ns0 = scb_iter_g(H939_DA16, 1, 112); CK;
    q4 stk_e[64];
    int stk_b[64], stk_c[64], top = 0;
    G_D.u.p5.nsd = 0;
    stk_e[top] = 0; stk_b[top] = 0; stk_c[top] = 0; top++;
    W(top > 0) {
        C;
        top--;
        q4 e = stk_e[top];
        int b = stk_b[top], c = stk_c[top];
        if (b == 32) {
            q4 d = e - EL17;
            if (s17_check_shift(AL14, AR14, EL14, ER14, AL15, AR15, EL15, ER15,
                                AL16, AR16, EL16, ER16, A17, EL17, ER17, WL17, d)
                && G_D.u.p5.nsd < 144u) {
                G_D.u.p5.sd_d[G_D.u.p5.nsd] = d;
                G_D.u.p5.sd_n[G_D.u.p5.nsd] = u128_z();
                G_D.u.p5.nsd++;
            }
            G;
        }
        F(eb, 2) {
            q4 db = B(H939_DE17, (q4)b), xb = B(H939_XE17, (q4)b);
            if (((q4)c ^ db) != xb) G;
            int nc = (int)((eb + db + (q4)c) >> 1);
            stk_e[top] = e | shl32_c(eb, (q4)b);
            stk_b[top] = b + 1;
            stk_c[top] = nc;
            top++;
        }
    }
    if (G_D.u.p5.nsd != 144u) R 0;
    G_D.u.p5.nl9 = 0;
    F(si, G_D.u.p5.nsd) {
        C;
        q4 d = G_D.u.p5.sd_d[si], k18 = s17_k18(AL14, EL14, AL15, AL16, EL15, EL16, A17, EL17, d);
        int lv = 0;
        F(s, 8) {
            C;
            int mr = m1a_dfa_s_g(EL17 + d, ER17 + d, EL16, ER16, A17 + d, AL16, AR16, k18, s);
            CK;
            if (mr < 0) R 0;
            if (!mr) G;
            lv = 1;
            F(i9, G_D.u.p5.ns9) {
                if (p20_g(EL17 + d, ER17 + d, G_D.u.p5.s9[i9])) {
                    CK;
                    q4 dup = 0;
                    F(k, G_D.u.p5.nl9) { C; if (G_D.u.p5.l9[k] == i9) dup = 1; }
                    if (!dup && G_D.u.p5.nl9 < 8u) G_D.u.p5.l9[G_D.u.p5.nl9++] = (b1)i9;
                } else CK;
            }
        }
        if (!lv) R 0;
    }
    G_D.u.p5.nnz = 0;
    F(k, G_D.u.p5.nl9) {
        C;
        b1 i9 = G_D.u.p5.l9[k];
        sc_t c9 = G_D.u.p5.s9[i9];
        F(i0, G_D.u.p5.ns0) {
            C;
            sc_t c0 = G_D.u.p5.s0[i0];
            q8 rv = r22_c(c9.xe, c0.xe, c0.pv & c0.xe);
            CK;
            if (rv && G_D.u.p5.nnz < 80u) {
                G_D.u.p5.nz[G_D.u.p5.nnz].i9 = i9;
                G_D.u.p5.nz[G_D.u.p5.nnz].i0 = (b1)i0;
                G_D.u.p5.nz[G_D.u.p5.nnz].r = rv;
                G_D.u.p5.nnz++;
            }
        }
    }
    F(si, G_D.u.p5.nsd) {
        C;
        q4 d = G_D.u.p5.sd_d[si], k18 = s17_k18(AL14, EL14, AL15, AL16, EL15, EL16, A17, EL17, d);
        u128 acc = u128_z();
        int lv = 0;
        F(s, 8) {
            C;
            int mr = m1a_dfa_s_g(EL17 + d, ER17 + d, EL16, ER16, A17 + d, AL16, AR16, k18, s);
            CK;
            if (mr < 0) R 0;
            if (!mr) G;
            lv = 1;
            F(zi, G_D.u.p5.nnz) {
                q8 wt = p20_21_g(EL17 + d, ER17 + d,
                                 G_D.u.p5.s9[G_D.u.p5.nz[zi].i9],
                                 G_D.u.p5.s0[G_D.u.p5.nz[zi].i0]);
                CK;
                if (wt) acc = u128_add(acc, u128_mul64(wt, G_D.u.p5.nz[zi].r));
            }
        }
        if (!lv) R 0;
        G_D.u.p5.sd_n[si] = acc;
    }
    b1 used[144], pa_a[72], pa_b[72];
    F(i, G_D.u.p5.nsd) { C; used[i] = 0; }
    q4 npa = 0;
    F(i, G_D.u.p5.nsd) {
        C;
        if (used[i]) G;
        q4 pb = G_D.u.p5.sd_d[i] - H939_PAIR_STEP, j_f = G_D.u.p5.nsd;
        F(j, G_D.u.p5.nsd) { C; if (!used[j] && G_D.u.p5.sd_d[j] == pb) { j_f = j; break; } }
        if (j_f < G_D.u.p5.nsd) { used[i] = used[j_f] = 1; pa_a[npa] = (b1)i; pa_b[npa] = (b1)j_f; npa++; }
    }
    if (npa != 72u) R 0;
    b1 p_u[72], oc[18][4];
    F(i, 72) { C; p_u[i] = 0; }
    q4 noc = 0;
    F(i, 72) {
        C;
        if (p_u[i]) G;
        q4 b0 = G_D.u.p5.sd_d[pa_a[i]], f1 = 72, f2 = 72, f3 = 72;
        F(j, 72) {
            C;
            if (p_u[j] || j == i) G;
            q4 dj = G_D.u.p5.sd_d[pa_a[j]];
            if (dj == b0 + 0x80u) f1 = j;
            else if (dj == b0 + 0x08000400u) f2 = j;
            else if (dj == b0 + 0x08000480u) f3 = j;
        }
        if (f1 < 72u && f2 < 72u && f3 < 72u && noc < 18u) {
            p_u[i] = p_u[f1] = p_u[f2] = p_u[f3] = 1;
            oc[noc][0] = (b1)i; oc[noc][1] = (b1)f1; oc[noc][2] = (b1)f2; oc[noc][3] = (b1)f3;
            noc++;
        }
    }
    if (noc != 18u) R 0;
    u128 omn[18], osm[18];
    q4 ob[18];
    F(k, 18) {
        C;
        q4 p0 = oc[k][0];
        ob[k] = G_D.u.p5.sd_d[pa_a[p0]];
        u128 mn = u128_min(G_D.u.p5.sd_n[pa_a[p0]], G_D.u.p5.sd_n[pa_b[p0]]), smv = u128_z();
        F(q, 4) {
            C;
            q4 px = oc[k][q];
            u128 na = G_D.u.p5.sd_n[pa_a[px]], nb = G_D.u.p5.sd_n[pa_b[px]];
            mn = u128_min(mn, u128_min(na, nb));
            smv = u128_add(smv, u128_add(na, nb));
        }
        omn[k] = mn; osm[k] = smv;
    }
    F(i, H939_NP) {
        C;
        q4 best = i;
        for (q4 j = i + 1u; j < 18u; j++) {
            C;
            int cm_ = u128_cmp(omn[j], omn[best]), cs_ = u128_cmp(osm[j], osm[best]);
            if (cm_ > 0 || (cm_ == 0 && (cs_ > 0 || (cs_ == 0 && ob[j] < ob[best])))) best = j;
        }
        if (best != i) {
            u128 tm = omn[i], ts = osm[i]; q4 tb = ob[i];
            omn[i] = omn[best]; omn[best] = tm;
            osm[i] = osm[best]; osm[best] = ts;
            ob[i] = ob[best]; ob[best] = tb;
        }
    }
    F(i, H939_NP) { C; H941_ADV_O_MEM[i] = ob[i]; }
    R 1;
}

Z int vrf_g(void) {
    if (G_HAS_SP) CV;
    q4 v[44];
    F(i, 22) { if (G_HAS_SP) CV; v[2 * i] = (q4)(VA[i] >> 32); v[2 * i + 1] = (q4)VA[i]; }
    q4 wp = v[10] + v[31], w16p = v[14] + v[29], w17p = v[15] + HI, ex = v[6] ^ HI;
    if ((q4)(s0(wp) - s0(v[10]) + v[30]) || (q4)(s1(w16p) - s1(v[14]) + v[30]) || (q4)(s1(w17p) - s1(v[15]) + v[31])) R 1;
    if ((q4)(S1(ex) - S1(v[6])) != 0x01efffc0u) R 2;
    if ((v[33] & ~v[32]) || v[32] != HE || v[34] != HA || v[35] != H9) R 3;
    if ((q4)(v[17] - v[16]) != v[1] || (q4)(v[22] - v[21]) != v[0]) R 4;
    if ((v[25] ^ v[26]) != H939_XE17 || (v[18] ^ v[19]) != HA || (v[23] ^ v[24]) != 0x2200u || ((v[20] ^ v[18]) & HA)) R 5;
    q4 dt1 = H4 + S1(v[26]) - S1(v[25]) + CH(v[26], v[24], v[22]) - CH(v[25], v[23], v[21]);
    q4 dmj = MJ(v[20], v[19], v[17]) - MJ(v[20], v[18], v[16]);
    if ((q4)(HD + dt1)) R 6;
    if ((q4)(dt1 + dmj) != HI) R 7;
    if (G_HAS_SP) CV;
    q4 m0 = S0(v[20]) + MJ(v[20], v[18], v[16]), al4 = m0 - (v[28] - v[27]);
    q4 el4 = v[27] - al4 - S1(v[25]) - CH(v[25], v[23], v[21]) - H939_K18C;
    q4 t1l = el4 + S1(v[25]) + CH(v[25], v[23], v[21]) + H939_K18C;
    q4 t1r = el4 + H4 + S1(v[26]) + CH(v[26], v[24], v[22]) + H939_K18C;
    if ((q4)(al4 + t1l) != v[27] || (q4)(t1l + m0) != v[28]) R 8;
    if ((q4)(al4 + HD + t1r) != v[27] || (q4)(t1r + S0(v[20]) + MJ(v[20], v[19], v[17]) - v[28]) != HI) R 9;
    if ((q4)(v[1] + v[0] + CH(v[33], v[26], v[24]) - CH(v[33], v[25], v[23])) != v[35]) R 10;
    if ((v[36] & 0x8000003fu) != 3u || v[37] != 0x3ffe3c0fu || v[38] != 0x70c05u || v[39] != 0x28fu
        || v[40] != 0x71005u || v[41] != 0x26fu || v[42] != 0x70bc5u || v[43] != HA || VA[22] || VA[23]) R 11;
    q4 A[18], E_[18];
    A[15] = v[16]; A[16] = v[18]; A[17] = v[20];
    E_[15] = v[21]; E_[16] = v[23]; E_[17] = v[25];
    A[14] = al4; E_[14] = el4;
    for (int r = 17; r >= 12; r--) {
        if (G_HAS_SP) CV;
        q4 t1 = A[r] - S0(A[r - 1]) - MJ(A[r - 1], A[r - 2], A[r - 3]);
        A[r - 4] = E_[r] - t1;
        E_[r - 4] = t1 - S1(E_[r - 1]) - CH(E_[r - 1], E_[r - 2], E_[r - 3]) - K39[r] - v[r - 2];
    }
    if (E_[11] != v[9] || E_[10] != v[8] || E_[9] != v[7] || E_[8] != v[6]) R 12;
    for (int r = 11; r >= 8; r--) {
        if (G_HAS_SP) CV;
        A[r - 4] = E_[r] - (A[r] - S0(A[r - 1]) - MJ(A[r - 1], A[r - 2], A[r - 3]));
    }
    if (A[7] != v[5] || A[6] != v[4] || A[5] != v[3] || A[4] != v[2]) R 13;
    F(p, H939_NP) {
        if (G_HAS_SP) CV;
        q4 b0 = H941_ADV_O_MEM[p];
        F(k, 4) {
            if (G_HAS_SP) CV;
            q4 dA = b0 + ((k & 1u) ? 0x80u : 0u) + ((k & 2u) ? 0x08000400u : 0u);
            q4 dB = dA - H939_PAIR_STEP;
            if (!s17_check_shift(al4, al4 + HD, el4, el4 + H4, v[16], v[17], v[21], v[22],
                                 v[18], v[19], v[23], v[24], v[20], v[25], v[26], v[15], dA)) R 17;
            if (!s17_check_shift(al4, al4 + HD, el4, el4 + H4, v[16], v[17], v[21], v[22],
                                 v[18], v[19], v[23], v[24], v[20], v[25], v[26], v[15], dB)) R 18;
        }
    }
    F(i, H939_NP) {
        if (G_HAS_SP) CV;
        for (q4 j = i + 1u; j < H939_NP; j++) {
            if (G_HAS_SP) CV;
            q4 u = H941_ADV_O_MEM[j] - H941_ADV_O_MEM[i] + 0x08200480u;
            if (!(u & ~0x18600d80u) && ((u >> 7) & 3u) < 3u && ((u >> 10) & 3u) < 3u
                && ((u >> 21) & 3u) < 3u && ((u >> 10) & 3u) == ((u >> 27) & 3u)) R 19;
        }
    }
    if (!G_HAS_SP || !G_HAS_M) R 0;
    q4 d9 = G_D.xE[9] ? G_D.dE[9] : 0xf0efdfc0u;
    q4 x9 = G_D.xE[9] ? G_D.xE[9] : 0x7f106040u;
    q4 d_ = G_D.xE[9] ? (G_D.dE[10] - HI - G_D.dS1[9]) : 0x3fb02000u;
    q4 rv_ = rv2_g(v[7], v[6], d9, x9, d_);
    if (G_SP >= CD) R 20;
    q4 ni = e7f_g(v[2], v[3], v[4], v[5], v[6], v[7], v[8], v[9], v[30], v[39], v[41], x9, rv_);
    if (!ni || G_SP >= CD) R 14;
    q8 tf = fsc_g(v[2], v[6], ni, v[36]);
    if (!tf || G_SP >= CD) R 15;
    int sn = 0;
    F(fi, 1024) {
        CV;
        q4 f0 = (0x76fa0003u + ((fi >> 6) << 12) + ((fi & 63u) << 6)) & 0x7fffffffu;
        if (f0 == v[36]) { sn = 1; G; }
        q8 sc = fsc_g(v[2], v[6], ni, f0);
        if (G_SP >= CD) R 20;
        if (sc > tf || (sc == tf && f0 < v[36])) R 16;
    }
    R sn ? 0 : 16;
}

int h939_verify_hit7_advice(void) {
    G_HAS_SP = 0;
    G_HAS_M = 0;
    R vrf_g();
}

int h939_test_disc_cap_abort(void) {
    G_TEST_SP = CD - 2ULL;
    if (!d_chg_test(2ULL) || G_TEST_SP != CD) R 1;
    if (d_chg_test(1ULL) || G_TEST_SP != CD) R 2;
    G_TEST_SP = CD - 5ULL;
    if (d_chg_test(10ULL) || G_TEST_SP != CD) R 3;
    R 0;
}

int p0_discover_advice_h939(void) {
    F(i, 4) G_D.s3_ong[i] = 0;
    F(i, 2) G_D.s3_rng[i] = 0;
    G_SP = 1ULL;
    if (!disc_s3b_6c_h930_bounded() || !G_D.s3_ong[0] || !G_D.s3_rng[0]) R 0;
    F(i, 18) G_D.dW[i] = 0;
    G_D.dW[8] = G_D.dW[10] = G_D.dW[17] = HI;
    G_D.dW[9] = G_D.dW[16] = 0xeeffe000u;
    G_D.dW[11] = 0xebfbc9a8u;
    G_D.dW[12] = 0xffdfd000u;
    G_D.f9 = HA;
    if (!disc_w11_hint_h930_bounded(G_D.dW[11])) R 0;
    G_D.wb = G_W11_BO; G_D.wm = G_W11_MO; G_D.wsb = G_W11_SO;
    if (!G_D.wm) R 0;
    F(i, 19) G_D.dA[i] = G_D.xA[i] = G_D.dE[i] = G_D.xE[i] = G_D.dS0[i] = G_D.dS1[i] = G_D.dCh[i] = G_D.dMj[i] = 0;
    G_D.dA[8] = G_D.xA[8] = G_D.dE[8] = G_D.xE[8] = HI;
    G_D.dA[10] = 0xfffffe01u; G_D.xA[10] = 0x201u;
    G_D.dA[12] = 0xfd400000u; G_D.dA[18] = HI;
    G_D.dE[14] = H4; G_D.dA[14] = HD;
    G_D.dE[15] = 0xe0040000u; G_D.dA[15] = 0x2013fe40u;
    G_D.dE[16] = 0xffffe200u; G_D.dA[16] = 0xf9fe0000u;
    G_D.dE[17] = H939_DE17;
    Z const b1 ko[8] = {2, 0, 1, 3, 4, 5, 6, 7};
    Z const b2 P[22] = {
        0x13b0, 0x12a1, 0x4000, 0x1512, 0x9400, 0x4001, 0x17e3, 0x1834, 0x4002, 0x1955, 0x1c26,
        0x1d27, 0x1e58, 0x1f29, 0x203a, 0x212b, 0x235c, 0x4003, 0x4004, 0x1bed, 0x4005, 0x1a9e
    };
    F(k1, 8) {
        CHG(1ULL);
        q4 s18 = sm(S1(HI), k1);
        if (s18 != 0x01efffc0u) G;
        G_D.dE[9] = G_D.dW[9] + s18;
        G_D.dS1[8] = s18;
        F(ki, 8) {
            CHG(1ULL);
            q4 s08 = sm(S0(HI), ko[ki]);
            G_D.dA[9] = G_D.dE[9] + s08;
            G_D.dS0[8] = s08;
            G_S10I = 0;
            int lv = 0, dn = 1;
            W(lv >= 0) {
                CHG(1ULL);
                if (lv == 22) {
                    for (q4 r = 9; r < 19u; r++) {
                        q4 dt1 = G_D.dE[r] - G_D.dA[r - 4];
                        G_D.dMj[r] = G_D.dA[r] - dt1 - G_D.dS0[r - 1];
                        if (r >= 11u) G_D.dCh[r] = dt1 - G_D.dE[r - 4] - G_D.dS1[r - 1] - (r < 18u ? G_D.dW[r] : 0u);
                    }
                    if (disc_hit7_core_bounded()) {
                        F(q, 24) { CHG(1ULL); VA[q] = G_D.adv[q]; }
                        G_HAS_SP = 1; G_HAS_M = 1;
                        int vr1 = vrf_g();
                        if (!vr1 && disc_s17_top16_bounded()) {
                            G_HAS_SP = 1; G_HAS_M = 0;
                            if (!vrf_g()) R 1;
                        }
                    }
                    lv--; dn = 0; G;
                }
                b2 e = P[lv];
                q4 tp = e >> 14, r = (e >> 9) & 31u, q = (e >> 8) & 1u, w = (e >> 4) & 15u, id = e & 15u;
                int ok = 0;
                if (!tp) {
                    if (dn) { G_D.u.cs.wc[id].e.s = G_D.u.cs.wc[id].h = 0; }
                    q4 mw = (lv == 3) ? 17u : (lv == 21) ? 25u : w;
                    q4 lm = (lv == 1) ? 0x3fu : 0u;
                    q4 lv_ = (lv == 1) ? ((G_D.dA[10] - G_D.dS1[9] - G_D.dW[10]) & 0x3fu) : 0u;
                    ok = nws_idx(q ? G_D.dE[r] : G_D.dA[r], mw, (int)q, lm, lv_, id);
                    if (ok) {
                        if (q) { G_D.xE[r] = G_RET_X; G_D.dS1[r] = G_RET_O; }
                        else { G_D.xA[r] = G_RET_X; G_D.dS0[r] = G_RET_O; }
                    }
                } else if (tp == 2u) {
                    if (dn) G_S10I = 0;
                    ok = nsg_g(G_D.dA[10], G_D.xA[10], 0, 0, 0, 0, 0);
                    if (ok) G_D.dS0[10] = G_RET_O;
                } else {
                    if (dn) G_D.u.cs.mc[id].s = 0;
                    q4 C0 = 0, mm = 0, mc = 0;
                    if (id == 0u) { C0 = G_D.dA[10] - G_D.dS0[9] - G_D.dS1[9] - G_D.dW[10]; mm = G_D.xA[9] | G_D.xA[8]; mc = G_D.xE[9] | G_D.xE[8]; }
                    else if (id == 1u) { C0 = 0u - G_D.dS0[10] - G_D.dS1[10] - G_D.dW[11]; mm = G_D.xA[10] | G_D.xA[9] | G_D.xA[8]; mc = G_D.xE[10] | G_D.xE[9] | G_D.xE[8]; }
                    else if (id == 2u) { C0 = G_D.dA[12] - G_D.dE[8] - G_D.dS1[11] - G_D.dW[12]; mm = G_D.xA[10] | G_D.xA[9]; mc = G_D.xE[11] | G_D.xE[10] | G_D.xE[9]; }
                    else if (id == 3u) { C0 = 0u - G_D.dS0[16] - G_D.dS1[16] - G_D.dW[17] - G_D.dA[9] - G_D.dE[9] - G_D.dS1[12]; mm = G_D.xA[16] | G_D.xA[15] | G_D.xA[14]; mc = G_D.xE[16] | G_D.xE[15] | G_D.xE[14] | G_D.xE[12] | G_D.xE[11] | G_D.xE[10]; }
                    else if (id == 4u) { C0 = 0u - G_D.dS0[16] - G_D.dm[3] - G_D.dS1[16] - G_D.dW[17] - G_D.dA[9] - G_D.dE[9] - G_D.dS1[12]; mm = G_D.xE[16] | G_D.xE[15] | G_D.xE[14]; mc = G_D.xE[12] | G_D.xE[11] | G_D.xE[10]; }
                    else { C0 = 0; mm = G_D.xA[12] | G_D.xA[10]; mc = ~0u; }
                    ok = nmd_p_idx(C0, mm, mc, id);
                    if (ok) {
                        G_D.dm[id] = G_RET_O;
                        if (id == 0u) G_D.dE[10] = G_D.dA[10] - G_D.dS0[9] - G_D.dm[0];
                        else if (id == 1u) G_D.dE[11] = 0u - G_D.dS0[10] - G_D.dm[1];
                        else if (id == 2u) G_D.dE[12] = G_D.dA[8] + G_D.dA[12] - G_D.dm[2];
                        else if (id == 4u) G_D.dE[13] = 0u - G_D.dS0[16] - G_D.dm[3] - G_D.dS1[16] - G_D.dm[4] - G_D.dW[17];
                        else if (id == 5u) G_D.dA[13] = G_D.dE[13] - G_D.dA[9] + G_D.dS0[12] + G_D.dm[5];
                    }
                }
                if (ok) { lv++; dn = 1; } else { lv--; dn = 0; }
            }
        }
    }
    R 0;
}

int run_full_h939_from_scratch(u8 m0[128], u8 m1[128]) {
    if (!p0_discover_advice_h939()) R 0;
    R find_sha256_r39_collision(m0, m1);
}
```
