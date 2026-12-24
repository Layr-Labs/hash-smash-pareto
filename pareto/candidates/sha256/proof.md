# Double-Claw H940 (`Hit7_EL8SWAP` Arm-C `P=16`, `D10/D11`+`D21/D24` Lowering + Exact `P5a_T1 >= 2^-67.703902`): `time_log2 = 78.688103350923`
## 1. Executive Summary & Claimed Resource Bounds
Double-Claw H940 lowers `H939` (`376af958`, `Hit7_EL8SWAP` Arm-C `P=16`, `K_17=32`, `sha256-r39-prefix-v1`, `ordinary-collision`, `collision-gates-v3`, `D=59,073`, `N=67,133`, `<=1 MiB` RAM, standard `IV`, 2-block full FIPS-180-4 padding) bit-exactly via `D10/D11` constant-folded fused `S3`/`S2Y`, pure `D21` half-width `K=0/K=1` sharing (`_D21P`), `opt_fin` rolled `_FIN_R`, and 4-arg `LOCAL_NOINLINE_COLD` `stage3_test_w11_post` (`-13,185 B` `.text` for `H939` Rev 3 acyclic `AppC` `scb_iter` fit under `1 MiB`), cutting **`-105,309,174,273` g/SW** (`-6.94%`) to **`time_log2 = 78.688103350923`** (`-0.102911 b` vs `H939` `78.791013900683`, `-1.552028 b` vs `5180dc73` `80.240130998389`, `-1.589215 b` vs `62651474` `80.277318001063`).
|Metric|Claimed|Derivation|
|---|---:|---|
|`time_log2`|**`78.688103350923`**|`ceil_12(log2(28765268849314180294118248859/59,073))`|
|`B_win`|**`1,412,731,443,599`**|`P=1,034,713,007,868` + `C=254,283,907,285` + `W=120,298,998,318` + `F=3,431,233,616` + `T=4,296,512` (`+4546` exit, `+3,483,328` serialization companion rows, charged once outside `B_win`)|
|`G_WIN`|**`20,196,180,429,367,767`**|`ceil(-ln(0.61)/(5883.358884*2^-67.703902-2^-73))` (`0x0047c051b04fe9d7ULL`)|
|`preprocessing_log2`|**`71.743278216059`**|`B_pre=233489716147583165325687552` (`12` rows, `CAP_DISC_STEPS=2^50`)|
|`memory_log2_bytes`|**`20` (`<=1 MiB`)**|`ALLOC=1,013,372` + stack `32,952` + `288` = **`1,046,612 B`** (`+1,964 B` margin)|
|`nonuniform_advice_log2_bytes`|**`9` (`<=512 B`)**|`176 B` core (`c6641e451ca52ec8...`) + `64 B` `16` `dA` pairs = `240 B` (`7ada456fc5aff346...`)|
|`success_probability`|**`0.39`**|Conditional Thm 4A (`B=13,200`, `ov_exact=2^-73.323901<2^-73`)|
## 2. Target Definition & Probability Space
Target: `sha256-r39-prefix-v1` (`ordinary-collision`, unmodified 39R FIPS-180-4 SHA-256 from standard `IV`). Each Super-Window draws 2 independent uniform 256-bit words via `independent_uniform_random256` (cap `0`, worst-case `<= 40,392,360,858,735,534` draws), runs `98,304` Block-0 CVs, and tests full 256-bit `compress39` (`2*CAP_G1=64` per SW).
## 3. `Hit7_EL8SWAP` Arm-C `P=16` (`K_17=32`) Architecture
Algebraically identical to `H939` (`16` `S17*` pairs `(dA, dB = dA - 0x00200000)`, `K_17=32`, exact zero-FN `K18(d_k)` `step18_ok`, `V86_S18_E_MASK = V86_S18_A_MASK = 0u`). Online lowering (`-105.152 B/SW` vs `H939`): (1) `D11` constant-folded fused `S3` (`sub32_ca3`/`add32_e7b`/`d11_ch`/`d11_mj`/`d11_c6cc`/`d11_e6_co`/`d11_mcf`/`s3_eval_w11_lo22`, `stage3_check_y` `K_f: 23->17`); (2) `D10/D11` `S2Y` (`pack16_u1`, `d11_f10sub_ab`); (3) pure `D21` half-width `K=0/K=1` sharing (`_D21P`, `LO(cz9)^~p8_lo` fix for `R_h7=R_h+0x300`, `Y2/Y4` shadow fix); (4) `opt_fin` (`not1(_u1)` matching `FA1` `C_O=MAJ(~S,U,C)`) with rolled `_FIN_R` (`--s2u-sids none`) fitting `<=1 MiB`. `16` `dA` literals: `0xf8000c8c`, `0xf77ffc8e`, `0xff80008e`, `0x0000108c`, `0xf8000c88`, `0xf77ffc72`, `0xf7800c86`, `0xf7800c8a`, `0xf7fffc74`, `0xf7fffc80`, `0xf7fffc84`, `0xf8000c78`, `0xf77ffc82`, `0xf7800c7a`, `0xf77ffc7e`, `0xf7800c76`.
## 4. Freestanding Architecture, Peak RAM (`<=1 MiB`) & Control Circuits
- **Appendix A (`h940_hit7_armc_p16_appA_final.c`):** `854` lines, `298,156 B`, SHA-256 `969e289afb885cb6f64a31a5450494e70e93338a5615da764b30f687a83b05e5`, locked `H930_G_WIN_LO=0x0047c051b04fe9d7ULL`, `-Os` `0` warnings, `nm -u = U independent_uniform_random256` ONLY.
- **Appendix B (`h939_appB.c`):** `2,642 B`, SHA-256 `891637cc96f24877bc121694b370a8acb43232636d2173f870f6725b0c0ebcd8`, `h939_ctrl_circuit_selftest()==0`.
- **Appendix C (`h939_appC_compact.c`):** `41,929 B`, SHA-256 `4c8257dd6d0e35b98abb16eef8f5fe181b8219092f53b65c50832e9767304d03`, `p0_discover_advice_h939()` (`CAP_DISC_STEPS=2^50`), `h939_verify_hit7_advice()==0`, `h939_test_disc_cap_abort()==0`.
#### Table 4.2A — Online 1-Hot CFG (`cfg_1hot_online`, `5 g/dec`)
Cell (App B `cfg_decision_cell_5g`): `1 NOT (cond^1) + 2 AND + 1 OR = 4 <= 5` gates/decision.
|Owner|Dec/SW|Gates/SW|
|---|---:|---:|
|`all_sites`|50,856,781,457|254,283,907,285|
|**TOTAL `cfg_1hot_online`**|**`50,856,781,457`**|**`254,283,907,285`**|
#### Table 4.2B — `3g/bit` Write-Enable Mux (`cfg_scalar_wemux_online`)
Cell (App B `wemux_bit_3g`): `old ^ (we & (nw ^ old))` = `3` gates/bit exact.
|Owner|Sites|Bits/SW|Gates/SW|
|---|---:|---:|---:|
|`all_sites`|115|40,099,666,106|120,298,998,318|
|**TOTAL `cfg_scalar_wemux_online`**|All|**`40,099,666,106`**|**`120,298,998,318`**|
#### Table 4.2C — `K_f>1` Call-Frame Mux (`call_frame_mux_online`)
Exact closed-form circuit formula (App B, caller-side outside callees): `g_call(K_f, w_arg, w_ret) = 3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f`.
|Callee|`K_f`|`w_arg`|`w_ret`|Calls/SW|g/call|Gates/SW|
|---|---:|---:|---:|---:|---:|---:|
|`compress39_reg`|2|768|256|64|2,566|164,224|
|`d19_recon_and_claw`|4|0|1|1,041,000|15|15,615,000|
|`flush_h7_u16`|12|0|1|300,406|47|14,119,082|
|`h932_s2_grp_1`|16|0|1|15,744,000|63|991,872,000|
|`h932_s2_grp_d`|16|0|1|15,744,000|63|991,872,000|
|`h932_s2_grp_f`|16|0|1|15,744,000|63|991,872,000|
|`stage3_check_y`|17|0|1|5,800,000|67|388,600,000|
|`stage3_test_w11_post`|2|128|8|92,801|398|36,934,798|
|`store_u256_be`|8|320|0|8|6,744|53,952|
|`store_u32_be`|8|96|0|64|2,040|130,560|
|**TOTAL `call_frame_mux_online`**|—|—|—|—|—|**`3,431,233,616`**|
## 5. Exact Rational `P5a_T1(d_k)` Across All 32 Targets (`>= 2^-67.703902`)
Base `d=0` satisfies `P5a_T1 = 43,908,997,970,958,825/2^123 = 2^-67.714634` (`0.0 b` gap); across all `32` `S17*` targets, `min P5a_T1(d_k) = 2^-67.703901429 >= 2^-67.703902` and `max P5a_T1(d_k) = 2^-67.700293052 <= 2^-67.700293` (verified live in `verify_hit7_sfs_and_tail_h939.py`).
## 6. All 32 Strong `Hit7_EL8SWAP` R26 `W[11]` Classes (`16` Base + `16` `CK32_extra_4k`) & Exact 50/50 `b31` Split
Every `W[11]` class emitted by `H940` (`16` base `H932_8k` + `16` `CK32_extra_4k`, identical to `H939`) is weighted by its exact `2^32` R26 count relative to Tier-1 (`9,830,400 = 600*2^14`), with exact `b31_0 == b31_1 == count/2` verified live in `verify_hit7_sfs_and_tail_h939.py` (`r26_32cls_b31_ok=1`):
|Class|`ds0(W11)`|`tgt = -ds0`|Exact Count (`/2^32`)|`b31_0 == b31_1`|Weight vs `T1`|
|---|---|---|---:|---:|---:|
|`T1_a`|`0x40017cc1`|`0xbffe833f`|`9,830,400`|`4,915,200`|`1.000000`|
|`T1_b`|`0xc0017cc1`|`0x3ffe833f`|`9,830,400`|`4,915,200`|`1.000000`|
|`C1_a`|`0x3ffe8341`|`0xc0017cbf`|`8,388,608`|`4,194,304`|`0.853333`|
|`C1_b`|`0xbffe8341`|`0x40017cbf`|`8,388,608`|`4,194,304`|`0.853333`|
|`C2_a`|`0x400184c1`|`0xbffe7b3f`|`5,652,480`|`2,826,240`|`0.575000`|
|`C2_c`|`0xc00184c1`|`0x3ffe7b3f`|`5,652,480`|`2,826,240`|`0.575000`|
|`C2_d`|`0x400284c1`|`0xbffd7b3f`|`5,652,480`|`2,826,240`|`0.575000`|
|`C2_e`|`0xc00284c1`|`0x3ffd7b3f`|`5,652,480`|`2,826,240`|`0.575000`|
|`C2_b`|`0x40027cc1`|`0xbffd833f`|`5,636,096`|`2,818,048`|`0.573333`|
|`C2_f`|`0xc0027cc1`|`0x3ffd833f`|`5,636,096`|`2,818,048`|`0.573333`|
|`C0_a`|`0x3ffd8341`|`0xc0027cbf`|`4,194,304`|`2,097,152`|`0.426667`|
|`C0_c`|`0xbffd8341`|`0x40027cbf`|`4,194,304`|`2,097,152`|`0.426667`|
|`C0_d`|`0x3ffe7b41`|`0xc00184bf`|`4,194,304`|`2,097,152`|`0.426667`|
|`C0_e`|`0xbffe7b41`|`0x400184bf`|`4,194,304`|`2,097,152`|`0.426667`|
|`C0_b`|`0x3ffd7b41`|`0xc00284bf`|`4,194,304`|`2,097,152`|`0.426667`|
|`C0_f`|`0xbffd7b41`|`0x400284bf`|`4,194,304`|`2,097,152`|`0.426667`|
|`K1_a`|`0x3ffd8441`|`0xc0027bbf`|`5,586,944`|`2,793,472`|`0.568333`|
|`K1_b`|`0xbffd8441`|`0x40027bbf`|`5,586,944`|`2,793,472`|`0.568333`|
|`K1_c`|`0x3ffe8441`|`0xc0017bbf`|`5,586,944`|`2,793,472`|`0.568333`|
|`K1_d`|`0xbffe8441`|`0x40017bbf`|`5,586,944`|`2,793,472`|`0.568333`|
|`K2_a`|`0x3ffd7c41`|`0xc00283bf`|`5,570,560`|`2,785,280`|`0.566667`|
|`K2_b`|`0xbffd7c41`|`0x400283bf`|`5,570,560`|`2,785,280`|`0.566667`|
|`K2_c`|`0x3ffe7c41`|`0xc00183bf`|`5,570,560`|`2,785,280`|`0.566667`|
|`K2_d`|`0xbffe7c41`|`0x400183bf`|`5,570,560`|`2,785,280`|`0.566667`|
|`K0_a`|`0x40017bc1`|`0xbffe843f`|`4,456,448`|`2,228,224`|`0.453333`|
|`K0_b`|`0xc0017bc1`|`0x3ffe843f`|`4,456,448`|`2,228,224`|`0.453333`|
|`K0_c`|`0x400183c1`|`0xbffe7c3f`|`4,456,448`|`2,228,224`|`0.453333`|
|`K0_d`|`0xc00183c1`|`0x3ffe7c3f`|`4,456,448`|`2,228,224`|`0.453333`|
|`K0_e`|`0x40027bc1`|`0xbffd843f`|`4,456,448`|`2,228,224`|`0.453333`|
|`K0_f`|`0xc0027bc1`|`0x3ffd843f`|`4,456,448`|`2,228,224`|`0.453333`|
|`K0_g`|`0x400283c1`|`0xbffd7c3f`|`4,456,448`|`2,228,224`|`0.453333`|
|`K0_h`|`0xc00283c1`|`0x3ffd7c3f`|`4,456,448`|`2,228,224`|`0.453333`|
## 8. Gate-Ledger Accounting (`hashsmash-gate-ledger-v3`, Elementary Zero-LP Site Matrix)
AST-audited closed-form ledger (`audit_h940.py`, `0` AST errors, `115` sites, `33` primitive rows, `21` caps: `8` direct + `13` 1-bit binary ripple, `0` ZAM, `0` variable shifts, `0` ternaries, `0` `dd_loop`). **Dynamic-vs-billed verification:** `2,048/2,048` SWs (reused from `H939` via `4/4` `53/53` live parity), `0` violations across all `115/115` sites, `33/33` primitives, CFG (`max_dec=50,200,095,786 <= 50,856,781,457`), WE (`max_we=39,561,340,155 <= 40,099,666,106`), Frame (`max_frame=3,364,443,562 <= 3,431,233,616`), Target (`<= 4,296,512`), and `B_win` (`seed 6001`: `dyn=1,384,108,539,934 <= billed=1,412,731,443,599`, ratio `0.9796`; panel max `1,392,619,383,162`, `98.57%`; cap-saturated exact `== 1,412,731,443,599`).
### 8.0 Complete Source-to-Site Partition, Cap-Abort Dominance & Execution Verification
1. **Complete `115`-Site Source Partition of Appendix A (`h940_hit7_armc_p16_appA_final.c`, `0` unbilled code):** Every statement in Appendix A is statically assigned to one site in Table 8.1A (`1` `S0_outer_driver` + `21` core pipeline `FN_*` + `12` Stage-2 `FN_h932_fin_s*` + `13` ripple high-word `FN_dec_hi_*` + `59` cap-guard `CAP_*` across `21` caps + `4` dispatch mux `MX_*` + `5` residual `EXIT_push_while`, `EXIT_bm_while`, `AUDIT_qi_2bit_xor`, `AUDIT_s3b_6way_dispatch`, `EXIT_s3lane_while` = `115` sites), plus `compress39_reg` (`target_compressions`), `store_u32_be`/`store_u256_be` (`found_output_serial_stores` + `call_frame_mux_online`), `h939_verify_advice` (startup-only, `preproc_startup_*`), `stage3_test_w11_post` (outlined `K_f=2` cold body inside `CAP_F10_HIT_post` + `call_frame_mux_online`), and `test_verified_good_pair` (`K_f=1`, inside `CAP_G1_post`). All `_AI` leaf helpers unfold statically; `0` recursion (`CYCLES=[]`), `0` ZAM, `0` variable shifts, `0` ternaries, `0` `dd_loop` (`130` structural fixed-bound unrolls across `4` loops).
2. **Ordinary, Failed, and Cap-Aborted Window Dominance:** Every cap guard checks and decrements before executing its guarded body (`CAP_*_att` bills `K+1` attempts incl. aborting tick; `CAP_*_post` bills `<= K` entries; `CAP_*_wrap` & `FN_dec_hi_*` bill `floor((K+1-t0)/P)+1` wraps). On saturation, the guard returns immediately to `v86_run_online_window`, aborting downstream work; thus every site multiplicity in any ordinary, failed, or cap-aborted window is `<= Mult` in Table 8.1A. On the complementary `S1` split (`s1_fast+s1_slow==98,304`), `FN_s1_10a_d18_d17_u64_slow` dominates `fast` componentwise on every primitive, `d`, and `wb`, so billing `s1_slow=18,000, s1_fast=80,304` is an unconditional upper bound.
3. **Completed Verification & Dot-Product Re-Check:** Substituting all `2,048/2,048` held-out SWs into all `115` sites gives `0` violations across `33/33` primitives, `CFG`, `WE`, `10` frame callees, `Target`, and `B_win` (max `1,392,619,383,162 <= 1,412,731,443,599`, `98.57%`), while cap saturation reproduces `B_win=1,412,731,443,599` exact. `experiments/verify_h940.py` independently recomputes the full `115`-site dot product (`33` prims, `CFG`, `WE`, `Frame`, `Target`, `B_win`, `G_WIN`, `time_log2`).
### 8.1A Complete Elementary Site Operation Matrix
|Site|Mult|`d`|`wb`|Total g/SW|Per-Exec Prims|
|---|---:|---:|---:|---:|---|
|`S0_outer_driver`|1|2|256|4952|1s3 32=1 64+5 64!=4 64<8|
|`MX_s2y_byte`|88600000|33|8|16745400000|0|
|`FN_v86_run_online_window`|1|1082113|34714483|309173851|1a9238272 1o2359296 1x7566336 32+688896 32a294912 32-196608 32<385 32x1081344|
|`FN_flush_partial_if_nonempty`|384|18|108|843264|1a6 1o48 8s24 32s12|
|`FN_push_s1_10a_all8`|98304|169|0|127107072|1o448|
|`FN_push_bb6_univ_branchless`|1586000|21|0|2739022000|1a172 1o84 1x186 32+3 32a2 32-3 32x6|
|`FN_push_h7_raw`|4806496|7|50|889201760|0|
|`FN_flush_h7_u16`|300401|25|1512|1563286804|1o7 8o1 16a14 16o6 16x13|
|`FN_h930_drain_one_corner`|1802400|190|192|3635440800|1o483 8o1|
|`FN_d19_recon_and_claw`|1041000|0|64|372678000|1a13 1x121 32o1|
|`FN_handle_true_claw`|1041000|10|2|838005000|32+1 32=1 32-2 32x7|
|`FN_h932_s2_grp_1`|15744000|203|480|277928832000|1a517 1o124 1x1317 8a161 8o51 8x531 16a101 16o34 16x321|
|`FN_h932_fin_s22`|125952000|5|0|3526656000|1o3|
|`FN_h932_fin_s20`|251904000|9|0|13099008000|1o7|
|`FN_h932_fin_s18`|125952000|9|0|6549504000|1o7|
|`FN_h932_fin_s16`|251904000|18|0|26198016000|1o14|
|`FN_h932_s2_grp_d`|15744000|203|480|161517696000|1a993 1o278 1x2885 8a101 8o34 8x321|
|`FN_h932_fin_s14`|125952000|3|0|2015232000|1o1|
|`FN_h932_fin_s12`|251904000|5|0|7053312000|1o3|
|`FN_h932_fin_s10`|125952000|5|0|3526656000|1o3|
|`FN_h932_fin_s8`|251904000|9|0|13099008000|1o7|
|`FN_h932_s2_grp_f`|15744000|203|480|394119552000|1a1326 1o377 1x3987 8a262 8o85 8x852 16a101 16o34 16x321|
|`FN_h932_fin_s6`|125952000|7|0|5038080000|1o5|
|`FN_h932_fin_s4`|251904000|14|0|20152320000|1o10|
|`FN_h932_fin_s2`|125952000|14|0|10076160000|1o10|
|`FN_h932_fin_s0`|251904000|27|0|39297024000|1o21|
|`FN_stage3_check_y`|5800000|2|0|2517200000|1a23 1o30 1x41 8a2 8o3 8s1 8x10 32o1 32-1|
|`FN_mark_cv_done`|32|8|1|1376|0|
|`FN_step18_ok`|13200|2|0|52509600|32+14 32a4 32!=2 32s1 32-7 32x12|
|`FN_dec_hi_S3MASK`|1493751|1|32|475012818|32=1 32-1|
|`FN_dec_hi_S3MASK_LO`|729688|1|32|232040784|32=1 32-1|
|`FN_dec_hi_S3LANE`|423438|1|32|134653284|32=1 32-1|
|`FN_dec_hi_F10PRE`|362501|1|32|115275318|32=1 32-1|
|`FN_dec_hi_S2Y`|2768751|1|32|880462818|32=1 32-1|
|`FN_dec_hi_FIN29`|11062501|1|32|3517875318|32=1 32-1|
|`FN_dec_hi_FIN25`|44000001|1|32|13992000318|32=1 32-1|
|`FN_dec_hi_CLAW`|30751|1|32|9778818|32=1 32-1|
|`FN_dec_hi_F9`|30751|1|32|9778818|32=1 32-1|
|`FN_dec_hi_D19`|32532|1|32|10345176|32=1 32-1|
|`FN_dec_hi_RU4S2`|129219|1|32|41091642|32=1 32-1|
|`FN_dec_hi_BM`|443126|1|32|140914068|32=1 32-1|
|`FN_h930_s3b_6c_eval`|300400|3|0|4506000|0|
|`FN_commit_h7_bank`|1201628|6|200|811098900|8=3|
|`FN_dec_hi_PUSH`|49563|1|32|15761034|32=1 32-1|
|`FN_compress39_b0_w15_reg`|98304|0|0|3996254208|32+206 32a46 32x233|
|`FN_init_b0_prefix15_reg`|1|0|1504|33728|32+144 32a32 32x188|
|`MX_s3b_y4_0`|149600|0|3072|10981836800|16a736 16o768 16x2508|
|`MX_s3b_y4_1_y5_0`|75400|0|3072|4830425600|16a638 16o768 16x2022|
|`MX_s3b_y4_1_y5_1`|75400|0|3072|4177763200|16a470 16o704 16x1713|
|`FN_s1_10a_d18_d17_u64_fast`|80304|0|512|3613037568|1a16 1o16 1x24 8+19 8a2 8-1 8x2 64a163 64o41 64x463|
|`FN_s1_10a_d18_d17_u64_slow`|18000|0|512|1761426000|1a16 1o16 1x25 8+19 8a2 8-1 8x2 64a416 64o48 64x1029|
|`CAP_BM_att`|1|55833756|55833756|446670048|0|
|`CAP_BM_loop`|28360001|1|0|907520032|1a11 1o16|
|`CAP_BM_post`|28360000|8|0|4963000000|1a27 1o8 1x100|
|`CAP_BM_wrap`|443126|1|0|2215630|0|
|`CAP_CLAW_att`|1|1906505|1906505|15252040|0|
|`CAP_CLAW_post`|984000|105|2073|15876840000|1o7 8o1 16o1 32+43 32a4 32-13 32x19|
|`CAP_CLAW_wrap`|30751|1|0|153755|0|
|`CAP_D19_att`|1|2016942|2016942|16135536|0|
|`CAP_D19_post`|1041000|1|88|280029000|0|
|`CAP_D19_wrap`|32532|1|0|162660|0|
|`CAP_F10PRE_att`|1|22475005|22475005|179800040|0|
|`CAP_F10PRE_post`|11600000|3|1|4036800000|1a11 1o1 1x10 32-2|
|`CAP_F10PRE_wrap`|362501|1|0|1812505|0|
|`CAP_F10_HIT_att`|92801|1|0|12064130|32<1|
|`CAP_F10_HIT_post`|92800|3|32|209820800|1a2 1x6 32+3 32a3 32-8 32x11|
|`CAP_F9_att`|1|1906505|1906505|15252040|0|
|`CAP_F9_post`|984000|0|0|151536000|32-1|
|`CAP_F9_wrap`|30751|1|0|153755|0|
|`CAP_FIN25_att`|1|5544000006|5544000006|44352000048|0|
|`CAP_FIN25_post`|2816000000|1|0|132352000000|1a7 1o1 1x34|
|`CAP_FIN25_wrap`|44000001|1|0|220000005|0|
|`CAP_FIN29_att`|1|1393875006|1393875006|11151000048|0|
|`CAP_FIN29_post`|708000000|0|1|30444000000|1a6 1o2 1x32|
|`CAP_FIN29_wrap`|11062501|1|0|55312505|0|
|`CAP_FL_H7_0_att`|149601|1|0|19448130|32<1|
|`CAP_FL_H7_0_post`|149600|0|32|37400000|32+1|
|`CAP_FL_H7_1_att`|75401|1|0|9802130|32<1|
|`CAP_FL_H7_1_post`|75400|0|32|18850000|32+1|
|`CAP_FL_H7_2_att`|75401|1|0|9802130|32<1|
|`CAP_FL_H7_2_post`|75400|0|32|18850000|32+1|
|`CAP_G1_att`|33|1|0|4290|32<1|
|`CAP_G1_post`|32|17|2435|764512|1o7 8o1 16o1 32+15 32a15 32o1 32-72 32x66 64o3 64x4|
|`CAP_PUSH_att`|1|3072880|3072880|24583040|0|
|`CAP_PUSH_loop`|1586001|1|0|107848068|1a4 1o17 8a1 8-1|
|`CAP_PUSH_post`|1586000|10|1|328302000|32-1|
|`CAP_PUSH_wrap`|49563|1|0|247815|0|
|`CAP_RU4S2_att`|1|16281568|16281568|130252544|0|
|`CAP_RU4S2_post`|8270000|0|2|686410000|1a6 1o2 1x69|
|`CAP_RU4S2_wrap`|129219|1|0|646095|0|
|`CAP_S18_CHK_att`|13201|1|0|1716130|32<1|
|`CAP_S18_CHK_post`|13200|12|289|59386800|32+7 32a4 32-11 32x21|
|`CAP_S1_SLW_att`|18001|1|0|2340130|32<1|
|`CAP_S1_SLW_post`|18000|0|32|4500000|32+1|
|`CAP_S2Y_att`|1|171662505|171662505|1373300040|0|
|`CAP_S2Y_post`|88600000|4|2|40047200000|1a75 1o17 1s1 1x267 32x2|
|`CAP_S2Y_wrap`|2768751|1|0|13843755|0|
|`CAP_S3LANE_att`|1|26253130|26253130|210025040|0|
|`CAP_S3LANE_loop`|13550001|1|0|162600012|1o7|
|`CAP_S3LANE_post`|13550000|1|8|1151750000|1a4 1o10 8a1 8-1|
|`CAP_S3LANE_wrap`|423438|1|0|2117190|0|
|`CAP_S3MASK_att`|1|92612505|92612505|740900040|0|
|`CAP_S3MASK_post`|47800000|9|24|39004800000|1a148 1o64 1x360 8!=1 8o2 16o2 32o1 32x1|
|`CAP_S3MASK_wrap`|1493751|1|0|7468755|0|
|`CAP_S3MASK_LO_att`|1|45240630|45240630|361925040|0|
|`CAP_S3MASK_LO_loop`|23350001|1|0|1611150069|32o2|
|`CAP_S3MASK_LO_post`|23350000|4|0|9246600000|1a64 1o34 1x174 8o1 16o1 16x1 32o2|
|`CAP_S3MASK_LO_wrap`|729688|1|0|3648440|0|
|`CAP_S3_KP_att`|5800001|1|0|754000130|32<1|
|`CAP_S3_KP_post`|5800000|3|120|3068200000|32+1|
|`EXIT_push_while`|6291456|1|0|75497472|1o7|
|`EXIT_bm_while`|115353600|1|0|1384243200|1o7|
|`AUDIT_qi_2bit_xor`|115353600|0|0|115353600|1x1|
|`AUDIT_s3b_6way_dispatch`|300400|0|0|2703600|1a6 1o3|
|`EXIT_s3lane_while`|5800000|1|0|69600000|1o7|
|**SUM (115 sites)**|—|**`50,856,781,457`**|**`40,099,666,106`**|**`1,409,295,913,471`**|Exact dot product|
### 8.1B Complete 33-Row Online Integer Primitive Totals
|Ledger ID|W|Op|Count/SW|Cap|Gates/SW|Sites|
|---|---:|---|---:|---:|---:|---:|
|`int1_and`|1|and|85571754455|1|85571754455|23|
|`int1_or`|1|or|44220405647|1|44220405647|42|
|`int1_select`|1|select|88600003|3|265800009|2|
|`int1_xor`|1|xor|296561957032|1|296561957032|19|
|`int8_add`|8|add|1867776|34|63504384|2|
|`int8_and`|8|and|8276788609|8|66214308872|8|
|`int8_equal`|8|equal|3604884|15|54073260|1|
|`int8_not_equal`|8|not_equal|47800000|15|717000000|1|
|`int8_or`|8|or|2815916833|8|22527334664|10|
|`int8_select`|8|select|5809216|24|139421184|2|
|`int8_subtract`|8|subtract|15234305|34|517966370|4|
|`int8_ucompare`|8|unsigned_compare|0|29|0|0|
|`int8_xor`|8|xor|26885972608|8|215087780864|6|
|`int16_add`|16|add|0|74|0|0|
|`int16_and`|16|and|3378142414|16|54050278624|6|
|`int16_or`|16|or|1418210038|16|22691360608|10|
|`int16_ucompare`|16|unsigned_compare|0|61|0|0|
|`int16_xor`|16|xor|10791719013|16|172667504208|7|
|`int32_add`|32|add|75725144|154|11661672176|15|
|`int32_and`|32|and|12309408|32|393901056|9|
|`int32_equal`|32|equal|62597574|63|3943647162|15|
|`int32_not_equal`|32|not_equal|26400|63|1663200|1|
|`int32_or`|32|or|148041034|32|4737313088|6|
|`int32_select`|32|select|17808|96|1709568|2|
|`int32_subtract`|32|subtract|113937485|154|17546372690|25|
|`int32_ucompare`|32|unsigned_compare|6224825|125|778103125|9|
|`int32_xor`|32|xor|285943876|32|9150204032|12|
|`int64_add`|64|add|5|314|1570|1|
|`int64_and`|64|and|20577552|64|1316963328|2|
|`int64_not_equal`|64|not_equal|4|127|508|1|
|`int64_or`|64|or|4156560|64|266019840|3|
|`int64_ucompare`|64|unsigned_compare|8|253|2024|1|
|`int64_xor`|64|xor|55702880|64|3564984320|3|
### 8.2 Direct Components, Target Calls, Random Draws & Exact Totals
- **Target (`target_compressions`):** `64 x 20,196,180,429,367,767` (`2*CAP_G1`, disjoint from Tables 8.1A/8.1B).
- **RNG (`independent_uniform_random256`):** `<= 2 x 20,196,180,429,367,767 = 40,392,360,858,735,534` (`worst_case`, cap `0`).
- **CFG (`cfg_1hot_online`):** `254283907285` g/SW (`5 x 50,856,781,457`, Table 4.2A) x `20196180429367767`.
- **WE (`cfg_scalar_wemux_online`):** `120298998318` g/SW (`3 x 40,099,666,106`, Table 4.2B) x `20196180429367767`.
- **Frame (`call_frame_mux_online`):** `3431233616` g/SW (Table 4.2C) x `20196180429367767`.
- **Exit (`outer_driver_exit_check`):** `4546` gates once.
- **Exact Totals:** `B_win = 1412731443599` x `G_WIN = 20196180429367767` + `4546` + `3483328` (serialization companion rows) + `B_pre = 233489716147583165325687552` = **`B_total = 28765268849314180294118248859`** -> **`time_log2 = 78.688103350923`** (`D = 59,073`).
### 8.3 Static Worst-Case Offline Bounds (Appendix A & Appendix C)
All offline ops are exhibited in Appendix C (`h939_appC_compact.c`, `CAP_DISC_STEPS = 2^50`, acyclic `.ci` call graph with `0` recursion via iterative `scb_iter`, `0` unmetered non-bounded loops, and worst-case inter-procedural AST segment bounds `<= 1,159 < 8,192` non-mem, `<= 394` raw memory accesses => `<= 1,576 < 2,048` 4x-straddled `ab=15` width-64 word-prims, `<= 163 < 8,192` branches per `CHG(sp, 1)`), Appendix A + `vrf(0,0)` startup (`<= 29,560 << 2^20` non-mem, `<= 15,004 << 2^15` 4x-straddled mem, `<= 5,051 << 2^20` branches), and `256` output byte stores (`ab=59`). Every `preproc_*` row is a `worst_case` product of the program-enforced `d_chg`/`d_chg1` step cap (`<= 2^50 + 1,024`) and these statically proved per-segment ceilings: `M_off = 2,048*(2^50+1,024)+2^15+256 = 2,305,843,009,215,824,128`, `B_pre = 233489716147583165325687552`, `preprocessing_log2 = 71.743278216059`.
#### Table 8.3A. Inter-Procedural AST Worst-Case Segment Bounds per `CHG(sp, 1)` (`h939_appC_compact.c`)
Bottom-up DAG extraction over all `71` functions in Appendix C (`0` recursion, `0` unmetered loops; every loop header calls `d_chg`/`d_chg1` or has static bound `<= 32` / guarded `<= 16` folded into the segment cost; each binary op conservatively charged `2` non-mem ops and each array/struct/pointer access charged `4` width-64 primitives for worst-case subword straddling):
|Appendix C Routine|Max NonMem / `CHG`|Max Raw Mem / `CHG`|Max 4x Width-64 Mem / `CHG`|Max Branch / `CHG`|
|---|---:|---:|---:|---:|
|`scb_iter` (iterative `scb`)|102|55|220|10|
|`gs1_clean`|64|22|88|12|
|`mD_c`|63|10|40|9|
|`r22_c`|179|22|88|47|
|`ht_add` / `ht_clr`|46 / 20|24 / 9|96 / 36|9 / 5|
|`m1a_dfa_s`|268|46|184|37|
|`p20_c` / `p20_21_c`|178 / 418|49 / 76|196 / 304|39 / 125|
|`disc_s17_top16_bounded`|556|120|480|125|
|`disc_s3b_6c_h930_bounded`|558|190|760|139|
|`disc_w11_hint_h930_bounded`|234|22|88|21|
|`disc_hit7_core_bounded`|1,090|276|1,104|123|
|`vrf(m, &sp)` (metered)|1,056|182|728|63|
|**Global Max (`p0_discover_advice_h939`)**|**1,159** (`< 8,192`)|**394**|**1,576** (`< 2,048`)|**163** (`< 8,192`)|
|Offline ID|Count|Cap|Rationale|
|---|---|---|---|
|`preproc_advice_disc_nonmem`|`(2^50+1024)*8192`|`integer_caps_by_width:signed_divide:64:ab=-`|Exhibited AppC `p0_discover_advice_h939()` (`worst_case`: `<= 1,159 < 8,192`/CHG, Table 8.3A).|
|`preproc_advice_disc_mem`|`(2^50+1024)*2048`|`addressed_memory_caps:store:64:ab=15`|Exhibited AppC `p0_discover_advice_h939()` (`worst_case`: `<= 394` raw -> `<= 1,576 < 2,048` 4x-straddled/CHG, Table 8.3A & App P).|
|`preproc_startup_nonmem`|`2^20`|`integer_caps_by_width:signed_divide:64:ab=-`|AppA startup (`< 2,048`) + AppC `vrf(0,0)` (`<= 27,512`) = `<= 29,560 << 2^20` (`worst_case`).|
|`preproc_startup_mem`|`2^15`|`addressed_memory_caps:store:64:ab=15`|AppA startup (`<= 1,024`) + AppC `vrf(0,0)` (`<= 3,495` raw -> `<= 13,980` 4x) = `<= 15,004 << 2^15` (`worst_case`).|
|`found_output_serial_stores`|`256`|`addressed_memory_caps:store:8:ab=59`|Exhibited AppA `store_u256_be`/`store_u32_be` (`256` unaligned C byte pointer stores, `worst_case`): published unaligned C dereference cap (`2` 256-bit reads + `2` 256-bit writes + `28,303`-gate EA/bounds/lane-select/shift/mask/merge lowering = `1,773,193,274,085,330,675,851` g/store, valid for arbitrary caller pointer alignment) plus `+256` in `M_off` (App P). Serialization companion rows for the same `256` caller byte stores (each `worst_case`, charged once per run, outside `B_win`): `found_output_serial_ea_add` `256` x add64 `314` = `80,384`; `found_output_serial_bounds` `256` x unsigned_compare64 `253` = `64,768`; `found_output_serial_shift` `448` x variable-logical-shift256 `6137` = `2,749,376`; `found_output_serial_mask_and` `512` x and256 `256` = `131,072`; `found_output_serial_merge_or` `256` x or256 `256` = `65,536`; `found_output_serial_ctrl` `256` x conditional-branch256 `1532` = `392,192`; total `3,483,328` g added to `B_total` once.|
|`preproc_subword_ea_add`|`4*M_off`|`integer_caps_by_width:add:64:ab=-`|Subword EA adds across `M_off` (AppC + startup + `+256` output stores, `worst_case`, Table 8.3A & App P).|
|`preproc_subword_bounds`|`4*M_off`|`integer_caps_by_width:unsigned_compare:64:ab=-`|Subword bounds checks across `M_off` (AppC + startup + `+256` output stores, `worst_case`, Table 8.3A & App P).|
|`preproc_subword_shift_align`|`4*M_off`|`old_word_ram_primitive_caps:variable-logical-shift256:None:ab=-`|Subword alignment shifts across `M_off` (AppC + startup + `+256` output stores, `worst_case`, App P).|
|`preproc_subword_mask_and`|`6*M_off`|`old_word_ram_primitive_caps:and256:None:ab=-`|Subword lane masks across `M_off` (AppC + startup + `+256` output stores, `worst_case`, App P).|
|`preproc_subword_merge_or`|`4*M_off`|`old_word_ram_primitive_caps:or256:None:ab=-`|Subword lane merges across `M_off` (AppC + startup + `+256` output stores, `worst_case`, App P).|
|`preproc_subword_ctrl`|`4*M_off`|`old_word_ram_primitive_caps:conditional-branch256:None:ab=-`|Subword RMW branches across `M_off` (AppC + startup + `+256` output stores, `worst_case`, App P).|
|`preproc_offline_ctrl`|`(2^50+1024)*8192+2^20`|`old_word_ram_primitive_caps:conditional-branch256:None:ab=-`|Offline control branches (`worst_case`: `<= 163 < 8,192`/CHG in Table 8.3A + `<= 5,051 << 2^20` startup).|
### 8.4 `ab = 15` `readelf -SW` Memory Map (`<= 1 MiB`, `0 B` Gap)
|Region|Bytes|Word Range|
|---|---:|---|
|`.text + .text.unlikely`|`984,052`|`[0..30,751]`|
|`.rodata (+ cst)`|`236`|`+8`w|
|`.eh_frame + .note`|`6,008`|`+188`w|
|`.data`|`256`|`+8`w|
|`.bss`|`22,820`|`+714`w|
|`Worst-case stack (.ci longest chain; AppA <= 6,512, AppC 32,952)`|`32,952`|`+1030`w|
|`Staging + guard`|`288`|`+9`w|
|**TOTAL (`+1,964 B` headroom)**|**`1,046,612`**|**`[0..32,706] subset [0..32,767]`**|
## 9. Verification, Contiguous `2,048`-SW Panel (`MP-EB`), Caps & Overlap
- **Contiguous Held-Out `2,048`-SW Panel (reused from `H939` `376af958` by verified `4/4` `53/53` live FIPS-180-4 parity `seeds 6001..6004`, `200k/200k` E2E, `2M` arith + `500k` S3 bad-byte, `1M/1M` `lo22/lo16`; `seeds 6001..8048`, disjoint from dev runs, SHA-256 `fd2b48cddabafa6f...`, raw `w600` SHA-256 `ea058c879103a0cc...` embedded losslessly):** `2,048/2,048` SWs satisfy `rc=ab=fp=b0fp=z26=r26_miss=0`; `mean=6014.601416`, `sd=110.435506`, `SE=2.440303`. Corroborated live by `verify_hit7_step17_live_h939.py` (`32/32` `S17*` witnesses + organizer-seeded Stage-1-to-Step-17 E2E probe, `0` FIPS fail).
- **Multiplicity-Adjusted Maurer-Pontil Empirical-Bernstein LCB (`M=16@0.01`, `B=13200`):** Explicit `16`-way Bonferroni correction (`delta=0.01/16=0.000625`, `ln(2/delta)=8.070906`) yields **`W_LCB = 5883.358884` -> `78.688103350923`** (`M=1: 5926.936974->78.677703`, `1-way 0.005: 5916.003945->78.680344396634`, `M=256: 5840.081435->78.698828 (+0.0106 b)`, `M=4,096: 5796.993662->78.709426 (+0.0212 b)`, `M=65,536: 5754.039643->78.720071 (+0.0318 b)`, `t99: 6008.309745->78.658191815548`). Fixed-horizon `2,048`-SW panel assumes faithful execution without adaptive stopping beyond the declared `16`-way Bonferroni correction (`H6`).
|Cap|Limit|Mean +/- SD (`n=2048`)|Min / Max|Peak Util|
|---|---:|---:|---:|---:|
|`BM`|`28,360,000`|`28,090,212.6 +/- 17,411.9`|`28,031,534 / 28,146,985`|`99.2%`|
|`CLAW`|`984,000`|`967,002.8 +/- 1,169.4`|`962,373 / 970,968`|`98.7%`|
|`D19`|`1,041,000`|`1,022,948.3 +/- 1,203.4`|`1,017,989 / 1,026,636`|`98.6%`|
|`F10PRE`|`11,600,000`|`11,048,770.4 +/- 13,768.6`|`10,996,680 / 11,096,122`|`95.7%`|
|`F10_HIT`|`92,800`|`67,655.9 +/- 979.5`|`64,320 / 70,764`|`76.3%`|
|`F9`|`984,000`|`967,002.8 +/- 1,169.4`|`962,373 / 970,968`|`98.7%`|
|`FIN25`|`2,816,000,000`|`2,784,968,183.6 +/- 3,367,735.2`|`2,771,671,845 / 2,796,365,989`|`99.3%`|
|`FIN29`|`708,000,000`|`696,242,926.4 +/- 842,391.1`|`692,905,630 / 699,097,392`|`98.7%`|
|`FL_H7_0`|`149,600`|`147,813.6 +/- 117.3`|`147,388 / 148,179`|`99.1%`|
|`FL_H7_1`|`75,400`|`74,083.1 +/- 86.6`|`73,736 / 74,386`|`98.7%`|
|`FL_H7_2`|`75,400`|`74,091.5 +/- 86.4`|`73,804 / 74,374`|`98.6%`|
|`G1`|`32`|`1.0 +/- 1.0`|`0 / 6`|`18.8%`|
|`PUSH`|`1,586,000`|`1,572,845.0 +/- 867.5`|`1,569,352 / 1,575,764`|`99.4%`|
|`RU4S2`|`8,270,000`|`8,183,767.0 +/- 5,803.4`|`8,163,991 / 8,203,216`|`99.2%`|
|`S18_CHK`|`13,200`|`8,456.4 +/- 151.2`|`7,963 / 8,929`|`67.6%`|
|`S1_SLW`|`18,000`|`16,576.1 +/- 117.2`|`16,183 / 16,952`|`94.2%`|
|`S2Y`|`88,600,000`|`87,029,987.3 +/- 105,321.6`|`86,607,911 / 87,381,190`|`98.6%`|
|`S3LANE`|`13,550,000`|`12,890,375.9 +/- 16,537.9`|`12,825,194 / 12,948,760`|`95.6%`|
|`S3MASK`|`47,800,000`|`44,619,697.7 +/- 79,805.6`|`44,360,295 / 44,926,576`|`94.0%`|
|`S3MASK_LO`|`23,350,000`|`22,235,796.7 +/- 29,149.1`|`22,128,444 / 22,336,054`|`95.7%`|
|`S3_KP`|`5,800,000`|`5,524,432.7 +/- 7,038.0`|`5,496,627 / 5,548,145`|`95.7%`|
### 9.2 Conditional `B=13,200` Theorem 4A Overlap (`H7`) & Amplification (`Pr>=0.39`)
Under the standard 39R SHA-256 PRF/avalanche premise for one Super-Window (`98,304` CVs, `B=13,200`): short-range Step-18 diffusion decays to iid noise by `r=20..22` (verified in `verify_hit7_h2_planes_h939.py`: 48 `W_9` sibling pairs `r18 hd=20.021 rmsr=0.5123 -> r20 hd=32.312 rmsr=0.1365 -> r38 hd=31.562`; 24 shared-claw Arm-C diagonal-twin pairs `dt_hd_r22=128.042/256`; `b0_colls=0` across all 256 trials). Shared-`R` Arm-C `(dA, dB)` pairs differ by `-0x00200000` in `W[17]`, `EL17/ER17/A17`, and `W[24]` (producing distinct `R20..R38` carry/schedule trajectories), yielding `dg/dp_i >= 0.999212 > 0`, `PAIRS = 87,113,400`, `ov_exact = 2^-73.323901 < 2^-73` (using `max_k P5a_T1 <= 2^-67.700293`), and `G_WIN * (5883.358884*2^-67.703902 - 2^-73) >= -ln(0.61)` => `Pr >= 0.39`. Overlap sensitivity (`ov_exact` scaled): `100x -> 78.688751` (`+0.0005 b`), `1,000x -> 78.693211` (`+0.0049 b`), `10,000x -> 78.738595` (`+0.0503 b`), complete breakdown -> `91.198925584254`.
## 10. Explicit Heuristics (`H1`–`H7`) & Attribution
- **`H1-tail-smc-transfer`:** Exact rational `P5a_T1(d_k) >= 2^-67.703902` across all `32` `S17*` targets.
- **`H2-w9-zero-borrow-transfer`:** Structured 4-plane `W_9` introduces no material negative Steps `18..38` tail bias.
- **`H3-row26-class-weight-transfer`:** All `16` strong `W[11]` classes complete in proportion to their exact `2^32` R26 counts.
- **`H4-superwindow-yield-stability`:** `E[W_SW] >= 5883.358884` and `0` aborts across `21` caps (`2,048/2,048` held-out SWs).
- **`H5-advice-construction-cost`:** `240 B <= 512 B` advice bounded by exhibited AppC (`CAP_DISC_STEPS=2^50`, `B_pre=233489716147583165325687552`).
- **`H6-statistical-lcb-validity`:** Fixed-horizon `2,048`-SW `MP-EB (M=16@0.01, B=13200)` and exact rational `P5a_T1`.
- **`H7-within-window-overlap-dependence`:** Conditional Thm 4A overlap `ov_exact=2^-73.323901 < 2^-73` (breakdown `91.198925584254`).
### 10.1 Attribution
Double-Claw H940 builds directly on `376af958-8c7b-411f-a39b-9c78d01d8edd` (Double-Claw H939: `Hit7_EL8SWAP` Arm-C `P=16`, `K_17=32`, AppB + Rev 3 acyclic AppC, 240 B advice, `2,048`-SW `MP-EB` panel), `62651474-1604-4484-81e5-bb2e66605a94` (Jbenisek: `R39_DC_H932_D24r` Stage-2 half-width collapse/hoist/child-reuse identities), `586ab846-3751-420b-8370-5c3bdcceec5c` (Jbenisek: 1-bit ripple counters and `FIN_BIT_HM`), `91f76fda-ebd8-47cc-8e31-7b9231d5bc18` (H932), `ad076c8f` (H931), `3029330d`, `334103e7`, `aed7b0df`, `8ece58b9`, `da1014a2`, Dariia Porechna (`ef0e26f8`), Jeremy Benisek (`76d8a279`, `d09c92ee`, `1fd20175`, `8d692357`, `a23476c3`, `72866c7e`, `73c76e18`), mitchuski (`8f0b8121`), and soispoke (`7178e6ba`).
## Appendix A. Verbatim Standalone Freestanding C99 Implementation (`h940_hit7_armc_p16_appA_final.c`)
- Lines: `854` | Bytes: `298,156` | SHA-256: `969e289afb885cb6f64a31a5450494e70e93338a5615da764b30f687a83b05e5`
```c
/* H932 Hit7_EL8SWAP 16-Stream Freestanding C99 Double-Claw Engine (<=1 MiB RAM,nm -u = independent_uniform_random256 ONLY). */
#ifndef vL
#define vL 
#include <stdint.h>
#ifndef xK
#define xK 
#define sW 1u
#define Ib 1u
#define OS 1u
#define RP 24u
#define Om 1u
#define H930_USE_D25 0u
#define V86_CORE_NAME "h940_hit7_armc_p16_d24"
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
#define H930_G_WIN_LO 0x0047c051b04fe9d7ULL
#define V86_W_CV_WIN 98304u
#define V86_CAP_S1_SLW 18000u
#define xU 149600u
#define xX 75400u
#define xS 75400u
#define Pt 300400u
#define BA 16u
#define xN 1u
#define vM 0xb079c1a7u
#define Ka 0x907dc1a7u
#define AT 0x8febcbbeu
#define IH 0xafffc9feu
#define I9 0xfcccee0eu
#define aa7 0x7cccee4eu
#define J7 0x907c348bu
#define KB 0x907c34a3u
#define IE 0x3b283423u
#define V86_CAP_S3_KP 5800000u
#define V86_CAP_F10_HIT 92800u
#define V86_CAP_S18_CHK 13200u
#define rR 1u
#define V86_CAP_G1 32u
#define tc (2u * V86_CAP_G1)
#define LFSR5_L_PUSH 15u
#define LFSR5_HI_PUSH 49562u
#define LFSR6_L_BM 63u
#define LFSR6_HI_BM 443125u
#define LFSR6_L_RU4S2 15u
#define LFSR6_HI_RU4S2 129218u
#define LFSR5_L_D19 23u
#define LFSR5_HI_D19 32531u
#define LFSR5_L_F9 31u
#define LFSR5_HI_F9 30750u
#define LFSR5_L_CLAW 31u
#define LFSR5_HI_CLAW 30750u
#define LFSR6_L_FIN25 63u
#define LFSR6_HI_FIN25 44000000u
#define LFSR6_L_FIN29 63u
#define LFSR6_HI_FIN29 11062500u
#define LFSR5_L_S2Y 31u
#define LFSR5_HI_S2Y 2768750u
#define LFSR5_L_F10PRE 31u
#define LFSR5_HI_F10PRE 362500u
#define LFSR5_L_S3LANE 15u
#define LFSR5_HI_S3LANE 423437u
#define LFSR5_L_S3MASK_LO 15u
#define LFSR5_HI_S3MASK_LO 729687u
#define LFSR5_L_S3MASK 31u
#define LFSR5_HI_S3MASK 1493750u
#endif
#if sW != 1u
#error "core config verified"
#endif
#if V86_CAP_G1 < 32u
#error "V86_CAP_G1 >= 32 safety floor"
#endif
#if tc !=(2u * V86_CAP_G1)
#error "TARGET_COMPRESSIONS == 2*V86_CAP_G1"
#endif
#if rR != 1u
#error "S18_CHK maps strictly to s17_hits"
#endif
#if(V86_S18_E_VAL & ~V86_S18_E_MASK)!= 0u
#error "E_VAL subset of E_MASK"
#endif
#if(V86_S18_A_VAL & ~V86_S18_A_MASK)!= 0u
#error "A_VAL subset of A_MASK"
#endif
#if V86_ADVICE_BYTES != 240u
#error "240 B advice tape"
#endif
typedef uint8_t u1;
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
typedef uint64_t Ee __attribute__((vector_size(16)));
typedef uint64_t J8 __attribute__((vector_size(32)));
typedef union{Ee v;struct{u64 w0,w1;};}o9;
typedef union{J8 v;struct{u64 w0,w1,w2,w3;};}u256_t;
typedef struct{u16 lo;u8 hi;}u24_t;
typedef struct{u32 lo;u16 hi;}oD;
#define pJ static inline __attribute__((always_inline))
#define _AI pJ
#define ow static __attribute__((noinline))
#define LOCAL_NOINLINE_COLD static __attribute__((noinline,cold))
#define uz __attribute__((noinline))
#define V86_NOT_FOUND 0
#define V86_FOUND 1
#define V86_CAP_ABORT 3
extern void independent_uniform_random256(u256_t*out);
typedef struct{u64 cvs_run,s1_slow,s1_pushes,flushes_h7,fl_h7_0,fl_h7_1,fl_h7_2;u64 s15_bm_checks,ru4_s2_checks,d19_hits,f9_hits,claws;u64 fin23_hits,fin25_hits,fin29_hits,s2y_lanes,f10_pre_hits;u64 r17_nc_hits,r17_r18_hits,r17_fb_hits;u64 s3_kp_calls,s3_lane_trips,s3_mask_lo_evals,s3_mask_evals;u64 f10_hits,s17_hits,s18_ok_hits,g1_hits,cap_aborts,pb_odd_s3kp,pb_even_s3kp,pb_odd_f10,pb_even_f10,pb_odd_s17,pb_even_s17,pb_odd_f10pre,pb_even_f10pre;}v86_stats_t;void v86_startup_init(void);int v86_run_online_window(void);
int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]);
#ifdef V86_ENABLE_STATS
void v86_get_stats(v86_stats_t*out);
#endif
_AI u1 not1(u1 a){return(u1)((a^1)&1);}
_AI u1 x1(u1 a,u1 b){return(u1)((a^b)&1);}
_AI u1 a1(u1 a,u1 b){return(u1)((a&b)&1);}
_AI u1 o1(u1 a,u1 b){return(u1)((a|b)&1);}
_AI u1 n7(u1 s,u1 a,u1 b){return s?a:b;}
_AI u8 add8(u8 a,u8 b){return(u8)(a+b);}
_AI u8 GH(u8 a,u8 b){return(u8)(a-b);}
_AI u8 x8(u8 a,u8 b){return(u8)(a^b);}
_AI u8 xn8(u8 a,u8 b){return(u8)(~(a^b));}
_AI u8 a8(u8 a,u8 b){return(u8)(a&b);}
_AI u8 o8(u8 a,u8 b){return(u8)(a|b);}
_AI u8 n8(u8 a){return(u8)(~a);}
_AI u8 b8(u1 bit){return(u8)(0u-(u8)(bit&1));}
_AI u8 qe(u1 s,u8 a,u8 b){return s?a:b;}
_AI u16 add16(u16 a,u16 b){return(u16)(a+b);}
_AI u16 aku(u16 a,u16 b){return(u16)(a-b);}
_AI u16 rG(u16 a,u16 b){return(u16)(a^b);}
_AI u16 acG(u16 a,u16 b){return(u16)(~(a^b));}
_AI u16 rK(u16 a,u16 b){return(u16)(a&b);}
_AI u16 vn(u16 a,u16 b){return(u16)(a|b);}
_AI u16 qQ(u16 a){return(u16)(~a);}
_AI u16 b16(u1 bit){return(u16)(0u-(u16)(bit&1));}
_AI u16 ox(u1 s,u16 a,u16 b){return s?a:b;}
_AI u32 add32(u32 a,u32 b){return a+b;}
_AI u32 nW(u32 a,u32 b){return a-b;}
_AI u32 o2(u32 a,u32 b){return a^b;}
_AI u32 aeg(u32 a,u32 b){return ~(a^b);}
_AI u32 qv(u32 a,u32 b){return a&b;}
_AI u32 ty(u32 a,u32 b){return a|b;}
_AI u32 Jh(u32 a){return ~a;}
_AI u32 b32(u1 bit){return 0u-(u32)(bit&1);}
_AI u32 oP(u1 s,u32 a,u32 b){return s?a:b;}
_AI u64 add64(u64 a,u64 b){return a+b;}
_AI u64 akz(u64 a,u64 b){return a-b;}
_AI u64 nY(u64 a,u64 b){return a^b;}
_AI u64 ali(u64 a,u64 b){return ~(a^b);}
_AI u64 oL(u64 a,u64 b){return a&b;}
_AI u64 sM(u64 a,u64 b){return a|b;}
_AI u64 xk(u64 a){return ~a;}
_AI u64 om(u1 bit){return 0ULL-(u64)(bit&1);}
_AI u64 adf(u1 s,u64 a,u64 b){return s?a:b;}
_AI u1 un(u8 x){return o1(o1(o1((u1)(x&1),(u1)((x>>1)&1)),o1((u1)((x>>2)&1),(u1)((x>>3)&1))),o1(o1((u1)((x>>4)&1),(u1)((x>>5)&1)),o1((u1)((x>>6)&1),(u1)((x>>7)&1))));}
_AI u1 tN(u16 x){return un(o8((u8)x,(u8)(x>>8)));}
_AI u1 qH(u32 x){return tN(vn((u16)x,(u16)(x>>16)));}
_AI u1 Fu(u64 x){return qH(ty((u32)x,(u32)(x>>32)));}
_AI u8 Fj(u8 n){u1 b0=(u1)(n&1),b1=(u1)((n>>1)&1),b2=(u1)((n>>2)&1),b3=(u1)((n>>3)&1);u1 b4=(u1)((n>>4)&1),b5=(u1)((n>>5)&1),b6=(u1)((n>>6)&1);u1 q1=b0,q2=o1(q1,b1),q3=o1(q2,b2),q4=o1(q3,b3),q5=o1(q4,b4),q6=o1(q5,b5),q7=o1(q6,b6);u1 r2=not1(q4);u1 r1=o1(a1(not1(q2),q4),not1(q6));u1 r0=o1(o1(a1(not1(q1),b1),a1(not1(q3),b3)),o1(a1(not1(q5),b5),not1(q7)));return(u8)((u8)r0|((u8)r1<<1)|((u8)r2<<2));}
_AI u32 aaj(u32 x){return(u32)__builtin_ctz(x);}
_AI u64 pZ(u32 lo,u32 hi){return(u64)lo|((u64)hi<<32);}
_AI u32 L_(u32 x){return x^0x40000000u;}
_AI u16 rI(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10){return(u16)(((u16)b0<<0)|((u16)b1<<1)|((u16)b2<<2)|((u16)b3<<3)|((u16)b4<<4)|((u16)b5<<5)|((u16)b6<<6)|((u16)b7<<7)|((u16)b8<<8)|((u16)b9<<9)|((u16)b10<<10));}
_AI u32 ot(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){return((u32)b0<<0)|((u32)b1<<1)|((u32)b2<<2)|((u32)b3<<3)|((u32)b4<<4)|((u32)b5<<5)|((u32)b6<<6)|((u32)b7<<7)|((u32)b8<<8)|((u32)b9<<9)|((u32)b10<<10)|((u32)b11<<11)|((u32)b12<<12)|((u32)b13<<13)|((u32)b14<<14)|((u32)b15<<15)|((u32)b16<<16)|((u32)b17<<17)|((u32)b18<<18)|((u32)b19<<19)|((u32)b20<<20)|((u32)b21<<21)|((u32)b22<<22)|((u32)b23<<23)|((u32)b24<<24)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30)|((u32)b31<<31);}
_AI u64 VG(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){u32 lo=ot(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);return(u64)lo;}pJ u32 MQ(u32 t,u8 s){u1 a0=(u1)(t&1),b0=(u1)(s&1);u32 r=(u32)x1(a0,b0);u1 c=a1(a0,b0);{u1 a=(u1)((t>>1)&1),b=(u1)((s>>1)&1),p=x1(a,b);r|=(u32)x1(p,c)<<1;c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((t>>2)&1),b=(u1)((s>>2)&1),p=x1(a,b);r|=(u32)x1(p,c)<<2;c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((t>>3)&1),b=(u1)((s>>3)&1),p=x1(a,b);r|=(u32)x1(p,c)<<3;c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((t>>4)&1),b=(u1)((s>>4)&1),p=x1(a,b);r|=(u32)x1(p,c)<<4;c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((t>>5)&1),b=(u1)((s>>5)&1),p=x1(a,b);r|=(u32)x1(p,c)<<5;c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((t>>6)&1),b=(u1)((s>>6)&1),p=x1(a,b);r|=(u32)x1(p,c)<<6;c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((t>>7)&1),b=(u1)((s>>7)&1),p=x1(a,b);r|=(u32)x1(p,c)<<7;c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((t>>8)&1);r|=(u32)x1(a,c)<<8;c=a1(a,c);}{u1 a=(u1)((t>>9)&1);r|=(u32)x1(a,c)<<9;c=a1(a,c);}{u1 a=(u1)((t>>10)&1);r|=(u32)x1(a,c)<<10;c=a1(a,c);}{u1 a=(u1)((t>>11)&1);r|=(u32)x1(a,c)<<11;c=a1(a,c);}{u1 a=(u1)((t>>12)&1);r|=(u32)x1(a,c)<<12;c=a1(a,c);}{u1 a=(u1)((t>>13)&1);r|=(u32)x1(a,c)<<13;c=a1(a,c);}{u1 a=(u1)((t>>14)&1);r|=(u32)x1(a,c)<<14;c=a1(a,c);}{u1 a=(u1)((t>>15)&1);r|=(u32)x1(a,c)<<15;c=a1(a,c);}{u1 a=(u1)((t>>16)&1);r|=(u32)x1(a,c)<<16;c=a1(a,c);}{u1 a=(u1)((t>>17)&1);r|=(u32)x1(a,c)<<17;c=a1(a,c);}{u1 a=(u1)((t>>18)&1);r|=(u32)x1(a,c)<<18;c=a1(a,c);}{u1 a=(u1)((t>>19)&1);r|=(u32)x1(a,c)<<19;c=a1(a,c);}{u1 a=(u1)((t>>20)&1);r|=(u32)x1(a,c)<<20;c=a1(a,c);}{u1 a=(u1)((t>>21)&1);r|=(u32)x1(a,c)<<21;c=a1(a,c);}{u1 a=(u1)((t>>22)&1);r|=(u32)x1(a,c)<<22;c=a1(a,c);}{u1 a=(u1)((t>>23)&1);r|=(u32)x1(a,c)<<23;c=a1(a,c);}{u1 a=(u1)((t>>24)&1);r|=(u32)x1(a,c)<<24;c=a1(a,c);}{u1 a=(u1)((t>>25)&1);r|=(u32)x1(a,c)<<25;c=a1(a,c);}{u1 a=(u1)((t>>26)&1);r|=(u32)x1(a,c)<<26;c=a1(a,c);}{u1 a=(u1)((t>>27)&1);r|=(u32)x1(a,c)<<27;c=a1(a,c);}{u1 a=(u1)((t>>28)&1);r|=(u32)x1(a,c)<<28;c=a1(a,c);}{u1 a=(u1)((t>>29)&1);r|=(u32)x1(a,c)<<29;c=a1(a,c);}{u1 a=(u1)((t>>30)&1);r|=(u32)x1(a,c)<<30;c=a1(a,c);}{u1 a=(u1)((t>>31)&1);r|=(u32)x1(a,c)<<31;}return r;}pJ u8 KP(u8 x){u1 c=(u1)(x&1);u8 r=(u8)not1((u1)(x&1));{u1 a=(u1)((x>>1)&1);r|=(u8)(x1(a,c)<<1);c=a1(a,c);}{u1 a=(u1)((x>>2)&1);r|=(u8)(x1(a,c)<<2);c=a1(a,c);}{u1 a=(u1)((x>>3)&1);r|=(u8)(x1(a,c)<<3);c=a1(a,c);}{u1 a=(u1)((x>>4)&1);r|=(u8)(x1(a,c)<<4);c=a1(a,c);}{u1 a=(u1)((x>>5)&1);r|=(u8)(x1(a,c)<<5);c=a1(a,c);}{u1 a=(u1)((x>>6)&1);r|=(u8)(x1(a,c)<<6);c=a1(a,c);}{u1 a=(u1)((x>>7)&1);r|=(u8)(x1(a,c)<<7);}return r;}pJ u1 IC(u8 x){u1 b0=(u1)(x&1),b1=(u1)((x>>1)&1),b2=(u1)((x>>2)&1),b3=(u1)((x>>3)&1),b4=(u1)((x>>4)&1),b5=(u1)((x>>5)&1),b6=(u1)((x>>6)&1),b7=(u1)((x>>7)&1);return a1(a1(a1(b0,b1),a1(b2,b3)),a1(a1(b4,b5),a1(b6,b7)));}pJ u8 PA(u8 a_,u8 b_){u1 a0=(u1)(a_&1),b0=(u1)(b_&1);u8 r=(u8)x1(a0,b0);u1 c=a1(a0,b0);{u1 a=(u1)((a_>>1)&1),b=(u1)((b_>>1)&1),p=x1(a,b);r|=(u8)(x1(p,c)<<1);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>2)&1),b=(u1)((b_>>2)&1),p=x1(a,b);r|=(u8)(x1(p,c)<<2);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>3)&1),b=(u1)((b_>>3)&1),p=x1(a,b);r|=(u8)(x1(p,c)<<3);c=o1(a1(a,b),a1(p,c));}r|=(u8)(c<<4);return r;}pJ u16 MU(u16 a_,u16 b_){u1 a0=(u1)(a_&1),b0=(u1)(b_&1);u16 r=(u16)x1(a0,b0);u1 c=a1(a0,b0);{u1 a=(u1)((a_>>1)&1),b=(u1)((b_>>1)&1),p=x1(a,b);r|=(u16)(x1(p,c)<<1);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>2)&1),b=(u1)((b_>>2)&1),p=x1(a,b);r|=(u16)(x1(p,c)<<2);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>3)&1),b=(u1)((b_>>3)&1),p=x1(a,b);r|=(u16)(x1(p,c)<<3);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>4)&1),b=(u1)((b_>>4)&1),p=x1(a,b);r|=(u16)(x1(p,c)<<4);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>5)&1),b=(u1)((b_>>5)&1),p=x1(a,b);r|=(u16)(x1(p,c)<<5);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>6)&1),b=(u1)((b_>>6)&1),p=x1(a,b);r|=(u16)(x1(p,c)<<6);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>7)&1),b=(u1)((b_>>7)&1),p=x1(a,b);r|=(u16)(x1(p,c)<<7);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>8)&1),b=(u1)((b_>>8)&1),p=x1(a,b);r|=(u16)(x1(p,c)<<8);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>9)&1),b=(u1)((b_>>9)&1),p=x1(a,b);r|=(u16)(x1(p,c)<<9);c=o1(a1(a,b),a1(p,c));}{u1 a=(u1)((a_>>10)&1),b=(u1)((b_>>10)&1);r|=(u16)(x1(x1(a,b),c)<<10);}return r;}
#define _B2D(k)(((u64)((v>>k##u)&1))<<(2*k##u))|(((u64)((v>>k##u)&1))<<(2*k##u+1u))
#define _B2Q(a,b,c,d) _B2D(a)|_B2D(b)|_B2D(c)|_B2D(d)
_AI u64 tD(u32 v){return _B2Q(0,1,2,3)|_B2Q(4,5,6,7)|_B2Q(8,9,10,11)|_B2Q(12,13,14,15)|_B2Q(16,17,18,19)|_B2Q(20,21,22,23)|_B2Q(24,25,26,27)|_B2Q(28,29,30,31);}
_AI o9 MX(u64 v){o9 r;r.v=(Ee){tD((u32)v),tD((u32)(v>>32))};return r;}
_AI u24_t afn(u16 lo,u8 hi){return(u24_t){lo,hi};}
_AI u24_t u24_x(u24_t a,u24_t b){return(u24_t){rG(a.lo,b.lo),x8(a.hi,b.hi)};}
_AI u24_t u24_a(u24_t a,u24_t b){return(u24_t){rK(a.lo,b.lo),a8(a.hi,b.hi)};}
_AI u24_t u24_o(u24_t a,u24_t b){return(u24_t){vn(a.lo,b.lo),o8(a.hi,b.hi)};}
_AI u24_t u24_n(u24_t a){return(u24_t){qQ(a.lo),n8(a.hi)};}
_AI u24_t u24_b(u1 bit){return(u24_t){b16(bit),b8(bit)};}
_AI u24_t PE(u8 x){return(u24_t){(u16)((u16)x|((u16)x<<8)),x};}
_AI oD afJ(u32 lo,u16 hi){return(oD){lo,hi};}
_AI oD akA(oD a,oD b){return(oD){o2(a.lo,b.lo),rG(a.hi,b.hi)};}
_AI oD afR(oD a,oD b){return(oD){aeg(a.lo,b.lo),acG(a.hi,b.hi)};}
_AI oD akt(oD a,oD b){return(oD){qv(a.lo,b.lo),rK(a.hi,b.hi)};}
_AI oD akv(oD a,oD b){return(oD){ty(a.lo,b.lo),vn(a.hi,b.hi)};}
_AI oD aky(oD a){return(oD){Jh(a.lo),qQ(a.hi)};}
_AI oD aks(u1 bit){return(oD){b32(bit),b16(bit)};}
_AI oD MS(u24_t v){u32 lo=(u32)v.lo|((u32)v.hi<<16)|((u32)(v.lo&0xffu)<<24);u16 hi=(u16)((v.lo>>8)|((u16)v.hi<<8));return(oD){lo,hi};}
_AI oD afc(u8 x){return MS(PE(x));}
_AI oD abN(oD v){return(oD){(v.lo>>8)|((u32)(v.hi&0xffu)<<24),(u16)(v.hi>>8)};}
_AI u8 XA(oD v){return(u8)(v.lo&0xffu);}
_AI o9 rj(u64 a,u64 b){o9 r;r.v=(Ee){a,b};return r;}
_AI o9 aaT(void){return rj(0ULL,0ULL);}
_AI o9 WW(u1 bit){u64 m=om(bit);return rj(m,m);}
_AI o9 abi(o9 a){return rj(xk(a.w0),xk(a.w1));}
_AI o9 adx(o9 a,o9 b){return rj(nY(a.w0,b.w0),nY(a.w1,b.w1));}
_AI o9 ach(o9 a,o9 b){return rj(oL(a.w0,b.w0),oL(a.w1,b.w1));}
_AI o9 ae7(o9 a,o9 b){return rj(sM(a.w0,b.w0),sM(a.w1,b.w1));}
_AI u1 ae9(o9 v){return Fu(sM(v.w0,v.w1));}
_AI u256_t pM(u64 a,u64 b,u64 c,u64 d){u256_t r;r.v=(J8){a,b,c,d};return r;}
_AI u256_t K_(void){return pM(0ULL,0ULL,0ULL,0ULL);}
_AI u256_t M_(u256_t a,u256_t b){return pM(nY(a.w0,b.w0),nY(a.w1,b.w1),nY(a.w2,b.w2),nY(a.w3,b.w3));}
_AI u1 Ps(u256_t v){return Fu(sM(sM(v.w0,v.w1),sM(v.w2,v.w3)));}
_AI u256_t S4(u256_t a,u64 imm){u64 s0=add64(a.w0,imm),c0=(u64)(s0<a.w0);u64 s1=add64(a.w1,c0),c1=(u64)(s1<a.w1);u64 s2=add64(a.w2,c1),c2=(u64)(s2<a.w2);u64 s3=add64(a.w3,c2);return pM(s0,s1,s2,s3);}
_AI u1 uorder256_lt(u256_t a,u256_t b){u1 n3=(u1)(a.w3!=b.w3),l3=(u1)(a.w3<b.w3);u1 n2=(u1)(a.w2!=b.w2),l2=(u1)(a.w2<b.w2);u1 n1=(u1)(a.w1!=b.w1),l1=(u1)(a.w1<b.w1);u1 l0=(u1)(a.w0<b.w0);return n7(n3,l3,n7(n2,l2,n7(n1,l1,l0)));}
_AI u32 qz(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}
_AI u32 o7(u32 x){return o2(o2(qz(x,2),qz(x,13)),qz(x,22));}
_AI u32 oJ(u32 x){return o2(o2(qz(x,6),qz(x,11)),qz(x,25));}
_AI u32 oZ(u32 x){return o2(o2(qz(x,7),qz(x,18)),(x>>3));}
_AI u32 o4(u32 x){return o2(o2(qz(x,17),qz(x,19)),(x>>10));}
_AI u32 oq(u32 e,u32 f,u32 g){return o2(g,qv(e,o2(f,g)));}
_AI u32 oN(u32 a,u32 b,u32 c){return o2(b,qv(o2(a,b),o2(b,c)));}
_AI u1 Nm(u32 w){u1 b31=(u1)((w>>31)&1);return a1(not1(x1(x1((u1)((w>>20)&1),(u1)((w>>16)&1)),b31)),a1(not1(x1(x1((u1)((w>>10)&1),(u1)((w>>27)&1)),b31)),not1(x1(x1((u1)((w>>3)&1),(u1)((w>>14)&1)),b31))));}
_AI u1 aj3(u32 w){return Nm(w);}
_AI u1 Wk(u32 w){return(u1)(nW(oZ(add32(w,V86_DW9)),oZ(w))==V86_F9_TGT);}u64 V86_ADV_MEM64[24]=V86_ADV_MEM64_INIT;
static const u32 oK[BA]={0xf8000c8cu,0xf77ffc8eu,0xff80008eu,0x0000108cu,0xf8000c88u,0xf77ffc72u,0xf7800c86u,0xf7800c8au,0xf7fffc74u,0xf7fffc80u,0xf7fffc84u,0xf8000c78u,0xf77ffc82u,0xf7800c7au,0xf77ffc7eu,0xf7800c76u};
static u32 t_,uo,qs;
static u8 oY,Ex,KL,IP;
static const u256_t pz={.v={0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL}};
static const u256_t Ki={.v={H930_G_WIN_LO,0ULL,0ULL,0ULL}};
static u32 I3,JJ,CA,EN,HO,Pj,DC,DK,HT;
static u32 N3,Cy,AO,uW,ve;
static u64 DL,y3,x2,vO,vU,vW;
static u64 S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;
typedef struct{u32 lo;u8 hi;u8 v;}oM;
typedef struct{oM p0,p1,p2,p3;}pB;
_AI oM Ev(void){return(oM){0,0,0u};}
_AI oM uV(u1 s,oM a,oM b){return(oM){oP(s,a.lo,b.lo),qe(s,a.hi,b.hi),qe(s,a.v,b.v)};}
_AI pB wX(oM p0,oM p1,oM p2,oM p3){return(pB){p0,p1,p2,p3};}
static u8 qr;
static u1 og;
static oM H7_0_L1_P0,H7_0_L1_P1,H7_0_L1_P2;static u1 H7_0_L1_B0,H7_0_L1_B1;static u8 H7_0_BK_MASK;static pB H7_0_BK0,H7_0_BK1,H7_0_BK2,H7_0_BK3;
static oM H7_1_L1_P0,H7_1_L1_P1,H7_1_L1_P2;static u1 H7_1_L1_B0,H7_1_L1_B1;static u8 H7_1_BK_MASK;static pB H7_1_BK0,H7_1_BK1,H7_1_BK2,H7_1_BK3;
static oM H7_2_L1_P0,H7_2_L1_P1,H7_2_L1_P2;static u1 H7_2_L1_B0,H7_2_L1_B1;static u8 H7_2_BK_MASK;static pB H7_2_BK0,H7_2_BK1,H7_2_BK2,H7_2_BK3;
static oM H7_3_L1_P0,H7_3_L1_P1,H7_3_L1_P2;static u1 H7_3_L1_B0,H7_3_L1_B1;static u8 H7_3_BK_MASK;static pB H7_3_BK0,H7_3_BK1,H7_3_BK2,H7_3_BK3;
static oM H7_4_L1_P0,H7_4_L1_P1,H7_4_L1_P2;static u1 H7_4_L1_B0,H7_4_L1_B1;static u8 H7_4_BK_MASK;static pB H7_4_BK0,H7_4_BK1,H7_4_BK2,H7_4_BK3;
static oM H7_5_L1_P0,H7_5_L1_P1,H7_5_L1_P2;static u1 H7_5_L1_B0,H7_5_L1_B1;static u8 H7_5_BK_MASK;static pB H7_5_BK0,H7_5_BK1,H7_5_BK2,H7_5_BK3;
static u32 sH,tO,u_,Fw,Fo,KA;
static u32 yG,yF;
static u8 yu;
static u32 L1,NH;
static u8 pX;
typedef struct{u256_t wA,sj;u32 Zn,yi,yo,e14,e13;u32 Dd,Cv,NQ,Ng;u32 Tg,Qu,Vu,Fd;u32 pE,A_,w18,AN;u32 CZ,Ck,Cf,DJ,Da;u32 c24,Yb,Jb,Oe,Kr,H_;u32 JQ,KN,J1;}Ey;
static Ey nX;
typedef struct{u32 qN,sS,v8,rW,cv5,ce0,ch0,c9;u1 z_;}qM;
typedef struct{u32 D1,yC,EW;}wC;
#define _X16(T,P,a) static T P##a##0,P##a##1,P##a##2,P##a##3,P##a##4,P##a##5,P##a##6,P##a##7,P##a##8,P##a##9;
#define _D100(T,P) _X16(T,P,1)_X16(T,P,2)_X16(T,P,3)_X16(T,P,4)_X16(T,P,5)_X16(T,P,6)_X16(T,P,7)_X16(T,P,8)_X16(T,P,9)
#define _D256(T,P) static T P##0,P##1,P##2,P##3,P##4,P##5,P##6,P##7,P##8,P##9;_D100(T,P)_X16(T,P,10)_X16(T,P,11)_X16(T,P,12)_X16(T,P,13)_X16(T,P,14)_X16(T,P,15)_X16(T,P,16)_X16(T,P,17)_X16(T,P,18)_X16(T,P,19)_X16(T,P,20)_X16(T,P,21)_X16(T,P,22)_X16(T,P,23)_X16(T,P,24)static T P##250,P##251,P##252,P##253,P##254,P##255;
_D256(qM,CV_SLOT_)
_D256(wC,CV_B0_)
static u32 W15_BASE,t6;


static u256_t Dn,Cz,BK,DT,Ce,BF,Cc,BS;

static u1 qC;
static u32 r3,rD,rC,rz,tq,rE,rB,yB;
#define o6(NM) static u1 REM_##NM##_L0,REM_##NM##_L1,REM_##NM##_L2,REM_##NM##_L3,REM_##NM##_L4
#define qU(NM) static u1 REM_##NM##_L0,REM_##NM##_L1,REM_##NM##_L2,REM_##NM##_L3,REM_##NM##_L4,REM_##NM##_L5
o6(PUSH);qU(BM);qU(RU4S2);o6(D19);o6(F9);o6(CLAW);qU(FIN25);qU(FIN29);o6(S2Y);o6(F10PRE);o6(S3LANE);o6(S3MASK_LO);o6(S3MASK);
static u32 REM_PUSH_HI,REM_BM_HI,REM_RU4S2_HI,REM_D19_HI,REM_F9_HI,REM_CLAW_HI;
static u32 REM_FIN25_HI,REM_FIN29_HI,REM_S2Y_HI,REM_F10PRE_HI,REM_S3LANE_HI,REM_S3MASK_LO_HI,REM_S3MASK_HI;
#ifdef V86_ENABLE_STATS
static v86_stats_t zV;
#define od(F)(zV.F++)
#else
#define od(F)((void)0)
#endif
#define pA(NM) do{REM_##NM##_L0=(u1)((LFSR5_L_##NM >> 0u)& 1u);REM_##NM##_L1=(u1)((LFSR5_L_##NM >> 1u)& 1u);REM_##NM##_L2=(u1)((LFSR5_L_##NM >> 2u)& 1u);REM_##NM##_L3=(u1)((LFSR5_L_##NM >> 3u)& 1u);REM_##NM##_L4=(u1)((LFSR5_L_##NM >> 4u)& 1u);REM_##NM##_HI=LFSR5_HI_##NM;}while(0)
#define rZ(NM) do{REM_##NM##_L0=(u1)((LFSR6_L_##NM >> 0u)& 1u);REM_##NM##_L1=(u1)((LFSR6_L_##NM >> 1u)& 1u);REM_##NM##_L2=(u1)((LFSR6_L_##NM >> 2u)& 1u);REM_##NM##_L3=(u1)((LFSR6_L_##NM >> 3u)& 1u);REM_##NM##_L4=(u1)((LFSR6_L_##NM >> 4u)& 1u);REM_##NM##_L5=(u1)((LFSR6_L_##NM >> 5u)& 1u);REM_##NM##_HI=LFSR6_HI_##NM;}while(0)
_AI u1 akx(u1 l0,u1 l1,u1 l2,u1 l3,u1 l4){return a1(a1(l0,not1(l1)),a1(a1(not1(l2),not1(l3)),not1(l4)));}
_AI u1 akw(u1 l0,u1 l1,u1 l2,u1 l3,u1 l4,u1 l5){return a1(a1(a1(l0,not1(l1)),a1(not1(l2),not1(l3))),a1(not1(l4),not1(l5)));}
#define oO(NM) _AI u1 dec_hi_##NM(void){if(REM_##NM##_HI == 0u){od(cap_aborts);return 1u;}REM_##NM##_HI=nW(REM_##NM##_HI,1u);return 0u;}
oO(PUSH)oO(BM)oO(RU4S2)oO(D19)oO(F9)oO(CLAW)oO(FIN25)oO(FIN29)oO(S2Y)oO(F10PRE)oO(S3LANE)oO(S3MASK_LO)oO(S3MASK)
#define os(NM,xY) do{u1 Jg=REM_##NM##_L0;REM_##NM##_L0=not1(Jg);if(Jg){u1 Iz=REM_##NM##_L1;REM_##NM##_L1=not1(Iz);if(Iz){u1 Ix=REM_##NM##_L2;REM_##NM##_L2=not1(Ix);if(Ix){u1 J5=REM_##NM##_L3;REM_##NM##_L3=not1(J5);if(J5){u1 IG=REM_##NM##_L4;REM_##NM##_L4=not1(IG);if(IG){if(dec_hi_##NM()){xY;}}}}}}}while(0)
#define qD(NM,xY) do{u1 Jg=REM_##NM##_L0;REM_##NM##_L0=not1(Jg);if(Jg){u1 Iz=REM_##NM##_L1;REM_##NM##_L1=not1(Iz);if(Iz){u1 Ix=REM_##NM##_L2;REM_##NM##_L2=not1(Ix);if(Ix){u1 J5=REM_##NM##_L3;REM_##NM##_L3=not1(J5);if(J5){u1 IG=REM_##NM##_L4;REM_##NM##_L4=not1(IG);if(IG){u1 XK=REM_##NM##_L5;REM_##NM##_L5=not1(XK);if(XK){if(dec_hi_##NM()){xY;}}}}}}}}while(0)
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
#define _FD(K,X,Y) _d=CV_SLOT_##K.z_;
#define _FM(K,X,Y) CV_SLOT_##K.z_=1;
#define _FR(K,X,Y) zG(X,K);
#define _FB(K,X,Y) _b=CV_B0_##K;
#define _FBC(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,Lr,MI,MF,Kk,HL) ts(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,Lr,MI,MF,Kk,HL)
#define _FS(K,X,Y) CV_SLOT_##K=(X);CV_B0_##K=(Y);
#define zG(CN,S)(CN)=(qM){CV_SLOT_##S.qN,CV_SLOT_##S.sS,CV_SLOT_##S.v8,CV_SLOT_##S.rW,CV_SLOT_##S.cv5,CV_SLOT_##S.ce0,CV_SLOT_##S.ch0,CV_SLOT_##S.c9,0u}
#define xl(IZ,CN) do{u8 _gd=(IZ);u1 _d=0u;_G256(_gd,_FD,0,0)(CN)=_d;}while(0)
_AI void Du(u8 tag){_G256(tag,_FM,0,0)}
#define qq(IZ,CN) do{u8 NT=(IZ);_G256(NT,_FR,CN,0)}while(0)
#define xZ(IZ,CN) do{u8 IJ=(IZ);wC _b={0u,0u,0u};_G256(IJ,_FB,0,0)(CN)=_b;}while(0)
#define STORE_CV_SLOT_CONST(SL,S,B) do{u8 _sl=(SL);_G256(_sl,_FS,S,B)}while(0)
#define nZ(k,wv) do{u32 vt=add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),(k)),(wv));u32 DV=add32(o7(a),oN(a,b,c));h=g;g=f;f=e;e=add32(d,vt);d=c;c=b;b=a;a=add32(vt,DV);}while(0)
#define oR(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu)((w0)= add32(add32(add32(o4(pE),(w9)),oZ(w1)),(w0)))
ow u256_t compress39_reg(u256_t pO,u256_t qk,u256_t qj){u32 a=(u32)pO.w0,b=(u32)(pO.w0>>32),c=(u32)pO.w1,d=(u32)(pO.w1>>32);u32 e=(u32)pO.w2,f=(u32)(pO.w2>>32),g=(u32)pO.w3,h=(u32)(pO.w3>>32);u32 w0=(u32)qk.w0,w1=(u32)(qk.w0>>32),w2=(u32)qk.w1,w3=(u32)(qk.w1>>32);u32 w4=(u32)qk.w2,w5=(u32)(qk.w2>>32),w6=(u32)qk.w3,w7=(u32)(qk.w3>>32);u32 w8=(u32)qj.w0,w9=(u32)(qj.w0>>32),p4=(u32)qj.w1,w11=(u32)(qj.w1>>32);u32 w12=(u32)qj.w2,pS=(u32)(qj.w2>>32),pE=(u32)qj.w3,pu=(u32)(qj.w3>>32);nZ(0x428a2f98u,w0);nZ(0x71374491u,w1);nZ(0xb5c0fbcfu,w2);nZ(0xe9b5dba5u,w3);nZ(0x3956c25bu,w4);nZ(0x59f111f1u,w5);nZ(0x923f82a4u,w6);nZ(0xab1c5ed5u,w7);nZ(0xd807aa98u,w8);nZ(0x12835b01u,w9);nZ(0x243185beu,p4);nZ(0x550c7dc3u,w11);nZ(0x72be5d74u,w12);nZ(0x80deb1feu,pS);nZ(0x9bdc06a7u,pE);nZ(0xc19bf174u,pu);nZ(0xe49b69c1u,oR(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu));nZ(0xefbe4786u,oR(w1,w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0));nZ(0x0fc19dc6u,oR(w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1));nZ(0x240ca1ccu,oR(w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2));nZ(0x2de92c6fu,oR(w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2,w3));nZ(0x4a7484aau,oR(w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2,w3,w4));nZ(0x5cb0a9dcu,oR(w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2,w3,w4,w5));nZ(0x76f988dau,oR(w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2,w3,w4,w5,w6));nZ(0x983e5152u,oR(w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2,w3,w4,w5,w6,w7));nZ(0xa831c66du,oR(w9,p4,w11,w12,pS,pE,pu,w0,w1,w2,w3,w4,w5,w6,w7,w8));nZ(0xb00327c8u,oR(p4,w11,w12,pS,pE,pu,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));nZ(0xbf597fc7u,oR(w11,w12,pS,pE,pu,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,p4));nZ(0xc6e00bf3u,oR(w12,pS,pE,pu,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,p4,w11));nZ(0xd5a79147u,oR(pS,pE,pu,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12));nZ(0x06ca6351u,oR(pE,pu,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS));nZ(0x14292967u,oR(pu,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE));nZ(0x27b70a85u,oR(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu));nZ(0x2e1b2138u,oR(w1,w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0));nZ(0x4d2c6dfcu,oR(w2,w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1));nZ(0x53380d13u,oR(w3,w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2));nZ(0x650a7354u,oR(w4,w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2,w3));nZ(0x766a0abbu,oR(w5,w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2,w3,w4));nZ(0x81c2c92eu,oR(w6,w7,w8,w9,p4,w11,w12,pS,pE,pu,w0,w1,w2,w3,w4,w5));return pM(pZ(add32((u32)pO.w0,a),add32((u32)(pO.w0>>32),b)),pZ(add32((u32)pO.w1,c),add32((u32)(pO.w1>>32),d)),pZ(add32((u32)pO.w2,e),add32((u32)(pO.w2>>32),f)),pZ(add32((u32)pO.w3,g),add32((u32)(pO.w3>>32),h)));}
ow void uS(u256_t qk,u256_t qj){u32 a=(u32)pz.w0,b=(u32)(pz.w0>>32),c=(u32)pz.w1,d=(u32)(pz.w1>>32);u32 e=(u32)pz.w2,f=(u32)(pz.w2>>32),g=(u32)pz.w3,h=(u32)(pz.w3>>32);u32 m0=(u32)qk.w0,m1=(u32)(qk.w0>>32),m2=(u32)qk.w1,m3=(u32)(qk.w1>>32);u32 m4=(u32)qk.w2,m5=(u32)(qk.w2>>32),m6=(u32)qk.w3,m7=(u32)(qk.w3>>32);u32 m8=(u32)qj.w0,m9=(u32)(qj.w0>>32),Cp=(u32)qj.w1,Df=(u32)(qj.w1>>32);u32 Nf=(u32)qj.w2,Od=(u32)(qj.w2>>32),KK=(u32)qj.w3;nZ(0x428a2f98u,m0);nZ(0x71374491u,m1);nZ(0xb5c0fbcfu,m2);nZ(0xe9b5dba5u,m3);nZ(0x3956c25bu,m4);nZ(0x59f111f1u,m5);nZ(0x923f82a4u,m6);nZ(0xab1c5ed5u,m7);nZ(0xd807aa98u,m8);nZ(0x12835b01u,m9);nZ(0x243185beu,Cp);nZ(0x550c7dc3u,Df);nZ(0x72be5d74u,Nf);nZ(0x80deb1feu,Od);nZ(0x9bdc06a7u,KK);u32 H0=add32(add32(add32(h,oJ(e)),oq(e,f,g)),0xc19bf174u);u32 Wf=add32(o7(a),oN(a,b,c));nX.wA=qk;nX.sj=qj;nX.Dd=add32(d,H0);nX.Cv=add32(Wf,H0);nX.Zn=a;nX.yi=b;nX.yo=c;nX.e14=e;nX.e13=f;nX.NQ=o2(a,b);nX.Ng=o2(e,f);u32 A_=add32(add32(add32(o4(KK),m9),oZ(m1)),m0);u32 w18=add32(add32(add32(o4(A_),Df),oZ(m3)),m2);u32 AN=add32(add32(add32(o4(w18),Od),oZ(m5)),m4);nX.pE=KK;nX.A_=A_;nX.w18=w18;nX.AN=AN;nX.Tg=add32(add32(g,0xe49b69c1u),A_);nX.Qu=add32(f,0xefbe4786u);nX.Vu=add32(add32(e,0x0fc19dc6u),w18);nX.Fd=add32(0x2de92c6fu,AN);nX.CZ=add32(add32(Cp,oZ(m2)),m1);nX.Ck=add32(add32(Nf,oZ(m4)),m3);nX.Cf=add32(add32(KK,oZ(m6)),m5);nX.DJ=add32(add32(o4(AN),oZ(m7)),m6);nX.Da=add32(add32(A_,oZ(m8)),m7);nX.c24=add32(oZ(m9),m8);nX.Yb=add32(add32(w18,oZ(Cp)),m9);nX.Jb=add32(oZ(Df),Cp);nX.Oe=add32(add32(AN,oZ(Nf)),Df);nX.Kr=add32(oZ(Od),Nf);nX.H_=add32(oZ(KK),Od);nX.JQ=oZ(A_);nX.KN=oZ(w18);nX.J1=oZ(AN);}
#define V86_B0_STEP(Pv) do{u32 vt=(Pv);u32 xu=o2(a,b);u32 C3=o2(b,qv(xu,sQ));sQ=xu;u32 DV=add32(o7(a),C3);h=g;g=f;f=e;e=add32(d,vt);d=c;c=b;b=a;a=add32(vt,DV);}while(0)
ow u256_t tT(u32 pu){u32 e=add32(nX.Dd,pu);u32 a=add32(nX.Cv,pu);u32 b=nX.Zn,c=nX.yi,d=nX.yo;u32 f=nX.e14,g=nX.e13,h=0u;u32 sQ=nX.NQ;{u32 vt=add32(add32(nX.Tg,oJ(e)),o2(g,qv(e,nX.Ng)));u32 xu=o2(a,b);u32 C3=o2(b,qv(xu,sQ));sQ=xu;u32 DV=add32(o7(a),C3);h=g;g=f;f=e;e=add32(d,vt);d=c;c=b;b=a;a=add32(vt,DV);}u32 JU=add32(o4(pu),nX.CZ);V86_B0_STEP(add32(add32(add32(nX.Qu,oJ(e)),oq(e,f,g)),JU));V86_B0_STEP(add32(add32(nX.Vu,oJ(e)),oq(e,f,g)));u32 HK=add32(o4(JU),nX.Ck);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x240ca1ccu),HK));V86_B0_STEP(add32(add32(add32(h,oJ(e)),oq(e,f,g)),nX.Fd));u32 IF=add32(o4(HK),nX.Cf);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x4a7484aau),IF));u32 J9=add32(nX.DJ,pu);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x5cb0a9dcu),J9));u32 OF=add32(o4(IF),nX.Da);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x76f988dau),OF));u32 w24=add32(add32(o4(J9),JU),nX.c24);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x983e5152u),w24));u32 SK=add32(o4(OF),nX.Yb);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0xa831c66du),SK));u32 U6=add32(add32(o4(w24),HK),nX.Jb);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0xb00327c8u),U6));u32 Rw=add32(o4(SK),nX.Oe);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0xbf597fc7u),Rw));u32 Un=add32(add32(o4(U6),IF),nX.Kr);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0xc6e00bf3u),Un));u32 QG=add32(add32(o4(Rw),J9),nX.H_);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0xd5a79147u),QG));u32 HP=add32(add32(add32(o4(Un),OF),oZ(pu)),nX.pE);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x06ca6351u),HP));u32 So=add32(add32(add32(o4(QG),w24),nX.JQ),pu);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x14292967u),So));u32 Nj=add32(add32(add32(o4(HP),SK),oZ(JU)),nX.A_);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x27b70a85u),Nj));u32 w33=add32(add32(add32(o4(So),U6),nX.KN),JU);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x2e1b2138u),w33));u32 w34=add32(add32(add32(o4(Nj),Rw),oZ(HK)),nX.w18);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x4d2c6dfcu),w34));u32 Of=add32(add32(add32(o4(w33),Un),nX.J1),HK);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x53380d13u),Of));u32 ZN=add32(add32(add32(o4(w34),QG),oZ(IF)),nX.AN);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x650a7354u),ZN));u32 w37=add32(add32(add32(o4(Of),HP),oZ(J9)),IF);V86_B0_STEP(add32(add32(add32(add32(h,oJ(e)),oq(e,f,g)),0x766a0abbu),w37));u32 QX=add32(add32(add32(o4(ZN),So),oZ(OF)),J9);{u32 vt=add32(add32(add32(h,oJ(e)),oq(e,f,g)),QX);u32 xu=o2(a,b);u32 C3=o2(b,qv(xu,sQ));u32 DV=add32(o7(a),C3);h=g;g=f;f=e;e=add32(d,vt);d=c;c=b;b=a;a=add32(vt,DV);}return pM(pZ(add32(ve,a),add32((u32)(pz.w0>>32),b)),pZ(add32((u32)pz.w1,c),add32((u32)(pz.w1>>32),d)),pZ(add32(uW,e),add32((u32)(pz.w2>>32),f)),pZ(add32((u32)pz.w3,g),add32((u32)(pz.w3>>32),h)));}
_AI u64 qf(u8 a0_lo,u8 e0_lo,u64 Kx,u64 JY,u64 adc,u64 adX,u64 ab3,u64 ab4,u64 Zf,u64 k2m,u64 UU,u64 k4m,u64 VQ,u64 Wv,u64 Mj,u64 abx,u64 abm,u64 adj,u64 aeD){u64 QO=nY(ab3,om((u1)((a0_lo>>5)&1)));u64 aef=nY(ab4,om((u1)((a0_lo>>6)&1)));Mj=nY(Mj,om((u1)((e0_lo>>6)&1)));u64 p6,Up,Tk,Qk,ED,RJ,ZI;p6=nY(abx,Zf);Up=nY(adc,p6);ED=nY(Zf,oL(VQ,p6));p6=nY(abm,k2m);Tk=nY(adX,p6);RJ=nY(k2m,oL(Wv,p6));p6=nY(adj,UU);Qk=nY(QO,p6);ZI=nY(UU,oL(nY(QO,UU),p6));u64 ls0=nY(Mj,Kx);u64 x1v=nY(Up,JY);u64 ls4=nY(nY(aef,aeD),k4m);u64 x2v=nY(nY(Tk,ED),Up),c3v=oL(Tk,ED);u64 x3v=nY(nY(Qk,RJ),c3v),c4v=sM(Qk,RJ);u64 x4v=nY(nY(ls4,ZI),c4v);return oL(oL(oL(oL(xk(ls0),xk(x1v)),x2v),xk(x3v)),x4v);}
#define yL() u8 _Kb=GH(add8(add8(vK,x8(Ep,a8(a0_lo7,vG))),x8(Hj,a8(e0_lo7,v6))),a0_lo7);u64 B4=om((u1)(_Kb & 1u)),zE=om((u1)((_Kb >> 1u)& 1u)),zN=om((u1)((_Kb >> 2u)& 1u)),Gv=om((u1)((_Kb >> 3u)& 1u));u1 yj=(u1)((_Kb >> 4u)& 1u),F_=x1(yj,x1(not1((u1)((vG >> 4u)& 1u)),(u1)((v6 >> 4u)& 1u)));u64 _k4m_o=om(yj),_k4m_e=om(F_);u64 Fv=nY(Lv,om((u1)((a0_lo7 >> 2u)& 1u))),zJ=nY(adw,om((u1)((a0_lo7 >> 3u)& 1u)));u64 zT=nY(ady,om((u1)((a0_lo7 >> 4u)& 1u))),Pu=xk(zT);u64 AG=nY(Fv,B4),AQ=sM(B4,Fv);u64 JC=nY(zJ,zE),HU=nY(zT,zN),Tn=xk(HU)
#define Ab(K) qf(a0_lo##K,e0_lo##K,AG,AQ,zJ,zT,GU,SC,zE,zN,Gv,_k4m_o,JC,HU,s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K)
#define zz(K) qf(a0_lo##K,e0_lo##K,AG,AQ,zJ,Pu,GU,SC,zE,zN,Gv,_k4m_e,JC,Tn,s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K)
#define oG(K,INV) do{u8 FD=add8(K2,(INV));a0_lo##K=a8(FD,0x7fu);u1 Sb=(u1)(FD >> 7u);u8 O1=add8(a0_lo##K,Fc);e0_lo##K=a8(O1,0x7fu);u1 T_=(u1)(O1 >> 7u);u64 _a7=nY(DL,om(x1(GM,Sb)));cin##K=sM(om(a1(GM,Sb)),oL(om(o1(GM,Sb)),DL));s1e1_##K=nY(_a7,om(x1(Bf,T_)));ce##K=sM(om(a1(Bf,T_)),oL(om(o1(Bf,T_)),_a7));}while(0)
#define oy(K) do{cin##K=nY(cin##K,FR);ce##K=nY(ce##K,MA);tmp##K=nY(y3,cin##K);cin##K=nY(oL(am1,cin##K),Oc);s1e2_##K=nY(tmp##K,ce##K);ce##K=nY(oL(nY(tmp##K,MA),ce##K),OJ);tmp##K=nY(x2,cin##K);cin##K=nY(oL(Xt,cin##K),GE);s1e3_##K=nY(tmp##K,ce##K);ce##K=nY(oL(nY(tmp##K,LN),ce##K),LN);}while(0)
#define oX(K) do{u64 _g=oL(cin##K,ce##K),_x=nY(cin##K,ce##K),_q=sM(_g,oL(Im,_x));s1e4_##K=nY(_x,Im);s1e0_##K=nY(_q,Jr);tmp##K=oL(_q,Jr);s1e1_##K=nY(s1e1_##K,nY(tmp##K,IB));tmp##K=oL(tmp##K,IB);s1e2_##K=nY(s1e2_##K,nY(tmp##K,KZ));tmp##K=oL(tmp##K,KZ);ce##K=sM(QQ,tmp##K);}while(0)
#define oV(K) do{ce##K=nY(ce##K,BY);tmp##K=nY(M7,ce##K);ce##K=nY(oL(r1m,ce##K),Ea);s1e3_##K=nY(s1e3_##K,tmp##K);s1e4_##K=nY(s1e4_##K,nY(Q_,ce##K));}while(0)
#define pL(K) do{s1e0_##K=nY(s1e0_##K,I_);s1e1_##K=nY(s1e1_##K,J4);s1e2_##K=nY(s1e2_##K,KW);s1e3_##K=nY(s1e3_##K,KC);s1e4_##K=nY(s1e4_##K,Ns);S1_OUT_##K = zz(K);}while(0)
#define pK(K) do{s1e0_##K=nY(s1e0_##K,I_);s1e1_##K=nY(s1e1_##K,J4);s1e2_##K=nY(s1e2_##K,KW);s1e3_##K=nY(s1e3_##K,KC);s1e4_##K=nY(s1e4_##K,Ns);S1_OUT_##K = Ab(K);}while(0)
ow void tj(u32 cv5,u32 Me,u32 Mg,u32 MD,u32 pW,u32 oB,u32 Aa,u8 pU,u8 tt){u8 K2=(u8)(oB&0x7fu),Fc=(u8)(pW&0x7fu);u1 GM=(u1)((oB>>7)&1),Bf=(u1)((pW>>7)&1);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;u64 s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;oG(0,0x71u);oG(1,0x61u);oG(2,0x51u);oG(3,0x41u);oG(4,0x31u);oG(5,0x21u);oG(6,0x11u);oG(7,0x01u);u1 Ec=(u1)((oB>>8)&1),DA=(u1)((oB>>9)&1);u1 Cd=(u1)((pW>>8)&1),BU=(u1)((pW>>9)&1);u64 FR=om(Ec),MA=om(Cd),Oc=om(x1(Ec,DA)),OJ=om(x1(Cd,BU));u64 GE=om(DA),LN=om(BU),am1=nY(y3,FR),Xt=nY(x2,GE);oy(0);oy(1);oy(2);oy(3);oy(4);oy(5);oy(6);oy(7);u64 Im=om((u1)(pU&1)),Jr=om((u1)((pU>>1)&1));u64 IB=om((u1)((pU>>2)&1)),KZ=om((u1)((pU>>3)&1));u64 QQ=om((u1)((pU>>4)&1));oX(0);oX(1);oX(2);oX(3);oX(4);oX(5);oX(6);oX(7);u1 WY=(u1)((oB>>13)&1),wJ=(u1)((oB>>14)&1);u1 uw=(u1)((oB>>15)&1),uR=(u1)((oB>>16)&1),yn=(u1)((oB>>17)&1);u1 yc=(u1)((pW>>14)&1),Bh=(u1)((pW>>15)&1);u64 tG=om(wJ),Lv=om(WY);u64 M7=nY(vO,tG);tG=nY(oL(nY(vO,om(wJ)),tG),om(x1(wJ,uw)));u64 Q_=nY(vU,tG);tG=nY(oL(nY(vU,om(uw)),tG),om(x1(uw,uR)));u64 GU=nY(vW,tG);tG=nY(oL(nY(vW,om(uR)),tG),om(x1(uR,yn)));u64 SC=nY(tG,om((u1)((oB>>26)&1)));u64 BY=om(yc),Ea=om(x1(yc,Bh)),r1m=nY(M7,BY);oV(0);oV(1);oV(2);oV(3);oV(4);oV(5);oV(6);oV(7);u64 adw=nY(M7,om((u1)((oB>>23)&1)));u64 ady=nY(Q_,om((u1)((oB>>24)&1)));Lv=nY(Lv,om((u1)((oB>>22)&1)));GU=nY(GU,om((u1)((oB>>25)&1)));u64 I_=om((u1)(tt&1)),J4=om((u1)((tt>>1)&1));u64 KW=om((u1)((tt>>2)&1)),KC=om((u1)((tt>>3)&1));u64 Ns=om((u1)((tt>>4)&1));u8 vG=(u8)(Me&31u),Ep=(u8)(Mg&31u);u8 v6=(u8)(MD&31u),Hj=(u8)(cv5&31u),vK=(u8)(add8((u8)Aa,0x14u)&31u);yL();pL(0);pK(1);pL(2);pK(3);pL(4);pK(5);pL(6);pK(7);}
#define oT(K,OC) do{u64 uQ=ce##K,Mc=s1e1_##K,LA=s1e2_##K,Qn,Qt;u64 _g=oL(cin##K,ce##K),_x=nY(cin##K,ce##K),_q=sM(_g,oL(Im,_x));s1e4_##K=nY(_x,Im);s1e0_##K=nY(_q,Jr);tmp##K=oL(_q,Jr);s1e1_##K=nY(s1e1_##K,nY(tmp##K,IB));tmp##K=oL(tmp##K,IB);s1e2_##K=nY(s1e2_##K,nY(tmp##K,KZ));tmp##K=oL(tmp##K,KZ);ce##K=sM(QQ,tmp##K);u64 rT=xk(cin##K),_m,p6;_m=acO;p6=nY(uQ,_m);Qt=nY(rT,p6);uQ=nY(_m,oL(nY(rT,_m),p6));_m=ad1;p6=nY(uQ,_m);Qn=nY(rT,p6);uQ=nY(_m,oL(nY(rT,_m),p6));_m = adn;p6 = nY(uQ,_m);tmp##K = nY(rT,p6);uQ = nY(_m,oL(nY(rT,_m),p6));Mc = nY(Mc,tmp##K);_m = abp;p6 = nY(uQ,_m);tmp##K = nY(rT,p6);uQ = nY(_m,oL(nY(rT,_m),p6));LA = nY(LA,tmp##K);s1e0_##K=nY(s1e0_##K,oL(D9,nY(Qn,s1e0_##K)));s1e1_##K=nY(s1e1_##K,oL(D9,nY(Mc,s1e1_##K)));s1e2_##K=nY(s1e2_##K,oL(D9,nY(LA,s1e2_##K)));s1e4_##K=nY(s1e4_##K,oL(D9,nY(Qt,s1e4_##K)));ce##K=nY(ce##K,oL(D9,nY(uQ,ce##K)));rT=nY(oL(Td,cin##K),PP);cin##K=oL(PP,oL(Td,cin##K));cin##K=nY(cin##K,UF);ce##K=nY(ce##K,BY);u64 D4=nY(vO,cin##K);cin##K=nY(oL(am3,cin##K),VY);tmp##K = nY(D4,ce##K);ce##K = nY(oL(nY(D4,BY),ce##K),Ea);s1e3_##K = nY(s1e3_##K,tmp##K);u64 BN=nY(vU,cin##K);cin##K=nY(oL(am4,cin##K),W2);tmp##K = nY(BN,ce##K);ce##K = nY(oL(nY(BN,Sr),ce##K),Sr);s1e4_##K = nY(s1e4_##K,tmp##K);u64 Gu = nY(vW,cin##K);cin##K = nY(oL(am5,cin##K),VM);ce##K = nY(Ma,oL(nY(Gu,Ma),nY(ce##K,Ma)));u64 GD = cin##K;cin##K = nY(oL(adZ,cin##K),V_);ce##K = nY(Mq,oL(nY(GD,Mq),nY(ce##K,Mq)));tmp##K = cin##K;cin##K = oL(ael,xk(cin##K));ce##K = nY(Lj,oL(nY(tmp##K,Lj),nY(ce##K,Lj)));tmp##K=oL(mpg,nY(Lu,oL(nY(cin##K,Lu),nY(ce##K,Lu))));u64 _c22=oL(acq,cin##K);rT=nY(rT,nY(_c22,Q9));_c22=oL(_c22,Q9);D4=nY(D4,nY(_c22,Rv));_c22=oL(_c22,Rv);BN=nY(BN,nY(_c22,UR));_c22=oL(_c22,UR);Gu=nY(Gu,nY(_c22,SM));_c22=oL(_c22,SM);GD=nY(GD,nY(_c22,acZ));s1e0_##K=nY(s1e0_##K,nY(tmp##K,I_));tmp##K=oL(tmp##K,I_);s1e1_##K=nY(s1e1_##K,nY(tmp##K,J4));tmp##K=oL(tmp##K,J4);s1e2_##K=nY(s1e2_##K,nY(tmp##K,KW));tmp##K=oL(tmp##K,KW);s1e3_##K=nY(s1e3_##K,nY(tmp##K,KC));tmp##K=oL(tmp##K,KC);s1e4_##K=nY(s1e4_##K,nY(tmp##K,Ns));u64 Su=nY(rT,TZ),Vr=nY(D4,S6),TQ=nY(BN,_a4m_##OC);S1_OUT_##K = qf(a0_lo##K,e0_lo##K,nY(Su,B4),sM(B4,Su),Vr,TQ,Gu,GD,zE,zN,Gv,_k4m_##OC,nY(Vr,zE),nY(TQ,zN),s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K);}while(0)
ow void sY(u32 cv5,u32 Me,u32 Mg,u32 MD,u32 pW,u32 oB,u32 Aa,u1 PX,u1 MY,u8 pU,u1 UT,u1 TA,u8 lo6,u8 tt){u8 K2=(u8)(oB&0x7fu),Fc=(u8)(pW&0x7fu);u1 GM=(u1)((oB>>7)&1),Bf=(u1)((pW>>7)&1);u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;u64 s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;oG(0,0x71u);oG(1,0x61u);oG(2,0x51u);oG(3,0x41u);oG(4,0x31u);oG(5,0x21u);oG(6,0x11u);oG(7,0x01u);u1 Ec=(u1)((oB>>8)&1),DA=(u1)((oB>>9)&1);u1 Cd=(u1)((pW>>8)&1),BU=(u1)((pW>>9)&1);u64 FR=om(Ec),MA=om(Cd),Oc=om(x1(Ec,DA)),OJ=om(x1(Cd,BU));u64 GE=om(DA),LN=om(BU),am1=nY(y3,FR),Xt=nY(x2,GE);oy(0);oy(1);oy(2);oy(3);oy(4);oy(5);oy(6);oy(7);u64 D9=om(MY);u64 Im=om((u1)(pU&1)),Jr=om((u1)((pU>>1)&1));u64 IB=om((u1)((pU>>2)&1)),KZ=om((u1)((pU>>3)&1));u64 QQ=om((u1)((pU>>4)&1));u64 acO=om((u1)((pW>>10)&1)),ad1=om((u1)((pW>>11)&1));u64 adn=om((u1)((pW>>12)&1)),abp=om((u1)((pW>>13)&1));u64 PP=om((u1)((oB>>13)&1)),Td=om(PX);u1 wJ=(u1)((oB>>14)&1),uw=(u1)((oB>>15)&1),uR=(u1)((oB>>16)&1);u1 yn=(u1)((oB>>17)&1),O3=(u1)((oB>>18)&1);u1 yc=(u1)((pW>>14)&1),Bh=(u1)((pW>>15)&1);u64 UF=om(wJ),BY=om(yc);u64 am3=nY(vO,UF),VY=om(x1(wJ,uw)),Ea=om(x1(yc,Bh));u64 am4=nY(vU,om(uw)),W2=om(x1(uw,uR)),Sr=om(Bh);u64 am5=nY(vW,om(uR)),VM=om(x1(uR,yn)),Ma=om((u1)((pW>>16)&1));u64 adZ=om(yn),V_=om(x1(yn,O3)),Mq=om((u1)((pW>>17)&1));u64 ael=om(O3),Lj=om((u1)((pW>>18)&1));u64 acq=om(UT),mpg=om(TA),Lu=om((u1)(lo6&1));u64 Q9=om((u1)((oB>>22)&1)),Rv=om((u1)((oB>>23)&1));u64 UR=om((u1)((oB>>24)&1)),SM=om((u1)((oB>>25)&1));u64 acZ=om((u1)((oB>>26)&1));u64 I_=om((u1)(tt&1)),J4=om((u1)((tt>>1)&1));u64 KW=om((u1)((tt>>2)&1)),KC=om((u1)((tt>>3)&1));u64 Ns=om((u1)((tt>>4)&1));u8 vG=(u8)(Me&31u),Ep=(u8)(Mg&31u);u8 v6=(u8)(MD&31u),Hj=(u8)(cv5&31u),vK=(u8)(add8((u8)Aa,0x14u)&31u);u8 _Kb=GH(add8(add8(vK,x8(Ep,a8(a0_lo7,vG))),x8(Hj,a8(e0_lo7,v6))),a0_lo7);u64 B4=om((u1)(_Kb&1)),zE=om((u1)((_Kb>>1)&1)),zN=om((u1)((_Kb>>2)&1)),Gv=om((u1)((_Kb>>3)&1));u1 yj=(u1)((_Kb>>4)&1),F_=x1(yj,x1(not1((u1)((vG>>4)&1)),(u1)((v6>>4)&1)));u64 _k4m_o=om(yj),_k4m_e=om(F_);u64 TZ=om((u1)((a0_lo7>>2)&1)),S6=om((u1)((a0_lo7>>3)&1)),_a4m_o=om((u1)((a0_lo7>>4)&1)),_a4m_e=xk(_a4m_o);oT(0,e);oT(1,o);oT(2,e);oT(3,o);oT(4,e);oT(5,o);oT(6,e);oT(7,o);}
#ifndef uD
#define uD 
#define Ae 6u
#define Ef 2508u
#define D0 736u
#define Eq 768u
#define DX 4012u
#define aa PM
#define ab Ud
#define ac SJ
#define ad TG
#define ae Yo
#define af KR
#define ag Jz
#define ah x7
#define ai yQ
#define aj yO
#define ak xw
#define al xI
#define am D2
#define an MG
#define ao GX
#define ap MR
#define aq MT
#define ar TW
#define as MW
#define at LZ
#define au M4
#define av Mk
#define aw Ah
#define ax zX
#define ay C8
#define az akT
#define aA K3
#define aB Hc
#define aC alf
#define aD akP
#define aE ak6
#define aF LB1
#define aG D10
#define aH D11
#define aI D12
#define ti(ob)\
do{u16 t,z,h,Z,aJ,cB,d,p,e,b,aK,bC,n,H,dp,a,eW,u,c,eX,R,D,I,A,J,aL,cC,gQ,q,b8,bf,i,bg,bD,bh,y,eY,aY,cD,b9,bE,bF,eZ,E,S,bi,bG,cE,C,cF,cG,d4,gR,b_,aZ,K,e0,aM,a0,gS,dq,bj,dr,bk,bl,a1,v,r,ds,e1,ca,cH,jm,L,cb,a2,e2,o,e3,m,T,dt,cI,d5,du,iV,bH,d6,j,e4,dv,jn,gT,bI,cJ,aN,gU,gV,jo,la,bJ,cc,cd,d7,cK,cL,e5,cM,bK,lb,ce,d8,U,cN,d9,cO,gW,dw,dx,cP,d_,k,ea,cf,V,e6,jp,cg,dy,gX,eb,gY,ec,dz,e7,lc,ed,e8,iW,gZ,e9,e_,iX,cQ,fa,cR,bm,a3,g0,bn,a4,bL,fb,iY,ld,ee,fc,g1,fd,g2,iZ,jq,i0,jr,js,ch,fe,ff,g3,fg,g4,fh,x,aO,jt,i1,cS,ju,le,ef,jv,fi,eg,eh,bM,jw,g5,dA,lf,g6,bo,ei,M,lg,aP,jx,fj,i2,ci,cj,i3,bp,cT,ej,g7,dB,fk,fl,g8,fm,aQ,s,fn,fo,g9,bN,bO,jy,lh,a5,ek,li,lj,jz,dC,g_,fp,ha,jA,hb,lk,fq,N,el,w,B,em,ll,fr,hc,fs,hd,ck,jB,en,bq,jC,jD,lm,ln,ft,i4,lo,jE,lp,aR,cl,cm,lq,cn,br,he,eo,hf,lr,ls,lt,lu,fu,lv,lw,cU,l,fv,f,bs,cV,i5,aS,co,ep,O,cp,fw,lx,hg,ly,fx,i6,lz,fy,jF,hh,lA,fz,hi,g,hj,dD,a6,fA,bP,fB,a7,dE,jG,jH,lB,fC,jI,eq,cq,bQ,dF,bR,hk,hl,lC,hm,lD,fD,lE,lF,jJ,hn,fE,dG,fF,er,i7,jK,ho,hp,jL,dH,lG,lH,fG,jM,dI,jN,hq,jO,hr,lI,fH,lJ,lK,jP,lL,hs,fI,jQ,cW,lM,lN,ht,hu,lO,lP,lQ,hv,lR,lS,jR,hw,lT,lU,jS,hx,jT,lV,jU,fJ,fK,lW,lX,bS,a8,hy,W,P,bT,jV,jW,bU,aT,hz,hA,bV,hB,cX,fL,dJ,bW,X,bt,Q,bu,dK,jX,bX,cY,cZ,c0,fM,dL,fN,c1,jY,es,cr,c2,hC,i8,dM,hD,hE,hF,fO,fP,hG,jZ,fQ,lY,fR,lZ,aU,fS,a9,i9,hH,Y,cs,bv,bY,l0,fT,hI,hJ,c3,a_,F,aV,c4,et,eu,j0,j1,l1,l2,hK,j2,fU,fV,ct,ev,cu,fW,fX,ew,dN,cv,fY,c5,G,bZ,aW,dO,ba,fZ,bb,c6,cw,bw,l3,i_,l4,l5,j3,j4,l6,l7,f0,ja,ex,b0,bc,ey,ez,c7,c8,eA,hL,c9,l8,j5,l9,j6,eB,c_,l_,da,eC,hM,dP,eD,jb,dQ,dR,dS,eE,f1,hN,f2,j7,j8,eF,eG,ma,eH,hO,dT,f3,mb,f4,hP,dU,f5,f6,eI,hQ,f7,j9,f8,j_,hR,hS,mc,md,ka,f9,kb,hT,me,eJ,eK,f_,dV,bx,eL,kc,ga,gb,db,jc,b1,mf,kd,mg,hU,mh,mi,ke,eM,dW,gc,by,kf,dX,hV,mj,kg,mk,hW,ml,dY,hX,mm,hY,hZ,mn,mo,mp,mq,mr,h0,ms,mt,h1,mu,jd,h2,mv,h3,kh,ki,h4,mw,kj,mx,kk,kl,h5,my,mz,h6,bz,cx,gd,dc,dd,b2,km,de,cy,ge,cz,gf,df,b3,kn,ko,bA,kp,b4,dZ,b5,dg,h7,h8,gg,h9,bB,d0,h_,ia,kq,je,ib,ic,gh,bd,gi,d1,cA,b6,d2,gj,dh,di,d3,be,gk,eN,dj,id,kr,mA,mB,ie,ig,mC,ih,gl,ii,eO,gm,eP,b7,ij,gn,go,gp,eQ,ks,kt,aX,ku,eR,ik,il,jf,mD,kv,mE,gq,gr,mF,mG,kw,jg,jh,mH,mI,mJ,mK,dk,eS,im,ji,jj,kx,mL,ky,gs,kz,eT,kA,kB,mM,gt,mN,mO,gu,mP,mQ,gv,kC,kD,mR,kE,mS,mT,kF,kG,gw,in,io,eU,jk,mU,kH,kI,kJ,ip,kK,iq,kL,kM,gx,gy,mV,gz,mW,gA,gB,dl,mX,gC,kN,mY,kO,ir,gD,mZ,is,it,m0,iu,iv,iw,dm,ix,m1,gE,dn,gF,gG,iy,m2,iz,gH,m3,m4,iA,m5,gI,m6,gJ,m7,gK,iB,gL,kP,iC,m8,iD,iE,gM,gN,m9,kQ,m_,gO,iF,na,kR,kS,nb,nc,kT,nd,ne,kU,nf,kV,kW,eV,ng,nh,ni,iG,iH,nj,iI,iJ,iK,nk,iL,nl,nm,nn,no,np,gP,nq,nr,iM,kX,kY,iN,iO,iP,iQ,iR,ns,nt,nu,jl,iS,iT,nv,nw,nx,iU,ny,kZ,nz,k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k_,nA,nB,nC,nD,nE,nF,nG,nH,nI,nJ;t=aw^ax;z=ac^aq;h=aa^ab;Z=af^aw;aJ=ab^ah;cB=aa^aA;d=ai^ao;p=ai^ap;e=an^ao;b=ad^ao;aK=ao^aA;bC=au^z;n=at^z;z=ay^av^aA;H=at^Z;dp=ap^Z;Z=ab^an^aj^aq;a=b^aK;eW=ax^bC;u=bC^n;c=af^n;eX=ax^n;n=ah^z;R=ax^z;D=cB^z;I=av^H;A=af^dp;J=aA^Z;aL=ay^aj^d;cC=p^aj^bC;gQ=ab^eW;q=ax^n;b8=aw^R;bf=av^A;i=D^A;bg=af^cC;bD=dp^b8;bh=ai^ab^I;y=ax^i;eY=p^i;aY=aa^t^J;cD=at^bg;b9=av^bh;bE=ab^cD;bF=at^an^ac^cC;cC=t^bF;eZ=ax^bF;E=~ah&~ai;S=~aw&~ax;bi=~av&~aw;bG=~ah&~R;cE=~(cB^R)&~as;R=~ah&z;C=D&~as;cF=aa&ab;cG=ai^R;d4=at^cE;gR=at^C;b_=av^bi;aZ=ah^E;K=ax^bi;e0=aa^cF;aM=ai^bG;a0=aw^cG;gS=as^d4;dq=as^gR;bj=t^b_;dr=aJ^aM;bk=ah^a0;bl=cG^z;a1=E^Z;E=z^bk;Z=R^bk;v=ap^cF^c;r=S^n;ds=S^D;D=n^bl;e1=ap^a1;ca=aA^a1;a1=K^J;J=aZ^aL;cH=S^aL;jm=ah^E;L=bG^Z;bG=av^Z;cb=bj^v;a2=K^v;e2=t^v;v=ah^r;o=t^r;e3=aM^q;m=A^ds;T=t^ds;dt=z^D;cI=ax^e1;d5=ax^J;du=S^J;S=q^L;iV=dp^L;bH=cF^bg;bg=aw^cF^at^ad^bC;bC=h^cb;d6=aw^e2;j=A^T;A=c^T;e4=R^t^e1;dv=bi^cI;jn=R^q^ca;R=t^du;gT=bD^S;bI=ab^bg;cJ=aa^bg;bg=b_^bC;aN=C^b9;C=cE^b9;gU=aa^e4;gV=aa^jn;jo=ai^bk^aY;la=h^gT;bJ=aZ^bE;cc=K^bF;bF=av^bI;cd=a2^bI;d7=av^cJ;cK=as^aN;cL=ah^aN;e5=d^aN;cM=aa^C;bK=ah^C;lb=aa^jo;ce=ab^bJ;d8=d6^bF;U=aa^cK;cN=p^cK;d9=d^cK;cO=ah^cK;gW=p^cM;dw=d^cM;dx=as^cM;cP=as^bK;d_=as^U;k=as^cN;ea=aa^d9;cf=aa^cO;V=aa^gW;e6=aa^dw;jp=e^dw;cg=ah^cP;dy=ah^d_;gX=eX^k;eb=as^ea;gY=e3^V;ec=p^cg;dz=d^cg;e7=e^eb;lc=aa^ec;ed=aa^dz;e8=e^dz;iW=as^e7;gZ=aa^e7;e9=e^ed;e_=ac^ax^e8;iX=as^gZ;cQ=e0^e_;fa=~ah&(ah^o);cR=T&~as;T=ax&~bi;bi=~af&~S;bm=~H&~d4;a3=C&~aM;C=y&~V;V=H&gS;g0=cg&~aM;cg=y&~ec;bn=~ah&v;a4=ds&~as;ds=~af&jm;bL=~H&~gR;fb=~aN&~cG;iY=i&k;k=H&dq;ld=~cK&~cG;ee=i&cN;fc=~dx&~aM;g1=~lc&~y;fd=~cM&~aM;g2=~gW&~y;gW=U&~cG;iZ=~i&(eY^U);jq=d_&~cG;i0=~i&(eY^d_);eY=af&E;jr=~cK&D;cK=~aN&D;aN=b_&~t;js=d_&D;d_=U&D;U=~af&~L;ch=~bK&~e3;bK=~cP&~e3;cP=~af&~bk;fe=cL&dt;ff=cO&dt;g3=~cf&dt;fg=~dy&dt;g4=af&a0;fh=cO&bl;cO=cL&bl;cL=~dy&bl;dy=~cf&bl;cf=at^a4;bl=at^cR;x=ai^bn;aO=ai^fa;jt=af^cP;i1=af^g4;cS=af^U;ju=af^bi;le=af^eY;ef=bm^g2;jv=bL^i0;fi=V^g1;eg=k^ee;eh=V^cg;bM=bL^iY;jw=k^iZ;g5=bm^C;dA=bi^U;lf=ah^ld;g6=as^cf;bo=as^bl;ei=x^aJ;M=aO^aJ;lg=fb^bM;aP=a3^g5;jx=g4^a0;fj=i1^a0;a0=T^z;i2=cP^bk;bk=C^eW;C=V^u;V=bm^u;bm=bL^u;bL=k^u;k=T^n;ci=T^aL;T=ds^aL;cj=eY^aL;i3=le^E;bp=fa^Z;cT=bn^Z;Z=af^i2;ej=gS^C;g7=dr^C;dB=d4^V;fk=dr^V;fl=gR^bm;g8=h^bm;fm=dq^bL;dq=h^bL;h=aN^r;aQ=x^r;s=K^k;fn=cP^g3^J;fo=g4^cL^J;g9=dy^J;bN=aZ^ci;bO=K^ci;jy=gW^T;lh=js^cj;a5=bi^ax^aL;ek=aN^cH;li=ds^jm;lj=T^lf^E;jz=cj^cK^E;E=cS^L;dC=U^L;L=r^cT;g_=J^ff^i2;fp=dr^ej;ha=dr^dB;dr=aa^fk;jA=ab^fl;hb=D^g8;lk=ab^fm;fq=jv^e2;N=aN^v;v=aO^o;el=bp^o;w=bj^h;B=ah^s;em=g6^m;ll=g8^dt;g8=dq^dt;fr=bn^cI;hc=fa^cI;fa=bn^aY;bn=jx^cO^J;cI=i1^fh^J;fs=U^((ah^dx)&~e3)^d5;dx=fj^g9;hd=jt^fe^J;ck=K^bN;jB=af^fb^T;T=af^jr^cj;fb=fc^a5;en=g0^a5;bq=af^a5;a5=aZ^ek;jC=af^li;jD=aL^d_^i3;lm=ju^S;ln=bi^S;ft=J^fg^Z;J=lg^cD;i4=fd^cE^ef^bH;cE=aa^fp;lo=q^fp;jE=q^ha;lp=D^jA;D=cG^lk;aR=cB^N;cl=cB^B;cB=as^em;cm=bo^j;lq=ah^g8;cn=cR^b9;br=a4^b9;a4=aa^fr;b9=aa^hc;he=b8^fs;eo=dC^bK^d5;hf=ch^cS^d5;lr=b8^fb;ls=S^en;lt=aM^en;en=a3^bq;a3=bj^a5;aM=((ah^cM)&~e3)^d5^E;cM=aP^bE;d5=eg^bE;lu=g0^eh^cD;g0=gT^i4;fu=gS^cE;lv=aa^jE;lw=d4^jE;d4=z^D;z=jw^bg;cU=bj^aR;l=bf^aR;fv=c^aR;f=bf^cl;bf=c^cl;bs=cT^cB;cV=as^cm;i5=bp^cm;aS=aa^cn;co=as^cn;ep=d^cn;O=as^br;cp=p^br;fw=d^br;lx=ee^jo;hg=b8^eo;ly=J^b^jB;fx=hf^en;i6=S^fd^bq;bq=aZ^a3;S=aL^jq^jC;aL=b8^aM;lz=gT^cM;fy=aZ^d5;jF=gT^lu;hh=bo^eZ;lA=q^fu;fz=c^cU;c=bj^l;hi=ab^fv;g=K^f;hj=K^bf;dD=as^i5;a6=as^aS;fA=d^aS;bP=ah^aS;fB=d^co;a7=aa^O;dE=p^O;jG=cM^b^en;jH=b8^i6;lB=aK^i4^i6;fC=bK^eh^ce;bK=ch^g5^bJ;g5=ff^fy;ch=i^fy;fy=fi^fc^cC;fc=fd^ef^cC;fd=gS^lA;jI=aP^cC^lw;aP=aa^g;eq=d^a6;cq=as^bP;bQ=as^a7;dF=d^a7;bR=ah^a7;hk=dA^jG;hl=g0^jH;lC=E^fC;hm=b^eo^fC;lD=fe^bM^ce;fD=gR^jv^e0^bJ;lE=U^bK;lF=fh^ch;jJ=cF^b^bM^bn^d7;hn=jw^ay^bI^cN;cN=aM^jp;fE=e^eq;dG=aa^cq;fF=d^bQ;er=aa^dF;i7=e^dF;jK=b^hl;ho=aL^hl;hl=bD^lC;hp=iV^hm;jL=fg^fD;dH=i^fD;lG=bD^lE;lH=aZ^jr^ch;ch=bn^jJ;fG=bM^gX;bM=cP^hn;jM=ds^hn;hn=fk^gY;dI=as^fE;jN=aa^fE;hq=e^er;jO=lB^jK;hr=dA^jK;lI=bi^ho;fH=cS^hl;lJ=dA^hp;lK=jq^aZ^fD;fD=aZ^dH;jP=cL^dH;dH=dC^lG;lL=b^T^lH;hs=b^fj^ch;fI=as^eg^ab^gX;eg=ly^jM;gX=fc^hn;jQ=as^en^e8;cW=as^hq;lM=bD^lI;lN=aK^S^lK;ht=b^ft^jL;hu=b^fo^jP;lO=i3^aK^ch;lP=fn^b^bM;lQ=ch^eg;hv=he^e9;lR=lr^e9;e9=b8^jQ;lS=jF^e_;jR=aa^cW;hw=dC^lM;lT=cj^b^fD;cj=jI^lz^dH;lU=g9^lQ;g9=e^e9;jS=fy^cQ;hx=i4^hw;jT=lL^lT;lV=la^fd^lS;jU=b^fb^jS;fJ=dA^jU;fK=fs^b^fJ;lW=cS^fK;lX=bD^lW;bD=cQ^fu^fK;cQ=af&~el;bS=~H&~bl;a8=H&bo;hy=~co&~aO;W=~ah&a0;P=(K^cl)&~as;K=af&~L;bT=~H&~cf;jV=br&~x;jW=~m&cp;bU=H&g6;H=O&~x;O=~m&dE;aT=~ah&~B;B=~cl&~as;cl=a6&~aO;hz=~(p^a6)&~j;a6=~(p^aS)&~j;hA=~a7&~x;a7=(aa^dE)&m;dE=~bQ&~x;x=(aa^cp)&m;cp=~ah&N;bV=aR&~as;aR=~ah&~(bj^N);N=~cU&~as;cU=af&bp;hB=(as^dG)&v;cX=dG&v;dG=af&cT;fL=~(ah^br)&aQ;br=~(aa^bR)&aQ;dJ=~cq&v;cq=~bP&v;bP=bR&aQ;bR=(ah^bQ)&aQ;bQ=at^P;aQ=at^bV;v=at^N;bW=at^B;X=ai^W;bt=ai^cp;Q=ai^aR;bu=ai^aT;dK=af^dG;jX=af^K;bX=bS^a6;cY=bT^x;cZ=a8^hz;c0=a8^(j&~(p^co));co=bU^a7;fM=bU^O;dL=bT^jW;fN=bS^(j&~(p^cn));c1=hy^cl;jY=af^cQ;es=cQ^cU;cr=as^bQ;c2=as^aQ;hC=as^v;i8=as^bW;dM=Q^aJ;hD=(aS&~aO)^bX;aS=cX^c0;hE=hy^c0;hy=jV^dL;hF=(~cn&~aO)^fN;cn=jY^es;aO=bT^u;bT=bS^u;bS=bU^u;bU=a8^u;fO=cf^aO;fP=ei^aO;hG=bl^bT;jZ=M^bT;fQ=g6^bS;lY=ei^bS;fR=bo^bU;lZ=M^bU;aU=X^k;fS=W^a1;a9=aT^a1;a1=K^cH;cH=cn^bp;i9=cU^bp;hH=dK^cT;Y=W^bG;cs=cp^bG;bv=aR^bG;bY=aT^bG;bG=aa^fP;l0=r^fP;fT=bl^jZ;hI=ei^fQ;hJ=M^fR;M=bt^h;c3=aJ^aU;a_=bu^s;F=B^bh;B=bV^bh;aV=P^bh;P=N^bh;N=W^bj^e1;W=aT^a0^ca;aT=aa^fS;a0=aa^a9;ca=dK^du;du=af^a1;e1=hA^a1;bj=H^a1;a1=K^L;bh=af^hH;c4=k^Y;et=h^cs;eu=s^bY;j0=hE^cD;j1=r^bG;l1=aa^fT;l2=o^fT;hK=aa^hI;j2=o^hJ;fU=cZ^d6;d6=cQ^el;fV=aJ^M;ct=Q^w;ev=bv^w;cu=aJ^a_;aJ=hH^em;fW=fM^A;fX=t^fN^A;t=aa^F;ew=d^F;dN=p^F;cv=aa^B;fY=d^B;c5=p^B;G=as^aV;bZ=aa^aV;aW=p^aV;dO=d^aV;ba=as^P;fZ=d^P;bb=p^P;c6=cp^dv;cw=aR^dv;aR=O^br^fr;dv=jW^fL^fr;fr=a8^aS^hc;a8=aa^W;hc=cp^b_^aY;cp=H^O^fa;O=af^ca;H=bR^ca;b_=fL^ca;aY=cU^R;bw=cH^R;R=dE^du;l3=jV^du;du=L^bj;i_=af^a1;l4=hF^bE;l5=hD^cR^bH;cR=bl^l1;j3=r^hK;j4=aa^j2;l6=af^d6;l7=j0^cm;f0=dL^ab^A;A=as^t;ja=e^ew;ex=d^cv;b0=p^cv;bc=aa^G;ey=d^G;ez=aa^dO;c7=e^dO;c8=aa^ba;\
eA=d^ba;hL=aa^c6;c9=aa^cw;l8=x^bR^a4;bR=a7^bP^a4;a7=hz^dJ^b9;hz=a6^cq^b9;a6=bP^O;bP=br^O;O=cT^H;b9=b^H;a4=cX^aY;cX=dJ^aY;aY=cq^bw;dJ=hB^bw;bw=fN^bJ;fN=hD^eZ;hD=hA^co^eZ;hA=cl^cZ^eZ;cl=c2^cc;x=cY^bF;j5=bX^d7;bX=co^d7;co=o^cR;d7=aa^j3;l9=g6^j3;j6=bo^j4;bo=aQ^l;eB=c2^l;c_=i8^f;l_=l5^cV;da=ah^A;eC=d^A;hM=as^ja;dP=as^ex;eD=d^bc;jb=e^ey;dQ=e^ez;dR=d^c8;dS=p^c8;eE=e^eA;f1=cT^a6;hN=bp^aY;f2=ep^dJ;j7=aS^ce;aS=dL^ce;dL=fM^br^bJ;fM=hB^bw;hB=hE^hh;hE=dE^cY^eZ;cY=dG^x;dE=K^x;br=b9^x;j8=cZ^cH^bF;cZ=x^d8;x=d8^j5;bF=cQ^j5;eF=b^bX;eG=em^bX;ma=a^i_^bX;eH=v^c;hO=cs^bo;dT=bQ^g;f3=as^c_;mb=d6^l4^cV;f4=aa^eC;hP=aa^hM;dU=aa^dP;f5=e^dP;f6=e^eD;eI=as^dR;hQ=e^dR;f7=as^eE;j9=b^hN;f8=e^f2;j_=cm^j7;hR=fL^aS;fL=em^dL;hS=cV^fM;mc=hF^as^hh;hF=bs^cY;hh=b^R^dE;md=bs^br;ka=i5^j8;f9=es^bF;kb=f1^eF;hT=aJ^eG;me=dK^eG;eJ=as^eH;eK=as^hO;f_=c0^aN^hi;c0=as^dT;aN=Y^dT;dV=N^aP;bx=aW^aP;eL=bY^f3;kc=bF^b^l_;ga=as^hP;gb=d^dU;db=e^dU;jc=as^f5;b1=d^eI;d=as^hQ;mf=dG^hR;kd=ca^b^aS;aS=i9^hS;ca=l2^mc;mg=b^ka;hU=j9^f9;mh=dD^f9;mi=aJ^kb;ke=ma^hT;eM=bv^eJ;dW=as^bx;gc=e^ga;by=ah^gb;kf=aa^jc;dX=ah^b1;hV=cX^fE;mj=e1^i7;kg=bw^cq^j9;bw=a4^b^j_;cq=bs^mf;mk=bs^kd;bs=mb^aS;hW=cX^mg;ml=cV^hU;dY=aa^by;hX=aY^dI;mm=kc^dI;dI=a4^jN;hY=bp^hV;hZ=bP^hq;mn=L^mj;mo=dD^kg;dD=i5^bw;mp=es^bw;mq=f2^bs;mr=f8^bs;h0=cm^hW;ms=fE^hY;mt=l3^cW;h1=b_^cW;cW=cT^hZ;mu=i7^mn;jd=b^l7^mp;h2=ca^es^bs;bs=cH^h0;mv=R^jR;h3=O^jR;kh=L^mt;ki=cT^h1;h4=hq^cW;mw=eF^mu;eF=el^jd;kj=c1^jd;mx=L^mv;L=b^dL^h4;kk=c1^eF;c1=aJ^L;aJ=j0^aK^eF;kl=jX^c1;h5=dK^c1;c1=dD^aJ;my=b^bj^kl;mz=kl^h5;h6=af&~c4;bz=~I&~bQ;cx=~aV&~X;gd=g&~aW;aW=I&cr;dc=~G&~X;dd=g&~(aP^dW);aP=af&eu;b2=~I&~bW;km=F&~bu;de=f&dN;cy=I&i8;ge=(as^F)&~bu;cz=f&(as^dN);dN=bc&~X;gf=~g&~dW;dW=bZ&~X;X=~g&~bx;bx=~A&~bu;df=(p^A)&~f;A=~t&~bu;bu=(p^t)&~f;p=af&et;b3=I&~aQ;kn=B&~bt;ko=~l&c5;bA=~I&c2;kp=gb&~bt;gb=~l&(as^c5);c5=af&~ev;b4=I&~v;dZ=~P&~Q;P=~c&~bb;b5=~I&hC;I=~ba&~Q;dg=~c&~(aa^dS);h7=~(as^cv)&~bt;h8=(as^b0)&l;gg=~cv&~bt;cv=b0&l;b0=c8&~Q;c8=~dS&c;dS=b1&~Q;b1=~(aa^bb)&c;bb=af&Y;Q=(ah^aV)&aU;aV=(ah^G)&aU;G=af&bY;bt=~(ah^F)&~a_;F=~(aa^da)&~a_;h9=~(ah^bc)&aU;bc=~(ah^bZ)&aU;bZ=da&~a_;da=(ah^t)&~a_;t=af&~cs;a_=~(ah^B)&M;B=~by&M;by=af&~bv;aU=(aa^dX)&~ct;bB=(ah^ba)&~ct;ba=dY&M;d0=(as^dY)&M;dY=~(as^dX)&~ct;M=~dX&~ct;dX=af^h6;ct=af^bb;h_=af^by;ia=af^p;kq=af^c5;je=af^aP;ib=af^t;ic=af^G;gh=b4^b1;bd=bz^X;gi=aW^dd;d1=bA^h8;cA=bA^gb;b6=b2^bu;d2=aW^gf;gj=b5^dg;dh=cy^cz;di=b4^P;d3=b2^de;be=cy^df;gk=b3^ko;eN=bz^gd;dj=b3^cv;id=b5^c8;kr=aP^G;mA=c5^by;mB=kp^cA;ie=I^gj;ig=dZ^di;mC=kn^gk;ih=gg^dj;gl=aW^u;aW=b5^u;b5=bA^u;bA=cy^u;cy=b3^u;b3=bz^u;bz=b2^u;b2=b4^u;b4=dM^aW;u=hC^aW;ii=c2^b5;eO=i8^bA;gm=bQ^b3;eP=bW^bz;bW=dM^b2;dM=v^b2;b7=h6^ci;ci=aa^b4;ij=aa^bW;gn=b6^cb;go=d2^cb;cb=gh^a2;gp=d1^a2;a2=bb^bN;eQ=ct^bN;bN=af^b7;ks=dc^b7;kt=dN^b7;b7=aP^bO;aX=je^bO;bO=ia^ek;ek=ct^Y;ku=bb^Y;eR=t^cs;ik=h_^bv;il=by^bv;jf=G^bY;mD=ig^cD;kv=mB^cD;mE=d3^cD;gq=bd^bC;gr=be^bC;bC=b4^w;mF=ci^w;mG=bW^w;kw=ij^w;jg=gl^c3;jh=b3^c3;mH=dc^dd^aT;mI=X^dW^fS;mJ=dN^gf^fS;dN=km^de^a0;fS=A^bu^a9;mK=bx^df^a9;a9=G^ck;dk=ic^ck;ck=h9^a2;eS=aV^a2;a2=bc^eQ;im=Q^eQ;eQ=dW^bN;dW=cx^bN;bN=ge^b7;ji=bx^b7;b7=A^aX;A=km^aX;aX=ib^a5;bx=t^a5;a5=af^bO;jj=kn^bO;kx=gg^bO;bO=dX^c4;gg=kt^c4;mL=ks^c4;ky=ia^et;gs=af^eR;kz=aP^eu;eT=af^jf;kA=mC^bE;kB=ie^bE;mM=dc^gi^cD;dc=aZ^mE;aZ=ih^bV^bH;bV=b6^bI;b6=gh^bI;bH=d2^bI;d2=bd^cJ;bd=dj^cJ;dj=be^cJ;be=id^cJ;cJ=b5^fV;bI=cy^fV;gt=kq^ev;mN=v^mG;mO=v^kw;gu=k^jg;mP=cr^jg;mQ=aa^jg;gv=k^jh;kC=aa^jh;kD=bA^cu;mR=bz^cu;kE=eP^cu;mS=eO^cu;cu=aV^dd^N;dd=gd^Q^N;N=de^bt^a8;de=cz^F^a8;a8=df^bZ^W;df=da^bu^W;bu=gd^cx^aT;gd=cz^ge^a0;cz=F^a9;F=bZ^a9;a9=da^dk;bZ=bt^dk;dk=Y^ck;a0=b^ck;aT=Y^eS;W=b^a2;mT=c4^dW;kF=eu^bN;kG=eu^ji;gw=d0^aX;in=a_^aX;aX=by^a3;io=ik^a3;a3=B^bx;eU=ba^bx;bx=kp^a5;jk=h7^a5;a5=et^jj;mU=et^kx;kH=af^bO;kI=af^ky;kJ=af^kz;ip=eN^bJ;kK=ge^dh^bE;ge=eN^cx^bE;cx=bt^dc;bt=ih^cc;ih=ie^cc;ie=dS^gh^cc;gh=h7^d1^cc;d1=G^bV;h7=aP^bV;bE=c5^b6;iq=by^b6;b6=ek^bH;kL=b^bH;kM=h6^d2;gx=t^bd;gy=cd^bd;mV=p^bd;gz=eT^dj;mW=b^dj;gA=cd^be;gB=ik^be;dl=a^be;be=gj^fv;fv=h^cJ;mX=c2^cJ;gC=h^bI;kN=aa^bI;mY=aQ^bI;kO=af^gt;ir=cr^gu;cr=c3^mP;c3=bQ^gv;gD=eN^bf;eN=aa^kD;mZ=aa^mR;is=s^kE;it=s^mS;m0=A^ja;iu=im^c7;iv=ko^a_^c6;iw=B^gb^c6;c6=b1^M^c9;b1=P^aU^cw;P=dg^bB^cw;dg=bY^cz;cw=bY^F;dm=b^a9;ix=ja^bZ;m1=d2^W;d2=c7^mT;c7=b^gw;gE=c5^bq;dn=gt^bq;bq=dY^aX;gF=bB^aX;aX=M^io;gG=aU^io;io=cs^eU;iy=b^eU;m2=et^jk;iz=di^ce;gH=Q^ip;Q=a_^gk^bJ;a_=bB^gj^bJ;gj=b^jj^kA;bB=kF^kK;bJ=G^cx;m3=ig^v^cc;ig=bC^ih;m4=b0^id^cc;id=dk^kL;cc=b^eQ^kM;iA=aK^dl;m5=gt^dl;dl=gk^fz;gk=mF^c;gI=gp^eB;m6=kv^eB;gJ=di^hi;di=aa^fv;hi=aa^mX;m7=aQ^kN;gK=fV^mY;fV=aa^ir;iB=dj^c_;dj=kK^c_;gL=dh^hj;dh=gi^ab^bf;bf=s^mZ;kP=eu^m0;iC=a2^dQ;m8=eQ^dQ;dQ=Y^iu;iD=ba^h8^hL;ba=d0^cv^hL;d0=dY^c8^c9;dY=mW^cw;c8=bV^dm;bV=bY^ix;c9=bb^m1;cv=bd^c7;bd=gx^c7;c7=I^gE;I=b0^gE;gE=dS^dn;dS=dZ^dn;dn=bv^bq;dZ=bv^gF;b0=cA^B^ce;B=aU^iz;aU=gi^aV^ce;gi=bb^gH;aV=bc^W^ip;ip=t^Q;ce=aK^bB;hL=b^b7^h7;h8=bO^aK^kL;iE=gB^m5;gM=cA^ab^fz;cA=cb^eH;fz=gx^hO;gN=cd^gI;m9=h^di;kQ=je^iB;m_=b^F^iB;iB=b^bN^dj;gO=d3^ab^hj;d3=eU^f5;hj=jk^f5;f5=gg^f6;iF=Y^iC;Y=gG^f7;na=bB^kJ^dg;bB=G^c8;kR=da^dc^dm;dm=W^c9;W=dT^c9;dc=ev^c7;da=eE^c7;kS=ev^I;nb=f7^dS;f7=iA^dn;nc=gs^b0;kT=eH^B;nd=b^aT^aU;ne=hO^ip;kU=b6^h8;nf=a_^eJ;kV=mV^gj^fz;kW=ia^gN;eV=ib^gN;ng=iy^gN;gN=b^bx^m6;nh=bH^c0;bH=aU^c0;ni=aV^aN;iG=X^bc^dV;bc=gf^h9^dV;h9=d1^eL;gf=bJ^eL;dV=kr^kQ;X=kr^iB;iH=a9^ga;nj=b7^ga;ga=bx^db;iI=a3^db;iJ=gw^jc;iK=aX^d;nk=gE^d;d=bv^Y;iL=eT^na;nl=f3^bB;nm=eL^kR;eL=kM^dm;nn=aN^dm;no=iA^kS;iA=ev^nb;np=eK^nc;gP=b^gG^kT;nq=gB^eM;nr=f7^eM;iM=cd^il^cA;cd=eK^eV;kX=eK^ng;eK=kW^gN;kY=dX^nh;iN=dV^X;iO=bY^iH;bY=et^ga;iP=in^kf;iQ=cs^iJ;iR=bv^iK;bv=ev^nk;ns=c_^iL;nt=aK^kB^dc;nu=iE^gP;jl=gP^iM;iS=cd^eK;iT=eL^kY;nv=eS^b^bH;nw=ce^iN;nx=db^bY;db=cs^iP;iU=iE^nt;iE=nu^jl;ny=gz^nw;kZ=aK^kv^nx;nz=eM^iU;eM=iz^M^jl;iz=iS^kZ;M=aK^gE^iE;aK=eH^eM;k0=((fX^cV)&bT)^au;k1=(~(cm^f_)&bU)^au;k2=(~(gD^dT)&b3)^~au;k3=((dh^c0)&gl)^~au;k4=(~gD&~gm)^au;gD=(~dh&cr)^au;dh=(~(dp^bk^dB)&V)^~au;dp=((eh^eX^ec)&C)^~au;eh=(~(cB^f0)&aO)^au;ec=((em^fW)&bS)^au;eX=((f3^gO)&bz)^~au;k5=(~(c_^gL)&bA)^~au;k6=(gO&~eP)^au;gO=(gL&eO)^au;gL=(fG&bm)^~au;k7=(~fI&bL)^~au;k8=(~fU&fR)^au;k9=(~x&~hG)^au;k_=(go&cr)^~au;cr=(gq&~gm)^~au;gm=((go^c0)&gl)^au;go=(~(gq^dT)&b3)^au;gq=((fi^e2)&ej)^~au;fi=((ef^bg)&~dB)^~au;ef=((d8^bX)&fQ)^au;bX=(cZ&~fO)^au;bg=(~gr&eO)^~au;eO=(~gn&~eP)^~au;eP=(~(gr^c_)&bA)^au;gr=((gn^f3)&bz)^au;gn=(~z&fm)^~au;bz=(~fq&~fl)^~au;bA=((i^fI)&bL)^au;fI=(~(i^fG)&bm)^au;fG=((bo^dl)&cy)^~au;bm=(~(eB^gM)&b5)^~au;eB=(~dl&~gK)^au;dl=(~gM&ii)^au;gM=(fX&~hG)^~au;fX=(f_&fR)^~au;f_=(bk&~dB)^au;dB=(~(cg^gQ)&ej)^au;ej=(~(eH^gJ)&b2)^~au;cg=((be^eJ)&aW)^~au;bk=(gJ&~dM)^au;gJ=(be&u)^au;be=(f0&~fO)^~au;f0=(fW&fQ)^~au;fW=(~(i^fq)&~fl)^au;fq=(~(i^z)&fm)^au;z=(~gp&ii)^~au;gp=(~gy&~gK)^~au;gK=(gI&b5)^au;gI=(~(gy^bo)&cy)^au;gy=(~(fU^cm)&bU)^~au;fU=((cV^x)&bT)^~au;x=(~(cF^g1^eW)&C)^au;C=((g2^e0^gQ)&V)^au;V=(gA&u)^~au;u=(cb&~dM)^~au;cb=(~(gA^eJ)&aW)^au;gA=(cA&b2)^au;cA=(~(d8^eG)&bS)^~au;eG=((cB^cZ)&aO)^~au;cZ=(kg&a)^ad;aO=(fM&~cU)^~o;bS=(~fT&h2)^bp^f8;fT=(~ep&(bp^f2))^~j;f2=(dD&~a)^~ad;dD=(~j7&~cH)^~o;d8=(hJ&fr)^~(bp^dI);hJ=(fB&(bp^a4))^j;b2=(~aV&a)^ad;aW=(gH&~bb)^~k;dM=(~c3&~dd)^~iu;iu=(~dO&~im)^~g;im=(~nd&~a)^~ad;g2=(~aU&~ek)^~k;e0=(ir&~cu)^aT^jb;ir=(ey&~aT)^g;aT=(ni&a)^~ad;gQ=(~(gH^dT)&ku)^~k;gH=(~(dd^g)&~gv)^dQ;dd=(~dO&(e^dQ))^g;dQ=(nv&~a)^ad;g1=(~bH&~ct)^~k;cF=(~(cu^g)&~gu)^eS^jb;cu=(ey&~eS)^~g;eS=(~hk&a)^~ad;eW=(bK&U)^q;bK=(ha&cj)^~(fx^jQ);ha=(e6&hf)^y;hf=(~hm&~a)^ad;hm=(~fC&E)^q;fC=(~fp&(jF^fH^lV))^eo^e8;fp=(~dz&eo)^~y;eo=(kd&a)^ad;bT=(hR&~dG)^~r;hR=((ei^fO)&dv)^~h1;h1=(fw&b_)^m;b_=(L&~a)^~ad;fO=(~dL&~hH)^~r;ei=(~hI&aR)^cW;cW=(~er&h4)^~m;h4=(kR&a)^ad;hI=(cx&~G)^s;cV=(is&~(f^N))^~ix;ix=(ew&bZ)^~f;bZ=((gz^iN)&~a)^~ad;iN=(~iL&~eT)^s;iL=(~it&~(f^de))^hM^dg;bU=(~f4&dg)^f;dg=(~nm&a)^~ad;cm=(~(cx^f3)&jf)^s;cx=(~N&(aa^bf))^bV;N=(ew&(e^bV))^f;cy=(~X&~a)^ad;X=(~ns&~ic)^s;b5=(~de&(s^kD))^cz^hM;de=(~f4&cz)^~f;cz=((bM^eg)&a)^~ad;ii=(lD&cP)^~n;fm=(~lp&(iY^fe^e4))^~(hd^gZ);fe=(~e5&~hd)^i;hd=((ht^jT)&~a)^ad;fl=(~g5&Z)^~n;fQ=((n^d4)&(ff^ee^e4))^g_^iX;ff=(d9&~g_)^~i;g_=(~ka&a)^ad;e4=(hW&~cn)^~o;hW=((o^j6)&~a7)^hV;hV=(eq&~cX)^~j;cX=(~mh&~a)^~ad;fR=(ml&i9)^~o;hG=(cR&~hz)^hX;cR=(~fA&aY)^j;aY=(iT&a)^ad;bL=((a0^iT)&~ct)^~k;iT=((aa^gu)&(g^bc))^~(ck^f6);gu=(eD&ck)^~g;ck=(nn&~a)^~ad;c_=(W&ku)^~k;e2=((aa^gv)&(g^iG))^~iF;gv=(~ez&~(e^iF))^g;iF=(b6&a)^~ad;b6=(~id&~ek)^~k;b3=(~fV&~bc)^~(dk^f6);bc=(eD&dk)^g;dk=(dm&~a)^ad;dm=(c9&~bb)^~k;c9=((aa^c3)&~iG)^iC;iG=(~ez&a2)^~g;a2=(~fJ&a)^~ad;iC=(fK&~cS)^q;fK=(~fu&~bD)^b8^hv;fu=(~ed&fs)^y;fs=(~(iV^hr)&~a)^ad;c3=(hw&dC)^q;hw=(~dr&~(dr^fc^hx))^cN;bb=(dw&~aM)^~y;aM=(~me&a)^ad;f6=(mi&~dK)^~r;gl=(~(aa^lY)&~bR)^~(a6^i7);nA=(~dF&~a6)^m;a6=(~hF&~a)^~ad;\
nB=((bh^md)&bh)^~r;nC=(~bG&~l8)^~h3;nD=(fF&O)^~m;O=(~dV&a)^ad;dV=((ic^m_)&~ic)^s;nE=(~(s^eN)&(f^a8))^~(F^hP);nF=(~eC&~F)^~f;F=(~h9&~a)^~ad;nG=(nl&jf)^s;nH=(~bf&(f^df))^~iO;bf=(gc&~(e^iO))^f;iO=(~gz&a)^~ad;gz=(~dY&~eT)^s;eT=((aa^it)&~a8)^~(cw^hP);it=(~eC&~cw)^f;cw=(~d1&~a)^ad;d1=(bB&~G)^s;bB=(~(aa^is)&~df)^iH;iH=(gc&~a9)^~f;a9=(bM&a)^~ad;bM=(lP&~jt)^~n;is=((n^lq)&~(iZ^g3^gU))^fn^iW;g3=(ea&~fn)^i;fn=(ht&~a)^ad;ht=(jL&i2)^~n;df=(hb&~(i0^fg^gU))^ft^e7;fg=(~eb&ft)^~i;ft=(~(hu^jT)&a)^ad;gU=(lF&~g4)^n;G=((ee^fh^gV)&~D)^~(cI^iX);D=(~d9&~cI)^~i;cI=(~hs&~a)^~ad;fh=(~jJ&~fj)^n;fj=((iY^cO^gV)&(cG^jA))^bn^gZ;cO=(e5&~bn)^i;bn=(~(hO^kV)&a)^ad;gV=(Q&~t)^~h;Q=(~(aQ^gC)&iv)^iP;iP=(fY&~in)^l;in=(iS&~a)^~ad;iS=(~b0&gs)^~h;b0=((c2^fv)&iw)^cs^iI;c2=(~dU&(cs^a3))^~l;aQ=(kV&a)^~ad;ee=((eR^ne)&~eR)^~h;a8=(~(l^iv)&~gC)^db;iv=(fY&(e^db))^~l;db=(~(eV^eK)&~a)^ad;nI=((ib^np)&~ib)^~h;nJ=(~(l^iw)&~fv)^~iI;iI=(~dU&~a3)^l;a3=(~mo&a)^~ad;iw=(~hS&i9)^~o;hS=((j^h2)&~jZ)^~f8;h2=(~ep&~dJ)^j;dJ=(~bw&~a)^ad;bw=(~j_&~cn)^~o;f8=((j^fr)&~lZ)^~dI;dI=(fB&a4)^~j;a4=((iV^hk)&a)^ad;hk=(~dH&dC)^q;dH=(~fk&~(gY^cj))^~(fx^e9);cj=(~e6&~(fx^g9))^y;fx=(hp&~a)^~ad;hp=(~fH&~cS)^q;cS=(~g7&~(g7^fH^e_))^~(hg^e8);fH=(dz&hg)^~y;hg=((iq^jl)&a)^ad;g7=(B&~by)^w;e_=((v^bW)&b1)^d;v=(~fZ&(e^d))^c;d=(~iU&~a)^~ad;iU=(~a_&ik)^w;fk=(~(hC^b4)&P)^eE^dZ;gY=(eA&~dZ)^~c;dZ=(~gP&a)^~ad;gP=(kT&~il)^w;dC=(~(c^b1)&bW)^Y;Y=(~fZ&gG)^~c;gG=(nz&~a)^ad;b1=(nf&~h_)^w;bW=(~(c^P)&b4)^~(eE^gF);P=(eA&gF)^c;gF=(mk&a)^~ad;b4=(~cq&bh)^~r;bh=(~(m^dv)&fP)^ki;dv=(fw&(e^ki))^~m;fP=(h5&~a)^ad;h5=(fL&~dK)^~r;eE=(~(m^aR)&lY)^hZ;hZ=(~er&bP)^m;bP=(hu&a)^ad;hu=(jP&~i1)^n;aR=(~(ah^hb)&(i0^cL^jn))^~(fo^e7);hb=(eb&fo)^~i;fo=((hs^eg)&~a)^~ad;hs=(lU&jx)^n;cL=(~(cG^dq)&(iZ^dy^jn))^~(dx^iW);dq=(~ea&~dx)^i;dx=(eV&a)^ad;dy=((iy^eV)&~ib)^~h;eV=(di&~iD)^d3;di=(~dP&eU)^l;eU=(~fz&~a)^~ad;iy=((bo^bd)&~eR)^~h;eR=((aa^gC)&~ba)^~iQ;gC=(ex&~(e^iQ))^~l;iQ=(cd&a)^~ad;cd=(~kX&gs)^~h;gs=(~(h^hi)&~(l^iD))^~(cs^d3);d3=(~dP&~io)^~l;iD=(~gx&~a)^ad;gx=(~bd&~t)^~h;bd=((h^m7)&~(l^ba))^~iJ;iJ=(ex&gw)^l;gw=(~j8&a)^~ad;ba=(~h0&~cH)^~o;h0=(~(o^j4)&(j^a7))^hY;hY=(eq&~ms)^j;a7=(~f9&~a)^ad;f9=(hU&~cU)^~o;hU=(l1&(j^hz))^~(bp^hX);hX=(~fA&~hN)^~j;hN=((iV^fJ)&a)^ad;fJ=((E^lX)&E)^q;E=(~cE&(e3^lc^bD))^~hv;bD=(ed&he)^y;he=(hr&~a)^~ad;hr=(~(dA^ho)&U)^q;ho=((q^lv)&(gX^hx))^b8^cN;hx=(~dw&aL)^~y;aL=(~nq&a)^ad;cN=((h_^nr)&~h_)^w;dA=(~ci&~d0)^bq^hQ;U=(dR&~bq)^c;bq=(iM&~a)^~ad;iM=(aK&~il)^w;hv=(~ij&~c6)^~iK;iK=(~eI&~aX)^~c;aX=(~gB&a)^~ad;gB=(~f7&ik)^w;ij=((hC^ci)&~(c^d0))^~(hQ^dn);d0=(dR&dn)^~c;dn=(iq&~a)^ad;iq=(~eM&~by)^w;ci=(~(w^mO)&~(c^c6))^~iR;c6=(~eI&~(e^iR))^c;iR=(hT&a)^~ad;hT=(kb&~hH)^~r;cE=(hK&~(m^bR))^~(f1^i7);bR=(~dF&~f1)^~m;f1=(cY&~a)^ad;hK=(~(b9^cY)&~dG)^~r;cY=(~(cf^bG)&~(m^l8))^cT^h3;h3=(fF&~H)^m;ob(0,0)=~(((~ep&~(el^mq))^~j)|((l2&~mc)^el^mr)|((~(es^kg)&a)^ad)|((l4&cQ)^~o)|k0);ob(0,1)=~(((~j6&~hA)^fE^kj)|((eq&kj)^~j)|(((es^ka)&a)^ad)|(((es^mg^kj)&jY)^~o)|k8);ob(0,2)=~(((fw&~l3)^m)|((~(cf^l0)&(hy^cf^eZ))^~mt)|((~(kd^mz)&a)^ad)|(((hy^cD)&K)^~r)|eh);ob(0,3)=~(((l9&hD)^~mj)|((~dF&e1)^m)|(((me^mz)&a)^ad)|(((i_^em^mw)&jX)^~r)|ef);ob(0,4)=~(((~dO&mT)^g)|((~bu&jh)^~d2)|((~(kU^ni)&a)^~ad)|(((kH^ge^dT)&kH)^~k)|k4);ob(0,5)=~((((k^fV)&~mJ)^f5)|((eD&gg)^g)|((~h8&a)^~ad)|((~(gg^kL)&~bO)^~k)|gm);ob(0,6)=~(((ew&(ja^kP))^f)|((dN&mR)^kP)|((~(nm^ny)&a)^~ad)|((~(kP^bV^gf)&~kz)^s)|k6);ob(0,7)=~((((i8^eN)&mK)^~(kG^hP))|((~eC&kG)^f)|((~nw&a)^~ad)|(((kG^mW)&kJ)^s)|eP);ob(0,8)=~(((~dO&dW)^~g)|(((bQ^jh)&~(bu^g))^~(c4^d2))|(((aV^eL)&a)^ad)|((ge&h6)^~k)|k2);ob(0,9)=~(((~mQ&(mJ^mQ^g))^~(c4^f5))|((eD&~kt)^~g)|((~kY&a)^ad)|(((kt^b^kY)&dX)^~k)|k_);ob(0,10)=~(((ew&~A)^~f)|((kE&(dN^f))^~m0)|((~(kr^kR)&a)^ad)|(((km^mE)&aP)^s)|eX);ob(0,11)=~(((~eN&~(mK^f))^~(ji^hP))|((~eC&ji)^~f)|((kQ&a)^ad)|(((ji^b^kQ)&je)^s)|bg);ob(0,12)=~(((e6&~en)^y)|((jE&~jI)^~jQ)|((jG&a)^~ad)|((cM&~bi)^q)|dh);ob(0,13)=~(((~lA&fy)^b8^lR)|((~ed&~fb)^y)|((jU&a)^~ad)|((jS&ju)^q)|gq);ob(0,14)=~(((~e5&jB)^i)|(((n^lp)&~(lg^gR^cC))^~(jB^gZ))|((~ly&a)^~ad)|((J&~ds)^~n)|gL);ob(0,15)=~(((~lq&~(jw^gW^cC))^jy^iW)|((ea&jy)^i)|((~jM&a)^~ad)|(((b^jy^jM)&(jm^jC))^~n)|gn);ob(0,16)=~(((fB&eF)^j)|((~j2&hB)^jN^eF)|((aJ&~a)^~ad)|((~j0&~l6)^~o)|k1);ob(0,17)=~(((~co&~fN)^~(el^mm))|((~fA&(el^kc))^j)|((~(mh^c1)&~a)^~ad)|((l5&d6)^~o)|k9);ob(0,18)=~(((~er&du)^~m)|((d7&~(m^cp^d7))^~(du^hq))|(((ke^L)&~a)^~ad)|((~(em^my)&~i_)^~r)|ec);ob(0,19)=~(((j1&hE)^mx)|((fF&(jR^mx))^~m)|((~(hF^ke)&~a)^~ad)|(((cB^hh)&a1)^~r)|bX);ob(0,20)=~(((ey&ks)^~g)|((~mH&jg)^ks^jb)|((~(eL^nv)&~a)^ad)|((~(mM^c0)&dX)^~k)|gD);ob(0,21)=~(((~(bQ^kC)&~mI)^m8)|((~ez&~eQ)^~g)|((~kM&~a)^ad)|((cc&h6)^~k)|go);ob(0,22)=~(((~f4&~bN)^~f)|((gd&kD)^bN^hM)|((iB&~a)^ad)|((~dj&je)^s)|gO);ob(0,23)=~(((~(aa^kE)&fS)^nj)|((gc&b7)^~f)|((h7&~a)^ad)|((hL&aP)^s)|gr);ob(0,24)=~(((ey&~mL)^g)|((~mP&~(mH^g))^~(mL^jb))|((~(nd^kU)&~a)^~ad)|((~mM&~bO)^~k)|k3);ob(0,25)=~(((~kC&(mI^kC^g))^c4^m8)|((~ez&~(c4^eQ))^g)|(((kU^nn)&~a)^~ad)|(((cc^dT)&kH)^~k)|cr);ob(0,26)=~(((~f4&~kF)^f)|((~mS&(f^gd))^kF^hM)|((~ce&~a)^~ad)|((~kK&kJ)^s)|k5);ob(0,27)=~(((~mZ&~(fS^f))^~(eu^nj))|((gc&~(eu^b7))^f)|(((h9^ny)&~a)^~ad)|(((f3^hL)&~kz)^s)|eO);ob(0,28)=~(((~dz&~ls)^~y)|((~lo&~lV)^ls^e8)|(((jO^lJ)&~a)^ad)|((~lu&~lm)^q)|dp);ob(0,29)=~(((~(q^dr)&fc)^i6^jp)|((dw&i6)^~y)|((lB&~a)^ad)|((i4&~ln)^q)|fi);ob(0,30)=~(((d9&~lj)^~i)|((~d4&(lf^i^lx))^~(lj^iX))|(((lN^jT)&~a)^ad)|((~(ld^d5)&jC)^~n)|k7);ob(0,31)=~(((~(ah^ll)&~(jv^jq^cC))^~(S^e7))|((~eb&S)^~i)|((lN&~a)^ad)|((lK&li)^~n)|bz);ob(1,0)=~(((~d9&T)^~i)|((~(jr^lx)&~(dt^lk))^~(T^iX))|((lL&a)^ad)|((lH&eY)^n)|bA);ob(1,1)=~(((~ll&~(js^i0^lb))^~(lh^e7))|((eb&~lh)^~i)|((~lT&a)^ad)|(((js^fD)&le)^n)|fW);ob(1,2)=~(((~e6&g9)^y)|(((jI^hn)&~lw)^~e9)|(((jG^jO)&a)^ad)|((~lz&~ln)^q)|f_);ob(1,3)=~(((~(la^fy)&~fd)^~lR)|((ed&~lr)^y)|(((jO^jU)&a)^ad)|(((gT^jS)&~lm)^q)|x);ob(1,4)=~(((fY&~a5)^~l)|((~(kn^ko^hc)&bI)^~(a5^kf))|((~(kV^iz)&a)^~ad)|(((bo^kA^kI)&~kI)^~h)|eB);ob(1,5)=~(((hi&~(l^gh^m9))^et^hj)|((~dP&~m2)^~l)|((~(eK^kZ)&a)^~ad)|((~(io^m2^kX)&ky)^~h)|gK);ob(1,6)=~(((~fZ&~dS)^~c)|(((mN^c^m3)&mG)^nb)|((~nu&a)^~ad)|((~(eH^mD^kO)&kO)^w)|bk);ob(1,7)=~((((gk^eJ)&(m4^gk))^~(hQ^kS))|((dR&~kS)^~c)|((~m5&a)^~ad)|((no&~gt)^w)|cb);ob(1,8)=~(((fY&jj)^l)|((mY&~(mC^as^cl))^jj^kf)|((gj&a)^ad)|((kA&p)^~h)|fG);ob(1,9)=~(((~m9&~gh)^hj)|((~dP&~jk)^l)|((~kW&a)^ad)|(((b^jk^kW)&ia)^~h)|z);ob(1,10)=~(((~fZ&~(e^iA))^c)|((mN&m3)^iA)|((~(bE^jl)&a)^ad)|((mD&c5)^w)|ej);ob(1,11)=~(((~mF&m4)^hQ^I)|((dR&I)^c)|(((mA^nq)&a)^ad)|(((eJ^gt^no)&kq)^w)|V);ob(1,12)=~(((~ep&~mq)^j)|(((j^ca)&(jZ^o))^mr)|(((mo^c1)&a)^~ad)|((mb&d6)^~o)|gM);ob(1,13)=~(((j4&(hA^j^j6))^~(fE^kk))|((eq&~kk)^j)|(((j8^c1)&a)^~ad)|((~(ms^bs^kk)&~l6)^~o)|gy);ob(1,14)=~(((fw&(e^kh))^~m)|((~(jW^jV^fa)&~l0)^~kh)|((~(ke^mk)&a)^~ad)|((~(ki^cq^kh)&a1)^~r)|be);ob(1,15)=~(((~j3&~(m^hD^l9))^mn)|((~dF&~mu)^~m)|((~ma&a)^~ad)|((mw&~i_)^~r)|cA);ob(1,16)=~(((e5&jz)^i)|((~(iY^cK^jo)&(dt^jA))^jz^gZ)|((lO&~a)^~ad)|(((jz^ch)&i3)^n)|fI);ob(1,17)=~(((~g8&~(d_^iZ^lb))^~(jD^iW))|((~ea&jD)^i)|((~(eg^lO)&~a)^~ad)|(((jD^af^lQ)&~(af^i3))^n)|fq);ob(1,18)=~(((dz&~lt)^~y)|((lS&~(gS^lo))^~(lt^e8))|((~lJ&~a)^~ad)|((~jF&ju)^q)|dB);ob(1,19)=~(((lv&~gX)^jH^jp)|((~dw&~jH)^~y)|((~jK&~a)^~ad)|((~g0&~bi)^q)|C);ob(1,20)=~(((~dU&bx)^l)|((~(kp^gb^hc)&cJ)^~ga)|((gN&~a)^ad)|((m6&ia)^~h)|dl);ob(1,21)=~(((~m7&~(kN^l^bt))^~(kx^jc))|((ex&~kx)^l)|((mV&~a)^ad)|((~(aZ^bo)&p)^~h)|gI);ob(1,22)=~(((eA&~c7)^c)|(((c^ig)&bC)^~da)|((~(mA^nz)&~a)^ad)|(((kB^eJ)&kq)^w)|gJ);ob(1,23)=~(((~mO&(kw^ie^c))^~bv)|((~eI&(e^bv))^c)|((~bE&~a)^ad)|((~(eH^M)&c5)^w)|gA);ob(1,24)=~(((~dU&nx)^~l)|((~mX&(mB^cl))^~bY)|((kZ&~a)^~ad)|((~kv&ky)^~h)|bm);ob(1,25)=~(((~kN&~bt)^mU^jc)|((ex&mU)^~l)|((~(fz^iz)&~a)^~ad)|((aZ&~kI)^~h)|gp);ob(1,26)=~(((eA&dc)^~c)|((~ig&~(hC^ih))^ev^da)|((nt&~a)^~ad)|((~kB&~gt)^w)|cg);ob(1,27)=~(((~kw&ie)^~nk)|((~eI&gE)^~c)|((~iE&~a)^~ad)|((M&kO)^w)|u);ob(1,28)=~(((fB&~jd)^~j)|(((j2^j^hB)&(lZ^o))^~(jN^jd))|((mp&~a)^ad)|((~l7&jY)^~o)|fX);ob(1,29)=~(((~(bl^co)&(co^j^fN))^~mm)|((~fA&kc)^~j)|((bF&~a)^ad)|((l_&cQ)^~o)|fU);ob(1,30)=~(((~er&~bj)^m)|((~cp&~(g6^d7))^bj^hq)|((~kl&~a)^ad)|((my&jX)^~r)|f0);ob(1,31)=~((((cf^j1)&~(m^j1^hE))^mv)|((fF&R)^m)|((~dE&~a)^ad)|((~hh&K)^~r)|eG);ob(2,0)=~((fT^~ep)|bS|cZ|aO|k0);ob(2,1)=~(hW|(hV^eq)|g_|e4|k8);ob(2,2)=~((h1^fw)|hR|eo|bT|eh);ob(2,3)=~(gl|(nA^~dF)|aM|f6|ef);ob(2,4)=~((dd^~dO)|gH|aT|gQ|k4);ob(2,5)=~(b3|(bc^eD)|iF|b6|gm);ob(2,6)=~((N^ew)|cx|dg|cm|k6);ob(2,7)=~(eT|(it^~eC)|iO|gz|eP);ob(2,8)=~((iu^~dO)|dM|b2|aW|k2);ob(2,9)=~(iT|(gu^eD)|aY|bL|k_);ob(2,10)=~((ix^ew)|cV|h4|hI|eX);ob(2,11)=~(nE|(nF^~eC)|O|dV|bg);ob(2,12)=~((ha^e6)|bK|eS|eW|dh);ob(2,13)=~(fK|(fu^~ed)|a2|iC|gq);ob(2,14)=~((fe^~e5)|fm|cz|ii|gL);\
ob(2,15)=~(is|(g3^ea)|a9|bM|gn);ob(2,16)=~((hJ^fB)|d8|f2|dD|k1);ob(2,17)=~(hG|(cR^~fA)|cX|fR|k9);ob(2,18)=~((cW^~er)|ei|b_|fO|ec);ob(2,19)=~(nC|(nD^fF)|a6|nB|bX);ob(2,20)=~((cu^ey)|cF|dQ|g1|gD);ob(2,21)=~(c9|(iG^~ez)|dk|dm|go);ob(2,22)=~((de^~f4)|b5|cy|X|gO);ob(2,23)=~(bB|(iH^gc)|cw|d1|gr);ob(2,24)=~((ir^ey)|e0|im|g2|k3);ob(2,25)=~(e2|(gv^~ez)|ck|c_|cr);ob(2,26)=~((bU^~f4)|iL|bZ|iN|k5);ob(2,27)=~(nH|(bf^gc)|F|nG|eO);ob(2,28)=~((fp^~dz)|fC|hf|hm|dp);ob(2,29)=~(hw|(bb^dw)|fs|c3|fi);ob(2,30)=~((ff^d9)|fQ|hd|fl|k7);ob(2,31)=~(df|(fg^~eb)|fn|ht|bz);ob(3,0)=~((D^~d9)|G|ft|gU|bA);ob(3,1)=~(aR|(hb^eb)|bP|hu|fW);ob(3,2)=~((cj^~e6)|dH|a4|hk|f_);ob(3,3)=~(E|(bD^ed)|hN|fJ|x);ob(3,4)=~((iv^fY)|a8|aQ|ee|eB);ob(3,5)=~(gs|(d3^~dP)|iQ|cd|gK);ob(3,6)=~((Y^~fZ)|dC|dZ|gP|bk);ob(3,7)=~(ij|(d0^dR)|aX|gB|cb);ob(3,8)=~((iP^fY)|Q|bn|gV|fG);ob(3,9)=~(eV|(di^~dP)|dx|dy|z);ob(3,10)=~((v^~fZ)|e_|hg|g7|ej);ob(3,11)=~(dA|(U^dR)|aL|cN|V);ob(3,12)=~((h2^~ep)|hS|a3|iw|gM);ob(3,13)=~(h0|(hY^eq)|gw|ba|gy);ob(3,14)=~((dv^fw)|bh|gF|b4|be);ob(3,15)=~(cE|(bR^~dF)|iR|hT|cA);ob(3,16)=~((cO^e5)|fj|cI|fh|fI);ob(3,17)=~(cL|(dq^~ea)|fo|hs|fq);ob(3,18)=~((fH^dz)|cS|fx|hp|dB);ob(3,19)=~(ho|(hx^~dw)|he|hr|C);ob(3,20)=~((iI^~dU)|nJ|db|nI|dl);ob(3,21)=~(bd|(iJ^ex)|iD|gx|gI);ob(3,22)=~((P^eA)|bW|gG|b1|gJ);ob(3,23)=~(ci|(c6^~eI)|dn|iq|gA);ob(3,24)=~((c2^~dU)|b0|in|iS|bm);ob(3,25)=~(eR|(gC^ex)|eU|iy|gp);ob(3,26)=~((gY^eA)|fk|d|iU|cg);ob(3,27)=~(hv|(iK^~eI)|bq|iM|u);ob(3,28)=~((dI^fB)|f8|dJ|bw|fX);ob(3,29)=~(hU|(hX^~fA)|a7|f9|fU);ob(3,30)=~((hZ^~er)|eE|fP|h5|f0);ob(3,31)=~(cY|(h3^fF)|f1|hK|eG);ob(4,0)=~(fT|(aO^~(cU^fM))|~bS|k0|(cZ^a));ob(4,1)=~((e4^~(i5^bs))|~hW|hV|k8|(g_^a));ob(4,2)=~(h1|~hR|(bT^~mf)|eh|(eo^a));ob(4,3)=~(~gl|nA|(f6^~(dK^mi))|ef|(aM^a));ob(4,4)=~((gQ^~(gi^aN))|dd|~gH|k4|(aT^a));ob(4,5)=~(~b3|bc|(b6^id)|gm|(iF^a));ob(4,6)=~((cm^~gf)|N|~cx|k6|(dg^a));ob(4,7)=~(~eT|(gz^dY)|it|eP|(iO^a));ob(4,8)=~(iu|(aW^~gi)|~dM|k2|(b2^a));ob(4,9)=~((bL^~(a0^nh))|~iT|gu|k_|(aY^a));ob(4,10)=~(ix|~cV|(hI^~bJ)|eX|(h4^a));ob(4,11)=~(~nE|nF|(dV^~m_)|bg|(O^a));ob(4,12)=~(ha|(eW^lE)|~bK|dh|(eS^a));ob(4,13)=~((iC^~lW)|~fK|fu|gq|(a2^a));ob(4,14)=~(fe|~fm|(ii^cP^lD)|gL|(cz^a));ob(4,15)=~(~is|g3|(bM^~(jt^lP))|gn|(a9^a));ob(4,16)=~(hJ|~d8|(dD^cH^j7)|k1|(f2^~a));ob(4,17)=~(~hG|cR|(fR^i9^ml)|k9|(cX^~a));ob(4,18)=~(cW|(fO^hH^dL)|~ei|ec|(b_^~a));ob(4,19)=~((nB^md)|~nC|nD|bX|(a6^~a));ob(4,20)=~((g1^ct^bH)|cu|~cF|gD|(dQ^~a));ob(4,21)=~(~c9|(dm^~m1)|iG|go|(dk^~a));ob(4,22)=~((X^ic^ns)|de|~b5|gO|(cy^~a));ob(4,23)=~(~bB|iH|(d1^~c8)|gr|(cw^~a));ob(4,24)=~(ir|~e0|(g2^ek^aU)|k3|(im^~a));ob(4,25)=~(~e2|gv|(c_^ku^W)|cr|(ck^~a));ob(4,26)=~(bU|(iN^na)|~iL|k5|(bZ^~a));ob(4,27)=~((nG^jf^nl)|~nH|bf|eO|(F^~a));ob(4,28)=~(fp|~fC|(hm^~lC)|dp|(hf^~a));ob(4,29)=~(~hw|bb|(c3^lM)|fi|(fs^~a));ob(4,30)=~(ff|(fl^~(Z^g5))|~fQ|k7|(hd^~a));ob(4,31)=~((ht^i2^jL)|~df|fg|bz|(fn^~a));ob(5,0)=~((gU^~(g4^lF))|D|~G|bA|(ft^a));ob(5,1)=~(~aR|hb|(hu^~(i1^jP))|fW|(bP^a));ob(5,2)=~(cj|(hk^~lG)|~dH|f_|(a4^a));ob(5,3)=~((fJ^lX)|~E|bD|x|(hN^a));ob(5,4)=~((ee^~ne)|iv|~a8|eB|(aQ^a));ob(5,5)=~(~gs|d3|(cd^kX)|gK|(iQ^a));ob(5,6)=~((gP^~(il^kT))|Y|~dC|bk|(dZ^a));ob(5,7)=~(~ij|(gB^f7)|d0|cb|(aX^a));ob(5,8)=~(iP|(gV^~ip)|~Q|fG|(bn^a));ob(5,9)=~((dy^~ng)|~eV|di|z|(dx^a));ob(5,10)=~(v|~e_|(g7^~(by^B))|ej|(hg^a));ob(5,11)=~(~dA|U|(cN^~nr)|V|(aL^a));ob(5,12)=~((iw^~aS)|h2|~hS|gM|(a3^a));ob(5,13)=~(~h0|hY|(ba^bs)|gy|(gw^a));ob(5,14)=~((b4^cq)|dv|~bh|be|(gF^a));ob(5,15)=~(~cE|(hT^~kb)|bR|cA|(iR^a));ob(5,16)=~((fh^jJ)|cO|~fj|fI|(cI^~a));ob(5,17)=~(~cL|(hs^jx^lU)|dq|fq|(fo^~a));ob(5,18)=~(fH|~cS|(hp^hl)|dB|(fx^~a));ob(5,19)=~(~ho|hx|(hr^~lI)|C|(he^~a));ob(5,20)=~((nI^~np)|iI|~nJ|dl|(db^~a));ob(5,21)=~(~bd|(gx^cv)|iJ|gI|(iD^~a));ob(5,22)=~((b1^~(h_^nf))|P|~bW|gJ|(gG^~a));ob(5,23)=~(~ci|c6|(iq^by^eM)|gA|(dn^~a));ob(5,24)=~(c2|~b0|(iS^~nc)|bm|(in^~a));ob(5,25)=~(~eR|gC|(iy^~(hO^cv))|gp|(eU^~a));ob(5,26)=~(gY|(iU^~(ik^a_))|~fk|cg|(d^~a));ob(5,27)=~((iM^~(il^aK))|~hv|iK|u|(bq^~a));ob(5,28)=~((bw^cn^j_)|dI|~f8|fX|(dJ^~a));ob(5,29)=~(~hU|(f9^~(j5^j9))|hX|fU|(a7^~a));ob(5,30)=~((h5^~(dK^fL))|hZ|~eE|f0|(fP^~a));ob(5,31)=~(~cY|h3|(hK^br)|eG|(f1^~a));}while(0)
#endif
#ifndef uE
#define uE 
#define zD 6u
#define CM 2502u
#define B_ 736u
#define Er 768u
#define Dz 4006u
#define tk(ob)\
do{u16 aY,a,d3,aS,gE,r,bl,n,o,H,b,f,cf,a8,bm,cg,bn,e4,aJ,C,iL,e,ch,s,p,a9,F,c,I,Q,e5,kX,t,J,bo,R,e6,D,K,S,g,bU,a_,h,bp,bV,c5,aZ,ba,aT,iM,aK,c6,c7,e7,w,bb,bq,iN,c8,gF,c9,br,bW,c_,d4,e8,ci,da,a0,jw,k,x,bs,db,a1,T,a2,a3,bc,d5,u,cj,e9,W,U,ck,dc,bt,e_,m,A,iO,iP,dd,gG,de,i,fa,gH,bu,df,aU,bd,fb,bX,d6,be,d7,bv,fc,jx,jy,L,d8,cl,bf,gI,d9,gJ,fd,dg,bY,aL,X,d_,aM,dh,ea,cm,jz,jA,kY,gK,di,fe,eb,kZ,jB,k0,ff,ec,gL,iQ,fg,gM,gN,iR,gO,gP,aV,bw,cn,l,co,gQ,ed,gR,cp,bx,fh,gS,d,fi,iS,dj,iT,fj,iU,fk,fl,jC,jD,k1,jE,iV,jF,gT,Y,by,cq,k2,jG,iW,iX,fm,gU,jH,jI,fn,gV,gW,gX,fo,bg,ee,gY,dk,dl,dm,gZ,jJ,fp,jK,jL,g0,fq,cr,jM,g1,iY,g2,ef,jN,cs,q,M,G,k3,jO,fr,g3,bz,dn,fs,eg,aN,jP,k4,g4,jQ,iZ,jR,aO,ct,y,ft,z,eh,bZ,jS,bA,ei,g5,fu,ej,jT,k5,k6,jU,k7,fv,g6,g7,k8,g8,ek,bB,dp,jV,k9,k_,la,lb,g9,cu,dq,el,em,v,fw,dr,fx,cv,aP,aQ,lc,ds,fy,cw,dt,g_,j,bC,du,fz,ha,bD,bE,ld,jW,aR,en,cx,B,le,lf,jX,fA,fB,lg,jY,lh,hb,dv,hc,cy,dw,eo,i0,bh,li,lj,jZ,fC,hd,lk,he,ll,lm,j0,ln,cz,ep,N,hf,i1,hg,eq,b0,fD,lo,hh,hi,dx,er,lp,hj,j1,hk,lq,lr,ls,lt,es,lu,hl,dy,fE,lv,lw,lx,ly,lz,lA,i2,et,fF,fG,j2,lB,lC,dz,hm,hn,lD,lE,ho,lF,j3,lG,fH,lH,lI,lJ,lK,dA,dB,aW,eu,cA,cB,fI,b1,b2,hp,a4,cC,hq,hr,fJ,cD,fK,hs,V,aX,ev,O,P,ew,i3,i4,cE,cF,cG,b3,dC,ht,bi,b4,fL,i5,hu,fM,ex,ey,i6,hv,hw,cH,hx,lL,j4,fN,cI,j5,Z,ez,i7,b5,cJ,b6,b7,j6,bF,dD,fO,bG,i8,eA,hy,cK,fP,j7,fQ,dE,eB,i9,eC,b8,b9,b_,a5,bj,cL,cM,bH,dF,dG,j8,hz,bI,lM,hA,j9,lN,lO,hB,hC,i_,hD,bJ,ca,eD,eE,fR,lP,ja,lQ,j_,ka,dH,fS,cN,cO,fT,a6,bK,fU,fV,cP,lR,jb,lS,lT,lU,dI,hE,bL,fW,fX,lV,lW,lX,kb,hF,eF,cQ,eG,cR,cS,eH,cb,lY,kc,lZ,fY,l0,l1,hG,l2,kd,eI,hH,cT,l3,jc,l4,ke,kf,l5,hI,dJ,l6,hJ,l7,l8,hK,l9,l_,fZ,kg,dK,bk,eJ,f0,dL,f1,ma,kh,hL,hM,ki,mb,hN,jd,hO,mc,hP,hQ,f2,dM,dN,hR,bM,f3,je,hS,md,me,hT,f4,mf,mg,kj,hU,mh,mi,hV,mj,hW,hX,hY,hZ,mk,h0,h1,ml,f5,mm,h2,mn,kk,mo,f6,mp,mq,eK,eL,cU,cV,f7,cW,f8,dO,dP,bN,cX,f9,cc,eM,dQ,bO,bP,dR,cd,cY,bQ,cZ,f_,dS,h3,dT,ga,dU,h4,gb,h5,jf,gc,kl,a7,gd,ge,gf,c0,eN,eO,gg,gh,c1,h6,dV,gi,bR,mr,gj,c2,h7,jg,eP,km,eQ,dW,h8,h9,dX,h_,ia,kn,ib,ic,id,jh,ko,kp,ji,E,c3,gk,dY,gl,kq,ms,bS,bT,ce,eR,eS,jj,kr,mt,jk,jl,ks,ie,jm,ig,gm,kt,ih,mu,mv,ku,gn,jn,eT,eU,ii,jo,mw,kv,go,gp,kw,eV,ij,kx,gq,ky,mx,jp,ik,my,dZ,gr,mz,jq,kz,il,gs,gt,im,mA,in,mB,mC,eW,eX,kA,mD,kB,kC,io,kD,kE,mE,kF,gu,ip,mF,mG,jr,d0,d1,mH,mI,kG,mJ,kH,kI,gv,mK,iq,gw,ir,is,eY,eZ,e0,e1,it,mL,iu,iv,mM,mN,mO,gx,mP,mQ,js,jt,ju,kJ,kK,kL,mR,mS,mT,iw,mU,ix,c4,mV,kM,kN,mW,mX,gy,mY,mZ,kO,m0,m1,m2,m3,m4,m5,iy,m6,m7,m8,m9,kP,m_,e2,na,nb,nc,nd,ne,nf,iz,ng,iA,gz,nh,ni,nj,iB,kQ,nk,nl,iC,nm,gA,iD,iE,jv,kR,nn,iF,no,np,nq,nr,iG,ns,iH,iI,nt,d2,nu,kS,nv,e3,nw,nx,iJ,iK,gB,gC,gD,ny,kT,nz,nA,nB,kU,nC,nD,nE,nF,nG,nH,nI,nJ,nK,nL,nM,kV,nN,nO,nP,nQ,nR,nS,kW,nT,nU,nV;aY=aw^ax;a=ad^aA;d3=ac^aq;aS=aa^ab;gE=av^aA;r=at^au;bl=aa^aA;n=ai^ao;o=ai^ap;H=ap^aw;b=ad^ao;f=an^ao;cf=at^aw;a8=au^d3;bm=ah^aS;cg=ay^gE;bn=av^H;e4=af^H;aJ=a^b;C=af^cf;iL=ax^a8;e=at^af^d3;ch=aa^bm;s=ah^cg;p=ax^cg;a9=aY^cg;F=aA^ab^an^aj^aq;c=ay^aj^n;I=av^C;Q=o^aj^a8;e5=r^iL;kX=ab^iL;t=ah^p;J=bl^p;bo=e4^a9;R=ax^c;e6=ax^J;D=H^J;K=ai^ab^I;S=at^af^Q;g=H^e6;bU=av^K;a_=ab^S;h=at^an^ac^Q;Q=ax^h;bp=aw^Q;bV=~ah&~ai;c5=~aw&~ax;aZ=~av&~aw;ba=~ah&~p;p=~J&~as;J=~ah&cg;aT=e6&~as;iM=aa&ab;aK=ai^J;c6=at^p;c7=at^aT;e7=av^aZ;w=ai^ba;bb=ax^aZ;bq=ah^bV;iN=aa^iM;c8=ah^aK;gF=aw^aK;c9=as^c6;br=as^c7;bW=aY^e7;c_=aw^c8;d4=gF^cg;e8=bV^cg;ci=c8^cg;da=J^c_;a0=ap^iM^e;jw=w^ch;k=c5^s;x=c8^s;bs=ah^d4;db=w^a9;a1=bV^F;T=bb^F;F=c5^c;a2=bq^c;a3=ba^da;ba=av^da;bc=iN^cf^ad^a8;a8=bb^a0;cf=bW^a0;d5=aY^a0;a0=ah^k;u=aY^k;cj=w^t;e9=aA^a1;W=aa^T;U=c5^a2;c5=e4^a3;ck=aS^bc;dc=av^bc;bt=aw^d5;e_=aS^d5;m=bl^a0;A=ah^u;iO=J^t^a1;J=aY^U;iP=a9^c5;dd=bq^S;gG=iM^S;de=cf^ck;i=H^m;H=bl^A;fa=e8^iO;gH=d4^iO;bu=p^bU;p=aT^bU;aT=iN^a_;df=ab^dd;aU=bb^h;h=aY^i;bd=e^H;fb=aa^fa;bX=aa^bu;d6=as^bu;be=as^p;d7=ah^p;bv=aa^p;fc=aY^bd;jx=e8^fb;jy=o^bX;L=ah^bX;d8=n^bX;cl=aa^be;bf=o^be;gI=ah^be;d9=ay^ba^d7;gJ=ah^bv;fd=n^bv;dg=e_^bp;bY=ab^fc;aL=aa^jy;X=as^L;d_=aa^d8;aM=ah^cl;dh=n^cl;ea=as^bf;cm=as^d9;jz=ah^g^jx;jA=w^aL;kY=cj^aL;gK=ah^X;di=as^d_;fe=f^dh;eb=aa^dh;kZ=aa^jz;jB=as^kY;k0=o^gK;ff=aa^di;ec=f^di;gL=as^fe;iQ=aa^fe;fg=as^eb;gM=cj^jB;gN=aa^ec;iR=aa^gL;gO=as^gN;gP=aa^gO;aV=~ah&A;A=H&~as;H=ax&~aZ;aZ=~af&~db;bw=~C&~c6;cn=bu&~w;l=D&~aL;aL=C&c9;co=d6&~w;gQ=D&~gM;ed=~ah&a0;gR=m&~as;cp=~af&d4;bx=~C&~c7;fh=~p&~aK;gS=g&ea;d=C&br;fi=~be&~aK;iS=g&bf;bf=~gK&~w;gK=~k0&~D;dj=~bX&~w;bX=~jy&~D;w=cl&~aK;iT=~g&cm;fj=bv&~aK;iU=~g&d9;d9=af&bs;fk=~be&c8;be=~p&c8;p=e7&~aY;e7=bv&c8;bv=cl&c8;cl=~af&~a3;fl=~(ah^bu)&~cj;bu=~(ah^d6)&~cj;d6=~af&~c_;jC=d7&ci;jD=gI&ci;k1=~aM&ci;jE=~gJ&ci;iV=af&gF;jF=gI&x;gI=d7&x;d7=~gJ&x;gJ=~aM&x;aM=at^gR;gT=at^A;Y=ai^ed;by=ai^aV;cq=af^aZ;k2=af^iV;jG=af^cp;iW=af^d9;iX=af^cl;fm=bx^iU;gU=bw^bX;jH=bx^gS;jI=d^iS;fn=aL^gQ;gV=bw^l;gW=aL^gK;gX=d^iT;fo=as^aM;bg=as^gT;ee=bw^r;bw=aL^r;aL=bx^r;bx=d^r;d=dj^gU;gY=fh^jH;dk=co^fn;dl=cn^gV;dm=bf^gW;gZ=w^gX;jJ=k2^gF;fp=c6^ee;jK=c9^bw;jL=c7^aL;g0=aS^aL;fq=br^bx;cr=aS^bx;jM=d6^c_;g1=l^iL;l=H^s;iY=cp^d4;d4=ab^jL;g2=ci^g0;ci=aK^g0;g0=aK^cr;aK=H^c;ef=cp^w^c;w=d9^c;jN=af^jM;cs=aV^da;aV=ed^da;ed=ee^jw;da=bw^jw;q=p^k;M=Y^k;G=ah^l;k3=cr^x;cr=iW^bs;jO=af^iY;fr=cq^db;db=x^d4;g3=x^ab^fq;x=p^F;bz=bb^aK;dn=aZ^bf^R;bf=e7^w;fs=iY^fi^c;eg=fh^jG^c;fh=d6^k1^a2;aN=iV^a2;jP=gJ^jJ^a2;k4=c_^jN;c_=iX^a3;a3=k^aV;g4=fm^d5;jQ=aa^ed;iZ=t^ed;jR=aa^da;aO=by^u;ct=cs^u;y=ah^q;ft=bm^M;z=bb^G;eh=w^be^bs;bs=fj^c^jO;bZ=H^e6;H=af^fr;e6=ah^db;jS=ah^g3;bA=cl^bq^R;ei=a9^dn;g5=b^dn;fu=cn^cq^R;cn=fk^af^w;ej=p^U;jT=d7^aN;k5=gI^gF^aN;k6=jM^jD^a2;jU=a2^jE^jN;k7=af^c_;fv=dk^S;g6=gY^S;g7=gX^e_;gX=c6^jQ;k8=c9^jR;g8=t^jR;ek=p^m;p=bm^aO;bm=bW^y;m=ah^z;bB=bl^z;bl=c^bv^cr;c=bn^bZ;dp=R^dj^fr;dj=iW^gS^ab^d3^gE^g2;gE=(X&~cj)^bA;X=cj^bA;d3=af^fl^bA;bA=bW^ej;jV=af^jF^aN;aN=A^bU;A=gR^bU;gR=jC^a2^k4;a2=jI^a_;bU=dl^a_;k9=bu^fn^dd;k_=fr^fv;la=cp^g6;lb=t^k8;g9=aa^g8;cu=e^ek;dq=bW^ek;el=fo^i;em=aM^i;v=ah^bm;fw=e^bB;e=bb^c;dr=co^R^H;co=a9^dp;R=aO^gH;fx=M^gH;gH=bu^X;bu=af^(L&~cj)^X;X=aa^aN;L=o^aN;cv=n^aN;aP=o^A;aQ=ah^A;lc=fi^a2;ds=g^a2;a2=aZ^bU;fy=c9^dm^aT;c9=fl^gV^df;gV=iP^k9;fl=gZ^br^gG;br=c6^d^gG;gG=bo^k_;cw=eg^la;dt=bg^Q;g_=ab^cu;j=bn^dq;bn=bg^h;bC=aV^em;du=ab^fw;fz=a9^dr;ha=aJ^fv^dr;bD=aa^R;bE=aa^fx;ld=a9^gH;jW=a9^bu;aR=as^X;en=aa^cv;cx=aa^aP;B=as^aQ;le=fk^ds;lf=bo^a2;jX=cq^fy;fA=g5^fy;fB=c7^fm^aT;lg=iP^c9;jY=b^d3^c9;lh=H^br;hb=cq^gG;dv=b^cw;hc=dm^bp;dm=dl^bp;dl=d^bp;d=bW^j;cy=as^bn;dw=ah^aR;eo=n^aR;i0=f^en;bh=as^cx;li=jF^bq^ds;ds=H^lf;lj=bo^jX;jZ=fj^fB;fC=g^fB;hd=b^ef^fl;lk=bo^lh;bo=aJ^dp^br;he=cp^dv;ll=d6^dv;lm=jJ^g^dv;dv=g^eh^cw;cw=dk^g9^bp;dk=iZ^dm;j0=cs^cy;ln=ct^cy;cz=aa^dw;ep=aa^eo;N=o^bh;hf=fr^lj;i1=g5^iX^jX;g5=jE^bq^fB;fB=e7^fC;hg=b^w^fC;w=ha^bo;eq=hd^he;b0=hb^cw;fD=as^j0;lo=iS^jz;hh=iZ^dl^jA;hi=jH^e5^ea;ea=f^ep;dx=as^N;er=n^N;lp=b^jV^li;hj=jY^i1;j1=c5^i1;hk=bs^aJ^jZ;lq=bq^d7^fC;fC=ll^eq;lr=lm^eq;ls=gV^b0;lt=ds^lg^dk;es=u^fD;lu=ld^ec;hl=jI^aS^e5^cm;cm=aa^ea;aS=n^dx;dy=aa^er;fE=ei^aJ^hf;lv=jU^b^g5;lw=b^jT^lq;lx=a^es;ly=gE^gN;lz=k5^iR;lA=eh^iR;i2=f^aS;et=as^dy;fF=f^dy;fG=bo^fE;j2=lp^lw;lB=be^bv^dv^eq;lC=a9^ly;dz=as^i2;hm=f^et;hn=fA^fG;lD=i1^fG;lE=j1^fG;fG=d3^gP;ho=fu^gP;gP=gN^lC;lF=w^lD;j3=b^jW^lE;lG=a9^fG;fH=a9^ho;lH=b^j1^gP;lI=iP^lH;lJ=hh^br^j3;lK=b0^iN^lI;b0=af&~ct;dA=~C&~gT;dB=~aN&~by;aW=h&~L;eu=C&bg;cA=~(ah^cz)&~by;cB=h&~(as^L);L=~ah&G;G=bZ&~as;fI=af&~a3;b1=~C&~aM;b2=A&~Y;hp=~i&aP;a4=C&fo;C=(as^A)&~Y;A=~i&(as^aP);aP=~ah&~z;z=~bB&~as;bB=aR&~by;cC=~(o^aR)&~h;aR=X&~by;by=~(o^X)&~h;hq=~N&~Y;N=bh&i;bh=~dx&~Y;dx=cx&i;cx=~ah&y;y=ek&~as;Y=~ah&~bm;hr=~dq&~as;dq=af&cs;fJ=(ah^aN)&aO;aN=cz&aO;cz=af&aV;cD=~aQ&M;fK=~B&M;hs=~dw&aO;dw=~(ah^X)&aO;X=(aa^B)&M;B=(aa^aQ)&M;aQ=at^G;M=at^y;aO=at^hr;V=ai^L;aX=ai^cx;ev=at^z;O=ai^aP;P=ai^Y;ew=af^fI;i3=af^b0;i4=af^dq;cE=dA^by;cF=a4^A;cG=b1^dx;b3=eu^cB;dC=a4^N;ht=eu^cC;bi=dA^aW;b4=b1^hp;fL=fI^cz;i5=af^cz;hu=as^aQ;fM=as^M;ex=as^aO;ey=as^ev;i6=dA^r;dA=eu^r;eu=b1^r;b1=a4^r;a4=bh^cG;hv=cA^b3;hw=bB^ht;cH=dB^bi;hx=b2^b4;lL=gT^i6;j4=bg^dA;fN=fo^b1;cI=P^ch;j5=O^ch;Z=V^l;ez=L^T;T=ew^F;i7=i4^cs;b5=L^ba;cJ=aP^ba;b6=cx^ba;b7=Y^ba;ba=i5^aV;j6=cz^aV;bF=aX^q;dD=ch^Z;fO=aP^W;bG=L^W;L=bh^T;bh=b2^T;b2=af^T;T=cz^U;U=G^K;G=z^K;z=y^K;y=hr^K;hr=af^i7;K=l^b5;W=q^b6;i8=ew^a3;eA=hv^S;hy=hx^S;cK=cE^dc;fP=dC^dc;dc=ht^bt;ht=cG^bt;cG=b0^ct;bt=ch^bF;ch=eu^ft;j7=fN^ft;fQ=a3^L;dE=hq^b2;eB=C^b2;b2=fK^T;i9=X^T;eC=af^T;T=dq^J;b8=i7^J;J=n^U;b9=aa^U;b_=as^U;a5=ah^G;bj=aa^z;cL=as^z;cM=o^z;bH=aa^y;dF=n^y;dG=o^y;j8=af^i8;hz=cH^a_;bI=b4^dd;lM=fI^hy;hA=b0^cK;j9=dq^cK;lN=ba^fP;lO=b^fP;hB=dA^p;hC=i6^p;i_=j4^p;p=k^ch;hD=fo^j7;bJ=O^m;ca=cJ^m;eD=aQ^c;eE=hu^c;fR=aP^e9^bZ;aP=a3^dE;bZ=a3^eB;lP=aV^i9;ja=B^eC;lQ=cD^eC;eC=aN^T;j_=hs^T;T=dw^b8;ka=fJ^b8;b8=as^J;dH=ah^b9;fS=n^b9;cN=aa^b_;cO=aa^a5;fT=n^bj;a6=aa^cL;bK=as^bH;fU=ah^bH;fV=aa^dF;cP=f^dF;lR=b0^hz;jb=cF^C^a_;lS=cD^bI;lT=a4^Q;lU=hw^Q;dI=dC^Q;\
dC=cE^Q;cE=Y^e9^ek;Y=fP^el;fP=aa^hB;ek=h^hC;e9=u^i_;hE=cF^bd;bd=aY^F^cG;F=P^v;bL=b7^v;fW=cx^a1^bm;cx=aa^p;bm=aa^hD;a1=ev^e;fX=fO^e;lV=b5^eD;lW=by^dw^R;dw=dx^B^fx;dx=N^X^fx;X=lO^aP;N=b^ja;fx=aV^ja;by=cs^eC;lX=cs^j_;kb=cs^T;hF=f^b8;eF=n^cN;cQ=ah^cO;eG=n^a6;cR=o^a6;cS=aa^bK;eH=n^bK;cb=aa^cP;lY=el^jb;kc=i^a4^aT;a4=hw^bg^aT;hw=fJ^bi^df;lZ=fK^cF^df;cF=hx^aM^Q;hx=hv^dt;hv=hq^dI;hq=aR^dC;Q=aa^cE;fY=ex^j;l0=i5^Y;l1=b^dE^Y;hG=eA^bn;l2=bg^e9;bg=bi^fc;bi=cA^bd;cA=bB^bd;bB=af^bd;bd=aa^fW;fc=aM^cx;kd=k^bm;eI=as^a1;hH=cJ^a1;cT=aa^fX;l3=cB^aN^bD;aN=aW^fJ^bD;fJ=hs^cC^R;hs=A^fK^bE;fK=hp^cD^bE;cD=jb^aJ^bZ;hp=b^j9^kb;cC=as^hF;R=f^eF;aW=as^cQ;bD=aa^eG;cB=aa^eH;jc=as^cb;l4=f^ka^cv;ke=em^kc;kf=i3^a4;l5=el^lZ;hI=dI^dg;dI=dC^dg;dC=cH^as^dt;cH=M^d;dt=fM^d;dJ=as^fY;l6=i3^hG;hJ=ek^cy;l7=hw^cy;l8=lM^k^bC;hK=b3^bY;b3=aR^bB;aR=dB^cv^bB;bB=aa^fc;dB=k^fc;l9=aa^kd;l_=fo^kd;fZ=fR^cT;kg=bI^B^N;bI=as^R;B=aa^aW;dK=n^aW;bk=o^aW;eJ=as^bD;f0=f^bD;dL=M^eE^cR;f1=aa^jc;ma=cs^l4;kh=b^b2^l5;hL=b6^cH;hM=b7^dJ;ki=j9^j0;mb=lR^ln;hN=aa^hJ;jd=b^ka^l7;hO=b4^aY^bY;b4=eA^aJ^bi;bY=ct^b3;aY=f^aR;mc=k^bB;hP=aM^dB;aM=fO^fZ;hQ=ez^fZ;f2=bG^fZ;fZ=bC^kg;dM=ah^B;dN=n^B;n=as^dK;hR=f^dK;bM=as^bk;f3=f^eJ;je=aa^f0;hS=aJ^fQ^ke;md=as^bC^kh;me=u^hN;hT=ft^mc;ft=C^A^bV^a0^bE;A=as^dN;C=f^dN;bE=as^hR;a0=aa^f3;bV=bi^ea;f4=cD^md;mf=l6^es;mg=kf^es;es=gT^me;kj=cK^b^bY;cK=aa^bE;hU=cA^cm;mh=j_^cm;mi=hS^f4;hV=eA^mf;mj=aa^es;hW=u^es;hX=b0^kj;hY=ct^hU;hZ=L^i2;mk=b2^fF;h0=eB^fF;fF=bC^mi;bC=cm^hY;cm=i9^dz;h1=dE^dz;dz=bh^hm;ml=lQ^hm;hm=N^fF;N=b^bC;f5=a3^dz;mm=aV^ml;h2=a4^N;mn=i4^kf^N;N=lx^h2;kk=fD^mn;mo=b^lX^kk;f6=N^kk;mp=b4^f6;mq=fD^mp;fD=b^eC^mq;eK=af&~K;eL=~I&~aQ;cU=~U&~V;cV=c&~(o^U);f7=I&hu;cW=~b_&~V;f8=c&~(o^b_);dO=af&ca;dP=~I&~ev;bN=G&~O;G=e&(aa^bM);cX=I&ey;f9=B&~O;B=e&(aa^bk);cc=cN&~V;cN=~c&~(as^dL);eM=b9&~V;b9=~c&~dL;dL=~aW&~O;aW=bk&~e;bk=~cQ&~O;cQ=bM&~e;bM=af&W;O=I&~M;V=z&~aX;dQ=~d&cM;bO=~I&fM;bP=cL&~aX;dR=~d&(as^cM);cM=af&~bL;cd=I&~aO;cY=~y&~P;y=~j&~dG;bQ=~I&ex;I=~cS&~P;cZ=~j&~(as^dG);dG=~a6&~aX;f_=cR&d;dS=~bj&~aX;aX=(as^cR)&d;cR=bK&~P;h3=~(o^bK)&j;dT=bH&~P;P=~(o^bH)&j;bH=af&b5;o=(ah^U)&Z;U=(ah^b_)&Z;b_=af&cJ;ga=~a5&~bJ;a5=~dM&~bJ;dU=~(as^dH)&Z;h4=~dH&Z;dH=(aa^dM)&~bJ;dM=cO&~bJ;cO=af&~b6;bJ=~(ah^z)&bF;z=~(ah^cL)&bF;cL=af&~b7;Z=(aa^fU)&~F;gb=(ah^cS)&~F;cS=(ah^a6)&bF;a6=(ah^bj)&bF;bj=~(ah^bK)&~F;bK=~fU&~F;F=af^eK;fU=af^cL;bF=af^bM;h5=af^cO;jf=af^bH;gc=af^dO;kl=af^b_;a7=cd^P;gd=bO^dR;ge=bQ^cZ;gf=f7^f8;c0=cX^B;eN=dP^cQ;eO=bO^f_;gg=bN^G;gh=O^dQ;c1=cd^y;h6=eL^cV;dV=O^aX;gi=dP^G;bR=bQ^h3;mr=a5^dH;gj=ga^dM;c2=I^cR;h7=bM^cO;jg=O^r;O=f7^r;eP=cX^r;km=bO^r;bO=cd^r;cd=bQ^r;bQ=dP^r;eQ=eL^r;r=dT^a7;dW=bP^gd;h8=I^ge;h9=V^gh;dX=cY^c1;h_=M^jg;ia=hu^O;kn=ey^eP;ib=aO^bO;ic=ev^bQ;id=aQ^eQ;jh=bO^cI;ko=cd^cI;kp=eP^j5;ji=bQ^j5;E=F^aK;c3=eL^b9^bc;eL=dV^bc;gk=bR^bc;dY=cX^aW^bc;cX=a7^a8;bc=eO^a8;a8=eN^cf;gl=f7^cN^cf;f7=aa^jh;cf=aO^jh;kq=aa^ko;ms=aa^ji;bS=bM^x;bT=bF^x;x=gc^bz;ce=dO^bz;bz=af^E;eR=eM^E;eS=cU^E;E=bH^bq^aK;aK=bH^b5;jj=jf^b5;kr=b_^cJ;mt=cO^b6;jk=h5^b6;jl=cL^b7;ks=dW^S;ie=dX^S;jm=cW^gf^S;ig=a7^ck;a7=eN^ck;eN=eO^ck;ck=bH^c3;gm=eK^c3;kt=cO^eL;ih=bM^eL;mu=b^gk;mv=b^dY;ku=ex^kq;gn=O^dD;jn=eQ^dD;dD=cc^cN^ez;eT=bP^bS;bP=dG^bS;bS=dS^bT;eU=V^bT;bT=bk^x;V=bN^x;x=f9^ce;bN=dL^ce;ce=cc^bz;cc=cW^bz;bz=b^eR;ii=af^E;jo=U^E;mw=dU^E;E=h5^ej;ej=eK^K;kv=F^K;go=eS^K;gp=eR^K;kw=af^kr;eV=bM^W;ij=af^jl;kx=h9^a_;gq=h8^a_;ky=z^gd^dd;mx=cM^ie;jp=dP^gg^S;dP=cL^ig;S=cM^ig;ig=b_^a7;ik=dO^a7;my=b^eN;dZ=gl^de;gr=c3^de;c3=dY^de;mz=aa^ku;jq=jg^bt;kz=km^bt;il=kp^m;gs=ji^m;gt=aa^gn;im=hu^gn;mA=aa^jn;in=aQ^jn;aQ=cW^f8^bG;cW=cU^cV^bG;bG=W^bP;mB=b^bP;mC=b^bS;eW=K^ce;eX=K^cc;kA=gm^bz;mD=o^ii;kB=h4^ii;ii=b5^jo;kC=b5^mw;io=af^E;kD=a6^E;kE=bJ^E;E=jl^bA;mE=dY^kw;dY=af^eV;kF=gk^ij;gu=bA^ij;bA=f9^c0^a_;a_=bJ^gh^df;ip=h6^df;mF=Z^c1^dd;mG=gf^U^dd;jr=ga^gi^dd;d0=dV^aU;dV=h8^aU;h8=r^aU;d1=bR^aU;bR=b^dZ;mH=jj^dZ;dZ=cI^mz;cI=ge^cu;mI=q^jq;kG=aa^jq;mJ=M^jq;kH=q^kz;kI=fM^kz;gv=jh^v;mK=kq^v;iq=ko^v;gw=f7^v;ir=ey^il;is=ev^gs;eY=dO^ca;eZ=bT^ca;e0=x^ca;e1=bN^ca;it=h6^fw;h6=l^gt;mL=aa^im;iu=aa^in;iv=gl^eE;mM=jm^eE;mN=G^ga^fR;ga=my^bG;G=ih^mC;mO=a7^b^bT;a7=jp^b^V;gx=aJ^jm^eX;mP=eD^kA;mQ=b^ck^kB;js=z^io;jt=cS^io;io=b^kt^kD;ju=bj^E;kJ=gb^E;E=a^dY;kK=Z^gu;kL=bK^gu;gu=aO^r^aT;r=gb^ge^df;ge=c0^a5^df;aT=bq^ip;bq=o^ip;ip=eE^mG;mR=dW^fM^aU;dW=dX^aO^aU;dX=h9^M^aU;h9=dS^d0;dS=cR^d1;cR=dG^eO^aU;eO=eW^bR;dG=kC^bR;bR=c1^g_;c1=gh^bW^cu;gh=M^kG;M=aa^kH;cu=bt^kI;bt=cM^bL;aU=dV^iq;mS=f_^cS^fW;cS=aa^ir;f_=af^eY;mT=mv^e1;iw=c0^bb^fw;c0=gf^du;gf=aa^h6;fw=l^iu;mU=jr^a1;ix=f9^B^fX;f9=ck^lV;c4=de^iv;mV=B^a5^fR;a5=dO^mO;B=ik^a7;fR=b6^js;kM=b6^jt;kN=a_^b^kE;mW=b7^ju;mX=b7^kJ;gy=jk^E;mY=cP^kK;mZ=cb^kL;kO=cU^aT;cU=d0^dg;d0=d1^dg;d1=gd^bW^g_;gd=P^bK^Q;bK=gb^cZ^cE;gb=y^Z^cE;Z=gq^fY;y=gk^fY;gk=r^fY;cE=q^gh;cZ=q^M;P=af^bt;g_=dQ^bJ^bd;bJ=a6^aX^fW;a6=bA^aJ^e0;aX=gi^bb^du;gi=bA^eI;du=c3^eI;bb=ge^eI;fW=ig^hH;dQ=bk^cQ^cT;bk=dL^aW^cT;dL=jf^c4;cT=F^c4;c4=a1^a5;bW=gj^B;m0=mD^cC;m1=kC^R;m2=ju^jc;m3=b7^mY;m4=b7^mZ;m5=ej^eD^kO;iy=eM^bz^aT;aT=jo^b^ip;bz=K^eE^eO;m6=bj^h3^Q;bj=G^cH;h3=ks^dt;Q=eN^dt;m7=ky^dt;m8=gu^dJ;m9=mF^dJ;kP=fU^y;m_=fM^cZ;e2=bL^P;na=gq^P;nb=dR^z^bd;z=b^x^gi;dR=de^du;de=B^fW;bd=eY^c4;nc=ky^b^fR;nd=gk^b^mX;ne=b5^m0;nf=kB^bI;iz=gp^bI;bI=eT^f0;ng=js^f0;f0=kJ^f1;iA=gm^iy;gz=dL^aT;nh=kt^hL;ni=kN^hL;hL=eV^bj;nj=h5^Q;iB=bF^Q;kQ=dP^hM;nk=mx^bL^dJ;nl=Z^e2;iC=y^e2;y=ij^a^P;nm=kl^dR;gA=gc^dR;dR=hH^de;hH=cQ^dM^aM;dM=aW^dH^aM;dH=f8^U^hQ;U=cV^o^hQ;o=cN^dU^f2;dU=eZ^aJ^c4;aJ=kP^nd;cN=b5^nf;cV=eU^f3;hQ=kE^f3;f3=ck^iA;f8=mH^gz;aW=js^b^m7;aM=b^kL^kQ;cQ=kK^b^m9;iD=kF^y;iE=kQ^y;y=b^bN^gA;jv=z^gA;kR=b^jr^dR;nn=b9^h4^f2;h4=jp^a5^bd;f2=c2^aJ;iF=bS^a0;no=kD^a0;a0=b6^hQ;np=kx^G^hL;nq=hM^cQ;hM=nm^jv;nr=gj^kR;gj=na^f2;iG=V^cK;ns=kR^cK;cK=b6^no;iH=f9^gx^f8;iI=dP^nq;nt=bE^nr;d2=mu^gj;nu=cJ^ns;kS=bb^b^hM;nv=cJ^nt;e3=c2^d2;c2=bL^d2;nw=C^kS;nx=cJ^kS;iJ=f1^e3;iK=af^I^e3;I=mr^nx;gB=bL^iJ;gC=cY^iK;cY=dT^iK;iK=cJ^I;dT=cP^gC;cP=cb^cY;cb=bL^dT;gD=bL^cP;bL=((jd^hA^ki)&a)^ad;ny=(~hz&~b0)^u;hz=(hN&~dC)^~(ct^aY);hN=(~cv&~(ct^aR))^~h;kT=((cy^bg)&i6)^au;nz=(~b4&~a)^~ad;nA=(eA&hV)^u;eA=(~(aa^i_)&hx)^~bV;nB=(ep&bi)^h;kU=(~(bn^hK)&dA)^au;nC=(~iy&a)^ad;iy=(~kO&~eK)^l;nD=(in&~(c^cW))^eS^cC;in=(~J&eS)^~c;eS=(~(eD^it)&eQ)^~au;nE=(gx&~a)^~ad;nF=(jm&kv)^l;nG=(~im&~(c^aQ))^eX^hF;im=(b8&~eX)^c;eX=((eE^c0)&O)^~au;nH=((iA^iH)&a)^~ad;iA=(m5&~ej)^l;nI=(~cW&jn)^go^cC;cW=(~J&go)^c;go=(~it&~id)^au;it=((cT^gz)&~a)^ad;cC=(mM&~F)^l;nJ=(~aQ&gn)^~(cc^hF);aQ=(b8&cc)^~c;cc=(~c0&ia)^au;c0=(~(fA^hj)&a)^~ad;gn=(~bU&aZ)^~t;bU=((c6^iZ)&~dk)^ho;ho=(d_&~fu)^D;fu=(~(g1^e4^fp)&ee)^~au;e4=(~ha&~a)^ad;ha=(fv&fr)^~t;fv=(~(aa^lb)&~cw)^~(dr^ec);dk=(~di&~dr)^~D;dr=((fn^e5^gM)&bw)^~au;fn=((fL^kg)&a)^ad;gM=(~hy&~fI)^k;hy=(~dB&cF)^dz;dz=(et&~bh)^i;bh=(~(em^hO)&eu)^au;dB=(~cD&~a)^~ad;cD=(jb&i8)^k;e5=((k^l_)&~(el^bm^ft))^a3^h0;nK=(~dy&bZ)^~i;bZ=((el^hE)&b1)^au;nL=(a7&a)^ad;a7=(~jp&~dO)^~m;nM=(is&(gg^fX))^iG;fX=(A&~V)^~e;kV=((a1^aX)&bQ)^~au;nN=(a6&~a)^~ad;nO=(bA&~f_)^~m;nP=(~ir&ix)^~(e0^C);ir=(~dN&~e0)^e;e0=(~(iw^eI)&eP)^~au;eI=((B^dU)&a)^~ad;B=(~h4&eY)^~m;nQ=((gg^fO)&gs)^~(ca^iG);iG=(A&(V^ca))^e;V=(aX&~ic)^au;aX=(~z&~a)^ad;z=(gi&~gc)^~m;ca=((e^ix)&il)^~(x^C);ix=(~dN&~x)^~e;x=(iw&kn)^au;iw=(he&a)^~ad;he=(~g6&cp)^s;g6=(db&~(gY^c7^bp))^eg^iR;db=(~fg&eg)^g;eg=(hi&aL)^~au;gY=(~(hk^j2)&~a)^ad;c7=(lc&~jO)^s;cp=(~g3&(fi^e8^lo))^fs^iQ;g3=(eb&~fs)^~g;fs=(~(g^hl)&bx)^~au;fi=(~h2&a)^ad;h2=(~a4&~i3)^u;a4=(~hB&~lU)^~hY;hY=(eo&bC)^~h;bC=(~dc&j4)^au;hB=((ki^f6)&~a)^~ad;e8=(~(cy^hX)&~cG)^u;il=(~hC&~hq)^i0^b3;hC=(~en&b3)^h;b3=(~dI&~lL)^au;C=(cT&a)^ad;cT=(~(F^bz)&~F)^l;gg=(~gt&(gt^c^dD))^ce^R;gt=(eF&~ce)^~c;ce=(gl&ia)^~au;gl=(~iH&~a)^~ad;iH=(~mP&~ej)^l;ia=(~mA&(gr^eM^dg))^~iz;dg=(~fS&~gp)^c;gp=(gr&~id)^~au;id=((gx^gz)&a)^~ad;gz=(~eO&kv)^l;gx=(mL&~dD)^~(eW^R);dD=(eF&eW)^c;eW=(iv&O)^au;iv=(gm&~a)^ad;gm=(~kA&~eK)^l;O=(~iu&~(b9^eM^ez))^~(K^iz);iz=(~fS&~eR)^~c;eR=(~(gr^eD)&eQ)^au;gr=(~fA&a)^~ad;fA=(~fy&~cq)^~t;fy=(~g8&hc)^~(dn^gN);g8=(~ff&~dn)^D;dn=((gW^d5)&jK)^~au;gW=(~bo&~a)^ad;bo=(~br&H)^~t;br=(~(t^jQ)&dl)^~(dp^gO);dl=(d8&dp)^~D;dp=((gU^e_)&~fp)^~au;gU=(~(ew^Y)&a)^ad;Y=(~(ew^l1)&~ew)^k;e_=(hD&hv)^h1;hD=(~er&dE)^i;dE=(hI&fN)^au;d5=(hS&~a)^~ad;hS=(~ke&~j8)^k;eQ=(ch&lT)^~(a3^hZ);iu=(aS&fQ)^~i;fQ=(ht&~hT)^au;b9=(~gA&a)^ad;gA=(~y&~gc)^~m;eM=(~(ey^cS)&~bk)^bN^hR;ey=(~dK&bN)^~e;bN=(~c3&kn)^~au;c3=(~dU&~a)^~ad;dU=(~c4&eY)^~m;c4=(~(aa^gs)&~dQ)^eZ^bE;gs=(n&~eZ)^e;eZ=(~a8&~ic)^~au;ic=((a6^jv)&a)^~ad;a6=(mT&~f_)^~m;eY=(cS&(e^bk))^e1^hR;bk=(~dK&e1)^e;e1=(~du&eP)^au;du=(~ik&~a)^ad;ik=(~a5&~dO)^~m;a5=(~(aa^is)&(e^dQ))^~(bT^bE);dQ=(n&bT)^~e;bT=((a8^a1)&bQ)^au;a8=(hd&a)^~ad;hd=(~fl&~jG)^s;bQ=(~k3&~(gZ^bp))^~(ef^fe);gZ=(dh&ef)^g;ef=(~g7&fq)^~au;a1=(~hk&~a)^ad;hk=(~jZ&~iY)^s;is=(~(cg^ci)&~(fj^fm^bp))^bs^gL;fm=(~fd&bs)^~g;bs=(~g4&~jL)^~au;\
fj=(~(hg^j2)&a)^ad;bp=(~le&~d9)^~s;bE=(~(iS^fk^fb)&~jS)^cn^iQ;fk=(~eb&cn)^~g;cn=(hl&bx)^au;hl=(~dj&~a)^~ad;bx=(dv&~cr)^~s;eP=(~(gS^be^fb)&e6)^~lA;be=(fg&eh)^g;eh=(~(g^hi)&aL)^au;hi=(~(h7^kN)&a)^ad;aL=(~kx&~bM)^q;fb=(mJ&~dX)^~cV;K=(eJ&eU)^d;ez=((c1^cH)&jg)^~au;R=(~(gy^nc)&~a)^~ad;fO=(ks&~dY)^q;nR=(~kI&mR)^W^bI;nS=(~bD&(W^eT))^~d;kW=(~(d1^dt)&km)^~au;nT=((gy^ni)&a)^~ad;nU=(np&eV)^q;nV=(~(dX^mJ^d)&jq)^W^cV;cV=(eJ&~(W^eU))^~d;eU=(~c1&~h_)^au;c1=(~(h7^aW)&~a)^ad;h7=(~h3&~bF)^q;dX=(~(kI^mR^d)&kz)^bI;bI=(~bD&eT)^d;eT=(~d1&cu)^au;d1=(~(jd^f6)&a)^~ad;f6=(mb&~cG)^u;cG=((dC^cy^hW)&hW)^~aY;hW=(~cv&~aR)^h;aR=(bg&~lL)^~au;bg=(~(b4^lx)&~a)^ad;b4=(hG&~i3)^u;hG=((hx^bn^fP)&fP)^ct^bV;bV=(ep&~(ct^bi))^~h;bi=(hK&j4)^~au;hK=(~(hj^fE)&a)^ad;hj=(ds&H)^~t;ds=((dm^jA)&~iZ)^fH;dm=(~d_&(f^fH))^D;fH=(g1&~fp)^au;g1=((w^hn)&~a)^~ad;w=(hb&~cq)^~t;hb=((da^cw^jB)&~g9)^fz^ec;cw=(di&~fz)^~D;fz=(~(gQ^kX)&jK)^au;gQ=((S^iI)&a)^ad;g9=(~ie&~cM)^~v;ie=((aO^gv)&dW)^~cb;ec=(~dF&~(f^cb))^j;cb=(~(bR^dJ)&bO)^~au;cq=(~(aJ^iD)&~a)^~ad;fp=(gq&P)^~v;gq=(~aU&~(ex^dV))^~iJ;iJ=(cB&e3)^~j;e3=((cI^fY)&cd)^~au;dV=((iE^iI)&a)^~ad;iI=(~nk&~bt)^~v;ex=((gv^dW^dJ)&gv)^~dT;dT=(~dF&~gC)^~j;gC=(bR&~ib)^au;bR=((iC^aJ)&~a)^ad;dW=(~Z&~e2)^~v;gv=((j^aU)&iq)^gB;aU=(cB&~(f1^gB))^j;gB=(cI&dZ)^au;cI=((fZ^f4)&a)^~ad;f1=(~l8&~j8)^k;iq=(~(cF^em^hP)&~hP)^f5;hP=(et&(f^f5))^~i;f5=(hO&~hT)^~au;hT=((fL^kh)&~a)^ad;hO=(~lY&~ew)^k;cF=(~ft&~bm)^~h0;h0=(~dy&~eB)^i;eB=(hE&fN)^~au;hE=(hg&a)^ad;hg=(~fB&~iW)^~s;fN=(~g2&~(iU^e7^fa))^bf^gL;g2=(fd&~bf)^~g;bf=(~(g4^g)&~jL)^au;g4=((dj^eq)&~a)^~ad;eq=(lB&(af^cr))^~s;cr=(~(s^g0)&~(iT^bv^fa))^bl^fe;bv=(~dh&bl)^g;bl=(~(g^g7)&fq)^au;g7=(iB&a)^ad;fq=(~(mB^iB)&~bF)^q;iB=(~cZ&~cR)^~(bP^je);fa=(~eG&~bP)^d;bP=(~bc&cu)^~au;cu=((gy^nh)&~a)^~ad;gy=(~bj&eV)^q;bj=(~kG&~h9)^~(W^iF);eV=(fT&(W^bS))^~d;W=(~cU&~h_)^~au;h_=((eN^E)&a)^~ad;E=(~ga&~dY)^q;dj=(m_&~(d^cR^cZ))^~(bG^je);cZ=(~eG&~bG)^~d;bG=((bc^dt)&km)^au;bc=(~ih&~a)^ad;ih=(G&~bM)^q;G=(~gh&~(h9^kG^d))^iF;iF=(fT&~bS)^d;bS=(~(cU^cH)&jg)^au;cU=(~N&a)^~ad;N=(~mg&hV)^u;hV=(i_&(lU^i_^bn))^hU;hU=(eo&~cA)^h;cA=(~(dc^bn)&dA)^~au;dc=(~hA&~a)^ad;hA=(~hX&~b0)^u;hX=(~hJ&(ek^hq))^i0^bY;hJ=(~en&bY)^~h;bY=((cy^dI)&i6)^~au;dI=(~fE&a)^ad;fE=(~hf&fr)^~t;hf=(~(aa^c6^hc^jA)&~lb)^ei^gN;hc=(ff&~ei)^D;ei=(~(iM^gK^iL)&bw)^au;bw=(hn&~a)^~ad;hn=((aZ^lk)&aZ)^~t;aZ=((t^gX)&~hh)^~(co^gO);hh=(~d8&~co)^~D;co=((bX^iN^kX)&ee)^au;ee=(~iC&a)^ad;iC=(~(Z^f2)&~e2)^~v;e2=(~mK&dS)^~(jc^c2);Z=(eH&c2)^j;c2=(d0&dZ)^~au;dZ=(iE&~a)^~ad;iE=(~gu&~bt)^~v;bX=(~gw&h8)^cP;cP=(~fV&cY)^~j;cY=(cX&~ib)^~au;ib=(iD&a)^~ad;iD=(gj&P)^~v;P=((ku^v)&(mK^j^dS))^jc^d2;dS=(eH&~d2)^~j;d2=(~(fY^d0)&cd)^au;d0=(S&~a)^ad;S=(m8&~cM)^~v;cd=(~(aO^gw)&(gw^h8^j))^gD;gw=(~fV&(f^gD))^j;gD=((cX^dJ)&bO)^au;cX=((lN^f4)&a)^~ad;f4=(X&i8)^k;bO=(~j7&~(j7^el^hv))^~(a3^h1);h1=(~er&~aP)^~i;aP=(~(el^hI)&b1)^~au;hI=((fL^fF)&~a)^ad;fL=(kc&~fI)^k;b1=(mc&~(i^ch^lT))^~hZ;hZ=(aS&L)^i;L=((ht^em)&eu)^~au;ob(0,0)=~((hN^~cv)|hz|bL|ny|kT);ob(0,1)=~(a4|(hY^eo)|fi|h2|bC);ob(0,2)=~((dz^et)|hy|fn|gM|bh);ob(0,3)=~(e_|(hD^~er)|gU|Y|dE);ob(0,4)=~((cW^~J)|nI|nH|iA|go);ob(0,5)=~(gx|(dD^eF)|id|gz|eW);ob(0,6)=~((iG^A)|nQ|eI|B|V);ob(0,7)=~(eY|(bk^~dK)|ic|a6|e1);ob(0,8)=~((in^~J)|nD|nC|iy|eS);ob(0,9)=~(gg|(gt^eF)|C|cT|ce);ob(0,10)=~((fX^A)|nM|nL|a7|kV);ob(0,11)=~(eM|(ey^~dK)|b9|gA|bN);ob(0,12)=~((ho^d_)|bU|c0|gn|fu);ob(0,13)=~(fy|(g8^~ff)|gr|fA|dn);ob(0,14)=~((db^~fg)|g6|iw|he|eg);ob(0,15)=~(bQ|(gZ^dh)|a8|hd|ef);ob(0,16)=~((nB^ep)|eA|nz|nA|kU);ob(0,17)=~(il|(hC^~en)|hB|e8|b3);ob(0,18)=~((nK^~dy)|e5|dB|cD|bZ);ob(0,19)=~(eQ|(iu^aS)|d5|hS|fQ);ob(0,20)=~((aQ^b8)|nJ|it|cC|cc);ob(0,21)=~(O|(iz^~fS)|iv|gm|eR);ob(0,22)=~((ix^~dN)|ca|aX|z|x);ob(0,23)=~(a5|(dQ^n)|du|ik|bT);ob(0,24)=~((im^b8)|nG|nE|nF|eX);ob(0,25)=~(ia|(dg^~fS)|gl|iH|gp);ob(0,26)=~((ir^~dN)|nP|nN|nO|e0);ob(0,27)=~(c4|(gs^n)|c3|dU|eZ);ob(0,28)=~((dk^~di)|fv|e4|ha|dr);ob(0,29)=~(br|(dl^d8)|gW|bo|dp);ob(0,30)=~((g3^eb)|cp|gY|c7|fs);ob(0,31)=~(is|(fm^~fd)|a1|hk|bs);ob(1,0)=~((fk^~eb)|bE|fj|bp|cn);ob(1,1)=~(fN|(g2^fd)|hE|hg|bf);ob(1,2)=~((dm^~d_)|ds|hK|hj|fH);ob(1,3)=~(hf|(hc^ff)|dI|fE|ei);ob(1,4)=~((cV^eJ)|nV|nT|nU|eU);ob(1,5)=~(dj|(cZ^~eG)|h_|E|bG);ob(1,6)=~((dT^~dF)|ex|dV|iI|gC);ob(1,7)=~(P|(dS^eH)|ib|iD|d2);ob(1,8)=~((K^eJ)|fb|hi|aL|ez);ob(1,9)=~(iB|(fa^~eG)|g7|fq|bP);ob(1,10)=~((ec^~dF)|ie|gQ|g9|cb);ob(1,11)=~(e2|(Z^eH)|ee|iC|c2);ob(1,12)=~((hW^~cv)|cG|d1|f6|aR);ob(1,13)=~(hV|(hU^eo)|cU|N|cA);ob(1,14)=~((hP^et)|iq|cI|f1|f5);ob(1,15)=~(bO|(h1^~er)|cX|f4|aP);ob(1,16)=~((be^fg)|eP|hl|bx|eh);ob(1,17)=~(cr|(bv^~dh)|g4|eq|bl);ob(1,18)=~((cw^di)|hb|g1|w|fz);ob(1,19)=~(aZ|(hh^~d8)|bw|hn|co);ob(1,20)=~((bI^~bD)|dX|c1|h7|eT);ob(1,21)=~(G|(iF^fT)|bc|ih|bS);ob(1,22)=~((aU^cB)|gv|bR|dW|gB);ob(1,23)=~(cd|(gw^~fV)|d0|S|gD);ob(1,24)=~((nS^~bD)|nR|R|fO|kW);ob(1,25)=~(bj|(eV^fT)|cu|gy|W);ob(1,26)=~((iJ^cB)|gq|cq|fp|e3);ob(1,27)=~(bX|(cP^~fV)|dZ|iE|cY);ob(1,28)=~((bV^ep)|hG|bg|b4|bi);ob(1,29)=~(hX|(hJ^~en)|dc|hA|bY);ob(1,30)=~((h0^~dy)|cF|hT|hO|eB);ob(1,31)=~(b1|(hZ^aS)|hI|fL|L);ob(2,0)=~(hN|(ny^lR)|~hz|kT|(bL^a));ob(2,1)=~((h2^kf)|~a4|hY|bC|(fi^a));ob(2,2)=~(dz|~hy|(gM^lM)|bh|(fn^a));ob(2,3)=~(~e_|hD|(Y^l1)|dE|(gU^a));ob(2,4)=~((iA^~m5)|cW|~nI|go|(nH^a));ob(2,5)=~(~gx|dD|(gz^eO)|eW|(id^a));ob(2,6)=~((B^h4)|iG|~nQ|V|(eI^a));ob(2,7)=~(~eY|(a6^~mT)|bk|e1|(ic^a));ob(2,8)=~(in|(iy^eK^kO)|~nD|eS|(nC^a));ob(2,9)=~((cT^bz)|~gg|gt|ce|(C^a));ob(2,10)=~(fX|~nM|(a7^dO^jp)|kV|(nL^a));ob(2,11)=~(~eM|ey|(gA^gc^y)|bN|(b9^a));ob(2,12)=~(ho|(gn^~a2)|~bU|fu|(c0^a));ob(2,13)=~((fA^jX)|~fy|g8|dn|(gr^a));ob(2,14)=~(db|~g6|(he^~la)|eg|(iw^a));ob(2,15)=~(~bQ|gZ|(hd^jG^fl)|ef|(a8^a));ob(2,16)=~(nB|~eA|(nA^mf)|kU|(nz^~a));ob(2,17)=~(~il|hC|(e8^ln^kj)|b3|(hB^~a));ob(2,18)=~(nK|(cD^i8^jb)|~e5|bZ|(dB^~a));ob(2,19)=~((hS^j8^ke)|~eQ|iu|fQ|(d5^~a));ob(2,20)=~((cC^~(F^mM))|aQ|~nJ|cc|(it^~a));ob(2,21)=~(~O|(gm^eK^kA)|iz|eR|(iv^~a));ob(2,22)=~((z^~(gc^gi))|ix|~ca|x|(aX^~a));ob(2,23)=~(~a5|dQ|(ik^mO)|bT|(du^~a));ob(2,24)=~(im|~nG|(nF^jm^kv)|eX|(nE^~a));ob(2,25)=~(~ia|dg|(iH^ej^mP)|gp|(gl^~a));ob(2,26)=~(ir|(nO^~(bA^f_))|~nP|e0|(nN^~a));ob(2,27)=~((dU^~bd)|~c4|gs|eZ|(c3^~a));ob(2,28)=~(dk|~fv|(ha^k_)|dr|(e4^~a));ob(2,29)=~(~br|dl|(bo^~lh)|dp|(gW^~a));ob(2,30)=~(g3|(c7^~(jO^lc))|~cp|fs|(gY^~a));ob(2,31)=~((hk^iY^jZ)|~is|fm|bs|(a1^~a));ob(3,0)=~((bp^d9^le)|fk|~bE|cn|(fj^a));ob(3,1)=~(~fN|g2|(hg^iW^fB)|bf|(hE^a));ob(3,2)=~(dm|(hj^lf)|~ds|fH|(hK^a));ob(3,3)=~((fE^~lj)|~hf|hc|ei|(dI^a));ob(3,4)=~((nU^~np)|cV|~nV|eU|(nT^a));ob(3,5)=~(~dj|cZ|(E^ga)|bG|(h_^a));ob(3,6)=~((iI^nk)|dT|~ex|gC|(dV^a));ob(3,7)=~(~P|(iD^~gj)|dS|d2|(ib^a));ob(3,8)=~(K|(aL^bM^kx)|~fb|ez|(hi^a));ob(3,9)=~((fq^mB^Q)|~iB|fa|bP|(g7^a));ob(3,10)=~(ec|~ie|(g9^mx)|cb|(gQ^a));ob(3,11)=~(~e2|Z|(iC^nl^f2)|c2|(ee^a));ob(3,12)=~((f6^~mb)|hW|~cG|aR|(d1^a));ob(3,13)=~(~hV|hU|(N^mg)|cA|(cU^a));ob(3,14)=~((f1^l8)|hP|~iq|f5|(cI^a));ob(3,15)=~(~bO|(f4^~X)|h1|aP|(cX^a));ob(3,16)=~((bx^~dv)|be|~eP|eh|(hl^~a));ob(3,17)=~(~cr|(eq^~lB)|bv|bl|(g4^~a));ob(3,18)=~(cw|~hb|(w^~gG)|fz|(g1^~a));ob(3,19)=~(~aZ|hh|(hn^lk)|co|(bw^~a));ob(3,20)=~((h7^bF^h3)|bI|~dX|eT|(c1^~a));ob(3,21)=~(~G|(ih^~(eL^mC))|iF|bS|(bc^~a));ob(3,22)=~((dW^nl)|aU|~gv|gB|(bR^~a));ob(3,23)=~(~cd|gw|(S^~(cM^m8))|gD|(d0^~a));ob(3,24)=~(nS|~nR|(fO^~(ks^dY))|kW|(R^~a));ob(3,25)=~(~bj|eV|(gy^~hL)|W|(cu^~a));ob(3,26)=~(iJ|(fp^na)|~gq|e3|(cq^~a));ob(3,27)=~((iE^gu^bt)|~bX|cP|cY|(dZ^~a));ob(3,28)=~((b4^~l6)|bV|~hG|bi|(bg^~a));ob(3,29)=~(~hX|(hA^kj)|hJ|bY|(dc^~a));ob(3,30)=~((hO^ew^lY)|h0|~cF|eB|(hT^~a));ob(3,31)=~(~b1|hZ|(fL^~(fI^kc))|L|(hI^~a));ob(4,0)=~(((~cv&~(f^ma))^~h)|((~me&(h^aN))^ma)|(((j0^jd)&a)^ad)|((hw&~dq)^~u)|kT);ob(4,1)=~(((l2&~(h^fJ))^mh)|((eo&j_)^~h)|((~mn&a)^ad)|(((bn^mo)&~i4)^~u)|bC);ob(4,2)=~(((et&~lQ)^i)|((fc&(i^fK))^~ml)|((kg&a)^ad)|((lS&~cz)^~k)|bh);ob(4,3)=~(((~l9&~(i^dx))^~cm)|((~er&i9)^i)|((~l0&a)^ad)|(((b^i9^l0)&~i5)^~k)|dE);ob(4,4)=~(((~J&~(f^ne))^c)|((~(c^U)&~(l^jn))^ne)|(((lV^f3)&a)^~ad)|((~(eD^bq)&aK)^~l)|go);ob(4,5)=~(((~(l^mL)&~(c^o))^~m1)|((eF&~kC)^c)|((mH&a)^~ad)|((~dG&~jj)^~l)|eW);ob(4,6)=~(((A&~(f^nu))^e)|((~mN&ji)^nu)|((~de&a)^~ad)|((~mU&kr)^m)|V);ob(4,7)=~((((m^cS)&~(e^dM))^~(hR^I))|((~dK&I)^e)|((~mE&a)^~ad)|((~(mv^I)&~kw)^m)|e1);ob(4,8)=~(((~J&mD)^~c)|((~(aa^fw)&~U)^~m0)|((~f3&a)^ad)|((bq&~bH)^~l)|eS);ob(4,9)=~(((h6&o)^~(b5^m1))|((eF&~mw)^~c)|((dL&a)^ad)|(((jj^eE^dG)&~jf)^~l)|ce);ob(4,10)=~(((A&~kR)^~e)|(((ev^ji)&~(e^mN))^~ns)|((dR&a)^ad)|((jr&~b_)^m)|kV);ob(4,11)=~(((~(aa^kp)&dM)^~(hR^iK))|((~dK&iK)^~e)|((~nm&a)^ad)|(((bb^mr^jv)&~kl)^m)|bN);ob(4,12)=~(((d_&~d3)^D)|(((c6^ed)&lt)^~fG)|((~jY&a)^~ad)|((c9&cl)^t)|fu);ob(4,13)=~(((~jR&~(cj^k0^lK))^ly)|((~ff&~gE)^D)|((~i1&a)^~ad)|((lI&~iX)^t)|dn);\
ob(4,14)=~(((~fg&gR)^g)|((~(c8^d4)&(gS^jC^jz))^~(gR^iR))|((ll&a)^~ad)|(((jC^jH^dd)&d6)^~s)|eg);ob(4,15)=~((((s^k3)&~(iT^k1^kZ))^fh^fe)|((dh&fh)^g)|((fC&a)^~ad)|(((fh^b^fC)&~k4)^~s)|ef);ob(4,16)=~(((ep&~by)^h)|(((aa^e9)&(h^l3))^~(by^ea))|((mp&~a)^~ad)|((~(bn^fD)&~i7)^~u)|kU);ob(4,17)=~(((mj&~(h^lW))^T^i0)|((~en&~T)^h)|((~ki&~a)^~ad)|(((cy^hp)&hr)^~u)|b3);ob(4,18)=~(((~dy&~(aV^b2))^~i)|((~l_&(i^hs))^aV^mk)|((md&~a)^~ad)|((~lZ&~ba)^~k)|bZ);ob(4,19)=~(((~p&~(i^dw))^~(fx^i2))|((aS&~fx)^~i)|((~mi&~a)^~ad)|(((em^hm)&j6)^~k)|fQ);ob(4,20)=~(((b8&jo)^~c)|((~(c^dH)&~gf)^jo^hF)|((aT&~a)^ad)|((~ip&~jf)^~l)|cc);ob(4,21)=~(((fw&~(c^nn))^nf)|((~fS&~kB)^~c)|((ck&~a)^ad)|((mQ&~bH)^~l)|eR);ob(4,22)=~(((~dN&~kS)^~e)|((~mV&kp)^nw)|((~hM&~a)^ad)|((~bb&~kl)^m)|x);ob(4,23)=~(((~(ev^ms)&~(e^hH))^nt)|((n&nr)^~e)|((~ig&~a)^ad)|(((jr^bW)&~b_)^m)|bT);ob(4,24)=~(((b8&ii)^c)|(((hu^gf)&~dH)^ii^hF)|((~f8&~a)^~ad)|((~mG&~jj)^~l)|eX);ob(4,25)=~((((l^mA)&nn)^~cN)|((~fS&(f^cN))^c)|((f9&~a)^~ad)|(((eD^mQ)&aK)^~l)|gp);ob(4,26)=~(((~dN&~nx)^e)|((~(kn^j5)&~(e^mV))^cJ^nw)|(((mE^jv)&~a)^~ad)|((~ge&~kw)^m)|e0);ob(4,27)=~(((~ms&hH)^~nv)|((n&(f^nv))^e)|((~fW&~a)^~ad)|(((mU^bW)&kr)^m)|eZ);ob(4,28)=~(((~di&~ld)^~D)|((~(jK^jw)&ls)^lu)|((~(c5^lF)&~a)^ad)|((~k9&c_)^t)|dr);ob(4,29)=~(((~jQ&~(cj^jy^lJ))^jW^gO)|((d8&jW)^~D)|((~lE&~a)^ad)|((j3&k7)^t)|dp);ob(4,30)=~(((eb&k6)^~g)|(((cg^jS)&(jD^lo))^k6^iQ)|(((lv^j2)&~a)^ad)|((~(jD^jI^df)&jN)^~s)|fs);ob(4,31)=~((((ah^ci)&~(iU^jE^kZ))^jU^gL)|((~fd&~jU)^~g)|((lv&~a)^ad)|((g5&jM)^~s)|bs);ob(5,0)=~(((~eb&jV)^~g)|(((iS^jF^jx)&~(s^jS))^~(jV^iQ))|((~lp&a)^ad)|((li&~iV)^s)|cn);ob(5,1)=~(((~ci&(iU^d7^iO))^~(jT^gL))|((fd&~jT)^~g)|((lw&a)^ad)|((lq&~k2)^s)|bf);ob(5,2)=~(((~d_&(f^lG))^D)|((~ed&~(kY^lt))^~lG)|(((c5^jY)&a)^ad)|((~lg&k7)^t)|fH);ob(5,3)=~(((~k8&lK)^~lC)|((ff&~gP)^D)|((j1&a)^ad)|((lH&c_)^t)|ei);ob(5,4)=~(((eJ&~(f^a0))^~d)|((~g_&~mI)^a0)|((ni&a)^~ad)|(((a_^cH)&~mt)^~q)|eU);ob(5,5)=~(((~(q^m_)&~mS)^~(kM^je))|((~eG&kM)^~d)|(((jk^eN)&a)^~ad)|((~(my^kM)&jk)^~q)|bG);ob(5,6)=~(((~dF&~kK)^~j)|((~gb&jh)^mY)|((~cQ&a)^~ad)|((m9&~jl)^v)|gC);ob(5,7)=~(((ku&~m6)^~m2)|((eH&~ju)^~j)|((~kF&a)^~ad)|((~(mu^ju)&ij)^v)|d2);ob(5,8)=~(((eJ&kE)^d)|((~(aa^cE)&(d^g_))^hQ)|((~kN&a)^ad)|((a_&~cO)^~q)|ez);ob(5,9)=~(((M&~(d^mS))^jt^je)|((~eG&~jt)^d)|((nj&a)^ad)|(((b^jt^nj)&~h5)^~q)|bP);ob(5,10)=~(((~dF&~(f^m3))^j)|((cf&(j^gb))^m3)|((nq&a)^ad)|((mF&~cL)^v)|cb);ob(5,11)=~(((~kq&~(j^m6))^b7^m2)|((eH&mW)^j)|((~kP&a)^ad)|(((b^mW^kP)&~fU)^v)|c2);ob(5,12)=~(((~cv&ka)^h)|((aN&~es)^~l4)|((~jd&a)^~ad)|((~l7&hr)^~u)|aR);ob(5,13)=~(((~e9&fJ)^cs^mh)|((eo&lX)^h)|((~kk&a)^~ad)|((~mo&~i7)^~u)|cA);ob(5,14)=~(((et&~(f^mm))^~i)|((~fK&cx)^mm)|((fZ&a)^~ad)|((~(em^j6^lS)&j6)^~k)|f5);ob(5,15)=~((((fo^l9)&~dx)^~(aV^cm))|((~er&lP)^~i)|((lN&a)^~ad)|(((lO^lP)&~ba)^~k)|aP);ob(5,16)=~(((fg&k5)^g)|(((gS^gI^jx)&(s^e6))^lz)|((~lm&~a)^~ad)|((~(dv^lz^lA)&~jJ)^s)|eh);ob(5,17)=~(((~g0&(iT^gJ^iO))^~(jP^fe))|((~dh&jP)^g)|((lr&~a)^~ad)|(((b^jP^lr)&(iV^gF))^s)|bl);ob(5,18)=~(((di&~gH)^~D)|((~da&~(jB^ls))^~(a9^lu))|((lF&~a)^~ad)|((~gV&~iX)^t)|fz);ob(5,19)=~(((gX&lJ)^bu^gO)|((~d8&~bu)^~D)|((lD&~a)^~ad)|((~(iP^j3)&cl)^t)|co);ob(5,20)=~(((~bD&js)^d)|((~nb&~kH)^~ng)|((~aW&~a)^ad)|((m7&~h5)^~q)|eT);ob(5,21)=~(((cE&~bJ)^~no)|((fT&~kD)^d)|((~kt&~a)^ad)|((~io&~cO)^~q)|bS);ob(5,22)=~(((cB&~mX)^j)|((~bK&ko)^~(b7^f0))|((nd&~a)^ad)|((gk&~fU)^v)|gB);ob(5,23)=~(((~(aa^cf)&~gd)^~m4)|((~fV&(f^m4))^j)|((dP&~a)^ad)|((~(dJ^aM)&~cL)^v)|gD);ob(5,24)=~(((~bD&~fR)^~d)|(((fM^kH)&(d^nb))^b6^ng)|((nc&~a)^~ad)|((~ky&jk)^~q)|kW);ob(5,25)=~((((aa^mI)&~(d^bJ))^~cK)|((fT&(f^cK))^~d)|((~nh&~a)^~ad)|(((io^cH)&~mt)^~q)|W);ob(5,26)=~(((cB&kJ)^~j)|((~mz&(j^bK))^f0)|((~(kF^aJ)&~a)^~ad)|((~r&ij)^v)|e3);ob(5,27)=~(((~f7&~(j^gd))^~mZ)|((~fV&kL)^~j)|((kQ&~a)^~ad)|((aM&~jl)^v)|cY);ob(5,28)=~(((ep&~eC)^~h)|((l3&~(aa^l2))^~(eC^ea))|((~mq&~a)^ad)|((~fD&~i4)^~u)|bi);ob(5,29)=~((((gT^mj)&lW)^~(kb^i0))|((~en&kb)^~h)|((~j9&~a)^ad)|((hp&~dq)^~u)|bY);ob(5,30)=~(((~dy&~b2)^i)|((~hs&kd)^mk)|((kh&~a)^ad)|((l5&~i5)^~k)|eB);ob(5,31)=~(((~bB&~dw)^ja^i2)|((aS&ja)^i)|((fF&~a)^ad)|((~hm&~cz)^~k)|L);}while(0)
#endif
#ifndef su
#define su 
#define wU 6u
#define zj 2022u
#define zo 638u
#define zA 768u
#define zv 3428u
#define ra(ob)\
do{u16 L,Q,a2,k,n,e,bm,f,aO,g,bn,bE,aP,U,V,z,a,dc,t,A,aQ,y,aW,dd,a3,bo,R,cB,b5,o,l,u,a4,W,bF,b6,S,eS,de,a5,a6,aR,hM,cC,D,v,X,b7,M,b8,w,bp,cD,bq,bG,df,h,cE,ga,aX,a7,aS,Y,dg,aY,cF,eT,bH,cG,bI,b9,iM,gb,cH,c,dh,a8,dU,b_,ca,r,x,di,B,dj,iN,dV,aZ,a0,T,dW,a9,aT,eU,dk,dX,i,br,iO,dY,cb,bs,cc,dl,E,dm,gc,cd,p,ce,cf,eV,gd,cI,eW,cg,bJ,cJ,hN,dn,bt,dZ,d0,eX,bu,dp,ge,a_,Z,eY,hO,d1,eZ,j,ba,bv,ch,q,e0,dq,bw,bx,ci,dr,gf,cj,cK,cL,ck,cl,ds,bb,N,dt,cM,gg,ic,du,d2,id,bc,dv,dw,gh,iP,d3,iQ,bK,bL,aU,gi,aJ,bd,e1,b,bM,O,bN,be,e2,gj,F,d4,d5,cm,G,dx,I,bf,bO,iR,d6,H,ie,a1,iS,e3,dy,e4,gk,iT,cN,m,cn,e5,gl,gm,gn,d7,d8,d9,d_,bP,e6,go,e7,e8,by,ea,gp,iU,ig,gq,eb,ec,e9,iV,gr,gs,ed,gt,e_,fa,gu,gv,iW,gw,iX,gx,iY,fb,gy,ih,ii,iZ,gz,gA,fc,fd,ee,ef,hP,fe,i0,i1,i2,i3,i4,ff,i5,ij,ik,i6,co,gB,cp,fg,aK,fh,gC,gD,i7,i8,i9,gE,i_,gF,ja,fi,gG,jb,bQ,cq,il,fj,jc,jd,je,eg,gH,hQ,fk,jf,gI,gJ,jg,gK,gL,im,jh,gM,gN,fl,gO,ji,jj,jk,jl,cO,cP,cQ,hR,cr,d,J,cR,fm,gP,cs,bg,bR,cS,bS,K,bz,bh,gQ,gR,cT,fn,gS,gT,cU,cV,C,bA,bT,gU,fo,dz,bU,bV,bW,dA,dB,fp,dC,eh,hS,ei,jm,jn,in,io,ip,iq,ir,jo,jp,jq,ej,ek,el,em,en,hT,fq,fr,eo,jr,is,ct,P,ep,bX,cW,cu,fs,hU,gV,js,gW,gX,eq,jt,gY,s,dD,bi,gZ,bY,bZ,dE,it,hV,g0,iu,cX,aL,aM,aN,bB,ft,cY,b0,er,cv,bC,dF,fu,dG,cw,dH,es,ju,jv,g1,g2,fv,iv,g3,et,cZ,g4,hW,fw,eu,cx,bj,b1,iw,ev,fx,c0,ew,ex,ey,hX,g5,ez,jw,jx,jy,jz,eA,hY,g6,hZ,fy,h0,h1,fz,fA,jA,eB,g7,jB,jC,jD,jE,jF,eC,g8,bD,g9,fB,fC,fD,fE,jG,jH,jI,g_,fF,jJ,jK,cy,dI,dJ,fG,jL,jM,cz,fH,fI,jN,aV,ha,b2,c1,b3,b4,bk,c2,c3,hb,cA,bl,dK,dL,dM,c4,c5,fJ,c6,fK,fL,eD,c7,dN,hc,hd,he,hf,hg,hh,hi,hj,fM,hk,c8,hl,fN,c9,hm,fO,hn,ho,hp,hq,fP,fQ,fR,hr,hs,ht,hu,c_,hv,fS,dO,h2,hw,h3,jO,h4,ix,jP,h5,h6,jQ,jR,iy,iz,iA,jS,iB,iC,jT,jU,eE,eF,eG,dP,dQ,eH,dR,eI,eJ,eK,eL,eM,fT,hx,fU,h7,iD,iE,eN,jV,jW,hy,hz,fV,fW,eO,iF,fX,hA,hB,jX,jY,jZ,eP,hC,eQ,fY,j0,j1,j2,hD,fZ,h8,h9,h_,j3,hE,iG,j4,da,j5,j6,j7,j8,j9,f0,j_,ia,hF,hG,dS,ka,kb,hH,kc,iH,iI,f1,kd,dT,eR,ke,ib,kf,db,hI,hJ,hK,hL,f2,f3,f4,f5,kg,kh,f6,f7,f8,f9,iJ,ki,f_,kj,kk,iK,kl,km,kn,ko,kp,kq,kr,ks,kt,ku,kv,iL,kw,kx,ky,kz,kA,kB,kC,kD,kE,kF,kG,kH,kI,kJ,kK,kL,kM,kN,kO,kP,kQ,kR,kS,kT;L=at^aw;Q=ap^aq;a2=aa^ab;k=at^au;n=ai^ap;e=aa^aA;bm=ap^aw;f=ai^an;aO=ad^ao;g=an^ao;bn=ao^aA;bE=ab^as;aP=av^L;U=aj^Q;V=ac^Q;Q=av^ay^aA;z=av^bm;a=aO^bn;dc=aj^bn;t=au^aP;A=au^U;aQ=ax^V;y=ax^Q;aW=e^Q;dd=aw^dc;a3=f^A;bo=aw^aQ;R=e^y;cB=ah^y;b5=a2^aW;o=bm^aW;l=ai^dd;u=at^ac^A;A=V^a3;a4=V^bo;W=bm^R;bF=ah^o;b6=ah^l;S=av^l;eS=ai^u;de=dc^b6;dc=ab^eS;a5=ab^de;a6=av^a5;aR=ab^a6;hM=~ah&~ai;cC=~aw&~ax;D=~av&~aw;v=~ah&~y;y=~R&~as;X=~ah&Q;b7=aW&~as;aW=aa&ab;M=ai^X;b8=at^b7;w=at^y;bp=av^D;cD=ai^v;bq=ax^D;bG=aw^X;df=as^aW;h=ah^M;cE=aw^M;ga=as^b8;aX=as^w;a7=aw^h;aS=cC^Q;Y=M^Q;dg=cE^Q;aY=h^Q;cF=Q^a7;eT=a2^an^hM^U;U=ah^aS;bH=bq^a3;a3=y^bo;y=b7^bo;b7=w^R;R=cD^cB;bo=ga^b5;cG=bp^a4;bI=aS^a4;b9=eT^a4;iM=A^y;gb=as^y;cH=as^b7;c=hM^b6;b6=cD^S;dh=M^S;a8=h^S;dU=aW^eS;b_=V^cG;V=e^bI;ca=ah^bI;r=X^b9;X=v^b9;b9=a2^cH;x=v^de;v=av^c;di=dd^c;dd=a2^dU;B=bm^V;bm=a^ca;dj=aa^r;iN=aa^b9;dV=as^b9;aZ=b8^a5;a0=aX^a5;T=cB^x;dW=aY^v;a9=R^v;aT=u^di;u=a4^B;eU=cC^cF^r;cC=W^dV;dk=as^aZ;dX=aa^aZ;i=ah^aZ;br=ah^a0;iO=b7^T;dY=ah^dW;cb=aO^dW;bs=aW^aT;cc=ab^aT;dl=a4^eU;E=aa^dk;dm=ah^dk;gc=ah^dX;cd=n^br;p=f^br;ce=a2^bs;cf=aa^dl;eV=ah^E;gd=f^dm;cI=aa^cd;eW=aa^p;cg=as^p;bJ=aT^ce;cJ=a4^cf;hN=f^eV;dn=g^gd;bt=n^cI;dZ=g^eW;d0=as^dn;eX=aa^dn;bu=as^bt;dp=aa^dZ;ge=g^d0;a_=ah^bu;Z=f^bu;eY=as^dp;hO=aa^ge;d1=g^Z;eZ=g^hO;j=~ah&bI;ba=V&~as;V=ax&~D;D=~L&~w;w=W&~(aa^cC);bv=aX&~L;aX=~br&~cD;ch=~ah&aS;q=(e^aS)&~as;e0=~L&~b8;b8=~i&~M;dq=o&(n^i);bw=ga&~L;ga=dm&~M;bx=o&~(n^dm);ci=~bt&~cD;bt=~cI&~W;cI=bu&~cD;bu=cC&~W;cC=eV&~M;dr=~o&bo;gf=~gc&~M;M=~o&~(as^bo);bo=bp&~a4;bp=~(as^a0)&~R;a4=a0&~R;a0=aZ&aY;cj=~dk&aY;cK=(as^a_)&~R;cL=~a_&~R;a_=~E&aY;R=dX&aY;aY=~dk&Y;ck=aZ&Y;cl=dX&Y;ds=~E&Y;E=at^q;Y=at^ba;bb=ai^ch;N=ai^j;dt=bv^(W&cd);cd=bv^bt;cM=e0^M;gg=D^bu;ic=bw^bx;du=D^w;d2=e0^dq;id=bw^dr;bc=aw^j;dv=as^E;dw=bv^k;bv=D^k;D=bw^k;bw=e0^k;e0=aX^dt;gh=ci^cd;iP=gf^cM;d3=cI^gg;iQ=b8^d2;bK=bb^bn;bL=N^bn;aU=V^Q;gi=bG^D;aJ=bG^bw;bG=ba^aQ;ba=q^aQ;q=bo^aS;aS=bq^aU;aQ=ah^aU;bd=e^aU;e1=as^ba;b=e^q;bM=ah^q;O=bb^U;bN=e^aS;e=z^bd;be=V^b5;V=bG^A;b5=du^a3;e2=aW^cM^y;gj=ab^d2^y;y=A^e1;F=z^b;d4=a^bM;d5=aO^O;cm=bv^b7;G=z^bN;dx=aU^cG;I=q^cG;bf=b^cG;bO=N^bI;bI=cd^df^a3;iR=d3^A^a3;a3=ic^gb;d6=dw^cH;H=j^de;j=ch^de;ch=((as^br)&~cD)^b6;br=aX^b6;aX=ci^b6;ci=cI^b6;cI=ga^dh;b6=cC^dh;cD=gf^dh;gf=b8^dh;b8=(~i&h)^a8;dh=(~gc&h)^a8;gc=(dm&h)^a8;de=(eV&h)^a8;eV=d3^dU;d3=y^dU;a8=ah^I;h=z^bf;z=aw^bO;ie=dr^r;dr=M^r;M=bt^cK^X;bt=bu^cL^X;bu=w^bp^X;w=U^j;X=E^a5;r=Y^a5;a1=dv^a5;iS=gh^dd;e3=df^d3;dy=au^a2^bH^dx;a2=hM^aa^eT^dx;eT=bx^dj;bx=dq^dj;dq=a_^ie;dj=R^dr;e4=cl^bF^dr;dr=aa^bu;gk=bt^dV;iT=bu^dV;bu=aJ^aZ;aZ=aa^X;cN=ah^r;m=as^r;cn=ah^a1;e5=cj^dW;gl=a0^dW;gm=a_^dW;gn=R^dW;d7=cL^a9;d8=cK^a9;d9=a4^a9;d_=bp^a9;a9=d2^aT;d2=bn^aX^iS;bP=di^a2;di=cj^eT;e6=aY^bF^eT;go=a0^bx;e7=ck^bF^bx;bx=ds^bF^ie;e8=aJ^dX;dX=aJ^i;aJ=bO^cN;bO=f^cN;i=aa^m;by=n^cn;ea=f^cn;gp=aY^dY;aY=cl^dY;cl=ck^dY;ck=ds^dY;ds=aO^d7;dY=aX^d8;iU=br^d9;ig=ch^d_;gq=aO^d_;eb=id^bs;ec=bp^du^cc;du=ic^cc;bp=a4^dt^aT;dt=a0^a9;a0=cb^a9;a9=bq^bP;bq=aa^bP;a4=d7^ci^gk;e9=gi^dm;dm=Q^e8;iV=br^p;gr=d9^p;p=r^aJ;gs=as^bO;ed=g^bO;gt=aa^bO;e_=as^ea;fa=g^ea;gu=aa^ea;gv=dh^aY;iW=M^dY;gw=cM^ce;cM=a_^eb;a_=cb^eb;eb=gg^cL^bs;gg=x^ec;cL=b7^ec;iX=gq^ec;gx=cj^du;cj=cb^du;du=x^bp;iY=a7^dt;fb=av^bo^dl;bo=gc^gd;gy=gp^gd;ih=Q^e9;ii=aa^e9;iZ=aX^eW;gz=d8^eW;eW=ch^cg;gA=d_^cg;cg=aa^gs;fc=as^ed;fd=g^gt;ee=f^e_;ef=g^e_;hP=aa^e_;fe=g^gu;i0=e4^gv;i1=e7^b8^cl;i2=bx^de^ck;i3=b9^iW;i4=e3^bJ;ff=cd^cK^ce;cd=cb^gw;cb=R^gw;gw=a7^cM;R=b7^eb;cK=ds^eb;i5=b7^gg;ij=gq^cL;gq=a7^gx;ik=cH^du;i6=go^iY;co=aa^fb;gB=dV^iR^a4;dV=ah^ii;cp=f^cg;fg=g^cg;aK=n^ee;fh=aa^ef;gC=gb^id^bJ;gb=x^ff;gD=cH^ff;i7=bF^cd;i8=a7^cb;i9=dq^gw;gE=ds^R;ds=ig^i5;i_=di^gq;gF=x^ik;ja=e7^i6;fi=cG^co;cG=aa^gB;gG=cB^gB;jb=e6^bo^gy;bQ=as^cp;cq=n^cp;il=gh^e0^i3;gh=cH^gb;fj=aO^d8^gD;jc=dj^i8;jd=bx^i9;je=e6^i_;eg=aO^d9^gF;gH=cB^cG;hQ=cm^d6^gB;fk=d7^Z;jf=ci^Z;Z=n^bQ;gI=iU^il;gJ=cH^fj;jg=e4^jc;gK=fj^bI^gE;gL=cB^hQ;im=aa^hQ;jh=dh^hO;gM=d2^gJ;gN=ij^b5^eg;fl=cB^im;cB=cK^gM;gO=ax^gM;ji=eg^gM;jj=a0^gO;jk=a_^gO;jl=cj^gO;cO=L&~Y;Y=cN&~N;cP=B&(aa^Z);cQ=(a5^m)&L;a5=B&~(aa^cq);hR=~ah&aU;aU=bd&~as;bd=L&~E;E=~u&~aK;cr=dv&L;dv=cn&~bb;L=~u&by;d=~ah&~aS;J=~bN&~as;bN=cq&~B;cq=bQ&~N;bQ=~Z&~B;Z=~(aa^by)&u;by=(aa^aK)&u;aK=~ah&q;q=b&~as;b=~ah&~I;I=~bf&~as;bf=~r&aJ;aJ=m&p;cR=X&O;X=~a1&O;fm=i&p;gP=~(as^i)&p;cs=~(aa^a1)&O;a1=aZ&O;bg=at^aU;bR=at^q;cS=at^J;bS=at^I;K=ai^aK;bz=ai^hR;bh=ai^d;gQ=cr^L;gR=cr^Z;cT=bd^by;fn=cO^cP;gS=bd^E;gT=cQ^a5;cU=cQ^bN;cV=cO^bQ;C=ai^b;bA=as^bg;bT=as^bR;gU=cr^k;cr=cQ^k;cQ=bd^k;bd=cO^k;cO=dv^gQ;fo=Y^fn;dz=cq^cV;bU=bh^bn;bV=bz^bn;bW=bn^C;dA=bc^cr;dB=hR^t;fp=d^t;dC=aK^t;t=bz^aQ;eh=I^bH;I=q^bH;q=K^bM;bH=aO^t;hS=(~(ah^aZ)&~bb)^S;aZ=cq^S;cq=(~ee&~bb)^S;ee=((aa^cn)&~bb)^S;cn=(~(as^cN)&~N)^S;cN=dv^S;dv=Y^S;Y=(~cp&~N)^S;cp=A^eh;S=as^eh;ei=A^I;A=as^I;jm=fo^V;jn=dz^V;V=cO^y;y=aO^q;in=bb^hS;io=N^aZ;ip=bb^cq;iq=bb^ee;ir=N^cn;jo=bb^cN;jp=N^dv;jq=fo^dc;fo=cO^dc;cO=dz^dU;dz=as^cp;ej=aU^b_;aU=J^b_;J=bh^dx;b_=cs^v;ek=gP^v;el=aJ^v;em=cR^v;en=fm^v;hT=a1^v;fq=X^v;fr=bf^v;eo=cN^fo;jr=A^dd;is=aZ^cO;ct=as^aU;P=C^a8;ep=bc^bd^r;r=bS^a6;bc=bA^a6;bX=bT^a6;cW=bR^a6;cu=cS^a6;a6=O^b_;fs=O^hT;hU=cR^gS^aT;gV=gT^aT;js=fq^eo;gW=bL^is;gX=ek^is;eq=aO^P;jt=by^a1^eU;by=Z^cs^eU;Z=aa^ep;eU=ca^ep;gY=dA^m;m=d^aR;d=b^aR;b=hR^aR;s=aK^aR;aK=ah^r;aR=ah^bc;dD=aa^bc;bi=ah^bX;gZ=aa^bX;bY=ah^cW;bZ=ah^cu;dE=aa^cu;it=O^hU;hV=em^hU;g0=aJ^gV;iu=v^gV;gV=H^gX;cX=bN^dl;bN=bQ^gP^dl;gP=jp^bO;bQ=fr^bO;bO=ca^Z;dl=dA^i;dA=fq^ea;i=dx^m;aL=a8^d;aM=aQ^b;aN=bM^s;bB=n^aK;ft=f^aK;cY=as^aR;b0=f^aR;er=as^dD;cv=aa^bi;bC=n^bi;dF=f^bi;fu=f^bY;dG=as^bZ;cw=aa^bZ;dH=as^dE;es=gR^cs^bs;cs=bf^fn^cc;ju=ip^hV;jv=H^g0;g1=bL^iu;g2=fm^cX;fv=a5^aJ^cf;aJ=cP^bf^cf;bf=ek^p;cP=el^p;cf=fr^p;a5=gV^p;iv=ca^dl;ca=em^e_;g3=O^dA;et=aO^i;cZ=aa^bB;g4=ah^cY;hW=f^cY;fw=aa^b0;eu=g^b0;cx=ah^er;bj=as^cv;b1=as^bC;iw=aa^dF;ev=g^dF;fx=g^fu;c0=aa^dG;ew=f^dG;ex=f^cw;ey=aa^dH;hX=cT^a1^ce;a1=fm^cU^ce;fm=j^es;g5=O^es;ez=b_^es;jw=H^cs;jx=e3^ju;jy=p^jv;jz=v^Y^cX;cX=E^cR^cJ;cR=L^X^cJ;X=Y^cg;L=en^cg;cg=aa^iv;cJ=ea^g3;E=n^cZ;v=g^hW;eA=aa^eu;hY=f^cx;g6=ah^bj;hZ=f^bj;fy=aa^ev;h0=aa^ew;h1=as^ew;fz=g^ew;fA=g^ex;jA=O^hX;eB=hT^hX;g7=en^a1;jB=H^a1;jC=ee^ez;jD=iq^ez;jE=p^jw;jF=iv^jz;eC=e3^it^cX;e3=cn^el^fv;g8=aO^cs^cf;aO=eo^cJ;bD=as^E;g9=f^E;fB=as^eA;fC=g^hZ;fD=g^h0;fE=g^h1;jG=hS^eB;jH=in^eB;jI=Y^g7;g_=bL^g7;g7=p^jB;bL=by^d3^g5;fF=aa^eC;jJ=U^eC;jK=cg^e3;cy=aa^bD;dI=f^bD;dJ=g^g9;fG=aa^bL;jL=U^bL;jM=U^fF;cz=n^cy;fH=f^cy;f=as^dJ;fI=aa^dJ;jN=U^fG;U=g^fH;aV=aP&~bg;ha=e&(n^cY);b2=bA&aP;c1=e&~(n^aR);b3=aP&~cS;b4=G&~(n^bZ);bk=(as^cS)&aP;cS=G&(n^dG);c2=~e&(bA^be);bA=cx&~bz;cx=~e&~(bg^be);bg=c0&~bh;be=~(n^c0)&~G;c3=~cw&~bh;hb=(n^cw)&~G;\
cA=~aP&~bR;bR=~bY&~K;bY=~F&~b1;bl=bT&~aP;bT=bi&~K;bi=~F&bC;bC=~aP&~bS;dK=aK&~C;aK=~h&bB;bB=(as^bS)&~aP;bS=~cy&~C;aP=~h&~cz;dL=cv&~K;dM=~bj&~K;bj=(aa^b1)&F;b1=~bD&~C;c4=(aa^cz)&h;cz=E&~C;E=~cZ&h;cZ=~g4&t;c5=bc&t;fJ=cu&~i;c6=~ey&~i;fK=dD&t;fL=~er&t;eD=~dH&~i;c7=dE&~i;dN=cW&q;hc=~bX&q;hd=~r&~P;he=(ah^cy)&~P;cy=g6&q;hf=(ah^bD)&~P;bD=~(aa^r)&~P;r=bl^(~(n^cv)&F);cv=bl^bi;n=bB^c4;hg=bC^aK;hh=bC^E;hi=cA^bj;hj=aV^cx;fM=bB^aP;hk=cA^bY;c8=bk^be;hl=b2^c1;fN=b3^hb;c9=b2^c2;hm=b3^b4;fO=bk^cS;hn=aV^ha;ho=aV^k;hp=bB^k;bB=bk^k;hq=bl^k;fP=b3^k;fQ=bC^k;bC=b2^k;fR=cA^k;k=dL^r;hr=bT^cv;hs=b1^n;ht=dK^hg;hu=cz^hh;c_=dM^hi;hv=bS^fM;fS=bR^hk;dO=aV^dB;aV=b2^dB;b2=bk^fp;bk=b3^fp;b3=bl^dC;bl=cA^dC;cA=(dG&~bh)^l;dC=dK^l;dK=b1^l;b1=(cY&~bz)^l;cY=c3^l;fp=bR^l;bR=bg^l;dB=(~bZ&~bh)^l;h2=cz^l;cz=dM^l;dM=(~aR&~bz)^l;hw=(~(aa^aR)&~bz)^l;aR=bA^l;h3=bT^l;bT=bS^l;bS=dL^l;dL=aS^b2;l=aS^bk;aS=bh^cA;jO=C^dK;h4=bz^b1;ix=bh^cY;jP=K^fp;h5=bh^bR;h6=bh^dB;jQ=C^h2;jR=K^cz;iy=bz^dM;iz=bz^hw;iA=bz^aR;jS=C^bT;iB=hr^eS;iC=ht^eS;jT=hu^eh;jU=ht^eh;ht=fS^I;eh=c_^I;I=hd^c;eE=(~gZ&q)^c;eF=fL^c;eG=eD^c;dP=c6^c;dQ=c7^c;eH=he^c;dR=c5^c;eI=bD^c;eJ=cy^c;eK=hc^c;eL=fK^c;eM=hf^c;fT=fJ^c;hx=dN^c;fU=cZ^c;h7=fS^dc;fS=hv^dc;iD=hs^dU;iE=c_^dU;c_=h3^iB;eN=dC^iC;jV=hs^S;hs=hv^S;hv=C^jT;S=C^jU;jW=hr^A;hr=k^A;A=q^eE;hy=t^eF;hz=q^eJ;fV=q^eK;fW=t^eL;eO=bT^fS;iF=hu^dd;hu=k^dd;k=dK^iD;fX=cz^iE;hA=eK^c_;hB=y^c_;jX=I^eN;jY=C^jV;jZ=K^hr;eP=c5^hl^aT;hC=fJ^hm^aT;aT=jP^bn^h7;bn=eH^eO;eQ=h2^iF;fY=bS^hu;j0=eM^k;j1=hz^fX;j2=eJ^fX;hD=y^fX;fX=c3^hb^dy;hb=bg^be^dy;be=I^P;bg=eI^P;dy=eH^P;c3=eM^P;fZ=aV^bc;bc=b3^bX;bX=bl^cW;cW=bk^cu;cu=c8^bs;h8=fL^hj^bs;bs=c6^fO^cc;h9=cZ^hn^cc;cc=dR^eP;h_=fT^hC;j3=eI^eQ;hE=y^fY;y=A^fY;iG=eE^fY;fY=bh^fX;j4=bh^hb;da=ha^bP;ha=eN^be;j5=eQ^bg;j6=eO^dy;j7=k^c3;j8=eP^b;j9=hA^s;f0=aV^dD;aV=b3^gZ;b3=bM^bX;gZ=l^bZ;bZ=bk^dE;bk=eD^cu;eD=c^cu;cu=t^h8;dE=eF^h8;dD=dP^bs;j_=t^h9;ia=fU^h9;hF=ix^fY;hG=h5^j4;dS=b4^a9;b4=c2^bq;c2=cZ^da;cZ=c^da;da=c1^c5^bP;c5=dP^i;c1=dQ^i;bP=eG^i;ka=dC^ft;kb=dM^b0;hH=dR^b0;b0=dO^er;er=aQ^f0;kc=h3^dF;iH=bM^aV;bM=jr^aV;iI=fp^fu;f1=hx^fu;fu=aa^b3;kd=dL^dG;dG=l^cw;l=b2^dH;dH=c9^fK^ce;cw=fN^c7^ce;c7=cS^c6^a9;c6=fJ^dS;fJ=c^dS;dS=fK^b4;fK=c^b4;b4=cx^fL^bq;fL=dR^da;bq=c4^fb;c4=dO^g4;dO=fU^hW;g4=hw^fw;cS=aa^er;a9=bS^iw;ce=aa^iH;dT=h7^iI;eR=q^f1;ke=dL^c0;dL=cY^ex;c0=b2^ey;b2=t^dH;ey=eL^dH;ib=dQ^cw;kf=dP^c7;db=aP^co;aP=hf^bq;hf=c^bq;bq=E^bD^fb;bD=aQ^c4;aQ=t^dO;E=bl^g6;bl=eJ^hZ;g6=f1^dT;fb=dT^eR;dT=eG^h0;hI=fT^h1;hJ=he^db;he=c^db;db=aK^hd^co;hd=dK^hf;aK=aa^bD;co=i^hI;c=dN^bY^fi;dN=bi^hc^fi;hc=dK^dI;bi=eM^dI;dI=cy^bj^aa^fi;cy=dC^I^db;bj=a8^jY^hd;fi=bT^fH;bY=eH^fH;fH=cx^bA^a2^bD;cx=S^cy;bA=aa^bj;a2=aa^cx;hK=a8^cx;hL=a8^a2;a8=(~(bm^g8)&a)^~ad;f2=(~(fn^bG)&bd)^au;fn=(g1&~a)^ad;f3=(~(bE^gT^bG)&cr)^au;gT=((bV^ia)&a)^ad;f4=((hn^ej)&ho)^au;hn=(~(bV^cc)&~a)^~ad;f5=((hl^bE^ej)&bC)^au;hl=(eY&ch)^W;ch=(~b5&bv)^~au;kg=(dp&~br)^~W;br=(~gN&dw)^~au;kh=(~(bK^hV)&a)^~ad;f6=((gS^ab^ba)&cQ)^au;gS=((bK^eo)&~a)^ad;f7=((gQ^e1)&gU)^au;gQ=((bU^h_)&a)^ad;f8=(~(hm^bE^ct)&fP)^au;hm=(~(bU^dD)&~a)^~ad;f9=(~(fO^ct)&bB)^au;fO=(gj&bw)^~au;iJ=(a3&D)^~au;ki=(~g_&a)^~ad;f_=((cU^df^bG)&cr)^au;cr=(gW&~a)^ad;cU=((cV^bG^bJ)&bd)^au;bd=((bV^ey)&a)^ad;cV=(~(c9^df^ej)&bC)^au;bC=(~(bV^dE)&~a)^~ad;bV=(~(hj^ej^bJ)&ho)^au;ho=(~dZ&aX)^W;aX=(bI&dw)^~au;hj=(~d1&~ci)^~W;ci=(gK&bv)^~au;ej=(~(bK^ez)&a)^~ad;c9=(~(gR^e1^bJ)&gU)^au;gU=((bK^eB)&~a)^ad;bK=(~(cT^aW^ba)&cQ)^au;cQ=((bU^eD)&a)^ad;cT=((c8^ct^bJ)&bB)^au;bB=(~(bU^ib)&~a)^~ad;bU=((fN^aW^aU)&fP)^au;fP=(~gC&D)^~au;fN=(~e2&bw)^~au;aU=(~(o^a3)&D)^au;a3=(~(o^gj)&bw)^au;gj=(~aT&a)^ad;c8=(~(hk^ei)&fR)^au;hk=((d4^hB)&~a)^~ad;ct=(~(cv^bE^ei)&hq)^au;cv=((b5^cm)&bv)^au;b5=(~(d6^gN)&dw)^au;gN=(~(bW^eN)&a)^ad;bE=((hg^ab^cp)&fQ)^au;hg=((bW^eO)&~a)^~ad;ba=((fM^dz)&hp)^au;fM=(~(o^e2)&bw)^au;e2=(~(o^gC)&D)^au;gC=(~(d4^hE)&a)^ad;D=((r^df^ei)&hq)^au;hq=((d4^hD)&~a)^~ad;r=((hi^ei^bJ)&fR)^au;fR=((bI^d6)&dw)^au;d6=(~(cm^gK)&bv)^au;gK=(~(bW^k)&a)^ad;cm=(~(n^dz^bJ)&hp)^au;hp=((bW^eQ)&~a)^~ad;bW=(~(hh^aW^cp)&fQ)^au;fQ=(g8&a)^~ad;g8=fQ^a;hh=(~cs&H)^z;cs=(~ep&(p^aJ))^p^bQ;cp=(ed&~cf)^~B;cf=((bm^g1)&~a)^ad;g1=cf^~a;aW=(~g0&H)^z;g0=(gY&(p^fv))^~(gs^cP);n=(fc&cP)^B;cP=(~(bH^ia)&a)^ad;dz=cP^a;bJ=(~h9&b)^aM;bv=(~c4&~(t^c2))^~aQ;bI=(~(g^aQ)&v)^~e;aQ=(~(bH^cc)&~a)^~ad;dw=aQ^~a;hi=(~eP&b)^aM;ei=(fZ&~(t^da))^t^hH;df=(eu&~(t^dR))^e;bw=(j_&~b)^~aM;gR=(~c2&c4)^dO;dO=(~v&fU)^e;fU=((t^eP)&~b)^~aM;eP=(~da&~fZ)^~hH;hH=(~eu&~dR)^~e;dR=(iX&a)^ad;da=(ec&x)^~T;ec=(gH&dr)^gA;fZ=(eY&~d_)^W;d_=fZ^eY;eY=((cH^eg)&~a)^~ad;c4=(bp&x)^~T;bp=(~fl&(iN^gI))^~gr;c2=(dp&d9)^~W;d9=c2^dp;dp=((d5^hV)&a)^~ad;e1=dp^a;bG=(~hU&j)^w;kj=(eC&(O^cX))^~(O^ca);kk=(~ef&~(O^em))^u;iK=((d5^eo)&~a)^ad;eo=iK^~a;kl=(~js&j)^w;km=(~fG&(O^cR))^g3;g3=(~fa&cJ)^~u;cJ=((h_^et)&a)^ad;kn=cJ^a;ko=(~hC&m)^~J;kp=(cW&~(i^c6))^~co;kq=(~(g^co)&~fE)^~G;co=((dD^et)&~a)^~ad;kr=co^~a;ks=(~bs&m)^~J;kt=(~c0&~(i^c7))^c5^ew;ku=(~fz&c5)^G;c5=(~(hC^i)&~m)^J;kv=(c6&~cW)^~hI;hI=(fE&fT)^G;fT=(~(bs^i)&~m)^J;c6=(c7&c0)^dP^ew;c0=(fz&~dP)^~G;dP=(~a0&a)^ad;c7=(dt&a7)^dg;dt=(~bu&go)^gl^ge;go=(~d0&gl)^o;gl=(~cj&~a)^~ad;cW=(gx&a7)^dg;gx=((gi^dk)&di)^~(e5^gd);di=(~dn&~e5)^~o;e5=((bm^g_)&a)^~ad;g_=e5^a;gi=(~a1&~H)^~z;a1=(dl&~(p^g2))^~(p^L);dk=(~fg&~(en^p))^~B;iL=((bm^gW)&~a)^ad;gW=iL^~a;bm=(~gX&~H)^~z;gX=(~Z&~(bN^p))^gt^bf;p=(~fd&bf)^B;bf=(~(bH^ey)&a)^ad;kw=bf^a;kx=(~dH&~b)^~aM;ky=(f0&(t^dS))^fW^fw;kz=(~eA&fW)^~e;fW=(~(bH^dE)&~a)^~ad;bH=fW^~a;kA=(~h8&~b)^~aM;kB=(~b0&(t^b4))^~(hy^hY);kC=(~fB&~hy)^e;hy=(b2&b)^aM;kD=(dS&~f0)^~(eL^fw);dS=(eA&eL)^e;eL=(cu&b)^aM;f0=(b4&b0)^eF^hY;b4=(fB&~eF)^~e;eF=(gJ&a)^ad;gJ=(ff&~x)^T;ff=(~gL&~M)^~gz;b0=(~dZ&~d8)^W;d8=b0^~dZ;dZ=(cK&~a)^~ad;cK=(eb&~x)^T;fw=(gG&~bt)^fk;bt=(~d1&d7)^~W;d7=bt^~d1;d1=((d5^ez)&a)^~ad;ez=d1^a;W=(~es&~j)^~w;es=(~bL&~(O^by))^a6^gu;kE=(fe&~a6)^u;a6=((d5^eB)&~a)^ad;eB=a6^~a;d5=(~hX&~j)^~w;kF=(fF&~(O^jt))^~(fs^hP);kG=(fh&fs)^~u;fs=((eD^et)&a)^ad;kH=fs^a;kI=(~bk&~m)^J;kJ=(~l&(hG^bP))^i^dT;kK=(fD&~bP)^~G;bP=((et^ib)&~a)^~ad;et=bP^~a;kL=(~cw&~m)^J;kM=(bZ&(hF^c1))^~(c1^ex);kN=(fA&c1)^G;c1=(~(i^bk)&m)^~J;kO=(~(eG^hG)&l)^dT;dT=(~fD&eG)^G;eG=(~(i^cw)&m)^~J;i=(~(dQ^hF)&~bZ)^~(dQ^ex);hF=(~fA&~dQ)^~G;dQ=(~a_&a)^ad;bZ=(cM&~a7)^~dg;cM=(dV&~dq)^~(gm^hN);dq=(eX&gm)^o;gm=(~cd&~a)^~ad;ex=(cb&~a7)^~dg;cb=(~e8&~dj)^gn^hO;dj=(eZ&~gn)^~o;gn=(~(bF^cj)&a)^~ad;cj=(je&~cE)^~cF;l=(e6&~e9)^~gy;gy=(dn&gp)^~o;gp=(~(bF^a0)&~a)^ad;a0=(ja&~cE)^~cF;e9=(e7&dX)^cl^ge;e7=(d0&~cl)^o;cl=((d4^aT)&a)^ad;aT=cl^a;d4=(~g6&~s)^~aN;e6=(~bX&(q^c))^~eR;hG=(~(g^eR)&~fx)^F;eR=(hB&~a)^~ad;hB=eR^~a;g=(~hA&~s)^~aN;hA=(bc&(q^dN))^fV^dF;kP=(~ev&fV)^~F;kQ=(fb&s)^aN;kR=(c&bX)^f1;c=(fx&~hx)^~F;hx=((c_^fV)&s)^aN;fV=(dN&~bc)^~(eK^dF);dN=(ev&eK)^F;eK=(jE&H)^~z;bc=(aJ&ep)^~bQ;aJ=(~ed&~fr)^B;fr=(jy&H)^~z;bQ=(fv&~gY)^el^gs;fv=(~fc&el)^~B;el=(ij&a)^~ad;gY=(~cL&~x)^T;cL=(~iT&gH)^gA;gH=(~eg&~a)^ad;eg=(gF&~x)^T;gF=(gI&~fl)^~gr;fl=(~(eN^eq)&a)^ad;eN=fl^a;gI=(~jX&~d)^aL;gr=(hK&(P^db))^~(be^ft);gA=(fI&be)^h;be=(~(eO^eq)&~a)^~ad;eO=be^~a;ep=(~bn&~d)^aL;dF=(~bA&(P^hJ))^P^bY;c_=(U&~dy)^~h;dy=(~ha&d)^~aL;f1=(~db&~hK)^~(I^ft);hK=(~fI&~I)^~h;I=(~j6&d)^~aL;db=(~hJ&bA)^bY;bA=(~U&eH)^h;eH=(it&~j)^~w;bY=(cX&~eC)^ca;eC=(ef&~em)^~u;em=(aO&~j)^~w;cX=(cR&fG)^~dA;fG=(fa&fq)^u;fq=(i7&a)^~ad;cR=(jg&cE)^cF;dA=((ah^e8)&e4)^gv^jh;gv=(~eZ&aY)^~o;aY=((bF^a_)&~a)^ad;a_=(jd&cE)^cF;e8=(~ii&bx)^~(ck^hN);bx=(~eX&~ck)^o;ck=(hE&a)^ad;hE=ck^a;e4=(~iG&s)^aN;ca=(aV&~(iG^bM))^A^iw;hJ=(fy&~A)^F;A=(hD&~a)^~ad;hD=A^~a;ft=(~j2&s)^aN;bX=(~E&~(q^dI))^~(q^bl);kS=(fC&hz)^~F;hz=(y&~s)^~aN;kT=(~(y^bM)&~aV)^~(eE^iw);bM=(~fy&~eE)^~F;eE=(j1&~s)^~aN;aV=(~dI&E)^bl;dI=(~fC&eJ)^F;eJ=(~g7&~H)^z;bl=(~g2&~dl)^L;L=(fg&~en)^B;en=(~a5&~H)^z;g2=(~bN&Z)^~(ek^gt);bN=(fd&ek)^~B;ek=(~fj&a)^~ad;fj=(gD&x)^~T;gD=(~gL&~(b9^M))^~gz;gL=(gE&~a)^ad;gE=(~R&x)^~T;gz=(gG&gk)^fk;fk=(~(k^eq)&a)^ad;k=fk^a;gG=(~j0&d)^~aL;gk=(~bj&~(P^aP))^P^bi;M=(~f&c3)^h;c3=(~(eQ^eq)&~a)^~ad;eQ=c3^~a;eq=(~j3&d)^~aL;b9=(hL&~(P^bq))^~(bg^g9);P=(~dJ&~bg)^~h;bg=(~j7&~d)^aL;Z=(aP&bj)^bi;bj=(f&~eM)^~h;eM=(~j5&~d)^aL;bi=(bq&~hL)^~(eI^g9);hL=(dJ&eI)^h;eI=(g5&j)^w;g5=(~by&bL)^~(b_^gu);bL=(~fe&~b_)^~u;b_=(jA&j)^w;by=(~jt&~fF)^hT^hP;fF=(~fh&hT)^u;ob(0,0)=~(((ed&~jp)^~B)|((eU&~jm)^~gP)|a8|((jq&~z)^H)|f2);ob(0,1)=~(((~iv&~(N^jF))^N^X)|((~fg&~(N^Y))^~B)|ki|((jI&z)^~H)|f_);ob(0,2)=~(((~ef&~ip)^u)|((~jJ&(bb^jx))^ip^e_)|kh|(((cq^hV)&~w)^j)|f6);ob(0,3)=~(((jL&(d3^jC))^~(iq^gu))|((fe&~iq)^u)|ej|((jC&w)^~j)|c9);ob(0,4)=~(((~v&~b1)^e)|(((b1^cZ)&~bD)^b1^hW)|gT|(((h4^ia)&aM)^~b)|f4);ob(0,5)=~(((~(hw^fK)&er)^~g4)|((eA&~hw)^e)|bd|(((iz^ey)&~aM)^b)|cV);ob(0,6)=~(((fE&~dB)^G)|((~(dB^fJ)&~gZ)^~(dB^h1))|gQ|(((h6^h_)&~J)^~m)|f8);ob(0,7)=~(((hb&ke)^bR^h0)|((~fD&~bR)^G)|cQ|(((h5^eD)&J)^m)|cT);\
ob(0,8)=~(((v&h4)^~e)|((bD&~(h4^cZ))^h4^hW)|~gT|(((b1^ia)&~aM)^b)|~f4);ob(0,9)=~(((~er&(iz^fK))^~(bz^g4))|((~eA&iz)^~e)|~bd|(((hw^ey)&aM)^~b)|~cV);ob(0,10)=~(((~fE&h6)^~G)|((gZ&(h6^fJ))^~(h6^h1))|~gQ|(((dB^h_)&J)^m)|~f8);ob(0,11)=~(((~ke&~j4)^h5^h0)|((fD&h5)^~G)|~cQ|(((bR^eD)&~J)^~m)|~cT);ob(0,12)=~(hl|((cG&~(dr^ig))^eW)|(((iX^gM)&a)^ad)|((~(iO^ds)&T)^x)|ch);ob(0,13)=~(((~hQ&iW)^~iZ)|ho|((d2&a)^ad)|((~iS&~T)^~x)|aX);ob(0,14)=~(((~d0&gf)^o)|(((Q^dX)&~(iQ^iM))^~(gf^ge))|((jj&a)^ad)|((~(iQ^eS)&~dg)^a7)|fO);ob(0,15)=~(((~(aa^ih)&~(hM^cC^ie^ii))^b6^hN)|((eX&b6)^o)|((jk&a)^ad)|((~(cC^id^dU)&dg)^~a7)|fP);ob(0,16)=~(((fc&ir)^B)|((~cg&(N^jK))^ir^gs)|fn|(((cn^iu)&~z)^H)|f3);ob(0,17)=~(((bO&jn)^~(io^gt))|((~fd&io)^B)|cr|((cO&z)^~H)|cU);ob(0,18)=~(((~fa&jo)^~u)|((jN&~V)^~(jo^ea))|gS|((fo&~w)^j)|f7);ob(0,19)=~(((~jM&~(i4^jG))^in^hP)|((fh&in)^~u)|gU|((jG&w)^~j)|bK);ob(0,20)=~(((~eu&dM)^~e)|(((dM^fL)&cS)^~kb)|hn|(((iy^cc)&aM)^~b)|f5);ob(0,21)=~(((~aK&~(ai^fH))^aR^hY)|((fB&aR)^~e)|bC|(((iA^dE)&~aM)^b)|bV);ob(0,22)=~(((fz&cA)^~G)|((~(cA^kf)&kd)^cA^ew)|hm|(((aS^dD)&~J)^~m)|f9);ob(0,23)=~(((fX&~dG)^~dL)|((~fA&cY)^~G)|bB|(((ix^ib)&J)^m)|bU);ob(0,24)=~(((eu&~iy)^e)|((~cS&~(iy^fL))^~(bz^kb))|~hn|(((dM^cc)&~aM)^b)|~f5);ob(0,25)=~(((aK&~(hR^fH))^iA^hY)|((~fB&~iA)^e)|~bC|(((aR^dE)&aM)^~b)|~bV);ob(0,26)=~(((~fz&~aS)^G)|((~kd&(aS^kf))^aS^ew)|~hm|(((cA^dD)&J)^m)|~f9);ob(0,27)=~(((dG&~fY)^~(bh^dL))|((fA&~ix)^G)|~bB|(((cY^ib)&~J)^~m)|~bU);ob(0,28)=~(kg|((~im&~(iN^il))^~iV)|((~(cH^ji)&~a)^~ad)|((~(e0^eS)&T)^x)|br);ob(0,29)=~(((gB&~iR)^jf)|hj|((~cB&~a)^~ad)|((~eV&~T)^~x)|ci);ob(0,30)=~(((~dn&~cI)^~o)|((~ih&(eT^cI^dW))^cI^gd)|((~jl&~a)^~ad)|((~(ga^ic^dc)&~dg)^a7)|iJ);ob(0,31)=~((((ah^dm)&(iP^iM))^~(cD^hO))|((eZ&~cD)^~o)|((~(cd^gO)&~a)^~ad)|((~(iP^dd)&dg)^~a7)|fN);ob(1,0)=~(((dn&~gc)^~o)|((~jb&~(ah^ih))^~bo)|((~(bF^jl)&a)^~ad)|((~(i_^jb)&cF)^cE)|aU);ob(1,1)=~(((dm&~i0)^jh)|((~eZ&~dh)^~o)|(((i7^gO)&a)^~ad)|((~(i0^jc)&~cF)^~cE)|fM);ob(1,2)=~(hl|(((iT^ig)&cG)^eW)|(((ij^gM)&a)^~ad)|((ds&~T)^~x)|cv);ob(1,3)=~(((~hQ&i3)^~iZ)|ho|((~(cH^d2)&a)^~ad)|(((dY^gh)&T)^x)|fR);ob(1,4)=~(((fx&fp)^~F)|((~b3&~(K^ht))^iI)|gj|(((K^h7)&~aN)^s)|c8);ob(1,5)=~(((iH&~jZ)^~a9)|((~fy&bS)^~F)|gC|(((jr^jZ)&aN)^~s)|D);ob(1,6)=~(((~fI&dC)^~h)|((cy&S)^~ka)|gN|(((C^iC)&aL)^d)|bE);ob(1,7)=~(((~hd&jY)^hc)|((f&dK)^~h)|gK|(((C^iD)&~aL)^~d)|cm);ob(1,8)=~(((~fx&~jP)^F)|((b3&~ht)^K^iI)|~gj|((h7&aN)^~s)|~c8);ob(1,9)=~(((~iH&~hr)^~(K^a9))|((fy&~(K^bS))^F)|~gC|((hu&~aN)^s)|~D);ob(1,10)=~(((fI&~(C^dC))^h)|((cx&jU)^~(C^ka))|~gN|((iC&~aL)^~d)|~bE);ob(1,11)=~((((jO^hf)&jV)^C^hc)|((~f&~jO)^h)|~gK|((iD&aL)^d)|~cm);ob(1,12)=~(((~ed&dv)^B)|((~eU&~(N^jm))^~(N^gP))|~a8|(((N^jq)&z)^~H)|~f2);ob(1,13)=~(((jz&~jF)^X)|((fg&Y)^B)|~ki|(((N^jI)&~z)^H)|~f_);ob(1,14)=~(((ef&cq)^~u)|((jJ&jx)^cq^e_)|~kh|((ju&w)^~j)|~f6);ob(1,15)=~(((~jL&(d3^jD))^~(ee^gu))|((~fe&ee)^~u)|~ej|((jD&~w)^j)|~c9);ob(1,16)=~(((d0&b8)^o)|((~i1&(Q^bu))^b8^ge)|(((bF^jj)&~a)^ad)|((~(i1^i6)&cF)^cE)|a3);ob(1,17)=~(((~(Q^dV)&~i2)^~(de^hN))|((~eX&de)^o)|((~(bF^jk)&~a)^ad)|((~(i2^i9)&~cF)^~cE)|e2);ob(1,18)=~(kg|((~il&~im)^~iV)|((ji&~a)^ad)|((~(iU^ik)&~T)^~x)|b5);ob(1,19)=~(((gB&~a4)^jf)|hj|((~(b7^cB)&~a)^ad)|((~(eV^iO)&T)^x)|d6);ob(1,20)=~(((ev&~h3)^F)|((ce&(K^jW))^~kc)|hk|(((K^iB)&~aN)^s)|ct);ob(1,21)=~(((~fu&(K^eh))^cz^hZ)|((~fC&~cz)^F)|hq|(((K^iE)&aN)^~s)|r);ob(1,22)=~(((~U&~bT)^h)|(((bT^he)&~(C^hs))^fi)|hg|(((C^fS)&aL)^d)|ba);ob(1,23)=~(((~(hv^a2)&~hv)^~(h2^g9))|((dJ&~h2)^h)|hp|(((C^iF)&~aL)^~d)|bW);ob(1,24)=~(((~ev&(K^h3))^~F)|((~ce&jW)^~(K^kc))|~hk|((iB&aN)^~s)|~ct);ob(1,25)=~(((fu&eh)^jR^hZ)|((fC&jR)^~F)|~hq|((iE&~aN)^s)|~r);ob(1,26)=~(((U&jS)^~h)|((~(jS^he)&~hs)^C^fi)|~hg|((fS&~aL)^~d)|~ba);ob(1,27)=~(((a2&~jT)^~(jQ^g9))|((~dJ&jQ)^~h)|~hp|((iF&aL)^d)|~bW);ob(1,28)=~(((~fc&~cn)^~B)|((~e3&jK)^cn^gs)|~fn|(((ir^iu)&z)^~H)|~f3);ob(1,29)=~(((~bO&(N^jn))^~(aZ^gt))|((fd&~aZ)^~B)|~cr|(((io^is)&~z)^H)|~cU);ob(1,30)=~(((fa&~cN)^u)|((~jN&~(bb^V))^~(cN^ea))|~gS|(((bb^fo)&w)^~j)|~f7);ob(1,31)=~(((jM&~(i4^jH))^hS^hP)|((~fh&~hS)^u)|~gU|((jH&~w)^j)|~bK);ob(2,0)=~((cp^ed)|(hh^jw)|cs|fQ|f2);ob(2,1)=~((gi^~jB)|a1|(dk^~fg)|e5|f_);ob(2,2)=~((kk^~ef)|kj|(bG^j^hU)|dp|f6);ob(2,3)=~(es|(kE^fe)|(W^~fm)|d1|c9);ob(2,4)=~((dO^~v)|(bw^b^j_)|gR|cP|f4);ob(2,5)=~((hy^~(b^b2))|kD|(dS^eA)|bf|cV);ob(2,6)=~((hI^fE)|kv|(c5^~(dx^hC))|cJ|f8);ob(2,7)=~(kO|(dT^~fD)|(c1^dx^bk)|fs|cT);ob(2,8)=~((bI^v)|(bJ^b^h9)|bv|~cP|~f4);ob(2,9)=~((kx^~(b^dH))|ky|(kz^~eA)|~bf|~cV);ob(2,10)=~((kq^~fE)|kp|(ko^hC^m)|~cJ|~f8);ob(2,11)=~(kJ|(kK^fD)|(kI^~(m^bk))|~fs|~cT);ob(2,12)=~(d_|(da^~gg)|ec|dR|ch);ob(2,13)=~((gJ^gb)|ff|d8|eF|aX);ob(2,14)=~((go^~d0)|dt|(c7^~iY)|dP|fO);ob(2,15)=~(cM|(dq^eX)|(bZ^gw)|dQ|fP);ob(2,16)=~((n^fc)|g0|(aW^jv)|cf|f3);ob(2,17)=~(gX|(p^~fd)|(bm^~gV)|iL|cU);ob(2,18)=~((g3^~fa)|(kl^j^js)|km|iK|f7);ob(2,19)=~((d5^~(j^hX))|kF|(kG^fh)|a6|bK);ob(2,20)=~((hH^~eu)|eP|(fU^t^j8)|aQ|f5);ob(2,21)=~(f0|(b4^fB)|(eL^~(b^cu))|fW|bV);ob(2,22)=~((c0^fz)|(fT^~(dx^bs))|c6|co|f9);ob(2,23)=~((eG^dx^cw)|i|(hF^~fA)|bP|bU);ob(2,24)=~((df^eu)|ei|(hi^j8)|~aQ|~f5);ob(2,25)=~(kB|(kC^~fB)|(kA^~(b^h8))|~fW|~bV);ob(2,26)=~((ku^~fz)|(ks^m^bs)|kt|~co|~f9);ob(2,27)=~((kL^~(m^cw))|kM|(kN^fA)|~bP|~bU);ob(2,28)=~(d9|bp|(c4^~du)|eY|br);ob(2,29)=~(fw|d7|(cK^x^eb)|dZ|ci);ob(2,30)=~((di^~dn)|(cW^~gq)|gx|gl|iJ);ob(2,31)=~((ex^i8)|cb|(dj^eZ)|gm|fN);ob(3,0)=~((gy^dn)|l|gn|cj|aU);ob(3,1)=~(dA|(gv^~eZ)|fq|cR|fM);ob(3,2)=~((gY^~i5)|d_|cL|el|cv);ob(3,3)=~(gD|(fj^~gh)|d8|ek|fR);ob(3,4)=~((c^fx)|(kQ^~(s^fb))|kR|cl|c8);ob(3,5)=~((hz^s^y)|kT|(bM^~fy)|ck|D);ob(3,6)=~((hK^~fI)|f1|(dy^d^ha)|fl|bE);ob(3,7)=~(Z|(bj^f)|(bg^~(d^j7))|fk|cm);ob(3,8)=~((hG^~fx)|(d4^~(s^g6))|e6|~cl|~c8);ob(3,9)=~((e4^s^iG)|ca|(hJ^fy)|~ck|~D);ob(3,10)=~((gA^fI)|gr|(gI^~(jX^d))|~fl|~bE);ob(3,11)=~(gk|(M^~f)|(gG^j0^d)|~fk|~cm);ob(3,12)=~((aJ^~ed)|bc|~fQ|eK|~f2);ob(3,13)=~(bl|(L^fg)|~e5|eJ|~f_);ob(3,14)=~((eC^ef)|bY|(eH^j^it)|~dp|~f6);ob(3,15)=~(g5|(bL^~fe)|(eI^~(O^fm))|~d1|~c9);ob(3,16)=~((e7^d0)|e9|gp|a0|a3);ob(3,17)=~(e8|(bx^~eX)|aY|a_|e2);ob(3,18)=~(d9|(eg^ik)|gF|gH|b5);ob(3,19)=~(gz|(gE^x^R)|d7|gL|d6);ob(3,20)=~((dN^ev)|fV|(hx^~(q^j9))|eR|ct);ob(3,21)=~(aV|(dI^~fC)|(eE^j1^s)|A|r);ob(3,22)=~((bA^~U)|(I^d^j6)|db|be|ba);ob(3,23)=~((eM^~(d^j5))|bi|(hL^dJ)|c3|bW);ob(3,24)=~((kP^~ev)|hA|(g^~j9)|~eR|~ct);ob(3,25)=~(bX|(kS^fC)|(ft^j2^s)|~A|~r);ob(3,26)=~((c_^U)|(ep^~(bn^d))|dF|~be|~ba);ob(3,27)=~((eq^d^j3)|b9|(P^~dJ)|~c3|~bW);ob(3,28)=~((fv^~fc)|bQ|~cf|fr|~f3);ob(3,29)=~(g2|(bN^fd)|~iL|en|~cU);ob(3,30)=~((fG^fa)|(em^j^aO)|cX|~iK|~f7);ob(3,31)=~((b_^~(j^jA))|by|(fF^~fh)|~a6|~bK);ob(4,0)=~(cp|~cs|hh|f2|g8);ob(4,1)=~(~a1|dk|gi|f_|g_);ob(4,2)=~(kk|~kj|bG|f6|e1);ob(4,3)=~(~es|kE|W|c9|ez);ob(4,4)=~(dO|~gR|bw|f4|dz);ob(4,5)=~(~kD|dS|hy|cV|kw);ob(4,6)=~(hI|~kv|c5|f8|kn);ob(4,7)=~(~kO|dT|c1|cT|kH);ob(4,8)=~(bI|~bv|bJ|~f4|~dz);ob(4,9)=~(~ky|kz|kx|~cV|~kw);ob(4,10)=~(kq|~kp|ko|~f8|~kn);ob(4,11)=~(~kJ|kK|kI|~cT|~kH);ob(4,12)=~(fZ|~ec|da|ch|(dR^a));ob(4,13)=~(~ff|b0|gJ|aX|(eF^a));ob(4,14)=~(go|~dt|c7|fO|(dP^a));ob(4,15)=~(~cM|dq|bZ|fP|(dQ^a));ob(4,16)=~(n|~g0|aW|f3|g1);ob(4,17)=~(~gX|p|bm|cU|gW);ob(4,18)=~(g3|~km|kl|f7|eo);ob(4,19)=~(~kF|kG|d5|bK|eB);ob(4,20)=~(hH|~eP|fU|f5|dw);ob(4,21)=~(~f0|b4|eL|bV|bH);ob(4,22)=~(c0|~c6|fT|f9|kr);ob(4,23)=~(~i|hF|eG|bU|et);ob(4,24)=~(df|~ei|hi|~f5|~dw);ob(4,25)=~(~kB|kC|kA|~bV|~bH);ob(4,26)=~(ku|~kt|ks|~f9|~kr);ob(4,27)=~(~kM|kN|kL|~bU|~et);ob(4,28)=~(c2|~bp|c4|br|(eY^~a));ob(4,29)=~(~fw|bt|cK|ci|(dZ^~a));ob(4,30)=~(di|~gx|cW|iJ|(gl^~a));ob(4,31)=~(~cb|dj|ex|fN|(gm^~a));ob(5,0)=~((cj^je)|gy|~l|aU|(gn^a));ob(5,1)=~(~dA|gv|(cR^jg)|fM|(fq^a));ob(5,2)=~(fZ|~cL|gY|cv|(el^a));ob(5,3)=~(~gD|b0|fj|fR|(ek^a));ob(5,4)=~(c|~kR|kQ|c8|aT);ob(5,5)=~(~kT|bM|hz|D|hE);ob(5,6)=~(hK|~f1|dy|bE|eN);ob(5,7)=~(~Z|bj|bg|cm|k);ob(5,8)=~(hG|~e6|d4|~c8|~aT);ob(5,9)=~(~ca|hJ|e4|~D|~hE);ob(5,10)=~(gA|~gr|gI|~bE|~eN);ob(5,11)=~(~gk|M|gG|~cm|~k);ob(5,12)=~(aJ|(eK^jE)|~bc|~f2|~g8);ob(5,13)=~((eJ^~g7)|~bl|L|~f_|~g_);ob(5,14)=~(eC|~bY|eH|~f6|~e1);ob(5,15)=~(~g5|bL|eI|~c9|~ez);ob(5,16)=~((a0^ja)|e7|~e9|a3|(gp^~a));ob(5,17)=~(~e8|(a_^jd)|bx|e2|(aY^~a));ob(5,18)=~(c2|~gF|eg|b5|(gH^~a));ob(5,19)=~(~gz|bt|gE|d6|(gL^~a));ob(5,20)=~(dN|~fV|hx|ct|hB);ob(5,21)=~(~aV|dI|eE|r|hD);ob(5,22)=~(bA|~db|I|ba|eO);ob(5,23)=~(~bi|hL|eM|bW|eQ);ob(5,24)=~(kP|~hA|g|~ct|~hB);ob(5,25)=~(~bX|kS|ft|~r|~hD);ob(5,26)=~(c_|~dF|ep|~ba|~eO);ob(5,27)=~(~b9|P|eq|~bW|~eQ);ob(5,28)=~(fv|~bQ|(fr^jy)|~f3|~g1);ob(5,29)=~(~g2|bN|(en^~a5)|~cU|~gW);ob(5,30)=~(fG|~cX|em|~f7|~eo);ob(5,31)=~(~by|fF|b_|~bK|~eB);}while(0)
#endif
#ifndef sw
#define sw 
#define w_ 6u
#define zn 2015u
#define zr 638u
#define zQ 768u
#define zq 3421u
#define ru(ob)\
do{u16 F,cx,a,G,dh,c,e,a8,b,bH,bo,ev,f,O,b1,X,h,cy,m,a9,b2,a_,dO,bp,d,bI,bq,q,br,bs,g,bt,fR,bu,b3,ew,P,Y,aS,Q,dP,bJ,cz,ba,a1,bb,bK,di,fS,bv,Z,b4,a2,H,b5,aJ,n,bc,cA,b6,i,dQ,dR,I,bL,r,R,b7,S,aT,cB,M,o,v,ex,a3,bw,cC,b8,w,x,bM,bx,y,b9,b_,fT,aK,ca,fU,z,dS,aU,cD,by,cb,bN,cc,bd,dT,dU,a4,dj,fV,dV,h8,bO,fW,ey,fX,ez,dW,cd,fY,h9,h_,bz,hK,dX,ia,eA,cE,fZ,cF,ib,eB,eC,eD,p,dY,i9,cG,bP,cH,f0,aL,j,eE,dk,f1,dl,dZ,be,bA,f2,cI,eF,dm,dn,bQ,eG,dp,cJ,ic,eH,cK,bB,N,dq,eI,cL,f3,bf,ce,f4,f5,dr,bC,bg,ds,dt,aM,aV,id,du,eJ,aN,cM,dv,A,cN,cO,hL,J,dw,aW,hM,d0,d1,i_,bh,bR,bD,bi,cf,f6,f7,eK,bS,a5,B,s,d2,f8,d3,eL,eM,eN,eO,eP,bj,f9,cg,dx,d4,eQ,eR,f_,C,T,D,eS,ie,ig,ja,jb,eT,hN,ih,cP,d5,d6,jc,jd,je,ii,jf,ga,gb,t,jg,gc,ij,jh,ji,jj,jk,d7,ik,d8,il,gd,eU,jl,ge,d9,dy,im,d_,eV,jm,cQ,jn,cR,jo,jp,jq,in,jr,cS,js,gf,io,jt,ju,gg,jv,eW,ea,cT,eX,ip,gh,gi,jw,gj,eY,bE,gk,jx,eZ,e0,iq,ir,jy,cU,is,jz,jA,jB,jC,jD,jE,jF,jG,jH,it,jI,iu,jJ,jK,jL,jM,cV,e1,e2,k,ch,cW,gl,e3,gm,bT,bU,E,bV,U,l,bk,e4,eb,ec,gn,go,e5,e6,e7,gp,dz,ed,cX,dA,dB,gq,dC,cY,aX,bW,bF,gr,hO,ci,gs,ee,aO,hP,iv,iw,ix,iy,jN,cZ,iz,aY,e8,cj,bX,e9,ef,V,eg,e_,bl,eh,hQ,iA,gt,iB,gu,fa,jO,gv,K,W,jP,hR,iC,u,jQ,iD,jR,jS,iE,ck,hS,L,dD,bY,dE,bm,fb,bn,dF,aZ,cl,gw,cm,jT,gx,jU,gy,aP,aQ,cn,fc,jV,jW,gz,c0,iF,iG,jX,jY,gA,c1,hT,fd,fe,c2,hU,dG,c3,ei,a0,co,gB,jZ,gC,j0,gD,j1,j2,iH,gE,j3,j4,j5,j6,c4,gF,gG,ff,fg,fh,a6,ej,ek,dH,fi,gH,gI,j7,j8,iI,j9,el,c5,em,fj,en,hV,gJ,fk,gK,fl,cp,fm,fn,eo,fo,hW,fp,gL,iJ,gM,aR,gN,j_,fq,ka,a7,dI,c6,cq,c7,c8,gO,ep,gP,dJ,cr,gQ,cs,bG,gR,gS,gT,gU,gV,gW,kb,fr,gX,kc,fs,gY,gZ,ft,g0,g1,g2,c9,g3,g4,g5,g6,fu,g7,g8,fv,fw,fx,g9,g_,fy,c_,ha,hb,dK,dL,hc,eq,er,fz,es,hd,iK,hX,iL,hY,hZ,h0,he,h1,iM,kd,ke,fA,da,ct,cu,cv,db,cw,fB,dc,dd,fC,hf,h2,iN,iO,iP,iQ,iR,fD,dM,et,bZ,eu,hg,hh,de,fE,df,iS,hi,kf,hj,h3,fF,kg,fG,hk,iT,kh,hl,hm,hn,ki,ho,hp,h4,dN,fH,hq,hr,h5,hs,iU,kj,kk,kl,ht,hu,fI,km,iV,iW,h6,hv,h7,b0,iX,kn,hw,iY,hx,ko,hy,kp,kq,kr,ks,fJ,iZ,i0,hz,hA,hB,i1,kt,ku,hC,hD,kv,kw,fK,kx,ky,fL,hE,hF,kz,hG,kA,kB,kC,hH,hI,kD,fM,kE,dg,hJ,kF,kG,i2,kH,kI,kJ,kK,kL,kM,kN,kO,kP,i3,i4,i5,kQ,kR,kS,kT,kU,kV,fN,kW,kX,kY,kZ,k0,k1,k2,k3,k4,k5,k6,k7,fO,i6,i7,i8,k8,k9,k_,la,fP,lb,lc,ld,le,lf,lg,lh,li,lj,lk,ll,lm,fQ;F=at^aw;cx=aw^ax;a=ad^aA;G=ap^aq;dh=aa^ab;c=at^au;e=ai^ap;a8=aa^aA;b=ai^an;bH=aj^aw;bo=ad^ao;ev=ab^as;f=an^ao;O=av^F;b1=as^dh;X=av^ay^aA;h=au^O;cy=au^aj^G;m=cx^ac^G;G=ax^X;a9=a8^X;b2=c^h;a_=a8^G;dO=ah^G;bp=dh^a9;d=ai^ao^aA^bH;bI=ax^b^cy;bq=ap^a_;q=av^d;br=ai^at^ac^cy;cy=aw^bI;bs=G^bq;g=cx^bq;bt=ab^br;fR=m^cy;bu=ax^g;b3=ah^g;ew=~ah&~ai;P=~aw&~ax;Y=~av&~aw;aS=~ah&~G;G=~a_&~as;Q=~ah&X;dP=a9&~as;a9=aa&ab;bJ=ai^Q;cz=at^dP;ba=av^Y;a1=at^G;bb=ai^aS;bK=ax^Y;di=ah^ew;fS=aw^aS;bv=as^a9;Z=ah^bJ;b4=aw^bJ;a2=as^cz;H=as^a1;b5=aw^Z;aJ=ai^b4;n=P^X;bc=b4^X;cA=X^b5;b6=Q^b5;Q=a9^m;i=G^m;G=a8^n;dQ=ax^n;dR=aw^n;I=aw^bc;bL=aw^cA;r=aS^b6;R=ab^b6;b7=dP^Q;S=ba^Q;Q=bv^i;aT=ax^dR;cB=H^a_;a_=bb^dO;M=a2^bp;o=di^d;v=dO^r;ex=H^R;a3=a2^R;bw=av^R;cC=Y^bI;b8=ah^aT;w=P^bq;bq=as^cB;x=av^o;bM=bJ^q;bx=bb^q;y=Z^q;b9=ah^ex;b_=as^a3;fT=aa^a3;aK=a9^br;ca=cx^b8;fU=a^b8;z=P^g;P=I^x;dS=a_^x;aU=as^b9;cD=b^b9;by=ah^b_;cb=as^fT;bN=ah^fT;cc=dh^aK;bd=au^ab^cC;dT=cx^fU;dU=bL^ew^bs;a4=ah^P;dj=aa^aU;fV=b^aU;dV=aa^cD;h8=f^cD;bO=as^by;fW=b^by;ey=ah^cb;fX=b^bN;ez=av^bH^aK;dW=bo^a4;cd=as^dj;fY=b^dj;h9=f^fV;h_=f^dV;bz=e^bO;hK=b^bO;dX=f^fW;ia=b^ey;eA=f^fX;cE=aS^ez;aS=Y^bd^dU;fZ=ah^cd;cF=e^cd;ib=f^fY;eB=f^hK;eC=aa^dX;eD=aJ^b3^aS;p=aa^aS;dY=fS^eD;i9=b3^p;cG=aa^dY;bP=ab^bq^dY;cH=n^r^cG;f0=as^bP;aL=dQ^cH;j=dR^aL;eE=~ah&aT;dk=(a8^aT)&~as;aT=ax&~Y;Y=~F&~a1;f1=aU&~bb;dl=bu&~(e^aU);aU=H&~F;H=bu&(e^b9);dZ=~ah&n;be=G&~as;bA=~F&~cz;cz=~by&~bJ;f2=g&(as^bz);cI=a2&~F;a2=bO&~bJ;eF=g&~bz;bz=~cF&~bu;dm=dj&~bb;dn=(as^cF)&~bu;cF=bN&~bJ;bQ=~g&M;eG=~ey&~bJ;bJ=~g&~(as^M);M=ba&~cx;ba=~(a1^R)&~a_;a1=ex&~a_;ex=b_&bL;cx=~a3&bL;dp=fZ&~a_;cJ=~(ah^dj)&~a_;dj=~fT&bL;a_=cb&bL;bL=~a3&I;ic=b_&I;eH=cb&I;cK=~fT&I;I=at^be;bB=at^dk;N=ai^eE;dq=cI^bQ;eI=bA^bJ;cL=Y^dn;f3=cI^eF;bf=Y^dl;ce=bA^f2;f4=dn^cJ;dn=dl^ba;dl=H^a1;f5=bz^dp;dr=aw^dZ;bC=aU^H;H=as^I;bg=as^bB;ds=Y^c;Y=aU^c;dt=bA^c;bA=cI^c;cI=dP^ce;aM=aT^X;aV=dt^aJ;id=bA^aJ;aJ=M^n;n=bK^aM;du=ah^aM;eJ=m^ab^cI;m=dZ^b6;aN=eE^b6;b6=bf^i;cM=bK^aJ;dv=ah^aJ;A=N^dQ;cN=b2^n;cO=ah^n;hL=a^du;J=dR^m;dw=bg^R;aW=H^R;R=be^bI;be=dk^bI;dk=eI^b7;bI=aU^bz^Q;bz=bC^ev^i;i=b2^cM;b2=a^dv;aU=Y^cB;hM=a^cO;d0=aT^hL;d1=bo^J;i_=id^a3;a3=as^dw;bh=ah^dw;bR=aa^dw;bD=as^aW;bi=ah^aW;cf=ce^br;ce=as^R;f6=as^be;f7=f3^bv^b7;eK=dq^b1^b7;b7=cL^b1^Q;Q=bK^i;bS=ah^i;a5=N^b8;B=cM^bs;s=cN^bs;d2=ds^bq;f8=ax^d0;d3=a2^bM;eL=cF^bM;eM=eG^bM;eN=cz^bM;bM=f1^bx;eO=(~cd&~bb)^bx;cd=(~b9&~bb)^bx;b9=dm^bx;bx=(~by&Z)^y;by=(bN&Z)^y;bN=(bO&Z)^y;bb=(~ey&Z)^y;ey=aV^b_;b_=X^i_;y=ah^a3;Z=e^bh;eP=b^bh;bj=ah^bR;f9=aa^bD;cg=aa^bi;dx=b^bi;d4=dq^aK;dq=dm^cL^aK;dm=f1^bf^bt;bf=f3^bt;f3=di^cf;f1=cz^cf;eQ=be^fR;eR=ce^fR;f_=bI^b7;C=bs^Q;bs=a^bS;T=J^ca;D=bK^s;eS=aU^d2;ie=eH^P;ig=cK^P;ja=bL^P;jb=ic^P;eT=a1^dS;a1=cJ^dS;cJ=ba^dS;ba=dp^dS;dp=P^bx;P=cd^cD;cD=aa^b_;dS=aV^cb;aV=aa^y;cb=b^y;hN=b^bj;ih=b^cg;cP=as^dx;d5=f^dx;d6=eI^cc;jc=di^d4;jd=cF^d4;je=v^dq;ii=v^dm;jf=di^bf;ga=a2^bf;bf=i^bd;a2=cN^bd;bd=bv^eQ;gb=bv^eR;t=dR^T;jg=cf^dU;cf=bb^ie;gc=by^ig;ij=bN^ja;jh=cx^a4;ji=a_^a4;jj=ex^a4;jk=dj^a4;d7=cd^eT;ik=b9^a1;d8=bM^cJ;il=eO^ba;gd=bo^ba;eU=bM^fV;fV=ba^dV;jl=eO^dV;dV=id^bO;bO=X^dS;ge=b^aV;d9=f^hN;dy=b^cP;im=aa^cP;d_=f^cP;eV=aa^d5;jm=di^d6;di=eG^d6;cQ=eE^ez;eE=bq^je;ez=bq^ii;jn=bc^ga;cR=bK^a2;jo=dp^jg;jp=cK^d4^dU;d4=jf^dW;jq=f3^dW;in=jc^dW;jr=P^d7;cS=r^d7;js=r^d8;gf=r^il;io=a1^fY;fY=d8^eU;jt=bN^hK;ju=aa^dV;gg=ah^bO;jv=ie^ia;eW=f^ge;ea=aa^d9;cT=aa^dy;eX=aa^d_;ip=dW^jm;dW=dU^eH^d6;d6=cL^cE;cL=a9^cQ;dU=gc^jp;gh=eF^aS;eF=f2^aS;f2=b3^d4;aS=d0^jq;gi=d0^in;jw=ez^js;gj=fS^Y^fZ;fZ=ik^io;fS=X^gg;eY=as^ea;bE=e^cT;gk=d0^ip;jx=cf^dW;eZ=bq^d6;e0=bC^a9^cE;bC=dZ^eD;dZ=bL^gh;bL=b3^gh;gh=b3^aS;eD=bo^cJ^jw;cE=dO^gj;iq=aa^gj;ir=eS^gj;jy=aa^fS;cU=as^bE;is=f8^eZ;jz=f8^e0;jA=dn^dY;jB=dl^dY;dY=bQ^i9;jC=bJ^eH^p;eH=bQ^cK^p;cK=f8^eD;bQ=dO^iq;dO=aa^ir;p=aa^cU;jD=bo^a1^is;jE=f_^is;jF=cB^jz;jG=f4^cG;jH=f5^cG;cG=d3^a4^bL;a4=eS^bQ;eS=gd^jE;it=bo^eT^jF;jI=f4^bP;f4=dn^bP;dn=jn^dZ^cG;bP=aa^a4;iu=cB^eS;jJ=gf^eS;jK=cB^it;jL=cS^it;jM=dl^f0;dl=f5^f0;f5=ij^dn;f0=gd^iu;gd=gf^iu;gf=cS^jK;cS=cM^aL;cV=cN^aL;e1=aa^cS;e2=bK^cV;bK=aL^e2;aL=F&~bB;bB=y&~N;y=bg&F;bg=~bh&~N;bh=~ah&aM;k=(a8^aM)&~as;aM=F&~I;I=~dy&~T;dy=~z&~(as^p);ch=H&F;H=bi&~T;bi=~z&p;p=~ah&~n;F=~(a8^n)&~as;n=~bj&~N;cW=(e^bj)&~w;bj=aV&~N;gl=~(e^aV)&~w;aV=cg&~T;cg=~cU&z;cU=~cT&~T;cT=bE&z;bE=~ah&aJ;aJ=(M^G)&~as;M=~(a8^i)&~as;a8=bD&J;bD=~aW&J;G=bR&a5;bR=~(aa^a3)&a5;e3=~(aa^aW)&J;gm=f9&J;bT=at^k;bU=at^M;E=ai^bE;bV=at^F;U=ai^bh;l=ai^(~ah&~i);i=at^aJ;bk=ai^p;e4=y^cW;eb=y^(w&~Z);ec=aL^(w&(as^Z));Z=aL^gl;gn=ch^cg;go=aM^cT;e5=aM^dy;e6=ch^bi;e7=aL^c;aL=aM^c;aM=ch^c;ch=y^c;y=p^bH;gp=bh^bH;bH=n^e4;dz=bg^eb;ed=bB^ec;cX=bj^Z;dA=aV^gn;dB=cU^go;gq=I^e5;dC=H^e6;cY=p^h;p=bh^h;bh=bE^h;bE=F^S;F=k^S;k=l^cM;S=E^dv;h=bk^cN;aX=bk^cO;bW=bT^aT^bp;aT=I^q;I=bB^q;bB=aV^q;aV=bg^q;bg=bj^q;bj=n^q;n=H^q;H=cU^q;cU=dr^aM^aW;aW=bT^bw;q=bU^bw;bp=bV^bw;bF=i^bw;gr=gq^br;hO=dz^br;ci=M^cC;M=aJ^cC;aJ=gq^R;gq=dB^R;R=cX^be;cC=ed^be;be=bv^bE;gs=a9^F;ee=bo^S;aO=cO^h;hP=e3^x;iv=(~a3&(a3^a5))^x;a3=gm^x;iw=bR^x;ix=bD^x;iy=G^x;jN=(dw&a5)^x;dw=a8^x;x=N^I;cZ=N^bg;iz=aa^cU;aY=ah^aW;e8=aa^aW;cj=as^aW;bX=ah^q;e9=aa^q;ef=as^q;V=ah^bp;eg=as^bp;e_=aa^bp;bl=ah^bF;eh=aa^bF;hQ=dA^aK;iA=cX^aK;cX=dC^bt;gt=ed^bt;ed=aT^gr;iB=dQ^hO;gu=as^ci;fa=as^M;jO=dA^ce;dA=dC^ce;dC=ci^fR;ce=M^fR;gv=dz^f6;dz=bH^f6;f6=N^cC;K=E^Q;W=k^bS;jP=J^hP;hR=I^iv;iC=J^a3;u=bg^iw;jQ=J^ix;iD=bj^iy;jR=a5^iy;jS=a5^jN;iE=J^dw;ck=aV^eP;hS=dr^aL^f9;f9=ix^dx;dr=n^dx;dx=ca^iz;L=as^aY;dD=b^aY;bY=e^bX;dE=aa^bX;bm=as^bX;fb=b^V;bn=ah^eg;dF=as^e_;aZ=aa^bl;cl=e^bl;gw=dB^cc;dB=bH^cc;bH=bB^hQ;cm=n^cX;jT=dQ^gt;gx=d1^ed;jU=a9^dC;a9=bv^ce;bv=N^gv;gy=N^dz;aP=dv^K;aQ=cM^W;cn=aT^T;fc=bB^T;jV=iA^u;jW=eP^jS;gz=I^cb;c0=N^ck;iF=bj^hN;iG=aa^hS;jX=ca^hS;jY=iE^cP;gA=aa^dx;c1=aa^L;hT=b^L;fd=aa^dD;fe=f^dD;c2=e^dE;hU=b^bm;dG=e^bn;c3=aa^bn;ei=b^bn;a0=as^aZ;co=H^gw;gB=T^gw;jZ=iD^dB;gC=d1^bH;j0=hP^bH;gD=d1^cm;j1=jQ^cm;cm=bo^aQ;j2=cX^t;iH=ed^cn;gE=ih^fc;j3=dQ^jV;j4=a5^jW;j5=iw^ge;j6=hR^gz;c4=N^iF;gF=ca^iG;ca=H^im;gG=ah^c1;ff=as^fd;fg=f^fd;fh=aa^hU;a6=aa^dG;ej=b^c3;ek=f^ei;dH=ah^a0;fi=b^a0;gH=d1^co;d1=iC^co;gI=Z^cQ;j7=T^j2;j8=u^j3;iI=ck^j4;j9=a5^j5;el=f^ff;c5=as^fh;em=f^fh;fj=f^ej;en=as^ek;hV=aa^fi;gJ=as^fi;fk=f^fi;gK=e4^dh^cQ;cQ=eb^cL;fl=aa^el;cp=aa^c5;fm=f^c5;fn=aa^em;eo=aa^en;fo=f^hV;hW=aa^gJ;fp=f^gJ;gL=ec^ab^cL;cL=dy^a8^bC;a8=bi^bD^bC;bD=f^cp;bi=f^eo;bC=f^hW;dy=cT^gm^cH;gm=cg^e3^cH;e3=G^cW^j;G=gl^bR^j;bR=iD^e3;gl=a5^G;j=U^bK;cW=gy^bR;cg=R^u^gl;u=du^j;cH=aa^cW;cT=b8^cW;iJ=aa^cg;gM=b8^cg;aR=bK^u;gN=bv^cH;j_=aa^cT;fq=b8^iJ;b8=bo^aR;bo=iI^gN;ka=hR^f6^fq;a7=O&~bT;dI=aY&~U;c6=D&(e^aY);cq=(as^bT)&O;\
bT=~L&~U;c7=D&~(e^L);L=O&~bV;c8=~V&~bk;gO=s&~(e^V);V=(as^bV)&O;bV=bn&~bk;bn=s&dG;dG=~D&(as^bW);ep=(aa^aY)&~U;aY=~D&~bW;bW=c3&~bk;gP=~a6&~s;dJ=~(as^c3)&~bk;c3=(as^a6)&~s;a6=~O&~i;cr=~bl&~E;gQ=~C&~cl;cs=(as^i)&~O;i=(as^bl)&~E;bl=~C&(as^cl);cl=~O&~bU;bU=bX&~l;bX=~B&bY;bG=(bw^ef)&~O;bw=~bm&~l;bm=a0&~E;O=~(e^a0)&C;a0=~aZ&~E;gR=(e^aZ)&C;aZ=~(b^fh)&~l;b=dE&~l;dE=~e8&aR;e=~dF&~aX;gS=e_&~aX;gT=bF&S;gU=~(as^bF)&S;gV=~dH&S;gW=eh&S;kb=cl^(~c2&B);fr=a6^gQ;gX=cs^O;kc=a6^gR;fs=a7^aY;gY=bG^((as^c2)&B);c2=a7^c6;gZ=V^bn;ft=L^gO;g0=cq^c7;g1=V^gP;g2=L^c3;c9=bw^(~B&~(as^bY));bY=bU^bX;g3=cs^bl;g4=cq^dG;g5=a7^c;g6=a6^c;fu=V^c;g7=L^c;g8=cl^c;fv=cq^c;fw=bG^c;fx=cs^c;c=b^kb;g9=cr^fr;g_=bm^gX;fy=a0^kc;c_=aZ^gY;ha=bG^c9;bG=cl^bY;hb=i^g3;dK=V^cY;V=L^cY;L=cq^p;cq=a7^p;a7=a6^bh;a6=cr^d;cr=ep^d;p=bw^d;cY=bm^d;bm=bW^d;dL=bV^d;hc=c8^d;eq=dJ^d;er=bT^d;fz=a0^d;a0=i^d;i=aZ^d;aZ=(~c1&~U)^d;c1=dI^d;es=b^d;b=bU^d;bU=(ef&~aQ)^o;ef=gV^o;hd=gS^o;iK=e^o;hX=dE^o;iL=(~e9&~aQ)^o;hY=(gG&aR)^o;hZ=(~q&~aQ)^o;q=(cj&aR)^o;h0=gW^o;he=(~eg&~aX)^o;h1=((as^e9)&~aQ)^o;e9=gU^o;iM=gT^o;kd=(bp&~aX)^o;ke=(~aW&aR)^o;fA=U^cr;da=E^cY;ct=bk^bm;cu=bk^dL;cv=U^er;db=E^fz;cw=l^i;fB=U^aZ;dc=U^c1;dd=l^es;fC=ft^br;hf=bG^br;h2=hb^br;iN=S^ef;iO=aX^iK;iP=S^h0;iQ=aX^he;iR=cq^aW;aW=V^bp;bp=a7^bF;bF=fy^aK;fD=c_^aK;dM=g1^aK;et=g9^bt;bZ=gZ^bt;eu=c2^bt;hg=ha^bt;bt=c8^fC;hh=y^fC;fC=b^hf;de=a0^h2;fE=bT^g0^br;br=c^ci;df=bG^ci;bG=g9^M;g9=fy^M;fy=cq^e8;cq=L^cj;cj=du^iR;e8=dK^eg;eg=V^e_;V=cO^aW;e_=a7^eh;a7=dv^bp;eh=g_^cc;M=c^cc;c=g2^cc;ci=g4^cc;cc=Q^bF;iS=fz^bF;hi=l^fD;kf=cM^fD;hj=bW^dM;bW=y^dM;h3=ep^fs^aK;aK=E^et;fF=a6^et;kg=Q^et;fG=bV^bZ;hk=y^bZ;bZ=dI^eu;dI=gp^eu;iT=p^hg;kh=e9^de;hl=ee^de;hm=U^fE;hn=c_^gu;c_=ha^gu;ha=l^br;gu=l^df;ki=g_^fa;g_=hb^fa;hb=h2^K;fa=ke^dD;ho=dc^dD;hp=du^fy;h4=kd^fb;dN=hc^fb;fH=cO^e8;hq=cO^eg;cO=dK^dF;dK=aa^a7;dF=E^eh;hr=l^M;h5=dJ^c;dJ=y^c;c=d^ci;y=E^cc;hs=ee^iS;iU=cw^hi;kj=cN^hj;kk=iO^d^dM;dM=cr^h3;d=aK^fF;kl=iM^fF;ht=ee^fF;fF=dL^fG;hu=bk^fG;fI=U^bZ;km=S^kh;iV=cv^hm;iW=c9^bf;c9=bY^bf;bY=bV^bn^a2;bn=c8^gO^a2;gO=l^hn;c8=l^c_;a2=bU^aQ;bV=hZ^aQ;bf=iL^aQ;h6=h1^aQ;hv=p^hU;h7=aX^h4;b0=bk^dN;iX=bt^dN;kn=he^ei;hw=aa^fH;iY=da^dF;hx=dd^hr;ko=bk^h5;hy=aZ^c;kp=hY^c;kq=h^kj;kr=cN^hu;ks=de^km;de=l^iW;fJ=gu^c9;iZ=dL^bY;i0=dN^bn;hz=iT^cm;hA=fC^cm;hB=iU^cm;i1=L^gG;L=aZ^ff;gG=h6^fh;kt=b0^iX;ku=iK^ej;hC=cY^fi;hD=ee^iY;ee=cm^hx;cm=bf^hx;hx=hd^eq^h5;kv=fa^ho^fI;kw=bU^p^iW;fK=aa^fJ;kx=bS^fJ;ky=bV^b^c9;fL=bT^c7^cR;c7=eu^c6^cR;eu=de^aQ^c8;c6=du^i1;du=es^c5;bT=bf^c5;c5=cs^bh^dH;cs=a0^hV;dH=db^gJ;bh=bS^fK;hE=ha^fK;hF=aY^ep^cj^cR;ep=aa^eu;cR=aa^c6;kz=hZ^cp;hG=b^cp;cp=dv^c5;dv=aa^c5;kA=iM^hW;kB=es^hE;kC=hd^bi;hH=eq^bi;hI=aa^cp;kD=S^kA;fM=bS^gO^ep;bS=bk^hH;kE=i^fM;dg=bi^bS;bi=bl^gU^e1;gU=gR^gW^cS;gW=O^gV^cS;gV=gP^e^e2;e=o^dG^cV;dG=aY^dE^cV;dE=gT^gQ^e1;gT=hy^bK;gQ=aX^gV;e1=c3^gS^e2;gS=hY^e;c3=bZ^j;e2=fE^j;aY=iO^gQ;cV=hd^e1;o=hX^aR;gP=hY^aR;O=q^aR;cS=fa^aR;gR=kv^aR;bl=dM^b8;hJ=iV^b8;kF=ff^gP;ff=er^fL^O;kG=c7^gR;i2=(gL&a)^~ad;kH=i2^a;kI=(gt&~A)^aN;kJ=(fq&~cC)^x^cb;cC=(eY&~x)^~w;x=(~(ec^eQ)&e7)^au;ec=(~cQ&~a)^ad;cb=ec^~a;kK=(hO&~A)^aN;kL=(~cH&gv)^~c0;cH=(ea&(eP^c0))^w;c0=(~(eb^ev^eQ)&ch)^au;eb=(~dI&a)^ad;eQ=eb^a;eP=(bZ&~j)^u;gv=(cj&~(fI^c7))^~ho;ho=(fe&dc)^~D;dc=((c2^gs)&g5)^au;c2=((hL^hJ)&~a)^~ad;kM=c2^~a;kN=(fE&~j)^u;fE=(~cR&~(U^fL))^cv^hT;kO=(fl&~cv)^D;cv=((g0^ev^gs)&fv)^au;g0=(fI&j)^~u;fI=((bZ^c7)&~cj)^~(c1^dD);c7=(~fe&~c1)^D;c1=(hm&j)^~u;hm=(fL&cR)^er^hT;cR=(~fl&er)^~D;er=(~(bq^cK)&a)^ad;fL=(~dm&v)^r;dm=(a4&~(d8^jA))^~eU;bZ=(h9&bM)^bu;bM=bZ^h9;cj=(~b6&ds)^~au;dD=(e0&~a)^~ad;gs=(~(v^gf)&v)^r;kP=(~bQ&~(d7^jB))^P;i3=(h8&~cd)^~bu;cd=i3^h8;i4=(~bz&Y)^~au;i5=((dT^gx)&a)^~ad;kQ=i5^a;kR=(gr&~t)^m;gr=(~gF&aJ)^~(cP^cn);kS=(~d_&~cn)^z;cn=((e5^ev^eR)&aL)^au;e5=(~(dT^gD)&~a)^ad;kT=e5^~a;kU=(cX&~t)^m;cX=(gA&~dA)^T^dr;kV=(~d5&(n^T))^~z;fN=((e6^eR)&aM)^au;e6=(~hh&a)^ad;eR=e6^a;kW=(bt&h)^aO;kX=(V&(b0^i0))^b0;kY=(~en&(fb^b0))^~s;b0=(~(ft^ev^be)&g7)^au;ft=(hk&~a)^~ad;fb=ft^~a;kZ=(fG&h)^aO;fG=(~fH&(cu^iZ))^~(cu^ei);k0=(~ek&~cu)^s;cu=(~(gZ^be)&fu)^au;gZ=(kt&~h)^~aO;be=(~bn&~V)^dN;bn=(en&~hc)^s;hc=(hu&~h)^~aO;hu=(~bY&fH)^~(dL^ei);bY=(ek&dL)^~s;dL=(~aS&a)^ad;aS=(~f1&~bc)^b5;fH=((X^jy)&~(cz^cI^cy))^eN^fW;cI=(~dX&eN)^g;eN=(eJ&dt)^~au;cz=((d0^d4)&~a)^~ad;ei=(~ga&~bc)^b5;ga=(~(X^dV)&cG)^~(d3^hK);cG=(~eB&~d3)^~g;d3=(f7&bA)^~au;dN=(gK&a)^~ad;V=dN^a;k1=(dB&A)^~aN;k2=(~cW&~dz)^~c4;cW=(~d9&~(hN^c4))^~w;c4=((e4^bd)&ch)^au;ch=(~gI&~a)^ad;e4=ch^~a;dz=(iA&A)^~aN;k3=(gM&R)^cZ^ge;k4=(~eW&cZ)^w;cZ=((Z^b1^bd)&e7)^au;e7=(~(gp^ci)&a)^ad;ci=e7^a;gp=(hy&j)^~u;hy=(~c6&(fB^e))^U^L;Z=(~el&fB)^~D;bd=(~(g4^as^F)&fv)^au;fv=((hL^bl)&~a)^~ad;g4=fv^~a;k5=(h3&j)^~u;k6=(hp&~(U^hF))^~(fA^fd);k7=(~fg&~fA)^D;fO=(~(fs^dh^F)&g5)^au;g5=((fB^c)&~j)^u;fB=(~(aZ^e)&c6)^L;e=(el&~aZ)^D;aZ=((fA^dM)&~j)^u;fA=(~hp&~hF)^~(cr^fd);hF=(fg&cr)^~D;cr=(~(f8^f0)&a)^ad;hp=(~(v^gd)&~v)^~r;c6=(~cE&(il^jH))^jl;L=(~h_&eO)^bu;eO=L^~h_;fs=(bI&Y)^~au;F=(d6&~a)^~ad;dh=(~dq&~v)^~r;dq=(bP&~(ik^jG^bP))^~fZ;i6=(~ib&~b9)^~bu;b9=i6^~ib;i7=(b7&ds)^~au;i8=((dT^gC)&a)^~ad;k8=i8^a;k9=(hQ&t)^~m;k_=(dx&jO)^gE;la=(eV&~fc)^z;fP=(~(gn^b1^gb)&aM)^au;aM=(~(dT^gH)&~a)^ad;dT=aM^~a;gn=(gw&t)^~m;lb=(~jX&~gq)^~(T^ca);lc=(eX&(co^gB))^~z;co=(~(go^gb)&aL)^au;aL=(~bW&a)^ad;go=aL^a;gb=(hj&~h)^~aO;hj=(~hw&~(ct^aY))^~(ct^ej);ld=(fj&ct)^~s;ct=((g1^b1^bE)&fu)^au;fu=(dJ&~a)^~ad;g1=fu^~a;le=(h5&~h)^~aO;lf=(hq&~(dg^cV))^bS;bS=(eo&~dg)^s;dg=((g2^bE)&g7)^au;g7=(kq&h)^aO;g2=((bm^aY)&hw)^~(bm^ej);aY=(~fj&~bm)^s;bm=(ko&h)^aO;hw=((eq^cV)&~hq)^hH;cV=(~eo&eq)^~s;eq=(~gi&a)^ad;hH=(~jd&bc)^~b5;hq=(~(ah^cD)&~(ew^cF^ju^dY))^~(eL^fX);cF=(eA&eL)^g;eL=(~eK&bA)^~au;ew=(gk&~a)^~ad;ej=(~di&bc)^~b5;bE=(gg&(dP^eG^eI^cy))^eM^ia;gg=(eC&~eM)^~g;eM=(~dk&dt)^~au;eI=((d0^f2)&a)^~ad;eG=(~f5&~cA)^b4;dP=(~(ij^dZ)&~b_)^jt;b_=(eB&~bN)^~g;bN=(~(g^f7)&bA)^au;f7=(~gh&~a)^ad;cy=(~jo&~cA)^b4;lg=(~(dp^eF)&(X^ey))^~(bx^fW);dp=(dX&bx)^g;bx=(~(eJ^g)&dt)^au;eJ=((b2^ht)&a)^ad;X=eJ^a;lh=(et&K)^~aP;et=(a7&~bG)^~(d^hW);li=(~bC&~d)^C;d=(~(fr^ce)&g6)^au;fr=(~(b2^hl)&~a)^~ad;lj=fr^~a;lk=(h2&K)^~aP;ll=(~hI&g_)^E^cs;lm=(~fo&(E^a0))^~C;fQ=(~(g3^ev^ce)&fx)^au;g3=(aK&~K)^aP;aK=(~a7&~(E^bG))^~(a6^hW);a7=(bC&a6)^~C;a6=((Q^hb)&~K)^aP;bG=(hI&(E^g_))^cs;hI=(fo&~a0)^C;a0=((N^gt)&A)^~aN;cs=(~fq&~f6)^gz;fq=(~eY&I)^w;I=((N^hO)&A)^~aN;gz=(~gN&bv)^~ck;gN=(~ea&~aV)^~w;aV=(~cK&a)^~ad;cK=(ez&v)^~r;bv=((d8^f4)&a4)^~eU;a4=((b6^d2)&ds)^au;b6=(~(cB^e0)&~a)^ad;e0=(~jL&v)^~r;cB=(~(d7^jM)&~bQ)^P;bQ=(~(bz^aU)&Y)^au;bz=((bs^hA)&a)^ad;d7=bz^a;P=(hf&~k)^~W;eU=(fJ&df)^l^hG;fJ=(bD&~(l^b))^B;df=((cl^bX^ab^dC)&g8)^au;bX=(~(bs^hz)&~a)^~ad;cl=bX^~a;dC=(hg&~k)^~W;d8=(~de&~c_)^~(l^hv);de=(fn&(l^p))^~B;ck=((bw^fR^c_)&fw)^au;c_=((l^hf)&k)^W;bw=(c9&gu)^hG;hG=(~bD&b)^~B;b=((l^hg)&k)^W;c9=(iW&~c8)^~hv;hv=(~fn&~p)^B;p=(iH&t)^~m;c8=(gF&(aJ^T))^~(aT^cP);gF=(d_&aT)^~z;aT=((t^j7)&t)^~m;aJ=(~gA&~(dA^T))^dr;gA=(d5&~n)^z;n=(~(b3^gk)&a)^~ad;gk=(~jx&cA)^~b4;dr=(bO&~(cf^jC))^~(cf^jv);bO=(~eC&~bb)^~g;bb=(~(dk^g)&dt)^au;dk=((b3^gi)&~a)^ad;gi=(~dU&cA)^~b4;dt=(~cD&~(gc^eH))^by^fX;gc=(~eA&by)^g;by=(~(g^eK)&bA)^au;eK=((b2^hD)&a)^ad;bA=eK^a;cD=(eh&~K)^aP;cf=(~cp&~ki)^E^hC;dA=(fk&~da)^C;da=((gX^a9)&fx)^au;fx=(~(b2^hs)&~a)^~ad;b2=fx^~a;gX=(bF&~K)^aP;bF=(dK&g9)^~dH;cP=(fp&db)^~C;db=((kc^b1^a9)&g6)^au;g6=(dF&K)^~aP;dF=(cp&~(E^ki))^hC;cp=(~fk&cY)^~C;cY=((Q^y)&K)^~aP;hC=(~dK&(E^g9))^~(E^dH);dH=(~fp&~fz)^C;fz=((N^dB)&~A)^aN;dK=(bR&~gy)^~iF;bR=(d9&bj)^w;bj=((A^j8)&~A)^aN;gy=(~gM&(N^R))^bg^ge;gM=(eW&~bg)^~w;bg=((f_^eZ)&a)^~ad;f_=(jJ&~v)^r;R=(~cE&(il^dl))^jl;cE=((bI^aU)&Y)^au;aU=(eZ&~a)^ad;eZ=(~eE&~v)^r;bI=(bP&~(ik^jI))^~fZ;bP=(~(b7^d2)&ds)^au;d2=((bs^hB)&a)^ad;b7=d2^a;ds=(fD&k)^W;fD=((l^fM)&hn)^~(cw^fh);hn=(~em&~cw)^B;cw=(~(gY^b1^jU)&fw)^au;fw=(~(bs^ee)&~a)^~ad;bs=fw^~a;gY=(M&k)^W;b1=(fK&~br)^l^du;fK=(~fm&dd)^~B;dd=(~(kb^jU)&g8)^au;g8=(hi&~k)^~W;hi=(~fM&gO)^~(i^fh);fM=(em&i)^~B;i=(hr&~k)^~W;hr=(~hE&~ha)^du;hE=(fm&~es)^B;es=((bH^fc)&~t)^m;fc=(~dx&(jO^T))^T^gE;gE=(~eV&bB)^~z;bB=(gB&~t)^m;gB=(jX&~(gq^T))^~ca;ca=(~eX&~H)^z;H=((fU^gL)&a)^~ad;gL=((fU^cQ)&~a)^ad;cQ=(~(hL^dI)&a)^ad;dI=(~hJ&~a)^~ad;hJ=(h9&cJ)^bu;cJ=(h8&~eT)^~bu;eT=(gx&a)^~ad;gx=(gD&~a)^ad;gD=((hM^hh)&a)^ad;hh=((hM^hk)&~a)^~ad;hk=((fU^gK)&a)^~ad;gK=((fU^gI)&~a)^ad;gI=(~(c^b8)&a)^ad;c=(~bl&~a)^~ad;bl=(~h_&ba)^bu;ba=(~ib&~a1)^~bu;a1=(gC&a)^~ad;gC=(gH&~a)^ad;gH=((hM^bW)&a)^ad;bW=((hM^dJ)&~a)^~ad;dJ=(ht&a)^ad;ht=(hl&~a)^~ad;hl=(~hA&a)^ad;hA=(~hz&~a)^~ad;hz=(hD&a)^ad;hD=(hs&~a)^~ad;hs=(~hB&a)^ad;hB=(~ee&~a)^~ad;ob(0,0)=~((cC^eY)|(kI^A^gt)|kJ|i2|x);ob(0,1)=~((k1^~(A^dB))|k2|(cW^~d9)|dN|c4);ob(0,2)=~((kS^~d_)|gr|(kR^dR^iH)|i5|cn);ob(0,3)=~(k_|(la^eV)|(k9^~(hQ^t))|i8|fP);ob(0,4)=~((c7^~fe)|(g0^~(U^c3))|fI|eb|dc);ob(0,5)=~((g5^gT)|fB|(e^el)|e7|bd);ob(0,6)=~((bn^en)|be|(gZ^h^kt)|e6|b0);\
ob(0,7)=~(g2|(aY^~fj)|(g7^~kj)|aL|ct);ob(0,8)=~((ho^fe)|(eP^c3)|gv|~eb|~dc);ob(0,9)=~((gp^~(U^gT))|hy|(Z^~el)|~e7|~bd);ob(0,10)=~((kY^~en)|kX|(kW^~(h^bt))|~e6|~b0);ob(0,11)=~(hj|(ld^fj)|(gb^cN^kq)|~aL|~ct);ob(0,12)=~(bM|(fL^ii)|dm|er|cj);ob(0,13)=~((hp^~gd)|c6|eO|cr|fs);ob(0,14)=~((cI^~dX)|fH|(aS^~(bc^f1))|dL|eN);ob(0,15)=~(hq|(cF^eA)|(hH^bc^jd)|eq|eL);ob(0,16)=~((cH^ea)|kL|(kK^N^iB)|ec|c0);ob(0,17)=~(k3|(k4^~eW)|(dz^~(A^iA))|ch|cZ);ob(0,18)=~((kV^~d5)|(kU^j2)|cX|e5|fN);ob(0,19)=~((gn^~(gw^t))|lb|(lc^eX)|aM|co);ob(0,20)=~((cR^~fl)|hm|(c1^~(U^e2))|c2|cv);ob(0,21)=~(fA|(hF^fg)|(aZ^h3^bK)|fv|fO);ob(0,22)=~((bY^ek)|(hc^bk^kr)|hu|ft|cu);ob(0,23)=~((bm^~(cN^h5))|hw|(cV^~eo)|fu|dg);ob(0,24)=~((kO^fl)|fE|(kN^e2)|~c2|~cv);ob(0,25)=~(k6|(k7^~fg)|(k5^~(h3^j))|~fv|~fO);ob(0,26)=~((k0^~ek)|(kZ^~kr)|fG|~ft|~cu);ob(0,27)=~((le^cN^ko)|lf|(bS^eo)|~fu|~dg);ob(0,28)=~(cd|kP|(gs^gf)|dD|i4);ob(0,29)=~(dq|b9|(dh^~je)|F|i7);ob(0,30)=~((cG^~eB)|(ei^~jn)|ga|cz|d3);ob(0,31)=~((ej^bc^di)|bE|(gg^eC)|ew|eM);ob(1,0)=~((b_^eB)|dP|eI|eG|bN);ob(1,1)=~(dr|(bO^~eC)|n|gk|bb);ob(1,2)=~(bM|bv|aV|cK|a4);ob(1,3)=~(R|eO|bg|f_|cE);ob(1,4)=~((a7^bC)|(g3^kg)|aK|eJ|d);ob(1,5)=~((g6^~(Q^eh))|dF|(cp^~fk)|eK|da);ob(1,6)=~((hG^~bD)|bw|(c_^~(cM^hf))|bz|df);ob(1,7)=~(hi|(fM^em)|(g8^kf)|d2|cw);ob(1,8)=~((li^~bC)|(lh^~(E^kg))|et|~eJ|~d);ob(1,9)=~((cD^K^eh)|cf|(dA^fk)|~eK|~da);ob(1,10)=~((fJ^bD)|eU|(P^k^hf)|~bz|~df);ob(1,11)=~(fD|(hn^~em)|(ds^~(l^kf))|~d2|~cw);ob(1,12)=~((fq^~eY)|(a0^~jT)|cs|~i2|~x);ob(1,13)=~((fz^dQ^dB)|dK|(bR^d9)|~dN|~c4);ob(1,14)=~((gF^d_)|c8|(p^~(t^iH))|~i5|~cn);ob(1,15)=~(fc|(gE^~eV)|(es^dR^hQ)|~i8|~fP);ob(1,16)=~((dp^dX)|lg|f7|cy|bx);ob(1,17)=~(dt|(gc^~eA)|dk|gi|by);ob(1,18)=~(cd|cB|b6|e0|bQ);ob(1,19)=~(bI|b9|aU|eZ|bP);ob(1,20)=~((hI^fo)|bG|(a6^h2^Q)|fr|fQ);ob(1,21)=~(hC|(dH^~fp)|(cY^~cc)|fx|db);ob(1,22)=~((hv^~fn)|(b^~(cM^hg))|c9|bX|ck);ob(1,23)=~((i^cM^M)|hr|(hE^fm)|fw|dd);ob(1,24)=~((lm^~fo)|ll|(lk^~hb)|~fr|~fQ);ob(1,25)=~(bF|(cP^fp)|(gX^y)|~fx|~db);ob(1,26)=~((de^fn)|(dC^k^hg)|d8|~bX|~ck);ob(1,27)=~((gY^~(k^M))|b1|(fK^~fm)|~fw|~dd);ob(1,28)=~((gN^~ea)|gz|(I^~iB)|~ec|~c0);ob(1,29)=~(gy|(gM^eW)|(bj^j8)|~ch|~cZ);ob(1,30)=~((gA^d5)|(aT^~j7)|aJ|~e5|~fN);ob(1,31)=~((bB^dR^gw)|gB|(ca^~eX)|~aM|~co);ob(2,0)=~(cC|~kJ|kI|x|kH);ob(2,1)=~(~k2|cW|k1|c4|V);ob(2,2)=~(kS|~gr|kR|cn|kQ);ob(2,3)=~(~k_|la|k9|fP|k8);ob(2,4)=~(c7|~fI|g0|dc|eQ);ob(2,5)=~(~fB|e|g5|bd|ci);ob(2,6)=~(bn|~be|gZ|b0|eR);ob(2,7)=~(~g2|aY|g7|ct|go);ob(2,8)=~(ho|~gv|eP|~dc|~eQ);ob(2,9)=~(~hy|Z|gp|~bd|~ci);ob(2,10)=~(kY|~kX|kW|~b0|~eR);ob(2,11)=~(~hj|ld|gb|~ct|~go);ob(2,12)=~(bZ|~dm|fL|cj|(er^a));ob(2,13)=~(~c6|L|hp|fs|(cr^a));ob(2,14)=~(cI|~fH|aS|eN|(dL^a));ob(2,15)=~(~hq|cF|hH|eL|(eq^a));ob(2,16)=~(cH|~kL|kK|c0|cb);ob(2,17)=~(~k3|k4|dz|cZ|e4);ob(2,18)=~(kV|~cX|kU|fN|kT);ob(2,19)=~(~lb|lc|gn|co|dT);ob(2,20)=~(cR|~hm|c1|cv|kM);ob(2,21)=~(~fA|hF|aZ|fO|g4);ob(2,22)=~(bY|~hu|hc|cu|fb);ob(2,23)=~(~hw|cV|bm|dg|g1);ob(2,24)=~(kO|~fE|kN|~cv|~kM);ob(2,25)=~(~k6|k7|k5|~fO|~g4);ob(2,26)=~(k0|~fG|kZ|~cu|~fb);ob(2,27)=~(~lf|bS|le|~dg|~g1);ob(2,28)=~(i3|~kP|gs|i4|(dD^~a));ob(2,29)=~(~dq|i6|dh|i7|(F^~a));ob(2,30)=~(cG|~ga|ei|d3|(cz^~a));ob(2,31)=~(~bE|gg|ej|eM|(ew^~a));ob(3,0)=~((eG^~f5)|b_|~dP|bN|(eI^a));ob(3,1)=~(~dr|bO|(gk^~jx)|bb|(n^a));ob(3,2)=~((cK^ez)|bZ|~bv|a4|(aV^a));ob(3,3)=~(~R|L|(f_^jJ)|cE|(bg^a));ob(3,4)=~(a7|~aK|g3|d|X);ob(3,5)=~(~dF|cp|g6|da|bA);ob(3,6)=~(hG|~bw|c_|df|d7);ob(3,7)=~(~hi|fM|g8|cw|b7);ob(3,8)=~(li|~et|lh|~d|~X);ob(3,9)=~(~cf|dA|cD|~da|~bA);ob(3,10)=~(fJ|~eU|P|~df|~d7);ob(3,11)=~(~fD|hn|ds|~cw|~b7);ob(3,12)=~(fq|~cs|a0|~x|~kH);ob(3,13)=~(~dK|bR|fz|~c4|~V);ob(3,14)=~(gF|~c8|p|~cn|~kQ);ob(3,15)=~(~fc|gE|es|~fP|~k8);ob(3,16)=~((cy^~jo)|dp|~lg|bx|(f7^~a));ob(3,17)=~(~dt|(gi^~dU)|gc|by|(dk^~a));ob(3,18)=~((e0^~jL)|i3|~cB|bQ|(b6^~a));ob(3,19)=~(~bI|(eZ^~eE)|i6|bP|(aU^~a));ob(3,20)=~(hI|~bG|a6|fQ|lj);ob(3,21)=~(~hC|dH|cY|db|b2);ob(3,22)=~(hv|~c9|b|ck|cl);ob(3,23)=~(~hr|hE|i|dd|bs);ob(3,24)=~(lm|~ll|lk|~fQ|~lj);ob(3,25)=~(~bF|cP|gX|~db|~b2);ob(3,26)=~(de|~d8|dC|~ck|~cl);ob(3,27)=~(~b1|fK|gY|~dd|~bs);ob(3,28)=~(gN|~gz|I|~c0|~cb);ob(3,29)=~(~gy|gM|bj|~cZ|~e4);ob(3,30)=~(gA|~aJ|aT|~fN|~kT);ob(3,31)=~(~gB|ca|bB|~co|~dT);ob(4,0)=~(((eY&(a5^iv))^~w)|((~iJ&(a5^ka))^a5^j6)|H|(((gt^hR)&~aN)^A)|x);ob(4,1)=~(((cT&~(a5^e3))^~(jR^hN))|((~d9&jR)^~w)|hk|((jZ&aN)^~A)|c4);ob(4,2)=~(((~d_&iE)^z)|((iG&cL)^~jY)|eT|(((dw^ed)&~m)^t)|cn);ob(4,3)=~(((~iz&~(J^gm))^jP^ih)|((eV&jP)^z)|a1|((j0&m)^~t)|fP);ob(4,4)=~(((~fe&~ke)^D)|((~(aR^kG)&iR)^fa)|cQ|((~gR&u)^~j)|dc);ob(4,5)=~(((gS&~i1)^~(aR^kF))|((el&~hY)^D)|gI|((~(kp^aR)&~u)^j)|bd);ob(4,6)=~(((en&~kd)^s)|(((h4^i0)&~aW)^~h4)|gD|(((h7^iX)&aO)^h)|b0);ob(4,7)=~(((~gV&cO)^ku)|((~fj&~iK)^s)|gH|((kk&~aO)^~h)|ct);ob(4,8)=~((((f^cS)&fe)^~D)|((~iR&~kG)^~cS)|~cQ|((kv&~u)^j)|~dc);ob(4,9)=~(((i1&(gS^aR))^kF)|((~el&~gP)^~D)|~gI|((kp&u)^~j)|~bd);ob(4,10)=~((((f^h7)&~en)^~s)|((aW&~(h7^i0))^~h7)|~gD|(((h4^iX)&~aO)^~h)|~b0);ob(4,11)=~(((~cO&gQ)^aX^ku)|((fj&iO)^~s)|~gH|(((aX^kk)&aO)^h)|~ct);ob(4,12)=~(hJ|((dO&jA)^fY)|(((bq^eD)&a)^ad)|((~(ii^js)&~r)^~v)|cj);ob(4,13)=~(((~gj&~jH)^~fV)|bl|((f0&a)^ad)|((~iu&r)^v)|fs);ob(4,14)=~(((~dX&~jj)^g)|((~ey&(ex^b3^eF))^fW^jj)|((~jq&a)^ad)|((~(ex^f3)&~b5)^bc)|eN);ob(4,15)=~((((id^fT)&~(dj^dY))^~(fX^jk))|((eA&~jk)^g)|((~in&a)^ad)|((~(dj^jc)&b5)^~bc)|eL);ob(4,16)=~(((ea&~jS)^w)|((j_&(a5^bo))^~jW)|gL|(((hO^iI)&~aN)^A)|c0);ob(4,17)=~(((~cg&~gl)^j9)|((~eW&~(ge^j9))^w)|gK|((jV&aN)^~A)|cZ);ob(4,18)=~(((~d5&~jQ)^~z)|((~cU&a8)^J^f9)|gx|(((J^j1)&~m)^t)|fN);ob(4,19)=~(((hS&~(J^dy))^~(iC^im))|((eX&~iC)^~z)|gC|(((J^d1)&m)^~t)|co);ob(4,20)=~(((~fl&q)^~D)|((~(aR^ff)&~cq)^~(q^hT))|dI|((~(iV^O)&u)^~j)|cv);ob(4,21)=~(((dG&fy)^hX^fd)|((fg&hX)^~D)|c|((~(dM^o)&~u)^j)|fO);ob(4,22)=~(((ek&he)^~s)|(((he^iZ)&e8)^kn)|hh|(((iQ^fF)&aO)^h)|cu);ob(4,23)=~(((~e1&~eg)^~kC)|((~eo&hd)^~s)|bW|(((aX^hx)&~aO)^~h)|dg);ob(4,24)=~(((fl&O)^D)|((cq&~ff)^hT^O)|~dI|(((q^iV)&~u)^j)|~cv);ob(4,25)=~(((~fy&(dG^aR))^~(fd^o))|((~fg&o)^D)|~c|(((hX^dM)&u)^~j)|~fO);ob(4,26)=~(((~ek&~iQ)^s)|((~e8&~(iQ^iZ))^aX^kn)|~hh|(((he^fF)&~aO)^~h)|~cu);ob(4,27)=~(((eg&(aX^e1))^~(aX^kC))|((eo&~(aX^hd))^s)|~bW|((hx&aO)^h)|~dg);ob(4,28)=~(cJ|((~iq&jB)^~jr)|((jz&~a)^~ad)|((~jK&~r)^~v)|i4);ob(4,29)=~(((ir&~jG)^io)|ba|(((f8^d6)&~a)^~ad)|((~(bq^jD)&r)^v)|i7);ob(4,30)=~(((~eB&jh)^~g)|((i_&(cx^bL))^~(jh^hK))|((~d4&~a)^~ad)|((~(cx^jf)&~b5)^bc)|d3);ob(4,31)=~(((~dS&~(bJ^a_^i9))^ji^ia)|((eC&ji)^~g)|((~ip&~a)^~ad)|((~(a_^jm)&b5)^~bc)|eM);ob(5,0)=~(((eB&~ja)^~g)|((dZ&~dV)^~(ij^jt))|((~f2&a)^~ad)|((dn&~b4)^~cA)|bN);ob(5,1)=~(((fS&jC)^jv)|((~eC&~ie)^~g)|(((b3^ip)&a)^~ad)|((dW&b4)^cA)|bb);ob(5,2)=~(hJ|((~f4&dO)^fY)|((eD&a)^~ad)|((jw&r)^v)|a4);ob(5,3)=~(((~gj&~dl)^~fV)|bl|((~jE&a)^~ad)|((~eS&~r)^~v)|cE);ob(5,4)=~(((bC&iM)^~C)|((dE&bp)^kA)|dJ|((~(S^kl)&~aP)^K)|d);ob(5,5)=~(((~gW&~c5)^~(ef^fi))|((~fk&ef)^~C)|hz|((~(iN^iY)&aP)^~K)|da);ob(5,6)=~(((~bD&hZ)^~B)|((~(aQ^ky)&~kx)^~kz)|hl|(((fC^bV)&~W)^~k)|df);ob(5,7)=~((((h1^kE)&ep)^aQ^gG)|((em&h1)^~B)|hs|(((iU^h6)&W)^k)|cw);ob(5,8)=~((((f^kD)&~bC)^C)|((~bp&(S^dE))^~kD)|~dJ|((kl&aP)^~K)|~d);ob(5,9)=~(((c5&~(S^gW))^iN^fi)|((fk&iN)^C)|~hz|(((ef^iY)&~aP)^K)|~da);ob(5,10)=~(((bD&~bV)^B)|((kx&ky)^~(aQ^kz))|~hl|(((hZ^fC)&W)^k)|~df);ob(5,11)=~(((~ep&~(h6^kE))^gG)|((~em&~h6)^B)|~hs|(((h1^iU)&~W)^~k)|~cw);ob(5,12)=~(((~eY&iv)^w)|((ka&iJ)^~j6)|~H|(((hR^jT)&aN)^~A)|~x);ob(5,13)=~(((~e3&~cT)^iD^iF)|((d9&iy)^w)|~hk|((~(dQ^jZ)&~aN)^A)|~c4);ob(5,14)=~(((d_&dw)^~z)|(((J^cL)&~iG)^J^jY)|~eT|((~(ed^iE)&m)^~t)|~cn);ob(5,15)=~(((~gm&iz)^~(hP^ih))|((~eV&hP)^~z)|~a1|((~(J^j0)&~m)^t)|~fP);ob(5,16)=~(((dX&jb)^g)|(((ic^eF)&jy)^jb^fW)|((~(d0^gh)&~a)^ad)|(((ic^jg)&~b4)^~cA)|bx);ob(5,17)=~(((~ju&eH)^~(ig^fX))|((~eA&ig)^g)|(((b3^in)&~a)^ad)|((jp&b4)^cA)|by);ob(5,18)=~(cJ|((jM&~iq)^~jr)|((~jF&~a)^ad)|((~it&r)^v)|bQ);ob(5,19)=~(((ir&jI)^io)|ba|((is&~a)^ad)|((jD&~r)^~v)|bP);ob(5,20)=~(((fo&~e9)^C)|((bi&~dv)^~(e9^hV))|ht|((~km&~aP)^K)|fQ);ob(5,21)=~(((~gU&e_)^h0^gJ)|((~fp&~h0)^C)|hD|((~(iP^iS)&aP)^~K)|db);ob(5,22)=~(((~fn&~bU)^B)|((~kw&eu)^bU^hU)|hA|(((iT^a2)&~W)^~k)|ck);ob(5,23)=~((((iL^kB)&~bh)^~(aQ^bT))|((fm&~iL)^B)|hB|((cm&W)^k)|dd);ob(5,24)=~(((~fo&~ks)^~C)|((dv&(S^bi))^ks^hV)|~ht|((kh&aP)^~K)|~fQ);ob(5,25)=~(((~e_&~(S^gU))^~(iP^gJ))|((fp&~iP)^~C)|~hD|(((h0^iS)&~aP)^K)|~db);ob(5,26)=~(((fn&a2)^~B)|((~eu&(aQ^kw))^hU^a2)|~hA|(((bU^iT)&W)^k)|~ck);ob(5,27)=~(((bh&~(bf^kB))^~bT)|((~fm&bf)^~B)|~hB|(((aQ^cm)&~W)^~k)|~dd);ob(5,28)=~(((~ea&~jN)^~w)|((bo&~j_)^j4)|~gL|(((iB^iI)&aN)^~A)|~c0);ob(5,29)=~(((~G&cg)^~j5)|((eW&~iw)^~w)|~gK|((~j3&~aN)^A)|~cZ);ob(5,30)=~(((d5&~ix)^z)|(((J^a8)&cU)^~f9)|~gx|((~j1&m)^~t)|~fN);\
ob(5,31)=~(((~dy&~hS)^a3^im)|((~eX&~a3)^z)|~gC|((~d1&~m)^t)|~co);}while(0)
#endif
#ifndef sq
#define sq 
#define xa 6u
#define zw 1713u
#define zh 470u
#define zC 704u
#define zx 2887u
#define ri(ob)\
do{u16 N,U,a,ba,C,k,f,D,bs,g,h,cC,c,E,t,bQ,aO,bt,bu,aP,d,a2,Z,bb,bv,i,b,b4,b5,bR,V,fd,de,bw,a3,dZ,df,aQ,aJ,aR,bx,bc,F,aS,bd,dg,be,u,bS,W,dh,aK,aL,b6,bf,G,O,v,n,l,o,P,by,di,aT,Q,a4,cD,bz,p,fe,cE,H,b7,b8,cF,cG,q,d0,X,bg,aM,d1,dj,d2,d3,m,w,bh,gY,d4,dk,a5,A,b9,bA,bi,bB,bC,bT,h9,d5,r,bD,I,ff,bE,fg,cH,aU,bU,cI,d6,d7,bF,dl,cJ,d8,d9,d_,dm,cK,bG,fh,ea,cL,eb,gZ,b_,ec,ed,ee,fi,ef,fj,h_,dn,ia,eg,e,g0,x,bH,ca,aV,hl,hm,dp,hn,ho,eh,hp,hq,cb,cc,hr,hs,ht,bI,cd,bV,cM,bJ,ib,ic,id,fk,fl,fm,fn,fo,ie,J,cN,ei,ce,cf,cO,a6,fp,j,a7,cg,ig,ch,R,ci,bK,dq,aW,fq,aX,S,bW,cj,ih,ii,bj,ej,bk,cP,bX,ek,el,cQ,em,en,hu,bl,bm,fr,y,fs,ft,fu,fv,fw,fx,fy,fz,fA,eo,ck,dr,hv,cl,ep,cm,eq,fB,hw,fC,ij,ik,il,im,in,io,bn,ip,er,bo,fD,es,cR,g1,fE,g2,z,hx,fF,cS,cT,iq,et,g3,hy,bp,ir,is,hz,it,iu,fG,fH,fI,eu,fJ,ev,ew,g4,iv,iw,hA,ex,fK,ix,cU,iy,fL,fM,fN,K,bL,L,ey,fO,fP,a8,cV,cW,fQ,T,s,bY,M,cn,bM,ds,dt,ez,du,cX,dv,co,cY,cZ,cp,eA,eB,eC,eD,fR,fS,c0,eE,fT,c1,eF,aY,aN,c2,aZ,eG,dw,bZ,dx,eH,hB,eI,eJ,bN,eK,a9,cq,dy,c3,cr,dz,eL,fU,eM,B,cs,eN,hC,fV,eO,b0,ct,dA,c4,eP,eQ,dB,cu,fW,fX,fY,fZ,f0,f1,iz,iA,dC,f2,Y,f3,f4,bO,dD,bq,eR,c5,c6,cv,dE,a0,b1,f5,iB,iC,iD,hD,iE,f6,c7,hE,g5,a1,dF,dG,cw,dH,b2,dI,cx,iF,iG,iH,hF,iI,f7,iJ,eS,f8,a_,b3,hG,hH,cy,dJ,c8,dK,iK,iL,f9,eT,c9,dL,g6,g7,dM,f_,ga,gb,hI,hJ,dN,iM,gc,iN,g8,iO,iP,hK,iQ,iR,iS,iT,iU,dO,dP,gd,ge,br,cz,eU,gf,eV,gg,c_,bP,gh,dQ,gi,dR,gj,eW,da,gk,eX,dS,gl,dT,eY,gm,eZ,gn,e0,go,gp,e1,gq,gr,e2,db,gs,e3,e4,e5,e6,hL,gt,hM,hN,g9,dU,hO,e7,iV,gu,gv,iW,iX,dc,iY,iZ,hP,e8,hQ,gw,dV,gx,gy,i0,i1,dW,e9,hR,gz,i2,gA,gB,hS,dX,e_,gC,gD,gE,g_,i3,hT,ha,hU,fa,i4,i5,gF,hV,hb,gG,hW,i6,i7,i8,i9,hX,i_,ja,jb,gH,jc,gI,hY,jd,hZ,gJ,gK,gL,h0,je,jf,jg,h1,jh,ji,jj,gM,gN,jk,jl,h2,cA,gO,gP,jm,gQ,jn,jo,jp,gR,jq,jr,gS,gT,fb,gU,js,h3,jt,ju,cB,gV,jv,gW,hc,jw,jx,jy,dd,dY,jz,h4,jA,jB,jC,jD,jE,jF,jG,gX,jH,fc,h5,h6,jI,hd,he,hf,jJ,jK,h7,hg,hh,hi,jL,jM,jN,h8,hj,jO,hk,jP,jQ,jR,jS,jT,jU,jV,jW,jX,jY,jZ,j0,j1,j2,j3,j4,j5,j6,j7,j8,j9,j_,ka,kb,kc,kd,ke,kf,kg,kh,ki,kj,kk,kl,km,kn;N=at^aw;U=aw^ax;a=ad^aA;ba=ap^aq;C=aa^ab;k=av^aA;f=at^au;D=aa^aA;bs=ap^aw;g=ao^ap;h=ai^ap;cC=au^ax;c=an^ao;E=av^N;t=U^ba;bQ=ay^k;aO=ab^bs;bt=ac^t;bu=au^ah^C;aP=ah^bQ;d=D^bQ;a2=av^aO;Z=cC^bt;bb=as^bu;bv=ax^d;i=C^d;b=bs^d;b4=ai^aj^an^au^ba;b5=N^Z;bR=d^Z;Z=D^bv;V=bs^bv;fd=ah^b;de=ax^b4;bw=ad^ay^b5;a3=ah^Z;dZ=ab^bw;df=~ah&~ai;aQ=~aw&~ax;aJ=~av&~aw;aR=~ah&~Z;bx=~bv&~as;bc=~ah&bQ;F=d&~as;aS=aa&ab;bd=ai^bc;dg=av^aJ;be=ai^aR;u=at^F;bS=at^bx;W=aj^df;dh=ah^df;aK=ax^aJ;aL=as^aS;b6=U^dg;bf=as^bS;G=aS^C;O=k^W;k=W^an^C;W=aa^G;v=aQ^bQ;n=bd^bQ;l=ao^O;o=ad^ai^O;O=bS^aO;P=u^aO;by=dg^bt;di=F^bt;F=t^k;t=U^v;aT=ah^v;Q=D^v;a4=ah^n;cD=n^aP;bz=ai^l;p=dh^o;fe=g^O;cE=as^O;H=h^P;b7=as^by;b8=E^by;cF=as^di;cG=ba^aa^k;k=bc^F;ba=aR^F;F=ah^t;q=bs^Q;d0=bf^bv;bv=u^i;X=aP^bz;bg=c^fe;aM=h^cE;d1=as^H;dj=aa^H;d2=ah^H;d3=aK^cG;m=aa^k;w=U^q;bh=df^Z;Z=ba^V;gY=as^d0;d4=as^bv;dk=ax^X;a5=dh^X;A=as^aM;b9=ah^aM;bA=as^dj;bi=aQ^bw;bB=G^bw;bC=be^a3;bT=bz^bh;h9=ba^bh;d5=i^d4;r=aQ^a5;aQ=ah^A;bD=aa^b9;I=ah^bA;ff=U^bi;bE=p^bi;fg=ax^bB;cH=ax^aT^ai^cG;cG=aa^h9;aU=aO^d5;bU=U^r;cI=p^r;d6=aa^aQ;d7=as^I;bF=aa^I;dl=G^bE;cJ=ab^bE;d8=C^fg;C=U^cH;d9=aa^cH;d_=bh^cG;dm=g^aU;cK=U^cI;bG=ah^d6;fh=ax^d8;ea=c^dm;cL=h^bG;eb=as^ea;gZ=aa^ea;b_=as^cL;ec=g^cL;ed=Z^cL;ee=c^eb;fi=aa^eb;ef=Z^b_;Z=as^ec;fj=c^ec;h_=bh^ed;dn=c^fi;ia=bh^ef;bh=c^Z;eg=as^dn;e=aa^bh;g0=c^e;x=~ah&t;bH=(D^t)&~as;t=ax&~aJ;aJ=N&~bS;bS=~A&~be;A=V&O;O=bf&N;bf=aM&~be;ca=V&~cE;cE=~ah&v;v=Q&~as;aV=N&~u;hl=H&~bd;hm=b&~P;P=d5&N;d5=~d1&~bd;dp=b&aU;aU=(aa^aM)&~be;aM=b_&~V;b_=~bG&~be;bG=~cL&~V;cL=~bA&~bd;hn=~b&~d4;d4=dj&~bd;ho=~b&bv;bv=~d1&cD;d1=H&cD;H=dg&~U;dg=dj&cD;dj=~bA&cD;eh=aQ&~bC;aQ=~b9&~bC;hp=~d2&a4;hq=bF&a4;cb=~bD&~bC;cc=d6&~bC;d6=I&a4;hr=~d7&a4;hs=bF&n;ht=~d2&n;d2=~d7&n;d7=I&n;I=at^bH;n=ai^cE;bI=at^v;cd=P^hn;bV=P^dp;cM=bx^aJ;bx=aV^hm;bJ=aV^ho;ib=aU^aM;ic=bf^ca;id=bS^A;fk=A^eh;fl=bG^cc;fm=aM^cb;fn=ca^aQ;fo=av^t;ie=b_^bG;J=ai^x;cN=as^I;ei=v^n;v=as^bI;ce=aJ^f;cf=O^f;cO=aV^f;aV=P^f;P=bH^J;bH=bG^G;a6=t^bQ;fp=aw^aR^cf;aR=cN^aO;j=v^aO;a7=I^aO;aO=A^cM^bt;bt=A^bH;A=t^aP;cg=t^d;d=x^l;x=cE^l;cE=cb^o;ig=cc^o;ch=ab^u^cO;u=aw^bc^aV;bc=g^aR;R=as^j;ci=aa^j;bK=aa^a7;dq=g^a7;aW=h^a7;fq=aa^bt;aX=H^aT;S=n^aT;bW=H^Q;Q=aK^A;cj=t^i;i=fo^b;ih=bf^p;ii=bd^ch;bd=cD^ch;cD=a4^ch;ch=c^bc;a4=aa^bc;bj=aa^R;ej=g^R;bk=h^R;cP=g^ci;bX=as^bK;ek=g^bK;el=c^dq;cQ=ah^aW;em=cC^v^b5;b5=bH^bR;bH=bV^cF;cC=aS^bJ^di;en=ab^bx^di;di=ho^k;hu=hn^k;k=J^F;bl=b6^aX;bm=b6^bW;fr=cf^d0;y=aK^i;fs=d2^X;ft=ht^X;fu=d7^X;fv=hq^X;fw=hp^X;fx=hr^X;fy=hs^X;fz=d6^X;X=aa^bd;fA=c^a4;eo=g^bj;ck=ah^bk;dr=aa^cP;hv=c^cP;cl=aa^cQ;ep=ei^de;cm=P^de;de=bx^bw;bx=aL^em;eq=ca^ab^bR;fB=aM^aS^bR;bR=cd^G^cF;cF=dp^m;hw=hm^m;m=av^bs^bm;bs=cb^dk;cb=eh^dk;fC=cc^dk;cc=aQ^dk;dk=bv^a5;ij=hl^a5;ik=dg^a5;il=d4^a5;im=dj^a5;in=d5^a5;io=d1^a5;bn=t^a5;ip=cL^a5;a5=bQ^X;er=fp^b9;b9=u^bA;bA=as^fA;bo=aa^ck;fD=c^dr;es=as^ep;cR=as^cm;g1=bV^dZ;bV=t^dZ;dZ=b^de;fE=H^bi;g2=O^ca^ax^bw;ca=bJ^bB;bJ=t^bB;bB=W^bx;bw=fd^cF;z=b6^m;hx=cM^bu^bC;cM=bf^bT;bf=b_^bT;bC=bS^bT;fF=aU^bT;bT=bg^cb;cS=H^r;cT=aK^bn;iq=ah^a5;et=fp^bD;fp=a3^er;bD=ah^bo;g3=as^fD;hy=b^g1;bp=aS^fE;ir=d0^g2;is=aQ^o^g2;aQ=b^ca;hz=O^aM^fg;aM=aK^bJ;O=a3^hx;fg=bg^bC;bg=b6^cS;it=bQ^iq;iu=a3^et;fG=u^bF;u=as^bD;bF=aa^g3;fH=H^dl;fI=W^bp;eu=b6^bp;fJ=aJ^bG^d8;bG=d0^hz;aJ=I^v^bB;d8=df^bQ^bw;ev=aa^O;ew=be^fo^cG;fo=aP^fG;be=aS^eu;g4=cd^fh;cd=t^fh;t=gY^fJ;fh=b_^p^fJ;b_=aU^p^bG;aU=W^aJ;iv=dp^d8;dp=a3^ev;iw=ah^fo;hA=b^g4;ex=fq^t;fK=aL^aU;ix=aa^iv;cU=dh^aK^ew;iy=eh^o^ex;eh=bS^p^ex;bS=bf^fj;fL=fC^fj;fj=fF^bh;fM=bs^bh;bh=cM^e;fN=cc^e;e=~N&~I;I=~aW&~J;aW=w&~a7;a7=cN&~N;cN=(h^aR)&~J;K=~ah&a6;bL=cg&~as;L=~N&~bI;bI=bk&~n;bk=~q&R;R=v&~N;v=~(aa^u)&~n;N=~q&~j;j=~(aK^cg)&~as;cg=(h^bX)&~J;ey=~(h^bK)&~J;fO=bK&~w;bK=~u&~n;fP=ci&q;ci=bD&~n;bD=~bj&q;bj=~ah&(ah^aX);a8=bW&~as;bW=~ah&~(D^bm);D=~bm&~as;bm=cQ&~(cQ^k);cV=~ck&S;cW=(as^ck)&S;ck=cl&k;fQ=(ah^u)&S;u=~bo&S;bo=at^D;T=ai^K;s=ai^bj;bY=at^bL;M=ai^bW;cn=at^j;bM=at^a8;ds=a7^(~bX&~w);bX=a7^(w&aR);aR=R^N;dt=R^fP;ez=e^aW;du=L^bD;cX=e^fO;dv=L^bk;co=as^bo;cY=as^bY;cZ=D^M;D=as^cn;cp=as^bM;eA=e^f;eB=a7^f;eC=L^f;eD=R^f;fR=cg^ds;fS=v^aR;c0=bK^dt;eE=I^ez;fT=ci^du;c1=bI^dv;eF=L^ei^bu;L=(~ah&~(aK^a6))^l;a6=K^l;K=bW^l;l=bM^a2;aY=bo^a2;aN=bY^a2;c2=D^a2;aZ=cp^a2;eG=aa^eF;dw=P^e^bu;e=T^A;bZ=s^bz;dx=ck^d;eH=(~(as^cl)&k)^d;cl=(~(as^cQ)&k)^d;cQ=bm^d;d=bz^L;bz=u^x;hB=cV^x;eI=fQ^x;eJ=cW^x;x=h^l;bN=aa^l;eK=g^l;a9=aa^aY;cq=g^aY;dy=h^aN;c3=g^aN;cr=h^c2;dz=g^aZ;eL=j^b7;fU=bL^b7;b7=bM^b8;eM=co^b8;b8=ei^R^bb;R=P^a7^bb;a7=aT^eG;P=aa^dw;ei=dw^F;B=s^aX;cs=j^d;j=Q^d;eN=S^bz;hC=S^hB;fV=S^eI;eO=S^eJ;b0=as^bN;ct=h^a9;dA=aa^cq;c4=aa^dy;eP=as^dy;eQ=as^c3;dB=c^c3;cu=as^cr;fW=c^dz;fX=cQ^el;fY=aL^eL;fZ=aL^b7;f0=aL^eM;aL=bj^d3;bj=bW^d3;bW=aT^b8;d3=F^R;f1=aa^R;iz=aa^a7;iA=F^P;dC=cl^k;f2=dx^k;Y=M^bl;f3=eH^fA;f4=fV^hv;bO=h^b0;dD=g^b0;bq=aa^ct;eR=as^ct;c5=as^dA;c6=ah^c4;cv=as^dB;dE=aa^dB;a0=h^cu;b1=ah^cu;f5=k^fX;iB=fT^ep;iC=c1^ep;ep=eE^cm;iD=ey^cX^cm;cm=dv^bi;bi=aa^aL;hD=aa^bW;iE=aa^d3;f6=ch^dC;c7=bj^Y;hE=ci^r;ci=v^r;v=bK^r;bK=bI^r;bI=k^f3;r=ah^bO;g5=c^dD;a1=ah^bq;dF=aa^c5;dG=c^c5;cw=as^c6;dH=c^dE;b2=aa^a0;dI=g^a0;cx=as^b1;iF=el^f5;iG=c0^es;iH=fS^es;es=cN^bX^cR;hF=fR^cR;cR=bX^ff;iI=c1^bE;c1=N^cW^cH;cW=bk^cV^cH;cV=aT^hD;bk=aa^c7;cH=n^ci;N=n^v;f7=cg^bU;cg=I^bU;I=cN^bU;cN=cm^cI;iJ=n^bK;eS=fA^bI;f8=hC^g3;a_=aa^r;b3=as^g5;hG=c^dF;hH=as^dG;cy=aa^cw;dJ=as^dH;c8=as^b2;dK=g^b2;g=as^dI;iK=iE^es;iL=d3^hF;f9=cX^aS^ff;ff=fT^dl;fT=fS^cJ;fS=aS^c0^bE;c0=aW^bm^C;bm=bD^u^d9;u=fP^fQ^d9;fQ=J^f7;fP=el^cg;el=ch^I;ch=J^I;d9=cR^cK;bD=hE^bF;aW=aa^b3;eT=c^b3;c9=c^dJ;dL=h^c8;g6=c^dK;g7=c^g;dM=aa^g;f_=I^iK;ga=f7^iL;gb=p^f9;hI=hE^ff;hJ=U^fR^dl;fR=n^fT;dl=U^eE^cJ;eE=v^fS;cJ=fO^ck^aa^C;ck=dC^d9;fO=n^bD;C=as^dL;U=as^g7;dN=c^dM;iM=ey^gb;ey=bU^gb;gb=eN^hI;bU=f7^hJ;gc=cH^fR;iN=J^dl;g8=cg^dl;iO=eI^eE;iP=bF^fO;hK=iM^ey;iQ=dx^ey;iR=eS^bU;iS=eO^gc;iT=bA^hK;iU=J^hK;dO=~E&~bY;dP=i&~aN;aN=cY&~E;gd=i&(h^eP);h=~E&~cn;cn=cu&~d;cu=y&a0;a0=D&~E;D=~cr&~d;cr=y&~c2;c2=(as^c4)&~T;ge=~i&(bY^cj);bY=C&~d;br=E&~bM;bM=x&~s;cz=~z&l;l=cp&E;cp=~(ah^a_)&~s;eU=~z&~aZ;aZ=E&~bo;bo=~bq&~M;gf=~m&~aY;aY=co&E;E=(as^bq)&~M;bq=~m&(co^a2);co=~bO&~s;bO=b0&z;b0=(aa^x)&~s;x=~bN&z;bN=~(as^a9)&m;a2=~ct&~M;ct=a9&m;a9=(as^cy)&e;eV=~cy&e;cy=cx&~j;gg=c6&e;c6=(aa^cx)&~j;cx=~(as^a_)&B;c_=a_&B;a_=a1&~Y;bP=~(as^a1)&~Y;gh=r&B;dQ=~(as^r)&B;r=~(ah^eR)&~Y;gi=(aa^a1)&~Y;a1=a8^br;a8=bL^dO;dR=aY^bN;gj=aZ^ct;eW=l^eU;da=l^bO;gk=aY^bq;eX=aZ^gf;dS=a0^(c8&~y);c8=a0^cr;gl=h^(~b2&~y);b2=h^cu;dT=aN^(~i&~(cY^cj));cY=br^x;cj=br^cz;eY=as^br;gm=bq^bP;bq=dO^f;eZ=aN^f;gn=h^f;e0=a0^f;go=br^f;br=l^f;gp=aZ^f;e1=aY^f;f=cp^eW;gq=co^da;gr=ab^aN^gd;e2=l^eY;l=s^a1^bu;db=a8^bu;gs=a8^by;a8=aa^l;by=T^db;e3=aZ^cZ^bu;aZ=(~(ah^C)&~j)^L;C=c6^L;e4=cy^L;e5=(~b1&~j)^L;b1=gg^a6;L=(~cw&e)^a6;cw=a9^a6;e6=eV^a6;a6=bP^K;bP=r^K;hL=gi^K;gt=a_^K;\
K=aK^a1^b4;a1=aY^cZ^bb;aY=e2^a8;cZ=aa^by;b4=aa^e3;hM=a8^aX;hN=l^aX;g9=db^e;db=gh^bZ;dU=cx^bZ;hO=c_^bZ;e7=dQ^bZ;bZ=e^b1;iV=e^L;gu=e^cw;gv=gt^cq;iW=b0^x^K;iX=bM^cz^K;dc=eY^K;K=T^aN^bL^bb;bL=aa^a1;eY=b4^bl;iY=a1^bl;iZ=e2^hM;hP=e2^hN;e2=aa^g9;e8=B^db;hQ=B^hO;gw=B^e7;dV=a0^bb^cs;a0=C^j;bb=aZ^j;gx=e4^j;gy=cw^dB;i0=gq^dc;i1=f^dc;dc=cz^cx^aL;cz=gf^a_^bj;a_=aa^K;gf=bl^bL;dW=a6^Y;e9=bP^Y;hR=hL^Y;gz=gv^Y;i2=aa^eY;gA=aX^hP;gB=fW^hQ;hS=(~c4&~T)^bn;c4=(~dy&~T)^bn;dy=(eP&~T)^bn;eP=c2^bn;dX=bu^h^cs;cs=aa^dV;bu=Q^dV;e_=e6^cv;gC=gr^bV;gD=dO^dP^bV;gE=dT^bJ;bJ=eU^c_^aL;c_=Y^cz;eU=A^a_;aL=gm^c7;c7=c^gz;g_=cp^cS;cp=b0^cS;b0=co^cS;co=bM^cS;bM=T^hS;cS=T^c4;i3=dB^c4;dB=cv^dy;hT=bY^cT;ha=D^cT;hU=(~dL&~d)^cT;dL=cn^cT;fa=aa^dX;i4=Q^dX;i5=Q^cs;gF=e8^g5;hV=eV^o^gC;hb=a9^o^gD;gG=c8^aK^bV;bV=H^f^bE;f=cY^bp;bp=p^gE;H=gl^aM;bE=x^dQ^bi;x=bO^gh^bi;gh=aa^eU;bO=bN^r^bk;bN=ct^bk;ct=fW^g_;fW=g5^b0;bk=s^co;bi=(eR&~M)^bg;eR=bo^cq^bg;hW=a2^bg;i6=E^bg;i7=dE^bM;i8=T^dB;i9=d^hT;hX=d^ha;i_=d^hU;ja=d^dL;jb=Q^fa;gH=e7^b3;jc=cp^b3;b3=dW^hG;gI=hR^hH;hY=e^hV;jd=gu^hb;hZ=cy^o^gG;cy=gq^fH;gq=g_^bV;gJ=cj^fI;gK=dR^eu;eu=dQ^o^f;dQ=c2^bp;c2=bn^bp;bp=p^H;bn=e9^bO;gL=gi^bN;gi=D^cr^ew;cr=cn^cu^ew;cu=s^fW;cn=M^bi;ew=dG^bi;D=c^eR;h0=M^hW;je=cv^i8;cv=dU^aW;jf=bk^aW;aW=L^c9;jg=eP^c9;c9=e4^g7;h1=e6^hY;jh=cS^jd;ji=j^hZ;jj=gx^hZ;gM=gk^b6^fI;fI=cx^o^gJ;cx=r^o^gK;r=eX^be;b6=gw^eu;gN=dO^ge^cd;dO=T^dQ;jk=L^c2;jl=bY^bp;bY=dh^a2^bN;bN=d^gi;dh=d^cr;h2=bn^cn;cA=c7^D;gO=e5^U;gP=a0^dN;jm=hU^dN;gQ=C^dN;jn=i_^dN;dN=je^h1;jo=hX^jj;jp=e8^b0^cy;gR=p^gM;jq=B^fI;jr=Y^cx;gS=gj^G^be;be=cp^b6;gT=dS^aK^cd;cd=gg^o^gN;gg=bb^cT^bp;bp=d^jl;cT=i2^bY;aK=e5^dL^cr;fb=dP^a9^cU;a9=gd^eV^cU;eV=M^h2;gd=c_^cA;cU=j^gO;gU=bN^jo;js=E^gR;E=bg^gR;gR=bP^jr;bg=bo^p^r;bo=s^be;h3=c6^o^gT;c6=e^cd;jt=j^gg;ju=j^aK;cB=hb^fb;gV=e^a9;jv=eY^gd;gW=ji^gU;hc=G^gU;gU=M^js;jw=dW^E;jx=bk^dU^jq;jy=a2^p^gS;a2=cA^bg;cA=gP^h3;dd=b1^c6;dY=G^cB;jz=jh^cB;cB=hY^gV;h4=E^gU;E=M^jy;jA=gQ^cA;jB=jn^cA;jC=jm^cA;cA=hS^dd;jD=bM^dd;dd=cd^dY;jE=g9^dY;dY=W^cB;jF=dN^cB;cB=dW^aL^h4;jG=h0^E;gX=jk^dY;jH=M^cB;fc=aN^h^dY;h=bp^fc;aN=jt^fc;h5=W^fc;fc=dh^h5;h6=((cK^g8)&a)^~ad;jI=h6^~a;hd=((ez^fK)&eA)^au;ez=(cR&~a)^ad;cR=ez^a;he=((bX^aJ)&eB)^au;bX=(~gD&a)^aA;gD=bX^~a;aJ=(~(dP^gs)&bq)^au;dP=(~gC&~a)^aA;gC=dP^a;hf=(~(gr^fU)&eZ)^au;gr=((fq^fJ)&a)^ad;fq=(~fe&~bC)^V;bC=(aO&ce)^~au;jJ=(g2&~a)^~ad;jK=(~g0&cM)^~V;cM=((fr^eq)&cf)^~au;h7=(cm&a)^~ad;cm=h7^~a;hg=(~(dv^bB)&eC)^au;dv=((cI^gc)&~a)^ad;gc=dv^a;bB=(~(aR^em)&eD)^au;aR=((b2^G^aM)&a)^aA;aM=aR^~a;hh=((b2^W^fY)&gn)^au;b2=(gG&~a)^aA;gG=b2^a;hi=((c8^eL)&e0)^au;c8=(~de&a)^ad;jL=(~en&cO)^~au;jM=(~g1&~a)^~ad;jN=(~bH&aV)^~au;h8=(~(cK^bU)&a)^~ad;bU=h8^~a;cK=(~(ds^aU)&eB)^au;eB=(~f9&~a)^ad;f9=eB^a;ds=(~(cX^G^fK)&eA)^au;eA=(gE&a)^aA;gE=eA^~a;cX=((dT^aS^fU)&eZ)^au;eZ=(gN&~a)^aA;gN=eZ^a;dT=((ge^G^gs)&bq)^au;gs=(~hz&a)^ad;bq=(Z&fF)^V;fF=(~(fr^fB)&cf)^~au;fr=(~fJ&~a)^~ad;ge=(ec&~bf)^~V;bf=(~(aO^bt)&ce)^~au;aO=(~(cI^eE)&a)^~ad;fU=aO^~a;aS=((dt^G^em)&eD)^au;eD=(~(cI^hI)&~a)^ad;cI=eD^a;dt=((du^bx)&eC)^au;eC=(~gT&a)^aA;gT=eC^~a;du=(~(dS^G^eL)&e0)^au;e0=(~H&~a)^aA;H=e0^a;dS=(~(gl^fY)&gn)^au;gn=(g4&a)^ad;gl=(bR&aV)^~au;fY=(ca&~a)^~ad;eL=(cC&cO)^~au;bx=(~hy&a)^~ad;em=((b^bH)&aV)^au;bH=(~dZ&~a)^ad;fK=((b^en)&cO)^au;en=(~gJ&a)^aA;gJ=en^~a;aU=((cj^b7)&go)^au;cj=(~(eW^fE)&~a)^aA;fE=cj^a;hj=((eW^W^fZ)&br)^au;eW=(ex&a)^~ad;ex=((bt^b5)&ce)^au;bt=(~ir&~a)^ad;jO=(~eq&cf)^au;eq=(r&a)^aA;r=eq^~a;hk=(~(W^eX^f0)&gp)^au;eX=(gM&~a)^aA;gM=eX^a;W=(~(gk^eM)&e1)^au;gk=(~aQ&a)^~ad;jP=((b^cC)&cO)^au;cC=(~hA&~a)^ad;cO=((b^bR)&aV)^au;bR=((da^p^fH)&a)^aA;fH=bR^~a;aV=(~(da^fZ)&br)^au;br=(f&~a)^aA;f=br^a;da=(~(cY^G^b7)&go)^au;go=(bG&a)^~ad;cY=(fB&cf)^au;fB=(~t&~a)^ad;cf=(~b5&ce)^au;b5=(~gK&a)^aA;gK=b5^~a;ce=((dR^G^eM)&e1)^au;e1=(~gS&~a)^aA;gS=e1^a;dR=((gj^f0)&gp)^au;gp=(~P&(k^c0))^~f5;f5=(~dq&~iF)^~w;gj=(f1&(cl^f_))^f6;f0=(~bc&dC)^w;eM=(~cZ&~(e^fb))^e^gy;G=(~c3&gu)^~i;gu=(a_&~gV)^~(e^e_);gV=(~eQ&~(hV^h1))^i;b7=(~fb&cZ)^gy;fb=(c3&~cw)^i;cw=(~a9&~a_)^~e_;a9=(eQ&e6)^~i;e6=(ev&(fk^d_))^~bT;e_=(~fe&~cb)^V;cb=e_^~fe;a_=(~er&(fn^d_))^fN;d_=(~g0&cc)^~V;cc=d_^~g0;gy=(eG&(S^cW))^f8;cZ=(ej&~hC)^q;fZ=(~cV&(S^c1))^~(eO^fD);jQ=(dr&eO)^~q;eO=(fa&~aK)^cU;jR=(dI&~(U^cU))^~y;cU=(~cs&~gW)^~(j^c9);jS=(g&gx)^y;gx=(ju&~fa)^~gO;gO=(~dI&~e5)^y;e5=((j^gW)&cs)^c9;gW=(~g&e4)^~y;e4=(~bd&(hp^hw))^~(fw^eb);bd=(ee&fw)^b;fw=(fG&(hq^cF))^fv^ea;fG=(dm&~fv)^~b;fv=(R&~(eH^ga))^~bI;bI=(a4&eS)^~w;cF=(~dw&~(k^cJ))^f2^bA;c9=(ek&~f2)^w;f2=(K&gX)^e^aW;cs=(dJ&~iV)^~i;fa=(~by&(e^dd))^~(bZ^dE);jT=(dH&bZ)^i;bZ=((e^gX)&~K)^aW;gX=(~dJ&L)^i;L=(dd&by)^~(b1^dE);dd=(~dH&~b1)^~i;b1=(~et&~(fm^ba))^~fM;by=(Z&bs)^V;bs=by^Z;dE=(O&~(fl^ba))^fL;ba=(ec&~fC)^~V;fC=ba^ec;V=(~b8&~(S^u))^f4;aW=(~cP&fV)^q;fV=(eF&~(S^bm))^~(eN^bF);K=(~eo&~eN)^~q;eN=(~dV&(hc^jA))^gP;gP=(~dM&a0)^~y;a0=(dX&aN)^~(bb^g6);jU=(~dK&~bb)^y;bb=(~(h3^hc)&dV)^~gQ;gQ=(dM&C)^y;C=(~(j^aN)&~dX)^aZ^g6;aN=(dK&~aZ)^~y;aZ=((ah^b9)&~(d6^hu))^~(fz^gZ);dX=(~eg&~fz)^b;fz=(~X&~(hr^di))^fx^fi;X=(~dn&fx)^~b;fx=((hs^bw)&~(aP^iw))^fy^ea;bw=(~dm&fy)^~b;fy=((ht^fd^hw)&ii)^~(ft^eb);j=(~ee&~ft)^b;ft=(~a8&dc)^~(B^cv);dV=(eK&(B^dU))^z;jV=(aY&bJ)^gB;jW=(dz&~hQ)^~z;jX=((B^dc)&a8)^~cv;cv=(~eK&~dU)^~z;dU=((B^bJ)&~aY)^B^gB;bJ=(~dz&hO)^z;gB=(c0&P)^~fX;c0=(dq&cQ)^w;fX=((dC^f_)&~f1)^k^f6;f_=(bc&~cl)^~w;cl=((fk^ed)&ev)^bT;ev=(~(fn^ef)&~er)^~fN;fN=(b4&cz)^~c7;c7=(~gz&~cq)^m;gz=(~bL&(gm^bj))^b3;gm=(~dF&dW)^~m;dW=(~c_&~b4)^c^gv;c_=(cq&~gt)^~m;gt=(~aL&bL)^~(Y^b3);b3=(dF&a6)^m;a6=(cW&~eG)^S^f8;f8=(~ej&hB)^~q;cW=(c1&cV)^~(eJ^fD);cV=(~dr&~eJ)^q;eJ=(it&(d2^fd^di))^fs^fi;c1=(dn&~fs)^~b;fs=(~b9&(d7^fd^hu))^~(fu^gZ);eG=(eg&fu)^b;fu=(gA&~x)^~gF;aL=(~dD&~e8)^z;e8=(~l&~bE)^B^gH;bL=(~eT&gw)^~z;gw=(~(B^x)&~gA)^~(B^gF);x=(dD&db)^~z;db=(~(B^bE)&l)^gH;gH=(eT&~e7)^z;e7=(~(eS^ga)&~R)^~f3;ga=(~a4&~eH)^w;eH=(~cJ&dw)^dx^bA;cJ=(~ek&dx)^~w;dx=(~et&(fm^ef))^fM;fM=(O&~(fl^ed))^~fL;fL=(~a1&~(bP^bn))^~(e9^dG);bn=(c5&e9)^m;e9=(e3&~(Y^gL))^gI;O=(dA&~hR)^~m;fl=(bO&a1)^bP^dG;bO=(~c5&bP)^~m;bP=(gL&~e3)^~(Y^gI);gL=(~dA&~hL)^m;gI=(~u&b8)^S^f4;u=(cP&~eI)^~q;eI=(~bm&~eF)^~(bz^bF);bm=(eo&bz)^q;bz=h6|hd;eF=h8|cK;bF=h7|hg;f4=aO|aS;b8=aJ|bX;e3=cX|eA;a1=hh|aR;dG=du|eC;ed=gD|~aJ;et=gE|~cX;fm=aM|~hh;ef=gT|~du;dw=gr|bC;bA=gs|fF;eS=c8|jL;f3=gn|gl;R=ez|he;bE=eB|ds;l=dv|bB;gF=eD|dt;gA=hf|dP;gv=dT|eZ;b4=hi|b2;c=dS|e0;bj=gC|~hf;cz=gN|~dT;er=gG|~hi;fn=H|~dS;bT=jJ|cM;fk=fr|bf;f6=jM|jN;dC=fY|eL;f1=bx|em;P=gk|jP;aY=eW|ex;dc=go|cY;a8=aU|en;jY=aV|bR;jZ=hk|eq;j0=ce|b5;j1=gJ|~aU;j2=fH|~aV;j3=r|~hk;j4=gK|~ce;j5=~hd|jI;j6=~cK|bU;j7=~hg|cm;j8=~aS|fU;j9=bH|fK;j_=cC|cO;ka=bt|jO;kb=fB|cf;kc=hj|cj;kd=da|br;ke=W|eX;kf=dR|e1;kg=fE|~hj;kh=f|~da;ki=gM|~W;kj=gS|~dR;kk=~he|cR;kl=~ds|f9;km=~bB|gc;kn=~dt|cI;ob(0,0)=~(((~dq&cg)^~w)|~dl|((iA&~(J^ep))^~fP)|bz);ob(0,1)=~(~hJ|((~d3&~(J^hF))^~(fA^f7))|((a4&~f7)^~w)|eF);ob(0,2)=~(((ej&bK)^q)|((~a7&(n^iC))^bK^g3)|~iI|bF);ob(0,3)=~(((bW&(n^iG))^hv^v)|((~cP&~v)^q)|~fS|f4);ob(0,4)=~(((c3&~cS)^i)|~jh|(((T^jz)&~e2)^~(T^i3))|b8);ob(0,5)=~(~dO|((~(dQ^dY)&gh)^~(T^jg))|((~dJ&(T^eP))^i)|e3);ob(0,6)=~(((~dI&ja)^y)|((~cr&~jb)^~(ja^U))|fc|a1);ob(0,7)=~((((hc^jC)&bu)^~jn)|((dM&~i_)^y)|jB|dG);ob(0,8)=~(((~c3&~c4)^~i)|~(c4^jd)|((e2&~jz)^i3)|ed);ob(0,9)=~(~dQ|((~gh&(dO^dY))^jg)|((dJ&eP)^~i)|et);ob(0,10)=~(((dI&dL)^~y)|((jb&dh)^dL^U)|(d^fc)|fm);ob(0,11)=~(((~bu&~(hc^jB))^jm)|((~dM&~hU)^~y)|jC|ef);ob(0,12)=~((fq^~fe)|~(gY^eh)|((dp&~(id^cG))^~fg)|dw);ob(0,13)=~(~(d0^b_)|((~iu&(ib^h9))^~fj)|(bq^Z)|bA);ob(0,14)=~(((ee&~ij)^b)|(((ah^cD)&~(df^hl^ii^hw))^~(ij^eb))|(p^hl^de)|eS);ob(0,15)=~(((~(bQ^b9)&~(df^cL^hu^b9))^~(ip^gZ))|((~eg&ip)^b)|(p^cL^g4)|f3);ob(0,16)=~(((~bc&~I)^w)|((~iE&(J^es))^el)|~(I^d9)|R);ob(0,17)=~(((ei&(J^iD))^iT)|((ek&hK)^w)|~iM|bE);ob(0,18)=~(((dr&~ci)^~q)|~fT|((hD&~(n^iH))^~(fD^ci))|l);ob(0,19)=~(~ff|((~iz&~(n^iB))^~bD)|((~eo&hE)^~q)|gF);ob(0,20)=~(((eQ&je)^~i)|(((T^jF)&eU)^i8)|~dN|gA);ob(0,21)=~(((~g9&~(cA^jE))^i7)|((~dH&~bM)^~i)|~jD|gv);ob(0,22)=~(((~g&~hX)^~y)|jo|((~gi&i5)^hX^g7)|b4);ob(0,23)=~(bp|(((d^h)&~i4)^i9^g6)|((dK&i9)^~y)|c);ob(0,24)=~(((~eQ&dy)^i)|((~eU&~jF)^~dB)|~(dy^h1)|bj);ob(0,25)=~(((g9&~(jD^jE))^~(T^i7))|((dH&~hS)^i)|~cA|cz);ob(0,26)=~(((g&~ha)^y)|(ha^jj)|((~i5&bN)^~(ha^g7))|er);ob(0,27)=~(jl|((i4&~h)^~(hT^g6))|((~dK&hT)^y)|fn);ob(0,28)=~((jK^~g0)|((~fp&~(ic^cG))^bh)|~(ih^g2)|bT);ob(0,29)=~(((hx&~(ie^cG^dp))^bS)|(ge^ec)|~fh|fk);ob(0,30)=~(((dm&in)^~b)|(d5^p^g1)|((~fo&(d5^fd^d8))^in^ea)|f6);ob(0,31)=~((d4^p^ca)|((iq&(df^d4^di^it))^il^fi)|((~dn&~il)^~b)|dC);ob(1,0)=~((bv^p^hy)|((~dm&~dk)^~b)|((~(bv^d8)&~iw)^dk^ea)|f1);ob(1,1)=~(((a5&~(ho^dg^ix))^ik^fi)|((dn&ik)^~b)|~(dg^p^aQ)|P);ob(1,2)=~(~eh|fq|((~(id^h_)&dp)^fg)|aY);ob(1,3)=~(((~iu&~(ib^ia))^fj)|bq|b_|dc);ob(1,4)=~(((~eK&~bk)^~z)|~jx|((~hM&~(s^iX))^jf)|a8);\
ob(1,5)=~(~(s^cy)|((hP&~(s^i0))^cu)|((dD&(g5^cu))^~z)|jY);ob(1,6)=~(((~(M^eR)&cq)^~m)|((gd&jv)^M^D)|(M^bg)|jZ);ob(1,7)=~(((~eV&(iY^eV))^M^ew)|((~c5&~cn)^~m)|(cn^gR)|j0);ob(1,8)=~(((eK&~co)^z)|~(s^jx)|((hM&~iX)^~(s^jf))|j1);ob(1,9)=~(~cy|((~hP&~i0)^~fW)|((~dD&b0)^z)|j2);ob(1,10)=~(((eR&~cq)^m)|((eY&(M^jv))^~D)|bg|j3);ob(1,11)=~(((h2&(iY^h2))^~ew)|((c5&~bi)^m)|(bi^gR)|j4);ob(1,12)=~(((dq&(iN^g8))^w)|~iN|((~iA&~ep)^J^fP)|j5);ob(1,13)=~(~(J^hJ)|((iL&~hF)^fA^fQ)|((~a4&~fQ)^w)|j6);ob(1,14)=~(((~ej&iJ)^~q)|((a7&iC)^~(g3^iJ))|~(n^iI)|j7);ob(1,15)=~(((~bW&iG)^~(hv^N))|((cP&~N)^~q)|~(N^eE)|j8);ob(1,16)=~((d1^p^dZ)|((~ee&io)^b)|((~(hm^d1^iv)&cD)^~(io^eb))|j9);ob(1,17)=~(((~(aP^b9)&~(hn^dj^ix))^~(im^gZ))|~(dj^p^hA)|((eg&~im)^b)|j_);ob(1,18)=~((ih^ir)|jK|(((ic^ia)&~fp)^~bh)|ka);ob(1,19)=~(((hx&(ie^h_))^~bS)|~(gY^fh)|ge|kb);ob(1,20)=~(((~dz&(s^g_))^z)|((iZ&(s^i1))^~(s^ct))|~(s^bV)|kc);ob(1,21)=~(((~hN&(s^iW))^~(s^jc))|((eT&~(b6^bo))^z)|~bo|kd);ob(1,22)=~(((dF&~h4)^m)|gU|((jH&~(gf^jH))^~(hG^h4))|ke);ob(1,23)=~(E|((~bY&~cT)^~(hH^h0))|((~dA&h0)^m)|kf);ob(1,24)=~(((dz&g_)^~z)|((~iZ&i1)^ct)|~bV|kg);ob(1,25)=~(((hN&iW)^jc)|((~eT&~cp)^~z)|~be|kh);ob(1,26)=~(((~dF&~i6)^~m)|js|((~cB&~(gf^cB))^hG^i6)|ki);ob(1,27)=~(jy|((i2&~(M^cT))^hH^hW)|((dA&hW)^~m)|kj);ob(1,28)=~(((bc&~ch)^~w)|((~iK&es)^~(J^el))|~(ch^d9)|kk);ob(1,29)=~(((~ei&iD)^~(J^iT))|((~ek&iU)^~w)|~(ey^iU)|kl);ob(1,30)=~(((~dr&~cH)^q)|~fR|((~hD&~iH)^fD^cH)|km);ob(1,31)=~(~(hI^iP)|((iz&~iB)^fO)|((eo&iP)^q)|kn);ob(2,0)=~((f5^~dq)|gp|~F|hd|~jI);ob(2,1)=~(fv|(bI^a4)|~F|cK|~bU);ob(2,2)=~((cZ^ej)|gy|~aT|hg|~cm);ob(2,3)=~(V|(aW^~cP)|~aT|aS|~fU);ob(2,4)=~((fb^c3)|b7|~gD|~A|aJ);ob(2,5)=~(bZ|(gX^~dJ)|~gE|~A|cX);ob(2,6)=~((gO^~dI)|gx|~aM|Q|hh);ob(2,7)=~(bb|(gQ^dM)|~gT|Q|du);ob(2,8)=~((G^~c3)|eM|~A|~aJ|~bX);ob(2,9)=~(f2|(cs^dJ)|~A|~cX|~eA);ob(2,10)=~((jR^dI)|eO|Q|~hh|~aR);ob(2,11)=~(eN|(gP^~dM)|Q|~du|~eC);ob(2,12)=~(cb|e6|a3|bC|(gr^a));ob(2,13)=~(b1|bs|a3|fF|(gs^a));ob(2,14)=~((bd^ee)|e4|~aP|jL|(c8^a));ob(2,15)=~(aZ|(dX^~eg)|~aP|gl|(gn^a));ob(2,16)=~((f0^~bc)|gj|~F|he|~cR);ob(2,17)=~(cF|(c9^ek)|~F|ds|~f9);ob(2,18)=~((jQ^dr)|fZ|~aT|bB|~gc);ob(2,19)=~(fV|(K^~eo)|~aT|dt|~cI);ob(2,20)=~((a9^eQ)|cw|~gC|~A|hf);ob(2,21)=~(L|(dd^~dH)|~gN|~A|dT);ob(2,22)=~((gW^~g)|e5|~gG|Q|hi);ob(2,23)=~(C|(aN^dK)|~H|Q|dS);ob(2,24)=~((gV^~eQ)|gu|~A|~hf|~dP);ob(2,25)=~(fa|(jT^dH)|~A|~dT|~eZ);ob(2,26)=~((jS^g)|cU|Q|~hi|~b2);ob(2,27)=~(a0|(jU^~dK)|Q|~dS|~e0);ob(2,28)=~(cc|a_|a3|cM|(jJ^~a));ob(2,29)=~(dE|fC|a3|bf|(fr^~a));ob(2,30)=~((fG^dm)|fw|~aP|jN|(jM^~a));ob(2,31)=~(fz|(X^~dn)|~aP|eL|(fY^~a));ob(3,0)=~((bw^~dm)|fx|aP|em|(bx^a));ob(3,1)=~(eJ|(c1^dn)|aP|jP|(gk^a));ob(3,2)=~(e_|cl|a3|ex|(eW^a));ob(3,3)=~(dx|by|a3|cY|(go^a));ob(3,4)=~((cv^~eK)|jX|~gJ|~aX|aU);ob(3,5)=~(gw|(x^dD)|~fH|~aX|aV);ob(3,6)=~((c_^cq)|dW|~r|bl|hk);ob(3,7)=~(fl|(bO^~c5)|~gK|bl|ce);ob(3,8)=~((dV^eK)|ft|~aX|~aU|~en);ob(3,9)=~(fu|(aL^~dD)|~aX|~aV|~bR);ob(3,10)=~((c7^~cq)|fN|bl|~hk|~eq);ob(3,11)=~(fL|(bn^c5)|bl|~ce|~b5);ob(3,12)=~((c0^dq)|gB|~h6|~F|~hd);ob(3,13)=~(e7|(ga^~a4)|~h8|~F|~cK);ob(3,14)=~((f8^~ej)|a6|~h7|~aT|~hg);ob(3,15)=~(gI|(u^cP)|~aO|~aT|~aS);ob(3,16)=~((j^~ee)|fy|aP|fK|(bH^~a));ob(3,17)=~(fs|(eG^eg)|aP|cO|(cC^~a));ob(3,18)=~(d_|ev|a3|jO|(bt^~a));ob(3,19)=~(fM|ba|a3|cf|(fB^~a));ob(3,20)=~((bJ^~dz)|dU|~fE|~aX|hj);ob(3,21)=~(db|(gH^eT)|~f|~aX|da);ob(3,22)=~((b3^dF)|gt|~gM|bl|W);ob(3,23)=~(bP|(gL^~dA)|~gS|bl|dR);ob(3,24)=~((jW^dz)|jV|~aX|~hj|~cj);ob(3,25)=~(e8|(bL^~eT)|~aX|~da|~br);ob(3,26)=~((gm^~dF)|gz|bl|~W|~eX);ob(3,27)=~(e9|(O^dA)|bl|~dR|~e1);ob(3,28)=~((f_^bc)|fX|~ez|~F|~he);ob(3,29)=~(eH|(cJ^~ek)|~eB|~F|~ds);ob(3,30)=~((cV^~dr)|cW|~dv|~aT|~bB);ob(3,31)=~(eI|(bm^eo)|~eD|~aT|~dt);ob(4,0)=~(f5|~(iF^g8)|~gp|bz);ob(4,1)=~(~iR|~fv|bI|eF);ob(4,2)=~(cZ|~gy|~(hC^cN)|bF);ob(4,3)=~(~V|aW|~(S^iO)|f4);ob(4,4)=~(fb|(e^hb)|~b7|b8);ob(4,5)=~(jk|~bZ|gX|e3);ob(4,6)=~(gO|~gx|(aK^h5)|a1);ob(4,7)=~(~bb|gQ|jA|dG);ob(4,8)=~(G|~hb|~eM|ed);ob(4,9)=~(~(iV^c2)|~f2|cs|et);ob(4,10)=~(jR|~eO|(ju^h5)|fm);ob(4,11)=~(~eN|gP|h3|ef);ob(4,12)=~(e_|~(gY^iy)|~e6|dw);ob(4,13)=~(~(cE^hz)|~b1|by|bA);ob(4,14)=~(bd|~e4|(o^hp^de)|eS);ob(4,15)=~(~aZ|dX|(o^d6^g4)|f3);ob(4,16)=~(f0|~gj|~ck|R);ob(4,17)=~(~cF|c9|~(k^iQ)|bE);ob(4,18)=~(jQ|~iS|~fZ|l);ob(4,19)=~(~gb|~fV|K|gF);ob(4,20)=~(a9|~cw|hY|gA);ob(4,21)=~(~L|dd|c6|gv);ob(4,22)=~(gW|ji|~e5|b4);ob(4,23)=~(jt|~C|aN|c);ob(4,24)=~(gV|~gu|~hV|bj);ob(4,25)=~(~fa|jT|~cd|cz);ob(4,26)=~(jS|hZ|~cU|er);ob(4,27)=~(gg|~a0|jU|fn);ob(4,28)=~(d_|~a_|~is|bT);ob(4,29)=~(~dE|ba|~(ig^fJ)|fk);ob(4,30)=~(fG|(o^hq^g1)|~fw|f6);ob(4,31)=~((o^hr^ca)|~fz|X|dC);ob(5,0)=~((hs^o^hy)|bw|~fx|f1);ob(5,1)=~(~eJ|c1|~(o^d2^aQ)|P);ob(5,2)=~(~iy|cb|~cl|aY);ob(5,3)=~(~dx|(cE^bG)|bs|dc);ob(5,4)=~(cv|jq|~jX|a8);ob(5,5)=~((B^jp)|~gw|x|jY);ob(5,6)=~(c_|~dW|(Y^a2)|jZ);ob(5,7)=~(~fl|bO|jr|j0);ob(5,8)=~(dV|~fI|~ft|j1);ob(5,9)=~(~jp|~fu|aL|j2);ob(5,10)=~(c7|~fN|a2|j3);ob(5,11)=~(~fL|bn|cx|j4);ob(5,12)=~(c0|(cQ^g8)|~gB|j5);ob(5,13)=~((k^iR)|~e7|ga|j6);ob(5,14)=~(f8|~a6|(hB^cN)|j7);ob(5,15)=~(~gI|u|iO|j8);ob(5,16)=~((ht^o^dZ)|j|~fy|j9);ob(5,17)=~(~fs|~(o^d7^hA)|eG|j_);ob(5,18)=~(cc|(d0^is)|~ev|ka);ob(5,19)=~(~fM|~(ig^t)|fC|kb);ob(5,20)=~(bJ|~dU|(hO^gq)|kc);ob(5,21)=~(~db|gH|(B^eu)|kd);ob(5,22)=~(b3|(Y^jw)|~gt|ke);ob(5,23)=~((hL^jG)|~bP|gL|kf);ob(5,24)=~(jW|~jV|~(hQ^gq)|kg);ob(5,25)=~(~e8|bL|~eu|kh);ob(5,26)=~(gm|jw|~gz|ki);ob(5,27)=~((hR^jG)|~e9|O|kj);ob(5,28)=~(f_|~fX|(k^ck)|kk);ob(5,29)=~(~eH|cJ|iQ|kl);ob(5,30)=~(cV|(S^iS)|~cW|km);ob(5,31)=~((S^gb)|~eI|bm|kn);}while(0)
#endif
#ifndef r5
#define r5 
#define xi 6u
#define zy 1597u
#define zl 470u
#define zK 704u
#define zt 2771u
#define qZ(ob)\
do{u16 W,a,X,bB,d,M,i,g,e,Y,bp,J,aT,bC,a_,cv,Z,bD,cw,l,bE,t,E,cx,j,bF,n,bG,bq,cy,aJ,P,cz,b,e5,cA,K,aU,bH,dU,ba,gS,dh,c,hE,di,aV,aW,bI,bJ,k,bK,bb,cB,b4,a1,b5,cC,dj,dV,Q,u,dk,aK,a2,o,b6,R,S,dl,T,v,dW,gT,dm,dX,bL,N,p,br,F,dn,cD,dY,g_,cE,bc,dp,e6,bs,dZ,cF,q,a3,hF,e7,gU,d0,dq,w,aL,d1,a4,e8,bt,d2,e9,cG,e_,bM,d3,bd,f,cH,d4,fa,cI,fb,bN,cJ,aX,aM,fc,cK,fd,hG,b7,ha,aN,aO,a5,bO,be,b8,bP,hb,dr,ds,hc,d5,bu,bQ,b9,hd,aP,fe,d6,ff,bv,hH,hI,hJ,aY,x,y,bf,cL,bg,cM,hK,cN,fg,aQ,bR,gV,a6,G,b_,h,z,A,ca,cO,dt,fh,fi,fj,fk,fl,fm,fn,fo,bS,du,cP,fp,a7,r,fq,cb,bT,B,cc,gW,a8,cQ,bU,hL,hM,hN,hO,hP,hQ,hR,hS,fr,fs,ft,C,fu,hT,cR,d7,gX,d8,cd,d9,d_,bV,fv,fw,fx,fy,fz,ce,m,ea,fA,eb,gY,ec,ed,dv,ee,bh,fB,U,bW,D,cS,cf,cg,H,fC,hU,fD,aR,ef,fE,ch,he,cT,cU,bX,aS,fF,fG,hf,fH,fI,eg,fJ,fK,bY,hV,dw,fL,hW,eh,ei,dx,hX,s,hY,hZ,fM,fN,h0,dy,ej,h1,fO,h2,dz,h3,ek,cV,fP,el,fQ,h4,V,L,bi,I,bZ,dA,em,dB,fR,bj,cW,ci,bk,fS,cX,fT,fU,b0,cj,O,ck,cY,aZ,b1,dC,en,dD,bl,a9,eo,b2,cZ,c0,cl,bm,c1,cm,c2,dE,c3,ep,bn,bw,eq,er,c4,es,et,fV,a0,eu,bx,c5,fW,ev,by,dF,ew,cn,co,cp,fX,fY,dG,ex,fZ,f0,c6,ey,ez,dH,eA,dI,eB,c7,f1,f2,hg,h5,h6,h7,gZ,hh,f3,f4,f5,f6,hi,g0,cq,bz,c8,dJ,f7,h8,hj,hk,eC,hl,eD,h9,f8,f9,h_,ia,hm,eE,dK,g1,eF,f_,eG,ib,g2,eH,cr,ga,g3,c9,ic,id,hn,gb,gc,ie,dL,ig,ih,eI,eJ,eK,gd,bA,ge,eL,cs,eM,ct,c_,bo,gf,gg,eN,gh,gi,gj,da,db,eO,dc,dd,gk,gl,gm,eP,gn,eQ,b3,de,dM,g4,dN,dO,df,eR,dg,dP,dQ,g5,ho,eS,eT,eU,ii,ij,hp,eV,go,eW,gp,eX,ik,hq,hr,hs,ht,g6,gq,hu,gr,cu,gs,il,hv,hw,im,dR,gt,in,gu,io,gv,gw,gx,ip,gy,eY,eZ,dS,iq,ir,is,hx,it,gz,gA,e0,e1,iu,gB,gC,gD,gE,hy,hz,dT,iv,iw,gF,ix,iy,gG,iz,gH,iA,iB,iC,iD,iE,gI,iF,iG,iH,iI,gJ,iJ,gK,e2,e3,gL,gM,gN,iK,iL,gO,iM,gP,e4,iN,hA,hB,gQ,gR,iO,hC,iP,iQ,iR,iS,g7,iT,iU,iV,hD,iW,iX,g8,iY,iZ,g9,i0,i1,i2,i3,i4,i5,i6,i7,i8,i9,i_,ja,jb,jc,jd;W=at^aw;a=ad^aA;X=ap^aq;bB=aa^ab;d=ab^au;M=aa^aA;i=ai^ao;g=ai^ap;e=an^ao;Y=ab^as;bp=aw^ax;J=av^W;aT=ac^X;bC=ay^av^aA;a_=ai^ab^aw;cv=at^J;Z=au^J;bD=aj^an^au^X;X=as^aT;cw=au^ah^bB;l=ah^bC;bE=M^bC;t=av^a_;E=ay^aj^i;cx=ap^cv;j=cv^Z;bF=ai^bD;n=ax^l;bG=ax^bE;bq=bB^bE;cy=ax^E;aJ=aT^j;P=ax^bF;cz=aT^bF;bF=ap^bG;b=ay^aJ;e5=aj^aJ;aJ=as^P;cA=ab^cz;K=aw^bF;aU=ad^b;bH=bB^J^b;b=ax^K;dU=ab^aU;ba=ab^bH;gS=ah^b;dh=l^e5^aU;c=ai^dh;hE=aU^c;di=ax^hE;aV=~aw&~ax;aW=~av&~aw;bI=~ah&~(M^bG);bJ=~ah&bC;k=bE&~as;bK=aa&ab;bb=ai^bI;cB=at^k;b4=at^(~bG&~as);a1=ax^aW;b5=aw^bI;bI=ai^bJ;cC=ah^(~ah&~ai);dj=as^cB;dV=ah^bI;Q=bI^bC;u=cB^a_;dk=dj^a_;aK=bC^dV;a2=a1^cv;o=aV^l;b6=aa^u;R=aV^E;S=cC^E;dl=bb^n;T=ah^o;v=bp^o;dW=b4^bG;gT=as^b6;dm=ah^b6;dX=i^b6;bL=bp^R;N=cC^R;p=ax^S;br=l^S;F=bp^T;dn=as^dW;cD=i^gT;dY=aa^dm;g_=as^dm;cE=E^br;bc=bG^dn;bG=ab^dn;dp=aa^cD;e6=e^cD;bs=as^dY;dZ=bK^aU;cF=aV^aU;q=aV^b;a3=bJ^cC^d^bD^bF;bD=a_^bc;hF=aa^bG;e7=e^dp;gU=as^e6;d0=bB^dZ;dq=bp^cF;w=bp^q;aL=aa^a3;d1=i^bD;a4=aa^bD;e8=as^e7;bt=aU^d0;d2=bK^dq;e9=ab^dq;cG=e^d1;e_=aa^d1;bM=ah^a4;d3=e^e8;bd=d2^e9;f=d2^c;cH=as^cG;d4=e^e_;fa=aa^bM;cI=cA^bd;fb=bd^f;bN=as^fa;cJ=bB^cI;aX=ah^bN;aM=g^aX;fc=i^aX;cK=aa^aM;fd=aa^fc;hG=K^cK;b7=e^fd;ha=aa^hG;aN=~ah&F;aO=(M^F)&~as;F=ax&~aW;a5=W&~b4;b4=~aX&~bb;bO=K&aM;aM=bc&W;bc=bD&~bb;be=K&~(g^bD);bD=~ah&T;b8=(M^T)&~as;bP=W&~cB;hb=u&~bI;dr=b&~(g^u);ds=dj&W;hc=~dk&~bI;d5=b&(g^dk);bu=a4&~bb;a4=(K^hF)&~K;bQ=~(aa^aX)&~bb;aX=~cK&~K;cK=~gT&~bI;bb=~b&~(dj^bq);dj=b6&~bI;b9=~b&(cB^bq);cB=~dk&dV;dk=u&dV;u=(av^aW)&~bp;hd=b6&dV;b6=~gT&dV;aP=bN&~dl;fe=~fa&~dl;fa=~dY&aK;d6=bs&aK;ff=~bM&~dl;bv=(aa^bN)&~dl;dl=g_&aK;hH=~dm&aK;hI=bs&Q;hJ=~dY&Q;dY=~dm&Q;dm=g_&Q;aY=at^aO;x=ai^bD;y=ai^aN;bf=at^b8;cL=k^bP;bg=ds^d5;cM=a5^aX;hK=bP^dr;cN=aw^aN;aN=bc^be;fg=b4^bO;aQ=as^aY;bR=as^bf;gV=d^cL;d=a5^fg;a6=F^bC;G=aQ^a_;b_=bR^a_;a_=bQ^cM^d;h=a1^a6;z=ah^a6;A=F^bE;bE=gV^Q;Q=as^G;ca=aa^G;cO=as^b_;dt=i^b_;fh=cK^E;fi=cB^E;fj=dj^E;fk=dk^E;fl=hd^E;fm=b6^E;fn=hb^E;fo=hc^E;bS=F^E;E=gV^aK;aK=a5^j;a5=aM^j;du=bP^j;cP=ds^j;fp=bg^k^X;k=a1^z;a7=x^o;r=cx^A;fq=aa^bE;cb=i^Q;bT=g^Q;B=aa^Q;cc=aa^cO;gW=e^dt;a8=u^R;cQ=a1^bS;bU=cC^bS;hL=d6^S;hM=dl^S;hN=hI^S;hO=dm^S;hP=dY^S;hQ=hH^S;hR=fa^S;hS=hJ^S;S=bQ^cy;fr=b4^cy;fs=bc^cy;ft=bu^cy;cy=aw^bJ^cP;bJ=aO^P;aO=u^T;T=y^v;C=a1^r;fu=aK^dW;hT=l^fq;cR=as^cb;d7=aa^cb;gX=e^cb;d8=ah^B;cd=i^cc;d9=g^cc;d_=aa^gW;bV=a2^a8;fv=bv^p;fw=fe^p;fx=aP^p;fy=ff^p;p=y^br;fz=cz^bJ;ce=y^bJ;m=ah^aO;ea=cL^aT^bF;cL=a5^dn;fA=e^cR;eb=aa^cR;gY=aa^gX;ec=as^d8;ed=as^cd;dv=aa^cd;ee=e^cd;bh=aa^d9;fB=hK^aU;aU=be^bH;bH=Y^fz;U=as^ce;bW=br^m;D=a2^m;cS=e5^m;e5=cK^b;cK=cy^bs;bs=aa^fA;cf=aa^ec;cg=e^dv;H=as^bh;fC=ds^bb^dZ;ds=bg^dU;bg=F^dU;hU=b^fB;fD=bO^ba;aR=ah^D;ef=dr^ab^ea;fE=bK^b9^ea;ea=dr^a3;dr=d5^a3;d5=ah^cK;a3=as^cf;ch=aa^H;he=bP^b9^d0;bP=cM^ax^dZ;cM=b^fC;dZ=b^ds;cT=ab^bg;cU=a1^bg;bX=cS^dh;aS=M^aR;fF=b^ef;fG=b^fE;hf=bb^aL;bb=b9^aL;b9=l^d5;aL=g^ch;fH=aM^a4^ax^d0;d0=b^he;fI=cS^bt;cS=ab^cU;eg=a2^bX;fJ=bQ^c;fK=b4^c;b4=cM^c;bY=a2^aS;hV=gS^d6^dr;dw=cE^hf;fL=fs^cG;hW=fw^cG;cG=b5^a5^bM;bM=aa^b9;eh=dn^fH;ei=ba^aX^bt;ba=bt^cS;dx=ab^eg;hX=bP^fJ;s=cx^bY;cx=fr^cH;hY=fx^cH;cH=ft^d4;hZ=fy^d4;d4=aa^cG;fM=n^cG;fN=dw^bM;h0=bu^c^eh;dy=fu^ei;ej=bd^dx;h1=dW^hX;dW=aM^aN^di;aM=d^di;d=a2^s;di=b5^aK^bN;bN=n^d4;b5=fN^cJ;fO=fJ^h1;fJ=dn^dW;h2=ab^aM;dz=n^di;h3=aa^di;ek=cJ^bQ^dy;bQ=bc^c^fJ;bc=aa^dz;cV=dz^ek;fP=dy^eh^fO;el=a_^cV;fQ=S^b7;h4=fv^b7;b7=fg^el;fg=aM^ha;aM=cV^ha;cV=aN^b7;aN=cC^n^b7;cC=be^fe^aN;fe=bO^aP^aN;aP=aa^aN;aN=a4^bu^b7;b7=a4^ff^aP;ff=aX^bv^aP;aP=~W&~aY;aY=~Q&~y;Q=w&~bT;bv=aQ&~W;aQ=G&~y;aX=w&(g^G);G=~ah&a6;a6=A&~as;A=~W&~bf;bf=cO&~x;a4=~q&bh;bh=bR&~W;bR=~b_&~x;W=~q&~H;H=~(M^h)&~as;M=ca&~y;bu=~B&~y;B=(aa^bT)&~w;bT=~aL&~x;bO=ch&q;ch=cc&~x;be=~d9&q;d9=~ah&aO;aO=~aS&~as;aS=at^aO;V=ai^G;L=ai^d9;bi=at^a6;I=ai^(~ah&~h);h=ai^(~ah&~aR);aR=at^H;bZ=at^(bY&~as);bY=b8^A;dA=bv^aX;em=bv^(~(g^ca)&~w);ca=aP^B;dB=aP^Q;fR=ch^be;bj=as^bi;cW=as^aR;ci=as^bZ;bk=aQ^dA;fS=M^em;cX=bu^ca;fT=aY^dB;fU=d9^Z;b0=G^Z;G=bY^cw;Z=aR^t;cj=bZ^t;O=aS^t;ck=bj^t;cY=cW^t;aZ=ci^t;b1=bi^t;dC=aP^j;aP=A^j;en=bh^j;dD=bv^j;bv=x^G;bl=V^z;a9=aa^Z;eo=ah^Z;b2=g^cj;cZ=i^cj;c0=ah^O;cl=i^O;bm=aa^O;c1=g^O;cm=as^O;c2=ah^ck;dE=i^cY;c3=ah^aZ;ep=i^aZ;bn=aa^b1;bw=g^b1;eq=ah^b1;er=bT^R;c4=ch^R;es=bf^R;et=bR^R;R=a6^aT^a2;a6=H^X^a2;X=cN^dD;aT=bY^P;bY=aa^bv;P=I^k;fV=G^a7;G=bj^F^bq;F=g^a9;bq=as^a9;a0=aa^b2;eu=aa^cZ;bx=e^cZ;c5=as^cl;fW=ah^bm;ev=i^bm;by=as^c1;dF=as^dE;ew=as^c3;cn=aa^c3;co=as^bn;cp=ah^bn;fX=x^c4;fY=gW^et;dG=aY^bL;aY=aQ^bL;aQ=M^bL;M=bu^bL;bu=((ah^b_)&a7)^N;b_=(~(ah^cc)&a7)^N;cc=(~(ah^cO)&a7)^N;cO=((ah^aL)&a7)^N;aL=I^br;N=h^br;br=Y^R;bL=Y^a6;Y=b8^bh^aJ;b8=fR^aT;ex=a4^aT;fZ=o^bY;f0=er^d_;c6=aa^F;ey=as^bx;ez=aa^bx;dH=e^c5;eA=aa^c5;dI=aa^dF;eB=as^cn;c7=i^co;i=as^cp;f1=y^dG;f2=y^aQ;hg=a7^bu;h5=a7^b_;h6=a7^cO;h7=d_^cO;d_=(~ec&T)^p;gZ=(d8&T)^p;d8=(~cf&T)^p;hh=(a3&~(T^a3))^p;p=aO^aW^aJ;aO=bT^bO^Y;aJ=aT^Y;f3=bf^ex;f4=fT^ce;f5=cX^ce;ce=H^cw^P;H=L^m;cw=aY^fA;f6=M^gY;hi=X^ec;ec=b_^ee;g0=aa^ey;cq=aa^dH;bz=e^dI;c8=as^c7;dJ=aa^c7;f7=gX^f1;h8=T^gZ;hj=T^d8;hk=T^hh;eC=aV^bh^dU;bh=A^a4^cF;cF=cz^p;aV=as^p;dU=bY^aJ;hl=bv^aJ;aJ=bk^U;eD=fS^U;U=h^D;h9=d_^bs;f8=y^cw;f9=y^f6;h_=X^cf;X=v^hi;cf=es^cg;ia=cc^cg;cg=e^g0;hm=as^cq;eE=as^bz;dK=aa^c8;g1=e^c8;eF=e^dJ;f_=W^eC;eG=o^hl;ib=T^h9;g2=cN^dC^a3;a3=aa^X;cN=eD^X;eH=e^eE;cr=aa^eE;ga=e^dK;g3=as^g1;c9=bR^f_;ic=bf^bh^c;bf=aa^eG;id=bs^ib;hn=aa^g2;gb=v^g2;gc=aJ^a3;ie=aQ^cN;dL=as^cr;ig=c^c9;ih=cX^f;cX=v^hn;eI=aY^gc;eJ=Y^eC^c9;c9=bO^eC^bd;eC=bB^fS^f;fS=fT^fb;fT=hj^eI;f=aX^eI;eI=u^A^fR^fI;fR=ab^bk^fb;bk=aW^f;fb=W^f;W=bT^c^c9;A=aa^bk;u=cv^bk;aX=hk^Q^f;Q=cc^a4^f;f=aW^A;aW=cv^A;cv=be^f;a4=bO^f;bO=gZ^B^f;f=~J&~bi;bi=~b1&~V;b1=r&~bw;B=bj&~J;bj=ck&~V;ck=r&(as^bw);bw=~J&~aR;aR=Z&~I;Z=C&c6;Y=cW&~J;cW=~cY&~I;eK=C&~(as^c6);c6=co&~V;co=~r&~G;gd=~bn&~V;bn=~r&(as^G);G=~bq&~I;bA=(g^bq)&~C;ge=a9&~I;a9=~F&~C;F=J&~bZ;bZ=cj&~L;cj=~s&b2;b2=ci&J;ci=~aZ&~L;eL=~s&~(g^aZ);cs=J&~aS;aS=~O&~h;O=(t^cm)&J;t=cm&~h;cm=~d&by;J=~(aa^aZ)&~L;aZ=(as^a0)&s;eM=(g^a0)&~L;ct=~a0&s;a0=(as^bm)&~h;c_=~(aa^by)&d;by=~bm&~h;bo=(g^bm)&d;bm=O^c_;g=O^cm;gf=f^bn;gg=B^co;eN=f^b1;gh=B^ck;gi=Y^bA;gj=Y^eK;da=cs^bo;db=cs^(~d&~c1);c1=bw^a9;eO=bw^Z;dc=a0^bm;dd=t^g;gk=cs^j;cs=bw^j;gl=b2^j;gm=f^j;eP=O^j;O=B^j;gn=F^j;eQ=Y^j;j=F^fU;b3=B^b0;B=f^b0;f=bi^bS;b0=gd^bS;de=bj^bS;dM=c6^bS;bS=b3^c2;g4=b2^fU^c3;fU=B^eq;dN=J^a8;dO=ci^a8;df=eM^a8;eR=bZ^a8;a8=ge^cQ;dg=G^cQ;dP=cW^cQ;dQ=aR^cQ;cQ=(~i&bl)^bU;g5=(eq&bl)^bU;eq=(cp&bl)^bU;ho=(~c2&bl)^bU;c2=V^f;bU=V^b0;eS=V^de;eT=V^dM;eU=z^bS;ii=j^ew;ij=aa^g4;hp=B^cp;B=t^bV;t=a0^bV;a0=by^bV;cp=L^dN;eV=L^dO;go=L^df;eW=L^eR;gp=I^a8;eX=I^dP;ik=bl^g5;hq=bl^eq;hr=bl^ho;hs=(~(aa^eo)&~P)^aL;ht=(~eo&~P)^aL;eo=((ah^cY)&~P)^aL;cY=((ah^bq)&~P)^aL;aL=(~(as^c0)&~U)^N;bq=(fW&~U)^N;g6=(~(as^fW)&~U)^N;fW=(c0&~U)^N;N=g4^m;c0=df^ez;gq=aa^eU;hu=j^eB;j=b3^i;b3=z^hp;i=dH^B;gr=h^t;cu=cl^aS^bV;bV=ey^eV;gs=bx^eW;il=P^hs;hv=P^eo;hw=P^cY;im=dH^aL;dR=dd^p;gt=dc^p;p=bw^ce;bw=(~ew&H)^bW;ew=(~eB&H)^bW;eB=(c3&H)^bW;c3=(cn&H)^bW;cn=aa^N;bW=dN^g0;in=g6^cq;gu=t^cq;\
cq=a8^bz;io=hs^bz;bz=m^hu;gv=aa^b3;gw=h^i;gx=h^cu;ip=e^cl^fW;gy=eN^bg;bg=da^aV;eY=db^aV;aV=h^dR;eZ=aa^p;dS=Y^as^ce;Y=bx^bw;ce=H^ew;iq=ez^ew;ez=H^eB;ir=g0^c3;is=aL^U;hx=bq^U;it=g6^U;gz=a0^hm;gA=dg^eE;e0=aa^bz;e1=b0^g1;iu=hr^eF;gB=dH^gw;dH=U^ip;gC=gh^cT;gD=gj^cU;cU=b2^eL^bX;bX=by^bg;gE=aS^eY;hy=k^eZ;hz=k^dS;dT=aa^dS;iv=H^Y;iw=ey^ez;ey=H^ir;gF=eX^cr;ix=hv^cr;cr=I^gA;iy=g5^ga;gG=f^ga;ga=cQ^g3;iz=e^dH;gH=gf^bK^cT;cT=eO^cS;cS=c^bi^gy;bi=db^eg;db=h^bX;bK=h^gE;iA=aa^hy;iB=aa^hz;iC=bx^iv;bx=dQ^dL;iD=ht^dL;iE=bl^ga;gI=b2^aZ^fI;b2=c^bj^gC;bj=c1^ba;fI=c^cW^gD;cW=ci^c^cU;iF=aS^c^bi;aS=da^bt^eg;da=I^bx;eg=P^iD;iG=J^gI;iH=c^gd^gH;gd=c^aR^cT;aR=gg^a1^ba;a1=gi^bB^ba;ba=F^cj^a2^dx;bB=dd^c^dx;dd=dL^da;iI=dL^eg;dL=c^ge^bj;ge=dc^c^ej;dc=F^ct^a2^ej;F=c^by^aS;by=cm^bk;cm=eL^bk;eL=cj^bk;cj=c^c6^aR;c6=c^G^a1;G=c^bZ^ba;bk=c_^A;c_=bo^A;bo=ct^A;ct=aZ^A;aZ=gB^by;A=e0^eL;a2=eK^u;eK=ck^u;ck=Z^u;Z=b1^u;b1=c^eM^dc;u=a9^aW;a9=co^aW;co=bA^aW;bA=bn^aW;bn=gr^bk;aW=hx^c_;gJ=a0^c_;c_=ce^bo;iJ=c3^ct;gK=cn^ct;ct=U^aV^aZ;e2=eV^N^cm;e3=eW^A;gL=eX^a2;gM=eS^eK;gN=dd^ck;iK=il^u;iL=cQ^a9;gO=dg^co;iM=hq^bA;gP=b3^bA;bA=db^gJ;e4=go^bz^bo;bo=cp^gK;iN=aa^ct;hA=D^bA;hB=aa^hA;gQ=D^hB;gR=bK^gQ;iO=iz^cu^gR;hC=(~(dB^e9)&a)^~ad;e9=hC^~a;iP=(gb&~(y^f4))^y^f7;iQ=(~cb&dG)^~w;dG=((dB^fz)&dC)^au;dB=(~(dA^dq)&~a)^ad;fz=dB^a;iR=(~a3&(y^aJ))^~cw;a3=(~cR&~aY)^w;aY=((dA^bH)&dD)^au;dA=(gy&a)^aA;gy=dA^~a;cw=(gv&~(c2^Z))^~gG;iS=(~dK&~f)^~r;g7=(~(eN^R)&gm)^au;eN=(gC&~a)^aA;gC=eN^a;iT=(~eU&~gM)^de^eF;iU=(~dJ&de)^r;de=(~(gh^br)&O)^au;gh=((f^Z)&~gv)^V^gG;gG=(dK&~c2)^r;c2=((V^gM)&eU)^~(eS^eF);gM=(dJ&eS)^~r;eS=(~(fK^h2)&a)^ad;eU=(dz&~el)^cx;el=(~fc&fr)^K;fr=el^~fc;eF=((fu^fD)&aK)^~au;fu=(~(dn^bQ)&~a)^~ad;gv=(~bN&~cV)^~fL;f=(~d1&~fs)^~K;fs=f^~d1;iV=((cL^aU)&a5)^~au;hD=(~bh&a)^~ad;bh=hD^~a;iW=(~fZ&f3)^~cf;iX=(dv&es)^q;g8=(~(cA^ex)&aP)^au;ex=(~f_&~a)^ad;f_=ex^a;iY=(bf&~eJ)^fY;iZ=(dt&~et)^~q;g9=(~(bR^cz^eJ)&en)^au;bR=(~cT&a)^aA;cT=bR^~a;i0=(eZ&gN)^~bx;bx=(dF&dQ)^~C;dQ=((eO^bL)&cs)^au;eO=(~gD&~a)^aA;gD=eO^a;i1=(~dT&gL)^I^gF;i2=(dE&~dP)^C;dP=((gj^a6)&eQ)^au;gj=(~(I^gN)&~eZ)^da;gN=(~dF&dd)^C;dd=(~(I^gL)&dT)^~gF;gL=(~dE&~eX)^~C;eX=(fB&a)^ad;fB=(bE&~(cA^hb^fF))^fn^e8;bE=(d3&~fn)^b;fn=(~fF&du)^~au;fF=(ds&~a)^~ad;gF=(~(bC^d5)&(hc^d6^cE^hV))^~(fo^e7);d6=(dp&fo)^~b;fo=(~(bp^fp)&cP)^~au;bp=((em^dq^bt)&a)^~ad;dq=bp^~a;bC=(~X&~(y^eD))^aQ^bs;X=(eb&~aQ)^~w;aQ=(~(em^bH^bd)&dD)^au;dD=((ca^d2)&~a)^ad;d2=dD^a;em=(cX&(y^f5))^~f6;f6=(d7&M)^w;M=(~(ca^bJ^cJ)&dC)^au;dC=(~aR&a)^aA;aR=dC^~a;ca=(~gq&(eT^a9))^~(dM^g3);bJ=(c7&dM)^~r;bH=((gg^br^bd)&O)^au;O=(~gH&~a)^aA;gH=O^a;gg=(b3&~(bU^gP))^e1;br=(c8&~b0)^r;dT=((gf^R^bt)&gm)^au;gm=(~(dM^a9)&gq)^eT^g3;a9=(~c7&eT)^r;eT=(~b3&~(b0^gP))^~(V^e1);gP=(~c8&~bU)^~r;bU=(fH&a)^ad;fH=(~fM&(aa^aN))^cH;e1=(e_&~ft)^K;ft=e1^e_;b3=(~fP&a5)^~au;b0=(bP&~a)^~ad;bP=(bc&~ek)^~fQ;ek=(fd&S)^~K;S=ek^fd;gq=(~dy&aK)^~au;dy=(c9&a)^~ad;c9=dy^~a;dM=(eG&aO)^~f0;gf=(~ed&~er)^q;R=((bT^aO^cJ)&en)^au;en=((ch^dh^eI)&~a)^ad;ch=en^a;bT=(~fV&~b8)^c4^ee;da=(~cd&c4)^~q;c4=((be^aT^cI)&aP)^au;aT=(a1&a)^aA;a1=aT^~a;aP=(~dS&~(I^gO))^~gA;gA=(~eH&~dg)^~C;dg=(~(gi^a6^bt)&eQ)^au;eQ=(bj&~a)^aA;bj=eQ^a;gi=(p&~(gp^u))^cq;a6=(~dI&a8)^C;be=(~(c1^bL^bd)&cs)^au;cs=(gO&dS)^cr;gO=(eH&~(eE^cr))^C;cr=((a8^u)&~p)^~(I^cq);u=(dI&gp)^~C;gp=(~fC&a)^ad;fC=(~(ah^bM)&~(e5^fN))^fh^e6;fN=(~cD&fh)^b;fh=((b^b5)&cP)^~au;cq=(~he&~a)^~ad;p=(fq&(fG^dj^cI))^~(fj^gU);fq=(~dX&~fj)^~b;fj=(fG&du)^~au;fG=(dZ&a)^~ad;a8=(~(cE^cB^dr)&~b9)^~(fi^e7);b9=(~dp&~fi)^~b;fi=((fp^bF)&cP)^au;fp=(hU&~a)^ad;bF=(~(dk^cE^ea)&E)^fk^e8;dS=(~d3&fk)^b;fk=(ef&du)^au;ef=(ba&a)^aA;ba=ef^~a;c1=(e0&~e3)^L^gs;bL=(cZ&~eR)^s;bd=((bZ^cz^e3)&gn)^au;e3=(cU&~a)^aA;cU=e3^a;bZ=(~N&e2)^~(L^bV);cz=(ep&dO)^~s;dO=((ci^cA^e2)&gl)^au;ci=(~e0&~(eR^A))^~gs;A=(~cZ&~eW)^~s;eW=(N&(L^e2))^bV;e2=(~ep&eV)^s;eV=(~gb&~f4)^~f7;gb=(cb&f1)^w;f1=(~gc&aJ)^f8;gc=(cR&~(fA^f8))^~w;f8=(~(fK^fg)&a)^~ad;fK=(~(a_^aM)&dz)^~cx;dz=(fD&aK)^au;fD=(bQ&~a)^ad;bQ=((bG^cV)&~bN)^fL;cV=(~aU&a5)^au;aU=(~bi&a)^aA;bi=aU^~a;bN=(gQ&gE)^e^cu;gQ=(cu&~cl)^d;cu=(~(cA^eY)&gk)^au;eY=(~(g^dx)&~a)^aA;dx=eY^a;cA=(~aZ&~dR)^~i;aZ=(~c5&~B)^~d;dR=(~(g^cF)&eP)^au;g=(gR&bK)^~(e^gx);gR=(~gx&cl)^~d;gx=((B^by)&~aV)^gw;aV=(c5&~gB)^d;gB=(fZ&(x^f3))^x^cf;cf=(~dv&(x^es))^~q;es=(~bf&~(x^eJ))^~(x^fY);eJ=(~dt&~(x^et))^q;et=(d0&a)^~ad;bf=((aa^E)&~(hd^cE^bb))^~(fl^gU);E=(dX&fl)^~b;fl=(fE&du)^au;fE=(cM&~a)^ad;cM=(~bM&~(b6^dw))^fm^e6;bM=(cD&~fm)^b;fm=(b5&cP)^au;b5=(~(dh^gI)&a)^aA;gI=b5^~a;dh=(~cn&~bo)^bW;cP=(~cg&dN)^s;dw=(~(cI^J^bo)&gl)^au;bo=(~dc&~a)^aA;dc=bo^a;gl=(bz&e4)^~c0;J=(~eu&~df)^~s;df=(~(eM^cJ^e4)&gn)^au;gn=(cn&~(dN^gK))^~(L^bW);gK=(cg&cp)^~s;cp=(~bz&(L^e4))^L^c0;e4=(eu&~go)^s;go=(cN&~eD)^~(f2^bs);cN=(~eb&~f2)^w;f2=(~cX&f5)^f9;cX=(~d7&(gY^f9))^~w;f9=(~eh&a)^~ad;eh=(~fM&~(bG^aN))^~cH;aN=((cL^fP)&a5)^au;fP=(fO&~a)^ad;fO=(bc&aM)^fQ;aM=(~ei&aK)^au;ei=((bm^ej)&a)^aA;ej=ei^~a;aK=(bn&gt)^gu;fQ=(eA&~t)^d;t=((bm^cF^bt)&eP)^au;eP=(aS&~a)^aA;aS=eP^a;bm=(bA&~bX)^~gz;bA=(ev&a0)^~d;bX=((bg^cI)&gk)^au;bg=(~(h^bn)&(h^gt))^~(h^gu);bn=(~eA&~gr)^~d;gr=(~gJ&~db)^h^gz;gJ=(~ev&(h^a0))^d;a0=(~eG&(x^aO))^x^f0;eG=(ed&~(x^er))^~q;er=(fV&~(x^b8))^~(fX^ee);b8=(cd&fX)^q;fX=(~fc&~fx)^K;fx=(~d1&fw)^~K;fw=(e_&fy)^K;fy=(fd&~fv)^~K;fv=hC|dG;K=bp|aQ;fV=hD|g8;ee=dy|R;aO=g7|dA;f0=bH|dC;db=dQ|bR;gz=dg|aT;gu=gy|~g7;gt=aR|~bH;gk=cT|~dQ;cI=a1|~dg;cF=eS|eF;bt=bU|b3;bc=eX|fn;cL=gp|fh;a5=dB|aY;fM=dD|M;cH=ex|g9;f5=en|c4;eD=de|eN;bs=dT|O;bz=dP|eO;c0=be|eQ;bW=gC|~de;cn=gH|~dT;dN=gD|~dP;eM=bj|~be;cJ=fu|iV;du=b0|gq;cE=fF|fo;fY=cq|fj;f3=fG|fi;fZ=et|fl;gw=f8|dz;B=f9|aN;bK=bd|ef;e=dw|b5;i=cu|aU;gE=t|ei;fL=ba|~bd;cx=gI|~dw;a_=bi|~cu;aJ=ej|~t;f7=~dG|e9;f4=~aQ|dq;bV=~g8|bh;N=~R|c9;e0=fp|fk;gs=fE|fm;eR=fD|cV;eZ=fP|aM;i3=dO|e3;i4=df|bo;i5=dR|eY;i6=bX|eP;i7=cU|~dO;i8=dc|~df;i9=dx|~dR;i_=aS|~bX;ja=~aY|fz;jb=~M|d2;jc=~g9|f_;jd=~c4|ch;ob(0,0)=~((iQ^~cb)|iP|v|fv);ob(0,1)=~(bC|(X^eb)|v|K);ob(0,2)=~((iX^dv)|iW|o|fV);ob(0,3)=~(dM|(gf^~ed)|o|ee);ob(0,4)=~((gG^dK)|gh|z|aO);ob(0,5)=~(gm|(a9^~c7)|z|f0);ob(0,6)=~((gN^~dF)|gj|~k|db);ob(0,7)=~(cs|(gO^eH)|~k|gz);ob(0,8)=~((iS^~dK)|cw|z|gu);ob(0,9)=~(ca|(bJ^c7)|z|gt);ob(0,10)=~((bx^dF)|i0|~k|gk);ob(0,11)=~(aP|(gA^~eH)|~k|cI);ob(0,12)=~(fr|eU|~n|cF);ob(0,13)=~(fH|ft|~n|bt);ob(0,14)=~((bE^d3)|fB|l|bc);ob(0,15)=~(fC|(fN^~cD)|l|cL);ob(0,16)=~((a3^~cR)|iR|v|a5);ob(0,17)=~(em|(f6^d7)|v|fM);ob(0,18)=~((iZ^dt)|iY|o|cH);ob(0,19)=~(bT|(da^~cd)|o|f5);ob(0,20)=~((gM^dJ)|c2|z|eD);ob(0,21)=~(eT|(gP^~c8)|z|bs);ob(0,22)=~((gL^~dE)|dd|~k|bz);ob(0,23)=~(cr|(u^dI)|~k|c0);ob(0,24)=~((iU^~dJ)|iT|z|bW);ob(0,25)=~(gg|(br^c8)|z|cn);ob(0,26)=~((i2^dE)|i1|~k|dN);ob(0,27)=~(gi|(a6^~dI)|~k|eM);ob(0,28)=~(fs|gv|~n|cJ);ob(0,29)=~(bP|S|~n|du);ob(0,30)=~((d6^dp)|gF|l|cE);ob(0,31)=~(p|(fq^~dX)|l|fY);ob(1,0)=~((b9^~dp)|a8|~l|f3);ob(1,1)=~(bf|(E^dX)|~l|fZ);ob(1,2)=~(el|fK|~n|gw);ob(1,3)=~(eh|e1|~n|B);ob(1,4)=~((A^~cZ)|ci|m|bK);ob(1,5)=~(gn|(gK^cg)|m|e);ob(1,6)=~((gR^cl)|g|~D|i);ob(1,7)=~(bg|(bn^~eA)|~D|gE);ob(1,8)=~((bL^cZ)|c1|m|fL);ob(1,9)=~(dh|(cP^~cg)|m|cx);ob(1,10)=~((gQ^~cl)|bN|~D|a_);ob(1,11)=~(aK|(fQ^eA)|~D|aJ);ob(1,12)=~((gb^cb)|eV|v|f7);ob(1,13)=~(go|(cN^~eb)|v|f4);ob(1,14)=~((cf^~dv)|gB|o|bV);ob(1,15)=~(a0|(eG^ed)|o|N);ob(1,16)=~((dS^~d3)|bF|~l|e0);ob(1,17)=~(cM|(bM^cD)|~l|gs);ob(1,18)=~(f|bQ|~n|eR);ob(1,19)=~(fO|ek|~n|eZ);ob(1,20)=~((e2^~ep)|eW|m|i3);ob(1,21)=~(cp|(e4^eu)|m|i4);ob(1,22)=~((aV^c5)|gx|~D|i5);ob(1,23)=~(gr|(gJ^~ev)|~D|i6);ob(1,24)=~((cz^ep)|bZ|m|i7);ob(1,25)=~(gl|(J^~eu)|m|i8);ob(1,26)=~((aZ^~c5)|cA|~D|i9);ob(1,27)=~(bm|(bA^ev)|~D|i_);ob(1,28)=~((gc^cR)|f1|v|ja);ob(1,29)=~(f2|(cX^~d7)|v|jb);ob(1,30)=~((eJ^~dt)|es|o|jc);ob(1,31)=~(er|(b8^cd)|o|jd);ob(2,0)=~(iQ|~fS|~iP|dG|~e9);ob(2,1)=~(~eC|~bC|X|aQ|~dq);ob(2,2)=~(iX|~iW|~ic|g8|~bh);ob(2,3)=~(~dM|gf|~W|R|~c9);ob(2,4)=~(gG|~(V^cS)|~gh|~gy|g7);ob(2,5)=~(~(V^cj)|~gm|a9|~aR|bH);ob(2,6)=~(gN|~gj|(I^gd)|~cT|dQ);ob(2,7)=~(~cs|gO|(I^c6)|~a1|dg);ob(2,8)=~(iS|~cS|~cw|~g7|~dA);ob(2,9)=~(~cj|~ca|bJ|~bH|~dC);ob(2,10)=~(bx|~i0|gd|~dQ|~bR);ob(2,11)=~(~aP|gA|c6|~dg|~aT);ob(2,12)=~(el|~h2|~eU|eF|(eS^a));ob(2,13)=~(~(dn^h0)|~fH|e1|b3|(bU^a));ob(2,14)=~(bE|~fB|(hb^hK^hE)|fn|(eX^a));ob(2,15)=~(~fC|fN|(e5^b4)|fh|(gp^a));ob(2,16)=~(a3|~iR|~fR|aY|~fz);ob(2,17)=~(~em|f6|~ih|M|~d2);ob(2,18)=~(iZ|~ig|~iY|g9|~f_);ob(2,19)=~(~(ai^eI)|~bT|da|c4|~ch);ob(2,20)=~(gM|~c2|~(V^b2)|~gC|de);ob(2,21)=~(~eT|gP|~(V^iH)|~gH|dT);ob(2,22)=~(gL|(I^fI)|~dd|~gD|dP);ob(2,23)=~((I^dL)|~cr|u|~bj|be);ob(2,24)=~(iU|~iT|~b2|~de|~eN);ob(2,25)=~(~gg|br|~iH|~dT|~O);ob(2,26)=~(i2|fI|~i1|~dP|~eO);ob(2,27)=~(dL|~gi|a6|~be|~eQ);ob(2,28)=~(f|~gv|~dW|iV|(fu^~a));ob(2,29)=~(~bP|ek|~hX|gq|(b0^~a));ob(2,30)=~(d6|(ds^hc^c)|~gF|fo|(fF^~a));ob(2,31)=~((dj^he^c)|~p|fq|fj|(cq^~a));ob(3,0)=~((dZ^cB^c)|b9|~a8|fi|(fG^a));\
ob(3,1)=~(~bf|E|~(d0^hd^c)|fl|(et^a));ob(3,2)=~(~fg|fr|~fK|dz|(f8^a));ob(3,3)=~(~eh|h0|ft|aN|(f9^a));ob(3,4)=~(A|~(L^G)|~ci|~ba|bd);ob(3,5)=~(~(d9^iG)|~gn|gK|~gI|dw);ob(3,6)=~(gR|~g|(h^iF)|~bi|cu);ob(3,7)=~(~bg|bn|(h^ge)|~ej|t);ob(3,8)=~(bL|~G|~c1|~bd|~ef);ob(3,9)=~(~(ai^iG)|~dh|cP|~dw|~b5);ob(3,10)=~(gQ|~bN|iF|~cu|~aU);ob(3,11)=~(~aK|fQ|ge|~t|~ei);ob(3,12)=~(gb|~(y^fS)|~eV|~hC|~dG);ob(3,13)=~(~(y^eC)|~go|cN|~bp|~aQ);ob(3,14)=~(cf|~gB|~(x^ic)|~hD|~g8);ob(3,15)=~(~a0|eG|~(x^W)|~dy|~R);ob(3,16)=~((hU^dk^c)|dS|~bF|fk|(fp^~a));ob(3,17)=~(~cM|~(b6^b4)|bM|fm|(fE^~a));ob(3,18)=~(fs|fJ|~bQ|cV|(fD^~a));ob(3,19)=~(~fO|~h1|S|aM|(fP^~a));ob(3,20)=~(e2|~eW|~(L^cW)|~cU|dO);ob(3,21)=~(~cp|e4|~(L^b1)|~dc|df);ob(3,22)=~(aV|(h^bB)|~gx|~dx|dR);ob(3,23)=~((h^F)|~gr|gJ|~aS|bX);ob(3,24)=~(cz|~bZ|~cW|~dO|~e3);ob(3,25)=~(~gl|J|~b1|~df|~bo);ob(3,26)=~(aZ|bB|~cA|~dR|~eY);ob(3,27)=~(F|~bm|bA|~bX|~eP);ob(3,28)=~(gc|~f1|~(y^fR)|~dB|~aY);ob(3,29)=~(~f2|cX|~(y^ih)|~dD|~M);ob(3,30)=~(eJ|~(x^ig)|~es|~ex|~g9);ob(3,31)=~(~(bD^eI)|~er|b8|~en|~c4);ob(4,0)=~(((~cb&hk)^~w)|((~g2&(T^aX))^~(gX^hk))|~v|fv);ob(4,1)=~(((hi&~(d_^ie))^~ib)|((eb&~id)^~w)|~v|K);ob(4,2)=~(((dv&cc)^q)|((bY&(a7^Q))^ia)|~o|fV);ob(4,3)=~(((~hl&~(h6^a4))^h7)|((~ed&~cO)^q)|~o|ee);ob(4,4)=~(((dK&ik)^r)|((~(g5^Z)&fU)^bl^iy)|~z|aO);ob(4,5)=~(((iL&~j)^iE)|((~c7&~(g3^iE))^r)|~z|f0);ob(4,6)=~(((~dF&ht)^C)|(((iI^ck)&~hy)^~iD)|k|db);ob(4,7)=~(((~(hw^co)&hz)^~(cY^eE))|((eH&~cY)^C)|k|gz);ob(4,8)=~(((~dK&~g5)^~r)|((~fU&~(ik^Z))^iy)|~z|gu);ob(4,9)=~(((j&(bl^iL))^ga)|((c7&cQ)^~r)|~z|gt);ob(4,10)=~(((dF&iI)^~C)|((hy&~(ht^ck))^eg)|k|gk);ob(4,11)=~(((~hz&(cY^co))^hw^eE)|((~eH&~hw)^~C)|k|cI);ob(4,12)=~((fX^~fc)|((di&fe)^~hY)|n|cF);ob(4,13)=~(((~cG&~b7)^~hZ)|(fw^e_)|n|bt);ob(4,14)=~(((d3&~hR)^b)|((~(gV^dV)&(fa^gS^ea))^~(hR^e8))|~l|bc);ob(4,15)=~((((cy^g_)&~(gS^dl^hf))^~(hM^e6))|((~cD&hM)^b)|~l|cL);ob(4,16)=~(((~cR&~hj)^w)|((h_&(T^fT))^fA^hj)|~v|a5);ob(4,17)=~(((~hn&~bO)^gY^h8)|((d7&h8)^w)|~v|fM);ob(4,18)=~(((dt&~bu)^~q)|((~dU&(hg^fb))^~(gW^bu))|~o|cH);ob(4,19)=~(((bv&~(h5^cv))^~ec)|((~cd&b_)^~q)|~o|f5);ob(4,20)=~(((dJ&~hr)^~r)|((~(ho^eK)&~bS)^~iu)|~z|eD);ob(4,21)=~((((bl^iM)&hp)^~(hq^g1))|((~c8&hq)^~r)|~z|bs);ob(4,22)=~(((~dE&~eo)^~C)|(((hv^a2)&iB)^P^ix)|k|bz);ob(4,23)=~(((~iK&~iA)^io)|((dI&hs)^~C)|k|c0);ob(4,24)=~(((~dJ&ho)^r)|((bS&~(hr^eK))^~(bl^iu))|~z|bW);ob(4,25)=~(((~hp&iM)^~(eq^g1))|((c8&~eq)^r)|~z|cn);ob(4,26)=~(((dE&~hv)^C)|((~iB&~(eo^a2))^~ix)|k|dN);ob(4,27)=~(((iA&(P^iK))^~(P^io))|((~dI&il)^C)|k|eM);ob(4,28)=~((fx^~d1)|((~d4&cC)^hW)|n|cJ);ob(4,29)=~(((h3&~ff)^h4)|(fy^fd)|n|du);ob(4,30)=~(((dp&hL)^~b)|((cK&hV)^hL^e7)|~l|cE);ob(4,31)=~(((~hT&~(hH^gS^bb))^hQ^gU)|((~dX&~hQ)^~b)|~l|fY);ob(5,0)=~(((~dp&~hN)^~b)|(((hI^dr)&~d5)^hN^e7)|l|f3);ob(5,1)=~((((ah^hT)&(dY^bb))^hP^gU)|((dX&hP)^~b)|l|fZ);ob(5,2)=~(fX|(((ha^fe)&di)^hY)|n|gw);ob(5,3)=~(((~cG&(hF^b7))^hZ)|fw|n|B);ob(5,4)=~(((~cZ&iC)^~s)|(((bw^eL)&ii)^~iv)|~m|bK);ob(5,5)=~(((~iJ&~ij)^~ey)|((cg&~(g0^ey))^~s)|~m|e);ob(5,6)=~(((cl&fW)^~d)|((~iO&~hB)^ip)|D|i);ob(5,7)=~((((it^bk)&iN)^in)|((~eA&~g6)^~d)|D|gE);ob(5,8)=~(((cZ&~bw)^s)|((~ii&(iC^eL))^~Y)|~m|fL);ob(5,9)=~(((ij&~(H^iJ))^~ir)|((~cg&c3)^s)|~m|cx);ob(5,10)=~(((iz&~cl)^d)|((hB&(U^iO))^~dH)|D|a_);ob(5,11)=~(((~iN&~(g6^bk))^~(U^in))|((eA&~it)^d)|D|aJ);ob(5,12)=~(((cb&~hh)^w)|((aX&g2)^~(gX^hh))|~v|f7);ob(5,13)=~(((~(id^ie)&~hi)^~h9)|((~eb&d_)^w)|~v|f4);ob(5,14)=~(((~dv&~(a7^cc))^~q)|((Q&~bY)^a7^ia)|~o|bV);ob(5,15)=~(((~(cO^a4)&hl)^a7^h7)|((ed&h6)^~q)|~o|N);ob(5,16)=~(((~d3&hS)^b)|(((hJ^ea)&(bI^gV))^~(hS^e8))|l|e0);ob(5,17)=~(((~(gT^cy)&(dm^hf))^~(hO^e6))|((cD&~hO)^b)|l|gs);ob(5,18)=~(fx|((~(bG^cC)&~d4)^~hW)|n|eR);ob(5,19)=~(((h3&~(hG^ff))^~h4)|fy|n|eZ);ob(5,20)=~(((~ep&~ez)^s)|(((eB^cm)&~g4)^iw)|~m|i3);ob(5,21)=~(((~(H^c_)&hu)^H^iq)|((eu&ce)^s)|~m|i4);ob(5,22)=~(((c5&~aL)^d)|((~(is^by)&ct)^~im)|D|i5);ob(5,23)=~(((aW&~hA)^~(bq^hm))|((~ev&bq)^d)|D|i6);ob(5,24)=~(((ep&eB)^~s)|((g4&(ez^cm))^H^iw)|~m|i7);ob(5,25)=~(((~hu&~c_)^iq)|((~eu&~ew)^~s)|~m|i8);ob(5,26)=~(((~c5&~is)^~d)|((~ct&(aL^by))^im^U)|D|i9);ob(5,27)=~(((hA&~(U^aW))^hm^hx)|((ev&hx)^~d)|D|i_);ob(5,28)=~(((cR&d8)^~w)|((fT&~h_)^fA^d8)|~v|ja);ob(5,29)=~(((~(T^bO)&hn)^gY^gZ)|((~d7&~gZ)^~w)|~v|jb);ob(5,30)=~(((~dt&hg)^q)|(((bu^fb)&dU)^~(gW^hg))|~o|jc);ob(5,31)=~(((~(b_^cv)&~bv)^~(a7^ec))|((cd&~h5)^q)|~o|jd);}while(0)
#endif
#define th(Y25,BM5,OC,Kz,VZ,xd,WD,Wp,WC,Ws) do{u32 qa=(Y25);u1 _a=(u1)((qa>>10)&1),_b=(u1)((qa>>11)&1),_c=(u1)((qa>>12)&1),_d=(u1)((qa>>13)&1),_e=(u1)((qa>>14)&1);(void)_e;u1 _f=(u1)((qa>>0)&1),_g=(u1)((qa>>1)&1),_h=(u1)((qa>>2)&1),_i=x1((u1)((qa>>3)&1),0u),_j=(u1)((qa>>4)&1);u1 _k=(u1)((qa>>5)&1),_l=(u1)((qa>>6)&1),_m=(u1)((qa>>7)&1),_n=(u1)((qa>>8)&1),_o=(u1)((qa>>9)&1);u1 _p=(u1)((qa>>15)&1),_q=(u1)((qa>>16)&1),_r=(u1)((qa>>17)&1),_s=(u1)((qa>>18)&1),_t=(u1)((qa>>19)&1);u1 _v=(u1)((qa>>20)&1),_w=(u1)((qa>>21)&1),_x=(u1)((qa>>22)&1),_y=(u1)((qa>>23)&1),_z=(u1)((qa>>24)&1);u8 Id=(BM5);u1 _A=(u1)((Id>>0)&1),_B=(u1)((Id>>1)&1),_C=(u1)((Id>>2)&1),_D=(u1)((Id>>3)&1),_E=(u1)((Id>>4)&1);u1 _F=(OC);u1 _G=x1(_w,_C);u1 _H=x1(_y,_B);u1 _I=x1(_w,_D);u1 _J=x1(_C,_E);u1 _K=x1(_r,_E);u1 _L=x1(_n,_C);u1 _M=x1(_f,_A);u1 _N=x1(_p,_B);u1 _O=x1(_A,_C);u1 _P=x1(_q,_A);u1 _Q=x1(_k,_F);u1 _R=x1(_s,_K);u1 _S=x1(_l,_Q);u1 _T=a1(_f,_A);u1 _U=a1(_G,_I);u1 _V=a1(not1(_j),not1(_J));u1 _W=x1(_k,_V);u1 _X=x1(_w,_U);u1 _Y=x1(_g,_T);u1 _Z=x1(_t,_W);u1 DD=x1(_x,_X);u1 QW=x1(_d,_Z);u1 EI=x1(_Z,DD);u1 EV=x1(_J,DD);u1 SP=x1(_Y,_S);u1 FD=x1(_Y,EI);u1 Uc=x1(_B,FD);u1 FB=a1(not1(_X),not1(_x));u1 wS=x1(_y,FB);u1 Fg=a1(_H,not1(wS));u1 Sj=x1(_z,Fg);u1 Co=x1(_y,Sj);u1 OB=x1(_D,Co);u1 Il=x1(_G,OB);u1 Nc=x1(_F,Il);u1 Fz=x1(_M,Il);u1 JO=x1(DD,Nc);u1 Jm=x1(_E,Fz);u1 EP=x1(_R,Fz);u1 TH=x1(DD,Fz);u1 Nh=x1(_N,TH);u1 Ai=a1(not1(_m),not1(Nc));u1 xc=a1(not1(Jm),not1(_s));u1 FH=x1(_n,Ai);u1 Ig=x1(_t,xc);u1 UO=x1(xc,SP);u1 Uj=x1(wS,UO);u1 Pq=x1(xc,Uc);u1 Al=x1(_A,Pq);u1 Je=x1(_L,Pq);u1 Uq=x1(_p,Al);u1 De=x1(_K,Al);u1 OD=x1(JO,Je);u1 Fb=x1(Ai,OD);u1 NJ=x1(_I,OD);u1 UQ=x1(Al,Fb);u1 O9=x1(_o,NJ);u1 QU=x1(_k,UQ);u1 Oa=x1(_l,O9);u1 KS=x1(_f,Oa);u1 TY=x1(_E,KS);u1 U0=x1(_V,TY);u1 En=a1(QU,not1(_W));u1 J3=a1(EI,not1(Ig));u1 Dy=a1(Je,not1(FH));u1 DF=a1(not1(Nh),Uq);u1 Jo=x1(_p,DF);u1 Nl=x1(_v,J3);u1 NL=x1(En,Dy);u1 Og=x1(_q,Jo);u1 Te=x1(En,Jo);u1 Or=x1(Nl,QW);u1 TB=x1(Te,Uj);u1 NP=x1(Nl,TB);u1 BT=x1(NL,U0);u1 Qa=x1(_b,_c);u1 Fp=x1(_b,JO);u1 Kp=x1(_c,Fb);u1 Qp=x1(_B,Kp);u1 AC=x1(_O,Qp);u1 Tq=x1(Or,Kp);u1 Jp=a1(BT,Fp);u1 CY=x1(Jp,Qa);u1 Np=x1(CY,EV);u1 Pb=x1(Ig,Np);u1 QY=x1(_P,Pb);u1 Qd=x1(Np,NP);u1 Uu=a1(not1(QY),Og);u1 Sc=a1(not1(AC),CY);u1 Pi=x1(_r,Uu);u1 O4=x1(_q,Pi);u1 Ok=x1(Pi,Qd);u1 RT=a1(not1(De),O4);u1 OP=not1(Ok);u1 Ow=x1(Sc,not1(Tq));u1 WZ=x1(RT,EP);u1 Dg=a1(not1(o1(OP,Ow)),not1(WZ));u1 IN=x1(a1(De,not1(O4)),not1(EP));u1 B2=a1((Kz),a1(not1(o1(not1(OP),Ow)),not1(IN)));if(o1(Dg,B2)){xd;u1 Tc=x1(_x,_U);u1 IJ=x1(_g,_B);u1 Oq=x1(_k,_t);u1 Tt=x1(_C,_D);u1 Pl=x1(_p,_A);u1 AM=x1(_n,_o);u1 I8=x1(_A,_C);u1 TD=x1(_h,_b);u1 VF=x1(_p,_t);u1 HS=x1(_E,IJ);u1 NC=x1(_T,Oq);u1 Qz=x1(_F,Oq);u1 NW=x1(_b,Tt);u1 Ur=x1(_B,Pl);u1 _bH=x1(_i,Pl);u1 _bI=x1(_a,AM);u1 _bJ=x1(_w,_V);u1 _bK=x1(I8,_V);u1 _bL=x1(_f,HS);u1 _bM=x1(VF,HS);u1 ZL=a1(HS,_Y);u1 _bO=x1(Qz,NW);u1 _bP=x1(_J,Ur);u1 _bQ=x1(_J,_bH);u1 _bR=x1(NW,Tc);u1 Yi=x1(_h,ZL);u1 _bT=x1(_bJ,_bO);u1 _bU=x1(TD,_bP);u1 _bV=x1(NC,_bQ);u1 _bW=x1(_bM,_bR);u1 _bX=x1(_g,Yi);u1 _bY=x1(_W,_bU);u1 _bZ=x1(ZL,_bV);u1 _ca=x1(Yi,_bW);u1 _cb=x1(_z,Fg);u1 _cc=x1(FB,_cb);u1 IK=x1(_F,Co);u1 _ce=x1(_bK,Co);u1 _cf=x1(_bL,IK);u1 _cg=x1(_bZ,IK);u1 _ch=x1(NC,xc);u1 _ci=x1(_bT,xc);u1 _cj=x1(_cf,_ch);u1 _ck=x1(_v,J3);u1 _cl=x1(_b,_cj);u1 p6=x1(_l,En);u1 _cn=x1(_cg,p6);u1 _co=x1(AM,Dy);u1 _cp=x1(_ci,Dy);u1 YC=x1(_q,DF);u1 _cr=x1(p6,_co);u1 _cs=x1(_bY,YC);u1 NT=x1(_ck,YC);u1 XG=x1(_a,_cr);u1 _cw=x1(_ca,NT);u1 _cx=x1(_cn,NT);u1 _cy=x1(_ce,XG);u1 _cz=x1(_cl,XG);u1 _cA=x1(FH,_cw);u1 _cB=x1(_bI,_cw);u1 ZC=x1(_c,Jp);u1 _cD=x1(_cs,ZC);u1 Xc=x1(_cc,ZC);u1 _cF=a1(_bX,not1(_cD));u1 Z4=x1(Ai,Xc);u1 _cH=x1(_cA,Xc);u1 _cI=x1(_cx,_cF);u1 _cJ=x1(_cp,Z4);u1 _cK=x1(_cB,Z4);u1 _cL=a1(_cy,_cH);u1 _cM=a1(_co,not1(_cJ));u1 _cN=x1(_cz,_cL);u1 _cO=x1(_cK,_cM);u1 _cP=o1(not1(_cI),_cO);u1 _cQ=o1(_cN,_cP);u1 Fn=not1(_cQ);(WD)=a1(Dg,Fn);(Wp)=a1(B2,Fn);}if((VZ)){u1 sB=not1(_b),zS=x1(_c,sB);u1 _cR=x1(sB,zS);u1 _cS=x1(sB,JO);u1 XH=x1(zS,Fb);u1 _cU=x1(_B,XH);u1 _cV=x1(_O,_cU);u1 _cW=x1(Or,XH);u1 JL=a1(BT,_cS);u1 ZR=x1(JL,_cR);u1 XJ=x1(ZR,EV);u1 _cZ=x1(Ig,XJ);u1 Ko=x1(_P,_cZ);u1 _db=x1(XJ,NP);u1 TR=a1(not1(Ko),Og);u1 RU=a1(not1(_cV),ZR);u1 _dc=x1(_r,TR);u1 Ym=x1(_q,_dc);u1 _de=x1(_dc,_db);u1 Uf=a1(not1(De),Ym);u1 ON=not1(_de);u1 Ph=x1(RU,not1(_cW));u1 Wb=x1(Uf,EP);u1 C7=a1(not1(o1(ON,Ph)),not1(Wb));u1 KO=x1(a1(De,not1(Ym)),not1(EP));u1 DI=a1((Kz),a1(not1(o1(not1(ON),Ph)),not1(KO)));if(o1(C7,DI)){xd;u1 _df=x1(_x,_U);u1 _dg=x1(_g,_B);u1 XQ=x1(_k,_t);u1 _di=x1(_C,_D);u1 YK=x1(_p,_A);u1 X9=x1(_n,_o);u1 _dl=x1(_A,_C);u1 _dm=x1(_h,sB);u1 _dn=x1(_p,_t);u1 Sk=x1(_E,_dg);u1 XC=x1(_T,XQ);u1 _dq=x1(_F,XQ);u1 Z7=x1(sB,_di);u1 _ds=x1(_B,YK);u1 _dt=x1(_i,YK);u1 _dv=x1(_a,X9);u1 _dw=x1(_w,_V);u1 _dx=x1(_dl,_V);u1 _dy=x1(_f,Sk);u1 _dz=x1(_dn,Sk);u1 XD=a1(Sk,_Y);u1 _dB=x1(_dq,Z7);u1 _dC=x1(_J,_ds);u1 _dD=x1(_J,_dt);u1 _dE=x1(Z7,_df);u1 ZO=x1(_h,XD);u1 _dG=x1(_dw,_dB);u1 _dH=x1(_dm,_dC);u1 _dI=x1(XC,_dD);u1 _dJ=x1(_dz,_dE);u1 _dK=x1(_g,ZO);u1 _dL=x1(_W,_dH);u1 _dM=x1(XD,_dI);u1 _dN=x1(ZO,_dJ);u1 _dO=x1(_z,Fg);u1 _dP=x1(FB,_dO);u1 Zh=x1(_F,Co);u1 _dR=x1(_dx,Co);u1 _dS=x1(_dy,Zh);u1 _dT=x1(_dM,Zh);u1 _dU=x1(XC,xc);u1 _dV=x1(_dG,xc);u1 _dW=x1(_dS,_dU);u1 _dX=x1(_v,J3);u1 _dY=x1(sB,_dW);u1 Xn=x1(_l,En);u1 _ea=x1(_dT,Xn);\
u1 _eb=x1(X9,Dy);u1 _ec=x1(_dV,Dy);u1 Yc=x1(_q,DF);u1 _ee=x1(Xn,_eb);u1 O1=x1(_dL,Yc);u1 YP=x1(_dX,Yc);u1 _u=x1(_a,_ee);u1 Zl=x1(_dN,YP);u1 _ej=x1(_ea,YP);u1 _ek=x1(_dR,_u);u1 _el=x1(_dY,_u);u1 _em=x1(FH,Zl);u1 _en=x1(_dv,Zl);u1 ZP=x1(zS,JL);u1 _ep=x1(O1,ZP);u1 YX=x1(_dP,ZP);u1 _er=a1(_dK,not1(_ep));u1 Zy=x1(Ai,YX);u1 _et=x1(_em,YX);u1 _ev=x1(_ej,_er);u1 _ew=x1(_ec,Zy);u1 _ex=x1(_en,Zy);u1 _ey=a1(_ek,_et);u1 _ez=a1(_eb,not1(_ew));u1 _eA=x1(_el,_ey);u1 _eB=x1(_ex,_ez);u1 _eC=o1(not1(_ev),_eB);u1 _eD=o1(_eA,_eC);u1 FI=not1(_eD);(WC)=a1(C7,FI);(Ws)=a1(DI,FI);}}}while(0)
#endif
#ifndef rN
#define rN 
_AI u32 sP(u32 pF,u8 uY,u1 qc){(void)pF;(void)uY;(void)qc;u1 y0=(u1)((pF>>0)&1),y1=(u1)((pF>>1)&1),y2=(u1)((pF>>2)&1),y4=(u1)((pF>>4)&1),y5=(u1)((pF>>5)&1);u1 y6=(u1)((pF>>6)&1),y7=(u1)((pF>>7)&1),y8=(u1)((pF>>8)&1),y9=(u1)((pF>>9)&1),XR=(u1)((pF>>11)&1);u1 y12=(u1)((pF>>12)&1),Uz=(u1)((pF>>15)&1),y16=(u1)((pF>>16)&1),y18=(u1)((pF>>18)&1),O8=(u1)((pF>>19)&1);u1 y20=(u1)((pF>>20)&1),Iw=(u1)((pF>>21)&1),ZZ=(u1)((pF>>22)&1),Qs=(u1)((pF>>23)&1),y24=(u1)((pF>>24)&1);u1 m0=(u1)((uY>>0)&1),m1=(u1)((uY>>1)&1),m2=(u1)((uY>>2)&1),m3=(u1)((uY>>3)&1),m4=(u1)((uY>>4)&1);u1 _a=x1(Iw,m2);u1 _b=x1(Iw,m3);u1 _c=x1(Qs,m1);u1 _d=x1(m1,m4);u1 _e=x1(m2,m4);u1 _f=x1(m4,qc);u1 _g=a1(y0,m0);u1 _h=x1(m3,qc);u1 _i=x1(m0,m2);u1 _j=x1(Uz,m1);u1 _k=x1(Uz,y16);u1 _l=x1(y5,qc);u1 _m=x1(XR,y12);u1 _n=x1(O8,m4);u1 _o=a1(_a,_b);u1 _p=x1(m4,_b);u1 _q=x1(y1,_d);u1 _r=x1(y0,_d);u1 _s=a1(not1(y4),not1(_e));u1 _t=x1(O8,_e);u1 _v=x1(y1,_g);u1 _w=x1(m3,_j);u1 _x=x1(Iw,_o);u1 _y=x1(ZZ,_o);u1 _z=x1(_l,_r);u1 _A=x1(y5,_s);u1 _B=x1(_i,_v);u1 _C=a1(_q,_v);u1 _D=a1(not1(ZZ),not1(_x));u1 _E=x1(Iw,_y);u1 _F=x1(_w,_y);u1 _G=x1(_v,_z);u1 _H=x1(O8,_A);u1 _I=x1(_d,_A);u1 _J=x1(_y,_B);u1 _K=x1(y2,_C);u1 _L=x1(Qs,_D);u1 _M=x1(_h,_D);u1 _N=x1(_E,_H);u1 _O=x1(m1,_H);u1 _P=x1(_B,_H);u1 _Q=x1(m2,_H);u1 _R=x1(y20,_K);u1 _S=a1(_c,not1(_L));u1 _T=x1(_t,_L);u1 _U=x1(m4,_O);u1 _V=x1(m2,_O);u1 _W=x1(_g,_Q);u1 _X=x1(y24,_S);u1 _Y=x1(_K,_U);u1 _Z=x1(Qs,_X);u1 DD=x1(_M,_X);u1 QW=x1(_L,_Y);u1 EI=x1(_h,_Z);u1 EV=x1(_i,_Z);u1 SP=x1(_G,_Z);u1 FD=x1(_J,DD);u1 Uc=x1(_Q,DD);u1 FB=x1(_a,EI);u1 wS=x1(_y,EI);u1 Fg=x1(y0,EV);u1 Sj=x1(_s,EV);u1 Co=x1(_l,EV);u1 OB=a1(not1(y7),not1(FB));u1 Il=x1(m2,wS);u1 Nc=x1(m0,wS);u1 Fz=x1(_p,Fg);u1 JO=x1(_F,Fg);u1 Jm=x1(y8,OB);u1 EP=x1(FD,OB);u1 TH=x1(XR,Il);u1 Nh=a1(not1(y18),not1(Fz));u1 Ai=x1(Nc,Jm);u1 xc=x1(O8,Nh);u1 FH=x1(Iw,Nh);u1 Ig=x1(y5,Ai);u1 UO=x1(_A,Ai);u1 Uj=a1(_N,not1(xc));u1 Pq=x1(SP,xc);u1 Al=x1(_y,FH);u1 Je=x1(Jm,FH);u1 Uq=a1(not1(_A),Ig);u1 De=x1(_R,Uj);u1 OD=x1(_H,Al);u1 Fb=x1(_v,Al);u1 NJ=x1(y1,Al);u1 UQ=x1(_n,Al);u1 O9=x1(EI,Je);u1 QU=x1(Uc,Je);u1 Oa=x1(y6,Uq);u1 KS=x1(_O,Fb);u1 TY=x1(_T,Fb);u1 U0=x1(QW,NJ);u1 En=x1(De,NJ);u1 J3=x1(_P,O9);u1 Dy=x1(_V,O9);u1 DF=x1(m0,KS);u1 Jo=x1(m2,KS);u1 Nl=x1(_e,KS);u1 NL=x1(Oa,En);u1 Og=x1(Uz,DF);u1 Te=x1(m4,DF);u1 Or=x1(y8,Jo);u1 TB=x1(y5,NL);u1 NP=x1(Co,NL);u1 BT=a1(not1(JO),Og);u1 Qa=a1(not1(Jm),Or);u1 Fp=x1(_k,BT);u1 Kp=x1(y9,Qa);u1 Qp=x1(De,Fp);u1 AC=x1(U0,Fp);u1 Tq=x1(_I,Fp);u1 CY=x1(y8,Kp);u1 Np=x1(EP,Kp);u1 Pb=x1(Oa,CY);u1 QY=x1(TY,CY);u1 Qd=x1(_W,CY);u1 Pi=x1(_A,CY);u1 O4=x1(Fp,Np);u1 Ok=x1(Sj,Pb);u1 Tc=x1(Pq,Pb);u1 IJ=x1(Qp,Qd);u1 Oq=x1(En,Pi);u1 Tt=x1(m4,Ok);u1 Pl=a1(TH,Tc);u1 AM=x1(_m,Pl);u1 I8=x1(_i,AM);u1 TD=x1(QU,AM);u1 VF=x1(Oq,AM);u1 HS=x1(Dy,AM);u1 NC=x1(NP,AM);u1 Qz=x1(UQ,I8);u1 NW=x1(Tq,I8);u1 Ur=x1(TB,I8);return ot(not1(Ai),QY,not1(NC),Nl,not1(HS),not1(VF),m0,_d,not1(NW),_f,_e,UO,not1(IJ),FB,Jo,TD,Ok,Il,not1(J3),O4,Tt,DF,not1(Qz),not1(Te),Fz,OD,not1(AC),m2,_E,m1,not1(Ur),m4);}
#endif
_AI u1 step18_ok(u32 w18){u32 dl=oP(oY,nW(qs,0x00200000u),qs);u32 el17=add32(V86_S18_E17,dl),er17=add32(V86_S18_E17P,dl),Gx=add32(V86_S18_A17,dl);u32 e18b=add32(add32(V86_S18_E18_BASE,nW(oJ(el17),t_)),nW(oq(el17,V86_S18_E16,vM),uo));u32 k18=nW(add32(o7(Gx),oN(Gx,V86_S18_A16,AT)),I9);u32 e18=add32(e18b,w18),a18=add32(add32(e18b,k18),w18);u32 W3=nW(oq(e18,er17,V86_S18_E16P),oq(e18,el17,V86_S18_E16));u32 Km=add32(V86_S18_DE15,W3);if(add32(V86_S18_DA15,Km)!=V86_S18_DE19_TGT){return 0;}u32 a18p=add32(a18,V86_S18_DA18);u32 PQ=add32(nW(o7(a18p),o7(a18)),nW(oN(a18p,Gx,V86_S18_A16P),oN(a18,Gx,V86_S18_A16)));if(add32(Km,PQ)!=V86_S18_DA19_TGT){return 0;}return 1;}
ow u1 test_verified_good_pair(u32 a0,u32 a1,u32 a2,u32 a3,u8 qo){if(yB>=V86_CAP_G1){od(cap_aborts);return 1u;}yB=add32(yB,1u);od(g1_hits);qM cvs;qq(qo,cvs);wC Nz;xZ(qo,Nz);u32 K8=add32(W15_BASE,add32(t6,(u32)qo));u256_t yy=pM(nX.sj.w0,nX.sj.w1,nX.sj.w2,pZ(nX.pE,K8));u32 qN=cvs.qN,sS=cvs.sS,v8=cvs.v8,D1=Nz.D1;u32 rW=cvs.rW,cv5=cvs.cv5,yC=Nz.yC,EW=Nz.EW;u32 e0=nW(nW(add32(a0,D1),o7(qN)),oN(qN,sS,v8));u32 e1=nW(nW(add32(a1,v8),o7(a0)),oN(a0,qN,sS));u32 e2=nW(nW(add32(a2,sS),o7(a1)),oN(a1,a0,qN));u32 e3=nW(nW(add32(a3,qN),o7(a2)),oN(a2,a1,a0));u32 e4=nW(nW(add32(V86_CORE_A4,a0),o7(a3)),oN(a3,a2,a1));u32 e5=nW(nW(add32(V86_CORE_A5,a1),o7(V86_CORE_A4)),oN(V86_CORE_A4,a3,a2));u32 e6=nW(nW(add32(V86_CORE_A6,a2),o7(V86_CORE_A5)),oN(V86_CORE_A5,V86_CORE_A4,a3));u32 e7=nW(nW(add32(V86_CORE_A7,a3),o7(V86_CORE_A6)),oN(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));u32 m0=nW(nW(nW(nW(nW(e0,D1),EW),oJ(rW)),oq(rW,cv5,yC)),0x428a2f98u);u32 m1=nW(nW(nW(nW(nW(e1,v8),yC),oJ(e0)),oq(e0,rW,cv5)),0x71374491u);u32 m2=nW(nW(nW(nW(nW(e2,sS),cv5),oJ(e1)),oq(e1,e0,rW)),0xb5c0fbcfu);u32 m3=nW(nW(nW(nW(nW(e3,qN),rW),oJ(e2)),oq(e2,e1,e0)),0xe9b5dba5u);u32 m4=nW(nW(nW(nW(nW(e4,a0),e0),oJ(e3)),oq(e3,e2,e1)),0x3956c25bu);u32 m5=nW(nW(nW(nW(nW(e5,a1),e1),oJ(e4)),oq(e4,e3,e2)),0x59f111f1u);u32 m6=nW(nW(nW(nW(nW(e6,a2),e2),oJ(e5)),oq(e5,e4,e3)),0x923f82a4u);u32 m7=nW(nW(nW(nW(nW(e7,a3),e3),oJ(e6)),oq(e6,e5,e4)),0xab1c5ed5u);u32 m8=nW(nW(nW(nW(nW(V86_CORE_E8,V86_CORE_A4),e4),oJ(e7)),oq(e7,e6,e5)),0xd807aa98u);u32 m9=nW(nW(nW(nW(nW(V86_CORE_E9,V86_CORE_A5),e5),oJ(V86_CORE_E8)),oq(V86_CORE_E8,e7,e6)),0x12835b01u);u32 Cp=nW(nW(nW(nW(nW(V86_CORE_E10,V86_CORE_A6),e6),oJ(V86_CORE_E9)),oq(V86_CORE_E9,V86_CORE_E8,e7)),0x243185beu);u32 Df=nW(nW(nW(nW(nW(V86_CORE_E11,V86_CORE_A7),e7),oJ(V86_CORE_E10)),oq(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);u256_t pO=pM(pZ(qN,sS),pZ(v8,D1),pZ(rW,cv5),pZ(yC,EW));u256_t qk=pM(pZ(m0,m1),pZ(m2,m3),pZ(m4,m5),pZ(m6,m7));u256_t Za=pM(pZ(m8,m9),pZ(Cp,Df),pZ(V86_CORE_W12,V86_CORE_W13),pZ(V86_CORE_W14,V86_CORE_W15));u256_t my8=pM(pZ(add32(m8,V86_DM8),add32(m9,V86_DM9)),pZ(add32(Cp,V86_DM10),add32(Df,V86_DM11)),pZ(add32(V86_CORE_W12,V86_DM12),V86_CORE_W13),pZ(V86_CORE_W14,V86_CORE_W15));u256_t dx=compress39_reg(pO,qk,Za);u256_t dy=compress39_reg(pO,qk,my8);Du(qo);og=1u;if(!Ps(M_(dx,dy))){Dn=nX.wA;Cz=yy;BK=qk;DT=Za;Ce=nX.wA;BF=yy;Cc=qk;BS=my8;qC=1u;return 1u;}return 0u;}
LOCAL_NOINLINE_COLD u8 stage3_test_w11_post(u32 a3,u32 e7,u32 e6,u32 a2){u32 y=L1,a0s=Fo,a1=KA;u8 qo=yu;if(rE>=V86_CAP_F10_HIT){od(cap_aborts);return 1u;}rE=add32(rE,1u);od(f10_hits);if(oY){if(pX&1){od(pb_even_f10);}else{od(pb_odd_f10);}}u32 e4=nW(nW(add32(a0s,V86_CORE_A4),o7(a3)),oN(a3,a2,a1));u32 e5=nW(nW(add32(a1,V86_CORE_A5),o7(V86_CORE_A4)),oN(V86_CORE_A4,a3,a2));u32 w8=nW(nW(nW(nW(nW(V86_CORE_E8,V86_CORE_A4),e4),oJ(e7)),oq(e7,e6,e5)),0xd807aa98u);if(!Nm(w8)){return 0u;}if(rB>=V86_CAP_S18_CHK){od(cap_aborts);return 1u;}rB=add32(rB,1u);od(s17_hits);if(oY){if(pX&1){od(pb_even_s17);}else{od(pb_odd_s17);}}qM cvs;qq(qo,cvs);u32 e0s=add32(a0s,cvs.ce0);u32 e1=nW(nW(add32(cvs.v8,a1),o7(a0s)),oN(a0s,cvs.qN,cvs.sS));u32 e2=nW(nW(add32(a2,cvs.sS),o7(a1)),oN(a1,a0s,cvs.qN));u32 c3=nW(nW(nW(nW(nW(nW(0u,o7(a2)),oN(a2,a1,a0s)),cvs.rW),oJ(e2)),oq(e2,e1,e0s)),0xe9b5dba5u);u32 w18=nW(add32(add32(DK,y),oZ(add32(a3,c3))),a3);if(!step18_ok(w18)){return 0u;}od(s18_ok_hits);if(test_verified_good_pair(a0s,a1,a2,a3,qo)){return 1u;}return 2u;}
_AI u16 pack16_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15){return(u16)(((u16)b0<<0)|((u16)b1<<1)|((u16)b2<<2)|((u16)b3<<3)|((u16)b4<<4)|((u16)b5<<5)|((u16)b6<<6)|((u16)b7<<7)|((u16)b8<<8)|((u16)b9<<9)|((u16)b10<<10)|((u16)b11<<11)|((u16)b12<<12)|((u16)b13<<13)|((u16)b14<<14)|((u16)b15<<15));}
#define _HX(V,I)((u1)(((V)>>(I))&1))
#define _BI(I) u1 b##I=_HX(x,I);
#define _A0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,cy);cy=a1(_q##I,cy);
#define _A1(I) u1 _q##I=_HX(x,I),b##I=not1(x1(_q##I,cy));cy=o1(_q##I,cy);
#define _S0(I) u1 _q##I=_HX(x,I),b##I=x1(_q##I,br);br=o1(_q##I,br);
#define _S1(I) u1 _q##I=_HX(x,I),b##I=not1(x1(_q##I,br));br=a1(_q##I,br);
_AI u32 Kh(u32 x){_BI(0)_BI(1)_BI(2)_BI(3)_BI(4)_BI(5)_BI(6)_BI(7)_BI(8)_BI(9)_BI(10)_BI(11)_BI(12)_BI(13)_BI(14)_BI(15)_BI(16)_BI(17)_BI(18)_BI(19)_BI(20)_BI(21)u1 RE=_HX(x,22),b22=not1(RE),cy=RE;_A0(23)_A0(24)_A0(25)_A0(26)_A0(27)_A0(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);return ot(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}
_AI u32 Jw(u32 x){_BI(0)_BI(1)_BI(2)_BI(3)_BI(4)_BI(5)_BI(6)_BI(7)_BI(8)_BI(9)_BI(10)_BI(11)_BI(12)_BI(13)_BI(14)_BI(15)_BI(16)_BI(17)_BI(18)_BI(19)_BI(20)u1 Vh=_HX(x,21),b21=not1(Vh),cy=Vh;_A0(22)_A0(23)_A0(24)_A0(25)_A0(26)_A0(27)_A0(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);return ot(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}
_AI u32 sub32_ca3(u32 x){u1 b0=not1(_HX(x,0));u1 b1=not1(_HX(x,1));u1 b2=not1(_HX(x,2));u1 b3=not1(_HX(x,3));u1 Av=_HX(x,4),b4=Av,br=Av;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)_S0(15)_S0(16)_S1(17)_S1(18)_S1(19)_S1(20)_S1(21)_S0(22)_S0(23)_S0(24)_S0(25)_S1(26)_S1(27)_S0(28)_S0(29)_S1(30)u1 b31=not1(x1(_HX(x,31),br));return ot(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}
_AI u32 add32_e7b(u32 x){u1 vR=_HX(x,0),b0=not1(vR),cy=vR;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)_A1(15)_A1(16)_A0(17)_A1(18)_A0(19)_A0(20)_A0(21)_A0(22)_A1(23)_A0(24)_A0(25)_A1(26)_A0(27)_A1(28)_A0(29)_A0(30)u1 b31=x1(_HX(x,31),cy);return ot(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}
_AI u16 Ip(u16 x){u1 b0=not1(_HX(x,0));u1 b1=not1(_HX(x,1));u1 b2=not1(_HX(x,2));u1 b3=not1(_HX(x,3));u1 Av=_HX(x,4),b4=Av,br=Av;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)u1 b15=x1(_HX(x,15),br);return pack16_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15);}
_AI u16 JP(u16 x){u1 vR=_HX(x,0),b0=not1(vR),cy=vR;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)u1 b15=not1(x1(_HX(x,15),cy));return pack16_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15);}
_AI u32 Kw(u32 x){u1 vR=_HX(x,0),b0=vR,br=vR;_S0(1)_S1(2)_S0(3)_S1(4)_S0(5)_S0(6)_S0(7)_S1(8)_S1(9)_S0(10)_S0(11)_S1(12)_S0(13)_S1(14)_S1(15)_S0(16)_S1(17)_S1(18)_S1(19)_S0(20)_S0(21)_S0(22)_S1(23)_S1(24)_S0(25)_S1(26)_S0(27)_S0(28)_S0(29)_S1(30)u1 b31=not1(x1(_HX(x,31),br));return ot(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);}
typedef struct{u32 OY,a3,e7,e6;}wh;
typedef struct{u32 cc,co;}ro;
typedef struct{u16 cc,co;}xJ;
#define _K3(I) _HX(a3,I)
#define _K7(I) _HX(e7,I)
#define _MA(I) a1(_K3(I),_HX(y,I))
#define _MO(I) o1(_K3(I),_HX(y,I))
_AI u32 Dc(u32 a3,u32 y){return ot(_MA(0),_MO(1),_MO(2),_MA(3),_MA(4),_MA(5),_MO(6),_MO(7),_MA(8),_MO(9),_MO(10),_MA(11),_MO(12),_MO(13),_MO(14),_MO(15),_MA(16),_MA(17),_MA(18),_MO(19),_MA(20),_MA(21),_MA(22),_MO(23),_MO(24),_MO(25),_MA(26),_MA(27),_MO(28),_MA(29),_MO(30),_MA(31));}
_AI u16 LR(u16 a3,u16 y){return pack16_u1(_MA(0),_MO(1),_MO(2),_MA(3),_MA(4),_MA(5),_MO(6),_MO(7),_MA(8),_MO(9),_MO(10),_MA(11),_MO(12),_MO(13),_MO(14),_MO(15));}
_AI u32 DS(u32 x,u32 y){return ot(_HX(x,0),_HX(x,1),_HX(y,2),_HX(x,3),_HX(y,4),_HX(y,5),_HX(x,6),_HX(x,7),_HX(y,8),_HX(y,9),_HX(y,10),_HX(y,11),_HX(y,12),_HX(y,13),_HX(y,14),_HX(x,15),_HX(x,16),_HX(y,17),_HX(x,18),_HX(x,19),_HX(y,20),_HX(y,21),_HX(x,22),_HX(y,23),_HX(y,24),_HX(x,25),_HX(y,26),_HX(x,27),_HX(y,28),_HX(y,29),_HX(y,30),_HX(x,31));}
_AI u16 Mp(u16 x,u16 y){return pack16_u1(_HX(x,0),_HX(x,1),_HX(y,2),_HX(x,3),_HX(y,4),_HX(y,5),_HX(x,6),_HX(x,7),_HX(y,8),_HX(y,9),_HX(y,10),_HX(y,11),_HX(y,12),_HX(y,13),_HX(y,14),_HX(x,15));}
#define _QC(n,v) u1 q##n=(v);
#define _QN not1
#define _E0(I) u1 _a##I=_HX(a,I),e##I=x1(_a##I,cy);cy=a1(_a##I,cy);
#define _E1(I) u1 _a##I=_HX(a,I),e##I=not1(x1(_a##I,cy));cy=o1(_a##I,cy);
#define _EA4(a,b,c,d) _EA(a)_EA(b)_EA(c)_EA(d)
#define _EA(I) u1 _a##I=_HX(a,I),_c##I=_HX(c,I),_q##I=x1(_a##I,cy),e##I=x1(_q##I,_c##I);cy=x1(cy,a1(_q##I,x1(_c##I,cy)));
_AI u32 Eu(u32 a,u32 c){u1 e0=_HX(a,0);u1 Aj=_HX(a,1),e1=not1(Aj),cy=Aj;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA4(12,13,14,15)_EA4(16,17,18,19)_EA(20)_EA(21)_EA(22)_E1(23)_EA(24)_EA(25)_EA(26)_E0(27)_E0(28)_E0(29)_E0(30)u1 e31=not1(x1(_HX(a,31),cy));return ot(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15,e16,e17,e18,e19,e20,e21,e22,e23,e24,e25,e26,e27,e28,e29,e30,e31);}
_AI u16 Es(u16 a,u16 c){u1 e0=_HX(a,0);u1 Aj=_HX(a,1),e1=not1(Aj),cy=Aj;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA4(12,13,14,15)return pack16_u1(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15);}
#define _MF4(a,b,c,d) _MFC(a)_MFC(b)_MFC(c)_MFC(d)
#define _MFC(I){u1 _m=_HX(mj,I),_c=_HX(ch,I),_p=x1(not1(_m),_c);d##I=x1(not1(x1(_p,br)),_HX(fib,I));br=x1(_c,a1(_p,x1(_c,br)));}
#define _MFL(I,D) u1 D=x1(x1(x1(_HX(mj,I),_HX(ch,I)),br),_HX(fib,I));
_AI u32 HQ(u32 mj,u32 ch,u32 fib){u1 xg=_HX(mj,0),Ao=_HX(ch,0),br=a1(not1(xg),Ao),d0=x1(x1(xg,Ao),_HX(fib,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27,d28,d29,d30;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MF4(13,14,15,16)_MF4(17,18,19,20)_MF4(21,22,23,24)_MF4(25,26,27,28)_MFC(29)_MFC(30)_MFL(31,d31)return ot(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27,d28,d29,d30,d31);}
_AI u16 Ih(u16 mj,u16 ch,u16 fib){u1 xg=_HX(mj,0),Ao=_HX(ch,0),br=a1(not1(xg),Ao),d0=x1(x1(xg,Ao),_HX(fib,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MFC(13)_MFC(14)_MFL(15,d15)return pack16_u1(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15);}
_AI u32 HW(u32 x){u1 b0=not1(_HX(x,0));u1 b1=not1(_HX(x,1));u1 b2=not1(_HX(x,2));u1 b3=not1(_HX(x,3));u1 Av=_HX(x,4),b4=Av,br=Av;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)_S0(15)_S0(16)_S1(17)_S1(18)_S1(19)_S1(20)_S1(21)return ot(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,0,0,0,0,0,0,0,0,0,0);}
_AI u32 JZ(u32 x){u1 vR=_HX(x,0),b0=not1(vR),cy=vR;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)_A1(15)_A1(16)_A0(17)_A1(18)_A0(19)_A0(20)_A0(21)return ot(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,0,0,0,0,0,0,0,0,0,0);}
_AI u32 Ew(u32 a,u32 c){u1 e0=_HX(a,0);u1 Aj=_HX(a,1),e1=not1(Aj),cy=Aj;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA4(12,13,14,15)_EA4(16,17,18,19)_EA(20)_EA(21)return ot(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15,e16,e17,e18,e19,e20,e21,0,0,0,0,0,0,0,0,0,0);}
_AI u32 Jv(u32 mj,u32 ch,u32 fib){u1 xg=_HX(mj,0),Ao=_HX(ch,0),br=a1(not1(xg),Ao),d0=x1(x1(xg,Ao),_HX(fib,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MF4(13,14,15,16)_MF4(17,18,19,20)_MFC(21)return ot(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18,d19,d20,d21,0,0,0,0,0,0,0,0,0,0);}
#define _C6A _QC(1,x1(_K3(5),_K3(3)))_QC(2,o1(_QN(_K3(5)),_QN(_K3(3))))_QC(3,x1(_K3(15),_K3(14)))_QC(9,x1(_K3(2),_K7(2)))_QC(10,x1(q9,_K7(1)))_QC(11,a1(_QN(_K3(2)),_K7(2)))_QC(12,a1(_QN(q9),_K7(1)))_QC(13,o1(q11,q12))_QC(14,x1(_K3(3),_K7(3)))_QC(15,x1(q14,q13))_QC(16,a1(_K3(3),_K7(3)))_QC(17,a1(q14,q13))_QC(18,o1(q16,q17))_QC(19,x1(_K3(3),q18))_QC(20,a1(_K3(3),q18))_QC(21,x1(q1,q20))_QC(22,a1(_QN(q1),q20))_QC(23,x1(q2,q22))_QC(24,o1(q2,q22))_QC(25,x1(_K3(8),_K7(9)))_QC(26,x1(q25,_K3(8)))_QC(27,a1(_QN(_K3(8)),_K7(9)))_QC(28,a1(_QN(q25),_K3(8)))_QC(29,o1(q27,q28))_QC(30,x1(_K3(10),_K7(10)))_QC(31,x1(q30,q29))_QC(32,a1(_QN(_K3(10)),_K7(10)))_QC(33,a1(_QN(q30),q29))_QC(34,o1(q32,q33))_QC(35,x1(_K3(11),q34))_QC(36,a1(_QN(_K3(11)),q34))_QC(37,x1(_K3(12),q36))_QC(38,a1(_QN(_K3(12)),q36))_QC(39,x1(_K3(13),_K7(13)))_QC(40,x1(q39,q38))_QC(41,a1(_QN(_K3(13)),_K7(13)))_QC(42,a1(_QN(q39),q38))_QC(43,o1(q41,q42))_QC(44,x1(_K3(14),q43))_QC(45,a1(_K3(14),q43))_QC(46,x1(q3,_K7(15)))_QC(47,x1(q46,q45))
#define _C6B _QC(4,a1(_QN(_K3(15)),_QN(_K3(14))))_QC(5,x1(_K3(16),q4))_QC(6,o1(_QN(_K3(16)),q4))_QC(7,x1(_K3(20),_K3(18)))_QC(8,o1(_QN(_K3(20)),_QN(_K3(18))))_QC(48,a1(q3,_K7(15)))_QC(49,a1(q46,q45))_QC(50,o1(q48,q49))_QC(51,x1(q5,_K7(16)))_QC(52,x1(q51,q50))_QC(53,a1(q5,_K7(16)))_QC(54,a1(q51,q50))_QC(55,o1(q53,q54))_QC(56,x1(q6,q55))_QC(57,a1(q6,q55))_QC(58,x1(_K3(18),_K7(18)))_QC(59,x1(q58,q57))_QC(60,a1(_K3(18),_K7(18)))_QC(61,a1(q58,q57))_QC(62,o1(q60,q61))_QC(63,x1(_K3(18),q62))_QC(64,o1(_K3(18),q62))_QC(65,x1(q7,q64))_QC(66,a1(_QN(q7),q64))_QC(67,x1(q8,_K7(21)))_QC(68,x1(q67,q66))
#define _C6C _QC(69,a1(_QN(q8),_K7(21)))_QC(70,a1(_QN(q67),q66))_QC(71,o1(q69,q70))_QC(72,x1(q8,_K7(22)))_QC(73,x1(q72,q71))_QC(74,a1(q8,_K7(22)))_QC(75,a1(q72,q71))_QC(76,o1(q74,q75))_QC(77,x1(_K3(24),q76))_QC(78,a1(_K3(24),q76))_QC(79,x1(_K3(24),q78))_QC(80,o1(_QN(_K3(24)),q78))_QC(81,x1(_K3(26),q80))_QC(82,a1(_QN(_K3(26)),q80))_QC(83,x1(_K7(27),q82))_QC(84,a1(_K7(27),q82))_QC(85,x1(_K7(28),q84))_QC(86,a1(_K7(28),q84))_QC(87,x1(_K7(29),q86))_QC(88,a1(_K7(29),q86))
_AI ro Hx(u32 a3,u32 e7){_C6A _C6B _C6C return(ro){ot(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,q47,q52,q56,q59,_QN(q63),_QN(q65),_QN(q68),q73,_QN(q76),q77,q79,_QN(q81),q83,q85,q87,q88,_QN(_K7(31))),ot(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),q3,q5,q6,_K3(18),_K3(18),_QN(q7),_QN(q8),q8,1,_K3(24),_QN(_K3(24)),_QN(_K3(26)),0,0,0,0,1)};}
_AI ro HH(u32 a3,u32 e7){_C6A _C6B return(ro){ot(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,q47,q52,q56,q59,_QN(q63),_QN(q65),_QN(q68),0,0,0,0,0,0,0,0,0,0),ot(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),q3,q5,q6,_K3(18),_K3(18),_QN(q7),_QN(q8),0,0,0,0,0,0,0,0,0,0)};}
_AI xJ F7(u16 a3,u16 e7){_C6A return(xJ){pack16_u1(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,q47),pack16_u1(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),q3)};}
_AI u32 s3_eval_w11_lo22(u32 w11,u32 uU,u32 a2,u32 fib){u32 a3=HW(w11),e7=JZ(a3);ro r=HH(a3,e7);u32 e6=Ew(a2,r.co);return ty(o2(r.cc,uU),Jv(Dc(a3,a2),DS(e7,e6),fib));}
#undef _QN
_AI u16 sO(u16 w11,u16 uU,u16 a2,u16 fib){u16 a3=Ip(w11),e7=JP(a3);xJ r=F7(a3,e7);u16 e6=Es(a2,r.co);return vn(rG(r.cc,uU),Ih(LR(a3,a2),Mp(e7,e6),fib));}
_AI wh wZ(u32 w11,u32 uU,u32 a2,u32 fib){u32 a3=sub32_ca3(w11),e7=add32_e7b(a3);ro r=Hx(a3,e7);u32 e6=Eu(a2,r.co);u32 OY=ty(o2(r.cc,uU),HQ(Dc(a3,a2),DS(e7,e6),fib));return(wh){OY,a3,e7,e6};}
#define _S3_RK(Wh,Oj) do{u8 YZ=0x0fu;u32 Nk=(Wh);while((u1)(YZ&1)){os(S3MASK,return 1u);od(s3_mask_evals);if(!qH(qv(wZ(Nk,(Oj),a2,fib).OY,0x7fffffffu))){u8 Q7=3u;u1 Lh=0u;while((u1)(Q7&1)){u32 w11=ty(Nk,oP(Lh,0x80000000u,0u));os(S3MASK,return 1u);od(s3_mask_evals);wh ev=wZ(w11,(Oj),a2,fib);if(!qH(ev.OY)){if(not1(x1((u1)((ev.e6>>31)&1),(u1)((ev.e7>>31)&1)))){u8 rc=stage3_test_w11_post(ev.a3,ev.e7,ev.e6,a2);if(rc!=0u){oY=0u;return(u1)(rc&1);}}}Lh=not1(Lh);Q7>>=1;}}Nk=Kh(Nk);YZ>>=1;}oY=0u;}while(0)
ow u1 stage3_check_y(void){od(s3_kp_calls);u32 y=L1,kp=NH,cw2=sH,fib=Fw;u8 qu=pX;u1 Ov=KL,FA=IP;u32 a2=nW(y,cw2),uU=Kw(kp),Sd=Jw(uU);u8 _sk=0xffu;u8 _a20=b8((u1)(a2&1)),_a21=b8((u1)((a2>>1)&1)),_a22=b8((u1)((a2>>2)&1)),_a23=b8((u1)((a2>>3)&1));u8 _f0=b8((u1)(fib&1)),_f1=b8((u1)((fib>>1)&1)),_f2=b8((u1)((fib>>2)&1)),_f3=b8((u1)((fib>>3)&1));u8 Qo=a8(_a20,0x55u),bad=x8(x8(0xaau,Qo),_f0);u8 Ju=o8(_a21,0x33u),Nq=0xccu;bad=o8(bad,x8(x8(Nq,Ju),_f1));u8 acD=x8(0x66u,a8(Nq,x8(0x66u,n8(Ju))));u8 FT=x8(x8(0xf0u,_a22),_a21),Jj=o8(_a22,0x0fu),NX=x8(FT,acD);bad=o8(bad,x8(x8(NX,Jj),_f2));u8 W7=x8(FT,a8(NX,x8(FT,n8(Jj))));bad=o8(bad,x8(x8(x8(0x1fu,W7),_a23),_f3));u1 is_odd=(u1)(qu&1);u1 IX=(u1)((qu>>1)&1);u1 Sz=(u1)((qu>>2)&1);u8 Gd=qe((u1)((qu>>4)&1),0x88u,qe((u1)((qu>>3)&1),0x11u,0x66u));u8 wn=a8(a8(_sk,n8(bad)),Gd);if(!un(wn)){return 0;}u32 ab9=ty(0x4080u,ty(oP(Sz,0,0x0010u),oP(IX,0,0x0100u)));u32 Px=oP(is_odd,0x15e40000u,0x15c40000u);while(un(wn)){os(S3LANE,return 1);od(s3_lane_trips);u8 adt=Fj(wn);wn=a8(wn,GH(wn,1));u8 Jx=qe(IX,3,1);u1 LM=0;while((u1)(Jx&1)){u32 SN=ty(ty(ab9,oP(LM,0x0400u,0)),(u32)adt);os(S3MASK_LO,return 1);od(s3_mask_lo_evals);if(!tN(rK(sO((u16)SN,(u16)uU,(u16)a2,(u16)fib),0x7fffu))){u8 I7=3;u1 Ly=0;while((u1)(I7&1)){u32 Qx=ty(SN,oP(Ly,0x8000u,0));os(S3MASK_LO,return 1);od(s3_mask_lo_evals);if(!tN(sO((u16)Qx,(u16)uU,(u16)a2,(u16)fib))){u8 Tu=3;u1 Mn=0;while((u1)(Tu&1)){u32 SF=ty(ty(Qx,Px),oP(Mn,0x00010000u,0));os(S3MASK,return 1);od(s3_mask_evals);if(!qH(qv(s3_eval_w11_lo22(SF,uU,a2,fib),0x7ffffu))){u8 PR=3;u1 Lp=0;while((u1)(PR&1)){u32 L9=ty(SF,oP(Lp,0x00080000u,0));os(S3MASK,return 1);od(s3_mask_evals);u32 e19=s3_eval_w11_lo22(L9,uU,a2,fib);if(!qH(qv(e19,0x1fffffu))){if(a1(Ov,not1(og))){if(!qH(qv(e19,0x3fffffu))){oY=0;pX=qu;_S3_RK(L9,uU);}}if(a1(FA,not1(og))){os(S3MASK,return 1);od(s3_mask_evals);u32 SU=o2(L9,0x00200000u);if(!qH(qv(s3_eval_w11_lo22(SU,Sd,a2,fib),0x3fffffu))){oY=1;pX=(u8)(qu^1);_S3_RK(SU,Sd);}}}Lp=not1(Lp);PR>>=1;}}Mn=not1(Mn);Tu>>=1;}}Ly=not1(Ly);I7>>=1;}}LM=not1(LM);Jx>>=1;}}return 0;}
#define _D10F(I,S){u1 _a=(u1)((a>>(I))&1),_b=(u1)((b>>(I))&1),_q=x1(_a,c);S=x1(_q,_b);c=x1(c,a1(_q,x1(_b,c)));}
_AI u16 Kn(u16 a,u16 b){u1 s0=x1((u1)(a&1),(u1)(b&1)),c=a1((u1)(a&1),(u1)(b&1)),s1,s2,s3,s4,s5,s6,s7,s8,s9;_D10F(1,s1)_D10F(2,s2)_D10F(3,s3)_D10F(4,s4)_D10F(5,s5)_D10F(6,s6)_D10F(7,s7)_D10F(8,s8)_D10F(9,s9)u1 vi=x1(x1((u1)((a>>10)&1),(u1)((b>>10)&1)),c);return pack16_u1(s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,vi,0,0,0,0,0);}
_AI u16 HG(u16 a,u16 b){u1 s0=x1((u1)(a&1),(u1)(b&1)),c=a1((u1)(a&1),(u1)(b&1)),s1,s2,s3,s4,s5,s6,s7,s8,s9,vi;_D10F(1,s1)_D10F(2,s2)_D10F(3,s3)_D10F(4,s4)_D10F(5,s5)_D10F(6,s6)_D10F(7,s7)_D10F(8,s8)_D10F(9,s9)_D10F(10,vi)return pack16_u1(s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,vi,c,0,0,0,0);}
_AI u32 sI(u16 F6,u32 U_,u1 u14,u32 abP){u16 rO=Kn(F6,(u16)(abP&0x7ffu));u32 R=qv(U_,0x3fffffu);u16 zf=HG(rO,(u16)(R&0x7ffu));u16 sL=rK(zf,0x7ffu);u1 c11=(u1)((zf>>11)&1);u1 u0=(u1)(rO&1),u1b=(u1)((rO>>1)&1),u2=(u1)((rO>>2)&1),u3=(u1)((rO>>3)&1);u1 u4=(u1)((rO>>4)&1),u5=(u1)((rO>>5)&1),u6=(u1)((rO>>6)&1),u7=(u1)((rO>>7)&1);u1 C4=(u1)((rO>>8)&1),u9=(u1)((rO>>9)&1),AD=(u1)((rO>>10)&1);u1 z0=(u1)(sL&1),z1=(u1)((sL>>1)&1),z2=(u1)((sL>>2)&1),z3=(u1)((sL>>3)&1);u1 z4=(u1)((sL>>4)&1),z5=(u1)((sL>>5)&1),z6=(u1)((sL>>6)&1),z7=(u1)((sL>>7)&1);u1 z8=(u1)((sL>>8)&1),z9=(u1)((sL>>9)&1),z10=(u1)((sL>>10)&1);u1 u18=x1(x1(u3,u7),z0),u19=x1(x1(u4,C4),z1),u20=x1(x1(u5,u9),z2),u21=x1(x1(AD,u6),z3);u1 u25=x1(x1(AD,z7),u14);u1 r18=(u1)((R>>18)&1),r19=(u1)((R>>19)&1),r20=(u1)((R>>20)&1),Ei=(u1)((R>>21)&1);u1 c18=x1(x1(x1(u18,u21),x1(u4,u25)),r18);u1 BP=x1(r18,u18),xn=o1(a1(r18,u18),a1(BP,c18));u1 EX=x1(r19,u19),z19=x1(EX,xn),c20=o1(a1(r19,u19),a1(EX,xn));u1 p20=x1(r20,u20),z20=x1(p20,c20),c21=o1(a1(r20,u20),a1(p20,c20));u1 p21=x1(Ei,u21),z21=x1(p21,c21);u1 u15=x1(x1(x1(u7,z4),x1(u5,z8)),z19);u1 qF=x1(x1(x1(C4,z5),x1(u6,z9)),z20);u1 u17=x1(x1(x1(u9,z6),x1(u7,z10)),z21);u1 TT=(u1)((R>>14)&1),EG=(u1)((R>>15)&1),yw=(u1)((R>>16)&1),EO=(u1)((R>>17)&1);u1 c14=x1(x1(x1(u0,u21),u17),x1(TT,u14));u1 p14=x1(TT,u14),YH=o1(a1(TT,u14),a1(p14,c14));u1 p15=x1(EG,u15),z15=x1(p15,YH),X7=o1(a1(EG,u15),a1(p15,YH));u1 p16=x1(yw,qF),z16=x1(p16,X7),c17=o1(a1(yw,qF),a1(p16,X7));u1 z17=x1(x1(EO,u17),c17);u1 u22=x1(x1(u1b,u18),z15),u23=x1(x1(u2,u19),z16),u24=x1(x1(u3,u20),z17);u1 u11=x1(x1(u22,u7),z4),u12=x1(x1(u23,C4),z5),u13=x1(x1(u24,u9),z6);u1 ul=(u1)((R>>11)&1),uc=(u1)((R>>12)&1),ua=(u1)((R>>13)&1);u1 Nt=x1(ul,u11),z11=x1(Nt,c11),OA=o1(a1(ul,u11),a1(Nt,c11));u1 YR=x1(uc,u12),z12=x1(YR,OA),c13=o1(a1(uc,u12),a1(YR,OA));u1 z13=x1(x1(ua,u13),c13);u1 u26=x1(x1(u22,u5),z19),u27=x1(x1(u23,u6),z20),u28=x1(x1(u24,u7),z21);u1 u29=x1(x1(u18,u14),z11),u30=x1(x1(u15,u19),z12),u31=x1(x1(qF,u20),z13);return ot(u0,u1b,u2,u3,u4,u5,u6,u7,C4,u9,AD,u11,u12,u13,u14,u15,qF,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31);}
#define V2 u32
#define u16_t u16
#define u8_t u8
#define VV o2
#define V7 qv
#define V3 ty
#define Wq Jh
#define V8 b32
#define GB oP
#define u16_x rG
#define u16_a rK
#define u16_o vn
#define u16_n qQ
#define u16_b b16
#define uy ox
#define u8_x x8
#define u8_a a8
#define u8_o o8
#define u8_n n8
#define u8_b b8
#define vw qe
#define uJ Ls
#define uA Mo
#define ahb(V)((u8)((V).lo))
#define ag6(V)((u8)((V).lo >> 8u))
#define aj9(V)((u8)((V).lo >> 16u))
#define ahq(V)((u8)((V).lo >> 24u))
#define agR(V)((u8)((V).hi))
#define aff(V)((u8)((V).hi >> 8u))
#define KD(V)((u8)((V).lo))
#define HR(V)((u8)((V).lo >> 8u))
#define Ky(V)((u8)((V).hi))
#define ah7(V)((u8)(V))
#define afi(V)((u8)((V)>> 8u))
#define ahy(V)((u8)((V)>> 16u))
#define ai0(V)((u8)((V)>> 24u))
#define HN(V)((u8)(V))
#define HX(V)((u8)((V)>> 8u))
#define wE(V)((u8)(V))
_AI u24_t VL(u24_t a,u24_t b){return(u24_t){(u16)((a.lo&0x0fffu)|((b.lo&0x000fu)<<12)),(u8)((b.lo>>4)&0xffu)};}
_AI u16 ab6(u24_t v){return(u16)((v.lo>>12)|((u16)v.hi<<4));}
_AI u16 Xy(u16 a,u16 b){return(u16)((a&0x003fu)|((b&0x003fu)<<6));}
_AI u8 ae6(u16 v){return(u8)((v>>6)&0x3fu);}
_AI u24_t Ls(u1 s,u24_t a,u24_t b){return(u24_t){ox(s,a.lo,b.lo),qe(s,a.hi,b.hi)};}
_AI oD Mo(u1 s,oD a,oD b){return(oD){oP(s,a.lo,b.lo),ox(s,a.hi,b.hi)};}
_AI oD zc(u24_t a,u24_t b){u32 lo=(u32)a.lo|((u32)a.hi<<16)|(((u32)b.lo&0xffu)<<24);u16 hi=(u16)((b.lo>>8)|((u16)b.hi<<8));return(oD){lo,hi};}
_AI oD Xp(u24_t a){return zc(a,a);}
typedef struct{u1 ul,uc,ua,Ei;u1 yH,o2,MO,Ms,Ln,LK;u1 AI,D6,vJ,Cq,xH,ux,ur;}pq;
_AI pq tx(u32 qi){u1 ul=(u1)((qi>>11)&1),uc=(u1)((qi>>12)&1),ua=(u1)((qi>>13)&1),Ei=(u1)((qi>>21)&1);u1 rb0=(u1)((qi>>22)&1),yH=(u1)((qi>>23)&1),rb2=(u1)((qi>>24)&1),ZJ=(u1)((qi>>25)&1);u1 rb4=(u1)((qi>>26)&1),rb5=(u1)((qi>>27)&1),rb6=(u1)((qi>>28)&1),rb7=(u1)((qi>>29)&1);u1 AI=not1(rb0),nr1=not1(yH),vJ=not1(rb2),Cq=not1(ZJ);u1 D6=a1(AI,nr1),xH=a1(Cq,not1(rb4)),ux=a1(xH,not1(rb5)),ur=a1(ux,not1(rb6));return(pq){ul,uc,ua,Ei,yH,x1(ZJ,vJ),x1(rb4,a1(Cq,vJ)),x1(rb5,a1(xH,vJ)),x1(rb6,a1(ux,vJ)),x1(rb7,a1(ur,vJ)),AI,D6,vJ,Cq,xH,ux,ur};}
_AI pq Et(u1 s,pq a,pq b){return(pq){n7(s,a.ul,b.ul),n7(s,a.uc,b.uc),n7(s,a.ua,b.ua),n7(s,a.Ei,b.Ei),n7(s,a.yH,b.yH),n7(s,a.o2,b.o2),n7(s,a.MO,b.MO),n7(s,a.Ms,b.Ms),n7(s,a.Ln,b.Ln),n7(s,a.LK,b.LK),n7(s,a.AI,b.AI),n7(s,a.D6,b.D6),n7(s,a.vJ,b.vJ),n7(s,a.Cq,b.Cq),n7(s,a.xH,b.xH),n7(s,a.ux,b.ux),n7(s,a.ur,b.ur)};}
#define FA1(S_V,Tm,xC,R_O,C_O) do{u1 _q=x1((S_V),(xC));(R_O)=x1(_q,(Tm));(C_O)=x1((Tm),a1(_q,x1((Tm),(xC))));}while(0)
#define _KP return ot(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);
#define _SB(I) u1 q##I=(u1)((x>>I##u)&1),b##I=x1(q##I,br);br=a1(not1(q##I),br);
_AI u32 ut(u32 x){u1 b0=(u1)(x&1),b1=(u1)((x>>1)&1),b2=(u1)((x>>2)&1),b3=(u1)((x>>3)&1),b4=(u1)((x>>4)&1),b5=(u1)((x>>5)&1),b6=(u1)((x>>6)&1),b7=(u1)((x>>7)&1),b8=(u1)((x>>8)&1),b9=(u1)((x>>9)&1),b10=(u1)((x>>10)&1),b11=(u1)((x>>11)&1),b12=(u1)((x>>12)&1),b13=(u1)((x>>13)&1),b14=(u1)((x>>14)&1),b15=(u1)((x>>15)&1),b16=(u1)((x>>16)&1),b17=(u1)((x>>17)&1),b18=(u1)((x>>18)&1),b19=(u1)((x>>19)&1),b20=(u1)((x>>20)&1);u1 xt=(u1)((x>>21)&1),b21=not1(xt),br=b21;_SB(22)_SB(23)_SB(24)_SB(25)_SB(26)_SB(27)_SB(28)_SB(29)_SB(30)u1 b31=x1((u1)((x>>31)&1),br);_KP}
_AI u1 Bd(u32 y,u32 OO,u8 qu,u1 FL,u1 DM){os(F10PRE,return 1u);od(f10_pre_hits);u32 kp=nW(tO,nW(OO,y));u1 Ov=a1(FL,not1((u1)((kp>>30)&1)));u1 FA=0u;if(DM){if(qu&1){od(pb_odd_f10pre);}else{od(pb_even_f10pre);}u32 kpB=ut(kp);FA=not1((u1)((kpB>>30)&1));}if(a1(o1(Ov,FA),not1(og))){if(tq>=V86_CAP_S3_KP){od(cap_aborts);return 1u;}tq=add32(tq,1u);L1=y;NH=kp;KL=Ov;IP=FA;pX=qu;if(FA){if(qu&1){od(pb_odd_s3kp);}else{od(pb_even_s3kp);}}if(stage3_check_y()){return 1u;}}return 0u;}
#define _F7B(I){u1 _b=(u1)((B>>(I))&1),_p=x1(not1((u1)((A>>(I))&1)),_b);br=x1(_b,a1(_p,x1(_b,br)));}
#define _F7S(I,V){u1 _b=(u1)((B>>(I))&1),_p=x1(not1((u1)((A>>(I))&1)),_b);V=not1(x1(_p,br));br=x1(_b,a1(_p,x1(_b,br)));}
_AI u8 d11_f10sub_ab(u32 A,u32 B){u1 br=a1(not1((u1)(A&1)),(u1)(B&1)),s3,vi,s14,DG,Dr,Cg,Dq,CX,s24,BG,Dk,wN,yU,D_,DZ,yd;_F7B(1)_F7B(2)_F7S(3,s3)_F7B(4)_F7B(5)_F7B(6)_F7B(7)_F7B(8)_F7B(9)_F7S(10,vi)_F7B(11)_F7B(12)_F7B(13)_F7S(14,s14)_F7B(15)_F7S(16,DG)_F7B(17)_F7B(18)_F7B(19)_F7S(20,Dr)_F7S(21,Cg)_F7S(22,Dq)_F7S(23,CX)_F7S(24,s24)_F7S(25,BG)_F7S(26,Dk)_F7S(27,wN)_F7S(28,yU)_F7S(29,D_)_F7S(30,DZ)yd=x1(x1((u1)((A>>31)&1),(u1)((B>>31)&1)),br);u1 e20=not1(x1(x1(Dr,DG),yd)),e27=not1(x1(x1(vi,wN),yd)),e14=not1(x1(x1(s3,s14),yd));u1 aby=o1(o1(o1(Cg,Dq),o1(CX,s24)),o1(BG,Dk)),ab5=o1(o1(wN,yU),o1(D_,DZ));return(u8)((u8)e20|((u8)e27<<1)|((u8)e14<<2)|((u8)aby<<3)|((u8)ab5<<4));}
_AI u1 qE(u16 F6,u32 qi,u8 qu,u1 u14b){os(S2Y,return 1);od(s2y_lanes);u32 y=sI(F6,qi,u14b,sH);u32 OO=oZ(y);u8 fl=d11_f10sub_ab(u_,OO);u1 e20=(u1)(fl&1),e27=(u1)((fl>>1)&1),e14=(u1)((fl>>2)&1),RN=not1((u1)((fl>>3)&1)),Q6=not1((u1)((fl>>4)&1));u1 FL=a1(e20,a1(e27,e14)),DM=0;if(a1(o1((u1)(qu&1),(u1)xN),not1(og))){DM=FL;if(RN){if(FL){DM=0;}else{DM=n7(Q6,a1(not1(e20),a1(e27,not1(e14))),a1(e20,a1(not1(e27),e14)));}}}if(o1(FL,DM)){return Bd(y,OO,qu,FL,DM);}return 0;}
#define _HM(X,K)((u1)(((X)>>(K))&1))
#define ts(K,HM,aeA,ae_,W8,rb,u14b,bu1,bu2,bu3,bu4,bu5,bu6,bu7,aco,aeM,abW,adR,adi,abL,ac_,acR,ae4,aeC,adK,abY,bz7,abe,acM,ab1,VU,WH,Wa,Xa,WA) do{if(_HM(aeA,K)){qD(FIN25,return 1u);od(fin25_hits);u1 Pd=_HM(ae_,K),b22=_HM(aeC,K),c23=x1(_HM(W8,K),b22),R23=x1((rb).yH,a1((rb).AI,Pd));u1 b23=_HM(adK,K),b24=_HM(abY,K),_a2=a1(x1(R23,b23),x1(b23,c23));u1 Vo=_HM(aco,K),b11=_HM(aeM,K),b13=_HM(adR,K),Ti=_HM(Wa,K),NK=_HM(ab1,K),P6=x1(b13,Ti);u1 abt=x1(x1(_HM(Xa,K),P6),Vo),_v=x1(b23,b24),_u1=x1(abt,_v),_a3=a1(not1(_u1),x1(_a2,_v)),R24=x1(x1(_u1,_a2),b23);u1 aeE=x1(x1(_HM(WA,K),b11),NK),q25=x1(aeE,_a3),b25=x1(Vo,_HM(bz7,K)),R25=x1(q25,b25);u1 br2=a1((rb).D6,Pd),za=a1(x1(R24,(rb).vJ),x1(br2,(rb).vJ)),WF=x1(R25,x1((rb).o2,za));u1 Jb=x1(b25,a1(q25,x1(x1(b25,b24),_a3)));u1 b12=_HM(abW,K),u29=x1(_HM(ac_,K),x1(b11,_HM(VU,K))),b26=x1(x1(b22,_HM(bu5,K)),_HM(abe,K));u1 q26=x1(x1(x1(_HM(bu1,K),b12),u29),Jb),Wl=x1(x1(q26,b26),x1((rb).MO,a1((rb).Cq,za)));if(!o1(WF,Wl)){qD(FIN29,return 1u);od(fin29_hits);u1 Oe=x1(b26,a1(q26,x1(b26,Jb))),b15=_HM(adi,K),adH=x1(b12,_HM(WH,K));u1 u30=x1(x1(b15,_HM(acR,K)),adH),u31=x1(x1(_HM(abL,K),_HM(ae4,K)),P6);u1 b27=x1(x1(b23,_HM(bu6,K)),_HM(acM,K)),u28=x1(x1(b24,NK),_HM(bu7,K));u1 wN=x1(x1(_HM(bu2,K),b13),u30),yU=x1(x1(_HM(bu3,K),(u14b)),u31),ad3=x1(_HM(bu4,K),b15);u1 R27,Kr,Zp,H_;FA1(wN,b27,Oe,R27,Kr);FA1(yU,u28,Kr,Zp,H_);u1 R29=x1(x1(ad3,u29),H_);u1 bad=o1(x1(R27,x1((rb).Ms,a1((rb).xH,za))),o1(x1(Zp,x1((rb).Ln,a1((rb).ux,za))),x1(R29,x1((rb).LK,a1((rb).ur,za)))));(HM)=not1(bad);}}}while(0)
typedef struct{u8 lo;u1 b8,b9,b10,b11;}u12_t;typedef struct{u1 b0,b1,b2,b3,b4,b5;}u6_t;typedef struct{u1 b0,b1,b2,b3;}u4_t;typedef struct{u1 b0,b1;}u2_t;_AI u12_t u12_x(u12_t a,u12_t b){return(u12_t){x8(a.lo,b.lo),x1(a.b8,b.b8),x1(a.b9,b.b9),x1(a.b10,b.b10),x1(a.b11,b.b11)};}_AI u12_t u12_a(u12_t a,u12_t b){return(u12_t){a8(a.lo,b.lo),a1(a.b8,b.b8),a1(a.b9,b.b9),a1(a.b10,b.b10),a1(a.b11,b.b11)};}_AI u12_t u12_o(u12_t a,u12_t b){return(u12_t){o8(a.lo,b.lo),o1(a.b8,b.b8),o1(a.b9,b.b9),o1(a.b10,b.b10),o1(a.b11,b.b11)};}_AI u12_t u12_n(u12_t a){return(u12_t){n8(a.lo),not1(a.b8),not1(a.b9),not1(a.b10),not1(a.b11)};}_AI u12_t u12_b(u1 s){u8 m=qe(s,0xffu,0u);return(u12_t){m,s,s,s,s};}_AI u12_t aea(void){return(u12_t){0u,0u,0u,0u,0u};}_AI u12_t x_(u1 s,u12_t a,u12_t b){return(u12_t){qe(s,a.lo,b.lo),n7(s,a.b8,b.b8),n7(s,a.b9,b.b9),n7(s,a.b10,b.b10),n7(s,a.b11,b.b11)};}_AI u12_t GP(u24_t v){return(u12_t){(u8)(v.lo),(u1)((v.lo>>8)&1),(u1)((v.lo>>9)&1),(u1)((v.lo>>10)&1),(u1)((v.lo>>11)&1)};}_AI u12_t FW(u24_t v){return(u12_t){(u8)((v.lo>>12)|((u16)(v.hi&0x0fu)<<4)),(u1)((v.hi>>4)&1),(u1)((v.hi>>5)&1),(u1)((v.hi>>6)&1),(u1)((v.hi>>7)&1)};}_AI u24_t sX(u12_t a,u12_t b){u16 lo=(u16)a.lo|((u16)a.b8<<8)|((u16)a.b9<<9)|((u16)a.b10<<10)|((u16)a.b11<<11)|(((u16)(b.lo&0x0fu))<<12);u8 hi=(u8)((b.lo>>4)|((u8)b.b8<<4)|((u8)b.b9<<5)|((u8)b.b10<<6)|((u8)b.b11<<7));return(u24_t){lo,hi};}_AI u8 ze(u12_t v){return v.lo;}_AI u8 yX(u12_t v){return(u8)((u8)v.b8|((u8)v.b9<<1)|((u8)v.b10<<2)|((u8)v.b11<<3));}_AI u6_t u6_x(u6_t a,u6_t b){return(u6_t){x1(a.b0,b.b0),x1(a.b1,b.b1),x1(a.b2,b.b2),x1(a.b3,b.b3),x1(a.b4,b.b4),x1(a.b5,b.b5)};}_AI u6_t u6_a(u6_t a,u6_t b){return(u6_t){a1(a.b0,b.b0),a1(a.b1,b.b1),a1(a.b2,b.b2),a1(a.b3,b.b3),a1(a.b4,b.b4),a1(a.b5,b.b5)};}_AI u6_t u6_o(u6_t a,u6_t b){return(u6_t){o1(a.b0,b.b0),o1(a.b1,b.b1),o1(a.b2,b.b2),o1(a.b3,b.b3),o1(a.b4,b.b4),o1(a.b5,b.b5)};}_AI u6_t u6_n(u6_t a){return(u6_t){not1(a.b0),not1(a.b1),not1(a.b2),not1(a.b3),not1(a.b4),not1(a.b5)};}_AI u6_t u6_b(u1 s){return(u6_t){s,s,s,s,s,s};}_AI u6_t ae8(void){return(u6_t){0u,0u,0u,0u,0u,0u};}_AI u6_t Ak(u1 s,u6_t a,u6_t b){return(u6_t){n7(s,a.b0,b.b0),n7(s,a.b1,b.b1),n7(s,a.b2,b.b2),n7(s,a.b3,b.b3),n7(s,a.b4,b.b4),n7(s,a.b5,b.b5)};}_AI u6_t K0(u12_t v){return(u6_t){(u1)(v.lo&1),(u1)((v.lo>>1)&1),(u1)((v.lo>>2)&1),(u1)((v.lo>>3)&1),(u1)((v.lo>>4)&1),(u1)((v.lo>>5)&1)};}_AI u6_t I4(u12_t v){return(u6_t){(u1)((v.lo>>6)&1),(u1)((v.lo>>7)&1),v.b8,v.b9,v.b10,v.b11};}_AI u12_t tH(u6_t a,u6_t b){u8 lo=(u8)((u8)a.b0|((u8)a.b1<<1)|((u8)a.b2<<2)|((u8)a.b3<<3)|((u8)a.b4<<4)|((u8)a.b5<<5)|((u8)b.b0<<6)|((u8)b.b1<<7));return(u12_t){lo,b.b2,b.b3,b.b4,b.b5};}_AI u8 N0(u6_t v){return(u8)((u8)v.b0|((u8)v.b1<<1)|((u8)v.b2<<2)|((u8)v.b3<<3)|((u8)v.b4<<4)|((u8)v.b5<<5));}_AI u4_t u4_x(u4_t a,u4_t b){return(u4_t){x1(a.b0,b.b0),x1(a.b1,b.b1),x1(a.b2,b.b2),x1(a.b3,b.b3)};}_AI u4_t u4_a(u4_t a,u4_t b){return(u4_t){a1(a.b0,b.b0),a1(a.b1,b.b1),a1(a.b2,b.b2),a1(a.b3,b.b3)};}_AI u4_t u4_o(u4_t a,u4_t b){return(u4_t){o1(a.b0,b.b0),o1(a.b1,b.b1),o1(a.b2,b.b2),o1(a.b3,b.b3)};}_AI u4_t u4_n(u4_t a){return(u4_t){not1(a.b0),not1(a.b1),not1(a.b2),not1(a.b3)};}_AI u4_t u4_b(u1 s){return(u4_t){s,s,s,s};}_AI u4_t afb(void){return(u4_t){0u,0u,0u,0u};}_AI u4_t AV(u1 s,u4_t a,u4_t b){return(u4_t){n7(s,a.b0,b.b0),n7(s,a.b1,b.b1),n7(s,a.b2,b.b2),n7(s,a.b3,b.b3)};}_AI u4_t CQ(u8 v){return(u4_t){(u1)(v&1),(u1)((v>>1)&1),(u1)((v>>2)&1),(u1)((v>>3)&1)};}_AI u4_t BJ(u8 v){return(u4_t){(u1)((v>>4)&1),(u1)((v>>5)&1),(u1)((v>>6)&1),(u1)((v>>7)&1)};}_AI u8 sz(u4_t a,u4_t b){return(u8)((u8)a.b0|((u8)a.b1<<1)|((u8)a.b2<<2)|((u8)a.b3<<3)|((u8)b.b0<<4)|((u8)b.b1<<5)|((u8)b.b2<<6)|((u8)b.b3<<7));}_AI u8 wF(u4_t v){return(u8)((u8)v.b0|((u8)v.b1<<1)|((u8)v.b2<<2)|((u8)v.b3<<3));}_AI u2_t u2_x(u2_t a,u2_t b){return(u2_t){x1(a.b0,b.b0),x1(a.b1,b.b1)};}_AI u2_t u2_a(u2_t a,u2_t b){return(u2_t){a1(a.b0,b.b0),a1(a.b1,b.b1)};}_AI u2_t u2_o(u2_t a,u2_t b){return(u2_t){o1(a.b0,b.b0),o1(a.b1,b.b1)};}_AI u2_t u2_n(u2_t a){return(u2_t){not1(a.b0),not1(a.b1)};}_AI u2_t u2_b(u1 s){return(u2_t){s,s};}_AI u2_t afa(void){return(u2_t){0u,0u};}_AI u2_t AH(u1 s,u2_t a,u2_t b){return(u2_t){n7(s,a.b0,b.b0),n7(s,a.b1,b.b1)};}_AI u2_t Mm(u4_t v){return(u2_t){v.b0,v.b1};}_AI u2_t MZ(u4_t v){return(u2_t){v.b2,v.b3};}_AI u4_t uK(u2_t a,u2_t b){return(u4_t){a.b0,a.b1,b.b0,b.b1};}_AI u8 Ne(u2_t v){return(u8)((u8)v.b0|((u8)v.b1<<1));}_AI oD aca(void){return(oD){0u,0u};}_AI u24_t aej(void){return(u24_t){0u,0u};}_AI u16 aeF(void){return 0u;}_AI u8 afd(void){return 0u;}_AI u24_t WO(oD v){return(u24_t){(u16)((v.lo>>24)|((u16)(v.hi&0xffu)<<8)),(u8)(v.hi>>8)};}_AI u8 JH(u16 v){return(u8)(v>>8);}_AI u16 tE(u8 a,u8 b){return(u16)((u16)a|((u16)b<<8));}_AI oD Ug(u24_t a,u24_t b){return zc(a,b);}
#define Az uA
#define selectu24 uJ
#define selectu16 uy
#define selectu12 x_
#define selectu8 vw
#define selectu6 Ak
#define selectu4 AV
#define selectu2 AH
#define ac3(V)((u24_t){(u16)((V).lo),(u8)((V).lo>>16)})
#define _FBC(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,Lr,MI,MF,Kk,HL) ts(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,Lr,MI,MF,Kk,HL)
_AI u8 oj(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7){return(u8)(((u8)b0<<0)|((u8)b1<<1)|((u8)b2<<2)|((u8)b3<<3)|((u8)b4<<4)|((u8)b5<<5)|((u8)b6<<6)|((u8)b7<<7));}
#define _F2(...) _FBC(0,AJ,__VA_ARGS__);_FBC(1,AX,__VA_ARGS__);
#define _F4(...) _F2(__VA_ARGS__)_FBC(2,CS,__VA_ARGS__);_FBC(3,Cj,__VA_ARGS__);
#define _F6(...) _F4(__VA_ARGS__)_FBC(4,FC,__VA_ARGS__);_FBC(5,Ez,__VA_ARGS__);
#define _F8(...) _F6(__VA_ARGS__)_FBC(6,Kf,__VA_ARGS__);_FBC(7,J0,__VA_ARGS__);
#define _AY2 o1(AJ,AX)
#define _AY4 o1(o1(AJ,AX),o1(CS,Cj))
#define _AY6 o1(o1(o1(AJ,AX),o1(CS,Cj)),o1(FC,Ez))
#define _AY8 o1(o1(o1(AJ,AX),o1(CS,Cj)),o1(o1(FC,Ez),o1(Kf,J0)))
#define _CF(N,O,S,R,C,...) do{u1 AJ=0u,AX=0u,CS=0u,Cj=0u,FC=0u,Ez=0u,Kf=0u,J0=0u;u8 _s=(S),_r=(R),_c=(C);_F##N(_s,_r,_c,__VA_ARGS__)if(_AY##N){(O)=oj(AJ,AX,CS,Cj,FC,Ez,Kf,J0);}else{(O)=0u;}}while(0)
static u1 uP=0u;
#define Az uA
#define selectu24 uJ
#define selectu16 uy
#define selectu12 x_
#define selectu8 vw
#define selectu6 Ak
#define selectu4 AV
#define selectu2 AH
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
#define _D21P(H,P) H##_t ac0=P##u0,abH=P##u1,aez=P##u2,ads=P##u3,VC=P##u4,abh=P##u6,K5=P##u7,Bu=P##u8l,acy=P##z0,acJ=P##z1,acg=P##z3,adF=P##z4,aes=P##z5,QI=P##z7,Vs=P##cz,wq=H##_x(H##_x(ads,K5),acy),GQ=H##_x(K5,adF),wD=H##_x(wq,QI),D3=H##_x(abh,acg),Mw=H##_x(H##_x(wD,VC),D3),Tr=H##_x(abH,wq),JG=H##_x(ac0,K5),Bl=H##_x(H##_x(VC,Bu),acJ),L0=H##_x(Bu,aes),Rl=H##_x(aez,Bl),JR=H##_x(H##_x(wD,Bu),GQ),OE,QN,Is,T0,T4,U8,Fx,Vy,Bv,Pk,IW,wG,Ac;
#define yV(x)(x)
#define Bq(x)(x)
#define tu(x)(x)
#define Br(x)(x)
#define Be(x)(x)
_AI u24_t HB(u12_t x){return sX(x,u12_n(x));}
_AI u16 J2(u8 x){return tE(x,n8(x));}
_AI u8 Kd(u16 x){return(u8)x;}
_AI u12_t KI(u6_t x){return tH(x,u6_n(x));}
_AI u8 CF(u4_t x){return sz(x,u4_n(x));}
_AI u4_t M6(u2_t x){return uK(x,u2_n(x));}
#define _FIN_R(V,SI,RH,RL) u8 N5=0x0fu;u1 sK=0,pN=0;while((u1)(N5&1)){u1 Gb=x1(sK,pN);V##_t ac7=select##V(sK,select##V(pN,Tl,Th),select##V(pN,Sl,Sh));V##_t W1=select##V(sK,select##V(pN,tU,uh),select##V(pN,um,tR));V##_t PV=select##V(sK,select##V(pN,sG,sA),select##V(pN,sE,sD));u32 R_q=oP(pN,(RL),(RH));pq abf=Et(pN,rl,rh);u8 V5=qe(pN,(u8)((SI##u)+1),(u8)(SI##u));V##_t VI=select##V(Gb,QV,NE),W6=select##V(sK,yf,uL),V0=select##V(sK,ya,uI);V##_t Xb=select##V(sK,select##V(pN,Nr,JV),select##V(pN,Js,wP));V##_t WB=select##V(sK,yP,qP),VR=select##V(sK,yK,uM);V##_t Wr=select##V(sK,select##V(pN,OL,Ji),select##V(pN,H8,wW));V##_t Wy=select##V(sK,C6,yM),Tp=select##V(Gb,R1,R0);V##_t Ui=select##V(sK,select##V(pN,Y2,Y3),select##V(pN,X3,X2));V##_t UM=select##V(sK,select##V(pN,Y4,Y5),select##V(pN,X5,X4));if(h932_fin_s##SI(ac7,W1,PV,R_q,abf,V5,ub,b9,Gb,qB,u2,u3,u4,FK,u6,u7,VI,W6,V0,Xb,u15,qF,j1,u19,u20,WB,VR,Wr,j2,yY,z20,Wy,Tp,Ui,UM,t4,t5)){return 1;}if(og){return 0;}sK=x1(sK,pN);pN=not1(pN);N5>>=1;}
#define _FIN_U(V,SI,RH,RL) if(h932_fin_s##SI(Sh,tR,sD,(RH),rh,(u8)(SI##u),ub,b9,0,qB,u2,u3,u4,FK,u6,u7,NE,uL,uI,wP,u15,qF,j1,u19,u20,qP,uM,wW,j2,yY,z20,yM,R0,X2,X4,t4,t5)){return 1;}if(og){return 0;}if(h932_fin_s##SI(Sl,um,sE,(RL),rl,(u8)((SI##u)+1),ub,b9,1,qB,u2,u3,u4,FK,u6,u7,QV,uL,uI,Js,u15,qF,j1,u19,u20,qP,uM,H8,j2,yY,z20,yM,R1,X3,X5,t4,t5)){return 1;}if(og){return 0;}if(h932_fin_s##SI(Th,uh,sA,(RH),rh,(u8)(SI##u),ub,b9,1,qB,u2,u3,u4,FK,u6,u7,QV,yf,ya,JV,u15,qF,j1,u19,u20,yP,yK,Ji,j2,yY,z20,C6,R1,Y3,Y5,t4,t5)){return 1;}if(og){return 0;}if(h932_fin_s##SI(Tl,tU,sG,(RL),rl,(u8)((SI##u)+1),ub,b9,0,qB,u2,u3,u4,FK,u6,u7,NE,yf,ya,Nr,u15,qF,j1,u19,u20,yP,yK,OL,j2,yY,z20,C6,R0,Y2,Y4,t4,t5)){return 1;}if(og){return 0;}
#define oE(K,V,H,L,LO,HI,JN,SI,Q,W,RH,RL,R4) _S2P(K,V,V##_t,select##V,V##_x,V##_a,V##_o,V##_n,V##_b,H,L,LO,HI,JN,SI,Q,W,RH,RL,R4)
#define _S2P(K,V,VT,SV,VX,VA,VO,VN,VB,H,L,LO,HI,JN,SI,Q,W,RH,RL,R4)\
do{_P0(K,H##_t adQ=H##_b((u1)(((RH)>>8)&1));Bv=H##_x(Bu,adQ);Pk=H##_x(Bv,Vs);VT p8=JN(Bv),r8=VB((u1)(((RH)>>8)&1));)VT cz9=_PX(K,VX(r8,VA(p8,VX(r8,L(Vs)))),VX(IW,H##_n(Bv)));_P0(K,IW=LO(cz9);)_P0(K,VT c9=VB((u1)(((W)>>9)&1));)VT Dj=_PX(K,VX(Ay,c9),OE),jd=_PX(K,VA(Ay,c9),QN);_B9G(Q,VT je=VO(Ay,c9);)VT r9=VB((u1)(((RH)>>9)&1)),QH=VX(Dj,r9),aee=VX(QH,cz9);VT j3=VX(r9,cz9);VT jf=VX(r9,VA(QH,j3));_B9G(Q,VT jg=VX(jf,j3);)VT u18=_PX(K,L(wq),wq),u19=_PX(K,JN(Bl),H##_n(Bl)),EQ=_PX(K,VX(VX(u5,Dj),z2),Is);VT kw=_PX(K,L(GQ),GQ),kx=_PX(K,JN(L0),H##_n(L0)),kv=_PX(K,VX(Dj,z6),T0);_P0(K,wG=H##_x(GQ,Pk);)VT adC=_PX(K,JN(wG),wG),UB=VX(kx,aee),kt=VX(UB,u6);VT uz7=_PX(K,L(wD),wD),S5=_PX(K,L(D3),D3),j8=_PX(K,L(Mw),Mw),j6=_PX(K,L(Tr),Tr),j7=_PX(K,JN(Rl),H##_n(Rl)),t2=_PX(K,JN(JR),H##_n(JR));_P0(K,Ac=H##_x(H##_x(Bl,L0),wG);)VT t3=_PX(K,JN(Ac),Ac);VT t4=VX(UB,EQ),t5=_PX(K,L(JG),JG);pq rh=tx((RH)),rl=tx((RL));u1 x4=(u1)(((RH)>>14)&1),Hy=(u1)(((RH)>>15)&1);u1 Nd=(u1)(((RH)>>10)&1),G4=rh.ul,GV=rh.uc,Pp=rh.ua;VT Oh=VB(Nd),ul=VB(G4),uc=VB(GV),ua=VB(Pp);VT EG=VB(Hy),yw=VB((u1)(((RH)>>16)&1)),Bm=VB(rh.Ei);VT kk=VB(x1(Nd,G4)),kl=VB(x1(G4,GV)),km=VB(x1(GV,Pp));_P0(K,VT Ot=VB((u1)(((W)>>10)&1));)VT jh=VB(x1(Hy,x4)),ji=VB(a1(x4,Hy));VT Gn=VB(rh.AI),Ht=VB(rl.AI),yz=VB(x1(rh.yH,rl.yH));VT j5=_PX(K,VX(u3,EQ),T4),IU=VB(x4);_P0(K,H##_t Bs=H##_b(x4),abA=H##_x(wq,Bs),aeZ=H##_x(QI,Bs);)VT q0=_PX(K,L(abA),VX(u18,IU)),q1=_PX(K,L(aeZ),VX(z7,IU));VT j4=VX(VX(t3,VB(rh.yH)),Dj);VT k8=_PX(K,VX(jd,Ot),U8),j9=VX(k8,Oh),jb=VX(j9,jf),ka=VX(Oh,jf),k0=VX(kk,VA(j9,ka)),k2=VX(k0,ka),k4=VX(t2,VX(k8,k0)),k6=VX(VN(k4),ka),b20=_PX(K,VX(k8,S5),Fx),kc=VX(Bm,b20),ke=_PX(K,VX(u0,b20),Vy);_P0(K,OE=HI(Dj);QN=HI(jd);Is=HI(EQ);T0=HI(kv);T4=HI(j5);U8=HI(k8);Fx=HI(b20);Vy=HI(ke);)VT k9=k8,ja=j9,jc=jb,kb=ka,k1=k0,k3=k2,k5=k4,k7=k6,kd=kc,kf=ke;(void)ja;(void)jc;_B9G(Q,k9=VX(je,Ot);ja=VX(k9,Oh);jc=VX(ja,jg);kb=VX(Oh,jg);k1=VX(kk,VA(ja,kb));k3=VX(k1,kb);k5=VX(t2,VX(k9,k1));k7=VX(VN(k5),kb);VT b21=VX(k9,S5);kd=VX(Bm,b21);kf=VX(u0,b21);)VT EO=VB((u1)(((RH)>>17)&1)),r18=VB((u1)(((RH)>>18)&1));VT r19=VB((u1)(((RH)>>19)&1)),r20=VB((u1)(((RH)>>20)&1));_P0(K,H##_t Bj=H##_b((u1)(((RH)>>18)&1)),WT=H##_b((u1)(((RH)>>17)&1)),Gg=H##_x(Bj,wq),CC=H##_x(Mw,Bj),K1=H##_x(CC,Bs),W0=H##_x(WT,K1),Rb=H##_x(Bj,H##_a(Gg,H##_x(Bj,CC)));)VT BP=_PX(K,L(Gg),VX(r18,u18)),Sw=_PX(K,L(CC),VX(j8,r18)),Z2=_PX(K,L(K1),VX(Sw,IU)),ksp=_PX(K,L(W0),VX(EO,Z2)),Xo=_PX(K,L(Rb),VX(r18,VA(BP,VX(r18,Sw))));(void)Sw;(void)Z2;(void)jd;(void)r18;(void)u18;(void)uz7;(void)S5;(void)j8;VT EX=VX(r19,u19),z9u=VX(EX,Xo),FK=VX(u5,z9u);VT c0u=VX(r19,VA(EX,VX(r19,Xo)));VT I6=VA(BP,EX),u50=VX(adC,FK);VT EF=VX(r20,EQ),ky=VX(EF,c0u);VT QD=VX(r20,c0u),kg=VX(r20,VA(EF,QD)),kh=kg;_B9G(Q,kh=VX(kg,QD);)VT F0=VA(I6,EF),q4=VX(kc,kg),q6=VX(VX(kv,VX(u7,jb)),q4);VT Ou=F0,q5=q4,q7=q6;_B9G(Q,Ou=VX(I6,F0);q5=VX(kd,kh);q7=VX(VX(VN(kv),VX(u7,jc)),q5);)VT q2=_PX(K,L(H##_a(Gg,Bs)),VA(BP,IU)),q3=VA(I6,IU),YQ=VX(ky,q3);VT Pe=VX(u50,q2);VT Ve=VX(kt,YQ),RY=VX(yw,Ve);VT z5p=VX(Pe,jh),c6p=VO(ji,VA(Pe,jh));VT z6p=VX(RY,c6p),c7p=VX(yw,VA(RY,VX(yw,c6p)));VT kn=VX(EO,c7p);VT C5=VX(j6,z5p),Ua=VX(j7,z6p);VT P_=VX(C5,kw),R3=VX(Ua,kx);VT Yl=VX(ul,P_),ZB=VX(uc,R3);VT X8=VX(Pe,BP);VT Yg=VX(Ve,I6),XF=VX(yw,Yg);VT wK=VX(EG,X8),Bi=VA(wK,XF);VT Wg=VX(q2,BP);u8 jj=3u;u1 pb=0u;while((u1)(jj&1)){u1 ub=x1(x4,pb);VT u14=VB(ub);VT j1=SV(pb,VN(q0),q0);VT j2=SV(pb,VN(q1),q1);VT yY=SV(pb,Wg,q2);VT u15=SV(pb,X8,Pe);VT NG=SV(pb,VX(ky,VA(I6,u14)),YQ),qF=SV(pb,Yg,Ve),p16=SV(pb,XF,RY);VT ks=SV(pb,VN(ksp),ksp);u8 jk=(Q);u1 b9=0u;while((u1)(jk&1)){VT Z9=SV(b9,VN(j4),j4),u20=SV(b9,VN(EQ),EQ);VT Rc=SV(b9,VN(kv),kv),u30=SV(b9,VN(j5),j5);VT z20=SV(b9,VN(NG),NG);VT NE=SV(b9,k9,k8),QV=VN(NE);VT R0=SV(b9,k1,k0),R1=SV(b9,k3,k2);VT LU=SV(b9,kb,ka);VT s0=SV(b9,k5,k4),s1=SV(b9,k7,k6);VT n0=VN(s0),n1=VN(s1);VT yD=SV(b9,kd,kc),u01=SV(b9,kf,ke);VT P21=SV(b9,Ou,F0),kz=SV(b9,kh,kg);VT ki=SV(b9,q5,q4),kj=SV(b9,q7,q6);VT j0=VA(P21,u14),c21=VX(kz,j0),yM=VX(ki,j0),C6=VN(yM);VT Ox=VX(kj,j0),yE=VX(EO,Ox);VT X0=VX(u01,Ox),cX=SV(pb,VN(X0),X0);VT kq=VX(ua,cX),kr=VN(kq);VT RM=VX(Bm,c21),Ch=VX(Bm,VA(yD,RM)),Dh=VX(Ch,RM);VT Cl=VX(Ch,VN(yD)),Dl=VX(Dh,yD);VT qP,yP,uM,yK,uL,yf,uI,ya,X2,X3,Y2,Y3,X4,X5,Y4,Y5;VT wW,H8,wP,Js,Ji,OL,JV,Nr;VT Sh,Sl,Th,Tl,tR,um,uh,tU,sD,sE,sA,sG;if(!pb){qP=C5;yP=C5;uM=Ua;yK=Ua;uL=P_;yf=P_;uI=R3;ya=R3;X2=VX(kl,VA(Yl,R0));VT dX=VA(Yl,LU);X3=VX(X2,dX);X4=VX(km,VA(ZB,X2));X5=VX(X4,VA(ZB,dX));Y2=X2;Y3=X3;Y4=X4;Y5=X5;VT UX=VX(yE,c7p);wW=VX(u30,UX);H8=VN(wW);wP=VX(wW,Rc);Js=VN(wP);Ji=wW;OL=H8;JV=wP;Nr=Js;VT Eh=VX(ks,VA(yE,kn)),El=VX(Eh,kn);VT Aw=VX(ua,wP);VT Fh=VX(kq,VA(Aw,X4)),Fl=VX(kq,VA(VN(Aw),X5));VT Gh=VX(kr,VA(Aw,X5)),Gl=VX(kr,VA(VN(Aw),X4));VT S0=VX(Z9,X2),S1=VX(S0,dX);tR=VX(s0,Ch);sD=VA(VX(Ch,C5),n0);VT aA=VX(VX(S0,sD),VA(Gn,tR));um=VX(s1,Cl);sE=VA(VX(Cl,C5),n1);VT aB=VX(VX(VX(S1,yz),sE),VA(Ht,um));uh=VX(s1,Dh);sA=VA(VX(Dh,C5),n1);VT aC=VX(VX(S1,sA),VA(Gn,uh));tU=VX(s0,Dl);sG=VA(VX(Dl,C5),n0);VT aD=VX(VX(VX(S0,yz),sG),VA(Ht,tU));Sh=VN(VO(VO(Eh,Fh),aA));Sl=VN(VO(VO(El,Fl),aB));Th=VN(VO(VO(Eh,Gh),aC));Tl=VN(VO(VO(El,Gl),aD));}else{VT V6=VX(wK,cX),Oy=VX(EG,VA(wK,VX(EG,cX)));VT WN=VX(p16,Oy),OV=VX(yw,VA(p16,VX(yw,Oy)));qP=VX(j6,V6);yP=VN(qP);uM=VX(j7,WN);yK=VX(uM,wK);uL=VX(qP,kw);yf=VN(uL);uI=VX(uM,kx);ya=VX(uI,wK);VT OW=VX(ul,uL),Gj=VX(uc,uI),Ny=VX(Gj,wK);X2=VX(kl,VA(OW,R0));VT dX=VA(OW,LU);X3=VX(X2,dX);Y2=VX(X2,R0);VT dY=VX(LU,dX);Y3=VX(Y2,dY);X4=VX(km,VA(Gj,X2));X5=VX(X4,VA(Gj,dX));Y4=VX(km,VA(Ny,Y2));Y5=VX(Y4,VA(Ny,dY));VT UX=VX(yE,OV);wW=VX(u30,UX);H8=VN(wW);wP=VX(wW,Rc);Js=VN(wP);Ji=VX(wW,Bi);OL=VN(Ji);JV=VX(wP,Bi);Nr=VN(JV);VT ko=VX(EO,OV),kp=VX(ko,Bi);VT Eh=VX(ks,VA(yE,ko)),El=VX(Eh,ko);VT Ej=VX(ks,VA(yE,kp)),PG=VX(Ej,kp);VT Aw=VX(ua,wP),P3y=VX(Aw,Bi);VT Fh=VX(kq,VA(Aw,X4)),Fl=VX(kq,VA(VN(Aw),X5));VT Gh=VX(kr,VA(P3y,Y5)),Gl=VX(kr,VA(VN(P3y),Y4));VT S2=VX(Z9,X2),PD=VX(S2,dX),Fs=VX(S2,R0),S3=VX(Fs,dY);tR=VX(s0,Ch);sD=VA(VX(Ch,qP),n0);VT aA=VX(VX(S2,sD),VA(Gn,tR));um=VX(s1,Cl);sE=VA(VX(Cl,qP),n1);VT aB=VX(VX(VX(PD,yz),sE),VA(Ht,um));uh=VX(s1,Dh);sA=VA(VN(VX(Dh,qP)),n1);VT aC=VX(VX(S3,sA),VA(Gn,uh));tU=VX(s0,Dl);sG=VA(VN(VX(Dl,qP)),n0);VT aD=VX(VX(VX(Fs,yz),sG),VA(Ht,tU));Sh=VN(VO(VO(Eh,Fh),aA));Sl=VN(VO(VO(El,Fl),aB));Th=VN(VO(VO(Ej,Gh),aC));Tl=VN(VO(VO(PG,Gl),aD));}R4(V,SI,RH,RL)b9=not1(b9);jk>>=1;}pb=not1(pb);jj>>=1;}}while(0)
#define _DS2Y(N,KM,E0,E1,E2,E3,E4,E5,E6,E7) _AI void h932_s2y_s##N(u8 hm,u32 Rs,u8 qu,u1 u14b,u1 b9,u1 b10){u8 kr=KM;u1 k0=0,k1=0,k2=0;while((u1)(kr&1)){if((u1)(hm&1)){u16 a2=rI(E0,E1,E2,E3,E4,E5,E6,0u,E7,b9,b10);if(qE(a2,Rs,qu,u14b)){uP=1u;return;}if(og){return;}}hm>>=1;k2=x1(k2,a1(k1,k0));k1=x1(k1,k0);k0=not1(k0);kr>>=1;}}
#define _DS2Y1(N,E0,E1,E2,E3,E4,E5,E6,E7) _AI void h932_s2y_s##N(u8 hm,u32 Rs,u8 qu,u1 u14b,u1 b9,u1 b10){if((u1)(hm&1)){u16 a2=rI(E0,E1,E2,E3,E4,E5,E6,0u,E7,b9,b10);if(qE(a2,Rs,qu,u14b)){uP=1u;return;}}}
_DS2Y(0_b0,0xffu,not1(k2),0u,not1(k2),k2,k0,k1,1u,0u)
_DS2Y(0_b1,0xffu,1u,0u,k2,not1(k2),k0,k1,1u,k2)
_DS2Y(0_b2,0xffu,k2,0u,0u,1u,k0,k1,1u,1u)
_DS2Y(2_b0,0xffu,not1(k2),0u,not1(k2),k2,k0,k1,1u,1u)
_DS2Y(2_b1,0x0fu,1u,0u,0u,1u,k0,k1,1u,1u)
_AI void h932_s2y_s4_b0(u8 hm,u32 Rs,u8 qu,u1 u14b,u1 b9,u1 b10){u8 kr=0xffu,vT=0;u1 k0=0,k1=0,k2=0;while((u1)(kr&1)){if((u1)(hm&1)){u16 a2=rI((u1)((0xf3u>>vT)&1),0,(u1)((0xc3u>>vT)&1),(u1)((0x3cu>>vT)&1),0,1,k0,0,(u1)((0xc0u>>vT)&1),b9,b10);if(qE(a2,Rs,qu,u14b)){uP=1;return;}if(og){return;}}hm>>=1;k2=x1(k2,a1(k1,k0));k1=x1(k1,k0);k0=not1(k0);vT=add8(vT,1);kr>>=1;}}
_DS2Y(4_b1,0x0fu,k1,0u,0u,1u,0u,1u,k0,1u)
_AI void h932_s2y_s6_b0(u8 hm,u32 Rs,u8 qu,u1 u14b,u1 b9,u1 b10){u8 kr=0x3fu,vT=0;u1 k0=0,k1=0,k2=0;while((u1)(kr&1)){if((u1)(hm&1)){u16 a2=rI(not1(k1),0,(u1)((0x03u>>vT)&1),(u1)((0x3cu>>vT)&1),0,1,k0,0,1,b9,b10);if(qE(a2,Rs,qu,u14b)){uP=1;return;}if(og){return;}}hm>>=1;k2=x1(k2,a1(k1,k0));k1=x1(k1,k0);k0=not1(k0);vT=add8(vT,1);kr>>=1;}}
_DS2Y(8_b0,0xffu,1u,1u,0u,1u,k0,k1,1u,k2)
_DS2Y(10_b0,0x0fu,1u,1u,0u,1u,k0,k1,1u,1u)
_DS2Y(12_b0,0x0fu,1u,1u,0u,1u,0u,1u,k0,k1)
_DS2Y(14_b0,0x03u,1u,1u,0u,1u,0u,1u,k0,1u)
_DS2Y(16_b0,0xffu,k2,0u,0u,1u,k0,k1,1u,0u)
_DS2Y(16_b1,0xffu,k2,0u,0u,1u,k0,k1,1u,1u)
_DS2Y(18_b0,0xffu,k2,0u,0u,1u,k0,k1,1u,1u)
_DS2Y(20_b0,0xffu,k1,0u,0u,1u,0u,1u,k0,k2)
_DS2Y(22_b0,0x0fu,k1,0u,0u,1u,0u,1u,k0,1u)
#define _FB_CALL(N,ID,BI,B,M,R,rb,u14b,b9,q10){u1 AJ=0,AX=0,CS=0,Cj=0,FC=0,Ez=0,Kf=0,J0=0;u8 _s=(M),_r=B(Pd),_c=B(ac5);_F##N(_s,_r,_c,rb,u14b,B(qB),B(u2),B(u3),B(u4),B(u5),B(u6),B(u7),B(AD),B(u11),B(u12),B(u13),B(u15),B(qF),B(u18),B(u19),B(u20),B(u22),B(u23),B(u24),B(z7),B(z19),B(z20),B(z21),B(ul),B(uc),B(ua),B(Kk),B(HL))if(_AY##N){h932_s2y_s##ID##_b##BI(oj(AJ,AX,CS,Cj,FC,Ez,Kf,J0),R,sd,u14b,b9,q10);}}
#define _F_ARG(T) T sv,T Pd,T ac5,u32 R,pq rb,u8 sd,u1 u14b,u1 b9,u1 q10,T qB,T u2,T u3,T u4,T u5,T u6,T u7,T AD,T u11,T u12,T u13,T u15,T qF,T u18,T u19,T u20,T u22,T u23,T u24,T z7,T z19,T z20,T z21,T ul,T uc,T ua,T Kk,T HL
#define _DF(ID,T,aek) _AI u1 h932_fin_s##ID(_F_ARG(T)){aek return uP;}
_DF(0,u24_t,_FB_CALL(8,0,0,KD,KD(sv),R,rb,u14b,b9,q10)_FB_CALL(8,0,1,HR,HR(sv),R,rb,u14b,b9,q10)_FB_CALL(8,0,2,Ky,Ky(sv),R,rb,u14b,b9,q10))
_DF(2,u12_t,_FB_CALL(8,2,0,ze,ze(sv),R,rb,u14b,b9,q10)_FB_CALL(4,2,1,yX,a8(yX(sv),0x0fu),R,rb,u14b,b9,q10))
_DF(4,u12_t,_FB_CALL(8,4,0,ze,ze(sv),R,rb,u14b,b9,q10)_FB_CALL(4,4,1,yX,a8(yX(sv),0x0fu),R,rb,u14b,b9,q10))
_DF(6,u6_t,_FB_CALL(6,6,0,N0,a8(N0(sv),0x3fu),R,rb,u14b,b9,q10))
_DF(8,u8_t,_FB_CALL(8,8,0,wE,wE(sv),R,rb,u14b,b9,q10))
_DF(10,u4_t,_FB_CALL(4,10,0,wF,a8(wF(sv),0x0fu),R,rb,u14b,b9,q10))
_DF(12,u4_t,_FB_CALL(4,12,0,wF,a8(wF(sv),0x0fu),R,rb,u14b,b9,q10))
_DF(14,u2_t,_FB_CALL(2,14,0,Ne,a8(Ne(sv),0x03u),R,rb,u14b,b9,q10))
_DF(16,u16_t,_FB_CALL(8,16,0,HN,HN(sv),R,rb,u14b,b9,q10)_FB_CALL(8,16,1,HX,HX(sv),R,rb,u14b,b9,q10))
_DF(18,u8_t,_FB_CALL(8,18,0,wE,wE(sv),R,rb,u14b,b9,q10))
_DF(20,u8_t,_FB_CALL(8,20,0,wE,wE(sv),R,rb,u14b,b9,q10))
_DF(22,u4_t,_FB_CALL(4,22,0,wF,a8(wF(sv),0x0fu),R,rb,u14b,b9,q10))
#define _DP24(v) sX(v,v)
#define _DP16(v) tE(v,v)
#define _DP12(v) tH(v,v)
#define _DP8(v) sz(v,v)
#define _DP4(v) uK(v,v)
#define _AU(T,D,A,I) ci=T##_b((u1)((cw2>>I##u)&1));p=T##_x(A,ci);D=T##_x(p,cy);cy=T##_x(ci,T##_a(p,T##_x(ci,cy)));
#define _AZ(T,D,U,I) ci=T##_b((u1)((R_h>>I##u)&1));p=T##_x(U,ci);D=T##_x(p,cz);cz=T##_x(ci,T##_a(p,T##_x(ci,cz)));
#define _K0(I) u1 q##I=(u1)((x>>I##u)&1),b##I=x1(q##I,cy);cy=a1(q##I,cy);
#define _K1(I) u1 q##I=(u1)((x>>I##u)&1),b##I=not1(x1(q##I,cy));cy=o1(q##I,cy);
#define _KTAIL _K1(5)_K1(6)_K0(7)_K1(8)_K0(9)_K1(10)_K0(11)_K1(12)_K0(13)_K1(14)_K1(15)_K1(16)_K1(17)_K1(18)_K1(19)_K1(20)_K0(21)_K0(22)_K1(23)_K1(24)_K1(25)_K1(26)_K0(27)_K0(28)_K0(29)_K1(30)u1 b31=not1(x1((u1)((x>>31)&1),cy));
_AI u32 yp(u32 x){u1 xt=(u1)(x&1),b0=not1(xt),cy=xt;_K0(1)_K0(2)_K0(3)_K1(4)_KTAIL _KP}
_AI u32 x3(u32 x){u1 xt=(u1)(x&1),b0=not1(xt),cy=xt;_K1(1)_K0(2)_K0(3)_K1(4)_KTAIL _KP}
_AI u32 yh(u32 x){u1 xt=(u1)(x&1),b0=not1(xt),cy=xt;_K1(1)_K1(2)_K1(3)_K0(4)_KTAIL _KP}
_AI u32 vq(u32 x){u1 b0=(u1)(x&1),b1=(u1)((x>>1)&1),b2=(u1)((x>>2)&1),b3=(u1)((x>>3)&1),b4=(u1)((x>>4)&1);u1 xt=(u1)((x>>5)&1),b5=not1(xt),cy=xt;_K0(6)_K0(7)_K0(8)_K0(9)_K0(10)_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)_K0(21)_K0(22)_K0(23)_K0(24)_K0(25)_K0(26)_K0(27)_K0(28)_K0(29)_K0(30)u1 b31=x1((u1)((x>>31)&1),cy);_KP}
_AI u32 qt(u32 x){u1 b0=(u1)(x&1),b1=(u1)((x>>1)&1),b2=(u1)((x>>2)&1),b3=(u1)((x>>3)&1),b4=(u1)((x>>4)&1),b5=(u1)((x>>5)&1),b6=(u1)((x>>6)&1),b7=(u1)((x>>7)&1);u1 xt=(u1)((x>>8)&1),b8=not1(xt),cy=xt;_K1(9)_K0(10)_K0(11)_K0(12)_K0(13)_K0(14)_K0(15)_K0(16)_K0(17)_K0(18)_K0(19)_K0(20)_K0(21)_K0(22)_K0(23)_K0(24)_K0(25)_K0(26)_K0(27)_K0(28)_K0(29)_K0(30)u1 b31=x1((u1)((x>>31)&1),cy);_KP}
#define oS ut
#define _UX(U,C,S,P) u1 U=x1(S,P),C=a1(S,P);
#define _UN(U,C,S,P) u1 U=not1(x1(S,P)),C=o1(S,P);
#define _U8(L,M,H,N,S,C) u1 L=x1(S,C),M=a1(S,C),N=o1(S,C);
#define _ZF(P,Z,W,U,S,C) u1 P=x1(U,S),Z=x1(P,C),W=x1(S,a1(P,x1(S,C)));
#define _SC_SR u1 sc0=(u1)(cw2&1),xh=(u1)((cw2>>1)&1),vj=(u1)((cw2>>2)&1),vd=(u1)((cw2>>3)&1),qW=(u1)((cw2>>4)&1),pI=(u1)((cw2>>5)&1),pd=(u1)((cw2>>6)&1),pe=(u1)((cw2>>7)&1),pn=(u1)((cw2>>8)&1);u1 qJ=(u1)((R_h>>0)&1),xj=(u1)((R_h>>1)&1),uT=(u1)((R_h>>2)&1),uZ=(u1)((R_h>>3)&1),qX=(u1)((R_h>>4)&1),pG=(u1)((R_h>>5)&1),pj=(u1)((R_h>>6)&1),pg=(u1)((R_h>>7)&1);
ow u1 h932_s2_grp_f(void){u32 cw2=sH,BB=tO;u32 sT=yp(BB),v_=vq(sT),BO=qt(sT),DO=qt(v_);{u32 R_h=sT,vD=oS(R_h);_SC_SR u1 v1=sc0,k2=0u;u1 v3=not1(sc0),k4=sc0;_UX(v5,k6,xh,k2)_UX(v7,k8,xh,k4)_UX(v9,va,vj,k6)_UX(pQ,tL,vj,k8)_UN(p7,vf,vj,k8)_UX(qd,tX,vd,vf)_UN(qn,k18,vd,va)_UN(qG,vm,vd,tL)_UX(qY,k22,qW,tX)_UX(qw,tv,qW,k18)_UX(rY,wY,qW,vm)_UN(rU,vN,qW,tX)_UN(rX,vA,qW,k18)_UN(tP,x5,qW,vm)_UX(vS,Eo,pI,k22)_UX(wd,B7,pI,tv)_UX(AE,JI,pI,wY)_UX(wj,BL,pI,vN)_UX(vu,C2,pI,vA)_UX(Ap,In,pI,x5)_UN(vQ,BD,pI,k22)_UN(AA,JE,pI,tv)_UN(KT,U1,pI,wY)_UN(vz,BX,pI,vN)_UN(Ja,QM,pI,vA)_UN(JW,UZ,pI,x5)_UN(Ba,Ir,pd,Eo)_UN(YE,k60,pd,B7)_UN(v61,k62,pd,JI)_UN(At,Kq,pd,BL)_UN(v65,k66,pd,C2)_UN(XB,k68,pd,In)_UN(AY,Jn,pd,BD)_UN(v71,k72,pd,JE)_UN(Y1,k74,pd,U1)_UN(AK,KE,pd,BX)_UN(YU,k78,pd,QM)_UN(Yz,k80,pd,UZ)_UX(I2,TJ,pe,Ir)_U8(Si,Vz,h85,Qg,pn,TJ)_UX(JD,Sn,pe,k60)_U8(Uv,Rk,h91,Uk,pn,Sn)_UX(JM,Rp,pe,k62)_U8(SX,TF,h97,Qm,pn,Rp)_UX(Ku,Mb,pe,Kq)_U8(Lt,Mr,aei,Lx,pn,Mb)_UX(Ty,abU,pe,k66)_U8(aeS,adl,akC,aeh,pn,abU)_UX(QL,ab_,pe,k68)_U8(adm,ac9,akH,abS,pn,ab_)_UX(Uh,acr,pe,Jn)_U8(acp,aeO,akJ,aeQ,pn,acr)_UX(Vq,adJ,pe,k72)_U8(abJ,abB,akF,adp,pn,adJ)_UX(Q3,aeI,pe,k74)_U8(aev,abZ,akB,acb,pn,aeI)_UX(Q8,aeN,pe,KE)_U8(ac1,acK,ak5,acj,pn,aeN)_UX(TC,ab8,pe,k78)_U8(aec,abj,akU,adB,pn,ab8)_UX(TX,aep,pe,k80)_U8(adP,aeu,alh,ado,pn,aep)u1 GG=x1(v1,qJ),abR=a1(v1,qJ);u1 vF=x1(v3,qJ),abu=a1(v3,qJ);_ZF(P8,vB,BR,v5,xj,abR)_ZF(P5,rS,zO,v7,xj,abu)_ZF(abq,Af,L3,v9,uT,BR)_ZF(adW,zY,L8,pQ,uT,zO)_ZF(aeP,Ad,Lf,p7,uT,zO)_ZF(acl,zW,GL,qd,uZ,Lf)_ZF(abI,zP,Gz,qn,uZ,L3)_ZF(abV,Ag,GS,qG,uZ,L8)_ZF(aeL,Hq,Hs,qY,qX,GL)_ZF(adI,Hw,Ho,qw,qX,Gz)_ZF(acw,FS,Gr,rY,qX,GS)_ZF(ac6,Hr,F3,rU,qX,GL)_ZF(acT,FZ,G3,rX,qX,Gz)_ZF(aew,Hp,F1,tP,qX,GS)_ZF(acN,LV,Lm,vS,pG,Hs)_ZF(acF,ME,LH,wd,pG,Ho)_ZF(adr,LJ,LW,AE,pG,Gr)_ZF(ae2,LQ,Lz,wj,pG,F3)_ZF(akZ,ada,ae5,vu,pG,G3)_ZF(ak3,abn,acE,Ap,pG,F1)_ZF(alb,acm,adM,vQ,pG,Hs)_ZF(akE,acd,acC,AA,pG,Ho)_ZF(ak8,ack,adN,KT,pG,Gr)_ZF(ale,aeb,abD,vz,pG,F3)_ZF(ak_,aeX,acP,Ja,pG,G3)_ZF(ak4,aeY,ad8,JW,pG,F1)_ZF(akY,aeB,acY,Ba,pj,Lm)_ZF(alj,ade,aci,YE,pj,LH)_ZF(akQ,ac8,abs,v61,pj,LW)_ZF(akK,abv,ae3,At,pj,Lz)_ZF(ald,adO,adz,v65,pj,ae5)_ZF(akD,acs,acz,XB,pj,acE)_ZF(akW,aex,adh,AY,pj,adM)_ZF(akX,adS,aem,v71,pj,acC)_ZF(akG,abK,adg,Y1,pj,adN)_ZF(akS,aeU,acQ,AK,pj,abD)_ZF(ak7,adu,ad0,YU,pj,acP)_ZF(akI,aeH,ac2,Yz,pj,ad8)_ZF(ak0,adV,acu,I2,pg,acY)_ZF(ala,acn,adT,JD,pg,aci)_ZF(alc,aeK,abc,JM,pg,abs)_ZF(akV,abM,aeT,Ku,pg,ae3)_ZF(ak9,adU,adG,Ty,pg,adz)_ZF(akL,abd,abr,QL,pg,acz)_ZF(akO,acL,ae0,Uh,pg,adh)_ZF(akN,aeG,acW,Vq,pg,aem)_ZF(akM,aeV,acH,Q3,pg,adg)_ZF(ak1,abE,act,Q8,pg,acQ)_ZF(alg,adE,aet,TC,pg,ad0)_ZF(ak2,aeJ,ad_,TX,pg,ac2)u12_t p_u0={oj(v3,v3,v3,v3,v1,v1,v1,v1),v3,v3,v3,v3},p_u1={oj(v7,v7,v7,v7,v5,v5,v5,v5),v7,v7,v7,v7},p_u2={oj(p7,p7,p7,p7,v9,v9,v9,v9),pQ,pQ,pQ,pQ},p_u3={oj(qd,qd,qd,qd,qn,qn,qn,qn),qG,qG,qG,qG},p_u4={oj(qY,rU,qY,rU,qw,rX,qw,rX),rY,tP,rY,tP},qp={oj(vS,wj,vQ,vz,wd,vu,AA,Ja),AE,Ap,KT,JW},p_u6={oj(Ba,At,AY,AK,YE,v65,v71,YU),v61,XB,Y1,Yz},p_u7={oj(I2,Ku,Uh,Q8,JD,Ty,Vq,TC),JM,QL,Q3,TX},pT={oj(Si,Lt,acp,ac1,Uv,aeS,abJ,aec),SX,adm,aev,adP},pD={oj(Vz,Mr,aeO,acK,Rk,adl,abB,abj),TF,ac9,abZ,aeu},oU={oj(Qg,Lx,aeQ,acj,Uk,aeh,adp,adB),Qm,abS,acb,ado},p_z0={oj(vF,vF,vF,vF,GG,GG,GG,GG),vF,vF,vF,vF},p_z1={oj(rS,rS,rS,rS,vB,vB,vB,vB),rS,rS,rS,rS},sU={oj(Ad,Ad,Ad,Ad,Af,Af,Af,Af),zY,zY,zY,zY},p_z3={oj(zW,zW,zW,zW,zP,zP,zP,zP),Ag,Ag,Ag,Ag},p_z4={oj(Hq,Hr,Hq,Hr,Hw,FZ,Hw,FZ),FS,Hp,FS,Hp},p_z5={oj(LV,LQ,acm,aeb,ME,ada,acd,aeX),LJ,abn,ack,aeY},sV={oj(aeB,abv,aex,aeU,ade,adO,adS,adu),ac8,acs,abK,aeH},p_z7={oj(adV,abM,acL,abE,acn,adU,aeG,adE),aeK,abd,aeV,aeJ},cz={oj(acu,aeT,ae0,act,adT,adG,acW,aet),abc,abr,acH,ad_};{u12_t p_u8l=pT,p_cz=cz;u24_t u0=_DP24(p_u0),qB=_DP24(p_u1),u2=_DP24(p_u2),u3=_DP24(p_u3),u4=_DP24(p_u4),u5=_DP24(qp),u6=_DP24(p_u6),u7=_DP24(p_u7),z2=_DP24(sU),z6=_DP24(sV),Ay=sX(pD,oU);_D21P(u12,p_)oE(0,u24,u12,_DP24,GP,FW,HB,0,3,cw2,R_h,vD,_FIN_R);if(og){return 0u;}{u32 R_h7=BO,sR=oS(R_h7);u12_t qB=p_u1,u2=p_u2,u3=p_u3,u4=p_u4,u5=qp,u6=p_u6,u7=p_u7,z7=p_z7;(void)oU;oE(1,u12,u12,yV,yV,yV,yV,2,1,cw2,R_h7,sR,_FIN_R);}}}if(og){return 0u;}{u32 R_h=v_,vD=oS(R_h);_SC_SR u1 v1=sc0,k2=0u;u1 v3=not1(sc0),k4=sc0;_UX(v5,k6,xh,k2)_UX(v7,k8,xh,k4)_UX(v9,va,vj,k6)_UX(pQ,tL,vj,k8)_UN(p7,vf,vj,k8)_UX(qd,tX,vd,vf)_UN(qn,k18,vd,va)_UN(qG,vm,vd,tL)_UX(qY,k22,qW,tX)_UX(qw,tv,qW,k18)_UX(rY,wY,qW,vm)_UN(rU,vN,pI,k22)_UN(rX,vA,pI,tv)_UN(tP,x5,pI,wY)_UX(vS,Eo,pd,vN)_UX(wd,B7,pd,vA)_UX(AE,JI,pd,x5)_UN(wj,BL,pd,vN)_UN(vu,C2,pd,vA)_UN(Ap,In,pd,x5)_UX(vQ,BD,pe,Eo)_U8(SA,TV,h49,Vv,pn,BD)_UX(vz,BX,pe,B7)_U8(R6,Rj,h55,RB,pn,BX)_UX(Ba,Ir,pe,JI)_U8(Vn,Us,h61,Tw,pn,Ir)_UX(At,Kq,pe,BL)_U8(P3,RZ,h67,RQ,pn,Kq)_UX(AY,Jn,pe,C2)_U8(QE,SG,h73,Uw,pn,Jn)_UX(AK,KE,pe,In)_U8(UE,Vm,h79,P1,pn,KE)u1 XM=x1(v1,qJ),w82=a1(v1,qJ);u1 NY=x1(v3,qJ),w84=a1(v3,qJ);_ZF(q87,BC,EU,v5,xj,w82)_ZF(Y9,yr,DU,v7,xj,w84)_ZF(Zs,FO,Io,v9,uT,EU)_ZF(X_,Fm,KG,pQ,uT,DU)_ZF(ZM,EC,If,p7,uT,DU)_ZF(TM,zH,DQ,qd,uZ,If)_ZF(UL,zF,DH,qn,uZ,Io)_ZF(adb,G6,Lk,qG,uZ,KG)_ZF(UI,uu,Di,qY,qX,DQ)_ZF(UH,uO,Cb,qw,qX,DH)_ZF(aer,xD,Lg,rY,qX,Lk)_ZF(abC,xR,Gc,rU,pG,Di)_ZF(aeW,xz,Cx,rX,pG,Cb)_ZF(acS,xP,Ct,tP,pG,Lg)_ZF(ac4,FX,HF,vS,pj,Gc)_ZF(abF,GN,GY,wd,pj,Cx)_ZF(aed,Gt,G0,AE,pj,Ct)_ZF(abO,Gq,Hu,wj,pj,Gc)_ZF(aey,K6,MK,vu,pj,Cx)_ZF(abQ,LD,Mx,Ap,pj,Ct)_ZF(adq,Ld,Lw,vQ,pg,HF)_ZF(abo,M3,K9,vz,pg,GY)_ZF(adA,Mi,Ll,Ba,pg,G0)_ZF(abz,Lq,LY,At,pg,Hu)_ZF(P8,vB,BR,AY,pg,MK)_ZF(P5,rS,zO,AK,pg,Mx)u6_t p_u0={v3,v3,v1,v1,v3,v3},p_u1={v7,v7,v5,v5,v7,v7},p_u2={p7,p7,v9,v9,pQ,pQ},p_u3={qd,qd,qn,qn,qG,qG},p_u4={qY,qY,qw,qw,rY,rY},qp={rU,rU,rX,rX,tP,tP},p_u6={vS,wj,wd,vu,AE,Ap},p_u7={vQ,At,vz,AY,Ba,AK},pT={SA,P3,R6,QE,Vn,UE},pD={TV,RZ,Rj,SG,Us,Vm},oU={Vv,RQ,RB,Uw,Tw,P1},p_z0={NY,NY,XM,XM,NY,NY},p_z1={yr,yr,BC,BC,yr,yr},sU={EC,EC,FO,FO,Fm,Fm},p_z3={zH,zH,zF,zF,G6,G6},p_z4={uu,uu,uO,uO,xD,xD},p_z5={xR,xR,xz,xz,xP,xP},sV={FX,Gq,GN,K6,Gt,LD},p_z7={Ld,Lq,M3,vB,Mi,rS},cz={Lw,LY,K9,BR,Ll,zO};{u6_t p_u8l=pT,p_cz=cz;u12_t u0=_DP12(p_u0),qB=_DP12(p_u1),u2=_DP12(p_u2),u3=_DP12(p_u3),u4=_DP12(p_u4),u5=_DP12(qp),u6=_DP12(p_u6),u7=_DP12(p_u7),z2=_DP12(sU),z6=_DP12(sV),Ay=tH(pD,oU);_D21P(u6,p_)oE(0,u12,u6,_DP12,K0,I4,KI,4,3,cw2,R_h,vD,_FIN_R);if(og){return 0u;}{u32 R_h7=DO,sR=oS(R_h7);u6_t qB=p_u1,u2=p_u2,u3=p_u3,u4=p_u4,u5=qp,u6=p_u6,u7=p_u7,z7=p_z7;(void)oU;oE(1,u6,u6,Bq,Bq,Bq,Bq,6,1,cw2,R_h7,sR,_FIN_R);}}}return 0u;}
ow u1 h932_s2_grp_d(void){u32 cw2=sH,BB=tO;u32 sT=x3(BB),v_=vq(sT),BO=qt(sT),DO=qt(v_);{u32 R_h=sT,vD=oS(R_h);_SC_SR u1 v1=not1(sc0),k2=sc0;_UN(v3,k4,xh,k2)_UX(v5,k6,vj,k4)_UN(v7,k8,vd,k6)_UX(v9,va,qW,k8)_UN(pQ,tL,qW,k8)_UX(p7,vf,pI,va)_UX(qd,tX,pI,tL)_UN(qn,k18,pI,va)_UN(qG,vm,pI,tL)_UN(qY,k22,pd,vf)_UN(qw,tv,pd,tX)_UN(rY,wY,pd,k18)_UN(rU,vN,pd,vm)_UX(rX,vA,pe,k22)_U8(l31,m32,h33,n34,pn,vA)_UX(wd,B7,pe,tv)_U8(l37,m38,h39,n40,pn,B7)_UX(vu,C2,pe,wY)_U8(l43,m44,h45,n46,pn,C2)_UX(AA,JE,pe,vN)_U8(l49,m50,h51,n52,pn,JE)u1 N9=x1(v1,qJ),w54=a1(v1,qJ);_ZF(q57,Ft,QZ,v3,xj,w54)_ZF(q60,ND,w59,v5,uT,QZ)_ZF(q63,CJ,Ob,v7,uZ,w59)_ZF(q66,Ia,Nw,v9,qX,Ob)_ZF(q69,J6,N4,pQ,qX,Ob)_ZF(q72,NN,P7,p7,pG,Nw)_ZF(q75,Nx,Rt,qd,pG,N4)_ZF(q78,OU,Ub,qn,pG,Nw)_ZF(q81,Ni,T7,qG,pG,N4)_ZF(q84,OM,T5,qY,pj,P7)_ZF(q87,BC,EU,qw,pj,Rt)_ZF(Y9,yr,DU,rY,pj,Ub)_ZF(Zs,FO,Io,rU,pj,T7)_ZF(X_,Fm,KG,rX,pg,T5)_ZF(ZM,EC,If,wd,pg,EU)_ZF(TM,zH,DQ,vu,pg,DU)_ZF(UL,zF,DH,AA,pg,Io)u4_t p_u0={v1,v1,v1,v1},p_u1={v3,v3,v3,v3},p_u2={v5,v5,v5,v5},p_u3={v7,v7,v7,v7},p_u4={v9,pQ,v9,pQ},qp={p7,qd,qn,qG},p_u6={qY,qw,rY,rU},p_u7={rX,wd,vu,AA},pT={l31,l37,l43,l49},pD={m32,m38,m44,m50},oU={n34,n40,n46,n52},p_z0={N9,N9,N9,N9},p_z1={Ft,Ft,Ft,Ft},sU={ND,ND,ND,ND},p_z3={CJ,CJ,CJ,CJ},p_z4={Ia,J6,Ia,J6},p_z5={NN,Nx,OU,Ni},sV={OM,BC,yr,FO},p_z7={Fm,EC,zH,zF},cz={KG,If,DQ,DH};{u4_t p_u8l=pT,p_cz=cz;u8_t u0=_DP8(p_u0),qB=_DP8(p_u1),u2=_DP8(p_u2),u3=_DP8(p_u3),u4=_DP8(p_u4),u5=_DP8(qp),u6=_DP8(p_u6),u7=_DP8(p_u7),z2=_DP8(sU),z6=_DP8(sV),Ay=sz(pD,oU);_D21P(u4,p_)oE(0,u8,u4,_DP8,CQ,BJ,CF,8,3,cw2,R_h,vD,_FIN_R);if(og){return 0u;}{u32 R_h7=BO,sR=oS(R_h7);u4_t qB=p_u1,u2=p_u2,u3=p_u3,u4=p_u4,u5=qp,u6=p_u6,u7=p_u7,z7=p_z7;(void)oU;oE(1,u4,u4,tu,tu,tu,tu,10,1,cw2,R_h7,sR,_FIN_R);}}}if(og){return 0u;}{u32 R_h=v_,vD=oS(R_h);_SC_SR u1 v1=not1(sc0),k2=sc0;_UN(v3,k4,xh,k2)_UX(v5,k6,vj,k4)_UN(v7,k8,vd,k6)_UX(v9,va,qW,k8)_UN(pQ,tL,pI,va)_UX(p7,vf,pd,tL)_UN(qd,tX,pd,tL)_UX(qn,k18,pe,vf)_U8(l19,m20,h21,n22,pn,k18)_UX(qw,tv,pe,tX)_U8(l25,m26,h27,n28,pn,tv)u1 XL=x1(v1,qJ),HP=a1(v1,qJ);_ZF(q33,z31,Nj,v3,xj,HP)_ZF(q36,ZF,Of,v5,uT,Nj)_ZF(q39,ZY,QX,v7,uZ,Of)_ZF(q42,Z3,w41,v9,qX,QX)_ZF(q45,z43,w44,pQ,pG,w41)_ZF(q48,z46,w47,p7,pj,w44)_ZF(q51,z49,w50,qd,pj,w44)_ZF(q54,z52,w53,qn,pg,w47)_ZF(q57,Ft,QZ,qw,pg,w50)u2_t p_u0={v1,v1},p_u1={v3,v3},p_u2={v5,v5},p_u3={v7,v7},p_u4={v9,v9},qp={pQ,pQ},p_u6={p7,qd},p_u7={qn,qw},pT={l19,l25},pD={m20,m26},oU={n22,n28},p_z0={XL,XL},p_z1={z31,z31},sU={ZF,ZF},p_z3={ZY,ZY},p_z4={Z3,Z3},p_z5={z43,z43},sV={z46,z49},p_z7={z52,Ft},cz={w53,QZ};{u2_t p_u8l=pT,p_cz=cz;u4_t u0=_DP4(p_u0),qB=_DP4(p_u1),u2=_DP4(p_u2),u3=_DP4(p_u3),u4=_DP4(p_u4),u5=_DP4(qp),u6=_DP4(p_u6),u7=_DP4(p_u7),z2=_DP4(sU),z6=_DP4(sV),Ay=uK(pD,oU);_D21P(u2,p_)oE(0,u4,u2,_DP4,Mm,MZ,M6,12,3,cw2,R_h,vD,_FIN_R);if(og){return 0u;}{u32 R_h7=DO,sR=oS(R_h7);u2_t qB=p_u1,u2=p_u2,u3=p_u3,u4=p_u4,u5=qp,u6=p_u6,u7=p_u7,z7=p_z7;(void)oU;oE(1,u2,u2,Br,Br,Br,Br,14,1,cw2,R_h7,sR,_FIN_R);}}}return 0u;}
ow u1 h932_s2_grp_1(void){u32 cw2=sH,BB=tO;u32 sT=yh(BB),v_=vq(sT),BO=qt(sT),DO=qt(v_);{u32 R_h=sT,vD=oS(R_h);_SC_SR u1 v1=sc0,k2=0u;u1 v3=not1(sc0),k4=sc0;_UX(v5,k6,xh,k2)_UX(v7,k8,xh,k4)_UX(v9,va,vj,k6)_UX(pQ,tL,vj,k8)_UN(p7,vf,vd,va)_UN(qd,tX,vd,tL)_UX(qn,k18,qW,vf)_UX(qG,vm,qW,tX)_UN(qY,k22,qW,vf)_UN(qw,tv,qW,tX)_UX(rY,wY,pI,k18)_UX(rU,vN,pI,vm)_UX(rX,vA,pI,k22)_UX(tP,x5,pI,tv)_UN(vS,Eo,pI,k18)_UN(wd,B7,pI,vm)_UN(AE,JI,pI,k22)_UN(wj,BL,pI,tv)_UN(vu,C2,pd,wY)_UN(Ap,In,pd,vN)_UN(vQ,BD,pd,vA)_UN(AA,JE,pd,x5)_UN(KT,U1,pd,Eo)_UN(vz,BX,pd,B7)_UN(Ja,QM,pd,JI)_UN(JW,UZ,pd,BL)_UX(Ba,Ir,pe,C2)_U8(Vn,Us,h61,Tw,pn,Ir)_UX(At,Kq,pe,In)_U8(P3,RZ,h67,RQ,pn,Kq)_UX(AY,Jn,pe,BD)_U8(QE,SG,h73,Uw,pn,Jn)_UX(AK,KE,pe,JE)_U8(UE,Vm,h79,P1,pn,KE)_UX(I2,TJ,pe,U1)_U8(Si,Vz,h85,Qg,pn,TJ)_UX(JD,Sn,pe,BX)_U8(Uv,Rk,h91,Uk,pn,Sn)_UX(JM,Rp,pe,QM)_U8(SX,TF,h97,Qm,pn,Rp)_UX(Ku,Mb,pe,UZ)_U8(Lt,Mr,aei,Lx,pn,Mb)u1 Gw=x1(v1,qJ),adL=a1(v1,qJ);u1 GJ=x1(v3,qJ),ace=a1(v3,qJ);_ZF(UI,uu,Di,v5,xj,adL)_ZF(UH,uO,Cb,v7,xj,ace)_ZF(aer,xD,Lg,v9,uT,Di)_ZF(abC,xR,Gc,pQ,uT,Cb)_ZF(aeW,xz,Cx,p7,uZ,Lg)_ZF(acS,xP,Ct,qd,uZ,Gc)_ZF(ac4,FX,HF,qn,qX,Cx)_ZF(abF,GN,GY,qG,qX,Ct)_ZF(aed,Gt,G0,qY,qX,Cx)_ZF(abO,Gq,Hu,qw,qX,Ct)_ZF(aey,K6,MK,rY,pG,HF)_ZF(abQ,LD,Mx,rU,pG,GY)_ZF(adq,Ld,Lw,rX,pG,G0)_ZF(abo,M3,K9,tP,pG,Hu)_ZF(adA,Mi,Ll,vS,pG,HF)_ZF(abz,Lq,LY,wd,pG,GY)_ZF(P8,vB,BR,AE,pG,G0)_ZF(P5,rS,zO,wj,pG,Hu)_ZF(abq,Af,L3,vu,pj,MK)_ZF(adW,zY,L8,Ap,pj,Mx)_ZF(aeP,Ad,Lf,vQ,pj,Lw)_ZF(acl,zW,GL,AA,pj,K9)_ZF(abI,zP,Gz,KT,pj,Ll)_ZF(abV,Ag,GS,vz,pj,LY)_ZF(aeL,Hq,Hs,Ja,pj,BR)_ZF(adI,Hw,Ho,JW,pj,zO)_ZF(acw,FS,Gr,Ba,pg,L3)_ZF(ac6,Hr,F3,At,pg,L8)_ZF(acT,FZ,G3,AY,pg,Lf)_ZF(aew,Hp,F1,AK,pg,GL)_ZF(acN,LV,Lm,I2,pg,Gz)_ZF(acF,ME,LH,JD,pg,GS)_ZF(adr,LJ,LW,JM,pg,Hs)_ZF(ae2,LQ,Lz,Ku,pg,Ho)u8_t p_u0=oj(v1,v1,v1,v1,v3,v3,v3,v3),p_u1=oj(v5,v5,v5,v5,v7,v7,v7,v7),p_u2=oj(v9,v9,v9,v9,pQ,pQ,pQ,pQ),p_u3=oj(p7,p7,p7,p7,qd,qd,qd,qd),p_u4=oj(qn,qY,qn,qY,qG,qw,qG,qw),qp=oj(rY,rX,vS,AE,rU,tP,wd,wj),p_u6=oj(vu,vQ,KT,Ja,Ap,AA,vz,JW),p_u7=oj(Ba,AY,I2,JM,At,AK,JD,Ku),pT=oj(Vn,QE,Si,SX,P3,UE,Uv,Lt),pD=oj(Us,SG,Vz,TF,RZ,Vm,Rk,Mr),oU=oj(Tw,Uw,Qg,Qm,RQ,P1,Uk,Lx),p_z0=oj(Gw,Gw,Gw,Gw,GJ,GJ,GJ,GJ),p_z1=oj(uu,uu,uu,uu,uO,uO,uO,uO),sU=oj(xD,xD,xD,xD,xR,xR,xR,xR),p_z3=oj(xz,xz,xz,xz,xP,xP,xP,xP),p_z4=oj(FX,Gt,FX,Gt,GN,Gq,GN,Gq),p_z5=oj(K6,Ld,Mi,vB,LD,M3,Lq,rS),sV=oj(Af,Ad,zP,Hq,zY,zW,Ag,Hw),p_z7=oj(FS,FZ,LV,LJ,Hr,Hp,ME,LQ),cz=oj(Gr,G3,Lm,LW,F3,F1,LH,Lz);{u8_t p_u8l=pT,p_cz=cz;u16_t u0=_DP16(p_u0),qB=_DP16(p_u1),u2=_DP16(p_u2),u3=_DP16(p_u3),u4=_DP16(p_u4),u5=_DP16(qp),u6=_DP16(p_u6),u7=_DP16(p_u7),z2=_DP16(sU),z6=_DP16(sV),Ay=tE(pD,oU);_D21P(u8,p_)oE(0,u16,u8,_DP16,Kd,JH,J2,16,3,cw2,R_h,vD,_FIN_R);if(og){return 0u;}{u32 R_h7=BO,sR=oS(R_h7);u8_t qB=p_u1,u2=p_u2,u3=p_u3,u4=p_u4,u5=qp,u6=p_u6,u7=p_u7,z7=p_z7;(void)oU;oE(1,u8,u8,Be,Be,Be,Be,18,1,cw2,R_h7,sR,_FIN_R);}}}if(og){return 0u;}{u32 R_h=v_,vD=oS(R_h);_SC_SR u1 v1=sc0,k2=0u;u1 v3=not1(sc0),k4=sc0;_UX(v5,k6,xh,k2)_UX(v7,k8,xh,k4)_UX(v9,va,vj,k6)_UX(pQ,tL,vj,k8)_UN(p7,vf,vd,va)_UN(qd,tX,vd,tL)_UX(qn,k18,qW,vf)_UX(qG,vm,qW,tX)_UN(qY,k22,pI,k18)_UN(qw,tv,pI,vm)_UX(rY,wY,pd,k22)_UX(rU,vN,pd,tv)_UN(rX,vA,pd,k22)_UN(tP,x5,pd,tv)_UX(vS,Eo,pe,wY)_U8(l35,m36,h37,n38,pn,Eo)_UX(wj,BL,pe,vN)_U8(l41,m42,h43,n44,pn,BL)_UX(vQ,BD,pe,vA)_U8(SA,TV,h49,Vv,pn,BD)_UX(vz,BX,pe,x5)_U8(R6,Rj,h55,RB,pn,BX)u1 Ye=x1(v1,qJ),w58=a1(v1,qJ);u1 YO=x1(v3,qJ),w60=a1(v3,qJ);_ZF(q63,CJ,Ob,v5,xj,w58)_ZF(q66,Ia,Nw,v7,xj,w60)_ZF(q69,J6,N4,v9,uT,Ob)_ZF(q72,NN,P7,pQ,uT,Nw)_ZF(q75,Nx,Rt,p7,uZ,N4)_ZF(q78,OU,Ub,qd,uZ,P7)_ZF(q81,Ni,T7,qn,qX,Rt)_ZF(q84,OM,T5,qG,qX,Ub)_ZF(q87,BC,EU,qY,pG,T7)_ZF(Y9,yr,DU,qw,pG,T5)_ZF(Zs,FO,Io,rY,pj,EU)_ZF(X_,Fm,KG,rU,pj,DU)_ZF(ZM,EC,If,rX,pj,EU)_ZF(TM,zH,DQ,tP,pj,DU)_ZF(UL,zF,DH,vS,pg,Io)_ZF(adb,G6,Lk,wj,pg,KG)_ZF(UI,uu,Di,vQ,pg,If)_ZF(UH,uO,Cb,vz,pg,DQ)u4_t p_u0={v1,v1,v3,v3},p_u1={v5,v5,v7,v7},p_u2={v9,v9,pQ,pQ},p_u3={p7,p7,qd,qd},p_u4={qn,qn,qG,qG},qp={qY,qY,qw,qw},p_u6={rY,rX,rU,tP},p_u7={vS,vQ,wj,vz},pT={l35,SA,l41,R6},pD={m36,TV,m42,Rj},oU={n38,Vv,n44,RB},p_z0={Ye,Ye,YO,YO},p_z1={CJ,CJ,Ia,Ia},sU={J6,J6,NN,NN},p_z3={Nx,Nx,OU,OU},p_z4={Ni,Ni,OM,OM},p_z5={BC,BC,yr,yr},sV={FO,EC,Fm,zH},p_z7={zF,uu,G6,uO},cz={DH,Di,Lk,Cb};{u4_t p_u8l=pT,p_cz=cz;u8_t u0=_DP8(p_u0),qB=_DP8(p_u1),u2=_DP8(p_u2),u3=_DP8(p_u3),u4=_DP8(p_u4),u5=_DP8(qp),u6=_DP8(p_u6),u7=_DP8(p_u7),z2=_DP8(sU),z6=_DP8(sV),Ay=sz(pD,oU);_D21P(u4,p_)oE(0,u8,u4,_DP8,CQ,BJ,CF,20,3,cw2,R_h,vD,_FIN_R);if(og){return 0u;}{u32 R_h7=DO,sR=oS(R_h7);u4_t qB=p_u1,u2=p_u2,u3=p_u3,u4=p_u4,u5=qp,u6=p_u6,u7=p_u7,z7=p_z7;(void)oU;oE(1,u4,u4,tu,tu,tu,tu,22,1,cw2,R_h7,sR,_FIN_R);}}}return 0u;}
_AI u1 Iq(u32 cw2,u32 BB){(void)cw2;(void)BB;uP=0;if(h932_s2_grp_f()){return 1;}if(og){return 0;}if(h932_s2_grp_d()){return 1;}if(og){return 0;}if(h932_s2_grp_1()){return 1;}return 0;}
#undef selectu12
#undef selectu6
#undef selectu4
#undef selectu2
#undef Az
#undef YV
#undef selectu24
#undef selectu16
#undef selectu8
#undef V2
#undef u16_t
#undef u8_t
#undef VV
#undef V7
#undef V3
#undef Wq
#undef V8
#undef GB
#undef u16_x
#undef u16_a
#undef u16_o
#undef u16_n
#undef u16_b
#undef uy
#undef u8_x
#undef u8_a
#undef u8_o
#undef u8_n
#undef u8_b
#undef vw
#undef uJ
#undef uA
_AI u32 tM(u16 rP,u8 plane){u32 pw=V86_FIXED_A_10A|(((u32)(rP>>6)&7)<<4)|(((u32)rP&7)<<7)|(((u32)(rP>>3)&7)<<14);u32 Wz=(((u32)plane&1)<<31)|((((u32)plane>>1)&1)<<30);return o2(pw,Wz);}
_AI u32 xW(u8 IY){u1 rL=(u1)(IY&1);u1 d25=(u1)((IY>>1)&1);u1 d23=(u1)((IY>>2)&1);u1 d17=(u1)((IY>>3)&1);u8 m3=(u8)((IY>>4)&3);u32 f=add32(V86_F0_TWIN_0,(u32)m3<<12);f=add32(f,oP(d17,0x00020000u,0));f=add32(f,oP(d23,0x00800000u,0));f=nW(f,oP(d25,0x02000000u,0));f=nW(f,oP(rL,0x70000000u,0));return qv(f,0x7fffffffu);}
#define _KC1(PI) do{u32 Ko=oK[PI];qs=Ko;oY=0u;tO=add32(cn2_0,Ko);u_=add32(YD,Ko);uP=0u;if(h932_s2_grp_f()){return 1u;}if(og){return 0u;}if(h932_s2_grp_d()){return 1u;}if(og){return 0u;}if(h932_s2_grp_1()){return 1u;}if(og){return 0u;}}while(0)
ow u1 xr(void){u32 u=yG,zZ=yF;od(d19_hits);u16 Pz=(u16)(zZ&0x1ffu);u8 qo=(u8)((zZ>>9)&255u);u8 plane=(u8)((zZ>>17)&3u);u8 Vt=(u8)((zZ>>20)&0x3fu);{u1 IK=0u;xl(qo,IK);if(IK){return 0u;}}og=0u;u32 pw=tM(Pz,plane);u32 bv=oZ(u);if(!Wk(nW(pw,bv))){return 0u;}os(F9,return 1u);od(f9_hits);u32 bvu=nW(bv,u);os(CLAW,return 1u);od(claws);qM cv;qq(qo,cv);u32 a0s=nW(cv.c9,pw);u32 e0s=add32(a0s,cv.ce0);u32 s0a=o7(a0s),mja=oN(a0s,cv.qN,cv.sS);u32 s1e=oJ(e0s),che=oq(e0s,cv.rW,cv.cv5);u32 sm=add32(s0a,mja);u32 abl=add32(sm,add32(s1e,che));u32 P2=nW(abl,cv.ch0);u32 Xv=nW(add32(pw,P2),CA);u32 R=nW(Xv,bvu);u32 VW=xW(Vt);if(qH(o2(qv(R,0x7fffffffu),VW))){return 0u;}u32 fib=R;u32 a1=add32(u,P2);u32 e1=nW(add32(cv.v8,a1),sm);u32 cw2=nW(nW(nW(nW(add32(Jh(o7(a1)),Jh(cv.cv5)),oN(a1,a0s,cv.qN)),oJ(e1)),oq(e1,e0s,cv.rW)),0xb5c0fbcdu);u32 YD=nW(N3,u);u32 cn2_0=nW(YD,cw2);sH=cw2;Fw=fib;Fo=a0s;KA=a1;yu=qo;_KC1(0);_KC1(1);_KC1(2);_KC1(3);_KC1(4);_KC1(5);_KC1(6);_KC1(7);_KC1(8);_KC1(9);_KC1(10);_KC1(11);_KC1(12);_KC1(13);_KC1(14);_KC1(15);return 0u;}
_AI oM ud(u32 pF,u1 Mf,u1 qc,u1 pl0,u16 rP,u8 slot,u1 PH,u1 M5){u32 lo=(pF&0x1ffffffu)|((u32)(Mf&1)<<25)|((u32)(qc&1)<<26)|((u32)(pl0&1)<<27)|((u32)(rP&0xfu)<<28);u8 hi=(u8)(((u8)((rP>>4)&0x1fu))|((u8)(slot&7)<<5));u8 v=(u8)(1|((u8)(PH&1)<<1)|((u8)(M5&1)<<2)|(slot&248u));return(oM){lo,hi,v};}
_AI u16 ue(u8 m){u1 m0=(u1)(m&1),m1=(u1)((m>>1)&1),m2=(u1)((m>>2)&1),m3=(u1)((m>>3)&1);return pack16_u1(m0,m0,m0,m0,m1,m1,m1,m1,m2,m2,m2,m2,m3,m3,m3,m3);}
#define yR(oH,SH) pack16_u1((u1)((oH##_BK0.p0.lo>>(SH))&1),(u1)((oH##_BK0.p1.lo>>(SH))&1),(u1)((oH##_BK0.p2.lo>>(SH))&1),(u1)((oH##_BK0.p3.lo>>(SH))&1),(u1)((oH##_BK1.p0.lo>>(SH))&1),(u1)((oH##_BK1.p1.lo>>(SH))&1),(u1)((oH##_BK1.p2.lo>>(SH))&1),(u1)((oH##_BK1.p3.lo>>(SH))&1),(u1)((oH##_BK2.p0.lo>>(SH))&1),(u1)((oH##_BK2.p1.lo>>(SH))&1),(u1)((oH##_BK2.p2.lo>>(SH))&1),(u1)((oH##_BK2.p3.lo>>(SH))&1),(u1)((oH##_BK3.p0.lo>>(SH))&1),(u1)((oH##_BK3.p1.lo>>(SH))&1),(u1)((oH##_BK3.p2.lo>>(SH))&1),(u1)((oH##_BK3.p3.lo>>(SH))&1))
#define yW(oH,SH) pack16_u1((u1)((oH##_BK0.p0.hi>>(SH))&1),(u1)((oH##_BK0.p1.hi>>(SH))&1),(u1)((oH##_BK0.p2.hi>>(SH))&1),(u1)((oH##_BK0.p3.hi>>(SH))&1),(u1)((oH##_BK1.p0.hi>>(SH))&1),(u1)((oH##_BK1.p1.hi>>(SH))&1),(u1)((oH##_BK1.p2.hi>>(SH))&1),(u1)((oH##_BK1.p3.hi>>(SH))&1),(u1)((oH##_BK2.p0.hi>>(SH))&1),(u1)((oH##_BK2.p1.hi>>(SH))&1),(u1)((oH##_BK2.p2.hi>>(SH))&1),(u1)((oH##_BK2.p3.hi>>(SH))&1),(u1)((oH##_BK3.p0.hi>>(SH))&1),(u1)((oH##_BK3.p1.hi>>(SH))&1),(u1)((oH##_BK3.p2.hi>>(SH))&1),(u1)((oH##_BK3.p3.hi>>(SH))&1))
#define zR(oH) pack16_u1((u1)(oH##_BK0.p0.v&1),(u1)(oH##_BK0.p1.v&1),(u1)(oH##_BK0.p2.v&1),(u1)(oH##_BK0.p3.v&1),(u1)(oH##_BK1.p0.v&1),(u1)(oH##_BK1.p1.v&1),(u1)(oH##_BK1.p2.v&1),(u1)(oH##_BK1.p3.v&1),(u1)(oH##_BK2.p0.v&1),(u1)(oH##_BK2.p1.v&1),(u1)(oH##_BK2.p2.v&1),(u1)(oH##_BK2.p3.v&1),(u1)(oH##_BK3.p0.v&1),(u1)(oH##_BK3.p1.v&1),(u1)(oH##_BK3.p2.v&1),(u1)(oH##_BK3.p3.v&1))
#define o5(oH,SH) pack16_u1((u1)((oH##_BK0.p0.v>>(SH))&1),(u1)((oH##_BK0.p1.v>>(SH))&1),(u1)((oH##_BK0.p2.v>>(SH))&1),(u1)((oH##_BK0.p3.v>>(SH))&1),(u1)((oH##_BK1.p0.v>>(SH))&1),(u1)((oH##_BK1.p1.v>>(SH))&1),(u1)((oH##_BK1.p2.v>>(SH))&1),(u1)((oH##_BK1.p3.v>>(SH))&1),(u1)((oH##_BK2.p0.v>>(SH))&1),(u1)((oH##_BK2.p1.v>>(SH))&1),(u1)((oH##_BK2.p2.v>>(SH))&1),(u1)((oH##_BK2.p3.v>>(SH))&1),(u1)((oH##_BK3.p0.v>>(SH))&1),(u1)((oH##_BK3.p1.v>>(SH))&1),(u1)((oH##_BK3.p2.v>>(SH))&1),(u1)((oH##_BK3.p3.v>>(SH))&1))
static u32 uf;static u8 uq,t9,tW,tY,wg;static u16 vX;
LOCAL_NOINLINE_COLD u1 d19_recon_and_claw(void){u32 uv=sP(uf,uq,t9);u32 zZ=((u32)vX&0x1ffu)|((u32)tY<<9)|((u32)wg<<17)|((u32)tW<<20);yG=uv;yF=zZ;return xr();}
#define _O8(c,s) ob##c##_##s##0,ob##c##_##s##1,ob##c##_##s##2,ob##c##_##s##3,ob##c##_##s##4,ob##c##_##s##5,ob##c##_##s##6,ob##c##_##s##7
#define _O32(c) u16 ob##c##_0,ob##c##_1,ob##c##_2,ob##c##_3,ob##c##_4,ob##c##_5,ob##c##_6,ob##c##_7,ob##c##_8,ob##c##_9,_O8(c,1),ob##c##_18,ob##c##_19,_O8(c,2),ob##c##_28,ob##c##_29,ob##c##_30,ob##c##_31;
typedef struct{u16 QP,RS,Vf,QJ,ZV,YA,ly8,Y6,LG,Li,Mh,Lo,La,L7,Md,L5,Qf,UJ,R7,MN,ad9;_O32(0)_O32(1)_O32(2)_O32(3)_O32(4)_O32(5)}zB;
static zB oe;
#define _H7_OB(C,M) oe.ob##C##_##M
#define pY(IDX,VK) LOCAL_NOINLINE_COLD void h930_s3b_6c_q##IDX(void){u16 PM=oe.QP,Ud=oe.RS,SJ=oe.Vf,TG=oe.QJ,KR=oe.ZV;u16 x7=oe.YA,yQ=oe.ly8,yO=oe.Y6;u16 MG=oe.LG,GX=oe.Li,MR=oe.Mh,MT=oe.Lo;u16 MW=oe.La,LZ=oe.L7,M4=oe.Md,Mk=oe.L5;u16 Ah=oe.Qf,zX=oe.UJ,C8=oe.R7;u16 K3=oe.MN;(void)KR;(void)GX;VK(_H7_OB);}
pY(0,ti)pY(1,tk)pY(2,ra)pY(3,ru)pY(4,ri)pY(5,qZ)
#undef pY
LOCAL_NOINLINE_COLD void xT(u8 sub){if(!((u1)((sub>>2)&1))){if(!((u1)((sub>>1)&1))){if(!((u1)(sub&1))){h930_s3b_6c_q0();}else{h930_s3b_6c_q1();}}else{if(!((u1)(sub&1))){h930_s3b_6c_q2();}else{h930_s3b_6c_q3();}}}else{if(!((u1)(sub&1))){h930_s3b_6c_q4();}else{h930_s3b_6c_q5();}}}
#undef aa
#undef ab
#undef ac
#undef ad
#undef ae
#undef af
#undef ag
#undef ah
#undef ai
#undef aj
#undef ak
#undef al
#undef am
#undef an
#undef ao
#undef ap
#undef aq
#undef ar
#undef as
#undef at
#undef au
#undef av
#undef aw
#undef ax
#undef ay
#undef az
#undef aA
#undef aB
#undef aC
#undef aD
#undef aE
#undef aF
#undef aG
#undef aH
#undef aI
#undef _H7_OB
typedef struct{u16 Qi,rf,pl0,RA;u16 Z5,la1,YN,ZU,XX,Y_,Xr,Zk,Yj,Zc,lc1,ED,XV,Ys,vb5,vb6,XT;}JT;
static JT oC;
typedef struct{u16 O_,NA,O5,NB,N1,Pf,Hi,G5,G7,GZ,GI,FU;u16 s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,vi,Oo,OH,Nu,s14,s15;u16 DG,s17,Au,N6,Dr,Cg,Dq,CX,s24,BG,Dk,wN,yU,D_,DZ,yd;}vg;
ow u1 tV(u16 any,u8 m3,u1 d25,u1 rL,vg cv){if(!tN(any)){return 0u;}u16 dy0=oe.QP,Zi=oe.RS,dy2=oe.Vf,dy3=oe.QJ,O_=cv.O_,NA=cv.NA;u16 O5=cv.O5,NB=cv.NB,N1=cv.N1,Pf=cv.Pf,Hi=cv.Hi,G5=cv.G5,G7=cv.G7;u16 Ql=oe.LG,Sq=oe.Li,QC=oe.Mh,Rx=oe.Lo,Rg=oC.Qi,TN=oe.La;u16 Vc=oe.L7,TE=oe.Md,RK=oe.L5;u16 GZ=cv.GZ,GI=cv.GI,FU=cv.FU;u16 RI=oC.rf,TU=oe.MN,Vd=oC.pl0,PO=oC.RA;u16 YF=oC.Z5,XS=oC.la1,ZK=oC.YN,Zj=oC.ZU,da4=oC.XX,Zm=oC.Y_,Yf=oC.Xr,Xs=oC.Zk,Yp=oC.Yj;u16 ZE=oC.Zc,Zb=oC.lc1,Z_=oC.ED,Ta=oC.XV,Sp=oC.Ys,Qb=oC.vb5,Qc=oC.vb6,Ul=oC.XT;u16 s0=cv.s0,s1=cv.s1,s2=cv.s2,s3=cv.s3,s4=cv.s4,s5=cv.s5,s6=cv.s6,s7=cv.s7;u16 s8=cv.s8,s9=cv.s9,vi=cv.vi,Oo=cv.Oo,OH=cv.OH,Nu=cv.Nu,s14=cv.s14,s15=cv.s15;u16 DG=cv.DG,s17=cv.s17,Au=cv.Au,N6=cv.N6,Dr=cv.Dr,Cg=cv.Cg,Dq=cv.Dq,CX=cv.CX;u16 s24=cv.s24,BG=cv.BG,Dk=cv.Dk,wN=cv.wN,yU=cv.yU,D_=cv.D_,DZ=cv.DZ,yd=cv.yd;u8 FQ=0x0fu;while((u1)(FQ&1)){u8 Vx=(u8)(any&0xfu);if(un(Vx)){u8 Zv=(u8)dy0,ny1=(u8)Zi,Yv=(u8)dy2,Xj=(u8)dy3,Xk=(u8)O_,Y0=(u8)NA,ny6=(u8)O5,XP=(u8)NB,ZX=(u8)N1,Zt=(u8)Pf,P0=(u8)Hi,Sx=(u8)G5,Ts=(u8)G7;u8 R8=(u8)Ql,UA=(u8)Sq,S_=(u8)QC,T2=(u8)Rx,PT=(u8)Rg,U2=(u8)TN,QF=(u8)Vc,Vp=(u8)TE,Vg=(u8)RK,QA=(u8)GZ,Qq=(u8)GI,Uy=(u8)FU;u8 T3=(u8)RI,VD=(u8)TU,P4=(u8)Vd,Sy=(u8)PO;u8 Iv=(u8)YF,NV=(u8)XS,Nb=(u8)ZK,KQ=(u8)Zj,YI=(u8)da4,Xh=(u8)Zm,Yy=(u8)Yf,ZT=(u8)Xs,YY=(u8)Yp;u8 nc0=(u8)ZE,Xw=(u8)Zb,Yq=(u8)Z_,PU=(u8)Ta,Ri=(u8)Sp,Qr=(u8)Qb,T8=(u8)Qc,Ut=(u8)Ul;u8 u0=(u8)s0,qB=(u8)s1,u2=(u8)s2,u3=(u8)s3,u4=(u8)s4,u5=(u8)s5,u6=(u8)s6,u7=(u8)s7;u8 C4=(u8)s8,u9=(u8)s9,AD=(u8)vi,u11=(u8)Oo,u12=(u8)OH,u13=(u8)Nu,u14=(u8)s14,u15=(u8)s15;u8 qF=(u8)DG,u17=(u8)s17,u18=(u8)Au,u19=(u8)N6,u20=(u8)Dr,u21=(u8)Cg,u22=(u8)Dq,u23=(u8)CX;u8 u24=(u8)s24,u25=(u8)BG,u26=(u8)Dk,u27=(u8)wN,u28=(u8)yU,u29=(u8)D_,u30=(u8)DZ,u31=(u8)yd;u8 Ff=0x0fu;while((u1)(Ff&1)){if((u1)(Vx&1)){u32 pF=ot((u1)(Zv&1),(u1)(ny1&1),(u1)(Yv&1),(u1)(Xj&1),(u1)(Xk&1),(u1)(Y0&1),(u1)(ny6&1),(u1)(XP&1),(u1)(ZX&1),(u1)(Zt&1),(u1)(P0&1),(u1)(Sx&1),(u1)(Ts&1),(u1)(R8&1),(u1)(UA&1),(u1)(S_&1),(u1)(T2&1),(u1)(PT&1),(u1)(U2&1),(u1)(QF&1),(u1)(Vp&1),(u1)(Vg&1),(u1)(QA&1),(u1)(Qq&1),(u1)(Uy&1),0u,0u,0u,0u,0u,0u,0u);u1 rf=(u1)(T3&1),qc=(u1)(VD&1),pl0=(u1)(P4&1),OG=(u1)(Sy&1);u16 GO=(u16)(rI((u1)(Iv&1),(u1)(NV&1),(u1)(Nb&1),(u1)(KQ&1),(u1)(YI&1),(u1)(Xh&1),(u1)(Yy&1),(u1)(ZT&1),(u1)(YY&1),0u,0u)&0x1ffu);u8 Bo=(u8)((nc0&1)|((Xw&1)<<1)|((Yq&1)<<2)|((PU&1)<<3)|((Ri&1)<<4)|((Qr&1)<<5)|((T8&1)<<6)|((Ut&1)<<7));u8 Hm=(u8)(((u8)qc<<1)|(u8)pl0);u8 Jf=0x0fu;u1 qI=0u,wi=0u;while((u1)(Jf&1)){u1 b0=n7(wi,n7(qI,(u1)(u24&1),(u1)(qF&1)),n7(qI,(u1)(C4&1),(u1)(u0&1)));u1 b1=n7(wi,n7(qI,(u1)(u25&1),(u1)(u17&1)),n7(qI,(u1)(u9&1),(u1)(qB&1)));u1 b2=n7(wi,n7(qI,(u1)(u26&1),(u1)(u18&1)),n7(qI,(u1)(AD&1),(u1)(u2&1)));u1 b3=n7(wi,n7(qI,(u1)(u27&1),(u1)(u19&1)),n7(qI,(u1)(u11&1),(u1)(u3&1)));u1 b4=n7(wi,n7(qI,(u1)(u28&1),(u1)(u20&1)),n7(qI,(u1)(u12&1),(u1)(u4&1)));u1 b5=n7(wi,n7(qI,(u1)(u29&1),(u1)(u21&1)),n7(qI,(u1)(u13&1),(u1)(u5&1)));u1 b6=n7(wi,n7(qI,(u1)(u30&1),(u1)(u22&1)),n7(qI,(u1)(u14&1),(u1)(u6&1)));u1 b7=n7(wi,n7(qI,(u1)(u31&1),(u1)(u23&1)),n7(qI,(u1)(u15&1),(u1)(u7&1)));u1 Vi=o1(o1(o1(b0,b1),o1(b2,b3)),o1(o1(b4,b5),o1(b6,b7)));while(Vi){
u1 T6=b0,IR=o1(T6,b1),KJ=o1(IR,b2),EH=o1(KJ,b3),Sv=o1(EH,b4),U4=o1(Sv,b5),_p7=o1(U4,b6);u1 _m2=not1(EH);u1 _m1=o1(a1(not1(IR),EH),not1(U4));u1 xg=o1(o1(a1(not1(T6),b1),a1(not1(KJ),b3)),o1(a1(not1(Sv),b5),not1(_p7)));b0=0u;b1=a1(b1,T6);b2=a1(b2,IR);b3=a1(b3,KJ);b4=a1(b4,EH);b5=a1(b5,Sv);b6=a1(b6,U4);b7=a1(b7,_p7);Vi=o1(o1(o1(b1,b2),o1(b3,b4)),o1(o1(b5,b6),b7));u8 uY=(u8)((u8)xg|((u8)_m1<<1)|((u8)_m2<<2)|((u8)qI<<3)|((u8)wi<<4));{qD(BM,return 1u);od(s15_bm_checks);u1 Mz=(u1)((pF>>11)&1),UC=(u1)((pF>>12)&1);u1 VJ=o1(Mz,UC);u1 UG=0u,To=0u,Ml=0u,LE=0u;th(pF,uY,qc,OG,VJ,qD(RU4S2,return 1u);od(ru4_s2_checks),UG,To,Ml,LE);if(UG){os(D19,return 1u);uf=pF;uq=uY;t9=qc;vX=GO;tY=Bo;wg=Hm;tW=(u8)((u8)rL|((u8)d25<<1)|((u8)rf<<2)|((u8)m3<<4));if(d19_recon_and_claw()){return 1u;}}if(To){os(D19,return 1u);uf=o2(pF,1u<<17);uq=uY;t9=qc;vX=GO;tY=Bo;wg=Hm;tW=(u8)((u8)rL|((u8)d25<<1)|(1u<<2)|((u8)m3<<4));if(d19_recon_and_claw()){return 1u;}}if(o1(Ml,LE)){u32 KH=(pF&0xffffe7ffu)|((u32)not1(Mz)<<11)|((u32)x1(UC,not1(Mz))<<12);if(Ml){os(D19,return 1u);uf=KH;uq=uY;t9=qc;vX=GO;tY=Bo;wg=Hm;tW=(u8)((u8)rL|((u8)d25<<1)|((u8)rf<<2)|(1u<<3)|((u8)m3<<4));if(d19_recon_and_claw()){return 1u;}}if(LE){os(D19,return 1u);uf=o2(KH,1u<<17);uq=uY;t9=qc;vX=GO;tY=Bo;wg=Hm;tW=(u8)((u8)rL|((u8)d25<<1)|(1u<<2)|(1u<<3)|((u8)m3<<4));if(d19_recon_and_claw()){return 1u;}}}}}wi=x1(wi,qI);qI=not1(qI);Jf>>=1;}}Vx>>=1;Zv>>=1;ny1>>=1;Yv>>=1;Xj>>=1;Xk>>=1;Y0>>=1;ny6>>=1;XP>>=1;ZX>>=1;Zt>>=1;P0>>=1;Sx>>=1;Ts>>=1;R8>>=1;UA>>=1;S_>>=1;T2>>=1;PT>>=1;U2>>=1;QF>>=1;Vp>>=1;Vg>>=1;QA>>=1;Qq>>=1;Uy>>=1;T3>>=1;VD>>=1;P4>>=1;Sy>>=1;Iv>>=1;NV>>=1;Nb>>=1;KQ>>=1;YI>>=1;Xh>>=1;Yy>>=1;ZT>>=1;YY>>=1;nc0>>=1;Xw>>=1;Yq>>=1;PU>>=1;Ri>>=1;Qr>>=1;T8>>=1;Ut>>=1;u0>>=1;qB>>=1;u2>>=1;u3>>=1;u4>>=1;u5>>=1;u6>>=1;u7>>=1;C4>>=1;u9>>=1;AD>>=1;u11>>=1;u12>>=1;u13>>=1;u14>>=1;u15>>=1;qF>>=1;u17>>=1;u18>>=1;u19>>=1;u20>>=1;u21>>=1;u22>>=1;u23>>=1;u24>>=1;u25>>=1;u26>>=1;u27>>=1;u28>>=1;u29>>=1;u30>>=1;u31>>=1;Ff>>=1;}}dy0>>=4;Zi>>=4;dy2>>=4;dy3>>=4;O_>>=4;NA>>=4;O5>>=4;NB>>=4;N1>>=4;Pf>>=4;Hi>>=4;G5>>=4;G7>>=4;Ql>>=4;Sq>>=4;QC>>=4;Rx>>=4;Rg>>=4;TN>>=4;Vc>>=4;TE>>=4;RK>>=4;GZ>>=4;GI>>=4;FU>>=4;RI>>=4;TU>>=4;Vd>>=4;PO>>=4;YF>>=4;XS>>=4;ZK>>=4;Zj>>=4;da4>>=4;Zm>>=4;Yf>>=4;Xs>>=4;Yp>>=4;ZE>>=4;Zb>>=4;Z_>>=4;Ta>>=4;Sp>>=4;Qb>>=4;Qc>>=4;Ul>>=4;s0>>=4;s1>>=4;s2>>=4;s3>>=4;s4>>=4;s5>>=4;s6>>=4;s7>>=4;s8>>=4;s9>>=4;vi>>=4;Oo>>=4;OH>>=4;Nu>>=4;s14>>=4;s15>>=4;DG>>=4;s17>>=4;Au>>=4;N6>>=4;Dr>>=4;Cg>>=4;Dq>>=4;CX>>=4;s24>>=4;BG>>=4;Dk>>=4;wN>>=4;yU>>=4;D_>>=4;DZ>>=4;yd>>=4;any>>=4;FQ>>=1;}return 0u;}
#define oh(M) ox(tl,ox(rL,oe.ob5_##M,oe.ob4_##M),ox(r_,ox(rL,oe.ob3_##M,oe.ob2_##M),ox(rL,oe.ob1_##M,oe.ob0_##M)))
#define Hz(M) ox(rL,oe.ob1_##M,oe.ob0_##M)
#define _UL(i) yR(T,i)
#define _UH(i) yW(T,i)
#define _S6(i) oh(i)
#define _TB(k) T_BK0=H7_##k##_BK0;T_BK1=H7_##k##_BK1;T_BK2=H7_##k##_BK2;T_BK3=H7_##k##_BK3;It=H7_##k##_BK_MASK;H7_##k##_L1_B0=0u;H7_##k##_L1_B1=0u;H7_##k##_BK_MASK=0u
LOCAL_NOINLINE_COLD u1 flush_h7_u16(void){u8 sub=qr;if(!((u1)((sub>>2)&1))){if(!((u1)((sub>>1)&1))){if(rD>=xU){od(cap_aborts);return 1u;}rD=add32(rD,1u);od(fl_h7_0);}else{if(rC>=xX){od(cap_aborts);return 1u;}rC=add32(rC,1u);od(fl_h7_1);}}else{if(rz>=xS){od(cap_aborts);return 1u;}rz=add32(rz,1u);od(fl_h7_2);}od(flushes_h7);pB T_BK0,T_BK1,T_BK2,T_BK3;u8 It;if(!((u1)((sub>>2)&1))){if(!((u1)((sub>>1)&1))){if(!((u1)(sub&1))){_TB(0);}else{_TB(1);}}else{if(!((u1)(sub&1))){_TB(2);}else{_TB(3);}}}else{if(!((u1)(sub&1))){_TB(4);}else{_TB(5);}}u16 PM=_UL(0u),Ud=_UL(1u),SJ=_UL(2u),TG=_UL(3u);u16 Yo=_UL(4u),KR=_UL(5u),Jz=_UL(6u),x7=_UL(7u);u16 yQ=_UL(8u),yO=_UL(9u),xw=_UL(10u),xI=_UL(11u);u16 D2=_UL(12u),MG=_UL(13u),GX=_UL(14u),MR=_UL(15u);u16 MT=_UL(16u),TW=_UL(17u),MW=_UL(18u),LZ=_UL(19u);u16 M4=_UL(20u),Mk=_UL(21u),Ah=_UL(22u),zX=_UL(23u);u16 C8=_UL(24u);u16 K3=_UL(26u);oC.rf=_UL(25u);oC.pl0=_UL(27u);oC.Z5=_UL(28u);oC.la1=_UL(29u);oC.YN=_UL(30u);oC.ZU=_UL(31u);oC.XX=_UH(0u);oC.Y_=_UH(1u);oC.Xr=_UH(2u);oC.Zk=_UH(3u);oC.Yj=_UH(4u);oC.Zc=_UH(5u);oC.lc1=_UH(6u);oC.ED=_UH(7u);u16 Hc=rK(zR(T),ue(It));oC.RA=o5(T,1u);(void)o5(T,2u);oC.XV=o5(T,3u);oC.Ys=o5(T,4u);oC.vb5=o5(T,5u);oC.vb6=o5(T,6u);oC.XT=o5(T,7u);u16 IA=vn(vn(vn(x7,yQ),vn(yO,xw)),vn(xI,D2));u16 Rm=vn(Jz,IA);u16 acV=qQ(Jz),b1=qQ(Jz);u16 acv=rG(x7,b1);b1=rK(qQ(x7),b1);u16 acf=rG(yQ,b1);b1=rK(qQ(yQ),b1);u16 abT=rG(yO,b1);b1=rK(qQ(yO),b1);u16 Wn=rG(xw,b1);b1=rK(qQ(xw),b1);u16 W5=rG(xI,b1);b1=rK(qQ(xI),b1);u16 Wu=rG(D2,b1);u16 ad7=qQ(x7),b2=qQ(x7);u16 abw=rG(yQ,b2);b2=rK(qQ(yQ),b2);u16 ad4=rG(yO,b2);b2=rK(qQ(yO),b2);u16 WI=rG(xw,b2);b2=rK(qQ(xw),b2);u16 WQ=rG(xI,b2);b2=rK(qQ(xI),b2);u16 Wx=rG(D2,b2);u16 q22=qQ(Ah),qb=qQ(Ah);u16 q23=rG(zX,qb);qb=rK(qQ(zX),qb);u16 q24=rG(C8,qb);oe.QP=PM;oe.RS=Ud;oe.Vf=SJ;oe.QJ=TG;oe.ZV=KR;oe.YA=x7;oe.ly8=yQ;oe.Y6=yO;oe.LG=MG;oe.Li=GX;oe.Mh=MR;oe.Lo=MT;oe.La=MW;oe.L7=LZ;oe.Md=M4;oe.L5=Mk;oe.Qf=Ah;oe.UJ=zX;oe.R7=C8;oe.MN=K3;oe.ad9=Hc;oC.Qi=TW;if(tN(Hc)){xT(sub);
u8 I0=7u;u8 m3=0u;while((u1)(I0&1)){u1 r_=(u1)(m3==1u),tl=(u1)(m3==2u);u16 Py=ox(tl,IA,ox(r_,Rm,0xffffu));u16 c6=ox(r_,acV,Jz);u16 c7=ox(tl,ad7,ox(r_,acv,x7));u16 c8=ox(tl,abw,ox(r_,acf,yQ));u16 c9=ox(tl,ad4,ox(r_,abT,yO));u16 Ot=ox(tl,WI,ox(r_,Wn,xw));u16 c11=ox(tl,WQ,ox(r_,W5,xI));u16 OA=ox(tl,Wx,ox(r_,Wu,D2));u16 WJ=rK(Hc,Py);u8 Fy=3u;u1 rL=0u;while((u1)(Fy&1)){vg cv={Yo,KR,c6,c7,c8,c9,Ot,c11,OA,ox(rL,q22,Ah),ox(rL,q23,zX),ox(rL,q24,C8),oh(0),oh(1),oh(2),oh(3),oh(4),oh(5),oh(6),oh(7),oh(8),oh(9),oh(10),oh(11),oh(12),oh(13),oh(14),oh(15),oh(16),oh(17),oh(18),oh(19),oh(20),oh(21),oh(22),oh(23),oh(24),oh(25),oh(26),oh(27),oh(28),oh(29),oh(30),oh(31)};if(tV(WJ,m3,0u,rL,cv)){return 1u;}rL=not1(rL);Fy>>=1;}m3=add8(m3,1u);I0>>=1;}}return 0u;}
#undef oh
#undef Hz
#define _CB(k) if(!(H7_##k##_BK_MASK&1)){H7_##k##_BK0=blk;}else if(!(H7_##k##_BK_MASK&2u)){H7_##k##_BK1=blk;}else if(!(H7_##k##_BK_MASK&4u)){H7_##k##_BK2=blk;}else{H7_##k##_BK3=blk;}H7_##k##_BK_MASK=(u8)((H7_##k##_BK_MASK<<1)|1u)
_AI void tK(pB blk){u8 sub=qr;if(!((u1)((sub>>2)&1))){if(!((u1)((sub>>1)&1))){if(!((u1)(sub&1))){_CB(0);}else{_CB(1);}}else{if(!((u1)(sub&1))){_CB(2);}else{_CB(3);}}}else{if(!((u1)(sub&1))){_CB(4);}else{_CB(5);}}}
#define _PH7(K){if(!H7_##K##_L1_B1){if(!H7_##K##_L1_B0){H7_##K##_L1_P0=lane;H7_##K##_L1_B0=1u;}else{H7_##K##_L1_P1=lane;H7_##K##_L1_B0=0u;H7_##K##_L1_B1=1u;}}else{if(!H7_##K##_L1_B0){H7_##K##_L1_P2=lane;H7_##K##_L1_B0=1u;}else{H7_##K##_L1_B0=0u;H7_##K##_L1_B1=0u;qr=K##u;tK(wX(H7_##K##_L1_P0,H7_##K##_L1_P1,H7_##K##_L1_P2,lane));if((u1)((H7_##K##_BK_MASK>>3)&1)){if(flush_h7_u16()){return 1u;}}}}}
ow u1 xm(oM lane){u1 b6=(u1)((lane.lo>>6)&1),b4=(u1)((lane.lo>>4)&1),b5=(u1)((lane.lo>>5)&1);if(!b4){if(!b6){_PH7(0)}else{_PH7(1)}}else if(!b5){if(!b6){_PH7(2)}else{_PH7(3)}}else{if(!b6){_PH7(4)}else{_PH7(5)}}return 0u;}
#define _FP(k) if(o1(H7_##k##_L1_B0,H7_##k##_L1_B1)){oM w0=H7_##k##_L1_P0,w1=uV(H7_##k##_L1_B1,H7_##k##_L1_P1,lz),w2=uV(a1(H7_##k##_L1_B1,H7_##k##_L1_B0),H7_##k##_L1_P2,lz);H7_##k##_L1_B0=H7_##k##_L1_B1=0;qr=k##u;tK(wX(w0,w1,w2,lz));}if(un(H7_##k##_BK_MASK)){qr=k##u;if(flush_h7_u16()){return 1;}}
_AI u1 r7(void){oM lz=Ev();_FP(0)_FP(1)_FP(2)_FP(3)_FP(4)_FP(5)return 0;}
#define oo(A,B,xC,I,He,Wt) do{u1 wS=(u1)(((A)>>(I))&1),AC=(u1)(((B)>>(I))&1),_p=x1(wS,AC);(He)=x1(_p,(xC));(Wt)=o1(a1(wS,AC),a1(_p,(xC)));}while(0)
#define Kj(A,B,xC,I,He) do{u1 wS=(u1)(((A)>>(I))&1),AC=(u1)(((B)>>(I))&1);(He)=x1(x1(wS,AC),(xC));}while(0)
#define yZ(A,B,TI,Hb) do{u1 _c=(TI),Kv,Ke,Ij,Kb,II,HY,IM,IT,IQ,Jk,CU,Dx,Cm,DP,CP,C1,Bz,D7,CI,B5,Dp,Bx,C_,Bw,DR,Rh;oo(A,B,_c,0u,Kv,_c);oo(A,B,_c,1u,Ke,_c);oo(A,B,_c,2u,Ij,_c);oo(A,B,_c,3u,Kb,_c);oo(A,B,_c,4u,II,_c);oo(A,B,_c,5u,HY,_c);oo(A,B,_c,6u,IM,_c);oo(A,B,_c,7u,IT,_c);oo(A,B,_c,8u,IQ,_c);oo(A,B,_c,9u,Jk,_c);oo(A,B,_c,10u,CU,_c);oo(A,B,_c,11u,Dx,_c);oo(A,B,_c,12u,Cm,_c);oo(A,B,_c,13u,DP,_c);oo(A,B,_c,14u,CP,_c);oo(A,B,_c,15u,C1,_c);oo(A,B,_c,16u,Bz,_c);oo(A,B,_c,17u,D7,_c);oo(A,B,_c,18u,CI,_c);oo(A,B,_c,19u,B5,_c);oo(A,B,_c,20u,Dp,_c);oo(A,B,_c,21u,Bx,_c);oo(A,B,_c,22u,C_,_c);oo(A,B,_c,23u,Bw,_c);oo(A,B,_c,24u,DR,_c);Kj(A,B,_c,25u,Rh);(Hb)=ot(Kv,Ke,Ij,Kb,II,HY,IM,IT,IQ,Jk,CU,Dx,Cm,DP,CP,C1,Bz,D7,CI,B5,Dp,Bx,C_,Bw,DR,Rh,0u,0u,0u,0u,0u,0u);}while(0)
#define Hk(A,B,TI,Hb) do{u1 _c=(TI),Kv,Ke,Ij,Kb,II,HY,IM,IT,IQ,Jk,CU,Dx,Cm,DP,CP,C1,Bz,D7,CI,B5,Dp,Bx,C_,Bw,DR;oo(A,B,_c,0u,Kv,_c);oo(A,B,_c,1u,Ke,_c);oo(A,B,_c,2u,Ij,_c);oo(A,B,_c,3u,Kb,_c);oo(A,B,_c,4u,II,_c);oo(A,B,_c,5u,HY,_c);oo(A,B,_c,6u,IM,_c);oo(A,B,_c,7u,IT,_c);oo(A,B,_c,8u,IQ,_c);oo(A,B,_c,9u,Jk,_c);oo(A,B,_c,10u,CU,_c);oo(A,B,_c,11u,Dx,_c);oo(A,B,_c,12u,Cm,_c);oo(A,B,_c,13u,DP,_c);oo(A,B,_c,14u,CP,_c);oo(A,B,_c,15u,C1,_c);oo(A,B,_c,16u,Bz,_c);oo(A,B,_c,17u,D7,_c);oo(A,B,_c,18u,CI,_c);oo(A,B,_c,19u,B5,_c);oo(A,B,_c,20u,Dp,_c);oo(A,B,_c,21u,Bx,_c);oo(A,B,_c,22u,C_,_c);oo(A,B,_c,23u,Bw,_c);Kj(A,B,_c,24u,DR);(Hb)=ot(Kv,Ke,Ij,Kb,II,HY,IM,IT,IQ,Jk,CU,Dx,Cm,DP,CP,C1,Bz,D7,CI,B5,Dp,Bx,C_,Bw,DR,0u,0u,0u,0u,0u,0u,0u);}while(0)
ow u1 push_bb6_univ_branchless(u32 B1,u32 c01,u32 ca1,u32 c45,u16 rP,u32 Hh,u32 GC,u32 Gm,u1 HC,u8 vl){u32 Mu=add32(B1,Hh);u32 s0a=o7(B1),s1e=oJ(Mu);u32 aeq=o2(qv(B1,c01),ca1);u32 adD=o2(qv(Mu,c45),GC);u32 base=nW(add32(add32(Gm,aeq),adD),B1);u1 am=(u1)((B1>>30)&1),em=(u1)((Mu>>30)&1);u1 abk=x1((u1)(base&1),(u1)(s0a&1)),ae1=o1(a1((u1)(base&1),(u1)(s0a&1)),a1((u1)(s1e&1),abk));u1 TO=x1((u1)((base>>1)&1),(u1)((s0a>>1)&1)),adY=x1(TO,(u1)((s1e>>1)&1)),Qj=o1(a1((u1)((base>>1)&1),(u1)((s0a>>1)&1)),a1((u1)((s1e>>1)&1),TO));u1 Q5=x1((u1)((base>>2)&1),(u1)((s0a>>2)&1)),Vb=x1(Q5,(u1)((s1e>>2)&1)),SZ=o1(a1((u1)((base>>2)&1),(u1)((s0a>>2)&1)),a1((u1)((s1e>>2)&1),Q5));u1 Vj=x1((u1)((base>>3)&1),(u1)((s0a>>3)&1)),P9=x1(Vj,(u1)((s1e>>3)&1)),QS=o1(a1((u1)((base>>3)&1),(u1)((s0a>>3)&1)),a1((u1)((s1e>>3)&1),Vj));u1 Va=x1((u1)((base>>4)&1),(u1)((s0a>>4)&1)),UP=x1(Va,(u1)((s1e>>4)&1)),MB=o1(a1((u1)((base>>4)&1),(u1)((s0a>>4)&1)),a1((u1)((s1e>>4)&1),Va));u1 x6=a1(adY,ae1);u1 IR=x1(Vb,Qj);x6=o1(a1(Vb,Qj),a1(IR,x6));u1 KJ=x1(P9,SZ);x6=o1(a1(P9,SZ),a1(KJ,x6));u1 EH=x1(UP,QS);x6=o1(a1(UP,QS),a1(EH,x6));u1 b5=(u1)((base>>5)&1),a5=(u1)((s0a>>5)&1),e5=(u1)((s1e>>5)&1);u1 Le=x1(b5,a5),acX=a1(b5,a5);u1 qc=x1(x1(Le,e5),x1(MB,x6));u1 Hf=a1(qc,not1(am)),Ga=a1(qc,not1(em));u1 R9=x1(e5,qc),cb6=o1(acX,a1(R9,Le)),ad6=x1(Le,R9),rc6=o1(a1(MB,x6),a1(ad6,x1(MB,x6)));u32 yT=s0a>>6u,A8=s1e>>6u;u1 wM=x1((u1)((yT>>3)&1),Hf),LS=x1((u1)((yT>>12)&1),Hf),LB=x1((u1)((yT>>23)&1),Hf);yT=(yT&0xff3fe7f3u)|((u32)x1((u1)((yT>>2)&1),qc)<<2)|((u32)wM<<3)|((u32)x1((u1)((yT>>11)&1),qc)<<11)|((u32)LS<<12)|((u32)x1((u1)((yT>>22)&1),qc)<<22)|((u32)LB<<23);u1 F2=x1((u1)(A8&1),Ga),zM=x1((u1)((A8>>14)&1),Ga),BQ=x1((u1)((A8>>19)&1),Ga);A8=(A8&0xfff39ffeu)|(u32)F2|((u32)x1((u1)((A8>>13)&1),qc)<<13)|((u32)zM<<14)|((u32)x1((u1)((A8>>18)&1),qc)<<18)|((u32)BQ<<19);u32 PN,rn,Tb;yZ(base>>6u,yT,cb6,PN);yZ(PN,A8,rc6,rn);u32 WK=1u|((u32)F2<<1)|((u32)F2<<2)|((u32)not1(F2)<<3)|((u32)wM<<4)|((u32)wM<<5)|((u32)wM<<6)|((u32)wM<<7)|((u32)wM<<8)|((u32)wM<<9)|((u32)wM<<10)|((u32)wM<<11)|((u32)not1(wM)<<12)|((u32)LS<<13)|((u32)not1(LS)<<14)|((u32)zM<<15)|((u32)zM<<16)|((u32)zM<<17)|((u32)zM<<18)|((u32)not1(zM)<<19)|((u32)BQ<<20)|((u32)BQ<<21)|((u32)BQ<<22)|((u32)not1(BQ)<<23)|((u32)LB<<24)|((u32)LB<<25);Hk(rn>>1u,WK>>1u,(u1)(rn&1),Tb);u32 B3=(u32)not1((u1)(rn&1))|(Tb<<1);u1 PK=a1(qc,HC),We=(u1)((rn>>24)&1),Wj=(u1)((B3>>24)&1);u32 acU=(rn&0x00ffffffu)|((u32)x1(We,PK)<<24);u32 ab7=(B3&0x00ffffffu)|((u32)x1(Wj,PK)<<24);u8 Ii=3u;u1 pl0=0u;while((u1)(Ii&1)){u32 GF=oP(pl0,ab7,acU);u1 Xg=(u1)((GF>>17)&1);u8 Fa=3u;u1 rf=0u;while((u1)(Fa&1)){if(o1(not1(rf),not1(Xg))){u32 Cs=GF;if(rf){Cs=qv(nW(GF,1u<<17),0x1ffffffu);}u1 OG=a1(not1(rf),Xg);
#if H930_USE_D25
u1 Ru=a1(a1((u1)((Cs>>19)&1),(u1)((Cs>>20)&1)),(u1)((Cs>>21)&1));u8 N7=3u;u1 IS=0u;while((u1)(N7&1)){if(o1(not1(IS),Ru)){u32 YW=Cs;if(IS){YW=qv(add32(Cs,1u<<19),0x1ffffffu);}if(xm(ud(YW,rf,qc,pl0,rP,vl,OG,IS))){return 1u;}}IS=not1(IS);N7>>=1;}
#else
if(xm(ud(Cs,rf,qc,pl0,rP,vl,OG,0u))){return 1u;}
#endif
}rf=not1(rf);Fa>>=1;}pl0=not1(pl0);Ii>>=1;}return 0u;}
ow u1 push_s1_10a_all8(u32 c01,u32 ca1,u32 c45,u32 Hh,u32 GC,u32 aen,u32 Gm,u1 HC,u8 vl){for(u8 bi=0u;bi<8u;bi=add8(bi,1u)){u64 bm;u1 b0=(u1)(bi&1),b1=(u1)((bi>>1)&1),b2=(u1)((bi>>2)&1);if(!b2){if(!b1){if(!b0){bm=S1_OUT_0;}else{bm=S1_OUT_1;}}else{if(!b0){bm=S1_OUT_2;}else{bm=S1_OUT_3;}}}else{if(!b1){if(!b0){bm=S1_OUT_4;}else{bm=S1_OUT_5;}}else{if(!b0){bm=S1_OUT_6;}else{bm=S1_OUT_7;}}}for(u8 yb=0u;yb<8u;yb=add8(yb,1u)){u8 wb=(u8)bm;bm>>=8u;while(un(wb)){u8 ln=Fj(wb);wb=a8(wb,GH(wb,1u));os(PUSH,return 1u);od(s1_pushes);u16 rP=(u16)(((u16)bi<<6)|((u16)yb<<3)|(u16)ln);u32 pw0=tM(rP,0u);if(push_bb6_univ_branchless(nW(aen,pw0),c01,ca1,c45,rP,Hh,GC,Gm,HC,vl)){return 1u;}{u1 BT=0u;xl(vl,BT);if(BT){return 0u;}}}}}return 0u;}_AI u32 zd(u32 i){if(i==0u){return oK[0];}if(i==1u){return oK[1];}if(i==2u){return oK[2];}if(i==3u){return oK[3];}if(i==4u){return oK[4];}if(i==5u){return oK[5];}if(i==6u){return oK[6];}if(i==7u){return oK[7];}if(i==8u){return oK[8];}if(i==9u){return oK[9];}if(i==10u){return oK[10];}if(i==11u){return oK[11];}if(i==12u){return oK[12];}if(i==13u){return oK[13];}if(i==14u){return oK[14];}return oK[15];}
_AI u1 A9(u32 dl){u32 wl=add32(IE,dl),wr=o2(wl,0x80000000u);if(nW(o4(wr),o4(wl))!=0x00203000u){return 0;}if(nW(oZ(wr),oZ(wl))!=0x11002000u){return 0;}u32 el=add32(V86_S18_E17,dl),er=add32(V86_S18_E17P,dl),al=add32(V86_S18_A17,dl);if(o2(el,er)!=0x01084801u){return 0;}if(((al>>31)&1)!=1){return 0;}u32 dt1=add32(add32(nW(KB,J7),nW(oJ(er),oJ(el))),nW(oq(er,V86_S18_E16P,Ka),oq(el,V86_S18_E16,vM)));u32 dt2=nW(oN(al,V86_S18_A16P,IH),oN(al,V86_S18_A16,AT));return a1((u1)(dt1==0x7fffffc0u),(u1)(dt2==0x00000040u));}
static u1 h939_verify_advice(void){for(u32 i=0u;i<16u;i=add32(i,1u)){u32 a=zd(i),b=nW(a,0x00200000u);if(!a1(A9(a),A9(b))){return 0u;}if(a==b){return 0u;}for(u32 j=add32(i,1u);j<16u;j=add32(j,1u)){u32 aj=zd(j),bj=nW(aj,0x00200000u);if(o1(o1((u1)(a==aj),(u1)(a==bj)),o1((u1)(b==aj),(u1)(b==bj)))){return 0u;}}}return 1u;}
uz void v86_startup_init(void){I3=o4(V86_CORE_W14);JJ=o4(V86_CORE_W15);CA=nW(nW(add32(nW(nW(V86_CORE_E9,V86_CORE_A5),V86_CORE_A5),o7(V86_CORE_A4)),oJ(V86_CORE_E8)),0x12835b01u);EN=nW(nW(V86_CORE_A7,o7(V86_CORE_A6)),oN(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));HO=nW(V86_CORE_A6,o7(V86_CORE_A5));Pj=nW(nW(nW(nW(V86_CORE_E11,V86_CORE_A7),oJ(V86_CORE_E10)),oq(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);DC=nW(Pj,EN);DK=add32(o4(V86_CORE_G16),DC);HT=nW(nW(nW(V86_CORE_E10,V86_CORE_A6),oJ(V86_CORE_E9)),0x243185beu);N3=nW(V86_CORE_G17,JJ);Cy=add32(nW(V86_CORE_G16,I3),0x428a2f98u);AO=nW(nW(0x71374491u,CA),V86_F0_TWIN_0);uW=add32((u32)pz.w2,0x81c2c92eu);ve=add32((u32)pz.w0,0x81c2c92eu);u64 m0=0ULL,m1=0ULL,m2=0ULL,m3=0ULL,m4=0ULL,m5=0ULL;for(u32 ln=0u;ln<64u;ln=add32(ln,1u)){if(!((ln>>0)&1)){m0|=(1ULL<<ln);}if(!((ln>>1)&1)){m1|=(1ULL<<ln);}if(!((ln>>2)&1)){m2|=(1ULL<<ln);}if(!((ln>>3)&1)){m3|=(1ULL<<ln);}if(!((ln>>4)&1)){m4|=(1ULL<<ln);}if(!((ln>>5)&1)){m5|=(1ULL<<ln);}}DL=m0;y3=m1;x2=m2;vO=m3;vU=m4;vW=m5;t_=oJ(V86_S18_E17);uo=oq(V86_S18_E17,V86_S18_E16,vM);qs=0u;oY=0u;Ex=h939_verify_advice();}uz int v86_run_online_window(void){qC=0u;qM CV_CUR;wC CV_B0_CUR;u32 CUR_CV_CX0_F0;u1 CUR_CV_FLIP30;r3=0u;rD=0u;rC=0u;rz=0u;tq=0u;rE=0u;rB=0u;yB=0u;pA(PUSH);rZ(BM);rZ(RU4S2);pA(D19);pA(F9);pA(CLAW);rZ(FIN25);rZ(FIN29);pA(S2Y);pA(F10PRE);pA(S3LANE);pA(S3MASK_LO);pA(S3MASK);
#ifdef V86_ENABLE_STATS
zV=(v86_stats_t){0};
#endif
qr=0u;og=0u;H7_0_L1_B0=H7_0_L1_B1=H7_0_BK_MASK=H7_1_L1_B0=H7_1_L1_B1=H7_1_BK_MASK=H7_2_L1_B0=H7_2_L1_B1=H7_2_BK_MASK=H7_3_L1_B0=H7_3_L1_B1=H7_3_BK_MASK=H7_4_L1_B0=H7_4_L1_B1=H7_4_BK_MASK=H7_5_L1_B0=H7_5_L1_B1=H7_5_BK_MASK=0u;u256_t wA,Gi;independent_uniform_random256(&wA);independent_uniform_random256(&Gi);uS(wA,Gi);W15_BASE=(u32)(Gi.w3>>32);for(u32 batch=0u;batch<(V86_W_CV_WIN>>8);batch=add32(batch,1u)){u32 base_cvi=batch<<8u;t6=base_cvi;u32 WG=add32(W15_BASE,base_cvi);for(u8 slot=0u;;slot=KP(slot)){u32 pu=MQ(WG,slot);u256_t pO=tT(pu);CV_CUR.qN=(u32)pO.w0;CV_CUR.sS=(u32)(pO.w0>>32);CV_CUR.v8=(u32)pO.w1;CV_B0_CUR.D1=(u32)(pO.w1>>32);CV_CUR.rW=(u32)pO.w2;CV_CUR.cv5=(u32)(pO.w2>>32);CV_B0_CUR.yC=(u32)pO.w3;CV_B0_CUR.EW=(u32)(pO.w3>>32);u32 Xd=add32(o7(CV_CUR.qN),oN(CV_CUR.qN,CV_CUR.sS,CV_CUR.v8));CV_CUR.ce0=nW(CV_B0_CUR.D1,Xd);CV_CUR.c9=add32(add32(add32(add32(Cy,CV_B0_CUR.EW),oJ(CV_CUR.rW)),oq(CV_CUR.rW,CV_CUR.cv5,CV_B0_CUR.yC)),Xd);CV_CUR.ch0=nW(Jh(CV_B0_CUR.yC),0x71374490u);CUR_CV_CX0_F0=add32(add32(CV_CUR.c9,CV_B0_CUR.yC),AO);CV_CUR.z_=0u;STORE_CV_SLOT_CONST(slot,CV_CUR,CV_B0_CUR);u32 c01=o2(CV_CUR.qN,CV_CUR.sS),ca1=qv(CV_CUR.qN,CV_CUR.sS),c45=o2(CV_CUR.rW,CV_CUR.cv5);CUR_CV_FLIP30=not1(x1((u1)((c01>>30)&1),(u1)((c45>>30)&1)));u1 yD=a1(a1((u1)((CV_CUR.c9>>10)&1),(u1)((CV_CUR.c9>>11)&1)),(u1)((CV_CUR.c9>>12)&1));u8 a10b=(u8)((CV_CUR.c9>>10)&0xfu);u1 Ro=a1(a1((u1)(a10b&1),(u1)((a10b>>1)&1)),a1((u1)((a10b>>2)&1),(u1)((a10b>>3)&1)));u8 S10s=PA(a10b,(u8)((CV_CUR.ce0>>10)&0xfu));u1 EE=a1(a1((u1)((CV_CUR.c9>>19)&1),(u1)((CV_CUR.c9>>20)&1)),(u1)((CV_CUR.c9>>21)&1));u16 Sh=MU((u16)((CV_CUR.c9>>19)&0x7ffu),(u16)((CV_CUR.ce0>>19)&0x7ffu));u8 lo6=(u8)(Sh&0x3fu),tt=(u8)((Sh>>6)&0x1fu);u1 N2=a1((u1)((CV_CUR.c9>>18)&1),(u1)((CV_CUR.c9>>17)&1));u1 Do=a1(a1((u1)((lo6>>1)&1),(u1)((lo6>>2)&1)),a1(a1((u1)((lo6>>3)&1),(u1)((lo6>>4)&1)),(u1)((lo6>>5)&1)));u1 Rf=o1(a1(Do,(u1)(lo6&1)),a1(N2,a1(Do,not1((u1)(lo6&1)))));u1 slw=o1(o1(yD,Ro),o1(a1(EE,N2),Rf));if(slw){if(r3>=V86_CAP_S1_SLW){od(cap_aborts);return V86_CAP_ABORT;}r3=add32(r3,1u);od(s1_slow);sY(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,yD,Ro,S10s,EE,Do,lo6,tt);}else{tj(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,S10s,tt);}od(cvs_run);if(push_s1_10a_all8(c01,ca1,c45,CV_CUR.ce0,CV_CUR.cv5,CV_CUR.c9,CUR_CV_CX0_F0,CUR_CV_FLIP30,slot)){return(int)oP(qC,(u32)V86_FOUND,(u32)V86_CAP_ABORT);}if(IC(slot))break;}if(r7()){return(int)oP(qC,(u32)V86_FOUND,(u32)V86_CAP_ABORT);}}return V86_NOT_FOUND;}
static void store_u32_be(uint8_t*tZ,u32 v){tZ[0]=(uint8_t)(v>>24);tZ[1]=(uint8_t)(v>>16);tZ[2]=(uint8_t)(v>>8);tZ[3]=(uint8_t)(v);}
static void store_u256_be(uint8_t*tZ,u256_t w){store_u32_be(tZ+0,(u32)(w.w0));store_u32_be(tZ+4,(u32)(w.w0>>32));store_u32_be(tZ+8,(u32)(w.w1));store_u32_be(tZ+12,(u32)(w.w1>>32));store_u32_be(tZ+16,(u32)(w.w2));store_u32_be(tZ+20,(u32)(w.w2>>32));store_u32_be(tZ+24,(u32)(w.w3));store_u32_be(tZ+28,(u32)(w.w3>>32));}uz int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]){v86_startup_init();u256_t UD=K_();while(uorder256_lt(UD,Ki)){int rc=v86_run_online_window();if(rc==V86_FOUND){store_u256_be(out_m0+0,Dn);store_u256_be(out_m0+32,Cz);store_u256_be(out_m0+64,BK);store_u256_be(out_m0+96,DT);store_u256_be(out_m1+0,Ce);store_u256_be(out_m1+32,BF);store_u256_be(out_m1+64,Cc);store_u256_be(out_m1+96,BS);return V86_FOUND;}UD=S4(UD,1ULL);}return V86_NOT_FOUND;}
#ifdef V86_ENABLE_STATS
uz void v86_get_stats(v86_stats_t*out){if(out){*out=zV;}}
#endif
```
## Appendix B. Unified ELF Glue & Exhibited Control Circuits (`h939_appB.c`)
- Bytes: `2,642` | SHA-256: `891637cc96f24877bc121694b370a8acb43232636d2173f870f6725b0c0ebcd8`
```c
/* Appendix B: Unified ELF Glue & Exhibited Direct-Component Control Circuits (H939 Hit7_EL8SWAP Arm-C P=16) */
#include <stdint.h>
typedef uint64_t u64;typedef uint8_t u8;
extern u64 V86_ADV_MEM64[24];
extern int v86_find_sha256_r39_collision(u8 out_m0[128],u8 out_m1[128]);
int qh(u8 out_m0[128],u8 out_m1[128]){return v86_find_sha256_r39_collision(out_m0,out_m1);}

/* 1. cfg_1hot_online: 1 NOT + 2 AND + 1 OR = 4 <= 5 gates/decision (+1 conservative merge margin). */
static inline u8 cfg_decision_cell_5g(u8 qK,u8 cond,u8 *aeR,u8 *acI,u8 m_a,u8 m_b){
 *aeR =(u8)(qK & cond);
 *acI =(u8)(qK &(u8)(cond ^ 1u));
 return(u8)(m_a | m_b);
}

/* 2. cfg_scalar_wemux_online: 1 XOR + 1 AND + 1 XOR = 3 gates/bit exact 2:1 mux. */
static inline u8 wemux_bit_3g(u8 we,u8 nw,u8 old){
 return(u8)(old ^(we &(u8)(nw ^ old)));
}

/* 3. call_frame_mux_online: g_call(K_f, w_arg, w_ret) = 3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f exact. */
static inline u8 vk(u8 ab2,u8 Wi,u8 wV){
 return(u8)(wV ^(ab2 &(u8)(Wi ^ wV)));
}
static inline u8 qL(const u8 *cs,const u8 *args,u8 kf){
 u8 wV = args[0];
 for(u8 i = 1u;i < kf;i++)wV = vk(cs[i],args[i],wV);
 return wV;
}
static inline u8 qx(u8 x){return(u8)(x & x);}
static inline void v4(const u8 *cs,u8 kf,u8 z_,u8 *PB,u8 *UV,u8 *PC){
 u8 en = cs[0];
 for(u8 i = 1u;i < kf;i++)en =(u8)(en | cs[i]);
 u8 nd =(u8)(z_ ^ 1u);
 *PB = en;
 for(u8 i = 0u;i < kf;i++){UV[i]=(u8)(cs[i]& z_);PC[i]=(u8)(cs[i]& nd);}
}

int h939_ctrl_circuit_selftest(void){
 u8 te = 0,fe = 0,cs[8],args[8],Yu[8],Tf[8],ce = 0;
 for(u8 m = 0;m < 16u;m++){
  u8 c =(u8)(m & 1u),b =(u8)((m >> 1)& 1u),a =(u8)((m >> 2)& 1u),d =(u8)((m >> 3)& 1u);
  if(cfg_decision_cell_5g(c,b,&te,&fe,a,d)!=(u8)(a | d)|| te !=(u8)(c & b)|| fe !=(u8)(c &(u8)(b ^ 1u)))return 1;
}
 for(u8 m = 0;m < 8u;m++){
  u8 we =(u8)(m & 1u),nw =(u8)((m >> 1)& 1u),ol =(u8)((m >> 2)& 1u);
  if(wemux_bit_3g(we,nw,ol)!=(we ? nw : ol))return 2;
}
 if(qx(0u)!= 0u || qx(1u)!= 1u)return 3;
 const u8 kfs[3]={2u,4u,8u};
 for(u8 ki = 0;ki < 3u;ki++){
  u8 kf = kfs[ki];
  for(u8 Ar = 0;Ar <= kf;Ar++){
   for(u8 i = 0;i < kf;i++)cs[i]=(Ar < kf && i == Ar)? 1u : 0u;
   if(Ar < kf){
    for(u8 MM = 0;MM < kf;MM++){
     for(u8 i = 0;i < kf;i++)args[i]=(i == MM)? 1u : 0u;
     if(qL(cs,args,kf)!= args[Ar])return 4;
     for(u8 i = 0;i < kf;i++)args[i]=(u8)(args[i]^ 1u);
     if(qL(cs,args,kf)!= args[Ar])return 5;
}
}
   for(u8 dn = 0;dn < 2u;dn++){
    v4(cs,kf,dn,&ce,Yu,Tf);
    if(ce !=(Ar < kf ? 1u : 0u))return 6;
    for(u8 i = 0;i < kf;i++){
     if(Yu[i]!=(u8)(cs[i]& dn)|| Tf[i]!=(u8)(cs[i]&(u8)(dn ^ 1u)))return 7;
}
}
}
}
 return(V86_ADV_MEM64[0]!= 0ULL)? 0 : 8;
}
```
## Appendix C. Exhibited Counter-Bounded Advice Discovery & Verifier (`h939_appC_compact.c`)
- Bytes: `41,929` | SHA-256: `4c8257dd6d0e35b98abb16eef8f5fe181b8219092f53b65c50832e9767304d03`
```c
/* Appendix C: H939 Hit7_EL8SWAP Arm-C P=16 counter-bounded discovery & verifier (CD=2^50). */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;
typedef u8 b1;typedef u16 b2;typedef u32 q4;typedef u64 q8;
typedef struct{q8 hi,lo;}ql;
#define CAP_DISC_STEPS (1ULL<<50)
#define CD CAP_DISC_STEPS
#define D zb
#define F(i,n) for(q4 i=0;i<(n);i++)
#define B(x,k)(((x)>>(k))&1u)
#define CHG(s,c) do{if(!d_chg((s),(c)))return 0;}while(0)
#define akR(s,c) do{if(!d_chg((s),(c)))return 0;}while(0)
#define CK(s) if(*(s)>=CD)return 0
#define C do{if(!d_chg1(sp))return 0;}while(0)
#define U do{if(!d_chg1(sp))return 0;}while(0)
#define CV(s) do{if(!d_chg1(s))return 20;}while(0)
#define Z static
#define NI static __attribute__((noinline))
#define I static inline
#define R return
#define W while
#define G continue
#define FE(f,d,s) F(_w,2)for(q8 _v=(f).w[_w]&(_w?~(1ULL<<63):~0ULL);_v;_v&=_v-1){if(!d_chg1((s)))return 0;q4 d=(_w<<6)+ad2(_v);
#define RR(x,n)(((x)>>(n))|((x)<<(32u-(n))))
#define S0(x)(RR(x,2)^RR(x,13)^RR(x,22))
#define S1(x)(RR(x,6)^RR(x,11)^RR(x,25))
#define s0(x)(RR(x,7)^RR(x,18)^((x)>>3))
#define s1(x)(RR(x,17)^RR(x,19)^((x)>>10))
#define SQ(x,q)((q)?S1(x):S0(x))
#define CH(x,y,z)(((x)&(y))^((~(x))&(z)))
#define MJ(x,y,z)(((x)&(y))^((x)&(z))^((y)&(z)))
#define HI 0x80000000u
#define H4 0x18u
#define HD 0x80000040u
#define H9 0x100040u
#define HE 0x01186a41u
#define HV 0x82040u
#define HA 0x06020000u
#define wI 16u
#define ug 0x00200000u
#define vY 0x01084801u
#define tz 0xfef7c801u
#define Jy 0xf9fe0000u
#define AB 0xffffe200u
#define As 0x2013fe40u
#define Ks 0xe0040000u
#define rM 0x0fc19dc6u
extern u64 V86_ADV_MEM64[24];
#define VA V86_ADV_MEM64
extern int qh(u8 m0[128],u8 m1[128]);
u32 tC[wI]={0xf8000c8cu,0xf77ffc8eu,0xff80008eu,0x0000108cu,0xf8000c88u,0xf77ffc72u,0xf7800c86u,0xf7800c8au,0xf7fffc74u,0xf7fffc80u,0xf7fffc84u,0xf8000c78u,0xf77ffc82u,0xf7800c7au,0xf77ffc7eu,0xf7800c76u};
Z const q4 CO[19]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u};
I ql JK(void){ql r={0,0};R r;}
I ql xF(ql a,ql b){ql r;r.lo=a.lo+b.lo;r.hi=a.hi+b.hi+(r.lo<a.lo);R r;}
I ql G8(q8 a,q8 b){
q8 a0=a&0xffffffffULL,a1=a>>32,b0=b&0xffffffffULL,b1=b>>32;
q8 EF=a0*b0,p01=a0*b1,yD=a1*b0,Nt=a1*b1;
q8 mid=(EF>>32)+(p01&0xffffffffULL)+(yD&0xffffffffULL);
ql r;r.lo=(EF&0xffffffffULL)|(mid<<32);r.hi=Nt+(p01>>32)+(yD>>32)+(mid>>32);R r;
}
I int xG(ql a,ql b){R a.hi!=b.hi?(a.hi>b.hi?1:-1):(a.lo!=b.lo?(a.lo>b.lo?1:-1):0);}
I ql Ek(ql a,ql b){R xG(a,b)<=0?a:b;}
NI int d_chg(q8*s,q8 c){if(*s>CD||c>CD-*s){*s=CD;R 0;}*s+=c;R 1;}
NI int d_chg1(q8*s){R d_chg(s,1);}
I q4 dc(q4 x,q4 dx,q4 y,q4 dy,q4 z,q4 dz){q4 a=x+dx,b=y+dy,c=z+dz;R CH(a,b,c)-CH(x,y,z);}
I q4 dm(q4 x,q4 dx,q4 y,q4 dy,q4 z,q4 dz){q4 a=x+dx,b=y+dy,c=z+dz;R MJ(a,b,c)-MJ(x,y,z);}
I q4 pa(q4 e,q4 a,q4 a1,q4 a2,q4 a3){R e-(a-S0(a1)-MJ(a1,a2,a3));}
I q4 pr(q4 x){x^=x>>16;x^=x>>8;x^=x>>4;R(0x6996u>>(x&15u))&1u;}
I q4 mb(q4 x){q4 r=0;if(x>>16){x>>=16;r+=16;}if(x>>8){x>>=8;r+=8;}if(x>>4){x>>=4;r+=4;}if(x>>2){x>>=2;r+=2;}R r+(x>>1);}
I q4 cz(q4 x){R mb(x&(0u-x));}
I q4 pp(q4 x){x-=(x>>1)&0x55555555u;x=(x&0x33333333u)+((x>>2)&0x33333333u);x=(x+(x>>4))&0x0f0f0f0fu;x+=x>>8;R(x+(x>>16))&63u;}
I q4 ad2(q8 x){q8 l=x&(0ULL-x);R(l>>32)?32u+mb((q4)(l>>32)):mb((q4)l);}
I int ck(q4 x,q4 dx,q4 xx,q4 ds,int q){q4 p=x+dx;R(x^p)==xx&&SQ(p,q)-SQ(x,q)==ds;}
I q4 sm(q4 x,q4 m){q4 v=0,k=0;F(b,32)if(B(x,b)){v=B(m,k)?v-(1u<<b):v+(1u<<b);k++;}R v;}
I q4 Sm(q4 d){q4 h=d&0x7fffffffu;R h==0x40017cc1u?600:h==0x3ffe8341u?512:(h==0x400184c1u||h==0x400284c1u)?345:h==0x40027cc1u?344:(h==0x3ffd8341u||h==0x3ffe7b41u||h==0x3ffd7b41u)?256:0;}
I q4 B9(q4 w,q4 dw){q4 p=w+dw;R Sm(s0(p)-s0(w));}
I q4 Cr(b1 f,q4 e){R !f?0u:(f==1u?e:(e^1u));}
typedef struct{b1 c[32],b[33],w[33];q4 x[33];int s;}O6;
typedef struct{b1 c[32],cs[33];q4 v[33];int s;}Hd;
typedef struct{O6 e;q4 x,si;int h;}LT;
typedef struct{q4 v[33];b1 c[32],b[33];int s;}Pg;
typedef struct{q4 a[33],b[33];b1 c[32],br[33];int s;}OI;
typedef struct{q8 w[2];}L;
#define LC(a)((b1)((a).w[1]>>63))
#define Na (1ULL<<63)
typedef struct{q4 m[32],bk,bu;L r[32],v[30],k[12];b1 nc;}Y;
typedef struct{L a[96],b[96],c[32][11],u[2][32];Y e,t;q8 o[64];b2 d[16][16],z[64];q4 h[64],k_[32],q[13],na,bv,mm;b1 l[16],g[96],p[13];}s3b_t;
typedef struct{q4 e10[256],e13[256],yi[256],e11[64],e12[64],ws[3][64],as[3][64],es[3][64],i3[256],i7[256],i6[256],iw[256];LT wc[15];Hd mc[6];q4 E0[32],A0[32],am[3][32],em[4][32];b1 E1[32],E2[32],A1[32],A2[32],ar[3][32],ah[3][32],er[4][32],eh[4][32];}uB;
typedef struct{q4 pm,pv,xe;}xQ;
typedef struct{b1 i9,i0;q8 r;}acA;
#define ry 640u
typedef struct{b2 hk[2][ry];q8 hw[2][ry];q4 hn[2];xQ s9[200],s0[112];b1 l9[8];q4 Yx,ZA,Kc,Dm;acA nz[80];ql tI[144];q4 vE[144];q4 uj;b1 nx[32][16][2];b1 st0[16];q4 Cn;b1 e20[32],e21[32],xm0[32],xm1[32],ym1[32],d20[32],d21[32],dx9[32],dx0[32];}xB;
typedef struct{union{s3b_t s3b;uB cs;xB p5;}u;q4 Wo[4],V9[4],WX[4],WR[4],WU[4],BZ[4],Rq[2],WL[2],BW[2],dW[18],f9,dA[19],xA[19],dE[19],xE[19],pV[19],pH[19],wQ[19],vP[19],dm[6],pm[32],Q[64],rw[32],vc[32],A[18],E_[18],W_[18],wb,wm,wsb,f0,TP,Rr;b1 q_[32],h_[32],R_[64];q8 adv[24];}zb;
_Static_assert(sizeof(zb)<=24u*1024u,"DISC_MEM<=24KiB");
_Static_assert(sizeof(s3b_t)%8u==0u,"s3b_t%8");
Z int nex(q4 d,q4 mw,O6*c,q4*xo,q8*sp){
C;int b;if(!c->s){c->s=1;c->b[0]=c->w[0]=0;c->x[0]=0;b=0;F(i,32)c->c[i]=0;}else{b=31;W(b>=0&&(B(d,(q4)b)==c->b[b]||c->c[b])){C;b--;}if(b<0)R 0;c->c[b]++;}
W(b>=0){C;if(b==32){*xo=c->x[32];R 1;}q4 u=(q4)b;
if(B(d,u)==c->b[b]){c->b[b+1]=c->b[b];c->w[b+1]=c->w[b];c->x[b+1]=c->x[b];if(b<31)c->c[b+1]=0;b++;}
else if(c->w[b]<mw&&c->c[b]<2){c->w[b+1]=(b1)(c->w[b]+1);c->b[b+1]=c->c[b];c->x[b+1]=c->x[b]|(1u<<u);if(b<31)c->c[b+1]=0;b++;}
else{b--;W(b>=0&&(B(d,(q4)b)==c->b[b]||c->c[b])){C;b--;}if(b>=0)c->c[b]++;}}R 0;
}
Z int V4(q4 C0,q4 mm,q4 mc,Hd*c,q4*vo,q8*sp){
C;int b;if(!c->s){c->s=1;c->v[0]=0;c->cs[0]=2;F(i,32)c->c[i]=0;b=0;}else b=31;
W(b>=0){C;if(b==32){*vo=c->v[32];R 1;}q4 u=(q4)b;if(c->c[b]>=(B(mm,u)?3:1)){c->c[b]=0;b--;G;}
int uv=(int)c->c[b]++,cb=(int)B(C0,u),vh=B(mc,u)?1:0;if(uv==2)uv=-1;b1 RO=0,cs=c->cs[b];
for(int ci=-1;ci<=1;ci++)if(B(cs,(q4)(ci+1)))for(int vv=-vh;vv<=vh;vv++){int s=uv+vv+ci-cb;if(!(s&1)){int nc=s>>1;if(nc>=-1&&nc<=1)RO|=(b1)(1u<<(nc+1));}}
if(!RO)G;
c->v[b+1]=uv==1?c->v[b]+(1u<<u):uv==-1?c->v[b]-(1u<<u):c->v[b];c->cs[b+1]=RO;if(b<31)c->c[b+1]=0;b++;}R 0;
}
Z int vV(D*m,q4 dx,q4 xx,int q,q4 dl,q4 pm[32],b1 r[32],b1 h[32],q8*sp){
C;q4 n=0,c=xx^dx,cy=SQ(xx,q)^dl;F(b,31){C;if(B(dx,b)!=B(c,b)){m->Q[n]=1u<<b;m->R_[n++]=(b1)B(c,b+1);}}
F(b,32){C;m->rw[b]=pm[b]=0;r[b]=h[b]=0;}F(j,32){C;q4 v=SQ(1u<<j,q);F(b,32){C;if(B(v,b))m->rw[b]|=1u<<j;}}
F(b,31){C;if(B(dl,b)!=B(cy,b)){m->Q[n]=m->rw[b];m->R_[n++]=(b1)B(cy,b+1);}}
F(i,n){C;q4 mv=m->Q[i];b1 rv=m->R_[i];W(mv){C;q4 hi=mb(mv);if(h[hi]){mv^=pm[hi];rv^=r[hi];}else{pm[hi]=mv;r[hi]=rv;h[hi]=1;break;}}if(!mv&&rv)R 0;}R 1;
}
Z q4 Nn(q4 pm[32],b1 r[32],const b1 h[32],q4*bo,q4 vc[32],q8*sp){
U;F(hi,32){U;if(h[hi])F(h2,32){U;if(h2!=hi&&h[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];r[h2]^=r[hi];}}}
q4 bs=0,nf=0;F(hi,32)if(h[hi]&&r[hi])bs|=1u<<hi;
F(fb,32){U;if(!h[fb]){q4 v=1u<<fb;F(hi,32)if(h[hi]&&B(pm[hi],fb))v|=1u<<hi;vc[nf++]=v;}}*bo=bs;R nf;
}
Z q4 Tj(D*m,q4 dx,q4 xx,int q,q4 dl,q4 o[],q4 mx,q8*sp){
if(!vV(m,dx,xx,q,dl,m->pm,m->q_,m->h_,sp))R 0;
q4 bs=0,nf=Nn(m->pm,m->q_,m->h_,&bs,m->vc,sp),ct=1,n=0;o[0]=bs;
F(k,nf){U;if(ct*2>mx)R 0;F(i,ct){U;o[ct+i]=o[i]^m->vc[k];}ct<<=1;}
F(i,ct){U;if(ck(o[i],dx,xx,dl,q))o[n++]=o[i];}R n;
}
Z int XZ(D*m,q4 d,q4 x,int q,q4 lm,q4 KX,q4*io,q4*o,q8*sp){C;q4 xs=SQ(x,q),k=pp(xs);if(k>22)R 0;W(*io<(1u<<k)){C;q4 ds=sm(xs,(*io)++);if((ds&lm)==KX&&vV(m,d,x,q,ds,m->pm,m->q_,m->h_,sp)){*o=ds;R 1;}}R 0;}
Z int nws(D*m,q4 d,q4 mw,int q,q4 lm,q4 KX,LT*w,q4*xo,q4*o,q8*sp){for(;;){C;if(w->h&&XZ(m,d,w->x,q,lm,KX,&w->si,o,sp)){*xo=w->x;R 1;}if(!nex(d,mw,&w->e,&w->x,sp)){w->h=0;R 0;}w->h=1;w->si=0;}}
Z q4 PY(D*m,int iz,q4 dv,q4 xv,q4 dl,q4 a,q4 da,q4 b_,q4 db,q4 tg,Pg*c,q4*o,q4 mx,q8*sp){
if(!iz&&!vV(m,dv,xv,1,dl,m->pm,m->q_,m->h_,sp))R 0;
const q4*pm=iz?m->u.cs.E0:m->pm;const b1*pr_=iz?m->u.cs.E1:m->q_,*ph=iz?m->u.cs.E2:m->h_;
q4 ap=a+da,bp=b_+db,n=0;int b;if(!iz||!c->s){c->s=1;c->v[0]=0;c->b[0]=0;F(i,32)c->c[i]=0;b=0;}else b=31;
W(b>=0&&(iz||n<mx)){U;if(b==32){q4 w=c->v[32];if(ck(w,dv,xv,dl,1)&&(iz?dc(a,da,b_,db,w,dv):dc(w,dv,a,da,b_,db))==tg){o[n++]=w;if(iz)R 1;}b--;G;}
if(c->c[b]>=2){c->c[b]=0;b--;G;}q4 u=(q4)b,vb=c->c[b]++,nv=c->v[b]|(vb<<u);if(ph[b]&&pr(nv&pm[b])!=pr_[b])G;
int df=(iz?((int)(B(ap,u)?B(bp,u):(vb^B(xv,u)))-(int)(B(a,u)?B(b_,u):vb)):((int)B((vb^B(xv,u))?ap:bp,u)-(int)B(vb?a:b_,u)))-(int)c->b[b];
if((q4)(df&1)!=B(tg,u))G;
c->v[b+1]=nv;c->b[b+1]=(b1)(df<0);if(b<31)c->c[b+1]=0;b++;}R n;
}
Z int NV(const D*m,q4 a3,q4 a2,q4 a9,q4 M2,OI*c,q4*o0,q4*o1,q8*sp){
C;const uB*S=&m->u.cs;q4 p3=a3+m->dA[13],p9=a9+m->dA[9];int b;
if(!c->s){c->s=1;c->a[0]=c->b[0]=0;c->br[0]=0;F(i,32)c->c[i]=0;b=0;}else b=31;
W(b>=0){C;if(b==32){if(ck(c->a[32],m->dA[10],m->xA[10],m->pV[10],0)){*o0=c->a[32];*o1=c->b[32];R 1;}b--;G;}
if(c->c[b]>=4){c->c[b]=0;b--;G;}q4 u=(q4)b,ab=c->c[b]++,t0=ab&1,t1=ab>>1,Iv=c->a[b]|(t0<<u);
if(S->A2[b]&&pr(Iv&S->A0[b])!=S->A1[b])G;
q4 Xm=t0^B(m->xA[10],u),t2=B(a2,u),Xz=t2^B(m->xA[12],u),bm=B(M2,u);if(MJ(t2,t1,t0)!=bm)G;
int d2=(int)MJ(t1,Xm,B(p9,u))-(int)MJ(t1,t0,B(a9,u))-(int)B(c->br[b],0),d3=(int)MJ(Xz,t1,Xm)-(int)bm-(int)B(c->br[b],1),d4=(int)MJ(B(p3,u),Xz,t1)-(int)MJ(B(a3,u),t2,t1)-(int)B(c->br[b],2);
if((q4)(d2&1)!=B(m->vP[12],u)||(q4)(d3&1)!=B(m->vP[13],u)||(q4)(d4&1)!=B(m->vP[14],u))G;
c->a[b+1]=Iv;c->b[b+1]=c->b[b]|(t1<<u);c->br[b+1]=(b1)((d2<0)|((d3<0)<<1)|((d4<0)<<2));if(b<31)c->c[b+1]=0;b++;}R 0;
}
Z q4 OZ(D*m,q4 r,q8*sp){
U;uB*S=&m->u.cs;q4 *A=m->A,*E_=m->E_,*dA=m->dA,*dE=m->dE,A1=A[r-1],A2=A[r-2],A3=A[r-3],E1=E_[r-1],E2=E_[r-2],E3=E_[r-3];
q4 t1=E_[r-4]+S1(E1)+CH(E1,E2,E3)+CO[r],ba=t1+S0(A1)+MJ(A1,A2,A3),be=A[r-4]+t1;
if(r<17&&(dc(E1,dE[r-1],E2,dE[r-2],E3,dE[r-3])!=m->wQ[r]||dm(A1,dA[r-1],A2,dA[r-2],A3,dA[r-3])!=m->vP[r]))R 0;
q4 PZ=A1+dA[r-1],RW=A2+dA[r-2],NZ=E1+dE[r-1],Zu=E2+dE[r-2],ix=r-14,ns=0,ab0=H9-dA[15]-dE[15],wl[33];
b1 c[32],ca[33],ce[33],cc[33],cm[33],c9[33];F(i,32)c[i]=0;
wl[0]=0;ca[0]=ce[0]=cc[0]=cm[0]=c9[0]=0;int b=0;
W(b>=0&&(r==17||ns<64)){U;if(b==32){q4 wv=wl[32],ar=ba+wv,er=be+wv,wp=wv+m->dW[r];
if(ck(er,dE[r],m->xE[r],m->pH[r],1)){
if(r<17){if(ck(ar,dA[r],m->xA[r],m->pV[r],0)&&(r!=16||s1(wp)-s1(wv)==0u-m->dW[11])){S->ws[ix][ns]=wv;S->as[ix][ns]=ar;S->es[ix][ns]=er;ns++;}}
else if(s1(wp)-s1(wv)==0u-m->dW[12]&&!((ar^A1)&HA)){q4 Vw=er+dE[17],dt1=dE[14]+S1(Vw)-S1(er)+CH(Vw,NZ,Zu)-CH(er,E1,E2);
if(!(dA[14]+dt1)&&dt1+MJ(ar,PZ,RW)-MJ(ar,A1,A2)==HI&&dA[15]+dE[15]+CH(HV,Vw,NZ)-CH(HV,er,E1)==H9){
m->W_[17]=wv;A[17]=ar;E_[17]=er;q4 t8=E_[14]+S1(er)+CH(er,E1,E2)+CO[18];m->TP=A[14]+t8;m->Rr=t8+S0(ar)+MJ(ar,A1,A2);R 1;}}}b--;G;}
if(c[b]>=2){c[b]=0;b--;G;}q4 u=(q4)b,wb=c[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);
if((r<17&&S->ah[ix][b]&&pr((ba+nw)&S->am[ix][b])!=S->ar[ix][b])||(S->eh[ix][b]&&pr((be+nw)&S->em[ix][b])!=S->er[ix][b]))G;
q4 eb=se&1,ab=sa&1,ep=eb^B(m->xE[r],u),ap=r<17?(ab^B(m->xA[r],u)):ab;if(r==17&&B(HA,u)&&ab!=B(A1,u))G;
int X6=(int)B(ep?NZ:Zu,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((q4)(X6&1)!=B(m->wQ[r+1],u))G;
int Yn=(int)B(ap?(PZ|RW):(PZ&RW),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];if((q4)(Yn&1)!=B(m->vP[r+1],u))G;
int UN=0;if(r==17){UN=(int)(B(HV,u)?ep:B(NZ,u))-(int)(B(HV,u)?eb:B(E1,u))-(int)c9[b];if((q4)(UN&1)!=B(ab0,u))G;}
wl[b+1]=nw;ca[b+1]=(b1)(sa>>1);ce[b+1]=(b1)(se>>1);cc[b+1]=(b1)(X6<0);cm[b+1]=(b1)(Yn<0);c9[b+1]=(b1)(UN<0);if(b<31)c[b+1]=0;b++;}R ns;
}
Z int s14(D*m,q8*sp){
C;uB*S=&m->u.cs;q4 n4=OZ(m,14,sp);
F(i4,n4){C;m->W_[14]=S->ws[0][i4];m->A[14]=S->as[0][i4];m->E_[14]=S->es[0][i4];q4 n5=OZ(m,15,sp);
F(i5,n5){C;m->W_[15]=S->ws[1][i5];m->A[15]=S->as[1][i5];m->E_[15]=S->es[1][i5];q4 n6=OZ(m,16,sp);
F(i6,n6){C;m->W_[16]=S->ws[2][i6];m->A[16]=S->as[2][i6];m->E_[16]=S->es[2][i6];if(OZ(m,17,sp))R 1;}}}R 0;
}
Z q8 PF(q4 A4,q4 a3,q4 E8,q4 e7,q4 c6,q4 f0,q8*sp){
q8 dp[4]={1,0,0,0};F(b,31){if(!d_chg(sp,1))R 0;q8 nd[4]={0,0,0,0};q4 a4b=B(A4,b),a3b=B(a3,b),e8b=B(E8,b),e7b=B(e7,b),c6b=B(c6,b),fb=B(f0,b);
F(st,4){q8 v=dp[st];if(!v)G;int ce=(int)(st>>1),bf=(int)(st&1);for(int a2=0;a2<2;a2++){int se=a2+(int)c6b+ce,d=(int)MJ(a4b,a3b,(q4)a2)-(e8b?(int)e7b:(se&1))-bf;if((d&1)==(int)fb)nd[((se>>1)<<1)|(d<0)]+=v;}}
F(k,4)dp[k]=nd[k];}R dp[0]+dp[1]+dp[2]+dp[3];
}
Z q4 YG(q4 e9,q4 e8,q4 d9,q4 x9,q4 d_,q8*sp){q4 rv=0,br=0,ep=e9+d9;F(b,32){C;if(B(x9,b)){F(q,2){int df=(int)(B(ep,b)?B(e8,b):q)-(int)(B(e9,b)?B(e8,b):q)-(int)br;if((q4)(df&1)==B(d_,b)){if(q)rv|=1u<<b;br=df<0;break;}}}else br=(-(int)br<0);}R rv;}
Z q4 e7f(uB*S,q4 A4,q4 A5,q4 A6,q4 A7,q4 E8,q4 E9,q4 E10,q4 E11,q4 adk,q4 l0,q4 l1,q4 rm,q4 rv,q4*tw,q8*sp){
q4 eb=A7-S0(A6)-MJ(A6,A5,A4),cb=A6-S0(A5),s9=S1(E9),cw=E11-A7-S1(E10)-CH(E10,E9,E8)-CO[11],fm=~rm&0x7fffffffu,ni=0,sub=0,ne=0;
do{U;if(ne++>=(1u<<21))break;q4 e7=rv|sub,wt=B9(cw-e7,adk);
if(wt){q4 a3=e7-eb,c6=cb-MJ(A5,A4,a3),l=((E10-A6-c6-s9-CH(E9,E8,e7)-CO[10])&0x7ffu);
if((l==l0||l==l1)&&ni<256){S->i3[ni]=a3;S->i7[ni]=e7;S->i6[ni]=c6;S->iw[ni++]=wt;*tw+=wt;}}sub=(sub-fm)&fm;}W(sub);R ni;
}
Z q8 Q2(const uB*S,q4 A4,q4 E8,q4 ni,q4 f0,q8*sp){q8 sc=0;F(i,ni){U;q8 fc=PF(A4,S->i3[i],E8,S->i7[i],S->i6[i],f0,sp);if(*sp>=CD)R 0;sc+=(fc>>10)*S->iw[i];}R sc;}
Z q4 el8(D*m,q4 rm,q4 rv,q8*sp){
U;q4 XO=B9(m->wb,m->dW[11]),mw1=B9(m->wb|m->wsb,m->dW[11]);if(!m->wm||!XO||!mw1)R 0;
uB*S=&m->u.cs;q4 *A=m->A,*E_=m->E_,tw=0,ni=e7f(S,A[4],A[5],A[6],A[7],E_[8],E_[9],E_[10],E_[11],m->dW[11],0x28fu,0x26fu,rm,rv,&tw,sp);
if(tw<XO*4||!ni)R 0;
q8 bs=0;q4 bf=0;
F(fi,1024){U;q4 f0=(0x76fa0003u+((fi>>6)<<12)+((fi&63u)<<6))&0x7fffffffu;q8 sc=Q2(S,A[4],E_[8],ni,f0,sp);if(*sp>=CD)R 0;if(sc>bs){bs=sc;bf=f0;}}m->f0=bf;R bs>0?1:0;
}
int disc_w11_hint_h930_bounded(u32 dw,u32*bo,u32*mo,u32*so,u64*sp){
CHG(sp,1);for(q4 i=1;i<(1u<<23);i++){C;q4 w0=i*0x9e3779b9u;if(!B9(w0,dw))G;
q4 wp=w0+dw,s0w=s0(w0),d0=s0(wp)-s0w,dx=wp^w0,wf=(dw^(dx^dw))&0x7fffffffu,sx=s0(dx),sf=0,fm=0;
F(b,32){C;if(B(sx,b)&&!Sm(B(s0w,b)?d0+(2u<<b):d0-(2u<<b)))sf|=1u<<b;}
F(b,32){C;if(!B(wf,b)&&!(s0(1u<<b)&sf))fm|=1u<<b;}
if(pp(fm)>=12){q4 Fe=fm,bs=w0&~fm,sub=0,ok=1;F(k,32){C;if(pp(Fe)>12)Fe&=Fe-1;}
do{C;if(!B9(bs|sub,dw)){ok=0;break;}sub=(sub-Fe)&Fe;}W(sub);if(ok){*bo=bs;*mo=fm;*so=Fe;R 1;}}}R 0;
}
I L lz(b1 c){L r={{0,((q8)(c&1u))<<63}};R r;}
I L lv(q4 v){L r={{0,0}};r.w[v>>6]=1ULL<<(v&63u);R r;}
I L lx(L a,L b){a.w[0]^=b.w[0];a.w[1]^=b.w[1];R a;}
#define LI(a)(((a).w[0]|((a).w[1]&~Na))==0)
#define LF(a) lx((a),lz(1))
I int lc(L a,L b){q8 a1=a.w[1]&~Na,Zg=b.w[1]&~Na;R a.w[0]!=b.w[0]?(a.w[0]<b.w[0]?-1:1):a1!=Zg?(a1<Zg?-1:1):0;}
Z int cy(Y*d,const Y*a,q8*sp){C;d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;F(i,32){C;d->m[i]=a->m[i];d->r[i]=a->r[i];}F(i,30){C;d->v[i]=a->v[i];}F(i,12){C;d->k[i]=a->k[i];}R 1;}
Z L xO(s3b_t*s,L a,L b,q8*sp){
if(!d_chg(sp,1))R lz(0);
if(LI(a))R LC(a)?b:lz(0);
if(LI(b))R LC(b)?a:lz(0);
int c=lc(a,b);if(!c)R LC(a)==LC(b)?a:lz(0);
if(c>0){L t=a;a=b;b=t;}
F(i,s->na){if(!d_chg(sp,1))R lz(0);if(LC(s->a[i])==LC(a)&&LC(s->b[i])==LC(b)&&!lc(s->a[i],a)&&!lc(s->b[i],b))R lv(s->bv+i);}
if(s->na<96){q4 id=s->na++;s->a[id]=a;s->b[id]=b;R lv(s->bv+id);}R lz(0);
}
#define Jd(s,a,b,p) LF(xO(s,LF(a),LF(b),p))
Z L RD(s3b_t*s,L u,L c,L y,q8*sp){
if(LI(u))R LC(u)?Jd(s,c,y,sp):xO(s,c,y,sp);
if(LI(c))R LC(c)?Jd(s,u,y,sp):xO(s,u,y,sp);
if(LI(y))R LC(y)?Jd(s,u,c,sp):xO(s,u,c,sp);
R !s->mm?lx(y,xO(s,lx(y,u),lx(y,c),sp)):s->mm==1?lx(u,xO(s,lx(u,y),lx(u,c),sp)):lx(c,xO(s,lx(c,y),lx(c,u),sp));
}
Z int vZ(Y*t,q4 m,L r,int ec,q8*sp){C;W(m){C;q4 h=mb(m);if(t->m[h]){m^=t->m[h];r=lx(r,t->r[h]);}else{t->m[h]=m;t->r[h]=r;R 1;}}if(ec&&!(LI(r)&&!LC(r))&&t->nc<12)t->k[t->nc++]=r;R 0;}
Z int Jt(const Y*t,q4 m,L*o,q8*sp){C;L r=lz(0);W(m){C;q4 h=mb(m);if(t->m[h]){m^=t->m[h];r=lx(r,t->r[h]);}else R 0;}*o=r;R 1;}
I L ly(q4 v,q4 yk){R(yk<4&&v==22)?lz((b1)(yk&1)):(yk<4&&v==23)?lz((b1)((yk>>1)&1)):lv(v);}
Z int Bt(s3b_t*s,Y*t,q4 yk,q8*sp){
int ch_=1;for(q4 it=0;it<96&&ch_;it++){C;ch_=0;
for(q4 b=6;b<=29;b++){C;if(!B(t->bk,b))G;if(!B(t->bu,b)){t->bu|=1u<<b;if(vZ(t,s->k_[b]^(1u<<b),lx(ly(b-6,yk),t->v[b]),1,sp))ch_=1;}
if(b<29&&!B(t->bk,b+1)){L y=ly(b-6,yk),uv;
if(B(0x11002400u,b)){t->v[b+1]=Jd(s,y,t->v[b],sp);t->bk|=1u<<(b+1);ch_=1;}
else if(Jt(t,1u<<b,&uv,sp)){t->v[b+1]=RD(s,uv,t->v[b],y,sp);t->bk|=1u<<(b+1);ch_=1;}
else if(Jt(t,s->k_[b],&uv,sp)){t->v[b+1]=RD(s,lx(lx(uv,y),t->v[b]),t->v[b],y,sp);t->bk|=1u<<(b+1);ch_=1;}}}
for(q4 b=7;b<=29;b++){C;if(!B(t->bk,b)){L l;if(Jt(t,s->k_[b]^(1u<<b),&l,sp)){t->v[b]=lx(l,ly(b-6,yk));t->bk|=1u<<b;t->bu|=1u<<b;ch_=1;}}}CK(sp);}R 1;
}
Z int HJ(s3b_t*s,q4*nr,L f,q8*sp){
C;b2 t[16];q4 k=0;FE(f,id,sp)if(k<16)t[k++]=(b2)id;}if(k<2)R 1;
F(i,*nr){C;if(s->l[i]==k){int eq=1;F(j,k)if(s->d[i][j]!=t[j]){eq=0;break;}if(eq)R 1;}}
if(*nr<16){C;F(j,k)s->d[*nr][j]=t[j];s->l[*nr]=(b1)k;(*nr)++;}R 1;
}
Z q4 G_(s3b_t*s,q4 nr,q8 sd,q8*out,q4*Ya,int r4,q8*sp){
q4 xs=0,ng=0;b2 nc=1024;q8 rg=sd*6364136223846793005ULL+1;
if(out)F(i,s->na){U;if((r4||s->g[i])&&ng<64)out[ng++]=((q8)1<<48)|((q8)(s->bv+i)<<32)|((q8)(2*i)<<16)|(2*i+1);}
for(q4 it=0;it<64&&nc<32768;it++){U;F(i,64){U;s->h[i]=s->z[i]=0;}b2 bc=1;q4 bp=0,nt=0;
F(r,nr){U;q4 l=s->l[r];F(i,l){U;for(q4 j=i+1;j<l;j++){U;b2 a=s->d[r][i],b=s->d[r][j];q4 k=a>b?(((q4)b<<16)|a):(((q4)a<<16)|b),h=(k*2654435761u)&63u;
F(p,64){U;if(!s->h[h]||s->h[h]==k)break;h=(h+1u)&63u;}
if(!s->h[h])s->h[h]=k;
b2 c=++s->z[h];if(c>bc){bc=c;bp=k;nt=1;}else if(c==bc&&bc>=2&&sd&&!((rg=rg*6364136223846793005ULL+1)%(++nt)))bp=k;}}}
if(bc<2)break;
b2 Tz=(b2)(bp>>16),pb=(b2)(bp&65535),nv=nc++;if(out&&ng<64)out[ng++]=((q8)2<<48)|((q8)nv<<32)|((q8)Tz<<16)|pb;
xs++;
F(r,nr){U;q4 l=s->l[r];int ha=0,hb=0;F(j,l){U;if(s->d[r][j]==Tz)ha=1;else if(s->d[r][j]==pb)hb=1;}if(!ha||!hb)G;
q4 nl=0;F(j,l){U;if(s->d[r][j]!=Tz&&s->d[r][j]!=pb)s->d[r][nl++]=s->d[r][j];}
s->d[r][nl++]=nv;s->l[r]=(b1)nl;}}
F(r,nr){U;if(s->l[r]>1){xs+=s->l[r]-1;if(out)for(q4 j=1;j<s->l[r]&&ng<64;j++){U;out[ng++]=((q8)2<<48)|((q8)(2048+r)<<32)|((q8)s->d[r][j-1]<<16)|s->d[r][j];}}}
if(Ya)*Ya=ng;
R xs;
}
Z int U5(s3b_t*s,q4 sl,q4 yk,q8*sp){
C;const b1 sb[5]={9,12,19,20,26};q4 nc=0;F(i,s->t.nc)if(nc<11)s->c[sl][nc++]=s->t.k[i];
F(si,5){C;q4 b=sb[si];L y=ly(b-6,yk),p_,uv=lz(0);if(B(0x11002400u,b))p_=Jd(s,y,s->t.v[b],sp);else{Jt(&s->t,1u<<b,&uv,sp);p_=RD(s,uv,s->t.v[b],y,sp);}L df=lx(p_,s->t.v[b+1]);if(!(LI(df)&&!LC(df))&&nc<11)s->c[sl][nc++]=df;CK(sp);}
W(nc<11)s->c[sl][nc++]=lz(0);
R 1;
}
Z int M8(s3b_t*s,q4 bv,q4 mm,q4 bk,q4 rV,q8*sp){
C;const b1 gsw[5]={0,0,0,2,0},gb[5]={6,29,27,27,31};s->bv=bv;s->mm=mm;s->na=0;F(i,32)s->e.m[i]=0;
s->e.bk=bk;s->e.bu=s->e.nc=0;s->e.v[6]=lz(0);F(i,12){vZ(&s->e,s->q[i],lz(s->p[i]),0,sp);CK(sp);}
vZ(&s->e,s->q[12],lv(25),0,sp);if(bv==29)R 1;
if(!Bt(s,&s->e,rV,sp))R 0;
F(bm,32){if(!cy(&s->t,&s->e,sp))R 0;F(d,5){b1 v=(b1)B(bm,d);if(gsw[d]==2){s->t.bk|=1u<<gb[d];s->t.v[gb[d]]=lz(v);}else vZ(&s->t,1u<<gb[d],lz(v),1,sp);if(!Bt(s,&s->t,rV,sp))R 0;}if(!U5(s,bm,rV,sp))R 0;}R 1;
}
Z int Bp(s3b_t*s,q4 AP,int r4,q4*Zr,q4*nro,q8*sp){
C;q4 na=0,nr=0,nb=r4>=0?2:32,bv=s->bv;F(i,s->na){C;s->g[i]=(b1)(r4>=0);}
if(r4<0){F(ci,11)if(B(AP,ci))F(bm,32){C;FE(s->c[bm][ci],id,sp)if(id>=bv&&id<bv+96)s->g[id-bv]=1;}}}
for(int i=(int)s->na-1;i>=0;i--){C;if(s->g[i]){na++;FE(s->a[i],id,sp)if(id>=bv&&id<bv+96)s->g[id-bv]=1;}FE(s->b[i],id,sp)if(id>=bv&&id<bv+96)s->g[id-bv]=1;}}}
F(i,s->na){C;if(s->g[i]&&(!HJ(s,&nr,s->a[i],sp)||!HJ(s,&nr,s->b[i],sp)))R 0;}
F(ci,11)if(r4>=0||B(AP,ci))F(bm,nb)if(!HJ(s,&nr,s->c[bm][ci],sp))R 0;
if(r4>0)F(u,2)F(b,32)if(!HJ(s,&nr,s->u[u][b],sp))R 0;
if(Zr)*Zr=na;
*nro=nr;R 1;
}
int disc_s3b_6c_h930_bounded(D*m,u64*sp){
CHG(sp,1);s3b_t*s=&m->u.s3b;{q8*zp=(q8*)s;F(i,sizeof(s3b_t)/8u){C;zp[i]=0;}}F(b,32){C;s->k_[b]=0;}F(j,32){C;q4 v=s0(1u<<j);F(b,32){C;if(B(v,b))s->k_[b]|=1u<<j;}}
q4 ei=0;F(b,6){C;s->q[ei]=s->k_[b]^(1u<<b);s->p[ei++]=0;}F(b,32){C;if(B(0x11002400u,b)){s->q[ei]=s->k_[b];s->p[ei++]=0;}}
s->q[ei]=s->k_[0]^s->k_[11];s->p[ei++]=0;s->q[ei]=s->k_[3]^s->k_[20];s->p[ei++]=1;s->q[12]=s->k_[2]^s->k_[30];s->p[12]=0;
F(rV,4){C;q4 bc=~0u,bp=0,bm=0,ba=0,bo=0,bx=0;
F(mm,3){C;if(!M8(s,26,mm,1u<<6,rV,sp))R 0;
for(q4 AP=1;AP<2048;AP++){C;q4 k=pp(AP);if(k<4||k>8)G;q4 na=0,nr=0;if(!Bp(s,AP,-1,&na,&nr,sp))R 0;if(!na||!nr)G;
q4 nx=G_(s,nr,0,0,0,0,sp),no=32*(k-1)+31,cst=nx+na+no;CK(sp);if(cst<bc){bc=cst;bp=mm;bm=AP;ba=na;bo=no;bx=nx;}}}
if(!bm||!M8(s,26,bp,1u<<6,rV,sp))R 0;
for(q8 sd=0;sd<=600;sd++){C;q4 na=0,nr=0;if(!Bp(s,bm,-1,&na,&nr,sp))R 0;q4 nx=G_(s,nr,sd,s->o,&m->BZ[rV],0,sp);CK(sp);if(!sd||nx<bx)bx=nx;}
m->Wo[rV]=bp;m->V9[rV]=bm;m->WX[rV]=bx;m->WR[rV]=ba;m->WU[rV]=bo;
if(rV<2){if(!M8(s,29,bp,(1u<<6)|(1u<<27),4,sp))R 0;
s->e.v[27]=lv(25);vZ(&s->e,1u<<27,lv(26),1,sp);vZ(&s->e,1u<<29,lv(27),1,sp);vZ(&s->e,1u<<6,lv(28),1,sp);if(!Bt(s,&s->e,4,sp))R 0;
F(u25,2){C;if(!cy(&s->t,&s->e,sp))R 0;vZ(&s->t,1u<<25,lz((b1)u25),1,sp);if(!Bt(s,&s->t,4,sp))R 0;F(b,32){C;Jt(&s->t,1u<<b,&s->u[u25][b],sp);}if(!U5(s,u25,4,sp))R 0;}
q4 Vl=~0u,bt=~0u;for(q8 sd=0;sd<64;sd++){C;q4 nr=0;if(!Bp(s,0,0,0,&nr,sp))R 0;
q4 x1=G_(s,nr,sd,0,0,1,sp);CK(sp);if(x1+s->na+20<Vl)Vl=x1+s->na+20;
if(!Bp(s,0,1,0,&nr,sp))R 0;
q4 xt=G_(s,nr,sd,s->o,&m->BW[rV],1,sp);CK(sp);if(xt+s->na+20<bt)bt=xt+s->na+20;}
m->Rq[rV]=Vl;m->WL[rV]=bt;}}R 1;
}
int disc_hit7_core_bounded(D*m,u64*sp){
CHG(sp,1);uB*S=&m->u.cs;q4 *dA=m->dA,*xA=m->xA,*dE=m->dE,*xE=m->xE,*pV=m->pV,*pH=m->pH,*wQ=m->wQ,*vP=m->vP,*A=m->A,*E_=m->E_,*dW=m->dW;
F(i,3)if(!vV(m,dA[14+i],xA[14+i],0,pV[14+i],S->am[i],S->ar[i],S->ah[i],sp)||!vV(m,dE[14+i],xE[14+i],1,pH[14+i],S->em[i],S->er[i],S->eh[i],sp))R 0;
if(!vV(m,dE[17],xE[17],1,pH[17],S->em[3],S->er[3],S->eh[3],sp)||!vV(m,dE[8],xE[8],1,pH[8],S->E0,S->E1,S->E2,sp)||!vV(m,dA[10],xA[10],0,pV[10],S->A0,S->A1,S->A2,sp))R 0;
q4 Y7=Tj(m,dE[10],xE[10],1,pH[10],S->e10,256,sp),ne3=Tj(m,dE[13],xE[13],1,pH[13],S->e13,256,sp);
q4 KQ=Tj(m,dA[13],xA[13],0,pV[13],S->yi,256,sp);if(!Y7||!ne3||!KQ)R 0;
q4 Xl[32],be9=0,ve9[32];b1 pr9[32],Xf[32];if(!vV(m,dE[9],xE[9],1,pH[9],Xl,pr9,Xf,sp))R 0;
q4 Se=Nn(Xl,pr9,Xf,&be9,ve9,sp),ne9=Se<=24?(1u<<Se):0;
q4 PW[32],ZS=0,va9[32];b1 Sg[32],Q1[32];if(!vV(m,dA[9],xA[9],0,pV[9],PW,Sg,Q1,sp))R 0;
q4 Ra=Nn(PW,Sg,Q1,&ZS,va9,sp),na9=Ra<=24?(1u<<Ra):0;
q4 pm2[32],b12=0,v12[32];b1 YB[32],Xx[32];if(!vV(m,dA[12],xA[12],0,pV[12],pm2,YB,Xx,sp))R 0;
q4 Z8=Nn(pm2,YB,Xx,&b12,v12,sp),Nb=Z8<=24?(1u<<Z8):0;Pg Pa;
q4 e9=be9;
F(i9,ne9){if(i9)e9^=ve9[cz(i9)];C;if(!ck(e9,dE[9],xE[9],pH[9],1))G;F(i0,Y7){C;q4 e10=S->e10[i0],n1=PY(m,0,dE[11],xE[11],pH[11],e10,dE[10],e9,dE[9],wQ[12],&Pa,S->e11,64,sp);
F(i1,n1){C;q4 e11=S->e11[i1],n2=PY(m,0,dE[12],xE[12],pH[12],e11,dE[11],e10,dE[10],wQ[13],&Pa,S->e12,64,sp);
F(i2,n2){C;q4 e12=S->e12[i2];F(i3,ne3){C;q4 e13=S->e13[i3];if(dc(e13,dE[13],e12,dE[12],e11,dE[11])!=wQ[14])G;
F(ia3,KQ){C;q4 yi=S->yi[ia3],yo=b12;F(XU,Nb){if(XU)yo^=v12[cz(XU)];C;if(!ck(yo,dA[12],xA[12],pV[12],0))G;q4 s2=S0(yo);
q4 a9=ZS;
F(Z6,na9){if(Z6)a9^=va9[cz(Z6)];C;if(!ck(a9,dA[9],xA[9],pV[9],0))G;q4 Fi=0,NU=0;OI ca;ca.s=0;
W(NV(m,yi,yo,a9,yi-s2-e13+a9,&ca,&Fi,&NU,sp)){C;
q4 a8=pa(e12,yo,NU,Fi,a9);if(!ck(a8,dA[8],xA[8],pV[8],0)||dm(Fi,dA[10],a9,dA[9],a8,dA[8])!=vP[11])G;
q4 a7=pa(e11,NU,Fi,a9,a8);if(dm(a9,dA[9],a8,dA[8],a7,0)!=vP[10])G;
A[7]=a7;A[6]=pa(e10,Fi,a9,a8,a7);A[8]=a8;A[9]=a9;A[10]=Fi;A[11]=NU;A[12]=yo;A[13]=yi;E_[9]=e9;E_[10]=e10;E_[11]=e11;E_[12]=e12;E_[13]=e13;if(!s14(m,sp))G;
Pa.s=0;q4 e8=0;W(PY(m,1,dE[8],xE[8],pH[8],e10,dE[10],e9,dE[9],wQ[11],&Pa,&e8,1,sp)){C;
q4 w12=e12-a8-e8-S1(e11)-CH(e11,e10,e9)-CO[12],abg=w12+dW[12];if(s0(abg)-s0(w12)+dW[11])G;
A[5]=pa(e9,a9,a8,a7,A[6]);A[4]=pa(e8,a8,a7,A[6],A[5]);E_[8]=e8;
q4 SR=YG(e9,e8,dE[9],xE[9],dE[10]-dW[10]-pH[9],sp);CK(sp);if(!el8(m,xE[9],SR,sp))G;
q4 pS=e13-a9-e9-S1(e12)-CH(e12,e11,e10)-CO[13];
C;q4 o[44]={dE[15],dA[15],A[4],A[5],A[6],a7,e8,e9,e10,e11,w12,pS,m->W_[14],m->W_[15],m->W_[16],m->W_[17],A[15],A[15]+dA[15],A[16],A[16]+dA[16],A[17],E_[15],E_[15]+dE[15],E_[16],E_[16]+dE[16],E_[17],E_[17]+dE[17],m->TP,m->Rr,dW[9],dW[11],dW[12],HE,HV,HA,H9,m->f0,0x3ffe3c0fu,0x70c05u,0x28fu,0x71005u,0x26fu,0x70bc5u,m->f9};
F(q,22){C;m->adv[q]=((q8)o[2*q]<<32)|o[2*q+1];}
m->adv[22]=m->adv[23]=0;R 1;}}}}}}}}}}R 0;
}

/* ---- Bounded S17* exact P5a_T1 pair discovery & selection (0 recursion, 100% CHG-metered!) ---- */
Z q4 scb_iter(q4 d,xQ*o,q4 mx,q8*sp){
q4 sb[64],sc[64],Jl[64],Kt[64],Kl[64],o3=0,n=0;
sb[0]=0;sc[0]=0;Jl[0]=0;Kt[0]=0;Kl[0]=0;o3=1;
W(o3>0){C;o3--;q4 b=sb[o3],c=sc[o3],pm=Jl[o3],pv=Kt[o3],xe=Kl[o3];
if(b==32u){if(n<mx){o[n].pm=pm;o[n].pv=pv;o[n].xe=xe;n++;}G;}
q4 db=B(d,b);
if(c==db){sb[o3]=b+1u;sc[o3]=c;Jl[o3]=pm;Kt[o3]=pv;Kl[o3]=xe;o3++;G;}
q4 bt=1u<<b;
sb[o3]=b+1u;sc[o3]=1u;Jl[o3]=pm|bt;Kt[o3]=pv|bt;Kl[o3]=xe|bt;o3++;
sb[o3]=b+1u;sc[o3]=0u;Jl[o3]=pm|bt;Kt[o3]=pv;Kl[o3]=xe|bt;o3++;}
R n;
}
Z int gs1_clean(q4 M31,q4 pm,q4*rk,q4*ndp,q4*dr,q4*dx,q8*sp){
q4 fm=~pm,Rn[32],PJ[32],S8[32],TL[32];q4 np=0,nd=0;
F(j,31){C;if(!B(M31,j))G;
q4 rt=(1u<<((j+6u)&31u))|(1u<<((j+11u)&31u))|(1u<<((j+25u)&31u));
q4 xf=rt&fm,xp=rt&pm,rd=1u<<(j+1u);
W(xf){C;q4 lb=xf&(0u-xf);q4 fnd=0;F(i,np){C;if(Rn[i]==lb){xf^=PJ[i];rd^=S8[i];xp^=TL[i];fnd=1;break;}}
if(!fnd){Rn[np]=lb;PJ[np]=xf;S8[np]=rd;TL[np]=xp;np++;break;}}
if(!xf){dr[nd]=rd;dx[nd]=xp;nd++;}}
*rk=np;*ndp=nd;R 1;
}
Z int mD_c(const q4*dr,const q4*dx,q4 nd,q4 pv,q4 sh,b1*dd,b1*dxx,q4 rq,q4*aeo,q8*sp){
F(i,nd){C;b1 bt=(b1)(1u<<(sh+i));if(pp(dx[i]&pv)&1u)rq|=(q4)bt;
F(b,32){C;if(b&&B(dr[i],b))dd[b]|=bt;if(B(dx[i],b))dxx[b]|=bt;}}
*aeo=rq;R 1;
}
Z q8 r22_c(q4 x9,q4 x0,q4 p0,q8*sp){
C;if(x9&x0)R 0;
q4 nd=0u-0x00100040u,pm[32];
F(j,32){C;q4 m=0;if(j==12||j==17||j==31)m|=1u;if(j==26||j==31||j==13)m|=2u;if(j==31||j==4||j==18)m|=4u;pm[j]=m;}
q8 tot=0;
F(s,8){C;q4 sg=0;if(B(s,0))sg-=(1u<<6);else sg+=(1u<<6);if(B(s,1))sg-=(1u<<20);else sg+=(1u<<20);if(B(s,2))sg-=(1u<<25);else sg+=(1u<<25);
q4 t23=nd-sg;q8 dp[16],nq[16];F(i,16){C;dp[i]=0;}dp[0]=1;
F(b,31){C;q4 tb=B(t23,b),m=pm[b];F(i,16){C;nq[i]=0;}
if(!B(x0,b)){q4 sh=B(x9,b)?0u:1u;F(c,2){C;q4 sm=tb+c;if(sm&1u)G;q4 bi=c<<3,bo=(sm>>1)<<3;
F(p,8){C;q8 v=dp[bi|p]<<sh;if(v){nq[bo|p]+=v;nq[bo|(p^m)]+=v;}}}}
else{q4 a=B(p0,b),r2=a^1u;F(c,2){C;q4 bi=c<<3;F(e2,2){C;q4 sm=(e2?0u:a)+tb+c;if((sm&1u)!=(e2?0u:r2))G;q4 bo=(sm>>1)<<3,px=e2?m:0u;
F(p,8){C;q8 v=dp[bi|p];if(v)nq[bo|(p^px)]+=v;}}}}
F(i,16){C;dp[i]=nq[i];}}
q4 tb=B(t23,31),m=pm[31],a9=B(x9,31),a0=B(x0,31),l0=B(p0,31),wt=1u+a0;
F(c,2)F(e1,2){C;if(a9&&!e1)G;if(!a9&&a0&&e1)G;F(e0,2){if(a0&&e0!=l0)G;F(e2,2){
if((((e2?e1:e0)+tb+c)&1u)==(e2?(e0^a0):e1))tot+=dp[(c<<3)|(s^(e2?m:0u))]*(q8)wt;}}}}
R tot;
}
I int ht_add(xB*P,q4 vH,q4 k,q8 w,q8*sp){
C;q4 h=(q4)(((k*2654435761u)>>16)%ry);
W(P->hk[vH][h]&&P->hk[vH][h]!=(b2)k){C;if(++h==ry)h=0;}
if(!P->hk[vH][h]){if(P->hn[vH]>=ry)R 0;P->hn[vH]++;P->hk[vH][h]=(b2)k;P->hw[vH][h]=w;}else P->hw[vH][h]+=w;
R 1;
}
I int ht_clr(xB*P,q4 vH,q8*sp){F(i,ry){C;P->hk[vH][i]=0;}P->hn[vH]=0;R 1;}
/* Single-parity exact m1a DFA (<= 7 KiB stack; s partitions accepted strings disjointly). */
#define uG 16u
Z int m1a_dfa_s(xB*P,q4 EL17,q4 ER17,q4 EL16,q4 ER16,q4 A17,q4 AL16,q4 AR16,q4 K18,q4 s,q8*sp){
Z const b1 abG[32]={0,0,0,0,0,0,0,0,2,0,4,1,0,0,0,0,0,0,0,4,2,0,1,0,0,0,0,0,0,0,0,7};
q4 t18=H9-As-Ks,dt2=As-H9;
q4 sg=0;if(B(s,0))sg-=(1u<<9);else sg+=(1u<<9);if(B(s,1))sg-=(1u<<18);else sg+=(1u<<18);if(B(s,2))sg-=(1u<<29);else sg+=(1u<<29);
q4 t19=dt2-sg;b2 Qh[32][96];b1 r0[96],r1[96];F(i,96){C;r0[i]=0;}r0[32]=1;
F(b,32){C;F(i,96){C;r1[i]=0;Qh[b][i]=0xffffu;}
int df=(int)B(ER17,b)-(int)B(EL17,b),dg=(int)B(ER16,b)-(int)B(EL16,b);
q4 t18b=B(t18,b),kb=B(K18,b),t19b=B(t19,b),a7=B(A17,b),l6=B(AL16,b),r6=B(AR16,b),pmv=abG[b],ms=(b==31u)?1u:0u;
F(st,96){C;if(!r0[st])G;int br=(int)(st>>5)-1;q4 ca=(st>>4)&1u,cm=(st>>3)&1u,p=st&7u;q4 c0=255u,c1=255u;
F(e,2){int v=(e?df:dg)-br;if((q4)((v+4)&1)!=t18b)G;int nb=((int)t18b-v)>>1;if(nb<-1||nb>1)G;
q4 sa=e+kb+ca,a=sa&1u,ar=a^ms,sm=MJ(a,a7,l6)+t19b+cm;if((sm&1u)!=MJ(ar,a7,r6))G;
q4 ns=((((q4)(nb+1)<<1)|(sa>>1))<<1|(sm>>1))<<3|(p^(a?pmv:0u));
r1[ns]=1;if(e)c1=ns;else c0=ns;}
Qh[b][st]=(b2)(c0|(c1<<8));}
F(i,96){C;r0[i]=r1[i];}}
int any=0;b1 cm[96],RX[96];F(st,96){C;if((st&7u)==s&&r0[st]){cm[st]=0;any=1;}else cm[st]=255;}
if(!any){P->Cn=0;R 0;}
for(int b=31;b>=0;b--){C;q4 Oz[uG];q4 ES=0;
F(st,96){C;RX[st]=255;q4 p=Qh[b][st];if(p==0xffffu)G;
q4 n0=p&255u,n1=p>>8;q4 c0=(n0<96)?cm[n0]:255u,c1=(n1<96)?cm[n1]:255u;if(c0==255u&&c1==255u)G;
q4 k=c0|(c1<<8),id=uG;F(i,ES){C;if(Oz[i]==k){id=i;break;}}
if(id==uG){if(ES>=uG)R -1;Oz[ES]=k;P->nx[b][ES][0]=(b1)c0;P->nx[b][ES][1]=(b1)c1;id=ES++;}
RX[st]=(b1)id;}
F(st,96){C;cm[st]=RX[st];}}
if(cm[32]==255){P->Cn=0;R 0;}
P->st0[0]=cm[32];P->Cn=1;R 1;
}
Z q8 p20_c(xB*P,q4 EL17,q4 ER17,xQ xn,q8*sp){
C;q4 pm=xn.pm,pv=xn.pv,xe=xn.xe,M1=S1(xe),b17=(EL17^ER17)&~xe,pl=pm|b17,rk=0,nd=0,dr[32],dx[32];
if(!gs1_clean(M1&0x7fffffffu,pl,&rk,&nd,dr,dx,sp))R 0;
if(nd>12)R 0;
q4 bc=M1+AB;b1 em[32],bm[32];
F(b,32){C;em[b]=bm[b]=0;
if(B(xe,b)){if(B(pv,b)){bc+=((B(ER17,b)-1u)<<b);em[b]=2;}else{bc-=(B(EL17,b)<<b);em[b]=1;}}
else if(B(b17,b)){int dv=(int)B(ER17,b)-(int)B(EL17,b);bm[b]=dv==1?2:(dv==-1?1:0);if(dv==-1)bc-=(1u<<b);}}
F(b,32){C;P->d20[b]=0;P->dx9[b]=0;}
q4 rq=0;if(!mD_c(dr,dx,nd,pv,0,P->d20,P->dx9,0,&rq,sp))R 0;
q4 da=(M1&0x7fffffffu)<<1;
q4 qK=0,vC=1;if(!ht_clr(P,0,sp)||!ht_clr(P,1,sp))R 0;
F(i,P->Cn){C;q4 k=((q4)P->st0[i]<<9)|1u;if(!ht_add(P,0,k,1ULL,sp))R 0;}
F(b,32){C;if(!ht_clr(P,vC,sp))R 0;
q4 cb=B(bc,b),al=B(da,b),d0=P->d20[b],x0=P->dx9[b],e0=em[b],b0=bm[b];
F(h,ry){C;if(!P->hk[qK][h])G;q4 k=(q4)P->hk[qK][h]-1u;q8 w=P->hw[qK][h];q4 st=k>>9,cd=(k>>8)&1u,p=k&255u;
F(e,2){q4 ns=P->nx[b][st][e];if(ns==255u)G;q4 ie=Cr(em[b],e);(void)e0;
F(x,2){if(!b0&&x)G;q4 sm=cb+ie+Cr(bm[b],x)+cd,db=sm&1u;if(db&&!al)G;
q4 nk=((ns<<9)|((sm>>1)<<8)|(p^(db?d0:0u)^(x?x0:0u)))+1u;
if(!ht_add(P,vC,nk,w,sp))R 0;}}}
if(!P->hn[vC]){R 0;}
q4 tmp=qK;qK=vC;vC=tmp;}
q8 sum=0;F(h,ry){C;if(P->hk[qK][h]&&(((q4)P->hk[qK][h]-1u)&255u)==rq)sum+=P->hw[qK][h];}
R sum<<(32u-pp(pl)-rk);
}
Z q8 p20_21_c(xB*P,q4 EL17,q4 ER17,xQ xn,xQ c20,q8*sp){
C;q4 m9=xn.pm,v9=xn.pv,x9=xn.xe,m0=c20.pm,v0=c20.pv,x0=c20.xe,M9=S1(x9),M0=S1(x0),b17=(EL17^ER17)&~x9;
q4 bx=(b17|(x0&~x9))&~m9,by=(x9&~x0)&~m0,mj=m9|bx,nj=m0|by,r9=0,SY=0,r0=0,ZW=0,dr[32],dx[32],d0r[32],XN[32];
if(!gs1_clean(M9&0x7fffffffu,mj,&r9,&SY,dr,dx,sp))R 0;
if(!gs1_clean(M0&0x7fffffffu,nj,&r0,&ZW,d0r,XN,sp))R 0;
q4 b20=M9+AB,b21=M0+tz;
F(b,32){C;P->e20[b]=P->e21[b]=P->xm0[b]=P->xm1[b]=P->ym1[b]=0;
P->d20[b]=P->d21[b]=P->dx9[b]=P->dx0[b]=0;
q4 bt=1u<<b,i9=B(x9,b),i0=B(x0,b),p9=B(m9,b),q9=B(v9,b),p0=B(m0,b),q0=B(v0,b);
if(i9){if(q9){b20+=((B(ER17,b)-1u)<<b);P->e20[b]=2;}else{b20-=(B(EL17,b)<<b);P->e20[b]=1;}}
else if(B(b17,b)){int dv=(int)B(ER17,b)-(int)B(EL17,b);if(p9)b20+=((q9?0u:(q4)dv)<<b);else{P->xm0[b]=dv==1?2:(dv==-1?1:0);if(dv==-1)b20-=bt;}}
if(i0&&i9){b21+=((q0?(0u-q9):((q9^1u)-1u))<<b);P->e21[b]=q0?1:2;}
else if(i0){if(p9){b21+=((q0?(0u-q9):(q9-1u))<<b);P->e21[b]=q0?1:2;}else{b21-=bt;P->xm1[b]=q0?2:1;P->e21[b]=q0?1:2;}}
else if(i9){if(p0)b21+=((q9?(0u-q0):q0)<<b);else{P->ym1[b]=q9?2:1;if(q9)b21-=bt;}}}
q4 rq=0;if(!mD_c(dr,dx,SY,v9,0,P->d20,P->dx9,0,&rq,sp))R 0;
if(!mD_c(d0r,XN,ZW,v0,SY,P->d21,P->dx0,rq,&rq,sp))R 0;
q4 a20=(M9&0x7fffffffu)<<1,a21=(M0&0x7fffffffu)<<1;
q4 qK=0,vC=1;if(!ht_clr(P,0,sp)||!ht_clr(P,1,sp))R 0;
F(i,P->Cn){C;q4 k=((q4)P->st0[i]<<12)|1u;if(!ht_add(P,0,k,1ULL,sp))R 0;}
F(b,32){C;if(!ht_clr(P,vC,sp))R 0;
q4 c20=B(b20,b),c21=B(b21,b),l20=B(a20,b),l21=B(a21,b),u0=P->d20[b],u1=P->d21[b],v1=P->dx9[b],w1=P->dx0[b];
b1 f0=P->e20[b],f1=P->e21[b],g0=P->xm0[b],g1=P->xm1[b],h1=P->ym1[b];q4 hbx=B(bx,b),hby=B(by,b);
F(h,ry){C;if(!P->hk[qK][h])G;q4 k=(q4)P->hk[qK][h]-1u;q8 w=P->hw[qK][h];q4 st=k>>12,s0c=(k>>10)&3u,s1c=(k>>8)&3u,p=k&255u;
F(e,2){q4 ns=P->nx[b][st][e];if(ns==255u)G;q4 i0e=Cr(f0,e),i1e=Cr(f1,e);
F(x,2){if(!hbx&&x)G;q4 q0_=c20+i0e+Cr(g0,x)+s0c,db0=q0_&1u;if(db0&&!l20)G;
q4 px=p^(db0?u0:0u)^(x?v1:0u),ix1=Cr(g1,x);
F(y,2){if(!hby&&y)G;q4 q1_=c21+i1e+ix1+Cr(h1,y)+s1c,db1=q1_&1u;if(db1&&!l21)G;
q4 nk=((ns<<12)|((q0_>>1)<<10)|((q1_>>1)<<8)|(px^(db1?u1:0u)^(y?w1:0u)))+1u;
if(!ht_add(P,vC,nk,w,sp))R 0;}}}}
if(!P->hn[vC]){R 0;}
q4 tmp=qK;qK=vC;vC=tmp;}
q8 sum=0;F(h,ry){C;if(P->hk[qK][h]&&(((q4)P->hk[qK][h]-1u)&255u)==rq)sum+=P->hw[qK][h];}
R sum<<(64u-pp(mj)-pp(nj)-r9-r0);
}
Z q4 EJ(q4 AL14,q4 EL14,q4 AL15,q4 AL16,q4 EL15,q4 EL16,q4 A17,q4 EL17,q4 d){
q4 a7=A17+d,e7=EL17+d;
q4 eb=AL14+EL14+S1(e7)+CH(e7,EL16,EL15)+rM;
q4 ab=eb-AL14+S0(a7)+MJ(a7,AL16,AL15);
R ab-eb;
}
Z int qT(q4 AL14,q4 AR14,q4 EL14,q4 ER14,q4 AL15,q4 AR15,q4 EL15,q4 ER15,q4 AL16,q4 AR16,q4 EL16,q4 ER16,q4 A17,q4 EL17,q4 ER17,q4 xV,q4 d){
q4 al=A17+d,el=EL17+d,er=ER17+d,wl=xV+d;
q4 dD18=AR14-AL14,dH18=ER14-EL14,Fk=0u-dD18,Pw=HI-Fk;
q4 ds1t=s1(xV^HI)-s1(xV),ds0t=s0(xV^HI)-s0(xV);
if((el^er)!=vY||(er-el)!=tz||(al>>31)!=1u)R 0;
if((s1(wl^HI)-s1(wl))!=ds1t||(s0(wl^HI)-s0(wl))!=ds0t)R 0;
if((dH18+(S1(er)-S1(el))+(CH(er,ER16,ER15)-CH(el,EL16,EL15)))!=Fk)R 0;
if((MJ(al,AR16,AR15)-MJ(al,AL16,AL15))!=Pw)R 0;
R 1;
}
Z int disc_s17_top16_bounded(D*m,u64*sp){
C;q4 v[44];F(i,22){C;v[2*i]=(q4)(m->adv[i]>>32);v[2*i+1]=(q4)m->adv[i];}
q4 AL15=v[16],AR15=v[17],AL16=v[18],AR16=v[19],A17=v[20],EL15=v[21],ER15=v[22],EL16=v[23],ER16=v[24],EL17=v[25],ER17=v[26],xV=v[15];
q4 m0=S0(A17)+MJ(A17,AL16,AL15),AL14=m0-(v[28]-v[27]),EL14=v[27]-AL14-S1(EL17)-CH(EL17,EL16,EL15)-rM;
q4 AR14=AL14+HD,ER14=EL14+H4;
xB*P=&m->u.p5;
P->hn[0]=P->hn[1]=0;if(!ht_clr(P,0,sp)||!ht_clr(P,1,sp))R 0;
P->Yx=scb_iter(H9,P->s9,200,sp);CK(sp);
P->ZA=scb_iter(Jy,P->s0,112,sp);CK(sp);
/* Discover all 144 shifts of S17* via exact carry-branch DFS (< 0.1 ms) */
q4 F5[64];int FY[64],Gs[64],o3=0;P->uj=0;
F5[o3]=0;FY[o3]=0;Gs[o3]=0;o3++;
W(o3>0){C;o3--;q4 e=F5[o3];int b=FY[o3],c=Gs[o3];
if(b==32){q4 d=e-EL17;if(qT(AL14,AR14,EL14,ER14,AL15,AR15,EL15,ER15,AL16,AR16,EL16,ER16,A17,EL17,ER17,xV,d)&&P->uj<144){P->vE[P->uj]=d;P->tI[P->uj]=JK();P->uj++;}G;}
F(eb,2){q4 db=B(tz,(q4)b),xb=B(vY,(q4)b);if(((q4)c^db)!=xb)G;
int nc=(int)((eb+db+(q4)c)>>1);F5[o3]=e|(eb<<(q4)b);FY[o3]=b+1;Gs[o3]=nc;o3++;}}
if(P->uj!=144u)R 0;
/* Collect unique live c9 across all 144 shifts */
P->Kc=0;
F(si,P->uj){C;q4 d=P->vE[si];q4 k18=EJ(AL14,EL14,AL15,AL16,EL15,EL16,A17,EL17,d);int lv=0;
F(s,8){C;int mr=m1a_dfa_s(P,EL17+d,ER17+d,EL16,ER16,A17+d,AL16,AR16,k18,s,sp);CK(sp);if(mr<0)R 0;if(!mr)G;lv=1;
F(i9,P->Yx){C;if(p20_c(P,EL17+d,ER17+d,P->s9[i9],sp)){CK(sp);q4 Xe=0;F(k,P->Kc){C;if(P->l9[k]==i9)Xe=1;}if(!Xe&&P->Kc<8)P->l9[P->Kc++]=(b1)i9;}else CK(sp);}}
if(!lv)R 0;}
/* Precompute all live (c9,c0,r22) triples with r22 > 0 */
P->Dm=0;
F(k,P->Kc){C;b1 i9=P->l9[k];xQ c9=P->s9[i9];F(i0,P->ZA){C;xQ c0=P->s0[i0];q8 rv=r22_c(c9.xe,c0.xe,c0.pv&c0.xe,sp);CK(sp);if(rv&&P->Dm<80){P->nz[P->Dm].i9=i9;P->nz[P->Dm].i0=(b1)i0;P->nz[P->Dm].r=rv;P->Dm++;}}}
/* Exact 110-bit integer n25(d) across all 144 S17* shifts */
F(si,P->uj){C;q4 d=P->vE[si];q4 k18=EJ(AL14,EL14,AL15,AL16,EL15,EL16,A17,EL17,d);ql wV=JK();int lv=0;
F(s,8){C;int mr=m1a_dfa_s(P,EL17+d,ER17+d,EL16,ER16,A17+d,AL16,AR16,k18,s,sp);CK(sp);if(mr<0)R 0;if(!mr)G;lv=1;
F(zi,P->Dm){C;q8 wt=p20_21_c(P,EL17+d,ER17+d,P->s9[P->nz[zi].i9],P->s0[P->nz[zi].i0],sp);CK(sp);if(wt)wV=xF(wV,G8(wt,P->nz[zi].r));}}
if(!lv)R 0;
P->tI[si]=wV;}
/* Partition into 72 disjoint (dA, dB = dA - 0x00200000) pairs, rank by (min(nA,nB) DESC, nA+nB DESC, dA ASC) */
b1 used[144],rQ[72],uN[72];F(i,P->uj){C;used[i]=0;}
q4 JF=0;
F(i,P->uj){C;if(used[i])G;q4 pb=P->vE[i]-ug;q4 NF=P->uj;
F(j,P->uj){C;if(!used[j]&&P->vE[j]==pb){NF=j;break;}}
if(NF<P->uj){used[i]=used[NF]=1;rQ[JF]=(b1)i;uN[JF]=(b1)NF;JF++;}}
if(JF!=72u)R 0;
/* Selection sort top 16 (index-only, zero large stack arrays) */
F(i,wI){C;q4 zL=i;ql Zz=Ek(P->tI[rQ[i]],P->tI[uN[i]]),Zo=xF(P->tI[rQ[i]],P->tI[uN[i]]);q4 bd=P->vE[rQ[i]];
for(q4 j=i+1;j<JF;j++){C;ql Yk=Ek(P->tI[rQ[j]],P->tI[uN[j]]),Yd=xF(P->tI[rQ[j]],P->tI[uN[j]]);q4 jd=P->vE[rQ[j]];
int cm_=xG(Yk,Zz),Z0=xG(Yd,Zo);
if(cm_>0||(cm_==0&&(Z0>0||(Z0==0&&jd<bd)))){zL=j;Zz=Yk;Zo=Yd;bd=jd;}}
if(zL!=i){b1 ta=rQ[i],tb=uN[i];rQ[i]=rQ[zL];uN[i]=uN[zL];rQ[zL]=ta;uN[zL]=tb;}}
F(i,wI){C;tC[i]=P->vE[rQ[i]];}
R 1;
}

Z int vrf(D*m,q8*sp){
if(sp)CV(sp);
q4 v[44];F(i,22){if(sp)CV(sp);v[2*i]=(q4)(VA[i]>>32);v[2*i+1]=(q4)VA[i];}
q4 wp=v[10]+v[31],acB=v[14]+v[29],abX=v[15]+HI,ex=v[6]^HI;
if((q4)(s0(wp)-s0(v[10])+v[30])||(q4)(s1(acB)-s1(v[14])+v[30])||(q4)(s1(abX)-s1(v[15])+v[31]))R 1;
if((q4)(S1(ex)-S1(v[6]))!=0x01efffc0u)R 2;
if((v[33]&~v[32])||v[32]!=HE||v[34]!=HA||v[35]!=H9)R 3;
if((q4)(v[17]-v[16])!=v[1]||(q4)(v[22]-v[21])!=v[0])R 4;
if((v[25]^v[26])!=vY||(v[18]^v[19])!=HA||(v[23]^v[24])!=0x2200u||((v[20]^v[18])&HA))R 5;
q4 dt1=H4+S1(v[26])-S1(v[25])+CH(v[26],v[24],v[22])-CH(v[25],v[23],v[21]),dmj=MJ(v[20],v[19],v[17])-MJ(v[20],v[18],v[16]);
if((q4)(HD+dt1))R 6;
if((q4)(dt1+dmj)!=HI)R 7;
if(sp)CV(sp);
q4 m0=S0(v[20])+MJ(v[20],v[18],v[16]),AZ=m0-(v[28]-v[27]),D5=v[27]-AZ-S1(v[25])-CH(v[25],v[23],v[21])-rM;
q4 t1l=D5+S1(v[25])+CH(v[25],v[23],v[21])+rM,t1r=D5+H4+S1(v[26])+CH(v[26],v[24],v[22])+rM;
if((q4)(AZ+t1l)!=v[27]||(q4)(t1l+m0)!=v[28])R 8;
if((q4)(AZ+HD+t1r)!=v[27]||(q4)(t1r+S0(v[20])+MJ(v[20],v[19],v[17])-v[28])!=HI)R 9;
if((q4)(v[1]+v[0]+CH(v[33],v[26],v[24])-CH(v[33],v[25],v[23]))!=v[35])R 10;
if((v[36]&0x8000003fu)!=3u||v[37]!=0x3ffe3c0fu||v[38]!=0x70c05u||v[39]!=0x28fu||v[40]!=0x71005u||v[41]!=0x26fu||v[42]!=0x70bc5u||v[43]!=HA||VA[22]||VA[23])R 11;
q4 A[18],E_[18];A[15]=v[16];A[16]=v[18];A[17]=v[20];E_[15]=v[21];E_[16]=v[23];E_[17]=v[25];A[14]=AZ;E_[14]=D5;
for(int r=17;r>=12;r--){if(sp)CV(sp);q4 t1=A[r]-S0(A[r-1])-MJ(A[r-1],A[r-2],A[r-3]);A[r-4]=E_[r]-t1;E_[r-4]=t1-S1(E_[r-1])-CH(E_[r-1],E_[r-2],E_[r-3])-CO[r]-v[r-2];}
if(E_[11]!=v[9]||E_[10]!=v[8]||E_[9]!=v[7]||E_[8]!=v[6])R 12;
for(int r=11;r>=8;r--){if(sp)CV(sp);A[r-4]=E_[r]-(A[r]-S0(A[r-1])-MJ(A[r-1],A[r-2],A[r-3]));}
if(A[7]!=v[5]||A[6]!=v[4]||A[5]!=v[3]||A[4]!=v[2])R 13;
/* Verify all 16 (dA, dB = dA - 0x00200000) S17* pairs (32 targets, straight-line startup verifier) */
q4 tg[32];
F(p,wI){if(sp)CV(sp);q4 dA=tC[p],dB=dA-ug;tg[2*p]=dA;tg[2*p+1]=dB;
if(!qT(AZ,AZ+HD,D5,D5+H4,v[16],v[17],v[21],v[22],v[18],v[19],v[23],v[24],v[20],v[25],v[26],v[15],dA))R 17;
if(!qT(AZ,AZ+HD,D5,D5+H4,v[16],v[17],v[21],v[22],v[18],v[19],v[23],v[24],v[20],v[25],v[26],v[15],dB))R 18;}
F(i,32){if(sp)CV(sp);for(q4 j=i+1;j<32;j++){if(sp)CV(sp);if(tg[i]==tg[j])R 19;}}
if(!sp||!m)R 0;
uB*S=&m->u.cs;q4 tw=0,d9=m->xE[9]?m->dE[9]:0xf0efdfc0u,x9=m->xE[9]?m->xE[9]:0x7f106040u,d_=m->xE[9]?(m->dE[10]-HI-m->pH[9]):0x3fb02000u;
q4 SR=YG(v[7],v[6],d9,x9,d_,sp);if(*sp>=CD)R 20;
q4 ni=e7f(S,v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9],v[30],v[39],v[41],x9,SR,&tw,sp);
if(!ni||*sp>=CD)R 14;
q8 tf=Q2(S,v[2],v[6],ni,v[36],sp);if(!tf||*sp>=CD)R 15;
int sn=0;
F(fi,1024){CV(sp);q4 f0=(0x76fa0003u+((fi>>6)<<12)+((fi&63u)<<6))&0x7fffffffu;if(f0==v[36]){sn=1;G;}q8 sc=Q2(S,v[2],v[6],ni,f0,sp);if(*sp>=CD)R 20;if(sc>tf||(sc==tf&&f0<v[36]))R 16;}
R sn?0:16;
}
int h939_verify_hit7_advice(void){R vrf(0,0);}
int h939_test_disc_cap_abort(void){q8 s=CD-2ULL,s2=CD-5ULL;if(!d_chg(&s,2)||s!=CD)R 1;if(d_chg(&s,1)||s!=CD)R 2;if(d_chg(&s2,10)||s2!=CD)R 3;R 0;}
int p0_discover_advice_h939(void){
D mem;D*m=&mem;F(i,4)m->BZ[i]=0;F(i,2)m->BW[i]=0;q8 sp=1;q4 *dA=m->dA,*xA=m->xA,*dE=m->dE,*xE=m->xE,*pV=m->pV,*pH=m->pH;
if(!disc_s3b_6c_h930_bounded(m,&sp)||!m->BZ[0]||!m->BW[0])R 0;
F(i,18)m->dW[i]=0;
m->dW[8]=m->dW[10]=m->dW[17]=HI;m->dW[9]=m->dW[16]=0xeeffe000u;m->dW[11]=0xebfbc9a8u;m->dW[12]=0xffdfd000u;m->f9=HA;
if(!disc_w11_hint_h930_bounded(m->dW[11],&m->wb,&m->wm,&m->wsb,&sp)||!m->wm)R 0;
F(i,19)dA[i]=xA[i]=dE[i]=xE[i]=pV[i]=pH[i]=m->wQ[i]=m->vP[i]=0;
dA[8]=xA[8]=dE[8]=xE[8]=HI;dA[10]=0xfffffe01u;xA[10]=0x201u;dA[12]=0xfd400000u;dA[18]=HI;
dE[14]=H4;dA[14]=HD;dE[15]=0xe0040000u;dA[15]=0x2013fe40u;dE[16]=0xffffe200u;dA[16]=0xf9fe0000u;dE[17]=tz;
Z const b1 ko[8]={2,0,1,3,4,5,6,7};
Z const b2 P[22]={0x13b0,0x12a1,0x4000,0x1512,0x9400,0x4001,0x17e3,0x1834,0x4002,0x1955,0x1c26,0x1d27,0x1e58,0x1f29,0x203a,0x212b,0x235c,0x4003,0x4004,0x1bed,0x4005,0x1a9e};
F(k1,8){CHG(&sp,1);q4 Au=sm(S1(HI),k1);if(Au!=0x01efffc0u)G;dE[9]=m->dW[9]+Au;pH[8]=Au;
F(ki,8){CHG(&sp,1);q4 Zq=sm(S0(HI),ko[ki]);dA[9]=dE[9]+Zq;pV[8]=Zq;
q4 UW=0;int lv=0,dn=1;W(lv>=0){CHG(&sp,1);
if(lv==22){for(q4 r=9;r<19;r++){q4 dt1=dE[r]-dA[r-4];m->vP[r]=dA[r]-dt1-pV[r-1];if(r>=11)m->wQ[r]=dt1-dE[r-4]-pH[r-1]-(r<18?m->dW[r]:0);}
if(disc_hit7_core_bounded(m,&sp)){F(q,24){CHG(&sp,1);VA[q]=m->adv[q];}if(!vrf(m,&sp)&&disc_s17_top16_bounded(m,&sp)&&!vrf(0,&sp))R 1;}lv--;dn=0;G;}
b2 e=P[lv];q4 tp=e>>14,r=(e>>9)&31u,q=(e>>8)&1u,w=(e>>4)&15u,id=e&15u;int ok=0;
if(!tp){LT*p=&m->u.cs.wc[id];if(dn){p->e.s=p->h=0;}
q4 mw=(lv==3)?17:(lv==21)?25:w,lm=(lv==1)?0x3fu:0u,KX=(lv==1)?((dA[10]-pH[9]-m->dW[10])&0x3fu):0u;
ok=nws(m,q?dE[r]:dA[r],mw,q,lm,KX,p,q?&xE[r]:&xA[r],q?&pH[r]:&pV[r],&sp);}
else if(tp==2){if(dn)UW=0;ok=XZ(m,dA[10],xA[10],0,0,0,&UW,&pV[10],&sp);}
else{Hd*c=&m->u.cs.mc[id];if(dn)c->s=0;q4 C0=0,mm=0,mc=0;
if(id==0){C0=dA[10]-pV[9]-pH[9]-m->dW[10];mm=xA[9]|xA[8];mc=xE[9]|xE[8];}
else if(id==1){C0=0u-pV[10]-pH[10]-m->dW[11];mm=xA[10]|xA[9]|xA[8];mc=xE[10]|xE[9]|xE[8];}
else if(id==2){C0=dA[12]-dE[8]-pH[11]-m->dW[12];mm=xA[10]|xA[9];mc=xE[11]|xE[10]|xE[9];}
else if(id==3){C0=0u-pV[16]-pH[16]-m->dW[17]-dA[9]-dE[9]-pH[12];mm=xA[16]|xA[15]|xA[14];mc=xE[16]|xE[15]|xE[14]|xE[12]|xE[11]|xE[10];}
else if(id==4){C0=0u-pV[16]-m->dm[3]-pH[16]-m->dW[17]-dA[9]-dE[9]-pH[12];mm=xE[16]|xE[15]|xE[14];mc=xE[12]|xE[11]|xE[10];}
else{C0=0;mm=xA[12]|xA[10];mc=~0u;}
ok=V4(C0,mm,mc,c,&m->dm[id],&sp);
if(ok){if(id==0)dE[10]=dA[10]-pV[9]-m->dm[0];else if(id==1)dE[11]=0u-pV[10]-m->dm[1];else if(id==2)dE[12]=dA[8]+dA[12]-m->dm[2];else if(id==4)dE[13]=0u-pV[16]-m->dm[3]-pH[16]-m->dm[4]-m->dW[17];else if(id==5)dA[13]=dE[13]-dA[9]+pV[12]+m->dm[5];}}
if(ok){lv++;dn=1;}else{lv--;dn=0;}}}}R 0;
}
int Bc(u8 m0[128],u8 m1[128]){if(!p0_discover_advice_h939())R 0;R qh(m0,m1);}
```
## Appendix N. Narrow-Op Lowering (`int1`/`int8`/`int16`)
Every narrow op executes and masks to exact width `w`, matching `integer_caps_by_width`.
## Appendix P. Offline Memory Accesses to Width-64 Addressed Primitives
Every offline C99 memory access (array read/write, struct-field load/store, pointer dereference, and stack-array initialization) lowers to at most `4` width-64 `ab=15` addressed-memory primitives under worst-case unaligned subword read-modify-write straddling (`2` loads + `2` stores) plus at most `(4, 4, 4, 6, 4, 4)` subword-lowering primitives `(ea_add, bounds, shift_align, mask_and, merge_or, ctrl)` per primitive in `M_off`. By exact bottom-up AST extraction over Appendix C's acyclic call graph (Table 8.3A, `0` recursion, `0` unmetered loops, `sizeof(s3b_t)/8` zeroing metered `1` qword/`CHG`), every segment between consecutive `d_chg`/`d_chg1` calls executes at most `394` raw memory accesses (`<= 120` in `disc_s17_top16_bounded`, `<= 76` in `p20_21_c`, `<= 22` in `r22_c`, `<= 55` in `scb_iter`, `<= 190` in `disc_s3b_6c_h930_bounded`, `<= 276` in `disc_hit7_core_bounded`, `<= 182` in `vrf(m,&sp)`), giving `<= 4 * 394 = 1,576 < 2,048` width-64 primitives per `CHG(sp, 1)` across at most `2^50 + 1,024` calls (`CAP_DISC_STEPS = 2^50`), plus `<= 15,004 << 2^15` startup width-64 primitives (`vrf(0,0)` `3,495 * 4 = 13,980` + AppA init) and `256` output byte stores (`ab=59`), strictly bounded by `M_off = 2,048*(2^50+1,024)+2^15+256 = 2,305,843,009,215,824,128`. Specifically for `found_output_serial_stores` (`256` bytes written once by Appendix A `store_u256_be`/`store_u32_be` through unaligned caller pointers `m0[0..127], m1[0..127]`), `addressed_memory_caps:store:8:ab=59` is NOT an aligned raw word `write:8`, but the published unaligned C pointer-dereference cap (`addressed_memory_costs.py` `DEREFERENCE_OPERATIONS["store"]`, `width=8`, `ab=59`: `2` full 256-bit word reads + `2` full 256-bit word writes + `28,303`-gate EA-add/bounds/byte-lane selection/shifted mask/masked merge lowering = `1,773,193,274,085,330,675,851` gates per unaligned byte store, requiring zero 32-byte alignment); in addition, all `256` output byte stores are conservatively included in the `+256` term of `M_off` across all six `preproc_subword_*` lowering rows.
