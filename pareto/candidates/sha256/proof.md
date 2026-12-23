# Double-Claw H930 (`Hit7_EL8SWAP` + 6C S3B + Exact `fractions.Fraction` Tail `-67.714634 b`): `time_log2 = 81.102449607821`
## 1. Executive Summary & Claimed Resource Bounds
Double-Claw H930 (`Hit7_EL8SWAP`) targets `sha256-r39-prefix-v1` (`ordinary-collision`, `collision-gates-v3`, `D=59,073`, `N=67,133`, `<=1 MiB` RAM) from standard `IV` (2-block full FIPS-180-4 padding). Replacing the legacy `E8-SUPER #2` (`190324_W12_E18Z`) core with the newly discovered `Hit7_EL8SWAP` (`E200_P0M9`) differential core unlocks an **exact zero-MC rational `fractions.Fraction` Tier-1 tail `P5a_T1 = 43,908,997,970,958,825 / 2^123 = 2^-67.714634` (`+5.48 b` over `v9.3`'s `-73.194017 b`, `0.0 b` gap)** paired with a 6-corner `S3B` engine and exact `16`-class `R26` weighting, achieving **`time_log2 = 81.102449607821` (`-0.496916 b` vs best valid entry at time of writing `b737d506` `81.599365241371`, `-0.924422 b` vs live `v9.3` `3029330d` `82.026871572533`, `-1.057913 b` vs `v9.2d` `334103e7`, `-1.248226 b` vs `73c76e18`)** in pure `-O2` freestanding C99 (`0` ZAM, `0` unbilled wide `u48_t` loop shifts, `nm -u = independent_uniform_random256` ONLY).
|Metric|Claimed|Derivation|
|---|---:|---|
|`time_log2`|**`81.102449607821`**|`ceil_12(log2(153341278770377067914266004030/59,073))` (`-0.496916 b` vs best valid `b737d506`, `-0.924422 b` vs `v9.3`)|
|`B_win`|**`208,154,903,204`**|`P=164,169,158,881` + `C=23,100,319,290` + `W=20,748,980,754` + `F=132,147,767` + `T=4,296,512` (`+4546` exit)|
|`G_WIN`|**`735,547,357,749,136,583`**|`ceil(-ln(0.61)/(162.746933*2^-67.714634-2^-82.5))` (`0x0a35306cbe1d4cc7ULL`)|
|`preprocessing_log2`|**`71.743278216059`**|`B_pre=233489716147583165325687552` (`12` rows: exhibited counter-bounded `p0_discover_advice_h930()`, `CAP_DISC_STEPS=2^50` + startup + output)|
|`memory_log2_bytes`|**`20` (`<=1 MiB`)**|`ALLOC=668,983` + stack `6,088` + staging `256` + guard `32` = **`675,359 B`** (`+373,217 B` margin)|
|`nonuniform_advice_log2_bytes`|**`9` (`<=512 B`)**|`176 B` Hit7 tape (`c6641e451ca52ec8...`) + `88 B` literals (`264 B`)|
|`success_probability`|**`0.39`**|Conditional Thm 4A (`B=500`, `ov_exact=2^-82.785953<2^-82.5`) under `H1`–`H9`|
## 2. Target Definition & Probability Space
Target: `sha256-r39-prefix-v1` (`ordinary-collision`, unmodified 39R FIPS-180-4 SHA-256). Each Super-Window draws two independent uniform 256-bit words (`b0_lo,b0_hi`) via `independent_uniform_random256` (cap `0`, worst-case `<= 2 x 735,547,357,749,136,583 = 1,471,094,715,498,273,166` draws), iterates `W_CV_WIN=98,304` Block-0 CVs, searches Block-1 pairs `(M_L,M_R)` (`M_L!=M_R`), and checks full 256-bit `compress39(CV_1,M_L)==compress39(CV_1,M_R)` (target compressions `2*CAP_G1=64` per SW). Within-window dependence is disclosed in `H7`.
## 3. `Hit7_EL8SWAP` Architecture & 6C `S3B` Engine
1. **`Hit7_EL8SWAP` Core (`E200_P0M9`, 176 B advice):** Uses `dM8=0x80000000`, `dM9=0xeeffe000`, `dM10=0x80000000`, `dM11=0xebfbc9a8`, `dM12=0xffdfd000` (exact R27 closure `ds0(W12,dM12)+dM11==0 mod 2^32`, Step-9 `dS1(E8,0x80000000)=0x01efffc0`, Step-18 `E_MASK=0x01186a41`, `E_VAL=0x00082040`, `A_MASK=A_VAL=0x06020000`, `dE19=0x00100040`, `dA18=0x80000000`, `dW24=0x06020000`).
2. **6-Corner `S3B` Hyper-DAGs (`y22,y23` split):** Evaluates all 6 `(m3 in {0,1,2}) x (dtp in {0,1})` corners in a single shared `u16` Boolean DAG per `(y22,y23)` quadrant (`0` raw `^`, `0` ternaries, `0` ZAM), feeding `h930_drain_one_corner` -> `d19_recon_and_claw` -> `e8_stage2_hit7_4hi` -> `stage3_check_y` -> `step18_ok` -> `test_verified_good_pair` (`CAP_G1=32`, `V10_TARGET_COMPRESSIONS=64`, `V86_CAP_S18_CHK=500` strictly counting `s17_hits`).
3. **Audit Hygiene (`0` ZAM, `0` unbilled wide `u48_t` loop shifts):** All `18` online caps (`6` direct + `12` LFSR5/LFSR6) are enforced in source; all `while`-loop exits and the 2-bit `(qi0,qi1)` XOR counter (`AUDIT_qi_2bit_xor`) are explicitly billed in Table 8.1A. Zero `zam_variable_index`, zero `zam_deref`, zero `variable_shift`, zero `ternary_outside_select`, zero `dd_loop`.
## 4. Freestanding Architecture, Peak RAM (`<=1 MiB`) & Exhibited Control Circuits
- **Appendix A (`h930_hit7_appA_final.c`):** `2518` lines, `384,810 B`, SHA-256 `e73349825afe41221d8fe3933e91ec76fd0ea385691a463fb176112582e88929`, standalone (inlined `h930_core_hit7.h`, locked `H930_G_WIN_LO=0x0a35306cbe1d4cc7ULL`), losslessly compacted from `1,054,920 B` (`_G256` binary-tree macro + 1-char local S3B op macros preserving exact topological order, `4/4` DAGs & `768` `OUT_BM` verified exact, exact `B_win` match via `audit_h930_elem.py`); `0` warnings `-std=c99 -ffreestanding -fno-builtin -O2 -Wall -Wextra -Werror`; `nm -u = U independent_uniform_random256` ONLY.
- **Appendix B (`h930_appB.c`):** `1,164 B`, SHA-256 `39bb6134d77f91bbf022f03479cda492d53d6953e9bc7679a1bfd5177283c4e9`, live `h930_ctrl_circuit_selftest()==0`.
- **Appendix C (`h930_appC_compact.c`):** `28,136 B`, SHA-256 `2f9ecc8c16c6528a064619087fb2b123c5e950d2b1a2e5fbd8a8f3d0440bfc3b`, exhibits both the counter-bounded freestanding `Hit7_EL8SWAP` advice discovery program `p0_discover_advice_h930()` (strict `CHG(sp, 1)` fuel counter capped at `CAP_DISC_STEPS = (1ULL << 50)` inside `<= 144 KiB` static `.bss`, `0` batch charges, `0` uncharged long loops) and the live straight-line algebraic verifier `h930_verify_hit7_advice()==0` (verifying all `22` words `V86_ADV_MEM64[0..21]`, including `dA18 == 0x80000000`, `dE18 == 0`, R27 `ds0(W12)+dM11 == 0`, Step-9 `dS1(E8) == 0x01efffc0`, `E_MASK/E_VAL`, `f0 == 0x76fa8983`, and `f9 == 0x06020000`).
#### Table 4.2A — Online 1-Hot CFG (`cfg_1hot_online`, `5 g/dec`)
|Owner|Dec/SW|Gates/SW|
|---|---:|---:|
|`fin_one_byte`|3,168,328,987|15,841,644,935|
|`h930_drain_one_corner`|780,199,020|3,900,995,100|
|`h930_s2_fin_6b`|285,408,000|1,427,040,000|
|`h930_s2_eval_pair`|193,245,000|966,225,000|
|`push_s1_10a_all8`|42,312,867|211,564,335|
|`push_bb6_univ_branchless`|33,873,000|169,365,000|
|`stage3_check_y`|29,756,328|148,781,640|
|`push_h7_raw`|29,376,384|146,881,920|
|`handle_true_claw`|21,454,938|107,274,690|
|`e8_stage2_hit7_4hi`|12,883,000|64,415,000|
|`flush_h7_u16`|7,038,001|35,190,005|
|`commit_h7_bank`|6,120,100|30,600,500|
|`dec_hi_FIN25`|4,530,159|22,650,795|
|`dec_hi_FIN29`|2,265,080|11,325,400|
|`v86_run_online_window`|1,102,498|5,512,490|
|`dec_hi_BM`|800,001|4,000,005|
|`h930_s3b_6c_eval`|612,000|3,060,000|
|`dec_hi_S2Y`|287,742|1,438,710|
|`dec_hi_RU4S2`|133,175|665,875|
|`dec_hi_S3MASK`|100,323|501,615|
|`dec_hi_PUSH`|52,033|260,165|
|`dec_hi_F10PRE`|36,001|180,005|
|`dec_hi_D19`|33,839|169,195|
|`dec_hi_S3LANE`|33,001|165,005|
|`dec_hi_CLAW`|31,968|159,840|
|`dec_hi_F9`|31,968|159,840|
|`stage3_test_w11_post`|11,502|57,510|
|`flush_partial_if_nonempty`|4,608|23,040|
|`step18_ok`|1,500|7,500|
|`test_verified_good_pair`|577|2,885|
|`mark_cv_done`|256|1,280|
|`v86_find_sha256_r39_collision`|2|10|
|`d19_recon_and_claw`|0|0|
|`compress39_reg`|0|0|
|`compress39_b0_w15_reg`|0|0|
|`init_b0_prefix15_reg`|0|0|
|`h930_s3b_6c_q0..q3`|0|0|
|`s1_10a_d18_d17_u64_fast`|0|0|
|`s1_10a_d18_d17_u64_slow`|0|0|
|**TOTAL `cfg_1hot_online`**|**`4,620,063,858`**|**`23,100,319,290`**|
#### Table 4.2B — `3g/bit` Write-Enable Mux (`cfg_scalar_wemux_online`)
|Owner|Sites|Bits/SW|Gates/SW|
|---|---:|---:|---:|
|`fin_one_byte`|26|2,676,812,022|8,030,436,066|
|`h930_s3b_6c_q0`|198|969,408,000|2,908,224,000|
|`h930_drain_one_corner`|28|819,589,017|2,458,767,051|
|`h930_s2_eval_pair`|3|475,680,000|1,427,040,000|
|`flush_h7_u16`|53|472,464,000|1,417,392,000|
|`handle_true_claw`|20|464,895,010|1,394,685,030|
|`commit_h7_bank`|2|244,804,000|734,412,000|
|`push_h7_raw`|3|244,803,200|734,409,600|
|`dec_hi_FIN25`|1|144,965,088|434,895,264|
|`v86_run_online_window`|117|77,231,866|231,695,598|
|`dec_hi_FIN29`|1|72,482,560|217,447,680|
|`d19_recon_and_claw`|2|67,136,000|201,408,000|
|`e8_stage2_hit7_4hi`|2|47,568,000|142,704,000|
|`s1_10a_d18_d17_u64_fast`|8|40,091,648|120,274,944|
|`stage3_check_y`|11|28,849,010|86,547,030|
|`dec_hi_BM`|1|25,600,032|76,800,096|
|`s1_10a_d18_d17_u64_slow`|8|10,240,000|30,720,000|
|`push_s1_10a_all8`|6|9,678,005|29,034,015|
|`dec_hi_S2Y`|1|9,207,744|27,623,232|
|`dec_hi_RU4S2`|1|4,261,600|12,784,800|
|`dec_hi_S3MASK`|1|3,210,336|9,631,008|
|`dec_hi_PUSH`|1|1,665,056|4,995,168|
|`dec_hi_F10PRE`|1|1,152,032|3,456,096|
|`dec_hi_D19`|1|1,082,848|3,248,544|
|`dec_hi_S3LANE`|1|1,056,032|3,168,096|
|`dec_hi_CLAW`|1|1,022,976|3,068,928|
|`dec_hi_F9`|1|1,022,976|3,068,928|
|`stage3_test_w11_post`|3|240,500|721,500|
|`test_verified_good_pair`|13|77,920|233,760|
|`flush_partial_if_nonempty`|9|27,648|82,944|
|`init_b0_prefix15_reg`|33|1,504|4,512|
|`v86_find_sha256_r39_collision`|1|256|768|
|`mark_cv_done`|1|32|96|
|**TOTAL `cfg_scalar_wemux_online`**|All|**`6,916,326,918`**|**`20,748,980,754`**|
#### Table 4.2C — `K_f>1` Call-Frame Mux (`call_frame_mux_online`)
|Callee|`K_f`|`w_arg`|`w_ret`|Calls/SW|g/call|Gates/SW|
|---|---:|---:|---:|---:|---:|---:|
|`compress39_reg`|2|768|256|64|2,566|164,224|
|`d19_recon_and_claw`|4|0|1|1,049,000|15|15,735,000|
|`flush_h7_u16`|8|0|1|306,001|31|9,486,031|
|`stage3_check_y`|48|0|1|558,000|191|106,578,000|
|`store_u256_be`|8|320|0|8|6,744|53,952|
|`store_u32_be`|8|96|0|64|2,040|130,560|
|**TOTAL `call_frame_mux_online`**|—|—|—|—|—|**`132,147,767`**|
## 5. Exact Zero-MC Rational `fractions.Fraction` `P5a` Tail (`p_tail_T1 = 2^-67.714634`, `0.0 b` Gap)
Unlike prior GPU Monte Carlo tail bounds (`v9.3` `-73.194017 b`, `f5d68b55` `-73.191912 b`), `Hit7_EL8SWAP` is certified end-to-end over R18..R38 by exact integer dynamic programming and exact rational arithmetic (`fractions.Fraction`, `0.0 b` LB-UB gap, zero MC, independently re-verified in `experiments/verify_h930.py` in `<0.2s`):
- **Mode 1A (Coupled 96-state `(E18,A18)` DP, recomputed live from 176 B tape in `verify_h930.py`):** Exact `524,288 / 2^32 = 2^-13.000000` Step-19 solutions; `step18_ok` retains the exact `131,072 / 2^32` (`2^-15`) R20-alive quarter of the `524,288` (`2^-13`) Step-19 solutions; an offline exhaustive `2^32` verification (not shipped in the 20s sandbox) confirms the excluded `393,216` solutions have `0` R20..R25 completions (`0` FN on all tail-completable witnesses).
- **Mode 1B (Coupled R20..R21 exact-DP) + 2 A-rail MSBs:** `num20_21_t1 = 81,254,398,867,275,776`, `uncov20_21_t1 = 0`, `a_rail_msb_bits_pow2 = 2` -> exact `log2(P_M1ab) = -41.826705`. Note: the `21` nonzero `(C19, C20)` sector multiplicities `weight_m1b` (summing to `81,239,931,417,001,984`; the remaining `14,467,450,273,792` completions lie in `num67 = 0` dead sectors) are embedded exact-DP certificate data in `experiments/verify_h930.py`, verified alongside the live-recomputed 96-state M1a DP and 78 live-recomputed `r22_dp` counts.
- **R22..R25 (78 live-recomputed 16-state subcube DPs):** `experiments/verify_h930.py` recomputes all `78` exact `r22_dp` counts from first principles and dots them with the `21` nonzero `weight_m1b` sector weights to assemble `num20_25_cond = 674981706752757859719190650290176` (`uncov20_25_cond = 0`) -> exact conditional `log2(P_R22_25) = -14.116748` (`P_R18_25 = 674981706752757859719190650290176 / 2^165`).
- **R26 (All 16 strong Hit7 classes over 110 carry-extinction subcubes of `dW24=0x06020000` + GF(2) rank):** Tier-1 (`T1_a/b`, `ds0=0x40017cc1/0xc0017cc1`) = `9,830,400 / 2^32` (`-8.771181 b`), with exact 50/50 `b31` split (`b31_0 = b31_1 = 4,915,200`) verified on ALL 16 strong classes (Section 6).
- **R28 (Exact Hit7 `dW12 = V86_DM12 = 0xffdfd000` -> `tgt_ds1_w26 = -dW12 = 0x00203000`):** Exact `ds1(W26, 0x80000000) == 0x00203000` count = `536,870,912 / 2^32 = 1/8 = -3.000000 b`.
- **Exact Assembled Tier-1 Rational Product:** `P5a_T1 = (674981706752757859719190650290176 / 2^165) * (9,830,400 / 2^32) * (1/8) = 43,908,997,970,958,825 / 2^123 = 2^-67.714633870` (gap `0.000000 b`; conservative `floor_6` **`p_tail_T1 >= 2^-67.714634`**).
## 6. All 16 Strong `Hit7_EL8SWAP` R26 `W[11]` Classes & Exact 50/50 `b31` Split
Every strong `W[11]` class emitted by `Hit7_EL8SWAP` is weighted by its exact `2^32` R26 count relative to Tier-1 (`9,830,400 = 600*2^14`), with exact `b31_0 == b31_1 == count/2` verified in `experiments/verify_h930.py`:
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
(Eight weak `1,536`-count classes contribute `1536/9830400 = 0.000156` each; dropping non-Tier-1 classes gives Tier-1-only sensitivity `81.738850144191`.)
## 7. Algebraic Invariants & Exact Zero-Gap Verification
All core Hit7_EL8SWAP algebraic identities (`ds0(W12,0xffdfd000)+0xebfbc9a8==0`, `dS1(E8,0x80000000)==0x01efffc0`, `E_MASK/E_VAL` containment, `EL15..ER17` Step-18 closure, 16-class exact `2^32` R26 counts & 50/50 `b31` split, R28 `0x00203000=1/8`, 78 exact R22..R25 subcube DPs, and LFSR5/LFSR6 periods) are verified deterministically in Appendix C and `experiments/verify_h930.py` (`0` MC gap).
## 8. Gate-Ledger Accounting (`hashsmash-gate-ledger-v3`, Elementary Zero-LP Site Matrix)
Zero-LP AST-derived closed-form ledger (`audit_h930_elem.py`, `0` AST errors, `89` sites, `33` integer primitive rows, `0` ZAM, `0` variable shifts, `0` ternaries, `0` `dd_loop`). Explicitly bills `EXIT_push_while`, `EXIT_bm_while`, `AUDIT_qi_2bit_xor`, `AUDIT_s3b_4way_dispatch`, `EXIT_s3lane_while` (note `fin_one_byte` unrolls `H930_FIN_BIT(0u..7u)` without a `while` loop). Fast-vs-slow S1 dominance: total S1 calls per SW equal `W_CV_WIN = 98,304`, split between `S1_SLW` (capped at `20,000`, `97,857 g/call`) and fast S1 (`44,992 g/call`); because `97,857 > 44,992`, billing `20,000` slow + `78,304` fast is a strict upper bound even when dynamic slow calls are `< 20,000` and fast calls exceed `78,304`.
### 8.1A Complete Elementary Site Operation Matrix
|Site|Mult|`d`|`wb`|Total g/SW|Per-Exec Prims|
|---|---:|---:|---:|---:|---|
|`S0_outer_driver`|1|2|256|4952|1s3 32=1 64+5 64!=4 64<8|
|`FN_v86_run_online_window`|1|1082497|76591866|466234864|1a688128 1o393216 1x98304 8+98304 8=294912 8<98304 16+196608 16<98688 32+786816 32a294912 32o98304 32-196608 32<385 32x1081344|
|`FN_flush_partial_if_nonempty`|384|12|72|562176|1a4 1o32 8s16 32s8|
|`FN_push_s1_10a_all8`|98304|169|0|127107072|1o448|
|`FN_push_bb6_univ_branchless`|1613000|21|0|2785651000|1a172 1o84 1x186 32+3 32a2 32-3 32x6|
|`FN_push_h7_raw`|4896064|6|50|881291520|0|
|`FN_h930_drain_one_corner`|1836000|190|192|3703212000|1o483 8o1|
|`FN_d19_recon_and_claw`|1049000|0|64|375542000|1a13 1x121 32o1|
|`FN_handle_true_claw`|1049000|10|2|844445000|32+1 32=1 32-2 32x7|
|`FN_e8_stage2_hit7_4hi`|991000|13|48|7496915000|8a24 8o2 8x78 16a30 16o4 16x152 32a6 32o2 32-6 32x74|
|`FN_h930_s2_eval_pair`|2973000|65|160|75207981000|1a9 1x3 16a100 16o33 16x377 32a100 32o33 32x377|
|`FN_h930_s2_fin_6b`|47568000|6|0|1427040000|0|
|`FN_fin_one_byte`|285408000|8|0|11416320000|0|
|`FN_stage3_check_y`|558000|2|0|867690000|1a9 1o14 1x6 8a40 8o21 8x90 32-2|
|`FN_mark_cv_done`|32|8|1|1376|0|
|`FN_compress39_reg`|64|0|0|4516608|32+350 32a78 32x443|
|`FN_step18_ok`|500|3|0|968000|1o1 32+7 32!=4 32-3 32x4|
|`FN_dec_hi_S3MASK`|100323|1|32|31902714|32=1 32-1|
|`FN_dec_hi_S3LANE`|33001|1|32|10494318|32=1 32-1|
|`FN_dec_hi_F10PRE`|36001|1|32|11448318|32=1 32-1|
|`FN_dec_hi_S2Y`|287742|1|32|91501956|32=1 32-1|
|`FN_dec_hi_FIN29`|2265080|1|32|720295440|32=1 32-1|
|`FN_dec_hi_FIN25`|4530159|1|32|1440590562|32=1 32-1|
|`FN_dec_hi_CLAW`|31968|1|32|10165824|32=1 32-1|
|`FN_dec_hi_F9`|31968|1|32|10165824|32=1 32-1|
|`FN_dec_hi_D19`|33839|1|32|10760802|32=1 32-1|
|`FN_dec_hi_RU4S2`|133175|1|32|42349650|32=1 32-1|
|`FN_dec_hi_BM`|800001|1|32|254400318|32=1 32-1|
|`FN_h930_s3b_6c_eval`|306000|2|0|3060000|0|
|`FN_commit_h7_bank`|1224020|5|200|820093400|8=3|
|`FN_dec_hi_PUSH`|52033|1|32|16546494|32=1 32-1|
|`FN_compress39_b0_w15_reg`|98304|0|0|3996254208|32+206 32a46 32x233|
|`FN_init_b0_prefix15_reg`|1|0|1504|33728|32+144 32a32 32x188|
|`MX_h930_s3b_6c_q0_q3`|306000|0|3168|26761536000|16a1034 16o954 16x2884|
|`FN_s1_10a_d18_d17_u64_fast`|78304|0|512|3523053568|1a16 1o16 1x24 8+19 8a2 8-1 8x2 64a163 64o41 64x463|
|`FN_s1_10a_d18_d17_u64_slow`|20000|0|512|1957140000|1a16 1o16 1x25 8+19 8a2 8-1 8x2 64a416 64o48 64x1029|
|`CAP_BM_att+loop`|50400001|3|6|3376800067|1a16 1o17 1x1|
|`CAP_BM_post`|50400000|3|0|5997600000|1a19 1o3 1x82|
|`CAP_BM_wrap`|800001|1|0|4000005|0|
|`CAP_CLAW_att`|991001|1|5|24775025|1a4 1x1|
|`CAP_CLAW_post`|991000|9|457|5826089000|1o7 8o1 16o1 32+11 32a4 32-13 32x19|
|`CAP_CLAW_wrap`|31968|1|0|159840|0|
|`CAP_D19_att`|1049001|1|5|26225025|1a4 1x1|
|`CAP_D19_post`|1049000|1|88|282181000|0|
|`CAP_D19_wrap`|33839|1|0|169195|0|
|`CAP_F10PRE_att`|1116001|1|5|27900025|1a4 1x1|
|`CAP_F10PRE_post`|1116000|1|0|350424000|1a1 32-2|
|`CAP_F10PRE_wrap`|36001|1|0|180005|0|
|`CAP_F10_HIT_att`|3001|1|0|390130|32<1|
|`CAP_F10_HIT_post`|3000|1|32|6753000|1a2 1x6 32+3 32a3 32-8 32x11|
|`CAP_F9_att`|991001|1|5|24775025|1a4 1x1|
|`CAP_F9_post`|991000|0|0|152614000|32-1|
|`CAP_F9_wrap`|31968|1|0|159840|0|
|`CAP_FIN25_att`|285400001|1|6|8276600029|1a5 1x1|
|`CAP_FIN25_post`|285400000|1|0|10274400000|1a5 1x26|
|`CAP_FIN25_wrap`|4530159|1|0|22650795|0|
|`CAP_FIN29_att`|142700001|1|6|4138300029|1a5 1x1|
|`CAP_FIN29_post`|142700000|1|0|8990100000|1a8 1o3 1x47|
|`CAP_FIN29_wrap`|2265080|1|0|11325400|0|
|`CAP_FL_H7_att`|306001|1|0|39780130|32<1|
|`CAP_FL_H7_post`|306000|22|1544|1679022000|1o7 8o1 16a17 16o6 16x13 32+1|
|`CAP_G1_att`|33|1|0|4290|32<1|
|`CAP_G1_post`|32|17|2435|758368|1o7 8o1 16o1 32+15 32a15 32o1 32-72 32x66 64o3 64x1|
|`CAP_PUSH_att+loop`|1613001|2|5|150009093|1a8 1o17 1x1 8a1 8-1|
|`CAP_PUSH_post`|1613000|10|1|333891000|32-1|
|`CAP_PUSH_wrap`|52033|1|0|260165|0|
|`CAP_RU4S2_att`|8390001|1|6|243310029|1a5 1x1|
|`CAP_RU4S2_post`|8390000|0|2|696370000|1a6 1o2 1x69|
|`CAP_RU4S2_wrap`|133175|1|0|665875|0|
|`CAP_S18_CHK_att`|501|1|0|65130|32<1|
|`CAP_S18_CHK_post`|500|10|289|2244500|32+7 32a4 32-11 32x21|
|`CAP_S1_SLW_att`|20001|1|0|2600130|32<1|
|`CAP_S1_SLW_post`|20000|0|32|5000000|32+1|
|`CAP_S2Y_att`|8920001|1|5|223000025|1a4 1x1|
|`CAP_S2Y_post`|8920000|1|0|4254840000|1a18 1o8 1x80 16+2 32-1 32x2|
|`CAP_S2Y_wrap`|287742|1|0|1438710|0|
|`CAP_S3LANE_att+loop`|1023001|2|5|37851037|1a4 1o7 1x1|
|`CAP_S3LANE_post`|1023000|1|8|86955000|1a4 1o10 8a1 8-1|
|`CAP_S3LANE_wrap`|33001|1|0|165005|0|
|`CAP_S3MASK_att+loop`|3110001|2|5|292340094|1a4 1x1 32o2|
|`CAP_S3MASK_post`|3110000|6|0|4885810000|1o7 1x1 8!=1 8o1 16o1 32+4 32a1 32o5 32-3 32x7|
|`CAP_S3MASK_wrap`|100323|1|0|501615|0|
|`CAP_S3_KP_att`|558001|1|0|72540130|32<1|
|`CAP_S3_KP_post`|558000|2|104|265608000|32+1|
|`EXIT_push_while`|6291456|1|0|75497472|1o7|
|`EXIT_bm_while`|117504000|1|0|1410048000|1o7|
|`AUDIT_qi_2bit_xor`|117504000|0|0|117504000|1x1|
|`AUDIT_s3b_4way_dispatch`|306000|0|0|1836000|1a4 1o2|
|`EXIT_s3lane_while`|558000|1|0|6696000|1o7|
|**SUM (89 sites)**|—|**`4,620,063,858`**|**`6,916,326,918`**|**`208,018,458,925`**|Exact dot product|
### 8.1B Complete 33-Row Online Integer Primitive Totals
|Ledger ID|W|Op|Count/SW|Cap|Gates/SW|Sites|
|---|---:|---|---:|---:|---:|---:|
|`int1_and`|1|and|7139206595|1|7139206595|29|
|`int1_or`|1|or|3547098517|1|3547098517|25|
|`int1_select`|1|select|3|3|9|1|
|`int1_xor`|1|xor|20620636612|1|20620636612|27|
|`int8_add`|8|add|1966080|34|66846720|3|
|`int8_and`|8|and|48936609|8|391492872|6|
|`int8_equal`|8|equal|3966972|15|59504580|2|
|`int8_not_equal`|8|not_equal|3110000|15|46650000|1|
|`int8_or`|8|or|19943032|8|159544256|7|
|`int8_select`|8|select|6144|24|147456|1|
|`int8_subtract`|8|subtract|2734305|34|92966370|4|
|`int8_ucompare`|8|unsigned_compare|98304|29|2850816|1|
|`int8_xor`|8|xor|127714608|8|1021716864|4|
|`int16_add`|16|add|18036608|74|1334708992|2|
|`int16_and`|16|and|648636000|16|10378176000|4|
|`int16_or`|16|or|399934032|16|6398944512|7|
|`int16_ucompare`|16|unsigned_compare|98688|61|6019968|1|
|`int16_xor`|16|xor|2157935000|16|34526960000|4|
|`int32_add`|32|add|51189464|154|7883177456|15|
|`int32_and`|32|and|318379400|32|10188140800|12|
|`int32_equal`|32|equal|9384291|63|591210333|14|
|`int32_not_equal`|32|not_equal|2000|63|126000|1|
|`int32_or`|32|or|123008338|32|3936266816|7|
|`int32_select`|32|select|3072|96|294912|1|
|`int32_subtract`|32|subtract|58533202|154|9014113108|27|
|`int32_ucompare`|32|unsigned_compare|887923|125|110990375|7|
|`int32_xor`|32|xor|1293677328|32|41397674496|15|
|`int64_add`|64|add|5|314|1570|1|
|`int64_and`|64|and|21083552|64|1349347328|2|
|`int64_not_equal`|64|not_equal|4|127|508|1|
|`int64_or`|64|or|4170560|64|266915840|3|
|`int64_ucompare`|64|unsigned_compare|8|253|2024|1|
|`int64_xor`|64|xor|56834784|64|3637426176|3|
### 8.2 Direct Components, Target Calls, Random Draws & Exact Totals
- **Target (`target_compressions`):** `64 x 735,547,357,749,136,583` (`2*CAP_G1` conservative double-charge, `CAP_G1=32`) -> `3160288049137458318498496` gates (`64` per SW).
- **RNG (`independent_uniform_random256`):** `<= 2 x 735,547,357,749,136,583 = 1,471,094,715,498,273,166` (`worst_case`, cap `0`).
- **CFG (`cfg_1hot_online`):** `23100319290` g/SW (`5 x 4,620,063,858`, Table 4.2A) x `735547357749136583`.
- **WE (`cfg_scalar_wemux_online`):** `20748980754` g/SW (`3 x 6,916,326,918`, Table 4.2B) x `735547357749136583`.
- **Frame (`call_frame_mux_online`):** `132147767` g/SW (`6` callees, Table 4.2C) x `735547357749136583`.
- **Exit (`outer_driver_exit_check`):** `4546` gates once.
- **Exact Totals:** `B_win = 208154903204` x `G_WIN = 735547357749136583` + `4546` + `B_pre = 233489716147583165325687552` = **`B_total = 153341278770377067914266004030`** -> **`time_log2 = 81.102449607821`** (`D = 59,073`).
### 8.3 Static Worst-Case Offline Bounds (Appendix A & Appendix C)
Exhibited counter-bounded offline ceiling `M_off = 2,048*(2^50+1,024)+2^15+256 = 2,305,843,009,215,824,128` (`CAP_DISC_STEPS = 2^50`, `1,024`, `2,048`, `8,192`, `2^20`, `2^15`, `256`, `4`, `6`; `CHG(sp, 1)` on every loop `> 64` iters and entry, incl. both 1,024-iter `paar` loops and `cy`; longest uncharged segment `<= 3,000 < 8,192` non-mem, `<= 260 < 2,048` 4x-straddled `ab=15` mem, `<= 420` branches — `disc_w11_hint_h930_bounded` ~2,734 source non-mem ops; staged Hit7 reachability emits isomorphic Hit7 core + canonical `c6641e45...` within `61,202,827 < 2^50` steps, concrete witness found offline via SAT + `EL8_fiber` `< 2^40` ops; `B_pre = 233,489,716,147,583,165,325,687,552`, `preprocessing_log2 = 71.743278216059`, `< 0.003 b` impact):
|Offline ID|Count|Cap|Rationale|
|---|---|---|---|
|`preproc_advice_disc_nonmem`|`(2^50+1024)*8192`|`integer_caps_by_width:signed_divide:64:ab=-`|Exhibited AppC `h930_appC_compact.c` `p0_discover_advice_h930()`: static max `<= 3,000 < 8,192` non-mem ops per `CHG(sp, 1)` step (`program_enforced_limit`).|
|`preproc_advice_disc_mem`|`(2^50+1024)*2048`|`addressed_memory_caps:store:64:ab=15`|Exhibited AppC `h930_appC_compact.c` `p0_discover_advice_h930()`: static max `<= 260 < 2,048` 4x-straddled `ab=15` ops per `CHG(sp, 1)` step (App P, `program_enforced_limit`).|
|`preproc_startup_nonmem`|`2^20`|`integer_caps_by_width:signed_divide:64:ab=-`|AppA `v86_startup_init()` + AppC `h930_verify_hit7_advice()` straight-line check `< 2,048` ops (`worst_case`); `f0` argmax runs inside `vrf(&sp)` under `2^50`.|
|`preproc_startup_mem`|`2^15`|`addressed_memory_caps:store:64:ab=15`|Exhibited AppA startup scalar stores `<= 144` (`worst_case`).|
|`found_output_serial_stores`|`256`|`addressed_memory_caps:store:8:ab=59`|Exhibited AppA `store_u256_be/u32_be` (`256` caller byte stores, `ab=59`, `worst_case`).|
|`preproc_subword_ea_add`|`4*M_off`|`integer_caps_by_width:add:64:ab=-`|Subword/straddle EA adds across exhibited offline memory ops (`4 * M_off`).|
|`preproc_subword_bounds`|`4*M_off`|`integer_caps_by_width:unsigned_compare:64:ab=-`|Subword/straddle bounds checks across exhibited offline memory ops (`4 * M_off`).|
|`preproc_subword_shift_align`|`4*M_off`|`old_word_ram_primitive_caps:variable-logical-shift256:None:ab=-`|Subword/straddle shifts across exhibited offline memory ops (`4 * M_off`).|
|`preproc_subword_mask_and`|`6*M_off`|`old_word_ram_primitive_caps:and256:None:ab=-`|Subword/straddle masks across exhibited offline memory ops (`6 * M_off`).|
|`preproc_subword_merge_or`|`4*M_off`|`old_word_ram_primitive_caps:or256:None:ab=-`|Subword/straddle merges across exhibited offline memory ops (`4 * M_off`).|
|`preproc_subword_ctrl`|`4*M_off`|`old_word_ram_primitive_caps:conditional-branch256:None:ab=-`|Subword/straddle RMW branches across exhibited offline memory ops (`4 * M_off`).|
|`preproc_offline_ctrl`|`(2^50+1024)*8192+2^20`|`old_word_ram_primitive_caps:conditional-branch256:None:ab=-`|All offline control branches across exhibited AppC + AppA startup.|
### 8.4 `ab = 15` `readelf -SW` Memory Map (`<= 1 MiB`, `0 B` Gap)
Unified freestanding ELF (`readelf -SW` = `size -B` = **`668,983 B`**, `0 B` gap; AppA worst-case `-fstack-usage` call chain `6,000 B`, AppC `6,088 B`, `256 B` staging, `32 B` guard):
|Region|Bytes|Word Range|
|---|---:|---|
|`.text + .text.unlikely`|`572,695`|`[0..17,896]`|
|`.rodata (+ cst)`|`388`|`+13`w|
|`.eh_frame + .note`|`5,276`|`+165`w|
|`.data: V86_ADV_MEM64[24]`|`192`|`+6`w|
|`.bss: AppA + AppC + align`|`90,432`|`+2826`w|
|`Worst-case stack (AppA chain)`|`6,088`|`+191`w|
|`Staging (ab=59) + guard`|`288`|`+9`w|
|**TOTAL (`+373,217 B` headroom)**|**`675,359`**|**`[0..21,104] subset [0..32,767]`**|
## 9. Verification, Held-Out `128`-SW Panel (`μ - 5·SE`), Caps & Overlap
- **Executed Held-Out `128`-SW Panel (`seeds 3001..3128`, SHA-256 `755b9ce7d897b2b4...`, raw `w600` uint32 SHA-256 `2ce0b8b838407385...`):** All `128/128` SWs satisfy `rc=0`, `ab=0`, `fp=0`, `b0fp=0`, `z26=0`, every dynamic counter strictly `<=` billed cap (`s17_hits` min `171`, max `276`, mean `220.8`, `< B = 500`). Exact `2^18`-normalized Tier-1-equivalent yield `w_i = w600_i / 600` (`600 * 2^14 = 9,830,400`): **`mean = 169.470378`, `sd = 15.213418`, `SE = 1.344689`, `w_lcb = floor_6(μ - 5·SE) = 162.746933`** (embedded losslessly as `128` uint32s in `experiments/verify_h930.py`).
|Cap|Limit|Observed Mean ± SD (`n=128`)|Min / Max|Peak Util|
|---|---:|---:|---:|---:|
|`BM`|`50,400,000`|`49,105,305.1 +/- 27,495.5`|`49,032,881 / 49,177,374`|`97.6%`|
|`CLAW`|`991,000`|`967,169.5 +/- 1,146.2`|`964,534 / 969,698`|`97.9%`|
|`D19`|`1,049,000`|`1,023,091.0 +/- 1,189.9`|`1,019,845 / 1,025,543`|`97.8%`|
|`F10PRE`|`1,116,000`|`1,088,052.6 +/- 1,707.6`|`1,084,496 / 1,092,134`|`97.9%`|
|`F10_HIT`|`3,000`|`1,769.6 +/- 118.9`|`1,404 / 2,070`|`69.0%`|
|`F9`|`991,000`|`967,169.5 +/- 1,146.2`|`964,534 / 969,698`|`97.9%`|
|`FIN25`|`285,400,000`|`278,545,372.4 +/- 330,729.4`|`277,784,492 / 279,230,195`|`97.8%`|
|`FIN29`|`142,700,000`|`139,272,156.1 +/- 164,637.7`|`138,875,116 / 139,605,730`|`97.8%`|
|`FL_H7`|`306,000`|`295,644.8 +/- 157.4`|`295,245 / 296,029`|`96.7%`|
|`G1`|`32`|`0.0 +/- 0.0`|`0 / 0`|`0.0%`|
|`PUSH`|`1,613,000`|`1,572,910.4 +/- 797.2`|`1,570,531 / 1,575,386`|`97.7%`|
|`RU4S2`|`8,390,000`|`8,183,815.2 +/- 5,476.0`|`8,163,550 / 8,199,743`|`97.7%`|
|`S18_CHK`|`500`|`220.8 +/- 19.2`|`171 / 276`|`55.2%`|
|`S1_SLW`|`20,000`|`16,565.9 +/- 103.1`|`16,305 / 16,819`|`84.1%`|
|`S2Y`|`8,920,000`|`8,704,273.4 +/- 10,605.3`|`8,681,242 / 8,728,542`|`97.9%`|
|`S3LANE`|`1,023,000`|`997,368.4 +/- 1,992.7`|`991,845 / 1,002,542`|`98.0%`|
|`S3MASK`|`3,110,000`|`2,963,001.3 +/- 7,947.2`|`2,937,532 / 2,979,229`|`95.8%`|
|`S3_KP`|`558,000`|`543,982.9 +/- 985.2`|`541,223 / 546,592`|`98.0%`|
### 9.2 Conditional `B=500` Theorem 4A Overlap (`H7`) & Amplification (`Pr>=0.39`)
Using deterministic upper bound `p_i <= p_M1a*p_R26_T1*p_R28 < 2^-24.77` (`< 2^-24`), `dg/dp_i >= 1 - 499*2^-24 - 249.5*2^-32 = 0.999970 > 0`; `PAIRS = 124,750`; `ov_exact = 2^-82.785953 < 2^-82.5`; `G_WIN * (162.746933*2^-67.714634 - 2^-82.5) >= -ln(0.61)` => `Pr >= 0.39`.
## 10. Explicit Heuristics (`H1`–`H9`), Attribution & Sensitivity Matrix
- **`H1-tail-smc-transfer`:** Exact rational `Hit7_EL8SWAP` `P5a_T1 = 43,908,997,970,958,825/2^123 = 2^-67.714634` (`0.0 b` gap) transfers from SFS/unanchored state distribution to fixed-IV Block-1.
- **`H2-w9-zero-borrow-transfer`:** Structured `4`-plane `W_9` introduces no material negative Steps `18..38` tail bias.
- **`H3-row26-class-weight-transfer`:** All 16 strong `W[11]` classes complete in proportion to their exact `2^32` R26 counts (Section 6; Tier-1-only sensitivity -> `81.738850144191`).
- **`H4-superwindow-yield-stability`:** `E[W_SW] >= 162.746933` & `0` aborts across all `18` hard caps (`128/128` held-out SWs, `0` aborts, `0` FP, `0` `b0fp`, `0` `z26`).
- **`H5-advice-construction-cost`:** `176 B` Hit7 tape (`c6641e451ca52ec8...`) + `88 B` literals (`264 B <= 512 B`, ELF `675,359 B <= 1 MiB`): `p0_discover_advice_h930()` exhibits a deterministic, counter-bounded (`CAP_DISC_STEPS = 2^50`) search verified via staged reachability to emit isomorphic Hit7 witnesses (canonical `W16/W17` -> `c6641e45...`) within `61,202,827 < 2^50` steps (concrete witness found offline via SAT + `EL8_fiber` `< 2^40` ops, over-billed by `2^50` `program_enforced_limit`, `B_pre = 233489716147583165325687552`, `preprocessing_log2 = 71.743278216059`); `h930_verify_hit7_advice()==0` checks all `44/44` halves.
- **`H6-statistical-lcb-validity`:** Exact rational `P5a` (`0.0 b` statistical error!) + `128`-SW `μ - 5·SE` yield margin (declared nominal allowance under `H8`, not a calibrated confidence interval; `10·SE` sensitivity -> `81.163225990146`, `+0.0608 b`).
- **`H7-within-window-overlap-dependence`:** Standard 39R SHA-256 PRF/avalanche premise (`B=500`, `ov_exact=2^-82.785953 < 2^-82.5`; breakdown -> `88.446750920749`).
- **`H8-conditional-declared-allowances`:** Held-out `w_lcb` (`5*SE` declared nominal allowance), `H1`–`H3`, `H7`, and loop-counter allowances are **conditional declared allowances with stated nominal margins — NOT calibrated population confidence bounds, proofs of population values, or claims of absence of participant selection bias** (`holdout_nonce=null`).
- **`H9-loop-counter-and-register-residency`:** Discloses compile-time shift-register loop masks (`dd_loop_structural`), zero unbilled wide `u48_t` loop shifts, explicit `AUDIT_qi_2bit_xor` billing, and zero online RAM (`ZAM`).
### 10.1 Attribution
H930 builds directly on the following declared dependencies (Section 10.2 leaderboard baselines are cited for comparison only): **Dariia Porechna (`@dariolina`, `ef0e26f8-c821-488c-9326-8eaf0b223028`)** for exact closed-form rational tail accounting, `K_31-NAF5`/`free_A1011`/`modW12` algebra, Double-Claw core architecture, and CFG verification discipline; **Jeremy Benisek (`@Jbenisek`, `76d8a279`, `d09c92ee`, `1fd20175`, `8d692357`, `a23476c3`, `72866c7e`, `73c76e18`)** for the foundational `k=4` claw-and-list framework, `W[17]` decoupling, Theorem 4A capped Super-Window amplification (`-ln(0.61)`), `O.1`–`O.15` D19 hoist / commit-multiplicity cuts, and the `D11 == 0 <-> dA7 == 0` Step-11..15 cancellation theorem; **mitchuski (`8f0b8121`)** for explicit control-flow circuit billing and deterministic verification script discipline; **soispoke (`7178e6ba`)** for `<= 1 MiB` total-allocated static RAM and `hashsmash-gate-ledger-v3` accounting discipline; and our own **Double-Claw `v6.1`–`v9.3` lineage (`3fc6b963`, `ed6457e1`, `da1014a2`, `8ece58b9`, `aed7b0df`, `334103e7`, `3029330d`)** for the 4-plane `D[B8,b5]`, `176 B` `V86_ADV_MEM64` layout, counter-bounded Appendix C template, elementary zero-LP site-matrix gate ledger, decoupled corner S3B, `u1` shift-carry, and `batch=256` CV buffering.
### 10.2 Sensitivity Table (120-Digit `Decimal`, vs best valid `b737d506` `81.599365241371` & `v9.3` `82.026871572533`)
|Scenario|`time_log2`|Δ vs Claimed|Δ vs `b737d506`|
|---|---:|---:|---:|
|**Claimed (`Hit7_EL8SWAP`, `128`-SW `5*SE`, exact `P5a` `-67.714634`, `ov=2^-82.5`)**|`81.102449607821`|`+0.000000`|`-0.496916`|
|Conservative `10*SE` yield LCB (`156.023488`)|`81.163225990146`|`+0.060776`|`-0.436139`|
|`B_pre` doubled (`2 * B_pre`)|`81.104644700086`|`+0.002195`|`-0.494721`|
|`B_pre = 2^88`|`81.103164424309`|`+0.000715`|`-0.496201`|
|`H3` dropped (Tier-1 only `5*SE=104.640799`)|`81.738850144191`|`+0.636401`|`+0.139485`|
|`H7` `ov=0` / `100x` / `1,000x`|`81.102449294376` / `81.102475003339` / `81.102706404679`|—|—|
|`H7` complete breakdown (no amp)|`88.446750920749`|`+7.344301`|`+6.847386`|
## Appendix A. Verbatim Standalone Freestanding C99 Implementation (`h930_hit7_appA_final.c`)
- Lines: `2518` | Bytes: `384,810` | SHA-256: `e73349825afe41221d8fe3933e91ec76fd0ea385691a463fb176112582e88929` | Compacted from `1,054,920 B`, `4/4` S3B DAGs & `768` `OUT_BM` exact, exact `audit_h930_elem.py` `B_win` match.
```c
/* H930 Hit7_EL8SWAP Freestanding C99 Double-Claw Engine (<=1 MiB RAM, nm -u = independent_uniform_random256 ONLY). */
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
#define V86_ADV_MEM64_INIT { 0xe00400002013fe40ULL, 0x5388f6c6569d0beaULL, 0x9835a0f05e2db960ULL, 0x8a4d80cb479a59f1ULL, 0xb8105c515b55a100ULL, 0xfe24c323992ddd74ULL, 0xe0f43016538d83d9ULL, 0x7d7caace3b283423ULL, 0x8febcbbeafffc9feULL, 0xc647ca46c045ca46ULL, 0xcfa71a15b079c1a7ULL, 0x907dc1a7542b7058ULL, 0x542b5258fbcdc570ULL, 0xfac58d717856f806ULL, 0x8aa1c091eeffe000ULL, 0xebfbc9a8ffdfd000ULL, 0x01186a4100082040ULL, 0x0602000000100040ULL, 0x76fa89833ffe3c0fULL, 0x00070c050000028fULL, 0x000710050000026fULL, 0x00070bc506020000ULL, 0x0000000000000000ULL, 0x0000000000000000ULL }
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
#define H930_G_WIN_LO 0x0a35306cbe1d4cc7ULL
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
#define LFSR6_L_FIN29 55u
#define LFSR6_HI_FIN29 2265079u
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
typedef uint8_t u1;
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
typedef uint64_t u128_v __attribute__((vector_size(16)));
typedef uint64_t u256_v __attribute__((vector_size(32)));
typedef union{u128_v v;struct{u64 w0,w1;};}u128_t;
typedef union{u256_v v;struct{u64 w0,w1,w2,w3;};}u256_t;
typedef struct{u16 lo;u8 hi;}u24_t;
typedef struct{u32 lo;u16 hi;}u48_t;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
#define LOCAL_NOINLINE_COLD static __attribute__((noinline, cold))
#define NOINLINE __attribute__((noinline))
#define V86_NOT_FOUND 0
#define V86_FOUND 1
#define V86_CAP_ABORT 3
extern void independent_uniform_random256(u256_t*out);
typedef struct{
u64 cvs_run,s1_slow,s1_pushes,flushes_h7;
u64 s15_bm_checks,ru4_s2_checks,d19_hits,f9_hits,claws;
u64 fin23_hits,fin25_hits,fin29_hits,s2y_lanes,f10_pre_hits;
u64 s3_kp_calls,s3_lane_trips,s3_mask_evals;
u64 f10_hits,s17_hits,s18_ok_hits,g1_hits,cap_aborts;
}v86_stats_t;
void v86_startup_init(void);
int v86_run_online_window(void);
int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]);
#ifdef V86_ENABLE_STATS
void v86_get_stats(v86_stats_t*out);
#endif
ALWAYS_INLINE u1 not1(u1 a){return(u1)((a^1u)&1u);}
ALWAYS_INLINE u1 x1(u1 a,u1 b){return(u1)((a^b)&1u);}
ALWAYS_INLINE u1 a1(u1 a,u1 b){return(u1)((a&b)&1u);}
ALWAYS_INLINE u1 o1(u1 a,u1 b){return(u1)((a|b)&1u);}
ALWAYS_INLINE u1 select1(u1 s,u1 a,u1 b){return s?a:b;}
ALWAYS_INLINE u8 add8(u8 a,u8 b){return(u8)(a+b);}
ALWAYS_INLINE u8 sub8(u8 a,u8 b){return(u8)(a-b);}
ALWAYS_INLINE u8 x8(u8 a,u8 b){return(u8)(a^b);}
ALWAYS_INLINE u8 xn8(u8 a,u8 b){return(u8)(~(a^b));}
ALWAYS_INLINE u8 a8(u8 a,u8 b){return(u8)(a&b);}
ALWAYS_INLINE u8 o8(u8 a,u8 b){return(u8)(a|b);}
ALWAYS_INLINE u8 n8(u8 a){return(u8)(~a);}
ALWAYS_INLINE u8 b8(u1 bit){return(u8)(0u-(u8)(bit&1u));}
ALWAYS_INLINE u8 select8(u1 s,u8 a,u8 b){return s?a:b;}
ALWAYS_INLINE u16 add16(u16 a,u16 b){return(u16)(a+b);}
ALWAYS_INLINE u16 sub16(u16 a,u16 b){return(u16)(a-b);}
ALWAYS_INLINE u16 x16(u16 a,u16 b){return(u16)(a^b);}
ALWAYS_INLINE u16 xn16(u16 a,u16 b){return(u16)(~(a^b));}
ALWAYS_INLINE u16 a16(u16 a,u16 b){return(u16)(a&b);}
ALWAYS_INLINE u16 o16(u16 a,u16 b){return(u16)(a|b);}
ALWAYS_INLINE u16 n16(u16 a){return(u16)(~a);}
ALWAYS_INLINE u16 b16(u1 bit){return(u16)(0u-(u16)(bit&1u));}
ALWAYS_INLINE u16 select16(u1 s,u16 a,u16 b){return s?a:b;}
ALWAYS_INLINE u32 add32(u32 a,u32 b){return a+b;}
ALWAYS_INLINE u32 sub32(u32 a,u32 b){return a-b;}
ALWAYS_INLINE u32 x32(u32 a,u32 b){return a^b;}
ALWAYS_INLINE u32 xn32(u32 a,u32 b){return ~(a^b);}
ALWAYS_INLINE u32 a32(u32 a,u32 b){return a&b;}
ALWAYS_INLINE u32 o32(u32 a,u32 b){return a|b;}
ALWAYS_INLINE u32 n32(u32 a){return ~a;}
ALWAYS_INLINE u32 b32(u1 bit){return 0u-(u32)(bit&1u);}
ALWAYS_INLINE u32 select32(u1 s,u32 a,u32 b){return s?a:b;}
ALWAYS_INLINE u64 add64(u64 a,u64 b){return a+b;}
ALWAYS_INLINE u64 sub64(u64 a,u64 b){return a-b;}
ALWAYS_INLINE u64 x64(u64 a,u64 b){return a^b;}
ALWAYS_INLINE u64 xn64(u64 a,u64 b){return ~(a^b);}
ALWAYS_INLINE u64 a64(u64 a,u64 b){return a&b;}
ALWAYS_INLINE u64 o64(u64 a,u64 b){return a|b;}
ALWAYS_INLINE u64 n64(u64 a){return ~a;}
ALWAYS_INLINE u64 b64(u1 bit){return 0ULL-(u64)(bit&1u);}
ALWAYS_INLINE u64 select64(u1 s,u64 a,u64 b){return s?a:b;}
ALWAYS_INLINE u1 nz8_u1(u8 x){
return o1(o1(o1((u1)(x&1u),(u1)((x>>1u)&1u)),
o1((u1)((x>>2u)&1u),(u1)((x>>3u)&1u))),
o1(o1((u1)((x>>4u)&1u),(u1)((x>>5u)&1u)),
o1((u1)((x>>6u)&1u),(u1)((x>>7u)&1u))));
}
ALWAYS_INLINE u1 nz16_u1(u16 x){return nz8_u1(o8((u8)x,(u8)(x>>8u)));}
ALWAYS_INLINE u1 nz32_u1(u32 x){return nz16_u1(o16((u16)x,(u16)(x>>16u)));}
ALWAYS_INLINE u1 nz64_u1(u64 x){return nz32_u1(o32((u32)x,(u32)(x>>32u)));}
ALWAYS_INLINE u8 ctz8_u1(u8 n){
u1 b0=(u1)(n&1u),b1=(u1)((n>>1u)&1u),b2=(u1)((n>>2u)&1u),b3=(u1)((n>>3u)&1u);u1 b4=(u1)((n>>4u)&1u),b5=(u1)((n>>5u)&1u),b6=(u1)((n>>6u)&1u);
u1 q1=b0,q2=o1(q1,b1),q3=o1(q2,b2),q4=o1(q3,b3),q5=o1(q4,b4),q6=o1(q5,b5),q7=o1(q6,b6);
u1 r2=not1(q4);u1 r1=o1(a1(not1(q2),q4),not1(q6));u1 r0=o1(o1(a1(not1(q1),b1),a1(not1(q3),b3)),o1(a1(not1(q5),b5),not1(q7)));
return(u8)((u8)r0|((u8)r1<<1u)|((u8)r2<<2u));
}
ALWAYS_INLINE u32 ctz32_v86(u32 x){return(u32)__builtin_ctz(x);}
ALWAYS_INLINE u64 pk2(u32 lo,u32 hi){return(u64)lo|((u64)hi<<32u);}
ALWAYS_INLINE u32 flip_bit30_const(u32 x){return x^0x40000000u;}
ALWAYS_INLINE u16 pack11_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10){
return(u16)(((u16)b0<<0u)|((u16)b1<<1u)|((u16)b2<<2u)|((u16)b3<<3u)|
((u16)b4<<4u)|((u16)b5<<5u)|((u16)b6<<6u)|((u16)b7<<7u)|
((u16)b8<<8u)|((u16)b9<<9u)|((u16)b10<<10u));
}
ALWAYS_INLINE u32 pack32_u1(
u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,
u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31)
{
return((u32)b0<<0u)|((u32)b1<<1u)|((u32)b2<<2u)|((u32)b3<<3u)|
((u32)b4<<4u)|((u32)b5<<5u)|((u32)b6<<6u)|((u32)b7<<7u)|
((u32)b8<<8u)|((u32)b9<<9u)|((u32)b10<<10u)|((u32)b11<<11u)|
((u32)b12<<12u)|((u32)b13<<13u)|((u32)b14<<14u)|((u32)b15<<15u)|
((u32)b16<<16u)|((u32)b17<<17u)|((u32)b18<<18u)|((u32)b19<<19u)|
((u32)b20<<20u)|((u32)b21<<21u)|((u32)b22<<22u)|((u32)b23<<23u)|
((u32)b24<<24u)|((u32)b25<<25u)|((u32)b26<<26u)|((u32)b27<<27u)|
((u32)b28<<28u)|((u32)b29<<29u)|((u32)b30<<30u)|((u32)b31<<31u);
}
ALWAYS_INLINE u64 pack64_32u1(
u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,
u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,
u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,
u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31)
{
u32 lo=pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,
b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);
return(u64)lo;
}
ALWAYS_INLINE u64 dup2_lo32_to_64(u32 v){
u64 r=0ULL;r|=((u64)((v>>0u)&1u)<<0u)|((u64)((v>>0u)&1u)<<1u);r|=((u64)((v>>1u)&1u)<<2u)|((u64)((v>>1u)&1u)<<3u);
r|=((u64)((v>>2u)&1u)<<4u)|((u64)((v>>2u)&1u)<<5u);r|=((u64)((v>>3u)&1u)<<6u)|((u64)((v>>3u)&1u)<<7u);
r|=((u64)((v>>4u)&1u)<<8u)|((u64)((v>>4u)&1u)<<9u);r|=((u64)((v>>5u)&1u)<<10u)|((u64)((v>>5u)&1u)<<11u);
r|=((u64)((v>>6u)&1u)<<12u)|((u64)((v>>6u)&1u)<<13u);r|=((u64)((v>>7u)&1u)<<14u)|((u64)((v>>7u)&1u)<<15u);
r|=((u64)((v>>8u)&1u)<<16u)|((u64)((v>>8u)&1u)<<17u);r|=((u64)((v>>9u)&1u)<<18u)|((u64)((v>>9u)&1u)<<19u);
r|=((u64)((v>>10u)&1u)<<20u)|((u64)((v>>10u)&1u)<<21u);r|=((u64)((v>>11u)&1u)<<22u)|((u64)((v>>11u)&1u)<<23u);
r|=((u64)((v>>12u)&1u)<<24u)|((u64)((v>>12u)&1u)<<25u);r|=((u64)((v>>13u)&1u)<<26u)|((u64)((v>>13u)&1u)<<27u);
r|=((u64)((v>>14u)&1u)<<28u)|((u64)((v>>14u)&1u)<<29u);r|=((u64)((v>>15u)&1u)<<30u)|((u64)((v>>15u)&1u)<<31u);
r|=((u64)((v>>16u)&1u)<<32u)|((u64)((v>>16u)&1u)<<33u);r|=((u64)((v>>17u)&1u)<<34u)|((u64)((v>>17u)&1u)<<35u);
r|=((u64)((v>>18u)&1u)<<36u)|((u64)((v>>18u)&1u)<<37u);r|=((u64)((v>>19u)&1u)<<38u)|((u64)((v>>19u)&1u)<<39u);
r|=((u64)((v>>20u)&1u)<<40u)|((u64)((v>>20u)&1u)<<41u);r|=((u64)((v>>21u)&1u)<<42u)|((u64)((v>>21u)&1u)<<43u);
r|=((u64)((v>>22u)&1u)<<44u)|((u64)((v>>22u)&1u)<<45u);r|=((u64)((v>>23u)&1u)<<46u)|((u64)((v>>23u)&1u)<<47u);
r|=((u64)((v>>24u)&1u)<<48u)|((u64)((v>>24u)&1u)<<49u);r|=((u64)((v>>25u)&1u)<<50u)|((u64)((v>>25u)&1u)<<51u);
r|=((u64)((v>>26u)&1u)<<52u)|((u64)((v>>26u)&1u)<<53u);r|=((u64)((v>>27u)&1u)<<54u)|((u64)((v>>27u)&1u)<<55u);
r|=((u64)((v>>28u)&1u)<<56u)|((u64)((v>>28u)&1u)<<57u);r|=((u64)((v>>29u)&1u)<<58u)|((u64)((v>>29u)&1u)<<59u);
r|=((u64)((v>>30u)&1u)<<60u)|((u64)((v>>30u)&1u)<<61u);r|=((u64)((v>>31u)&1u)<<62u)|((u64)((v>>31u)&1u)<<63u);
return r;
}
ALWAYS_INLINE u128_t dup2_u64_to_u128(u64 v){
u128_t r;
r.v=(u128_v){dup2_lo32_to_64((u32)v),dup2_lo32_to_64((u32)(v>>32u))};
return r;
}
ALWAYS_INLINE u24_t u24_mk(u16 lo,u8 hi){return(u24_t){lo,hi};}
ALWAYS_INLINE u24_t u24_x(u24_t a,u24_t b){return(u24_t){x16(a.lo,b.lo),x8(a.hi,b.hi)};}
ALWAYS_INLINE u24_t u24_a(u24_t a,u24_t b){return(u24_t){a16(a.lo,b.lo),a8(a.hi,b.hi)};}
ALWAYS_INLINE u24_t u24_o(u24_t a,u24_t b){return(u24_t){o16(a.lo,b.lo),o8(a.hi,b.hi)};}
ALWAYS_INLINE u24_t u24_n(u24_t a){return(u24_t){n16(a.lo),n8(a.hi)};}
ALWAYS_INLINE u24_t u24_b(u1 bit){return(u24_t){b16(bit),b8(bit)};}
ALWAYS_INLINE u24_t dup8_24(u8 x){return(u24_t){(u16)((u16)x|((u16)x<<8u)),x};}
ALWAYS_INLINE u48_t u48_mk(u32 lo,u16 hi){return(u48_t){lo,hi};}
ALWAYS_INLINE u48_t u48_x(u48_t a,u48_t b){return(u48_t){x32(a.lo,b.lo),x16(a.hi,b.hi)};}
ALWAYS_INLINE u48_t u48_xn(u48_t a,u48_t b){return(u48_t){xn32(a.lo,b.lo),xn16(a.hi,b.hi)};}
ALWAYS_INLINE u48_t u48_a(u48_t a,u48_t b){return(u48_t){a32(a.lo,b.lo),a16(a.hi,b.hi)};}
ALWAYS_INLINE u48_t u48_o(u48_t a,u48_t b){return(u48_t){o32(a.lo,b.lo),o16(a.hi,b.hi)};}
ALWAYS_INLINE u48_t u48_n(u48_t a){return(u48_t){n32(a.lo),n16(a.hi)};}
ALWAYS_INLINE u48_t u48_b(u1 bit){return(u48_t){b32(bit),b16(bit)};}
ALWAYS_INLINE u48_t dup24_48(u24_t v){
u32 lo=(u32)v.lo|((u32)v.hi<<16u)|((u32)(v.lo&0xffu)<<24u);u16 hi=(u16)((v.lo>>8u)|((u16)v.hi<<8u));
return(u48_t){lo,hi};
}
ALWAYS_INLINE u48_t dup8_48(u8 x){return dup24_48(dup8_24(x));}
ALWAYS_INLINE u48_t u48_shr8(u48_t v){
return(u48_t){(v.lo>>8u)|((u32)(v.hi&0xffu)<<24u),(u16)(v.hi>>8u)};
}
ALWAYS_INLINE u8 u48_byte0(u48_t v){return(u8)(v.lo&0xffu);}
ALWAYS_INLINE u128_t u128_mk2(u64 a,u64 b){u128_t r;r.v=(u128_v){a,b};return r;}
ALWAYS_INLINE u128_t u128_zero(void){return u128_mk2(0ULL,0ULL);}
ALWAYS_INLINE u128_t u128_bcast(u1 bit){u64 m=b64(bit);return u128_mk2(m,m);}
ALWAYS_INLINE u128_t u128_not(u128_t a){u128_t r;r.v=~a.v;return r;}
ALWAYS_INLINE u128_t u128_xor(u128_t a,u128_t b){u128_t r;r.v=a.v^b.v;return r;}
ALWAYS_INLINE u128_t u128_and(u128_t a,u128_t b){u128_t r;r.v=a.v&b.v;return r;}
ALWAYS_INLINE u128_t u128_or(u128_t a,u128_t b){u128_t r;r.v=a.v|b.v;return r;}
ALWAYS_INLINE u1 u128_nz(u128_t v){return nz64_u1(o64(v.w0,v.w1));}
ALWAYS_INLINE u256_t u256_mk4(u64 a,u64 b,u64 c,u64 d){u256_t r;r.v=(u256_v){a,b,c,d};return r;}
ALWAYS_INLINE u256_t u256_zero(void){return u256_mk4(0ULL,0ULL,0ULL,0ULL);}
ALWAYS_INLINE u256_t u256_xor(u256_t a,u256_t b){u256_t r;r.v=a.v^b.v;return r;}
ALWAYS_INLINE u1 u256_nz(u256_t v){return nz64_u1(o64(o64(v.w0,v.w1),o64(v.w2,v.w3)));}
ALWAYS_INLINE u256_t add256(u256_t a,u64 imm){
u64 s0=add64(a.w0,imm),c0=(u64)(s0<a.w0);u64 s1=add64(a.w1,c0),c1=(u64)(s1<a.w1);u64 s2=add64(a.w2,c1),c2=(u64)(s2<a.w2);u64 s3=add64(a.w3,c2);
return u256_mk4(s0,s1,s2,s3);
}
ALWAYS_INLINE u1 uorder256_lt(u256_t a,u256_t b){
u1 n3=(u1)(a.w3!=b.w3),l3=(u1)(a.w3<b.w3);u1 n2=(u1)(a.w2!=b.w2),l2=(u1)(a.w2<b.w2);u1 n1=(u1)(a.w1!=b.w1),l1=(u1)(a.w1<b.w1);u1 l0=(u1)(a.w0<b.w0);
return select1(n3,l3,select1(n2,l2,select1(n1,l1,l0)));
}
ALWAYS_INLINE u32 rotr32(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}
ALWAYS_INLINE u32 S0_c(u32 x){return x32(x32(rotr32(x,2u),rotr32(x,13u)),rotr32(x,22u));}
ALWAYS_INLINE u32 S1_c(u32 x){return x32(x32(rotr32(x,6u),rotr32(x,11u)),rotr32(x,25u));}
ALWAYS_INLINE u32 s0_c(u32 x){return x32(x32(rotr32(x,7u),rotr32(x,18u)),(x>>3u));}
ALWAYS_INLINE u32 s1_c(u32 x){return x32(x32(rotr32(x,17u),rotr32(x,19u)),(x>>10u));}
ALWAYS_INLINE u32 ch32_c(u32 e,u32 f,u32 g){return x32(g,a32(e,x32(f,g)));}
ALWAYS_INLINE u32 maj32_c(u32 a,u32 b,u32 c){return x32(b,a32(x32(a,b),x32(b,c)));}
ALWAYS_INLINE u1 f8_ok(u32 w){
u1 b31=(u1)((w>>31u)&1u);
return a1(not1(x1(x1((u1)((w>>20u)&1u),(u1)((w>>16u)&1u)),b31)),
a1(not1(x1(x1((u1)((w>>10u)&1u),(u1)((w>>27u)&1u)),b31)),
not1(x1(x1((u1)((w>>3u)&1u),(u1)((w>>14u)&1u)),b31))));
}
ALWAYS_INLINE u1 f10_ok(u32 w){return f8_ok(w);}
ALWAYS_INLINE u1 f9_ok(u32 w){
return(u1)(sub32(s0_c(add32(w,V86_DW9)),s0_c(w))==V86_F9_TGT);
}
u64 V86_ADV_MEM64[24]=V86_ADV_MEM64_INIT;
static const u256_t IV_256={.v={
0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,
0x9b05688c510e527fULL,0x5be0cd191f83d9abULL
}};
static const u256_t G_WIN_256={.v={H930_G_WIN_LO,0ULL,0ULL,0ULL}};
static u32 S1_W14,S1_W15,C_BASE,E7_BASE,C_E6_BASE,C_W11,CA3_BASE,C18_BASE,C_KP_BASE;
static u32 C_G17,CONST_C9,CONST_CX0,CONST_IVE_K38,CONST_IVA_K38;
static u64 NL64_0,NL64_1,NL64_2,NL64_3,NL64_4,NL64_5;
static u64 S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;
typedef struct{u32 lo;u8 hi;u8 v;}lane41_t;
typedef struct{lane41_t p0,p1,p2,p3;}blk41x4_t;
ALWAYS_INLINE lane41_t lane41_zero(void){return(lane41_t){0u,0u,0u};}
ALWAYS_INLINE lane41_t select_lane41(u1 s,lane41_t a,lane41_t b){
return(lane41_t){select32(s,a.lo,b.lo),select8(s,a.hi,b.hi),select8(s,a.v,b.v)};
}
ALWAYS_INLINE blk41x4_t blk41x4_mk4(lane41_t p0,lane41_t p1,lane41_t p2,lane41_t p3){
return(blk41x4_t){p0,p1,p2,p3};
}
static u8 H7_SUB_CUR;
static u1 S2C_CUR_DONE;
static lane41_t H7_0_L1_P0,H7_0_L1_P1,H7_0_L1_P2;static u1 H7_0_L1_B0,H7_0_L1_B1;static u8 H7_0_BK_MASK;static blk41x4_t H7_0_BK0,H7_0_BK1,H7_0_BK2,H7_0_BK3;
static lane41_t H7_1_L1_P0,H7_1_L1_P1,H7_1_L1_P2;static u1 H7_1_L1_B0,H7_1_L1_B1;static u8 H7_1_BK_MASK;static blk41x4_t H7_1_BK0,H7_1_BK1,H7_1_BK2,H7_1_BK3;
static lane41_t H7_2_L1_P0,H7_2_L1_P1,H7_2_L1_P2;static u1 H7_2_L1_B0,H7_2_L1_B1;static u8 H7_2_BK_MASK;static blk41x4_t H7_2_BK0,H7_2_BK1,H7_2_BK2,H7_2_BK3;
static lane41_t H7_3_L1_P0,H7_3_L1_P1,H7_3_L1_P2;static u1 H7_3_L1_B0,H7_3_L1_B1;static u8 H7_3_BK_MASK;static blk41x4_t H7_3_BK0,H7_3_BK1,H7_3_BK2,H7_3_BK3;
static u32 S2C_cw2,S2C_cn2,S2C_cn2_p_cw2,S2C_fib,S2C_a0s,S2C_a1;
static u32 CLAW_ARG_U,CLAW_ARG_M;
static u8 S2C_cv_tag;
static u32 S3_y,S3_kp;
static u8 S3_stream_id;
typedef struct{
u256_t b0_lo,b0_hi_base;u32 a14,a13,a12,e14,e13;u32 e15_base,a15_base,dab14,def14;u32 hk16,hk17,hk18,k20_w20;u32 w14,w16,w18,w20;
u32 w17_base,w19_base,w21_base,w22_base,w23_base;u32 c24,c25,c26,c27,c28,c29;u32 s0_w16,s0_w18,s0_w20;
}b0_pref15_t;
static b0_pref15_t B0_PREF15;
typedef struct{u32 cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9;u1 done;}cv_slot_t;
typedef struct{u32 cv3,cv6,cv7;}cv_b0_t;
static cv_slot_t CV_SLOT_0,CV_SLOT_1,CV_SLOT_2,CV_SLOT_3,CV_SLOT_4,CV_SLOT_5,CV_SLOT_6,CV_SLOT_7,CV_SLOT_8,CV_SLOT_9,CV_SLOT_10,CV_SLOT_11,CV_SLOT_12,CV_SLOT_13,CV_SLOT_14,CV_SLOT_15,CV_SLOT_16,CV_SLOT_17,CV_SLOT_18,CV_SLOT_19,CV_SLOT_20,CV_SLOT_21,CV_SLOT_22,CV_SLOT_23,CV_SLOT_24,CV_SLOT_25,CV_SLOT_26,CV_SLOT_27,CV_SLOT_28,CV_SLOT_29,CV_SLOT_30,CV_SLOT_31,CV_SLOT_32,CV_SLOT_33,CV_SLOT_34,CV_SLOT_35,CV_SLOT_36,CV_SLOT_37,CV_SLOT_38,CV_SLOT_39,CV_SLOT_40,CV_SLOT_41,CV_SLOT_42,CV_SLOT_43,CV_SLOT_44,CV_SLOT_45,CV_SLOT_46,CV_SLOT_47,CV_SLOT_48,CV_SLOT_49,CV_SLOT_50,CV_SLOT_51,CV_SLOT_52,CV_SLOT_53,CV_SLOT_54,CV_SLOT_55,CV_SLOT_56,CV_SLOT_57,CV_SLOT_58,CV_SLOT_59,CV_SLOT_60,CV_SLOT_61,CV_SLOT_62,CV_SLOT_63,CV_SLOT_64,CV_SLOT_65,CV_SLOT_66,CV_SLOT_67,CV_SLOT_68,CV_SLOT_69,CV_SLOT_70,CV_SLOT_71,CV_SLOT_72,CV_SLOT_73,CV_SLOT_74,CV_SLOT_75,CV_SLOT_76,CV_SLOT_77,CV_SLOT_78,CV_SLOT_79,CV_SLOT_80,CV_SLOT_81,CV_SLOT_82,CV_SLOT_83,CV_SLOT_84,CV_SLOT_85,CV_SLOT_86,CV_SLOT_87,CV_SLOT_88,CV_SLOT_89,CV_SLOT_90,CV_SLOT_91,CV_SLOT_92,CV_SLOT_93,CV_SLOT_94,CV_SLOT_95,CV_SLOT_96,CV_SLOT_97,CV_SLOT_98,CV_SLOT_99,CV_SLOT_100,CV_SLOT_101,CV_SLOT_102,CV_SLOT_103,CV_SLOT_104,CV_SLOT_105,CV_SLOT_106,CV_SLOT_107,CV_SLOT_108,CV_SLOT_109,CV_SLOT_110,CV_SLOT_111,CV_SLOT_112,CV_SLOT_113,CV_SLOT_114,CV_SLOT_115,CV_SLOT_116,CV_SLOT_117,CV_SLOT_118,CV_SLOT_119,CV_SLOT_120,CV_SLOT_121,CV_SLOT_122,CV_SLOT_123,CV_SLOT_124,CV_SLOT_125,CV_SLOT_126,CV_SLOT_127,CV_SLOT_128,CV_SLOT_129,CV_SLOT_130,CV_SLOT_131,CV_SLOT_132,CV_SLOT_133,CV_SLOT_134,CV_SLOT_135,CV_SLOT_136,CV_SLOT_137,CV_SLOT_138,CV_SLOT_139,CV_SLOT_140,CV_SLOT_141,CV_SLOT_142,CV_SLOT_143,CV_SLOT_144,CV_SLOT_145,CV_SLOT_146,CV_SLOT_147,CV_SLOT_148,CV_SLOT_149,CV_SLOT_150,CV_SLOT_151,CV_SLOT_152,CV_SLOT_153,CV_SLOT_154,CV_SLOT_155,CV_SLOT_156,CV_SLOT_157,CV_SLOT_158,CV_SLOT_159,CV_SLOT_160,CV_SLOT_161,CV_SLOT_162,CV_SLOT_163,CV_SLOT_164,CV_SLOT_165,CV_SLOT_166,CV_SLOT_167,CV_SLOT_168,CV_SLOT_169,CV_SLOT_170,CV_SLOT_171,CV_SLOT_172,CV_SLOT_173,CV_SLOT_174,CV_SLOT_175,CV_SLOT_176,CV_SLOT_177,CV_SLOT_178,CV_SLOT_179,CV_SLOT_180,CV_SLOT_181,CV_SLOT_182,CV_SLOT_183,CV_SLOT_184,CV_SLOT_185,CV_SLOT_186,CV_SLOT_187,CV_SLOT_188,CV_SLOT_189,CV_SLOT_190,CV_SLOT_191,CV_SLOT_192,CV_SLOT_193,CV_SLOT_194,CV_SLOT_195,CV_SLOT_196,CV_SLOT_197,CV_SLOT_198,CV_SLOT_199,CV_SLOT_200,CV_SLOT_201,CV_SLOT_202,CV_SLOT_203,CV_SLOT_204,CV_SLOT_205,CV_SLOT_206,CV_SLOT_207,CV_SLOT_208,CV_SLOT_209,CV_SLOT_210,CV_SLOT_211,CV_SLOT_212,CV_SLOT_213,CV_SLOT_214,CV_SLOT_215,CV_SLOT_216,CV_SLOT_217,CV_SLOT_218,CV_SLOT_219,CV_SLOT_220,CV_SLOT_221,CV_SLOT_222,CV_SLOT_223,CV_SLOT_224,CV_SLOT_225,CV_SLOT_226,CV_SLOT_227,CV_SLOT_228,CV_SLOT_229,CV_SLOT_230,CV_SLOT_231,CV_SLOT_232,CV_SLOT_233,CV_SLOT_234,CV_SLOT_235,CV_SLOT_236,CV_SLOT_237,CV_SLOT_238,CV_SLOT_239,CV_SLOT_240,CV_SLOT_241,CV_SLOT_242,CV_SLOT_243,CV_SLOT_244,CV_SLOT_245,CV_SLOT_246,CV_SLOT_247,CV_SLOT_248,CV_SLOT_249,CV_SLOT_250,CV_SLOT_251,CV_SLOT_252,CV_SLOT_253,CV_SLOT_254,CV_SLOT_255,CV_CUR;
static cv_b0_t CV_B0_0,CV_B0_1,CV_B0_2,CV_B0_3,CV_B0_4,CV_B0_5,CV_B0_6,CV_B0_7,CV_B0_8,CV_B0_9,CV_B0_10,CV_B0_11,CV_B0_12,CV_B0_13,CV_B0_14,CV_B0_15,CV_B0_16,CV_B0_17,CV_B0_18,CV_B0_19,CV_B0_20,CV_B0_21,CV_B0_22,CV_B0_23,CV_B0_24,CV_B0_25,CV_B0_26,CV_B0_27,CV_B0_28,CV_B0_29,CV_B0_30,CV_B0_31,CV_B0_32,CV_B0_33,CV_B0_34,CV_B0_35,CV_B0_36,CV_B0_37,CV_B0_38,CV_B0_39,CV_B0_40,CV_B0_41,CV_B0_42,CV_B0_43,CV_B0_44,CV_B0_45,CV_B0_46,CV_B0_47,CV_B0_48,CV_B0_49,CV_B0_50,CV_B0_51,CV_B0_52,CV_B0_53,CV_B0_54,CV_B0_55,CV_B0_56,CV_B0_57,CV_B0_58,CV_B0_59,CV_B0_60,CV_B0_61,CV_B0_62,CV_B0_63,CV_B0_64,CV_B0_65,CV_B0_66,CV_B0_67,CV_B0_68,CV_B0_69,CV_B0_70,CV_B0_71,CV_B0_72,CV_B0_73,CV_B0_74,CV_B0_75,CV_B0_76,CV_B0_77,CV_B0_78,CV_B0_79,CV_B0_80,CV_B0_81,CV_B0_82,CV_B0_83,CV_B0_84,CV_B0_85,CV_B0_86,CV_B0_87,CV_B0_88,CV_B0_89,CV_B0_90,CV_B0_91,CV_B0_92,CV_B0_93,CV_B0_94,CV_B0_95,CV_B0_96,CV_B0_97,CV_B0_98,CV_B0_99,CV_B0_100,CV_B0_101,CV_B0_102,CV_B0_103,CV_B0_104,CV_B0_105,CV_B0_106,CV_B0_107,CV_B0_108,CV_B0_109,CV_B0_110,CV_B0_111,CV_B0_112,CV_B0_113,CV_B0_114,CV_B0_115,CV_B0_116,CV_B0_117,CV_B0_118,CV_B0_119,CV_B0_120,CV_B0_121,CV_B0_122,CV_B0_123,CV_B0_124,CV_B0_125,CV_B0_126,CV_B0_127,CV_B0_128,CV_B0_129,CV_B0_130,CV_B0_131,CV_B0_132,CV_B0_133,CV_B0_134,CV_B0_135,CV_B0_136,CV_B0_137,CV_B0_138,CV_B0_139,CV_B0_140,CV_B0_141,CV_B0_142,CV_B0_143,CV_B0_144,CV_B0_145,CV_B0_146,CV_B0_147,CV_B0_148,CV_B0_149,CV_B0_150,CV_B0_151,CV_B0_152,CV_B0_153,CV_B0_154,CV_B0_155,CV_B0_156,CV_B0_157,CV_B0_158,CV_B0_159,CV_B0_160,CV_B0_161,CV_B0_162,CV_B0_163,CV_B0_164,CV_B0_165,CV_B0_166,CV_B0_167,CV_B0_168,CV_B0_169,CV_B0_170,CV_B0_171,CV_B0_172,CV_B0_173,CV_B0_174,CV_B0_175,CV_B0_176,CV_B0_177,CV_B0_178,CV_B0_179,CV_B0_180,CV_B0_181,CV_B0_182,CV_B0_183,CV_B0_184,CV_B0_185,CV_B0_186,CV_B0_187,CV_B0_188,CV_B0_189,CV_B0_190,CV_B0_191,CV_B0_192,CV_B0_193,CV_B0_194,CV_B0_195,CV_B0_196,CV_B0_197,CV_B0_198,CV_B0_199,CV_B0_200,CV_B0_201,CV_B0_202,CV_B0_203,CV_B0_204,CV_B0_205,CV_B0_206,CV_B0_207,CV_B0_208,CV_B0_209,CV_B0_210,CV_B0_211,CV_B0_212,CV_B0_213,CV_B0_214,CV_B0_215,CV_B0_216,CV_B0_217,CV_B0_218,CV_B0_219,CV_B0_220,CV_B0_221,CV_B0_222,CV_B0_223,CV_B0_224,CV_B0_225,CV_B0_226,CV_B0_227,CV_B0_228,CV_B0_229,CV_B0_230,CV_B0_231,CV_B0_232,CV_B0_233,CV_B0_234,CV_B0_235,CV_B0_236,CV_B0_237,CV_B0_238,CV_B0_239,CV_B0_240,CV_B0_241,CV_B0_242,CV_B0_243,CV_B0_244,CV_B0_245,CV_B0_246,CV_B0_247,CV_B0_248,CV_B0_249,CV_B0_250,CV_B0_251,CV_B0_252,CV_B0_253,CV_B0_254,CV_B0_255,CV_B0_CUR;
static u32 W15_BASE,CUR_CVI,BATCH_BASE_CVI;
static u32 CUR_CV_CX0_F0;
static u1 CUR_CV_FLIP30;
static u256_t OUTBUF_0,OUTBUF_1,OUTBUF_2,OUTBUF_3,OUTBUF_4,OUTBUF_5,OUTBUF_6,OUTBUF_7;
static u8 BATCH_SLOT;
static u1 STOP_IS_FOUND;
static u32 CNT_S1_SLW,CNT_FL_H7,CNT_S3_KP,CNT_F10_HIT,CNT_S18_CHK,CNT_G1;
#define DECL_LFSR5_L(NM) static u1 REM_##NM##_L0, REM_##NM##_L1, REM_##NM##_L2, REM_##NM##_L3, REM_##NM##_L4
#define DECL_LFSR6_L(NM) static u1 REM_##NM##_L0, REM_##NM##_L1, REM_##NM##_L2, REM_##NM##_L3, REM_##NM##_L4, REM_##NM##_L5
DECL_LFSR5_L(PUSH);
DECL_LFSR6_L(BM);
DECL_LFSR6_L(RU4S2);
DECL_LFSR5_L(D19);
DECL_LFSR5_L(F9);
DECL_LFSR5_L(CLAW);
DECL_LFSR6_L(FIN25);
DECL_LFSR6_L(FIN29);
DECL_LFSR5_L(S2Y);
DECL_LFSR5_L(F10PRE);
DECL_LFSR5_L(S3LANE);
DECL_LFSR5_L(S3MASK);
static u32 REM_PUSH_HI,REM_BM_HI,REM_RU4S2_HI,REM_D19_HI,REM_F9_HI,REM_CLAW_HI;
static u32 REM_FIN25_HI,REM_FIN29_HI,REM_S2Y_HI,REM_F10PRE_HI,REM_S3LANE_HI,REM_S3MASK_HI;
#ifdef V86_ENABLE_STATS
static v86_stats_t G_STATS;
#define STAT_INC(F) (G_STATS.F++)
#else
#define STAT_INC(F) ((void)0)
#endif
#define INIT_LFSR5(NM) do { REM_##NM##_L0=(u1)((LFSR5_L_##NM >> 0u) & 1u); REM_##NM##_L1=(u1)((LFSR5_L_##NM >> 1u) & 1u); REM_##NM##_L2=(u1)((LFSR5_L_##NM >> 2u) & 1u); REM_##NM##_L3=(u1)((LFSR5_L_##NM >> 3u) & 1u); REM_##NM##_L4=(u1)((LFSR5_L_##NM >> 4u) & 1u); REM_##NM##_HI=LFSR5_HI_##NM; } while (0)
#define INIT_LFSR6(NM) do { REM_##NM##_L0=(u1)((LFSR6_L_##NM >> 0u) & 1u); REM_##NM##_L1=(u1)((LFSR6_L_##NM >> 1u) & 1u); REM_##NM##_L2=(u1)((LFSR6_L_##NM >> 2u) & 1u); REM_##NM##_L3=(u1)((LFSR6_L_##NM >> 3u) & 1u); REM_##NM##_L4=(u1)((LFSR6_L_##NM >> 4u) & 1u); REM_##NM##_L5=(u1)((LFSR6_L_##NM >> 5u) & 1u); REM_##NM##_HI=LFSR6_HI_##NM; } while (0)
ALWAYS_INLINE u1 eq5_1(u1 l0,u1 l1,u1 l2,u1 l3,u1 l4){
return a1(a1(l0,not1(l1)),a1(a1(not1(l2),not1(l3)),not1(l4)));
}
ALWAYS_INLINE u1 eq6_1(u1 l0,u1 l1,u1 l2,u1 l3,u1 l4,u1 l5){
return a1(a1(a1(l0,not1(l1)),a1(not1(l2),not1(l3))),a1(not1(l4),not1(l5)));
}
#define DEF_DEC_HI32(NM) ALWAYS_INLINE u1 dec_hi_##NM(void) { if (REM_##NM##_HI == 0u) { STAT_INC(cap_aborts); return 1u; } REM_##NM##_HI=sub32(REM_##NM##_HI,1u); return 0u; }
DEF_DEC_HI32(PUSH)
DEF_DEC_HI32(BM)
DEF_DEC_HI32(RU4S2)
DEF_DEC_HI32(D19)
DEF_DEC_HI32(F9)
DEF_DEC_HI32(CLAW)
DEF_DEC_HI32(FIN25)
DEF_DEC_HI32(FIN29)
DEF_DEC_HI32(S2Y)
DEF_DEC_HI32(F10PRE)
DEF_DEC_HI32(S3LANE)
DEF_DEC_HI32(S3MASK)
#define DEC_CAP_LFSR5(NM, ON_ABORT) do { u1 _n0=x1(REM_##NM##_L4,REM_##NM##_L2); u1 _n1=REM_##NM##_L0; u1 _n2=REM_##NM##_L1; u1 _n3=REM_##NM##_L2; u1 _n4=REM_##NM##_L3; REM_##NM##_L0=_n0; REM_##NM##_L1=_n1; REM_##NM##_L2=_n2; REM_##NM##_L3=_n3; REM_##NM##_L4=_n4; if (eq5_1(_n0, _n1, _n2, _n3, _n4)) { if (dec_hi_##NM()) { ON_ABORT; } } } while (0)
#define DEC_CAP_LFSR6(NM, ON_ABORT) do { u1 _n0=x1(REM_##NM##_L5,REM_##NM##_L4); u1 _n1=REM_##NM##_L0; u1 _n2=REM_##NM##_L1; u1 _n3=REM_##NM##_L2; u1 _n4=REM_##NM##_L3; u1 _n5=REM_##NM##_L4; REM_##NM##_L0=_n0; REM_##NM##_L1=_n1; REM_##NM##_L2=_n2; REM_##NM##_L3=_n3; REM_##NM##_L4=_n4; REM_##NM##_L5=_n5; if (eq6_1(_n0, _n1, _n2, _n3, _n4, _n5)) { if (dec_hi_##NM()) { ON_ABORT; } } } while (0)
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
#define ASSIGN_CV_SLOT(DST, S) (DST)=(cv_slot_t){CV_SLOT_##S.cv0,CV_SLOT_##S.cv1,CV_SLOT_##S.cv2,CV_SLOT_##S.cv4,CV_SLOT_##S.cv5,CV_SLOT_##S.ce0,CV_SLOT_##S.ch0,CV_SLOT_##S.c9,0u}
#define GET_CV_DONE(TAG,DST) do{u8 _gd=(TAG);u1 _d=0u;_G256(_gd,_FD,0,0)(DST)=_d;}while(0)
ALWAYS_INLINE void mark_cv_done(u8 tag){_G256(tag,_FM,0,0)}
#define READ_CV_SLOT_LOCAL(TAG,DST) do{u8 _ct=(TAG);_G256(_ct,_FR,DST,0)}while(0)
#define READ_CV_B0_LOCAL(TAG,DST) do{u8 _bt=(TAG);cv_b0_t _b={0u,0u,0u};_G256(_bt,_FB,0,0)(DST)=_b;}while(0)
#define STORE_CV_SLOT_CONST(SL,S,B) do{u8 _sl=(SL);_G256(_sl,_FS,S,B)}while(0)
#define C39_STEP(k, wv) do { u32 _t1=add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),(k)),(wv)); u32 _t2=add32(S0_c(a),maj32_c(a,b,c)); h=g; g=f; f=e; e=add32(d,_t1); d=c; c=b; b=a; a=add32(_t1,_t2); } while (0)
#define C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) ((w0) = add32(add32(add32(s1_c(w14), (w9)), s0_c(w1)), (w0)))
LOCAL_NOINLINE u256_t compress39_reg(u256_t cvw,u256_t m07,u256_t m815){
u32 a=(u32)cvw.w0,b=(u32)(cvw.w0>>32u),c=(u32)cvw.w1,d=(u32)(cvw.w1>>32u);u32 e=(u32)cvw.w2,f=(u32)(cvw.w2>>32u),g=(u32)cvw.w3,h=(u32)(cvw.w3>>32u);
u32 w0=(u32)m07.w0,w1=(u32)(m07.w0>>32u),w2=(u32)m07.w1,w3=(u32)(m07.w1>>32u);u32 w4=(u32)m07.w2,w5=(u32)(m07.w2>>32u),w6=(u32)m07.w3,w7=(u32)(m07.w3>>32u);
u32 w8=(u32)m815.w0,w9=(u32)(m815.w0>>32u),w10=(u32)m815.w1,w11=(u32)(m815.w1>>32u);u32 w12=(u32)m815.w2,w13=(u32)(m815.w2>>32u),w14=(u32)m815.w3,w15=(u32)(m815.w3>>32u);
C39_STEP(0x428a2f98u,w0);C39_STEP(0x71374491u,w1);C39_STEP(0xb5c0fbcfu,w2);C39_STEP(0xe9b5dba5u,w3);
C39_STEP(0x3956c25bu,w4);C39_STEP(0x59f111f1u,w5);C39_STEP(0x923f82a4u,w6);C39_STEP(0xab1c5ed5u,w7);
C39_STEP(0xd807aa98u,w8);C39_STEP(0x12835b01u,w9);C39_STEP(0x243185beu,w10);C39_STEP(0x550c7dc3u,w11);
C39_STEP(0x72be5d74u,w12);C39_STEP(0x80deb1feu,w13);C39_STEP(0x9bdc06a7u,w14);C39_STEP(0xc19bf174u,w15);
C39_STEP(0xe49b69c1u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));C39_STEP(0xefbe4786u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
C39_STEP(0x0fc19dc6u,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));C39_STEP(0x240ca1ccu,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
C39_STEP(0x2de92c6fu,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));C39_STEP(0x4a7484aau,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
C39_STEP(0x5cb0a9dcu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));C39_STEP(0x76f988dau,C39_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));
C39_STEP(0x983e5152u,C39_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));C39_STEP(0xa831c66du,C39_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));
C39_STEP(0xb00327c8u,C39_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));C39_STEP(0xbf597fc7u,C39_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));
C39_STEP(0xc6e00bf3u,C39_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));C39_STEP(0xd5a79147u,C39_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));
C39_STEP(0x06ca6351u,C39_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));C39_STEP(0x14292967u,C39_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));
C39_STEP(0x27b70a85u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));C39_STEP(0x2e1b2138u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
C39_STEP(0x4d2c6dfcu,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));C39_STEP(0x53380d13u,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
C39_STEP(0x650a7354u,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));C39_STEP(0x766a0abbu,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
C39_STEP(0x81c2c92eu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
return u256_mk4(
pk2(add32((u32)cvw.w0,a),add32((u32)(cvw.w0>>32u),b)),
pk2(add32((u32)cvw.w1,c),add32((u32)(cvw.w1>>32u),d)),
pk2(add32((u32)cvw.w2,e),add32((u32)(cvw.w2>>32u),f)),
pk2(add32((u32)cvw.w3,g),add32((u32)(cvw.w3>>32u),h)));
}
LOCAL_NOINLINE void init_b0_prefix15_reg(u256_t m07,u256_t m815){
u32 a=(u32)IV_256.w0,b=(u32)(IV_256.w0>>32u),c=(u32)IV_256.w1,d=(u32)(IV_256.w1>>32u);
u32 e=(u32)IV_256.w2,f=(u32)(IV_256.w2>>32u),g=(u32)IV_256.w3,h=(u32)(IV_256.w3>>32u);u32 m0=(u32)m07.w0,m1=(u32)(m07.w0>>32u),m2=(u32)m07.w1,m3=(u32)(m07.w1>>32u);
u32 m4=(u32)m07.w2,m5=(u32)(m07.w2>>32u),m6=(u32)m07.w3,m7=(u32)(m07.w3>>32u);u32 m8=(u32)m815.w0,m9=(u32)(m815.w0>>32u),m10=(u32)m815.w1,m11=(u32)(m815.w1>>32u);
u32 m12=(u32)m815.w2,m13=(u32)(m815.w2>>32u),m14=(u32)m815.w3;C39_STEP(0x428a2f98u,m0);C39_STEP(0x71374491u,m1);C39_STEP(0xb5c0fbcfu,m2);C39_STEP(0xe9b5dba5u,m3);
C39_STEP(0x3956c25bu,m4);C39_STEP(0x59f111f1u,m5);C39_STEP(0x923f82a4u,m6);C39_STEP(0xab1c5ed5u,m7);
C39_STEP(0xd807aa98u,m8);C39_STEP(0x12835b01u,m9);C39_STEP(0x243185beu,m10);C39_STEP(0x550c7dc3u,m11);
C39_STEP(0x72be5d74u,m12);C39_STEP(0x80deb1feu,m13);C39_STEP(0x9bdc06a7u,m14);u32 t1_15b=add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xc19bf174u);
u32 t2_15=add32(S0_c(a),maj32_c(a,b,c));B0_PREF15.b0_lo=m07;B0_PREF15.b0_hi_base=m815;B0_PREF15.e15_base=add32(d,t1_15b);B0_PREF15.a15_base=add32(t2_15,t1_15b);
B0_PREF15.a14=a;B0_PREF15.a13=b;B0_PREF15.a12=c;B0_PREF15.e14=e;B0_PREF15.e13=f;B0_PREF15.dab14=x32(a,b);B0_PREF15.def14=x32(e,f);
u32 w16=add32(add32(add32(s1_c(m14),m9),s0_c(m1)),m0);u32 w18=add32(add32(add32(s1_c(w16),m11),s0_c(m3)),m2);u32 w20=add32(add32(add32(s1_c(w18),m13),s0_c(m5)),m4);
B0_PREF15.w14=m14;B0_PREF15.w16=w16;B0_PREF15.w18=w18;B0_PREF15.w20=w20;B0_PREF15.hk16=add32(add32(g,0xe49b69c1u),w16);B0_PREF15.hk17=add32(f,0xefbe4786u);
B0_PREF15.hk18=add32(add32(e,0x0fc19dc6u),w18);B0_PREF15.k20_w20=add32(0x2de92c6fu,w20);B0_PREF15.w17_base=add32(add32(m10,s0_c(m2)),m1);
B0_PREF15.w19_base=add32(add32(m12,s0_c(m4)),m3);B0_PREF15.w21_base=add32(add32(m14,s0_c(m6)),m5);B0_PREF15.w22_base=add32(add32(s1_c(w20),s0_c(m7)),m6);
B0_PREF15.w23_base=add32(add32(w16,s0_c(m8)),m7);B0_PREF15.c24=add32(s0_c(m9),m8);B0_PREF15.c25=add32(add32(w18,s0_c(m10)),m9);B0_PREF15.c26=add32(s0_c(m11),m10);
B0_PREF15.c27=add32(add32(w20,s0_c(m12)),m11);B0_PREF15.c28=add32(s0_c(m13),m12);B0_PREF15.c29=add32(s0_c(m14),m13);
B0_PREF15.s0_w16=s0_c(w16);B0_PREF15.s0_w18=s0_c(w18);B0_PREF15.s0_w20=s0_c(w20);
}
#define V86_B0_STEP(T1_EXPR) do { u32 _t1=(T1_EXPR); u32 _dab=x32(a,b); u32 _maj=x32(b,a32(_dab,dab_prev)); dab_prev=_dab; u32 _t2=add32(S0_c(a),_maj); h=g; g=f; f=e; e=add32(d,_t1); d=c; c=b; b=a; a=add32(_t1,_t2); } while (0)
LOCAL_NOINLINE u256_t compress39_b0_w15_reg(u32 w15){
u32 e=add32(B0_PREF15.e15_base,w15);u32 a=add32(B0_PREF15.a15_base,w15);u32 b=B0_PREF15.a14,c=B0_PREF15.a13,d=B0_PREF15.a12;u32 f=B0_PREF15.e14,g=B0_PREF15.e13,h=0u;
u32 dab_prev=B0_PREF15.dab14;
{
u32 _t1=add32(add32(B0_PREF15.hk16,S1_c(e)),x32(g,a32(e,B0_PREF15.def14)));u32 _dab=x32(a,b);u32 _maj=x32(b,a32(_dab,dab_prev));dab_prev=_dab;u32 _t2=add32(S0_c(a),_maj);
h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);
}
u32 w17=add32(s1_c(w15),B0_PREF15.w17_base);V86_B0_STEP(add32(add32(add32(B0_PREF15.hk17,S1_c(e)),ch32_c(e,f,g)),w17));
V86_B0_STEP(add32(add32(B0_PREF15.hk18,S1_c(e)),ch32_c(e,f,g)));u32 w19=add32(s1_c(w17),B0_PREF15.w19_base);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x240ca1ccu),w19));V86_B0_STEP(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),B0_PREF15.k20_w20));
u32 w21=add32(s1_c(w19),B0_PREF15.w21_base);V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x4a7484aau),w21));u32 w22=add32(B0_PREF15.w22_base,w15);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x5cb0a9dcu),w22));u32 w23=add32(s1_c(w21),B0_PREF15.w23_base);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x76f988dau),w23));u32 w24=add32(add32(s1_c(w22),w17),B0_PREF15.c24);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x983e5152u),w24));u32 w25=add32(s1_c(w23),B0_PREF15.c25);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xa831c66du),w25));u32 w26=add32(add32(s1_c(w24),w19),B0_PREF15.c26);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xb00327c8u),w26));u32 w27=add32(s1_c(w25),B0_PREF15.c27);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xbf597fc7u),w27));u32 w28=add32(add32(s1_c(w26),w21),B0_PREF15.c28);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xc6e00bf3u),w28));u32 w29=add32(add32(s1_c(w27),w22),B0_PREF15.c29);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0xd5a79147u),w29));u32 w30=add32(add32(add32(s1_c(w28),w23),s0_c(w15)),B0_PREF15.w14);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x06ca6351u),w30));u32 w31=add32(add32(add32(s1_c(w29),w24),B0_PREF15.s0_w16),w15);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x14292967u),w31));u32 w32=add32(add32(add32(s1_c(w30),w25),s0_c(w17)),B0_PREF15.w16);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x27b70a85u),w32));u32 w33=add32(add32(add32(s1_c(w31),w26),B0_PREF15.s0_w18),w17);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x2e1b2138u),w33));u32 w34=add32(add32(add32(s1_c(w32),w27),s0_c(w19)),B0_PREF15.w18);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x4d2c6dfcu),w34));u32 w35=add32(add32(add32(s1_c(w33),w28),B0_PREF15.s0_w20),w19);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x53380d13u),w35));u32 w36=add32(add32(add32(s1_c(w34),w29),s0_c(w21)),B0_PREF15.w20);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x650a7354u),w36));u32 w37=add32(add32(add32(s1_c(w35),w30),s0_c(w22)),w21);
V86_B0_STEP(add32(add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),0x766a0abbu),w37));u32 w38=add32(add32(add32(s1_c(w36),w31),s0_c(w23)),w22);
{u32 _t1=add32(add32(add32(h,S1_c(e)),ch32_c(e,f,g)),w38);u32 _dab=x32(a,b);u32 _maj=x32(b,a32(_dab,dab_prev));u32 _t2=add32(S0_c(a),_maj);h=g;g=f;f=e;e=add32(d,_t1);d=c;c=b;b=a;a=add32(_t1,_t2);}
return u256_mk4(
pk2(add32(CONST_IVA_K38,a),add32((u32)(IV_256.w0>>32u),b)),
pk2(add32((u32)IV_256.w1,c),add32((u32)(IV_256.w1>>32u),d)),
pk2(add32(CONST_IVE_K38,e),add32((u32)(IV_256.w2>>32u),f)),
pk2(add32((u32)IV_256.w3,g),add32((u32)(IV_256.w3>>32u),h)));
}
ALWAYS_INLINE u64 s1_epil_hoisted_u64(
u8 a0_lo,u8 e0_lo,
u64 s0a0_x_k0,u64 k0_o_s0a0,u64 s0a1,u64 s0a2,u64 ab3,u64 ab4,
u64 k1m,u64 k2m,u64 k3m,u64 k4m,u64 am1_h,u64 am2_h,
u64 s1e0,u64 s1e1,u64 s1e2,u64 s1e3,u64 s1e4)
{
u64 s0a3=x64(ab3,b64((u1)((a0_lo>>5u)&1u)));u64 s0a4=x64(ab4,b64((u1)((a0_lo>>6u)&1u)));s1e0=x64(s1e0,b64((u1)((e0_lo>>6u)&1u)));
u64 _cm,ls1,ls2,ls3,lc2,lc3,lc4;_cm=x64(s1e1,k1m);ls1=x64(s0a1,_cm);lc2=x64(k1m,a64(am1_h,_cm));_cm=x64(s1e2,k2m);ls2=x64(s0a2,_cm);lc3=x64(k2m,a64(am2_h,_cm));
_cm=x64(s1e3,k3m);ls3=x64(s0a3,_cm);lc4=x64(k3m,a64(x64(s0a3,k3m),_cm));u64 ls0=x64(s1e0,s0a0_x_k0);u64 x1v=x64(ls1,k0_o_s0a0);u64 ls4=x64(x64(s0a4,s1e4),k4m);
u64 x2v=x64(x64(ls2,lc2),ls1),c3v=a64(ls2,lc2);u64 x3v=x64(x64(ls3,lc3),c3v),c4v=o64(ls3,lc3);u64 x4v=x64(x64(ls4,lc4),c4v);
return a64(a64(a64(a64(n64(ls0),n64(x1v)),x2v),n64(x3v)),x4v);
}
#define S1_HOIST_EPIL_K() u8 _Kb=sub8(add8(add8(cx0_adj_5,x8(c0a1_5,a8(a0_lo7,c0x1_5))),x8(cv5_5,a8(e0_lo7,c4x5_5))),a0_lo7); u64 _k0m=b64((u1)(_Kb & 1u)),_k1m=b64((u1)((_Kb >> 1u) & 1u)),_k2m=b64((u1)((_Kb >> 2u) & 1u)),_k3m=b64((u1)((_Kb >> 3u) & 1u)); u1 _k4_o=(u1)((_Kb >> 4u) & 1u),_k4_e=x1(_k4_o,x1(not1((u1)((c0x1_5 >> 4u) & 1u)),(u1)((c4x5_5 >> 4u) & 1u))); u64 _k4m_o=b64(_k4_o),_k4m_e=b64(_k4_e); u64 _s0a0_h=x64(ab0s,b64((u1)((a0_lo7 >> 2u) & 1u))),_s0a1_h=x64(ab1s,b64((u1)((a0_lo7 >> 3u) & 1u))); u64 _s0a2_o=x64(ab2s,b64((u1)((a0_lo7 >> 4u) & 1u))),_s0a2_e=n64(_s0a2_o); u64 _s0a0_xk0=x64(_s0a0_h,_k0m),_k0_os0a0=o64(_k0m,_s0a0_h); u64 _am1_h=x64(_s0a1_h,_k1m),_am2_o=x64(_s0a2_o,_k2m),_am2_e=n64(_am2_o)
#define S1_CALL_EPIL_O(K) s1_epil_hoisted_u64(a0_lo##K,e0_lo##K,_s0a0_xk0,_k0_os0a0,_s0a1_h,_s0a2_o,ab3s,ab4s,_k1m,_k2m,_k3m,_k4m_o,_am1_h,_am2_o,s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K)
#define S1_CALL_EPIL_E(K) s1_epil_hoisted_u64(a0_lo##K,e0_lo##K,_s0a0_xk0,_k0_os0a0,_s0a1_h,_s0a2_e,ab3s,ab4s,_k1m,_k2m,_k3m,_k4m_e,_am1_h,_am2_e,s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K)
#define S1_INIT8_U64(K, INV) do { u8 _af=add8(c9_lo7,(INV)); a0_lo##K=a8(_af,0x7fu); u1 _c7=(u1)(_af >> 7u); u8 _ef=add8(a0_lo##K,ce0_lo7); e0_lo##K=a8(_ef,0x7fu); u1 _e7=(u1)(_ef >> 7u); u64 _a7=x64(NL64_0,b64(x1(c9b7,_c7))); cin##K=o64(b64(a1(c9b7,_c7)),a64(b64(o1(c9b7,_c7)),NL64_0)); s1e1_##K=x64(_a7,b64(x1(ce0b7,_e7))); ce##K=o64(b64(a1(ce0b7,_e7)),a64(b64(o1(ce0b7,_e7)),_a7)); } while (0)
#define S1_BITS89_U64(K) do { cin##K=x64(cin##K,mc98); ce##K=x64(ce##K,me08); tmp##K=x64(NL64_1,cin##K); cin##K=x64(a64(am1,cin##K),d9_89); s1e2_##K=x64(tmp##K,ce##K); ce##K=x64(a64(x64(tmp##K,me08),ce##K),de_89); tmp##K=x64(NL64_2,cin##K); cin##K=x64(a64(am2,cin##K),mc99); s1e3_##K=x64(tmp##K,ce##K); ce##K=x64(a64(x64(tmp##K,me09),ce##K),me09); } while (0)
#define S1_FAST_S10_U64(K) do { u64 _g=a64(cin##K,ce##K),_x=x64(cin##K,ce##K),_q=o64(_g,a64(ms0,_x)); s1e4_##K=x64(_x,ms0); s1e0_##K=x64(_q,ms1); tmp##K=a64(_q,ms1); s1e1_##K=x64(s1e1_##K,x64(tmp##K,ms2)); tmp##K=a64(tmp##K,ms2); s1e2_##K=x64(s1e2_##K,x64(tmp##K,ms3)); tmp##K=a64(tmp##K,ms3); ce##K=o64(ms4,tmp##K); } while (0)
#define S1_FAST_CE14_U64(K) do { ce##K=x64(ce##K,me14); tmp##K=x64(raw1,ce##K); ce##K=x64(a64(r1m,ce##K),de1415); s1e3_##K=x64(s1e3_##K,tmp##K); s1e4_##K=x64(s1e4_##K,x64(raw2,ce##K)); } while (0)
#define S1_FAST_EPIL_U64_E(K) do { s1e0_##K=x64(s1e0_##K,mh0); s1e1_##K=x64(s1e1_##K,mh1); s1e2_##K=x64(s1e2_##K,mh2); s1e3_##K=x64(s1e3_##K,mh3); s1e4_##K=x64(s1e4_##K,mh4); S1_OUT_##K = S1_CALL_EPIL_E(K); } while (0)
#define S1_FAST_EPIL_U64_O(K) do { s1e0_##K=x64(s1e0_##K,mh0); s1e1_##K=x64(s1e1_##K,mh1); s1e2_##K=x64(s1e2_##K,mh2); s1e3_##K=x64(s1e3_##K,mh3); s1e4_##K=x64(s1e4_##K,mh4); S1_OUT_##K = S1_CALL_EPIL_O(K); } while (0)
LOCAL_NOINLINE void s1_10a_d18_d17_u64_fast(
u32 cv5,u32 c0x1,u32 c0a1,u32 c4x5,
u32 C_e0,u32 C9_star,u32 C_X0_f0,u8 S10_sum,u8 hi5)
{
u8 c9_lo7=(u8)(C9_star&0x7fu),ce0_lo7=(u8)(C_e0&0x7fu);u1 c9b7=(u1)((C9_star>>7u)&1u),ce0b7=(u1)((C_e0>>7u)&1u);
u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;
u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;
u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;
u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;u64 s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;
S1_INIT8_U64(0,0x71u);S1_INIT8_U64(1,0x61u);S1_INIT8_U64(2,0x51u);S1_INIT8_U64(3,0x41u);
S1_INIT8_U64(4,0x31u);S1_INIT8_U64(5,0x21u);S1_INIT8_U64(6,0x11u);S1_INIT8_U64(7,0x01u);u1 c9_8=(u1)((C9_star>>8u)&1u),c9_9=(u1)((C9_star>>9u)&1u);
u1 e0_8=(u1)((C_e0>>8u)&1u),e0_9=(u1)((C_e0>>9u)&1u);u64 mc98=b64(c9_8),me08=b64(e0_8),d9_89=b64(x1(c9_8,c9_9)),de_89=b64(x1(e0_8,e0_9));
u64 mc99=b64(c9_9),me09=b64(e0_9),am1=x64(NL64_1,mc98),am2=x64(NL64_2,mc99);S1_BITS89_U64(0);S1_BITS89_U64(1);S1_BITS89_U64(2);S1_BITS89_U64(3);
S1_BITS89_U64(4);S1_BITS89_U64(5);S1_BITS89_U64(6);S1_BITS89_U64(7);u64 ms0=b64((u1)(S10_sum&1u)),ms1=b64((u1)((S10_sum>>1u)&1u));
u64 ms2=b64((u1)((S10_sum>>2u)&1u)),ms3=b64((u1)((S10_sum>>3u)&1u));u64 ms4=b64((u1)((S10_sum>>4u)&1u));
S1_FAST_S10_U64(0);S1_FAST_S10_U64(1);S1_FAST_S10_U64(2);S1_FAST_S10_U64(3);S1_FAST_S10_U64(4);S1_FAST_S10_U64(5);S1_FAST_S10_U64(6);S1_FAST_S10_U64(7);
u1 c9_13=(u1)((C9_star>>13u)&1u),c9_14=(u1)((C9_star>>14u)&1u);u1 c9_15=(u1)((C9_star>>15u)&1u),c9_16=(u1)((C9_star>>16u)&1u),c9_17=(u1)((C9_star>>17u)&1u);
u1 e0_14=(u1)((C_e0>>14u)&1u),e0_15=(u1)((C_e0>>15u)&1u);
u64 scin=b64(c9_14),ab0s=b64(c9_13);
u64 raw1=x64(NL64_3,scin);scin=x64(a64(x64(NL64_3,b64(c9_14)),scin),b64(x1(c9_14,c9_15)));u64 raw2=x64(NL64_4,scin);scin=x64(a64(x64(NL64_4,b64(c9_15)),scin),b64(x1(c9_15,c9_16)));
u64 ab3s=x64(NL64_5,scin);scin=x64(a64(x64(NL64_5,b64(c9_16)),scin),b64(x1(c9_16,c9_17)));u64 ab4s=x64(scin,b64((u1)((C9_star>>26u)&1u)));
u64 me14=b64(e0_14),de1415=b64(x1(e0_14,e0_15)),r1m=x64(raw1,me14);S1_FAST_CE14_U64(0);S1_FAST_CE14_U64(1);S1_FAST_CE14_U64(2);S1_FAST_CE14_U64(3);
S1_FAST_CE14_U64(4);S1_FAST_CE14_U64(5);S1_FAST_CE14_U64(6);S1_FAST_CE14_U64(7);u64 ab1s=x64(raw1,b64((u1)((C9_star>>23u)&1u)));
u64 ab2s=x64(raw2,b64((u1)((C9_star>>24u)&1u)));ab0s=x64(ab0s,b64((u1)((C9_star>>22u)&1u)));ab3s=x64(ab3s,b64((u1)((C9_star>>25u)&1u)));
u64 mh0=b64((u1)(hi5&1u)),mh1=b64((u1)((hi5>>1u)&1u));u64 mh2=b64((u1)((hi5>>2u)&1u)),mh3=b64((u1)((hi5>>3u)&1u));u64 mh4=b64((u1)((hi5>>4u)&1u));
u8 c0x1_5=(u8)(c0x1&31u),c0a1_5=(u8)(c0a1&31u);u8 c4x5_5=(u8)(c4x5&31u),cv5_5=(u8)(cv5&31u),cx0_adj_5=(u8)(add8((u8)C_X0_f0,0x14u)&31u);
S1_HOIST_EPIL_K();
S1_FAST_EPIL_U64_E(0);S1_FAST_EPIL_U64_O(1);S1_FAST_EPIL_U64_E(2);S1_FAST_EPIL_U64_O(3);S1_FAST_EPIL_U64_E(4);S1_FAST_EPIL_U64_O(5);S1_FAST_EPIL_U64_E(6);S1_FAST_EPIL_U64_O(7);
}
#define S1_SLOW_BODY_U64(K, PAR) do { u64 _cea=ce##K,_s1a=s1e1_##K,_s2a=s1e2_##K,_s0a,_s4a; u64 _g=a64(cin##K,ce##K),_x=x64(cin##K,ce##K),_q=o64(_g,a64(ms0,_x)); s1e4_##K=x64(_x,ms0); s1e0_##K=x64(_q,ms1); tmp##K=a64(_q,ms1); s1e1_##K=x64(s1e1_##K,x64(tmp##K,ms2)); tmp##K=a64(tmp##K,ms2); s1e2_##K=x64(s1e2_##K,x64(tmp##K,ms3)); tmp##K=a64(tmp##K,ms3); ce##K=o64(ms4,tmp##K); u64 _ab0=n64(cin##K),_m,_cm; _m=me10; _cm=x64(_cea,_m); _s4a=x64(_ab0,_cm); _cea=x64(_m,a64(x64(_ab0,_m),_cm)); _m=me11; _cm=x64(_cea,_m); _s0a=x64(_ab0,_cm); _cea=x64(_m,a64(x64(_ab0,_m),_cm)); _m = me12; _cm = x64(_cea, _m); tmp##K = x64(_ab0, _cm); _cea = x64(_m, a64(x64(_ab0, _m), _cm)); _s1a = x64(_s1a, tmp##K); _m = me13; _cm = x64(_cea, _m); tmp##K = x64(_ab0, _cm); _cea = x64(_m, a64(x64(_ab0, _m), _cm)); _s2a = x64(_s2a, tmp##K); s1e0_##K=x64(s1e0_##K,a64(ma10,x64(_s0a,s1e0_##K))); s1e1_##K=x64(s1e1_##K,a64(ma10,x64(_s1a,s1e1_##K))); s1e2_##K=x64(s1e2_##K,a64(ma10,x64(_s2a,s1e2_##K))); s1e4_##K=x64(s1e4_##K,a64(ma10,x64(_s4a,s1e4_##K))); ce##K=x64(ce##K,a64(ma10,x64(_cea,ce##K))); _ab0=x64(a64(mp10,cin##K),mc13); cin##K=a64(mc13,a64(mp10,cin##K)); cin##K=x64(cin##K,mc14); ce##K=x64(ce##K,me14); u64 _ab1=x64(NL64_3,cin##K); cin##K=x64(a64(am3,cin##K),d1415); tmp##K = x64(_ab1, ce##K); ce##K = x64(a64(x64(_ab1, me14), ce##K), de1415); s1e3_##K = x64(s1e3_##K, tmp##K); u64 _ab2=x64(NL64_4,cin##K); cin##K=x64(a64(am4,cin##K),d1516); tmp##K = x64(_ab2, ce##K); ce##K = x64(a64(x64(_ab2, me15), ce##K), me15); s1e4_##K = x64(s1e4_##K, tmp##K); u64 _ab3 = x64(NL64_5, cin##K); cin##K = x64(a64(am5, cin##K), d1617); ce##K = x64(me16, a64(x64(_ab3, me16), x64(ce##K, me16))); u64 _ab4 = cin##K; cin##K = x64(a64(mc17, cin##K), d1718); ce##K = x64(me17, a64(x64(_ab4, me17), x64(ce##K, me17))); tmp##K = cin##K; cin##K = a64(mc18, n64(cin##K)); ce##K = x64(me18, a64(x64(tmp##K, me18), x64(ce##K, me18))); tmp##K=a64(mpg,x64(mlo0,a64(x64(cin##K,mlo0),x64(ce##K,mlo0)))); u64 _c22=a64(mp19,cin##K); _ab0=x64(_ab0,x64(_c22,mc22)); _c22=a64(_c22,mc22); _ab1=x64(_ab1,x64(_c22,mc23)); _c22=a64(_c22,mc23); _ab2=x64(_ab2,x64(_c22,mc24)); _c22=a64(_c22,mc24); _ab3=x64(_ab3,x64(_c22,mc25)); _c22=a64(_c22,mc25); _ab4=x64(_ab4,x64(_c22,mc26)); s1e0_##K=x64(s1e0_##K,x64(tmp##K,mh0)); tmp##K=a64(tmp##K,mh0); s1e1_##K=x64(s1e1_##K,x64(tmp##K,mh1)); tmp##K=a64(tmp##K,mh1); s1e2_##K=x64(s1e2_##K,x64(tmp##K,mh2)); tmp##K=a64(tmp##K,mh2); s1e3_##K=x64(s1e3_##K,x64(tmp##K,mh3)); tmp##K=a64(tmp##K,mh3); s1e4_##K=x64(s1e4_##K,x64(tmp##K,mh4)); u64 _sa0=x64(_ab0,_a2m_h),_sa1=x64(_ab1,_a3m_h),_sa2=x64(_ab2,_a4m_##PAR); S1_OUT_##K = s1_epil_hoisted_u64(a0_lo##K,e0_lo##K,x64(_sa0,_k0m),o64(_k0m,_sa0),_sa1,_sa2,_ab3,_ab4,_k1m,_k2m,_k3m,_k4m_##PAR,x64(_sa1,_k1m),x64(_sa2,_k2m),s1e0_##K,s1e1_##K,s1e2_##K,s1e3_##K,s1e4_##K); } while (0)
LOCAL_NOINLINE void s1_10a_d18_d17_u64_slow(
u32 cv5,u32 c0x1,u32 c0a1,u32 c4x5,
u32 C_e0,u32 C9_star,u32 C_X0_f0,
u1 p10_12,u1 a10_eq15,u8 S10_sum,u1 p19_21,u1 p_ge62,u8 lo6,u8 hi5)
{
u8 c9_lo7=(u8)(C9_star&0x7fu),ce0_lo7=(u8)(C_e0&0x7fu);u1 c9b7=(u1)((C9_star>>7u)&1u),ce0b7=(u1)((C_e0>>7u)&1u);
u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7;u8 e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;u64 cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7;
u64 ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;u64 tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;u64 s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;
u64 s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;u64 s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;
u64 s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;u64 s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;
S1_INIT8_U64(0,0x71u);S1_INIT8_U64(1,0x61u);S1_INIT8_U64(2,0x51u);S1_INIT8_U64(3,0x41u);
S1_INIT8_U64(4,0x31u);S1_INIT8_U64(5,0x21u);S1_INIT8_U64(6,0x11u);S1_INIT8_U64(7,0x01u);u1 c9_8=(u1)((C9_star>>8u)&1u),c9_9=(u1)((C9_star>>9u)&1u);
u1 e0_8=(u1)((C_e0>>8u)&1u),e0_9=(u1)((C_e0>>9u)&1u);u64 mc98=b64(c9_8),me08=b64(e0_8),d9_89=b64(x1(c9_8,c9_9)),de_89=b64(x1(e0_8,e0_9));
u64 mc99=b64(c9_9),me09=b64(e0_9),am1=x64(NL64_1,mc98),am2=x64(NL64_2,mc99);S1_BITS89_U64(0);S1_BITS89_U64(1);S1_BITS89_U64(2);S1_BITS89_U64(3);
S1_BITS89_U64(4);S1_BITS89_U64(5);S1_BITS89_U64(6);S1_BITS89_U64(7);u64 ma10=b64(a10_eq15);u64 ms0=b64((u1)(S10_sum&1u)),ms1=b64((u1)((S10_sum>>1u)&1u));
u64 ms2=b64((u1)((S10_sum>>2u)&1u)),ms3=b64((u1)((S10_sum>>3u)&1u));u64 ms4=b64((u1)((S10_sum>>4u)&1u));
u64 me10=b64((u1)((C_e0>>10u)&1u)),me11=b64((u1)((C_e0>>11u)&1u));u64 me12=b64((u1)((C_e0>>12u)&1u)),me13=b64((u1)((C_e0>>13u)&1u));
u64 mc13=b64((u1)((C9_star>>13u)&1u)),mp10=b64(p10_12);u1 c9_14=(u1)((C9_star>>14u)&1u),c9_15=(u1)((C9_star>>15u)&1u),c9_16=(u1)((C9_star>>16u)&1u);
u1 c9_17=(u1)((C9_star>>17u)&1u),c9_18=(u1)((C9_star>>18u)&1u);u1 e0_14=(u1)((C_e0>>14u)&1u),e0_15=(u1)((C_e0>>15u)&1u);u64 mc14=b64(c9_14),me14=b64(e0_14);
u64 am3=x64(NL64_3,mc14),d1415=b64(x1(c9_14,c9_15)),de1415=b64(x1(e0_14,e0_15));u64 am4=x64(NL64_4,b64(c9_15)),d1516=b64(x1(c9_15,c9_16)),me15=b64(e0_15);
u64 am5=x64(NL64_5,b64(c9_16)),d1617=b64(x1(c9_16,c9_17)),me16=b64((u1)((C_e0>>16u)&1u));
u64 mc17=b64(c9_17),d1718=b64(x1(c9_17,c9_18)),me17=b64((u1)((C_e0>>17u)&1u));u64 mc18=b64(c9_18),me18=b64((u1)((C_e0>>18u)&1u));
u64 mp19=b64(p19_21),mpg=b64(p_ge62),mlo0=b64((u1)(lo6&1u));u64 mc22=b64((u1)((C9_star>>22u)&1u)),mc23=b64((u1)((C9_star>>23u)&1u));
u64 mc24=b64((u1)((C9_star>>24u)&1u)),mc25=b64((u1)((C9_star>>25u)&1u));u64 mc26=b64((u1)((C9_star>>26u)&1u));
u64 mh0=b64((u1)(hi5&1u)),mh1=b64((u1)((hi5>>1u)&1u));u64 mh2=b64((u1)((hi5>>2u)&1u)),mh3=b64((u1)((hi5>>3u)&1u));u64 mh4=b64((u1)((hi5>>4u)&1u));
u8 c0x1_5=(u8)(c0x1&31u),c0a1_5=(u8)(c0a1&31u);u8 c4x5_5=(u8)(c4x5&31u),cv5_5=(u8)(cv5&31u),cx0_adj_5=(u8)(add8((u8)C_X0_f0,0x14u)&31u);
u8 _Kb=sub8(add8(add8(cx0_adj_5,x8(c0a1_5,a8(a0_lo7,c0x1_5))),x8(cv5_5,a8(e0_lo7,c4x5_5))),a0_lo7);
u64 _k0m=b64((u1)(_Kb&1u)),_k1m=b64((u1)((_Kb>>1u)&1u)),_k2m=b64((u1)((_Kb>>2u)&1u)),_k3m=b64((u1)((_Kb>>3u)&1u));
u1 _k4_o=(u1)((_Kb>>4u)&1u),_k4_e=x1(_k4_o,x1(not1((u1)((c0x1_5>>4u)&1u)),(u1)((c4x5_5>>4u)&1u)));u64 _k4m_o=b64(_k4_o),_k4m_e=b64(_k4_e);
u64 _a2m_h=b64((u1)((a0_lo7>>2u)&1u)),_a3m_h=b64((u1)((a0_lo7>>3u)&1u)),_a4m_o=b64((u1)((a0_lo7>>4u)&1u)),_a4m_e=n64(_a4m_o);
S1_SLOW_BODY_U64(0,e);S1_SLOW_BODY_U64(1,o);S1_SLOW_BODY_U64(2,e);S1_SLOW_BODY_U64(3,o);S1_SLOW_BODY_U64(4,e);S1_SLOW_BODY_U64(5,o);S1_SLOW_BODY_U64(6,e);S1_SLOW_BODY_U64(7,o);
}
#ifndef S3B_H7_6C_Y22_0_Y23_0_H
#define S3B_H7_6C_Y22_0_Y23_0_H
#define S3B_H7_6C_Y22_0_Y23_0_N_CORNERS 6u
#define S3B_H7_6C_Y22_0_Y23_0_N_XOR 2673u
#define S3B_H7_6C_Y22_0_Y23_0_N_AND 992u
#define S3B_H7_6C_Y22_0_Y23_0_N_OR 954u
#define S3B_H7_6C_Y22_0_Y23_0_N_NOT 1589u
#define S3B_H7_6C_Y22_0_Y23_0_N_OPS 4619u
#define X(d,a,b) u16 d=x16(a,b);
#define A(d,a,b) u16 d=a16(a,b);
#define O(d,a,b) u16 d=o16(a,b);
#define N(d,a) u16 d=n16(a);
#define G(d,a,b) u16 d=a16(n16(a),n16(b));
#define H(d,a,b) u16 d=a16(a,n16(b));
#define _I(d,a,b) u16 d=a16(n16(a),b);
#define J(d,a,b) u16 d=o16(a,n16(b));
#define _K(d,a,b) u16 d=o16(n16(a),b);
#define L(d,a,b) u16 d=o16(n16(a),n16(b));
#define E(d,a,b) u16 d=x16(a,n16(b));
#define Q(f,c,m,a,b) f(c,m)=o16(a,b);
#define U(f,c,m,a,b) f(c,m)=o16(n16(a),b);
#define _V(f,c,m,a,b) f(c,m)=o16(a,n16(b));
#define W(f,c,m,a,b) f(c,m)=x16(a,b);
#define Z(f,c,m,a) f(c,m)=n16(a);
#define Y(f,c,m,a) f(c,m)=a;
#define B(f,c,m,a,b) f(c,m)=a16(a,b);
#define _C(f,c,m,a,b) f(c,m)=a16(a,n16(b));
#define D(f,c,m,a,b) f(c,m)=a16(n16(a),b);
#define F(f,c,m,a,b) f(c,m)=a16(n16(a),n16(b));
#define P(f,c,m,a,b) f(c,m)=n16(o16(a,b));
#define _R(f,c,m,a,b) f(c,m)=n16(o16(a,n16(b)));
#define _M(f,c,a) f(c)=a16(a,LVAL);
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
#define S LY16
#define T LY17
#define aa LY18
#define ab LY19
#define ac LY20
#define ad LY21
#define ae LY22
#define af LY23
#define ag LY24
#define ah LY25
#define ai LPAR
#define aj LPL0
#define ak LR2B
#define al LR2S
#define am LB1
#define an D10
#define ao D11
#define ap D12
#define S3B_H7_6C_Y22_0_Y23_0_EVAL(oa,ob) do{\
X(cY,j,ab)X(em,d,ag)X(bI,k,l)X(ar,h,i)X(aq,h,ai)X(au,i,j)X(wK,e,w)X(b_,d,e)X(wW,z,S)X(be,ab,ac)X(kj,h,ag)X(bf,i,k)X(aW,n,x)X(aK,x,z)X(xP,h,x)X(cb,n,w)X(dY,ad,cY)X(mg,i,cY)X(a_,z,em)X(AA,ad,em)X(arv,o,wK)X(et,g,wW)X(br,aq,kj)X(asR,ab,kj)X(atQ,o,aW)X(av,k,xP)X(eQ,i,dY)X(aH,ad,a_)X(aL,e,AA)X(jq,wW,arv)X(eU,mg,et)X(uC,ac,et)X(bc,ad,br)X(aP,l,br)X(aT,bI,br)X(bX,ag,atQ)X(cQ,ai,jq)X(awU,br,jq)X(wD,e,eU)X(j4,z,uC)X(wF,kj,uC)X(as,bI,bc)X(at,l,bc)X(j9,k,bX)X(fq,ad,bX)X(wT,a_,j4)X(dw,ab,wF)X(ky,e,dw)X(fM,ad,dw)X(yg,e,fM)G(ba,k,l)G(d6,l,n)G(mT,l,bc)G(g5,AA,aa)_I(g9,l,br)H(n7,em,aa)A(cH,d,e)H(mX,bI,bc)A(nj,bI,br)X(km,j,g5)X(ax,n,mT)X(bn,n,g9)X(dh,ab,n7)X(aB,ab,g5)\
X(cU,n,mX)X(aJ,g5,n7)X(ca,n,nj)X(aAr,d6,bI)X(gT,aa,km)X(ay,l,ax)X(aAE,i,ax)X(aAH,ad,ax)X(bL,e,ax)X(ic,aa,dh)X(rQ,cH,b_)X(az,ba,cU)X(bE,ba,ca)X(aI,cY,gT)X(tY,ab,gT)X(ui,i,ay)X(ut,km,et)X(aA,bI,az)X(aU,wK,aI)X(bw,e,tY)X(awT,br,ui)X(wB,d6,jq)X(j2,ic,eU)X(awV,aI,eU)X(wE,cH,ut)X(aw,ax,bc)X(j7,bn,bc)X(fm,az,bc)X(wH,bE,bc)X(bY,bn,aP)X(awW,az,aT)X(fn,aAr,bX)X(aV,aa,aU)X(aZ,d,aU)X(bd,ad,aU)X(bZ,n,bw)X(a7,i,bw)X(cA,mT,wB)X(dv,g9,wB)X(cS,d6,cQ)X(cB,g9,awU)X(wO,dh,wD)X(wP,rQ,j2)X(aw1,i,j2)X(wS,aJ,wE)X(kc,cH,j4)X(aD,l,aw)X(aw3,i,aw)X(wY,i,j7)X(aw4,aP,j7)X(wZ,i,fm)X(w3,i,wH)X(fx,j,fn)X(w4,ad,fn)X(aN,d,aV)X(bg,ad,aV)X(dE,w,aZ)X(bh,ad,aZ)X(xb,i,bZ)X(kq,d,bZ)X(kr,l,bZ)X(axc,ba,bZ)X(axd,cU,bZ)X(a4,aW,bZ)\
X(a9,d,a7)X(dF,l,cA)X(fF,d,cA)X(ku,d6,cA)X(fG,d,dv)X(xf,d,cB)X(axn,i,wO)X(axp,i,wP)X(axs,i,wS)X(kv,a_,kc)X(fH,aH,kc)X(xl,i,aD)X(axw,ad,aD)X(xm,aP,wY)X(kC,bI,wZ)X(bl,ad,aN)X(k2,j,aN)X(xQ,d,dE)X(bx,aW,xb)X(fZ,ad,kq)X(by,aW,kq)X(xS,d,kr)X(axM,aK,a4)X(k3,w,a9)X(f1,d,dF)X(dJ,aP,ku)X(x6,b_,kv)X(lg,cH,fM)X(ax7,aP,xl)X(cV,w3,xm)X(ga,i,kC)X(ax9,ad,kC)X(ayM,aK,bx)X(cD,d,fZ)X(lE,aJ,fZ)X(yR,cQ,fZ)X(ayN,aK,by)X(dT,i,xS)X(zq,b_,lg)X(bJ,e,ga)X(cW,i,cD)X(cX,aa,cD)X(Al,l,cD)X(Am,ba,cD)X(bm,aW,cD)X(md,aJ,cD)X(az9,ca,lE)X(me,cb,lE)X(az_,aa,dT)X(aAa,d,dT)X(Ap,cS,dT)X(bN,d,cW)X(eo,aa,cW)X(aq3,ba,cW)X(bo,aW,cW)X(ru,aJ,cW)X(cd,ad,cX)X(rv,l,cX)X(aq4,ba,cX)X(bi,aW,cX)X(ie,aJ,cX)X(aq5,aJ,Al)X(aq6,d,Am)X(ig,aJ,bm)\
X(aq7,aK,bm)X(rw,ca,md)X(ih,cb,md)X(iB,l,bN)X(iC,ba,bN)X(ew,ad,bN)X(ex,aa,bN)X(bj,aW,bN)X(iD,aJ,bN)X(iE,cQ,bN)X(iF,l,eo)X(asf,ba,eo)X(bk,aW,eo)X(asg,aK,bo)X(iG,cb,ru)X(cf,d,cd)X(c_,i,cd)X(ash,l,cd)X(asi,cU,cd)X(bq,aW,cd)X(cg,n,cd)X(asj,aJ,rv)X(iH,aJ,bi)X(ask,aK,bi)X(asl,ca,ie)X(ey,cb,ie)X(asm,i,rw)X(iN,aa,iB)X(sx,cS,iB)X(sy,ad,iC)X(asQ,aa,iC)X(sz,cU,ew)X(aX,aW,ew)X(bs,aW,ex)X(iO,aJ,ex)X(sA,cQ,ex)X(aC,a_,bj)X(eB,aJ,bj)X(asS,ca,iD)X(iP,cb,iD)X(sB,aa,iF)X(asV,aJ,iF)X(eC,aJ,bk)X(asW,aK,bk)X(iR,cU,cf)X(sC,i,cf)X(iS,l,cf)X(as0,ba,cf)X(aS,aW,cf)X(sD,l,c_)X(sE,cU,c_)X(aY,aW,c_)X(as1,aK,bq)X(ck,i,cg)X(sQ,aJ,iN)X(sR,cS,iN)X(atn,d,sz)X(ato,aK,aX)X(iX,aJ,bs)X(atp,ca,iO)X(iY,cb,iO)X(aM,d,aC)X(aO,i,aC)X(aQ,aa,aC)\
X(sV,aK,aC)X(cn,aH,eB)X(atv,aJ,sB)X(iZ,aW,eC)X(sX,i,iR)X(atw,aa,iR)X(bD,aW,sC)X(eH,cS,iS)X(atx,aK,aS)X(a6,ad,aS)X(aty,az,sE)X(sY,aK,aY)X(atT,aa,sQ)X(aE,i,aM)X(aG,aa,aM)X(tm,aK,aO)X(co,d,cn)X(eJ,aa,cn)X(eK,i,cn)X(at0,aK,cn)X(at1,ca,iZ)X(tp,cb,iZ)X(bW,mX,sX)X(tr,i,eH)X(ts,aa,eH)X(di,aW,a6)X(bt,aa,a6)X(aF,a_,a6)X(i8,aJ,a6)X(tv,d,sY)X(aR,aa,aE)X(a5,b_,tm)X(je,aH,co)X(dj,aa,co)X(eP,i,co)X(aui,aK,co)X(auj,aK,eJ)X(auk,aK,eK)X(cM,au,bW)X(eR,l,di)X(aus,ba,di)X(jf,aJ,di)X(tK,cQ,di)X(jg,aJ,bt)X(aut,aK,aF)X(tL,aH,tv)X(t_,ax,a5)X(ua,az,a5)X(ub,aD,a5)X(dk,i,dj)X(auC,aK,dj)X(auD,aK,eP)X(eS,d,cM)X(jo,aa,eR)X(auH,aJ,eR)X(uk,cS,eR)X(auI,ca,jf)X(jp,cb,jf)X(bb,b_,tL)X(eW,d,dk)X(auW,aK,dk)X(auZ,aJ,jo)X(uE,cS,jo)X(avd,aK,eW)\
_I(mC,n,ba)H(mW,au,aw3)G(g6,mg,aB)G(KS,c_,ax)G(g8,aH,sY)G(mH,j,aw)_I(mJ,gT,cY)G(Ck,bZ,ax)G(g2,aH,axM)H(Dl,au,awT)_I(mR,eQ,aI)A(mS,cW,ay)A(ea,a_,asg)G(mU,j,axw)H(eb,dY,aB)A(mV,cX,ay)A(ec,a_,ask)A(m_,dY,aI)A(nd,cD,ay)H(ed,a_,aq7)G(ns,eQ,aB)A(nt,eo,ay)H(ef,a_,asW)G(nA,cY,km)H(IR,cd,ax)H(eg,aH,as1)A(nB,mg,aI)H(Kd,xb,ax)H(eh,aH,ayM)A(MR,au,wY)G(ei,eQ,dh)H(n9,iZ,bn)H(ej,auC,aH)_I(Oy,j,j7)A(ek,dY,ic)H(n_,md,bn)H(el,auD,aH)H(d1,dY,dh)H(mD,ie,bn)G(d2,auW,aH)_I(d3,eQ,ic)H(mE,ru,bn)G(d4,aui,aH)G(mF,j,aD)A(BO,bZ,ay)H(mG,au,xl)A(BU,c_,ay)H(B1,ew,ax)_I(gY,ato,aH)H(B7,cf,ax)_I(d5,atx,aH)_I(mI,ex,ay)_I(gZ,a_,tL)_I(mK,fZ,ay)_I(g0,a_,tm)_I(Cn,di,ay)G(g1,a_,aut)_I(mL,bN,ay)G(g3,a_,sV)G(Cy,kq,ax)G(g4,ayN,aH)G(CG,sC,ax)G(mM,tv,aH)G(mN,iD,bn)\
H(d7,aH,at0)G(mO,jf,bn)H(d8,aH,avd)G(mP,lE,bn)A(d9,aH,auk)G(mQ,iO,bn)A(d_,aH,auj)_I(Dj,cf,ay)_I(Dq,ew,ay)H(mY,au,wZ)G(Gg,sE,az)G(mZ,j,fm)G(Gl,axd,az)A(na,au,ax9)H(nb,aq3,aA)_I(nc,j,awW)H(ne,aq4,aA)H(nf,Am,aA)H(ng,asf,aA)H(nh,asi,az)H(ni,atn,az)A(nk,au,w3)H(nl,at1,bE)_I(nm,j,wH)H(nn,rw,bE)H(no,asl,bE)H(np,asm,bE)_I(nq,j,ga)H(Hf,axc,aA)A(ee,au,kC)H(Hl,aty,aA)H(nr,sz,az)H(Hu,iR,az)G(Hz,asQ,aA)G(HE,aq6,aA)G(nu,aus,aA)G(HN,iC,aA)G(nv,atw,az)G(HX,sX,az)G(nw,asS,bE)G(nx,auI,bE)G(ny,az9,bE)G(nz,atp,bE)G(Is,as0,aA)G(Iy,sy,aA)H(nC,au,ui)H(nD,sD,aD)G(nE,j,ay)H(nF,kr,aD)A(nG,au,ax7)G(nH,sB,aw)_I(nI,j,aAH)G(nJ,rv,aw)G(nK,Al,aw)G(nL,iF,aw)G(nM,ash,aD)G(nN,aAa,aD)H(nO,au,xm)_I(nP,asV,bY)G(nQ,j,aw4)_I(nR,aq5,bY)_I(nS,asj,bY)_I(nT,atv,bY)_I(nU,j,ax)\
G(LP,kr,aw)A(g7,au,aAE)G(LV,sD,aw)G(nV,dT,aD)G(nW,iS,aD)H(nX,iN,aw)H(nY,jo,aw)H(nZ,eR,aw)H(n0,iB,aw)H(n1,xS,aD)H(n2,az_,aD)A(n3,atT,bY)A(n4,auH,bY)A(n5,auZ,bY)A(n6,sQ,bY)H(MZ,iS,aw)H(M4,dT,aw)X(bz,k,mH)X(bA,k,mZ)X(bK,k,mU)X(bB,k,nc)X(bp,k,nE)X(cK,k,Oy)X(dd,k,nm)X(jj,k,mF)X(uV,k,nq)X(bF,k,nI)X(du,k,nQ)X(wA,k,nU)X(wM,ba,mC)X(xh,m_,ed)X(kA,mR,ea)X(xn,g6,g8)X(xq,eb,ec)X(xs,nB,eh)X(xx,eb,g1)X(xB,ns,ef)X(xD,nA,eg)X(axH,e,mJ)X(xT,ea,nH)X(x0,ed,nK)X(x3,ef,nL)X(x4,ec,nJ)X(x9,ei,d_)X(ye,d1,d8)X(yf,eh,ni)X(yi,d3,d4)X(yk,d1,d2)X(ym,d3,d7)X(yq,ek,el)X(ys,ei,ej)X(yv,ek,d9)X(yA,g3,n0)X(yF,g0,nY)X(yI,gZ,nX)X(yM,g1,nZ)X(ayI,mF,Dj)X(yQ,nd,ed)X(yY,nt,ef)X(lF,mS,ea)X(ze,gY,nV)X(lK,mV,ec)X(zi,mK,g0)X(ay7,mI,gZ)\
X(zp,mL,g3)X(zr,eh,nN)X(azl,eh,cH)X(zw,ee,Hl)X(azr,eg,nh)X(zE,eg,nM)X(zJ,d5,nW)X(zN,g2,nF)X(zU,g8,nD)X(zY,mM,n2)X(Ac,g4,n1)X(azX,g4,nv)X(Ah,gY,nr)X(az6,ee,Iy)X(bM,j,bz)X(cE,j,bA)X(cc,j,bK)X(cF,j,bB)X(cG,j,bp)X(cZ,j,cK)X(en,j,dd)X(ii,j,jj)X(rA,j,uV)X(ce,j,bF)X(er,j,du)X(rJ,j,wA)X(bP,g6,be)X(bQ,mJ,be)X(c2,mR,be)X(iz,eb,be)X(c4,m_,be)X(c5,ns,be)X(da,nA,be)X(ch,nB,be)X(r7,ei,be)X(sh,ek,be)X(sl,d1,be)X(sq,d3,be)X(bR,mW,bf)X(bC,Dl,bf)X(cL,MR,bf)X(sL,mG,bf)X(bS,mY,bf)X(bT,na,bf)X(df,nk,bf)X(sW,ee,bf)X(bU,nC,bf)X(bV,nG,bf)X(dg,nO,bf)X(s9,g7,bf)X(tl,nf,xh)X(tq,nb,kA)X(at2,ne,xq)X(ty,nu,xx)X(eO,mH,xP)X(ue,xh,gT)X(eX,aB,bP)X(dm,bL,bP)X(dn,bL,bQ)X(uW,bL,c2)X(cN,aB,iz)X(va,bL,c4)X(cr,aB,c5)X(fa,bL,c5)\
X(dq,aB,da)X(bu,au,bR)X(ct,au,bC)X(dt,au,cL)X(vP,au,sL)X(bG,au,bS)X(cu,au,bT)X(ff,au,df)X(awm,au,sW)X(bH,au,bU)X(cw,au,bV)X(fh,au,dg)X(awA,au,s9)X(cP,c2,aI)X(cx,c4,aI)X(fi,bQ,aI)X(fj,ch,aI)X(wz,et,ue)X(wC,xs,eU)X(j3,xD,ut)X(fk,l,dm)X(fl,l,dn)X(j5,bL,cN)X(wG,bL,cr)X(j6,d,fa)X(cR,b_,dq)X(wI,dm,bc)X(j8,dn,bc)X(fo,bM,bX)X(fp,bC,bX)X(j_,BO,bX)X(fr,bu,bX)X(wJ,vP,bX)X(fs,bL,cP)X(ka,bL,cx)X(awX,bK,bw)X(awY,bB,bw)X(awZ,bF,bw)X(wL,mC,cQ)X(wN,xn,wD)X(aw0,yi,j2)X(wQ,kA,awV)X(wR,xx,wE)X(kb,g2,j4)X(kd,ue,wF)X(ke,d,fk)X(wU,aB,fk)X(wV,d,fl)X(kf,aI,fl)X(ft,aB,j5)X(aw2,aB,j6)X(fu,ay,cR)X(wX,ax,cR)X(kg,cR,aw)X(aw5,dm,at)X(aw6,dn,at)X(kh,fa,at)X(aw7,wG,at)X(fv,cR,fm)X(dz,wM,j9)X(fw,mU,j9)X(ki,ayI,j9)X(fy,nE,fn)X(w5,nU,fn)\
X(dA,Ck,fo)X(dB,B7,fo)X(cT,Cy,fo)X(dC,IR,fo)X(fz,nt,fp)X(fA,mI,fp)X(fB,mS,fp)X(fC,mL,fp)X(w6,cZ,fq)X(w7,dt,fq)X(w9,cK,fq)X(w_,cL,fq)X(aw8,ii,j_)X(aw9,aU,j_)X(fD,KS,fr)X(fE,Kd,fr)X(dD,B1,fr)X(kk,CG,fr)X(kl,Dq,wJ)X(xa,BU,wJ)X(kn,d,fs)X(aw_,at,fs)X(ko,d,ka)X(axa,at,ka)X(axb,zw,aV)X(ks,zr,cA)X(kt,zE,cA)X(xc,zN,cA)X(xd,zU,cA)X(axe,nT,dv)X(axf,nS,dv)X(axg,nR,dv)X(axh,nP,dv)X(xe,nj,wL)X(axi,d4,cB)X(axj,d2,cB)X(axk,el,cB)X(axl,ej,cB)X(axm,ys,wO)X(axo,ym,wP)X(axq,yq,aw1)X(axr,ye,wS)X(xg,aH,kb)X(axt,axH,kb)X(axu,d5,kc)X(kw,ec,wT)X(kx,ef,wT)X(fI,cc,kd)X(fJ,cF,kd)X(dG,ce,kd)X(fK,xB,dw)X(kz,xq,dw)X(fL,xs,dw)X(xi,aB,ke)X(xj,at,ke)X(fN,aI,wV)X(fO,d,ft)X(xk,at,ft)X(fP,aB,fu)X(axv,d,fu)X(axx,cR,aD)X(axy,d,kg)X(kB,d,kh)X(kD,aB,fv)\
X(axz,d,fv)X(fQ,j,dz)X(xo,i,dz)X(fR,mZ,dz)X(fS,nc,dz)X(xp,nq,dz)X(dH,mV,fw)X(dI,Cn,fw)X(kE,nd,fw)X(kF,mK,fw)X(fT,nG,fx)X(fU,nC,fx)X(fV,nI,fx)X(xr,g7,fx)X(fW,nF,fy)X(fX,nM,fy)X(kG,nW,fy)X(kH,n1,fy)X(kI,nQ,w4)X(kJ,nO,w4)X(kK,MZ,w5)X(xt,LP,w5)X(kL,aU,dA)X(xu,ax,dA)X(axA,j,dA)X(kM,ax,dB)X(xv,j,dB)X(xw,aZ,cT)X(axB,ax,cT)X(axC,av,cT)X(axD,j,cT)X(kN,aV,dC)X(xy,j,dC)X(axE,av,dC)X(xz,ay,fz)X(kO,au,fz)X(xA,ay,fA)X(kP,au,fA)X(kQ,au,fB)X(xC,bd,fB)X(kR,au,fC)X(kS,n_,w6)X(kT,mP,w6)X(kU,mE,w7)X(kV,mN,w7)X(kW,mD,w9)X(kX,mO,w9)X(kY,n9,w_)X(kZ,mQ,w_)X(axF,jj,aw9)X(xE,aV,fD)X(k0,au,fD)X(xF,ax,fD)X(xG,aU,fE)X(xH,au,fE)X(xI,ax,fE)X(k1,aZ,dD)X(axG,au,dD)X(axI,ax,dD)X(fY,au,kk)X(axJ,aV,xa)X(xJ,au,xa)X(xK,at,kn)X(xL,aI,kn)\
X(xM,at,ko)X(xN,aI,ko)X(xO,kk,aN)X(axK,dB,aN)X(axL,fz,bg)X(cC,ch,dE)X(xR,fC,bh)X(xU,xT,dF)X(xV,x0,dF)X(xW,x3,dF)X(xX,x4,dF)X(k4,ze,fF)X(xY,zJ,fF)X(xZ,zY,fF)X(x2,Ac,fF)X(k5,j5,ku)X(k6,fs,ku)X(axN,n6,fG)X(axO,n5,fG)X(axP,n4,fG)X(axQ,n3,fG)X(axR,d4,axe)X(axS,d2,axf)X(axT,el,axg)X(axU,ej,axh)X(dK,ag,xe)X(f2,em,xe)X(axV,mE,axi)X(axW,mD,axj)X(axX,n_,axk)X(axY,n9,axl)X(axZ,d9,xf)X(ax0,d7,xf)X(ax1,yk,axn)X(ax2,yv,axp)X(ax3,x9,axs)X(k7,e,xg)X(dL,asR,axt)X(k8,g0,kv)X(x5,g3,kv)X(x7,d5,fH)X(k9,gY,fH)X(x_,mM,fH)X(ax4,azl,fH)X(ya,bw,fI)X(yb,bw,fJ)X(yc,bw,dG)X(f3,kA,ky)X(f4,xn,ky)X(k_,xD,ky)X(la,bC,fK)X(yd,bT,fK)X(lb,bV,fK)X(dM,av,fK)X(f5,bK,kz)X(f6,bB,kz)X(f7,bF,kz)X(lc,bu,fL)X(ld,bG,fL)X(le,bH,fL)X(lf,av,fL)X(f8,ys,fM)X(f9,yk,fM)X(lh,aB,xj)\
X(f_,at,fN)X(ax5,Ac,fN)X(ax6,aB,fO)X(li,at,fO)X(lj,at,fP)X(yh,d,fP)X(ax8,aB,kB)X(lk,d,kD)X(gb,mY,fQ)X(yj,ad,fQ)X(ll,az6,fQ)X(ax_,axb,fQ)X(gc,na,xo)X(yl,zw,xo)X(gd,Gl,fR)X(ge,nh,fR)X(gf,Hu,fR)X(lm,nv,fR)X(dN,nu,fS)X(dO,ne,fS)X(ln,nf,fS)X(lp,HE,fS)X(lq,Is,xp)X(yn,Hf,xp)X(yo,j,dH)X(aya,ay,dH)X(ayb,bg,dH)X(lr,j,dI)X(ayc,ay,dI)X(ls,j,kE)X(yp,bd,kE)X(gg,j,kF)X(yr,bh,kF)X(gh,nH,fT)X(gi,n0,fT)X(gj,nL,fT)X(gk,nX,fT)X(lt,nD,fU)X(gl,nN,fU)X(gm,nV,fU)X(lu,n2,fU)X(dP,nK,fV)X(gn,nY,fV)X(lv,nJ,fV)X(lw,nZ,fV)X(lx,M4,xr)X(yt,LV,xr)X(go,j,fW)X(yu,aD,fW)X(ayd,aU,fW)X(ly,j,fX)X(aye,aD,fX)X(ayf,aV,fX)X(dQ,j,kG)X(ayg,aN,kG)X(dR,j,kH)X(yw,aZ,kH)X(lz,nS,kI)X(lA,n4,kI)X(yx,j,kI)X(yy,j,kJ)X(yz,nP,kJ)X(ayh,n6,kJ)X(ayi,aU,xt)\
X(yB,j,xt)X(yC,ax,kL)X(ayj,j,kL)X(ayk,av,xu)X(yD,j,kM)X(ayl,aN,kM)X(aym,aN,xv)X(yE,j,xw)X(ayn,ax,kN)X(ayo,j,kN)X(ayp,ax,xy)X(ayq,av,xz)X(yG,bg,kO)X(ayr,av,xA)X(ays,ay,kQ)X(ayt,bd,kQ)X(ayu,ay,xC)X(yH,ay,kR)X(ayv,bh,kR)X(ayw,av,kS)X(ayx,av,kT)X(yJ,au,xE)X(ayy,ax,k0)X(ayz,av,xF)X(yK,au,xG)X(ayA,av,xI)X(yL,au,k1)X(ayB,ax,k1)X(yN,ax,fY)X(ayC,aN,fY)X(lB,aI,xK)X(lC,aI,xM)X(ayD,ax,xO)X(yO,kP,bl)X(ayE,fA,bl)X(ayF,dI,bl)X(ayG,ki,k2)X(ayH,kK,k2)X(dS,ay,cC)X(gp,fm,cC)X(lD,aw,cC)X(ayJ,aD,cC)X(yP,ax,cC)X(ayK,wC,xQ)X(ayL,ay,xR)X(ayO,kl,k3)X(yS,ad,xU)X(yT,ad,xV)X(yU,ad,xW)X(yV,ad,xX)X(yW,yA,f1)X(yX,yF,f1)X(yZ,yI,f1)X(y3,yM,f1)X(y_,yQ,dJ)X(za,yY,dJ)X(zb,lF,dJ)X(zc,lK,dJ)X(ayP,lK,k5)X(ayQ,wM,k5)X(ayR,lF,k6)X(zd,zp,k6)X(ayS,d_,axN)X(ayT,d9,axO)\
X(ayU,d8,axP)X(ayV,d7,axQ)X(ayW,np,dK)X(ayX,no,dK)X(ayY,nn,dK)X(ayZ,nl,dK)X(ay0,nz,f2)X(ay1,ny,f2)X(ay2,nx,f2)X(ay3,nw,f2)X(ay4,mP,axZ)X(ay5,mN,ax0)X(lG,g2,k7)X(zg,ii,dL)X(lH,rA,dL)X(lI,rJ,dL)X(lJ,aH,dL)X(ay6,av,dL)X(lL,gZ,x6)X(lM,g1,x6)X(lN,b_,x7)X(zh,b_,k9)X(gq,ct,f3)X(gr,cu,f3)X(gs,cw,f3)X(dU,av,f3)X(lO,bu,f4)X(gt,bG,f4)X(lP,bH,f4)X(gu,av,f4)X(dV,bz,k_)X(gv,bA,k_)X(lQ,bp,k_)X(gw,aL,la)X(gx,aL,yd)X(zj,aL,lb)X(zk,kO,dM)X(zl,aL,f5)X(zm,aL,f6)X(lR,aL,f7)X(zn,aL,lc)X(ay8,a7,lc)X(ay9,aL,ld)X(ay_,a7,ld)X(aza,aL,le)X(azb,a7,le)X(zo,xH,lf)X(lS,yv,lg)X(gy,ym,lg)X(azc,dt,f8)X(azd,ff,f8)X(aze,fh,f8)X(lT,av,f8)X(lU,yq,yg)X(gz,yi,yg)X(azf,cZ,f9)X(azg,en,f9)X(azh,er,f9)X(lV,av,f9)X(zs,d,lh)X(azi,aI,f_)X(zt,d,f_)X(zu,aB,li)X(zv,d,lj)\
X(azj,cR,ga)X(azk,cC,ga)X(gA,ni,gb)X(gB,Gg,gb)X(dW,nr,gb)X(lW,HX,gb)X(lX,nm,yj)X(lY,nk,yj)X(azm,k3,ll)X(gC,ng,gc)X(gD,Hz,gc)X(gE,nb,gc)X(gF,HN,gc)X(zx,aU,gd)X(zy,j,gd)X(azn,az,gd)X(lZ,j,ge)X(azo,az,ge)X(azp,aV,ge)X(dX,j,gf)X(zz,az,gf)X(azq,aN,gf)X(gG,j,lm)X(zA,aZ,lm)X(zB,j,dN)X(azs,aA,dN)X(azt,bl,dN)X(zC,j,dO)X(azu,aA,dO)X(azv,bg,dO)X(l0,j,ln)X(zD,bd,ln)X(l1,j,lp)X(zF,bh,lp)X(azw,k2,lq)X(azx,aU,yn)X(zG,j,yn)X(zH,bg,yo)X(azy,av,lr)X(zI,bl,lr)X(azz,ay,ls)X(azA,bd,ls)X(azB,ay,yp)X(azC,ay,gg)X(zK,av,gg)X(azD,bh,gg)X(azE,ay,yr)X(l2,au,gh)X(zL,aw,gh)X(azF,bd,gh)X(l3,au,gi)X(zM,aw,gi)X(azG,bh,gi)X(l4,au,gj)X(zO,dM,gj)X(zP,bg,gj)X(l5,au,gk)X(zQ,bl,gk)X(l6,aV,lt)X(zR,au,lt)X(zS,aU,gl)X(zT,au,gl)X(azH,aD,gl)X(l7,aZ,gm)\
X(azI,au,gm)X(gH,au,lu)X(zV,aN,lu)X(azJ,aw,dP)X(zW,j,dP)X(azK,dG,dP)X(azL,bd,dP)X(zX,aw,gn)X(zZ,j,gn)X(azM,bh,gn)X(gI,j,lv)X(z_,bg,lv)X(gJ,j,lw)X(Aa,bl,lw)X(azN,av,lx)X(azO,k3,lx)X(azP,aV,yt)X(Ab,au,yt)X(Ad,aD,go)X(azQ,aU,go)X(azR,aU,yu)X(Ae,aV,ly)X(gK,aD,dQ)X(azS,av,dQ)X(azT,aN,dQ)X(azU,aD,dR)X(azV,aZ,dR)X(azW,aD,yw)X(l8,nR,yx)X(l9,n5,yx)X(l_,nT,yy)X(ma,n3,yy)X(Af,i,yz)X(mb,i,ayh)X(Ag,j,yC)X(azY,aN,yD)X(azZ,ax,yE)X(az0,ay,yG)X(az1,av,yH)X(Ai,ax,yJ)X(az2,ax,yK)X(Aj,ax,yL)X(az3,av,yN)X(Ak,d,lB)X(mc,d,lC)X(az4,ay,yO)X(gL,aI,dS)X(az5,d,dS)X(gM,aI,gp)X(az7,d,gp)X(az8,d,lD)X(An,yQ,yR)X(Ao,zi,yR)X(aAb,ad,yW)X(aAc,ad,yX)X(aAd,ad,yZ)X(aAe,ad,y3)X(dZ,eb,ayQ)X(aAf,d4,ayW)X(aAg,d2,ayX)X(aAh,el,ayY)X(aAi,ej,ayZ)X(aAj,d_,ay0)X(aAk,d9,ay1)\
X(aAl,d8,ay2)X(aAm,d7,ay3)X(mf,g8,lG)X(Aq,eg,lG)X(Ar,ad,lG)X(aAn,av,lH)X(As,av,lI)X(d0,bz,lJ)X(gN,bA,lJ)X(mh,bp,lJ)X(At,j_,ay6)X(gO,kx,lL)X(gP,kw,lM)X(aAo,d5,lN)X(aAp,aH,zh)X(Au,aL,gq)X(Av,a7,gq)X(Aw,aL,gr)X(Ax,a7,gr)X(mi,aL,gs)X(Ay,a7,gs)X(Az,fB,dU)X(gQ,aL,lO)X(mj,aL,gt)X(mk,aL,lP)X(AB,k0,gu)X(AC,aL,dV)X(ml,axE,dV)X(AD,aL,gv)X(AE,ayq,gw)X(AG,ayA,zn)X(aAq,a7,zo)X(AH,cK,lS)X(AI,dd,lS)X(AJ,du,lS)X(aAs,cL,gy)X(aAt,df,gy)X(aAu,dg,gy)X(mm,av,gy)X(gR,x9,zq)X(gS,ye,zq)X(aAv,kY,lT)X(AK,cK,lU)X(AL,dd,lU)X(AM,du,lU)X(aAw,cL,gz)X(aAx,df,gz)X(aAy,dg,gz)X(mn,av,gz)X(aAz,kW,lV)X(aAA,lz,lV)X(aAB,d,zu)X(AN,cP,bJ)X(AO,cx,bJ)X(AP,bP,bJ)X(AQ,bQ,bJ)X(mo,c5,bJ)X(mp,c2,bJ)X(gU,c4,bJ)X(gV,cN,bJ)X(aAC,cr,bJ)X(AR,aU,gA)X(aAD,az,gA)X(AS,au,gA)\
X(gW,az,gB)X(AT,au,gB)X(aAF,aV,gB)X(mq,az,dW)X(aAG,aZ,dW)X(mr,au,dW)X(gX,au,lW)X(AU,aN,lW)X(ms,nn,lX)X(mt,ny,lX)X(AW,j,lX)X(mu,np,lY)X(mv,nw,lY)X(AX,au,lY)X(AY,aA,gC)X(mw,au,gC)X(aAI,bg,gC)X(AZ,aA,gD)X(A7,au,gD)X(A8,bl,gD)X(mx,au,gE)X(A9,dU,gE)X(A_,bd,gE)X(my,au,gF)X(Ba,bh,gF)X(Bb,j,zx)X(Bc,aV,lZ)X(mz,az,dX)X(aAJ,av,dX)X(aAK,aN,dX)X(aAL,aN,zz)X(aAM,az,gG)X(aAN,aZ,gG)X(aAO,az,zA)X(Bd,bl,zB)X(Be,bg,zC)X(Bf,aA,l0)X(aAP,bd,l0)X(aAQ,aA,zD)X(Bg,aA,l1)X(aAR,bh,l1)X(aAS,aA,zF)X(aAT,ay,zH)X(aAU,ay,zI)X(Bh,dU,l2)X(Bi,bd,l2)X(aAV,av,zL)X(Bj,bh,l3)X(aAW,av,zM)X(aAX,aw,l4)X(aAY,bg,l4)X(aAZ,aw,zP)X(Bk,aw,l5)X(aA0,bl,l5)X(aA1,aw,zQ)X(aA2,au,l6)X(mA,aD,l6)X(Bl,gu,zR)X(Bm,au,zS)X(Bn,lf,zT)X(mB,aD,l7)X(aA3,au,l7)X(Bo,aD,gH)X(aA4,aN,gH)\
X(aA5,aD,zV)X(Bp,bd,zW)X(Bq,av,azK)X(Br,av,zX)X(Bs,bh,zZ)X(Bt,aw,gI)X(aA6,bg,gI)X(aA7,aw,z_)X(Bu,aw,gJ)X(aA8,bl,gJ)X(aA9,aw,Aa)X(aA_,av,Ab)X(aBa,aU,Ad)X(aBb,aD,Ae)X(Bv,j,gK)X(aqV,av,gK)X(aqW,aN,gK)X(aqX,av,l8)X(aqY,av,l9)X(aqZ,lT,Af)X(aq0,aU,Ag)X(aq1,au,Ai)X(rr,aZ,Aj)X(aq2,zi,mc)X(ib,at,gL)X(rs,d,gL)X(rt,d,gM)X(aq8,kT,me)X(aq9,l9,me)X(rx,ze,Ap)X(aq_,zr,Ap)X(ij,aB,dZ)X(ik,at2,dZ)X(ep,ty,dZ)X(ry,aa,dZ)X(ara,xB,dZ)X(rz,e,mf)X(arb,aH,mf)X(c1,lN,Aq)X(rB,ea,Ar)X(il,ed,Ar)X(rC,zG,aAn)X(rD,yB,As)X(rE,bw,d0)X(rF,aL,d0)X(im,bw,gN)X(arc,aL,gN)X(io,aL,mh)X(ard,la,gO)X(are,lb,gO)X(cI,d,gO)X(eq,dM,gO)X(rG,f5,gP)X(arf,f6,gP)X(arg,f7,gP)X(bO,d,gP)X(ip,g4,aAo)X(arh,a7,Az)X(rH,ayz,gQ)X(rI,za,AE)X(ari,ayx,AH)X(arj,kV,mm)X(ark,ma,mm)X(arl,dt,gR)\
X(arm,ff,gR)X(arn,fh,gR)X(iq,av,gR)X(aro,cZ,gS)X(arp,en,gS)X(arq,er,gS)X(ir,av,gS)X(arr,ayw,AK)X(ars,kU,mn)X(art,l_,mn)X(rK,d,AN)X(aru,d,AO)X(cJ,bI,AP)X(es,bI,AQ)X(is,d,mo)X(rL,d,gU)X(it,aB,gV)X(arw,ad,gV)X(arx,d,gV)X(rM,au,AR)X(rN,lf,AS)X(rO,au,gW)X(ary,aV,gW)X(arz,av,gW)X(rP,gu,AT)X(arA,aZ,mq)X(arB,av,mq)X(rR,az,mr)X(arC,aZ,mr)X(rS,az,gX)X(arD,aN,gX)X(arE,az,AU)X(arF,av,ms)X(arG,av,mt)X(arH,me,mt)X(iu,no,AW)X(iv,nx,AW)X(arI,mn,mu)X(arJ,mm,mv)X(iw,nl,AX)X(ix,nz,AX)X(arK,av,AY)X(rT,dM,mw)X(rU,bg,mw)X(arL,av,AZ)X(rV,au,A8)X(arM,aA,mx)X(arN,bd,mx)X(arO,a7,A9)X(arP,aA,A_)X(rW,aA,my)X(arQ,bh,my)X(arR,aA,Ba)X(iy,az,Bb)X(arS,az,Bc)X(arT,av,mz)X(arU,aN,mz)X(arV,aA,Bd)X(arW,aA,Be)X(arX,av,Bf)X(rX,av,Bg)X(arY,a7,Bh)X(arZ,aw,Bi)X(rY,mi,aAV)\
X(ar0,aw,Bj)X(ar1,av,Bk)X(ar2,aV,mA)X(rZ,au,mA)X(ar3,aD,Bm)X(ar4,a7,Bn)X(ar5,aZ,mB)X(r1,au,mB)X(ar6,av,Bo)X(ar7,aw,Bp)X(ar8,awZ,Bq)X(r2,aw,Br)X(ar9,aw,Bs)X(ar_,av,Bt)X(asa,av,Bu)X(asb,aN,Bv)X(asc,AM,aqX)X(asd,AJ,aqY)X(ase,av,rr)X(iA,dJ,aq2)X(eu,d,ib)X(asn,kS,ih)X(aso,l8,ih)X(asp,ms,ih)X(r3,dS,rx)X(iI,ad,ij)X(asq,dK,ij)X(iJ,tl,ry)X(r4,tq,ry)X(r5,ng,ara)X(asr,dV,c1)X(r6,gv,c1)X(iK,lQ,c1)X(cj,d,c1)X(ez,aL,c1)X(db,x5,rB)X(eA,k8,il)X(r_,ayk,rE)X(sa,gw,cI)X(sb,gx,cI)X(sc,gk,eq)X(sd,kP,eq)X(se,A7,eq)X(sf,azy,rG)X(ass,zl,bO)X(ast,zm,bO)X(sg,lR,bO)X(asu,wR,bO)X(dc,k7,ip)X(asv,yU,rI)X(asw,mb,iq)X(asx,kZ,iq)X(asy,lA,ir)X(asz,kX,ir)X(si,aI,rK)X(sj,d,cJ)X(sk,aB,cJ)X(asA,ij,cJ)X(asB,aB,is)X(sn,d,it)X(so,ik,arw)X(asC,az,rM)X(asD,a7,rN)X(sp,aV,rO)\
X(iL,mj,arz)X(asE,aZ,rR)X(asF,av,rS)X(asG,AL,arF)X(asH,AI,arG)X(asI,lV,iu)X(asJ,ir,iv)X(asK,lT,iw)X(asL,iq,ix)X(sr,gx,arK)X(asM,aA,rU)X(asN,aA,rV)X(asO,j,iy)X(ss,aU,iy)X(st,aA,rX)X(iM,yS,rY)X(su,aV,rZ)X(asP,aZ,r1)X(sw,lR,ar_)X(asT,lF,iE)X(asU,zp,iE)X(iQ,k6,iE)X(asX,kU,iG)X(asY,l_,iG)X(asZ,mu,iG)X(sF,f5,cg)X(sG,f6,cg)X(sH,f7,cg)X(eD,dV,cg)X(iT,gv,cg)X(iU,lQ,cg)X(as2,kW,ey)X(as3,lz,ey)X(as4,yz,ey)X(as5,iu,ey)X(iV,ty,iI)X(as6,gU,iI)X(as7,mp,iI)X(iW,dh,asq)X(sI,aAJ,r6)X(as8,azS,iK)X(as9,AC,cj)X(as_,AD,cj)X(sJ,j3,cj)X(sK,iK,ez)X(ata,gr,db)X(atb,gs,db)X(cl,d,db)X(eE,dU,db)X(atc,gq,db)X(atd,ya,eA)X(sM,yb,eA)X(ate,yc,eA)X(cm,d,eA)X(sN,ayr,sa)X(sO,arL,sb)X(atf,asa,sg)X(de,d,dc)X(sP,aB,sj)X(eF,g6,asA)X(atg,az,sp)X(ath,rI,sr)X(ati,av,ss)X(atj,zb,iM)\
X(atk,av,su)X(eG,yV,sw)X(atl,xT,sx)X(atm,yA,sx)X(sS,wL,sy)X(sT,yY,sA)X(sU,ay7,sA)X(atq,ma,iP)X(atr,kV,iP)X(ats,mv,iP)X(att,r4,iQ)X(atu,iM,iQ)X(atz,zk,ck)X(atA,AB,ck)X(atB,zO,ck)X(atC,Bl,ck)X(atD,rP,ck)X(atE,rT,ck)X(sZ,gQ,ck)X(atF,bO,sF)X(atG,bO,sG)X(atH,bO,sH)X(i0,eO,eD)X(s0,cj,eD)X(s1,ez,eD)X(atI,cj,iT)X(s2,ez,iT)X(atJ,cj,iU)X(s3,ez,iU)X(s4,tl,as6)X(s5,tq,as7)X(i1,ei,iW)X(i2,d1,iW)X(s6,aa,iW)X(atK,cj,sK)X(atL,Ay,cl)X(atM,Av,cl)X(atN,Ax,cl)X(s7,Au,cl)X(s8,Aw,cl)X(s_,mi,cl)X(atO,wQ,cl)X(ta,l3,eE)X(tb,gF,eE)X(tc,fC,eE)X(i3,bB,sM)X(td,fI,cm)X(te,fJ,cm)X(tf,dG,cm)X(atP,wz,cm)X(tg,im,de)X(i4,rF,de)X(th,io,de)X(i5,yf,eF)X(i6,azr,eF)X(ti,azX,eF)X(atR,Ah,eF)X(tj,im,ati)X(atS,zc,eG)X(tk,so,eG)X(eI,aB,eG)X(atU,x3,sR)X(atV,yI,sR)X(atW,yf,sS)\
X(i7,Ah,sS)X(atX,ix,iY)X(atY,mb,iY)X(atZ,kZ,iY)X(tn,k9,sV)X(eL,aB,atu)X(tt,zE,eH)X(tu,zJ,eH)X(at3,ly,i0)X(at4,lZ,i0)X(at5,dC,i0)X(i9,eO,s0)X(eM,d0,s1)X(i_,arT,s2)X(tw,aqV,s3)X(at6,iM,s5)X(tx,d,i1)X(at7,cV,i1)X(tz,d,i2)X(tA,cV,i2)X(ja,ek,s6)X(jb,d3,s6)X(tB,az1,s7)X(at8,av,s8)X(at9,aAW,s_)X(at_,a9,ta)X(aua,a9,tb)X(aub,a9,tc)X(auc,zK,i3)X(aud,r2,i3)X(aue,st,i3)X(tC,zK,td)X(tD,st,te)X(auf,r2,tf)X(jc,axC,i4)X(aug,av,th)X(tE,d,ti)X(eN,es,ti)X(jd,d,atR)X(tF,rQ,eI)X(tG,ch,tn)X(auh,cC,tn)X(tH,iL,eL)X(aul,kY,tp)X(aum,iw,tp)X(aun,sc,bW)X(auo,sd,bW)X(aup,se,bW)X(tI,zU,tr)X(auq,zY,tr)X(tJ,zN,ts)X(aur,ax5,ts)X(auu,dQ,i9)X(auv,dX,i9)X(tM,dB,i9)X(tN,zg,eM)X(tO,lH,eM)X(auw,lI,eM)X(aux,As,eM)X(tP,cV,tx)X(tQ,cV,tz)X(tR,aP,tA)X(jh,cV,ja)X(auy,d,ja)\
X(ji,cV,jb)X(auz,d,jb)X(tS,rW,at8)X(tT,tC,tD)X(tU,dR,aug)X(tV,tE,eN)X(tW,gM,jd)X(tX,k4,jd)X(tZ,io,a5)X(jk,cx,a5)X(jl,bQ,a5)X(uc,fI,a5)X(jm,fJ,a5)X(ud,dG,a5)X(jn,d0,a5)X(uf,gN,a5)X(ug,mh,a5)X(auA,tg,a5)X(auB,i4,a5)X(uh,cJ,tH)X(auE,sJ,cM)X(auF,i_,cM)X(auG,tw,cM)X(uj,kf,tJ)X(ul,lK,tK)X(eT,k5,tK)X(um,bM,tM)X(auJ,av,tN)X(auK,av,tO)X(un,kK,aux)X(uo,aP,tP)X(auL,aP,tQ)X(auM,cB,tR)X(up,d,jh)X(auN,aP,jh)X(auO,d,ji)X(uq,aP,ji)X(ur,iA,tT)X(jr,aI,tV)X(us,i7,tW)X(auP,de,tZ)X(eV,br,jk)X(auQ,k8,jk)X(auR,il,jk)X(dl,bc,jl)X(js,ip,jl)X(uu,r_,t_)X(uw,jc,t_)X(ux,tj,ua)X(auS,tU,ub)X(auT,cm,uc)X(uy,cm,jm)X(uA,arX,jm)X(uB,cm,ud)X(jt,eO,jn)X(uD,dc,jn)X(auU,dc,uf)X(auV,dc,ug)X(auX,j3,eS)X(auY,iL,eS)X(uF,x4,uk)X(uG,yM,uk)X(au0,lA,jp)X(au1,iv,jp)\
X(au2,kX,jp)X(au3,eI,ul)X(uH,br,eT)X(uI,ik,eT)X(ju,ep,eT)X(cq,eG,eT)X(uJ,gt,bb)X(jv,lP,bb)X(uK,gQ,bb)X(uL,mj,bb)X(uM,mk,bb)X(uN,gw,bb)X(uO,gx,bb)X(uP,zj,bb)X(jw,bP,bb)X(jx,cr,bb)X(uQ,cM,um)X(uR,ki,auJ)X(uS,lq,auK)X(uT,d,uo)X(au4,d8,auM)X(au5,aP,up)X(au6,d,uq)X(jy,d,jr)X(uU,An,eV)X(jz,Ao,eV)X(au7,iJ,eV)X(au8,eN,dl)X(au9,dc,js)X(uX,dE,js)X(uY,rX,uy)X(uZ,s4,uA)X(au_,Br,uB)X(ava,go,jt)X(avb,zy,jt)X(avc,dA,jt)X(jA,eO,uD)X(ave,x0,uE)X(avf,yF,uE)X(avg,eI,uF)X(avh,tF,uG)X(avi,lM,uH)X(avj,kw,uH)X(avk,eI,uI)X(u_,tF,ju)X(dp,cH,cq)X(eY,aI,cq)X(vb,iJ,cq)X(jB,ml,cq)X(vc,uj,cq)X(eZ,uu,cq)X(vd,atk,jv)X(avl,cI,uN)X(ve,cI,uO)X(vf,cI,uP)X(vg,rz,jw)X(e8,x_,jw)X(e9,bc,jw)X(avm,lL,jx)X(vh,kx,jx)X(e_,br,jx)X(jC,sI,uQ)X(avn,cB,uT)X(avo,mO,au4)\
X(jD,dl,jy)X(vi,cq,uU)X(vj,zd,jz)X(jE,tT,jz)X(avp,de,uX)X(vk,tS,uY)X(avq,y_,uZ)X(avr,yT,uZ)X(avs,dR,jA)X(avt,gG,jA)X(avu,cT,jA)X(jF,sf,u_)X(jG,aB,dp)X(vl,eN,dp)X(fb,jc,dp)X(dr,um,dp)X(avv,At,eY)X(avw,rC,eY)X(vm,dn,eY)X(avx,awY,vb)X(jH,eS,jB)X(avy,e,jB)X(vn,xQ,vc)X(avz,j8,eZ)X(vo,dl,eZ)X(avA,eS,vd)X(avB,bW,ve)X(vp,bb,vf)X(fc,vg,e8)X(cO,tG,e8)X(vq,tH,e9)X(vr,dM,vh)X(avC,sT,e_)X(vs,sU,e_)X(avD,r5,e_)X(avE,d_,avn)X(vt,lk,jD)X(vu,ux,jD)X(avF,awX,vi)X(avG,iA,vj)X(avH,tB,vj)X(avI,eV,jE)X(vv,jE,vk)X(avJ,ur,vk)X(jI,ep,jF)X(vw,iV,jF)X(avK,ju,jF)X(avL,wX,jG)X(avM,uR,jG)X(avN,uS,jG)X(avO,ua,vl)X(vx,aI,fb)X(avP,dl,fb)X(vy,aB,dr)X(vz,jC,dr)X(avQ,rD,vm)X(ds,jl,vm)X(avR,ub,vn)X(avS,ar1,vp)X(cs,d,fc)X(vA,uK,fc)X(vB,uL,fc)X(vC,uM,fc)X(avT,dU,vr)\
X(avU,eE,vr)X(avV,mQ,avE)X(jJ,dr,vt)X(vD,jH,vt)X(vE,eY,vu)X(avW,iQ,vv)X(avX,cc,jI)X(vF,vs,jI)X(avY,un,avL)X(vG,jC,vy)X(vH,jB,ds)X(jK,AG,ds)X(vI,eu,ds)X(avZ,eZ,ds)X(av0,lO,cs)X(av1,gt,cs)X(fd,gu,cs)X(av2,wN,cs)X(jL,sZ,cs)X(jM,uJ,cs)X(fe,jv,cs)X(vJ,cO,vA)X(vK,cO,vB)X(vL,cO,vC)X(vM,jC,jJ)X(jN,ml,vD)X(vN,dl,vE)X(vO,es,vE)X(vQ,dp,avX)X(av3,vw,vF)X(av4,sN,vF)X(av5,rH,vH)X(av6,eu,jK)X(av7,us,jK)X(av8,ks,vI)X(av9,i5,vI)X(av_,eq,fd)X(vR,gH,fd)X(vS,gX,fd)X(vT,fY,fd)X(jO,az3,jL)X(jP,cO,jL)X(vU,asF,jM)X(vV,cO,jM)X(awa,bb,fe)X(awb,ar6,fe)X(jQ,cO,fe)X(vW,a9,vJ)X(awc,a9,vK)X(awd,a9,vL)X(awe,tt,jN)X(vX,aB,jN)X(jR,dI,vQ)X(jS,jH,av5)X(vY,e8,av_)X(awf,bW,vR)X(awg,bW,vS)X(vZ,bW,vT)X(awh,a9,jP)X(fg,ase,jP)X(v0,i_,vU)X(v1,a9,vV)X(jT,mk,jQ)X(awi,a9,jQ)\
X(awj,tY,vW)X(awk,kt,vX)X(v2,i6,vX)X(awl,gJ,jR)X(v3,dN,jR)X(jU,bO,jR)X(v5,aB,jS)X(awn,ds,jS)X(awo,cI,vY)X(v6,dE,fg)X(v7,uw,fg)X(awp,jO,fg)X(awq,vz,v0)X(v8,vG,v0)X(jV,arB,v1)X(awr,mW,awj)X(v9,jD,v2)X(aws,gI,jU)X(v_,dO,jU)X(awt,dH,jU)X(wa,e9,v5)X(jW,fb,v7)X(awu,vx,v7)X(wb,vZ,awp)X(awv,e9,v8)X(wc,dE,jV)X(aww,tX,jV)X(awx,z,awr)X(awy,jN,v9)X(awz,v3,v_)X(wd,us,jW)X(we,v6,jW)X(wf,a9,wb)X(wg,tX,wc)X(jX,j,awx)X(wh,tk,awz)X(wi,dr,we)X(wj,jO,we)X(wk,dD,wf)X(jY,r3,wg)X(jZ,mG,jX)X(j0,ee,jX)X(j1,g7,jX)X(wl,sO,wh)X(awB,cM,wi)X(wm,aB,wj)X(wn,gm,wk)X(wo,dW,wk)X(awC,av,jZ)X(wp,jT,jZ)X(awD,av,j0)X(wq,jT,j0)X(wr,azN,j1)X(ws,jT,j1)X(wt,ep,wl)X(awE,iV,wl)X(awF,e9,wm)X(awG,a9,wn)X(awH,a9,wo)X(wu,kl,awC)X(awI,xJ,wp)X(wv,ll,awD)X(awJ,av,wq)X(awK,yP,wr)\
X(ww,aA_,ws)X(awL,e_,wt)X(awM,jY,wu)X(wx,av,awI)X(awN,jY,wv)X(wy,yl,awJ)X(awO,jY,awK)X(awP,eL,ww)X(awQ,eL,wx)X(awR,eL,wy)X(awS,dm,awP)A(NQ,lO,aq)_I(Bw,AB,bu)G(BF,zs,jS)G(BN,aY,k0)A(BX,vg,bP)G(CC,rF,aq)G(CM,uu,bz)H(CX,zt,avz)A(C4,a4,dA)_I(Dc,au9,bQ)A(D0,gq,aq)_I(Ea,Az,ct)A(El,aw_,ayR)H(Ew,bo,fB)_I(EH,wQ,c2)G(Fx,f5,aq)G(FI,au3,bK)G(FT,aAB,ayP)_I(F4,bi,yo)A(Gf,asu,iz)_I(GK,ya,aq)_I(GU,avF,cc)G(G2,axa,uU)H(G_,bm,kE)A(Hi,wz,c4)G(HT,la,aq)A(H4,zk,bC)A(Id,aw7,avC)G(Im,bk,kO)_I(Iw,awo,c5)A(Jb,dV,aq)H(Jm,ml,bz)A(Jx,axy,jH)A(JI,bq,dC)_I(JT,j3,da)G(Ky,lc,aq)A(KJ,zo,bu)G(KT,az8,av6)G(K0,bx,xH)A(K8,ayK,ch)_I(Lg,sZ,aq)A(Lq,awn,bu)_I(Lz,wa,zs)A(LH,aY,ayy)_I(LQ,rz,bP)H(L0,rE,aq)G(L9,r_,bz)G(Mh,vo,zt)G(Mq,a4,xu)A(Mz,k7,bQ)A(NE,azc,aq)_I(NR,aAv,dt)_I(N2,uT,axY)\
H(Oc,eC,kY)_I(On,axm,r7)G(Pd,AK,aq)G(Pk,arr,cK)A(Bx,auN,axX)_I(By,ig,kS)A(Bz,axq,sh)_I(BB,azf,aq)_I(BC,aAz,cZ)A(BD,tR,axW)H(BE,iH,kW)A(BG,ax1,sl)G(BH,aAw,aq)A(BJ,ars,cL)_I(BK,uq,axV)G(BL,je,kU)_I(BM,aw0,sq)A(BP,zg,aq)G(BQ,At,jj)_I(BR,avv,aw6)H(BS,a4,aw8)_I(BT,kb,fi)H(BV,wp,aq)_I(BW,wx,vP)_I(BY,awQ,aw5)_I(BZ,aY,xJ)H(B0,arb,eX)_I(B2,vJ,aq)_I(B3,wb,bR)H(B4,ib,jW)A(B5,aX,dD)_I(B6,auh,fj)H(B8,s0,aq)_I(B9,tM,bM)H(B_,lj,vy)_I(Ca,aS,xv)G(Cb,auE,dq)_I(Cc,ard,aq)_I(Cd,sd,bC)_I(Ce,ax8,vs)_I(Cf,bs,kP)A(Cg,vY,c5)G(Ch,atd,aq)A(Ci,auc,cc)H(Cj,xM,jz)A(Cl,bt,kF)_I(Cm,atP,c4)_I(Co,rG,aq)H(Cp,sf,bK)H(Cq,zu,jI)G(Cr,a6,lr)_I(Cs,wR,iz)H(Ct,atc,aq)A(Cu,tc,ct)_I(Cv,xK,zd)A(Cw,bj,fC)A(Cx,atO,c2)A(Cz,uD,aq)_I(CB,avu,bM)_I(CD,azi,fb)_I(CE,by,axD)A(CF,uX,fi)G(CH,vA,aq)_I(CI,vZ,bR)\
_I(CJ,xj,wm)A(CK,bD,kk)H(CL,av2,eX)_I(CN,awh,aq)_I(CO,v6,bR)G(CP,ib,wd)G(CQ,aX,axI)_I(CR,k9,fj)H(CS,as9,aq)_I(CT,awB,bM)G(CU,lj,jJ)H(CV,aS,yD)H(CW,lN,dq)_I(CY,aAs,aq)_I(CZ,arj,cL)H(C0,au6,ay5)_I(C1,eB,kV)A(C2,axo,sq)G(C3,aro,aq)A(C5,asz,cZ)G(C6,auL,avo)A(C7,i8,kX)_I(C8,axr,sl)_I(C9,AH,aq)H(C_,ari,cK)G(Da,au5,ay4)G(Db,jg,kT)_I(Dd,ax2,sh)H(De,arl,aq)A(Df,asx,dt)A(Dg,uo,avV)A(Dh,iX,kZ)A(Di,ax3,r7)A(Dk,tN,aq)_I(Dm,uR,ii)G(Dn,avM,axx)G(Do,aS,ki)A(Dp,axu,da)H(Dr,jZ,aq)A(Ds,wu,sL)A(Dt,awM,ayJ)H(Du,aX,kl)_I(Dv,aAp,ch)A(Dw,gQ,aq)_I(Dx,rH,bR)A(Dy,wa,wI)A(Dz,aY,xF)G(DA,mf,eX)G(DB,d0,aq)_I(DC,avZ,bM)A(DD,vo,j8)_I(DE,a4,aq0)A(DF,xg,fi)_I(DG,Au,aq)_I(DH,atj,bC)_I(DI,asT,Ak)G(DJ,bo,ays)A(DK,rB,cP)H(DL,zl,aq)_I(DM,atS,cc)_I(DN,ul,xk)H(DO,bi,aya)G(DP,kw,cN)A(DQ,uc,aq)\
H(DR,avq,bK)H(DS,An,mc)_I(DT,bm,azz)A(DU,il,cx)H(DV,gw,aq)A(DW,AE,ct)H(DX,sT,kh)H(DY,bk,xz)G(DZ,kx,cr)A(D1,AC,aq)A(D2,vH,bM)H(D3,vD,zv)_I(D4,bq,ayp)H(D5,Aq,dq)G(D6,zn,aq)A(D7,AG,bR)H(D8,av7,eu)A(D9,bx,xI)_I(D_,ax4,fj)_I(Eb,uK,aq)A(Ec,atA,bR)_I(Ed,wI,v5)G(Ee,aY,fD)G(Ef,wN,eX)H(Eg,jn,aq)A(Eh,avc,bM)_I(Ei,j8,eZ)H(Ej,a4,axA)_I(Ek,avp,fi)A(Em,Av,aq)_I(En,arh,bC)_I(Eo,Ak,zb)H(Ep,bo,kQ)_I(Eq,avT,cP)G(Er,sF,aq)_I(Es,awt,cc)_I(Et,xk,zc)G(Eu,bi,dH)G(Ev,avj,cN)A(Ex,fI,aq)H(Ey,vi,bK)A(Ez,mc,y_)A(EA,bm,ls)A(EB,auR,cx)H(EC,uN,aq)_I(ED,atz,ct)A(EE,kh,za)G(EF,bk,fz)H(EG,vh,cr)A(EI,eD,aq)A(EJ,at5,bM)A(EK,zv,avy)H(EL,bq,xy)G(EM,auX,dq)G(EN,ay8,aq)A(EO,aAq,bR)A(EP,eu,jK)G(EQ,bx,fE)_I(ER,wC,fj)_I(ES,jP,aq)_I(ET,fg,bu)A(EU,lD,wd)G(EV,aX,rr)_I(EW,zh,ch)\
H(EX,s1,aq)H(EY,wi,bz)_I(EZ,kg,jJ)A(E0,aS,kM)A(E1,x7,da)A(E2,sa,aq)_I(E3,sN,ct)H(E4,kB,sU)A(E5,bs,xA)H(E6,lL,cr)H(E7,auT,aq)G(E_,avH,bK)H(Fa,lC,Ao)G(Fb,bt,azC)_I(Fc,k8,cx)A(Fd,ass,aq)A(Fe,av4,cc)_I(Ff,li,avK)A(Fg,a6,ayc)H(Fh,lM,cN)G(Fi,s7,aq)A(Fj,tB,bC)_I(Fk,lB,asU)_I(Fl,bj,yH)_I(Fm,x5,cP)A(Fn,auB,aq)H(Fo,uw,bz)_I(Fp,f_,avP)A(Fq,by,axB)A(Fr,ip,bQ)G(Fs,jL,aq)_I(Ft,jO,bu)A(Fu,lh,awF)G(Fv,bD,yN)_I(Fw,x_,bP)_I(Fy,vW,aq)_I(Fz,wf,bu)G(FA,lD,awu)A(FB,aX,axG)_I(FC,tG,ch)H(FD,asr,aq)G(FE,uQ,bz)A(FF,kg,dr)G(FG,aS,dB)A(FH,sJ,da)A(FJ,avl,aq)A(FK,auo,ct)G(FL,kB,av3)_I(FM,bs,fA)G(FN,avm,cr)H(FO,td,aq)G(FP,tC,bK)G(FQ,lC,iA)H(FR,bt,gg)_I(FS,auQ,cx)_I(FU,atF,aq)A(FV,vQ,cc)A(FW,li,vw)_I(FX,a6,dI)H(FY,avi,cN)H(FZ,atM,aq)A(F0,aub,bC)A(F1,lB,avG)A(F2,bj,kR)\
A(F3,avU,cP)_I(F5,i4,aq)H(F6,jc,bz)H(F7,f_,vx)G(F8,by,cT)_I(F_,js,bQ)H(Ga,av0,aq)A(Gb,vT,bu)_I(Gc,lh,wj)A(Gd,bD,fY)A(Ge,e8,bP)_I(Gh,gt,aq)G(Gi,rP,bG)G(Gj,sk,vq)_I(Gk,aY,AT)H(Gm,arc,aq)A(Gn,ux,bA)H(Go,jy,vN)H(Gp,a4,zy)_I(Gq,gr,aq)G(Gr,A9,cu)_I(Gs,AN,r4)A(Gt,bo,gE)H(Gu,f6,aq)A(Gv,avk,bB)H(Gw,gV,ik)G(Gx,bi,zC)A(Gy,yb,aq)G(Gz,avx,cF)H(GA,AO,iJ)A(GB,bm,ln)H(GC,yd,aq)H(GD,rT,bT)_I(GE,aAC,r5)_I(GF,bk,mw)_I(GG,gv,aq)_I(GH,v9,bA)H(GI,axz,i6)H(GJ,bq,lZ)H(GL,ld,aq)H(GM,rN,bG)G(GN,az7,i5)_I(GO,bx,AS)A(GP,uJ,aq)G(GQ,auY,bG)_I(GR,uh,sk)H(GS,aY,rO)G(GT,im,aq)A(GV,tj,bA)G(GW,vO,jy)_I(GX,a4,ss)_I(GY,azd,aq)G(GZ,asK,ff)_I(G0,i1,aAi)A(G1,eC,iw)H(G3,AL,aq)A(G4,asG,dd)A(G5,ja,aAh)G(G6,ig,ms)A(G7,azg,aq)G(G8,asI,en)A(G9,i2,aAg)A(Ha,iH,iu)H(Hb,aAx,aq)\
H(Hc,arI,df)_I(Hd,jb,aAf)_I(He,je,mu)_I(Hg,lH,aq)A(Hh,rC,uV)G(Hj,avw,AQ)A(Hk,a4,zG)G(Hm,wq,aq)H(Hn,wy,awm)G(Ho,awR,AP)G(Hp,aY,yl)A(Hq,vK,aq)G(Hr,awH,bS)H(Hs,gM,tW)H(Ht,aX,dW)G(Hv,atI,aq)G(Hw,auv,cE)H(Hx,kD,vG)G(Hy,aS,gf)A(HA,avB,aq)G(HB,se,bT)A(HC,asB,wt)G(HD,bs,A7)H(HF,sM,aq)H(HG,aue,cF)G(HH,aru,jE)H(HI,bt,lp)A(HJ,arf,aq)_I(HK,u_,bB)G(HL,arx,ep)_I(HM,a6,zB)G(HO,ata,aq)H(HP,tb,cu)A(HQ,rK,vv)H(HR,bj,gF)_I(HS,auU,aq)G(HU,avt,cE)_I(HV,tV,eN)G(HW,by,lm)H(HY,vB,aq)G(HZ,awg,bS)_I(H0,sj,v8)H(H1,bD,lW)A(H2,v1,aq)H(H3,jV,bS)G(H5,gM,i7)_I(H6,aX,mq)G(H7,as_,aq)H(H8,auF,cE)G(H9,kD,vM)A(H_,aS,zz)A(Ia,aAt,aq)G(Ib,arJ,df)H(Ic,auz,aAm)G(Ie,eB,mv)H(If,arp,aq)H(Ig,asJ,en)G(Ih,tz,aAl)H(Ii,i8,iv)A(Ij,AI,aq)_I(Ik,asH,dd)G(Il,auy,aAk)_I(In,jg,mt)G(Io,arm,aq)\
H(Ip,asL,ff)H(Iq,tx,aAj)H(Ir,iX,ix)_I(It,tO,aq)H(Iu,uS,rA)_I(Iv,avN,azj)_I(Ix,aS,lq)G(Iz,j0,aq)G(IA,wv,sW)H(IB,awN,azk)A(IC,aX,ll)_I(ID,mj,aq)H(IE,iL,bS)A(IF,uh,cJ)H(IG,aY,gW)H(IH,gN,aq)H(II,vu,cE)A(IJ,vO,es)G(IK,a4,azn)A(IL,Aw,aq)G(IM,at6,bT)G(IN,att,mp)G(IO,bo,arM)G(IP,zm,aq)G(IQ,tk,cF)G(IS,uI,it)H(IT,bi,azu)_I(IU,jm,aq)A(IV,uA,bB)A(IW,au7,gU)_I(IX,bm,Bf)G(IY,gx,aq)H(IZ,sr,cu)A(I0,avD,mo)H(I1,bk,AY)_I(I2,AD,aq)G(I3,v2,cE)H(I4,awy,lk)G(I5,bq,azo)H(I6,ay9,aq)G(I7,av9,bS)H(I8,atW,rt)H(I9,bx,aAD)A(I_,uL,aq)H(Ja,atD,bS)_I(Jc,cJ,vq)_I(Jd,aY,gB)G(Je,uf,aq)H(Jf,avb,cE)_I(Jg,es,vN)A(Jh,a4,gd)_I(Ji,Ax,aq)G(Jj,arO,bT)H(Jk,mp,s5)A(Jl,bo,mx)H(Jn,sG,aq)G(Jo,v_,cF)H(Jp,it,so)_I(Jq,bi,dO)_I(Jr,fJ,aq)_I(Js,vb,bB)G(Jt,gU,s4)H(Ju,bm,l0)G(Jv,uO,aq)\
G(Jw,atE,cu)G(Jy,mo,ath)_I(Jz,bk,gC)_I(JA,iT,aq)H(JB,at4,cE)H(JC,lk,i6)A(JD,bq,ge)H(JE,ay_,aq)H(JF,asD,bS)H(JG,rt,i5)_I(JH,bx,gA)A(JJ,vV,aq)H(JK,wc,bG)A(JL,gp,i7)_I(JM,aX,rR)G(JN,s2,aq)_I(JO,i_,bA)_I(JP,fv,vM)H(JQ,aS,mz)_I(JR,sb,aq)G(JS,sO,cu)G(JU,is,awL)A(JV,bs,AZ)G(JW,uy,aq)_I(JX,uY,bB)G(JY,rL,avI)G(JZ,bt,Bg)_I(J0,ast,aq)H(J1,wh,cF)A(J2,sn,ju)A(J3,a6,azs)H(J4,s8,aq)H(J5,tS,bT)A(J6,si,avW)_I(J7,bj,rW)_I(J8,tg,aq)_I(J9,avO,bA)_I(J_,jr,au8)H(Ka,by,aAM)H(Kb,jM,aq)H(Kc,vU,bG)A(Ke,sP,awv)_I(Kf,bD,rS)A(Kg,awc,aq)G(Kh,wo,bG)G(Ki,gp,jd)H(Kj,aX,mr)G(Kk,r6,aq)A(Kl,sI,bA)A(Km,fv,vz)_I(Kn,aS,dX)_I(Ko,ve,aq)H(Kp,aup,cu)H(Kq,is,awE)G(Kr,bs,gD)G(Ks,te,aq)A(Kt,tD,bB)H(Ku,rL,ur)A(Kv,bt,l1)A(Kw,atG,aq)H(Kx,v3,cF)_I(Kz,sn,iV)G(KA,a6,dN)G(KB,atN,aq)\
H(KC,aua,bT)_I(KD,si,avJ)H(KE,bj,my)A(KF,auA,aq)_I(KG,vl,bA)A(KH,jr,tE)_I(KI,by,gG)G(KK,av1,aq)H(KL,vS,bG)_I(KM,sP,awq)H(KN,bD,gX)A(KO,lP,aq)A(KP,Bl,bH)_I(KQ,wU,xd)_I(KR,aY,zR)G(KU,io,aq)H(KV,avR,bp)A(KW,kf,xc)H(KX,a4,go)A(KY,gs,aq)A(KZ,Bh,cw)G(K1,xU,fs)A(K2,bo,l2)G(K3,f7,aq)H(K4,avg,bF)_I(K5,xX,j5)G(K6,bi,lv)_I(K7,yc,aq)A(K9,ar8,ce)_I(K_,xV,ka)A(La,bm,zW)G(Lb,lb,aq)_I(Lc,zO,bV)G(Ld,xW,wG)_I(Le,bk,gj)A(Lf,lQ,aq)G(Lh,awe,bp)A(Li,axv,kt)H(Lj,bq,ly)G(Lk,le,aq)_I(Ll,Bn,bH)_I(Lm,az5,ks)_I(Ln,bx,zT)_I(Lo,jv,aq)_I(Lp,vd,bH)A(Lr,tI,wU)H(Ls,aY,su)H(Lt,tZ,aq)H(Lu,vn,bp)H(Lv,uj,kf)_I(Lw,a4,Ad)A(Lx,aze,aq)A(Ly,aqZ,fh)A(LA,at7,axU)A(LB,eC,Af)G(LC,AM,aq)H(LD,asc,du)_I(LE,jh,axT)G(LF,ig,l8)_I(LG,azh,aq)A(LI,aAA,er)_I(LJ,tA,axS)A(LK,iH,lz)G(LL,aAy,aq)\
_I(LM,art,dg)A(LN,ji,axR)_I(LO,je,l_)A(LR,lI,aq)H(LS,rD,wA)_I(LT,dn,avQ)A(LU,a4,yB)H(LW,ws,aq)A(LX,ww,awA)_I(LY,dm,awS)G(LZ,aY,Ab)_I(L1,vL,aq)A(L2,awG,bU)H(L3,gL,k4)H(L4,aX,gm)H(L5,atJ,aq)A(L6,auu,cG)H(L7,fP,xY)G(L8,aS,kG)_I(L_,are,aq)A(Ma,sc,bV)A(Mb,yZ,aw2)G(Mc,bs,gk)G(Md,ate,aq)_I(Me,aud,ce)H(Mf,yX,ko)H(Mg,bt,zZ)_I(Mi,arg,aq)G(Mj,avh,bF)H(Mk,y3,ax6)_I(Ml,a6,lw)H(Mm,atb,aq)_I(Mn,ta,cw)A(Mo,yW,kn)H(Mp,bj,l3)A(Mr,auV,aq)A(Ms,avs,cG)G(Mt,wV,x2)G(Mu,by,kH)G(Mv,vC,aq)A(Mw,awf,bU)G(Mx,ke,xZ)H(My,bD,lu)_I(MA,awi,aq)A(MB,aww,bU)_I(MC,gL,rx)_I(MD,aX,ar5)H(ME,atK,aq)A(MF,auG,cG)_I(MG,fP,tu)A(MH,aS,Bv)_I(MI,aAu,aq)A(MJ,ark,dg)G(MK,auO,ayV)G(ML,eB,ma)G(MM,arq,aq)_I(MN,asy,er)H(MO,tQ,ayU)H(MP,i8,lA)_I(MQ,AJ,aq)G(MS,asd,du)H(MT,up,ayT)_I(MU,jg,l9)H(MV,arn,aq)\
_I(MW,asw,fh)G(MX,tP,ayS)H(MY,iX,mb)A(M0,auw,aq)A(M1,un,rJ)H(M2,wX,avY)_I(M3,aS,kK)H(M5,j1,aq)_I(M6,wr,s9)G(M7,yP,awO)A(M8,aX,lx)A(M9,mk,aq)A(M_,avA,bU)_I(Na,tI,fk)H(Nb,aY,ar2)G(Nc,mh,aq)A(Nd,vc,cG)_I(Ne,tJ,fl)G(Nf,a4,yu)_I(Ng,mi,aq)_I(Nh,rY,bV)H(Ni,atl,uW)G(Nj,bo,zL)H(Nk,lR,aq)_I(Nl,sw,ce)H(Nm,uF,ft)H(Nn,bi,Bt)A(No,ud,aq)H(Np,avr,bF)_I(Nq,ave,va)_I(Nr,bm,azJ)H(Ns,zj,aq)A(Nt,asv,cw)_I(Nu,atU,fa)H(Nv,bk,aAX)A(Nw,sK,aq)_I(Nx,awk,cG)G(Ny,tt,yh)G(Nz,bq,aye)G(NA,aza,aq)_I(NB,av8,bU)G(NC,aq_,rs)H(ND,bx,azH)_I(NF,uM,aq)_I(NG,atC,bU)G(NH,fk,xd)_I(NI,aY,lt)H(NJ,ug,aq)_I(NK,ava,cG)G(NL,fl,xc)A(NM,a4,fW)A(NN,Ay,aq)A(NP,arY,bV)A(NS,yS,uW)A(NT,bo,gh)G(NU,sH,aq)A(NV,aws,ce)A(NW,yV,ft)_I(NX,bi,gI)A(NY,dG,aq)G(NZ,Bq,bF)H(N0,yT,va)H(N1,bm,dP)H(N3,uP,aq)\
A(N4,atB,cw)H(N5,yU,fa)_I(N6,bk,l4)A(N7,iU,aq)_I(N8,at3,cG)A(N9,yh,kt)A(N_,bq,fX)G(Oa,azb,aq)_I(Ob,ar4,bU)A(Od,rs,ks)_I(Oe,bx,gl)_I(Of,jQ,aq)A(Og,wg,bH)A(Oh,dS,r3)_I(Oi,aX,asP)H(Oj,s3,aq)G(Ok,tw,bp)G(Ol,fu,tu)H(Om,aS,gK)A(Oo,vp,aq)_I(Op,avS,cw)_I(Oq,j6,atV)A(Or,bs,Bk)H(Os,uB,aq)G(Ot,au_,bF)_I(Ou,xN,avf)G(Ov,bt,zX)A(Ow,sg,aq)A(Ox,atf,ce)H(Oz,fO,uG)A(OA,a6,Bu)G(OB,s_,aq)A(OC,at9,bV)H(OD,xL,atm)_I(OE,bj,zM)A(OF,auP,aq)G(OG,auS,bp)G(OH,fN,aur)H(OI,by,azU)G(OJ,fe,aq)A(OK,awb,bH)H(OL,xi,auq)_I(OM,bD,Bo)_I(OO,awd,aq)A(OP,wn,bH)_I(OQ,dS,k4)H(OR,aX,azI)H(OS,iK,aq)H(OT,as8,bp)A(OU,fu,xY)_I(OV,aS,dQ)A(OW,vf,aq)_I(OX,aun,cw)_I(OY,aAd,j6)G(OZ,bs,l5)H(O0,tf,aq)H(O1,auf,bF)_I(O2,aAc,xN)A(O3,bt,gn)_I(O4,atH,aq)_I(O5,awl,ce)G(O6,aAe,fO)G(O7,a6,gJ)H(O8,atL,aq)\
_I(O9,at_,bV)G(O_,aAb,xL)H(Pa,bj,gi)_I(Pb,th,aq)G(Pc,tU,bp)H(Pe,fN,x2)_I(Pf,by,dR)H(Pg,awa,aq)_I(Ph,vR,bH)G(Pi,xi,xZ)H(Pj,bD,gH)X(aeH,NQ,ar)X(aeI,Bw,as)E(af8,BF,xE)E(ahx,BN,aG)X(hY,BX,ac)E(aoD,CC,ar)X(aoM,CM,as)E(aoV,CX,ayj)E(ao4,C4,aE)X(h7,Dc,ac)X(aiX,D0,ar)E(ai6,Ea,as)X(aje,El,ayt)E(ajn,Ew,aM)E(hZ,EH,ac)E(ae2,Fx,ar)E(ae3,FI,as)X(ae4,FT,ayb)E(ae5,F4,aR)E(hd,Gf,ac)E(af9,GK,ar)E(agh,GU,as)X(agq,G2,azA)X(agz,G_,aE)X(hE,Hi,ac)X(aeK,HT,ar)E(aeL,H4,as)E(aeM,Id,axL)X(aeN,Im,aG)X(g_,Iw,ac)E(alN,Jb,ar)X(alW,Jm,as)E(al5,Jx,ayo)X(amd,JI,aR)E(h3,JT,ac)X(afi,Ky,ar)X(afj,KJ,as)E(afk,KT,xG)X(afl,K0,aM)E(hj,K8,ac)X(aeJ,Lg,ar)X(aeS,Lq,as)E(ae1,Lz,aq1)E(ae_,LH,aG)X(hh,LQ,ac)E(ap2,L0,ar)X(aqa,L9,as)E(aqj,Mh,Ag)E(aqs,Mq,aE)X(h_,Mz,ac)X(akm,NE,ar)E(akv,NR,aT)X(akE,N2,aul)\
X(akN,Oc,dj)E(h1,On,ac)E(afa,Pd,ar)E(afb,Pk,aT)X(afc,Bx,asn)X(afd,By,eP)E(hf,Bz,ac)E(ahy,BB,ar)E(ahH,BC,aT)X(ahQ,BD,as2)E(ahZ,BE,dk)X(hW,BG,ac)X(aeT,BH,ar)E(aeU,BJ,aT)E(aeV,BK,asX)E(aeW,BL,co)X(hb,BM,ac)E(anc,BP,ar)E(anm,BQ,as)X(anv,BR,axF)X(anE,BS,aE)E(h5,BT,ac)X(afr,BV,ar)E(afs,BW,as)X(aft,BY,axJ)X(afu,BZ,aG)E(hl,B0,ac)X(akl,B2,ar)X(alM,B3,as)E(anb,B4,yL)X(aoC,B5,aC)X(h9,B6,ac)E(apk,B8,ar)X(apt,B9,as)X(apC,B_,axK)X(apL,Ca,aF)X(h8,Cb,ac)X(ajE,Cc,ar)E(ajN,Cd,as)X(ajW,Ce,ayE)X(aj5,Cf,aQ)E(h0,Cg,ac)E(ae6,Ch,ar)E(ae7,Ci,as)E(ae8,Cj,azD)X(ae9,Cl,aO)E(he,Cm,ac)E(agQ,Co,ar)E(agZ,Cp,as)E(ag8,Cq,ayF)E(ahg,Cr,aF)X(hP,Cs,ac)X(aeO,Ct,ar)E(aeP,Cu,as)E(aeQ,Cv,ayv)E(aeR,Cw,aC)X(ha,Cx,ac)E(amu,Cz,ar)X(amD,CB,as)X(amM,CD,xw)E(amV,CE,aO)E(h4,CF,ac)X(afm,CH,ar)X(afn,CI,as)\
E(afo,CJ,ayC)E(afp,CK,aQ)E(hk,CL,ac)X(afq,CN,ar)X(afz,CO,as)E(afI,CP,Aj)X(afR,CQ,aC)X(ht,CR,ac)E(aqJ,CS,ar)X(aqS,CT,as)X(aqT,CU,ayl)X(aqU,CV,aF)X(ia,CW,ac)X(ak4,CY,ar)E(alc,CZ,aT)X(alm,C0,atr)E(alv,C1,cn)E(h2,C2,ac)E(afe,C3,ar)E(aff,C5,aT)E(afg,C6,au2)E(afh,C7,eW)E(hg,C8,ac)E(aif,C9,ar)E(aio,C_,aT)E(aix,Da,aq8)X(aiG,Db,eK)X(hX,Dd,ac)X(aeX,De,ar)E(aeY,Df,aT)E(aeZ,Dg,atZ)X(ae0,Dh,eJ)X(hc,Di,ac)E(anV,Dk,ar)E(an4,Dm,as)E(aoc,Dn,ayG)E(aol,Do,aF)E(h6,Dp,ac)X(afv,Dr,ar)E(afw,Ds,as)X(afx,Dt,ayO)E(afy,Du,aC)E(hm,Dv,ac)X(afA,Dw,ar)X(afB,Dx,as)E(afC,Dy,Ai)E(afD,Dz,aG)X(hn,DA,ac)E(agI,DB,ar)X(agJ,DC,as)X(agK,DD,yC)E(agL,DE,aE)X(hF,DF,ac)X(af_,DG,ar)E(aga,DH,as)E(agb,DI,ayu)E(agc,DJ,aM)E(hw,DK,ac)E(ahh,DL,ar)E(ahi,DM,as)X(ahj,DN,aAT)E(ahk,DO,aR)E(hN,DP,ac)E(afS,DQ,ar)\
E(afT,DR,as)X(afU,DS,azB)X(afV,DT,aE)X(hr,DU,ac)X(ag0,DV,ar)E(ag1,DW,as)X(ag2,DX,az0)X(ag3,DY,aG)X(hJ,DZ,ac)E(agr,D1,ar)X(ags,D2,as)X(agt,D3,ayn)X(agu,D4,aR)E(hA,D5,ac)X(ahz,D6,ar)X(ahA,D7,as)E(ahB,D8,az2)X(ahC,D9,aM)E(hS,D_,ac)X(afJ,Eb,ar)X(afK,Ec,as)E(afL,Ed,yJ)E(afM,Ee,aG)X(hp,Ef,ac)E(agR,Eg,ar)X(agS,Eh,as)X(agT,Ei,kL)E(agU,Ej,aE)X(hH,Ek,ac)X(agi,Em,ar)E(agj,En,as)X(agk,Eo,xC)E(agl,Ep,aM)E(hy,Eq,ac)E(ahp,Er,ar)E(ahq,Es,as)E(ahr,Et,zH)E(ahs,Eu,aR)E(hQ,Ev,ac)E(af0,Ex,ar)E(af1,Ey,as)E(af2,Ez,yp)X(af3,EA,aE)X(hu,EB,ac)X(ag9,EC,ar)E(ag_,ED,as)E(aha,EE,yG)X(ahb,EF,aG)X(hL,EG,ac)E(agA,EI,ar)X(agB,EJ,as)X(agC,EK,kN)X(agD,EL,aR)E(hC,EM,ac)X(ahI,EN,ar)X(ahJ,EO,as)E(ahK,EP,yK)X(ahL,EQ,aM)E(hU,ER,ac)X(afE,ES,ar)X(afF,ET,as)E(afG,EU,ayB)X(afH,EV,aC)X(ho,EW,ac)\
E(agM,EX,ar)X(agN,EY,as)E(agO,EZ,azY)X(agP,E0,aF)X(hG,E1,ac)X(agd,E2,ar)E(age,E3,as)E(agf,E4,az4)X(agg,E5,aQ)E(hx,E6,ac)E(ahl,E7,ar)E(ahm,E_,as)E(ahn,Fa,azE)X(aho,Fb,aO)E(hO,Fc,ac)E(afW,Fd,ar)E(afX,Fe,as)E(afY,Ff,aAU)E(afZ,Fg,aF)X(hs,Fh,ac)X(ag4,Fi,ar)E(ag5,Fj,as)X(ag6,Fk,ayL)E(ag7,Fl,aC)X(hK,Fm,ac)E(agv,Fn,ar)X(agw,Fo,as)E(agx,Fp,azZ)E(agy,Fq,aO)E(hB,Fr,ac)X(ahD,Fs,ar)X(ahE,Ft,as)E(ahF,Fu,ayD)E(ahG,Fv,aQ)E(hT,Fw,ac)X(afN,Fy,ar)X(afO,Fz,as)E(afP,FA,k1)X(afQ,FB,aC)X(hq,FC,ac)E(agV,FD,ar)X(agW,FE,as)E(agX,FF,aym)X(agY,FG,aF)X(hI,FH,ac)X(agm,FJ,ar)E(agn,FK,as)X(ago,FL,yO)X(agp,FM,aQ)E(hz,FN,ac)E(aht,FO,ar)E(ahu,FP,as)X(ahv,FQ,yr)X(ahw,FR,aO)E(hR,FS,ac)E(af4,FU,ar)E(af5,FV,as)X(af6,FW,zI)E(af7,FX,aF)X(hv,FY,ac)X(ahc,FZ,ar)E(ahd,F0,as)E(ahe,F1,xR)E(ahf,F2,aC)\
X(hM,F3,ac)E(agE,F5,ar)X(agF,F6,as)E(agG,F7,yE)E(agH,F8,aO)E(hD,F_,ac)X(ahM,Ga,ar)X(ahN,Gb,as)E(ahO,Gc,xO)E(ahP,Gd,aQ)E(hV,Ge,ac)X(ahR,Gh,ar)X(ahS,Gi,at)X(ahT,Gj,aAF)E(ahU,Gk,aG)E(aiY,Gm,ar)X(aiZ,Gn,at)X(ai0,Go,zx)E(ai1,Gp,aE)X(aip,Gq,ar)E(aiq,Gr,at)E(air,Gs,arN)E(ais,Gt,aM)E(ajw,Gu,ar)E(ajx,Gv,at)E(ajy,Gw,azv)E(ajz,Gx,aR)E(ah8,Gy,ar)E(ah9,Gz,at)E(ah_,GA,aAP)X(aia,GB,aE)X(ajf,GC,ar)E(ajg,GD,at)X(ajh,GE,aAI)X(aji,GF,aG)E(aiH,GG,ar)X(aiI,GH,at)X(aiJ,GI,azp)X(aiK,GJ,aR)X(ajO,GL,ar)X(ajP,GM,at)X(ajQ,GN,AR)X(ajR,GO,aM)X(ah0,GP,ar)X(ah1,GQ,at)X(ah2,GR,ary)E(ah3,GS,aG)E(ai7,GT,ar)X(ai8,GV,at)X(ai9,GW,asO)E(ai_,GX,aE)X(aiy,GY,ar)E(aiz,GZ,aP)E(aiA,G0,aum)X(aiB,G1,dj)E(ajF,G3,ar)E(ajG,G4,aP)E(ajH,G5,asp)X(ajI,G6,eP)E(aig,G7,ar)E(aih,G8,aP)E(aii,G9,as5)E(aij,Ha,dk)X(ajo,Hb,ar)\
E(ajp,Hc,aP)X(ajq,Hd,asZ)E(ajr,He,co)E(aiP,Hg,ar)E(aiQ,Hh,at)E(aiR,Hj,azx)X(aiS,Hk,aE)X(ajX,Hm,ar)E(ajY,Hn,at)E(ajZ,Ho,ax_)X(aj0,Hp,aG)X(ahV,Hq,ar)X(ahW,Hr,at)X(ahX,Hs,arC)X(ahY,Ht,aC)E(ai2,Hv,ar)X(ai3,Hw,at)E(ai4,Hx,aAK)X(ai5,Hy,aF)X(ait,HA,ar)E(aiu,HB,at)E(aiv,HC,A8)X(aiw,HD,aQ)E(ajA,HF,ar)E(ajB,HG,at)X(ajC,HH,aAR)X(ajD,HI,aO)E(aib,HJ,ar)E(aic,HK,at)X(aid,HL,azt)E(aie,HM,aF)X(ajj,HO,ar)E(ajk,HP,at)X(ajl,HQ,arQ)E(ajm,HR,aC)E(aiL,HS,ar)X(aiM,HU,at)E(aiN,HV,aAN)E(aiO,HW,aO)X(ajS,HY,ar)X(ajT,HZ,at)X(ajU,H0,arD)E(ajV,H1,aQ)X(ah4,H2,ar)X(ah5,H3,at)X(ah6,H5,asE)X(ah7,H6,aC)E(aja,H7,ar)X(ajb,H8,at)E(ajc,H9,arU)X(ajd,H_,aF)X(aiC,Ia,ar)E(aiD,Ib,aP)E(aiE,Ic,ats)E(aiF,Ie,cn)E(ajJ,If,ar)E(ajK,Ig,aP)X(ajL,Ih,au1)E(ajM,Ii,eW)E(aik,Ij,ar)E(ail,Ik,aP)X(aim,Il,arH)X(ain,In,eK)X(ajs,Io,ar)\
E(ajt,Ip,aP)X(aju,Iq,atX)X(ajv,Ir,eJ)E(aiT,It,ar)E(aiU,Iu,at)X(aiV,Iv,azw)E(aiW,Ix,aF)X(aj1,Iz,ar)E(aj2,IA,at)E(aj3,IB,azm)E(aj4,IC,aC)X(aj6,ID,ar)X(aj7,IE,at)X(aj8,IF,sp)E(aj9,IG,aG)E(ald,IH,ar)X(ale,II,at)E(alf,IJ,iy)E(alg,IK,aE)X(akF,IL,ar)E(akG,IM,at)E(akH,IN,arP)E(akI,IO,aM)E(alO,IP,ar)E(alP,IQ,at)X(alQ,IS,arW)E(alR,IT,aR)E(akn,IU,ar)E(ako,IV,at)X(akp,IW,aAQ)X(akq,IX,aE)X(alw,IY,ar)E(alx,IZ,at)X(aly,I0,asM)X(alz,I1,aG)E(akW,I2,ar)X(akX,I3,at)E(akY,I4,arS)X(akZ,I5,aR)X(al6,I6,ar)X(al7,I7,at)X(al8,I8,asC)X(al9,I9,aM)X(akd,I_,ar)X(ake,Ja,at)X(akf,Jc,atg)E(akg,Jd,aG)E(aln,Je,ar)X(alo,Jf,at)E(alp,Jg,Bb)E(alq,Jh,aE)X(akO,Ji,ar)E(akP,Jj,at)E(akQ,Jk,A_)E(akR,Jl,aM)E(alX,Jn,ar)E(alY,Jo,at)X(alZ,Jp,Be)E(al0,Jq,aR)E(akw,Jr,ar)E(akx,Js,at)X(aky,Jt,zD)X(akz,Ju,aE)X(alE,Jv,ar)\
E(alF,Jw,at)X(alG,Jy,rU)X(alH,Jz,aG)E(ak5,JA,ar)X(ak6,JB,at)E(ak7,JC,Bc)X(ak8,JD,aR)X(ame,JE,ar)X(amf,JF,at)X(amg,JG,rM)X(amh,JH,aM)X(aj_,JJ,ar)X(aka,JK,at)X(akb,JL,arA)X(akc,JM,aC)E(alh,JN,ar)X(ali,JO,at)X(alj,JP,aAL)X(alk,JQ,aF)X(akJ,JR,ar)E(akK,JS,at)E(akL,JU,asN)X(akM,JV,aQ)E(alS,JW,ar)E(alT,JX,at)E(alU,JY,aAS)X(alV,JZ,aO)E(akr,J0,ar)E(aks,J1,at)E(akt,J2,arV)E(aku,J3,aF)X(alA,J4,ar)E(alB,J5,at)X(alC,J6,arR)E(alD,J7,aC)E(ak0,J8,ar)X(ak1,J9,at)X(ak2,J_,aAO)E(ak3,Ka,aO)X(al_,Kb,ar)X(ama,Kc,at)X(amb,Ke,arE)E(amc,Kf,aQ)X(akh,Kg,ar)X(aki,Kh,at)X(akj,Ki,aAG)X(akk,Kj,aC)E(alr,Kk,ar)X(als,Kl,at)X(alt,Km,azq)X(alu,Kn,aF)X(akS,Ko,ar)E(akT,Kp,at)E(akU,Kq,rV)X(akV,Kr,aQ)E(al1,Ks,ar)E(al2,Kt,at)E(al3,Ku,zF)X(al4,Kv,aO)E(akA,Kw,ar)E(akB,Kx,at)E(akC,Kz,Bd)E(akD,KA,aF)X(alI,KB,ar)\
E(alJ,KC,at)X(alK,KD,Ba)E(alL,KE,aC)E(ak9,KF,ar)X(ak_,KG,at)X(ala,KH,zA)E(alb,KI,aO)X(ami,KK,ar)X(amj,KL,at)X(amk,KM,AU)E(aml,KN,aQ)X(amm,KO,ar)E(amn,KP,as)X(amo,KQ,l6)E(amp,KR,aG)E(anw,KU,ar)E(anx,KV,as)X(any,KW,ayd)E(anz,KX,aE)X(amW,KY,ar)X(amX,KZ,as)E(amY,K1,azF)E(amZ,K2,aM)E(an5,K3,ar)X(an6,K4,as)E(an7,K5,aA6)E(an8,K6,aR)E(amE,K7,ar)X(amF,K9,as)E(amG,K_,azL)X(amH,La,aE)X(anN,Lb,ar)X(anO,Lc,as)X(anP,Ld,aAY)X(anQ,Le,aG)E(ane,Lf,ar)E(anf,Lh,as)X(ang,Li,ayf)X(anh,Lj,aR)X(aom,Lk,ar)E(aon,Ll,as)X(aoo,Lm,zS)X(aop,Ln,aM)X(amv,Lo,ar)E(amw,Lp,as)X(amx,Lr,mA)E(amy,Ls,aG)E(anF,Lt,ar)E(anG,Lu,as)X(anH,Lv,azR)E(anI,Lw,aE)X(am4,Lx,ar)X(am5,Ly,aT)E(am6,LA,as4)X(am7,LB,dj)E(aod,LC,ar)X(aoe,LD,aT)E(aof,LE,aso)X(aog,LF,eP)E(amN,LG,ar)X(amO,LI,aT)E(amP,LJ,as3)E(amQ,LK,dk)X(anW,LL,ar)\
X(anX,LM,aT)X(anY,LN,asY)E(anZ,LO,co)E(ann,LR,ar)X(ano,LS,as)E(anp,LT,ayi)X(anq,LU,aE)X(aou,LW,ar)X(aov,LX,as)E(aow,LY,azP)X(aox,LZ,aG)X(amq,L1,ar)E(amr,L2,as)X(ams,L3,aA3)X(amt,L4,aC)E(anA,L5,ar)E(anB,L6,as)E(anC,L7,azT)X(anD,L8,aF)X(am0,L_,ar)X(am1,Ma,as)E(am2,Mb,aA0)X(am3,Mc,aQ)E(an9,Md,ar)X(an_,Me,as)X(aoa,Mf,azM)X(aob,Mg,aO)E(amI,Mi,ar)X(amJ,Mj,as)X(amK,Mk,aA8)E(amL,Ml,aF)X(anR,Mm,ar)X(anS,Mn,as)X(anT,Mo,azG)E(anU,Mp,aC)E(ani,Mr,ar)E(anj,Ms,as)E(ank,Mt,azV)E(anl,Mu,aO)X(aoq,Mv,ar)E(aor,Mw,as)X(aos,Mx,aA4)E(aot,My,aQ)X(amz,MA,ar)E(amA,MB,as)X(amB,MC,r1)X(amC,MD,aC)E(anJ,ME,ar)E(anK,MF,as)E(anL,MG,aqW)X(anM,MH,aF)X(am8,MI,ar)X(am9,MJ,aT)E(am_,MK,atq)E(ana,ML,cn)E(aoh,MM,ar)X(aoi,MN,aT)X(aoj,MO,au0)E(aok,MP,eW)E(amR,MQ,ar)X(amS,MS,aT)X(amT,MT,aq9)X(amU,MU,eK)X(an0,MV,ar)\
X(an1,MW,aT)X(an2,MX,atY)X(an3,MY,eJ)E(anr,M0,ar)X(ans,M1,as)X(ant,M2,ayH)E(anu,M3,aF)X(aoy,M5,ar)X(aoz,M6,as)E(aoA,M7,azO)E(aoB,M8,aC)X(aoE,M9,ar)E(aoF,M_,as)X(aoG,Na,rZ)E(aoH,Nb,aG)E(apM,Nc,ar)E(apN,Nd,as)E(apO,Ne,aBa)E(apP,Nf,aE)X(apc,Ng,ar)X(apd,Nh,as)E(ape,Ni,arZ)E(apf,Nj,aM)E(aqk,Nk,ar)X(aql,Nl,as)X(aqm,Nm,aA7)E(aqn,Nn,aR)E(aoW,No,ar)X(aoX,Np,as)X(aoY,Nq,ar7)X(aoZ,Nr,aE)X(ap3,Ns,ar)X(ap4,Nt,as)X(ap5,Nu,aAZ)X(ap6,Nv,aG)E(apu,Nw,ar)E(apv,Nx,as)E(apw,Ny,aBb)X(apx,Nz,aR)X(aqB,NA,ar)E(aqC,NB,as)X(aqD,NC,ar3)X(aqE,ND,aM)X(aoN,NF,ar)E(aoO,NG,as)X(aoP,NH,aA2)E(aoQ,NI,aG)E(apU,NJ,ar)E(apV,NK,as)E(apW,NL,azQ)E(apX,NM,aE)X(apl,NN,ar)X(apm,NP,as)E(apn,NS,Bi)E(apo,NT,aM)E(aqt,NU,ar)X(aqu,NV,as)X(aqv,NW,z_)E(aqw,NX,aR)E(ao5,NY,ar)X(ao6,NZ,as)X(ao7,N0,Bp)X(ao8,N1,aE)X(aqb,N3,ar)\
X(aqc,N4,as)X(aqd,N5,zP)X(aqe,N6,aG)E(apD,N7,ar)E(apE,N8,as)E(apF,N9,Ae)X(apG,N_,aR)X(aqK,Oa,ar)E(aqL,Ob,as)X(aqM,Od,Bm)X(aqN,Oe,aM)X(aoI,Of,ar)E(aoJ,Og,as)X(aoK,Oh,mB)X(aoL,Oi,aC)E(apQ,Oj,ar)E(apR,Ok,as)X(apS,Ol,asb)X(apT,Om,aF)X(apg,Oo,ar)X(aph,Op,as)E(api,Oq,aA1)X(apj,Or,aQ)E(aqo,Os,ar)X(aqp,Ot,as)E(aqq,Ou,ar9)X(aqr,Ov,aO)E(ao0,Ow,ar)X(ao1,Ox,as)E(ao2,Oz,aA9)E(ao3,OA,aF)X(ap7,OB,ar)X(ap8,OC,as)X(ap9,OD,ar0)E(ap_,OE,aC)E(apy,OF,ar)E(apz,OG,as)X(apA,OH,azW)E(apB,OI,aO)X(aqF,OJ,ar)E(aqG,OK,as)X(aqH,OL,aA5)E(aqI,OM,aQ)X(aoR,OO,ar)E(aoS,OP,as)X(aoT,OQ,l7)X(aoU,OR,aC)E(apY,OS,ar)E(apZ,OT,as)X(ap0,OU,ayg)X(ap1,OV,aF)X(app,OW,ar)X(apq,OX,as)E(apr,OY,zQ)X(aps,OZ,aQ)E(aqx,O0,ar)X(aqy,O1,as)E(aqz,O2,Bs)X(aqA,O3,aO)E(ao9,O4,ar)X(ao_,O5,as)E(apa,O6,Aa)E(apb,O7,aF)X(aqf,O8,ar)\
X(aqg,O9,as)X(aqh,O_,Bj)E(aqi,Pa,aC)E(apH,Pb,ar)E(apI,Pc,as)X(apJ,Pe,yw)E(apK,Pf,aO)X(aqO,Pg,ar)E(aqP,Ph,as)X(aqQ,Pi,zV)E(aqR,Pj,aQ)O(So,ahx,af8)O(Sp,So,aeH)O(Sq,Sp,aeI)O(Sr,Sq,hY)N(oc,Sr)Y(ob,0,0,oc)O(S7,anb,aoC)O(S8,S7,akl)O(S9,S8,alM)O(S_,S9,h9)N(od,S_)Y(ob,0,1,od)O(TO,ae_,ae1)O(TP,TO,aeJ)O(TQ,TP,aeS)O(TR,TQ,hh)N(oo,TR)Y(ob,0,2,oo)O(T0,afI,afR)O(T1,T0,afq)O(T2,T1,afz)O(T3,T2,ht)N(oA,T3)Y(ob,0,3,oA)O(T4,agz,agq)O(T5,T4,af9)O(T6,T5,agh)O(T7,T6,hE)N(oD,T7)Y(ob,0,4,oD)O(T8,ag8,ahg)O(T9,T8,agQ)O(T_,T9,agZ)O(Ua,T_,hP)N(oE,Ua)Y(ob,0,5,oE)O(Ub,ahZ,ahQ)O(Uc,Ub,ahy)O(Ud,Uc,ahH)O(Ue,Ud,hW)N(oF,Ue)Y(ob,0,6,oF)O(Uf,aix,aiG)O(Ug,Uf,aif)O(Uh,Ug,aio)O(Ui,Uh,hX)N(oG,Ui)Y(ob,0,7,oG)O(Uj,ajn,aje)O(Uk,Uj,aiX)O(Ul,Uk,ai6)O(Um,Ul,hZ)N(oH,Um)\
Y(ob,0,8,oH)O(Un,ajW,aj5)O(Uo,Un,ajE)O(Up,Uo,ajN)O(Uq,Up,h0)N(oI,Uq)Y(ob,0,9,oI)O(Ss,akN,akE)O(St,Ss,akm)O(Su,St,akv)O(Sv,Su,h1)N(oe,Sv)Y(ob,0,10,oe)O(Sw,alm,alv)O(Sx,Sw,ak4)O(Sy,Sx,alc)O(Sz,Sy,h2)N(of,Sz)Y(ob,0,11,of)O(SA,amd,al5)O(SB,SA,alN)O(SC,SB,alW)O(SD,SC,h3)N(og,SD)Y(ob,0,12,og)O(SE,amM,amV)O(SF,SE,amu)O(SG,SF,amD)O(SI,SG,h4)N(oh,SI)Y(ob,0,13,oh)O(SJ,anE,anv)O(SK,SJ,anc)O(SL,SK,anm)O(SM,SL,h5)N(oi,SM)Y(ob,0,14,oi)O(SN,aoc,aol)O(SO,SN,anV)O(SP,SO,an4)O(SQ,SP,h6)N(oj,SQ)Y(ob,0,15,oj)O(SR,ao4,aoV)O(SS,SR,aoD)O(ST,SS,aoM)O(SU,ST,h7)N(ok,SU)Y(ob,0,16,ok)O(SV,apC,apL)O(SW,SV,apk)O(SX,SW,apt)O(SY,SX,h8)N(ol,SY)Y(ob,0,17,ol)O(SZ,aqs,aqj)O(S0,SZ,ap2)O(S1,S0,aqa)O(S2,S1,h_)N(om,S2)Y(ob,0,18,om)O(S3,aqT,aqU)O(S4,S3,aqJ)O(S5,S4,aqS)\
O(S6,S5,ia)N(on,S6)Y(ob,0,19,on)O(Ta,aeN,aeM)O(Tb,Ta,aeK)O(Tc,Tb,aeL)O(Td,Tc,g_)N(op,Td)Y(ob,0,20,op)O(Te,aeQ,aeR)O(Tf,Te,aeO)O(Tg,Tf,aeP)O(Th,Tg,ha)N(oq,Th)Y(ob,0,21,oq)O(Ti,aeW,aeV)O(Tj,Ti,aeT)O(Tk,Tj,aeU)O(Tl,Tk,hb)N(os,Tl)Y(ob,0,22,os)O(Tm,aeZ,ae0)O(Tn,Tm,aeX)O(To,Tn,aeY)O(Tp,To,hc)N(ot,Tp)Y(ob,0,23,ot)O(Tq,ae5,ae4)O(Tr,Tq,ae2)O(Ts,Tr,ae3)O(Tt,Ts,hd)N(ou,Tt)Y(ob,0,24,ou)O(Tu,ae8,ae9)O(Tv,Tu,ae6)O(Tw,Tv,ae7)O(Tx,Tw,he)N(ov,Tx)Y(ob,0,25,ov)O(Ty,afd,afc)O(Tz,Ty,afa)O(TA,Tz,afb)O(TB,TA,hf)N(ow,TB)Y(ob,0,26,ow)O(TC,afg,afh)O(TD,TC,afe)O(TE,TD,aff)O(TF,TE,hg)N(ox,TF)Y(ob,0,27,ox)O(TG,afl,afk)O(TH,TG,afi)O(TI,TH,afj)O(TJ,TI,hj)N(oy,TJ)Y(ob,0,28,oy)O(TK,afo,afp)O(TL,TK,afm)O(TM,TL,afn)O(TN,TM,hk)N(oz,TN)Y(ob,0,29,oz)O(TS,afu,aft)\
O(TT,TS,afr)O(TU,TT,afs)O(TV,TU,hl)N(oB,TV)Y(ob,0,30,oB)O(TW,afx,afy)O(TX,TW,afv)O(TY,TX,afw)O(TZ,TY,hm)N(oC,TZ)Y(ob,0,31,oC)O(Ur,afD,afC)O(Us,Ur,afA)O(Ut,Us,afB)O(Uu,Ut,hn)N(oJ,Uu)Y(ob,1,0,oJ)O(U_,afG,afH)O(Va,U_,afE)O(Vb,Va,afF)O(Vc,Vb,ho)N(oK,Vc)Y(ob,1,1,oK)O(VR,afM,afL)O(VS,VR,afJ)O(VT,VS,afK)O(VU,VT,hp)N(oV,VU)Y(ob,1,2,oV)O(V3,afP,afQ)O(V4,V3,afN)O(V5,V4,afO)O(V6,V5,hq)N(o7,V6)Y(ob,1,3,o7)O(V7,afV,afU)O(V8,V7,afS)O(V9,V8,afT)O(V_,V9,hr)N(pa,V_)Y(ob,1,4,pa)O(Wa,afY,afZ)O(Wb,Wa,afW)O(Wc,Wb,afX)O(Wd,Wc,hs)N(pb,Wd)Y(ob,1,5,pb)O(We,af3,af2)O(Wf,We,af0)O(Wg,Wf,af1)O(Wh,Wg,hu)N(pc,Wh)Y(ob,1,6,pc)O(Wi,af6,af7)O(Wj,Wi,af4)O(Wk,Wj,af5)O(Wl,Wk,hv)N(pd,Wl)Y(ob,1,7,pd)O(Wm,agc,agb)O(Wn,Wm,af_)O(Wo,Wn,aga)O(Wp,Wo,hw)N(pe,Wp)\
Y(ob,1,8,pe)O(Wq,agf,agg)O(Wr,Wq,agd)O(Ws,Wr,age)O(Wt,Ws,hx)N(pf,Wt)Y(ob,1,9,pf)O(Uv,agl,agk)O(Uw,Uv,agi)O(Ux,Uw,agj)O(Uy,Ux,hy)N(oL,Uy)Y(ob,1,10,oL)O(Uz,ago,agp)O(UA,Uz,agm)O(UB,UA,agn)O(UC,UB,hz)N(oM,UC)Y(ob,1,11,oM)O(UD,agu,agt)O(UE,UD,agr)O(UF,UE,ags)O(UG,UF,hA)N(oN,UG)Y(ob,1,12,oN)O(UH,agx,agy)O(UI,UH,agv)O(UJ,UI,agw)O(UK,UJ,hB)N(oO,UK)Y(ob,1,13,oO)O(UL,agD,agC)O(UM,UL,agA)O(UN,UM,agB)O(UO,UN,hC)N(oP,UO)Y(ob,1,14,oP)O(UP,agG,agH)O(UQ,UP,agE)O(UR,UQ,agF)O(US,UR,hD)N(oQ,US)Y(ob,1,15,oQ)O(UT,agL,agK)O(UU,UT,agI)O(UW,UU,agJ)O(UX,UW,hF)N(oR,UX)Y(ob,1,16,oR)O(UY,agO,agP)O(UZ,UY,agM)O(U0,UZ,agN)O(U1,U0,hG)N(oS,U1)Y(ob,1,17,oS)O(U2,agU,agT)O(U3,U2,agR)O(U4,U3,agS)O(U5,U4,hH)N(oT,U5)Y(ob,1,18,oT)O(U6,agX,agY)O(U7,U6,agV)O(U8,U7,agW)\
O(U9,U8,hI)N(oU,U9)Y(ob,1,19,oU)O(Vd,ag3,ag2)O(Ve,Vd,ag0)O(Vf,Ve,ag1)O(Vg,Vf,hJ)N(oW,Vg)Y(ob,1,20,oW)O(Vh,ag6,ag7)O(Vi,Vh,ag4)O(Vj,Vi,ag5)O(Vk,Vj,hK)N(oX,Vk)Y(ob,1,21,oX)O(Vl,ahb,aha)O(Vm,Vl,ag9)O(Vn,Vm,ag_)O(Vo,Vn,hL)N(oY,Vo)Y(ob,1,22,oY)O(Vp,ahe,ahf)O(Vq,Vp,ahc)O(Vr,Vq,ahd)O(Vs,Vr,hM)N(oZ,Vs)Y(ob,1,23,oZ)O(Vt,ahk,ahj)O(Vu,Vt,ahh)O(Vv,Vu,ahi)O(Vw,Vv,hN)N(o0,Vw)Y(ob,1,24,o0)O(Vx,ahn,aho)O(Vy,Vx,ahl)O(Vz,Vy,ahm)O(VA,Vz,hO)N(o2,VA)Y(ob,1,25,o2)O(VB,ahs,ahr)O(VC,VB,ahp)O(VD,VC,ahq)O(VE,VD,hQ)N(o3,VE)Y(ob,1,26,o3)O(VF,ahv,ahw)O(VG,VF,aht)O(VH,VG,ahu)O(VI,VH,hR)N(o4,VI)Y(ob,1,27,o4)O(VJ,ahC,ahB)O(VK,VJ,ahz)O(VL,VK,ahA)O(VM,VL,hS)N(o5,VM)Y(ob,1,28,o5)O(VN,ahF,ahG)O(VO,VN,ahD)O(VP,VO,ahE)O(VQ,VP,hT)N(o6,VQ)Y(ob,1,29,o6)O(VV,ahL,ahK)\
O(VW,VV,ahI)O(VX,VW,ahJ)O(VY,VX,hU)N(o9,VY)Y(ob,1,30,o9)O(VZ,ahO,ahP)O(V0,VZ,ahM)O(V1,V0,ahN)O(V2,V1,hV)N(o_,V2)Y(ob,1,31,o_)O(Wu,ahU,ahT)O(Wv,Wu,ahR)O(Ww,Wv,ahS)O(Wx,Ww,hY)N(pg,Wx)Y(ob,2,0,pg)O(Xb,ahX,ahY)O(Xc,Xb,ahV)O(Xd,Xc,ahW)O(Xe,Xd,h9)N(ph,Xe)Y(ob,2,1,ph)O(XW,ah3,ah2)O(XX,XW,ah0)O(XY,XX,ah1)O(XZ,XY,hh)N(pt,XZ)Y(ob,2,2,pt)O(X8,ah6,ah7)O(X9,X8,ah4)O(X_,X9,ah5)O(Ya,X_,ht)N(pF,Ya)Y(ob,2,3,pF)O(Yb,aia,ah_)O(Yc,Yb,ah8)O(Yd,Yc,ah9)O(Ye,Yd,hE)N(pI,Ye)Y(ob,2,4,pI)O(Yf,aid,aie)O(Yg,Yf,aib)O(Yi,Yg,aic)O(Yj,Yi,hP)N(pJ,Yj)Y(ob,2,5,pJ)O(Yk,aij,aii)O(Ym,Yk,aig)O(Yn,Ym,aih)O(Yo,Yn,hW)N(pK,Yo)Y(ob,2,6,pK)O(Yp,aim,ain)O(Yq,Yp,aik)O(Yr,Yq,ail)O(Ys,Yr,hX)N(pL,Ys)Y(ob,2,7,pL)O(Yt,ais,air)O(Yu,Yt,aip)O(Yv,Yu,aiq)O(Yw,Yv,hZ)N(pM,Yw)\
Y(ob,2,8,pM)O(Yx,aiv,aiw)O(Yy,Yx,ait)O(Yz,Yy,aiu)O(YA,Yz,h0)N(pN,YA)Y(ob,2,9,pN)O(Wy,aiB,aiA)O(Wz,Wy,aiy)O(WA,Wz,aiz)O(WB,WA,h1)N(pj,WB)Y(ob,2,10,pj)O(WC,aiE,aiF)O(WD,WC,aiC)O(WE,WD,aiD)O(WF,WE,h2)N(pk,WF)Y(ob,2,11,pk)O(WG,aiK,aiJ)O(WH,WG,aiH)O(WI,WH,aiI)O(WJ,WI,h3)N(pl,WJ)Y(ob,2,12,pl)O(WK,aiN,aiO)O(WL,WK,aiL)O(WM,WL,aiM)O(WN,WM,h4)N(pm,WN)Y(ob,2,13,pm)O(WO,aiS,aiR)O(WP,WO,aiP)O(WQ,WP,aiQ)O(WR,WQ,h5)N(pn,WR)Y(ob,2,14,pn)O(WS,aiV,aiW)O(WT,WS,aiT)O(WU,WT,aiU)O(WV,WU,h6)N(po,WV)Y(ob,2,15,po)O(WW,ai1,ai0)O(WX,WW,aiY)O(WY,WX,aiZ)O(WZ,WY,h7)N(pp,WZ)Y(ob,2,16,pp)O(W0,ai4,ai5)O(W1,W0,ai2)O(W2,W1,ai3)O(W3,W2,h8)N(pq,W3)Y(ob,2,17,pq)O(W4,ai_,ai9)O(W5,W4,ai7)O(W6,W5,ai8)O(W7,W6,h_)N(pr,W7)Y(ob,2,18,pr)O(W8,ajc,ajd)O(W9,W8,aja)O(W_,W9,ajb)\
O(Xa,W_,ia)N(ps,Xa)Y(ob,2,19,ps)O(Xf,aji,ajh)O(Xg,Xf,ajf)O(Xi,Xg,ajg)O(Xj,Xi,g_)N(pu,Xj)Y(ob,2,20,pu)O(Xk,ajl,ajm)O(Xm,Xk,ajj)O(Xn,Xm,ajk)O(Xo,Xn,ha)N(pv,Xo)Y(ob,2,21,pv)O(Xp,ajr,ajq)O(Xq,Xp,ajo)O(Xr,Xq,ajp)O(Xs,Xr,hb)N(px,Xs)Y(ob,2,22,px)O(Xt,aju,ajv)O(Xu,Xt,ajs)O(Xw,Xu,ajt)O(Xx,Xw,hc)N(py,Xx)Y(ob,2,23,py)O(Xy,ajz,ajy)O(Xz,Xy,ajw)O(XA,Xz,ajx)O(XB,XA,hd)N(pz,XB)Y(ob,2,24,pz)O(XC,ajC,ajD)O(XD,XC,ajA)O(XE,XD,ajB)O(XF,XE,he)N(pA,XF)Y(ob,2,25,pA)O(XG,ajI,ajH)O(XH,XG,ajF)O(XI,XH,ajG)O(XJ,XI,hf)N(pB,XJ)Y(ob,2,26,pB)O(XK,ajL,ajM)O(XL,XK,ajJ)O(XM,XL,ajK)O(XN,XM,hg)N(pC,XN)Y(ob,2,27,pC)O(XO,ajR,ajQ)O(XP,XO,ajO)O(XQ,XP,ajP)O(XR,XQ,hj)N(pD,XR)Y(ob,2,28,pD)O(XS,ajU,ajV)O(XT,XS,ajS)O(XU,XT,ajT)O(XV,XU,hk)N(pE,XV)Y(ob,2,29,pE)O(X0,aj0,ajZ)\
O(X1,X0,ajX)O(X2,X1,ajY)O(X3,X2,hl)N(pG,X3)Y(ob,2,30,pG)O(X4,aj3,aj4)O(X5,X4,aj1)O(X6,X5,aj2)O(X7,X6,hm)N(pH,X7)Y(ob,2,31,pH)O(YB,aj9,aj8)O(YC,YB,aj6)O(YD,YC,aj7)O(YE,YD,hn)N(pO,YE)Y(ob,3,0,pO)O(Zi,akb,akc)O(Zj,Zi,aj_)O(Zk,Zj,aka)O(Zl,Zk,ho)N(pP,Zl)Y(ob,3,1,pP)O(Z0,akg,akf)O(Z1,Z0,akd)O(Z2,Z1,ake)O(Z3,Z2,hp)N(p4,Z3)Y(ob,3,2,p4)O(aab,akj,akk)O(aac,aab,akh)O(aad,aac,aki)O(aae,aad,hq)N(qf,aae)Y(ob,3,3,qf)O(aaf,akq,akp)O(aag,aaf,akn)O(aah,aag,ako)O(aai,aah,hr)N(qi,aai)Y(ob,3,4,qi)O(aaj,akt,aku)O(aak,aaj,akr)O(aal,aak,aks)O(aam,aal,hs)N(qj,aam)Y(ob,3,5,qj)O(aan,akz,aky)O(aao,aan,akw)O(aap,aao,akx)O(aaq,aap,hu)N(qk,aaq)Y(ob,3,6,qk)O(aar,akC,akD)O(aas,aar,akA)O(aat,aas,akB)O(aau,aat,hv)N(ql,aau)Y(ob,3,7,ql)O(aav,akI,akH)O(aaw,aav,akF)O(aax,aaw,akG)O(aay,aax,hw)N(qm,aay)\
Y(ob,3,8,qm)O(aaz,akL,akM)O(aaA,aaz,akJ)O(aaB,aaA,akK)O(aaC,aaB,hx)N(qn,aaC)Y(ob,3,9,qn)O(YF,akR,akQ)O(YG,YF,akO)O(YH,YG,akP)O(YI,YH,hy)N(pQ,YI)Y(ob,3,10,pQ)O(YJ,akU,akV)O(YK,YJ,akS)O(YL,YK,akT)O(YM,YL,hz)N(pR,YM)Y(ob,3,11,pR)O(YN,akZ,akY)O(YO,YN,akW)O(YP,YO,akX)O(YQ,YP,hA)N(pS,YQ)Y(ob,3,12,pS)O(YR,ak2,ak3)O(YS,YR,ak0)O(YT,YS,ak1)O(YU,YT,hB)N(pT,YU)Y(ob,3,13,pT)O(YV,ak8,ak7)O(YW,YV,ak5)O(YX,YW,ak6)O(YY,YX,hC)N(pU,YY)Y(ob,3,14,pU)O(YZ,ala,alb)O(Y0,YZ,ak9)O(Y1,Y0,ak_)O(Y2,Y1,hD)N(pV,Y2)Y(ob,3,15,pV)O(Y3,alg,alf)O(Y4,Y3,ald)O(Y5,Y4,ale)O(Y6,Y5,hF)N(pW,Y6)Y(ob,3,16,pW)O(Y7,alj,alk)O(Y8,Y7,alh)O(Y9,Y8,ali)O(Y_,Y9,hG)N(pX,Y_)Y(ob,3,17,pX)O(Za,alq,alp)O(Zb,Za,aln)O(Zc,Zb,alo)O(Zd,Zc,hH)N(pY,Zd)Y(ob,3,18,pY)O(Ze,alt,alu)O(Zf,Ze,alr)O(Zg,Zf,als)\
O(Zh,Zg,hI)N(pZ,Zh)Y(ob,3,19,pZ)O(Zm,alz,aly)O(Zn,Zm,alw)O(Zo,Zn,alx)O(Zp,Zo,hJ)N(p5,Zp)Y(ob,3,20,p5)O(Zq,alC,alD)O(Zr,Zq,alA)O(Zs,Zr,alB)O(Zt,Zs,hK)N(p6,Zt)Y(ob,3,21,p6)O(Zu,alH,alG)O(Zv,Zu,alE)O(Zw,Zv,alF)O(Zx,Zw,hL)N(p7,Zx)Y(ob,3,22,p7)O(Zy,alK,alL)O(Zz,Zy,alI)O(ZA,Zz,alJ)O(ZB,ZA,hM)N(p9,ZB)Y(ob,3,23,p9)O(ZC,alR,alQ)O(ZD,ZC,alO)O(ZE,ZD,alP)O(ZF,ZE,hN)N(p_,ZF)Y(ob,3,24,p_)O(ZG,alU,alV)O(ZH,ZG,alS)O(ZI,ZH,alT)O(ZJ,ZI,hO)N(qa,ZJ)Y(ob,3,25,qa)O(ZK,al0,alZ)O(ZL,ZK,alX)O(ZM,ZL,alY)O(ZN,ZM,hQ)N(qb,ZN)Y(ob,3,26,qb)O(ZO,al3,al4)O(ZP,ZO,al1)O(ZQ,ZP,al2)O(ZR,ZQ,hR)N(qc,ZR)Y(ob,3,27,qc)O(ZS,al9,al8)O(ZT,ZS,al6)O(ZU,ZT,al7)O(ZV,ZU,hS)N(qd,ZV)Y(ob,3,28,qd)O(ZW,amb,amc)O(ZX,ZW,al_)O(ZY,ZX,ama)O(ZZ,ZY,hT)N(qe,ZZ)Y(ob,3,29,qe)O(Z4,amh,amg)\
O(Z5,Z4,ame)O(Z6,Z5,amf)O(Z7,Z6,hU)N(qg,Z7)Y(ob,3,30,qg)O(Z8,amk,aml)O(Z9,Z8,ami)O(Z_,Z9,amj)O(aaa,Z_,hV)N(qh,aaa)Y(ob,3,31,qh)O(aaD,amp,amo)O(aaE,aaD,amm)O(aaF,aaE,amn)O(aaG,aaF,hY)N(qo,aaG)Y(ob,4,0,qo)O(abk,ams,amt)O(abl,abk,amq)O(abm,abl,amr)O(abn,abm,h9)N(qp,abn)Y(ob,4,1,qp)O(ab2,amy,amx)O(ab3,ab2,amv)O(ab4,ab3,amw)O(ab5,ab4,hh)N(qA,ab5)Y(ob,4,2,qA)O(acd,amB,amC)O(ace,acd,amz)O(acf,ace,amA)O(acg,acf,ht)N(qL,acg)Y(ob,4,3,qL)O(ach,amH,amG)O(aci,ach,amE)O(acj,aci,amF)O(ack,acj,hE)N(qO,ack)Y(ob,4,4,qO)O(acl,amK,amL)O(acm,acl,amI)O(acn,acm,amJ)O(aco,acn,hP)N(qP,aco)Y(ob,4,5,qP)O(acp,amQ,amP)O(acq,acp,amN)O(acr,acq,amO)O(acs,acr,hW)N(qQ,acs)Y(ob,4,6,qQ)O(act,amT,amU)O(acu,act,amR)O(acv,acu,amS)O(acw,acv,hX)N(qR,acw)Y(ob,4,7,qR)O(acx,amZ,amY)O(acy,acx,amW)O(acz,acy,amX)O(acA,acz,hZ)N(qS,acA)\
Y(ob,4,8,qS)O(acB,am2,am3)O(acC,acB,am0)O(acD,acC,am1)O(acE,acD,h0)N(qT,acE)Y(ob,4,9,qT)O(aaH,am7,am6)O(aaI,aaH,am4)O(aaJ,aaI,am5)O(aaK,aaJ,h1)N(qq,aaK)Y(ob,4,10,qq)O(aaL,am_,ana)O(aaM,aaL,am8)O(aaN,aaM,am9)O(aaO,aaN,h2)N(qr,aaO)Y(ob,4,11,qr)O(aaP,anh,ang)O(aaQ,aaP,ane)O(aaR,aaQ,anf)O(aaS,aaR,h3)N(qs,aaS)Y(ob,4,12,qs)O(aaT,ank,anl)O(aaU,aaT,ani)O(aaV,aaU,anj)O(aaW,aaV,h4)N(qt,aaW)Y(ob,4,13,qt)O(aaX,anq,anp)O(aaY,aaX,ann)O(aaZ,aaY,ano)O(aa0,aaZ,h5)N(qu,aa0)Y(ob,4,14,qu)O(aa1,ant,anu)O(aa2,aa1,anr)O(aa3,aa2,ans)O(aa4,aa3,h6)N(qv,aa4)Y(ob,4,15,qv)O(aa5,anz,any)O(aa6,aa5,anw)O(aa7,aa6,anx)O(aa8,aa7,h7)N(qw,aa8)Y(ob,4,16,qw)O(aa9,anC,anD)O(aa_,aa9,anA)O(aba,aa_,anB)O(abb,aba,h8)N(qx,abb)Y(ob,4,17,qx)O(abc,anI,anH)O(abd,abc,anF)O(abe,abd,anG)O(abf,abe,h_)N(qy,abf)Y(ob,4,18,qy)O(abg,anL,anM)O(abh,abg,anJ)O(abi,abh,anK)\
O(abj,abi,ia)N(qz,abj)Y(ob,4,19,qz)O(abo,anQ,anP)O(abp,abo,anN)O(abq,abp,anO)O(abr,abq,g_)N(qB,abr)Y(ob,4,20,qB)O(abs,anT,anU)O(abt,abs,anR)O(abu,abt,anS)O(abv,abu,ha)N(qC,abv)Y(ob,4,21,qC)O(abw,anZ,anY)O(abx,abw,anW)O(aby,abx,anX)O(abz,aby,hb)N(qD,abz)Y(ob,4,22,qD)O(abA,an2,an3)O(abB,abA,an0)O(abC,abB,an1)O(abD,abC,hc)N(qE,abD)Y(ob,4,23,qE)O(abE,an8,an7)O(abF,abE,an5)O(abG,abF,an6)O(abH,abG,hd)N(qF,abH)Y(ob,4,24,qF)O(abI,aoa,aob)O(abJ,abI,an9)O(abK,abJ,an_)O(abL,abK,he)N(qG,abL)Y(ob,4,25,qG)O(abM,aog,aof)O(abN,abM,aod)O(abO,abN,aoe)O(abP,abO,hf)N(qH,abP)Y(ob,4,26,qH)O(abQ,aoj,aok)O(abR,abQ,aoh)O(abS,abR,aoi)O(abT,abS,hg)N(qI,abT)Y(ob,4,27,qI)O(abU,aop,aoo)O(abV,abU,aom)O(abW,abV,aon)O(abX,abW,hj)N(qJ,abX)Y(ob,4,28,qJ)O(abY,aos,aot)O(abZ,abY,aoq)O(ab0,abZ,aor)O(ab1,ab0,hk)N(qK,ab1)Y(ob,4,29,qK)O(ab6,aox,aow)\
O(ab7,ab6,aou)O(ab8,ab7,aov)O(ab9,ab8,hl)N(qM,ab9)Y(ob,4,30,qM)O(ab_,aoA,aoB)O(aca,ab_,aoy)O(acb,aca,aoz)O(acc,acb,hm)N(qN,acc)Y(ob,4,31,qN)O(acF,aoH,aoG)O(acG,acF,aoE)O(acH,acG,aoF)O(acI,acH,hn)N(qU,acI)Y(ob,5,0,qU)O(adm,aoK,aoL)O(adn,adm,aoI)O(ado,adn,aoJ)O(adp,ado,ho)N(qV,adp)Y(ob,5,1,qV)O(ad4,aoQ,aoP)O(ad5,ad4,aoN)O(ad6,ad5,aoO)O(ad7,ad6,hp)N(q6,ad7)Y(ob,5,2,q6)O(aef,aoT,aoU)O(aeg,aef,aoR)O(aeh,aeg,aoS)O(aei,aeh,hq)N(ri,aei)Y(ob,5,3,ri)O(aej,aoZ,aoY)O(aek,aej,aoW)O(ael,aek,aoX)O(aem,ael,hr)N(rl,aem)Y(ob,5,4,rl)O(aen,ao2,ao3)O(aeo,aen,ao0)O(aep,aeo,ao1)O(aeq,aep,hs)N(rm,aeq)Y(ob,5,5,rm)O(aer,ao8,ao7)O(aes,aer,ao5)O(aet,aes,ao6)O(aeu,aet,hu)N(rn,aeu)Y(ob,5,6,rn)O(aev,apa,apb)O(aew,aev,ao9)O(aex,aew,ao_)O(aey,aex,hv)N(ro,aey)Y(ob,5,7,ro)O(aez,apf,ape)O(aeA,aez,apc)O(aeB,aeA,apd)O(aeC,aeB,hw)N(rp,aeC)\
Y(ob,5,8,rp)O(aeD,api,apj)O(aeE,aeD,apg)O(aeF,aeE,aph)O(aeG,aeF,hx)N(rq,aeG)Y(ob,5,9,rq)O(acJ,apo,apn)O(acK,acJ,apl)O(acL,acK,apm)O(acM,acL,hy)N(qW,acM)Y(ob,5,10,qW)O(acN,apr,aps)O(acO,acN,app)O(acP,acO,apq)O(acQ,acP,hz)N(qX,acQ)Y(ob,5,11,qX)O(acR,apx,apw)O(acS,acR,apu)O(acT,acS,apv)O(acU,acT,hA)N(qY,acU)Y(ob,5,12,qY)O(acV,apA,apB)O(acW,acV,apy)O(acX,acW,apz)O(acY,acX,hB)N(qZ,acY)Y(ob,5,13,qZ)O(acZ,apG,apF)O(ac0,acZ,apD)O(ac1,ac0,apE)O(ac2,ac1,hC)N(q0,ac2)Y(ob,5,14,q0)O(ac3,apJ,apK)O(ac4,ac3,apH)O(ac5,ac4,apI)O(ac6,ac5,hD)N(q1,ac6)Y(ob,5,15,q1)O(ac7,apP,apO)O(ac8,ac7,apM)O(ac9,ac8,apN)O(ac_,ac9,hF)N(q2,ac_)Y(ob,5,16,q2)O(ada,apS,apT)O(adb,ada,apQ)O(adc,adb,apR)O(add,adc,hG)N(q3,add)Y(ob,5,17,q3)O(ade,apX,apW)O(adf,ade,apU)O(adg,adf,apV)O(adh,adg,hH)N(q4,adh)Y(ob,5,18,q4)O(adi,ap0,ap1)O(adj,adi,apY)O(adk,adj,apZ)\
O(adl,adk,hI)N(q5,adl)Y(ob,5,19,q5)O(adq,ap6,ap5)O(adr,adq,ap3)O(ads,adr,ap4)O(adt,ads,hJ)N(q7,adt)Y(ob,5,20,q7)O(adu,ap9,ap_)O(adv,adu,ap7)O(adw,adv,ap8)O(adx,adw,hK)N(q8,adx)Y(ob,5,21,q8)O(ady,aqe,aqd)O(adz,ady,aqb)O(adA,adz,aqc)O(adB,adA,hL)N(q9,adB)Y(ob,5,22,q9)O(adC,aqh,aqi)O(adD,adC,aqf)O(adE,adD,aqg)O(adF,adE,hM)N(q_,adF)Y(ob,5,23,q_)O(adG,aqn,aqm)O(adH,adG,aqk)O(adI,adH,aql)O(adJ,adI,hN)N(ra,adJ)Y(ob,5,24,ra)O(adK,aqq,aqr)O(adL,adK,aqo)O(adM,adL,aqp)O(adN,adM,hO)N(rd,adN)Y(ob,5,25,rd)O(adO,aqw,aqv)O(adP,adO,aqt)O(adQ,adP,aqu)O(adR,adQ,hQ)N(re,adR)Y(ob,5,26,re)O(adS,aqz,aqA)O(adT,adS,aqx)O(adU,adT,aqy)O(adV,adU,hR)N(rf,adV)Y(ob,5,27,rf)O(adW,aqE,aqD)O(adX,adW,aqB)O(adY,adX,aqC)O(adZ,adY,hS)N(rg,adZ)Y(ob,5,28,rg)O(ad0,aqH,aqI)O(ad1,ad0,aqF)O(ad2,ad1,aqG)O(ad3,ad2,hT)N(rh,ad3)Y(ob,5,29,rh)O(ad8,aqN,aqM)\
O(ad9,ad8,aqK)O(ad_,ad9,aqL)O(aea,ad_,hU)N(rj,aea)Y(ob,5,30,rj)O(aeb,aqQ,aqR)O(aec,aeb,aqO)O(aed,aec,aqP)O(aee,aed,hV)N(rk,aee)Y(ob,5,31,rk)O(Pl,oc,od)O(Pm,oo,oA)O(Pt,oD,oE)O(Pu,oF,oG)O(Pv,oH,oI)O(Pw,oe,of)O(Px,og,oh)O(Py,oi,oj)O(Pz,ok,ol)O(PA,om,on)O(Pn,op,oq)O(Po,os,ot)O(Pp,ou,ov)O(Pq,ow,ox)O(Pr,oy,oz)O(Ps,oB,oC)O(PB,Pl,Pm)O(PC,Pt,Pu)O(PD,Pv,Pw)O(PE,Px,Py)O(PF,Pz,PA)O(PG,Pn,Po)O(PH,Pp,Pq)O(PI,Pr,Ps)O(PJ,PB,PC)O(PK,PD,PE)O(PL,PF,PG)O(PM,PH,PI)O(PN,PJ,PK)O(PO,PL,PM)O(PP,PN,PO)_M(oa,0,PP)O(PQ,oJ,oK)O(PR,oV,o7)O(PY,pa,pb)O(PZ,pc,pd)O(P0,pe,pf)O(P1,oL,oM)O(P2,oN,oO)O(P3,oP,oQ)O(P4,oR,oS)O(P5,oT,oU)O(PS,oW,oX)O(PT,oY,oZ)O(PU,o0,o2)O(PV,o3,o4)O(PW,o5,o6)O(PX,o9,o_)O(P6,PQ,PR)O(P7,PY,PZ)O(P8,P0,P1)O(P9,P2,P3)O(P_,P4,P5)\
O(Qa,PS,PT)O(Qb,PU,PV)O(Qc,PW,PX)O(Qd,P6,P7)O(Qe,P8,P9)O(Qf,P_,Qa)O(Qg,Qb,Qc)O(Qh,Qd,Qe)O(Qi,Qf,Qg)O(Qj,Qh,Qi)_M(oa,1,Qj)O(Qk,pg,ph)O(Ql,pt,pF)O(Qs,pI,pJ)O(Qt,pK,pL)O(Qu,pM,pN)O(Qv,pj,pk)O(Qw,pl,pm)O(Qx,pn,po)O(Qy,pp,pq)O(Qz,pr,ps)O(Qm,pu,pv)O(Qn,px,py)O(Qo,pz,pA)O(Qp,pB,pC)O(Qq,pD,pE)O(Qr,pG,pH)O(QA,Qk,Ql)O(QB,Qs,Qt)O(QC,Qu,Qv)O(QD,Qw,Qx)O(QE,Qy,Qz)O(QF,Qm,Qn)O(QG,Qo,Qp)O(QH,Qq,Qr)O(QI,QA,QB)O(QJ,QC,QD)O(QK,QE,QF)O(QL,QG,QH)O(QM,QI,QJ)O(QN,QK,QL)O(QO,QM,QN)_M(oa,2,QO)O(QP,pO,pP)O(QQ,p4,qf)O(QX,qi,qj)O(QY,qk,ql)O(QZ,qm,qn)O(Q0,pQ,pR)O(Q1,pS,pT)O(Q2,pU,pV)O(Q3,pW,pX)O(Q4,pY,pZ)O(QR,p5,p6)O(QS,p7,p9)O(QT,p_,qa)O(QU,qb,qc)O(QV,qd,qe)O(QW,qg,qh)O(Q5,QP,QQ)O(Q6,QX,QY)O(Q7,QZ,Q0)O(Q8,Q1,Q2)O(Q9,Q3,Q4)\
O(Q_,QR,QS)O(Ra,QT,QU)O(Rb,QV,QW)O(Rc,Q5,Q6)O(Rd,Q7,Q8)O(Re,Q9,Q_)O(Rf,Ra,Rb)O(Rg,Rc,Rd)O(Rh,Re,Rf)O(Ri,Rg,Rh)_M(oa,3,Ri)O(Rj,qo,qp)O(Rk,qA,qL)O(Rr,qO,qP)O(Rs,qQ,qR)O(Rt,qS,qT)O(Ru,qq,qr)O(Rv,qs,qt)O(Rw,qu,qv)O(Rx,qw,qx)O(Ry,qy,qz)O(Rl,qB,qC)O(Rm,qD,qE)O(Rn,qF,qG)O(Ro,qH,qI)O(Rp,qJ,qK)O(Rq,qM,qN)O(Rz,Rj,Rk)O(RA,Rr,Rs)O(RB,Rt,Ru)O(RC,Rv,Rw)O(RD,Rx,Ry)O(RE,Rl,Rm)O(RF,Rn,Ro)O(RG,Rp,Rq)O(RH,Rz,RA)O(RI,RB,RC)O(RJ,RD,RE)O(RK,RF,RG)O(RL,RH,RI)O(RM,RJ,RK)O(RN,RL,RM)_M(oa,4,RN)O(RO,qU,qV)O(RP,q6,ri)O(RW,rl,rm)O(RX,rn,ro)O(RY,rp,rq)O(RZ,qW,qX)O(R6,qY,qZ)O(R7,q0,q1)O(R8,q2,q3)O(R9,q4,q5)O(RQ,q7,q8)O(RR,q9,q_)O(RS,ra,rd)O(RT,re,rf)O(RU,rg,rh)O(RV,rj,rk)O(R_,RO,RP)O(Sa,RW,RX)O(Sb,RY,RZ)O(Sc,R6,R7)O(Sd,R8,R9)\
O(Se,RQ,RR)O(Sf,RS,RT)O(Sg,RU,RV)O(Sh,R_,Sa)O(Si,Sb,Sc)O(Sj,Sd,Se)O(Sk,Sf,Sg)O(Sl,Sh,Si)O(Sm,Sj,Sk)O(Sn,Sl,Sm)_M(oa,5,Sn)\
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
X(dt,j,ab)X(eZ,d,ag)X(aN,k,l)X(bk,ag,ai)X(aq,h,i)X(ar,h,ai)X(av,i,j)X(atr,n,o)X(auv,S,ac)X(avp,e,w)X(cV,d,e)X(aV,i,k)X(azW,h,ab)X(ba,ab,ac)X(le,j,z)X(bh,n,w)X(aBl,g,x)X(aBm,k,x)X(aBq,ac,ad)X(lp,j,aa)X(x2,e,ag)X(dB,ad,dt)X(tv,i,dt)X(jp,ad,eZ)X(aD,z,eZ)X(ay,ad,bk)X(aP,l,bk)X(aU,aN,bk)X(atZ,x,atr)X(cH,g,auv)X(aue,o,avp)X(bu,h,aBl)X(at,h,aBm)X(kc,h,aBq)X(cY,i,dB)X(aw,z,jp)X(aA,cV,jp)X(as,aN,ay)X(au,l,ay)X(bp,ag,atZ)X(azZ,ag,cH)X(k3,e,cH)X(xm,S,aue)X(aBh,ac,cY)X(az,d,aA)X(f_,k,bp)X(dT,ad,bp)X(ll,azW,azZ)X(ln,z,xm)X(xW,ai,xm)X(d8,aw,ll)X(yh,z,ll)X(dd,ai,ln)X(gE,eZ,d8)X(zz,e,gE)X(aDD,j,zz)G(bn,k,l)G(dp,l,n)G(hK,l,ay)G(dr,jp,aa)_I(hJ,l,bk)H(om,eZ,aa)A(eG,d,e)H(hN,aN,ay)\
A(Hm,aN,bk)X(aM,n,hK)X(aCo,j,dr)X(bm,n,hJ)X(nq,ab,om)X(aF,ab,dr)X(awh,e,dr)X(vB,n,bn)X(aE,dr,om)X(mb,l,dp)X(aB,l,aM)X(atf,i,aM)X(atl,ad,aM)X(fh,aM,bk)X(tN,aa,nq)X(bf,Hm,vB)X(bG,ad,aE)X(vC,dr,lp)X(kC,i,aB)X(ayW,ad,aB)X(bK,cV,aB)X(kG,j,aB)X(ax,ad,fh)X(azh,i,fh)X(azq,l,fh)X(kS,bm,ay)X(bL,bm,aP)X(dM,eG,cH)X(xn,ay,bf)X(bM,aE,bf)X(bN,bm,bf)X(aL,dt,vC)X(c5,awh,cY)X(aBi,ad,kC)X(aBj,bk,kC)X(aO,l,ax)X(xP,i,ax)X(xQ,j,ax)X(xR,i,kS)X(aBk,aP,kS)X(ga,cV,dM)X(lj,aw,dM)X(aBp,i,xn)X(aX,x,c5)X(dY,hN,c5)X(gf,z,c5)X(xY,vB,c5)X(lq,ag,c5)X(bi,w,c5)X(aBr,hJ,aBh)X(x9,i,aO)X(bO,j,aO)X(aBD,bk,xP)X(aBE,aP,xR)X(d5,mb,f_)X(aBF,aw,ga)X(yk,hJ,ln)X(yl,hK,ln)X(gs,hK,xW)X(a7,aa,aX)X(a9,d,aX)X(bj,i,aX)X(aY,ad,aX)X(lE,aE,aX)\
X(ed,aa,dY)X(aBN,d,dY)X(aBO,ad,dY)X(aBP,i,dY)X(df,ad,gf)X(yo,aa,gf)X(aBQ,i,gf)X(aBR,bM,xY)X(aBS,bG,lq)X(cl,bh,bi)X(bP,d,bi)X(cm,aa,bi)X(cn,i,bi)X(yp,bk,aBr)X(a_,j,x9)X(bx,j,d5)X(ct,dp,dd)X(em,dp,yk)X(en,bk,yk)X(eo,ay,yl)X(by,dp,yl)X(yT,l,gs)X(yU,d,gs)X(bb,i,a7)X(bc,d,a7)X(aR,aD,a7)X(bq,ad,a7)X(bd,i,a9)X(bz,ad,a9)X(aS,aD,a9)X(l3,aE,a9)X(aQ,aD,bj)X(l4,aE,bj)X(aCq,d,ed)X(yZ,ad,ed)X(aCs,i,ed)X(l5,aa,df)X(l6,i,df)X(aCu,i,yo)X(cu,ad,cl)X(gM,i,cl)X(y_,l,cl)X(l7,aa,cl)X(za,aE,cl)X(bS,bh,bP)X(be,au,a_)X(aCK,aX,a_)X(zg,ad,bx)X(aCL,h,bx)X(zA,eG,gE)X(g2,d,em)X(eu,d,en)X(cw,l,by)X(cx,d,by)X(zT,aw,by)X(bl,d,bb)X(aW,ad,bb)X(mO,aE,bb)X(aZ,ad,bc)X(aJ,aD,bc)X(g5,aE,bc)X(mP,bG,bq)X(a4,ad,bd)X(aK,aD,bd)\
X(mQ,aE,bd)X(aG,aa,aQ)X(aDf,i,yZ)X(ew,d,l5)X(g6,i,l5)X(ex,aa,cu)X(Ad,l,cu)X(aDj,bn,cu)X(Ae,i,cu)X(a6,bh,cu)X(Af,bn,gM)X(aDk,aE,gM)X(Ag,aE,l7)X(Ai,d,za)X(bA,aa,bS)X(g7,l,bS)X(Aj,bn,bS)X(Ak,ad,bS)X(g8,i,bS)X(Al,dd,bS)X(bU,i,be)X(cA,x,aCL)X(nm,cV,zA)X(AR,le,zA)X(aDT,bN,eu)X(Bl,aw,cw)X(Bm,d,cw)X(Bn,l6,cw)X(Bo,df,cw)X(Bp,aw,cx)X(bB,ad,bl)X(nA,aE,bl)X(bC,aa,aW)X(di,aw,g5)X(aT,d,aG)X(nB,i,ew)X(eD,aw,ew)X(aEh,cw,g6)X(Bw,l,ex)X(aEj,bn,ex)X(ht,i,ex)X(dj,d,a6)X(aEn,bM,Af)X(hu,bh,Ag)X(By,yp,Ai)X(bD,i,bA)X(hv,l,bA)X(Bz,bn,bA)X(hw,ad,bA)X(BB,aE,bA)X(bV,bh,bA)X(BD,dd,bA)X(aEo,aE,g7)X(nD,ct,g7)X(aEp,bM,Aj)X(aEq,aE,g8)X(BE,dd,g8)X(nJ,i,cA)X(hy,ad,cA)X(BV,z,AR)X(dv,d,di)X(jg,aa,di)X(jh,i,di)X(fb,aa,nB)\
X(s9,aw,nB)X(dw,cV,eD)X(s_,ax,eD)X(a5,bh,ht)X(ji,n,ht)X(br,bG,hu)X(cF,l,bD)X(cG,bn,bD)X(jj,ad,bD)X(fc,d,bD)X(te,aE,bD)X(bE,bh,bD)X(tf,dd,bD)X(asp,aE,hv)X(tg,ct,hv)X(asq,bM,Bz)X(bs,bh,hw)X(jk,dd,hw)X(th,yp,BB)X(jl,aE,bV)X(asw,aD,nD)X(asK,ad,nJ)X(tB,k,BV)X(dC,aa,dv)X(jz,i,dv)X(tL,i,fb)X(fk,aw,fb)X(jA,bG,s9)X(fl,aa,dw)X(bF,ad,a5)X(bt,aa,a5)X(dD,ad,cF)X(fm,aa,cF)X(aui,aE,cF)X(jF,ct,cF)X(fn,ad,cG)X(tR,aa,cG)X(tS,d,cG)X(auj,bM,cG)X(bX,bh,jj)X(cI,l,fc)X(auk,aE,fc)X(jG,bh,te)X(auz,aw,jk)X(aH,bG,dC)X(fs,i,dC)X(avo,bG,fk)X(ut,ax,fk)X(uw,i,jA)X(ux,kc,jA)X(jS,aE,bF)X(ft,bG,bt)X(uF,bu,bt)X(fu,aa,dD)X(jT,i,dD)X(uI,ct,dD)X(uJ,aE,fm)X(uK,ct,fm)X(avI,aD,jF)X(dK,aa,fn)X(avL,i,fn)X(avM,d,fn)X(avN,bM,tR)X(avO,bM,tS)\
X(jU,i,cI)X(uN,ad,cI)X(uO,aa,cI)X(avT,aE,cI)X(j7,d,fs)X(fz,d,uw)X(awt,lp,ux)X(j8,i,ft)X(j9,i,fu)X(vm,d,fu)X(vn,ct,jT)X(awJ,d,uJ)X(awN,i,dK)X(fB,bn,dK)X(awO,d,dK)X(vp,aE,jU)X(vN,aa,fz)X(vO,i,fz)X(vP,kc,fz)X(ki,ct,j9)X(bg,bh,fB)X(fE,n,fB)X(axw,aa,vp)X(axQ,i,vN)X(km,kc,vO)X(kn,d,vP)X(v6,i,ki)X(bJ,ad,bg)X(cT,hN,fE)X(wf,lp,km)X(aya,aE,km)X(wg,bG,kn)X(fH,aE,bJ)X(aC,dK,cT)X(aym,i,cT)X(ayn,ad,cT)X(ayo,d,cT)X(wn,aa,cT)X(ayB,aV,wf)X(ky,i,fH)X(kz,ay,aC)X(ws,aU,aC)X(ayM,bk,aC)X(bo,j,aC)X(fL,av,aC)X(wt,as,aC)X(wu,ed,aC)X(ayN,cG,aC)X(ayO,i,wn)X(kF,i,kz)X(bw,cV,kz)X(ay8,i,ws)X(fN,x2,bo)X(aI,ay,wt)X(aza,bM,wu)X(azu,aN,kF)X(azv,ad,kF)X(azy,i,fN)X(azN,eD,aI)X(kV,j,aI)X(xb,az,kV)_I(n2,n,bn)H(GV,av,xP)G(oT,tv,aF)\
G(LA,cu,aM)G(eY,aw,df)G(hG,j,ax)_I(oc,vC,dt)G(Db,ht,aM)G(hH,aw,g6)A(ol,av,xR)G(eO,cY,nq)G(oo,za,bm)A(eP,vN,aw)_I(FW,j,kS)A(eQ,dB,tN)G(hL,auk,bm)A(eR,vO,aw)H(eT,dB,nq)G(oy,aDk,bm)_I(eU,axQ,aw)_I(eV,cY,tN)G(oL,Ag,bm)_I(eW,fz,aw)G(JK,j,aO)_I(JU,ht,aB)H(KV,av,x9)_I(K6,cu,aB)_I(o0,tv,aL)_I(o3,ex,aB)G(bW,aw,l5)A(hW,dt,aCo)_I(Ne,Ae,aB)G(ds,aw,l6)H(Oi,av,azh)G(pp,cY,aF)H(ps,cl,aM)A(cE,aD,gf)G(PI,j,fh)A(py,dB,aL)H(n3,fc,aM)A(dk,aD,aCu)H(n4,dB,aF)H(n5,gM,aM)H(dl,aD,aBQ)_I(n6,cY,aL)H(n7,l7,aM)H(dm,aD,yo)H(n9,hw,aM)_I(cB,ew,aw)H(CY,fB,aM)_I(cC,fb,aw)H(n_,BB,bm)G(eH,aw,uw)H(od,aEq,bm)G(eI,aw,avo)H(oe,te,bm)_I(eJ,aw,jA)H(of,Ai,bm)_I(eK,aw,aBS)A(hI,fB,aB)A(og,hw,aB)A(Dz,Ak,aB)_I(dn,tL,aw)A(DG,jj,aB)_I(cD,nB,aw)G(oh,bA,aM)_I(eL,aD,eD)\
G(oi,g8,aM)_I(dq,aD,fk)G(oj,bD,aM)G(eM,aD,s9)G(ok,bS,aM)G(eN,aD,lq)A(Es,av,aBj)_I(Et,l7,aB)_I(on,j,azq)_I(Ez,gM,aB)_I(EF,fc,aB)_I(EL,cl,aB)G(op,Ae,aM)G(oq,ex,aM)A(os,bS,aB)A(F1,bD,aB)A(F7,g8,aB)A(Gd,bA,aB)H(hM,jj,aM)H(ot,Ak,aM)H(ou,av,kF)G(Hb,aBO,aC)G(eS,j,kz)G(Hh,aDf,aC)A(ov,av,aBp)G(ow,aBR,bf)_I(Hr,j,xn)G(ox,avO,bf)G(oz,aEn,bf)G(oA,aza,bf)_I(oB,j,wt)G(oC,avM,aI)A(oD,av,azu)G(HI,aDj,aI)G(HO,aEj,aI)G(HT,awO,aI)H(oE,av,azv)H(oF,dY,aC)G(oG,j,ayM)H(H3,aCs,aC)H(oH,aBP,aC)H(oI,ed,aC)H(hO,ayO,aC)H(Iu,cT,aC)H(oJ,asq,bf)H(oK,avN,bf)H(oM,auj,bf)H(oN,aEp,bf)H(oO,dK,aI)H(oP,avL,aI)H(IY,awN,aI)H(I3,fn,aI)G(oQ,aCq,aC)G(Jc,ayn,aC)G(oR,ayN,aC)G(Jm,aBN,aC)H(oS,av,ay8)G(JJ,wu,aI)G(hP,j,ws)G(JP,Af,aI)G(JV,tS,aI)G(J0,xY,aI)G(oU,ayo,aC)G(oV,yZ,aC)\
H(KW,Aj,aI)H(K1,cG,aI)H(K7,tR,aI)H(Lb,Bz,aI)H(oW,wn,aC)H(oX,aym,aC)H(oY,av,kC)H(oZ,Ad,aO)G(eX,j,aB)H(hQ,uN,aO)H(hR,av,aBE)A(o2,axw,bL)G(o4,j,aBk)A(hS,avT,bL)A(hT,awJ,bL)A(o5,vp,bL)_I(o6,j,aM)H(o7,uN,ax)A(o9,av,atf)H(hU,Ad,ax)H(o_,Bw,ax)H(pa,vm,ax)H(pb,av,aBi)G(pc,y_,aO)G(hV,j,ayW)G(pd,cI,aO)G(pe,uO,aO)G(pf,jU,aO)G(pg,jT,aO)G(hX,fu,aO)_I(ph,asp,bL)_I(hY,uJ,bL)_I(hZ,aui,bL)_I(h0,aEo,bL)G(pj,fu,ax)G(Nz,jT,ax)G(pk,j9,ax)G(pl,dD,ax)H(h1,hv,aO)H(h2,fm,aO)H(pm,cF,aO)H(pn,g7,aO)H(po,av,aBD)H(On,jU,ax)G(h3,j,atl)H(pq,uO,ax)H(pr,cI,ax)H(pt,y_,ax)H(pu,vm,aO)H(pv,Bw,aO)G(px,g7,ax)G(PA,cF,ax)G(h4,fm,ax)G(PK,hv,ax)G(h5,dD,aO)G(pz,j9,aO)X(dc,k,hV)X(d4,k,on)X(d6,k,eX)X(cg,k,PI)X(ch,k,o6)X(cj,k,o4)X(de,k,oG)X(ck,k,FW)\
X(ee,k,hG)X(ef,k,hP)X(eg,k,h3)X(co,k,oB)X(bQ,k,JK)X(cq,k,Hr)X(eh,k,eS)X(gC,bn,n2)X(aB8,n2,hN)X(aB_,hW,cC)X(yS,oT,eY)X(aCd,o0,bW)X(aCh,hW,ds)X(aCp,oc,cD)X(aCr,pp,cE)X(aCv,py,dk)X(aCC,n6,dm)X(aCJ,n4,dq)X(zm,dn,pk)X(zp,eM,pm)X(zu,n3,dk)X(zw,cB,pg)X(zy,cE,pc)X(zD,n7,dm)X(zJ,dm,pf)X(aCT,bW,eG)X(zN,ds,pa)X(zU,dq,h2)X(zW,cC,hX)X(zZ,eN,pn)X(Aa,cB,og)X(Ab,eY,hU)X(Ah,dl,pe)X(An,bW,o_)X(aDq,cC,hI)X(Av,eL,h1)X(Az,dk,pd)X(AG,hH,o7)X(AI,hH,hQ)X(AL,cD,pl)X(AO,eY,oZ)X(AQ,oC,I3)X(AU,Ne,hI)X(aDH,eQ,eJ)X(aDI,eV,eW)X(aDK,eV,eH)X(aDS,eT,eU)X(aDY,eT,eI)X(aD7,eQ,eR)X(aEd,oj,eM)X(aEf,eL,oQ)X(aEl,dl,oH)X(BC,oi,dq)X(BF,n5,dl)X(aEA,cE,oF)X(BL,ok,eN)X(BQ,ps,cE)X(aEJ,cB,oP)X(aER,eP,o2)X(aEV,o3,bW)X(aE1,eM,oR)X(aE8,cC,oO)X(sP,oh,eL)X(arE,eP,ow)\
X(arI,hL,eR)X(arN,eR,hS)X(arS,cD,h5)X(ar0,oo,eP)X(ar9,dn,pz)X(asb,eW,o5)X(ash,eR,ox)X(aso,eU,hT)X(asr,eJ,oM)X(asx,eO,eP)X(asI,od,eI)X(bY,oD,aV)X(bZ,KV,aV)X(cJ,ov,aV)X(dE,ou,aV)X(cK,oE,aV)X(cL,GV,aV)X(dF,pb,aV)X(dH,Es,aV)X(dI,oY,aV)X(fq,oS,aV)X(fr,po,aV)X(dJ,hR,aV)X(cM,ol,aV)X(b_,Oi,aV)X(ca,o9,aV)X(cN,py,ba)X(bH,hW,ba)X(cO,n6,ba)X(cP,pp,ba)X(cQ,n4,ba)X(bI,o0,ba)X(cb,oT,ba)X(cR,oc,ba)X(vi,eQ,ba)X(vl,eT,ba)X(vo,eV,ba)X(vq,eO,ba)X(fD,j,dc)X(vQ,j,d4)X(kh,j,d6)X(dL,j,cg)X(cS,j,ch)X(v0,j,cj)X(fF,j,de)X(fG,j,ee)X(v9,j,ef)X(wc,j,eg)X(cW,j,co)X(cX,j,bQ)X(ku,j,cq)X(fK,j,eh)X(k4,hH,cH)X(fU,cE,cH)X(fV,dl,cH)X(c1,av,bY)X(cd,av,bZ)X(fZ,av,cJ)X(f1,av,dE)X(dO,av,cK)X(f3,av,cL)X(dP,av,dF)X(xM,av,dH)X(f4,av,dI)\
X(xN,av,fq)X(xO,av,fr)X(ld,av,dJ)X(f5,av,cM)X(dQ,av,b_)X(c4,av,ca)X(f6,aF,bH)X(f7,aF,cP)X(f8,aF,cQ)X(ce,aF,cb)X(aBg,hM,fG)X(dR,cN,bK)X(dS,bH,bK)X(c_,cO,bK)X(cf,cP,bK)X(da,cQ,bK)X(f9,bI,bK)X(lf,b_,bp)X(lg,cL,bp)X(xS,dL,bp)X(lh,dH,bp)X(li,bQ,bp)X(xT,cg,bp)X(gb,eL,dM)X(lk,eM,dM)X(xU,cC,dM)X(dU,eY,k3)X(lm,dm,k3)X(gc,dk,k3)X(xV,aw,k4)X(aBn,aD,fU)X(aBo,aD,fV)X(gd,bp,cd)X(dV,bK,ce)X(db,cR,aL)X(ge,cN,aL)X(dW,bI,aL)X(dX,cO,aL)X(xX,bp,aBg)X(gg,d,dR)X(xZ,aL,dR)X(x0,ay,dR)X(aBs,au,dR)X(dZ,aF,dS)X(lr,l,dS)X(aBt,au,dS)X(x3,ay,dS)X(d0,d,c_)X(aBu,au,c_)X(x4,l,c_)X(aBv,ay,c_)X(aBw,aL,c_)X(d1,d,cf)X(x5,aF,cf)X(aBx,ay,cf)X(aBy,l,cf)X(aBz,au,cf)X(d2,d,da)X(x6,aF,da)X(aBA,ay,da)X(aBB,au,da)X(aBC,l,da)X(d3,aL,f9)X(ls,ay,f9)\
X(x7,l,f9)X(lt,gC,f_)X(lu,hG,f_)X(lv,on,f_)X(lw,ck,dT)X(x_,f5,dT)X(ya,cM,dT)X(lx,gC,dT)X(gh,ok,lf)X(gi,ps,lf)X(yb,av,lf)X(gj,LA,lg)X(ly,ot,lg)X(yc,av,lg)X(gk,oj,xS)X(gl,n3,xS)X(yd,Et,lh)X(lz,Gd,lh)X(ye,av,lh)X(gm,hI,li)X(gn,JU,li)X(go,DG,li)X(gp,n5,xT)X(gq,oi,xT)X(lA,dq,ga)X(lB,eN,ga)X(d7,cB,ga)X(yf,cC,lj)X(lC,dn,lj)X(yg,aCT,lj)X(aBG,aD,gb)X(aBH,cO,gb)X(aBI,aD,lk)X(lD,yS,ll)X(yi,aw,dU)X(aBJ,aD,lm)X(d9,gb,lm)X(aBK,aD,gc)X(gr,lk,gc)X(yj,cR,xV)X(d_,aB8,xW)X(gt,og,gd)X(ea,K6,gd)X(gu,Dz,gd)X(ym,o3,gd)X(eb,d,dV)X(yn,ay,dV)X(aBL,au,dV)X(aBM,l,dV)X(ec,bK,db)X(aBT,aL,gg)X(yq,ay,gg)X(aBU,au,gg)X(yr,au,xZ)X(ys,au,x0)X(gv,d,dZ)X(yt,l,dZ)X(yu,ay,dZ)X(yv,au,dZ)X(yw,d,lr)X(yx,au,d0)X(aBV,ay,d0)X(yy,l,d0)X(aBW,aL,d0)\
X(yz,aF,d1)X(aBX,au,d1)X(aBY,ay,d1)X(aBZ,l,d1)X(aB0,au,x5)X(yA,au,d2)X(aB1,l,d2)X(aB2,aF,d2)X(aB3,ay,d2)X(aB4,au,x6)X(gw,d,d3)X(yB,ay,d3)X(yC,l,d3)X(yD,au,d3)X(yE,d,ls)X(gx,o6,d5)X(yF,hV,d5)X(lF,eX,d5)X(yG,h3,d5)X(bR,j,lt)X(yH,eS,lt)X(yI,hP,lt)X(gy,CY,lu)X(lG,op,lu)X(yJ,Db,lu)X(yK,j,lv)X(lH,F1,lv)X(lI,EF,lv)X(lJ,od,lw)X(lK,oy,lw)X(lL,j,lw)X(lM,oL,x_)X(lN,n_,x_)X(lO,of,ya)X(lP,oo,ya)X(lQ,ku,lx)X(yL,cJ,lx)X(yM,fZ,lx)X(yN,bi,gi)X(gz,n7,yb)X(gA,oh,yb)X(gB,n9,yc)X(lR,oq,yc)X(lS,EL,ye)X(lT,os,ye)X(lU,aB,gm)X(ei,j,gm)X(gD,j,gn)X(yO,kG,go)X(aB5,aD,lA)X(ej,fV,lA)X(aB6,aD,lB)X(ek,fU,lB)X(aB7,aw,d7)X(yP,bI,d7)X(aB9,dW,d7)X(yQ,cD,aBF)X(lV,bH,yf)X(cr,dU,lC)X(yR,cb,lC)X(cs,d7,yg)X(lW,yS,d8)X(lX,aCh,d8)X(gF,aCv,d8)\
X(lY,aCC,d8)X(el,bZ,lD)X(gG,bY,lD)X(lZ,ca,lD)X(gH,aCr,yh)X(dg,aCd,yh)X(gI,d,d9)X(gJ,d,gr)X(aCa,le,yj)X(aCb,dn,gs)X(aCc,hM,gs)X(gK,aw,d_)X(yV,aN,d_)X(aCe,oW,d_)X(aCf,dn,d_)X(yW,d,d_)X(aCg,aB,gt)X(yX,av,gt)X(l0,av,ea)X(l1,aB,ym)X(l2,av,ym)X(gL,aF,eb)X(aCi,au,eb)X(aCj,ay,eb)X(aCk,l,eb)X(yY,aF,yn)X(ep,d,ec)X(aCl,au,ec)X(aCm,ay,ec)X(aCn,l,ec)X(y3,cb,df)X(aCt,cP,df)X(zb,gh,bP)X(zc,yd,cm)X(aCw,gp,cn)X(aCx,au,yq)X(aCy,d,yr)X(aCz,au,gv)X(aCA,ay,gv)X(aCB,l,gv)X(aCD,au,yw)X(l8,aL,yx)X(zd,au,yz)X(ze,aF,yA)X(aCE,l,gw)X(aCF,au,gw)X(aCG,ay,gw)X(aCH,aL,yD)X(aCI,au,yE)X(gN,o9,bx)X(l9,pb,bx)X(l_,po,bx)X(zh,hV,bx)X(zi,eX,bx)X(zj,h3,bx)X(ma,oY,bx)X(gO,pj,gx)X(gP,o7,gx)X(gQ,pl,gx)X(zk,pa,gx)X(gR,pe,yF)X(gS,h2,yF)X(zl,hX,lF)X(mc,pu,lF)\
X(md,PA,yG)X(me,pr,yG)X(mf,oB,bR)X(gT,oD,bR)X(gU,oE,bR)X(gV,ou,bR)X(zn,eS,bR)X(mg,oS,bR)X(zo,hP,bR)X(mh,oG,bR)X(gW,Iu,yH)X(mi,oU,yH)X(mj,K1,yI)X(mk,JV,yI)X(ml,j,yJ)X(zq,aM,yJ)X(mm,F7,yK)X(mn,Ez,yK)X(zr,dT,lL)X(zs,hL,lL)X(mo,oe,lL)X(zt,j,lQ)X(mp,ox,lQ)X(mq,oM,lQ)X(mr,ow,yL)X(ms,oN,yL)X(mt,oA,yM)X(mu,oJ,yM)X(zv,cm,gz)X(aCM,bi,lS)X(aCN,at,lS)X(aCO,bP,lT)X(mv,AU,lU)X(zx,AU,ei)X(mw,aB,gD)X(gX,d,ej)X(eq,d,ek)X(bT,k4,yQ)X(aCP,le,lV)X(aCQ,lq,yR)X(er,aD7,gE)X(es,aDI,gE)X(mx,f3,lW)X(my,f4,lW)X(mz,f1,lW)X(zB,co,lX)X(mA,bQ,lX)X(gY,ch,lX)X(gZ,de,gF)X(zC,cg,gF)X(zE,dc,gF)X(mB,aD,gF)X(zF,b_,lY)X(zG,cK,lY)X(mC,aD,lY)X(zH,az,el)X(zI,az,gG)X(mD,az,lZ)X(g0,dQ,gH)X(mE,dO,gH)X(zK,dP,gH)X(g1,at,gH)X(mF,cd,dg)X(mG,c1,dg)\
X(mH,c4,dg)X(et,aw,dg)X(mI,at,dg)X(aCR,aER,em)X(aCS,arN,em)X(aCU,asb,em)X(aCV,aso,em)X(aCW,oL,en)X(aCX,arI,en)X(aCY,ar0,en)X(aCZ,eU,en)X(zL,zu,eo)X(zM,zD,eo)X(aC0,zy,by)X(zO,zJ,by)X(zP,Ah,by)X(zQ,Az,by)X(zR,AI,by)X(zS,AO,by)X(mJ,Aa,yT)X(mK,aDq,yT)X(aC1,ot,aCb)X(aC2,cD,aCc)X(aC3,oq,yU)X(aC4,op,yU)X(mL,d,gK)X(aC5,aEf,gK)X(zV,aE1,gK)X(aC6,hO,gK)X(g3,aEJ,yV)X(mM,aE8,yV)X(aC7,cD,aCe)X(aC8,oX,aCf)X(aC9,bW,yW)X(aC_,oU,yW)X(mN,aB,l0)X(aDa,at,l1)X(zX,l,gL)X(aDb,au,gL)X(zY,ay,gL)X(aDc,au,yY)X(g4,aL,ep)X(z_,au,ep)X(aDd,ay,ep)X(aDe,l,ep)X(aDg,fV,l6)X(aDh,yi,y3)X(aDi,dU,y3)X(Ac,fU,aCt)X(aDl,d,l8)X(aDm,sP,l8)X(Am,eo,zd)X(Ao,eo,ze)X(Ap,gh,be)X(Aq,gi,be)X(Ar,gj,be)X(aDn,yN,be)X(aDo,gz,be)X(As,gA,be)X(mR,gB,be)X(aDp,zb,be)X(mS,hR,zg)X(mT,o4,zg)X(g9,Nz,gN)\
X(ey,hU,gN)X(g_,pk,gN)X(At,o_,gN)X(ha,pf,l9)X(mU,h1,l9)X(Au,aO,l9)X(mV,pt,l_)X(mW,px,l_)X(Aw,av,l_)X(hb,pd,zh)X(hc,pm,zh)X(mX,hQ,zi)X(Ax,h5,zi)X(Ay,h4,zj)X(mY,pq,zj)X(hd,pg,ma)X(mZ,pv,ma)X(AA,av,ma)X(AB,ax,gO)X(m_,j,gO)X(he,j,gP)X(AC,xQ,gQ)X(AD,j,zk)X(na,ax,zk)X(AE,cn,gR)X(aDr,aCK,gR)X(nb,bO,gS)X(ez,oC,mf)X(dh,oO,mf)X(hf,HT,mf)X(nc,oP,gT)X(eA,HI,gT)X(hg,IY,gT)X(AH,HO,gT)X(hh,oI,gU)X(hj,oQ,gU)X(AJ,Jm,gU)X(AK,oF,gU)X(hk,hO,gV)X(nd,oV,gV)X(aDs,Hb,gV)X(aDt,oX,gV)X(hl,Hh,zn)X(ne,oW,zn)X(nf,J0,mg)X(ng,KW,mg)X(AM,av,mg)X(nh,JP,zo)X(ni,K7,zo)X(AN,j,mh)X(hm,H3,mh)X(hn,oR,mh)X(aDu,at,mj)X(aDv,cn,mn)X(aDw,at,mo)X(nj,oK,zt)X(nk,oz,zt)X(aDx,be,zv)X(AP,cq,er)X(aDy,cj,er)X(aDz,ck,er)X(aDA,cM,es)X(aDB,cJ,es)X(aDC,dJ,es)\
X(nl,at,es)X(eB,asx,zz)X(nn,az,mx)X(AS,az,my)X(aDE,at,my)X(AT,az,mz)X(no,az,zB)X(np,az,mA)X(aDF,at,mA)X(AW,az,gY)X(aDG,at,gY)X(nr,az,gZ)X(ns,az,zC)X(nt,az,zE)X(nu,eg,mB)X(ho,d4,mB)X(hp,ef,mB)X(nv,az,zF)X(AX,az,zG)X(eC,fq,mC)X(hq,dH,mC)X(hr,fr,mC)X(AY,cr,zH)X(AZ,cr,zI)X(A7,cr,mD)X(A8,az,g0)X(A9,ek,g0)X(A_,az,mE)X(Ba,ek,mE)X(Bb,ek,zK)X(aDJ,gi,g1)X(nw,ek,g1)X(Bc,az,mF)X(Bd,cs,mF)X(Be,az,mG)X(Bf,cs,mG)X(Bg,az,mH)X(Bh,cs,mH)X(Bi,dI,et)X(Bj,dE,et)X(Bk,cL,et)X(hs,at,et)X(aDL,l2,mI)X(aDM,h0,g2)X(aDN,hY,g2)X(aDO,eH,g2)X(aDP,hZ,g2)X(aDQ,n_,eu)X(aDR,oe,eu)X(aDU,eW,aCW)X(aDV,oy,aCZ)X(aDW,zN,cw)X(aDX,An,cw)X(aDZ,zp,cx)X(Bq,zw,cx)X(aD0,zU,cx)X(Br,zW,cx)X(aD1,zZ,cx)X(aD2,Av,cx)X(aD3,ds,zT)X(aD4,pv,zT)X(aD5,bW,aC3)X(aD6,ds,aC4)X(nx,aEl,mL)\
X(aD8,aEA,mL)X(aD9,oI,mL)X(Bs,cB,aC6)X(aD_,oV,aC9)X(aEa,ds,aC_)X(aEb,at,mN)X(ny,ay,g4)X(nz,l,g4)X(aEc,au,g4)X(aEe,yP,ew)X(Bt,aBH,ew)X(Bu,yj,g6)X(aEg,cN,g6)X(Bv,cQ,aDg)X(aEi,eq,Ac)X(aEk,ea,a6)X(nC,gj,a6)X(aEm,l0,a6)X(Bx,mN,a6)X(aEr,BL,Al)X(aEs,BQ,Al)X(aEt,eo,aDm)X(aEu,BL,Am)X(aEv,BQ,Am)X(aEw,BC,Ao)X(aEx,BF,Ao)X(nE,gk,bU)X(aEy,gl,bU)X(nF,gp,bU)X(BG,gq,bU)X(BH,gy,bU)X(aEz,mx,Ar)X(aEB,at,mR)X(nG,o5,mS)X(nH,ph,mS)X(nI,av,mS)X(BJ,hZ,mT)X(BK,hS,mT)X(hx,j,mT)X(aEC,h2,cA)X(BM,av,g9)X(BN,ax,g9)X(nK,av,ey)X(aED,a6,ey)X(nL,av,At)X(nM,ax,At)X(BO,cm,ha)X(BP,a_,ha)X(nN,a_,mU)X(hz,pn,Au)X(hA,pc,Au)X(aEE,bi,mV)X(aEF,at,mV)X(aEG,bP,mW)X(aEH,at,mW)X(nO,PK,Aw)X(nP,On,Aw)X(BR,bO,hb)X(aEI,at,hb)X(BS,bO,hc)X(aEK,bO,mX)X(aEL,cn,mY)X(aEM,at,mY)X(aEN,a_,hd)\
X(hB,oZ,AA)X(nQ,pz,AA)X(BT,ax,he)X(aEO,at,he)X(aEP,bO,AE)X(aEQ,at,nb)X(nR,j,ez)X(aES,at,ez)X(nS,j,dh)X(BU,av,nc)X(nT,av,eA)X(aET,a6,eA)X(nU,av,AH)X(aEU,cm,hh)X(nV,av,AJ)X(nW,av,AK)X(nX,av,aDt)X(aEW,at,hl)X(aEX,bi,nf)X(aEY,bP,ng)X(nY,JJ,AM)X(nZ,Lb,AM)X(aEZ,cn,nh)X(aE0,at,nh)X(hC,oH,AN)X(hD,Jc,AN)X(aE2,mp,AP)X(aE3,lM,nl)X(aE4,mt,nl)X(hE,aDS,aDD)X(aE5,f5,eB)X(aE6,ld,eB)X(aE7,fZ,eB)X(n0,at,eB)X(eE,aDH,nm)X(eF,aDK,nm)X(n1,aCp,nm)X(hF,aCJ,AR)X(aE9,cr,nn)X(aE_,cr,AS)X(aFa,cr,AT)X(BW,hf,no)X(BX,zx,np)X(aFb,mv,aDF)X(aFc,na,aDG)X(i_,gr,nr)X(arA,hm,nr)X(e8,gr,ns)X(arB,at,ns)X(e9,gr,nt)X(sQ,gJ,nu)X(arC,me,nu)X(ja,gJ,ho)X(arD,lI,ho)X(sR,gJ,hp)X(arF,mk,hp)X(sS,d9,nv)X(e_,g0,nv)X(sT,d9,AX)X(sU,gI,eC)X(arG,bu,eC)X(sV,gI,hq)X(arH,bu,hq)X(sW,gI,hr)\
X(sX,aA,AY)X(sY,aA,AZ)X(sZ,aA,A7)X(arJ,Aq,A8)X(s0,aA,A9)X(s1,aA,Ba)X(jb,aA,Bb)X(arK,gh,nw)X(arL,aDa,Bc)X(s2,aA,Bd)X(arM,at,Be)X(s3,aA,Bf)X(arO,at,Bg)X(jc,aA,Bh)X(s4,cs,Bi)X(s5,cs,Bj)X(s6,cs,Bk)X(arP,nd,hs)X(arQ,mZ,hs)X(arR,lR,hs)X(fa,cs,hs)X(arT,eK,aDM)X(arU,eI,aDN)X(arV,ph,aDO)X(arW,eJ,aDP)X(arX,eH,aDQ)X(arY,eJ,aDR)X(du,gC,aDT)X(jd,Ab,Bl)X(je,AG,Bl)X(arZ,zm,Bm)X(ar1,AL,Bm)X(ar2,dq,Bn)X(ar3,dl,Bn)X(ar4,cE,Bo)X(s7,eN,Bo)X(ar5,arS,Bp)X(ar6,ar9,Bp)X(ar7,pu,aD3)X(ar8,bW,aD4)X(s8,dm,aD9)X(jf,el,aEb)X(ar_,d,ny)X(asa,d,nz)X(asc,yP,eD)X(asd,gI,Bt)X(ase,aw,Bu)X(ta,gc,aEg)X(asf,dk,aEh)X(asg,gX,Bv)X(tb,hg,dj)X(tc,gu,dj)X(td,g_,dj)X(asi,ly,dj)X(asj,be,nC)X(ask,nn,nC)X(asl,el,Bx)X(asm,lM,hu)X(asn,mt,hu)X(dz,eO,By)X(dA,eT,By)X(ass,hj,bV)X(ti,gA,bV)X(ast,lz,bV)\
X(asu,zD,BD)X(asv,sP,BD)X(asy,zy,nD)X(asz,zZ,nD)X(asA,BC,BE)X(asB,BF,BE)X(asC,at,nE)X(asD,cn,nF)X(asE,at,BG)X(asF,at,BH)X(asG,at,aEz)X(asH,hu,nG)X(asJ,nl,nG)X(jm,o2,nI)X(tj,h0,nI)X(tk,hT,hx)X(tl,hY,hx)X(tm,hU,nJ)X(asL,hZ,hy)X(tn,er,hy)X(asM,at,BN)X(asN,ax,nK)X(tp,a6,nK)X(asO,mI,nL)X(asP,a_,BO)X(tq,bV,nN)X(tr,bP,hz)X(ts,a_,hz)X(asQ,at,hz)X(tt,bi,hA)X(tu,a_,hA)X(asR,bV,nO)X(asS,cm,nP)X(asT,hr,nP)X(asU,nt,aEI)X(jn,a_,hB)X(asV,a6,hB)X(asW,dj,nQ)X(jo,AQ,nR)X(asX,a6,nT)X(asY,mI,nU)X(asZ,bP,nV)X(as0,nw,nV)X(as1,bi,nW)X(as2,g1,nW)X(as3,dj,nX)X(tw,cm,nY)X(as4,eC,nY)X(as5,bV,nZ)X(tx,cn,hC)X(as6,at,aE2)X(as7,ck,hE)X(as8,cq,hE)X(ty,cj,hE)X(as9,lP,n0)X(as_,mr,n0)X(ata,cj,eE)X(tz,ck,eE)X(tA,cq,eE)X(atb,dJ,eF)X(atc,cJ,eF)X(atd,cM,eF)X(jq,at,eF)X(fd,ad,n1)\
X(fe,aD,n1)X(ff,aDY,BV)X(fg,d4,hF)X(tC,eg,hF)X(jr,ef,hF)X(ate,h4,hF)X(tD,at,BW)X(tE,at,BX)X(js,aA,i_)X(atg,hn,i_)X(ath,at,arA)X(jt,aA,e8)X(ati,at,e8)X(atj,gl,arB)X(ju,aA,e9)X(atk,hc,e9)X(atm,at,sQ)X(atn,at,arC)X(ato,at,ja)X(atp,at,arD)X(tF,aDu,sR)X(atq,at,arF)X(tG,aA,sS)X(jv,hq,e_)X(jw,eC,e_)X(jx,hr,e_)X(tH,aA,sT)X(ats,nZ,sU)X(att,lz,sV)X(tI,zc,arH)X(atu,at,sW)X(atv,at,sX)X(atw,at,sY)X(atx,at,sZ)X(aty,at,arJ)X(atz,Ap,s0)X(jy,eq,jb)X(atA,nM,arO)X(atB,aA,s4)X(tJ,aA,s5)X(tK,aA,s6)X(atC,gB,fa)X(atD,hd,fa)X(atE,hk,fa)X(fi,aw,fa)X(fj,d,du)X(atF,oJ,du)X(atG,eK,du)X(atH,eI,du)X(atI,asr,du)X(atJ,h4,ar2)X(atK,pq,ar3)X(atL,pt,ar4)X(atM,px,s7)X(atN,cf,s7)X(tM,lV,fb)X(atO,s3,dw)X(atP,s2,dw)X(atQ,jc,dw)X(atR,aB9,dw)X(jB,yC,s_)X(atS,gJ,ta)X(atT,pr,asf)X(atU,gD,a5)\
X(atV,mw,a5)X(atW,gn,a5)X(jC,ez,a5)X(atX,BT,a5)X(atY,he,a5)X(at0,gP,a5)X(at1,hl,a5)X(tO,mX,a5)X(at2,zq,a5)X(at3,ml,a5)X(tP,bu,ask)X(tQ,bu,asl)X(at4,nd,br)X(at5,lR,br)X(at6,nU,br)X(at7,nL,br)X(at8,nM,br)X(at9,mZ,br)X(at_,l1,br)X(aua,l2,br)X(jD,d,dz)X(aub,bN,dz)X(auc,aP,dz)X(aud,eu,dz)X(jE,d,dA)X(auf,bN,dA)X(aug,aP,dA)X(auh,eu,dA)X(aul,mj,bE)X(aum,lH,bE)X(aun,md,bE)X(auo,hn,bE)X(tT,hc,bE)X(aup,nE,bE)X(auq,gk,bE)X(aur,zu,tf)X(aus,aEd,tf)X(aut,zJ,tg)X(auu,Av,tg)X(jH,nc,bs)X(jI,gt,bs)X(jJ,g9,bs)X(auw,hk,bs)X(aux,mR,bs)X(auy,gB,bs)X(tU,hd,bs)X(tV,cB,jk)X(tW,aEV,jk)X(fo,eQ,th)X(jK,eV,th)X(auA,nH,jl)X(auB,lN,jl)X(auC,mu,jl)X(auD,be,ti)X(auE,Ab,asw)X(auF,n0,jm)X(tX,mD,tm)X(auG,eE,asL)X(auH,hS,tn)X(auI,mb,tn)X(tY,jc,asM)X(auJ,ax,tp)X(auK,a_,tq)X(auL,a_,tr)\
X(auM,nw,ts)X(auN,jb,asQ)X(auO,a_,tt)X(auP,g1,tu)X(tZ,at,asT)X(auQ,a6,jn)X(t_,aDE,jn)X(ua,arG,tw)X(ub,at,as4)X(uc,hy,ty)X(auR,aDw,tz)X(auS,at,tA)X(auT,lN,jq)X(auU,mu,jq)X(auV,nH,jq)X(jL,cX,fd)X(jM,cS,fd)X(jN,cW,fd)X(fp,at,fd)X(ud,ee,fe)X(ue,d6,fe)X(jO,eh,fe)X(jP,cA,fe)X(auW,aB_,tB)X(auX,eK,tB)X(auY,ck,ff)X(auZ,cq,ff)X(uf,cj,ff)X(ug,gX,fg)X(au0,at,fg)X(dG,ja,fg)X(uh,gX,tC)X(ui,gX,jr)X(au1,ni,jr)X(au2,cA,ate)X(au3,at,atg)X(au4,asC,jt)X(uj,gk,ati)X(au5,at,ju)X(au6,at,atk)X(uk,md,atm)X(ul,lH,ato)X(au7,As,tG)X(um,eq,jv)X(un,aCN,jv)X(uo,eq,jw)X(au8,nf,jw)X(up,eq,jx)X(au9,aEF,jx)X(uq,at,ats)X(ur,at,att)X(us,nO,atu)X(au_,at,atz)X(ava,hA,jy)X(jQ,e_,jy)X(avb,aEB,tK)X(avc,BM,fi)X(avd,yX,fi)X(ave,BU,fi)X(jR,w,fi)X(avf,arE,fj)X(avg,eW,fj)X(avh,ash,fj)X(avi,oz,fj)\
X(avj,eH,atF)X(avk,oN,atG)X(avl,oK,atH)X(avm,dp,atN)X(avn,yR,tL)X(uu,lV,fk)X(uy,lZ,fl)X(avq,el,fl)X(avr,gG,fl)X(uA,ce,fl)X(uB,mk,bF)X(uC,lI,bF)X(avs,me,bF)X(uD,hm,bF)X(avt,hb,bF)X(avu,BR,bF)X(uE,gl,bF)X(avv,j,jC)X(avw,bO,tO)X(uG,hf,bt)X(avx,lG,bt)X(avy,mi,bt)X(avz,mc,bt)X(uH,mv,bt)X(avA,AD,bt)X(avB,na,bt)X(avC,bN,jD)X(avD,aP,jD)X(avE,eK,aud)X(avF,aP,jE)X(avG,bN,jE)X(avH,asI,auh)X(avJ,zp,jF)X(avK,Az,jF)X(uL,go,bX)X(uM,gQ,bX)X(avP,ne,bX)X(avQ,Ax,bX)X(avR,jo,bX)X(avS,xX,bX)X(avU,BJ,jG)X(avV,mo,jG)X(avW,mq,jG)X(avX,bO,tT)X(uP,av,jH)X(avY,aB,jI)X(uQ,av,jI)X(avZ,ax,jJ)X(uR,av,jJ)X(av0,a_,tU)X(av1,Aa,auz)X(uS,n9,tV)X(av2,hO,tV)X(av3,jB,tW)X(jV,d,fo)X(av4,aP,fo)X(av5,bN,fo)X(jW,d,jK)X(av6,aP,jK)X(fv,ey,tX)X(av7,hL,auI)X(jX,zS,t_)X(jY,ua,ub)X(av8,hT,uc)\
X(uT,hx,uc)X(av9,mq,auS)X(uU,aA,jL)X(jZ,bT,jL)X(uV,aA,jM)X(fw,bT,jM)X(uW,aA,jN)X(j0,bT,jN)X(av_,go,fp)X(awa,gQ,fp)X(j1,bT,fp)X(awb,jo,fp)X(j2,bT,ud)X(uX,bT,ue)X(j3,bT,jO)X(awc,ne,jO)X(awd,bT,jP)X(awe,h5,jP)X(awf,mb,jP)X(j4,x2,auW)X(fx,eO,auX)X(uY,hy,uf)X(awg,mn,ug)X(uZ,mm,au0)X(u_,e8,dG)X(j5,js,dG)X(j6,e9,dG)X(va,jt,dG)X(vb,ju,dG)X(awi,aEM,uh)X(vc,aE0,ui)X(vd,at,au1)X(awj,BS,au5)X(awk,at,au7)X(awl,at,um)X(awm,at,uo)X(ve,at,au8)X(awn,aEH,up)X(awo,x4,us)X(awp,at,ava)X(vf,az,jQ)X(awq,BP,jQ)X(awr,oA,avg)X(aws,eU,avi)X(vg,os,avm)X(fy,yt,ut)X(awu,er,ux)X(vh,tm,uy)X(awv,dU,uA)X(fA,ay,uA)X(aww,BK,jS)X(awx,zs,jS)X(awy,mp,jS)X(awz,hp,uB)X(awA,bu,uC)X(awB,bU,uE)X(awC,tk,ft)X(awD,lK,ft)X(awE,nk,ft)X(vj,BX,uF)X(vk,BW,uF)X(awF,kG,uH)X(awG,of,avE)X(awH,AI,uI)\
X(awI,AL,uI)X(awK,zU,uK)X(awL,Ah,uK)X(awM,AG,avI)X(awP,kG,uL)X(awQ,xQ,uM)X(awR,jR,uP)X(awS,jR,uQ)X(awT,jR,uR)X(awU,jB,uS)X(awV,gC,av2)X(awW,bN,jV)X(awX,aP,jV)X(vr,bN,jW)X(awY,aP,jW)X(awZ,eA,fv)X(aw0,ea,fv)X(fC,cr,fv)X(j_,aw,fv)X(aw1,jd,jX)X(ka,jf,jX)X(aw2,tI,jY)X(aw3,tZ,jY)X(aw4,lK,uT)X(aw5,nk,uT)X(aw6,at,uU)X(vs,az,jZ)X(vt,ji,jZ)X(aw7,AC,uV)X(aw8,az,fw)X(kb,gY,fw)X(vu,ji,fw)X(aw9,at,uW)X(vv,az,j0)X(vw,ji,j0)X(aw_,gn,j1)X(axa,gP,j1)X(axb,nR,j1)X(vx,az,j2)X(axc,at,j2)X(vy,az,uX)X(kd,az,j3)X(vz,aEW,j3)X(axd,at,awc)X(axe,hQ,awd)X(axf,hM,awf)X(ke,eS,j4)X(kf,hG,j4)X(vA,eX,j4)X(axg,ov,fx)X(axh,ol,fx)X(vD,hR,fx)X(axi,hY,uY)X(vE,hx,uY)X(vF,at,awg)X(vG,ej,u_)X(vH,aA,j5)X(axj,at,j5)X(vI,ej,j6)X(vJ,aEC,j6)X(axk,asE,va)X(axl,aEQ,vb)X(vK,lT,awl)X(vL,ng,awm)\
X(kg,d9,vf)X(vM,at,awq)X(axm,hE,awt)X(vR,ey,vh)X(axn,tP,fA)X(axo,bu,awz)X(axp,ho,awA)X(axq,jm,j8)X(axr,lP,j8)X(axs,mr,j8)X(vS,fy,vj)X(axt,fy,vk)X(axu,zw,vn)X(axv,An,vn)X(axx,d,vr)X(axy,hg,fC)X(axz,gu,fC)X(axA,g_,fC)X(kj,aw,fC)X(axB,hB,j_)X(axC,gj,j_)X(axD,yy,aw3)X(vT,yO,aw6)X(axE,at,vs)X(axF,gD,vt)X(axG,at,aw7)X(axH,aEO,vu)X(axI,aES,vw)X(axJ,kb,vx)X(vU,ml,axc)X(axK,kb,vy)X(vV,kb,kd)X(vW,aA,ke)X(axL,aA,kf)X(vX,asF,kf)X(vY,aA,vA)X(vZ,asK,vD)X(axM,nj,vE)X(axN,lJ,vE)X(v1,az,vG)X(v2,ej,vH)X(axO,az,vI)X(kk,gS,vJ)X(kl,vg,vK)X(v3,aA,kg)X(axP,h1,kg)X(v5,zO,vM)X(axR,eF,vP)X(axS,eA,vR)X(axT,ea,vR)X(axU,zm,ki)X(axV,AO,ki)X(ko,gm,bg)X(axW,dh,bg)X(axX,nS,bg)X(kq,gO,bg)X(v7,gy,bg)X(axY,gW,bg)X(v8,zl,bg)X(axZ,ly,kj)X(ax0,nQ,kj)X(ax1,nX,kj)X(kr,mw,axE)X(ax2,at,axF)\
X(cU,vV,vW)X(v_,cA,vY)X(ax3,h0,vZ)X(wa,nI,vZ)X(ax4,at,v1)X(wb,az,v2)X(ax5,hD,kk)X(ax6,gq,kk)X(ks,ej,kk)X(ax7,vL,kl)X(kt,i,kl)X(ax8,at,v3)X(wd,nJ,axP)X(ax9,zM,v5)X(we,s8,v5)X(ax_,eE,km)X(ayb,es,kn)X(ayc,eB,kn)X(wh,zN,v6)X(ayd,zW,v6)X(wi,gq,bJ)X(wj,hD,bJ)X(aye,nb,bJ)X(ayf,gS,bJ)X(ayg,ni,bJ)X(ayh,Ay,bJ)X(ayi,mm,bJ)X(wk,aB,ko)X(ayj,j,ko)X(wl,ax,kq)X(ayk,j,kq)X(ayl,bU,v7)X(wm,bO,v8)X(kv,AW,cU)X(fI,no,cU)X(fJ,np,cU)X(ayp,xU,cU)X(wo,d,cU)X(ayq,hX,v_)X(kw,lF,v_)X(ayr,ms,wa)X(ays,lO,wa)X(ayt,nF,ax4)X(ayu,hC,ks)X(ayv,gR,ks)X(ayw,gp,ks)X(ayx,vd,kt)X(ayy,uZ,kt)X(ayz,nN,ax8)X(kx,mU,wd)X(ayA,jY,we)X(ayC,ff,wf)X(wp,n1,aya)X(ayD,et,wg)X(ayE,dg,wg)X(ayF,aa,ayc)X(ayG,tE,wh)X(ayH,tl,fH)X(ayI,lJ,fH)X(ayJ,nj,fH)X(ayK,bU,wi)X(wq,ei,wk)X(wr,m_,wl)X(ayL,bg,wm)\
X(kA,AJ,aC)X(fM,aDs,aC)X(kB,AK,aC)X(wv,aA,kv)X(ww,fE,kv)X(ayP,aA,fI)X(ayQ,fE,fI)X(ayR,dh,fI)X(ayS,fE,fJ)X(wx,aA,fJ)X(ayT,ei,fJ)X(ayU,tM,wo)X(ayV,uu,wo)X(wy,gW,kw)X(ayX,gy,kw)X(kD,cU,kw)X(ayY,gA,kx)X(ayZ,hj,kx)X(kE,d9,kx)X(ay0,fx,ayB)X(ay1,aw,wp)X(ay2,vS,ayG)X(ay3,tj,ky)X(ay4,lO,ky)X(ay5,ms,ky)X(ay6,gu,wq)X(wz,tc,wq)X(ay7,g_,wr)X(wA,td,wr)X(wB,hD,bo)X(ay9,wj,bo)X(wC,hC,bo)X(ay_,tx,bo)X(kH,gW,bo)X(kI,hl,bo)X(wD,hm,bo)X(kJ,hn,bo)X(wE,uD,bo)X(wF,hh,fL)X(kK,hj,fL)X(kL,hk,fL)X(azb,bP,kA)X(azc,at,kA)X(kM,fL,fM)X(azd,a6,fM)X(aze,at,fM)X(azf,bi,kB)X(azg,A_,kB)X(azi,AB,wv)X(azj,pj,ww)X(wG,at,ayR)X(azk,at,wx)X(wH,at,ayT)X(azl,fK,wy)X(azm,mi,kD)X(azn,mc,kD)X(azo,lG,kD)X(azp,ha,kE)X(azr,gz,kE)X(azs,hh,kE)X(wI,atv,wz)X(azt,atx,wA)X(fO,cN,bw)X(fP,cP,bw)\
X(fQ,cQ,bw)X(kN,bH,bw)X(kO,bI,bw)X(kP,ce,bw)X(kQ,db,bw)X(kR,cO,bw)X(azw,dX,bw)X(azx,nx,fN)X(wJ,axj,wB)X(azz,at,wC)X(azA,bg,kH)X(azB,at,kH)X(azC,a5,kI)X(azD,at,kI)X(azE,gZ,wD)X(azF,bE,kJ)X(azG,js,kJ)X(azH,bu,wE)X(azI,cm,wF)X(azJ,bV,kK)X(azK,tH,kK)X(azL,bs,kL)X(azM,at,kL)X(wK,nS,aI)X(azO,jC,aI)X(kT,ez,aI)X(wL,nT,aI)X(wM,jH,aI)X(kU,AH,aI)X(wN,s1,azc)X(azP,a6,kM)X(azQ,j_,kM)X(wO,mz,aze)X(wP,at,azg)X(wQ,at,azi)X(wR,cA,azj)X(wS,lU,azk)X(azR,yu,wI)X(kW,d,fO)X(azS,aN,fO)X(wT,aL,fO)X(kX,d,fP)X(azT,aN,fP)X(azU,aF,fP)X(kY,d,fQ)X(azV,aN,fQ)X(wU,aF,fQ)X(fR,aN,kN)X(wV,aF,kN)X(kZ,aL,kO)X(wW,aN,kO)X(fS,d,kP)X(azX,aN,kP)X(fT,d,kQ)X(wX,aN,kQ)X(k0,d,kR)X(azY,aN,kR)X(wY,kt,wJ)X(k1,wb,azz)X(az0,ke,azB)X(wZ,kd,azD)X(w3,at,azE)X(w4,at,azG)X(w5,gZ,azH)\
X(w6,at,azK)X(w7,tJ,azM)X(az1,g3,azN)X(w9,bg,wK)X(k2,AQ,kT)X(az2,at,kT)X(w_,a6,wL)X(az3,bs,wM)X(az4,br,kU)X(xa,arM,kU)X(az5,uG,kV)X(az6,hf,kV)X(xc,kl,wN)X(xd,jX,wO)X(xe,m_,wR)X(cc,mK,wS)X(az7,aN,kW)X(az8,aL,kW)X(xf,fN,wT)X(az9,aN,kX)X(az_,aF,kX)X(aAa,aN,kY)X(aAb,aF,kY)X(xg,azx,wU)X(xh,d,fR)X(xi,aF,fR)X(aAc,d,wV)X(k5,aN,kZ)X(aAd,d,kZ)X(aAe,aF,fS)X(xj,aN,fS)X(k6,aN,fT)X(aAf,aL,fT)X(aAg,aL,wX)X(aAh,aL,k0)X(aAi,aN,k0)X(aAj,fN,wY)X(aAk,zP,k1)X(cZ,Bs,w7)X(xk,dh,w9)X(aAl,bX,k2)X(xl,aw9,k2)X(k7,vv,az2)X(aAm,bu,w_)X(aAn,tD,xb)X(aAo,azy,xc)X(aAp,fS,xd)X(aAq,ei,xe)X(aAr,dh,xe)X(k8,wQ,cc)X(aAs,mM,cc)X(aAt,Br,cc)X(aAu,vX,cc)X(fW,aF,cc)X(xo,azR,cc)X(xp,zV,xf)X(xq,w5,xf)X(k9,k1,xg)X(aAv,aF,xh)X(xr,d,k5)X(k_,aF,xj)X(la,aL,k6)X(aAw,nx,aAk)X(lb,tY,cZ)\
X(aAx,Bq,cZ)X(aAy,mJ,cZ)X(aAz,g3,cZ)X(aAA,yB,cZ)X(aAB,hg,xk)X(xs,tb,xk)X(aAC,cZ,xl)X(xt,gG,aAm)X(aAD,fA,aAp)X(xu,ut,k8)X(xv,yv,aAu)X(aAE,wH,fW)X(aAF,wG,fW)X(xw,azl,fW)X(aAG,fA,xo)X(dN,w4,xp)X(xx,w3,xq)X(aAH,vF,k9)X(aAI,vc,k9)X(lc,i,k9)X(aAJ,aL,xr)X(aAK,d,k_)X(fX,xb,la)X(aAL,s_,lb)X(xy,vT,aAA)X(xz,atw,xs)X(xA,k5,aAC)X(xB,tQ,xt)X(aAM,fW,xu)X(aAN,fy,xv)X(aAO,fy,xw)X(aAP,ul,dN)X(aAQ,tF,dN)X(fY,i,dN)X(xC,ad,dN)X(aAR,ys,dN)X(aAS,zL,xx)X(aAT,zQ,xx)X(aAU,wP,lc)X(aAV,un,lc)X(aAW,ve,lc)X(aAX,fX,xy)X(aAY,xi,xz)X(aAZ,fX,xA)X(aA0,jf,xB)X(xD,ka,xB)X(aA1,ur,fY)X(aA2,w6,fY)X(aA3,awo,fY)X(aA4,uq,fY)X(aA5,uj,xC)X(f2,eG,xC)X(aA6,uk,aAR)X(xE,cc,aAY)X(aA7,kr,f2)X(aA8,k7,f2)X(xF,vz,f2)X(xG,vU,f2)X(aA9,fA,xE)X(xH,fT,xF)X(aA_,fX,xF)X(xI,z_,xG)X(aBa,fX,xG)X(c2,wZ,xH)\
X(aBb,xI,c2)X(aBc,zR,c2)X(aBd,je,c2)X(xJ,kr,c2)X(xK,k7,c2)X(aBe,k6,c2)X(xL,xa,aBe)X(aBf,jB,xL)A(Os,nn,ar)_I(BY,axC,f3)_I(Cv,aCi,tP)G(CE,aY,gj)_I(CP,aDi,cb)G(Dr,j2,ar)G(DA,vU,ee)A(DK,z_,xI)A(DS,aW,ml)A(D0,ase,cR)A(E3,aE5,ar)_I(Ff,as9,f5)H(Fq,jD,aCY)G(FB,lE,lP)_I(FM,ayF,vq)G(Gz,aDz,ar)G(GK,av7,ck)G(GW,jV,aCX)A(G7,mO,zs)A(Hf,awu,vi)_I(HL,as7,ar)_I(HW,aw4,zr)G(H4,jE,aDV)G(Ic,l4,lK)A(In,axm,vl)G(IV,aDA,ar)A(I6,aE3,cM)H(Jf,jW,aDU)H(Jp,mP,lM)_I(JA,ayb,vo)A(J5,vt,ar)G(Kd,ax2,bQ)G(Ko,xJ,ny)G(Kz,aW,gD)A(KK,aCa,db)H(Lg,avq,ar)A(Lp,axT,cd)G(LB,ka,zY)A(LM,aY,l0)H(LX,awv,ce)_I(Mp,mF,ar)_I(Mx,aDL,cd)_I(MF,aCG,av3)_I(MO,bq,l2)_I(MX,ayE,bI)H(Nv,np,ar)G(NF,tE,bQ)H(NP,aCA,vj)H(NY,bC,zx)A(N8,ayU,bH)_I(OS,g0,ar)_I(O3,aDJ,dQ)H(Pd,zd,aEv)A(Po,aX,gi)A(Py,Ac,cP)H(Ci,ns,ar)\
G(Cr,atj,cg)_I(Cs,aCy,zL)G(Ct,bb,gl)_I(Cu,ta,cN)A(Cw,vG,ar)_I(Cx,ayw,dL)_I(Cy,ze,aEx)A(Cz,bj,gp)_I(CB,Bv,cQ)H(CC,nv,ar)A(CD,azr,b_)A(CF,l8,zM)_I(CG,a7,gz)A(CH,asd,cO)A(CI,vs,ar)G(CJ,kr,bQ)A(CK,aA7,ny)H(CL,aW,mw)A(CM,k4,db)H(CN,el,ar)_I(CO,jf,cd)A(CQ,tQ,zY)_I(CR,aY,mN)G(CS,dU,ce)_I(CT,s6,ar)_I(CU,atC,cL)A(CV,yD,awU)A(CW,aZ,gB)A(CX,aEe,bI)G(CZ,axL,ar)A(C0,ayX,fG)G(C1,yv,xv)_I(C2,a4,gy)_I(C3,uu,bH)_I(C4,atd,ar)_I(C5,auT,cM)_I(C6,jK,arX)A(C7,g5,lN)A(C8,axR,vo)G(C9,auY,ar)A(C_,axN,zr)H(Da,dA,avH)_I(Dc,mQ,lJ)_I(Dd,ayC,vl)_I(De,tz,ar)H(Df,auR,ck)A(Dg,fo,arY)H(Dh,nA,mo)_I(Di,ax_,vi)H(Dj,axh,ar)A(Dk,ays,f5)_I(Dl,dz,awG)_I(Dm,l3,lO)A(Dn,ay0,vq)A(Do,ayS,ar)A(Dp,aAq,cX)G(Dq,x3,mK)H(Ds,a4,gm)G(Dt,aCP,f6)G(Du,atP,ar)A(Dv,awS,bZ)G(Dw,ls,mJ)G(Dx,aZ,gt)_I(Dy,atR,dW)\
A(DB,AY,ar)_I(DC,axz,bZ)A(DD,yn,xo)H(DE,bz,gu)A(DF,aCQ,cb)H(DH,jL,ar)A(DI,av_,cX)G(DJ,aCm,xy)G(DL,bB,go)_I(DM,wp,cR)A(DN,sS,ar)_I(DO,ayY,b_)G(DP,aDl,aEt)G(DQ,bc,gA)_I(DR,Bt,cO)H(DT,u_,ar)A(DU,ax6,dL)A(DV,aB4,aEw)H(DW,bd,gq)A(DX,asg,cQ)A(DY,e8,ar)H(DZ,uj,cg)A(D1,yr,aA5)_I(D2,bl,gk)A(D3,atS,cN)G(D4,A9,ar)A(D5,arK,dQ)G(D6,aB0,aEu)H(D7,a9,gh)_I(D8,aEi,cP)_I(D9,wx,ar)A(D_,wS,cX)A(Ea,x3,aAE)G(Eb,a4,lU)G(Ec,xU,f6)H(Ed,s2,ar)A(Ee,aAy,bZ)A(Ef,ls,av1)H(Eg,aZ,aCg)A(Eh,d7,dW)A(Ei,mx,ar)_I(Ej,asG,cL)_I(Ek,axn,aDb)A(El,aY,Ar)H(Em,yi,ce)G(En,vx,ar)_I(Eo,aBb,fG)_I(Ep,aBa,aEc)_I(Eq,aW,zq)_I(Er,xV,db)_I(Eu,hq,ar)_I(Ev,aw2,xM)_I(Ew,tI,aBV)G(Ex,a7,yd)_I(Ey,lm,dX)G(EA,ug,ar)G(EB,vF,d4)_I(EC,aAH,aB3)A(ED,bj,mn)H(EE,fV,f8)_I(EG,ho,ar)A(EH,atp,vQ)G(EI,axp,yq)G(EJ,bb,lI)\
_I(EK,gc,ge)H(EM,jv,ar)A(EN,un,dH)G(EO,aAV,aBY)H(EP,aX,lS)H(EQ,fU,f7)A(ER,axJ,ar)A(ES,azo,fG)_I(ET,aD6,aCz)G(EU,bC,lG)_I(EV,ayV,bH)H(EW,Bk,ar)_I(EX,arR,cL)G(EY,aD5,aCF)H(EZ,bq,lR)A(E0,ayD,bI)A(E1,Bc,ar)_I(E2,arL,bZ)H(E4,tW,yE)A(E5,bq,l1)A(E6,yg,dW)G(E7,mA,ar)_I(E_,aFb,cX)H(Fa,vS,aCD)_I(Fb,bC,mv)G(Fc,ayp,f6)_I(Fd,A8,ar)_I(Fe,aty,b_)G(Fg,aEs,aBX)G(Fh,aX,Aq)G(Fi,aBn,f7)H(Fj,zC,ar)_I(Fk,aAS,dL)G(Fl,aur,aBU)H(Fm,bb,aEy)A(Fn,aBK,ge)A(Fo,v1,ar)H(Fp,ayt,cg)A(Fr,asB,yA)_I(Fs,bj,nF)G(Ft,aBo,f8)H(Fu,zF,ar)A(Fv,ax9,dQ)A(Fw,asu,yx)H(Fx,a7,aDo)A(Fy,aBJ,dX)_I(Fz,jZ,ar)A(FA,aw_,cX)_I(FC,xJ,aDd)_I(FD,aW,gn)_I(FE,Bu,cR)G(FF,zH,ar)_I(FG,aw0,bZ)G(FH,ka,aCj)A(FI,aY,ea)A(FJ,aDh,cb)_I(FK,tK,ar)_I(FL,avb,f3)H(FN,aCH,uS)G(FO,aZ,mR)A(FP,aB7,dW)G(FQ,kf,ar)G(FR,vX,ee)H(FS,aBt,aAN)\
A(FT,a4,BH)G(FU,yf,f6)_I(FV,um,ar)A(FX,vK,dH)A(FY,vg,aBx)A(FZ,a9,lT)H(F0,lB,f7)H(F2,ja,ar)A(F3,ul,vQ)A(F4,aAP,x0)_I(F5,bl,lH)_I(F6,lk,ge)A(F8,fg,ar)G(F_,uZ,d4)H(Ga,ayy,aBA)H(Gb,bd,mm)H(Gc,lA,f8)H(Ge,sV,ar)_I(Gf,ur,xM)H(Gg,aA1,aBv)_I(Gh,bc,lz)_I(Gi,gb,dX)_I(Gj,ud,ar)H(Gk,axf,ee)G(Gl,aCl,aC2)H(Gm,bB,xX)_I(Gn,ay1,cR)H(Go,aE9,ar)A(Gp,axZ,f3)H(Gq,aBL,aC1)_I(Gr,bz,ly)A(Gs,avn,cb)_I(Gt,sX,ar)_I(Gu,wI,cd)_I(Gv,yY,aAG)G(Gw,bz,wz)H(Gx,lC,ce)G(Gy,uU,ar)G(GA,vT,bQ)_I(GB,ar_,aAX)A(GC,bB,yO)_I(GD,yQ,db)A(GE,tG,ar)_I(GF,awk,dQ)G(GG,aBu,asv)A(GH,bc,As)_I(GI,aBG,dX)H(GJ,va,ar)G(GL,axk,cg)G(GM,aBB,asA)G(GN,bd,BG)H(GO,aB5,f8)A(GP,jt,ar)A(GQ,au4,dL)A(GR,aBs,aus)A(GS,bl,nE)_I(GT,aBI,ge)G(GU,s0,ar)A(GX,au_,b_)A(GY,aBz,aEr)_I(GZ,a9,Ap)H(G0,aB6,f7)A(G1,fJ,ar)H(G2,wH,bQ)\
G(G3,yu,mK)A(G4,a4,ei)_I(G5,tM,bH)G(G6,Bd,ar)A(G8,avd,cd)H(G9,yB,mJ)G(G_,aZ,yX)A(Ha,asc,bI)_I(Hc,AT,ar)G(Hd,azQ,f1)_I(He,fS,xd)_I(Hg,aY,kM)H(Hi,j3,ar)A(Hj,vz,eh)A(Hk,fT,xH)H(Hl,aW,hl)_I(Hn,aE7,ar)G(Ho,as_,fZ)H(Hp,avC,avf)_I(Hq,lE,mr)H(Hs,AP,ar)A(Ht,as6,cq)G(Hu,awW,avh)H(Hv,mO,mp)A(Hw,as8,ar)G(Hx,aw5,ku)G(Hy,avG,aws)_I(Hz,l4,nk)H(HA,aDB,ar)H(HB,aE4,cJ)H(HC,vr,awr)A(HD,mP,mt)_I(HE,vw,ar)A(HF,axI,co)A(HG,xK,la)_I(HH,aW,ez)G(HJ,avr,ar)H(HK,axS,c1)A(HM,xD,k_)H(HN,aY,nT)A(HP,mG,ar)G(HQ,asY,c1)A(HR,xr,xL)G(HS,bq,nU)G(HU,no,ar)A(HV,tD,co)G(HX,aAv,vk)A(HY,bC,hf)A(HZ,mE,ar)G(H0,as2,dO)A(H1,az_,aD8)H(H2,aX,nW)G(H5,nr,ar)A(H6,ath,de)_I(H7,az8,xq)_I(H8,bb,hm)_I(H9,v2,ar)G(H_,ayu,fF)_I(Ia,aAb,nx)H(Ib,bj,hC)G(Id,AX,ar)H(Ie,azs,cK)A(If,aAh,s8)G(Ig,a7,hh)\
_I(Ih,vv,ar)_I(Ii,k7,co)G(Ij,aA8,la)H(Ik,aW,kT)G(Il,gG,ar)G(Im,aA0,c1)G(Io,xt,k_)_I(Ip,aY,wL)A(Iq,s5,ar)G(Ir,atE,dE)H(Is,kZ,Bs)H(It,aZ,hk)H(Iv,vW,ar)H(Iw,wy,fK)G(Ix,wV,aAO)G(Iy,a4,gW)A(Iz,atc,ar)G(IA,auU,cJ)_I(IB,axx,avj)H(IC,g5,mu)H(ID,auZ,ar)H(IE,axM,ku)A(IF,auf,avl)G(IG,mQ,nj)A(IH,tA,ar)_I(II,av9,cq)A(IJ,av5,atI)A(IK,nA,mq)G(IL,axg,ar)H(IM,ayr,fZ)_I(IN,aub,avk)G(IO,l3,ms)_I(IP,ayQ,ar)H(IQ,aAr,cW)A(IR,fR,mM)A(IS,a4,nS)H(IT,atO,ar)H(IU,awR,bY)A(IW,wW,g3)_I(IX,aZ,nc)_I(IZ,AZ,ar)G(I0,axy,bY)_I(I1,azX,xE)A(I2,bz,hg)G(I4,jN,ar)H(I5,awb,cW)H(I7,wX,xA)_I(I8,bB,jo)_I(I9,sT,ar)G(I_,ayZ,cK)G(Ja,azw,aC5)_I(Jb,bc,hj)G(Jd,vH,ar)H(Je,ax5,fF)A(Jg,wU,aAj)A(Jh,bd,hD)_I(Ji,i_,ar)_I(Jj,au3,de)H(Jk,wT,zV)G(Jl,bl,hn)H(Jn,Ba,ar)H(Jo,as0,dO)G(Jq,azU,aAo)A(Jr,a9,nV)\
A(Js,ayP,ar)H(Jt,aAs,cW)_I(Ju,fR,aAF)G(Jv,a4,wK)G(Jw,s3,ar)H(Jx,aAz,bY)_I(Jy,wW,az1)H(Jz,aZ,az3)_I(JB,mz,ar)H(JC,wO,dE)_I(JD,aAD,aAe)H(JE,aY,fM)H(JF,kd,ar)H(JG,wZ,fK)_I(JH,aA_,aAf)G(JI,aW,kI)A(JL,eC,ar)H(JM,ub,xN)G(JN,ua,aAi)_I(JO,a7,nY)H(JQ,ui,ar)A(JR,vc,ef)G(JS,aAI,aAa)H(JT,bj,nh)A(JW,hp,ar)G(JX,atq,v9)_I(JY,axo,az7)_I(JZ,bb,mk)G(J1,jw,ar)G(J2,ve,fq)_I(J3,aAW,az9)A(J4,aX,nf)_I(J6,vV,ar)H(J7,azm,fK)_I(J8,aEa,aAc)_I(J9,bC,mi)G(J_,Bj,ar)G(Ka,arP,dE)G(Kb,aD_,aAd)A(Kc,bq,nd)_I(Ke,Be,ar)G(Kf,xa,bY)A(Kg,aBf,aAJ)A(Kh,bq,kU)H(Ki,zB,ar)G(Kj,aAn,cW)A(Kk,axt,xh)_I(Kl,bC,az6)A(Km,A_,ar)H(Kn,wP,cK)G(Kp,aAU,kX)_I(Kq,aX,kB)G(Kr,gZ,ar)H(Ks,w3,fF)G(Kt,w5,kW)A(Ku,bb,wD)_I(Kv,wb,ar)_I(Kw,k1,de)_I(Kx,xg,kY)G(Ky,bj,wC)G(KA,zG,ar)G(KB,we,dO)_I(KC,ayA,k0)A(KD,a7,wF)\
A(KE,j0,ar)H(KF,axb,cW)H(KG,xK,k6)G(KH,aW,nR)H(KI,zI,ar)G(KJ,awZ,bY)A(KL,xD,xj)H(KM,aY,eA)A(KN,tJ,ar)H(KO,w7,f1)H(KP,kO,awV)_I(KQ,aZ,kL)H(KR,ke,ar)A(KS,az0,eh)H(KT,kN,xw)H(KU,a4,kH)A(KX,uo,ar)G(KY,vL,fq)H(KZ,ax7,azT)H(K0,a9,ng)G(K2,sR,ar)G(K3,tF,v9)H(K4,aAQ,azS)G(K5,bl,mj)_I(K8,jr,ar)A(K9,vd,ef)A(K_,ayx,azV)A(La,bd,ni)G(Lc,sU,ar)H(Ld,uq,xN)A(Le,aA4,azY)G(Lf,bc,nZ)A(Lh,jO,ar)_I(Li,axd,eh)G(Lj,kQ,aC7)A(Lk,bB,ne)G(Ll,aFa,ar)H(Lm,ax1,f1)H(Ln,kP,aC8)G(Lo,bz,nX)A(Lq,sY,ar)G(Lr,xz,c1)A(Ls,aAK,aA9)G(Lt,bz,xs)H(Lu,uW,ar)_I(Lv,xl,co)A(Lw,aAg,aAZ)A(Lx,bB,k2)_I(Ly,tH,ar)H(Lz,w6,dO)G(LC,kR,aA2)H(LD,bc,kK)G(LE,j5,ar)A(LF,wJ,de)G(LG,fQ,wY)_I(LH,bd,wB)_I(LI,js,ar)G(LJ,w4,fF)H(LK,fO,xp)H(LL,bl,kJ)H(LN,s1,ar)G(LO,wN,cK)H(LP,fP,xc)G(LQ,a9,kA)\
_I(LR,fI,ar)_I(LS,wG,co)A(LT,xi,mM)H(LU,a4,dh)H(LV,Bf,ar)H(LW,ave,c1)_I(LY,k5,g3)_I(LZ,aZ,BU)A(L0,AS,ar)A(L1,axB,f4)G(L2,eb,zS)_I(L3,aY,hB)G(L4,uX,ar)H(L5,axe,d6)H(L6,ep,zR)H(L7,aW,mX)A(L8,aE6,ar)A(L9,auF,ld)G(L_,avD,aCR)_I(Ma,lE,jm)G(Mb,aDy,ar)H(Mc,auH,cj)H(Md,awX,aCS)H(Me,mO,BK)_I(Mf,ty,ar)A(Mg,av8,v0)H(Mh,avF,aCV)_I(Mi,l4,tk)G(Mj,aDC,ar)_I(Mk,asJ,dJ)G(Ml,awY,aCU)A(Mm,mP,nG)A(Mn,vu,ar)H(Mo,axH,ch)_I(Mq,je,nz)_I(Mr,aW,he)H(Ms,uy,ar)_I(Mt,vh,c4)_I(Mu,jd,zX)H(Mv,aY,nK)_I(Mw,mH,ar)A(My,asO,c4)A(Mz,aDX,aCE)G(MA,bq,nL)H(MB,AW,ar)H(MC,ay2,ch)H(MD,aDW,aCB)A(ME,bC,AD)_I(MG,zK,ar)A(MH,auP,dP)H(MI,yz,aC0)H(MJ,aX,tu)H(MK,nt,ar)H(ML,asU,dc)G(MM,aBT,zQ)_I(MN,bb,hb)A(MP,vI,ar)A(MQ,ayv,fD)G(MR,aB2,zP)H(MS,bj,gR)H(MT,vf,ar)_I(MU,azp,dF)H(MV,aBW,zO)G(MW,a7,ha)\
A(MY,aw8,ar)G(MZ,aBd,ch)_I(M0,nz,awM)H(M1,aW,BT)H(M2,lZ,ar)_I(M3,aw1,c4)_I(M4,zX,auE)_I(M5,aY,asN)_I(M6,s4,ar)A(M7,atD,dI)A(M8,d3,Bq)H(M9,aZ,hd)G(M_,vY,ar)_I(Na,ayq,kh)_I(Nb,dZ,Br)G(Nc,a4,zl)_I(Nd,atb,ar)A(Nf,auV,dJ)A(Ng,av6,arV)H(Nh,g5,nH)G(Ni,uf,ar)_I(Nj,axi,v0)_I(Nk,aug,arU)G(Nl,mQ,tl)_I(Nm,ata,ar)G(Nn,auG,cj)_I(No,av4,arW)A(Np,nA,BJ)H(Nq,vD,ar)_I(Nr,ax3,ld)A(Ns,auc,arT)G(Nt,l3,tj)A(Nu,ww,ar)_I(Nw,wR,cS)H(Nx,lr,k8)A(Ny,a4,gO)G(NA,atQ,ar)_I(NB,awT,ca)H(NC,x7,lb)_I(ND,aZ,g9)A(NE,A7,ar)A(NG,axA,ca)G(NH,arZ,aBM)A(NI,bz,g_)H(NJ,jM,ar)_I(NK,awa,cS)_I(NL,ar1,aCn)_I(NM,bB,gQ)A(NN,kg,ar)A(NQ,wd,dF)_I(NR,aBw,aD2)_I(NS,bc,mU)H(NT,j6,ar)_I(NU,vJ,fD)A(NV,x6,aD0)A(NW,bd,gS)A(NX,e9,ar)G(NZ,au6,dc)A(N0,xZ,aDZ)G(N1,bl,hc)G(N2,Bb,ar)_I(N3,auM,dP)_I(N4,x5,aD1)A(N5,a9,ts)\
_I(N6,wv,ar)A(N7,wQ,cS)G(N9,lr,xu)G(N_,a4,AB)H(Oa,jc,ar)A(Ob,tY,ca)G(Oc,x7,aAL)H(Od,aZ,BN)A(Oe,my,ar)A(Of,t_,dI)A(Og,axV,gL)H(Oh,aY,jn)G(Oj,vy,ar)A(Ok,aBc,kh)A(Ol,awH,g4)G(Om,aW,aEK)_I(Oo,hr,ar)A(Op,tZ,xO)_I(Oq,yy,axD)_I(Or,a7,nP)G(Ot,uh,ar)H(Ou,awi,eg)_I(Ov,aB1,atK)H(Ow,bj,mY)_I(Ox,nu,ar)_I(Oy,atn,wc)H(Oz,aCx,atT)_I(OA,bb,me)H(OB,jx,ar)_I(OC,au9,fr)H(OD,aBZ,atL)A(OE,aX,mV)A(OF,axK,ar)_I(OG,azn,kh)A(OH,ar7,gv)_I(OI,bC,mc)H(OJ,Bi,ar)A(OK,arQ,dI)H(OL,ar8,gw)A(OM,bq,mZ)A(OO,Bg,ar)_I(OP,atA,ca)_I(OQ,axv,aCI)A(OR,bq,nM)G(OT,gY,ar)_I(OU,aFc,cS)_I(OV,wh,yw)_I(OW,bC,na)_I(OX,jy,ar)A(OY,awp,dF)H(OZ,asy,d1)_I(O0,aX,hA)H(O1,zE,ar)A(O2,aAT,fD)H(O4,avK,gg)A(O5,bb,BR)A(O6,axO,ar)G(O7,aAw,dc)_I(O8,awL,d2)G(O9,bj,aDr)H(O_,jQ,ar)_I(Pa,vM,dP)_I(Pb,aut,d0)A(Pc,a7,BP)\
_I(Pe,fw,ar)_I(Pf,axa,cS)G(Pg,je,aDe)G(Ph,aW,gP)G(Pi,mD,ar)A(Pj,tX,ca)_I(Pk,jd,aCk)H(Pl,aY,ey)_I(Pm,atB,ar)A(Pn,aAx,f4)A(Pp,f9,axu)_I(Pq,aZ,aEN)G(Pr,vA,ar)H(Ps,aAt,d6)A(Pt,dS,ayd)H(Pu,a4,ayL)_I(Pv,up,ar)_I(Pw,awn,fr)G(Px,aBy,atM)H(Pz,a9,mW)H(PB,sQ,ar)_I(PC,uk,wc)G(PD,ys,aA6)G(PE,bl,md)A(PF,tC,ar)H(PG,au2,eg)A(PH,aBC,atJ)A(PJ,bd,Ay)H(PL,sW,ar)A(PM,us,xO)A(PN,x4,aA3)G(PO,bc,nO)_I(PP,ue,ar)G(PQ,awe,d6)_I(PR,ec,ar5)A(PS,bB,Ax)H(PT,aE_,ar)_I(PU,ax0,f4)A(PV,dV,ar6)G(PW,bz,nQ)_I(PX,sZ,ar)_I(PY,azt,c4)H(PZ,aDc,axU)G(P0,bz,wA)G(BZ,uV,ar)G(B0,axG,ch)H(B1,asa,awI)A(B2,bB,AC)A(B3,v3,ar)A(B4,ayz,dP)_I(B5,c_,auu)H(B6,bc,nN)H(B7,vb,ar)H(B8,axl,dc)_I(B9,da,awK)_I(B_,bd,nb)A(Ca,ju,ar)_I(Cb,awj,fD)H(Cc,dR,avJ)H(Cd,bl,BS)G(Ce,jb,ar)_I(Cf,auN,dF)H(Cg,cf,asz)G(Ch,a9,hz)\
A(Cj,kv,ar)G(Ck,aAM,ch)H(Cl,yt,k8)H(Cm,a4,m_)G(Cn,Bh,ar)_I(Co,avc,c4)G(Cp,yC,lb)_I(Cq,aZ,BM)X(afm,Os,aq)X(afn,BY,as)E(agN,Cv,nC)E(aic,CE,aH)X(iW,CP,ac)E(api,Dr,aq)X(apr,DA,as)E(apA,DK,at3)E(apJ,DS,aG)X(i5,D0,ac)X(ajC,E3,aq)E(ajL,Ff,aU)E(ajU,Fq,axr)X(aj3,FB,dC)E(iX,FM,ac)E(afH,Gz,aq)E(afI,GK,aU)E(afJ,GW,awx)X(afK,G7,jz)E(h_,Hf,ac)E(agO,HL,aq)E(agX,HW,aU)E(ag6,H4,awD)E(ahe,Ic,fs)X(iC,In,ac)X(afp,IV,aq)E(afq,I6,aU)X(afr,Jf,asm)E(afs,Jp,dv)X(h6,JA,ac)E(ams,J5,aq)E(amB,Kd,as)E(amK,Ko,atU)X(amT,Kz,aG)E(i1,KK,ac)X(afY,Lg,aq)E(afZ,Lp,as)E(af0,LB,aEm)X(af1,LM,aH)E(ig,LX,ac)X(afo,Mp,aq)E(afx,Mx,as)X(afG,MF,aua)E(afP,MO,aR)X(ie,MX,ac)E(aqH,Nv,aq)E(aqQ,NF,as)X(aqZ,NP,awF)E(aq8,NY,aQ)X(i8,N8,ac)X(ak2,OS,aq)X(ala,O3,as)E(alj,Pd,yN)E(alt,Po,aH)E(iZ,Py,ac)E(afQ,Ci,aq)\
X(afR,Cr,as)E(afS,Cs,uE)E(afT,Ct,aG)E(ib,Cu,ac)E(aid,Cw,aq)X(aim,Cx,as)E(aiv,Cy,aCw)X(aiE,Cz,aQ)X(iU,CB,ac)X(afy,CC,aq)X(afz,CD,as)X(afA,CF,zv)X(afB,CG,aR)X(h8,CH,ac)E(anT,CI,aq)E(an2,CJ,as)X(aoa,CK,atV)X(aoj,CL,aG)E(i3,CM,ac)X(af7,CN,aq)E(af8,CO,as)X(af9,CQ,Bx)X(af_,CR,aH)E(ii,CS,ac)X(ak1,CT,aq)X(amr,CU,as)E(anS,CV,auy)X(aph,CW,aJ)X(i7,CX,ac)E(ap0,CZ,aq)X(ap9,C0,as)X(aqh,C1,v7)X(aqq,C2,aK)X(i6,C3,ac)X(akj,C4,aq)E(aks,C5,aU)E(akB,C6,auB)E(akK,C7,di)E(iY,C8,ac)E(afL,C9,aq)E(afM,C_,aU)X(afN,Da,ayI)E(afO,Dc,j7)E(ia,Dd,ac)E(ahv,De,aq)E(ahE,Df,aU)X(ahN,Dg,avV)X(ahW,Dh,jh)X(iN,Di,ac)X(aft,Dj,aq)E(afu,Dk,aU)X(afv,Dl,ay4)X(afw,Dm,jg)X(h7,Dn,ac)E(am_,Do,aq)E(anj,Dp,as)X(ans,Dq,ko)E(anB,Ds,aK)E(i2,Dt,ac)X(af2,Du,aq)E(af3,Dv,as)E(af4,Dw,jI)E(af5,Dx,aJ)E(ih,Dy,ac)\
X(af6,DB,aq)E(age,DC,as)X(agn,DD,tc)X(agw,DE,aS)X(ir,DF,ac)E(aro,DH,aq)E(arx,DI,as)E(ary,DJ,uL)X(arz,DL,aT)X(i9,DM,ac)X(alK,DN,aq)X(alT,DO,as)E(al2,DP,ti)X(ama,DQ,aJ)E(i0,DR,ac)E(afU,DT,aq)X(afV,DU,as)X(afW,DV,wi)X(afX,DW,aK)E(ic,DX,ac)E(aiV,DY,aq)X(ai4,DZ,as)X(ajc,D1,auq)E(ajl,D2,aT)X(iV,D3,ac)X(afC,D4,aq)X(afD,D5,as)X(afE,D6,zb)E(afF,D7,aS)X(h9,D8,ac)E(aoA,D9,aq)E(aoJ,D_,as)E(aoS,Ea,wk)E(ao1,Eb,aK)E(i4,Ec,ac)X(aga,Ed,aq)E(agb,Ee,as)X(agc,Ef,avY)E(agd,Eg,aJ)E(ij,Eh,ac)X(agf,Ei,aq)X(agg,Ej,as)E(agh,Ek,asj)E(agi,El,aH)X(ik,Em,ac)E(ahn,En,aq)X(aho,Eo,as)X(ahp,Ep,at2)E(ahq,Eq,aG)X(iD,Er,ac)X(agP,Eu,aq)E(agQ,Ev,as)E(agR,Ew,zc)E(agS,Ex,aR)E(iu,Ey,ac)E(ahX,EA,aq)E(ahY,EB,as)E(ahZ,EC,aDv)E(ah0,ED,aQ)E(iL,EE,ac)E(agx,EG,aq)E(agy,EH,as)E(agz,EI,uC)X(agA,EJ,aG)\
X(ip,EK,ac)X(ahF,EM,aq)E(ahG,EN,as)X(ahH,EO,aCM)X(ahI,EP,aH)X(iH,EQ,ac)E(ag7,ER,aq)X(ag8,ES,as)E(ag9,ET,avx)X(ag_,EU,aQ)E(iy,EV,ac)X(aie,EW,aq)X(aif,EX,as)X(aig,EY,at5)X(aih,EZ,aR)E(iQ,E0,ac)X(ago,E1,aq)E(agp,E2,as)E(agq,E4,at_)E(agr,E5,aR)X(im,E6,ac)E(ahw,E7,aq)E(ahx,E_,as)X(ahy,Fa,uH)E(ahz,Fb,aQ)X(iF,Fc,ac)X(agY,Fd,aq)X(agZ,Fe,as)E(ag0,Fg,aDn)E(ag1,Fh,aH)E(iw,Fi,ac)E(ah5,Fj,aq)X(ah6,Fk,as)X(ah7,Fl,awB)E(ah8,Fm,aG)E(iO,Fn,ac)E(agF,Fo,aq)X(agG,Fp,as)X(agH,Fr,asD)X(agI,Fs,aQ)X(is,Ft,ac)X(ahO,Fu,aq)X(ahP,Fv,as)X(ahQ,Fw,aDx)X(ahR,Fx,aR)X(iJ,Fy,ac)E(ahf,Fz,aq)E(ahg,FA,as)X(ahh,FC,atW)X(ahi,FD,aG)E(iA,FE,ac)X(ain,FF,aq)E(aio,FG,as)E(aip,FH,aEk)X(aiq,FI,aH)E(iS,FJ,ac)X(agj,FK,aq)X(agk,FL,as)E(agl,FN,aux)X(agm,FO,aJ)X(il,FP,ac)E(ahr,FQ,aq)X(ahs,FR,as)E(aht,FS,ayl)\
X(ahu,FT,aK)X(iE,FU,ac)X(agT,FV,aq)E(agU,FX,as)E(agV,FY,aCO)X(agW,FZ,aS)E(iv,F0,ac)E(ah1,F2,aq)E(ah2,F3,as)X(ah3,F4,aum)X(ah4,F5,aT)E(iM,F6,ac)E(agB,F8,aq)E(agC,F_,as)X(agD,Ga,ayi)E(agE,Gb,aK)X(iq,Gc,ac)X(ahJ,Ge,aq)E(ahK,Gf,as)X(ahL,Gg,ast)E(ahM,Gh,aJ)X(iI,Gi,ac)E(aha,Gj,aq)X(ahb,Gk,as)X(ahc,Gl,avS)E(ahd,Gm,aT)E(iz,Gn,ac)X(aii,Go,aq)X(aij,Gp,as)X(aik,Gq,asi)E(ail,Gr,aS)E(iR,Gs,ac)X(ags,Gt,aq)E(agt,Gu,as)E(agu,Gv,ay6)X(agv,Gw,aS)X(io,Gx,ac)E(ahA,Gy,aq)E(ahB,GA,as)E(ahC,GB,awP)X(ahD,GC,aT)X(iG,GD,ac)X(ag2,GE,aq)X(ag3,GF,as)E(ag4,GG,auD)X(ag5,GH,aJ)E(ix,GI,ac)E(ah9,GJ,aq)X(ah_,GL,as)E(aia,GM,ayK)X(aib,GN,aK)E(iP,GO,ac)E(agJ,GP,aq)X(agK,GQ,as)E(agL,GR,aup)E(agM,GS,aT)X(it,GT,ac)X(ahS,GU,aq)X(ahT,GX,as)X(ahU,GY,aDp)E(ahV,GZ,aS)X(iK,G0,ac)E(ahj,G1,aq)E(ahk,G2,as)\
E(ahl,G3,ayj)E(ahm,G4,aK)E(iB,G5,ac)X(air,G6,aq)E(ais,G8,as)E(ait,G9,uQ)E(aiu,G_,aJ)E(iT,Ha,ac)X(aiw,Hc,aq)X(aix,Hd,au)X(aiy,He,azP)E(aiz,Hg,aH)E(ajD,Hi,aq)X(ajE,Hj,au)X(ajF,Hk,at1)E(ajG,Hl,aG)X(ai5,Hn,aq)E(ai6,Ho,aP)X(ai7,Hp,axs)X(ai8,Hq,dC)E(akb,Hs,aq)E(akc,Ht,aP)X(akd,Hu,awy)X(ake,Hv,jz)E(aiN,Hw,aq)E(aiO,Hx,aP)X(aiP,Hy,awE)E(aiQ,Hz,fs)X(ajV,HA,aq)E(ajW,HB,aP)E(ajX,HC,asn)E(ajY,HD,dv)E(ajm,HE,aq)E(ajn,HF,au)X(ajo,HG,jC)X(ajp,HH,aG)X(akt,HJ,aq)E(aku,HK,au)X(akv,HM,asX)X(akw,HN,aH)X(aiF,HP,aq)E(aiG,HQ,au)E(aiH,HR,at6)E(aiI,HS,aR)E(ajM,HU,aq)E(ajN,HV,au)E(ajO,HX,uG)E(ajP,HY,aQ)X(ajd,HZ,aq)X(aje,H0,au)X(ajf,H1,as1)E(ajg,H2,aH)E(akk,H5,aq)X(akl,H6,au)X(akm,H7,uD)E(akn,H8,aG)E(aiW,H9,aq)X(aiX,H_,au)X(aiY,Ia,tx)X(aiZ,Ib,aQ)X(aj4,Id,aq)X(aj5,Ie,au)E(aj6,If,aEU)X(aj7,Ig,aR)\
E(aju,Ih,aq)E(ajv,Ii,au)X(ajw,Ij,azO)X(ajx,Ik,aG)X(akC,Il,aq)E(akD,Im,au)X(akE,Io,w_)X(akF,Ip,aH)X(aiA,Iq,aq)X(aiB,Ir,au)X(aiC,Is,auw)X(aiD,It,aJ)E(ajH,Iv,aq)X(ajI,Iw,au)E(ajJ,Ix,axY)X(ajK,Iy,aK)X(ai9,Iz,aq)E(ai_,IA,aP)X(aja,IB,auC)E(ajb,IC,di)E(akf,ID,aq)E(akg,IE,aP)E(akh,IF,ayJ)E(aki,IG,j7)E(aiR,IH,aq)E(aiS,II,aP)E(aiT,IJ,avW)X(aiU,IK,jh)X(ajZ,IL,aq)E(aj0,IM,aP)E(aj1,IN,ay5)X(aj2,IO,jg)E(ajq,IP,aq)E(ajr,IQ,au)E(ajs,IR,axX)E(ajt,IS,aK)X(akx,IT,aq)E(aky,IU,au)X(akz,IW,jH)E(akA,IX,aJ)X(aiJ,IZ,aq)E(aiK,I0,au)E(aiL,I1,tb)X(aiM,I2,aS)E(ajQ,I4,aq)E(ajR,I5,au)X(ajS,I7,avR)X(ajT,I8,aT)X(ajh,I9,aq)X(aji,I_,au)X(ajj,Ja,ass)X(ajk,Jb,aJ)E(ako,Jd,aq)X(akp,Je,au)E(akq,Jg,wj)X(akr,Jh,aK)E(ai0,Ji,aq)X(ai1,Jj,au)E(ai2,Jk,auo)E(ai3,Jl,aT)X(aj8,Jn,aq)X(aj9,Jo,au)E(aj_,Jq,asZ)E(aka,Jr,aS)\
E(ajy,Js,aq)E(ajz,Jt,au)E(ajA,Ju,w9)E(ajB,Jv,aK)X(akG,Jw,aq)E(akH,Jx,au)X(akI,Jy,wM)E(akJ,Jz,aJ)X(akL,JB,aq)X(akM,JC,au)X(akN,JD,azd)E(akO,JE,aH)E(alU,JF,aq)X(alV,JG,au)E(alW,JH,azC)E(alX,JI,aG)X(alk,JL,aq)E(alm,JM,au)X(aln,JN,tw)E(alo,JO,aR)E(amt,JQ,aq)E(amu,JR,au)X(amv,JS,aEZ)E(amw,JT,aQ)E(ak3,JW,aq)E(ak4,JX,au)X(ak5,JY,uB)X(ak6,JZ,aG)X(amb,J1,aq)E(amc,J2,au)E(amd,J3,aEX)X(ame,J4,aH)E(alC,J6,aq)X(alD,J7,au)X(alE,J8,avy)X(alF,J9,aQ)X(amL,J_,aq)X(amM,Ka,au)E(amN,Kb,at4)X(amO,Kc,aR)X(akT,Ke,aq)E(akU,Kf,au)E(akV,Kg,az4)E(akW,Kh,aR)E(al3,Ki,aq)E(al4,Kj,au)X(al5,Kk,az5)E(al6,Kl,aQ)X(alu,Km,aq)X(alv,Kn,au)X(alw,Kp,azf)E(alx,Kq,aH)E(amC,Kr,aq)X(amD,Ks,au)E(amE,Kt,wE)E(amF,Ku,aG)E(alb,Kv,aq)X(alc,Kw,au)E(ald,Kx,ay_)X(ale,Ky,aQ)X(amj,KA,aq)X(amk,KB,au)E(aml,KC,azI)X(amm,KD,aR)\
E(alL,KE,aq)E(alM,KF,au)E(alN,KG,avv)X(alO,KH,aG)X(amU,KI,aq)E(amV,KJ,au)X(amW,KL,aET)X(amX,KM,aH)X(akP,KN,aq)X(akQ,KO,au)X(akR,KP,azL)X(akS,KQ,aJ)E(alY,KR,aq)X(alZ,KS,au)X(al0,KT,azA)X(al1,KU,aK)X(alp,KX,aq)E(alq,KY,au)X(alr,KZ,aEY)X(als,K0,aS)E(amx,K2,aq)E(amy,K3,au)E(amz,K4,aul)X(amA,K5,aT)E(ak7,K8,aq)E(ak8,K9,au)E(ak9,K_,ayg)E(ak_,La,aK)X(amf,Lc,aq)E(amg,Ld,au)E(amh,Le,as5)E(ami,Lf,aJ)E(alG,Lh,aq)X(alH,Li,au)E(alI,Lj,avP)E(alJ,Lk,aT)X(amP,Ll,aq)X(amQ,Lm,au)E(amR,Ln,as3)E(amS,Lo,aS)X(akX,Lq,aq)E(akY,Lr,au)E(akZ,Ls,aAB)X(ak0,Lt,aS)E(al7,Lu,aq)E(al8,Lv,au)E(al9,Lw,aAl)X(al_,Lx,aT)X(aly,Ly,aq)X(alz,Lz,au)X(alA,LC,azJ)X(alB,LD,aJ)E(amG,LE,aq)X(amH,LF,au)X(amI,LG,ay9)X(amJ,LH,aK)E(alf,LI,aq)X(alg,LJ,au)X(alh,LK,azF)E(ali,LL,aT)X(amn,LN,aq)X(amo,LO,au)E(amp,LP,azb)E(amq,LQ,aS)\
E(alP,LR,aq)E(alQ,LS,au)X(alR,LT,axW)E(alS,LU,aK)X(amY,LV,aq)E(amZ,LW,au)X(am0,LY,uP)E(am1,LZ,aJ)X(am2,L0,aq)E(am3,L1,as)X(am4,L2,asV)E(am5,L3,aH)E(aob,L4,aq)E(aoc,L5,as)X(aod,L6,tO)E(aoe,L7,aG)X(anC,L8,aq)X(anD,L9,aU)X(anE,L_,axq)X(anF,Ma,dC)E(aoK,Mb,aq)X(aoL,Mc,aU)X(aoM,Md,aww)X(aoN,Me,jz)E(ank,Mf,aq)X(anl,Mg,aU)X(anm,Mh,awC)E(ann,Mi,fs)X(aos,Mj,aq)X(aot,Mk,aU)E(aou,Ml,asH)E(aov,Mm,dv)E(anU,Mn,aq)X(anV,Mo,as)X(anW,Mq,atY)X(anX,Mr,aG)X(ao2,Ms,aq)X(ao3,Mt,as)X(ao4,Mu,tp)X(ao5,Mv,aH)X(ana,Mw,aq)X(anb,My,as)E(anc,Mz,at7)E(ane,MA,aR)E(aok,MB,aq)X(aol,MC,as)E(aom,MD,avA)E(aon,ME,aQ)X(anK,MG,aq)E(anL,MH,as)X(anM,MI,auO)E(anN,MJ,aH)E(aoT,MK,aq)E(aoU,ML,as)X(aoV,MM,avt)E(aoW,MN,aG)E(ant,MP,aq)E(anu,MQ,as)X(anv,MR,AE)X(anw,MS,aQ)X(aoB,MT,aq)E(aoC,MU,as)E(aoD,MV,BO)X(aoE,MW,aR)\
E(an3,MY,aq)X(an4,MZ,as)X(an5,M0,atX)X(an6,M1,aG)X(ao_,M2,aq)X(apa,M3,as)X(apb,M4,auJ)X(apc,M5,aH)X(am6,M6,aq)E(am7,M7,as)X(am8,M8,tU)X(am9,M9,aJ)E(aof,M_,aq)E(aog,Na,as)E(aoh,Nb,v8)X(aoi,Nc,aK)X(anG,Nd,aq)X(anH,Nf,aU)X(anI,Ng,auA)E(anJ,Nh,di)E(aoO,Ni,aq)X(aoP,Nj,aU)E(aoQ,Nk,ayH)E(aoR,Nl,j7)E(ano,Nm,aq)X(anp,Nn,aU)E(anq,No,avU)X(anr,Np,jh)X(aow,Nq,aq)X(aox,Nr,aU)E(aoy,Ns,ay3)X(aoz,Nt,jg)E(anY,Nu,aq)X(anZ,Nw,as)E(an0,Nx,kq)E(an1,Ny,aK)X(ao6,NA,aq)X(ao7,NB,as)X(ao8,NC,jJ)E(ao9,ND,aJ)X(anf,NE,aq)X(ang,NG,as)E(anh,NH,td)X(ani,NI,aS)E(aoo,NJ,aq)X(aop,NK,as)X(aoq,NL,uM)X(aor,NM,aT)X(anO,NN,aq)E(anP,NQ,as)X(anQ,NR,auK)X(anR,NS,aJ)E(aoX,NT,aq)E(aoY,NU,as)E(aoZ,NV,ayf)X(ao0,NW,aK)E(anx,NX,aq)E(any,NZ,as)E(anz,N0,tT)E(anA,N1,aT)X(aoF,N2,aq)E(aoG,N3,as)E(aoH,N4,auL)E(aoI,N5,aS)\
E(an7,N6,aq)X(an8,N7,as)E(an9,N9,wl)E(an_,N_,aK)X(apd,Oa,aq)X(ape,Ob,as)X(apf,Oc,avZ)E(apg,Od,aJ)X(apj,Oe,aq)E(apk,Of,as)X(apl,Og,auQ)E(apm,Oh,aH)E(aqr,Oj,aq)E(aqs,Ok,as)E(aqt,Ol,avw)E(aqu,Om,aG)X(apS,Oo,aq)X(apT,Op,as)X(apU,Oq,asS)E(apV,Or,aR)E(aq0,Ot,aq)X(aq1,Ou,as)X(aq2,Ov,aEL)E(aq3,Ow,aQ)E(apB,Ox,aq)X(apC,Oy,as)X(apD,Oz,avs)X(apE,OA,aG)X(aqI,OB,aq)X(aqJ,OC,as)E(aqK,OD,aEE)X(aqL,OE,aH)E(ap_,OF,aq)E(aqa,OG,as)X(aqb,OH,avz)X(aqc,OI,aQ)X(arg,OJ,aq)E(arh,OK,as)E(ari,OL,at9)X(arj,OM,aR)X(aps,OO,aq)X(apt,OP,as)E(apu,OQ,at8)E(apv,OR,aR)E(aqz,OT,aq)X(aqA,OU,as)X(aqB,OV,avB)E(aqC,OW,aQ)X(ap1,OX,aq)E(ap2,OY,as)X(ap3,OZ,tt)E(ap4,O0,aH)E(aq9,O1,aq)E(aq_,O2,as)E(ara,O4,avu)E(arb,O5,aG)E(apK,O6,aq)E(apL,O7,as)E(apM,O8,aEP)X(apN,O9,aQ)X(aqR,O_,aq)E(aqS,Pa,as)E(aqT,Pb,asP)X(aqU,Pc,aR)\
E(aqi,Pe,aq)X(aqj,Pf,as)E(aqk,Pg,at0)X(aql,Ph,aG)X(arp,Pi,aq)X(arq,Pj,as)X(arr,Pk,aED)X(ars,Pl,aH)X(apn,Pm,aq)E(apo,Pn,as)X(app,Pp,av0)X(apq,Pq,aJ)E(aqv,Pr,aq)E(aqw,Ps,as)X(aqx,Pt,wm)X(aqy,Pu,aK)X(apW,Pv,aq)X(apX,Pw,as)X(apY,Px,aEG)X(apZ,Pz,aS)E(aq4,PB,aq)X(aq5,PC,as)E(aq6,PD,aun)X(aq7,PE,aT)E(apF,PF,aq)X(apG,PG,as)E(apH,PH,ayh)E(apI,PJ,aK)X(aqM,PL,aq)X(aqN,PM,as)E(aqO,PN,asR)E(aqP,PO,aJ)E(aqd,PP,aq)E(aqe,PQ,as)E(aqf,PR,avQ)E(aqg,PS,aT)X(ark,PT,aq)E(arl,PU,as)E(arm,PV,asW)E(arn,PW,aS)X(apw,PX,aq)X(apx,PY,as)E(apy,PZ,ay7)X(apz,P0,aS)E(aqD,BZ,aq)X(aqE,B0,as)E(aqF,B1,awQ)X(aqG,B2,aT)X(ap5,B3,aq)E(ap6,B4,as)X(ap7,B5,tq)X(ap8,B6,aJ)E(arc,B7,aq)E(ard,B8,as)X(are,B9,aye)X(arf,B_,aK)E(apO,Ca,aq)E(apP,Cb,as)X(apQ,Cc,avX)E(apR,Cd,aT)X(aqV,Ce,aq)E(aqW,Cf,as)E(aqX,Cg,tr)E(aqY,Ch,aS)\
E(aqm,Cj,aq)X(aqn,Ck,as)X(aqo,Cl,ayk)E(aqp,Cm,aK)X(art,Cn,aq)X(aru,Co,as)X(arv,Cp,uR)E(arw,Cq,aJ)O(S5,aic,agN)O(S6,S5,afm)O(S7,S6,afn)O(S8,S7,iW)N(pA,S8)Y(ob,0,0,pA)O(TM,anS,aph)O(TN,TM,ak1)O(TO,TN,amr)O(TP,TO,i7)N(pB,TP)Y(ob,0,1,pB)O(Ut,afP,afG)O(Uu,Ut,afo)O(Uv,Uu,afx)O(Uw,Uv,ie)N(pM,Uw)Y(ob,0,2,pM)O(UF,agn,agw)O(UG,UF,af6)O(UH,UG,age)O(UI,UH,ir)N(pX,UI)Y(ob,0,3,pX)O(UJ,ahe,ag6)O(UK,UJ,agO)O(UL,UK,agX)O(UM,UL,iC)N(p4,UM)Y(ob,0,4,p4)O(UN,ahN,ahW)O(UO,UN,ahv)O(UP,UO,ahE)O(UQ,UP,iN)N(p5,UQ)Y(ob,0,5,p5)O(UR,aiE,aiv)O(US,UR,aid)O(UT,US,aim)O(UU,UT,iU)N(p6,UU)Y(ob,0,6,p6)O(UW,ajc,ajl)O(UX,UW,aiV)O(UY,UX,ai4)O(UZ,UY,iV)N(p7,UZ)Y(ob,0,7,p7)O(U0,aj3,ajU)O(U1,U0,ajC)O(U2,U1,ajL)O(U3,U2,iX)N(p9,U3)Y(ob,0,8,p9)O(U4,akB,akK)O(U5,U4,akj)\
O(U6,U5,aks)O(U7,U6,iY)N(p_,U7)Y(ob,0,9,p_)O(S9,alt,alj)O(S_,S9,ak2)O(Ta,S_,ala)O(Tb,Ta,iZ)N(pC,Tb)Y(ob,0,10,pC)O(Tc,al2,ama)O(Td,Tc,alK)O(Te,Td,alT)O(Tf,Te,i0)N(pD,Tf)Y(ob,0,11,pD)O(Tg,amT,amK)O(Th,Tg,ams)O(Ti,Th,amB)O(Tj,Ti,i1)N(pE,Tj)Y(ob,0,12,pE)O(Tk,ans,anB)O(Tl,Tk,am_)O(Tm,Tl,anj)O(Tn,Tm,i2)N(pF,Tn)Y(ob,0,13,pF)O(To,aoj,aoa)O(Tp,To,anT)O(Tq,Tp,an2)O(Tr,Tq,i3)N(pG,Tr)Y(ob,0,14,pG)O(Ts,aoS,ao1)O(Tt,Ts,aoA)O(Tu,Tt,aoJ)O(Tv,Tu,i4)N(pH,Tv)Y(ob,0,15,pH)O(Tw,apJ,apA)O(Tx,Tw,api)O(Ty,Tx,apr)O(Tz,Ty,i5)N(pI,Tz)Y(ob,0,16,pI)O(TA,aqh,aqq)O(TB,TA,ap0)O(TC,TB,ap9)O(TD,TC,i6)N(pJ,TD)Y(ob,0,17,pJ)O(TE,aq8,aqZ)O(TF,TE,aqH)O(TG,TF,aqQ)O(TH,TG,i8)N(pK,TH)Y(ob,0,18,pK)O(TI,ary,arz)O(TJ,TI,aro)O(TK,TJ,arx)O(TL,TK,i9)N(pL,TL)Y(ob,0,19,pL)\
O(TQ,afs,afr)O(TR,TQ,afp)O(TS,TR,afq)O(TT,TS,h6)N(pN,TT)Y(ob,0,20,pN)O(TU,afv,afw)O(TV,TU,aft)O(TW,TV,afu)O(TX,TW,h7)N(pO,TX)Y(ob,0,21,pO)O(TY,afB,afA)O(TZ,TY,afy)O(T0,TZ,afz)O(T1,T0,h8)N(pP,T1)Y(ob,0,22,pP)O(T2,afE,afF)O(T3,T2,afC)O(T4,T3,afD)O(T5,T4,h9)N(pQ,T5)Y(ob,0,23,pQ)O(T6,afK,afJ)O(T7,T6,afH)O(T8,T7,afI)O(T9,T8,h_)N(pR,T9)Y(ob,0,24,pR)O(T_,afN,afO)O(Ua,T_,afL)O(Ub,Ua,afM)O(Uc,Ub,ia)N(pS,Uc)Y(ob,0,25,pS)O(Ud,afT,afS)O(Ue,Ud,afQ)O(Uf,Ue,afR)O(Ug,Uf,ib)N(pT,Ug)Y(ob,0,26,pT)O(Uh,afW,afX)O(Ui,Uh,afU)O(Uj,Ui,afV)O(Uk,Uj,ic)N(pU,Uk)Y(ob,0,27,pU)O(Ul,af1,af0)O(Um,Ul,afY)O(Un,Um,afZ)O(Uo,Un,ig)N(pV,Uo)Y(ob,0,28,pV)O(Up,af4,af5)O(Uq,Up,af2)O(Ur,Uq,af3)O(Us,Ur,ih)N(pW,Us)Y(ob,0,29,pW)O(Ux,af_,af9)O(Uy,Ux,af7)O(Uz,Uy,af8)O(UA,Uz,ii)\
N(pY,UA)Y(ob,0,30,pY)O(UB,agc,agd)O(UC,UB,aga)O(UD,UC,agb)O(UE,UD,ij)N(pZ,UE)Y(ob,0,31,pZ)O(U8,agi,agh)O(U9,U8,agf)O(U_,U9,agg)O(Va,U_,ik)N(qa,Va)Y(ob,1,0,qa)O(VP,agl,agm)O(VQ,VP,agj)O(VR,VQ,agk)O(VS,VR,il)N(qb,VS)Y(ob,1,1,qb)O(Ww,agr,agq)O(Wx,Ww,ago)O(Wy,Wx,agp)O(Wz,Wy,im)N(qm,Wz)Y(ob,1,2,qm)O(WI,agu,agv)O(WJ,WI,ags)O(WK,WJ,agt)O(WL,WK,io)N(qx,WL)Y(ob,1,3,qx)O(WM,agA,agz)O(WN,WM,agx)O(WO,WN,agy)O(WP,WO,ip)N(qA,WP)Y(ob,1,4,qA)O(WQ,agD,agE)O(WR,WQ,agB)O(WS,WR,agC)O(WT,WS,iq)N(qB,WT)Y(ob,1,5,qB)O(WU,agI,agH)O(WV,WU,agF)O(WW,WV,agG)O(WX,WW,is)N(qC,WX)Y(ob,1,6,qC)O(WY,agL,agM)O(WZ,WY,agJ)O(W0,WZ,agK)O(W1,W0,it)N(qD,W1)Y(ob,1,7,qD)O(W2,agS,agR)O(W3,W2,agP)O(W4,W3,agQ)O(W5,W4,iu)N(qE,W5)Y(ob,1,8,qE)O(W6,agV,agW)O(W7,W6,agT)\
O(W8,W7,agU)O(W9,W8,iv)N(qF,W9)Y(ob,1,9,qF)O(Vb,ag1,ag0)O(Vc,Vb,agY)O(Vd,Vc,agZ)O(Ve,Vd,iw)N(qc,Ve)Y(ob,1,10,qc)O(Vf,ag4,ag5)O(Vg,Vf,ag2)O(Vh,Vg,ag3)O(Vi,Vh,ix)N(qd,Vi)Y(ob,1,11,qd)O(Vj,ag_,ag9)O(Vk,Vj,ag7)O(Vl,Vk,ag8)O(Vm,Vl,iy)N(qe,Vm)Y(ob,1,12,qe)O(Vn,ahc,ahd)O(Vo,Vn,aha)O(Vp,Vo,ahb)O(Vq,Vp,iz)N(qf,Vq)Y(ob,1,13,qf)O(Vr,ahi,ahh)O(Vs,Vr,ahf)O(Vt,Vs,ahg)O(Vu,Vt,iA)N(qg,Vu)Y(ob,1,14,qg)O(Vv,ahl,ahm)O(Vw,Vv,ahj)O(Vx,Vw,ahk)O(Vy,Vx,iB)N(qh,Vy)Y(ob,1,15,qh)O(Vz,ahq,ahp)O(VA,Vz,ahn)O(VB,VA,aho)O(VC,VB,iD)N(qi,VC)Y(ob,1,16,qi)O(VD,aht,ahu)O(VE,VD,ahr)O(VF,VE,ahs)O(VG,VF,iE)N(qj,VG)Y(ob,1,17,qj)O(VH,ahz,ahy)O(VI,VH,ahw)O(VJ,VI,ahx)O(VK,VJ,iF)N(qk,VK)Y(ob,1,18,qk)O(VL,ahC,ahD)O(VM,VL,ahA)O(VN,VM,ahB)O(VO,VN,iG)N(ql,VO)Y(ob,1,19,ql)\
O(VT,ahI,ahH)O(VU,VT,ahF)O(VV,VU,ahG)O(VW,VV,iH)N(qn,VW)Y(ob,1,20,qn)O(VX,ahL,ahM)O(VY,VX,ahJ)O(VZ,VY,ahK)O(V0,VZ,iI)N(qo,V0)Y(ob,1,21,qo)O(V1,ahR,ahQ)O(V2,V1,ahO)O(V3,V2,ahP)O(V4,V3,iJ)N(qp,V4)Y(ob,1,22,qp)O(V5,ahU,ahV)O(V6,V5,ahS)O(V7,V6,ahT)O(V8,V7,iK)N(qq,V8)Y(ob,1,23,qq)O(V9,ah0,ahZ)O(V_,V9,ahX)O(Wa,V_,ahY)O(Wb,Wa,iL)N(qr,Wb)Y(ob,1,24,qr)O(Wc,ah3,ah4)O(Wd,Wc,ah1)O(We,Wd,ah2)O(Wf,We,iM)N(qs,Wf)Y(ob,1,25,qs)O(Wg,ah8,ah7)O(Wh,Wg,ah5)O(Wi,Wh,ah6)O(Wj,Wi,iO)N(qt,Wj)Y(ob,1,26,qt)O(Wk,aia,aib)O(Wl,Wk,ah9)O(Wm,Wl,ah_)O(Wn,Wm,iP)N(qu,Wn)Y(ob,1,27,qu)O(Wo,aih,aig)O(Wp,Wo,aie)O(Wq,Wp,aif)O(Wr,Wq,iQ)N(qv,Wr)Y(ob,1,28,qv)O(Ws,aik,ail)O(Wt,Ws,aii)O(Wu,Wt,aij)O(Wv,Wu,iR)N(qw,Wv)Y(ob,1,29,qw)O(WA,aiq,aip)O(WB,WA,ain)O(WC,WB,aio)O(WD,WC,iS)\
N(qy,WD)Y(ob,1,30,qy)O(WE,ait,aiu)O(WF,WE,air)O(WG,WF,ais)O(WH,WG,iT)N(qz,WH)Y(ob,1,31,qz)O(W_,aiz,aiy)O(Xa,W_,aiw)O(Xb,Xa,aix)O(Xc,Xb,iW)N(qG,Xc)Y(ob,2,0,qG)O(XU,aiC,aiD)O(XV,XU,aiA)O(XW,XV,aiB)O(XX,XW,i7)N(qH,XX)Y(ob,2,1,qH)O(YD,aiI,aiH)O(YE,YD,aiF)O(YF,YE,aiG)O(YG,YF,ie)N(qS,YG)Y(ob,2,2,qS)O(YP,aiL,aiM)O(YQ,YP,aiJ)O(YR,YQ,aiK)O(YS,YR,ir)N(q3,YS)Y(ob,2,3,q3)O(YT,aiQ,aiP)O(YU,YT,aiN)O(YV,YU,aiO)O(YW,YV,iC)N(q6,YW)Y(ob,2,4,q6)O(YX,aiT,aiU)O(YY,YX,aiR)O(YZ,YY,aiS)O(Y0,YZ,iN)N(q7,Y0)Y(ob,2,5,q7)O(Y1,aiZ,aiY)O(Y2,Y1,aiW)O(Y3,Y2,aiX)O(Y4,Y3,iU)N(q8,Y4)Y(ob,2,6,q8)O(Y5,ai2,ai3)O(Y6,Y5,ai0)O(Y7,Y6,ai1)O(Y8,Y7,iV)N(q9,Y8)Y(ob,2,7,q9)O(Y9,ai8,ai7)O(Y_,Y9,ai5)O(Za,Y_,ai6)O(Zb,Za,iX)N(q_,Zb)Y(ob,2,8,q_)O(Zc,aja,ajb)O(Zd,Zc,ai9)\
O(Ze,Zd,ai_)O(Zf,Ze,iY)N(ra,Zf)Y(ob,2,9,ra)O(Xd,ajg,ajf)O(Xe,Xd,ajd)O(Xf,Xe,aje)O(Xg,Xf,iZ)N(qI,Xg)Y(ob,2,10,qI)O(Xi,ajj,ajk)O(Xj,Xi,ajh)O(Xk,Xj,aji)O(Xm,Xk,i0)N(qJ,Xm)Y(ob,2,11,qJ)O(Xn,ajp,ajo)O(Xo,Xn,ajm)O(Xp,Xo,ajn)O(Xq,Xp,i1)N(qK,Xq)Y(ob,2,12,qK)O(Xr,ajs,ajt)O(Xs,Xr,ajq)O(Xt,Xs,ajr)O(Xu,Xt,i2)N(qL,Xu)Y(ob,2,13,qL)O(Xw,ajx,ajw)O(Xx,Xw,aju)O(Xy,Xx,ajv)O(Xz,Xy,i3)N(qM,Xz)Y(ob,2,14,qM)O(XA,ajA,ajB)O(XB,XA,ajy)O(XC,XB,ajz)O(XD,XC,i4)N(qN,XD)Y(ob,2,15,qN)O(XE,ajG,ajF)O(XF,XE,ajD)O(XG,XF,ajE)O(XH,XG,i5)N(qO,XH)Y(ob,2,16,qO)O(XI,ajJ,ajK)O(XJ,XI,ajH)O(XK,XJ,ajI)O(XL,XK,i6)N(qP,XL)Y(ob,2,17,qP)O(XM,ajP,ajO)O(XN,XM,ajM)O(XO,XN,ajN)O(XP,XO,i8)N(qQ,XP)Y(ob,2,18,qQ)O(XQ,ajS,ajT)O(XR,XQ,ajQ)O(XS,XR,ajR)O(XT,XS,i9)N(qR,XT)Y(ob,2,19,qR)\
O(XY,ajY,ajX)O(XZ,XY,ajV)O(X0,XZ,ajW)O(X1,X0,h6)N(qT,X1)Y(ob,2,20,qT)O(X2,aj1,aj2)O(X3,X2,ajZ)O(X4,X3,aj0)O(X5,X4,h7)N(qU,X5)Y(ob,2,21,qU)O(X6,aj7,aj6)O(X7,X6,aj4)O(X8,X7,aj5)O(X9,X8,h8)N(qV,X9)Y(ob,2,22,qV)O(X_,aj_,aka)O(Ya,X_,aj8)O(Yb,Ya,aj9)O(Yc,Yb,h9)N(qW,Yc)Y(ob,2,23,qW)O(Yd,ake,akd)O(Ye,Yd,akb)O(Yf,Ye,akc)O(Yg,Yf,h_)N(qX,Yg)Y(ob,2,24,qX)O(Yi,akh,aki)O(Yj,Yi,akf)O(Yk,Yj,akg)O(Ym,Yk,ia)N(qY,Ym)Y(ob,2,25,qY)O(Yn,akn,akm)O(Yo,Yn,akk)O(Yp,Yo,akl)O(Yq,Yp,ib)N(qZ,Yq)Y(ob,2,26,qZ)O(Yr,akq,akr)O(Ys,Yr,ako)O(Yt,Ys,akp)O(Yu,Yt,ic)N(q0,Yu)Y(ob,2,27,q0)O(Yv,akw,akv)O(Yw,Yv,akt)O(Yx,Yw,aku)O(Yy,Yx,ig)N(q1,Yy)Y(ob,2,28,q1)O(Yz,akz,akA)O(YA,Yz,akx)O(YB,YA,aky)O(YC,YB,ih)N(q2,YC)Y(ob,2,29,q2)O(YH,akF,akE)O(YI,YH,akC)O(YJ,YI,akD)O(YK,YJ,ii)\
N(q4,YK)Y(ob,2,30,q4)O(YL,akI,akJ)O(YM,YL,akG)O(YN,YM,akH)O(YO,YN,ij)N(q5,YO)Y(ob,2,31,q5)O(Zg,akO,akN)O(Zh,Zg,akL)O(Zi,Zh,akM)O(Zj,Zi,ik)N(rd,Zj)Y(ob,3,0,rd)O(ZY,akR,akS)O(ZZ,ZY,akP)O(Z0,ZZ,akQ)O(Z1,Z0,il)N(re,Z1)Y(ob,3,1,re)O(aaF,akW,akV)O(aaG,aaF,akT)O(aaH,aaG,akU)O(aaI,aaH,im)N(rp,aaI)Y(ob,3,2,rp)O(aaR,akZ,ak0)O(aaS,aaR,akX)O(aaT,aaS,akY)O(aaU,aaT,io)N(rA,aaU)Y(ob,3,3,rA)O(aaV,ak6,ak5)O(aaW,aaV,ak3)O(aaX,aaW,ak4)O(aaY,aaX,ip)N(rD,aaY)Y(ob,3,4,rD)O(aaZ,ak9,ak_)O(aa0,aaZ,ak7)O(aa1,aa0,ak8)O(aa2,aa1,iq)N(rE,aa2)Y(ob,3,5,rE)O(aa3,ale,ald)O(aa4,aa3,alb)O(aa5,aa4,alc)O(aa6,aa5,is)N(rF,aa6)Y(ob,3,6,rF)O(aa7,alh,ali)O(aa8,aa7,alf)O(aa9,aa8,alg)O(aa_,aa9,it)N(rG,aa_)Y(ob,3,7,rG)O(aba,alo,aln)O(abb,aba,alk)O(abc,abb,alm)O(abd,abc,iu)N(rH,abd)Y(ob,3,8,rH)O(abe,alr,als)O(abf,abe,alp)\
O(abg,abf,alq)O(abh,abg,iv)N(rI,abh)Y(ob,3,9,rI)O(Zk,alx,alw)O(Zl,Zk,alu)O(Zm,Zl,alv)O(Zn,Zm,iw)N(rf,Zn)Y(ob,3,10,rf)O(Zo,alA,alB)O(Zp,Zo,aly)O(Zq,Zp,alz)O(Zr,Zq,ix)N(rg,Zr)Y(ob,3,11,rg)O(Zs,alF,alE)O(Zt,Zs,alC)O(Zu,Zt,alD)O(Zv,Zu,iy)N(rh,Zv)Y(ob,3,12,rh)O(Zw,alI,alJ)O(Zx,Zw,alG)O(Zy,Zx,alH)O(Zz,Zy,iz)N(ri,Zz)Y(ob,3,13,ri)O(ZA,alO,alN)O(ZB,ZA,alL)O(ZC,ZB,alM)O(ZD,ZC,iA)N(rj,ZD)Y(ob,3,14,rj)O(ZE,alR,alS)O(ZF,ZE,alP)O(ZG,ZF,alQ)O(ZH,ZG,iB)N(rk,ZH)Y(ob,3,15,rk)O(ZI,alX,alW)O(ZJ,ZI,alU)O(ZK,ZJ,alV)O(ZL,ZK,iD)N(rl,ZL)Y(ob,3,16,rl)O(ZM,al0,al1)O(ZN,ZM,alY)O(ZO,ZN,alZ)O(ZP,ZO,iE)N(rm,ZP)Y(ob,3,17,rm)O(ZQ,al6,al5)O(ZR,ZQ,al3)O(ZS,ZR,al4)O(ZT,ZS,iF)N(rn,ZT)Y(ob,3,18,rn)O(ZU,al9,al_)O(ZV,ZU,al7)O(ZW,ZV,al8)O(ZX,ZW,iG)N(ro,ZX)Y(ob,3,19,ro)\
O(Z2,ame,amd)O(Z3,Z2,amb)O(Z4,Z3,amc)O(Z5,Z4,iH)N(rq,Z5)Y(ob,3,20,rq)O(Z6,amh,ami)O(Z7,Z6,amf)O(Z8,Z7,amg)O(Z9,Z8,iI)N(rr,Z9)Y(ob,3,21,rr)O(Z_,amm,aml)O(aaa,Z_,amj)O(aab,aaa,amk)O(aac,aab,iJ)N(rs,aac)Y(ob,3,22,rs)O(aad,amp,amq)O(aae,aad,amn)O(aaf,aae,amo)O(aag,aaf,iK)N(rt,aag)Y(ob,3,23,rt)O(aah,amw,amv)O(aai,aah,amt)O(aaj,aai,amu)O(aak,aaj,iL)N(ru,aak)Y(ob,3,24,ru)O(aal,amz,amA)O(aam,aal,amx)O(aan,aam,amy)O(aao,aan,iM)N(rv,aao)Y(ob,3,25,rv)O(aap,amF,amE)O(aaq,aap,amC)O(aar,aaq,amD)O(aas,aar,iO)N(rw,aas)Y(ob,3,26,rw)O(aat,amI,amJ)O(aau,aat,amG)O(aav,aau,amH)O(aaw,aav,iP)N(rx,aaw)Y(ob,3,27,rx)O(aax,amO,amN)O(aay,aax,amL)O(aaz,aay,amM)O(aaA,aaz,iQ)N(ry,aaA)Y(ob,3,28,ry)O(aaB,amR,amS)O(aaC,aaB,amP)O(aaD,aaC,amQ)O(aaE,aaD,iR)N(rz,aaE)Y(ob,3,29,rz)O(aaJ,amX,amW)O(aaK,aaJ,amU)O(aaL,aaK,amV)O(aaM,aaL,iS)\
N(rB,aaM)Y(ob,3,30,rB)O(aaN,am0,am1)O(aaO,aaN,amY)O(aaP,aaO,amZ)O(aaQ,aaP,iT)N(rC,aaQ)Y(ob,3,31,rC)O(abi,am5,am4)O(abj,abi,am2)O(abk,abj,am3)O(abl,abk,iW)N(rJ,abl)Y(ob,4,0,rJ)O(ab0,am8,am9)O(ab1,ab0,am6)O(ab2,ab1,am7)O(ab3,ab2,i7)N(rK,ab3)Y(ob,4,1,rK)O(acH,ane,anc)O(acI,acH,ana)O(acJ,acI,anb)O(acK,acJ,ie)N(rV,acK)Y(ob,4,2,rV)O(acT,anh,ani)O(acU,acT,anf)O(acV,acU,ang)O(acW,acV,ir)N(r7,acW)Y(ob,4,3,r7)O(acX,ann,anm)O(acY,acX,ank)O(acZ,acY,anl)O(ac0,acZ,iC)N(sb,ac0)Y(ob,4,4,sb)O(ac1,anq,anr)O(ac2,ac1,ano)O(ac3,ac2,anp)O(ac4,ac3,iN)N(sc,ac4)Y(ob,4,5,sc)O(ac5,anw,anv)O(ac6,ac5,ant)O(ac7,ac6,anu)O(ac8,ac7,iU)N(sd,ac8)Y(ob,4,6,sd)O(ac9,anz,anA)O(ac_,ac9,anx)O(ada,ac_,any)O(adb,ada,iV)N(se,adb)Y(ob,4,7,se)O(adc,anF,anE)O(add,adc,anC)O(ade,add,anD)O(adf,ade,iX)N(sf,adf)Y(ob,4,8,sf)O(adg,anI,anJ)O(adh,adg,anG)\
O(adi,adh,anH)O(adj,adi,iY)N(sg,adj)Y(ob,4,9,sg)O(abm,anN,anM)O(abn,abm,anK)O(abo,abn,anL)O(abp,abo,iZ)N(rL,abp)Y(ob,4,10,rL)O(abq,anQ,anR)O(abr,abq,anO)O(abs,abr,anP)O(abt,abs,i0)N(rM,abt)Y(ob,4,11,rM)O(abu,anX,anW)O(abv,abu,anU)O(abw,abv,anV)O(abx,abw,i1)N(rN,abx)Y(ob,4,12,rN)O(aby,an0,an1)O(abz,aby,anY)O(abA,abz,anZ)O(abB,abA,i2)N(rO,abB)Y(ob,4,13,rO)O(abC,an6,an5)O(abD,abC,an3)O(abE,abD,an4)O(abF,abE,i3)N(rP,abF)Y(ob,4,14,rP)O(abG,an9,an_)O(abH,abG,an7)O(abI,abH,an8)O(abJ,abI,i4)N(rQ,abJ)Y(ob,4,15,rQ)O(abK,aoe,aod)O(abL,abK,aob)O(abM,abL,aoc)O(abN,abM,i5)N(rR,abN)Y(ob,4,16,rR)O(abO,aoh,aoi)O(abP,abO,aof)O(abQ,abP,aog)O(abR,abQ,i6)N(rS,abR)Y(ob,4,17,rS)O(abS,aon,aom)O(abT,abS,aok)O(abU,abT,aol)O(abV,abU,i8)N(rT,abV)Y(ob,4,18,rT)O(abW,aoq,aor)O(abX,abW,aoo)O(abY,abX,aop)O(abZ,abY,i9)N(rU,abZ)Y(ob,4,19,rU)\
O(ab4,aov,aou)O(ab5,ab4,aos)O(ab6,ab5,aot)O(ab7,ab6,h6)N(rW,ab7)Y(ob,4,20,rW)O(ab8,aoy,aoz)O(ab9,ab8,aow)O(ab_,ab9,aox)O(aca,ab_,h7)N(rX,aca)Y(ob,4,21,rX)O(acb,aoE,aoD)O(acc,acb,aoB)O(acd,acc,aoC)O(ace,acd,h8)N(rY,ace)Y(ob,4,22,rY)O(acf,aoH,aoI)O(acg,acf,aoF)O(ach,acg,aoG)O(aci,ach,h9)N(rZ,aci)Y(ob,4,23,rZ)O(acj,aoN,aoM)O(ack,acj,aoK)O(acl,ack,aoL)O(acm,acl,h_)N(r1,acm)Y(ob,4,24,r1)O(acn,aoQ,aoR)O(aco,acn,aoO)O(acp,aco,aoP)O(acq,acp,ia)N(r2,acq)Y(ob,4,25,r2)O(acr,aoW,aoV)O(acs,acr,aoT)O(act,acs,aoU)O(acu,act,ib)N(r3,acu)Y(ob,4,26,r3)O(acv,aoZ,ao0)O(acw,acv,aoX)O(acx,acw,aoY)O(acy,acx,ic)N(r4,acy)Y(ob,4,27,r4)O(acz,ao5,ao4)O(acA,acz,ao2)O(acB,acA,ao3)O(acC,acB,ig)N(r5,acC)Y(ob,4,28,r5)O(acD,ao8,ao9)O(acE,acD,ao6)O(acF,acE,ao7)O(acG,acF,ih)N(r6,acG)Y(ob,4,29,r6)O(acL,apc,apb)O(acM,acL,ao_)O(acN,acM,apa)O(acO,acN,ii)\
N(r_,acO)Y(ob,4,30,r_)O(acP,apf,apg)O(acQ,acP,apd)O(acR,acQ,ape)O(acS,acR,ij)N(sa,acS)Y(ob,4,31,sa)O(adk,apm,apl)O(adl,adk,apj)O(adm,adl,apk)O(adn,adm,ik)N(sh,adn)Y(ob,5,0,sh)O(ad2,app,apq)O(ad3,ad2,apn)O(ad4,ad3,apo)O(ad5,ad4,il)N(si,ad5)Y(ob,5,1,si)O(aeJ,apv,apu)O(aeK,aeJ,aps)O(aeL,aeK,apt)O(aeM,aeL,im)N(su,aeM)Y(ob,5,2,su)O(aeV,apy,apz)O(aeW,aeV,apw)O(aeX,aeW,apx)O(aeY,aeX,io)N(sG,aeY)Y(ob,5,3,sG)O(aeZ,apE,apD)O(ae0,aeZ,apB)O(ae1,ae0,apC)O(ae2,ae1,ip)N(sJ,ae2)Y(ob,5,4,sJ)O(ae3,apH,apI)O(ae4,ae3,apF)O(ae5,ae4,apG)O(ae6,ae5,iq)N(sK,ae6)Y(ob,5,5,sK)O(ae7,apN,apM)O(ae8,ae7,apK)O(ae9,ae8,apL)O(ae_,ae9,is)N(sL,ae_)Y(ob,5,6,sL)O(afa,apQ,apR)O(afb,afa,apO)O(afc,afb,apP)O(afd,afc,it)N(sM,afd)Y(ob,5,7,sM)O(afe,apV,apU)O(aff,afe,apS)O(afg,aff,apT)O(afh,afg,iu)N(sN,afh)Y(ob,5,8,sN)O(afi,apY,apZ)O(afj,afi,apW)\
O(afk,afj,apX)O(afl,afk,iv)N(sO,afl)Y(ob,5,9,sO)O(ado,ap4,ap3)O(adp,ado,ap1)O(adq,adp,ap2)O(adr,adq,iw)N(sj,adr)Y(ob,5,10,sj)O(ads,ap7,ap8)O(adt,ads,ap5)O(adu,adt,ap6)O(adv,adu,ix)N(sk,adv)Y(ob,5,11,sk)O(adw,aqc,aqb)O(adx,adw,ap_)O(ady,adx,aqa)O(adz,ady,iy)N(sl,adz)Y(ob,5,12,sl)O(adA,aqf,aqg)O(adB,adA,aqd)O(adC,adB,aqe)O(adD,adC,iz)N(sn,adD)Y(ob,5,13,sn)O(adE,aql,aqk)O(adF,adE,aqi)O(adG,adF,aqj)O(adH,adG,iA)N(so,adH)Y(ob,5,14,so)O(adI,aqo,aqp)O(adJ,adI,aqm)O(adK,adJ,aqn)O(adL,adK,iB)N(sp,adL)Y(ob,5,15,sp)O(adM,aqu,aqt)O(adN,adM,aqr)O(adO,adN,aqs)O(adP,adO,iD)N(sq,adP)Y(ob,5,16,sq)O(adQ,aqx,aqy)O(adR,adQ,aqv)O(adS,adR,aqw)O(adT,adS,iE)N(sr,adT)Y(ob,5,17,sr)O(adU,aqC,aqB)O(adV,adU,aqz)O(adW,adV,aqA)O(adX,adW,iF)N(ss,adX)Y(ob,5,18,ss)O(adY,aqF,aqG)O(adZ,adY,aqD)O(ad0,adZ,aqE)O(ad1,ad0,iG)N(st,ad1)Y(ob,5,19,st)\
O(ad6,aqL,aqK)O(ad7,ad6,aqI)O(ad8,ad7,aqJ)O(ad9,ad8,iH)N(sw,ad9)Y(ob,5,20,sw)O(ad_,aqO,aqP)O(aea,ad_,aqM)O(aeb,aea,aqN)O(aec,aeb,iI)N(sx,aec)Y(ob,5,21,sx)O(aed,aqU,aqT)O(aee,aed,aqR)O(aef,aee,aqS)O(aeg,aef,iJ)N(sy,aeg)Y(ob,5,22,sy)O(aeh,aqX,aqY)O(aei,aeh,aqV)O(aej,aei,aqW)O(aek,aej,iK)N(sz,aek)Y(ob,5,23,sz)O(ael,aq3,aq2)O(aem,ael,aq0)O(aen,aem,aq1)O(aeo,aen,iL)N(sA,aeo)Y(ob,5,24,sA)O(aep,aq6,aq7)O(aeq,aep,aq4)O(aer,aeq,aq5)O(aes,aer,iM)N(sB,aes)Y(ob,5,25,sB)O(aet,arb,ara)O(aeu,aet,aq9)O(aev,aeu,aq_)O(aew,aev,iO)N(sC,aew)Y(ob,5,26,sC)O(aex,are,arf)O(aey,aex,arc)O(aez,aey,ard)O(aeA,aez,iP)N(sD,aeA)Y(ob,5,27,sD)O(aeB,arj,ari)O(aeC,aeB,arg)O(aeD,aeC,arh)O(aeE,aeD,iQ)N(sE,aeE)Y(ob,5,28,sE)O(aeF,arm,arn)O(aeG,aeF,ark)O(aeH,aeG,arl)O(aeI,aeH,iR)N(sF,aeI)Y(ob,5,29,sF)O(aeN,ars,arr)O(aeO,aeN,arp)O(aeP,aeO,arq)O(aeQ,aeP,iS)\
N(sH,aeQ)Y(ob,5,30,sH)O(aeR,arv,arw)O(aeS,aeR,art)O(aeT,aeS,aru)O(aeU,aeT,iT)N(sI,aeU)Y(ob,5,31,sI)O(P1,pA,pB)O(P2,pM,pX)O(P9,p4,p5)O(P_,p6,p7)O(Qa,p9,p_)O(Qb,pC,pD)O(Qc,pE,pF)O(Qd,pG,pH)O(Qe,pI,pJ)O(Qf,pK,pL)O(P3,pN,pO)O(P4,pP,pQ)O(P5,pR,pS)O(P6,pT,pU)O(P7,pV,pW)O(P8,pY,pZ)O(Qg,P1,P2)O(Qh,P9,P_)O(Qi,Qa,Qb)O(Qj,Qc,Qd)O(Qk,Qe,Qf)O(Ql,P3,P4)O(Qm,P5,P6)O(Qn,P7,P8)O(Qo,Qg,Qh)O(Qp,Qi,Qj)O(Qq,Qk,Ql)O(Qr,Qm,Qn)O(Qs,Qo,Qp)O(Qt,Qq,Qr)O(Qu,Qs,Qt)_M(oa,0,Qu)O(Qv,qa,qb)O(Qw,qm,qx)O(QD,qA,qB)O(QE,qC,qD)O(QF,qE,qF)O(QG,qc,qd)O(QH,qe,qf)O(QI,qg,qh)O(QJ,qi,qj)O(QK,qk,ql)O(Qx,qn,qo)O(Qy,qp,qq)O(Qz,qr,qs)O(QA,qt,qu)O(QB,qv,qw)O(QC,qy,qz)O(QL,Qv,Qw)O(QM,QD,QE)O(QN,QF,QG)O(QO,QH,QI)O(QP,QJ,QK)O(QQ,Qx,Qy)O(QR,Qz,QA)O(QS,QB,QC)\
O(QT,QL,QM)O(QU,QN,QO)O(QV,QP,QQ)O(QW,QR,QS)O(QX,QT,QU)O(QY,QV,QW)O(QZ,QX,QY)_M(oa,1,QZ)O(Q0,qG,qH)O(Q1,qS,q3)O(Q8,q6,q7)O(Q9,q8,q9)O(Q_,q_,ra)O(Ra,qI,qJ)O(Rb,qK,qL)O(Rc,qM,qN)O(Rd,qO,qP)O(Re,qQ,qR)O(Q2,qT,qU)O(Q3,qV,qW)O(Q4,qX,qY)O(Q5,qZ,q0)O(Q6,q1,q2)O(Q7,q4,q5)O(Rf,Q0,Q1)O(Rg,Q8,Q9)O(Rh,Q_,Ra)O(Ri,Rb,Rc)O(Rj,Rd,Re)O(Rk,Q2,Q3)O(Rl,Q4,Q5)O(Rm,Q6,Q7)O(Rn,Rf,Rg)O(Ro,Rh,Ri)O(Rp,Rj,Rk)O(Rq,Rl,Rm)O(Rr,Rn,Ro)O(Rs,Rp,Rq)O(Rt,Rr,Rs)_M(oa,2,Rt)O(Ru,rd,re)O(Rv,rp,rA)O(RC,rD,rE)O(RD,rF,rG)O(RE,rH,rI)O(RF,rf,rg)O(RG,rh,ri)O(RH,rj,rk)O(RI,rl,rm)O(RJ,rn,ro)O(Rw,rq,rr)O(Rx,rs,rt)O(Ry,ru,rv)O(Rz,rw,rx)O(RA,ry,rz)O(RB,rB,rC)O(RK,Ru,Rv)O(RL,RC,RD)O(RM,RE,RF)O(RN,RG,RH)O(RO,RI,RJ)O(RP,Rw,Rx)O(RQ,Ry,Rz)O(RR,RA,RB)\
O(RS,RK,RL)O(RT,RM,RN)O(RU,RO,RP)O(RV,RQ,RR)O(RW,RS,RT)O(RX,RU,RV)O(RY,RW,RX)_M(oa,3,RY)O(RZ,rJ,rK)O(R6,rV,r7)O(Sc,sb,sc)O(Sd,sd,se)O(Se,sf,sg)O(Sf,rL,rM)O(Sg,rN,rO)O(Sh,rP,rQ)O(Si,rR,rS)O(Sj,rT,rU)O(R7,rW,rX)O(R8,rY,rZ)O(R9,r1,r2)O(R_,r3,r4)O(Sa,r5,r6)O(Sb,r_,sa)O(Sk,RZ,R6)O(Sl,Sc,Sd)O(Sm,Se,Sf)O(Sn,Sg,Sh)O(So,Si,Sj)O(Sp,R7,R8)O(Sq,R9,R_)O(Sr,Sa,Sb)O(Ss,Sk,Sl)O(St,Sm,Sn)O(Su,So,Sp)O(Sv,Sq,Sr)O(Sw,Ss,St)O(Sx,Su,Sv)O(Sy,Sw,Sx)_M(oa,4,Sy)O(Sz,sh,si)O(SA,su,sG)O(SI,sJ,sK)O(SJ,sL,sM)O(SK,sN,sO)O(SL,sj,sk)O(SM,sl,sn)O(SN,so,sp)O(SO,sq,sr)O(SP,ss,st)O(SB,sw,sx)O(SC,sy,sz)O(SD,sA,sB)O(SE,sC,sD)O(SF,sE,sF)O(SG,sH,sI)O(SQ,Sz,SA)O(SR,SI,SJ)O(SS,SK,SL)O(ST,SM,SN)O(SU,SO,SP)O(SV,SB,SC)O(SW,SD,SE)O(SX,SF,SG)\
O(SY,SQ,SR)O(SZ,SS,ST)O(S0,SU,SV)O(S1,SW,SX)O(S2,SY,SZ)O(S3,S0,S1)O(S4,S2,S3)_M(oa,5,S4)\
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
X(ds,j,ab)X(i4,d,ag)X(aO,k,l)X(bb,ag,ai)X(aq,h,i)X(ar,h,ai)X(av,i,j)X(ul,n,o)X(uJ,g,S)X(avn,e,w)X(aW,i,k)X(ba,ab,ac)X(aBd,k,ac)X(aBg,g,k)X(lg,e,aa)X(cH,ad,ds)X(uD,i,ds)X(jB,ad,i4)X(aM,z,i4)X(aQ,aO,bb)X(aU,l,bb)X(aG,ad,bb)X(cb,x,aq)X(avw,x,ul)X(j1,ac,uJ)X(vk,z,uJ)X(avG,o,avn)X(fN,ul,aBd)X(fV,i,cH)X(az,e,jB)X(aw,ad,aM)X(as,ad,aQ)X(dS,av,cb)X(au,aW,cb)X(be,ag,avw)X(xZ,ds,vk)X(x0,S,avG)X(ay,d,az)X(f5,j1,aw)X(at,k,as)X(cX,k,be)X(dW,ad,be)X(dX,fN,be)X(ln,ai,x0)X(yd,z,x0)X(ct,jB,ay)X(ga,e,f5)X(gc,au,dX)X(lG,n,ln)X(yw,bb,yd)X(aBL,vk,gc)X(yT,fN,gc)X(gP,ab,aBL)X(AZ,ad,gP)X(A7,k,gP)X(i9,e,A7)X(dz,j,i9)X(uP,av,dz)X(avu,aw,uP)G(bX,k,l)G(hA,l,n)G(hF,l,aG)G(eM,jB,aa)A(oz,d,e)\
_I(hC,l,bb)H(oQ,i4,aa)H(dl,aO,aG)A(pv,aO,bb)X(aA,n,hF)X(zm,j,eM)X(bm,n,hC)X(nH,ab,oQ)X(aD,ab,eM)X(vw,e,eM)X(vR,n,bX)X(aE,eM,oQ)X(cT,l,hA)X(jz,e,oz)X(aN,l,aA)X(uK,i,aA)X(auy,ad,aA)X(jH,j,aA)X(jI,aA,bb)X(au8,aa,zm)X(jU,aa,nH)X(aJ,aa,aD)X(avO,ac,vw)X(ax,dl,vR)X(a_,pv,vR)X(dR,vw,cH)X(fW,i,aN)X(bj,j,aN)X(k_,j,uK)X(aK,ad,jI)X(aAX,l,jI)X(bw,bm,aU)X(la,oz,j1)X(x2,aG,ax)X(aBe,aQ,ax)X(aL,aO,ax)X(aBf,bb,ax)X(x3,j,ax)X(fX,aG,a_)X(cm,aE,a_)X(cU,bm,a_)X(cr,n,dR)X(a5,x,dR)X(dV,dl,dR)X(lj,z,dR)X(bf,w,dR)X(x9,ad,fW)X(aBi,bb,fW)X(bg,i,bj)X(bM,j,aK)X(x_,aG,bw)X(dY,aw,la)X(ll,jU,xZ)X(lp,i,x2)X(cs,av,aL)X(ye,a_,aL)X(bN,j,aL)X(aBl,i,fX)X(aBm,avO,cm)X(yf,fX,cU)X(cZ,d,cr)X(d0,l,cr)X(f8,i,cr)X(ls,aa,cr)\
X(yh,ad,cr)X(a6,d,a5)X(aR,aM,a5)X(bh,aa,a5)X(bx,ad,a5)X(f9,aE,a5)X(f_,i,dV)X(aBn,d,dV)X(aBo,aa,dV)X(aBp,ad,dV)X(d1,ad,lj)X(aBq,aa,lj)X(bO,i,bf)X(d2,aE,bf)X(yi,bj,ay)X(gb,fW,at)X(aB,aA,at)X(aBr,x9,at)X(aBs,i,x_)X(c1,cT,cX)X(aBt,aN,cX)X(ys,lg,ll)X(yt,i,ll)X(d5,hF,ln)X(yv,hA,yd)X(yx,aO,lp)X(aBw,ad,lp)X(yy,fX,ye)X(yz,ay,bN)X(lH,bb,aBm)X(aBx,i,yf)X(lJ,l,cZ)X(lK,aa,cZ)X(lL,bX,cZ)X(aBy,aE,cZ)X(d8,aa,d0)X(yB,ad,d0)X(aBz,aE,d0)X(d9,d,f8)X(yC,aE,f8)X(aBA,aE,ls)X(a7,i,a6)X(bk,aa,a6)X(aX,ad,a6)X(aI,aM,a6)X(gk,aE,a6)X(aC,aM,bh)X(gl,aE,bh)X(aBB,d,f_)X(aBD,ax,f_)X(yD,ad,f_)X(d_,d,d1)X(gm,i,d1)X(lM,aa,d1)X(by,d,bO)X(gn,d,d2)X(lN,i,d2)X(go,dY,ct)X(aBG,bb,gb)X(bQ,j,gb)X(aBH,bb,aB)X(yH,i,aB)X(bR,ct,aB)X(bS,j,c1)\
X(aBP,i,ys)X(yW,jz,yt)X(eb,d,d5)X(c_,hF,yv)X(ec,hC,yv)X(da,hC,yw)X(aB2,pv,yw)X(aB3,ad,yx)X(bz,ct,yy)X(yX,aa,lH)X(zb,aE,lJ)X(zc,aE,lK)X(aB6,i,lL)X(zd,cm,lL)X(ma,d,d8)X(mb,i,d8)X(aB7,aE,d8)X(gx,l,d9)X(zg,ad,d9)X(aB8,aE,d9)X(aB9,i,yC)X(bi,aa,a7)X(bA,ad,a7)X(aS,aM,a7)X(gy,aE,a7)X(gz,aE,bk)X(bB,aa,aX)X(aT,d,aC)X(aY,aw,aC)X(bC,dl,yD)X(cw,lG,d_)X(gA,i,d_)X(zh,aa,d_)X(aCa,ad,gm)X(cx,aC,gm)X(bl,i,by)X(mc,i,gn)X(zs,j,yH)X(zu,ad,bS)X(zN,lg,yW)X(zO,d,yW)X(ef,aw,eb)X(eg,aw,c_)X(zU,aU,c_)X(gT,d,ec)X(mI,d,da)X(aCN,aa,zb)X(Aa,i,zc)X(aCO,i,zd)X(mT,i,ma)X(Ab,aE,mb)X(Ac,d,gx)X(aCP,aE,gx)X(bc,d,bi)X(eh,aE,bi)X(bd,w,bC)X(aZ,x,bC)X(Ae,n,bC)X(ei,aa,cw)X(gW,cT,cw)X(gX,aa,gA)X(mV,aw,gA)X(Ak,aw,zh)X(aCS,f9,cx)\
X(Al,gl,cx)X(aCT,gk,cx)X(aCU,gz,cx)X(aCV,gy,cx)X(a4,ad,bl)X(aDm,i,zN)X(aDp,i,zO)X(eq,d,eg)X(er,hA,zU)X(es,aG,zU)X(hl,aE,Aa)X(aD5,aE,mT)X(aD6,aa,Ab)X(bn,aa,bc)X(bo,ad,bc)X(nT,aE,bc)X(dg,aw,eh)X(aD7,cx,eh)X(bp,i,bd)X(cB,d,bd)X(cC,lG,gX)X(nV,d,gX)X(Bn,aw,gX)X(nW,i,mV)X(aEe,gb,mV)X(aEh,i,Al)X(jh,aw,eq)X(eV,d,er)X(eW,d,es)X(tP,bX,hl)X(cF,ad,hl)X(eY,aE,bn)X(aP,aw,bo)X(du,d,dg)X(jk,aa,dg)X(eZ,i,dg)X(bH,aBg,bp)X(cG,aa,cC)X(e9,cT,cC)X(asA,ad,nV)X(tU,aK,Bn)X(dv,ct,nW)X(auj,cm,tP)X(cI,d,cF)X(fb,l,cF)X(uG,bX,cF)X(bI,n,cF)X(auk,cx,eY)X(aF,aa,aP)X(fc,aa,du)X(jD,i,du)X(jE,aa,eZ)X(cJ,i,bH)X(fd,cT,cG)X(ff,i,e9)X(jL,jz,dz)X(jQ,ad,cI)X(dD,bX,cI)X(uW,l,cI)X(fl,i,cI)X(fm,aa,fb)X(jR,i,fb)X(au9,aa,uG)X(aV,x,bI)\
X(a9,w,bI)X(jS,dl,bI)X(jT,i,fc)X(fn,lg,cJ)X(bJ,jz,cJ)X(avx,ct,jL)X(vg,yT,jL)X(avM,aE,jQ)X(dI,i,dD)X(j7,ad,dD)X(avN,aa,dD)X(avP,ax,dD)X(vo,l,fl)X(fu,n,fl)X(j8,i,fm)X(vp,d,fm)X(vq,l,jR)X(aH,aw,aV)X(bK,d,a9)X(vu,ad,jS)X(avX,aa,jS)X(j_,i,fn)X(ka,i,bJ)X(vE,ad,avx)X(awk,k,vg)X(kq,d,dI)X(kr,ad,dI)X(awH,aa,dI)X(vL,ax,dI)X(awI,ax,j7)X(awJ,cm,j7)X(bq,w,fu)X(vM,l,j8)X(awX,i,vu)X(ks,ct,ka)X(wa,ad,kq)X(axG,aa,kq)X(wb,aa,kr)X(axH,cm,kr)X(wc,d,vL)X(bs,ad,bq)X(ch,d,bq)X(dP,aa,ks)X(aym,cm,wa)X(wF,cm,wb)X(ayn,aa,wc)X(bt,i,bs)X(fM,aE,bs)X(fO,i,dP)X(azd,i,wF)X(ck,d,bt)X(kY,aE,bt)X(fR,d,fM)X(bu,i,ck)X(k5,i,fR)_I(hx,n,bX)A(hJ,av,gb)H(pu,uD,aD)H(hR,Ae,aA)A(dq,aw,gm)_I(Da,j,aK)H(oE,au8,ds)H(hz,fl,aA)A(di,aw,lM)\
A(oN,av,aBi)A(oO,fV,aJ)_I(oP,jQ,aN)G(bD,aM,asA)_I(hG,j,aAX)G(oU,cH,aD)_I(oV,cr,aN)G(bE,aM,lj)_I(oY,cH,aJ)_I(oZ,ls,aN)_I(bF,aM,aBq)H(pd,fV,aD)_I(pe,f8,aN)_I(bG,aM,aCa)A(pr,ds,zm)G(pt,yh,aA)_I(dm,aw,d1)_I(hQ,uD,aJ)G(pB,cI,aA)_I(dn,aw,nV)A(pG,av,yH)A(LS,cI,aN)_I(MH,j,aB)A(MS,yh,aN)A(NM,av,aBr)G(p7,f8,aA)_I(hZ,j,jI)G(qd,ls,aA)G(ow,cr,aA)G(oy,jQ,aA)_I(CN,fl,aN)_I(CT,Ae,aN)G(oA,cF,aA)H(eu,gX,aw)G(oB,vM,aA)H(cD,d_,aw)A(oC,d9,aN)A(bY,aM,mV)A(oD,lK,aN)A(bZ,aM,Ak)A(oF,cZ,aN)H(cE,aM,nW)A(oG,hl,aN)H(b_,aM,Bn)H(oH,vq,aA)A(ew,zh,aw)H(oI,zg,aA)A(dj,gA,aw)_I(DG,zg,aN)_I(DM,vq,aN)H(oJ,hl,aA)H(oK,cZ,aA)H(oL,lK,aA)H(oM,d9,aA)A(hB,vM,aN)A(Ek,cF,aN)A(dk,av,aBx)G(ex,fV,nH)H(oR,yC,bm)H(ey,Al,aw)_I(hD,j,yf)A(ez,cH,jU)H(hE,aBA,bm)H(eA,auk,aw)\
H(eB,cH,nH)H(oS,aB9,bm)G(eC,aEh,aw)_I(eD,fV,jU)H(oT,avM,bm)G(eE,aCS,aw)G(hH,Aa,bm)H(eF,aw,aCT)G(oW,aBy,bm)H(eG,aw,aD7)G(hI,zc,bm)A(eH,aw,aCV)G(oX,aB8,bm)A(eI,aw,aCU)A(eJ,av,lp)H(hK,yD,ax)_I(hL,j,x2)H(hM,vL,ax)H(hN,av,aB3)G(o0,j7,aL)G(eK,j,aBe)G(o2,wb,aL)G(o3,kr,aL)G(o4,aBD,aL)G(o5,aBp,ax)G(o6,avP,ax)H(hO,av,yx)H(HJ,dD,aL)G(o7,j,yy)H(HO,awH,aL)A(o9,av,aBw)G(o_,f_,ax)_I(eL,j,aBf)G(pa,aBo,ax)G(pb,dV,ax)G(pc,awI,ax)G(Ia,dI,aL)G(If,avN,aL)G(pf,jS,ax)G(pg,ayn,ax)H(ph,aB6,aL)H(pj,wa,aL)H(IB,lL,aL)H(pk,tP,aL)H(pl,wc,ax)H(pm,avX,ax)G(IU,au9,aL)G(IZ,kq,aL)H(pn,vu,ax)H(po,aBn,ax)H(pp,awX,ax)H(pq,aBB,ax)H(ps,axG,aL)H(Jp,uG,aL)A(eN,av,aBl)H(px,azd,a_)_I(hP,j,fX)H(py,axH,a_)H(pz,wF,a_)H(pA,awJ,a_)G(pC,auj,a_)G(pD,zd,a_)G(hS,aym,a_)G(pE,aCO,a_)\
A(hT,av,fW)G(hU,vp,aB)_I(hV,j,aN)G(pF,vo,aB)H(hW,av,aBG)H(pH,mb,aK)G(eO,j,auy)H(pI,d0,aK)H(pJ,d8,aK)H(pK,Ac,aK)H(pL,yB,aB)H(pM,uW,aB)H(hX,av,uK)G(Me,uW,aK)G(hY,j,aA)G(Mk,yB,aK)A(pN,av,x9)H(pO,Ac,aB)_I(dp,j,aBH)H(pP,d8,aB)H(pQ,d0,aB)H(pR,mb,aB)H(MI,vo,aK)H(MN,vp,aK)H(MT,fb,aB)H(pS,j8,aB)G(pT,gx,aK)G(pU,ma,aK)G(pV,lJ,aK)G(pW,mT,aK)G(pX,jR,aB)G(pY,fm,aB)H(Nt,fm,aK)H(Ny,jR,aK)G(pZ,mT,aB)G(p4,lJ,aB)G(p5,ma,aB)G(p6,gx,aB)G(p9,j8,aK)G(N0,fb,aK)H(dr,av,aBs)_I(p_,aD6,bw)G(eP,j,x_)_I(qa,aB7,bw)_I(qb,aBz,bw)_I(qc,Ab,bw)A(ou,aD5,bw)A(ov,zb,bw)A(hy,aCN,bw)A(ox,aCP,bw)X(li,k,eP)X(f6,k,hD)X(cY,k,hL)X(dZ,k,hY)X(f7,k,hP)X(lt,k,dp)X(lu,k,hZ)X(d3,k,o7)X(lB,k,eL)X(c2,k,hV)X(d6,k,eO)X(d7,k,eK)X(bP,bX,hx)X(aBC,hx,dl)\
X(aBF,oE,di)X(yI,pu,dq)X(aBI,hQ,eu)X(aBJ,oO,bD)X(aBK,oY,bF)X(aBN,oU,bE)X(aBV,pd,bG)X(aB1,hQ,dn)X(aB4,pr,dm)X(ze,dj,pY)X(aB_,dp,pQ)X(zj,bE,pI)X(zn,hz,di)X(zt,oG,b_)X(mj,hU,pM)X(zA,dq,hU)X(zC,eD,eE)X(zG,eB,eC)X(zK,eD,eF)X(zM,ex,ey)X(zQ,ez,eH)X(zR,ez,eA)X(zT,ex,eI)X(zV,eB,eG)X(mO,hK,o6)X(zZ,di,pF)X(Ad,bZ,pU)X(Ai,cE,pV)X(Am,oD,bZ)X(Ao,oZ,bF)X(Aq,dn,pM)X(As,pB,dn)X(Ax,oP,bD)X(AA,cD,pS)X(AD,dm,pL)X(AK,oV,bE)X(AN,bF,pJ)X(AR,bY,pT)X(AW,bG,pK)X(AY,bD,pH)X(A8,b_,pW)X(A_,pe,bG)X(nI,hR,pB)X(Ba,hM,o5)X(Bb,oB,cD)X(aDV,oA,eu)X(aDZ,dp,p4)X(Bf,eu,pf)X(Bh,bD,o0)X(Bl,bE,o2)X(Bo,dm,o5)X(Br,dn,o6)X(Bv,dq,hK)X(BC,bG,o4)X(aEz,dj,pm)X(BH,di,hM)X(BO,bF,o3)X(BT,bZ,pj)X(BZ,b_,pk)X(B2,ew,pX)X(aES,bZ,pp)X(B_,pt,dm)X(art,bZ,oL)X(tp,oF,cE)\
X(tr,hR,dq)X(ts,bY,ph)X(arJ,bZ,p5)X(arR,oI,dj)X(tA,oC,bY)X(tG,ew,pl)X(tL,oH,ew)X(asd,ey,p_)X(ash,oT,eE)X(asq,bF,qd)X(asx,eF,pC)X(asE,bG,pO)X(asN,eG,ov)X(asW,eH,hy)X(as2,oR,ey)X(as5,bD,pR)X(atc,cD,pg)X(atk,eA,py)X(ats,b_,pn)X(atC,oS,eC)X(atL,dk,hH)X(dA,k,hG)X(avo,HJ,av)X(cK,oN,aW)X(cL,hN,aW)X(fw,NM,aW)X(cd,eJ,aW)X(dL,hO,aW)X(kl,pN,aW)X(fA,hX,aW)X(cM,hJ,aW)X(dM,pG,aW)X(fB,eN,aW)X(kt,dr,aW)X(ku,o9,aW)X(cN,hT,aW)X(fG,dk,aW)X(cO,hW,aW)X(ce,hQ,ba)X(cf,oU,ba)X(br,pr,ba)X(cg,oO,ba)X(bL,oY,ba)X(cj,pd,ba)X(cP,oE,ba)X(cQ,pu,ba)X(wr,ez,ba)X(wu,eD,ba)X(wv,eB,ba)X(wA,ex,ba)X(wE,p9,cT)X(kR,j,li)X(fP,j,f6)X(cR,j,cY)X(fQ,j,dZ)X(kS,j,f7)X(wZ,j,lt)X(w7,j,lu)X(kX,j,d3)X(xb,j,lB)X(cl,j,c2)X(fS,j,d6)X(fT,j,d7)X(xk,ps,bP)\
X(azS,hS,bP)X(fU,j,dA)X(lb,dn,j1)X(dT,av,cK)X(fY,av,cL)X(lc,av,fw)X(cV,av,cd)X(fZ,av,dL)X(ld,av,kl)X(le,av,fA)X(cn,av,cM)X(f1,av,dM)X(f2,av,fB)X(lf,av,kt)X(lh,av,ku)X(cW,av,cN)X(f3,av,fG)X(f4,av,cO)X(x4,aD,cf)X(dU,aD,br)X(x5,aJ,cg)X(x6,aJ,bL)X(x7,aD,cj)X(co,aJ,cP)X(cq,aD,cQ)X(aBh,hz,fN)X(ya,dM,be)X(lk,fw,be)X(yb,cD,la)X(yc,dj,la)X(aBj,ce,lb)X(aBk,aw,lb)X(lm,aBF,xZ)X(lq,be,dT)X(lr,be,cn)X(yg,be,f1)X(yj,bG,f5)X(yk,bE,f5)X(lv,di,f5)X(lw,bP,cX)X(d4,Da,cX)X(lx,MH,cX)X(ly,hZ,cX)X(yl,fG,dW)X(ym,f6,dW)X(lz,fP,dW)X(yn,f3,dW)X(lA,bP,dW)X(gd,CT,ya)X(lC,LS,ya)X(yo,av,lk)X(lD,p7,lk)X(lE,oM,lk)X(yp,cD,dY)X(aBu,dj,dY)X(yq,bZ,dY)X(yr,b_,dY)X(lF,dU,yb)X(aBv,zR,ll)X(yu,aBh,lm)X(c4,aBC,ln)X(yA,av,lq)X(ge,pe,lq)X(gf,oC,lq)\
X(gg,hR,lr)X(gh,oA,lr)X(gi,oI,lr)X(gj,Ek,yg)X(lI,DG,yg)X(aBE,br,d1)X(yE,dm,ga)X(gp,dq,ga)X(lO,bF,ga)X(yF,bD,ga)X(yG,aw,lv)X(gq,hV,c1)X(yJ,hY,c1)X(yK,eO,c1)X(lP,aB_,c1)X(lQ,aDZ,c1)X(lR,hG,aBt)X(cu,j,lw)X(lS,hL,lw)X(yL,eL,lw)X(c5,be,d4)X(gr,hz,d4)X(gs,oB,d4)X(gt,oH,d4)X(yM,pt,d4)X(ea,be,lx)X(lT,hB,lx)X(lU,DM,lx)X(yN,j,ly)X(lV,ow,ly)X(lW,oK,ly)X(lX,oX,yl)X(lY,oR,yl)X(lZ,oW,ym)X(l0,oS,ym)X(yO,hE,lz)X(yP,hI,lz)X(yQ,au,lz)X(l1,hH,yn)X(l2,oT,yn)X(l3,f7,lA)X(yR,f2,lA)X(yS,fB,lA)X(yU,lm,gc)X(yV,bg,gd)X(l4,oJ,yo)X(l5,oy,yo)X(aBM,bO,lD)X(aBO,fN,lF)X(aBQ,zG,ys)X(aBR,zC,yt)X(l6,cD,lG)X(aBS,art,d5)X(aBT,cE,d5)X(aBU,bY,d5)X(aBW,oJ,d5)X(l7,aw,c4)X(gu,d,c4)X(aBX,aES,c4)X(aBY,bY,c4)X(aBZ,po,c4)X(aB0,ats,c4)X(yY,eB,lH)X(l8,ex,lH)\
X(gv,oP,yA)X(gw,oG,yA)X(yZ,bO,ge)X(y3,bg,ge)X(l9,bg,gf)X(y_,av,gg)X(l_,av,gh)X(aB5,k_,gi)X(za,bg,gj)X(zi,lF,d_)X(zk,cQ,gm)X(zl,cP,lM)X(aCb,bL,lM)X(aCc,gf,by)X(aCd,lE,by)X(md,ew,go)X(me,eu,go)X(zo,bY,go)X(zp,cE,go)X(zq,aw,yE)X(zr,aw,gp)X(bT,yq,lO)X(bU,yr,yF)X(db,ce,bR)X(gB,br,bR)X(gC,cf,bR)X(mf,cg,bR)X(mg,cj,bR)X(gD,bL,bR)X(ed,co,bR)X(ee,cq,bR)X(mh,hT,bS)X(mi,hX,bS)X(gE,hW,bS)X(zv,hY,bS)X(zw,eO,bS)X(zx,dp,bS)X(mk,pN,bS)X(gF,pF,gq)X(zy,pS,gq)X(gG,pX,gq)X(zz,pL,gq)X(ml,p9,yJ)X(mm,Ny,yJ)X(gH,pJ,yK)X(gI,pU,yK)X(aCe,bf,lP)X(gJ,oV,lR)X(gK,oF,lR)X(zB,j,lR)X(mn,eJ,cu)X(gL,hN,cu)X(gM,hO,cu)X(mo,o7,cu)X(mp,eK,cu)X(mq,o9,cu)X(zD,eL,cu)X(gN,hM,lS)X(mr,pg,lS)X(ms,pl,lS)X(mt,po,yL)X(mu,pb,yL)X(cA,j,c5)X(zE,j,gr)\
X(zF,aA,gr)X(mv,j,gs)X(mw,jH,gs)X(aCf,jH,gt)X(zH,aA,yM)X(zI,j,yM)X(gO,j,ea)X(zJ,bj,lT)X(mx,oL,yN)X(my,qd,yN)X(aCg,bf,lV)X(aCh,lN,lY)X(aCi,gn,lZ)X(aCj,d2,l0)X(mz,pD,l3)X(mA,pz,l3)X(zL,j,l3)X(mB,pA,yR)X(mC,pC,yR)X(mD,px,yS)X(mE,pE,yS)X(gQ,cl,yU)X(gR,ct,aBO)X(aCk,zM,aBP)X(aCl,hB,l6)X(aCm,xk,l6)X(zP,wE,l6)X(aCn,asq,eb)X(aCo,bG,eb)X(aCp,ow,eb)X(aCq,bD,eb)X(aCr,oK,aBT)X(aCs,oM,aBU)X(aCt,b_,aBW)X(mF,Bf,l7)X(gS,d,l7)X(aCu,pa,gu)X(aCv,pb,gu)X(aCw,pc,gu)X(aCx,bG,gu)X(aCy,pq,aBY)X(aCz,cE,aBZ)X(mG,zA,c_)X(mH,zZ,c_)X(aCA,Aq,c_)X(zS,AD,c_)X(aCB,asd,ec)X(aCC,qc,ec)X(aCD,eA,ec)X(aCE,eC,ec)X(aCF,ash,da)X(aCG,eA,da)X(aCH,as2,da)X(aCI,atC,da)X(dc,hx,aB2)X(gU,ce,bz)X(gV,br,bz)X(zW,bL,bz)X(mJ,cf,bz)X(mK,cg,bz)X(mL,cj,bz)X(mM,co,bz)X(mN,cq,bz)X(mP,ez,yX)\
X(mQ,eD,yX)X(mR,cU,yY)X(mS,cU,l8)X(aCJ,d,l8)X(aCK,bg,gv)X(zX,bg,gw)X(aCL,bg,yZ)X(aCM,by,l9)X(zY,nI,y_)X(z_,aA,l_)X(Af,AK,cw)X(aCQ,Bb,cw)X(mU,bP,cw)X(Ag,B_,cw)X(Ah,tp,cw)X(Aj,yc,gA)X(mW,gc,zi)X(aCR,gp,zk)X(An,yG,zl)X(aCW,lv,zl)X(mX,lO,aCb)X(aCX,lQ,bl)X(aCY,lW,bl)X(aCZ,lX,mc)X(aC0,aw,md)X(aC1,aw,me)X(bV,yj,zo)X(bW,yk,zp)X(aC2,aBE,zq)X(mY,zk,zr)X(Ap,d,bT)X(gY,d,db)X(gZ,aJ,db)X(aC3,at,db)X(mZ,l,db)X(aC4,aG,db)X(g0,aD,gB)X(m_,d,gB)X(na,at,gB)X(dd,aD,gC)X(aC5,at,gC)X(aC6,d,gC)X(g1,aJ,mf)X(aC7,at,mf)X(ej,aD,mg)X(Ar,d,mg)X(g2,aJ,gD)X(At,at,gD)X(aC8,d,gD)X(g3,d,ed)X(aC9,l,ed)X(Au,aG,ed)X(Av,at,ed)X(ek,d,ee)X(nb,aG,ee)X(Aw,l,ee)X(Ay,at,ee)X(nc,dr,zu)X(g4,eP,zu)X(el,hU,mh)X(de,MT,mh)X(g5,pY,mh)X(g6,N0,mi)X(nd,Nt,mi)\
X(Az,av,mi)X(g7,pK,gE)X(g8,pT,gE)X(AB,pH,gE)X(AC,pW,gE)X(g9,MI,zv)X(ne,Mk,zv)X(g_,pV,zw)X(nf,pI,zw)X(ng,pP,zx)X(nh,p5,zx)X(ni,pZ,mk)X(nj,pR,mk)X(AE,av,mk)X(AG,j,gF)X(aC_,aB,gF)X(em,j,zy)X(AH,j,zz)X(AI,aB,zz)X(nk,bM,ml)X(aDa,au,mm)X(AJ,bM,gH)X(AL,bM,gI)X(nl,bj,gJ)X(aDb,bf,gJ)X(AM,bj,gK)X(aDc,bl,gK)X(ha,oZ,zB)X(nm,oD,zB)X(en,hK,mn)X(hb,pf,mn)X(hc,pm,mn)X(hd,ph,gL)X(he,o4,gL)X(aDd,pk,gL)X(AO,o0,gL)X(nn,IU,gM)X(AP,If,gM)X(no,avo,gM)X(np,Jp,gM)X(AQ,j,mo)X(nq,Ia,mo)X(nr,HO,mo)X(AS,j,mp)X(hf,IB,mp)X(ns,o2,mp)X(nt,pc,mq)X(nu,pn,mq)X(AT,av,mq)X(nv,pa,zD)X(nw,pp,zD)X(AU,ax,gN)X(nx,j,gN)X(eo,j,mr)X(aDe,bl,mt)X(aDf,bf,mu)X(hg,yU,cA)X(AX,be,gO)X(aDg,gn,mz)X(aDh,d2,mA)X(ny,py,zL)X(nz,hS,zL)X(aDi,lN,mD)X(aDj,mc,mE)\
X(ep,aBV,gP)X(nA,aB1,gP)X(aDk,az,gQ)X(nB,hB,gR)X(nC,yT,gR)X(nD,xk,gR)X(aDl,wE,gR)X(aDn,zT,zN)X(aDo,zK,zO)X(nE,zn,ef)X(aDq,As,ef)X(A9,tr,ef)X(aDr,p7,aCo)X(aDs,bE,aCp)X(aDt,oy,aCq)X(aDu,Bo,gS)X(aDv,Br,gS)X(nF,Bv,gS)X(nG,BH,gS)X(aDw,bF,aCu)X(aDx,bE,aCv)X(aDy,bD,aCw)X(aDz,o_,aCx)X(aDA,asE,eg)X(aDB,as5,eg)X(aDC,bF,eg)X(aDD,pQ,eg)X(aDE,ox,gT)X(aDF,asN,gT)X(aDG,ou,gT)X(aDH,asW,gT)X(aDI,eE,aCC)X(aDJ,qa,aCD)X(aDK,qb,aCE)X(aDL,eF,mI)X(aDM,eH,mI)X(aDN,hE,aCG)X(df,ye,dc)X(hh,d,dc)X(aDO,pz,dc)X(aDP,ey,dc)X(aDQ,pA,dc)X(aDR,atk,dc)X(hj,aO,gU)X(Bc,aJ,gU)X(aDS,d,gU)X(nJ,aO,gV)X(aDT,d,gV)X(aDU,aD,gV)X(nK,aJ,zW)X(Bd,aD,mJ)X(Be,d,mJ)X(nL,aJ,mK)X(aDW,d,mK)X(nM,aD,mL)X(aDX,d,mL)X(hk,d,mM)X(aDY,aO,mM)X(nN,d,mN)X(nO,aO,mN)X(nP,cU,mP)X(aD0,d,mP)X(nQ,cU,mQ)X(aD1,d,mQ)\
X(nR,d,mR)X(aD2,da,mR)X(nS,d,mS)X(aD3,aU,mS)X(aD4,au,zX)X(nU,gg,bd)X(Bg,gd,bd)X(Bi,Bl,mU)X(aD8,Bo,mU)X(aD9,atc,mU)X(Bj,zn,ei)X(aD_,Am,ei)X(aEa,Ao,ei)X(hm,bP,ei)X(aEb,tL,ei)X(Bk,zj,gW)X(aEc,Ai,gW)X(aEd,AA,gW)X(Bm,AD,gW)X(aEf,cq,Aj)X(dh,gp,Aj)X(aEg,co,Ak)X(Bp,cA,mW)X(Bq,cl,mW)X(nX,cR,mW)X(nY,dX,An)X(aEi,aM,mX)X(aEj,lT,a4)X(aEk,zJ,a4)X(aEl,mr,a4)X(aEm,ml,a4)X(aEn,gs,a4)X(aEo,mw,a4)X(aEp,mv,a4)X(hn,d,bW)X(Bs,mX,Ap)X(Bt,aG,gY)X(aEq,l,gY)X(Bu,at,gY)X(ho,l,gZ)X(aEr,at,gZ)X(Bw,aG,gZ)X(nZ,aG,g0)X(aEs,at,g0)X(Bx,l,g0)X(n0,l,m_)X(By,aG,m_)X(Bz,l,na)X(BB,d,na)X(hp,d,dd)X(aEt,l,dd)X(aEu,at,dd)X(aEv,aG,dd)X(et,d,g1)X(aEw,l,g1)X(BD,aG,g1)X(hq,d,ej)X(BE,aG,ej)X(aEx,l,ej)X(aEy,at,Ar)X(hr,d,g2)X(aEA,at,g2)X(aEB,l,g2)X(aEC,d,At)\
X(hs,aJ,g3)X(aED,at,g3)X(BF,aG,g3)X(aEE,B2,Au)X(ht,aD,ek)X(aEF,aG,ek)X(BG,l,ek)X(aEG,at,ek)X(BJ,aD,nb)X(n1,qc,nc)X(n2,ou,nc)X(BK,av,nc)X(n3,qa,g4)X(BL,hy,g4)X(BM,j,g4)X(n4,bd,el)X(BN,aB,el)X(BP,av,el)X(aEH,av,de)X(n5,zs,de)X(BQ,zs,g5)X(BR,bQ,g6)X(aEI,au,nd)X(n6,MN,Az)X(n7,Me,Az)X(BS,bO,g7)X(aEJ,bQ,g7)X(n9,bQ,g8)X(aEK,by,g8)X(BU,aK,AB)X(BV,av,AB)X(BW,aK,AC)X(BX,av,AC)X(BY,bM,g9)X(n_,bM,g_)X(aEL,bl,g_)X(oc,bM,nf)X(aEM,bf,nf)X(od,pO,AE)X(oe,p6,AE)X(of,aB,em)X(B0,a4,em)X(aEN,a4,nk)X(aEO,au,AJ)X(aEP,bf,nl)X(aEQ,bl,AM)X(B1,bj,ha)X(og,bj,nm)X(B3,bd,en)X(B4,ax,en)X(oh,av,en)X(oi,av,hb)X(B5,x3,hc)X(B6,cs,hd)X(B7,by,hd)X(B8,cs,he)X(aER,bO,he)X(hu,av,aDd)X(oj,av,AO)X(ok,aL,AO)X(ol,aL,AP)X(om,av,AP)X(aET,au,no)X(on,cs,np)\
X(oo,ps,AQ)X(op,IZ,AQ)X(B9,bN,nq)X(aEU,au,nr)X(hv,pj,AS)X(hw,o3,AS)X(Ca,bN,hf)X(aEV,bl,hf)X(oq,bN,ns)X(aEW,bf,ns)X(os,o_,AT)X(ot,pq,AT)X(aEX,au,nv)X(aru,au,nw)X(i5,Ba,AU)X(i6,Ba,nx)X(i7,ax,eo)X(arv,a4,eo)X(arw,az,hg)X(eQ,CN,AX)X(i8,MS,AX)X(eR,zG,AZ)X(eS,zM,AZ)X(eT,aBN,A7)X(i_,cL,ep)X(eU,cO,ep)X(ja,cK,ep)X(jb,aM,ep)X(dt,au,ep)X(jc,cV,nA)X(jd,cW,nA)X(tq,cn,nA)X(arx,yi,nB)X(je,dZ,nC)X(jf,ea,nC)X(jg,d3,nC)X(ary,yz,nD)X(arz,zV,aDm)X(arA,zQ,aDp)X(arB,arJ,eq)X(arC,pZ,eq)X(arD,p6,eq)X(arE,p4,eq)X(arF,pP,aDC)X(arG,bE,aDD)X(arH,Ao,er)X(tt,Ax,er)X(arI,AK,er)X(tu,A_,er)X(arK,zj,es)X(arL,AN,es)X(tv,AW,es)X(tw,AY,es)X(arM,eI,aDE)X(arN,eF,aDG)X(arO,hH,aDL)X(arP,hI,aDM)X(tx,Bh,df)X(arQ,Bl,df)X(ty,BC,df)X(arS,BO,df)X(tz,d,df)X(arT,ts,df)X(arU,eG,hh)\
X(arV,asx,hh)X(arW,eH,hh)X(arX,eI,hh)X(arY,eC,aDO)X(arZ,px,aDP)X(ar0,eE,aDQ)X(tB,d,hj)X(tC,aJ,hj)X(tD,mF,hj)X(eX,bz,Bc)X(ji,aD,nJ)X(ar1,d,nJ)X(tE,aO,nK)X(tF,d,nK)X(ar2,aO,Bd)X(tH,aD,Be)X(tI,d,nL)X(ar3,aO,nL)X(jj,d,nM)X(ar4,aO,nM)X(tJ,aJ,hk)X(ar5,aO,hk)X(tK,aD,nN)X(ar6,aO,nN)X(ar7,aD,nO)X(tM,d,nP)X(ar8,aU,nP)X(tN,d,nQ)X(ar9,aU,nQ)X(ar_,cU,nR)X(tO,aU,nR)X(asa,eG,aD2)X(asb,mI,nS)X(asc,aU,nS)X(ase,nr,bp)X(asf,ne,bp)X(asg,zI,bp)X(asi,zH,bp)X(asj,AH,bp)X(ask,AI,bp)X(tQ,aA,nU)X(asl,av,nU)X(asm,bg,Bg)X(asn,g5,cB)X(tR,gi,cB)X(aso,lI,cB)X(asp,hc,cB)X(asr,nn,cB)X(ass,nd,cB)X(e8,yu,Bj)X(tS,BH,hm)X(ast,BO,hm)X(asu,BT,hm)X(asv,tG,hm)X(asw,zt,cC)X(asy,As,cC)X(asz,Ax,cC)X(tT,aDV,cC)X(e_,bP,cC)X(asB,aBj,nV)X(asC,lF,nW)X(asD,zP,aEe)X(asF,md,aEg)X(asG,au,nX)\
X(asH,AG,nY)X(asI,nx,nY)X(asJ,zE,nY)X(asK,aM,Bs)X(asL,aJ,Bt)X(asM,d,ho)X(tV,d,nZ)X(tW,aD,n0)X(asO,at,Bz)X(tX,at,hp)X(asP,l,hp)X(asQ,aG,hp)X(asR,aJ,et)X(tY,at,et)X(asS,aG,et)X(asT,l,et)X(asU,l,BD)X(asV,l,hq)X(asX,at,hq)X(asY,aG,hq)X(tZ,l,BE)X(t_,aG,hr)X(asZ,l,hr)X(as0,at,hr)X(jl,aG,hs)X(dw,l,hs)X(ua,at,hs)X(as1,at,BF)X(ub,l,ht)X(uc,aG,ht)X(ud,at,ht)X(ue,A9,BG)X(as3,at,BJ)X(jm,ox,BK)X(jn,p_,BK)X(jo,ov,BM)X(jp,qb,BM)X(as4,aB,n4)X(as6,av,n4)X(uf,mj,BN)X(ug,mj,BP)X(as7,cB,BQ)X(uh,bd,n6)X(as8,bQ,BS)X(as9,by,n9)X(as_,bl,n_)X(ata,bf,oc)X(atb,bO,od)X(atd,by,oe)X(ate,a4,of)X(atf,j,B0)X(atg,ax,B3)X(ui,mO,B4)X(ath,bd,oh)X(uj,mO,oh)X(jq,ax,oi)X(ati,i,B5)X(atj,a4,B5)X(atl,cs,B7)X(atm,bO,B8)X(atn,cs,hu)X(ato,au,ok)X(atp,bd,ol)X(atq,bd,om)\
X(uk,bN,oo)X(atr,a4,oo)X(jr,bN,hv)X(js,bN,hw)X(att,bl,Ca)X(atu,bf,oq)X(atv,bO,os)X(atw,by,ot)X(atx,bp,i5)X(aty,bp,i6)X(atz,au,i7)X(atA,a4,i7)X(um,bj,eQ)X(atB,au,eQ)X(atD,au,i8)X(atE,bp,i8)X(atF,fP,eR)X(atG,kR,eR)X(jt,au,eR)X(atH,kS,eR)X(atI,f3,eS)X(atJ,lf,eS)X(atK,f2,eS)X(ju,au,eS)X(un,aB4,i9)X(atM,zR,i9)X(uo,aM,eT)X(jv,eK,eT)X(fa,eO,eT)X(atN,az,i_)X(up,bV,i_)X(atO,az,eU)X(uq,bV,eU)X(ur,bV,ja)X(us,az,ja)X(jw,ld,jb)X(jx,lc,jb)X(jy,lh,jb)X(atP,ge,dt)X(atQ,he,dt)X(atR,g7,dt)X(dB,bV,dt)X(atS,az,jc)X(atT,az,jd)X(atU,az,tq)X(jA,ay,je)X(ut,ay,jf)X(uu,ay,jg)X(atV,ze,jh)X(uw,AA,jh)X(atW,B2,jh)X(atX,b_,arC)X(atY,bY,arD)X(atZ,cE,arE)X(ux,zt,eV)X(uy,Am,eV)X(at0,tA,eV)X(at1,tp,eV)X(uA,Ad,eW)X(at2,Ai,eW)X(at3,AR,eW)X(uB,A8,eW)X(uC,BT,tz)X(uE,BZ,tz)\
X(at4,pD,arU)X(at5,hS,arW)X(at6,pE,arX)X(at7,aJ,tB)X(at8,d,ji)X(at9,d,tE)X(at_,aJ,tF)X(aua,aO,tH)X(aub,aO,tI)X(auc,arT,jj)X(aud,aO,jj)X(jC,aO,tJ)X(uF,aO,tK)X(aue,aU,tM)X(auf,aU,tN)X(aug,d,tO)X(auh,oW,asa)X(aui,eI,asb)X(aul,n0,bH)X(aum,Bm,bH)X(uH,bd,tQ)X(aun,k_,tR)X(ca,aJ,e8)X(auo,e8,tS)X(aup,A_,cG)X(fe,bP,cG)X(uI,tr,cG)X(jF,arR,cG)X(auq,tA,cG)X(aur,Aq,e9)X(aus,AY,e9)X(aut,A8,e9)X(auu,ho,tT)X(auv,Bf,e_)X(auw,Bh,e_)X(aux,Br,e_)X(auz,BZ,e_)X(auA,mZ,tU)X(auB,yp,dv)X(fg,Bp,dv)X(jG,Bq,dv)X(fh,nX,dv)X(uL,eo,asG)X(auC,bH,tV)X(uM,ef,tW)X(auD,aD,tX)X(auE,aJ,tY)X(auF,aD,tZ)X(auG,d,t_)X(auH,d,jl)X(auI,d,dw)X(auJ,nE,dw)X(auK,tL,dw)X(uN,aD,ue)X(auL,mc,jm)X(auM,lN,jn)X(auN,gn,jo)X(auO,d2,jp)X(uO,bQ,uh)X(auP,au,jq)X(auQ,a4,uk)X(auR,au,jr)X(auS,jp,jt)X(auT,l0,jt)\
X(auU,mA,jt)X(auV,lY,ju)X(auW,jn,ju)X(auX,mD,ju)X(jJ,yI,dz)X(fi,aBJ,dz)X(jK,aBK,dz)X(fj,hL,un)X(jM,hV,un)X(jN,ad,atM)X(fk,j,uo)X(jO,bW,jv)X(uQ,az,fa)X(jP,bW,fa)X(uR,ay,up)X(uS,ay,uq)X(uT,ay,ur)X(auY,au,us)X(auZ,bV,jw)X(au0,bV,jx)X(au1,bV,jy)X(au2,hd,dB)X(au3,g8,dB)X(au4,gf,dB)X(dC,aM,dB)X(au5,nk,jA)X(au6,ej,at0)X(uU,dd,at1)X(uV,d,jC)X(au7,oX,aui)X(au_,Ag,aul)X(ava,By,aum)X(avb,nI,uH)X(avc,nG,ca)X(avd,mH,ca)X(ave,nE,ca)X(uX,ze,fd)X(avf,zA,fd)X(avg,AR,fd)X(avh,AW,fd)X(avi,Bv,fe)X(avj,BC,fe)X(jV,aEz,fe)X(avk,ts,fe)X(avl,Aw,jF)X(uY,zZ,ff)X(avm,Ad,ff)X(avp,AN,ff)X(uZ,aEE,ff)X(avq,me,auA)X(u_,br,auB)X(avr,ay,fg)X(avs,au,fg)X(va,au,jG)X(vb,ay,fh)X(vc,atz,fh)X(avt,zS,auC)X(jW,Bb,uM)X(vd,B_,uM)X(ve,ef,auK)X(fo,uI,uN)X(vf,bd,uO)X(avv,zC,uP)X(dE,eJ,jJ)\
X(dF,hJ,jJ)X(fp,cb,jJ)X(fq,hW,fi)X(jX,oN,fi)X(dG,dS,fi)X(jY,hN,fi)X(jZ,hG,jK)X(j0,eK,jK)X(fr,dS,jK)X(fs,aBI,jL)X(j2,az,fj)X(avy,i6,fj)X(avz,az,jM)X(dH,gQ,jM)X(vh,hP,jN)X(vi,eP,jN)X(vj,hD,jN)X(ft,dS,fk)X(j3,eL,fk)X(j4,dp,fk)X(j5,hZ,fk)X(vl,ay,jO)X(avA,au,jO)X(avB,oc,uQ)X(vm,ay,jP)X(avC,g_,jP)X(avD,au,uR)X(avE,n9,uS)X(avF,l9,uT)X(vn,y3,auY)X(j6,bV,dC)X(avH,oe,dC)X(avI,ot,dC)X(avJ,lE,dC)X(avK,au,au5)X(avL,l7,uV)X(avQ,oi,a9)X(avR,hb,a9)X(avS,de,a9)X(avT,z_,a9)X(avU,gh,a9)X(avV,l_,a9)X(vr,g6,a9)X(vs,gj,a9)X(vt,on,a9)X(j9,n5,a9)X(avW,jq,a9)X(avY,nb,uX)X(avZ,nO,jV)X(av0,bJ,avl)X(av1,e8,uY)X(kb,dX,u_)X(av2,mw,avs)X(av3,dv,va)X(av4,of,va)X(av5,aD,jW)X(av6,bH,vd)X(av7,jF,fo)X(vv,jV,fo)X(dJ,cJ,fo)X(dK,yI,avu)X(fv,ad,avv)X(av8,bC,dE)X(av9,az,dE)\
X(cc,jc,dE)X(vx,dh,dE)X(av_,bC,dF)X(awa,az,dF)X(vy,dh,dF)X(kc,en,fp)X(kd,gg,fp)X(ke,el,fp)X(awb,dX,fp)X(vz,az,fq)X(vA,bU,fq)X(kf,eU,fq)X(awc,az,jX)X(vB,bU,jX)X(awd,gv,dG)X(awe,BV,dG)X(awf,oj,dG)X(fx,aM,dG)X(fy,bU,dG)X(kg,az,jY)X(awg,bU,jY)X(kh,az,jZ)X(vC,bT,jZ)X(vD,az,j0)X(ki,bT,j0)X(awh,gH,fr)X(awi,hw,fr)X(awj,B1,fr)X(kj,bT,fr)X(awl,zK,vg)X(vF,eJ,fs)X(awm,hJ,fs)X(vG,hT,fs)X(fz,cb,fs)X(kk,fh,j2)X(awn,au,j2)X(awo,au,avy)X(vH,hg,dH)X(km,fj,dH)X(awp,au,vh)X(awq,n3,vi)X(awr,hE,vj)X(aws,lP,ft)X(awt,mu,ft)X(awu,lV,ft)X(kn,bW,ft)X(awv,bW,j3)X(aww,bW,j4)X(awx,bW,j5)X(vI,hn,vl)X(ko,hf,avA)X(awy,au,avB)X(awz,au,vm)X(awA,au,avC)X(awB,B6,avD)X(awC,au,avE)X(awD,au,avF)X(vJ,tu,vn)X(awE,od,j6)X(awF,os,j6)X(awG,lD,j6)X(vK,tG,avL)X(awK,gQ,fu)X(awL,hg,fu)\
X(awM,uf,bK)X(awN,ug,bK)X(awO,n7,bK)X(awP,uj,bK)X(awQ,ui,bK)X(awR,lC,bK)X(vN,zY,bK)X(awS,no,bK)X(awT,bQ,vr)X(awU,bg,vs)X(awV,cs,vt)X(awW,aB,j9)X(vO,de,j9)X(awY,ua,j_)X(awZ,nB,ka)X(aw0,nD,ka)X(aw1,bJ,avY)X(aw2,bJ,avZ)X(vP,eo,kb)X(aw3,mv,kb)X(aw4,em,kb)X(aw5,em,av3)X(aw6,bJ,vv)X(vQ,mG,dJ)X(vS,A9,dJ)X(vT,nF,dJ)X(fC,hX,dK)X(fD,hO,dK)X(fE,pG,dK)X(fF,cb,dK)X(vU,mY,dK)X(aw7,eN,fv)X(aw8,dr,fv)X(aw9,dk,fv)X(kv,cb,fv)X(dN,jd,cc)X(vV,mO,cc)X(vW,mj,cc)X(vX,nI,cc)X(aw_,ay,vx)X(axa,ay,vy)X(axb,bC,kc)X(axc,bC,kd)X(axd,bC,ke)X(vY,ay,vA)X(vZ,jy,kf)X(v0,jx,kf)X(v1,jw,kf)X(v2,ay,vB)X(axe,l5,fx)X(axf,nt,fx)X(axg,nj,fx)X(fH,bU,fx)X(axh,BX,fy)X(axi,gw,fy)X(axj,hu,fy)X(v3,ato,kg)X(axk,ha,kh)X(axl,Ap,kh)X(axm,au,vD)X(v5,ay,ki)X(dO,jv,ki)X(axn,gI,kj)X(axo,hv,kj)\
X(axp,og,kj)X(fI,zT,vE)X(fJ,zV,vE)X(fK,zQ,awk)X(v6,atL,awl)X(v7,bI,vF)X(kw,bI,vG)X(v8,gh,fz)X(kx,dX,fz)X(v9,hb,fz)X(v_,de,fz)X(ky,je,kk)X(kz,jf,kk)X(kA,jg,kk)X(axq,i5,awn)X(axr,az,vH)X(axs,az,km)X(axt,fu,km)X(axu,ny,awp)X(axv,au,awq)X(axw,yQ,awr)X(axx,mt,kn)X(axy,lQ,kn)X(axz,lW,kn)X(axA,oq,vI)X(axB,yz,ko)X(axC,n_,awz)X(axD,tv,vJ)X(axE,ty,vJ)X(axF,tD,vK)X(wd,gr,bq)X(kB,gN,bq)X(kC,gF,bq)X(we,nq,bq)X(wf,g9,bq)X(wg,eQ,bq)X(axI,zF,bq)X(axJ,k_,vN)X(axK,gG,vO)X(wh,uL,ks)X(axL,jW,ks)X(axM,vc,vP)X(wi,cd,aw6)X(kD,az,fC)X(wj,dh,fC)X(kE,az,fD)X(wk,dh,fD)X(kF,az,fE)X(wl,dh,fE)X(axN,dL,fF)X(axO,yV,fF)X(axP,vf,fF)X(wm,mY,fF)X(wn,eT,vU)X(wo,uo,vU)X(axQ,n1,kv)X(axR,l2,kv)X(axS,mB,kv)X(axT,bC,dN)X(axU,az,dN)X(wp,dh,dN)X(axV,vT,vV)X(axW,kc,vV)X(axX,vQ,vW)\
X(axY,ke,vW)X(axZ,vS,vX)X(ax0,kd,vX)X(kG,vz,vY)X(ax1,bU,vZ)X(ax2,bU,v0)X(ax3,bU,v1)X(wq,aD4,v2)X(ax4,nu,fH)X(ax5,ni,fH)X(ax6,l4,fH)X(ws,tx,v3)X(ax7,au,axk)X(ax8,js,axm)X(wt,auR,v5)X(kH,vC,dO)X(kI,fa,dO)X(kJ,j3,dO)X(kK,j4,dO)X(kL,j5,dO)X(ax9,dr,fI)X(ax_,eN,fI)X(aya,dk,fI)X(kM,dS,fI)X(ayb,eP,fJ)X(ayc,hD,fJ)X(ayd,hP,fJ)X(kN,dS,fJ)X(aye,hI,fK)X(ww,azS,fK)X(wx,cT,fK)X(ayf,yQ,fK)X(kO,l1,v6)X(wy,ay,v7)X(wz,ay,kw)X(fL,dN,kw)X(ayg,bI,v8)X(ayh,aw,kx)X(ayi,bI,v9)X(ayj,bI,v_)X(ayk,ne,ky)X(kP,dH,ky)X(wB,atD,kz)X(kQ,dH,kz)X(wC,aEU,kA)X(wD,dH,kA)X(ayl,au,axA)X(ayo,js,bs)X(ayp,hw,bs)X(wG,gH,bs)X(wH,ha,bs)X(ayq,nv,bs)X(ayr,ng,bs)X(ays,my,bs)X(wI,gt,ch)X(wJ,ms,ch)X(wK,gG,ch)X(ayt,mm,ch)X(ayu,op,ch)X(ayv,lU,ch)X(ayw,j,wd)X(ayx,ax,kB)X(ayy,j,kB)X(ayz,aB,kC)\
X(ayA,j,kC)X(ayB,bN,we)X(ayC,bM,wf)X(ayD,bj,wg)X(ayE,aD,wh)X(ayF,uZ,dP)X(wL,hc,wi)X(wM,cc,kD)X(ayG,au,kD)X(wN,aEI,wj)X(wO,cc,kE)X(ayH,au,kE)X(ayI,au,wk)X(wP,cc,kF)X(ayJ,au,kF)X(ayK,lI,wl)X(ayL,ol,axN)X(wQ,dt,wm)X(wR,d,wm)X(ayM,hn,wn)X(ayN,hn,wo)X(ayO,ay,wp)X(ayP,kg,kG)X(wS,ux,wq)X(ayQ,tw,ws)X(ayR,tt,ws)X(wT,uC,wt)X(wU,bW,kH)X(ayS,au,kH)X(wV,bT,kI)X(ayT,ay,kI)X(wW,bT,kJ)X(ayU,aru,kJ)X(wX,bT,kK)X(ayV,nh,kK)X(wY,bT,kL)X(ayW,au,kL)X(ayX,lX,kM)X(ayY,jm,kM)X(ayZ,mE,kM)X(ay0,jo,kN)X(ay1,lZ,kN)X(ay2,mz,kN)X(ay3,au,ww)X(ay4,hy,wx)X(ay5,g4,wx)X(ay6,n2,kO)X(ay7,mC,kO)X(kT,cb,kO)X(kU,auP,wy)X(ay8,n5,wz)X(w3,dF,fL)X(w4,fC,fL)X(w5,fE,fL)X(kV,fD,fL)X(w6,au,ayk)X(ay9,az,kP)X(ay_,au,kP)X(aza,bH,wB)X(kW,atB,kQ)X(azb,az,kQ)X(azc,bH,wC)X(w9,az,wD)X(aze,nt,bt)\
X(w_,BU,bt)X(xa,gv,bt)X(azf,nj,bt)X(azg,l5,bt)X(azh,oj,bt)X(azi,ok,bt)X(azj,n3,fM)X(azk,yO,fM)X(azl,ny,fM)X(azm,bM,wG)X(azn,bj,wH)X(azo,jH,wI)X(xc,x3,wJ)X(azp,vO,wK)X(xd,auu,fO)X(azq,gi,wL)X(azr,g5,wL)X(azs,au,wM)X(kZ,n6,ayG)X(azt,bJ,wN)X(xe,aET,wO)X(k0,om,ayH)X(xf,nn,ayI)X(azu,lC,wP)X(xg,gd,ayJ)X(xh,au,ayK)X(azv,aM,wQ)X(azw,dC,wR)X(azx,dB,wR)X(azy,uB,wS)X(azz,uE,wS)X(azA,uy,wT)X(azB,uA,wT)X(k1,ay,wU)X(xi,nl,ayS)X(xj,az,wV)X(azC,aEX,wW)X(azD,ng,wX)X(azE,au,ayV)X(azF,my,wY)X(azG,mx,ayW)X(azH,nz,ay3)X(azI,au,ay5)X(azJ,dk,kT)X(azK,dr,kT)X(azL,eN,kT)X(k2,axF,kU)X(dQ,mF,kU)X(k3,au,ay8)X(azM,ay,w3)X(xl,ay,w4)X(xm,ay,w5)X(xn,ay,kV)X(xo,au,kV)X(azN,BB,w6)X(k4,g9,ay_)X(azO,j_,kW)X(azP,ca,kW)X(azQ,B9,w9)X(azR,nu,ck)X(xp,hu,ck)X(xq,BW,ck)X(xr,gw,ck)X(azT,ni,ck)\
X(azU,l4,ck)X(azV,bQ,w_)X(azW,bg,xa)X(azX,n1,kY)X(azY,l2,kY)X(azZ,mB,kY)X(az0,BL,fR)X(az1,yP,fR)X(az2,nz,fR)X(xs,ch,xc)X(xt,n7,azs)X(az3,dJ,kZ)X(az4,ud,kZ)X(az5,Ay,azt)X(az6,fn,xe)X(az7,cJ,k0)X(az8,dJ,k0)X(az9,bJ,xf)X(xu,au,azu)X(xv,cJ,xg)X(az_,bJ,xh)X(xw,hn,k1)X(aAa,au,k1)X(xx,Af,xi)X(aAb,aEO,xj)X(aAc,au,azD)X(aAd,au,azF)X(aAe,au,k2)X(xy,axM,k2)X(xz,mZ,dQ)X(xA,dQ,k3)X(aAf,fO,k3)X(aAg,au,xl)X(aAh,au,xm)X(aAi,au,xn)X(k6,fZ,xo)X(aAj,on,xo)X(aAk,bH,azN)X(xB,awY,k4)X(aAl,ca,k4)X(xC,au,azQ)X(aAm,cs,xp)X(aAn,bQ,xq)X(aAo,bg,xr)X(aAp,nw,bu)X(aAq,gI,bu)X(aAr,hv,bu)X(aAs,jr,bu)X(aAt,og,bu)X(aAu,nm,bu)X(aAv,nh,bu)X(aAw,AL,bu)X(aAx,mx,bu)X(aAy,n2,k5)X(aAz,l1,k5)X(aAA,mC,k5)X(aAB,fn,xt)X(aAC,cJ,az4)X(aAD,fn,xu)X(aAE,fo,xv)X(aAF,au,xw)X(xD,gK,aAa)X(aAG,Bi,xx)X(aAH,Bk,xx)\
X(k7,xs,aAe)X(xE,ms,xy)X(xF,xd,xz)X(aAI,ve,xz)X(xG,g6,aAg)X(k8,gj,aAh)X(k9,np,aAi)X(aAJ,BR,k6)X(aAK,za,k6)X(xH,kx,k6)X(aAL,fQ,xB)X(aAM,hk,xC)X(aAN,Bu,aAB)X(aAO,gJ,aAF)X(xI,yi,xD)X(aAP,ay,k7)X(cS,vb,k7)X(aAQ,gG,xE)X(aAR,gt,xE)X(aAS,aJ,xF)X(xJ,dQ,xG)X(aAT,fO,k8)X(aAU,dQ,k8)X(aAV,fO,k9)X(aAW,dQ,k9)X(xK,fy,xH)X(xL,fH,xH)X(xM,e8,aAL)X(xN,ca,aAM)X(xO,ko,xI)X(xP,jG,cS)X(xQ,uu,cS)X(xR,fg,cS)X(xS,ut,cS)X(xT,jA,cS)X(aAY,tU,xJ)X(aAZ,kG,xK)X(aA0,kG,xL)X(aA1,BY,xM)X(xU,j_,xN)X(aA2,Ah,xO)X(aA3,uU,xO)X(xV,ay,xP)X(aA4,au,xQ)X(aA5,ay,xR)X(aA6,lU,xS)X(xW,aDa,xT)X(aA7,um,aA1)X(aA8,ca,xU)X(aA9,cS,xV)X(xX,op,aA4)X(xY,au,aA6)X(aA_,Av,xW)X(aBa,dP,xX)X(aBb,dP,xY)X(aBc,dP,aA_)A(Of,dF,ar)_I(Cb,kd,cn)G(CJ,BG,ue)H(CU,aZ,y_)A(C2,mY,cQ)G(DD,hg,ar)G(DO,yu,c5)H(DY,as1,nE)\
_I(D7,aY,zE)_I(Ef,An,cP)A(E4,jX,ar)_I(Fg,awd,dT)H(Fl,et,tt)G(Fs,bc,gv)_I(Fy,aA0,cg)G(Gm,kH,ar)G(Gx,xi,dA)G(GG,hp,arI)A(GP,a5,nl)A(GW,wo,cf)_I(Hq,jZ,ar)_I(Hz,awj,fU)G(HI,hr,arH)G(HS,bh,B1)A(HZ,aEi,bL)G(Ix,ja,ar)A(IH,atP,cK)H(IQ,hq,tu)H(I1,bn,ge)_I(I_,azv,cj)A(JL,vH,ar)H(JW,av6,c5)H(J7,tW,vd)_I(Ke,bx,zI)A(Km,aC2,br)G(K0,tq,ar)A(La,ax0,cn)_I(Lj,asM,aDq)H(Ls,bo,zY)_I(LD,asB,ce)_I(L0,wP,ar)A(L9,xu,f1)G(Mh,aAD,gY)A(Mp,bo,lC)_I(My,lb,eX)G(M2,kz,ar)H(Na,wB,ea)G(Nj,aza,m_)G(Ns,bx,i8)H(ND,zq,dU)A(N5,jx,ar)A(Og,awG,lc)A(Or,aDr,asV)_I(OC,bn,lD)A(OO,wQ,cj)G(Pc,wY,ar)H(Pn,aAd,lu)H(Py,aCn,asZ)H(PJ,bh,my)_I(Cc,mX,bL)_I(Ct,j5,ar)A(CD,awu,w7)H(CE,aDs,asP)_I(CF,a5,lV)_I(CG,wn,cf)G(CH,v0,ar)_I(CI,axe,fw)A(CK,aDt,asT)A(CL,bc,l5)A(CM,aAZ,cg)_I(CO,kQ,ar)H(CP,kW,ea)\
_I(CQ,azO,hs)G(CR,aY,eQ)_I(CS,yG,co)G(CV,kF,ar)A(CW,xg,f1)_I(CX,xv,ht)A(CY,aZ,gd)H(CZ,zr,cq)_I(C0,w3,ar)_I(C1,ayg,cM)H(C3,mZ,xF)_I(C4,aV,gh)_I(C5,kx,eX)H(C6,avr,ar)_I(C7,aw3,cA)H(C8,asO,av5)A(C9,aX,gs)G(C_,zi,dU)_I(Db,ur,ar)_I(Dc,au4,cK)_I(Dd,ej,au6)A(De,a7,gf)A(Df,azw,cj)G(Dg,vC,ar)A(Dh,axp,fU)A(Di,g2,uy)_I(Dj,bk,og)_I(Dk,asK,bL)_I(Dl,wU,ar)H(Dm,xI,dA)H(Dn,dd,uU)H(Do,a6,AM)_I(Dp,ayN,cf)H(Dq,vB,ar)A(Dr,axi,dT)_I(Ds,g1,ux)_I(Dt,bi,gw)A(Du,xL,cg)A(Dv,xR,ar)_I(Dw,aAR,cA)G(Dx,auI,ve)A(Dy,bB,gt)_I(Dz,asF,co)G(DA,axa,ar)_I(DB,azq,cM)G(DC,as3,av7)_I(DE,bA,gi)G(DF,aEf,cq)A(DH,wl,ar)A(DI,xh,dM)_I(DJ,az_,ee)G(DK,bA,lI)A(DL,yc,cQ)H(DN,xS,ar)_I(DP,xY,gO)H(DQ,aBb,ed)H(DR,bB,lU)_I(DS,aC0,cP)A(DT,ax2,ar)_I(DU,ax6,fw)_I(DV,aEw,aCt)H(DW,bi,l4)A(DX,xK,cg)H(DZ,awx,ar)\
A(D0,axz,w7)A(D1,aEt,aCr)G(D2,a6,lW)_I(D3,ayM,cf)A(D4,kL,ar)H(D5,azG,lu)A(D6,aEB,aBS)A(D8,bk,mx)_I(D9,Bs,bL)G(D_,au0,ar)A(Ea,avJ,lc)_I(Eb,aEx,aCs)G(Ec,a7,lE)A(Ed,azx,cj)_I(Ee,jf,ar)A(Eg,nB,gO)G(Eh,awZ,g0)H(Ei,aX,lT)A(Ej,yb,br)G(El,xm,ar)_I(Em,k8,dM)A(En,aAT,gZ)G(Eo,aV,gj)_I(Ep,aC1,ce)A(Eq,awa,ar)_I(Er,vS,cM)_I(Es,uI,ub)_I(Et,aZ,uH)H(Eu,gp,cq)G(Ev,arw,ar)_I(Ew,ave,cA)_I(Ex,Bj,dw)A(Ey,aY,zF)_I(Ez,lv,co)_I(EA,awc,ar)_I(EB,ayR,cK)A(EC,asz,asR)H(ED,bc,aCK)_I(EE,yF,x5)H(EF,xw,ar)_I(EG,aAO,fU)A(EH,Af,aC6)G(EI,a5,gJ)H(EJ,yk,x4)A(EK,kh,ar)H(EL,ax7,dA)G(EM,aEa,aC8)A(EN,bh,ha)_I(EO,lO,x6)H(EP,us,ar)A(EQ,vn,dT)G(ER,aup,Ar)G(ES,bn,y3)H(ET,yj,x7)A(EU,axr,ar)A(EV,au_,cA)H(EW,Ag,n0)A(EX,bx,zH)H(EY,yE,dU)G(EZ,atU,ar)A(E0,axZ,cM)H(E1,asy,aEq)_I(E2,bo,avb)_I(E3,aBk,eX)\
_I(E5,av_,ar)A(E6,axc,cM)G(E7,ub,uN)H(E_,aZ,gg)H(Fa,awb,cq)H(Fb,awL,ar)A(Fc,asJ,cA)G(Fd,dw,auJ)G(Fe,aY,gr)A(Ff,lm,co)A(Fh,atI,ar)_I(Fi,auV,f3)_I(Fj,mS,aCH)H(Fk,eY,lY)_I(Fm,aCk,wA)G(Fn,vj,ar)G(Fo,axw,f6)A(Fp,nP,aDN)_I(Fq,gl,yO)A(Fr,aBv,wr)_I(Ft,atF,ar)_I(Fu,auT,fP)A(Fv,mR,aCI)H(Fw,f9,l0)A(Fx,aBQ,wv)G(Fz,aw9,ar)A(FA,axR,fG)_I(FB,nQ,aCF)G(FC,nT,l2)_I(FD,aBR,wu)A(FE,azb,ar)_I(FF,aA7,gO)_I(FG,azP,g3)A(FH,aY,um)_I(FI,aCW,cP)H(FJ,fE,ar)A(FK,axO,dM)G(FL,aAE,ek)_I(FM,aZ,yV)A(FN,aCR,cQ)_I(FO,azM,ar)_I(FP,xd,cn)H(FQ,ho,tT)H(FR,aV,z_)A(FS,me,ce)H(FT,fg,ar)H(FU,av2,c5)G(FV,Bx,aCQ)_I(FW,aX,mw)_I(FX,yp,br)A(FY,uT,ar)_I(FZ,awD,dT)A(F0,mg,auq)_I(F1,a7,l9)G(F2,zo,x7)H(F3,axl,ar)G(F4,azA,dA)A(F5,gD,aD_)H(F6,bk,nm)A(F7,yq,x6)A(F8,k1,ar)A(F_,xD,fU)G(Ga,gC,Ah)_I(Gb,a6,gK)\
G(Gc,zp,x4)G(Gd,v2,ar)A(Ge,wq,cK)G(Gf,mf,asw)A(Gg,bi,zX)A(Gh,yr,x5)A(Gi,aA5,ar)H(Gj,aAI,c5)_I(Gk,aC9,aEb)_I(Gl,bB,aCf)A(Gn,md,cP)G(Go,vy,ar)_I(Gp,av0,cn)A(Gq,Aw,jF)H(Gr,bA,aB5)_I(Gs,aBu,cQ)_I(Gt,awm,ar)_I(Gu,v8,cn)_I(Gv,ho,aAS)_I(Gw,aV,l_)A(Gy,avq,ce)H(Gz,Bp,ar)G(GA,axL,c5)H(GB,Bx,jW)H(GC,aX,mv)_I(GD,u_,br)_I(GE,azJ,ar)_I(GF,v6,fG)H(GH,tN,arO)_I(GI,eh,l1)A(GJ,aDo,wu)G(GK,ayc,ar)A(GL,ay1,fP)G(GM,nR,auh)A(GN,gk,lZ)_I(GO,arz,wv)_I(GQ,ayf,ar)H(GR,aye,f6)G(GS,tM,arP)G(GT,gz,yP)_I(GU,arA,wr)H(GV,aya,ar)A(GX,ayX,f3)A(GY,nS,au7)A(GZ,gy,lX)A(G0,aDn,wA)A(G1,ut,ar)H(G2,arx,ea)H(G3,gB,aCl)_I(G4,aX,zJ)H(G5,asC,dU)H(G6,w5,ar)_I(G7,aAK,f1)H(G8,db,aAU)H(G9,aV,za)A(G_,ayh,eX)_I(Ha,dE,ar)G(Hb,kc,cV)G(Hc,ar6,nF)A(Hd,aZ,oh)H(He,km,ar)A(Hf,auo,cY)H(Hg,ar5,nG)G(Hh,aY,nx)\
_I(Hi,jY,ar)G(Hj,awf,fY)_I(Hk,tI,tx)_I(Hl,bc,oj)H(Hm,jv,ar)A(Hn,aAG,d7)A(Ho,tH,arQ)H(Hp,a5,ns)A(Hr,j0,ar)G(Hs,awi,fT)A(Ht,tF,arS)_I(Hu,bh,hw)H(Hv,i_,ar)H(Hw,atQ,cL)_I(Hx,jj,ty)A(Hy,bn,he)_I(HA,fj,ar)_I(HB,awo,cY)A(HC,at8,aDu)G(HD,bx,i6)H(HE,jc,ar)H(HF,axW,cV)_I(HG,at7,aDv)A(HH,bo,uj)A(HK,wO,ar)G(HL,xe,fZ)_I(HM,az6,aDS)H(HN,bo,no)H(HP,kA,ar)_I(HQ,wC,d3)_I(HR,azc,aDT)_I(HT,bx,nr)_I(HU,jy,ar)H(HV,awF,lh)A(HW,aDz,aud)G(HX,bn,os)H(HY,wW,ar)_I(H0,azC,lB)H(H1,aDw,at9)A(H2,bh,nv)A(H3,j3,ar)H(H4,awt,xb)H(H5,aDx,aua)G(H6,a5,mu)H(H7,vZ,ar)G(H8,axf,ku)A(H9,aDy,aub)H(H_,bc,nt)A(Ib,wD,ar)_I(Ic,xU,d3)G(Id,xN,tJ)_I(Ie,aY,nq)H(Ig,kE,ar)G(Ih,k0,fZ)G(Ii,az7,tK)H(Ij,aZ,om)A(Ik,v7,ar)G(Il,ayi,cd)H(Im,hj,tD)G(In,aV,hb)G(Io,vb,ar)G(Ip,vP,cR)H(Iq,nJ,ayE)H(Ir,aX,mr)\
A(Is,up,ar)G(It,au2,cL)A(Iu,nM,auc)H(Iv,a7,hd)H(Iw,ki,ar)H(Iy,axo,fT)G(Iz,nK,uC)G(IA,bk,hv)A(IC,jO,ar)_I(ID,ko,d7)G(IE,Bd,aA3)A(IF,a6,hf)G(IG,awg,ar)H(II,axj,fY)H(IJ,nL,uE)G(IK,bi,hu)_I(IL,aAP,ar)G(IM,xy,cR)G(IN,uV,vK)H(IO,bB,ms)H(IP,aw_,ar)G(IR,wi,cd)G(IS,ar7,vv)G(IT,bA,hc)_I(IV,wk,ar)G(IW,xf,dL)G(IX,az9,mN)_I(IY,bA,nn)G(I0,xQ,ar)H(I2,xX,kX)A(I3,aBa,mM)A(I4,bB,op)_I(I5,ax1,ar)G(I6,ax4,ku)_I(I7,ar3,aB0)A(I8,bi,nu)G(I9,awv,ar)H(Ja,axx,xb)A(Jb,ar2,aCz)_I(Jc,a6,mt)_I(Jd,kJ,ar)_I(Je,ayU,lB)A(Jf,tE,aBX)H(Jg,bk,nw)H(Jh,au1,ar)H(Ji,avI,lh)_I(Jj,ar4,aCy)_I(Jk,a7,ot)A(Jl,jg,ar)G(Jm,nD,kX)_I(Jn,aw0,aDU)A(Jo,aX,oo)H(Jq,xn,ar)H(Jr,k9,dL)H(Js,aAV,Bc)_I(Jt,aV,np)_I(Ju,av9,ar)H(Jv,vT,cd)_I(Jw,avi,uF)G(Jx,aZ,B4)H(Jy,axs,ar)H(Jz,avc,cR)_I(JA,tS,jC)H(JB,aY,AU)\
A(JC,kg,ar)G(JD,v3,cL)H(JE,auw,aDW)H(JF,bc,ok)G(JG,vI,ar)G(JH,ayl,fT)H(JI,Bi,Be)G(JJ,a5,oq)_I(JK,vD,ar)A(JM,ax8,d7)_I(JN,ast,at_)A(JO,bh,js)G(JP,atN,ar)H(JQ,axE,fY)_I(JR,avj,aDX)G(JS,bn,B8)_I(JT,j2,ar)G(JU,axq,cR)H(JV,aD8,ar1)H(JX,bx,i5)H(JY,atS,ar)G(JZ,axV,cd)H(J0,aux,tB)G(J1,bo,ui)A(J2,av8,ar)H(J3,axb,cd)G(J4,uF,nF)A(J5,aZ,en)G(J6,axt,ar)H(J8,asI,cR)G(J9,jC,nG)_I(J_,aY,gN)_I(Ka,atK,ar)G(Kb,auX,f2)_I(Kc,l8,arZ)A(Kd,eY,mD)H(Kf,vh,ar)A(Kg,axu,f7)A(Kh,mP,aDR)G(Ki,gl,ny)A(Kj,atH,ar)G(Kk,auU,kS)A(Kl,yY,arY)A(Kn,f9,mA)H(Ko,aw7,ar)H(Kp,axS,fB)_I(Kq,mQ,ar0)_I(Kr,nT,mB)_I(Ks,w9,ar)H(Kt,xC,kX)G(Ku,aA8,hk)A(Kv,aY,B9)G(Kw,fD,ar)G(Kx,ayL,dL)_I(Ky,az8,nN)_I(Kz,aZ,ol)A(KA,wy,ar)H(KB,kU,cV)H(KC,tC,auv)A(KD,aV,jq)G(KE,fh,ar)_I(KF,vc,cY)G(KG,ji,aD9)G(KH,aX,i7)\
_I(KI,uR,ar)G(KJ,awB,fY)_I(KK,mL,avk)_I(KL,a7,B6)G(KM,v5,ar)_I(KN,wt,d7)_I(KO,zW,asu)H(KP,bk,jr)_I(KQ,vl,ar)H(KR,axB,fT)H(KS,mJ,aA2)_I(KT,a6,Ca)H(KU,ayP,ar)H(KV,azz,cL)H(KW,mK,auz)A(KX,bi,atn)_I(KY,k7,ar)_I(KZ,k2,cY)_I(K1,aDY,asv)G(K2,bB,xs)H(K3,vx,ar)H(K4,aw2,cV)A(K5,nO,jV)A(K6,bA,ati)A(K7,vF,ar)G(K8,v9,cV)_I(K9,tC,mF)G(K_,aV,oi)G(Lb,nX,ar)A(Lc,uL,cY)H(Ld,ji,wh)A(Le,aX,eo)A(Lf,azL,ar)G(Lg,ay7,fB)H(Lh,aD1,arV)G(Li,eh,mC)H(Lk,ayd,ar)H(Ll,ay2,kS)G(Lm,ar_,at4)H(Ln,gk,mz)A(Lo,azH,ar)_I(Lp,ww,f7)G(Lq,aD0,at5)_I(Lr,gz,nz)G(Lt,ax_,ar)H(Lu,ayZ,f2)H(Lv,aCJ,at6)H(Lw,gy,mE)_I(Lx,uu,ar)A(Ly,ary,d3)G(Lz,gV,aCm)_I(LA,aX,uk)G(LB,kV,ar)H(LC,aAj,fZ)G(LE,gU,aAW)H(LF,aV,on)A(LG,dN,ar)A(LH,ke,cW)_I(LI,aEF,mG)A(LJ,aZ,BP)G(LK,gQ,ar)H(LL,av1,c2)A(LM,BF,mH)G(LN,aY,AG)\
A(LO,fq,ar)A(LP,awe,f4)G(LQ,tw,tY)_I(LR,bc,BV)G(LT,fa,ar)H(LU,aAH,d6)_I(LV,arK,tX)H(LW,a5,nf)_I(LX,wV,ar)A(LY,awh,fS)_I(LZ,arL,as0)_I(L1,bh,gH)G(L2,eU,ar)_I(L3,atR,cO)G(L4,tv,asX)A(L5,bn,g7)A(L6,jM,ar)G(L7,avt,c2)H(L8,tV,zS)G(L_,bx,AH)G(Ma,jd,ar)_I(Mb,axY,cW)G(Mc,asL,aCA)A(Md,bo,ug)_I(Mf,wM,ar)_I(Mg,xt,le)H(Mi,Bu,aAN)H(Mj,bo,n7)G(Ml,ky,ar)G(Mm,w6,dZ)H(Mn,BB,aAk)_I(Mo,bx,ne)A(Mq,jw,ar)_I(Mr,awE,ld)_I(Ms,aDA,asY)G(Mt,bn,od)G(Mu,wX,ar)G(Mv,aAc,lt)G(Mw,arF,t_)A(Mx,bh,ng)_I(Mz,j4,ar)_I(MA,aws,wZ)G(MB,arG,asQ)G(MC,a5,lP)G(MD,v1,ar)A(ME,axg,kl)_I(MF,aDB,asS)H(MG,bc,nj)_I(MJ,kP,ar)G(MK,k4,dZ)_I(ML,ua,xB)_I(MM,aY,g9)G(MO,kD,ar)_I(MP,kZ,le)_I(MQ,ud,aAC)H(MR,aZ,n6)_I(MU,kw,ar)A(MV,ayj,cN)H(MW,aC4,xA)G(MX,aV,de)H(MY,aA9,ar)A(MZ,aw4,cl)H(M0,Bz,uw)H(M1,aX,zy)\
_I(M3,uq,ar)A(M4,au3,cO)A(M5,at3,tZ)H(M6,a7,g8)G(M7,kI,ar)_I(M8,axn,fS)H(M9,uA,aEA)G(M_,bk,gI)_I(Nb,jP,ar)G(Nc,awA,d6)H(Nd,at2,aEu)A(Ne,a6,g_)H(Nf,vA,ar)_I(Ng,axh,f4)A(Nh,uB,asU)G(Ni,bi,BX)A(Nk,xP,ar)A(Nl,aAQ,cl)_I(Nm,auH,atW)H(Nn,bB,gG)G(No,ayO,ar)A(Np,azr,cN)_I(Nq,BJ,atV)G(Nr,bA,g5)A(Nu,wj,ar)_I(Nv,wN,fA)_I(Nw,Ay,az5)_I(Nx,bA,nd)H(Nz,xT,ar)A(NA,xW,fQ)A(NB,Av,aBc)A(NC,bB,mm)A(NE,ax3,ar)A(NF,ax5,kl)G(NG,BD,atX)A(NH,bi,ni)H(NI,aww,ar)_I(NJ,axy,wZ)H(NK,aEv,atZ)_I(NL,a6,lQ)A(NN,kK,ar)G(NP,azE,lt)H(NQ,auG,arB)H(NR,bk,nh)G(NS,auZ,ar)_I(NT,avH,ld)G(NU,BE,atY)_I(NV,a7,oe)_I(NW,je,ar)_I(NX,aDl,fQ)H(NY,aEs,asD)A(NZ,aX,ml)G(N1,xl,ar)A(N2,xG,fA)G(N3,aEr,aAY)_I(N4,aV,g6)A(N6,axU,ar)A(N7,vQ,cN)A(N8,avf,uc)G(N9,aZ,BN)G(N_,aDk,ar)A(Oa,avd,cl)A(Ob,uY,jl)H(Oc,aY,aC_)\
_I(Od,vz,ar)_I(Oe,ayQ,cO)G(Oh,aus,auE)H(Oi,bc,BU)H(Oj,uQ,ar)_I(Ok,awy,fS)G(Ol,Bk,auD)G(Om,a5,oc)A(On,xj,ar)H(Oo,aAb,d6)A(Op,avp,aEC)A(Oq,bh,AJ)H(Os,atO,ar)A(Ot,axD,f4)A(Ou,avh,aEy)G(Ov,bn,aEJ)A(Ow,avz,ar)_I(Ox,ava,cl)G(Oy,Bm,By)H(Oz,bx,AI)G(OA,atT,ar)_I(OB,axX,cN)G(OD,aur,Bt)G(OE,bo,uf)_I(OF,axT,ar)_I(OG,axd,cN)_I(OH,uc,mG)A(OI,aZ,el)H(OJ,awK,ar)_I(OK,asH,cl)_I(OL,jl,mH)_I(OM,aY,gF)A(OP,atJ,ar)A(OQ,auW,lf)A(OR,aD3,aCB)A(OS,eY,jn)G(OT,vi,ar)H(OU,axv,li)_I(OV,ar8,aDJ)G(OW,gl,n3)_I(OX,atG,ar)A(OY,auS,kR)_I(OZ,aug,aDK)A(O0,f9,jp)G(O1,aw8,ar)_I(O2,axQ,kt)A(O3,ar9,aDI)_I(O4,nT,n1)A(O5,ay9,ar)_I(O6,xM,fQ)H(O7,aAl,aED)A(O8,aY,BY)H(O9,fC,ar)A(O_,axP,fA)A(Pa,az3,aEG)_I(Pb,aZ,vf)_I(Pd,wz,ar)A(Pe,k3,cW)H(Pf,Bw,aAf)A(Pg,aV,n5)H(Ph,jG,ar)G(Pi,av4,c2)_I(Pj,nZ,aEd)G(Pk,aX,of)\
A(Pl,uS,ar)_I(Pm,awC,f4)G(Po,auF,avg)_I(Pp,a7,n9)H(Pq,ayT,ar)G(Pr,azB,d6)G(Ps,At,avm)H(Pt,bk,AL)A(Pu,vm,ar)A(Pv,axC,fS)A(Pw,aC5,aEc)_I(Px,a6,n_)G(Pz,vY,ar)A(PA,azy,cO)A(PB,aC7,aut)A(PC,bi,BW)A(PD,xV,ar)G(PE,ayF,c2)G(PF,Au,uZ)G(PG,bB,azp)G(PH,wp,ar)A(PI,aw1,cW)H(PK,nb,uX)A(PL,bA,BQ)_I(PM,vG,ar)A(PN,v_,cW)G(PO,Bw,xA)G(PP,aV,aEH)H(PQ,Bq,ar)H(PR,aw5,c2)H(PS,nZ,uw)A(PT,aX,em)_I(Cd,azK,ar)A(Ce,ay6,kt)G(Cf,auf,arN)G(Cg,eh,n2)G(Ch,ayb,ar)_I(Ci,ay0,kR)H(Cj,tO,aDF)H(Ck,gk,jo)_I(Cl,azI,ar)G(Cm,ay4,li)H(Cn,aue,aDH)_I(Co,gz,BL)H(Cp,ax9,ar)_I(Cq,ayY,lf)G(Cr,asc,arM)H(Cs,gy,jm)A(Cu,jA,ar)H(Cv,avK,dZ)_I(Cw,na,zP)_I(Cx,aX,nk)H(Cy,w4,ar)_I(Cz,aAJ,le)_I(CB,aC3,xJ)H(CC,aV,BR)X(aff,Of,aq)X(afg,Cb,as)X(agG,CJ,asl)E(ah6,CU,aF)X(iQ,C2,ac)E(apb,DD,aq)X(apk,DO,as)X(apt,DY,ayw)\
E(apC,D7,aC)X(iZ,Ef,ac)X(ajv,E4,aq)E(ajE,Fg,as)E(ajN,Fl,xa)E(ajW,Fs,aP)E(iR,Fy,ac)E(afA,Gm,aq)E(afB,Gx,as)E(afC,GG,aEP)E(afD,GP,aR)E(h4,GW,ac)E(agH,Hq,aq)E(agQ,Hz,as)E(agZ,HI,azn)X(ag8,HS,aC)X(iw,HZ,ac)X(afi,Ix,aq)E(afj,IH,as)X(afk,IQ,yZ)X(afl,I1,aF)X(h0,I_,ac)E(aml,JL,aq)X(amu,JW,as)X(amD,J7,asg)X(amM,Ke,aR)E(iV,Km,ac)X(afR,K0,aq)X(afS,La,as)X(afT,Lj,vN)X(afU,Ls,aP)E(h9,LD,ac)X(afh,L0,aq)E(afq,L9,as)E(afz,Mh,awR)E(afI,Mp,aP)X(h8,My,ac)E(aqA,M2,aq)E(aqJ,Na,as)E(aqS,Nj,atE)E(aq1,Ns,aR)X(i2,ND,ac)X(akV,N5,aq)X(ak4,Og,as)X(alc,Or,aBM)E(alm,OC,aF)E(iT,OO,ac)E(afJ,Pc,aq)X(afK,Pn,as)X(afL,Py,ays)E(afM,PJ,aC)E(h6,Cc,ac)E(ah7,Ct,aq)X(aif,CD,as)X(aio,CE,aCg)X(aix,CF,aR)X(iO,CG,ac)X(afr,CH,aq)X(afs,CI,as)E(aft,CK,azg)X(afu,CL,aP)X(h2,CM,ac)E(anM,CO,aq)E(anV,CP,as)\
E(an4,CQ,wg)X(aoc,CR,aC)E(iX,CS,ac)X(af0,CV,aq)E(af1,CW,as)E(af2,CX,Bg)X(af3,CY,aF)E(ia,CZ,ac)X(akU,C0,aq)X(amk,C1,as)X(anL,C3,avU)X(apa,C4,aH)X(i1,C5,ac)E(apT,C6,aq)X(ap2,C7,as)E(aqa,C8,aEn)X(aqj,C9,aI)X(i0,C_,ac)X(akc,Db,aq)E(akl,Dc,as)E(aku,Dd,aCc)X(akD,De,aS)E(iS,Df,ac)E(afE,Dg,aq)E(afF,Dh,as)X(afG,Di,aAt)X(afH,Dj,aT)E(h5,Dk,ac)E(aho,Dl,aq)E(ahx,Dm,as)X(ahG,Dn,aEQ)E(ahP,Do,aI)X(iH,Dp,ac)X(afm,Dq,aq)E(afn,Dr,as)X(afo,Ds,xr)E(afp,Dt,aH)X(h1,Du,ac)E(am3,Dv,aq)X(anb,Dw,as)E(anl,Dx,wI)E(anu,Dy,aT)E(iW,Dz,ac)X(afV,DA,aq)X(afW,DB,as)X(afX,DC,tR)E(afY,DE,aS)E(h_,DF,ac)X(afZ,DH,aq)E(af8,DI,as)E(agg,DJ,aso)X(agp,DK,aS)X(ik,DL,ac)E(arh,DN,aq)E(arq,DP,as)X(arr,DQ,ayv)X(ars,DR,aT)X(i3,DS,ac)X(alD,DT,aq)X(alM,DU,as)X(alV,DV,azU)X(al4,DW,aH)E(iU,DX,ac)E(afN,DZ,aq)\
X(afO,D0,as)E(afP,D1,aCY)X(afQ,D2,aI)E(h7,D3,ac)E(aiO,D4,aq)X(aiX,D5,as)E(ai6,D6,aAx)E(aje,D8,aT)X(iP,D9,ac)X(afv,D_,aq)X(afw,Ea,as)E(afx,Eb,aCd)E(afy,Ec,aS)X(h3,Ed,ac)E(aot,Ee,aq)E(aoC,Eg,as)X(aoL,Eh,aEj)E(aoU,Ei,aI)E(iY,Ej,ac)X(af4,El,aq)E(af5,Em,as)E(af6,En,vs)E(af7,Eo,aH)E(ib,Ep,ac)X(af9,Eq,aq)X(af_,Er,as)X(aga,Es,tQ)E(agb,Et,aF)X(ic,Eu,ac)E(ahg,Ev,aq)X(ahh,Ew,as)E(ahi,Ex,axI)E(ahj,Ey,aC)X(ix,Ez,ac)X(agI,EA,aq)E(agJ,EB,as)X(agK,EC,azW)E(agL,ED,aP)E(io,EE,ac)E(ahQ,EF,aq)E(ahR,EG,as)E(ahS,EH,aDb)E(ahT,EI,aR)E(iF,EJ,ac)E(agq,EK,aq)E(agr,EL,as)E(ags,EM,wH)X(agt,EN,aC)X(ii,EO,ac)X(ahy,EP,aq)E(ahz,EQ,as)E(ahA,ER,aCL)X(ahB,ES,aF)X(iB,ET,ac)E(ag0,EU,aq)X(ag1,EV,as)E(ag2,EW,asi)X(ag3,EX,aR)E(is,EY,ac)X(ah8,EZ,aq)X(ah9,E0,as)X(ah_,E1,axJ)X(aia,E2,aP)E(iK,E3,ac)\
X(agh,E5,aq)X(agi,E6,as)X(agj,E7,nU)E(agk,E_,aF)X(ig,Fa,ac)E(ahp,Fb,aq)X(ahq,Fc,as)E(ahr,Fd,wd)E(ahs,Fe,aC)X(iz,Ff,ac)X(agR,Fh,aq)E(agS,Fi,aQ)X(agT,Fj,aCh)X(agU,Fk,fc)E(iq,Fm,ac)E(ahY,Fn,aq)E(ahZ,Fo,aQ)X(ah0,Fp,azk)X(ah1,Fq,jD)E(iI,Fr,ac)E(agy,Ft,aq)E(agz,Fu,aQ)X(agA,Fv,aCj)E(agB,Fw,jT)X(il,Fx,ac)X(ahH,Fz,aq)E(ahI,FA,aQ)E(ahJ,FB,azY)E(ahK,FC,du)X(iD,FD,ac)E(ag9,FE,aq)E(ag_,FF,as)E(aha,FG,ayD)X(ahb,FH,aC)E(iu,FI,ac)X(aig,FJ,aq)E(aih,FK,as)X(aii,FL,asm)X(aij,FM,aF)E(iM,FN,ac)X(agc,FO,aq)X(agd,FP,as)X(age,FQ,avT)X(agf,FR,aH)X(ie,FS,ac)E(ahk,FT,aq)X(ahl,FU,as)X(ahm,FV,aEo)X(ahn,FW,aI)X(iy,FX,ac)X(agM,FY,aq)E(agN,FZ,as)X(agO,F0,aCM)X(agP,F1,aS)E(ip,F2,ac)E(ahU,F3,aq)E(ahV,F4,as)X(ahW,F5,aAu)X(ahX,F6,aT)E(iG,F7,ac)E(agu,F8,aq)E(agv,F_,as)X(agw,Ga,aDc)E(agx,Gb,aI)\
X(ij,Gc,ac)X(ahC,Gd,aq)E(ahD,Ge,as)E(ahE,Gf,aAo)E(ahF,Gg,aH)X(iC,Gh,ac)E(ag4,Gi,aq)X(ag5,Gj,as)X(ag6,Gk,azo)E(ag7,Gl,aT)E(it,Gn,ac)X(aib,Go,aq)X(aic,Gp,as)X(aid,Gq,aun)E(aie,Gr,aS)E(iL,Gs,ac)X(agl,Gt,aq)X(agm,Gu,as)X(agn,Gv,avV)X(ago,Gw,aH)X(ih,Gy,ac)E(aht,Gz,aq)X(ahu,GA,as)X(ahv,GB,aEp)X(ahw,GC,aI)X(iA,GD,ac)X(agV,GE,aq)E(agW,GF,aQ)X(agX,GH,aAz)E(agY,GI,dg)E(ir,GJ,ac)E(ah2,GK,aq)E(ah3,GL,aQ)E(ah4,GM,aCi)E(ah5,GN,jE)E(iJ,GO,ac)E(agC,GQ,aq)E(agD,GR,aQ)E(agE,GS,az1)X(agF,GT,eZ)X(im,GU,ac)X(ahL,GV,aq)E(ahM,GX,aQ)E(ahN,GY,aCZ)X(ahO,GZ,jk)X(iE,G0,ac)E(ahc,G1,aq)E(ahd,G2,as)X(ahe,G3,aEk)E(ahf,G4,aI)E(iv,G5,ac)X(aik,G6,aq)E(ail,G7,as)X(aim,G8,awU)E(ain,G9,aH)E(iN,G_,ac)X(aip,Ha,aq)X(aiq,Hb,at)E(air,Hc,ath)E(ais,Hd,aF)E(ajw,He,aq)X(ajx,Hf,at)E(ajy,Hg,ayy)E(ajz,Hh,aC)\
X(aiY,Hi,aq)E(aiZ,Hj,at)X(ai0,Hk,azh)E(ai1,Hl,aP)E(aj5,Hm,aq)E(aj6,Hn,at)X(aj7,Ho,aEW)E(aj8,Hp,aR)E(aiG,Hr,aq)E(aiH,Hs,at)X(aiI,Ht,ayp)X(aiJ,Hu,aC)X(ajO,Hv,aq)E(ajP,Hw,at)E(ajQ,Hx,aER)X(ajR,Hy,aF)E(ajf,HA,aq)X(ajg,HB,at)E(ajh,HC,aty)X(aji,HD,aR)X(akm,HE,aq)X(akn,HF,at)E(ako,HG,awP)X(akp,HH,aP)X(aiy,HK,aq)E(aiz,HL,at)X(aiA,HM,awS)E(aiB,HN,aP)E(ajF,HP,aq)E(ajG,HQ,at)X(ajH,HR,ase)E(ajI,HT,aR)X(ai7,HU,aq)X(ai8,HV,at)E(ai9,HW,atv)E(ai_,HX,aF)E(akd,HY,aq)X(ake,H0,at)E(akf,H1,ayq)E(akg,H2,aC)E(aiP,H3,aq)X(aiQ,H4,at)E(aiR,H5,aDf)X(aiS,H6,aR)X(ajX,H7,aq)X(ajY,H8,at)X(ajZ,H9,aze)X(aj0,H_,aP)E(ajn,Ib,aq)E(ajo,Ic,at)X(ajp,Id,we)X(ajq,Ie,aC)X(akv,Ig,aq)E(akw,Ih,at)X(akx,Ii,atq)X(aky,Ij,aF)X(ait,Ik,aq)X(aiu,Il,at)E(aiv,Im,avR)X(aiw,In,aH)E(ajA,Io,aq)X(ajB,Ip,at)X(ajC,Iq,aEl)X(ajD,Ir,aI)\
X(ai2,Is,aq)E(ai3,It,at)X(ai4,Iu,B7)X(ai5,Iv,aS)E(aj9,Iw,aq)E(aj_,Iy,at)E(aka,Iz,aAr)X(akb,IA,aT)E(aiK,IC,aq)E(aiL,ID,at)E(aiM,IE,aEV)E(aiN,IF,aI)X(ajS,IG,aq)E(ajT,II,at)E(ajU,IJ,xp)E(ajV,IK,aH)E(ajj,IL,aq)X(ajk,IM,at)X(ajl,IN,wJ)E(ajm,IO,aT)X(akq,IP,aq)X(akr,IR,at)E(aks,IS,asp)E(akt,IT,aS)X(aiC,IV,aq)E(aiD,IW,at)X(aiE,IX,asr)X(aiF,IY,aS)E(ajJ,I0,aq)E(ajK,I2,at)E(ajL,I3,ayu)X(ajM,I4,aT)X(aja,I5,aq)X(ajb,I6,at)E(ajc,I7,azR)X(ajd,I8,aH)E(akh,I9,aq)X(aki,Ja,at)X(akj,Jb,aDe)X(akk,Jc,aI)E(aiT,Jd,aq)X(aiU,Je,at)X(aiV,Jf,aAp)E(aiW,Jg,aT)X(aj1,Jh,aq)X(aj2,Ji,at)X(aj3,Jj,atw)E(aj4,Jk,aS)E(ajr,Jl,aq)E(ajs,Jm,at)E(ajt,Jn,atr)E(aju,Jo,aI)X(akz,Jq,aq)E(akA,Jr,at)X(akB,Js,awV)E(akC,Jt,aH)X(akE,Ju,aq)X(akF,Jv,at)E(akG,Jw,atg)E(akH,Jx,aF)E(alN,Jy,aq)X(alO,Jz,at)X(alP,JA,ayx)E(alQ,JB,aC)\
X(ald,JC,aq)E(ale,JD,at)X(alf,JE,azi)E(alg,JF,aP)E(amm,JG,aq)E(amn,JH,at)E(amo,JI,atu)E(amp,JJ,aR)E(akW,JK,aq)E(akX,JM,at)E(akY,JN,ayo)X(akZ,JO,aC)X(al5,JP,aq)E(al6,JQ,at)E(al7,JR,atm)X(al8,JS,aF)E(alv,JT,aq)X(alw,JU,at)X(alx,JV,atx)X(aly,JX,aR)X(amE,JY,aq)X(amF,JZ,at)E(amG,J0,awQ)X(amH,J1,aP)X(akM,J2,aq)X(akN,J3,at)E(akO,J4,B3)E(akP,J5,aF)E(alW,J6,aq)X(alX,J8,at)X(alY,J9,kB)E(alZ,J_,aC)X(aln,Ka,aq)E(alo,Kb,aU)E(alp,Kc,aDi)X(alq,Kd,fc)E(amv,Kf,aq)E(amw,Kg,aU)E(amx,Kh,azl)X(amy,Ki,jD)E(ak5,Kj,aq)E(ak6,Kk,aU)E(ak7,Kl,aDh)E(ak8,Kn,jT)X(amc,Ko,aq)E(amd,Kp,aU)X(ame,Kq,azZ)E(amf,Kr,du)E(alE,Ks,aq)E(alF,Kt,at)E(alG,Ku,ayB)X(alH,Kv,aC)X(amN,Kw,aq)E(amO,Kx,at)X(amP,Ky,atp)X(amQ,Kz,aF)X(akI,KA,aq)X(akJ,KB,at)E(akK,KC,avW)X(akL,KD,aH)E(alR,KE,aq)X(alS,KF,at)E(alT,KG,atA)X(alU,KH,aI)\
X(alh,KI,aq)E(ali,KJ,at)X(alj,KK,atl)X(alk,KL,aS)E(amq,KM,aq)E(amr,KN,at)X(ams,KO,aAs)X(amt,KP,aT)E(ak0,KQ,aq)E(ak1,KR,at)X(ak2,KS,att)E(ak3,KT,aI)X(al9,KU,aq)E(al_,KV,at)E(ama,KW,aAm)E(amb,KX,aH)E(alz,KY,aq)X(alA,KZ,at)E(alB,K1,xc)E(alC,K2,aT)X(amI,K3,aq)X(amJ,K4,at)E(amK,K5,atj)E(amL,K6,aS)X(akQ,K7,aq)X(akR,K8,at)E(akS,K9,avQ)X(akT,K_,aH)E(al0,Lb,aq)X(al1,Lc,at)E(al2,Ld,arv)X(al3,Le,aI)X(alr,Lf,aq)E(als,Lg,aU)E(alt,Lh,aAA)E(alu,Li,dg)E(amz,Lk,aq)E(amA,Ll,aU)X(amB,Lm,aDg)E(amC,Ln,jE)E(ak9,Lo,aq)E(ak_,Lp,aU)X(ala,Lq,az2)X(alb,Lr,eZ)X(amg,Lt,aq)E(amh,Lu,aU)X(ami,Lv,aDj)X(amj,Lw,jk)E(alI,Lx,aq)E(alJ,Ly,at)X(alK,Lz,auQ)E(alL,LA,aI)X(amR,LB,aq)E(amS,LC,at)X(amT,LE,vt)E(amU,LF,aH)X(amV,LG,aq)E(amW,LH,as)E(amX,LI,as6)E(amY,LJ,aF)E(an5,LK,aq)E(an6,LL,as)E(an7,LM,ayA)E(an8,LN,aC)\
X(anv,LO,aq)X(anw,LP,as)X(anx,LQ,azV)E(any,LR,aP)E(aoD,LT,aq)X(aoE,LU,as)X(aoF,LV,aEM)E(aoG,LW,aR)E(anc,LX,aq)X(ane,LY,as)X(anf,LZ,wG)X(ang,L1,aC)X(aol,L2,aq)X(aom,L3,as)E(aon,L4,BS)X(aoo,L5,aF)E(anN,L6,aq)E(anO,L7,as)E(anP,L8,asj)X(anQ,L_,aR)X(aoV,Ma,aq)E(aoW,Mb,as)E(aoX,Mc,awN)X(aoY,Md,aP)X(am4,Mf,aq)X(am5,Mg,as)X(am6,Mi,awO)E(am7,Mj,aP)E(aod,Ml,aq)X(aoe,Mm,as)X(aof,Mn,asf)E(aog,Mo,aR)X(anD,Mq,aq)E(anE,Mr,as)E(anF,Ms,atb)E(anG,Mt,aF)E(aoM,Mu,aq)E(aoN,Mv,as)E(aoO,Mw,ayr)E(aoP,Mx,aC)E(anm,Mz,aq)E(ann,MA,as)E(ano,MB,aCe)X(anp,MC,aR)X(aou,MD,aq)E(aov,ME,as)X(aow,MF,azf)X(aox,MG,aP)E(anW,MJ,aq)X(anX,MK,as)X(anY,ML,wf)X(anZ,MM,aC)X(ao3,MO,aq)X(ao4,MP,as)X(ao5,MQ,uh)X(ao6,MR,aF)X(amZ,MU,aq)E(am0,MV,as)E(am1,MW,avS)X(am2,MX,aH)E(an9,MY,aq)E(an_,MZ,as)X(aoa,M0,atf)X(aob,M1,aI)\
X(anz,M3,aq)X(anA,M4,as)X(anB,M5,aEK)X(anC,M6,aS)E(aoH,M7,aq)X(aoI,M8,as)E(aoJ,M9,aAq)X(aoK,M_,aT)E(anh,Nb,aq)X(ani,Nc,as)E(anj,Nd,aEL)E(ank,Ne,aI)X(aop,Nf,aq)X(aoq,Ng,as)E(aor,Nh,aAn)E(aos,Ni,aH)E(anR,Nk,aq)E(anS,Nl,as)X(anT,Nm,wK)E(anU,Nn,aT)X(aoZ,No,aq)E(ao0,Np,as)E(ao1,Nq,asn)E(ao2,Nr,aS)X(am8,Nu,aq)X(am9,Nv,as)X(am_,Nw,ass)X(ana,Nx,aS)E(aoh,Nz,aq)X(aoi,NA,as)E(aoj,NB,ayt)X(aok,NC,aT)X(anH,NE,aq)E(anI,NF,as)E(anJ,NG,azT)X(anK,NH,aH)E(aoQ,NI,aq)E(aoR,NJ,as)X(aoS,NK,aCX)X(aoT,NL,aI)E(anq,NN,aq)E(anr,NP,as)X(ans,NQ,aAv)E(ant,NR,aT)X(aoy,NS,aq)E(aoz,NT,as)X(aoA,NU,atd)E(aoB,NV,aS)E(an0,NW,aq)X(an1,NX,as)E(an2,NY,aEm)E(an3,NZ,aI)X(ao7,N1,aq)X(ao8,N2,as)X(ao9,N3,vr)E(ao_,N4,aH)X(apc,N6,aq)E(apd,N7,as)E(ape,N8,as4)E(apf,N9,aF)E(aqk,N_,aq)E(aql,Oa,as)X(aqm,Ob,ayz)E(aqn,Oc,aC)\
X(apL,Od,aq)X(apM,Oe,as)X(apN,Oh,w_)E(apO,Oi,aP)E(aqT,Oj,aq)X(aqU,Ok,as)E(aqV,Ol,ata)E(aqW,Om,aR)E(apu,On,aq)X(apv,Oo,as)E(apw,Op,azm)X(apx,Oq,aC)X(aqB,Os,aq)X(aqC,Ot,as)E(aqD,Ou,as8)X(aqE,Ov,aF)E(ap3,Ow,aq)E(ap4,Ox,as)X(ap5,Oy,ask)X(ap6,Oz,aR)X(aq_,OA,aq)E(ara,OB,as)E(arb,OD,awM)X(arc,OE,aP)X(apl,OF,aq)E(apm,OG,as)E(apn,OH,n4)E(apo,OI,aF)E(aqs,OJ,aq)E(aqt,OK,as)X(aqu,OL,kC)E(aqv,OM,aC)X(apU,OP,aq)X(apV,OQ,aQ)E(apW,OR,auM)X(apX,OS,fc)E(aq2,OT,aq)X(aq3,OU,aQ)E(aq4,OV,azj)X(aq5,OW,jD)E(apD,OX,aq)X(apE,OY,aQ)E(apF,OZ,auO)E(apG,O0,jT)X(aqK,O1,aq)X(aqL,O2,aQ)X(aqM,O3,azX)E(aqN,O4,du)E(aqb,O5,aq)X(aqc,O6,as)E(aqd,O7,ayC)X(aqe,O8,aC)X(ari,O9,aq)X(arj,O_,as)X(ark,Pa,uO)X(arl,Pb,aF)X(apg,Pd,aq)E(aph,Pe,as)E(api,Pf,j9)X(apj,Pg,aH)E(aqo,Ph,aq)E(aqp,Pi,as)E(aqq,Pj,ate)X(aqr,Pk,aI)\
X(apP,Pl,aq)X(apQ,Pm,as)X(apR,Po,as9)X(apS,Pp,aS)E(aqX,Pq,aq)X(aqY,Pr,as)X(aqZ,Ps,aAw)X(aq0,Pt,aT)E(apy,Pu,aq)X(apz,Pv,as)X(apA,Pw,as_)E(apB,Px,aI)X(aqF,Pz,aq)X(aqG,PA,as)E(aqH,PB,xq)E(aqI,PC,aH)E(ap7,PD,aq)E(ap8,PE,as)E(ap9,PF,axK)E(ap_,PG,aT)X(ard,PH,aq)E(are,PI,as)E(arf,PK,as7)E(arg,PL,aS)X(app,PM,aq)E(apq,PN,as)E(apr,PO,awW)X(aps,PP,aH)E(aqw,PQ,aq)E(aqx,PR,as)E(aqy,PS,B0)X(aqz,PT,aI)X(apY,Cd,aq)X(apZ,Ce,aQ)E(ap0,Cf,aAy)E(ap1,Cg,dg)E(aq6,Ch,aq)X(aq7,Ci,aQ)X(aq8,Cj,auN)E(aq9,Ck,jE)E(apH,Cl,aq)X(apI,Cm,aQ)X(apJ,Cn,az0)X(apK,Co,eZ)X(aqO,Cp,aq)X(aqP,Cq,aQ)X(aqQ,Cr,auL)X(aqR,Cs,jk)E(aqf,Cu,aq)X(aqg,Cv,as)X(aqh,Cw,aEN)E(aqi,Cx,aI)X(arm,Cy,aq)X(arn,Cz,as)X(aro,CB,awT)E(arp,CC,aH)O(SY,ah6,agG)O(SZ,SY,aff)O(S0,SZ,afg)O(S1,S0,iQ)N(qe,S1)Y(ob,0,0,qe)O(TF,anL,apa)O(TG,TF,akU)\
O(TH,TG,amk)O(TI,TH,i1)N(qf,TI)Y(ob,0,1,qf)O(Um,afI,afz)O(Un,Um,afh)O(Uo,Un,afq)O(Up,Uo,h8)N(qq,Up)Y(ob,0,2,qq)O(Uy,agg,agp)O(Uz,Uy,afZ)O(UA,Uz,af8)O(UB,UA,ik)N(qB,UB)Y(ob,0,3,qB)O(UC,ag8,agZ)O(UD,UC,agH)O(UE,UD,agQ)O(UF,UE,iw)N(qE,UF)Y(ob,0,4,qE)O(UG,ahG,ahP)O(UH,UG,aho)O(UI,UH,ahx)O(UJ,UI,iH)N(qF,UJ)Y(ob,0,5,qF)O(UK,aix,aio)O(UL,UK,ah7)O(UM,UL,aif)O(UN,UM,iO)N(qG,UN)Y(ob,0,6,qG)O(UO,ai6,aje)O(UP,UO,aiO)O(UQ,UP,aiX)O(UR,UQ,iP)N(qH,UR)Y(ob,0,7,qH)O(US,ajW,ajN)O(UT,US,ajv)O(UU,UT,ajE)O(UW,UU,iR)N(qI,UW)Y(ob,0,8,qI)O(UX,aku,akD)O(UY,UX,akc)O(UZ,UY,akl)O(U0,UZ,iS)N(qJ,U0)Y(ob,0,9,qJ)O(S2,alm,alc)O(S3,S2,akV)O(S4,S3,ak4)O(S5,S4,iT)N(qg,S5)Y(ob,0,10,qg)O(S6,alV,al4)O(S7,S6,alD)O(S8,S7,alM)O(S9,S8,iU)N(qh,S9)Y(ob,0,11,qh)\
O(S_,amM,amD)O(Ta,S_,aml)O(Tb,Ta,amu)O(Tc,Tb,iV)N(qi,Tc)Y(ob,0,12,qi)O(Td,anl,anu)O(Te,Td,am3)O(Tf,Te,anb)O(Tg,Tf,iW)N(qj,Tg)Y(ob,0,13,qj)O(Th,aoc,an4)O(Ti,Th,anM)O(Tj,Ti,anV)O(Tk,Tj,iX)N(qk,Tk)Y(ob,0,14,qk)O(Tl,aoL,aoU)O(Tm,Tl,aot)O(Tn,Tm,aoC)O(To,Tn,iY)N(ql,To)Y(ob,0,15,ql)O(Tp,apC,apt)O(Tq,Tp,apb)O(Tr,Tq,apk)O(Ts,Tr,iZ)N(qm,Ts)Y(ob,0,16,qm)O(Tt,aqa,aqj)O(Tu,Tt,apT)O(Tv,Tu,ap2)O(Tw,Tv,i0)N(qn,Tw)Y(ob,0,17,qn)O(Tx,aq1,aqS)O(Ty,Tx,aqA)O(Tz,Ty,aqJ)O(TA,Tz,i2)N(qo,TA)Y(ob,0,18,qo)O(TB,arr,ars)O(TC,TB,arh)O(TD,TC,arq)O(TE,TD,i3)N(qp,TE)Y(ob,0,19,qp)O(TJ,afl,afk)O(TK,TJ,afi)O(TL,TK,afj)O(TM,TL,h0)N(qr,TM)Y(ob,0,20,qr)O(TN,afo,afp)O(TO,TN,afm)O(TP,TO,afn)O(TQ,TP,h1)N(qs,TQ)Y(ob,0,21,qs)O(TR,afu,aft)O(TS,TR,afr)O(TT,TS,afs)O(TU,TT,h2)\
N(qt,TU)Y(ob,0,22,qt)O(TV,afx,afy)O(TW,TV,afv)O(TX,TW,afw)O(TY,TX,h3)N(qu,TY)Y(ob,0,23,qu)O(TZ,afD,afC)O(T0,TZ,afA)O(T1,T0,afB)O(T2,T1,h4)N(qv,T2)Y(ob,0,24,qv)O(T3,afG,afH)O(T4,T3,afE)O(T5,T4,afF)O(T6,T5,h5)N(qw,T6)Y(ob,0,25,qw)O(T7,afM,afL)O(T8,T7,afJ)O(T9,T8,afK)O(T_,T9,h6)N(qx,T_)Y(ob,0,26,qx)O(Ua,afP,afQ)O(Ub,Ua,afN)O(Uc,Ub,afO)O(Ud,Uc,h7)N(qy,Ud)Y(ob,0,27,qy)O(Ue,afU,afT)O(Uf,Ue,afR)O(Ug,Uf,afS)O(Uh,Ug,h9)N(qz,Uh)Y(ob,0,28,qz)O(Ui,afX,afY)O(Uj,Ui,afV)O(Uk,Uj,afW)O(Ul,Uk,h_)N(qA,Ul)Y(ob,0,29,qA)O(Uq,af3,af2)O(Ur,Uq,af0)O(Us,Ur,af1)O(Ut,Us,ia)N(qC,Ut)Y(ob,0,30,qC)O(Uu,af6,af7)O(Uv,Uu,af4)O(Uw,Uv,af5)O(Ux,Uw,ib)N(qD,Ux)Y(ob,0,31,qD)O(U1,agb,aga)O(U2,U1,af9)O(U3,U2,af_)O(U4,U3,ic)N(qK,U4)Y(ob,1,0,qK)O(VI,age,agf)O(VJ,VI,agc)\
O(VK,VJ,agd)O(VL,VK,ie)N(qL,VL)Y(ob,1,1,qL)O(Wp,agk,agj)O(Wq,Wp,agh)O(Wr,Wq,agi)O(Ws,Wr,ig)N(qW,Ws)Y(ob,1,2,qW)O(WB,agn,ago)O(WC,WB,agl)O(WD,WC,agm)O(WE,WD,ih)N(q7,WE)Y(ob,1,3,q7)O(WF,agt,ags)O(WG,WF,agq)O(WH,WG,agr)O(WI,WH,ii)N(q_,WI)Y(ob,1,4,q_)O(WJ,agw,agx)O(WK,WJ,agu)O(WL,WK,agv)O(WM,WL,ij)N(ra,WM)Y(ob,1,5,ra)O(WN,agB,agA)O(WO,WN,agy)O(WP,WO,agz)O(WQ,WP,il)N(rd,WQ)Y(ob,1,6,rd)O(WR,agE,agF)O(WS,WR,agC)O(WT,WS,agD)O(WU,WT,im)N(re,WU)Y(ob,1,7,re)O(WV,agL,agK)O(WW,WV,agI)O(WX,WW,agJ)O(WY,WX,io)N(rf,WY)Y(ob,1,8,rf)O(WZ,agO,agP)O(W0,WZ,agM)O(W1,W0,agN)O(W2,W1,ip)N(rg,W2)Y(ob,1,9,rg)O(U5,agU,agT)O(U6,U5,agR)O(U7,U6,agS)O(U8,U7,iq)N(qM,U8)Y(ob,1,10,qM)O(U9,agX,agY)O(U_,U9,agV)O(Va,U_,agW)O(Vb,Va,ir)N(qN,Vb)Y(ob,1,11,qN)\
O(Vc,ag3,ag2)O(Vd,Vc,ag0)O(Ve,Vd,ag1)O(Vf,Ve,is)N(qO,Vf)Y(ob,1,12,qO)O(Vg,ag6,ag7)O(Vh,Vg,ag4)O(Vi,Vh,ag5)O(Vj,Vi,it)N(qP,Vj)Y(ob,1,13,qP)O(Vk,ahb,aha)O(Vl,Vk,ag9)O(Vm,Vl,ag_)O(Vn,Vm,iu)N(qQ,Vn)Y(ob,1,14,qQ)O(Vo,ahe,ahf)O(Vp,Vo,ahc)O(Vq,Vp,ahd)O(Vr,Vq,iv)N(qR,Vr)Y(ob,1,15,qR)O(Vs,ahj,ahi)O(Vt,Vs,ahg)O(Vu,Vt,ahh)O(Vv,Vu,ix)N(qS,Vv)Y(ob,1,16,qS)O(Vw,ahm,ahn)O(Vx,Vw,ahk)O(Vy,Vx,ahl)O(Vz,Vy,iy)N(qT,Vz)Y(ob,1,17,qT)O(VA,ahs,ahr)O(VB,VA,ahp)O(VC,VB,ahq)O(VD,VC,iz)N(qU,VD)Y(ob,1,18,qU)O(VE,ahv,ahw)O(VF,VE,aht)O(VG,VF,ahu)O(VH,VG,iA)N(qV,VH)Y(ob,1,19,qV)O(VM,ahB,ahA)O(VN,VM,ahy)O(VO,VN,ahz)O(VP,VO,iB)N(qX,VP)Y(ob,1,20,qX)O(VQ,ahE,ahF)O(VR,VQ,ahC)O(VS,VR,ahD)O(VT,VS,iC)N(qY,VT)Y(ob,1,21,qY)O(VU,ahK,ahJ)O(VV,VU,ahH)O(VW,VV,ahI)O(VX,VW,iD)\
N(qZ,VX)Y(ob,1,22,qZ)O(VY,ahN,ahO)O(VZ,VY,ahL)O(V0,VZ,ahM)O(V1,V0,iE)N(q0,V1)Y(ob,1,23,q0)O(V2,ahT,ahS)O(V3,V2,ahQ)O(V4,V3,ahR)O(V5,V4,iF)N(q1,V5)Y(ob,1,24,q1)O(V6,ahW,ahX)O(V7,V6,ahU)O(V8,V7,ahV)O(V9,V8,iG)N(q2,V9)Y(ob,1,25,q2)O(V_,ah1,ah0)O(Wa,V_,ahY)O(Wb,Wa,ahZ)O(Wc,Wb,iI)N(q3,Wc)Y(ob,1,26,q3)O(Wd,ah4,ah5)O(We,Wd,ah2)O(Wf,We,ah3)O(Wg,Wf,iJ)N(q4,Wg)Y(ob,1,27,q4)O(Wh,aia,ah_)O(Wi,Wh,ah8)O(Wj,Wi,ah9)O(Wk,Wj,iK)N(q5,Wk)Y(ob,1,28,q5)O(Wl,aid,aie)O(Wm,Wl,aib)O(Wn,Wm,aic)O(Wo,Wn,iL)N(q6,Wo)Y(ob,1,29,q6)O(Wt,aij,aii)O(Wu,Wt,aig)O(Wv,Wu,aih)O(Ww,Wv,iM)N(q8,Ww)Y(ob,1,30,q8)O(Wx,aim,ain)O(Wy,Wx,aik)O(Wz,Wy,ail)O(WA,Wz,iN)N(q9,WA)Y(ob,1,31,q9)O(W3,ais,air)O(W4,W3,aip)O(W5,W4,aiq)O(W6,W5,iQ)N(rh,W6)Y(ob,2,0,rh)O(XN,aiv,aiw)O(XO,XN,ait)\
O(XP,XO,aiu)O(XQ,XP,i1)N(ri,XQ)Y(ob,2,1,ri)O(Yw,aiB,aiA)O(Yx,Yw,aiy)O(Yy,Yx,aiz)O(Yz,Yy,h8)N(rt,Yz)Y(ob,2,2,rt)O(YI,aiE,aiF)O(YJ,YI,aiC)O(YK,YJ,aiD)O(YL,YK,ik)N(rE,YL)Y(ob,2,3,rE)O(YM,aiJ,aiI)O(YN,YM,aiG)O(YO,YN,aiH)O(YP,YO,iw)N(rH,YP)Y(ob,2,4,rH)O(YQ,aiM,aiN)O(YR,YQ,aiK)O(YS,YR,aiL)O(YT,YS,iH)N(rI,YT)Y(ob,2,5,rI)O(YU,aiS,aiR)O(YV,YU,aiP)O(YW,YV,aiQ)O(YX,YW,iO)N(rJ,YX)Y(ob,2,6,rJ)O(YY,aiV,aiW)O(YZ,YY,aiT)O(Y0,YZ,aiU)O(Y1,Y0,iP)N(rK,Y1)Y(ob,2,7,rK)O(Y2,ai1,ai0)O(Y3,Y2,aiY)O(Y4,Y3,aiZ)O(Y5,Y4,iR)N(rL,Y5)Y(ob,2,8,rL)O(Y6,ai4,ai5)O(Y7,Y6,ai2)O(Y8,Y7,ai3)O(Y9,Y8,iS)N(rM,Y9)Y(ob,2,9,rM)O(W7,ai_,ai9)O(W8,W7,ai7)O(W9,W8,ai8)O(W_,W9,iT)N(rj,W_)Y(ob,2,10,rj)O(Xa,ajc,ajd)O(Xb,Xa,aja)O(Xc,Xb,ajb)O(Xd,Xc,iU)N(rk,Xd)Y(ob,2,11,rk)\
O(Xe,aji,ajh)O(Xf,Xe,ajf)O(Xg,Xf,ajg)O(Xi,Xg,iV)N(rl,Xi)Y(ob,2,12,rl)O(Xj,ajl,ajm)O(Xk,Xj,ajj)O(Xm,Xk,ajk)O(Xn,Xm,iW)N(rm,Xn)Y(ob,2,13,rm)O(Xo,ajq,ajp)O(Xp,Xo,ajn)O(Xq,Xp,ajo)O(Xr,Xq,iX)N(rn,Xr)Y(ob,2,14,rn)O(Xs,ajt,aju)O(Xt,Xs,ajr)O(Xu,Xt,ajs)O(Xw,Xu,iY)N(ro,Xw)Y(ob,2,15,ro)O(Xx,ajz,ajy)O(Xy,Xx,ajw)O(Xz,Xy,ajx)O(XA,Xz,iZ)N(rp,XA)Y(ob,2,16,rp)O(XB,ajC,ajD)O(XC,XB,ajA)O(XD,XC,ajB)O(XE,XD,i0)N(rq,XE)Y(ob,2,17,rq)O(XF,ajI,ajH)O(XG,XF,ajF)O(XH,XG,ajG)O(XI,XH,i2)N(rr,XI)Y(ob,2,18,rr)O(XJ,ajL,ajM)O(XK,XJ,ajJ)O(XL,XK,ajK)O(XM,XL,i3)N(rs,XM)Y(ob,2,19,rs)O(XR,ajR,ajQ)O(XS,XR,ajO)O(XT,XS,ajP)O(XU,XT,h0)N(ru,XU)Y(ob,2,20,ru)O(XV,ajU,ajV)O(XW,XV,ajS)O(XX,XW,ajT)O(XY,XX,h1)N(rv,XY)Y(ob,2,21,rv)O(XZ,aj0,ajZ)O(X0,XZ,ajX)O(X1,X0,ajY)O(X2,X1,h2)\
N(rw,X2)Y(ob,2,22,rw)O(X3,aj3,aj4)O(X4,X3,aj1)O(X5,X4,aj2)O(X6,X5,h3)N(rx,X6)Y(ob,2,23,rx)O(X7,aj8,aj7)O(X8,X7,aj5)O(X9,X8,aj6)O(X_,X9,h4)N(ry,X_)Y(ob,2,24,ry)O(Ya,aka,akb)O(Yb,Ya,aj9)O(Yc,Yb,aj_)O(Yd,Yc,h5)N(rz,Yd)Y(ob,2,25,rz)O(Ye,akg,akf)O(Yf,Ye,akd)O(Yg,Yf,ake)O(Yi,Yg,h6)N(rA,Yi)Y(ob,2,26,rA)O(Yj,akj,akk)O(Yk,Yj,akh)O(Ym,Yk,aki)O(Yn,Ym,h7)N(rB,Yn)Y(ob,2,27,rB)O(Yo,akp,ako)O(Yp,Yo,akm)O(Yq,Yp,akn)O(Yr,Yq,h9)N(rC,Yr)Y(ob,2,28,rC)O(Ys,aks,akt)O(Yt,Ys,akq)O(Yu,Yt,akr)O(Yv,Yu,h_)N(rD,Yv)Y(ob,2,29,rD)O(YA,aky,akx)O(YB,YA,akv)O(YC,YB,akw)O(YD,YC,ia)N(rF,YD)Y(ob,2,30,rF)O(YE,akB,akC)O(YF,YE,akz)O(YG,YF,akA)O(YH,YG,ib)N(rG,YH)Y(ob,2,31,rG)O(Y_,akH,akG)O(Za,Y_,akE)O(Zb,Za,akF)O(Zc,Zb,ic)N(rN,Zc)Y(ob,3,0,rN)O(ZR,akK,akL)O(ZS,ZR,akI)\
O(ZT,ZS,akJ)O(ZU,ZT,ie)N(rO,ZU)Y(ob,3,1,rO)O(aay,akP,akO)O(aaz,aay,akM)O(aaA,aaz,akN)O(aaB,aaA,ig)N(rZ,aaB)Y(ob,3,2,rZ)O(aaK,akS,akT)O(aaL,aaK,akQ)O(aaM,aaL,akR)O(aaN,aaM,ih)N(sc,aaN)Y(ob,3,3,sc)O(aaO,akZ,akY)O(aaP,aaO,akW)O(aaQ,aaP,akX)O(aaR,aaQ,ii)N(sf,aaR)Y(ob,3,4,sf)O(aaS,ak2,ak3)O(aaT,aaS,ak0)O(aaU,aaT,ak1)O(aaV,aaU,ij)N(sg,aaV)Y(ob,3,5,sg)O(aaW,ak8,ak7)O(aaX,aaW,ak5)O(aaY,aaX,ak6)O(aaZ,aaY,il)N(sh,aaZ)Y(ob,3,6,sh)O(aa0,ala,alb)O(aa1,aa0,ak9)O(aa2,aa1,ak_)O(aa3,aa2,im)N(si,aa3)Y(ob,3,7,si)O(aa4,alg,alf)O(aa5,aa4,ald)O(aa6,aa5,ale)O(aa7,aa6,io)N(sj,aa7)Y(ob,3,8,sj)O(aa8,alj,alk)O(aa9,aa8,alh)O(aa_,aa9,ali)O(aba,aa_,ip)N(sk,aba)Y(ob,3,9,sk)O(Zd,alq,alp)O(Ze,Zd,aln)O(Zf,Ze,alo)O(Zg,Zf,iq)N(rP,Zg)Y(ob,3,10,rP)O(Zh,alt,alu)O(Zi,Zh,alr)O(Zj,Zi,als)O(Zk,Zj,ir)N(rQ,Zk)Y(ob,3,11,rQ)\
O(Zl,aly,alx)O(Zm,Zl,alv)O(Zn,Zm,alw)O(Zo,Zn,is)N(rR,Zo)Y(ob,3,12,rR)O(Zp,alB,alC)O(Zq,Zp,alz)O(Zr,Zq,alA)O(Zs,Zr,it)N(rS,Zs)Y(ob,3,13,rS)O(Zt,alH,alG)O(Zu,Zt,alE)O(Zv,Zu,alF)O(Zw,Zv,iu)N(rT,Zw)Y(ob,3,14,rT)O(Zx,alK,alL)O(Zy,Zx,alI)O(Zz,Zy,alJ)O(ZA,Zz,iv)N(rU,ZA)Y(ob,3,15,rU)O(ZB,alQ,alP)O(ZC,ZB,alN)O(ZD,ZC,alO)O(ZE,ZD,ix)N(rV,ZE)Y(ob,3,16,rV)O(ZF,alT,alU)O(ZG,ZF,alR)O(ZH,ZG,alS)O(ZI,ZH,iy)N(rW,ZI)Y(ob,3,17,rW)O(ZJ,alZ,alY)O(ZK,ZJ,alW)O(ZL,ZK,alX)O(ZM,ZL,iz)N(rX,ZM)Y(ob,3,18,rX)O(ZN,al2,al3)O(ZO,ZN,al0)O(ZP,ZO,al1)O(ZQ,ZP,iA)N(rY,ZQ)Y(ob,3,19,rY)O(ZV,al8,al7)O(ZW,ZV,al5)O(ZX,ZW,al6)O(ZY,ZX,iB)N(r1,ZY)Y(ob,3,20,r1)O(ZZ,ama,amb)O(Z0,ZZ,al9)O(Z1,Z0,al_)O(Z2,Z1,iC)N(r2,Z2)Y(ob,3,21,r2)O(Z3,amf,ame)O(Z4,Z3,amc)O(Z5,Z4,amd)O(Z6,Z5,iD)\
N(r3,Z6)Y(ob,3,22,r3)O(Z7,ami,amj)O(Z8,Z7,amg)O(Z9,Z8,amh)O(Z_,Z9,iE)N(r4,Z_)Y(ob,3,23,r4)O(aaa,amp,amo)O(aab,aaa,amm)O(aac,aab,amn)O(aad,aac,iF)N(r5,aad)Y(ob,3,24,r5)O(aae,ams,amt)O(aaf,aae,amq)O(aag,aaf,amr)O(aah,aag,iG)N(r6,aah)Y(ob,3,25,r6)O(aai,amy,amx)O(aaj,aai,amv)O(aak,aaj,amw)O(aal,aak,iI)N(r7,aal)Y(ob,3,26,r7)O(aam,amB,amC)O(aan,aam,amz)O(aao,aan,amA)O(aap,aao,iJ)N(r_,aap)Y(ob,3,27,r_)O(aaq,amH,amG)O(aar,aaq,amE)O(aas,aar,amF)O(aat,aas,iK)N(sa,aat)Y(ob,3,28,sa)O(aau,amK,amL)O(aav,aau,amI)O(aaw,aav,amJ)O(aax,aaw,iL)N(sb,aax)Y(ob,3,29,sb)O(aaC,amQ,amP)O(aaD,aaC,amN)O(aaE,aaD,amO)O(aaF,aaE,iM)N(sd,aaF)Y(ob,3,30,sd)O(aaG,amT,amU)O(aaH,aaG,amR)O(aaI,aaH,amS)O(aaJ,aaI,iN)N(se,aaJ)Y(ob,3,31,se)O(abb,amY,amX)O(abc,abb,amV)O(abd,abc,amW)O(abe,abd,iQ)N(sl,abe)Y(ob,4,0,sl)O(abT,am1,am2)O(abU,abT,amZ)\
O(abV,abU,am0)O(abW,abV,i1)N(sn,abW)Y(ob,4,1,sn)O(acA,am7,am6)O(acB,acA,am4)O(acC,acB,am5)O(acD,acC,h8)N(sz,acD)Y(ob,4,2,sz)O(acM,am_,ana)O(acN,acM,am8)O(acO,acN,am9)O(acP,acO,ik)N(sK,acP)Y(ob,4,3,sK)O(acQ,ang,anf)O(acR,acQ,anc)O(acS,acR,ane)O(acT,acS,iw)N(sN,acT)Y(ob,4,4,sN)O(acU,anj,ank)O(acV,acU,anh)O(acW,acV,ani)O(acX,acW,iH)N(sO,acX)Y(ob,4,5,sO)O(acY,anp,ano)O(acZ,acY,anm)O(ac0,acZ,ann)O(ac1,ac0,iO)N(sP,ac1)Y(ob,4,6,sP)O(ac2,ans,ant)O(ac3,ac2,anq)O(ac4,ac3,anr)O(ac5,ac4,iP)N(sQ,ac5)Y(ob,4,7,sQ)O(ac6,any,anx)O(ac7,ac6,anv)O(ac8,ac7,anw)O(ac9,ac8,iR)N(sR,ac9)Y(ob,4,8,sR)O(ac_,anB,anC)O(ada,ac_,anz)O(adb,ada,anA)O(adc,adb,iS)N(sS,adc)Y(ob,4,9,sS)O(abf,anG,anF)O(abg,abf,anD)O(abh,abg,anE)O(abi,abh,iT)N(so,abi)Y(ob,4,10,so)O(abj,anJ,anK)O(abk,abj,anH)O(abl,abk,anI)O(abm,abl,iU)N(sp,abm)Y(ob,4,11,sp)\
O(abn,anQ,anP)O(abo,abn,anN)O(abp,abo,anO)O(abq,abp,iV)N(sq,abq)Y(ob,4,12,sq)O(abr,anT,anU)O(abs,abr,anR)O(abt,abs,anS)O(abu,abt,iW)N(sr,abu)Y(ob,4,13,sr)O(abv,anZ,anY)O(abw,abv,anW)O(abx,abw,anX)O(aby,abx,iX)N(ss,aby)Y(ob,4,14,ss)O(abz,an2,an3)O(abA,abz,an0)O(abB,abA,an1)O(abC,abB,iY)N(st,abC)Y(ob,4,15,st)O(abD,an8,an7)O(abE,abD,an5)O(abF,abE,an6)O(abG,abF,iZ)N(su,abG)Y(ob,4,16,su)O(abH,aoa,aob)O(abI,abH,an9)O(abJ,abI,an_)O(abK,abJ,i0)N(sw,abK)Y(ob,4,17,sw)O(abL,aog,aof)O(abM,abL,aod)O(abN,abM,aoe)O(abO,abN,i2)N(sx,abO)Y(ob,4,18,sx)O(abP,aoj,aok)O(abQ,abP,aoh)O(abR,abQ,aoi)O(abS,abR,i3)N(sy,abS)Y(ob,4,19,sy)O(abX,aoo,aon)O(abY,abX,aol)O(abZ,abY,aom)O(ab0,abZ,h0)N(sA,ab0)Y(ob,4,20,sA)O(ab1,aor,aos)O(ab2,ab1,aop)O(ab3,ab2,aoq)O(ab4,ab3,h1)N(sB,ab4)Y(ob,4,21,sB)O(ab5,aox,aow)O(ab6,ab5,aou)O(ab7,ab6,aov)O(ab8,ab7,h2)\
N(sC,ab8)Y(ob,4,22,sC)O(ab9,aoA,aoB)O(ab_,ab9,aoy)O(aca,ab_,aoz)O(acb,aca,h3)N(sD,acb)Y(ob,4,23,sD)O(acc,aoG,aoF)O(acd,acc,aoD)O(ace,acd,aoE)O(acf,ace,h4)N(sE,acf)Y(ob,4,24,sE)O(acg,aoJ,aoK)O(ach,acg,aoH)O(aci,ach,aoI)O(acj,aci,h5)N(sF,acj)Y(ob,4,25,sF)O(ack,aoP,aoO)O(acl,ack,aoM)O(acm,acl,aoN)O(acn,acm,h6)N(sG,acn)Y(ob,4,26,sG)O(aco,aoS,aoT)O(acp,aco,aoQ)O(acq,acp,aoR)O(acr,acq,h7)N(sH,acr)Y(ob,4,27,sH)O(acs,aoY,aoX)O(act,acs,aoV)O(acu,act,aoW)O(acv,acu,h9)N(sI,acv)Y(ob,4,28,sI)O(acw,ao1,ao2)O(acx,acw,aoZ)O(acy,acx,ao0)O(acz,acy,h_)N(sJ,acz)Y(ob,4,29,sJ)O(acE,ao6,ao5)O(acF,acE,ao3)O(acG,acF,ao4)O(acH,acG,ia)N(sL,acH)Y(ob,4,30,sL)O(acI,ao9,ao_)O(acJ,acI,ao7)O(acK,acJ,ao8)O(acL,acK,ib)N(sM,acL)Y(ob,4,31,sM)O(add,apf,ape)O(ade,add,apc)O(adf,ade,apd)O(adg,adf,ic)N(sT,adg)Y(ob,5,0,sT)O(adV,api,apj)O(adW,adV,apg)\
O(adX,adW,aph)O(adY,adX,ie)N(sU,adY)Y(ob,5,1,sU)O(aeC,apo,apn)O(aeD,aeC,apl)O(aeE,aeD,apm)O(aeF,aeE,ig)N(s5,aeF)Y(ob,5,2,s5)O(aeO,apr,aps)O(aeP,aeO,app)O(aeQ,aeP,apq)O(aeR,aeQ,ih)N(tf,aeR)Y(ob,5,3,tf)O(aeS,apx,apw)O(aeT,aeS,apu)O(aeU,aeT,apv)O(aeV,aeU,ii)N(ti,aeV)Y(ob,5,4,ti)O(aeW,apA,apB)O(aeX,aeW,apy)O(aeY,aeX,apz)O(aeZ,aeY,ij)N(tj,aeZ)Y(ob,5,5,tj)O(ae0,apG,apF)O(ae1,ae0,apD)O(ae2,ae1,apE)O(ae3,ae2,il)N(tk,ae3)Y(ob,5,6,tk)O(ae4,apJ,apK)O(ae5,ae4,apH)O(ae6,ae5,apI)O(ae7,ae6,im)N(tl,ae7)Y(ob,5,7,tl)O(ae8,apO,apN)O(ae9,ae8,apL)O(ae_,ae9,apM)O(afa,ae_,io)N(tm,afa)Y(ob,5,8,tm)O(afb,apR,apS)O(afc,afb,apP)O(afd,afc,apQ)O(afe,afd,ip)N(tn,afe)Y(ob,5,9,tn)O(adh,apX,apW)O(adi,adh,apU)O(adj,adi,apV)O(adk,adj,iq)N(sV,adk)Y(ob,5,10,sV)O(adl,ap0,ap1)O(adm,adl,apY)O(adn,adm,apZ)O(ado,adn,ir)N(sW,ado)Y(ob,5,11,sW)\
O(adp,ap6,ap5)O(adq,adp,ap3)O(adr,adq,ap4)O(ads,adr,is)N(sX,ads)Y(ob,5,12,sX)O(adt,ap9,ap_)O(adu,adt,ap7)O(adv,adu,ap8)O(adw,adv,it)N(sY,adw)Y(ob,5,13,sY)O(adx,aqe,aqd)O(ady,adx,aqb)O(adz,ady,aqc)O(adA,adz,iu)N(sZ,adA)Y(ob,5,14,sZ)O(adB,aqh,aqi)O(adC,adB,aqf)O(adD,adC,aqg)O(adE,adD,iv)N(s0,adE)Y(ob,5,15,s0)O(adF,aqn,aqm)O(adG,adF,aqk)O(adH,adG,aql)O(adI,adH,ix)N(s1,adI)Y(ob,5,16,s1)O(adJ,aqq,aqr)O(adK,adJ,aqo)O(adL,adK,aqp)O(adM,adL,iy)N(s2,adM)Y(ob,5,17,s2)O(adN,aqv,aqu)O(adO,adN,aqs)O(adP,adO,aqt)O(adQ,adP,iz)N(s3,adQ)Y(ob,5,18,s3)O(adR,aqy,aqz)O(adS,adR,aqw)O(adT,adS,aqx)O(adU,adT,iA)N(s4,adU)Y(ob,5,19,s4)O(adZ,aqE,aqD)O(ad0,adZ,aqB)O(ad1,ad0,aqC)O(ad2,ad1,iB)N(s6,ad2)Y(ob,5,20,s6)O(ad3,aqH,aqI)O(ad4,ad3,aqF)O(ad5,ad4,aqG)O(ad6,ad5,iC)N(s7,ad6)Y(ob,5,21,s7)O(ad7,aqN,aqM)O(ad8,ad7,aqK)O(ad9,ad8,aqL)O(ad_,ad9,iD)\
N(s8,ad_)Y(ob,5,22,s8)O(aea,aqQ,aqR)O(aeb,aea,aqO)O(aec,aeb,aqP)O(aed,aec,iE)N(s9,aed)Y(ob,5,23,s9)O(aee,aqW,aqV)O(aef,aee,aqT)O(aeg,aef,aqU)O(aeh,aeg,iF)N(s_,aeh)Y(ob,5,24,s_)O(aei,aqZ,aq0)O(aej,aei,aqX)O(aek,aej,aqY)O(ael,aek,iG)N(ta,ael)Y(ob,5,25,ta)O(aem,aq5,aq4)O(aen,aem,aq2)O(aeo,aen,aq3)O(aep,aeo,iI)N(tb,aep)Y(ob,5,26,tb)O(aeq,aq8,aq9)O(aer,aeq,aq6)O(aes,aer,aq7)O(aet,aes,iJ)N(tc,aet)Y(ob,5,27,tc)O(aeu,arc,arb)O(aev,aeu,aq_)O(aew,aev,ara)O(aex,aew,iK)N(td,aex)Y(ob,5,28,td)O(aey,arf,arg)O(aez,aey,ard)O(aeA,aez,are)O(aeB,aeA,iL)N(te,aeB)Y(ob,5,29,te)O(aeG,arl,ark)O(aeH,aeG,ari)O(aeI,aeH,arj)O(aeJ,aeI,iM)N(tg,aeJ)Y(ob,5,30,tg)O(aeK,aro,arp)O(aeL,aeK,arm)O(aeM,aeL,arn)O(aeN,aeM,iN)N(th,aeN)Y(ob,5,31,th)O(PU,qe,qf)O(PV,qq,qB)O(P2,qE,qF)O(P3,qG,qH)O(P4,qI,qJ)O(P5,qg,qh)O(P6,qi,qj)O(P7,qk,ql)\
O(P8,qm,qn)O(P9,qo,qp)O(PW,qr,qs)O(PX,qt,qu)O(PY,qv,qw)O(PZ,qx,qy)O(P0,qz,qA)O(P1,qC,qD)O(P_,PU,PV)O(Qa,P2,P3)O(Qb,P4,P5)O(Qc,P6,P7)O(Qd,P8,P9)O(Qe,PW,PX)O(Qf,PY,PZ)O(Qg,P0,P1)O(Qh,P_,Qa)O(Qi,Qb,Qc)O(Qj,Qd,Qe)O(Qk,Qf,Qg)O(Ql,Qh,Qi)O(Qm,Qj,Qk)O(Qn,Ql,Qm)_M(oa,0,Qn)O(Qo,qK,qL)O(Qp,qW,q7)O(Qw,q_,ra)O(Qx,rd,re)O(Qy,rf,rg)O(Qz,qM,qN)O(QA,qO,qP)O(QB,qQ,qR)O(QC,qS,qT)O(QD,qU,qV)O(Qq,qX,qY)O(Qr,qZ,q0)O(Qs,q1,q2)O(Qt,q3,q4)O(Qu,q5,q6)O(Qv,q8,q9)O(QE,Qo,Qp)O(QF,Qw,Qx)O(QG,Qy,Qz)O(QH,QA,QB)O(QI,QC,QD)O(QJ,Qq,Qr)O(QK,Qs,Qt)O(QL,Qu,Qv)O(QM,QE,QF)O(QN,QG,QH)O(QO,QI,QJ)O(QP,QK,QL)O(QQ,QM,QN)O(QR,QO,QP)O(QS,QQ,QR)_M(oa,1,QS)O(QT,rh,ri)O(QU,rt,rE)O(Q1,rH,rI)O(Q2,rJ,rK)O(Q3,rL,rM)O(Q4,rj,rk)O(Q5,rl,rm)O(Q6,rn,ro)\
O(Q7,rp,rq)O(Q8,rr,rs)O(QV,ru,rv)O(QW,rw,rx)O(QX,ry,rz)O(QY,rA,rB)O(QZ,rC,rD)O(Q0,rF,rG)O(Q9,QT,QU)O(Q_,Q1,Q2)O(Ra,Q3,Q4)O(Rb,Q5,Q6)O(Rc,Q7,Q8)O(Rd,QV,QW)O(Re,QX,QY)O(Rf,QZ,Q0)O(Rg,Q9,Q_)O(Rh,Ra,Rb)O(Ri,Rc,Rd)O(Rj,Re,Rf)O(Rk,Rg,Rh)O(Rl,Ri,Rj)O(Rm,Rk,Rl)_M(oa,2,Rm)O(Rn,rN,rO)O(Ro,rZ,sc)O(Rv,sf,sg)O(Rw,sh,si)O(Rx,sj,sk)O(Ry,rP,rQ)O(Rz,rR,rS)O(RA,rT,rU)O(RB,rV,rW)O(RC,rX,rY)O(Rp,r1,r2)O(Rq,r3,r4)O(Rr,r5,r6)O(Rs,r7,r_)O(Rt,sa,sb)O(Ru,sd,se)O(RD,Rn,Ro)O(RE,Rv,Rw)O(RF,Rx,Ry)O(RG,Rz,RA)O(RH,RB,RC)O(RI,Rp,Rq)O(RJ,Rr,Rs)O(RK,Rt,Ru)O(RL,RD,RE)O(RM,RF,RG)O(RN,RH,RI)O(RO,RJ,RK)O(RP,RL,RM)O(RQ,RN,RO)O(RR,RP,RQ)_M(oa,3,RR)O(RS,sl,sn)O(RT,sz,sK)O(R6,sN,sO)O(R7,sP,sQ)O(R8,sR,sS)O(R9,so,sp)O(R_,sq,sr)O(Sa,ss,st)\
O(Sb,su,sw)O(Sc,sx,sy)O(RU,sA,sB)O(RV,sC,sD)O(RW,sE,sF)O(RX,sG,sH)O(RY,sI,sJ)O(RZ,sL,sM)O(Sd,RS,RT)O(Se,R6,R7)O(Sf,R8,R9)O(Sg,R_,Sa)O(Sh,Sb,Sc)O(Si,RU,RV)O(Sj,RW,RX)O(Sk,RY,RZ)O(Sl,Sd,Se)O(Sm,Sf,Sg)O(Sn,Sh,Si)O(So,Sj,Sk)O(Sp,Sl,Sm)O(Sq,Sn,So)O(Sr,Sp,Sq)_M(oa,4,Sr)O(Ss,sT,sU)O(St,s5,tf)O(SA,ti,tj)O(SB,tk,tl)O(SC,tm,tn)O(SD,sV,sW)O(SE,sX,sY)O(SF,sZ,s0)O(SG,s1,s2)O(SI,s3,s4)O(Su,s6,s7)O(Sv,s8,s9)O(Sw,s_,ta)O(Sx,tb,tc)O(Sy,td,te)O(Sz,tg,th)O(SJ,Ss,St)O(SK,SA,SB)O(SL,SC,SD)O(SM,SE,SF)O(SN,SG,SI)O(SO,Su,Sv)O(SP,Sw,Sx)O(SQ,Sy,Sz)O(SR,SJ,SK)O(SS,SL,SM)O(ST,SN,SO)O(SU,SP,SQ)O(SV,SR,SS)O(SW,ST,SU)O(SX,SV,SW)_M(oa,5,SX)\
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
X(cD,j,ab)X(ey,d,ag)X(bn,k,l)X(bf,ag,ai)X(ar,h,i)X(aq,h,ai)X(au,i,j)X(vW,n,o)X(axc,S,ac)X(ft,e,w)X(bR,d,e)X(bc,ab,ac)X(axf,z,S)X(axq,g,w)X(xd,h,k)X(ayd,h,ac)X(azl,e,z)X(dj,ad,cD)X(hZ,i,cD)X(bj,z,ey)X(dk,ad,ey)X(a9,ad,bf)X(aP,l,bf)X(aQ,bn,bf)X(arU,bf,aq)X(ar_,x,vW)X(sW,g,axc)X(ass,o,ft)X(bb,ar,xd)X(av,x,xd)X(eY,i,dj)X(at5,ac,hZ)X(ay,ad,bj)X(ax,bR,dk)X(as,bn,a9)X(at,l,a9)X(by,ag,ar_)X(fd,axf,ass)X(dF,sW,ay)X(aA,d,ax)X(fk,ad,by)X(dI,ai,fd)X(j3,dk,dF)X(j4,ad,dF)X(axe,vW,j3)X(v8,arU,j3)X(fD,at5,j3)X(wM,cD,axe)X(ch,ab,v8)X(ayM,j,wM)X(xU,e,ch)X(le,ad,ch)X(cC,fD,ch)X(bs,axq,ayM)X(y_,e,le)X(ck,i,cC)G(bU,k,l)G(ei,l,n)_I(mM,l,a9)H(et,dk,aa)A(eb,d,e)_I(mG,l,bf)H(mH,ey,aa)A(mU,bn,a9)\
A(np,bn,bf)X(wc,j,et)X(aC,n,mM)X(bw,n,mG)X(dB,ab,mH)X(aG,ab,et)X(kg,n,bU)X(aD,et,mH)X(rJ,ei,bn)X(h3,aa,wc)X(aw,l,aC)X(rT,i,aC)X(aqz,ad,aC)X(sF,aa,dB)X(dq,ad,aG)X(aW,aG,ft)X(cI,eb,bR)X(aB,mU,kg)X(bx,np,kg)X(aK,cD,h3)X(uA,ab,h3)X(uD,l,rT)X(jv,bw,a9)X(ca,bw,aP)X(cb,ft,dq)X(avC,aQ,aB)X(aJ,bn,aB)X(vu,a9,aB)X(vy,a9,bx)X(cM,aD,bx)X(cQ,e,aK)X(a4,bR,uA)X(bm,ft,uA)X(aw4,bf,uD)X(j0,aB,as)X(aw5,i,jv)X(vQ,aP,jv)X(az,aw,at)X(cs,rJ,by)X(vS,mM,fd)X(j2,mG,fd)X(fm,e,vu)X(vU,i,vy)X(fp,eb,dF)X(axb,cI,dF)X(dK,d,cQ)X(ct,n,a4)X(aM,x,a4)X(j5,z,a4)X(vX,kg,a4)X(vY,dk,a4)X(a5,i,a4)X(cR,d,a4)X(aX,d,bm)X(ce,ad,bm)X(a6,i,bm)X(j6,i,j0)X(bB,bR,j0)X(vZ,i,vQ)X(aL,l,az)X(j7,i,az)X(dL,e,az)X(j8,j,cs)X(v1,ad,cs)\
X(dO,ei,vS)X(cS,aP,vS)X(dP,ei,dI)X(dQ,ei,j2)X(dR,bf,j2)X(v_,ad,fp)X(wb,cI,j4)X(cf,ad,ct)X(dS,l,ct)X(axk,i,ct)X(axl,aa,ct)X(axm,d,ct)X(a_,i,aM)X(bd,aa,aM)X(bC,ad,aM)X(aH,ay,aM)X(kf,aa,j5)X(axn,d,j5)X(fE,aB,vX)X(wd,z,a5)X(a7,d,a5)X(bD,aa,aX)X(cU,ad,aX)X(cw,i,aX)X(cx,i,ce)X(axp,ad,j6)X(axr,bn,j6)X(cA,vU,vZ)X(axs,ad,aL)X(axt,l,j7)X(axu,bf,j7)X(cg,a9,dL)X(dU,l,dO)X(wz,d,cS)X(fN,d,dQ)X(wA,d,dR)X(wO,et,v8)X(wQ,dB,fD)X(cB,i,cf)X(wW,l,cf)X(wX,d,cf)X(wY,bU,cf)X(wZ,aa,cf)X(axZ,aD,cf)X(w3,dI,cf)X(fS,d,dS)X(w4,i,dS)X(ax1,aa,dS)X(aT,aa,a_)X(aU,d,a_)X(bE,ad,a_)X(aR,ay,a_)X(bF,ad,bd)X(aS,ay,bd)X(aY,d,bd)X(fT,aD,bC)X(ax2,d,kf)X(kQ,ay,kf)X(kR,i,fE)X(w5,aa,fE)X(ax3,d,fE)X(kS,aa,wd)X(bS,ad,bD)X(be,i,bD)\
X(kT,d,bD)X(cj,i,cU)X(d0,d,dU)X(xT,rJ,wM)X(cX,eb,ch)X(xW,i,wQ)X(cZ,d,cB)X(c1,aa,cB)X(lf,l,cB)X(lg,bU,cB)X(ayQ,aD,cB)X(xY,dI,cB)X(lh,dP,wW)X(ayR,aD,wX)X(ayS,aD,wZ)X(ge,aa,fS)X(x0,ad,fS)X(x2,i,fS)X(x3,dP,w4)X(bq,ad,aT)X(bT,d,aT)X(bh,ad,aU)X(aE,ay,aU)X(gf,aD,bE)X(gg,aD,bF)X(gh,d,fT)X(aZ,bR,kQ)X(lk,aa,kR)X(ayT,d,kR)X(x5,d,w5)X(x6,d,kS)X(bG,i,bS)X(go,l,d0)X(lF,ad,cX)X(gr,bR,cX)X(zc,cI,xW)X(c5,aa,cZ)X(lY,bU,cZ)X(zd,l,cZ)X(lZ,ad,cZ)X(azZ,aD,cZ)X(gt,l,c1)X(l0,bU,c1)X(l1,ad,c1)X(az0,aD,c1)X(zg,dI,c1)X(az1,aD,lf)X(l2,dP,lf)X(az2,cM,lg)X(l4,ad,lh)X(az3,i,ge)X(zn,l,ge)X(zo,aD,x0)X(aI,bj,bq)X(l8,aD,bq)X(bi,i,bh)X(bH,aa,bh)X(l9,aD,bh)X(aN,aa,aE)X(c_,ay,gf)X(l_,ay,gg)X(ma,az,aZ)X(az5,d,lk)X(zr,aB,lk)\
X(az6,aB,x5)X(zs,aa,x6)X(gw,aD,bG)X(mi,dB,bs)X(As,bR,lF)X(aqd,i,zc)X(rz,l,c5)X(rA,bU,c5)X(aqe,ad,c5)X(rB,i,c5)X(aqf,aD,c5)X(rC,i,lY)X(aqg,cM,lY)X(aqh,aD,zd)X(aqi,bU,lZ)X(h0,ad,gt)X(ez,i,gt)X(aqj,aD,gt)X(h1,i,l0)X(aqk,cM,l0)X(aV,n,l1)X(rF,aa,l2)X(aqq,d,zo)X(bu,ad,bi)X(aO,bj,bi)X(bk,aa,bi)X(h4,aD,bH)X(aF,i,aN)X(dl,d,c_)X(h5,aa,c_)X(h6,i,c_)X(h7,ad,zs)X(h8,d,gw)X(cE,i,gw)X(aqO,j2,mi)X(arA,aD,rz)X(arB,cM,rA)X(arC,aD,rB)X(iz,cM,rC)X(iA,dP,h0)X(sD,d,ez)X(arD,aD,ez)X(sE,dP,ez)X(arE,d,h1)X(arF,cM,h1)X(cl,au,aV)X(iB,dk,aV)X(ba,d,aV)X(iD,gh,bu)X(iE,aD,bk)X(arJ,az,bk)X(eG,aa,dl)X(iF,i,dl)X(sN,aa,h7)X(arL,i,h7)X(eH,d,cE)X(eI,aa,cE)X(iN,l,aqO)X(asE,d,iz)X(asF,aa,iz)X(th,i,iA)X(asH,aD,sD)X(iY,d,cl)X(tj,aa,iB)\
X(asU,vY,iD)X(asV,kQ,iD)X(iZ,iB,iD)X(i0,i,eG)X(asY,i,sN)X(i1,aa,eH)X(eO,i,eI)X(ty,aa,iN)X(i5,ayd,tj)X(tW,aa,iZ)X(tX,d,iZ)X(jc,d,eO)X(ug,aD,i5)X(at1,d,i5)X(uy,d,tW)X(aug,i,tX)X(uN,i,ug)X(au6,i,uy)X(vl,d,uN)X(av1,i,vl)_I(my,n,bU)H(mT,au,j7)H(gQ,hZ,aG)H(nE,aqe,aC)_I(ex,ay,x6)G(Bm,j,az)H(gG,h3,cD)H(mE,axm,aC)_I(eh,ay,axn)H(CJ,au,aw4)A(gI,eY,aK)_I(gJ,cZ,aw)H(dd,bj,h7)G(D6,j,axs)G(gK,dj,aG)_I(mR,rB,aw)H(de,bj,asY)_I(gN,dj,aK)_I(m_,wX,aw)A(df,bj,arL)H(gO,eY,aG)_I(nk,c5,aw)A(dg,bj,sN)A(gP,cD,wc)G(nw,zn,aC)A(dh,ay,ax2)_I(gR,hZ,aK)G(nB,lZ,aC)A(ew,ay,zs)G(mz,axk,aC)A(ec,wd,ay)G(mA,axl,aC)A(ed,kf,ay)A(mB,c1,aw)G(da,bj,iB)A(gF,cf,aw)G(db,bj,vY)A(Bp,wZ,aw)_I(ee,bj,kQ)A(mC,cB,aw)_I(dc,bj,tj)H(mD,ct,aC)H(ef,j5,ay)H(mF,l1,aC)\
H(eg,kS,ay)A(gH,au,axt)A(Ct,lZ,aw)_I(Cz,j,aL)A(CB,zn,aw)A(CI,au,aw5)G(ej,eY,dB)G(mI,aqf,bw)A(ek,tX,ay)_I(CP,j,jv)A(el,dj,sF)G(mJ,ayR,bw)A(em,au6,ay)H(en,dj,dB)G(mK,arC,bw)_I(eo,aug,ay)_I(ep,eY,sF)G(mL,azZ,bw)_I(eq,uy,ay)_I(mN,l1,aw)_I(D2,ct,aw)H(mO,ayQ,bw)G(er,ay,tW)H(mP,ayS,bw)G(gL,ay,asV)H(mQ,axZ,bw)_I(es,ay,asU)H(mS,az0,bw)_I(gM,ay,iZ)H(Fm,au,axr)H(mV,az5,aB)G(mW,j,vu)H(mX,ax3,aB)A(Fv,au,axp)G(mY,lY,aJ)_I(mZ,j,avC)G(na,arE,aJ)G(nb,rC,aJ)G(nc,rA,aJ)G(nd,x5,aB)G(ne,ayT,aB)G(nf,kR,aB)G(ng,w5,aB)H(nh,l0,aJ)H(ni,wY,aJ)H(nj,h1,aJ)H(nl,lg,aJ)H(nm,fE,aB)H(nn,lk,aB)H(eu,au,j6)H(HA,aqi,aJ)G(no,j,j0)H(HF,az6,aJ)A(nq,au,vU)G(nr,arB,bx)_I(ns,j,vy)G(nt,iz,bx)G(nu,asF,bx)G(nv,aqg,bx)G(IH,zr,aJ)G(IM,vX,aJ)H(nx,az2,bx)H(ny,arF,bx)H(nz,asE,bx)\
H(nA,aqk,bx)A(nC,au,uD)_I(nD,az3,aL)_I(nF,j,aw)_I(gS,fS,aL)H(nG,au,axu)A(nH,zd,az)G(nI,j,aqz)A(nJ,sD,az)A(nK,x0,az)A(nL,rz,az)A(nM,ge,aL)A(nN,x2,aL)A(nO,w4,aL)A(nP,ax1,aL)_I(nQ,gt,az)_I(nR,wW,az)_I(nS,ez,az)_I(nT,lf,az)_I(nU,dS,aL)_I(nV,h0,aL)A(di,au,rT)_I(L5,x2,az)_I(nW,j,aC)_I(L_,ge,az)H(nX,au,vZ)A(nY,arA,ca)G(nZ,j,vQ)A(gT,zo,ca)A(n0,asH,ca)A(n1,aqh,ca)A(Nf,h0,az)A(Nl,dS,az)_I(n2,az1,ca)_I(n3,arD,ca)_I(n4,aqq,ca)_I(n5,aqj,ca)X(bg,k,Bm)X(br,k,mW)X(bt,k,D6)X(bI,k,mZ)X(bl,k,nF)X(cH,k,CP)X(dr,k,ns)X(ji,k,Cz)X(uL,k,no)X(bM,k,nI)X(vO,k,nW)X(dH,k,nZ)X(axj,my,mU)X(wk,gQ,eg)X(wn,gG,ef)X(wt,gO,dg)X(axz,gI,dc)X(axE,gO,da)X(axG,gK,ee)X(axQ,gK,de)X(wG,gQ,ex)X(wL,gI,dd)X(wN,gP,ed)X(wV,gN,db)X(ax0,gN,df)X(kP,gR,ew)X(w6,gR,ec)\
X(kV,gG,eh)X(xc,gP,dh)X(k5,en,gL)X(k9,ej,gM)X(ayp,ep,eq)X(ays,el,es)X(xC,en,eo)X(ayI,ep,er)X(xL,el,em)X(xS,ej,ek)X(xV,dd,mY)X(xX,de,na)X(xZ,dd,nH)X(x4,dg,nL)X(x7,df,nK)X(x_,de,nJ)X(yd,dc,nT)X(yi,ee,nS)X(ym,db,nR)X(yp,da,nQ)X(yw,ef,nU)X(yB,dh,nd)X(azx,ed,ng)X(azB,ee,nj)X(yN,eh,mX)X(yP,m_,df)X(yT,df,nb)X(yU,dh,nM)X(y3,ed,nP)X(za,ex,mV)X(ze,eg,nn)X(zh,nk,dg)X(zm,mB,da)X(zq,dg,nc)X(zt,da,nh)X(zx,ew,ne)X(zE,gJ,dd)X(zI,ex,nD)X(zL,eg,nV)X(zO,ew,nN)X(zT,ec,nO)X(zY,ef,nm)X(zZ,ec,nf)X(Ab,mC,dc)X(Ai,gF,db)X(An,dc,nl)X(Ar,db,ni)X(aA2,di,Nf)X(aA6,j,IH)X(rn,eh,gS)X(bJ,j,bg)X(bV,j,br)X(bW,j,bt)X(bX,j,bI)X(bY,j,bl)X(dp,j,cH)X(eF,j,dr)X(ix,j,ji)X(arv,D2,ji)X(sC,j,uL)X(bZ,j,bM)X(sO,j,vO)X(eJ,j,dH)X(cm,gQ,bc)\
X(cn,gG,bc)X(co,gI,bc)X(b_,gK,bc)X(cq,gN,bc)X(cr,gO,bc)X(cJ,gP,bc)X(cK,gR,bc)X(tC,ej,bc)X(tE,el,bc)X(tK,en,bc)X(tR,ep,bc)X(atE,mD,wn)X(atK,gF,wV)X(uZ,dh,sW)X(dA,aG,cm)X(jJ,aG,b_)X(ff,aG,cr)X(cL,aG,cJ)X(bK,mT,bb)X(bL,CJ,bb)X(jQ,gH,bb)X(cO,CI,bb)X(bN,Fm,bb)X(bz,Fv,bb)X(vJ,eu,bb)X(dD,nq,bb)X(bO,nC,bb)X(bP,nG,bb)X(vN,di,bb)X(dE,nX,bb)X(jY,bg,av)X(vP,mT,ay)X(fi,co,aK)X(jZ,cq,aK)X(cP,cK,aK)X(dG,cn,aK)X(fj,bJ,by)X(j1,arv,by)X(aw6,ix,by)X(aw7,mN,by)X(aw8,Ct,by)X(fl,bt,by)X(vR,ay,uZ)X(vT,axj,fd)X(bo,au,bK)X(bQ,au,bL)X(vV,au,jQ)X(dJ,au,cO)X(bp,au,bN)X(cc,au,bz)X(aw9,au,vJ)X(fn,au,dD)X(bA,au,bO)X(cd,au,bP)X(aw_,au,vN)X(fo,au,dE)X(axa,ex,dF)X(fq,nF,cs)X(fr,nI,cs)X(v0,nW,cs)X(axd,L5,cs)X(fs,mE,fj)X(fu,nw,fj)X(dM,mD,fj)\
X(fv,mA,fj)X(v2,cH,fk)X(v3,dp,fk)X(v5,cO,fk)X(j9,CB,aw6)X(j_,jQ,aw8)X(fw,m_,fl)X(dN,gF,fl)X(ka,mR,fl)X(fx,Bp,fl)X(v6,e,vR)X(fy,my,dI)X(cT,aQ,vT)X(cu,a9,vT)X(fz,cP,fm)X(fA,cL,fm)X(kb,cJ,fm)X(kc,cK,fm)X(fB,by,bo)X(fC,by,bQ)X(kd,aw7,vV)X(v7,fk,dJ)X(ke,ef,fp)X(v9,eg,fp)X(axg,ec,fp)X(axh,ed,axb)X(axi,dd,j4)X(wa,df,j4)X(axo,j1,aX)X(kh,fi,bB)X(ki,jZ,bB)X(we,cm,bB)X(wf,cn,bB)X(wg,co,bB)X(wh,b_,bB)X(wi,cq,bB)X(wj,cr,bB)X(kj,jJ,bB)X(kk,ff,bB)X(wl,cm,dL)X(wm,cn,dL)X(kl,dA,dL)X(fF,dG,dL)X(fG,nG,j8)X(fH,nC,j8)X(km,aA2,j8)X(cV,nM,fq)X(fI,nP,fq)X(fJ,nU,fq)X(kn,gS,fq)X(dT,nK,fr)X(fK,nR,fr)X(wo,nJ,fr)X(fL,nS,fr)X(ko,Nl,v0)X(wp,L_,v0)X(axv,di,axd)X(kq,nZ,v1)X(wq,nX,v1)X(kr,bm,fs)X(axw,j,fs)X(wr,aW,fu)X(ws,aC,fu)X(wu,j,fu)\
X(ks,aX,dM)X(axx,aC,dM)X(axy,j,dM)X(kt,j,fv)X(ku,mK,v2)X(kv,mP,v2)X(kw,mJ,v3)X(kx,mQ,v3)X(ky,mI,v5)X(kz,mS,v5)X(axA,a6,j_)X(wv,j,fw)X(axB,aw,fw)X(axC,j,dN)X(axD,aw,dN)X(kA,cb,ka)X(kB,j,ka)X(fM,j,fx)X(kC,dh,v6)X(kD,yU,dO)X(kE,zI,dO)X(kF,zO,dO)X(kG,rn,dO)X(ww,yP,cS)X(wx,zh,cS)X(wy,zE,cS)X(axF,de,cS)X(axH,np,fy)X(axI,n1,dQ)X(axJ,n0,dQ)X(axK,gT,dQ)X(axL,nY,dQ)X(axM,eq,dR)X(axN,eo,dR)X(axO,em,dR)X(axP,ek,dR)X(wB,xV,cT)X(axR,xX,cT)X(wC,yT,cT)X(wD,zq,cT)X(wE,d,cT)X(kH,yB,cu)X(kI,yN,cu)X(kJ,za,cu)X(wF,ze,cu)X(kK,zx,cu)X(wH,zY,cu)X(wI,zZ,cu)X(axS,d,fz)X(axT,bn,fz)X(wJ,d,fA)X(axU,bn,fA)X(wK,d,kb)X(fO,mz,fB)X(fP,mF,fB)X(fQ,nE,fB)X(fR,nB,fB)X(dV,nk,fC)X(kL,gJ,fC)X(dW,mB,fC)X(kM,mC,fC)X(kN,mL,v7)X(kO,mO,v7)X(axV,wt,fD)\
X(wP,kP,fD)X(axW,bR,ke)X(axX,ay,ke)X(wR,bR,v9)X(wS,da,v_)X(wT,ee,v_)X(wU,db,wb)X(axY,dc,wb)X(ax4,fv,bD)X(kU,dN,cU)X(w7,d,kh)X(w9,d,ki)X(fU,bn,we)X(fV,bn,wf)X(ax5,d,wg)X(ax6,d,wh)X(ax7,d,wi)X(ax8,d,wj)X(w_,d,kj)X(kW,d,kk)X(ax9,co,cg)X(kX,b_,cg)X(xa,cq,cg)X(kY,cr,cg)X(xb,ff,cg)X(fW,cL,cg)X(fX,fi,cg)X(dX,cP,cg)X(cW,d,wl)X(fY,d,fF)X(kZ,at,fF)X(dY,nL,fG)X(dZ,nQ,fG)X(k0,nH,fG)X(k1,nT,fG)X(fZ,nD,fH)X(f1,nN,fH)X(f2,nO,fH)X(f3,nV,fH)X(ax_,j,cV)X(xe,aL,cV)X(aya,aW,cV)X(f4,j,fI)X(xf,aL,fI)X(ayb,bD,fI)X(k2,j,fJ)X(k3,aL,fJ)X(ayc,aX,fJ)X(f5,j,kn)X(aye,bm,kn)X(xg,j,dT)X(xh,az,dT)X(ayf,ce,dT)X(xi,j,fK)X(ayg,az,fK)X(f6,j,wo)X(k4,j,fL)X(ayh,aX,ko)X(ayi,aW,wp)X(xj,j,wp)X(k6,i,axv)X(k7,n3,kq)X(k8,n0,kq)X(xk,j,kq)\
X(xl,j,wq)X(xm,i,wq)X(ayj,j,kr)X(xn,aC,kr)X(ayk,j,wr)X(xo,aW,ws)X(ayl,j,ks)X(xp,aC,ks)X(xq,bD,kt)X(aym,aC,kt)X(xr,ce,wv)X(ayn,j,kA)X(ayo,aw,kA)X(xs,aw,kB)X(xt,av,kB)X(ayq,aw,fM)X(xu,av,fM)X(k_,ew,kC)X(ayr,eh,kC)X(xv,ad,kC)X(xw,xZ,dU)X(xx,x4,dU)X(xy,x7,dU)X(xz,x_,dU)X(xA,Ab,wz)X(xB,Ai,wz)X(ayt,mR,axF)X(d1,ey,axH)X(ayu,n5,fN)X(ayv,n4,fN)X(ayw,n3,fN)X(ayx,n2,fN)X(ayy,eq,axI)X(ayz,eo,axJ)X(ayA,em,axK)X(ayB,ek,axL)X(ayC,mL,axM)X(ayD,mK,axN)X(ayE,mJ,axO)X(ayF,mI,axP)X(ayG,es,wA)X(ayH,er,wA)X(xD,An,wE)X(xE,Ar,wE)X(xF,kD,kH)X(ayJ,d,wH)X(xG,d,wI)X(f7,kc,wI)X(xH,au,fO)X(xI,aC,fO)X(la,cw,fO)X(xJ,au,fP)X(xK,aC,fP)X(lb,aW,fQ)X(xM,au,fQ)X(f8,au,fR)X(xN,aC,fR)X(ayK,a6,fR)X(xO,cb,dV)X(ayL,au,dV)X(xP,aw,dV)X(lc,au,kL)X(xQ,cx,kL)X(xR,au,dW)\
X(ld,aw,dW)X(f9,au,kM)X(f_,axQ,ch)X(ga,kV,ch)X(gb,kP,ch)X(gc,wt,ch)X(cY,xc,wO)X(d2,wG,wO)X(ayN,cQ,wP)X(ayO,xS,wQ)X(ayP,ay,wR)X(gd,fy,wY)X(li,yP,w3)X(lj,Ai,w3)X(ayU,mN,kS)X(ayV,fL,bS)X(ayW,fx,bS)X(x9,fM,bS)X(ll,fP,be)X(ayX,km,be)X(ayY,kd,be)X(ayZ,j9,kT)X(ay0,cV,kT)X(ay1,kM,cj)X(ay2,aw,kU)X(ay3,j,kU)X(lm,aG,fU)X(ya,d,fU)X(ln,aK,fV)X(yb,d,fV)X(ay4,zt,kW)X(yc,d,kX)X(ay5,at,kX)X(gi,aK,xa)X(lp,d,kY)X(ay6,at,kY)X(gj,l,fW)X(ay7,at,fW)X(ye,a9,fW)X(gk,d,fX)X(yf,at,fX)X(d3,l,dX)X(ay8,at,dX)X(yg,a9,dX)X(lq,at,cW)X(ay9,l,cW)X(yh,a9,cW)X(yj,aG,cW)X(d4,aK,fY)X(lr,at,fY)X(ay_,rn,kZ)X(yk,au,dY)X(aza,az,dY)X(azb,cb,dY)X(yl,au,dZ)X(ls,az,dZ)X(gl,au,k0)X(azc,cx,k0)X(gm,au,k1)X(azd,cj,k1)X(lt,aW,fZ)X(yn,au,fZ)X(gn,au,f1)X(yo,aL,f1)\
X(aze,a6,f1)X(lu,au,f2)X(lv,aL,f2)X(azf,cw,f2)X(lw,au,f3)X(lx,aL,f3)X(azg,be,f3)X(yq,aW,xe)X(azh,bD,f4)X(azi,av,f4)X(azj,bD,xf)X(azk,aX,k2)X(yr,j,k3)X(azm,aX,k3)X(ys,aL,f5)X(azn,bm,f5)X(azo,ce,xg)X(azp,ce,xh)X(yt,cU,xi)X(yu,cb,f6)X(yv,av,f6)X(ly,az,k4)X(azq,bS,k4)X(azr,a6,k6)X(lz,n4,xk)X(yx,gT,xk)X(lA,n2,xl)X(lB,n1,xl)X(lC,nY,xm)X(lD,n5,xm)X(yy,bm,xn)X(yz,j,xo)X(yA,j,xp)X(azs,aC,xq)X(yC,j,xr)X(azt,av,xs)X(azu,aw,xu)X(azv,e,k_)X(azw,ay,k_)X(yD,de,xv)X(yE,dg,xv)X(yF,yd,d0)X(yG,yi,d0)X(yH,ym,d0)X(yI,yp,d0)X(yJ,ad,xw)X(yK,ad,xx)X(yL,ad,xy)X(azy,ad,xz)X(gp,d,d1)X(azz,nA,d1)X(azA,nz,d1)X(azC,ny,d1)X(azD,nx,d1)X(azE,gM,ayu)X(azF,es,ayv)X(azG,gL,ayw)X(azH,er,ayx)X(azI,mQ,ayG)X(azJ,mO,ayH)X(yM,xG,f7)X(azK,av,xI)X(azL,aC,la)X(azM,au,la)\
X(azN,av,xK)X(azO,au,lb)X(azP,aC,lb)X(azQ,aC,xM)X(lE,aC,f8)X(azR,a6,f8)X(azS,a6,xN)X(yO,au,xO)X(azT,av,xP)X(azU,aw,lc)X(yQ,au,xQ)X(azV,av,ld)X(yR,aw,f9)X(yS,cj,f9)X(azW,xL,xT)X(azX,kV,xT)X(d5,ax0,xU)X(c2,wL,xU)X(gq,wn,cX)X(d6,wV,cX)X(c4,axz,cX)X(d7,w6,cX)X(lG,bt,f_)X(lH,bI,f_)X(lI,bM,f_)X(yV,bg,ga)X(lJ,br,ga)X(yW,bl,ga)X(lK,bo,gb)X(lL,bp,gb)X(lM,bA,gb)X(lN,av,gb)X(yX,bL,gc)X(yY,bz,gc)X(yZ,bP,gc)X(lO,av,gc)X(d8,ayp,le)X(gs,xL,le)X(lP,bJ,cY)X(lQ,bV,cY)X(lR,bY,cY)X(lS,av,cY)X(lT,azl,cY)X(lU,bK,d2)X(lV,bN,d2)X(lW,bO,d2)X(lX,av,d2)X(zb,cC,d2)X(azY,xC,xW)X(l3,fy,lg)X(zi,zE,xY)X(zj,Ab,xY)X(zk,x7,lh)X(zl,ym,lh)X(l5,ad,gd)X(l6,yT,gd)X(l7,Ar,gd)X(gu,aa,gd)X(zp,zO,x3)X(az4,zT,x3)X(gv,b_,aZ)X(az7,dZ,bG)X(az8,ld,bG)X(az9,dW,bG)\
X(az_,xR,bG)X(aAa,aw,x9)X(zu,aC,ll)X(aAb,au,ll)X(mb,d,lm)X(zv,wF,ya)X(zw,d,ln)X(mc,wH,yb)X(zy,cT,ay4)X(zz,at,yc)X(gx,d,gi)X(zA,at,gi)X(zB,at,lp)X(zC,aG,lp)X(gy,d,gj)X(zD,aG,gj)X(md,at,gk)X(aAc,aK,gk)X(me,d,d3)X(zF,aK,d3)X(mf,aG,lq)X(mg,at,d4)X(aAd,l,d4)X(zG,a9,d4)X(zH,cb,yk)X(aAe,bG,yl)X(aAf,bG,ls)X(aAg,av,ls)X(zJ,az,gl)X(aAh,cx,gl)X(zK,az,gm)X(aAi,cj,gm)X(aAj,au,lt)X(aAk,aL,lt)X(aAl,aL,yn)X(aAm,aL,gn)X(aAn,a6,gn)X(zM,a6,yo)X(aAo,cw,lu)X(aAp,av,lv)X(aAq,cw,lv)X(aAr,be,lw)X(mh,au,lx)X(aAs,be,lx)X(zN,kT,yq)X(aAt,aX,yr)X(aAu,bm,ys)X(zP,j,yt)X(zQ,j,yu)X(aAv,bS,ly)X(aAw,av,ly)X(aAx,av,yy)X(aAy,aW,yz)X(aAz,aX,yA)X(aAA,aw,yC)X(zR,yw,go)X(zS,y3,go)X(zU,zL,go)X(zV,zT,go)X(zW,ad,yF)X(aAB,ad,yG)X(zX,ad,yH)X(aAC,ad,yI)X(aAD,nv,gp)\
X(aAE,nu,gp)X(aAF,nt,gp)X(aAG,nr,gp)X(aAH,gM,azz)X(aAI,es,azA)X(aAJ,gL,azC)X(aAK,er,azD)X(aAL,a6,lE)X(aAM,av,lE)X(aAN,aw,yO)X(aAO,aw,yQ)X(aAP,av,yR)X(aAQ,aw,yS)X(z_,wk,bs)X(aAR,wG,bs)X(gz,atE,bs)X(aAS,xc,bs)X(aAT,w6,bs)X(aAU,kP,bs)X(aAV,wN,bs)X(Aa,atK,bs)X(aAW,wL,bs)X(aAX,kV,bs)X(aAY,gT,azW)X(aAZ,gS,azX)X(Ac,bW,d5)X(Ad,bX,d5)X(Ae,bZ,d5)X(mj,av,d5)X(Af,bQ,c2)X(Ag,cc,c2)X(Ah,cd,c2)X(mk,av,c2)X(aA0,cC,c2)X(ml,bg,gq)X(mm,br,gq)X(mn,bl,gq)X(Aj,bW,d6)X(Ak,bX,d6)X(Al,bZ,d6)X(mo,av,d6)X(Am,bQ,c4)X(Ao,cc,c4)X(Ap,cd,c4)X(mp,av,c4)X(aA1,cC,c4)X(mq,bo,d7)X(mr,bp,d7)X(ms,bA,d7)X(mt,av,d7)X(Aq,cC,d7)X(gA,k9,lF)X(gB,k5,lF)X(gC,wN,gr)X(d9,axG,gr)X(d_,wk,gr)X(ea,axE,gr)X(At,xt,lG)X(mu,aZ,lG)X(mv,aZ,lH)X(Au,aZ,lI)X(Av,yv,lI)X(mw,cR,yV)X(Aw,cR,lJ)\
X(Ax,cR,yW)X(Ay,aA,lK)X(aA3,a7,lK)X(Az,aA,lL)X(aA4,a7,lL)X(aA5,aA,lM)X(AA,a7,lM)X(AB,f8,lN)X(AC,gn,lN)X(AD,dY,lO)X(AE,dV,lO)X(gD,xC,y_)X(gE,xS,y_)X(aA7,cO,d8)X(aA8,dD,d8)X(aA9,dE,d8)X(mx,av,d8)X(ro,cH,gs)X(rp,dr,gs)X(ap2,dH,gs)X(ap3,d5,ck)X(rq,ga,ck)X(rr,gq,ck)X(ap4,f_,ck)X(ap5,d6,ck)X(rs,cY,ck)X(rt,aA,lP)X(ru,aZ,lP)X(rv,aA,lQ)X(ap6,aZ,lQ)X(ap7,aA,lR)X(rw,aZ,lR)X(ap8,cV,lS)X(ap9,wu,lS)X(hW,ix,lT)X(hX,sC,lT)X(hY,sO,lT)X(ap_,aA,lU)X(aqa,aA,lV)X(aqb,aA,lW)X(rx,fZ,lX)X(ry,fQ,lX)X(aqc,k5,zc)X(rD,zh,zg)X(rE,zm,zg)X(aql,xZ,l2)X(aqm,yd,l2)X(rG,xV,l3)X(rH,ad,l3)X(rI,An,l3)X(rK,yw,l4)X(aqn,ay_,l4)X(aqo,yN,l5)X(h2,zY,l5)X(aqp,l4,l5)X(rL,i,gu)X(rM,xX,gu)X(rN,ad,gu)X(rO,azB,gu)X(rP,d3,zp)X(aqr,yD,gv)X(aqs,wT,gv)X(eA,bf,gv)X(rQ,fy,zr)\
X(aqt,kz,gw)X(aqu,lD,gw)X(rR,au,zu)X(rS,wF,mb)X(aqv,dq,zy)X(dm,aG,zz)X(h9,at,gx)X(aqw,aK,gx)X(h_,aG,zB)X(ia,aG,gy)X(aqx,at,gy)X(rU,aK,md)X(ib,aK,me)X(aqy,at,me)X(ic,d,mf)X(aqA,d,mg)X(aqB,az,zH)X(aqC,cx,zJ)X(aqD,cj,zK)X(aqE,au,zM)X(aqF,be,mh)X(aqG,av,mh)X(aqH,aW,zN)X(aqI,az,zP)X(aqJ,az,zQ)X(aqK,eq,aAD)X(aqL,eo,aAE)X(aqM,em,aAF)X(aqN,ek,aAG)X(ie,mF,z_)X(rV,ayU,z_)X(ig,nE,aAR)X(rW,aK,gz)X(ih,nw,aAS)X(ii,mz,aAT)X(eB,nB,aAU)X(eC,mA,aAV)X(cF,lj,Aa)X(rX,gJ,aAW)X(eD,mE,aAX)X(aqP,k5,mi)X(aqQ,k9,mi)X(rY,cR,Ac)X(rZ,cR,Ad)X(r1,cR,Ae)X(aqR,dT,mj)X(aqS,fw,mj)X(r2,a7,Af)X(r3,a7,Ag)X(r4,a7,Ah)X(r5,gl,mk)X(r6,lc,mk)X(r7,a4,ml)X(ij,ax,ml)X(r_,a4,mm)X(aqT,ax,mm)X(sa,a4,mn)X(aqU,ax,mn)X(sb,a4,Aj)X(sc,a4,Ak)X(sd,a4,Al)X(aqV,fK,mo)X(aqW,dN,mo)X(se,a5,Am)\
X(sf,a5,Ao)X(sg,a5,Ap)X(sh,gm,mp)X(si,f9,mp)X(aqX,a5,mq)X(sj,ax,mq)X(aqY,a5,mr)X(aqZ,ax,mr)X(aq0,a5,ms)X(sk,ax,ms)X(sl,lu,mt)X(sn,xH,mt)X(aq1,dK,Aq)X(aq2,dJ,gA)X(aq3,fn,gA)X(aq4,fo,gA)X(ik,av,gA)X(aq5,dp,gB)X(aq6,eF,gB)X(aq7,eJ,gB)X(il,av,gB)X(eE,ays,As)X(dn,ayI,As)X(so,bg,gC)X(sp,br,gC)X(im,bl,gC)X(sq,ck,gC)X(io,bt,d9)X(sr,bI,d9)X(ss,bM,d9)X(aq8,ck,d9)X(ip,bo,d_)X(iq,bp,d_)X(ir,bA,d_)X(is,av,d_)X(st,cC,d_)X(su,bL,ea)X(sw,bz,ea)X(sx,bP,ea)X(it,av,ea)X(aq9,cC,ea)X(sy,aA,mu)X(aq_,azt,mu)X(ara,aA,mv)X(arb,aA,Au)X(arc,ma,Av)X(sz,aA,mw)X(iu,jY,mw)X(ard,aA,Aw)X(are,aA,Ax)X(iv,a7,Ay)X(arf,a7,Az)X(arg,aA,AA)X(arh,a7,AB)X(ari,a7,AC)X(arj,dp,gD)X(ark,eF,gD)X(arl,eJ,gD)X(iw,av,gD)X(arm,dJ,gE)X(arn,fn,gE)X(aro,fo,gE)X(iy,av,gE)X(arp,kN,mx)\
X(arq,lB,mx)X(arr,av,ro)X(ars,av,rp)X(art,cQ,rq)X(aru,dK,rr)X(arw,aA,ru)X(sA,aZ,rv)X(arx,aA,rw)X(ary,av,hW)X(sB,av,hY)X(arz,k9,aqd)X(arG,x4,rF)X(arH,yp,rF)X(sG,zx,rH)X(sH,zZ,rH)X(sI,lr,rK)X(sJ,mc,h2)X(cG,cs,aqp)X(sK,zq,rL)X(arI,zt,rL)X(iC,yB,rN)X(sL,azx,rN)X(sM,rM,eA)X(iG,rO,eA)X(arK,za,rQ)X(iH,ze,rQ)X(arM,ky,h8)X(arN,lC,h8)X(arO,kv,cE)X(arP,k7,cE)X(arQ,be,rR)X(iI,at,dm)X(sP,d,dm)X(eK,gv,dm)X(sQ,aK,h9)X(iJ,d,h_)X(iK,at,ia)X(arR,d,rU)X(iL,at,ib)X(arS,aG,ic)X(arT,aG,ie)X(sR,aG,ig)X(sS,aG,ih)X(arV,aK,ii)X(arW,aG,eC)X(arX,l7,cF)X(arY,li,cF)X(arZ,l6,cF)X(sT,bf,cF)X(iM,zi,rX)X(sU,wm,eD)X(ar0,mP,aqP)X(ar1,mS,aqQ)X(ar2,aA,rY)X(ar3,aA,rZ)X(ar4,aA,r1)X(ar5,aA,r2)X(ar6,aA,r3)X(ar7,aA,r4)X(ar8,a7,r5)X(ar9,a7,r6)X(iO,jY,r7)X(asa,a4,ij)X(eL,rt,ij)\
X(asb,ax,r_)X(asc,ax,sa)X(asd,ax,sb)X(ase,ax,sc)X(asf,ax,sd)X(sV,ax,se)X(asg,ax,sf)X(ash,ax,sg)X(asi,a5,sh)X(asj,a5,si)X(ask,azK,sj)X(asl,aAp,sk)X(asm,a5,sl)X(asn,a5,sn)X(aso,kz,ik)X(asp,lD,ik)X(asq,kv,il)X(asr,k7,il)X(sX,cH,eE)X(sY,dr,eE)X(sZ,dH,eE)X(ast,cO,dn)X(asu,dD,dn)X(asv,dE,dn)X(iP,av,dn)X(s0,ax,so)X(s1,ax,sp)X(s2,ax,im)X(s3,azi,im)X(iQ,aZ,io)X(s4,xu,io)X(iR,aZ,sr)X(iS,aZ,ss)X(s5,aV,ip)X(iT,ax,ip)X(s6,aV,iq)X(s7,ax,iq)X(s8,aV,ir)X(asw,ax,ir)X(s9,lw,is)X(s_,xJ,is)X(ta,aV,su)X(tb,aV,sw)X(tc,aV,sx)X(td,dZ,it)X(te,dW,it)X(iU,bt,sy)X(tf,aAx,sz)X(asx,f5,iu)X(asy,fs,iu)X(iV,vP,iv)X(iW,aAM,iv)X(asz,ku,iw)X(asA,k8,iw)X(asB,ky,iy)X(asC,lC,iy)X(asD,kw,arr)X(iX,j9,ary)X(tg,xj,sB)X(asG,zI,iA)X(ti,zL,iA)X(asI,x_,sE)X(asJ,yi,sE)X(asK,sq,cl)\
X(asL,st,cl)X(asM,lW,ba)X(tk,yX,ba)X(tl,yY,ba)X(tm,yZ,ba)X(asN,rx,ba)X(asO,ry,ba)X(asP,AD,ba)X(asQ,AE,ba)X(asR,lU,ba)X(asS,lV,ba)X(tn,f7,sH)X(asT,eD,sJ)X(tp,gz,sJ)X(eM,mZ,cG)X(eN,mW,cG)X(tq,ad,cG)X(tr,no,cG)X(ts,eu,cG)X(tt,k,cG)X(asW,f6,arJ)X(asX,dq,iG)X(tu,zv,iH)X(asZ,ku,eH)X(as0,k8,eH)X(as1,kx,eI)X(as2,lz,eI)X(tv,d,iI)X(eP,gy,eK)X(tw,at,eK)X(as3,d,sQ)X(as4,zm,iJ)X(tx,d,iK)X(i2,d,iL)X(as5,wa,sT)X(as6,wU,sT)X(as7,rG,iM)X(as8,zj,iM)X(as9,rI,iM)X(eQ,ej,iN)X(eR,en,iN)X(as_,k2,iO)X(ata,dM,iO)X(tz,hW,eL)X(tA,hX,eL)X(atb,hY,eL)X(atc,sB,eL)X(tB,aAP,sV)X(atd,av,sX)X(ate,av,sY)X(atf,av,sZ)X(atg,kO,iP)X(ath,lA,iP)X(tD,aZ,s0)X(ati,aZ,s1)X(atj,aZ,s2)X(atk,eK,s3)X(atl,ax,iQ)X(atm,azu,iQ)X(atn,ax,iR)X(tF,ax,iS)X(tG,aAw,iS)X(ato,ax,s5)X(i3,vP,iT)\
X(tH,azN,iT)X(atp,ax,s6)X(tI,ax,s8)X(atq,aV,s9)X(atr,aV,s_)X(tJ,ax,ta)X(tL,ax,tb)X(tM,ax,tc)X(ats,aV,td)X(att,aV,te)X(atu,xt,iU)X(atv,yv,iU)X(tN,sU,tf)X(tO,gH,iV)X(tP,eu,iV)X(tQ,di,iV)X(tS,cQ,iW)X(i4,yU,th)X(atw,y3,th)X(atx,rs,iY)X(aty,zb,iY)X(tT,aA,tk)X(atz,aA,tl)X(atA,aA,tm)X(tU,eB,tn)X(atB,ii,tn)X(ds,nb,eM)X(dt,ni,eM)X(i6,na,eM)X(eS,nj,eM)X(i7,nm,eN)X(du,nd,eN)X(eT,ng,eN)X(i8,mX,eN)X(i9,nq,tq)X(i_,ns,tq)X(ja,IM,tr)X(tV,HF,tr)X(atC,HA,ts)X(jb,aA6,ts)X(eU,bp,tt)X(eV,bz,tt)X(atD,ig,tu)X(tY,ie,tu)X(atF,kw,i1)X(atG,yx,i1)X(atH,kO,eO)X(atI,lA,eO)X(jd,ih,eP)X(atJ,eC,eP)X(je,wJ,eP)X(jf,sL,eP)X(tZ,cS,as4)X(t_,eB,i2)X(jg,d,eQ)X(atL,aP,eQ)X(atM,cA,eQ)X(jh,d,eR)X(atN,aP,eR)X(atO,cA,eR)X(eW,el,ty)X(eX,ep,ty)X(atP,av,tz)X(ua,ko,atc)\
X(jj,xA,tB)X(atQ,kx,atd)X(atR,lz,atf)X(jk,jY,tD)X(atS,d9,tF)X(ub,ma,tG)X(uc,gH,i3)X(ud,eu,i3)X(ue,di,i3)X(atT,cl,tH)X(uf,aqG,tI)X(atU,azV,tJ)X(atV,aAg,tM)X(atW,kG,tN)X(atX,kI,tN)X(atY,av,tO)X(atZ,av,tP)X(at0,av,tQ)X(jl,eB,tS)X(at2,c2,i5)X(uh,azT,tT)X(ui,j,ds)X(uj,aJ,ds)X(at3,ce,ds)X(at4,mj,ds)X(uk,j,dt)X(ul,aJ,dt)X(at6,cU,dt)X(at7,mo,dt)X(eZ,j,i6)X(um,cb,i6)X(jm,j,eS)X(at8,bS,eS)X(jn,aX,i7)X(un,j,i7)X(e8,j,du)X(uo,aB,du)X(at9,aW,du)X(at_,lS,du)X(up,j,eT)X(uq,aB,eT)X(ur,bD,eT)X(dv,j,i8)X(aua,bm,i8)X(aub,nr,i9)X(us,j,i9)X(ut,nA,i9)X(jo,nu,i_)X(jp,ny,i_)X(uu,j,i_)X(auc,aX,ja)X(aud,av,ja)X(aue,aW,tV)X(uw,j,tV)X(jq,i,atC)X(auf,be,jb)X(e9,mV,eU)X(e_,ne,eU)X(fa,nf,eU)X(ux,nn,eU)X(dw,mY,eV)X(jr,nc,eV)X(dz,nl,eV)X(js,nh,eV)\
X(auh,kN,jc)X(aui,lB,jc)X(auj,aG,jf)X(uB,dq,tZ)X(uC,iW,t_)X(auk,aP,jg)X(aul,cA,jg)X(aum,aP,jh)X(aun,cA,jh)X(jt,d,eW)X(auo,cA,eW)X(aup,aP,eW)X(auq,d,eX)X(uE,cA,eX)X(uF,aP,eX)X(uG,j1,atP)X(aur,zW,jj)X(aus,xD,jj)X(ju,cI,jj)X(aut,f4,jk)X(auu,fv,jk)X(uH,atS,ub)X(auv,av,uc)X(auw,av,ud)X(aux,av,ue)X(auy,cl,uf)X(uI,j_,atY)X(uJ,k6,at0)X(uK,sS,jl)X(auz,sR,jl)X(uM,kl,jl)X(auA,d8,ug)X(auB,c4,at1)X(uO,wx,uh)X(auC,ce,ui)X(auD,ce,uj)X(auE,cU,uk)X(auF,cU,ul)X(uP,aJ,eZ)X(auG,cb,eZ)X(uQ,av,eZ)X(auH,aJ,um)X(jw,aJ,jm)X(auI,bS,jm)X(jx,aB,jn)X(auJ,j,jn)X(auK,iO,un)X(uR,aB,e8)X(auL,aW,e8)X(auM,sA,e8)X(auN,aW,uo)X(auO,jk,up)X(auP,bD,uq)X(auQ,j,ur)X(uS,aB,dv)X(auR,bm,dv)X(auS,av,dv)X(auT,iu,dv)X(jy,i,aub)X(jz,nv,us)X(jA,nx,us)X(auU,cE,ut)X(uT,i,ut)X(auV,eH,jo)\
X(auW,iw,jo)X(auX,cE,jp)X(auY,il,jp)X(jB,nt,uu)X(jC,nz,uu)X(uU,tA,aud)X(auZ,av,uw)X(au0,a6,jq)X(uV,atZ,jq)X(jD,aW,e9)X(uW,au,e9)X(uX,lX,e9)X(fb,au,e_)X(uY,aB,e_)X(au1,a6,e_)X(jE,au,fa)X(u_,aB,fa)X(au2,cw,fa)X(fc,au,ux)X(va,aJ,dw)X(vb,au,dw)X(vc,mk,dw)X(au3,cx,dw)X(jF,cb,jr)X(jG,au,jr)X(vd,aJ,dz)X(ve,au,dz)X(au4,cj,dz)X(vf,mp,dz)X(fe,au,js)X(au5,bG,js)X(jH,rE,uB)X(jI,kF,uC)X(vg,kK,uC)X(au7,cA,jt)X(au8,aP,jt)X(au9,d,uE)X(au_,d,uF)X(ava,wy,ju)X(avb,yJ,ju)X(avc,wB,ju)X(vh,fL,uH)X(vi,kd,auv)X(vj,jb,auw)X(vk,km,aux)X(avd,iY,uK)X(ave,kE,uM)X(avf,kJ,uM)X(avg,gs,uN)X(avh,yK,uO)X(avi,wD,uO)X(avj,av,uP)X(vm,lH,uQ)X(avk,iU,uQ)X(avl,bS,jw)X(avm,av,jw)X(avn,aX,jx)X(vn,j,jx)X(avo,aW,uR)X(jK,av,auM)X(avp,bm,uS)X(avq,lJ,auS)X(avr,h8,jy)X(avs,iy,jy)\
X(avt,jc,jz)X(avu,mx,jz)X(avv,eO,jA)X(avw,iP,jA)X(avx,ik,uT)X(avy,ars,jB)X(avz,i1,jB)X(avA,eI,jC)X(avB,ate,jC)X(vo,hX,auZ)X(avD,au,jD)X(avE,aB,jD)X(avF,aB,uW)X(avG,ba,uX)X(vp,aB,fb)X(avH,a6,fb)X(vq,lN,fb)X(avI,a6,uY)X(avJ,cw,jE)X(vr,mt,jE)X(avK,cw,u_)X(jL,aB,fc)X(vs,be,fc)X(vt,is,fc)X(avL,cx,va)X(avM,cx,vb)X(avN,a7,vc)X(avO,aJ,jF)X(avP,au,jF)X(avQ,aJ,jG)X(vv,lO,jG)X(avR,cj,vd)X(avS,cj,ve)X(avT,a5,vf)X(jM,aJ,fe)X(avU,bG,fe)X(vw,it,fe)X(avV,rD,jH)X(vx,bf,jH)X(avW,sK,jH)X(avX,cQ,jI)X(jN,rP,jI)X(avY,cQ,vg)X(avZ,eS,vh)X(av0,fx,vh)X(vz,rV,vi)X(av2,eE,vl)X(av3,mv,avj)X(cN,sM,vm)X(av4,iR,avm)X(av5,aX,vn)X(vA,je,jK)X(jO,iC,jK)X(av6,iX,vo)X(av7,a6,vp)X(av8,a7,vq)X(av9,a5,vr)X(jP,au,jL)X(av_,be,jL)X(awa,au,vs)X(awb,aV,vt)X(awc,ba,vv)X(awd,bG,jM)X(awe,av,jM)\
X(awf,aV,vw)X(awg,wS,vx)X(awh,yE,vx)X(awi,dX,jN)X(awj,uI,jN)X(awk,uV,jN)X(awl,vj,vz)X(awm,vk,vz)X(awn,dn,av1)X(fg,cF,cN)X(vB,At,cN)X(awo,eD,cN)X(awp,iX,cN)X(dC,cI,cN)X(vC,eb,cN)X(vD,d,vA)X(vE,cl,vA)X(awq,i4,jO)X(awr,jd,jO)X(aws,tg,jO)X(awt,be,jP)X(awu,av,jP)X(awv,tL,awe)X(aww,uJ,awi)X(awx,yh,awm)X(awy,yL,fg)X(awz,ww,fg)X(awA,wC,fg)X(fh,aK,fg)X(awB,eA,vB)X(vF,aG,awp)X(awC,iG,dC)X(vG,eC,dC)X(jR,s4,dC)X(vH,jf,dC)X(jS,cF,dC)X(jT,gz,vC)X(jU,sI,vC)X(awD,xF,vD)X(awE,xF,vE)X(awF,ma,aws)X(vI,s7,awu)X(awG,li,fh)X(awH,zk,fh)X(awI,l6,fh)X(jV,cI,fh)X(awJ,av6,vF)X(awK,tw,vG)X(awL,dq,jR)X(awM,eA,jR)X(awN,je,vH)X(awO,xB,jS)X(awP,zX,jS)X(awQ,xE,jS)X(vK,tw,jT)X(jW,rW,jT)X(awR,eK,jU)X(awS,dK,jU)X(vL,cl,vI)X(awT,l7,jV)X(awU,lj,jV)X(awV,zl,jV)X(awW,dK,vK)X(awX,zG,jW)\
X(awY,uG,jW)X(awZ,uU,jW)X(vM,rS,vL)X(aw0,ua,awX)X(jX,mc,vM)X(aw1,f7,vM)X(aw2,dK,jX)X(aw3,je,jX)_I(MX,asR,aq)_I(AG,asO,bo)A(AR,kl,sR)A(A7,bT,xM)_I(Bd,zb,cm)H(BW,yV,aq)G(B7,awo,bg)G(Ch,fF,sU)G(Cs,bu,fs)A(CD,art,cn)_I(De,Af,aq)_I(Dp,r6,bQ)G(DA,yf,wy)_I(DL,bh,lc)A(DW,at2,co)H(EC,lG,aq)G(EN,At,bt)H(EY,sP,ayt)H(Fa,bk,kB)_I(Fl,aqr,b_)A(FQ,Ac,aq)_I(F0,aqS,bW)H(Gb,zA,ww)_I(Gm,bi,fw)_I(Gw,as5,cq)H(G4,yX,aq)A(He,AE,bL)G(Hp,iJ,wx)A(Hz,bH,dV)A(HJ,awh,cr)_I(Ig,arw,aq)H(Ir,awr,bg)_I(IC,ye,sS)G(IN,aY,fu)_I(IW,rs,cJ)H(Jy,lK,aq)A(JJ,AB,bo)A(JS,yg,t_)A(JZ,aU,f8)A(J7,ayN,cK)_I(Kf,ap_,aq)_I(Kp,auz,bo)H(KA,atD,kl)G(KL,bT,azQ)_I(KW,axa,cm)H(K5,sz,aq)H(Ld,tf,bg)A(Lm,asT,fF)A(Lv,bu,yy)A(LG,ayr,cn)_I(LR,ar5,aq)A(L2,ava,bQ)_I(Ma,zi,yf)A(Mj,bh,azU)A(Mr,axi,co)H(MB,mu,aq)\
G(MM,aq_,bt)G(MY,awB,sP)G(M9,bk,xs)_I(Nj,yD,b_)_I(Nt,ar2,aq)_I(NC,awz,bW)H(NM,li,zA)A(NY,bi,axB)A(N9,wa,cq)G(Oj,tT,aq)A(Oq,uh,bL)A(AH,rD,iJ)_I(AI,bH,xP)_I(AJ,yE,cr)A(AK,rt,aq)H(AL,uK,bg)A(AM,jd,ye)A(AN,aY,ws)A(AO,vR,cJ)G(AP,iv,aq)_I(AQ,iW,bo)H(AS,tU,yg)G(AT,aU,lE)_I(AU,k_,cK)A(AW,aqX,aq)_I(AX,asn,bK)_I(AY,iL,ii)G(AZ,a_,fO)A(A8,Aq,cP)G(A9,tD,aq)_I(A_,auu,bJ)_I(Ba,iK,eC)H(Bb,bd,kt)H(Bc,sq,cL)A(Be,su,aq)_I(Bf,te,bL)H(Bg,h_,tZ)H(Bh,bq,dW)_I(Bi,awg,cr)H(Bj,Aj,aq)A(Bk,aqW,bW)_I(Bl,h9,xB)G(Bn,bC,dN)A(Bo,as6,cq)A(Bq,io,aq)H(Br,s4,bt)_I(Bs,dm,awL)A(Bt,bF,fM)A(Bu,aqs,b_)G(Bv,Am,aq)A(Bw,si,bQ)A(Bx,md,xA)G(By,bE,f9)_I(Bz,auB,co)_I(BB,r7,aq)_I(BC,ata,bJ)A(BD,d4,gz)H(BE,aM,axy)A(BF,rr,dG)H(BG,s5,aq)_I(BH,atr,bK)A(BJ,cW,ie)G(BK,aT,fP)H(BL,st,dA)\
_I(BM,sj,aq)A(BN,ask,bK)A(BO,iL,atB)A(BP,a_,xI)_I(BQ,axg,cP)H(BR,s0,aq)A(BS,awK,bJ)A(BT,iK,atJ)_I(BU,bd,aym)H(BV,axh,cL)_I(BX,tJ,aq)_I(BY,atU,bL)G(BZ,h_,rE)G(B0,bq,ld)A(B1,wS,cr)G(B2,asd,aq)A(B3,awO,bW)H(B4,h9,lj)H(B5,bC,axD)_I(B6,wU,cq)A(B8,iQ,aq)H(B9,atm,bt)A(B_,dm,awM)_I(Ca,bF,ayq)A(Cb,wT,b_)G(Cc,sV,aq)_I(Cd,tB,bQ)_I(Ce,md,zj)H(Cf,bE,yR)_I(Cg,axY,co)_I(Ci,ij,aq)_I(Cj,vK,bJ)_I(Ck,d4,tp)_I(Cl,aM,aAz)A(Cm,ke,dG)H(Cn,iT,aq)_I(Co,tH,bK)_I(Cp,cW,tY)A(Cq,aT,xK)G(Cr,wR,dA)A(Cu,tO,aq)A(Cv,uI,vV)G(Cw,awj,ay8)H(Cx,aU,j_)_I(Cy,azw,cK)G(CC,hW,aq)G(CE,iX,ji)A(CF,vF,ay7)_I(CG,aY,j9)A(CH,uZ,cJ)A(CK,arm,aq)_I(CL,asB,dJ)H(CM,atL,ayF)G(CN,h4,ky)_I(CO,ayO,tC)G(CQ,ro,aq)G(CR,asD,cH)G(CS,aup,ayE)A(CT,gh,kw)A(CU,avg,tE)_I(CV,arj,aq)_I(CW,asz,dp)G(CX,atN,ayD)G(CY,iE,ku)\
A(CZ,azY,tK)G(C0,aA7,aq)A(C1,arp,cO)H(C2,uF,ayC)H(C3,l9,kN)_I(C4,auA,tR)A(C5,ru,aq)_I(C6,avd,bJ)_I(C7,jd,tx)H(C8,aY,aAy)H(C9,v6,cL)G(C_,Ay,aq)_I(Da,tS,bK)_I(Db,tU,i2)G(Dc,aU,xN)_I(Dd,azv,cP)A(Df,lU,aq)A(Dg,ry,bK)A(Dh,wl,ig)A(Di,bT,fQ)G(Dj,aty,dA)G(Dk,mw,aq)A(Dl,asy,bJ)A(Dm,wm,eD)_I(Dn,bu,axw)_I(Do,rq,dG)_I(Dq,r2,aq)_I(Dr,ar9,bL)A(Ds,arR,rX)_I(Dt,bh,kL)_I(Du,aA0,fi)H(Dv,sy,aq)_I(Dw,atu,bW)A(Dx,ay5,vB)A(Dy,bk,ka)G(Dz,ap4,jJ)_I(DB,rY,aq)H(DC,awG,bt)G(DD,as3,arY)G(DE,bi,wv)A(DF,ap3,jZ)G(DG,tk,aq)_I(DH,asQ,bQ)G(DI,ay6,avV)A(DJ,bH,ayL)H(DK,axV,ff)_I(DM,lP,aq)A(DN,ap9,bJ)G(DO,tx,ih)_I(DP,aY,wu)H(DQ,atx,cL)H(DR,aA3,aq)A(DS,arh,bK)G(DT,i2,eB)A(DU,aU,fR)A(DV,wP,cP)A(DX,uc,aq)_I(DY,vi,jQ)H(DZ,rV,ay9)_I(D0,aT,kd)H(D1,ayP,dA)G(D3,tz,aq)_I(D4,uG,ix)H(D5,awY,aAd)\
A(D7,aM,j1)_I(D8,axX,dG)_I(D9,ast,aq)_I(D_,atg,cO)_I(Ea,au_,azJ)A(Eb,gf,kO)A(Ec,awn,tR)G(Ed,aq5,aq)A(Ee,asq,dp)H(Ef,aum,ar0)_I(Eg,gg,kv)_I(Eh,aqc,tK)_I(Ei,sX,aq)H(Ej,atQ,cH)A(Ek,au8,azI)H(El,fT,kx)_I(Em,av2,tE)H(En,aq2,aq)A(Eo,aso,dJ)_I(Ep,auk,ar1)_I(Eq,l8,kz)A(Er,arz,tC)A(Es,asa,aq)G(Et,awW,bg)H(Eu,fY,tp)G(Ev,aM,axx)A(Ew,axW,cn)G(Ex,ato,aq)A(Ey,atT,bo)G(Ez,yj,tY)A(EA,aT,arQ)_I(EB,v9,cm)A(ED,mq,aq)_I(EE,sn,bo)H(EF,aqy,arV)G(EG,a_,xH)_I(EH,aq1,cK)G(EI,so,aq)G(EJ,vG,bg)_I(EK,aqx,arW)A(EL,bd,fv)A(EM,asK,cJ)_I(EO,ta,aq)A(EP,att,bQ)H(EQ,zB,uB)H(ER,bq,xR)G(ES,aq9,ff)G(ET,sb,aq)G(EU,awU,bt)H(EV,sQ,Aa)_I(EW,bC,axC)_I(EX,ap5,jZ)A(EZ,atl,aq)A(E0,av0,bW)_I(E1,zz,jR)H(E2,bF,fx)H(E3,aq8,jJ)G(E4,se,aq)A(E5,asj,bL)_I(E6,rU,as8)G(E7,bE,kM)A(E_,aA1,fi)A(Fb,ml,aq)H(Fc,jT,bg)\
_I(Fd,fY,rW)A(Fe,aM,dM)A(Ff,aru,cn)G(Fg,ip,aq)A(Fh,s_,bo)H(Fi,yj,arT)G(Fj,aT,xJ)_I(Fk,asL,cm)A(Fn,asS,aq)G(Fo,avG,bp)H(Fp,mb,kJ)H(Fq,bT,uW)G(Fr,lJ,aq)A(Fs,avq,br)G(Ft,zw,kI)_I(Fu,bu,dv)A(Fw,Ag,aq)G(Fx,vc,cc)A(Fy,w7,wB)G(Fz,bh,dw)G(FA,lH,aq)A(FB,vm,bI)_I(FC,w_,axR)A(FD,bk,eZ)_I(FE,Ad,aq)G(FF,at4,bX)_I(FG,w9,wC)G(FH,bi,ds)G(FI,yY,aq)H(FJ,vv,bz)A(FK,kW,wD)H(FL,bH,jG)A(FM,sA,aq)_I(FN,jK,br)_I(FO,fA,kH)_I(FP,aY,e8)G(FR,lL,aq)H(FS,vq,bp)A(FT,fz,kK)H(FU,aU,fb)A(FV,aqa,aq)H(FW,avf,bp)H(FX,arK,mb)_I(FY,bT,avF)G(FZ,ard,aq)_I(F1,atX,br)A(F2,aqo,zw)H(F3,bu,uS)A(F4,ar6,aq)H(F5,avc,cc)G(F6,rG,w7)A(F7,bh,va)G(F8,mv,aq)_I(F_,av3,bI)_I(Ga,rM,w_)G(Gc,bk,uP)A(Gd,ar3,aq)G(Ge,awA,bX)A(Gf,l6,w9)A(Gg,bi,uj)H(Gh,atz,aq)H(Gi,avi,bz)H(Gj,sK,kW)_I(Gk,bH,avQ)\
_I(Gl,rv,aq)_I(Gn,vE,br)A(Go,iC,fA)H(Gp,aY,uR)H(Gq,arf,aq)H(Gr,vg,bp)H(Gs,sG,fz)_I(Gt,aU,vp)_I(Gu,aqY,aq)G(Gv,av9,bN)_I(Gx,yM,f7)_I(Gy,a_,fa)H(Gz,ati,aq)G(GA,auO,bV)_I(GB,wK,jf)A(GC,bd,eT)_I(GD,sw,aq)G(GE,vw,bz)G(GF,kk,zy)A(GG,bq,fe)G(GH,Ak,aq)H(GI,at7,bX)H(GJ,ki,xE)_I(GK,bC,dt)_I(GL,sr,aq)_I(GM,awC,bI)A(GN,kj,asX)H(GO,bF,jm)H(GP,Ao,aq)H(GQ,vf,cc)G(GR,kh,xD)_I(GS,bE,dz)A(GT,r_,aq)G(GU,auK,bV)A(GV,fV,mc)A(GW,aM,i7)G(GX,s6,aq)G(GY,awb,bN)A(GZ,fU,zv)_I(G0,aT,ux)A(G1,aqZ,aq)G(G2,aw1,bN)A(G3,yM,sH)H(G5,a_,u_)G(G6,s1,aq)G(G7,awN,bV)A(G8,wK,sL)G(G9,bd,uq)A(G_,tL,aq)G(Ha,awv,bz)H(Hb,kk,arI)G(Hc,bq,jM)H(Hd,ase,aq)H(Hf,awQ,bX)G(Hg,ki,l7)H(Hh,bC,ul)_I(Hi,iR,aq)A(Hj,av4,bI)_I(Hk,kj,rO)_I(Hl,bF,jw)H(Hm,asg,aq)G(Hn,aus,cc)A(Ho,kh,rI)H(Hq,bE,vd)\
A(Hr,aqT,aq)H(Hs,jX,bV)_I(Ht,fV,h2)G(Hu,aM,avn)G(Hv,s7,aq)H(Hw,vI,bN)_I(Hx,fU,iH)H(Hy,aT,jP)_I(HB,tP,aq)G(HC,uV,aw9)_I(HD,awk,axT)A(HE,aU,jq)H(HG,hX,aq)A(HH,vo,uL)H(HI,awJ,axU)G(HK,aY,uw)_I(HL,arn,aq)G(HM,avs,fn)H(HN,atM,aqN)_I(HO,h4,jy)H(HP,rp,aq)A(HQ,avy,dr)G(HR,auo,aqM)H(HS,gh,jB)A(HT,ark,aq)G(HU,auW,eF)G(HV,atO,aqL)_I(HW,iE,jo)H(HX,aA8,aq)H(HY,avu,dD)H(HZ,uE,aqK)A(H0,l9,jz)_I(H1,ap6,aq)H(H2,vD,bV)_I(H3,iC,kb)A(H4,aY,uo)H(H5,Az,aq)H(H6,avY,bN)_I(H7,sG,kc)_I(H8,aU,uY)_I(H9,lV,aq)H(H_,uX,bN)H(Ia,ya,kJ)H(Ib,bT,e9)H(Ic,Aw,aq)H(Id,auT,bV)H(Ie,yb,kI)G(If,bu,i8)A(Ih,r3,aq)G(Ii,avN,bz)_I(Ij,ax5,as7)G(Ik,bh,vb)G(Il,ara,aq)G(Im,avk,bX)_I(In,ax6,sM)H(Io,bk,i6)A(Ip,rZ,aq)_I(Iq,awI,bI)H(Is,ax7,arZ)_I(It,bi,ui)H(Iu,tl,aq)G(Iv,awc,cc)H(Iw,ax8,avW)H(Ix,bH,jr)\
A(Iy,lQ,aq)H(Iz,at_,bV)G(IA,kb,kH)G(IB,aY,du)G(ID,aA4,aq)H(IE,av8,bN)G(IF,kc,kK)H(IG,aU,e_)_I(II,ud,aq)H(IJ,vj,vJ)A(IK,awl,we)G(IL,aT,jb)H(IO,tA,aq)H(IP,uU,sC)A(IQ,awZ,wf)H(IR,aM,ja)A(IS,asu,aq)G(IT,avw,dD)_I(IU,au9,aAK)H(IV,gf,jA)H(IX,aq6,aq)H(IY,auY,eF)A(IZ,aun,aAJ)G(I0,gg,jp)A(I1,sY,aq)_I(I2,avB,dr)A(I3,au7,aAI)A(I4,fT,jC)G(I5,aq3,aq)H(I6,avx,fn)_I(I7,aul,aAH)G(I8,l8,uT)_I(I9,asb,aq)A(I_,aw2,br)H(Ja,ln,h2)_I(Jb,aM,av5)H(Jc,atp,aq)G(Jd,vL,bp)G(Je,lm,iH)H(Jf,aT,jL)_I(Jg,mr,aq)G(Jh,vr,bp)A(Ji,axS,xG)_I(Jj,a_,jE)H(Jk,sp,aq)A(Jl,vH,br)_I(Jm,wJ,auj)H(Jn,bd,up)A(Jo,tb,aq)H(Jp,awf,cc)G(Jq,wj,aqv)A(Jr,bq,js)H(Js,sc,aq)A(Jt,awT,bI)G(Ju,wi,arX)G(Jv,bC,uk)_I(Jw,atn,aq)H(Jx,avZ,bX)A(Jz,wh,iG)A(JA,bF,eS)H(JB,sf,aq)H(JC,avT,bz)A(JD,wg,as9)_I(JE,bE,ve)\
_I(JF,mm,aq)_I(JG,aw3,br)_I(JH,ln,ayJ)H(JI,aM,un)H(JK,iq,aq)H(JL,vt,bp)H(JM,lm,rS)_I(JN,aT,fc)_I(JO,asM,aq)A(JP,asN,bA)G(JQ,ic,kE)H(JR,bT,yn)H(JT,yW,aq)H(JU,aAZ,bl)H(JV,kZ,kG)_I(JW,bu,f5)_I(JX,Ah,aq)A(JY,r5,cd)H(J0,yJ,fX)G(J1,bh,gl)H(J2,lI,aq)H(J3,Av,bM)A(J4,azy,tv)A(J5,bk,f6)A(J6,Ae,aq)A(J8,aqR,bZ)A(J9,yL,gi)G(J_,bi,dT)H(Ka,yZ,aq)_I(Kb,AD,bP)H(Kc,yK,xb)H(Kd,bH,dY)_I(Ke,arx,aq)G(Kg,awq,bl)A(Kh,gj,kD)_I(Ki,aY,ax_)H(Kj,lM,aq)_I(Kk,AC,bA)_I(Kl,d3,kF)H(Km,aU,gn)_I(Kn,aqb,aq)_I(Ko,ave,bA)_I(Kq,asG,ic)G(Kr,bT,aAl)H(Ks,are,aq)H(Kt,atW,bl)G(Ku,aqn,kZ)A(Kv,bu,ys)_I(Kw,ar7,aq)_I(Kx,avb,cd)A(Ky,aql,fX)H(Kz,bh,zJ)H(KB,Au,aq)H(KC,arc,bM)H(KD,asI,tv)_I(KE,bk,asW)_I(KF,ar4,aq)A(KG,awy,bZ)G(KH,zk,gi)H(KI,bi,xh)G(KJ,atA,aq)_I(KK,avh,bP)_I(KM,arG,xb)G(KN,bH,aza)\
A(KO,ap7,aq)H(KP,awE,bl)G(KQ,i4,gj)A(KR,aY,zN)G(KS,arg,aq)_I(KT,jI,bA)A(KU,rP,d3)G(KV,aU,aAm)A(KX,aq0,aq)A(KY,asm,bO)A(KZ,ib,zV)_I(K0,a_,f2)G(K1,atj,aq)A(K2,aut,bY)A(K3,ia,zS)A(K4,bd,fI)A(K6,sx,aq)A(K7,td,bP)_I(K8,aAC,zC)A(K9,bq,dZ)H(K_,Al,aq)_I(La,aqV,bZ)G(Lb,zX,gx)_I(Lc,bC,fK)A(Le,ss,aq)G(Lf,ub,bM)G(Lg,aAB,iI)H(Lh,bF,k4)G(Li,Ap,aq)_I(Lj,sh,cd)_I(Lk,zW,gk)_I(Ll,bE,gm)_I(Ln,sa,aq)A(Lo,as_,bY)G(Lp,mg,zR)A(Lq,aM,fJ)H(Lr,s8,aq)A(Ls,atq,bO)G(Lt,lq,zU)_I(Lu,aT,f3)_I(Lw,sk,aq)A(Lx,asl,bO)G(Ly,ib,az4)A(Lz,a_,lv)H(LA,s2,aq)A(LB,atk,bY)G(LC,ia,atw)_I(LD,bd,xf)_I(LE,tM,aq)A(LF,atV,bP)_I(LH,zC,arH)_I(LI,bq,ls)G(LJ,asf,aq)_I(LK,awP,bZ)A(LL,gx,zl)A(LM,bC,ayg)A(LN,iS,aq)G(LO,tG,bM)H(LP,iI,asJ)G(LQ,bF,ly)G(LS,ash,aq)A(LT,aur,cd)G(LU,gk,aqm)A(LV,bE,zK)\
_I(LW,aqU,aq)_I(LX,jU,bY)H(LY,mg,rK)_I(LZ,aM,k3)H(L0,asw,aq)_I(L1,auy,bO)H(L3,lq,ti)A(L4,aT,lx)A(L6,tQ,aq)_I(L7,uJ,aw_)_I(L8,dX,aww)A(L9,aU,k6)G(Mb,hY,aq)H(Mc,tg,vO)A(Md,fW,awF)G(Me,aY,xj)A(Mf,aro,aq)A(Mg,asC,fo)G(Mh,eQ,ayB)_I(Mi,h4,lC)G(Mk,ap2,aq)H(Ml,aAY,dH)H(Mm,eW,ayA)H(Mn,gh,yx)_I(Mo,arl,aq)A(Mp,asA,eJ)H(Mq,eR,ayz)_I(Ms,iE,k8)G(Mt,aA9,aq)_I(Mu,arq,dE)G(Mv,eX,ayy)A(Mw,l9,lB)A(Mx,rw,aq)_I(My,awD,bY)H(Mz,i4,zD)H(MA,aY,xe)G(MC,aA5,aq)_I(MD,avX,bO)H(ME,zp,zF)G(MF,aU,yo)A(MG,lW,aq)_I(MH,rx,bO)G(MI,arS,kE)H(MJ,bT,fZ)G(MK,Ax,aq)_I(ML,asx,bY)G(MN,aqA,kG)G(MO,bu,kn)_I(MP,r4,aq)A(MQ,ar8,bP)A(MR,xw,ax9)G(MS,bh,k0)H(MT,arb,aq)A(MU,atv,bZ)A(MV,xz,kX)H(MW,bk,wo)_I(MZ,r1,aq)G(M0,awH,bM)H(M1,xy,xa)_I(M2,bi,xg)G(M3,tm,aq)A(M4,asP,cd)H(M5,xx,kY)H(M6,bH,yk)\
_I(M7,lR,aq)_I(M8,ap8,bY)H(M_,zD,kD)G(Na,aY,cV)H(Nb,AA,aq)_I(Nc,ari,bO)H(Nd,zF,kF)H(Ne,aU,f1)A(Ng,ue,aq)A(Nh,vk,vN)G(Ni,yh,awx)G(Nk,aT,km)G(Nm,atb,aq)A(Nn,ua,sO)G(No,zG,aw0)H(Np,aM,ko)_I(Nq,asv,aq)A(Nr,ath,dE)A(Ns,auq,azH)H(Nu,gf,lA)G(Nv,aq7,aq)_I(Nw,asr,eJ)_I(Nx,jh,azG)G(Ny,gg,k7)_I(Nz,sZ,aq)G(NA,atR,dH)_I(NB,jt,azF)A(ND,fT,lz)H(NE,aq4,aq)_I(NF,asp,fo)A(NG,jg,azE)G(NH,l8,lD)A(NI,asc,aq)G(NJ,awS,bl)_I(NK,lr,sI)G(NL,aM,yr)G(NN,tI,aq)A(NP,uf,bA)A(NQ,mf,ti)A(NR,aT,mh)A(NS,ms,aq)A(NT,sl,bA)_I(NU,me,zV)_I(NV,a_,lu)G(NW,im,aq)H(NX,s3,bl)A(NZ,gy,zS)H(N0,bd,f4)_I(N1,tc,aq)_I(N2,ats,cd)_I(N3,yI,lp)A(N4,bq,yl)G(N5,sd,aq)H(N6,awV,bM)_I(N7,yH,aqw)G(N8,bC,xi)A(N_,tF,aq)_I(Oa,uH,bZ)G(Ob,yG,yc)A(Oc,bF,fL)G(Od,sg,aq)_I(Oe,asi,bP)G(Of,yF,aAc)_I(Og,bE,k1)\
A(Oh,mn,aq)G(Oi,awR,bl)A(Ok,lr,zR)H(Ol,aM,k2)G(Om,ir,aq)_I(On,s9,bA)_I(Oo,mf,zU)_I(Op,aT,lw)X(adO,MX,ar)E(adP,AG,as)E(afe,AR,lb)X(agE,A7,aN)X(hI,Bd,ac)E(anK,BW,ar)E(anT,B7,as)E(an2,Ch,kr)X(aoa,Cs,aO)X(hR,CD,ac)X(ah4,De,ar)X(aic,Dp,as)X(ail,DA,yQ)X(aiu,DL,aE)E(hJ,DW,ac)E(ad9,EC,ar)X(ad_,EN,as)X(aea,EY,kA)X(aeb,Fa,aF)E(gY,Fl,ac)E(aff,FQ,ar)X(afo,F0,as)X(afx,Gb,yC)E(afG,Gm,aO)X(ho,Gw,ac)X(adR,G4,ar)X(adS,He,as)E(adT,Hp,yO)E(adU,Hz,aN)X(gU,HJ,ac)E(akT,Ig,ar)E(ak2,Ir,as)E(ala,IC,ayk)E(alj,IN,aF)E(hN,IW,ac)X(aep,Jy,ar)E(aeq,JJ,as)E(aer,JS,azR)E(aes,JZ,aE)E(g3,J7,ac)X(adQ,Kf,ar)E(adZ,Kp,as)E(ad8,KA,azP)X(aeg,KL,aN)X(g2,KW,ac)E(ao9,K5,ar)E(aph,Ld,as)E(apq,Lm,xn)X(apz,Lv,aO)X(hU,LG,ac)X(ajt,LR,ar)X(ajC,L2,as)E(ajL,Ma,aAO)X(ajU,Mj,aE)E(hL,Mr,ac)E(aeh,MB,ar)\
X(aei,MM,as)E(aej,MY,ayo)X(aek,M9,aF)E(g0,Nj,ac)E(agF,Nt,ar)X(agO,NC,as)E(agX,NM,aAA)E(ag6,NY,aO)X(hG,N9,ac)X(ad0,Oj,ar)X(ad1,Oq,as)X(ad2,AH,aAN)E(ad3,AI,aN)X(gW,AJ,ac)E(amj,AK,ar)E(ams,AL,as)E(amB,AM,yz)E(amK,AN,aF)E(hP,AO,ac)X(aey,AP,ar)E(aez,AQ,as)E(aeA,AS,aAL)E(aeB,AT,aE)E(g5,AU,ac)X(ajs,AW,ar)E(akS,AX,as)E(ami,AY,la)E(anJ,AZ,aR)X(hT,A8,ac)E(aor,A9,ar)E(aoA,A_,as)X(aoJ,Ba,xq)E(aoS,Bb,aS)X(hS,Bc,ac)X(aiL,Be,ar)X(aiU,Bf,as)X(ai3,Bg,az9)E(ajb,Bh,aI)E(hK,Bi,ac)E(aec,Bj,ar)X(aed,Bk,as)E(aee,Bl,kU)E(aef,Bn,aH)E(gZ,Bo,ac)E(afX,Bq,ar)X(af6,Br,as)E(age,Bs,x9)X(agn,Bt,aS)X(hz,Bu,ac)X(adV,Bv,ar)X(adW,Bw,as)E(adX,Bx,yS)X(adY,By,aR)X(gV,Bz,ac)E(alB,BB,ar)E(alK,BC,as)X(alT,BD,ayl)X(al2,BE,aH)E(hO,BF,ac)X(aet,BG,ar)E(aeu,BH,as)E(aev,BJ,ll)X(aew,BK,aI)E(g4,BL,ac)\
X(aex,BM,ar)E(aeG,BN,as)E(aeP,BO,azL)E(aeY,BP,aR)X(hc,BQ,ac)E(apQ,BR,ar)E(apZ,BS,as)X(ap0,BT,azs)E(ap1,BU,aS)X(hV,BV,ac)X(aka,BX,ar)X(akj,BY,as)E(aks,BZ,az8)E(akB,B0,aI)E(hM,B1,ac)E(ael,B2,ar)X(aem,B3,as)X(aen,B4,ay2)E(aeo,B5,aH)E(g1,B6,ac)E(ahm,B8,ar)X(ahv,B9,as)X(ahE,B_,aAa)X(ahN,Ca,aS)X(hH,Cb,ac)X(ad4,Cc,ar)X(ad5,Cd,as)X(ad6,Ce,aAQ)X(ad7,Cf,aR)X(gX,Cg,ac)E(am1,Ci,ar)E(am_,Cj,as)X(anj,Ck,yA)X(ans,Cl,aH)E(hQ,Cm,ac)X(aeC,Cn,ar)E(aeD,Co,as)E(aeE,Cp,zu)X(aeF,Cq,aI)E(g6,Cr,ac)X(aeH,Cu,ar)X(aeI,Cv,as)X(aeJ,Cw,axA)X(aeK,Cx,aE)X(g7,Cy,ac)E(afP,CC,ar)X(afQ,CE,as)X(afR,CF,ayZ)X(afS,CG,aF)X(hp,CH,ac)X(afg,CK,ar)E(afh,CL,aQ)E(afi,CM,arM)X(afj,CN,eG)E(hf,CO,ac)E(ago,CQ,ar)E(agp,CR,aQ)E(agq,CS,atF)X(agr,CT,iF)E(hx,CU,ac)E(aeZ,CV,ar)E(ae0,CW,aQ)E(ae1,CX,asZ)E(ae2,CY,i0)\
X(ha,CZ,ac)X(af7,C0,ar)E(af8,C1,aQ)X(af9,C2,auh)E(af_,C3,dl)X(ht,C4,ac)E(afy,C5,ar)E(afz,C6,as)X(afA,C7,xo)E(afB,C8,aF)E(hk,C9,ac)X(agG,C_,ar)E(agH,Da,as)E(agI,Db,azS)E(agJ,Dc,aE)E(hC,Dd,ac)X(aeQ,Df,ar)E(aeR,Dg,as)E(aeS,Dh,azO)X(aeT,Di,aN)X(g9,Dj,ac)E(afY,Dk,ar)E(afZ,Dl,as)X(af0,Dm,ayj)X(af1,Dn,aO)X(hr,Do,ac)X(afp,Dq,ar)X(afq,Dr,as)X(afr,Ds,xQ)X(afs,Dt,aE)E(hh,Du,ac)E(agw,Dv,ar)X(agx,Dw,as)E(agy,Dx,ayn)X(agz,Dy,aF)E(hA,Dz,ac)E(ae7,DB,ar)X(ae8,DC,as)E(ae9,DD,xr)E(ae_,DE,aO)X(hd,DF,ac)X(agf,DG,ar)X(agg,DH,as)E(agh,DI,xO)E(agi,DJ,aN)X(hv,DK,ac)E(afH,DM,ar)E(afI,DN,as)X(afJ,DO,wr)E(afK,DP,aF)E(hm,DQ,ac)X(agP,DR,ar)E(agQ,DS,as)E(agR,DT,ayK)E(agS,DU,aE)E(hE,DV,ac)X(aeL,DX,ar)X(aeM,DY,as)X(aeN,DZ,ayY)E(aeO,D0,aI)X(g8,D1,ac)E(afT,D3,ar)X(afU,D4,as)E(afV,D5,axo)\
E(afW,D7,aH)X(hq,D8,ac)X(afk,D9,ar)E(afl,D_,aQ)E(afm,Ea,atH)E(afn,Eb,c_)E(hg,Ec,ac)E(ags,Ed,ar)E(agt,Ee,aQ)X(agu,Ef,arO)E(agv,Eg,l_)E(hy,Eh,ac)E(ae3,Ei,ar)E(ae4,Ej,aQ)X(ae5,Ek,as1)X(ae6,El,h6)X(hb,Em,ac)X(aga,En,ar)E(agb,Eo,aQ)X(agc,Ep,aqt)X(agd,Eq,h5)X(hu,Er,ac)E(afC,Es,ar)E(afD,Et,as)E(afE,Eu,xp)X(afF,Ev,aH)E(hl,Ew,ac)X(agK,Ex,ar)E(agL,Ey,as)E(agM,Ez,rR)X(agN,EA,aI)E(hD,EB,ac)X(aeU,ED,ar)E(aeV,EE,as)E(aeW,EF,azM)E(aeX,EG,aR)X(g_,EH,ac)E(af2,EI,ar)E(af3,EJ,as)E(af4,EK,ax4)E(af5,EL,aS)X(hs,EM,ac)X(aft,EO,ar)X(afu,EP,as)X(afv,EQ,az_)E(afw,ER,aI)E(hj,ES,ac)E(agA,ET,ar)X(agB,EU,as)X(agC,EV,ay3)E(agD,EW,aH)E(hB,EX,ac)E(afa,EZ,ar)X(afb,E0,as)X(afc,E1,ayW)X(afd,E2,aS)X(he,E3,ac)X(agj,E4,ar)X(agk,E5,as)E(agl,E6,ay1)X(agm,E7,aR)X(hw,E_,ac)E(afL,Fb,ar)E(afM,Fc,as)\
E(afN,Fd,ks)X(afO,Fe,aH)E(hn,Ff,ac)X(agT,Fg,ar)E(agU,Fh,as)E(agV,Fi,aAb)X(agW,Fj,aI)E(hF,Fk,ac)X(agY,Fn,ar)E(agZ,Fo,at)X(ag0,Fp,jD)X(ag1,Fq,aN)E(ah5,Fr,ar)E(ah6,Fs,at)X(ah7,Ft,auR)X(ah8,Fu,aO)X(ahw,Fw,ar)X(ahx,Fx,at)E(ahy,Fy,au3)X(ahz,Fz,aE)E(aiD,FA,ar)X(aiE,FB,at)E(aiF,FC,um)X(aiG,FD,aF)E(ahe,FE,ar)X(ahf,FF,at)E(ahg,FG,at3)E(ahh,FH,aO)X(aim,FI,ar)X(ain,FJ,at)X(aio,FK,jF)E(aip,FL,aN)E(ahO,FM,ar)E(ahP,FN,at)X(ahQ,FO,at9)E(ahR,FP,aF)X(aiV,FR,ar)E(aiW,FS,at)X(aiX,FT,avH)E(aiY,FU,aE)X(ag7,FV,ar)E(ag8,FW,at)X(ag9,FX,avE)X(ag_,FY,aN)E(aid,FZ,ar)E(aie,F1,at)X(aif,F2,avp)X(aig,F3,aO)X(ahF,F4,ar)X(ahG,F5,at)E(ahH,F6,avL)X(ahI,F7,aE)E(aiM,F8,ar)X(aiN,F_,at)E(aiO,Ga,auH)X(aiP,Gc,aF)E(ahn,Gd,ar)X(aho,Ge,at)E(ahp,Gf,auD)E(ahq,Gg,aO)X(aiv,Gh,ar)X(aiw,Gi,at)X(aix,Gj,avO)E(aiy,Gk,aN)\
E(ahW,Gl,ar)E(ahX,Gn,at)X(ahY,Go,auN)E(ahZ,Gp,aF)X(ai4,Gq,ar)E(ai5,Gr,at)X(ai6,Gs,av7)E(ai7,Gt,aE)X(ag2,Gu,ar)E(ag3,Gv,at)X(ag4,Gx,au2)E(ag5,Gy,aR)E(ah9,Gz,ar)E(ah_,GA,at)E(aia,GB,ur)E(aib,GC,aS)X(ahA,GD,ar)X(ahB,GE,at)E(ahC,GF,avU)E(ahD,GG,aI)E(aiH,GH,ar)X(aiI,GI,at)X(aiJ,GJ,at6)E(aiK,GK,aH)E(ahi,GL,ar)X(ahj,GM,at)X(ahk,GN,auI)X(ahl,GO,aS)X(aiq,GP,ar)X(air,GQ,at)X(ais,GR,au4)X(ait,GS,aR)E(ahS,GT,ar)E(ahT,GU,at)E(ahU,GV,jn)X(ahV,GW,aH)X(aiZ,GX,ar)E(ai0,GY,at)X(ai1,GZ,awa)X(ai2,G0,aI)X(aha,G1,ar)E(ahb,G2,at)X(ahc,G3,avK)E(ahd,G5,aR)E(aih,G6,ar)E(aii,G7,at)E(aij,G8,auP)E(aik,G9,aS)X(ahJ,G_,ar)X(ahK,Ha,at)E(ahL,Hb,awd)E(ahM,Hc,aI)E(aiQ,Hd,ar)X(aiR,Hf,at)X(aiS,Hg,auF)E(aiT,Hh,aH)E(ahr,Hi,ar)X(ahs,Hj,at)X(aht,Hk,avl)X(ahu,Hl,aS)X(aiz,Hm,ar)X(aiA,Hn,at)X(aiB,Ho,avR)X(aiC,Hq,aR)\
E(ah0,Hr,ar)E(ah1,Hs,at)E(ah2,Ht,jx)X(ah3,Hu,aH)X(ai8,Hv,ar)E(ai9,Hw,at)X(ai_,Hx,awt)X(aja,Hy,aI)X(ajc,HB,ar)X(ajd,HC,at)E(aje,HD,au0)X(ajf,HE,aE)E(akk,HG,ar)X(akl,HH,at)E(akm,HI,aue)X(akn,HK,aF)X(ajM,HL,ar)E(ajN,HM,aP)X(ajO,HN,avr)X(ajP,HO,eG)E(akU,HP,ar)E(akV,HQ,aP)X(akW,HR,avz)X(akX,HS,iF)E(aju,HT,ar)E(ajv,HU,aP)X(ajw,HV,auV)E(ajx,HW,i0)X(akC,HX,ar)E(akD,HY,aP)E(akE,HZ,avt)E(akF,H0,dl)E(aj3,H1,ar)E(aj4,H2,at)E(aj5,H3,avo)E(aj6,H4,aF)X(alb,H5,ar)E(alc,H6,at)X(ald,H7,avI)E(ale,H8,aE)X(ajk,H9,ar)E(ajl,H_,at)X(ajm,Ia,avD)X(ajn,Ib,aN)E(akt,Ic,ar)E(aku,Id,at)E(akv,Ie,aua)X(akw,If,aO)X(ajV,Ih,ar)X(ajW,Ii,at)E(ajX,Ij,avM)X(ajY,Ik,aE)E(ak3,Il,ar)X(ak4,Im,at)X(ak5,In,auG)X(ak6,Io,aF)E(ajD,Ip,ar)X(ajE,Iq,at)X(ajF,Is,auC)E(ajG,It,aO)X(akK,Iu,ar)X(akL,Iv,at)X(akM,Iw,avP)E(akN,Ix,aN)\
E(akb,Iy,ar)E(akc,Iz,at)E(akd,IA,auL)E(ake,IB,aF)X(alk,ID,ar)E(alm,IE,at)X(aln,IF,au1)E(alo,IG,aE)X(ajg,II,ar)X(ajh,IJ,at)E(aji,IK,auf)E(ajj,IL,aI)E(ako,IO,ar)X(akp,IP,at)X(akq,IQ,auc)E(akr,IR,aH)X(ajQ,IS,ar)E(ajR,IT,aP)X(ajS,IU,avv)E(ajT,IV,c_)E(akY,IX,ar)E(akZ,IY,aP)E(ak0,IZ,auX)E(ak1,I0,l_)E(ajy,I1,ar)E(ajz,I2,aP)E(ajA,I3,avA)X(ajB,I4,h6)X(akG,I5,ar)E(akH,I6,aP)E(akI,I7,auU)X(akJ,I8,h5)E(aj7,I9,ar)E(aj8,I_,at)X(aj9,Ja,vn)X(aj_,Jb,aH)X(alf,Jc,ar)E(alg,Jd,at)X(alh,Je,av_)X(ali,Jf,aI)X(ajo,Jg,ar)E(ajp,Jh,at)X(ajq,Ji,avJ)E(ajr,Jj,aR)E(akx,Jk,ar)E(aky,Jl,at)X(akz,Jm,auQ)E(akA,Jn,aS)X(ajZ,Jo,ar)X(aj0,Jp,at)E(aj1,Jq,au5)E(aj2,Jr,aI)E(ak7,Js,ar)X(ak8,Jt,at)E(ak9,Ju,auE)E(ak_,Jv,aH)E(ajH,Jw,ar)X(ajI,Jx,at)E(ajJ,Jz,at8)X(ajK,JA,aS)X(akO,JB,ar)X(akP,JC,at)X(akQ,JD,avS)X(akR,JE,aR)\
E(akf,JF,ar)E(akg,JG,at)X(akh,JH,auJ)X(aki,JI,aH)X(alp,JK,ar)E(alq,JL,at)X(alr,JM,vs)X(als,JN,aI)X(alt,JO,ar)X(alu,JP,as)X(alv,JQ,lt)X(alw,JR,aN)E(amC,JT,ar)X(amD,JU,as)X(amE,JV,azn)X(amF,JW,aO)X(al3,JX,ar)E(al4,JY,as)E(al5,J0,aAh)X(al6,J1,aE)E(ana,J2,ar)E(anb,J3,as)E(anc,J4,zQ)X(ane,J5,aF)E(alL,J6,ar)E(alM,J8,as)E(alN,J9,ayf)E(alO,J_,aO)X(amT,Ka,ar)E(amU,Kb,as)X(amV,Kc,zH)E(amW,Kd,aN)E(amk,Ke,ar)X(aml,Kg,as)X(amm,Kh,aya)E(amn,Ki,aF)X(ant,Kj,ar)X(anu,Kk,as)X(anv,Kl,aAn)E(anw,Km,aE)X(alC,Kn,ar)X(alD,Ko,as)E(alE,Kq,aAk)X(alF,Kr,aN)E(amL,Ks,ar)X(amM,Kt,as)E(amN,Ku,aAu)X(amO,Kv,aO)X(ama,Kw,ar)E(amb,Kx,as)X(amc,Ky,aqC)X(amd,Kz,aE)E(ank,KB,ar)E(anl,KC,as)X(anm,KD,aqJ)X(ann,KE,aF)E(alU,KF,ar)E(alV,KG,as)X(alW,KH,azp)E(alX,KI,aO)X(am2,KJ,ar)E(am3,KK,as)E(am4,KM,aqB)E(am5,KN,aN)\
E(amt,KO,ar)X(amu,KP,as)E(amv,KQ,yq)E(amw,KR,aF)X(anB,KS,ar)X(anC,KT,as)E(anD,KU,aqE)E(anE,KV,aE)X(alx,KX,ar)X(aly,KY,as)X(alz,KZ,azf)E(alA,K0,aR)E(amG,K1,ar)X(amH,K2,as)E(amI,K3,ayb)E(amJ,K4,aS)X(al7,K6,ar)E(al8,K7,as)E(al9,K8,az7)E(al_,K9,aI)E(anf,K_,ar)E(ang,La,as)X(anh,Lb,zP)E(ani,Lc,aH)E(alP,Le,ar)E(alQ,Lf,as)X(alR,Lg,azq)X(alS,Lh,aS)X(amX,Li,ar)E(amY,Lj,as)X(amZ,Lk,aAi)X(am0,Ll,aR)E(amo,Ln,ar)X(amp,Lo,as)E(amq,Lp,ayc)X(amr,Lq,aH)X(anx,Lr,ar)X(any,Ls,as)X(anz,Lt,azg)X(anA,Lu,aI)X(alG,Lw,ar)X(alH,Lx,as)E(alI,Ly,aAq)E(alJ,Lz,aR)E(amP,LA,ar)X(amQ,LB,as)X(amR,LC,azj)E(amS,LD,aS)X(ame,LE,ar)E(amf,LF,as)X(amg,LH,aAf)E(amh,LI,aI)E(ano,LJ,ar)E(anp,LK,as)E(anq,LL,aqI)E(anr,LM,aH)E(alY,LN,ar)E(alZ,LO,as)E(al0,LP,aAv)X(al1,LQ,aS)X(am6,LS,ar)E(am7,LT,as)E(am8,LU,aqD)X(am9,LV,aR)\
E(amx,LW,ar)X(amy,LX,as)X(amz,LY,azm)X(amA,LZ,aH)X(anF,L0,ar)X(anG,L1,as)E(anH,L3,aAs)X(anI,L4,aI)X(anL,L6,ar)E(anM,L7,as)E(anN,L8,azr)X(anO,L9,aE)E(aoT,Mb,ar)E(aoU,Mc,as)E(aoV,Md,ayi)X(aoW,Me,aF)X(aoj,Mf,ar)X(aok,Mg,aQ)X(aol,Mh,arN)X(aom,Mi,eG)E(apr,Mk,ar)X(aps,Ml,aQ)X(apt,Mm,atG)X(apu,Mn,iF)E(an3,Mo,ar)X(an4,Mp,aQ)X(an5,Mq,as0)E(an6,Ms,i0)X(ao_,Mt,ar)X(apa,Mu,aQ)E(apb,Mv,aui)E(apc,Mw,dl)E(aoB,Mx,ar)X(aoC,My,as)X(aoD,Mz,aqH)E(aoE,MA,aF)X(apI,MC,ar)X(apJ,MD,as)E(apK,ME,zM)E(apL,MF,aE)X(anU,MG,ar)X(anV,MH,as)X(anW,MI,aAj)X(anX,MJ,aN)E(ao1,MK,ar)X(ao2,ML,as)E(ao3,MN,aye)X(ao4,MO,aO)X(aos,MP,ar)E(aot,MQ,as)E(aou,MR,azc)X(aov,MS,aE)E(apA,MT,ar)E(apB,MU,as)X(apC,MV,yu)X(apD,MW,aF)E(aob,MZ,ar)E(aoc,M0,as)X(aod,M1,azo)E(aoe,M2,aO)X(api,M3,ar)E(apj,M4,as)X(apk,M5,azb)E(apl,M6,aN)\
E(aoK,M7,ar)X(aoL,M8,as)E(aoM,M_,ay0)E(aoN,Na,aF)X(apR,Nb,ar)X(apS,Nc,as)X(apT,Nd,aze)E(apU,Ne,aE)X(anP,Ng,ar)E(anQ,Nh,as)E(anR,Ni,ayX)E(anS,Nk,aI)E(aoX,Nm,ar)E(aoY,Nn,as)X(aoZ,No,ayh)E(ao0,Np,aH)X(aon,Nq,ar)X(aoo,Nr,aQ)X(aop,Ns,atI)E(aoq,Nu,c_)E(apv,Nv,ar)X(apw,Nw,aQ)E(apx,Nx,arP)E(apy,Ny,l_)E(an7,Nz,ar)X(an8,NA,aQ)E(an9,NB,as2)X(an_,ND,h6)X(apd,NE,ar)X(ape,NF,aQ)E(apf,NG,aqu)X(apg,NH,h5)E(aoF,NI,ar)X(aoG,NJ,as)E(aoH,NK,aAt)X(aoI,NL,aH)X(apM,NN,ar)X(apN,NP,as)E(apO,NQ,aqF)X(apP,NR,aI)X(anY,NS,ar)X(anZ,NT,as)X(an0,NU,aAo)E(an1,NV,aR)E(ao5,NW,ar)X(ao6,NX,as)X(ao7,NZ,azh)E(ao8,N0,aS)X(aow,N1,ar)E(aox,N2,as)E(aoy,N3,aAe)E(aoz,N4,aI)E(apE,N5,ar)E(apF,N6,as)E(apG,N7,yt)E(apH,N8,aH)E(aof,N_,ar)E(aog,Oa,as)E(aoh,Ob,ayV)X(aoi,Oc,aS)X(apm,Od,ar)E(apn,Oe,as)X(apo,Of,azd)X(app,Og,aR)\
E(aoO,Oh,ar)X(aoP,Oi,as)X(aoQ,Ok,azk)X(aoR,Ol,aH)X(apV,Om,ar)X(apW,On,as)X(apX,Oo,aAr)X(apY,Op,aI)O(Rp,agE,afe)O(Rq,Rp,adO)O(Rr,Rq,adP)O(Rs,Rr,hI)N(n6,Rs)Y(ob,0,0,n6)O(Sc,ami,anJ)O(Sd,Sc,ajs)O(Se,Sd,akS)O(Sf,Se,hT)N(n7,Sf)Y(ob,0,1,n7)O(SV,aeg,ad8)O(SW,SV,adQ)O(SX,SW,adZ)O(SY,SX,g2)N(ok,SY)Y(ob,0,2,ok)O(S7,aeP,aeY)O(S8,S7,aex)O(S9,S8,aeG)O(S_,S9,hc)N(ow,S_)Y(ob,0,3,ow)O(Ta,afG,afx)O(Tb,Ta,aff)O(Tc,Tb,afo)O(Td,Tc,ho)N(oz,Td)Y(ob,0,4,oz)O(Te,age,agn)O(Tf,Te,afX)O(Tg,Tf,af6)O(Th,Tg,hz)N(oA,Th)Y(ob,0,5,oA)O(Ti,ag6,agX)O(Tj,Ti,agF)O(Tk,Tj,agO)O(Tl,Tk,hG)N(oB,Tl)Y(ob,0,6,oB)O(Tm,ahE,ahN)O(Tn,Tm,ahm)O(To,Tn,ahv)O(Tp,To,hH)N(oC,Tp)Y(ob,0,7,oC)O(Tq,aiu,ail)O(Tr,Tq,ah4)O(Ts,Tr,aic)O(Tt,Ts,hJ)N(oD,Tt)Y(ob,0,8,oD)O(Tu,ai3,ajb)O(Tv,Tu,aiL)\
O(Tw,Tv,aiU)O(Tx,Tw,hK)N(oE,Tx)Y(ob,0,9,oE)O(Rt,ajU,ajL)O(Ru,Rt,ajt)O(Rv,Ru,ajC)O(Rw,Rv,hL)N(n9,Rw)Y(ob,0,10,n9)O(Rx,aks,akB)O(Ry,Rx,aka)O(Rz,Ry,akj)O(RA,Rz,hM)N(n_,RA)Y(ob,0,11,n_)O(RB,alj,ala)O(RC,RB,akT)O(RD,RC,ak2)O(RE,RD,hN)N(oc,RE)Y(ob,0,12,oc)O(RF,alT,al2)O(RG,RF,alB)O(RH,RG,alK)O(RI,RH,hO)N(od,RI)Y(ob,0,13,od)O(RJ,amK,amB)O(RK,RJ,amj)O(RL,RK,ams)O(RM,RL,hP)N(oe,RM)Y(ob,0,14,oe)O(RN,anj,ans)O(RO,RN,am1)O(RP,RO,am_)O(RQ,RP,hQ)N(of,RQ)Y(ob,0,15,of)O(RR,aoa,an2)O(RS,RR,anK)O(RT,RS,anT)O(RU,RT,hR)N(og,RU)Y(ob,0,16,og)O(RV,aoJ,aoS)O(RW,RV,aor)O(RX,RW,aoA)O(RY,RX,hS)N(oh,RY)Y(ob,0,17,oh)O(RZ,apz,apq)O(R6,RZ,ao9)O(R7,R6,aph)O(R8,R7,hU)N(oi,R8)Y(ob,0,18,oi)O(R9,ap0,ap1)O(R_,R9,apQ)O(Sa,R_,apZ)O(Sb,Sa,hV)N(oj,Sb)Y(ob,0,19,oj)\
O(Sg,adU,adT)O(Sh,Sg,adR)O(Si,Sh,adS)O(Sj,Si,gU)N(ol,Sj)Y(ob,0,20,ol)O(Sk,adX,adY)O(Sl,Sk,adV)O(Sm,Sl,adW)O(Sn,Sm,gV)N(om,Sn)Y(ob,0,21,om)O(So,ad3,ad2)O(Sp,So,ad0)O(Sq,Sp,ad1)O(Sr,Sq,gW)N(on,Sr)Y(ob,0,22,on)O(Ss,ad6,ad7)O(St,Ss,ad4)O(Su,St,ad5)O(Sv,Su,gX)N(oo,Sv)Y(ob,0,23,oo)O(Sw,aeb,aea)O(Sx,Sw,ad9)O(Sy,Sx,ad_)O(Sz,Sy,gY)N(op,Sz)Y(ob,0,24,op)O(SA,aee,aef)O(SB,SA,aec)O(SC,SB,aed)O(SD,SC,gZ)N(oq,SD)Y(ob,0,25,oq)O(SE,aek,aej)O(SF,SE,aeh)O(SG,SF,aei)O(SI,SG,g0)N(os,SI)Y(ob,0,26,os)O(SJ,aen,aeo)O(SK,SJ,ael)O(SL,SK,aem)O(SM,SL,g1)N(ot,SM)Y(ob,0,27,ot)O(SN,aes,aer)O(SO,SN,aep)O(SP,SO,aeq)O(SQ,SP,g3)N(ou,SQ)Y(ob,0,28,ou)O(SR,aev,aew)O(SS,SR,aet)O(ST,SS,aeu)O(SU,ST,g4)N(ov,SU)Y(ob,0,29,ov)O(SZ,aeB,aeA)O(S0,SZ,aey)O(S1,S0,aez)O(S2,S1,g5)\
N(ox,S2)Y(ob,0,30,ox)O(S3,aeE,aeF)O(S4,S3,aeC)O(S5,S4,aeD)O(S6,S5,g6)N(oy,S6)Y(ob,0,31,oy)O(Ty,aeK,aeJ)O(Tz,Ty,aeH)O(TA,Tz,aeI)O(TB,TA,g7)N(oF,TB)Y(ob,1,0,oF)O(Uf,aeN,aeO)O(Ug,Uf,aeL)O(Uh,Ug,aeM)O(Ui,Uh,g8)N(oG,Ui)Y(ob,1,1,oG)O(UY,aeT,aeS)O(UZ,UY,aeQ)O(U0,UZ,aeR)O(U1,U0,g9)N(oR,U1)Y(ob,1,2,oR)O(U_,aeW,aeX)O(Va,U_,aeU)O(Vb,Va,aeV)O(Vc,Vb,g_)N(o3,Vc)Y(ob,1,3,o3)O(Vd,ae2,ae1)O(Ve,Vd,aeZ)O(Vf,Ve,ae0)O(Vg,Vf,ha)N(o6,Vg)Y(ob,1,4,o6)O(Vh,ae5,ae6)O(Vi,Vh,ae3)O(Vj,Vi,ae4)O(Vk,Vj,hb)N(o7,Vk)Y(ob,1,5,o7)O(Vl,ae_,ae9)O(Vm,Vl,ae7)O(Vn,Vm,ae8)O(Vo,Vn,hd)N(o9,Vo)Y(ob,1,6,o9)O(Vp,afc,afd)O(Vq,Vp,afa)O(Vr,Vq,afb)O(Vs,Vr,he)N(o_,Vs)Y(ob,1,7,o_)O(Vt,afj,afi)O(Vu,Vt,afg)O(Vv,Vu,afh)O(Vw,Vv,hf)N(pa,Vw)Y(ob,1,8,pa)O(Vx,afm,afn)O(Vy,Vx,afk)\
O(Vz,Vy,afl)O(VA,Vz,hg)N(pb,VA)Y(ob,1,9,pb)O(TC,afs,afr)O(TD,TC,afp)O(TE,TD,afq)O(TF,TE,hh)N(oH,TF)Y(ob,1,10,oH)O(TG,afv,afw)O(TH,TG,aft)O(TI,TH,afu)O(TJ,TI,hj)N(oI,TJ)Y(ob,1,11,oI)O(TK,afB,afA)O(TL,TK,afy)O(TM,TL,afz)O(TN,TM,hk)N(oJ,TN)Y(ob,1,12,oJ)O(TO,afE,afF)O(TP,TO,afC)O(TQ,TP,afD)O(TR,TQ,hl)N(oK,TR)Y(ob,1,13,oK)O(TS,afK,afJ)O(TT,TS,afH)O(TU,TT,afI)O(TV,TU,hm)N(oL,TV)Y(ob,1,14,oL)O(TW,afN,afO)O(TX,TW,afL)O(TY,TX,afM)O(TZ,TY,hn)N(oM,TZ)Y(ob,1,15,oM)O(T0,afS,afR)O(T1,T0,afP)O(T2,T1,afQ)O(T3,T2,hp)N(oN,T3)Y(ob,1,16,oN)O(T4,afV,afW)O(T5,T4,afT)O(T6,T5,afU)O(T7,T6,hq)N(oO,T7)Y(ob,1,17,oO)O(T8,af1,af0)O(T9,T8,afY)O(T_,T9,afZ)O(Ua,T_,hr)N(oP,Ua)Y(ob,1,18,oP)O(Ub,af4,af5)O(Uc,Ub,af2)O(Ud,Uc,af3)O(Ue,Ud,hs)N(oQ,Ue)Y(ob,1,19,oQ)\
O(Uj,af_,af9)O(Uk,Uj,af7)O(Ul,Uk,af8)O(Um,Ul,ht)N(oS,Um)Y(ob,1,20,oS)O(Un,agc,agd)O(Uo,Un,aga)O(Up,Uo,agb)O(Uq,Up,hu)N(oT,Uq)Y(ob,1,21,oT)O(Ur,agi,agh)O(Us,Ur,agf)O(Ut,Us,agg)O(Uu,Ut,hv)N(oU,Uu)Y(ob,1,22,oU)O(Uv,agl,agm)O(Uw,Uv,agj)O(Ux,Uw,agk)O(Uy,Ux,hw)N(oV,Uy)Y(ob,1,23,oV)O(Uz,agr,agq)O(UA,Uz,ago)O(UB,UA,agp)O(UC,UB,hx)N(oW,UC)Y(ob,1,24,oW)O(UD,agu,agv)O(UE,UD,ags)O(UF,UE,agt)O(UG,UF,hy)N(oX,UG)Y(ob,1,25,oX)O(UH,agz,agy)O(UI,UH,agw)O(UJ,UI,agx)O(UK,UJ,hA)N(oY,UK)Y(ob,1,26,oY)O(UL,agC,agD)O(UM,UL,agA)O(UN,UM,agB)O(UO,UN,hB)N(oZ,UO)Y(ob,1,27,oZ)O(UP,agJ,agI)O(UQ,UP,agG)O(UR,UQ,agH)O(US,UR,hC)N(o0,US)Y(ob,1,28,o0)O(UT,agM,agN)O(UU,UT,agK)O(UW,UU,agL)O(UX,UW,hD)N(o2,UX)Y(ob,1,29,o2)O(U2,agS,agR)O(U3,U2,agP)O(U4,U3,agQ)O(U5,U4,hE)\
N(o4,U5)Y(ob,1,30,o4)O(U6,agV,agW)O(U7,U6,agT)O(U8,U7,agU)O(U9,U8,hF)N(o5,U9)Y(ob,1,31,o5)O(VB,ag1,ag0)O(VC,VB,agY)O(VD,VC,agZ)O(VE,VD,hI)N(pc,VE)Y(ob,2,0,pc)O(Wi,ag4,ag5)O(Wj,Wi,ag2)O(Wk,Wj,ag3)O(Wl,Wk,hT)N(pd,Wl)Y(ob,2,1,pd)O(W0,ag_,ag9)O(W1,W0,ag7)O(W2,W1,ag8)O(W3,W2,g2)N(pp,W3)Y(ob,2,2,pp)O(Xb,ahc,ahd)O(Xc,Xb,aha)O(Xd,Xc,ahb)O(Xe,Xd,hc)N(pB,Xe)Y(ob,2,3,pB)O(Xf,ahh,ahg)O(Xg,Xf,ahe)O(Xi,Xg,ahf)O(Xj,Xi,ho)N(pE,Xj)Y(ob,2,4,pE)O(Xk,ahk,ahl)O(Xm,Xk,ahi)O(Xn,Xm,ahj)O(Xo,Xn,hz)N(pF,Xo)Y(ob,2,5,pF)O(Xp,ahq,ahp)O(Xq,Xp,ahn)O(Xr,Xq,aho)O(Xs,Xr,hG)N(pG,Xs)Y(ob,2,6,pG)O(Xt,aht,ahu)O(Xu,Xt,ahr)O(Xw,Xu,ahs)O(Xx,Xw,hH)N(pH,Xx)Y(ob,2,7,pH)O(Xy,ahz,ahy)O(Xz,Xy,ahw)O(XA,Xz,ahx)O(XB,XA,hJ)N(pI,XB)Y(ob,2,8,pI)O(XC,ahC,ahD)O(XD,XC,ahA)\
O(XE,XD,ahB)O(XF,XE,hK)N(pJ,XF)Y(ob,2,9,pJ)O(VF,ahI,ahH)O(VG,VF,ahF)O(VH,VG,ahG)O(VI,VH,hL)N(pe,VI)Y(ob,2,10,pe)O(VJ,ahL,ahM)O(VK,VJ,ahJ)O(VL,VK,ahK)O(VM,VL,hM)N(pf,VM)Y(ob,2,11,pf)O(VN,ahR,ahQ)O(VO,VN,ahO)O(VP,VO,ahP)O(VQ,VP,hN)N(pg,VQ)Y(ob,2,12,pg)O(VR,ahU,ahV)O(VS,VR,ahS)O(VT,VS,ahT)O(VU,VT,hO)N(ph,VU)Y(ob,2,13,ph)O(VV,ahZ,ahY)O(VW,VV,ahW)O(VX,VW,ahX)O(VY,VX,hP)N(pj,VY)Y(ob,2,14,pj)O(VZ,ah2,ah3)O(V0,VZ,ah0)O(V1,V0,ah1)O(V2,V1,hQ)N(pk,V2)Y(ob,2,15,pk)O(V3,ah8,ah7)O(V4,V3,ah5)O(V5,V4,ah6)O(V6,V5,hR)N(pl,V6)Y(ob,2,16,pl)O(V7,aia,aib)O(V8,V7,ah9)O(V9,V8,ah_)O(V_,V9,hS)N(pm,V_)Y(ob,2,17,pm)O(Wa,aig,aif)O(Wb,Wa,aid)O(Wc,Wb,aie)O(Wd,Wc,hU)N(pn,Wd)Y(ob,2,18,pn)O(We,aij,aik)O(Wf,We,aih)O(Wg,Wf,aii)O(Wh,Wg,hV)N(po,Wh)Y(ob,2,19,po)\
O(Wm,aip,aio)O(Wn,Wm,aim)O(Wo,Wn,ain)O(Wp,Wo,gU)N(pq,Wp)Y(ob,2,20,pq)O(Wq,ais,ait)O(Wr,Wq,aiq)O(Ws,Wr,air)O(Wt,Ws,gV)N(pr,Wt)Y(ob,2,21,pr)O(Wu,aiy,aix)O(Wv,Wu,aiv)O(Ww,Wv,aiw)O(Wx,Ww,gW)N(ps,Wx)Y(ob,2,22,ps)O(Wy,aiB,aiC)O(Wz,Wy,aiz)O(WA,Wz,aiA)O(WB,WA,gX)N(pt,WB)Y(ob,2,23,pt)O(WC,aiG,aiF)O(WD,WC,aiD)O(WE,WD,aiE)O(WF,WE,gY)N(pu,WF)Y(ob,2,24,pu)O(WG,aiJ,aiK)O(WH,WG,aiH)O(WI,WH,aiI)O(WJ,WI,gZ)N(pv,WJ)Y(ob,2,25,pv)O(WK,aiP,aiO)O(WL,WK,aiM)O(WM,WL,aiN)O(WN,WM,g0)N(px,WN)Y(ob,2,26,px)O(WO,aiS,aiT)O(WP,WO,aiQ)O(WQ,WP,aiR)O(WR,WQ,g1)N(py,WR)Y(ob,2,27,py)O(WS,aiY,aiX)O(WT,WS,aiV)O(WU,WT,aiW)O(WV,WU,g3)N(pz,WV)Y(ob,2,28,pz)O(WW,ai1,ai2)O(WX,WW,aiZ)O(WY,WX,ai0)O(WZ,WY,g4)N(pA,WZ)Y(ob,2,29,pA)O(W4,ai7,ai6)O(W5,W4,ai4)O(W6,W5,ai5)O(W7,W6,g5)\
N(pC,W7)Y(ob,2,30,pC)O(W8,ai_,aja)O(W9,W8,ai8)O(W_,W9,ai9)O(Xa,W_,g6)N(pD,Xa)Y(ob,2,31,pD)O(XG,ajf,aje)O(XH,XG,ajc)O(XI,XH,ajd)O(XJ,XI,g7)N(pK,XJ)Y(ob,3,0,pK)O(Yp,aji,ajj)O(Yq,Yp,ajg)O(Yr,Yq,ajh)O(Ys,Yr,g8)N(pL,Ys)Y(ob,3,1,pL)O(Y7,ajn,ajm)O(Y8,Y7,ajk)O(Y9,Y8,ajl)O(Y_,Y9,g9)N(pW,Y_)Y(ob,3,2,pW)O(Zi,ajq,ajr)O(Zj,Zi,ajo)O(Zk,Zj,ajp)O(Zl,Zk,g_)N(qb,Zl)Y(ob,3,3,qb)O(Zm,ajx,ajw)O(Zn,Zm,aju)O(Zo,Zn,ajv)O(Zp,Zo,ha)N(qe,Zp)Y(ob,3,4,qe)O(Zq,ajA,ajB)O(Zr,Zq,ajy)O(Zs,Zr,ajz)O(Zt,Zs,hb)N(qf,Zt)Y(ob,3,5,qf)O(Zu,ajG,ajF)O(Zv,Zu,ajD)O(Zw,Zv,ajE)O(Zx,Zw,hd)N(qg,Zx)Y(ob,3,6,qg)O(Zy,ajJ,ajK)O(Zz,Zy,ajH)O(ZA,Zz,ajI)O(ZB,ZA,he)N(qh,ZB)Y(ob,3,7,qh)O(ZC,ajP,ajO)O(ZD,ZC,ajM)O(ZE,ZD,ajN)O(ZF,ZE,hf)N(qi,ZF)Y(ob,3,8,qi)O(ZG,ajS,ajT)O(ZH,ZG,ajQ)\
O(ZI,ZH,ajR)O(ZJ,ZI,hg)N(qj,ZJ)Y(ob,3,9,qj)O(XK,ajY,ajX)O(XL,XK,ajV)O(XM,XL,ajW)O(XN,XM,hh)N(pM,XN)Y(ob,3,10,pM)O(XO,aj1,aj2)O(XP,XO,ajZ)O(XQ,XP,aj0)O(XR,XQ,hj)N(pN,XR)Y(ob,3,11,pN)O(XS,aj6,aj5)O(XT,XS,aj3)O(XU,XT,aj4)O(XV,XU,hk)N(pO,XV)Y(ob,3,12,pO)O(XW,aj9,aj_)O(XX,XW,aj7)O(XY,XX,aj8)O(XZ,XY,hl)N(pP,XZ)Y(ob,3,13,pP)O(X0,ake,akd)O(X1,X0,akb)O(X2,X1,akc)O(X3,X2,hm)N(pQ,X3)Y(ob,3,14,pQ)O(X4,akh,aki)O(X5,X4,akf)O(X6,X5,akg)O(X7,X6,hn)N(pR,X7)Y(ob,3,15,pR)O(X8,akn,akm)O(X9,X8,akk)O(X_,X9,akl)O(Ya,X_,hp)N(pS,Ya)Y(ob,3,16,pS)O(Yb,akq,akr)O(Yc,Yb,ako)O(Yd,Yc,akp)O(Ye,Yd,hq)N(pT,Ye)Y(ob,3,17,pT)O(Yf,akw,akv)O(Yg,Yf,akt)O(Yi,Yg,aku)O(Yj,Yi,hr)N(pU,Yj)Y(ob,3,18,pU)O(Yk,akz,akA)O(Ym,Yk,akx)O(Yn,Ym,aky)O(Yo,Yn,hs)N(pV,Yo)Y(ob,3,19,pV)\
O(Yt,akF,akE)O(Yu,Yt,akC)O(Yv,Yu,akD)O(Yw,Yv,ht)N(pX,Yw)Y(ob,3,20,pX)O(Yx,akI,akJ)O(Yy,Yx,akG)O(Yz,Yy,akH)O(YA,Yz,hu)N(pY,YA)Y(ob,3,21,pY)O(YB,akN,akM)O(YC,YB,akK)O(YD,YC,akL)O(YE,YD,hv)N(pZ,YE)Y(ob,3,22,pZ)O(YF,akQ,akR)O(YG,YF,akO)O(YH,YG,akP)O(YI,YH,hw)N(p4,YI)Y(ob,3,23,p4)O(YJ,akX,akW)O(YK,YJ,akU)O(YL,YK,akV)O(YM,YL,hx)N(p5,YM)Y(ob,3,24,p5)O(YN,ak0,ak1)O(YO,YN,akY)O(YP,YO,akZ)O(YQ,YP,hy)N(p6,YQ)Y(ob,3,25,p6)O(YR,ak6,ak5)O(YS,YR,ak3)O(YT,YS,ak4)O(YU,YT,hA)N(p7,YU)Y(ob,3,26,p7)O(YV,ak9,ak_)O(YW,YV,ak7)O(YX,YW,ak8)O(YY,YX,hB)N(p9,YY)Y(ob,3,27,p9)O(YZ,ale,ald)O(Y0,YZ,alb)O(Y1,Y0,alc)O(Y2,Y1,hC)N(p_,Y2)Y(ob,3,28,p_)O(Y3,alh,ali)O(Y4,Y3,alf)O(Y5,Y4,alg)O(Y6,Y5,hD)N(qa,Y6)Y(ob,3,29,qa)O(Za,alo,aln)O(Zb,Za,alk)O(Zc,Zb,alm)O(Zd,Zc,hE)\
N(qc,Zd)Y(ob,3,30,qc)O(Ze,alr,als)O(Zf,Ze,alp)O(Zg,Zf,alq)O(Zh,Zg,hF)N(qd,Zh)Y(ob,3,31,qd)O(ZK,alw,alv)O(ZL,ZK,alt)O(ZM,ZL,alu)O(ZN,ZM,hI)N(qk,ZN)Y(ob,4,0,qk)O(aar,alz,alA)O(aas,aar,alx)O(aat,aas,aly)O(aau,aat,hT)N(ql,aau)Y(ob,4,1,ql)O(aa9,alF,alE)O(aa_,aa9,alC)O(aba,aa_,alD)O(abb,aba,g2)N(qw,abb)Y(ob,4,2,qw)O(abk,alI,alJ)O(abl,abk,alG)O(abm,abl,alH)O(abn,abm,hc)N(qH,abn)Y(ob,4,3,qH)O(abo,alO,alN)O(abp,abo,alL)O(abq,abp,alM)O(abr,abq,ho)N(qK,abr)Y(ob,4,4,qK)O(abs,alR,alS)O(abt,abs,alP)O(abu,abt,alQ)O(abv,abu,hz)N(qL,abv)Y(ob,4,5,qL)O(abw,alX,alW)O(abx,abw,alU)O(aby,abx,alV)O(abz,aby,hG)N(qM,abz)Y(ob,4,6,qM)O(abA,al0,al1)O(abB,abA,alY)O(abC,abB,alZ)O(abD,abC,hH)N(qN,abD)Y(ob,4,7,qN)O(abE,al6,al5)O(abF,abE,al3)O(abG,abF,al4)O(abH,abG,hJ)N(qO,abH)Y(ob,4,8,qO)O(abI,al9,al_)O(abJ,abI,al7)\
O(abK,abJ,al8)O(abL,abK,hK)N(qP,abL)Y(ob,4,9,qP)O(ZO,amd,amc)O(ZP,ZO,ama)O(ZQ,ZP,amb)O(ZR,ZQ,hL)N(qm,ZR)Y(ob,4,10,qm)O(ZS,amg,amh)O(ZT,ZS,ame)O(ZU,ZT,amf)O(ZV,ZU,hM)N(qn,ZV)Y(ob,4,11,qn)O(ZW,amn,amm)O(ZX,ZW,amk)O(ZY,ZX,aml)O(ZZ,ZY,hN)N(qo,ZZ)Y(ob,4,12,qo)O(Z0,amq,amr)O(Z1,Z0,amo)O(Z2,Z1,amp)O(Z3,Z2,hO)N(qp,Z3)Y(ob,4,13,qp)O(Z4,amw,amv)O(Z5,Z4,amt)O(Z6,Z5,amu)O(Z7,Z6,hP)N(qq,Z7)Y(ob,4,14,qq)O(Z8,amz,amA)O(Z9,Z8,amx)O(Z_,Z9,amy)O(aaa,Z_,hQ)N(qr,aaa)Y(ob,4,15,qr)O(aab,amF,amE)O(aac,aab,amC)O(aad,aac,amD)O(aae,aad,hR)N(qs,aae)Y(ob,4,16,qs)O(aaf,amI,amJ)O(aag,aaf,amG)O(aah,aag,amH)O(aai,aah,hS)N(qt,aai)Y(ob,4,17,qt)O(aaj,amO,amN)O(aak,aaj,amL)O(aal,aak,amM)O(aam,aal,hU)N(qu,aam)Y(ob,4,18,qu)O(aan,amR,amS)O(aao,aan,amP)O(aap,aao,amQ)O(aaq,aap,hV)N(qv,aaq)Y(ob,4,19,qv)\
O(aav,amW,amV)O(aaw,aav,amT)O(aax,aaw,amU)O(aay,aax,gU)N(qx,aay)Y(ob,4,20,qx)O(aaz,amZ,am0)O(aaA,aaz,amX)O(aaB,aaA,amY)O(aaC,aaB,gV)N(qy,aaC)Y(ob,4,21,qy)O(aaD,am5,am4)O(aaE,aaD,am2)O(aaF,aaE,am3)O(aaG,aaF,gW)N(qz,aaG)Y(ob,4,22,qz)O(aaH,am8,am9)O(aaI,aaH,am6)O(aaJ,aaI,am7)O(aaK,aaJ,gX)N(qA,aaK)Y(ob,4,23,qA)O(aaL,ane,anc)O(aaM,aaL,ana)O(aaN,aaM,anb)O(aaO,aaN,gY)N(qB,aaO)Y(ob,4,24,qB)O(aaP,anh,ani)O(aaQ,aaP,anf)O(aaR,aaQ,ang)O(aaS,aaR,gZ)N(qC,aaS)Y(ob,4,25,qC)O(aaT,ann,anm)O(aaU,aaT,ank)O(aaV,aaU,anl)O(aaW,aaV,g0)N(qD,aaW)Y(ob,4,26,qD)O(aaX,anq,anr)O(aaY,aaX,ano)O(aaZ,aaY,anp)O(aa0,aaZ,g1)N(qE,aa0)Y(ob,4,27,qE)O(aa1,anw,anv)O(aa2,aa1,ant)O(aa3,aa2,anu)O(aa4,aa3,g3)N(qF,aa4)Y(ob,4,28,qF)O(aa5,anz,anA)O(aa6,aa5,anx)O(aa7,aa6,any)O(aa8,aa7,g4)N(qG,aa8)Y(ob,4,29,qG)O(abc,anE,anD)O(abd,abc,anB)O(abe,abd,anC)O(abf,abe,g5)\
N(qI,abf)Y(ob,4,30,qI)O(abg,anH,anI)O(abh,abg,anF)O(abi,abh,anG)O(abj,abi,g6)N(qJ,abj)Y(ob,4,31,qJ)O(abM,anO,anN)O(abN,abM,anL)O(abO,abN,anM)O(abP,abO,g7)N(qQ,abP)Y(ob,5,0,qQ)O(act,anR,anS)O(acu,act,anP)O(acv,acu,anQ)O(acw,acv,g8)N(qR,acw)Y(ob,5,1,qR)O(ada,anX,anW)O(adb,ada,anU)O(adc,adb,anV)O(add,adc,g9)N(q2,add)Y(ob,5,2,q2)O(adm,an0,an1)O(adn,adm,anY)O(ado,adn,anZ)O(adp,ado,g_)N(re,adp)Y(ob,5,3,re)O(adq,an6,an5)O(adr,adq,an3)O(ads,adr,an4)O(adt,ads,ha)N(rh,adt)Y(ob,5,4,rh)O(adu,an9,an_)O(adv,adu,an7)O(adw,adv,an8)O(adx,adw,hb)N(ri,adx)Y(ob,5,5,ri)O(ady,aoe,aod)O(adz,ady,aob)O(adA,adz,aoc)O(adB,adA,hd)N(rj,adB)Y(ob,5,6,rj)O(adC,aoh,aoi)O(adD,adC,aof)O(adE,adD,aog)O(adF,adE,he)N(rk,adF)Y(ob,5,7,rk)O(adG,aom,aol)O(adH,adG,aoj)O(adI,adH,aok)O(adJ,adI,hf)N(rl,adJ)Y(ob,5,8,rl)O(adK,aop,aoq)O(adL,adK,aon)\
O(adM,adL,aoo)O(adN,adM,hg)N(rm,adN)Y(ob,5,9,rm)O(abQ,aov,aou)O(abR,abQ,aos)O(abS,abR,aot)O(abT,abS,hh)N(qS,abT)Y(ob,5,10,qS)O(abU,aoy,aoz)O(abV,abU,aow)O(abW,abV,aox)O(abX,abW,hj)N(qT,abX)Y(ob,5,11,qT)O(abY,aoE,aoD)O(abZ,abY,aoB)O(ab0,abZ,aoC)O(ab1,ab0,hk)N(qU,ab1)Y(ob,5,12,qU)O(ab2,aoH,aoI)O(ab3,ab2,aoF)O(ab4,ab3,aoG)O(ab5,ab4,hl)N(qV,ab5)Y(ob,5,13,qV)O(ab6,aoN,aoM)O(ab7,ab6,aoK)O(ab8,ab7,aoL)O(ab9,ab8,hm)N(qW,ab9)Y(ob,5,14,qW)O(ab_,aoQ,aoR)O(aca,ab_,aoO)O(acb,aca,aoP)O(acc,acb,hn)N(qX,acc)Y(ob,5,15,qX)O(acd,aoW,aoV)O(ace,acd,aoT)O(acf,ace,aoU)O(acg,acf,hp)N(qY,acg)Y(ob,5,16,qY)O(ach,aoZ,ao0)O(aci,ach,aoX)O(acj,aci,aoY)O(ack,acj,hq)N(qZ,ack)Y(ob,5,17,qZ)O(acl,ao4,ao3)O(acm,acl,ao1)O(acn,acm,ao2)O(aco,acn,hr)N(q0,aco)Y(ob,5,18,q0)O(acp,ao7,ao8)O(acq,acp,ao5)O(acr,acq,ao6)O(acs,acr,hs)N(q1,acs)Y(ob,5,19,q1)\
O(acx,apc,apb)O(acy,acx,ao_)O(acz,acy,apa)O(acA,acz,ht)N(q3,acA)Y(ob,5,20,q3)O(acB,apf,apg)O(acC,acB,apd)O(acD,acC,ape)O(acE,acD,hu)N(q4,acE)Y(ob,5,21,q4)O(acF,apl,apk)O(acG,acF,api)O(acH,acG,apj)O(acI,acH,hv)N(q5,acI)Y(ob,5,22,q5)O(acJ,apo,app)O(acK,acJ,apm)O(acL,acK,apn)O(acM,acL,hw)N(q6,acM)Y(ob,5,23,q6)O(acN,apu,apt)O(acO,acN,apr)O(acP,acO,aps)O(acQ,acP,hx)N(q7,acQ)Y(ob,5,24,q7)O(acR,apx,apy)O(acS,acR,apv)O(acT,acS,apw)O(acU,acT,hy)N(q8,acU)Y(ob,5,25,q8)O(acV,apD,apC)O(acW,acV,apA)O(acX,acW,apB)O(acY,acX,hA)N(q9,acY)Y(ob,5,26,q9)O(acZ,apG,apH)O(ac0,acZ,apE)O(ac1,ac0,apF)O(ac2,ac1,hB)N(q_,ac2)Y(ob,5,27,q_)O(ac3,apL,apK)O(ac4,ac3,apI)O(ac5,ac4,apJ)O(ac6,ac5,hC)N(ra,ac6)Y(ob,5,28,ra)O(ac7,apO,apP)O(ac8,ac7,apM)O(ac9,ac8,apN)O(ac_,ac9,hD)N(rd,ac_)Y(ob,5,29,rd)O(ade,apU,apT)O(adf,ade,apR)O(adg,adf,apS)O(adh,adg,hE)\
N(rf,adh)Y(ob,5,30,rf)O(adi,apX,apY)O(adj,adi,apV)O(adk,adj,apW)O(adl,adk,hF)N(rg,adl)Y(ob,5,31,rg)O(Or,n6,n7)O(Os,ok,ow)O(Oz,oz,oA)O(OA,oB,oC)O(OB,oD,oE)O(OC,n9,n_)O(OD,oc,od)O(OE,oe,of)O(OF,og,oh)O(OG,oi,oj)O(Ot,ol,om)O(Ou,on,oo)O(Ov,op,oq)O(Ow,os,ot)O(Ox,ou,ov)O(Oy,ox,oy)O(OH,Or,Os)O(OI,Oz,OA)O(OJ,OB,OC)O(OK,OD,OE)O(OL,OF,OG)O(OM,Ot,Ou)O(OO,Ov,Ow)O(OP,Ox,Oy)O(OQ,OH,OI)O(OR,OJ,OK)O(OS,OL,OM)O(OT,OO,OP)O(OU,OQ,OR)O(OV,OS,OT)O(OW,OU,OV)_M(oa,0,OW)O(OX,oF,oG)O(OY,oR,o3)O(O5,o6,o7)O(O6,o9,o_)O(O7,pa,pb)O(O8,oH,oI)O(O9,oJ,oK)O(O_,oL,oM)O(Pa,oN,oO)O(Pb,oP,oQ)O(OZ,oS,oT)O(O0,oU,oV)O(O1,oW,oX)O(O2,oY,oZ)O(O3,o0,o2)O(O4,o4,o5)O(Pc,OX,OY)O(Pd,O5,O6)O(Pe,O7,O8)O(Pf,O9,O_)O(Pg,Pa,Pb)O(Ph,OZ,O0)O(Pi,O1,O2)O(Pj,O3,O4)\
O(Pk,Pc,Pd)O(Pl,Pe,Pf)O(Pm,Pg,Ph)O(Pn,Pi,Pj)O(Po,Pk,Pl)O(Pp,Pm,Pn)O(Pq,Po,Pp)_M(oa,1,Pq)O(Pr,pc,pd)O(Ps,pp,pB)O(Pz,pE,pF)O(PA,pG,pH)O(PB,pI,pJ)O(PC,pe,pf)O(PD,pg,ph)O(PE,pj,pk)O(PF,pl,pm)O(PG,pn,po)O(Pt,pq,pr)O(Pu,ps,pt)O(Pv,pu,pv)O(Pw,px,py)O(Px,pz,pA)O(Py,pC,pD)O(PH,Pr,Ps)O(PI,Pz,PA)O(PJ,PB,PC)O(PK,PD,PE)O(PL,PF,PG)O(PM,Pt,Pu)O(PN,Pv,Pw)O(PO,Px,Py)O(PP,PH,PI)O(PQ,PJ,PK)O(PR,PL,PM)O(PS,PN,PO)O(PT,PP,PQ)O(PU,PR,PS)O(PV,PT,PU)_M(oa,2,PV)O(PW,pK,pL)O(PX,pW,qb)O(P4,qe,qf)O(P5,qg,qh)O(P6,qi,qj)O(P7,pM,pN)O(P8,pO,pP)O(P9,pQ,pR)O(P_,pS,pT)O(Qa,pU,pV)O(PY,pX,pY)O(PZ,pZ,p4)O(P0,p5,p6)O(P1,p7,p9)O(P2,p_,qa)O(P3,qc,qd)O(Qb,PW,PX)O(Qc,P4,P5)O(Qd,P6,P7)O(Qe,P8,P9)O(Qf,P_,Qa)O(Qg,PY,PZ)O(Qh,P0,P1)O(Qi,P2,P3)\
O(Qj,Qb,Qc)O(Qk,Qd,Qe)O(Ql,Qf,Qg)O(Qm,Qh,Qi)O(Qn,Qj,Qk)O(Qo,Ql,Qm)O(Qp,Qn,Qo)_M(oa,3,Qp)O(Qq,qk,ql)O(Qr,qw,qH)O(Qy,qK,qL)O(Qz,qM,qN)O(QA,qO,qP)O(QB,qm,qn)O(QC,qo,qp)O(QD,qq,qr)O(QE,qs,qt)O(QF,qu,qv)O(Qs,qx,qy)O(Qt,qz,qA)O(Qu,qB,qC)O(Qv,qD,qE)O(Qw,qF,qG)O(Qx,qI,qJ)O(QG,Qq,Qr)O(QH,Qy,Qz)O(QI,QA,QB)O(QJ,QC,QD)O(QK,QE,QF)O(QL,Qs,Qt)O(QM,Qu,Qv)O(QN,Qw,Qx)O(QO,QG,QH)O(QP,QI,QJ)O(QQ,QK,QL)O(QR,QM,QN)O(QS,QO,QP)O(QT,QQ,QR)O(QU,QS,QT)_M(oa,4,QU)O(QV,qQ,qR)O(QW,q2,re)O(Q3,rh,ri)O(Q4,rj,rk)O(Q5,rl,rm)O(Q6,qS,qT)O(Q7,qU,qV)O(Q8,qW,qX)O(Q9,qY,qZ)O(Q_,q0,q1)O(QX,q3,q4)O(QY,q5,q6)O(QZ,q7,q8)O(Q0,q9,q_)O(Q1,ra,rd)O(Q2,rf,rg)O(Ra,QV,QW)O(Rb,Q3,Q4)O(Rc,Q5,Q6)O(Rd,Q7,Q8)O(Re,Q9,Q_)O(Rf,QX,QY)O(Rg,QZ,Q0)O(Rh,Q1,Q2)\
O(Ri,Ra,Rb)O(Rj,Rc,Rd)O(Rk,Re,Rf)O(Rl,Rg,Rh)O(Rm,Ri,Rj)O(Rn,Rk,Rl)O(Ro,Rm,Rn)_M(oa,5,Ro)\
}while(0)
#endif
#define RU4_CASC2_Y17_EVAL(Y25, IS_QB, BM5, PAR, DO_FLP, CAP_S2_STMT, OK_CUR, OK_FLP) do { u32 _ry=(Y25); u1 _ry0=(u1)((_ry>>0u)&1u), _ry1=(u1)((_ry>>1u)&1u), _ry2=(u1)((_ry>>2u)&1u), _ry3=x1((u1)((_ry>>3u)&1u),(IS_QB)), _ry4=(u1)((_ry>>4u)&1u); u1 _ry5=(u1)((_ry>>5u)&1u), _ry6=(u1)((_ry>>6u)&1u), _ry7=(u1)((_ry>>7u)&1u), _ry8=(u1)((_ry>>8u)&1u), _ry9=(u1)((_ry>>9u)&1u); u1 _ry10=(u1)((_ry>>10u)&1u), _ry11=(u1)((_ry>>11u)&1u), _ry12=(u1)((_ry>>12u)&1u), _ry13=(u1)((_ry>>13u)&1u), _ry14=(u1)((_ry>>14u)&1u); u1 _ry15=(u1)((_ry>>15u)&1u), _ry16=(u1)((_ry>>16u)&1u), _ry17=(u1)((_ry>>17u)&1u), _ry18=(u1)((_ry>>18u)&1u), _ry19=(u1)((_ry>>19u)&1u); u1 _ry20=(u1)((_ry>>20u)&1u), _ry21=(u1)((_ry>>21u)&1u), _ry22=(u1)((_ry>>22u)&1u), _ry23=(u1)((_ry>>23u)&1u), _ry24=(u1)((_ry>>24u)&1u); u8 _rm=(BM5); u1 _rm0=(u1)((_rm>>0u)&1u), _rm1=(u1)((_rm>>1u)&1u), _rm2=(u1)((_rm>>2u)&1u), _rm3=(u1)((_rm>>3u)&1u), _rm4=(u1)((_rm>>4u)&1u); u1 _rp=(PAR); (void)_ry14; u1 _l0 = x1(_ry21, _rm2); u1 _l2 = x1(_ry23, _rm1); u1 _l5 = x1(_ry21, _rm3); u1 _l6 = x1(_rm2, _rm4); u1 _l10 = x1(_ry11, _ry12); u1 _l14 = x1(_ry17, _rm4); u1 _l15 = x1(_ry8, _rm2); u1 _l16 = x1(_ry0, _rm0); u1 _l18 = x1(_ry15, _rm1); u1 _l19 = x1(_rm0, _rm2); u1 _l21 = x1(_ry16, _rm0); u1 _l22 = x1(_ry5, _rp); u1 _l30 = x1(_ry18, _l14); u1 _l31 = x1(_ry6, _l22); u1 _a0 = a1(_ry0, _rm0); u1 _a1 = a1(_l0, _l5); u1 _a5 = a1(not1(_ry4), not1(_l6)); u1 _l1 = x1(_ry5, _a5); u1 _l4 = x1(_ry21, _a1); u1 _l12 = x1(_ry1, _a0); u1 _l23 = x1(_ry19, _l1); u1 _l24 = x1(_ry22, _l4); u1 _l32 = x1(_ry13, _l23); u1 _l33 = x1(_l23, _l24); u1 _l34 = x1(_l6, _l24); u1 _l36 = x1(_l12, _l31); u1 _l38 = x1(_l12, _l33); u1 _l42 = x1(_rm1, _l38); u1 _a2 = a1(not1(_l4), not1(_ry22)); u1 _l7 = x1(_ry23, _a2); u1 _a3 = a1(_l2, not1(_l7)); u1 _l9 = x1(_ry24, _a3); u1 _l25 = x1(_ry23, _l9); u1 _l35 = x1(_rm3, _l25); u1 _l40 = x1(_l0, _l35); u1 _l44 = x1(_rp, _l40); u1 _l45 = x1(_l16, _l40); u1 _l49 = x1(_l24, _l44); u1 _l50 = x1(_rm4, _l45); u1 _l51 = x1(_l30, _l45); u1 _l52 = x1(_l24, _l45); u1 _l56 = x1(_ry11, _l49); u1 _l57 = x1(_l18, _l52); u1 _a4 = a1(not1(_ry7), not1(_l44)); u1 _a7 = a1(not1(_l50), not1(_ry18)); u1 _l3 = x1(_ry8, _a4); u1 _l8 = x1(_ry19, _a7); u1 _l41 = x1(_a7, _l36); u1 _l46 = x1(_l7, _l41); u1 _l47 = x1(_a7, _l42); u1 _l54 = x1(_rm0, _l47); u1 _l55 = x1(_l15, _l47); u1 _l59 = x1(_ry15, _l54); u1 _l60 = x1(_l14, _l54); u1 _l61 = x1(_l49, _l55); u1 _l63 = x1(_a4, _l61); u1 _l64 = x1(_l5, _l61); u1 _l66 = x1(_l54, _l63); u1 _l67 = x1(_ry12, _l63); u1 _l68 = x1(_ry9, _l64); u1 _l69 = x1(_ry5, _l66); u1 _l70 = x1(_rm1, _l67); u1 _l72 = x1(_ry6, _l68); u1 _l73 = x1(_l19, _l70); u1 _l74 = x1(_ry0, _l72); u1 _l75 = x1(_rm4, _l74); u1 _l76 = x1(_a5, _l75); u1 _a6 = a1(_l69, not1(_l1)); u1 _a8 = a1(_l33, not1(_l8)); u1 _a9 = a1(_l55, not1(_l3)); u1 _a10 = a1(not1(_l57), _l59); u1 _l11 = x1(_ry15, _a10); u1 _l17 = x1(_ry20, _a8); u1 _l20 = x1(_a6, _a9); u1 _l27 = x1(_ry16, _l11); u1 _l28 = x1(_a6, _l11); u1 _l37 = x1(_l17, _l32); u1 _l53 = x1(_l28, _l46); u1 _l58 = x1(_l17, _l53); u1 _l71 = x1(_l37, _l67); u1 _l77 = x1(_l20, _l76); u1 _a11 = a1(_l77, _l56); u1 _l26 = x1(_a11, _l10); u1 _l39 = x1(_l26, _l34); u1 _l43 = x1(_l8, _l39); u1 _l48 = x1(_l21, _l43); u1 _l62 = x1(_l39, _l58); u1 _a12 = a1(not1(_l48), _l27); u1 _a13 = a1(not1(_l73), _l26); u1 _l13 = x1(_ry17, _a12); u1 _l29 = x1(_ry16, _l13); u1 _l65 = x1(_l13, _l62); u1 _a14 = a1(not1(_l60), _l29); u1 _c0 = not1(_l65); u1 _c1 = x1(_a13, not1(_l71)); u1 _c2 = x1(_a14, _l51); u1 _p_cur=a1(not1(o1(_c0,_c1)),not1(_c2)); u1 _c2_flp=x1(a1(_l60,not1(_l29)),not1(_l51)); u1 _p_flp=a1((DO_FLP),a1(not1(o1(not1(_c0),_c1)),not1(_c2_flp))); if (o1(_p_cur,_p_flp)) { CAP_S2_STMT; u1 _rs1_22 = x1(_ry22, _a1); u1 _rs2_0=x1(_ry1,_rm1); u1 _rs2_1=x1(_ry5,_ry19); u1 _rs2_2=x1(_rm2,_rm3); u1 _rs2_4=x1(_ry15,_rm0); u1 _rs2_7=x1(_ry8,_ry9); u1 _rs2_8=x1(_rm0,_rm2); u1 _rs2_9=x1(_ry2,_ry11); u1 _rs2_10=x1(_ry15,_ry19); u1 _rs2_11=x1(_rm4,_rs2_0); u1 _rs2_12=x1(_a0,_rs2_1); u1 _rs2_13=x1(_rp,_rs2_1); u1 _rs2_15=x1(_ry11,_rs2_2); u1 _rs2_16=x1(_rm1,_rs2_4); u1 _rs2_17=x1(_ry3,_rs2_4); u1 _rs2_19=x1(_ry10,_rs2_7); u1 _rs2_20=x1(_ry21,_a5); u1 _rs2_21=x1(_rs2_8,_a5); u1 _rs2_22=x1(_ry0,_rs2_11); u1 _rs2_23=x1(_rs2_10,_rs2_11); u1 _rs2_24=a1(_rs2_11,_l12); u1 _rs2_26=x1(_rs2_13,_rs2_15); u1 _rs2_28=x1(_l6,_rs2_16); u1 _rs2_29=x1(_l6,_rs2_17); u1 _rs2_30=x1(_rs2_15,_rs1_22); u1 _rs2_33=x1(_ry2,_rs2_24); u1 _rs2_34=x1(_rs2_20,_rs2_26); u1 _rs2_36=x1(_rs2_9,_rs2_28); u1 _rs2_37=x1(_rs2_12,_rs2_29); u1 _rs2_38=x1(_rs2_23,_rs2_30); u1 _rs2_40=x1(_ry1,_rs2_33); u1 _rs2_41=x1(_l1,_rs2_36); u1 _rs2_42=x1(_rs2_24,_rs2_37); u1 _rs2_43=x1(_rs2_33,_rs2_38); u1 _rs2_44=x1(_ry24,_a3); u1 _rs2_45=x1(_a2,_rs2_44); u1 _rs2_46=x1(_rp,_l25); u1 _rs2_48=x1(_rs2_21,_l25); u1 _rs2_50=x1(_rs2_22,_rs2_46); u1 _rs2_51=x1(_rs2_42,_rs2_46); u1 _rs2_52=x1(_rs2_12,_a7); u1 _rs2_53=x1(_rs2_34,_a7); u1 _rs2_55=x1(_rs2_50,_rs2_52); u1 _rs2_56=x1(_ry20,_a8); u1 _rs2_57=x1(_ry11,_rs2_55); u1 _rs2_58=x1(_ry6,_a6); u1 _rs2_59=x1(_rs2_51,_rs2_58); u1 _rs2_60=x1(_rs2_7,_a9); u1 _rs2_61=x1(_rs2_53,_a9); u1 _rs2_62=x1(_ry16,_a10); u1 _rs2_63=x1(_rs2_58,_rs2_60); u1 _rs2_64=x1(_rs2_41,_rs2_62); u1 _rs2_65=x1(_rs2_56,_rs2_62); u1 _rs2_66=x1(_ry10,_rs2_63); u1 _rs2_67=x1(_rs2_43,_rs2_65); u1 _rs2_68=x1(_rs2_59,_rs2_65); u1 _rs2_69=x1(_rs2_48,_rs2_66); u1 _rs2_70=x1(_rs2_57,_rs2_66); u1 _rs2_71=x1(_l3,_rs2_67); u1 _rs2_72=x1(_rs2_19,_rs2_67); u1 _rs2_73=x1(_ry12,_a11); u1 _rs2_74=x1(_rs2_64,_rs2_73); u1 _rs2_75=x1(_rs2_45,_rs2_73); u1 _rs2_76=a1(_rs2_40,not1(_rs2_74)); u1 _rs2_77=x1(_a4,_rs2_75); u1 _rs2_78=x1(_rs2_71,_rs2_75); u1 _rs2_79=x1(_rs2_68,_rs2_76); u1 _rs2_80=x1(_rs2_61,_rs2_77); u1 _rs2_81=x1(_rs2_72,_rs2_77); u1 _rs2_82=a1(_rs2_69,_rs2_78); u1 _rs2_83=a1(_rs2_60,not1(_rs2_80)); u1 _rs2_84=x1(_rs2_70,_rs2_82); u1 _rs2_85=x1(_rs2_81,_rs2_83); u1 _rs2_86=o1(not1(_rs2_79),_rs2_85); u1 _rs2_87=o1(_rs2_84,_rs2_86); u1 _s2p=not1(_rs2_87); (OK_CUR)=a1(_p_cur,_s2p); (OK_FLP)=a1(_p_flp,_s2p); } } while (0)
#endif
#ifndef U_RECON_K5_0X58C_UNIV_I1_H
#define U_RECON_K5_0X58C_UNIV_I1_H
ALWAYS_INLINE u32 u_recon_k5_0x58c_univ_i1(u32 y25,u8 bm5,u1 par){
(void)y25;(void)bm5;(void)par;u1 y0=(u1)((y25>>0u)&1u),y1=(u1)((y25>>1u)&1u),y2=(u1)((y25>>2u)&1u),y4=(u1)((y25>>4u)&1u),y5=(u1)((y25>>5u)&1u);
u1 y6=(u1)((y25>>6u)&1u),y7=(u1)((y25>>7u)&1u),y8=(u1)((y25>>8u)&1u),y9=(u1)((y25>>9u)&1u),y11=(u1)((y25>>11u)&1u);
u1 y12=(u1)((y25>>12u)&1u),y15=(u1)((y25>>15u)&1u),y16=(u1)((y25>>16u)&1u),y18=(u1)((y25>>18u)&1u),y19=(u1)((y25>>19u)&1u);
u1 y20=(u1)((y25>>20u)&1u),y21=(u1)((y25>>21u)&1u),y22=(u1)((y25>>22u)&1u),y23=(u1)((y25>>23u)&1u),y24=(u1)((y25>>24u)&1u);
u1 m0=(u1)((bm5>>0u)&1u),m1=(u1)((bm5>>1u)&1u),m2=(u1)((bm5>>2u)&1u),m3=(u1)((bm5>>3u)&1u),m4=(u1)((bm5>>4u)&1u);
u1 t0=x1(y21,m2);u1 t1=x1(y21,m3);u1 t2=x1(y23,m1);u1 t3=x1(m1,m4);u1 t4=x1(m2,m4);u1 t5=x1(m4,par);u1 t6=a1(y0,m0);u1 t7=x1(m3,par);u1 t8=x1(m0,m2);u1 t9=x1(y15,m1);
u1 t10=x1(y15,y16);u1 t11=x1(y5,par);u1 t12=x1(y11,y12);u1 t13=x1(y19,m4);u1 t14=a1(t0,t1);u1 t15=x1(m4,t1);u1 t16=x1(y1,t3);u1 t17=x1(y0,t3);
u1 t18=a1(not1(y4),not1(t4));u1 t19=x1(y19,t4);u1 t20=x1(y1,t6);u1 t21=x1(m3,t9);u1 t22=x1(y21,t14);u1 t23=x1(y22,t14);u1 t24=x1(t11,t17);u1 t25=x1(y5,t18);
u1 t26=x1(t8,t20);u1 t27=a1(t16,t20);u1 t28=a1(not1(y22),not1(t22));u1 t29=x1(y21,t23);u1 t30=x1(t21,t23);u1 t31=x1(t20,t24);u1 t32=x1(y19,t25);u1 t33=x1(t3,t25);
u1 t34=x1(t23,t26);u1 t35=x1(y2,t27);u1 t36=x1(y23,t28);u1 t37=x1(t7,t28);u1 t38=x1(t29,t32);u1 t39=x1(m1,t32);u1 t40=x1(t26,t32);u1 t41=x1(m2,t32);u1 t42=x1(y20,t35);
u1 t43=a1(t2,not1(t36));u1 t44=x1(t19,t36);u1 t45=x1(m4,t39);u1 t46=x1(m2,t39);u1 t47=x1(t6,t41);u1 t48=x1(y24,t43);u1 t49=x1(t35,t45);u1 t50=x1(y23,t48);
u1 t51=x1(t37,t48);u1 t52=x1(t36,t49);u1 t53=x1(t7,t50);u1 t54=x1(t8,t50);u1 t55=x1(t31,t50);u1 t56=x1(t34,t51);u1 t57=x1(t41,t51);u1 t58=x1(t0,t53);
u1 t59=x1(t23,t53);u1 t60=x1(y0,t54);u1 t61=x1(t18,t54);u1 t62=x1(t11,t54);u1 t63=a1(not1(y7),not1(t58));u1 t64=x1(m2,t59);u1 t65=x1(m0,t59);u1 t66=x1(t15,t60);
u1 t67=x1(t30,t60);u1 t68=x1(y8,t63);u1 t69=x1(t56,t63);u1 t70=x1(y11,t64);u1 t71=a1(not1(y18),not1(t66));u1 t72=x1(t65,t68);u1 t73=x1(y19,t71);u1 t74=x1(y21,t71);
u1 t75=x1(y5,t72);u1 t76=x1(t25,t72);u1 t77=a1(t38,not1(t73));u1 t78=x1(t55,t73);u1 t79=x1(t23,t74);u1 t80=x1(t68,t74);u1 t81=a1(not1(t25),t75);u1 t82=x1(t42,t77);
u1 t83=x1(t32,t79);u1 t84=x1(t20,t79);u1 t85=x1(y1,t79);u1 t86=x1(t13,t79);u1 t87=x1(t53,t80);u1 t88=x1(t57,t80);u1 t89=x1(y6,t81);u1 t90=x1(t39,t84);
u1 t91=x1(t44,t84);u1 t92=x1(t52,t85);u1 t93=x1(t82,t85);u1 t94=x1(t40,t87);u1 t95=x1(t46,t87);u1 t96=x1(m0,t90);u1 t97=x1(m2,t90);u1 t98=x1(t4,t90);
u1 t99=x1(t89,t93);u1 t100=x1(y15,t96);u1 t101=x1(m4,t96);u1 t102=x1(y8,t97);u1 t103=x1(y5,t99);u1 t104=x1(t62,t99);u1 t105=a1(not1(t67),t100);
u1 t106=a1(not1(t68),t102);u1 t107=x1(t10,t105);u1 t108=x1(y9,t106);u1 t109=x1(t82,t107);u1 t110=x1(t92,t107);u1 t111=x1(t33,t107);u1 t112=x1(y8,t108);
u1 t113=x1(t69,t108);u1 t114=x1(t89,t112);u1 t115=x1(t91,t112);u1 t116=x1(t47,t112);u1 t117=x1(t25,t112);u1 t118=x1(t107,t113);u1 t119=x1(t61,t114);
u1 t120=x1(t78,t114);u1 t121=x1(t109,t116);u1 t122=x1(t93,t117);u1 t123=x1(m4,t119);u1 t124=a1(t70,t120);u1 t125=x1(t12,t124);u1 t126=x1(t8,t125);u1 t127=x1(t88,t125);
u1 t128=x1(t122,t125);u1 t129=x1(t95,t125);u1 t130=x1(t104,t125);u1 t131=x1(t86,t126);u1 t132=x1(t111,t126);u1 t133=x1(t103,t126);
return pack32_u1(not1(t72),t115,not1(t130),t98,not1(t129),not1(t128),m0,t3,not1(t132),t5,t4,t76,not1(t121),t58,t97,t127,t119,t64,not1(t94),t118,t123,t96,not1(t131),not1(t101),t66,t83,not1(t110),m2,t29,m1,not1(t133),m4);
}
#endif
ALWAYS_INLINE u1 step18_ok(u32 w18){
u32 e18=add32(V86_S18_E18_BASE,w18),a18=add32(V86_S18_A18_BASE,w18);
if(o1((u1)(a32(e18,V86_S18_E_MASK)!=V86_S18_E_VAL),(u1)(a32(a18,V86_S18_A_MASK)!=V86_S18_A_VAL))){return 0u;}
u32 dch19=sub32(ch32_c(e18,V86_S18_E17P,V86_S18_E16P),ch32_c(e18,V86_S18_E17,V86_S18_E16));u32 dt1_19=add32(V86_S18_DE15,dch19);
if(add32(V86_S18_DA15,dt1_19)!=V86_S18_DE19_TGT){return 0u;}
u32 a18p=add32(a18,V86_S18_DA18);
u32 dt2_19=add32(sub32(S0_c(a18p),S0_c(a18)),
sub32(maj32_c(a18p,V86_S18_A17,V86_S18_A16P),maj32_c(a18,V86_S18_A17,V86_S18_A16)));
if(add32(dt1_19,dt2_19)!=V86_S18_DA19_TGT){return 0u;}
return 1u;
}
LOCAL_NOINLINE u1 test_verified_good_pair(u32 a0,u32 a1,u32 a2,u32 a3,u8 cv_tag){
if(CNT_G1>=V86_CAP_G1){STAT_INC(cap_aborts);return 1u;}
CNT_G1=add32(CNT_G1,1u);STAT_INC(g1_hits);
cv_slot_t cvs;READ_CV_SLOT_LOCAL(cv_tag,cvs);cv_b0_t cvb;READ_CV_B0_LOCAL(cv_tag,cvb);
u32 w15_orig=add32(W15_BASE,add32(BATCH_BASE_CVI,(u32)cv_tag));
u256_t b0_hi_orig=u256_mk4(B0_PREF15.b0_hi_base.w0,B0_PREF15.b0_hi_base.w1,
B0_PREF15.b0_hi_base.w2,pk2(B0_PREF15.w14,w15_orig));
u32 cv0=cvs.cv0,cv1=cvs.cv1,cv2=cvs.cv2,cv3=cvb.cv3;
u32 cv4=cvs.cv4,cv5=cvs.cv5,cv6=cvb.cv6,cv7=cvb.cv7;
u32 e0=sub32(sub32(add32(a0,cv3),S0_c(cv0)),maj32_c(cv0,cv1,cv2));
u32 e1=sub32(sub32(add32(a1,cv2),S0_c(a0)),maj32_c(a0,cv0,cv1));
u32 e2=sub32(sub32(add32(a2,cv1),S0_c(a1)),maj32_c(a1,a0,cv0));
u32 e3=sub32(sub32(add32(a3,cv0),S0_c(a2)),maj32_c(a2,a1,a0));
u32 e4=sub32(sub32(add32(V86_CORE_A4,a0),S0_c(a3)),maj32_c(a3,a2,a1));
u32 e5=sub32(sub32(add32(V86_CORE_A5,a1),S0_c(V86_CORE_A4)),maj32_c(V86_CORE_A4,a3,a2));
u32 e6=sub32(sub32(add32(V86_CORE_A6,a2),S0_c(V86_CORE_A5)),maj32_c(V86_CORE_A5,V86_CORE_A4,a3));
u32 e7=sub32(sub32(add32(V86_CORE_A7,a3),S0_c(V86_CORE_A6)),maj32_c(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));
u32 m0=sub32(sub32(sub32(sub32(sub32(e0,cv3),cv7),S1_c(cv4)),ch32_c(cv4,cv5,cv6)),0x428a2f98u);
u32 m1=sub32(sub32(sub32(sub32(sub32(e1,cv2),cv6),S1_c(e0)),ch32_c(e0,cv4,cv5)),0x71374491u);
u32 m2=sub32(sub32(sub32(sub32(sub32(e2,cv1),cv5),S1_c(e1)),ch32_c(e1,e0,cv4)),0xb5c0fbcfu);
u32 m3=sub32(sub32(sub32(sub32(sub32(e3,cv0),cv4),S1_c(e2)),ch32_c(e2,e1,e0)),0xe9b5dba5u);
u32 m4=sub32(sub32(sub32(sub32(sub32(e4,a0),e0),S1_c(e3)),ch32_c(e3,e2,e1)),0x3956c25bu);
u32 m5=sub32(sub32(sub32(sub32(sub32(e5,a1),e1),S1_c(e4)),ch32_c(e4,e3,e2)),0x59f111f1u);
u32 m6=sub32(sub32(sub32(sub32(sub32(e6,a2),e2),S1_c(e5)),ch32_c(e5,e4,e3)),0x923f82a4u);
u32 m7=sub32(sub32(sub32(sub32(sub32(e7,a3),e3),S1_c(e6)),ch32_c(e6,e5,e4)),0xab1c5ed5u);
u32 m8=sub32(sub32(sub32(sub32(sub32(V86_CORE_E8,V86_CORE_A4),e4),S1_c(e7)),ch32_c(e7,e6,e5)),0xd807aa98u);
u32 m9=sub32(sub32(sub32(sub32(sub32(V86_CORE_E9,V86_CORE_A5),e5),S1_c(V86_CORE_E8)),ch32_c(V86_CORE_E8,e7,e6)),0x12835b01u);
u32 m10=sub32(sub32(sub32(sub32(sub32(V86_CORE_E10,V86_CORE_A6),e6),S1_c(V86_CORE_E9)),ch32_c(V86_CORE_E9,V86_CORE_E8,e7)),0x243185beu);
u32 m11=sub32(sub32(sub32(sub32(sub32(V86_CORE_E11,V86_CORE_A7),e7),S1_c(V86_CORE_E10)),ch32_c(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);
u256_t cvw=u256_mk4(pk2(cv0,cv1),pk2(cv2,cv3),pk2(cv4,cv5),pk2(cv6,cv7));
u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));
u256_t mx8=u256_mk4(pk2(m8,m9),pk2(m10,m11),pk2(V86_CORE_W12,V86_CORE_W13),pk2(V86_CORE_W14,V86_CORE_W15));
u256_t my8=u256_mk4(pk2(add32(m8,V86_DM8),add32(m9,V86_DM9)),
pk2(add32(m10,V86_DM10),add32(m11,V86_DM11)),
pk2(add32(V86_CORE_W12,V86_DM12),V86_CORE_W13),
pk2(V86_CORE_W14,V86_CORE_W15));
u256_t dx=compress39_reg(cvw,m07,mx8);u256_t dy=compress39_reg(cvw,m07,my8);
mark_cv_done(cv_tag);S2C_CUR_DONE=1u;
if(!u256_nz(u256_xor(dx,dy))){
OUTBUF_0=B0_PREF15.b0_lo;OUTBUF_1=b0_hi_orig;OUTBUF_2=m07;OUTBUF_3=mx8;
OUTBUF_4=B0_PREF15.b0_lo;OUTBUF_5=b0_hi_orig;OUTBUF_6=m07;OUTBUF_7=my8;
STOP_IS_FOUND=1u;
return 1u;
}
return 0u;
}
ALWAYS_INLINE u8 stage3_test_w11_post(u32 w11,u32 a3,u32 e7,u32 e6,u32 y,u32 a2,u32 fib,u32 a0s,u32 a1,u8 cv_tag){
if(CNT_F10_HIT>=V86_CAP_F10_HIT){STAT_INC(cap_aborts);return 1u;}
CNT_F10_HIT=add32(CNT_F10_HIT,1u);STAT_INC(f10_hits);
u32 e4=sub32(sub32(add32(a0s,V86_CORE_A4),S0_c(a3)),maj32_c(a3,a2,a1));
u32 e5=sub32(sub32(add32(a1,V86_CORE_A5),S0_c(V86_CORE_A4)),maj32_c(V86_CORE_A4,a3,a2));
u32 w8=sub32(sub32(sub32(sub32(sub32(V86_CORE_E8,V86_CORE_A4),e4),S1_c(e7)),ch32_c(e7,e6,e5)),0xd807aa98u);
if(!f8_ok(w8)){return 0u;}
if(CNT_S18_CHK>=V86_CAP_S18_CHK){STAT_INC(cap_aborts);return 1u;}
CNT_S18_CHK=add32(CNT_S18_CHK,1u);STAT_INC(s17_hits);
cv_slot_t cvs;READ_CV_SLOT_LOCAL(cv_tag,cvs);
u32 e0s=add32(a0s,cvs.ce0);u32 e1=sub32(sub32(add32(cvs.cv2,a1),S0_c(a0s)),maj32_c(a0s,cvs.cv0,cvs.cv1));
u32 e2=sub32(sub32(add32(a2,cvs.cv1),S0_c(a1)),maj32_c(a1,a0s,cvs.cv0));
u32 c3=sub32(sub32(sub32(sub32(sub32(sub32(0u,S0_c(a2)),maj32_c(a2,a1,a0s)),cvs.cv4),S1_c(e2)),ch32_c(e2,e1,e0s)),0xe9b5dba5u);
u32 w18=sub32(add32(add32(C18_BASE,y),s0_c(add32(a3,c3))),a3);
(void)w11;(void)fib;
if(!step18_ok(w18)){return 0u;}
STAT_INC(s18_ok_hits);
if(test_verified_good_pair(a0s,a1,a2,a3,cv_tag)){return 1u;}
return 2u;
}
#define S3_BIT8_BL(W_B, CA_S, E7B_S, A5_S, A4_S, CE6_S, E9_S, E8_S, KPR_S, A2_S, FIB_S, BA, CE7, BC6, CKP, CE6, CFB, BAD) do { u1 _ca=(u1)((CA_S) & 1u),_e7b=(u1)((E7B_S) & 1u),_a5=(u1)((A5_S) & 1u),_a4=(u1)((A4_S) & 1u); u1 _c6s = (u1)((CE6_S) & 1u), _e9 = (u1)((E9_S) & 1u), _e8 = (u1)((E8_S) & 1u), _kpr = (u1)((KPR_S) & 1u); u1 _a2=(u1)((A2_S) & 1u),_fib=(u1)((FIB_S) & 1u); u8 _mca=b8(_ca),_nmca=n8(_mca),_me7b=b8(_e7b),_mc6=b8(_c6s),_nmc6=n8(_mc6); u8 _mkp=b8(_kpr),_ma2=b8(_a2),_mfib=b8(_fib); u8 _ma5a4 = b8(a1(_a5, _a4)), _ma5xa4 = b8(x1(_a5, _a4)), _me9e8 = b8(a1(_e9, _e8)), _mne9 = b8(not1(_e9)); u8 _ma4a2=b8(a1(_a4,_a2)),_ma4xa2=b8(x1(_a4,_a2)),_me8=b8(_e8); u8 _wb=(W_B); u8 _t1=x8(_wb,_mca),_a3=x8(_t1,(BA)); (BA)=x8(_nmca,a8(n8(_t1),x8((BA),_nmca))); u8 _t2=x8(_a3,_me7b),_e7=x8(_t2,(CE7)); (CE7)=x8(_me7b,a8(_t2,x8((CE7),_me7b))); u8 _m54=o8(_ma5a4,a8(_ma5xa4,_a3)); u8 _t3=x8(_m54,_mc6),_c6=x8(_t3,(BC6)); (BC6)=x8(_nmc6,a8(n8(_t3),x8((BC6),_nmc6))); u8 _ch98=o8(_me9e8,a8(_mne9,_e7)); u8 _pkp=x8(_c6,_ch98),_kps=x8(_pkp,(CKP)); (CKP)=o8(a8(_c6,_ch98),a8((CKP),_pkp)); (BAD)=o8((BAD),x8(_kps,_mkp)); u8 _t4=x8(_c6,_ma2),_e6=x8(_t4,(CE6)); (CE6)=x8(_ma2,a8(_t4,x8((CE6),_ma2))); u8 _m43=o8(_ma4a2,a8(_ma4xa2,_a3)); u8 _ch87=x8(_e6,a8(_me8,x8(_e7,_e6))); u8 _t5=x8(_ch87,(CFB)),_fbs=x8(_t5,_m43); (CFB)=x8(_ch87,a8(_t5,x8(_ch87,n8(_m43)))); (BAD)=o8((BAD),x8(_fbs,_mfib)); } while (0)
#define S3_ADV_SR(CA, E7B, A5, A4, CE6, E9, E8, KPR, A2, FIB) do { (CA) >>=1u; (E7B) >>=1u; (A5) >>=1u; (A4) >>=1u; (CE6) >>=1u; (E9) >>=1u; (E8) >>=1u; (KPR) >>=1u; (A2) >>=1u; (FIB) >>=1u; } while (0)
typedef struct{u32 err,a3,e7,e6;}s3_eval_t;
ALWAYS_INLINE s3_eval_t s3_eval_w11(u32 w11,u32 kpr,u32 a2,u32 fib){
u32 a3=sub32(CA3_BASE,w11),e7=add32(a3,E7_BASE);u32 c6=sub32(C_E6_BASE,maj32_c(V86_CORE_A5,V86_CORE_A4,a3)),e6=add32(a2,c6);
u32 err=o32(x32(add32(c6,ch32_c(V86_CORE_E9,V86_CORE_E8,e7)),kpr),
x32(sub32(maj32_c(V86_CORE_A4,a3,a2),ch32_c(V86_CORE_E8,e7,e6)),fib));
return(s3_eval_t){err,a3,e7,e6};
}
LOCAL_NOINLINE u1 stage3_check_y(void){
STAT_INC(s3_kp_calls);
u32 y=S3_y,kp=S3_kp,cw2=S2C_cw2,fib=S2C_fib,a0s=S2C_a0s,a1v=S2C_a1;
u8 cv_tag=S2C_cv_tag,sid=S3_stream_id;
u32 a2=sub32(y,cw2),kpr=sub32(C_KP_BASE,kp);
u32 ca_sr=CA3_BASE,e7b_sr=E7_BASE,a5_sr=V86_CORE_A5,a4_sr=V86_CORE_A4,ce6_sr=C_E6_BASE;
u32 e9_sr=V86_CORE_E9,e8_sr=V86_CORE_E8,kpr_sr=kpr,a2_sr=a2,fib_sr=fib;
u8 br_a3=0u,cy_e7=0u,br_c6=0u,cy_kp=0u,cy_e6=0u,cy_fb=0u,bad=0u;
S3_BIT8_BL(0xaau,ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr,br_a3,cy_e7,br_c6,cy_kp,cy_e6,cy_fb,bad);
S3_ADV_SR(ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr);
S3_BIT8_BL(0xccu,ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr,br_a3,cy_e7,br_c6,cy_kp,cy_e6,cy_fb,bad);
S3_ADV_SR(ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr);
S3_BIT8_BL(0xf0u,ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr,br_a3,cy_e7,br_c6,cy_kp,cy_e6,cy_fb,bad);
S3_ADV_SR(ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr);
S3_BIT8_BL(0x00u,ca_sr,e7b_sr,a5_sr,a4_sr,ce6_sr,e9_sr,e8_sr,kpr_sr,a2_sr,fib_sr,br_a3,cy_e7,br_c6,cy_kp,cy_e6,cy_fb,bad);
u8 surv4=n8(bad);
if(!nz8_u1(surv4)){return 0u;}
u1 is_26f=(u1)((sid>>2u)&1u);
u1 is_1e=(u1)((sid>>1u)&1u);
u1 is_odd=(u1)(sid&1u);
u32 lo_a=select32(is_26f,0x4180u,0x4190u);
u32 bit_sh=select32(is_1e,0x00020000u,0x00010000u);
u32 hi_base=select32(is_odd,0x15e40000u,0x15c40000u);
u8 lm_mask=select8(is_1e,0x01u,0x03u);
while(nz8_u1(surv4)){
DEC_CAP_LFSR5(S3LANE,return 1u);STAT_INC(s3_lane_trips);
u8 ln02=ctz8_u1(surv4);surv4=a8(surv4,sub8(surv4,1u));
u8 lm_rem=lm_mask;u1 f_15=0u;
while((u1)(lm_rem&1u)){
u32 w_lo=o32(o32(lo_a,select32(f_15,0x8000u,0u)),(u32)ln02);
DEC_CAP_LFSR5(S3MASK,return 1u);STAT_INC(s3_mask_evals);
if(!nz32_u1(a32(s3_eval_w11(w_lo,kpr,a2,fib).err,0xffffu))){
u8 r_bs=3u;u1 f_bs=0u;
while((u1)(r_bs&1u)){
u32 w_bs=o32(o32(w_lo,hi_base),select32(f_bs,bit_sh,0u));
DEC_CAP_LFSR5(S3MASK,return 1u);STAT_INC(s3_mask_evals);
if(!nz32_u1(a32(s3_eval_w11(w_bs,kpr,a2,fib).err,0x7ffffu))){
u8 r_19=3u;u1 f_19=0u;
while((u1)(r_19&1u)){
u32 w_19=o32(w_bs,select32(f_19,0x00080000u,0u));
DEC_CAP_LFSR5(S3MASK,return 1u);STAT_INC(s3_mask_evals);
if(!nz32_u1(a32(s3_eval_w11(w_19,kpr,a2,fib).err,0x3fffffu))){
u8 r_k=0x0fu;u32 w_k=w_19;
while((u1)(r_k&1u)){
DEC_CAP_LFSR5(S3MASK,return 1u);STAT_INC(s3_mask_evals);
if(!nz32_u1(a32(s3_eval_w11(w_k,kpr,a2,fib).err,0x7fffffffu))){
u8 r_31=3u;u1 f_31=0u;
while((u1)(r_31&1u)){
u32 w11=o32(w_k,select32(f_31,0x80000000u,0u));
DEC_CAP_LFSR5(S3MASK,return 1u);STAT_INC(s3_mask_evals);
s3_eval_t ev=s3_eval_w11(w11,kpr,a2,fib);
if(!nz32_u1(ev.err)){
if(not1(x1((u1)((ev.e6>>31u)&1u),(u1)((ev.e7>>31u)&1u)))){
u8 rc=stage3_test_w11_post(w11,ev.a3,ev.e7,ev.e6,y,a2,fib,a0s,a1v,cv_tag);
if(rc!=0u){return(u1)(rc&1u);}
}
}
f_31=not1(f_31);r_31>>=1u;
}
}
w_k=add32(w_k,0x00400000u);r_k>>=1u;
}
}
f_19=not1(f_19);r_19>>=1u;
}
}
f_bs=not1(f_bs);r_bs>>=1u;
}
}
f_15=not1(f_15);lm_rem>>=1u;
}
}
return 0u;
}
ALWAYS_INLINE u32 scalar_reconstruct_y_v86(u16 a2_lo,u32 R_full,u1 u14,u32 C_w2){
u16 u_lo=a16(add16(a2_lo,(u16)(C_w2&0x7ffu)),0x7ffu);u32 R=a32(R_full,0x3fffffu);u16 zf=add16(u_lo,(u16)(R&0x7ffu));u16 z_lo=a16(zf,0x7ffu);u1 c11=(u1)((zf>>11u)&1u);
u1 u0=(u1)(u_lo&1u),u1b=(u1)((u_lo>>1u)&1u),u2=(u1)((u_lo>>2u)&1u),u3=(u1)((u_lo>>3u)&1u);
u1 u4=(u1)((u_lo>>4u)&1u),u5=(u1)((u_lo>>5u)&1u),u6=(u1)((u_lo>>6u)&1u),u7=(u1)((u_lo>>7u)&1u);
u1 u8v=(u1)((u_lo>>8u)&1u),u9=(u1)((u_lo>>9u)&1u),u10=(u1)((u_lo>>10u)&1u);
u1 z0=(u1)(z_lo&1u),z1=(u1)((z_lo>>1u)&1u),z2=(u1)((z_lo>>2u)&1u),z3=(u1)((z_lo>>3u)&1u);
u1 z4=(u1)((z_lo>>4u)&1u),z5=(u1)((z_lo>>5u)&1u),z6=(u1)((z_lo>>6u)&1u),z7=(u1)((z_lo>>7u)&1u);
u1 z8=(u1)((z_lo>>8u)&1u),z9=(u1)((z_lo>>9u)&1u),z10=(u1)((z_lo>>10u)&1u);u1 u18=x1(x1(u3,u7),z0),u19=x1(x1(u4,u8v),z1),u20=x1(x1(u5,u9),z2),u21=x1(x1(u10,u6),z3);
u1 u25=x1(x1(u10,z7),u14);u1 r18=(u1)((R>>18u)&1u),r19=(u1)((R>>19u)&1u),r20=(u1)((R>>20u)&1u),r21=(u1)((R>>21u)&1u);
u1 c18=x1(x1(x1(u18,u21),x1(u4,u25)),r18);u1 p18=x1(r18,u18),c19=o1(a1(r18,u18),a1(p18,c18));u1 p19=x1(r19,u19),z19=x1(p19,c19),c20=o1(a1(r19,u19),a1(p19,c19));
u1 p20=x1(r20,u20),z20=x1(p20,c20),c21=o1(a1(r20,u20),a1(p20,c20));u1 p21=x1(r21,u21),z21=x1(p21,c21);u1 u15=x1(x1(x1(u7,z4),x1(u5,z8)),z19);
u1 u16v=x1(x1(x1(u8v,z5),x1(u6,z9)),z20);u1 u17=x1(x1(x1(u9,z6),x1(u7,z10)),z21);
u1 r14=(u1)((R>>14u)&1u),r15=(u1)((R>>15u)&1u),r16=(u1)((R>>16u)&1u),r17=(u1)((R>>17u)&1u);
u1 c14=x1(x1(x1(u0,u21),u17),x1(r14,u14));u1 p14=x1(r14,u14),c15=o1(a1(r14,u14),a1(p14,c14));u1 p15=x1(r15,u15),z15=x1(p15,c15),c16=o1(a1(r15,u15),a1(p15,c15));
u1 p16=x1(r16,u16v),z16=x1(p16,c16),c17=o1(a1(r16,u16v),a1(p16,c16));u1 z17=x1(x1(r17,u17),c17);u1 u22=x1(x1(u1b,u18),z15),u23=x1(x1(u2,u19),z16),u24=x1(x1(u3,u20),z17);
u1 u11=x1(x1(u22,u7),z4),u12=x1(x1(u23,u8v),z5),u13=x1(x1(u24,u9),z6);u1 r11=(u1)((R>>11u)&1u),r12=(u1)((R>>12u)&1u),r13=(u1)((R>>13u)&1u);
u1 p11=x1(r11,u11),z11=x1(p11,c11),c12=o1(a1(r11,u11),a1(p11,c11));u1 p12=x1(r12,u12),z12=x1(p12,c12),c13=o1(a1(r12,u12),a1(p12,c12));u1 z13=x1(x1(r13,u13),c13);
u1 u26=x1(x1(u22,u5),z19),u27=x1(x1(u23,u6),z20),u28=x1(x1(u24,u7),z21);u1 u29=x1(x1(u18,u14),z11),u30=x1(x1(u15,u19),z12),u31=x1(x1(u16v,u20),z13);
return pack32_u1(u0,u1b,u2,u3,u4,u5,u6,u7,u8v,u9,u10,u11,u12,u13,u14,u15,
u16v,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31);
}
ALWAYS_INLINE u24_t select24(u1 s,u24_t a,u24_t b){return(u24_t){select16(s,a.lo,b.lo),select8(s,a.hi,b.hi)};}
ALWAYS_INLINE u48_t select48(u1 s,u48_t a,u48_t b){return(u48_t){select32(s,a.lo,b.lo),select16(s,a.hi,b.hi)};}
ALWAYS_INLINE u1 u48_nz(u48_t v){return nz32_u1(o32(v.lo,(u32)v.hi));}
ALWAYS_INLINE u48_t u48_join24(u24_t a,u24_t b){
u32 lo=(u32)a.lo|((u32)a.hi<<16u)|(((u32)b.lo&0xffu)<<24u);
u16 hi=(u16)((b.lo>>8u)|((u16)b.hi<<8u));
return(u48_t){lo,hi};
}
ALWAYS_INLINE u48_t u48_dup24(u24_t a){return u48_join24(a,a);}
typedef struct{
u24_t u0,u1,u2,u3,u4,cy5;
u24_t z0,z1,z2,z3,z4,cz5;
}h930_lo5_t;
typedef struct{
u48_t u0,u1,u2,u3,u4,u5,u6,u7,u8;
u48_t z0,z1,z2,z3,z4,z5,z6,z7,z8;
u48_t u9_0,z9_0,cy10_0,cy10_1,cz10_0,cz10_1;
u48_t u18,u19,u20_0;
u48_t u15_base,u16_base_0;
u48_t c18_pre,u22_pre,u23_pre,u11_pre,u12_pre,u13_pre_0;
u48_t t_s22,t_s23,t_s24,t_s25;
}h930_uz_t;
ALWAYS_INLINE h930_lo5_t h930_s2_prep_lo5(u32 cw2,u32 R_lo5){
const u24_t A0={0xaaaau,0xaau};
const u24_t A1={0x0000u,0xffu};
const u24_t A2={0x00ffu,0xffu};
const u24_t A3={0xff00u,0xffu};
const u24_t A4={0xccccu,0xccu};
u24_t c0=u24_b((u1)(cw2&1u));
u24_t u0=u24_x(A0,c0),cy=u24_a(A0,c0);
u24_t ci,p,u1v,u2,u3,u4;
#define AU24(DST, AV, I) do { ci=u24_b((u1)((cw2>>(I))&1u)); p=u24_x((AV),ci); (DST)=u24_x(p,cy); cy=u24_x(ci,u24_a(p,u24_x(ci,cy))); } while(0)
AU24(u1v,A1,1u);AU24(u2,A2,2u);AU24(u3,A3,3u);AU24(u4,A4,4u);
#undef AU24
u24_t r0=u24_b((u1)(R_lo5&1u));
u24_t z0=u24_x(u0,r0),cz=u24_a(u0,r0);
u24_t z1,z2,z3,z4;
#define AZ24(DST, UV, I) do { ci=u24_b((u1)((R_lo5>>(I))&1u)); p=u24_x((UV),ci); (DST)=u24_x(p,cz); cz=u24_x(ci,u24_a(p,u24_x(ci,cz))); } while(0)
AZ24(z1,u1v,1u);AZ24(z2,u2,2u);AZ24(z3,u3,3u);AZ24(z4,u4,4u);
#undef AZ24
return(h930_lo5_t){u0,u1v,u2,u3,u4,cy,z0,z1,z2,z3,z4,cz};
}
ALWAYS_INLINE h930_uz_t h930_s2_prep_hi6(h930_lo5_t lo,u32 cw2,u32 R_lo11,u1 is_26f){
h930_uz_t uz;
const u24_t AF={0xf0f0u,0xf0u};
const u24_t ON={0xffffu,0xffu};
u24_t A5=select24(is_26f,ON,AF);
u24_t A6=select24(is_26f,AF,ON);
u24_t cy=lo.cy5,ci,p,u5,u6,u7;
#define AU24(DST, AV, I) do { ci=u24_b((u1)((cw2>>(I))&1u)); p=u24_x((AV),ci); (DST)=u24_x(p,cy); cy=u24_x(ci,u24_a(p,u24_x(ci,cy))); } while(0)
AU24(u5,A5,5u);AU24(u6,A6,6u);
#undef AU24
u24_t c7=u24_b((u1)((cw2>>7u)&1u));
u7=u24_x(cy,c7);cy=u24_a(cy,c7);
u24_t c8=u24_b((u1)((cw2>>8u)&1u));
u24_t u8_lo=u24_x(cy,c8),cy9_lo=u24_a(cy,c8);
u24_t u8_hi=u24_n(u8_lo),cy9_hi=u24_o(cy,c8);
u24_t cz=lo.cz5,z5,z6,z7;
#define AZ24(DST, UV, I) do { ci=u24_b((u1)((R_lo11>>(I))&1u)); p=u24_x((UV),ci); (DST)=u24_x(p,cz); cz=u24_x(ci,u24_a(p,u24_x(ci,cz))); } while(0)
AZ24(z5,u5,5u);AZ24(z6,u6,6u);AZ24(z7,u7,7u);
#undef AZ24
uz.u0=u48_dup24(lo.u0);uz.u1=u48_dup24(lo.u1);uz.u2=u48_dup24(lo.u2);uz.u3=u48_dup24(lo.u3);
uz.u4=u48_dup24(lo.u4);uz.u5=u48_dup24(u5);uz.u6=u48_dup24(u6);uz.u7=u48_dup24(u7);
uz.z0=u48_dup24(lo.z0);uz.z1=u48_dup24(lo.z1);uz.z2=u48_dup24(lo.z2);uz.z3=u48_dup24(lo.z3);
uz.z4=u48_dup24(lo.z4);uz.z5=u48_dup24(z5);uz.z6=u48_dup24(z6);uz.z7=u48_dup24(z7);
uz.u8=u48_join24(u8_lo,u8_hi);
u48_t cy9=u48_join24(cy9_lo,cy9_hi);
u48_t cz8=u48_dup24(cz);
u48_t r8=u48_b((u1)((R_lo11>>8u)&1u));
u48_t p8=u48_x(uz.u8,r8);
uz.z8=u48_x(p8,cz8);
u48_t cz9=u48_x(r8,u48_a(p8,u48_x(r8,cz8)));
u48_t c9=u48_b((u1)((cw2>>9u)&1u));
uz.u9_0=u48_x(cy9,c9);uz.cy10_0=u48_a(cy9,c9);uz.cy10_1=u48_o(cy9,c9);
u48_t r9=u48_b((u1)((R_lo11>>9u)&1u));
u48_t p9_0=u48_x(uz.u9_0,r9);
uz.z9_0=u48_x(p9_0,cz9);
u48_t r9_x_cz9=u48_x(r9,cz9);
uz.cz10_0=u48_x(r9,u48_a(p9_0,r9_x_cz9));
uz.cz10_1=u48_x(uz.cz10_0,r9_x_cz9);
uz.u18=u48_x(u48_x(uz.u3,uz.u7),uz.z0);
uz.u19=u48_x(u48_x(uz.u4,uz.u8),uz.z1);
uz.u20_0=u48_x(u48_x(uz.u5,uz.u9_0),uz.z2);
uz.u15_base=u48_x(u48_x(uz.u7,uz.z4),u48_x(uz.u5,uz.z8));
uz.u16_base_0=u48_x(u48_x(uz.u8,uz.z5),u48_x(uz.u6,uz.z9_0));
uz.c18_pre=u48_x(u48_x(uz.u18,uz.u4),u48_x(uz.u6,u48_x(uz.z3,uz.z7)));
uz.u22_pre=u48_x(uz.u1,uz.u18);
uz.u23_pre=u48_x(uz.u2,uz.u19);
uz.u11_pre=u48_x(uz.u7,uz.z4);
uz.u12_pre=u48_x(uz.u8,uz.z5);
uz.u13_pre_0=u48_x(uz.u9_0,uz.z6);
uz.t_s22=u48_x(u48_x(uz.u18,uz.u8),uz.z7);
uz.t_s23=u48_x(uz.u19,uz.u5);
uz.t_s24=u48_x(u48_x(uz.u16_base_0,uz.u20_0),uz.u6);
uz.t_s25=u48_x(uz.u0,uz.u7);
return uz;
}
typedef struct{
u1 r11,r12,r13,r21;
u1 rb1,rb3,rb4,rb5,rb6,rb7;
u1 nr0,nr01,nr2,nr3,nr34,nr345,nr3456;
}h930_rbit_t;
ALWAYS_INLINE h930_rbit_t h930_prep_rbits(u32 R_sel){
u1 r11=(u1)((R_sel>>11u)&1u),r12=(u1)((R_sel>>12u)&1u),r13=(u1)((R_sel>>13u)&1u),r21=(u1)((R_sel>>21u)&1u);
u1 rb0=(u1)((R_sel>>22u)&1u),rb1=(u1)((R_sel>>23u)&1u),rb2=(u1)((R_sel>>24u)&1u),rb3=(u1)((R_sel>>25u)&1u);
u1 rb4=(u1)((R_sel>>26u)&1u),rb5=(u1)((R_sel>>27u)&1u),rb6=(u1)((R_sel>>28u)&1u),rb7=(u1)((R_sel>>29u)&1u);
u1 nr0=not1(rb0),nr1=not1(rb1),nr2=not1(rb2),nr3=not1(rb3);
u1 nr01=a1(nr0,nr1),nr34=a1(nr3,not1(rb4)),nr345=a1(nr34,not1(rb5)),nr3456=a1(nr345,not1(rb6));
return(h930_rbit_t){r11,r12,r13,r21,rb1,rb3,rb4,rb5,rb6,rb7,nr0,nr01,nr2,nr3,nr34,nr345,nr3456};
}
ALWAYS_INLINE h930_rbit_t select_rbit(u1 s,h930_rbit_t a,h930_rbit_t b){
return(h930_rbit_t){
select1(s,a.r11,b.r11),select1(s,a.r12,b.r12),select1(s,a.r13,b.r13),select1(s,a.r21,b.r21),
select1(s,a.rb1,b.rb1),select1(s,a.rb3,b.rb3),select1(s,a.rb4,b.rb4),
select1(s,a.rb5,b.rb5),select1(s,a.rb6,b.rb6),select1(s,a.rb7,b.rb7),
select1(s,a.nr0,b.nr0),select1(s,a.nr01,b.nr01),select1(s,a.nr2,b.nr2),
select1(s,a.nr3,b.nr3),select1(s,a.nr34,b.nr34),select1(s,a.nr345,b.nr345),
select1(s,a.nr3456,b.nr3456)
};
}
#define U48_B0(V) ((u8)((V).lo))
#define U48_B1(V) ((u8)((V).lo >> 8u))
#define U48_B2(V) ((u8)((V).lo >> 16u))
#define U48_B3(V) ((u8)((V).lo >> 24u))
#define U48_B4(V) ((u8)((V).hi))
#define U48_B5(V) ((u8)((V).hi >> 8u))
#define FA1(S_V, U_V, C_IN, R_O, C_O) do { u1 _q=x1((S_V),(C_IN)); (R_O)=x1(_q,(U_V)); (C_O)=x1((U_V),a1(_q,x1((U_V),(C_IN)))); } while(0)
#define H930_FIN_BIT(K, A0B, A4B, AFB) do { \
if ((u1)((b_sv >> (K)) & 1u)) { \
DEC_CAP_LFSR6(FIN25, return 1u); STAT_INC(fin25_hits); \
u1 R22 = (u1)((bR22 >> (K)) & 1u), b22 = (u1)((bu22 >> (K)) & 1u); \
u1 c23 = x1((u1)((bc23x >> (K)) & 1u), b22); \
u1 R23 = x1(rb.rb1, a1(rb.nr0, R22)); \
u1 b23 = (u1)((bu23 >> (K)) & 1u), b24 = (u1)((bu24 >> (K)) & 1u); \
u1 c24 = x1(b23, a1(x1(R23, b23), x1(b23, c23))); \
u1 b10v = (u1)((bu10 >> (K)) & 1u), b11 = (u1)((bu11 >> (K)) & 1u), b13 = (u1)((bu13 >> (K)) & 1u); \
u1 bc13b = (u1)((bc13 >> (K)) & 1u), bz21b = (u1)((bz21 >> (K)) & 1u); \
u1 z13v = x1(x1(rb.r13, b13), bc13b); \
u1 s24 = x1(x1(x1((u1)((bts24 >> (K)) & 1u), z13v), b10v), b23); \
u1 s25 = x1(x1((u1)((bts25 >> (K)) & 1u), b11), x1(b24, bz21b)); \
u1 b25 = x1(x1(b10v, (u1)((bz7 >> (K)) & 1u)), u14b); \
u1 R24, c25; \
FA1(s24, b24, c24, R24, c25); \
u1 q25 = x1(s25, c25); \
u1 R25 = x1(q25, b25); \
u1 br2 = a1(rb.nr01, R22); \
u1 br3 = x1(rb.nr2, a1(x1(R24, rb.nr2), x1(br2, rb.nr2))); \
if (!x1(R25, x1(rb.rb3, br3))) { \
DEC_CAP_LFSR6(FIN29, return 1u); STAT_INC(fin29_hits); \
u1 c26 = x1(b25, a1(q25, x1(b25, c25))); \
u1 b12 = (u1)((bu12 >> (K)) & 1u), b15 = (u1)((bu15 >> (K)) & 1u); \
u1 z11v = x1(x1(rb.r11, b11), (u1)((bc11 >> (K)) & 1u)); \
u1 z12v = x1(x1(rb.r12, b12), (u1)((bc12 >> (K)) & 1u)); \
u1 u29 = x1(x1((u1)((bu18 >> (K)) & 1u), u14b), z11v); \
u1 u30 = x1(x1(b15, (u1)((bu19 >> (K)) & 1u)), z12v); \
u1 u31 = x1(x1((u1)((bu16 >> (K)) & 1u), (u1)((bu20 >> (K)) & 1u)), z13v); \
u1 b26 = x1(x1(b22, (u1)((bu5 >> (K)) & 1u)), (u1)((bz19 >> (K)) & 1u)); \
u1 b27 = x1(x1(b23, (u1)((bu6 >> (K)) & 1u)), (u1)((bz20 >> (K)) & 1u)); \
u1 u28 = x1(x1(b24, (u1)((bu7 >> (K)) & 1u)), bz21b); \
u1 s26 = x1(x1((u1)((bu1 >> (K)) & 1u), b12), u29); \
u1 s27 = x1(x1((u1)((bu2 >> (K)) & 1u), b13), u30); \
u1 s28 = x1(x1((u1)((bu3 >> (K)) & 1u), u14b), u31); \
u1 s29v = x1((u1)((bu4 >> (K)) & 1u), b15); \
u1 R26, c27, R27, c28, R28, c29; \
FA1(s26, b26, c26, R26, c27); \
FA1(s27, b27, c27, R27, c28); \
FA1(s28, u28, c28, R28, c29); \
u1 R29 = x1(x1(s29v, u29), c29); \
u1 bad = o1(o1(x1(R26, x1(rb.rb4, a1(rb.nr3, br3))), x1(R27, x1(rb.rb5, a1(rb.nr34, br3)))), \
o1(x1(R28, x1(rb.rb6, a1(rb.nr345, br3))), x1(R29, x1(rb.rb7, a1(rb.nr3456, br3))))); \
if (!bad) { \
DEC_CAP_LFSR5(S2Y, return 1u); STAT_INC(s2y_lanes); \
u16 a2_lo = pack11_u1((A0B), (u1)(a13 & 1u), (u1)((a13 >> 1u) & 1u), (u1)((a13 >> 2u) & 1u), \
(A4B), select1(is_26f, 1u, (AFB)), select1(is_26f, (AFB), 1u), 0u, a8b, b9, b10); \
u32 y = scalar_reconstruct_y_v86(a2_lo, R_sel, u14b, S2C_cw2); \
u32 s0y = s0_c(y); \
if (f10_ok(sub32(S2C_cn2_p_cw2, s0y))) { \
DEC_CAP_LFSR5(F10PRE, return 1u); STAT_INC(f10_pre_hits); \
u32 kp = sub32(S2C_cn2, sub32(s0y, y)); \
if (a1(not1((u1)((kp >> 30u) & 1u)), not1(S2C_CUR_DONE))) { \
if (CNT_S3_KP >= V86_CAP_S3_KP) { STAT_INC(cap_aborts); return 1u; } \
CNT_S3_KP = add32(CNT_S3_KP, 1u); \
S3_y = y; S3_kp = kp; S3_stream_id = sid; \
if (stage3_check_y()) { return 1u; } \
if (S2C_CUR_DONE) { return 0u; } \
} \
} \
} \
} \
} \
} while (0)
ALWAYS_INLINE u1 fin_one_byte(
u8 b_sv,u8 bR22,u8 bc23x,u32 R_sel,h930_rbit_t rb,u8 sid,u1 u14b,u1 is_26f,u8 a13,u1 a8b,u1 b9,u1 b10,
u8 bu1,u8 bu2,u8 bu3,u8 bu4,u8 bu5,u8 bu6,u8 bu7,u8 bu10,
u8 bu11,u8 bu12,u8 bu13,u8 bu15,u8 bu16,u8 bu18,u8 bu19,u8 bu20,
u8 bu22,u8 bu23,u8 bu24,u8 bz7,u8 bz19,u8 bz20,u8 bz21,
u8 bc11,u8 bc12,u8 bc13,u8 bts24,u8 bts25)
{
H930_FIN_BIT(0u,0u,0u,0u);
H930_FIN_BIT(1u,1u,0u,0u);
H930_FIN_BIT(2u,0u,1u,0u);
H930_FIN_BIT(3u,1u,1u,0u);
H930_FIN_BIT(4u,0u,0u,1u);
H930_FIN_BIT(5u,1u,0u,1u);
H930_FIN_BIT(6u,0u,1u,1u);
H930_FIN_BIT(7u,1u,1u,1u);
return 0u;
}
LOCAL_NOINLINE u1 h930_s2_fin_6b(
u48_t sv,u48_t R22v,u48_t c23xv,u32 R_sel,h930_rbit_t rb,u8 sid,u1 u14b,u1 is_26f,u1 b9,u1 b10,
u48_t u1v,u48_t u2,u48_t u3,u48_t u4,u48_t u5,u48_t u6,u48_t u7,u48_t u10,
u48_t u11,u48_t u12,u48_t u13,u48_t u15,u48_t u16v,u48_t u18,u48_t u19,u48_t u20,
u48_t u22,u48_t u23,u48_t u24,u48_t z7,u48_t z19,u48_t z20,u48_t z21,
u48_t c11,u48_t c12,u48_t c13,u48_t ts24,u48_t ts25)
{
#define H930_DO_BI(BI, A13, A8B) do { \
if (fin_one_byte(U48_B##BI(sv), U48_B##BI(R22v), U48_B##BI(c23xv), R_sel, rb, sid, u14b, is_26f, (A13), (A8B), b9, b10, \
U48_B##BI(u1v),U48_B##BI(u2),U48_B##BI(u3),U48_B##BI(u4),U48_B##BI(u5),U48_B##BI(u6),U48_B##BI(u7),U48_B##BI(u10), \
U48_B##BI(u11),U48_B##BI(u12),U48_B##BI(u13),U48_B##BI(u15),U48_B##BI(u16v),U48_B##BI(u18),U48_B##BI(u19),U48_B##BI(u20), \
U48_B##BI(u22),U48_B##BI(u23),U48_B##BI(u24),U48_B##BI(z7),U48_B##BI(z19),U48_B##BI(z20),U48_B##BI(z21), \
U48_B##BI(c11),U48_B##BI(c12),U48_B##BI(c13),U48_B##BI(ts24),U48_B##BI(ts25))) { return 1u; } \
} while (0)
H930_DO_BI(0,2u,0u);H930_DO_BI(1,4u,0u);H930_DO_BI(2,7u,0u);
H930_DO_BI(3,2u,1u);H930_DO_BI(4,4u,1u);H930_DO_BI(5,7u,1u);
#undef H930_DO_BI
return 0u;
}
LOCAL_NOINLINE u1 h930_s2_eval_pair(h930_uz_t uz,u32 cw2,u32 R_hi,u32 R_lo,u8 sid_hi,u8 sid_lo,u1 is_26f){
h930_rbit_t rb_hi=h930_prep_rbits(R_hi);
h930_rbit_t rb_lo=h930_prep_rbits(R_lo);
u1 r14_b=(u1)((R_hi>>14u)&1u),r15_b=(u1)((R_hi>>15u)&1u);
u48_t r10=u48_b((u1)((R_hi>>10u)&1u)),r11=u48_b(rb_hi.r11),r12=u48_b(rb_hi.r12),r13=u48_b(rb_hi.r13);
u48_t r15=u48_b(r15_b),r16=u48_b((u1)((R_hi>>16u)&1u)),r17=u48_b((u1)((R_hi>>17u)&1u));
u48_t r18=u48_b((u1)((R_hi>>18u)&1u)),r19=u48_b((u1)((R_hi>>19u)&1u)),r20=u48_b((u1)((R_hi>>20u)&1u)),r21_h=u48_b(rb_hi.r21);
u48_t c10=u48_b((u1)((cw2>>10u)&1u));
u48_t r15x14=u48_b(x1(r15_b,r14_b)),r14a15=u48_b(a1(r14_b,r15_b));
u48_t nr0_h=u48_b(rb_hi.nr0),nr0_l=u48_b(rb_lo.nr0);
u48_t rb1_hl=u48_b(x1(rb_hi.rb1,rb_lo.rb1));
u48_t r12_x_rb1h=u48_b(x1(rb_hi.r12,rb_hi.rb1));
u48_t u6_z3=u48_x(uz.u6,uz.z3);
u48_t u3_u20_0=u48_x(uz.u3,uz.u20_0);
u48_t p18=u48_x(r18,uz.u18);
u48_t c18_u0=u48_x(uz.c18_pre,r18);
u48_t c19_u0=u48_x(r18,u48_a(p18,u48_x(r18,c18_u0)));
u48_t p19=u48_x(r19,uz.u19);
u48_t z19_u0=u48_x(p19,c19_u0);
u48_t c20_u0=u48_x(r19,u48_a(p19,u48_x(r19,c19_u0)));
u48_t P20=u48_a(p18,p19);
u48_t u15_u0=u48_x(uz.u15_base,z19_u0);
u48_t p20_0=u48_x(r20,uz.u20_0);
u48_t z20_u0_0=u48_x(p20_0,c20_u0);
u48_t u16_u0=u48_x(uz.u16_base_0,z20_u0_0);
u48_t rc20=u48_x(r20,c20_u0);
u48_t c21_u0_0=u48_x(r20,u48_a(p20_0,rc20));
u48_t c21_u0_1=u48_x(c21_u0_0,rc20);
u48_t P21_0=u48_a(P20,p20_0);
u48_t P21_1=u48_x(P20,P21_0);
u48_t u10_0_b0=u48_x(uz.cy10_0,c10),u10_0_b1=u48_x(uz.cy10_1,c10);
u48_t p10_b0=u48_x(u10_0_b0,r10),p10_b1=u48_x(u10_0_b1,r10);
u48_t z10_b0=u48_x(p10_b0,uz.cz10_0),z10_b1=u48_x(p10_b1,uz.cz10_1);
u48_t dc11_b0=u48_x(r10,uz.cz10_0),dc11_b1=u48_x(r10,uz.cz10_1);
u48_t c11_0_b0=u48_x(r10,u48_a(p10_b0,dc11_b0)),c11_0_b1=u48_x(r10,u48_a(p10_b1,dc11_b1));
u48_t c11_1_b0=u48_x(c11_0_b0,dc11_b0),c11_1_b1=u48_x(c11_0_b1,dc11_b1);
u48_t u10c11_b0=u48_x(u10_0_b0,c11_0_b0),u10c11_b1=u48_x(u10_0_b1,c11_0_b1);
u48_t rc11_b0=u48_x(r11,c11_0_b0),rc11_b1=u48_x(r11,c11_0_b1);
u48_t u21_0_b0=u48_x(u10_0_b0,u6_z3),u21_0_b1=u48_x(u10_0_b1,u6_z3);
u48_t p21_h0_b0=u48_x(r21_h,u21_0_b0),p21_h0_b1=u48_x(r21_h,u21_0_b1);
u48_t z21_h0_u0_b0=u48_x(p21_h0_b0,c21_u0_0),z21_h0_u0_b1=u48_x(p21_h0_b1,c21_u0_1);
u48_t u17_h_u0_b0=u48_x(u48_x(uz.u13_pre_0,u48_x(uz.u7,z10_b0)),z21_h0_u0_b0);
u48_t u17_h_u0_b1=u48_x(u48_x(u48_n(uz.u13_pre_0),u48_x(uz.u7,z10_b1)),z21_h0_u0_b1);
u48_t u0_u21_b0=u48_x(uz.u0,u21_0_b0),u0_u21_b1=u48_x(uz.u0,u21_0_b1);
u48_t t22_base=u48_x(uz.t_s22,r11);
u48_t u14_p0=u48_b(r14_b);
u48_t u14_p18_p0=u48_a(p18,u14_p0),u14_P20_p0=u48_a(P20,u14_p0);
u48_t z19_p0=u48_x(z19_u0,u14_p18_p0),u15_p0=u48_x(u15_u0,u14_p18_p0);
u48_t u16_p0=u48_x(u16_u0,u14_P20_p0),p16_p0=u48_x(r16,u16_p0);
u48_t t23_p0_base=u48_x(u48_x(uz.t_s23,u15_p0),u48_x(z19_p0,r12_x_rb1h));
u48_t z15_p0=u48_x(u15_p0,r15x14);
u48_t c16_p0=u48_o(r14a15,u48_a(u15_p0,r15x14));
u48_t z16_p0=u48_x(p16_p0,c16_p0);
u48_t c17_p0=u48_x(r16,u48_a(p16_p0,u48_x(r16,c16_p0)));
u48_t r17_x_c17_p0=u48_x(r17,c17_p0);
u48_t u22_p0=u48_x(uz.u22_pre,z15_p0),u23_p0=u48_x(uz.u23_pre,z16_p0);
u48_t u11_p0=u48_x(u22_p0,uz.u11_pre),u12_p0=u48_x(u23_p0,uz.u12_pre);
u48_t p11_p0=u48_x(r11,u11_p0),p12_p0=u48_x(r12,u12_p0);
u48_t t22_p0=u48_x(t22_base,u48_x(u11_p0,u22_p0));
u48_t t23u_p0=u48_x(t23_p0_base,u48_x(u12_p0,u23_p0));
u48_t u15_p1=u48_x(u15_p0,p18),z19_p1=u48_x(z19_p0,p18);
u48_t u16_p1=u48_x(u16_p0,P20),p16_p1=u48_x(r16,u16_p1);
u48_t p15_s=u48_x(r15,u15_p1),P17_s=u48_a(p15_s,p16_p1);
u48_t t23_p1=u48_x(u48_x(uz.t_s23,u15_p1),u48_x(z19_p1,r12_x_rb1h));
u8 p14_rem=3u;u1 p14_b=0u;
while((u1)(p14_rem&1u)){
u1 u14b=x1(r14_b,p14_b);
u48_t u14=u48_b(u14b);
u48_t c18=u48_x(c18_u0,u14);
u48_t z19=select48(p14_b,z19_p1,z19_p0);
u48_t u15=select48(p14_b,u15_p1,u15_p0);
u48_t z20_0=u48_x(z20_u0_0,u48_a(P20,u14));
u48_t u16v=select48(p14_b,u16_p1,u16_p0);
u48_t p16=select48(p14_b,p16_p1,p16_p0);
u48_t r17_x_c18=u48_x(r17,c18);
u8 b9_rem=3u;u1 b9=0u;
while((u1)(b9_rem&1u)){
u48_t u9=select48(b9,u48_n(uz.u9_0),uz.u9_0);
u48_t u20=select48(b9,u48_n(uz.u20_0),uz.u20_0);
u48_t u13p=select48(b9,u48_n(uz.u13_pre_0),uz.u13_pre_0);
u48_t u3_u20=select48(b9,u48_n(u3_u20_0),u3_u20_0);
u48_t z20=select48(b9,u48_n(z20_0),z20_0);
u48_t u10_0=select48(b9,u10_0_b1,u10_0_b0),u10_1=u48_n(u10_0);
u48_t c11_0=select48(b9,c11_0_b1,c11_0_b0),c11_1=select48(b9,c11_1_b1,c11_1_b0);
u48_t dc11=select48(b9,dc11_b1,dc11_b0);
u48_t u10c11=select48(b9,u10c11_b1,u10c11_b0);
u48_t rc11_0=select48(b9,rc11_b1,rc11_b0);
u48_t p21_h0=select48(b9,p21_h0_b1,p21_h0_b0);
u48_t u0_u21=select48(b9,u0_u21_b1,u0_u21_b0);
u48_t P21=select48(b9,P21_1,P21_0);
u48_t c21_u0=select48(b9,c21_u0_1,c21_u0_0);
u48_t z21_h0_u0=select48(b9,z21_h0_u0_b1,z21_h0_u0_b0);
u48_t u17_h_u0=select48(b9,u17_h_u0_b1,u17_h_u0_b0);
u48_t u14_P21=u48_a(P21,u14);
u48_t c21=u48_x(c21_u0,u14_P21);
u48_t z21_h0=u48_x(z21_h0_u0,u14_P21),z21_l0=u48_n(z21_h0);
u48_t u17_h=u48_x(u17_h_u0,u14_P21);
u48_t p17_h=u48_x(r17,u17_h);
u48_t c14_raw=u48_x(u0_u21,u17_h);
u48_t c14_X=select48(p14_b,u48_n(c14_raw),c14_raw);
u48_t r13_x_c14X=u48_x(r13,c14_X),r13_x_c14Y=u48_n(r13_x_c14X);
u48_t rc21=u48_x(r21_h,c21);
u48_t c22_Xh=u48_x(r21_h,u48_a(p21_h0,rc21));
u48_t c22_Yh=u48_x(c22_Xh,rc21);
u48_t c22_Xl=u48_x(c22_Xh,u48_n(p21_h0));
u48_t c22_Yl=u48_x(c22_Yh,p21_h0);
u48_t u22_X,u22_Y,u23_X,u23_Y,u11_X,u11_Y,u12_X,u12_Y;
u48_t c12_X0,c12_X1,c13_X0,c13_X1,u24_Xh,u24_Xl,u13_Xh,u13_Xl;
u48_t c12_Y0,c12_Y1,c13_Y0,c13_Y1,u24_Yh,u24_Yl,u13_Yh,u13_Yl;
u48_t sv_Xh,sv_Xl,sv_Yh,sv_Yl;
u48_t R22_Xh,R22_Xl,R22_Yh,R22_Yl;
u48_t c23x_Xh,c23x_Xl,c23x_Yh,c23x_Yl;
if(!p14_b){
u22_X=u22_p0;u22_Y=u22_p0;u23_X=u23_p0;u23_Y=u23_p0;
u11_X=u11_p0;u11_Y=u11_p0;u12_X=u12_p0;u12_Y=u12_p0;
c12_X0=u48_x(r11,u48_a(p11_p0,rc11_0));
u48_t dc12_X=u48_a(p11_p0,dc11);
c12_X1=u48_x(c12_X0,dc12_X);
c13_X0=u48_x(r12,u48_a(p12_p0,u48_x(r12,c12_X0)));
c13_X1=u48_x(c13_X0,u48_a(p12_p0,dc12_X));
c12_Y0=c12_X0;c12_Y1=c12_X1;c13_Y0=c13_X0;c13_Y1=c13_X1;
u48_t z17_Xh=u48_x(p17_h,c17_p0);
u24_Xh=u48_x(u3_u20,z17_Xh);u24_Xl=u48_n(u24_Xh);
u13_Xh=u48_x(u24_Xh,u13p);u13_Xl=u48_n(u13_Xh);
u24_Yh=u24_Xh;u24_Yl=u24_Xl;u13_Yh=u13_Xh;u13_Yl=u13_Xl;
u48_t bd18_Xh=u48_x(r17_x_c18,u48_a(p17_h,r17_x_c17_p0));
u48_t bd18_Xl=u48_x(bd18_Xh,r17_x_c17_p0);
u48_t p13_Xh=u48_x(r13,u13_Xh);
u48_t rc13_0=u48_x(r13,c13_X0),rc13_1=u48_x(r13,c13_X1);
u48_t bd14_Xh=u48_x(r13_x_c14X,u48_a(p13_Xh,rc13_0));
u48_t bd14_Xl=u48_x(r13_x_c14X,u48_a(u48_n(p13_Xh),rc13_1));
u48_t bd14_Yh=u48_x(r13_x_c14Y,u48_a(p13_Xh,rc13_1));
u48_t bd14_Yl=u48_x(r13_x_c14Y,u48_a(u48_n(p13_Xh),rc13_0));
u48_t su22_0=u48_x(t22_p0,u10c11);
u48_t su22_1=u48_x(u48_n(su22_0),dc11);
u48_t s23u_0=u48_x(u48_x(t23u_p0,u9),c12_X0);
u48_t s23u_1=u48_x(s23u_0,dc12_X);
R22_Xh=u48_x(su22_0,c22_Xh);c23x_Xh=u48_a(u48_x(R22_Xh,u22_p0),u48_x(c22_Xh,u22_p0));
u48_t bd23_Xh=u48_x(u48_x(s23u_0,c23x_Xh),u48_a(nr0_h,R22_Xh));
R22_Xl=u48_x(su22_1,c22_Xl);c23x_Xl=u48_a(u48_x(R22_Xl,u22_p0),u48_x(c22_Xl,u22_p0));
u48_t bd23_Xl=u48_x(u48_x(u48_x(s23u_1,rb1_hl),c23x_Xl),u48_a(nr0_l,R22_Xl));
R22_Yh=u48_x(su22_1,c22_Yh);c23x_Yh=u48_a(u48_x(R22_Yh,u22_p0),u48_x(c22_Yh,u22_p0));
u48_t bd23_Yh=u48_x(u48_x(s23u_1,c23x_Yh),u48_a(nr0_h,R22_Yh));
R22_Yl=u48_x(su22_0,c22_Yl);c23x_Yl=u48_a(u48_x(R22_Yl,u22_p0),u48_x(c22_Yl,u22_p0));
u48_t bd23_Yl=u48_x(u48_x(u48_x(s23u_0,rb1_hl),c23x_Yl),u48_a(nr0_l,R22_Yl));
sv_Xh=u48_n(u48_o(u48_o(bd18_Xh,bd14_Xh),bd23_Xh));
sv_Xl=u48_n(u48_o(u48_o(bd18_Xl,bd14_Xl),bd23_Xl));
sv_Yh=u48_n(u48_o(u48_o(bd18_Xh,bd14_Yh),bd23_Yh));
sv_Yl=u48_n(u48_o(u48_o(bd18_Xl,bd14_Yl),bd23_Yl));
}else{
u48_t z15_X=u48_x(p15_s,c14_X);
u48_t c16_X=u48_x(r15,u48_a(p15_s,u48_x(r15,c14_X)));
u48_t z16_X=u48_x(p16,c16_X);
u48_t c17_X=u48_x(r16,u48_a(p16,u48_x(r16,c16_X)));
u22_X=u48_x(uz.u22_pre,z15_X);u22_Y=u48_n(u22_X);
u23_X=u48_x(uz.u23_pre,z16_X);u23_Y=u48_x(u23_X,p15_s);
u11_X=u48_x(u22_X,uz.u11_pre);u11_Y=u48_n(u11_X);
u12_X=u48_x(u23_X,uz.u12_pre);u12_Y=u48_x(u12_X,p15_s);
u48_t p11_X=u48_x(r11,u11_X);
u48_t p12_X=u48_x(r12,u12_X),p12_Y=u48_x(p12_X,p15_s);
c12_X0=u48_x(r11,u48_a(p11_X,rc11_0));
u48_t dc12_X=u48_a(p11_X,dc11);
c12_X1=u48_x(c12_X0,dc12_X);
c12_Y0=u48_x(c12_X0,rc11_0);
u48_t dc12_Y=u48_x(dc11,dc12_X);
c12_Y1=u48_x(c12_Y0,dc12_Y);
c13_X0=u48_x(r12,u48_a(p12_X,u48_x(r12,c12_X0)));
c13_X1=u48_x(c13_X0,u48_a(p12_X,dc12_X));
c13_Y0=u48_x(r12,u48_a(p12_Y,u48_x(r12,c12_Y0)));
c13_Y1=u48_x(c13_Y0,u48_a(p12_Y,dc12_Y));
u48_t z17_Xh=u48_x(p17_h,c17_X);
u24_Xh=u48_x(u3_u20,z17_Xh);u24_Xl=u48_n(u24_Xh);
u13_Xh=u48_x(u24_Xh,u13p);u13_Xl=u48_n(u13_Xh);
u24_Yh=u48_x(u24_Xh,P17_s);u24_Yl=u48_n(u24_Yh);
u13_Yh=u48_x(u13_Xh,P17_s);u13_Yl=u48_n(u13_Yh);
u48_t r17_x_c17X=u48_x(r17,c17_X),r17_x_c17Y=u48_x(r17_x_c17X,P17_s);
u48_t bd18_Xh=u48_x(r17_x_c18,u48_a(p17_h,r17_x_c17X));
u48_t bd18_Xl=u48_x(bd18_Xh,r17_x_c17X);
u48_t bd18_Yh=u48_x(r17_x_c18,u48_a(p17_h,r17_x_c17Y));
u48_t bd18_Yl=u48_x(bd18_Yh,r17_x_c17Y);
u48_t p13_Xh=u48_x(r13,u13_Xh),p13_Yh=u48_x(p13_Xh,P17_s);
u48_t bd14_Xh=u48_x(r13_x_c14X,u48_a(p13_Xh,u48_x(r13,c13_X0)));
u48_t bd14_Xl=u48_x(r13_x_c14X,u48_a(u48_n(p13_Xh),u48_x(r13,c13_X1)));
u48_t bd14_Yh=u48_x(r13_x_c14Y,u48_a(p13_Yh,u48_x(r13,c13_Y1)));
u48_t bd14_Yl=u48_x(r13_x_c14Y,u48_a(u48_n(p13_Yh),u48_x(r13,c13_Y0)));
u48_t su22_0=u48_x(u48_x(t22_base,u48_x(u11_X,u22_X)),u10c11);
u48_t su22_1=u48_x(u48_n(su22_0),dc11);
u48_t s23u_X0=u48_x(u48_x(u48_x(t23_p1,u48_x(u12_X,u23_X)),u9),c12_X0);
u48_t s23u_X1=u48_x(s23u_X0,dc12_X);
u48_t s23u_Y0=u48_x(s23u_X0,rc11_0);
u48_t s23u_Y1=u48_x(s23u_Y0,dc12_Y);
R22_Xh=u48_x(su22_0,c22_Xh);c23x_Xh=u48_a(u48_x(R22_Xh,u22_X),u48_x(c22_Xh,u22_X));
u48_t bd23_Xh=u48_x(u48_x(s23u_X0,c23x_Xh),u48_a(nr0_h,R22_Xh));
R22_Xl=u48_x(su22_1,c22_Xl);c23x_Xl=u48_a(u48_x(R22_Xl,u22_X),u48_x(c22_Xl,u22_X));
u48_t bd23_Xl=u48_x(u48_x(u48_x(s23u_X1,rb1_hl),c23x_Xl),u48_a(nr0_l,R22_Xl));
R22_Yh=u48_x(su22_1,c22_Yh);c23x_Yh=u48_a(u48_n(u48_x(R22_Yh,u22_X)),u48_n(u48_x(c22_Yh,u22_X)));
u48_t bd23_Yh=u48_x(u48_x(s23u_Y1,c23x_Yh),u48_a(nr0_h,R22_Yh));
R22_Yl=u48_x(su22_0,c22_Yl);c23x_Yl=u48_a(u48_n(u48_x(R22_Yl,u22_X)),u48_n(u48_x(c22_Yl,u22_X)));
u48_t bd23_Yl=u48_x(u48_x(u48_x(s23u_Y0,rb1_hl),c23x_Yl),u48_a(nr0_l,R22_Yl));
sv_Xh=u48_n(u48_o(u48_o(bd18_Xh,bd14_Xh),bd23_Xh));
sv_Xl=u48_n(u48_o(u48_o(bd18_Xl,bd14_Xl),bd23_Xl));
sv_Yh=u48_n(u48_o(u48_o(bd18_Yh,bd14_Yh),bd23_Yh));
sv_Yl=u48_n(u48_o(u48_o(bd18_Yl,bd14_Yl),bd23_Yl));
}
u8 q_rem=0x0fu;u1 q_y=0u,q_lo=0u;
while((u1)(q_rem&1u)){
u1 q_b10=x1(q_y,q_lo);
u48_t sv_q=select48(q_y,select48(q_lo,sv_Yl,sv_Yh),select48(q_lo,sv_Xl,sv_Xh));
u48_t R22_q=select48(q_y,select48(q_lo,R22_Yl,R22_Yh),select48(q_lo,R22_Xl,R22_Xh));
u48_t c23x_q=select48(q_y,select48(q_lo,c23x_Yl,c23x_Yh),select48(q_lo,c23x_Xl,c23x_Xh));
u32 R_q=select32(q_lo,R_lo,R_hi);
h930_rbit_t rb_q=select_rbit(q_lo,rb_lo,rb_hi);
u8 sid_q=select8(q_lo,sid_lo,sid_hi);
u48_t u10_q=select48(q_b10,u10_1,u10_0);
u48_t u11_q=select48(q_y,u11_Y,u11_X);
u48_t u12_q=select48(q_y,u12_Y,u12_X);
u48_t u13_q=select48(q_y,select48(q_lo,u13_Yl,u13_Yh),select48(q_lo,u13_Xl,u13_Xh));
u48_t u22_q=select48(q_y,u22_Y,u22_X);
u48_t u23_q=select48(q_y,u23_Y,u23_X);
u48_t u24_q=select48(q_y,select48(q_lo,u24_Yl,u24_Yh),select48(q_lo,u24_Xl,u24_Xh));
u48_t z21_q=select48(q_y,z21_l0,z21_h0);
u48_t c11_q=select48(q_b10,c11_1,c11_0);
u48_t c12_q=select48(q_y,select48(q_lo,c12_Y0,c12_Y1),select48(q_lo,c12_X1,c12_X0));
u48_t c13_q=select48(q_y,select48(q_lo,c13_Y0,c13_Y1),select48(q_lo,c13_X1,c13_X0));
if(h930_s2_fin_6b(sv_q,R22_q,c23x_q,R_q,rb_q,sid_q,u14b,is_26f,b9,q_b10,
uz.u1,uz.u2,uz.u3,uz.u4,uz.u5,uz.u6,uz.u7,u10_q,
u11_q,u12_q,u13_q,u15,u16v,uz.u18,uz.u19,u20,
u22_q,u23_q,u24_q,uz.z7,z19,z20,z21_q,
c11_q,c12_q,c13_q,uz.t_s24,uz.t_s25)){return 1u;}
if(S2C_CUR_DONE){return 0u;}
q_y=x1(q_y,q_lo);q_lo=not1(q_lo);q_rem>>=1u;
}
b9=not1(b9);b9_rem>>=1u;
}
p14_b=not1(p14_b);p14_rem>>=1u;
}
return 0u;
}
LOCAL_NOINLINE_COLD u1 e8_stage2_hit7_4hi(u32 cw2,u32 cn2){
#if H930_N_PAIRS == 2u
u32 R0=sub32(cn2,0x38602a8fu),R1=sub32(cn2,0x38802a8fu);
u32 R4=sub32(cn2,0x38602a6fu),R5=sub32(cn2,0x38802a6fu);
h930_lo5_t lo5=h930_s2_prep_lo5(cw2,R0&0x1fu);
u8 p_rem=3u;u1 pi=0u;
while((u1)(p_rem&1u)){
u32 rhi=select32(pi,R4,R0);
u32 rlo=select32(pi,R5,R1);
u8 shi=select8(pi,4u,0u);
u8 slo=add8(shi,1u);
h930_uz_t uz=h930_s2_prep_hi6(lo5,cw2,rhi&0x7ffu,pi);
if(h930_s2_eval_pair(uz,cw2,rhi,rlo,shi,slo,pi)){return 1u;}
if(S2C_CUR_DONE){return 0u;}
pi=not1(pi);p_rem>>=1u;
}
#else
u32 R0=sub32(cn2,0x38602a8fu),R1=sub32(cn2,0x38802a8fu);
u32 R2=sub32(cn2,0x385e2a8f),R3=sub32(cn2,0x387e2a8fu);
u32 R4=sub32(cn2,0x38602a6fu),R5=sub32(cn2,0x38802a6fu);
h930_lo5_t lo5=h930_s2_prep_lo5(cw2,R0&0x1fu);
h930_uz_t uz=h930_s2_prep_hi6(lo5,cw2,R0&0x7ffu,0u);
u8 p_rem=7u;u8 pi=0u;
while((u1)(p_rem&1u)){
u1 is_p1=(u1)(pi==1u),is_p2=(u1)(pi==2u);
if(is_p2){uz=h930_s2_prep_hi6(lo5,cw2,R4&0x7ffu,1u);}
u32 rhi=select32(is_p2,R4,select32(is_p1,R2,R0));
u32 rlo=select32(is_p2,R5,select32(is_p1,R3,R1));
u8 shi=select8(is_p2,4u,select8(is_p1,2u,0u));
u8 slo=add8(shi,1u);
if(h930_s2_eval_pair(uz,cw2,rhi,rlo,shi,slo,is_p2)){return 1u;}
if(S2C_CUR_DONE){return 0u;}
pi=add8(pi,1u);p_rem>>=1u;
}
#endif
return 0u;
}
ALWAYS_INLINE u32 pat_wire_10a_p(u16 idx9,u8 plane){
u32 pw=V86_FIXED_A_10A
|(((u32)(idx9>>6u)&7u)<<4u)
|(((u32)idx9&7u)<<7u)
|(((u32)(idx9>>3u)&7u)<<14u);
u32 pmask=(((u32)plane&1u)<<31u)|((((u32)plane>>1u)&1u)<<30u);
return x32(pw,pmask);
}
ALWAYS_INLINE u32 h930_f0_from_id6(u8 id6){
u1 dtp=(u1)(id6&1u);
u1 d25=(u1)((id6>>1u)&1u);
u1 d23=(u1)((id6>>2u)&1u);
u1 d17=(u1)((id6>>3u)&1u);
u8 m3=(u8)((id6>>4u)&3u);
u32 f=add32(V86_F0_TWIN_0,(u32)m3<<12u);
f=add32(f,select32(d17,0x00020000u,0u));
f=add32(f,select32(d23,0x00800000u,0u));
f=sub32(f,select32(d25,0x02000000u,0u));
f=sub32(f,select32(dtp,0x70000000u,0u));
return a32(f,0x7fffffffu);
}
LOCAL_NOINLINE u1 handle_true_claw(void){
u32 u=CLAW_ARG_U,meta=CLAW_ARG_M;STAT_INC(d19_hits);
u16 a0_idx9=(u16)(meta&0x1ffu);
u8 cv_tag=(u8)((meta>>9u)&255u);
u8 plane=(u8)((meta>>17u)&3u);
u8 f0_id6=(u8)((meta>>20u)&0x3fu);
{u1 _cd=0u;GET_CV_DONE(cv_tag,_cd);if(_cd){return 0u;}}
S2C_CUR_DONE=0u;
u32 pw=pat_wire_10a_p(a0_idx9,plane);u32 bv=s0_c(u);
if(!f9_ok(sub32(pw,bv))){return 0u;}
DEC_CAP_LFSR5(F9,return 1u);STAT_INC(f9_hits);
u32 bvu=sub32(bv,u);
DEC_CAP_LFSR5(CLAW,return 1u);STAT_INC(claws);
cv_slot_t cv;READ_CV_SLOT_LOCAL(cv_tag,cv);
u32 a0s=sub32(cv.c9,pw);u32 e0s=add32(a0s,cv.ce0);
u32 s0a=S0_c(a0s),mja=maj32_c(a0s,cv.cv0,cv.cv1);u32 s1e=S1_c(e0s),che=ch32_c(e0s,cv.cv4,cv.cv5);
u32 sm=add32(s0a,mja);u32 smsc=add32(sm,add32(s1e,che));u32 t_sm=sub32(smsc,cv.ch0);
u32 Xv=sub32(add32(pw,t_sm),C_BASE);u32 R=sub32(Xv,bvu);u32 f0_31=h930_f0_from_id6(f0_id6);
if(nz32_u1(x32(a32(R,0x7fffffffu),f0_31))){return 0u;}
u32 fib=R;u32 a1=add32(u,t_sm);u32 e1=sub32(add32(cv.cv2,a1),sm);
u32 cw2=sub32(sub32(sub32(sub32(add32(n32(S0_c(a1)),n32(cv.cv5)),maj32_c(a1,a0s,cv.cv0)),S1_c(e1)),ch32_c(e1,e0s,cv.cv4)),0xb5c0fbcdu);
u32 cp=sub32(C_G17,u);u32 cn2=sub32(cp,cw2);
S2C_cw2=cw2;S2C_cn2=cn2;S2C_cn2_p_cw2=cp;S2C_fib=fib;S2C_a0s=a0s;S2C_a1=a1;S2C_cv_tag=cv_tag;
return e8_stage2_hit7_4hi(cw2,cn2);
}
ALWAYS_INLINE lane41_t pack_lane41_h7(u32 y25,u1 d23_init,u1 par,u1 pl0,u16 idx9,u8 slot,u1 flp_y17,u1 mode_d25){
u32 lo=(y25&0x1ffffffu)
|((u32)(d23_init&1u)<<25u)
|((u32)(par&1u)<<26u)
|((u32)(pl0&1u)<<27u)
|((u32)(idx9&0xfu)<<28u);
u8 hi=(u8)(((u8)((idx9>>4u)&0x1fu))|((u8)(slot&7u)<<5u));
u8 v=(u8)(1u|((u8)(flp_y17&1u)<<1u)|((u8)(mode_d25&1u)<<2u)|(slot&248u));
return(lane41_t){lo,hi,v};
}
ALWAYS_INLINE u16 pack16_u1(
u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,
u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15){
return(u16)(((u16)b0<<0u)|((u16)b1<<1u)|((u16)b2<<2u)|((u16)b3<<3u)|
((u16)b4<<4u)|((u16)b5<<5u)|((u16)b6<<6u)|((u16)b7<<7u)|
((u16)b8<<8u)|((u16)b9<<9u)|((u16)b10<<10u)|((u16)b11<<11u)|
((u16)b12<<12u)|((u16)b13<<13u)|((u16)b14<<14u)|((u16)b15<<15u));
}
ALWAYS_INLINE u8 pack8_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7){
return(u8)(((u8)b0<<0u)|((u8)b1<<1u)|((u8)b2<<2u)|((u8)b3<<3u)|
((u8)b4<<4u)|((u8)b5<<5u)|((u8)b6<<6u)|((u8)b7<<7u));
}
ALWAYS_INLINE u16 expand_bk_mask4_to_16(u8 m){
u1 m0=(u1)(m&1u),m1=(u1)((m>>1u)&1u),m2=(u1)((m>>2u)&1u),m3=(u1)((m>>3u)&1u);
return pack16_u1(m0,m0,m0,m0,m1,m1,m1,m1,m2,m2,m2,m2,m3,m3,m3,m3);
}
#define UNPACK_BKT16_LO(PFX, SH) pack16_u1( (u1)((PFX##_BK0.p0.lo>>(SH))&1u),(u1)((PFX##_BK0.p1.lo>>(SH))&1u),(u1)((PFX##_BK0.p2.lo>>(SH))&1u),(u1)((PFX##_BK0.p3.lo>>(SH))&1u), (u1)((PFX##_BK1.p0.lo>>(SH))&1u),(u1)((PFX##_BK1.p1.lo>>(SH))&1u),(u1)((PFX##_BK1.p2.lo>>(SH))&1u),(u1)((PFX##_BK1.p3.lo>>(SH))&1u), (u1)((PFX##_BK2.p0.lo>>(SH))&1u),(u1)((PFX##_BK2.p1.lo>>(SH))&1u),(u1)((PFX##_BK2.p2.lo>>(SH))&1u),(u1)((PFX##_BK2.p3.lo>>(SH))&1u), (u1)((PFX##_BK3.p0.lo>>(SH))&1u),(u1)((PFX##_BK3.p1.lo>>(SH))&1u),(u1)((PFX##_BK3.p2.lo>>(SH))&1u),(u1)((PFX##_BK3.p3.lo>>(SH))&1u))
#define UNPACK_BKT16_HI(PFX, SH) pack16_u1( (u1)((PFX##_BK0.p0.hi>>(SH))&1u),(u1)((PFX##_BK0.p1.hi>>(SH))&1u),(u1)((PFX##_BK0.p2.hi>>(SH))&1u),(u1)((PFX##_BK0.p3.hi>>(SH))&1u), (u1)((PFX##_BK1.p0.hi>>(SH))&1u),(u1)((PFX##_BK1.p1.hi>>(SH))&1u),(u1)((PFX##_BK1.p2.hi>>(SH))&1u),(u1)((PFX##_BK1.p3.hi>>(SH))&1u), (u1)((PFX##_BK2.p0.hi>>(SH))&1u),(u1)((PFX##_BK2.p1.hi>>(SH))&1u),(u1)((PFX##_BK2.p2.hi>>(SH))&1u),(u1)((PFX##_BK2.p3.hi>>(SH))&1u), (u1)((PFX##_BK3.p0.hi>>(SH))&1u),(u1)((PFX##_BK3.p1.hi>>(SH))&1u),(u1)((PFX##_BK3.p2.hi>>(SH))&1u),(u1)((PFX##_BK3.p3.hi>>(SH))&1u))
#define UNPACK_BKT16_V(PFX) pack16_u1( (u1)(PFX##_BK0.p0.v&1u),(u1)(PFX##_BK0.p1.v&1u),(u1)(PFX##_BK0.p2.v&1u),(u1)(PFX##_BK0.p3.v&1u), (u1)(PFX##_BK1.p0.v&1u),(u1)(PFX##_BK1.p1.v&1u),(u1)(PFX##_BK1.p2.v&1u),(u1)(PFX##_BK1.p3.v&1u), (u1)(PFX##_BK2.p0.v&1u),(u1)(PFX##_BK2.p1.v&1u),(u1)(PFX##_BK2.p2.v&1u),(u1)(PFX##_BK2.p3.v&1u), (u1)(PFX##_BK3.p0.v&1u),(u1)(PFX##_BK3.p1.v&1u),(u1)(PFX##_BK3.p2.v&1u),(u1)(PFX##_BK3.p3.v&1u))
#define UNPACK_BKT16_VB(PFX, SH) pack16_u1( (u1)((PFX##_BK0.p0.v>>(SH))&1u),(u1)((PFX##_BK0.p1.v>>(SH))&1u),(u1)((PFX##_BK0.p2.v>>(SH))&1u),(u1)((PFX##_BK0.p3.v>>(SH))&1u), (u1)((PFX##_BK1.p0.v>>(SH))&1u),(u1)((PFX##_BK1.p1.v>>(SH))&1u),(u1)((PFX##_BK1.p2.v>>(SH))&1u),(u1)((PFX##_BK1.p3.v>>(SH))&1u), (u1)((PFX##_BK2.p0.v>>(SH))&1u),(u1)((PFX##_BK2.p1.v>>(SH))&1u),(u1)((PFX##_BK2.p2.v>>(SH))&1u),(u1)((PFX##_BK2.p3.v>>(SH))&1u), (u1)((PFX##_BK3.p0.v>>(SH))&1u),(u1)((PFX##_BK3.p1.v>>(SH))&1u),(u1)((PFX##_BK3.p2.v>>(SH))&1u),(u1)((PFX##_BK3.p3.v>>(SH))&1u))
static u32 D19_YTW;static u8 D19_BM5,D19_PAR,D19_FID,D19_CVT,D19_PL;static u16 D19_A0;
LOCAL_NOINLINE_COLD u1 d19_recon_and_claw(void){
u32 uv=u_recon_k5_0x58c_univ_i1(D19_YTW,D19_BM5,D19_PAR);
u32 meta=((u32)D19_A0&0x1ffu)|((u32)D19_CVT<<9u)|((u32)D19_PL<<17u)|((u32)D19_FID<<20u);
CLAW_ARG_U=uv;CLAW_ARG_M=meta;
return handle_true_claw();
}
typedef struct{
u16 ly0,ly1,ly2,ly3,ly4,ly5,ly6,ly7,ly8,ly9;
u16 ly13,ly14,ly15,ly16,ly18,ly19,ly20,ly21,ly24;
u16 lpar,lval;
u16 oa0,oa1;
#if H930_USE_6C_S3B
u16 oa2,oa3,oa4,oa5;
#endif
u16 ob0_0,ob0_1,ob0_2,ob0_3,ob0_4,ob0_5,ob0_6,ob0_7,ob0_8,ob0_9,ob0_10,ob0_11,ob0_12,ob0_13,ob0_14,ob0_15;
u16 ob0_16,ob0_17,ob0_18,ob0_19,ob0_20,ob0_21,ob0_22,ob0_23,ob0_24,ob0_25,ob0_26,ob0_27,ob0_28,ob0_29,ob0_30,ob0_31;
u16 ob1_0,ob1_1,ob1_2,ob1_3,ob1_4,ob1_5,ob1_6,ob1_7,ob1_8,ob1_9,ob1_10,ob1_11,ob1_12,ob1_13,ob1_14,ob1_15;
u16 ob1_16,ob1_17,ob1_18,ob1_19,ob1_20,ob1_21,ob1_22,ob1_23,ob1_24,ob1_25,ob1_26,ob1_27,ob1_28,ob1_29,ob1_30,ob1_31;
#if H930_USE_6C_S3B
u16 ob2_0,ob2_1,ob2_2,ob2_3,ob2_4,ob2_5,ob2_6,ob2_7,ob2_8,ob2_9,ob2_10,ob2_11,ob2_12,ob2_13,ob2_14,ob2_15;
u16 ob2_16,ob2_17,ob2_18,ob2_19,ob2_20,ob2_21,ob2_22,ob2_23,ob2_24,ob2_25,ob2_26,ob2_27,ob2_28,ob2_29,ob2_30,ob2_31;
u16 ob3_0,ob3_1,ob3_2,ob3_3,ob3_4,ob3_5,ob3_6,ob3_7,ob3_8,ob3_9,ob3_10,ob3_11,ob3_12,ob3_13,ob3_14,ob3_15;
u16 ob3_16,ob3_17,ob3_18,ob3_19,ob3_20,ob3_21,ob3_22,ob3_23,ob3_24,ob3_25,ob3_26,ob3_27,ob3_28,ob3_29,ob3_30,ob3_31;
u16 ob4_0,ob4_1,ob4_2,ob4_3,ob4_4,ob4_5,ob4_6,ob4_7,ob4_8,ob4_9,ob4_10,ob4_11,ob4_12,ob4_13,ob4_14,ob4_15;
u16 ob4_16,ob4_17,ob4_18,ob4_19,ob4_20,ob4_21,ob4_22,ob4_23,ob4_24,ob4_25,ob4_26,ob4_27,ob4_28,ob4_29,ob4_30,ob4_31;
u16 ob5_0,ob5_1,ob5_2,ob5_3,ob5_4,ob5_5,ob5_6,ob5_7,ob5_8,ob5_9,ob5_10,ob5_11,ob5_12,ob5_13,ob5_14,ob5_15;
u16 ob5_16,ob5_17,ob5_18,ob5_19,ob5_20,ob5_21,ob5_22,ob5_23,ob5_24,ob5_25,ob5_26,ob5_27,ob5_28,ob5_29,ob5_30,ob5_31;
#endif
}h930_s3b_ctx_t;
static h930_s3b_ctx_t H7_S3B;
#define _H7_OA(C) H7_S3B.oa##C
#define _H7_OB(C, M) H7_S3B.ob##C##_##M
#if H930_USE_6C_S3B
#define H7_DEF_S6C(IDX, MACRO) \
LOCAL_NOINLINE_COLD void h930_s3b_6c_q##IDX(void) { \
u16 LY0=H7_S3B.ly0,LY1=H7_S3B.ly1,LY2=H7_S3B.ly2,LY3=H7_S3B.ly3,LY4=H7_S3B.ly4; \
u16 LY5=H7_S3B.ly5,LY6=H7_S3B.ly6,LY7=H7_S3B.ly7,LY8=H7_S3B.ly8,LY9=H7_S3B.ly9; \
u16 LY13=H7_S3B.ly13,LY14=H7_S3B.ly14,LY15=H7_S3B.ly15,LY16=H7_S3B.ly16; \
u16 LY18=H7_S3B.ly18,LY19=H7_S3B.ly19,LY20=H7_S3B.ly20,LY21=H7_S3B.ly21,LY24=H7_S3B.ly24; \
u16 LPAR=H7_S3B.lpar, LVAL=H7_S3B.lval; (void)LY14; \
MACRO(_H7_OA, _H7_OB); \
}
H7_DEF_S6C(0,S3B_H7_6C_Y22_0_Y23_0_EVAL)
H7_DEF_S6C(1,S3B_H7_6C_Y22_0_Y23_1_EVAL)
H7_DEF_S6C(2,S3B_H7_6C_Y22_1_Y23_0_EVAL)
H7_DEF_S6C(3,S3B_H7_6C_Y22_1_Y23_1_EVAL)
#undef H7_DEF_S6C
LOCAL_NOINLINE_COLD void h930_s3b_6c_eval(u8 sub){
if(!((u1)((sub>>1u)&1u))){if(!((u1)(sub&1u))){h930_s3b_6c_q0();}else{h930_s3b_6c_q1();}}
else{if(!((u1)(sub&1u))){h930_s3b_6c_q2();}else{h930_s3b_6c_q3();}}
}
#undef A
#undef B
#undef D
#undef E
#undef F
#undef G
#undef H
#undef J
#undef L
#undef N
#undef O
#undef P
#undef Q
#undef U
#undef W
#undef X
#undef Y
#undef Z
#undef _C
#undef _I
#undef _K
#undef _M
#undef _R
#undef _V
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
#undef S
#undef T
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
#else
#define H7_DEF_S2C(IDX, MACRO) \
LOCAL_NOINLINE_COLD void h930_s3b_2c_q##IDX(void) { \
u16 LY0=H7_S3B.ly0,LY1=H7_S3B.ly1,LY2=H7_S3B.ly2,LY3=H7_S3B.ly3,LY4=H7_S3B.ly4; \
u16 LY5=H7_S3B.ly5,LY6=H7_S3B.ly6,LY7=H7_S3B.ly7,LY8=H7_S3B.ly8,LY9=H7_S3B.ly9; \
u16 LY13=H7_S3B.ly13,LY14=H7_S3B.ly14,LY15=H7_S3B.ly15,LY16=H7_S3B.ly16; \
u16 LY18=H7_S3B.ly18,LY19=H7_S3B.ly19,LY20=H7_S3B.ly20,LY21=H7_S3B.ly21,LY24=H7_S3B.ly24; \
u16 LPAR=H7_S3B.lpar, LVAL=H7_S3B.lval; (void)LY14; \
MACRO(_H7_OA, _H7_OB); \
}
H7_DEF_S2C(0,S3B_H7_2C_Y22_0_Y23_0_EVAL)
H7_DEF_S2C(1,S3B_H7_2C_Y22_0_Y23_1_EVAL)
H7_DEF_S2C(2,S3B_H7_2C_Y22_1_Y23_0_EVAL)
H7_DEF_S2C(3,S3B_H7_2C_Y22_1_Y23_1_EVAL)
#undef H7_DEF_S2C
LOCAL_NOINLINE_COLD void h930_s3b_2c_eval(u8 sub){
if(!((u1)((sub>>1u)&1u))){if(!((u1)(sub&1u))){h930_s3b_2c_q0();}else{h930_s3b_2c_q1();}}
else{if(!((u1)(sub&1u))){h930_s3b_2c_q2();}else{h930_s3b_2c_q3();}}
}
#endif
#undef _H7_OA
#undef _H7_OB
typedef struct{
u16 ly17,d23i,pl0,flpy;
u16 la0,la1,la2,la3,la4,la5,la6,la7,la8,lc0,lc1,lc2,vb3,vb4,vb5,vb6,vb7;
}h930_dr_t;
static h930_dr_t H7_DR;
typedef struct{
u16 dy6,dy7,dy8,dy9,dy10,dy11,dy12,dy22,dy23,dy24;
u16 s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15;
u16 s16,s17,s18,s19,s20,s21,s22,s23,s24,s25,s26,s27,s28,s29,s30,s31;
}h930_corner_t;
LOCAL_NOINLINE u1 h930_drain_one_corner(u16 any,u8 m3,u1 d25,u1 dtp,h930_corner_t cv){
if(!nz16_u1(any)){return 0u;}
u16 dy0=H7_S3B.ly0,dy1=H7_S3B.ly1,dy2=H7_S3B.ly2,dy3=H7_S3B.ly3,dy4=H7_S3B.ly4,dy5=H7_S3B.ly5;
u16 dy6=cv.dy6,dy7=cv.dy7,dy8=cv.dy8,dy9=cv.dy9,dy10=cv.dy10,dy11=cv.dy11,dy12=cv.dy12;
u16 dy13=H7_S3B.ly13,dy14=H7_S3B.ly14,dy15=H7_S3B.ly15,dy16=H7_S3B.ly16,dy17=H7_DR.ly17,dy18=H7_S3B.ly18;
u16 dy19=H7_S3B.ly19,dy20=H7_S3B.ly20,dy21=H7_S3B.ly21;
u16 dy22=cv.dy22,dy23=cv.dy23,dy24=cv.dy24;
u16 dd23=H7_DR.d23i,dpar=H7_S3B.lpar,dpl0=H7_DR.pl0,dflp=H7_DR.flpy;
u16 da0=H7_DR.la0,da1=H7_DR.la1,da2=H7_DR.la2,da3=H7_DR.la3,da4=H7_DR.la4,da5=H7_DR.la5,da6=H7_DR.la6,da7=H7_DR.la7,da8=H7_DR.la8;
u16 dc0=H7_DR.lc0,dc1=H7_DR.lc1,dc2=H7_DR.lc2,dvb3=H7_DR.vb3,dvb4=H7_DR.vb4,dvb5=H7_DR.vb5,dvb6=H7_DR.vb6,dvb7=H7_DR.vb7;
u16 s0=cv.s0,s1=cv.s1,s2=cv.s2,s3=cv.s3,s4=cv.s4,s5=cv.s5,s6=cv.s6,s7=cv.s7;
u16 s8=cv.s8,s9=cv.s9,s10=cv.s10,s11=cv.s11,s12=cv.s12,s13=cv.s13,s14=cv.s14,s15=cv.s15;
u16 s16=cv.s16,s17=cv.s17,s18=cv.s18,s19=cv.s19,s20=cv.s20,s21=cv.s21,s22=cv.s22,s23=cv.s23;
u16 s24=cv.s24,s25=cv.s25,s26=cv.s26,s27=cv.s27,s28=cv.s28,s29=cv.s29,s30=cv.s30,s31=cv.s31;
u8 bit_rem=0x0fu;
while((u1)(bit_rem&1u)){
u8 nib=(u8)(any&0xfu);
if(nz8_u1(nib)){
u8 ny0=(u8)dy0,ny1=(u8)dy1,ny2=(u8)dy2,ny3=(u8)dy3,ny4=(u8)dy4,ny5=(u8)dy5,ny6=(u8)dy6,ny7=(u8)dy7,ny8=(u8)dy8,ny9=(u8)dy9,ny10=(u8)dy10,ny11=(u8)dy11,ny12=(u8)dy12;
u8 ny13=(u8)dy13,ny14=(u8)dy14,ny15=(u8)dy15,ny16=(u8)dy16,ny17=(u8)dy17,ny18=(u8)dy18,ny19=(u8)dy19,ny20=(u8)dy20,ny21=(u8)dy21,ny22=(u8)dy22,ny23=(u8)dy23,ny24=(u8)dy24;
u8 nd23=(u8)dd23,npar=(u8)dpar,npl0=(u8)dpl0,nflp=(u8)dflp;
u8 na0=(u8)da0,na1=(u8)da1,na2=(u8)da2,na3=(u8)da3,na4=(u8)da4,na5=(u8)da5,na6=(u8)da6,na7=(u8)da7,na8=(u8)da8;
u8 nc0=(u8)dc0,nc1=(u8)dc1,nc2=(u8)dc2,nvb3=(u8)dvb3,nvb4=(u8)dvb4,nvb5=(u8)dvb5,nvb6=(u8)dvb6,nvb7=(u8)dvb7;
u8 u0=(u8)s0,u1v=(u8)s1,u2=(u8)s2,u3=(u8)s3,u4=(u8)s4,u5=(u8)s5,u6=(u8)s6,u7=(u8)s7;
u8 u8v=(u8)s8,u9=(u8)s9,u10=(u8)s10,u11=(u8)s11,u12=(u8)s12,u13=(u8)s13,u14=(u8)s14,u15=(u8)s15;
u8 u16v=(u8)s16,u17=(u8)s17,u18=(u8)s18,u19=(u8)s19,u20=(u8)s20,u21=(u8)s21,u22=(u8)s22,u23=(u8)s23;
u8 u24=(u8)s24,u25=(u8)s25,u26=(u8)s26,u27=(u8)s27,u28=(u8)s28,u29=(u8)s29,u30=(u8)s30,u31=(u8)s31;
u8 sub_rem=0x0fu;
while((u1)(sub_rem&1u)){
if((u1)(nib&1u)){
u32 y25=pack32_u1((u1)(ny0&1u),(u1)(ny1&1u),(u1)(ny2&1u),(u1)(ny3&1u),(u1)(ny4&1u),(u1)(ny5&1u),(u1)(ny6&1u),(u1)(ny7&1u),(u1)(ny8&1u),(u1)(ny9&1u),(u1)(ny10&1u),(u1)(ny11&1u),(u1)(ny12&1u),(u1)(ny13&1u),(u1)(ny14&1u),(u1)(ny15&1u),(u1)(ny16&1u),(u1)(ny17&1u),(u1)(ny18&1u),(u1)(ny19&1u),(u1)(ny20&1u),(u1)(ny21&1u),(u1)(ny22&1u),(u1)(ny23&1u),(u1)(ny24&1u),0u,0u,0u,0u,0u,0u,0u);
u1 d23i=(u1)(nd23&1u),par=(u1)(npar&1u),pl0=(u1)(npl0&1u),flp=(u1)(nflp&1u);
u16 a0_v=(u16)(pack11_u1((u1)(na0&1u),(u1)(na1&1u),(u1)(na2&1u),(u1)(na3&1u),(u1)(na4&1u),(u1)(na5&1u),(u1)(na6&1u),(u1)(na7&1u),(u1)(na8&1u),0u,0u)&0x1ffu);
u8 cvt_v=(u8)((nc0&1u)|((nc1&1u)<<1u)|((nc2&1u)<<2u)|((nvb3&1u)<<3u)|((nvb4&1u)<<4u)|((nvb5&1u)<<5u)|((nvb6&1u)<<6u)|((nvb7&1u)<<7u));
u8 pl_v=(u8)(((u8)par<<1u)|(u8)pl0);
u8 qi_rem=0x0fu;u1 qi0=0u,qi1=0u;
while((u1)(qi_rem&1u)){
u1 b0=select1(qi1,select1(qi0,(u1)(u24&1u),(u1)(u16v&1u)),select1(qi0,(u1)(u8v&1u),(u1)(u0&1u)));
u1 b1=select1(qi1,select1(qi0,(u1)(u25&1u),(u1)(u17&1u)),select1(qi0,(u1)(u9&1u),(u1)(u1v&1u)));
u1 b2=select1(qi1,select1(qi0,(u1)(u26&1u),(u1)(u18&1u)),select1(qi0,(u1)(u10&1u),(u1)(u2&1u)));
u1 b3=select1(qi1,select1(qi0,(u1)(u27&1u),(u1)(u19&1u)),select1(qi0,(u1)(u11&1u),(u1)(u3&1u)));
u1 b4=select1(qi1,select1(qi0,(u1)(u28&1u),(u1)(u20&1u)),select1(qi0,(u1)(u12&1u),(u1)(u4&1u)));
u1 b5=select1(qi1,select1(qi0,(u1)(u29&1u),(u1)(u21&1u)),select1(qi0,(u1)(u13&1u),(u1)(u5&1u)));
u1 b6=select1(qi1,select1(qi0,(u1)(u30&1u),(u1)(u22&1u)),select1(qi0,(u1)(u14&1u),(u1)(u6&1u)));
u1 b7=select1(qi1,select1(qi0,(u1)(u31&1u),(u1)(u23&1u)),select1(qi0,(u1)(u15&1u),(u1)(u7&1u)));
u1 _has=o1(o1(o1(b0,b1),o1(b2,b3)),o1(o1(b4,b5),o1(b6,b7)));
while(_has){
u1 _p1=b0,_p2=o1(_p1,b1),_p3=o1(_p2,b2),_p4=o1(_p3,b3),_p5=o1(_p4,b4),_p6=o1(_p5,b5),_p7=o1(_p6,b6);
u1 _m2=not1(_p4);u1 _m1=o1(a1(not1(_p2),_p4),not1(_p6));
u1 _m0=o1(o1(a1(not1(_p1),b1),a1(not1(_p3),b3)),o1(a1(not1(_p5),b5),not1(_p7)));
b0=0u;b1=a1(b1,_p1);b2=a1(b2,_p2);b3=a1(b3,_p3);b4=a1(b4,_p4);b5=a1(b5,_p5);b6=a1(b6,_p6);b7=a1(b7,_p7);
_has=o1(o1(o1(b1,b2),o1(b3,b4)),o1(o1(b5,b6),b7));
u8 bm5=(u8)((u8)_m0|((u8)_m1<<1u)|((u8)_m2<<2u)|((u8)qi0<<3u)|((u8)qi1<<4u));
{
DEC_CAP_LFSR6(BM,return 1u);STAT_INC(s15_bm_checks);
u1 okC=0u,okF=0u;
RU4_CASC2_Y17_EVAL(y25,0u,bm5,par,flp,DEC_CAP_LFSR6(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);
if(okC){
DEC_CAP_LFSR5(D19,return 1u);
D19_YTW=y25;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;
D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|((u8)m3<<4u));
if(d19_recon_and_claw()){return 1u;}
}
if(okF){
DEC_CAP_LFSR5(D19,return 1u);
D19_YTW=x32(y25,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;
D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|((u8)m3<<4u));
if(d19_recon_and_claw()){return 1u;}
}
}
if(o1((u1)((y25>>11u)&1u),(u1)((y25>>12u)&1u))){
DEC_CAP_LFSR6(BM,return 1u);STAT_INC(s15_bm_checks);
u1 _b11=(u1)((y25>>11u)&1u),_b12=(u1)((y25>>12u)&1u);
u32 y25_17=(y25&0xffffe7ffu)|((u32)not1(_b11)<<11u)|((u32)x1(_b12,not1(_b11))<<12u);
u1 okC=0u,okF=0u;
RU4_CASC2_Y17_EVAL(y25_17,0u,bm5,par,flp,DEC_CAP_LFSR6(RU4S2,return 1u);STAT_INC(ru4_s2_checks),okC,okF);
if(okC){
DEC_CAP_LFSR5(D19,return 1u);
D19_YTW=y25_17;D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;
D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|((u8)d23i<<2u)|(1u<<3u)|((u8)m3<<4u));
if(d19_recon_and_claw()){return 1u;}
}
if(okF){
DEC_CAP_LFSR5(D19,return 1u);
D19_YTW=x32(y25_17,1u<<17u);D19_BM5=bm5;D19_PAR=par;D19_A0=a0_v;D19_CVT=cvt_v;D19_PL=pl_v;
D19_FID=(u8)((u8)dtp|((u8)d25<<1u)|(1u<<2u)|(1u<<3u)|((u8)m3<<4u));
if(d19_recon_and_claw()){return 1u;}
}
}
}
qi1=x1(qi1,qi0);qi0=not1(qi0);qi_rem>>=1u;
}
}
nib>>=1u;ny0>>=1u;ny1>>=1u;ny2>>=1u;ny3>>=1u;ny4>>=1u;ny5>>=1u;ny6>>=1u;ny7>>=1u;ny8>>=1u;ny9>>=1u;ny10>>=1u;ny11>>=1u;ny12>>=1u;
ny13>>=1u;ny14>>=1u;ny15>>=1u;ny16>>=1u;ny17>>=1u;ny18>>=1u;ny19>>=1u;ny20>>=1u;ny21>>=1u;ny22>>=1u;ny23>>=1u;ny24>>=1u;
nd23>>=1u;npar>>=1u;npl0>>=1u;nflp>>=1u;na0>>=1u;na1>>=1u;na2>>=1u;na3>>=1u;na4>>=1u;na5>>=1u;na6>>=1u;na7>>=1u;na8>>=1u;
nc0>>=1u;nc1>>=1u;nc2>>=1u;nvb3>>=1u;nvb4>>=1u;nvb5>>=1u;nvb6>>=1u;nvb7>>=1u;
u0>>=1u;u1v>>=1u;u2>>=1u;u3>>=1u;u4>>=1u;u5>>=1u;u6>>=1u;u7>>=1u;u8v>>=1u;u9>>=1u;u10>>=1u;u11>>=1u;u12>>=1u;u13>>=1u;u14>>=1u;u15>>=1u;
u16v>>=1u;u17>>=1u;u18>>=1u;u19>>=1u;u20>>=1u;u21>>=1u;u22>>=1u;u23>>=1u;u24>>=1u;u25>>=1u;u26>>=1u;u27>>=1u;u28>>=1u;u29>>=1u;u30>>=1u;u31>>=1u;
sub_rem>>=1u;
}
}
dy0>>=4u;dy1>>=4u;dy2>>=4u;dy3>>=4u;dy4>>=4u;dy5>>=4u;dy6>>=4u;dy7>>=4u;dy8>>=4u;dy9>>=4u;dy10>>=4u;dy11>>=4u;dy12>>=4u;
dy13>>=4u;dy14>>=4u;dy15>>=4u;dy16>>=4u;dy17>>=4u;dy18>>=4u;dy19>>=4u;dy20>>=4u;dy21>>=4u;dy22>>=4u;dy23>>=4u;dy24>>=4u;
dd23>>=4u;dpar>>=4u;dpl0>>=4u;dflp>>=4u;da0>>=4u;da1>>=4u;da2>>=4u;da3>>=4u;da4>>=4u;da5>>=4u;da6>>=4u;da7>>=4u;da8>>=4u;
dc0>>=4u;dc1>>=4u;dc2>>=4u;dvb3>>=4u;dvb4>>=4u;dvb5>>=4u;dvb6>>=4u;dvb7>>=4u;
s0>>=4u;s1>>=4u;s2>>=4u;s3>>=4u;s4>>=4u;s5>>=4u;s6>>=4u;s7>>=4u;s8>>=4u;s9>>=4u;s10>>=4u;s11>>=4u;s12>>=4u;s13>>=4u;s14>>=4u;s15>>=4u;
s16>>=4u;s17>>=4u;s18>>=4u;s19>>=4u;s20>>=4u;s21>>=4u;s22>>=4u;s23>>=4u;s24>>=4u;s25>>=4u;s26>>=4u;s27>>=4u;s28>>=4u;s29>>=4u;s30>>=4u;s31>>=4u;
any>>=4u;bit_rem>>=1u;
}
return 0u;
}
#define H7_SEL_OB6(M) select16(is_m2, select16(dtp, H7_S3B.ob5_##M, H7_S3B.ob4_##M), select16(is_m1, select16(dtp, H7_S3B.ob3_##M, H7_S3B.ob2_##M), select16(dtp, H7_S3B.ob1_##M, H7_S3B.ob0_##M)))
#define H7_SEL_OB2(M) select16(dtp, H7_S3B.ob1_##M, H7_S3B.ob0_##M)
LOCAL_NOINLINE_COLD u1 flush_h7_u16(void){
if(CNT_FL_H7>=H930_CAP_FL_H7){STAT_INC(cap_aborts);return 1u;}
CNT_FL_H7=add32(CNT_FL_H7,1u);STAT_INC(flushes_h7);
u8 sub=H7_SUB_CUR;
blk41x4_t T_BK0,T_BK1,T_BK2,T_BK3;u8 t_mask;
if(!((u1)((sub>>1u)&1u))){
if(!((u1)(sub&1u))){T_BK0=H7_0_BK0;T_BK1=H7_0_BK1;T_BK2=H7_0_BK2;T_BK3=H7_0_BK3;t_mask=H7_0_BK_MASK;H7_0_L1_B0=0u;H7_0_L1_B1=0u;H7_0_BK_MASK=0u;}
else{T_BK0=H7_1_BK0;T_BK1=H7_1_BK1;T_BK2=H7_1_BK2;T_BK3=H7_1_BK3;t_mask=H7_1_BK_MASK;H7_1_L1_B0=0u;H7_1_L1_B1=0u;H7_1_BK_MASK=0u;}
}else{
if(!((u1)(sub&1u))){T_BK0=H7_2_BK0;T_BK1=H7_2_BK1;T_BK2=H7_2_BK2;T_BK3=H7_2_BK3;t_mask=H7_2_BK_MASK;H7_2_L1_B0=0u;H7_2_L1_B1=0u;H7_2_BK_MASK=0u;}
else{T_BK0=H7_3_BK0;T_BK1=H7_3_BK1;T_BK2=H7_3_BK2;T_BK3=H7_3_BK3;t_mask=H7_3_BK_MASK;H7_3_L1_B0=0u;H7_3_L1_B1=0u;H7_3_BK_MASK=0u;}
}
u16 LY0=UNPACK_BKT16_LO(T,0u),LY1=UNPACK_BKT16_LO(T,1u),LY2=UNPACK_BKT16_LO(T,2u),LY3=UNPACK_BKT16_LO(T,3u);
u16 LY4=UNPACK_BKT16_LO(T,4u),LY5=UNPACK_BKT16_LO(T,5u),LY6=UNPACK_BKT16_LO(T,6u),LY7=UNPACK_BKT16_LO(T,7u);
u16 LY8=UNPACK_BKT16_LO(T,8u),LY9=UNPACK_BKT16_LO(T,9u),LY10=UNPACK_BKT16_LO(T,10u),LY11=UNPACK_BKT16_LO(T,11u);
u16 LY12=UNPACK_BKT16_LO(T,12u),LY13=UNPACK_BKT16_LO(T,13u),LY14=UNPACK_BKT16_LO(T,14u),LY15=UNPACK_BKT16_LO(T,15u);
u16 LY16=UNPACK_BKT16_LO(T,16u),LY17=UNPACK_BKT16_LO(T,17u),LY18=UNPACK_BKT16_LO(T,18u),LY19=UNPACK_BKT16_LO(T,19u);
u16 LY20=UNPACK_BKT16_LO(T,20u),LY21=UNPACK_BKT16_LO(T,21u),LY22=UNPACK_BKT16_LO(T,22u),LY23=UNPACK_BKT16_LO(T,23u);
u16 LY24=UNPACK_BKT16_LO(T,24u);
u16 LPAR=UNPACK_BKT16_LO(T,26u);
H7_DR.d23i=UNPACK_BKT16_LO(T,25u);H7_DR.pl0=UNPACK_BKT16_LO(T,27u);
H7_DR.la0=UNPACK_BKT16_LO(T,28u);H7_DR.la1=UNPACK_BKT16_LO(T,29u);H7_DR.la2=UNPACK_BKT16_LO(T,30u);H7_DR.la3=UNPACK_BKT16_LO(T,31u);
H7_DR.la4=UNPACK_BKT16_HI(T,0u);H7_DR.la5=UNPACK_BKT16_HI(T,1u);H7_DR.la6=UNPACK_BKT16_HI(T,2u);H7_DR.la7=UNPACK_BKT16_HI(T,3u);H7_DR.la8=UNPACK_BKT16_HI(T,4u);
H7_DR.lc0=UNPACK_BKT16_HI(T,5u);H7_DR.lc1=UNPACK_BKT16_HI(T,6u);H7_DR.lc2=UNPACK_BKT16_HI(T,7u);
u16 LVAL=a16(UNPACK_BKT16_V(T),expand_bk_mask4_to_16(t_mask));
H7_DR.flpy=UNPACK_BKT16_VB(T,1u);
u16 LMODE25=UNPACK_BKT16_VB(T,2u);
H7_DR.vb3=UNPACK_BKT16_VB(T,3u);H7_DR.vb4=UNPACK_BKT16_VB(T,4u);H7_DR.vb5=UNPACK_BKT16_VB(T,5u);H7_DR.vb6=UNPACK_BKT16_VB(T,6u);H7_DR.vb7=UNPACK_BKT16_VB(T,7u);
u16 m3_ok2=o16(o16(o16(LY7,LY8),o16(LY9,LY10)),o16(LY11,LY12));
u16 m3_ok1=o16(LY6,m3_ok2);
u16 m1_6=n16(LY6),b1=n16(LY6);
u16 m1_7=x16(LY7,b1);b1=a16(n16(LY7),b1);
u16 m1_8=x16(LY8,b1);b1=a16(n16(LY8),b1);
u16 m1_9=x16(LY9,b1);b1=a16(n16(LY9),b1);
u16 m1_10=x16(LY10,b1);b1=a16(n16(LY10),b1);
u16 m1_11=x16(LY11,b1);b1=a16(n16(LY11),b1);
u16 m1_12=x16(LY12,b1);
u16 m2_7=n16(LY7),b2=n16(LY7);
u16 m2_8=x16(LY8,b2);b2=a16(n16(LY8),b2);
u16 m2_9=x16(LY9,b2);b2=a16(n16(LY9),b2);
u16 m2_10=x16(LY10,b2);b2=a16(n16(LY10),b2);
u16 m2_11=x16(LY11,b2);b2=a16(n16(LY11),b2);
u16 m2_12=x16(LY12,b2);
#if H930_USE_D25
u16 d25_nocarry=n16(a16(a16(LY19,LY20),LY21));
u16 d25_ok=a16(n16(LMODE25),d25_nocarry);
u16 p19=n16(LY19),p20=x16(LY20,LY19),p21=x16(LY21,a16(LY19,LY20));
#else
(void)LMODE25;
#endif
u16 q22=n16(LY22),qb=n16(LY22);
u16 q23=x16(LY23,qb);qb=a16(n16(LY23),qb);
u16 q24=x16(LY24,qb);
H7_S3B.ly0=LY0;H7_S3B.ly1=LY1;H7_S3B.ly2=LY2;H7_S3B.ly3=LY3;H7_S3B.ly4=LY4;H7_S3B.ly5=LY5;
H7_S3B.ly6=LY6;H7_S3B.ly7=LY7;H7_S3B.ly8=LY8;H7_S3B.ly9=LY9;
H7_S3B.ly13=LY13;H7_S3B.ly14=LY14;H7_S3B.ly15=LY15;H7_S3B.ly16=LY16;H7_S3B.ly18=LY18;H7_S3B.ly24=LY24;H7_S3B.lpar=LPAR;
H7_DR.ly17=LY17;
#if H930_USE_D25
u16 val_passA_d25_0=a16(LVAL,n16(LMODE25));
u16 val_passA_d25_1=a16(LVAL,LMODE25);
u16 val_passB=a16(LVAL,d25_ok);
u8 pass_rem=3u;u1 is_passB=0u;
while((u1)(pass_rem&1u)){
u16 base_val=select16(is_passB,val_passB,LVAL);
if(nz16_u1(base_val)){
H7_S3B.ly19=select16(is_passB,p19,LY19);
H7_S3B.ly20=select16(is_passB,p20,LY20);
H7_S3B.ly21=select16(is_passB,p21,LY21);
#if H930_USE_6C_S3B
H7_S3B.lval=base_val;
h930_s3b_6c_eval(sub);
u8 m3_rem=7u;u8 m3=0u;
while((u1)(m3_rem&1u)){
u1 is_m1=(u1)(m3==1u),is_m2=(u1)(m3==2u);
u16 m3_mask=select16(is_m2,m3_ok2,select16(is_m1,m3_ok1,0xffffu));
u16 c6=select16(is_m1,m1_6,LY6);
u16 c7=select16(is_m2,m2_7,select16(is_m1,m1_7,LY7));
u16 c8=select16(is_m2,m2_8,select16(is_m1,m1_8,LY8));
u16 c9=select16(is_m2,m2_9,select16(is_m1,m1_9,LY9));
u16 c10=select16(is_m2,m2_10,select16(is_m1,m1_10,LY10));
u16 c11=select16(is_m2,m2_11,select16(is_m1,m1_11,LY11));
u16 c12=select16(is_m2,m2_12,select16(is_m1,m1_12,LY12));
u8 dtp_rem=3u;u1 dtp=0u;
while((u1)(dtp_rem&1u)){
u16 oa_raw=select16(is_m2,select16(dtp,H7_S3B.oa5,H7_S3B.oa4),
select16(is_m1,select16(dtp,H7_S3B.oa3,H7_S3B.oa2),
select16(dtp,H7_S3B.oa1,H7_S3B.oa0)));
u16 oa_c=a16(oa_raw,m3_mask);
h930_corner_t cv={
c6,c7,c8,c9,c10,c11,c12,select16(dtp,q22,LY22),select16(dtp,q23,LY23),select16(dtp,q24,LY24),
H7_SEL_OB6(0),H7_SEL_OB6(1),H7_SEL_OB6(2),H7_SEL_OB6(3),H7_SEL_OB6(4),H7_SEL_OB6(5),H7_SEL_OB6(6),H7_SEL_OB6(7),
H7_SEL_OB6(8),H7_SEL_OB6(9),H7_SEL_OB6(10),H7_SEL_OB6(11),H7_SEL_OB6(12),H7_SEL_OB6(13),H7_SEL_OB6(14),H7_SEL_OB6(15),
H7_SEL_OB6(16),H7_SEL_OB6(17),H7_SEL_OB6(18),H7_SEL_OB6(19),H7_SEL_OB6(20),H7_SEL_OB6(21),H7_SEL_OB6(22),H7_SEL_OB6(23),
H7_SEL_OB6(24),H7_SEL_OB6(25),H7_SEL_OB6(26),H7_SEL_OB6(27),H7_SEL_OB6(28),H7_SEL_OB6(29),H7_SEL_OB6(30),H7_SEL_OB6(31)
};
u8 d25_rem=3u;u1 d25p=0u;
while((u1)(d25_rem&1u)){
if(o1(not1(is_passB),not1(d25p))){
u16 any_c=select16(is_passB,oa_c,a16(oa_c,select16(d25p,val_passA_d25_1,val_passA_d25_0)));
if(h930_drain_one_corner(any_c,m3,o1(is_passB,d25p),dtp,cv)){return 1u;}
}
d25p=not1(d25p);d25_rem>>=1u;
}
dtp=not1(dtp);dtp_rem>>=1u;
}
m3=add8(m3,1u);m3_rem>>=1u;
}
#else
u8 m3_rem=7u;u8 m3=0u;
while((u1)(m3_rem&1u)){
u1 is_m1=(u1)(m3==1u),is_m2=(u1)(m3==2u);
u16 m3_mask=select16(is_m2,m3_ok2,select16(is_m1,m3_ok1,0xffffu));
u16 c_val=a16(base_val,m3_mask);
if(nz16_u1(c_val)){
u16 c6=select16(is_m1,m1_6,LY6);
u16 c7=select16(is_m2,m2_7,select16(is_m1,m1_7,LY7));
u16 c8=select16(is_m2,m2_8,select16(is_m1,m1_8,LY8));
u16 c9=select16(is_m2,m2_9,select16(is_m1,m1_9,LY9));
u16 c10=select16(is_m2,m2_10,select16(is_m1,m1_10,LY10));
u16 c11=select16(is_m2,m2_11,select16(is_m1,m1_11,LY11));
u16 c12=select16(is_m2,m2_12,select16(is_m1,m1_12,LY12));
H7_S3B.ly6=c6;H7_S3B.ly7=c7;H7_S3B.ly8=c8;H7_S3B.ly9=c9;H7_S3B.lval=c_val;
h930_s3b_2c_eval(sub);
u8 dtp_rem=3u;u1 dtp=0u;
while((u1)(dtp_rem&1u)){
u16 oa_c=select16(dtp,H7_S3B.oa1,H7_S3B.oa0);
h930_corner_t cv={
c6,c7,c8,c9,c10,c11,c12,select16(dtp,q22,LY22),select16(dtp,q23,LY23),select16(dtp,q24,LY24),
H7_SEL_OB2(0),H7_SEL_OB2(1),H7_SEL_OB2(2),H7_SEL_OB2(3),H7_SEL_OB2(4),H7_SEL_OB2(5),H7_SEL_OB2(6),H7_SEL_OB2(7),
H7_SEL_OB2(8),H7_SEL_OB2(9),H7_SEL_OB2(10),H7_SEL_OB2(11),H7_SEL_OB2(12),H7_SEL_OB2(13),H7_SEL_OB2(14),H7_SEL_OB2(15),
H7_SEL_OB2(16),H7_SEL_OB2(17),H7_SEL_OB2(18),H7_SEL_OB2(19),H7_SEL_OB2(20),H7_SEL_OB2(21),H7_SEL_OB2(22),H7_SEL_OB2(23),
H7_SEL_OB2(24),H7_SEL_OB2(25),H7_SEL_OB2(26),H7_SEL_OB2(27),H7_SEL_OB2(28),H7_SEL_OB2(29),H7_SEL_OB2(30),H7_SEL_OB2(31)
};
u8 d25_rem=3u;u1 d25p=0u;
while((u1)(d25_rem&1u)){
if(o1(not1(is_passB),not1(d25p))){
u16 any_c=select16(is_passB,oa_c,a16(oa_c,select16(d25p,val_passA_d25_1,val_passA_d25_0)));
if(h930_drain_one_corner(any_c,m3,o1(is_passB,d25p),dtp,cv)){return 1u;}
}
d25p=not1(d25p);d25_rem>>=1u;
}
dtp=not1(dtp);dtp_rem>>=1u;
}
}
m3=add8(m3,1u);m3_rem>>=1u;
}
#endif
}
is_passB=not1(is_passB);pass_rem>>=1u;
}
#else
if(nz16_u1(LVAL)){
H7_S3B.ly19=LY19;H7_S3B.ly20=LY20;H7_S3B.ly21=LY21;
H7_S3B.lval=LVAL;
h930_s3b_6c_eval(sub);
u8 m3_rem=7u;u8 m3=0u;
while((u1)(m3_rem&1u)){
u1 is_m1=(u1)(m3==1u),is_m2=(u1)(m3==2u);
u16 m3_mask=select16(is_m2,m3_ok2,select16(is_m1,m3_ok1,0xffffu));
u16 c6=select16(is_m1,m1_6,LY6);
u16 c7=select16(is_m2,m2_7,select16(is_m1,m1_7,LY7));
u16 c8=select16(is_m2,m2_8,select16(is_m1,m1_8,LY8));
u16 c9=select16(is_m2,m2_9,select16(is_m1,m1_9,LY9));
u16 c10=select16(is_m2,m2_10,select16(is_m1,m1_10,LY10));
u16 c11=select16(is_m2,m2_11,select16(is_m1,m1_11,LY11));
u16 c12=select16(is_m2,m2_12,select16(is_m1,m1_12,LY12));
u8 dtp_rem=3u;u1 dtp=0u;
while((u1)(dtp_rem&1u)){
u16 oa_raw=select16(is_m2,select16(dtp,H7_S3B.oa5,H7_S3B.oa4),
select16(is_m1,select16(dtp,H7_S3B.oa3,H7_S3B.oa2),
select16(dtp,H7_S3B.oa1,H7_S3B.oa0)));
u16 oa_c=a16(oa_raw,m3_mask);
h930_corner_t cv={
c6,c7,c8,c9,c10,c11,c12,select16(dtp,q22,LY22),select16(dtp,q23,LY23),select16(dtp,q24,LY24),
H7_SEL_OB6(0),H7_SEL_OB6(1),H7_SEL_OB6(2),H7_SEL_OB6(3),H7_SEL_OB6(4),H7_SEL_OB6(5),H7_SEL_OB6(6),H7_SEL_OB6(7),
H7_SEL_OB6(8),H7_SEL_OB6(9),H7_SEL_OB6(10),H7_SEL_OB6(11),H7_SEL_OB6(12),H7_SEL_OB6(13),H7_SEL_OB6(14),H7_SEL_OB6(15),
H7_SEL_OB6(16),H7_SEL_OB6(17),H7_SEL_OB6(18),H7_SEL_OB6(19),H7_SEL_OB6(20),H7_SEL_OB6(21),H7_SEL_OB6(22),H7_SEL_OB6(23),
H7_SEL_OB6(24),H7_SEL_OB6(25),H7_SEL_OB6(26),H7_SEL_OB6(27),H7_SEL_OB6(28),H7_SEL_OB6(29),H7_SEL_OB6(30),H7_SEL_OB6(31)
};
if(h930_drain_one_corner(oa_c,m3,0u,dtp,cv)){return 1u;}
dtp=not1(dtp);dtp_rem>>=1u;
}
m3=add8(m3,1u);m3_rem>>=1u;
}
}
#endif
return 0u;
}
#undef H7_SEL_OB6
#undef H7_SEL_OB2
ALWAYS_INLINE void commit_h7_bank(blk41x4_t blk){
u8 sub=H7_SUB_CUR;
if(!((u1)((sub>>1u)&1u))){
if(!((u1)(sub&1u))){
if(!(H7_0_BK_MASK&1u)){H7_0_BK0=blk;}else if(!(H7_0_BK_MASK&2u)){H7_0_BK1=blk;}else if(!(H7_0_BK_MASK&4u)){H7_0_BK2=blk;}else{H7_0_BK3=blk;}
H7_0_BK_MASK=(u8)((H7_0_BK_MASK<<1u)|1u);
}else{
if(!(H7_1_BK_MASK&1u)){H7_1_BK0=blk;}else if(!(H7_1_BK_MASK&2u)){H7_1_BK1=blk;}else if(!(H7_1_BK_MASK&4u)){H7_1_BK2=blk;}else{H7_1_BK3=blk;}
H7_1_BK_MASK=(u8)((H7_1_BK_MASK<<1u)|1u);
}
}else{
if(!((u1)(sub&1u))){
if(!(H7_2_BK_MASK&1u)){H7_2_BK0=blk;}else if(!(H7_2_BK_MASK&2u)){H7_2_BK1=blk;}else if(!(H7_2_BK_MASK&4u)){H7_2_BK2=blk;}else{H7_2_BK3=blk;}
H7_2_BK_MASK=(u8)((H7_2_BK_MASK<<1u)|1u);
}else{
if(!(H7_3_BK_MASK&1u)){H7_3_BK0=blk;}else if(!(H7_3_BK_MASK&2u)){H7_3_BK1=blk;}else if(!(H7_3_BK_MASK&4u)){H7_3_BK2=blk;}else{H7_3_BK3=blk;}
H7_3_BK_MASK=(u8)((H7_3_BK_MASK<<1u)|1u);
}
}
}
LOCAL_NOINLINE u1 push_h7_raw(lane41_t lane){
u1 b22=(u1)((lane.lo>>22u)&1u);
u1 b23=(u1)((lane.lo>>23u)&1u);
if(!b22){
if(!b23){
if(!H7_0_L1_B1){if(!H7_0_L1_B0){H7_0_L1_P0=lane;H7_0_L1_B0=1u;}else{H7_0_L1_P1=lane;H7_0_L1_B0=0u;H7_0_L1_B1=1u;}}
else{if(!H7_0_L1_B0){H7_0_L1_P2=lane;H7_0_L1_B0=1u;}else{H7_0_L1_B0=0u;H7_0_L1_B1=0u;H7_SUB_CUR=0u;commit_h7_bank(blk41x4_mk4(H7_0_L1_P0,H7_0_L1_P1,H7_0_L1_P2,lane));if((u1)((H7_0_BK_MASK>>3u)&1u)){if(flush_h7_u16()){return 1u;}}}}
}else{
if(!H7_1_L1_B1){if(!H7_1_L1_B0){H7_1_L1_P0=lane;H7_1_L1_B0=1u;}else{H7_1_L1_P1=lane;H7_1_L1_B0=0u;H7_1_L1_B1=1u;}}
else{if(!H7_1_L1_B0){H7_1_L1_P2=lane;H7_1_L1_B0=1u;}else{H7_1_L1_B0=0u;H7_1_L1_B1=0u;H7_SUB_CUR=1u;commit_h7_bank(blk41x4_mk4(H7_1_L1_P0,H7_1_L1_P1,H7_1_L1_P2,lane));if((u1)((H7_1_BK_MASK>>3u)&1u)){if(flush_h7_u16()){return 1u;}}}}
}
}else{
if(!b23){
if(!H7_2_L1_B1){if(!H7_2_L1_B0){H7_2_L1_P0=lane;H7_2_L1_B0=1u;}else{H7_2_L1_P1=lane;H7_2_L1_B0=0u;H7_2_L1_B1=1u;}}
else{if(!H7_2_L1_B0){H7_2_L1_P2=lane;H7_2_L1_B0=1u;}else{H7_2_L1_B0=0u;H7_2_L1_B1=0u;H7_SUB_CUR=2u;commit_h7_bank(blk41x4_mk4(H7_2_L1_P0,H7_2_L1_P1,H7_2_L1_P2,lane));if((u1)((H7_2_BK_MASK>>3u)&1u)){if(flush_h7_u16()){return 1u;}}}}
}else{
if(!H7_3_L1_B1){if(!H7_3_L1_B0){H7_3_L1_P0=lane;H7_3_L1_B0=1u;}else{H7_3_L1_P1=lane;H7_3_L1_B0=0u;H7_3_L1_B1=1u;}}
else{if(!H7_3_L1_B0){H7_3_L1_P2=lane;H7_3_L1_B0=1u;}else{H7_3_L1_B0=0u;H7_3_L1_B1=0u;H7_SUB_CUR=3u;commit_h7_bank(blk41x4_mk4(H7_3_L1_P0,H7_3_L1_P1,H7_3_L1_P2,lane));if((u1)((H7_3_BK_MASK>>3u)&1u)){if(flush_h7_u16()){return 1u;}}}}
}
}
return 0u;
}
ALWAYS_INLINE u1 flush_partial_if_nonempty(void){
lane41_t lz=lane41_zero();
if(o1(H7_0_L1_B0,H7_0_L1_B1)){lane41_t w0=H7_0_L1_P0,w1=select_lane41(H7_0_L1_B1,H7_0_L1_P1,lz),w2=select_lane41(a1(H7_0_L1_B1,H7_0_L1_B0),H7_0_L1_P2,lz);H7_0_L1_B0=0u;H7_0_L1_B1=0u;H7_SUB_CUR=0u;commit_h7_bank(blk41x4_mk4(w0,w1,w2,lz));}
if(nz8_u1(H7_0_BK_MASK)){H7_SUB_CUR=0u;if(flush_h7_u16()){return 1u;}}
if(o1(H7_1_L1_B0,H7_1_L1_B1)){lane41_t w0=H7_1_L1_P0,w1=select_lane41(H7_1_L1_B1,H7_1_L1_P1,lz),w2=select_lane41(a1(H7_1_L1_B1,H7_1_L1_B0),H7_1_L1_P2,lz);H7_1_L1_B0=0u;H7_1_L1_B1=0u;H7_SUB_CUR=1u;commit_h7_bank(blk41x4_mk4(w0,w1,w2,lz));}
if(nz8_u1(H7_1_BK_MASK)){H7_SUB_CUR=1u;if(flush_h7_u16()){return 1u;}}
if(o1(H7_2_L1_B0,H7_2_L1_B1)){lane41_t w0=H7_2_L1_P0,w1=select_lane41(H7_2_L1_B1,H7_2_L1_P1,lz),w2=select_lane41(a1(H7_2_L1_B1,H7_2_L1_B0),H7_2_L1_P2,lz);H7_2_L1_B0=0u;H7_2_L1_B1=0u;H7_SUB_CUR=2u;commit_h7_bank(blk41x4_mk4(w0,w1,w2,lz));}
if(nz8_u1(H7_2_BK_MASK)){H7_SUB_CUR=2u;if(flush_h7_u16()){return 1u;}}
if(o1(H7_3_L1_B0,H7_3_L1_B1)){lane41_t w0=H7_3_L1_P0,w1=select_lane41(H7_3_L1_B1,H7_3_L1_P1,lz),w2=select_lane41(a1(H7_3_L1_B1,H7_3_L1_B0),H7_3_L1_P2,lz);H7_3_L1_B0=0u;H7_3_L1_B1=0u;H7_SUB_CUR=3u;commit_h7_bank(blk41x4_mk4(w0,w1,w2,lz));}
if(nz8_u1(H7_3_BK_MASK)){H7_SUB_CUR=3u;if(flush_h7_u16()){return 1u;}}
return 0u;
}
#define FA_BIT(A, B, C_IN, I, S_OUT, C_OUT) do { u1 _ai=(u1)(((A)>>(I))&1u), _bi=(u1)(((B)>>(I))&1u), _p=x1(_ai,_bi); (S_OUT)=x1(_p,(C_IN)); (C_OUT)=o1(a1(_ai,_bi),a1(_p,(C_IN))); } while (0)
#define FA_TOP(A, B, C_IN, I, S_OUT) do { u1 _ai=(u1)(((A)>>(I))&1u), _bi=(u1)(((B)>>(I))&1u); (S_OUT)=x1(x1(_ai,_bi),(C_IN)); } while (0)
#define ADD26_PACK(A, B, CIN, OUT_V) do { \
u1 _c=(CIN), _s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24,_s25; \
FA_BIT(A,B,_c,0u,_s0,_c);  FA_BIT(A,B,_c,1u,_s1,_c);  FA_BIT(A,B,_c,2u,_s2,_c);  FA_BIT(A,B,_c,3u,_s3,_c);  FA_BIT(A,B,_c,4u,_s4,_c); \
FA_BIT(A,B,_c,5u,_s5,_c);  FA_BIT(A,B,_c,6u,_s6,_c);  FA_BIT(A,B,_c,7u,_s7,_c);  FA_BIT(A,B,_c,8u,_s8,_c);  FA_BIT(A,B,_c,9u,_s9,_c); \
FA_BIT(A,B,_c,10u,_s10,_c); FA_BIT(A,B,_c,11u,_s11,_c); FA_BIT(A,B,_c,12u,_s12,_c); FA_BIT(A,B,_c,13u,_s13,_c); FA_BIT(A,B,_c,14u,_s14,_c); \
FA_BIT(A,B,_c,15u,_s15,_c); FA_BIT(A,B,_c,16u,_s16,_c); FA_BIT(A,B,_c,17u,_s17,_c); FA_BIT(A,B,_c,18u,_s18,_c); FA_BIT(A,B,_c,19u,_s19,_c); \
FA_BIT(A,B,_c,20u,_s20,_c); FA_BIT(A,B,_c,21u,_s21,_c); FA_BIT(A,B,_c,22u,_s22,_c); FA_BIT(A,B,_c,23u,_s23,_c); FA_BIT(A,B,_c,24u,_s24,_c); \
FA_TOP(A,B,_c,25u,_s25); \
(OUT_V)=pack32_u1(_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24,_s25,0u,0u,0u,0u,0u,0u); \
} while (0)
#define ADD25_PACK(A, B, CIN, OUT_V) do { \
u1 _c=(CIN), _s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24; \
FA_BIT(A,B,_c,0u,_s0,_c);  FA_BIT(A,B,_c,1u,_s1,_c);  FA_BIT(A,B,_c,2u,_s2,_c);  FA_BIT(A,B,_c,3u,_s3,_c);  FA_BIT(A,B,_c,4u,_s4,_c); \
FA_BIT(A,B,_c,5u,_s5,_c);  FA_BIT(A,B,_c,6u,_s6,_c);  FA_BIT(A,B,_c,7u,_s7,_c);  FA_BIT(A,B,_c,8u,_s8,_c);  FA_BIT(A,B,_c,9u,_s9,_c); \
FA_BIT(A,B,_c,10u,_s10,_c); FA_BIT(A,B,_c,11u,_s11,_c); FA_BIT(A,B,_c,12u,_s12,_c); FA_BIT(A,B,_c,13u,_s13,_c); FA_BIT(A,B,_c,14u,_s14,_c); \
FA_BIT(A,B,_c,15u,_s15,_c); FA_BIT(A,B,_c,16u,_s16,_c); FA_BIT(A,B,_c,17u,_s17,_c); FA_BIT(A,B,_c,18u,_s18,_c); FA_BIT(A,B,_c,19u,_s19,_c); \
FA_BIT(A,B,_c,20u,_s20,_c); FA_BIT(A,B,_c,21u,_s21,_c); FA_BIT(A,B,_c,22u,_s22,_c); FA_BIT(A,B,_c,23u,_s23,_c); \
FA_TOP(A,B,_c,24u,_s24); \
(OUT_V)=pack32_u1(_s0,_s1,_s2,_s3,_s4,_s5,_s6,_s7,_s8,_s9,_s10,_s11,_s12,_s13,_s14,_s15,_s16,_s17,_s18,_s19,_s20,_s21,_s22,_s23,_s24,0u,0u,0u,0u,0u,0u,0u); \
} while (0)
LOCAL_NOINLINE u1 push_bb6_univ_branchless(u32 a0s0,u32 c01,u32 ca1,u32 c45,u16 idx9){
u32 e0s0=add32(a0s0,CV_CUR.ce0);u32 s0a=S0_c(a0s0),s1e=S1_c(e0s0);u32 mja0=x32(a32(a0s0,c01),ca1);u32 che0=x32(a32(e0s0,c45),CV_CUR.cv5);
u32 base=sub32(add32(add32(CUR_CV_CX0_F0,mja0),che0),a0s0);u1 am=(u1)((a0s0>>30u)&1u),em=(u1)((e0s0>>30u)&1u);
u1 _bx0=x1((u1)(base&1u),(u1)(s0a&1u)),_cb1=o1(a1((u1)(base&1u),(u1)(s0a&1u)),a1((u1)(s1e&1u),_bx0));
u1 _bx1=x1((u1)((base>>1u)&1u),(u1)((s0a>>1u)&1u)),_sb1=x1(_bx1,(u1)((s1e>>1u)&1u)),_cb2=o1(a1((u1)((base>>1u)&1u),(u1)((s0a>>1u)&1u)),a1((u1)((s1e>>1u)&1u),_bx1));
u1 _bx2=x1((u1)((base>>2u)&1u),(u1)((s0a>>2u)&1u)),_sb2=x1(_bx2,(u1)((s1e>>2u)&1u)),_cb3=o1(a1((u1)((base>>2u)&1u),(u1)((s0a>>2u)&1u)),a1((u1)((s1e>>2u)&1u),_bx2));
u1 _bx3=x1((u1)((base>>3u)&1u),(u1)((s0a>>3u)&1u)),_sb3=x1(_bx3,(u1)((s1e>>3u)&1u)),_cb4=o1(a1((u1)((base>>3u)&1u),(u1)((s0a>>3u)&1u)),a1((u1)((s1e>>3u)&1u),_bx3));
u1 _bx4=x1((u1)((base>>4u)&1u),(u1)((s0a>>4u)&1u)),_sb4=x1(_bx4,(u1)((s1e>>4u)&1u)),_cb5=o1(a1((u1)((base>>4u)&1u),(u1)((s0a>>4u)&1u)),a1((u1)((s1e>>4u)&1u),_bx4));
u1 _rc=a1(_sb1,_cb1);u1 _p2=x1(_sb2,_cb2);_rc=o1(a1(_sb2,_cb2),a1(_p2,_rc));u1 _p3=x1(_sb3,_cb3);_rc=o1(a1(_sb3,_cb3),a1(_p3,_rc));
u1 _p4=x1(_sb4,_cb4);_rc=o1(a1(_sb4,_cb4),a1(_p4,_rc));
u1 b5=(u1)((base>>5u)&1u),a5=(u1)((s0a>>5u)&1u),e5=(u1)((s1e>>5u)&1u);
u1 ba5x=x1(b5,a5),ba5g=a1(b5,a5);
u1 par=x1(x1(ba5x,e5),x1(_cb5,_rc));u1 _pa_m=a1(par,not1(am)),_pe_m=a1(par,not1(em));
u1 e5_p=x1(e5,par),cb6=o1(ba5g,a1(e5_p,ba5x)),s5_0=x1(ba5x,e5_p),rc6=o1(a1(_cb5,_rc),a1(s5_0,x1(_cb5,_rc)));
u32 sA6=s0a>>6u,sE6=s1e>>6u;
u1 sA9=x1((u1)((sA6>>3u)&1u),_pa_m),sA18=x1((u1)((sA6>>12u)&1u),_pa_m),sA29=x1((u1)((sA6>>23u)&1u),_pa_m);
sA6=(sA6&0xff3fe7f3u)|((u32)x1((u1)((sA6>>2u)&1u),par)<<2u)|((u32)sA9<<3u)|((u32)x1((u1)((sA6>>11u)&1u),par)<<11u)|((u32)sA18<<12u)|((u32)x1((u1)((sA6>>22u)&1u),par)<<22u)|((u32)sA29<<23u);
u1 sE6b=x1((u1)(sE6&1u),_pe_m),sE20=x1((u1)((sE6>>14u)&1u),_pe_m),sE25=x1((u1)((sE6>>19u)&1u),_pe_m);
sE6=(sE6&0xfff39ffeu)|(u32)sE6b|((u32)x1((u1)((sE6>>13u)&1u),par)<<13u)|((u32)sE20<<14u)|((u32)x1((u1)((sE6>>18u)&1u),par)<<18u)|((u32)sE25<<19u);
u32 _tA6,XvA6_raw,_tB6;ADD26_PACK(base>>6u,sA6,cb6,_tA6);ADD26_PACK(_tA6,sE6,rc6,XvA6_raw);
u32 d_BA6=1u|((u32)sE6b<<1u)|((u32)sE6b<<2u)|((u32)not1(sE6b)<<3u)
|((u32)sA9<<4u)|((u32)sA9<<5u)|((u32)sA9<<6u)|((u32)sA9<<7u)|((u32)sA9<<8u)|((u32)sA9<<9u)|((u32)sA9<<10u)|((u32)sA9<<11u)|((u32)not1(sA9)<<12u)
|((u32)sA18<<13u)|((u32)not1(sA18)<<14u)
|((u32)sE20<<15u)|((u32)sE20<<16u)|((u32)sE20<<17u)|((u32)sE20<<18u)|((u32)not1(sE20)<<19u)
|((u32)sE25<<20u)|((u32)sE25<<21u)|((u32)sE25<<22u)|((u32)not1(sE25)<<23u)
|((u32)sA29<<24u)|((u32)sA29<<25u);
ADD25_PACK(XvA6_raw>>1u,d_BA6>>1u,(u1)(XvA6_raw&1u),_tB6);
u32 XvB6_raw=(u32)not1((u1)(XvA6_raw&1u))|(_tB6<<1u);
u1 pf30=a1(par,CUR_CV_FLIP30),a30_r=(u1)((XvA6_raw>>24u)&1u),b30_r=(u1)((XvB6_raw>>24u)&1u);
u32 yA25=(XvA6_raw&0x00ffffffu)|((u32)x1(a30_r,pf30)<<24u);
u32 yB25=(XvB6_raw&0x00ffffffu)|((u32)x1(b30_r,pf30)<<24u);
u8 pl_rem=3u;u1 pl0=0u;
while((u1)(pl_rem&1u)){
u32 y_cur=select32(pl0,yB25,yA25);
u1 y17=(u1)((y_cur>>17u)&1u);
u8 d23_rem=3u;u1 d23i=0u;
while((u1)(d23_rem&1u)){
if(o1(not1(d23i),not1(y17))){
u32 y_d=y_cur;
if(d23i){y_d=a32(sub32(y_cur,1u<<17u),0x1ffffffu);}
u1 flp=a1(not1(d23i),y17);
#if H930_USE_D25
u1 need_c=a1(a1((u1)((y_d>>19u)&1u),(u1)((y_d>>20u)&1u)),(u1)((y_d>>21u)&1u));
u8 c_rem=3u;u1 m25=0u;
while((u1)(c_rem&1u)){
if(o1(not1(m25),need_c)){
u32 y_p=y_d;
if(m25){y_p=a32(add32(y_d,1u<<19u),0x1ffffffu);}
if(push_h7_raw(pack_lane41_h7(y_p,d23i,par,pl0,idx9,BATCH_SLOT,flp,m25))){return 1u;}
}
m25=not1(m25);c_rem>>=1u;
}
#else
if(push_h7_raw(pack_lane41_h7(y_d,d23i,par,pl0,idx9,BATCH_SLOT,flp,0u))){return 1u;}
#endif
}
d23i=not1(d23i);d23_rem>>=1u;
}
pl0=not1(pl0);pl_rem>>=1u;
}
return 0u;
}
LOCAL_NOINLINE u1 push_s1_10a_all8(u32 c01,u32 ca1,u32 c45){
for(u8 bi=0u;bi<8u;bi=add8(bi,1u)){
u64 bm;u1 b0=(u1)(bi&1u),b1=(u1)((bi>>1u)&1u),b2=(u1)((bi>>2u)&1u);
if(!b2){
if(!b1){if(!b0){bm=S1_OUT_0;}else{bm=S1_OUT_1;}}
else{if(!b0){bm=S1_OUT_2;}else{bm=S1_OUT_3;}}
}else{
if(!b1){if(!b0){bm=S1_OUT_4;}else{bm=S1_OUT_5;}}
else{if(!b0){bm=S1_OUT_6;}else{bm=S1_OUT_7;}}
}
for(u8 yb=0u;yb<8u;yb=add8(yb,1u)){
u8 wb=(u8)bm;bm>>=8u;
while(nz8_u1(wb)){
u8 ln=ctz8_u1(wb);wb=a8(wb,sub8(wb,1u));
DEC_CAP_LFSR5(PUSH,return 1u);STAT_INC(s1_pushes);
u16 idx9=(u16)(((u16)bi<<6u)|((u16)yb<<3u)|(u16)ln);
u32 pw0=pat_wire_10a_p(idx9,0u);
if(push_bb6_univ_branchless(sub32(CV_CUR.c9,pw0),c01,ca1,c45,idx9)){return 1u;}
{u1 _bd=0u;GET_CV_DONE(BATCH_SLOT,_bd);if(_bd){return 0u;}}
}
}
}
return 0u;
}
NOINLINE void v86_startup_init(void){
S1_W14=s1_c(V86_CORE_W14);S1_W15=s1_c(V86_CORE_W15);
C_BASE=sub32(sub32(add32(sub32(sub32(V86_CORE_E9,V86_CORE_A5),V86_CORE_A5),S0_c(V86_CORE_A4)),S1_c(V86_CORE_E8)),0x12835b01u);
E7_BASE=sub32(sub32(V86_CORE_A7,S0_c(V86_CORE_A6)),maj32_c(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));C_E6_BASE=sub32(V86_CORE_A6,S0_c(V86_CORE_A5));
C_W11=sub32(sub32(sub32(sub32(V86_CORE_E11,V86_CORE_A7),S1_c(V86_CORE_E10)),ch32_c(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);
CA3_BASE=sub32(C_W11,E7_BASE);C18_BASE=add32(s1_c(V86_CORE_G16),CA3_BASE);C_KP_BASE=sub32(sub32(sub32(V86_CORE_E10,V86_CORE_A6),S1_c(V86_CORE_E9)),0x243185beu);
C_G17=sub32(V86_CORE_G17,S1_W15);CONST_C9=add32(sub32(V86_CORE_G16,S1_W14),0x428a2f98u);CONST_CX0=sub32(sub32(0x71374491u,C_BASE),V86_F0_TWIN_0);
CONST_IVE_K38=add32((u32)IV_256.w2,0x81c2c92eu);CONST_IVA_K38=add32((u32)IV_256.w0,0x81c2c92eu);
u64 m0=0ULL,m1=0ULL,m2=0ULL,m3=0ULL,m4=0ULL,m5=0ULL;
for(u32 ln=0u;ln<64u;ln=add32(ln,1u)){
if(!((ln>>0u)&1u)){m0|=(1ULL<<ln);}
if(!((ln>>1u)&1u)){m1|=(1ULL<<ln);}
if(!((ln>>2u)&1u)){m2|=(1ULL<<ln);}
if(!((ln>>3u)&1u)){m3|=(1ULL<<ln);}
if(!((ln>>4u)&1u)){m4|=(1ULL<<ln);}
if(!((ln>>5u)&1u)){m5|=(1ULL<<ln);}
}
NL64_0=m0;NL64_1=m1;NL64_2=m2;NL64_3=m3;NL64_4=m4;NL64_5=m5;
}
NOINLINE int v86_run_online_window(void){
STOP_IS_FOUND=0u;CNT_S1_SLW=0u;CNT_FL_H7=0u;CNT_S3_KP=0u;CNT_F10_HIT=0u;CNT_S18_CHK=0u;CNT_G1=0u;
INIT_LFSR5(PUSH);INIT_LFSR6(BM);INIT_LFSR6(RU4S2);INIT_LFSR5(D19);INIT_LFSR5(F9);INIT_LFSR5(CLAW);
INIT_LFSR6(FIN25);INIT_LFSR6(FIN29);INIT_LFSR5(S2Y);
INIT_LFSR5(F10PRE);INIT_LFSR5(S3LANE);INIT_LFSR5(S3MASK);
#ifdef V86_ENABLE_STATS
G_STATS=(v86_stats_t){0};
#endif
H7_SUB_CUR=0u;S2C_CUR_DONE=0u;
H7_0_L1_B0=0u;H7_0_L1_B1=0u;H7_0_BK_MASK=0u;
H7_1_L1_B0=0u;H7_1_L1_B1=0u;H7_1_BK_MASK=0u;
H7_2_L1_B0=0u;H7_2_L1_B1=0u;H7_2_BK_MASK=0u;
H7_3_L1_B0=0u;H7_3_L1_B1=0u;H7_3_BK_MASK=0u;
BATCH_SLOT=0u;u256_t b0_lo,b0_hi;independent_uniform_random256(&b0_lo);independent_uniform_random256(&b0_hi);
init_b0_prefix15_reg(b0_lo,b0_hi);
W15_BASE=(u32)(b0_hi.w3>>32u);CUR_CVI=0u;
for(u32 batch=0u;batch<(V86_W_CV_WIN>>8u);batch=add32(batch,1u)){
u32 base_cvi=batch<<8u;BATCH_BASE_CVI=base_cvi;
for(u16 slot16=0u;slot16<256u;slot16=add16(slot16,1u)){
u8 slot=(u8)slot16;
BATCH_SLOT=slot;u32 cvi=base_cvi|(u32)slot;u32 w15=add32(W15_BASE,cvi);u256_t cvw=compress39_b0_w15_reg(w15);
CV_CUR.cv0=(u32)cvw.w0;CV_CUR.cv1=(u32)(cvw.w0>>32u);CV_CUR.cv2=(u32)cvw.w1;CV_B0_CUR.cv3=(u32)(cvw.w1>>32u);
CV_CUR.cv4=(u32)cvw.w2;CV_CUR.cv5=(u32)(cvw.w2>>32u);CV_B0_CUR.cv6=(u32)cvw.w3;CV_B0_CUR.cv7=(u32)(cvw.w3>>32u);
u32 sm0=add32(S0_c(CV_CUR.cv0),maj32_c(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2));CV_CUR.ce0=sub32(CV_B0_CUR.cv3,sm0);
CV_CUR.c9=add32(add32(add32(add32(CONST_C9,CV_B0_CUR.cv7),S1_c(CV_CUR.cv4)),ch32_c(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6)),sm0);
CV_CUR.ch0=sub32(n32(CV_B0_CUR.cv6),0x71374490u);
CUR_CV_CX0_F0=add32(add32(CV_CUR.c9,CV_B0_CUR.cv6),CONST_CX0);CV_CUR.done=0u;CUR_CVI=cvi;STORE_CV_SLOT_CONST(slot,CV_CUR,CV_B0_CUR);
u32 c01=x32(CV_CUR.cv0,CV_CUR.cv1),ca1=a32(CV_CUR.cv0,CV_CUR.cv1),c45=x32(CV_CUR.cv4,CV_CUR.cv5);
CUR_CV_FLIP30=not1(x1((u1)((c01>>30u)&1u),(u1)((c45>>30u)&1u)));
u1 p10=a1(a1((u1)((CV_CUR.c9>>10u)&1u),(u1)((CV_CUR.c9>>11u)&1u)),(u1)((CV_CUR.c9>>12u)&1u));
u8 a10b=(u8)((CV_CUR.c9>>10u)&0xfu);
u1 a10e=(u1)(a10b==15u);u8 S10s=add8(a10b,(u8)((CV_CUR.ce0>>10u)&0xfu));
u1 p19_old=a1(a1((u1)((CV_CUR.c9>>19u)&1u),(u1)((CV_CUR.c9>>20u)&1u)),(u1)((CV_CUR.c9>>21u)&1u));
u16 Sh=add16((u16)((CV_CUR.c9>>19u)&0x7ffu),(u16)((CV_CUR.ce0>>19u)&0x7ffu));u8 lo6=(u8)(Sh&0x3fu),hi5=(u8)((Sh>>6u)&0x1fu);
u1 c1718=a1((u1)((CV_CUR.c9>>18u)&1u),(u1)((CV_CUR.c9>>17u)&1u));u1 pg_old=(u1)(lo6>=62u);u1 pg_10a=o1((u1)(lo6==63u),a1(c1718,(u1)(lo6==62u)));
u1 slw=o1(o1(p10,a10e),o1(a1(p19_old,c1718),pg_10a));
if(slw){
if(CNT_S1_SLW>=V86_CAP_S1_SLW){STAT_INC(cap_aborts);return V86_CAP_ABORT;}
CNT_S1_SLW=add32(CNT_S1_SLW,1u);STAT_INC(s1_slow);
s1_10a_d18_d17_u64_slow(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,p10,a10e,S10s,p19_old,pg_old,lo6,hi5);
}else{
s1_10a_d18_d17_u64_fast(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,S10s,hi5);
}
STAT_INC(cvs_run);
if(push_s1_10a_all8(c01,ca1,c45)){return(int)select32(STOP_IS_FOUND,(u32)V86_FOUND,(u32)V86_CAP_ABORT);}
}
if(flush_partial_if_nonempty()){return(int)select32(STOP_IS_FOUND,(u32)V86_FOUND,(u32)V86_CAP_ABORT);}
}
return V86_NOT_FOUND;
}
static void store_u32_be(uint8_t*dst,u32 v){
dst[0]=(uint8_t)(v>>24u);dst[1]=(uint8_t)(v>>16u);dst[2]=(uint8_t)(v>>8u);dst[3]=(uint8_t)(v);
}
static void store_u256_be(uint8_t*dst,u256_t w){
store_u32_be(dst+0,(u32)(w.w0));store_u32_be(dst+4,(u32)(w.w0>>32u));
store_u32_be(dst+8,(u32)(w.w1));store_u32_be(dst+12,(u32)(w.w1>>32u));
store_u32_be(dst+16,(u32)(w.w2));store_u32_be(dst+20,(u32)(w.w2>>32u));
store_u32_be(dst+24,(u32)(w.w3));store_u32_be(dst+28,(u32)(w.w3>>32u));
}
NOINLINE int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]){
v86_startup_init();u256_t win=u256_zero();
while(uorder256_lt(win,G_WIN_256)){
int rc=v86_run_online_window();
if(rc==V86_FOUND){
store_u256_be(out_m0+0,OUTBUF_0);store_u256_be(out_m0+32,OUTBUF_1);store_u256_be(out_m0+64,OUTBUF_2);store_u256_be(out_m0+96,OUTBUF_3);
store_u256_be(out_m1+0,OUTBUF_4);store_u256_be(out_m1+32,OUTBUF_5);store_u256_be(out_m1+64,OUTBUF_6);store_u256_be(out_m1+96,OUTBUF_7);
return V86_FOUND;
}
win=add256(win,1ULL);
}
return V86_NOT_FOUND;
}
#ifdef V86_ENABLE_STATS
NOINLINE void v86_get_stats(v86_stats_t*out){if(out){*out=G_STATS;}}
#endif
```
## Appendix B. Unified ELF Glue & Exhibited Control Circuits (`h930_appB.c`)
- Bytes: `1,164` | SHA-256: `39bb6134d77f91bbf022f03479cda492d53d6953e9bc7679a1bfd5177283c4e9` | `h930_ctrl_circuit_selftest()==0`.
```c
/* Appendix B: Unified ELF Glue & Control-Circuit Selftest (H930 Hit7_EL8SWAP) */
#include <stdint.h>
typedef uint64_t u64; typedef uint8_t u8;
extern u64 V86_ADV_MEM64[24];
extern int v86_find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]);
int find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]) { return v86_find_sha256_r39_collision(out_m0, out_m1); }
static inline uint8_t cfg_decision_cell_5g(uint8_t cur, uint8_t cond, uint8_t *t_en, uint8_t *f_en, uint8_t m_a, uint8_t m_b) {
 *t_en = (uint8_t)(cur & cond);
 *f_en = (uint8_t)(cur & (uint8_t)(cond ^ 1u));
 return (uint8_t)(m_a | m_b);
}
static inline uint8_t wemux_bit_3g(uint8_t we, uint8_t nw, uint8_t old) {
 return (uint8_t)((we & nw) | ((uint8_t)(we ^ 1u) & old));
}
int h930_ctrl_circuit_selftest(void) {
 uint8_t te = 0, fe = 0;
 for (uint8_t c = 0; c < 2u; c++) for (uint8_t b = 0; b < 2u; b++) {
  uint8_t j = cfg_decision_cell_5g(c, b, &te, &fe, te, fe);
  if (te != (uint8_t)(c & b) || fe != (uint8_t)(c & (uint8_t)(b ^ 1u))) return 1;
  if (wemux_bit_3g(c, b, (uint8_t)(b ^ 1u)) != (c ? b : (uint8_t)(b ^ 1u))) return 2;
  (void)j;
 }
 return (V86_ADV_MEM64[0] != 0ULL) ? 0 : 3;
}
```
## Appendix C. Exhibited Counter-Bounded `Hit7_EL8SWAP` Advice Discovery & Verifier (`h930_appC_compact.c`)
- Bytes: `28,136` | SHA-256: `2f9ecc8c16c6528a064619087fb2b123c5e950d2b1a2e5fbd8a8f3d0440bfc3b` | `p0_discover_advice_h930()` (`CAP_DISC_STEPS = (1ULL << 50)`, `CHG(sp, 1)` fuel counter) & `h930_verify_hit7_advice()==0`.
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
D*m=&DISC_MEM;cs_t*S=&m->u.cs;q4 tw=0,d9=m->xE[9]?m->dE[9]:0xf0efdfc0,x9=m->xE[9]?m->xE[9]:0x7f106040,d_=m->xE[9]?(m->dE[10]-HI-m->dS1[9]):0x3fb02000;
q4 ni=e7f(S,v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9],v[30],v[39],v[41],x9,rv2(v[7],v[6],d9,x9,d_),&tw,sp);
if(!ni)R 14;
q8 tf=fsc(S,v[2],v[6],ni,v[36],sp);if(!tf)R 15;
int sn=0;
F(fi,1024){CHG(sp,1);q4 f0=(0x76fa0003+((fi>>6)<<12)+((fi&63)<<6))&0x7fffffff;if(f0==v[36]){sn=1;G;}q8 sc=fsc(S,v[2],v[6],ni,f0,sp);if(sc>tf||(sc==tf&&f0<v[36]))R 16;}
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
if(disc_hit7_core_bounded(m,&sp)){F(q,24){CHG(&sp,1);VA[q]=m->adv[q];}if(!vrf(&sp))R 1;}lv--;dn=0;G;}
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
## Appendix N. Narrow-Op Lowering (`int1`/`int8`/`int16`)
Every narrow op masks/casts its result to `w` bits (`x1/a1/o1` mask `& 1u`; `u8/u16` cast to width `w`), bits `>=w` unread, executing the exact width-`w` circuit priced by `integer_caps_by_width`.
## Appendix P. Offline Memory Accesses to Width-64 Addressed Primitives
All offline memory accesses across exhibited Appendix C (`h930_appC_compact.c`, `<= 144 KiB` `.bss`, `ab = 15`, static max `<= 260 < 2,048` 4x-straddled word prims & `<= 3,000 < 8,192` non-mem ops per `CHG(sp, 1)`) and Appendix A startup are bounded at `addressed_memory_caps:store:64:ab=15` (`<= 2,048*(2^50+1,024)+2^15`) plus `256` output byte stores (`ab=59`).
