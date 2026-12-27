# SHA-256 R=39 `Hit7_EL8SWAP` (`O=18`, `k=3` S3b, Strict `@4g`, `df=4095`, v14 Self-Contained): `time_log2 = 78.195187548956`
## 1. Claim (`@4g` Zero-Amort), Attack Overview & `@6g` Sensitivity
Target `sha256-r39-prefix-v1` (FIPS-180-4 IV, 2-block ordinary collision, identical pad, R=39), `collision-gates-v3` (`hashsmash-gate-ledger-v3`, `--addressed-memory`), `mem_log2=20` (`763,932/1,048,576 B`, `284,644 B` free incl. `.eh_frame=23,308`, `advice=248`; `740,624 B` w/o `.eh_frame`), `p_win=0.39` (`p_win_net=0.390005000000`), `advice=248/512 B` (`log2=8`).
- **End-to-End Attack Overview (`H1` stage factorization):** `Hit7_EL8SWAP` (`O=18`) finds a 2-block ordinary SHA-256 R=39 collision from the standard FIPS-180-4 IV with an identical padding block and distinct second blocks (`m0 != m1`) via `H7_DW8=0x80000000` (`DW9=0xeeffe000`, `DW10=0x80000000`, `DW11=0xebfbc9a8`, `DW12=0xffdfd000`, `dW24=0x06020000`, `dW26=0x80000000`). Each `340,000`-CV search window (SW) draws uniform CVs via `independent_uniform_random256` (`<=2` draws/CV, `0 g/draw`, policy v2 L46) and executes the stage factorization `S0 (compress39 + IV-prep) -> S1 (8-blk u128 + slw) -> S1.5 (k=3 {y0,y3,y4} 8-bucket Y-bucketed S3b over 48 F0 cosets) -> RU5 -> D19 -> F9 (true claw) -> HTC_TRY_{8F,6F}_J(0..17) -> S2 (10-stream S_C+, 4-plane W_9, rk0/u/z/uz, eval/ab1) -> WI (18 exit leaves) -> S3 (f10_hit, kap, 8,192-leaf tree, f8/f11, G145) -> TV (39R compress39_ver_reg)`. Inside `S0`, `S0_G16_W14 = CORE_G16 - S1_W14` (`appA_v17.c:L1300`, decl `L367`), `CV_CUR.c9 = S0_G16_W14 - S0_CW0`, and `CV_CUR.cx0 = CV_CUR.c9 - C_W9_BASE + CV_CUR.ch0` (`appA_v17.c:L1301-1302`, `load_cv_slot` `L384,L386`, `handle_true_claw` `L945`), where `H7_CW9B=0x7750855e` (`L61,L92`) is the Step-9 target offset pairing the `Hit7` core (`A4..A7,E8..E11,W12..W17`) with `CV_CUR.ch0=cv6+0x71374491`. `HTC_TRY_{8F,6F}_J(0..17)` scans all `18` disjoint `S17*` octets (`144` targets) in one `S2` pass; surviving hits are checked end-to-end by two unmodified 39R compressions in `TV`. Executing `G_WIN=4,383,983,349,339,385` independent SWs achieves `p_win_net = 1 - exp(-W_LCB_FLOOR*2^TAU_O18*G_WIN) - G_WIN*ov_exact(41,129) - 1e-6 = 0.390005000000 >= 0.390001`. Empirical witnesses embedded & verified in `verify_hit7_tail_o18.py`: **8/8 real 39R FIPS-180-4 Davies-Meyer SFS collision witnesses** (4 base `hit7_4class_39r_sfs_collisions.json` SHA-256 `c5f671e488310b077c165ab87713626ef2a9a867cbfb71f866767caed8d41832` + 4 shifted Arm-C `hit7_shifted_armc_39r_sfs_collisions.json` `2c4330fe477e3552085314017be4f568ecbecd8e5684921838c957c3bfe49978`). Distinctly, `hit7_16stream_std_iv_witnesses.json` (`9154b19d5d43a40996b091b799be50ed58c316f9dacd4aaf8d1acf2ef60d3d14`) holds `16` std-IV `H0` Step-17 witnesses (NOT full 39R std-IV collisions).
- **Primary (`@4g`, `0` switch, `Decimal ROUND_CEILING`):** **`78.195187548956`** (`-0.104259967892` vs leaderboard ref `edcab82f=78.299447516848`, `-0.210282246165` vs `3b934ddb=78.405469795121`). `B_win=4,609,221,546,775` (`1191831.59 g/CAP_CLAW`), `T_FIXED=4,303,456`, `B_tot=20440240231778429974063698145`.
- **Paranoid (`@6g`, `3g/step`, `0` switch, `ROUND_CEILING`):** **`78.224486853392`** (`-0.074960663456` vs `edcab82f`). `B_win=4,704,878,670,750` (`1216566.17 g/CAP_CLAW`), `T_FIXED=4,304,371`, `B_tot=20859599470530523259358953520`.
- **Totals:** `G_WIN=4383983349339385` (`0x000f9335aa3d14f9ULL`), `EXIT_G=4546`, `B_PRE=233489717300504669936460224` (`preprocessing_log2=71.743278223182`), `D_39=59073`, `target_compressions=64*G_WIN` (policy literal covering `64` complete hashes in `T_FIXED`; `S0` bills all `340,000*G_WIN` separately at `85,730g`), `random256<=680,000*G_WIN` (`0 g/draw`, policy v2 L46).
- **Verbatim C99 (`375,190 B`, `ALL_VERBATIM_MATCH`):** `appA_v17.c` (`350,704 B`, `1,304`L, packed), `appB_v3.c` (`14,642 B`, `297`L, comment-stripped), `appC_v3.c` (`9,844 B`, `243`L, comment-stripped). `145/145` `ONLINE_P4` fns (`unmapped=[]`), `66` ripple counters (`77` direct/`85` call sites, `20` active widths `<=34`, `0` raw `CNT_*`).
## 2. SHA-256 Registry, `O=18` Cert & Self-Contained Table 8.3A-D (`B_PRE`)
- `appA_v17.c`: `d897de51e8305267c296ac5e97629c026d062cb4f586156397ee9189b58cb985` | `appB_v3.c`: `911ee7c26289825e682f010b2daf09f105788975e818ad1ebc7d6231575df9aa` | `appC_v3.c`: `379764ba41f57cf703458d74a4b88031d77c53c85e7654a726d09b61ca150c93` | `w17_ast_ledger.json`: `fc337a3dfd062ffd2db2902de7ba625800730f4255d83f302671c93a18666ec8`.
- `advice_o18_v3.bin` (`248 B`): `a7794dcea04c9cca0031edc6dcb4f89ab5ce22e9f6dbd5379066a8be85024b7d`; `appC_v3_verify()==0` (`L203`, `CAP_DISC_STEPS=2^50`, `10,505` executed steps; `dW17=dW10=0x80000000`). `144` targets, `64` unique rationals, `TAU_O18=-67.736238212044` (`0xf7fffbf0`), `P_MAX_O18=-67.700293052095` (`0xf7e00c8c`), `R26=95,485,952/2^32`.
- `W49` CSV: `c589ff317fde74225e983861b365ae9f33f91acb2e8117db75be0b015d8ee94b` | `.gz`: `c8f4da56d834e725abf53658ffd7a644d399487ddf79e96dd8196cc6a3eb022e` | `.cu`: `376df2668d34adb1a9450682a56943ff24361c52ab95ec3417d1ed6880616be2` | `shard_manifest`: `aaccbb2ac033cc3b48547d551f6d1daa9ed6521a5e0704b6844fd67fbc8d7862` | `cloud_receipt`: `adcfc201955558e5002dd01d786c0da7387843b5bdb021b81f7092dc7cfb9f26` | `reap`: `27e3d05368a16a16a4498d9cc04038e8dba4860fef69278c305a5a78be79b5ba`.
- `atlas` witnesses: `core_hit7_el8swap_full39.json` (`f37ad627f3c4756f9c8a1eb0d8910117c4a4374fd8288e5e74930e26d6b7f794`), `hit7_p5a_exact_fraction_cert.json` (`2e95993fea1997c539e3c68f3964586c90e9b0558f3bd2b10a97a6bb07cba09f`), `hit7_4class_39r_sfs_collisions.json` (`c5f671e488310b077c165ab87713626ef2a9a867cbfb71f866767caed8d41832`), `hit7_shifted_armc_39r_sfs_collisions.json` (`2c4330fe477e3552085314017be4f568ecbecd8e5684921838c957c3bfe49978`), `hit7_16stream_std_iv_witnesses.json` (`9154b19d5d43a40996b091b799be50ed58c316f9dacd4aaf8d1acf2ef60d3d14`, std-IV `H0` Step-17 only).
### Table 8.3A-D: Self-Contained `B_PRE` (`v14`, Zero Off-Packet Delegation; `H5`)
All preprocessing bounds below are derived directly from `collision-gates-v3` (`hashsmash-operation-gate-caps-v7.json`, `addressed_memory_caps`) and exhibited source (`appC_v3.c`), with **no delegation** to off-packet `3b934ddb`, `edcab82f`, or `c2d030e4` as a proof premise.
#### Table 8.3A — `appC_v3_verify()` AST Worst-Case Bound (`CAP_DISC_STEPS = 2^50`, `10,505` Executed Steps)
Region: `appC_v3.su = 776 B` stack + `adv[62] = 248 B` + static const tables `275 B` = `1,299 B` (fits `ab=6`, `M=64` 256-bit words = `2,048 B`). Conservative headline uses **`ab=10`** (`M=1,024` words = `32,768 B`, `25x` oversized): `load_unsigned`/`load_signed = 1,585,338 g`, `store = 3,176,587 g`, plus extra `IDX_EA = add32(154)+vlshift32(489) = 643 g`/access, variable shifts on constant rotates, `call_overhead(192)+return(192)` on every helper/function call, and `static_init = 200` stores (covering all `155` static/local slots + `45` spare). Every loop has a static/program-enforced cap independent of `adv[]` (`1 + 144 + 10,296 + 48 + 16 = 10,505 << 2^50`).
|Component|Steps|Loads|Stores|Tight `ab=6` (g)|Conservative `ab=10` (g)|
|-|--:|--:|--:|--:|--:|
|`static_init` (62 adv + 93 tables/locals, padded to 200)|0|0|200|44,854,000|635,446,000|
|`appc_verify_core` (19 `adv[]` loads, 14 short-circuit `br_if`)|1|20|1|2,489,405|34,933,565|
|`appc_verify_o18_targets` (18x8 + 10,296 pairs, 11 `br_if`/j)|10,440|32,232|10,584|5,977,824,651|84,759,971,211|
|`appc_derive_verify_f0_48` (`<=48` outer, `<=5` odom, 1,128 pairs, 47 Gray)|48|3,838|576|560,292,128|7,920,558,368|
|`appc_verify_r26_classes` (16 outer, 120 pairs, `r26_tier`)|16|200|16|26,056,100|368,215,460|
|`appC_v3_verify` wrapper (`n_words`/bytes guard + `*steps_out`)|0|0|1|225,548|3,178,508|
|`call_overhead + return` (5 top-level functions)|0|0|0|1,920|1,920|
|**Total Table 8.3A**|**10,505**|**36,290**|**11,378**|**6,611,743,752** (`2^32.62`)|**93,722,305,032** (`2^36.45`)|
Note: `8.3A` (`2^36.45 g`) is `2^33.55x` below `2^70` and `2^51.15x` below `8.3D`; it is covered inside `8.3D` (not double-counted). Adding `8.3A` on top leaves `preprocessing_log2` and `@4g`/`@6g` `time_log2` unchanged at all 12 dp.
#### Table 8.3B — `found_output_serial` Exact 6-Row Word-RAM Caps
Replaces the former off-packet `3,483,328 g` lump sum (`+442,368 g`, `0` effect at 12 dp); conservatively upper-bounds `store_u256_be` (`appA_v17.c:L1304`, `proof.md:L1662`, which uses fixed shifts + byte stores, strictly cheaper than `variable-logical-shift256`) at the 6 published `old_word_ram_primitive_caps` prices:
|Primitive (`old_word_ram_primitive_caps`)|Count|Cap (g)|Gates|
|-|--:|--:|--:|
|`add-mod-2^256`|256|1,274|326,144|
|`unsigned-order256`|256|1,021|261,376|
|`variable-logical-shift256`|448|6,137|2,749,376|
|`and256`|512|256|131,072|
|`or256`|256|256|65,536|
|`conditional-branch256`|256|1,532|392,192|
|**Total Table 8.3B**|||**3,925,696**|
#### Table 8.3C — Factored `O=18` Search + Step 18..38 Exact `Fraction` DP (`<= 2^60`)
|Factor|Bound Formula|Gates|Share of `2^60`|
|-|-|--:|--:|
|8.3C.1 Delta screening (`O=18` octet search)|`2^38` (`64x` full `u32` space) `x 2^20 g`|288,230,376,151,711,744|25.0000%|
|8.3C.2 `144` target Step 18..38 exact `Fraction` DPs|`144 x 2^24` states `x 2^26 g/state`|162,129,586,585,337,856|14.0625%|
|8.3C.3 `48` `F0` coset Gray-product + `S3b` GF(2)|`48 x 2^24` ops `x 2^24 g/op`|13,510,798,882,111,488|1.1719%|
|8.3C.4 `16` `R26` classes exhaustive `w11` fiber count|`16 x 2^32` evals `x 2^20 g/eval`|72,057,594,037,927,936|6.2500%|
|**Factored sum**|(actual `minimal_dfa_max_states=8`, `n_jdp=220`)|**535,928,355,657,089,024**|**46.4844%**|
|**Booked Table 8.3C budget**|`2^60` (strictly dominates factored sum by `616,993,148,949,757,952 g`)|**1,152,921,504,606,846,976**|**100.0000%**|
#### Table 8.3D — Core Offline Discovery Reserve (Explicitly Disclosed under `H5`)
- **Reserve:** `233,489,716,147,583,165,325,687,552 g` (`2^87.593489 g`, `1.1423%` of `B_tot(@4g)`).
- **Disclosure (`H5`):** Analytical envelope: `<= 2^60` candidate 44-word differential-trail evaluations `x 2^27` gates/eval `= 2^87 = 154,742,504,910,672,534,362,390,528 g`, plus `+78,747,211,236,910,630,963,297,024 g` explicit safety margin `= 233,489,716,147,583,165,325,687,552 g` (`2^87.593489 g`). This explicitly disclosed conservative reserve covers the unexhibited offline discovery of the 44-word `Hit7_EL8SWAP` core (and dominates `appC_v3_verify()` Table 8.3A by `>2^51x`); it does **not** delegate proof validity to off-packet submissions as a premise.
#### Table 8.3 Summary (`100`-digit `Decimal ROUND_CEILING`, `D_39 = 59,073`)
- **`B_PRE_new` (= 8.3B + 8.3C + 8.3D, 8.3A inside 8.3D):** **`233,489,717,300,504,669,936,460,224 g`** (`1.1423%` of `B_tot(@4g)`; `preprocessing_log2 = 71.743278223182`)
- **`B_PRE_new + 8.3A(ab=10)` (additive check):** `233,489,717,300,504,763,658,765,256 g` (`preprocessing_log2 = 71.743278223182`)
- **`@4g` `B_tot` / `time_log2`:** `20,440,240,231,778,429,974,063,698,145` / **`78.195187548956`** (additive: `78.195187548956`; delta vs `edcab82f`: `-0.104259967892`)
- **`@6g` `B_tot` / `time_log2`:** `20,859,599,470,530,523,259,358,953,520` / **`78.224486853392`** (additive: `78.224486853392`; delta vs `edcab82f`: `-0.074960663456`)
## 3. Ripple, `WI_s01`, `L5` ME-LP, `R26`/`UNIQ64`/`T2=T3=0`, Hygiene & Parity
- **20 active `u1_ripple_inc_w*` (`appB_v3.c`):** `w={6,7,13..17,19,22,23,25..34}` (`w35` `K=0`; `w36` `K=1` only in unreachable `appB_v3_selftest`); straight-line carry (`1g` WE toggle + `1g` `je`, `0` `cmp`/`switch`/back-jumps in `appB.o`, `0` raw `CNT_*`, `sum_w=1,686`, `sum_pop_init=783`, `CAP_INIT_U64` `appA_v17.c:L297,L1298-1300`: `init=(1ULL<<w)-(CAP+1ULL)`). `T_FIXED(@4g)=64*NR(67,133)=4,296,512 + FO(1,282: add256+uorder256_lt+ctrl/SW) + sum_w(1,686) + S2AB(98: partial aborting s2_run) + RES(2,048) + 2*sum_pop(1,566) + 66*4(264) = 4,303,456` (`@6g: +783+132=4,304,371`). `S3b_C2..C6` row caps are `+1,152` (`48*24` post-`S3B_OV` overshoot) above `W49` `CAP_S3B_C2..C6`; `S2_build_rk0_v3` row cap is `312,110,890` (`+1` above `W49` `312,110,889`).
- **`WI_s01` Terminal-Exit Proof:** `18` mutually-exclusive leaf counters (`21` sites, `sum_exit_caps=35,511,353,450`, `max_s2_wi_hard_bit_bound=141,948,491,072`, cap ratio `0.250171`, observed W49 `ex/bound` in `[0.249996,0.250001]`, `ex/exp=0.999993`); `every_non_aborting_arm_counted=true` (1 terminal ripple inc/call). See Table 3 below.
- **`L5` ME-LP (`n_8f_ne+n_8f_eq+n_6f_ne+n_6f_eq<=CAP_S2_PAIR=1,471,711,863`):** AST marginals `1247/1231/753/745 g` (`1251/1235/757/749 g` incl. `+4g` `@4g` cap inc): `8f_ne` (`416,269,810`), `8f_eq` (`468,412,313`), `6f_ne` (`276,260,920`), `6f_eq` (`310,768,820`, below `CAP_S2_6F_EQ=310,863,991`), sum=`1,471,711,863`. Hoisted `S2_ab1` & `S2_build_sc_sh` (`0` unbilled); `compress39_ver_reg` uses `7` add32s/round (`g_c39_exact=70,374>67,133`, `S3_TV=182,062g` conservative); `S3_f8_and_f11=2,846g` (`2,842+4g` `@4g`; `CFG_WE3` macro `appA_v17.c:L383` executes only on `_tr!=0` `L524-L525`). See Table 4 below.
- **`R26` 16-Class Step-26 DP & `T2=T3=0` Proof (`H3`):** `T1_a,b: 2x9,830,400=19,660,800` (wt `1/1`), `C1_a,b: 2x8,388,608=16,777,216` (`64/75`), `C2_a,c,d,e: 4x5,652,480` + `C2_b,f: 2x5,636,096 = 33,882,112` (`23/40`, `43/75`), `C0_a..f: 6x4,194,304=25,165,824` (`32/75`); total = **`95,485,952 / 2^32`** (`2^-5.491215`, verified in `appC_v3` & `verify_hit7_tail_o18.py`). Enumerating all `l12 in [0,4096)` with `b6=1` and `tier((CW11-(0x4A166000|l12))&M)!=0` crossed with `(b15,b19,b21,b22,b31)` proves all **`4,096` `b6=1` leaves** partition as **`{T1:1536, T4:1536, T5:1024}`** (`96:96:64` ratio, **`T2=T3=0` identically**).
- **`UNIQ64` Exact Tail & `H7` Overlap Model (`H3`,`H7`):** Exact zero-MC `Fraction` DP over unmodified FIPS-180-4 Steps 18..38 yields `64` unique rationals across `144` `O=18` targets (`TAU_O18=-67.736238212044` at `0xf7fffbf0`, `P_MAX_O18=-67.700293052095` at `0xf7e00c8c`, `delta=0` ref `43908997970958825/2^123=-67.714633870108`). Transfer of these exact conditional DP probabilities to uniform random online CVs is heuristic `H3`. Pairwise distinct-CV target overlap is bounded by `ov_exact(B)=C(B,2)*2^(P_MAX_O18-32)`, giving `ov_exact(41,129)=8.212529835650e-22=2^-70.044591380849<2^-70` (`B_max=41,769`); the uniform `2^-32` state-collision assumption is explicitly disclosed under `H7`.
- **Hygiene, Caching & Parity (`H2`):** `ONLINE_P4` `ternary=or_eq=goto=array_bracket=var_shift=s3b_core_volatile=0`, `nm -u=[U independent_uniform_random256]`, `0` warnings, `ci_nodes=420` (`unique=400`, `graph=418`, `edges=1232`, `cycles=0`, `0` indirect jumps, `0` indirect calls in `appA`/`appC`; `3` indirect calls strictly inside unreachable `appB_v3_selftest` `L254-256`). Stage-2 uses **4-plane `W_9`**, **10-stream `S_C+`**, and **`rA0_6 v5` caching** (`sc_exact_table.json`), checked with **`ASan+UBSan` (`-Wall -Wextra -Werror`, `0` errors/aborts)**; `k=3` `{y0,y3,y4}` 8-bucket S3b (`s15_yb_core_0..7`, `24` live branches per `(y1,y2)` sub-coset, `max_p0=448`, `mean=414.0`, `LP=261,493,595,976 g`/`524,783,616` cosets). **Parity CSV SHA-256s:** `parity_appA.csv` (`fa3bd5e040f5e66d3e087c58cc0c5b0f857642c93de8e690c684668648c3dc2a`) vs `parity_gpu.csv` (`d84295a2756e89af8370c0859e28f71b32eae78264c3da0f17ebe9b4031fa52f`): **`233` diffs across 72 common cols** (mid-CV early-exit `if (CV_CUR.done) return 0;` at `appA_v17.c:L1277` ON in `appA` vs OFF on GPU; seed 5 `w_t1` GPU `80.480000` vs `appA` `79.906667`, GPU strictly conservative). With mid-CV disabled on `appA`, `p1024_nomidcv_a.csv` (`b3a4eb3ef5b312bb00846e60e445a7547ab62932441d347663247c6e6ebf9940`) == `p1024_g2.csv` (`022d1ab9d8b41803fd877264d96a3916de5b68149cc6b29fe7bf0c97141de581`): **`0` diffs across 72 common cols, seeds 2..5**.
## 4. `71`-Row Strict `@4g` AST Ledger (`58` `gate-ledger.json` Components, `T_FIXED=4,303,456`; `@6g=4,304,371`)
id|cap|g|gates
S0_compress39_and_prep|340000|85730|29148200000
S1_fast_u128_8blk|340000|43983|14954220000
S1_slw_fallback|69180|12805|885849900
Push_pair_11ad18|5465946|7529|41153107434
Roll_bp_limbs|128119|434|55603646
Flush_batch_overhead|42707|7548|322352436
S3b_lane_gray24_disp|10932992|813|8888522496
S3b_h_cap_inc|21865984|4|87463936
S3b_coset_P0_ok_LP_kf|524783616|498.288415|261493595976
S3b_resume_disp_9if|115049301|49|5637415749
S3b_C2_clause_2gif|3148427245|23|72413826635
S3b_C3_clause_2gif|1574264017|37|58247768629
S3b_C4_clause_2gif|787164520|36|28337922720
S3b_C5_clause_2gif|393736797|27|10630893519
S3b_C6_clause_2gif|131232021|12|1574784252
RU5_phase1_and_cb|131214912|257|33722232384
RU5_phase2_at_D19|8220065|83|682265395
D19_pre_f9|8220064|627|5153980128
F9_ok_load_cv_slot_df32|3867343|9889|38244154927
CLAW_setup_cw2_sh|3867343|3460|13381006780
CLAW_outer_mask_loops|3867343|13796|53353864028
CLAW_inner_match_sc_sh|422757939|596|251963731644
S2_build_sc_sh_8f_16xCL|61877488|166|10271663008
S2_build_sc_sh_6f_8xCL|30938744|159|4919260296
S2_sc_sh_cap_inc|422757939|4|1691031756
S2_build_rk0_v3|312110890|76|23720427640
S2_build_u8_pure_2xCL|7734686|241|1864059326
S2_build_u6_pure_2xCL|7734686|145|1121529470
S2_build_z8_pure|60488488|306|18509477328
S2_build_uz8_pure_leZ8|60488488|240|14517237120
S2_build_z6_pure|18457082|174|3211532268
S2_build_uz6_pure_leZ6|18457082|168|3100789776
S2_eval_8f_ne_a0|416269810|1197|498274962570
S2_eval_8f_eq_a0|468412313|1181|553194941653
S2_eval_6f_ne_a0|276260920|691|190896295720
S2_eval_6f_eq_a0|310768820|683|212255104060
S2_ab1_8f_ne|416263970|481|200222969570
S2_ab1_8f_eq|364389942|465|169441323030
S2_ab1_6f_ne|276260089|267|73761443763
S2_ab1_6f_eq|241833276|259|62634818484
S2_fb1_zp2_extra|261598116|39|10202326524
S2_run_entry_keys_8f|884682123|54|47772834642
S2_run_entry_keys_6f|587029740|66|38743962840
S2_run_pair_loop|1471711863|10|14717118630
S2_run_p1_dr_fb|87666685|58|5084667730
S2_pair_cap_inc|1471711863|4|5886847452
WI_E_s01|8870262372|14|124183673208
WI_E_s3_01d|1667950443|24|40030810632
WI_E_s3_01n|1667948421|26|43366658946
WI_E_s3_23d|1663741436|26|43257277336
WI_E_s3_23h|4989782146|28|139713900088
WI_E_s3_m4|3335082073|26|86712133898
WI_E_s4_b1|3329327124|37|123185103588
WI_E_s4_b0|3328893154|40|133155726160
WI_E_s5_b1|1664668379|53|88227424087
WI_E_s5_b0|1664464310|57|94874465670
WI_E_s6_b1|832348309|73|60761426557
WI_E_s6_b0|832233954|79|65746482366
WI_E_s7_b1|416184227|90|37456580430
WI_E_s7_b0|416131590|96|39948632640
WI_E_s8_b1|208096519|109|22682520571
WI_E_s8_b0|208074597|115|23928578655
WI_E_f10c_b1|208100245|374|77829491630
WI_E_f10c_b0|208064151|380|79064377380
S3_f10_hit_kap_chk|103967820|660|68618761200
S3_kap_setup|69302972|264|18295984608
S3_l0_0_14_sel8|216531028|295|63876653260
S3_node_15_31_sel1|197094809|183|36068350047
S3_f8_and_f11|404585|2846|1151448910
S3_tier_hits_G145|41129|17628|725022012
S3_TV_full39_r18|35|182062|6372170
T_FIXED|66|init+fo+ab+res|`4296512(64*67133)+6944(1282+1686+98+2048+1566+264)=4303456`
**`B_win`**|`@4g`|**`4609221546775`**|`@6g:4704878670750 (T_FIXED=4304371,tl2=78.224486853392)`
## 5. RAM, `W49` `16`-Shard Panel (`df=4,095`, `16/16 cold2`), `t_sf` & `p_win_net`
- **RAM (`gcc -Os -fno-jump-tables + ld -r`):** `.note=32+.text=729,336+.ro=984+.eh_frame=23,308+.data=0+.rel.ro=176+.bss=7,840+cc_stack=2,008` (`12` fns, max `800B`) `+advice=248` = **`763,932/1,048,576 B`** (`284,644 B` free; `740,624 B` w/o `.eh_frame`).
- **`W49` (`5x NVIDIA L4 + 11x Tesla T4`, `16/16 cold2 H1==H2`, `0 B` spill, `shard_manifest=aaccbb2ac033cc3b48547d551f6d1daa9ed6521a5e0704b6844fd67fbc8d7862`):** `n=4,096 x 340,000 = 1,392,640,000` CVs (seeds `50001..54096`), `dupes=missing=NaN=aborts=g2=g3=tv_hit=0`, `Z_WT=0.00729613+/-6.3e-7` vs `S_C=0.00739944`. `W_T1`: `mean=27917.047216796875`, `sd=147.667883679822`, `fano=0.781092774646`. **Epistemic vs algorithmic & provenance:** `alpha=0.001` (`Bonf 0.001/66` cap tail) and `delta=0.01` (`MP-EB`) are epistemic panel confidence levels, separate from algorithmic coin `p_win_net=0.390005000000` (`paired-common-v3.md`). W49 (`1h53m48s` across `5x L4 + 11x T4`) is participant GPU execution, infeasible in the 20s CPU Python sandbox (`lane-evaluability-v1.md`); `SH16` + hash registry is the reproducible summary layer checked in `verify_r39_hit7_ledger.py`.
shard|gpu|seeds(n=256)|w_mean|w_sd|h1==h2_sha8
s00|L4|50001..50256|27924.927656|151.982396|5738c8ef
s01|T4|50257..50512|27910.220365|143.308866|21e03f91
s02|T4|50513..50768|27912.981771|149.489790|88bd9dde
s03|T4|50769..51024|27913.355365|158.154014|49f569e8
s04|L4|51025..51280|27917.263542|145.418555|85480044
s05|L4|51281..51536|27911.589271|150.480254|19e7cc7d
s06|T4|51537..51792|27906.204271|135.796487|e590d77c
s07|T4|51793..52048|27928.836979|130.677175|13d6c4ce
s08|L4|52049..52304|27935.706667|151.715514|61dc4bc9
s09|L4|52305..52560|27933.069063|144.583687|22166b1a
s10|T4|52561..52816|27908.156042|155.029730|f71eb698
s11|T4|52817..53072|27930.857188|146.619035|f2b85bed
s12|T4|53073..53328|27902.348854|150.427348|ab780e5e
s13|T4|53329..53584|27919.369531|140.927558|eeee923f
s14|T4|53585..53840|27910.003802|158.609940|7a6e26fa
s15|T4|53841..54096|27907.865104|145.293773|90ada0a5
- **`MP-EB(n=4096,M=16,delta=0.01,B=41,129)`:** `lv = ln(2M/delta) = ln(3200) = 8.070906088788`; `W_LCB = mean - sd*sqrt(2*lv/n) - 7*B*lv/(3*(n-1))` = `27917.047216796875 - 9.270053095276 - 189.144328504703 = 27718.632835196896` (`floor=27718.632835`), pooled from the `16` shards above (`diff mean=1.4e-7, sd=5.4e-8`). Note: `prod_4096x340000_w49_summary.json` records the pre-bump key `mp_eb_m16_delta001_B40719` (`B=40,719`, `W_LCB_FLOOR=27720.518346`); the bumped conservative bound `B=41,129` (`G_WIN=4,383,983,349,339,385`, `0x000f9335aa3d14f9ULL`, `G145` joint `mean=35940.7949, sd=180.4195, max=36567<=41,129`) is verified directly in `verify_r39_hit7_ledger.py`.
- **`W49` `66` counters (`df=4,095`, `CAP_S3B_H1`: `ceil(2720049.968+15.5*1.04801176*1824.1534)=2,749,682`, `z=16.244266/15.500079`):**
CAP_CLAW:3826279.9/2527.9/3834738/3867343 z=16.24/15.50 | CAP_F10C_B0:205648227.2/148725.4/206169594/208064151 z=16.24/15.50
CAP_F10C_B1:205648134.4/150953.1/206197659/208100245 z=16.24/15.50 | CAP_F10_HIT:102823943.9/70417.6/103047722/103967820 z=16.24/15.50
CAP_F9_OK:3826279.9/2527.9/3834738/3867343 z=16.24/15.50 | CAP_FLUSH:42505.2/12.4020/42545/42707 z=16.27/15.53
CAP_G1:18785.8/134.1915/19280/20966 z=16.25/15.50 | CAP_G2:0/0/0/64 z=inf/inf
CAP_G3:0/0/0/64 z=inf/inf | CAP_G4:12353.0/108.6647/12725/14119 z=16.25/15.51
CAP_G5:4802.0/68.5286/5042/5916 z=16.26/15.51 | CAP_G_R18:1.0955/1.0316/6/35 z=32.87/31.36
CAP_PUSH:5440002.5/1597.0/5445101/5465946 z=16.24/15.50 | CAP_ROLL:127514.1/37.2040/127633/128119 z=16.26/15.51
CAP_S15_D19:8160020.1/3696.3/8173003/8220064 z=16.24/15.50 | CAP_S15_U5:130560311.8/40297.5/130686996/131214912 z=16.24/15.50
CAP_S1_SLW:65450.8/229.5522/66283/69180 z=16.25/15.50 | CAP_S2Y_E:8774412151.5/5900587.6/8794354038/8870262372 z=16.24/15.50
CAP_S2_6F_A1EQ:239078829.7/169565.0/239660399/241833276 z=16.24/15.50 | CAP_S2_6F_A1NE:273232842.9/186358.8/273863686/276260089 z=16.24/15.50
CAP_S2_6F_EQ:307389076.2/213917.5/308112874/310863991 z=16.24/15.50 | CAP_S2_6F_NE:273235032.0/186275.1/273866475/276260920 z=16.24/15.50
CAP_S2_8F_A1EQ:360311307.8/251082.7/361165548/364389942 z=16.24/15.50 | CAP_S2_8F_A1NE:411784228.5/275775.1/412711570/416263970 z=16.24/15.50
CAP_S2_8F_EQ:463263773.8/316946.6/464332327/468412313 z=16.24/15.50 | CAP_S2_8F_NE:411790927.9/275722.2/412717594/416269810 z=16.24/15.50
CAP_S2_DR_FB:85626815.8/125575.3/86126146/87666685 z=16.24/15.50 | CAP_S2_FB1:256882601.5/290289.4/257908572/261598116 z=16.24/15.50
CAP_S2_PAIR:1455678810.0/987002.7/1459029270/1471711863 z=16.24/15.50 | CAP_S2_RK0:307306796.9/295742.3/308476646/312110889 z=16.24/15.50
CAP_S2_SC_SH:418111950.3/286009.4/419051433/422757939 z=16.24/15.50 | CAP_S2_Z6:18241400.8/13277.4/18288813/18457082 z=16.24/15.50
CAP_S2_Z8:59816396.4/41374.2/59954000/60488488 z=16.24/15.50 | CAP_S3B_C2:3133441644.7/922450.1/3136496823/3148426093 z=16.24/15.50
CAP_S3B_C3:1566722684.8/464177.2/1568266634/1574262865 z=16.24/15.50 | CAP_S3B_C4:783361421.8/234049.7/784092536/787163368 z=16.24/15.50
CAP_S3B_C5:391808132.3/118658.6/392184839/393735645 z=16.24/15.50 | CAP_S3B_C6:130560144.2/41290.1/130694661/131230869 z=16.24/15.50
CAP_S3B_H0:2719961.1/1870.4/2727800/2750345 z=16.24/15.50 | CAP_S3B_H1:2720050.0/1824.2/2726355/2749682 z=16.24/15.50
CAP_S3B_H2:2720035.4/1857.8/2727480/2750214 z=16.24/15.50 | CAP_S3B_H3:2719969.9/1845.0/2726780/2749941 z=16.24/15.50
CAP_S3B_H4:2719999.3/1827.6/2726393/2749688 z=16.24/15.50 | CAP_S3B_H5:2720014.3/1857.5/2726713/2750189 z=16.24/15.50
CAP_S3B_H6:2720009.3/1855.1/2726394/2750144 z=16.24/15.50 | CAP_S3B_H7:2719970.9/1852.2/2726272/2750059 z=16.24/15.50
CAP_S3B_RES:114478708.8/35125.9/114590330/115049301 z=16.24/15.50 | CAP_S3E_01D:1645205374.3/1400197.8/1649937271/1667950443 z=16.24/15.50
CAP_S3E_01N:1645205216.6/1400083.0/1649890335/1667948421 z=16.24/15.50 | CAP_S3E_23D:1645199029.9/1141479.8/1649274084/1663741436 z=16.24/15.50
CAP_S3E_23H:4935609653.8/3334885.8/4946792083/4989782146 z=16.24/15.50 | CAP_S3E_M4:3290400468.7/2750621.9/3300318547/3335082073 z=16.24/15.50
CAP_S3_F8:376741.7/1714.0/382911/404585 z=16.24/15.50 | CAP_S3_KAP:68538779.0/47044.1/68687335/69302972 z=16.24/15.50
CAP_S3_L0:214140882.0/147138.6/214612625/216531028 z=16.24/15.50 | CAP_S3_NODE:194751340.6/144265.1/195253074/197094809 z=16.24/15.50
CAP_S4E_B0:3290405632.3/2369311.1/3299125229/3328893154 z=16.24/15.50 | CAP_S4E_B1:3290405496.2/2396034.9/3299086293/3329327124 z=16.24/15.50
CAP_S5E_B0:1645204369.6/1185651.5/1649646296/1664464310 z=16.24/15.50 | CAP_S5E_B1:1645204334.9/1198216.3/1649550633/1664668379 z=16.24/15.50
CAP_S6E_B0:822603348.2/592864.9/824784101/832233954 z=16.24/15.50 | CAP_S6E_B1:822604912.8/599808.3/824797664/832348309 z=16.24/15.50
CAP_S7E_B0:411299275.8/297479.6/412369924/416131590 z=16.24/15.50 | CAP_S7E_B1:411299579.9/300701.3/412367808/416184227 z=16.24/15.50
CAP_S8E_B0:205649339.5/149300.0/206194412/208074597 z=16.24/15.50 | CAP_S8E_B1:205649534.8/150637.5/206178493/208096519 z=16.24/15.50
- **`Bonf 0.001/66` (`df=4,095`):** `alpha=1.515152e-5`, `chi2_lo=3728.39222479`, `sd_fac=1.04801176`, `min(z_dir)=16.244182`, `min(z_eff)=15.500000` (`CAP_S2Y_E`). `65*G*exp(-z_eff^2/2)=1.928224e-35`. Simpson `t_sf(4095,16.244182,b=t+20,n=400)=7.480853e-58`, `65*G*t_sf=2.131736e-40`, `66*G*t_sf=2.164532e-40`; predictive `z_pred=16.242199` gives `t_sf=7.711508e-58`, `65*G*t_sf_pred=2.197463e-40`, `66*G*t_sf_pred=2.231270e-40`.
- **`CAP_G_R18=35` Poisson (`max_s18=6`):** `@B_new/32768=1.255157`: `p=2.834438e-39`, `G*p=1.242613e-23`; `@35940.7949/32768=1.096826`: `p=2.577129e-41`, `G*p=1.129809e-25`; `@obs=1.095459`: `p=2.467263e-41`, `G*p=1.081644e-25`. Sum `<< 1e-6`.
- **Overlap & `p_win_net`:** `ov_exact(41,129)=8.212529835650e-22=2^-70.044591380849<2^-70`, `G*ov=3.600359405544e-6`, `p_win_net=0.390005000000>=0.390001`. `B_tot(@4g)=20440240231778429974063698145` (`78.195187548956`).
## 6. Heuristics (`H1..H7`), `gate-ledger.json` Structure & Prior-Art Lineage (`13` UUIDs)
- **H1:** Stage factorization; `Z_WT=0.00729613` vs `S_C=0.00739944` (`-1.40%`), **8/8 real 39R SFS witnesses** verified in `verify_hit7_tail_o18.py` (atlas `c5f671e4...`, `2c4330fe...`) vs `16` std-IV `H0` Step-17 witnesses (`9154b19d...`, NOT full 39R std-IV collisions); `G_WIN=4383983349339385`.
- **H2:** `4-plane W_9`, `10-stream S_C+`, `rA0_6 v5` caching, `8,192` S3 leaves (`4,096` `b6=1`, `0` misses), `ASan+UBSan` (`0` errors/aborts); `parity_appA.csv` (`fa3bd5e0...`) vs `parity_gpu.csv` (`d84295a2...`) `233` diffs (seed 5 `80.480000` vs `79.906667`, GPU conservative); `p1024_nomidcv_a.csv` (`b3a4eb3e...`) == `p1024_g2.csv` (`022d1ab9...`) `0` diffs across 72 cols (seeds 2..5).
- **H3:** `T2/T3=0` on all `4,096` `b6=1` leaves (`{1:1536,4:1536,5:1024}`); `W_T1` weights `{T1,T4,T5}`, `R26=95,485,952/2^32`, `UNIQ64` exact DP transfer.
- **H4:** `W49` `16` shards (`n=4,096`, `5x L4+11x T4`, `16/16 cold2 H1==H2`, `0 B` spill, `shard_manifest=aaccbb2a...`, participant GPU run not Docker-re-executed), `MP-EB(M=16,delta=0.01,B=41,129)` -> `W_LCB_FLOOR=27718.632835` (pre-bump JSON key `B40719` vs bumped `B=41,129` verified in `verify_r39_hit7_ledger.py`).
- **H5:** Self-contained Table 8.3A-D (`0` off-packet delegation): `8.3A` (`appC_v3` `ab=10=93,722,305,032 g` inside `8.3D`, tight `ab=6=6,611,743,752 g`), `8.3B` (`3,925,696 g` 6 exact `old_word_ram_primitive_caps` rows), `8.3C` (`535,928,355,657,089,024<=2^60`), `8.3D` (`233,489,716,147,583,165,325,687,552 g` conservative discovery reserve); `B_PRE_new=233,489,717,300,504,669,936,460,224` (`71.743278223182`).
- **H6:** `66` ripple caps (`20` widths `<=34`, `0` cmp/switch/back-jumps, `0` indirect jumps, `0` indirect calls in `appA`/`appC`, `3` unreachable selftest calls in `appB_v3_selftest` `L254-256`, `0` raw `CNT_*`), `WI_s01` `18` leaf counters (`21` sites), `L5` ME-LP, `df=4,095 Bonf 0.001/66` (`min z_eff=15.5`, `66*G*t_sf=2.164532e-40`), `R18=35` Pois, `@4g=78.195187548956`, `@6g=78.224486853392`.
- **H7:** `B=41,129<B_max=41,769`; `C(B,2)*2^(P_MAX_O18-32)=2^-70.044591380849<2^-70`; generic `2^128/D_39=112.149788739907`.
- **`gate-ledger.json`:** `58` direct components (`<=64` cap) partitioning all `71` AST rows + `T_FIXED_res_4g` (`6,944`, since `64*67,133` is in `target_compressions`) + `exit_output_serial` (`4,546`) + 3 `B_PRE` rows (`b_pre_core_discovery_reserve`, `found_output_serial_6rows`, `b_pre_o18_search_2p60`).
- **Prior-Art Lineage (`dependencies.json`, NOT proof premises):** edcab82f,3b934ddb,fb964b9d,84018dea,4548604a,ea13f109,9ddc04aa,376af958,62651474,586ab846,91f76fda,ef0e26f8,e4d076e9 (`c2d030e4` excluded).
## 7. Exact Extracted Tables (`appA_v17.c`, `w17_ast_ledger.json`, `unified.o` `.ci`)
### Table 1: Exact 66 Enforced Ripple Counters (`sum_w=1,686`, `sum_pop_init=783`, `20` active widths `<=34`, `77` direct + `8` `YB_HINC_` = `85` sites)
|name|W|CAP|init_hex|pop|dir|sites|
|-|--:|--:|-|--:|--:|--:|
|`CLAW`|22|3,867,343|`0x04fd30`|10|1|1|
|`F10C_B0`|28|208,064,151|`0x3993168`|12|1|1|
|`F10C_B1`|28|208,100,245|`0x398a46a`|12|1|1|
|`F10_HIT`|27|103,967,820|`0x1cd93b3`|15|2|2|
|`F9_OK`|22|3,867,343|`0x04fd30`|10|1|1|
|`FLUSH`|16|42,707|`0x592c`|7|1|1|
|`G1`|15|20,966|`0x2e19`|7|1|1|
|`G2`|7|64|`0x3f`|6|1|1|
|`G3`|7|64|`0x3f`|6|1|1|
|`G4`|14|14,119|`0x08d8`|5|1|1|
|`G5`|13|5,916|`0x08e3`|6|1|1|
|`G_R18`|6|35|`0x1c`|3|1|1|
|`PUSH`|23|5,465,946|`0x2c98a5`|10|1|1|
|`ROLL`|17|128,119|`0x00b88`|5|1|1|
|`S15_D19`|23|8,220,064|`0x02925f`|10|1|1|
|`S15_U5`|27|131,214,912|`0x02dd1bf`|15|1|1|
|`S1_SLW`|17|69,180|`0x0f1c3`|9|1|1|
|`S2Y_E`|34|8,870,262,372|`0x1ef4a899b`|19|1|1|
|`S2_6F_A1EQ`|29|241,833,276|`0x1195eac3`|15|1|1|
|`S2_6F_A1NE`|29|276,260,089|`0x0f889b06`|13|1|1|
|`S2_6F_EQ`|29|310,863,991|`0x0d789788`|14|1|1|
|`S2_6F_NE`|29|276,260,920|`0x0f8897c7`|16|1|1|
|`S2_8F_A1EQ`|29|364,389,942|`0x0a47d9c9`|15|1|1|
|`S2_8F_A1NE`|29|416,263,970|`0x073050dd`|13|1|1|
|`S2_8F_EQ`|29|468,412,313|`0x04149866`|10|1|1|
|`S2_8F_NE`|29|416,269,810|`0x07303a0d`|12|1|1|
|`S2_DR_FB`|27|87,666,685|`0x2c65002`|8|2|2|
|`S2_FB1`|29|261,598,116|`0x1068545b`|12|2|2|
|`S2_PAIR`|31|1,471,711,863|`0x28477588`|13|2|2|
|`S2_RK0`|29|312,110,889|`0x0d6590d6`|14|4|4|
|`S2_SC_SH`|29|422,757,939|`0x06cd39cc`|15|2|2|
|`S2_Z6`|25|18,457,082|`0x0e65e05`|12|1|1|
|`S2_Z8`|26|60,488,488|`0x06504d7`|11|1|1|
|`S3B_C2`|32|3,148,426,093|`0x4456d492`|13|1|1|
|`S3B_C3`|31|1,574,262,865|`0x222aa7ae`|15|1|1|
|`S3B_C4`|30|787,163,368|`0x1114d717`|14|1|1|
|`S3B_C5`|29|393,735,645|`0x08881222`|7|1|1|
|`S3B_C6`|27|131,230,869|`0x02d936a`|12|1|1|
|`S3B_H0`|22|2,750,345|`0x160876`|9|1|2|
|`S3B_H1`|22|2,749,682|`0x160b0d`|9|1|2|
|`S3B_H2`|22|2,750,214|`0x1608f9`|10|1|2|
|`S3B_H3`|22|2,749,941|`0x160a0a`|7|1|2|
|`S3B_H4`|22|2,749,688|`0x160b07`|9|1|2|
|`S3B_H5`|22|2,750,189|`0x160912`|7|1|2|
|`S3B_H6`|22|2,750,144|`0x16093f`|11|1|2|
|`S3B_H7`|22|2,750,059|`0x160994`|8|1|2|
|`S3B_RES`|27|115,049,301|`0x1247caa`|12|1|1|
|`S3E_01D`|31|1,667,950,443|`0x1c951894`|12|1|1|
|`S3E_01N`|31|1,667,948,421|`0x1c95207a`|13|2|2|
|`S3E_23D`|31|1,663,741,436|`0x1cd55203`|13|1|1|
|`S3E_23H`|33|4,989,782,146|`0x0d695f77d`|22|3|3|
|`S3E_M4`|32|3,335,082,073|`0x3936afa6`|18|1|1|
|`S3_F8`|19|404,585|`0x1d396`|10|1|1|
|`S3_KAP`|27|69,302,972|`0x3de8543`|14|1|1|
|`S3_L0`|28|216,531,028|`0x317ffab`|19|1|1|
|`S3_NODE`|28|197,094,809|`0x4409266`|9|1|1|
|`S4E_B0`|32|3,328,893,154|`0x39951f1d`|17|1|1|
|`S4E_B1`|32|3,329,327,124|`0x398e7feb`|21|1|1|
|`S5E_B0`|31|1,664,464,310|`0x1cca4a49`|13|1|1|
|`S5E_B1`|31|1,664,668,379|`0x1cc72d24`|14|1|1|
|`S6E_B0`|30|832,233,954|`0x0e651e1d`|15|1|1|
|`S6E_B1`|30|832,348,309|`0x0e635f6a`|17|1|1|
|`S7E_B0`|29|416,131,590|`0x073255f9`|16|1|1|
|`S7E_B1`|29|416,184,227|`0x0731885c`|12|1|1|
|`S8E_B0`|28|208,074,597|`0x399089a`|11|1|1|
|`S8E_B1`|28|208,096,519|`0x398b2f8`|14|1|1|
|**TOTAL (66)**|**1,686**|—|`20w:[6,7,13,14,15,16,17,19,22,23,25,26,27,28,29,30,31,32,33,34]`|**783**|**77**|**85**|
### Table 4.2A: `appA_v17.c` Callees with `K_f >= 2` (`unified.o` `.ci` in-degree, `cycles=0`, `0` indirect jumps; `0` indirect calls in `appA`/`appC`)
|Symbol (`appA.ci`)|`su` (B)|`K_f` (uniq callers)|raw edges|Note|
|-|--:|--:|--:|-|
|`stage3_check_y`|224|64|64|verified|
|`s2_build_rk0_v3`|8|2|4|verified|
|`wb_m1_0_0000`|192|2|4|verified|
|`wb_m1_0_0001`|192|2|4||
|`wb_m1_0_0010`|192|2|4||
|`wb_m1_0_0011`|192|2|4||
|`wb_m1_0_0100`|192|2|4||
|`wb_m1_0_0101`|192|2|4||
|`wb_m1_0_0110`|192|2|4||
|`wb_m1_0_0111`|192|2|4||
|`wb_m1_0_1000`|192|2|4||
|`wb_m1_0_1001`|192|2|4||
|`wb_m1_0_1010`|192|2|4||
|`wb_m1_0_1011`|192|2|4||
|`wb_m1_0_1100`|192|2|4||
|`wb_m1_0_1101`|192|2|4||
|`wb_m1_0_1110`|192|2|4||
|`wb_m1_0_1111`|192|2|4||
|`wb_m1_1_0000`|192|2|4||
|`wb_m1_1_0001`|192|2|4||
|`wb_m1_1_0010`|192|2|4||
|`wb_m1_1_0011`|192|2|4||
|`wb_m1_1_0100`|192|2|4||
|`wb_m1_1_0101`|192|2|4||
|`wb_m1_1_0110`|192|2|4||
|`wb_m1_1_0111`|192|2|4||
|`wb_m1_1_1000`|192|2|4||
|`wb_m1_1_1001`|192|2|4||
|`wb_m1_1_1010`|192|2|4||
|`wb_m1_1_1011`|192|2|4||
|`wb_m1_1_1100`|192|2|4||
|`wb_m1_1_1101`|192|2|4||
|`wb_m1_1_1110`|192|2|4||
|`wb_m1_1_1111`|192|2|4||
`appA` `K_f>=2` count: `34`.
### Table 4.2C: Single-Caller (`K_f = 1`) Callees & `appB`/`appC` Ripple Helpers (`0` indirect jumps,static `HTC_TRY_{8F,6F}_J(0..17)`)
- `appA` `K_f=1` callees (`334`): `compress39_ver_reg`(56B),`ev6_p1t_00`(8B),`ev6_p1t_01`(8B),`ev6_p1t_10`(8B),`ev6_p1t_11`(8B),`ev6_p1u_0000`(48B),`ev6_p1u_0001`(48B),`ev6_p1u_0010`(48B),`ev6_p1u_0011`(48B),`ev6_p1u_0100`(48B),`ev6_p1u_0101`(48B),`ev6_p1u_0110`(48B),`ev6_p1u_0111`(48B),`ev6_p1u_1000`(48B),`ev6_p1u_1001`(48B),`ev6_p1u_1010`(48B),`ev6_p1u_1011`(48B),`ev6_p1u_1100`(48B),`ev6_p1u_1101`(48B),`ev6_p1u_1110`(48B),`ev6_p1u_1111`(48B),`ev6_p2a_000`(8B),`ev6_p2a_001`(8B),`ev6_p2a_010`(8B),`ev6_p2a_011`(8B),`ev6_p2a_100`(8B),`ev6_p2a_101`(8B),`ev6_p2a_110`(8B),`ev6_p2a_111`(8B),`ev6_p3b_00`(8B),`ev6_p3b_01`(8B),`ev6_p3b_10`(8B),`ev6_p3b_11`(8B),`ev6f_a0_00000`(16B),`ev6f_a0_00001`(16B),`ev6f_a0_00010`(16B),`ev6f_a0_00011`(16B),`ev6f_a0_00100`(16B),`ev6f_a0_00101`(16B),`ev6f_a0_00110`(16B),`ev6f_a0_00111`(16B),`ev6f_a0_01000`(16B),`ev6f_a0_01001`(16B),`ev6f_a0_01010`(16B),`ev6f_a0_01011`(16B),`ev6f_a0_01100`(16B),`ev6f_a0_01101`(16B),`ev6f_a0_01110`(16B),`ev6f_a0_01111`(16B),`ev6f_a0_10000`(16B),`ev6f_a0_10001`(16B),`ev6f_a0_10010`(16B),`ev6f_a0_10011`(16B),`ev6f_a0_10100`(16B),`ev6f_a0_10101`(16B),`ev6f_a0_10110`(16B),`ev6f_a0_10111`(16B),`ev6f_a0_11000`(16B),`ev6f_a0_11001`(16B),`ev6f_a0_11010`(16B),`ev6f_a0_11011`(16B),`ev6f_a0_11100`(16B),`ev6f_a0_11101`(16B),`ev6f_a0_11110`(16B),`ev6f_a0_11111`(16B),`ev6f_a10_00000`(16B),`ev6f_a10_00001`(16B),`ev6f_a10_00010`(16B),`ev6f_a10_00011`(16B),`ev6f_a10_00100`(16B),`ev6f_a10_00101`(16B),`ev6f_a10_00110`(16B),`ev6f_a10_00111`(16B),`ev6f_a10_01000`(16B),`ev6f_a10_01001`(16B),`ev6f_a10_01010`(16B),`ev6f_a10_01011`(16B),`ev6f_a10_01100`(16B),`ev6f_a10_01101`(16B),`ev6f_a10_01110`(16B),`ev6f_a10_01111`(16B),`ev6f_a10_10000`(16B),`ev6f_a10_10001`(16B),`ev6f_a10_10010`(16B),`ev6f_a10_10011`(16B),`ev6f_a10_10100`(16B),`ev6f_a10_10101`(16B),`ev6f_a10_10110`(16B),`ev6f_a10_10111`(16B),`ev6f_a10_11000`(16B),`ev6f_a10_11001`(16B),`ev6f_a10_11010`(16B),`ev6f_a10_11011`(16B),`ev6f_a10_11100`(16B),`ev6f_a10_11101`(16B),`ev6f_a10_11110`(16B),`ev6f_a10_11111`(16B),`ev6f_a110_0000`(16B),`ev6f_a110_0001`(16B),`ev6f_a110_0010`(16B),`ev6f_a110_0011`(16B),`ev6f_a110_0100`(16B),`ev6f_a110_0101`(16B),`ev6f_a110_0110`(16B),`ev6f_a110_0111`(16B),`ev6f_a110_1000`(16B),`ev6f_a110_1001`(16B),`ev6f_a110_1010`(16B),`ev6f_a110_1011`(16B),`ev6f_a110_1100`(16B),`ev6f_a110_1101`(16B),`ev6f_a110_1110`(16B),`ev6f_a110_1111`(16B),`ev6f_a111_0000`(16B),`ev6f_a111_0001`(16B),`ev6f_a111_0010`(16B),`ev6f_a111_0011`(16B),`ev6f_a111_0100`(16B),`ev6f_a111_0101`(16B),`ev6f_a111_0110`(16B),`ev6f_a111_0111`(16B),`ev6f_a111_1000`(16B),`ev6f_a111_1001`(16B),`ev6f_a111_1010`(16B),`ev6f_a111_1011`(16B),`ev6f_a111_1100`(16B),`ev6f_a111_1101`(16B),`ev6f_a111_1110`(16B),`ev6f_a111_1111`(16B),`ev8_p1_0000`(40B),`ev8_p1_0001`(40B),`ev8_p1_0010`(40B),`ev8_p1_0011`(40B),`ev8_p1_0100`(40B),`ev8_p1_0101`(40B),`ev8_p1_0110`(40B),`ev8_p1_0111`(40B),`ev8_p1_1000`(40B),`ev8_p1_1001`(40B),`ev8_p1_1010`(40B),`ev8_p1_1011`(40B),`ev8_p1_1100`(48B),`ev8_p1_1101`(48B),`ev8_p1_1110`(48B),`ev8_p1_1111`(48B),`ev8_p2a_000`(8B),`ev8_p2a_001`(8B),`ev8_p2a_010`(8B),`ev8_p2a_011`(8B),`ev8_p2a_100`(8B),`ev8_p2a_101`(8B),`ev8_p2a_110`(8B),`ev8_p2a_111`(8B),`ev8_p2b_00`(8B),`ev8_p2b_01`(8B),`ev8_p2b_10`(8B),`ev8_p2b_11`(8B),`ev8_p3a_000`(8B),`ev8_p3a_001`(8B),`ev8_p3a_010`(8B),`ev8_p3a_011`(8B),`ev8_p3a_100`(8B),`ev8_p3a_101`(8B),`ev8_p3a_110`(8B),`ev8_p3a_111`(8B),`ev8_p3b_00`(8B),`ev8_p3b_01`(8B),`ev8_p3b_10`(8B),`ev8_p3b_11`(8B),`ev8_p4a_00`(8B),`ev8_p4a_01`(8B),`ev8_p4a_10`(8B),`ev8_p4a_11`(8B),`ev8_p4b_0`(8B),`ev8_p4b_1`(8B),`ev8f_a0_00000`(64B),`ev8f_a0_00001`(64B),`ev8f_a0_00010`(64B),`ev8f_a0_00011`(64B),`ev8f_a0_00100`(64B),`ev8f_a0_00101`(64B),`ev8f_a0_00110`(64B),`ev8f_a0_00111`(64B),`ev8f_a0_01000`(64B),`ev8f_a0_01001`(64B),`ev8f_a0_01010`(64B),`ev8f_a0_01011`(64B),`ev8f_a0_01100`(64B),`ev8f_a0_01101`(64B),`ev8f_a0_01110`(64B),`ev8f_a0_01111`(64B),`ev8f_a0_10000`(64B),`ev8f_a0_10001`(64B),`ev8f_a0_10010`(64B),`ev8f_a0_10011`(64B),`ev8f_a0_10100`(64B),`ev8f_a0_10101`(64B),`ev8f_a0_10110`(48B),`ev8f_a0_10111`(48B),`ev8f_a0_11000`(64B),`ev8f_a0_11001`(64B),`ev8f_a0_11010`(64B),`ev8f_a0_11011`(64B),`ev8f_a0_11100`(64B),`ev8f_a0_11101`(64B),`ev8f_a0_11110`(64B),`ev8f_a0_11111`(64B),`ev8f_a10_00000`(64B),`ev8f_a10_00001`(64B),`ev8f_a10_00010`(64B),`ev8f_a10_00011`(64B),`ev8f_a10_00100`(48B),`ev8f_a10_00101`(48B),`ev8f_a10_00110`(48B),`ev8f_a10_00111`(48B),`ev8f_a10_01000`(64B),`ev8f_a10_01001`(64B),`ev8f_a10_01010`(64B),`ev8f_a10_01011`(64B),`ev8f_a10_01100`(64B),`ev8f_a10_01101`(64B),`ev8f_a10_01110`(64B),`ev8f_a10_01111`(64B),`ev8f_a10_10000`(64B),`ev8f_a10_10001`(64B),`ev8f_a10_10010`(64B),`ev8f_a10_10011`(64B),`ev8f_a10_10100`(64B),`ev8f_a10_10101`(64B),`ev8f_a10_10110`(48B),`ev8f_a10_10111`(64B),`ev8f_a10_11000`(64B),`ev8f_a10_11001`(64B),`ev8f_a10_11010`(64B),`ev8f_a10_11011`(64B),`ev8f_a10_11100`(64B),`ev8f_a10_11101`(64B),`ev8f_a10_11110`(64B),`ev8f_a10_11111`(64B),`ev8f_a110_0000`(48B),`ev8f_a110_0001`(48B),`ev8f_a110_0010`(64B),`ev8f_a110_0011`(64B),`ev8f_a110_0100`(48B),`ev8f_a110_0101`(48B),`ev8f_a110_0110`(64B),`ev8f_a110_0111`(64B),`ev8f_a110_1000`(48B),`ev8f_a110_1001`(48B),`ev8f_a110_1010`(64B),`ev8f_a110_1011`(64B),`ev8f_a110_1100`(48B),`ev8f_a110_1101`(48B),`ev8f_a110_1110`(64B),`ev8f_a110_1111`(64B),`ev8f_a111_0000`(80B),`ev8f_a111_0001`(80B),`ev8f_a111_0010`(64B),`ev8f_a111_0011`(64B),`ev8f_a111_0100`(64B),`ev8f_a111_0101`(64B),`ev8f_a111_0110`(64B),`ev8f_a111_0111`(64B),`ev8f_a111_1000`(80B),`ev8f_a111_1001`(80B),`ev8f_a111_1010`(64B),`ev8f_a111_1011`(64B),`ev8f_a111_1100`(64B),`ev8f_a111_1101`(64B),`ev8f_a111_1110`(48B),`ev8f_a111_1111`(48B),`flush_batch_hit7`(176B),`handle_true_claw`(304B),`htc_exec_6f`(304B),`htc_exec_8f`(320B),`phase_P0a_init_hit7`(8B),`roll_bp_limbs`(16B),`run_r39_hit7_online_window`(192B),`s15_yb_core_0`(320B),`s15_yb_core_1`(336B),`s15_yb_core_2`(336B),`s15_yb_core_3`(336B),`s15_yb_core_4`(320B),`s15_yb_core_5`(336B),`s15_yb_core_6`(320B),`s15_yb_core_7`(352B),`s15_yb_dispatch_step`(32B),`s15_yb_hit_cb`(16B),`s1_v20_u128_8blk`(8B),`s2_build_cw2_sh`(8B),`s2_build_sc_sh`(8B),`s2_build_u6_pure`(8B),`s2_build_u8_pure`(8B),`s2_build_z6_pure`(8B),`s2_build_z8_pure`(8B),`s2_eval_f0_rA0_6f_v3`(128B),`s2_eval_f0_rA0_8f_v3`(160B),`s2_run_6f_nc.constprop.0`(112B),`s2_run_8f_nc`(112B),`store_u256_be`(8B),`store_u32_be`(8B),`test_verified_good_pair`(96B),`wb_m0_0_0000`(176B),`wb_m0_0_0001`(176B),`wb_m0_0_0010`(176B),`wb_m0_0_0011`(176B),`wb_m0_0_0100`(176B),`wb_m0_0_0101`(176B),`wb_m0_0_0110`(176B),`wb_m0_0_0111`(176B),`wb_m0_0_1000`(176B),`wb_m0_0_1001`(176B),`wb_m0_0_1010`(176B),`wb_m0_0_1011`(176B),`wb_m0_0_1100`(176B),`wb_m0_0_1101`(176B),`wb_m0_0_1110`(176B),`wb_m0_0_1111`(176B),`wb_m0_1_0000`(176B),`wb_m0_1_0001`(176B),`wb_m0_1_0010`(176B),`wb_m0_1_0011`(176B),`wb_m0_1_0100`(176B),`wb_m0_1_0101`(176B),`wb_m0_1_0110`(176B),`wb_m0_1_0111`(176B),`wb_m0_1_1000`(176B),`wb_m0_1_1001`(176B),`wb_m0_1_1010`(176B),`wb_m0_1_1011`(176B),`wb_m0_1_1100`(176B),`wb_m0_1_1101`(176B),`wb_m0_1_1110`(176B),`wb_m0_1_1111`(176B)
- `appB/appC` `K_f>=2` callees (`11`): `u1_ripple_inc_w29`(appB,8B,K=270,e=488),`u1_ripple_inc_w27`(appB,8B,K=77,e=262),`u1_ripple_inc_w31`(appB,8B,K=74,e=354),`u1_ripple_inc_w30`(appB,8B,K=72,e=288),`u1_ripple_inc_w32`(appB,8B,K=72,e=304),`u1_ripple_inc_w28`(appB,8B,K=65,e=196),`u1_ripple_inc_w34`(appB,8B,K=64,e=64),`u1_ripple_inc_w33`(appB,8B,K=32,e=32),`u1_ripple_inc_w22`(appB,8B,K=3,e=18),`u1_ripple_inc_w17`(appB,8B,K=2,e=2),`u1_ripple_inc_w23`(appB,8B,K=2,e=9)
- `appB/appC` `K_f=1` callees (`16`): `__indirect_call`(appB,0B),`ctz32_blsr32`(appB,96B),`ctz8_blsr8_21g`(appB,56B),`ref_ctz32`(appB,8B),`u1_ripple_inc`(appB,8B),`u1_ripple_inc_uncond`(appB,8B),`u1_ripple_inc_w13`(appB,8B),`u1_ripple_inc_w14`(appB,8B),`u1_ripple_inc_w15`(appB,8B),`u1_ripple_inc_w16`(appB,8B),`u1_ripple_inc_w19`(appB,8B),`u1_ripple_inc_w25`(appB,8B),`u1_ripple_inc_w26`(appB,8B),`u1_ripple_inc_w36`(appB,8B),`u1_ripple_inc_w6`(appB,8B),`u1_ripple_inc_w7`(appB,8B)
- `appB` `u1_ripple_inc_w*` emitted: `22` funcs (`w6(K=1,8B),w7(K=1,8B),w13(K=1,8B),w14(K=1,8B),w15(K=1,8B),w16(K=1,8B),w17(K=2,8B),w19(K=1,8B),w22(K=3,8B),w23(K=2,8B),w25(K=1,8B),w26(K=1,8B),w27(K=77,8B),w28(K=65,8B),w29(K=270,8B),w30(K=72,8B),w31(K=74,8B),w32(K=72,8B),w33(K=32,8B),w34(K=64,8B),w35(K=0,8B),w36(K=1,8B)`); `20` active widths `<=34` (`w35` `K=0`; `w36` `K=1` only from unreachable `appB_v3_selftest`),`0` `u1_ripple_inc_uncond_u64`,`0` `switch(width)`.
- Callgraph totals (`gcc -fcallgraph-info=su *.ci`): `raw_nodes=420`,`unique_nodes=400`,`graph_incl_extern=418`,`edges=1232`,`cycles=0`,`indirect_jumps=0`,`indirect_calls_appA_appC=0`,`indirect_calls_appB_selftest_only=3` (all inside unreachable `appB_v3_selftest`,L254-256),static `HTC_TRY_{8F,6F}_J(0..17)`=`18+18`. Pricing note: `Table 4.2A/4.2C` reports `-Os` `.ci` call counts; online gate charges are billed per dynamic call site on the expanded acyclic DAG (full callee body charged per execution, `cycles=0`, `0` indirect calls in `appA`/`appC`; `u1_ripple_inc_w*` already bills `+4g/call` `@4g` / `+6g/call` `@6g` + `4g` aborting final call).
### Table 3: `WI_s01` 18-Leaf / 21-Site Exit Mapping (100% mutually exclusive terminal arms)
|Leaf (`CAP_*`)|Function|Sites|Arm Condition|CAP|`ast_g@4g`|`gates@4g`|
|-|-|--:|-|--:|--:|--:|
|`S2Y_E`|`wi_roll_body`|1|y0/y1 fail (!ok01)|8,870,262,372|14|124,183,673,208|
|`S3E_01D`|`wi_roll_body`|1|S3_MODE in {0,1}, _d2==1 fail|1,667,950,443|24|40,030,810,632|
|`S3E_01N`|`wi_roll_body`|2|S3_MODE in {0,1}, _d2==0 _d1 in {0,1} fail (2 sites)|1,667,948,421|26|43,366,658,946|
|`S3E_23D`|`wi_roll_body`|1|S3_MODE in {2,3}, _d2==1 fail|1,663,741,436|26|43,257,277,336|
|`S3E_23H`|`wi_roll_body`|3|S3_MODE in {2,3}, arm1/arm2 _d2==0 fail (3 sites)|4,989,782,146|28|139,713,900,088|
|`S3E_M4`|`wi_roll_body`|1|S3_MODE==4 fail|3,335,082,073|26|86,712,133,898|
|`S4E_B1`|`wi_s4_inline`|1|!_ok4 && _brc_dyn==1|3,329,327,124|37|123,185,103,588|
|`S4E_B0`|`wi_s4_inline`|1|!_ok4 && _brc_dyn==0|3,328,893,154|40|133,155,726,160|
|`S5E_B1`|`wi_s4_inline`|1|!_ok5 && _brc_dyn==1|1,664,668,379|53|88,227,424,087|
|`S5E_B0`|`wi_s4_inline`|1|!_ok5 && _brc_dyn==0|1,664,464,310|57|94,874,465,670|
|`S6E_B1`|`wi_s4_inline`|1|!_ok6 && _brc_dyn==1|832,348,309|73|60,761,426,557|
|`S6E_B0`|`wi_s4_inline`|1|!_ok6 && _brc_dyn==0|832,233,954|79|65,746,482,366|
|`S7E_B1`|`wi_s4_inline`|1|!_ok7 && _brc_dyn==1|416,184,227|90|37,456,580,430|
|`S7E_B0`|`wi_s4_inline`|1|!_ok7 && _brc_dyn==0|416,131,590|96|39,948,632,640|
|`S8E_B1`|`wi_s4_inline`|1|!_ok8 && _brc_dyn==1|208,096,519|109|22,682,520,571|
|`S8E_B0`|`wi_s4_inline`|1|!_ok8 && _brc_dyn==0|208,074,597|115|23,928,578,655|
|`F10C_B1`|`wi_after_s8`|1|pre-s2_f10_pair_gates, _brc_dyn==1|208,100,245|374|77,829,491,630|
|`F10C_B0`|`wi_after_s8`|1|pre-s2_f10_pair_gates, _brc_dyn==0|208,064,151|380|79,064,377,380|
|**TOTAL (18)**|`wi_roll_body`+`wi_s4_inline`+`wi_after_s8`|**21**|every non-aborting exit|**35,511,353,450**|—|**1,324,125,263,842**|
- Hard WI bit bound at caps: `64*(8f+a1)+32*(6f+a1) = 141,948,491,072` (`sum_exit_caps = 35,511,353,450` = `0.250171` of hard bound; W49 empirical ratio `[0.249996, 0.250001]`, mean vs `16/8` exp = `0.999993`).
### Table 4: `L5` S2 ME-LP Marginal Costs (`8f_ne`, `8f_eq`, `6f_ne`, `6f_eq` AST Breakdown + `+4g` Cap Inc)
|Arm|Core|`calc_4b`|`tail_a0_fix`|`ev_a0`|`entry_keys`|LP marg (excl cap)|`+4g` cap_inc|Row `ast_g@4g`|Alloc (`<=CAP_S2_PAIR`)|Row `gates@4g`|
|-|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|`8f_ne`|782|304|107|1193|54|**1247**|+4|1197|416,269,810|498,274,962,570|
|`8f_eq`|782|288|107|1177|54|**1231**|+4|1181|468,412,313|553,194,941,653|
|`6f_ne`|471|152|64|687|66|**753**|+4|691|276,260,920|190,896,295,720|
|`6f_eq`|471|144|64|679|66|**745**|+4|683|310,768,820|212,255,104,060|
- Shared per-pair overhead (`CAP_S2_PAIR = 1,471,711,863`): `S2_run_pair_loop = 10g` + `S2_pair_cap_inc = 4g` (`+14g/pair`, total `20,603,966,082`g).
- `tail_a0_fix`: `8f = DISP_5B(10)+disp_wb(2)+wi_batch_8f(8+3+64)+wb8_extra_ab0(19)+abort_cfg(1) = 107g`; `6f = DISP_5B(10)+disp_wb(2)+wi_batch_6f(32)+wb6_extra_ab0(19)+abort_cfg(1) = 64g`.
- `calc_4b`: `2*152=304` (`8f_ne`), `2*144=288` (`8f_eq`, skips `_qx` `-8g`/call), `1*152=152` (`6f_ne`), `1*144=144` (`6f_eq`).
- `entry_keys`: `8f = lo_u8(20)+lo_z8(18)+ctrl(16) = 54g`; `6f = lo_u6(22)+lo_z6(28)+ctrl(16) = 66g`.
- Separate `ab1` rows (`@4g` incl `+4g` cap inc, `+5g` `s2_add4_1` chip): `8f_ne=481g x 416,263,970`, `8f_eq=465g x 364,389,942`, `6f_ne=267g x 276,260,089`, `6f_eq=259g x 241,833,276`.
## AppA `appA_v17.c`
```c
#include <stdint.h>
#ifndef FREESTANDING_PRIMS_DEFINED
#define FREESTANDING_PRIMS_DEFINED
typedef uint8_t u1;typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef uint64_t u128_v __attribute__((vector_size(16)));typedef union { u128_v v; struct { u64 w0, w1; }; } u128_t;typedef uint64_t u256_v __attribute__((vector_size(32)));typedef union { u256_v v; struct { u64 w0, w1, w2, w3; }; } u256_t;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define NOINLINE static __attribute__((noinline))
#endif
#define FOUND 1
#define NOT_FOUND 0
#define CAP_ABORT 3
#ifndef S2_DO_P80
#define S2_DO_P80 1
#endif
#ifndef ADD_71
#define ADD_71 0
#endif
#ifndef ADD_8EXT
#define ADD_8EXT 0
#endif
#ifndef ADD_6EXT
#define ADD_6EXT 0
#endif
#define I_INC(f) ((void)0)
#define I_ADD(f,n) ((void)0)
ALWAYS_INLINE u1 not1(u1 a) { return (u1)(a ^ 1u); }ALWAYS_INLINE u1 x1(u1 a, u1 b) { I_INC(s2_g_scal); return (u1)((a ^ b) & 1u); }ALWAYS_INLINE u1 a1(u1 a, u1 b) { I_INC(s2_g_scal); return (u1)((a & b) & 1u); }ALWAYS_INLINE u1 o1(u1 a, u1 b) { I_INC(s2_g_scal); return (u1)((a | b) & 1u); }ALWAYS_INLINE u1 x1s(u1 a, u1 b) { return (u1)((a ^ b) & 1u); }ALWAYS_INLINE u1 a1s(u1 a, u1 b) { return (u1)((a & b) & 1u); }ALWAYS_INLINE u1 o1s(u1 a, u1 b) { return (u1)((a | b) & 1u); }ALWAYS_INLINE u1 select1(u1 s, u1 a, u1 b) {u1 m = (u1)(0u - (u32)(s & 1u));I_ADD(s2_g_mux, 3);return (u1)(b ^ ((a ^ b) & m));}ALWAYS_INLINE u8 add8(u8 a, u8 b) { return (u8)(a + b); }ALWAYS_INLINE u8 sub8(u8 a, u8 b) { return (u8)(a - b); }ALWAYS_INLINE u8 and8(u8 a, u8 b) { return (u8)(a & b); }ALWAYS_INLINE u8 xor8(u8 a, u8 b) { return (u8)(a ^ b); }ALWAYS_INLINE u8 or8(u8 a, u8 b) { return (u8)(a | b); }ALWAYS_INLINE u16 add16(u16 a, u16 b) { return (u16)(a + b); }ALWAYS_INLINE u16 sub16(u16 a, u16 b) { return (u16)(a - b); }ALWAYS_INLINE u16 and16(u16 a, u16 b) { return (u16)(a & b); }ALWAYS_INLINE u16 or16(u16 a, u16 b) { return (u16)(a | b); }
ALWAYS_INLINE u16 xor16(u16 a, u16 b) { return (u16)(a ^ b); }ALWAYS_INLINE u8 select8(u1 s, u8 a, u8 b) {u8 m = (u8)(0u - (u32)(s & 1u));I_ADD(s2_g_mux, 24);return (u8)(b ^ ((a ^ b) & m));}ALWAYS_INLINE u16 select16(u1 s, u16 a, u16 b) {u16 m = (u16)(0u - (u32)(s & 1u));I_ADD(s2_g_mux, 48);return (u16)(b ^ ((a ^ b) & m));}ALWAYS_INLINE u32 select32(u1 s, u32 a, u32 b) {u32 m = 0u - (u32)(s & 1u);I_ADD(s2_g_mux, 96);return b ^ ((a ^ b) & m);}ALWAYS_INLINE u64 select64(u1 s, u64 a, u64 b) {u64 m = 0ULL - (u64)(s & 1u);I_ADD(s2_g_mux, 192);return b ^ ((a ^ b) & m);}ALWAYS_INLINE u16 ctz16(u16 x) { return (u16)__builtin_ctz((u32)x); }ALWAYS_INLINE u64 or64(u64 a, u64 b) { return a | b; }ALWAYS_INLINE u64 pk2(u32 lo, u32 hi) { return (u64)lo | ((u64)hi << 32u); }
#define vn(a) (~(a))
#define vx(a,b) ((a)^(b))
#define vxn(a,b) (~((a)^(b)))
#define va(a,b) ((a)&(b))
#define vo(a,b) ((a)|(b))
#define vd(a,b) (~((~(a))&(~(b))))
#define vn128(a) (~(a))
#define vx128(a,b) ((a)^(b))
#define vxn128(a,b) (~((a)^(b)))
#define va128(a,b) ((a)&(b))
#define vd128(a,b) (~((~(a))&(~(b))))
#define u256_mk4(a,b,c,d) ((u256_t){.w0=(a),.w1=(b),.w2=(c),.w3=(d)})
#define u256_zero() u256_mk4(0ULL, 0ULL, 0ULL, 0ULL)
ALWAYS_INLINE u256_t add256(u256_t a, u64 imm) {u64 s0 = a.w0 + imm, c0 = (u64)(s0 < a.w0);u64 s1 = a.w1 + c0, c1 = (u64)(s1 < a.w1);u64 s2 = a.w2 + c1, c2 = (u64)(s2 < a.w2);u64 s3 = a.w3 + c2;return u256_mk4(s0, s1, s2, s3);}ALWAYS_INLINE u1 uorder256_lt(u256_t a, u256_t b) {if (a.w3 != b.w3) return (u1)(a.w3 < b.w3);if (a.w2 != b.w2) return (u1)(a.w2 < b.w2);if (a.w1 != b.w1) return (u1)(a.w1 < b.w1);return (u1)(a.w0 < b.w0);}ALWAYS_INLINE u32 rotr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }ALWAYS_INLINE u32 S0(u32 x) { return rotr32(x, 2u) ^ rotr32(x, 13u) ^ rotr32(x, 22u); }ALWAYS_INLINE u32 S1(u32 x) { return rotr32(x, 6u) ^ rotr32(x, 11u) ^ rotr32(x, 25u); }ALWAYS_INLINE u32 s0(u32 x) { return rotr32(x, 7u) ^ rotr32(x, 18u) ^ (x >> 3u); }ALWAYS_INLINE u32 s1(u32 x) { return rotr32(x, 17u) ^ rotr32(x, 19u) ^ (x >> 10u); }ALWAYS_INLINE u32 ch32(u32 x, u32 y, u32 z) { return (x & y) ^ ((~x) & z); }ALWAYS_INLINE u32 maj32(u32 x, u32 y, u32 z) { return (x & y) ^ (x & z) ^ (y & z); }ALWAYS_INLINE u1 f8_ok(u32 w) {u1 b13 = x1s(x1s((u1)((w >> 20u) & 1u), (u1)((w >> 31u) & 1u)), (u1)((w >> 16u) & 1u));
u1 b24 = x1s(x1s((u1)((w >> 31u) & 1u), (u1)((w >> 10u) & 1u)), (u1)((w >> 27u) & 1u));u1 b28 = x1s(x1s((u1)((w >> 3u) & 1u), (u1)((w >> 14u) & 1u)), (u1)((w >> 31u) & 1u));return a1s(a1s(not1(b13), not1(b24)), not1(b28));}ALWAYS_INLINE u1 f10_ok(u32 w) { return f8_ok(w); }ALWAYS_INLINE u1 f9_ok(u32 w) { return (u1)((s0(w + 0xeeffe000u) - s0(w)) == 0x06020000u); }ALWAYS_INLINE u8 f11_tier_hit7(u32 w11) {u32 d = (s0(w11 + 0xebfbc9a8u) - s0(w11)) & 0x7fffffffu;if (d == 0x40017cc1u) return 1u;if (d == 0x3ffe8341u) return 2u;if (d == 0x400184c1u || d == 0x400284c1u) return 3u;if (d == 0x40027cc1u) return 4u;if (d == 0x3ffd8341u || d == 0x3ffe7b41u || d == 0x3ffd7b41u) return 5u;return 0u;}extern void independent_uniform_random256(u256_t *out);
extern u1 u1_ripple_inc_w6(uint64_t *s);extern u1 u1_ripple_inc_w7(uint64_t *s);extern u1 u1_ripple_inc_w13(uint64_t *s);extern u1 u1_ripple_inc_w14(uint64_t *s);extern u1 u1_ripple_inc_w15(uint64_t *s);extern u1 u1_ripple_inc_w16(uint64_t *s);extern u1 u1_ripple_inc_w17(uint64_t *s);extern u1 u1_ripple_inc_w19(uint64_t *s);extern u1 u1_ripple_inc_w22(uint64_t *s);extern u1 u1_ripple_inc_w23(uint64_t *s);extern u1 u1_ripple_inc_w25(uint64_t *s);extern u1 u1_ripple_inc_w26(uint64_t *s);extern u1 u1_ripple_inc_w27(uint64_t *s);extern u1 u1_ripple_inc_w28(uint64_t *s);extern u1 u1_ripple_inc_w29(uint64_t *s);extern u1 u1_ripple_inc_w30(uint64_t *s);extern u1 u1_ripple_inc_w31(uint64_t *s);extern u1 u1_ripple_inc_w32(uint64_t *s);extern u1 u1_ripple_inc_w33(uint64_t *s);extern u1 u1_ripple_inc_w34(uint64_t *s);extern u1 u1_ripple_inc_w35(uint64_t *s);extern u1 u1_ripple_inc_w36(uint64_t *s);
#define RIP_FN_(w) u1_ripple_inc_w##w
#define CAP_INC_(w, st) RIP_FN_(w)(st)
#define H7_A4 0x5388f6c6u
#define H7_A5 0x569d0beau
#define H7_A6 0x9835a0f0u
#define H7_A7 0x5e2db960u
#define H7_E8 0x8a4d80cbu
#define H7_E9 0x479a59f1u
#define H7_E10 0xb8105c51u
#define H7_E11 0x5b55a100u
#define H7_W12 0xfe24c323u
#define H7_W13 0x992ddd74u
#define H7_W14 0xe0f43016u
#define H7_W15 0x538d83d9u
#define H7_G16 0x7d7caaceu
#define H7_G17 0x3b283423u
#define H7_S1_W14 0x9e319168u
#define H7_S1_W15 0x718360d7u
#define H7_CW9B 0x7750855eu
#define H7_CW11 0xe0c4255cu
#define H7_E7B 0x1485aa8du
#define H7_CE6 0xd95b41a8u
#define H7_CKP 0xc58ed314u
#define H7_DW8 0x80000000u
#define H7_DW9 0xeeffe000u
#define H7_DW10 0x80000000u
#define H7_DW11 0xebfbc9a8u
#define H7_DW12 0xffdfd000u
#define H7_A0_BASE 0x7ffc3c0bu
#define H7_F0_BASE 0x06fa8983u
#define H7_S17L_0 0xcfa71a15u
#define H7_S17L_1 0xc647ca46u
#define H7_S17L_2 0x8febcbbeu
#define H7_S17L_3 0xfcccee0eu
#define H7_S17L_4 0xfbcdc570u
#define H7_S17L_5 0x542b7058u
#define H7_S17L_6 0xb079c1a7u
#define H7_S17L_7 0x907c348bu
#define H7_S17R_0 0xcfa71a15u
#define H7_S17R_1 0xc045ca46u
#define H7_S17R_2 0xafffc9feu
#define H7_S17R_3 0x7cccee4eu
#define H7_S17R_4 0xfac58d71u
#define H7_S17R_5 0x542b5258u
#define H7_S17R_6 0x907dc1a7u
#define H7_S17R_7 0x907c34a3u
#define H7_S18_M 0x01186a41u
#define H7_S18_V 0x00082040u
#define H7_DE19 0x00100040u
static const u256_t IV_256 = {.v = {0xbb67ae856a09e667ULL, 0xa54ff53a3c6ef372ULL, 0x9b05688c510e527fULL, 0x5be0cd191f83d9abULL}};static const u256_t G_WIN_256 = {.v = {0x000f9335aa3d14f9ULL, 0ULL, 0ULL, 0ULL}};static volatile u32 CORE_A4, CORE_A5, CORE_A6, CORE_A7, CORE_E8, CORE_E9, CORE_E10, CORE_E11;static volatile u32 CORE_W12, CORE_W13, CORE_W14, CORE_W15, CORE_G16, CORE_G17;static volatile u32 S1_W14, S1_W15, C_W9_BASE, E7_BASE, C_E6_BASE, C_W11;static volatile u32 S17L_0, S17L_1, S17L_2, S17L_3, S17L_4, S17L_5, S17L_6, S17L_7;static volatile u32 S17R_0, S17R_1, S17R_2, S17R_3, S17R_4, S17R_5, S17R_6, S17R_7;NOINLINE int phase_P0a_init_hit7(void) {CORE_A4 = H7_A4; CORE_A5 = H7_A5; CORE_A6 = H7_A6; CORE_A7 = H7_A7;CORE_E8 = H7_E8; CORE_E9 = H7_E9; CORE_E10 = H7_E10; CORE_E11 = H7_E11;CORE_W12 = H7_W12; CORE_W13 = H7_W13; CORE_W14 = H7_W14; CORE_W15 = H7_W15;CORE_G16 = H7_G16; CORE_G17 = H7_G17;S1_W14 = H7_S1_W14; S1_W15 = H7_S1_W15;C_W9_BASE = H7_CW9B; E7_BASE = H7_E7B; C_E6_BASE = H7_CE6; C_W11 = H7_CW11;S17L_0 = H7_S17L_0; S17L_1 = H7_S17L_1; S17L_2 = H7_S17L_2; S17L_3 = H7_S17L_3;S17L_4 = H7_S17L_4; S17L_5 = H7_S17L_5; S17L_6 = H7_S17L_6; S17L_7 = H7_S17L_7;
S17R_0 = H7_S17R_0; S17R_1 = H7_S17R_1; S17R_2 = H7_S17R_2; S17R_3 = H7_S17R_3;S17R_4 = H7_S17R_4; S17R_5 = H7_S17R_5; S17R_6 = H7_S17R_6; S17R_7 = H7_S17R_7;if ((s1(H7_W14) != H7_S1_W14) || (s1(H7_W15) != H7_S1_W15)) return 0;if ((H7_E11 - H7_A7 - S1(H7_E10) - ch32(H7_E10, H7_E9, H7_E8) - 0x550c7dc3u) != H7_CW11) return 0;if ((H7_A7 - S0(H7_A6) - maj32(H7_A6, H7_A5, H7_A4)) != H7_E7B) return 0;if ((H7_A6 - S0(H7_A5)) != H7_CE6) return 0;if ((H7_E10 - H7_A6 - S1(H7_E9) - 0x243185beu) != H7_CKP) return 0;return 1;}
/* @@ONLINE_P4_START@@ */
#define R10_(p,d) p##d##0,p##d##1,p##d##2,p##d##3,p##d##4,p##d##5,p##d##6,p##d##7,p##d##8,p##d##9
#ifndef W_CV_WIN
#define W_CV_WIN 340000u
#endif
#ifndef CAP_S1_SLW
#define CAP_S1_SLW 69180ULL
#endif
#ifndef CAP_PUSH
#define CAP_PUSH 5465946ULL
#endif
#ifndef CAP_ROLL
#define CAP_ROLL 128119ULL
#endif
#ifndef CAP_FLUSH
#define CAP_FLUSH 42707ULL
#endif
#ifndef CAP_S15_U5
#define CAP_S15_U5 131214912ULL
#endif
#ifndef CAP_S15_D19
#define CAP_S15_D19 8220064ULL
#endif
#ifndef CAP_F9_OK
#define CAP_F9_OK 3867343ULL
#endif
#ifndef CAP_S3B_RES
#define CAP_S3B_RES 115049301ULL
#endif
#ifndef CAP_S3B_C2
#define CAP_S3B_C2 3148426093ULL
#endif
#ifndef CAP_S3B_C3
#define CAP_S3B_C3 1574262865ULL
#endif
#ifndef CAP_S3B_C4
#define CAP_S3B_C4 787163368ULL
#endif
#ifndef CAP_S3B_C5
#define CAP_S3B_C5 393735645ULL
#endif
#ifndef CAP_S3B_C6
#define CAP_S3B_C6 131230869ULL
#endif
#ifndef CAP_S3B_H0
#define CAP_S3B_H0 2750345ULL
#endif
#ifndef CAP_S3B_H1
#define CAP_S3B_H1 2749682ULL
#endif
#ifndef CAP_S3B_H2
#define CAP_S3B_H2 2750214ULL
#endif
#ifndef CAP_S3B_H3
#define CAP_S3B_H3 2749941ULL
#endif
#ifndef CAP_S3B_H4
#define CAP_S3B_H4 2749688ULL
#endif
#ifndef CAP_S3B_H5
#define CAP_S3B_H5 2750189ULL
#endif
#ifndef CAP_S3B_H6
#define CAP_S3B_H6 2750144ULL
#endif
#ifndef CAP_S3B_H7
#define CAP_S3B_H7 2750059ULL
#endif
#ifndef CAP_CLAW
#define CAP_CLAW 3867343ULL
#endif
#ifndef CAP_S2_SC_SH
#define CAP_S2_SC_SH 422757939ULL
#endif
#ifndef CAP_S2_RK0
#define CAP_S2_RK0 312110889ULL
#endif
#ifndef CAP_S2_Z8
#define CAP_S2_Z8 60488488ULL
#endif
#ifndef CAP_S2_Z6
#define CAP_S2_Z6 18457082ULL
#endif
#ifndef CAP_S2_PAIR
#define CAP_S2_PAIR 1471711863ULL
#endif
#ifndef CAP_S2_DR_FB
#define CAP_S2_DR_FB 87666685ULL
#endif
#ifndef CAP_S2_8F_EQ
#define CAP_S2_8F_EQ 468412313ULL
#endif
#ifndef CAP_S2_8F_NE
#define CAP_S2_8F_NE 416269810ULL
#endif
#ifndef CAP_S2_6F_EQ
#define CAP_S2_6F_EQ 310863991ULL
#endif
#ifndef CAP_S2_6F_NE
#define CAP_S2_6F_NE 276260920ULL
#endif
#ifndef CAP_S2_8F_A1EQ
#define CAP_S2_8F_A1EQ 364389942ULL
#endif
#ifndef CAP_S2_8F_A1NE
#define CAP_S2_8F_A1NE 416263970ULL
#endif
#ifndef CAP_S2_6F_A1EQ
#define CAP_S2_6F_A1EQ 241833276ULL
#endif
#ifndef CAP_S2_6F_A1NE
#define CAP_S2_6F_A1NE 276260089ULL
#endif
#ifndef CAP_S2_FB1
#define CAP_S2_FB1 261598116ULL
#endif
#ifndef CAP_S2Y_E
#define CAP_S2Y_E 8870262372ULL
#endif
#ifndef CAP_S3E_01D
#define CAP_S3E_01D 1667950443ULL
#endif
#ifndef CAP_S3E_01N
#define CAP_S3E_01N 1667948421ULL
#endif
#ifndef CAP_S3E_23D
#define CAP_S3E_23D 1663741436ULL
#endif
#ifndef CAP_S3E_23H
#define CAP_S3E_23H 4989782146ULL
#endif
#ifndef CAP_S3E_M4
#define CAP_S3E_M4 3335082073ULL
#endif
#ifndef CAP_S4E_B1
#define CAP_S4E_B1 3329327124ULL
#endif
#ifndef CAP_S4E_B0
#define CAP_S4E_B0 3328893154ULL
#endif
#ifndef CAP_S5E_B1
#define CAP_S5E_B1 1664668379ULL
#endif
#ifndef CAP_S5E_B0
#define CAP_S5E_B0 1664464310ULL
#endif
#ifndef CAP_S6E_B1
#define CAP_S6E_B1 832348309ULL
#endif
#ifndef CAP_S6E_B0
#define CAP_S6E_B0 832233954ULL
#endif
#ifndef CAP_S7E_B1
#define CAP_S7E_B1 416184227ULL
#endif
#ifndef CAP_S7E_B0
#define CAP_S7E_B0 416131590ULL
#endif
#ifndef CAP_S8E_B1
#define CAP_S8E_B1 208096519ULL
#endif
#ifndef CAP_S8E_B0
#define CAP_S8E_B0 208074597ULL
#endif
#ifndef CAP_F10C_B1
#define CAP_F10C_B1 208100245ULL
#endif
#ifndef CAP_F10C_B0
#define CAP_F10C_B0 208064151ULL
#endif
#ifndef CAP_F10_HIT
#define CAP_F10_HIT 103967820ULL
#endif
#ifndef CAP_S3_KAP
#define CAP_S3_KAP 69302972ULL
#endif
#ifndef CAP_S3_L0
#define CAP_S3_L0 216531028ULL
#endif
#ifndef CAP_S3_NODE
#define CAP_S3_NODE 197094809ULL
#endif
#ifndef CAP_S3_F8
#define CAP_S3_F8 404585ULL
#endif
#ifndef CAP_G1
#define CAP_G1 20966ULL
#endif
#ifndef CAP_G2
#define CAP_G2 64ULL
#endif
#ifndef CAP_G3
#define CAP_G3 64ULL
#endif
#ifndef CAP_G4
#define CAP_G4 14119ULL
#endif
#ifndef CAP_G5
#define CAP_G5 5916ULL
#endif
#ifndef CAP_G_R18
#define CAP_G_R18 35ULL
#endif
#define CAP_INIT_U64(W, CAP) ((1ULL << (W)) - ((u64)(CAP) + 1ULL))
#define W_S1_SLW 17
#define W_PUSH 23
#define W_ROLL 17
#define W_FLUSH 16
#define W_S15_U5 27
#define W_S15_D19 23
#define W_F9_OK 22
#define W_S3B_RES 27
#define W_S3B_C2 32
#define W_S3B_C3 31
#define W_S3B_C4 30
#define W_S3B_C5 29
#define W_S3B_C6 27
#define W_S3B_H0 22
#define W_S3B_H1 22
#define W_S3B_H2 22
#define W_S3B_H3 22
#define W_S3B_H4 22
#define W_S3B_H5 22
#define W_S3B_H6 22
#define W_S3B_H7 22
#define W_CLAW 22
#define W_S2_SC_SH 29
#define W_S2_RK0 29
#define W_S2_Z8 26
#define W_S2_Z6 25
#define W_S2_PAIR 31
#define W_S2_DR_FB 27
#define W_S2_8F_EQ 29
#define W_S2_8F_NE 29
#define W_S2_6F_EQ 29
#define W_S2_6F_NE 29
#define W_S2_8F_A1EQ 29
#define W_S2_8F_A1NE 29
#define W_S2_6F_A1EQ 29
#define W_S2_6F_A1NE 29
#define W_S2_FB1 29
#define W_S2Y_E 34
#define W_S3E_01D 31
#define W_S3E_01N 31
#define W_S3E_23D 31
#define W_S3E_23H 33
#define W_S3E_M4 32
#define W_S4E_B1 32
#define W_S4E_B0 32
#define W_S5E_B1 31
#define W_S5E_B0 31
#define W_S6E_B1 30
#define W_S6E_B0 30
#define W_S7E_B1 29
#define W_S7E_B0 29
#define W_S8E_B1 28
#define W_S8E_B0 28
#define W_F10C_B1 28
#define W_F10C_B0 28
#define W_F10_HIT 27
#define W_S3_KAP 27
#define W_S3_L0 28
#define W_S3_NODE 28
#define W_S3_F8 19
#define W_G1 15
#define W_G2 7
#define W_G3 7
#define W_G4 14
#define W_G5 13
#define W_G_R18 6
static const u256_t VZ_C = {.v = {0ULL, 0ULL, 0ULL, 0ULL}};
#define VZ VZ_C.v
static u64 CNT_S1_SLW, CNT_PUSH, CNT_ROLL, CNT_FLUSH, CNT_S15_U5, CNT_S15_D19, CNT_F9_OK, CNT_S3B_RES, CNT_CLAW;static u64 CNT_S2_SC_SH,CNT_S2_RK0,CNT_S2_Z8,CNT_S2_Z6,CNT_S2_PAIR,CNT_S2_DR_FB,CNT_S2_FB1;static u64 CNT_S2_8F_EQ,CNT_S2_8F_NE,CNT_S2_6F_EQ,CNT_S2_6F_NE,CNT_S2_8F_A1EQ,CNT_S2_8F_A1NE,CNT_S2_6F_A1EQ,CNT_S2_6F_A1NE;static u64 CNT_S2Y_E,CNT_S3E_01D,CNT_S3E_01N,CNT_S3E_23D,CNT_S3E_23H,CNT_S3E_M4;static u64 CNT_S4E_B1,CNT_S4E_B0,CNT_S5E_B1,CNT_S5E_B0,CNT_S6E_B1,CNT_S6E_B0,CNT_S7E_B1,CNT_S7E_B0,CNT_S8E_B1,CNT_S8E_B0,CNT_F10C_B1,CNT_F10C_B0;static u64 CNT_F10_HIT,CNT_S3_KAP,CNT_S3_L0,CNT_S3_NODE,CNT_S3_F8;static u64 CNT_G1, CNT_G2, CNT_G3, CNT_G4, CNT_G5, CNT_G_R18;static u1 S3B_OV;static volatile u8 BATCH_ACTIVE, BATCH_SLOT;static u256_t R10_(BP_XV_,), R10_(BP_XV_,1), BP_XV_20, BP_XV_21, BP_XV_22, BP_XV_23, BP_XV_24;static volatile u256_t R10_(BP_A0_,), BP_A0_10;static volatile u256_t BP_CV_0, BP_CV_1, BP_CV_2, BP_CV_3, BP_VAL;typedef struct { u32 cv0, cv1, cv2, cv4, cv5, ce0, ch0, c9, cx0; u1 done; } cv_slot_t;typedef struct { u256_t b0_lo, b0_hi; u32 cv3, cv6, cv7; } cv_b0_t;static cv_slot_t R10_(CV_SLOT_,), CV_CUR;static cv_b0_t R10_(CV_B0_,), CV_B0_CUR;
static u256_t OUTBUF_0, OUTBUF_1, OUTBUF_2, OUTBUF_3, OUTBUF_4, OUTBUF_5, OUTBUF_6, OUTBUF_7;static u256_t C39_CV_IN0, C39_CV_IN1, C39_CV_OUT, C39_VER_CVW, C39_VER_M07, C39_VER_M815, C39_VER_OUT;static u256_t TV_CVW, TV_M07, TV_MX8, TV_MY8, TV_DX, TV_DY;static volatile u32 R10_(C39_W,), C39_W10, C39_W11, C39_W12, C39_W13, C39_W14, C39_W15;static volatile u1 R10_(Y,), R10_(Y,1), Y20, Y21, Y22, Y23, Y24;static volatile u1 S1_LASTCV, S1_BI0, S1_BI1, S1_BI2, HTC_DONE, TV_HIT;static volatile u8 PK_Y0, PK_Y1, PK_Y2, PK_Y3, S1_BI, DL_I, DL_CVACTM1, DL_U5, DL_CVSL, DL_CVTAG;static volatile u8 HTC_CVTAG, S3_CVTAG, S3_BEST_TR, TV_CVTAG;static volatile u16 PK_H0, PK_H1, DL_U5M_LO, DL_U5M_HI, HTC_A0IDX, S1_PW, S1_PLN;static volatile u32 S0_REM, S0_CW0, S0_C01, S0_CA1, S0_C45, S0_G16_W14, S0_G17_W15, DL_F0;static volatile u32 S1_C9A, S1_NC01, S1_CX0CA1, S1_C45_ARG, S1_XV0, S1_XV1;static volatile u32 HTC_F0, HTC_A, HTC_A0S, HTC_E0S, HTC_S0A, HTC_MJA, HTC_S1E, HTC_CHE, HTC_XV, HTC_X32, HTC_DF32;static volatile u32 HTC_W9, HTC_FIB, HTC_A1, HTC_E1, HTC_CW2, HTC_CW2_S2, HTC_CN2_BASE;static volatile u32 SRY_OUT;
static volatile u32 S3_Y, S3_CN2CW2, S3_CW2, S3_CN2, S3_DV, S3_FIB, S3_A0S, S3_A1, S3_A2, S3_KAP, S3_K22;static volatile u32 S3_E7_BASE, S3_E7, S3_A3, S3_E6, S3_E4V, S3_E5V, S3_W8, S3_W11;static volatile u32 S3_B_E7, S3_B_A3, S3_B_E6, S3_B_E4, S3_B_E5, S3_B_W8, S3_B_W11, S3_B_A2, S3_B_DV;static volatile u1 S3_DO_TW0, S3_DO_TW1;static volatile u32 TV_A0, TV_A1, TV_A2, TV_A3, TV_CV0, TV_CV1, TV_CV2, TV_CV3, TV_CV4, TV_CV5, TV_CV6, TV_CV7;static volatile u32 TV_E0, TV_E1, TV_E2, TV_E3, TV_E4, TV_E5, TV_E6, TV_E7;static volatile u32 TV_M0, TV_M1, TV_M2, TV_M3, TV_M4, TV_M5, TV_M6, TV_M7, TV_M8, TV_M9, TV_M10, TV_M11;static volatile u64 S1_BM0, S1_BM1, DL_BV;static volatile u64 R10_(DL_X,), R10_(DL_X,1), DL_X20, DL_X21, DL_X22, DL_X23, DL_X24;static volatile u8 DL_LIMB;static volatile u64 R10_(DL_A,), DL_A10, DL_C0, DL_C1, DL_C2, DL_C3;static volatile int S0_RC, S1_RC, FL_RC, DL_RC, HTC_RC, S3_RC;static volatile u1 CW_U0, CW_U1, CW_U2, CW_U3, CW_U4, CW_U5, CW_U6, CW_U7, CW_U8, CW_U9, CW_U10;static volatile u8 CW_M4, CW_M5, CW_M6, CW_M7, CW_M8, CW_M9, CW_M10;static volatile u8 CW_MD4, CW_MD5, CW_MD6, CW_MD7, CW_MD8, CW_MD9;
static volatile u1 SC_B0, SC_B1, SC_B2, SC_B3, SC_B4, SC_B5, SC_B6, SC_B7, SC_B8, SC_B9, SC_B10, SC_B11, SC_B11P1;static volatile u8 SC_MS0, SC_MS1, SC_MS2, SC_MS3, SC_MS4, SC_MS5, SC_MS6, SC_MS7, SC_MS8, SC_MS9, SC_MS10;static volatile u8 SC_SD1, SC_SD2, SC_SD3, SC_SD4, SC_SD5, SC_SD6, SC_SD7, SC_SD8, SC_SD9;static volatile u1 S2_U03_0, S2_U03_1, S2_U03_2, S2_U03_3, S2_U03_4, S2_U03_5;static volatile u1 S2_Z03_0, S2_Z03_1, S2_Z03_2, S2_Z03_3, S2_Z03_4, S2_Z03_5;static volatile u1 S2_U3Z0B, S2_U4Z1B, S2_U5Z2B;static volatile u8 S2_U4, S2_U5, S2_U6, S2_U7, S2_U8, S2_U90, S2_U91, S2_U10E0, S2_U10E1;static volatile u8 S2_CT00, S2_CT01, S2_CT10, S2_CT11;static volatile u8 S2_Z4, S2_Z5, S2_Z6, S2_TZ7, S2_Z7, S2_Z8, S2_Z90, S2_Z91, S2_Z10E0, S2_Z10E1;static volatile u8 S2_U6Z3, S2_U5Z2, S2_U4Z1, S2_PU11, S2_PU12, S2_PU13, S2_PC18, S2_U18, S2_T74, S2_T74Z8;static volatile u8 S2_PU15, S2_U19, S2_PU16, S2_T85, S2_U20, S2_U21E0, S2_U21E1;static volatile u8 S2_PU17E0, S2_PU17E1, S2_PZ14E0, S2_PZ14E1;static volatile u8 S2_S3V0, S2_S3V1, S2_S3V2, S2_S3V3, S2_S31V0, S2_S31V1, S2_S31V2, S2_S31V3;static volatile u1 S2_SM11, S2_SM11P1, S2_IS203, S2_IS6F;
static volatile u1 RK_R11, RK_B1, RK_B2, RK_B3, RK_B4, RK_B5, RK_B6, RK_RB7, RK_RB8, RK_RB9, RK_RB10, RK_B12;static volatile u1 RK_RB11, RK_RB12, RK_RB13, RK_RB14, RK_RB15, RK_RB16, RK_RB17, RK_RB18, RK_RB19, RK_RB20, RK_RB21;static volatile u8 RK_MB4;static volatile u8 RK_MD45, RK_MD56, RK_MD67, RK_MD78, RK_MD89, RK_MD910;static volatile u1 S2_RB0, S2_RB1, S2_AB1_FR11, S2_AB1_FB1, S2_AB1_FB2;
#define PACK8_SEQ(DST,B0,B1,B2,B3,B4,B5,B6,B7) do { \
DST = (u8)(B0); \
DST = or8(DST, (u8)((u8)(B1) << 1u)); DST = or8(DST, (u8)((u8)(B2) << 2u)); \
DST = or8(DST, (u8)((u8)(B3) << 3u)); DST = or8(DST, (u8)((u8)(B4) << 4u)); \
DST = or8(DST, (u8)((u8)(B5) << 5u)); DST = or8(DST, (u8)((u8)(B6) << 6u)); \
DST = or8(DST, (u8)((u8)(B7) << 7u)); \
} while (0)
ALWAYS_INLINE u1 b_o1_bill(u1 a, u1 b) { I_INC(s2_g_x1s); return (u1)((a | b) & 1u); }ALWAYS_INLINE u1 b_a1_bill(u1 a, u1 b) { I_INC(s2_g_x1s); return (u1)((a & b) & 1u); }ALWAYS_INLINE u1 b_x1_bill(u1 a, u1 b) { I_INC(s2_g_x1s); return (u1)((a ^ b) & 1u); }ALWAYS_INLINE u1 s1_x1(u1 a, u1 b) { return (u1)((a ^ b) & 1u); }ALWAYS_INLINE u1 s1_o1(u1 a, u1 b) { return (u1)((a | b) & 1u); }ALWAYS_INLINE u1 ru5_x1(u1 a, u1 b) { return (u1)((a ^ b) & 1u); }ALWAYS_INLINE u1 ru5_a1(u1 a, u1 b) { return (u1)((a & b) & 1u); }ALWAYS_INLINE u1 ru5_o1(u1 a, u1 b) { return (u1)((a | b) & 1u); }ALWAYS_INLINE u1 s3_a1(u1 a, u1 b) { I_INC(s3_g); return (u1)((a & b) & 1u); }ALWAYS_INLINE u1 s3_o1(u1 a, u1 b) { I_INC(s3_g); return (u1)((a | b) & 1u); }ALWAYS_INLINE u1 s3_x1(u1 a, u1 b) { I_INC(s3_g); return (u1)((a ^ b) & 1u); }
#define CFG_1G(N) do { I_ADD(s2_d1g, (N)); I_ADD(s2_d2g, (N)); I_ADD(s2_d3g, (N)); } while (0)
#define CFG_2G(N) do { I_ADD(s2_d1g, 2u*(N)); I_ADD(s2_d2g, 2u*(N)); I_ADD(s2_d3g, 2u*(N)); } while (0)
#define CFG_3G(N) do { I_ADD(s2_d1g, 3u*(N)); I_ADD(s2_d2g, 3u*(N)); I_ADD(s2_d3g, 3u*(N)); } while (0)
#define CFG_WE1(N) do { I_ADD(s2_we1, (N)); I_ADD(s2_we3, (N)); } while (0)
#define CFG_WE3(N) do { I_ADD(s2_we1, 3u*(N)); I_ADD(s2_we3, 3u*(N)); } while (0)
ALWAYS_INLINE void load_cv_slot(u8 idx) {u1 s0_ = (u1)(idx == 0u), s1_ = (u1)(idx == 1u), s2_ = (u1)(idx == 2u), s3_ = (u1)(idx == 3u);u1 s4_ = (u1)(idx == 4u), s5_ = (u1)(idx == 5u), s6_ = (u1)(idx == 6u), s7_ = (u1)(idx == 7u), s8_ = (u1)(idx == 8u);
#define SEL10(F) select32(s0_, CV_SLOT_0.F, select32(s1_, CV_SLOT_1.F, select32(s2_, CV_SLOT_2.F, select32(s3_, CV_SLOT_3.F, select32(s4_, CV_SLOT_4.F, select32(s5_, CV_SLOT_5.F, select32(s6_, CV_SLOT_6.F, select32(s7_, CV_SLOT_7.F, select32(s8_, CV_SLOT_8.F, CV_SLOT_9.F)))))))))
CV_CUR.cv0 = SEL10(cv0); CV_CUR.cv1 = SEL10(cv1); CV_CUR.cv2 = SEL10(cv2);CV_CUR.cv4 = SEL10(cv4); CV_CUR.cv5 = SEL10(cv5); CV_CUR.ce0 = SEL10(ce0);CV_CUR.ch0 = SEL10(ch0); CV_CUR.c9 = SEL10(c9); CV_CUR.cx0 = SEL10(cx0);
#undef SEL10
}ALWAYS_INLINE void load_cv_b0(u8 idx) {u1 s0_ = (u1)(idx == 0u), s1_ = (u1)(idx == 1u), s2_ = (u1)(idx == 2u), s3_ = (u1)(idx == 3u);u1 s4_ = (u1)(idx == 4u), s5_ = (u1)(idx == 5u), s6_ = (u1)(idx == 6u), s7_ = (u1)(idx == 7u), s8_ = (u1)(idx == 8u);
#define SELB32(F) select32(s0_, CV_B0_0.F, select32(s1_, CV_B0_1.F, select32(s2_, CV_B0_2.F, select32(s3_, CV_B0_3.F, select32(s4_, CV_B0_4.F, select32(s5_, CV_B0_5.F, select32(s6_, CV_B0_6.F, select32(s7_, CV_B0_7.F, select32(s8_, CV_B0_8.F, CV_B0_9.F)))))))))
#define SELB64(F) select64(s0_, CV_B0_0.F, select64(s1_, CV_B0_1.F, select64(s2_, CV_B0_2.F, select64(s3_, CV_B0_3.F, select64(s4_, CV_B0_4.F, select64(s5_, CV_B0_5.F, select64(s6_, CV_B0_6.F, select64(s7_, CV_B0_7.F, select64(s8_, CV_B0_8.F, CV_B0_9.F)))))))))
CV_B0_CUR.cv3 = SELB32(cv3); CV_B0_CUR.cv6 = SELB32(cv6); CV_B0_CUR.cv7 = SELB32(cv7);CV_B0_CUR.b0_lo.w0 = SELB64(b0_lo.w0); CV_B0_CUR.b0_lo.w1 = SELB64(b0_lo.w1);CV_B0_CUR.b0_lo.w2 = SELB64(b0_lo.w2); CV_B0_CUR.b0_lo.w3 = SELB64(b0_lo.w3);CV_B0_CUR.b0_hi.w0 = SELB64(b0_hi.w0); CV_B0_CUR.b0_hi.w1 = SELB64(b0_hi.w1);CV_B0_CUR.b0_hi.w2 = SELB64(b0_hi.w2); CV_B0_CUR.b0_hi.w3 = SELB64(b0_hi.w3);
#undef SELB32
#undef SELB64
}ALWAYS_INLINE u1 get_cv_done(u8 idx) {u1 s0_ = (u1)(idx == 0u), s1_ = (u1)(idx == 1u), s2_ = (u1)(idx == 2u), s3_ = (u1)(idx == 3u);u1 s4_ = (u1)(idx == 4u), s5_ = (u1)(idx == 5u), s6_ = (u1)(idx == 6u), s7_ = (u1)(idx == 7u), s8_ = (u1)(idx == 8u);return select1(s0_, CV_SLOT_0.done, select1(s1_, CV_SLOT_1.done, select1(s2_, CV_SLOT_2.done, select1(s3_, CV_SLOT_3.done,select1(s4_, CV_SLOT_4.done, select1(s5_, CV_SLOT_5.done, select1(s6_, CV_SLOT_6.done, select1(s7_, CV_SLOT_7.done,select1(s8_, CV_SLOT_8.done, CV_SLOT_9.done)))))))));}
#define SD_(i) CV_SLOT_##i.done = b_o1_bill(CV_SLOT_##i.done, (u1)(idx == i##u))
ALWAYS_INLINE void set_cv_done(u8 idx) { SD_(0); SD_(1); SD_(2); SD_(3); SD_(4); SD_(5); SD_(6); SD_(7); SD_(8); SD_(9); }
#undef SD_
#define C39_STEP(K,W) do { u32 _t1 = h + S1(e) + ch32(e,f,g) + (K) + (W); u32 _t2 = S0(a) + maj32(a,b,c); h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; } while (0)
#define C39_ADV(a,b,c,d) ((C39_W##a) = s1(C39_W##d) + (C39_W##c) + s0(C39_W##b) + (C39_W##a))
ALWAYS_INLINE u256_t compress39_online_body(u256_t cvw, u256_t m07, u256_t m815) {u32 a=(u32)cvw.w0, b=(u32)(cvw.w0>>32u), c=(u32)cvw.w1, d=(u32)(cvw.w1>>32u);u32 e=(u32)cvw.w2, f=(u32)(cvw.w2>>32u), g=(u32)cvw.w3, h=(u32)(cvw.w3>>32u);C39_W0=(u32)m07.w0; C39_W1=(u32)(m07.w0>>32u); C39_W2=(u32)m07.w1; C39_W3=(u32)(m07.w1>>32u);C39_W4=(u32)m07.w2; C39_W5=(u32)(m07.w2>>32u); C39_W6=(u32)m07.w3; C39_W7=(u32)(m07.w3>>32u);C39_W8=(u32)m815.w0; C39_W9=(u32)(m815.w0>>32u); C39_W10=(u32)m815.w1; C39_W11=(u32)(m815.w1>>32u);C39_W12=(u32)m815.w2; C39_W13=(u32)(m815.w2>>32u); C39_W14=(u32)m815.w3; C39_W15=(u32)(m815.w3>>32u);C39_STEP(0x428a2f98u,C39_W0); C39_STEP(0x71374491u,C39_W1); C39_STEP(0xb5c0fbcfu,C39_W2); C39_STEP(0xe9b5dba5u,C39_W3);C39_STEP(0x3956c25bu,C39_W4); C39_STEP(0x59f111f1u,C39_W5); C39_STEP(0x923f82a4u,C39_W6); C39_STEP(0xab1c5ed5u,C39_W7);C39_STEP(0xd807aa98u,C39_W8); C39_STEP(0x12835b01u,C39_W9); C39_STEP(0x243185beu,C39_W10); C39_STEP(0x550c7dc3u,C39_W11);C39_STEP(0x72be5d74u,C39_W12); C39_STEP(0x80deb1feu,C39_W13); C39_STEP(0x9bdc06a7u,C39_W14); C39_STEP(0xc19bf174u,C39_W15);
C39_STEP(0xe49b69c1u,C39_ADV(0,1,9,14)); C39_STEP(0xefbe4786u,C39_ADV(1,2,10,15)); C39_STEP(0x0fc19dc6u,C39_ADV(2,3,11,0));C39_STEP(0x240ca1ccu,C39_ADV(3,4,12,1)); C39_STEP(0x2de92c6fu,C39_ADV(4,5,13,2)); C39_STEP(0x4a7484aau,C39_ADV(5,6,14,3));C39_STEP(0x5cb0a9dcu,C39_ADV(6,7,15,4)); C39_STEP(0x76f988dau,C39_ADV(7,8,0,5)); C39_STEP(0x983e5152u,C39_ADV(8,9,1,6));C39_STEP(0xa831c66du,C39_ADV(9,10,2,7)); C39_STEP(0xb00327c8u,C39_ADV(10,11,3,8)); C39_STEP(0xbf597fc7u,C39_ADV(11,12,4,9));C39_STEP(0xc6e00bf3u,C39_ADV(12,13,5,10)); C39_STEP(0xd5a79147u,C39_ADV(13,14,6,11)); C39_STEP(0x06ca6351u,C39_ADV(14,15,7,12));C39_STEP(0x14292967u,C39_ADV(15,0,8,13)); C39_STEP(0x27b70a85u,C39_ADV(0,1,9,14)); C39_STEP(0x2e1b2138u,C39_ADV(1,2,10,15));C39_STEP(0x4d2c6dfcu,C39_ADV(2,3,11,0)); C39_STEP(0x53380d13u,C39_ADV(3,4,12,1)); C39_STEP(0x650a7354u,C39_ADV(4,5,13,2));C39_STEP(0x766a0abbu,C39_ADV(5,6,14,3)); C39_STEP(0x81c2c92eu,C39_ADV(6,7,15,4));return u256_mk4(pk2((u32)cvw.w0+a,(u32)(cvw.w0>>32u)+b), pk2((u32)cvw.w1+c,(u32)(cvw.w1>>32u)+d),pk2((u32)cvw.w2+e,(u32)(cvw.w2>>32u)+f), pk2((u32)cvw.w3+g,(u32)(cvw.w3>>32u)+h));}
#undef C39_STEP
#undef C39_ADV
ALWAYS_INLINE void compress39_cv_reg(void) { C39_CV_OUT = compress39_online_body(IV_256, C39_CV_IN0, C39_CV_IN1); }NOINLINE void compress39_ver_reg(void) { C39_VER_OUT = compress39_online_body(C39_VER_CVW, C39_VER_M07, C39_VER_M815); }
#define N2_ vn128
#define X2_ vx128
#define XN2_ vxn128
#define A2_ va128
#define D2_ vd128
#define NL_(i) NLANE128_##i.v
#define S1_LO(i,c) S1_AF=add8(S1_C9LO7,c); S1_A0L##i=and8(S1_AF,0x7fu); S1_C7=(u1)(S1_AF>>7); S1_EF=add8(S1_A0L##i,S1_CE0LO7); S1_E0L##i=and8(S1_EF,0x7fu); S1_E7=(u1)(S1_EF>>7); S1_TC##i=S1_C7; S1_TE##i=s1_x1(S1_C7,S1_E7)
#define S1_TS(i) S1_TSC##i=and8(sub8(add8(S1_K54,S1_A0L##i),add8(xor8(S1_A6,and8(S1_A0L##i,S1_X6)),xor8(S1_V6,and8(S1_E0L##i,S1_46)))),0x3fu)
#define T3_(op,d,a,b) W_T0_##d=op(W_T0_##a,W_T0_##b); W_T1_##d=op(W_T1_##a,W_T1_##b); W_T2_##d=op(W_T2_##a,W_T2_##b)
#define T3N_(d) W_T0_##d=N2_(W_T0_##d); W_T1_##d=N2_(W_T1_##d); W_T2_##d=N2_(W_T2_##d)
#define T3R_(op,d,a) W_T0_##d=op(W_T0_##a,R4); W_T1_##d=op(W_T1_##a,R5); W_T2_##d=op(W_T2_##a,R6)
#define S1_A14(b,n) if((u1)((S1P_C9>>b)&1u)){W_A##b##_0=XN2_(NL_(n),C_A);C_A=D2_(NL_(n),C_A);W_A##b##_1=XN2_(NL_(n),C_B);C_B=D2_(NL_(n),C_B);}else{W_A##b##_0=X2_(NL_(n),C_A);C_A=A2_(NL_(n),C_A);W_A##b##_1=X2_(NL_(n),C_B);C_B=A2_(NL_(n),C_B);}
#define S1_P2(b,s) if((S1P_C9>>b)&1u){W_P##s##_0=XN2_(W_P##s##_0,C8_0);W_P##s##_1=XN2_(W_P##s##_1,C8_1);}else{W_P##s##_0=X2_(W_P##s##_0,C8_0);C8_0=V128Z;W_P##s##_1=X2_(W_P##s##_1,C8_1);C8_1=V128Z;}
#define S1_H6(i) if((S1P_HI6>>i)&1u){T3_(XN2_,Q##i,Q##i,C12);}else{W_T0_Q##i=X2_(W_T0_Q##i,W_T0_C12);W_T0_C12=V128Z;W_T1_Q##i=X2_(W_T1_Q##i,W_T1_C12);W_T1_C12=V128Z;W_T2_Q##i=X2_(W_T2_Q##i,W_T2_C12);W_T2_C12=V128Z;}
#define S1_CE(b,d0,d1,d2) if((u1)((S1P_CE0>>b)&1u)){d0=XN2_(R1,W_T0_CE);W_T0_CE=D2_(R1,W_T0_CE);d1=XN2_(R2,W_T1_CE);W_T1_CE=D2_(R2,W_T1_CE);d2=XN2_(R3,W_T2_CE);W_T2_CE=D2_(R3,W_T2_CE);}else{d0=X2_(R1,W_T0_CE);W_T0_CE=A2_(R1,W_T0_CE);d1=X2_(R2,W_T1_CE);W_T1_CE=A2_(R2,W_T1_CE);d2=X2_(R3,W_T2_CE);W_T2_CE=A2_(R3,W_T2_CE);}
#define S1_E1(b,p) if((u1)((S1P_CE0>>b)&1u)){R4=XN2_(W_T0_##p,W_T0_CE);W_T0_CE=D2_(W_T0_##p,W_T0_CE);R5=XN2_(W_T1_##p,W_T1_CE);W_T1_CE=D2_(W_T1_##p,W_T1_CE);R6=XN2_(W_T2_##p,W_T2_CE);W_T2_CE=D2_(W_T2_##p,W_T2_CE);}else{R4=X2_(W_T0_##p,W_T0_CE);W_T0_CE=A2_(W_T0_##p,W_T0_CE);R5=X2_(W_T1_##p,W_T1_CE);W_T1_CE=A2_(W_T1_##p,W_T1_CE);R6=X2_(W_T2_##p,W_T2_CE);W_T2_CE=A2_(W_T2_##p,W_T2_CE);}
#define S1_S4(r,op,q4,q0,c12) r=op(W_T0_CA,W_T0_CE);R5=X2_(W_T0_CA,W_T0_CE);W_T0_Q4=q4;W_T0_Q0=q0;W_T0_C12=c12;r=op(W_T1_CA,W_T1_CE);R5=X2_(W_T1_CA,W_T1_CE);W_T1_Q4=q4;W_T1_Q0=q0;W_T1_C12=c12;r=op(W_T2_CA,W_T2_CE);R5=X2_(W_T2_CA,W_T2_CE);W_T2_Q4=q4;W_T2_Q0=q0;W_T2_C12=c12
#define S1_Q3(xop,aop) R6=X2_(W_T0_P3,W_T0_Q3);W_T0_EQ3_0=xop(R6,R0);W_T0_EQ3_1=xop(R6,R3);R0=aop(W_T0_P3,W_T0_Q3);R3=aop(N2_(W_T0_P3),W_T0_Q3);R6=X2_(W_T1_P3,W_T1_Q3);W_T1_EQ3_0=xop(R6,R1);W_T1_EQ3_1=xop(R6,R4);R1=aop(W_T1_P3,W_T1_Q3);R4=aop(N2_(W_T1_P3),W_T1_Q3);R6=X2_(W_T2_P3,W_T2_Q3);W_T2_EQ3_0=xop(R6,R2);W_T2_EQ3_1=xop(R6,R5);R2=aop(W_T2_P3,W_T2_Q3);R5=aop(N2_(W_T2_P3),W_T2_Q3)
#define S1_F0_LO6 0x03u
static const u128_t V128Z_C = {.v = {0ULL, 0ULL}};static const u128_t V128O_C = {.v = {~0ULL, ~0ULL}};
#define V128Z V128Z_C.v
#define V128O V128O_C.v
static const u128_t NLANE128_0 = {.v = {0x5555555555555555ULL, 0x5555555555555555ULL}};static const u128_t NLANE128_1 = {.v = {0x3333333333333333ULL, 0x3333333333333333ULL}};static const u128_t NLANE128_2 = {.v = {0x0f0f0f0f0f0f0f0fULL, 0x0f0f0f0f0f0f0f0fULL}};static const u128_t NLANE128_3 = {.v = {0x00ff00ff00ff00ffULL, 0x00ff00ff00ff00ffULL}};static const u128_t NLANE128_4 = {.v = {0x0000ffff0000ffffULL, 0x0000ffff0000ffffULL}};static const u128_t NLANE128_5 = {.v = {0x00000000ffffffffULL, 0x00000000ffffffffULL}};static const u128_t NLANE128_6 = {.v = {0xffffffffffffffffULL, 0x0000000000000000ULL}};static u128_t S1_OUT_0, S1_OUT_1, S1_OUT_2, S1_OUT_3, S1_OUT_4, S1_OUT_5, S1_OUT_6, S1_OUT_7;static volatile u32 S1P_CV5, S1P_C0X1, S1P_C0A1, S1P_C4X5, S1P_CE0, S1P_C9, S1P_C9E, S1P_CX0;static volatile u16 S1P_SH;static volatile u8 S1P_A10B, S1P_S10S, S1P_LO7, S1P_HI6;static volatile u1 S1P_P10, S1P_A10E, S1P_P18, S1P_PG, S1P_SLW;static volatile u8 S1_C9LO7, S1_CE0LO7, S1_AF, S1_EF;static volatile u8 S1_A0L0, S1_A0L1, S1_A0L2, S1_A0L3, S1_A0L4, S1_A0L5, S1_A0L6, S1_A0L7;static volatile u8 S1_E0L0, S1_E0L1, S1_E0L2, S1_E0L3, S1_E0L4, S1_E0L5, S1_E0L6, S1_E0L7;
static volatile u8 S1_X6, S1_A6, S1_46, S1_V6, S1_K54, S1_SL2;static volatile u8 S1_TSC0, S1_TSC1, S1_TSC2, S1_TSC3;static volatile u1 S1_C9B7, S1_CE0B7, S1_C7, S1_E7, S1_HI, S1_P0SC, S1_T0, S1_T1, S1_T2, S1_T3, S1_C1SC;static volatile u1 S1_TC0, S1_TE0, S1_TC1, S1_TE1, S1_TC2, S1_TE2, S1_TC3, S1_TE3;static volatile u1 S1_TC4, S1_TE4, S1_TC5, S1_TE5, S1_TC6, S1_TE6, S1_TC7, S1_TE7;static volatile u128_v W_A7_0,W_A7_1,W_A8_0,W_A8_1,W_A9_0,W_A9_1,W_CA10_0,W_CA10_1,W_A14_0,W_A15_0,W_A16_0,W_A17_0,W_A18_0,W_CA18_0,W_A14_1,W_A15_1,W_A16_1,W_A17_1,W_A18_1,W_CA18_1,W_P0_0,W_P1_0,W_P2_0,W_P3_0,W_P4_0,W_P5_0,W_P0_1,W_P1_1,W_P2_1,W_P3_1,W_P4_1,W_P5_1,W_T0_P0,W_T0_P1,W_T0_P2,W_T0_P3,W_T0_P4,W_T0_P5,W_T1_P0,W_T1_P1,W_T1_P2,W_T1_P3,W_T1_P4,W_T1_P5,W_T2_P0,W_T2_P1,W_T2_P2,W_T2_P3,W_T2_P4,W_T2_P5,W_T0_Q0,W_T0_Q1,W_T0_Q2,W_T0_Q3,W_T0_Q4,W_T0_Q5,W_T0_CE,W_T0_CA,W_T0_C12,W_T1_Q0,W_T1_Q1,W_T1_Q2,W_T1_Q3,W_T1_Q4,W_T1_Q5,W_T1_CE,W_T1_CA,W_T1_C12,W_T2_Q0,W_T2_Q1,W_T2_Q2,W_T2_Q3,W_T2_Q4,W_T2_Q5,W_T2_CE,W_T2_CA,W_T2_C12,W_T0_Q01_0,W_T0_Q01_1,W_T0_EQ2,W_T0_EQ3_0,W_T0_EQ3_1,W_T0_EQ4_0,W_T0_EQ4_1,W_T0_X5,W_T1_Q01_0,W_T1_Q01_1,W_T1_EQ2,W_T1_EQ3_0,W_T1_EQ3_1,W_T1_EQ4_0,W_T1_EQ4_1,W_T1_X5,
W_T2_Q01_0,W_T2_Q01_1,W_T2_EQ2,W_T2_EQ3_0,W_T2_EQ3_1,W_T2_EQ4_0,W_T2_EQ4_1,W_T2_X5;ALWAYS_INLINE void s1_v20_u128_prep(void) {S1P_C9E = S1P_C9 ^ 0x2000u;S1P_P10 = (u1)(((S1P_C9E >> 10) & (S1P_C9E >> 11) & (S1P_C9E >> 12)) & 1u);S1P_A10B = xor8((u8)((S1P_C9E >> 10) & 0xfu), 8u);S1P_A10E = (u1)(S1P_A10B == 15u);S1P_S10S = add8(S1P_A10B, (u8)((S1P_CE0 >> 10) & 0xfu));S1P_P18 = (u1)(((S1P_C9 >> 18) & (S1P_C9 >> 19) & (S1P_C9 >> 20) & (S1P_C9 >> 21)) & 1u);S1P_SH = add16((u16)((S1P_C9 >> 18) & 0x1fffu), (u16)((S1P_CE0 >> 18) & 0x1fffu));S1P_LO7 = (u8)(S1P_SH & 0x7fu);S1P_HI6 = (u8)((S1P_SH >> 7) & 0x3fu);S1P_PG = (u1)(S1P_LO7 >= 126u);S1P_SLW = s1_o1(s1_o1(S1P_P10, S1P_P18), S1P_PG);}ALWAYS_INLINE u128_v s1_epil_u128_1blk(u8 a0_lo, u8 e0_lo, u8 T_sc, u128_v p4, u128_v q4, u128_v x5,u128_v q01_0, u128_v q01_1, u128_v eq2_0,u128_v eq3_0, u128_v eq3_1, u128_v eq4_0, u128_v eq4_1) {u128_v q, e3, e4, c5, eq5;if ((e0_lo >> 6) & 1u) { q = q01_1; } else { q = q01_0; }if ((a0_lo >> 4) & 1u) { q = A2_(q, N2_(eq2_0)); e3 = eq3_1; } else { q = A2_(q, eq2_0); e3 = eq3_0; }if ((a0_lo >> 5) & 1u) { q = A2_(q, N2_(e3)); e4 = eq4_1; } else { q = A2_(q, e3); e4 = eq4_0; }if ((a0_lo >> 6) & 1u) {
if ((T_sc >> 4) & 1u) { q = A2_(q, N2_(e4)); c5 = A2_(N2_(p4), q4); }
else { q = A2_(q, e4); c5 = D2_(N2_(p4), q4); }} else {if ((T_sc >> 4) & 1u) { q = A2_(q, e4); c5 = A2_(p4, q4); }
else { q = A2_(q, N2_(e4)); c5 = D2_(p4, q4); }}if ((T_sc >> 5) & 1u) { eq5 = X2_(x5, c5); } else { eq5 = XN2_(x5, c5); }return A2_(q, eq5);}NOINLINE void s1_v20_u128_8blk(void) {u128_v R0,R1,R2,R3,R4,R5,R6,R7,C8_0,C8_1,C9_0,C9_1,C_A,C_B;S1_C9LO7 = (u8)(S1P_C9 & 0x7fu); S1_CE0LO7 = (u8)(S1P_CE0 & 0x7fu);S1_C9B7 = (u1)((S1P_C9 >> 7) & 1u); S1_CE0B7 = (u1)((S1P_CE0 >> 7) & 1u);if (S1_CE0B7) { R0 = V128O; } else { R0 = V128Z; }if (S1_C9B7) {W_A7_0 = N2_(NL_(0)); W_A7_1 = NL_(0);if ((u1)((S1P_C9 >> 8) & 1u)) { W_A8_0 = XN2_(NL_(1),NL_(0)); C9_0 = D2_(NL_(1),NL_(0)); W_A8_1 = NL_(1); C9_1 = V128O; }
else { W_A8_0 = X2_(NL_(1),NL_(0)); C9_0 = A2_(NL_(1),NL_(0)); W_A8_1 = N2_(NL_(1)); C9_1 = NL_(1); }} else {W_A7_0 = NL_(0); W_A7_1 = N2_(NL_(0));if ((u1)((S1P_C9 >> 8) & 1u)) { W_A8_0 = N2_(NL_(1)); C9_0 = NL_(1); W_A8_1 = XN2_(NL_(1),NL_(0)); C9_1 = D2_(NL_(1),NL_(0)); }
else { W_A8_0 = NL_(1); C9_0 = V128Z; W_A8_1 = X2_(NL_(1),NL_(0)); C9_1 = A2_(NL_(1),NL_(0)); }}if ((u1)((S1P_C9 >> 9) & 1u)) { W_A9_0 = XN2_(NL_(2),C9_0); W_CA10_0 = D2_(NL_(2),C9_0); W_A9_1 = XN2_(NL_(2),C9_1); W_CA10_1 = D2_(NL_(2),C9_1); }
else { W_A9_0 = X2_(NL_(2),C9_0); W_CA10_0 = A2_(NL_(2),C9_0); W_A9_1 = X2_(NL_(2),C9_1); W_CA10_1 = A2_(NL_(2),C9_1); }S1_HI = (u1)(add8(S1_C9LO7, S1_CE0LO7) >> 7);S1_LO(0,0x75u); S1_LO(1,0x65u); S1_LO(2,0x55u); S1_LO(3,0x45u);S1_LO(4,0x35u); S1_LO(5,0x25u); S1_LO(6,0x15u); S1_LO(7,0x05u);if (S1_HI) { R1=W_A7_1; R2=W_A8_1; R3=W_A9_1; W_T0_CA=W_CA10_1; }
else { R1=W_A7_0; R2=W_A8_0; R3=W_A9_0; W_T0_CA=W_CA10_0; }if (s1_x1(S1_CE0B7, S1_HI)) { W_T0_Q1=N2_(R1); W_T0_CE=R1; } else { W_T0_Q1=R1; W_T0_CE=R0; }W_T1_CA=W_CA10_0; if (not1(S1_CE0B7)) { W_T1_Q1=N2_(W_A7_0); W_T1_CE=W_A7_0; } else { W_T1_Q1=W_A7_0; W_T1_CE=V128O; }W_T2_CA=W_CA10_1; if (S1_CE0B7) { W_T2_Q1=N2_(W_A7_1); W_T2_CE=W_A7_1; } else { W_T2_Q1=W_A7_1; W_T2_CE=V128Z; }if ((u1)((S1P_CE0>>8)&1u)) { W_T0_Q2=XN2_(R2,W_T0_CE); W_T0_CE=D2_(R2,W_T0_CE); W_T1_Q2=XN2_(W_A8_0,W_T1_CE); W_T1_CE=D2_(W_A8_0,W_T1_CE); W_T2_Q2=XN2_(W_A8_1,W_T2_CE); W_T2_CE=D2_(W_A8_1,W_T2_CE); }
else { W_T0_Q2=X2_(R2,W_T0_CE); W_T0_CE=A2_(R2,W_T0_CE); W_T1_Q2=X2_(W_A8_0,W_T1_CE); W_T1_CE=A2_(W_A8_0,W_T1_CE); W_T2_Q2=X2_(W_A8_1,W_T2_CE); W_T2_CE=A2_(W_A8_1,W_T2_CE); }if ((u1)((S1P_CE0>>9)&1u)) { W_T0_Q3=XN2_(R3,W_T0_CE); W_T0_CE=D2_(R3,W_T0_CE); W_T1_Q3=XN2_(W_A9_0,W_T1_CE); W_T1_CE=D2_(W_A9_0,W_T1_CE); W_T2_Q3=XN2_(W_A9_1,W_T2_CE); W_T2_CE=D2_(W_A9_1,W_T2_CE); }
else { W_T0_Q3=X2_(R3,W_T0_CE); W_T0_CE=A2_(R3,W_T0_CE); W_T1_Q3=X2_(W_A9_0,W_T1_CE); W_T1_CE=A2_(W_A9_0,W_T1_CE); W_T2_Q3=X2_(W_A9_1,W_T2_CE); W_T2_CE=A2_(W_A9_1,W_T2_CE); }if (!S1P_SLW || !S1P_A10E) {S1_SL2 = and8(S1P_S10S, 3u);if (S1_SL2 & 2u) { if (S1_SL2 & 1u) { S1_S4(R4,D2_,N2_(R5),N2_(R4),R4); } else { S1_S4(R6,A2_,R5,N2_(R6),R6); } }
else { if (S1_SL2 & 1u) { S1_S4(R4,D2_,N2_(R5),R4,V128Z); } else { S1_S4(R6,A2_,R5,R6,V128Z); } }W_T0_Q5=W_T0_Q0; W_T1_Q5=W_T1_Q0; W_T2_Q5=W_T2_Q0;if ((S1P_S10S>>2)&1u) { T3_(XN2_,Q1,Q1,C12); } else { W_T0_Q1=X2_(W_T0_Q1,W_T0_C12); W_T0_C12=V128Z; W_T1_Q1=X2_(W_T1_Q1,W_T1_C12); W_T1_C12=V128Z; W_T2_Q1=X2_(W_T2_Q1,W_T2_C12); W_T2_C12=V128Z; }if ((S1P_S10S>>3)&1u) { T3_(XN2_,Q2,Q2,C12); } else { W_T0_Q2=X2_(W_T0_Q2,W_T0_C12); W_T0_C12=V128Z; W_T1_Q2=X2_(W_T1_Q2,W_T1_C12); W_T1_C12=V128Z; W_T2_Q2=X2_(W_T2_Q2,W_T2_C12); W_T2_C12=V128Z; }if ((S1P_S10S>>4)&1u) { W_T0_CE=V128O; W_T1_CE=V128O; W_T2_CE=V128O; } else { W_T0_CE=W_T0_C12; W_T1_CE=W_T1_C12; W_T2_CE=W_T2_C12; }} else {R1=N2_(W_T0_CA); R2=N2_(W_T1_CA); R3=N2_(W_T2_CA);S1_CE(10,W_T0_Q4,W_T1_Q4,W_T2_Q4); S1_CE(11,W_T0_Q0,W_T1_Q0,W_T2_Q0);W_T0_Q5=W_T0_Q0; W_T1_Q5=W_T1_Q0; W_T2_Q5=W_T2_Q0;S1_CE(12,R4,R5,R6); T3R_(X2_,Q1,Q1); S1_CE(13,R4,R5,R6); T3R_(X2_,Q2,Q2);}if (!S1P_SLW || !S1P_A10E) {if ((u1)((S1P_C9>>14)&1u)) { R4=N2_(NL_(3)); R5=NL_(3); } else { R4=NL_(3); R5=V128Z; }W_A14_0=R4; W_A14_1=R4;
if ((u1)((S1P_C9>>15)&1u)) { R4=XN2_(NL_(4),R5); R5=D2_(NL_(4),R5); } else { R4=X2_(NL_(4),R5); R5=A2_(NL_(4),R5); } W_A15_0=R4; W_A15_1=R4;if ((u1)((S1P_C9>>16)&1u)) { R4=XN2_(NL_(5),R5); R5=D2_(NL_(5),R5); } else { R4=X2_(NL_(5),R5); R5=A2_(NL_(5),R5); } W_A16_0=R4; W_A16_1=R4;if ((u1)((S1P_C9>>17)&1u)) { R4=XN2_(NL_(6),R5); R5=D2_(NL_(6),R5); } else { R4=X2_(NL_(6),R5); R5=A2_(NL_(6),R5); } W_A17_0=R4; W_A17_1=R4;W_CA18_0=R5; W_CA18_1=R5; if ((S1P_C9>>18)&1u) { R6 = N2_(R5); } else { R6 = R5; } W_A18_0=R6; W_A18_1=R6;} else {C_A=W_CA10_0; C_B=W_CA10_1; S1_A14(14,3); S1_A14(15,4); S1_A14(16,5); S1_A14(17,6);W_CA18_0=C_A; W_CA18_1=C_B; if ((S1P_C9>>18)&1u) { W_A18_0=N2_(C_A); W_A18_1=N2_(C_B); } else { W_A18_0=C_A; W_A18_1=C_B; }}if (S1_HI) { W_T0_P1=W_A14_1; W_T0_P2=W_A15_1; W_T0_P3=W_A16_1; W_T0_P4=W_A17_1; W_T0_CA=W_CA18_1; }
else { W_T0_P1=W_A14_0; W_T0_P2=W_A15_0; W_T0_P3=W_A16_0; W_T0_P4=W_A17_0; W_T0_CA=W_CA18_0; }W_T1_P1=W_A14_0; W_T1_P2=W_A15_0; W_T1_P3=W_A16_0; W_T1_P4=W_A17_0; W_T1_CA=W_CA18_0;W_T2_P1=W_A14_1; W_T2_P2=W_A15_1; W_T2_P3=W_A16_1; W_T2_P4=W_A17_1; W_T2_CA=W_CA18_1;S1_E1(14,P1); T3R_(X2_,Q3,Q3); S1_E1(15,P2); T3R_(X2_,Q4,Q4);if ((u1)((S1P_CE0>>16)&1u)) { R4=XN2_(W_T0_P3,W_T0_CE); R5=XN2_(W_T1_P3,W_T1_CE); R6=XN2_(W_T2_P3,W_T2_CE); }
else { R4=X2_(W_T0_P3,W_T0_CE); R5=X2_(W_T1_P3,W_T1_CE); R6=X2_(W_T2_P3,W_T2_CE); }T3R_(X2_,Q5,Q5);if (S1P_SLW && S1P_PG) {if ((u1)((S1P_CE0>>16)&1u)) { T3_(D2_,CE,P3,CE); } else { T3_(A2_,CE,P3,CE); }if ((u1)((S1P_CE0>>17)&1u)) { T3_(D2_,CE,P4,CE); } else { T3_(A2_,CE,P4,CE); }}if (!S1P_SLW || !S1P_A10E) { W_P5_0=X2_(W_A7_0,W_A18_0); W_P5_1=N2_(W_P5_0); }
else { W_P5_0=X2_(W_A7_0,W_A18_0); W_P5_1=X2_(W_A7_1,W_A18_1); }W_P1_0=W_A14_0; W_P2_0=W_A15_0; W_P3_0=W_A16_0; W_P4_0=W_A17_0;W_P1_1=W_A14_1; W_P2_1=W_A15_1; W_P3_1=W_A16_1; W_P4_1=W_A17_1;if (S1P_SLW && S1P_P18) {C8_0=W_CA18_0; C8_1=W_CA18_1;if ((S1P_C9>>22)&1u) { R2=N2_(C8_0); R3=N2_(C8_1); } else { R2=C8_0; C8_0=V128Z; R3=C8_1; C8_1=V128Z; }S1_P2(23,1); S1_P2(24,2); S1_P2(25,3); S1_P2(26,4);if ((S1P_C9>>27)&1u) { W_P5_0=XN2_(W_P5_0,C8_0); W_P5_1=XN2_(W_P5_1,C8_1); } else { W_P5_0=X2_(W_P5_0,C8_0); W_P5_1=X2_(W_P5_1,C8_1); }if (S1P_P10) { if ((S1P_C9E>>13)&1u) { W_P0_0=X2_(W_CA10_0,R2); W_P0_1=X2_(W_CA10_1,R3); } else { W_P0_0=XN2_(W_CA10_0,R2); W_P0_1=XN2_(W_CA10_1,R3); } }
else { if ((S1P_C9E>>13)&1u) { W_P0_0=R2; W_P0_1=R3; } else { W_P0_0=N2_(R2); W_P0_1=N2_(R3); } }if ((S1_A0L0>>2)&1u) { W_P0_0=N2_(W_P0_0); W_P0_1=N2_(W_P0_1); }} else {if ((S1P_C9>>23)&1u) { W_P1_0=N2_(W_P1_0); W_P1_1=N2_(W_P1_1); }if ((S1P_C9>>24)&1u) { W_P2_0=N2_(W_P2_0); W_P2_1=N2_(W_P2_1); }if ((S1P_C9>>25)&1u) { W_P3_0=N2_(W_P3_0); W_P3_1=N2_(W_P3_1); }if ((S1P_C9>>26)&1u) { W_P4_0=N2_(W_P4_0); W_P4_1=N2_(W_P4_1); }if ((S1P_C9>>27)&1u) { W_P5_0=N2_(W_P5_0); W_P5_1=N2_(W_P5_1); }if (S1P_SLW && S1P_P10) {S1_P0SC = (u1)(((S1_A0L0>>2)^(S1P_C9E>>13)^(S1P_C9>>22))&1u);if (S1_P0SC) { W_P0_0=W_CA10_0; W_P0_1=W_CA10_1; } else { W_P0_0=N2_(W_CA10_0); W_P0_1=N2_(W_CA10_1); }} else {S1_P0SC = (u1)(((S1_A0L0>>2)^(S1P_C9E>>13)^1u^(S1P_C9>>22))&1u);}}if ((S1_A0L0>>3)&1u) { W_P1_0=N2_(W_P1_0); W_P1_1=N2_(W_P1_1); }if (S1P_SLW && S1P_PG) {if ((u1)(S1P_LO7&1u)) { T3_(D2_,C12,CA,CE); } else { T3_(A2_,C12,CA,CE); }S1_H6(0); S1_H6(1); S1_H6(2); S1_H6(3); S1_H6(4);if ((S1P_HI6>>5)&1u) { T3_(XN2_,Q5,Q5,C12); } else { T3_(X2_,Q5,Q5,C12); }} else {if ((S1P_HI6>>0)&1u) { T3N_(Q0); } if ((S1P_HI6>>1)&1u) { T3N_(Q1); } if ((S1P_HI6>>2)&1u) { T3N_(Q2); }
if ((S1P_HI6>>3)&1u) { T3N_(Q3); } if ((S1P_HI6>>4)&1u) { T3N_(Q4); } if ((S1P_HI6>>5)&1u) { T3N_(Q5); }}if (S1_HI) { W_T0_P0=W_P0_1; W_T0_P1=W_P1_1; W_T0_P2=W_P2_1; W_T0_P3=W_P3_1; W_T0_P4=W_P4_1; W_T0_P5=W_P5_1; }
else { W_T0_P0=W_P0_0; W_T0_P1=W_P1_0; W_T0_P2=W_P2_0; W_T0_P3=W_P3_0; W_T0_P4=W_P4_0; W_T0_P5=W_P5_0; }W_T1_P0=W_P0_0; W_T1_P1=W_P1_0; W_T1_P2=W_P2_0; W_T1_P3=W_P3_0; W_T1_P4=W_P4_0; W_T1_P5=W_P5_0;W_T2_P0=W_P0_1; W_T2_P1=W_P1_1; W_T2_P2=W_P2_1; W_T2_P3=W_P3_1; W_T2_P4=W_P4_1; W_T2_P5=W_P5_1;S1_X6=(u8)(S1P_C0X1&0x3fu); S1_A6=(u8)(S1P_C0A1&0x3fu); S1_46=(u8)(S1P_C4X5&0x3fu); S1_V6=(u8)(S1P_CV5&0x3fu);S1_K54=sub8((u8)S1_F0_LO6, (u8)(S1P_CX0&0x3fu));S1_TS(0); S1_TS(1); S1_TS(2); S1_TS(3);S1_T0=(u1)(S1_TSC0&1u); S1_T1=(u1)((S1_TSC0>>1)&1u); S1_T2=(u1)((S1_TSC0>>2)&1u); S1_T3=(u1)((S1_TSC0>>3)&1u);if (!S1P_SLW || (!S1P_P10 && !S1P_P18)) {if (s1_x1(S1_P0SC,S1_T0)) { R0=W_T0_Q0; R1=W_T1_Q0; R2=W_T2_Q0; } else { R0=N2_(W_T0_Q0); R1=N2_(W_T1_Q0); R2=N2_(W_T2_Q0); }S1_C1SC=(u1)(not1(S1_T0)&S1_P0SC);if (s1_x1(S1_T1,S1_C1SC)) { R3=X2_(W_T0_P1,W_T0_Q1); R4=X2_(W_T1_P1,W_T1_Q1); R5=X2_(W_T2_P1,W_T2_Q1); }
else { R3=XN2_(W_T0_P1,W_T0_Q1); R4=XN2_(W_T1_P1,W_T1_Q1); R5=XN2_(W_T2_P1,W_T2_Q1); }} else {R3=X2_(W_T0_P1,W_T0_Q1); R4=X2_(W_T1_P1,W_T1_Q1); R5=X2_(W_T2_P1,W_T2_Q1);if (S1_T0) { R0=X2_(W_T0_P0,W_T0_Q0); R1=X2_(W_T1_P0,W_T1_Q0); R2=X2_(W_T2_P0,W_T2_Q0); if (!S1_T1) { R3=N2_(R3); R4=N2_(R4); R5=N2_(R5); } }
else { R0=XN2_(W_T0_P0,W_T0_Q0); R1=XN2_(W_T1_P0,W_T1_Q0); R2=XN2_(W_T2_P0,W_T2_Q0);if (S1_T1) { R3=X2_(R3,W_T0_P0); R4=X2_(R4,W_T1_P0); R5=X2_(R5,W_T2_P0); }
else { R3=XN2_(R3,W_T0_P0); R4=XN2_(R4,W_T1_P0); R5=XN2_(R5,W_T2_P0); } }}W_T0_Q01_0=A2_(R0,R3); W_T0_Q01_1=A2_(N2_(R0),R3);W_T1_Q01_0=A2_(R1,R4); W_T1_Q01_1=A2_(N2_(R1),R4);W_T2_Q01_0=A2_(R2,R5); W_T2_Q01_1=A2_(N2_(R2),R5);if (S1_T1) { R0=A2_(W_T0_P1,W_T0_Q1); R1=A2_(W_T1_P1,W_T1_Q1); R2=A2_(W_T2_P1,W_T2_Q1); }
else { R0=D2_(W_T0_P1,W_T0_Q1); R1=D2_(W_T1_P1,W_T1_Q1); R2=D2_(W_T2_P1,W_T2_Q1); }R3=X2_(W_T0_P2,W_T0_Q2); R4=X2_(W_T1_P2,W_T1_Q2); R5=X2_(W_T2_P2,W_T2_Q2);if (S1_T2) { W_T0_EQ2=X2_(R3,R0); W_T1_EQ2=X2_(R4,R1); W_T2_EQ2=X2_(R5,R2); R0=A2_(W_T0_P2,W_T0_Q2); R3=A2_(N2_(W_T0_P2),W_T0_Q2); R1=A2_(W_T1_P2,W_T1_Q2); R4=A2_(N2_(W_T1_P2),W_T1_Q2); R2=A2_(W_T2_P2,W_T2_Q2); R5=A2_(N2_(W_T2_P2),W_T2_Q2); }
else { W_T0_EQ2=XN2_(R3,R0); W_T1_EQ2=XN2_(R4,R1); W_T2_EQ2=XN2_(R5,R2); R0=D2_(W_T0_P2,W_T0_Q2); R3=D2_(N2_(W_T0_P2),W_T0_Q2); R1=D2_(W_T1_P2,W_T1_Q2); R4=D2_(N2_(W_T1_P2),W_T1_Q2); R2=D2_(W_T2_P2,W_T2_Q2); R5=D2_(N2_(W_T2_P2),W_T2_Q2); }if (S1_T3) { S1_Q3(X2_,A2_); } else { S1_Q3(XN2_,D2_); }R7=X2_(W_T0_P4,W_T0_Q4); W_T0_EQ4_0=X2_(R7,R0); W_T0_EQ4_1=X2_(R7,R3); W_T0_X5=X2_(W_T0_P5,W_T0_Q5);R7=X2_(W_T1_P4,W_T1_Q4); W_T1_EQ4_0=X2_(R7,R1); W_T1_EQ4_1=X2_(R7,R4); W_T1_X5=X2_(W_T1_P5,W_T1_Q5);R7=X2_(W_T2_P4,W_T2_Q4); W_T2_EQ4_0=X2_(R7,R2); W_T2_EQ4_1=X2_(R7,R5); W_T2_X5=X2_(W_T2_P5,W_T2_Q5);
#define S1_EP(B,TSC,T) s1_epil_u128_1blk(S1_A0L##B,S1_E0L##B,TSC,W_T##T##_P4,W_T##T##_Q4,W_T##T##_X5,W_T##T##_Q01_0,W_T##T##_Q01_1,W_T##T##_EQ2,W_T##T##_EQ3_0,W_T##T##_EQ3_1,W_T##T##_EQ4_0,W_T##T##_EQ4_1)
#define S1_DO_BLK(B,TSC) do { if(!S1_TE##B){S1_OUT_##B.v=S1_EP(B,TSC,0);}else if(S1_TC##B){S1_OUT_##B.v=S1_EP(B,TSC,2);}else{S1_OUT_##B.v=S1_EP(B,TSC,1);} } while (0)
S1_DO_BLK(0,S1_TSC0); S1_DO_BLK(1,S1_TSC1); S1_DO_BLK(2,S1_TSC2); S1_DO_BLK(3,S1_TSC3);S1_DO_BLK(4,S1_TSC0); S1_DO_BLK(5,S1_TSC1); S1_DO_BLK(6,S1_TSC2); S1_DO_BLK(7,S1_TSC3);
#undef S1_DO_BLK
#undef S1_EP
}
#define U0_ ((u1)(DL_U5 & 1u))
#define Uk_(k) ((u1)((DL_U5 >> k) & 1u))
#define rx_(d,a,b) RB##d=ru5_x1(RB##a,RB##b)
#define rl_(d,b) RB##d=ru5_x1(RB##d,RB##b)
#define rr_(d,a) RB##d=ru5_x1(RB##a,RB##d)
#define ry_(d,y,b) RB##d=ru5_x1(Y##y,RB##b)
static volatile u1 RU5_OK;static volatile u32 RU5_U;static volatile u1 RU5_A0,RU5_A1,RU5_A2,RU5_A3,RU5_A4,RU5_A5,RU5_A6,RU5_A7,RU5_A8,RU5_A9,RU5_A10,RU5_A11,RU5_A12;static volatile u1 R10_(RB,),R10_(RB,1),R10_(RB,2),R10_(RB,3),R10_(RB,4),RB50,RB51,RB52,RB53,RB54,RB55,RB56,RB57;ALWAYS_INLINE void ru5_phase1(void) {RB0=ru5_x1(Y21,U0_);RB1=ru5_x1(Y21,Uk_(1));RB2=ru5_x1(Y21,Y23);RB3=ru5_x1(Y23,Uk_(2));RB4=ru5_x1(Y21,Y7);RB5=ru5_x1(Y4,Uk_(3));RB6=ru5_a1(not1(Y4),not1(Uk_(3)));RU5_A10=RB6;RB7=ru5_a1(not1(Y18),not1(Uk_(4)));RU5_A3=RB7;RB8=ru5_x1(Y19,Y5);RB9=ru5_x1(Uk_(4),Y0);RB10=ru5_x1(Uk_(2),Y1);RB11=ru5_x1(Uk_(1),Y8);RB12=ru5_x1(Uk_(1),Y6);RB13=ru5_x1(Y8,Y9);RB14=ru5_x1(Y11,Y12);RB15=ru5_x1(Y15,Y16);RB16=ru5_x1(Y19,Y16);RB17=ru5_x1(Y1,Y2);RB18=ru5_x1(Uk_(3),Y3);RB19=ru5_x1(Y2,Y3);RB20=ru5_x1(U0_,Y20);RB21=ru5_x1(Y9,Y10);RB22=ru5_x1(Y12,Y13);RB23=ru5_x1(Y13,Y14);RB24=ru5_x1(Y15,Y14);RB25=ru5_x1(Y15,Y17);RB26=ru5_x1(Uk_(4),Y17);RB0=ru5_a1(RB0,RB1);RU5_A0=RB0;RB1=ru5_x1(Uk_(1),RB5);ry_(27,21,6);rr_(2,7);ry_(28,19,7);RB8=ru5_x1(Uk_(1),RB8);ry_(9,18,9);ry_(29,22,0);ry_(30,21,0);rx_(31,10,1);ry_(32,10,1);rx_(33,1,25);ry_(1,3,1);
ry_(34,5,27);rr_(8,27);RB35=ru5_x1(U0_,RB9);rr_(27,9);rx_(36,5,29);rx_(37,7,29);RB30=ru5_a1(not1(Y22),not1(RB30));RU5_A2=RB30;RB38=ru5_x1(Uk_(2),RB34);ry_(39,21,34);ry_(40,8,8);rx_(41,7,36);rr_(27,36);rl_(16,37);rl_(34,37);rr_(36,30);ry_(37,23,30);rl_(40,41);RB28=ru5_a1(not1(RB28),RB34);RU5_A6=RB28;ry_(34,8,37);RB3=ru5_a1(RB3,not1(RB37));RU5_A11=RB3;ry_(41,20,40);ry_(42,20,28);ry_(43,24,3);rr_(2,42);ry_(42,19,42);RB43=ru5_x1(U0_,RB43);ry_(44,23,43);rl_(9,44);RB45=ru5_x1(Uk_(1),RB44);ry_(46,21,9);rl_(29,45);rl_(4,45);ry_(45,15,46);rr_(46,5);ry_(47,11,29);RB48=ru5_a1(not1(Y7),not1(RB4));RU5_A1=RB48;RB46=ru5_a1(Y0,RB46);RU5_A4=RB46;rx_(49,6,48);ry_(50,8,48);rx_(51,46,10);RB49=ru5_x1(RB49,Y12);rl_(43,50);rx_(52,27,50);ry_(53,5,51);rx_(54,51,40);rr_(2,51);RB51=ru5_x1(Uk_(2),RB51);rr_(27,49);RB39=ru5_a1(not1(RB39),RB52);RU5_A8=RB39;rx_(49,11,54);rl_(5,54);rx_(52,2,43);rl_(44,51);RB31=ru5_a1(RB31,RB51);RU5_A7=RB31;RB54=ru5_x1(Uk_(2),RB27);rl_(27,22);ry_(55,6,39);rl_(45,49);RB50=ru5_a1(not1(RB50),RB5);RU5_A5=RB50;ry_(44,0,44);rl_(17,31);rr_(5,54);rr_(11,27);rx_(27,55,35);ry_(35,5,55);rl_(33,45);rx_(54,50,13);rl_(8,44);ry_(27,21,27);rx_(44,6,54);rr_(8,7);
rx_(55,27,44);RB45=ru5_a1(RB8,RB45);RU5_A12=RB45;ry_(56,14,55);rl_(49,55);rl_(32,55);rl_(15,45);RB55=ru5_x1(Uk_(4),RB49);RB56=ru5_a1(RB56,not1(RB49));ry_(57,2,15);rl_(11,15);ry_(55,18,55);rl_(24,56);rx_(56,31,57);rl_(38,57);rl_(11,54);rl_(29,55);rr_(8,24);rr_(10,56);rl_(11,51);RB24=ru5_a1(RB47,RB29);RU5_A9=RB24;rx_(29,41,10);rr_(10,42);rl_(11,37);rl_(14,24);rl_(29,34);rx_(34,10,53);RB11=ru5_a1(not1(RB52),RB11);rr_(36,14);rl_(9,14);RB5=ru5_a1(not1(RB5),RB14);RB14=ru5_a1(RB42,not1(RB29));rl_(27,34);rl_(12,34);rr_(11,23);rx_(23,36,43);rl_(16,9);rr_(9,38);rl_(5,22);rr_(14,20);RB1=ru5_a1(RB1,not1(RB27));rl_(12,44);rl_(11,49);rx_(20,40,23);rl_(10,23);RB16=ru5_a1(not1(RB16),RB15);RB9=ru5_a1(RB17,not1(RB9));rl_(5,52);rr_(1,18);RB12=ru5_a1(RB35,not1(RB12));rr_(13,20);RB17=ru5_a1(RB32,RB10);rr_(16,45);rr_(9,19);ry_(12,6,12);RB13=ru5_a1(RB54,RB13);ry_(17,10,17);rl_(16,25);rl_(9,27);rr_(4,12);rx_(12,21,13);rx_(13,17,47);rr_(15,16);RB16=ru5_x1(Uk_(2),RB16);rr_(10,12);rx_(12,13,55);RB13=ru5_a1(not1(RB33),RB15);rr_(2,16);rr_(13,26);rl_(2,35);rl_(2,36);RB2=ru5_o1(not1(RB2),not1(RB9));RB1=ru5_o1(RB2,RB1);RB1=ru5_o1(RB1,RB4);RB1=ru5_o1(RB1,RB10);RB1=ru5_o1(RB1,RB12);
RB1=ru5_o1(RB1,not1(RB5));RB1=ru5_o1(RB1,not1(RB11));RB1=ru5_o1(RB1,RB8);RB1=ru5_o1(RB1,RB13);RB1=ru5_o1(RB1,RB14);RU5_OK=not1(RB1);}ALWAYS_INLINE void ru5_phase2(void) {RB0=ru5_x1(Y4,Uk_(3));RB1=ru5_x1(Y18,Uk_(4));RB2=ru5_x1(Y22,RU5_A0);RB3=ru5_x1(Y8,RU5_A1);RB4=ru5_x1(Y23,RU5_A2);RB5=ru5_x1(Y19,RU5_A3);RB6=ru5_x1(Y1,RU5_A4);RB7=ru5_x1(Y9,RU5_A5);RB8=ru5_x1(Y11,Y12);RB9=ru5_x1(Y19,Y20);RB10=ru5_x1(Y2,RU5_A7);RB11=ru5_x1(Y6,RU5_A8);RB12=ru5_x1(Y5,RU5_A10);RB13=ru5_x1(U0_,RU5_A11);RB14=ru5_x1(Y15,RU5_A12);RB15=ru5_x1(Uk_(1),RB0);ry_(16,0,1);ry_(17,21,2);RB8=ru5_x1(RU5_A9,RB8);RB9=ru5_x1(RU5_A6,RB9);RB10=ru5_x1(Uk_(1),RB10);ry_(11,5,11);rr_(5,12);ry_(18,8,12);rx_(19,12,0);ry_(13,24,13);ry_(14,16,14);RB20=ru5_x1(Uk_(2),RB15);rx_(21,0,16);rx_(22,3,17);RB23=ru5_x1(RU5_A4,RB10);ry_(10,1,10);rx_(24,5,3);rl_(5,17);rr_(7,18);ry_(13,23,13);RB18=ru5_x1(Uk_(1),RB21);rr_(21,22);rx_(22,14,23);rl_(10,11);rx_(23,5,6);ry_(25,21,7);RB26=ru5_x1(Uk_(2),RB7);RB27=ru5_x1(Uk_(1),RB13);RB13=ru5_x1(U0_,RB13);rx_(28,24,18);rl_(12,21);rl_(7,22);rl_(10,0);RB23=ru5_x1(Uk_(2),RB23);RB25=ru5_x1(U0_,RB25);ry_(29,21,27);rl_(2,27);rl_(19,28);rr_(6,28);rl_(7,9);rr_(9,10);
RB10=ru5_x1(Uk_(1),RB23);rx_(27,0,23);rl_(11,25);rl_(24,29);rx_(25,18,29);rl_(14,19);rl_(3,19);rx_(19,4,27);rr_(18,11);rl_(11,16);rx_(16,8,24);rl_(23,25);rl_(3,8);rx_(8,22,19);rr_(19,26);RB22=ru5_x1(Uk_(2),RB16);rl_(4,16);rx_(16,15,23);rl_(3,2);rx_(24,14,19);rl_(14,22);rl_(9,3);rl_(13,9);rx_(26,18,13);PACK8_SEQ(PK_Y0,not1(RB21),RB19,not1(RB13),RB27,not1(RB22),not1(RB26),RB25,RB20);PACK8_SEQ(PK_Y1,not1(RB14),RB15,RB0,RB12,not1(RB7),RB29,RB10,RB4);PACK8_SEQ(PK_Y2,RB18,RB2,not1(RB6),RB24,RB11,RB23,not1(RB3),not1(RB16));PACK8_SEQ(PK_Y3,RB1,RB5,not1(RB8),Uk_(1),RB17,Uk_(2),not1(RB9),RB15);PK_H0 = or16((u16)PK_Y0, (u16)((u16)PK_Y1 << 8u));PK_H1 = or16((u16)PK_Y2, (u16)((u16)PK_Y3 << 8u));RU5_U = (u32)PK_H0 | ((u32)PK_H1 << 16u);}
#undef rx_
#undef rl_
#undef rr_
#undef ry_
ALWAYS_INLINE u8 s2_vx(u8 a, u8 b) { I_ADD(s2_g_vec, 8); return (u8)(a ^ b); }ALWAYS_INLINE u8 s2_vxn(u8 a, u8 b) { I_ADD(s2_g_vec, 8); return (u8)(~(a ^ b)); }ALWAYS_INLINE u8 s2_va(u8 a, u8 b) { I_ADD(s2_g_vec, 8); return (u8)(a & b); }ALWAYS_INLINE u8 s2_vo(u8 a, u8 b) { I_ADD(s2_g_vec, 8); return (u8)(a | b); }ALWAYS_INLINE u8 s2_vn(u8 a) { return (u8)(~a); }ALWAYS_INLINE u8 s2_cnot8(u1 c, u8 v) {I_ADD(s2_g_cnot8, 8);if (c) return (u8)(~v);return v;}
#define S3_ADD32_G 157u
#define S3_SUB32_G 157u
#define S3_SIG_G 64u
#define S3_CH32_G 96u
#define S3_MAJ32_G 128u
#define S3_F8_G (6u + 3u)
#define S3_F11_G (S3_SIG_G + S3_SIG_G + S3_SUB32_G + 8u * 30u)
ALWAYS_INLINE u1 r18_s18_ok(u32 w18, u32 dv) {u32 l0 = S17L_0 + dv, l4 = S17L_4 + dv, r0 = S17R_0 + dv, r4 = S17R_4 + dv;u32 t1L = S17L_7 + S1(l4) + ch32(l4, S17L_5, S17L_6) + 0x0fc19dc6u + w18;u32 t2L = S0(l0) + maj32(l0, S17L_1, S17L_2);u32 a18L = t1L + t2L, e18L = S17L_3 + t1L;I_ADD(s3_g, 8u * S3_ADD32_G + S3_SIG_G + S3_SIG_G + S3_CH32_G + S3_MAJ32_G + 10u);CFG_1G(1);if ((e18L & H7_S18_M) != H7_S18_V) return 0u;u32 t1R = S17R_7 + S1(r4) + ch32(r4, S17R_5, S17R_6) + 0x0fc19dc6u + w18;u32 t2R = S0(r0) + maj32(r0, S17R_1, S17R_2);u32 a18R = t1R + t2R, e18R = S17R_3 + t1R;I_ADD(s3_g, 7u * S3_ADD32_G + S3_SUB32_G + S3_SIG_G + S3_SIG_G + S3_CH32_G + S3_MAJ32_G + 62u);CFG_1G(1);if ((a18R - a18L) != 0x80000000u || e18R != e18L) return 0u;u32 s19_t1L = S17L_6 + S1(e18L) + ch32(e18L, l4, S17L_5) + 0x240ca1ccu;u32 s19_t2L = S0(a18L) + maj32(a18L, l0, S17L_1);u32 s19_t1R = S17R_6 + S1(e18R) + ch32(e18R, r4, S17R_5) + 0x240ca1ccu;u32 s19_t2R = S0(a18R) + maj32(a18R, r0, S17R_1);u32 a19L = s19_t1L + s19_t2L, e19L = S17L_2 + s19_t1L;u32 a19R = s19_t1R + s19_t2R, e19R = S17R_2 + s19_t1R;I_ADD(s3_g, 12u * S3_ADD32_G + S3_SUB32_G + 4u * S3_SIG_G + 2u * S3_CH32_G + 2u * S3_MAJ32_G + 62u);
return s3_a1((u1)(a19L == a19R), (u1)((e19R - e19L) == H7_DE19));}NOINLINE int test_verified_good_pair(void) {I_INC(tv_call);load_cv_slot(TV_CVTAG); load_cv_b0(TV_CVTAG);TV_CV0=CV_CUR.cv0; TV_CV1=CV_CUR.cv1; TV_CV2=CV_CUR.cv2; TV_CV3=CV_B0_CUR.cv3;TV_CV4=CV_CUR.cv4; TV_CV5=CV_CUR.cv5; TV_CV6=CV_B0_CUR.cv6; TV_CV7=CV_B0_CUR.cv7;TV_E0=TV_A0+CV_CUR.ce0;TV_E1=TV_A1+TV_CV2-S0(TV_A0)-maj32(TV_A0,TV_CV0,TV_CV1);TV_E2=TV_A2+TV_CV1-S0(TV_A1)-maj32(TV_A1,TV_A0,TV_CV0);TV_E3=TV_A3+TV_CV0-S0(TV_A2)-maj32(TV_A2,TV_A1,TV_A0);TV_M0=TV_E0-TV_CV3-TV_CV7-S1(TV_CV4)-ch32(TV_CV4,TV_CV5,TV_CV6)-0x428a2f98u;TV_M1=TV_E1-TV_CV2-TV_CV6-S1(TV_E0)-ch32(TV_E0,TV_CV4,TV_CV5)-0x71374491u;TV_M2=TV_E2-TV_CV1-TV_CV5-S1(TV_E1)-ch32(TV_E1,TV_E0,TV_CV4)-0xb5c0fbcfu;TV_M3=TV_E3-TV_CV0-TV_CV4-S1(TV_E2)-ch32(TV_E2,TV_E1,TV_E0)-0xe9b5dba5u;TV_M4=TV_E4-TV_A0-TV_E0-S1(TV_E3)-ch32(TV_E3,TV_E2,TV_E1)-0x3956c25bu;TV_M5=TV_E5-TV_A1-TV_E1-S1(TV_E4)-ch32(TV_E4,TV_E3,TV_E2)-0x59f111f1u;TV_M6=TV_E6-TV_A2-TV_E2-S1(TV_E5)-ch32(TV_E5,TV_E4,TV_E3)-0x923f82a4u;TV_M7=TV_E7-TV_A3-TV_E3-S1(TV_E6)-ch32(TV_E6,TV_E5,TV_E4)-0xab1c5ed5u;TV_M9=CORE_E9-CORE_A5-TV_E5-S1(CORE_E8)-ch32(CORE_E8,TV_E7,TV_E6)-0x12835b01u;
TV_M10=CORE_E10-CORE_A6-TV_E6-S1(CORE_E9)-ch32(CORE_E9,CORE_E8,TV_E7)-0x243185beu;TV_CVW=u256_mk4(pk2(TV_CV0,TV_CV1),pk2(TV_CV2,TV_CV3),pk2(TV_CV4,TV_CV5),pk2(TV_CV6,TV_CV7));TV_M07=u256_mk4(pk2(TV_M0,TV_M1),pk2(TV_M2,TV_M3),pk2(TV_M4,TV_M5),pk2(TV_M6,TV_M7));TV_MX8=u256_mk4(pk2(TV_M8,TV_M9),pk2(TV_M10,TV_M11),pk2(CORE_W12,CORE_W13),pk2(CORE_W14,CORE_W15));TV_MY8=u256_mk4(pk2(TV_M8+H7_DW8,TV_M9+H7_DW9),pk2(TV_M10+H7_DW10,TV_M11+H7_DW11),pk2(CORE_W12+H7_DW12,CORE_W13),pk2(CORE_W14,CORE_W15));C39_VER_CVW=TV_CVW; C39_VER_M07=TV_M07; C39_VER_M815=TV_MX8; compress39_ver_reg(); TV_DX=C39_VER_OUT;C39_VER_CVW=TV_CVW; C39_VER_M07=TV_M07; C39_VER_M815=TV_MY8; compress39_ver_reg(); TV_DY=C39_VER_OUT;I_ADD(s3_g, 65u * S3_ADD32_G + 13u * S3_SIG_G + 3u * S3_MAJ32_G + 10u * S3_CH32_G+ 2u * (39u * (9u * S3_ADD32_G + 2u * S3_SIG_G + S3_CH32_G + S3_MAJ32_G) + 23u * (3u * S3_ADD32_G + 2u * S3_SIG_G) + 8u * S3_ADD32_G)+ 252u);TV_HIT = s3_a1(s3_a1((u1)(TV_DX.w0==TV_DY.w0),(u1)(TV_DX.w1==TV_DY.w1)),s3_a1((u1)(TV_DX.w2==TV_DY.w2),(u1)(TV_DX.w3==TV_DY.w3)));CFG_1G(1);if (TV_HIT) {I_INC(tv_hit);OUTBUF_0=CV_B0_CUR.b0_lo; OUTBUF_1=CV_B0_CUR.b0_hi; OUTBUF_2=TV_M07; OUTBUF_3=TV_MX8;
OUTBUF_4=CV_B0_CUR.b0_lo; OUTBUF_5=CV_B0_CUR.b0_hi; OUTBUF_6=TV_M07; OUTBUF_7=TV_MY8;return FOUND;}return 0;}typedef struct {u32 a3, e6;u1 br_a3, br_t6, cy_e6, br_d;} s3_inc_t;ALWAYS_INLINE u1 s3_step_bit(u8 b, u1 e7_b, u1 a2_b, u1 fib_b,u1 *br_a3, u1 *br_t6, u1 *cy_e6, u1 *br_d,u1 *a3_out, u1 *e6_out) {u1 k_a3 = (u1)((H7_E7B >> b) & 1u);u1 a5_b = (u1)((H7_A5 >> b) & 1u);u1 a4_b = (u1)((H7_A4 >> b) & 1u);u1 c6_b = (u1)((H7_CE6 >> b) & 1u);u1 e8_b = (u1)((H7_E8 >> b) & 1u);u1 ba = *br_a3, bt = *br_t6, ce = *cy_e6, bd = *br_d;u1 a3_b;if (b == 0u) {if (k_a3) { a3_b = not1(e7_b); ba = not1(e7_b); }
else { a3_b = e7_b; ba = 0u; }} else if (k_a3) {a3_b = not1(s3_x1(e7_b, ba));ba = s3_o1(not1(e7_b), ba);} else {a3_b = s3_x1(e7_b, ba);ba = s3_a1(not1(e7_b), ba);}u1 m54_b = a3_b;if (a5_b == a4_b) { m54_b = a5_b; }u1 t6_b;if (b == 0u) {if (a5_b == a4_b) {if (a5_b) { t6_b = (u1)(c6_b ^ 1u); bt = (u1)(c6_b ^ 1u); }
else { t6_b = c6_b; bt = 0u; }} else if (c6_b) {t6_b = not1(m54_b); bt = 0u;} else {t6_b = m54_b; bt = m54_b;}} else if (a5_b == a4_b) {if (a5_b) {if (c6_b) { t6_b = bt; bt = bt; }
else { t6_b = not1(bt); bt = 1u; }} else {if (c6_b) { t6_b = not1(bt); bt = 0u; }
else { t6_b = bt; bt = bt; }}} else if (c6_b) {t6_b = not1(s3_x1(m54_b, bt));bt = s3_a1(m54_b, bt);} else {t6_b = s3_x1(m54_b, bt);bt = s3_o1(m54_b, bt);}u1 e6_b;if (b == 0u) {if (a5_b == a4_b) {u1 kv = (u1)(c6_b ^ a5_b);if (kv) { e6_b = not1(a2_b); ce = a2_b; }
else { e6_b = a2_b; ce = 0u; }} else {e6_b = s3_x1(t6_b, a2_b);ce = s3_a1(t6_b, a2_b);}} else {u1 _p = s3_x1(t6_b, a2_b);e6_b = s3_x1(_p, ce);ce = s3_o1(s3_a1(t6_b, a2_b), s3_a1(_p, ce));}u1 m432_b;if (a4_b) { m432_b = s3_o1(a3_b, a2_b); } else { m432_b = s3_a1(a3_b, a2_b); }u1 c876_b = e6_b;if (e8_b) { c876_b = e7_b; }u1 dif_b;if (b == 0u) {dif_b = s3_x1(m432_b, c876_b);bd = s3_a1(not1(m432_b), c876_b);} else {u1 _q = s3_x1(m432_b, c876_b);dif_b = s3_x1(_q, bd);bd = s3_o1(s3_a1(not1(m432_b), c876_b), s3_a1(not1(_q), bd));}*br_a3 = ba; *br_t6 = bt; *cy_e6 = ce; *br_d = bd;*a3_out = a3_b; *e6_out = e6_b;return not1(s3_x1(dif_b, fib_b));}
#define S3_STEP_CONST(B, E7, A2, FIB, DST, A3A, E6A, OUT_EQ) do { \
u1 _a3b = 0u, _e6b = 0u; \
(OUT_EQ) = s3_step_bit((B), (u1)(((E7) >> (B)) & 1u), (u1)(((A2) >> (B)) & 1u), (u1)(((FIB) >> (B)) & 1u), \
&(DST)->br_a3, &(DST)->br_t6, &(DST)->cy_e6, &(DST)->br_d, &_a3b, &_e6b); \
*(A3A) = *(A3A) | ((u32)_a3b << (B)); \
*(E6A) = *(E6A) | ((u32)_e6b << (B)); \
} while (0)
#define S3_SB0() do { S3_STEP_CONST(0u, e7, a2, fib, dst, &a3, &e6, _ok); } while (0)
#define S3_SB(B) do { u1 _eqb = 0u; S3_STEP_CONST((B), e7, a2, fib, dst, &a3, &e6, _eqb); _ok = s3_a1(_ok, _eqb); } while (0)
ALWAYS_INLINE u1 s3_chk_0_14(u32 e7, u32 a2, u32 fib, s3_inc_t *dst) {u32 a3 = 0u, e6 = 0u; u1 _ok = 1u;dst->br_a3 = 0u; dst->br_t6 = 0u; dst->cy_e6 = 0u; dst->br_d = 0u;S3_SB0(); S3_SB(1u); S3_SB(2u); S3_SB(3u); S3_SB(4u);S3_SB(5u); S3_SB(6u); S3_SB(7u); S3_SB(8u); S3_SB(9u);S3_SB(10u); S3_SB(11u); S3_SB(12u); S3_SB(13u); S3_SB(14u);dst->a3 = a3; dst->e6 = e6;return _ok;}ALWAYS_INLINE u1 s3_chk_15_18(u32 e7, u32 a2, u32 fib, const s3_inc_t *src, s3_inc_t *dst) {u32 a3 = src->a3, e6 = src->e6; u1 _ok = 1u; *dst = *src;S3_SB(15u); S3_SB(16u); S3_SB(17u); S3_SB(18u);dst->a3 = a3; dst->e6 = e6;return _ok;}ALWAYS_INLINE u1 s3_chk_19_30(u32 e7, u32 a2, u32 fib, const s3_inc_t *src, s3_inc_t *dst) {u32 a3 = src->a3, e6 = src->e6; u1 _ok = 1u; *dst = *src;S3_SB(19u); S3_SB(20u); S3_SB(21u); S3_SB(22u); S3_SB(23u); S3_SB(24u);S3_SB(25u); S3_SB(26u); S3_SB(27u); S3_SB(28u); S3_SB(29u); S3_SB(30u);dst->a3 = a3; dst->e6 = e6;return _ok;}ALWAYS_INLINE u1 s3_chk_31(u32 e7, u32 a2, u32 fib, const s3_inc_t *src, s3_inc_t *dst) {u32 a3 = src->a3, e6 = src->e6; u1 _ok = 1u; *dst = *src;S3_SB(31u);dst->a3 = a3; dst->e6 = e6;return _ok;}
#undef S3_SB
#undef S3_SB0
#undef S3_STEP_CONST
#define H7_CE5_K (H7_A5 - S0(H7_A4))
#define H7_CW8_K (H7_E8 - H7_A4 - 0xd807aa98u)
#define S3_INC_NODE do { I_INC(s3_node); I_INC(s2_cap_inc); CFG_1G(1); if (CAP_INC_(W_S3_NODE, &CNT_S3_NODE)) { return CAP_ABORT; } } while (0)
#define S3_TRY_LEAF(E7V, CUR_DV, ST30) do { \
S3_E7 = (E7V); \
s3_inc_t _st31; \
u1 _ok31 = s3_chk_31(S3_E7, S3_A2, S3_FIB, &(ST30), &_st31); \
S3_A3 = _st31.a3; S3_E6 = _st31.e6; \
CFG_1G(1); \
if ((((S3_E6 ^ S3_E7) >> 31u) & 1u) == 0u && _ok31) { \
I_INC(s3_f8); I_INC(s2_cap_inc); CFG_1G(1); if (CAP_INC_(W_S3_F8, &CNT_S3_F8)) { return CAP_ABORT; } \
S3_E4V = (S3_A0S + H7_A4) - S0(S3_A3) - maj32(S3_A3, S3_A2, S3_A1); \
S3_E5V = S3_A1 + (H7_A5 - S0(H7_A4)) - maj32(H7_A4, S3_A3, S3_A2); \
S3_W8 = (H7_E8 - H7_A4 - 0xd807aa98u) - S3_E4V - S1(S3_E7) - ch32(S3_E7, S3_E6, S3_E5V); \
\
I_ADD(s3_g, 5u * S3_ADD32_G + 3u * 62u + 2u * S3_SIG_G + S3_MAJ32_G + 32u + S3_CH32_G + S3_F8_G); \
CFG_1G(1); \
if (f8_ok(S3_W8)) { \
S3_W11 = H7_CW11 - S3_E7; u8 _tr = f11_tier_hit7(S3_W11); \
I_ADD(s3_g, 62u + S3_F11_G + 12u); \
CFG_2G(1); \
if (_tr != 0u && (S3_BEST_TR == 0u || _tr < S3_BEST_TR)) { \
CFG_WE3(9u * 32u + 3u); \
S3_BEST_TR = _tr; S3_B_E7 = S3_E7; S3_B_A3 = S3_A3; S3_B_E6 = S3_E6; \
S3_B_E4 = S3_E4V; S3_B_E5 = S3_E5V; S3_B_W8 = S3_W8; S3_B_W11 = S3_W11; \
S3_B_A2 = S3_A2; S3_B_DV = (CUR_DV); \
if (S3_BEST_TR == 1u) { s3_done = 1u; } \
} \
} \
} \
} while (0)
NOINLINE int stage3_check_y(void) {S3_BEST_TR = 0u;u1 s3_done = 0u;u32 kap0 = S3_CN2 - (s0(S3_Y) - S3_Y);I_ADD(s3_g, S3_SIG_G + 2u * S3_SUB32_G);u8 tw;for (tw = 0u; tw < 2u && !s3_done; tw++) {u1 en = S3_DO_TW0;u32 cur_k22 = S3_K22;if (tw) { en = S3_DO_TW1; cur_k22 = S3_K22 ^ 0x200000u; }CFG_1G(1);if (!en) continue;I_INC(s3_kap_chk);if (!tw) { S3_KAP = kap0; }
else { S3_KAP = (kap0 & 0x1fffffu) | ((((kap0 >> 21u) - 1u) & 0x7ffu) << 21u); I_ADD(s3_g, 20u); }I_INC(s3_br); CFG_1G(1);if ((S3_KAP & 0x3fffffu) != cur_k22) continue;u32 kh = (S3_KAP >> 22u) & 0x1ffu;u1 is_b = (u1)(((cur_k22 >> 21u) & 1u) == 0u);u32 s_lo;if (is_b) { s_lo = kh - 0xe2u; } else { s_lo = kh - 0xe1u; }I_ADD(s3_g, 16u + 8u);I_INC(s3_br); CFG_1G(1);if ((s_lo & ~5u) != 0u) continue;I_INC(s3_kap); I_INC(s2_cap_inc); CFG_1G(1); if (CAP_INC_(W_S3_KAP, &CNT_S3_KAP)) return CAP_ABORT;u32 cur_dv = S3_DV;if (tw) { cur_dv = S3_DV - 0x200000u; }S3_A2 = S3_Y - S3_CW2;I_ADD(s3_g, S3_SUB32_G);u1 is_6x = (u1)((cur_k22 & 0xe0u) == 0x60u);u1 is_91 = (u1)((cur_k22 & 0xffu) == 0x91u || (cur_k22 & 0xffu) == 0x71u);u1 is_xd = (u1)((cur_k22 & 0xfeu) == 0x8cu || (cur_k22 & 0xfeu) == 0x6cu);u32 base_k;if (is_b) { base_k = 0x4a1663c0u; } else { base_k = 0x4a3663c0u; }S3_E7_BASE = base_k | (S3_KAP & 0x80000000u)| ((3u - ((s_lo & 1u) | ((s_lo >> 1u) & 2u))) << 22u);u32 e_b6 = S3_E7_BASE;if (is_6x) { e_b6 = S3_E7_BASE ^ 0x10u; }u32 d0, d1, d2, d3, n_d;CFG_2G(2);if (is_91) { d0 = 0x5u; d1 = 0x9u; d2 = 0u; d3 = 0u; n_d = 2u; } else if (is_xd) { d0 = 0x8u; d1 = 0xcu; d2 = 0u; d3 = 0u; n_d = 2u; }
else { d0 = 0x6u; d1 = 0x7u; d2 = 0xau; d3 = 0xbu; n_d = 4u; }u8 i0, i15, i19;for (i0 = 0u; i0 < n_d && !s3_done; i0++) {u32 dd = (u32)select8((u1)(i0==0u), (u8)d0, select8((u1)(i0==1u), (u8)d1, select8((u1)(i0==2u), (u8)d2, (u8)d3)));u32 e0 = e_b6 | dd;s3_inc_t st14;I_INC(s3_l0); I_INC(s3_br); CFG_1G(1);if (CAP_INC_(W_S3_L0, &CNT_S3_L0)) return CAP_ABORT;if (!s3_chk_0_14(e0, S3_A2, S3_FIB, &st14)) continue;for (i15 = 0u; i15 < 3u && !s3_done; i15++) {u32 e15 = e0 | ((u32)select1((u1)(i15==1u), 1u, 0u) << 15u) | ((u32)select1((u1)(i15==2u), 1u, 0u) << 16u);s3_inc_t st18;S3_INC_NODE; I_INC(s3_br); CFG_1G(1);if (!s3_chk_15_18(e15, S3_A2, S3_FIB, &st14, &st18)) continue;for (i19 = 0u; i19 < 2u && !s3_done; i19++) {u32 e19 = e15 | ((u32)select1((u1)(i19==1u), 1u, 0u) << 19u);s3_inc_t st30;S3_INC_NODE; I_INC(s3_br); CFG_1G(1);if (!s3_chk_19_30(e19, S3_A2, S3_FIB, &st18, &st30)) continue;S3_INC_NODE;S3_TRY_LEAF(e19, cur_dv, st30);}}}}I_INC(s3_br); CFG_1G(1);if (S3_BEST_TR != 0u) {I_INC(s2_cap_inc);if (S3_BEST_TR == 1u) { I_INC(g1); CFG_1G(1); if (CAP_INC_(W_G1, &CNT_G1)) return CAP_ABORT; }
else if (S3_BEST_TR == 2u) { I_INC(g2); CFG_1G(1); if (CAP_INC_(W_G2, &CNT_G2)) return CAP_ABORT; } else if (S3_BEST_TR == 3u) { I_INC(g3); CFG_1G(1); if (CAP_INC_(W_G3, &CNT_G3)) return CAP_ABORT; } else if (S3_BEST_TR == 4u) { I_INC(g4); CFG_1G(1); if (CAP_INC_(W_G4, &CNT_G4)) return CAP_ABORT; }
else { I_INC(g5); CFG_1G(1); if (CAP_INC_(W_G5, &CNT_G5)) return CAP_ABORT; }set_cv_done(S3_CVTAG);HTC_DONE = 1u;load_cv_slot(S3_CVTAG);u32 e0 = S3_A0S+CV_CUR.ce0;u32 e1 = S3_A1+CV_CUR.cv2-S0(S3_A0S)-maj32(S3_A0S,CV_CUR.cv0,CV_CUR.cv1);u32 e2 = S3_B_A2+CV_CUR.cv1-S0(S3_A1)-maj32(S3_A1,S3_A0S,CV_CUR.cv0);u32 e3 = S3_B_A3+CV_CUR.cv0-S0(S3_B_A2)-maj32(S3_B_A2,S3_A1,S3_A0S);u32 w3 = e3-CV_CUR.cv0-CV_CUR.cv4-S1(e2)-ch32(e2,e1,e0)-0xe9b5dba5u;u32 w18 = s1(CORE_G16)+S3_B_W11+s0(w3)+S3_Y;I_ADD(s3_g,18u * S3_ADD32_G+6u * S3_SIG_G+3u * S3_MAJ32_G+S3_CH32_G);CFG_1G(1);if (r18_s18_ok(w18, S3_B_DV)) {I_INC(g_r18); I_INC(s2_cap_inc); CFG_1G(1); if (CAP_INC_(W_G_R18, &CNT_G_R18)) return CAP_ABORT;TV_CVTAG = S3_CVTAG;TV_A0 = S3_A0S;TV_A1 = S3_A1;TV_A2 = S3_B_A2;TV_A3 = S3_B_A3;TV_E4 = S3_B_E4;TV_E5 = S3_B_E5;TV_E6 = S3_B_E6;TV_E7 = S3_B_E7;TV_M8 = S3_B_W8;TV_M11 = S3_B_W11;return test_verified_good_pair();}}return 0;}
#undef S3_INC_NODE
#undef S3_TRY_LEAF
#define T_8F_D4 0x55u
#define T_8F_D5 0x99u
#define T_8F_D6 0xeeu
#define T_8F_D7 0xffu
#define T_8F_D8 0x0fu
#define T_8F_B90_0 0xf0u
#define T_8F_B90_1 0xffu
#define T_8F_B90_2 0x00u
#define T_8F_B91_0 0x0fu
#define T_8F_B91_1 0x0fu
#define T_8F_B91_2 0xf0u
#define T_8F_D11_0 0xffu
#define T_8F_D11_1 0xffu
#define T_6F_D6 0xaau
#define T_6F_D7 0xffu
#define T_6F_D8 0x33u
#define T_6F_D9 0x3cu
#define T_6F_B100_0 0x3fu
#define T_6F_B100_1 0xc0u
#define T_6F_D11 0xffu
#define A4_PAT 0xAAu
#define A5_PAT 0xCCu
#define B8_PAT 0xF0u
#define A6_PAT 0xAAu
#define B8_6F 0xCCu
#define B9_6F 0xF0u
ALWAYS_INLINE u1 cf_x1(u1 a,u1 b) { I_INC(s2_g_cf_scal);return (u1)((a^b)&1u);}ALWAYS_INLINE u1 cf_a1(u1 a,u1 b) { I_INC(s2_g_cf_scal);return (u1)((a&b)&1u);}ALWAYS_INLINE u1 cf_o1(u1 a,u1 b) { I_INC(s2_g_cf_scal);return (u1)((a|b)&1u);}ALWAYS_INLINE u8 cf_mk(u1 b) { I_ADD(s2_g_cf_sel,8);return (u8)(0u-(u32)(b&1u));}ALWAYS_INLINE u8 cf_vx(u8 a,u8 b) { I_ADD(s2_g_cf_vec,8);return (u8)(a^b);}ALWAYS_INLINE u8 cf_va(u8 a,u8 b) { I_ADD(s2_g_cf_vec,8);return (u8)(a&b);}ALWAYS_INLINE u8 pd_vx(u8 a,u8 b) { I_ADD(s2_g_pd,8);return (u8)(a^b);}ALWAYS_INLINE u8 cf_vxk(u8 v,u8 c) {if (c == 0x00u) return v;if (c == 0xffu) return (u8)(~v);return cf_vx(v,c);}static volatile u8 U8_CUR_HI,U6_CUR_HI,SC_CUR_HI4;static volatile u16 Z8_CUR_KEY,Z8_LO_KEY,Z6_CUR_KEY,Z6_LO_KEY,UZ8_CUR_KEY,UZ6_CUR_KEY;static volatile u8 Z8_SC10_FLIPPED,Z6_SC10_FLIPPED,UZ8_SC10_FLIPPED,UZ6_SC10_FLIPPED;static volatile u8 U8_U4,U8_U5,U8_U6,U8_U7,U8_U8,U8_U90,U8_U91,U8_U10E0,U8_U10E1;static volatile u8 U8_CT00,U8_CT01,U8_CT10,U8_CT11,U8_U4U6U7,U8_U4U8,U8_U5U90,U8_U6U10;static volatile u8 U6_U6,U6_U7,U6_U8,U6_U90,U6_U10E0,U6_U10E1,U6_CT00,U6_CT01,U6_U6U10;
static volatile u8 Z8_Z4,Z8_Z5,Z8_Z6,Z8_TZ7,Z8_Z7,Z8_Z8,Z8_Z90,Z8_Z91,Z8_Z10E0,Z8_Z10E1;static volatile u8 Z8_S3V0,Z8_S3V1,Z8_S3V2,Z8_S3V3,Z8_S31V0,Z8_S31V1,Z8_S31V2,Z8_S31V3;static volatile u8 Z6_Z6,Z6_TZ7,Z6_Z7,Z6_Z8,Z6_Z90,Z6_Z10E0,Z6_Z10E1;static volatile u8 Z6_S3V0,Z6_S3V1,Z6_S31V0,Z6_S31V1;static volatile u8 P_U8_PC18,P_U8_T74,P_U8_T85,P_U8_PU15,P_U8_PU16,P_U8_PU17E0,P_U8_U4Z5,P_U8_U5Z6;static volatile u8 P_U8_U10Z7,P_U8_U10Z7_1,P_U8_PD0_U0,P_U8_PD0_U1,P_U8_PD1_U,P_U8_PD2_U0,P_U8_PD2_U1,P_U8_PD3_U,P_U8_PB24_U,P_U8_PU17_X,P_U8_PD3_X;static volatile u8 P_U6_PC18,P_U6_PU15,P_U6_PU16,P_U6_PU17E0;static volatile u8 P_U6_U10Z7,P_U6_PD0_U,P_U6_PD1_U,P_U6_PD2_U,P_U6_PD3_U,P_U6_PB24_U,P_U6_PU17_X,P_U6_PD3_X;static volatile u1 U8_VALID,U6_VALID,Z8_VALID,Z6_VALID,UZ8_VALID,UZ6_VALID,RK_VALID;static volatile u16 RK_CUR_R0_HI;NOINLINE void s2_build_cw2_sh(u32 cw2) {CW_U0=(u1)(cw2&1u);CW_U1=(u1)((cw2>>1)&1u);CW_U2=(u1)((cw2>>2)&1u);CW_U3=(u1)((cw2>>3)&1u);CW_U4=(u1)((cw2>>4)&1u);CW_U5=(u1)((cw2>>5)&1u);CW_U6=(u1)((cw2>>6)&1u);CW_U7=(u1)((cw2>>7)&1u);CW_U8=(u1)((cw2>>8)&1u);CW_U9=(u1)((cw2>>9)&1u);CW_U10=(u1)((cw2>>10)&1u);
CW_M4=cf_mk(CW_U4);CW_M5=cf_mk(CW_U5);CW_M6=cf_mk(CW_U6);CW_M7=cf_mk(CW_U7);CW_M8=cf_mk(CW_U8);CW_M9=cf_mk(CW_U9);CW_M10=cf_mk(CW_U10);CW_MD4=cf_mk(cf_x1(CW_U4,CW_U5));CW_MD5=cf_mk(cf_x1(CW_U5,CW_U6));CW_MD6=cf_mk(cf_x1(CW_U6,CW_U7));CW_MD7=cf_mk(cf_x1(CW_U7,CW_U8));CW_MD8=cf_mk(cf_x1(CW_U8,CW_U9));CW_MD9=cf_mk(cf_x1(CW_U9,CW_U10));U8_CUR_HI = 0xffu;U6_CUR_HI = 0xffu;SC_CUR_HI4 = 0xffu;Z8_CUR_KEY = 0xffffu;Z8_LO_KEY = 0xffffu;Z6_CUR_KEY = 0xffffu;Z6_LO_KEY = 0xffffu;UZ8_CUR_KEY = 0xffffu;UZ6_CUR_KEY = 0xffffu;Z8_SC10_FLIPPED = 0u;Z6_SC10_FLIPPED = 0u;UZ8_SC10_FLIPPED = 0u;UZ6_SC10_FLIPPED = 0u;RK_CUR_R0_HI = 0xffffu;U8_VALID = 0u;U6_VALID = 0u;Z8_VALID = 0u;Z6_VALID = 0u;UZ8_VALID = 0u;UZ6_VALID = 0u;RK_VALID = 0u;}NOINLINE void s2_build_sc_sh(u8 hi4) {I_INC(s2_sc_sh);CFG_1G(1);if (SC_CUR_HI4 == hi4) return;u8 prev = SC_CUR_HI4;u1 pff = (u1)(prev == 0xffu);SC_B4=(u1)(hi4&1u);SC_B5=(u1)((hi4>>1)&1u);SC_B6=(u1)((hi4>>2)&1u);SC_B7=(u1)((hi4>>3)&1u);SC_B8=(u1)((hi4>>4)&1u);SC_B9=(u1)((hi4>>5)&1u);SC_B10=(u1)((hi4>>6)&1u);CFG_1G(1);if (pff || (prev&7u) != (hi4&7u)) {SC_MS4=cf_mk(SC_B4);SC_MS5=cf_mk(SC_B5);SC_MS6=cf_mk(SC_B6);
SC_SD4=cf_mk(cf_x1(SC_B4,SC_B5));SC_SD5=cf_mk(cf_x1(SC_B5,SC_B6));}CFG_1G(1);if (pff || (prev>>3u) != (hi4>>3u)) {SC_MS7=cf_mk(SC_B7);SC_MS8=cf_mk(SC_B8);SC_MS9=cf_mk(SC_B9);SC_MS10=cf_mk(SC_B10);SC_SD7=cf_mk(cf_x1(SC_B7,SC_B8));SC_SD8=cf_mk(cf_x1(SC_B8,SC_B9));SC_SD9=cf_mk(cf_x1(SC_B9,SC_B10));}SC_SD6 = cf_mk(cf_x1(SC_B6,SC_B7));SC_CUR_HI4 = hi4;}NOINLINE void s2_build_rk0_v3(u32 r_k0_A) {I_INC(s2_rk0);RK_RB11=(u1)((r_k0_A>>11)&1u);RK_RB12=(u1)((r_k0_A>>12)&1u);RK_RB13=(u1)((r_k0_A>>13)&1u);RK_RB14=(u1)((r_k0_A>>14)&1u);RK_RB15=(u1)((r_k0_A>>15)&1u);RK_RB16=(u1)((r_k0_A>>16)&1u);RK_RB17=(u1)((r_k0_A>>17)&1u);RK_RB18=(u1)((r_k0_A>>18)&1u);RK_RB19=(u1)((r_k0_A>>19)&1u);RK_RB20=(u1)((r_k0_A>>20)&1u);RK_RB21=(u1)((r_k0_A>>21)&1u);RK_R11=RK_RB11;RK_B1=RK_RB12;RK_B2=RK_RB13;RK_B3=RK_RB14;RK_B4=RK_RB15;RK_B5=RK_RB16;RK_B6=RK_RB17;RK_RB7=RK_RB18;RK_RB8=RK_RB19;RK_RB9=RK_RB20;RK_RB10=RK_RB21;RK_B12=cf_x1(RK_B1,RK_B2);RK_MB4=cf_mk(RK_B4);RK_MD45=cf_mk(cf_x1(RK_RB15,RK_RB16));RK_MD56=cf_mk(cf_x1(RK_RB16,RK_RB17));RK_MD67=cf_mk(cf_x1(RK_RB17,RK_RB18));RK_MD78=cf_mk(cf_x1(RK_RB18,RK_RB19));RK_MD89=cf_mk(cf_x1(RK_RB19,RK_RB20));RK_MD910=cf_mk(cf_x1(RK_RB20,RK_RB21));}
ALWAYS_INLINE u32 s2_sub_c38202a8d(u32 c) {u32 out = 0u;u1 b = not1((u1)(c&1u)),a;
#define SB0_(k) a=(u1)((c>>k##u)&1u); out=out|((u32)b_x1_bill(a,b)<<k##u); b=b_a1_bill(not1(a),b);
#define SB1_(k) a=(u1)((c>>k##u)&1u); out=out|((u32)b_x1_bill(not1(a),b)<<k##u); b=b_o1_bill(not1(a),b);
SB0_(1) SB1_(2) SB1_(3) SB0_(4) SB0_(5) SB0_(6) SB1_(7) SB0_(8) SB1_(9) SB0_(10)SB1_(11) SB0_(12) SB1_(13) SB0_(14) SB0_(15) SB0_(16) SB0_(17) SB0_(18) SB0_(19) SB0_(20)SB1_(21) SB0_(22) SB0_(23) SB0_(24) SB0_(25) SB0_(26) SB1_(27) SB1_(28) SB1_(29)a = (u1)((c>>30u)&1u);out = out|((u32)b_x1_bill(a,b)<<30u);
#undef SB0_
#undef SB1_
return out;}ALWAYS_INLINE u32 s2_sub_c38202a6d(u32 c) {u32 out = 0u;u1 b = not1((u1)(c&1u)),a;
#define SB0_(k) a=(u1)((c>>k##u)&1u); out=out|((u32)b_x1_bill(a,b)<<k##u); b=b_a1_bill(not1(a),b);
#define SB1_(k) a=(u1)((c>>k##u)&1u); out=out|((u32)b_x1_bill(not1(a),b)<<k##u); b=b_o1_bill(not1(a),b);
SB0_(1) SB1_(2) SB1_(3) SB0_(4) SB1_(5) SB1_(6) SB0_(7) SB0_(8) SB1_(9) SB0_(10)SB1_(11) SB0_(12) SB1_(13) SB0_(14) SB0_(15) SB0_(16) SB0_(17) SB0_(18) SB0_(19) SB0_(20)SB1_(21) SB0_(22) SB0_(23) SB0_(24) SB0_(25) SB0_(26) SB1_(27) SB1_(28) SB1_(29)a = (u1)((c>>30u)&1u);out = out|((u32)b_x1_bill(a,b)<<30u);
#undef SB0_
#undef SB1_
return out;}ALWAYS_INLINE u16 s2_sub11_b(u16 x, u1 b) {u16 out = (u16)(b_x1_bill((u1)(x&1u),b));u1 br = b_a1_bill(not1((u1)(x&1u)),b),a;
#define S11_(k) a=(u1)((x>>k##u)&1u); out=(u16)(out|((u16)b_x1_bill(a,br)<<k##u)); br=b_a1_bill(not1(a),br);
S11_(1) S11_(2) S11_(3) S11_(4) S11_(5) S11_(6) S11_(7) S11_(8) S11_(9)a=(u1)((x>>10u)&1u);out=(u16)(out|((u16)b_x1_bill(a,br)<<10u));
#undef S11_
return out;}ALWAYS_INLINE u16 s2_sub9_b(u16 x, u1 b) {u16 out = (u16)(b_x1_bill((u1)(x&1u),b));u1 br = b_a1_bill(not1((u1)(x&1u)),b),a;
#define S9_(k) a=(u1)((x>>k##u)&1u); out=(u16)(out|((u16)b_x1_bill(a,br)<<k##u)); br=b_a1_bill(not1(a),br);
S9_(1) S9_(2) S9_(3) S9_(4) S9_(5) S9_(6) S9_(7)a=(u1)((x>>8u)&1u);out=(u16)(out|((u16)b_x1_bill(a,br)<<8u));
#undef S9_
return out;}ALWAYS_INLINE u8 s2_add8_1(u8 x, u1 *co) {u1 a = (u1)(x&1u),c = a;u8 out = not1(a);
#define A8_(k) a=(u1)((x>>k##u)&1u); out=(u8)(out|((u8)b_x1_bill(a,c)<<k##u)); c=b_a1_bill(a,c);
A8_(1) A8_(2) A8_(3) A8_(4) A8_(5) A8_(6) A8_(7)
#undef A8_
*co = c;return out;}ALWAYS_INLINE u8 s2_add4_1(u8 x) {u1 a = (u1)(x&1u),c = a;u8 out = not1(a);a=(u1)((x>>1u)&1u);out=(u8)(out|((u8)b_x1_bill(a,c)<<1u));c=b_a1_bill(a,c);a=(u1)((x>>2u)&1u);out=(u8)(out|((u8)b_x1_bill(a,c)<<2u));c=b_a1_bill(a,c);a=(u1)((x>>3u)&1u);out=(u8)(out|((u8)b_x1_bill(a,c)<<3u));return out;}ALWAYS_INLINE u16 s2_add9_p20_c(u16 x, u1 c22) {u1 a = (u1)(x&1u),c = b_a1_bill(a,c22);u16 out = (u16)b_x1_bill(a,c22);
#define P0_(k) a=(u1)((x>>k##u)&1u); out=(u16)(out|((u16)b_x1_bill(a,c)<<k##u)); c=b_a1_bill(a,c);
P0_(1) P0_(2) P0_(3) P0_(4)
#undef P0_
a=(u1)((x>>5u)&1u);out=(u16)(out|((u16)b_x1_bill(not1(a),c)<<5u));c=b_o1_bill(a,c);a=(u1)((x>>6u)&1u);out=(u16)(out|((u16)b_x1_bill(a,c)<<6u));c=b_a1_bill(a,c);a=(u1)((x>>7u)&1u);out=(u16)(out|((u16)b_x1_bill(a,c)<<7u));c=b_a1_bill(a,c);a=(u1)((x>>8u)&1u);out=(u16)(out|((u16)b_x1_bill(a,c)<<8u));return out;}ALWAYS_INLINE u1 s2_nor8(u32 x) {u1 o = b_o1_bill((u1)(x&1u),(u1)((x>>1u)&1u));o = b_o1_bill(o,(u1)((x>>2u)&1u));o = b_o1_bill(o,(u1)((x>>3u)&1u));o = b_o1_bill(o,(u1)((x>>4u)&1u));o = b_o1_bill(o,(u1)((x>>5u)&1u));o = b_o1_bill(o,(u1)((x>>6u)&1u));o = b_o1_bill(o,(u1)((x>>7u)&1u));return not1(o);}ALWAYS_INLINE u1 s2_nor11(u16 x) {u1 o = b_o1_bill((u1)(x&1u),(u1)((x>>1u)&1u));o = b_o1_bill(o,(u1)((x>>2u)&1u));o = b_o1_bill(o,(u1)((x>>3u)&1u));o = b_o1_bill(o,(u1)((x>>4u)&1u));o = b_o1_bill(o,(u1)((x>>5u)&1u));o = b_o1_bill(o,(u1)((x>>6u)&1u));o = b_o1_bill(o,(u1)((x>>7u)&1u));o = b_o1_bill(o,(u1)((x>>8u)&1u));o = b_o1_bill(o,(u1)((x>>9u)&1u));o = b_o1_bill(o,(u1)((x>>10u)&1u));return not1(o);}ALWAYS_INLINE u1 s2_eq7_u8(u8 a, u8 b) {u8 d = (u8)(a^b);u1 o = b_o1_bill((u1)(d&1u),(u1)((d>>1u)&1u));o = b_o1_bill(o,(u1)((d>>2u)&1u));o = b_o1_bill(o,(u1)((d>>3u)&1u));
o = b_o1_bill(o,(u1)((d>>4u)&1u));o = b_o1_bill(o,(u1)((d>>5u)&1u));o = b_o1_bill(o,(u1)((d>>6u)&1u));I_ADD(s2_g_x1s,7);return not1(o);}ALWAYS_INLINE u1 s2_eq9_u16(u16 a, u16 b) {u16 d = (u16)(a^b);u1 o = b_o1_bill((u1)(d&1u),(u1)((d>>1u)&1u));o = b_o1_bill(o,(u1)((d>>2u)&1u));o = b_o1_bill(o,(u1)((d>>3u)&1u));o = b_o1_bill(o,(u1)((d>>4u)&1u));o = b_o1_bill(o,(u1)((d>>5u)&1u));o = b_o1_bill(o,(u1)((d>>6u)&1u));o = b_o1_bill(o,(u1)((d>>7u)&1u));o = b_o1_bill(o,(u1)((d>>8u)&1u));I_ADD(s2_g_x1s,9);return not1(o);}ALWAYS_INLINE u1 s2_eq11_u16(u16 a, u16 b) {u16 d = (u16)(a^b);u1 o = b_o1_bill((u1)(d&1u),(u1)((d>>1u)&1u));o = b_o1_bill(o,(u1)((d>>2u)&1u));o = b_o1_bill(o,(u1)((d>>3u)&1u));o = b_o1_bill(o,(u1)((d>>4u)&1u));o = b_o1_bill(o,(u1)((d>>5u)&1u));o = b_o1_bill(o,(u1)((d>>6u)&1u));o = b_o1_bill(o,(u1)((d>>7u)&1u));o = b_o1_bill(o,(u1)((d>>8u)&1u));o = b_o1_bill(o,(u1)((d>>9u)&1u));o = b_o1_bill(o,(u1)((d>>10u)&1u));I_ADD(s2_g_x1s,11);return not1(o);}ALWAYS_INLINE u1 s2_zp_sc_bit(u1 d,u1 ms,u1 ms_next,u1 tz,u1 *tz_next) {u1 zb = cf_x1(d,tz);u1 sd = cf_x1(ms,ms_next);*tz_next = cf_x1(cf_a1(cf_x1(d, ms), tz), sd);return zb;}
ALWAYS_INLINE u1 s2_lo_u_bit(u1 a,u1 cw,u1 sc,u1 *sc_out) {if (a) { *sc_out = cf_o1(cw, sc); return cf_x1(not1(cw), sc); }*sc_out = cf_a1(cw, sc); return cf_x1(cw, sc);}ALWAYS_INLINE u1 s2_lo_u03_8f(u1 a0,u1 a1b,u1 a2b,u1 a3b) {u1 sc = 0u;S2_U03_0 = s2_lo_u_bit(a0,CW_U0,sc,&sc);S2_U03_1 = s2_lo_u_bit(a1b,CW_U1,sc,&sc);S2_U03_2 = s2_lo_u_bit(a2b,CW_U2,sc,&sc);S2_U03_3 = s2_lo_u_bit(a3b,CW_U3,sc,&sc);return sc;}ALWAYS_INLINE void s2_lo_z03_8f(u1 d0,u1 d1,u1 d2,u1 d3,u1 *tz4_out) {u1 tz;S2_Z03_0 = cf_x1(d0,SC_B0);tz = cf_x1(cf_a1(d0,SC_B0),SC_B1);S2_Z03_1 = s2_zp_sc_bit(d1,SC_B1,SC_B2,tz,&tz);S2_Z03_2 = s2_zp_sc_bit(d2,SC_B2,SC_B3,tz,&tz);S2_Z03_3 = s2_zp_sc_bit(d3,SC_B3,SC_B4,tz,&tz);*tz4_out = tz;}ALWAYS_INLINE u1 s2_lo_u05_6f(u1 a0,u1 a1b,u1 a2b,u1 a3b) {u1 sc = 0u;S2_U03_0 = s2_lo_u_bit(a0,CW_U0,sc,&sc);S2_U03_1 = s2_lo_u_bit(a1b,CW_U1,sc,&sc);S2_U03_2 = s2_lo_u_bit(a2b,CW_U2,sc,&sc);S2_U03_3 = s2_lo_u_bit(a3b,CW_U3,sc,&sc);S2_U03_4 = s2_lo_u_bit(0u,CW_U4,sc,&sc);S2_U03_5 = s2_lo_u_bit(1u,CW_U5,sc,&sc);return sc;}ALWAYS_INLINE void s2_lo_z05_6f(u1 d0,u1 d1,u1 d2,u1 d3,u1 d45,u1 *tz6_out) {u1 tz;S2_Z03_0 = cf_x1(d0,SC_B0);tz = cf_x1(cf_a1(d0,SC_B0),SC_B1);
S2_Z03_1 = s2_zp_sc_bit(d1,SC_B1,SC_B2,tz,&tz);S2_Z03_2 = s2_zp_sc_bit(d2,SC_B2,SC_B3,tz,&tz);S2_Z03_3 = s2_zp_sc_bit(d3,SC_B3,SC_B4,tz,&tz);S2_Z03_4 = s2_zp_sc_bit(d45,SC_B4,SC_B5,tz,&tz);S2_Z03_5 = s2_zp_sc_bit(d45,SC_B5,SC_B6,tz,&tz);*tz6_out = tz;}ALWAYS_INLINE void s2_flip_z8_sc10(void) {u8 t0 = Z8_S3V0,t1 = Z8_S3V1,t2 = Z8_S3V2,t3 = Z8_S3V3;Z8_Z10E0 = s2_vn(Z8_Z10E0);Z8_Z10E1 = s2_vn(Z8_Z10E1);Z8_S3V0 = Z8_S31V0;Z8_S3V1 = Z8_S31V1;Z8_S3V2 = Z8_S31V2;Z8_S3V3 = Z8_S31V3;Z8_S31V0 = t0;Z8_S31V1 = t1;Z8_S31V2 = t2;Z8_S31V3 = t3;Z8_SC10_FLIPPED = (u8)(Z8_SC10_FLIPPED^1u);}ALWAYS_INLINE void s2_flip_uz8_sc10(void) {P_U8_PU17E0 = s2_vn(P_U8_PU17E0);P_U8_PU17_X = s2_vn(P_U8_PU17_X);UZ8_SC10_FLIPPED = (u8)(UZ8_SC10_FLIPPED^1u);}ALWAYS_INLINE void s2_flip_z6_sc10(void) {u8 t0 = Z6_S3V0,t1 = Z6_S3V1;Z6_Z10E0 = s2_vn(Z6_Z10E0);Z6_Z10E1 = s2_vn(Z6_Z10E1);Z6_S3V0 = Z6_S31V0;Z6_S3V1 = Z6_S31V1;Z6_S31V0 = t0;Z6_S31V1 = t1;Z6_SC10_FLIPPED = (u8)(Z6_SC10_FLIPPED^1u);}ALWAYS_INLINE void s2_flip_uz6_sc10(void) {P_U6_PU17E0 = s2_vn(P_U6_PU17E0);P_U6_PU17_X = s2_vn(P_U6_PU17_X);UZ6_SC10_FLIPPED = (u8)(UZ6_SC10_FLIPPED^1u);}NOINLINE void s2_build_u8_pure(u1 u_hi) {u8 tu4 = cf_mk(cf_x1(u_hi,CW_U4));
U8_U4 = cf_vx(A4_PAT,tu4);u8 tu5 = cf_vx(cf_va(cf_vx(A4_PAT,CW_M4),tu4),CW_MD4);U8_U5 = cf_vx(A5_PAT,tu5);u8 tu6 = cf_vx(cf_va(cf_vx(A5_PAT,CW_M5),tu5),CW_MD5);U8_U6 = s2_vn(tu6);u8 tu7 = cf_vx(cf_va(s2_vn(CW_M6),tu6),CW_MD6);U8_U7 = tu7;u8 tu8 = cf_vx(cf_va(tu7,CW_M7),CW_MD7);U8_U8 = cf_vx(tu8,B8_PAT);u8 tu9 = cf_vx(cf_va(tu8,cf_vx(B8_PAT,CW_M8)),CW_MD8);U8_U90 = tu9;U8_U91 = s2_vn(tu9);u8 tu10_0 = cf_vx(cf_va(tu9,CW_M9),CW_MD9);U8_U10E0 = tu10_0;U8_CT00 = cf_va(s2_vn(tu10_0),CW_M10);U8_CT01 = s2_vn(cf_va(s2_vn(tu10_0),s2_vn(CW_M10)));u8 tu10_1 = cf_vx(cf_va(tu9,s2_vn(CW_M9)),CW_MD9);U8_U10E1 = tu10_1;U8_CT10 = cf_va(s2_vn(tu10_1),CW_M10);U8_CT11 = s2_vn(cf_va(s2_vn(tu10_1),s2_vn(CW_M10)));U8_U4U6U7 = cf_vx(cf_vx(U8_U4,U8_U6),U8_U7);U8_U4U8 = cf_vx(U8_U4,U8_U8);U8_U5U90 = cf_vx(U8_U5,U8_U90);U8_U6U10 = cf_vx(U8_U6,U8_U10E0);U8_CUR_HI = u_hi;U8_VALID = 1u;Z8_CUR_KEY = 0xffffu;UZ8_CUR_KEY = 0xffffu;Z8_VALID = 0u;UZ8_VALID = 0u;}NOINLINE void s2_build_u6_pure(u1 u_hi) {u8 tu6 = cf_mk(cf_x1(u_hi,CW_U6));U6_U6 = cf_vx(A6_PAT,tu6);u8 tu7 = cf_vx(cf_va(cf_vx(A6_PAT,CW_M6),tu6),CW_MD6);U6_U7 = tu7;u8 tu8 = cf_vx(cf_va(tu7,CW_M7),CW_MD7);U6_U8 = cf_vx(tu8,B8_6F);
u8 tu9 = cf_vx(cf_va(tu8,cf_vx(B8_6F,CW_M8)),CW_MD8);U6_U90 = cf_vx(tu9,B9_6F);u8 tu10 = cf_vx(cf_va(tu9,cf_vx(B9_6F,CW_M9)),CW_MD9);U6_U10E0 = tu10;U6_U10E1 = s2_vn(tu10);U6_CT00 = cf_va(s2_vn(tu10),CW_M10);U6_CT01 = s2_vn(cf_va(s2_vn(tu10),s2_vn(CW_M10)));U6_U6U10 = cf_vx(U6_U6,U6_U10E0);U6_CUR_HI = u_hi;U6_VALID = 1u;Z6_CUR_KEY = 0xffffu;UZ6_CUR_KEY = 0xffffu;Z6_VALID = 0u;UZ6_VALID = 0u;}NOINLINE void s2_build_z8_pure(u8 c_in, u16 zlkey, u16 zkey) {I_INC(s2_zp);I_INC(s2_zp7);S2_SM11 = SC_B11;S2_SM11P1 = SC_B11P1;CFG_2G(1);if (c_in == 2u) {CFG_1G(1);if (Z8_LO_KEY != zlkey) {u8 tz = cf_mk(SC_B4);Z8_Z4 = cf_vxk(tz,0x55u);tz = cf_vx(cf_va(cf_vxk(SC_MS4,0x55u),tz),SC_SD4);Z8_Z5 = cf_vxk(tz,0x66u);tz = cf_vx(cf_va(cf_vxk(SC_MS5,0x66u),tz),SC_SD5);Z8_Z6 = cf_vxk(tz,0x77u);tz = cf_vx(cf_va(cf_vxk(SC_MS6,0x77u),tz),SC_SD6);Z8_TZ7 = tz;Z8_LO_KEY = zlkey;}u8 tz = Z8_TZ7;Z8_Z7 = cf_vxk(tz,0x77u);tz = cf_vx(cf_va(cf_vxk(SC_MS7,0x77u),tz),SC_SD7);Z8_Z8 = cf_vxk(tz,0x87u);tz = cf_vx(cf_va(cf_vxk(SC_MS8,0x87u),tz),SC_SD8);Z8_Z90 = cf_vxk(tz,0xf8u);Z8_Z91 = s2_vn(Z8_Z90);u8 tz10_0 = cf_vx(cf_va(cf_vxk(SC_MS9,0xf8u),tz),SC_SD9);u8 tz10_1 = cf_vx(tz10_0,tz);{Z8_Z10E0 = cf_vxk(tz10_0,0xffu);
u8 x10 = cf_vxk(SC_MS10,0xffu);u8 cds_e = cf_vx(cf_va(x10,tz10_0),SC_MS10),cds_o = cf_vx(cf_va(s2_vn(x10),tz10_0),SC_MS10);u8 td_e = cf_vxk(cds_e,0x00u),td_o = cf_vxk(cds_o,0xffu);u8 td1_e = cf_vxk(cf_vx(cds_o,x10),0x00u),td1_o = cf_vxk(cf_vx(cds_e,s2_vn(x10)),0xffu);Z8_S3V0 = cf_vx(td_e,s2_vn(U8_CT00));Z8_S31V0 = cf_vx(td1_e,s2_vn(U8_CT00));Z8_S3V1 = cf_vx(td_o,s2_vn(U8_CT01));Z8_S31V1 = cf_vx(td1_o,s2_vn(U8_CT01));}{Z8_Z10E1 = cf_vx(Z8_Z10E0,Z8_Z90);u8 x10 = cf_vxk(SC_MS10,0x07u);u8 cds_e = cf_vx(cf_va(x10,tz10_1),SC_MS10),cds_o = cf_vx(cf_va(s2_vn(x10),tz10_1),SC_MS10);u8 td_e = cf_vxk(cds_e,0xf8u),td_o = cf_vxk(cds_o,0xffu);u8 td1_e = cf_vxk(cf_vx(cds_o,x10),0xf8u),td1_o = cf_vxk(cf_vx(cds_e,s2_vn(x10)),0xffu);Z8_S3V2 = cf_vx(td_e,s2_vn(U8_CT10));Z8_S31V2 = cf_vx(td1_e,s2_vn(U8_CT10));Z8_S3V3 = cf_vx(td_o,s2_vn(U8_CT11));Z8_S31V3 = cf_vx(td1_o,s2_vn(U8_CT11));}} else {CFG_1G(1);if (Z8_LO_KEY != zlkey) {u1 tzb = cf_x1((u1)(c_in != 0u),SC_B4);u8 tz = cf_mk(tzb);Z8_Z4 = cf_vxk(tz,T_8F_D4);tz = cf_vx(cf_va(cf_vxk(SC_MS4,T_8F_D4),tz),SC_SD4);Z8_Z5 = cf_vxk(tz,T_8F_D5);tz = cf_vx(cf_va(cf_vxk(SC_MS5,T_8F_D5),tz),SC_SD5);
Z8_Z6 = cf_vxk(tz,T_8F_D6);tz = cf_vx(cf_va(cf_vxk(SC_MS6,T_8F_D6),tz),SC_SD6);Z8_TZ7 = tz;Z8_LO_KEY = zlkey;}u8 tz7 = Z8_TZ7;Z8_Z7 = s2_vn(tz7);u8 d7m0 = s2_vn(SC_MS7);u8 tz8 = cf_vx(cf_va(d7m0,tz7),SC_SD7);Z8_Z8 = cf_vxk(tz8,T_8F_D8);u8 tz9 = cf_vx(cf_va(cf_vxk(SC_MS8,T_8F_D8),tz8),SC_SD8);u8 d9m0 = cf_vxk(SC_MS9,T_8F_B90_0);Z8_Z90 = cf_vxk(tz9,T_8F_B90_0);Z8_Z91 = s2_vn(Z8_Z90);u8 tz10_0 = cf_vx(cf_va(d9m0,tz9),SC_SD9);u8 tz10_1 = cf_vx(tz10_0,tz9);{Z8_Z10E0 = cf_vxk(tz10_0,T_8F_B90_1);u8 x10 = cf_vxk(SC_MS10,T_8F_B90_1);u8 cds_e = cf_vx(cf_va(x10,tz10_0),SC_MS10),cds_o = cf_vx(cf_va(s2_vn(x10),tz10_0),SC_MS10);u8 td_e = cf_vxk(cds_e,T_8F_B90_2),td_o = cf_vxk(cds_o,T_8F_D11_0);u8 td1_e = cf_vxk(cf_vx(cds_o,x10),T_8F_B90_2),td1_o = cf_vxk(cf_vx(cds_e,s2_vn(x10)),T_8F_D11_0);Z8_S3V0 = cf_vx(td_e,s2_vn(U8_CT00));Z8_S31V0 = cf_vx(td1_e,s2_vn(U8_CT00));Z8_S3V1 = cf_vx(td_o,s2_vn(U8_CT01));Z8_S31V1 = cf_vx(td1_o,s2_vn(U8_CT01));}{Z8_Z10E1 = cf_vx(Z8_Z10E0,Z8_Z90);u8 x10 = cf_vxk(SC_MS10,T_8F_B91_1);u8 cds_e = cf_vx(cf_va(x10,tz10_1),SC_MS10),cds_o = cf_vx(cf_va(s2_vn(x10),tz10_1),SC_MS10);u8 td_e = cf_vxk(cds_e,T_8F_B91_2),td_o = cf_vxk(cds_o,T_8F_D11_1);
u8 td1_e = cf_vxk(cf_vx(cds_o,x10),T_8F_B91_2),td1_o = cf_vxk(cf_vx(cds_e,s2_vn(x10)),T_8F_D11_1);Z8_S3V2 = cf_vx(td_e,s2_vn(U8_CT10));Z8_S31V2 = cf_vx(td1_e,s2_vn(U8_CT10));Z8_S3V3 = cf_vx(td_o,s2_vn(U8_CT11));Z8_S31V3 = cf_vx(td1_o,s2_vn(U8_CT11));}}Z8_CUR_KEY = zkey;Z8_VALID = 1u;Z8_SC10_FLIPPED = 0u;UZ8_CUR_KEY = 0xffffu;UZ8_VALID = 0u;}ALWAYS_INLINE void s2_build_uz8_pure(u16 key) {u8 u10z7 = cf_vx(U8_U10E0,Z8_Z7);P_U8_U4Z5 = cf_vx(U8_U4,Z8_Z5);P_U8_U5Z6 = cf_vx(U8_U5,Z8_Z6);P_U8_T74 = cf_vx(U8_U7,Z8_Z4);P_U8_PC18 = cf_vx(U8_U4U6U7,Z8_Z7);P_U8_PU15 = cf_vx(cf_vx(P_U8_T74,Z8_Z8),cf_vx(U8_U5,U8_U4U8));P_U8_T85 = cf_vx(U8_U8,Z8_Z5);P_U8_PU16 = cf_vx(cf_vx(P_U8_T85,Z8_Z90),cf_vx(U8_U6,U8_U5U90));P_U8_PU17E0 = cf_vx(cf_vx(U8_U90,Z8_Z6),cf_vx(U8_U7,Z8_Z10E0));P_U8_PU17_X = cf_vx(P_U8_PU17E0,U8_U6U10);P_U8_PB24_U = cf_vx(U8_U90,Z8_Z6);P_U8_U10Z7 = u10z7;P_U8_U10Z7_1 = cf_vx(u10z7,U8_U90);P_U8_PD0_U0 = cf_vx(cf_vx(Z8_Z4,U8_U8),u10z7);P_U8_PD0_U1 = cf_vx(P_U8_PD0_U0,U8_U90);P_U8_PD1_U = cf_vx(cf_vx(P_U8_U4Z5,Z8_Z8),U8_U90);P_U8_PD2_U0 = cf_vx(cf_vx(P_U8_U5Z6,U8_U10E0),Z8_Z90);P_U8_PD2_U1 = cf_vx(P_U8_PD2_U0,s2_vn(U8_U90));P_U8_PD3_U = cf_vx(cf_vx(U8_U90,Z8_Z6),cf_vx(U8_U7,u10z7));
P_U8_PD3_X = cf_vx(P_U8_PD3_U,U8_U6U10);UZ8_CUR_KEY = key;UZ8_VALID = 1u;UZ8_SC10_FLIPPED = Z8_SC10_FLIPPED;}NOINLINE void s2_build_z6_pure(u8 c_in, u16 zlkey, u16 zkey) {I_INC(s2_zp);I_INC(s2_zp7);S2_SM11 = SC_B11;S2_SM11P1 = SC_B11P1;CFG_2G(1);if (c_in == 2u) {CFG_1G(1);if (Z6_LO_KEY != zlkey) {u8 tz = cf_mk(SC_B6);Z6_Z6 = cf_vxk(tz,0xaau);Z6_TZ7 = cf_vx(cf_va(cf_vxk(SC_MS6,0xaau),tz),SC_SD6);Z6_LO_KEY = zlkey;}u8 tz = Z6_TZ7;Z6_Z7 = cf_vxk(tz,0x00u);tz = cf_vx(cf_va(cf_vxk(SC_MS7,0x00u),tz),SC_SD7);Z6_Z8 = cf_vxk(tz,0xccu);tz = cf_vx(cf_va(cf_vxk(SC_MS8,0xccu),tz),SC_SD8);Z6_Z90 = cf_vxk(tz,0x0fu);u8 tz10 = cf_vx(cf_va(cf_vxk(SC_MS9,0x0fu),tz),SC_SD9);Z6_Z10E0 = cf_vxk(tz10,0x0fu);Z6_Z10E1 = s2_vn(Z6_Z10E0);u8 x10 = cf_vxk(SC_MS10,0x0fu);u8 cds_e = cf_vx(cf_va(x10,tz10),SC_MS10),cds_o = cf_vx(cf_va(s2_vn(x10),tz10),SC_MS10);u8 td_e = cf_vxk(cds_e,0xf0u),td_o = cf_vxk(cds_o,0xffu);u8 td1_e = cf_vxk(cf_vx(cds_o,x10),0xf0u),td1_o = cf_vxk(cf_vx(cds_e,s2_vn(x10)),0xffu);Z6_S3V0 = cf_vx(td_e,s2_vn(U6_CT00));Z6_S31V0 = cf_vx(td1_e,s2_vn(U6_CT00));Z6_S3V1 = cf_vx(td_o,s2_vn(U6_CT01));Z6_S31V1 = cf_vx(td1_o,s2_vn(U6_CT01));} else {CFG_1G(1);if (Z6_LO_KEY != zlkey) {
u1 tzb = cf_x1((u1)(c_in != 0u),SC_B6);u8 tz = cf_mk(tzb);Z6_Z6 = cf_vxk(tz,T_6F_D6);Z6_TZ7 = cf_vx(cf_va(cf_vxk(SC_MS6,T_6F_D6),tz),SC_SD6);Z6_LO_KEY = zlkey;}u8 tz = Z6_TZ7;Z6_Z7 = cf_vxk(tz,T_6F_D7);tz = cf_vx(cf_va(cf_vxk(SC_MS7,T_6F_D7),tz),SC_SD7);Z6_Z8 = cf_vxk(tz,T_6F_D8);tz = cf_vx(cf_va(cf_vxk(SC_MS8,T_6F_D8),tz),SC_SD8);Z6_Z90 = cf_vxk(tz,T_6F_D9);u8 tz10 = cf_vx(cf_va(cf_vxk(SC_MS9,T_6F_D9),tz),SC_SD9);Z6_Z10E0 = cf_vxk(tz10,T_6F_B100_0);Z6_Z10E1 = s2_vn(Z6_Z10E0);u8 x10 = cf_vxk(SC_MS10,T_6F_B100_0);u8 cds_e = cf_vx(cf_va(x10,tz10),SC_MS10),cds_o = cf_vx(cf_va(s2_vn(x10),tz10),SC_MS10);u8 td_e = cf_vxk(cds_e,T_6F_B100_1),td_o = cf_vxk(cds_o,T_6F_D11);u8 td1_e = cf_vxk(cf_vx(cds_o,x10),T_6F_B100_1),td1_o = cf_vxk(cf_vx(cds_e,s2_vn(x10)),T_6F_D11);Z6_S3V0 = cf_vx(td_e,s2_vn(U6_CT00));Z6_S31V0 = cf_vx(td1_e,s2_vn(U6_CT00));Z6_S3V1 = cf_vx(td_o,s2_vn(U6_CT01));Z6_S31V1 = cf_vx(td1_o,s2_vn(U6_CT01));}Z6_CUR_KEY = zkey;Z6_VALID = 1u;Z6_SC10_FLIPPED = 0u;UZ6_CUR_KEY = 0xffffu;UZ6_VALID = 0u;}ALWAYS_INLINE void s2_build_uz6_pure(u16 key) {u8 u10z7 = cf_vx(U6_U10E0,Z6_Z7);P_U6_PC18 = cf_vx(cf_vx(U6_U6,U6_U7),Z6_Z7);P_U6_PU15 = cf_vx(cf_vx(U6_U7,Z6_Z8),U6_U8);
P_U6_PU16 = cf_vx(cf_vx(U6_U8,Z6_Z90),cf_vx(U6_U6,U6_U90));P_U6_PU17E0 = cf_vx(cf_vx(U6_U90,Z6_Z6),cf_vx(U6_U7,Z6_Z10E0));P_U6_PU17_X = cf_vx(P_U6_PU17E0,U6_U6U10);P_U6_PB24_U = cf_vx(U6_U90,Z6_Z6);P_U6_U10Z7 = u10z7;P_U6_PD0_U = cf_vx(U6_U8,u10z7);P_U6_PD1_U = cf_vx(U6_U90,Z6_Z8);P_U6_PD2_U = cf_vx(Z6_Z6,cf_vx(U6_U10E0,Z6_Z90));P_U6_PD3_U = cf_vx(cf_vx(U6_U90,Z6_Z6),cf_vx(U6_U7,u10z7));P_U6_PD3_X = cf_vx(P_U6_PD3_U,U6_U6U10);UZ6_CUR_KEY = key;UZ6_VALID = 1u;UZ6_SC10_FLIPPED = Z6_SC10_FLIPPED;}ALWAYS_INLINE u1 wi_x(u1 a,u1 b,u8 stg) {(void)stg;return (u1)((a^b)&1u);}ALWAYS_INLINE u1 wi_a(u1 a,u1 b,u8 stg) {(void)stg;return (u1)((a&b)&1u);}ALWAYS_INLINE u1 wi_o(u1 a,u1 b,u8 stg) {(void)stg;return (u1)((a|b)&1u);}ALWAYS_INLINE u1 wi_xh(u1 a,u1 b) { I_INC(s2_g_x1s);return (u1)((a^b)&1u);}ALWAYS_INLINE u1 wi_cnot1(u1 c, u1 v) { I_INC(s2_g_x1s); if (c) return (u1)(v^1u); return v; }
#define LBM_0 0x01u
#define LBM_1 0x02u
#define LBM_2 0x04u
#define LBM_3 0x08u
#define LBM_4 0x10u
#define LBM_5 0x20u
#define LBM_6 0x40u
#define LBM_7 0x80u
static u8 WI_M,WI_C11,WI_U11,WI_R12,WI_R13,WI_C21,WI_U21;static u8 WI_PD0,WI_PD1,WI_PD2,WI_PD3Z,WI_PB24,WI_WB22,WI_WB23;static u8 WI_U15L,WI_U15N,WI_U16L,WI_U17L,WI_DU,WI_U9,WI_U10,WI_Z10,WI_Z9,WI_Z8;static u8 WI_T74L,WI_T74P,WI_T85P,WI_W10Z7,WI_WP18,WI_WP19,WI_WP20;static u8 WI_UB4,WI_UB5,WI_UB6,WI_UB7,WI_UB8;static u1 WI_B10,WI_SH,WI_B9,WI_AB,WI_U14,WI_RB21;static u1 WI_PU15,WI_PU16,WI_PU17,WI_PPD4,WI_PD5,WI_PD6;static u1 WI_CB0,WI_CB1,WI_CB2,WI_CB3,WI_CB4,WI_CB5,WI_CB6,WI_CB7,WI_CB8;static u32 WI_DV,WI_K22,WI_CN2_0,WI_CN2_1,WI_CN2K_0,WI_CN2K_1,WI_CN2_CUR,WI_CN2K_CUR,HTC_CUR_C0,HTC_CUR_C1,HTC_CUR_K0,HTC_CUR_K1;
#define P_RECORD_F0(IS_SH, B3V, B9V, ABV, HSH0, HSH1, HSP0, HSP1) ((void)0)
#define P_RECORD_WI(LN, U14V, B9V, B10C, ABV, YWI, OK10, OK10T, DVC, K22C) ((void)0)
static u8 EV_R12_SH,EV_U11_SH,EV_R13_SH0,EV_R13_SH1;static u8 EV_BD18_SH0,EV_BD18_SH1,EV_BD18_SP0_0,EV_BD18_SP1_0,EV_BD18_SP0_1,EV_BD18_SP1_1;static u8 EV_U11_SP0_0,EV_U11_SP1_0,EV_U11_SP0_1,EV_U11_SP1_1;static u8 EV_R12_SP0_0,EV_R12_SP1_0,EV_R12_SP0_1,EV_R12_SP1_1;static u8 EV_R13_SP0_0,EV_R13_SP1_0,EV_R13_SP0_1,EV_R13_SP1_1;static u8 EV_Z14_A0,EV_Z14_B0,EV_Z14_A1,EV_Z14_B1;static u8 EV_PD0_0,EV_PD0_1,EV_PD1_U,EV_PD2_0,EV_PD2_1,EV_PB24_U;static u8 EV_C21_SH0,EV_C21_SH1,EV_C21_SP0,EV_C21_SP1;static u8 EV_PD3Z_SH0,EV_PD3Z_SH1,EV_PD3Z_SP0,EV_PD3Z_SP1;static u8 EV_U21_0,EV_U21_1,EV_U15_SH,EV_U15_SP,EV_U16_SH,EV_U16_SP,EV_U17_SH,EV_U17_SP,EV_DU_SH,EV_DU_SP;static u1 EV_Z14P,EV_U14_SH,EV_U14_SP,EV_PU15,EV_PD4_SH,EV_PD5_E,EV_D6_SH0;static u1 WI_R20P;static u8 WI_M_0,WI_M_1,WI_M_2,WI_M_3,WI_M_4,WI_M_5,WI_M_6,WI_M_7;static u8 WI_U11_0,WI_R12_0,WI_R13_0,WI_U11_1,WI_R12_1,WI_R13_1;static u8 WI_R12_B1_0,WI_R12_B1_1,WI_R13_B1_SH,WI_R13_B1_0,WI_R13_B1_1;static u8 EV_BD18_B_SH0,EV_BD18_B_SH1,EV_BD18_B_SP0_0,EV_BD18_B_SP1_0,EV_BD18_B_SP0_1,EV_BD18_B_SP1_1;static u8 EV_WB22_SH,EV_WB22_SP0,EV_WB22_SP1;static u8 WI_C11_00,WI_C11_01,WI_C11_10,WI_C11_11;static u1 WI_B13_F;
static u1 WI_BRV0_C,WI_M5_0,WI_M6_0;static u1 WI_F4_0,WI_F5_0,WI_F6_0,WI_F4_1,WI_F5_1,WI_F6_1;static u1 WI_KB4_0,WI_KB5_0,WI_KB6_0,WI_KB4_1,WI_KB5_1,WI_KB6_1;static u1 WI_BRV3_1,WI_BRV4_1,WI_BRV5_1;static u1 WI_EXP4_0,WI_EXP5_0,WI_EXP6_0,WI_EXP4_1,WI_EXP5_1,WI_EXP6_1;static u8 WI_B11_Y,WI_T85_PB24;static u32 WI_Y_OUT;static u1 EP_BW18,EP_BW19,EP_BW20,EP_B4,EP_B5,EP_B6,EP_BPU12,EP_BPU13,EP_BPD3Z,EP_PU11,EP_U11SP;static u1 EP_U15,EP_U16,EP_U17,EP_PU11P,EP_U15P,EP_B4P,EP_B5P,EP_PD4P,EP_PD5P;static u8 EP_PC18E,EP_PD00,EP_PD01,EP_PD1U,EP_PD20,EP_PD21,EP_U21B0,EP_T74P,EP_T85P;static u8 EP_PD0P,EP_PD1P,EP_WP18,EP_WP19,EP_WP20,EP_U150P,EP_U151P,EP_U160P,EP_U161P;static u8 EP_U15M0,EP_U15M1,EP_U16M0,EP_U16M1,EP_T21,EP_PDT21,EP_C2100,EP_PD3ZR;static u8 EP_U170P,EP_U171P,EP_U17M0,EP_U17M1,EP_PU12M,EP_PU13M,EP_U11X,EP_U11S,EP_Z14SP,EP_T15A;static u8 EP_U11SX,EP_U11SA,EP_Z16S,EP_Z16A,EP_R12S,EP_R12A;static u8 EV_W10_SH0,EV_W10_SH1;static u8 EV_WB_U17_SH,EV_WB_U17_SP,EV_WB_Z10_0,EV_WB_Z10_1;static u8 EV_WB_WB22_SP0,EV_WB_WB22_SP1,EV_WB_PD3Z_SP0,EV_WB_PD3Z_SP1;static u8 EV_WB_U11_SP0_0,EV_WB_U11_SP1_0,EV_WB_U11_SP0_1,EV_WB_U11_SP1_1;
ALWAYS_INLINE void wi_precompute_s46_ab0(u1 cb3,u1 cb4,u1 cb5,u1 cb6,u1 brv0_c) {WI_BRV0_C = brv0_c;WI_M5_0 = not1(cb3);WI_M6_0 = cf_a1(WI_M5_0,not1(cb4));WI_F4_0 = cb3;WI_F5_0 = cb4;WI_F6_0 = cb5;WI_KB4_0 = not1(cb4);WI_KB5_0 = not1(cb5);WI_KB6_0 = not1(cb6);if (brv0_c) {WI_BRV3_1 = not1(cb3);WI_F4_1 = not1(cb3);WI_BRV4_1 = cf_a1(WI_BRV3_1,not1(cb4));WI_F5_1 = cf_x1(cb4,WI_BRV3_1);WI_KB4_1 = not1(WI_F5_1);WI_BRV5_1 = cf_a1(WI_BRV4_1,not1(cb5));WI_F6_1 = cf_x1(cb5,WI_BRV4_1);WI_KB5_1 = not1(WI_F6_1);WI_KB6_1 = not1(cf_x1(cb6,WI_BRV5_1));} else {WI_BRV3_1 = 0u;WI_BRV4_1 = 0u;WI_BRV5_1 = 0u;WI_F4_1 = cb3;WI_F5_1 = cb4;WI_F6_1 = cb5;WI_KB4_1 = not1(cb4);WI_KB5_1 = not1(cb5);WI_KB6_1 = not1(cb6);}}ALWAYS_INLINE void wi_precompute_s46_ab1(u1 cb5,u1 cb6) {WI_F6_0 = cb5;WI_KB5_0 = not1(cb5);WI_KB6_0 = not1(cb6);if (WI_BRV0_C) {WI_BRV5_1 = cf_a1(WI_BRV4_1,not1(cb5));WI_F6_1 = cf_x1(cb5,WI_BRV4_1);WI_KB5_1 = not1(WI_F6_1);WI_KB6_1 = not1(cf_x1(cb6,WI_BRV5_1));} else {WI_F6_1 = cb5;WI_KB5_1 = not1(cb5);WI_KB6_1 = not1(cb6);}}static u8 WI_R11_RT,WI_B1_RT,WI_IS6F_RT;ALWAYS_INLINE u8 s2_f10_pair_gates(void) {u32 y = WI_Y_OUT,cn2k = WI_CN2K_CUR;
u32 y7 = rotr32(y,7u),y18 = rotr32(y,18u),y3 = y>>3u,ck = cn2k,ws = 0u;u32 wm = 0xfff14408u,bm = 0x07e00000u;u1 _s0 = wi_x((u1)(y7&1u),(u1)(y18&1u),10u);_s0 = wi_x(_s0,(u1)(y3&1u),10u);u1 bor = wi_a(not1((u1)(ck&1u)),_s0,10u);y7 >>= 1u;y18 >>= 1u;y3 >>= 1u;ck >>= 1u;wm >>= 1u;bm >>= 1u;u1 br27 = 1u;u8 i;for (i = 1u; i < 32u; i++) {u1 _s = wi_x((u1)(y7&1u),(u1)(y18&1u),10u);if (i < 29u) _s = wi_x(_s, (u1)(y3&1u), 10u);u1 _cni = (u1)(ck&1u),_sb = wi_x(_s,bor,10u),_w = 0u;if ((wm&1u) != 0u) _w = wi_x(_cni, _sb, 10u);if (i < 31u) { u1 _m = wi_a(wi_x(bor, not1(_cni), 10u), _sb, 10u); bor = wi_x(bor, _m, 10u); }ws = (ws>>1u)|((u32)_w<<31u);if ((bm&1u) != 0u) br27 = wi_a(br27, not1(_w), 11u);y7 >>= 1u;y18 >>= 1u;y3 >>= 1u;ck >>= 1u;wm >>= 1u;bm >>= 1u;}u1 w3=(u1)((ws>>3u)&1u),w10=(u1)((ws>>10u)&1u),w14=(u1)((ws>>14u)&1u),w16=(u1)((ws>>16u)&1u);u1 w20=(u1)((ws>>20u)&1u),w27=(u1)((ws>>27u)&1u),w28=(u1)((ws>>28u)&1u),w29=(u1)((ws>>29u)&1u);u1 w30=(u1)((ws>>30u)&1u),w31=(u1)((ws>>31u)&1u);u1 _ok0,_ok1;u1 t13 = wi_x(w20,w16,10u),t28 = wi_x(w3,w14,10u);u1 b13 = wi_x(t13,w31,10u),b24 = wi_x(wi_x(w31,w10,10u),w27,10u),b28 = wi_x(t28,w31,10u);
_ok0 = wi_a(wi_a(not1(b13),not1(b24),10u),not1(b28),10u);CFG_2G(1);if (!br27) return (u8)(_ok0|(u8)(_ok0<<1u));u1 br31 = wi_a(wi_a(not1(w27),not1(w28),11u),wi_a(not1(w29),not1(w30),11u),11u);u1 w27b = not1(w27),w31b = wi_x(w31,br31,11u);u1 b13t = wi_x(t13,w31b,11u),b24t = wi_x(wi_x(w31b,w10,11u),w27b,11u),b28t = wi_x(t28,w31b,11u);_ok1 = wi_a(wi_a(not1(b13t),not1(b24t),11u),not1(b28t),11u);return (u8)(_ok0|(u8)(_ok1<<1u));}ALWAYS_INLINE int wi_after_s8(u32 _y_wi, u32 dv_c, u32 k22_c, const u1 _brc_dyn) {WI_Y_OUT = _y_wi;WI_DV = dv_c;u1 _ok10 = 0u,_ok10t = 0u;if (_brc_dyn) { if (CAP_INC_(W_F10C_B1, &CNT_F10C_B1)) return CAP_ABORT; }
else { if (CAP_INC_(W_F10C_B0, &CNT_F10C_B0)) return CAP_ABORT; }{ u8 _fp = s2_f10_pair_gates();_ok10 = (u1)(_fp&1u);_ok10t = (u1)((_fp>>1u)&1u);}I_INC(f10_chk);I_INC(f10_twin);CFG_1G(1);if (b_o1_bill(_ok10, _ok10t)) {if (_ok10) { I_INC(f10_ok); I_INC(s2_cap_inc); if (CAP_INC_(W_F10_HIT, &CNT_F10_HIT)) return CAP_ABORT; }if (_ok10t) { I_INC(f10_ok); I_INC(s2_cap_inc); if (CAP_INC_(W_F10_HIT, &CNT_F10_HIT)) return CAP_ABORT; }S3_Y = _y_wi;S3_CN2 = WI_CN2_CUR;S3_DV = dv_c;S3_K22 = k22_c;S3_DO_TW0 = _ok10;S3_DO_TW1 = _ok10t;return stage3_check_y();}return 0;}ALWAYS_INLINE int wi_s4_inline(const u1 WB23_MODE, const u1 BRV0_C, const u1 CB3_C, const u1 _brc_dyn, const u1 _b1_rt,const u1 sh_v, const u1 b9_v, const u1 _b11_y, const u1 _c11,const u1 _c12, const u1 _r12, const u1 _r12_c13, const u1 _b13, const u1 _b21,const u1 _wb22, const u1 _bwb23, const u1 _bt85p, const u1 _bpb24,const u1 _d2, const u1 _d3, const u1 _c24,const u1 _bu15l, const u1 _bu15n, const u1 _bu16l, const u1 _bu17l, const u1 _bdu,const u1 _bu9, const u1 _bu10, const u1 _bz10, const u1 _bz9, const u1 _bz8,const u1 _wb25, const u1 _bwp18, const u1 _bwp19, const u1 _bwp20,
const u1 _bub4, const u1 _bub5, const u1 _bub6, const u1 _bub7, const u1 _bub8,const u1 u14_v, const u1 r20p_v, const u1 b13_f, const u1 p_u15, const u1 p_u16, const u1 p_u17,const u1 p_pd4, const u1 p_d5, const u1 p_d6, const u1 cb5, const u1 cb6, const u1 cb7, const u1 cb8,u32 dv_c,u32 k22_c) {I_INC(s2_wi_n4);u1 _b12 = wi_cnot1(_b1_rt,_r12);u1 _d4_raw = wi_x(wi_x(wi_x(_bu15n,_bz8,4u),_b12,4u),_c11,4u);u1 _bcur = 0u,_exp4 = WI_EXP4_0;if (_brc_dyn) { _exp4 = WI_EXP4_1; }if (sh_v) _exp4 = not1(_exp4);u1 _cc;if (_brc_dyn) {if (CB3_C != BRV0_C) _cc = wi_x(wi_a(_d3, _wb25, 4u), not1(_d3), 4u);else _cc = wi_a(_d3, _wb25, 4u);} else {_bcur = wi_x(_d2,_c24,4u);if (CB3_C) _cc = wi_x(wi_a(_d3, _wb25, 4u), wi_a(not1(_d3), not1(_bcur), 4u), 4u);else _cc = wi_a(_d3, wi_x(_wb25, _bcur, 4u), 4u);}u1 _t4 = wi_x(_d4_raw,_cc,4u);u1 _ok4 = wi_cnot1(_exp4,_t4);CFG_1G(1);if (_ok4) {I_INC(s2_wi_n5);u1 _d4 = wi_cnot1(p_pd4,_d4_raw);u1 _lb15 = wi_cnot1(p_u15,_bu15l);u1 _wb26 = wi_x(_b11_y,wi_x(_lb15,_bz8,5u),5u);u1 _d5_raw = wi_x(wi_x(wi_x(wi_x(wi_x(_bu16l,_bz9,5u),_bwp19,5u),_lb15,5u),_b13,5u),_c12,5u);u1 _f5 = WI_F5_0,_exp5 = WI_EXP5_0;if (_brc_dyn) { _f5 = WI_F5_1; _exp5 = WI_EXP5_1; }if (_brc_dyn) {
_cc = wi_x(wi_a(_d4,_wb26,5u),wi_a(wi_x(_d4,_f5,5u),_f5,5u),5u);} else {if (!CB3_C) _cc = wi_x(wi_a(_d4, _wb26, 5u), wi_a(wi_x(_d4, _f5, 5u), wi_x(_bcur, _f5, 5u), 5u), 5u);else _cc = wi_x(wi_a(_d4, _wb26, 5u), wi_a(wi_x(_d4, _f5, 5u), _f5, 5u), 5u);}u1 _t5 = wi_x(_d5_raw,_cc,5u);u1 _ok5 = wi_cnot1(_exp5,_t5);CFG_1G(1);if (_ok5) {I_INC(s2_wi_n6);u1 _d5 = wi_cnot1(p_d5,_d5_raw);u1 _lb16 = wi_cnot1(p_u16,_bu16l);u1 _b16z9 = wi_x(_lb16,_bz9,5u);u1 _lb17 = wi_cnot1(p_u17,_bu17l);CFG_2G(1);if (b9_v) { _lb17 = not1(wi_x(_lb17, _bdu, 6u)); }u1 _c13 = wi_x(_b12,_r12_c13,6u);u1 _wb27 = wi_x(_b12,_b16z9,6u);u1 _b17z10 = wi_x(_lb17,_bz10,6u);u1 _d6_raw = wi_x(wi_x(wi_x(_bwp20,_b17z10,6u),_lb16,6u),_c13,6u);u1 _f6 = WI_F6_0,_exp6 = WI_EXP6_0;if (_brc_dyn) { _f6 = WI_F6_1; _exp6 = WI_EXP6_1; }if (sh_v) _exp6 = not1(_exp6);if (b9_v) _exp6 = not1(_exp6);if (_brc_dyn) {_cc = wi_x(wi_a(_d5,_wb27,6u),wi_a(wi_x(_d5,_f6,6u),_f6,6u),6u);} else {u1 _p6 = wi_a(WI_M6_0,_bcur,6u);_cc = wi_x(wi_a(_d5,_wb27,6u),wi_a(wi_x(_d5,_f6,6u),wi_x(_p6,_f6,6u),6u),6u);}u1 _t6 = wi_x(_d6_raw,_cc,6u);u1 _ok6 = wi_cnot1(_exp6,_t6);CFG_1G(1);if (_ok6) {I_INC(s2_wi_n7);u1 _d6 = wi_cnot1(p_d6,_d6_raw);
u1 _wb28 = wi_x(_b13,_b17z10,7u);u1 _d7 = wi_cnot1(wi_xh(_bub4,S2_U03_1),wi_x(wi_x(wi_x(_d4,_b12,7u),_b11_y,7u),_bz8,7u));u1 _bv6 = 0u,_m7 = 0u,_ok7 = 0u;if (_brc_dyn) {u1 _bv5 = WI_BRV5_1;u1 _f7 = wi_x(cb6,_bv5,7u);_bv6 = wi_a(_bv5,not1(cb6),7u);_cc = wi_x(wi_a(_d6,_wb28,7u),wi_a(wi_x(_d6,_f7,7u),_f7,7u),7u);u1 _t7 = wi_x(_d7,_cc,7u);_ok7 = wi_cnot1(not1(cb7),wi_x(_bv6,_t7,7u));} else {_m7 = wi_a(WI_M6_0,not1(cb5),7u);u1 _p7 = wi_a(_m7,_bcur,7u);_cc = wi_x(wi_a(_d6,_wb28,7u),wi_a(wi_x(_d6,cb6,7u),wi_x(_p7,cb6,7u),7u),7u);u1 _t7 = wi_x(_d7,_cc,7u);_ok7 = wi_cnot1(not1(cb7),_t7);}CFG_1G(1);if (_ok7) {I_INC(s2_wi_n8);u1 _b18 = wi_xh(_bwp18,RK_RB18);u1 _wb29 = wi_cnot1(u14_v,wi_x(wi_x(_b18,_b11_y,8u),_c11,8u));u1 _d8 = wi_cnot1(wi_xh(_bub5,S2_U03_2),wi_x(wi_x(wi_x(_d5,_b13,8u),_b12,8u),_bz9,8u));u1 _ok8 = 0u;if (_brc_dyn) {u1 _f8 = wi_x(cb7,_bv6,8u);u1 _bv7 = wi_a(_bv6,not1(cb7),8u);_cc = wi_x(wi_a(_d7,_wb29,8u),wi_a(wi_x(_d7,_f8,8u),_f8,8u),8u);u1 _t8 = wi_x(_d8,_cc,8u);_ok8 = wi_cnot1(not1(cb8),wi_x(_bv7,_t8,8u));} else {u1 _m8 = wi_a(_m7,not1(cb6),8u);u1 _p8 = wi_a(_m8,_bcur,8u);_cc = wi_x(wi_a(_d7,_wb29,8u),wi_a(wi_x(_d7,cb7,8u),wi_x(_p8,cb7,8u),8u),8u);u1 _t8 = wi_x(_d8,_cc,8u);
_ok8 = wi_cnot1(not1(cb8),_t8);}CFG_1G(1);if (_ok8) {u1 _wb23_o;if (!WB23_MODE) { _wb23_o = wi_cnot1(_b1_rt, _bwb23); } else { _wb23_o = wi_x(_r12, _bt85p, 3u); }u1 _wb24_o = wi_x(_b13,_bpb24,3u);u1 _b19 = wi_xh(_bwp19,RK_RB19);u1 _b20 = wi_xh(_bwp20,r20p_v);u1 _wb30 = wi_x(wi_x(wi_x(_b19,_lb15,8u),_r12,8u),_c12,8u);u1 _wb31 = wi_cnot1(b13_f,wi_x(wi_x(wi_x(_b20,_lb16,8u),_b13,8u),_c13,8u));{ u32 _y = _wb31;_y=(_y<<1u)|_wb30;_y=(_y<<1u)|_wb29;_y=(_y<<1u)|_wb28;_y=(_y<<1u)|_wb27;_y=(_y<<1u)|_wb26;_y=(_y<<1u)|_wb25;_y=(_y<<1u)|_wb24_o;_y=(_y<<1u)|_wb23_o;_y=(_y<<1u)|_wb22;_y=(_y<<1u)|_b21;_y=(_y<<1u)|_b20;_y=(_y<<1u)|_b19;_y=(_y<<1u)|_b18;_y=(_y<<1u)|_lb17;_y=(_y<<1u)|_lb16;_y=(_y<<1u)|_lb15;_y=(_y<<1u)|u14_v;_y=(_y<<1u)|_b13;_y=(_y<<1u)|_b12;_y=(_y<<1u)|_b11_y;_y=(_y<<1u)|_bu10;_y=(_y<<1u)|_bu9;_y=(_y<<1u)|_bub8;_y=(_y<<1u)|_bub7;_y=(_y<<1u)|_bub6;_y=(_y<<1u)|_bub5;_y=(_y<<1u)|_bub4;_y=(_y<<1u)|S2_U03_3;_y=(_y<<1u)|S2_U03_2;_y=(_y<<1u)|S2_U03_1;_y=(_y<<1u)|S2_U03_0;return wi_after_s8(_y,dv_c,k22_c,_brc_dyn);}} else { if (_brc_dyn) { if (CAP_INC_(W_S8E_B1, &CNT_S8E_B1)) return CAP_ABORT; } else { if (CAP_INC_(W_S8E_B0, &CNT_S8E_B0)) return CAP_ABORT; } }
} else { if (_brc_dyn) { if (CAP_INC_(W_S7E_B1, &CNT_S7E_B1)) return CAP_ABORT; } else { if (CAP_INC_(W_S7E_B0, &CNT_S7E_B0)) return CAP_ABORT; } }} else { if (_brc_dyn) { if (CAP_INC_(W_S6E_B1, &CNT_S6E_B1)) return CAP_ABORT; } else { if (CAP_INC_(W_S6E_B0, &CNT_S6E_B0)) return CAP_ABORT; } }} else { if (_brc_dyn) { if (CAP_INC_(W_S5E_B1, &CNT_S5E_B1)) return CAP_ABORT; } else { if (CAP_INC_(W_S5E_B0, &CNT_S5E_B0)) return CAP_ABORT; } }} else { if (_brc_dyn) { if (CAP_INC_(W_S4E_B1, &CNT_S4E_B1)) return CAP_ABORT; } else { if (CAP_INC_(W_S4E_B0, &CNT_S4E_B0)) return CAP_ABORT; } }return 0;}
#define WI_COMP_WB23_RT(dst) do { if (!WB23_MODE) { (dst) = wi_cnot1(_b1_rt, _bwb23); } else { (dst) = wi_x(_br12, _bt85p, 3u); } } while (0)
ALWAYS_INLINE int wi_roll_body(const u1 WB23_MODE, const u1 RB21_C, const u1 CB0_C, const u1 CB1_C, const u1 CB2_C, const u1 CB3_C) {const u8 _c3_c = (u8)((u8)CB0_C | (u8)((u8)CB1_C << 1u) | (u8)((u8)CB2_C << 2u));const u1 BRV0_C = (u1)((_c3_c == 0u) || (_c3_c == 1u) || (_c3_c == 2u));const u1 S3_MODE = (u1)(((_c3_c == 7u) * 1u) + (((_c3_c == 1u) || (_c3_c == 2u)) * 2u) + (((_c3_c == 5u) || (_c3_c == 6u)) * 3u) + (((_c3_c == 3u) || (_c3_c == 4u)) * 4u));u8 _m = WI_M;u8 _bc11=WI_C11,_bu11=WI_U11,_bb11y=WI_B11_Y,_br12m=WI_R12,_br13m=WI_R13,_bc21=WI_C21,_bu21=WI_U21;u8 _bpd0=WI_PD0,_bpd1=WI_PD1,_bpd2m=WI_PD2,_bpd3zm=WI_PD3Z,_bpb24m=WI_PB24,_bwb22m=WI_WB22,_bwb23m=WI_WB23;u8 _bu15lm=WI_U15L,_bu15nm=WI_U15N,_bu16lm=WI_U16L,_bu17lm=WI_U17L,_bdum=WI_DU;u8 _bu9m=WI_U9,_bu10m=WI_U10,_bz10m=WI_Z10,_bz9m=WI_Z9,_bz8m=WI_Z8;u8 _bt85pm=WI_T85P,_bt85pb24m=WI_T85_PB24,_bw10z7m=WI_W10Z7;u8 _bwp18m=WI_WP18,_bwp19m=WI_WP19,_bwp20m=WI_WP20;u8 _bub4m=WI_UB4,_bub5m=WI_UB5,_bub6m=WI_UB6,_bub7m=WI_UB7,_bub8m=WI_UB8;u1 _b1_rt = WI_B1_RT,sh_v = WI_SH,b9_v = WI_B9,u14_v = WI_U14,r20p_v = WI_R20P,b13_f = WI_B13_F;u1 p_u15=WI_PU15,p_u16=WI_PU16,p_u17=WI_PU17,p_pd4=WI_PPD4,p_d5=WI_PD5,p_d6=WI_PD6;
u1 cb5=WI_CB5,cb6=WI_CB6,cb7=WI_CB7,cb8=WI_CB8;u32 dv_c = WI_DV,k22_c = WI_K22;u8 _ln_i;for (_ln_i = 0u; _ln_i < 8u; _ln_i++) {CFG_1G(1);if ((_m&1u) != 0u) {I_INC(s2_hit);I_INC(s2y);I_INC(s2_cap_inc);I_INC(s2_wi_n01);u1 _c11 = (u1)(_bc11&1u),_u11 = (u1)(_bu11&1u),_b11_y = (u1)(_bb11y&1u);u1 _b21 = (u1)(_bu21&1u),_c21 = (u1)(_bc21&1u),_wb22 = (u1)(_bwb22m&1u);u1 _wc22;if (RB21_C) _wc22 = wi_o(_b21, _c21, 0u);else _wc22 = wi_a(_b21, _c21, 0u);u1 _pd0 = (u1)(_bpd0&1u);u1 _d0 = wi_x(_pd0,_c11,0u);u1 _ry0 = wi_x(_d0,_wc22,0u);u1 _ry0m = _ry0; if (!CB0_C) _ry0m = not1(_ry0);u1 _u11_c12 = wi_a(_u11,not1(_c11),0u);u1 _pd1 = (u1)(_bpd1&1u);u1 _d1 = wi_x(_pd1,_u11_c12,0u);u1 _c23,_ry1,_enter_s3 = 0u;CFG_2G(1);if (!_ry0m) {if (CB0_C) _c23 = wi_a(_wc22, _wb22, 0u); else _c23 = wi_o(_wc22, _wb22, 0u);_ry1 = wi_x(_d1,_c23,0u);_enter_s3 = 1u;} else {if (CB0_C) _c23 = wi_o(_wc22, _wb22, 0u); else _c23 = wi_a(_wc22, _wb22, 0u);_ry1 = wi_x(_d1,_c23,0u);u1 _ry1m = _ry1; if (!CB1_C) _ry1m = not1(_ry1);CFG_1G(1);if (!_ry1m) _enter_s3 = 1u;else { if (CAP_INC_(W_S2Y_E, &CNT_S2Y_E)) return CAP_ABORT; }}if (_enter_s3) {
u1 _br12=(u1)(_br12m&1u),_br13=(u1)(_br13m&1u),_bpd2=(u1)(_bpd2m&1u),_bpd3z=(u1)(_bpd3zm&1u);u1 _bpb24=(u1)(_bpb24m&1u),_bwb23=(u1)(_bwb23m&1u),_bt85p=(u1)(_bt85pm&1u),_t85_pb24=(u1)(_bt85pb24m&1u);I_INC(s2_wi_n3);u1 _c12 = wi_x(_b11_y,_u11_c12,3u);u1 _r12_c13 = wi_a(_br12,wi_cnot1(_b1_rt,not1(_c12)),3u);u1 _d2 = wi_x(_bpd2,_r12_c13,3u);u1 _d3 = wi_x(_bpd3z,_br13,3u);u1 _do_s4 = 0u,_brc_s4 = 0u,_c24_s4 = 0u;if (S3_MODE == 0u || S3_MODE == 1u) {const u1 BV = (u1)(S3_MODE == 0u);const u1 FLP = (u1)(BV^CB3_C^1u);_brc_s4 = 1u;CFG_2G(1);if (!_d2) {CFG_2G(1);if (!_d1) { u1 _ok3 = wi_x(_c23, _d3, 3u); if (FLP) _ok3 = not1(_ok3); CFG_1G(1); if (_ok3) { _do_s4 = 1u; _c24_s4 = _c23; } else { if (CAP_INC_(W_S3E_01N, &CNT_S3E_01N)) return CAP_ABORT; } }
else { u1 _wb23; WI_COMP_WB23_RT(_wb23); u1 _ok3 = wi_x(_wb23, _d3, 3u); if (FLP) _ok3 = not1(_ok3); CFG_1G(1); if (_ok3) { _do_s4 = 1u; _c24_s4 = _wb23; } else { if (CAP_INC_(W_S3E_01N, &CNT_S3E_01N)) return CAP_ABORT; } }} else {u1 _wb24 = wi_x(_br13,_bpb24,3u);u1 _ok3 = wi_x(_wb24, _d3, 3u); if (FLP) _ok3 = not1(_ok3);CFG_1G(1);if (_ok3) { _do_s4 = 1u; _c24_s4 = 0u; } else { if (CAP_INC_(W_S3E_01D, &CNT_S3E_01D)) return CAP_ABORT; }}} else if (S3_MODE == 2u || S3_MODE == 3u) {const u1 BH = (u1)(S3_MODE == 2u);const u1 FLP = (u1)(BH^CB3_C^1u);u1 _arm1 = _ry1; if (!BH) _arm1 = not1(_ry1);CFG_2G(1);if (_arm1) {_brc_s4 = 1u;CFG_2G(1);if (!_d2) {CFG_2G(1);if (!_d1) { u1 _ok3 = wi_x(_c23, _d3, 3u); if (FLP) _ok3 = not1(_ok3); CFG_1G(1); if (_ok3) { _do_s4 = 1u; _c24_s4 = _c23; } else { if (CAP_INC_(W_S3E_23H, &CNT_S3E_23H)) return CAP_ABORT; } }
else { u1 _wb23; WI_COMP_WB23_RT(_wb23); u1 _ok3 = wi_x(_wb23, _d3, 3u); if (FLP) _ok3 = not1(_ok3); CFG_1G(1); if (_ok3) { _do_s4 = 1u; _c24_s4 = _wb23; } else { if (CAP_INC_(W_S3E_23H, &CNT_S3E_23H)) return CAP_ABORT; } }} else {u1 _wb24 = wi_x(_br13,_bpb24,3u);u1 _ok3 = wi_x(_wb24, _d3, 3u); if (FLP) _ok3 = not1(_ok3);CFG_1G(1);if (_ok3) { _do_s4 = 1u; _c24_s4 = 0u; } else { if (CAP_INC_(W_S3E_23D, &CNT_S3E_23D)) return CAP_ABORT; }}} else {u1 _xw;CFG_2G(1);if (!_d1) { _xw = wi_x(_c23, wi_x(_br13, _bpb24, 3u), 3u); } else if (!WB23_MODE) { _xw = wi_x(_br13, _t85_pb24, 3u); }
else { _xw = wi_x(wi_x(_br12, _br13, 3u), _t85_pb24, 3u); }u1 _e3 = wi_a(_d2,not1(_xw),3u);u1 _ok3 = wi_x(_e3, _d3, 3u); if (!CB3_C) _ok3 = not1(_ok3);CFG_1G(1);if (_ok3) {_do_s4 = 1u;_brc_s4 = 0u;_c24_s4 = _c23;if (_d1) { WI_COMP_WB23_RT(_c24_s4); }} else { if (CAP_INC_(W_S3E_23H, &CNT_S3E_23H)) return CAP_ABORT; }}} else {u1 _xw;CFG_2G(1);if (!_d1) { _xw = wi_x(_c23, wi_x(_br13, _bpb24, 3u), 3u); } else if (!WB23_MODE) { _xw = wi_x(_br13, _t85_pb24, 3u); }
else { _xw = wi_x(wi_x(_br12, _br13, 3u), _t85_pb24, 3u); }u1 _e3 = wi_a(_d2,not1(_xw),3u);u1 _ok3 = wi_x(_e3, _d3, 3u); if (!CB3_C) _ok3 = not1(_ok3);CFG_1G(1);if (_ok3) {_do_s4 = 1u;_brc_s4 = 0u;_c24_s4 = _c23;if (_d1) { WI_COMP_WB23_RT(_c24_s4); }} else { if (CAP_INC_(W_S3E_M4, &CNT_S3E_M4)) return CAP_ABORT; }}if (_do_s4) {int _rc = wi_s4_inline(WB23_MODE,BRV0_C,CB3_C,_brc_s4,_b1_rt,sh_v,b9_v,_b11_y,_c11,_c12,_br12,_r12_c13,_br13,_b21,_wb22,_bwb23,_bt85p,_bpb24,_d2,_d3,_c24_s4,(u1)(_bu15lm&1u),(u1)(_bu15nm&1u),(u1)(_bu16lm&1u),(u1)(_bu17lm&1u),(u1)(_bdum&1u),(u1)(_bu9m&1u),(u1)(_bu10m&1u),(u1)(_bz10m&1u),(u1)(_bz9m&1u),(u1)(_bz8m&1u),(u1)(_bw10z7m&1u),(u1)(_bwp18m&1u),(u1)(_bwp19m&1u),(u1)(_bwp20m&1u),(u1)(_bub4m&1u),(u1)(_bub5m&1u),(u1)(_bub6m&1u),(u1)(_bub7m&1u),(u1)(_bub8m&1u),u14_v,r20p_v,b13_f,p_u15,p_u16,p_u17,p_pd4,p_d5,p_d6,cb5,cb6,cb7,cb8,dv_c,k22_c);if (_rc != 0 || HTC_DONE) return _rc;}}}_m >>= 1u;_bc11 >>= 1u;_bu11 >>= 1u;_bb11y >>= 1u;_br12m >>= 1u;_br13m >>= 1u;_bc21 >>= 1u;_bu21 >>= 1u;_bpd0 >>= 1u;_bpd1 >>= 1u;_bpd2m >>= 1u;_bpd3zm >>= 1u;_bpb24m >>= 1u;_bwb22m >>= 1u;_bwb23m >>= 1u;_bu15lm >>= 1u;_bu15nm >>= 1u;_bu16lm >>= 1u;_bu17lm >>= 1u;_bdum >>= 1u;
_bu9m >>= 1u;_bu10m >>= 1u;_bz10m >>= 1u;_bz9m >>= 1u;_bz8m >>= 1u;_bt85pm >>= 1u;_bt85pb24m >>= 1u;_bw10z7m >>= 1u;_bwp18m >>= 1u;_bwp19m >>= 1u;_bwp20m >>= 1u;_bub4m >>= 1u;_bub5m >>= 1u;_bub6m >>= 1u;_bub7m >>= 1u;_bub8m >>= 1u;}return 0;}
#undef WI_COMP_WB23_RT
ALWAYS_INLINE void calc_4b_const(const u1 R11_C, const u1 B1_C, const u1 B12_C, const u1 FC_C,u8 r12_s,u8 u11_s_raw,u8 r13_s,u8 bd18_shC,u8 q0_in,u8 zm0_in,u8 c11_0,u8 c11_1,u8 u11_sp0_raw,u8 r12_sp0_c,u8 r13_sp0_c,u8 u11_sp1_raw,u8 r12_sp1_c,u8 r13_sp1_c,u8 bd18_sp0_c,u8 bd18_sp1_c,u8 *hsh0_o,u8 *hsh1_o,u8 *hsp0_o,u8 *hsp1_o){u8 _u11s = u11_s_raw; if (R11_C) _u11s = s2_vn(u11_s_raw);u8 _r1213 = s2_va(r12_s,r13_s);u8 _ce0 = c11_0; if (FC_C) _ce0 = s2_vn(c11_0);u8 _ce1 = c11_1; if (FC_C) _ce1 = s2_vn(c11_1);u8 _q0e = q0_in; if (B12_C) _q0e = s2_vx(q0_in, r13_s);u8 _P = s2_va(_r1213,_u11s);if (B1_C == R11_C) {*hsh0_o = s2_vn(s2_vo(bd18_shC, s2_vx(_q0e, s2_va(_P, _ce0))));*hsh1_o = s2_vn(s2_vo(bd18_shC, s2_vx(s2_vn(_q0e), s2_va(_P, _ce1))));} else {u8 _qx = s2_vx(_q0e,_r1213);*hsh0_o = s2_vn(s2_vo(bd18_shC, s2_vx(_qx, s2_va(_P, _ce0))));*hsh1_o = s2_vn(s2_vo(bd18_shC, s2_vx(s2_vn(_qx), s2_va(_P, _ce1))));}u8 _ue0 = u11_sp0_raw; if (R11_C) _ue0 = s2_vn(u11_sp0_raw);u8 _uc0 = s2_va(_ue0,_ce0);if (B1_C == R11_C) {if (!B12_C) { u8 _rr0 = s2_va(r13_sp0_c, r12_sp0_c); *hsp0_o = s2_vn(s2_vo(bd18_sp0_c, s2_vx(s2_va(_rr0, _uc0), zm0_in))); }
else { *hsp0_o = s2_vn(s2_vo(bd18_sp0_c, s2_vx(s2_va(r13_sp0_c, s2_vn(s2_va(r12_sp0_c, _uc0))), zm0_in))); }} else {if (!B12_C) { u8 _rr0 = s2_va(r13_sp0_c, r12_sp0_c); *hsp0_o = s2_vn(s2_vo(bd18_sp0_c, s2_vx(s2_va(_rr0, s2_vn(_uc0)), zm0_in))); }
else { *hsp0_o = s2_vn(s2_vo(bd18_sp0_c, s2_vx(s2_va(r13_sp0_c, s2_vn(s2_va(r12_sp0_c, s2_vn(_uc0)))), zm0_in))); }}u8 _zm1 = s2_vn(zm0_in);u8 _ue1 = u11_sp1_raw; if (R11_C) _ue1 = s2_vn(u11_sp1_raw);u8 _uc1 = s2_va(_ue1,_ce1);if (B1_C == R11_C) {if (!B12_C) { u8 _rr1 = s2_va(r13_sp1_c, r12_sp1_c); *hsp1_o = s2_vn(s2_vo(bd18_sp1_c, s2_vx(s2_va(_rr1, _uc1), _zm1))); }
else { *hsp1_o = s2_vn(s2_vo(bd18_sp1_c, s2_vx(s2_va(r13_sp1_c, s2_vn(s2_va(r12_sp1_c, _uc1))), _zm1))); }} else {if (!B12_C) { u8 _rr1 = s2_va(r13_sp1_c, r12_sp1_c); *hsp1_o = s2_vn(s2_vo(bd18_sp1_c, s2_vx(s2_va(_rr1, s2_vn(_uc1)), _zm1))); }
else { *hsp1_o = s2_vn(s2_vo(bd18_sp1_c, s2_vx(s2_va(r13_sp1_c, s2_vn(s2_va(r12_sp1_c, s2_vn(_uc1)))), _zm1))); }}}static u8 WBP_PD1U,WBP_PD20,WBP_PD21,WBP_T85PB0,WBP_WB23PB0,WBP_T85P_SAV,WBP_PPD4_SH,WBP_PPD4_SP,WBP_PD6_SH,WBP_PD6_SP;ALWAYS_INLINE void wi_batch_8f_prep(const u1 R11_C, const u1 B1_C, const u1 IS_AB1, const u1 F_FLIP) {const u1 B13_C = WI_B13_F;WI_R11_RT = R11_C;WI_B1_RT = B1_C;WI_IS6F_RT = 0u;if (!IS_AB1) WBP_WB23PB0 = s2_vx(WI_WB23, EV_PB24_U);else if (F_FLIP) WBP_WB23PB0 = s2_vn(WBP_WB23PB0);u8 pd1_u = EV_PD1_U; if ((u1)(R11_C^B1_C)) pd1_u = s2_vn(pd1_u);WBP_PD1U = pd1_u; if (R11_C) WBP_PD1U = s2_vn(pd1_u);u8 pd2_0 = EV_PD2_0; if (B13_C) pd2_0 = s2_vn(pd2_0);u8 pd2_1 = EV_PD2_1; if (B13_C) pd2_1 = s2_vn(pd2_1);WBP_PD20 = pd2_0;WBP_PD21 = pd2_1;u1 p_pd5e = EV_PD5_E; if (B1_C) p_pd5e = not1(p_pd5e); WI_PD5 = p_pd5e;u1 p_pd4_sh = EV_PD4_SH;WBP_PPD4_SH = p_pd4_sh;WBP_PPD4_SP = not1(p_pd4_sh);u1 p_d6_sh0 = EV_D6_SH0; if (B13_C) p_d6_sh0 = not1(p_d6_sh0);WBP_PD6_SH = p_d6_sh0;WBP_PD6_SP = not1(p_d6_sh0);WI_EXP4_0 = cf_x1(WI_KB4_0,p_pd4_sh);WI_EXP5_0 = cf_x1(WI_KB5_0,p_pd5e);WI_EXP6_0 = cf_x1(WI_KB6_0,p_d6_sh0);
WI_EXP4_1 = cf_x1(WI_KB4_1,p_pd4_sh);WI_EXP5_1 = cf_x1(WI_KB5_1,p_pd5e);WI_EXP6_1 = cf_x1(WI_KB6_1,p_d6_sh0);}ALWAYS_INLINE void wi_batch_6f_prep(const u1 R11_C, const u1 B1_C) {const u1 B13_C = WI_B13_F;WI_R11_RT = R11_C;WI_B1_RT = B1_C;WI_IS6F_RT = 1u;if (S2_U03_4) WI_UB4 = 0xffu; else WI_UB4 = 0u;if (S2_U03_5) WI_UB5 = 0xffu; else WI_UB5 = 0u;u8 pd1_u = EV_PD1_U; if ((u1)(R11_C^B1_C)) pd1_u = s2_vn(pd1_u);WBP_PD1U = pd1_u; if (R11_C) WBP_PD1U = s2_vn(pd1_u);u8 pd2_0 = EV_PD2_0; if (B13_C) pd2_0 = s2_vn(pd2_0);WBP_PD20 = pd2_0;u1 p_pd5e = EV_PD5_E; if (B1_C) p_pd5e = not1(p_pd5e); WI_PD5 = p_pd5e;u1 p_pd4_sh = EV_PD4_SH;WBP_PPD4_SH = p_pd4_sh;WBP_PPD4_SP = not1(p_pd4_sh);u1 p_d6_sh = EV_D6_SH0; if (B13_C) p_d6_sh = not1(p_d6_sh);WBP_PD6_SH = p_d6_sh;WBP_PD6_SP = not1(p_d6_sh);WI_EXP4_0 = cf_x1(WI_KB4_0,p_pd4_sh);WI_EXP5_0 = cf_x1(WI_KB5_0,p_pd5e);WI_EXP6_0 = cf_x1(WI_KB6_0,p_d6_sh);WI_EXP4_1 = cf_x1(WI_KB4_1,p_pd4_sh);WI_EXP5_1 = cf_x1(WI_KB5_1,p_pd5e);WI_EXP6_1 = cf_x1(WI_KB6_1,p_d6_sh);}
#define WI_LOAD_B9_(WB23_M) do { \
if (b9) { \
c11_0=WI_C11_10;c11_1=WI_C11_11;r13_sh=WI_R13_B1_SH;\
u11_sp0=EV_WB_U11_SP0_1;u11_sp1=EV_WB_U11_SP1_1;\
r12_sp0=WI_R12_B1_0;r12_sp1=WI_R12_B1_1;r13_sp0=WI_R13_B1_0;r13_sp1=WI_R13_B1_1;\
wb22_sp_b9=EV_WB_WB22_SP1;pd0_b9=EV_PD0_1;pd1_b9=s2_vn(WBP_PD1U);pd2_b9=WBP_PD21;\
pb24_b9=s2_vn(EV_PB24_U); if (WB23_M) t85pb_b9=s2_vn(WBP_T85PB0); else t85pb_b9=s2_vn(WBP_WB23PB0); u21_b9=EV_U21_1; \
w10_sh=EV_W10_SH1;u10_b9=U8_U10E1;z10_0=EV_WB_Z10_1;c21_sh=EV_C21_SH1;c21_sp=EV_C21_SP1;\
pd3_sh=EV_PD3Z_SH1;pd3_sp=EV_WB_PD3Z_SP1;r20p_b9=not1(RK_RB20);\
pd6_sh=not1(WBP_PD6_SH);pd6_sp=not1(WBP_PD6_SP);WI_U9=U8_U91;WI_Z9=Z8_Z91;\
} else { \
c11_0=WI_C11_00;c11_1=WI_C11_01;r13_sh=WI_R13_0;\
u11_sp0=EV_WB_U11_SP0_0;u11_sp1=EV_WB_U11_SP1_0;\
r12_sp0=WI_R12_1;r12_sp1=WI_U11_1;r13_sp0=WI_R13_1;r13_sp1=WI_U11_0;\
wb22_sp_b9=EV_WB_WB22_SP0;pd0_b9=EV_PD0_0;pd1_b9=WBP_PD1U;pd2_b9=WBP_PD20;\
pb24_b9=EV_PB24_U; if (WB23_M) t85pb_b9=WBP_T85PB0; else t85pb_b9=WBP_WB23PB0; u21_b9=EV_U21_0; \
w10_sh=EV_W10_SH0;u10_b9=U8_U10E0;if(WI_IS6F_RT) u10_b9=U6_U10E0;\
z10_0=EV_WB_Z10_0;c21_sh=EV_C21_SH0;c21_sp=EV_C21_SP0;\
pd3_sh=EV_PD3Z_SH0;pd3_sp=EV_WB_PD3Z_SP0;r20p_b9=RK_RB20;\
pd6_sh=WBP_PD6_SH;pd6_sp=WBP_PD6_SP;if(!WI_IS6F_RT){WI_U9=U8_U90;WI_Z9=Z8_Z90;} \
} \
if (WI_B1_RT) { t85pb_b9 = s2_vn(t85pb_b9); } WI_B9=b9; WI_PD1=pd1_b9; WI_PB24=pb24_b9; WI_T85_PB24=t85pb_b9; WI_R20P=r20p_b9; \
z10_1=s2_vn(z10_0);w10_sp=s2_vn(w10_sh);\
} while (0)
#define WI_SET_SLOT_(SP_FLAG) do { \
u1 _b10 = (u1)(is_b10&1u);WI_B10 = _b10;WI_SH = (SP_FLAG);\
if (!_b10) { WI_U21=u21_b9; WI_PD0=pd0_b9; WI_PD2=pd2_b9; WI_U10=u10_b9; WI_Z10=z10_0; WI_C11=c11_0; } \
else { WI_U21=s2_vn(u21_b9); WI_PD0=s2_vn(pd0_b9); WI_PD2=s2_vn(pd2_b9); WI_U10=s2_vn(u10_b9); WI_Z10=z10_1; WI_C11=c11_1; } \
if (!(SP_FLAG)) { \
WI_U14=EV_U14_SH; WI_C21=c21_sh; WI_PD3Z=pd3_sh; WI_WB22=EV_WB22_SH; WI_B11_Y=EV_U11_SH; WI_U11=EV_U11_SH; if (WI_R11_RT) WI_U11=s2_vn(EV_U11_SH); \
WI_R12=WI_R12_0;WI_R13=r13_sh;WI_U15L=EV_U15_SH;WI_U15N=EV_U15_SP;WI_U16L=EV_U16_SH;WI_U17L=EV_WB_U17_SH;WI_DU=EV_DU_SH;WI_PPD4=WBP_PPD4_SH;WI_PD6=pd6_sh;\
if (!_b10) { WI_W10Z7=w10_sh; if (b9) WI_M=WI_M_4; else WI_M=WI_M_0; } else { WI_W10Z7=s2_vn(w10_sh); if (b9) WI_M=WI_M_5; else WI_M=WI_M_1; } \
} else { \
u8 _u11s = u11_sp0; if (_b10) _u11s = u11_sp1; \
WI_U14=EV_U14_SP;WI_C21=c21_sp;WI_PD3Z=pd3_sp;WI_WB22=wb22_sp_b9;WI_R12=r12_sp0;WI_R13=r13_sp0;\
if (_b10) { WI_PD3Z=s2_vn(pd3_sp); WI_WB22=s2_vn(wb22_sp_b9); WI_R12=r12_sp1; WI_R13=r13_sp1; } \
WI_B11_Y=_u11s; WI_U11=_u11s; if (WI_R11_RT) WI_U11=s2_vn(_u11s); \
WI_U15L=EV_U15_SP;WI_U15N=EV_U15_SH;WI_U16L=EV_U16_SP;WI_U17L=EV_WB_U17_SP;WI_DU=EV_DU_SP;WI_PPD4=WBP_PPD4_SP;WI_PD6=pd6_sp;\
if (!_b10) { WI_W10Z7=w10_sp; if (b9) WI_M=WI_M_6; else WI_M=WI_M_2; } else { WI_W10Z7=s2_vn(w10_sp); if (b9) WI_M=WI_M_7; else WI_M=WI_M_3; } \
} \
} while (0)
ALWAYS_INLINE int wb_m0_impl(const u1 RB21_C, const u1 C0_C, const u1 C1_C, const u1 C2_C, const u1 C3_C) {u8 c11_0,c11_1,r13_sh,u11_sp0,u11_sp1,r12_sp0,r12_sp1,r13_sp0,r13_sp1,wb22_sp_b9;u8 pd0_b9,pd1_b9,pd2_b9,pb24_b9,t85pb_b9,u21_b9,w10_sh,w10_sp,u10_b9,z10_0,z10_1,c21_sh,c21_sp,pd3_sh,pd3_sp;u1 r20p_b9,pd6_sh,pd6_sp;u8 b9,is_b10;WI_T85P = WBP_T85P_SAV;for (b9 = 0u; b9 < 2u; b9++) {WI_LOAD_B9_(0u);for (is_b10 = 0u; is_b10 < 2u; is_b10++) {WI_SET_SLOT_(0u);int _rc = wi_roll_body(0u,RB21_C,C0_C,C1_C,C2_C,C3_C);if (_rc != 0 || HTC_DONE) return _rc;}}return 0;}ALWAYS_INLINE int wb_m1_impl(const u1 RB21_C, const u1 C0_C, const u1 C1_C, const u1 C2_C, const u1 C3_C) {u8 c11_0,c11_1,r13_sh,u11_sp0,u11_sp1,r12_sp0,r12_sp1,r13_sp0,r13_sp1,wb22_sp_b9;u8 pd0_b9,pd1_b9,pd2_b9,pb24_b9,t85pb_b9,u21_b9,w10_sh,w10_sp,u10_b9,z10_0,z10_1,c21_sh,c21_sp,pd3_sh,pd3_sp;u1 r20p_b9,pd6_sh,pd6_sp;u8 b9,is_b10;u8 nb9 = 2u; u8 nst = 2u; if (WI_IS6F_RT) { nb9 = 1u; nst = 4u; }WI_T85P = WBP_T85P_SAV; if (WI_B1_RT) WI_T85P = s2_vn(WBP_T85P_SAV);for (b9 = 0u; b9 < nb9; b9++) {WI_LOAD_B9_(1u);for (is_b10 = 0u; is_b10 < nst; is_b10++) {u1 _sp = 1u; if (WI_IS6F_RT) _sp = (u1)((is_b10>>1u)&1u);WI_SET_SLOT_(_sp);
int _rc = wi_roll_body(1u,RB21_C,C0_C,C1_C,C2_C,C3_C);if (_rc != 0 || HTC_DONE) return _rc;}}return 0;}
#undef WI_SET_SLOT_
#undef WI_LOAD_B9_
#define DEF_WBM(M,RB,C0,C1,C2,C3) NOINLINE int wb_m##M##_##RB##_##C0##C1##C2##C3(void) { return wb_m##M##_impl(RB##u,C0##u,C1##u,C2##u,C3##u); }
#define DEF_WBM_C3(M,RB,C0,C1,C2) DEF_WBM(M,RB,C0,C1,C2,0) DEF_WBM(M,RB,C0,C1,C2,1)
#define DEF_WBM_ALL(M,RB) DEF_WBM_C3(M,RB,0,0,0) DEF_WBM_C3(M,RB,0,0,1) DEF_WBM_C3(M,RB,0,1,0) DEF_WBM_C3(M,RB,0,1,1) DEF_WBM_C3(M,RB,1,0,0) DEF_WBM_C3(M,RB,1,0,1) DEF_WBM_C3(M,RB,1,1,0) DEF_WBM_C3(M,RB,1,1,1)
DEF_WBM_ALL(0,0) DEF_WBM_ALL(0,1) DEF_WBM_ALL(1,0) DEF_WBM_ALL(1,1)
#undef DEF_WBM
#undef DEF_WBM_C3
#undef DEF_WBM_ALL
#define CALL_P8(RB,C0,C1,C2,C3) do { int _r = wb_m0_##RB##_##C0##C1##C2##C3(); if (_r != 0 || HTC_DONE) return _r; return wb_m1_##RB##_##C0##C1##C2##C3(); } while (0)
#define CALL_M6(RB,C0,C1,C2,C3) return wb_m1_##RB##_##C0##C1##C2##C3()
#define DISP_WC3(MAC,RB,C0,C1,C2,C3) do { if (!(C3)) MAC(RB,C0,C1,C2,0); else MAC(RB,C0,C1,C2,1); } while (0)
#define DISP_W4(MAC,RB,C0,C1,C2,C3) do { if (!(C0)) { if (!(C1)) { if (!(C2)) DISP_WC3(MAC,RB,0,0,0,C3); else DISP_WC3(MAC,RB,0,0,1,C3); } else { if (!(C2)) DISP_WC3(MAC,RB,0,1,0,C3); else DISP_WC3(MAC,RB,0,1,1,C3); } } else { if (!(C1)) { if (!(C2)) DISP_WC3(MAC,RB,1,0,0,C3); else DISP_WC3(MAC,RB,1,0,1,C3); } else { if (!(C2)) DISP_WC3(MAC,RB,1,1,0,C3); else DISP_WC3(MAC,RB,1,1,1,C3); } } } while (0)
ALWAYS_INLINE int dispatch_wb8_pair(u1 rb,u1 c0,u1 c1,u1 c2,u1 c3) {CFG_2G(1);if (!rb) DISP_W4(CALL_P8,0,c0,c1,c2,c3); else DISP_W4(CALL_P8,1,c0,c1,c2,c3);}ALWAYS_INLINE int dispatch_wb6_m1(u1 rb,u1 c0,u1 c1,u1 c2,u1 c3) {CFG_2G(1);if (!rb) DISP_W4(CALL_M6,0,c0,c1,c2,c3); else DISP_W4(CALL_M6,1,c0,c1,c2,c3);}
#undef DISP_W4
#undef DISP_WC3
#undef CALL_M6
#undef CALL_P8
ALWAYS_INLINE void set_wi_r_8f(u8 ab,u8 fbm,u1 b13c,u1 fcc,u8 r12_sh,u8 r12_a0,u8 r12_b0,u8 r12_a1,u8 r12_b1,u8 r13_sh0,u8 r13_sh1,u8 r13_a0,u8 r13_b0,u8 r13_a1,u8 r13_b1) {if (ab) {u8 _t;_t=r12_a0;r12_a0=r12_b0;r12_b0=_t;_t=r12_a1;r12_a1=r12_b1;r12_b1=_t;if (fbm == 1u) { r13_sh0=s2_vn(r13_sh0); r13_sh1=s2_vn(r13_sh1); _t=s2_vn(r13_a0); r13_a0=s2_vn(r13_b0); r13_b0=_t; _t=s2_vn(r13_a1); r13_a1=s2_vn(r13_b1); r13_b1=_t; }
else { r12_sh=s2_vn(r12_sh); r12_a0=s2_vn(r12_a0); r12_b0=s2_vn(r12_b0); r12_a1=s2_vn(r12_a1); r12_b1=s2_vn(r12_b1); _t=r13_a0; r13_a0=r13_b0; r13_b0=_t; _t=r13_a1; r13_a1=r13_b1; r13_b1=_t;if (fbm == 2u) { r13_sh0=s2_vn(r13_sh0); r13_sh1=s2_vn(r13_sh1); r13_a0=s2_vn(r13_a0); r13_b0=s2_vn(r13_b0); r13_a1=s2_vn(r13_a1); r13_b1=s2_vn(r13_b1); } }}WI_R12_0=r12_sh;WI_R12_1=r12_a0;WI_U11_1=r12_b0;WI_R12_B1_0=r12_a1;WI_R12_B1_1=r12_b1;if (!b13c) { WI_R13_0=r13_sh0; WI_R13_1=r13_a0; WI_U11_0=r13_b0; WI_R13_B1_SH=r13_sh1; WI_R13_B1_0=r13_a1; WI_R13_B1_1=r13_b1; }
else { WI_R13_0=s2_vn(r13_sh0); WI_R13_1=s2_vn(r13_a0); WI_U11_0=s2_vn(r13_b0); WI_R13_B1_SH=s2_vn(r13_sh1); WI_R13_B1_0=s2_vn(r13_a1); WI_R13_B1_1=s2_vn(r13_b1); }WI_B13_F=b13c;u8 c00=Z8_S3V0,c10=Z8_S3V1,c01=Z8_S3V2,c11=Z8_S3V3;if (ab) { c00=Z8_S31V0; c10=Z8_S31V1; c01=Z8_S31V2; c11=Z8_S31V3; }if (!fcc) { WI_C11_00=c00; WI_C11_01=c10; WI_C11_10=c01; WI_C11_11=c11; }
else { WI_C11_00=s2_vn(c00); WI_C11_01=s2_vn(c10); WI_C11_10=s2_vn(c01); WI_C11_11=s2_vn(c11); }}ALWAYS_INLINE void set_wi_r_6f(u8 ab,u8 fbm,u1 b13c,u1 fcc,u8 r12_sh,u8 r12_a0,u8 r12_b0,u8 r13_sh0,u8 r13_a0,u8 r13_b0) {if (ab) {u8 _t;_t=r12_a0;r12_a0=r12_b0;r12_b0=_t;if (fbm == 1u) { r13_sh0=s2_vn(r13_sh0); _t=s2_vn(r13_a0); r13_a0=s2_vn(r13_b0); r13_b0=_t; }
else { r12_sh=s2_vn(r12_sh); r12_a0=s2_vn(r12_a0); r12_b0=s2_vn(r12_b0); _t=r13_a0; r13_a0=r13_b0; r13_b0=_t;if (fbm == 2u) { r13_sh0=s2_vn(r13_sh0); r13_a0=s2_vn(r13_a0); r13_b0=s2_vn(r13_b0); } }}WI_R12_0=r12_sh;WI_R12_1=r12_a0;WI_U11_1=r12_b0;if (!b13c) { WI_R13_0=r13_sh0; WI_R13_1=r13_a0; WI_U11_0=r13_b0; }
else { WI_R13_0=s2_vn(r13_sh0); WI_R13_1=s2_vn(r13_a0); WI_U11_0=s2_vn(r13_b0); }WI_B13_F=b13c;u8 c0=Z6_S3V0,c1=Z6_S3V1;if (ab) { c0=Z6_S31V0; c1=Z6_S31V1; }if (!fcc) { WI_C11_00=c0; WI_C11_01=c1; }
else { WI_C11_00=s2_vn(c0); WI_C11_01=s2_vn(c1); }}ALWAYS_INLINE int ev8f_tail_spec(const u1 FB_MODE, const u1 ZP_MODE, const u1 R11_C, const u1 B1_C, const u1 B12_C, const u1 FC_C) {const u1 B13_C = (u1)(B1_C^B12_C);const u1 AB_C = (u1)(FB_MODE != 0u);if (!AB_C) { I_INC(s2_ev_a0); if (B1_C == R11_C) { if (CAP_INC_(W_S2_8F_EQ, &CNT_S2_8F_EQ)) return CAP_ABORT; } else { if (CAP_INC_(W_S2_8F_NE, &CNT_S2_8F_NE)) return CAP_ABORT; } }
else { I_INC(s2_ev_a1); if (B1_C == R11_C) { if (CAP_INC_(W_S2_8F_A1EQ, &CNT_S2_8F_A1EQ)) return CAP_ABORT; } else { if (CAP_INC_(W_S2_8F_A1NE, &CNT_S2_8F_A1NE)) return CAP_ABORT; } }u8 z14_a0 = EV_Z14_A0,z14_b0 = EV_Z14_B0,z14_a1 = EV_Z14_A1,z14_b1 = EV_Z14_B1;if (ZP_MODE < 2u) {if ((u1)(ZP_MODE^B13_C)) { z14_a0 = s2_vn(z14_a0); z14_b0 = s2_vn(z14_b0); z14_a1 = s2_vn(z14_a1); z14_b1 = s2_vn(z14_b1); }} else {u1 mz14 = cf_x1(EV_Z14P,B13_C);z14_a0 = s2_cnot8(mz14,z14_a0);z14_b0 = s2_cnot8(mz14,z14_b0);z14_a1 = s2_cnot8(mz14,z14_a1);z14_b1 = s2_cnot8(mz14,z14_b1);}if (AB_C) { z14_a0 = s2_vn(z14_a0); z14_b0 = s2_vn(z14_b0); z14_a1 = s2_vn(z14_a1); z14_b1 = s2_vn(z14_b1); }u8 r12_sh = EV_R12_SH,r12_sp0_0 = EV_R12_SP0_0,r12_sp1_0 = EV_R12_SP1_0,r12_sp0_1 = EV_R12_SP0_1,r12_sp1_1 = EV_R12_SP1_1;u8 r13_sh0 = EV_R13_SH0,r13_sh1 = EV_R13_SH1,r13_sp0_0 = EV_R13_SP0_0,r13_sp1_0 = EV_R13_SP1_0,r13_sp0_1 = EV_R13_SP0_1,r13_sp1_1 = EV_R13_SP1_1;u8 bd18_sh0 = EV_BD18_SH0,bd18_sh1 = EV_BD18_SH1,bd18_sp0_0 = EV_BD18_SP0_0,bd18_sp1_0 = EV_BD18_SP1_0,bd18_sp0_1 = EV_BD18_SP0_1,bd18_sp1_1 = EV_BD18_SP1_1;
u8 u11_sp0_0 = EV_U11_SP0_0,u11_sp1_0 = EV_U11_SP1_0,u11_sp0_1 = EV_U11_SP0_1,u11_sp1_1 = EV_U11_SP1_1;if (AB_C) {u8 _t;_t = u11_sp0_0;u11_sp0_0 = u11_sp1_0;u11_sp1_0 = _t;_t = u11_sp0_1;u11_sp0_1 = u11_sp1_1;u11_sp1_1 = _t;_t = r12_sp0_0;r12_sp0_0 = r12_sp1_0;r12_sp1_0 = _t;_t = r12_sp0_1;r12_sp0_1 = r12_sp1_1;r12_sp1_1 = _t;bd18_sh0 = EV_BD18_B_SH0;bd18_sh1 = EV_BD18_B_SH1;bd18_sp0_0 = EV_BD18_B_SP1_0;bd18_sp1_0 = EV_BD18_B_SP0_0;bd18_sp0_1 = EV_BD18_B_SP1_1;bd18_sp1_1 = EV_BD18_B_SP0_1;if (FB_MODE == 1u) {r13_sh0 = s2_vn(r13_sh0);r13_sh1 = s2_vn(r13_sh1);r13_sp0_0 = s2_vn(EV_R13_SP1_0);r13_sp1_0 = s2_vn(EV_R13_SP0_0);r13_sp0_1 = s2_vn(EV_R13_SP1_1);r13_sp1_1 = s2_vn(EV_R13_SP0_1);} else {r12_sh = s2_vn(r12_sh);r12_sp0_0 = s2_vn(r12_sp0_0);r12_sp1_0 = s2_vn(r12_sp1_0);r12_sp0_1 = s2_vn(r12_sp0_1);r12_sp1_1 = s2_vn(r12_sp1_1);r13_sh0 = EV_R13_SH0;r13_sh1 = EV_R13_SH1;r13_sp0_0 = EV_R13_SP1_0;r13_sp1_0 = EV_R13_SP0_0;r13_sp0_1 = EV_R13_SP1_1;r13_sp1_1 = EV_R13_SP0_1;if (FB_MODE == 2u) {r13_sh0 = s2_vn(r13_sh0);r13_sh1 = s2_vn(r13_sh1);r13_sp0_0 = s2_vn(r13_sp0_0);r13_sp1_0 = s2_vn(r13_sp1_0);r13_sp0_1 = s2_vn(r13_sp0_1);r13_sp1_1 = s2_vn(r13_sp1_1);}WI_WB23 = s2_vn(WI_WB23);}}
u8 hsh0,hsh1,hsp0,hsp1;u8 _c0_0 = Z8_S3V0,_c1_0 = Z8_S3V1,_c0_1 = Z8_S3V2,_c1_1 = Z8_S3V3;if (AB_C) { _c0_0 = Z8_S31V0; _c1_0 = Z8_S31V1; _c0_1 = Z8_S31V2; _c1_1 = Z8_S31V3; }calc_4b_const(R11_C,B1_C,B12_C,FC_C,r12_sh,EV_U11_SH,r13_sh0,bd18_sh0,z14_a0,z14_b0,_c0_0,_c1_0,u11_sp0_0,r12_sp0_0,r13_sp0_0,u11_sp1_0,r12_sp1_0,r13_sp1_0,bd18_sp0_0,bd18_sp1_0,&hsh0,&hsh1,&hsp0,&hsp1);P_RECORD_F0(0,RK_B3,0u,AB_C,hsh0,hsh1,hsp0,hsp1);WI_M_0 = hsh0;WI_M_1 = hsh1;WI_M_2 = hsp0;WI_M_3 = hsp1;calc_4b_const(R11_C,B1_C,B12_C,FC_C,r12_sh,EV_U11_SH,r13_sh1,bd18_sh1,z14_a1,z14_b1,_c0_1,_c1_1,u11_sp0_1,r12_sp0_1,r13_sp0_1,u11_sp1_1,r12_sp1_1,r13_sp1_1,bd18_sp0_1,bd18_sp1_1,&hsh0,&hsh1,&hsp0,&hsp1);P_RECORD_F0(0,RK_B3,1u,AB_C,hsh0,hsh1,hsp0,hsp1);WI_M_4 = hsh0;WI_M_5 = hsh1;WI_M_6 = hsp0;WI_M_7 = hsp1;return 0;}ALWAYS_INLINE int ev6f_tail_spec(const u1 FB_MODE, const u1 ZP_MODE, const u1 R11_C, const u1 B1_C, const u1 B12_C, const u1 FC_C) {const u1 B13_C = (u1)(B1_C^B12_C);const u1 AB_C = (u1)(FB_MODE != 0u);if (!AB_C) { I_INC(s2_ev_a0); if (B1_C == R11_C) { if (CAP_INC_(W_S2_6F_EQ, &CNT_S2_6F_EQ)) return CAP_ABORT; } else { if (CAP_INC_(W_S2_6F_NE, &CNT_S2_6F_NE)) return CAP_ABORT; } }
else { I_INC(s2_ev_a1); if (B1_C == R11_C) { if (CAP_INC_(W_S2_6F_A1EQ, &CNT_S2_6F_A1EQ)) return CAP_ABORT; } else { if (CAP_INC_(W_S2_6F_A1NE, &CNT_S2_6F_A1NE)) return CAP_ABORT; } }u8 z14_a0 = EV_Z14_A0,z14_b0 = EV_Z14_B0;if (ZP_MODE < 2u) {if ((u1)(ZP_MODE^B13_C)) { z14_a0 = s2_vn(z14_a0); z14_b0 = s2_vn(z14_b0); }} else {u1 mz14 = cf_x1(EV_Z14P,B13_C);z14_a0 = s2_cnot8(mz14,z14_a0);z14_b0 = s2_cnot8(mz14,z14_b0);}if (AB_C) { z14_a0 = s2_vn(z14_a0); z14_b0 = s2_vn(z14_b0); }u8 r12_sh = EV_R12_SH,r12_sp0_0 = EV_R12_SP0_0,r12_sp1_0 = EV_R12_SP1_0;u8 r13_sh0 = EV_R13_SH0,r13_sp0_0 = EV_R13_SP0_0,r13_sp1_0 = EV_R13_SP1_0;u8 bd18_sh0 = EV_BD18_SH0,bd18_sp0_0 = EV_BD18_SP0_0,bd18_sp1_0 = EV_BD18_SP1_0;u8 u11_sp0_0 = EV_U11_SP0_0,u11_sp1_0 = EV_U11_SP1_0;if (AB_C) {u8 _t;_t = u11_sp0_0;u11_sp0_0 = u11_sp1_0;u11_sp1_0 = _t;_t = r12_sp0_0;r12_sp0_0 = r12_sp1_0;r12_sp1_0 = _t;bd18_sh0 = EV_BD18_B_SH0;bd18_sp0_0 = EV_BD18_B_SP1_0;bd18_sp1_0 = EV_BD18_B_SP0_0;if (FB_MODE == 1u) {r13_sh0 = s2_vn(r13_sh0);r13_sp0_0 = s2_vn(EV_R13_SP1_0);r13_sp1_0 = s2_vn(EV_R13_SP0_0);} else {r12_sh = s2_vn(r12_sh);r12_sp0_0 = s2_vn(r12_sp0_0);r12_sp1_0 = s2_vn(r12_sp1_0);r13_sh0 = EV_R13_SH0;
r13_sp0_0 = EV_R13_SP1_0;r13_sp1_0 = EV_R13_SP0_0;if (FB_MODE == 2u) {r13_sh0 = s2_vn(r13_sh0);r13_sp0_0 = s2_vn(r13_sp0_0);r13_sp1_0 = s2_vn(r13_sp1_0);}}}u8 hsh0,hsh1,hsp0,hsp1;u8 Z6_c0 = Z6_S3V0,Z6_c1 = Z6_S3V1;if (AB_C) { Z6_c0 = Z6_S31V0; Z6_c1 = Z6_S31V1; }calc_4b_const(R11_C,B1_C,B12_C,FC_C,r12_sh,EV_U11_SH,r13_sh0,bd18_sh0,z14_a0,z14_b0,Z6_c0,Z6_c1,u11_sp0_0,r12_sp0_0,r13_sp0_0,u11_sp1_0,r12_sp1_0,r13_sp1_0,bd18_sp0_0,bd18_sp1_0,&hsh0,&hsh1,&hsp0,&hsp1);P_RECORD_F0(1,RK_B3,0u,AB_C,hsh0,hsh1,hsp0,hsp1);WI_M_0 = hsh0;WI_M_1 = hsh1;WI_M_2 = hsp0;WI_M_3 = hsp1;return 0;}
#define DEF_ET8_A0(R,B1,B12,F,Z) NOINLINE int ev8f_a0_##R##B1##B12##F##Z(void) { return ev8f_tail_spec(0u, Z##u, R##u, B1##u, B12##u, F##u); }
#define DEF_ET8_A10(R,B1,B12,F,Z) NOINLINE int ev8f_a10_##R##B1##B12##F##Z(void) { return ev8f_tail_spec(1u, Z##u, R##u, B1##u, B12##u, F##u); }
#define DEF_ET8_A11(R,B1,B12,F) NOINLINE int ev8f_a110_##R##B1##B12##F(void) { return ev8f_tail_spec(2u, 2u, R##u, B1##u, B12##u, F##u); } \
NOINLINE int ev8f_a111_##R##B1##B12##F(void) { return ev8f_tail_spec(3u,2u,R##u,B1##u,B12##u,F##u);}
#define DEF_ET6_A0(R,B1,B12,F,Z) NOINLINE int ev6f_a0_##R##B1##B12##F##Z(void) { return ev6f_tail_spec(0u, Z##u, R##u, B1##u, B12##u, F##u); }
#define DEF_ET6_A10(R,B1,B12,F,Z) NOINLINE int ev6f_a10_##R##B1##B12##F##Z(void) { return ev6f_tail_spec(1u, Z##u, R##u, B1##u, B12##u, F##u); }
#define DEF_ET6_A11(R,B1,B12,F) NOINLINE int ev6f_a110_##R##B1##B12##F(void) { return ev6f_tail_spec(2u, 2u, R##u, B1##u, B12##u, F##u); } \
NOINLINE int ev6f_a111_##R##B1##B12##F(void) { return ev6f_tail_spec(3u,2u,R##u,B1##u,B12##u,F##u);}
#define DEF_ET_Z(M,R,B1,B12,F) M(R,B1,B12,F,0) M(R,B1,B12,F,1)
#define DEF_ET_16Z(M) \
DEF_ET_Z(M,0,0,0,0) DEF_ET_Z(M,0,0,0,1) DEF_ET_Z(M,0,0,1,0) DEF_ET_Z(M,0,0,1,1) \
DEF_ET_Z(M,0,1,0,0) DEF_ET_Z(M,0,1,0,1) DEF_ET_Z(M,0,1,1,0) DEF_ET_Z(M,0,1,1,1) \
DEF_ET_Z(M,1,0,0,0) DEF_ET_Z(M,1,0,0,1) DEF_ET_Z(M,1,0,1,0) DEF_ET_Z(M,1,0,1,1) \
DEF_ET_Z(M,1,1,0,0) DEF_ET_Z(M,1,1,0,1) DEF_ET_Z(M,1,1,1,0) DEF_ET_Z(M,1,1,1,1)
#define DEF_ET_16(M) \
M(0,0,0,0) M(0,0,0,1) M(0,0,1,0) M(0,0,1,1) M(0,1,0,0) M(0,1,0,1) M(0,1,1,0) M(0,1,1,1) \
M(1,0,0,0) M(1,0,0,1) M(1,0,1,0) M(1,0,1,1) M(1,1,0,0) M(1,1,0,1) M(1,1,1,0) M(1,1,1,1)
DEF_ET_16Z(DEF_ET8_A0) DEF_ET_16Z(DEF_ET8_A10) DEF_ET_16(DEF_ET8_A11)DEF_ET_16Z(DEF_ET6_A0) DEF_ET_16Z(DEF_ET6_A10) DEF_ET_16(DEF_ET6_A11)
#undef DEF_ET8_A0
#undef DEF_ET8_A10
#undef DEF_ET8_A11
#undef DEF_ET6_A0
#undef DEF_ET6_A10
#undef DEF_ET6_A11
#undef DEF_ET_Z
#undef DEF_ET_16Z
#undef DEF_ET_16
#undef DEF_WB_ALL
#define DISP_5B(PFX, R, B1, B12, F, Z) do { \
CFG_2G(5);\
if (!(R)) { \
if (!(B1)) { \
if (!(B12)) { if (!(F)) { if (!(Z)) return PFX##_00000(); return PFX##_00001(); } else { if (!(Z)) return PFX##_00010(); return PFX##_00011(); } } \
else { if (!(F)) { if (!(Z)) return PFX##_00100(); return PFX##_00101(); } else { if (!(Z)) return PFX##_00110(); return PFX##_00111(); } } \
} else { \
if (!(B12)) { if (!(F)) { if (!(Z)) return PFX##_01000(); return PFX##_01001(); } else { if (!(Z)) return PFX##_01010(); return PFX##_01011(); } } \
else { if (!(F)) { if (!(Z)) return PFX##_01100(); return PFX##_01101(); } else { if (!(Z)) return PFX##_01110(); return PFX##_01111(); } } \
} \
} else { \
if (!(B1)) { \
if (!(B12)) { if (!(F)) { if (!(Z)) return PFX##_10000(); return PFX##_10001(); } else { if (!(Z)) return PFX##_10010(); return PFX##_10011(); } } \
else { if (!(F)) { if (!(Z)) return PFX##_10100(); return PFX##_10101(); } else { if (!(Z)) return PFX##_10110(); return PFX##_10111(); } } \
} else { \
if (!(B12)) { if (!(F)) { if (!(Z)) return PFX##_11000(); return PFX##_11001(); } else { if (!(Z)) return PFX##_11010(); return PFX##_11011(); } } \
else { if (!(F)) { if (!(Z)) return PFX##_11100(); return PFX##_11101(); } else { if (!(Z)) return PFX##_11110(); return PFX##_11111(); } } \
} \
} \
} while (0)
#define DISP_4B(PFX, R, B1, B12, F) do { \
CFG_2G(4);\
if (!(R)) { \
if (!(B1)) { if (!(B12)) { if (!(F)) return PFX##_0000(); return PFX##_0001(); } else { if (!(F)) return PFX##_0010(); return PFX##_0011(); } } \
else { if (!(B12)) { if (!(F)) return PFX##_0100(); return PFX##_0101(); } else { if (!(F)) return PFX##_0110(); return PFX##_0111(); } } \
} else { \
if (!(B1)) { if (!(B12)) { if (!(F)) return PFX##_1000(); return PFX##_1001(); } else { if (!(F)) return PFX##_1010(); return PFX##_1011(); } } \
else { if (!(B12)) { if (!(F)) return PFX##_1100(); return PFX##_1101(); } else { if (!(F)) return PFX##_1110(); return PFX##_1111(); } } \
} \
} while (0)
ALWAYS_INLINE int dispatch_ev8f_a0(u1 r,u1 b1,u1 b12,u1 f,u1 z) { DISP_5B(ev8f_a0,r,b1,b12,f,z);}ALWAYS_INLINE int dispatch_ev8f_a10(u1 r,u1 b1,u1 b12,u1 f,u1 z) { DISP_5B(ev8f_a10,r,b1,b12,f,z);}ALWAYS_INLINE int dispatch_ev8f_a110(u1 r,u1 b1,u1 b12,u1 f) { DISP_4B(ev8f_a110,r,b1,b12,f);}ALWAYS_INLINE int dispatch_ev8f_a111(u1 r,u1 b1,u1 b12,u1 f) { DISP_4B(ev8f_a111,r,b1,b12,f);}ALWAYS_INLINE int dispatch_ev6f_a0(u1 r,u1 b1,u1 b12,u1 f,u1 z) { DISP_5B(ev6f_a0,r,b1,b12,f,z);}ALWAYS_INLINE int dispatch_ev6f_a10(u1 r,u1 b1,u1 b12,u1 f,u1 z) { DISP_5B(ev6f_a10,r,b1,b12,f,z);}ALWAYS_INLINE int dispatch_ev6f_a110(u1 r,u1 b1,u1 b12,u1 f) { DISP_4B(ev6f_a110,r,b1,b12,f);}ALWAYS_INLINE int dispatch_ev6f_a111(u1 r,u1 b1,u1 b12,u1 f) { DISP_4B(ev6f_a111,r,b1,b12,f);}
#undef DISP_5B
#undef DISP_4B
ALWAYS_INLINE void ev8_p1_b(const u1 U18, const u1 U19, const u1 U20, const u1 U21, const u1 B3) {u1 pc = (u1)(U18^U21);u1 pu11 = S2_U03_1; if (U18) pu11 = not1(pu11);u1 pu12 = S2_U03_2; if (U19) pu12 = not1(pu12);u1 pu13 = S2_U03_3; if (U20) pu13 = not1(pu13);u1 u11sp = pu11; if (U19) u11sp = not1(u11sp);u1 bw18 = RK_RB7; if (U18) bw18 = not1(bw18);u1 bw19 = RK_RB8; if (U19) bw19 = not1(bw19);u1 bw20 = RK_RB9; if (U20) bw20 = not1(bw20);u1 b4 = RK_B4; if (U19) b4 = not1(b4);u1 b5 = RK_B5; if (U20) b5 = not1(b5);u1 b6 = RK_B6; if (U21) b6 = not1(b6);u1 bp12 = cf_x1(RK_B1, S2_U03_2); if ((u1)(U19^U20)) bp12 = not1(bp12);u1 bp13 = cf_x1(RK_B2, S2_U03_3); if ((u1)(U20^U21)) bp13 = not1(bp13);u1 bpd3 = S2_U03_0; if (U21) bpd3 = not1(bpd3);EP_PU11 = pu11;EP_U11SP = u11sp;EP_BW18 = bw18;EP_BW19 = bw19;EP_BW20 = bw20;EP_B4 = b4;EP_B5 = b5;EP_B6 = b6;EP_BPU12 = bp12;EP_BPU13 = bp13;EP_BPD3Z = bpd3;EP_U15 = U19;EP_U16 = U20;EP_U17 = U21;u8 v;v = P_U8_PC18; if (pc) v = s2_vn(v); EP_PC18E = v;v = P_U8_PD0_U0; if (U18) v = s2_vn(v); EP_PD00 = v;v = P_U8_PD0_U1; if (U18) v = s2_vn(v); EP_PD01 = v;v = P_U8_PD1_U; if (U19) v = s2_vn(v); EP_PD1U = v;
v = P_U8_PD2_U0; if (U20) v = s2_vn(v); EP_PD20 = v;v = P_U8_PD2_U1; if (U20) v = s2_vn(v); EP_PD21 = v;v = U8_U6U10; if (U21) v = s2_vn(v); EP_U21B0 = v;u1 pd4 = cf_x1(S2_U03_1, cf_x1(RK_RB18, B3)); if (U19) pd4 = not1(pd4); EV_PD4_SH = pd4;u1 pd5 = cf_x1(S2_U03_2, RK_RB19); if (U20) pd5 = not1(pd5); EV_PD5_E = pd5;}ALWAYS_INLINE void ev6_p1u_b(const u1 U18, const u1 U19, const u1 U20, const u1 U21, const u1 B3) {u1 pc = S2_U03_4; if ((u1)(U18^U21)) pc = not1(pc);u8 v;v = P_U6_PC18; if (pc) v = s2_vn(v); EP_PC18E = v;v = P_U6_PD2_U; if (U20) v = s2_vn(v); EP_PD20 = v;v = U6_U6U10; if (U21) v = s2_vn(v); EP_U21B0 = v;v = P_U6_PD0_U; if (U18) v = s2_vn(v); EP_PD0P = v;v = P_U6_PD1_U; if (U19) v = s2_vn(v); EP_PD1P = v;u1 bw18 = RK_RB7; if (U18) bw18 = not1(bw18);u1 bw19 = RK_RB8; if (U19) bw19 = not1(bw19);u1 bw20 = RK_RB9; if (U20) bw20 = not1(bw20);u1 b6 = RK_B6; if (U21) b6 = not1(b6);u1 bpd3 = S2_U03_0; if (U21) bpd3 = not1(bpd3);u1 bp13 = cf_x1(RK_B2, S2_U03_3); if ((u1)(U20^U21)) bp13 = not1(bp13);u1 pu11p = S2_U03_1; if (U18) pu11p = not1(pu11p);u1 u15p = S2_U03_5; if (U19) u15p = not1(u15p);u1 u11sp = cf_x1(S2_U03_1, S2_U03_5); if ((u1)(U18^U19)) u11sp = not1(u11sp);
u1 bp12 = cf_x1(RK_B1, S2_U03_2); if ((u1)(U19^U20)) bp12 = not1(bp12);EP_BW18 = bw18;EP_BW19 = bw19;EP_BW20 = bw20;EP_B6 = b6;EP_BPD3Z = bpd3;EP_BPU13 = bp13;EP_U17 = U21;EP_PU11P = pu11p;EP_U15P = u15p;EP_U11SP = u11sp;EP_BPU12 = bp12;u1 b5p = RK_B5; if (U20) b5p = not1(b5p); EP_B5P = b5p;u1 pd4p = cf_x1(cf_x1(S2_U03_1, S2_U03_5), cf_x1(RK_RB18, B3)); if (U19) pd4p = not1(pd4p); EP_PD4P = pd4p;u1 pd5p = cf_x1(S2_U03_2, RK_RB19); if (U20) pd5p = not1(pd5p); EP_PD5P = pd5p;EP_B4P = cf_x1(RK_B4, S2_U03_5); if (U19) EP_B4P = not1(EP_B4P);EP_U16 = U20;}ALWAYS_INLINE void ev6_p1t_b(const u1 T74, const u1 T85) {u8 v;v = U6_U7; if (T74) v = s2_vn(v); EP_T74P = v;v = U6_U8; if (T85) v = s2_vn(v); EP_T85P = v;v = EP_PD0P; if (T74) v = s2_vn(v); EP_PD00 = v;v = EP_PD1P; if (T85) v = s2_vn(v); EP_PD1U = v;u1 x;x = EP_PU11P; if (T74) x = not1(x); EP_PU11 = x;x = EP_U15P; if (T74) x = not1(x); EP_U15 = x;x = EP_U16; if (T85) x = not1(x); EP_U16 = x;x = EP_B4P; if (T74) x = not1(x); EP_B4 = x;x = EP_B5P; if (T85) x = not1(x); EP_B5 = x;x = EP_PD4P; if (T74) x = not1(x); EV_PD4_SH = x;x = EP_PD5P; if (T85) x = not1(x); EV_PD5_E = x;}
ALWAYS_INLINE void ev8_p2a_b(const u1 W18, const u1 W19, const u1 W20) {u8 v;v = U8_U7; if (W18) v = s2_vn(v); EP_WP18 = v;v = U8_U4U8; if (W19) v = s2_vn(v); EP_WP19 = v;v = U8_U5U90; if (W20) v = s2_vn(v); EP_WP20 = v;}ALWAYS_INLINE void ev6_p2a_b(const u1 W18, const u1 W19, const u1 W20) {u8 v;v = U6_U7; if (W18) v = s2_vn(v); EP_WP18 = v;v = U6_U8; if (W19) v = s2_vn(v); EP_WP19 = v;v = U6_U90; if (W20) v = s2_vn(v); EP_WP20 = v;}ALWAYS_INLINE void ev8_p2b_b(const u1 B4, const u1 B5) {u8 v;v = EP_U150P; if (B4) v = s2_vn(v); EP_U15M0 = v;v = EP_U151P; if (B4) v = s2_vn(v); EP_U15M1 = v;v = EP_U160P; if (B5) v = s2_vn(v); EP_U16M0 = v;v = EP_U161P; if (B5) v = s2_vn(v); EP_U16M1 = v;}ALWAYS_INLINE void ev6_p2b_b(const u1 B4, const u1 B5) {u8 v;v = EP_U150P; if (B4) v = s2_vn(v); EP_U15M0 = v;v = EP_U151P; if (B4) v = s2_vn(v); EP_U15M1 = v;v = EP_U160P; if (B5) v = s2_vn(v); EP_U16M0 = v;v = EP_U161P; if (B5) v = s2_vn(v); EP_U16M1 = v;}ALWAYS_INLINE void ev_p3a_b(const u1 RB, const u1 BPD3, const u1 B6) {u8 v;v = EP_T21; if (RB) v = s2_vn(v); EP_C2100 = v;v = EP_PDT21; if (BPD3) v = s2_vn(v); EP_PD3ZR = v;v = EP_U170P; if (B6) v = s2_vn(v); EP_U17M0 = v;
v = EP_U171P; if (B6) v = s2_vn(v); EP_U17M1 = v;}ALWAYS_INLINE void ev8_p3b_b(const u1 BP12, const u1 BP13) {u8 v;v = P_U8_U4Z5; if (BP12) v = s2_vn(v); EP_PU12M = v;v = P_U8_U5Z6; if (BP13) v = s2_vn(v); EP_PU13M = v;}ALWAYS_INLINE void ev6_p3b_b(const u1 BP12, const u1 BP13) {u8 v;v = EP_Z16S; if (BP12) v = s2_vn(v); EP_R12S = v;v = EP_Z16A; if (BP12) v = s2_vn(v); EP_R12A = v;v = Z6_Z6; if (BP13) v = s2_vn(v); EP_PU13M = v;}ALWAYS_INLINE void ev_p4a_b(const u1 PU11, const u1 BT15) {u8 v;v = EP_U11X; if (PU11) v = s2_vn(v); EP_U11S = v;v = EP_Z14SP; if (BT15) v = s2_vn(v); EP_T15A = v;}ALWAYS_INLINE void ev_p4b_b(const u1 U11SP) {u8 v = EP_U11SX; if (U11SP) v = s2_vn(v); EP_U11SA = v;}
#define EV_D4(N,B,F) \
NOINLINE void N##_0000(void){F(0u,0u,0u,0u,B);} NOINLINE void N##_0001(void){F(0u,0u,0u,1u,B);} \
NOINLINE void N##_0010(void){F(0u,0u,1u,0u,B);} NOINLINE void N##_0011(void){F(0u,0u,1u,1u,B);} \
NOINLINE void N##_0100(void){F(0u,1u,0u,0u,B);} NOINLINE void N##_0101(void){F(0u,1u,0u,1u,B);} \
NOINLINE void N##_0110(void){F(0u,1u,1u,0u,B);} NOINLINE void N##_0111(void){F(0u,1u,1u,1u,B);} \
NOINLINE void N##_1000(void){F(1u,0u,0u,0u,B);} NOINLINE void N##_1001(void){F(1u,0u,0u,1u,B);} \
NOINLINE void N##_1010(void){F(1u,0u,1u,0u,B);} NOINLINE void N##_1011(void){F(1u,0u,1u,1u,B);} \
NOINLINE void N##_1100(void){F(1u,1u,0u,0u,B);} NOINLINE void N##_1101(void){F(1u,1u,0u,1u,B);} \
NOINLINE void N##_1110(void){F(1u,1u,1u,0u,B);} NOINLINE void N##_1111(void){F(1u,1u,1u,1u,B);}
#define EV_D3(N,F) \
NOINLINE void N##_000(void){F(0u,0u,0u);} NOINLINE void N##_001(void){F(0u,0u,1u);} \
NOINLINE void N##_010(void){F(0u,1u,0u);} NOINLINE void N##_011(void){F(0u,1u,1u);} \
NOINLINE void N##_100(void){F(1u,0u,0u);} NOINLINE void N##_101(void){F(1u,0u,1u);} \
NOINLINE void N##_110(void){F(1u,1u,0u);} NOINLINE void N##_111(void){F(1u,1u,1u);}
#define EV_D2(N,F) \
NOINLINE void N##_00(void){F(0u,0u);} NOINLINE void N##_01(void){F(0u,1u);} \
NOINLINE void N##_10(void){F(1u,0u);} NOINLINE void N##_11(void){F(1u,1u);}
#define EV_D1(N,F) NOINLINE void N##_0(void){F(0u);} NOINLINE void N##_1(void){F(1u);}
#define EV_CALL4(N,A,B,C,D) do{CFG_2G(4);if(!(A)){if(!(B)){if(!(C)){if(!(D))N##_0000();else N##_0001();}else{if(!(D))N##_0010();else N##_0011();}}else{if(!(C)){if(!(D))N##_0100();else N##_0101();}else{if(!(D))N##_0110();else N##_0111();}}}else{if(!(B)){if(!(C)){if(!(D))N##_1000();else N##_1001();}else{if(!(D))N##_1010();else N##_1011();}}else{if(!(C)){if(!(D))N##_1100();else N##_1101();}else{if(!(D))N##_1110();else N##_1111();}}}}while(0)
#define EV_CALL3(N,A,B,C) do{CFG_2G(3);if(!(A)){if(!(B)){if(!(C))N##_000();else N##_001();}else{if(!(C))N##_010();else N##_011();}}else{if(!(B)){if(!(C))N##_100();else N##_101();}else{if(!(C))N##_110();else N##_111();}}}while(0)
#define EV_CALL2(N,A,B) do{CFG_2G(2);if(!(A)){if(!(B))N##_00();else N##_01();}else{if(!(B))N##_10();else N##_11();}}while(0)
#define EV_CALL1(N,A) do{CFG_2G(1);if(!(A))N##_0();else N##_1();}while(0)
#define EV_D4R(N,F) \
NOINLINE void N##_0000(void){F(0u,0u,0u,0u,RK_B3);} NOINLINE void N##_0001(void){F(0u,0u,0u,1u,RK_B3);} \
NOINLINE void N##_0010(void){F(0u,0u,1u,0u,RK_B3);} NOINLINE void N##_0011(void){F(0u,0u,1u,1u,RK_B3);} \
NOINLINE void N##_0100(void){F(0u,1u,0u,0u,RK_B3);} NOINLINE void N##_0101(void){F(0u,1u,0u,1u,RK_B3);} \
NOINLINE void N##_0110(void){F(0u,1u,1u,0u,RK_B3);} NOINLINE void N##_0111(void){F(0u,1u,1u,1u,RK_B3);} \
NOINLINE void N##_1000(void){F(1u,0u,0u,0u,RK_B3);} NOINLINE void N##_1001(void){F(1u,0u,0u,1u,RK_B3);} \
NOINLINE void N##_1010(void){F(1u,0u,1u,0u,RK_B3);} NOINLINE void N##_1011(void){F(1u,0u,1u,1u,RK_B3);} \
NOINLINE void N##_1100(void){F(1u,1u,0u,0u,RK_B3);} NOINLINE void N##_1101(void){F(1u,1u,0u,1u,RK_B3);} \
NOINLINE void N##_1110(void){F(1u,1u,1u,0u,RK_B3);} NOINLINE void N##_1111(void){F(1u,1u,1u,1u,RK_B3);}
EV_D4R(ev8_p1,ev8_p1_b)EV_D4R(ev6_p1u,ev6_p1u_b)
#undef EV_D4R
EV_D2(ev6_p1t,ev6_p1t_b)EV_D3(ev8_p2a,ev8_p2a_b) EV_D3(ev6_p2a,ev6_p2a_b)EV_D2(ev8_p2b,ev8_p2b_b) EV_D2(ev6_p2b,ev6_p2b_b)EV_D3(ev8_p3a,ev_p3a_b) EV_D3(ev6_p3a,ev_p3a_b)EV_D2(ev8_p3b,ev8_p3b_b) EV_D2(ev6_p3b,ev6_p3b_b)EV_D2(ev8_p4a,ev_p4a_b) EV_D2(ev6_p4a,ev_p4a_b)EV_D1(ev8_p4b,ev_p4b_b) EV_D1(ev6_p4b,ev_p4b_b)
#undef EV_D4
#undef EV_D3
#undef EV_D2
#undef EV_D1
NOINLINE int s2_eval_f0_rA0_8f_v3(u1 do_ab1, u32 dv, u32 dv1, u16 chip, u32 k0A) {I_INC(s2_ev8f);const u1 B3 = RK_B3;u1 r11_b=RK_R11,b1=RK_B1,b12=RK_B12,rb21_v=RK_RB21;u8 mb4_orig=RK_MB4,mmd45=RK_MD45,mmd56=RK_MD56,mmd67=RK_MD67;u8 md78=RK_MD78,md89=RK_MD89,md910=RK_MD910;u1 p_u18 = cf_x1(S2_U03_3,S2_Z03_0);u1 p_u19 = S2_Z03_1,p_u20 = S2_Z03_2,p_u21 = S2_Z03_3,p_z14 = S2_U03_0;u1 fc0 = cf_x1(S2_SM11,S2_RB0);u1 fr11=S2_AB1_FR11,fb1=S2_AB1_FB1,fb2=S2_AB1_FB2;u1 z14_p = cf_x1(RK_RB14,p_z14);u1 b_t15 = not1(cf_x1(RK_B4,p_z14));EV_CALL4(ev8_p1,p_u18,p_u19,p_u20,p_u21);u8 pc18_eff = EP_PC18E;u8 c18m = s2_vx(pc18_eff,mmd67);EV_CALL3(ev8_p2a,EP_BW18,EP_BW19,EP_BW20);u8 W_P18_L = EP_WP18,W_P19_L = EP_WP19,W_P20_L = EP_WP20;u8 t19 = s2_vx(s2_va(W_P18_L,pc18_eff),md78);u8 u15_0p = s2_vx(P_U8_PU15,t19);u8 u15_1p = s2_vx(u15_0p,W_P18_L);u8 t20 = s2_vx(s2_va(W_P19_L,t19),md89);u8 P20 = s2_va(W_P18_L,W_P19_L);u8 u16_0p = s2_vx(P_U8_PU16,t20);u8 u16_1p = s2_vx(u16_0p,P20);EP_U150P = u15_0p;EP_U151P = u15_1p;EP_U160P = u16_0p;EP_U161P = u16_1p;EV_CALL2(ev8_p2b,EP_B4,EP_B5);u8 u15m0 = EP_U15M0,u15m1 = EP_U15M1,u16m_0 = EP_U16M0,u16m_1 = EP_U16M1;
u8 pd0_a0_0 = EP_PD00,pd0_a0_1 = EP_PD01,pd1_u = EP_PD1U,pd2_a0_0 = EP_PD20,pd2_a0_1 = EP_PD21;u8 pb24_u = P_U8_PB24_U;u8 t20P=s2_vx(t20,P20);u8 dt_z9=s2_vx(t20,Z8_Z90),dt_z9P=s2_vx(t20P,Z8_Z90);u8 du_z9=s2_vx(dt_z9,U8_U90),du_z9P=s2_vx(dt_z9P,U8_U90);u8 t21 = s2_vx(s2_va(W_P20_L,t20),md910),P21 = s2_va(P20,W_P20_L);u8 P21_x20 = s2_vx(P21,P20);u8 P21_x20_t20 = s2_vx(P21_x20,s2_vn(t20));u8 u21_b0 = EP_U21B0,u21_b1 = s2_vx(u21_b0,U8_U90);u8 u17_0p = s2_vx(P_U8_PU17_X,t21),u17_1p = s2_vx(u17_0p,P21);u8 z14_0p = s2_vx(P_U8_PU17E0,t21),z14_1p = s2_vx(z14_0p,P21);EP_T21 = t21;EP_PDT21 = pd_vx(P_U8_PD3_X,t21);EP_U170P = u17_0p;EP_U171P = u17_1p;EV_CALL3(ev8_p3a,rb21_v,EP_BPD3Z,EP_B6);EV_CALL2(ev8_p3b,EP_BPU12,EP_BPU13);u8 pu12_mb1 = EP_PU12M,pu13_mb2 = EP_PU13M,c21_00 = EP_C2100,pd3z_raw = EP_PD3ZR;u8 u17m_0 = EP_U17M0,u17m_1 = EP_U17M1;u8 z14_0p_1 = s2_vx(s2_vn(z14_0p),dt_z9),z14_1p_1 = s2_vx(s2_vn(z14_1p),dt_z9P);u8 t16s,u15_sh,u15_sp,u15m_sp,u16_sh,u16m_sh,u16_sp,u16m_sp;u8 du_sh,du_sp,dt_sp,c21_sh0,c21_sh1,c21_sp0,c21_sp1;u8 u17_sh,u17m_shA0,u17_sp,u17m_spA0,z14_sp,c18m_sh,c18m_sp;u8 z14_a0,z14_b0,z14_a1,z14_b1;CFG_2G(1);if (!B3) {EP_U11X = s2_vx(Z8_Z4,u15m0);
EV_W10_SH0 = P_U8_U10Z7;EV_W10_SH1 = P_U8_U10Z7_1;t16s=s2_vx(s2_va(u15m0,mb4_orig),mmd45);u15_sh=u15_0p;u15_sp=u15_1p;u15m_sp=u15m1;u16_sh=u16_0p;u16m_sh=u16m_0;u16_sp=u16_1p;u16m_sp=u16m_1;du_sh=du_z9;du_sp=du_z9P;dt_sp=dt_z9P;c21_sh0=c21_00;c21_sh1=s2_vx(c21_00,t20);c21_sp0=s2_vx(c21_00,P21);c21_sp1=s2_vx(c21_sh1,P21_x20);u17_sh=u17_0p;u17m_shA0=u17m_0;u17_sp=u17_1p;u17m_spA0=u17m_1;z14_sp=z14_1p;c18m_sh=c18m;c18m_sp=s2_vn(c18m);z14_a0=z14_0p;z14_b0=s2_vn(z14_1p);z14_a1=z14_0p_1;z14_b1=s2_vn(z14_1p_1);} else {EP_U11X = s2_vx(Z8_Z4,s2_vn(u15m1));EV_W10_SH0 = s2_vn(P_U8_U10Z7);EV_W10_SH1 = s2_vn(P_U8_U10Z7_1);t16s=s2_vx(s2_va(u15m1,s2_vn(mb4_orig)),mmd45);u15_sh=u15_1p;u15_sp=u15_0p;u15m_sp=u15m0;u16_sh=u16_1p;u16m_sh=u16m_1;u16_sp=u16_0p;u16m_sp=u16m_0;du_sh=du_z9P;du_sp=du_z9;dt_sp=dt_z9;c21_sh0=s2_vx(c21_00,P21);c21_sp0=c21_00;c21_sp1=s2_vx(c21_00,t20);c21_sh1=s2_vx(c21_sp1,P21_x20);u17_sh=u17_1p;u17m_shA0=u17m_1;u17_sp=u17_0p;u17m_spA0=u17m_0;z14_sp=z14_0p;c18m_sh=s2_vn(c18m);c18m_sp=c18m;z14_a0=s2_vn(z14_1p);z14_b0=z14_0p;z14_a1=s2_vn(z14_1p_1);z14_b1=z14_0p_1;}EP_Z14SP = z14_sp;EV_CALL2(ev8_p4a,EP_PU11,b_t15);u8 u11_sh = EP_U11S,t15_a = EP_T15A;
u8 z16_sh=s2_vx(u16_sh,t16s),t17_sh=s2_vx(s2_va(u16m_sh,t16s),mmd56);u8 r12_sh=s2_vx(pu12_mb1,z16_sh);u8 t17_diff=s2_va(u16m_sp,u15m_sp);u8 t16_dn=s2_va(u15m_sp,s2_vn(dt_sp));u8 t17_dn=s2_va(u16m_sp,t16_dn);u8 dt_t17n=s2_vx(du_sp,t17_dn);u8 wb22_sh = pd_vx(u11_sh,P_U8_T74);u8 wb23_sh_raw = pd_vx(r12_sh,P_U8_T85);u8 pd3z_sh_raw = pd_vx(pd3z_raw,u11_sh);u8 pd3z_sh0,pd3z_sh1,pd3z_sp0,pd3z_sp1;if (!B3) {pd3z_sh0=pd3z_sh_raw;pd3z_sh1=s2_vx(pd3z_sh_raw,s2_vn(t20));pd3z_sp0=s2_vn(s2_vx(pd3z_raw,P21));pd3z_sp1=s2_vn(s2_vx(pd3z_raw,P21_x20_t20));} else {pd3z_sh0=s2_vn(s2_vx(pd3z_sh_raw,P21));pd3z_sh1=s2_vn(s2_vx(pd3z_sh_raw,P21_x20_t20));pd3z_sp0=pd3z_raw;pd3z_sp1=s2_vx(pd3z_raw,s2_vn(t20));}u8 r13_shA0 = s2_vx(s2_vx(pu13_mb2,u17_sh),t17_sh);u8 bd18_shA0 = s2_vx(s2_va(u17m_shA0,t17_sh),c18m_sh);u8 z15_ap = s2_vx(u15_sp,t15_a);EP_U11SX = s2_vx(Z8_Z4,z15_ap);EV_CALL1(ev8_p4b,EP_U11SP);u8 u11_sp_a0 = EP_U11SA;u8 t16_a = s2_vx(s2_va(u15m_sp,t15_a),mmd45),z16_a = s2_vx(u16_sp,t16_a);u8 t17_a0 = s2_vx(s2_va(u16m_sp,t16_a),mmd56),t17_b0 = s2_vx(t17_a0,t17_diff);u8 bd18_spA_a0 = s2_vx(s2_va(u17m_spA0,t17_a0),c18m_sp);u8 bd18_spA_b0 = s2_vx(s2_va(u17m_spA0,t17_b0),c18m_sp);
u8 r12_sp_a0 = s2_vx(pu12_mb1,z16_a),r12_sp_b0 = s2_vx(r12_sp_a0,u15m_sp);u8 r13_spA_a0 = s2_vx(s2_vx(pu13_mb2,u17_sp),t17_a0),r13_spA_b0 = s2_vx(r13_spA_a0,t17_diff);u8 u17m_shA1 = s2_vx(s2_vn(u17m_shA0),du_sh),u17m_spA1 = s2_vx(s2_vn(u17m_spA0),du_sp);u8 r13_shA1 = s2_vx(s2_vn(r13_shA0),du_sh);u8 bd18_shA1 = s2_vx(s2_va(u17m_shA1,t17_sh),c18m_sh);u8 t17_a1 = s2_vx(t17_a0,t17_dn),t17_b1 = s2_vx(t17_b0,t17_dn);u8 bd18_spA_a1 = s2_vx(s2_va(u17m_spA1,t17_a1),c18m_sp);u8 bd18_spA_b1 = s2_vx(s2_va(u17m_spA1,t17_b1),c18m_sp);u8 u11_sp_a1 = s2_vx(s2_vn(u11_sp_a0),dt_sp);u8 r12_sp_a1 = s2_vx(r12_sp_a0,t16_dn),r12_sp_b1 = s2_vx(r12_sp_b0,t16_dn);u8 r13_spA_a1 = s2_vx(s2_vn(r13_spA_a0),dt_t17n),r13_spA_b1 = s2_vx(s2_vn(r13_spA_b0),dt_t17n);WI_Z8=Z8_Z8;WI_T74L=P_U8_T74;WI_T74P=P_U8_T74;WI_T85P=P_U8_T85;u8 wb22_sp_a0 = s2_vx(u11_sp_a0,P_U8_T74);u8 wb22_sp_a1 = s2_vx(s2_vn(wb22_sp_a0),dt_sp);pd3z_sp0 = s2_vx(pd3z_sp0,u11_sp_a0);pd3z_sp1 = s2_vx(pd3z_sp1,u11_sp_a1);EV_WB22_SP0 = wb22_sp_a0;EV_WB22_SP1 = wb22_sp_a1;WI_WP18=W_P18_L;WI_WP19=W_P19_L;WI_WP20=W_P20_L;WI_UB4=U8_U4;WI_UB5=U8_U5;WI_UB6=U8_U6;WI_UB7=U8_U7;WI_UB8=U8_U8;
WI_PU15=EP_U15;WI_PU16=EP_U16;WI_PU17=EP_U17;WI_RB21=rb21_v;WI_K22=k0A;WI_WB22=wb22_sh;EV_WB22_SH=wb22_sh;WI_WB23=wb23_sh_raw;EV_U11_SH=u11_sh;EV_PD0_0=pd0_a0_0;EV_PD0_1=pd0_a0_1;EV_PD1_U=pd1_u;EV_PD2_0=pd2_a0_0;EV_PD2_1=pd2_a0_1;EV_PB24_U=pb24_u;EV_C21_SH0=c21_sh0;EV_C21_SH1=c21_sh1;EV_C21_SP0=c21_sp0;EV_C21_SP1=c21_sp1;EV_PD3Z_SH0=pd3z_sh0;EV_PD3Z_SH1=pd3z_sh1;EV_PD3Z_SP0=pd3z_sp0;EV_PD3Z_SP1=pd3z_sp1;EV_U21_0=u21_b0;EV_U21_1=u21_b1;EV_U15_SH=u15_sh;EV_U15_SP=u15_sp;EV_U16_SH=u16_sh;EV_U16_SP=u16_sp;EV_U17_SH=u17_sh;EV_U17_SP=u17_sp;EV_DU_SH=du_sh;EV_DU_SP=du_sp;EV_Z14P=z14_p;EV_U14_SH=B3;EV_U14_SP=not1(B3);EV_PU15=EP_U15;EV_D6_SH0 = cf_x1(S2_U03_3,cf_x1(B3,RK_RB20));EV_R12_SH = r12_sh;EV_R13_SH0 = r13_shA0;EV_R13_SH1 = r13_shA1;EV_BD18_SH0 = bd18_shA0;EV_BD18_SH1 = bd18_shA1;EV_BD18_SP0_0 = bd18_spA_a0;EV_BD18_SP1_0 = bd18_spA_b0;EV_BD18_SP0_1 = bd18_spA_a1;EV_BD18_SP1_1 = bd18_spA_b1;EV_U11_SP0_0 = u11_sp_a0;EV_U11_SP1_0 = s2_vn(u11_sp_a0);EV_U11_SP0_1 = u11_sp_a1;EV_U11_SP1_1 = s2_vn(u11_sp_a1);EV_R12_SP0_0 = r12_sp_a0;EV_R12_SP1_0 = r12_sp_b0;EV_R12_SP0_1 = r12_sp_a1;EV_R12_SP1_1 = r12_sp_b1;EV_R13_SP0_0 = r13_spA_a0;EV_R13_SP1_0 = r13_spA_b0;
EV_R13_SP0_1 = r13_spA_a1;EV_R13_SP1_1 = r13_spA_b1;EV_Z14_A0 = z14_a0;EV_Z14_B0 = z14_b0;EV_Z14_A1 = z14_a1;EV_Z14_B1 = z14_b1;u1 cb0_s = 0u,cb1_s = 0u,cb2_s = 0u,_b13_0 = cf_x1(b1,b12);{u1 cb0=(u1)(chip&1u),cb1=(u1)((chip>>1)&1u),cb2=(u1)((chip>>2)&1u),cb3=(u1)((chip>>3)&1u);u1 cb4=(u1)((chip>>4)&1u),cb5=(u1)((chip>>5)&1u),cb6=(u1)((chip>>6)&1u),cb7=(u1)((chip>>7)&1u),cb8=(u1)((chip>>8)&1u);u8 c3 = (u8)((u8)cb0|(u8)((u8)cb1<<1u)|(u8)((u8)cb2<<2u));u1 brv0_c = (u1)((c3 == 0u) || (c3 == 1u) || (c3 == 2u));WI_AB=0u;WI_DV=dv;WI_CN2_CUR=WI_CN2_0;WI_CN2K_CUR=WI_CN2K_0;WI_CB0=cb0;WI_CB1=cb1;WI_CB2=cb2;WI_CB3=cb3;WI_CB4=cb4;WI_CB5=cb5;WI_CB6=cb6;WI_CB7=cb7;WI_CB8=cb8;wi_precompute_s46_ab0(cb3,cb4,cb5,cb6,brv0_c);cb0_s = cb0;cb1_s = cb1;cb2_s = cb2;u1 _fc0r = cf_x1(fc0, r11_b); int _erc = dispatch_ev8f_a0(r11_b, b1, b12, _fc0r, z14_p); CFG_1G(1); if (_erc != 0) return _erc;set_wi_r_8f(0u,0u,_b13_0,_fc0r,r12_sh,r12_sp_a0,r12_sp_b0,r12_sp_a1,r12_sp_b1,r13_shA0,r13_shA1,r13_spA_a0,r13_spA_b0,r13_spA_a1,r13_spA_b1);EV_WB_U11_SP0_0=u11_sp_a0;EV_WB_U11_SP1_0=s2_vn(u11_sp_a0);EV_WB_U11_SP0_1=u11_sp_a1;EV_WB_U11_SP1_1=s2_vn(u11_sp_a1);
EV_WB_WB22_SP0=wb22_sp_a0;EV_WB_WB22_SP1=wb22_sp_a1;EV_WB_PD3Z_SP0=pd3z_sp0;EV_WB_PD3Z_SP1=pd3z_sp1;EV_WB_Z10_0=Z8_Z10E0;EV_WB_Z10_1=Z8_Z10E1;EV_WB_U17_SH=u17_sh;EV_WB_U17_SP=u17_sp;WBP_T85P_SAV = WI_T85P;WBP_T85PB0 = s2_vx(WI_T85P,EV_PB24_U);wi_batch_8f_prep(r11_b,b1,0u,0u);CFG_2G(5);int _rc = dispatch_wb8_pair(rb21_v,cb0_s,cb1_s,cb2_s,WI_CB3);CFG_1G(1); if (_rc != 0 || HTC_DONE) return _rc;}CFG_1G(1);if (do_ab1) {u1 fc1 = cf_x1(S2_SM11P1,S2_RB1);u8 bd18_shB0 = s2_vx(bd18_shA0,t17_sh);u8 bd18_shB1 = s2_vx(bd18_shA1,t17_sh);u8 bd18_spB_a0 = s2_vx(bd18_spA_a0,t17_a0),bd18_spB_b0 = s2_vx(bd18_spA_b0,t17_b0);u8 bd18_spB_a1 = s2_vx(bd18_spA_a1,t17_a1),bd18_spB_b1 = s2_vx(bd18_spA_b1,t17_b1);u8 ch1_hi = s2_add4_1((u8)(chip>>5u));WI_AB=1u;WI_DV=dv1;WI_CN2_CUR=WI_CN2_1;WI_CN2K_CUR=WI_CN2K_1;WI_CB5=(u1)(ch1_hi&1u);WI_CB6=(u1)((ch1_hi>>1)&1u);WI_CB7=(u1)((ch1_hi>>2)&1u);WI_CB8=(u1)((ch1_hi>>3)&1u);wi_precompute_s46_ab1(WI_CB5,WI_CB6);EV_BD18_B_SH0 = bd18_shB0;EV_BD18_B_SH1 = bd18_shB1;EV_BD18_B_SP0_0 = bd18_spB_a0;EV_BD18_B_SP1_0 = bd18_spB_b0;EV_BD18_B_SP0_1 = bd18_spB_a1;EV_BD18_B_SP1_1 = bd18_spB_b1;u1 r11_c = cf_x1(r11_b,fr11);u1 fc_c = cf_x1(cf_x1(fc1,r11_b),fr11);
u1 _b1_wb = b1;u8 _fbm = 1u;u1 _b13_wb = _b13_0;CFG_2G(1);int _erc = 0;if (!fb1) {_erc = dispatch_ev8f_a10(r11_c,b1,b12,fc_c,z14_p);} else {if (CAP_INC_(W_S2_FB1, &CNT_S2_FB1)) return CAP_ABORT;_b1_wb = not1(b1);CFG_2G(1);if (!fb2) { _fbm = 2u; _erc = dispatch_ev8f_a110(r11_c, _b1_wb, not1(b12), fc_c); }
else { _fbm = 3u; _b13_wb = not1(_b13_wb); _erc = dispatch_ev8f_a111(r11_c, _b1_wb, b12, fc_c); }}CFG_1G(1); if (_erc != 0) return _erc;set_wi_r_8f(1u,_fbm,_b13_wb,fc_c,r12_sh,r12_sp_a0,r12_sp_b0,r12_sp_a1,r12_sp_b1,r13_shA0,r13_shA1,r13_spA_a0,r13_spA_b0,r13_spA_a1,r13_spA_b1);EV_WB_U11_SP0_0=s2_vn(u11_sp_a0);EV_WB_U11_SP1_0=u11_sp_a0;EV_WB_U11_SP0_1=s2_vn(u11_sp_a1);EV_WB_U11_SP1_1=u11_sp_a1;EV_WB_WB22_SP0=s2_vn(wb22_sp_a0);EV_WB_WB22_SP1=s2_vn(wb22_sp_a1);EV_WB_PD3Z_SP0=s2_vn(pd3z_sp0);EV_WB_PD3Z_SP1=s2_vn(pd3z_sp1);EV_WB_Z10_0=s2_vn(Z8_Z10E0);EV_WB_Z10_1=s2_vn(Z8_Z10E1);EV_WB_U17_SH=s2_vn(u17_sh);EV_WB_U17_SP=s2_vn(u17_sp);wi_batch_8f_prep(r11_c,_b1_wb,1u,fb1);CFG_2G(5);return dispatch_wb8_pair(rb21_v,cb0_s,cb1_s,cb2_s,WI_CB3);}return 0;}NOINLINE int s2_eval_f0_rA0_6f_v3(u1 do_ab1, u32 dv, u32 dv1, u16 chip, u32 k0A) {I_INC(s2_ev6f);const u1 B3 = RK_B3;u1 r11_b=RK_R11,b1=RK_B1,b12=RK_B12,rb21_v=RK_RB21;u8 mb4_orig=RK_MB4,mmd45=RK_MD45,mmd56=RK_MD56,mmd67=RK_MD67;u8 md78=RK_MD78,md89=RK_MD89,md910=RK_MD910;u1 p_u18 = cf_x1(S2_U03_3,S2_Z03_0);u1 p_u19 = cf_x1(S2_U03_4,S2_Z03_1);u1 p_u20 = cf_x1(S2_U03_5,S2_Z03_2);
u1 p_u21 = S2_Z03_3,p_t74 = S2_Z03_4,p_t85 = S2_Z03_5,p_z14 = S2_U03_0;u1 fc0 = cf_x1(S2_SM11,S2_RB0);u1 fr11=S2_AB1_FR11,fb1=S2_AB1_FB1,fb2=S2_AB1_FB2;u1 z14_p = cf_x1(RK_RB14,p_z14);u1 b_t15 = not1(cf_x1(RK_B4,p_z14));EV_CALL4(ev6_p1u,p_u18,p_u19,p_u20,p_u21);EV_CALL2(ev6_p1t,p_t74,p_t85);u8 T74_P = EP_T74P,T85_P = EP_T85P;u8 pc18_eff = EP_PC18E;u8 c18m = s2_vx(pc18_eff,mmd67);EV_CALL3(ev6_p2a,EP_BW18,EP_BW19,EP_BW20);u8 W_P18_L = EP_WP18,W_P19_L = EP_WP19,W_P20_L = EP_WP20;u8 t19 = s2_vx(s2_va(W_P18_L,pc18_eff),md78);u8 u15_0p = s2_vx(P_U6_PU15,t19);u8 u15_1p = s2_vx(u15_0p,W_P18_L);u8 t20 = s2_vx(s2_va(W_P19_L,t19),md89);u8 P20 = s2_va(W_P18_L,W_P19_L);u8 u16_0p = s2_vx(P_U6_PU16,t20);u8 u16_1p = s2_vx(u16_0p,P20);EP_U150P = u15_0p;EP_U151P = u15_1p;EP_U160P = u16_0p;EP_U161P = u16_1p;EV_CALL2(ev6_p2b,EP_B4,EP_B5);u8 u15m0 = EP_U15M0,u15m1 = EP_U15M1,u16m_0 = EP_U16M0,u16m_1 = EP_U16M1;u8 pd0_u = EP_PD00,pd1_u = EP_PD1U,pd2_u = EP_PD20,pb24_u = P_U6_PB24_U;u8 t21=s2_vx(s2_va(W_P20_L,t20),md910),P21=s2_va(P20,W_P20_L);u8 u21_b0 = EP_U21B0;u8 u17_0p=s2_vx(P_U6_PU17_X,t21),u17_1p=s2_vx(u17_0p,P21);u8 z14_0p=s2_vx(P_U6_PU17E0,t21),z14_1p=s2_vx(z14_0p,P21);
EP_T21 = t21;EP_PDT21 = pd_vx(P_U6_PD3_X,t21);EP_U170P = u17_0p;EP_U171P = u17_1p;EV_CALL3(ev6_p3a,rb21_v,EP_BPD3Z,EP_B6);u8 c21_00 = EP_C2100,pd3z_raw = EP_PD3ZR,u17m_0 = EP_U17M0,u17m_1 = EP_U17M1;u8 t16s,u15_sh,u15_sp,u15m_sp,u16_sh,u16m_sh,u16_sp,u16m_sp;u8 c21_sh0,c21_sp0,pd3z_sh0,pd3z_sp0,u17_shA,u17m_shA,u17_spA,u17m_spA,z14_sp;u8 c18m_sh,c18m_sp,z14_a0,z14_b0;CFG_2G(1);if (!B3) {EP_U11X = u15m0;EV_W10_SH0 = P_U6_U10Z7;t16s=s2_vx(s2_va(u15m0,mb4_orig),mmd45);u15_sh=u15_0p;u15_sp=u15_1p;u15m_sp=u15m1;u16_sh=u16_0p;u16m_sh=u16m_0;u16_sp=u16_1p;u16m_sp=u16m_1;c21_sh0=c21_00;c21_sp0=s2_vx(c21_00,P21);pd3z_sh0=pd3z_raw;pd3z_sp0=s2_vn(s2_vx(pd3z_raw,P21));u17_shA=u17_0p;u17m_shA=u17m_0;u17_spA=u17_1p;u17m_spA=u17m_1;z14_sp=z14_1p;c18m_sh=c18m;c18m_sp=s2_vn(c18m);z14_a0=z14_0p;z14_b0=s2_vn(z14_1p);} else {EP_U11X = s2_vn(u15m1);EV_W10_SH0 = s2_vn(P_U6_U10Z7);t16s=s2_vx(s2_va(u15m1,s2_vn(mb4_orig)),mmd45);u15_sh=u15_1p;u15_sp=u15_0p;u15m_sp=u15m0;u16_sh=u16_1p;u16m_sh=u16m_1;u16_sp=u16_0p;u16m_sp=u16m_0;c21_sh0=s2_vx(c21_00,P21);c21_sp0=c21_00;pd3z_sh0=s2_vn(s2_vx(pd3z_raw,P21));pd3z_sp0=pd3z_raw;u17_shA=u17_1p;u17m_shA=u17m_1;u17_spA=u17_0p;u17m_spA=u17m_0;z14_sp=z14_0p;
c18m_sh=s2_vn(c18m);c18m_sp=c18m;z14_a0=s2_vn(z14_1p);z14_b0=z14_0p;}EP_Z14SP = z14_sp;EV_CALL2(ev6_p4a,EP_PU11,b_t15);u8 u11_sh = EP_U11S,t15_a = EP_T15A;u8 z16_sh=s2_vx(u16_sh,t16s),t17_sh=s2_vx(s2_va(u16m_sh,t16s),mmd56);u8 z15_ap=s2_vx(u15_sp,t15_a);EP_U11SX = z15_ap;EV_CALL1(ev6_p4b,EP_U11SP);u8 u11_sp_a = EP_U11SA;u8 t16_a=s2_vx(s2_va(u15m_sp,t15_a),mmd45),z16_a=s2_vx(u16_sp,t16_a);EP_Z16S = z16_sh;EP_Z16A = z16_a;EV_CALL2(ev6_p3b,EP_BPU12,EP_BPU13);u8 r12_sh = EP_R12S,r12_sp_a = EP_R12A,pu13_mb2 = EP_PU13M;u8 r13_shA=s2_vx(s2_vx(pu13_mb2,u17_shA),t17_sh);u8 bd18_shA = s2_vx(s2_va(u17m_shA,t17_sh),c18m_sh);u8 t17_diff=s2_va(u16m_sp,u15m_sp);u8 t17_a=s2_vx(s2_va(u16m_sp,t16_a),mmd56),t17_b=s2_vx(t17_a,t17_diff);u8 bd18_spA_a = s2_vx(s2_va(u17m_spA,t17_a),c18m_sp);u8 bd18_spA_b = s2_vx(s2_va(u17m_spA,t17_b),c18m_sp);u8 r12_sp_b=s2_vx(r12_sp_a,u15m_sp);u8 r13_spA_a=s2_vx(s2_vx(pu13_mb2,u17_spA),t17_a),r13_spA_b=s2_vx(r13_spA_a,t17_diff);WI_Z8=Z6_Z8;WI_T74L=U6_U7;WI_T74P=T74_P;WI_T85P=T85_P;WI_WP18=W_P18_L;WI_WP19=W_P19_L;WI_WP20=W_P20_L;WI_UB4=0u;WI_UB5=0u;WI_UB6=U6_U6;WI_UB7=U6_U7;WI_UB8=U6_U8;WI_PU15=EP_U15;WI_PU16=EP_U16;WI_PU17=EP_U17;WI_RB21=rb21_v;WI_K22=k0A;
WI_U9=U6_U90;WI_Z9=Z6_Z90;EV_WB22_SH=s2_vx(u11_sh,T74_P);WI_WB22=EV_WB22_SH;WI_WB23=0u;WI_DU=0u;EV_WB22_SP0 = s2_vx(u11_sp_a,T74_P);pd3z_sh0 = s2_vx(pd3z_sh0,u11_sh);pd3z_sp0 = s2_vx(pd3z_sp0,u11_sp_a);EV_U11_SH=u11_sh;EV_PD0_0=pd0_u;EV_PD1_U=pd1_u;EV_PD2_0=pd2_u;EV_PB24_U=pb24_u;EV_C21_SH0=c21_sh0;EV_C21_SP0=c21_sp0;EV_PD3Z_SH0=pd3z_sh0;EV_PD3Z_SP0=pd3z_sp0;EV_U21_0=u21_b0;EV_U15_SH=u15_sh;EV_U15_SP=u15_sp;EV_U16_SH=u16_sh;EV_U16_SP=u16_sp;EV_U17_SH=u17_shA;EV_U17_SP=u17_spA;EV_Z14P=z14_p;EV_U14_SH=B3;EV_U14_SP=not1(B3);EV_PU15=EP_U15;EV_D6_SH0 = cf_x1(S2_U03_3,cf_x1(B3,RK_RB20));EV_R12_SH = r12_sh;EV_R13_SH0 = r13_shA;EV_BD18_SH0 = bd18_shA;EV_BD18_SP0_0 = bd18_spA_a;EV_BD18_SP1_0 = bd18_spA_b;EV_U11_SP0_0 = u11_sp_a;EV_U11_SP1_0 = s2_vn(u11_sp_a);EV_R12_SP0_0 = r12_sp_a;EV_R12_SP1_0 = r12_sp_b;EV_R13_SP0_0 = r13_spA_a;EV_R13_SP1_0 = r13_spA_b;EV_Z14_A0 = z14_a0;EV_Z14_B0 = z14_b0;u1 cb0_s = 0u,cb1_s = 0u,cb2_s = 0u,_b13_0 = cf_x1(b1,b12);{u1 cb0=(u1)(chip&1u),cb1=(u1)((chip>>1)&1u),cb2=(u1)((chip>>2)&1u),cb3=(u1)((chip>>3)&1u);u1 cb4=(u1)((chip>>4)&1u),cb5=(u1)((chip>>5)&1u),cb6=(u1)((chip>>6)&1u),cb7=(u1)((chip>>7)&1u),cb8=(u1)((chip>>8)&1u);
u8 c3 = (u8)((u8)cb0|(u8)((u8)cb1<<1u)|(u8)((u8)cb2<<2u));u1 brv0_c = (u1)((c3 == 0u) || (c3 == 1u) || (c3 == 2u));WI_AB=0u;WI_DV=dv;WI_CN2_CUR=WI_CN2_0;WI_CN2K_CUR=WI_CN2K_0;WI_CB0=cb0;WI_CB1=cb1;WI_CB2=cb2;WI_CB3=cb3;WI_CB4=cb4;WI_CB5=cb5;WI_CB6=cb6;WI_CB7=cb7;WI_CB8=cb8;wi_precompute_s46_ab0(cb3,cb4,cb5,cb6,brv0_c);cb0_s = cb0;cb1_s = cb1;cb2_s = cb2;u1 _fc0r = cf_x1(fc0, r11_b); int _erc = dispatch_ev6f_a0(r11_b, b1, b12, _fc0r, z14_p); CFG_1G(1); if (_erc != 0) return _erc;set_wi_r_6f(0u,0u,_b13_0,_fc0r,r12_sh,r12_sp_a,r12_sp_b,r13_shA,r13_spA_a,r13_spA_b);EV_WB_U11_SP0_0=u11_sp_a;EV_WB_U11_SP1_0=s2_vn(u11_sp_a);EV_WB_WB22_SP0=EV_WB22_SP0;EV_WB_PD3Z_SP0=pd3z_sp0;EV_WB_Z10_0=Z6_Z10E0;EV_WB_U17_SH=u17_shA;EV_WB_U17_SP=u17_spA;WBP_T85P_SAV = WI_T85P;WBP_T85PB0 = s2_vx(WI_T85P,EV_PB24_U);wi_batch_6f_prep(r11_b,b1);CFG_2G(5);int _rc = dispatch_wb6_m1(rb21_v,cb0_s,cb1_s,cb2_s,WI_CB3);CFG_1G(1); if (_rc != 0 || HTC_DONE) return _rc;}CFG_1G(1);if (do_ab1) {u1 fc1 = cf_x1(S2_SM11P1,S2_RB1);u8 bd18_shB = s2_vx(bd18_shA,t17_sh);u8 bd18_spB_a = s2_vx(bd18_spA_a,t17_a),bd18_spB_b = s2_vx(bd18_spA_b,t17_b);u8 ch1_hi = s2_add4_1((u8)(chip>>5u));
WI_AB=1u;WI_DV=dv1;WI_CN2_CUR=WI_CN2_1;WI_CN2K_CUR=WI_CN2K_1;WI_CB5=(u1)(ch1_hi&1u);WI_CB6=(u1)((ch1_hi>>1)&1u);WI_CB7=(u1)((ch1_hi>>2)&1u);WI_CB8=(u1)((ch1_hi>>3)&1u);wi_precompute_s46_ab1(WI_CB5,WI_CB6);EV_BD18_B_SH0 = bd18_shB;EV_BD18_B_SP0_0 = bd18_spB_a;EV_BD18_B_SP1_0 = bd18_spB_b;u1 r11_c = cf_x1(r11_b,fr11);u1 fc_c = cf_x1(cf_x1(fc1,r11_b),fr11);u1 _b1_wb = b1;u8 _fbm = 1u;u1 _b13_wb = _b13_0;CFG_2G(1);int _erc = 0;if (!fb1) {_erc = dispatch_ev6f_a10(r11_c,b1,b12,fc_c,z14_p);} else {if (CAP_INC_(W_S2_FB1, &CNT_S2_FB1)) return CAP_ABORT;_b1_wb = not1(b1);CFG_2G(1);if (!fb2) { _fbm = 2u; _erc = dispatch_ev6f_a110(r11_c, _b1_wb, not1(b12), fc_c); }
else { _fbm = 3u; _b13_wb = not1(_b13_wb); _erc = dispatch_ev6f_a111(r11_c, _b1_wb, b12, fc_c); }}CFG_1G(1); if (_erc != 0) return _erc;set_wi_r_6f(1u,_fbm,_b13_wb,fc_c,r12_sh,r12_sp_a,r12_sp_b,r13_shA,r13_spA_a,r13_spA_b);EV_WB_U11_SP0_0=s2_vn(u11_sp_a);EV_WB_U11_SP1_0=u11_sp_a;EV_WB_WB22_SP0=s2_vn(EV_WB22_SP0);EV_WB_PD3Z_SP0=s2_vn(pd3z_sp0);EV_WB_Z10_0=s2_vn(Z6_Z10E0);EV_WB_U17_SH=s2_vn(u17_shA);EV_WB_U17_SP=s2_vn(u17_spA);wi_batch_6f_prep(r11_c,_b1_wb);CFG_2G(5);return dispatch_wb6_m1(rb21_v,cb0_s,cb1_s,cb2_s,WI_CB3);}return 0;}NOINLINE int s2_run_8f_nc(u32 dv, u32 dv1, u32 k0A,u16 r0_hi,u16 ch0,u1 rb0,u1 rb1,u1 k10,u8 d_bit,u8 rk_set_m,u8 *rk_mask,u1 *z8_hit,u8 c_in,u1 a0,u1 a1b,u1 a2p,u1 a3p,u1 d0,u1 d1,u1 d2,u1 d3) {int rc;u1 tzb_d = 0u;S2_IS6F = 0u;I_INC(s2_sh_tot);u1 sc = s2_lo_u03_8f(a0,a1b,a2p,a3p);u8 sc_hi4 = SC_CUR_HI4;u16 zkey = (u16)(((u16)sc_hi4<<2u)|c_in);u16 zlkey = (u16)(((u16)(sc_hi4&0xfu)<<2u)|c_in);u16 key = (u16)(((u16)sc<<9u)|zkey);CFG_1G(1);if (!U8_VALID || U8_CUR_HI != sc) { s2_build_u8_pure(sc); *z8_hit = 0u; }s2_lo_z03_8f(d0,d1,d2,d3,&tzb_d);CFG_1G(1);if (!*z8_hit) { if (CAP_INC_(W_S2_Z8, &CNT_S2_Z8)) return CAP_ABORT;
s2_build_z8_pure(c_in, zlkey, zkey); *z8_hit = 1u; }
else { S2_SM11 = SC_B11; S2_SM11P1 = SC_B11P1; if (Z8_SC10_FLIPPED) { s2_flip_z8_sc10(); } }CFG_1G(1);if (!UZ8_VALID) { s2_build_uz8_pure(key); } else if (UZ8_SC10_FLIPPED != Z8_SC10_FLIPPED) { s2_flip_uz8_sc10(); }CFG_1G(1);if ((*rk_mask&d_bit) == 0u) {if (CAP_INC_(W_S2_RK0, &CNT_S2_RK0)) return CAP_ABORT;s2_build_rk0_v3((u32)r0_hi<<11u); RK_CUR_R0_HI = r0_hi; RK_VALID = 1u; *rk_mask = rk_set_m;}S2_RB0 = rb0;S2_RB1 = rb1;u1 fr11 = k10;u1 fb1 = b_a1_bill(fr11,(u1)(r0_hi&1u));u1 fb2 = b_a1_bill(fb1,(u1)((r0_hi>>1u)&1u));u1 pok = not1(b_a1_bill(fb2,(u1)((r0_hi>>2u)&1u)));S2_AB1_FR11 = fr11;S2_AB1_FB1 = fb1;S2_AB1_FB2 = fb2;u8 p_i = 0u;do {u1 do_ab1 = 0u;u32 dv_run = dv;u16 ch_run = ch0;if (p_i == 0u) {do_ab1 = pok;WI_CN2_0 = HTC_CUR_C0;WI_CN2_1 = HTC_CUR_C1;WI_CN2K_0 = HTC_CUR_K0;WI_CN2K_1 = HTC_CUR_K1;} else {I_INC(s2_dr_fb);if (CAP_INC_(W_S2_DR_FB, &CNT_S2_DR_FB)) return CAP_ABORT;u1 c22 = 0u;u16 r1_hi = (u16)((u16)s2_add8_1((u8)(r0_hi>>3u), &c22)<<3u);ch_run = s2_add9_p20_c(ch0, c22);CFG_1G(1);if (!RK_VALID || !s2_eq11_u16(RK_CUR_R0_HI, r1_hi)) {if (CAP_INC_(W_S2_RK0, &CNT_S2_RK0)) return CAP_ABORT;
s2_build_rk0_v3((u32)r1_hi<<11u); RK_CUR_R0_HI = r1_hi; RK_VALID = 1u; *rk_mask = 0u;}S2_RB0 = rb1;s2_flip_z8_sc10();s2_flip_uz8_sc10();S2_SM11 = SC_B11P1;dv_run = dv1;WI_CN2_0 = HTC_CUR_C1;WI_CN2K_0 = HTC_CUR_K1;}I_INC(s2_pair); I_INC(s2_cap_inc); if (CAP_INC_(W_S2_PAIR, &CNT_S2_PAIR)) return CAP_ABORT;rc = s2_eval_f0_rA0_8f_v3(do_ab1, dv_run, dv1, ch_run, k0A);CFG_1G(1);if (rc != 0 || HTC_DONE) return rc;p_i++;CFG_2G(1);} while (!pok && p_i < 2u);return 0;}NOINLINE int s2_run_6f_nc(u32 dv, u32 dv1, u32 k0A,u16 r0_hi,u16 ch0,u1 rb0,u1 rb1,u1 k10,u8 d_bit,u8 rk_set_m,u8 *rk_mask,u1 *z6_hit,u8 c_in,u1 a0,u1 a1b,u1 a2p,u1 a3p,u1 d0,u1 d1,u1 d2,u1 d3,u1 d45) {int rc;u1 tzb_d = 0u;S2_IS6F = 1u;I_INC(s2_sh_tot);u1 sc = s2_lo_u05_6f(a0,a1b,a2p,a3p);u8 sc_hi6 = (u8)((SC_CUR_HI4>>2u)&0x1fu);u16 zkey = (u16)(((u16)sc_hi6<<2u)|c_in);u16 zlkey = (u16)(((u16)(sc_hi6&3u)<<2u)|c_in);u16 key = (u16)(((u16)sc<<7u)|zkey);CFG_1G(1);if (!U6_VALID || U6_CUR_HI != sc) { s2_build_u6_pure(sc); *z6_hit = 0u; }s2_lo_z05_6f(d0,d1,d2,d3,d45,&tzb_d);CFG_1G(1);if (!*z6_hit) { if (CAP_INC_(W_S2_Z6, &CNT_S2_Z6)) return CAP_ABORT;s2_build_z6_pure(c_in, zlkey, zkey); *z6_hit = 1u; }
else { S2_SM11 = SC_B11; S2_SM11P1 = SC_B11P1; if (Z6_SC10_FLIPPED) { s2_flip_z6_sc10(); } }CFG_1G(1);if (!UZ6_VALID) { s2_build_uz6_pure(key); } else if (UZ6_SC10_FLIPPED != Z6_SC10_FLIPPED) { s2_flip_uz6_sc10(); }CFG_1G(1);if ((*rk_mask&d_bit) == 0u) {if (CAP_INC_(W_S2_RK0, &CNT_S2_RK0)) return CAP_ABORT;s2_build_rk0_v3((u32)r0_hi<<11u); RK_CUR_R0_HI = r0_hi; RK_VALID = 1u; *rk_mask = rk_set_m;}S2_RB0 = rb0;S2_RB1 = rb1;u1 fr11 = k10;u1 fb1 = b_a1_bill(fr11,(u1)(r0_hi&1u));u1 fb2 = b_a1_bill(fb1,(u1)((r0_hi>>1u)&1u));u1 pok = not1(b_a1_bill(fb2,(u1)((r0_hi>>2u)&1u)));S2_AB1_FR11 = fr11;S2_AB1_FB1 = fb1;S2_AB1_FB2 = fb2;u8 p_i = 0u;do {u1 do_ab1 = 0u;u32 dv_run = dv;u16 ch_run = ch0;if (p_i == 0u) {do_ab1 = pok;WI_CN2_0 = HTC_CUR_C0;WI_CN2_1 = HTC_CUR_C1;WI_CN2K_0 = HTC_CUR_K0;WI_CN2K_1 = HTC_CUR_K1;} else {I_INC(s2_dr_fb);if (CAP_INC_(W_S2_DR_FB, &CNT_S2_DR_FB)) return CAP_ABORT;u1 c22 = 0u;u16 r1_hi = (u16)((u16)s2_add8_1((u8)(r0_hi>>3u), &c22)<<3u);ch_run = s2_add9_p20_c(ch0, c22);CFG_1G(1);if (!RK_VALID || !s2_eq11_u16(RK_CUR_R0_HI, r1_hi)) {if (CAP_INC_(W_S2_RK0, &CNT_S2_RK0)) return CAP_ABORT;
s2_build_rk0_v3((u32)r1_hi<<11u); RK_CUR_R0_HI = r1_hi; RK_VALID = 1u; *rk_mask = 0u;}S2_RB0 = rb1;s2_flip_z6_sc10();s2_flip_uz6_sc10();S2_SM11 = SC_B11P1;dv_run = dv1;WI_CN2_0 = HTC_CUR_C1;WI_CN2K_0 = HTC_CUR_K1;}I_INC(s2_pair); I_INC(s2_cap_inc); if (CAP_INC_(W_S2_PAIR, &CNT_S2_PAIR)) return CAP_ABORT;rc = s2_eval_f0_rA0_6f_v3(do_ab1, dv_run, dv1, ch_run, k0A);CFG_1G(1);if (rc != 0 || HTC_DONE) return rc;p_i++;CFG_2G(1);} while (!pok && p_i < 2u);return 0;}ALWAYS_INLINE u32 pat_wire_11a(u16 idx) {u32 lane = (u32)(idx&0x7fu),blk = (u32)((idx>>7u)&7u),a31 = (u32)((idx>>10u)&1u);return H7_A0_BASE|(blk<<4u)|((lane&7u)<<7u)|(((lane>>3u)&0xfu)<<14u)|(a31<<31u);}ALWAYS_INLINE u32 htc_add_c80(u32 x) {u32 out = x&0x7fu;u1 a = (u1)((x>>7u)&1u),c = a;out = out|((u32)not1(a)<<7u);
#define HA_(k) a=(u1)((x>>k##u)&1u); out=out|((u32)b_x1_bill(a,c)<<k##u); c=b_a1_bill(a,c);
HA_(8)HA_(9)HA_(10)HA_(11)HA_(12)HA_(13)HA_(14)HA_(15)HA_(16)HA_(17)HA_(18)HA_(19)HA_(20)HA_(21)HA_(22)HA_(23)HA_(24)HA_(25)HA_(26)HA_(27)HA_(28)HA_(29)HA_(30)
#undef HA_
a = (u1)((x>>31u)&1u);out = out|((u32)b_x1_bill(a,c)<<31u);return out;}ALWAYS_INLINE u32 htc_add_c0804(u32 x) {u32 out = x&0x3ffu;u1 a = (u1)((x>>10u)&1u),c = a,t;out = out|((u32)not1(a)<<10u);
#define HA_(k) a=(u1)((x>>k##u)&1u); out=out|((u32)b_x1_bill(a,c)<<k##u); c=b_a1_bill(a,c);
HA_(11)HA_(12)HA_(13)HA_(14)HA_(15)HA_(16)HA_(17)HA_(18)HA_(19)HA_(20)HA_(21)HA_(22)HA_(23)HA_(24)HA_(25)HA_(26)a=(u1)((x>>27u)&1u);t=not1(a);out=out|((u32)b_x1_bill(t,c)<<27u);c=b_o1_bill(a,c);HA_(28)HA_(29)HA_(30)
#undef HA_
a = (u1)((x>>31u)&1u);out = out|((u32)b_x1_bill(a,c)<<31u);return out;}
#define HTC_D_0 0x801000u
#define HTC_P_0 0xf8000becu
#define HTC_S_0 0u
#define HTC_D_1 0x000002u
#define HTC_P_1 0xf77ffbeeu
#define HTC_S_1 0u
#define HTC_D_2 0x800004u
#define HTC_P_2 0xf7fffbf0u
#define HTC_S_2 0u
#define HTC_D_3 0x000006u
#define HTC_P_3 0xf77ffbf2u
#define HTC_S_3 0u
#define HTC_D_4 0x800008u
#define HTC_P_4 0xf7fffbf4u
#define HTC_S_4 0u
#define HTC_D_5 0x00100au
#define HTC_P_5 0xf7800bf6u
#define HTC_S_5 0u
#define HTC_D_6 0x80100cu
#define HTC_P_6 0xf8000bf8u
#define HTC_S_6 0u
#define HTC_D_7 0x00100eu
#define HTC_P_7 0xf7800bfau
#define HTC_S_7 0u
#define HTC_D_8 0x801010u
#define HTC_P_8 0xf8000bfcu
#define HTC_S_8 0u
#define HTC_D_9 0x000012u
#define HTC_P_9 0xf77ffbfeu
#define HTC_S_9 0u
#define HTC_D_10 0x800014u
#define HTC_P_10 0xf7fffc00u
#define HTC_S_10 1u
#define HTC_D_11 0x000016u
#define HTC_P_11 0xf77ffc02u
#define HTC_S_11 1u
#define HTC_D_12 0x800018u
#define HTC_P_12 0xf7fffc04u
#define HTC_S_12 1u
#define HTC_D_13 0x00101au
#define HTC_P_13 0xf7800c06u
#define HTC_S_13 1u
#define HTC_D_14 0x80101cu
#define HTC_P_14 0xf8000c08u
#define HTC_S_14 1u
#define HTC_D_15 0x00101eu
#define HTC_P_15 0xf7800c0au
#define HTC_S_15 1u
#define HTC_D_16 0x801020u
#define HTC_P_16 0xf8000c0cu
#define HTC_S_16 1u
#define HTC_D_17 0x000022u
#define HTC_P_17 0xf77ffc0eu
#define HTC_S_17 1u
ALWAYS_INLINE u32 htc_add_d(u32 x, const u32 d) {u32 out = x&1u;u1 c = 0u,s = 0u,a,b,t = 0u;(void)t;
#define HDA_(k) a=(u1)((x>>k##u)&1u); b=(u1)((d>>k##u)&1u); \
if (!s) { if (!b) { out=out|((u32)a<<k##u); } else { out=out|((u32)not1(a)<<k##u); c=a; s=1u; } } \
else if (!b) { out=out|((u32)b_x1_bill(a,c)<<k##u); c=b_a1_bill(a,c); } \
else { t=not1(a); out=out|((u32)b_x1_bill(t,c)<<k##u); c=b_o1_bill(a,c); }
HDA_(1)HDA_(2)HDA_(3)HDA_(4)HDA_(5)HDA_(6)HDA_(7)HDA_(8)HDA_(9)HDA_(10)HDA_(11)HDA_(12)HDA_(13)HDA_(14)HDA_(15)HDA_(16)HDA_(17)HDA_(18)HDA_(19)HDA_(20)HDA_(21)HDA_(22)HDA_(23)HDA_(24)HDA_(25)HDA_(26)HDA_(27)HDA_(28)HDA_(29)HDA_(30)
#undef HDA_
a = (u1)((x>>31u)&1u);out = out|((u32)b_x1_bill(a,c)<<31u);return out;}ALWAYS_INLINE u32 htc_dvp_const(u1 pass, const u32 dvp0, const u1 s5) {if (s5) return dvp0|((u32)pass<<7u);return (dvp0&~0x780u)|((u32)pass<<10u)|((u32)not1(pass) * 0x380u);}ALWAYS_INLINE u16 htc_add_sc12(u16 s11, const u16 d) {u16 out = (u16)(s11&1u);u1 c = 0u,s = 0u,a,b,t = 0u;(void)t;
#define HSA_(k) a=(u1)((s11>>k##u)&1u); b=(u1)((d>>k##u)&1u); \
if (!s) { if (!b) { out=(u16)(out|((u16)a<<k##u)); } else { out=(u16)(out|((u16)not1(a)<<k##u)); c=a; s=1u; } } \
else if (!b) { out=(u16)(out|((u16)b_x1_bill(a,c)<<k##u)); c=b_a1_bill(a,c); } \
else { t=not1(a); out=(u16)(out|((u16)b_x1_bill(t,c)<<k##u)); c=b_o1_bill(a,c); }
HSA_(1)HSA_(2)HSA_(3)HSA_(4)HSA_(5)HSA_(6)HSA_(7)HSA_(8)HSA_(9)HSA_(10)
#undef HSA_
return (u16)(out|((u16)c<<11u));}NOINLINE int htc_exec_8f(u16 sc12,u1 b11_p,u1 cn2p_b11,u32 c0,u32 k0,u32 dv_p,u8 b_lo4,u8 cur_j,u8 ci_t,u1 u8s5,u1 u8s8,u1 u8s9,u1 u8sb) {HTC_CUR_C0 = c0;HTC_CUR_K0 = k0;HTC_CUR_C1 = htc_add_c0804(c0);HTC_CUR_K1 = htc_add_c0804(k0);u32 dv1 = htc_add_c0804(dv_p);if (CAP_INC_(W_S2_SC_SH, &CNT_S2_SC_SH)) return CAP_ABORT;u1 w_c = b_x1_bill(cn2p_b11,(u1)((c0>>11u)&1u));SC_B11 = b_x1_bill(b11_p,b_x1_bill((u1)((sc12>>11u)&1u),w_c));SC_B11P1 = b_x1_bill(SC_B11,b_x1_bill((u1)((sc12>>10u)&1u),(u1)((c0>>10u)&1u)));SC_B0=(u1)(sc12&1u);SC_B1=(u1)((sc12>>1u)&1u);SC_B2=(u1)((sc12>>2u)&1u);SC_B3=(u1)((sc12>>3u)&1u);u32 x0 = s2_sub_c38202a8d(c0);u16 r0_hi_0 = (u16)((x0>>11u)&0x7ffu);u16 ch0_0 = (u16)((x0>>22u)&0x1ffu);u1 c0_b10 = (u1)((c0>>10u)&1u),x0_b10 = (u1)((x0>>10u)&1u);u1 t0 = b_x1_bill(c0_b10,x0_b10);u1 rb0_0 = b_a1_bill(not1(c0_b10),t0),rb1_0 = b_a1_bill(c0_b10,t0);u1 e4_lo = s2_nor8(x0>>2u);u1 e2_lo = b_a1_bill(e4_lo,not1((u1)((x0>>1u)&1u)));u1 e4 = b_a1_bill(e4_lo,not1(x0_b10)),e2 = b_a1_bill(e2_lo,not1(x0_b10));u1 e4_hi = b_a1_bill(e4_lo,x0_b10),e2_hi = b_a1_bill(e2_lo,x0_b10);u1 z_rhi = s2_nor11(r0_hi_0);
u1 b22_2 = b_a1_bill(e2,z_rhi),b22_4 = b_a1_bill(e4,z_rhi);u16 r0_hi_2 = s2_sub11_b(r0_hi_0, e2), r0_hi_4 = s2_sub11_b(r0_hi_0, e4);u16 ch0_2 = s2_sub9_b(ch0_0, b22_2), ch0_4 = s2_sub9_b(ch0_0, b22_4);u1 rb0_2 = b_o1_bill(rb0_0,e2),rb0_4 = b_o1_bill(rb0_0,e4);u1 rb1_2 = b_o1_bill(rb1_0,e2_hi),rb1_4 = b_o1_bill(rb1_0,e4_hi);u1 k10_2 = b_x1_bill(x0_b10,e2_lo),k10_4 = b_x1_bill(x0_b10,e4_lo);u8 m_s0 = 7u,m_s2 = 7u,m_s4 = 7u;CFG_1G(1); if (e4) { CFG_1G(1); if (e2) { m_s0 = 1u; m_s2 = 6u; m_s4 = 6u; } else { m_s0 = 3u; m_s2 = 3u; m_s4 = 4u; } }u8 rk_mask = 0u;CFG_1G(1); if (RK_VALID && s2_eq11_u16(RK_CUR_R0_HI, r0_hi_0)) { rk_mask = m_s0; }u16 zkey = (u16)(((u16)SC_CUR_HI4<<2u)|ci_t);u1 z8_hit = 0u;CFG_1G(1); if (Z8_VALID && s2_eq9_u16(Z8_CUR_KEY, zkey)) { z8_hit = 1u; }u8 p8_j = (u8)(((b_lo4+(u8)(cur_j<<1u))&0xfu)+5u);u8 zb4_j = (u8)(p8_j&0xfu);u8 cb8_j = (u8)(p8_j>>4u);u1 z1 = (u1)(zb4_j >= 15u),z2 = (u1)(zb4_j >= 14u),z3 = (u1)(zb4_j >= 13u);u1 z4 = (u1)(zb4_j >= 12u),z5 = (u1)(zb4_j >= 11u),z9 = (u1)(zb4_j >= 7u);int rc;
if (u8s5 && (u8)(cb8_j+z1) == ci_t) { rc = s2_run_8f_nc(dv_p, dv1, 0x202a8fu, r0_hi_2, ch0_2, rb0_2, rb1_2, k10_2, 2u, m_s2, &rk_mask, &z8_hit, ci_t, 1u,0u,1u,0u, 0u,1u,1u,0u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }if (u8s8 && (u8)(cb8_j+z4) == ci_t) { rc = s2_run_8f_nc(dv_p, dv1, 0x202a8fu, r0_hi_2, ch0_2, rb0_2, rb1_2, k10_2, 2u, m_s2, &rk_mask, &z8_hit, ci_t, 0u,0u,0u,1u, 1u,0u,0u,1u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }if (u8s9 && (u8)(cb8_j+z5) == ci_t) { rc = s2_run_8f_nc(dv_p, dv1, 0x202a8fu, r0_hi_2, ch0_2, rb0_2, rb1_2, k10_2, 2u, m_s2, &rk_mask, &z8_hit, ci_t, 1u,0u,0u,1u, 0u,1u,0u,1u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }if (u8s8 && (u8)(cb8_j+z2) == ci_t) { rc = s2_run_8f_nc(dv_p, dv1, 0x202a91u, r0_hi_4, ch0_4, rb0_4, rb1_4, k10_4, 4u, m_s4, &rk_mask, &z8_hit, ci_t, 0u,0u,0u,1u, 1u,1u,1u,0u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }if (u8s9 && (u8)(cb8_j+z3) == ci_t) { rc = s2_run_8f_nc(dv_p, dv1, 0x202a91u, r0_hi_4, ch0_4, rb0_4, rb1_4, k10_4, 4u, m_s4, &rk_mask, &z8_hit, ci_t, 1u,0u,0u,1u, 0u,0u,0u,1u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }
if (u8sb && (u8)(cb8_j+z9) == ci_t) { rc = s2_run_8f_nc(dv_p, dv1, 0x202a8du, r0_hi_0, ch0_0, rb0_0, rb1_0, x0_b10, 1u, m_s0, &rk_mask, &z8_hit, ci_t, 1u,1u,0u,1u, 0u,1u,1u,1u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }return 0;}NOINLINE int htc_exec_6f(u16 sc12,u1 b11_p,u1 cn2p_b11,u32 c0,u32 k0,u32 dv_p,u8 b_lo6,u8 cur_j,u8 ci_t,u1 u6s5,u1 u6s8,u1 u6s9,u1 u6sb) {HTC_CUR_C0 = c0;HTC_CUR_K0 = k0;HTC_CUR_C1 = htc_add_c0804(c0);HTC_CUR_K1 = htc_add_c0804(k0);u32 dv1 = htc_add_c0804(dv_p);if (CAP_INC_(W_S2_SC_SH, &CNT_S2_SC_SH)) return CAP_ABORT;u1 w_c = b_x1_bill(cn2p_b11,(u1)((c0>>11u)&1u));SC_B11 = b_x1_bill(b11_p,b_x1_bill((u1)((sc12>>11u)&1u),w_c));SC_B11P1 = b_x1_bill(SC_B11,b_x1_bill((u1)((sc12>>10u)&1u),(u1)((c0>>10u)&1u)));SC_B0=(u1)(sc12&1u);SC_B1=(u1)((sc12>>1u)&1u);SC_B2=(u1)((sc12>>2u)&1u);SC_B3=(u1)((sc12>>3u)&1u);SC_B4=(u1)((sc12>>4u)&1u);SC_B5=(u1)((sc12>>5u)&1u);u32 x0 = s2_sub_c38202a6d(c0);u16 r0_hi_0 = (u16)((x0>>11u)&0x7ffu);u16 ch0_0 = (u16)((x0>>22u)&0x1ffu);u1 c0_b10 = (u1)((c0>>10u)&1u),x0_b10 = (u1)((x0>>10u)&1u);u1 t0 = b_x1_bill(c0_b10,x0_b10);u1 rb0_0 = b_a1_bill(not1(c0_b10),t0),rb1_0 = b_a1_bill(c0_b10,t0);u1 e4_lo = s2_nor8(x0>>2u);
u1 e2_lo = b_a1_bill(e4_lo,not1((u1)((x0>>1u)&1u)));u1 e2 = b_a1_bill(e2_lo,not1(x0_b10)),e2_hi = b_a1_bill(e2_lo,x0_b10);u1 z_rhi = s2_nor11(r0_hi_0);u1 b22_2 = b_a1_bill(e2,z_rhi);u16 r0_hi_2 = s2_sub11_b(r0_hi_0, e2);u16 ch0_2 = s2_sub9_b(ch0_0, b22_2);u1 rb0_2 = b_o1_bill(rb0_0,e2),rb1_2 = b_o1_bill(rb1_0,e2_hi);u1 k10_2 = b_x1_bill(x0_b10,e2_lo);u8 m_s0 = 3u,m_s2 = 3u;CFG_1G(1); if (e2) { m_s0 = 1u; m_s2 = 2u; }u8 rk_mask = 0u;CFG_1G(1); if (RK_VALID && s2_eq11_u16(RK_CUR_R0_HI, r0_hi_0)) { rk_mask = m_s0; }u8 sc_hi6 = (u8)((SC_CUR_HI4>>2u)&0x1fu);u16 zkey = (u16)(((u16)sc_hi6<<2u)|ci_t);u1 z6_hit = 0u;CFG_1G(1); if (Z6_VALID && s2_eq7_u8((u8)Z6_CUR_KEY, (u8)zkey)) { z6_hit = 1u; }u8 p6_j = (u8)(((b_lo6+(u8)(cur_j<<1u))&0x3fu)+0x35u);u8 zb6_j = (u8)(p6_j&0x3fu);u8 cb6_j = (u8)(p6_j>>6u);u1 z1 = (u1)(zb6_j >= 63u),z4 = (u1)(zb6_j >= 60u),z5 = (u1)(zb6_j >= 59u),z9 = (u1)(zb6_j >= 55u);int rc;if (u6s5 && (u8)(cb6_j+z1) == ci_t) { rc = s2_run_6f_nc(dv_p, dv1, 0x202a6fu, r0_hi_2, ch0_2, rb0_2, rb1_2, k10_2, 2u, m_s2, &rk_mask, &z6_hit, ci_t, 1u,0u,1u,0u, 0u,1u,1u,0u, 1u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }
if (u6s8 && (u8)(cb6_j+z4) == ci_t) { rc = s2_run_6f_nc(dv_p, dv1, 0x202a6fu, r0_hi_2, ch0_2, rb0_2, rb1_2, k10_2, 2u, m_s2, &rk_mask, &z6_hit, ci_t, 0u,0u,0u,1u, 1u,0u,0u,1u, 1u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }if (u6s9 && (u8)(cb6_j+z5) == ci_t) { rc = s2_run_6f_nc(dv_p, dv1, 0x202a6fu, r0_hi_2, ch0_2, rb0_2, rb1_2, k10_2, 2u, m_s2, &rk_mask, &z6_hit, ci_t, 1u,0u,0u,1u, 0u,1u,0u,1u, 1u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }if (u6sb && (u8)(cb6_j+z9) == ci_t) { rc = s2_run_6f_nc(dv_p, dv1, 0x202a6du, r0_hi_0, ch0_0, rb0_0, rb1_0, x0_b10, 1u, m_s0, &rk_mask, &z6_hit, ci_t, 1u,1u,0u,1u, 0u,1u,1u,1u, 1u); CFG_1G(1); if (rc != 0 || HTC_DONE) return rc; }return 0;}
#define HTC_TRY_8F_J(J) do { if ((m & (1u << J##u)) != 0u) { \
u32 _c0 = htc_add_d(cn2_p, HTC_D_##J); \
u32 _k0 = htc_add_d(cn2k_p, HTC_D_##J); \
u32 _dvp = htc_dvp_const((u1)pass,HTC_P_##J,HTC_S_##J);\
u16 _sc12 = htc_add_sc12(s11_p, (u16)(J##u<<1u)); \
HTC_RC = htc_exec_8f(_sc12,b11_p,cn2p_b11,_c0,_k0,_dvp,b_lo4,J##u,ci_t,u8s5,u8s8,u8s9,u8sb);\
CFG_1G(1); if (HTC_RC != 0 || HTC_DONE) return HTC_RC; } } while (0)
#define HTC_TRY_6F_J(J) do { if ((m & (1u << J##u)) != 0u) { \
u32 _c0 = htc_add_d(cn2_p, HTC_D_##J); \
u32 _k0 = htc_add_d(cn2k_p, HTC_D_##J); \
u32 _dvp = htc_dvp_const((u1)pass,HTC_P_##J,HTC_S_##J);\
u16 _sc12 = htc_add_sc12(s11_p, (u16)(J##u<<1u)); \
HTC_RC = htc_exec_6f(_sc12,b11_p,cn2p_b11,_c0,_k0,_dvp,b_lo6,J##u,ci_t,u6s5,u6s8,u6s9,u6sb);\
CFG_1G(1); if (HTC_RC != 0 || HTC_DONE) return HTC_RC; } } while (0)
#define RUN_OCTET(DV) do { HTC_RC = s2_eval_sc_octet(DV); CFG_1G(1); if (HTC_RC != 0 || HTC_DONE) return HTC_RC; } while (0)
NOINLINE int handle_true_claw(void) {I_INC(d19);if (CAP_INC_(W_S15_D19, &CNT_S15_D19)) return CAP_ABORT;HTC_F0 = DL_F0;DL_CVSL = (u8)((DL_C0&1ULL)|((DL_C1&1ULL)<<1u)|((DL_C2&1ULL)<<2u)|((DL_C3&1ULL)<<3u));HTC_CVTAG = sub8(DL_CVACTM1,DL_CVSL);if (get_cv_done(HTC_CVTAG)) return 0;PACK8_SEQ(PK_Y0,(u1)(DL_A0&1ULL),(u1)(DL_A1&1ULL),(u1)(DL_A2&1ULL),(u1)(DL_A3&1ULL),(u1)(DL_A4&1ULL),(u1)(DL_A5&1ULL),(u1)(DL_A6&1ULL),(u1)(DL_A7&1ULL));PK_Y1 = (u8)(DL_A8&1ULL);PK_Y1 = or8(PK_Y1,(u8)((u8)(DL_A9&1ULL)<<1u));PK_Y1 = or8(PK_Y1,(u8)((u8)(DL_A10&1ULL)<<2u));HTC_A0IDX = or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));HTC_A = pat_wire_11a(HTC_A0IDX);HTC_W9 = HTC_A-s0(RU5_U);if (!f9_ok(HTC_W9)) return 0;I_INC(f9_ok);if (CAP_INC_(W_F9_OK, &CNT_F9_OK)) return CAP_ABORT;load_cv_slot(HTC_CVTAG);HTC_A0S = CV_CUR.c9-HTC_A;HTC_E0S = HTC_A0S+CV_CUR.ce0;HTC_S0A = S0(HTC_A0S);HTC_MJA = maj32(HTC_A0S,CV_CUR.cv0,CV_CUR.cv1);HTC_S1E = S1(HTC_E0S);HTC_CHE = ch32(HTC_E0S,CV_CUR.cv4,CV_CUR.cv5);HTC_XV = CV_CUR.cx0+HTC_S0A+HTC_MJA+HTC_S1E+HTC_CHE-HTC_A0S;HTC_X32 = HTC_XV-HTC_F0;HTC_DF32 = (s0(RU5_U)-RU5_U)-HTC_X32;if ((HTC_DF32&0x7fffffffu) != 0u) return 0;I_INC(claw);if (CAP_INC_(W_CLAW, &CNT_CLAW)) return CAP_ABORT;
HTC_DONE = 0u;HTC_FIB = HTC_F0-HTC_DF32;S2_IS203 = (u1)((HTC_FIB&0x7ffu) == 0x203u);HTC_A1 = RU5_U+CV_CUR.ch0+HTC_S0A+HTC_MJA+HTC_S1E+HTC_CHE;HTC_E1 = CV_CUR.cv2+HTC_A1-HTC_S0A-HTC_MJA;HTC_CW2 = 0u-S0(HTC_A1)-maj32(HTC_A1,HTC_A0S,CV_CUR.cv0)-CV_CUR.cv5-S1(HTC_E1)-ch32(HTC_E1,HTC_E0S,CV_CUR.cv4)-0xb5c0fbcfu;HTC_CW2_S2 = HTC_CW2+select32(S2_IS203, 0x80u, 0u);S3_CN2CW2 = S0_G17_W15-RU5_U;HTC_CN2_BASE = S3_CN2CW2-HTC_CW2;S3_CW2 = HTC_CW2;S3_FIB = HTC_FIB;S3_A0S = HTC_A0S;S3_A1 = HTC_A1;S3_CVTAG = HTC_CVTAG;s2_build_cw2_sh(HTC_CW2_S2);{u32 cw2 = HTC_CW2_S2;u8 ub4 = (u8)((cw2+0x44u)&0xfu),ub6 = (u8)((cw2+0x24u)&0x3fu);u1 u8_5=(u1)((ub4+1u)>=16u),u8_8=(u1)((ub4+4u)>=16u),u8_9=(u1)((ub4+5u)>=16u),u8_b=(u1)((ub4+7u)>=16u);u1 u6_5=(u1)((ub6+1u)>=64u),u6_8=(u1)((ub6+4u)>=64u),u6_9=(u1)((ub6+5u)>=64u),u6_b=(u1)((ub6+7u)>=64u);u8 n_pass = 1u;
#if S2_DO_P80
n_pass = 2u;
#endif
u32 cn2_p0 = HTC_CN2_BASE+0xf77ffbecu;u32 cn2_p1 = htc_add_c80(cn2_p0);u32 cn2k_p0 = S3_CN2CW2+0xf77ffbecu;u32 cn2k_p1 = htc_add_c80(cn2k_p0);u16 sc_p0 = (u16)((cw2&0x7ffu)+(cn2_p0&0x7ffu));u16 sc_p1 = (u16)((cw2&0x7ffu)+(cn2_p1&0x7ffu));u32 s11 = (u32)(sc_p0&0x7ffu);u8 b_lo4 = (u8)(s11&0xfu);u8 b_lo6 = (u8)(s11&0x3fu);u32 m8_d0 = 0u,m8_d1 = 0u,m8_d2 = 0u,m8_d3 = 0u;u32 m6_d0 = 0u,m6_d1 = 0u;u32 cb8_m = 0u,cb6_m = 0u;u32 z8_1m = 0u,z8_2m = 0u,z8_3m = 0u,z8_4m = 0u,z8_5m = 0u,z8_9m = 0u;u32 z6_1m = 0u,z6_4m = 0u,z6_5m = 0u,z6_9m = 0u;u32 bit_j = 1u;u8 j;for (j = 0u; j < 18u; j++) {u8 s4 = (u8)(b_lo4+(u8)(j<<1u));u8 dz8 = (u8)(s4>>4u);u8 p8 = (u8)((s4&0xfu)+5u);u8 zb4 = (u8)(p8&0xfu);u8 s6 = (u8)(b_lo6+(u8)(j<<1u));u8 dz6 = (u8)(s6>>6u);u8 p6 = (u8)((s6&0x3fu)+0x35u);u8 zb6 = (u8)(p6&0x3fu);if (dz8 == 0u) m8_d0 = m8_d0|bit_j;else if (dz8 == 1u) m8_d1 = m8_d1|bit_j;else if (dz8 == 2u) m8_d2 = m8_d2|bit_j;else m8_d3 = m8_d3|bit_j;if (dz6 == 0u) m6_d0 = m6_d0|bit_j;else m6_d1 = m6_d1|bit_j;if (p8 >= 16u) cb8_m = cb8_m|bit_j;if (p6 >= 64u) cb6_m = cb6_m|bit_j;if (zb4 >= 15u) z8_1m = z8_1m|bit_j;if (zb4 >= 14u) z8_2m = z8_2m|bit_j;if (zb4 >= 13u) z8_3m = z8_3m|bit_j;
if (zb4 >= 12u) z8_4m = z8_4m|bit_j;
if (zb4 >= 11u) z8_5m = z8_5m|bit_j;
if (zb4 >= 7u) z8_9m = z8_9m|bit_j;
if (zb6 >= 63u) z6_1m = z6_1m|bit_j;
if (zb6 >= 60u) z6_4m = z6_4m|bit_j;
if (zb6 >= 59u) z6_5m = z6_5m|bit_j;
if (zb6 >= 55u) z6_9m = z6_9m|bit_j;
bit_j <<= 1u;}u8 pass,sc_t,dz_t,ci_t;for (sc_t = 0u; sc_t < 2u; sc_t++) {u1 u8s5 = (u1)(u8_5 == sc_t),u8s8 = (u1)(u8_8 == sc_t),u8s9 = (u1)(u8_9 == sc_t),u8sb = (u1)(u8_b == sc_t);u1 any8 = (u1)(u8s5 || u8s8 || u8s9 || u8sb);CFG_1G(1);if (!any8) continue;u32 z_or = 0u,nz_or = 0u;if (u8s5) { z_or = z_or|z8_1m; nz_or = nz_or|(~z8_1m); }if (u8s8) { z_or = z_or|z8_4m|z8_2m; nz_or = nz_or|(~z8_4m)|(~z8_2m); }if (u8s9) { z_or = z_or|z8_5m|z8_3m; nz_or = nz_or|(~z8_5m)|(~z8_3m); }if (u8sb) { z_or = z_or|z8_9m; nz_or = nz_or|(~z8_9m); }z_or = z_or&0x3ffffu;nz_or = nz_or&0x3ffffu;u32 ncb8 = (~cb8_m)&0x3ffffu;u32 mc0 = ncb8&nz_or;u32 mc1 = (cb8_m&nz_or)|(ncb8&z_or);u32 mc2 = cb8_m&z_or;for (pass = 0u; pass < n_pass; pass++) {u32 cn2_p = select32((u1)pass, cn2_p1, cn2_p0);u32 cn2k_p = select32((u1)pass, cn2k_p1, cn2k_p0);u16 sc_p = select16((u1)pass,sc_p1,sc_p0);u16 s11_p = (u16)(sc_p&0x7ffu);u1 b11_p = (u1)((sc_p>>11u)&1u);
u1 cn2p_b11 = (u1)((cn2_p >> 11u) & 1u);u8 hi4_b = (u8)((s11_p >> 4u) & 0x7fu);for (dz_t = 0u; dz_t < 4u; dz_t++) {u32 m_dz = m8_d0;if (dz_t == 1u) m_dz = m8_d1;else if (dz_t == 2u) m_dz = m8_d2;else if (dz_t == 3u) m_dz = m8_d3;if (m_dz == 0u) continue;s2_build_sc_sh((u8)((hi4_b + dz_t) & 0x7fu));for (ci_t = 0u; ci_t < 3u; ci_t++) {u32 m_c = mc0;if (ci_t == 1u) m_c = mc1;else if (ci_t == 2u) m_c = mc2;u32 m = m_dz & m_c;if (m == 0u) continue;HTC_TRY_8F_J(0); HTC_TRY_8F_J(1); HTC_TRY_8F_J(2); HTC_TRY_8F_J(3); HTC_TRY_8F_J(4); HTC_TRY_8F_J(5);HTC_TRY_8F_J(6); HTC_TRY_8F_J(7); HTC_TRY_8F_J(8); HTC_TRY_8F_J(9); HTC_TRY_8F_J(10); HTC_TRY_8F_J(11);HTC_TRY_8F_J(12); HTC_TRY_8F_J(13); HTC_TRY_8F_J(14); HTC_TRY_8F_J(15); HTC_TRY_8F_J(16); HTC_TRY_8F_J(17);}}}}for (sc_t = 0u; sc_t < 2u; sc_t++) {u1 u6s5 = (u1)(u6_5 == sc_t), u6s8 = (u1)(u6_8 == sc_t), u6s9 = (u1)(u6_9 == sc_t), u6sb = (u1)(u6_b == sc_t);u1 any6 = (u1)(u6s5 || u6s8 || u6s9 || u6sb);CFG_1G(1);if (!any6) continue;u32 z_or = 0u, nz_or = 0u;if (u6s5) { z_or = z_or | z6_1m; nz_or = nz_or | (~z6_1m); }if (u6s8) { z_or = z_or | z6_4m; nz_or = nz_or | (~z6_4m); }if (u6s9) { z_or = z_or | z6_5m; nz_or = nz_or | (~z6_5m); }
if (u6sb) { z_or = z_or | z6_9m; nz_or = nz_or | (~z6_9m); }z_or = z_or & 0x3ffffu; nz_or = nz_or & 0x3ffffu;u32 ncb6 = (~cb6_m) & 0x3ffffu;u32 mc0 = ncb6 & nz_or;u32 mc1 = (cb6_m & nz_or) | (ncb6 & z_or);u32 mc2 = cb6_m & z_or;for (pass = 0u; pass < n_pass; pass++) {u32 cn2_p = select32((u1)pass, cn2_p1, cn2_p0);u32 cn2k_p = select32((u1)pass, cn2k_p1, cn2k_p0);u16 sc_p = select16((u1)pass, sc_p1, sc_p0);u16 s11_p = (u16)(sc_p & 0x7ffu);u1 b11_p = (u1)((sc_p >> 11u) & 1u);u1 cn2p_b11 = (u1)((cn2_p >> 11u) & 1u);u8 hi6_b = (u8)((s11_p >> 6u) & 0x1fu);for (dz_t = 0u; dz_t < 2u; dz_t++) {u32 m_dz = m6_d0;if (dz_t == 1u) m_dz = m6_d1;if (m_dz == 0u) continue;s2_build_sc_sh((u8)(((hi6_b + dz_t) & 0x1fu) << 2u));for (ci_t = 0u; ci_t < 3u; ci_t++) {u32 m_c = mc0;if (ci_t == 1u) m_c = mc1;else if (ci_t == 2u) m_c = mc2;u32 m = m_dz & m_c;if (m == 0u) continue;HTC_TRY_6F_J(0); HTC_TRY_6F_J(1); HTC_TRY_6F_J(2); HTC_TRY_6F_J(3); HTC_TRY_6F_J(4); HTC_TRY_6F_J(5);HTC_TRY_6F_J(6); HTC_TRY_6F_J(7); HTC_TRY_6F_J(8); HTC_TRY_6F_J(9); HTC_TRY_6F_J(10); HTC_TRY_6F_J(11);HTC_TRY_6F_J(12); HTC_TRY_6F_J(13); HTC_TRY_6F_J(14); HTC_TRY_6F_J(15); HTC_TRY_6F_J(16); HTC_TRY_6F_J(17);}}}}}return 0;}
#undef RUN_OCTET
#define U10_(m,d) m(d##0);m(d##1);m(d##2);m(d##3);m(d##4);m(d##5);m(d##6);m(d##7);m(d##8);m(d##9)
#define U10W_(m,d,w) m(d##0,w);m(d##1,w);m(d##2,w);m(d##3,w);m(d##4,w);m(d##5,w);m(d##6,w);m(d##7,w);m(d##8,w);m(d##9,w)
#define U10P_(m,p,d) m(p##d##0);m(p##d##1);m(p##d##2);m(p##d##3);m(p##d##4);m(p##d##5);m(p##d##6);m(p##d##7);m(p##d##8);m(p##d##9)
#define BP_ALL_(m) do { U10P_(m,BP_XV_,); U10P_(m,BP_XV_,1); m(BP_XV_20); m(BP_XV_21); m(BP_XV_22); m(BP_XV_23); m(BP_XV_24); U10P_(m,BP_A0_,); m(BP_A0_10); m(BP_CV_0); m(BP_CV_1); m(BP_CV_2); m(BP_CV_3); m(BP_VAL); } while (0)
#define ZV_(g) g.v = VZ
#define SYB_UNP_(i) Y##i = (u1)((y25 >> i##u) & 1u)
#define LDX_(i,w) DL_X##i = BP_XV_##i.w
#define SX_(i) DL_X##i >>= 1u
#define LDA_(i,w) DL_A##i = BP_A0_##i.w
#define SA_(i) DL_A##i >>= 1u
#define LOAD_YB_LIMB(W) do { \
DL_BV = BP_VAL.W; \
U10W_(LDX_,,W); U10W_(LDX_,1,W); LDX_(20,W); LDX_(21,W); LDX_(22,W); LDX_(23,W); LDX_(24,W); \
U10W_(LDA_,,W); LDA_(10,W); \
DL_C0 = BP_CV_0.W; DL_C1 = BP_CV_1.W; DL_C2 = BP_CV_2.W; DL_C3 = BP_CV_3.W; \
} while (0)
#define PACK_XV25(dst) do { \
dst = ((u32)(DL_X0&1ULL)<<0u)|((u32)(DL_X1&1ULL)<<1u)|((u32)(DL_X2&1ULL)<<2u)|((u32)(DL_X3&1ULL)<<3u) \
|((u32)(DL_X4&1ULL)<<4u)|((u32)(DL_X5&1ULL)<<5u)|((u32)(DL_X6&1ULL)<<6u)|((u32)(DL_X7&1ULL)<<7u) \
|((u32)(DL_X8&1ULL)<<8u)|((u32)(DL_X9&1ULL)<<9u)|((u32)(DL_X10&1ULL)<<10u)|((u32)(DL_X11&1ULL)<<11u) \
|((u32)(DL_X12&1ULL)<<12u)|((u32)(DL_X13&1ULL)<<13u)|((u32)(DL_X14&1ULL)<<14u)|((u32)(DL_X15&1ULL)<<15u) \
|((u32)(DL_X16&1ULL)<<16u)|((u32)(DL_X17&1ULL)<<17u)|((u32)(DL_X18&1ULL)<<18u)|((u32)(DL_X19&1ULL)<<19u) \
|((u32)(DL_X20&1ULL)<<20u)|((u32)(DL_X21&1ULL)<<21u)|((u32)(DL_X22&1ULL)<<22u)|((u32)(DL_X23&1ULL)<<23u) \
|((u32)(DL_X24&1ULL)<<24u); \
} while (0)
ALWAYS_INLINE u32 s15_coset_f0(u32 st) {switch (st) {
case 0u:return 0x06fa8983u;case 1u:return 0x76fa8983u;case 2u:return 0x777a8983u;case 3u:return 0x077a8983u;case 4u:return 0x077c8983u;case 5u:return 0x777c8983u;case 6u:return 0x76fc8983u;case 7u:return 0x06fc8983u;case 8u:return 0x06fc9983u;case 9u:return 0x76fc9983u;case 10u:return 0x777c9983u;case 11u:return 0x077c9983u;case 12u:return 0x077a9983u;case 13u:return 0x777a9983u;case 14u:return 0x76fa9983u;case 15u:return 0x06fa9983u;case 16u:return 0x06faa983u;case 17u:return 0x76faa983u;case 18u:return 0x777aa983u;case 19u:return 0x077aa983u;case 20u:return 0x077ca983u;case 21u:return 0x777ca983u;case 22u:return 0x76fca983u;case 23u:return 0x06fca983u;case 24u:return 0x06fcaa03u;case 25u:return 0x76fcaa03u;case 26u:return 0x777caa03u;case 27u:return 0x077caa03u;case 28u:return 0x077aaa03u;case 29u:return 0x777aaa03u;case 30u:return 0x76faaa03u;case 31u:return 0x06faaa03u;case 32u:return 0x06fa9a03u;case 33u:return 0x76fa9a03u;case 34u:return 0x777a9a03u;case 35u:return 0x077a9a03u;case 36u:return 0x077c9a03u;case 37u:return 0x777c9a03u;case 38u:return 0x76fc9a03u;case 39u:return 0x06fc9a03u;case 40u:return 0x06fc8a03u;case 41u:return 0x76fc8a03u;case 42u:return 0x777c8a03u;case 43u:return 0x077c8a03u;case 44u:return 0x077a8a03u;case 45u:return 0x777a8a03u;case 46u:return 0x76fa8a03u;default:return 0x06fa8a03u;
}}
#define DRAIN_U5_HALF_YB(MASK,OFF) do { while ((MASK) != 0u) { \
DL_U5 = add8((u8)ctz16(MASK), (OFF)); (MASK) = and16((MASK), sub16((MASK), 1u)); \
I_INC(drain_any); if (CAP_INC_(W_S15_U5, &CNT_S15_U5)) { FL_RC = CAP_ABORT; return; } \
I_INC(ru5_p1); ru5_phase1(); \
if (RU5_OK) { I_INC(ru5_p2); ru5_phase2(); DL_RC = handle_true_claw(); if (DL_RC != 0) { FL_RC = DL_RC; return; } } \
} } while (0)
NOINLINE void s15_yb_hit_cb(u32 st, u32 y25, u32 m) {I_INC(s3b_any_hit);DL_F0 = s15_coset_f0(st);SYB_UNP_(0);SYB_UNP_(1);SYB_UNP_(2);SYB_UNP_(3);SYB_UNP_(4);SYB_UNP_(5);SYB_UNP_(6);SYB_UNP_(7);SYB_UNP_(8);SYB_UNP_(9);SYB_UNP_(10);SYB_UNP_(11);SYB_UNP_(12);SYB_UNP_(13);SYB_UNP_(14);SYB_UNP_(15);SYB_UNP_(16);SYB_UNP_(17);SYB_UNP_(18);SYB_UNP_(19);SYB_UNP_(20);SYB_UNP_(21);SYB_UNP_(22);SYB_UNP_(23);SYB_UNP_(24);DL_U5M_LO = (u16)(m & 0xffffu); DL_U5M_HI = (u16)((m >> 16u) & 0xffffu);DRAIN_U5_HALF_YB(DL_U5M_LO, 0u);DRAIN_U5_HALF_YB(DL_U5M_HI, 16u);}
#define S15_YB_YIELD_HIT 1
#define S15_YB_HIT_CB(st, y25, m) s15_yb_hit_cb((st), (y25), (m))
#define S15_YB_ABORTED() (FL_RC != 0 || S3B_OV)
#define S15_YB_FORCE_EMIT 0
#define S15_YB_COUNT() I_INC(s15_coset)
#define S15_YB_RESUME_INC() do { I_INC(s3b_resume); if (CAP_INC_(W_S3B_RES, &CNT_S3B_RES)) { FL_RC = CAP_ABORT; return; } } while (0)
#ifndef S3B_CAP_ENABLED
#define S3B_CAP_ENABLED 1
#endif
#ifndef S15_YB_HEADER
#define S15_YB_HEADER "s3b_opt_w11/s15_ybucket48.c"
#endif
#define YBUCKET_K 0u
#define YBUCKET_N 8u
#define YLO_MASK 0x7u
#define YHI_MASK 0x1ffffffu
#define S3B_HAS_GRP 0
static u64 CNT_S3B_C2, CNT_S3B_C3, CNT_S3B_C4, CNT_S3B_C5, CNT_S3B_C6;static u64 CNT_S3B_H0, CNT_S3B_H1, CNT_S3B_H2, CNT_S3B_H3, CNT_S3B_H4, CNT_S3B_H5, CNT_S3B_H6, CNT_S3B_H7;
#define S3B_CAP_GRP() do {} while (0)
#define S3B_CAP_C2() do { if (CAP_INC_(W_S3B_C2, &CNT_S3B_C2)) S3B_OV = 1u; } while (0)
#define S3B_CAP_C3() do { if (CAP_INC_(W_S3B_C3, &CNT_S3B_C3)) S3B_OV = 1u; } while (0)
#define S3B_CAP_C4() do { if (CAP_INC_(W_S3B_C4, &CNT_S3B_C4)) S3B_OV = 1u; } while (0)
#define S3B_CAP_C5() do { if (CAP_INC_(W_S3B_C5, &CNT_S3B_C5)) S3B_OV = 1u; } while (0)
#define S3B_CAP_C6() do { if (CAP_INC_(W_S3B_C6, &CNT_S3B_C6)) S3B_OV = 1u; } while (0)
static __attribute__((noinline)) u32 s15_yb_core_0(u32 y_hi) {
u8 y1=((y_hi>>1u)&1u),y2=((y_hi>>2u)&1u),y5=((y_hi>>5u)&1u),y6=((y_hi>>6u)&1u),y7=((y_hi>>7u)&1u),y8=((y_hi>>8u)&1u);u8 y9=((y_hi>>9u)&1u),y11=((y_hi>>11u)&1u),y12=((y_hi>>12u)&1u),y14=((y_hi>>14u)&1u),y15=((y_hi>>15u)&1u),y16=((y_hi>>16u)&1u);u8 y17=((y_hi>>17u)&1u),y18=((y_hi>>18u)&1u),y19=((y_hi>>19u)&1u),y20=((y_hi>>20u)&1u),y21=((y_hi>>21u)&1u),y22=((y_hi>>22u)&1u);u8 y23=((y_hi>>23u)&1u),y24=((y_hi>>24u)&1u);
u32 m;
u8 a,b,c,d,e,f,g,h,i,j,k,l,n,o,p,q,r,s,t,u,v,w,x,z,A,B,C,D,E,F,G,H,J,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,an,ao,ap,aq,ar,as,at,au,av,aw,ax,az,aA,aB,aC,aD,aE,aF,aG,aH,aJ,aK,aL,aM,aN,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,bz,bA,bB,bC,bD,bE,bF,bG,bH,bJ,bK,bL,bM,bN,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,ca,cb,cc,cd,ce,cf,cg,ch,ci,cj,ck,cl,cn,co,cp,cq,cr,cs,ct;
a=y19^y5;b=y21^y24;c=y1^a;d=b^c;e=y18^y22;f=y23^d;g=y5^e;h=y22^y15;i=y22^a;a=y7^b;b=y15^e;j=y18^y19;k=y21^g;l=y23^a;n=y18^f;o=f^h;p=y18^d;q=d^h;h=y21^i;r=f^b;s=d^b;t=y22&y23;u=j&g;g=(y21^1)&(y22^1);v=j&k;j=(y7^1)&(l^1);k=n&o;w=(y7^1)&a;x=(p^1)&q;z=(y19^1)&i;A=(y19^1)&h;h=(f^1)&r;B=d&s;C=a^t;D=p^t;E=q^t;F=d^t;G=s^t;H=y20^y2;J=y16^H;H=y22^t;K=e^y8;L=y21^y24;M=t^y15;N=y23^J;P=J^L;J=j^K;j=y18^y20;Q=j^u;R=r^k;S=R^P;R=l^H;T=o^H;U=r^M;V=w^K;w=b^y5;b=w^y19;w=b^x;b=w^N;w=y19^y20;W=w^z;X=o^h;Y=X^P;X=r^H;H=o^M;M=i^y15;Z=M^B;M=Z^N;N=(y7^1)&(C^1);C=D&E;D=y23&(g^1);E=y5&J;Z=Q&(S^1);aa=(y7^1)&(R^1);R=(T^1)&U;ab=y5&V;ac=b&Q;ad=(F^1)&G;G=W&Y;ae=(X^1)&(H^1);H=W&(M^1);af=K^N;ag=K^c;c=e^af;ah=w^u;ai=a^D;a=p^D;p=K^aa;K=e^p;aj=af^y5;ak=p^y5;al=ag^y18;an=W^y19;ao=d^D;d=D^g;ap=P^y18;P=t^ap;aq=y22^C;ar=y22^ad;as=y21^D;at=y21^d;au=y23^P;av=y1^P;aw=b^x;b=aw^aq;aw=q^as;ax=S^y22;S=ax^k;ax=S^R;az=l^d;aA=n^d;n=o^at;o=aq^au;aB=R^av;aC=M^B;M=aC^ar;aC=s^as;as=Y^y22;Y=as^h;as=Y^ae;Y=f^d;d=r^at;at=ar^au;ar=ae^av;av=y5&(af^1);af=ag&(c^1);aD=ah&b;b=(y7^1)&ai;ai=(a^1)&(aw^1);
aE=y5&(p^1);p=(K^1)&(ag^1);aF=(ax^1)&ah;ah=(y7^1)&(az^1);az=aA&(n^1);aG=(y5^1)&aj;aj=Q&o;aH=(y5^1)&ak;ak=aB&Q;Q=(al^1)&(c^1);c=(an^1)&(M^1);M=ao&(aC^1);aB=(K^1)&al;K=(an^1)&as;an=(Y^1)&(d^1);as=W&(at^1);at=W&(ar^1);W=ag^y21;ar=w^v;aJ=j^v;j=al^y21;aK=w^A;w=y2^y16;aL=y20^w;aM=y15^aL;aN=y18^y21;aP=y5^aM;aQ=y23^g;aR=y24^D;aS=y19^aP;aT=y22^aN;aU=y6^y8;aV=y1^aR;aW=y8^aT;aX=y9^aU;aU=y22^aM;aY=aL^aN;aL=aQ^aR;aZ=aQ^aS;aQ=y5^y6;ba=y5^aW;bb=y1^aX;bc=y1^aZ;bd=u^aS;aS=y21^y22;be=ai^aL;bf=az^aV;bg=z^aP;aP=M^aL;bh=an^aV;aV=av^aQ;bi=af^C;bj=bi^bb;bi=bj^bd;bj=b^aW;bk=y8^b;bl=ai^aT;bn=bl^aZ;bo=aU^be;bp=aE^aQ;bq=p^R;br=bq^aX;bq=br^bd;br=ah^aW;aW=y8^ah;bs=az^aT;aT=bs^bc;bt=aU^bf;bu=b^ba;bv=aY^be;be=ah^ba;ba=aY^bf;bf=Q^ad;bw=bf^bb;bb=bw^bg;bf=y6^av;bw=y20^A;bx=M^aZ;aZ=bx^aS;bx=aU^aP;bz=y6^aE;bA=aB^ae;bB=bA^aX;bA=bB^bg;bg=an^bc;bc=bg^aS;aS=aU^bh;aU=aY^aP;aP=aY^bh;bg=aV&bi;aV=y5&(bj^1);bh=W&(bk^1);bj=ar&(bn^1);bn=ar&(bo^1);bo=bp&bq;bp=y5&(br^1);br=(aW^1)&(W^1);bB=aT&ar;aT=(bt^1)&ar;ar=(y5^1)&bu;bt=aJ&bv;bu=(y5^1)&be;be=(ba^1)&aJ;aJ=(bb^1)&bf;ba=(j^1)&(bk^1);
bf=(bw^1)&aZ;aZ=(bw^1)&(bx^1);bk=bz&(bA^1);bz=(aW^1)&j;aW=(bw^1)&(bc^1);bC=(bw^1)&(aS^1);aS=aK&(aU^1);bw=aK&aP;aK=aQ^aV;aP=aQ^bp;bD=aK^y5;bE=aP^y5;bF=u^v;bG=z^A;bH=bi^af;bi=bH^C;bJ=bi^bh;bK=bJ^ai;bJ=bK^bF;bK=bq^p;bq=bK^R;bK=bq^br;bL=bK^az;bK=bL^bF;bF=bb^Q;bb=bF^ad;bF=bb^ba;bL=bF^M;bF=bL^bG;bL=bA^aB;bA=bL^ae;bL=bA^bz;bM=bL^an;bL=bM^bG;bG=aK&bJ;bJ=aP&bK;bM=(bF^1)&bD;bF=bE&(bL^1);bL=y6^y24;bN=y20^y2;bP=y16^bN;bN=y21^bL;bQ=y7^bN;bR=D^bP;bS=y5^y19;bT=y23^g;bU=y6^y21;bV=t^y22;bW=D^bQ;bX=y1^y15;bY=v^bR;bZ=u^bP;ca=y22^bN;bN=A^bR;bR=z^bP;bP=bL^bS;cb=t^y23;cc=t^bQ;cd=y1^aG;ce=y1^ar;cf=y15^E;cg=y15^bp;ch=aV^bX;ci=ai^bY;cj=y5^bU;ck=y23^bQ;cl=az^bT;cn=ab^bX;bX=y19^y18;co=aH^cb;cb=bu^ca;cp=y18^bN;cq=an^bT;cr=bL^bR;cs=bT^bW;bT=bU^bR;bR=bV^cd;bU=bV^ck;bV=bY^cl;bY=bZ^bP;cd=bZ^cj;bZ=ca^ce;ca=bP^cp;bP=bX^bT;bT=y20^aD;aD=bg^cc;bg=y20^bj;bj=bG^bW;bG=y20^bn;bn=bL^ch;bX=bn^ci;bn=y20^Z;Z=k^cf;ce=Z^cd;Z=y20^aF;aF=bo^bU;bo=y20^bB;bB=bJ^cs;bJ=y20^aT;aT=bL^cg;bL=aT^bV;cl=y20^ac;ac=x^cn;cp=ac^cd;ac=y20^aj;aj=C^bR;cd=aj^bY;aj=y20^bt;bt=bS^ci;ci=bt^bZ;bt=y20^ak;ak=R^co;
ct=ak^bY;ak=y20^be;be=bS^cb;bS=be^bV;be=y20^c;c=aJ^cc;aJ=y20^bf;bf=bM^bW;bM=y20^aZ;aZ=M^ch;bV=aZ^ca;aZ=y20^G;G=h^cf;bY=G^bP;cf=y20^K;K=bk^bU;bk=y20^aW;aW=bF^cs;bF=y20^bC;bC=cg^cq;cg=bC^ca;bC=y20^H;H=B^cn;ca=H^bP;ch=y20^as;as=ad^cr;cn=as^bR;as=y20^aS;aS=M^bN;bR=aS^bZ;aS=y20^at;at=ae^co;bZ=at^cr;at=y20^bw;bw=bN^cb;bN=bw^cq;bw=((bT|aD))^1;aD=(((bg^1)|(bj^1)))^1;bg=((bG|bX))^1;bj=(((bn^1)|ce))^1;bn=((Z|aF))^1;Z=(((bo^1)|bB))^1;aF=((bJ|(bL^1)))^1;bo=(((cl^1)|cp))^1;bB=((ac|(cd^1)))^1;ac=(((aj^1)|(ci^1)))^1;aj=((bt|ct))^1;bt=(((ak^1)|(bS^1)))^1;ak=((be|c))^1;c=(((aJ^1)|(bf^1)))^1;aJ=((bM|(bV^1)))^1;be=(((aZ^1)|(bY^1)))^1;aZ=((cf|K))^1;K=(((bk^1)|aW))^1;aW=((bF|cg))^1;bf=(((bC^1)|(ca^1)))^1;bk=((ch|(cn^1)))^1;bC=(((as^1)|(bR^1)))^1;as=((aS|bZ))^1;aS=(((at^1)|(bN^1)))^1;m=0u;if(bw){S3B_CAP_C2();at=av^af;bw=aX^y14;bF=bw^y18;bw=bF^y21;bF=bw^at;bw=j^y6;bG=bw^y9;bw=bG^at;at=(bF^1)&bw;bF=X^y14;bG=bF^y23;bF=bG^at;if(!bF){S3B_CAP_C3();at=y22^t;bF=L^y11;bG=bF^at;bF=bw^y18;bw=bF^y21;bF=bw^y24;bw=bF^at;at=bG&(bw^1);bw=P^y5;bF=bw^y11;bw=bF^y12;bF=bw^y15;bw=bF^y20;bF=bw^at;bw=bF^C;bF=y2&bw;bw=bH^y2;bH=bw^y8;bw=bH^y9;bH=bw^y18;bw=bH^y21;bH=bw^av;bw=bH^bF;if(bw){S3B_CAP_C4();bw=bG^y12;bF=bw^y16;
bw=bF^y19;bF=bw^at;bw=y15^y16;bG=bw^C;bw=bF&bG;bF=bH^y11;bG=bF^y12;bF=bG^y16;bG=bF^y17;bF=bG^y19;bG=bF^y21;bF=bG^y23;bG=bF^at;at=bG^bw;if(at){S3B_CAP_C5();at=F^y17;bF=at^y22;at=y16^y17;bG=at^bw;at=(bF^1)&bG;bw=y17^at;if(!bw)m=m|1u;}}}}if(aD){S3B_CAP_C2();at=aV^bh;aD=aX^y14;bw=aD^y18;aD=bw^y21;bw=aD^at;aD=al^y6;bF=aD^y9;aD=bF^at;at=bw&(aD^1);bw=a^y14;bF=bw^y15;bw=bF^at;if(bw){S3B_CAP_C3();at=aR^y11;bw=at^y22;at=aD^y18;aD=at^y22;at=aD^y24;aD=at^D;at=(bw^1)&(aD^1);aD=ap^y5;bF=aD^y11;aD=bF^y12;bF=aD^y15;aD=bF^y20;bF=aD^D;aD=bF^at;bF=aD^ai;aD=y2&(bF^1);bF=S^y2;bG=bF^y6;bF=bG^y21;bG=bF^y23;bF=bG^v;bG=bF^aV;bF=bG^ai;bG=bF^aD;if(!bG){S3B_CAP_C4();aD=bw^y12;bw=aD^y16;aD=bw^y19;bw=aD^at;aD=y15^y16;bG=aD^ai;aD=(bw^1)&bG;bw=bF^y11;bF=bw^y12;bw=bF^y16;bF=bw^y17;bw=bF^y19;bF=bw^y22;bw=bF^y23;bF=bw^g;bw=bF^at;at=bw^aD;if(!at){S3B_CAP_C5();at=aw^y15;bw=at^y17;at=y16^y17;bF=at^aD;at=bw&bF;aD=y17^at;if(!aD)m=m|2u;}}}}if(bg){S3B_CAP_C2();at=bX^y9;aD=at^y18;at=aD^y21;aD=at^b;at=aD^aV;aD=at^bh;at=aK&(aD^1);aD=bW^at;if(aD){S3B_CAP_C3();at=y6^y9;aD=b^aV;aK=bh^at;at=aD^aK;
aD=aN^y14;aK=aD^at;aD=i^y1;bg=aD^at;at=aK&(bg^1);aD=a^y14;aK=aD^y15;aD=aK^at;if(aD){S3B_CAP_C4();at=aR^y11;aD=at^y22;at=bg^y18;bg=at^y22;at=bg^y24;bg=at^D;at=(aD^1)&(bg^1);bg=y1^y2;bw=aM^y1;bF=bw^y11;bw=bF^y12;bF=bw^y19;bw=bF^y20;bF=bw^ai;bw=bF^at;bF=bg&(bw^1);bg=bX^y2;bw=bg^bF;if(!bw){S3B_CAP_C5();bg=aK^y14;aK=bg^y16;bg=aK^ai;aK=aD^y12;aD=aK^y16;aK=aD^y19;aD=aK^at;at=(bg^1)&aD;aK=aD^y6;aD=aK^y15;aK=aD^y16;aD=aK^y17;aK=aD^y20;aD=aK^y23;aK=aD^g;aD=aK^v;v=aD^aV;aD=v^ai;v=aD^at;if(v){S3B_CAP_C6();v=aw^y15;aD=v^y17;v=y16^y17;aK=v^at;v=aD&aK;at=y17^v;if(!at)m=m|4u;}}}}}if(bj){S3B_CAP_C2();v=J^e;at=ag&(v^1);v=aQ^E;aD=bq^y18;aK=aD^y19;aD=aK^at;aK=aD^k;aD=v&(aK^1);v=ck^aD;if(!v){S3B_CAP_C3();v=E^at;at=aX^y14;aD=at^y18;at=aD^y21;aD=at^v;at=j^y6;aK=at^y9;at=aK^v;v=aD&at;aD=r^y14;r=aD^y22;aD=r^v;if(!aD){S3B_CAP_C4();r=l^y7;v=r^y11;r=v^y22;aD=at^y18;at=aD^y21;aD=at^y22;at=aD^y23;aD=at^y24;at=(r^1)&aD;aD=y1^y2;aK=v^y2;v=aK^y5;aK=v^y12;v=aK^y15;aK=v^y16;v=aK^y18;aK=v^at;v=aK^k;aK=aD&(v^1);v=ce^y2;aD=v^aK;if(!aD){S3B_CAP_C5();aD=r^y12;r=aD^y16;aD=r^y19;
r=aD^at;aD=y15^y16;aK=aD^k;k=r&aK;r=v^y1;v=r^y11;r=v^y12;v=r^y16;r=v^y17;v=r^y19;r=v^y21;v=r^y22;r=v^y23;v=r^at;r=v^k;if(r){S3B_CAP_C6();r=y16^y17;v=r^k;k=f^y17;f=k^y22;k=v&f;f=y17^k;if(!f)m=m|8u;}}}}}if(bn){S3B_CAP_C2();f=aE^p;k=aX^y14;r=k^y18;k=r^y21;r=k^f;k=j^y6;v=k^y9;k=v^f;f=(r^1)&(k^1);r=U^y14;v=r^y15;r=v^f;if(!r){S3B_CAP_C3();f=l^y7;r=f^y11;f=r^t;r=k^y18;k=r^y21;r=k^y23;k=r^y24;r=k^t;k=f&r;r=y1^y2;v=o^y5;at=v^y11;v=at^y12;at=v^y15;v=at^y20;at=v^C;v=at^k;at=v^R;v=r&(at^1);r=bd^y2;at=r^y6;r=at^y18;at=r^y21;r=at^aE;at=r^R;r=at^v;if(r){S3B_CAP_C4();r=y15^y16;v=r^R;r=f^y12;f=r^y16;r=f^y19;f=r^k;r=v&f;f=at^y1;v=f^y11;f=v^y12;v=f^y16;f=v^y17;v=f^y19;f=v^y21;v=f^y23;f=v^k;k=f^r;if(k){S3B_CAP_C5();f=y16^y17;k=f^r;f=T^y15;r=f^y17;f=k&r;k=y17^f;if(!k)m=m|16u;}}}}if(Z){S3B_CAP_C2();f=bp^br;k=aX^y14;r=k^y18;k=r^y21;r=k^f;k=al^y6;v=k^y9;k=v^f;f=r&k;r=aA^y14;v=r^y15;r=v^f;if(!r){S3B_CAP_C3();f=k^y18;k=f^y22;f=k^y23;k=f^y24;f=k^g;k=f^D;f=aL^y11;r=f^y22;f=(k^1)&r;k=y1^y2;v=bv^y5;Z=v^y11;v=Z^y12;Z=v^y15;v=Z^y20;Z=v^ai;v=Z^f;Z=v^az;v=k&(Z^1);k=bK^y2;Z=k^y8;
k=Z^y9;Z=k^y18;k=Z^y21;Z=k^bp;k=Z^br;Z=k^v;if(!Z){S3B_CAP_C4();v=y15^y16;Z=v^az;v=r^y12;r=v^y16;v=r^y19;r=v^f;v=Z&r;r=k^y1;k=r^y11;r=k^y12;k=r^y16;r=k^y17;k=r^y19;r=k^y22;k=r^y23;r=k^g;k=r^f;f=k^v;if(!f){S3B_CAP_C5();f=y16^y17;k=f^v;f=n^y15;r=f^y17;f=k&r;k=y17^f;if(!k)m=m|32u;}}}}if(aF){S3B_CAP_C2();f=bL^y9;k=f^y18;f=k^y21;k=f^ah;f=k^bp;k=f^br;f=aP&k;k=cs^f;if(!k){S3B_CAP_C3();f=y9^ah;k=br^f;f=bE^y14;r=f^y18;f=r^y21;r=f^k;f=i^y1;i=f^y6;f=i^bp;i=f^k;f=r&i;k=aA^y14;r=k^y15;k=r^f;if(!k){S3B_CAP_C4();f=i^y18;i=f^y22;f=i^y23;i=f^y24;f=i^g;i=f^D;f=aL^y11;k=f^y22;f=(i^1)&k;i=aM^y1;v=i^y11;i=v^y12;v=i^y19;i=v^y20;v=i^az;i=v^f;v=y2&i;i=bL^y2;Z=i^v;if(Z){S3B_CAP_C5();v=r^y14;r=v^y16;v=r^az;r=k^y12;k=r^y16;r=k^y19;k=r^f;r=v&(k^1);k=i^y11;i=k^y12;k=i^y16;i=k^y17;k=i^y19;i=k^y22;k=i^y23;i=k^g;k=i^f;f=k^r;if(!f){S3B_CAP_C6();f=y16^y17;i=f^r;f=n^y15;k=f^y17;f=i&k;i=y17^f;if(!i)m=m|64u;}}}}}if(bo){S3B_CAP_C2();f=V^e;i=(f^1)&(ag^1);f=aQ^ab;k=bi^y18;r=k^y19;k=r^i;r=k^x;k=f&(r^1);f=bQ^k;if(f){S3B_CAP_C3();f=ab^i;i=aX^y14;k=i^y18;i=k^y21;k=i^f;i=j^y6;r=i^y9;i=r^f;
f=k&(i^1);k=s^y14;r=k^y22;k=r^f;if(k){S3B_CAP_C4();f=i^y18;i=f^y21;f=i^y22;i=f^y24;f=L^y11;k=f^y22;f=i&k;i=ap^y5;r=i^y11;i=r^y12;r=i^y15;i=r^y20;r=i^f;i=r^x;r=y2&(i^1);i=cp^y2;v=i^r;if(!v){S3B_CAP_C5();r=y15^y16;v=r^x;r=k^y12;k=r^y16;r=k^y19;k=r^f;r=v&(k^1);k=i^y11;i=k^y12;k=i^y16;i=k^y17;k=i^y19;i=k^y21;k=i^y22;i=k^y23;k=i^f;f=k^r;if(f){S3B_CAP_C6();f=y16^y17;i=f^r;f=q^y15;k=f^y17;f=i&k;i=y17^f;if(!i)m=m|128u;}}}}}if(bB){S3B_CAP_C2();f=y6^aG;i=cd^y5;k=i^y9;i=k^y18;k=i^y21;i=k^N;k=i^af;i=k^aG;k=(f^1)&i;i=cc^k;if(!i){S3B_CAP_C3();i=y9^N;k=af^i;i=cj^y14;r=i^y18;i=r^aG;r=i^k;i=f^y1;f=i^y19;i=f^y21;f=i^y22;i=f^k;f=r&(i^1);k=X^y14;r=k^y23;k=r^f;if(k){S3B_CAP_C4();f=y22^t;k=L^y11;r=k^f;k=i^y18;i=k^y21;k=i^y24;i=k^f;f=r&i;i=y1^y2;k=aq^y11;v=k^y12;k=v^y16;v=k^y18;k=v^y19;v=k^f;k=v^i;v=i&(k^1);i=cd^y2;k=i^v;if(!k){S3B_CAP_C5();i=r^y12;k=i^y16;r=k^y19;k=r^f;r=F^y16;v=r^y22;r=v^C;x=k&r;k=i^y5;i=k^y6;k=i^y17;i=k^y20;k=i^y23;i=k^u;k=i^C;i=k^aG;k=i^f;f=k^x;if(f){S3B_CAP_C6();f=y16^y17;i=x^f;k=v^f;f=i&k;i=y17^f;if(!i)m=m|256u;}}}}}if(ac){S3B_CAP_C2();
f=y6^ar;i=ci^y5;k=i^y9;i=k^y18;k=i^y21;i=k^b;k=i^bh;i=k^ar;k=(f^1)&(i^1);i=bW^k;if(i){S3B_CAP_C3();i=y9^b;k=bh^i;i=cj^y14;r=i^y18;i=r^ar;r=i^k;i=f^y1;f=i^y19;i=f^y22;f=i^k;i=(r^1)&f;k=a^y14;a=k^y15;k=a^i;if(!k){S3B_CAP_C4();a=aR^y11;i=a^y22;a=f^y18;f=a^y22;a=f^y24;f=a^D;a=(i^1)&f;f=y1^y2;k=bl^y11;r=k^y12;k=r^y16;r=k^y19;k=r^a;r=k^f;k=f&(r^1);f=ci^y2;r=f^k;if(!r){S3B_CAP_C5();k=i^y12;i=k^y16;k=i^y19;i=k^a;k=aw^y15;r=k^y16;u=r^ai;r=(i^1)&(u^1);i=f^y1;f=i^y11;i=f^y12;f=i^y16;i=f^y17;f=i^y19;i=f^y22;f=i^y23;i=f^g;f=i^a;a=f^r;if(a){S3B_CAP_C6();a=k^y17;f=y16^y17;i=f^r;f=i&(a^1);a=y17^f;if(!a)m=m|512u;}}}}}if(aj){S3B_CAP_C2();a=y6^aH;f=ct^y5;i=f^y9;f=i^y18;i=f^y21;f=i^aa;i=f^p;f=i^aH;i=(a^1)&(f^1);f=bU^i;if(!f){S3B_CAP_C3();f=y9^aa;i=p^f;f=cj^y14;k=f^y18;f=k^aH;k=f^i;f=a^y1;a=f^y19;f=a^y21;a=f^y22;f=a^i;a=k&f;i=U^y14;k=i^y15;i=k^a;if(i){S3B_CAP_C4();a=l^y7;i=a^y11;a=i^t;i=f^y18;f=i^y21;i=f^y23;f=i^y24;i=f^t;f=a&(i^1);i=ax^y5;k=i^y11;i=k^y12;k=i^y15;i=k^y20;k=i^y22;i=k^y23;k=i^f;i=y2&(k^1);k=ct^y2;p=k^i;if(p){S3B_CAP_C5();i=T^y15;p=i^y16;r=p^R;
p=a^y12;a=p^y16;p=a^y19;a=p^f;p=(r^1)&a;a=k^y11;k=a^y12;a=k^y16;k=a^y17;a=k^y19;k=a^y21;a=k^y23;k=a^f;a=k^p;if(!a){S3B_CAP_C6();a=i^y17;f=y16^y17;i=f^p;f=i&(a^1);a=y17^f;if(!a)m=m|4096u;}}}}}if(bt){S3B_CAP_C2();a=y6^bu;f=bS^y5;i=f^y9;f=i^y18;i=f^y21;f=i^ah;i=f^br;f=i^bu;i=(a^1)&(f^1);f=cs^i;if(!f){S3B_CAP_C3();f=y9^ah;i=br^f;f=cj^y14;k=f^y18;f=k^bu;k=f^i;f=a^y1;a=f^y19;f=a^y22;a=f^i;f=(k^1)&(a^1);i=aA^y14;k=i^y15;i=k^f;if(i){S3B_CAP_C4();f=a^y18;a=f^y22;f=a^y23;a=f^y24;f=a^g;a=f^D;f=aL^y11;i=f^y22;f=a&i;a=n^y15;k=a^y16;n=k^az;k=i^y12;i=k^y16;k=i^y19;i=k^f;k=(n^1)&i;i=bS^y2;n=i^y11;p=n^y12;n=p^y16;p=n^y17;n=p^y19;p=n^y22;n=p^y23;p=n^g;n=p^f;p=n^k;if(p){S3B_CAP_C5();n=bs^y1;p=n^y2;n=p^y11;p=n^y12;n=p^y16;p=n^y19;n=p^f;f=y2&(n^1);n=i^f;if(!n){S3B_CAP_C6();f=a^y17;a=y16^y17;i=a^k;a=i&(f^1);f=y17^a;if(!f)m=m|8192u;}}}}}if(ak){S3B_CAP_C2();a=y5^av;f=Q^a;a=aX^y14;i=a^y18;a=i^y21;i=a^f;a=W^y6;k=a^y9;a=k^f;f=i&a;i=T^y14;k=i^y23;i=k^f;if(i){S3B_CAP_C3();f=y22^t;i=L^y11;k=i^f;i=a^y18;a=i^y21;i=a^y24;a=i^f;f=k&a;a=P^y5;i=a^y11;a=i^y12;i=a^y15;
a=i^y20;i=a^f;a=i^ad;k=y2&(a^1);a=ca^y2;n=a^y19;a=n^av;n=a^ab;a=n^ad;n=a^k;k=n^B;if(k){S3B_CAP_C4();k=y15^y16;n=k^ad;k=i^y2;i=k^y5;k=i^y15;i=k^y19;k=i^y22;i=n&k;k=a^y11;a=k^y12;k=a^y16;a=k^y17;k=a^y18;a=k^y19;k=a^y21;a=k^y23;k=a^f;a=k^i;f=a^B;if(f){S3B_CAP_C5();a=y16^y17;f=a^i;a=U^y17;i=a^y23;a=f&(i^1);f=y17^a;if(f)m=m|65536u;}}}}if(c){S3B_CAP_C2();a=y5^aV;c=ba^a;a=aX^y14;f=a^y18;a=f^y21;f=a^c;a=ag^y6;i=a^y9;a=i^c;c=(f^1)&(a^1);f=ao^y14;i=f^y15;f=i^c;if(!f){S3B_CAP_C3();c=aR^y11;f=c^y22;c=a^y18;a=c^y22;c=a^y24;a=c^D;c=(f^1)&a;a=ap^y5;i=a^y11;a=i^y12;i=a^y15;a=i^y20;i=a^D;a=i^c;i=a^M;a=y2&i;i=bV^y2;k=i^y5;i=k^y19;k=i^y21;i=k^y24;k=i^D;i=k^a;if(!i){S3B_CAP_C4();a=y15^y16;i=a^M;a=f^y12;f=a^y16;a=f^y18;f=a^y19;a=f^c;f=i&(a^1);a=k^y11;i=a^y12;a=i^y16;i=a^y17;a=i^y18;i=a^y19;a=i^y22;i=a^y23;a=i^g;i=a^c;a=i^f;if(!a){S3B_CAP_C5();a=y16^y17;c=a^f;a=aC^y15;f=a^y17;a=c&f;c=y17^a;if(c)m=m|131072u;}}}}if(aJ){S3B_CAP_C2();a=bR^y9;c=a^y15;a=c^y19;c=a^y22;a=c^b;c=a^ar;a=c^ba;c=(a^1)&bD;a=bW^c;if(a){S3B_CAP_C3();a=y9^b;c=aV^ba;f=a^c;a=cj^y14;c=a^y18;
a=c^f;c=ag^y5;i=c^y6;c=i^y8;i=c^f;c=(a^1)&(i^1);a=ao^y14;f=a^y15;a=f^c;if(!a){S3B_CAP_C4();a=aR^y11;c=a^y22;a=i^y18;i=a^y22;a=i^y24;i=a^D;a=(c^1)&i;i=y1^y2;k=S^y5;n=k^y11;k=n^y12;n=k^y20;k=n^y23;n=k^M;k=n^a;n=i&(k^1);i=bV^y2;k=i^n;if(k){S3B_CAP_C5();i=f^y14;f=i^y16;i=f^M;f=c^y12;c=f^y16;f=c^y18;c=f^y19;f=c^a;c=i&f;f=bx^y2;i=f^y5;f=i^y6;i=f^y11;f=i^y12;i=f^y16;f=i^y17;i=f^aV;f=i^A;i=f^a;a=i^c;if(!a){S3B_CAP_C6();a=y16^y17;f=a^c;a=aC^y15;c=a^y17;a=f&c;c=y17^a;if(c)m=m|262144u;}}}}}if(be){S3B_CAP_C2();a=J^e;c=(al^1)&(a^1);a=bA^y19;f=a^c;a=f^h;f=y6^E;i=(a^1)&f;a=ck^i;if(!a){S3B_CAP_C3();a=y5^E;f=c^a;a=aX^y14;c=a^y18;a=c^y21;c=a^f;a=W^y6;i=a^y9;a=i^f;f=(c^1)&a;c=T^y14;i=c^t;c=i^f;if(c){S3B_CAP_C4();c=l^y7;f=c^y11;c=f^y22;i=a^y18;a=i^y21;i=a^y22;a=i^y23;i=a^y24;a=(c^1)&(i^1);i=y1^y2;k=f^y2;f=k^y5;k=f^y12;f=k^y15;k=f^y16;f=k^y18;k=f^a;f=k^h;k=i&f;f=bY^y2;i=f^k;if(i){S3B_CAP_C5();f=y15^y16;i=f^h;f=c^y12;c=f^y16;f=c^y18;c=f^y19;f=c^a;c=i&f;f=G^y1;h=f^y6;f=h^y11;h=f^y12;f=h^y17;h=f^y20;f=h^y22;h=f^y23;f=h^z;h=f^a;a=h^c;if(!a){S3B_CAP_C6();a=y16^y17;f=a^c;
a=U^y17;c=a^t;a=f&c;c=y17^a;if(c)m=m|524288u;}}}}}if(aZ){S3B_CAP_C2();a=y5^aE;c=aB^a;a=aX^y14;f=a^y18;a=f^y21;f=a^c;a=W^y6;h=a^y9;a=h^c;c=f&(a^1);f=T^y14;h=f^y22;f=h^c;if(f){S3B_CAP_C3();c=l^y7;f=c^y11;c=f^t;f=a^y18;a=f^y21;f=a^y23;a=f^y24;f=a^t;a=c&(f^1);f=y1^y2;h=o^y5;i=h^y11;h=i^y12;i=h^y15;h=i^y20;i=h^C;h=i^a;i=h^ae;h=f&i;f=bP^y2;i=f^y15;f=i^y19;i=f^aE;f=i^ae;i=f^h;if(i){S3B_CAP_C4();h=y15^y16;i=h^ae;h=c^y12;c=h^y16;h=c^y18;c=h^y19;h=c^a;c=i&h;h=f^y1;f=h^y11;h=f^y12;f=h^y16;h=f^y17;f=h^y18;h=f^y19;f=h^y21;h=f^y23;f=h^a;a=f^c;if(a){S3B_CAP_C5();a=y16^y17;f=a^c;a=U^y17;c=a^y22;a=f&c;c=y17^a;if(c)m=m|1048576u;}}}}if(K){S3B_CAP_C2();a=y5^bp;c=bz^a;a=aX^y14;f=a^y18;a=f^y21;f=a^c;a=ag^y6;h=a^y9;a=h^c;c=(f^1)&a;f=Y^y14;h=f^y15;f=h^c;if(f){S3B_CAP_C3();c=a^y18;a=c^y22;c=a^y23;a=c^y24;c=a^g;a=c^D;c=aL^y11;f=c^y22;c=a&f;a=y1^y2;h=bv^y5;i=h^y11;h=i^y12;i=h^y15;h=i^y20;i=h^ai;h=i^c;i=h^an;h=a&i;a=aY^y2;i=a^y6;a=i^y15;i=a^bp;a=i^A;i=a^an;a=i^h;if(!a){S3B_CAP_C4();a=y15^y16;h=a^an;a=f^y12;f=a^y16;a=f^y18;f=a^y19;a=f^c;f=h&a;a=bc^y2;h=a^y5;a=h^y6;h=a^y11;
a=h^y12;h=a^y16;a=h^y17;h=a^bp;a=h^A;h=a^c;a=h^f;if(!a){S3B_CAP_C5();a=y16^y17;c=a^f;a=d^y15;f=a^y17;a=c&f;c=y17^a;if(c)m=m|2097152u;}}}}if(aW){S3B_CAP_C2();a=bN^y9;c=a^y15;a=c^y19;c=a^y22;a=c^ah;c=a^bu;a=c^bz;c=bE&a;a=cs^c;if(!a){S3B_CAP_C3();a=y9^y18;c=ah^bz;f=a^c;a=cj^y14;c=a^bp;a=c^f;c=bE^y1;h=c^y19;c=h^y22;h=c^f;c=(a^1)&h;a=Y^y14;f=a^y15;a=f^c;if(a){S3B_CAP_C4();a=h^y18;c=a^y22;a=c^y23;c=a^y24;a=c^g;c=a^D;a=aL^y11;h=a^y22;a=c&h;c=f^y14;f=c^y16;c=f^an;f=h^y12;h=f^y16;f=h^y18;h=f^y19;f=h^a;h=(c^1)&(f^1);c=aT^y5;f=c^y11;c=f^y12;f=c^y17;c=f^y20;f=c^y22;c=f^D;f=c^A;c=f^an;f=c^a;c=f^h;if(c){S3B_CAP_C5();c=S^y5;f=c^y11;c=f^y12;f=c^y20;c=f^y23;f=c^an;c=f^a;a=y2&c;c=cg^y2;f=c^a;if(!f){S3B_CAP_C6();a=y16^y17;c=a^h;a=d^y15;f=a^y17;a=c&f;c=y17^a;if(c)m=m|4194304u;}}}}}if(bf){S3B_CAP_C2();a=V^e;c=(a^1)&al;a=y6^ab;e=bb^y19;f=e^c;e=f^B;f=a&(e^1);a=bQ^f;if(a){S3B_CAP_C3();a=y5^ab;e=c^a;a=aX^y14;c=a^y18;a=c^y21;c=a^e;a=W^y6;f=a^y9;a=f^e;e=(c^1)&(a^1);c=q^y14;f=c^y22;c=f^e;if(!c){S3B_CAP_C4();c=a^y18;a=c^y21;c=a^y22;a=c^y24;c=L^y11;e=c^y22;c=(a^1)&e;a=ap^y5;
e=a^y11;a=e^y12;e=a^y15;a=e^y20;e=a^c;a=e^B;f=y2&a;a=ca^y2;h=a^f;if(h){S3B_CAP_C5();a=y15^y16;f=a^B;a=e^y2;e=a^y5;a=e^y15;e=a^y19;a=e^y22;e=f&(a^1);a=H^y6;f=a^y11;a=f^y12;f=a^y17;a=f^y20;f=a^y22;a=f^y23;f=a^z;a=f^c;c=a^e;if(!c){S3B_CAP_C6();a=y16^y17;c=a^e;a=s^y15;e=a^y17;a=c&e;c=y17^a;if(c)m=m|8388608u;}}}}}if(bk){S3B_CAP_C2();a=aQ^aG;c=cn^y9;e=c^y18;c=e^y21;e=c^N;c=e^aG;e=c^Q;c=a&e;a=cc^c;if(!a){S3B_CAP_C3();a=y6^y9;c=N^aG;e=Q^a;a=c^e;c=aN^y14;e=c^a;c=W^y8;f=c^a;a=e&f;c=T^y14;e=c^y23;c=e^a;if(!c){S3B_CAP_C4();a=y22^t;c=L^y11;e=c^a;c=f^y18;f=c^y21;c=f^y24;f=c^a;a=e&f;c=y1^y2;f=w^y1;h=f^y11;f=h^y12;h=f^y19;f=h^y22;h=f^ad;f=h^a;h=c&f;c=cn^y2;f=c^h;if(!f){S3B_CAP_C5();c=U^y16;f=c^y23;c=f^ad;h=e^y12;e=h^y16;h=e^y18;e=h^y19;h=e^a;a=c&h;c=h^y6;e=c^y16;c=e^y17;e=c^y20;c=e^y23;e=c^aG;c=e^z;e=c^ad;c=e^a;if(c){S3B_CAP_C6();c=y16^y17;e=a^c;a=f^c;c=e&a;a=y17^c;if(a)m=m|16777216u;}}}}}if(bC){S3B_CAP_C2();a=aQ^ar;c=bR^y9;e=c^y18;c=e^y21;e=c^b;c=e^ar;e=c^ba;c=a&(e^1);a=bW^c;if(a){S3B_CAP_C3();a=y6^y9;c=b^ar;b=ba^a;a=c^b;b=aN^y14;c=b^a;b=ag^y8;e=b^a;a=(c^1)&(e^1);
b=ao^y14;c=b^y15;b=c^a;if(b){S3B_CAP_C4();a=aR^y11;b=a^y22;a=e^y18;c=a^y22;a=c^y24;c=a^D;a=(b^1)&c;c=y1^y2;e=j^y2;f=e^y5;e=f^y8;f=e^y11;e=f^y12;f=e^y16;e=f^M;f=e^a;e=c&f;c=bR^y2;f=c^e;if(!f){S3B_CAP_C5();c=aC^y15;e=c^y16;f=e^M;e=b^y12;b=e^y16;e=b^y18;b=e^y19;e=b^a;b=(f^1)&(e^1);e=aU^y2;f=e^y6;e=f^y11;f=e^y12;e=f^y16;f=e^y17;e=f^y19;f=e^ar;e=f^A;f=e^a;a=f^b;if(a){S3B_CAP_C6();a=c^y17;c=y16^y17;e=c^b;b=e&(a^1);a=y17^b;if(a)m=m|33554432u;}}}}}if(as){S3B_CAP_C2();a=aQ^aH;b=au^y6;c=b^y9;b=c^aa;c=b^z;b=c^aB;c=b^ae;b=a&(c^1);a=bU^b;if(!a){S3B_CAP_C3();a=y6^y9;b=aa^aH;c=aB^a;a=b^c;b=aN^y14;c=b^a;b=W^y8;e=b^a;a=c&(e^1);b=T^y14;c=b^y22;b=c^a;if(!b){S3B_CAP_C4();a=l^y7;b=a^y11;a=b^t;b=e^y18;c=b^y21;b=c^y23;c=b^y24;b=c^t;c=a&(b^1);b=w^y1;e=b^y11;b=e^y12;e=b^y19;b=e^y22;e=b^ae;b=e^c;e=y2&b;b=bZ^y2;f=b^e;if(f){S3B_CAP_C5();b=U^y16;e=b^y22;b=e^ae;f=a^y12;a=f^y16;f=a^y18;a=f^y19;f=a^c;a=(b^1)&f;b=f^y6;c=b^y16;b=c^y17;c=b^y20;b=c^y23;c=b^aH;b=c^z;c=b^ae;b=c^a;if(!b){S3B_CAP_C6();b=y16^y17;c=a^b;a=e^b;b=c&(a^1);a=y17^b;if(a)m=m|268435456u;}}}}}if(aS){S3B_CAP_C2();
a=aQ^bu;b=bN^y9;c=b^y18;b=c^y21;c=b^ah;b=c^bu;c=b^bz;b=a&(c^1);a=cs^b;if(!a){S3B_CAP_C3();a=y6^y9;b=ah^bu;c=bz^a;a=b^c;b=aN^y14;c=b^a;b=ag^y8;e=b^a;a=(c^1)&e;b=Y^y14;c=b^y15;b=c^a;if(!b){S3B_CAP_C4();a=e^y18;b=a^y22;a=b^y23;b=a^y24;a=b^g;b=a^D;a=aL^y11;c=a^y22;a=b&c;b=j^y2;e=b^y5;b=e^y8;e=b^y11;b=e^y12;e=b^y16;b=e^an;e=b^a;b=y2&e;e=bN^y2;f=e^b;if(!f){S3B_CAP_C5();b=d^y15;d=b^y16;f=d^an;d=c^y12;c=d^y16;d=c^y18;c=d^y19;d=c^a;c=(f^1)&d;d=e^y11;e=d^y12;d=e^y16;e=d^y17;d=e^y18;e=d^y19;d=e^y22;e=d^y23;d=e^g;e=d^a;a=e^c;if(a){S3B_CAP_C6();a=b^y17;b=y16^y17;d=b^c;b=d&(a^1);a=y17^b;if(a)m=m|536870912u;}}}}}return m;}
static __attribute__((noinline)) u32 s15_yb_core_1(u32 y_hi) {
u8 y1=((y_hi>>1u)&1u),y2=((y_hi>>2u)&1u),y5=((y_hi>>5u)&1u),y6=((y_hi>>6u)&1u),y7=((y_hi>>7u)&1u),y8=((y_hi>>8u)&1u);u8 y9=((y_hi>>9u)&1u),y11=((y_hi>>11u)&1u),y12=((y_hi>>12u)&1u),y14=((y_hi>>14u)&1u),y15=((y_hi>>15u)&1u),y16=((y_hi>>16u)&1u);u8 y17=((y_hi>>17u)&1u),y18=((y_hi>>18u)&1u),y19=((y_hi>>19u)&1u),y20=((y_hi>>20u)&1u),y21=((y_hi>>21u)&1u),y22=((y_hi>>22u)&1u);u8 y23=((y_hi>>23u)&1u),y24=((y_hi>>24u)&1u);
u32 m;
u8 a,b,c,d,e,f,g,h,i,j,k,l,n,o,p,q,r,s,t,u,v,w,x,z,A,B,C,D,E,F,G,H,J,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,an,ao,ap,aq,ar,as,at,au,av,aw,ax,az,aA,aB,aC,aD,aE,aF,aG,aH,aJ,aK,aL,aM,aN,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,bz,bA,bB,bC,bD,bE,bF,bG,bH,bJ,bK,bL,bM,bN,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,ca,cb,cc,cd,ce,cf,cg,ch,ci,cj,ck,cl,cn,co,cp,cq,cr,cs,ct,cu,cv,cw,cx,cz,cA,cB;
a=y19^y5;b=y22^a;c=y18^y1;d=y15^b;e=y21^y24;f=y18^y5;g=y22^f;f=y1^d;h=y7^e;i=c^d;d=c^e;e=y18^y19;j=y1^a;k=y21^g;l=y21^i;n=y23^h;o=y23^d;p=a^c;a=y21^b;c=y21^f;q=y22&y23;r=e&g;g=j&i;i=(y21^1)&(y22^1);s=e&k;e=j&l;k=(y7^1)&(n^1);l=(y1^1)&o;t=(y7^1)&h;u=y1&(d^1);v=(y19^1)&b;b=p&(f^1);w=(y19^1)&a;x=p&(c^1);z=h^q;A=d^q;B=y20^y2;C=y16^y23;D=B^C;B=y8^y18;C=y22^q;E=y22^B;B=g^D;F=y1^b;G=D^F;D=k^E;F=y18^y20;H=F^r;J=j^l;j=J^B;J=n^C;K=o^C;L=t^E;M=u^B;N=y19^y20;P=N^v;Q=p^l;p=Q^G;Q=u^G;R=(y7^1)&(z^1);z=y1&(A^1);S=y23&(i^1);T=y5&(D^1);D=H&j;U=(y7^1)&(J^1);V=(y1^1)&(K^1);W=y5&(L^1);L=H&M;M=P&(p^1);X=P&Q;Q=E^R;Y=N^r;Z=h^S;h=d^S;d=E^U;E=Q^y5;aa=d^y5;ab=P^y19;ac=y24^q;ad=y15^y18;ae=y8^A;af=y15^y21;ag=y5^y19;ah=ac^af;af=ae^ag;ae=z^l;ag=z^ah;ai=y23^af;aj=V^ad;ak=i^S;al=ad^ae;ad=a^y1;a=ad^y8;ae=a^ac;an=y8^R;R=j^al;j=y8^U;U=y18^ai;ao=B^aj;ap=n^ak;aq=o^ak;o=B^ag;B=c^y2;c=B^y16;B=c^y20;c=B^g;B=c^V;c=B^ac;B=y22^af;ac=p^al;af=G^aj;aj=G^ag;G=p^y22;p=G^y23;G=p^l;p=G^V;G=p^ah;p=y5&Q;Q=(ae^1)&(an^1);ah=Y&R;R=(y7^1)&Z;Z=y1&h;ak=y5&d;d=(j^1)&U;al=Y&(ao^1);Y=(y7^1)&(ap^1);
ao=(y1^1)&(aq^1);ar=(y5^1)&(E^1);E=H&o;as=(y5^1)&(aa^1);aa=H&c;H=(B^1)&(an^1);an=(ab^1)&(ac^1);ac=(j^1)&ai;j=(ab^1)&(af^1);ab=P&aj;af=P&(G^1);P=N^s;at=F^s;F=N^w;N=y2^y16;au=y18^y21;av=y20^N;N=y5^y19;aw=y24^S;ax=y15^av;az=y23^i;aA=y8^y22;aB=y22^ax;aC=y1^N;aD=y6^y8;aE=y9^aD;aD=Z^az;aF=aw^aC;aG=y5^au;aH=y24^q;aJ=e^au;aK=ak^aE;aL=ao^aB;aM=x^aw;aN=aA^aF;aP=aB^aD;aB=y6^p;aQ=y18^aN;aR=y21^N;aS=z^ax;ax=R^aA;aT=y1^au;aU=y1^aH;aV=y23^aK;aW=y14^aK;aK=Y^aA;aA=ao^av;aX=av^aD;av=az^aL;aD=aE^aS;aE=y5^aB;aS=r^Q;aY=aS^g;aS=aY^au;aY=aS^N;aS=aY^aH;aY=aS^aD;aS=au^ax;aZ=y8^R;R=aC^aJ;ba=R^aP;bb=aw^aJ;bc=bb^aX;bd=d^au;be=bd^aW;bd=y18^d;bf=bd^aC;aC=bf^aH;aH=aC^aV;aC=au^aK;au=y8^Y;Y=az^aN;bd=aJ^av;bf=aF^aJ;bg=bf^aA;bh=aG^ax;ax=e^aw;bi=ax^aP;ax=aG^aK;aK=e^aF;aF=aK^aL;aK=v^H;bj=aK^b;aK=bj^aG;bj=aK^aU;aK=bj^aD;bj=y20^w;bk=x^aP;bl=bk^aR;bk=aM^aT;bn=bk^aX;aX=ac^aG;aG=aX^aW;aW=y19^ac;aX=aW^aU;aU=aX^aV;aV=az^aQ;az=x^aT;aW=az^av;av=aM^aR;aR=av^aA;av=y1^aM;aA=av^aP;av=y18^N;N=av^aL;av=N^aM;N=aE&(aY^1);aE=y5&aS;aL=aN&(aZ^1);aM=P&(ba^1);aP=P&(bc^1);aS=be&(aH^1);
aX=y5&aC;aC=(au^1)&Y;ba=P&bd;bd=P&(bg^1);P=(y5^1)&(bh^1);bh=at&bi;bi=(y5^1)&(ax^1);ax=at&(aF^1);at=(aK^1)&aB;aB=aQ&(aZ^1);aF=(bj^1)&bl;aK=(bj^1)&bn;aZ=(aG^1)&aU;bl=(au^1)&aV;au=(bj^1)&aW;aW=(bj^1)&(aR^1);bj=F&aA;aA=F&av;F=y6^y9;av=aE^F;bo=aX^F;bp=aw^y11;aw=y22^a;a=y22^bp;bp=y6^aE;bq=aE^ak;br=aL^av;bs=y5^y21;bt=y8^y15;bu=y8^aT;aT=be^d;bv=ak^aX;bw=aC^bo;bx=y23^i;bz=y19^bu;bu=aB^av;av=aG^ac;bA=bl^bo;bB=F^bt;F=aw^br;bt=y5^bp;bC=bg^y1;bD=bC^s;bC=bD^Z;bD=bC^aL;bC=bD^ao;bD=bC^bB;bC=aL^bq;bE=bC^aT;bC=aQ^y21;bF=bC^br;br=aw^bw;bC=a^bx;bG=aC^aT;bH=bG^bv;bG=aV^y21;aV=bG^bw;bw=bz^bu;bG=bn^y5;bn=bG^w;bJ=bn^aB;bK=bJ^bx;bx=bK^bB;bB=aB^bq;bJ=bB^av;bB=aN^bs;bK=bB^bu;bu=bz^bA;bz=bl^bv;bv=bz^av;bz=Y^bs;Y=bz^bA;bs=(a^1)&F;bz=bt&bD;bA=(bE^1)&bF;bB=(br^1)&bC;bL=(bH^1)&aV;bM=(a^1)&bw;bN=bx&bp;bP=bJ&(bK^1);bQ=(bu^1)&bC;bR=bv&(Y^1);bv=y20^y6;bS=y2^y16;bT=bv^bS;bv=y1^y19;bS=y21^y15;bU=y22^bT;bV=y5^bv;bW=bT^bS;bS=y6^y7;bT=y21^y24;bX=y24^bU;bY=s^e;bZ=r^g;ca=y14^y15;cb=y18^bV;cc=w^x;cd=v^b;ce=bS^bT;bS=q^ce;cf=S^ce;cg=y1^bU;ch=Z^aE;ci=Z^P;cj=y5^y19;ck=y5^bX;cl=y23^l;cn=T^cl;
cl=ao^aX;co=ao^bi;cp=u^W;cq=z^ar;cr=V^as;cs=bv^bX;bv=bU^cj;bU=bV^bW;bX=bV^ca;bV=bW^cb;cj=ca^cb;ca=y20^ah;ah=N^bS;N=y20^aM;aM=bz^cf;bz=y20^aP;aP=bY^cg;ct=aP^ch;cu=y20^D;D=bZ^ck;cv=D^cn;D=y20^al;al=aS^bX;aS=y20^ba;ba=bL^bX;bL=y20^bd;bd=bY^cl;cw=bd^bv;bd=y20^L;L=bZ^cp;cx=L^cs;L=y20^E;E=bZ^cq;cz=E^bU;E=y20^bh;bh=bY^ci;cA=bh^bU;bh=y20^aa;aa=bW^bZ;bU=aa^cr;bZ=y20^ax;ax=bW^bY;bY=ax^co;ax=y20^an;an=at^bS;at=y20^aF;aF=bN^cf;bN=y20^aK;aK=y18^cc;cB=aK^ch;aK=cB^bv;bv=y20^M;M=y18^cd;ch=M^cn;M=ch^cs;ch=y20^j;j=aZ^cj;aZ=y20^au;au=bR^cj;bR=y20^aW;aW=cc^cg;cg=aW^cl;aW=y20^X;X=cd^ck;ck=X^cp;cl=y20^ab;ab=bW^cd;cn=ab^cq;ab=y20^bj;bj=bW^cc;bW=bj^ci;bj=y20^af;af=cd^cr;cd=af^bV;af=y20^aA;aA=cc^co;cc=aA^bV;aA=((ca|ah))^1;ah=(((N^1)|(aM^1)))^1;N=((bz|ct))^1;aM=(((cu^1)|cv))^1;bz=((D|al))^1;D=(((aS^1)|ba))^1;al=((bL|cw))^1;aS=(((bd^1)|cx))^1;bd=((L|cz))^1;L=(((E^1)|(cA^1)))^1;E=((bh|(bU^1)))^1;bh=(((bZ^1)|bY))^1;bL=((ax|an))^1;an=(((at^1)|(aF^1)))^1;at=((bN|(aK^1)))^1;ax=(((bv^1)|M))^1;aF=((ch|j))^1;j=(((aZ^1)|au))^1;aZ=((bR|cg))^1;bv=(((aW^1)|(ck^1)))^1;aW=((cl|cn))^1;
bN=(((ab^1)|(bW^1)))^1;ab=((bj|cd))^1;bj=(((af^1)|(cc^1)))^1;m=0u;if(aA){S3B_CAP_C2();af=p^Q;aA=aT^ak;bR=aA^af;aA=B^y6;bV=aA^y9;aA=bV^y21;bV=aA^af;af=bR&bV;aA=bX^af;if(!aA){S3B_CAP_C3();af=C^y11;aA=af^y21;af=aA^y24;aA=aw^y6;bR=aA^y9;aA=bR^p;bR=aA^Q;aA=af&(bR^1);bR=y1^y2;bV=bR^z;bR=o^y5;bZ=bR^y11;ca=bZ^y12;bZ=ca^y18;ch=bZ^y20;bZ=ch^y23;ch=bZ^z;bZ=ch^aA;ch=bV&(bZ^1);bV=bR^y2;bR=bV^y6;bV=bR^y19;bR=bV^y21;bV=bR^y23;bR=bV^r;bV=bR^p;bR=bV^ch;if(bR){S3B_CAP_C4();bR=af^y12;af=bR^y16;bR=af^y19;af=bR^aA;bR=y15^y16;bV=bR^g;bR=(af^1)&bV;af=ca^y1;bV=af^y2;af=bV^y6;bV=af^y16;af=bV^y17;bV=af^r;af=bV^z;bV=af^p;af=bV^aA;aA=af^bR;if(!aA){S3B_CAP_C5();af=cb^y17;aA=af^y22;af=y16^y17;bV=af^bR;af=(aA^1)&bV;aA=y17^af;if(!aA)m=m|1u;}}}}if(ah){S3B_CAP_C2();af=bX^bA;if(!af){S3B_CAP_C3();af=y1^y2;ah=af^Z;af=bb^y2;aA=af^y5;af=aA^y11;aA=af^y12;af=aA^y15;aA=af^y16;af=aA^bs;aA=ah&af;af=cA^y1;ah=af^y2;af=ah^y21;ah=af^y24;af=ah^S;ah=af^aE;af=ah^aA;ah=af^P;if(ah){S3B_CAP_C4();af=a^y12;ah=af^y16;af=ah^y19;ah=af^bs;af=y15^y16;aA=af^e;af=ah&aA;ah=bC^y1;aA=ah^y5;ah=aA^y6;
aA=ah^y12;ah=aA^y15;aA=ah^y17;ah=aA^y20;aA=ah^s;ah=aA^aE;aA=ah^bs;ah=aA^e;aA=ah^af;if(!aA){S3B_CAP_C5();ah=ad^y17;aA=ah^y18;ah=y16^y17;bb=ah^af;af=(aA^1)&bb;ah=y17^af;if(!ah)m=m|2u;}}}}if(N){S3B_CAP_C2();N=aP^y8;af=N^y9;N=af^y18;af=N^y21;N=af^Z;af=N^aL;N=bt&(af^1);af=cf^N;if(af){S3B_CAP_C3();N=bE^y15;af=N^y22;N=af^y24;af=N^S;N=af^bA;if(N){S3B_CAP_C4();N=h^y2;af=N^Z;N=cs^y6;ah=N^y11;N=ah^y12;ah=N^y20;N=ah^S;ah=N^bs;N=ah^e;aA=(af^1)&(N^1);N=ct^y2;af=N^aA;if(!af){S3B_CAP_C5();N=ah^y1;af=N^y2;N=R^y16;R=N^y22;N=(af^1)&R;R=aq^y1;af=R^y6;R=af^y11;af=R^y12;R=af^y17;af=R^y19;R=af^y20;af=R^s;R=af^aE;af=R^bs;R=af^e;af=R^N;if(af){S3B_CAP_C6();R=ad^y17;af=R^y18;R=y16^y17;ah=R^N;N=af&ah;R=y17^N;if(!R)m=m|4u;}}}}}if(aM){S3B_CAP_C2();N=C^U;R=y8^k;U=N&(R^1);R=y5^y6;af=R^T;R=cv^y8;ah=R^y9;R=ah^y18;ah=R^y21;R=ah^T;ah=R^U;R=af&ah;af=ce^y23;ah=af^R;if(!ah){S3B_CAP_C3();R=T^U;af=aT^ak;ah=af^R;af=N^y6;N=af^y9;af=N^y18;N=af^y21;af=N^R;N=(ah^1)&(af^1);R=bX^N;if(R){S3B_CAP_C4();N=n^y7;R=N^y11;N=R^y22;R=aw^y6;af=R^y9;ah=af^T;af=ah^U;U=(N^1)&(af^1);af=y1^y2;
ah=af^l;af=N^y2;N=af^y5;af=N^y12;N=af^y16;af=N^g;aA=af^U;af=ah&(aA^1);ah=cv^y2;aA=ah^af;if(!aA){S3B_CAP_C5();af=y16^y18;ah=af^y22;af=ah^g;ah=N^y2;N=ah^y5;ah=N^y19;N=ah^U;ah=(af^1)&(N^1);N=R^y8;R=N^y11;N=R^y12;R=N^y17;N=R^y20;R=N^y24;N=R^r;R=N^g;N=R^T;R=N^U;N=R^ah;if(!N){S3B_CAP_C6();N=y16^y17;R=N^ah;N=cb^y17;U=N^y22;N=R&(U^1);R=y17^N;if(!R)m=m|8u;}}}}}if(bz){S3B_CAP_C2();N=bq^bt;R=c^y5;U=R^y6;af=U^y8;ah=af^y9;af=ah^y18;ah=af^y19;af=ah^y23;ah=af^r;af=ah^d;ah=N&(af^1);N=J^y6;af=N^ah;if(!af){S3B_CAP_C3();N=aw^y6;af=N^y9;N=af^ak;af=N^d;N=n^y7;ah=N^y11;N=ah^q;ah=af&N;af=y1^y2;aw=af^V;af=R^y11;R=af^y12;af=R^y18;R=af^y20;af=R^y23;R=af^V;af=R^ah;R=aw&af;af=U^y2;U=af^y19;aw=U^y21;U=aw^y23;aw=U^r;U=aw^ak;aw=U^R;if(aw){S3B_CAP_C4();R=N^y12;N=R^y16;R=N^y19;N=R^ah;R=f^y16;U=R^y22;R=U^g;U=(N^1)&R;N=af^y1;R=N^y11;N=R^y12;R=N^y16;N=R^y17;R=N^r;N=R^V;R=N^ak;N=R^ah;R=N^U;if(!R){S3B_CAP_C5();N=y16^y17;R=N^U;N=cb^y17;U=N^y22;N=R&U;R=y17^N;if(!R)m=m|16u;}}}}if(D){S3B_CAP_C2();D=y5^y6;N=D^aX;D=bc^y1;R=D^y6;U=R^y8;R=U^y9;U=R^y15;R=U^s;U=R^Z;R=U^ao;U=R^aC;
af=N&(U^1);N=ap^y6;U=N^af;if(!U){S3B_CAP_C3();N=y1^y2;U=N^ao;N=D^y11;D=N^y12;N=D^y15;D=N^y19;N=D^y20;D=N^Z;N=D^bB;D=U&N;N=R^y2;R=N^y8;N=R^y9;R=N^y18;N=R^y21;R=N^aX;N=R^D;if(!N){S3B_CAP_C4();D=bC^y12;N=D^y16;D=N^y19;N=D^bB;D=f^y16;R=D^y22;D=R^e;R=(N^1)&D;D=N^y6;N=D^y15;D=N^y16;N=D^y17;D=N^y20;N=D^y23;D=N^i;N=D^s;D=N^e;N=D^aX;D=N^R;if(D){S3B_CAP_C5();D=y16^y17;N=D^R;D=ad^y17;R=D^y18;D=N&R;N=y17^D;if(!N)m=m|32u;}}}}if(al){S3B_CAP_C2();D=ba^aV;if(D){S3B_CAP_C3();D=y5^y6;N=D^aX;D=cw^y8;R=D^y9;D=R^y18;R=D^y21;D=R^aX;R=D^aC;D=N&(R^1);N=ap^y6;R=N^D;if(!R){S3B_CAP_C4();D=aq^y2;N=D^ao;D=bC^y2;R=D^y5;D=R^y12;R=D^y16;D=R^e;R=D^bB;D=(N^1)&R;N=cw^y2;U=N^D;if(!U){S3B_CAP_C5();D=R^y2;N=D^y5;D=N^y19;N=D^e;D=aJ^y16;R=D^y22;D=N&(R^1);N=bf^y6;R=N^y11;N=R^y12;R=N^y17;N=R^y19;R=N^y20;N=R^s;R=N^aX;N=R^bB;R=N^D;if(R){S3B_CAP_C6();N=y16^y17;R=N^D;D=ad^y17;N=D^y18;D=R&(N^1);N=y17^D;if(!N)m=m|64u;}}}}}if(aS){S3B_CAP_C2();D=ae^q;N=y8^t;R=(N^1)&D;D=y5^y6;N=D^W;D=cx^y8;U=D^y9;D=U^y18;U=D^y21;D=U^W;U=D^R;D=N&U;N=ce^D;if(N){S3B_CAP_C3();D=W^R;N=aT^ak;R=N^D;N=aQ^y6;
U=N^y9;N=U^S;U=N^D;D=(R^1)&(U^1);N=bX^D;if(N){S3B_CAP_C4();D=U^y18;N=D^y21;D=N^y22;N=D^y24;D=bT^y11;R=D^y22;D=N&R;N=y1^y2;U=u^N;af=R^y12;R=af^y16;af=R^y19;R=af^g;ah=R^D;R=ah^N;N=U&R;R=cx^y2;U=R^N;if(!U){S3B_CAP_C5();N=af^D;D=cb^y16;R=D^y22;D=R^g;U=N&D;D=ah^y6;N=D^y16;D=N^y17;N=D^y19;D=N^y20;N=D^y22;D=N^y23;N=D^r;D=N^W;N=D^U;if(!N){S3B_CAP_C6();D=y16^y17;N=U^D;U=R^D;D=N&U;N=y17^D;if(!N)m=m|128u;}}}}}if(bd){S3B_CAP_C2();D=y6^ar;N=aY^y1;R=N^y5;N=R^y21;R=N^y24;N=R^q;R=(D^1)&(N^1);D=bS^R;if(!D){S3B_CAP_C3();D=Q^ar;N=av^ak;Q=N^D;N=B^y5;R=N^y6;N=R^y9;R=N^y21;N=R^D;D=Q&(N^1);N=bX^D;if(!N){S3B_CAP_C4();D=C^y11;N=D^y21;D=N^y24;N=Q^y1;Q=N^y5;N=Q^y14;Q=N^y18;N=Q^y19;Q=D&N;N=A^y2;A=N^z;N=c^y5;c=N^y11;N=c^y12;c=N^y18;N=c^y20;c=N^y22;N=c^V;c=N^Q;N=A&c;A=cz^y2;R=A^N;if(R){S3B_CAP_C5();A=D^y12;D=A^y16;A=D^y19;D=A^Q;A=f^y16;N=A^y22;A=N^g;N=(D^1)&A;A=c^y1;c=A^y2;A=c^y5;c=A^y6;A=c^y16;c=A^y17;A=c^y19;c=A^y20;A=c^y23;c=A^r;A=c^ar;c=A^N;if(c){S3B_CAP_C6();c=y16^y17;A=c^N;c=cb^y17;D=c^y22;c=A&(D^1);A=y17^c;if(!A)m=m|256u;}}}}}if(L){S3B_CAP_C2();c=y6^P;A=bD^y1;D=A^y5;
A=D^y21;D=A^y24;A=D^S;D=(c^1)&(A^1);c=cf^D;if(c){S3B_CAP_C3();c=av^aL;A=c^ak;c=A^P;A=bF^y5;D=A^aE;A=D^P;D=(c^1)&(A^1);c=bX^D;if(!c){S3B_CAP_C4();c=F^y5;A=c^aE;c=A^P;A=(a^1)&(c^1);c=h^y2;D=c^Z;c=bg^y5;F=c^y11;c=F^y12;F=c^y15;c=F^y20;F=c^ao;c=F^A;F=(D^1)&(c^1);c=cA^y2;D=c^F;if(!D){S3B_CAP_C5();c=a^y12;D=c^y16;c=D^y19;D=c^A;c=f^y16;F=c^y22;c=F^e;F=D&c;c=bC^y5;D=c^y6;c=D^y12;D=c^y15;c=D^y17;D=c^y18;c=D^y20;D=c^s;c=D^e;D=c^P;c=D^A;A=c^F;if(A){S3B_CAP_C6();c=y16^y17;A=c^F;c=ad^y17;D=c^y18;c=A&(D^1);A=y17^c;if(!A)m=m|512u;}}}}}if(E){S3B_CAP_C2();c=y5^ak;A=as^c;c=be^A;D=aH^A;A=c&D;D=bX^A;if(!D){S3B_CAP_C3();A=y6^as;D=aa^y5;E=D^y8;D=E^y9;E=D^y18;D=E^y21;E=D^V;D=E^d;d=(A^1)&D;A=J^y6;D=A^d;if(!D){S3B_CAP_C4();d=c^y1;c=d^y5;d=c^y14;c=d^y18;d=c^y19;c=n^y7;A=c^y11;c=A^q;A=(d^1)&c;d=K^y2;D=d^V;d=o^y5;o=d^y11;d=o^y12;o=d^y18;d=o^y20;o=d^y22;d=o^z;o=d^A;d=(D^1)&(o^1);D=bU^y2;E=D^d;if(!E){S3B_CAP_C5();d=c^y12;c=d^y16;d=c^y19;c=d^A;d=y15^y16;A=d^g;d=(c^1)&A;c=o^y1;g=c^y2;c=g^y5;g=c^y6;c=g^y16;g=c^y17;c=g^y19;g=c^y20;c=g^y23;g=c^r;c=g^as;g=c^d;if(g){S3B_CAP_C6();
c=y16^y17;g=c^d;c=cb^y17;d=c^y22;c=g&d;d=y17^c;if(!d)m=m|4096u;}}}}}if(bh){S3B_CAP_C2();c=y5^aX;d=bi^c;c=bH^d;g=aV^d;o=(c^1)&(g^1);c=bX^o;if(!c){S3B_CAP_C3();c=y6^bi;g=bY^y5;o=g^y8;g=o^y9;o=g^y18;g=o^y21;o=g^aC;g=o^bi;o=(c^1)&g;c=ap^y6;g=c^o;if(!g){S3B_CAP_C4();c=d^br;d=c&bC;c=aq^y2;g=c^ao;c=bc^y5;o=c^y11;c=o^y12;o=c^y15;c=o^y20;o=c^Z;c=o^d;o=(g^1)&(c^1);c=bY^y2;g=c^o;if(g){S3B_CAP_C5();c=bC^y12;g=c^y16;c=g^y19;g=c^d;c=y15^y16;d=c^e;c=(g^1)&d;d=g^y1;g=d^y6;d=g^y15;g=d^y16;d=g^y17;g=d^y18;d=g^y20;g=d^y23;d=g^i;g=d^s;d=g^e;e=d^bi;d=e^c;if(!d){S3B_CAP_C6();d=y16^y17;e=d^c;c=ad^y17;d=c^y18;c=e&d;d=y17^c;if(!d)m=m|8192u;}}}}}if(bL){S3B_CAP_C2();c=p^H;d=av^ak;e=d^c;d=ae^y5;g=d^y6;d=g^y9;g=d^y21;d=g^c;c=(e^1)&(d^1);d=cj^c;if(!d){S3B_CAP_C3();c=C^y11;d=c^y21;c=d^y24;d=e^y1;e=d^y5;d=e^y14;e=d^y19;d=c&(e^1);e=G^y11;g=e^y12;e=g^y19;g=e^y20;e=g^y22;g=e^V;e=g^d;g=y2^z;o=e&g;e=aj^y2;g=e^y6;e=g^y21;g=e^y23;e=g^p;g=e^v;e=g^o;if(!e){S3B_CAP_C4();e=y15^y16;o=e^b;e=c^y12;c=e^y16;e=c^y18;c=e^y19;e=c^d;c=o&(e^1);e=g^y11;g=e^y12;e=g^y16;g=e^y17;e=g^y18;
g=e^y19;e=g^y21;g=e^y23;e=g^z;g=e^d;d=g^c;if(d){S3B_CAP_C5();d=y16^y17;e=d^c;c=f^y15;d=c^y17;c=e&d;d=y17^c;if(d)m=m|65536u;}}}}if(an){S3B_CAP_C2();c=cj^bP;if(!c){S3B_CAP_C3();c=bk^y1;d=c^y2;c=d^y5;d=c^y11;c=d^y12;d=c^y15;c=d^y16;d=c^bM;c=y2^Z;e=(d^1)&c;c=bW^y1;d=c^y2;c=d^y21;d=c^y24;c=d^S;d=c^aE;c=d^P;d=c^e;if(!d){S3B_CAP_C4();c=y15^y16;d=c^x;c=a^y12;e=c^y16;c=e^y18;e=c^y19;c=e^bM;e=d&c;d=c^y1;c=d^y6;d=c^y15;c=d^y16;d=c^y17;c=d^y20;d=c^y23;c=d^i;d=c^aE;c=d^w;d=c^x;c=d^e;if(c){S3B_CAP_C5();c=ad^y17;d=y16^y17;g=d^e;d=g&c;c=y17^d;if(c)m=m|131072u;}}}}if(at){S3B_CAP_C2();c=bW^y8;d=c^y9;c=d^y15;d=c^y19;c=d^y22;d=c^P;c=d^aB;d=(c^1)&bp;c=cf^d;if(c){S3B_CAP_C3();c=bJ^y15;d=c^y22;c=d^y24;d=c^S;c=d^bP;if(!c){S3B_CAP_C4();c=bk^y2;d=c^y11;c=d^y12;d=c^y16;c=d^y19;d=c^y21;c=d^y22;d=c^bM;c=h^y1;e=c^y2;c=e^Z;e=(d^1)&c;c=aK^y2;g=c^e;if(g){S3B_CAP_C5();c=ad^y16;e=c^x;c=d^y1;d=c^y2;c=d^x;d=(e^1)&(c^1);c=bn^y1;e=c^y2;c=e^y6;e=c^y11;c=e^y12;e=c^y16;c=e^y17;e=c^Z;c=e^aE;e=c^bM;c=e^d;if(c){S3B_CAP_C6();c=ad^y17;e=y16^y17;g=e^d;d=g&(c^1);c=y17^d;if(c)m=m|262144u;}}}}}
if(ax){S3B_CAP_C2();c=C^ai;d=y8^k;e=c&(d^1);c=M^y5;d=c^y8;c=d^y9;d=c^y18;c=d^y21;d=c^T;c=d^e;d=y6^T;g=(c^1)&d;c=ce^y23;d=c^g;if(!d){S3B_CAP_C3();c=T^ak;d=e^c;c=av^d;e=aU^y22;g=e^q;e=g^ac;g=e^d;d=c&g;e=cj^d;if(e){S3B_CAP_C4();d=n^y7;e=d^y11;d=e^y22;e=c^y1;c=e^y5;e=c^y14;c=e^y19;e=(d^1)&(c^1);c=y16^y18;g=y22^b;k=g^c;g=d^y12;d=g^y19;g=d^e;d=g^c;c=k&(d^1);e=g^y1;g=e^y6;e=g^y17;g=e^y19;e=g^y20;g=e^y22;e=g^y23;g=e^T;e=g^v;g=e^b;e=g^c;if(e){S3B_CAP_C5();e=d^y2;d=e^y5;e=d^y18;d=e^y19;e=d^b;d=y2^l;g=(e^1)&(d^1);d=M^y2;e=d^g;if(!e){S3B_CAP_C6();d=y16^y17;e=d^c;c=f^y15;d=c^y17;c=e&d;d=y17^c;if(d)m=m|524288u;}}}}}if(aF){S3B_CAP_C2();c=bq^bp;d=G^y5;e=d^y6;d=e^y8;g=d^y9;d=g^y18;g=d^y23;d=g^v;g=d^ac;d=c&g;c=J^y6;g=c^d;if(!g){S3B_CAP_C3();c=bw^aE;d=c^ak;c=d^aB;d=c^ac;c=n^y7;g=c^y11;c=g^q;g=d&c;d=cj^y14;k=d^y16;d=k^b;k=c^y12;c=k^y16;k=c^y18;c=k^y19;k=c^g;c=d&(k^1);d=X^y2;l=d^y11;d=l^y12;l=d^y15;d=l^y16;l=d^y17;d=l^y21;l=d^q;d=l^ak;l=d^g;d=l^c;if(d){S3B_CAP_C4();d=y2^V;g=k^y1;k=g^y2;g=k^y15;k=g^y18;g=k^y22;k=g^b;g=(d^1)&(k^1);d=e^y2;e=d^y5;d=e^y21;e=d^y23;d=e^ak;
e=d^v;d=e^g;if(d){S3B_CAP_C5();d=y16^y17;e=d^c;c=f^y15;d=c^y17;c=e&(d^1);d=y17^c;if(d)m=m|1048576u;}}}}if(j){S3B_CAP_C2();c=bo^y9;d=aR^y5;e=d^y6;d=e^y8;e=d^y9;d=e^y15;e=d^y23;d=e^i;e=d^w;d=e^bl;g=c&d;c=ap^y6;d=c^g;if(!d){S3B_CAP_C3();c=cj^y14;d=c^y16;c=d^x;d=bC^y12;g=d^y16;d=g^y18;g=d^y19;d=g^bQ;g=c&(d^1);c=a^y5;i=c^y6;c=i^y12;i=c^y15;c=i^y17;i=c^y20;c=i^aX;i=c^w;c=i^x;i=c^bQ;c=i^g;if(!c){S3B_CAP_C4();c=y2^ao;i=d^y1;d=i^y2;i=d^y15;d=i^y18;i=d^y21;d=i^y22;i=d^x;d=(c^1)&(i^1);c=e^y2;e=c^y5;c=e^y8;e=c^y9;c=e^y18;e=c^y21;c=e^aX;e=c^d;if(!e){S3B_CAP_C5();c=ad^y17;d=y16^y17;e=d^g;d=e&(c^1);c=y17^d;if(c)m=m|2097152u;}}}}if(aZ){S3B_CAP_C2();c=au^Y;if(!c){S3B_CAP_C3();c=bo^y9;d=cc^y8;e=d^y9;d=e^y15;e=d^y19;d=e^y22;e=d^bi;d=e^bl;e=c&d;c=ap^y6;d=c^e;if(!d){S3B_CAP_C4();c=aq^y1;d=c^y2;c=d^ao;d=bC^y2;e=d^y5;d=e^y12;e=d^y16;d=e^x;g=d^bQ;d=(c^1)&g;c=cg^y2;g=c^d;if(!g){S3B_CAP_C5();c=az^y1;d=c^y16;c=d^y22;d=e^y2;e=d^y5;d=e^y18;e=d^y19;d=e^bQ;e=c&d;c=bk^y6;d=c^y11;c=d^y12;d=c^y17;c=d^y18;d=c^y19;c=d^y20;d=c^aX;c=d^w;d=c^bQ;c=d^e;if(c){S3B_CAP_C6();c=ad^y17;d=y16^y17;
g=d^e;d=g&c;c=y17^d;if(c)m=m|4194304u;}}}}}if(bv){S3B_CAP_C2();c=B^q;d=y8^t;e=(d^1)&c;c=y6^W;d=ck^y5;g=d^y8;d=g^y9;g=d^y18;d=g^y21;g=d^W;d=g^e;g=c&d;c=ce^g;if(c){S3B_CAP_C3();c=W^e;d=av^ak;e=d^c;d=aN^y5;g=d^y6;d=g^y9;g=d^S;d=g^c;c=e&d;e=cj^c;if(e){S3B_CAP_C4();c=d^y18;d=c^y21;c=d^y22;d=c^y24;c=bT^y11;e=c^y22;c=d&e;d=y2^u;g=e^y1;e=g^y2;g=e^y12;e=g^y16;g=e^y18;e=g^y19;g=e^b;i=g^c;g=d&i;d=ck^y2;i=d^g;if(i){S3B_CAP_C5();d=f^y15;g=d^y16;i=g^b;g=e^y1;e=g^y2;g=e^c;c=(i^1)&g;e=g^y5;g=e^y6;e=g^y16;g=e^y17;e=g^y20;g=e^y22;e=g^y23;g=e^W;e=g^v;g=e^b;e=g^c;if(e){S3B_CAP_C6();e=d^y17;d=y16^y17;g=d^c;c=g&(e^1);d=y17^c;if(d)m=m|8388608u;}}}}}if(aW){S3B_CAP_C2();c=y5^y6;d=c^ar;c=aD^y18;e=c^v;c=e^H;e=c^b;c=d&(e^1);d=bS^c;if(!d){S3B_CAP_C3();c=ar^H;d=aT^ak;e=d^c;d=ae^y6;g=d^y9;d=g^y21;g=d^c;c=e&(g^1);d=cj^c;if(!d){S3B_CAP_C4();c=e^y1;d=c^y5;c=d^y14;d=c^y19;c=C^y11;e=c^y21;c=e^y24;e=(d^1)&c;d=aj^y11;g=d^y12;d=g^y19;g=d^y20;i=g^y23;g=i^z;i=g^e;g=ag^y2;j=g^y15;g=j^y18;j=(i^1)&(g^1);g=cn^y2;i=g^j;if(i){S3B_CAP_C5();g=cj^y14;i=g^y16;g=i^b;i=c^y12;c=i^y16;i=c^y18;c=i^y19;
i=c^e;c=g&(i^1);g=d^y1;d=g^y2;g=d^y6;d=g^y16;g=d^y17;d=g^z;g=d^ar;d=g^v;g=d^e;d=g^c;if(!d){S3B_CAP_C6();d=y16^y17;e=d^c;c=f^y15;d=c^y17;c=e&d;d=y17^c;if(d)m=m|16777216u;}}}}}if(bN){S3B_CAP_C2();c=y5^y6;d=c^P;c=bx^y1;e=c^y5;c=e^y21;e=c^y24;c=e^S;e=d&(c^1);c=cf^e;if(c){S3B_CAP_C3();c=aT^ak;d=c^P;c=d^aB;d=bK^y5;e=d^aE;d=e^P;e=(c^1)&(d^1);c=cj^e;if(!c){S3B_CAP_C4();c=bw^y5;d=c^aE;c=d^P;d=c&(a^1);c=bk^y2;e=c^y11;c=e^y12;e=c^y15;c=e^y16;e=c^y18;c=e^y19;e=c^d;c=h^y1;g=c^y2;c=g^Z;g=e&c;c=bW^y2;e=c^g;if(!e){S3B_CAP_C5();c=cj^y14;e=c^y16;c=e^x;e=a^y12;a=e^y16;e=a^y18;a=e^y19;e=a^d;a=c&e;c=bC^y6;e=c^y12;c=e^y15;e=c^y17;c=e^y19;e=c^y20;c=e^P;e=c^w;c=e^x;e=c^d;c=e^a;if(!c){S3B_CAP_C6();c=ad^y17;d=y16^y17;e=d^a;a=e&c;c=y17^a;if(c)m=m|33554432u;}}}}}if(ab){S3B_CAP_C2();a=y5^ak;c=as^a;a=aG^c;d=aU^c;c=a&d;d=cj^c;if(!d){S3B_CAP_C3();c=y5^y6;d=c^as;c=cd^y8;e=c^y9;c=e^y18;e=c^y21;c=e^as;e=c^ac;c=d&(e^1);d=J^y6;e=d^c;if(!e){S3B_CAP_C4();c=a^y1;a=c^y5;c=a^y14;a=c^y19;c=n^y7;d=c^y11;c=d^q;d=a&c;a=K^y1;e=a^y2;a=e^V;e=G^y11;g=e^y12;e=g^y19;g=e^y20;e=g^y23;g=e^V;e=g^d;
g=(a^1)&e;a=cd^y2;h=a^g;if(h){S3B_CAP_C5();a=y15^y16;g=a^b;a=c^y12;b=a^y16;a=b^y18;b=a^y19;a=b^d;b=g&(a^1);a=e^y1;c=a^y2;a=c^y6;c=a^y16;a=c^y17;c=a^y20;a=c^y23;c=a^as;a=c^v;c=a^b;if(!c){S3B_CAP_C6();a=y16^y17;c=a^b;a=f^y15;b=a^y17;a=c&(b^1);b=y17^a;if(b)m=m|268435456u;}}}}}if(bj){S3B_CAP_C2();a=aT^ak;b=a^bi;a=b^bl;b=Y^y5;c=b^aX;b=c^bi;c=(a^1)&(b^1);a=cj^c;if(!a){S3B_CAP_C3();a=y5^y6;b=a^bi;a=cc^y8;c=a^y9;a=c^y18;c=a^y21;a=c^bi;c=a^bl;a=b&(c^1);b=ap^y6;c=b^a;if(!c){S3B_CAP_C4();a=bu^y5;b=a^aX;a=b^bi;b=(a^1)&bC;a=aq^y1;c=a^y2;a=c^ao;c=bG^y1;d=c^y11;c=d^y12;d=c^y15;c=d^y20;d=c^Z;c=d^b;d=(a^1)&c;a=cc^y2;c=a^d;if(!c){S3B_CAP_C5();c=y15^y16;d=c^x;c=bC^y12;e=c^y16;c=e^y18;e=c^y19;c=e^b;e=d&(c^1);c=a^y11;a=c^y12;c=a^y16;a=c^y17;c=a^y19;a=c^y21;c=a^y22;a=c^y24;c=a^S;a=c^ao;c=a^b;a=c^e;if(a){S3B_CAP_C6();a=ad^y17;b=y16^y17;c=b^e;b=c&(a^1);a=y17^b;if(a)m=m|536870912u;}}}}}return m;}
static __attribute__((noinline)) u32 s15_yb_core_2(u32 y_hi) {
u8 y1=((y_hi>>1u)&1u),y2=((y_hi>>2u)&1u),y5=((y_hi>>5u)&1u),y6=((y_hi>>6u)&1u),y7=((y_hi>>7u)&1u),y8=((y_hi>>8u)&1u);u8 y9=((y_hi>>9u)&1u),y11=((y_hi>>11u)&1u),y12=((y_hi>>12u)&1u),y14=((y_hi>>14u)&1u),y15=((y_hi>>15u)&1u),y16=((y_hi>>16u)&1u);u8 y17=((y_hi>>17u)&1u),y18=((y_hi>>18u)&1u),y19=((y_hi>>19u)&1u),y20=((y_hi>>20u)&1u),y21=((y_hi>>21u)&1u),y22=((y_hi>>22u)&1u);u8 y23=((y_hi>>23u)&1u),y24=((y_hi>>24u)&1u);
u32 m;
u8 a,b,c,d,e,f,g,h,i,j,k,l,n,o,p,q,r,s,t,u,v,w,x,z,A,B,C,D,E,F,G,H,J,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,an,ao,ap,aq,ar,as,at,au,av,aw,ax,az,aA,aB,aC,aD,aE,aF,aG,aH,aJ,aK,aL,aM,aN,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,bz,bA,bB,bC,bD,bE,bF,bG,bH,bJ,bK,bL,bM,bN,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,ca,cb,cc,cd,ce,cf,cg,ch;
a=y19^y5;b=y21^y24;c=y1^a;d=b^c;e=y18^y22;f=y23^d;g=y5^e;h=y22^y15;i=y22^a;a=y7^b;j=y15^e;e=y18^y19;k=y21^g;l=y23^a;n=y18^f;o=f^h;p=y18^d;q=d^h;h=y21^i;r=f^j;s=d^j;j=y22&y23;t=e&g;u=(y21^1)&(y22^1);v=e&k;k=(y7^1)&(l^1);w=n&o;x=(y7^1)&a;z=(p^1)&q;A=(y19^1)&i;i=(y19^1)&h;h=(f^1)&r;B=d&s;C=a^j;D=p^j;E=q^j;F=d^j;G=s^j;H=y20^b;b=y2^y16;J=y18^H;K=b^J;b=y22^j;L=j^y15;M=g^y8;N=y1^K;P=y23^K;K=l^b;Q=o^b;R=r^L;S=k^M;T=y19^y20;U=T^t;V=w^N;W=x^M;X=z^P;Y=r^b;b=o^L;L=y20^A;Z=h^N;aa=B^P;ab=(y7^1)&(C^1);C=D&E;E=y23&(u^1);ac=(y7^1)&(K^1);K=(Q^1)&R;ad=(y5^1)&(S^1);ae=U&(V^1);V=(y5^1)&(W^1);af=X&U;X=(F^1)&G;F=(Y^1)&(b^1);G=(L^1)&Z;Z=(L^1)&(aa^1);ag=a^E;a=p^E;p=M^ab;ah=U^e;ai=M^ac;aj=d^E;d=L^y19;ak=E^u;al=y2^y16;an=y5^y15;ao=P^C;ap=y21^y24;aq=y21^E;ar=y21^ak;as=y20^al;at=j^K;au=j^y22;av=p^y5;aw=M^y1;M=aw^y19;aw=y8^ab;ax=y19^an;az=ax^ao;ax=az^ap;aA=q^aq;aB=ai^y5;aC=y8^ac;aD=Y^ap;Y=aD^as;ap=Y^at;Y=l^ak;aD=n^ak;n=o^ar;aE=ao^au;ao=N^at;at=c^y8;aF=at^y22;at=T^y23;aG=at^X;at=aG^al;al=at^an;an=s^aq;aq=c^y15;c=aq^y23;aq=c^F;c=aq^as;as=f^ak;f=r^ar;ak=P^X;P=ak^au;ak=N^j;
N=ak^F;ak=y5&(av^1);ar=M&(aw^1);at=U&ax;au=(y7^1)&ag;ag=(a^1)&(aA^1);av=y5&(aB^1);ax=(aC^1)&(M^1);aB=(ap^1)&U;U=(y7^1)&(Y^1);ap=aD&(n^1);aG=(y5^1)&p;p=ah&aE;aE=(y5^1)&ai;ai=ao&ah;ah=(aF^1)&(aw^1);ao=(L^1)&(al^1);al=aj&(an^1);aw=(aC^1)&aF;aC=(L^1)&c;c=(as^1)&(f^1);L=d&(P^1);aH=d&(N^1);d=M^y21;N=T^v;aJ=e^N;e=aF^y21;aK=T^i;T=y2^y16;aL=y20^T;T=y18^y21;aM=y23^aL;aN=u^aM;aP=y22^T;aQ=y5^y19;aR=aN^aQ;aQ=y24^T;aS=y8^aP;aT=y15^aR;aU=y1^aL;aL=y6^y9;aV=j^aL;aL=E^aQ;aW=y18^aR;aX=y21^y22;aY=au^aS;aZ=y5^y6;ba=y19^t;bb=U^aS;aS=y1^ap;bc=y1^c;bd=y24^ab;be=ac^aM;aM=A^aV;bf=aN^aL;aN=aP^aT;bg=aP^aU;bh=aQ^be;aQ=aT^aX;aT=aU^aL;aL=aV^ba;aV=bd^bg;aX=y8^au;ba=ag^aN;bd=y8^U;be=aS^aN;aN=y6^aG;bi=ar^C;bj=bi^aL;bi=bj^aV;bj=y5^aY;bk=ag^bf;bl=ag^aR;bn=y6^aE;bo=ax^K;bp=bo^bh;bo=bp^aL;aL=y5^bb;bp=ap^aT;bq=aR^aS;aR=y20^i;aS=al^aQ;br=bc^aQ;aQ=aG^aZ;bs=ah^X;bt=bs^aM;bs=bt^aV;aV=al^bf;bt=al^aW;bu=aE^aZ;bv=aw^F;bw=bv^aM;aM=bw^bh;bh=c^aT;bv=aW^bc;aW=y5&(aY^1);aY=d&(aX^1);bc=N&(ba^1);ba=y5&(bb^1);bb=(bd^1)&(d^1);bw=be&N;N=(aN^1)&bi;aN=(y5^1)&bj;be=aJ&bk;bi=aJ&(bl^1);
bj=(bn^1)&(bo^1);bk=(y5^1)&aL;aL=(bp^1)&aJ;bl=(bq^1)&aJ;aJ=(e^1)&(aX^1);aX=(aR^1)&aS;aS=(bd^1)&e;bd=(aR^1)&(br^1);aR=aQ&bs;bn=aK&(aV^1);bo=aK&(bt^1);bp=bu&(aM^1);aM=aK&bh;bh=aK&(bv^1);aK=aZ^aN;bq=aZ^bk;bs=y6^y9;bt=y21^y22;bx=bs^bt;bs=aT^au;bz=y19^v;bA=bf^U;bB=i^bx;bC=bx^bz;bz=y6^aN;bD=aY^ag;bE=bD^bs;bD=bE^bC;bE=y6^bk;bF=bb^ap;bG=bF^bA;bF=bG^bC;bC=aJ^al;bG=bC^bs;bs=bG^bB;bC=aS^c;bG=bC^bA;bA=bG^bB;bB=(bz^1)&(bD^1);bC=(bE^1)&(bF^1);bD=aK&(bs^1);bs=bq&(bA^1);bA=y20^y2;bF=y6^y16;bG=bA^bF;bA=y18^bG;bF=y6^y21;bH=y15^y21;bJ=y7^y24;bK=bA^bH;bH=bF^bJ;bF=y5^y19;bJ=y1^y22;bL=y1^bK;bM=j^bH;bN=E^bH;bP=y22^y23;bQ=y5^t;bR=y19^y24;bS=t^bF;bT=ak^bL;bU=v^ag;bV=v^ap;bW=aW^bL;bL=av^bK;bX=ba^bK;bK=y24^bA;bY=y22^bk;bZ=aN^bJ;ca=y23^u;cb=ad^bP;cc=V^bJ;bJ=A^bG;cd=i^al;ce=i^c;cf=bG^bF;bG=bM^bP;bP=bN^ca;ca=bQ^bK;bK=bR^bJ;bQ=y20^at;at=C^bS;bR=at^bT;at=y20^bc;bc=bF^bU;cg=bc^bW;bc=y20^aB;aB=K^bS;bS=aB^bL;aB=y20^bw;bw=bF^bV;bF=bw^bX;bw=y20^p;p=N^bM;N=y20^be;be=bB^bN;bB=y20^bi;bi=bA^bU;bU=bi^bZ;bi=y20^ae;ae=w^cb;ch=ae^ca;ae=y20^ai;ai=bj^bG;bj=y20^aL;aL=bC^bP;
bC=y20^bl;bl=bA^bV;bA=bl^bY;bl=y20^af;af=z^cc;bV=af^ca;af=y20^ao;ao=A^X;ca=ao^bT;ao=y20^aX;aX=bW^cd;bT=y20^aC;aC=A^F;bW=aC^bL;aC=y20^bd;bd=bX^ce;bL=y20^L;L=aR^bM;aR=y20^bn;bn=bD^bN;bD=y20^bo;bo=bZ^cd;bX=bo^cf;cd=y20^G;G=h^cb;cb=G^bK;G=y20^aH;aH=bp^bG;bp=y20^aM;aM=bs^bP;bs=y20^bh;bh=bY^ce;bY=bh^cf;bh=y20^Z;Z=B^cc;cc=Z^bK;bK=((bQ|bR))^1;bQ=(((at^1)|(cg^1)))^1;at=((bc|bS))^1;bc=(((aB^1)|(bF^1)))^1;aB=((bw|p))^1;p=(((N^1)|(be^1)))^1;N=((bB|(bU^1)))^1;be=(((bi^1)|(ch^1)))^1;bi=((ae|ai))^1;ae=(((bj^1)|aL))^1;ai=((bC|bA))^1;aL=(((bl^1)|(bV^1)))^1;bj=((af|ca))^1;af=(((ao^1)|(aX^1)))^1;ao=((bT|bW))^1;bl=(((aC^1)|(bd^1)))^1;aC=((bL|L))^1;L=(((aR^1)|(bn^1)))^1;aR=((bD|bX))^1;bn=(((cd^1)|cb))^1;bw=((G|aH))^1;G=(((bp^1)|aM))^1;aH=((bs|(bY^1)))^1;aM=(((bh^1)|cc))^1;m=0u;if(bK){S3B_CAP_C2();bh=aZ^ak;bp=bR^y8;bs=bp^y9;bp=bs^y18;bs=bp^y21;bp=bs^ak;bs=bp^ar;bp=bh&bs;bh=bM^bp;if(!bh){S3B_CAP_C3();bh=y6^y9;bp=ak^ar;bs=bh^bp;bh=T^y8;bp=bh^y14;bh=bp^bs;bp=e^bs;bs=(bh^1)&bp;bh=D^y14;bB=bh^y15;bh=bB^bs;if(!bh){S3B_CAP_C4();bh=y24^j;bs=bt^y11;bB=bs^bh;bs=bp^y18;bp=bs^y21;bs=bp^y22;bp=bs^bh;bh=bB&(bp^1);bp=az^y11;az=bp^y12;bp=az^y19;az=bp^y20;bp=az^y23;az=bp^j;bp=az^bh;az=y2&bp;bp=bR^y2;bs=bp^az;if(!bs){
S3B_CAP_C5();az=bB^y12;bs=az^y16;az=bs^y19;bs=az^bh;az=y15^y16;bB=az^C;az=bs&bB;bs=bp^y11;bp=bs^y12;bs=bp^y16;bp=bs^y17;bs=bp^y19;bp=bs^y21;bs=bp^y23;bp=bs^bh;bh=bp^az;if(bh){S3B_CAP_C6();bh=b^y17;bp=bh^y23;bh=y16^y17;bs=bh^az;az=(bp^1)&bs;bh=y17^az;if(!bh)m=m|1u;}}}}}if(bQ){S3B_CAP_C2();az=aZ^aW;bh=cg^y8;bp=bh^y9;bh=bp^y18;bp=bh^y21;bh=bp^aW;bp=bh^aY;bh=az&bp;az=bN^bh;if(az){S3B_CAP_C3();az=y6^y9;bh=aW^aY;bp=az^bh;az=T^y8;bh=az^y14;az=bh^bp;bh=aF^bp;bp=az&(bh^1);az=a^y14;bs=az^y15;az=bs^bp;if(az){S3B_CAP_C4();az=y22^y24;bp=E^az;az=y11^bp;bs=bh^y18;bh=bs^bp;bp=(az^1)&(bh^1);bh=aT^y1;aT=bh^y5;bh=aT^y11;aT=bh^y12;bh=aT^y15;aT=bh^y20;bh=aT^bp;aT=bh^ag;bh=y2&(aT^1);aT=cg^y2;bs=aT^bh;if(bs){S3B_CAP_C5();bh=az^y12;az=bh^y16;bh=az^y19;az=bh^bp;bh=y15^y16;bs=bh^ag;bh=(az^1)&bs;az=aT^y11;aT=az^y12;az=aT^y16;aT=az^y17;az=aT^y19;aT=az^y22;az=aT^y23;aT=az^u;az=aT^bp;aT=az^bh;if(!aT){S3B_CAP_C6();az=aA^y15;aT=az^y17;az=y16^y17;bp=az^bh;az=aT&bp;aT=y17^az;if(!aT)m=m|2u;}}}}}if(at){S3B_CAP_C2();at=aZ^av;az=cf^y8;aT=az^y9;az=aT^y15;aT=az^t;
az=aT^ax;aT=az^K;az=at&aT;at=bG^az;if(!at){S3B_CAP_C3();at=y6^y9;az=av^ax;aT=at^az;at=T^y8;az=at^y14;at=az^aT;az=e^aT;e=(at^1)&(az^1);at=R^y14;aT=at^y15;at=aT^e;if(!at){S3B_CAP_C4();e=l^y7;at=e^y11;e=at^j;at=az^y18;az=at^y21;at=az^y23;az=at^y24;at=az^j;az=e&at;at=y1^y2;aT=P^y5;bh=aT^y11;aT=bh^y12;bh=aT^y15;aT=bh^y20;bh=aT^az;aT=bh^K;bh=aT^X;aT=at&(bh^1);at=bS^y2;bh=at^aT;if(!bh){S3B_CAP_C5();aT=y15^y16;bh=aT^K;aT=e^y12;e=aT^y16;aT=e^y19;e=aT^az;aT=bh&e;e=at^y1;at=e^y11;e=at^y12;at=e^y16;e=at^y17;at=e^y19;e=at^y21;at=e^y23;e=at^az;at=e^aT;if(at){S3B_CAP_C6();e=y16^y17;at=e^aT;e=b^y17;az=e^y22;e=at&az;at=y17^e;if(!at)m=m|16u;}}}}}if(bc){S3B_CAP_C2();e=aZ^ba;at=cf^y8;az=at^y9;at=az^y15;az=at^v;at=az^bb;az=at^ap;at=e&az;e=bP^at;if(!e){S3B_CAP_C3();e=y6^y9;at=ba^bb;az=e^at;e=T^y8;at=e^y14;e=at^az;at=aF^az;az=e&at;e=aD^y14;aT=e^y15;e=aT^az;if(!e){S3B_CAP_C4();e=at^y18;at=e^y22;e=at^y23;at=e^y24;e=at^u;at=e^E;e=Y^y7;az=e^y11;e=az^y21;az=e^y22;e=(at^1)&az;at=y1^y2;aT=bf^y5;bc=aT^y11;aT=bc^y12;bc=aT^y15;aT=bc^y20;bc=aT^e;aT=bc^ap;
bc=at&(aT^1);at=bF^y2;aT=at^bc;if(aT){S3B_CAP_C5();aT=y15^y16;bc=aT^ap;aT=az^y12;az=aT^y16;aT=az^y19;az=aT^e;aT=bc&az;az=at^y1;at=az^y11;az=at^y12;at=az^y16;az=at^y17;at=az^y19;az=at^y22;at=az^y23;az=at^u;at=az^e;e=at^aT;if(!e){S3B_CAP_C6();e=y16^y17;at=e^aT;e=n^y15;az=e^y17;e=at&az;at=y17^e;if(!at)m=m|32u;}}}}}if(aB){S3B_CAP_C2();e=ab^ar;ar=aQ^y9;at=ar^y14;ar=at^y18;at=ar^y21;ar=at^e;at=bx^y1;az=at^y19;at=az^aG;az=at^e;e=ar&(az^1);ar=D^y14;D=ar^y15;ar=D^e;if(ar){S3B_CAP_C3();e=y24^j;D=bt^y11;ar=D^e;D=az^y18;at=D^y21;D=at^y22;at=D^e;e=ar&at;D=y1^y2;at=bg^y11;az=at^y12;at=az^y19;az=at^y20;at=az^y21;az=at^C;at=az^e;az=D&(at^1);D=bV^y2;at=D^y18;D=at^y19;at=D^j;D=at^C;at=D^z;D=at^aG;at=D^az;D=at^V;if(D){S3B_CAP_C4();D=ar^y12;ar=D^y16;at=ar^y19;ar=at^e;at=b^y16;az=at^y23;at=az^C;aB=ar&at;ar=D^y5;D=ar^y6;ar=D^y17;D=ar^y20;ar=D^y23;D=ar^t;ar=D^C;C=ar^aG;D=C^e;e=D^aB;if(e){S3B_CAP_C5();e=y16^y17;C=aB^e;D=az^e;e=C&D;C=y17^e;if(!C)m=m|256u;}}}}if(p){S3B_CAP_C2();e=y9^au;p=aY^e;e=aK^y14;C=e^y18;e=C^y21;C=e^p;e=bZ^y6;D=e^y19;e=D^p;p=(C^1)&e;C=a^y14;
D=C^y15;C=D^p;if(!C){S3B_CAP_C3();p=y22^y24;C=E^p;p=y11^C;D=e^y18;e=D^C;C=(p^1)&e;e=y1^y2;D=bg^y11;ar=D^y12;D=ar^y19;ar=D^y20;D=ar^ag;ar=D^C;D=e&(ar^1);e=aj^y6;ar=e^y16;e=ar^y20;ar=e^y22;e=ar^v;ar=e^ag;e=ar^aN;ar=e^D;if(ar){S3B_CAP_C4();D=p^y12;p=D^y16;D=p^y19;p=D^C;D=aA^y15;ar=D^y16;at=ar^ag;ar=(p^1)&(at^1);p=e^y1;e=p^y11;p=e^y12;e=p^y16;p=e^y17;e=p^y19;p=e^y22;e=p^y23;p=e^u;e=p^C;p=e^ar;if(p){S3B_CAP_C5();e=D^y17;p=y16^y17;C=p^ar;p=C&(e^1);e=y17^p;if(!e)m=m|512u;}}}}if(N){S3B_CAP_C2();e=bU^y5;p=e^y8;e=p^y9;p=e^y18;e=p^y21;p=e^aY;e=p^aN;p=(bz^1)&(e^1);e=bN^p;if(e){S3B_CAP_C3();e=y9^aY;p=aK^y8;C=p^y14;p=C^y18;C=p^y21;p=C^e;C=aF^y5;D=C^y6;C=D^aN;D=C^e;e=(p^1)&D;p=a^y14;a=p^y15;p=a^e;if(!p){S3B_CAP_C4();a=y22^y24;e=E^a;a=y11^e;p=D^y18;C=p^e;e=(a^1)&C;p=a^y2;a=p^y5;p=a^y12;a=p^y16;p=a^ag;a=p^e;p=y2&a;C=bU^y2;D=C^p;if(!D){S3B_CAP_C5();p=a^y2;a=p^y5;p=a^y19;a=p^ag;p=aP^y16;D=p^ag;p=a&(D^1);a=C^y11;C=a^y12;a=C^y16;C=a^y17;a=C^y19;C=a^y22;a=C^y23;C=a^u;a=C^e;e=a^p;if(e){S3B_CAP_C6();a=y16^y17;e=a^p;a=aA^y15;p=a^y17;a=e&(p^1);e=y17^a;if(!e)m=m|1024u;}}}}}
if(be){S3B_CAP_C2();a=S^g;e=M&(a^1);a=y6^ad;p=ch^y5;C=p^y9;p=C^y18;C=p^y21;p=C^k;C=p^e;p=C^ad;C=(a^1)&(p^1);p=l^y6;D=p^C;if(!D){S3B_CAP_C3();p=k^e;e=a^y5;a=e^y9;e=a^y14;a=e^y18;e=a^y21;a=e^p;e=bx^y1;C=e^y19;e=C^ad;C=e^p;e=(a^1)&(C^1);a=r^y14;p=a^y22;a=p^e;if(a){S3B_CAP_C4();a=y23^y24;e=bt^y11;p=e^a;e=C^y18;r=e^y21;e=r^y22;r=e^a;a=(p^1)&(r^1);e=bg^y11;r=e^y12;e=r^y19;r=e^y20;e=r^y21;r=e^w;e=r^a;r=y2&e;e=ch^y2;C=e^r;if(!C){S3B_CAP_C5();r=p^y12;p=r^y16;r=p^y19;p=r^a;r=b^y16;C=r^j;r=C^w;w=p&r;p=e^y11;e=p^y12;p=e^y16;e=p^y17;p=e^y19;e=p^y21;p=e^y22;e=p^y23;p=e^a;a=p^w;if(a){S3B_CAP_C6();a=y16^y17;e=w^a;p=C^a;a=e&(p^1);e=y17^a;if(!e)m=m|2048u;}}}}}if(bi){S3B_CAP_C2();a=ac^ax;e=bu^y9;p=e^y14;e=p^y18;p=e^y21;e=p^a;p=bx^y1;r=p^y19;p=r^aE;r=p^a;a=e&r;e=R^y14;p=e^y15;e=p^a;if(e){S3B_CAP_C3();a=l^y7;e=a^y11;a=e^j;e=r^y18;p=e^y21;e=p^y23;p=e^y24;e=p^j;p=a&(e^1);e=bg^y11;r=e^y12;e=r^y19;r=e^y20;e=r^y21;r=e^K;e=r^p;r=y2&(e^1);e=cf^y2;w=e^y23;e=w^y24;w=e^j;e=w^t;t=e^K;e=t^aE;t=e^r;if(!t){S3B_CAP_C4();r=b^y16;t=r^y22;r=t^K;w=a^y12;a=w^y16;w=a^y19;a=w^p;
w=(r^1)&a;a=e^y11;e=a^y12;a=e^y16;e=a^y17;a=e^y19;e=a^y21;a=e^y23;e=a^p;a=e^w;if(!a){S3B_CAP_C5();a=y16^y17;e=w^a;p=t^a;a=e&(p^1);e=y17^a;if(!e)m=m|4096u;}}}}if(ae){S3B_CAP_C2();a=y9^U;e=bb^a;a=bq^y14;p=a^y18;a=p^y21;p=a^e;a=bE^y1;r=a^y19;a=r^y22;r=a^e;a=(p^1)&(r^1);e=aD^y14;p=e^y15;e=p^a;if(e){S3B_CAP_C3();a=r^y18;e=a^y22;a=e^y23;e=a^y24;a=e^u;e=a^E;a=Y^y7;p=a^y11;a=p^y21;p=a^y22;a=e&p;e=n^y15;r=e^y16;t=r^ap;r=p^y12;p=r^y16;r=p^y19;p=r^a;r=(t^1)&p;p=H^y5;w=p^y6;p=w^y11;w=p^y12;p=w^y17;w=p^E;p=w^v;w=p^ap;p=w^bk;w=p^a;p=w^r;if(p){S3B_CAP_C4();p=bg^y11;w=p^y12;p=w^y19;w=p^y20;p=w^ap;w=p^a;a=y2&(w^1);p=t^y1;t=p^y6;p=t^y20;t=p^y21;p=t^v;t=p^bk;p=t^a;if(p){S3B_CAP_C5();a=e^y17;e=y16^y17;p=e^r;e=p&(a^1);a=y17^e;if(!a)m=m|8192u;}}}}if(ai){S3B_CAP_C2();a=bA^y5;e=a^y8;a=e^y9;e=a^y18;a=e^y21;e=a^bb;a=e^bk;e=(bE^1)&a;a=bP^e;if(!a){S3B_CAP_C3();a=y9^bb;e=bq^y8;p=e^y14;e=p^y18;p=e^y21;e=p^a;p=aF^y5;r=p^y6;p=r^bk;r=p^a;a=(e^1)&(r^1);e=aD^y14;p=e^y15;e=p^a;if(e){S3B_CAP_C4();a=r^y18;e=a^y22;a=e^y23;e=a^y24;a=e^u;e=a^E;a=Y^y7;p=a^y11;a=p^y21;p=a^y22;a=e&p;e=y1^y2;
r=p^y2;t=r^y5;r=t^y12;t=r^y16;r=t^ap;t=r^a;r=e&(t^1);e=bA^y2;t=e^r;if(t){S3B_CAP_C5();r=aP^y16;t=r^ap;r=p^y12;p=r^y16;r=p^y19;p=r^a;r=t&(p^1);p=e^y1;e=p^y11;p=e^y12;e=p^y16;p=e^y17;e=p^y19;p=e^y22;e=p^y23;p=e^u;e=p^a;a=e^r;if(!a){S3B_CAP_C6();a=y16^y17;e=a^r;a=n^y15;n=a^y17;a=e&(n^1);e=y17^a;if(!e)m=m|16384u;}}}}}if(aL){S3B_CAP_C2();a=W^g;e=(a^1)&(M^1);a=y6^V;n=bV^y5;p=n^y9;n=p^y18;p=n^y21;n=p^x;p=n^e;n=p^V;p=(a^1)&(n^1);n=bH^p;if(n){S3B_CAP_C3();n=x^e;e=a^y5;a=e^y9;e=a^y14;a=e^y18;e=a^y21;a=e^n;e=bx^y1;p=e^y19;e=p^V;p=e^n;e=(a^1)&p;a=s^y14;n=a^y22;a=n^e;if(!a){S3B_CAP_C4();a=p^y18;e=a^y21;a=e^y22;e=a^y24;a=bt^y11;n=a^y24;a=(e^1)&n;e=y1^y2;p=bg^y11;r=p^y12;p=r^y19;r=p^y20;p=r^y21;r=p^z;p=r^a;r=e&p;e=bV^y2;p=e^r;if(!p){S3B_CAP_C5();p=q^y15;r=p^y16;s=r^z;r=n^y12;n=r^y16;r=n^y19;n=r^a;r=s&(n^1);n=e^y1;e=n^y11;n=e^y12;e=n^y16;n=e^y17;e=n^y19;n=e^y21;e=n^y22;n=e^y23;e=n^a;a=e^r;if(a){S3B_CAP_C6();a=p^y17;e=y16^y17;n=e^r;e=n&(a^1);a=y17^e;if(!a)m=m|32768u;}}}}}if(bj){S3B_CAP_C2();a=ca^y5;e=a^y8;a=e^y9;e=a^y18;a=e^y21;e=a^ak;a=e^ah;e=y6^ak;
n=(a^1)&e;a=bM^n;if(!a){S3B_CAP_C3();a=y5^y9;n=ah^a;a=e^y8;e=a^y14;a=e^y18;e=a^y21;a=e^n;e=d^y6;p=e^ak;e=p^n;n=a&e;a=Q^y14;p=a^y23;a=p^n;if(a){S3B_CAP_C4();a=y24^j;n=bt^y11;p=n^a;n=e^y18;e=n^y21;n=e^y22;e=n^a;a=p&e;e=P^y5;n=e^y11;e=n^y12;n=e^y15;e=n^y20;n=e^y22;e=n^y23;n=e^a;e=y2&(n^1);n=ca^y2;r=n^e;if(!r){S3B_CAP_C5();e=y15^y16;r=e^X;e=p^y12;p=e^y16;e=p^y18;p=e^y19;e=p^a;p=r&e;e=n^y11;n=e^y12;e=n^y16;n=e^y17;e=n^y18;n=e^y19;e=n^y21;n=e^y23;e=n^a;a=e^p;if(a){S3B_CAP_C6();a=y16^y17;e=a^p;a=R^y17;n=a^y23;a=e&(n^1);e=y17^a;if(e)m=m|65536u;}}}}}if(af){S3B_CAP_C2();a=aX^y5;e=a^y8;a=e^y9;e=a^y18;a=e^y21;e=a^aW;a=e^aJ;e=y6^aW;n=(a^1)&e;a=bN^n;if(a){S3B_CAP_C3();a=y5^y9;n=aJ^a;a=e^y8;e=a^y14;a=e^y18;e=a^y21;a=e^n;e=M^y6;p=e^aW;e=p^n;n=(a^1)&(e^1);a=aj^y14;p=a^y15;a=p^n;if(!a){S3B_CAP_C4();a=y22^y24;n=E^a;a=y11^n;p=e^y18;e=p^n;n=(a^1)&e;e=aV^y5;p=e^y11;e=p^y12;p=e^y15;e=p^y20;p=e^y23;e=p^u;p=e^n;e=y2&p;p=aX^y2;r=p^e;if(r){S3B_CAP_C5();e=y15^y16;r=e^al;e=a^y12;a=e^y16;e=a^y18;a=e^y19;e=a^n;a=r&(e^1);e=p^y11;p=e^y12;e=p^y16;p=e^y17;e=p^y18;p=e^y19;
e=p^y22;p=e^y23;e=p^u;p=e^n;e=p^a;if(!e){S3B_CAP_C6();e=y16^y17;n=e^a;a=an^y15;e=a^y17;a=n&e;e=y17^a;if(e)m=m|131072u;}}}}}if(ao){S3B_CAP_C2();a=y6^av;e=bJ^y5;n=e^y8;e=n^y9;n=e^y15;e=n^aw;n=e^F;e=a&(n^1);n=bG^e;if(!n){S3B_CAP_C3();e=y5^y9;n=aw^e;e=a^y8;a=e^y14;e=a^y18;a=e^y21;e=a^n;a=d^y6;p=a^av;a=p^n;n=e&(a^1);e=b^y14;p=e^y15;e=p^n;if(e){S3B_CAP_C4();e=l^y7;n=e^y11;e=n^j;n=a^y18;a=n^y21;n=a^y23;a=n^y24;n=a^j;a=e&(n^1);e=y1^y2;n=P^y5;p=n^y11;n=p^y12;p=n^y15;n=p^y20;p=n^X;n=p^a;p=n^F;r=e&p;e=bW^y2;p=e^r;if(!p){S3B_CAP_C5();e=y15^y16;p=e^F;e=n^y2;n=e^y5;e=n^y15;n=e^y19;e=n^y22;n=p&e;e=aq^y5;p=e^y6;e=p^y11;p=e^y12;e=p^y17;p=e^y20;e=p^av;p=e^A;e=p^a;a=e^n;if(a){S3B_CAP_C6();a=y16^y17;e=a^n;a=R^y17;n=a^y22;a=e&n;e=y17^a;if(e)m=m|1048576u;}}}}}if(bl){S3B_CAP_C2();a=y6^ba;e=bd^y5;n=e^y8;e=n^y9;n=e^y18;e=n^y21;n=e^ba;e=n^aS;n=a&(e^1);e=bP^n;if(!e){S3B_CAP_C3();e=y5^y9;n=aS^e;e=a^y8;a=e^y14;e=a^y18;a=e^y21;e=a^n;a=M^y6;p=a^ba;a=p^n;n=(e^1)&a;e=as^y14;p=e^y15;e=p^n;if(e){S3B_CAP_C4();e=a^y18;a=e^y22;e=a^y23;a=e^y24;e=a^u;a=e^E;e=Y^y7;n=e^y11;
e=n^y21;n=e^y22;e=a&n;a=y1^y2;p=bf^y5;r=p^y11;p=r^y12;r=p^y15;p=r^y20;r=p^e;p=r^c;r=a&p;a=bd^y2;p=a^r;if(p){S3B_CAP_C5();a=y15^y16;p=a^c;a=n^y12;n=a^y16;a=n^y18;n=a^y19;a=n^e;n=p&a;a=br^y2;p=a^y5;a=p^y6;p=a^y11;a=p^y12;p=a^y16;a=p^y17;p=a^ba;a=p^i;p=a^e;a=p^n;if(!a){S3B_CAP_C6();a=y16^y17;e=a^n;a=f^y15;n=a^y17;a=e&n;e=y17^a;if(e)m=m|2097152u;}}}}}if(aC){S3B_CAP_C2();a=y6^y9;e=ab^aG;n=ah^a;a=e^n;e=T^y14;n=e^a;e=d^y8;p=e^a;a=n&p;e=Q^y14;n=e^y23;e=n^a;if(!e){S3B_CAP_C3();a=y24^j;e=bt^y11;n=e^a;e=p^y18;p=e^y21;e=p^y22;p=e^a;a=n&p;e=y1^y2;p=aU^y11;r=p^y12;p=r^y19;r=p^y20;p=r^y22;r=p^X;p=r^a;r=e&p;e=cc^y2;p=e^y19;e=p^j;p=e^aG;e=p^V;p=e^X;e=p^B;p=e^r;if(p){S3B_CAP_C4();e=R^y16;p=e^y23;e=p^X;r=n^y12;n=r^y16;r=n^y18;n=r^y19;r=n^a;a=e&r;e=r^y6;n=e^y16;e=n^y17;n=e^y20;e=n^y23;n=e^aG;e=n^A;n=e^X;e=n^a;if(e){S3B_CAP_C5();e=y16^y17;n=a^e;a=p^e;e=n&a;a=y17^e;if(a)m=m|16777216u;}}}}if(L){S3B_CAP_C2();a=y9^au;e=aJ^a;a=bz^y14;n=a^y18;a=n^y21;n=a^e;a=M^y6;p=a^y8;a=p^aN;p=a^e;a=(n^1)&(p^1);e=aj^y14;n=e^y15;e=n^a;if(e){S3B_CAP_C3();a=y22^y24;e=E^a;a=y11^e;n=p^y18;
p=n^e;e=(a^1)&p;n=y1^y2;p=bg^y11;r=p^y12;p=r^y18;r=p^y19;p=r^y20;r=p^al;p=r^e;r=n&p;n=bo^y6;p=n^y16;n=p^y20;p=n^y21;n=p^y24;p=n^E;n=p^r;if(n){S3B_CAP_C4();n=an^y15;p=n^y16;r=p^al;p=a^y12;a=p^y16;p=a^y18;a=p^y19;p=a^e;a=(r^1)&(p^1);p=aV^y2;r=p^y6;p=r^y11;r=p^y12;p=r^y16;r=p^y17;p=r^y19;r=p^aN;p=r^i;r=p^e;e=r^a;if(e){S3B_CAP_C5();e=n^y17;n=y16^y17;p=n^a;a=p&(e^1);e=y17^a;if(e)m=m|33554432u;}}}}if(aR){S3B_CAP_C2();a=bX^y8;e=a^y9;a=e^y18;e=a^y21;a=e^aN;e=a^aJ;a=aK&e;e=bN^a;if(e){S3B_CAP_C3();a=y9^aJ;e=bz^y8;n=e^y14;e=n^y18;n=e^y21;e=n^a;n=M^y6;p=n^aN;n=p^a;a=(e^1)&(n^1);e=aj^y14;p=e^y15;e=p^a;if(e){S3B_CAP_C4();a=y22^y24;e=E^a;a=n^y18;n=a^e;a=y11^e;e=n&(a^1);n=a^y2;a=n^y5;n=a^y12;a=n^y16;n=a^al;a=n^e;n=y2&a;p=bX^y2;r=p^n;if(r){S3B_CAP_C5();n=aP^y16;r=n^al;n=a^y2;a=n^y5;n=a^y18;a=n^y19;n=a^al;a=r&n;n=p^y11;p=n^y12;n=p^y16;p=n^y17;n=p^y18;p=n^y19;n=p^y22;p=n^y23;n=p^u;p=n^e;e=p^a;if(!e){S3B_CAP_C6();e=y16^y17;n=e^a;a=an^y15;e=a^y17;a=n&(e^1);e=y17^a;if(e)m=m|67108864u;}}}}}if(bn){S3B_CAP_C2();a=S^g;e=(aF^1)&(a^1);a=aZ^ad;n=cb^y9;p=n^y18;n=p^y21;p=n^k;
n=p^ad;p=n^e;n=a&p;a=l^y6;p=a^n;if(!p){S3B_CAP_C3();a=y6^y9;n=k^ad;k=e^a;a=n^k;e=T^y14;k=e^a;e=d^y8;n=e^a;a=(k^1)&n;e=o^y14;k=e^y22;e=k^a;if(!e){S3B_CAP_C4();a=y23^y24;e=bt^y11;k=e^a;e=n^y18;n=e^y21;e=n^y22;n=e^a;a=(k^1)&(n^1);e=aU^y11;n=e^y12;e=n^y19;n=e^y20;e=n^y22;n=e^h;e=n^a;n=y2&(e^1);e=cb^y2;o=e^n;if(o){S3B_CAP_C5();e=R^y16;n=e^j;e=n^h;o=k^y12;k=o^y16;o=k^y18;k=o^y19;o=k^a;k=e&o;e=J^y6;o=e^y11;e=o^y12;o=e^y17;e=o^ad;o=e^A;e=o^h;h=e^a;a=h^k;if(!a){S3B_CAP_C6();a=y16^y17;e=k^a;h=n^a;a=e&(h^1);e=y17^a;if(e)m=m|134217728u;}}}}}if(bw){S3B_CAP_C2();a=y6^y9;e=ac^aE;h=aw^a;a=e^h;e=T^y14;h=e^a;e=d^y8;k=e^a;a=h&(k^1);e=b^y14;b=e^y15;e=b^a;if(!e){S3B_CAP_C3();a=l^y7;b=a^y11;a=b^j;b=k^y18;e=b^y21;b=e^y23;e=b^y24;b=e^j;e=a&(b^1);b=aU^y11;h=b^y12;b=h^y19;h=b^y20;b=h^y22;h=b^F;b=h^e;h=y2&b;b=bJ^y2;k=b^y23;b=k^y24;k=b^j;b=k^aE;j=b^F;b=j^h;if(!b){S3B_CAP_C4();b=R^y16;h=b^y22;b=h^F;j=a^y12;a=j^y16;j=a^y18;a=j^y19;j=a^e;a=(b^1)&j;b=j^y6;e=b^y16;b=e^y17;e=b^y20;b=e^y23;e=b^aE;b=e^A;e=b^F;b=e^a;if(!b){S3B_CAP_C5();b=y16^y17;e=a^b;a=h^b;b=e&(a^1);a=y17^b;
if(a)m=m|268435456u;}}}}if(G){S3B_CAP_C2();a=y6^y9;b=U^bk;e=aS^a;a=b^e;b=T^y14;e=b^a;b=M^y8;h=b^a;a=(e^1)&h;b=as^y14;e=b^y15;b=e^a;if(!b){S3B_CAP_C3();a=h^y18;b=a^y22;a=b^y23;b=a^y24;a=b^u;b=a^E;a=Y^y7;e=a^y11;h=e^y21;e=h^y22;h=b&e;b=bg^y11;j=b^y12;b=j^y18;j=b^y19;b=j^y20;j=b^c;b=j^h;j=y2&b;b=a^y6;a=b^y16;b=a^y20;a=b^y22;b=a^bk;a=b^i;b=a^c;a=b^j;if(a){S3B_CAP_C4();a=f^y15;j=a^y16;k=j^c;j=e^y12;e=j^y16;j=e^y18;e=j^y19;j=e^h;e=(k^1)&j;j=b^y11;b=j^y12;j=b^y16;b=j^y17;j=b^y18;b=j^y19;j=b^y22;b=j^y23;j=b^u;b=j^h;h=b^e;if(h){S3B_CAP_C5();b=a^y17;a=y16^y17;h=a^e;a=h&(b^1);b=y17^a;if(b)m=m|536870912u;}}}}if(aH){S3B_CAP_C2();a=bY^y8;b=a^y9;a=b^y18;b=a^y21;a=b^bk;b=a^aS;a=bq&(b^1);b=bP^a;if(!b){S3B_CAP_C3();a=y6^y9;b=bk^aS;e=a^b;a=T^y8;b=a^y14;a=b^e;b=M^e;e=(a^1)&b;a=as^y14;h=a^y15;a=h^e;if(!a){S3B_CAP_C4();a=b^y18;b=a^y22;a=b^y23;b=a^y24;a=b^u;b=a^E;a=Y^y7;e=a^y11;a=e^y21;e=a^y22;a=b&e;b=y1^y2;h=e^y2;e=h^y5;h=e^y12;e=h^y16;h=e^c;e=h^a;h=b&(e^1);b=bY^y2;j=b^h;if(!j){S3B_CAP_C5();b=aP^y16;h=b^c;b=e^y2;e=b^y5;b=e^y18;e=b^y19;b=e^c;c=(h^1)&(b^1);b=bv^y2;e=b^y6;b=e^y11;e=b^y12;b=e^y16;e=b^y17;b=e^y19;e=b^bk;b=e^i;e=b^a;a=e^c;if(a){S3B_CAP_C6();a=y16^y17;b=a^c;a=f^y15;c=a^y17;a=b&(c^1);b=y17^a;
if(b)m=m|1073741824u;}}}}}if(aM){S3B_CAP_C2();a=W^g;b=(a^1)&aF;a=aZ^V;c=cc^y9;e=c^y18;c=e^y21;e=c^x;c=e^V;e=c^b;c=a&e;a=bH^c;if(a){S3B_CAP_C3();a=y6^y9;c=x^V;e=b^a;a=c^e;b=T^y14;c=b^a;b=d^y8;d=b^a;a=(c^1)&(d^1);c=q^y14;e=c^y22;c=e^a;if(c){S3B_CAP_C4();a=d^y18;c=a^y21;a=c^y22;c=a^y24;a=bt^y11;d=a^y24;a=(c^1)&d;c=y1^y2;e=Z^y2;f=e^y11;e=f^y12;f=e^y16;e=f^y19;f=e^V;e=f^a;f=c&(e^1);c=cc^y2;e=c^f;if(e){S3B_CAP_C5();c=b^y16;b=c^y24;c=b^B;e=d^y12;d=e^y16;e=d^y18;d=e^y19;e=d^a;d=c&(e^1);c=aa^y2;e=c^y6;c=e^y11;e=c^y12;c=e^y16;e=c^y17;c=e^V;e=c^A;c=e^a;a=c^d;if(!a){S3B_CAP_C6();a=y16^y17;c=d^a;d=b^a;a=c&(d^1);b=y17^a;if(b)m=m|2147483648u;}}}}}return m;}
static __attribute__((noinline)) u32 s15_yb_core_3(u32 y_hi) {
u8 y1=((y_hi>>1u)&1u),y2=((y_hi>>2u)&1u),y5=((y_hi>>5u)&1u),y6=((y_hi>>6u)&1u),y7=((y_hi>>7u)&1u),y8=((y_hi>>8u)&1u);u8 y9=((y_hi>>9u)&1u),y11=((y_hi>>11u)&1u),y12=((y_hi>>12u)&1u),y14=((y_hi>>14u)&1u),y15=((y_hi>>15u)&1u),y16=((y_hi>>16u)&1u);u8 y17=((y_hi>>17u)&1u),y18=((y_hi>>18u)&1u),y19=((y_hi>>19u)&1u),y20=((y_hi>>20u)&1u),y21=((y_hi>>21u)&1u),y22=((y_hi>>22u)&1u);u8 y23=((y_hi>>23u)&1u),y24=((y_hi>>24u)&1u);
u32 m;
u8 a,b,c,d,e,f,g,h,i,j,k,l,n,o,p,q,r,s,t,u,v,w,x,z,A,B,C,D,E,F,G,H,J,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,an,ao,ap,aq,ar,as,at,au,av,aw,ax,az,aA,aB,aC,aD,aE,aF,aG,aH,aJ,aK,aL,aM,aN,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,bz,bA,bB,bC,bD,bE,bF,bG,bH,bJ,bK,bL,bM,bN,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,ca,cb,cc,cd,ce,cf,cg,ch,ci,cj,ck,cl,cn,co,cp,cq,cr,cs,ct,cu,cv,cw,cx,cz,cA,cB,cC;
a=y19^y5;b=y22^a;c=y18^y1;d=y15^b;e=y21^y24;f=y18^y5;g=y22^f;f=y1^d;h=y7^e;i=c^d;d=c^e;e=y18^y19;j=y1^a;k=y21^g;l=y21^i;n=y23^h;o=y23^d;p=a^c;a=y21^b;c=y21^f;q=y22&y23;r=e&g;s=j&i;i=(y21^1)&(y22^1);t=e&k;k=j&l;j=(y7^1)&(n^1);l=(y1^1)&o;u=(y7^1)&h;v=y1&(d^1);w=(y19^1)&b;x=p&(f^1);f=(y19^1)&a;z=p&(c^1);c=h^q;A=d^q;B=y20^y2;C=y16^B;B=y22^q;D=g^y8;E=d^l;F=s^C;G=x^C;C=n^B;H=o^B;J=j^D;j=y19^y20;K=j^r;L=y1^E;M=L^F;N=u^D;u=o^y5;P=u^y19;u=P^v;Q=u^F;u=y20^w;R=E^G;S=a^y22;T=S^y23;S=T^y24;T=S^v;S=T^G;T=(y7^1)&(c^1);c=y1&(A^1);U=y23&(i^1);V=(y7^1)&(C^1);W=(y1^1)&(H^1);X=(y5^1)&J;Y=K&(M^1);Z=(y5^1)&N;aa=K&(Q^1);ab=(u^1)&(R^1);ac=(u^1)&S;ad=h^U;h=d^U;ae=D^T;af=K^e;ag=D^V;D=j^w;ah=y15^y23;ai=y18^ah;aj=y8^q;ak=q^ai;al=P^aj;P=Q^v;Q=c^l;an=W^y22;ao=W^ai;ai=i^U;ap=ak^Q;Q=ak^an;ak=ae^y5;an=a^y1;a=an^y24;aq=a^aj;a=y8^T;T=y15^y21;aj=T^y24;T=aj^c;aj=T^P;T=ag^y5;ar=y8^V;V=y18^al;as=F^ao;F=n^ai;at=o^ai;ai=M^ap;M=P^Q;P=y22^y23;au=P^al;P=G^y5;av=P^y19;P=av^c;av=P^ah;P=G^y1;G=P^ao;P=R^ap;R=S^v;S=R^Q;Q=y5&ak;R=(aq^1)&(a^1);ah=K&aj;aj=(y7^1)&ad;ad=y1&h;ak=y5&T;T=(ar^1)&V;
ao=K&(as^1);K=(y7^1)&(F^1);ap=(y1^1)&(at^1);as=(y5^1)&(ae^1);ae=af&ai;aw=(y5^1)&(ag^1);ag=af&M;af=(au^1)&(a^1);a=(u^1)&(av^1);av=(ar^1)&al;ar=(u^1)&(G^1);u=D&P;G=D&(S^1);D=j^t;ax=e^D;e=j^f;j=y2^y16;az=y20^j;j=y23^i;aA=y8^y18;aB=y5^y19;aC=y15^az;aD=y21^y22;aE=y22^y24;aF=y1^aB;aG=U^aE;aE=ad^j;aH=y6^y9;aJ=aA^aH;aK=aF^aG;aL=y18^aC;aM=ap^j;aN=aA^aD;aP=y1^z;aQ=k^aE;aR=aw^aJ;aS=z^aB;aB=aD^aL;aT=y8^aK;aU=y21^y14;aV=aj^aN;aW=y1^y19;aX=y24^y23;aY=k^aM;aZ=K^aN;ba=y6^as;bb=c^aC;bc=T^aR;bd=q^aX;aX=aA^aK;aA=aC^aG;be=aF^aQ;bf=aE^aS;bg=aJ^bb;bb=aM^aP;aM=y8^aj;aj=aB^be;bh=y8^K;K=j^aT;bi=aB^aY;bj=r^R;bk=bj^s;bj=bk^aW;bk=bj^bg;bj=y5^aV;bl=aQ^aA;aQ=az^be;be=y5^aU;bn=be^bc;be=aW^bc;bc=be^bd;bo=y5^aZ;bp=k^ap;bq=bp^aC;bp=bq^aK;aK=az^aY;aY=y20^f;br=aC^aD;aC=br^bf;aD=j^aX;br=aB^bb;aB=y5^ba;bs=w^af;bt=bs^x;bs=bt^bg;bt=aE^aP;aE=bt^aA;aA=y18^az;aP=aA^bf;aA=av^aR;aR=aA^aU;aA=y8^aw;aU=aA^av;aA=aU^aF;aF=aA^aH;aA=aF^bd;aH=ap^aG;aU=aH^aL;aH=aU^aS;aS=az^bb;az=y5&aV;aU=aT&(aM^1);aV=D&(aj^1);aj=y5&aZ;aZ=(bh^1)&K;bb=D&bi;D=(ba^1)&(bk^1);ba=(y5^1)&(bj^1);bf=ax&bl;bi=ax&(aQ^1);
aQ=bn&bc;bj=(y5^1)&(bo^1);bl=ax&(bp^1);bo=ax&(aK^1);ax=aX&(aM^1);aK=(aY^1)&aC;aC=(bh^1)&aD;aM=(aY^1)&br;aY=aB&(bs^1);aB=e&aE;aE=e&(aP^1);aP=aR&aA;bh=e&aH;bp=e&aS;e=aG^y11;aG=j^e;j=y6^y9;aS=y21^j;j=aU^ba;br=ba^ax;bt=y1^y19;bu=aZ^bj;bv=bj^aC;bw=aW^y8;aW=y6^ba;bx=y21^y5;bz=bg^c;bg=ad^bz;bA=bn^T;bn=aw^aR;aR=aw^bA;bA=y5^aS;bB=aJ^bt;aJ=av^bn;bC=aS^bw;bw=bx^bB;bx=j^bC;bD=t^aU;bE=bD^k;bD=bE^bt;bt=bD^bg;bD=j^aR;bE=aX^j;j=bE^bA;aX=bu^bC;bE=bu^aR;bF=aD^bu;bu=bF^bA;bA=br^bw;bF=y5^aW;bG=f^ax;bH=bG^z;bG=bH^bg;bg=br^aJ;bH=aT^aS;aT=bH^br;br=bv^bw;bJ=bv^aJ;bK=K^aS;K=bK^bv;aS=(e^1)&(bx^1);bv=(aW^1)&(bt^1);bx=(bD^1)&(j^1);j=aX&aG;bL=(bE^1)&(bu^1);bu=bA&(e^1);bA=bF&(bG^1);bE=(bg^1)&(aT^1);bM=(br^1)&aG;bN=(bJ^1)&(K^1);bJ=y6^y24;bP=y20^y2;bQ=y16^bP;bP=bJ^bQ;bR=y5^y15;bS=y19^bR;bT=y22^y21;bU=U^bP;bV=y6^bQ;bQ=y15^y1;bW=q^bP;bP=r^s;bX=ad^bU;bY=y1^y14;bZ=y23^i;ca=y7^y21;cb=y18^bS;cc=w^x;cd=f^z;ce=bJ^ca;ca=bT^bV;bV=y5^y1;cf=t^k;cg=ap^bU;bU=bZ^cg;cg=y19^y18;ch=q^ce;ci=c^Q;cj=U^ce;ck=az^bX;cl=y22^y23;cn=W^ak;co=aj^bU;cp=ba^bT;cq=l^X;cr=bj^bT;cs=v^Z;ct=bS^bY;cu=bQ^bW;
cv=bP^ca;cw=bX^cp;bX=bY^cb;bY=cc^ca;ca=cl^cn;cl=y20^ah;ah=bS^bW;cn=ah^bP;ah=cn^ci;cn=y20^aV;aV=bS^cf;cp=aV^ck;cx=y20^ao;ao=bP^cu;bP=ao^ca;ao=y20^bb;bb=bQ^cf;cz=bb^co;bb=y20^ae;ae=D^ch;D=y20^bf;bf=bv^cj;bv=y20^bi;bi=cf^cw;cf=y20^Y;Y=bV^cq;cA=Y^cv;Y=y20^ag;ag=aQ^ct;aQ=y20^bl;bl=bL^ct;cB=y20^bo;bo=y8^y9;cC=bo^y14;bo=cC^y18;cC=bo^U;bo=cC^aZ;cC=bo^bL;bo=cC^bJ;bJ=bo^bR;bo=bJ^bZ;bJ=bo^cr;bo=y20^aa;aa=y19^cs;bL=aa^cv;aa=y20^a;a=cc^ci;bR=a^cu;a=y20^aK;aK=bQ^cd;bQ=aK^ck;bZ=y20^ar;ar=bW^cb;bW=ar^cc;cc=bW^ca;ca=y20^aM;aM=cb^cd;cb=aM^co;aM=y20^u;u=aY^ch;aY=y20^aB;aB=bA^cj;bA=y20^aE;aE=cd^bV;ci=aE^cg;aE=ci^cw;ck=y20^ab;ab=cg^cq;cg=ab^bY;ab=y20^G;G=aP^bX;aP=y20^bh;bh=bN^bX;bN=y20^bp;bp=cd^bU;bU=bp^cr;cd=y20^ac;ac=bV^cs;co=ac^bY;ac=((cl|ah))^1;cl=(((cn^1)|cp))^1;cn=((cx|bP))^1;cq=(((ao^1)|(cz^1)))^1;ao=((bb|ae))^1;ae=(((D^1)|(bf^1)))^1;D=((bv|bi))^1;bb=(((cf^1)|(cA^1)))^1;bf=((Y|ag))^1;Y=(((aQ^1)|bl))^1;ag=((cB|bJ))^1;aQ=(((bo^1)|(bL^1)))^1;bl=((aa|(bR^1)))^1;aa=(((a^1)|(bQ^1)))^1;a=((bZ|cc))^1;bo=(((ca^1)|(cb^1)))^1;bv=((aM|u))^1;
u=(((aY^1)|(aB^1)))^1;aB=((bA|aE))^1;aM=(((ck^1)|cg))^1;aY=((ab|G))^1;G=(((aP^1)|bh))^1;ab=((bN|(bU^1)))^1;aP=(((cd^1)|(co^1)))^1;m=0u;if(ac){S3B_CAP_C2();ac=y5^y6;bA=ac^Q;ac=bk^y1;bk=ac^y5;ac=bk^y21;bk=ac^y24;ac=bk^q;bk=bA&(ac^1);ac=ch^bk;if(!ac){S3B_CAP_C3();ac=Q^R;bk=aJ^ac;bA=au^y6;bJ=bA^y9;bA=bJ^y21;bJ=bA^ac;ac=bk&bJ;bk=ct^ac;if(!bk){S3B_CAP_C4();ac=bT^y11;bk=ac^y24;ac=bk^q;bk=bC^y5;bA=bk^Q;bk=bA^R;bA=ac&(bk^1);bk=y1^y2;bJ=bk^c;bk=ar^y6;ar=bk^y11;bk=ar^y12;ar=bk^y19;bk=ar^y20;ar=bk^y21;bk=ar^bA;ar=bk^s;bk=bJ&(ar^1);ar=ah^y2;bJ=ar^bk;if(!bJ){S3B_CAP_C5();bk=ac^y12;ac=bk^y16;bk=ac^y19;ac=bk^bA;bk=y15^y16;bJ=bk^s;bk=(ac^1)&bJ;ac=ar^y1;ar=ac^y11;ac=ar^y12;ar=ac^y16;ac=ar^y17;ar=ac^y19;ac=ar^y21;ar=ac^y23;ac=ar^c;ar=ac^bA;ac=ar^bk;if(!ac){S3B_CAP_C6();ac=p^y17;ar=ac^y22;ac=y16^y17;bA=ac^bk;ac=(ar^1)&bA;ar=y17^ac;if(!ar)m=m|1u;}}}}}if(cl){S3B_CAP_C2();ac=y5^y6;ar=ac^az;ac=bt^y1;bk=ac^y5;ac=bk^y21;bk=ac^y24;ac=bk^U;bk=ar&ac;ac=cj^bk;if(ac){S3B_CAP_C3();ac=az^aU;ar=aJ^ac;bk=bH^y18;bt=bk^ac;ac=(ar^1)&bt;ar=ct^ac;if(!ar){
S3B_CAP_C4();ac=bC^y5;ar=ac^az;ac=ar^aU;ar=(e^1)&ac;ac=y1^y2;bk=ac^ad;ac=aL^y5;aL=ac^y11;ac=aL^y12;aL=ac^y20;ac=aL^y21;aL=ac^y24;ac=aL^U;aL=ac^ar;ac=aL^k;aL=bk&ac;ac=cp^y2;bk=ac^aL;if(!bk){S3B_CAP_C5();aL=e^y12;bk=aL^y16;aL=bk^y19;bk=aL^ar;aL=y15^y16;bt=aL^k;aL=bk&bt;bk=ac^y1;ac=bk^y11;bk=ac^y12;ac=bk^y16;bk=ac^y17;ac=bk^y19;bk=ac^y22;ac=bk^y23;bk=ac^i;ac=bk^ad;bk=ac^ar;ac=bk^aL;if(!ac){S3B_CAP_C6();ac=an^y17;ar=ac^y18;ac=y16^y17;bk=ac^aL;ac=(ar^1)&bk;ar=y17^ac;if(!ar)m=m|2u;}}}}}if(cn){S3B_CAP_C2();ac=aJ^ak;ar=ac^T;ac=bc^y5;aL=ac^ak;ac=aL^aw;aL=ar&(ac^1);ac=ct^aL;if(!ac){S3B_CAP_C3();ac=y5^y6;ar=ac^ak;ac=bP^y8;aL=ac^y9;ac=aL^y18;aL=ac^y21;ac=aL^ak;aL=ac^T;ac=ar&(aL^1);ar=C^y6;aL=ar^ac;if(!aL){S3B_CAP_C4();ac=bC^y5;ar=ac^ak;ac=ar^T;ar=bd^y11;aL=ar^y21;ar=ac&aL;ac=y1^y2;bc=ac^W;ac=M^y5;bk=ac^y11;ac=bk^y12;bk=ac^y18;bt=bk^y20;bk=bt^y23;bt=bk^W;bk=bt^ar;bt=bc&bk;bc=bP^y2;bk=bc^bt;if(!bk){S3B_CAP_C5();bc=aL^y12;aL=bc^y16;bc=aL^y19;aL=bc^ar;bc=bS^y1;bk=bc^y16;bc=bk^s;bk=(aL^1)&bc;aL=ac^y1;ac=aL^y2;aL=ac^y6;ac=aL^y16;aL=ac^y17;ac=aL^r;
aL=ac^W;ac=aL^ak;aL=ac^ar;ac=aL^bk;if(!ac){S3B_CAP_C6();ac=y16^y17;ar=ac^bk;ac=p^y17;aL=ac^y22;ac=ar&aL;ar=y17^ac;if(!ar)m=m|16u;}}}}}if(cq){S3B_CAP_C2();ac=aj^aZ;ar=aJ^ac;aL=bK^y18;bc=aL^ac;ac=(ar^1)&bc;ar=ct^ac;if(!ar){S3B_CAP_C3();ac=y5^y6;ar=ac^aj;ac=cz^y8;aL=ac^y9;ac=aL^y18;aL=ac^y21;ac=aL^aj;aL=ac^aZ;ac=ar&(aL^1);ar=F^y6;aL=ar^ac;if(!aL){S3B_CAP_C4();ac=aX^y5;ar=ac^aj;ac=ar^bj;ar=(ac^1)&aG;ac=y1^y2;aL=ac^ap;ac=at^y2;aX=ac^y11;ac=aX^y12;aX=ac^y15;ac=aX^y16;aX=ac^y19;ac=aX^k;aX=ac^ar;ac=aL&aX;aL=cz^y2;aX=aL^ac;if(aX){S3B_CAP_C5();ac=aG^y12;aL=ac^y16;ac=aL^y19;aL=ac^ar;ac=aV^y1;ar=ac^y16;ac=ar^t;ar=(aL^1)&ac;ac=aL^y6;aL=ac^y15;ac=aL^y16;aL=ac^y17;ac=aL^y20;aL=ac^y23;ac=aL^i;aL=ac^t;ac=aL^k;aL=ac^aj;ac=aL^ar;if(ac){S3B_CAP_C6();ac=y16^y17;aL=ac^ar;ac=an^y17;ar=ac^y18;ac=aL&ar;ar=y17^ac;if(!ar)m=m|32u;}}}}}if(ao){S3B_CAP_C2();ac=R^as;R=aR^ac;ao=bB^y22;ar=ao^y24;ao=ar^q;ar=ao^ac;ao=R&(ar^1);R=ct^ao;if(!R){S3B_CAP_C3();R=ac^bC;ac=bT^y11;ao=ac^y24;ac=ao^q;ao=ac&R;R=A^y2;ar=R^c;R=M^y5;M=R^y11;R=M^y12;M=R^y18;R=M^y20;M=R^y22;R=M^W;
M=R^ao;R=ar&M;ar=ah^y1;ah=ar^y2;ar=ah^y21;ah=ar^y24;ar=ah^q;ah=ar^Q;ar=ah^as;ah=ar^R;if(!ah){S3B_CAP_C4();R=ac^y12;ac=R^y16;R=ac^y19;ac=R^ao;R=bS^y1;ah=R^y16;R=ah^s;ah=(ac^1)&R;R=M^y1;M=R^y2;R=M^y5;M=R^y6;R=M^y16;M=R^y17;R=M^y19;M=R^y20;R=M^y23;M=R^r;R=M^as;M=R^ah;if(M){S3B_CAP_C5();M=y16^y17;R=M^ah;M=p^y17;ac=M^y22;M=R&(ac^1);R=y17^M;if(!R)m=m|256u;}}}}if(ae){S3B_CAP_C2();M=ct^bx;if(!M){S3B_CAP_C3();M=h^y2;R=ad^M;ac=y11^y12;ae=ac^y15;ac=ae^y16;ae=ac^y19;ac=ae^k;ae=ac^aS;ac=ae^M;M=(R^1)&(ac^1);R=aV^y1;ac=R^y6;ae=ac^y16;ac=ae^y20;ae=ac^y21;ac=ae^ad;ae=ac^ba;ac=ae^M;if(ac){S3B_CAP_C4();M=e^y12;ac=M^y16;M=ac^y19;ac=M^aS;M=R^y16;R=M^t;M=ac&R;R=aG^y5;ac=R^y6;R=ac^y12;ac=R^y15;R=ac^y17;ac=R^y18;R=ac^y20;ac=R^t;R=ac^k;ac=R^ba;R=ac^aS;ac=R^M;if(ac){S3B_CAP_C5();R=y16^y17;ac=R^M;M=an^y17;R=M^y18;M=ac&(R^1);R=y17^M;if(!R)m=m|512u;}}}}if(D){S3B_CAP_C2();D=bi^y5;M=D^y8;D=M^y9;M=D^y18;D=M^y21;M=D^aU;D=M^ba;M=(aW^1)&(D^1);D=cj^M;if(D){S3B_CAP_C3();D=bD^y15;M=D^y22;D=M^y24;M=D^U;D=M^bx;if(!D){S3B_CAP_C4();D=y1^y2;M=D^ad;D=e^y2;R=D^y5;D=R^y12;R=D^y16;D=R^k;R=D^aS;
D=M&(R^1);M=bi^y2;ac=M^D;if(ac){S3B_CAP_C5();D=R^y2;R=D^y5;D=R^y19;R=D^k;D=aN^y8;ac=D^y16;D=ac^k;ac=(R^1)&(D^1);D=M^y1;M=D^y11;D=M^y12;M=D^y16;D=M^y17;M=D^y19;D=M^y22;M=D^y23;D=M^i;M=D^ad;D=M^aS;M=D^ac;if(M){S3B_CAP_C6();D=y16^y17;M=D^ac;D=an^y17;R=D^y18;D=M&R;M=y17^D;if(!M)m=m|1024u;}}}}}if(bb){S3B_CAP_C2();D=B^V;M=J^g;R=D&(M^1);D=y6^X;M=cA^y5;V=M^y8;M=V^y9;V=M^y18;M=V^y21;V=M^R;M=V^X;V=(D^1)&(M^1);D=n^y6;M=D^V;if(!M){S3B_CAP_C3();D=R^X;M=aR^D;R=bB^y22;V=R^y23;R=V^y24;V=R^D;R=(M^1)&V;M=ct^R;if(M){S3B_CAP_C4();M=D^bC;D=bT^y11;R=D^y23;D=R^y24;R=(D^1)&M;M=D^y1;D=M^y2;M=D^y12;D=M^y16;M=D^y19;D=M^s;M=D^R;D=E^y2;E=D^y23;D=(M^1)&E;E=cA^y2;R=E^D;if(!R){S3B_CAP_C5();D=M^y1;E=D^y2;D=E^s;M=p^y16;R=M^y22;M=R^s;V=(D^1)&M;D=E^y5;E=D^y6;D=E^y16;E=D^y17;D=E^y18;E=D^y20;D=E^y22;E=D^y23;D=E^r;E=D^X;D=E^V;if(!D){S3B_CAP_C6();D=y16^y17;E=V^D;M=R^D;D=E&(M^1);E=y17^D;if(!E)m=m|2048u;}}}}}if(bf){S3B_CAP_C2();D=y6^aw;E=bz^y5;M=E^r;E=M^s;M=E^W;E=M^T;M=(D^1)&E;D=C^y6;E=D^M;if(!E){S3B_CAP_C3();D=be^y18;E=D^y21;D=bd^y11;M=D^y21;D=(E^1)&M;E=H^y2;R=E^W;E=ai^y5;T=E^y11;E=T^y12;
T=E^y18;E=T^y20;T=E^y22;E=T^c;T=E^D;E=(R^1)&(T^1);R=cv^y2;T=R^y15;R=T^y22;V=R^W;R=V^aw;V=R^E;if(V){S3B_CAP_C4();E=M^y12;M=E^y16;E=M^y19;M=E^D;E=y15^y16;R=E^s;E=(M^1)&R;M=T^y1;R=M^y11;M=R^y12;R=M^y16;M=R^y17;R=M^y18;M=R^y19;R=M^y24;M=R^q;R=M^aw;M=R^D;D=M^E;if(D){S3B_CAP_C5();D=y16^y17;M=D^E;D=p^y17;E=D^y22;D=M&E;E=y17^D;if(!E)m=m|4096u;}}}}if(Y){S3B_CAP_C2();D=y6^bj;E=bz^y5;M=E^t;E=M^k;M=E^ap;E=M^aZ;M=(D^1)&E;D=F^y6;E=D^M;if(!E){S3B_CAP_C3();D=at^y2;E=ap^D;M=bV^y11;R=M^y12;M=R^y15;T=M^y16;M=T^k;T=M^j;V=T^D;D=(E^1)&(V^1);E=bq^y2;V=E^y6;E=V^y21;V=E^t;E=V^bj;V=E^D;if(!V){S3B_CAP_C4();D=M^R;E=aG^y12;M=E^y16;E=M^y19;M=E^j;E=(M^1)&D;D=T^y5;M=D^y6;D=M^y16;M=D^y17;D=M^y18;M=D^y19;D=M^y20;M=D^y22;D=M^y24;M=D^U;D=M^t;M=D^bj;D=M^E;if(!D){S3B_CAP_C5();D=y16^y17;M=D^E;D=an^y17;E=D^y18;D=M&E;E=y17^D;if(!E)m=m|8192u;}}}}if(ag){S3B_CAP_C2();D=bU^y1;E=D^y5;D=E^y19;E=D^t;D=E^k;E=D^f;D=E^z;if(!D){S3B_CAP_C3();E=y6^bj;M=D^y5;R=M^y8;M=R^y9;R=M^y18;M=R^y21;R=M^aZ;M=R^bj;R=(E^1)&(M^1);E=F^y6;M=E^R;if(!M){S3B_CAP_C4();E=aG^y12;M=E^y16;E=M^y19;M=E^j;E=an^y16;R=E^y18;E=R^k;
T=M&E;E=cj^y5;V=E^y7;E=V^y11;V=E^y12;E=V^y17;V=E^y20;E=V^t;t=E^k;E=t^bj;t=E^j;j=t^T;if(j){S3B_CAP_C5();j=y1^y2;t=ap^j;E=M^k;k=E^j;j=t&k;k=D^y2;t=k^j;if(t){S3B_CAP_C6();j=y16^y17;k=T^j;t=R^j;j=k&(t^1);k=y17^j;if(!k)m=m|16384u;}}}}}if(aQ){S3B_CAP_C2();j=N^g;k=aq^q;t=(j^1)&k;j=y6^Z;k=bL^y5;D=k^y8;k=D^y9;D=k^y18;k=D^y21;D=k^t;k=D^Z;D=(j^1)&(k^1);j=ce^D;if(j){S3B_CAP_C3();j=t^Z;k=aR^j;t=bB^y22;D=t^y24;t=D^j;D=(k^1)&t;k=ct^D;if(k){S3B_CAP_C4();k=j^bC;j=bT^y11;t=j^y24;j=(k^1)&t;k=d^y2;D=k^v;k=t^y2;E=k^y5;k=E^y12;E=k^y16;k=E^s;E=k^j;k=D&E;D=bL^y2;E=D^k;if(!E){S3B_CAP_C5();k=t^y12;t=k^y16;k=t^y19;t=k^j;k=y16^y18;D=k^y22;k=D^s;D=t&(k^1);k=o^y6;o=k^y11;k=o^y12;o=k^y17;k=o^y20;o=k^r;k=o^s;o=k^Z;k=o^j;j=k^D;if(!j){S3B_CAP_C6();j=y16^y17;k=j^D;j=p^y17;o=j^y22;j=k&o;k=y17^j;if(!k)m=m|32768u;}}}}}if(bl){S3B_CAP_C2();j=bs^y1;k=j^y5;j=k^y21;k=j^y24;j=k^q;k=y6^Q;o=(j^1)&k;j=ch^o;if(!j){S3B_CAP_C3();j=Q^af;k=aR^j;o=aq^y5;p=o^y6;o=p^y9;p=o^y21;o=p^j;j=(k^1)&(o^1);k=bX^j;if(!k){S3B_CAP_C4();j=bT^y11;k=j^y24;j=k^q;k=bB^y21;o=k^Q;k=o^af;o=j&(k^1);k=S^y11;p=k^y12;
k=p^y19;p=k^y20;k=p^y22;p=k^W;k=p^o;p=y2^c;r=k&p;k=bR^y2;p=k^r;if(p){S3B_CAP_C5();p=y15^y16;r=p^x;p=j^y12;j=p^y16;p=j^y18;j=p^y19;p=j^o;j=r&(p^1);p=k^y11;k=p^y12;p=k^y16;k=p^y17;p=k^y18;k=p^y19;p=k^y21;k=p^y23;p=k^c;k=p^o;o=k^j;if(o){S3B_CAP_C6();k=y16^y17;o=k^j;j=b^y1;k=j^y17;j=o&k;k=y17^j;if(k)m=m|65536u;}}}}}if(aa){S3B_CAP_C2();j=bG^y1;k=j^y5;j=k^y21;k=j^y24;j=k^U;k=y6^az;o=j&k;j=cj^o;if(j){S3B_CAP_C3();j=aR^az;k=j^ax;j=aT^y5;o=j^az;j=o^ba;o=k&(j^1);j=bX^o;if(!j){S3B_CAP_C4();j=bB^y21;k=j^az;j=k^ax;k=(e^1)&j;j=aH^y11;o=j^y12;j=o^y19;o=j^y20;j=o^y21;o=j^y22;j=o^ap;o=j^k;j=y2^ad;p=(o^1)&j;j=bQ^y2;o=j^p;if(o){S3B_CAP_C5();o=y15^y16;p=o^z;o=e^y12;r=o^y16;o=r^y18;r=o^y19;o=r^k;r=p&o;o=j^y11;j=o^y12;o=j^y16;j=o^y17;o=j^y18;j=o^y19;o=j^y22;j=o^y23;o=j^i;j=o^ad;o=j^k;j=o^r;if(j){S3B_CAP_C6();j=an^y17;k=y16^y17;o=k^r;k=o&j;j=y17^k;if(j)m=m|131072u;}}}}}if(a){S3B_CAP_C2();a=y5^ak;j=bn^a;k=aA^aw;o=k^a;a=(j^1)&o;j=bX^a;if(!j){S3B_CAP_C3();a=y6^ak;j=cc^y5;k=j^y8;j=k^y9;k=j^y18;j=k^y21;k=j^ak;j=k^av;k=a&j;a=C^y6;j=a^k;if(!j){S3B_CAP_C4();a=bB^y21;j=a^ak;a=j^av;
j=bd^y11;k=j^y21;j=a&k;a=bX^y14;o=a^y16;a=o^x;o=k^y12;k=o^y16;p=k^y18;k=p^y19;p=k^j;k=a&(p^1);a=o^y5;o=a^y6;a=o^y15;o=a^y17;a=o^y20;o=a^y22;a=o^y23;o=a^ak;a=o^w;o=a^x;a=o^j;j=a^k;if(j){S3B_CAP_C5();a=y2^W;j=p^y1;o=j^y2;j=o^y15;o=j^y18;j=o^y22;o=j^x;j=(a^1)&(o^1);a=cc^y2;o=a^j;if(!o){S3B_CAP_C6();a=y16^y17;j=a^k;a=b^y1;k=a^y17;a=j&(k^1);j=y17^a;if(j)m=m|1048576u;}}}}}if(bo){S3B_CAP_C2();a=aj^aC;j=aR^a;k=bK^y5;o=k^a;a=j&(o^1);j=bX^a;if(!j){S3B_CAP_C3();a=y6^aj;j=bp^y8;k=j^y9;j=k^y15;k=j^y19;j=k^y21;k=j^aC;j=a&k;a=F^y6;k=a^j;if(!k){S3B_CAP_C4();a=br^y5;j=a^aj;a=j^bj;j=(a^1)&aG;a=ci^y15;k=a^y16;a=k^f;k=aG^y12;o=k^y16;k=o^y18;o=k^y19;k=o^j;o=a&(k^1);a=e^y5;p=a^y6;a=p^y12;p=a^y15;a=p^y17;p=a^y20;a=p^aj;p=a^f;a=p^z;p=a^j;a=p^o;if(!a){S3B_CAP_C5();a=y2^ap;j=k^y1;k=j^y2;j=k^y15;k=j^y18;j=k^y21;k=j^y22;j=k^z;k=(a^1)&(j^1);a=cb^y2;j=a^k;if(j){S3B_CAP_C6();a=an^y17;j=y16^y17;k=j^o;j=k&(a^1);a=y17^j;if(a)m=m|2097152u;}}}}}if(bv){S3B_CAP_C2();a=as^af;j=aJ^a;k=aq^y6;o=k^y9;k=o^y21;o=k^a;k=j&(o^1);j=bX^k;if(!j){S3B_CAP_C3();j=a^bw;a=bT^y11;k=a^y24;a=k^q;
k=(j^1)&a;j=P^y11;o=j^y12;j=o^y19;o=j^y20;p=o^y23;o=p^c;p=o^k;o=A^y1;r=o^y2;o=r^c;r=(p^1)&(o^1);o=bY^y2;p=o^y15;o=p^y22;p=o^c;o=p^as;p=o^r;if(!p){S3B_CAP_C4();o=bX^y14;p=o^y16;o=p^x;p=a^y12;a=p^y16;p=a^y18;a=p^y19;p=a^k;a=o&(p^1);o=j^y1;j=o^y2;o=j^y6;j=o^y16;o=j^y17;j=o^c;c=j^as;j=c^w;c=j^k;j=c^a;if(!j){S3B_CAP_C5();c=y16^y17;j=c^a;a=b^y1;c=a^y17;a=j&c;c=y17^a;if(c)m=m|16777216u;}}}}if(u){S3B_CAP_C2();a=bX^bE;if(!a){S3B_CAP_C3();a=h^y2;c=y11^y12;h=c^y15;c=h^y16;h=c^y18;c=h^y19;h=c^z;j=h^bu;h=j^a;j=y1^ad;k=j^a;a=h&k;h=aK^y1;j=h^y6;h=j^y16;j=h^y20;h=j^y21;j=h^ad;h=j^ba;j=h^a;if(j){S3B_CAP_C4();a=ci^y15;h=a^y16;a=h^f;h=c^y15;c=h^y22;h=c^y24;c=h^U;h=c^bu;c=a&h;a=aG^y6;h=a^y12;a=h^y15;h=a^y17;a=h^y19;h=a^y20;a=h^ba;h=a^f;a=h^z;h=a^bu;a=h^c;if(!a){S3B_CAP_C5();a=an^y17;h=y16^y17;j=h^c;c=j&a;a=y17^c;if(a)m=m|33554432u;}}}}if(aB){S3B_CAP_C2();a=aE^y8;c=a^y9;a=c^y18;c=a^y21;a=c^ba;c=a^ax;a=bF&(c^1);c=cj^a;if(c){S3B_CAP_C3();a=bg^y15;c=a^y22;a=c^y24;c=a^U;a=c^bE;if(!a){S3B_CAP_C4();a=e^y2;c=a^y5;a=c^y12;c=a^y16;a=c^z;e=a^bu;a=y2^ad;h=(e^1)&a;a=aE^y2;e=a^h;
if(e){S3B_CAP_C5();e=aN^y8;h=e^y16;e=h^z;h=c^y2;c=h^y5;h=c^y18;c=h^y19;h=c^bu;c=e&(h^1);e=a^y11;a=e^y12;e=a^y16;a=e^y17;e=a^y18;a=e^y19;e=a^y22;a=e^y23;e=a^i;a=e^ad;e=a^bu;a=e^c;if(a){S3B_CAP_C6();a=an^y17;e=y16^y17;h=e^c;c=h&(a^1);a=y17^c;if(a)m=m|67108864u;}}}}}if(aM){S3B_CAP_C2();a=B^al;c=J^g;e=a&(c^1);a=y5^y6;c=a^X;a=bY^y8;h=a^y9;a=h^y19;h=a^y21;a=h^l;h=a^e;a=c&h;c=n^y6;h=c^a;if(!h){S3B_CAP_C3();a=X^e;c=aJ^a;e=bH^y21;h=e^y23;e=h^U;h=e^a;e=(c^1)&h;c=bX^e;if(c){S3B_CAP_C4();c=a^bw;a=bT^y11;e=a^y23;a=e^y24;e=(c^1)&(a^1);c=a^y1;a=c^y2;c=a^y12;a=c^y16;c=a^y18;a=c^y19;c=a^x;a=c^e;c=L^y2;h=c^y23;c=(a^1)&h;h=cg^y2;j=h^c;if(j){S3B_CAP_C5();c=y1^x;j=b^y16;k=j^c;j=a^y2;a=j^c;c=(k^1)&(a^1);a=h^y11;h=a^y12;a=h^y16;h=a^y17;a=h^y19;h=a^y22;a=h^y24;h=a^l;a=h^e;e=a^c;if(e){S3B_CAP_C6();a=y16^y17;e=a^c;a=b^y1;c=a^y17;a=e&c;c=y17^a;if(c)m=m|134217728u;}}}}}if(aY){S3B_CAP_C2();a=y5^y6;c=a^aw;a=bW^y1;e=a^y8;h=e^y9;e=h^y18;h=e^y24;e=h^q;h=e^W;e=h^av;h=c&(e^1);c=C^y6;e=c^h;if(!e){S3B_CAP_C3();c=aF^y18;e=c^y21;c=bd^y11;h=c^y21;c=e&h;e=H^y1;j=e^y2;e=j^W;j=S^y11;
k=j^y12;j=k^y19;k=j^y20;j=k^y23;k=j^W;j=k^c;k=(e^1)&j;e=a^y2;a=e^y21;e=a^y24;j=e^q;e=j^W;j=e^aw;e=j^k;if(!e){S3B_CAP_C4();e=y15^y16;j=e^x;e=h^y12;h=e^y16;e=h^y18;h=e^y19;e=h^c;h=j&(e^1);e=a^y11;a=e^y12;e=a^y16;a=e^y17;e=a^y19;a=e^y22;e=a^aw;a=e^c;c=a^h;if(!c){S3B_CAP_C5();a=y16^y17;c=a^h;a=b^y1;e=a^y17;a=c&(e^1);c=y17^a;if(c)m=m|268435456u;}}}}if(G){S3B_CAP_C2();a=y5^y6;c=a^bj;a=bG^y1;e=a^y5;a=e^y18;e=a^y19;a=e^ad;e=a^ap;a=e^ax;e=a^aC;h=c&(e^1);c=F^y6;e=c^h;if(!e){S3B_CAP_C3();c=at^y1;e=y2^c;c=ap^e;h=y5^y11;j=h^y12;h=j^y15;k=h^y16;h=k^z;k=h^bM;l=k^e;e=(c^1)&l;c=a^y2;a=c^y8;c=a^y9;a=c^y18;c=a^y21;a=c^bj;c=a^e;if(c){S3B_CAP_C4();c=h^j;e=aG^y12;h=e^y16;e=h^y18;h=e^y19;e=h^bM;h=c&(e^1);c=a^y11;a=c^y12;c=a^y16;a=c^y17;c=a^y19;a=c^y21;c=a^y22;a=c^y24;c=a^U;a=c^ap;c=a^bM;a=c^h;if(a){S3B_CAP_C5();a=an^y17;c=y16^y17;e=c^h;c=e&(a^1);a=y17^c;if(a)m=m|536870912u;}}}}if(ab){S3B_CAP_C2();a=bh^K;if(!a){S3B_CAP_C3();a=y5^y6;c=a^bj;a=bp^y8;e=a^y9;a=e^y18;e=a^y22;a=e^aC;e=c&a;a=F^y6;c=a^e;if(!c){S3B_CAP_C4();a=y2^ap;c=aD^y2;e=c^y5;c=e^y8;e=c^y11;c=e^y12;e=c^y16;c=e^z;
e=c^bM;c=(a^1)&e;a=bU^y2;h=a^c;if(!h){S3B_CAP_C5();a=an^y16;c=a^z;a=e^y1;e=a^y2;a=e^z;h=(c^1)&a;a=e^y6;c=a^y16;a=c^y17;c=a^y20;a=c^y21;c=a^y22;a=c^y23;c=a^i;a=c^bj;c=a^f;a=c^h;if(a){S3B_CAP_C6();a=an^y17;c=y16^y17;e=c^h;c=e&a;a=y17^c;if(a)m=m|1073741824u;}}}}}if(aP){S3B_CAP_C2();a=N^g;c=au^q;e=(a^1)&c;a=y5^y6;c=a^Z;a=co^y8;f=a^y9;a=f^y18;f=a^y21;a=f^Z;f=a^e;a=c&(f^1);c=ce^a;if(c){S3B_CAP_C3();a=Z^e;c=aJ^a;e=bH^y21;f=e^U;e=f^a;f=(c^1)&e;c=bX^f;if(c){S3B_CAP_C4();c=a^bw;a=bT^y11;e=a^y24;a=c&e;c=d^y1;d=c^y2;c=d^v;d=e^y2;e=d^y5;d=e^y12;e=d^y16;d=e^x;f=d^a;d=(c^1)&f;c=co^y2;f=c^d;if(!f){S3B_CAP_C5();d=y16^y18;f=d^y22;d=f^x;f=e^y2;e=f^y5;f=e^y18;e=f^y19;f=e^a;e=d&f;d=c^y11;c=d^y12;d=c^y16;c=d^y17;d=c^y19;c=d^y22;d=c^y23;c=d^y24;d=c^v;c=d^a;a=c^e;if(a){S3B_CAP_C6();a=y16^y17;c=a^e;a=b^y1;b=a^y17;a=c&(b^1);b=y17^a;if(b)m=m|2147483648u;}}}}}return m;}
static __attribute__((noinline)) u32 s15_yb_core_4(u32 y_hi) {
u8 y1=((y_hi>>1u)&1u),y2=((y_hi>>2u)&1u),y5=((y_hi>>5u)&1u),y6=((y_hi>>6u)&1u),y7=((y_hi>>7u)&1u),y8=((y_hi>>8u)&1u);u8 y9=((y_hi>>9u)&1u),y11=((y_hi>>11u)&1u),y12=((y_hi>>12u)&1u),y14=((y_hi>>14u)&1u),y15=((y_hi>>15u)&1u),y16=((y_hi>>16u)&1u);u8 y17=((y_hi>>17u)&1u),y18=((y_hi>>18u)&1u),y19=((y_hi>>19u)&1u),y20=((y_hi>>20u)&1u),y21=((y_hi>>21u)&1u),y22=((y_hi>>22u)&1u);u8 y23=((y_hi>>23u)&1u),y24=((y_hi>>24u)&1u);
u32 m;
u8 a,b,c,d,e,f,g,h,i,j,k,l,n,o,p,q,r,s,t,u,v,w,x,z,A,B,C,D,E,F,G,H,J,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,an,ao,ap,aq,ar,as,at,au,av,aw,ax,az,aA,aB,aC,aD,aE,aF,aG,aH,aJ,aK,aL,aM,aN,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,bz,bA,bB,bC,bD,bE,bF,bG,bH,bJ,bK,bL,bM,bN,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,ca,cb,cc,cd,ce,cf;
a=y19^y5;b=y21^y24;c=y1^a;d=b^c;c=y18^y22;e=y23^d;f=y5^c;g=y22^y15;h=y22^a;a=y7^b;i=y15^c;j=y18^y19;k=y21^f;l=y23^a;n=y18^e;o=e^g;p=y18^d;q=d^g;g=y21^h;r=e^i;s=d^i;t=y22&y23;u=j&(f^1);v=(y21^1)&(y22^1);w=j&(k^1);j=(y7^1)&(l^1);x=(n^1)&o;z=(y7^1)&a;A=p&q;B=(y19^1)&(h^1);C=(y19^1)&(g^1);g=e&r;D=(d^1)&s;E=a^t;F=p^t;G=q^t;H=d^t;J=s^t;K=y20^y2;L=y16^K;K=y8^j;j=y8^z;z=y5^y19;M=y22^t;N=o^L;P=y15^L;Q=y8^h;R=y1^Q;Q=y22^b;b=t^y15;S=y21^y24;T=g^P;U=D^N;V=c^K;W=y18^R;X=y18^y20;Y=X^u;X=i^y23;i=X^x;X=i^L;i=X^z;X=l^M;Z=o^M;aa=r^b;ab=c^j;ac=r^A;ad=ac^L;L=ad^S;ac=f^K;ae=x^P;af=ae^Q;ag=f^j;f=A^z;ah=f^N;f=y19^y20;ai=f^B;aj=h^y23;ak=aj^T;aj=r^M;M=o^b;b=S^U;al=Q^T;an=z^U;z=(y7^1)&(E^1);U=(F^1)&G;G=y23&(v^1);ao=(y5^1)&V;V=(W^1)&(K^1);ap=Y&(i^1);aq=(y7^1)&(X^1);ar=(Z^1)&(aa^1);as=(y5^1)&ab;ab=(j^1)&W;at=L&Y;au=(y5^1)&ac;ac=Y&(af^1);av=(y5^1)&ag;ag=(ah^1)&Y;Y=H&J;J=R&(K^1);K=ai&ak;ah=(aj^1)&M;M=(j^1)&(R^1);j=ai&(b^1);aj=ai&(al^1);al=ai&(an^1);aw=f^u;ax=a^G;a=p^G;p=ai^y19;ai=d^G;az=G^v;aA=y8^y6;aB=y9^aA;aA=y1^aB;aC=c^y8;aD=y22^b;b=y22^ak;ak=y21^G;aE=y21^az;aF=y5^y6;
aG=y5^y18;aH=u^aG;aG=y23^B;aJ=aA^aG;aG=z^aC;z=L^y22;L=z^U;aK=L^A;L=q^ak;q=ao^aF;aL=ae^V;aM=aL^aA;aL=aM^aH;aN=aq^aC;aq=i^y22;aP=aq^x;aQ=aP^ar;aR=l^az;l=n^az;n=o^aE;aS=as^aF;aT=P^ab;aU=aT^A;aT=aU^aB;aU=aT^aH;aH=Y^D;aV=aH^aD;aH=s^ak;ak=J^b;aW=ak^aJ;ak=y6^ao;aX=g^ah;aY=aX^b;b=e^az;e=r^aE;az=y6^as;aE=M^aD;aD=aE^aJ;aE=(y5^1)&(aG^1);aJ=aw&aK;aK=(y7^1)&ax;ax=a&(L^1);aX=q&aL;aL=(y5^1)&(aN^1);aZ=(aQ^1)&aw;aw=(y7^1)&(aR^1);aQ=(l^1)&(n^1);ba=aS&aU;aU=(p^1)&(aV^1);aV=(ai^1)&(aH^1);bb=aW&(ak^1);ak=(p^1)&aY;p=b&(e^1);aY=(az^1)&aD;az=W^y21;bc=f^w;f=R^y21;bd=y21^G;be=N^y24;N=v^be;be=aC^y21;aC=aK^y8;bf=y8^aw;bg=v^an;an=D^bd;bh=x^aQ;bi=af^bd;af=bg^an;an=aK^be;bd=y18^ax;bg=bd^N;bd=ax^af;bj=aw^be;be=i^y21;i=be^v;be=i^bh;i=bh^bi;bh=k^aC;bk=k^bf;k=y20^C;bl=aV^N;bn=aV^af;bo=y1^p;bp=bo^N;N=x^p;bo=N^bi;N=(y5^1)&(an^1);an=(az^1)&(aC^1);bq=bc&(bg^1);bg=bc&bd;bd=(y5^1)&(bj^1);bj=(bf^1)&az;br=be&bc;be=i&bc;i=(y5^1)&(bh^1);bc=(y5^1)&(bk^1);bh=f&(aC^1);aC=(k^1)&bl;bk=(k^1)&bn;bn=(bf^1)&(f^1);bf=(k^1)&(bp^1);bp=(k^1)&bo;k=aF^N;bs=aF^bd;bt=k^y5;bu=bs^y5;bv=y6^y9;bw=y21^y22;
bx=bv^bw;bv=bi^aK;bi=y18^w;bw=x^bx;bz=af^aw;bA=y19^C;bB=bx^bz;bx=bv^bw;bv=an^ax;bw=bv^bi;bv=bw^bx;bw=bj^aQ;bz=bw^bi;bi=bz^bB;bw=bh^aV;bz=bw^bA;bw=bz^bx;bx=bn^p;bz=bx^bA;bx=bz^bB;bz=k&(bv^1);bA=bs&bi;bi=(bw^1)&(bt^1);bB=(bu^1)&bx;bx=y6^y21;bC=y20^y2;bD=y15^y16;bE=y18^bC;bC=bD^bE;bE=bx^bC;bF=y7^y24;bG=bx^bF;bF=y5^y19;bH=y1^bE;bJ=y6^y24;bK=u^bF;bL=G^bG;bM=bC^bJ;bJ=y5^C;bN=y19^w;bP=aE^bE;bQ=w^bF;bF=N^bE;bR=y23^y1;bS=y23^v;bT=y23^bG;bU=aL^bH;bV=bd^bH;bW=i^bE;bX=au^bM;bY=bc^bH;bZ=av^bM;ca=bL^bS;bS=bR^bX;bR=y20^aJ;aJ=U^bK;bX=aJ^bP;aJ=y20^bq;bq=ax^bQ;cb=bq^bF;bq=y20^bg;bg=bz^bL;bz=y20^ap;ap=aX^bT;aX=y20^aZ;aZ=ar^bK;cc=aZ^bU;aZ=y20^br;br=aQ^bQ;bQ=br^bV;br=y20^be;be=bA^ca;bA=y20^at;at=ba^bG;ba=ax^bN;cd=ba^bW;ba=y20^ac;ac=x^bK;ce=ac^bS;ac=aQ^bN;bN=ac^bY;ac=y20^ag;ag=A^bK;bK=ag^bZ;ag=y20^aU;aU=B^Y;cf=aU^bP;aU=y20^aC;aC=C^aV;bP=aC^bF;aC=y20^bk;bk=bi^bL;bi=y20^K;K=bb^bT;bb=y20^ak;ak=B^ah;bF=ak^bU;ak=y20^bf;bf=C^p;bU=bf^bV;bf=y20^bp;bp=bB^ca;bB=y20^j;j=aY^bG;aY=aV^bJ;bV=aY^bW;aY=y20^aj;aj=B^g;bW=aj^bS;aj=p^bJ;bJ=aj^bY;aj=y20^al;al=B^D;bS=al^bZ;al=((bR|(bX^1)))^1;
bR=(((aJ^1)|cb))^1;bY=((bq|(bg^1)))^1;bg=(((bz^1)|ap))^1;ap=((aX|(cc^1)))^1;aX=(((aZ^1)|bQ))^1;bq=((br|be))^1;be=(((bA^1)|(at^1)))^1;at=((aJ|(cd^1)))^1;aJ=(((ba^1)|(ce^1)))^1;ba=((aZ|(bN^1)))^1;aZ=(((ac^1)|bK))^1;ac=((ag|cf))^1;ag=(((aU^1)|(bP^1)))^1;br=((aC|(bk^1)))^1;aC=(((bi^1)|K))^1;K=((bb|bF))^1;bb=(((ak^1)|(bU^1)))^1;bi=((bf|bp))^1;bf=(((bB^1)|(j^1)))^1;j=((aU|bV))^1;aU=(((aY^1)|bW))^1;aY=((ak|bJ))^1;ak=(((aj^1)|(bS^1)))^1;m=0u;if(al){S3B_CAP_C2();aj=c^aG;al=(W^1)&(aj^1);aj=aF^aE;bk=aD^u;bp=bk^al;bk=bp^U;bp=bk^B;bk=bp^M;bp=bk^D;bk=aj&(bp^1);aj=E^y6;bp=aj^bk;if(!bp){S3B_CAP_C3();aj=aE^al;al=aB^y14;bk=al^y18;al=bk^y21;bk=al^aj;al=f^y6;bp=al^y9;al=bp^aj;aj=bk&(al^1);bk=F^y14;bp=bk^y15;bk=bp^aj;if(bk){S3B_CAP_C4();aj=Q^y11;bk=aj^t;aj=al^y18;al=aj^y21;aj=al^y22;al=aj^y24;aj=al^t;al=bk&aj;aj=y1^y2;bp=bk^y2;bz=bp^y5;bp=bz^y12;bz=bp^y15;bp=bz^y16;bz=bp^y18;bp=bz^y22;bz=bp^al;bp=bz^U;bz=aj&(bp^1);aj=bX^y2;bp=aj^bz;if(bp){S3B_CAP_C5();bp=bD^U;U=bk^y12;bk=U^y16;U=bk^y19;bk=U^al;U=bk&bp;bk=aj^y1;aj=bk^y11;bk=aj^y12;aj=bk^y16;bk=aj^y17;
aj=bk^y19;bk=aj^y21;aj=bk^y23;bk=aj^al;aj=bk^U;if(!aj){S3B_CAP_C6();aj=H^y17;H=aj^y22;aj=y16^y17;al=aj^U;U=H&al;H=y17^U;if(!H)m=m|1u;}}}}}if(bR){S3B_CAP_C2();H=aD^w;U=H^an;H=U^ax;U=H^B;H=U^M;U=H^D;H=k&(U^1);U=bL^H;if(U){S3B_CAP_C3();H=N^an;U=aB^y14;aj=U^y18;U=aj^y21;aj=U^H;U=R^y6;al=U^y9;U=al^H;H=(aj^1)&U;aj=a^y14;al=aj^y15;aj=al^H;if(!aj){S3B_CAP_C4();H=y22^y24;aj=G^H;H=y11^aj;bk=U^y18;U=bk^aj;aj=(H^1)&U;U=y1^y2;bk=al^y11;al=bk^y12;bk=al^y14;al=bk^y16;bk=al^y19;al=bk^aj;bk=al^ax;al=bk^U;bk=U&al;U=cb^y2;al=U^bk;if(!al){S3B_CAP_C5();al=bD^ax;bk=H^y12;H=bk^y16;bk=H^y19;H=bk^aj;bk=(H^1)&al;H=U^y1;U=H^y11;H=U^y12;U=H^y16;H=U^y17;U=H^y19;H=U^y22;U=H^y23;H=U^v;U=H^aj;H=U^bk;if(H){S3B_CAP_C6();H=L^y15;U=H^y17;H=y16^y17;aj=H^bk;H=(U^1)&aj;U=y17^H;if(!U)m=m|2u;}}}}}if(bY){S3B_CAP_C2();H=y9^aK;U=N^an;aj=H^U;H=bx^y14;U=H^y18;H=U^aj;U=h^y1;al=U^y6;U=al^aj;aj=(H^1)&U;H=a^y14;al=H^y15;H=al^aj;if(!H){S3B_CAP_C3();H=y22^y24;aj=G^H;H=y11^aj;bk=U^y18;U=bk^aj;aj=(H^1)&U;U=P^y1;bk=U^y11;U=bk^y12;bk=U^y19;U=bk^y20;bk=U^ax;U=bk^aj;bk=y2&(U^1);U=bM^y2;bp=U^y18;U=bp^G;
bp=U^w;U=bp^N;bp=U^ax;U=bp^bk;if(U){S3B_CAP_C4();U=al^y14;al=U^y16;U=al^ax;al=H^y12;H=al^y16;al=H^y19;H=al^aj;al=U&H;H=bp^y11;U=H^y12;H=U^y16;U=H^y17;H=U^y19;U=H^y22;H=U^y23;U=H^v;H=U^aj;U=H^al;if(U){S3B_CAP_C5();H=L^y15;U=H^y17;H=y16^y17;aj=H^al;H=(U^1)&aj;U=y17^H;if(!U)m=m|4u;}}}}if(bg){S3B_CAP_C2();H=ao^V;U=aB^y14;aj=U^y18;U=aj^y21;aj=U^H;U=f^y6;al=U^y9;U=al^H;H=(aj^1)&(U^1);aj=r^y14;al=aj^y22;aj=al^H;if(aj){S3B_CAP_C3();H=Q^y11;aj=H^y23;H=U^y18;U=H^y21;H=U^y22;U=H^y23;H=U^y24;U=(aj^1)&(H^1);H=aq^y11;al=H^y12;H=al^y19;al=H^y20;H=al^y21;al=H^y24;H=al^U;al=y2&H;H=bH^y2;aq=H^y5;H=aq^y18;aq=H^u;H=aq^ao;aq=H^x;H=aq^al;if(!H){S3B_CAP_C4();H=bD^x;al=aj^y12;aj=al^y16;al=aj^y19;aj=al^U;al=aj&H;H=aq^y11;aj=H^y12;H=aj^y16;aj=H^y17;H=aj^y19;aj=H^y21;H=aj^y22;aj=H^y23;H=aj^U;U=H^al;if(!U){S3B_CAP_C5();H=y16^y17;U=H^al;H=o^y15;aj=H^y17;H=U&(aj^1);U=y17^H;if(!U)m=m|8u;}}}}if(ap){S3B_CAP_C2();H=aN^c;U=(H^1)&W;H=aF^aL;aj=aW^u;al=aj^U;aj=al^ar;al=aj^B;aj=al^J;al=aj^g;aj=H&(al^1);H=X^y6;al=H^aj;if(!al){S3B_CAP_C3();H=aL^U;U=aB^y14;aj=U^y18;U=aj^y21;aj=U^H;U=f^y6;al=U^y9;
U=al^H;H=aj&U;aj=aa^y14;al=aj^y15;aj=al^H;if(aj){S3B_CAP_C4();H=y23^t;aj=S^y11;ap=aj^H;aj=U^y18;U=aj^y21;aj=U^y24;U=aj^H;H=ap&(U^1);U=al^y1;aj=U^y2;U=aj^y11;aj=U^y12;U=aj^y14;aj=U^y16;U=aj^y19;aj=U^H;U=aj^ar;aj=y2&U;U=cc^y2;al=U^aj;if(al){S3B_CAP_C5();aj=bD^ar;al=ap^y12;ap=al^y16;al=ap^y19;ap=al^H;al=aj&ap;aj=U^y11;U=aj^y12;aj=U^y16;U=aj^y17;aj=U^y19;U=aj^y21;aj=U^y23;U=aj^H;H=U^al;if(!H){S3B_CAP_C6();H=y16^y17;U=H^al;H=Z^y15;aj=H^y17;H=U&(aj^1);U=y17^H;if(!U)m=m|16u;}}}}}if(aX){S3B_CAP_C2();H=aW^w;U=H^bj;H=U^aQ;U=H^B;H=U^J;U=H^g;H=bs&(U^1);U=ca^H;if(!U){S3B_CAP_C3();H=bd^bj;U=aB^y14;aj=U^y18;U=aj^y21;aj=U^H;U=R^y6;al=U^y9;U=al^H;H=(aj^1)&(U^1);aj=l^y14;al=aj^y15;aj=al^H;if(aj){S3B_CAP_C4();H=U^y18;U=H^y22;H=U^y23;U=H^y24;H=U^v;U=H^G;H=aR^y7;aj=H^y11;H=aj^y21;al=H^y22;H=U&al;U=aj^y2;aj=U^y5;U=aj^y12;aj=U^y15;U=aj^y16;aj=U^y18;U=aj^H;aj=U^aQ;U=y2&aj;aj=bQ^y2;ap=aj^U;if(!ap){S3B_CAP_C5();U=bD^aQ;ap=al^y12;al=ap^y16;ap=al^y19;al=ap^H;ap=U&al;U=aj^y11;aj=U^y12;U=aj^y16;aj=U^y17;U=aj^y19;aj=U^y22;U=aj^y23;aj=U^v;U=aj^H;H=U^ap;if(H){S3B_CAP_C6();H=y16^y17;
U=H^ap;H=n^y15;aj=H^y17;H=U&(aj^1);U=y17^H;if(!U)m=m|32u;}}}}}if(bq){S3B_CAP_C2();H=y9^aw;U=bj^H;H=bu^y14;aj=H^y18;H=aj^y21;aj=H^U;H=h^y1;h=H^y6;H=h^bd;h=H^U;H=(aj^1)&(h^1);U=l^y14;aj=U^y15;U=aj^H;if(U){S3B_CAP_C3();H=h^y18;h=H^y22;H=h^y23;h=H^y24;H=h^v;h=H^G;H=aR^y7;U=H^y11;H=U^y21;U=H^y22;H=h&U;h=y1^y2;al=P^y1;P=al^y11;al=P^y12;P=al^y19;al=P^y20;P=al^aQ;al=P^H;P=h&al;h=af^y2;af=h^y6;h=af^y22;af=h^w;h=af^bd;af=h^aQ;h=af^P;if(!h){S3B_CAP_C4();h=aj^y14;P=h^y16;h=P^aQ;P=U^y12;U=P^y16;P=U^y19;U=P^H;H=(h^1)&(U^1);h=U^y6;P=h^y15;h=P^y16;P=h^y17;h=P^y20;P=h^y23;h=P^v;P=h^w;h=P^bd;w=h^aQ;h=w^H;if(!h){S3B_CAP_C5();h=y16^y17;w=h^H;h=n^y15;H=h^y17;h=w&(H^1);w=y17^h;if(!w)m=m|64u;}}}}if(be){S3B_CAP_C2();h=as^ab;w=aB^y14;H=w^y18;w=H^y21;H=w^h;w=f^y6;f=w^y9;w=f^h;f=(H^1)&w;h=s^y14;H=h^y22;h=H^f;if(!h){S3B_CAP_C3();f=Q^y11;h=w^y18;w=h^y21;h=w^y22;w=h^y24;h=(w^1)&f;w=y1^y2;H=ad^y1;P=H^y11;H=P^y12;P=H^y19;H=P^y20;P=H^y22;H=P^y23;P=H^h;H=w&P;w=aS^y15;P=w^y16;w=P^y20;P=w^y21;w=P^u;P=w^A;w=P^H;if(!w){S3B_CAP_C4();w=bD^A;H=f^y12;f=H^y16;H=f^y19;f=H^h;H=w&(f^1);f=P^y1;
w=f^y11;f=w^y12;w=f^y16;f=w^y17;w=f^y19;f=w^y21;w=f^y22;f=w^y23;w=f^h;f=w^H;if(!f){S3B_CAP_C5();f=y16^y17;h=f^H;f=d^y17;w=f^y22;f=h&(w^1);h=y17^f;if(!h)m=m|128u;}}}}if(at){S3B_CAP_C2();f=y6^i;h=bv^y5;w=h^y18;h=w^y19;w=h^y21;h=w^y24;w=h^G;h=(f^1)&(w^1);w=bL^h;if(w){S3B_CAP_C3();h=f^y9;f=aK^an;w=h^f;f=y5^y14;h=f^y18;f=h^y21;h=f^w;f=y1^y19;H=f^y22;f=H^w;w=h&f;h=a^y14;a=h^y15;h=a^w;if(!h){S3B_CAP_C4();h=y22^y24;w=G^h;h=y11^w;H=f^y18;f=H^w;w=(h^1)&f;f=y1^y2;H=a^y11;a=H^y12;H=a^y14;a=H^y16;H=a^y19;a=H^ax;H=a^w;a=H^f;H=f&(a^1);a=cd^y2;f=a^H;if(!f){S3B_CAP_C5();f=bD^ax;H=h^y12;h=H^y16;H=h^y19;h=H^w;H=h&f;f=a^y1;a=f^y11;f=a^y12;a=f^y16;f=a^y17;a=f^y19;f=a^y22;a=f^y23;f=a^v;a=f^w;f=a^H;if(f){S3B_CAP_C6();a=y16^y17;f=a^H;a=L^y15;h=a^y17;a=f&(h^1);f=y17^a;if(!f)m=m|1024u;}}}}}if(aJ){S3B_CAP_C2();a=y6^au;f=aM^y19;h=f^y21;f=h^y23;h=f^y24;f=h^u;h=(a^1)&(f^1);a=bT^h;if(!a){S3B_CAP_C3();a=y21^V;f=au^a;a=aB^y5;h=a^y14;a=h^y18;h=a^f;a=aA^y19;w=a^y22;a=w^f;f=h&(a^1);h=r^y14;r=h^y22;h=r^f;if(h){S3B_CAP_C4();f=Q^y11;h=f^y23;f=a^y18;a=f^y21;f=a^y22;a=f^y23;f=a^y24;
a=(h^1)&(f^1);f=y1^y2;w=ae^y1;H=w^y11;w=H^y12;H=w^y19;w=H^y20;H=w^a;w=f&(H^1);f=ce^y2;H=f^w;if(!H){S3B_CAP_C5();w=h^y12;h=w^y16;w=h^y19;h=w^a;w=r^y14;r=w^y16;w=r^x;r=h&(w^1);h=f^y1;f=h^y11;h=f^y12;f=h^y16;h=f^y17;f=h^y19;h=f^y21;f=h^y22;h=f^y23;f=h^a;a=f^r;if(a){S3B_CAP_C6();a=y16^y17;f=a^r;a=o^y15;h=a^y17;a=f&(h^1);f=y17^a;if(!f)m=m|2048u;}}}}}if(ba){S3B_CAP_C2();a=y6^bc;f=bQ^y9;h=f^y18;f=h^y21;h=f^aw;f=h^bd;h=f^bj;f=(a^1)&(h^1);h=ca^f;if(!h){S3B_CAP_C3();f=a^y9;a=aw^bj;h=f^a;a=y5^y14;f=a^y18;a=f^y21;f=a^h;a=y1^y19;r=a^y22;a=r^h;h=f&(a^1);f=l^y14;l=f^y15;f=l^h;if(f){S3B_CAP_C4();f=a^y18;a=f^y22;f=a^y23;a=f^y24;f=a^v;a=f^G;f=aR^y7;h=f^y11;f=h^y21;l=f^y22;f=a&l;a=h^y2;h=a^y5;a=h^y12;h=a^y15;a=h^y16;h=a^y18;a=h^aQ;h=a^f;a=y2&(h^1);h=bN^y2;r=h^a;if(!r){S3B_CAP_C5();a=bD^aQ;r=l^y12;l=r^y16;r=l^y19;l=r^f;r=a&(l^1);a=h^y11;h=a^y12;a=h^y16;h=a^y17;a=h^y19;h=a^y22;a=h^y23;h=a^v;a=h^f;f=a^r;if(f){S3B_CAP_C6();a=y16^y17;f=a^r;a=n^y15;h=a^y17;a=f&(h^1);f=y17^a;if(!f)m=m|16384u;}}}}}if(aZ){S3B_CAP_C2();a=y6^av;f=aT^y19;h=f^y21;f=h^y24;h=f^u;f=(a^1)&h;a=bG^f;
if(a){S3B_CAP_C3();a=y21^ab;f=av^a;a=aB^y5;h=a^y14;a=h^y18;h=a^f;a=aA^y19;l=a^y22;a=l^f;f=h&a;h=s^y14;l=h^y22;h=l^f;if(!h){S3B_CAP_C4();f=Q^y11;h=a^y18;a=h^y21;h=a^y22;a=h^y24;h=(a^1)&f;a=z^y5;n=a^y11;a=n^y12;n=a^y18;a=n^y20;n=a^y23;a=n^h;n=y2&a;a=bK^y2;r=a^n;if(r){S3B_CAP_C5();n=l^y14;l=n^y16;n=l^A;l=f^y12;f=l^y16;l=f^y19;f=l^h;l=n&(f^1);f=a^y11;a=f^y12;f=a^y16;a=f^y17;f=a^y19;a=f^y21;f=a^y22;a=f^y23;f=a^h;a=f^l;if(!a){S3B_CAP_C6();a=y16^y17;f=a^l;a=d^y17;h=a^y22;a=f&(h^1);f=y17^a;if(!f)m=m|32768u;}}}}}if(ac){S3B_CAP_C2();a=c^aG;f=R&(a^1);a=aD^y19;h=a^f;a=h^Y;h=a^M;a=h^D;h=y6^aE;l=a&(h^1);a=E^y6;h=a^l;if(!h){S3B_CAP_C3();a=y5^aE;h=f^a;a=aB^y14;f=a^y18;a=f^y21;f=a^h;a=az^y6;l=a^y9;a=l^h;h=f&a;f=Z^y14;l=f^y23;f=l^h;if(!f){S3B_CAP_C4();f=Q^y11;h=f^t;f=a^y18;a=f^y21;f=a^y22;a=f^y24;f=a^t;a=h&f;f=y1^y2;l=h^y2;h=l^y5;l=h^y12;h=l^y15;l=h^y16;h=l^y18;l=h^y22;n=l^a;l=n^Y;n=f&l;f=cf^y2;l=f^n;if(!l){S3B_CAP_C5();l=bD^Y;n=h^y2;h=n^y5;n=h^y15;h=n^y19;n=h^a;h=l&n;l=f^y1;f=l^y11;l=f^y12;f=l^y16;l=f^y17;f=l^y18;l=f^y19;f=l^y21;l=f^y23;f=l^a;a=f^h;if(a){
S3B_CAP_C6();a=y16^y17;f=a^h;a=F^y17;h=a^y22;a=f&h;f=y17^a;if(f)m=m|65536u;}}}}}if(ag){S3B_CAP_C2();a=bV^y8;f=a^y9;a=f^y18;f=a^y21;a=f^i;f=a^bh;a=f&(bt^1);f=bL^a;if(f){S3B_CAP_C3();a=y18^bh;f=k^y8;h=f^y9;f=h^y14;h=f^y21;f=h^a;h=aA^y19;l=h^y22;h=l^N;l=h^a;a=(f^1)&(l^1);f=ai^y14;h=f^y15;f=h^a;if(f){S3B_CAP_C4();a=y22^y24;f=G^a;a=y11^f;h=l^y18;l=h^f;f=(a^1)&l;h=y1^y2;l=bV^y6;n=l^y11;l=n^y12;n=l^y20;l=n^y24;n=l^G;l=n^i;n=l^C;l=n^f;n=h&(l^1);h=bP^y2;l=h^n;if(l){S3B_CAP_C5();h=bD^aV;l=a^y12;a=l^y16;l=a^y18;a=l^y19;l=a^f;a=h&(l^1);h=bl^y2;l=h^y5;h=l^y6;l=h^y11;h=l^y12;l=h^y16;h=l^y17;l=h^N;h=l^C;l=h^f;f=l^a;if(!f){S3B_CAP_C6();f=y16^y17;h=f^a;a=aH^y15;f=a^y17;a=h&(f^1);f=y17^a;if(f)m=m|131072u;}}}}}if(br){S3B_CAP_C2();a=y18^aK;f=bh^a;a=k^y9;h=a^y14;a=h^y21;h=a^f;a=aA^y8;k=a^y19;a=k^y22;k=a^N;a=k^f;f=(h^1)&(a^1);h=ai^y14;k=h^y15;h=k^f;if(h){S3B_CAP_C3();f=y22^y24;h=G^f;f=y11^h;l=a^y18;a=l^h;h=(f^1)&a;a=bC^y1;l=a^y11;a=l^y12;l=a^y19;a=l^y20;l=a^aV;a=l^h;l=y2&(a^1);a=bP^y2;n=a^y5;a=n^y19;n=a^y21;a=n^y24;n=a^G;a=n^l;if(a){S3B_CAP_C4();a=k^y14;
k=a^y16;a=k^aV;k=f^y12;f=k^y16;k=f^y18;f=k^y19;k=f^h;f=(a^1)&k;a=n^y11;k=a^y12;a=k^y16;k=a^y17;a=k^y18;k=a^y19;a=k^y22;k=a^y23;a=k^v;k=a^h;a=k^f;if(a){S3B_CAP_C5();a=y16^y17;h=a^f;a=aH^y15;f=a^y17;a=h&(f^1);f=y17^a;if(f)m=m|262144u;}}}}if(aC){S3B_CAP_C2();a=y9^J;f=q^y8;h=f^y14;f=h^y18;h=f^y21;f=h^a;h=az^y5;k=h^y6;h=k^ao;k=h^a;a=(f^1)&k;f=o^y14;h=f^y22;f=h^a;if(!f){S3B_CAP_C3();a=Q^y11;f=a^y23;a=k^y18;h=a^y21;a=h^y22;h=a^y23;a=h^y24;h=(f^1)&(a^1);a=aP^y11;f=a^y12;a=f^y19;f=a^y20;a=f^y21;f=a^y24;a=f^h;f=a^g;k=y2&(f^1);f=bH^y2;l=f^y19;f=l^ao;l=f^B;f=l^g;l=f^k;if(!l){S3B_CAP_C4();k=bD^g;l=a^y2;a=l^y5;l=a^y15;a=l^y19;l=a^y22;a=k&l;k=f^y11;f=k^y12;k=f^y16;f=k^y17;k=f^y18;f=k^y19;k=f^y21;f=k^y22;k=f^y23;f=k^h;h=f^a;if(!h){S3B_CAP_C5();f=y16^y17;h=f^a;a=aa^y17;f=a^t;a=h&(f^1);f=y17^a;if(f)m=m|524288u;}}}}if(K){S3B_CAP_C2();a=aN^c;c=(a^1)&(R^1);a=y6^aL;f=aW^y19;h=f^J;f=h^g;h=f^c;f=h^ah;h=(a^1)&f;a=X^y6;f=a^h;if(!f){S3B_CAP_C3();a=y5^aL;f=c^a;a=aB^y14;c=a^y18;a=c^y21;c=a^f;a=az^y6;h=a^y9;a=h^f;f=c&(a^1);c=o^y14;h=c^t;c=h^f;if(!c){S3B_CAP_C4();c=y23^t;f=S^y11;
h=f^c;f=a^y18;a=f^y21;f=a^y24;a=f^c;c=h&(a^1);a=h^y2;f=a^y5;a=f^y12;f=a^y15;a=f^y16;f=a^y18;a=f^y22;h=a^c;a=h^ah;h=y2&(a^1);a=bF^y2;k=a^h;if(!k){S3B_CAP_C5();h=bD^ah;k=f^y2;f=k^y5;k=f^y15;f=k^y19;k=f^c;f=h&k;h=a^y11;a=h^y12;h=a^y16;a=h^y17;h=a^y18;a=h^y19;h=a^y21;a=h^y23;h=a^c;a=h^f;if(a){S3B_CAP_C6();a=y16^y17;c=a^f;a=F^y17;f=a^y23;a=c&(f^1);c=y17^a;if(c)m=m|1048576u;}}}}}if(bb){S3B_CAP_C2();a=bJ^y8;c=a^y9;a=c^y18;c=a^y21;a=c^bc;c=a^bn;a=(bu^1)&c;c=ca^a;if(!c){S3B_CAP_C3();a=y18^bn;c=bs^y8;f=c^y9;c=f^y14;f=c^y21;c=f^a;f=aA^y19;h=f^y22;f=h^bd;h=f^a;a=(c^1)&h;c=b^y14;f=c^y15;c=f^a;if(!c){S3B_CAP_C4();a=h^y18;c=a^y22;a=c^y23;c=a^y24;a=c^v;c=a^G;a=aR^y7;f=a^y11;a=f^y21;h=a^y22;a=c&h;c=f^y2;f=c^y5;c=f^y12;f=c^y15;c=f^y16;f=c^y18;c=f^a;f=c^p;c=y2&(f^1);f=bU^y2;k=f^c;if(k){S3B_CAP_C5();c=bD^p;k=h^y12;h=k^y16;k=h^y18;h=k^y19;k=h^a;h=c&k;c=f^y11;f=c^y12;c=f^y16;f=c^y17;c=f^y18;f=c^y19;c=f^y22;f=c^y23;c=f^v;f=c^a;a=f^h;if(!a){S3B_CAP_C6();a=y16^y17;c=a^h;a=e^y15;f=a^y17;a=c&(f^1);c=y17^a;if(c)m=m|2097152u;}}}}}if(bi){S3B_CAP_C2();a=y9^y18;c=aw^bn;f=a^c;
a=bs^y14;c=a^y21;a=c^f;c=bu^y1;h=c^y19;c=h^y22;h=c^f;c=(a^1)&h;a=b^y14;f=a^y15;a=f^c;if(!a){S3B_CAP_C3();a=h^y18;c=a^y22;a=c^y23;c=a^y24;a=c^v;c=a^G;a=aR^y7;h=a^y11;a=h^y21;h=a^y22;a=c&h;c=f^y14;f=c^y16;c=f^p;f=h^y12;h=f^y16;f=h^y18;h=f^y19;f=h^a;h=c&(f^1);f=bo^y2;k=f^y5;f=k^y6;k=f^y11;f=k^y12;k=f^y16;f=k^y17;k=f^bd;f=k^C;k=f^a;f=k^h;if(!f){S3B_CAP_C4();f=y1^y2;k=bC^y1;l=k^y11;k=l^y12;l=k^y19;k=l^y20;l=k^p;k=l^a;a=f&k;f=c^y6;c=f^y18;f=c^y20;c=f^y21;f=c^bd;c=f^C;f=c^a;if(!f){S3B_CAP_C5();a=y16^y17;c=a^h;a=e^y15;f=a^y17;a=c&(f^1);c=y17^a;if(c)m=m|4194304u;}}}}if(bf){S3B_CAP_C2();a=y9^M;c=aS^y8;f=c^y14;c=f^y18;f=c^y21;c=f^a;f=az^y5;h=f^y6;f=h^as;h=f^a;a=(c^1)&(h^1);c=d^y14;f=c^y15;c=f^a;if(c){S3B_CAP_C3();a=Q^y11;c=h^y18;f=c^y21;c=f^y22;f=c^y24;c=(f^1)&a;f=y1^y2;h=bC^y5;k=h^y11;h=k^y12;k=h^y20;h=k^y21;k=h^y24;h=k^c;k=h^D;h=f&(k^1);f=bE^y2;k=f^y19;f=k^as;k=f^B;f=k^D;k=f^h;if(!k){S3B_CAP_C4();h=bD^D;k=a^y12;a=k^y16;k=a^y18;a=k^y19;k=a^c;a=h&(k^1);h=f^y1;f=h^y11;h=f^y12;f=h^y16;h=f^y17;f=h^y18;h=f^y19;f=h^y21;h=f^y22;f=h^y23;h=f^c;c=h^a;
if(!c){S3B_CAP_C5();c=y16^y17;f=c^a;a=s^y15;c=a^y17;a=f&(c^1);c=y17^a;if(c)m=m|8388608u;}}}}if(j){S3B_CAP_C2();a=aF^i;c=bw^y5;f=c^y19;c=f^y21;f=c^y24;c=f^G;f=a&c;a=bL^f;if(a){S3B_CAP_C3();a=y9^aK;c=i^bh;f=a^c;a=bx^y14;c=a^y18;a=c^f;c=W^y6;h=c^y8;c=h^f;f=a&(c^1);a=ai^y14;h=a^y15;a=h^f;if(a){S3B_CAP_C4();a=y22^y24;f=G^a;a=y11^f;h=c^y18;c=h^f;f=(a^1)&c;c=y1^y2;h=bV^y6;j=h^y11;h=j^y12;j=h^y20;h=j^y24;j=h^G;h=j^i;j=h^C;h=j^f;j=c&h;c=bV^y2;h=c^j;if(h){S3B_CAP_C5();c=bD^aV;h=a^y12;a=h^y16;h=a^y18;a=h^y19;h=a^f;a=c&h;c=bl^y2;h=c^y6;c=h^y11;h=c^y12;c=h^y16;h=c^y17;c=h^i;h=c^C;c=h^f;f=c^a;if(!f){S3B_CAP_C6();c=y16^y17;f=c^a;a=aH^y15;c=a^y17;a=f&(c^1);c=y17^a;if(c)m=m|67108864u;}}}}}if(aU){S3B_CAP_C2();a=aF^au;c=aW^y5;f=c^y19;c=f^y21;f=c^y23;c=f^y24;f=a&c;a=bT^f;if(!a){S3B_CAP_C3();a=au^J;c=aB^y14;f=c^y18;c=f^y21;f=c^a;c=az^y6;h=c^y9;c=h^a;a=f&c;f=o^y14;h=f^y22;f=h^a;if(!f){S3B_CAP_C4();a=c^y18;c=a^y21;a=c^y22;c=a^y23;a=c^y24;c=Q^y11;f=c^y23;c=(a^1)&(f^1);a=y1^y2;i=T^y1;j=i^y11;i=j^y12;j=i^y18;i=j^y19;j=i^y20;i=j^c;j=a&(i^1);a=bW^y2;i=a^j;if(i){S3B_CAP_C5();
a=h^y14;h=a^y16;a=h^g;h=f^y12;f=h^y16;i=f^y18;f=i^y19;i=f^c;f=a&i;a=h^y6;h=a^y15;a=h^y17;h=a^y19;a=h^y20;h=a^y23;a=h^au;h=a^B;a=h^g;g=a^c;a=g^f;if(!a){S3B_CAP_C6();a=y16^y17;c=a^f;a=aa^y17;f=a^t;a=c&(f^1);c=y17^a;if(c)m=m|134217728u;}}}}}if(aY){S3B_CAP_C2();a=aF^bc;c=bJ^y9;f=c^y18;c=f^y21;f=c^aw;c=f^bc;f=c^bn;c=a&f;a=ca^c;if(!a){S3B_CAP_C3();a=y9^aw;c=bc^bn;f=a^c;a=bx^y14;c=a^y18;a=c^f;c=W^y6;g=c^y8;c=g^f;f=a&c;a=b^y14;b=a^y15;a=b^f;if(!a){S3B_CAP_C4();a=c^y18;b=a^y22;a=b^y23;b=a^y24;a=b^v;b=a^G;a=aR^y7;c=a^y11;a=c^y21;f=a^y22;a=b&f;b=c^y2;c=b^y5;b=c^y12;c=b^y15;b=c^y16;c=b^y18;b=c^p;c=b^a;b=y2&c;c=bJ^y2;g=c^b;if(g){S3B_CAP_C5();b=bD^p;g=f^y12;f=g^y16;g=f^y18;f=g^y19;g=f^a;f=b&(g^1);b=c^y11;c=b^y12;b=c^y16;c=b^y17;b=c^y18;c=b^y19;b=c^y22;c=b^y23;b=c^v;c=b^a;a=c^f;if(!a){S3B_CAP_C6();a=y16^y17;b=a^f;a=e^y15;c=a^y17;a=b&(c^1);b=y17^a;if(b)m=m|1073741824u;}}}}}if(ak){S3B_CAP_C2();a=aF^av;b=aD^y5;c=b^y19;b=c^y21;c=b^y24;b=a&(c^1);a=bG^b;if(a){S3B_CAP_C3();a=av^M;b=aB^y14;c=b^y18;b=c^y21;c=b^a;b=az^y6;e=b^y9;b=e^a;a=c&(b^1);c=d^y14;d=c^y15;c=d^a;if(c){
S3B_CAP_C4();a=Q^y11;c=b^y18;b=c^y21;c=b^y22;b=c^y24;c=(b^1)&a;b=bC^y1;e=b^y11;b=e^y12;e=b^y19;b=e^y20;e=b^D;b=e^c;e=y2&b;b=bS^y2;f=b^e;if(!f){S3B_CAP_C5();b=d^y14;d=b^y16;b=d^D;d=a^y12;a=d^y16;e=a^y18;a=e^y19;e=a^c;a=(b^1)&(e^1);b=d^y6;d=b^y15;b=d^y17;d=b^y19;b=d^y20;d=b^y23;b=d^av;d=b^B;b=d^D;d=b^c;b=d^a;if(b){S3B_CAP_C6();b=y16^y17;c=b^a;a=s^y15;b=a^y17;a=c&(b^1);b=y17^a;if(b)m=m|2147483648u;}}}}}return m;}
static __attribute__((noinline)) u32 s15_yb_core_5(u32 y_hi) {
u8 y1=((y_hi>>1u)&1u),y2=((y_hi>>2u)&1u),y5=((y_hi>>5u)&1u),y6=((y_hi>>6u)&1u),y7=((y_hi>>7u)&1u),y8=((y_hi>>8u)&1u);u8 y9=((y_hi>>9u)&1u),y11=((y_hi>>11u)&1u),y12=((y_hi>>12u)&1u),y14=((y_hi>>14u)&1u),y15=((y_hi>>15u)&1u),y16=((y_hi>>16u)&1u);u8 y17=((y_hi>>17u)&1u),y18=((y_hi>>18u)&1u),y19=((y_hi>>19u)&1u),y20=((y_hi>>20u)&1u),y21=((y_hi>>21u)&1u),y22=((y_hi>>22u)&1u);u8 y23=((y_hi>>23u)&1u),y24=((y_hi>>24u)&1u);
u32 m;
u8 a,b,c,d,e,f,g,h,i,j,k,l,n,o,p,q,r,s,t,u,v,w,x,z,A,B,C,D,E,F,G,H,J,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,an,ao,ap,aq,ar,as,at,au,av,aw,ax,az,aA,aB,aC,aD,aE,aF,aG,aH,aJ,aK,aL,aM,aN,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,bz,bA,bB,bC,bD,bE,bF,bG,bH,bJ,bK,bL,bM,bN,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,ca,cb,cc,cd,ce,cf,cg,ch,ci,cj,ck,cl,cn,co,cp,cq,cr,cs;
a=y19^y5;b=y22^a;c=y18^y1;d=y15^b;e=y21^y24;f=y18^y5;g=y22^f;f=y1^d;h=y7^e;i=c^d;d=c^e;j=y18^y19;k=y1^a;l=y21^g;n=y21^i;o=y23^h;p=y23^d;q=a^c;a=y21^b;r=y21^f;s=y22&y23;t=j&(g^1);u=k&(i^1);i=(y21^1)&(y22^1);v=j&(l^1);j=k&(n^1);w=(y7^1)&(o^1);x=y1&(p^1);z=(y7^1)&h;A=(y1^1)&d;B=(y19^1)&(b^1);b=q&f;C=(y19^1)&(a^1);D=q&r;E=h^s;F=d^s;G=y20^y2;H=y16^G;G=y23^H;J=r^y24;r=A^G;K=y8^y22;L=y8^y15;M=y1^b;N=y8^w;P=y8^z;Q=y18^K;R=y22^s;S=y24^n;T=u^x;U=u^r;V=y5^y19;W=J^L;X=r^M;r=w^Q;Y=y23^W;Z=y18^y20;aa=Z^t;Z=k^G;ab=Z^T;Z=o^R;ac=p^R;ad=z^Q;ae=g^N;af=e^y15;e=af^y22;af=e^H;e=af^T;T=g^P;g=J^U;ag=p^K;K=ag^V;ag=y19^y20;ah=ag^B;ai=q^x;aj=ai^G;G=aj^M;M=L^S;L=x^b;ai=L^H;H=ai^J;J=H^V;L=S^X;S=(y7^1)&(E^1);E=(y1^1)&F;F=y23&(i^1);V=(y5^1)&(r^1);r=Y&(N^1);ai=aa&(ab^1);ab=(y7^1)&(Z^1);ak=y1&ac;al=(y5^1)&(ad^1);ad=(P^1)&W;an=aa&(U^1);ao=(y5^1)&(ae^1);ae=aa&e;ap=(y5^1)&(T^1);T=aa&(g^1);aa=K&(N^1);N=ah&(G^1);aq=(P^1)&M;P=ah&X;ar=ah&J;J=ah&L;as=Q^S;at=ag^t;au=h^F;h=d^F;av=Q^ab;aw=ah^y19;ah=y15^y18;ax=y5^y6;az=y8^y9;aA=y23^az;az=ax^aA;aB=y15^B;aC=E^x;aD=t^ah;aE=ak^A;aF=i^F;
aG=ah^aE;aE=az^aD;aD=aj^y15;aj=aD^u;aH=aj^aC;aj=V^ax;aJ=e^r;e=aJ^aE;aJ=U^aG;U=o^aF;o=p^aF;aK=al^ax;aL=g^ad;g=aL^aE;aE=G^ah;G=aE^aC;ah=H^y6;aC=ah^aa;ah=aC^aA;aA=ah^aB;ah=y6^V;aC=X^aG;X=y6^al;aE=L^y19;aG=aE^aq;aL=aG^az;aG=aL^aB;aB=(y5^1)&as;as=at&aH;aH=(y7^1)&au;au=(y1^1)&(h^1);aL=aj&(e^1);aj=(y5^1)&av;av=at&(aJ^1);at=(y7^1)&(U^1);U=y1&o;aJ=aK&(g^1);g=(aw^1)&G;G=(aA^1)&(ah^1);ah=(aw^1)&aC;aw=(X^1)&aG;X=ag^v;ag=y21^F;aG=y2^y16;aM=y20^aG;aG=Q^y21;Q=y21^y22;aN=aH^y8;aP=y8^at;aQ=i^au;aR=i^U;aS=i^ag;aT=au^o;aU=j^aM;aV=y18^y24;aW=U^y5;aX=y19^aW;aW=b^D;aY=aH^aG;aZ=W^ag;ba=aD^j;aD=ba^x;ba=aD^Q;aD=ba^aQ;ba=y1^aT;bb=ba^aU;ba=at^aG;bc=Y^aS;bd=af^y23;be=bd^j;bd=be^aR;be=bd^aV;bd=h^aU;aU=bd^aX;bf=l^aN;bg=l^aP;l=M^ag;bh=y20^C;bi=L^A;L=bi^aQ;aQ=L^aV;L=aQ^aW;aQ=D^aM;aM=aQ^aT;aQ=K^aS;aT=aC^ak;aC=aT^Q;aT=aC^aR;aC=aT^aW;aR=af^y15;af=aR^y22;aT=af^F;af=aT^D;aT=af^aX;aW=(y5^1)&aY;aX=aZ&(aN^1);aY=X&(aD^1);aD=X&bb;bb=(y5^1)&ba;ba=(aP^1)&bc;bi=X&be;be=X&aU;X=(y5^1)&bf;bf=(y5^1)&bg;bg=l&(aN^1);aN=(bh^1)&(L^1);L=(bh^1)&aM;aM=(aP^1)&aQ;aP=(bh^1)&(aC^1);bj=(bh^1)&(aT^1);
aT=ax^aW;bh=ax^bb;bk=aT^y5;bl=bh^y5;bn=y6^y9;bo=y8^bn;bp=y21^aW;bq=y21^bb;br=y22^y24;bs=F^br;bt=y19^bo;bu=bg^bp;bv=aM^bq;bw=y22^aG;aG=k^bo;k=aX^bn;bx=y14^y23;bz=y14^bw;bw=v^bo;bA=ba^bn;bB=c^bt;c=az^y18;az=y5^bn;bn=bs^bw;bw=bx^c;c=y11^bs;bs=aX^bp;bx=bs^aG;bs=aW^k;bC=bs^bz;bs=l^bp;bp=bs^k;k=bd^au;bs=k^aX;k=bs^bn;bs=ba^bq;bD=bs^aG;bs=aF^y11;aF=bs^y23;bs=aF^br;aF=bb^bz;br=aF^bA;aF=aQ^bq;aQ=aF^bA;aF=aU^y1;aU=aF^ba;aF=aU^bn;aU=bu^bB;bn=bu^bw;bq=aZ^bu;aZ=bq^az;bq=aR^y24;aR=bq^au;bq=aR^C;aR=bq^bg;bq=aR^D;aR=bq^bt;bq=bv^bB;bt=bv^bw;bu=bc^bv;bc=bu^az;az=aC^y5;aC=az^y15;az=aC^y23;aC=az^i;az=aC^C;aC=az^aM;az=aC^bo;aC=(c^1)&bx;bo=bC&bp;bu=aT&k;k=(bD^1)&bs;bv=br&aQ;bx=bh&aF;aF=(c^1)&(aU^1);bz=bn&aZ;bA=(aR^1)&(bk^1);aR=bq&bs;bE=bt&bc;bF=(bl^1)&az;az=y6^y24;bG=y20^y2;bH=y15^y16;bJ=bG^bH;bG=F^az;bK=y5^bJ;bL=y7^y21;bM=y19^bK;bN=y23^i;bP=bG^bN;bN=y6^y21;bQ=s^az;bR=t^u;bS=v^j;bT=au^bG;bU=y1^bJ;bV=U^bP;bW=B^b;bX=C^D;bY=az^bL;az=y18^bM;bZ=y19^bJ;ca=E^aB;cb=aW^bT;cc=y23^y22;cd=y23^bY;ce=y1^bK;bK=y1^bN;cf=ak^aj;cg=bb^bV;ch=X^bT;bT=x^ao;ci=bf^bV;bV=A^ap;
cj=bJ^bN;bJ=bG^bL;bG=bL^bP;bL=bM^bR;bN=bQ^bU;bP=bW^az;ck=cc^cf;cc=y20^as;as=bQ^ca;cf=as^bL;as=y20^aY;aY=bM^bS;bM=aY^cb;cl=y20^aD;aD=bu^bJ;bu=y20^ai;ai=aL^cd;aL=y20^av;av=bR^bN;cn=av^ck;co=y20^bi;bi=bS^bU;cp=bi^cg;cq=y20^be;be=bx^bG;bx=y20^an;an=aJ^bY;aJ=bS^bZ;cr=aJ^ch;aJ=y20^ae;ae=bK^bT;cs=ae^bL;ae=bS^ce;bL=ae^ci;ae=y20^T;T=bR^bV;bR=T^cj;T=y20^g;g=bW^ca;bS=g^bN;g=y20^aN;aN=bU^bX;bN=aN^cb;bU=y20^L;L=bA^bJ;bA=y20^N;N=G^cd;G=y20^ah;ah=bQ^bP;bQ=ah^ck;ah=y20^aP;aP=bX^az;ca=aP^cg;cb=y20^bj;bj=bF^bG;bF=y20^P;P=aw^bY;aw=bX^ce;ce=aw^ch;aw=y20^ar;ar=bW^bT;bT=ar^cj;ar=y18^bX;bW=ar^bZ;ar=bW^ci;bW=y20^J;J=bK^bV;bV=J^bP;J=((cc|cf))^1;bP=(((as^1)|bM))^1;bX=((cl|(aD^1)))^1;aD=(((bu^1)|ai))^1;ai=((aL|cn))^1;aL=(((co^1)|(cp^1)))^1;bu=((cq|be))^1;be=(((bx^1)|(an^1)))^1;an=((as|(cr^1)))^1;as=(((aJ^1)|(cs^1)))^1;aJ=((co|bL))^1;bx=(((ae^1)|bR))^1;ae=((T|(bS^1)))^1;T=(((g^1)|(bN^1)))^1;bZ=((bU|(L^1)))^1;L=(((bA^1)|N))^1;N=((G|bQ))^1;G=(((ah^1)|(ca^1)))^1;bA=((cb|bj))^1;bj=(((bF^1)|(P^1)))^1;P=((g|ce))^1;g=(((aw^1)|(bT^1)))^1;aw=((ah|ar))^1;ah=(((bW^1)|(bV^1)))^1;
m=0u;if(J){S3B_CAP_C2();J=W^s;W=y8^S;bF=(J^1)&(W^1);W=ax^aB;bU=cf^y8;bW=bU^y9;bU=bW^y18;bW=bU^y21;bU=bW^aB;bW=bU^bF;bU=W&(bW^1);W=bY^s;bW=W^bU;if(!bW){S3B_CAP_C3();W=aB^bF;bU=br^bb;bW=bU^ba;bU=bW^W;bW=J^y6;J=bW^y9;bW=J^y18;J=bW^y21;bW=J^W;J=(bU^1)&bW;W=f^y14;bU=W^y22;W=bU^J;if(!W){S3B_CAP_C4();J=Q^y11;W=J^y24;J=W^s;W=aG^y21;bU=W^aB;W=bU^bF;bF=J&(W^1);W=y1^y2;bU=W^E;W=J^y2;bW=W^y5;W=bW^y12;bW=W^y15;W=bW^y16;bW=W^y18;W=bW^y22;bW=W^bF;W=bW^u;bW=bU&W;W=cf^y2;bU=W^bW;if(!bU){S3B_CAP_C5();bU=bH^u;bW=J^y12;J=bW^y16;bW=J^y19;J=bW^bF;bW=(J^1)&bU;J=W^y1;W=J^y11;J=W^y12;W=J^y16;J=W^y17;W=J^y19;J=W^y21;W=J^y23;J=W^E;W=J^bF;J=W^bW;if(!J){S3B_CAP_C6();J=q^y17;W=J^y22;J=y16^y17;bF=J^bW;J=(W^1)&bF;W=y17^J;if(!W)m=m|1u;}}}}}if(bP){S3B_CAP_C2();J=bM^y8;W=J^y9;J=W^y18;W=J^y21;J=W^aW;W=J^aX;J=aT&W;W=bJ^J;if(W){S3B_CAP_C3();J=f^y14;W=J^y22;J=W^bo;if(!J){S3B_CAP_C4();J=y1^y2;W=J^au;J=bd^y1;aT=J^y5;J=aT^y11;aT=J^y12;J=aT^y15;aT=J^y20;J=aT^aC;aT=W&(J^1);J=bM^y2;W=J^aT;if(!W){S3B_CAP_C5();J=bH^j;W=c^y12;aT=W^y16;W=aT^y19;aT=W^aC;W=aT&J;J=bL^y2;aT=J^y11;
J=aT^y12;aT=J^y16;J=aT^y17;aT=J^y22;J=aT^aW;aT=J^aC;J=aT^W;aT=J^U;J=aT^bf;if(!J){S3B_CAP_C6();J=n^y15;aT=J^y17;J=y16^y17;bF=J^W;J=(aT^1)&bF;W=y17^J;if(!W)m=m|2u;}}}}}if(bX){S3B_CAP_C2();J=bC^y15;W=J^y22;J=W^y24;W=J^F;J=W^bo;if(J){S3B_CAP_C3();J=h^y2;W=J^au;J=c^y1;aT=J^y2;J=aT^y12;aT=J^y16;J=aT^y19;aT=J^aC;J=aT^j;bo=(W^1)&(J^1);J=bi^y2;W=J^y6;J=W^y15;W=J^y22;J=W^au;W=J^aW;J=W^bo;if(!J){S3B_CAP_C4();J=aT^y1;W=J^y2;J=n^y15;aT=J^y16;bi=aT^j;aT=(W^1)&(bi^1);W=o^y1;bi=W^y6;W=bi^y11;bi=W^y12;W=bi^y17;bi=W^y19;W=bi^y20;bi=W^v;W=bi^aW;bi=W^aC;W=bi^j;aC=W^aT;if(!aC){S3B_CAP_C5();W=J^y17;J=y16^y17;aC=J^aT;J=W&aC;W=y17^J;if(!W)m=m|4u;}}}}if(aD){S3B_CAP_C2();J=V^r;W=br^bb;aC=W^ba;W=aC^J;aC=K^y6;aD=aC^y9;aC=aD^y21;aD=aC^J;J=W&(aD^1);W=f^y14;aC=W^y22;W=aC^J;if(W){S3B_CAP_C3();J=aS^bs;W=aG^y21;aC=W^V;W=aC^r;aD=(J^1)&(W^1);W=y1^y2;aT=W^x;W=J^y2;bi=W^y5;W=bi^y12;bi=W^y16;W=bi^u;bi=W^aD;W=aT&(bi^1);aT=e^y2;e=aT^y8;aT=e^y9;e=aT^y18;aT=e^y21;e=aT^V;aT=e^r;e=aT^W;if(!e){S3B_CAP_C4();e=y16^y18;W=e^y22;e=W^u;W=J^y12;J=W^y16;W=J^y19;J=W^aD;W=e&(J^1);e=aC^y8;J=e^y9;
e=J^y11;J=e^y12;e=J^y17;J=e^y20;e=J^y24;J=e^t;e=J^u;J=e^aD;e=J^W;if(e){S3B_CAP_C5();e=y16^y17;J=e^W;e=q^y17;W=e^y22;e=J&(W^1);J=y17^e;if(!J)m=m|8u;}}}}if(ai){S3B_CAP_C2();e=R^Y;J=y8^ab;W=(J^1)&e;J=aj^W;Y=br^bb;ai=Y^ba;Y=ai^J;ai=e^y6;e=ai^y9;ai=e^y18;e=ai^y21;ai=e^J;e=(Y^1)&(ai^1);J=f^y14;Y=J^y22;J=Y^e;if(!J){S3B_CAP_C3();e=ax^aj;J=cn^y8;ai=J^y9;J=ai^y18;ai=J^y21;J=ai^aj;ai=J^W;J=e&(ai^1);e=Z^y6;ai=e^J;if(!ai){S3B_CAP_C4();e=aG^y21;J=e^aj;e=J^W;J=Z^y7;W=J^y11;J=W^y22;W=e&J;e=y1^y2;ai=e^ak;e=ac^y2;ac=e^y11;e=ac^y12;ac=e^y15;e=ac^y16;ac=e^y19;e=ac^u;ac=e^W;e=ai&(ac^1);ac=cn^y2;ai=ac^e;if(!ai){S3B_CAP_C5();e=J^y12;J=e^y16;e=J^y19;J=e^W;e=Y^y14;W=e^y16;e=W^u;W=(J^1)&e;e=J^y6;J=e^y15;e=J^y16;J=e^y17;e=J^y20;J=e^y22;e=J^y23;J=e^t;e=J^u;J=e^aj;e=J^W;if(!e){S3B_CAP_C6();e=y16^y17;J=e^W;e=q^y17;W=e^y22;e=J&W;J=y17^e;if(!J)m=m|16u;}}}}}if(aL){S3B_CAP_C2();e=f^y14;J=e^y22;e=J^bv;if(!e){S3B_CAP_C3();e=cp^y8;W=e^y9;e=W^y18;W=e^y21;e=W^bb;W=e^ba;e=bh&(W^1);W=bG^e;if(!W){S3B_CAP_C4();e=y1^y2;W=e^U;e=o^y2;Y=e^y11;e=Y^y12;Y=e^y15;e=Y^y16;Y=e^y19;e=Y^j;Y=e^k;
e=W&(Y^1);W=cp^y2;Y=W^e;if(Y){S3B_CAP_C5();e=bs^y12;W=e^y16;e=W^y19;W=e^k;e=J^y14;J=e^y16;e=J^j;J=(W^1)&e;e=W^y6;W=e^y15;e=W^y16;W=e^y17;e=W^y20;W=e^y23;e=W^i;W=e^v;e=W^j;W=e^bb;e=W^J;if(e){S3B_CAP_C6();e=y16^y17;W=e^J;e=n^y15;J=e^y17;e=W&J;J=y17^e;if(!J)m=m|32u;}}}}}if(bu){S3B_CAP_C2();e=aQ^y1;J=e^y5;e=J^y14;J=e^y15;e=J^y19;J=e^bv;if(J){S3B_CAP_C3();e=o^y2;J=e^U;e=bs^y2;W=e^y5;e=W^y12;W=e^y16;e=W^j;W=e^k;e=(J^1)&W;J=aY^y2;Y=J^y6;J=Y^y15;Y=J^y22;J=Y^U;Y=J^bb;J=Y^e;if(!J){S3B_CAP_C4();e=W^y2;J=e^y5;e=J^y19;J=e^j;e=Q^y16;W=e^y18;e=W^j;W=J&e;e=h^y5;J=e^y6;e=J^y11;J=e^y12;e=J^y17;J=e^y20;e=J^v;v=e^j;e=v^bb;v=e^k;e=v^W;if(!e){S3B_CAP_C5();e=y16^y17;k=e^W;e=n^y15;v=e^y17;e=k&(v^1);k=y17^e;if(!k)m=m|64u;}}}}if(be){S3B_CAP_C2();e=al^ad;k=br^bb;v=k^ba;k=v^e;v=aG^y18;J=v^y22;v=J^y24;J=v^e;e=k&(J^1);k=f^y14;v=k^y22;k=v^e;if(k){S3B_CAP_C3();e=ag^c;k=aG^y21;v=k^al;k=v^ad;v=k&e;k=y1^y2;J=A^k;W=e^y12;e=W^y16;Y=e^y19;e=Y^u;ac=e^v;e=ac^k;k=J&e;e=av^y2;J=e^y15;e=J^y19;J=e^y22;e=J^s;J=e^A;e=J^al;J=e^k;if(!J){S3B_CAP_C4();e=Y^v;k=q^y16;J=k^y22;k=J^u;Y=e&(k^1);e=W^y6;
k=e^y17;e=k^y20;k=e^y22;e=k^y23;k=e^t;e=k^u;k=e^al;e=k^v;k=e^Y;if(k){S3B_CAP_C5();e=y16^y17;k=Y^e;v=J^e;e=k&v;k=y17^e;if(!k)m=m|128u;}}}}if(an){S3B_CAP_C2();e=y6^X;k=bM^y9;v=k^y18;k=v^y21;v=k^aH;k=v^aW;v=k^aX;k=(e^1)&v;e=bJ^k;if(e){S3B_CAP_C3();e=y8^aH;k=X^e;e=bw^y21;v=e^aX;e=v^k;v=bp^y5;J=v^aW;v=J^k;k=e&v;J=e^y15;e=J^y22;J=e^y24;e=J^F;J=e^k;if(!J){S3B_CAP_C4();e=v^y18;k=e^y22;e=k^y24;k=e^F;e=(c^1)&k;k=y1^y2;v=k^au;k=bd^y1;J=k^y5;k=J^y11;J=k^y12;k=J^y15;J=k^y20;k=J^e;J=v&k;k=cr^y2;v=k^J;if(!v){S3B_CAP_C5();k=bH^j;v=c^y12;J=v^y16;v=J^y19;J=v^e;v=(J^1)&k;k=cp^y2;J=k^y11;k=J^y12;J=k^y16;k=J^y17;J=k^y22;k=J^U;J=k^bb;k=J^X;J=k^e;e=J^v;if(!e){S3B_CAP_C6();e=y16^y17;k=e^v;e=n^y15;v=e^y17;e=k&(v^1);k=y17^e;if(!k)m=m|1024u;}}}}}if(as){S3B_CAP_C2();e=y6^ao;k=cs^y5;v=k^y9;k=v^y18;v=k^y21;k=v^w;v=k^r;k=v^ao;v=(e^1)&(k^1);e=cd^v;if(!e){S3B_CAP_C3();e=y8^w;k=r^ao;r=e^k;e=bw^y21;k=e^r;e=bB^y22;v=e^y23;e=v^y24;v=e^r;e=k&(v^1);r=f^y14;v=r^y22;r=v^e;if(!r){S3B_CAP_C4();e=aS^bs;r=k^y1;k=r^y5;r=k^y14;k=r^y18;r=k^y19;k=(e^1)&(r^1);r=p^y2;J=y11^y12;W=J^y15;
J=W^y16;W=J^y19;J=W^u;W=J^k;J=W^r;W=x^r;r=(J^1)&W;J=cs^y2;W=J^r;if(!W){S3B_CAP_C5();r=e^y12;e=r^y16;r=e^y19;e=r^k;r=v^y14;v=r^y16;r=v^u;v=(e^1)&r;e=J^y1;r=e^y11;e=r^y12;r=e^y16;e=r^y17;r=e^y18;e=r^y19;r=e^y22;e=r^y24;r=e^x;e=r^k;k=e^v;if(!k){S3B_CAP_C6();e=y16^y17;k=e^v;e=q^y17;r=e^y22;e=k&r;k=y17^e;if(!k)m=m|2048u;}}}}}if(aJ){S3B_CAP_C2();e=y6^bf;k=cp^y9;r=k^y18;k=r^y21;r=k^at;k=r^bb;r=k^ba;k=(e^1)&(r^1);e=bG^k;if(!e){S3B_CAP_C3();e=y5^y8;k=at^bb;r=bf^e;e=k^r;k=br^e;r=aQ^e;v=k&r;k=r^y1;r=k^y5;k=r^y14;r=k^y15;k=r^y19;r=k^v;if(!r){S3B_CAP_C4();k=e^bD;e=(k^1)&bs;k=y1^y2;r=k^U;k=o^y2;v=k^y11;k=v^y12;v=k^y15;k=v^y16;v=k^y19;k=v^j;v=k^e;k=r&v;r=bL^y2;v=r^k;if(v){S3B_CAP_C5();k=bs^y12;r=k^y16;k=r^y19;r=k^e;k=f^y16;v=k^y22;k=v^j;j=r&k;k=bM^y2;r=k^y11;k=r^y12;r=k^y16;k=r^y17;r=k^y22;k=r^au;r=k^aW;k=r^bf;r=k^e;e=r^j;if(e){S3B_CAP_C6();e=y16^y17;k=e^j;e=n^y15;j=e^y17;e=k&j;j=y17^e;if(!j)m=m|16384u;}}}}}if(bx){S3B_CAP_C2();e=y6^ap;j=bR^y5;k=j^y9;j=k^y18;k=j^y21;j=k^z;k=j^ad;j=k^ap;k=(e^1)&j;e=bY^k;if(e){S3B_CAP_C3();e=y8^z;j=ad^ap;k=e^j;e=bw^y21;j=e^k;
e=bB^y22;n=e^y24;e=n^k;k=j&(e^1);j=f^y14;n=j^y22;j=n^k;if(!j){S3B_CAP_C4();j=ag^c;k=e^y18;e=k^y21;k=e^y22;e=k^y24;k=e&j;e=d^y2;d=e^A;e=az^y11;n=e^y12;e=n^y19;n=e^y20;e=n^y21;n=e^y24;e=n^u;n=e^k;e=d&(n^1);d=bR^y2;n=d^e;if(n){S3B_CAP_C5();d=bH^u;e=j^y12;j=e^y16;e=j^y19;j=e^k;e=j&d;d=j^y1;j=d^y6;d=j^y15;j=d^y16;d=j^y17;j=d^y18;d=j^y20;j=d^y23;d=j^t;j=d^u;d=j^ap;j=d^e;if(j){S3B_CAP_C6();d=y16^y17;j=d^e;d=q^y17;e=d^y22;d=j&(e^1);e=y17^d;if(!e)m=m|32768u;}}}}}if(ae){S3B_CAP_C2();d=M^s;e=y8^S;j=(d^1)&(e^1);d=bS^y5;e=d^y8;d=e^y9;e=d^y18;d=e^y21;e=d^aB;d=e^j;e=y6^aB;k=d&(e^1);d=bY^s;e=d^k;if(!e){S3B_CAP_C3();d=aB^j;e=bw^y21;k=e^d;e=aG^y5;n=e^y22;e=n^y24;n=e^s;e=n^d;d=(k^1)&e;e=q^y14;k=e^y15;e=k^d;if(!e){S3B_CAP_C4();d=Q^y11;e=d^y24;d=e^s;e=bB^y21;k=e^aB;e=k^j;j=d&e;e=aE^y11;k=e^y12;e=k^y20;k=e^y22;e=k^y23;k=e^s;e=k^A;k=e^j;e=y2^E;n=(k^1)&(e^1);e=bS^y2;k=e^n;if(k){S3B_CAP_C5();k=bH^b;n=d^y12;d=n^y16;n=d^y18;d=n^y19;n=d^j;d=k&(n^1);k=e^y11;e=k^y12;k=e^y16;e=k^y17;k=e^y18;e=k^y19;k=e^y21;e=k^y23;k=e^E;e=k^j;j=e^d;if(!j){S3B_CAP_C6();e=y16^y17;j=e^d;
d=f^y15;e=d^y17;d=j&e;e=y17^d;if(e)m=m|65536u;}}}}}if(T){S3B_CAP_C2();d=ce^y8;e=d^y9;d=e^y18;e=d^y21;d=e^X;e=d^bg;d=(e^1)&(bk^1);e=bJ^d;if(e){S3B_CAP_C3();d=q^y14;e=d^y15;d=e^bz;if(!d){S3B_CAP_C4();d=af^y5;e=d^y11;d=e^y12;e=d^y15;d=e^y18;e=d^y20;d=e^aF;e=y2^au;j=d&(e^1);d=bN^y2;e=d^j;if(e){S3B_CAP_C5();e=bH^D;j=c^y12;k=j^y16;j=k^y18;k=j^y19;j=k^aF;k=e&j;e=d^y11;d=e^y12;e=d^y16;d=e^y17;e=d^y18;d=e^y19;e=d^y22;d=e^y23;e=d^i;d=e^au;e=d^aF;d=e^k;if(!d){S3B_CAP_C6();d=y16^y17;e=d^k;d=a^y1;j=d^y17;d=e&j;e=y17^d;if(e)m=m|131072u;}}}}}if(bZ){S3B_CAP_C2();d=bn^y15;e=d^y22;d=e^y24;e=d^F;d=e^bz;if(d){S3B_CAP_C3();d=l^y2;e=d^y5;d=e^y8;e=d^y11;d=e^y12;e=d^y16;d=e^aF;e=d^D;j=h^y1;h=j^y2;j=h^au;h=(e^1)&(j^1);e=aP^y2;j=e^y6;e=j^y15;j=e^y22;e=j^au;j=e^aW;e=j^h;if(e){S3B_CAP_C4();e=a^y1;h=e^y16;j=h^D;h=d^y1;d=h^y2;h=j&(d^1);d=o^y1;j=d^y5;d=j^y6;j=d^y11;d=j^y12;j=d^y17;d=j^y20;j=d^aW;d=j^C;j=d^aF;d=j^D;j=d^h;if(j){S3B_CAP_C5();d=e^y17;e=y16^y17;j=e^h;e=j&(d^1);d=y17^e;if(d)m=m|262144u;}}}}if(L){S3B_CAP_C2();d=V^aa;e=bw^y21;h=e^d;e=aG^y5;j=e^y22;e=j^y23;j=e^y24;e=j^d;
d=h&(e^1);e=q^y14;h=e^y15;e=h^d;if(e){S3B_CAP_C3();d=aS^bs;e=bB^y21;h=e^V;e=h^aa;h=(d^1)&e;e=y16^y18;j=y22^b;k=j^e;j=d^y12;d=j^y19;j=d^h;d=j^e;e=(k^1)&(d^1);j=bK^y11;k=j^y12;j=k^y17;k=j^y20;j=k^y24;k=j^V;j=k^B;k=j^b;j=k^h;h=j^e;if(h){S3B_CAP_C4();h=d^y2;d=h^y5;h=d^y18;d=h^y19;h=d^b;d=y2^x;j=(h^1)&d;d=aA^y2;h=d^y5;d=h^y8;h=d^y9;d=h^y18;h=d^y21;d=h^V;h=d^aa;d=h^j;if(!d){S3B_CAP_C5();d=y16^y17;h=d^e;d=f^y15;e=d^y17;d=h&e;e=y17^d;if(e)m=m|524288u;}}}}if(N){S3B_CAP_C2();d=R^K;e=y8^ab;h=(e^1)&d;d=aj^h;e=bw^y21;j=e^d;e=aG^y5;k=e^y23;e=k^y24;k=e^s;e=k^d;d=(j^1)&(e^1);e=q^y14;j=e^y15;e=j^d;if(!e){S3B_CAP_C3();d=y6^aj;e=bQ^y5;k=e^y8;e=k^y9;k=e^y18;e=k^y21;k=e^aj;e=k^h;k=(d^1)&(e^1);d=Z^y6;e=d^k;if(!e){S3B_CAP_C4();d=bB^y21;e=d^aj;d=e^h;e=Z^y7;h=e^y11;e=h^y22;h=(d^1)&e;d=j^y14;j=d^y16;d=j^b;j=e^y12;e=j^y16;k=e^y18;e=k^y19;k=e^h;e=d&(k^1);d=j^y5;j=d^y6;d=j^y15;j=d^y17;d=j^y20;j=d^y22;d=j^y23;j=d^aj;d=j^B;j=d^b;d=j^h;h=d^e;if(!h){S3B_CAP_C5();d=y2^ak;h=k^y1;j=h^y2;h=j^y15;j=h^y18;h=j^y22;j=h^b;h=d&j;d=bQ^y2;j=d^h;if(!j){S3B_CAP_C6();d=y16^y17;h=d^e;
d=f^y15;e=d^y17;d=h&(e^1);e=y17^d;if(e)m=m|1048576u;}}}}}if(G){S3B_CAP_C2();d=q^y14;e=d^y15;d=e^bE;if(!d){S3B_CAP_C3();d=ar^y8;h=d^y9;d=h^y18;h=d^y21;d=h^bf;h=d^aM;d=(bl^1)&(h^1);h=bG^d;if(!h){S3B_CAP_C4();d=e^y14;e=d^y16;d=e^D;e=bs^y12;h=e^y16;e=h^y18;h=e^y19;e=h^aR;h=d&(e^1);d=c^y5;j=d^y6;d=j^y12;j=d^y15;d=j^y17;j=d^y20;d=j^bb;j=d^C;d=j^D;j=d^aR;d=j^h;if(d){S3B_CAP_C5();d=y2^U;j=e^y1;e=j^y2;j=e^y15;e=j^y18;j=e^y21;e=j^y22;j=e^D;e=d&j;d=ca^y2;j=d^e;if(j){S3B_CAP_C6();d=y16^y17;e=d^h;d=a^y1;h=d^y17;d=e&(h^1);e=y17^d;if(e)m=m|2097152u;}}}}}if(bA){S3B_CAP_C2();d=aQ^y1;e=d^y14;d=e^y15;e=d^y19;d=e^ba;e=d^aM;d=e^bE;if(d){S3B_CAP_C3();d=o^y1;e=d^y2;d=e^U;e=bs^y2;h=e^y5;e=h^y12;h=e^y16;e=h^D;j=e^aR;e=d&j;d=aN^y2;j=d^y6;d=j^y15;j=d^y22;k=j^U;j=k^bb;k=j^e;if(!k){S3B_CAP_C4();e=Q^y16;j=e^y18;e=j^D;j=h^y2;h=j^y5;j=h^y18;h=j^y19;j=h^aR;h=(e^1)&j;e=d^y11;d=e^y12;e=d^y16;d=e^y17;e=d^y19;d=e^y21;e=d^y24;d=e^F;e=d^bb;d=e^aR;e=d^h;if(e){S3B_CAP_C5();d=y16^y17;e=d^h;d=a^y1;h=d^y17;d=e&h;e=y17^d;if(e)m=m|4194304u;}}}}if(bj){S3B_CAP_C2();d=al^aq;e=bw^y21;h=e^d;
e=aG^y5;j=e^y22;e=j^y24;j=e^d;d=h&(j^1);e=q^y14;h=e^y15;e=h^d;if(e){S3B_CAP_C3();d=ag^c;e=bB^y21;h=e^al;e=h^aq;h=(e^1)&d;e=y2^A;j=d^y1;d=j^y2;j=d^y12;d=j^y16;j=d^y18;d=j^y19;j=d^b;k=j^h;j=(e^1)&k;e=aK^y16;k=e^y20;e=k^y22;k=e^y24;e=k^A;k=e^B;e=k^b;k=e^j;if(k){S3B_CAP_C4();e=f^y15;j=e^y16;k=j^b;j=d^y1;d=j^y2;j=d^h;d=k&j;h=j^y5;j=h^y6;h=j^y16;j=h^y17;h=j^y20;j=h^y22;h=j^y23;j=h^al;h=j^B;j=h^b;h=j^d;if(h){S3B_CAP_C5();h=e^y17;e=y16^y17;j=e^d;d=j&(h^1);e=y17^d;if(e)m=m|8388608u;}}}}if(P){S3B_CAP_C2();d=ax^X;e=ce^y9;h=e^y18;e=h^y21;h=e^aH;e=h^X;h=e^bg;e=d&(h^1);d=bJ^e;if(d){S3B_CAP_C3();d=y5^y8;e=aH^aW;h=X^d;d=e^h;e=bn^d;h=aZ^d;j=e&h;h=e^y15;e=h^y22;h=e^y24;e=h^F;h=e^j;if(!h){S3B_CAP_C4();e=d^aU;d=(c^1)&(e^1);e=af^y5;h=e^y11;e=h^y12;h=e^y15;e=h^y18;h=e^y20;e=h^d;h=y2^au;j=(e^1)&(h^1);e=ce^y2;h=e^j;if(h){S3B_CAP_C5();h=bH^D;j=c^y12;k=j^y16;j=k^y18;k=j^y19;j=k^d;k=h&(j^1);h=e^y11;e=h^y12;h=e^y16;e=h^y17;h=e^y18;e=h^y19;h=e^y22;e=h^y23;h=e^i;e=h^au;h=e^d;d=h^k;if(!d){S3B_CAP_C6();d=y16^y17;e=d^k;d=a^y1;h=d^y17;d=e&h;e=y17^d;if(e)m=m|67108864u;}}}}}
if(g){S3B_CAP_C2();d=ax^ao;e=bT^y9;g=e^y18;e=g^y21;g=e^w;e=g^ao;g=e^aa;e=d&(g^1);d=cd^e;if(!d){S3B_CAP_C3();d=y8^w;e=ao^aa;g=d^e;d=br^bb;e=d^ba;d=e^g;e=aG^y22;h=e^y23;e=h^y24;h=e^g;e=d&(h^1);g=q^y14;h=g^y15;g=h^e;if(!g){S3B_CAP_C4();e=aS^bs;g=d^y1;d=g^y5;g=d^y14;d=g^y19;g=(e^1)&d;d=H^y5;i=d^y11;d=i^y12;i=d^y20;d=i^y22;i=d^y23;d=i^x;i=d^g;d=p^y1;j=d^y2;d=j^x;j=i&(d^1);d=bT^y2;i=d^j;if(!i){S3B_CAP_C5();i=h^y14;h=i^y16;i=h^b;h=e^y12;e=h^y16;h=e^y18;e=h^y19;h=e^g;e=i&(h^1);h=d^y11;d=h^y12;h=d^y16;d=h^y17;h=d^y19;d=h^y22;h=d^y24;d=h^x;h=d^g;d=h^e;if(d){S3B_CAP_C6();d=y16^y17;g=d^e;d=f^y15;e=d^y17;d=g&(e^1);e=y17^d;if(e)m=m|134217728u;}}}}}if(aw){S3B_CAP_C2();d=ax^bf;e=ar^y9;g=e^y18;e=g^y21;g=e^at;e=g^bf;g=e^aM;e=d&(g^1);d=bG^e;if(!d){S3B_CAP_C3();d=y5^y8;e=at^bb;g=bf^d;d=e^g;e=bt^d;g=bc^d;h=e&g;e=g^y1;g=e^y5;e=g^y14;g=e^y15;e=g^y18;g=e^y19;e=g^h;if(!e){S3B_CAP_C4();e=d^bq;d=e&bs;e=q^y15;g=e^y16;e=g^D;g=bs^y12;h=g^y16;g=h^y18;h=g^y19;g=h^d;h=e&g;e=c^y6;i=e^y12;e=i^y15;i=e^y17;e=i^y20;i=e^bf;e=i^C;i=e^D;e=i^d;d=e^h;if(d){S3B_CAP_C5();d=y2^U;e=g^y1;g=e^y2;
e=g^y15;g=e^y18;e=g^y21;g=e^y22;e=g^D;g=d&(e^1);d=ar^y2;e=d^g;if(e){S3B_CAP_C6();d=y16^y17;e=d^h;d=a^y1;a=d^y17;d=e&(a^1);a=y17^d;if(a)m=m|1073741824u;}}}}}if(ah){S3B_CAP_C2();a=ax^ap;d=bV^y9;e=d^y18;d=e^y21;e=d^z;d=e^ap;e=d^aq;d=a&(e^1);a=bY^d;if(a){S3B_CAP_C3();a=y8^z;d=ap^aq;e=a^d;a=br^bb;d=a^ba;a=d^e;d=aG^y22;g=d^y24;d=g^e;e=a&(d^1);d=q^y14;g=d^y15;d=g^e;if(!d){S3B_CAP_C4();d=ag^c;c=a^y1;a=c^y5;c=a^y14;a=c^y19;c=(a^1)&d;a=aV^y2;e=a^y21;a=e^A;e=aE^y11;g=e^y12;e=g^y20;h=e^y22;e=h^y23;h=e^A;e=h^c;h=a&e;a=bV^y2;e=a^h;if(!e){S3B_CAP_C5();a=bH^b;b=d^y12;d=b^y16;b=d^y18;d=b^y19;b=d^c;d=a&b;a=g^y1;b=a^y2;a=b^y6;b=a^y16;a=b^y17;b=a^A;a=b^ap;b=a^B;a=b^c;b=a^d;if(!b){S3B_CAP_C6();a=y16^y17;b=a^d;a=f^y15;c=a^y17;a=b&c;b=y17^a;if(b)m=m|2147483648u;}}}}}return m;}
static __attribute__((noinline)) u32 s15_yb_core_6(u32 y_hi) {
u8 y1=((y_hi>>1u)&1u),y2=((y_hi>>2u)&1u),y5=((y_hi>>5u)&1u),y6=((y_hi>>6u)&1u),y7=((y_hi>>7u)&1u),y8=((y_hi>>8u)&1u);u8 y9=((y_hi>>9u)&1u),y11=((y_hi>>11u)&1u),y12=((y_hi>>12u)&1u),y14=((y_hi>>14u)&1u),y15=((y_hi>>15u)&1u),y16=((y_hi>>16u)&1u);u8 y17=((y_hi>>17u)&1u),y18=((y_hi>>18u)&1u),y19=((y_hi>>19u)&1u),y20=((y_hi>>20u)&1u),y21=((y_hi>>21u)&1u),y22=((y_hi>>22u)&1u);u8 y23=((y_hi>>23u)&1u),y24=((y_hi>>24u)&1u);
u32 m;
u8 a,b,c,d,e,f,g,h,i,j,k,l,n,o,p,q,r,s,t,u,v,w,x,z,A,B,C,D,E,F,G,H,J,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,an,ao,ap,aq,ar,as,at,au,av,aw,ax,az,aA,aB,aC,aD,aE,aF,aG,aH,aJ,aK,aL,aM,aN,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,bz,bA,bB,bC,bD,bE,bF,bG,bH,bJ,bK,bL,bM,bN,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,ca,cb,cc,cd,ce,cf,cg;
a=y19^y5;b=y21^y24;c=y1^a;d=b^c;c=y18^y22;e=y23^d;f=y5^c;g=y22^y15;h=y22^a;a=y7^b;i=y15^c;j=y18^y19;k=y21^f;l=y23^a;n=y18^e;o=e^g;p=y18^d;q=d^g;g=y21^h;r=e^i;s=d^i;t=y22&y23;u=j&(f^1);v=(y21^1)&(y22^1);w=j&(k^1);j=(y7^1)&(l^1);k=(n^1)&o;x=(y7^1)&a;z=p&q;A=(y19^1)&(h^1);B=(y19^1)&(g^1);g=e&r;C=(d^1)&s;D=a^t;E=p^t;F=q^t;G=d^t;H=s^t;J=y20^y2;K=y16^J;J=y8^j;L=y8^x;x=y5^y19;M=y22^t;N=o^K;P=y15^K;Q=y8^h;R=y1^Q;Q=y22^b;b=t^y15;S=y21^y24;T=g^P;U=C^N;V=c^J;W=y18^R;X=y18^y20;Y=X^u;X=i^y23;i=X^k;X=i^K;i=X^x;X=l^M;Z=o^M;aa=r^b;ab=c^L;c=r^z;ac=c^K;c=ac^S;K=f^J;ad=k^P;ae=ad^Q;ad=f^L;af=z^x;ag=af^N;af=y19^y20;ah=af^A;ai=h^y23;h=ai^T;ai=r^M;M=o^b;b=S^U;aj=Q^T;T=x^U;x=(y7^1)&(D^1);U=(E^1)&F;F=y23&(v^1);ak=(y5^1)&V;V=(W^1)&(J^1);al=Y&(i^1);an=(y7^1)&(X^1);ao=(Z^1)&(aa^1);ap=(y5^1)&ab;ab=(L^1)&W;aq=c&Y;ar=(y5^1)&K;as=Y&(ae^1);ae=(y5^1)&ad;ad=(ag^1)&Y;Y=G&H;H=R&(J^1);J=ah&h;at=(ai^1)&M;M=(L^1)&(R^1);L=ah&(b^1);b=ah&(aj^1);ai=ah&(T^1);T=a^F;a=p^F;p=af^u;au=d^F;d=ah^y19;ah=F^v;av=y22^y6;aw=y8^y9;ax=aj^g;az=av^aw;av=y21^F;aw=y21^ah;aA=K^j;j=ag^y22;K=t^z;ag=t^ax;
aB=y6^ar;aC=y6^ae;aD=u^az;aE=A^az;aF=j^K;j=q^av;K=l^ah;l=n^ah;n=o^aw;aG=x^aA;x=U^aF;aH=N^y5;aJ=aH^V;aH=aJ^k;aJ=aH^aD;aH=an^aA;an=ao^ag;aK=y19^ab;aL=aK^z;aK=aL^ax;aL=aK^aD;aD=s^av;av=e^ah;e=r^aw;ah=Y^aF;aw=y5^aB;aF=aj^y1;aj=aF^y23;aF=aj^H;aK=aF^aE;aF=at^ag;ag=y5^aC;aM=M^C;aN=aM^ax;aM=aN^aE;aE=(y7^1)&T;T=a&(j^1);aP=(y7^1)&(K^1);K=(l^1)&(n^1);aQ=(y5^1)&(aG^1);aR=p&x;x=(aB^1)&(aJ^1);aB=(y5^1)&(aH^1);aS=(an^1)&p;p=(aC^1)&aL;an=(au^1)&(aD^1);aC=av&(e^1);aT=(d^1)&ah;ah=aw&aK;aU=(d^1)&(aF^1);d=ag&(aM^1);aV=W^y21;aW=af^w;af=R^y21;aX=y21^v;aY=aA^y21;aA=g^aX;aZ=y5^aY;ba=y21^F;bb=aj^F;bc=ax^ba;ax=aA^bb;ba=aE^aZ;bb=y8^aE;bd=c^T;c=bd^z;bd=c^aX;c=T^ax;be=aP^aZ;aZ=y8^aP;bf=i^k;bg=bf^K;bf=bg^aX;aX=K^bc;bg=aE^aY;bh=aP^aY;bi=y20^B;bj=N^y24;N=bj^v;bj=N^an;N=an^ax;ax=h^aC;h=ax^aA;ax=aC^bc;aA=(y5^1)&(ba^1);ba=(aV^1)&(bb^1);bc=aW&(bd^1);bd=aW&c;c=(y5^1)&(be^1);be=(aZ^1)&aV;bk=bf&aW;bl=aX&aW;aX=(y5^1)&(bg^1);bg=(y5^1)&(bh^1);bh=af&(bb^1);bb=(bi^1)&bj;bn=(bi^1)&N;N=(aZ^1)&(af^1);aZ=(bi^1)&(h^1);h=(bi^1)&ax;bi=y6^y5;bo=P^y9;P=bi^bo;bo=y19^w;bp=aE^P;bq=y1^aP;br=P^bq;
P=y6^aX;bq=ba^T;bs=bq^bo;bq=bs^bp;bs=y6^bg;bt=be^K;bu=bt^bo;bo=bu^br;bt=aX^bi;bu=B^bh;bv=bu^an;bu=bv^bp;bp=bg^bi;bv=B^N;bw=bv^aC;bv=bw^br;br=(P^1)&(bq^1);bw=(bs^1)&(bo^1);bo=bt&bu;bx=bp&bv;bz=y6^y24;bA=y20^y2;bB=y15^y16;bC=bA^bB;bA=F^bz;bD=y1^bC;bE=y21^y7;bF=y18^y19;bG=y23^v;bH=bA^bG;bG=y6^y21;bJ=y5^u;bK=y23^bz;bL=B^bF;bM=A^bF;bF=bC^bA;bN=bD^bH;bP=w^T;bQ=w^K;bR=aA^bF;bS=y5^bL;bT=ak^bD;bU=c^bN;bV=ap^bC;bW=t^aQ;bX=t^y22;bY=aX^bF;bF=aB^bD;bZ=bg^bN;bN=bz^bC;bC=bz^bE;bz=bA^bE;bA=bE^bH;ca=bE^bK;bE=bG^bJ;cb=bG^bM;cc=bK^bX;bK=bW^bN;bW=bF^cc;bF=y20^bd;bd=bP^bR;bX=y20^al;al=k^bT;cc=al^bE;al=y20^bl;bl=bQ^bU;cd=y20^aq;aq=z^bV;ce=aq^bE;aq=y20^aR;aR=U^bJ;bE=aR^bK;aR=y5^bP;bP=aR^bY;aR=y20^bc;bc=br^bz;br=y20^as;as=x^ca;x=y20^aS;aS=ao^bJ;bJ=aS^bW;aS=y5^bQ;bQ=aS^bZ;aS=y20^bk;bk=bw^bA;bw=y20^ad;ad=p^bC;p=y20^bn;bn=an^bR;bR=bn^bS;cf=y20^J;J=g^bT;bT=J^cb;cg=y20^h;h=aC^bS;bS=h^bU;h=y20^L;L=C^bV;bU=L^cb;L=y20^aT;aT=Y^bM;bV=aT^bK;aT=an^bL;bK=aT^bY;aT=y20^bb;bb=bo^bz;bo=y20^b;b=ah^ca;ah=y20^aU;aU=at^bM;bM=aU^bW;aU=aC^bL;bL=aU^bZ;aU=y20^aZ;aZ=bx^bA;bx=y20^ai;ai=d^bC;
d=((bF|bd))^1;bW=(((bX^1)|(cc^1)))^1;bX=((al|(bl^1)))^1;bY=(((cd^1)|(ce^1)))^1;bZ=((aq|(bE^1)))^1;aq=(((bF^1)|(bP^1)))^1;bF=((aR|(bc^1)))^1;aR=(((br^1)|as))^1;as=((x|(bJ^1)))^1;x=(((al^1)|bQ))^1;al=((aS|bk))^1;aS=(((bw^1)|(ad^1)))^1;ad=((p|bR))^1;bc=(((cf^1)|(bT^1)))^1;bk=((cg|(bS^1)))^1;br=(((h^1)|(bU^1)))^1;h=((L|(bV^1)))^1;L=(((p^1)|(bK^1)))^1;p=((aT|(bb^1)))^1;aT=(((bo^1)|b))^1;b=((ah|(bM^1)))^1;ah=(((cg^1)|bL))^1;bb=((aU|aZ))^1;aU=(((bx^1)|(ai^1)))^1;m=0u;if(d){S3B_CAP_C2();d=bi^aA;ai=bq^y5;aZ=ai^y18;ai=aZ^y19;aZ=ai^y21;ai=aZ^y24;aZ=ai^F;ai=d&(aZ^1);aZ=bz^ai;if(aZ){S3B_CAP_C3();ai=y9^aE;aZ=ba^ai;ai=bG^y14;bo=ai^y18;ai=bo^aA;bo=ai^aZ;ai=d^y1;d=ai^y19;ai=d^y22;d=ai^aZ;ai=(bo^1)&d;aZ=a^y14;bo=aZ^y15;aZ=bo^ai;if(!aZ){S3B_CAP_C4();ai=y22^y24;aZ=F^ai;ai=y11^aZ;bq=d^y18;d=bq^aZ;aZ=(ai^1)&d;d=bD^y11;bq=d^y12;d=bq^y19;bq=d^y20;d=bq^T;bq=d^aZ;d=y2&(bq^1);bq=bd^y2;bw=bq^d;if(!bw){S3B_CAP_C5();d=bo^y14;bo=d^y16;d=bo^T;bo=ai^y12;ai=bo^y16;bo=ai^y19;ai=bo^aZ;bo=d&ai;d=bq^y11;ai=d^y12;d=ai^y16;ai=d^y17;d=ai^y19;ai=d^y22;d=ai^y23;ai=d^v;d=ai^aZ;ai=d^bo;
if(ai){S3B_CAP_C6();d=j^y15;ai=d^y17;d=y16^y17;aZ=d^bo;d=(ai^1)&aZ;ai=y17^d;if(!ai)m=m|4u;}}}}}if(bW){S3B_CAP_C2();d=bi^ak;ai=aJ^y5;aJ=ai^y18;ai=aJ^y19;aJ=ai^y21;ai=aJ^y23;aJ=ai^y24;ai=d&aJ;d=ca^ai;if(!d){S3B_CAP_C3();d=y9^ak;ai=V^d;d=bG^y8;aJ=d^y14;d=aJ^y18;aJ=d^ai;d=af^y6;aZ=d^ai;d=(aJ^1)&(aZ^1);ai=r^y14;aJ=ai^y22;ai=aJ^d;if(ai){S3B_CAP_C4();d=Q^y11;ai=d^y23;d=aZ^y18;aJ=d^y21;d=aJ^y22;aJ=d^y23;d=aJ^y24;aJ=(ai^1)&(d^1);d=i^y11;aZ=d^y12;d=aZ^y19;bo=d^y20;d=bo^y21;bo=d^y22;d=bo^y24;bo=d^aJ;d=y2&bo;bo=cc^y2;bq=bo^d;if(bq){S3B_CAP_C5();d=bB^k;bo=ai^y12;ai=bo^y16;bo=ai^y19;ai=bo^aJ;bo=ai&d;d=aZ^y1;ai=d^y2;d=ai^y6;ai=d^y16;d=ai^y17;ai=d^y18;d=ai^u;ai=d^ak;d=ai^aJ;ai=d^bo;if(!ai){S3B_CAP_C6();d=y16^y17;ai=d^bo;d=o^y15;aJ=d^y17;d=ai&(aJ^1);ai=y17^d;if(!ai)m=m|8u;}}}}}if(bX){S3B_CAP_C2();d=bi^c;ai=bl^y9;aJ=ai^y18;ai=aJ^y21;aJ=ai^aP;ai=aJ^c;aJ=ai^be;ai=d&aJ;aJ=bA^ai;if(!aJ){S3B_CAP_C3();ai=y9^aP;aJ=be^ai;ai=bG^y14;aZ=ai^y18;ai=aZ^c;aZ=ai^aJ;ai=d^y1;d=ai^y19;ai=d^y22;d=ai^aJ;ai=(aZ^1)&(d^1);aJ=l^y14;aZ=aJ^y15;aJ=aZ^ai;if(aJ){S3B_CAP_C4();ai=d^y18;
d=ai^y22;ai=d^y23;d=ai^y24;ai=d^v;d=ai^F;ai=bH^y6;aJ=ai^y11;ai=aJ^y22;aJ=d&ai;d=y1^y2;bo=bD^y11;bq=bo^y12;bo=bq^y19;bq=bo^y20;bo=bq^K;bq=bo^aJ;bo=d&bq;d=bl^y2;bq=d^bo;if(bq){S3B_CAP_C5();d=aZ^y14;aZ=d^y16;d=aZ^K;aZ=ai^y12;ai=aZ^y16;aZ=ai^y19;ai=aZ^aJ;aJ=(d^1)&(ai^1);d=ai^y6;ai=d^y15;d=ai^y16;ai=d^y17;d=ai^y20;ai=d^y23;d=ai^v;ai=d^w;d=ai^c;ai=d^K;d=ai^aJ;if(!d){S3B_CAP_C6();d=y16^y17;ai=d^aJ;d=n^y15;aJ=d^y17;d=ai&(aJ^1);ai=y17^d;if(!ai)m=m|64u;}}}}}if(bY){S3B_CAP_C2();d=bi^ap;ai=aL^y5;aJ=ai^y18;ai=aJ^y19;aJ=ai^y21;ai=aJ^y24;aJ=d&ai;d=bC^aJ;if(d){S3B_CAP_C3();d=y9^ap;ai=ab^d;d=bG^y8;aJ=d^y14;d=aJ^y18;aJ=d^ai;d=af^y6;af=d^ai;d=(aJ^1)&af;ai=s^y14;aJ=ai^y22;ai=aJ^d;if(!ai){S3B_CAP_C4();d=Q^y11;ai=af^y18;af=ai^y21;ai=af^y22;af=ai^y24;ai=(af^1)&d;af=y1^y2;aJ=ac^y1;ac=aJ^y11;aJ=ac^y12;ac=aJ^y19;aJ=ac^y20;ac=aJ^y22;aJ=ac^y23;ac=aJ^ai;aJ=af&ac;ac=ce^y2;af=ac^aJ;if(af){S3B_CAP_C5();af=bB^z;aJ=d^y12;d=aJ^y16;aJ=d^y19;d=aJ^ai;aJ=af&(d^1);d=ac^y1;ac=d^y11;d=ac^y12;ac=d^y16;d=ac^y17;ac=d^y19;d=ac^y21;ac=d^y22;d=ac^y23;ac=d^ai;d=ac^aJ;if(!d){
S3B_CAP_C6();d=y16^y17;ac=d^aJ;d=q^y15;af=d^y17;d=ac&(af^1);ac=y17^d;if(!ac)m=m|128u;}}}}}if(bZ){S3B_CAP_C2();d=aG^f;ac=(W^1)&(d^1);d=y6^aQ;af=aL^y18;ai=af^y19;af=ai^t;ai=af^ac;af=ai^U;ai=af^ab;af=ai^z;ai=(d^1)&af;d=D^y6;af=d^ai;if(!af){S3B_CAP_C3();d=ac^aQ;ac=aY^y6;af=ac^y9;ac=af^y14;af=ac^y22;ac=af^d;af=az^y1;ai=af^y19;af=ai^y21;ai=af^d;d=(ac^1)&(ai^1);ac=E^y14;af=ac^y15;ac=af^d;if(ac){S3B_CAP_C4();d=Q^y11;ac=d^t;d=ai^y18;ai=d^y21;d=ai^y22;ai=d^y24;d=ai^t;ai=ac&d;d=bD^y11;aJ=d^y12;d=aJ^y19;aJ=d^y20;d=aJ^U;aJ=d^ai;d=y2&aJ;aJ=bE^y2;aL=aJ^d;if(!aL){S3B_CAP_C5();d=ac^y12;ac=d^y16;d=ac^y19;ac=d^ai;d=af^y14;af=d^y16;d=af^U;U=ac&(d^1);d=aJ^y11;ac=d^y12;d=ac^y16;ac=d^y17;d=ac^y19;ac=d^y21;d=ac^y23;ac=d^ai;d=ac^U;if(d){S3B_CAP_C6();d=y16^y17;ac=d^U;d=G^y17;G=d^y22;d=ac&G;G=y17^d;if(!G)m=m|256u;}}}}}if(aq){S3B_CAP_C2();d=bd^y8;G=d^y9;d=G^y18;G=d^y21;d=G^aA;G=d^ba;d=(P^1)&(G^1);G=bz^d;if(G){S3B_CAP_C3();d=bt^y8;G=d^y9;d=G^y14;G=d^y18;d=G^y21;G=d^ba;d=az^y1;P=d^y19;d=P^ba;P=d^aX;d=G&P;G=a^y14;U=G^y15;G=U^d;if(!G){S3B_CAP_C4();d=y22^y24;G=F^d;d=y11^G;ac=P^y18;
P=ac^G;G=(d^1)&P;P=bD^y11;ac=P^y12;P=ac^y19;ac=P^y20;P=ac^T;ac=P^G;P=y2&ac;ac=bP^y2;af=ac^P;if(!af){S3B_CAP_C5();P=d^y12;d=P^y16;P=d^y19;d=P^G;P=U^y14;U=P^y16;P=U^T;U=(d^1)&P;d=ac^y11;P=d^y12;d=P^y16;P=d^y17;d=P^y19;P=d^y22;d=P^y23;P=d^v;d=P^G;G=d^U;if(G){S3B_CAP_C6();d=y16^y17;G=d^U;d=j^y15;P=d^y17;d=G&(P^1);G=y17^d;if(!G)m=m|512u;}}}}}if(bF){S3B_CAP_C2();d=aE^ba;G=bt^y9;P=G^y14;G=P^y18;P=G^y21;G=P^d;P=az^y1;U=P^y8;P=U^y19;U=P^aX;P=U^d;d=G&P;G=a^y14;a=G^y15;G=a^d;if(!G){S3B_CAP_C3();d=y22^y24;G=F^d;d=y11^G;U=P^y18;P=U^G;G=(d^1)&P;P=y1^y2;U=a^y11;a=U^y12;U=a^y14;a=U^y16;U=a^y19;a=U^T;U=a^G;a=U^P;U=P&(a^1);a=aW^y6;P=a^y15;a=P^y16;P=a^y18;a=P^y21;P=a^T;a=P^aX;P=a^U;if(P){S3B_CAP_C4();P=bB^T;T=d^y12;d=T^y16;T=d^y19;d=T^G;T=d&P;d=a^y1;a=d^y11;d=a^y12;a=d^y16;d=a^y17;a=d^y19;d=a^y22;a=d^y23;d=a^v;a=d^G;d=a^T;if(d){S3B_CAP_C5();a=y16^y17;d=a^T;a=j^y15;j=a^y17;a=d&(j^1);d=y17^a;if(!d)m=m|1024u;}}}}if(aR){S3B_CAP_C2();a=y21^V;d=aw^y8;j=d^y9;d=j^y14;j=d^y18;d=j^a;j=az^y1;G=j^y19;j=G^ar;G=j^a;a=d&(G^1);d=r^y14;j=d^y22;d=j^a;if(d){S3B_CAP_C3();
a=Q^y11;d=a^y23;a=G^y18;j=a^y21;a=j^y22;j=a^y23;a=j^y24;j=(d^1)&(a^1);a=y1^y2;r=bD^y11;G=r^y12;r=G^y19;G=r^y20;r=G^k;k=r^j;r=a&(k^1);a=i^y1;i=a^y2;a=i^y6;i=a^y22;a=i^y24;i=a^u;k=i^ar;i=k^r;if(i){S3B_CAP_C4();i=d^y12;d=i^y16;i=d^y19;d=i^j;i=a^y6;a=i^y20;i=a^y21;a=d&(i^1);d=k^y1;i=d^y11;d=i^y12;i=d^y16;d=i^y17;i=d^y19;d=i^y21;i=d^y22;d=i^y23;i=d^j;d=i^a;if(d){S3B_CAP_C5();d=y16^y17;i=d^a;a=o^y15;d=a^y17;a=i&(d^1);d=y17^a;if(!d)m=m|2048u;}}}}if(as){S3B_CAP_C2();a=aH^f;d=(a^1)&W;a=y6^aB;i=bJ^y5;j=i^y8;i=j^y9;j=i^y18;i=j^y21;j=i^d;i=j^aB;j=(a^1)&i;a=X^y6;i=a^j;if(!i){S3B_CAP_C3();a=d^aB;d=aY^y6;i=d^y9;d=i^y14;i=d^y22;d=i^a;i=az^y1;j=i^y19;i=j^y21;j=i^a;a=(d^1)&j;d=aa^y14;i=d^y15;d=i^a;if(d){S3B_CAP_C4();a=y23^t;d=S^y11;k=d^a;d=j^y18;j=d^y21;d=j^y24;j=d^a;a=k&(j^1);d=y1^y2;j=bD^y11;r=j^y12;j=r^y19;r=j^y20;j=r^ao;r=j^a;j=d&(r^1);d=bJ^y2;r=d^j;if(!r){S3B_CAP_C5();j=k^y12;k=j^y16;j=k^y19;k=j^a;j=i^y14;i=j^y16;j=i^ao;i=k&(j^1);j=d^y1;d=j^y11;j=d^y12;d=j^y16;j=d^y17;d=j^y19;j=d^y21;d=j^y23;j=d^a;a=j^i;if(a){S3B_CAP_C6();a=y16^y17;d=a^i;a=Z^y15;i=a^y17;
a=d&(i^1);d=y17^a;if(!d)m=m|4096u;}}}}}if(x){S3B_CAP_C2();a=bl^y8;d=a^y9;a=d^y18;d=a^y21;a=d^c;d=a^be;a=(bs^1)&d;d=bA^a;if(!d){S3B_CAP_C3();a=bp^y8;d=a^y9;a=d^y14;d=a^y18;a=d^y21;d=a^be;a=az^y1;i=a^y19;a=i^be;i=a^bg;a=d&(i^1);d=l^y14;j=d^y15;d=j^a;if(d){S3B_CAP_C4();a=i^y18;d=a^y22;a=d^y23;d=a^y24;a=d^v;d=a^F;a=bH^y6;i=a^y11;a=i^y22;i=d&a;d=y1^y2;k=bD^y11;r=k^y12;k=r^y19;r=k^y20;k=r^K;r=k^i;k=d&(r^1);d=bQ^y2;r=d^k;if(r){S3B_CAP_C5();k=j^y14;j=k^y16;k=j^K;j=a^y12;a=j^y16;j=a^y19;a=j^i;j=(k^1)&a;a=d^y1;d=a^y11;a=d^y12;d=a^y16;a=d^y17;d=a^y19;a=d^y22;d=a^y23;a=d^v;d=a^i;a=d^j;if(!a){S3B_CAP_C6();a=y16^y17;d=a^j;a=n^y15;i=a^y17;a=d&(i^1);d=y17^a;if(!d)m=m|8192u;}}}}}if(al){S3B_CAP_C2();a=aP^be;d=bp^y9;i=d^y14;d=i^y18;i=d^y21;d=i^a;i=az^y1;j=i^y8;i=j^y19;j=i^bg;i=j^a;a=d&(i^1);d=l^y14;j=d^y15;d=j^a;if(d){S3B_CAP_C3();a=i^y18;d=a^y22;a=d^y23;d=a^y24;a=d^v;d=a^F;a=bH^y6;i=a^y11;a=i^y22;i=d&a;d=bf^y11;j=d^y12;d=j^y19;j=d^y20;k=j^y22;j=k^y24;k=j^F;j=k^i;k=y2&(j^1);j=bT^y2;l=j^w;j=l^ak;l=j^K;j=l^bg;l=j^k;j=l^A;k=j^g;if(k){S3B_CAP_C4();j=bB^K;k=a^y12;a=k^y16;k=a^y19;
a=k^i;k=j&(a^1);a=d^y1;d=a^y2;a=d^y5;d=a^y6;a=d^y16;d=a^y17;a=d^w;d=a^bg;a=d^i;d=a^k;if(d){S3B_CAP_C5();a=y16^y17;d=a^k;a=n^y15;i=a^y17;a=d&(i^1);d=y17^a;if(!d)m=m|16384u;}}}}if(aS){S3B_CAP_C2();a=y21^ab;d=ag^y8;i=d^y9;d=i^y14;i=d^y18;d=i^a;i=az^y1;j=i^y19;i=j^ae;j=i^a;a=d&j;d=s^y14;i=d^y22;d=i^a;if(!d){S3B_CAP_C3();a=Q^y11;d=j^y18;j=d^y21;d=j^y22;j=d^y24;d=(j^1)&a;j=bD^y11;k=j^y12;j=k^y19;k=j^y20;j=k^z;k=j^d;j=y2&k;k=ce^y2;l=k^y18;k=l^y19;l=k^y21;k=l^y24;l=k^ap;k=l^ae;l=k^j;if(!l){S3B_CAP_C4();j=i^y14;i=j^y16;j=i^z;i=a^y12;a=i^y16;i=a^y19;a=i^d;i=j&(a^1);a=k^y11;j=a^y12;a=j^y16;j=a^y17;a=j^y19;j=a^y21;a=j^y22;j=a^y23;a=j^d;d=a^i;if(!d){S3B_CAP_C5();a=y16^y17;d=a^i;a=q^y15;i=a^y17;a=d&(i^1);d=y17^a;if(!d)m=m|32768u;}}}}if(ad){S3B_CAP_C2();a=bu^y5;d=a^y19;a=d^y21;d=a^y24;a=d^F;d=y6^aA;i=(a^1)&(d^1);a=bz^i;if(a){S3B_CAP_C3();a=d^y9;d=y18^aE;i=bh^a;a=d^i;d=y5^y14;i=d^y21;d=i^a;i=y1^y19;j=i^y22;i=j^a;a=(d^1)&(i^1);d=au^y14;j=d^y15;d=j^a;if(d){S3B_CAP_C4();a=y22^y24;d=F^a;a=y11^d;k=i^y18;i=k^d;d=(a^1)&i;i=bD^y11;k=i^y12;i=k^y18;k=i^y19;i=k^y20;k=i^an;
i=k^d;k=y2&(i^1);i=bR^y2;l=i^k;if(!l){S3B_CAP_C5();k=j^y14;j=k^y16;k=j^an;j=a^y12;a=j^y16;j=a^y18;a=j^y19;j=a^d;a=(k^1)&j;j=i^y11;i=j^y12;j=i^y16;i=j^y17;j=i^y18;i=j^y19;j=i^y22;i=j^y23;j=i^v;i=j^d;d=i^a;if(d){S3B_CAP_C6();d=y16^y17;i=d^a;a=aD^y15;d=a^y17;a=i&(d^1);d=y17^a;if(d)m=m|262144u;}}}}}if(bc){S3B_CAP_C2();a=aK^y5;d=a^y19;a=d^y21;d=a^y23;a=d^y24;d=y6^ak;i=a&(d^1);a=ca^i;if(!a){S3B_CAP_C3();a=y6^y9;d=ak^H;i=a^d;a=aY^y14;d=a^y22;a=d^i;d=aV^y5;j=d^i;d=(a^1)&j;a=o^y14;i=a^y22;a=i^d;if(!a){S3B_CAP_C4();a=Q^y11;d=a^y23;a=j^y18;i=a^y21;a=i^y22;i=a^y23;a=i^y24;i=(d^1)&(a^1);a=aj^y1;j=a^y5;a=j^y11;j=a^y12;a=j^y18;j=a^y20;a=j^y22;j=a^i;a=y2&(j^1);j=bT^y2;k=j^a;if(k){S3B_CAP_C5();a=bB^g;k=d^y12;d=k^y16;k=d^y18;d=k^y19;k=d^i;d=a&k;a=j^y11;j=a^y12;a=j^y16;j=a^y17;a=j^y18;j=a^y19;a=j^y21;j=a^y22;a=j^y23;j=a^i;a=j^d;if(!a){S3B_CAP_C6();a=y16^y17;i=a^d;a=aa^y17;d=a^t;a=i&(d^1);d=y17^a;if(d)m=m|524288u;}}}}}if(bk){S3B_CAP_C2();a=y6^c;d=bL^y9;i=d^y18;d=i^y21;i=d^aP;d=i^bg;i=d^N;d=(a^1)&i;i=bA^d;if(!i){S3B_CAP_C3();d=a^y9;a=y18^aP;i=N^d;d=a^i;a=y5^y14;
i=a^y21;a=i^d;i=y1^y19;j=i^y22;i=j^d;d=(a^1)&i;a=av^y14;j=a^y15;a=j^d;if(!a){S3B_CAP_C4();a=i^y18;d=a^y22;a=d^y23;d=a^y24;a=d^v;d=a^F;a=bH^y6;i=a^y11;a=i^y22;i=d&a;d=j^y14;j=d^y16;d=j^aC;j=a^y12;a=j^y16;j=a^y18;a=j^y19;j=a^i;a=d&(j^1);d=ax^y2;j=d^y5;d=j^y6;j=d^y11;d=j^y12;j=d^y16;d=j^y17;j=d^c;c=j^B;d=c^i;c=d^a;if(!c){S3B_CAP_C5();c=y1^y2;d=bD^y11;j=d^y12;d=j^y18;j=d^y19;d=j^y20;j=d^aC;d=j^i;i=c&d;c=bS^y2;d=c^i;if(d){S3B_CAP_C6();c=y16^y17;d=c^a;a=e^y15;c=a^y17;a=d&(c^1);c=y17^a;if(c)m=m|4194304u;}}}}}if(br){S3B_CAP_C2();a=y6^ap;c=aM^y5;d=c^y19;c=d^y21;d=c^y24;c=(a^1)&d;a=bC^c;if(a){S3B_CAP_C3();a=y6^y9;c=ap^M;d=a^c;a=aY^y14;c=a^y22;a=c^d;c=aV^y5;i=c^d;c=(a^1)&(i^1);a=q^y14;d=a^y22;a=d^c;if(a){S3B_CAP_C4();a=Q^y11;c=i^y18;d=c^y21;c=d^y22;d=c^y24;c=(d^1)&a;d=y1^y2;i=aN^y5;j=i^y11;i=j^y12;j=i^y18;i=j^y20;j=i^y22;i=j^M;j=i^c;i=d&(j^1);d=bU^y2;j=d^i;if(j){S3B_CAP_C5();i=bB^C;j=a^y12;a=j^y16;j=a^y18;a=j^y19;j=a^c;a=i&(j^1);i=d^y1;d=i^y11;i=d^y12;d=i^y16;i=d^y17;d=i^y18;i=d^y19;d=i^y21;i=d^y22;d=i^y23;i=d^c;c=i^a;if(!c){S3B_CAP_C6();c=y16^y17;
d=c^a;a=s^y15;c=a^y17;a=d&(c^1);c=y17^a;if(c)m=m|8388608u;}}}}}if(h){S3B_CAP_C2();a=aG^f;c=R&(a^1);a=bi^aQ;d=aM^y19;h=d^t;d=h^c;h=d^Y;d=h^M;h=d^C;d=a&h;a=D^y6;h=a^d;if(!h){S3B_CAP_C3();a=y9^aQ;d=c^a;a=bG^y8;c=a^y14;a=c^y18;c=a^d;a=aV^y6;h=a^d;a=(c^1)&h;c=Z^y14;d=c^y23;c=d^a;if(!c){S3B_CAP_C4();a=h^y18;c=a^y21;a=c^y22;c=a^y24;a=c^t;c=Q^y11;h=c^t;c=a&h;a=bD^y11;i=a^y12;a=i^y18;i=a^y19;a=i^y20;i=a^Y;a=i^c;i=y2&a;a=bV^y2;j=a^i;if(!j){S3B_CAP_C5();i=d^y14;d=i^y16;i=d^Y;d=h^y12;h=d^y16;d=h^y18;h=d^y19;d=h^c;h=i&d;d=a^y11;a=d^y12;d=a^y16;a=d^y17;d=a^y18;a=d^y19;d=a^y21;a=d^y23;d=a^c;a=d^h;if(a){S3B_CAP_C6();a=y16^y17;c=a^h;a=E^y17;d=a^y22;a=c&d;c=y17^a;if(c)m=m|16777216u;}}}}}if(L){S3B_CAP_C2();a=bK^y8;c=a^y9;a=c^y18;c=a^y21;a=c^aX;c=a^bh;a=bt&(c^1);c=bz^a;if(c){S3B_CAP_C3();a=y9^aX;c=bh^a;a=bG^y8;d=a^y14;a=d^y18;d=a^c;a=W^y6;h=a^c;a=d&(h^1);c=au^y14;d=c^y15;c=d^a;if(c){S3B_CAP_C4();a=y22^y24;c=F^a;a=h^y18;h=a^c;a=y11^c;c=h&(a^1);h=bD^y11;i=h^y12;h=i^y18;i=h^y19;h=i^y20;i=h^an;h=i^c;i=y2&h;h=bK^y2;j=h^i;if(!j){S3B_CAP_C5();h=d^y14;d=h^y16;h=d^an;
d=a^y12;a=d^y16;i=a^y18;a=i^y19;i=a^c;a=(h^1)&(i^1);h=d^y6;d=h^y15;h=d^y17;d=h^y20;h=d^y23;d=h^v;h=d^aX;d=h^B;h=d^an;d=h^c;c=d^a;if(c){S3B_CAP_C6();c=y16^y17;d=c^a;a=aD^y15;c=a^y17;a=d&(c^1);c=y17^a;if(c)m=m|33554432u;}}}}}if(p){S3B_CAP_C2();a=y9^aE;c=aX^bh;d=a^c;a=bG^y14;c=a^y18;a=c^d;c=W^y6;h=c^y8;c=h^d;d=a&(c^1);a=au^y14;h=a^y15;a=h^d;if(a){S3B_CAP_C3();a=y22^y24;d=F^a;a=y11^d;h=c^y18;c=h^d;d=(a^1)&c;c=y1^y2;h=bn^y5;i=h^y6;h=i^y11;i=h^y12;h=i^y18;i=h^y20;h=i^y21;i=h^aA;h=i^d;i=c&h;c=bK^y2;h=c^y5;c=h^y19;h=c^y21;c=h^y24;h=c^F;c=h^i;if(!c){S3B_CAP_C4();c=bB^an;h=a^y12;a=h^y16;h=a^y18;a=h^y19;h=a^d;a=c&h;c=bj^y2;h=c^y6;c=h^y11;h=c^y12;c=h^y16;h=c^y17;c=h^aX;h=c^B;c=h^d;d=c^a;if(!d){S3B_CAP_C5();c=y16^y17;d=c^a;a=aD^y15;c=a^y17;a=d&(c^1);c=y17^a;if(c)m=m|67108864u;}}}}if(aT){S3B_CAP_C2();a=y9^ar;c=H^a;a=bG^y8;d=a^y14;a=d^y18;d=a^c;a=aV^y6;h=a^c;a=d&h;c=o^y14;d=c^y22;c=d^a;if(!c){S3B_CAP_C3();a=h^y18;c=a^y21;a=c^y22;c=a^y23;a=c^y24;c=Q^y11;h=c^y23;c=(a^1)&(h^1);a=y1^y2;i=J^y11;j=i^y12;i=j^y18;j=i^y19;i=j^y20;j=i^ak;i=j^c;j=a&(i^1);
a=aj^y2;i=a^y6;a=i^y18;i=a^y21;a=i^y22;i=a^ar;a=i^A;i=a^j;if(!i){S3B_CAP_C4();a=d^y14;d=a^y16;a=d^g;d=h^y12;h=d^y16;i=h^y18;h=i^y19;i=h^c;h=a&i;a=d^y6;d=a^y15;a=d^y17;d=a^y19;a=d^y20;d=a^y23;a=d^ar;d=a^A;a=d^g;d=a^c;a=d^h;if(!a){S3B_CAP_C5();a=y16^y17;c=a^h;a=aa^y17;d=a^t;a=c&(d^1);c=y17^a;if(c)m=m|134217728u;}}}}if(b){S3B_CAP_C2();a=aH^f;b=(a^1)&(R^1);a=bi^aB;c=bM^y8;d=c^y9;c=d^y18;d=c^y21;c=d^aB;d=c^b;c=a&d;a=X^y6;d=a^c;if(!d){S3B_CAP_C3();a=y9^aB;c=b^a;a=bG^y8;b=a^y14;a=b^y18;b=a^c;a=aV^y6;d=a^c;a=(b^1)&(d^1);b=o^y14;c=b^t;b=c^a;if(!b){S3B_CAP_C4();a=y23^t;b=S^y11;f=b^a;b=d^y18;d=b^y21;b=d^y24;d=b^a;a=f&(d^1);b=f^y12;d=b^y16;b=d^y18;d=b^y19;b=d^a;d=c^y14;c=d^y16;d=c^at;c=b&d;b=aF^y2;d=b^y6;b=d^y11;d=b^y12;b=d^y16;d=b^y17;b=d^aB;d=b^A;b=d^a;d=b^c;if(d){S3B_CAP_C5();b=y1^y2;d=bD^y11;f=d^y12;d=f^y18;f=d^y19;d=f^y20;f=d^at;d=f^a;a=b&(d^1);b=bM^y2;d=b^a;if(!d){S3B_CAP_C6();a=y16^y17;b=a^c;a=E^y17;c=a^y23;a=b&(c^1);b=y17^a;if(b)m=m|268435456u;}}}}}if(ah){S3B_CAP_C2();a=bL^y8;b=a^y9;a=b^y18;b=a^y21;a=b^bg;b=a^N;a=bp&b;b=bA^a;if(!b){S3B_CAP_C3();
a=y9^bg;b=N^a;a=bG^y8;c=a^y14;a=c^y18;c=a^b;a=W^y6;d=a^b;a=c&d;b=av^y14;c=b^y15;b=c^a;if(!b){S3B_CAP_C4();a=d^y18;b=a^y22;a=b^y23;b=a^y24;a=b^v;b=a^F;a=bH^y6;d=a^y11;a=d^y22;d=b&a;b=c^y14;c=b^y16;b=c^aC;c=a^y12;a=c^y16;c=a^y18;a=c^y19;c=a^d;a=b&c;b=ax^y2;c=b^y6;b=c^y11;c=b^y12;b=c^y16;c=b^y17;b=c^bg;c=b^B;b=c^d;c=b^a;if(!c){S3B_CAP_C5();b=y1^y2;c=bD^y11;f=c^y12;c=f^y18;f=c^y19;c=f^y20;f=c^aC;c=f^d;d=b&(c^1);b=bL^y2;c=b^d;if(c){S3B_CAP_C6();b=y16^y17;c=b^a;a=e^y15;b=a^y17;a=c&(b^1);b=y17^a;if(b)m=m|536870912u;}}}}}if(bb){S3B_CAP_C2();a=y9^aP;b=bg^N;c=a^b;a=bG^y14;b=a^y18;a=b^c;b=W^y6;d=b^y8;b=d^c;c=a&b;a=av^y14;d=a^y15;a=d^c;if(!a){S3B_CAP_C3();a=b^y18;b=a^y22;a=b^y23;b=a^y24;a=b^v;b=a^F;a=bH^y6;c=a^y11;a=c^y22;d=b&a;b=c^y2;c=b^y5;b=c^y12;c=b^y15;b=c^y16;c=b^y18;b=c^y21;c=b^aC;b=c^d;c=y2&b;b=bv^y2;f=b^y9;b=f^y18;f=b^y21;b=f^aP;f=b^bg;b=f^N;f=b^c;if(!f){S3B_CAP_C4();c=bB^aC;f=a^y12;a=f^y16;f=a^y18;a=f^y19;f=a^d;a=c&(f^1);c=b^y11;b=c^y12;c=b^y16;b=c^y17;c=b^y18;b=c^y19;c=b^y22;b=c^y23;c=b^v;b=c^d;c=b^a;if(!c){S3B_CAP_C5();b=y16^y17;c=b^a;
a=e^y15;b=a^y17;a=c&(b^1);b=y17^a;if(b)m=m|1073741824u;}}}}if(aU){S3B_CAP_C2();a=y9^ae;b=M^a;a=bG^y8;c=a^y14;a=c^y18;c=a^b;a=aV^y6;d=a^b;a=c&(d^1);b=q^y14;c=b^y22;b=c^a;if(b){S3B_CAP_C3();a=Q^y11;b=d^y18;d=b^y21;b=d^y22;d=b^y24;b=(d^1)&a;d=bD^y11;e=d^y12;d=e^y18;e=d^y19;d=e^y20;e=d^C;d=e^b;e=y2&d;d=bN^y2;f=d^y18;d=f^ae;f=d^A;d=f^C;f=d^e;if(f){S3B_CAP_C4();d=c^y14;c=d^y16;d=c^C;c=a^y12;a=c^y16;c=a^y18;a=c^y19;c=a^b;a=(d^1)&(c^1);b=c^y6;c=b^y15;b=c^y16;c=b^y17;b=c^y18;c=b^y20;b=c^y23;c=b^ae;b=c^A;c=b^C;b=c^a;if(b){S3B_CAP_C5();b=y16^y17;c=b^a;a=s^y15;b=a^y17;a=c&(b^1);b=y17^a;if(b)m=m|2147483648u;}}}}return m;}
static __attribute__((noinline)) u32 s15_yb_core_7(u32 y_hi) {
u8 y1=((y_hi>>1u)&1u),y2=((y_hi>>2u)&1u),y5=((y_hi>>5u)&1u),y6=((y_hi>>6u)&1u),y7=((y_hi>>7u)&1u),y8=((y_hi>>8u)&1u);u8 y9=((y_hi>>9u)&1u),y11=((y_hi>>11u)&1u),y12=((y_hi>>12u)&1u),y14=((y_hi>>14u)&1u),y15=((y_hi>>15u)&1u),y16=((y_hi>>16u)&1u);u8 y17=((y_hi>>17u)&1u),y18=((y_hi>>18u)&1u),y19=((y_hi>>19u)&1u),y20=((y_hi>>20u)&1u),y21=((y_hi>>21u)&1u),y22=((y_hi>>22u)&1u);u8 y23=((y_hi>>23u)&1u),y24=((y_hi>>24u)&1u);
u32 m;
u8 a,b,c,d,e,f,g,h,i,j,k,l,n,o,p,q,r,s,t,u,v,w,x,z,A,B,C,D,E,F,G,H,J,K,L,M,N,P,Q,R,S,T,U,V,W,X,Y,Z,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,an,ao,ap,aq,ar,as,at,au,av,aw,ax,az,aA,aB,aC,aD,aE,aF,aG,aH,aJ,aK,aL,aM,aN,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,bz,bA,bB,bC,bD,bE,bF,bG,bH,bJ,bK,bL,bM,bN,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,ca,cb,cc,cd,ce,cf,cg,ch,ci,cj,ck,cl,cn,co,cp,cq,cr,cs,ct;
a=y19^y5;b=y22^a;c=y18^y1;d=y15^b;e=y21^y24;f=y18^y5;g=y22^f;f=y1^d;h=y7^e;i=c^d;d=c^e;j=y18^y19;k=y1^a;l=y21^g;n=y21^i;o=y23^h;p=y23^d;q=a^c;a=y21^b;c=y21^f;r=y22&y23;s=j&(g^1);t=k&(i^1);i=(y21^1)&(y22^1);u=j&(l^1);j=k&(n^1);v=(y7^1)&(o^1);w=y1&(p^1);x=(y7^1)&h;z=(y1^1)&d;A=(y19^1)&(b^1);B=q&f;f=(y19^1)&(a^1);C=q&c;D=h^r;E=d^r;F=y20^y2;G=y16^F;F=y23^G;H=c^y24;c=z^F;J=y8^y22;K=y8^y15;L=y1^B;M=y8^v;N=y8^x;P=y18^J;Q=y22^r;R=y24^n;S=t^w;T=t^c;U=y5^y19;V=H^K;W=c^L;c=v^P;X=y23^V;Y=y18^y20;Z=Y^s;Y=k^F;aa=Y^S;ab=o^Q;ac=p^Q;ad=x^P;ae=g^M;af=e^y15;e=af^y22;af=e^G;e=af^S;S=g^N;ag=H^T;ah=p^J;J=ah^U;ah=y19^y20;ai=ah^A;aj=q^w;ak=aj^F;F=ak^L;L=K^R;K=w^B;aj=K^G;G=aj^H;H=G^U;K=R^W;R=(y7^1)&(D^1);U=(y1^1)&E;al=y23&(i^1);an=(y5^1)&(c^1);c=X&(M^1);ao=Z&(aa^1);aa=(y7^1)&(ab^1);ap=y1&ac;aq=(y5^1)&(ad^1);ad=(N^1)&V;ar=Z&(T^1);as=(y5^1)&(ae^1);at=Z&e;au=(y5^1)&(S^1);S=Z&(ag^1);Z=J&(M^1);M=ai&(F^1);F=(N^1)&L;N=ai&W;W=ai&H;H=ai&K;K=h^al;h=d^al;ag=ah^s;av=ai^y19;ai=y15^y23;aw=y6^y5;ax=r^w;az=y9^ai;aA=i^al;aB=ae^v;ae=y6^A;aC=ak^t;ak=s^aw;aD=ap^ax;aE=x^az;aF=o^aA;
o=p^aA;aA=R^aB;aG=e^y18;e=aG^U;aH=e^ai;e=aH^ax;ai=y6^as;ax=v^c;aH=ax^az;ax=aH^aC;az=ax^ak;ax=aa^aB;aB=y21^y23;aH=aB^y24;aB=aH^aC;aC=aB^aD;aJ=y6^au;aK=T^y18;T=aK^ad;aK=T^ak;T=aK^aE;ak=ac^y2;ac=ak^y16;aK=ac^y20;aL=aK^U;aM=aL^B;aL=as^aw;aN=aj^y9;aj=aN^y15;aN=aj^y18;aP=aN^v;aN=aP^Z;aP=aN^ae;aN=G^y1;aQ=aN^y15;aR=aQ^y22;aQ=aR^aD;aD=au^aw;aS=Y^z;aT=aS^B;aS=aT^F;aT=aS^ae;ae=aT^aE;aE=(y7^1)&K;K=(y1^1)&(h^1);aS=(y7^1)&(aF^1);aT=y1&o;aU=(y5^1)&aA;aV=ag&e;e=(ai^1)&(az^1);ai=(y5^1)&ax;az=ag&(aC^1);ag=(aJ^1)&T;T=(av^1)&aM;aC=aL&(aP^1);aJ=(av^1)&aQ;av=aD&(ae^1);aD=ah^u;ah=y21^al;aL=y15^i;aM=P^y21;P=y21^Y;Y=aE^y8;aP=al^aT;aQ=y8^aS;aW=y18^j;aX=y22^K;aY=i^ah;aZ=K^o;ba=y2^y16;bb=y20^aZ;aZ=y24^aT;bc=w^aP;aP=C^aL;bd=P^aX;P=ba^bb;aX=aE^aM;ba=V^ah;bb=aL^aW;aL=bb^bd;bb=y1^j;be=bb^P;bb=aS^aM;aM=X^aY;bf=af^y23;af=bf^i;bf=af^aW;af=bf^aZ;aW=aB^t;aB=aW^j;aW=aB^bc;aB=l^Y;bf=l^aQ;bg=L^ah;bh=y20^f;bi=y1^aP;bj=bi^bd;bd=C^P;P=J^aY;aY=aK^r;aK=aY^aZ;aY=aK^aP;aK=aR^B;aP=aK^C;aK=aP^bc;aP=(y5^1)&aX;aR=ba&(Y^1);aX=aD&(aL^1);aL=aD&be;aZ=(y5^1)&bb;bb=(aQ^1)&aM;bc=aD&af;bi=aD&aW;
aD=(y5^1)&aB;aB=(y5^1)&bf;bf=bg&(Y^1);Y=(bh^1)&(bj^1);bg=(bh^1)&bd;bj=(aQ^1)&P;P=(bh^1)&(aY^1);aQ=(bh^1)&(aK^1);aY=aw^aD;bh=aw^aB;bk=y6^y9;bl=y21^bk;bn=aE^aD;bo=aS^aB;bp=y14^y18;bq=bl^bn;br=bl^bo;bl=y22^bk;bs=y15^bk;bk=bf^bq;bt=bj^br;bu=y11^y22;bv=y24^al;bw=y1^y19;bx=y1^u;bz=y9^y21;bA=y19^bl;bB=aE^aR;bC=aS^bb;bD=y5^y23;bE=i^f;bF=bp^bz;bz=bs^bD;bD=bE^bz;bz=bu^bv;bE=aR^bq;bq=bE^bw;bE=aY^bB;bG=bE^bF;bE=h^aR;bH=bE^bn;bn=bH^bA;bE=y6^aD;bH=aW^K;aW=bH^aT;bH=aW^bs;bs=bH^bx;bH=bs^bB;bB=bb^br;br=bB^bw;bw=aF^y7;aF=bw^y21;bw=aF^bu;aF=bh^bC;bB=aF^bF;aF=o^bb;bJ=aF^bo;aF=bJ^bA;bo=y6^aB;bJ=af^bl;af=bJ^bv;bl=af^bx;af=bl^bC;bv=q^bk;bx=bp^bk;bC=ba^y8;ba=bC^bk;bk=bd^aE;bd=bk^bf;bk=bd^bD;bd=q^bt;bJ=bp^bt;bp=aM^y8;aM=bp^bt;bp=aK^aS;bt=bp^bj;bp=bt^bD;bt=(bz^1)&bq;bq=bG&bn;bn=(bE^1)&bH;bD=(br^1)&bw;br=bB&aF;bB=(bo^1)&(af^1);af=(bz^1)&(bv^1);bv=bx&ba;bH=aY&(bk^1);bk=bd&bw;bK=bJ&aM;bL=bh&(bp^1);bM=y20^y2;bN=y6^y16;bP=y22^bM;bM=bN^bP;bN=y1^bM;bP=y6^y24;bQ=y21^y7;bR=bP^bQ;bP=y19^bM;bQ=u^j;bS=y5^bN;bT=y23^bR;bU=s^t;bV=f^C;bW=A^B;bX=y18^bP;bY=K^aP;bZ=K^aD;ca=y5^y24;cb=y23^w;
cc=y24^y19;cd=an^cb;cb=aT^aZ;ce=aT^aB;cf=z^aq;cg=y21^U;ch=y21^ap;ci=aU^cg;cg=al^i;cj=al^bR;ck=ai^ch;ch=bM^ca;bM=bN^cc;ca=bP^bQ;cc=bT^cg;cg=bV^bX;cl=y20^aL;aL=bN^bQ;cn=aL^bY;aL=y20^ao;ao=bU^cd;co=ao^ch;ao=y20^bi;bi=y5^cb;cp=bi^ca;bi=y20^ar;ar=bU^cf;cq=ar^bM;ar=y20^aV;aV=bS^bU;cr=aV^ci;cs=bQ^bS;bQ=cs^bZ;cs=y20^aX;aX=bn^cj;bn=y20^at;at=e^bT;e=y20^az;az=bP^bU;bP=az^ck;bU=ce^ca;ca=y20^bc;bc=bB^cc;bB=y20^S;S=ag^bR;ag=y20^bg;bg=y5^bY;bY=bg^cg;bg=y20^M;M=y18^bW;ct=M^cd;M=ct^bM;cd=y20^aQ;aQ=bN^bV;bN=aQ^cb;aQ=y20^N;N=bW^cf;cb=N^ch;N=y20^T;T=bW^bX;bX=T^ci;cf=bZ^cg;bZ=y20^Y;Y=bH^cj;bH=y20^W;W=aC^bT;aC=y20^aJ;aJ=bS^bW;bW=aJ^ck;ch=bS^bV;bS=ch^ce;bV=y20^P;P=bL^cc;bL=y20^H;H=av^bR;av=((cl|(cn^1)))^1;ce=(((aL^1)|(co^1)))^1;aL=((ao|(cp^1)))^1;ci=(((bi^1)|(cq^1)))^1;bi=((ar|(cr^1)))^1;ar=(((cl^1)|bQ))^1;ck=((cs|(aX^1)))^1;aX=(((bn^1)|at))^1;at=((e|(bP^1)))^1;e=(((ao^1)|bU))^1;ao=((ca|bc))^1;bc=(((bB^1)|(S^1)))^1;S=((ag|bY))^1;bn=(((bg^1)|(M^1)))^1;bg=((cd|(bN^1)))^1;bB=(((aQ^1)|cb))^1;aQ=((N|bX))^1;N=(((ag^1)|(cf^1)))^1;ag=((bZ|(Y^1)))^1;
Y=(((bH^1)|W))^1;W=((aC|(bW^1)))^1;aC=(((cd^1)|bS))^1;bH=((bV|P))^1;P=(((bL^1)|(H^1)))^1;m=0u;if(av){S3B_CAP_C2();H=aw^aP;av=cn^y8;bL=av^y9;av=bL^y18;bL=av^y21;av=bL^aP;bL=av^aR;av=H&bL;H=cj^av;if(H){S3B_CAP_C3();H=y6^aP;av=aR^H;H=bF^y8;bL=H^av;H=L^y9;bV=H^al;H=bV^av;av=bL&H;bV=bL^y15;bL=bV^y22;bV=bL^y24;bL=bV^al;bV=bL^av;if(bV){S3B_CAP_C4();av=H^y18;H=av^y22;av=H^y24;H=av^al;av=(bz^1)&H;H=h^y2;bL=H^K;H=bM^y6;bV=H^y11;H=bV^y12;bV=H^y20;H=bV^al;bV=H^av;H=bV^j;bZ=(bL^1)&(H^1);H=cn^y2;bL=H^bZ;if(bL){S3B_CAP_C5();H=bV^y1;bL=H^y2;H=n^y15;bV=H^y16;bZ=bV^j;bV=(bL^1)&(bZ^1);bL=be^y2;bZ=bL^y6;bL=bZ^y11;bZ=bL^y12;bL=bZ^y16;bZ=bL^y17;bL=bZ^y19;bZ=bL^u;bL=bZ^K;bZ=bL^aP;bL=bZ^av;av=bL^bV;if(!av){S3B_CAP_C6();av=H^y17;H=y16^y17;bL=H^bV;H=av&bL;av=y17^H;if(!av)m=m|4u;}}}}}if(ce){S3B_CAP_C2();H=aw^an;av=co^y8;bL=av^y9;av=bL^y18;bL=av^y21;av=bL^an;bL=av^c;av=H&(bL^1);H=bT^av;if(!H){S3B_CAP_C3();H=y6^an;av=c^H;H=bF^y8;bL=H^av;H=J^y9;bV=H^y21;H=bV^av;av=bL&(H^1);bL=k^y14;bV=bL^y15;bL=bV^av;if(bL){S3B_CAP_C4();av=bu^aH;bL=H^y18;H=bL^y21;bL=H^y22;H=bL^y23;
bL=H^y24;bV=(av^1)&(bL^1);bL=y1^y2;bZ=bL^w;bL=av^y2;ca=bL^y5;bL=ca^y12;ca=bL^y16;bL=ca^t;ca=bL^bV;bL=bZ&(ca^1);bZ=co^y2;ca=bZ^bL;if(ca){S3B_CAP_C5();bL=y16^y18;bZ=bL^y22;bL=bZ^t;bZ=av^y12;av=bZ^y16;bZ=av^y19;av=bZ^bV;bZ=bL&(av^1);av=H^y8;H=av^y9;av=H^y11;H=av^y12;av=H^y17;H=av^y20;av=H^s;H=av^t;av=H^c;H=av^bV;av=H^bZ;if(av){S3B_CAP_C6();H=y16^y17;av=H^bZ;H=q^y17;bL=H^y22;H=av&(bL^1);av=y17^H;if(!av)m=m|8u;}}}}}if(aL){S3B_CAP_C2();H=aw^aZ;av=cp^y8;aL=av^y9;av=aL^y18;aL=av^y21;av=aL^aZ;aL=av^bb;av=H&aL;H=cc^av;if(!H){S3B_CAP_C3();H=y8^aZ;av=bF^y6;aL=av^bb;av=aL^H;aL=aF^y5;bL=aL^aS;aL=bL^aB;bL=aL^H;H=av&bL;aL=bL^y1;bL=aL^y5;aL=bL^y14;bL=aL^y15;aL=bL^y19;bL=aL^H;if(bL){S3B_CAP_C4();H=av^y1;av=H^y5;H=av^y14;av=H^y18;H=av^y19;av=(H^1)&bw;H=o^y2;aL=H^aT;H=bw^y2;bL=H^y5;H=bL^y12;bL=H^y16;H=bL^j;bL=H^av;H=(aL^1)&bL;aL=cp^y2;bV=aL^H;if(bV){S3B_CAP_C5();H=y5^j;aL=bL^y2;bL=aL^y19;aL=bL^H;bL=l^y16;bV=bL^H;H=aL&bV;aL=h^y5;bL=aL^y6;aL=bL^y11;bL=aL^y12;aL=bL^y17;bL=aL^y20;aL=bL^u;bL=aL^j;aL=bL^aZ;bL=aL^av;av=bL^H;if(!av){S3B_CAP_C6();av=y16^y17;aL=av^H;H=n^y15;
av=H^y17;H=aL&(av^1);av=y17^H;if(!av)m=m|64u;}}}}}if(ci){S3B_CAP_C2();H=aw^aq;av=cq^y8;aL=av^y9;av=aL^y18;aL=av^y21;av=aL^aq;aL=av^ad;av=H&(aL^1);H=bR^av;if(H){S3B_CAP_C3();H=y6^aq;av=ad^H;H=bF^y8;aL=H^av;H=L^y9;bL=H^y21;H=bL^av;av=aL&(H^1);aL=k^y14;bL=aL^y15;aL=bL^av;if(aL){S3B_CAP_C4();av=ah^bz;aL=H^y18;H=aL^y21;aL=H^y22;H=aL^y24;aL=H&av;H=y1^y2;bL=z^H;bV=av^y12;av=bV^y16;bV=av^y19;av=bV^t;bZ=av^aL;av=bZ^H;H=bL&av;av=cq^y2;bL=av^H;if(bL){S3B_CAP_C5();H=bV^aL;av=q^y16;aL=av^y22;av=aL^t;bL=H&(av^1);H=bZ^y6;av=H^y16;H=av^y17;av=H^y19;H=av^y20;av=H^y22;H=av^y23;av=H^s;H=av^aq;av=H^bL;if(av){S3B_CAP_C6();H=y16^y17;av=bL^H;bL=aL^H;H=av&bL;av=y17^H;if(!av)m=m|128u;}}}}}if(bi){S3B_CAP_C2();H=V^r;V=aA^g;av=(H^1)&(V^1);H=y6^aU;V=aV^y5;aL=V^y9;V=aL^y18;aL=V^R;V=aL^U;aL=V^av;V=(H^1)&aL;H=bR^r;aL=H^V;if(!aL){S3B_CAP_C3();H=R^av;V=aU^H;H=bF^y5;av=H^y6;H=av^V;av=bA^y1;aL=av^y18;av=aL^y24;aL=av^r;av=aL^V;V=(H^1)&av;H=k^y14;aL=H^y15;H=aL^V;if(H){S3B_CAP_C4();H=D^y7;V=H^y11;H=V^y22;V=av^y18;av=V^y21;V=av^y22;av=V^y24;V=av^r;av=H&(V^1);V=E^y2;aL=V^U;V=H^y1;
H=V^y2;V=H^y12;H=V^y16;V=H^y19;H=V^t;V=H^av;H=aL&(V^1);av=cr^y2;aL=av^H;if(!aL){S3B_CAP_C5();H=V^y1;V=H^y2;H=V^t;av=q^y16;aL=av^y22;av=aL^t;bi=(H^1)&(av^1);H=V^y5;V=H^y6;H=V^y16;V=H^y17;H=V^y18;V=H^y20;H=V^y23;V=H^s;H=V^aU;V=H^bi;if(!V){S3B_CAP_C6();H=y16^y17;V=bi^H;av=aL^H;H=V&av;V=y17^H;if(!V)m=m|256u;}}}}}if(ar){S3B_CAP_C2();H=cn^y9;V=H^y18;H=V^y21;V=H^aE;H=V^aP;V=H^aR;H=(bE^1)&V;V=cj^H;if(V){S3B_CAP_C3();H=k^y14;V=H^y15;H=V^bq;if(H){S3B_CAP_C4();H=h^y2;V=H^K;H=bM^y6;ar=H^y11;H=ar^y12;ar=H^y20;H=ar^al;ar=H^j;av=ar^bt;ar=(V^1)&av;V=bQ^y2;av=V^ar;if(av){S3B_CAP_C5();V=H^y1;H=V^y2;V=H^bt;H=n^y15;ar=H^y16;av=ar^j;ar=V&(av^1);V=be^y2;av=V^y5;V=av^y6;av=V^y11;V=av^y12;av=V^y16;V=av^y17;av=V^y19;V=av^u;av=V^K;V=av^aD;av=V^bt;V=av^ar;if(!V){S3B_CAP_C6();V=H^y17;H=y16^y17;av=H^ar;H=av&V;V=y17^H;if(!V)m=m|512u;}}}}}if(ck){S3B_CAP_C2();H=bG^y15;V=H^y22;H=V^y24;V=H^al;H=V^bq;if(!H){S3B_CAP_C3();H=y1^K;V=y2^H;ar=aW^y11;av=ar^y12;ar=av^y15;av=ar^y19;ar=av^y20;av=ar^bt;ar=av^H;H=V&ar;V=bs^y2;ar=V^y5;V=ar^y9;ar=V^y18;V=ar^y21;ar=V^aD;V=ar^H;if(V){
S3B_CAP_C4();H=bz^y12;V=H^y16;H=V^y19;V=H^bt;H=y15^y16;ar=H^j;H=(V^1)&ar;V=bw^y1;ar=V^y6;V=ar^y12;ar=V^y15;V=ar^y17;ar=V^y20;V=ar^u;ar=V^j;V=ar^aD;ar=V^bt;V=ar^H;if(!V){S3B_CAP_C5();V=y16^y17;ar=V^H;H=n^y15;V=H^y17;H=ar&(V^1);V=y17^H;if(!V)m=m|1024u;}}}}if(aX){S3B_CAP_C2();H=v^c;c=as^H;H=bF^y5;V=H^y6;H=V^c;V=bA^y1;ar=V^y18;V=ar^y23;ar=V^y24;V=ar^c;c=H&(V^1);V=k^y14;ar=V^y15;V=ar^c;if(!V){S3B_CAP_C3();c=bu^aH;V=H^y1;H=V^y5;V=H^y14;H=V^y18;V=H^y19;H=(c^1)&(V^1);V=ac^y11;av=V^y12;V=av^y15;av=V^y19;V=av^y22;av=V^r;V=av^t;av=V^H;V=p^y2;aL=V^w;V=(av^1)&aL;av=aV^y2;aL=av^y15;av=aL^y19;aR=av^y21;av=aR^y22;aR=av^w;av=aR^as;aR=av^V;if(aR){S3B_CAP_C4();V=c^y12;c=V^y16;V=c^y19;c=V^H;V=ar^y14;ar=V^y16;V=ar^t;ar=(c^1)&V;c=aL^y1;V=c^y11;c=V^y12;V=c^y16;c=V^y17;V=c^y18;c=V^y21;V=c^y24;c=V^as;V=c^H;c=V^ar;if(!c){S3B_CAP_C5();c=y16^y17;H=c^ar;c=q^y17;V=c^y22;c=H&V;H=y17^c;if(!H)m=m|2048u;}}}}if(at){S3B_CAP_C2();c=ax^g;H=X^Q;V=(c^1)&H;c=y6^aa;H=V^ai;ar=c^H;c=bF^y5;H=c^ar;c=p^y9;at=c^y19;c=at^y21;at=c^r;c=at^ar;at=(H^1)&(c^1);c=k^y14;H=c^y15;c=H^at;
if(c){S3B_CAP_C3();c=y6^ai;H=az^y5;at=H^y9;H=at^y18;at=H^aa;H=at^ap;at=H^V;H=(c^1)&at;c=ab^y6;V=c^H;if(!V){S3B_CAP_C4();c=ar^y1;H=c^y9;c=H^y19;H=c^y21;c=aH^y11;V=c^r;c=H&V;H=ak^ap;ar=V^y2;V=ar^y5;ar=V^y12;V=ar^y16;ar=V^t;at=ar^c;ar=(H^1)&(at^1);H=bP^y2;at=H^ar;if(!at){S3B_CAP_C5();H=V^y2;V=H^y5;H=V^y19;V=H^c;H=y16^y18;ar=H^y22;H=ar^t;ar=(V^1)&H;H=E^y6;E=H^y11;H=E^y12;E=H^y17;H=E^y20;E=H^s;H=E^t;E=H^ai;H=E^c;c=H^ar;if(c){S3B_CAP_C6();c=y16^y17;E=c^ar;c=q^y17;H=c^y22;c=E&(H^1);E=y17^c;if(!E)m=m|4096u;}}}}}if(e){S3B_CAP_C2();c=k^y14;e=c^y15;c=e^br;if(c){S3B_CAP_C3();c=cp^y9;e=c^y18;c=e^y21;e=c^aS;c=e^aZ;e=c^bb;c=(bo^1)&e;e=cc^c;if(!e){S3B_CAP_C4();c=o^y2;e=c^aT;c=bw^y2;E=c^y5;c=E^y12;E=c^y16;c=E^j;E=c^bD;c=(e^1)&(E^1);e=bU^y2;H=e^c;if(H){S3B_CAP_C5();c=y5^j;e=E^y2;E=e^y19;e=E^c;E=l^y16;H=E^c;c=(e^1)&H;e=h^y6;E=e^y11;e=E^y12;E=e^y17;e=E^y20;E=e^u;e=E^j;u=e^aB;e=u^bD;u=e^c;if(!u){S3B_CAP_C6();e=y16^y17;u=e^c;c=n^y15;e=c^y17;c=u&(e^1);e=y17^c;if(!e)m=m|8192u;}}}}}if(ao){S3B_CAP_C2();c=aF^y1;e=c^y5;c=e^y14;e=c^y15;c=e^y19;e=c^br;if(!e){S3B_CAP_C3();
c=y1^y2;e=c^aT;c=be^y1;u=c^y11;c=u^y12;u=c^y15;c=u^y19;u=c^y20;c=u^K;u=c^bD;c=e&u;e=bl^y2;u=e^y5;e=u^y9;u=e^y18;e=u^y21;u=e^aB;e=u^c;if(!e){S3B_CAP_C4();c=bw^y12;e=c^y16;c=e^y19;e=c^bD;c=k^y15;E=c^y16;c=E^j;j=e&c;c=u^y1;e=c^y11;c=e^y12;e=c^y16;c=e^y17;e=c^y19;c=e^y22;e=c^y23;c=e^i;e=c^aT;c=e^bD;e=c^j;if(e){S3B_CAP_C5();c=y16^y17;e=c^j;c=n^y15;j=c^y17;c=e&j;e=y17^c;if(!e)m=m|16384u;}}}}if(bc){S3B_CAP_C2();c=x^ad;e=au^c;c=bF^y5;j=c^y6;c=j^e;j=bA^y1;n=j^y18;j=n^y24;n=j^e;e=c&(n^1);c=k^y14;j=c^y15;c=j^e;if(!c){S3B_CAP_C3();c=ah^bz;e=n^y18;j=e^y21;e=j^y22;j=e^y24;e=j&c;j=d^y2;k=j^z;j=aG^y5;n=j^y11;j=n^y12;n=j^y20;j=n^y22;n=j^w;j=n^e;n=k&(j^1);j=az^y2;k=j^y15;j=k^y19;k=j^y21;j=k^y22;k=j^z;j=k^au;k=j^n;if(!k){S3B_CAP_C4();j=c^y12;c=j^y16;j=c^y19;c=j^e;e=y15^y16;j=e^t;e=c&j;j=c^y1;c=j^y6;j=c^y15;c=j^y16;j=c^y17;c=j^y18;j=c^y20;c=j^y23;j=c^s;c=j^t;j=c^au;c=j^e;if(c){S3B_CAP_C5();c=y16^y17;j=c^e;c=q^y17;e=c^y22;c=j&(e^1);e=y17^c;if(!e)m=m|32768u;}}}}if(S){S3B_CAP_C2();c=cg^y8;e=c^y9;c=e^y18;e=c^y21;c=e^K;e=c^bf;c=y6^aP;j=(e^1)&(c^1);c=cj^j;if(c){
S3B_CAP_C3();c=y5^y8;e=aP^c;c=bF^y6;j=c^bf;c=j^e;j=ba^aE;k=j^aD;j=k^e;e=c&j;k=c^y15;c=k^y22;k=c^y24;c=k^al;k=c^e;if(k){S3B_CAP_C4();c=j^y18;e=c^y22;c=e^y24;e=c^al;c=(bz^1)&(e^1);e=bM^y6;j=e^y11;e=j^y12;j=e^y18;e=j^y20;j=e^al;e=j^c;j=e^C;k=h^y1;n=k^y2;k=n^K;n=(j^1)&(k^1);j=bY^y2;k=j^n;if(!k){S3B_CAP_C5();j=a^y1;k=j^y16;n=k^C;k=e^y1;e=k^y2;k=n&(e^1);e=cc^y5;n=e^y7;e=n^y11;n=e^y12;e=n^y17;n=e^y18;e=n^y20;n=e^aP;e=n^f;n=e^c;c=n^C;e=c^k;if(e){S3B_CAP_C6();c=j^y17;e=y16^y17;j=e^k;e=j&(c^1);c=y17^e;if(c)m=m|262144u;}}}}}if(bn){S3B_CAP_C2();c=G^y6;e=c^y8;c=e^y9;e=c^y15;c=e^y23;e=c^A;c=e^Z;e=y6^an;j=(c^1)&(e^1);c=bT^j;if(!c){S3B_CAP_C3();c=y5^y6;e=an^Z;j=c^e;c=bF^y8;e=c^j;c=X^y9;k=c^y21;c=k^j;j=e&(c^1);c=q^y14;k=c^y15;c=k^j;if(c){S3B_CAP_C4();c=bu^aH;j=e^y1;e=j^y5;j=e^y14;e=j^y19;j=(c^1)&e;e=y16^y18;k=y22^B;n=k^e;k=c^y12;c=k^y19;k=c^j;c=k^e;e=(n^1)&(c^1);j=k^y1;k=j^y6;j=k^y17;k=j^y19;j=k^y20;k=j^y22;j=k^y23;k=j^an;j=k^A;k=j^B;j=k^e;if(j){S3B_CAP_C5();j=c^y2;c=j^y5;j=c^y18;c=j^y19;j=c^B;c=y2^w;k=(j^1)&c;c=M^y2;j=c^k;if(j){S3B_CAP_C6();c=y16^y17;j=c^e;
c=b^y1;e=c^y17;c=j&e;e=y17^c;if(e)m=m|524288u;}}}}}if(bg){S3B_CAP_C2();c=y6^aZ;e=bS^y8;j=e^y9;e=j^y18;j=e^y21;e=j^aB;j=e^bj;e=(c^1)&j;c=cc^e;if(!c){S3B_CAP_C3();c=y5^y8;e=aS^aZ;j=aB^c;c=e^j;e=bJ^c;j=aM^c;k=e&j;e=j^y1;j=e^y5;e=j^y14;j=e^y15;e=j^y18;j=e^y19;e=j^k;if(e){S3B_CAP_C4();e=c^bd;c=e&bw;e=o^y1;j=e^y2;e=j^aT;j=bw^y2;k=j^y5;j=k^y12;k=j^y16;j=k^C;k=j^c;j=e&k;e=bN^y2;n=e^j;if(n){S3B_CAP_C5();j=y5^C;n=l^y16;s=n^j;n=k^y2;k=n^y18;n=k^y19;k=n^j;j=(s^1)&k;k=e^y11;e=k^y12;k=e^y16;e=k^y17;k=e^y19;e=k^y21;k=e^y22;e=k^y24;k=e^al;e=k^aT;k=e^c;c=k^j;if(c){S3B_CAP_C6();c=y16^y17;e=c^j;c=a^y1;j=c^y17;c=e&j;e=y17^c;if(e)m=m|4194304u;}}}}}if(bB){S3B_CAP_C2();c=y6^aq;e=T^y8;j=e^y9;e=j^y19;j=e^y21;e=j^y24;j=e^z;e=j^F;j=(c^1)&e;c=bR^j;if(c){S3B_CAP_C3();c=y8^aq;e=F^c;c=bF^y5;j=c^y6;c=j^e;j=bA^y1;k=j^y24;j=k^e;e=c&(j^1);c=q^y14;k=c^y15;c=k^e;if(c){S3B_CAP_C4();c=ah^bz;e=j^y18;j=e^y21;e=j^y22;j=e^y24;e=(j^1)&c;c=y2^z;j=ac^y11;k=j^y12;j=k^y19;k=j^y23;j=k^r;k=j^B;j=k^e;e=(c^1)&j;c=cb^y2;k=c^e;if(!k){S3B_CAP_C5();c=y1^B;e=b^y16;k=e^c;e=j^y2;j=e^c;c=k&j;j=e^y1;
e=j^y5;j=e^y6;e=j^y16;j=e^y17;e=j^y20;j=e^y22;e=j^y23;j=e^aq;e=j^A;j=e^c;if(j){S3B_CAP_C6();e=y16^y17;j=e^c;c=b^y1;e=c^y17;c=j&(e^1);e=y17^c;if(e)m=m|8388608u;}}}}}if(aQ){S3B_CAP_C2();c=L^r;e=aA^g;j=(c^1)&(e^1);c=aw^aU;e=T^y9;k=e^y18;e=k^R;k=e^U;e=k^j;k=c&(e^1);c=bR^r;e=c^k;if(!e){S3B_CAP_C3();c=y6^R;e=aU^j;j=c^e;c=bF^j;e=bC^y9;k=e^r;e=k^al;k=e^j;e=(c^1)&k;j=q^y14;k=j^y15;j=k^e;if(j){S3B_CAP_C4();e=D^y7;j=e^y11;k=j^y22;j=c^y1;c=j^y5;j=c^y14;c=j^y19;j=k&c;c=ac^y11;k=c^y12;c=k^y19;k=c^y23;c=k^B;k=c^j;c=e^y2;e=c^y18;c=e^U;e=(k^1)&c;c=bX^y2;j=c^e;if(j){S3B_CAP_C5();c=y1^B;e=b^y16;j=e^c;e=k^y2;k=e^c;c=j&(k^1);e=k^y6;j=e^y16;e=j^y17;j=e^y19;e=j^y20;j=e^y23;e=j^aU;j=e^A;e=j^B;j=e^c;if(j){S3B_CAP_C6();e=y16^y17;j=e^c;c=b^y1;e=c^y17;c=j&(e^1);e=y17^c;if(e)m=m|16777216u;}}}}}if(N){S3B_CAP_C2();c=cg^y9;e=c^y18;c=e^y21;e=c^aE;c=e^K;e=c^bf;c=aY&(e^1);e=cj^c;if(e){S3B_CAP_C3();c=q^y14;e=c^y15;c=e^bv;if(c){S3B_CAP_C4();c=bM^y6;e=c^y11;c=e^y12;e=c^y18;c=e^y20;e=c^al;c=e^C;j=c^af;c=h^y1;h=c^y2;c=h^K;h=j&(c^1);c=cf^y2;j=c^h;if(!j){S3B_CAP_C5();c=a^y1;
h=c^y16;j=h^C;h=e^y1;e=h^y2;h=e^af;e=j&h;h=cc^y7;j=h^y11;h=j^y12;j=h^y17;h=j^y18;j=h^y20;h=j^aD;j=h^f;h=j^C;j=h^af;h=j^e;if(h){S3B_CAP_C6();h=c^y17;c=y16^y17;j=c^e;c=j&(h^1);e=y17^c;if(e)m=m|33554432u;}}}}}if(ag){S3B_CAP_C2();c=bx^y15;e=c^y22;c=e^y24;e=c^al;c=e^bv;if(!c){S3B_CAP_C3();c=aK^y11;e=c^y12;c=e^y15;e=c^y18;c=e^y19;e=c^y20;c=e^aT;e=c^af;c=y2^K;h=(e^1)&(c^1);c=ch^y2;e=c^y15;c=e^y22;e=c^y24;c=e^al;e=c^K;j=e^aD;e=j^h;if(!e){S3B_CAP_C4();e=y15^y16;h=e^C;e=bz^y12;j=e^y16;e=j^y18;j=e^y19;e=j^af;j=h&(e^1);e=c^y11;c=e^y12;e=c^y16;c=e^y17;e=c^y18;c=e^y19;e=c^y22;c=e^y23;e=c^i;c=e^aD;e=c^af;c=e^j;if(!c){S3B_CAP_C5();c=y16^y17;e=c^j;c=a^y1;h=c^y17;c=e&h;e=y17^c;if(e)m=m|67108864u;}}}}if(Y){S3B_CAP_C2();c=y6^v;e=as^Z;h=c^e;c=bF^h;e=X^y8;i=e^y9;e=i^y21;i=e^h;e=c&(i^1);h=q^y14;i=h^y15;h=i^e;if(!h){S3B_CAP_C3();e=bu^aH;h=c^y1;c=h^y5;h=c^y14;c=h^y19;h=(e^1)&c;c=G^y5;j=c^y11;c=j^y12;j=c^y20;c=j^y22;j=c^y23;c=j^w;j=c^h;c=p^y1;k=c^y2;c=k^w;k=j&(c^1);c=aj^y2;j=c^y6;c=j^y9;j=c^y21;c=j^as;j=c^A;c=j^k;if(c){S3B_CAP_C4();c=i^y14;i=c^y16;c=i^B;i=e^y12;
e=i^y16;i=e^y18;e=i^y19;i=e^h;e=c&(i^1);c=j^y11;i=c^y12;c=i^y16;i=c^y17;c=i^y19;i=c^y22;c=i^y24;i=c^w;c=i^h;h=c^e;if(h){S3B_CAP_C5();c=y16^y17;h=c^e;c=b^y1;e=c^y17;c=h&(e^1);e=y17^c;if(e)m=m|134217728u;}}}}if(W){S3B_CAP_C2();c=ax^g;e=J^Q;g=(c^1)&e;c=y6^aa;h=ai^g;i=c^h;c=bF^i;h=e^y8;e=h^y9;h=e^y18;e=h^y21;h=e^i;e=(c^1)&(h^1);h=q^y14;i=h^y15;h=i^e;if(h){S3B_CAP_C3();e=aw^ai;h=aJ^y9;i=h^y18;h=i^aa;i=h^ap;h=i^g;g=e&h;e=ab^y6;h=e^g;if(!h){S3B_CAP_C4();e=c^y1;c=e^y5;e=c^y14;c=e^y19;e=aH^y11;g=e^r;e=(c^1)&g;c=g^y2;g=c^y5;c=g^y12;g=c^y16;c=g^B;g=c^e;c=ak^y1;e=c^ap;c=(g^1)&e;e=bW^y2;h=e^c;if(!h){S3B_CAP_C5();c=y18^B;e=y16^y22;h=e^c;e=g^y2;g=e^y5;e=g^y19;g=e^c;c=(h^1)&(g^1);g=e^y1;e=g^y5;g=e^y6;e=g^y16;g=e^y17;e=g^y20;g=e^y23;e=g^ai;g=e^A;e=g^c;if(!e){S3B_CAP_C6();e=y16^y17;g=e^c;c=b^y1;e=c^y17;c=g&e;e=y17^c;if(e)m=m|268435456u;}}}}}if(aC){S3B_CAP_C2();c=q^y14;e=c^y15;c=e^bK;if(c){S3B_CAP_C3();c=bS^y9;e=c^y18;c=e^y21;e=c^aS;c=e^aB;e=c^bj;c=bh&e;e=cc^c;if(!e){S3B_CAP_C4();c=o^y1;e=c^y2;c=e^aT;e=bw^y2;g=e^y5;e=g^y12;g=e^y16;e=g^C;g=e^bk;e=c&(g^1);
c=bS^y2;h=c^e;if(h){S3B_CAP_C5();e=y5^C;h=l^y16;i=h^e;h=g^y2;g=h^y18;h=g^y19;g=h^e;e=(i^1)&(g^1);g=c^y11;c=g^y12;g=c^y16;c=g^y17;g=c^y19;c=g^y21;g=c^y22;c=g^y24;g=c^al;c=g^aT;g=c^bk;c=g^e;if(c){S3B_CAP_C6();c=y16^y17;g=c^e;c=a^y1;e=c^y17;c=g&e;e=y17^c;if(e)m=m|536870912u;}}}}}if(bH){S3B_CAP_C2();c=aM^y1;e=c^y5;c=e^y14;e=c^y15;c=e^y18;e=c^y19;c=e^bK;if(!c){S3B_CAP_C3();c=q^y15;e=c^y16;c=e^C;e=bw^y12;g=e^y16;e=g^y18;g=e^y19;e=g^bk;g=c&e;c=bz^y6;h=c^y12;c=h^y15;h=c^y17;c=h^y20;h=c^aB;c=h^f;f=c^C;c=f^bk;f=c^g;if(f){S3B_CAP_C4();c=y2^aT;f=e^y1;e=f^y2;f=e^y15;e=f^y18;f=e^y21;e=f^y22;f=e^C;e=c&(f^1);c=bp^y2;f=c^y9;c=f^y18;f=c^y21;c=f^aS;f=c^aB;c=f^bj;f=c^e;if(!f){S3B_CAP_C5();c=y16^y17;e=c^g;c=a^y1;a=c^y17;c=e&(a^1);a=y17^c;if(a)m=m|1073741824u;}}}}if(P){S3B_CAP_C2();a=y6^x;c=au^F;e=a^c;a=bF^e;c=bC^y9;f=c^al;c=f^e;e=a&(c^1);a=q^y14;f=a^y15;a=f^e;if(!a){S3B_CAP_C3();a=ah^bz;e=c^y18;c=e^y21;e=c^y22;c=e^y24;e=(c^1)&a;c=d^y1;d=c^y2;c=d^z;d=aN^y11;f=d^y12;d=f^y18;f=d^y19;d=f^y20;f=d^y22;d=f^w;f=d^e;d=c&f;c=ae^y2;f=c^y9;c=f^y18;f=c^y21;c=f^x;f=c^au;c=f^F;f=c^d;
if(f){S3B_CAP_C4();d=y15^y16;f=d^B;d=a^y12;a=d^y16;d=a^y18;a=d^y19;d=a^e;a=f&d;d=c^y11;c=d^y12;d=c^y16;c=d^y17;d=c^y19;c=d^y22;d=c^y23;c=d^y24;d=c^z;c=d^e;d=c^a;if(!d){S3B_CAP_C5();c=y16^y17;d=c^a;a=b^y1;b=a^y17;a=d&b;b=y17^a;if(b)m=m|2147483648u;}}}}return m;}
#define G24S_(YH,SH,LM,K,TM) (((YH) & (LM)) | (((((YH) >> (SH)) - (K)) & (TM)) << (SH)))
#define G24A_(YH,SH,LM,K,TM) (((YH) & (LM)) | (((((YH) >> (SH)) + (K)) & (TM)) << (SH)))
static u32 YB_ST,YB_YH,YB_B,YB_M,YB_ST_HIT,YB_YHIT;static u8 YB_H1_INC;
#define YB_HF_(FN,S,NXT) case S##u: m = FN(yh); S15_YB_COUNT(); cur_yh = yh; yh = (NXT); if (m != 0u || S15_YB_FORCE_EMIT) { YB_ST = (S+1u); YB_YH = yh; YB_ST_HIT = S##u; YB_YHIT = cur_yh; YB_M = m; return; } __attribute__((fallthrough));
#define YB_HFL_(FN) case 23u: m = FN(yh); S15_YB_COUNT(); cur_yh = yh; yh = (yh - 2u) & YHI_MASK; YB_B = (yh & 1u) | ((yh >> 2u) & 6u); if (m != 0u || S15_YB_FORCE_EMIT) { YB_ST = 24u; YB_YH = yh; YB_ST_HIT = 23u; YB_YHIT = cur_yh; YB_M = m; return; } break;
#define YB_HR_(FN,S,NXT) case S##u: m = FN(yh); S15_YB_COUNT(); cur_yh = yh; yh = (NXT); if (m != 0u || S15_YB_FORCE_EMIT) { YB_ST = (S+25u); YB_YH = yh; YB_ST_HIT = (S+24u); YB_YHIT = cur_yh; YB_M = m; return; } __attribute__((fallthrough));
#define YB_HRL_(FN) case 23u: m = FN(yh); S15_YB_COUNT(); cur_yh = yh; if (m != 0u || S15_YB_FORCE_EMIT) { YB_ST = 48u; YB_YH = yh; YB_ST_HIT = 47u; YB_YHIT = cur_yh; YB_M = m; return; } break;
#define YB_FWD_SW(FN) switch (st) { \
YB_HF_(FN,0,G24S_(yh,22u,0x3fffffu,7u,7u)) YB_HF_(FN,1,G24S_(yh,17u,0x1ffffu,1u,0xffu)) \
YB_HF_(FN,2,G24S_(yh,22u,0x3fffffu,1u,7u)) YB_HF_(FN,3,G24S_(yh,11u,0x7ffu,1u,0x3fffu)) \
YB_HF_(FN,4,G24S_(yh,22u,0x3fffffu,7u,7u)) YB_HF_(FN,5,G24S_(yh,17u,0x1ffffu,0xffu,0xffu)) \
YB_HF_(FN,6,G24S_(yh,22u,0x3fffffu,1u,7u)) YB_HF_(FN,7,G24S_(yh,6u,0x3fu,1u,0x7ffffu)) \
YB_HF_(FN,8,G24S_(yh,22u,0x3fffffu,7u,7u)) YB_HF_(FN,9,G24S_(yh,17u,0x1ffffu,1u,0xffu)) \
YB_HF_(FN,10,G24S_(yh,22u,0x3fffffu,1u,7u)) YB_HF_(FN,11,G24S_(yh,11u,0x7ffu,0x3fffu,0x3fffu)) \
YB_HF_(FN,12,G24S_(yh,22u,0x3fffffu,7u,7u)) YB_HF_(FN,13,G24S_(yh,17u,0x1ffffu,0xffu,0xffu)) \
YB_HF_(FN,14,G24S_(yh,22u,0x3fffffu,1u,7u)) YB_HF_(FN,15,G24S_(yh,6u,0x3fu,1u,0x7ffffu)) \
YB_HF_(FN,16,G24S_(yh,22u,0x3fffffu,7u,7u)) YB_HF_(FN,17,G24S_(yh,17u,0x1ffffu,1u,0xffu)) \
YB_HF_(FN,18,G24S_(yh,22u,0x3fffffu,1u,7u)) YB_HF_(FN,19,G24S_(yh,11u,0x7ffu,1u,0x3fffu)) \
YB_HF_(FN,20,G24S_(yh,22u,0x3fffffu,7u,7u)) YB_HF_(FN,21,G24S_(yh,17u,0x1ffffu,0xffu,0xffu)) \
YB_HF_(FN,22,G24S_(yh,22u,0x3fffffu,1u,7u)) YB_HFL_(FN) } YB_ST = 24u;YB_YH = yh;YB_M = 0u;
#define YB_REV_SW(FN) switch (st) { \
YB_HR_(FN,0,G24A_(yh,22u,0x3fffffu,1u,7u)) YB_HR_(FN,1,G24A_(yh,17u,0x1ffffu,0xffu,0xffu)) \
YB_HR_(FN,2,G24A_(yh,22u,0x3fffffu,7u,7u)) YB_HR_(FN,3,G24A_(yh,11u,0x7ffu,1u,0x3fffu)) \
YB_HR_(FN,4,G24A_(yh,22u,0x3fffffu,1u,7u)) YB_HR_(FN,5,G24A_(yh,17u,0x1ffffu,1u,0xffu)) \
YB_HR_(FN,6,G24A_(yh,22u,0x3fffffu,7u,7u)) YB_HR_(FN,7,G24A_(yh,6u,0x3fu,1u,0x7ffffu)) \
YB_HR_(FN,8,G24A_(yh,22u,0x3fffffu,1u,7u)) YB_HR_(FN,9,G24A_(yh,17u,0x1ffffu,0xffu,0xffu)) \
YB_HR_(FN,10,G24A_(yh,22u,0x3fffffu,7u,7u)) YB_HR_(FN,11,G24A_(yh,11u,0x7ffu,0x3fffu,0x3fffu)) \
YB_HR_(FN,12,G24A_(yh,22u,0x3fffffu,1u,7u)) YB_HR_(FN,13,G24A_(yh,17u,0x1ffffu,1u,0xffu)) \
YB_HR_(FN,14,G24A_(yh,22u,0x3fffffu,7u,7u)) YB_HR_(FN,15,G24A_(yh,6u,0x3fu,1u,0x7ffffu)) \
YB_HR_(FN,16,G24A_(yh,22u,0x3fffffu,1u,7u)) YB_HR_(FN,17,G24A_(yh,17u,0x1ffffu,0xffu,0xffu)) \
YB_HR_(FN,18,G24A_(yh,22u,0x3fffffu,7u,7u)) YB_HR_(FN,19,G24A_(yh,11u,0x7ffu,1u,0x3fffu)) \
YB_HR_(FN,20,G24A_(yh,22u,0x3fffffu,1u,7u)) YB_HR_(FN,21,G24A_(yh,17u,0x1ffffu,1u,0xffu)) \
YB_HR_(FN,22,G24A_(yh,22u,0x3fffffu,7u,7u)) YB_HRL_(FN) } YB_ST = 48u;YB_M = 0u;
#define YB_DISP8(M) if((b&4u)==0u){if((b&2u)==0u){if((b&1u)==0u){M(s15_yb_core_0)}else{M(s15_yb_core_1)}}else{if((b&1u)==0u){M(s15_yb_core_2)}else{M(s15_yb_core_3)}}}else{if((b&2u)==0u){if((b&1u)==0u){M(s15_yb_core_4)}else{M(s15_yb_core_5)}}else{if((b&1u)==0u){M(s15_yb_core_6)}else{M(s15_yb_core_7)}}}
#define YB_HINC_(k) if(CAP_INC_(W_S3B_H##k,&CNT_S3B_H##k))S3B_OV=1u;
static void s15_yb_dispatch_step(void) {u32 yh = YB_YH,st = YB_ST,b = YB_B,m,cur_yh;if (st < 24u) {YB_DISP8(YB_FWD_SW)if (YB_ST != 24u) return;st = 0u;yh = YB_YH;b = YB_B;} else {st = st - 24u;}if (st == 0u && !YB_H1_INC) {YB_H1_INC = 1u;if((b&4u)==0u){if((b&2u)==0u){if((b&1u)==0u){YB_HINC_(0)}else{YB_HINC_(1)}}else{if((b&1u)==0u){YB_HINC_(2)}else{YB_HINC_(3)}}}else{if((b&2u)==0u){if((b&1u)==0u){YB_HINC_(4)}else{YB_HINC_(5)}}else{if((b&1u)==0u){YB_HINC_(6)}else{YB_HINC_(7)}}}if (S3B_OV) return;}YB_DISP8(YB_REV_SW)}
#undef YB_HINC_
#undef YB_DISP8
#undef YB_REV_SW
#undef YB_FWD_SW
#undef YB_HRL_
#undef YB_HR_
#undef YB_HFL_
#undef YB_HF_
#undef G24A_
#undef G24S_
static void s15_yb_lane_48(u32 xv25) {const u32 y0 = (xv25 - 0x001bea26u) & 0x01ffffffu;u32 b = (y0 & 1u) | ((y0 >> 2u) & 6u);YB_YH = y0;YB_B = b;YB_ST = 0u;YB_H1_INC = 0u;if ((b & 4u) == 0u) {if ((b & 2u) == 0u) {if ((b & 1u) == 0u) { if (CAP_INC_(W_S3B_H0, &CNT_S3B_H0)) S3B_OV = 1u; }
else { if (CAP_INC_(W_S3B_H1, &CNT_S3B_H1)) S3B_OV = 1u; }} else {if ((b & 1u) == 0u) { if (CAP_INC_(W_S3B_H2, &CNT_S3B_H2)) S3B_OV = 1u; }
else { if (CAP_INC_(W_S3B_H3, &CNT_S3B_H3)) S3B_OV = 1u; }}} else {if ((b & 2u) == 0u) {if ((b & 1u) == 0u) { if (CAP_INC_(W_S3B_H4, &CNT_S3B_H4)) S3B_OV = 1u; }
else { if (CAP_INC_(W_S3B_H5, &CNT_S3B_H5)) S3B_OV = 1u; }} else {if ((b & 1u) == 0u) { if (CAP_INC_(W_S3B_H6, &CNT_S3B_H6)) S3B_OV = 1u; }
else { if (CAP_INC_(W_S3B_H7, &CNT_S3B_H7)) S3B_OV = 1u; }}}if (S3B_OV) return;for (;;) {s15_yb_dispatch_step();if (S3B_OV) return;if (YB_M == 0u && !S15_YB_FORCE_EMIT) return;S15_YB_HIT_CB(YB_ST_HIT,YB_YHIT,YB_M);if (S15_YB_ABORTED()) return;if (YB_ST >= 48u) return;S15_YB_RESUME_INC();}}
#undef DRAIN_U5_HALF_YB
#undef SYB_UNP_
#undef S15_YB_YIELD_HIT
#undef S15_YB_HIT_CB
#undef S15_YB_ABORTED
#undef S15_YB_FORCE_EMIT
#undef S15_YB_COUNT
#undef S15_YB_RESUME_INC
NOINLINE int flush_batch_hit7(void) {I_INC(flush);if (CAP_INC_(W_FLUSH, &CNT_FLUSH)) return CAP_ABORT;DL_CVACTM1 = sub8(BATCH_ACTIVE,1u);for (DL_LIMB = 0u; DL_LIMB < 4u; DL_LIMB++) {if (DL_LIMB == 0u) { LOAD_YB_LIMB(w0); } else if (DL_LIMB == 1u) { LOAD_YB_LIMB(w1); } else if (DL_LIMB == 2u) { LOAD_YB_LIMB(w2); }
else { LOAD_YB_LIMB(w3); }I_INC(drain_limb);for (DL_I = 0u; DL_I < 64u; DL_I++) {if ((u1)(DL_BV & 1ULL)) {u32 _xv25;PACK_XV25(_xv25);I_INC(s3b_lane);FL_RC = 0;s15_yb_lane_48(_xv25);if (FL_RC != 0) return FL_RC;if (S3B_OV) return CAP_ABORT;}DL_BV >>= 1u;U10_(SX_,);U10_(SX_,1);SX_(20);SX_(21);SX_(22);SX_(23);SX_(24);U10_(SA_,);SA_(10);DL_C0 >>= 1u;DL_C1 >>= 1u;DL_C2 >>= 1u;DL_C3 >>= 1u;}}BP_ALL_(ZV_);return 0;}
#undef PACK_XV25
#undef LOAD_YB_LIMB
#undef LDX_
#undef SX_
#define RB(G) (G).w3=(G).w2; (G).w2=(G).w1; (G).w1=(G).w0; (G).w0=0ULL
NOINLINE int roll_bp_limbs(void) { I_INC(roll_bp); if (CAP_INC_(W_ROLL, &CNT_ROLL)) return CAP_ABORT;BP_ALL_(RB);return 0;}
#undef RB
#define SHL1_IN(G,B) do { (G).w0 = ((G).w0 << 1u) | (u64)(B); } while (0)
#define PX_(i,b) SHL1_IN(BP_XV_##i, (u1)((_xv >> b) & 1u))
#define PUSH_ONE_XV(XV,A31BIT) do { \
u8 _sl=BATCH_SLOT;u32 _xv=(XV);\
PX_(0,6u);PX_(1,7u);PX_(2,8u);PX_(3,9u);PX_(4,10u);PX_(5,11u);PX_(6,12u);PX_(7,13u);PX_(8,14u);PX_(9,15u);PX_(10,16u);\
PX_(11,17u);PX_(12,18u);PX_(13,19u);PX_(14,20u);PX_(15,21u);PX_(16,22u);PX_(17,23u);PX_(18,24u);PX_(19,25u);PX_(20,26u);\
PX_(21,27u);PX_(22,28u);PX_(23,29u);PX_(24,30u);\
SHL1_IN(BP_A0_0,(u1)((S1_PLN>>0u)&1u));SHL1_IN(BP_A0_1,(u1)((S1_PLN>>1u)&1u));SHL1_IN(BP_A0_2,(u1)((S1_PLN>>2u)&1u));SHL1_IN(BP_A0_3,(u1)((S1_PLN>>3u)&1u));\
SHL1_IN(BP_A0_4,(u1)((_H>>0u)&1u));SHL1_IN(BP_A0_5,(u1)((_H>>1u)&1u));SHL1_IN(BP_A0_6,(u1)((_H>>2u)&1u));\
SHL1_IN(BP_A0_7,S1_BI0);SHL1_IN(BP_A0_8,S1_BI1);SHL1_IN(BP_A0_9,S1_BI2);SHL1_IN(BP_A0_10,(A31BIT));\
SHL1_IN(BP_CV_0,(u1)((_sl>>0u)&1u));SHL1_IN(BP_CV_1,(u1)((_sl>>1u)&1u));SHL1_IN(BP_CV_2,(u1)((_sl>>2u)&1u));SHL1_IN(BP_CV_3,(u1)((_sl>>3u)&1u));\
SHL1_IN(BP_VAL,1u);\
if ((BP_VAL.w0 >> 63u) & 1ULL) { \
if ((BP_VAL.w3 >> 63u) & 1ULL) { \
S1_RC = flush_batch_hit7(); if (S1_RC != 0) return S1_RC; \
BATCH_SLOT = 0u; BATCH_ACTIVE = 1u; CV_CUR = CV_SLOT_0; if (CV_CUR.done) return 0; \
} else { S1_RC = roll_bp_limbs(); if (S1_RC != 0) return S1_RC; } \
} \
} while (0)
#define PUSH_U16(H,W16) do { \
S1_PW = (W16); const u8 _H = (u8)(H); \
while (S1_PW != 0u) { \
S1_PLN = ctz16(S1_PW);S1_PW = and16(S1_PW,sub16(S1_PW,1u));\
u32 _lane = (u32)S1_PLN | ((u32)_H << 4u);\
u32 _dA = ((u32)S1_BI << 4u) | ((_lane & 7u) << 7u) | (((_lane >> 3u) & 0xfu) << 14u);\
u32 _a0s = S1_C9A - _dA;u32 _e0s = _a0s + CV_CUR.ce0;u32 _s0a = S0(_a0s),_s1e = S1(_e0s);\
u32 _bt = S1_CX0CA1 - (_a0s & S1_NC01) + ((_e0s & S1_C45_ARG) ^ CV_CUR.cv5);\
S1_XV0 = _bt + _s0a + _s1e;S1_XV1 = _bt + (_s0a ^ 0x20040200u) + (_s1e ^ 0x02100040u);\
I_INC(push_pair); if (CAP_INC_(W_PUSH, &CNT_PUSH)) return CAP_ABORT; \
PUSH_ONE_XV(S1_XV0,0u);PUSH_ONE_XV(S1_XV1,1u);\
} \
} while (0)
ALWAYS_INLINE int push_s1_11ad18(void) {for (S1_BI = 0u; S1_BI < 8u; S1_BI++) {S1_BM0 = S1_OUT_0.w0;S1_BM1 = S1_OUT_0.w1;S1_OUT_0=S1_OUT_1;S1_OUT_1=S1_OUT_2;S1_OUT_2=S1_OUT_3;S1_OUT_3=S1_OUT_4;S1_OUT_4=S1_OUT_5;S1_OUT_5=S1_OUT_6;S1_OUT_6=S1_OUT_7;S1_BI0=(u1)(S1_BI&1u);S1_BI1=(u1)((S1_BI>>1u)&1u);S1_BI2=(u1)((S1_BI>>2u)&1u);PUSH_U16(0u,(u16)S1_BM0);PUSH_U16(1u,(u16)(S1_BM0>>16u));PUSH_U16(2u,(u16)(S1_BM0>>32u));PUSH_U16(3u,(u16)(S1_BM0>>48u));PUSH_U16(4u,(u16)S1_BM1);PUSH_U16(5u,(u16)(S1_BM1>>16u));PUSH_U16(6u,(u16)(S1_BM1>>32u));PUSH_U16(7u,(u16)(S1_BM1>>48u));}if (b_o1_bill((u1)(BATCH_ACTIVE == 10u), S1_LASTCV)) {if (((BP_VAL.w0 | BP_VAL.w1 | BP_VAL.w2 | BP_VAL.w3) & 1ULL) != 0ULL) {S1_RC = flush_batch_hit7(); BATCH_ACTIVE = 0u; if (S1_RC != 0) return S1_RC;} else { BATCH_ACTIVE = 0u; }}return 0;}
#undef PUSH_U16
#undef PUSH_ONE_XV
#undef SHL1_IN
NOINLINE int run_r39_hit7_online_window(void) {CNT_S1_SLW=CAP_INIT_U64(W_S1_SLW,CAP_S1_SLW);CNT_PUSH=CAP_INIT_U64(W_PUSH,CAP_PUSH);CNT_ROLL=CAP_INIT_U64(W_ROLL,CAP_ROLL);CNT_FLUSH=CAP_INIT_U64(W_FLUSH,CAP_FLUSH);CNT_S15_U5=CAP_INIT_U64(W_S15_U5,CAP_S15_U5);CNT_S15_D19=CAP_INIT_U64(W_S15_D19,CAP_S15_D19);CNT_F9_OK=CAP_INIT_U64(W_F9_OK,CAP_F9_OK);CNT_S3B_RES=CAP_INIT_U64(W_S3B_RES,CAP_S3B_RES);CNT_CLAW=CAP_INIT_U64(W_CLAW,CAP_CLAW);CNT_S2_SC_SH=CAP_INIT_U64(W_S2_SC_SH,CAP_S2_SC_SH);CNT_S2_RK0=CAP_INIT_U64(W_S2_RK0,CAP_S2_RK0);CNT_S2_Z8=CAP_INIT_U64(W_S2_Z8,CAP_S2_Z8);CNT_S2_Z6=CAP_INIT_U64(W_S2_Z6,CAP_S2_Z6);CNT_S2_PAIR=CAP_INIT_U64(W_S2_PAIR,CAP_S2_PAIR);CNT_S2_DR_FB=CAP_INIT_U64(W_S2_DR_FB,CAP_S2_DR_FB);CNT_S2_FB1=CAP_INIT_U64(W_S2_FB1,CAP_S2_FB1);CNT_S2_8F_EQ=CAP_INIT_U64(W_S2_8F_EQ,CAP_S2_8F_EQ);CNT_S2_8F_NE=CAP_INIT_U64(W_S2_8F_NE,CAP_S2_8F_NE);CNT_S2_6F_EQ=CAP_INIT_U64(W_S2_6F_EQ,CAP_S2_6F_EQ);CNT_S2_6F_NE=CAP_INIT_U64(W_S2_6F_NE,CAP_S2_6F_NE);CNT_S2_8F_A1EQ=CAP_INIT_U64(W_S2_8F_A1EQ,CAP_S2_8F_A1EQ);CNT_S2_8F_A1NE=CAP_INIT_U64(W_S2_8F_A1NE,CAP_S2_8F_A1NE);CNT_S2_6F_A1EQ=CAP_INIT_U64(W_S2_6F_A1EQ,CAP_S2_6F_A1EQ);CNT_S2_6F_A1NE=CAP_INIT_U64(W_S2_6F_A1NE,CAP_S2_6F_A1NE);
CNT_S2Y_E=CAP_INIT_U64(W_S2Y_E,CAP_S2Y_E);CNT_S3E_01D=CAP_INIT_U64(W_S3E_01D,CAP_S3E_01D);CNT_S3E_01N=CAP_INIT_U64(W_S3E_01N,CAP_S3E_01N);CNT_S3E_23D=CAP_INIT_U64(W_S3E_23D,CAP_S3E_23D);CNT_S3E_23H=CAP_INIT_U64(W_S3E_23H,CAP_S3E_23H);CNT_S3E_M4=CAP_INIT_U64(W_S3E_M4,CAP_S3E_M4);CNT_S4E_B1=CAP_INIT_U64(W_S4E_B1,CAP_S4E_B1);CNT_S4E_B0=CAP_INIT_U64(W_S4E_B0,CAP_S4E_B0);CNT_S5E_B1=CAP_INIT_U64(W_S5E_B1,CAP_S5E_B1);CNT_S5E_B0=CAP_INIT_U64(W_S5E_B0,CAP_S5E_B0);CNT_S6E_B1=CAP_INIT_U64(W_S6E_B1,CAP_S6E_B1);CNT_S6E_B0=CAP_INIT_U64(W_S6E_B0,CAP_S6E_B0);CNT_S7E_B1=CAP_INIT_U64(W_S7E_B1,CAP_S7E_B1);CNT_S7E_B0=CAP_INIT_U64(W_S7E_B0,CAP_S7E_B0);CNT_S8E_B1=CAP_INIT_U64(W_S8E_B1,CAP_S8E_B1);CNT_S8E_B0=CAP_INIT_U64(W_S8E_B0,CAP_S8E_B0);CNT_F10C_B1=CAP_INIT_U64(W_F10C_B1,CAP_F10C_B1);CNT_F10C_B0=CAP_INIT_U64(W_F10C_B0,CAP_F10C_B0);CNT_F10_HIT=CAP_INIT_U64(W_F10_HIT,CAP_F10_HIT);CNT_S3_KAP=CAP_INIT_U64(W_S3_KAP,CAP_S3_KAP);CNT_S3_L0=CAP_INIT_U64(W_S3_L0,CAP_S3_L0);CNT_S3_NODE=CAP_INIT_U64(W_S3_NODE,CAP_S3_NODE);CNT_S3_F8=CAP_INIT_U64(W_S3_F8,CAP_S3_F8);
CNT_G1=CAP_INIT_U64(W_G1,CAP_G1);CNT_G2=CAP_INIT_U64(W_G2,CAP_G2);CNT_G3=CAP_INIT_U64(W_G3,CAP_G3);CNT_G4=CAP_INIT_U64(W_G4,CAP_G4);CNT_G5=CAP_INIT_U64(W_G5,CAP_G5);CNT_G_R18=CAP_INIT_U64(W_G_R18,CAP_G_R18);CNT_S3B_C2=CAP_INIT_U64(W_S3B_C2,CAP_S3B_C2);CNT_S3B_C3=CAP_INIT_U64(W_S3B_C3,CAP_S3B_C3);CNT_S3B_C4=CAP_INIT_U64(W_S3B_C4,CAP_S3B_C4);CNT_S3B_C5=CAP_INIT_U64(W_S3B_C5,CAP_S3B_C5);CNT_S3B_C6=CAP_INIT_U64(W_S3B_C6,CAP_S3B_C6);CNT_S3B_H0=CAP_INIT_U64(W_S3B_H0,CAP_S3B_H0);CNT_S3B_H1=CAP_INIT_U64(W_S3B_H1,CAP_S3B_H1);CNT_S3B_H2=CAP_INIT_U64(W_S3B_H2,CAP_S3B_H2);CNT_S3B_H3=CAP_INIT_U64(W_S3B_H3,CAP_S3B_H3);CNT_S3B_H4=CAP_INIT_U64(W_S3B_H4,CAP_S3B_H4);CNT_S3B_H5=CAP_INIT_U64(W_S3B_H5,CAP_S3B_H5);CNT_S3B_H6=CAP_INIT_U64(W_S3B_H6,CAP_S3B_H6);CNT_S3B_H7=CAP_INIT_U64(W_S3B_H7,CAP_S3B_H7);S3B_OV=0u;BP_ALL_(ZV_);BATCH_ACTIVE = 0u;BATCH_SLOT = 0u;S0_REM = W_CV_WIN;S0_G16_W14 = CORE_G16 - S1_W14;S0_G17_W15 = CORE_G17 - S1_W15;do {S0_REM--;S1_LASTCV = (u1)(S0_REM == 0u);BATCH_SLOT = BATCH_ACTIVE;BATCH_ACTIVE = add8(BATCH_ACTIVE,1u);independent_uniform_random256(&C39_CV_IN0);independent_uniform_random256(&C39_CV_IN1);I_INC(s0_cv);compress39_cv_reg();
CV_B0_CUR.b0_lo.v = C39_CV_IN0.v;CV_B0_CUR.b0_hi.v = C39_CV_IN1.v;CV_CUR.cv0=(u32)C39_CV_OUT.w0;CV_CUR.cv1=(u32)(C39_CV_OUT.w0>>32u);CV_CUR.cv2=(u32)C39_CV_OUT.w1;CV_B0_CUR.cv3=(u32)(C39_CV_OUT.w1>>32u);CV_CUR.cv4=(u32)C39_CV_OUT.w2;CV_CUR.cv5=(u32)(C39_CV_OUT.w2>>32u);CV_B0_CUR.cv6=(u32)C39_CV_OUT.w3;CV_B0_CUR.cv7=(u32)(C39_CV_OUT.w3>>32u);CV_CUR.ce0 = CV_B0_CUR.cv3 - S0(CV_CUR.cv0) - maj32(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2);S0_CW0 = CV_CUR.ce0 - CV_B0_CUR.cv3 - CV_B0_CUR.cv7 - S1(CV_CUR.cv4) - ch32(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6) - 0x428a2f98u;CV_CUR.ch0 = CV_B0_CUR.cv6 + 0x71374491u;CV_CUR.c9 = S0_G16_W14 - S0_CW0;CV_CUR.cx0 = CV_CUR.c9 - C_W9_BASE + CV_CUR.ch0;CV_CUR.done = 0u;CV_SLOT_9=CV_SLOT_8;CV_SLOT_8=CV_SLOT_7;CV_SLOT_7=CV_SLOT_6;CV_SLOT_6=CV_SLOT_5;CV_SLOT_5=CV_SLOT_4;CV_SLOT_4=CV_SLOT_3;CV_SLOT_3=CV_SLOT_2;CV_SLOT_2=CV_SLOT_1;CV_SLOT_1=CV_SLOT_0;CV_SLOT_0=CV_CUR;CV_B0_9=CV_B0_8;CV_B0_8=CV_B0_7;CV_B0_7=CV_B0_6;CV_B0_6=CV_B0_5;CV_B0_5=CV_B0_4;CV_B0_4=CV_B0_3;CV_B0_3=CV_B0_2;CV_B0_2=CV_B0_1;CV_B0_1=CV_B0_0;CV_B0_0=CV_B0_CUR;S0_C01 = CV_CUR.cv0 ^ CV_CUR.cv1;S0_CA1 = CV_CUR.cv0 & CV_CUR.cv1;S0_C45 = CV_CUR.cv4 ^ CV_CUR.cv5;
S1P_CV5 = CV_CUR.cv5;S1P_C0X1 = S0_C01;S1P_C0A1 = S0_CA1;S1P_C4X5 = S0_C45;S1P_CE0 = CV_CUR.ce0;S1P_C9 = CV_CUR.c9;S1P_CX0 = CV_CUR.cx0;I_INC(s1_fast);s1_v20_u128_prep();if (S1P_SLW) { I_INC(s1_slw); if (CAP_INC_(W_S1_SLW, &CNT_S1_SLW)) return CAP_ABORT; }s1_v20_u128_8blk();S1_C9A = CV_CUR.c9 - H7_A0_BASE;S1_NC01 = ~S0_C01;S1_CX0CA1 = CV_CUR.cx0 + S0_CA1;S1_C45_ARG = S0_C45;S0_RC = push_s1_11ad18();if (S0_RC != 0) return S0_RC;} while (!S1_LASTCV);return NOT_FOUND;}
/* @@ONLINE_P4_END@@ */
static void store_u32_be(uint8_t *dst,u32 v) {dst[0]=(uint8_t)(v>>24u);dst[1]=(uint8_t)(v>>16u);dst[2]=(uint8_t)(v>>8u);dst[3]=(uint8_t)v;}static void store_u256_be(uint8_t *dst,u256_t w) {store_u32_be(dst+0,(u32)w.w0);store_u32_be(dst+4,(u32)(w.w0>>32u));store_u32_be(dst+8,(u32)w.w1);store_u32_be(dst+12,(u32)(w.w1>>32u));store_u32_be(dst+16,(u32)w.w2);store_u32_be(dst+20,(u32)(w.w2>>32u));store_u32_be(dst+24,(u32)w.w3);store_u32_be(dst+28,(u32)(w.w3>>32u));}int find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]) {if (!phase_P0a_init_hit7()) return NOT_FOUND;u256_t win = u256_zero();while (uorder256_lt(win,G_WIN_256)) {int rc = run_r39_hit7_online_window();if (rc == FOUND) {store_u256_be(out_m0+0,OUTBUF_0);store_u256_be(out_m0+32,OUTBUF_1);store_u256_be(out_m0+64,OUTBUF_2);store_u256_be(out_m0+96,OUTBUF_3);store_u256_be(out_m1+0,OUTBUF_4);store_u256_be(out_m1+32,OUTBUF_5);store_u256_be(out_m1+64,OUTBUF_6);store_u256_be(out_m1+96,OUTBUF_7);return FOUND;}win = add256(win,1ULL);}return NOT_FOUND;}
```
## AppB `appB_v3.c`
```c
/* appB_v3.c: freestanding C99 CFG/WE/ctz/ripple; init=(1ULL<<w)-(CAP+1ULL), 1<=w<=36 => co==1 at (CAP+1)-th inc */
#include <stdint.h>
typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint32_t u32;
#ifndef APPB_INSTR
#define APPB_G_INC(n) ((void)0)
#else
static uint32_t APPB_G_COUNT = 0u;
#define APPB_G_INC(n) (APPB_G_COUNT += (uint32_t)(n))
#endif
static inline u1 b_not(u1 a)       { return (u1)((a ^ 1u) & 1u); }
static inline u1 b_and(u1 a, u1 b) { APPB_G_INC(1u); return (u1)((a & b) & 1u); }
static inline u1 b_or (u1 a, u1 b) { APPB_G_INC(1u); return (u1)((a | b) & 1u); }
static inline u1 b_xor(u1 a, u1 b) { APPB_G_INC(1u); return (u1)((a ^ b) & 1u); }
static inline u8 cfg_decision_cell_3g(u8 cur, u8 cond, u8 *t_en, u8 *f_en, u8 m_a, u8 m_b) {
 u8 t = (u8)(cur & cond);
 *t_en = t;
 *f_en = (u8)(cur ^ t);
 APPB_G_INC(3u);
 return (u8)(m_a | m_b);
}
static inline void cfg_decision_cell_2g(u8 cur, u8 cond, u8 *t_en, u8 *f_en) {
 u8 t = (u8)(cur & cond);
 *t_en = t;
 *f_en = (u8)(cur ^ t);
 APPB_G_INC(2u);
}
static inline u8 cfg_and_1g(u8 cur, u8 cond) {
 APPB_G_INC(1u);
 return (u8)(cur & cond);
}
static inline u8 we_set1_1g(u8 old, u8 en) {
 APPB_G_INC(1u);
 return (u8)(old | en);
}
static inline u8 we_clr0_1g(u8 old, u8 en) {
 APPB_G_INC(1u);
 return (u8)(old & (u8)(~en));
}
static inline u8 we_sel_3g(u8 old, u8 nw, u8 en) {
 APPB_G_INC(3u);
 return (u8)(old ^ (en & (nw ^ old)));
}
void ctz8_blsr8_21g(u8 x, u8 *ctz_out, u8 *rem_out) {
 u1 x0 = (u1)(x & 1u),        x1 = (u1)((x >> 1u) & 1u);
 u1 x2 = (u1)((x >> 2u) & 1u), x3 = (u1)((x >> 3u) & 1u);
 u1 x4 = (u1)((x >> 4u) & 1u), x5 = (u1)((x >> 5u) & 1u);
 u1 x6 = (u1)((x >> 6u) & 1u), x7 = (u1)((x >> 7u) & 1u);
 u1 o1 = b_or(x1, x0);
 u1 o2 = b_or(x2, o1);
 u1 o3 = b_or(x3, o2);
 u1 o4 = b_or(x4, o3);
 u1 o5 = b_or(x5, o4);
 u1 o6 = b_or(x6, o5);
 u1 y1 = b_and(x1, x0);
 u1 y2 = b_and(x2, o1);
 u1 y3 = b_and(x3, o2);
 u1 y4 = b_and(x4, o3);
 u1 y5 = b_and(x5, o4);
 u1 y6 = b_and(x6, o5);
 u1 y7 = b_and(x7, o6);
 *rem_out = (u8)((y1 << 1u) | (y2 << 2u) | (y3 << 3u) | (y4 << 4u)
     | (y5 << 5u) | (y6 << 6u) | (y7 << 7u));
 u1 c2 = b_not(o3);
 u1 c1 = b_and(b_not(o1), b_or(o3, b_not(o5)));
 u1 c0 = b_and(b_not(x0), b_or(x1, b_and(b_not(o2),
   b_or(x3, b_and(b_not(o4), b_or(x5, b_not(o6)))))));
 *ctz_out = (u8)(c0 | (c1 << 1u) | (c2 << 2u));
}
void ctz32_blsr32(u32 x, u8 *ctz_out, u32 *rem_out) {
 u1 x0=(u1)(x&1u),x1=(u1)((x>>1u)&1u),x2=(u1)((x>>2u)&1u),x3=(u1)((x>>3u)&1u),x4=(u1)((x>>4u)&1u),x5=(u1)((x>>5u)&1u),x6=(u1)((x>>6u)&1u),x7=(u1)((x>>7u)&1u);
 u1 x8=(u1)((x>>8u)&1u),x9=(u1)((x>>9u)&1u),x10=(u1)((x>>10u)&1u),x11=(u1)((x>>11u)&1u),x12=(u1)((x>>12u)&1u),x13=(u1)((x>>13u)&1u),x14=(u1)((x>>14u)&1u),x15=(u1)((x>>15u)&1u);
 u1 x16=(u1)((x>>16u)&1u),x17=(u1)((x>>17u)&1u),x18=(u1)((x>>18u)&1u),x19=(u1)((x>>19u)&1u),x20=(u1)((x>>20u)&1u),x21=(u1)((x>>21u)&1u),x22=(u1)((x>>22u)&1u),x23=(u1)((x>>23u)&1u);
 u1 x24=(u1)((x>>24u)&1u),x25=(u1)((x>>25u)&1u),x26=(u1)((x>>26u)&1u),x27=(u1)((x>>27u)&1u),x28=(u1)((x>>28u)&1u),x29=(u1)((x>>29u)&1u),x30=(u1)((x>>30u)&1u),x31=(u1)((x>>31u)&1u);
 u1 p0=x0,p1=b_or(p0,x1),p2=b_or(p1,x2),p3=b_or(p2,x3),p4=b_or(p3,x4),p5=b_or(p4,x5),p6=b_or(p5,x6),p7=b_or(p6,x7);
 u1 p8=b_or(p7,x8),p9=b_or(p8,x9),p10=b_or(p9,x10),p11=b_or(p10,x11),p12=b_or(p11,x12),p13=b_or(p12,x13),p14=b_or(p13,x14),p15=b_or(p14,x15);
 u1 p16=b_or(p15,x16),p17=b_or(p16,x17),p18=b_or(p17,x18),p19=b_or(p18,x19),p20=b_or(p19,x20),p21=b_or(p20,x21),p22=b_or(p21,x22),p23=b_or(p22,x23);
 u1 p24=b_or(p23,x24),p25=b_or(p24,x25),p26=b_or(p25,x26),p27=b_or(p26,x27),p28=b_or(p27,x28),p29=b_or(p28,x29),p30=b_or(p29,x30);
 *rem_out = ((u32)b_and(x1,p0)<<1u)|((u32)b_and(x2,p1)<<2u)|((u32)b_and(x3,p2)<<3u)|((u32)b_and(x4,p3)<<4u)
    | ((u32)b_and(x5,p4)<<5u)|((u32)b_and(x6,p5)<<6u)|((u32)b_and(x7,p6)<<7u)|((u32)b_and(x8,p7)<<8u)
    | ((u32)b_and(x9,p8)<<9u)|((u32)b_and(x10,p9)<<10u)|((u32)b_and(x11,p10)<<11u)|((u32)b_and(x12,p11)<<12u)
    | ((u32)b_and(x13,p12)<<13u)|((u32)b_and(x14,p13)<<14u)|((u32)b_and(x15,p14)<<15u)|((u32)b_and(x16,p15)<<16u)
    | ((u32)b_and(x17,p16)<<17u)|((u32)b_and(x18,p17)<<18u)|((u32)b_and(x19,p18)<<19u)|((u32)b_and(x20,p19)<<20u)
    | ((u32)b_and(x21,p20)<<21u)|((u32)b_and(x22,p21)<<22u)|((u32)b_and(x23,p22)<<23u)|((u32)b_and(x24,p23)<<24u)
    | ((u32)b_and(x25,p24)<<25u)|((u32)b_and(x26,p25)<<26u)|((u32)b_and(x27,p26)<<27u)|((u32)b_and(x28,p27)<<28u)
    | ((u32)b_and(x29,p28)<<29u)|((u32)b_and(x30,p29)<<30u)|((u32)b_and(x31,p30)<<31u);
 u1 c4 = b_not(p15);
 u1 c3 = b_and(b_not(p7), b_or(p15, b_not(p23)));
 u1 c2 = b_and(b_not(p3), b_or(p7, b_and(b_not(p11), b_or(p15, b_and(b_not(p19), b_or(p23, b_not(p27)))))));
 u1 c1 = b_and(b_not(p1), b_or(p3, b_and(b_not(p5), b_or(p7, b_and(b_not(p9), b_or(p11, b_and(b_not(p13), b_or(p15,
   b_and(b_not(p17), b_or(p19, b_and(b_not(p21), b_or(p23, b_and(b_not(p25), b_or(p27, b_not(p29)))))))))))))));
 u1 c0 = b_and(b_not(p0), b_or(p1, b_and(b_not(p2), b_or(p3, b_and(b_not(p4), b_or(p5, b_and(b_not(p6), b_or(p7,
   b_and(b_not(p8), b_or(p9, b_and(b_not(p10), b_or(p11, b_and(b_not(p12), b_or(p13, b_and(b_not(p14), b_or(p15,
   b_and(b_not(p16), b_or(p17, b_and(b_not(p18), b_or(p19, b_and(b_not(p20), b_or(p21, b_and(b_not(p22), b_or(p23,
   b_and(b_not(p24), b_or(p25, b_and(b_not(p26), b_or(p27, b_and(b_not(p28), b_or(p29, b_not(p30)))))))))))))))))))))))))))))));
 *ctz_out = (u8)((u8)c0 | ((u8)c1 << 1u) | ((u8)c2 << 2u) | ((u8)c3 << 3u) | ((u8)c4 << 4u));
}
u1 u1_ripple_inc(u8 *state, u8 width, u1 en) {
 u1 c = (u1)(en & 1u);
 u8 s = *state;
 u8 out = 0u;
 for (u8 i = 0u; i < width; i++) {
  u1 bi = (u1)((s >> i) & 1u);
  u1 ni = b_xor(bi, c);
  c = b_and(bi, c);
  out |= (u8)((u8)ni << i);
 }
 *state = out;
 return c;
}
u1 u1_ripple_inc_uncond(u8 *state, u8 width) {
 u8 s = *state;
 for (u8 i = 0u; i < width; i++) {
  u1 bi = (u1)((s >> i) & 1u);
  u8 m = (u8)(1u << i);
  s = (u8)(s ^ m);
  if (!cfg_and_1g(1u, bi)) { *state = s; return 0u; }
 }
 *state = s;
 return 1u;
}
#define RS_(k) {u1 b=(u1)((s>>(k))&1ULL);s^=(1ULL<<(k));APPB_G_INC(1u);if(!cfg_and_1g(1u,b)){*state=s;return 0u;}}
#define R1_(k) RS_(k)
#define R2_(k) R1_(k)R1_((k)+1)
#define R4_(k) R2_(k)R2_((k)+2)
#define R5_(k) R4_(k)R1_((k)+4)
#define R8_(k) R4_(k)R4_((k)+4)
#define R16_(k) R8_(k)R8_((k)+8)
#define DEF_RW_(W,B) u1 u1_ripple_inc_w##W(uint64_t *state){uint64_t s=*state;B *state=s;return 1u;}
DEF_RW_(6,R5_(0)R1_(5))
DEF_RW_(7,R5_(0)R2_(5))
DEF_RW_(13,R8_(0)R5_(8))
DEF_RW_(14,R8_(0)R4_(8)R2_(12))
DEF_RW_(15,R8_(0)R5_(8)R2_(13))
DEF_RW_(16,R16_(0))
DEF_RW_(17,R16_(0)R1_(16))
DEF_RW_(19,R16_(0)R2_(16)R1_(18))
DEF_RW_(22,R16_(0)R4_(16)R2_(20))
DEF_RW_(23,R16_(0)R5_(16)R2_(21))
DEF_RW_(25,R16_(0)R8_(16)R1_(24))
DEF_RW_(26,R16_(0)R8_(16)R2_(24))
DEF_RW_(27,R16_(0)R8_(16)R2_(24)R1_(26))
DEF_RW_(28,R16_(0)R8_(16)R4_(24))
DEF_RW_(29,R16_(0)R8_(16)R5_(24))
DEF_RW_(30,R16_(0)R8_(16)R4_(24)R2_(28))
DEF_RW_(31,R16_(0)R8_(16)R5_(24)R2_(29))
DEF_RW_(32,R16_(0)R16_(16))
DEF_RW_(33,R16_(0)R16_(16)R1_(32))
DEF_RW_(34,R16_(0)R16_(16)R2_(32))
DEF_RW_(35,R16_(0)R16_(16)R2_(32)R1_(34))
DEF_RW_(36,R16_(0)R16_(16)R4_(32))
#undef DEF_RW_
#undef R16_
#undef R8_
#undef R5_
#undef R4_
#undef R2_
#undef R1_
#undef RS_
#if defined(APPB_HOST_TEST) || defined(APPB_SELFTEST)
static u1 u1_ripple_inc_uncond_u64(uint64_t *state, u8 width) {
 uint64_t s=*state,v=s,m=1ULL;
 for(u8 i=0u;i<width;i++){u1 bi=(u1)(v&1ULL);s^=m;APPB_G_INC(1u);if(!cfg_and_1g(1u,bi)){*state=s;return 0u;}v>>=1u;m<<=1u;}
 *state=s;return 1u;
}
#endif
static u1 u1_ripple_dec(u8 *state, u8 width, u1 en) {
 u1 br = (u1)(en & 1u);
 u8 s = *state;
 u8 out = 0u;
 for (u8 i = 0u; i < width; i++) {
  u1 bi = (u1)((s >> i) & 1u);
  u1 ni = b_xor(bi, br);
  br = b_and(b_not(bi), br);
  out |= (u8)((u8)ni << i);
 }
 *state = out;
 return br;
}
static u8 ref_ctz32(u32 x) {
 u8 c = 0u;
 while ((x & 1u) == 0u && c < 32u) { x >>= 1u; c++; }
 return c;
}
int appB_v3_selftest(void) {
 for(u8 v=0u;v<16u;v++){u8 c=(u8)(v&1u),d=(u8)((v>>1)&1u),a=(u8)((v>>2)&1u),b=(u8)((v>>3)&1u),t=0x55u,f=0xAAu,m=cfg_decision_cell_3g(c,d,&t,&f,a,b);if(t!=(u8)(c&d))return 1;if(f!=(u8)(c&(u8)(d^1u)))return 2;if(m!=(u8)(a|b))return 3;if((u8)(t&f)||(u8)(t|f)!=c)return 4;}
 for(u8 c=0u;c<16u;c++)for(u8 d=0u;d<16u;d++){u8 t3=0u,f3=0u,t2=0u,f2=0u,m=cfg_decision_cell_3g(c,d,&t3,&f3,c,d);cfg_decision_cell_2g(c,d,&t2,&f2);if(t3!=(u8)(c&d)||f3!=(u8)(c&(u8)(~d))||m!=(u8)(c|d))return 5;if(t2!=t3||f2!=f3)return 6;}
 for(u8 v=0u;v<4u;v++){u8 c=(u8)(v&1u),d=(u8)((v>>1)&1u),t=0u,f=0u;cfg_decision_cell_2g(c,d,&t,&f);if(t!=(u8)(c&d)||f!=(u8)(c&(u8)(d^1u)))return 7;}
 for(u8 v=0u;v<4u;v++){u8 c=(u8)(v&1u),d=(u8)((v>>1)&1u);if(cfg_and_1g(c,d)!=(u8)(c&d))return 8;if(we_set1_1g(c,d)!=(u8)(d?1u:c))return 9;if(we_clr0_1g(c,d)!=(u8)(d?0u:c))return 10;}
 for(u8 v=0u;v<8u;v++){u8 o=(u8)(v&1u),nw=(u8)((v>>1)&1u),e=(u8)((v>>2)&1u);if(we_sel_3g(o,nw,e)!=(u8)(e?nw:o))return 11;}
 for(u8 o=0u;o<4u;o++)for(u8 e=0u;e<4u;e++){if(we_set1_1g(o,e)!=(u8)(o|e))return 12;if(we_clr0_1g(o,e)!=(u8)(o&(u8)(~e)))return 13;for(u8 nw=0u;nw<4u;nw++)if(we_sel_3g(o,nw,e)!=(u8)((o&(u8)(~e))|(nw&e)))return 14;}
 for (u32 x = 1u; x < 256u; x++) {
  u8 ctz = 0u, rem = 0u;
  ctz8_blsr8_21g((u8)x, &ctz, &rem);
  if (ctz != ref_ctz32(x) || rem != (u8)(x & (x - 1u))) return 15;
 }
 for (u32 i = 0u; i < 32u; i++) {
  for (u32 j = 0u; j < 32u; j++) {
   u32 x = (1u << i) | (1u << j);
   u8 ctz = 0u; u32 rem = 0u;
   ctz32_blsr32(x, &ctz, &rem);
   if (ctz != ref_ctz32(x) || rem != (x & (x - 1u))) return 16;
  }
 }
 u32 lfsr = 0x9e3779b9u;
 for (u32 k = 0u; k < 256u; k++) {
  lfsr ^= lfsr << 13u; lfsr ^= lfsr >> 17u; lfsr ^= lfsr << 5u;
  u32 x = lfsr | (1u << (k & 31u));
  u8 ctz = 0u; u32 rem = 0u;
  ctz32_blsr32(x, &ctz, &rem);
  if (ctz != ref_ctz32(x) || rem != (x & (x - 1u))) return 17;
 }
 for (u32 s = 0u; s < 32u; s++) {
  u32 x = 0xffffffffu << s;
  u8 ctz = 0u; u32 rem = 0u;
  ctz32_blsr32(x, &ctz, &rem);
  if (ctz != (u8)s || rem != (x & (x - 1u))) return 18;
 }
 for (u8 w = 1u; w <= 8u; w++) {
  u32 lim = 1u << w;
  u8 mask = (u8)(lim - 1u);
  for (u32 x = 0u; x < lim; x++) {
   for (u1 en = 0u; en < 2u; en++) {
    u8 si = (u8)x, sd = (u8)x, su = (u8)x;
    u1 co = u1_ripple_inc(&si, w, en);
    u1 bo = u1_ripple_dec(&sd, w, en);
    u32 ei = en ? (x + 1u) : x;
    u8 ed = en ? (u8)((x - 1u) & mask) : (u8)x;
    u1 ebo = (en && x == 0u) ? 1u : 0u;
    if (si != (u8)(ei & mask) || co != (u1)(ei >> w)) return 19;
    if (sd != ed || bo != ebo) return 20;
#if defined(APPB_HOST_TEST) || defined(APPB_SELFTEST)
    if(en){uint64_t u=x;u1 c=u1_ripple_inc_uncond(&su,w),d=u1_ripple_inc_uncond_u64(&u,w);if(su!=(u8)(ei&mask)||c!=(u1)(ei>>w))return 21;if(u!=su||d!=c)return 24;}
#else
    if(en){u1 c=u1_ripple_inc_uncond(&su,w);if(su!=(u8)(ei&mask)||c!=(u1)(ei>>w))return 21;}
#endif
   }
  }
 }
 for(u8 w=1u;w<=8u;w++){u32 lim=1u<<w;for(u32 cap=1u;cap<=lim;cap++){
  u8 sb=(u8)((lim-cap)&0xffu),su=sb;
#if defined(APPB_HOST_TEST) || defined(APPB_SELFTEST)
  uint64_t u=sb;
  for(u32 t=1u;t<=cap;t++){u1 e=(t==cap);if(u1_ripple_inc(&sb,w,1u)!=e||u1_ripple_inc_uncond(&su,w)!=e||u1_ripple_inc_uncond_u64(&u,w)!=e||sb!=su||u!=su)return 22;}
  if(sb||su||u)return 23;
#else
  for(u32 t=1u;t<=cap;t++){u1 e=(t==cap);if(u1_ripple_inc(&sb,w,1u)!=e||u1_ripple_inc_uncond(&su,w)!=e||sb!=su)return 22;}
  if(sb||su)return 23;
#endif
 }}
 {static u1 (*const wfn[22])(uint64_t *)={u1_ripple_inc_w6,u1_ripple_inc_w7,u1_ripple_inc_w13,u1_ripple_inc_w14,u1_ripple_inc_w15,u1_ripple_inc_w16,u1_ripple_inc_w17,u1_ripple_inc_w19,u1_ripple_inc_w22,u1_ripple_inc_w23,u1_ripple_inc_w25,u1_ripple_inc_w26,u1_ripple_inc_w27,u1_ripple_inc_w28,u1_ripple_inc_w29,u1_ripple_inc_w30,u1_ripple_inc_w31,u1_ripple_inc_w32,u1_ripple_inc_w33,u1_ripple_inc_w34,u1_ripple_inc_w35,u1_ripple_inc_w36};
  static const u8 ww[22]={6u,7u,13u,14u,15u,16u,17u,19u,22u,23u,25u,26u,27u,28u,29u,30u,31u,32u,33u,34u,35u,36u};
  for(u8 i=0u;i<22u;i++){uint64_t M=(1ULL<<ww[i]),s=M-17ULL;for(u32 k=1u;k<=17u;k++)if(wfn[i](&s)!=(k==17u))return 33+i;if(s)return 55;
  s=M-1ULL;if(wfn[i](&s)!=1u||s)return 56;
  s=M-26ULL;for(u32 k=1u;k<=26u;k++)if(wfn[i](&s)!=(k==26u))return 57;if(s)return 58;}
  const uint64_t M=(1ULL<<36u),C=35442877257ULL,cs[3]={1ULL,5ULL,17ULL};uint64_t s=M-(C+1ULL);
  if(s+(C+1ULL)!=M)return 25;
  for(u32 k=1u;k<=1024u;k++)if(u1_ripple_inc_w36(&s)||s!=(M-(C+1ULL))+k)return 26;
  s=M-1024ULL;for(u32 k=1u;k<=1024u;k++)if(u1_ripple_inc_w36(&s)!=(k==1024u))return 27;if(s)return 28;
  for(u8 i=0u;i<3u;i++){s=M-cs[i];for(uint64_t k=1ULL;k<=cs[i];k++)if(u1_ripple_inc_w36(&s)!=(k==cs[i]))return 29;if(s)return 30;}
#if defined(APPB_HOST_TEST) || defined(APPB_SELFTEST)
  s=0ULL-5ULL;for(u32 k=1u;k<=5u;k++)if(u1_ripple_inc_uncond_u64(&s,64u)!=(k==5u))return 31;if(s)return 32;
#endif
 }
 return 0;
}
#ifdef APPB_HOST_TEST
#include <stdio.h>
#ifdef APPB_INSTR
static u8 p64(uint64_t x){u8 c=0u;while(x){x&=(x-1ULL);c++;}return c;}
#endif
int main(void) {
 int rc = appB_v3_selftest();
 if (rc != 0) { printf("FAIL appB_v3_selftest rc=%d\n", rc); return rc; }
#ifdef APPB_INSTR
 u8 ctz=0u,rem8=0u,t=0u,f=0u;u32 rem32=0u;
 APPB_G_COUNT=0u;(void)cfg_decision_cell_3g(1u,1u,&t,&f,0u,1u);u32 g_d3=APPB_G_COUNT;
 APPB_G_COUNT=0u;cfg_decision_cell_2g(1u,1u,&t,&f);u32 g_d2=APPB_G_COUNT;
 APPB_G_COUNT=0u;(void)cfg_and_1g(1u,1u);u32 g_d1=APPB_G_COUNT;
 APPB_G_COUNT=0u;(void)we_set1_1g(0u,1u);u32 g_s1=APPB_G_COUNT;
 APPB_G_COUNT=0u;(void)we_clr0_1g(1u,1u);u32 g_c0=APPB_G_COUNT;
 APPB_G_COUNT=0u;(void)we_sel_3g(0u,1u,1u);u32 g_ws=APPB_G_COUNT;
 APPB_G_COUNT=0u;ctz8_blsr8_21g(0xa8u,&ctz,&rem8);u32 g_c8=APPB_G_COUNT;
 APPB_G_COUNT=0u;ctz32_blsr32(0x12345670u,&ctz,&rem32);u32 g_c32=APPB_G_COUNT;
 u8 st=0x3fu;APPB_G_COUNT=0u;(void)u1_ripple_inc(&st,6u,1u);u32 g_ri6=APPB_G_COUNT;
 st=0u;APPB_G_COUNT=0u;for(u32 k=0u;k<256u;k++)(void)u1_ripple_inc_uncond(&st,8u);u32 g_ru8=APPB_G_COUNT;
 uint64_t in[4]={(1ULL<<36)-35442877258ULL,(1ULL<<36)-1024ULL,(1ULL<<36)-1ULL,(1ULL<<36)-17ULL};u32 ms[4]={1024u,1024u,1u,17u},g_u=0u;
 for(u8 i=0u;i<4u;i++){uint64_t s=in[i];APPB_G_COUNT=0u;for(u32 k=0u;k<ms[i];k++)(void)u1_ripple_inc_w36(&s);u32 bp=4u*ms[i]+2u*p64(in[i]);if(APPB_G_COUNT>bp||bp>4u*ms[i]+72u)return 40+i;if(i==1u)g_u=APPB_G_COUNT;}
 st=0u;APPB_G_COUNT=0u;(void)u1_ripple_dec(&st,6u,1u);u32 g_rd6=APPB_G_COUNT;
 printf("PASS appB_v3_selftest()==0 | dec3=%u dec2=%u and1=%u set1=%u clr0=%u wesel=%u ctz8=%u ctz32=%u ri6=%u rd6=%u ru8=%u (%.4f/%.4f) u64w36=%u(<=%u)\n",g_d3,g_d2,g_d1,g_s1,g_c0,g_ws,g_c8,g_c32,g_ri6,g_rd6,g_ru8,g_ru8/256.,2.*g_ru8/256.,g_u,4096u+2u*p64(in[1]));
#else
 printf("PASS appB_v3_selftest()==0\n");
#endif
 return 0;
}
#endif
```
## AppC `appC_v3.c`
```c
/* appC_v3.c: freestanding C99 O=18 advice verifier (248 B, CAP_DISC_STEPS=2^50, 144 targets, 48 F0, 16 R26) */
#include <stdint.h>
typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;
#define CAP_DISC_STEPS (1ULL << 50)
#define APPC_ADV_CORE_WORDS 44u
#define APPC_ADV_O18_WORDS  18u
#define APPC_ADV_TOTAL_WORDS (APPC_ADV_CORE_WORDS + APPC_ADV_O18_WORDS)
#define APPC_ADV_TOTAL_BYTES (APPC_ADV_TOTAL_WORDS * 4u)
#define APPC_F0_BASE    0x06fa8983u
#define APPC_S18_MASK   0x01186a41u
#define APPC_S18_VAL    0x00082040u
#define APPC_DE19       0x00100040u
#define APPC_DW9        0xeeffe000u
#define APPC_DW11       0xebfbc9a8u
#define APPC_DW12       0xffdfd000u
#define APPC_DW24       0x06020000u
#define APPC_DW26       0x80000000u
#define APPC_DS1_17     0x7fffffa9u
#define APPC_DCH_17     0xffffffffu
#define APPC_DMJ_17     0x00000040u
#define APPC_XE17       0x01084801u
#define APPC_S1_W14     0x9e319168u
#define APPC_S1_W15     0x718360d7u
#define APPC_R26_NUMSUM 95485952u
const u32 APPC_ADVICE_O18_V3[APPC_ADV_TOTAL_WORDS] = {
 0x5388f6c6u, 0x569d0beau, 0x9835a0f0u, 0x5e2db960u,
 0x8a4d80cbu, 0x479a59f1u, 0xb8105c51u, 0x5b55a100u,
 0xfe24c323u, 0x992ddd74u, 0xe0f43016u, 0x538d83d9u, 0x7d7caaceu, 0x3b283423u,
 0xcfa71a15u, 0xc647ca46u, 0x8febcbbeu, 0xfcccee0eu,
 0xfbcdc570u, 0x542b7058u, 0xb079c1a7u, 0x907c348bu,
 0xcfa71a15u, 0xc045ca46u, 0xafffc9feu, 0x7cccee4eu,
 0xfac58d71u, 0x542b5258u, 0x907dc1a7u, 0x907c34a3u,
 APPC_DW9, APPC_DW11, APPC_DW12, APPC_DW24, APPC_DW26,
 0xe0c4255cu, 0x1485aa8du, 0xd95b41a8u, 0xc58ed314u, 0x7f106040u, 0x4a106040u,
 APPC_S18_MASK, APPC_S18_VAL, APPC_DE19,
 0xf77ffbeeu, 0xf77ffbf2u, 0xf77ffbfeu, 0xf77ffc02u, 0xf77ffc0eu, 0xf7800bf6u,
 0xf7800bfau, 0xf7800c06u, 0xf7800c0au, 0xf7fffbf0u, 0xf7fffbf4u, 0xf7fffc00u,
 0xf7fffc04u, 0xf8000becu, 0xf8000bf8u, 0xf8000bfcu, 0xf8000c08u, 0xf8000c0cu
};
static const u32 APPC_OFFS8[8] = {
 0x00000000u, 0x00000080u, 0x08000400u, 0x08000480u,
 0xffe00000u, 0xffe00080u, 0x07e00400u, 0x07e00480u
};
static const u32 APPC_R26_DS0[16] = {
 0x40017cc1u, 0xc0017cc1u, 0x3ffe8341u, 0xbffe8341u,
 0x400184c1u, 0xc00184c1u, 0x400284c1u, 0xc00284c1u,
 0x40027cc1u, 0xc0027cc1u, 0x3ffd8341u, 0xbffd8341u,
 0x3ffe7b41u, 0xbffe7b41u, 0x3ffd7b41u, 0xbffd7b41u
};
static const u32 APPC_R26_DS1[16] = {
 0xbffe833fu, 0x3ffe833fu, 0xc0017cbfu, 0x40017cbfu,
 0xbffe7b3fu, 0x3ffe7b3fu, 0xbffd7b3fu, 0x3ffd7b3fu,
 0xbffd833fu, 0x3ffd833fu, 0xc0027cbfu, 0x40027cbfu,
 0xc00184bfu, 0x400184bfu, 0xc00284bfu, 0x400284bfu
};
static const u32 APPC_R26_NUM[16] = {
 9830400u, 9830400u, 8388608u, 8388608u,
 5652480u, 5652480u, 5652480u, 5652480u,
 5636096u, 5636096u, 4194304u, 4194304u,
 4194304u, 4194304u, 4194304u, 4194304u
};
static const u8 APPC_R26_TIER[16] = {
 1u, 1u, 2u, 2u, 3u, 3u, 3u, 3u, 4u, 4u, 5u, 5u, 5u, 5u, 5u, 5u
};
static u32 appc_rotr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static u32 appc_S0(u32 x) { return appc_rotr32(x, 2u) ^ appc_rotr32(x, 13u) ^ appc_rotr32(x, 22u); }
static u32 appc_S1(u32 x) { return appc_rotr32(x, 6u) ^ appc_rotr32(x, 11u) ^ appc_rotr32(x, 25u); }
static u32 appc_s0(u32 x) { return appc_rotr32(x, 7u) ^ appc_rotr32(x, 18u) ^ (x >> 3u); }
static u32 appc_s1(u32 x) { return appc_rotr32(x, 17u) ^ appc_rotr32(x, 19u) ^ (x >> 10u); }
static u32 appc_ch(u32 x, u32 y, u32 z) { return (x & y) ^ ((~x) & z); }
static u32 appc_maj(u32 x, u32 y, u32 z) { return (x & y) ^ (x & z) ^ (y & z); }
static u8 appc_step_ok(u64 *steps) {
 if (*steps >= CAP_DISC_STEPS) return 0u;
 (*steps)++;
 return 1u;
}
static u8 appc_r26_tier(u32 ds0) {
 u32 d = ds0 & 0x7fffffffu;
 if (d == 0x40017cc1u) return 1u;
 if (d == 0x3ffe8341u) return 2u;
 if (d == 0x400184c1u || d == 0x400284c1u) return 3u;
 if (d == 0x40027cc1u) return 4u;
 if (d == 0x3ffd8341u || d == 0x3ffe7b41u || d == 0x3ffd7b41u) return 5u;
 return 0u;
}
static u8 appc_is_pow2_u32(u32 v) { return (u8)(v != 0u && (v & (v - 1u)) == 0u); }
static int appc_verify_core(const u32 *adv, u64 *steps) {
 if (!appc_step_ok(steps)) return 10;
 u32 a4 = adv[0], a5 = adv[1], a6 = adv[2], a7 = adv[3];
 u32 e8 = adv[4], e9 = adv[5], e10 = adv[6], e11 = adv[7];
 u32 w14 = adv[10], w15 = adv[11];
 u32 cw11 = adv[35], e7b = adv[36], ce6 = adv[37], ckp = adv[38], r2m = adv[39], r2v = adv[40];
 if (appc_s1(w14) != APPC_S1_W14 || appc_s1(w15) != APPC_S1_W15) return 11;
 if ((e11 - a7 - appc_S1(e10) - appc_ch(e10, e9, e8) - 0x550c7dc3u) != cw11) return 12;
 if ((a7 - appc_S0(a6) - appc_maj(a6, a5, a4)) != e7b) return 13;
 if ((a6 - appc_S0(a5)) != ce6) return 14;
 if ((e10 - a6 - appc_S1(e9) - 0x243185beu) != ckp) return 15;
 u32 f9 = 0x388a39b1u, f8 = e8 ^ 0x80000000u, e7_ref = 0x4a3663c6u;
 if (r2m != (e9 ^ f9)) return 16;
 if ((r2v & ~r2m) != 0u) return 17;
 u32 dch10_ref = appc_ch(f9, f8, e7_ref) - appc_ch(e9, e8, e7_ref);
 if ((appc_ch(f9, f8, r2v) - appc_ch(e9, e8, r2v)) != dch10_ref) return 17;
 if (adv[41] != APPC_S18_MASK || adv[42] != APPC_S18_VAL || adv[43] != APPC_DE19) return 18;
 return 0;
}
static int appc_verify_o18_targets(const u32 *adv, u64 *steps, u32 *out_targets144) {
 u32 a17 = adv[14], a16 = adv[15], a15 = adv[16];
 u32 e17 = adv[18], e16 = adv[19], e15 = adv[20];
 u32 ar16 = adv[23], ar15 = adv[24];
 u32 er17 = adv[26], er16 = adv[27], er15 = adv[28];
 u32 w17 = adv[13];
 if (appc_s0(w17) != 0x4c1b9826u || appc_s1(w17) != 0x1c9b30fcu) return 27;
 u32 a16_msb = a16 >> 31u;
 u32 idx = 0u;
 for (u32 oi = 0u; oi < APPC_ADV_O18_WORDS; oi++) {
  u32 oct = adv[APPC_ADV_CORE_WORDS + oi];
  if (oi > 0u && oct <= adv[APPC_ADV_CORE_WORDS + oi - 1u]) return 20;
  for (u32 j = 0u; j < 8u; j++) {
   if (!appc_step_ok(steps)) return 21;
   u32 d = oct + APPC_OFFS8[j];
   u32 l17 = e17 + d, r17 = er17 + d, aa = a17 + d;
   u32 ds1_17 = appc_S1(r17) - appc_S1(l17);
   u32 dch_17 = appc_ch(r17, er16, er15) - appc_ch(l17, e16, e15);
   u32 dmj_17 = appc_maj(aa, ar16, ar15) - appc_maj(aa, a16, a15);
   if ((l17 ^ r17) != APPC_XE17) return 22;
   if ((aa >> 31u) != a16_msb) return 23;
   if (ds1_17 != APPC_DS1_17) return 24;
   if (dch_17 != APPC_DCH_17) return 25;
   if (dmj_17 != APPC_DMJ_17) return 26;
   if (adv[22] != a17 || (adv[25] - adv[17]) != 0x80000040u || (adv[29] - adv[21]) != 0x00000018u ||
    ((adv[25] - adv[17]) - dmj_17) != 0x80000000u ||
    (ds1_17 + dch_17 + dmj_17) != 0x7fffffe8u) return 27;
   out_targets144[idx++] = d;
  }
 }
 for (u32 i = 0u; i < 144u; i++) {
  for (u32 j = i + 1u; j < 144u; j++) {
   if (!appc_step_ok(steps)) return 29;
   if (out_targets144[i] == out_targets144[j]) return 30;
  }
 }
 return 0;
}
static int appc_derive_verify_f0_48(u64 *steps, u32 out_f48[48]) {
 static const u8  rad[5] = {2u, 3u, 2u, 2u, 2u};
 static const u32 str[5] = {0x80u, 0x1000u, 0x20000u, 0x800000u, 0x70000000u};
 u8 coords[5] = {0u, 0u, 0u, 0u, 0u};
 int8_t dirs[5] = {1, 1, 1, 1, 1};
 u32 n = 0u, c183 = 0u, c203 = 0u;
 for (;;) {
  if (!appc_step_ok(steps) || n >= 48u) return 40;
  u32 v = APPC_F0_BASE;
  for (u32 i = 0u; i < 5u; i++) v += (u32)coords[i] * str[i];
  if ((v & 0x3fu) != 3u) return 41;
  if ((v & 0x7ffu) == 0x183u) c183++;
  else if ((v & 0x7ffu) == 0x203u) c203++;
  else return 42;
  out_f48[n++] = v;
  int pos = 4;
  while (pos >= 0) {
   int nc = (int)coords[pos] + (int)dirs[pos];
   if (nc >= 0 && nc < (int)rad[pos]) {
    coords[pos] = (u8)nc;
    break;
   }
   dirs[pos] = (int8_t)(-dirs[pos]);
   pos--;
  }
  if (pos < 0) break;
 }
 if (n != 48u || c183 != 24u || c203 != 24u) return 43;
 for (u32 i = 0u; i < 48u; i++) {
  for (u32 j = i + 1u; j < 48u; j++) {
   if ((out_f48[i] & 0x7fffffffu) == (out_f48[j] & 0x7fffffffu)) return 44;
  }
 }
 for (u32 i = 0u; i < 47u; i++) {
  u32 df = out_f48[i + 1u] - out_f48[i];
  if ((df & 0x3fu) != 0u) return 45;
  u32 dy = (0u - (df >> 6u)) & 0x1ffffffu;
  u32 ndy = (0u - dy) & 0x1ffffffu;
  if (!appc_is_pow2_u32(dy) && !appc_is_pow2_u32(ndy)) return 46;
 }
 return 0;
}
static int appc_verify_r26_classes(u64 *steps) {
 u32 sum = 0u;
 for (u32 i = 0u; i < 16u; i++) {
  if (!appc_step_ok(steps)) return 50;
  u32 ds0 = APPC_R26_DS0[i];
  if ((ds0 + APPC_R26_DS1[i]) != 0u) return 51;
  if (appc_r26_tier(ds0) != APPC_R26_TIER[i]) return 52;
  for (u32 j = i + 1u; j < 16u; j++) {
   if (ds0 == APPC_R26_DS0[j]) return 53;
  }
  sum += APPC_R26_NUM[i];
 }
 if (sum != APPC_R26_NUMSUM) return 54;
 return 0;
}
int appC_v3_verify(const u32 *adv, u32 n_words, u64 *steps_out) {
 if (n_words != APPC_ADV_TOTAL_WORDS || APPC_ADV_TOTAL_BYTES > 512u) return 1;
 u64 steps = 0u;
 u32 t144[144];
 u32 f48[48];
 int rc = appc_verify_core(adv, &steps);
 if (rc != 0) return rc;
 rc = appc_verify_o18_targets(adv, &steps, t144);
 if (rc != 0) return rc;
 rc = appc_derive_verify_f0_48(&steps, f48);
 if (rc != 0) return rc;
 rc = appc_verify_r26_classes(&steps);
 if (rc != 0) return rc;
 if (steps_out) *steps_out = steps;
 return 0;
}
#ifdef APPC_HOST_TEST
#include <stdio.h>
int main(void) {
 u64 steps = 0u;
 int rc = appC_v3_verify(APPC_ADVICE_O18_V3, APPC_ADV_TOTAL_WORDS, &steps);
 if (rc != 0) { printf("FAIL appC_v3_verify rc=%d\n", rc); return rc; }
 const char *outp = "advice_o18_v3.bin";
 FILE *fp = fopen(outp, "wb");
 if (!fp) { printf("FAIL fopen %s\n", outp); return 2; }
 u8 buf[APPC_ADV_TOTAL_BYTES];
 for (u32 i = 0u; i < APPC_ADV_TOTAL_WORDS; i++) {
  u32 w = APPC_ADVICE_O18_V3[i];
  buf[4u * i + 0u] = (u8)(w & 0xffu);
  buf[4u * i + 1u] = (u8)((w >> 8u) & 0xffu);
  buf[4u * i + 2u] = (u8)((w >> 16u) & 0xffu);
  buf[4u * i + 3u] = (u8)((w >> 24u) & 0xffu);
 }
 size_t nw = fwrite(buf, 1u, sizeof(buf), fp);
 fclose(fp);
 if (nw != APPC_ADV_TOTAL_BYTES) { printf("FAIL fwrite\n"); return 3; }
 printf("PASS appC_v3_verify()==0 | advice_bytes=%u (<=512) | steps=%llu (CAP_DISC_STEPS=2^50) | targets=144 | f0_48=48 | r26=16\n",
   APPC_ADV_TOTAL_BYTES, (unsigned long long)steps);
 return 0;
}
#endif
```
