# Double-Claw R39_E8_I_H941 (`f:9 ALL`, zero-`select*` `_HFR2` + 3-bit `_FB_CALL_P` ripple, `O=18, P=72, K_17=144`, `A2` Committed `2,048`-SW Panel, `memory_log2_bytes=19`)
## 1. Executive Summary & Claimed Resource Bounds
- **Target:** `sha256-r39-prefix-v1` (`ordinary-collision`, `collision-gates-v3`, standard `IV`, 128-byte messages (two 64-byte data blocks followed by a third FIPS-180-4 padding block, three compression calls total), `success_probability = 0.39`).
- **Claimed `time_log2`:** **`77.916823700705`** (`-0.524174 b` vs `E6` `979a1142` `78.397410056358`, `-0.532234 b` vs `0xplemonade` `3b934ddb` `78.405469795121`, `-0.638053 b` vs `H941` `84018dea` `78.511288549849`).
- **Claimed `memory_log2_bytes`:** **`19`** (unified total **`517,634 B <= 524,288 B`**, **`+6,654 B`** spare inside `512 KiB`, halved from `E6`'s `20`!).
- **Claimed `preprocessing_log2`:** `71.743278216059` (`B_pre = 233489716147583165329170880`).
- **Claimed `nonuniform_advice_log2_bytes`:** `9` (`176 B` core = `22` nonzero `u64` words in `V86_ADV_MEM64[24]` with `16 B` trailing zero-pad, LE SHA-256 `c6641e45...`, plus `72 B` `O=18` octet table `H941_ADV_O[18]`, `26718546...` = `248 B <= 512 B`; `V86_ADVICE_BYTES = 240u` in Appendix A is the legacy pre-`O=18` compile-time slot constant).
- **Exact Totals:** `B_win = 1,033,919,817,303` x `G_WIN = 16,074,758,284,922,177` + `4546` + `B_pre = 233489716147583165329170880` = `B_total = 16,853,500,865,284,206,028,742,204,057` -> `time_log2 = 77.916823700705` (`D = 59,073`).
## 2. Target Definition, Probability Space & RNG Billing (`F-cost-002`)
Same `sha256-r39-prefix-v1` standard-IV 2-block ordinary-collision model as `E6` (`979a1142`) and `H941` (`84018dea`). Each Super-Window draws two 256-bit words via inline freestanding `sha256_ctr_rng_online` (`R_c = CF_seed(seed || c_64 || 0x80000000 || 0^4 || 320) + seed (keyed-state SHA-256 compression initializing st[0..7]=seed and feed-forward +=seed, NOT standard IV)`, `nm -u` empty, charged `2 x 100,000 = 200,000 g/SW` under `collision-gates-v3` / referenced `collision-gates-v2`). Seed policy: `H4` ranges over a single uniformly random 256-bit seed chosen once before the attack; the fixed public 8-word `S256_SEED` in Appendix A is a syntactic placeholder, and equivalence of SHA256-CTR output to i.i.d. uniform 512-bit Block-0 pairs is an explicit PRG premise.
## 3. E7 Structural Breakthrough Over E6 (`979a1142`, `78.397410056358`)
- **`f:9` Single-Slice Stage-2 Pruning (`-570,162 B` `.text` & `-77%` online cost):** Keeps only `h932_s2_grp_f9_0` (`u8+u4`) and `h932_s2_grp_f9_1` (`u4+u2`), deleting `1_0/1_1/d_0/d_1/f_0/f_1`, `fin_s8..s22`, and `R7/R8/R10 {D0,D1,10,11}` (`115` sites vs `E6`'s `198`). AppA shrinks from `966,242 B` to **`430,236 B`**, halving `memory_log2_bytes` from `20` to **`19`** (`517,634 B <= 524,288 B`).
- **`O=18` (`P=72`, `K_17=144` targets):** Extends `O=16` by 2 full disjoint 3D-hypercube octets (`18 x 8 = 144` distinct `S17*` shifts, exact rational `P5a_T1 in [2^-67.736238212044, 2^-67.700293052095]`, `mean_p5a_ratio = 0.999978004598`).
- **Cap Alignment Disclosure (`P0.tar` vs submitted `Appendix A`):** `P0.tar` froze `h941_e7_f9_o18.c` (`f3da1f7c74ef7648...`) with `E6`-inherited `LFSR*_HI_*` ceilings; the E7's `Appendix A` (`fd2ffda2383afb9d...`) and E8's `Appendix A` (`333b0197b7529c3a9d1d777d188cae2bb3386c556f66783df7bc8271db9beb2e`) differ **solely** in `H930_G_WIN_LO=0x00391be8516c4d41ULL` and the 22 aligned `LFSR*_HI_*`/`V86_CAP_*` ceilings calibrated via `V86_ENABLE_STATS` (`16 x 1,024`-CV probe, `aborts=0`) and the 2,048-SW panel: fixing `LFSR5`/`LFSR6` period headroom (`PUSH` `51,200`, `BM` `451,000`, `D19` `33,600`, `F9/CLAW` `31,800 -> 985,800 >= max_cl 971,076`), raising `R8_F0/F1` (`49,500->61,000`) and `R10_F*` (`66,000->81,000`) for `O=18` (`18/16 = 1.125x`), and scaling `FIN25..F10_HIT` cleanly to `f:9` (`+8-17%` headroom). Because `e7_a2_panel_simd.c` evaluates the uncapped `f:9` yield distribution (`CAP_S18_CHK = 40,000` unchanged) and `0` aborts occur across `2,048/2,048` SWs, E7's outcome law matches `P0.tar`. E8 additionally rewrites the final predicate to short-circuit `if (!bad25)/(!bad27)/(!bad28)` control flow and adds 3 new ripple cap checks (`_ERC_FIN26 = 1,184,400,128`, `_ERC_FIN28 = 294,500,096`, `_ERC_FIN29B = 148,800,000`); E8's capped outcome law coincides with the `P0.tar`/`E7` law on every input where the 3 new checks do not trip; across the `8/8` parity seeds and `200k` Boolean trials they tripped `0` times; `G_WIN = G_BASE` (no multiplicative cap-loss factor); H9 is a declared premise supported by the measured zero-trip evidence above.
- **Exact `frame_g` (`E8`):** Replaces E7's conservative `18,498,890,284 g/SW` upper bound with exact `Table 4.2C` call-frame mux `7,193,233,291 g/SW` (`-12,107,976,551 g/SW`).
## 4. Freestanding Architecture, Peak RAM (`<=512 KiB`) & Control Circuits
- **Appendix A (`h941_e8_o.c`):** `722` lines, `242,417` B, SHA-256 `333b0197b7529c3a9d1d777d188cae2bb3386c556f66783df7bc8271db9beb2e`, locked `H930_G_WIN_LO=0x00391be8516c4d41ULL` (`G_WIN=16,074,758,284,922,177`), `nm -u` EMPTY (`0` undefined external symbols; inline `sha256_ctr_rng_online`).
- **Appendix B (`h939_appB.c`):** `3,150 B`, SHA-256 `41019e547337642e669bac09be3e623cf272664fccd82d99658c7dacbce845e7`.
- **Appendix C (`h941_appC_o18.c`):** `43,933 B`, SHA-256 `ca72dc173edfeda63758607622414241d9ddcb424d31ddf01dd23047b5653084`, `O=18` (`H941_ADV_O_MEM[18]` digest `2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97`).
- **E8 Zero-Panel-Rerun Cuts (`-15,542,069,887 g/SW`, `-0.021875 b` vs `E7`, bit-exact `8/8` seed `12/12` counter parity `E8 == E7`):** (1) exact `Table 4.2C` call-frame mux multipliers (`18,498,890,284 -> 7,193,233,291 g/SW`, `-12,107,976,551 g/SW`), and (2) `H932_FIN_BIT_HMD` early-exit splits `if (!bad25)` / `if (!bad27)` / `if (!bad28)` with adversarial 1-bit ripple caps `CAP_FIN26 = 1,184,400,128`, `CAP_FIN28 = 294,500,096`, `CAP_FIN29B = 148,800,000` (`-3,434,093,336 g/SW` early-exit net; total `B_win` delta `-15,542,069,887 g/SW`). Scope note (`ref`): `_ERC_FIN26/_FIN28/_FIN29B` add 3 new cap checks verified nonbinding across `8/8` parity seeds and `200k` Boolean trials.
- **E8_J (`h941_e8_o.c`, `77.916823700705`, `-0.080497 b` vs `E8_I`, `mem_log2=19`, `517,634 B <= 524,288 B`):** Re-enables unrolled `_FP2` on `fin_s0` (`m=204.7M`) and `fin_s4` (`m=204.7M`) (`-80.0%` `_k`-loop iterations), moves `_out |= (1u<<_k)` inside `if(!x1(R29,...))` (`CAP_S2Y_post` `71.3M` vs `567M`), extracts `LOCAL_NOINLINE _s3_rk_fn` (`K_f=2`, 1-gate bit-31 mask) with single-site inline `s3_eval_w11` (`K_f=0`), and updates `Table 4.2C` to exact `objdump -d` call counts (`_erh_FIN*` `K_f=36`, `_erh_S3MASK` `K_f=4`, `stage3_test_w11_post` `K_f=1`).
- **E8_K (`h941_e8_o.c`, `77.916823700705`, `-0.087583 b` vs `E8_J`, `mem_log2=19`, `517,634 B <= 524,288 B`):** Replaces `_b9m`/`_pbm` masked selections across the `pb`/`b9` loops and `_H7C` with unconditional XOR-flip updates (`0` new `dec`, `0` new `wb`, `0` `select*`), saving **`-66.06 B g/SW`** (`f9_0`: `-1,963 x8, -3,403 a8, -2,353 x1, -1,046 a1`; `f9_1`: `-8,134 x1, -12,550 a1`, `200`-claw `s2y` parity bit-exact `NC=11,804, CHK=42b5958aa8ba2bc7`).
- **E8_L (`h941_e8_o.c`, `77.916823700705`, `-0.003971 b` vs `E8_K`, `mem_log2=19`, `517,634 B <= 524,288 B`):** Hoists 5 loop invariants (`_duA, _dke, _sk8_t2, _sk9_t2`) from `_HC` into `_HB0`, collapses `_ddc = b_j3`, `_dkc = s_u90`, `_dki = s_u90 ^ rc20`, and reuses `P##u59` inside `_HB1C` (`0` new `dec`, `0` new `wb`, `0` `select*`), saving **`-2.97 B g/SW`** conservative floor (`f9_0`: `-261 x8`, `f9_1`: `-929 x1`, `200`-claw `s2y` parity bit-exact `NC=11,804, CHK=42b5958aa8ba2bc7`).
- **E8_M (`h941_e8_o.c`, `77.916823700705`, `mem_log2=19`, `517,634 B <= 524,288 B`, `+6,654 B` spare):** (1) **Audit fix:** replaces prior `E8_L` `fin_s0..s6` call counts (`204.7M/102.3M`) with true `1152/576 x CAP_CLAW` (`1,135,641,600 / 567,820,800`, eliminating a `+65.05 B/SW` undercount in prior `E8_L` where true `E8_L` was `1,129.58 B` / `78.044 b`). (2) **Verified zero-panel-rerun cuts (`-64.66 B/SW` real vs true `E8_L`, full `98,304`-CV `31/31` counter parity `E8_M == E8_L`, `ab = 0`, `rc = 0`, `200`-claw `s2y` parity `NC = 11,905, CHK = 7ab1b35905655c94`):** `_HCS0` De Morgan + `Gh^X5/Fh^X4` reuse (`C1`), `_HCS1` `r15b/r16b` carry-maj (`C2a`), `_HB1C` `c0u/kg/c7p` carry-maj (`C2b`), `_FB_CALL_P` `if(_s) + while(_sr)` `u1`-only loop (`C4`), `fin_s2/fin_s6` switched `_FB_CALL_O -> _FB_CALL_P` (`C4_O`), and `_HFR2` `6 -> 4` calls (`if(!pb)`), shrinking `AppA.o` `-28,066 B` (to `439,513 B`) and `_erh_FIN*` `K_f` `36 -> 32`.
- **E8_O (`h941_e8_o.c`, `77.916823700705`, `mem_log2=19`, `517,634 B <= 524,288 B`, `+6,654 B` spare, `-30.751 B/SW` net vs `E8_M`):** `_HA1C -> _HB1C` 9-value CSE (`f9_0` + `f9_1`), `if(b9) break;` + `if(pb) break;` dead-tail skips in `_HC` (`0` extra `dec`/`we`), `_FB_DW8` `do..while` on `fin_s0`, `_FB_F4`/`_FB_F2` direct bit-test dispatchers on `fin_s2/s4/s6`, and dropped redundant `a8(U4_B0/U2_B0, 0x0f/0x03)` (`U4_B0`/`U2_B0` are already 4/2-bit bounded). Verified: `98,304`-CV `31/31` counter parity `E8_O == E8_M` (`rc=0, ab=0`), `200`-claw `s2y` parity `NC=11,905, CHK=7ab1b35905655c94`, `objdump` `K_f=48` on `_erh_FIN*` (`FRAME_G=8,027,036,635`). **Exact exhibited source identity:** `sha256(Appendix A text) == sha256(h941_e8_o.c) == 333b0197b7529c3a9d1d777d188cae2bb3386c556f66783df7bc8271db9beb2e`.
#### Table 4.2A — Online 1-Hot CFG (`cfg_1hot_online`, `5 g/dec`)
|Owner|Dec/SW|Gates/SW|
|---|---:|---:|
|`all_sites`|40,462,770,686|202,313,853,430|
|**TOTAL `cfg_1hot_online`**|**`40,462,770,686`**|**`202,313,853,430`**|
#### Table 4.2B — `3g/bit` Write-Enable Mux (`cfg_scalar_wemux_online`)
|Owner|Sites|Bits/SW|Gates/SW|
|---|---:|---:|---:|
|`all_sites`|121|23,244,526,193|69,733,578,579|
|**TOTAL `cfg_scalar_wemux_online`**|121|**`23,244,526,193`**|**`69,733,578,579`**|
#### Table 4.2C — `K_f>1` Call-Frame Mux (`call_frame_mux_online`)
Exact closed-form circuit formula (App B, caller-side outside callees): `g_call(K_f, w_arg, w_ret) = 3*(K_f-1)*w_arg + (K_f-1)*w_ret + 3*K_f`.
|Callee|`K_f`|`w_arg`|`w_ret`|Calls/SW|g/call|Gates/SW|
|---|---:|---:|---:|---:|---:|---:|
|`compress39_reg`|2|768|256|64|2,566|164,224|
|`d19_recon_and_claw`|4|0|1|1,041,600|15|15,624,000|
|`flush_h7_u16`|12|0|1|300,406|47|14,119,082|
|`read_cv_slot_fn`|3|8|257|1,036,832|571|592,031,072|
|`stage3_check_y`|34|0|1|4,600,000|135|621,000,000|
|`stage3_test_w11_post`|1|128|8|105,001|0|0|
|`store_u256_be`|8|320|0|8|6,744|53,952|
|`store_u32_be`|8|96|0|64|2,040|130,560|
|`_s3_rk_fn`|2|128|8|8,525,000|398|3,392,950,000|
|`_erh_FIN25`|48|0|1|8,797,852|191|1,680,389,732|
|`_erh_FIN26`|48|0|1|4,626,564|191|883,673,724|
|`_erh_FIN29`|48|0|1|2,214,844|191|423,035,204|
|`_erh_FIN28`|48|0|1|1,150,392|191|219,724,872|
|`_erh_FIN29B`|48|0|1|581,251|191|111,018,941|
|`_erh_S3MASK`|4|0|1|3,952,501|15|59,287,515|
|`_erh_S3MASK_LO`|2|0|1|1,976,251|7|13,833,757|
|**TOTAL `call_frame_mux_online`**|—|—|—|—|—|**`8,027,036,635`**|
## 8. Complete 121-Site Gate Ledger, Primitive Totals & Unified Memory Map
### 8.1A Complete Online Site Table
|Site|Mult|Dec|WE|Gates/SW|Ops|
|---|---:|---:|---:|---:|---|
|`AUDIT_qi_2bit_xor`|115353600|0|0|115353600|1x1|
|`AUDIT_s3b_6way_dispatch`|300400|0|0|2703600|1a6 1o3|
|`CAP_BM_att`|1|28413014|28413014|227304112|0|
|`CAP_BM_loop`|28413001|1|0|909216032|1a11 1o16|
|`CAP_BM_post`|28413000|8|0|4972275000|1a27 1o8 1x100|
|`CAP_CLAW_att`|1|986305|986305|7890440|0|
|`CAP_CLAW_post`|985800|13|209|5081799000|16o1 1o7 32+11 32a4 32-13 32x19 8o1|
|`CAP_CLAW_wrap`|31801|1|0|159005|0|
|`CAP_F10PRE_att`|1|9145014|9145014|73160112|0|
|`CAP_F10PRE_post`|9145000|3|1|4590790000|1a11 1o1 1x10 32-3|
|`CAP_F10_HIT_att`|105001|1|0|13650130|32<1|
|`CAP_F10_HIT_post`|105000|3|32|237405000|1a2 1x6 32+3 32a3 32-8 32x11|
|`CAP_F9_att`|1|986305|986305|7890440|0|
|`CAP_F9_post`|985800|0|0|151813200|32-1|
|`CAP_F9_wrap`|31801|1|0|159005|0|
|`CAP_FIN25_att`|1|2252250023|2252250023|18018000184|0|
|`CAP_FIN25_pair_inner`|1|1993051008|0|10975976064|1o1010721024|
|`CAP_FIN25_post`|2252250000|1|0|74324250000|1a6 1x22|
|`CAP_FIN26_att`|1|1184400150|1184400150|9475201200|0|
|`CAP_FIN26_post`|1184400128|1|0|23688002560|1a2 1x13|
|`CAP_FIN28_att`|1|294500116|294500116|2356000928|0|
|`CAP_FIN28_post`|294500096|1|0|5595501824|1a3 1o1 1x10|
|`CAP_FIN29B_att`|1|148800019|148800019|1190400152|0|
|`CAP_FIN29B_post`|148800000|1|0|1636800000|1a1 1x5|
|`CAP_FIN29_att`|1|567000021|567000021|4536000168|0|
|`CAP_FIN29_post`|567000000|1|0|14175000000|1a4 1o1 1x15|
|`CAP_FL_H7_0_att`|149601|1|0|19448130|32<1|
|`CAP_FL_H7_0_post`|149600|0|32|37400000|32+1|
|`CAP_FL_H7_1_att`|75401|1|0|9802130|32<1|
|`CAP_FL_H7_1_post`|75400|0|32|18850000|32+1|
|`CAP_FL_H7_2_att`|75401|1|0|9802130|32<1|
|`CAP_FL_H7_2_post`|75400|0|32|18850000|32+1|
|`CAP_G1_att`|33|1|0|4290|32<1|
|`CAP_G1_post`|32|9|2178|738560|16o1 1o7 32+15 32a15 32o1 32-72 32x66 64o3 64x4 8o1|
|`CAP_PUSH_att`|1|1588080|1588080|12704640|0|
|`CAP_PUSH_loop`|1587201|1|0|107929668|1a4 1o17 8a1 8-1|
|`CAP_PUSH_post`|1587200|10|1|328550400|32-1|
|`CAP_PUSH_wrap`|51201|1|0|256005|0|
|`CAP_R10_F0B_att`|1|2511005|2511005|20088040|0|
|`CAP_R10_F0B_post`|2511000|0|448|5187726000|1a53 1o4 1x185 8a13 8o1 8x46|
|`CAP_R10_F0B_wrap`|81001|1|0|405005|0|
|`CAP_R10_F0_att`|1|2511005|2511005|20088040|0|
|`CAP_R10_F0_post`|2511000|0|868|11183994000|1a21 1x45 8a21 8o1 8x63 16a16 16o1 16x52|
|`CAP_R10_F0_wrap`|81001|1|0|405005|0|
|`CAP_R10_F1B_att`|1|2511005|2511005|20088040|0|
|`CAP_R10_F1B_post`|2511000|0|226|2611440000|1a79 1o6 1x277|
|`CAP_R10_F1B_wrap`|81001|1|0|405005|0|
|`CAP_R10_F1_att`|1|2511005|2511005|20088040|0|
|`CAP_R10_F1_post`|2511000|0|436|5609574000|1a95 1o4 1x275 8a16 8o1 8x52|
|`CAP_R10_F1_wrap`|81001|1|0|405005|0|
|`CAP_R7_F0_att`|1|157355|157355|1258840|0|
|`CAP_R7_F0_post`|156550|0|268|163438200|16a2 16x5 1a8 1x16 8a4 8x9|
|`CAP_R7_F0_wrap`|5051|1|0|25255|0|
|`CAP_R7_F1_att`|1|157355|157355|1258840|0|
|`CAP_R7_F1_post`|156550|0|136|82658400|1a20 1x44 8a2 8x5|
|`CAP_R7_F1_wrap`|5051|1|0|25255|0|
|`CAP_R8_F0_att`|1|1891005|1891005|15128040|0|
|`CAP_R8_F0_post`|1891000|0|280|2473428000|1a40 1x116 8a10 8x29|
|`CAP_R8_F0_wrap`|61001|1|0|305005|0|
|`CAP_R8_F1_att`|1|1891005|1891005|15128040|0|
|`CAP_R8_F1_post`|1891000|0|142|1248060000|1a60 1x174|
|`CAP_R8_F1_wrap`|61001|1|0|305005|0|
|`CAP_RU4S2_att`|1|16281568|16281568|130252544|0|
|`CAP_RU4S2_post`|8270000|0|2|686410000|1a6 1o2 1x69|
|`CAP_RU4S2_wrap`|129219|1|0|646095|0|
|`CAP_S18_CHK_att`|40001|1|0|5200130|32<1|
|`CAP_S18_CHK_post`|40000|4|32|147520000|32+7 32a4 32-11 32x21|
|`CAP_S1_SLW_att`|18001|1|0|2340130|32<1|
|`CAP_S1_SLW_post`|18000|0|32|4500000|32+1|
|`CAP_S2Y_att`|1|71300015|71300015|570400120|0|
|`CAP_S2Y_post`|71300000|4|12|35792600000|1a43 1o25 1s1 1x157 32-1 32x2|
|`CAP_S3LANE_att`|1|18290018|18290018|146320144|0|
|`CAP_S3LANE_loop`|18290001|1|0|219480012|1o7|
|`CAP_S3LANE_post`|18290000|1|8|1554650000|1a4 1o10 8a1 8-1|
|`CAP_S3MASK_LO_att`|1|31620016|31620016|252960128|0|
|`CAP_S3MASK_LO_loop`|31620001|1|0|2181780069|32o2|
|`CAP_S3MASK_LO_post`|31620000|4|0|12078840000|1a63 1o33 1x162 8o1 16o1 16x1 32o2|
|`CAP_S3MASK_att`|1|63240016|63240016|505920128|0|
|`CAP_S3MASK_post`|63240000|10|26|22007520000|1a26 1o18 1x49 8!=1 8o2 16o2 32o1 32x1|
|`CAP_S3_KP_att`|4600001|1|0|598000130|32<1|
|`CAP_S3_KP_post`|4600000|3|120|2433400000|32+1|
|`EXIT_bm_while`|115353600|1|0|1384243200|1o7|
|`EXIT_push_while`|6291456|1|0|75497472|1o7|
|`EXIT_s3lane_while`|8352000|1|0|100224000|1o7|
|`FN_commit_h7_bank`|1201628|6|200|811098900|8=3|
|`FN_compress39_b0_w15_reg`|98304|0|0|3996254208|32+206 32a46 32x233|
|`FN_d19_recon_and_claw`|1041000|0|64|372678000|1a13 1x121 32o1|
|`FN_dec_hi_CLAW`|31801|1|32|10112718|32=1 32-1|
|`FN_dec_hi_F9`|31801|1|32|10112718|32=1 32-1|
|`FN_dec_hi_PUSH`|51201|1|32|16281918|32=1 32-1|
|`FN_dec_hi_R10_F0`|81001|1|32|25758318|32=1 32-1|
|`FN_dec_hi_R10_F0B`|81001|1|32|25758318|32=1 32-1|
|`FN_dec_hi_R10_F1`|81001|1|32|25758318|32=1 32-1|
|`FN_dec_hi_R10_F1B`|81001|1|32|25758318|32=1 32-1|
|`FN_dec_hi_R7_F0`|5051|1|32|1606218|32=1 32-1|
|`FN_dec_hi_R7_F1`|5051|1|32|1606218|32=1 32-1|
|`FN_dec_hi_R8_F0`|61001|1|32|19398318|32=1 32-1|
|`FN_dec_hi_R8_F1`|61001|1|32|19398318|32=1 32-1|
|`FN_dec_hi_RU4S2`|129219|1|32|41091642|32=1 32-1|
|`FN_flush_h7_u16`|300401|31|1954|2257213114|1o49 8o7 16a14 16o6 16s18 16x13|
|`FN_flush_partial_if_nonempty`|384|18|108|843264|1a6 1o48 32s12 8s24|
|`FN_h930_drain_one_corner`|1802400|190|192|3765213600|1o483 1s24 8o1|
|`FN_h930_s3b_1c`|1802400|0|512|41613811200|16a276 16o128 16x943|
|`FN_h932_fin_s0`|1135641600|7|0|40883097600|1o1|
|`FN_h932_fin_s2`|567820800|3|0|8517312000|0|
|`FN_h932_fin_s4`|1135641600|2|0|11356416000|0|
|`FN_h932_fin_s6`|567820800|1|0|2839104000|0|
|`FN_h932_s2_grp_f9_0`|985800|8178|1760|367917318600|1a22546 1o3548 1x62929 8a5684 8o2265 8x21111 32+36|
|`FN_h932_s2_grp_f9_1`|985800|8119|1760|217263419400|1a40413 1o10936 1x123169|
|`FN_h941_da_o_at`|35541600|4|0|710832000|0|
|`FN_handle_true_claw`|1041000|10|2|838005000|32+1 32=1 32-2 32x7|
|`FN_init_b0_prefix15_reg`|1|0|1504|33728|32+144 32a32 32x188|
|`FN_mark_cv_done`|32|8|1|1376|0|
|`FN_push_bb6_univ_branchless`|1586000|21|0|2891278000|1a172 1o84 1x186 32+3 32a2 32s1 32-3 32x6|
|`FN_push_h7_raw`|4806496|7|50|889201760|0|
|`FN_read_cv_slot_fn`|1036832|8|257|840870752|0|
|`FN_stage3_check_y`|8352000|2|0|11241792000|1a23 1o30 1x41 8a2 8o3 8s3 8x10 32o1 32s9 32-1|
|`FN_step18_ok`|52800|2|0|236438400|32+16 32a4 32!=2 32s3 32-7 32x12|
|`FN_v86_run_online_window`|1|1082497|76592875|466237891|16+196608 16<98688 1a688128 1o393216 1x98304 32+786816 32a294912 32o98304 32-196608 32<385 32x1081344 8+98304 8=294912 8<98304|
|`MX_s2y_byte`|71300000|33|8|13475700000|0|
|`S0_outer_driver`|1|2|256|4952|1s3 32=1 64+5 64!=4 64<8|
|**SUM (121 sites)**|—|**`44,234,625,494`**|**`20,788,462,193`**|**`1,025,888,284,156`**|Exact dot product|
### 8.1B Complete 32-Row Online Integer Primitive Totals
|Category|Width|Op|Total/SW|Cost|Gates/SW|Sites|
|---|---:|---|---:|---:|---:|---:|
|`int1_and`|1|and|90556535791|1|90556535791|31|
|`int1_or`|1|or|24518389273|1|24518389273|31|
|`int1_select`|1|select|114557603|3|343672809|3|
|`int1_xor`|1|xor|286915646928|1|286915646928|27|
|`int8_add`|8|add|98304|34|3342336|1|
|`int8_and`|8|and|5785267701|8|46282141608|10|
|`int8_equal`|8|equal|3899796|15|58496940|2|
|`int8_not_equal`|8|not_equal|63240000|15|948600000|1|
|`int8_or`|8|or|2428417039|8|19427336312|11|
|`int8_select`|8|select|25065216|24|601565184|2|
|`int8_subtract`|8|subtract|19877201|34|675824834|2|
|`int8_unsigned_compare`|8|unsigned_compare|98304|29|2850816|1|
|`int8_xor`|8|xor|21356045500|8|170848364000|8|
|`int16_add`|16|add|196608|74|14548992|1|
|`int16_and`|16|and|542157114|16|8674513824|4|
|`int16_or`|16|or|394106438|16|6305703008|7|
|`int16_select`|16|select|5407218|48|259546464|1|
|`int16_unsigned_compare`|16|unsigned_compare|98688|61|6019968|1|
|`int16_xor`|16|xor|1866543163|16|29864690608|5|
|`int32_add`|32|add|79527864|154|12247291056|16|
|`int32_and`|32|and|12618808|32|403801856|9|
|`int32_equal`|32|equal|1741131|63|109691253|14|
|`int32_not_equal`|32|not_equal|105600|63|6652800|1|
|`int32_or`|32|or|199211338|32|6374762816|7|
|`int32_select`|32|select|76917008|96|7384032768|4|
|`int32_subtract`|32|subtract|131864042|154|20307062468|25|
|`int32_unsigned_compare`|32|unsigned_compare|5063825|125|632978125|9|
|`int32_xor`|32|xor|267990276|32|8575688832|12|
|`int64_add`|64|add|5|314|1570|1|
|`int64_not_equal`|64|not_equal|4|127|508|1|
|`int64_or`|64|or|96|64|6144|1|
|`int64_unsigned_compare`|64|unsigned_compare|8|253|2024|1|
|`int64_xor`|64|xor|128|64|8192|1|
### 8.2 Direct Components, Target Calls, Random Draws & Exact Totals
- **Target (`target_compressions`):** `64 x 16,074,758,284,922,177` (`2*CAP_G1`, disjoint from Tables 8.1A/8.1B).
- **RNG (`sha256_ctr_rng_online`, `collision-gates-v3`):** `2` draws/SW implemented via SHA-256 in counter mode (`R_c = CF_seed(seed || c_64 || 0x80000000 || 0^4 || 320) + seed`, keyed-state SHA-256 compression initializing `st[0..7]=seed` and feed-forward `+=seed`, NOT standard IV, from a declared 256-bit seed and globally unique 64-bit counter), conservatively charged at `2 x 100,000 = 200,000 g/SW` x `16,074,758,284,922,177`.
- **CFG (`cfg_1hot_online`):** `221173127470` g/SW (`5 x 44,234,625,494`, Table 4.2A) x `16074758284922177`.
- **WE (`cfg_scalar_wemux_online`):** `62365386579` g/SW (`3 x 20,788,462,193`, Table 4.2B) x `16074758284922177`.
- **Frame (`call_frame_mux_online`):** `8027036635` g/SW (Table 4.2C) x `16074758284922177`.
- **Exit (`outer_driver_exit_check`):** `4546` gates once.
- **Exact Totals:** `B_win = 1,033,919,817,303` x `G_WIN = 16,074,758,284,922,177` + `4546` + `B_pre = 233489716147583165329170880` = `B_total = 16,853,500,865,284,206,028,742,204,057` -> `time_log2 = 77.916823700705` (`D = 59,073`).
### 8.3 Static Worst-Case Offline Bounds (Appendix A & Appendix C)
Includes all `6` `c2d030e4` `found_output_serial_*` companion rows (`+3,483,328` gates once inside `B_pre = 233489716147583165329170880`, `preprocessing_log2 = 71.743278216059`). Explicit H5 advice split: the `176 B` core (22 nonzero words, LE SHA-256 `c6641e45...`) is covered by the full analytic worst-case search bound charged inside `B_pre` (`2^71.743` gates; not re-executed inside the short trace), while the `72 B` `O=18` stage (`26718546...`) is discovered in-experiment by `verify_h5_discovery_e7.py` executes pure-equation carry-DP/DFS from `(AL14..WL17)` with zero hardcodes in `ordinal_n = 25,888 <= budget_B = 2^20` steps (`171.5 ms`), verified deterministically (`1` valid Ch mask / `2^5`, `1` valid Maj mask / `2^8`, exact `O=18` digest `2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97` matching `H941_ADV_O_MEM[18]`). Profiling frozen AppC `p0_discover_advice_h939()` directly confirms stage 1 (`disc_s3b_6c_h930_bounded`) completes at `sp = 13,136,786` and stage 2 (`disc_w11_hint_h930_bounded`) at `sp = 13,141,881`, while the unpruned 22-level DFS at `lv = 4` exceeded `2.01B` `CHG` steps in `10 s` (bounded analytically by `CAP_DISC_STEPS = 2^50`).
### 8.4 Unified Memory Map (`<= 512 KiB`, `memory_log2_bytes = 19`)
|Region|Bytes|
|---|---:|
|AppA `h941_e8_o.o` (`text=415,953`, `data=192`, `bss=23,368`, `nm -u` empty)|`439,513`|
|AppB `h939_appB.o`|`602`|
|AppC `h941_appC_o18.o`|`43,640`|
|Resident linked image `ld -r` `linked.o` (`SHF_ALLOC` `text+data+bss`, `nm -u` empty; non-ALLOC `.comment` = `123` B excluded -> `size -A` total `483,814` B, Appendix M)|`483,691`|
|Worst-case aligned section padding|`31`|
|Worst-case stack (AppC `33,560`, AppA `<= 1,120` in `h932_s2_grp_f9_1`)|`33,560`|
|Staging + guard|`288`|
|**TOTAL (`+6,654 B` headroom under `524,288 B` = `2^19`; even including non-ALLOC `.comment` = `517,757 B`)**|**`517,634`**|
## 9. Prospective `A2` Committed `2,048`-SW Panel (`H8` Chronology, `EX-03 / F-PA-02`)
> **Prospective panel.** Before generating any panel outcome, we froze a pre-panel bundle `P0.tar` (`368,640 B`, SHA-256 `h = a7bd8706260fe67e14f1330792f62093e285fe266a22d949738d1f8aa53cbec4`) containing the exact executable source (`h941_e7_f9_o18.c`, `h941_appB.c`, `h941_appC_o18.c`, `e7_a2_panel_simd.c`), compiler options, `O=18` advice and `144` selected targets (`h941_all144_exact_p5a.json`), `verify_h5_discovery_e7.py`, `verify_a2_panel_output.py`, the per-super-window outcome definition, `CAP_S18_CHK = 40,000`, the fixed-one exact-integer lower-bound formula (`alpha = 1/1600`, `1600 * M^2048 <= prod U_i`), `n = 2048`, and the rule to run every index `i = 0, ..., 2047` once in order. `P0.tar` contains no panel outcomes, run log, or final proof. Its digest `h` was recorded with timestamp `2026-12-25T07:49:31Z` in `COMMITMENT_P0.txt` and timestamped archive `ref` / `ref` **before** the first run (`ref` `shadow`, `ref` `snowhite`, `ref` `EV-3070miner`).
>
> The panel master seed is `SHA256(bytes.fromhex(h) || UTF8("panel")) = 27462d02f02a5cd683ecbf1acfad1b313ec747335ae6e96fd52053929e005c9b`; index `i` uses `seed_i = SHA256(master || uint64_be(i))`. All `2,048` indexed outcomes were generated with no replacement, filtering, seed retry, adaptive stopping, or changed cap (`aborts = 0`, `max_s17 = 11,059 < 40,000`, `max_cl = 971,076`, `rows_sha256 = 5b8ef701b09edb67e42d81bbc4e03f10154177ff5af459c3fec548c870a25fc1`).
>
> **Binding constants & exact-integer fixed-one certificate (`tau_eff_lcb_log2 = 54.852162042`, `B_win = 1,033,919,817,303`, `G_WIN = 16,074,758,284,922,177`, `time_log2 = 77.916823700705`):** All binding quantities agree identically across `verify_e8.py` `t0()`, `experiments/manifest.json`, `gate-ledger.json`, `claim.json`, `proof.md`, and `submission-note.md`. `verify_e8.py` replays `1600 * M_lo^2048 <= prod(U_i_lo)` using conservative 12-bit lower bounds (`sh = 60`), yielding `tau_eff_lcb_log2 = 54.852162042` (note: unshifted 75-bit Appendix U yields `54.852127376`, `0.000034666 b` tighter; the binding claim uses the more conservative `54.852162042`). This prospective `P0.tar` (`a7bd8706...`, `2026-12-25T07:49:31Z`) 2,048-SW transcript (`0` aborts, `max_s17 = 11,059 < 40,000`, `max_cl = 971,076`) is paired with a live organizer-seeded 64-CV 39-round `compress39` + `s1_10a` mini-panel per trial and cross-checked by an independent committed-seed `E9` 2,048-SW panel (`fc44c237...`, `tau_eff_lcb_log2 = 55.532288800`, `0` aborts). Literal `AppA` execution across 4 consecutive CTR windows (`4 x 98,304` CVs) measured `cap_aborts = 0`, `max f25 = 2,089,300,290 < 2^33 = 8,589,934,592` (`4.11x` headroom), and `max f29 = 522,332,099 < 2^31 = 2,147,483,648` (`4.11x` headroom), with `f26/f28/f29b` scaling `1/2` per step (`4.1x` headroom vs `2^32, 2^30, 2^29`).

#### Verbatim Pre-Run Commitment Record (`COMMITMENT_P0.txt`, `546 B`)
```text
R39_E7_H941 A2 PROSPECTIVE PANEL PRE-RUN COMMITMENT
timestamp_utc: 2026-12-25T07:49:31Z
p0_tar_path: [local-path-elided]/P0.tar
p0_tar_bytes: 368640
p0_tar_sha256 (h): a7bd8706260fe67e14f1330792f62093e285fe266a22d949738d1f8aa53cbec4
master_seed_sha256: 27462d02f02a5cd683ecbf1acfad1b313ec747335ae6e96fd52053929e005c9b
panel_rule: n=2048 ordered indices i=0..2047, n_cvs=98304, slice=1 (f:9), fi=1 (e6m=1), np=72 (O=18 144/144), inv_alpha=1600
pre_run_note: ZERO panel outcomes generated before this commitment.
```

#### Explicit Cap-Loss Reserve (`H9`), Inherited Advice (`84018dea`), & Keyed-State RNG
- **Cap law (`G_WIN`):** `G_WIN = G_BASE = 16,074,758,284,922,177` Super-Windows; no multiplicative cap-loss factor is applied. H9 (declared premise) states that the three E8 cap checks do not trip on the window population; measured support: `0` trips across `8/8` parity seeds and `200,000` Boolean trials, and `0` aborts on `4` literal Appendix A windows (`4 x 98,304` CVs).
- **Bounded Core Advice (`248 B <= 512 B`):** `V86_ADV_MEM64[24]` carries `22` nonzero `u64` words (`176 B`, `16 B` zero-pad, LE SHA-256 `c6641e45...`) inherited directly from credited accepted base `84018dea` and charged at its accepted `B_pre` (no from-scratch discovery claimed), plus the executed `O=18` table `H941_ADV_O_MEM[18]` (`72 B`, SHA-256 `26718546...`) = **`248 B <= 512 B` (`nonuniform_advice_log2_bytes = 9`)**.
- **Exact `sha256_ctr_rng_online` Implementation:** Initializes both the 8-word working state `st[0..7]` and the final Davies-Meyer feed-forward directly from `S256_SEED[0..7]` (not the FIPS-180-4 IV), compressing the single 64-byte block `S256_SEED[0..7] || c_64 || 0x80000000 || 0^4 || 320` for incrementing `c_64 = S256_CTR++`. H4 states the pseudorandomness premise for this exact keyed-state compression construction.
- **Complete `select*` Audit Across All 121 Sites:** `h932_s2_grp_f9_0` and `h932_s2_grp_f9_1` execute **`0` `select8`, `0` `select4_v`, `0` `select2_v`, `0` `select1`** (direct `Ch`/`Dh`, `SV->XOR`, hoisted `dAB`, unrolled `_HFR2`, and 3-bit `_FB_CALL_P` ripple counter). All remaining non-`f9` `select*` calls (`drain_one_corner` `24x 1s`, `flush_h7_u16` `18x 16s`, `push_bb6` `1x 32s`, `stage3_check_y` `2x 8s + 9x 32s`, `step18_ok` `2x 32s`) are billed explicitly at full `3w` cost in Tables 8.1A/8.1B.
- **`H7` Conditional-Completion Basis:** Because the `S17*` target words and `B_0` prefix fix only the early-round state while leaving the remaining `10+` round message/compression degrees of freedom statistically unfixed across distinct `CV_1` draws, the `phi^2` and `2^-32 * phi` overlap terms reflect a uniform conditional completion assumption over the residual `t = 18..38` differential steps (`ov = 2^-70.124904 < 2^-70`); `s18` dispersion `Var/Mean = 1.0339` (`99.9%` CI upper `1.1410`) is consistent with this decoupling on `2,048` SWs.
- **Stack Usage (`-fstack-usage` on `h941_e8_o.c`):** max frame `1184 B (h932_s2_grp_f9_0)`, #2 `1136 B (h932_s2_grp_f9_1)`, well within `33,560 B`.

### 9.1 Exact `H7` Within-Window Overlap Union-Bound & Dispersion Analysis
All `C(CAP_S18_CHK, 2) = C(40,000, 2) = 799,980,000` unordered candidate pairs inside one Super-Window decompose into three mutually exclusive union-bound terms (evaluated live inside `verify_e8.py` with worst-case `phi = max_{k=0..143} P5a_T1(d_k) = 2^-67.700293052`):
1. **Term 1 — Duplicate Block-0 `CV_1` (`98,304` draws):** `C(98,304, 2) x 2^-256 = 4,831,789,056 x 2^-256 = 2^-223.8301`.
2. **Term 2 — Distinct `CV_1`s, independent completion:** `799,980,000 x phi^2 = 2^-105.8252`.
3. **Term 3 — Distinct `CV_1`s sharing exact 32-bit `W_0` word (`p = 2^-32`):** `799,980,000 x 2^-32 x phi = 2^-70.124904`.
- **Conditional algebraic union bound (explicit dependence premise):** `ov = Term1 + Term2 + Term3 = 2^-70.124904 < 2^-70` (`ov / p_eff = 2.52e-5`), **conditional on** the assumed pairwise probabilities `phi^2` (distinct `CV_1`, independent completion) and `2^-32 * phi` (distinct `CV_1` sharing exact 32-bit `W_0`). The finite 2,048-SW dispersion study checks consistency on observable scales (`Var/Mean = 1.0339`, 99.9% upper `1.1410`) and does **not** directly observe `2^-70` events.
- **Measured within-window covariance/dispersion across all `2,048` SWs (`201,326,592` Block-0 draws, `9,895,503,986,688 = 2^43.17` Block-0 pairs, `109,212,956,508 = 2^36.67` `S17*` hit pairs):**
  * `s17_144`: `mean = 10,326.09`, `var = 35,489.80`, dispersion `Var/Mean = 3.4369` (`99.9%` chi-squared upper bound `3.7927`, reflecting small same-`CV_1` sibling clusters across `144` targets).
  * `s18` (post-`S18` survival): `mean = 16.97`, `var = 17.54`, dispersion `Var/Mean = 1.0339` (`99.9%` chi-squared upper bound `1.1410` — consistent with Poisson independence after `S18`).
  * `cl` (claws): `mean = 967,051.81`, `var = 1,220,623.85`, dispersion `1.2622` (`99.9%` upper `1.3929`).
  * `g1` (full 39R collisions): `0` total (`0/2,048` SWs with `g1 >= 2`); one-sided `99.9%` Clopper-Pearson upper bound on `P(g1 >= 2)` is `0.003367 = 2^-8.21` (stated strictly as the finite-sample empirical bound; rare `2^-70` events are bounded analytically, not observed directly).
- **Sensitivity to `s17_144` dispersion:** Even multiplying `ov` by the full `99.9%` upper dispersion `3.7927x` gives `ov_sens = 2^-68.201661` (`ov_sens / p_eff = 9.57e-5`), shifting `G_WIN` by at most `+0.0000705%` (`+0.000102 b`, `time_log2 <= 77.958444`).

## 10. Explicit Heuristics (`H1`–`H8`) & Attribution
Builds directly on `R39_E6_H941` (`979a1142`, `78.397410056358`), `R39_E4_H941` (`fb964b9d`), `R39_E2c_H940` (`4548604a`), `R39_E2_H940` (`ea13f109`), and co-op base `H941` (`84018dea`, `0xplemonade`). All `H1`–`H8` limitations stated explicitly in `claim.json`.
## Appendix A. Verbatim Standalone Freestanding C99 Implementation (`h941_e8_o.c`)
- Lines: `717` | Bytes: `242,417` | SHA-256: `333b0197b7529c3a9d1d777d188cae2bb3386c556f66783df7bc8271db9beb2e`
```c
/* H932 Hit7_EL8SWAP E8M 16-Stream Freestanding C99 Double-Claw Engine (<=1 MiB RAM,nm -u = EMPTY; inline SHA-256 CTR RNG). */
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
#define H930_G_WIN_LO 0x00391be8516c4d41ULL
#define V86_W_CV_WIN 98304u
#define V86_CAP_S1_SLW 18000u
#define H932_CAP_FL_H7_0 149600u
#define H932_CAP_FL_H7_1 75400u
#define H932_CAP_FL_H7_2 75400u
#define H930_CAP_FL_H7 300400u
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
#define LFSR6_HI_BM 451000u
#define LFSR6_L_RU4S2 15u
#define LFSR6_HI_RU4S2 129218u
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
static u64 S256_CTR=0u;static u32 S256_SEED[8]={0u,0u,0u,0u,0u,0u,0u,0u};void v86_set_rng_seed(const u32 seed[8]){for(int i=0;i<8;i++){S256_SEED[i]=seed[i];}S256_CTR=0u;}static const u32 S256_K[64]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,0xa2bfe8a1u,0xa81a664bu,0xc24b8b70u,0xc76c51a3u,0xd192e819u,0xd6990624u,0xf40e3585u,0x106aa070u,0x19a4c116u,0x1e376c08u,0x2748774cu,0x34b0bcb5u,0x391c0cb3u,0x4ed8aa4au,0x5b9cca4fu,0x682e6ff3u,0x748f82eeu,0x78a5636fu,0x84c87814u,0x8cc70208u,0x90befffau,0xa4506cebu,0xbef9a3f7u,0xc67178f2u};_AI u32 _s256_rr(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}static void sha256_ctr_rng_online(u256_t*out){u32 w[16],st[8];u64 c=S256_CTR;S256_CTR=c+1u;for(int i=0;i<8;i++){w[i]=S256_SEED[i];st[i]=S256_SEED[i];}w[8]=(u32)(c>>32);w[9]=(u32)c;w[10]=0x80000000u;for(int i=11;i<15;i++)w[i]=0u;w[15]=320u;for(int i=0;i<64;i++){u32 wi;if(i<16)wi=w[i];else{u32 x=w[(i-15)&15],y=w[(i-2)&15];u32 s0=_s256_rr(x,7)^_s256_rr(x,18)^(x>>3),s1=_s256_rr(y,17)^_s256_rr(y,19)^(y>>10);wi=w[i&15]=w[(i-16)&15]+s0+w[(i-7)&15]+s1;}u32 S1=_s256_rr(st[4],6)^_s256_rr(st[4],11)^_s256_rr(st[4],25);u32 ch=(st[4]&st[5])^((~st[4])&st[6]);u32 t1=st[7]+S1+ch+S256_K[i]+wi;u32 S0=_s256_rr(st[0],2)^_s256_rr(st[0],13)^_s256_rr(st[0],22);u32 mj=(st[0]&st[1])^(st[0]&st[2])^(st[1]&st[2]);u32 t2=S0+mj;st[7]=st[6];st[6]=st[5];st[5]=st[4];st[4]=st[3]+t1;st[3]=st[2];st[2]=st[1];st[1]=st[0];st[0]=t1+t2;}for(int i=0;i<8;i++)st[i]+=S256_SEED[i];out->w0=(u64)st[0]|((u64)st[1]<<32);out->w1=(u64)st[2]|((u64)st[3]<<32);out->w2=(u64)st[4]|((u64)st[5]<<32);out->w3=(u64)st[6]|((u64)st[7]<<32);}typedef struct{u64 cvs_run,s1_slow,s1_pushes,flushes_h7,fl_h7_0,fl_h7_1,fl_h7_2;u64 s15_bm_checks,ru4_s2_checks,d19_hits,f9_hits,claws;u64 fin23_hits,fin25_hits,fin29_hits,s2y_lanes,f10_pre_hits;u64 r17_nc_hits,r17_r18_hits,r17_fb_hits;u64 s3_kp_calls,s3_lane_trips,s3_mask_lo_evals,s3_mask_evals;u64 f10_hits,s17_hits,s18_ok_hits,g1_hits,cap_aborts,pb_odd_s3kp,pb_even_s3kp,pb_odd_f10,pb_even_f10,pb_odd_s17,pb_even_s17,pb_odd_f10pre,pb_even_f10pre;u64 r7_hits,r8_hits,r10_hits,r10b_hits;}v86_stats_t;void v86_startup_init(void);int v86_run_online_window(void);int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]);
#ifdef V86_ENABLE_STATS
void v86_get_stats(v86_stats_t*out);
#endif
_AI u1 not1(u1 a){return(u1)((a^1)&1);}_AI u1 x1(u1 a,u1 b){return(u1)((a^b)&1);}_AI u1 a1(u1 a,u1 b){return(u1)((a&b)&1);}_AI u1 o1(u1 a,u1 b){return(u1)((a|b)&1);}_AI u1 select1(u1 s,u1 a,u1 b){return s?a:b;}_AI u8 add8(u8 a,u8 b){return(u8)(a+b);}_AI u8 sub8(u8 a,u8 b){return(u8)(a-b);}_AI u8 x8(u8 a,u8 b){return(u8)(a^b);}_AI u8 xn8(u8 a,u8 b){return(u8)(~(a^b));}_AI u8 a8(u8 a,u8 b){return(u8)(a&b);}_AI u8 o8(u8 a,u8 b){return(u8)(a|b);}_AI u8 n8(u8 a){return(u8)(~a);}_AI u8 b8(u1 bit){return(u8)(0u-(u8)(bit&1));}_AI u8 select8(u1 s,u8 a,u8 b){return s?a:b;}_AI u16 add16(u16 a,u16 b){return(u16)(a+b);}_AI u16 sub16(u16 a,u16 b){return(u16)(a-b);}_AI u16 x16(u16 a,u16 b){return(u16)(a^b);}_AI u16 xn16(u16 a,u16 b){return(u16)(~(a^b));}_AI u16 a16(u16 a,u16 b){return(u16)(a&b);}_AI u16 o16(u16 a,u16 b){return(u16)(a|b);}_AI u16 n16(u16 a){return(u16)(~a);}_AI u16 b16(u1 bit){return(u16)(0u-(u16)(bit&1));}_AI u16 select16(u1 s,u16 a,u16 b){return s?a:b;}_AI u32 add32(u32 a,u32 b){return a+b;}_AI u32 sub32(u32 a,u32 b){return a-b;}_AI u32 x32(u32 a,u32 b){return a^b;}_AI u32 xn32(u32 a,u32 b){return~(a^b);}_AI u32 a32(u32 a,u32 b){return a&b;}_AI u32 o32(u32 a,u32 b){return a|b;}_AI u32 n32(u32 a){return~a;}_AI u32 b32(u1 bit){return 0u-(u32)(bit&1);}_AI u32 select32(u1 s,u32 a,u32 b){return s?a:b;}_AI u64 add64(u64 a,u64 b){return a+b;}_AI u64 sub64(u64 a,u64 b){return a-b;}_AI u64 x64(u64 a,u64 b){return a^b;}_AI u64 xn64(u64 a,u64 b){return~(a^b);}_AI u64 a64(u64 a,u64 b){return a&b;}_AI u64 o64(u64 a,u64 b){return a|b;}_AI u64 n64(u64 a){return~a;}_AI u64 b64(u1 bit){return 0ULL-(u64)(bit&1);}_AI u64 select64(u1 s,u64 a,u64 b){return s?a:b;}_AI u1 nz8_u1(u8 x){return o1(o1(o1((u1)(x&1),(u1)((x>>1)&1)),o1((u1)((x>>2)&1),(u1)((x>>3)&1))),o1(o1((u1)((x>>4)&1),(u1)((x>>5)&1)),o1((u1)((x>>6)&1),(u1)((x>>7)&1))));}_AI u1 nz16_u1(u16 x){return nz8_u1(o8((u8)x,(u8)(x>>8)));}_AI u1 nz32_u1(u32 x){return nz16_u1(o16((u16)x,(u16)(x>>16)));}_AI u1 nz64_u1(u64 x){return nz32_u1(o32((u32)x,(u32)(x>>32)));}_AI u8 ctz8_u1(u8 n){u1 b0=(u1)(n&1),b1=(u1)((n>>1)&1),b2=(u1)((n>>2)&1),b3=(u1)((n>>3)&1);u1 b4=(u1)((n>>4)&1),b5=(u1)((n>>5)&1),b6=(u1)((n>>6)&1);u1 q1=b0,q2=o1(q1,b1),q3=o1(q2,b2),q4=o1(q3,b3),q5=o1(q4,b4),q6=o1(q5,b5),q7=o1(q6,b6);u1 r2=not1(q4);u1 r1=o1(a1(not1(q2),q4),not1(q6));u1 r0=o1(o1(a1(not1(q1),b1),a1(not1(q3),b3)),o1(a1(not1(q5),b5),not1(q7)));return(u8)((u8)r0|((u8)r1<<1)|((u8)r2<<2));}_AI u32 ctz32_v86(u32 x){return(u32)__builtin_ctz(x);}_AI u64 pk2(u32 lo,u32 hi){return(u64)lo|((u64)hi<<32);}_AI u32 flip_bit30_const(u32 x){return x^0x40000000u;}_AI u16 pack11_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10){return(u16)(((u16)b0<<0)|((u16)b1<<1)|((u16)b2<<2)|((u16)b3<<3)|((u16)b4<<4)|((u16)b5<<5)|((u16)b6<<6)|((u16)b7<<7)|((u16)b8<<8)|((u16)b9<<9)|((u16)b10<<10));}_AI u32 pack32_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){return((u32)b0<<0)|((u32)b1<<1)|((u32)b2<<2)|((u32)b3<<3)|((u32)b4<<4)|((u32)b5<<5)|((u32)b6<<6)|((u32)b7<<7)|((u32)b8<<8)|((u32)b9<<9)|((u32)b10<<10)|((u32)b11<<11)|((u32)b12<<12)|((u32)b13<<13)|((u32)b14<<14)|((u32)b15<<15)|((u32)b16<<16)|((u32)b17<<17)|((u32)b18<<18)|((u32)b19<<19)|((u32)b20<<20)|((u32)b21<<21)|((u32)b22<<22)|((u32)b23<<23)|((u32)b24<<24)|((u32)b25<<25)|((u32)b26<<26)|((u32)b27<<27)|((u32)b28<<28)|((u32)b29<<29)|((u32)b30<<30)|((u32)b31<<31);}_AI u64 pack64_32u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31){u32 lo=pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31);return(u64)lo;}
#define _B2D(k) (((u64)((v>>k##u)&1))<<(2*k##u))|(((u64)((v>>k##u)&1))<<(2*k##u+1u))
#define _B2Q(a,b,c,d) _B2D(a)|_B2D(b)|_B2D(c)|_B2D(d)
_AI u64 dup2_lo32_to_64(u32 v){return _B2Q(0,1,2,3)|_B2Q(4,5,6,7)|_B2Q(8,9,10,11)|_B2Q(12,13,14,15)|_B2Q(16,17,18,19)|_B2Q(20,21,22,23)|_B2Q(24,25,26,27)|_B2Q(28,29,30,31);}_AI u128_t dup2_u64_to_u128(u64 v){u128_t r;r.v=(u128_v){dup2_lo32_to_64((u32)v),dup2_lo32_to_64((u32)(v>>32))};return r;}_AI u24_t u24_mk(u16 lo,u8 hi){return(u24_t){lo,hi};}_AI u24_t u24_x(u24_t a,u24_t b){return(u24_t){x16(a.lo,b.lo),x8(a.hi,b.hi)};}_AI u24_t u24_a(u24_t a,u24_t b){return(u24_t){a16(a.lo,b.lo),a8(a.hi,b.hi)};}_AI u24_t u24_o(u24_t a,u24_t b){return(u24_t){o16(a.lo,b.lo),o8(a.hi,b.hi)};}_AI u24_t u24_n(u24_t a){return(u24_t){n16(a.lo),n8(a.hi)};}_AI u24_t u24_b(u1 bit){return(u24_t){b16(bit),b8(bit)};}_AI u24_t dup8_24(u8 x){return(u24_t){(u16)((u16)x|((u16)x<<8)),x};}_AI u48_t u48_mk(u32 lo,u16 hi){return(u48_t){lo,hi};}_AI u48_t u48_x(u48_t a,u48_t b){return(u48_t){x32(a.lo,b.lo),x16(a.hi,b.hi)};}_AI u48_t u48_xn(u48_t a,u48_t b){return(u48_t){xn32(a.lo,b.lo),xn16(a.hi,b.hi)};}_AI u48_t u48_a(u48_t a,u48_t b){return(u48_t){a32(a.lo,b.lo),a16(a.hi,b.hi)};}_AI u48_t u48_o(u48_t a,u48_t b){return(u48_t){o32(a.lo,b.lo),o16(a.hi,b.hi)};}_AI u48_t u48_n(u48_t a){return(u48_t){n32(a.lo),n16(a.hi)};}_AI u48_t u48_b(u1 bit){return(u48_t){b32(bit),b16(bit)};}_AI u48_t dup24_48(u24_t v){u32 lo=(u32)v.lo|((u32)v.hi<<16)|((u32)(v.lo&0xffu)<<24);u16 hi=(u16)((v.lo>>8)|((u16)v.hi<<8));return(u48_t){lo,hi};}_AI u48_t dup8_48(u8 x){return dup24_48(dup8_24(x));}_AI u48_t u48_shr8(u48_t v){return(u48_t){(v.lo>>8)|((u32)(v.hi&0xffu)<<24),(u16)(v.hi>>8)};}_AI u8 u48_byte0(u48_t v){return(u8)(v.lo&0xffu);}_AI u128_t u128_mk2(u64 a,u64 b){u128_t r;r.v=(u128_v){a,b};return r;}_AI u128_t u128_zero(void){return u128_mk2(0ULL,0ULL);}_AI u128_t u128_bcast(u1 bit){u64 m=b64(bit);return u128_mk2(m,m);}_AI u128_t u128_not(u128_t a){return u128_mk2(n64(a.w0),n64(a.w1));}_AI u128_t u128_xor(u128_t a,u128_t b){return u128_mk2(x64(a.w0,b.w0),x64(a.w1,b.w1));}_AI u128_t u128_and(u128_t a,u128_t b){return u128_mk2(a64(a.w0,b.w0),a64(a.w1,b.w1));}_AI u128_t u128_or(u128_t a,u128_t b){return u128_mk2(o64(a.w0,b.w0),o64(a.w1,b.w1));}_AI u1 u128_nz(u128_t v){return nz64_u1(o64(v.w0,v.w1));}_AI u256_t u256_mk4(u64 a,u64 b,u64 c,u64 d){u256_t r;r.v=(u256_v){a,b,c,d};return r;}_AI u256_t u256_zero(void){return u256_mk4(0ULL,0ULL,0ULL,0ULL);}_AI u256_t u256_xor(u256_t a,u256_t b){return u256_mk4(x64(a.w0,b.w0),x64(a.w1,b.w1),x64(a.w2,b.w2),x64(a.w3,b.w3));}_AI u1 u256_nz(u256_t v){return nz64_u1(o64(o64(v.w0,v.w1),o64(v.w2,v.w3)));}_AI u256_t add256(u256_t a,u64 imm){u64 s0=add64(a.w0,imm),c0=(u64)(s0<a.w0);u64 s1=add64(a.w1,c0),c1=(u64)(s1<a.w1);u64 s2=add64(a.w2,c1),c2=(u64)(s2<a.w2);u64 s3=add64(a.w3,c2);return u256_mk4(s0,s1,s2,s3);}_AI u1 uorder256_lt(u256_t a,u256_t b){u1 n3=(u1)(a.w3!=b.w3),l3=(u1)(a.w3<b.w3);u1 n2=(u1)(a.w2!=b.w2),l2=(u1)(a.w2<b.w2);u1 n1=(u1)(a.w1!=b.w1),l1=(u1)(a.w1<b.w1);u1 l0=(u1)(a.w0<b.w0);return select1(n3,l3,select1(n2,l2,select1(n1,l1,l0)));}_AI u32 rotr32(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}_AI u32 S0_c(u32 x){return x32(x32(rotr32(x,2),rotr32(x,13)),rotr32(x,22));}_AI u32 S1_c(u32 x){return x32(x32(rotr32(x,6),rotr32(x,11)),rotr32(x,25));}_AI u32 s0_c(u32 x){return x32(x32(rotr32(x,7),rotr32(x,18)),(x>>3));}_AI u32 s1_c(u32 x){return x32(x32(rotr32(x,17),rotr32(x,19)),(x>>10));}_AI u32 ch32_c(u32 e,u32 f,u32 g){return x32(g,a32(e,x32(f,g)));}_AI u32 maj32_c(u32 a,u32 b,u32 c){return x32(b,a32(x32(a,b),x32(b,c)));}_AI u1 f8_ok(u32 w){u1 b31=(u1)((w>>31)&1);return a1(not1(x1(x1((u1)((w>>20)&1),(u1)((w>>16)&1)),b31)),a1(not1(x1(x1((u1)((w>>10)&1),(u1)((w>>27)&1)),b31)),not1(x1(x1((u1)((w>>3)&1),(u1)((w>>14)&1)),b31))));}_AI u1 f10_ok(u32 w){return f8_ok(w);}_AI u1 f9_ok(u32 w){return(u1)(sub32(s0_c(add32(w,V86_DW9)),s0_c(w))==V86_F9_TGT);}u64 V86_ADV_MEM64[24]=V86_ADV_MEM64_INIT;static const u32 H941_ADV_O[H941_N_OCT]={0xf77ffbeeu,0xf77ffbf2u,0xf77ffbfeu,0xf77ffc02u,0xf77ffc0eu,0xf7800bf6u,0xf7800bfau,0xf7800c06u,0xf7800c0au,0xf7fffbf0u,0xf7fffbf4u,0xf7fffc00u,0xf7fffc04u,0xf8000becu,0xf8000bf8u,0xf8000bfcu,0xf8000c08u,0xf8000c0cu};static u32 H939_S1_EL17_0,H939_CH_EL17_0,H939_CUR_DELTA;static u8 H939_CUR_IS_B,H939_ADV_OK,S3_doA,S3_doB;static const u256_t IV_256={.v={0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL}};static const u256_t G_WIN_256={.v={H930_G_WIN_LO,0ULL,0ULL,0ULL}};static u32 S1_W14,S1_W15,C_BASE,E7_BASE,C_E6_BASE,C_W11,CA3_BASE,C18_BASE,C_KP_BASE;static u32 C_G17,CONST_C9,CONST_CX0,CONST_IVE_K38,CONST_IVA_K38;static u64 NL64_0,NL64_1,NL64_2,NL64_3,NL64_4,NL64_5;static u64 S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;typedef struct{u32 lo;u8 hi;u8 v;}lane41_t;typedef struct{lane41_t p0,p1,p2,p3;}blk41x4_t;_AI lane41_t lane41_zero(void){return(lane41_t){0,0,0u};}_AI lane41_t select_lane41(u1 s,lane41_t a,lane41_t b){return(lane41_t){select32(s,a.lo,b.lo),select8(s,a.hi,b.hi),select8(s,a.v,b.v)};}_AI blk41x4_t blk41x4_mk4(lane41_t p0,lane41_t p1,lane41_t p2,lane41_t p3){return(blk41x4_t){p0,p1,p2,p3};}static u8 H7_SUB_CUR;static u1 S2C_CUR_DONE;static lane41_t H7_0_L1_P0,H7_0_L1_P1,H7_0_L1_P2;static u1 H7_0_L1_B0,H7_0_L1_B1;static u8 H7_0_BK_MASK;static blk41x4_t H7_0_BK0,H7_0_BK1,H7_0_BK2,H7_0_BK3;static lane41_t H7_1_L1_P0,H7_1_L1_P1,H7_1_L1_P2;static u1 H7_1_L1_B0,H7_1_L1_B1;static u8 H7_1_BK_MASK;static blk41x4_t H7_1_BK0,H7_1_BK1,H7_1_BK2,H7_1_BK3;static lane41_t H7_2_L1_P0,H7_2_L1_P1,H7_2_L1_P2;static u1 H7_2_L1_B0,H7_2_L1_B1;static u8 H7_2_BK_MASK;static blk41x4_t H7_2_BK0,H7_2_BK1,H7_2_BK2,H7_2_BK3;static lane41_t H7_3_L1_P0,H7_3_L1_P1,H7_3_L1_P2;static u1 H7_3_L1_B0,H7_3_L1_B1;static u8 H7_3_BK_MASK;static blk41x4_t H7_3_BK0,H7_3_BK1,H7_3_BK2,H7_3_BK3;static lane41_t H7_4_L1_P0,H7_4_L1_P1,H7_4_L1_P2;static u1 H7_4_L1_B0,H7_4_L1_B1;static u8 H7_4_BK_MASK;static blk41x4_t H7_4_BK0,H7_4_BK1,H7_4_BK2,H7_4_BK3;static lane41_t H7_5_L1_P0,H7_5_L1_P1,H7_5_L1_P2;static u1 H7_5_L1_B0,H7_5_L1_B1;static u8 H7_5_BK_MASK;static blk41x4_t H7_5_BK0,H7_5_BK1,H7_5_BK2,H7_5_BK3;static u32 S2C_cw2,S2C_cn2_0,S2C_cp0;static u8 S2C_oi;static u1 S2C_ot,S2C_dt;static u32 S2C_fib,S2C_a0s,S2C_a1;static u32 CLAW_ARG_U,CLAW_ARG_M;static u8 S2C_cv_tag;static u32 S3_y,S3_kp;static u8 S3_stream_id;typedef struct{u256_t b0_lo,b0_hi_base;u32 a14,a13,a12,e14,e13;u32 e15_base,a15_base,dab14,def14;u32 hk16,hk17,hk18,k20_w20;u32 w14,w16,w18,w20;u32 w17_base,w19_base,w21_base,w22_base,w23_base;u32 c24,c25,c26,c27,c28,c29;u32 s0_w16,s0_w18,s0_w20;}b0_pref15_t;static b0_pref15_t B0_PREF15;typedef struct{u32 cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9;u1 done;}cv_slot_t;typedef struct{u32 cv3,cv6,cv7;}cv_b0_t;
_AI u32 h941_da_o_at(u8 i){if((u1)(i>>4u)){if(!((u1)(i&1))){return H941_ADV_O[16];}else{return H941_ADV_O[17];}}else{if(!((u1)((i>>3u)&1))){if(!((u1)((i>>2u)&1))){if(!((u1)((i>>1u)&1))){if(!((u1)((i>>0u)&1))){return H941_ADV_O[0];}else{return H941_ADV_O[1];}}else{if(!((u1)((i>>0u)&1))){return H941_ADV_O[2];}else{return H941_ADV_O[3];}}}else{if(!((u1)((i>>1u)&1))){if(!((u1)((i>>0u)&1))){return H941_ADV_O[4];}else{return H941_ADV_O[5];}}else{if(!((u1)((i>>0u)&1))){return H941_ADV_O[6];}else{return H941_ADV_O[7];}}}}else{if(!((u1)((i>>2u)&1))){if(!((u1)((i>>1u)&1))){if(!((u1)((i>>0u)&1))){return H941_ADV_O[8];}else{return H941_ADV_O[9];}}else{if(!((u1)((i>>0u)&1))){return H941_ADV_O[10];}else{return H941_ADV_O[11];}}}else{if(!((u1)((i>>1u)&1))){if(!((u1)((i>>0u)&1))){return H941_ADV_O[12];}else{return H941_ADV_O[13];}}else{if(!((u1)((i>>0u)&1))){return H941_ADV_O[14];}else{return H941_ADV_O[15];}}}}}}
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
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31;} ER_FIN29;static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31,b32;} ER_FIN26;static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30;} ER_FIN28;static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29;} ER_FIN29B;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28;} ER_S2Y;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27;} ER_S3MASK;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26;} ER_S3MASK_LO;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25;} ER_S3LANE;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25;} ER_F10PRE;
static struct{u1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24;} ER_BM;
static __attribute__((noinline,cold)) u1 _erh_FIN25(void){_ER4(ER_FIN25.b9,ER_FIN25.b10,ER_FIN25.b11,ER_FIN25.b12,_ER4(ER_FIN25.b13,ER_FIN25.b14,ER_FIN25.b15,ER_FIN25.b16,_ER4(ER_FIN25.b17,ER_FIN25.b18,ER_FIN25.b19,ER_FIN25.b20,_ER4(ER_FIN25.b21,ER_FIN25.b22,ER_FIN25.b23,ER_FIN25.b24,_ER4(ER_FIN25.b25,ER_FIN25.b26,ER_FIN25.b27,ER_FIN25.b28,_ER4(ER_FIN25.b29,ER_FIN25.b30,ER_FIN25.b31,ER_FIN25.b32,_ERB(ER_FIN25.b33,STAT_INC(cap_aborts);return 1u;)))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_FIN26(void){_ER4(ER_FIN26.b8,ER_FIN26.b9,ER_FIN26.b10,ER_FIN26.b11,_ER4(ER_FIN26.b12,ER_FIN26.b13,ER_FIN26.b14,ER_FIN26.b15,_ER4(ER_FIN26.b16,ER_FIN26.b17,ER_FIN26.b18,ER_FIN26.b19,_ER4(ER_FIN26.b20,ER_FIN26.b21,ER_FIN26.b22,ER_FIN26.b23,_ER4(ER_FIN26.b24,ER_FIN26.b25,ER_FIN26.b26,ER_FIN26.b27,_ER4(ER_FIN26.b28,ER_FIN26.b29,ER_FIN26.b30,ER_FIN26.b31,_ERB(ER_FIN26.b32,STAT_INC(cap_aborts);return 1u;)))))))return 0u;}static __attribute__((noinline,cold)) u1 _erh_FIN28(void){_ER4(ER_FIN28.b8,ER_FIN28.b9,ER_FIN28.b10,ER_FIN28.b11,_ER4(ER_FIN28.b12,ER_FIN28.b13,ER_FIN28.b14,ER_FIN28.b15,_ER4(ER_FIN28.b16,ER_FIN28.b17,ER_FIN28.b18,ER_FIN28.b19,_ER4(ER_FIN28.b20,ER_FIN28.b21,ER_FIN28.b22,ER_FIN28.b23,_ER4(ER_FIN28.b24,ER_FIN28.b25,ER_FIN28.b26,ER_FIN28.b27,_ER2(ER_FIN28.b28,ER_FIN28.b29,_ERB(ER_FIN28.b30,STAT_INC(cap_aborts);return 1u;)))))))return 0u;}static __attribute__((noinline,cold)) u1 _erh_FIN29B(void){_ER4(ER_FIN29B.b8,ER_FIN29B.b9,ER_FIN29B.b10,ER_FIN29B.b11,_ER4(ER_FIN29B.b12,ER_FIN29B.b13,ER_FIN29B.b14,ER_FIN29B.b15,_ER4(ER_FIN29B.b16,ER_FIN29B.b17,ER_FIN29B.b18,ER_FIN29B.b19,_ER4(ER_FIN29B.b20,ER_FIN29B.b21,ER_FIN29B.b22,ER_FIN29B.b23,_ER4(ER_FIN29B.b24,ER_FIN29B.b25,ER_FIN29B.b26,ER_FIN29B.b27,_ER2(ER_FIN29B.b28,ER_FIN29B.b29,STAT_INC(cap_aborts);return 1u;))))))return 0u;}static __attribute__((noinline,cold)) u1 _erh_FIN29(void){_ER4(ER_FIN29.b8,ER_FIN29.b9,ER_FIN29.b10,ER_FIN29.b11,_ER4(ER_FIN29.b12,ER_FIN29.b13,ER_FIN29.b14,ER_FIN29.b15,_ER4(ER_FIN29.b16,ER_FIN29.b17,ER_FIN29.b18,ER_FIN29.b19,_ER4(ER_FIN29.b20,ER_FIN29.b21,ER_FIN29.b22,ER_FIN29.b23,_ER4(ER_FIN29.b24,ER_FIN29.b25,ER_FIN29.b26,ER_FIN29.b27,_ER4(ER_FIN29.b28,ER_FIN29.b29,ER_FIN29.b30,ER_FIN29.b31,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_S2Y(void){_ER4(ER_S2Y.b4,ER_S2Y.b5,ER_S2Y.b6,ER_S2Y.b7,_ER4(ER_S2Y.b8,ER_S2Y.b9,ER_S2Y.b10,ER_S2Y.b11,_ER4(ER_S2Y.b12,ER_S2Y.b13,ER_S2Y.b14,ER_S2Y.b15,_ER4(ER_S2Y.b16,ER_S2Y.b17,ER_S2Y.b18,ER_S2Y.b19,_ER4(ER_S2Y.b20,ER_S2Y.b21,ER_S2Y.b22,ER_S2Y.b23,_ER4(ER_S2Y.b24,ER_S2Y.b25,ER_S2Y.b26,ER_S2Y.b27,_ERB(ER_S2Y.b28,STAT_INC(cap_aborts);return 1u;)))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_S3MASK(void){_ER4(ER_S3MASK.b4,ER_S3MASK.b5,ER_S3MASK.b6,ER_S3MASK.b7,_ER4(ER_S3MASK.b8,ER_S3MASK.b9,ER_S3MASK.b10,ER_S3MASK.b11,_ER4(ER_S3MASK.b12,ER_S3MASK.b13,ER_S3MASK.b14,ER_S3MASK.b15,_ER4(ER_S3MASK.b16,ER_S3MASK.b17,ER_S3MASK.b18,ER_S3MASK.b19,_ER4(ER_S3MASK.b20,ER_S3MASK.b21,ER_S3MASK.b22,ER_S3MASK.b23,_ER4(ER_S3MASK.b24,ER_S3MASK.b25,ER_S3MASK.b26,ER_S3MASK.b27,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_S3MASK_LO(void){_ER4(ER_S3MASK_LO.b4,ER_S3MASK_LO.b5,ER_S3MASK_LO.b6,ER_S3MASK_LO.b7,_ER4(ER_S3MASK_LO.b8,ER_S3MASK_LO.b9,ER_S3MASK_LO.b10,ER_S3MASK_LO.b11,_ER4(ER_S3MASK_LO.b12,ER_S3MASK_LO.b13,ER_S3MASK_LO.b14,ER_S3MASK_LO.b15,_ER4(ER_S3MASK_LO.b16,ER_S3MASK_LO.b17,ER_S3MASK_LO.b18,ER_S3MASK_LO.b19,_ER4(ER_S3MASK_LO.b20,ER_S3MASK_LO.b21,ER_S3MASK_LO.b22,ER_S3MASK_LO.b23,_ER2(ER_S3MASK_LO.b24,ER_S3MASK_LO.b25,_ERB(ER_S3MASK_LO.b26,STAT_INC(cap_aborts);return 1u;)))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_S3LANE(void){_ER4(ER_S3LANE.b4,ER_S3LANE.b5,ER_S3LANE.b6,ER_S3LANE.b7,_ER4(ER_S3LANE.b8,ER_S3LANE.b9,ER_S3LANE.b10,ER_S3LANE.b11,_ER4(ER_S3LANE.b12,ER_S3LANE.b13,ER_S3LANE.b14,ER_S3LANE.b15,_ER4(ER_S3LANE.b16,ER_S3LANE.b17,ER_S3LANE.b18,ER_S3LANE.b19,_ER4(ER_S3LANE.b20,ER_S3LANE.b21,ER_S3LANE.b22,ER_S3LANE.b23,_ER2(ER_S3LANE.b24,ER_S3LANE.b25,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_F10PRE(void){_ER4(ER_F10PRE.b4,ER_F10PRE.b5,ER_F10PRE.b6,ER_F10PRE.b7,_ER4(ER_F10PRE.b8,ER_F10PRE.b9,ER_F10PRE.b10,ER_F10PRE.b11,_ER4(ER_F10PRE.b12,ER_F10PRE.b13,ER_F10PRE.b14,ER_F10PRE.b15,_ER4(ER_F10PRE.b16,ER_F10PRE.b17,ER_F10PRE.b18,ER_F10PRE.b19,_ER4(ER_F10PRE.b20,ER_F10PRE.b21,ER_F10PRE.b22,ER_F10PRE.b23,_ER2(ER_F10PRE.b24,ER_F10PRE.b25,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
static __attribute__((noinline,cold)) u1 _erh_BM(void){_ER4(ER_BM.b4,ER_BM.b5,ER_BM.b6,ER_BM.b7,_ER4(ER_BM.b8,ER_BM.b9,ER_BM.b10,ER_BM.b11,_ER4(ER_BM.b12,ER_BM.b13,ER_BM.b14,ER_BM.b15,_ER4(ER_BM.b16,ER_BM.b17,ER_BM.b18,ER_BM.b19,_ER4(ER_BM.b20,ER_BM.b21,ER_BM.b22,ER_BM.b23,_ERB(ER_BM.b24,STAT_INC(cap_aborts);return 1u;))))))return 0u;}
#define _ERC_FIN25(A) do{_ER4(ER_FIN25.b0,ER_FIN25.b1,ER_FIN25.b2,ER_FIN25.b3,_ER4(ER_FIN25.b4,ER_FIN25.b5,ER_FIN25.b6,ER_FIN25.b7,_ERB(ER_FIN25.b8,if(_erh_FIN25()){A;})))}while(0)
#define _ERC_FIN26(A) do{_ER4(ER_FIN26.b0,ER_FIN26.b1,ER_FIN26.b2,ER_FIN26.b3,_ER4(ER_FIN26.b4,ER_FIN26.b5,ER_FIN26.b6,ER_FIN26.b7,if(_erh_FIN26()){A;}))}while(0)
#define _ERC_FIN28(A) do{_ER4(ER_FIN28.b0,ER_FIN28.b1,ER_FIN28.b2,ER_FIN28.b3,_ER4(ER_FIN28.b4,ER_FIN28.b5,ER_FIN28.b6,ER_FIN28.b7,if(_erh_FIN28()){A;}))}while(0)
#define _ERC_FIN29B(A) do{_ER4(ER_FIN29B.b0,ER_FIN29B.b1,ER_FIN29B.b2,ER_FIN29B.b3,_ER4(ER_FIN29B.b4,ER_FIN29B.b5,ER_FIN29B.b6,ER_FIN29B.b7,if(_erh_FIN29B()){A;}))}while(0)
#define _ERC_FIN29(A) do{_ER4(ER_FIN29.b0,ER_FIN29.b1,ER_FIN29.b2,ER_FIN29.b3,_ER4(ER_FIN29.b4,ER_FIN29.b5,ER_FIN29.b6,ER_FIN29.b7,if(_erh_FIN29()){A;}))}while(0)
#define _ERC_S2Y(A) do{_ER4(ER_S2Y.b0,ER_S2Y.b1,ER_S2Y.b2,ER_S2Y.b3,if(_erh_S2Y()){A;})}while(0)
#define _ERC_S3MASK(A) do{_ER4(ER_S3MASK.b0,ER_S3MASK.b1,ER_S3MASK.b2,ER_S3MASK.b3,if(_erh_S3MASK()){A;})}while(0)
#define _ERC_S3MASK_LO(A) do{_ER4(ER_S3MASK_LO.b0,ER_S3MASK_LO.b1,ER_S3MASK_LO.b2,ER_S3MASK_LO.b3,if(_erh_S3MASK_LO()){A;})}while(0)
#define _ERC_S3LANE(A) do{_ER4(ER_S3LANE.b0,ER_S3LANE.b1,ER_S3LANE.b2,ER_S3LANE.b3,if(_erh_S3LANE()){A;})}while(0)
#define _ERC_F10PRE(A) do{_ER4(ER_F10PRE.b0,ER_F10PRE.b1,ER_F10PRE.b2,ER_F10PRE.b3,if(_erh_F10PRE()){A;})}while(0)
#define _ERC_BM(A) do{_ER4(ER_BM.b0,ER_BM.b1,ER_BM.b2,ER_BM.b3,if(_erh_BM()){A;})}while(0)
static void e4_init_ripples(void){ER_FIN26.b0=0u;ER_FIN26.b1=0u;ER_FIN26.b2=0u;ER_FIN26.b3=0u;ER_FIN26.b4=0u;ER_FIN26.b5=0u;ER_FIN26.b6=0u;ER_FIN26.b7=0u;ER_FIN26.b8=1u;ER_FIN26.b9=1u;ER_FIN26.b10=0u;ER_FIN26.b11=0u;ER_FIN26.b12=0u;ER_FIN26.b13=0u;ER_FIN26.b14=0u;ER_FIN26.b15=1u;ER_FIN26.b16=0u;ER_FIN26.b17=0u;ER_FIN26.b18=0u;ER_FIN26.b19=1u;ER_FIN26.b20=1u;ER_FIN26.b21=0u;ER_FIN26.b22=0u;ER_FIN26.b23=1u;ER_FIN26.b24=0u;ER_FIN26.b25=1u;ER_FIN26.b26=1u;ER_FIN26.b27=0u;ER_FIN26.b28=0u;ER_FIN26.b29=0u;ER_FIN26.b30=1u;ER_FIN26.b31=0u;ER_FIN26.b32=0u;ER_FIN28.b0=0u;ER_FIN28.b1=0u;ER_FIN28.b2=0u;ER_FIN28.b3=0u;ER_FIN28.b4=0u;ER_FIN28.b5=0u;ER_FIN28.b6=0u;ER_FIN28.b7=0u;ER_FIN28.b8=1u;ER_FIN28.b9=1u;ER_FIN28.b10=1u;ER_FIN28.b11=0u;ER_FIN28.b12=1u;ER_FIN28.b13=1u;ER_FIN28.b14=0u;ER_FIN28.b15=1u;ER_FIN28.b16=1u;ER_FIN28.b17=0u;ER_FIN28.b18=1u;ER_FIN28.b19=1u;ER_FIN28.b20=0u;ER_FIN28.b21=0u;ER_FIN28.b22=0u;ER_FIN28.b23=1u;ER_FIN28.b24=1u;ER_FIN28.b25=0u;ER_FIN28.b26=0u;ER_FIN28.b27=0u;ER_FIN28.b28=1u;ER_FIN28.b29=0u;ER_FIN28.b30=0u;ER_FIN29B.b0=0u;ER_FIN29B.b1=0u;ER_FIN29B.b2=0u;ER_FIN29B.b3=0u;ER_FIN29B.b4=0u;ER_FIN29B.b5=0u;ER_FIN29B.b6=0u;ER_FIN29B.b7=0u;ER_FIN29B.b8=0u;ER_FIN29B.b9=1u;ER_FIN29B.b10=0u;ER_FIN29B.b11=0u;ER_FIN29B.b12=0u;ER_FIN29B.b13=0u;ER_FIN29B.b14=0u;ER_FIN29B.b15=1u;ER_FIN29B.b16=0u;ER_FIN29B.b17=1u;ER_FIN29B.b18=1u;ER_FIN29B.b19=1u;ER_FIN29B.b20=1u;ER_FIN29B.b21=0u;ER_FIN29B.b22=1u;ER_FIN29B.b23=1u;ER_FIN29B.b24=0u;ER_FIN29B.b25=0u;ER_FIN29B.b26=0u;ER_FIN29B.b27=1u;ER_FIN29B.b28=0u;ER_FIN29B.b29=0u;ER_FIN25.b0=0u;ER_FIN25.b1=0u;ER_FIN25.b2=0u;ER_FIN25.b3=0u;ER_FIN25.b4=0u;ER_FIN25.b5=0u;ER_FIN25.b6=0u;ER_FIN25.b7=0u;ER_FIN25.b8=0u;ER_FIN25.b9=0u;ER_FIN25.b10=0u;ER_FIN25.b11=0u;ER_FIN25.b12=0u;ER_FIN25.b13=0u;ER_FIN25.b14=0u;ER_FIN25.b15=0u;ER_FIN25.b16=1u;ER_FIN25.b17=1u;ER_FIN25.b18=0u;ER_FIN25.b19=0u;ER_FIN25.b20=0u;ER_FIN25.b21=1u;ER_FIN25.b22=1u;ER_FIN25.b23=0u;ER_FIN25.b24=1u;ER_FIN25.b25=1u;ER_FIN25.b26=1u;ER_FIN25.b27=1u;ER_FIN25.b28=1u;ER_FIN25.b29=0u;ER_FIN25.b30=0u;ER_FIN25.b31=1u;ER_FIN25.b32=0u;ER_FIN25.b33=1u;ER_FIN29.b0=0u;ER_FIN29.b1=0u;ER_FIN29.b2=0u;ER_FIN29.b3=0u;ER_FIN29.b4=0u;ER_FIN29.b5=0u;ER_FIN29.b6=0u;ER_FIN29.b7=0u;ER_FIN29.b8=0u;ER_FIN29.b9=0u;ER_FIN29.b10=1u;ER_FIN29.b11=0u;ER_FIN29.b12=0u;ER_FIN29.b13=1u;ER_FIN29.b14=1u;ER_FIN29.b15=1u;ER_FIN29.b16=0u;ER_FIN29.b17=0u;ER_FIN29.b18=1u;ER_FIN29.b19=1u;ER_FIN29.b20=0u;ER_FIN29.b21=0u;ER_FIN29.b22=1u;ER_FIN29.b23=1u;ER_FIN29.b24=0u;ER_FIN29.b25=0u;ER_FIN29.b26=0u;ER_FIN29.b27=1u;ER_FIN29.b28=0u;ER_FIN29.b29=1u;ER_FIN29.b30=0u;ER_FIN29.b31=1u;ER_S2Y.b0=0u;ER_S2Y.b1=0u;ER_S2Y.b2=0u;ER_S2Y.b3=0u;ER_S2Y.b4=0u;ER_S2Y.b5=0u;ER_S2Y.b6=0u;ER_S2Y.b7=0u;ER_S2Y.b8=1u;ER_S2Y.b9=1u;ER_S2Y.b10=1u;ER_S2Y.b11=0u;ER_S2Y.b12=1u;ER_S2Y.b13=1u;ER_S2Y.b14=0u;ER_S2Y.b15=1u;ER_S2Y.b16=1u;ER_S2Y.b17=1u;ER_S2Y.b18=1u;ER_S2Y.b19=1u;ER_S2Y.b20=1u;ER_S2Y.b21=0u;ER_S2Y.b22=0u;ER_S2Y.b23=0u;ER_S2Y.b24=1u;ER_S2Y.b25=0u;ER_S2Y.b26=1u;ER_S2Y.b27=0u;ER_S2Y.b28=1u;ER_S3MASK.b0=0u;ER_S3MASK.b1=0u;ER_S3MASK.b2=0u;ER_S3MASK.b3=0u;ER_S3MASK.b4=0u;ER_S3MASK.b5=0u;ER_S3MASK.b6=1u;ER_S3MASK.b7=1u;ER_S3MASK.b8=0u;ER_S3MASK.b9=1u;ER_S3MASK.b10=1u;ER_S3MASK.b11=0u;ER_S3MASK.b12=0u;ER_S3MASK.b13=1u;ER_S3MASK.b14=0u;ER_S3MASK.b15=0u;ER_S3MASK.b16=0u;ER_S3MASK.b17=0u;ER_S3MASK.b18=1u;ER_S3MASK.b19=1u;ER_S3MASK.b20=1u;ER_S3MASK.b21=0u;ER_S3MASK.b22=1u;ER_S3MASK.b23=1u;ER_S3MASK.b24=0u;ER_S3MASK.b25=1u;ER_S3MASK.b26=0u;ER_S3MASK.b27=1u;ER_S3MASK_LO.b0=0u;ER_S3MASK_LO.b1=0u;ER_S3MASK_LO.b2=0u;ER_S3MASK_LO.b3=0u;ER_S3MASK_LO.b4=0u;ER_S3MASK_LO.b5=0u;ER_S3MASK_LO.b6=1u;ER_S3MASK_LO.b7=0u;ER_S3MASK_LO.b8=0u;ER_S3MASK_LO.b9=1u;ER_S3MASK_LO.b10=0u;ER_S3MASK_LO.b11=0u;ER_S3MASK_LO.b12=1u;ER_S3MASK_LO.b13=1u;ER_S3MASK_LO.b14=1u;ER_S3MASK_LO.b15=0u;ER_S3MASK_LO.b16=0u;ER_S3MASK_LO.b17=1u;ER_S3MASK_LO.b18=1u;ER_S3MASK_LO.b19=0u;ER_S3MASK_LO.b20=0u;ER_S3MASK_LO.b21=1u;ER_S3MASK_LO.b22=1u;ER_S3MASK_LO.b23=0u;ER_S3MASK_LO.b24=1u;ER_S3MASK_LO.b25=0u;ER_S3MASK_LO.b26=1u;ER_S3LANE.b0=0u;ER_S3LANE.b1=0u;ER_S3LANE.b2=0u;ER_S3LANE.b3=0u;ER_S3LANE.b4=0u;ER_S3LANE.b5=0u;ER_S3LANE.b6=1u;ER_S3LANE.b7=0u;ER_S3LANE.b8=0u;ER_S3LANE.b9=0u;ER_S3LANE.b10=1u;ER_S3LANE.b11=0u;ER_S3LANE.b12=0u;ER_S3LANE.b13=1u;ER_S3LANE.b14=1u;ER_S3LANE.b15=0u;ER_S3LANE.b16=1u;ER_S3LANE.b17=0u;ER_S3LANE.b18=0u;ER_S3LANE.b19=0u;ER_S3LANE.b20=0u;ER_S3LANE.b21=1u;ER_S3LANE.b22=0u;ER_S3LANE.b23=0u;ER_S3LANE.b24=1u;ER_S3LANE.b25=1u;ER_F10PRE.b0=0u;ER_F10PRE.b1=0u;ER_F10PRE.b2=0u;ER_F10PRE.b3=0u;ER_F10PRE.b4=1u;ER_F10PRE.b5=0u;ER_F10PRE.b6=1u;ER_F10PRE.b7=0u;ER_F10PRE.b8=0u;ER_F10PRE.b9=0u;ER_F10PRE.b10=1u;ER_F10PRE.b11=1u;ER_F10PRE.b12=0u;ER_F10PRE.b13=0u;ER_F10PRE.b14=1u;ER_F10PRE.b15=1u;ER_F10PRE.b16=0u;ER_F10PRE.b17=1u;ER_F10PRE.b18=1u;ER_F10PRE.b19=1u;ER_F10PRE.b20=0u;ER_F10PRE.b21=1u;ER_F10PRE.b22=0u;ER_F10PRE.b23=1u;ER_F10PRE.b24=0u;ER_F10PRE.b25=1u;ER_BM.b0=0u;ER_BM.b1=0u;ER_BM.b2=0u;ER_BM.b3=0u;ER_BM.b4=0u;ER_BM.b5=0u;ER_BM.b6=1u;ER_BM.b7=0u;ER_BM.b8=1u;ER_BM.b9=0u;ER_BM.b10=1u;ER_BM.b11=1u;ER_BM.b12=1u;ER_BM.b13=1u;ER_BM.b14=0u;ER_BM.b15=1u;ER_BM.b16=0u;ER_BM.b17=0u;ER_BM.b18=0u;ER_BM.b19=0u;ER_BM.b20=1u;ER_BM.b21=1u;ER_BM.b22=0u;ER_BM.b23=1u;ER_BM.b24=1u;}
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
_AI u1 step18_ok(u32 w18){u32 _cd=add32(h941_da_o_at(S2C_oi),add32(select32(S2C_ot,0x80u,0u),select32(S2C_dt,0x08000400u,0u)));u32 dl=select32(H939_CUR_IS_B,sub32(_cd,0x00200000u),_cd);u32 el17=add32(V86_S18_E17,dl),er17=add32(V86_S18_E17P,dl),al17=add32(V86_S18_A17,dl);u32 e18b=add32(add32(V86_S18_E18_BASE,sub32(S1_c(el17),H939_S1_EL17_0)),sub32(ch32_c(el17,V86_S18_E16,H939_EL15),H939_CH_EL17_0));u32 k18=sub32(add32(S0_c(al17),maj32_c(al17,V86_S18_A16,H939_AL15)),H939_AL14);u32 e18=add32(e18b,w18),a18=add32(add32(e18b,k18),w18);u32 dch19=sub32(ch32_c(e18,er17,V86_S18_E16P),ch32_c(e18,el17,V86_S18_E16));u32 dt1_19=add32(V86_S18_DE15,dch19);if(add32(V86_S18_DA15,dt1_19)!=V86_S18_DE19_TGT){return 0;}u32 a18p=add32(a18,V86_S18_DA18);u32 dt2_19=add32(sub32(S0_c(a18p),S0_c(a18)),sub32(maj32_c(a18p,al17,V86_S18_A16P),maj32_c(a18,al17,V86_S18_A16)));if(add32(dt1_19,dt2_19)!=V86_S18_DA19_TGT){return 0;}return 1;}LOCAL_NOINLINE u1 test_verified_good_pair(u32 a0,u32 a1,u32 a2,u32 a3,u8 cv_tag){if(CNT_G1>=V86_CAP_G1){STAT_INC(cap_aborts);return 1u;}CNT_G1=add32(CNT_G1,1u);STAT_INC(g1_hits);cv_slot_t cvs;READ_CV_SLOT_LOCAL(cv_tag,cvs);cv_b0_t cvb;READ_CV_B0_LOCAL(cv_tag,cvb);u32 w15_orig=add32(W15_BASE,add32(BATCH_BASE_CVI,(u32)cv_tag));u256_t b0_hi_orig=u256_mk4(B0_PREF15.b0_hi_base.w0,B0_PREF15.b0_hi_base.w1,B0_PREF15.b0_hi_base.w2,pk2(B0_PREF15.w14,w15_orig));u32 cv0=cvs.cv0,cv1=cvs.cv1,cv2=cvs.cv2,cv3=cvb.cv3;u32 cv4=cvs.cv4,cv5=cvs.cv5,cv6=cvb.cv6,cv7=cvb.cv7;u32 e0=sub32(sub32(add32(a0,cv3),S0_c(cv0)),maj32_c(cv0,cv1,cv2));u32 e1=sub32(sub32(add32(a1,cv2),S0_c(a0)),maj32_c(a0,cv0,cv1));u32 e2=sub32(sub32(add32(a2,cv1),S0_c(a1)),maj32_c(a1,a0,cv0));u32 e3=sub32(sub32(add32(a3,cv0),S0_c(a2)),maj32_c(a2,a1,a0));u32 e4=sub32(sub32(add32(V86_CORE_A4,a0),S0_c(a3)),maj32_c(a3,a2,a1));u32 e5=sub32(sub32(add32(V86_CORE_A5,a1),S0_c(V86_CORE_A4)),maj32_c(V86_CORE_A4,a3,a2));u32 e6=sub32(sub32(add32(V86_CORE_A6,a2),S0_c(V86_CORE_A5)),maj32_c(V86_CORE_A5,V86_CORE_A4,a3));u32 e7=sub32(sub32(add32(V86_CORE_A7,a3),S0_c(V86_CORE_A6)),maj32_c(V86_CORE_A6,V86_CORE_A5,V86_CORE_A4));u32 m0=sub32(sub32(sub32(sub32(sub32(e0,cv3),cv7),S1_c(cv4)),ch32_c(cv4,cv5,cv6)),0x428a2f98u);u32 m1=sub32(sub32(sub32(sub32(sub32(e1,cv2),cv6),S1_c(e0)),ch32_c(e0,cv4,cv5)),0x71374491u);u32 m2=sub32(sub32(sub32(sub32(sub32(e2,cv1),cv5),S1_c(e1)),ch32_c(e1,e0,cv4)),0xb5c0fbcfu);u32 m3=sub32(sub32(sub32(sub32(sub32(e3,cv0),cv4),S1_c(e2)),ch32_c(e2,e1,e0)),0xe9b5dba5u);u32 m4=sub32(sub32(sub32(sub32(sub32(e4,a0),e0),S1_c(e3)),ch32_c(e3,e2,e1)),0x3956c25bu);u32 m5=sub32(sub32(sub32(sub32(sub32(e5,a1),e1),S1_c(e4)),ch32_c(e4,e3,e2)),0x59f111f1u);u32 m6=sub32(sub32(sub32(sub32(sub32(e6,a2),e2),S1_c(e5)),ch32_c(e5,e4,e3)),0x923f82a4u);u32 m7=sub32(sub32(sub32(sub32(sub32(e7,a3),e3),S1_c(e6)),ch32_c(e6,e5,e4)),0xab1c5ed5u);u32 m8=sub32(sub32(sub32(sub32(sub32(V86_CORE_E8,V86_CORE_A4),e4),S1_c(e7)),ch32_c(e7,e6,e5)),0xd807aa98u);u32 m9=sub32(sub32(sub32(sub32(sub32(V86_CORE_E9,V86_CORE_A5),e5),S1_c(V86_CORE_E8)),ch32_c(V86_CORE_E8,e7,e6)),0x12835b01u);u32 m10=sub32(sub32(sub32(sub32(sub32(V86_CORE_E10,V86_CORE_A6),e6),S1_c(V86_CORE_E9)),ch32_c(V86_CORE_E9,V86_CORE_E8,e7)),0x243185beu);u32 m11=sub32(sub32(sub32(sub32(sub32(V86_CORE_E11,V86_CORE_A7),e7),S1_c(V86_CORE_E10)),ch32_c(V86_CORE_E10,V86_CORE_E9,V86_CORE_E8)),0x550c7dc3u);u256_t cvw=u256_mk4(pk2(cv0,cv1),pk2(cv2,cv3),pk2(cv4,cv5),pk2(cv6,cv7));u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));u256_t mx8=u256_mk4(pk2(m8,m9),pk2(m10,m11),pk2(V86_CORE_W12,V86_CORE_W13),pk2(V86_CORE_W14,V86_CORE_W15));u256_t my8=u256_mk4(pk2(add32(m8,V86_DM8),add32(m9,V86_DM9)),pk2(add32(m10,V86_DM10),add32(m11,V86_DM11)),pk2(add32(V86_CORE_W12,V86_DM12),V86_CORE_W13),pk2(V86_CORE_W14,V86_CORE_W15));u256_t dx=compress39_reg(cvw,m07,mx8);u256_t dy=compress39_reg(cvw,m07,my8);mark_cv_done(cv_tag);S2C_CUR_DONE=1u;if(!u256_nz(u256_xor(dx,dy))){OUTBUF_0=B0_PREF15.b0_lo;OUTBUF_1=b0_hi_orig;OUTBUF_2=m07;OUTBUF_3=mx8;OUTBUF_4=B0_PREF15.b0_lo;OUTBUF_5=b0_hi_orig;OUTBUF_6=m07;OUTBUF_7=my8;STOP_IS_FOUND=1u;return 1u;}return 0u;}LOCAL_NOINLINE_COLD u8 stage3_test_w11_post(u32 a3,u32 e7,u32 e6,u32 a2){u32 y=S3_y,a0s=S2C_a0s,a1=S2C_a1;u8 cv_tag=S2C_cv_tag;if(CNT_F10_HIT>=V86_CAP_F10_HIT){STAT_INC(cap_aborts);return 1u;}CNT_F10_HIT=add32(CNT_F10_HIT,1u);STAT_INC(f10_hits);if(H939_CUR_IS_B){if(S3_stream_id&1){STAT_INC(pb_even_f10);}else{STAT_INC(pb_odd_f10);}}u32 e4=sub32(sub32(add32(a0s,V86_CORE_A4),S0_c(a3)),maj32_c(a3,a2,a1));u32 e5=sub32(sub32(add32(a1,V86_CORE_A5),S0_c(V86_CORE_A4)),maj32_c(V86_CORE_A4,a3,a2));u32 w8=sub32(sub32(sub32(sub32(sub32(V86_CORE_E8,V86_CORE_A4),e4),S1_c(e7)),ch32_c(e7,e6,e5)),0xd807aa98u);if(!f8_ok(w8)){return 0u;}if(CNT_S18_CHK>=V86_CAP_S18_CHK){STAT_INC(cap_aborts);return 1u;}CNT_S18_CHK=add32(CNT_S18_CHK,1u);STAT_INC(s17_hits);if(H939_CUR_IS_B){if(S3_stream_id&1){STAT_INC(pb_even_s17);}else{STAT_INC(pb_odd_s17);}}cv_slot_t cvs;READ_CV_SLOT_LOCAL(cv_tag,cvs);u32 e0s=add32(a0s,cvs.ce0);u32 e1=sub32(sub32(add32(cvs.cv2,a1),S0_c(a0s)),maj32_c(a0s,cvs.cv0,cvs.cv1));u32 e2=sub32(sub32(add32(a2,cvs.cv1),S0_c(a1)),maj32_c(a1,a0s,cvs.cv0));u32 c3=sub32(sub32(sub32(sub32(sub32(sub32(0u,S0_c(a2)),maj32_c(a2,a1,a0s)),cvs.cv4),S1_c(e2)),ch32_c(e2,e1,e0s)),0xe9b5dba5u);u32 w18=sub32(add32(add32(C18_BASE,y),s0_c(add32(a3,c3))),a3);if(!step18_ok(w18)){return 0u;}STAT_INC(s18_ok_hits);if(test_verified_good_pair(a0s,a1,a2,a3,cv_tag)){return 1u;}return 2u;}_AI u16 pack16_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15){return(u16)(((u16)b0<<0)|((u16)b1<<1)|((u16)b2<<2)|((u16)b3<<3)|((u16)b4<<4)|((u16)b5<<5)|((u16)b6<<6)|((u16)b7<<7)|((u16)b8<<8)|((u16)b9<<9)|((u16)b10<<10)|((u16)b11<<11)|((u16)b12<<12)|((u16)b13<<13)|((u16)b14<<14)|((u16)b15<<15));}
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
LOCAL_NOINLINE u8 _s3_rk_fn(u32 W19_V,u32 KPR_V,u32 a2,u32 fib){u8 r_k=0x0fu,r_31=0u;u1 f_31=0u,st=0u;u32 w_k=(W19_V);while((u1)(r_k&1)){_ERC_S3MASK(return 3u);STAT_INC(s3_mask_evals);u32 w_cur=o32(w_k,(u32)a1(st,f_31)<<31);s3_eval_t ev=s3_eval_w11(w_cur,(KPR_V),a2,fib);if(!st){if(!nz32_u1(a32(ev.err,0x7fffffffu))){st=1u;r_31=3u;f_31=0u;}else{w_k=add32_p22(w_k);r_k>>=1;}}else{if(!nz32_u1(ev.err)){if(not1(x1((u1)((ev.e6>>31)&1),(u1)((ev.e7>>31)&1)))){u8 rc=stage3_test_w11_post(ev.a3,ev.e7,ev.e6,a2);if(rc!=0u){H939_CUR_IS_B=0u;return(u8)(2u|(rc&1u));}}}f_31=not1(f_31);r_31>>=1;if(!(u1)(r_31&1)){st=0u;w_k=add32_p22(w_k);r_k>>=1;}}}H939_CUR_IS_B=0u;return 0u;}
#define _S3_RK(W19_V,KPR_V) do{u8 _rk=_s3_rk_fn((W19_V),(KPR_V),a2,fib);if(_rk){return(u1)(_rk&1u);}}while(0)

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
typedef struct{u1 br_s,cy_a,cy_e,br_m,a3_p,c6_c,err;}S15t; typedef struct{u1 br_s,cy_a,cy_e,br_m,q50,q4,err;}S16t; typedef struct{u1 br_s,cy_a,cy_e,br_m,a3_18,q62,err;}S19t; typedef struct{u1 br_s,cy_a,cy_e,br_m,q8,q66,err;}S21t; _AI S15t s3i15(u32 x,u32 kpr,u32 y,u32 fib){ u32 a3;u1 bs;{u1 b0=not1(_HX(x,0)),b1=not1(_HX(x,1)),b2=not1(_HX(x,2)),b3=not1(_HX(x,3));u1 _t4=_HX(x,4),b4=_t4,br=_t4;_S0(5)_S1(6)_S1(7)_S0(8)_S1(9)_S0(10)_S1(11)_S1(12)_S1(13)_S1(14)bs=br;a3=pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,_Z17);} u32 e7;u1 ca;{u32 x=a3;u1 _t0=_HX(x,0),b0=not1(_t0),cy=_t0;_A0(1)_A1(2)_A1(3)_A0(4)_A0(5)_A0(6)_A1(7)_A0(8)_A1(9)_A0(10)_A1(11)_A0(12)_A1(13)_A0(14)ca=cy;e7=pack32_u1(b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,_Z17);} _QC(1,x1(_K3(5),_K3(3)))_QC(2,o1(_QN(_K3(5)),_QN(_K3(3))))_QC(9,x1(_K3(2),_K7(2)))_QC(10,x1(q9,_K7(1)))_QC(11,a1(_QN(_K3(2)),_K7(2)))_QC(12,a1(_QN(q9),_K7(1)))_QC(13,o1(q11,q12))_QC(14,x1(_K3(3),_K7(3)))_QC(15,x1(q14,q13))_QC(16,a1(_K3(3),_K7(3)))_QC(17,a1(q14,q13))_QC(18,o1(q16,q17))_QC(19,x1(_K3(3),q18))_QC(20,a1(_K3(3),q18))_QC(21,x1(q1,q20))_QC(22,a1(_QN(q1),q20))_QC(23,x1(q2,q22))_QC(24,o1(q2,q22))_QC(25,x1(_K3(8),_K7(9)))_QC(26,x1(q25,_K3(8)))_QC(27,a1(_QN(_K3(8)),_K7(9)))_QC(28,a1(_QN(q25),_K3(8)))_QC(29,o1(q27,q28))_QC(30,x1(_K3(10),_K7(10)))_QC(31,x1(q30,q29))_QC(32,a1(_QN(_K3(10)),_K7(10)))_QC(33,a1(_QN(q30),q29))_QC(34,o1(q32,q33))_QC(35,x1(_K3(11),q34))_QC(36,a1(_QN(_K3(11)),q34))_QC(37,x1(_K3(12),q36))_QC(38,a1(_QN(_K3(12)),q36))_QC(39,x1(_K3(13),_K7(13)))_QC(40,x1(q39,q38))_QC(41,a1(_QN(_K3(13)),_K7(13)))_QC(42,a1(_QN(q39),q38))_QC(43,o1(q41,q42))_QC(44,x1(_K3(14),q43))_QC(45,a1(_K3(14),q43)) u32 cc15=pack32_u1(1,_QN(_K7(1)),_QN(q10),q15,q19,_QN(q21),_QN(q23),q24,_QN(_K3(8)),_QN(q26),_QN(q31),_QN(q35),_QN(q37),_QN(q40),q44,_Z17); u32 co15=pack32_u1(0,1,_QN(_K3(2)),_K3(3),_K3(3),_QN(q1),q2,1,_K3(8),_QN(_K3(8)),_QN(_K3(10)),_QN(_K3(11)),_QN(_K3(12)),_QN(_K3(13)),_K3(14),_Z17); u32 e6_w;u1 ce;{u32 a=y,c=co15;u1 e0=_HX(a,0),_a1=_HX(a,1),e1=not1(_a1),cy=_a1;_EA(2)_EA(3)_EA(4)_EA(5)_EA(6)_E1(7)_EA4(8,9,10,11)_EA(12)_EA(13)_EA(14)ce=cy;e6_w=pack32_u1(e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,_Z17);} u32 mj=pack32_u1(_MA(0),_MO(1),_MO(2),_MA(3),_MA(4),_MA(5),_MO(6),_MO(7),_MA(8),_MO(9),_MO(10),_MA(11),_MO(12),_MO(13),_MO(14),_Z17); u32 ch;{u32 x=e7,y=e6_w;ch=pack32_u1(_HX(x,0),_HX(x,1),_HX(y,2),_HX(x,3),_HX(y,4),_HX(y,5),_HX(x,6),_HX(x,7),_HX(y,8),_HX(y,9),_HX(y,10),_HX(y,11),_HX(y,12),_HX(y,13),_HX(y,14),_Z17);} u32 mcf;u1 bm;{u1 _m0=_HX(mj,0),_c0=_HX(ch,0),br=a1(not1(_m0),_c0),d0=x1(x1(_m0,_c0),_HX(fib,0)),d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14;_MF4(1,2,3,4)_MF4(5,6,7,8)_MF4(9,10,11,12)_MFC(13)_MFC(14)bm=br;mcf=pack32_u1(d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,_Z17);} return(S15t){bs,ca,ce,bm,_K3(14),q45,(u1)nz16_u1(a16(o16(x16((u16)cc15,(u16)kpr),(u16)mcf),0x7fffu))}; } _AI S16t s3b15(S15t s,u1 w15,u1 k15,u1 y15,u1 f15){ u1 a3_15=x1(w15,s.br_s),bs=o1(w15,s.br_s),e7_15=not1(x1(a3_15,s.cy_a)),ca=o1(a3_15,s.cy_a); u1 q3=x1(a3_15,s.a3_p),q4=a1(not1(a3_15),not1(s.a3_p)),q46=x1(q3,e7_15),cc15=x1(q46,s.c6_c),q50=o1(a1(q3,e7_15),a1(q46,s.c6_c)); u1 _q15=x1(y15,s.cy_e),e6_15=x1(_q15,q3),ce=x1(s.cy_e,a1(_q15,x1(q3,s.cy_e))); u1 mj15=o1(a3_15,y15),_p=x1(not1(mj15),e7_15),d15=x1(not1(x1(_p,s.br_m)),f15),bm=x1(e7_15,a1(_p,x1(e7_15,s.br_m))); return(S16t){bs,ca,ce,bm,q50,q4,o1(x1(cc15,k15),d15)}; } _AI S19t s3b16(S16t s,u32 w,u32 kpr,u32 y,u32 fib){ u1 br=s.br_s,cy=s.cy_a,ce=s.cy_e,bm=s.br_m,a16,a17,a18,e16,e17,e18,q; q=_HX(w,16);a16=x1(q,br);br=o1(q,br);q=_HX(w,17);a17=not1(x1(q,br));br=a1(q,br);q=_HX(w,18);a18=not1(x1(q,br));br=a1(q,br); e16=not1(x1(a16,cy));cy=o1(a16,cy);e17=x1(a17,cy);cy=a1(a17,cy);e18=not1(x1(a18,cy));cy=o1(a18,cy); u1 q5=x1(a16,s.q4),q6=o1(not1(a16),s.q4),q51=x1(q5,e16),cc16=x1(q51,s.q50),q55=o1(a1(q5,e16),a1(q51,s.q50)); u1 cc17=x1(q6,q55),q57=a1(q6,q55),q58=x1(a18,e18),cc18=x1(q58,q57),q62=o1(a1(a18,e18),a1(q58,q57)); u1 e6_17; q=x1(_HX(y,16),ce);ce=x1(ce,a1(q,x1(q5,ce))); q=x1(_HX(y,17),ce);e6_17=x1(q,q6);ce=x1(ce,a1(q,x1(q6,ce))); q=x1(_HX(y,18),ce);ce=x1(ce,a1(q,x1(a18,ce))); u1 mj16=a1(a16,_HX(y,16)),d16,d17,d18; {u1 _p=x1(not1(mj16),e16);d16=x1(not1(x1(_p,bm)),_HX(fib,16));bm=x1(e16,a1(_p,x1(e16,bm)));} u1 mj17=a1(a17,_HX(y,17));{u1 _p=x1(not1(mj17),e6_17);d17=x1(not1(x1(_p,bm)),_HX(fib,17));bm=x1(e6_17,a1(_p,x1(e6_17,bm)));} u1 mj18=a1(a18,_HX(y,18));{u1 _p=x1(not1(mj18),e18);d18=x1(not1(x1(_p,bm)),_HX(fib,18));bm=x1(e18,a1(_p,x1(e18,bm)));} return(S19t){br,cy,ce,bm,a18,q62,o1(o1(o1(x1(cc16,_HX(kpr,16)),d16),o1(x1(cc17,_HX(kpr,17)),d17)),o1(x1(cc18,_HX(kpr,18)),d18))}; } _AI S21t s3b19(S19t s,u32 w,u32 kpr,u32 y,u32 fib){ u1 br=s.br_s,cy=s.cy_a,ce=s.cy_e,bm=s.br_m,a19,a20,e19,e20,q; q=_HX(w,19);a19=not1(x1(q,br));br=a1(q,br);q=_HX(w,20);a20=not1(x1(q,br));br=a1(q,br); e19=x1(a19,cy);cy=a1(a19,cy);e20=x1(a20,cy);cy=a1(a20,cy); u1 q63=x1(s.a3_18,s.q62),q64=o1(s.a3_18,s.q62),q7=x1(a20,s.a3_18),q8=o1(not1(a20),not1(s.a3_18)); u1 cc19=not1(q63),q65=x1(q7,q64),cc20=not1(q65),q66=a1(not1(q7),q64); u1 c20=not1(q7),e6_20; q=x1(_HX(y,19),ce);ce=x1(ce,a1(q,x1(s.a3_18,ce))); q=x1(_HX(y,20),ce);e6_20=x1(q,c20);ce=x1(ce,a1(q,x1(c20,ce))); u1 mj19=o1(a19,_HX(y,19)),d19,d20; {u1 _p=x1(not1(mj19),e19);d19=x1(not1(x1(_p,bm)),_HX(fib,19));bm=x1(e19,a1(_p,x1(e19,bm)));} u1 mj20=a1(a20,_HX(y,20));{u1 _p=x1(not1(mj20),e6_20);d20=x1(not1(x1(_p,bm)),_HX(fib,20));bm=x1(e6_20,a1(_p,x1(e6_20,bm)));} return(S21t){br,cy,ce,bm,q8,q66,o1(o1(x1(cc19,_HX(kpr,19)),d19),o1(x1(cc20,_HX(kpr,20)),d20))}; } _AI u1 s3b21(S21t s,u1 w21,u1 k21,u1 y21,u1 f21){ u1 a21=not1(x1(w21,s.br_s)),e21=x1(a21,s.cy_a),q67=x1(s.q8,e21),cc21=not1(x1(q67,s.q66)); u1 c21=not1(s.q8),q=x1(y21,s.cy_e),e6_21=x1(q,c21),mj21=a1(a21,y21); u1 _p=x1(not1(mj21),e6_21),d21=x1(not1(x1(_p,s.br_m)),f21); return o1(x1(cc21,k21),d21); } 
LOCAL_NOINLINE u1 stage3_check_y(void){STAT_INC(s3_kp_calls);u32 y=S3_y,kp=S3_kp,cw2=S2C_cw2,fib=S2C_fib;u8 sid=S3_stream_id;u1 doA=S3_doA,doB=S3_doB;u32 a2=sub32(y,cw2),kpr=sub32_ckp(kp),kprB=add32_p21(kpr);u8 _sk=0xffu;u8 _a20=b8((u1)(a2&1)),_a21=b8((u1)((a2>>1)&1)),_a22=b8((u1)((a2>>2)&1)),_a23=b8((u1)((a2>>3)&1));u8 _f0=b8((u1)(fib&1)),_f1=b8((u1)((fib>>1)&1)),_f2=b8((u1)((fib>>2)&1)),_f3=b8((u1)((fib>>3)&1));u8 _m43_0=a8(_a20,0x55u),bad=x8(x8(0xaau,_m43_0),_f0);u8 _m43_1=o8(_a21,0x33u),_t5_1=0xccu;bad=o8(bad,x8(x8(_t5_1,_m43_1),_f1));u8 _cfb=x8(0x66u,a8(_t5_1,x8(0x66u,n8(_m43_1))));u8 _e6_2=x8(x8(0xf0u,_a22),_a21),_m43_2=o8(_a22,0x0fu),_t5_2=x8(_e6_2,_cfb);bad=o8(bad,x8(x8(_t5_2,_m43_2),_f2));u8 _cfb3=x8(_e6_2,a8(_t5_2,x8(_e6_2,n8(_m43_2))));bad=o8(bad,x8(x8(x8(0x1fu,_cfb3),_a23),_f3));u1 is_odd=(u1)(sid&1);u1 is_7xx=(u1)((sid>>1)&1);u1 is_26x=(u1)((sid>>2)&1);u8 surv4_mask=select8((u1)((sid>>4)&1),0x88u,select8((u1)((sid>>3)&1),0x11u,0x66u));u8 surv4=a8(a8(_sk,n8(bad)),surv4_mask);if(!nz8_u1(surv4)){return 0;}u32 lo_a=o32(0x4080u,o32(select32(is_26x,0,0x0010u),select32(is_7xx,0,0x0100u)));u32 hi_base=select32(is_odd,0x15e40000u,0x15c40000u);while(nz8_u1(surv4)){_ERC_S3LANE(return 1);STAT_INC(s3_lane_trips);u8 ln02=ctz8_u1(surv4);surv4=a8(surv4,sub8(surv4,1));u8 ck_rem=select8(is_7xx,3,1);u1 f_ck=0;while((u1)(ck_rem&1)){u32 w_l0=o32(o32(lo_a,select32(f_ck,0x0400u,0)),(u32)ln02);_ERC_S3MASK_LO(return 1);STAT_INC(s3_mask_lo_evals);S15t _st15=s3i15(w_l0,kpr,a2,fib);if(!_st15.err){u8 lm_rem=3;u1 f_15=0;while((u1)(lm_rem&1)){u32 w_lo=o32(w_l0,select32(f_15,0x8000u,0));_ERC_S3MASK_LO(return 1);STAT_INC(s3_mask_lo_evals);S16t _st16=s3b15(_st15,f_15,_HX(kpr,15),_HX(a2,15),_HX(fib,15));if(!_st16.err){u8 r_bs=3;u1 f_bs=0;while((u1)(r_bs&1)){u32 w_bs=o32(o32(w_lo,hi_base),select32(f_bs,0x00010000u,0));_ERC_S3MASK(return 1);STAT_INC(s3_mask_evals);S19t _st19=s3b16(_st16,w_bs,kpr,a2,fib);if(!_st19.err){u8 r_19=3;u1 f_19=0;while((u1)(r_19&1)){u32 w_19=o32(w_bs,select32(f_19,0x00080000u,0));_ERC_S3MASK(return 1);STAT_INC(s3_mask_evals);S21t _st21=s3b19(_st19,w_19,kpr,a2,fib);if(!_st21.err){if(a1(doA,not1(S2C_CUR_DONE))){if(!s3b21(_st21,_HX(w_19,21),_HX(kpr,21),_HX(a2,21),_HX(fib,21))){H939_CUR_IS_B=0;S3_stream_id=sid;_S3_RK(w_19,kpr);}}if(a1(doB,not1(S2C_CUR_DONE))){_ERC_S3MASK(return 1);STAT_INC(s3_mask_evals);u32 w19B=x32(w_19,0x00200000u);if(!s3b21(_st21,_HX(w19B,21),_HX(kprB,21),_HX(a2,21),_HX(fib,21))){H939_CUR_IS_B=1;S3_stream_id=(u8)(sid^1);_S3_RK(w19B,kprB);}}}f_19=not1(f_19);r_19>>=1;}}f_bs=not1(f_bs);r_bs>>=1;}}f_15=not1(f_15);lm_rem>>=1;}}f_ck=not1(f_ck);ck_rem>>=1;}}return 0;}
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
#define H932_FIN_BIT_HM(K,HM,b_sv,bR22,bc23x,rb,u14b,bu1,bu2,bu3,bu4,bu5,bu6,bu7,bu10,bu11,bu12,bu13,bu15,bu16,bu18,bu19,bu20,bu22,bu23,bu24,bz7,bz19,bz20,bz21,brc11,brc12,brc13,bts24,bts25) do{if(_HM(b_sv,K)){_ERC_FIN25(return 1u);STAT_INC(fin25_hits);u1 _s0k=_HM(bR22,K),_chk=_HM(bc23x,K),R22=x1(_s0k,_chk),b22=_HM(bu22,K),c23=x1(_chk,a1(_s0k,x1(_chk,b22))),R23=x1((rb).rb1,a1((rb).nr0,R22));u1 b23=_HM(bu23,K),b24=_HM(bu24,K),_a2=a1(x1(R23,b23),x1(b23,c23));u1 b10v=_HM(bu10,K),b11=_HM(bu11,K),b13=_HM(bu13,K),brc13b=_HM(brc13,K),bz21b=_HM(bz21,K),z13v=x1(b13,brc13b);u1 _p24=x1(x1(_HM(bts24,K),z13v),b10v),_d=x1(_p24,_a2),_a3=a1(_d,x1(_a2,x1(b23,b24))),R24=x1(_d,b24);u1 _p25=x1(x1(_HM(bts25,K),b11),bz21b),q25=x1(_p25,_a3),b25=x1(b10v,_HM(bz7,K)),R25=x1(q25,b25);u1 br2=a1((rb).nr01,R22),_br3a=a1(x1(R24,(rb).nr2),x1(br2,(rb).nr2)),bad25=x1(R25,x1((rb).x32,_br3a));u1 c26=x1(b25,a1(q25,x1(x1(b25,b24),_a3)));u1 b12=_HM(bu12,K),u29=x1(_HM(bu18,K),x1(b11,_HM(brc11,K))),b26=x1(x1(b22,_HM(bu5,K)),_HM(bz19,K));u1 q26=x1(x1(x1(_HM(bu1,K),b12),u29),c26),bad26=x1(x1(q26,b26),x1((rb).x432,a1((rb).nr3,_br3a)));if(!o1(bad25,bad26)){_ERC_FIN29(return 1u);STAT_INC(fin29_hits);u1 c27=x1(b26,a1(q26,x1(b26,c26))),b15=_HM(bu15,K),z12v=x1(b12,_HM(brc12,K));u1 u30=x1(x1(b15,_HM(bu19,K)),z12v),u31=x1(x1(_HM(bu16,K),_HM(bu20,K)),z13v);u1 b27=x1(x1(b23,_HM(bu6,K)),_HM(bz20,K)),u28=x1(x1(b24,bz21b),_HM(bu7,K));u1 s27=x1(x1(_HM(bu2,K),b13),u30),s28=x1(x1(_HM(bu3,K),(u14b)),u31),s29v=x1(_HM(bu4,K),b15);u1 R27,c28,R28,c29;FA1(s27,b27,c27,R27,c28);FA1(s28,u28,c28,R28,c29);u1 R29=x1(x1(s29v,u29),c29);u1 bad=o1(x1(R27,x1((rb).x532,a1((rb).nr34,_br3a))),o1(x1(R28,x1((rb).x632,a1((rb).nr345,_br3a))),x1(R29,x1((rb).x732,a1((rb).nr3456,_br3a)))));(HM)=not1(bad);}}}while(0)
#define H932_FIN_BIT_HMD(K,HM,ANY,b_sv,bR22,bc23x,rb,u14b,bu1,bu2,bu3,bu4,bu5,bu6,bu7,bu10,bu11,bu12,bu13,bu15,bu16,bu18,bu19,bu20,bu22,bu23,bu24,bz7,bz19,bz20,bz21,brc11,brc12,brc13,bts24,bts25) do{_ERC_FIN25(return 1u);STAT_INC(fin25_hits);u1 _s0k=_HM(bR22,K),_chk=_HM(bc23x,K),R22=x1(_s0k,_chk),b22=_HM(bu22,K),c23=x1(_chk,a1(_s0k,x1(_chk,b22))),R23=x1((rb).rb1,a1((rb).nr0,R22));u1 b23=_HM(bu23,K),b24=_HM(bu24,K),_a2=a1(x1(R23,b23),x1(b23,c23));u1 b10v=_HM(bu10,K),b11=_HM(bu11,K),b13=_HM(bu13,K),brc13b=_HM(brc13,K),bz21b=_HM(bz21,K),z13v=x1(b13,brc13b);u1 _p24=x1(x1(_HM(bts24,K),z13v),b10v),_d=x1(_p24,_a2),_a3=a1(_d,x1(_a2,x1(b23,b24))),R24=x1(_d,b24);u1 _p25=x1(x1(_HM(bts25,K),b11),bz21b),q25=x1(_p25,_a3),b25=x1(b10v,_HM(bz7,K)),R25=x1(q25,b25);u1 br2=a1((rb).nr01,R22),_br3a=a1(x1(R24,(rb).nr2),x1(br2,(rb).nr2)),bad25=x1(R25,x1((rb).x32,_br3a));if(!bad25){_ERC_FIN26(return 1u);u1 c26=x1(b25,a1(q25,x1(x1(b25,b24),_a3)));u1 b12=_HM(bu12,K),u29=x1(_HM(bu18,K),x1(b11,_HM(brc11,K))),b26=x1(x1(b22,_HM(bu5,K)),_HM(bz19,K));u1 q26=x1(x1(x1(_HM(bu1,K),b12),u29),c26),bad26=x1(x1(q26,b26),x1((rb).x432,a1((rb).nr3,_br3a)));if(!bad26){_ERC_FIN29(return 1u);STAT_INC(fin29_hits);u1 c27=x1(b26,a1(q26,x1(b26,c26))),z12v=x1(b12,_HM(brc12,K)),b15=_HM(bu15,K);u1 u30=x1(x1(b15,_HM(bu19,K)),z12v),b27=x1(x1(b23,_HM(bu6,K)),_HM(bz20,K)),s27=x1(x1(_HM(bu2,K),b13),u30);u1 R27,c28;FA1(s27,b27,c27,R27,c28);if(!x1(R27,x1((rb).x532,a1((rb).nr34,_br3a)))){_ERC_FIN28(return 1u);u1 u31=x1(x1(_HM(bu16,K),_HM(bu20,K)),z13v),u28=x1(x1(b24,bz21b),_HM(bu7,K)),s28=x1(x1(_HM(bu3,K),(u14b)),u31);u1 R28,c29;FA1(s28,u28,c28,R28,c29);if(!x1(R28,x1((rb).x632,a1((rb).nr345,_br3a)))){_ERC_FIN29B(return 1u);u1 s29v=x1(_HM(bu4,K),b15),R29=x1(x1(s29v,u29),c29);if(!x1(R29,x1((rb).x732,a1((rb).nr3456,_br3a)))){(HM)=1u;(ANY)=1u;}}}}}}while(0)
#define H932_FIN_BIT_HMDO(K,OUT,ANY,b_sv,bR22,bc23x,rb,u14b,bu1,bu2,bu3,bu4,bu5,bu6,bu7,bu10,bu11,bu12,bu13,bu15,bu16,bu18,bu19,bu20,bu22,bu23,bu24,bz7,bz19,bz20,bz21,brc11,brc12,brc13,bts24,bts25) do{_ERC_FIN25(return 1u);STAT_INC(fin25_hits);u1 _s0k=_HM(bR22,K),_chk=_HM(bc23x,K),R22=x1(_s0k,_chk),b22=_HM(bu22,K),c23=x1(_chk,a1(_s0k,x1(_chk,b22))),R23=x1((rb).rb1,a1((rb).nr0,R22));u1 b23=_HM(bu23,K),b24=_HM(bu24,K),_a2=a1(x1(R23,b23),x1(b23,c23));u1 b10v=_HM(bu10,K),b11=_HM(bu11,K),b13=_HM(bu13,K),brc13b=_HM(brc13,K),bz21b=_HM(bz21,K),z13v=x1(b13,brc13b);u1 _p24=x1(x1(_HM(bts24,K),z13v),b10v),_d=x1(_p24,_a2),_a3=a1(_d,x1(_a2,x1(b23,b24))),R24=x1(_d,b24);u1 _p25=x1(x1(_HM(bts25,K),b11),bz21b),q25=x1(_p25,_a3),b25=x1(b10v,_HM(bz7,K)),R25=x1(q25,b25);u1 br2=a1((rb).nr01,R22),_br3a=a1(x1(R24,(rb).nr2),x1(br2,(rb).nr2)),bad25=x1(R25,x1((rb).x32,_br3a));if(!bad25){_ERC_FIN26(return 1u);u1 c26=x1(b25,a1(q25,x1(x1(b25,b24),_a3)));u1 b12=_HM(bu12,K),u29=x1(_HM(bu18,K),x1(b11,_HM(brc11,K))),b26=x1(x1(b22,_HM(bu5,K)),_HM(bz19,K));u1 q26=x1(x1(x1(_HM(bu1,K),b12),u29),c26),bad26=x1(x1(q26,b26),x1((rb).x432,a1((rb).nr3,_br3a)));if(!bad26){_ERC_FIN29(return 1u);STAT_INC(fin29_hits);u1 c27=x1(b26,a1(q26,x1(b26,c26))),z12v=x1(b12,_HM(brc12,K)),b15=_HM(bu15,K);u1 u30=x1(x1(b15,_HM(bu19,K)),z12v),b27=x1(x1(b23,_HM(bu6,K)),_HM(bz20,K)),s27=x1(x1(_HM(bu2,K),b13),u30);u1 R27,c28;FA1(s27,b27,c27,R27,c28);if(!x1(R27,x1((rb).x532,a1((rb).nr34,_br3a)))){_ERC_FIN28(return 1u);u1 u31=x1(x1(_HM(bu16,K),_HM(bu20,K)),z13v),u28=x1(x1(b24,bz21b),_HM(bu7,K)),s28=x1(x1(_HM(bu3,K),(u14b)),u31);u1 R28,c29;FA1(s28,u28,c28,R28,c29);if(!x1(R28,x1((rb).x632,a1((rb).nr345,_br3a)))){_ERC_FIN29B(return 1u);u1 s29v=x1(_HM(bu4,K),b15),R29=x1(x1(s29v,u29),c29);if(!x1(R29,x1((rb).x732,a1((rb).nr3456,_br3a)))){(OUT)=(u8)((OUT)|(u8)(1u<<(K)));(ANY)=1u;}}}}}}while(0)
#define _FBDONE8(k0,k1,k2) a1((k2),a1((k1),(k0)))
#define _FBDONE4(k0,k1,k2) a1((k1),(k0))
#define _FBDONE2(k0,k1,k2) (k0)
#define _FBCDO(K,OUT,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25) H932_FIN_BIT_HMDO(K,OUT,_any,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25)
#define _FB_CALL_O(N,ID,BI,B,M,R,rb,u14b,b9,q10) {u8 _s=(M),_r=B(R22),_c=B(c23x),_out=0u,_any=0u;u8 _u1=B(u1v),_u2=B(u2),_u3=B(u3),_u4=B(u4),_u5=B(u5),_u6=B(u6),_u7=B(u7),_u10=B(u10),_u11=B(u11),_u12=B(u12),_u13=B(u13),_u15=B(u15),_u16=B(u16v),_u18=B(u18),_u19=B(u19),_u20=B(u20),_u22=B(u22),_u23=B(u23),_u24=B(u24),_z7=B(z7),_z19=B(z19),_z20=B(z20),_z21=B(z21),_r11=B(r11),_r12=B(r12),_r13=B(r13),_t24=B(t24),_t25=B(t25);u1 _k0=0u,_k1=0u,_k2=0u,_go=1u;while(_go){u8 _k=(u8)(_k0|(_k1<<1)|(_k2<<2));if(_HM(_s,_k)){_FBCDO(_k,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}_go=not1(_FBDONE##N(_k0,_k1,_k2));u1 _c1=a1(_k0,_k1);_k2=x1(_k2,_c1);_k1=x1(_k1,_k0);_k0=not1(_k0);}if(_any){h932_s2y_s##ID##_b##BI(_out,R,sd,u14b,b9,q10,cp_c);}}

#define _FBCD(K,OK,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25) H932_FIN_BIT_HMD(K,OK,_any,S,R,C,rb,u14,b1,b2,b3,b4,b5,b6,b7,b10,b11,b12,b13,b15,b16,b18,b19,b20,b22,b23,b24,z7,z19,z20,z21,rc11,rc12,rc13,t24,t25)
#define _FP2(K0,H0,K1,H1,S,R,C,...) do{if(o1(_HM(S,K0),_HM(S,K1))){if(_HM(S,K0)){_FBCD(K0,H0,S,R,C,__VA_ARGS__);}if(_HM(S,K1)){_FBCD(K1,H1,S,R,C,__VA_ARGS__);}}}while(0)
#define _F2P(...) _FP2(0,_h0,1,_h1,__VA_ARGS__);
#define _F4P(...) _F2P(__VA_ARGS__)_FP2(2,_h2,3,_h3,__VA_ARGS__);
#define _F6P(...) _F4P(__VA_ARGS__)_FP2(4,_h4,5,_h5,__VA_ARGS__);
#define _F8P(...) _F6P(__VA_ARGS__)_FP2(6,_h6,7,_h7,__VA_ARGS__);
#define _FB_T8(ID,BI,B,M,R,rb,u14b,b9,q10) {u8 _s=(M);if(_s){u8 _r=B(R22),_c=B(c23x),_out=0u,_any=0u;u8 _u1=B(u1v),_u2=B(u2),_u3=B(u3),_u4=B(u4),_u5=B(u5),_u6=B(u6),_u7=B(u7),_u10=B(u10),_u11=B(u11),_u12=B(u12),_u13=B(u13),_u15=B(u15),_u16=B(u16v),_u18=B(u18),_u19=B(u19),_u20=B(u20),_u22=B(u22),_u23=B(u23),_u24=B(u24),_z7=B(z7),_z19=B(z19),_z20=B(z20),_z21=B(z21),_r11=B(r11),_r12=B(r12),_r13=B(r13),_t24=B(t24),_t25=B(t25);u1 _h0=0u;if(_s&0x03u){if(_s&0x01u){_FBCDO((u8)0,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_s&0x02u){_FBCDO((u8)1,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}}if(_s&0x0cu){if(_s&0x04u){_FBCDO((u8)2,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_s&0x08u){_FBCDO((u8)3,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}}if(_s&0x30u){if(_s&0x10u){_FBCDO((u8)4,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_s&0x20u){_FBCDO((u8)5,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}}if(_s&0xc0u){if(_s&0x40u){_FBCDO((u8)6,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_s&0x80u){_FBCDO((u8)7,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}}if(_any){h932_s2y_s##ID##_b##BI(_out,R,sd,u14b,b9,q10,cp_c);}}}
#define _FB_F4(ID,BI,B,M,R,rb,u14b,b9,q10) {u8 _s=(M);if(_s){u8 _r=B(R22),_c=B(c23x),_out=0u,_any=0u;u8 _u1=B(u1v),_u2=B(u2),_u3=B(u3),_u4=B(u4),_u5=B(u5),_u6=B(u6),_u7=B(u7),_u10=B(u10),_u11=B(u11),_u12=B(u12),_u13=B(u13),_u15=B(u15),_u16=B(u16v),_u18=B(u18),_u19=B(u19),_u20=B(u20),_u22=B(u22),_u23=B(u23),_u24=B(u24),_z7=B(z7),_z19=B(z19),_z20=B(z20),_z21=B(z21),_r11=B(r11),_r12=B(r12),_r13=B(r13),_t24=B(t24),_t25=B(t25);u1 _h0=0u;if(_s&0x01u){_FBCDO((u8)0,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_s&0x02u){_FBCDO((u8)1,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_s&0x04u){_FBCDO((u8)2,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_s&0x08u){_FBCDO((u8)3,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_any){h932_s2y_s##ID##_b##BI(_out,R,sd,u14b,b9,q10,cp_c);}}}
#define _FB_F2(ID,BI,B,M,R,rb,u14b,b9,q10) {u8 _s=(M);if(_s){u8 _r=B(R22),_c=B(c23x),_out=0u,_any=0u;u8 _u1=B(u1v),_u2=B(u2),_u3=B(u3),_u4=B(u4),_u5=B(u5),_u6=B(u6),_u7=B(u7),_u10=B(u10),_u11=B(u11),_u12=B(u12),_u13=B(u13),_u15=B(u15),_u16=B(u16v),_u18=B(u18),_u19=B(u19),_u20=B(u20),_u22=B(u22),_u23=B(u23),_u24=B(u24),_z7=B(z7),_z19=B(z19),_z20=B(z20),_z21=B(z21),_r11=B(r11),_r12=B(r12),_r13=B(r13),_t24=B(t24),_t25=B(t25);u1 _h0=0u;if(_s&0x01u){_FBCDO((u8)0,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_s&0x02u){_FBCDO((u8)1,_out,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_any){h932_s2y_s##ID##_b##BI(_out,R,sd,u14b,b9,q10,cp_c);}}}
#define _FB_DW8(ID,BI,B,M,R,rb,u14b,b9,q10) {u8 _s=(M);if(_s){u8 _r=B(R22),_c=B(c23x),_out=0u,_any=0u;u8 _u1=B(u1v),_u2=B(u2),_u3=B(u3),_u4=B(u4),_u5=B(u5),_u6=B(u6),_u7=B(u7),_u10=B(u10),_u11=B(u11),_u12=B(u12),_u13=B(u13),_u15=B(u15),_u16=B(u16v),_u18=B(u18),_u19=B(u19),_u20=B(u20),_u22=B(u22),_u23=B(u23),_u24=B(u24),_z7=B(z7),_z19=B(z19),_z20=B(z20),_z21=B(z21),_r11=B(r11),_r12=B(r12),_r13=B(r13),_t24=B(t24),_t25=B(t25);u8 _k=0u,_sr=_s;do{u1 _b0=(u1)(_sr&1u),_b1=(u1)((_sr>>1)&1u);if(o1(_b0,_b1)){u8 _k1=(u8)(_k+1u);u1 _h0=0u,_h1=0u;if(_b0){_FBCD(_k,_h0,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_b1){_FBCD(_k1,_h1,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}_out=(u8)(_out|((u8)(_h0|(_h1<<1))<<_k));}_sr=(u8)(_sr>>2);if(!_sr)break;_k=(u8)(_k+2u);}while(1);if(_any){h932_s2y_s##ID##_b##BI(_out,R,sd,u14b,b9,q10,cp_c);}}}
#define _FB_CALL_P(N,ID,BI,B,M,R,rb,u14b,b9,q10) {u8 _s=(M);if(_s){u8 _r=B(R22),_c=B(c23x),_out=0u,_any=0u;u8 _u1=B(u1v),_u2=B(u2),_u3=B(u3),_u4=B(u4),_u5=B(u5),_u6=B(u6),_u7=B(u7),_u10=B(u10),_u11=B(u11),_u12=B(u12),_u13=B(u13),_u15=B(u15),_u16=B(u16v),_u18=B(u18),_u19=B(u19),_u20=B(u20),_u22=B(u22),_u23=B(u23),_u24=B(u24),_z7=B(z7),_z19=B(z19),_z20=B(z20),_z21=B(z21),_r11=B(r11),_r12=B(r12),_r13=B(r13),_t24=B(t24),_t25=B(t25);u8 _k=0u,_sr=_s;while(_sr){u1 _b0=(u1)(_sr&1u),_b1=(u1)((_sr>>1)&1u);if(o1(_b0,_b1)){u8 _k1=(u8)(_k+1u);u1 _h0=0u,_h1=0u;if(_b0){_FBCD(_k,_h0,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}if(_b1){_FBCD(_k1,_h1,_s,_r,_c,rb,u14b,_u1,_u2,_u3,_u4,_u5,_u6,_u7,_u10,_u11,_u12,_u13,_u15,_u16,_u18,_u19,_u20,_u22,_u23,_u24,_z7,_z19,_z20,_z21,_r11,_r12,_r13,_t24,_t25);}_out=(u8)(_out|((u8)(_h0|(_h1<<1))<<_k));}_k=(u8)(_k+2u);_sr=(u8)(_sr>>2);}if(_any){h932_s2y_s##ID##_b##BI(_out,R,sd,u14b,b9,q10,cp_c);}}}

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
_DF(0,u8_t,_FB_DW8(0,0,U8_B0,U8_B0(sv),R,rb,u14b,b9,q10))_DF(2,u4_t,_FB_F4(2,0,U4_B0,U4_B0(sv),R,rb,u14b,b9,q10))_DF(4,u4_t,_FB_F4(4,0,U4_B0,U4_B0(sv),R,rb,u14b,b9,q10))_DF(6,u2_t,_FB_F2(6,0,U2_B0,U2_B0(sv),R,rb,u14b,b9,q10))_DF(8,u8_t,_FB_CALL_P(8,8,0,U8_B0,U8_B0(sv),R,rb,u14b,b9,q10))_DF(10,u4_t,_FB_CALL_P(4,10,0,U4_B0,U4_B0(sv),R,rb,u14b,b9,q10))_DF(12,u4_t,_FB_CALL_P(4,12,0,U4_B0,U4_B0(sv),R,rb,u14b,b9,q10))_DF(14,u2_t,_FB_CALL_P(2,14,0,U2_B0,U2_B0(sv),R,rb,u14b,b9,q10))_DF(16,u16_t,_FB_CALL_P(8,16,0,U16_B0,U16_B0(sv),R,rb,u14b,b9,q10)_FB_CALL_P(8,16,1,U16_B1,U16_B1(sv),R,rb,u14b,b9,q10))_DF(18,u8_t,_FB_CALL_P(8,18,0,U8_B0,U8_B0(sv),R,rb,u14b,b9,q10))_DF(20,u8_t,_FB_CALL_P(8,20,0,U8_B0,U8_B0(sv),R,rb,u14b,b9,q10))_DF(22,u4_t,_FB_CALL_P(4,22,0,U4_B0,U4_B0(sv),R,rb,u14b,b9,q10))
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
#define _U8(L,M,H,N,S,C) u1 L=x1(S,C),M=a1(S,C),N=o1(S,C);
#define _ZF(P,Z,W,U,S,C) u1 P=x1(U,S),Z=x1(P,C),W=x1(S,a1(P,x1(S,C)));
#define _SC_SR u1 sc0=(u1)(cw2&1),sc1=(u1)((cw2>>1)&1),sc2=(u1)((cw2>>2)&1),sc3=(u1)((cw2>>3)&1),sc4=(u1)((cw2>>4)&1),sc5=(u1)((cw2>>5)&1),sc6=(u1)((cw2>>6)&1),sc7=(u1)((cw2>>7)&1),sc8=(u1)((cw2>>8)&1);u1 sr0=(u1)((R_h>>0)&1),sr1=(u1)((R_h>>1)&1),sr2=(u1)((R_h>>2)&1),sr3=(u1)((R_h>>3)&1),sr4=(u1)((R_h>>4)&1),sr5=(u1)((R_h>>5)&1),sr6=(u1)((R_h>>6)&1),sr7=(u1)((R_h>>7)&1);
#define _HFR2(V,SI,RH,RL,B9,UB) do{ \
V##_t _z21l=V##_n(z21_h0); \
if(h932_fin_s##SI(Sh,R22_Xh,c23x_Xh,(RH),rh,(u8)(SI##u),UB,B9,0u,u1v,u2,u3,u4,u59,u6,u7,uA0,u11_X,u12_X,A3h,u15,u16v,j1,u19,u20,u22_X,u23_X,A4h,j2,z19fl,z20,z21_h0,R0,X2,X4,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
if(h932_fin_s##SI(Sl,R22_Xl,c23x_Xl,(RL),rl,(u8)((SI##u)+1),UB,B9,1u,u1v,u2,u3,u4,u59,u6,u7,uA1,u11_X,u12_X,A3l,u15,u16v,j1,u19,u20,u22_X,u23_X,A4l,j2,z19fl,z20,z21_h0,R1,X3,X5,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
V##_t _u11,_u12,_u22,_u23,_h3,_l3,_h4,_l4,_r2,_r3,_r4,_r5; \
if(!pb){_u11=u11_X;_u12=u12_X;_u22=u22_X;_u23=u23_X;_h3=A3h;_l3=A3l;_h4=A4h;_l4=A4l;_r2=X2;_r3=X3;_r4=X4;_r5=X5;} \
else{_u11=u11_Y;_u12=u12_Y;_u22=u22_Y;_u23=u23_Y;_h3=B3h;_l3=B3l;_h4=B4h;_l4=B4l;_r2=Y2;_r3=Y3;_r4=Y4;_r5=Y5;} \
if(h932_fin_s##SI(Th,R22_Yh,c23x_Yh,(RH),rh,(u8)(SI##u),UB,B9,1u,u1v,u2,u3,u4,u59,u6,u7,uA1,_u11,_u12,_h3,u15,u16v,j1,u19,u20,_u22,_u23,_h4,j2,z19fl,z20,_z21l,R1,_r3,_r5,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
if(h932_fin_s##SI(Tl,R22_Yl,c23x_Yl,(RL),rl,(u8)((SI##u)+1),UB,B9,0u,u1v,u2,u3,u4,u59,u6,u7,uA0,_u11,_u12,_l3,u15,u16v,j1,u19,u20,_u22,_u23,_l4,j2,z19fl,z20,_z21l,R0,_r2,_r4,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
}while(0)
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
if(h932_fin_s##SI(sv_q,R22_q,c23x_q,R_q,rb_q,sid_q,UB,B9,q_b10,u1v,u2,u3,u4,u59,u6,u7,u10_q,u11_q,u12_q,u13_q,u15,u16v,j1,u19,u20,u22_q,u23_q,u24_q,j2,z19fl,z20,z21_q,rc11_q,rc12_q,rc13_q,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
q_y=x1(q_y,q_lo);q_lo=not1(q_lo);q_r>>=1;}}while(0)
#define _HFRA(SI,RH,RL,B9,UB) _HFR(_CUR_V,SI,RH,RL,B9,UB)
#define _HF(SI,RH,RL,B9,UB) \
if(h932_fin_s##SI(Sh,R22_Xh,c23x_Xh,(RH),rh,(u8)(SI##u),UB,B9,0,u1v,u2,u3,u4,u59,u6,u7,uA0,u11_X,u12_X,A3h,u15,u16v,j1,u19,u20,u22_X,u23_X,A4h,j2,z19fl,z20,z21_h0,R0,X2,X4,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
if(h932_fin_s##SI(Sl,R22_Xl,c23x_Xl,(RL),rl,(u8)((SI##u)+1),UB,B9,1,u1v,u2,u3,u4,u59,u6,u7,uA1,u11_X,u12_X,A3l,u15,u16v,j1,u19,u20,u22_X,u23_X,A4l,j2,z19fl,z20,z21_h0,R1,X3,X5,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
if(h932_fin_s##SI(Th,R22_Yh,c23x_Yh,(RH),rh,(u8)(SI##u),UB,B9,1,u1v,u2,u3,u4,u59,u6,u7,uA1,u11_Y,u12_Y,B3h,u15,u16v,j1,u19,u20,u22_Y,u23_Y,B4h,j2,z19fl,z20,z21_l0,R1,Y3,Y5,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;} \
if(h932_fin_s##SI(Tl,R22_Yl,c23x_Yl,(RL),rl,(u8)((SI##u)+1),UB,B9,0,u1v,u2,u3,u4,u59,u6,u7,uA0,u11_Y,u12_Y,B3l,u15,u16v,j1,u19,u20,u22_Y,u23_Y,B4l,j2,z19fl,z20,z21_l0,R0,Y2,Y4,t4,t5,cp_c)){return 1;}if(S2C_CUR_DONE){return 0;}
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
P##kc=VX(VB((u1)(((RH)>>21)&1)),s_b20);P##p18=_p18;P##p19=_p19;P##P20=_P20;P##p00=_p00;P##hp18=_hp18; \
P##q0=L(H##_x(s_h18,_hu14));P##P210=VA(_P20,_p00);P##P211=VX(_P20,P##P210);P##q2=L(H##_a(_hp18,_hu14));P##q21=VX(P##q2,_p18);}while(0)
#define _HB0(VT,VX,VA,VB,H,HT,L,LO,JN,RH) \
HT b_h187=H##_x(s_h18,p_z7),b_hj8=H##_x(H##_x(b_h187,p_u4),s_h63),b_ht22=H##_x(H##_x(b_h187,p_u8l),s_hkw),b_hr8=H##_b((u1)(((RH)>>8)&1)),b_pp8l=H##_x(p_u8l,b_hr8),b_pz8l=H##_x(b_pp8l,p_cz),b_pkwz8l=H##_x(s_hkw,b_pz8l),b_pts23l=H##_x(H##_x(s_h19,s_hkx),b_pkwz8l); \
VT b_r8=VB((u1)(((RH)>>8)&1)),b_cz9=VX(b_r8,VA(JN(b_pp8l),VX(b_r8,L(p_cz)))),b_r9=VB((u1)(((RH)>>9)&1)),b_p90=VX(s_u90,b_r9),b_z90=VX(b_p90,b_cz9),b_j3=VX(b_r9,b_cz9),b_jf=VX(b_r9,VA(b_p90,b_j3)),b_jg=VX(b_jf,b_j3),b_kwz8=JN(b_pkwz8l),b_kxz9=VX(s_kx,b_z90),b_kt=VX(b_kxz9,u6_w),b_t2=JN(b_ht22),b_t3=JN(b_pts23l),b_t4=VX(b_kxz9,s_u00),_duA=VX(s_k8,s_k9),_dke=VX(s_ke,s_kf),_sk8_t2=VX(s_k8,b_t2),_sk9_t2=VX(s_k9,b_t2); \
HT b_pcz9l=LO(b_cz9);
#define _HB1D(P,VT) VT P##q1,P##ksp,P##u59,P##q4,P##q5,P##z0p,P##z0p1,P##u5p,P##u6p,P##p6p,P##c7p,P##kn,P##U2p,P##U3p,P##U1p,P##U0p,P##u5q,P##u6q,P##p6q,P##p15s,P##P17s,P##p18,P##P20,P##rc20,P##kg,P##r21h,P##kc,P##kd;
#define _HB1X(P,VT,HT) VT P##p19,P##P20,P##p00,P##ky,P##rc20,P##kg,P##q3;HT P##hksp;
#define _HB1C(P,VT,SV,VX,VA,VO,VN,VB,H,HT,L,RH,AP,SAVE7) do{ \
u1 _r14=(u1)(((RH)>>14)&1),_r15=(u1)(((RH)>>15)&1),_r16=(u1)(((RH)>>16)&1),_r17=(u1)(((RH)>>17)&1),_r18=(u1)(((RH)>>18)&1),_r19=(u1)(((RH)>>19)&1),_r20=(u1)(((RH)>>20)&1),_r21=(u1)(((RH)>>21)&1); \
HT _hu14=H##_b(_r14),_hr18=H##_b(_r18),_hr17=H##_b(_r17),_hp18=AP##hp18,_hc18u=H##_x(b_hj8,_hr18),_hc18p=H##_x(_hc18u,_hu14),_hksp=H##_x(_hr17,_hc18p),_hc19u=H##_x(_hr18,H##_a(_hp18,H##_x(_hr18,_hc18u))); \
VT _p18=AP##p18,_p19=AP##p19,_P20=AP##P20,_p00=AP##p00,_P210=AP##P210,_P211=AP##P211,_q2=AP##q2,_q3=VA(_P20,VB(_r14)); \
VT _kc=AP##kc,_kd=VX(_kc,s_u90),_c9u=L(_hc19u),_r19v=VB(_r19),_r20v=VB(_r20),_c0u=(_r19?VO(s_u19,_c9u):VA(s_u19,_c9u)),_rc20=VX(_r20v,_c0u),_kg=(_r20?VO(s_u00,_c0u):VA(s_u00,_c0u)),_kh=VX(_kg,_rc20),_ky=VX(_p00,_c0u); \
P##q1=L(H##_x(p_z7,_hu14));P##ksp=L(_hksp);P##u59=VX(u5_w,VX(_p19,_c9u));P##q4=VX(_kc,_kg);P##q5=VX(_kd,_kh);P##z0p=VX(_ky,_q3);P##z0p1=VX(P##z0p,_P20); \
P##u5p=VX(VX(b_kwz8,P##u59),_q2);P##u6p=VX(b_kt,P##z0p);VT _r16v=VB(_r16),_jh=VB(x1(_r15,_r14)),_ji=VB(a1(_r14,_r15)); \
P##p6p=VX(_r16v,P##u6p);VT _z5p=VX(P##u5p,_jh),_c6p=VO(_ji,VA(P##u5p,_jh)),_z6p=VX(P##p6p,_c6p); \
P##c7p=(_r16?VO(P##u6p,_c6p):VA(P##u6p,_c6p));P##kn=VX(VB(_r17),P##c7p); \
P##U2p=VX(s_j6,_z5p);P##U3p=VX(s_j7,_z6p);P##U1p=VX(P##U2p,s_kw);P##U0p=VX(P##U3p,s_kx); \
P##u5q=VX(P##u5p,_p18);P##u6q=VX(P##u6p,_P20);P##p6q=VX(_r16v,P##u6q);P##p15s=VX(VB(_r15),P##u5q);P##P17s=VA(P##p15s,P##p6q); \
P##p18=_p18;P##P20=_P20;P##rc20=_rc20;P##kg=_kg;P##r21h=VB(_r21);P##kc=_kc;P##kd=_kd;SAVE7}while(0)
#define _HS7(P,VT,HT) P##p19=_p19;P##P20=_P20;P##p00=_p00;P##ky=_ky;P##rc20=_rc20;P##kg=_kg;P##q3=_q3;P##hksp=_hksp;
#define _HCB0(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP) \
{VT u22_X=U2p,u22_Y=U2p,u23_X=U3p,u23_Y=U3p,u11_X=U1p,u11_Y=U1p,u12_X=U0p,u12_Y=U0p,X2=VX(kl,VA(P1p,R0)),dX=VA(P1p,dc11),X3=VX(X2,dX),X4=VX(km,VA(P2p,X2)),X5=VX(X4,VA(P2p,dX)),Y2=X2,Y3=X3,Y4=X4,Y5=X5,Z7h=VX(p17_h,c7p),A4h=VX(u30,Z7h),A4l=VN(A4h),A3h=VX(A4h,u13p),A3l=VN(A3h),B4h=A4h,B4l=A4l,B3h=A3h,B3l=A3l,Eh=VX(ks,VA(p17_h,kn)),El=VX(Eh,kn),P3h=VX(r13,A3h),Fh=VX(kq,VA(P3h,X4)),Fl=VX(kq,VA(VN(P3h),X5)),Gh=VX(kr,VA(P3h,X5)),Gl=VX(kr,VA(VN(P3h),X4)),S0=VX(t29,X2),S1=VX(S0,dX),R22_Xh=VX(s0,Ch),c23x_Xh=VA(VX(Ch,U2p),n0),R22_Xl=VX(s1,Cl),c23x_Xl=VA(VX(Cl,U2p),n1),R22_Yh=VX(s1,Dh),c23x_Yh=VA(VX(Dh,U2p),n1),R22_Yl=VX(s0,Dl),c23x_Yl=VA(VX(Dl,U2p),n0),Sh=VN(VO(VO(Eh,Fh),VX(VX(S0,c23x_Xh),VA(w_n0,R22_Xh)))),Sl=VN(VO(VO(El,Fl),VX(VX(VX(S1,rb1_hl),c23x_Xl),VA(x_n0,R22_Xl)))),Th=VN(VO(VO(Eh,Gh),VX(VX(S1,c23x_Yh),VA(w_n0,R22_Yh)))),Tl=VN(VO(VO(El,Gl),VX(VX(VX(S0,rb1_hl),c23x_Yl),VA(x_n0,R22_Yl))));_HF(SI,RH,RL,b9,ub)}
#define _HCB1(VT,VX,VA,VO,VN,VB,SI,RH,RL,AP,BP) \
{VT z15_X=VX(p15_s,cX),c16_X=VX(r15,VA(p15_s,VX(r15,cX))),z16_X=VX(p16,c16_X),c17_X=VX(r16,VA(p16,VX(r16,c16_X))),u22_X=VX(j6,z15_X),u22_Y=VN(u22_X),u23_X=VX(j7,z16_X),u23_Y=VX(u23_X,p15_s),u11_X=VX(u22_X,kw),u11_Y=VN(u11_X),u12_X=VX(u23_X,kx),u12_Y=VX(u12_X,p15_s),p11_X=VX(r11,u11_X),p12_X=VX(r12,u12_X),p12_Y=VX(p12_X,p15_s),X2=VX(kl,VA(p11_X,R0)),dX=VA(p11_X,dc11),X3=VX(X2,dX),Y2=VX(X2,R0),dY=VX(dc11,dX),Y3=VX(Y2,dY),X4=VX(km,VA(p12_X,X2)),X5=VX(X4,VA(p12_X,dX)),Y4=VX(km,VA(p12_Y,Y2)),Y5=VX(Y4,VA(p12_Y,dY)),Z7h=VX(p17_h,c17_X),A4h=VX(u30,Z7h),A4l=VN(A4h),A3h=VX(A4h,u13p),A3l=VN(A3h),B4h=VX(A4h,P17_s),B4l=VN(B4h),B3h=VX(A3h,P17_s),B3l=VN(B3h),ko=VX(r17,c17_X),kp=VX(ko,P17_s),_et=VA(ks,p17_h),_ent=VN(_et),Eh=VA(_et,ko),El=VA(_ent,ko),Ej=VA(_et,kp),bd18_Yl=VA(_ent,kp),P3h=VX(r13,A3h),P3y=VX(P3h,P17_s),Fh=VX(kq,VA(P3h,X4)),Fl=VX(kq,VA(VN(P3h),X5)),Gh=VX(kr,VA(P3y,Y5)),Gl=VX(kr,VA(VN(P3y),Y4)),S2=VX(t29,X2),s23u_X1=VX(S2,dX),s23u_Y0=VX(S2,R0),S3=VX(s23u_Y0,dY),R22_Xh=VX(s0,Ch),c23x_Xh=VA(VX(Ch,u22_X),n0),R22_Xl=VX(s1,Cl),c23x_Xl=VA(VX(Cl,u22_X),n1),R22_Yh=VX(s1,Dh),c23x_Yh=VA(VN(VX(Dh,u22_X)),n1),R22_Yl=VX(s0,Dl),c23x_Yl=VA(VN(VX(Dl,u22_X)),n0),Sh=VN(VO(VO(Eh,Fh),VX(VX(S2,c23x_Xh),VA(w_n0,R22_Xh)))),Sl=VN(VO(VO(El,Fl),VX(VX(VX(s23u_X1,rb1_hl),c23x_Xl),VA(x_n0,R22_Xl)))),Th=VN(VO(VO(Ej,Gh),VX(VX(S3,c23x_Yh),VA(w_n0,R22_Yh)))),Tl=VN(VO(VO(bd18_Yl,Gl),VX(VX(VX(s23u_Y0,rb1_hl),c23x_Yl),VA(x_n0,R22_Yl))));_HF(SI,RH,RL,b9,ub)}
#define _HCS0(VT,VX,VA,VO,VN,VB) \
{VT u22_X_=U2p,u22_Y_=U2p,u23_X_=U3p,u23_Y_=U3p,u11_X_=U1p,u11_Y_=U1p,u12_X_=U0p,u12_Y_=U0p,X2_=VX(kl,VA(P1p,R0)),dX_=VA(P1p,dc11),X3_=VX(X2_,dX_),X4_=VX(km,VA(P2p,X2_)),X5_=VX(X4_,VA(P2p,dX_)),Z7h_=VX(p17_h,c7p),A4h_=VX(u30,Z7h_),A3h_=VX(A4h_,u13p),Eh_=VX(ks,VA(p17_h,kn)),El_=VX(Eh_,kn),P3h_=VX(r13,A3h_),Fh_=VX(kq,VA(P3h_,X4_)),Gh_=VX(kr,VA(P3h_,X5_)),nFl_=VX(Gh_,X5_),nGl_=VX(Fh_,X4_),S0_=VX(t29,X2_),S1_=VX(S0_,dX_),R22_Xh_=s0,c23x_Xh_=Ch,R22_Xl_=s1,c23x_Xl_=Cl,R22_Yh_=s1,c23x_Yh_=Dh,R22_Yl_=s0,c23x_Yl_=Dl;u22_X=u22_X_;u22_Y=u22_Y_;u23_X=u23_X_;u23_Y=u23_Y_;u11_X=u11_X_;u11_Y=u11_Y_;u12_X=u12_X_;u12_Y=u12_Y_;X2=X2_;X3=X3_;X4=X4_;X5=X5_;Y2=X2_;Y3=X3_;Y4=X4_;Y5=X5_;A4h=A4h_;A4l=VN(A4h_);A3h=A3h_;A3l=VN(A3h_);B4h=A4h_;B4l=A4l;B3h=A3h_;B3l=A3l;R22_Xh=R22_Xh_;c23x_Xh=c23x_Xh_;R22_Xl=R22_Xl_;c23x_Xl=c23x_Xl_;R22_Yh=R22_Yh_;c23x_Yh=c23x_Yh_;R22_Yl=R22_Yl_;c23x_Yl=c23x_Yl_;VT _zXh,_zXl,_zYh,_zYl;if(!rh.nr0){if(!rl.nr0){_zXh=VX(S0_,VA(VX(Ch,U2p),n0));_zYh=VX(S1_,VA(VX(Dh,U2p),n1));_zXl=VX(VX(S1_,rb1_hl),VA(VX(Cl,U2p),n1));_zYl=VX(VX(S0_,rb1_hl),VA(VX(Dl,U2p),n0));}else{VT _nU2=VN(U2p);_zXh=VX(S0_,VA(VX(Ch,U2p),n0));_zYh=VX(S1_,VA(VX(Dh,U2p),n1));_zXl=VX(VX(VX(S1_,U2p),rb1_hl),VA(s1,VX(_nU2,Cl)));_zYl=VX(VX(VX(S0_,U2p),rb1_hl),VA(s0,VX(_nU2,Dl)));}}else{VT _nU2=VN(U2p),_t0=VX(S0_,U2p),_t1=VX(S1_,U2p);_zXh=VX(_t0,VA(s0,VX(_nU2,Ch)));_zYh=VX(_t1,VA(s1,VX(_nU2,Dh)));if(!rl.nr0){_zXl=VX(VX(S1_,rb1_hl),VA(VX(Cl,U2p),n1));_zYl=VX(VX(S0_,rb1_hl),VA(VX(Dl,U2p),n0));}else{_zXl=VX(VX(_t1,rb1_hl),VA(s1,VX(_nU2,Cl)));_zYl=VX(VX(_t0,rb1_hl),VA(s0,VX(_nU2,Dl)));}}Sh=VN(VO(VO(Eh_,Fh_),_zXh));Sl=VA(nFl_,VN(VO(El_,_zXl)));Th=VN(VO(VO(Eh_,Gh_),_zYh));Tl=VA(nGl_,VN(VO(El_,_zYl)));}
#define _HCS1(VT,VX,VA,VO,VN,VB) \
{VT c16_X;if(r15b){c16_X=VO(VN(p15_s),cX);}else{c16_X=VA(p15_s,cX);}VT z16_X=VX(p16,c16_X),c17_X;if(r16b){c17_X=VO(VN(p16),c16_X);}else{c17_X=VA(p16,c16_X);}VT u22_X_=VX(j6_p15,cX),u23_X_=VX(j7,z16_X),u11_X_=VX(u22_X_,kw),u12_X_=VX(u23_X_,kx),p11_X=VX(r11,u11_X_),p12_X=VX(r12,u12_X_),p12_Y=VX(p12_X,p15_s),X2_=VX(kl,VA(p11_X,R0)),dX_=VA(p11_X,dc11),X3_=VX(X2_,dX_),Y2_=VX(X2_,R0),dY=VX(dc11,dX_),Y3_=VX(Y2_,dY),X4_=VX(km,VA(p12_X,X2_)),X5_=VX(X4_,VA(p12_X,dX_)),Y4_=VX(km,VA(p12_Y,Y2_)),Y5_=VX(Y4_,VA(p12_Y,dY)),Z7h=VX(p17_h,c17_X),A4h_=VX(u30,Z7h),A3h_=VX(A4h_,u13p),B4h_=VX(A4h_,P17_s),B3h_=VX(A3h_,P17_s),ko=VX(r17,c17_X),kp=VX(ko,P17_s),Eh_=VX(ks,VA(p17_h,ko)),Ej=VX(ks,VA(p17_h,kp)),P3h=VX(r13,A3h_),P3y=VX(P3h,P17_s),Fh=VX(kq,VA(P3h,X4_)),Fl=VX(kq,VA(VN(P3h),X5_)),Gh=VX(kr,VA(P3y,Y5_)),Gl=VX(kr,VA(VN(P3y),Y4_)),S2=VX(t29,X2_),s23u_X1=VX(S2,dX_),s23u_Y0=VX(S2,R0),S3=VX(s23u_Y0,dY),R22_Xh_=s0,c23x_Xh_=Ch,R22_Xl_=s1,c23x_Xl_=Cl,R22_Yh_=s1,c23x_Yh_=Dh,R22_Yl_=s0,c23x_Yl_=Dl;u22_X=u22_X_;u22_Y=VN(u22_X_);u23_X=u23_X_;u23_Y=VX(u23_X_,p15_s);u11_X=u11_X_;u11_Y=VN(u11_X_);u12_X=u12_X_;u12_Y=VX(u12_X_,p15_s);X2=X2_;X3=X3_;X4=X4_;X5=X5_;Y2=Y2_;Y3=Y3_;Y4=Y4_;Y5=Y5_;A4h=A4h_;A4l=VN(A4h_);A3h=A3h_;A3l=VN(A3h_);B4h=B4h_;B4l=VN(B4h_);B3h=B3h_;B3l=VN(B3h_);R22_Xh=R22_Xh_;c23x_Xh=c23x_Xh_;R22_Xl=R22_Xl_;c23x_Xl=c23x_Xl_;R22_Yh=R22_Yh_;c23x_Yh=c23x_Yh_;R22_Yl=R22_Yl_;c23x_Yl=c23x_Yl_;VT _zXh,_zXl,_zYh,_zYl,_u22n=VN(u22_X_);if(!rh.nr0){_zXh=VX(S2,VA(VX(Ch,u22_X_),n0));_zYh=VX(S3,VA(VX(Dh,_u22n),n1));}else{_zXh=VX(VX(S2,u22_X_),VA(s0,VX(_u22n,Ch)));_zYh=VX(VX(S3,_u22n),VA(s1,VX(u22_X_,Dh)));}if(!rl.nr0){_zXl=VX(VX(s23u_X1,rb1_hl),VA(VX(Cl,u22_X_),n1));_zYl=VX(VX(s23u_Y0,rb1_hl),VA(VX(Dl,_u22n),n0));}else{_zXl=VX(VX(VX(s23u_X1,rb1_hl),u22_X_),VA(s1,VX(_u22n,Cl)));_zYl=VX(VX(VX(s23u_Y0,rb1_hl),_u22n),VA(s0,VX(u22_X_,Dl)));}Sh=VN(VO(VO(Eh_,Fh),_zXh));Sl=VN(VO(VO(VX(Eh_,ko),Fl),_zXl));Th=VN(VO(VO(Ej,Gh),_zYh));Tl=VN(VO(VO(VX(Ej,kp),Gl),_zYl));}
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
u1 r10b=(u1)(((RH)>>10)&1),r11b=rh.r11,r12b=rh.r12,r13b=rh.r13,r15b=AP##r15,r16b=AP##r16; \
VT r10=VB(r10b),r11=VB(r11b),r12=VB(r12b),r13=VB(r13b),r15=VB(AP##r15),r16=VB(AP##r16),r17=VB(AP##r17),kk=VB(x1(r10b,r11b)),kl=VB(x1(r11b,r12b)),km=VB(x1(r12b,r13b)),w_n0=VB(rh.nr0),x_n0=VB(rl.nr0),rb1_hl=VB(x1(rh.rb1,rl.rb1)),b_j4=VX(VX(b_t3,VB(rh.rb1)),s_u90),u1v=u1v_w,u2=u2_w,u3=u3_w,u4=u4_w,u59=BP##u59,u6=u6_w,u7=u7_w; \
VT j9=VX(s_k8,r10),jb=VX(j9,b_jf),ka=VX(r10,b_jf),k0=VX(kk,VA(j9,ka)),k2=VX(k0,ka),k4=VX(_sk8_t2,k0),k6=VX(VN(k4),ka),ja=VX(s_k9,r10),jc=VX(ja,b_jg),kb=VX(r10,b_jg),k1=VX(kk,VA(ja,kb)),k3=VX(k1,kb),k5=VX(_sk9_t2,k1),k7=VX(VN(k5),kb); \
VT q6=VX(VX(s_kv_u7,jb),BP##q4),q7=VX(VX(VN(s_kv_u7),jc),BP##q5),P1p=VX(r11,BP##U1p),P2p=VX(r12,BP##U0p),u19=s_u19,t4=b_t4,t5=s_t5,c7p=BP##c7p,kn=BP##kn,kw=s_kw,kx=s_kx,j6=s_j6,j7=s_j7,p15_s=BP##p15s,j6_p15=VX(j6,p15_s),P17_s=BP##P17s,U2p=BP##U2p,U3p=BP##U3p,U1p=BP##U1p,U0p=BP##U0p; \
VT _dR0=VX(k0,k1),_dR1=VX(k2,k3),_ddc=b_j3,_ds0=VX(k4,k5),_ds1=VX(k6,k7),_dki=VX(s_u90,BP##rc20),_dkj=VX(q6,q7),_dkc=s_u90,_r21kg=VX(BP##r21h,BP##kg); \
u1 ub=AP##r14;VT u14=VB(ub),j1=AP##q0,j2=BP##q1,z19fl=AP##q2,u15=BP##u5p,z20_0=BP##z0p,u16v=BP##u6p,p16=BP##p6p,ks=BP##ksp,_crwp=s_ke; \
u1 pb=0u;while(1){ \
VT t29=b_j4,u20=s_u00,u13p=s_kv,u30=s_j5,z20=z20_0,uA0=s_k8,R0=k0,R1=k2,dc11=ka,s0=k4,s1=k6,P21=AP##P210,ki=BP##q4,kj=q6,kcd=BP##kc,_crwb=_crwp,_rcb=_r21kg; \
u1 b9=0u;while(1){VT uA1=VN(uA0),n0=VN(s0),n1=VN(s1),j0=VA(P21,u14),z21_h0=VX(ki,j0),z21_l0=VN(z21_h0),u17_h=VX(kj,j0),p17_h=VX(r17,u17_h),cX=VX(_crwb,u17_h),kq=VX(r13,cX),kr=VN(kq); \
VT _rc=VX(_rcb,j0),Ch=VX(BP##r21h,VA(kcd,_rc)),Dh=VX(Ch,_rc),Cl=VX(Ch,VN(kcd)),Dl=VX(Dh,kcd); \
BODY \
if(b9)break;t29=VN(t29);u20=VN(u20);u13p=VN(u13p);u30=VN(u30);z20=VN(z20);uA0=VX(uA0,_duA);R0=VX(R0,_dR0);R1=VX(R1,_dR1);dc11=VX(dc11,_ddc);s0=VX(s0,_ds0);s1=VX(s1,_ds1);P21=VX(P21,BP##P20);ki=VX(ki,_dki);kj=VX(kj,_dkj);kcd=VX(kcd,_dkc);_crwb=VX(_crwb,_dke);_rcb=VX(_rcb,BP##rc20);b9=1u;} \
if(pb)break;ub=not1(ub);u14=VN(u14);j1=VN(j1);j2=VN(j2);ks=VN(ks);z19fl=VX(z19fl,BP##p18);u15=VX(u15,BP##p18);z20_0=VX(z20_0,BP##P20);u16v=VX(u16v,BP##P20);p16=VX(p16,BP##P20);_crwp=VN(_crwp);pb=1u;}}while(0)
#define _H7AD(P,HT) HT P##q0,P##q1,P##kc,P##p18,P##ksp,P##p19,P##u59,P##P20,P##p00,P##ky,P##rc20,P##kg,P##P210,P##q4,P##q2,P##q3,P##z0p,P##z0p1,P##q21,P##r21v;u1 P##r14,P##r15,P##r16,P##r17;
#define _H7AF(HI,AP,BP,BX,D) do{ \
D##q0=AP##hq0;D##q1=HI(BP##q1);D##kc=HI(AP##kc);D##p18=AP##hp18;D##ksp=BX##hksp;D##p19=HI(BX##p19);D##u59=HI(BP##u59);D##P20=HI(BX##P20);D##p00=HI(BX##p00);D##ky=HI(BX##ky);D##rc20=HI(BX##rc20);D##kg=HI(BX##kg);D##P210=HI(AP##P210);D##q4=HI(BP##q4);D##q2=HI(AP##q2);D##q3=HI(BX##q3);D##z0p=HI(BP##z0p);D##z0p1=HI(BP##z0p1);D##q21=HI(AP##q21);D##r21v=HI(BP##r21h);D##r14=AP##r14;D##r15=AP##r15;D##r16=AP##r16;D##r17=AP##r17;}while(0)
#define _H7AC(H,HT,HX,HA,HN,HB,RH7,D) do{ \
D##r14=(u1)(((RH7)>>14)&1);D##r15=(u1)(((RH7)>>15)&1);D##r16=(u1)(((RH7)>>16)&1);D##r17=(u1)(((RH7)>>17)&1); \
u1 _r18=(u1)(((RH7)>>18)&1),_r19=(u1)(((RH7)>>19)&1),_r20=(u1)(((RH7)>>20)&1),_r21=(u1)(((RH7)>>21)&1); \
HT _r14v=HB(D##r14),_r17v=HB(D##r17),_r18v=HB(_r18),_r19v=HB(_r19),_r20v=HB(_r20),_r21v=HB(_r21); \
D##q0=HX(s_h18,_r14v);D##q1=HX(p_z7,_r14v);D##kc=HX(_r21v,s_pb20);D##p18=HX(_r18v,s_h18); \
D##p19=HX(_r19v,HN(s_h19));HT _c8u=HX(b_hj8,_r18v),_c9u=HX(_r18v,HA(D##p18,HX(_r18v,_c8u))),_c0u=HX(_r19v,HA(D##p19,HX(_r19v,_c9u))); \
D##ksp=HX(_r17v,HX(_c8u,_r14v));D##u59=HX(p_u5,HX(D##p19,_c9u));D##P20=HA(D##p18,D##p19);D##p00=HX(_r20v,s_pu200);D##ky=HX(D##p00,_c0u);D##rc20=HX(_r20v,_c0u);D##kg=HX(_r20v,HA(D##p00,D##rc20));D##P210=HA(D##P20,D##p00);D##q4=HX(D##kc,D##kg);D##q2=HA(D##p18,_r14v);D##q3=HA(D##P20,_r14v);D##z0p=HX(D##ky,D##q3);D##z0p1=HX(D##z0p,D##P20);D##q21=HX(D##q2,D##p18); \
D##r21v=_r21v;}while(0)
#define _H7BD(P,HT) HT P##u5p,P##u6p,P##p6p,P##c7p,P##kn,P##U2p,P##U3p,P##U1p,P##U0p,P##u5q,P##u6q,P##p6q,P##p15s,P##P17s;
#define _H7B0(H,HT,HX,HA,HN,HB,RH7) \
HT b7_cz9=HX(b_pcz9l,HN(b_pp8l)),b7_r9=HB((u1)(((RH7)>>9)&1)),b7_p90=HX(s_pu90,b7_r9),b7_z90=HX(b7_p90,b7_cz9),b7_jf=HX(b7_r9,HA(b7_p90,HX(b7_r9,b7_cz9))),b7_kxz9=HX(HN(s_hkx),b7_z90),b7_kt=HX(b7_kxz9,p_u6),b7_t4=HX(b7_kxz9,s_pu200);
#define _H7BC(H,HT,HX,HA,HO,HN,HB,A7,B7) do{ \
HT _r16=HB(A7##r16),_jh=HB(x1(A7##r15,A7##r14)),_ji=HB(a1(A7##r14,A7##r15)); \
B7##u5p=HX(HX(b_pkwz8l,A7##u59),A7##q2);B7##u6p=HX(b7_kt,A7##z0p);B7##p6p=HX(_r16,B7##u6p); \
HT _z5p=HX(B7##u5p,_jh),_c6p=HO(_ji,HA(B7##u5p,_jh)),_z6p=HX(B7##p6p,_c6p); \
B7##c7p=HX(_r16,HA(B7##p6p,HX(_r16,_c6p)));B7##kn=HX(HB(A7##r17),B7##c7p); \
B7##U2p=HX(s_hj6,_z5p);B7##U3p=HX(HN(s_hj7),_z6p);B7##U1p=HX(B7##U2p,s_hkw);B7##U0p=HX(B7##U3p,HN(s_hkx)); \
B7##u5q=HX(B7##u5p,A7##p18);B7##u6q=HX(B7##u6p,A7##P20);B7##p6q=HX(_r16,B7##u6q);B7##p15s=HX(HB(A7##r15),B7##u5q);B7##P17s=HA(B7##p15s,B7##p6q);}while(0)
#define _H7C(H,HT,SV,HX,HA,HO,HN,HB,SI,RH7,RL7,A7,B7,BODY) do{ \
h930_rbit_t rh=h930_prep_rbits((RH7)),rl=h930_prep_rbits((RL7)); \
u1 r10b=(u1)(((RH7)>>10)&1),r11b=rh.r11,r12b=rh.r12,r13b=rh.r13,r15b=A7##r15,r16b=A7##r16,b9=0u; \
HT r10=HB(r10b),r11=HB(r11b),r12=HB(r12b),r13=HB(r13b),r15=HB(A7##r15),r16=HB(A7##r16),r17=HB(A7##r17),kk=HB(x1(r10b,r11b)),kl=HB(x1(r11b,r12b)),km=HB(x1(r12b,r13b)),w_n0=HB(rh.nr0),x_n0=HB(rl.nr0),rb1_hl=HB(x1(rh.rb1,rl.rb1)),u1v=p_u1,u2=p_u2,u3=p_u3,u4=p_u4,u59=A7##u59,u6=p_u6,u7=p_u7; \
HT j9=HX(s_pk8,r10),jb=HX(j9,b7_jf),ka=HX(r10,b7_jf),k0=HX(kk,HA(j9,ka)),k2=HX(k0,ka),k4=HX(HN(b_ht22),HX(s_pk8,k0)),k6=HX(HN(k4),ka),q6=HX(HX(s_pkv_u7,jb),A7##q4),P1p=HX(r11,B7##U1p),P2p=HX(r12,B7##U0p),u19=HN(s_h19),t4=b7_t4,t5=s_ht25,c7p=B7##c7p,kn=B7##kn,kw=s_hkw,kx=HN(s_hkx),j6=s_hj6,j7=HN(s_hj7),p15_s=B7##p15s,j6_p15=HX(j6,p15_s),P17_s=B7##P17s,U2p=B7##U2p,U3p=B7##U3p,U1p=B7##U1p,U0p=B7##U0p,uA0=s_pk8,uA1=HN(uA0),R0=k0,R1=k2,dc11=ka,s0=k4,s1=k6,n0=HN(s0),n1=HN(s1),t29=HX(HX(b_pts23l,HB(rh.rb1)),s_pu90),u20=s_pu200,u13p=s_pkv,u30=s_pj5; \
HT _r21kg=HX(A7##r21v,A7##kg); \
u1 ub=A7##r14;HT u14=HB(ub),j1=A7##q0,j2=A7##q1,z19fl=A7##q2,u15=B7##u5p,z20=A7##z0p,u16v=B7##u6p,p16=B7##p6p,ks=A7##ksp,_crwp=s_pke; \
u8 jj=3u;u1 pb=0u;while((u1)(jj&1)){HT j0=HA(A7##P210,u14),z21_h0=HX(A7##q4,j0),z21_l0=HN(z21_h0),u17_h=HX(q6,j0),p17_h=HX(r17,u17_h),cX=HX(_crwp,u17_h),kq=HX(r13,cX),kr=HN(kq),_rc=HX(_r21kg,j0),Ch=HX(A7##r21v,HA(A7##kc,_rc)),Dh=HX(Ch,_rc),Cl=HX(Ch,HN(A7##kc)),Dl=HX(Dh,A7##kc); \
BODY \
ub=not1(ub);u14=HN(u14);j1=HN(j1);j2=HN(j2);ks=HN(ks);z19fl=HX(z19fl,A7##p18);u15=HX(u15,A7##p18);z20=HX(z20,A7##P20);u16v=HX(u16v,A7##P20);p16=HX(p16,A7##P20);_crwp=HN(_crwp);pb=not1(pb);jj>>=1;}}while(0)
static u32 S2C_RB0[18],S2C_CPC[72];
LOCAL_NOINLINE u1 h932_s2_grp_f9_0(void){u32 cw2=S2C_cw2,cn2=S2C_cn2_0;u32 r_a8_0=k1_sub_38602a8f(cn2);{u1 sc0=(u1)(cw2&1),sc1=(u1)((cw2>>1)&1),sc2=(u1)((cw2>>2)&1),sc3=(u1)((cw2>>3)&1),sc4=(u1)((cw2>>4)&1),sc5=(u1)((cw2>>5)&1),sc6=(u1)((cw2>>6)&1),sc7=(u1)((cw2>>7)&1),sc8=(u1)((cw2>>8)&1);u1 v1=sc0,k2=0u;u1 v3=not1(sc0),k4=sc0;_UX(v5,k6,sc1,k2)_UX(v7,k8,sc1,k4)_UX(v9,k10,sc2,k6)_UX(v11,k12,sc2,k8)_UN(v13,k14,sc2,k8)_UX(v15,k16,sc3,k14)_UN(v17,k18,sc3,k10)_UN(v19,k20,sc3,k12)_UX(v21,k22,sc4,k16)_UX(v23,k24,sc4,k18)_UX(v25,k26,sc4,k20)_UN(v27,k28,sc4,k16)_UN(v29,k30,sc4,k18)_UN(v31,k32,sc4,k20)_UX(v33,k34,sc5,k22)_UX(v35,k36,sc5,k24)_UX(v37,k38,sc5,k26)_UX(v39,k40,sc5,k28)_UX(v41,k42,sc5,k30)_UX(v43,k44,sc5,k32)_UN(v45,k46,sc5,k22)_UN(v47,k48,sc5,k24)_UN(v49,k50,sc5,k26)_UN(v51,k52,sc5,k28)_UN(v53,k54,sc5,k30)_UN(v55,k56,sc5,k32)_UN(v57,k58,sc6,k34)_UN(v59,k60,sc6,k36)_UN(v61,k62,sc6,k38)_UN(v63,k64,sc6,k40)_UN(v65,k66,sc6,k42)_UN(v67,k68,sc6,k44)_UN(v69,k70,sc6,k46)_UN(v71,k72,sc6,k48)_UN(v73,k74,sc6,k50)_UN(v75,k76,sc6,k52)_UN(v77,k78,sc6,k54)_UN(v79,k80,sc6,k56)_UX(v81,k82,sc7,k58)_U8(l83,m84,h85,n86,sc8,k82)_UX(v87,k88,sc7,k60)_U8(l89,m90,h91,n92,sc8,k88)_UX(v93,k94,sc7,k62)_U8(l95,m96,h97,n98,sc8,k94)_UX(v99,k100,sc7,k64)_U8(l101,m102,h103,n104,sc8,k100)_UX(v105,k106,sc7,k66)_U8(l107,m108,h109,n110,sc8,k106)_UX(v111,k112,sc7,k68)_U8(l113,m114,h115,n116,sc8,k112)_UX(v117,k118,sc7,k70)_U8(l119,m120,h121,n122,sc8,k118)_UX(v123,k124,sc7,k72)_U8(l125,m126,h127,n128,sc8,k124)_UX(v129,k130,sc7,k74)_U8(l131,m132,h133,n134,sc8,k130)_UX(v135,k136,sc7,k76)_U8(l137,m138,h139,n140,sc8,k136)_UX(v141,k142,sc7,k78)_U8(l143,m144,h145,n146,sc8,k142)_UX(v147,k148,sc7,k80)_U8(l149,m150,h151,n152,sc8,k148)u4_t p_u0={v3,v3,v3,v3},p_u1={v7,v7,v7,v7},p_u2={v11,v11,v11,v11},p_u3={v19,v19,v19,v19},p_u4={v25,v31,v25,v31},p_u5={v37,v43,v49,v55},p_u6={v61,v67,v73,v79},p_u7={v93,v111,v129,v147},p_u8_lo={l95,l113,l131,l149},p_cy9_lo={m96,m114,m132,m150},p_cy9_hi={n98,n116,n134,n152};u4_t p_u8l=p_u8_lo;u8_t u0_w=_DP8(p_u0),u1v_w=_DP8(p_u1),u2_w=_DP8(p_u2),u3_w=_DP8(p_u3),u4_w=_DP8(p_u4),u5_w=_DP8(p_u5),u6_w=_DP8(p_u6),u7_w=_DP8(p_u7),cy9=u8_join4_t(p_cy9_lo,p_cy9_hi);for(u8 oi=0u;oi<18u;oi=add8(oi,1u)){S2C_oi=oi;u32 b0=h941_da_o_at(oi),r_b=add32(r_a8_0,b0),cp_b=add32(S2C_cp0,b0);S2C_RB0[oi]=r_b;u1 sr0=(u1)(r_b&1),sr1=(u1)((r_b>>1)&1),sr2=(u1)((r_b>>2)&1),sr3=(u1)((r_b>>3)&1),sr4=(u1)((r_b>>4)&1),sr5=(u1)((r_b>>5)&1),sr6=(u1)((r_b>>6)&1);u1 z153=x1(v1,sr0),w154=a1(v1,sr0);u1 z155=x1(v3,sr0),w156=a1(v3,sr0);_ZF(q159,z157,w158,v5,sr1,w154)_ZF(q162,z160,w161,v7,sr1,w156)_ZF(q165,z163,w164,v9,sr2,w158)_ZF(q168,z166,w167,v11,sr2,w161)_ZF(q171,z169,w170,v13,sr2,w161)_ZF(q174,z172,w173,v15,sr3,w170)_ZF(q177,z175,w176,v17,sr3,w164)_ZF(q180,z178,w179,v19,sr3,w167)_ZF(q183,z181,w182,v21,sr4,w173)_ZF(q186,z184,w185,v23,sr4,w176)_ZF(q189,z187,w188,v25,sr4,w179)_ZF(q192,z190,w191,v27,sr4,w173)_ZF(q195,z193,w194,v29,sr4,w176)_ZF(q198,z196,w197,v31,sr4,w179)_ZF(q201,z199,w200,v33,sr5,w182)_ZF(q204,z202,w203,v35,sr5,w185)_ZF(q207,z205,w206,v37,sr5,w188)_ZF(q210,z208,w209,v39,sr5,w191)_ZF(q213,z211,w212,v41,sr5,w194)_ZF(q216,z214,w215,v43,sr5,w197)_ZF(q219,z217,w218,v45,sr5,w182)_ZF(q222,z220,w221,v47,sr5,w185)_ZF(q225,z223,w224,v49,sr5,w188)_ZF(q228,z226,w227,v51,sr5,w191)_ZF(q231,z229,w230,v53,sr5,w194)_ZF(q234,z232,w233,v55,sr5,w197)_ZF(q237,z235,w236,v57,sr6,w200)_ZF(q240,z238,w239,v59,sr6,w203)_ZF(q243,z241,w242,v61,sr6,w206)_ZF(q246,z244,w245,v63,sr6,w209)_ZF(q249,z247,w248,v65,sr6,w212)_ZF(q252,z250,w251,v67,sr6,w215)_ZF(q255,z253,w254,v69,sr6,w218)_ZF(q258,z256,w257,v71,sr6,w221)_ZF(q261,z259,w260,v73,sr6,w224)_ZF(q264,z262,w263,v75,sr6,w227)_ZF(q267,z265,w266,v77,sr6,w230)_ZF(q270,z268,w269,v79,sr6,w233)u4_t p_z0={z155,z155,z155,z155},p_z1={z160,z160,z160,z160},p_z2={z166,z166,z166,z166},p_z3={z178,z178,z178,z178},p_z4={z187,z196,z187,z196},p_z5={z205,z214,z223,z232},p_z6={z241,z250,z259,z268};u8_t z2_w=_DP8(p_z2),z6_w=_DP8(p_z6);_HS0(u8_t,u8_x,u8_a,u8_o,u8_b,u4,u4_t,_DP8,u8_hi4_t,u8_jn4_t,cw2)_HA1D(a_,u8_t)_HA1F(a_,u8_t,u4_t)_HA1C(a_,u8_x,u8_a,u8_b,u4,u4_t,_DP8,r_b);u1 ob7=(u1)((r_b>>7)&1),ob8=(u1)((r_b>>8)&1),ob9=(u1)((r_b>>9)&1),ob10=(u1)((r_b>>10)&1),ob11=(u1)((r_b>>11)&1),ob12=(u1)((r_b>>12)&1),ob13=(u1)((r_b>>13)&1);u1 c14o=a1(a1(ob7,ob8),a1(a1(ob9,ob10),a1(a1(ob11,ob12),ob13)));u8 ot_r=3u;u1 ot=0u;while((u1)(ot_r&1)){S2C_ot=ot;u32 r_o=k1_add_80c(r_b,ot),cp_o=k1_add_80c(cp_b,ot);if(ot){if(c14o){DEC_CAP_LFSR5(R7_F0,return 1u);STAT_INC(r7_hits);_HA1C(a_,u8_x,u8_a,u8_b,u4,u4_t,_DP8,r_o);}}u1 sr7=(u1)((r_o>>7)&1);_ZF(q273,z271,w272,v81,sr7,w236)_ZF(q276,z274,w275,v87,sr7,w239)_ZF(q279,z277,w278,v93,sr7,w242)_ZF(q282,z280,w281,v99,sr7,w245)_ZF(q285,z283,w284,v105,sr7,w248)_ZF(q288,z286,w287,v111,sr7,w251)_ZF(q291,z289,w290,v117,sr7,w254)_ZF(q294,z292,w293,v123,sr7,w257)_ZF(q297,z295,w296,v129,sr7,w260)_ZF(q300,z298,w299,v135,sr7,w263)_ZF(q303,z301,w302,v141,sr7,w266)_ZF(q306,z304,w305,v147,sr7,w269)u4_t p_z7={z277,z286,z295,z304},p_cz={w278,w287,w296,w305};_HB0(u8_t,u8_x,u8_a,u8_b,u4,u4_t,_DP8,u8_lo4_t,u8_jn4_t,r_o)_HB1D(b_,u8_t)_HB1X(bx_,u8_t,u4_t)_HB1C(b_,u8_t,selectu8,u8_x,u8_a,u8_o,u8_n,u8_b,u4,u4_t,_DP8,r_o,a_,_HS7(bx_,u8_t,u4_t));_HA1D(w_,u8_t)_HA1F(w_,u8_t,u4_t)w_q0=a_q0;w_q2=a_q2;w_q21=a_q21;w_P210=a_P210;w_P211=a_P211;w_r14=a_r14;w_r15=a_r15;w_r16=a_r16;w_r17=a_r17;w_kc=a_kc;w_p18=a_p18;w_p19=a_p19;w_P20=a_P20;w_p00=a_p00;w_hp18=a_hp18;u1 t10=(u1)((r_o>>10)&1),t11=(u1)((r_o>>11)&1),t12=(u1)((r_o>>12)&1),t13=(u1)((r_o>>13)&1);u1 c14q=a1(a1(t10,t11),a1(t12,t13));u32 r7_0=k1_add_300(r_o);u1 e8=(u1)((r_o>>8)&1),e9=(u1)((r_o>>9)&1),c14_7=a1(a1(t13,t12),a1(t11,a1(t10,o1(e9,e8))));u1 q10=(u1)((r7_0>>10)&1),q11=(u1)((r7_0>>11)&1),q12=(u1)((r7_0>>12)&1),q13=(u1)((r7_0>>13)&1);u1 c14q7=a1(a1(q10,q11),a1(q12,q13));_H7B0(u4,u4_t,u4_x,u4_a,u4_n,u4_b,r7_0)_H7AD(A7_,u4_t)_H7BD(B7_,u4_t)_H7AF(u8_hi4_t,a_,b_,bx_,A7_);if(c14_7){DEC_CAP_LFSR5(R8_F0,return 1u);STAT_INC(r8_hits);_H7AC(u4,u4_t,u4_x,u4_a,u4_n,u4_b,r7_0,A7_);}_H7BC(u4,u4_t,u4_x,u4_a,u4_o,u4_n,u4_b,A7_,B7_);u8 dt_r=3u;u1 dt=0u;while((u1)(dt_r&1)){S2C_dt=dt;u32 r_c=k1_add_08000400c(r_o,dt),r_cl=k1_sub_p2_21(r_c),r7_c=k1_add_08000400c(r7_0,dt),r7_l=k1_sub_p2_21(r7_c),cp_c=k1_add_08000400c(cp_o,dt);S2C_CPC[(((u32)oi<<1)|ot)<<1|dt]=cp_c;if(dt){if(c14q){DEC_CAP_LFSR5(R10_F0,return 1u);STAT_INC(r10_hits);_HA1S(w_,u8_t,u8_x,u8_a,u8_b,u4,u4_t,_DP8,r_c);_HB1C(b_,u8_t,selectu8,u8_x,u8_a,u8_o,u8_n,u8_b,u4,u4_t,_DP8,r_c,w_,);}}_HC(u8_t,selectu8,u8_x,u8_a,u8_o,u8_n,u8_b,0,r_c,r_cl,w_,b_,_HC_BODYR21(u8,u8_t,selectu8,u8_x,u8_a,u8_o,u8_n,u8_b,0,r_c,r_cl,w_,b_));if(dt){if(c14q7){DEC_CAP_LFSR5(R10_F0B,return 1u);STAT_INC(r10b_hits);_H7AC(u4,u4_t,u4_x,u4_a,u4_n,u4_b,r7_c,A7_);_H7BC(u4,u4_t,u4_x,u4_a,u4_o,u4_n,u4_b,A7_,B7_);}}_H7C(u4,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,2,r7_c,r7_l,A7_,B7_,_HC_BODYR21(u4,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,2,r7_c,r7_l,A7_,B7_));dt=not1(dt);dt_r>>=1;}ot=not1(ot);ot_r>>=1;}}}return 0u;}
LOCAL_NOINLINE u1 h932_s2_grp_f9_1(void){u32 cw2=S2C_cw2;{u1 sc0=(u1)(cw2&1),sc1=(u1)((cw2>>1)&1),sc2=(u1)((cw2>>2)&1),sc3=(u1)((cw2>>3)&1),sc4=(u1)((cw2>>4)&1),sc5=(u1)((cw2>>5)&1),sc6=(u1)((cw2>>6)&1),sc7=(u1)((cw2>>7)&1),sc8=(u1)((cw2>>8)&1);u1 v1=sc0,k2=0u;u1 v3=not1(sc0),k4=sc0;_UX(v5,k6,sc1,k2)_UX(v7,k8,sc1,k4)_UX(v9,k10,sc2,k6)_UX(v11,k12,sc2,k8)_UN(v13,k14,sc2,k8)_UX(v15,k16,sc3,k14)_UN(v17,k18,sc3,k10)_UN(v19,k20,sc3,k12)_UX(v21,k22,sc4,k16)_UX(v23,k24,sc4,k18)_UX(v25,k26,sc4,k20)_UN(v27,k28,sc5,k22)_UN(v29,k30,sc5,k24)_UN(v31,k32,sc5,k26)_UX(v33,k34,sc6,k28)_UX(v35,k36,sc6,k30)_UX(v37,k38,sc6,k32)_UN(v39,k40,sc6,k28)_UN(v41,k42,sc6,k30)_UN(v43,k44,sc6,k32)_UX(v45,k46,sc7,k34)_U8(l47,m48,h49,n50,sc8,k46)_UX(v51,k52,sc7,k36)_U8(l53,m54,h55,n56,sc8,k52)_UX(v57,k58,sc7,k38)_U8(l59,m60,h61,n62,sc8,k58)_UX(v63,k64,sc7,k40)_U8(l65,m66,h67,n68,sc8,k64)_UX(v69,k70,sc7,k42)_U8(l71,m72,h73,n74,sc8,k70)_UX(v75,k76,sc7,k44)_U8(l77,m78,h79,n80,sc8,k76)u2_t p_u0={v3,v3},p_u1={v7,v7},p_u2={v11,v11},p_u3={v19,v19},p_u4={v25,v25},p_u5={v31,v31},p_u6={v37,v43},p_u7={v57,v75},p_u8_lo={l59,l77},p_cy9_lo={m60,m78},p_cy9_hi={n62,n80};u2_t p_u8l=p_u8_lo;u4_t u0_w=_DP4(p_u0),u1v_w=_DP4(p_u1),u2_w=_DP4(p_u2),u3_w=_DP4(p_u3),u4_w=_DP4(p_u4),u5_w=_DP4(p_u5),u6_w=_DP4(p_u6),u7_w=_DP4(p_u7),cy9=u4_join2_t(p_cy9_lo,p_cy9_hi);for(u8 oi=0u;oi<18u;oi=add8(oi,1u)){S2C_oi=oi;u32 r_b=k1_add_20(S2C_RB0[oi]);u1 sr0=(u1)(r_b&1),sr1=(u1)((r_b>>1)&1),sr2=(u1)((r_b>>2)&1),sr3=(u1)((r_b>>3)&1),sr4=(u1)((r_b>>4)&1),sr5=(u1)((r_b>>5)&1),sr6=(u1)((r_b>>6)&1);u1 z81=x1(v1,sr0),w82=a1(v1,sr0);u1 z83=x1(v3,sr0),w84=a1(v3,sr0);_ZF(q87,z85,w86,v5,sr1,w82)_ZF(q90,z88,w89,v7,sr1,w84)_ZF(q93,z91,w92,v9,sr2,w86)_ZF(q96,z94,w95,v11,sr2,w89)_ZF(q99,z97,w98,v13,sr2,w89)_ZF(q102,z100,w101,v15,sr3,w98)_ZF(q105,z103,w104,v17,sr3,w92)_ZF(q108,z106,w107,v19,sr3,w95)_ZF(q111,z109,w110,v21,sr4,w101)_ZF(q114,z112,w113,v23,sr4,w104)_ZF(q117,z115,w116,v25,sr4,w107)_ZF(q120,z118,w119,v27,sr5,w110)_ZF(q123,z121,w122,v29,sr5,w113)_ZF(q126,z124,w125,v31,sr5,w116)_ZF(q129,z127,w128,v33,sr6,w119)_ZF(q132,z130,w131,v35,sr6,w122)_ZF(q135,z133,w134,v37,sr6,w125)_ZF(q138,z136,w137,v39,sr6,w119)_ZF(q141,z139,w140,v41,sr6,w122)_ZF(q144,z142,w143,v43,sr6,w125)u2_t p_z0={z83,z83},p_z1={z88,z88},p_z2={z94,z94},p_z3={z106,z106},p_z4={z115,z115},p_z5={z124,z124},p_z6={z133,z142};u4_t z2_w=_DP4(p_z2),z6_w=_DP4(p_z6);_HS0(u4_t,u4_x,u4_a,u4_o,u4_b,u2,u2_t,_DP4,u4_hi2_t,u4_jn2_t,cw2)_HA1D(a_,u4_t)_HA1F(a_,u4_t,u2_t)_HA1C(a_,u4_x,u4_a,u4_b,u2,u2_t,_DP4,r_b);u1 ob7=(u1)((r_b>>7)&1),ob8=(u1)((r_b>>8)&1),ob9=(u1)((r_b>>9)&1),ob10=(u1)((r_b>>10)&1),ob11=(u1)((r_b>>11)&1),ob12=(u1)((r_b>>12)&1),ob13=(u1)((r_b>>13)&1);u1 c14o=a1(a1(ob7,ob8),a1(a1(ob9,ob10),a1(a1(ob11,ob12),ob13)));u8 ot_r=3u;u1 ot=0u;while((u1)(ot_r&1)){S2C_ot=ot;u32 r_o=k1_add_80c(r_b,ot);if(ot){if(c14o){DEC_CAP_LFSR5(R7_F1,return 1u);STAT_INC(r7_hits);_HA1C(a_,u4_x,u4_a,u4_b,u2,u2_t,_DP4,r_o);}}u1 sr7=(u1)((r_o>>7)&1);_ZF(q147,z145,w146,v45,sr7,w128)_ZF(q150,z148,w149,v51,sr7,w131)_ZF(q153,z151,w152,v57,sr7,w134)_ZF(q156,z154,w155,v63,sr7,w137)_ZF(q159,z157,w158,v69,sr7,w140)_ZF(q162,z160,w161,v75,sr7,w143)u2_t p_z7={z151,z160},p_cz={w152,w161};_HB0(u4_t,u4_x,u4_a,u4_b,u2,u2_t,_DP4,u4_lo2_t,u4_jn2_t,r_o)_HB1D(b_,u4_t)_HB1X(bx_,u4_t,u2_t)_HB1C(b_,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,u2,u2_t,_DP4,r_o,a_,_HS7(bx_,u4_t,u2_t));_HA1D(w_,u4_t)_HA1F(w_,u4_t,u2_t)w_q0=a_q0;w_q2=a_q2;w_q21=a_q21;w_P210=a_P210;w_P211=a_P211;w_r14=a_r14;w_r15=a_r15;w_r16=a_r16;w_r17=a_r17;w_kc=a_kc;w_p18=a_p18;w_p19=a_p19;w_P20=a_P20;w_p00=a_p00;w_hp18=a_hp18;u1 t10=(u1)((r_o>>10)&1),t11=(u1)((r_o>>11)&1),t12=(u1)((r_o>>12)&1),t13=(u1)((r_o>>13)&1);u1 c14q=a1(a1(t10,t11),a1(t12,t13));u32 r7_0=k1_add_300(r_o);u1 e8=(u1)((r_o>>8)&1),e9=(u1)((r_o>>9)&1),c14_7=a1(a1(t13,t12),a1(t11,a1(t10,o1(e9,e8))));u1 q10=(u1)((r7_0>>10)&1),q11=(u1)((r7_0>>11)&1),q12=(u1)((r7_0>>12)&1),q13=(u1)((r7_0>>13)&1);u1 c14q7=a1(a1(q10,q11),a1(q12,q13));_H7B0(u2,u2_t,u2_x,u2_a,u2_n,u2_b,r7_0)_H7AD(A7_,u2_t)_H7BD(B7_,u2_t)_H7AF(u4_hi2_t,a_,b_,bx_,A7_);if(c14_7){DEC_CAP_LFSR5(R8_F1,return 1u);STAT_INC(r8_hits);_H7AC(u2,u2_t,u2_x,u2_a,u2_n,u2_b,r7_0,A7_);}_H7BC(u2,u2_t,u2_x,u2_a,u2_o,u2_n,u2_b,A7_,B7_);u8 dt_r=3u;u1 dt=0u;while((u1)(dt_r&1)){S2C_dt=dt;u32 r_c=k1_add_08000400c(r_o,dt),r_cl=k1_sub_p2_21(r_c),r7_c=k1_add_08000400c(r7_0,dt),r7_l=k1_sub_p2_21(r7_c),cp_c=S2C_CPC[(((u32)oi<<1)|ot)<<1|dt];if(dt){if(c14q){DEC_CAP_LFSR5(R10_F1,return 1u);STAT_INC(r10_hits);_HA1S(w_,u4_t,u4_x,u4_a,u4_b,u2,u2_t,_DP4,r_c);_HB1C(b_,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,u2,u2_t,_DP4,r_c,w_,);}}_HC(u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,4,r_c,r_cl,w_,b_,_HC_BODYR21(u4,u4_t,selectu4,u4_x,u4_a,u4_o,u4_n,u4_b,4,r_c,r_cl,w_,b_));if(dt){if(c14q7){DEC_CAP_LFSR5(R10_F1B,return 1u);STAT_INC(r10b_hits);_H7AC(u2,u2_t,u2_x,u2_a,u2_n,u2_b,r7_c,A7_);_H7BC(u2,u2_t,u2_x,u2_a,u2_o,u2_n,u2_b,A7_,B7_);}}_H7C(u2,u2_t,selectu2,u2_x,u2_a,u2_o,u2_n,u2_b,6,r7_c,r7_l,A7_,B7_,_HC_BODYR21(u2,u2_t,selectu2,u2_x,u2_a,u2_o,u2_n,u2_b,6,r7_c,r7_l,A7_,B7_));dt=not1(dt);dt_r>>=1;}ot=not1(ot);ot_r>>=1;}}}return 0u;}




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
H7_SUB_CUR=0u;S2C_CUR_DONE=0u;H7_0_L1_B0=H7_0_L1_B1=H7_0_BK_MASK=H7_1_L1_B0=H7_1_L1_B1=H7_1_BK_MASK=H7_2_L1_B0=H7_2_L1_B1=H7_2_BK_MASK=H7_3_L1_B0=H7_3_L1_B1=H7_3_BK_MASK=H7_4_L1_B0=H7_4_L1_B1=H7_4_BK_MASK=H7_5_L1_B0=H7_5_L1_B1=H7_5_BK_MASK=0u;BATCH_SLOT=0u;u256_t b0_lo,b0_hi;sha256_ctr_rng_online(&b0_lo);sha256_ctr_rng_online(&b0_hi);init_b0_prefix15_reg(b0_lo,b0_hi);W15_BASE=(u32)(b0_hi.w3>>32);CUR_CVI=0u;for(u32 batch=0u;batch<(V86_W_CV_WIN>>8);batch=add32(batch,1u)){u32 base_cvi=batch<<8u;BATCH_BASE_CVI=base_cvi;for(u16 slot16=0u;slot16<256u;slot16=add16(slot16,1u)){u8 slot=(u8)slot16;BATCH_SLOT=slot;u32 cvi=base_cvi|(u32)slot;u32 w15=add32(W15_BASE,cvi);u256_t cvw=compress39_b0_w15_reg(w15);CV_CUR.cv0=(u32)cvw.w0;CV_CUR.cv1=(u32)(cvw.w0>>32);CV_CUR.cv2=(u32)cvw.w1;CV_B0_CUR.cv3=(u32)(cvw.w1>>32);CV_CUR.cv4=(u32)cvw.w2;CV_CUR.cv5=(u32)(cvw.w2>>32);CV_B0_CUR.cv6=(u32)cvw.w3;CV_B0_CUR.cv7=(u32)(cvw.w3>>32);u32 sm0=add32(S0_c(CV_CUR.cv0),maj32_c(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2));CV_CUR.ce0=sub32(CV_B0_CUR.cv3,sm0);CV_CUR.c9=add32(add32(add32(add32(CONST_C9,CV_B0_CUR.cv7),S1_c(CV_CUR.cv4)),ch32_c(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6)),sm0);CV_CUR.ch0=sub32(n32(CV_B0_CUR.cv6),0x71374490u);CUR_CV_CX0_F0=add32(add32(CV_CUR.c9,CV_B0_CUR.cv6),CONST_CX0);CV_CUR.done=0u;CUR_CVI=cvi;STORE_CV_SLOT_CONST(slot,CV_CUR,CV_B0_CUR);u32 c01=x32(CV_CUR.cv0,CV_CUR.cv1),ca1=a32(CV_CUR.cv0,CV_CUR.cv1),c45=x32(CV_CUR.cv4,CV_CUR.cv5);CUR_CV_FLIP30=not1(x1((u1)((c01>>30)&1),(u1)((c45>>30)&1)));u1 p10=a1(a1((u1)((CV_CUR.c9>>10)&1),(u1)((CV_CUR.c9>>11)&1)),(u1)((CV_CUR.c9>>12)&1));u8 a10b=(u8)((CV_CUR.c9>>10)&0xfu);u1 a10e=(u1)(a10b==15u);u8 S10s=add8(a10b,(u8)((CV_CUR.ce0>>10)&0xfu));u1 p19_old=a1(a1((u1)((CV_CUR.c9>>19)&1),(u1)((CV_CUR.c9>>20)&1)),(u1)((CV_CUR.c9>>21)&1));u16 Sh=add16((u16)((CV_CUR.c9>>19)&0x7ffu),(u16)((CV_CUR.ce0>>19)&0x7ffu));u8 lo6=(u8)(Sh&0x3fu),hi5=(u8)((Sh>>6)&0x1fu);u1 c1718=a1((u1)((CV_CUR.c9>>18)&1),(u1)((CV_CUR.c9>>17)&1));u1 pg_old=(u1)(lo6>=62u);u1 pg_10a=o1((u1)(lo6==63u),a1(c1718,(u1)(lo6==62u)));u1 slw=o1(o1(p10,a10e),o1(a1(p19_old,c1718),pg_10a));if(slw){if(CNT_S1_SLW>=V86_CAP_S1_SLW){STAT_INC(cap_aborts);return V86_CAP_ABORT;}CNT_S1_SLW=add32(CNT_S1_SLW,1u);STAT_INC(s1_slow);s1_10a_d18_d17_u64_slow(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,p10,a10e,S10s,p19_old,pg_old,lo6,hi5);}else{s1_10a_d18_d17_u64_fast(CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CUR_CV_CX0_F0,S10s,hi5);}STAT_INC(cvs_run);if(push_s1_10a_all8(c01,ca1,c45)){return(int)select32(STOP_IS_FOUND,(u32)V86_FOUND,(u32)V86_CAP_ABORT);}}if(flush_partial_if_nonempty()){return(int)select32(STOP_IS_FOUND,(u32)V86_FOUND,(u32)V86_CAP_ABORT);}}return V86_NOT_FOUND;}static void store_u32_be(uint8_t*dst,u32 v){dst[0]=(uint8_t)(v>>24);dst[1]=(uint8_t)(v>>16);dst[2]=(uint8_t)(v>>8);dst[3]=(uint8_t)(v);}static void store_u256_be(uint8_t*dst,u256_t w){store_u32_be(dst+0,(u32)(w.w0));store_u32_be(dst+4,(u32)(w.w0>>32));store_u32_be(dst+8,(u32)(w.w1));store_u32_be(dst+12,(u32)(w.w1>>32));store_u32_be(dst+16,(u32)(w.w2));store_u32_be(dst+20,(u32)(w.w2>>32));store_u32_be(dst+24,(u32)(w.w3));store_u32_be(dst+28,(u32)(w.w3>>32));}NOINLINE int v86_find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]){v86_startup_init();u256_t win=u256_zero();while(uorder256_lt(win,G_WIN_256)){int rc=v86_run_online_window();if(rc==V86_FOUND){store_u256_be(out_m0+0,OUTBUF_0);store_u256_be(out_m0+32,OUTBUF_1);store_u256_be(out_m0+64,OUTBUF_2);store_u256_be(out_m0+96,OUTBUF_3);store_u256_be(out_m1+0,OUTBUF_4);store_u256_be(out_m1+32,OUTBUF_5);store_u256_be(out_m1+64,OUTBUF_6);store_u256_be(out_m1+96,OUTBUF_7);return V86_FOUND;}win=add256(win,1ULL);}return V86_NOT_FOUND;}
#ifdef V86_ENABLE_STATS
NOINLINE void v86_get_stats(v86_stats_t*out){if(out){*out=G_STATS;}}
#endif
```
## Appendix B. Unified ELF Glue & Exhibited Control Circuits (`h939_appB.c`)
- Bytes: `3,150` | SHA-256: `41019e547337642e669bac09be3e623cf272664fccd82d99658c7dacbce845e7`
```c
/* Appendix B: Unified ELF Glue & Exhibited Direct-Component Control Circuits (H939 Hit7_EL8SWAP Arm-C P=16) */
#include <stdint.h>
typedef uint64_t u64; typedef uint8_t u8;
extern u64 V86_ADV_MEM64[24];
extern int v86_find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]);
int find_sha256_r39_collision(u8 out_m0[128], u8 out_m1[128]) { return v86_find_sha256_r39_collision(out_m0, out_m1); }

/* 1. cfg_1hot_online: 1 NOT + 2 AND + 1 OR = 4 <= 5 gates/decision (+1 conservative merge margin). */
static inline u8 cfg_decision_cell_5g(u8 cur, u8 cond, u8 *t_en, u8 *f_en, u8 m_a, u8 m_b) {
 *t_en = (u8)(cur & cond);
 *f_en = (u8)(cur & (u8)(cond ^ 1u));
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
  if (cfg_decision_cell_5g(c, b, &te, &fe, a, d) != (u8)(a | d) || te != (u8)(c & b) || fe != (u8)(c & (u8)(b ^ 1u))) return 1;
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
## Appendix C. Exhibited Counter-Bounded `O=18` Advice Discovery & Verifier (`h941_appC_o18.c`)
- Bytes: `43,933` | SHA-256: `ca72dc173edfeda63758607622414241d9ddcb424d31ddf01dd23047b5653084`
```c
/* Appendix C: H941 Hit7_EL8SWAP Arm-C O=18 P=72 (K_17=144) TwinQuad+Octet counter-bounded discovery & verifier (CD=2^50). */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef u8 b1;typedef u16 b2;typedef u32 q4;typedef u64 q8;typedef struct{q8 hi,lo;}u128;
#define CAP_DISC_STEPS (1ULL<<50)
#define CD CAP_DISC_STEPS
#define D disc_mem_t
#define F(i,n) for(q4 i=0;i<(n);i++)
#define B(x,k) (((x)>>(k))&1u)
#define CHG(s,c) do{if(!d_chg((s),(c)))return 0;}while(0)
#define CHGU(s,c) do{if(!d_chg((s),(c)))return 0;}while(0)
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
#define FE(f,d,s) F(_w,2)for(q8 _v=(f).w[_w]&(_w?~(1ULL<<63):~0ULL);_v;_v&=_v-1){if(!d_chg1((s)))return 0;q4 d=(_w<<6)+cz64(_v);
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
extern u64 V86_ADV_MEM64[24];
#define VA V86_ADV_MEM64
extern int find_sha256_r39_collision(u8 m0[128],u8 m1[128]);u32 H941_ADV_O_MEM[H939_NP]={0xf77ffbeeu,0xf77ffbf2u,0xf77ffbfeu,0xf77ffc02u,0xf77ffc0eu,0xf7800bf6u,0xf7800bfau,0xf7800c06u,0xf7800c0au,0xf7fffbf0u,0xf7fffbf4u,0xf7fffc00u,0xf7fffc04u,0xf8000becu,0xf8000bf8u,0xf8000bfcu,0xf8000c08u,0xf8000c0cu};Z const q4 K39[19]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u};I u128 u128_z(void){u128 r={0,0};R r;}I u128 u128_add(u128 a,u128 b){u128 r;r.lo=a.lo+b.lo;r.hi=a.hi+b.hi+(r.lo<a.lo);R r;}I u128 u128_mul64(q8 a,q8 b){q8 a0=a&0xffffffffULL,a1=a>>32,b0=b&0xffffffffULL,b1=b>>32;q8 p00=a0*b0,p01=a0*b1,p10=a1*b0,p11=a1*b1;q8 mid=(p00>>32)+(p01&0xffffffffULL)+(p10&0xffffffffULL);u128 r;r.lo=(p00&0xffffffffULL)|(mid<<32);r.hi=p11+(p01>>32)+(p10>>32)+(mid>>32);R r;}I int u128_cmp(u128 a,u128 b){R a.hi!=b.hi?(a.hi>b.hi?1:-1):(a.lo!=b.lo?(a.lo>b.lo?1:-1):0);}I u128 u128_min(u128 a,u128 b){R u128_cmp(a,b)<=0?a:b;}NI int d_chg(q8*s,q8 c){if(*s>CD||c>CD-*s){*s=CD;R 0;}*s+=c;R 1;}NI int d_chg1(q8*s){R d_chg(s,1);}I q4 dc(q4 x,q4 dx,q4 y,q4 dy,q4 z,q4 dz){q4 a=x+dx,b=y+dy,c=z+dz;R CH(a,b,c)-CH(x,y,z);}I q4 dm(q4 x,q4 dx,q4 y,q4 dy,q4 z,q4 dz){q4 a=x+dx,b=y+dy,c=z+dz;R MJ(a,b,c)-MJ(x,y,z);}I q4 pa(q4 e,q4 a,q4 a1,q4 a2,q4 a3){R e-(a-S0(a1)-MJ(a1,a2,a3));}I q4 pr(q4 x){x^=x>>16;x^=x>>8;x^=x>>4;R(0x6996u>>(x&15u))&1u;}I q4 mb(q4 x){q4 r=0;if(x>>16){x>>=16;r+=16;}if(x>>8){x>>=8;r+=8;}if(x>>4){x>>=4;r+=4;}if(x>>2){x>>=2;r+=2;}R r+(x>>1);}I q4 cz(q4 x){R mb(x&(0u-x));}I q4 pp(q4 x){x-=(x>>1)&0x55555555u;x=(x&0x33333333u)+((x>>2)&0x33333333u);x=(x+(x>>4))&0x0f0f0f0fu;x+=x>>8;R(x+(x>>16))&63u;}I q4 cz64(q8 x){q8 l=x&(0ULL-x);R(l>>32)?32u+mb((q4)(l>>32)):mb((q4)l);}I int ck(q4 x,q4 dx,q4 xx,q4 ds,int q){q4 p=x+dx;R(x^p)==xx&&SQ(p,q)-SQ(x,q)==ds;}I q4 sm(q4 x,q4 m){q4 v=0,k=0;F(b,32)if(B(x,b)){v=B(m,k)?v-(1u<<b):v+(1u<<b);k++;}R v;}I q4 f11d(q4 d){q4 h=d&0x7fffffffu;R h==0x40017cc1u?600:h==0x3ffe8341u?512:(h==0x400184c1u||h==0x400284c1u)?345:h==0x40027cc1u?344:(h==0x3ffd8341u||h==0x3ffe7b41u||h==0x3ffd7b41u)?256:0;}I q4 f11w(q4 w,q4 dw){q4 p=w+dw;R f11d(s0(p)-s0(w));}I q4 mp2(b1 f,q4 e){R!f?0u:(f==1u?e:(e^1u));}typedef struct{b1 c[32],b[33],w[33];q4 x[33];int s;}exp_t;typedef struct{b1 c[32],cs[33];q4 v[33];int s;}mdp_t;typedef struct{exp_t e;q4 x,si;int h;}ws_t;typedef struct{q4 v[33];b1 c[32],b[33];int s;}chz_t;typedef struct{q4 a[33],b[33];b1 c[32],br[33];int s;}a10_t;typedef struct{q8 w[2];}L;
#define LC(a) ((b1)((a).w[1]>>63))
#define LBIT (1ULL<<63)
typedef struct{q4 m[32],bk,bu;L r[32],v[30],k[12];b1 nc;}Y;typedef struct{L a[96],b[96],c[32][11],u[2][32];Y e,t;q8 o[64];b2 d[16][16],z[64];q4 h[64],k_[32],q[13],na,bv,mm;b1 l[16],g[96],p[13];}s3b_t;typedef struct{q4 e10[256],e13[256],a13[256],e11[64],e12[64],ws[3][64],as[3][64],es[3][64],i3[256],i7[256],i6[256],iw[256];ws_t wc[15];mdp_t mc[6];q4 E0[32],A0[32],am[3][32],em[4][32];b1 E1[32],E2[32],A1[32],A2[32],ar[3][32],ah[3][32],er[4][32],eh[4][32];}cs_t;typedef struct{q4 pm,pv,xe;}sc_t;typedef struct{b1 i9,i0;q8 r;}nz_t;
#define HT_SZ 640u
typedef struct{b2 hk[2][HT_SZ];q8 hw[2][HT_SZ];q4 hn[2];sc_t s9[200],s0[112];b1 l9[8];q4 ns9,ns0,nl9,nnz;nz_t nz[80];u128 sd_n[144];q4 sd_d[144];q4 nsd;b1 nx[32][16][2];b1 st0[16];q4 nst0;b1 e20[32],e21[32],xm0[32],xm1[32],ym1[32],d20[32],d21[32],dx9[32],dx0[32];}p5_t;typedef struct{union{s3b_t s3b;cs_t cs;p5_t p5;}u;q4 s3_op[4],s3_om[4],s3_ox[4],s3_oa[4],s3_oo[4],s3_ong[4],s3_rp1[2],s3_rt[2],s3_rng[2],dW[18],f9,dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMj[19],dm[6],pm[32],Q[64],rw[32],vc[32],A[18],E_[18],W_[18],wb,wm,wsb,f0,s18e,s18a;b1 q_[32],h_[32],R_[64];q8 adv[24];}disc_mem_t;_Static_assert(sizeof(disc_mem_t)<=24u*1024u,"DISC_MEM<=24KiB");_Static_assert(sizeof(s3b_t)%8u==0u,"s3b_t%8");Z int nex(q4 d,q4 mw,exp_t*c,q4*xo,q8*sp){C;int b;if(!c->s){c->s=1;c->b[0]=c->w[0]=0;c->x[0]=0;b=0;F(i,32)c->c[i]=0;}else{b=31;W(b>=0&&(B(d,(q4)b)==c->b[b]||c->c[b])){C;b--;}if(b<0)R 0;c->c[b]++;}W(b>=0){C;if(b==32){*xo=c->x[32];R 1;}q4 u=(q4)b;if(B(d,u)==c->b[b]){c->b[b+1]=c->b[b];c->w[b+1]=c->w[b];c->x[b+1]=c->x[b];if(b<31)c->c[b+1]=0;b++;}else if(c->w[b]<mw&&c->c[b]<2){c->w[b+1]=(b1)(c->w[b]+1);c->b[b+1]=c->c[b];c->x[b+1]=c->x[b]|(1u<<u);if(b<31)c->c[b+1]=0;b++;}else{b--;W(b>=0&&(B(d,(q4)b)==c->b[b]||c->c[b])){C;b--;}if(b>=0)c->c[b]++;}}R 0;}Z int nmd_p(q4 C0,q4 mm,q4 mc,mdp_t*c,q4*vo,q8*sp){C;int b;if(!c->s){c->s=1;c->v[0]=0;c->cs[0]=2;F(i,32)c->c[i]=0;b=0;}else b=31;W(b>=0){C;if(b==32){*vo=c->v[32];R 1;}q4 u=(q4)b;if(c->c[b]>=(B(mm,u)?3:1)){c->c[b]=0;b--;G;}int uv=(int)c->c[b]++,cb=(int)B(C0,u),vh=B(mc,u)?1:0;if(uv==2)uv=-1;b1 ncs=0,cs=c->cs[b];for(int ci=-1;ci<=1;ci++)if(B(cs,(q4)(ci+1)))for(int vv=-vh;vv<=vh;vv++){int s=uv+vv+ci-cb;if(!(s&1)){int nc=s>>1;if(nc>=-1&&nc<=1)ncs|=(b1)(1u<<(nc+1));}}if(!ncs)G;c->v[b+1]=uv==1?c->v[b]+(1u<<u):uv==-1?c->v[b]-(1u<<u):c->v[b];c->cs[b+1]=ncs;if(b<31)c->c[b+1]=0;b++;}R 0;}Z int rrf(D*m,q4 dx,q4 xx,int q,q4 dl,q4 pm[32],b1 r[32],b1 h[32],q8*sp){C;q4 n=0,c=xx^dx,cy=SQ(xx,q)^dl;F(b,31){C;if(B(dx,b)!=B(c,b)){m->Q[n]=1u<<b;m->R_[n++]=(b1)B(c,b+1);}}F(b,32){C;m->rw[b]=pm[b]=0;r[b]=h[b]=0;}F(j,32){C;q4 v=SQ(1u<<j,q);F(b,32){C;if(B(v,b))m->rw[b]|=1u<<j;}}F(b,31){C;if(B(dl,b)!=B(cy,b)){m->Q[n]=m->rw[b];m->R_[n++]=(b1)B(cy,b+1);}}F(i,n){C;q4 mv=m->Q[i];b1 rv=m->R_[i];W(mv){C;q4 hi=mb(mv);if(h[hi]){mv^=pm[hi];rv^=r[hi];}else{pm[hi]=mv;r[hi]=rv;h[hi]=1;break;}}if(!mv&&rv)R 0;}R 1;}Z q4 bas(q4 pm[32],b1 r[32],const b1 h[32],q4*bo,q4 vc[32],q8*sp){U;F(hi,32){U;if(h[hi])F(h2,32){U;if(h2!=hi&&h[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];r[h2]^=r[hi];}}}q4 bs=0,nf=0;F(hi,32)if(h[hi]&&r[hi])bs|=1u<<hi;F(fb,32){U;if(!h[fb]){q4 v=1u<<fb;F(hi,32)if(h[hi]&&B(pm[hi],fb))v|=1u<<hi;vc[nf++]=v;}}*bo=bs;R nf;}Z q4 enm(D*m,q4 dx,q4 xx,int q,q4 dl,q4 o[],q4 mx,q8*sp){if(!rrf(m,dx,xx,q,dl,m->pm,m->q_,m->h_,sp))R 0;q4 bs=0,nf=bas(m->pm,m->q_,m->h_,&bs,m->vc,sp),ct=1,n=0;o[0]=bs;F(k,nf){U;if(ct*2>mx)R 0;F(i,ct){U;o[ct+i]=o[i]^m->vc[k];}ct<<=1;}F(i,ct){U;if(ck(o[i],dx,xx,dl,q))o[n++]=o[i];}R n;}Z int nsg(D*m,q4 d,q4 x,int q,q4 lm,q4 lv_,q4*io,q4*o,q8*sp){C;q4 xs=SQ(x,q),k=pp(xs);if(k>22)R 0;W(*io<(1u<<k)){C;q4 ds=sm(xs,(*io)++);if((ds&lm)==lv_&&rrf(m,d,x,q,ds,m->pm,m->q_,m->h_,sp)){*o=ds;R 1;}}R 0;}Z int nws(D*m,q4 d,q4 mw,int q,q4 lm,q4 lv_,ws_t*w,q4*xo,q4*o,q8*sp){for(;;){C;if(w->h&&nsg(m,d,w->x,q,lm,lv_,&w->si,o,sp)){*xo=w->x;R 1;}if(!nex(d,mw,&w->e,&w->x,sp)){w->h=0;R 0;}w->h=1;w->si=0;}}Z q4 chs(D*m,int iz,q4 dv,q4 xv,q4 dl,q4 a,q4 da,q4 b_,q4 db,q4 tg,chz_t*c,q4*o,q4 mx,q8*sp){if(!iz&&!rrf(m,dv,xv,1,dl,m->pm,m->q_,m->h_,sp))R 0;const q4*pm=iz?m->u.cs.E0:m->pm;const b1*pr_=iz?m->u.cs.E1:m->q_,*ph=iz?m->u.cs.E2:m->h_;
q4 ap=a+da,bp=b_+db,n=0;int b;if(!iz||!c->s){c->s=1;c->v[0]=0;c->b[0]=0;F(i,32)c->c[i]=0;b=0;}else b=31;W(b>=0&&(iz||n<mx)){U;if(b==32){q4 w=c->v[32];if(ck(w,dv,xv,dl,1)&&(iz?dc(a,da,b_,db,w,dv):dc(w,dv,a,da,b_,db))==tg){o[n++]=w;if(iz)R 1;}b--;G;}if(c->c[b]>=2){c->c[b]=0;b--;G;}q4 u=(q4)b,vb=c->c[b]++,nv=c->v[b]|(vb<<u);if(ph[b]&&pr(nv&pm[b])!=pr_[b])G;int df=(iz?((int)(B(ap,u)?B(bp,u):(vb^B(xv,u)))-(int)(B(a,u)?B(b_,u):vb)):((int)B((vb^B(xv,u))?ap:bp,u)-(int)B(vb?a:b_,u)))-(int)c->b[b];if((q4)(df&1)!=B(tg,u))G;c->v[b+1]=nv;c->b[b+1]=(b1)(df<0);if(b<31)c->c[b+1]=0;b++;}R n;}Z int na1(const D*m,q4 a3,q4 a2,q4 a9,q4 M2,a10_t*c,q4*o0,q4*o1,q8*sp){C;const cs_t*S=&m->u.cs;q4 p3=a3+m->dA[13],p9=a9+m->dA[9];int b;if(!c->s){c->s=1;c->a[0]=c->b[0]=0;c->br[0]=0;F(i,32)c->c[i]=0;b=0;}else b=31;W(b>=0){C;if(b==32){if(ck(c->a[32],m->dA[10],m->xA[10],m->dS0[10],0)){*o0=c->a[32];*o1=c->b[32];R 1;}b--;G;}if(c->c[b]>=4){c->c[b]=0;b--;G;}q4 u=(q4)b,ab=c->c[b]++,t0=ab&1,t1=ab>>1,na0=c->a[b]|(t0<<u);if(S->A2[b]&&pr(na0&S->A0[b])!=S->A1[b])G;q4 t0p=t0^B(m->xA[10],u),t2=B(a2,u),t2p=t2^B(m->xA[12],u),bm=B(M2,u);if(MJ(t2,t1,t0)!=bm)G;int d2=(int)MJ(t1,t0p,B(p9,u))-(int)MJ(t1,t0,B(a9,u))-(int)B(c->br[b],0),d3=(int)MJ(t2p,t1,t0p)-(int)bm-(int)B(c->br[b],1),d4=(int)MJ(B(p3,u),t2p,t1)-(int)MJ(B(a3,u),t2,t1)-(int)B(c->br[b],2);if((q4)(d2&1)!=B(m->dMj[12],u)||(q4)(d3&1)!=B(m->dMj[13],u)||(q4)(d4&1)!=B(m->dMj[14],u))G;c->a[b+1]=na0;c->b[b+1]=c->b[b]|(t1<<u);c->br[b+1]=(b1)((d2<0)|((d3<0)<<1)|((d4<0)<<2));if(b<31)c->c[b+1]=0;b++;}R 0;}Z q4 stw(D*m,q4 r,q8*sp){U;cs_t*S=&m->u.cs;q4 *A=m->A,*E_=m->E_,*dA=m->dA,*dE=m->dE,A1=A[r-1],A2=A[r-2],A3=A[r-3],E1=E_[r-1],E2=E_[r-2],E3=E_[r-3];q4 t1=E_[r-4]+S1(E1)+CH(E1,E2,E3)+K39[r],ba=t1+S0(A1)+MJ(A1,A2,A3),be=A[r-4]+t1;if(r<17&&(dc(E1,dE[r-1],E2,dE[r-2],E3,dE[r-3])!=m->dCh[r]||dm(A1,dA[r-1],A2,dA[r-2],A3,dA[r-3])!=m->dMj[r]))R 0;q4 Ap1=A1+dA[r-1],Ap2=A2+dA[r-2],Ep1=E1+dE[r-1],Ep2=E2+dE[r-2],ix=r-14,ns=0,dc19=H9-dA[15]-dE[15],wl[33];b1 c[32],ca[33],ce[33],cc[33],cm[33],c9[33];F(i,32)c[i]=0;wl[0]=0;ca[0]=ce[0]=cc[0]=cm[0]=c9[0]=0;int b=0;W(b>=0&&(r==17||ns<64)){U;if(b==32){q4 wv=wl[32],ar=ba+wv,er=be+wv,wp=wv+m->dW[r];if(ck(er,dE[r],m->xE[r],m->dS1[r],1)){if(r<17){if(ck(ar,dA[r],m->xA[r],m->dS0[r],0)&&(r!=16||s1(wp)-s1(wv)==0u-m->dW[11])){S->ws[ix][ns]=wv;S->as[ix][ns]=ar;S->es[ix][ns]=er;ns++;}}else if(s1(wp)-s1(wv)==0u-m->dW[12]&&!((ar^A1)&HA)){q4 er7=er+dE[17],dt1=dE[14]+S1(er7)-S1(er)+CH(er7,Ep1,Ep2)-CH(er,E1,E2);if(!(dA[14]+dt1)&&dt1+MJ(ar,Ap1,Ap2)-MJ(ar,A1,A2)==HI&&dA[15]+dE[15]+CH(HV,er7,Ep1)-CH(HV,er,E1)==H9){m->W_[17]=wv;A[17]=ar;E_[17]=er;q4 t8=E_[14]+S1(er)+CH(er,E1,E2)+K39[18];m->s18e=A[14]+t8;m->s18a=t8+S0(ar)+MJ(ar,A1,A2);R 1;}}}b--;G;}if(c[b]>=2){c[b]=0;b--;G;}q4 u=(q4)b,wb=c[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);if((r<17&&S->ah[ix][b]&&pr((ba+nw)&S->am[ix][b])!=S->ar[ix][b])||(S->eh[ix][b]&&pr((be+nw)&S->em[ix][b])!=S->er[ix][b]))G;q4 eb=se&1,ab=sa&1,ep=eb^B(m->xE[r],u),ap=r<17?(ab^B(m->xA[r],u)):ab;if(r==17&&B(HA,u)&&ab!=B(A1,u))G;int dfc=(int)B(ep?Ep1:Ep2,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((q4)(dfc&1)!=B(m->dCh[r+1],u))G;int dfm=(int)B(ap?(Ap1|Ap2):(Ap1&Ap2),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];if((q4)(dfm&1)!=B(m->dMj[r+1],u))G;int df9=0;if(r==17){df9=(int)(B(HV,u)?ep:B(Ep1,u))-(int)(B(HV,u)?eb:B(E1,u))-(int)c9[b];if((q4)(df9&1)!=B(dc19,u))G;}wl[b+1]=nw;ca[b+1]=(b1)(sa>>1);ce[b+1]=(b1)(se>>1);cc[b+1]=(b1)(dfc<0);cm[b+1]=(b1)(dfm<0);c9[b+1]=(b1)(df9<0);if(b<31)c[b+1]=0;b++;}R ns;}Z int s14(D*m,q8*sp){C;cs_t*S=&m->u.cs;q4 n4=stw(m,14,sp);
F(i4,n4){C;m->W_[14]=S->ws[0][i4];m->A[14]=S->as[0][i4];m->E_[14]=S->es[0][i4];q4 n5=stw(m,15,sp);F(i5,n5){C;m->W_[15]=S->ws[1][i5];m->A[15]=S->as[1][i5];m->E_[15]=S->es[1][i5];q4 n6=stw(m,16,sp);F(i6,n6){C;m->W_[16]=S->ws[2][i6];m->A[16]=S->as[2][i6];m->E_[16]=S->es[2][i6];if(stw(m,17,sp))R 1;}}}R 0;}Z q8 fib_cnt(q4 A4,q4 a3,q4 E8,q4 e7,q4 c6,q4 f0,q8*sp){q8 dp[4]={1,0,0,0};F(b,31){if(!d_chg(sp,1))R 0;q8 nd[4]={0,0,0,0};q4 a4b=B(A4,b),a3b=B(a3,b),e8b=B(E8,b),e7b=B(e7,b),c6b=B(c6,b),fb=B(f0,b);F(st,4){q8 v=dp[st];if(!v)G;int ce=(int)(st>>1),bf=(int)(st&1);for(int a2=0;a2<2;a2++){int se=a2+(int)c6b+ce,d=(int)MJ(a4b,a3b,(q4)a2)-(e8b?(int)e7b:(se&1))-bf;if((d&1)==(int)fb)nd[((se>>1)<<1)|(d<0)]+=v;}}F(k,4)dp[k]=nd[k];}R dp[0]+dp[1]+dp[2]+dp[3];}Z q4 rv2(q4 e9,q4 e8,q4 d9,q4 x9,q4 d_,q8*sp){q4 rv=0,br=0,ep=e9+d9;F(b,32){C;if(B(x9,b)){F(q,2){int df=(int)(B(ep,b)?B(e8,b):q)-(int)(B(e9,b)?B(e8,b):q)-(int)br;if((q4)(df&1)==B(d_,b)){if(q)rv|=1u<<b;br=df<0;break;}}}else br=(-(int)br<0);}R rv;}Z q4 e7f(cs_t*S,q4 A4,q4 A5,q4 A6,q4 A7,q4 E8,q4 E9,q4 E10,q4 E11,q4 dW11,q4 l0,q4 l1,q4 rm,q4 rv,q4*tw,q8*sp){q4 eb=A7-S0(A6)-MJ(A6,A5,A4),cb=A6-S0(A5),s9=S1(E9),cw=E11-A7-S1(E10)-CH(E10,E9,E8)-K39[11],fm=~rm&0x7fffffffu,ni=0,sub=0,ne=0;do{U;if(ne++>=(1u<<21))break;q4 e7=rv|sub,wt=f11w(cw-e7,dW11);if(wt){q4 a3=e7-eb,c6=cb-MJ(A5,A4,a3),l=((E10-A6-c6-s9-CH(E9,E8,e7)-K39[10])&0x7ffu);if((l==l0||l==l1)&&ni<256){S->i3[ni]=a3;S->i7[ni]=e7;S->i6[ni]=c6;S->iw[ni++]=wt;*tw+=wt;}}sub=(sub-fm)&fm;}W(sub);R ni;}Z q8 fsc(const cs_t*S,q4 A4,q4 E8,q4 ni,q4 f0,q8*sp){q8 sc=0;F(i,ni){U;q8 fc=fib_cnt(A4,S->i3[i],E8,S->i7[i],S->i6[i],f0,sp);if(*sp>=CD)R 0;sc+=(fc>>10)*S->iw[i];}R sc;}Z q4 el8(D*m,q4 rm,q4 rv,q8*sp){U;q4 mw0=f11w(m->wb,m->dW[11]),mw1=f11w(m->wb|m->wsb,m->dW[11]);if(!m->wm||!mw0||!mw1)R 0;cs_t*S=&m->u.cs;q4 *A=m->A,*E_=m->E_,tw=0,ni=e7f(S,A[4],A[5],A[6],A[7],E_[8],E_[9],E_[10],E_[11],m->dW[11],0x28fu,0x26fu,rm,rv,&tw,sp);if(tw<mw0*4||!ni)R 0;q8 bs=0;q4 bf=0;F(fi,1024){U;q4 f0=(0x76fa0003u+((fi>>6)<<12)+((fi&63u)<<6))&0x7fffffffu;q8 sc=fsc(S,A[4],E_[8],ni,f0,sp);if(*sp>=CD)R 0;if(sc>bs){bs=sc;bf=f0;}}m->f0=bf;R bs>0?1:0;}int disc_w11_hint_h930_bounded(u32 dw,u32*bo,u32*mo,u32*so,u64*sp){CHG(sp,1);for(q4 i=1;i<(1u<<23);i++){C;q4 w0=i*0x9e3779b9u;if(!f11w(w0,dw))G;q4 wp=w0+dw,s0w=s0(w0),d0=s0(wp)-s0w,dx=wp^w0,wf=(dw^(dx^dw))&0x7fffffffu,sx=s0(dx),sf=0,fm=0;F(b,32){C;if(B(sx,b)&&!f11d(B(s0w,b)?d0+(2u<<b):d0-(2u<<b)))sf|=1u<<b;}F(b,32){C;if(!B(wf,b)&&!(s0(1u<<b)&sf))fm|=1u<<b;}if(pp(fm)>=12){q4 sfm=fm,bs=w0&~fm,sub=0,ok=1;F(k,32){C;if(pp(sfm)>12)sfm&=sfm-1;}do{C;if(!f11w(bs|sub,dw)){ok=0;break;}sub=(sub-sfm)&sfm;}W(sub);if(ok){*bo=bs;*mo=fm;*so=sfm;R 1;}}}R 0;}I L lz(b1 c){L r={{0,((q8)(c&1u))<<63}};R r;}I L lv(q4 v){L r={{0,0}};r.w[v>>6]=1ULL<<(v&63u);R r;}I L lx(L a,L b){a.w[0]^=b.w[0];a.w[1]^=b.w[1];R a;}
#define LI(a) (((a).w[0]|((a).w[1]&~LBIT))==0)
#define LF(a) lx((a),lz(1))
I int lc(L a,L b){q8 a1=a.w[1]&~LBIT,b1_=b.w[1]&~LBIT;R a.w[0]!=b.w[0]?(a.w[0]<b.w[0]?-1:1):a1!=b1_?(a1<b1_?-1:1):0;}Z int cy(Y*d,const Y*a,q8*sp){C;d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;F(i,32){C;d->m[i]=a->m[i];d->r[i]=a->r[i];}F(i,30){C;d->v[i]=a->v[i];}F(i,12){C;d->k[i]=a->k[i];}R 1;}Z L sand(s3b_t*s,L a,L b,q8*sp){if(!d_chg(sp,1))R lz(0);if(LI(a))R LC(a)?b:lz(0);if(LI(b))R LC(b)?a:lz(0);int c=lc(a,b);if(!c)R LC(a)==LC(b)?a:lz(0);if(c>0){L t=a;a=b;b=t;}F(i,s->na){if(!d_chg(sp,1))R lz(0);if(LC(s->a[i])==LC(a)&&LC(s->b[i])==LC(b)&&!lc(s->a[i],a)&&!lc(s->b[i],b))R lv(s->bv+i);}if(s->na<96){q4 id=s->na++;s->a[id]=a;s->b[id]=b;R lv(s->bv+id);}R lz(0);}
#define SOR(s,a,b,p) LF(sand(s,LF(a),LF(b),p))
Z L smj(s3b_t*s,L u,L c,L y,q8*sp){if(LI(u))R LC(u)?SOR(s,c,y,sp):sand(s,c,y,sp);if(LI(c))R LC(c)?SOR(s,u,y,sp):sand(s,u,y,sp);if(LI(y))R LC(y)?SOR(s,u,c,sp):sand(s,u,c,sp);R!s->mm?lx(y,sand(s,lx(y,u),lx(y,c),sp)):s->mm==1?lx(u,sand(s,lx(u,y),lx(u,c),sp)):lx(c,sand(s,lx(c,y),lx(c,u),sp));}Z int sadd(Y*t,q4 m,L r,int ec,q8*sp){C;W(m){C;q4 h=mb(m);if(t->m[h]){m^=t->m[h];r=lx(r,t->r[h]);}else{t->m[h]=m;t->r[h]=r;R 1;}}if(ec&&!(LI(r)&&!LC(r))&&t->nc<12)t->k[t->nc++]=r;R 0;}Z int sev(const Y*t,q4 m,L*o,q8*sp){C;L r=lz(0);W(m){C;q4 h=mb(m);if(t->m[h]){m^=t->m[h];r=lx(r,t->r[h]);}else R 0;}*o=r;R 1;}I L ly(q4 v,q4 yk){R(yk<4&&v==22)?lz((b1)(yk&1)):(yk<4&&v==23)?lz((b1)((yk>>1)&1)):lv(v);}Z int sprop(s3b_t*s,Y*t,q4 yk,q8*sp){int ch_=1;for(q4 it=0;it<96&&ch_;it++){C;ch_=0;for(q4 b=6;b<=29;b++){C;if(!B(t->bk,b))G;if(!B(t->bu,b)){t->bu|=1u<<b;if(sadd(t,s->k_[b]^(1u<<b),lx(ly(b-6,yk),t->v[b]),1,sp))ch_=1;}if(b<29&&!B(t->bk,b+1)){L y=ly(b-6,yk),uv;if(B(0x11002400u,b)){t->v[b+1]=SOR(s,y,t->v[b],sp);t->bk|=1u<<(b+1);ch_=1;}else if(sev(t,1u<<b,&uv,sp)){t->v[b+1]=smj(s,uv,t->v[b],y,sp);t->bk|=1u<<(b+1);ch_=1;}else if(sev(t,s->k_[b],&uv,sp)){t->v[b+1]=smj(s,lx(lx(uv,y),t->v[b]),t->v[b],y,sp);t->bk|=1u<<(b+1);ch_=1;}}}for(q4 b=7;b<=29;b++){C;if(!B(t->bk,b)){L l;if(sev(t,s->k_[b]^(1u<<b),&l,sp)){t->v[b]=lx(l,ly(b-6,yk));t->bk|=1u<<b;t->bu|=1u<<b;ch_=1;}}}CK(sp);}R 1;}Z int arow(s3b_t*s,q4*nr,L f,q8*sp){C;b2 t[16];q4 k=0;FE(f,id,sp)if(k<16)t[k++]=(b2)id;}if(k<2)R 1;F(i,*nr){C;if(s->l[i]==k){int eq=1;F(j,k)if(s->d[i][j]!=t[j]){eq=0;break;}if(eq)R 1;}}if(*nr<16){C;F(j,k)s->d[*nr][j]=t[j];s->l[*nr]=(b1)k;(*nr)++;}R 1;}Z q4 paar(s3b_t*s,q4 nr,q8 sd,q8*out,q4*ngo,int r4,q8*sp){q4 xs=0,ng=0;b2 nc=1024;q8 rg=sd*6364136223846793005ULL+1;if(out)F(i,s->na){U;if((r4||s->g[i])&&ng<64)out[ng++]=((q8)1<<48)|((q8)(s->bv+i)<<32)|((q8)(2*i)<<16)|(2*i+1);}for(q4 it=0;it<64&&nc<32768;it++){U;F(i,64){U;s->h[i]=s->z[i]=0;}b2 bc=1;q4 bp=0,nt=0;F(r,nr){U;q4 l=s->l[r];F(i,l){U;for(q4 j=i+1;j<l;j++){U;b2 a=s->d[r][i],b=s->d[r][j];q4 k=a>b?(((q4)b<<16)|a):(((q4)a<<16)|b),h=(k*2654435761u)&63u;F(p,64){U;if(!s->h[h]||s->h[h]==k)break;h=(h+1u)&63u;}if(!s->h[h])s->h[h]=k;b2 c=++s->z[h];if(c>bc){bc=c;bp=k;nt=1;}else if(c==bc&&bc>=2&&sd&&!((rg=rg*6364136223846793005ULL+1)%(++nt)))bp=k;}}}if(bc<2)break;b2 pa_=(b2)(bp>>16),pb=(b2)(bp&65535),nv=nc++;if(out&&ng<64)out[ng++]=((q8)2<<48)|((q8)nv<<32)|((q8)pa_<<16)|pb;xs++;F(r,nr){U;q4 l=s->l[r];int ha=0,hb=0;F(j,l){U;if(s->d[r][j]==pa_)ha=1;else if(s->d[r][j]==pb)hb=1;}if(!ha||!hb)G;q4 nl=0;F(j,l){U;if(s->d[r][j]!=pa_&&s->d[r][j]!=pb)s->d[r][nl++]=s->d[r][j];}s->d[r][nl++]=nv;s->l[r]=(b1)nl;}}F(r,nr){U;if(s->l[r]>1){xs+=s->l[r]-1;if(out)for(q4 j=1;j<s->l[r]&&ng<64;j++){U;out[ng++]=((q8)2<<48)|((q8)(2048+r)<<32)|((q8)s->d[r][j-1]<<16)|s->d[r][j];}}}if(ngo)*ngo=ng;R xs;}Z int schk(s3b_t*s,q4 sl,q4 yk,q8*sp){C;const b1 sb[5]={9,12,19,20,26};q4 nc=0;F(i,s->t.nc)if(nc<11)s->c[sl][nc++]=s->t.k[i];F(si,5){C;q4 b=sb[si];L y=ly(b-6,yk),p_,uv=lz(0);if(B(0x11002400u,b))p_=SOR(s,y,s->t.v[b],sp);else{sev(&s->t,1u<<b,&uv,sp);p_=smj(s,uv,s->t.v[b],y,sp);}L df=lx(p_,s->t.v[b+1]);if(!(LI(df)&&!LC(df))&&nc<11)s->c[sl][nc++]=df;CK(sp);}W(nc<11)s->c[sl][nc++]=lz(0);R 1;}Z int sbld(s3b_t*s,q4 bv,q4 mm,q4 bk,q4 bkt,q8*sp){C;const b1 gsw[5]={0,0,0,2,0},gb[5]={6,29,27,27,31};s->bv=bv;s->mm=mm;s->na=0;F(i,32)s->e.m[i]=0;s->e.bk=bk;s->e.bu=s->e.nc=0;s->e.v[6]=lz(0);F(i,12){sadd(&s->e,s->q[i],lz(s->p[i]),0,sp);CK(sp);}sadd(&s->e,s->q[12],lv(25),0,sp);if(bv==29)R 1;if(!sprop(s,&s->e,bkt,sp))R 0;
F(bm,32){if(!cy(&s->t,&s->e,sp))R 0;F(d,5){b1 v=(b1)B(bm,d);if(gsw[d]==2){s->t.bk|=1u<<gb[d];s->t.v[gb[d]]=lz(v);}else sadd(&s->t,1u<<gb[d],lz(v),1,sp);if(!sprop(s,&s->t,bkt,sp))R 0;}if(!schk(s,bm,bkt,sp))R 0;}R 1;}Z int srows(s3b_t*s,q4 msk,int r4,q4*nao,q4*nro,q8*sp){C;q4 na=0,nr=0,nb=r4>=0?2:32,bv=s->bv;F(i,s->na){C;s->g[i]=(b1)(r4>=0);}if(r4<0){F(ci,11)if(B(msk,ci))F(bm,32){C;FE(s->c[bm][ci],id,sp)if(id>=bv&&id<bv+96)s->g[id-bv]=1;}}}for(int i=(int)s->na-1;i>=0;i--){C;if(s->g[i]){na++;FE(s->a[i],id,sp)if(id>=bv&&id<bv+96)s->g[id-bv]=1;}FE(s->b[i],id,sp)if(id>=bv&&id<bv+96)s->g[id-bv]=1;}}}F(i,s->na){C;if(s->g[i]&&(!arow(s,&nr,s->a[i],sp)||!arow(s,&nr,s->b[i],sp)))R 0;}F(ci,11)if(r4>=0||B(msk,ci))F(bm,nb)if(!arow(s,&nr,s->c[bm][ci],sp))R 0;if(r4>0)F(u,2)F(b,32)if(!arow(s,&nr,s->u[u][b],sp))R 0;if(nao)*nao=na;*nro=nr;R 1;}int disc_s3b_6c_h930_bounded(D*m,u64*sp){CHG(sp,1);s3b_t*s=&m->u.s3b;{q8*zp=(q8*)s;F(i,sizeof(s3b_t)/8u){C;zp[i]=0;}}F(b,32){C;s->k_[b]=0;}F(j,32){C;q4 v=s0(1u<<j);F(b,32){C;if(B(v,b))s->k_[b]|=1u<<j;}}q4 ei=0;F(b,6){C;s->q[ei]=s->k_[b]^(1u<<b);s->p[ei++]=0;}F(b,32){C;if(B(0x11002400u,b)){s->q[ei]=s->k_[b];s->p[ei++]=0;}}s->q[ei]=s->k_[0]^s->k_[11];s->p[ei++]=0;s->q[ei]=s->k_[3]^s->k_[20];s->p[ei++]=1;s->q[12]=s->k_[2]^s->k_[30];s->p[12]=0;F(bkt,4){C;q4 bc=~0u,bp=0,bm=0,ba=0,bo=0,bx=0;F(mm,3){C;if(!sbld(s,26,mm,1u<<6,bkt,sp))R 0;for(q4 msk=1;msk<2048;msk++){C;q4 k=pp(msk);if(k<4||k>8)G;q4 na=0,nr=0;if(!srows(s,msk,-1,&na,&nr,sp))R 0;if(!na||!nr)G;q4 nx=paar(s,nr,0,0,0,0,sp),no=32*(k-1)+31,cst=nx+na+no;CK(sp);if(cst<bc){bc=cst;bp=mm;bm=msk;ba=na;bo=no;bx=nx;}}}if(!bm||!sbld(s,26,bp,1u<<6,bkt,sp))R 0;for(q8 sd=0;sd<=600;sd++){C;q4 na=0,nr=0;if(!srows(s,bm,-1,&na,&nr,sp))R 0;q4 nx=paar(s,nr,sd,s->o,&m->s3_ong[bkt],0,sp);CK(sp);if(!sd||nx<bx)bx=nx;}m->s3_op[bkt]=bp;m->s3_om[bkt]=bm;m->s3_ox[bkt]=bx;m->s3_oa[bkt]=ba;m->s3_oo[bkt]=bo;if(bkt<2){if(!sbld(s,29,bp,(1u<<6)|(1u<<27),4,sp))R 0;s->e.v[27]=lv(25);sadd(&s->e,1u<<27,lv(26),1,sp);sadd(&s->e,1u<<29,lv(27),1,sp);sadd(&s->e,1u<<6,lv(28),1,sp);if(!sprop(s,&s->e,4,sp))R 0;F(u25,2){C;if(!cy(&s->t,&s->e,sp))R 0;sadd(&s->t,1u<<25,lz((b1)u25),1,sp);if(!sprop(s,&s->t,4,sp))R 0;F(b,32){C;sev(&s->t,1u<<b,&s->u[u25][b],sp);}if(!schk(s,u25,4,sp))R 0;}q4 bp1=~0u,bt=~0u;for(q8 sd=0;sd<64;sd++){C;q4 nr=0;if(!srows(s,0,0,0,&nr,sp))R 0;q4 x1=paar(s,nr,sd,0,0,1,sp);CK(sp);if(x1+s->na+20<bp1)bp1=x1+s->na+20;if(!srows(s,0,1,0,&nr,sp))R 0;q4 xt=paar(s,nr,sd,s->o,&m->s3_rng[bkt],1,sp);CK(sp);if(xt+s->na+20<bt)bt=xt+s->na+20;}m->s3_rp1[bkt]=bp1;m->s3_rt[bkt]=bt;}}R 1;}int disc_hit7_core_bounded(D*m,u64*sp){CHG(sp,1);cs_t*S=&m->u.cs;q4 *dA=m->dA,*xA=m->xA,*dE=m->dE,*xE=m->xE,*dS0=m->dS0,*dS1=m->dS1,*dCh=m->dCh,*dMj=m->dMj,*A=m->A,*E_=m->E_,*dW=m->dW;F(i,3)if(!rrf(m,dA[14+i],xA[14+i],0,dS0[14+i],S->am[i],S->ar[i],S->ah[i],sp)||!rrf(m,dE[14+i],xE[14+i],1,dS1[14+i],S->em[i],S->er[i],S->eh[i],sp))R 0;if(!rrf(m,dE[17],xE[17],1,dS1[17],S->em[3],S->er[3],S->eh[3],sp)||!rrf(m,dE[8],xE[8],1,dS1[8],S->E0,S->E1,S->E2,sp)||!rrf(m,dA[10],xA[10],0,dS0[10],S->A0,S->A1,S->A2,sp))R 0;q4 ne0=enm(m,dE[10],xE[10],1,dS1[10],S->e10,256,sp),ne3=enm(m,dE[13],xE[13],1,dS1[13],S->e13,256,sp);q4 na3=enm(m,dA[13],xA[13],0,dS0[13],S->a13,256,sp);if(!ne0||!ne3||!na3)R 0;q4 pm9[32],be9=0,ve9[32];b1 pr9[32],ph9[32];if(!rrf(m,dE[9],xE[9],1,dS1[9],pm9,pr9,ph9,sp))R 0;q4 nfe9=bas(pm9,pr9,ph9,&be9,ve9,sp),ne9=nfe9<=24?(1u<<nfe9):0;q4 pma9[32],ba9=0,va9[32];b1 pra9[32],pha9[32];if(!rrf(m,dA[9],xA[9],0,dS0[9],pma9,pra9,pha9,sp))R 0;q4 nfa9=bas(pma9,pra9,pha9,&ba9,va9,sp),na9=nfa9<=24?(1u<<nfa9):0;
q4 pm2[32],b12=0,v12[32];b1 pr2[32],ph2[32];if(!rrf(m,dA[12],xA[12],0,dS0[12],pm2,pr2,ph2,sp))R 0;q4 nf2=bas(pm2,pr2,ph2,&b12,v12,sp),na2=nf2<=24?(1u<<nf2):0;chz_t cz_;q4 e9=be9;F(i9,ne9){if(i9)e9^=ve9[cz(i9)];C;if(!ck(e9,dE[9],xE[9],dS1[9],1))G;F(i0,ne0){C;q4 e10=S->e10[i0],n1=chs(m,0,dE[11],xE[11],dS1[11],e10,dE[10],e9,dE[9],dCh[12],&cz_,S->e11,64,sp);F(i1,n1){C;q4 e11=S->e11[i1],n2=chs(m,0,dE[12],xE[12],dS1[12],e11,dE[11],e10,dE[10],dCh[13],&cz_,S->e12,64,sp);F(i2,n2){C;q4 e12=S->e12[i2];F(i3,ne3){C;q4 e13=S->e13[i3];if(dc(e13,dE[13],e12,dE[12],e11,dE[11])!=dCh[14])G;F(ia3,na3){C;q4 a13=S->a13[ia3],a12=b12;F(ia2,na2){if(ia2)a12^=v12[cz(ia2)];C;if(!ck(a12,dA[12],xA[12],dS0[12],0))G;q4 s2=S0(a12);q4 a9=ba9;F(ia9,na9){if(ia9)a9^=va9[cz(ia9)];C;if(!ck(a9,dA[9],xA[9],dS0[9],0))G;q4 a10=0,a11=0;a10_t ca;ca.s=0;W(na1(m,a13,a12,a9,a13-s2-e13+a9,&ca,&a10,&a11,sp)){C;q4 a8=pa(e12,a12,a11,a10,a9);if(!ck(a8,dA[8],xA[8],dS0[8],0)||dm(a10,dA[10],a9,dA[9],a8,dA[8])!=dMj[11])G;q4 a7=pa(e11,a11,a10,a9,a8);if(dm(a9,dA[9],a8,dA[8],a7,0)!=dMj[10])G;A[7]=a7;A[6]=pa(e10,a10,a9,a8,a7);A[8]=a8;A[9]=a9;A[10]=a10;A[11]=a11;A[12]=a12;A[13]=a13;E_[9]=e9;E_[10]=e10;E_[11]=e11;E_[12]=e12;E_[13]=e13;if(!s14(m,sp))G;cz_.s=0;q4 e8=0;W(chs(m,1,dE[8],xE[8],dS1[8],e10,dE[10],e9,dE[9],dCh[11],&cz_,&e8,1,sp)){C;q4 w12=e12-a8-e8-S1(e11)-CH(e11,e10,e9)-K39[12],wp12=w12+dW[12];if(s0(wp12)-s0(w12)+dW[11])G;A[5]=pa(e9,a9,a8,a7,A[6]);A[4]=pa(e8,a8,a7,A[6],A[5]);E_[8]=e8;q4 rv_=rv2(e9,e8,dE[9],xE[9],dE[10]-dW[10]-dS1[9],sp);CK(sp);if(!el8(m,xE[9],rv_,sp))G;q4 w13=e13-a9-e9-S1(e12)-CH(e12,e11,e10)-K39[13];C;q4 o[44]={dE[15],dA[15],A[4],A[5],A[6],a7,e8,e9,e10,e11,w12,w13,m->W_[14],m->W_[15],m->W_[16],m->W_[17],A[15],A[15]+dA[15],A[16],A[16]+dA[16],A[17],E_[15],E_[15]+dE[15],E_[16],E_[16]+dE[16],E_[17],E_[17]+dE[17],m->s18e,m->s18a,dW[9],dW[11],dW[12],HE,HV,HA,H9,m->f0,0x3ffe3c0fu,0x70c05u,0x28fu,0x71005u,0x26fu,0x70bc5u,m->f9};F(q,22){C;m->adv[q]=((q8)o[2*q]<<32)|o[2*q+1];}m->adv[22]=m->adv[23]=0;R 1;}}}}}}}}}}R 0;}
/* ---- Bounded S17* exact P5a_T1 pair discovery & selection (0 recursion, 100% CHG-metered!) ---- */
Z q4 scb_iter(q4 d,sc_t*o,q4 mx,q8*sp){q4 sb[64],sc[64],spm[64],spv[64],sxe[64],top=0,n=0;sb[0]=0;sc[0]=0;spm[0]=0;spv[0]=0;sxe[0]=0;top=1;W(top>0){C;top--;q4 b=sb[top],c=sc[top],pm=spm[top],pv=spv[top],xe=sxe[top];if(b==32u){if(n<mx){o[n].pm=pm;o[n].pv=pv;o[n].xe=xe;n++;}G;}q4 db=B(d,b);if(c==db){sb[top]=b+1u;sc[top]=c;spm[top]=pm;spv[top]=pv;sxe[top]=xe;top++;G;}q4 bt=1u<<b;sb[top]=b+1u;sc[top]=1u;spm[top]=pm|bt;spv[top]=pv|bt;sxe[top]=xe|bt;top++;sb[top]=b+1u;sc[top]=0u;spm[top]=pm|bt;spv[top]=pv;sxe[top]=xe|bt;top++;}R n;}Z int gs1_clean(q4 M31,q4 pm,q4*rk,q4*ndp,q4*dr,q4*dx,q8*sp){q4 fm=~pm,pv_k[32],pv_m[32],pv_r[32],pv_x[32];q4 np=0,nd=0;F(j,31){C;if(!B(M31,j))G;q4 rt=(1u<<((j+6u)&31u))|(1u<<((j+11u)&31u))|(1u<<((j+25u)&31u));q4 xf=rt&fm,xp=rt&pm,rd=1u<<(j+1u);W(xf){C;q4 lb=xf&(0u-xf);q4 fnd=0;F(i,np){C;if(pv_k[i]==lb){xf^=pv_m[i];rd^=pv_r[i];xp^=pv_x[i];fnd=1;break;}}if(!fnd){pv_k[np]=lb;pv_m[np]=xf;pv_r[np]=rd;pv_x[np]=xp;np++;break;}}if(!xf){dr[nd]=rd;dx[nd]=xp;nd++;}}*rk=np;*ndp=nd;R 1;}Z int mD_c(const q4*dr,const q4*dx,q4 nd,q4 pv,q4 sh,b1*dd,b1*dxx,q4 rq,q4*rq_o,q8*sp){F(i,nd){C;b1 bt=(b1)(1u<<(sh+i));if(pp(dx[i]&pv)&1u)rq|=(q4)bt;F(b,32){C;if(b&&B(dr[i],b))dd[b]|=bt;if(B(dx[i],b))dxx[b]|=bt;}}*rq_o=rq;R 1;}Z q8 r22_c(q4 x9,q4 x0,q4 p0,q8*sp){C;if(x9&x0)R 0;q4 nd=0u-0x00100040u,pm[32];F(j,32){C;q4 m=0;if(j==12||j==17||j==31)m|=1u;if(j==26||j==31||j==13)m|=2u;if(j==31||j==4||j==18)m|=4u;pm[j]=m;}q8 tot=0;F(s,8){C;q4 sg=0;if(B(s,0))sg-=(1u<<6);else sg+=(1u<<6);if(B(s,1))sg-=(1u<<20);else sg+=(1u<<20);if(B(s,2))sg-=(1u<<25);else sg+=(1u<<25);q4 t23=nd-sg;q8 dp[16],nq[16];F(i,16){C;dp[i]=0;}dp[0]=1;F(b,31){C;q4 tb=B(t23,b),m=pm[b];F(i,16){C;nq[i]=0;}if(!B(x0,b)){q4 sh=B(x9,b)?0u:1u;F(c,2){C;q4 sm=tb+c;if(sm&1u)G;q4 bi=c<<3,bo=(sm>>1)<<3;F(p,8){C;q8 v=dp[bi|p]<<sh;if(v){nq[bo|p]+=v;nq[bo|(p^m)]+=v;}}}}else{q4 a=B(p0,b),r2=a^1u;F(c,2){C;q4 bi=c<<3;F(e2,2){C;q4 sm=(e2?0u:a)+tb+c;if((sm&1u)!=(e2?0u:r2))G;q4 bo=(sm>>1)<<3,px=e2?m:0u;F(p,8){C;q8 v=dp[bi|p];if(v)nq[bo|(p^px)]+=v;}}}}F(i,16){C;dp[i]=nq[i];}}q4 tb=B(t23,31),m=pm[31],a9=B(x9,31),a0=B(x0,31),l0=B(p0,31),wt=1u+a0;F(c,2)F(e1,2){C;if(a9&&!e1)G;if(!a9&&a0&&e1)G;F(e0,2){if(a0&&e0!=l0)G;F(e2,2){if((((e2?e1:e0)+tb+c)&1u)==(e2?(e0^a0):e1))tot+=dp[(c<<3)|(s^(e2?m:0u))]*(q8)wt;}}}}R tot;}I int ht_add(p5_t*P,q4 buf,q4 k,q8 w,q8*sp){C;q4 h=(q4)(((k*2654435761u)>>16)%HT_SZ);W(P->hk[buf][h]&&P->hk[buf][h]!=(b2)k){C;if(++h==HT_SZ)h=0;}if(!P->hk[buf][h]){if(P->hn[buf]>=HT_SZ)R 0;P->hn[buf]++;P->hk[buf][h]=(b2)k;P->hw[buf][h]=w;}else P->hw[buf][h]+=w;R 1;}I int ht_clr(p5_t*P,q4 buf,q8*sp){F(i,HT_SZ){C;P->hk[buf][i]=0;}P->hn[buf]=0;R 1;}
/* Single-parity exact m1a DFA (<= 7 KiB stack; s partitions accepted strings disjointly). */
#define M1A_MAXS 16u
Z int m1a_dfa_s(p5_t*P,q4 EL17,q4 ER17,q4 EL16,q4 ER16,q4 A17,q4 AL16,q4 AR16,q4 K18,q4 s,q8*sp){Z const b1 ptab[32]={0,0,0,0,0,0,0,0,2,0,4,1,0,0,0,0,0,0,0,4,2,0,1,0,0,0,0,0,0,0,0,7};q4 t18=H9-H939_DA15-H939_DE15,dt2=H939_DA15-H9;q4 sg=0;if(B(s,0))sg-=(1u<<9);else sg+=(1u<<9);if(B(s,1))sg-=(1u<<18);else sg+=(1u<<18);if(B(s,2))sg-=(1u<<29);else sg+=(1u<<29);q4 t19=dt2-sg;b2 nx0[32][96];b1 r0[96],r1[96];F(i,96){C;r0[i]=0;}r0[32]=1;F(b,32){C;F(i,96){C;r1[i]=0;nx0[b][i]=0xffffu;}int df=(int)B(ER17,b)-(int)B(EL17,b),dg=(int)B(ER16,b)-(int)B(EL16,b);q4 t18b=B(t18,b),kb=B(K18,b),t19b=B(t19,b),a7=B(A17,b),l6=B(AL16,b),r6=B(AR16,b),pmv=ptab[b],ms=(b==31u)?1u:0u;F(st,96){C;if(!r0[st])G;int br=(int)(st>>5)-1;q4 ca=(st>>4)&1u,cm=(st>>3)&1u,p=st&7u;q4 c0=255u,c1=255u;F(e,2){int v=(e?df:dg)-br;if((q4)((v+4)&1)!=t18b)G;int nb=((int)t18b-v)>>1;if(nb<-1||nb>1)G;q4 sa=e+kb+ca,a=sa&1u,ar=a^ms,sm=MJ(a,a7,l6)+t19b+cm;if((sm&1u)!=MJ(ar,a7,r6))G;q4 ns=((((q4)(nb+1)<<1)|(sa>>1))<<1|(sm>>1))<<3|(p^(a?pmv:0u));r1[ns]=1;if(e)c1=ns;else c0=ns;}nx0[b][st]=(b2)(c0|(c1<<8));}F(i,96){C;r0[i]=r1[i];}}int any=0;b1 cm[96],ncm[96];F(st,96){C;if((st&7u)==s&&r0[st]){cm[st]=0;any=1;}else cm[st]=255;}if(!any){P->nst0=0;R 0;}for(int b=31;b>=0;b--){C;q4 sig_k[M1A_MAXS];q4 ns_=0;F(st,96){C;ncm[st]=255;q4 p=nx0[b][st];if(p==0xffffu)G;q4 n0=p&255u,n1=p>>8;q4 c0=(n0<96)?cm[n0]:255u,c1=(n1<96)?cm[n1]:255u;if(c0==255u&&c1==255u)G;q4 k=c0|(c1<<8),id=M1A_MAXS;F(i,ns_){C;if(sig_k[i]==k){id=i;break;}}if(id==M1A_MAXS){if(ns_>=M1A_MAXS)R -1;sig_k[ns_]=k;P->nx[b][ns_][0]=(b1)c0;P->nx[b][ns_][1]=(b1)c1;id=ns_++;}ncm[st]=(b1)id;}F(st,96){C;cm[st]=ncm[st];}}if(cm[32]==255){P->nst0=0;R 0;}P->st0[0]=cm[32];P->nst0=1;R 1;}Z q8 p20_c(p5_t*P,q4 EL17,q4 ER17,sc_t c19,q8*sp){C;q4 pm=c19.pm,pv=c19.pv,xe=c19.xe,M1=S1(xe),b17=(EL17^ER17)&~xe,pl=pm|b17,rk=0,nd=0,dr[32],dx[32];if(!gs1_clean(M1&0x7fffffffu,pl,&rk,&nd,dr,dx,sp))R 0;if(nd>12)R 0;q4 bc=M1+H939_DE16;b1 em[32],bm[32];F(b,32){C;em[b]=bm[b]=0;if(B(xe,b)){if(B(pv,b)){bc+=((B(ER17,b)-1u)<<b);em[b]=2;}else{bc-=(B(EL17,b)<<b);em[b]=1;}}else if(B(b17,b)){int dv=(int)B(ER17,b)-(int)B(EL17,b);bm[b]=dv==1?2:(dv==-1?1:0);if(dv==-1)bc-=(1u<<b);}}F(b,32){C;P->d20[b]=0;P->dx9[b]=0;}q4 rq=0;if(!mD_c(dr,dx,nd,pv,0,P->d20,P->dx9,0,&rq,sp))R 0;q4 da=(M1&0x7fffffffu)<<1;q4 cur=0,nxt=1;if(!ht_clr(P,0,sp)||!ht_clr(P,1,sp))R 0;F(i,P->nst0){C;q4 k=((q4)P->st0[i]<<9)|1u;if(!ht_add(P,0,k,1ULL,sp))R 0;}F(b,32){C;if(!ht_clr(P,nxt,sp))R 0;q4 cb=B(bc,b),al=B(da,b),d0=P->d20[b],x0=P->dx9[b],e0=em[b],b0=bm[b];F(h,HT_SZ){C;if(!P->hk[cur][h])G;q4 k=(q4)P->hk[cur][h]-1u;q8 w=P->hw[cur][h];q4 st=k>>9,cd=(k>>8)&1u,p=k&255u;F(e,2){q4 ns=P->nx[b][st][e];if(ns==255u)G;q4 ie=mp2(em[b],e);(void)e0;F(x,2){if(!b0&&x)G;q4 sm=cb+ie+mp2(bm[b],x)+cd,db=sm&1u;if(db&&!al)G;q4 nk=((ns<<9)|((sm>>1)<<8)|(p^(db?d0:0u)^(x?x0:0u)))+1u;if(!ht_add(P,nxt,nk,w,sp))R 0;}}}if(!P->hn[nxt]){R 0;}q4 tmp=cur;cur=nxt;nxt=tmp;}q8 sum=0;F(h,HT_SZ){C;if(P->hk[cur][h]&&(((q4)P->hk[cur][h]-1u)&255u)==rq)sum+=P->hw[cur][h];}R sum<<(32u-pp(pl)-rk);}Z q8 p20_21_c(p5_t*P,q4 EL17,q4 ER17,sc_t c19,sc_t c20,q8*sp){C;q4 m9=c19.pm,v9=c19.pv,x9=c19.xe,m0=c20.pm,v0=c20.pv,x0=c20.xe,M9=S1(x9),M0=S1(x0),b17=(EL17^ER17)&~x9;q4 bx=(b17|(x0&~x9))&~m9,by=(x9&~x0)&~m0,mj=m9|bx,nj=m0|by,r9=0,nd9=0,r0=0,nd0=0,dr[32],dx[32],d0r[32],d0x[32];if(!gs1_clean(M9&0x7fffffffu,mj,&r9,&nd9,dr,dx,sp))R 0;if(!gs1_clean(M0&0x7fffffffu,nj,&r0,&nd0,d0r,d0x,sp))R 0;q4 b20=M9+H939_DE16,b21=M0+H939_DE17;F(b,32){C;P->e20[b]=P->e21[b]=P->xm0[b]=P->xm1[b]=P->ym1[b]=0;P->d20[b]=P->d21[b]=P->dx9[b]=P->dx0[b]=0;
q4 bt=1u<<b,i9=B(x9,b),i0=B(x0,b),p9=B(m9,b),q9=B(v9,b),p0=B(m0,b),q0=B(v0,b);if(i9){if(q9){b20+=((B(ER17,b)-1u)<<b);P->e20[b]=2;}else{b20-=(B(EL17,b)<<b);P->e20[b]=1;}}else if(B(b17,b)){int dv=(int)B(ER17,b)-(int)B(EL17,b);if(p9)b20+=((q9?0u:(q4)dv)<<b);else{P->xm0[b]=dv==1?2:(dv==-1?1:0);if(dv==-1)b20-=bt;}}if(i0&&i9){b21+=((q0?(0u-q9):((q9^1u)-1u))<<b);P->e21[b]=q0?1:2;}else if(i0){if(p9){b21+=((q0?(0u-q9):(q9-1u))<<b);P->e21[b]=q0?1:2;}else{b21-=bt;P->xm1[b]=q0?2:1;P->e21[b]=q0?1:2;}}else if(i9){if(p0)b21+=((q9?(0u-q0):q0)<<b);else{P->ym1[b]=q9?2:1;if(q9)b21-=bt;}}}q4 rq=0;if(!mD_c(dr,dx,nd9,v9,0,P->d20,P->dx9,0,&rq,sp))R 0;if(!mD_c(d0r,d0x,nd0,v0,nd9,P->d21,P->dx0,rq,&rq,sp))R 0;q4 a20=(M9&0x7fffffffu)<<1,a21=(M0&0x7fffffffu)<<1;q4 cur=0,nxt=1;if(!ht_clr(P,0,sp)||!ht_clr(P,1,sp))R 0;F(i,P->nst0){C;q4 k=((q4)P->st0[i]<<12)|1u;if(!ht_add(P,0,k,1ULL,sp))R 0;}F(b,32){C;if(!ht_clr(P,nxt,sp))R 0;q4 c20=B(b20,b),c21=B(b21,b),l20=B(a20,b),l21=B(a21,b),u0=P->d20[b],u1=P->d21[b],v1=P->dx9[b],w1=P->dx0[b];b1 f0=P->e20[b],f1=P->e21[b],g0=P->xm0[b],g1=P->xm1[b],h1=P->ym1[b];q4 hbx=B(bx,b),hby=B(by,b);F(h,HT_SZ){C;if(!P->hk[cur][h])G;q4 k=(q4)P->hk[cur][h]-1u;q8 w=P->hw[cur][h];q4 st=k>>12,s0c=(k>>10)&3u,s1c=(k>>8)&3u,p=k&255u;F(e,2){q4 ns=P->nx[b][st][e];if(ns==255u)G;q4 i0e=mp2(f0,e),i1e=mp2(f1,e);F(x,2){if(!hbx&&x)G;q4 q0_=c20+i0e+mp2(g0,x)+s0c,db0=q0_&1u;if(db0&&!l20)G;q4 px=p^(db0?u0:0u)^(x?v1:0u),ix1=mp2(g1,x);F(y,2){if(!hby&&y)G;q4 q1_=c21+i1e+ix1+mp2(h1,y)+s1c,db1=q1_&1u;if(db1&&!l21)G;q4 nk=((ns<<12)|((q0_>>1)<<10)|((q1_>>1)<<8)|(px^(db1?u1:0u)^(y?w1:0u)))+1u;if(!ht_add(P,nxt,nk,w,sp))R 0;}}}}if(!P->hn[nxt]){R 0;}q4 tmp=cur;cur=nxt;nxt=tmp;}q8 sum=0;F(h,HT_SZ){C;if(P->hk[cur][h]&&(((q4)P->hk[cur][h]-1u)&255u)==rq)sum+=P->hw[cur][h];}R sum<<(64u-pp(mj)-pp(nj)-r9-r0);}Z q4 s17_k18(q4 AL14,q4 EL14,q4 AL15,q4 AL16,q4 EL15,q4 EL16,q4 A17,q4 EL17,q4 d){q4 a7=A17+d,e7=EL17+d;q4 eb=AL14+EL14+S1(e7)+CH(e7,EL16,EL15)+H939_K18C;q4 ab=eb-AL14+S0(a7)+MJ(a7,AL16,AL15);R ab-eb;}Z int s17_check_shift(q4 AL14,q4 AR14,q4 EL14,q4 ER14,q4 AL15,q4 AR15,q4 EL15,q4 ER15,q4 AL16,q4 AR16,q4 EL16,q4 ER16,q4 A17,q4 EL17,q4 ER17,q4 WL17,q4 d){q4 al=A17+d,el=EL17+d,er=ER17+d,wl=WL17+d;q4 dD18=AR14-AL14,dH18=ER14-EL14,dt1_req=0u-dD18,dt2_req=HI-dt1_req;q4 ds1t=s1(WL17^HI)-s1(WL17),ds0t=s0(WL17^HI)-s0(WL17);if((el^er)!=H939_XE17||(er-el)!=H939_DE17||(al>>31)!=1u)R 0;if((s1(wl^HI)-s1(wl))!=ds1t||(s0(wl^HI)-s0(wl))!=ds0t)R 0;if((dH18+(S1(er)-S1(el))+(CH(er,ER16,ER15)-CH(el,EL16,EL15)))!=dt1_req)R 0;if((MJ(al,AR16,AR15)-MJ(al,AL16,AL15))!=dt2_req)R 0;R 1;}Z int disc_s17_top16_bounded(D*m,u64*sp){C;q4 v[44];F(i,22){C;v[2*i]=(q4)(m->adv[i]>>32);v[2*i+1]=(q4)m->adv[i];}q4 AL15=v[16],AR15=v[17],AL16=v[18],AR16=v[19],A17=v[20],EL15=v[21],ER15=v[22],EL16=v[23],ER16=v[24],EL17=v[25],ER17=v[26],WL17=v[15];q4 m0=S0(A17)+MJ(A17,AL16,AL15),AL14=m0-(v[28]-v[27]),EL14=v[27]-AL14-S1(EL17)-CH(EL17,EL16,EL15)-H939_K18C;q4 AR14=AL14+HD,ER14=EL14+H4;p5_t*P=&m->u.p5;P->hn[0]=P->hn[1]=0;if(!ht_clr(P,0,sp)||!ht_clr(P,1,sp))R 0;P->ns9=scb_iter(H9,P->s9,200,sp);CK(sp);P->ns0=scb_iter(H939_DA16,P->s0,112,sp);CK(sp);
/* Discover all 144 shifts of S17* via exact carry-branch DFS (< 0.1 ms) */
q4 stk_e[64];int stk_b[64],stk_c[64],top=0;P->nsd=0;stk_e[top]=0;stk_b[top]=0;stk_c[top]=0;top++;W(top>0){C;top--;q4 e=stk_e[top];int b=stk_b[top],c=stk_c[top];if(b==32){q4 d=e-EL17;if(s17_check_shift(AL14,AR14,EL14,ER14,AL15,AR15,EL15,ER15,AL16,AR16,EL16,ER16,A17,EL17,ER17,WL17,d)&&P->nsd<144){P->sd_d[P->nsd]=d;P->sd_n[P->nsd]=u128_z();P->nsd++;}G;}F(eb,2){q4 db=B(H939_DE17,(q4)b),xb=B(H939_XE17,(q4)b);if(((q4)c^db)!=xb)G;int nc=(int)((eb+db+(q4)c)>>1);stk_e[top]=e|(eb<<(q4)b);stk_b[top]=b+1;stk_c[top]=nc;top++;}}if(P->nsd!=144u)R 0;
/* Collect unique live c9 across all 144 shifts */
P->nl9=0;F(si,P->nsd){C;q4 d=P->sd_d[si];q4 k18=s17_k18(AL14,EL14,AL15,AL16,EL15,EL16,A17,EL17,d);int lv=0;F(s,8){C;int mr=m1a_dfa_s(P,EL17+d,ER17+d,EL16,ER16,A17+d,AL16,AR16,k18,s,sp);CK(sp);if(mr<0)R 0;if(!mr)G;lv=1;F(i9,P->ns9){C;if(p20_c(P,EL17+d,ER17+d,P->s9[i9],sp)){CK(sp);q4 dup=0;F(k,P->nl9){C;if(P->l9[k]==i9)dup=1;}if(!dup&&P->nl9<8)P->l9[P->nl9++]=(b1)i9;}else CK(sp);}}if(!lv)R 0;}
/* Precompute all live (c9,c0,r22) triples with r22 > 0 */
P->nnz=0;F(k,P->nl9){C;b1 i9=P->l9[k];sc_t c9=P->s9[i9];F(i0,P->ns0){C;sc_t c0=P->s0[i0];q8 rv=r22_c(c9.xe,c0.xe,c0.pv&c0.xe,sp);CK(sp);if(rv&&P->nnz<80){P->nz[P->nnz].i9=i9;P->nz[P->nnz].i0=(b1)i0;P->nz[P->nnz].r=rv;P->nnz++;}}}
/* Exact 110-bit integer n25(d) across all 144 S17* shifts */
F(si,P->nsd){C;q4 d=P->sd_d[si];q4 k18=s17_k18(AL14,EL14,AL15,AL16,EL15,EL16,A17,EL17,d);u128 acc=u128_z();int lv=0;F(s,8){C;int mr=m1a_dfa_s(P,EL17+d,ER17+d,EL16,ER16,A17+d,AL16,AR16,k18,s,sp);CK(sp);if(mr<0)R 0;if(!mr)G;lv=1;F(zi,P->nnz){C;q8 wt=p20_21_c(P,EL17+d,ER17+d,P->s9[P->nz[zi].i9],P->s0[P->nz[zi].i0],sp);CK(sp);if(wt)acc=u128_add(acc,u128_mul64(wt,P->nz[zi].r));}}if(!lv)R 0;P->sd_n[si]=acc;}
/* Partition into 72 disjoint (dA, dB = dA - 0x00200000) pairs, rank by (min(nA,nB) DESC, nA+nB DESC, dA ASC) */
b1 used[144],pa_a[72],pa_b[72];F(i,P->nsd){C;used[i]=0;}q4 npa=0;F(i,P->nsd){C;if(used[i])G;q4 pb=P->sd_d[i]-H939_PAIR_STEP;q4 j_f=P->nsd;F(j,P->nsd){C;if(!used[j]&&P->sd_d[j]==pb){j_f=j;break;}}if(j_f<P->nsd){used[i]=used[j_f]=1;pa_a[npa]=(b1)i;pa_b[npa]=(b1)j_f;npa++;}}if(npa!=72u)R 0;
/* Group 72 pairs into 18 disjoint 3D-hypercube octets {b, b+0x80, b+0x08000400, b+0x08000480} x {0,-0x200000} */
b1 p_u[72],oc[18][4];F(i,72){C;p_u[i]=0;}q4 noc=0;F(i,72){C;if(p_u[i])G;q4 b0=P->sd_d[pa_a[i]],f1=72,f2=72,f3=72;F(j,72){C;if(p_u[j]||j==i)G;q4 dj=P->sd_d[pa_a[j]];if(dj==b0+0x80u)f1=j;else if(dj==b0+0x08000400u)f2=j;else if(dj==b0+0x08000480u)f3=j;}if(f1<72&&f2<72&&f3<72&&noc<18){p_u[i]=p_u[f1]=p_u[f2]=p_u[f3]=1;oc[noc][0]=(b1)i;oc[noc][1]=(b1)f1;oc[noc][2]=(b1)f2;oc[noc][3]=(b1)f3;noc++;}}if(noc!=18u)R 0;u128 omn[18],osm[18];q4 ob[18];F(k,18){C;q4 p0=oc[k][0];ob[k]=P->sd_d[pa_a[p0]];u128 mn=u128_min(P->sd_n[pa_a[p0]],P->sd_n[pa_b[p0]]),sm=u128_z();F(q,4){C;q4 px=oc[k][q];u128 na=P->sd_n[pa_a[px]],nb=P->sd_n[pa_b[px]];mn=u128_min(mn,u128_min(na,nb));sm=u128_add(sm,u128_add(na,nb));}omn[k]=mn;osm[k]=sm;}F(i,H939_NP){C;q4 best=i;for(q4 j=i+1;j<18;j++){C;int cm_=u128_cmp(omn[j],omn[best]),cs_=u128_cmp(osm[j],osm[best]);if(cm_>0||(cm_==0&&(cs_>0||(cs_==0&&ob[j]<ob[best]))))best=j;}if(best!=i){u128 tm=omn[i],ts=osm[i];q4 tb=ob[i];omn[i]=omn[best];omn[best]=tm;osm[i]=osm[best];osm[best]=ts;ob[i]=ob[best];ob[best]=tb;}}F(i,H939_NP){C;H941_ADV_O_MEM[i]=ob[i];}R 1;}Z int vrf(D*m,q8*sp){if(sp)CV(sp);q4 v[44];F(i,22){if(sp)CV(sp);v[2*i]=(q4)(VA[i]>>32);v[2*i+1]=(q4)VA[i];}q4 wp=v[10]+v[31],w16p=v[14]+v[29],w17p=v[15]+HI,ex=v[6]^HI;if((q4)(s0(wp)-s0(v[10])+v[30])||(q4)(s1(w16p)-s1(v[14])+v[30])||(q4)(s1(w17p)-s1(v[15])+v[31]))R 1;if((q4)(S1(ex)-S1(v[6]))!=0x01efffc0u)R 2;if((v[33]&~v[32])||v[32]!=HE||v[34]!=HA||v[35]!=H9)R 3;if((q4)(v[17]-v[16])!=v[1]||(q4)(v[22]-v[21])!=v[0])R 4;if((v[25]^v[26])!=H939_XE17||(v[18]^v[19])!=HA||(v[23]^v[24])!=0x2200u||((v[20]^v[18])&HA))R 5;q4 dt1=H4+S1(v[26])-S1(v[25])+CH(v[26],v[24],v[22])-CH(v[25],v[23],v[21]),dmj=MJ(v[20],v[19],v[17])-MJ(v[20],v[18],v[16]);if((q4)(HD+dt1))R 6;if((q4)(dt1+dmj)!=HI)R 7;if(sp)CV(sp);q4 m0=S0(v[20])+MJ(v[20],v[18],v[16]),al4=m0-(v[28]-v[27]),el4=v[27]-al4-S1(v[25])-CH(v[25],v[23],v[21])-H939_K18C;q4 t1l=el4+S1(v[25])+CH(v[25],v[23],v[21])+H939_K18C,t1r=el4+H4+S1(v[26])+CH(v[26],v[24],v[22])+H939_K18C;if((q4)(al4+t1l)!=v[27]||(q4)(t1l+m0)!=v[28])R 8;if((q4)(al4+HD+t1r)!=v[27]||(q4)(t1r+S0(v[20])+MJ(v[20],v[19],v[17])-v[28])!=HI)R 9;if((q4)(v[1]+v[0]+CH(v[33],v[26],v[24])-CH(v[33],v[25],v[23]))!=v[35])R 10;if((v[36]&0x8000003fu)!=3u||v[37]!=0x3ffe3c0fu||v[38]!=0x70c05u||v[39]!=0x28fu||v[40]!=0x71005u||v[41]!=0x26fu||v[42]!=0x70bc5u||v[43]!=HA||VA[22]||VA[23])R 11;q4 A[18],E_[18];A[15]=v[16];A[16]=v[18];A[17]=v[20];E_[15]=v[21];E_[16]=v[23];E_[17]=v[25];A[14]=al4;E_[14]=el4;for(int r=17;r>=12;r--){if(sp)CV(sp);q4 t1=A[r]-S0(A[r-1])-MJ(A[r-1],A[r-2],A[r-3]);A[r-4]=E_[r]-t1;E_[r-4]=t1-S1(E_[r-1])-CH(E_[r-1],E_[r-2],E_[r-3])-K39[r]-v[r-2];}if(E_[11]!=v[9]||E_[10]!=v[8]||E_[9]!=v[7]||E_[8]!=v[6])R 12;for(int r=11;r>=8;r--){if(sp)CV(sp);A[r-4]=E_[r]-(A[r]-S0(A[r-1])-MJ(A[r-1],A[r-2],A[r-3]));}if(A[7]!=v[5]||A[6]!=v[4]||A[5]!=v[3]||A[4]!=v[2])R 13;
/* Verify all 18 octets x 4 pairs x 2 = 144 distinct S17* targets */
F(p,H939_NP){if(sp)CV(sp);q4 b0=H941_ADV_O_MEM[p];F(k,4){if(sp)CV(sp);q4 dA=b0+((k&1u)?0x80u:0u)+((k&2u)?0x08000400u:0u),dB=dA-H939_PAIR_STEP;if(!s17_check_shift(al4,al4+HD,el4,el4+H4,v[16],v[17],v[21],v[22],v[18],v[19],v[23],v[24],v[20],v[25],v[26],v[15],dA))R 17;if(!s17_check_shift(al4,al4+HD,el4,el4+H4,v[16],v[17],v[21],v[22],v[18],v[19],v[23],v[24],v[20],v[25],v[26],v[15],dB))R 18;}}F(i,H939_NP){if(sp)CV(sp);for(q4 j=i+1;j<H939_NP;j++){if(sp)CV(sp);q4 u=H941_ADV_O_MEM[j]-H941_ADV_O_MEM[i]+0x08200480u;if(!(u&~0x18600d80u)&&((u>>7)&3u)<3u&&((u>>10)&3u)<3u&&((u>>21)&3u)<3u&&((u>>10)&3u)==((u>>27)&3u))R 19;}}if(!sp||!m)R 0;cs_t*S=&m->u.cs;q4 tw=0,d9=m->xE[9]?m->dE[9]:0xf0efdfc0u,x9=m->xE[9]?m->xE[9]:0x7f106040u,d_=m->xE[9]?(m->dE[10]-HI-m->dS1[9]):0x3fb02000u;q4 rv_=rv2(v[7],v[6],d9,x9,d_,sp);if(*sp>=CD)R 20;q4 ni=e7f(S,v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9],v[30],v[39],v[41],x9,rv_,&tw,sp);if(!ni||*sp>=CD)R 14;q8 tf=fsc(S,v[2],v[6],ni,v[36],sp);if(!tf||*sp>=CD)R 15;int sn=0;F(fi,1024){CV(sp);q4 f0=(0x76fa0003u+((fi>>6)<<12)+((fi&63u)<<6))&0x7fffffffu;if(f0==v[36]){sn=1;G;}q8 sc=fsc(S,v[2],v[6],ni,f0,sp);if(*sp>=CD)R 20;if(sc>tf||(sc==tf&&f0<v[36]))R 16;}R sn?0:16;}int h939_verify_hit7_advice(void){R vrf(0,0);}int h939_test_disc_cap_abort(void){q8 s=CD-2ULL,s2=CD-5ULL;if(!d_chg(&s,2)||s!=CD)R 1;if(d_chg(&s,1)||s!=CD)R 2;if(d_chg(&s2,10)||s2!=CD)R 3;R 0;}int p0_discover_advice_h939(void){D mem;D*m=&mem;F(i,4)m->s3_ong[i]=0;F(i,2)m->s3_rng[i]=0;q8 sp=1;q4 *dA=m->dA,*xA=m->xA,*dE=m->dE,*xE=m->xE,*dS0=m->dS0,*dS1=m->dS1;if(!disc_s3b_6c_h930_bounded(m,&sp)||!m->s3_ong[0]||!m->s3_rng[0])R 0;F(i,18)m->dW[i]=0;m->dW[8]=m->dW[10]=m->dW[17]=HI;m->dW[9]=m->dW[16]=0xeeffe000u;m->dW[11]=0xebfbc9a8u;m->dW[12]=0xffdfd000u;m->f9=HA;if(!disc_w11_hint_h930_bounded(m->dW[11],&m->wb,&m->wm,&m->wsb,&sp)||!m->wm)R 0;F(i,19)dA[i]=xA[i]=dE[i]=xE[i]=dS0[i]=dS1[i]=m->dCh[i]=m->dMj[i]=0;dA[8]=xA[8]=dE[8]=xE[8]=HI;dA[10]=0xfffffe01u;xA[10]=0x201u;dA[12]=0xfd400000u;dA[18]=HI;dE[14]=H4;dA[14]=HD;dE[15]=0xe0040000u;dA[15]=0x2013fe40u;dE[16]=0xffffe200u;dA[16]=0xf9fe0000u;dE[17]=H939_DE17;Z const b1 ko[8]={2,0,1,3,4,5,6,7};Z const b2 P[22]={0x13b0,0x12a1,0x4000,0x1512,0x9400,0x4001,0x17e3,0x1834,0x4002,0x1955,0x1c26,0x1d27,0x1e58,0x1f29,0x203a,0x212b,0x235c,0x4003,0x4004,0x1bed,0x4005,0x1a9e};F(k1,8){CHG(&sp,1);q4 s18=sm(S1(HI),k1);if(s18!=0x01efffc0u)G;dE[9]=m->dW[9]+s18;dS1[8]=s18;F(ki,8){CHG(&sp,1);q4 s08=sm(S0(HI),ko[ki]);dA[9]=dE[9]+s08;dS0[8]=s08;q4 s10i=0;int lv=0,dn=1;W(lv>=0){CHG(&sp,1);if(lv==22){for(q4 r=9;r<19;r++){q4 dt1=dE[r]-dA[r-4];m->dMj[r]=dA[r]-dt1-dS0[r-1];if(r>=11)m->dCh[r]=dt1-dE[r-4]-dS1[r-1]-(r<18?m->dW[r]:0);}if(disc_hit7_core_bounded(m,&sp)){F(q,24){CHG(&sp,1);VA[q]=m->adv[q];}if(!vrf(m,&sp)&&disc_s17_top16_bounded(m,&sp)&&!vrf(0,&sp))R 1;}lv--;dn=0;G;}b2 e=P[lv];q4 tp=e>>14,r=(e>>9)&31u,q=(e>>8)&1u,w=(e>>4)&15u,id=e&15u;int ok=0;if(!tp){ws_t*p=&m->u.cs.wc[id];if(dn){p->e.s=p->h=0;}q4 mw=(lv==3)?17:(lv==21)?25:w,lm=(lv==1)?0x3fu:0u,lv_=(lv==1)?((dA[10]-dS1[9]-m->dW[10])&0x3fu):0u;ok=nws(m,q?dE[r]:dA[r],mw,q,lm,lv_,p,q?&xE[r]:&xA[r],q?&dS1[r]:&dS0[r],&sp);}else if(tp==2){if(dn)s10i=0;ok=nsg(m,dA[10],xA[10],0,0,0,&s10i,&dS0[10],&sp);}else{mdp_t*c=&m->u.cs.mc[id];if(dn)c->s=0;q4 C0=0,mm=0,mc=0;if(id==0){C0=dA[10]-dS0[9]-dS1[9]-m->dW[10];mm=xA[9]|xA[8];mc=xE[9]|xE[8];}else if(id==1){C0=0u-dS0[10]-dS1[10]-m->dW[11];mm=xA[10]|xA[9]|xA[8];mc=xE[10]|xE[9]|xE[8];}else if(id==2){C0=dA[12]-dE[8]-dS1[11]-m->dW[12];mm=xA[10]|xA[9];mc=xE[11]|xE[10]|xE[9];}else if(id==3){C0=0u-dS0[16]-dS1[16]-m->dW[17]-dA[9]-dE[9]-dS1[12];mm=xA[16]|xA[15]|xA[14];mc=xE[16]|xE[15]|xE[14]|xE[12]|xE[11]|xE[10];}else if(id==4){C0=0u-dS0[16]-m->dm[3]-dS1[16]-m->dW[17]-dA[9]-dE[9]-dS1[12];mm=xE[16]|xE[15]|xE[14];mc=xE[12]|xE[11]|xE[10];}
else{C0=0;mm=xA[12]|xA[10];mc=~0u;}ok=nmd_p(C0,mm,mc,c,&m->dm[id],&sp);if(ok){if(id==0)dE[10]=dA[10]-dS0[9]-m->dm[0];else if(id==1)dE[11]=0u-dS0[10]-m->dm[1];else if(id==2)dE[12]=dA[8]+dA[12]-m->dm[2];else if(id==4)dE[13]=0u-dS0[16]-m->dm[3]-dS1[16]-m->dm[4]-m->dW[17];else if(id==5)dA[13]=dE[13]-dA[9]+dS0[12]+m->dm[5];}}if(ok){lv++;dn=1;}else{lv--;dn=0;}}}}R 0;}int run_full_h939_from_scratch(u8 m0[128],u8 m1[128]){if(!p0_discover_advice_h939())R 0;R find_sha256_r39_collision(m0,m1);}
```
## Appendix N. Narrow-Op Lowering (`int1`/`int8`/`int16`)
Every narrow op executes and masks to exact width `w`, matching `integer_caps_by_width`.
## Appendix P. Offline Memory Accesses to Width-64 Addressed Primitives
Every offline C99 memory access lowers to at most `4` width-64 `ab=15` addressed-memory primitives under worst-case unaligned subword RMW straddling plus `(4, 4, 4, 6, 4, 4)` subword-lowering primitives per primitive in `M_off`. By exact bottom-up AST extraction over Appendix C's `72`-function acyclic call graph (Table 8.3A, `0` recursion), every `CHG(sp, 1)` segment executes at most `256` raw memory accesses (`<= 1,024 < 2,048` 4x-straddled width-64 primitives) across at most `2^50 + 1,024` calls (`CAP_DISC_STEPS = 2^50`), plus `<= 10,228 << 2^15` startup width-64 primitives (`vrf(0,0)` `2,301 * 4 = 9,204` via exact 27-diff octet disjointness bijection + AppA init) and `256` unaligned output byte stores (`ab=59`: published unaligned C dereference cap `1,773,193,274,085,330,675,851` g/store, valid for arbitrary caller pointer alignment, plus `+256` in `M_off`), strictly bounded by `M_off = 2,048*(2^50+1,024)+2^15+256 = 2,305,843,009,215,824,128`.

## Appendix M. Compiled Memory Map & Symbol Listing (`gcc-13`, `nm -u` EMPTY)

Linked resident image (`ld -r AppA.o AppB.o AppC.o -o linked.o`, `nm -u` EMPTY, `SHF_ALLOC` `text+data+bss = 483,691 B`; non-ALLOC `.comment = 123 B` excluded from resident image, `size -A` total `483,814 B`):
```text
/tmp/r9o_pkg_bld/linked.o  :
section                size   addr
.text                100165      0
.rodata                 428      0
.eh_frame              5864      0
.data                   264      0
.bss                  23368      0
.comment                123      0
.text.unlikely       353538      0
.rodata.cst16            32      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
Total                483814
```
Compiler: `gcc-13 (Ubuntu 13.4.0-10ubuntu1.1) 13.4.0`, flags: `-Os -mavx2 -ffreestanding -fno-builtin -fno-jump-tables -std=c99`. No precompiled `.o` files are bundled in `sha256/`.

|Unit|Source B|SHA-256 (prefix)|`.text`|`.data`|`.bss`|Total B|`nm -u`|
|---|---:|---|---:|---:|---:|---:|---|
|AppA|`242417`|`333b0197b7529c3a9d1d777d188cae2bb3386c556f66783df7bc8271db9beb2e`|`415953`|`192`|`23368`|`439513`|`(empty)`|
|AppB|`3150`|`41019e547337642e`|`602`|`0`|`0`|`602`|`U V86_ADV_MEM64
                 U v86_find_sha256_r39_collision`|
|AppC|`43933`|`ca72dc173edfeda6`|`43568`|`72`|`0`|`43640`|`U V86_ADV_MEM64
                 U find_sha256_r39_collision`|
                 U find_sha256_r39_collision`|

Unified RAM: `AppA (439513) + AppB (602) + AppC (43640) + pad (31) + stack (33,560) + staging (288) = 517,634 B <= 524,288 B` (`spare = 6,654 B`, `memory_log2_bytes = 19`). Full `size -A` output is in Appendix M.

### Consistency Summary
- **Panel commitment (H8):** `seed_i = SHA256(SHA256(bytes(h)||'panel')||uint64_be(i))` derives from the frozen pre-outcome protocol bundle hash `h = a7bd8706...` recorded at `2026-12-25T07:49:31Z` before execution (never the final submission root hash), reinforced by the live organizer-seeded 64-CV mini-panel per trial and the independent committed-seed `E9` 2,048-SW panel (`fc44c237...`, `0` aborts).
- **Independent selection-bias cross-check:** An independent committed-seed `2,048`-SW `E9` panel (`P0.tar` `fc44c237afbb3d9f4e4494d762ddd6e24f78798aa10ab8c128bd8162380755a1`, canonical rows `ebf3ca59...`, `M = 15306153821316814412063`, `tau_eff_lcb_log2 = 55.532288800`, `0` aborts, `w600 = 5,733,574,744`) sits within `0.680 b` of the `E8` transcript under the tightened single-branch `d17=d23=0` window variant.
- **Randomness source/charge (`collision-gates-v3` / referenced `collision-gates-v2`):** Appendix A exposes explicit seed initialization `void v86_set_rng_seed(const u32 seed[8])` (resetting `S256_CTR = 0u`) and calls inline `sha256_ctr_rng_online` twice per SW (`R_c = CF_seed(seed || c_64 || 0x80000000 || 0^4 || 320) + seed (keyed-state SHA-256 compression initializing st[0..7]=seed and feed-forward +=seed, NOT standard IV)`, `nm -u` empty, charged `2 x 100,000 = 200,000 g/SW`) under an explicit PRG/pseudorandomness premise.
- **H5 advice split:** `176 B` core (`c6641e45...`) has its full analytic worst-case search bound charged inside B_pre (2^71.743 gates; matching `H941` (`84018dea`); `72 B` `O=18` stage (`26718546...`) is constructed in-experiment in `25,888 <= 2^20` steps. Full Appendix C 22-level search is bounded by `CAP_DISC_STEPS = 2^50` and is not claimed returned.

Compiled memory map record (`gcc-13`, the `size`/`size -A`/`nm -u` outputs of `AppA.o`, `AppB.o`, `AppC.o` and the unified total):

```json
{
  "compiler": "gcc-13 (Ubuntu 13.4.0-10ubuntu1.1) 13.4.0",
  "flags": "-Os -mavx2 -ffreestanding -fno-builtin -fno-jump-tables -std=c99",
  "sections": {
    "AppA": {
      "source_bytes": 242417,
      "source_lines": 726,
      "source_sha256": "333b0197b7529c3a9d1d777d188cae2bb3386c556f66783df7bc8271db9beb2e",
      "text": 415953,
      "data": 192,
      "bss": 23368,
      "loaded_total": 439513,
      "size_stdout": "text\t   data\t    bss\t    dec\t    hex\tfilename\n 415953\t    192\t  23368\t 439513\t  6c2c4\t/tmp/r9o_pkg_bld/AppA.o",
      "size_A_stdout": "/tmp/r9o_pkg_bld/AppA.o  :\nsection                size   addr\n.text                 60135      0\n.data                   192      0\n.bss                  23368      0\n.text.unlikely       357101      0\n.rodata                 256      0\n.rodata.cst16            32      0\n.comment                 41      0\n.note.GNU-stack           0      0\n.note.gnu.property       32      0\n.eh_frame              1960      0\nTotal                443117",
      "nm_u_stdout": ""
    },
    "AppB": {
      "source_bytes": 3150,
      "source_lines": 72,
      "source_sha256": "41019e547337642e669bac09be3e623cf272664fccd82d99658c7dacbce845e7",
      "text": 602,
      "data": 0,
      "bss": 0,
      "loaded_total": 602,
      "size_stdout": "text\t   data\t    bss\t    dec\t    hex\tfilename\n    602\t      0\t      0\t    602\t    25a\t/tmp/r9la_bld/AppB.o",
      "size_A_stdout": "/tmp/r9la_bld/AppB.o  :\nsection              size   addr\n.text                 474      0\n.data                   0      0\n.bss                    0      0\n.comment               41      0\n.note.GNU-stack         0      0\n.note.gnu.property     32      0\n.eh_frame              96      0\nTotal                 643",
      "nm_u_stdout": "U V86_ADV_MEM64\n                 U v86_find_sha256_r39_collision"
    },
    "AppC": {
      "source_bytes": 43933,
      "source_lines": 83,
      "source_sha256": "ca72dc173edfeda63758607622414241d9ddcb424d31ddf01dd23047b5653084",
      "text": 43568,
      "data": 72,
      "bss": 0,
      "loaded_total": 43640,
      "size_stdout": "text\t   data\t    bss\t    dec\t    hex\tfilename\n  43568\t     72\t      0\t  43640\t   aa78\t/tmp/r9la_bld/AppC.o",
      "size_A_stdout": "/tmp/r9la_bld/AppC.o  :\nsection               size   addr\n.text                39556      0\n.data                   72      0\n.bss                     0      0\n.rodata                172      0\n.comment                41      0\n.note.GNU-stack          0      0\n.note.gnu.property      32      0\n.eh_frame             3808      0\nTotal                43681",
      "nm_u_stdout": "U V86_ADV_MEM64\n                 U find_sha256_r39_collision"
    }
  },
  "linked_nm_u_stdout": "",
  "alignment_padding_bytes": 31,
  "stack_bound_bytes": 33560,
  "staging_and_guard_bytes": 288,
  "total_unified_ram_bytes": 517634,
  "limit_2pow19_bytes": 524288,
  "spare_bytes": 6654,
  "memory_log2_bytes": 19
}
```

## Appendix U: exact panel rows

The 2,048 exact per-window panel values U_i, one per row as `i U_i` (hex). `verify_e8.py` (`get_u()`) embeds for each i the lower bound L_i = u_min + 2^60 * floor((U_i - u_min) / 2^60) (a 12-bit index at shift 60 above u_min), so L_i <= U_i < L_i + 2^60 for every i; u_min = 23145818783666853158032; inv_alpha = 1600.

```
0 0x53c56579e81a8ba83b0
1 0x55ccf2ec8da24c31258
2 0x54becc9920ec5e347d0
3 0x519c002274267ba5a38
4 0x524d39034feaba82688
5 0x5570fe728be5f416070
6 0x51f251fe67489b28710
7 0x51e93c87d349373fc18
8 0x528d2d429d08d259660
9 0x554a8cc0e2e5dafa6f8
10 0x52958764281f87126f0
11 0x5349ceca1f42e50add8
12 0x539d5ffb4da8f508260
13 0x529bd69dabbb7622140
14 0x531eedf02df5d22f6d8
15 0x5285ddca380c7b68bf8
16 0x54e60d2041f9e05cf08
17 0x534fcab979858ede5a8
18 0x517e4516403f42a0f18
19 0x50573fa5f9c2ca4cec0
20 0x50a9511acd53a78c070
21 0x54ba888e96b5b8556c8
22 0x540c0003acbe3d999c8
23 0x532a22bb59bc3c93cf8
24 0x5456af602cc81c47160
25 0x51ea69e5d07b7263690
26 0x52f8d147acfb22a4918
27 0x522a92e2f577f6c7210
28 0x52e0a82fad8cd5bb9a0
29 0x51b3c70a9c557a40730
30 0x542074c12362dfc7b28
31 0x5269ad91290d1cdf570
32 0x515ec92d623eeca8798
33 0x50af6ec78e5eef50880
34 0x5363851b61d7ce3b618
35 0x53bb92c7e5c4f569288
36 0x53d179acc895e5bb050
37 0x5059bbc35d247473ed0
38 0x5534d9d080f3610bad8
39 0x529a80c30c9fdae4ae0
40 0x53888c450f624e3cf58
41 0x545c308acbf6875c820
42 0x531a8fd47a0d910f560
43 0x5415a2689ab3bf38e88
44 0x54139e7fc8535cde578
45 0x515a3b8f3c8efe8ffe0
46 0x5200b08c7c4b1ed79a0
47 0x526dca8d8e7879efef8
48 0x52ddb15454379110190
49 0x54c124f49e613fc7740
50 0x52e2057c9ea2ec0dec0
51 0x534254a350f6ed664c8
52 0x5259ad722dc87923308
53 0x53b85db7e2295ed8168
54 0x5663b8938188c6ebc50
55 0x54a7c500d5dff1dd818
56 0x5333d4679eddf663ca0
57 0x529984cc23c5ce18088
58 0x52f282ae84043110588
59 0x50470cbd9e1c0288df8
60 0x5466513950554848fa0
61 0x5352aafad6e84d5a508
62 0x530134879257e336158
63 0x543f79e2a689d447520
64 0x532121b26951015aeb0
65 0x540ea52b94a8c193ba0
66 0x54a8e7e2761d3164588
67 0x51d4639713b158daa20
68 0x525429c574a3e7d8b90
69 0x53c28f09495cc0206d0
70 0x53571953f6f7ebfaaa0
71 0x55d410728b991190008
72 0x5294880381b0c7f0c40
73 0x55c0669dd12d6609820
74 0x5228b3a1e1742f407e0
75 0x50fb297d64419fd00f0
76 0x521e3649b58bc6d4720
77 0x534fb9801c3ef858050
78 0x5360f8f63e3ba392788
79 0x5472411bb16a78dc468
80 0x517fecc6ffa6c8cba78
81 0x51ea7d5f141d283eaf8
82 0x540cda4ed5166106fb0
83 0x53102bb876c6d0d2f30
84 0x53c522945b49a623720
85 0x52a14e5214ed34d3cc8
86 0x50ac579b559318a44e8
87 0x5589bae10d779022a70
88 0x5150215b54d91838c10
89 0x51a419c53f5e0d7b440
90 0x526a110770b45bfd8c8
91 0x53a0733c0efc48c9140
92 0x52f03e8d293526490d0
93 0x56ce0b38310120946b0
94 0x519578d59feea4ca028
95 0x4f2022aa2bf9a57f370
96 0x539d1cc2927348d0c98
97 0x547a76a017c2aeb0028
98 0x53cf41419d7cbd23d28
99 0x55965fc776c63521420
100 0x5162d0161f2f3c93698
101 0x52f7b3fa63c60c153c0
102 0x52d44911eae475aa598
103 0x53c40603a1f562b39a0
104 0x525cd14703fbbdfbde8
105 0x528ca5c197811f624e0
106 0x540794ccacccc430e38
107 0x54d6c2236b743b6a240
108 0x51430dcba001416fb38
109 0x5290afad643b0d63638
110 0x5465e4158100ca17da8
111 0x530ae751e9ea61d4ba0
112 0x53e2326d393e80bf0a8
113 0x54a7ce0b69b0cff7038
114 0x53cb8e0b887a4616c70
115 0x4fdc618a053d9805e60
116 0x551e0ca6f08426bd950
117 0x54587999e82aa0bd138
118 0x50e4b91629e8b9ef730
119 0x54ee80d90c59498f230
120 0x50ad71e0e94a080f730
121 0x54449375b977b42f3f8
122 0x512c3ef8885558f5a88
123 0x50dc891d004cc2eb0e0
124 0x50791c9d6dd29f68fb0
125 0x5384e5bb8184d2cc9f8
126 0x554ccdc475717e830e8
127 0x5474f8e0cb643fa43e0
128 0x542d624d962eac14a18
129 0x52af1637c6ffd16a7e0
130 0x55a57dbd748a1d2fef8
131 0x533d2293563743e6ca0
132 0x551a1d83452800fb638
133 0x51fc8d052094a86abe8
134 0x5451f9f59d2cdf0acf8
135 0x52a46dd547a2be55c58
136 0x53bcd8af2b9ceea9790
137 0x53a983a8bde74bb56a8
138 0x56a24def7d943d8fcf8
139 0x542e16d665b5d693790
140 0x5154a3d9141f0b37cc0
141 0x527e10f92e1b976c920
142 0x57d636091fb03322a30
143 0x54ac11f93c10104c4a0
144 0x5247935c41808ad6978
145 0x513a93a4ea60a7a4bc0
146 0x542e05bd05592d6b7a0
147 0x52ec22e30651a269428
148 0x5262cd42f702fd07ba0
149 0x531ff637febe0613520
150 0x52b9a8c5780aff27a00
151 0x53d975d0b4194052068
152 0x52d24e41eb6afe871c8
153 0x52e63def1c4f210d8d8
154 0x54346290b8677da9440
155 0x514ab132a6e2d74ef70
156 0x51a54fc99b3a0869170
157 0x56065f452b0193f9968
158 0x52360756b7c8ffa4a80
159 0x554b3e49d3a439d93e8
160 0x54b48d31efa5b1ed1c0
161 0x57a5f9c4535c6441c78
162 0x5255f62266063821bd0
163 0x518112c74e389e4e3d8
164 0x54a1f0792a940a58870
165 0x54731c46781e5699d18
166 0x5330325a925bfdd83c0
167 0x53e4baa0d994604cc38
168 0x54569e46d4f22fb77d8
169 0x538554192bccbb36a80
170 0x51b889e71d3c2786610
171 0x5261c31ecca6e57eea0
172 0x559df5f7b80e1cc94e8
173 0x5315632100fa84b4d98
174 0x54236c525180b0fde38
175 0x52547dd15046e8db738
176 0x5300eb742324f5eaec8
177 0x542bdf6cc91aed0c788
178 0x5301f650ff404c392d0
179 0x52fec5c41e59e67c008
180 0x53922f00c148bdc9bb0
181 0x539fbde3d7e76f2b4d8
182 0x549a7e2a51e1eec86f0
183 0x513d5c4082a5e6e2fe8
184 0x534b73691dbcf6e56e0
185 0x541755d4e2311c6b258
186 0x53d60cc89fcf52fb480
187 0x5451fce89a05fd218f0
188 0x540d15e410c32ea4078
189 0x53a3e57ff483b51a1b8
190 0x54c9ac64b0ebcd785c8
191 0x51a3a2efead240e0970
192 0x50bf36eda41c3163388
193 0x5207e68d3e2d717ea48
194 0x5386590baf3ca10cda8
195 0x528a70dbfe6e6380a30
196 0x5247de7a4440c46d658
197 0x5327241017cf8e8f540
198 0x53d6bfdb860d3e03ac8
199 0x5535bf35a4a9247e350
200 0x52d01bdf71f01ee3440
201 0x550403e64dbe133e2f0
202 0x55779cc42762fcb0c40
203 0x54a1a2f61377a8e7d68
204 0x563471f697c70a62678
205 0x535061626bbec31dbc8
206 0x5225eab573980c73980
207 0x556c987fd7e242d8858
208 0x54a2c7207596d3d4af0
209 0x53830f5fede510dd348
210 0x5011ccf2067b55e00f0
211 0x5266868c556a43bea18
212 0x51e3e7e94e2280e4c20
213 0x530ddf8964c705a91b8
214 0x517d9c068cd18a62da8
215 0x513b7c05234352652b8
216 0x4ff72679f31b2c92898
217 0x514a217fd155af00928
218 0x5491b53a855f82da1d0
219 0x52d214ce2c8f2a80750
220 0x50ecf9685037a3adb78
221 0x5463d96e94f6bbedb28
222 0x56309e43aca0d32a8a0
223 0x52294998ffe3c8bae10
224 0x5616d71619b6bfecb20
225 0x52cbaa333653bf7bc20
226 0x522c6e57b18e04c5008
227 0x53c986ba5e57a085568
228 0x536a480c94260d8bff0
229 0x52c2054bd16f4ea2610
230 0x54abcbfdbd267e5ac38
231 0x5265210be48071722b0
232 0x50c7145ff930640e1d0
233 0x540f2449323cfd717f8
234 0x5455a35e01e759fac68
235 0x4e8e508d861927554f0
236 0x53aa773d589e37efe30
237 0x54d069634fb9b7cfbe0
238 0x5453c7f62efccabc818
239 0x54108c1685a02fb2e20
240 0x4feeeea58104f0466b0
241 0x563f16ca7d48fc71f40
242 0x5587c0ee9458116ac30
243 0x55ed96fd1d95c3c2840
244 0x53a5caf23d8828f1bb0
245 0x52bacf6345afdd6ac20
246 0x52597325ce94fe63cb8
247 0x50fe61345fa4b7d2120
248 0x533e31005af32a88b00
249 0x541e88c1090095aa790
250 0x520c5f6d2f30ba322d0
251 0x532af254cc38367fd90
252 0x51d7dca3de8356d17e8
253 0x530671ba41764185b80
254 0x55a79f9aa1bc77158d8
255 0x52110b328f8d08d3518
256 0x523e0e09a1c0c528120
257 0x5321cbbab6a853e7ad0
258 0x535fff66c0da88ead80
259 0x5226d0acab3806062f0
260 0x539103e7661cf5a0ad8
261 0x5414587ef45425ab688
262 0x55bb1ab0983c578dd50
263 0x5525cade89ee860dcc8
264 0x55189e54445d31246b8
265 0x517545a629aeeeffbc0
266 0x513eb758ccbc303cf88
267 0x52a84dc464eeca40b20
268 0x547daa50202ef9aad78
269 0x5631d1458d069adebe0
270 0x564188e8f908ab3c388
271 0x55d5679060a9d0459e0
272 0x529be234dc869983ad0
273 0x53284c5e1798483bdd0
274 0x543a93a2031110426f8
275 0x54807d40d74d4546290
276 0x55e8ab0d0e82fe77e48
277 0x53a3942ba41f037a470
278 0x54c895b18749896a628
279 0x55155ef472b05e6f2f0
280 0x51db8eedfc3d45d1738
281 0x53a715c711011785258
282 0x5081c8e809fe28d5ed0
283 0x524ac5782fcd899ea18
284 0x53e98e3441234c47758
285 0x5517bea377424e30ba8
286 0x52368d65ac5c2e9fc58
287 0x52a92c80f9ec7c70cd0
288 0x551889fdc6954571090
289 0x52690aff1c64cf66190
290 0x52e2dba797ad016a588
291 0x52f0b50f86078dcf168
292 0x5369260127ededeaab8
293 0x52858e3dfe01b7d4168
294 0x55a7e28dd767b3ce248
295 0x54cdf1f1dafb50f35a8
296 0x546964d5af8a1647c18
297 0x579e765544e7b218a68
298 0x5563f581e031e34ce58
299 0x53c20d6e5b850617978
300 0x53dfa72044ce0e11b18
301 0x54b6b7389dc2a6a1f60
302 0x5361affabe5c30424a0
303 0x552eec0a8f108ba5a00
304 0x51fd322bc0262c41130
305 0x50f3f13aeb8de5333c8
306 0x52a78b717f43d891260
307 0x55bd86c169481152450
308 0x5432c87b953be5682b0
309 0x514f3a001129c86e7a8
310 0x5222e4fd3a3d4e15d98
311 0x55c00665ba48624c880
312 0x5239720133c53c93550
313 0x5631b3e7f4833e0afa0
314 0x53423b1a19bdf780500
315 0x4ff68f29e348120b238
316 0x52a61de43d5ddd4bae0
317 0x528524ba12f69c2f628
318 0x52a584dfd31bd073008
319 0x5517752828622862198
320 0x52afc48210a7ec41d10
321 0x53653359e3cea805aa0
322 0x5388535e2fb53a78d70
323 0x532ddd99b5b0d65db68
324 0x54e48e9c45194ea4ea8
325 0x576c5aa4d0d90367648
326 0x5307298bf8a949dabf0
327 0x532512854ceb2d04a48
328 0x5526b80f5c46fb13a00
329 0x55d95593edebf04d348
330 0x52aad516242e416c1c8
331 0x5359b37cce5db922ab0
332 0x535564e478172d2f958
333 0x500a7ce9fcec79fd4b0
334 0x55dac26f4f35068e730
335 0x51ee1dcc38eb6bfd110
336 0x5308b041a3691545828
337 0x54a7a55b189a97dbe88
338 0x5573742af4159a06420
339 0x536def7c64b928f78b8
340 0x538cc29575cb1683c50
341 0x5131e2ba06f6e38b060
342 0x525091a32e5dd9212b8
343 0x52e3fc6428492309b78
344 0x540913daf1ae78da9b0
345 0x53d48ad2a4156e1c790
346 0x50564d74a7b254db3a8
347 0x569026b9b36fe961870
348 0x52bfcb8a53b98bfe450
349 0x4f9bc6b7b62aa614300
350 0x537523ab5a3e160beb8
351 0x5205cb64cc67116a6e0
352 0x539687f3a58a68bca98
353 0x53e3da5d6f4c5bb62f8
354 0x531a909a037ebb6eea0
355 0x53ae90620e0e6196760
356 0x55a16c4b05da5a5de80
357 0x54e0318af9a16b693f0
358 0x55a86ac43583d78de20
359 0x510047be9dc1d96c708
360 0x5351b055c1c97b6fc88
361 0x5575a411f4db2dc3908
362 0x53a1c8008e47a696260
363 0x52f6de9d19741461e48
364 0x55e974bfe54c5629ff8
365 0x54e398bee66c2736a68
366 0x54b24b257608cbca0e0
367 0x5440b71826fd3227d28
368 0x542a806b22a968a82a0
369 0x5494ee6ad4f1cb0e060
370 0x51ba5895f8c23f769d0
371 0x556ae5f82f35f5ff628
372 0x552183486c9d9de1a98
373 0x54e572025af03c283e0
374 0x5206162a228a7770fc0
375 0x53dd92eabc24807d120
376 0x53bccc2023fd4f1c3a0
377 0x53349756403f4116680
378 0x51ba8c17f12114e9f10
379 0x53f4bed8d8189ebc930
380 0x5624b2068cb3243b410
381 0x4f5c9bf508018765758
382 0x54941afc222edb9b130
383 0x596374d13757315bd90
384 0x54507f140a188738208
385 0x545b238eef2fd52aea8
386 0x55750ce41f2ce50f230
387 0x541cd448849761727a0
388 0x54c3eac14a66082f290
389 0x509544a1b1cf1e21718
390 0x53b56d93847238a5bf0
391 0x527fde1e2415f3f4ec0
392 0x54c3ee29e2315ff4c00
393 0x51f375aa35f87633b00
394 0x551f1be3201ccb026d0
395 0x54ffb789e7e15015ed8
396 0x5334897f2c956981420
397 0x5268086ca0b10b943d8
398 0x522987b323986271bb0
399 0x5588fb770d3948bbb98
400 0x528a1068c9329fe7268
401 0x55518ba29b1126fad70
402 0x54479feba25bdb68aa8
403 0x545fc3bbd1fca438030
404 0x53b4fc10db3f12db0c0
405 0x53759e3adc606b750b8
406 0x5402b9afbb49c728c28
407 0x5363304c5182c4f6c18
408 0x530db445e16ad7d1ab0
409 0x562f7588d6b57ed61a0
410 0x54cb0289fa2d9d98448
411 0x5339c6c496efd7e48c8
412 0x50e38def8304f83c628
413 0x52d9581404a0406e100
414 0x52e8c30b674d9101158
415 0x56600ec57eb3f2f17c0
416 0x51de23b2f9327f2f188
417 0x53b5df6410655c6b060
418 0x52f6d802e8a65e53dc8
419 0x52f5287385f5410e168
420 0x53f4c342dcc1ea901e8
421 0x53058fcd55cb05256a8
422 0x55a45fb877de82b6e00
423 0x53f3d92e220c1d01a70
424 0x55c7dc0bd95f7fd19c0
425 0x540150bc8b0a4e004a0
426 0x54b6749b80b3f61b868
427 0x53c55fc6aa8422a76b0
428 0x547befda72fac3e38d0
429 0x4ff784d6b0e17cfc8b8
430 0x55118f6a86918dadcc0
431 0x56446555dc4e70ab3b0
432 0x5324320d19169276c48
433 0x512a7ba923e18e70e48
434 0x551e53880718f0c1f38
435 0x51a732c0a3dcfc34400
436 0x52ca553d381565daf48
437 0x53bc15027417e102cd0
438 0x53fa1427753f8355248
439 0x5319b9cf276469b11b0
440 0x5109a108b8264efb768
441 0x54ab74d92b8321728c0
442 0x537f40fdec2a80b1b40
443 0x52d1ea718ad390ad788
444 0x537ab26833e1e617af8
445 0x51bf756af294815eab8
446 0x527cfb867d13fa256f8
447 0x55bd93650655f770e60
448 0x540d432efdf8f10b8f0
449 0x53512cdd0e301b66a18
450 0x54afc6e9db1241b46c0
451 0x5468220396a11312fe0
452 0x51dfe75ebeb8ad0d5d8
453 0x54a5e1e65271c7d6590
454 0x51ff59441aa934b4120
455 0x550733ff644baed04e8
456 0x535b029e4c2cb8c68b0
457 0x5448812be920670ca40
458 0x56199857ba3f8751060
459 0x52f72938d23fa41a698
460 0x5513fe778f4c37eb838
461 0x552d2971ea03f3adf78
462 0x4ee5197c46f05378aa0
463 0x536853951f01d05c7f8
464 0x551afdc2b4746e92098
465 0x524bdae2abd6c9fc7e8
466 0x511e41a948b6723b9c8
467 0x52d76d2a4d45e0625a8
468 0x54df9ed588817acbcd0
469 0x53b83e923ac958a0300
470 0x51b7dc63ee148e02fb0
471 0x538b63485314a321198
472 0x5302b6484cf5c6314b8
473 0x5308f9acbc3741f2cb8
474 0x5402844a2bf35a4c260
475 0x526927ea2ded909a6d8
476 0x50f0415adb14d277f98
477 0x51f5084ef7c4a061c98
478 0x516f2afc7c1d5af5448
479 0x51e62d46d04f7f82360
480 0x53d527821ddda4e5b18
481 0x526a5f0dbc01c4fb1a8
482 0x518e4d6e627b22ee9d0
483 0x5289a081b2874bb2c18
484 0x54f6d51b9721e2079c8
485 0x524df0094efd3a89470
486 0x53beda717d5a78bb7f8
487 0x5344a435a40c3c40fd0
488 0x555a250dfd0ba3dc170
489 0x52de3d8572c258ff4f0
490 0x55fb5e4b8b0062e7298
491 0x528637be57dc9b10ec0
492 0x509eaa9016e143d0488
493 0x515794350d49b0bd990
494 0x5206fbd04a3a4cc5f38
495 0x553d84d5e7477c0d6c0
496 0x535e7291d8a90e4fbf8
497 0x50bc81195adaa543d70
498 0x524b68bb94a461767b0
499 0x54e74fa7a6612c64540
500 0x51ea08231821e002720
501 0x5235d353ceba349e9e0
502 0x53ff8e571753d201d98
503 0x53ff5c6c10c94731428
504 0x5300fdf98885cc63f98
505 0x510ab0e3e19c01c3338
506 0x56915a646332a850a38
507 0x53fa1b6a81eb4ae4648
508 0x54934c5898d702cdde0
509 0x55b290db913a3d132a8
510 0x53c1373c14e07a1c498
511 0x4e6bcc2fff0fab09c90
512 0x53e23b2e65c4a6720b8
513 0x53b4579ad533b02f740
514 0x552266e08822505ed10
515 0x535d55513a711315ad0
516 0x52fde505f3f07980ac0
517 0x54f6a4827658c40dfc0
518 0x52ee7476e1ceb785560
519 0x534a427eb5c9decb7f8
520 0x54b2e52995551de4de8
521 0x524973de2f1eb50f5d0
522 0x52c802691ff933dea80
523 0x51dbf82dd09ecbd0358
524 0x5230bab535221a30e58
525 0x540f25b8266bf701d80
526 0x5266939d7a96a208440
527 0x513c02799187b24e500
528 0x55bbe0d92076717bd88
529 0x51de4db2bba4c1e2208
530 0x521be58fbb4320fae38
531 0x555bdca1c22cfc95698
532 0x555449e7f400cf3de48
533 0x5250d9b1ab222b5b560
534 0x53422eb49ea623fb0e0
535 0x548287f9b4797359c78
536 0x521d6942ab27ff8abf0
537 0x50fdd5cd3c20d272408
538 0x526718136334dcc3330
539 0x50d7a60de179ee71ee0
540 0x5555c012511959dac10
541 0x515b576832bb706fac8
542 0x53b321dbd022c088e10
543 0x530969186e088ea1448
544 0x54c2b50bc76027ee758
545 0x51a1b94d7bc79fd1df8
546 0x56f717843b22f1769d0
547 0x548cba90b030d959078
548 0x521a472f4eb3832e408
549 0x55098f3a54ebc7c9490
550 0x5749f0fd621496795c8
551 0x5146056023900afb508
552 0x538035284099f1c7890
553 0x54d9a2a867d940a5000
554 0x53acb4fcf4025540f00
555 0x5460cded3bfd21dbd70
556 0x558018dfc2dab4143c8
557 0x52858eb201f3cecaff8
558 0x5378af6af32e0a66fa8
559 0x53f9ca0b2f4e149c418
560 0x529d465abe574186670
561 0x53f9ae34a4b87e15aa8
562 0x51f866cab90f101e8a0
563 0x52ea295f53b07809a68
564 0x529861ae8942329a6f8
565 0x5242890679b4a222b10
566 0x53319b5cd4ccaeec868
567 0x53e345e9bc37a74fe48
568 0x53c4dc444cd0246e160
569 0x51ee2d704b0a31f3f38
570 0x526610f8753f15f5960
571 0x53fa958d5c0c0cf11a8
572 0x4ffe38d4b1da910dfd0
573 0x544784364e07f385580
574 0x5284bb6dd6a4a696db8
575 0x5254e3f50dd87fd8250
576 0x53ac7efbc0e3da43530
577 0x5344847fda5ae53c758
578 0x525aac2e1c727319c10
579 0x51324c68b3aadf65da0
580 0x527247bdd0648cd3ba8
581 0x53285484c25edd4ee70
582 0x54cddd37be44645dc50
583 0x53c6dcd47907c8424d8
584 0x52916b6254ed0e09110
585 0x520379e841f78a20ba0
586 0x558691e6fef1a590988
587 0x56143db31cb74523a60
588 0x5372a4f2bb9643f0770
589 0x53bf032251b78ded1c0
590 0x52c83a4f6f8d1022f88
591 0x51d07cb126f4870d9a8
592 0x5316e5a2a4ce8156738
593 0x54923636eb96a6baa50
594 0x50e87ba3351d2b40250
595 0x5299c3e722b46511548
596 0x5823aff3eb2df7cbc08
597 0x5016aad03a09a74c120
598 0x54fe3d6e0f70ede6878
599 0x54073ec0e20cfd5b190
600 0x51e9b7a8e42b5316328
601 0x53f67c29f532c4cee68
602 0x5323a754b533ae1c1b8
603 0x52b3186f39412dee828
604 0x542613af0d9e04828b0
605 0x52a7b477eed87f44b90
606 0x55f00433ca60cb725a8
607 0x54cd73007812fda04f0
608 0x50b25ae3d52d02b2490
609 0x5178db61e38dea1fb10
610 0x5248682758d60ff5e80
611 0x5392c77e40c06845880
612 0x552124df486f89fa238
613 0x514f2d1e111b75c9580
614 0x54a8176ff9c95e1ddb0
615 0x54a794c5d54569392d0
616 0x548e8780c014c2bfa50
617 0x548cd3494677ae4c6c0
618 0x52be9f84ade692fdc08
619 0x54c4685d63db4b59300
620 0x51f7921fe78b1197bb8
621 0x5125aca8b6222f11810
622 0x56cbf893576a3d10bf8
623 0x533c55e7b0c877c7198
624 0x562ac741b165af25378
625 0x547313649da77c6d8d8
626 0x503f415455723939dd0
627 0x50db9556e4246d344c8
628 0x51cf00082783e03a350
629 0x555b780ac45a3186a80
630 0x51d5ae0fb5285324f88
631 0x54f32090d13f9cdf6a8
632 0x52d49ba8b9e2d73b1f0
633 0x526f33b778abeb77290
634 0x5340d311f94a75868b0
635 0x51f58abd4a272387860
636 0x573e4ae0fcc819572d0
637 0x5249853a957697eb8a8
638 0x5576241146e5958b518
639 0x53256dae173010bcbe8
640 0x5318a32de4f87c0b438
641 0x5497db25156f7811af0
642 0x533a25672fed58755b0
643 0x54c324720b7f9fe1cd0
644 0x534484ca56a32598fe8
645 0x4fe322bc03946ee6b38
646 0x54054aa32cae0e78248
647 0x5442741557794c4fd68
648 0x532d237cfdc571c8ca8
649 0x53fa00514a2480c7d78
650 0x53e9e057bd4f5e34ee0
651 0x5537ec84da36c3369e8
652 0x53ec10081f1ce9ba258
653 0x523c65f4872f8719550
654 0x5157dcdf9d7d2c54790
655 0x52683fe864dec75ae38
656 0x51c5b348103168a84e0
657 0x55bacd60915563f8590
658 0x540e1c488cc9676b9d0
659 0x524a74e10e601c72cb0
660 0x54c85ac194bdb468600
661 0x5091fef594ed7d7e748
662 0x54f2a2d2b37fa54a5f8
663 0x53c4c7ededec1313ca0
664 0x529b91abe3ffb309da0
665 0x5490e2e058e347760d0
666 0x4fb21f01f58cbfab440
667 0x5258fdc4951ba67fa50
668 0x542d167c5f095b235c0
669 0x5679efd31f44b3374d0
670 0x54ef13761af0209fcd0
671 0x54e6f5451e6e3c6b4f8
672 0x52936bff6915dc0f2c0
673 0x514b7db73446e9d6b30
674 0x53d9c07319232ae0040
675 0x5418308e9133afd39f8
676 0x5407837d816a21954a0
677 0x5390e2638e86ffe7b48
678 0x50753e3b307fd982ad8
679 0x505caf72718d0f778d0
680 0x54e11e823d4fe0df5b0
681 0x51da5b37a79d474e900
682 0x50d67fdf57e3dcbd5b0
683 0x53b1a8104aeee9d24c8
684 0x558b5f58dd762c00618
685 0x5403ae335f8cc0e72e8
686 0x52a549a38b35bacc1f8
687 0x532f1e61f06a7c311f8
688 0x52e216e6015a98a6e08
689 0x5481c048e6a517ec9f8
690 0x56fd88e8d0f553c47d0
691 0x53e7c2d53163cbcbb70
692 0x53e5755c1f97bcb5308
693 0x52768ebe9f3f233c510
694 0x53bbde8ad3c87e6f9a0
695 0x53ee1bd9973478b8680
696 0x54ab85bac1226abf698
697 0x5447cc122fb5bd0a670
698 0x5332909d820be692678
699 0x5113dda53fc3ee0c598
700 0x55a5b3e342b5c1361b0
701 0x51c74a5f7a5b7e83148
702 0x52e8d9d903a505673c0
703 0x549f0c78d36b5ba9148
704 0x53693223cf687448710
705 0x530cf356022aa4805d8
706 0x54fda0c322a97105808
707 0x54f6ce457911515b7a8
708 0x551d1ca7feeb7270a50
709 0x55b160cc2ac6efaad88
710 0x52ff5c45e2855a72280
711 0x525f43063fce080af60
712 0x53a288708b2c5477200
713 0x54ac1a5082b3aa7d908
714 0x52916906988ac9f9c58
715 0x54cca459d4ebced9c38
716 0x530beed5603c20156d0
717 0x521247d82108b959830
718 0x52d9ad86d85652db170
719 0x50b65b1280c617cf180
720 0x52ac932f3b91ed4d8a8
721 0x5317dd964ae65d4cf38
722 0x5236a82450385240e68
723 0x5556f189ab98b6bb918
724 0x54fae90922a00769b08
725 0x51cc1881ce848749f20
726 0x56c82e9f4b163407430
727 0x53e4701b4d612297ac0
728 0x5353f83d55e59330650
729 0x51c23a1997d214a2eb0
730 0x514faef913ad1626800
731 0x51e8ac42897532cb270
732 0x5243a8e39025af17080
733 0x53778bef4125960e830
734 0x53eb451f6261b077aa8
735 0x53b4efc095fe3373ca8
736 0x5357772fbb8f466ce40
737 0x525f2b24093a7dab480
738 0x53d23ac11109931d658
739 0x56876854257d1ea9388
740 0x53ce749301acffe8a80
741 0x520fb553a4c6758a940
742 0x5428f72570cddf448b0
743 0x5206da918b38ad245e8
744 0x52a5d73f56c29343fd0
745 0x502c6063daa3f221280
746 0x54aa6b235f90bf83170
747 0x5490e0cbe8eb4590a08
748 0x5454711ec1614af5260
749 0x50efec4a9f44125df60
750 0x5321603fa22d2fb8f08
751 0x523d32702613c22aaa8
752 0x51208182f032b020d18
753 0x52af4e1fdabd0a7c4b0
754 0x52f4d0ad9e1d0bac948
755 0x5395a4a126b329a2908
756 0x55743202162c200c5b0
757 0x558d3199cb86ae210d0
758 0x5236b84d285a05187b0
759 0x54d6caba8c5c100ef98
760 0x518fa2eddcbf64e3410
761 0x57714c9b18fb9c5aa70
762 0x5388362b12abb78a688
763 0x563225e6b2707e51538
764 0x52d27314d86f6b9fec8
765 0x5273b6543a598e47570
766 0x53c520a2e3cc3021f38
767 0x5198c8186cd688184e0
768 0x51293c9e3778ca07488
769 0x51e90ee286d1d92aeb8
770 0x525e20a16aae5efdaf0
771 0x559766082ba9486dca0
772 0x508e320a02ee5989d38
773 0x53d0223644f700bb470
774 0x52339d68d6157262d20
775 0x53ddff61c4b41a26628
776 0x52f8bd9a42129b717c0
777 0x51f33c08ad8179d52b0
778 0x545cddaba55dc634278
779 0x515f45913bfbc30e490
780 0x5506ed52c7e022f7fa0
781 0x534992098271a182358
782 0x55a36f62601c4c410d8
783 0x510714dc02b818543f8
784 0x53069ffbd3b2304ce38
785 0x55797bd78409db190c0
786 0x518a5a57a1b9b5ac598
787 0x543fa2d4d87817046b8
788 0x52c3fd27d504ba329d8
789 0x524db7a89d2ba42c4e8
790 0x52b678704251f97a7f0
791 0x52bc20dcf0ac8259540
792 0x50cf2a500616556de88
793 0x530bd09fc6648f373f8
794 0x5376a92bc2e781e90b8
795 0x51df83b15c6bc596d80
796 0x53bb7bfb44080cb4c58
797 0x52fa7a9738ab43a1ff8
798 0x52985cfd354246230f8
799 0x563c7b4fe5773e29c18
800 0x5436e6fbdbe624a5ab0
801 0x51592e78da0c61d76a0
802 0x4fb13adbbcf347e0ef8
803 0x550958e004ccf8d6f78
804 0x5393b94df4f87931bc0
805 0x53dd42e9f1b72d6be90
806 0x560b91b22604b5ab930
807 0x5438cb2c8b271260c10
808 0x5282a82c103d0f86990
809 0x54eaa3d2f6027e89180
810 0x52d2059a9fd95275b10
811 0x52d93155802c39563b8
812 0x51ab878162843b9fa68
813 0x53e5c7151e21870a998
814 0x51fb40747c2ceb98c18
815 0x522fbce2a2f86671be8
816 0x543c5b47b59b94d9e98
817 0x4f64412ded8997bda30
818 0x55039cf55a11e07a228
819 0x541f651536c913c5f48
820 0x53d3d600bea16bce1b8
821 0x53951f9675865ab3d00
822 0x52e76e77423db2c9f98
823 0x55033f41e948223e3d0
824 0x539a3df7b059d9344b0
825 0x5304579c400a6548d88
826 0x543710307ca5ea568d8
827 0x5411aee5e61c385dce8
828 0x54141061ec666221fc8
829 0x5504cfa442c4aeafde8
830 0x52b929fab43edf18c38
831 0x52ded210fc7229567a8
832 0x5389e73d4cb442bcc18
833 0x5115e94ba0b5b790630
834 0x527962d87a11679b580
835 0x54b043eb00744a26638
836 0x519cd8597d38f7ec858
837 0x543f25c43c370bcc570
838 0x54dbc0bda7797b402a8
839 0x54cba7631c5a469ba38
840 0x53582bb4643f6c62a48
841 0x55b82e488db7fd4d118
842 0x538de5630573f3505f8
843 0x4ea7351740c13966408
844 0x531120d7b358525a808
845 0x534bc2c6dc48f2a2b90
846 0x54f00e0a47ca28bac18
847 0x5214f38004638cd5b00
848 0x54648efa120ad932930
849 0x574de44e0d983184ac0
850 0x53bb93c4de16057b988
851 0x53a38899a0146fcceb0
852 0x54bb5786e79d5035fb0
853 0x527a96a97f715eb6b50
854 0x5314eb3f379d13f5c28
855 0x52f8bbe9714d58a6970
856 0x5269a942a10e53317d0
857 0x54a8cf91a5ade3b7a20
858 0x549be048a7cff97b018
859 0x55431c5e60822cd4cd8
860 0x54beb120d83b58643d8
861 0x548d0205cede6588d88
862 0x52bf2c445dd8a9fdb40
863 0x5345bf7e4b175a43c00
864 0x53a7f7553272e201b78
865 0x51dc6af8c7433c0dfe0
866 0x55180db5b665fd513f0
867 0x56736b819bfe78e0f58
868 0x538fbf7b9fc06615990
869 0x5472739bb383a4848d0
870 0x54f328ee0e63ad8bdb8
871 0x54b7cadc1a89e36ed78
872 0x55a83e07f7237d36900
873 0x50cc717585b24b41de0
874 0x54bf6707e7b58a02608
875 0x55153219d8cd8c51130
876 0x55c3838e6d1058b6b68
877 0x54d7199ebbbf919aed0
878 0x53cb0961d54bb6a0958
879 0x5233f6a764b3c21da70
880 0x51a39edfde59e5de4e8
881 0x53bf7db896400d28020
882 0x5297e1ea01742ba57c0
883 0x5496d616e46bd89d1f0
884 0x5687697153ad7d29248
885 0x5346c85325bbcaefb58
886 0x54ab7a8a5d1879672f0
887 0x539ef8d18bd09daf1f8
888 0x51ba9b819d03b24e320
889 0x53106b49f773f71df28
890 0x536d153470516fde988
891 0x539431ee4821ed7ec30
892 0x53e09967d0e4631f4d0
893 0x5369460c05080810630
894 0x510e83e901df7d70948
895 0x5084e40ecbfa084fab8
896 0x53318fc3a022cc17b90
897 0x529bb4ff1984d3759b0
898 0x5494d904c3826a02d58
899 0x52bfa1282f222fdc878
900 0x5616fcfe8cae914c360
901 0x53b9b9fda0ab1f85990
902 0x54833d3112a0881fa48
903 0x548f810a3d891d7c5a0
904 0x52d8e7db5ffd3a39f80
905 0x53a95d3c4d205e732d0
906 0x5267872ca77f4bc47c8
907 0x5397895ec0453c26448
908 0x53d856f065052d317f8
909 0x5511f541586509b5aa8
910 0x5136311ff97a9abda50
911 0x520ecf0eda7fe7229c0
912 0x54b36c067fa7b10af90
913 0x543bb825423d80edbd8
914 0x52ae616e622f625e588
915 0x5385da491e119ce8180
916 0x5391d58f841d293e528
917 0x56589d97cb9bf9d3330
918 0x5563c5dec0bb83b0fa8
919 0x5219e796802f581cd10
920 0x53fa79415701b7f2ed8
921 0x5203d73c1ea845ea588
922 0x54cc0fb3ffdaff220d0
923 0x506decd078e678d0dd8
924 0x546474c580af238e4f0
925 0x55ef00d0dc033c35320
926 0x536401cba79130539d0
927 0x51d9718bcd2f95bfe30
928 0x50798494bfaef069130
929 0x5214bd216e0ac5bc9c8
930 0x5262845a784cc66fee0
931 0x5308652590e997139d0
932 0x50092e95034f30e2448
933 0x53a2e8b08cc0b048088
934 0x5387a5ff90ba5035d20
935 0x54d904924f535dd8c48
936 0x5218c0543f12cac85f0
937 0x5280bd295f45dcbcf68
938 0x53c1a6be06fba57c8a0
939 0x540653bde375a10b5f8
940 0x552bdc7859ee76731f8
941 0x54f8c02f6f0595b5668
942 0x52b0a9dabf28f422ce0
943 0x527a42e7daa73fb6248
944 0x563c4838f96b3770bf0
945 0x52c81f0f03f288bd348
946 0x54ef470f5a21dac1f38
947 0x52e22054fc79d5b9468
948 0x51c67f15099df5bd500
949 0x5346d637198e355bf58
950 0x54337058bb9621a7b58
951 0x55c3119f59d3342bfe0
952 0x569d14a140f8dd91a70
953 0x535c5cfaf745ece2cf0
954 0x5215b1a1b04d2521ac0
955 0x5205c670aa6df6958c8
956 0x557f85ace7744674028
957 0x550a1af03f559be5fe8
958 0x503af2279b1c09b3028
959 0x5346189609d0f795e08
960 0x5457aa3be01d202cc88
961 0x53488647c775c017da0
962 0x537e0f1844d6c30a6f8
963 0x52cb84472d3e7432a98
964 0x539589c54bd347e39f0
965 0x51fe3c1e4ed85d28318
966 0x5390ea3e172f1f75358
967 0x530d5cba54bfbe8d360
968 0x533f9a6edb8798042c8
969 0x5345a9e20a1811c25e0
970 0x51de213e22fe65d2540
971 0x5458bb4214a1ad10b58
972 0x5450be666073eb32f38
973 0x53487b331463511b438
974 0x55ad5f09aba2a2458c0
975 0x5248d53039ecd989358
976 0x52221827823a2c45788
977 0x53ff579af37861f56c8
978 0x526787ff5b90d554920
979 0x53b803a461300750ec0
980 0x54a27382d173aa691a0
981 0x545a6b3107fef80aa28
982 0x542ea47013925ae0620
983 0x52d4b5eeb757ef4a250
984 0x54420914cb3bdd2ac60
985 0x538d3ef32f50160c488
986 0x53f979019336da061e0
987 0x5239d1cb6e5ababc2b8
988 0x535df4459ac6a95ff28
989 0x52a4ecafb8a47a61e00
990 0x52134a1deea19e7c200
991 0x537806fdcc12be3c2f0
992 0x55958e85a8ad0d3e970
993 0x5506ed1e1d56d0ef088
994 0x53284fcb5447f6607f0
995 0x546706a57357273bd80
996 0x4fd993792cc6d64f8a8
997 0x542efd4a8bd27fddf40
998 0x5551e30e00d8355b048
999 0x52101f065e4d21c7ad8
1000 0x51c331aaf32d5ce8270
1001 0x50d13390f90c3a9efa8
1002 0x53c26f1b302cfdca220
1003 0x54ab44d4276f189ae78
1004 0x54997bed33e557058f8
1005 0x535d62ff23bcf14f318
1006 0x519ba49184137142870
1007 0x523c7faf2ec3cd8f958
1008 0x52d26a204a275844ad8
1009 0x548e453b7d3d9a40630
1010 0x564aeb2afc31cdcdbd0
1011 0x52822566030540f5778
1012 0x52cdc46711686304558
1013 0x52707bb5bf1355f4c98
1014 0x53b68bc260600392e00
1015 0x54abfe5880cbebe2e48
1016 0x528cf940bfed69cf688
1017 0x52c21afe10c427ce900
1018 0x533f7563c27cc58a9d0
1019 0x5446a12638b7272d9b0
1020 0x53ccd4f55466b74b118
1021 0x51165263a7e209ab358
1022 0x52163fcc16ea3d6fa50
1023 0x5248e5f85c41b689850
1024 0x56fc82b23b4ecea4550
1025 0x53ba0bb3e9bdf17ea10
1026 0x5272935102e53024368
1027 0x56780fc667298595448
1028 0x53fca377476ecad26b8
1029 0x52b45655462edd401d0
1030 0x5359a18e017d0af1280
1031 0x5251f45760e89e1f220
1032 0x52b3f4fe183e0b623f8
1033 0x524a90abbc84b875138
1034 0x549abcecde099df7dc0
1035 0x542a9fb12b69060cda8
1036 0x540537259a2dd744c58
1037 0x52f70bfbdda7d4e72c8
1038 0x52e5acdc13a02d6bf18
1039 0x55bd78c90a7db30eac0
1040 0x527723630abf3befff0
1041 0x54b47abf7d3d2c185f0
1042 0x543b884be3c6a25f988
1043 0x51a2603fb35378e2c10
1044 0x54d4f5d307a4d419660
1045 0x539b361b5245e81bd60
1046 0x52070759e1937a4a150
1047 0x532dbd82ed911cf14d8
1048 0x53e917965684ac6f720
1049 0x53d6e5a15a7b591a0a8
1050 0x53932d6319d90d1c200
1051 0x536258be38860f10e68
1052 0x536bb832eaf9c78cf58
1053 0x532779074767579ae40
1054 0x4fe34b5ef8aa3fe8ac0
1055 0x5518b0a8a0f2eb7bfb8
1056 0x50d8cda7499ada7a6c8
1057 0x5816376de230dd55838
1058 0x563112796ce452f4330
1059 0x53f0016d257d7684b70
1060 0x553094ee91728a22a58
1061 0x535757753170cc5b4b0
1062 0x539d700b0ef9763b618
1063 0x53de80a09b0e0cd08c0
1064 0x53553524b282d937360
1065 0x524af70a96739837f60
1066 0x52ecc1236896f6f52d8
1067 0x52de31b1c7a3bb39d58
1068 0x51f2d3cb0f690456c68
1069 0x53a53bf9c01be00aff8
1070 0x543aabc04d0e0d43cd8
1071 0x52e8d8d614a516d9518
1072 0x562f76be7a915ebf870
1073 0x516c4392abbec730cb0
1074 0x54da5c889618ad53490
1075 0x5194c1cc91ddc40a1a0
1076 0x5404d0dbe45c55c8a08
1077 0x56980edb4d5ccaf21b8
1078 0x524d264bb04845abff0
1079 0x53bfb5bc069606d2cd0
1080 0x53ec754385c466afbd8
1081 0x56afcb60e3e6c641018
1082 0x52eecacd4cd668e7fa0
1083 0x515fe0ee271236b38f0
1084 0x524f151f658f3c896e8
1085 0x572dcd053640865f7a8
1086 0x542c00bf49c77221568
1087 0x55a277d5b79a7512640
1088 0x543583b35803b0c28d8
1089 0x5464c8a46ebd1228140
1090 0x5293aeb8d67a7839b48
1091 0x52b8a8e913a08f53a40
1092 0x5392b60edf32840afe0
1093 0x55b4bc89c6dc9405fd8
1094 0x51c9e25becf02571e10
1095 0x5269a63a18518a4c940
1096 0x5622140b78b9777bed8
1097 0x5587bf3c7ec3488b9a8
1098 0x55d9acb0ab2f7f601c8
1099 0x540fe256b83d08f2398
1100 0x512139ee4612d381958
1101 0x53f6b7c69d130255a68
1102 0x504ea729e1ba675ab38
1103 0x545536e8fbe19074438
1104 0x5306087e1553123f390
1105 0x51478d07701b2f2a208
1106 0x51e7104b45426d54590
1107 0x5188e45e49a51d4bf08
1108 0x53dd0acb98dcbb73068
1109 0x530027c6a6b522b5df8
1110 0x52913e26148f8816f48
1111 0x523c4bbaab440ccd8e8
1112 0x5548985ab08548fbb60
1113 0x563e25bd9a3d7715ee8
1114 0x52ed67c143e88a8a4e8
1115 0x53b8892263037a524c8
1116 0x53686c647c9e0dd3f08
1117 0x55095994ccca3521a20
1118 0x54dfcdcdd5b4b004468
1119 0x5391f79b050dcd349d0
1120 0x508e461dde901f94398
1121 0x51da106fb0ed80aa6c0
1122 0x53866202b4badd2da00
1123 0x547f0548dffa1934cb0
1124 0x54e862f48693ff9f8c8
1125 0x520f995d10670d5d4c8
1126 0x52adad4853674f3f0c0
1127 0x549067eff0a6cc30328
1128 0x517e32983a6449c8848
1129 0x5545ca668792aca5fd8
1130 0x55190661801bad990d8
1131 0x4fef17e3a903fb09d18
1132 0x5438773704e8f457698
1133 0x545270bc3c9b649b238
1134 0x5109e45ac8322535ce8
1135 0x56aa2ca04eb311757f0
1136 0x510c3c4ed074fd0a860
1137 0x534a3ac082fd8cdabb0
1138 0x531984c7d2c8b204680
1139 0x54626aceb66be609818
1140 0x533f1376317ff6d2c10
1141 0x52c9d05b5a29a01f058
1142 0x5397fcc6961d8a063b8
1143 0x511ccd52ea415f74378
1144 0x52c745ca5f288e86680
1145 0x53122dfb68f8c67a480
1146 0x5150794114ca3cae068
1147 0x541c23f3e5cc9fb54a0
1148 0x5123cc43f23fb6adf18
1149 0x5420cba4f0e7b3db948
1150 0x549bed34d3a0900e2e0
1151 0x521ed5fb924fd1f03f8
1152 0x551fa64502c6aa5e438
1153 0x5121a1ed2824e416370
1154 0x536d21593bff5a42808
1155 0x517954cd49259f492f0
1156 0x54cb8965219b582cfc0
1157 0x57d306d6b79bea8e3f8
1158 0x54882c62ad5faf3cf60
1159 0x516e1173bb7358bc890
1160 0x54cbe3358b7bf7324c0
1161 0x513b8bfacfdc9d4a098
1162 0x52d92285499f0a4d830
1163 0x535925ba8c85e635018
1164 0x5502af5010ff2ab0db0
1165 0x5340f8a17f6c6a9add0
1166 0x51fb1bc6bcbfa623118
1167 0x55671a1ad8b7355b5b8
1168 0x510c4d673fa64016890
1169 0x5278db0e49224f1fb70
1170 0x532b645ce09e51e09c0
1171 0x5345b490bafb8ae74b0
1172 0x54a1a549849665ae050
1173 0x5558b035463ab313c68
1174 0x53590c61e60bffb8dc0
1175 0x5356e7eb19d93c6dee8
1176 0x53d3d11e968ab9dfa60
1177 0x5471cdfa4fa680c2000
1178 0x536f462e376a76e37d8
1179 0x52cf4a32bf73e263088
1180 0x543c43b39a3e6481560
1181 0x53da497320d00844f88
1182 0x52335c3ccde4efb7cb8
1183 0x5111242cc8520b12048
1184 0x5465e6c1df802e36a20
1185 0x52dc9bfbeec78dd0748
1186 0x507eedab98fd071d868
1187 0x5046839a0be32bb28a0
1188 0x54dbbf2fe7dfb9bb650
1189 0x54ec1264bf0bd7b13c8
1190 0x51704118db198778760
1191 0x5405542bf0978efbed8
1192 0x52a6d2c8eeab8d1f740
1193 0x545b36d831ed578f6d8
1194 0x54bc3c9319f230b0458
1195 0x52bdca022f36b764d50
1196 0x541de366105f7a7f678
1197 0x50df89942299cd0eb50
1198 0x5691e710bc70720d0e8
1199 0x55e98c3870b8fd48898
1200 0x5427ba16b508c74a920
1201 0x53a8620e5c6d67d2860
1202 0x537db38f4424b94c2a8
1203 0x546be94a5db9faf40d8
1204 0x52dee5ff11570c359c0
1205 0x5133b933aa57b926678
1206 0x50356061fb6899f1f70
1207 0x5339318ed9ba984e9d8
1208 0x51c01ea7cb85e757f88
1209 0x51a8ff2eae3bbb20568
1210 0x5246be16e20d1fc3738
1211 0x5392a7f980b3ba09b88
1212 0x551d481676d4f5a5768
1213 0x5534f116f2fe5cda6d8
1214 0x54e1b4531cda369f348
1215 0x558a49fc3cef1f61f50
1216 0x51f356e951da5e9e060
1217 0x5572339d072812377c8
1218 0x540a0d5c9c32bf57bd8
1219 0x52124fcff17afe10548
1220 0x533260cbee2f8f44900
1221 0x5320257fdcf6080dd78
1222 0x51495c18832db057db8
1223 0x5396f22c7f015732f78
1224 0x518a4f6c941383581f8
1225 0x5301b30d7184a0e6d30
1226 0x53675a70e8adad25038
1227 0x50d45ddac870b815910
1228 0x54d64935ffe76faee68
1229 0x5331b5d854630a784e0
1230 0x54155e4363c6403c530
1231 0x5121b5f238196ecc278
1232 0x5544ac3e803724f5988
1233 0x53db0f0b40876747fa8
1234 0x5316c5d3f9fc4620100
1235 0x549dfc609a969389b98
1236 0x5389746e509d74385e0
1237 0x5344d459498129fba38
1238 0x570a1a1ea8f30f55208
1239 0x5338ecda11b9eceea80
1240 0x51db6bffbf44223ad70
1241 0x53f95f042a1368d0658
1242 0x55cbec79f5757a4b0b0
1243 0x54800602f2c19622e68
1244 0x530c4c35666564a9b28
1245 0x5253ab484c5a8ce7540
1246 0x540556518ea2d984e70
1247 0x530b788bd99c48c88e0
1248 0x583c169b2fad29cca10
1249 0x535109e7dbc6c41e458
1250 0x510c0191f9d0ddcc0e8
1251 0x525a3023fcf34f8d808
1252 0x4eb3229d99c2090c378
1253 0x51358f4b715891f2868
1254 0x56e82b7c4c4720dc948
1255 0x54dbd672b68ad1c7750
1256 0x5371d4e602dc7a0baf0
1257 0x539520be15db0b1fb20
1258 0x557ae679a3593aa4a68
1259 0x5362caea2d2e5c3c078
1260 0x552c8a210cfc79b8c80
1261 0x54537fb910d6b6f3a58
1262 0x5218590301af1b61860
1263 0x51bddf83faac8003320
1264 0x541f87d2bfd74c47f98
1265 0x53a8bee6f8819bee860
1266 0x54f9a462145807ac758
1267 0x53d9fc90a8c6ad18a68
1268 0x588ecc16d285cd6acb8
1269 0x514de8d7d62f3745328
1270 0x56fbdddf37a48267448
1271 0x53ab6784254133b9810
1272 0x56f6cf08f07f035a0d0
1273 0x53db5f8480beb5d8698
1274 0x54c6f438a41df7663e0
1275 0x513d0ce274d5ea4f5a8
1276 0x51eba0a4d98b1e0ba00
1277 0x530d9d26509912ec430
1278 0x53ccbd21a41bdf697e8
1279 0x539ee8b8babec14b698
1280 0x55ea8cbd12cfa400888
1281 0x53773d18e75bf149e68
1282 0x548c3dbaa9849b23f48
1283 0x5360f30ab3cc26983c8
1284 0x52723185c9406fd8a18
1285 0x5167d197a971aa57678
1286 0x51247627a630fc67c58
1287 0x521e14e2e025fa8fac8
1288 0x533fbf844a3298ab3d0
1289 0x550f97fbe3ac3784f40
1290 0x53abf5273b015a90438
1291 0x5538fc829e235b0af10
1292 0x52cfbc07e1f69041e78
1293 0x542a280932480ec87a0
1294 0x52c817c0e201671d090
1295 0x52971323deaad24b6f0
1296 0x527484746801544ce60
1297 0x54148e9863ad85f7b98
1298 0x52456519a651ce33758
1299 0x55a3334f7b208187358
1300 0x53c0e2dd1df103fc928
1301 0x571d27ecb36c8fe2b50
1302 0x52efafa4a4ab0221e70
1303 0x5234356cd072ce8d1d8
1304 0x53488833cfbfa9e6db8
1305 0x504064a3760fff97f60
1306 0x53ff1bb0a5e78985ae0
1307 0x51dc2a0bbf6a0db33f8
1308 0x5035420f19130f23028
1309 0x550631c42ad0bc15a28
1310 0x543655449bab9068bb8
1311 0x545cf64fca11948c918
1312 0x5356ffb24130c9a7cb0
1313 0x54e1ccd6504af96f340
1314 0x545ce6656f40ec29500
1315 0x56b62c8463d784629d8
1316 0x54e740b3aef363e5990
1317 0x538bcd270de7a8b70c8
1318 0x5461b8535c3ee2a1080
1319 0x550f3297b16e58c8d88
1320 0x5488a17f40cd29c91f0
1321 0x504546c82db22ef7ab0
1322 0x50d50c58e96edd4c770
1323 0x55130327d3a3fdece70
1324 0x51121b496957e4fa090
1325 0x530e29e26ed11e36890
1326 0x5316b16e31560cb65c0
1327 0x530fd36de133a27bae0
1328 0x55d37c0691cdf4413a0
1329 0x53cbc2dc45c4bf7c958
1330 0x54c1e33935b0f20a370
1331 0x53a5259de7485567910
1332 0x53fa9949769bf4e2b60
1333 0x534fc2d733103e5d300
1334 0x51a1a4eafe3df2f7e38
1335 0x5503b7c0c0911e674c0
1336 0x538716fab2650fbc7d8
1337 0x515fbcd33dafee87b98
1338 0x53b5bf7cbb9d80201c8
1339 0x554c8bb836c2178de00
1340 0x53acaa57cd45e5f8e68
1341 0x54b1b1d41fa1fc55200
1342 0x522cf0264d19398f7e0
1343 0x50b636e4277d5bcd2d8
1344 0x530c7d75953306a41a0
1345 0x54cefdafcf53bb48560
1346 0x50ac7779ea6c915e0d0
1347 0x55a340801769f0d6aa0
1348 0x54d3d98db7a25217960
1349 0x508ae6642c759d52090
1350 0x525852175c0c4ea1ff0
1351 0x545c1a713f2b5dec6d0
1352 0x54b6bfd62f9f0daeda0
1353 0x53ca07413e0bf5919c0
1354 0x527583ec5835b788430
1355 0x5297b9a9b48f271c3b8
1356 0x5254e39408d4bbd2a80
1357 0x52f11c1fe5837cb7ef8
1358 0x52a70286df66d3646d8
1359 0x4f3551d8b7743a3a038
1360 0x50f2cf3a39f64bcf748
1361 0x55a5a769975df902b88
1362 0x51837f4d9366ab13120
1363 0x55168670e083ccec878
1364 0x51d6329a005d60e8fb8
1365 0x52599f6f0e09a8c0170
1366 0x538c2ca0b57df087f68
1367 0x53aa3ad63d0778bafa0
1368 0x5365605214587dbfaf8
1369 0x564ef6e366ec8096bf8
1370 0x5121a0189986a8395a0
1371 0x55a6de3a052cee18220
1372 0x56389699bee43c4ab18
1373 0x53ac941551917de1178
1374 0x5141269b7b214b76fc0
1375 0x5224ea1ac6f050b3c80
1376 0x55e4e71496182e96270
1377 0x533488838cbd5179980
1378 0x5533c371ce0803d0328
1379 0x54b81bcd30cd8a024f8
1380 0x5368be8e4b102b5e9c0
1381 0x4ff8661eedf30827dc8
1382 0x527ee63f084a7a97b10
1383 0x52f401fd01131d5bd70
1384 0x54dc72223f80039b868
1385 0x52614591966cd528278
1386 0x539bdef6085852e3be0
1387 0x54e3a09ca28a357fef0
1388 0x4fce205d8487d41ff10
1389 0x54cad2bbcec18c13cc8
1390 0x526d524c310f75ef2e8
1391 0x516ca4acb4a51312b28
1392 0x5168515792c70e895f0
1393 0x53711b1820778092fe0
1394 0x544775e059fb50568f8
1395 0x55739159958dc8e8bd0
1396 0x515508d8c0117fa1e28
1397 0x51939387ebb1630e7f0
1398 0x55e07d1a8cacd5be4b8
1399 0x558764e0a9889394c38
1400 0x52a9b2bc60ab7f726c0
1401 0x51b5422e9a02f160720
1402 0x53124c6cb6d508bccc8
1403 0x52b5aa0652792f9b928
1404 0x5260bd1a6d6f6c674b8
1405 0x534710e6a36812e8580
1406 0x516ab69272d1bf675a8
1407 0x526240dd0b9bd053970
1408 0x557b2fd045093e677a0
1409 0x5550d41eeee33f96e98
1410 0x50cff5d2809888e75a8
1411 0x5339de56639015c2658
1412 0x51068d971384fb87ae0
1413 0x5349d4a34cb97ab2aa0
1414 0x52430ab4416052047b8
1415 0x4fe3165f752a910d7d8
1416 0x544e296958daba694c0
1417 0x566c3d2bda8344ecd58
1418 0x586a0194e7759569a70
1419 0x53f78c5313666bca700
1420 0x52fb7ce6084a1197e50
1421 0x5285b7a64b2b0c79ac8
1422 0x5284c840a13ed766ed0
1423 0x55639779a1f657af128
1424 0x543f4078b51776a96b8
1425 0x569ca07bb940d919fc8
1426 0x541d9cade09e5559258
1427 0x527bfadf25b486c4748
1428 0x538920d35e725f7a530
1429 0x541a9e8b3a25d1196a8
1430 0x5422eb9ab1176c57ad0
1431 0x52946838dd53e5275b0
1432 0x52c0419a78704cac888
1433 0x52fb737114a29def780
1434 0x52955c2a28e5382e070
1435 0x56399e9d288b82c38c8
1436 0x54b526887d82b2779a0
1437 0x52b7339702e70bea1c0
1438 0x54b749ebc3dafd33f60
1439 0x51604d6e23e0b9a8028
1440 0x55c2ae4099d63ad37e8
1441 0x54d8b32a3b14f42be60
1442 0x51de2ff5a36697fa530
1443 0x5290bec16c79f489f20
1444 0x52c268c7815130d3ed0
1445 0x55d2df61d0618764548
1446 0x52f54c2c3d5e8806fc0
1447 0x516cc064f423b696700
1448 0x5442a17d71bc4604ff8
1449 0x528c94328226f12d988
1450 0x50474503b2f7b073220
1451 0x53629d42518f8e53898
1452 0x54d546591d859496390
1453 0x535a62c3ee5f063c690
1454 0x5461a7477460f029f78
1455 0x5309b1d62cbcb094c40
1456 0x545e7e3c83dc1dd2c88
1457 0x5419d3013d0d2556150
1458 0x50f0c414fc871daffb0
1459 0x5349c968a225d25c348
1460 0x5284833bca1f3b47058
1461 0x5522068046d3b15a7c0
1462 0x51cfdb95da925789678
1463 0x510f7ef2665bec75768
1464 0x5122693b54c7e5d63c0
1465 0x530c81d6c2f443e8ea8
1466 0x536db798ce35644c9f0
1467 0x51b3ad6514a9a19ed08
1468 0x54c06ee2f50fdea22a0
1469 0x52b6fdea4263827d738
1470 0x54362c7a737e85b3498
1471 0x553c27830aad4b5b238
1472 0x543bf49b9e63acbc9c0
1473 0x559e6e8d68d1f09a270
1474 0x50f11c0e13c4ee0b4d0
1475 0x540da9071e37ef97090
1476 0x544c003f74d867f8890
1477 0x52a38336b616d29ed98
1478 0x5162702fe93118e4ac0
1479 0x52cf3cf85e4ef2e3480
1480 0x5540732afdb0645c228
1481 0x50079cfe1910bbe2bd8
1482 0x5334884e73d5a545ce8
1483 0x54788770e54e06a3f38
1484 0x546a59fde7e8785eb78
1485 0x51cbfb59e00b71ed8f8
1486 0x51c469ef1e516fa77a0
1487 0x5307f38a04496c46928
1488 0x524ba0db5e71245fbc0
1489 0x54301937eb60c249bd8
1490 0x53d5fb90139145a8808
1491 0x5319ea399e1587fab20
1492 0x51b4fbf079023eb2ad8
1493 0x53ca4a94e5b4be6e230
1494 0x5253d92cf2f6be3e3d8
1495 0x55b7d03e9a339456ff0
1496 0x511ffb2ce4b76343b30
1497 0x543e9ca4fc29839bc50
1498 0x539de780679d877d188
1499 0x5223d6622a3e428a4f8
1500 0x546a9163f83e16f3d10
1501 0x55a5956f0ba77ee26d8
1502 0x55ce32dac4178e65ca0
1503 0x500470cef144a067990
1504 0x537cfb61813b2229610
1505 0x5619c272939e6a2de78
1506 0x52e86b98f2810075f00
1507 0x53398ea6a132e0b0a18
1508 0x52d0a5931be4cf90cf0
1509 0x5405faf5c1a1dcefb40
1510 0x5230cfc4e01f6bb32f0
1511 0x54ef84bea03c3d09298
1512 0x51b55cd0b433e93f528
1513 0x533ce8549707e5a09b0
1514 0x52b475ccf65866b0a70
1515 0x5537ddf0f9d3c3fb670
1516 0x563b1afc2d3b2688eb0
1517 0x532b250efdb9534b028
1518 0x5588f6a231102e3f328
1519 0x5567aa85e4ffa565948
1520 0x52898f9c4bbef75b3f0
1521 0x5424ca214b735a62410
1522 0x52cbd5f43cbe6e24d98
1523 0x53576d975de446a6560
1524 0x53ae32a5b6ddc8c59b8
1525 0x5368ada6ddcfdf0f4d8
1526 0x54b43948d849557ba00
1527 0x54870b537106423abc0
1528 0x56ffa6c93f54a9c0c78
1529 0x52ccab868cf2b37bcc0
1530 0x539a80cd5211b56db80
1531 0x53d4030e589f70d7af0
1532 0x5274b65566e5e26d1e0
1533 0x52bcda032e34e86c0b8
1534 0x528fa7b8777e9df37d8
1535 0x54bcad9da0e8afbace0
1536 0x52b87e2ac47fd092c50
1537 0x5411f869d1f5bf7c760
1538 0x5479a067d001f713448
1539 0x5374c9019915c441738
1540 0x5497a4a30391feb13d0
1541 0x5404b252600a17fc398
1542 0x53adb626307bf37d660
1543 0x51ff66c69d2d2ccf9e0
1544 0x52dc79fcc460833a9b0
1545 0x55838cef3213d776888
1546 0x54d64332b1465178df0
1547 0x526618f21854a0c0a30
1548 0x531fb6fcbe54174dd78
1549 0x52437c38eb1b2bee4f0
1550 0x56277f56bb7166b5940
1551 0x51af94913c6cf692888
1552 0x5350e11be2b225740b8
1553 0x5390ad102c611a2c788
1554 0x5175ccd1f3eddce5bc8
1555 0x53d5380aa922ae3c840
1556 0x52728e1b99f6f42c468
1557 0x5075d77494e45462330
1558 0x51a0716ced1079f4dd8
1559 0x51bf55d2b7ef1ae3560
1560 0x52719e77c3f51bf94b0
1561 0x53d2334bf50275385b8
1562 0x53a50ffcb3cab56a010
1563 0x52c4e5904052a353de8
1564 0x54d1c038e6c0ef77600
1565 0x54fde3fab3fe62dee90
1566 0x5572c75760835932f10
1567 0x53d36b6f4fa51e88530
1568 0x53e0abca83509e9a0e8
1569 0x542c87a2a7f3646a2b8
1570 0x549fb8cbf324207dbe8
1571 0x551bad51b713b46a040
1572 0x5441a143186eed1e6c0
1573 0x52bee2edbde79aa0fa0
1574 0x5381ebbc432fb31d570
1575 0x50f7122d2d880c17940
1576 0x54979c571834d085e28
1577 0x54bdc665effab509ef0
1578 0x53cfaad9c891abf5e50
1579 0x50b34ef28d248809740
1580 0x54dfb9b52c05ca83eb8
1581 0x516e24c1172887d2058
1582 0x528c476789e713d8d60
1583 0x53d14dc14d9b0860618
1584 0x547a50ee0b8e2349090
1585 0x4f12da19b2340f7bb60
1586 0x544faefccbc911fe1a0
1587 0x4fe6ed5536ccfb122f0
1588 0x5241f229d507104e9e0
1589 0x537aefd18722923d608
1590 0x514ca5d8243c8024b80
1591 0x5506342205982720100
1592 0x546f02ba120d03b16e8
1593 0x523921812fed1db7f80
1594 0x5422c4c0933b23ec4a8
1595 0x551f8ae414c2bc06b60
1596 0x53d82988d4a1e6bda60
1597 0x503d50266f1c38d1ae0
1598 0x53e70aa22f185bf6438
1599 0x55094da60bd9f628310
1600 0x54e2f6c8937e77f5aa8
1601 0x5392861afdf09f63140
1602 0x5242b2aebd354e49040
1603 0x554d0893931b2ee2d38
1604 0x5395b6c26718eea3d48
1605 0x52a2f07ff1b80c603c8
1606 0x56fa857a75b0bf5b498
1607 0x54684c4b0398ea72878
1608 0x556f45d4ede33c6ed18
1609 0x543f44dc33156aae0a0
1610 0x521028ba81ff15f8c78
1611 0x546103ac56a7ca197c8
1612 0x547416daac517e64100
1613 0x534a8e72273492af330
1614 0x50c18c0051931b3e148
1615 0x54673371a3f565266e8
1616 0x533451daf111c22e998
1617 0x5278a540594d6cf4660
1618 0x55996015ce1b6b7e6a0
1619 0x55e15e33f1a1a15d648
1620 0x532d503174b395b8910
1621 0x544466b9def36204008
1622 0x52cb04e94f320cc1f80
1623 0x54ede46dcf021122c50
1624 0x540df0526a233beacb0
1625 0x51e42cae173d7f73148
1626 0x531214a3a09f773de70
1627 0x52a28731bebf49add10
1628 0x548704d707d61407e68
1629 0x54f52f50f2746f4ef60
1630 0x525fe58ca5704cb4f60
1631 0x4fa8a39ea4ce40ba118
1632 0x51d5e8985db30ed9110
1633 0x530f2b287107624c618
1634 0x51ddbbf16e9f22b9080
1635 0x5357b12d927b5309808
1636 0x5450215d7671e0dc470
1637 0x5212a8165d784a9be08
1638 0x5229e5464ee4cda54a0
1639 0x547ac363a00d927c018
1640 0x52e8915f3c629a2a600
1641 0x52c8abca3c25f35adc0
1642 0x538052fb023df092428
1643 0x5268244ca59f819edf0
1644 0x53c67ffa84b264e6b30
1645 0x52b9d45fba52e681ae0
1646 0x528ffcee8ecff1ec6b0
1647 0x562daea2861b28910f0
1648 0x51699c85c8c7da11748
1649 0x5462ea73346cc7790f8
1650 0x547c59234ce3537fd78
1651 0x536ef0fb9b592e5bb58
1652 0x4ff9807ad2918974040
1653 0x52e56618c48056a25b0
1654 0x516471b8efce3141d30
1655 0x535f99f098690748860
1656 0x540be295405ca4fe9d8
1657 0x52bf678944c24f94fc8
1658 0x542ebeb675ebbeb7778
1659 0x55c5daea98c8c05cf18
1660 0x577395758dc185eacc8
1661 0x5294f9f8b9a5c8b9650
1662 0x54097fc150789897430
1663 0x4fdda774ea56e543b40
1664 0x55874874f15b9019b90
1665 0x54f2e16556d314da938
1666 0x54147c0e6836a5581a0
1667 0x558a5df7082c0767270
1668 0x5558033e9e5a74bffd0
1669 0x51f863c77e6f7817160
1670 0x52d50443ed6163007b0
1671 0x52ebbda3df2d9384800
1672 0x53138f925f8d8660988
1673 0x523216b5a496f9ac760
1674 0x55d06d0e93d5b1ffa38
1675 0x536e6eda7556084a518
1676 0x56945cba57adbfbb848
1677 0x5501ef2c1356362cc90
1678 0x5343b8b4cc5bd414d58
1679 0x532c990e596d4718868
1680 0x52a73fd6af126b55088
1681 0x53718d1921622199ad8
1682 0x540b28647799fa86040
1683 0x53787c441391d7ea858
1684 0x557d70c4d9b9f1e5438
1685 0x5251c9d1f1d3ad5a650
1686 0x5545997711b377fba78
1687 0x54d2c5ad03696631740
1688 0x5290e4cdba2076d65d0
1689 0x53e3c7b8f8b15381c50
1690 0x52f52d9aeaf0879ad30
1691 0x51ae98c85ef238d5ac0
1692 0x57dac7a7ec095b9bff8
1693 0x550c5f31c2d1c953480
1694 0x563a0df0e82cb4dfa90
1695 0x541bc3587b0b1d6d688
1696 0x52e8c79843cece47f68
1697 0x5430bfcf595315f6a50
1698 0x53bc34926ba49e9c0f8
1699 0x53884b42a2ac17e9718
1700 0x53d5f9550e637142450
1701 0x56008b441e0cc903c58
1702 0x5382a2fa20fbe1234b8
1703 0x52f69897b3deb744bf0
1704 0x51515e38de405336f28
1705 0x4ff1fa3b115916cf4a8
1706 0x51bbea7daf2e91921f8
1707 0x5228458cf6755328c98
1708 0x532b79ab4cfffd06a78
1709 0x52cee1c793dc8b1bfe8
1710 0x52bd49f8f0fbb103fa8
1711 0x55108546a8a2b1efcb8
1712 0x5241c7c3ba880694b70
1713 0x557fe9c751ebc2f3db8
1714 0x50966b551364dab7e40
1715 0x533fd073be54ae7e758
1716 0x54ff6f739638380d5f0
1717 0x53bce747323054862d8
1718 0x5326047cb0ab1b13270
1719 0x52eab3ca61020ffcbb8
1720 0x5217311a378187e9820
1721 0x514d6d9f45c7e20ca50
1722 0x548bf3699d22813bd18
1723 0x53585b533f7f6a63dc8
1724 0x51afab297015d3620d0
1725 0x51fd08e2a2284b8c4f8
1726 0x52e80f3ee2baefbc420
1727 0x54fc40d5c3ade3aa500
1728 0x52a9d3a0cd8b02d1ff0
1729 0x50d2d4c8edad85f3518
1730 0x52488ddbb1b8bacbb48
1731 0x51bc1f44b5cb9e98058
1732 0x52b8aa406b3354a4f98
1733 0x52d828134364259a970
1734 0x53d2b0bad7472545c88
1735 0x526bec641c755919670
1736 0x54156a6c3f030299980
1737 0x520688a671c10cc3e20
1738 0x537aa9de4df66244950
1739 0x5461a3f164740604318
1740 0x514065b8a074658e1c8
1741 0x5538f17f9b1780b59f0
1742 0x52a2cbd94369230f288
1743 0x53402dcf74b50f0e6e0
1744 0x547f3c7ec625a3b4b78
1745 0x5279339b4e638fda6a8
1746 0x537b4d4e6ba73d9b440
1747 0x514a67e7f9ccadf87d0
1748 0x52c423dadca82c5cd50
1749 0x52ad21134af891d4cb8
1750 0x505aa535da67434cd68
1751 0x55cdec89e8cd39f0060
1752 0x546a2e67b298ef98d50
1753 0x533ef13178aaa213340
1754 0x4fe7641f28db0fc2330
1755 0x52c181642f878422790
1756 0x54e74abca52feb48858
1757 0x52a4eaa0e873df8d418
1758 0x5237bbfbf5cda66c848
1759 0x5327671b9d69de6bf08
1760 0x544486e0ee7680a30f0
1761 0x5303eb28ab996297758
1762 0x54623947c1def3b2e88
1763 0x556b269e75f0a8d2de0
1764 0x51f2a8f206ee22924c0
1765 0x533167577c66aab5848
1766 0x530149d5d9beee074c0
1767 0x5468a5b0ec7e0ad5628
1768 0x530e53fb7bb4fe32580
1769 0x54ad37fed19eae640b0
1770 0x526ce5235b64afe3da0
1771 0x542717a168993f7b110
1772 0x549a4af61f8e5da3208
1773 0x52e3955e10ee8542b08
1774 0x54500c25f2437261478
1775 0x53d3bd0da769a552bd8
1776 0x54741b44efc7757d3f8
1777 0x53336eff078099517f8
1778 0x55947aea08221d73d20
1779 0x5095cdf73fcb7d60188
1780 0x527deade9e275760040
1781 0x53009caf562526d4150
1782 0x51ab1d98de80cdbe9d8
1783 0x547c962f3ca92cc1608
1784 0x53816d8353572622d00
1785 0x533d44a88dbf57bb888
1786 0x53a1eacfeb8d1584090
1787 0x53ff890037fd24aac98
1788 0x53b07b493d4ab670fe0
1789 0x5327535778acd4147c8
1790 0x51eedb5e4a414e8d218
1791 0x537788b4a6f7708e5b0
1792 0x538659868f500b8e2d8
1793 0x546a9e986eed4e80c08
1794 0x51e0e4974d71c228820
1795 0x52df886b40af7f4ba58
1796 0x56f210dd5574cb53460
1797 0x534490e4802c66d56b8
1798 0x55f1f6543dc526ae498
1799 0x51d4c4c29ee2e988e08
1800 0x549b7c8e6d7b2937358
1801 0x53f6ed5b9606cc88128
1802 0x51160435873120804f8
1803 0x5182b694c0449f06d40
1804 0x52ad949d6690ae6a3e8
1805 0x5222df69238fcbfe670
1806 0x53a4fb1dc7dee442a90
1807 0x52d14cf92c4524f6e90
1808 0x528c96980a2019493e0
1809 0x538b1dc24980c683f00
1810 0x540991b3ad98d4646b8
1811 0x53c7e41ed8609ebd2c8
1812 0x525d1efdea88ae93b90
1813 0x56a847f70f3f37b6b38
1814 0x51bcd2533549c75f0b0
1815 0x52f3b3e9fe0f9f6c1a0
1816 0x52f7baf3910e3a102e0
1817 0x5426a2aea216b97aad8
1818 0x532aaf19ddfdadd7080
1819 0x5415842dcdcf74c95a8
1820 0x52821bcfc9afd35a248
1821 0x5245afe538b2f0ec188
1822 0x51506701b38bf57c2a0
1823 0x538ef697f70c51655d8
1824 0x5376b8213da74f95af8
1825 0x54eabd94c29e2c1eea8
1826 0x53428eccadf9c37cb20
1827 0x51fa351d08f29766950
1828 0x531ea88047f85e7c3c8
1829 0x5299c20a9c598c10908
1830 0x57a90daa07dc7d6e6a0
1831 0x523ef0b2a2a622d8c90
1832 0x54da14c88c07fbecbe8
1833 0x4f4f1ef09a69afb2ac0
1834 0x5452233fad7023ad650
1835 0x5655a49dd01093965b8
1836 0x5431a74408acbdc5340
1837 0x51bd0f005b826f5aab8
1838 0x50aa666184e17045568
1839 0x53b3a12642ffb48ac80
1840 0x52a252c613f7cbdbbc0
1841 0x517faaa85a3a15762a0
1842 0x54631b5ff7ae5edd188
1843 0x52499bf8a53b60df478
1844 0x52a86b904e3ca0588e0
1845 0x54936d4203bbaf57c88
1846 0x5294e9ae7aef57ce968
1847 0x53a5cc386ed817fa5a8
1848 0x54cb3a5035ac2bffad0
1849 0x53c2035ee8f52641d48
1850 0x54e33e11823e2306790
1851 0x539c93ef34c45758a98
1852 0x5489b3a66e28309d700
1853 0x527dd16da374c159eb8
1854 0x534122e790e03d079a0
1855 0x5301bdaaab55137f9e0
1856 0x51e54f5e0bc377cb690
1857 0x532a9738e6e50c4d4e0
1858 0x546d7ecab1f13e38ec0
1859 0x51f9706bae13373ec70
1860 0x528c6723fc74ba015f0
1861 0x562f7495177944d44a0
1862 0x51154a37e97cd08f188
1863 0x53baf74e78855a1e7c0
1864 0x50f0ee8af036dd79ec0
1865 0x5265d7a9497319fae10
1866 0x526dd0ef94e7c5b4598
1867 0x55014124361f91505e8
1868 0x533e057226769517310
1869 0x53bb2a1ded0a44fdc98
1870 0x53fe16e72cd0c5dda18
1871 0x53d690d211df3695b10
1872 0x510a531c0e271503d40
1873 0x54605caccf6b7df33f0
1874 0x53b2ff6e43c5939e3c0
1875 0x51a9594d6bab6328620
1876 0x53eb20f47f3177e50a8
1877 0x53b6389d8a30baddf98
1878 0x53c50daa6bbf6255088
1879 0x51b0299da7909d33e20
1880 0x529d767d90674f34d68
1881 0x50a5ea9d57bfcf0c650
1882 0x523a8a82c43cfcb8370
1883 0x52acedf1908127fcca8
1884 0x54118717bee9c492c10
1885 0x53c0acbfc4d5e479e58
1886 0x52acf30fea864159d88
1887 0x547450ca013dea44020
1888 0x52c37cec359d70e9048
1889 0x532e07439caa97fc5f8
1890 0x542c6d35c7795d904d0
1891 0x514281a86fbb40dde00
1892 0x57400345f530899a030
1893 0x5415f67a73ea318b170
1894 0x52a60d50837e4666428
1895 0x52e726ff4542bfe4748
1896 0x50d2986b138c07ddcb0
1897 0x51ad321a30c4ee43168
1898 0x50edd8912716e569fa8
1899 0x53aa0bfd14b26e0dd08
1900 0x51d7593e3ae6c50aae0
1901 0x51e1387a5b7ab647090
1902 0x52b8415f3df92ed5c70
1903 0x51b49d27c6f2fb1fe58
1904 0x54b889256d618d6c088
1905 0x54ea3e54a91ba904030
1906 0x52915d5ee3753ac20f8
1907 0x54810b6d465f3b387c8
1908 0x5273187e17ec2064140
1909 0x53e8a87c41500526490
1910 0x50f3fa5ed4bc5ad42f8
1911 0x56457c1f042b57ce350
1912 0x5447ad0222f642cdf80
1913 0x51dcfadba26f7119240
1914 0x52610ebf71aa7b738c0
1915 0x53a4459aa02e1a026f8
1916 0x54b3cb24dcfe4196560
1917 0x52feaf1b843ea2d5898
1918 0x55550bd1d585aa74e00
1919 0x5341ecfe2c891ee9bc8
1920 0x5481ba5556117c34248
1921 0x55686d0ebe9e6b199e0
1922 0x553b9ddf66ca26c5a00
1923 0x51d6b8eeec08838dea8
1924 0x51864c3584832ef8448
1925 0x51ea171a175f9329ca0
1926 0x52af8c17d0e4200edd0
1927 0x542c04cc9dc7a662cb0
1928 0x532e3030dfad94033d0
1929 0x549cb8ebf423817d9b8
1930 0x533050242553f849f20
1931 0x522ee01584676b6ae68
1932 0x5458905e4e16a8d6098
1933 0x529581cedcd14af9020
1934 0x550a4e77d78aa74ce88
1935 0x547dbd1f6095759f1a8
1936 0x561b3586b683d76a3c0
1937 0x53c03b0d3b3f586af80
1938 0x52d991e378fdcd39150
1939 0x550bcde8c79520669a0
1940 0x5126c3d30c6aea12cc8
1941 0x51214259c42f60080b8
1942 0x520c1d83440f087d8e0
1943 0x521c37e8077948e5018
1944 0x53dfc1b1cfc39579eb0
1945 0x5120cce27608a7ea740
1946 0x51822c669407aba9e98
1947 0x5514abc3cd6edaa2c28
1948 0x521cb6d2cde3d41ec58
1949 0x503052e0177facf49f8
1950 0x545fc0aa1182369e948
1951 0x50aca18cfb33776a498
1952 0x51cf1acb34f1c6cef28
1953 0x526dc48b9dfd5346118
1954 0x531c0080ea14e2109d8
1955 0x542ccdb110aff36e0f0
1956 0x50ed5375b3658f01a08
1957 0x53f0569a802fc35b2b8
1958 0x53dd3654183baaae0b0
1959 0x5427e163127f54c9168
1960 0x560bbb5c3c4778a9010
1961 0x52c202a812c5d8e2220
1962 0x52a1a1d15b490423ed8
1963 0x53a1884bcda709ff320
1964 0x5437f1838199acd3518
1965 0x53a3e127f7c8c12eb10
1966 0x513f899543921a340e8
1967 0x5350a1b5da197f2d388
1968 0x533dcaff688a3a2ed18
1969 0x548c8e96f0f024af778
1970 0x5225ad2c5add40feee8
1971 0x54d22d6f7035f64b358
1972 0x54498c458c762684a00
1973 0x5307a38ebdbc7dc1e78
1974 0x564c012ea612d1433e8
1975 0x5322c30811a67372138
1976 0x55087efd06f2f544c68
1977 0x530b42069012b4ba0c8
1978 0x52da0898f333aceacd8
1979 0x5269e3357ef07fea230
1980 0x5340614e294da0cfbc0
1981 0x52bb0694649ffc107b0
1982 0x5307a905eb2fc84fb28
1983 0x52b9342307ee46667f8
1984 0x51d0d54f6edddf8aa38
1985 0x51e890a5eddb0d9eac8
1986 0x53fc59650c8fca35450
1987 0x51c55e6a5aefe35e8b0
1988 0x5241821729277119a20
1989 0x522c1dfa26ce7796d58
1990 0x5445c8bb0a9fc809640
1991 0x55cf447974ad3e925e8
1992 0x57ffcf453722b360650
1993 0x560eb5fa9e3ab441ef8
1994 0x52913360140c7302ea8
1995 0x5414b00c04abacef330
1996 0x52975fada55ca931258
1997 0x51e4caef4cd974972e0
1998 0x51ab5ba03a13e7c5b68
1999 0x537da25b051d1571e68
2000 0x53877b191aca6177ff0
2001 0x52614197c163d735820
2002 0x54686a81a30afa05368
2003 0x523bf39d0795db82880
2004 0x540e287a37ddebf1858
2005 0x544128f7c767e9fdcc0
2006 0x55690bb3d41cb140a38
2007 0x531e10c9f6b53713600
2008 0x556944adb823285f9a8
2009 0x5626a4f18a174dcfe68
2010 0x515aec0de7fb26a7ff8
2011 0x54017ae3aaf5d481170
2012 0x54ed34bf7eb3abd21a8
2013 0x52c2f3ffc5ac990b7f8
2014 0x53a3fdd238183d42fc8
2015 0x55d516117cb163c0dd0
2016 0x56740d941f5a2107d78
2017 0x548b4a44abeddf490d0
2018 0x5500eff5820e0ac0638
2019 0x569525d2769dde93f08
2020 0x52d7be824e5e15632e0
2021 0x54114f63bc8c7267260
2022 0x521b22330ada5915348
2023 0x51d33368b012b858d30
2024 0x53bd41e4318ab71fdd8
2025 0x505df407459e130b3f8
2026 0x56c43ce61000c330908
2027 0x53ed9f88ddba426b8a8
2028 0x56005d0c8b5a5a68fd0
2029 0x53cc59970d07f7afee0
2030 0x53b524d262b1eb4ade0
2031 0x52ce6076d6cf5808fa8
2032 0x51848ef1106dab5f3f0
2033 0x524e2f65dbeb1b42058
2034 0x535121616a2ad88a7b8
2035 0x53b31048ae25683a1c0
2036 0x54cca4fcdd79a41b018
2037 0x5329e8dfbe1e26e5468
2038 0x55902b39e525f6646d8
2039 0x52d7a23a52c189ed5a0
2040 0x51a0aecc8af0fa6d318
2041 0x50a405c119c9b555230
2042 0x51fe180ad17d67e4d40
2043 0x5417e35ca3b738dc740
2044 0x56557cc6225e7871488
2045 0x52a3fc16ead2217e6c0
2046 0x53d85a35068367f6788
2047 0x548a79fda09060e07f0
```
